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
