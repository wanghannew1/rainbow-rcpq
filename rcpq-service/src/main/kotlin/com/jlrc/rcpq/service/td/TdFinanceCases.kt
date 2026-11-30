package com.jlrc.rcpq.service.td

import com.jlrc.rcpq.service.proc.ProcHandler
import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.stereotype.Component
import org.springframework.transaction.annotation.Transactional
import org.springframework.transaction.interceptor.TransactionAspectSupport
import java.math.BigDecimal

/**
 * PKG_财务 两件 + PKG_人才派遣公共.PRC_计算平均工资(桥单 20261130-060 B6-2,
 * 源=work/pkg_all/PACKAGE_BODY_PKG_财务.sql L924-1250 + audit_PKG_人才派遣公共 L1088):
 * - PRC_生成工资(L924): ATB960 逗号串逐件(tb96 NDF→E_EXC 静默续; tc8m atc8m3='2' 已提交→
 *   tb96.atb96y='1'+E_EXC; 否则 DELETE tc8m+银行同步+未确认门('不符合条件，原因为：N费用清单未确认')
 *   +GROUP BY 银行三列聚合插 tc8m(DUP→UPDATE 含 bbb002 五列, 与生成可结算单元键面不同)——
 *   汇总消息 '选中N条费用记录，共生成N工资记录，其中N条银行卡号有问题'
 * - PRC_单笔生成工资(L1105): 生成可结算单元同构(双门+银行同步+DELETE+聚合插);
 *   tb96 清欠门源内已注释=不实现
 * - PRC_计算平均工资(派遣公共 L1088): V_TC93_TC9AA 按 LB 1应发(+AAB)/2实发; PJGZ=ROUND(NVL(和)/NVL(月数),2)
 */
@Component
class TdFinanceCases(
    private val jdbc: JdbcTemplate,
    private val s: TdSettleSupport,
) {
    private val ok = 1
    private val err = -1

    private fun fail(ap: Int, msg: String?): Map<String, Any?> {
        if (ap < 1) TransactionAspectSupport.currentTransactionStatus().setRollbackOnly()
        return mapOf("appCode" to ap, "errMsg" to msg)
    }

    private class Se(val msg: String) : RuntimeException(msg)
    private fun em1(e: Exception): String {
        var t: Throwable? = e
        var root = e.message ?: e.toString()
        while (t != null) {
            (t.message ?: "").takeIf { it.isNotBlank() }?.let { root = it }
            t = t.cause
        }
        val ls = root.split('\n')
        return ls.firstOrNull { it.contains("ERROR:") } ?: ls.first()
    }

    // ---------- PRC_生成工资 ----------
    fun shengchengGongzi(params: Map<String, Any?>): Map<String, Any?> {
        val atb960 = params["atb960"]?.toString()
        val atc8g7 = params["atc8g7"]?.toString()
        val aae011 = params["aae011"]?.toString()
        try {
            val user = jdbc.queryForList("SELECT * FROM sys_org_user_unit WHERE aae011=?", aae011).firstOrNull()
                ?: return fail(err, "查询经办人信息出错，无法生成工资")
            val tokens = atb960?.split(',')?.map { it.trim() }?.filter { it.isNotEmpty() } ?: emptyList()
            if (atc8g7.isNullOrBlank()) return fail(err, "生成工资出错，原因为工资发放年月不能为空")
            if (atc8g7.toBigDecimalOrNull() == null || atc8g7.length != 6)
                return fail(err, "生成工资出错，原因为工资发放年月格式不正确")
            var nSum = 0; var nSumCg = 0; var nSumSb = 0
            for (t in tokens) {
                // 源: tb96 NDF→E_EXCEPTION(静默续, code 保持)
                val tb96 = jdbc.queryForList("SELECT * FROM tb96 WHERE atb960=?::numeric", t).firstOrNull()
                if (tb96 == null) {
                    continue // E_EXCEPTION → PRM_CODE := DEF_OK(已 OK) 静默续
                }
                val submitted = jdbc.queryForObject(
                    """SELECT COUNT(1) FROM tc8m WHERE atc8m3='2' AND atc937=?
                       AND atc931=?::numeric AND atb930=?::numeric""",
                    Long::class.java, tb96["atc937"], tb96["aae002"], tb96["atb930"])!! > 0
                if (submitted) {
                    jdbc.update("UPDATE tb96 SET atb96y='1' WHERE atb960=?::numeric", tb96["atb960"])
                    continue // E_EXCEPTION → 静默续
                }
                jdbc.update(
                    """DELETE FROM tc8m WHERE atc937=? AND atc931=?::numeric
                       AND atb930=?::numeric""", tb96["atc937"], tb96["aae002"], tb96["atb930"])
                // 同步银行账号
                jdbc.update(
                    """UPDATE tc93 t SET bbb002=x.bbb002, bbb001=x.bbb001
                       FROM (SELECT a.atc930, b.bbb002, b.bbb001 FROM tc93 a, tc90 b
                         WHERE a.atc900=b.atc900 AND a.aae214='1' AND a.atc937=?
                           AND a.atc931=?::numeric AND a.atb930=?::numeric) x
                       WHERE t.atc930=x.atc930""", tb96["atc937"], tb96["aae002"], tb96["atb930"])
                val unconfirmed = jdbc.queryForObject(
                    """SELECT COUNT(1) FROM tc93 WHERE aae214='0' AND atc937=?
                       AND atc931=?::numeric AND atb930=?::numeric""",
                    Long::class.java, tb96["atc937"], tb96["aae002"], tb96["atb930"])!! > 0
                if (unconfirmed) {
                    // 源: RETURN 整过程
                    return fail(err, "不符合条件，原因为：${tb96["aae002"]}费用清单未确认")
                }
                val groups = jdbc.queryForList(
                    """SELECT SUBSTR(bbb002,1,2)||'000' bbb002, COUNT(1) atc8m1,
                       COALESCE(SUM(COALESCE(atc93c,0)),0) atc8m2,
                       SUM(CASE WHEN bbb001 IS NULL OR bbb001='000' THEN 1 ELSE 0 END) isempty
                       FROM tc93 WHERE aae214='1' AND atc937=? AND atc931=?::numeric
                       AND atb930=?::numeric GROUP BY SUBSTR(bbb002,1,2)||'000'""",
                    tb96["atc937"], tb96["aae002"], tb96["atb930"])
                for (r in groups) {
                    val dup = jdbc.queryForObject(
                        """SELECT COUNT(1) FROM tc8m WHERE bbb002=? AND atc937=?
                           AND atc931=?::numeric AND atb930=?::numeric""",
                        Long::class.java, r["bbb002"], tb96["atc937"], tb96["aae002"], tb96["atb930"])!! > 0
                    if (dup) {
                        jdbc.update(
                            """UPDATE tc8m SET atc8m1=?, atc8m2=?, atc8g7=?, isempty=?, bbb002=?
                               WHERE bbb002=? AND atc937=? AND atc931=?::numeric
                               AND atb930=?::numeric""",
                            r["atc8m1"], r["atc8m2"], atc8g7?.toBigDecimal(), r["isempty"], r["bbb002"],
                            r["bbb002"], tb96["atc937"], tb96["aae002"], tb96["atb930"])
                    } else {
                        val row = linkedMapOf<String, Any?>(
                            "baz002" to jdbc.queryForObject("SELECT nextval('seq_sys_baz002')", Long::class.java),
                            "atc8m0" to jdbc.queryForObject("SELECT nextval('seq_tc8m_atc8m0')", Long::class.java),
                            "atb930" to tb96["atb930"], "atb931" to tb96["atb931"],
                            "aaa030" to tb96["aaa030"], "aaa031" to tb96["aaa031"],
                            "aab001" to tb96["aab001"], "aab004" to tb96["aab004"],
                            "bbb002" to r["bbb002"], "atc8m1" to r["atc8m1"], "atc8m2" to r["atc8m2"],
                            "isempty" to r["isempty"], "atc931" to (tb96["aae002"] as? BigDecimal),
                            "atc937" to (tb96["atc937"] as? Number)?.toLong(),
                            "atc8g7" to atc8g7?.toBigDecimal(),
                            "atc8m3" to "0", "atc8m4" to "0", "atc8m5" to 0,
                            "aae011" to user["aae011"], "aae019" to user["aae019"], "aae017" to user["aae017"],
                            "aae020" to user["aae020"], "aae022" to user["aae022"], "aae036" to s.now())
                        s.insertRow("tc8m", row)
                    }
                    nSumCg++
                    if ((r["isempty"] as? Number)?.toLong() ?: 0L > 0) nSumSb++
                }
                jdbc.update("UPDATE tb96 SET atb96y='1' WHERE atb960=?::numeric", tb96["atb960"])
                nSum++
            }
            return fail(ok, "选中${nSum}条费用记录，共生成${nSumCg}工资记录，其中${nSumSb}条银行卡号有问题")
        } catch (e: Exception) {
            return fail(err, "生成可发工资出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    // ---------- PRC_单笔生成工资 ----------
    fun danbiShengchengGongzi(params: Map<String, Any?>): Map<String, Any?> {
        val aae002 = params["aae002"]?.toString()
        val atb930 = params["atb930"]?.toString()
        val atc937 = params["atc937"]?.toString()
        val atc8g7 = params["atc8g7"]?.toString()
        val aae011 = params["aae011"]?.toString()
        try {
            val c1 = jdbc.queryForObject(
                """SELECT COUNT(1) FROM tc93 WHERE aae214='1' AND atc937=?
                   AND atc931=?::numeric AND atb930=?::numeric""",
                Long::class.java, atc937, aae002, atb930)!!
            if (c1 == 0L) return fail(err, "该月费用清单未确认，无法实发工资")
            val user = jdbc.queryForList("SELECT * FROM sys_org_user_unit WHERE aae011=?", aae011).firstOrNull()
                ?: return fail(err, "查询经办人信息出错，无法实发工资")
            jdbc.queryForList(
                """SELECT a.atb930, a.atb931, b.aaa030, b.aaa031, b.aab001, b.aab004, a.bbb002
                   FROM tb93 a, ab01 b WHERE a.aab001=b.aab001 AND a.atb930=?::numeric""", atb930)
                .singleOrNull() ?: return fail(err, "查询结算单元出错，无法实发工资")
            jdbc.update(
                """UPDATE tc93 t SET bbb002=x.bbb002, bbb001=x.bbb001
                   FROM (SELECT a.atc930, b.bbb002, b.bbb001 FROM tc93 a, tc90 b
                     WHERE a.atc900=b.atc900 AND a.aae214='1' AND a.atc937=?
                       AND a.atc931=?::numeric AND a.atb930=?::numeric) x
                   WHERE t.atc930=x.atc930""", atc937, aae002, atb930)
            jdbc.update(
                """DELETE FROM tc8m WHERE atc937=? AND atc931=?::numeric
                   AND atb930=?::numeric""", atc937, aae002, atb930)
            val groups = jdbc.queryForList(
                """SELECT SUBSTR(bbb002,1,2)||'000' bbb002, COUNT(1) atc8m1,
                   COALESCE(SUM(COALESCE(atc93c,0)),0) atc8m2,
                   SUM(CASE WHEN bbb001 IS NULL OR bbb001='000' THEN 1 ELSE 0 END) isempty
                   FROM tc93 WHERE aae214='1' AND atc937=? AND atc931=?::numeric
                   AND atb930=?::numeric GROUP BY SUBSTR(bbb002,1,2)||'000'""", atc937, aae002, atb930)
            for (r in groups) {
                // 源实锤(060): DUP=INSERT 抛唯一索引异常才走(无键预探测在多组时吞首组行); UPDATE 无 bbb002 键=同形照抄
                try {
                    insertDanbiTc8m(r, atb930, atc937, aae002, atc8g7, user)
                } catch (e: Exception) {
                    if (s.isDup(e)) {
                        jdbc.update(
                            """UPDATE tc8m SET atc8m1=?, atc8m2=?, atc8g7=?, isempty=?, bbb002=?
                               WHERE atc937=? AND atc931=?::numeric AND atb930=?::numeric""",
                            r["atc8m1"], r["atc8m2"], atc8g7?.toBigDecimal(), r["isempty"], r["bbb002"],
                            atc937, aae002, atb930)
                    } else throw e
                }
                continue
            }
            return fail(ok, null)
        } catch (e: Exception) {
            return fail(err, "生成可发工资结算单元出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    private fun insertDanbiTc8m(r: Map<String, Any?>, atb930: String?, atc937: String?, aae002: String?, atc8g7: String?, user: Map<String, Any?>) {
        run {
                    // 单笔版 R_TC8M 头=tb93×ab01 联查(上面已验), 此处复取
                    val dw = jdbc.queryForList(
                        """SELECT a.atb930, a.atb931, b.aaa030, b.aaa031, b.aab001, b.aab004, a.bbb002
                           FROM tb93 a, ab01 b WHERE a.aab001=b.aab001 AND a.atb930=?::numeric""",
                        atb930).firstOrNull()
                    val row = linkedMapOf<String, Any?>(
                        "baz002" to jdbc.queryForObject("SELECT nextval('seq_sys_baz002')", Long::class.java),
                        "atc8m0" to jdbc.queryForObject("SELECT nextval('seq_tc8m_atc8m0')", Long::class.java),
                        "atb930" to dw?.get("atb930"), "atb931" to dw?.get("atb931"),
                        "aaa030" to dw?.get("aaa030"), "aaa031" to dw?.get("aaa031"),
                        "aab001" to dw?.get("aab001"), "aab004" to dw?.get("aab004"),
                        "bbb002" to r["bbb002"], "atc8m1" to r["atc8m1"], "atc8m2" to r["atc8m2"],
                        "isempty" to r["isempty"], "atc931" to aae002?.toBigDecimal(),
                        "atc937" to atc937?.toBigDecimal(), "atc8g7" to atc8g7?.toBigDecimal(),
                        "atc8m3" to "0", "atc8m4" to "0", "atc8m5" to 0,
                        "aae011" to user["aae011"], "aae019" to user["aae019"], "aae017" to user["aae017"],
                        "aae020" to user["aae020"], "aae022" to user["aae022"], "aae036" to s.now())
            s.insertRow("tc8m", row)
        }
    }

    // ---------- PKG_人才派遣公共.PRC_计算平均工资 ----------
    fun jisuanPjgz(params: Map<String, Any?>): Map<String, Any?> {
        val aac003 = params["aac003"]?.toString()
        val aac002 = params["aac002"]?.toString()
        val ksny = params["ksny"]?.toString()
        val jsny = params["jsny"]?.toString()
        val lb = params["lb"]?.toString()
        try {
            val sum: BigDecimal?; val ys: Long
            if (lb == "1") {
                sum = jdbc.queryForObject(
                    """SELECT SUM(atc93aa::numeric) + COALESCE(SUM(COALESCE(atc9aab::numeric,0)),0)
                       - COALESCE(SUM(atc93w4),0) - COALESCE(SUM(atc93w21),0) - COALESCE(SUM(atc93w33),0)
                       FROM v_tc93_tc9aa WHERE aae002>=?::numeric AND aae002<=?::numeric
                       AND aac003=? AND aac002=?""",
                    BigDecimal::class.java, ksny, jsny, aac003, aac002)
                ys = jdbc.queryForObject(
                    """SELECT COUNT(DISTINCT aae002) FROM v_tc93_tc9aa
                       WHERE aae002>=?::numeric AND aae002<=?::numeric AND aac003=? AND aac002=?""",
                    Long::class.java, ksny, jsny, aac003, aac002)
            } else {
                sum = jdbc.queryForObject(
                    """SELECT SUM(atc93c::numeric) FROM v_tc93_tc9aa
                       WHERE aae002>=?::numeric AND aae002<=?::numeric AND aac003=? AND aac002=?""",
                    BigDecimal::class.java, ksny, jsny, aac003, aac002)
                ys = jdbc.queryForObject(
                    """SELECT COUNT(DISTINCT aae002) FROM v_tc93_tc9aa
                       WHERE aae002>=?::numeric AND aae002<=?::numeric AND aac003=? AND aac002=?""",
                    Long::class.java, ksny, jsny, aac003, aac002)
            }
            val pjgz = (sum ?: BigDecimal.ZERO).divide(
                (ys.takeIf { it != 0L } ?: 1).toBigDecimal(), 2, java.math.RoundingMode.HALF_UP)
            // NVL(N_YS,0)=0 → 除零? 源 ROUND(x/NVL(ys,0),2): ys=0 且 sum 非 null → ZERO_DIVIDE → 外层
            if (ys == 0L && sum != null)
                return fail(err, "计算平均工资出错，错误信息：ORA-01476: 除数等于 0，请将错误信息发给维护工程师")
            return fail(ok, null) + mapOf("pjgz" to pjgz)
        } catch (e: Exception) {
            return fail(err, "计算平均工资出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }
    // ============================================================
    // B6-4 财务核销族 10 件 (桥单 20261201-064; 源 L3-923, 旧探针 SupFinWrioffOld)
    // ============================================================

    private fun n(v: Any?): BigDecimal = v as? BigDecimal ?: (v?.toString()?.trim()?.toBigDecimalOrNull() ?: BigDecimal.ZERO)
    private fun nvl0(v: Any?): BigDecimal = if (v == null || v.toString().isBlank()) BigDecimal.ZERO else n(v)
    private fun s(v: Any?): String? = v?.toString()

    /** Oracle 数字→文本拼接面(消息【】内): TO_CHAR 式去尾零(1000.00→1000, 90.00→90, 0→0) */
    private fun money(v: BigDecimal?): String =
        if (v == null) "" else v.stripTrailingZeros().let { if (it.scale() < 0) it.setScale(0) else it }.toPlainString()
    private fun loadUserOr(msg: String): Map<String, Any?>? =
        null // 占位不用

    private fun userRow(aae011: String?): Map<String, Any?>? =
        jdbc.queryForList("SELECT * FROM sys_org_user_unit WHERE aae011=?", aae011).firstOrNull()

    /** 财务字符串切分(源 REGEXP_SUBSTR 逗号串; 空串→单空 token 源形态=COUNT=0 面) */
    private fun toks(v: String?): List<String> =
        v?.split(',')?.map { it.trim() }?.filter { it.isNotEmpty() } ?: emptyList()

    // ---------- F_GET_MONEY (F.sql L778): 金额逐位字 ----------
    /** V=TO_CHAR(P_MONEY*100); LENGTH+1=P_INDEX→'￥'; LENGTH+1>P_INDEX→SUBSTR(V,-P_INDEX,1); ELSE ''; NULL→''
     *  Oracle SUBSTR 语义: 位 0 视作 1(首字符); 负位=-P_INDEX 从尾数起; 越界→''(内层 OTHERS→'') */
    fun fGetMoney(money: Any?, index: Int): String {
        if (money == null) return ""
        val v = n(money).multiply(BigDecimal(100)).stripTrailingZeros()
            .let { if (it.scale() < 0) it.setScale(0) else it }.toPlainString()
        val len = v.length
        return when {
            len + 1 == index -> "￥"
            len + 1 > index -> {
                var p = -index
                if (p == 0) p = 1
                if (p < 0) v.getOrNull(v.length + p)?.toString() ?: ""
                else v.getOrNull(p - 1)?.toString() ?: ""
            }
            else -> ""
        }
    }

    /** F_GET_CHDATE (F.sql L806): 数字→中文大写逐位; y/m/d 截位; 非数字→''; NULL→'' */
    fun fGetChdate(date: String?, type: String?): String {
        val code = "零壹贰叁肆伍陆柒捌玖"
        if (date == null) return ""
        val len = date.length
        var t = date
        if (len >= 8) {
            t = when (type) {
                "y" -> date.substring(0, 4)
                "m" -> date.substring(5, minOf(7, date.length))
                "d" -> date.substring(8, minOf(10, date.length))
                else -> date.take(10).replace("-", "")
            }
        }
        var result = ""
        for (i in 0 until len) {
            val ch = t.getOrNull(i) ?: continue // 源: SUBSTR 越界 NULL → '||'NULL 不变
            val idx = ch.toString().toIntOrNull() ?: return "" // 源: TO_NUMBER 异常 → RESULT=''
            if (idx !in 0..9) return ""
            result += code[idx]
        }
        return result
    }

    // ---------- PRC_发票申请 (L3-149): 2 IN + 7 OUT(纯计算, 无落库) ----------
    fun fapiaoShenqing(params: Map<String, Any?>): Map<String, Any?> {
        val atb960 = params["atb960"]?.toString()
        val atb993 = params["atb993"]?.toString()
        try {
            var nGz = BigDecimal.ZERO; var nBx = BigDecimal.ZERO; var nGlf = BigDecimal.ZERO
            var nGzSum = BigDecimal.ZERO; var nBxSum = BigDecimal.ZERO; var nGlfSum = BigDecimal.ZERO
            if (!atb993.isNullOrBlank()) {
                val has = { c: Char -> atb993.contains(c) }
                if (has('1') && has('2')) return fail(err, "无法申请发票，原因是不能同时选择人事代理服务费和劳务派遣员工工资！")
                if (has('3') && has('4') && has('5')) return fail(err, "无法申请发票，原因是不能同时选择劳务派遣服务费、人事代理管理费和劳务派遣管理费！")
                if (has('3') && has('4')) return fail(err, "无法申请发票，原因是不能同时选择劳务派遣服务费、人事代理管理费！")
                if (has('3') && has('5')) return fail(err, "无法申请发票，原因是不能同时选择劳务派遣服务费、劳务派遣管理费！")
                if (has('4') && has('5')) return fail(err, "无法申请发票，原因是不能同时选择人事代理管理费、劳务派遣管理费！")
            }
            for (t in toks(atb960)) {
                val r96 = try {
                    jdbc.queryForList("SELECT * FROM tb96 WHERE atb960=?::numeric", t.toLongOrNull()).firstOrNull()
                } catch (e: Exception) {
                    null
                } ?: continue // 源: 查无→RAISE E_EXCEPTION→PRM_CODE:=OK 静默续
                // 工资=应发+返还单位-加班餐费+返还单位福利费+扣款-单位工会经费+年终奖+经济补偿金+其他返单位
                val agg = jdbc.queryForList(
                    """SELECT NVL(SUM(atc93aa),0)+NVL(SUM(atc93x1),0)+NVL(SUM(atc93x5),0)+NVL(SUM(atc93y1),0)
                              +NVL(SUM(atc93k),0)+NVL(SUM(atc93m),0)+NVL(SUM(atc93w34),0) gz,
                              NVL(SUM(bba200),0)+NVL(SUM(atc93bc),0)+NVL(SUM(atc93ba),0)+NVL(SUM(atc93bb),0) bx,
                              NVL(SUM(atb90a),0) glf, NVL(SUM(atc93bf),0) a994
                         FROM tc93 WHERE atc937=? AND atc931=?::numeric AND atb930=?::numeric""",
                    s(r96["atc937"]), n(r96["aae002"]), n(r96["atb930"])).firstOrNull()
                // 保险代理个人单位承担累加(AAE00P='5')
                val bxdl = jdbc.queryForObject(
                    """SELECT NVL(SUM(b.baa200),0)+NVL(SUM(b.atc93be),0) FROM tc90 a, tc93 b
                        WHERE a.atc900=b.atc900 AND a.aae00p='5'
                          AND b.atc937=? AND b.atc931=?::numeric AND b.atb930=?::numeric""",
                    BigDecimal::class.java, s(r96["atc937"]), n(r96["aae002"]), n(r96["atb930"]))!!
                nGzSum = nGzSum.add(nvl0(agg?.get("gz")))
                nBxSum = nBxSum.add(nvl0(agg?.get("bx"))).add(nvl0(bxdl))
                nGlfSum = nGlfSum.add(nvl0(agg?.get("glf")))
            }
            val has = { c: Char -> atb993?.contains(c) == true }
            val a1 = if (has('1')) nGzSum.add(nBxSum) else BigDecimal.ZERO
            val a2 = if (has('2')) nGzSum.add(nBxSum) else BigDecimal.ZERO
            val a3 = if (has('3')) nGlfSum else BigDecimal.ZERO
            val a4 = if (has('4')) nGlfSum else BigDecimal.ZERO
            val a5 = if (has('5')) nGlfSum else BigDecimal.ZERO
            val a8 = if (has('8')) nBxSum else BigDecimal.ZERO
            val a994 = a1.add(a2).add(a3).add(a4).add(a5).add(a8)
            return mapOf("appCode" to ok, "errMsg" to null,
                "atb994_1" to a1, "atb994_2" to a2, "atb994_3" to a3,
                "atb994_4" to a4, "atb994_5" to a5, "atb994_8" to a8, "atb994" to a994)
        } catch (e: Exception) {
            return fail(err, "发票申请失败，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    // ---------- PRC_个人欠费核销 (L151-278) ----------
    fun gerenQianfeiHexiao(params: Map<String, Any?>): Map<String, Any?> {
        val atc930 = params["atc930"]?.toString()
        val atb970 = params["atb970"]?.toString()
        val aae011 = params["aae011"]?.toString()
        try {
            val user = userRow(aae011) ?: return fail(err, "核销失败，原因为无法查询到经办人信息")
            val r93 = jdbc.queryForList("SELECT * FROM v_tc93_ab01 WHERE atc930=?::numeric", atc930?.let { it.toLongOrNull() }).firstOrNull()
                ?: return fail(err, "核销失败，原因为无法查询到欠费信息")
            if (nvl0(r93["atc93e"]).compareTo(BigDecimal.ZERO) == 0)
                return fail(err, "核销失败，原因为无法查询到欠费信息")
            if (s(r93["aae214"]) != "1") return fail(err, "核销失败，原因为工资信息尚未确认")
            var nZe = BigDecimal.ZERO
            for (t in toks(atb970)) {
                val tb97s = jdbc.queryForList(
                    "SELECT * FROM tb97 WHERE atb973>0 AND dstatus='1' AND atb970=?::numeric", t.toLongOrNull())
                for (r97 in tb97s) {
                    var rA1 = BigDecimal.ZERO
                    val prior = jdbc.queryForList(
                        "SELECT * FROM tb9a WHERE atb9a2='2' AND dstatus='1' AND ukey=?::numeric", n(r93["atc930"]))
                    for (r in prior) rA1 = rA1.add(nvl0(r["atb9a1"]))
                    val nQf = nvl0(r93["atc93e"]).add(rA1)
                    if (nQf.compareTo(BigDecimal.ZERO) == 0) throw Se("__E_EXCEPTION__")
                    // 清欠金额
                    val atb9a1: BigDecimal; val atb973: BigDecimal; val atb972: BigDecimal; val w: String
                    if (n(r97["atb973"]).compareTo(nQf.negate()) >= 0) {
                        atb9a1 = nQf.negate()
                        atb973 = nvl0(r97["atb973"]).add(nQf)
                        atb972 = nvl0(r97["atb972"]).subtract(nQf)
                        w = "0"
                    } else {
                        atb9a1 = n(r97["atb973"])
                        atb973 = BigDecimal.ZERO
                        atb972 = nvl0(r97["atb972"]).add(atb9a1)
                        w = "1"
                    }
                    // 生成清欠信息
                    try {
                        jdbc.update(
                            """INSERT INTO tb9a (atb9a0, atb970, ukey, atb9a1, atb9a2, dstatus, aae013,
                               aae011, aae017, aae036, aae019, aae020, aae022)
                               VALUES (nextval('seq_tb9a_atb9a0'), ?::numeric, ?::numeric, ?::numeric, '2', '1', NULL,
                               ?, ?, now(), ?, ?, ?)""",
                            n(r97["atb970"]), n(r93["atc930"]), atb9a1,
                            user["aae011"], user["aae017"], user["aae019"], user["aae020"], user["aae022"])
                    } catch (e: Exception) {
                        return fail(err, "核销失败，原因为记录清欠信息出错：${em1(e)}")
                    }
                    jdbc.update("UPDATE tb97 SET atb973=?::numeric, atb972=?::numeric WHERE atb970=?::numeric",
                        atb973, atb972, n(r97["atb970"]))
                    jdbc.update("UPDATE tc93 SET atc93w=? WHERE atc930=?::numeric", w, n(r93["atc930"]))
                    nZe = nZe.add(atb9a1)
                }
            }
            return fail(ok, "核销成功，核销金额：【${money(nZe)}】元整")
        } catch (e: Se) {
            if (e.msg == "__E_EXCEPTION__") return fail(ok, "核销成功，核销金额：【0】元整")
            return fail(err, "核销失败，原因为：${e.msg}")
        } catch (e: Exception) {
            return fail(err, "核销失败，原因为：${em1(e)}")
        }
    }

    // ---------- PRC_取消个人核销 (L279-347) ----------
    fun quxiaoGerenHexiao(params: Map<String, Any?>): Map<String, Any?> {
        val atb9a0 = params["atb9a0"]?.toString()
        val aae011 = params["aae011"]?.toString()
        try {
            val user = userRow(aae011) ?: return fail(err, "取消核销失败，原因为无法查询到经办人信息")
            val r9a = jdbc.queryForList("SELECT * FROM tb9a WHERE atb9a0=?::numeric", atb9a0?.let { it.toLongOrNull() }).firstOrNull()
                ?: return fail(err, "取消核销失败，原因为无法查询到核销信息")
            val r93 = jdbc.queryForList("SELECT * FROM tc93 WHERE atc930=?::numeric", n(r9a["ukey"])).firstOrNull()
                ?: return fail(err, "取消核销失败，原因为无法查询到工资结算信息")
            val cnt = jdbc.queryForObject(
                "SELECT COUNT(1) FROM tc93 WHERE atc931>?::numeric AND atc930=?::numeric",
                Long::class.java, n(r93["atc931"]), n(r93["atc930"]))!!
            if (cnt > 0) return fail(err, "取消核销失败，原因为下月已结算")
            // 注销到账信息
            jdbc.update("UPDATE tb97 SET atb973=atb973+?::numeric, atb972=atb972-?::numeric WHERE atb970=?::numeric",
                n(r9a["atb9a1"]), n(r9a["atb9a1"]), n(r9a["atb970"]))
            jdbc.update(
                """UPDATE tb9a SET dstatus='-1', aaea11=?, aaea17=?, aaea36=now(), aaea19=?, aaea20=?, aaea22=?
                   WHERE atb9a0=?::numeric""",
                user["aae011"], user["aae017"], user["aae019"], user["aae020"], user["aae022"], atb9a0?.let { it.toLongOrNull() })
            jdbc.update("UPDATE tc93 SET atc93w='1' WHERE atc930=?::numeric", n(r9a["ukey"]))
            return fail(ok, "取消核销成功")
        } catch (e: Exception) {
            return fail(err, "核销失败，原因为：${em1(e)}")
        }
    }

    // ---------- PRC_单位欠费核销 (L348-489) ----------
    fun danweiQianfeiHexiao(params: Map<String, Any?>): Map<String, Any?> {
        val atb960 = params["atb960"]?.toString()
        val atb970 = params["atb970"]?.toString()
        val aae011 = params["aae011"]?.toString()
        try {
            val user = userRow(aae011) ?: return fail(err, "核销失败，原因为无法查询到经办人信息")
            var nZe = BigDecimal.ZERO
            for (t1 in toks(atb960)) {
                val tb96s = jdbc.queryForList(
                    "SELECT * FROM tb96 WHERE atb96z IN ('1','2') AND atb960=?::numeric", t1.toLongOrNull())
                for (r96 in tb96s) {
                    val cnt = jdbc.queryForObject(
                        """SELECT COUNT(1) FROM tc93 WHERE aae214='1' AND atc931=?::numeric
                           AND atc937=? AND atb930=?::numeric""",
                        Long::class.java, n(r96["aae002"]), s(r96["atc937"]), n(r96["atb930"]))!!
                    if (cnt == 0L) return fail(err, "核销失败，原因为被选中的费用清单未确认，不能再用于欠费核销")
                    for (t2 in toks(atb970)) {
                        val tb97s = jdbc.queryForList(
                            "SELECT * FROM tb97 WHERE atb973>0 AND dstatus='1' AND atb970=?::numeric", t2.toLongOrNull())
                        for (r97 in tb97s) {
                            if (s(r97["atb976"]) == "3")
                                return fail(err, "核销失败，原因为被选中的到账记录用于一次性代理费核销，不能再用于欠费核销")
                            var rA1 = BigDecimal.ZERO
                            val prior = jdbc.queryForList(
                                "SELECT * FROM tb9a WHERE atb9a2='1' AND dstatus='1' AND ukey=?::numeric", n(r96["atb960"]))
                            for (r in prior) rA1 = rA1.add(nvl0(r["atb9a1"]))
                            val nQf = nvl0(r96["atb961"]).subtract(rA1)
                            if (nQf.compareTo(BigDecimal.ZERO) == 0) throw Se("__E_EXCEPTION__")
                            val atb9a1: BigDecimal; val atb973: BigDecimal; val atb972: BigDecimal
                            var atb96z: String? = null
                            if (n(r97["atb973"]).compareTo(nQf) >= 0) {
                                atb9a1 = nQf
                                atb973 = nvl0(r97["atb973"]).subtract(nQf)
                                atb972 = nvl0(r97["atb972"]).add(nQf)
                                atb96z = "0"
                            } else {
                                atb9a1 = n(r97["atb973"])
                                atb973 = BigDecimal.ZERO
                                atb972 = nvl0(r97["atb972"]).add(atb9a1)
                                atb96z = s(r96["atb96z"]) // 源: R_TB96.ATB96Z := R_TB96.ATB96Z (不变)
                            }
                            try {
                                jdbc.update(
                                    """INSERT INTO tb9a (atb9a0, atb970, ukey, atb9a1, atb9a2, dstatus, aae013,
                                       aae011, aae017, aae036, aae019, aae020, aae022)
                                       VALUES (nextval('seq_tb9a_atb9a0'), ?::numeric, ?::numeric, ?::numeric, '1', '1', NULL,
                                       ?, ?, now(), ?, ?, ?)""",
                                    n(r97["atb970"]), n(r96["atb960"]), atb9a1,
                                    user["aae011"], user["aae017"], user["aae019"], user["aae020"], user["aae022"])
                            } catch (e: Exception) {
                                return fail(err, "核销失败，原因为记录清欠信息出错：${em1(e)}")
                            }
                            jdbc.update("UPDATE tb97 SET atb973=?::numeric, atb972=?::numeric WHERE atb970=?::numeric",
                                atb973, atb972, n(r97["atb970"]))
                            jdbc.update(
                                "UPDATE tb96 SET atb96z=?, atb962=NVL(atb962,0)+?::numeric, atb96x=now() WHERE atb960=?::numeric",
                                atb96z, atb9a1, n(r96["atb960"]))
                            nZe = nZe.add(atb9a1)
                        }
                    }
                }
            }
            return fail(ok, "核销成功，核销金额：【${money(nZe)}】元整")
        } catch (e: Se) {
            if (e.msg == "__E_EXCEPTION__") return fail(ok, "核销成功，核销金额：【0】元整")
            return fail(err, "核销失败，原因为：${e.msg}")
        } catch (e: Exception) {
            return fail(err, "核销失败，原因为：${em1(e)}")
        }
    }

    // ---------- PRC_取消单位核销 (L490-561; TC8M 门注释=不实现) ----------
    fun quxiaoDanweiHexiao(params: Map<String, Any?>): Map<String, Any?> {
        val atb9a0 = params["atb9a0"]?.toString()
        val aae011 = params["aae011"]?.toString()
        try {
            val user = userRow(aae011) ?: return fail(err, "取消核销失败，原因为无法查询到经办人信息")
            val r9a = jdbc.queryForList("SELECT * FROM tb9a WHERE atb9a0=?::numeric", atb9a0?.let { it.toLongOrNull() }).firstOrNull()
                ?: return fail(err, "取消核销失败，原因为无法查询到核销信息")
            val r96 = jdbc.queryForList("SELECT * FROM tb96 WHERE atb960=?::numeric", n(r9a["ukey"])).firstOrNull()
                ?: return fail(err, "取消核销失败，原因为无法查询到工资结算信息")
            jdbc.update("UPDATE tb97 SET atb973=atb973+?::numeric, atb972=atb972-?::numeric WHERE atb970=?::numeric",
                n(r9a["atb9a1"]), n(r9a["atb9a1"]), n(r9a["atb970"]))
            jdbc.update(
                """UPDATE tb9a SET dstatus='-1', aaea11=?, aaea17=?, aaea36=now(), aaea19=?, aaea20=?, aaea22=?
                   WHERE atb9a0=?::numeric""",
                user["aae011"], user["aae017"], user["aae019"], user["aae020"], user["aae022"], atb9a0?.let { it.toLongOrNull() })
            jdbc.update("UPDATE tb96 SET atb96z='1', atb962=NVL(atb962,0)-?::numeric WHERE atb960=?::numeric",
                n(r9a["atb9a1"]), n(r9a["ukey"]))
            return fail(ok, "取消核销成功")
        } catch (e: Exception) {
            return fail(err, "核销失败，原因为：${em1(e)}")
        }
    }

    // ---------- PRC_单位一次性核销 (L562-638) ----------
    fun danweiYicixingHexiao(params: Map<String, Any?>): Map<String, Any?> {
        val atb970 = params["atb970"]?.toString()
        val atb9a1 = params["atb9a1"]?.toString()
        val aae013 = params["aae013"]?.toString()
        val aae011 = params["aae011"]?.toString()
        try {
            val user = userRow(aae011) ?: return fail(err, "核销失败，原因为无法查询到经办人信息")
            val r97 = jdbc.queryForList("SELECT * FROM tb97 WHERE atb970=?::numeric", atb970?.let { it.toLongOrNull() }).firstOrNull()
                ?: return fail(err, "核销失败，原因为无法查询到到账信息")
            val a1 = atb9a1?.toBigDecimalOrNull() ?: BigDecimal.ZERO // 源 TO_NUMBER(NVL(PRM_ATB9A1,0)); 非数字→TO_NUMBER 异常→外层
            if (a1.compareTo(BigDecimal.ZERO) == 0) return fail(err, "核销失败，原因为清欠金额不能为0")
            if (a1.compareTo(n(r97["atb973"])) > 0)
                return fail(err, "核销失败，原因为清欠金额不能大于到账余额，该到账余额为【${money(n(r97["atb973"]))}】")
            val atb973 = nvl0(r97["atb973"]).subtract(a1)
            val atb972 = nvl0(r97["atb972"]).add(a1)
            try {
                jdbc.update(
                    """INSERT INTO tb9a (atb9a0, atb970, ukey, atb9a1, atb9a2, dstatus, aae013,
                       aae011, aae017, aae036, aae019, aae020, aae022)
                       VALUES (nextval('seq_tb9a_atb9a0'), ?::numeric, ?::numeric, ?::numeric, '3', '1', ?,
                       ?, ?, now(), ?, ?, ?)""",
                    n(r97["atb970"]), n(r97["atb970"]), a1, aae013,
                    user["aae011"], user["aae017"], user["aae019"], user["aae020"], user["aae022"])
            } catch (e: Exception) {
                return fail(err, "核销失败，原因为记录清欠信息出错：${em1(e)}")
            }
            jdbc.update("UPDATE tb97 SET atb973=?::numeric, atb972=?::numeric WHERE atb970=?::numeric",
                atb973, atb972, n(r97["atb970"]))
            return fail(ok, "核销成功，核销金额：【${money(a1)}】元整")
        } catch (e: Exception) {
            return fail(err, "核销失败，原因为：${em1(e)}")
        }
    }

    // ---------- PRC_取消单位一次性核销 (L639-686) ----------
    fun quxiaoDanweiYicixing(params: Map<String, Any?>): Map<String, Any?> {
        val atb9a0 = params["atb9a0"]?.toString()
        val aae011 = params["aae011"]?.toString()
        try {
            val user = userRow(aae011) ?: return fail(err, "取消核销失败，原因为无法查询到经办人信息")
            val r9a = jdbc.queryForList("SELECT * FROM tb9a WHERE atb9a0=?::numeric", atb9a0?.let { it.toLongOrNull() }).firstOrNull()
                ?: return fail(err, "取消核销失败，原因为无法查询到核销信息")
            jdbc.update("UPDATE tb97 SET atb973=atb973+?::numeric, atb972=atb972-?::numeric WHERE atb970=?::numeric",
                n(r9a["atb9a1"]), n(r9a["atb9a1"]), n(r9a["atb970"]))
            jdbc.update(
                """UPDATE tb9a SET dstatus='-1', aaea11=?, aaea17=?, aaea36=now(), aaea19=?, aaea20=?, aaea22=?
                   WHERE atb9a0=?::numeric""",
                user["aae011"], user["aae017"], user["aae019"], user["aae020"], user["aae022"], atb9a0?.let { it.toLongOrNull() })
            return fail(ok, "取消核销成功")
        } catch (e: Exception) {
            return fail(err, "核销失败，原因为：${em1(e)}")
        }
    }

    // ---------- PRC_单位垫付申请 (L687-761) ----------
    fun danweiDianfuShenqing(params: Map<String, Any?>): Map<String, Any?> {
        val atb960 = params["atb960"]?.toString()
        val aae011 = params["aae011"]?.toString()
        try {
            val user = userRow(aae011) ?: return fail(err, "核销失败，原因为无法查询到经办人信息")
            val r96 = jdbc.queryForList(
                "SELECT * FROM tb96 WHERE atb96z>='1' AND atb960=?::numeric", atb960?.let { it.toLongOrNull() }).firstOrNull()
                ?: return fail(err, "垫付失败，原因为无法查询到欠费信息")
            val cnt = jdbc.queryForObject(
                "SELECT COUNT(1) FROM tb98 WHERE dstatus='1' AND atb982 IN ('10','20') AND tkey=?::numeric",
                Long::class.java, n(r96["atb960"]))!!
            if (cnt > 0) return fail(err, "垫付失败，原因为该欠费已申请了垫付")
            val atb981 = nvl0(r96["atb961"]).subtract(nvl0(r96["atb962"]))
            try {
                jdbc.update(
                    """INSERT INTO tb98 (atb980, tkey, atb981, dstatus, aae114, atb982, aae013,
                       aae011, aae017, aae036, aae019, aae020, aae022)
                       VALUES (nextval('seq_tb98_atb980'), ?::numeric, ?::numeric, '1', '0', '10', NULL,
                       ?, ?, now(), ?, ?, ?)""",
                    n(r96["atb960"]), atb981,
                    user["aae011"], user["aae017"], user["aae019"], user["aae020"], user["aae022"])
            } catch (e: Exception) {
                return fail(err, "垫付失败，原因为记录垫付信息出错：${em1(e)}")
            }
            jdbc.update("UPDATE tb96 SET atb96z='2' WHERE atb960=?::numeric", n(r96["atb960"]))
            return fail(ok, "垫付成功，垫付金额：【${money(atb981)}】元整")
        } catch (e: Exception) {
            return fail(err, "垫付失败，原因为：${em1(e)}")
        }
    }

    // ---------- PRC_单位垫付审核 (L762-888) ----------
    fun danweiDianfuShenhe(params: Map<String, Any?>): Map<String, Any?> {
        val atb980 = params["atb980"]?.toString()
        val flag = params["flag"]?.toString()
        val aae011 = params["aae011"]?.toString()
        try {
            val user = userRow(aae011) ?: return fail(err, "核销失败，原因为无法查询到经办人信息")
            var nSumCg = 0; var nSumSb = 0
            for (t in toks(atb980)) {
                val r98 = jdbc.queryForList("SELECT * FROM tb98 WHERE atb980=?::numeric", t.toLongOrNull()).firstOrNull()
                    ?: continue // 源: 查无→RAISE E_EXCEPTION→PRM_CODE:=OK 静默续
                if (flag == "1") {
                    if (s(r98["atb982"]) == "10") {
                        jdbc.update(
                            "UPDATE tb96 SET atb96z='2', atb96x=now() WHERE atb96z<>'0' AND atb960=?::numeric",
                            n(r98["tkey"]))
                    } else if (s(r98["atb982"]) == "20") {
                        val nCnt = jdbc.queryForObject(
                            """SELECT NVL(SUM(a.atb961),0)-NVL(SUM(a.atb962),0)-NVL(SUM(b.atb981),0)-NVL(?::numeric,0)
                               FROM tb96 a, tb98 b WHERE a.atb960=b.tkey AND b.aae114='1' AND a.atb960=?::numeric""",
                            BigDecimal::class.java, n(r98["atb981"]), n(r98["tkey"]))!!
                        if (nCnt.compareTo(BigDecimal.ZERO) <= 0) {
                            jdbc.update("UPDATE tb96 SET atb96z='2' WHERE atb96z='1' AND atb960=?::numeric", n(r98["tkey"]))
                        }
                    }
                    jdbc.update(
                        """UPDATE tb98 SET aae114='1', aae111=?, aae117=?, aae136=now(), aae119=?, aae120=?, aae122=?
                           WHERE atb980=?::numeric""",
                        user["aae011"], user["aae017"], user["aae019"], user["aae020"], user["aae022"], t.toLongOrNull())
                    nSumCg++
                } else if (flag == "2") {
                    var nCnt = 0L
                    if (s(r98["atb982"]) == "10") {
                        nCnt = jdbc.queryForObject(
                            """SELECT COUNT(1) FROM tc8m a, tb98 b, tb96 c WHERE a.atc8m3>='1'
                               AND b.tkey=c.atb960 AND a.atc937=c.atc937 AND a.atc931=c.aae002
                               AND a.atb930=c.atb930 AND b.atb980=?::numeric""",
                            Long::class.java, t.toLongOrNull())!!
                    }
                    if (nCnt > 0) {
                        nSumSb++
                        continue // 源: 行级 RAISE E_EXCEPTION → 行内 WHEN 捕获 PRM_CODE:=OK, 循环续行
                    }
                    jdbc.update(
                        """UPDATE tb98 SET aae114='0', aae111=?, aae117=?, aae136=now(), aae119=?, aae120=?, aae122=?
                           WHERE atb980=?::numeric""",
                        user["aae011"], user["aae017"], user["aae019"], user["aae020"], user["aae022"], t.toLongOrNull())
                    if (s(r98["atb982"]) == "10") {
                        jdbc.update("UPDATE tb96 SET atb96z='1', atb962=0 WHERE atb96z='2' AND atb960=?::numeric", n(r98["tkey"]))
                    }
                    nSumCg++
                } else {
                    return fail(err, "垫付审核失败，原因为：审核类别不正确")
                }
            }
            return fail(ok, "操作成功：${nSumCg}条；操作失败：${nSumSb}条，失败原因为工资已经进入发放流程，不能再操作")
        } catch (e: Exception) {
            return fail(err, "垫付失败，原因为：${em1(e)}")
        }
    }

    // ---------- PRC_垫付信息删除 (L889-923; 逻辑删 DSTATUS='-1', 铁律8 面) ----------
    fun dianfuXinxiShanchu(params: Map<String, Any?>): Map<String, Any?> {
        val atb980 = params["atb980"]?.toString()
        try {
            val r98 = jdbc.queryForList("SELECT * FROM tb98 WHERE atb980=?::numeric", atb980?.let { it.toLongOrNull() }).firstOrNull()
                ?: return fail(err, "删除垫付信息失败，原因为：未查询到垫付信息ORA-01403: 未找到任何数据")
            if (s(r98["aae114"]) == "1")
                return fail(err, "不符合删除条件，原因为：垫付信息已经审核通过")
            jdbc.update("UPDATE tb98 SET dstatus='-1' WHERE atb980=?::numeric", atb980?.let { it.toLongOrNull() })
            if (s(r98["atb982"]) == "10") {
                jdbc.update("UPDATE tb96 SET atb96z='1' WHERE atb96z='2' AND atb960=?::numeric", n(r98["tkey"]))
            }
            return fail(ok, "操作成功")
        } catch (e: Exception) {
            return fail(err, "垫付失败，原因为：${em1(e)}")
        }
    }


}

/** B6-4 财务核销族 /proc 注册面 10 件 + F_GET 两函数 (桥单 20261201-064) */
@Component
class TdFinFapiaoProc(private val c: TdFinanceCases) : ProcHandler {
    override fun procName() = "PKG_财务.PRC_发票申请"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.fapiaoShenqing(params)
}

@Component
class TdFinGrHexiaoProc(private val c: TdFinanceCases) : ProcHandler {
    override fun procName() = "PKG_财务.PRC_个人欠费核销"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.gerenQianfeiHexiao(params)
}

@Component
class TdFinQxGrHexiaoProc(private val c: TdFinanceCases) : ProcHandler {
    override fun procName() = "PKG_财务.PRC_取消个人核销"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.quxiaoGerenHexiao(params)
}

@Component
class TdFinDwHexiaoProc(private val c: TdFinanceCases) : ProcHandler {
    override fun procName() = "PKG_财务.PRC_单位欠费核销"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.danweiQianfeiHexiao(params)
}

@Component
class TdFinQxDwHexiaoProc(private val c: TdFinanceCases) : ProcHandler {
    override fun procName() = "PKG_财务.PRC_取消单位核销"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.quxiaoDanweiHexiao(params)
}

@Component
class TdFinYcxHexiaoProc(private val c: TdFinanceCases) : ProcHandler {
    override fun procName() = "PKG_财务.PRC_单位一次性核销"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.danweiYicixingHexiao(params)
}

@Component
class TdFinQxYcxProc(private val c: TdFinanceCases) : ProcHandler {
    override fun procName() = "PKG_财务.PRC_取消单位一次性核销"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.quxiaoDanweiYicixing(params)
}

@Component
class TdFinDfSqProc(private val c: TdFinanceCases) : ProcHandler {
    override fun procName() = "PKG_财务.PRC_单位垫付申请"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.danweiDianfuShenqing(params)
}

@Component
class TdFinDfShProc(private val c: TdFinanceCases) : ProcHandler {
    override fun procName() = "PKG_财务.PRC_单位垫付审核"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.danweiDianfuShenhe(params)
}

@Component
class TdFinDfScProc(private val c: TdFinanceCases) : ProcHandler {
    override fun procName() = "PKG_财务.PRC_垫付信息删除"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.dianfuXinxiShanchu(params)
}

@Component
class TdFinFGetMoneyProc(private val c: TdFinanceCases) : ProcHandler {
    override fun procName() = "F.F_GET_MONEY"
    override fun handle(params: Map<String, Any?>): Map<String, Any?> {
        val m = params["p_money"]?.toString()?.toBigDecimalOrNull()
        val i = params["p_index"]?.toString()?.toIntOrNull() ?: return mapOf("appCode" to -1, "errMsg" to "缺少 p_index")
        return mapOf("appCode" to 1, "errMsg" to null, "result" to c.fGetMoney(m, i))
    }
}

@Component
class TdFinFGetChdateProc(private val c: TdFinanceCases) : ProcHandler {
    override fun procName() = "F.F_GET_CHDATE"
    override fun handle(params: Map<String, Any?>): Map<String, Any?> {
        val d = params["p_date"]?.toString()
        val t = params["p_type"]?.toString()
        return mapOf("appCode" to 1, "errMsg" to null, "result" to c.fGetChdate(d, t))
    }
}

/** /proc 注册面 */
@Component
class TdFinanceGenProc(private val c: TdFinanceCases) : ProcHandler {
    override fun procName() = "PKG_财务.PRC_生成工资"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.shengchengGongzi(params)
}

@Component
class TdFinanceDanbiProc(private val c: TdFinanceCases) : ProcHandler {
    override fun procName() = "PKG_财务.PRC_单笔生成工资"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.danbiShengchengGongzi(params)
}

@Component
class TdRcpqCommonPjgzProc(private val c: TdFinanceCases) : ProcHandler {
    override fun procName() = "PKG_人才派遣公共.PRC_计算平均工资"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.jisuanPjgz(params)
}
