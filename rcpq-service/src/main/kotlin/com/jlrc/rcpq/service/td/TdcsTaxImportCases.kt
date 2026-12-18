package com.jlrc.rcpq.service.td

import com.jlrc.rcpq.service.proc.ProcHandler
import org.springframework.stereotype.Component
import org.springframework.transaction.annotation.Transactional
import org.springframework.transaction.interceptor.TransactionAspectSupport

/**
 * PKG_税务税收导入 3 过程（新立 BC-12 税收导入比对链, 桥单 20261130-050 B 部分）。
 * 源=rainbowpq work/pkg_all/PACKAGE_BODY_PKG_税务税收导入.sql L3-349:
 * - PRC_导入校验 (L3-120, 1参 ace100): 批级清洗(\r\n\t+空格, 无 x→X)→按 姓名+身份证+年份
 *   查 TC93 最新行(row_number rk=1 → ORDER BY atc930 DESC LIMIT 1)→s_date 必填+宽松格式→
 *   tc93_db(aae214='1') 重复导入拒绝→写 year 列+ACE10A; 批级聚合消息放 PRM_MSG。
 *   注: 源 substr(R.s_date,'0','4')=Oracle pos0 归 1=年份位; substr(s_date,'6','2')=月份位。
 * - PRC_导入提交 (L121-240, 2参 ace100+aae011): 只迭代 '3' 行→查 TC93('合同信息' 不同于校验
 *   的'工资信息')→重复拒绝→TC93_SS 按年+月+人+类别 DELETE→INSERT(SEQ_TC93_SS_id)。
 * - PRC_数据比对 (L241-349, 2参 year+aae011): TC93_SS(aae214 IS NULL) 按人分组→DELETE+重算
 *   TC93_db(SSJE=SUM 全年度行, ATC93D=SUM, BDCE=差, BDCE=0→ISBT='0', AAE214=0)→
 *   **逐行 COMMIT 在循环体内**(L343 A档怪癖——PG 单事务合并=铁律4/回执036 口径, 失败路径
 *   整批回滚较 Oracle 逐人提交更严格, 成功路径可观测一致)→TC90 查无/BBB002 未填: PRM_CODE=-1
 *   +拼接消息 **continue**(不中断其余人); TC93/AB01 查无=无局部处理器→整批 OTHERS -1。
 * 序列: SEQ_TC93_SS_id(在册)/SEQ_TC93_DB_id(本单建 1e7 地板)。
 */
@Component
class TdcsTaxImportCases(private val jdbcTemplate: org.springframework.jdbc.core.JdbcTemplate) {
    val ok = 1
    val err = -1

    private fun clean(v: String?): String? =
        v?.replace("\r", "")?.replace("\n", "")?.replace("\t", "")?.replace(" ", "")

    /** Oracle TO_DATE('yyyy-mm-dd') 宽松度对齐(桥单051 同款) */
    private fun parseDateLoose(s: String?): java.time.LocalDate {
        val v = (s ?: "").trim()
        for (p in listOf("uuuu-M-d", "uuuu/M/d", "uuuuMMdd")) {
            try {
                return java.time.LocalDate.parse(v, java.time.format.DateTimeFormatter.ofPattern(p)
                    .withResolverStyle(java.time.format.ResolverStyle.STRICT))
            } catch (e: Exception) { /* 试下一形态 */ }
        }
        throw java.time.format.DateTimeParseException("日期格式不正确", v, 0)
    }

    /** 姓名+身份证+年份(前4位) → TC93 最新行; 查无/年份空 → null */
    private fun latestTc93(aac003: String?, aac002: String?, year: String?): Map<String, Any?>? {
        if (year.isNullOrBlank()) return null
        return jdbcTemplate.queryForList(
            """SELECT * FROM tc93 WHERE atc930=(
                 SELECT atc930 FROM (SELECT row_number() OVER (ORDER BY atc930 DESC) rk, t.*
                                     FROM tc93 t WHERE aac003=? AND aac002=? AND aae002::text LIKE ?||'%') x
                 WHERE rk=1)""", aac003, aac002, year).firstOrNull()
    }

    private fun userRow(aae011: String): Map<String, Any?>? = jdbcTemplate.queryForList(
        "SELECT * FROM sys_org_user_unit WHERE aae011=?", aae011).firstOrNull()

    // ---------- PRC_导入校验 (L3-120) ----------

    @Transactional
    fun daoRuCheck(ace100: String): Map<String, Any?> {
        val ace = ace100.toLongOrNull() ?: return fail(err, "校验失败，原因为：批次号非数值")
        // 批级清洗(L15-30, 无 x→X)
        jdbcTemplate.update(
            """UPDATE tc93_ssbp SET aac003=REPLACE(REPLACE(REPLACE(REPLACE(aac003,CHR(13),''),CHR(10),''),CHR(9),''),' ',''),
               aac002=REPLACE(REPLACE(REPLACE(REPLACE(aac002,CHR(13),''),CHR(10),''),CHR(9),''),' ','')
               WHERE ace100=?""", ace)
        val rows = jdbcTemplate.queryForList(
            "SELECT * FROM tc93_ssbp WHERE (ace10a IS NULL OR ace10a IN ('0','2','3')) AND ace100=?", ace)
        var pass = 0
        var reject = 0
        for (rec in rows) {
            val id = (rec["id"] as Number).toLong()
            var nOk = "3"
            var msg: String? = null
            try {
                // TC93 最新行(先于 s_date 判空——源顺序如此, 年份空→LIKE 空→查无)
                val tc93 = latestTc93(rec["aac003"] as String?, rec["aac002"] as String?,
                    (rec["s_date"] as String?)?.take(4)?.ifBlank { null })
                ?: { nOk = "2"; msg = (msg ?: "") + "根据姓名和身份证未查询到工资信息|"; throw RuleE() }()
                val sDate = rec["s_date"] as String?
                if (sDate.isNullOrBlank()) {
                    nOk = "2"; msg = (msg ?: "") + "税款所属期必须填写|"; throw RuleE()
                }
                try { parseDateLoose(sDate) }
                catch (e: Exception) { nOk = "2"; msg = (msg ?: "") + "税款所属期格式不正确|"; throw RuleE() }
                val year = sDate.take(4)
                val cnt = jdbcTemplate.queryForObject(
                    """SELECT COUNT(1) FROM tc93_db WHERE aae002=?::numeric AND aac001=? AND aae214='1'""",
                    Int::class.java, year, tc93["aac001"])!!
                if (cnt > 0) {
                    nOk = "2"; msg = (msg ?: "") + "已确认数据，不允许重复导入|"; throw RuleE()
                }
                jdbcTemplate.update(
                    "UPDATE tc93_ssbp SET year=?, ace10a=?, ace10b=? WHERE id=?", year, nOk, msg, id)
                pass++
            } catch (e: RuleE) {
                jdbcTemplate.update("UPDATE tc93_ssbp SET ace10a=?, ace10b=? WHERE id=?", nOk, msg, id)
                reject++
            }
        }
        // 批级聚合(L98-115): N=全批, X=ace10a='3', Y=ace10a<>'3'(含 '1' 行)
        val agg = jdbcTemplate.queryForList(
            """SELECT COUNT(1) n,
               COALESCE(SUM(CASE WHEN ace10a='3' THEN 1 ELSE 0 END),0) x,
               COALESCE(SUM(CASE WHEN ace10a<>'3' THEN 1 ELSE 0 END),0) y
               FROM tc93_ssbp WHERE ace100=?""", ace).firstOrNull() ?: mapOf("n" to 0L, "x" to 0L, "y" to 0L)
        val msg = "校验完成，共导入【${agg["n"]}】条数据，其中【${agg["x"]}】条数据符合要求，【${agg["y"]}】条数据不符合要求！"
        return mapOf("appCode" to ok, "errMsg" to null as String?, "msg" to msg,
            "rows" to rows.size, "pass" to pass, "reject" to reject)
    }

    // ---------- PRC_导入提交 (L121-240) ----------

    @Transactional
    fun daoRuCommit(ace100: String, aae011: String): Map<String, Any?> {
        val ace = ace100.toLongOrNull() ?: return fail(err, "提交失败，原因为：批次号非数值")
        val rUser = userRow(aae011)
            ?: return fail(err, "查询经办人信息出错，错误信息：经办人不存在，请将错误信息发给维护工程师")
        val rows = jdbcTemplate.queryForList(
            "SELECT * FROM tc93_ssbp WHERE ace10a='3' AND ace100=?", ace)
        var pass = 0
        var reject = 0
        for (rec in rows) {
            val id = (rec["id"] as Number).toLong()
            var nOk = "1"
            var msg: String? = null
            try {
                val sDate = rec["s_date"] as String? ?: ""
                val tc93 = latestTc93(rec["aac003"] as String?, rec["aac002"] as String?, sDate.take(4).ifBlank { null })
                ?: { nOk = "2"; msg = (msg ?: "") + "根据姓名和身份证未查询到合同信息|"; throw RuleE() }()
                val cnt = jdbcTemplate.queryForObject(
                    "SELECT COUNT(1) FROM tc93_db WHERE aae002=?::numeric AND aac001=? AND aae214='1'",
                    Int::class.java, sDate.take(4), tc93["aac001"])!!
                if (cnt > 0) {
                    nOk = "2"; msg = (msg ?: "") + "已确认数据，不允许重复导入|"; throw RuleE()
                }
                jdbcTemplate.update(
                    "DELETE FROM tc93_ss WHERE year=? AND month=? AND aac001=? AND sslb=?",
                    sDate.take(4), sDate.substring(5, 7), tc93["aac001"], rec["sslb"])
                val tid = jdbcTemplate.queryForObject("SELECT nextval('seq_tc93_ss_id')", Long::class.java)!!
                try {
                    jdbcTemplate.update(
                        """INSERT INTO tc93_ss (id, aac003, aac002, year, month, sslb, ssje, aac001,
                           aae011, aae017, aae036, aae019, aae020, aae022) VALUES
                           (?,?,?,?,?,?,?,?,?,?,now(),?,?,?)""",
                        tid, tc93["aac003"], tc93["aac002"], sDate.take(4), sDate.substring(5, 7),
                        rec["sslb"], rec["ssje"], tc93["aac001"], aae011,
                        rUser["aae017"], rUser["aae019"], rUser["aae020"], rUser["aae022"])
                } catch (e: Exception) {
                    nOk = "2"; msg = (msg ?: "") + "记录税收信息失败|" + (e.message ?: ""); throw RuleE()
                }
                jdbcTemplate.update("UPDATE tc93_ssbp SET ace10a=?, ace10b=? WHERE id=?", nOk, msg, id)
                pass++
            } catch (e: RuleE) {
                jdbcTemplate.update("UPDATE tc93_ssbp SET ace10a=?, ace10b=? WHERE id=?", nOk, msg, id)
                reject++
            }
        }
        val agg = jdbcTemplate.queryForList(
            """SELECT COUNT(1) n,
               COALESCE(SUM(CASE WHEN ace10a='1' THEN 1 ELSE 0 END),0) x,
               COALESCE(SUM(CASE WHEN ace10a<>'1' THEN 1 ELSE 0 END),0) y
               FROM tc93_ssbp WHERE ace100=?""", ace).firstOrNull() ?: mapOf("n" to 0L, "x" to 0L, "y" to 0L)
        val msg = "提交完成，共导入【${agg["n"]}】条数据，其中【${agg["x"]}】条数据成功，【${agg["y"]}】条数据失败！"
        return mapOf("appCode" to ok, "errMsg" to null as String?, "msg" to msg,
            "rows" to rows.size, "pass" to pass, "reject" to reject)
    }

    // ---------- PRC_数据比对 (L241-349) ----------

    @Transactional
    fun shuJuBiDui(year: String, aae011: String): Map<String, Any?> {
        val rUser = userRow(aae011)
            ?: return fail(err, "查询经办人信息出错，错误信息：经办人不存在，请将错误信息发给维护工程师")
        var code = ok
        var msgs: String? = null
        var compared = 0
        val persons = jdbcTemplate.queryForList(
            """SELECT aac003, aac002 FROM tc93_ss WHERE year=? AND aae214 IS NULL
               GROUP BY aac003, aac002""", year)
        for (p in persons) {
            val aac003 = p["aac003"] as String?
            val aac002 = p["aac002"] as String?
            jdbcTemplate.update(
                "DELETE FROM tc93_db WHERE aac003=? AND aac002=? AND aae002=?::numeric",
                aac003, aac002, year)
            // 475/L47③: SUM 无行→NULL(旧税务税收导入包体 :276-282 `select sum(SSJE) into v_ssje`
            // 聚合恒返行·无匹配→NULL), 去 ?: ZERO 强转恢复 NULL 传播
            val vSsje = jdbcTemplate.query(
                "SELECT SUM(ssje) FROM tc93_ss WHERE year=? AND aac003=? AND aac002=?",
                { rs, _ -> rs.getBigDecimal(1) }, year, aac003, aac002).firstOrNull()
            // TC93 查无 = 源无局部处理器 → 整批 OTHERS -1(忠实)
            val tc93 = latestTc93(aac003, aac002, year)
                ?: throw IllegalStateException("比对失败，原因为：ORA-01403 (tc93 $aac003/$aac002)")
            val tc90 = jdbcTemplate.queryForList(
                "SELECT * FROM tc90 WHERE atc900=?", tc93["atc900"]).firstOrNull()
            if (tc90 == null) {
                code = err
                msgs = (msgs ?: "") + "未查询到" + (aac003 ?: "") + (aac002 ?: "") + "的合同信息|"
                continue
            }
            if (tc90["bbb002"] == null || (tc90["bbb002"] as String).isBlank()) { // Oracle ''=NULL
                code = err
                msgs = (msgs ?: "") + (aac003 ?: "") + "发放银行未填写|"
                continue
            }
            // 475/L47③: 同上(旧 :310-314 `select sum(ATC93D) into v_ATC93D` 无匹配→NULL), 去 ?: ZERO
            val vAtc93d = jdbcTemplate.query(
                "SELECT SUM(atc93d) FROM tc93 WHERE aac003=? AND aac002=? AND aae002::text LIKE ?||'%'",
                { rs, _ -> rs.getBigDecimal(1) }, aac003, aac002, year).firstOrNull()
            val ab01 = jdbcTemplate.queryForList(
                "SELECT * FROM ab01 WHERE aab001=?", tc93["aab001"]).firstOrNull()
                ?: throw IllegalStateException("比对失败，原因为：ORA-01403 (ab01 aab001=${tc93["aab001"]})")
            // 475/L47③: 直减 NULL 传播(旧 :331 `BDCE := v_ssje - v_ATC93D`·任一 NULL→BDCE NULL),
            // 原双侧 ?: ZERO 强转使 bdce 恒非 NULL=比对结论可翻转(档案 §六③·fb-r2 F1-F3 坐实)
            val bdce = if (vSsje == null || vAtc93d == null) null
                else vSsje.subtract(vAtc93d)
            val id = jdbcTemplate.queryForObject("SELECT nextval('seq_tc93_db_id')", Long::class.java)!!
            jdbcTemplate.update(
                """INSERT INTO tc93_db (id, aac003, aac002, aae002, atb900, atb930, atb931, aac001,
                   bbb001, bbb002, aaa030, aaa031, atc93d, ssje, bdce, isbt, aae214,
                   aae011, aae017, aae036, aae019, aae020, aae022) VALUES
                   (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,now(),?,?,?)""",
                id, tc93["aac003"], tc93["aac002"], year.toLongOrNull(), tc93["atb900"], tc93["atb930"],
                tc93["atb931"], tc93["aac001"], tc90["bbb001"], tc90["bbb002"],
                ab01["aaa030"], ab01["aaa031"], vAtc93d, vSsje, bdce,
                if (bdce != null && bdce.compareTo(java.math.BigDecimal.ZERO) == 0) "0" else null, // 旧 :332-334 BDCE=0 置 ISBT·对 NULL 不置位(勿兜 0)
                0, aae011, rUser["aae017"], rUser["aae019"], rUser["aae020"], rUser["aae022"])
            // 源 L343 逐行 COMMIT: PG 单事务合并(铁律4, 回执036 口径)
            compared++
        }
        return mapOf("appCode" to code, "errMsg" to msgs,
            "compared" to compared, "persons" to persons.size)
    }

    private class RuleE : Exception()

    // 单445 M53 顺手收口: 本文件 fail 点全在写前(排查无恙如实并记), 表达式体仍属坏味道,
    // 随族统一为带回滚样板(无害)。
    private fun fail(code: Int, msg: String): Map<String, Any?> {
        if (code < 1) TransactionAspectSupport.currentTransactionStatus().setRollbackOnly()
        return mapOf("appCode" to code, "errMsg" to msg)
    }
}

/** ---------- /proc 注册面（PKG_税务税收导入 3 过程, 桥单 20261130-050 B 部分） ---------- */
@Component
class TdcTaxImportCheckProc(private val c: TdcsTaxImportCases) : ProcHandler {
    override fun procName() = "PKG_税务税收导入.PRC_导入校验"
    override fun handle(params: Map<String, Any?>): Map<String, Any?> {
        val ace100 = params["ace100"]?.toString() ?: return mapOf("appCode" to -1, "errMsg" to "缺少 ace100")
        return c.daoRuCheck(ace100)
    }
}

@Component
class TdcTaxImportCommitProc(private val c: TdcsTaxImportCases) : ProcHandler {
    override fun procName() = "PKG_税务税收导入.PRC_导入提交"
    override fun handle(params: Map<String, Any?>): Map<String, Any?> {
        val ace100 = params["ace100"]?.toString() ?: return mapOf("appCode" to -1, "errMsg" to "缺少 ace100")
        val aae011 = params["aae011"]?.toString() ?: return mapOf("appCode" to -1, "errMsg" to "缺少 aae011")
        return c.daoRuCommit(ace100, aae011)
    }
}

@Component
class TdcTaxImportCompareProc(private val c: TdcsTaxImportCases) : ProcHandler {
    override fun procName() = "PKG_税务税收导入.PRC_数据比对"
    override fun handle(params: Map<String, Any?>): Map<String, Any?> {
        val year = params["year"]?.toString() ?: return mapOf("appCode" to -1, "errMsg" to "缺少 year")
        val aae011 = params["aae011"]?.toString() ?: return mapOf("appCode" to -1, "errMsg" to "缺少 aae011")
        return c.shuJuBiDui(year, aae011)
    }
}
