package com.jlrc.rcpq.service.td

import com.jlrc.rcpq.service.proc.ProcHandler
import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.stereotype.Component
import org.springframework.transaction.annotation.Transactional
import org.springframework.transaction.interceptor.TransactionAspectSupport
import java.math.BigDecimal

/**
 * PKG_RCPQ_FZ 五件(桥单 20261130-060 B6-2, 源=scripts/db/work/audit_PKG_RCPQ_FZ.sql):
 * - PRC_PASS_JS(L1878): AC10(aac101='2' AND atc9t4='2' AND atc900) 置 atc9t4
 * - PRC_CONFIRM_TJ02(L1897): lb1 tj02 ISLOCK='1'+审计五件→TC8U INSERT SELECT(tj02 atc930=0 汇总行×
 *   v_ab01 表头拼合; atc8u7: atc937='1' 且 tc8u_cs(MONTH_BEG=基准月 怪癖面) count>0→'3' else 0)→
 *   PRO_INS_TC8UMX(TdSettleMisc 复用)→atc937='1' 时 tc8u_cs.JINESUM+=atj029(MONTH_BEG<=月<=MONTH_END);
 *   lb2 tj02 清审计→DELETE tc8u RETURNING(atc8u0/atj029)→DELETE tc8umx→JINESUM-=;
 *   err '费用清单确认出错，错误信息：…'
 * - PRC_CHANGE_BASE(L1602): **整体注释死过程——活体=纯 no-op apcode=1**(A 档怪癖照抄+记录)
 * - PRC_GENERATE_TFMX(L1357): **同上, 活体=纯 no-op**(A 档怪癖照抄+记录)
 * - PRC_CREATE_CS(L4437): 费用测算(tc8u_cs 重建+tj02_cs 逐行×N_MONTHS+调金额行+末次测算差值行
 *   flag='2'+汇总行 flag='1'; tb93_cbj 残保金; **MONTH_BEG<=基准月>=基准月 同月面照抄于 CONFIRM_TJ02**;
 *   N_CNT=0→'无基准数据!'; 月序错→'测算开始年月与测算结束年月关系不正确')
 */
@Component
class TdFzCases(
    private val jdbc: JdbcTemplate,
    private val s: TdSettleSupport,
    private val misc: TdSettleMisc,
) {
    private val ok = 1
    private val err = -1

    private fun fail(ap: Int, msg: String?): Map<String, Any?> {
        if (ap < 1) TransactionAspectSupport.currentTransactionStatus().setRollbackOnly()
        return mapOf("appCode" to ap, "errMsg" to msg)
    }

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

    // ---------- PRC_PASS_JS ----------
    fun passJs(params: Map<String, Any?>): Map<String, Any?> {
        try {
            jdbc.update(
                """UPDATE ac10 SET atc9t4=? WHERE aac101='2' AND atc9t4='2'
                   AND atc900=?::numeric""",
                params["atc9t4"]?.toString(), params["atc900"]?.toString())
            return fail(ok, null)
        } catch (e: Exception) {
            return fail(err, "生成基数调整补贴明细出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    // ---------- PRC_CONFIRM_TJ02 ----------
    fun confirmTj02(params: Map<String, Any?>): Map<String, Any?> {
        val atb930 = params["atb930"]?.toString()
        val atc931 = params["atc931"]?.toString()
        val atc937 = params["atc937"]?.toString()
        val aae002 = params["aae002"]?.toString()
        val lb = params["lb"]?.toString()
        val aae011 = params["aae011"]?.toString()
        try {
            val user = jdbc.queryForList("SELECT * FROM sys_org_user_unit WHERE aae011=?", aae011)
                .firstOrNull() ?: throw RuntimeException("ORA-01403: 未找到任何数据")
            val dw = jdbc.queryForList("SELECT * FROM v_ab01_tb90_tb93 WHERE atb930=?::numeric", atb930)
                .firstOrNull() ?: throw RuntimeException("ORA-01403: 未找到任何数据")
            if (lb == "1") {
                jdbc.update(
                    """UPDATE tj02 SET islock='1', aae211=?, aae217=?, aae236=now(),
                       aae219=?, aae220=?, aae222=? WHERE atc937=?
                       AND aae002=?::numeric AND atb930=?::numeric""",
                    user["aae011"], user["aae017"], user["aae019"], user["aae020"], user["aae022"],
                    atc937, aae002, atb930)
                val atc8u0 = jdbc.queryForObject("SELECT nextval('seq_tc8u_atc8u0')", Long::class.java)
                var atc8u7: Any = 0 // 源 V_ATC8U7 := 0(数值面)
                if (atc937 == "1") {
                    val cnt = jdbc.queryForObject(
                        """SELECT COUNT(1) FROM tc8u_cs WHERE flag='1' AND atc8u7='1'
                           AND month_beg<=?::numeric AND month_beg>=?::numeric AND atb930=?::numeric""",
                        Long::class.java, aae002, aae002, atb930)!!
                    if (cnt > 0) atc8u7 = "3"
                }
                jdbc.update(
                    """INSERT INTO tc8u (atc8u0, atb930, atb931, aab001, aab004, atb934, atb90ac,
                       atc931, atc932, atc937, aae002, atj022, caa002, caa001, bba000, baa000,
                       bba100, baa100, caa101, caa102, atb90z, atj028, atc9p5, atj029,
                       aae011, aae017, aae036, aae019, aae020, aae022, atc8u7, atj025,
                       atc8u3, atc8u4, atc8u5, atc8u1, atc8u8, atc8u9)
                       SELECT ?, atb930, atb931, ?, ?, ?, ?, atc931, atc932, atc937, aae002,
                       atj022, caa002, caa001, bba000, baa000, bba100, baa100, caa101, caa102,
                       atb90z, atj028, atc9p5, atj029, ?, ?, now(), ?, ?, ?, ?, atj025,
                       0, atj029, '1', '0', '01', '01'
                       FROM tj02 WHERE atc930=0 AND atc937=?
                       AND aae002=?::numeric AND atb930=?::numeric""",
                    atc8u0, dw["aab001"], dw["aab004"], dw["atb934"], dw["atb90ac"],
                    user["aae011"], user["aae017"], user["aae019"], user["aae020"], user["aae022"],
                    atc8u7, atc937, aae002, atb930)
                misc.insTc8umx(atc8u0)
                if (atc937 == "1") {
                    val atj029 = jdbc.queryForObject(
                        """SELECT atj029 FROM tj02 WHERE atc930=0 AND atc937=?
                           AND aae002=?::numeric AND atb930=?::numeric""", BigDecimal::class.java,
                        atc937, aae002, atb930)
                    val recs = jdbc.queryForList(
                        """SELECT id FROM tc8u_cs WHERE month_beg<=?::numeric
                           AND month_end>=?::numeric AND flag='1' AND atb930=?::numeric""",
                        aae002, aae002, atb930)
                    for (rec in recs) {
                        jdbc.update(
                            "UPDATE tc8u_cs SET jinesum=COALESCE(jinesum,0)+? WHERE id=?",
                            atj029, rec["id"])
                    }
                }
            } else {
                jdbc.update(
                    """UPDATE tj02 SET islock='0', aae211=NULL, aae217=NULL, aae236=NULL,
                       aae219=NULL, aae220=NULL, aae222=NULL WHERE atc937=?
                       AND aae002=?::numeric AND atb930=?::numeric""",
                    atc937, aae002, atb930)
                // DELETE RETURNING(多行时旧面 RETURNING INTO 标量抛错; PG 取首行=单行常形)
                val ret = jdbc.queryForList(
                    """DELETE FROM tc8u WHERE atc937=? AND aae002=?::numeric
                       AND atb930=?::numeric RETURNING atc8u0, atj029""",
                    atc937, aae002, atb930).firstOrNull()
                if (ret != null) {
                    jdbc.update("DELETE FROM tc8umx WHERE atc8u0=?::numeric", ret["atc8u0"])
                    if (atc937 == "1") {
                        val recs = jdbc.queryForList(
                            """SELECT id FROM tc8u_cs WHERE month_beg<=?::numeric
                               AND month_end>=?::numeric AND flag='1' AND atb930=?::numeric""",
                            aae002, aae002, atb930)
                        for (rec in recs) {
                            jdbc.update(
                                "UPDATE tc8u_cs SET jinesum=COALESCE(jinesum,0)-? WHERE id=?",
                                ret["atj029"], rec["id"])
                        }
                    }
                }
            }
            return fail(ok, null)
        } catch (e: Exception) {
            return fail(err, "费用清单确认出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    // ---------- PRC_CHANGE_BASE: 整体注释死过程 → 纯 no-op(A 档怪癖照抄) ----------
    fun changeBase(params: Map<String, Any?>): Map<String, Any?> = fail(ok, null) +
        mapOf("num" to null as String?)

    // ---------- PRC_GENERATE_TFMX: 同上 no-op ----------
    fun generateTfmx(params: Map<String, Any?>): Map<String, Any?> = fail(ok, null)

    // ---------- PRC_CREATE_CS (L4437-4874) ----------
    fun createCs(params: Map<String, Any?>): Map<String, Any?> {
        val atb930 = params["atb930"]?.toString()
        val aae002 = params["aae002"]?.toString()
        val monthBeg = params["month_beg"]?.toString()
        val monthEnd = params["month_end"]?.toString()
        val aae011 = params["aae011"]?.toString()
        val money = params["money"]?.toString()
        try {
            val user = jdbc.queryForList("SELECT * FROM sys_org_user_unit WHERE aae011=?", aae011)
                .firstOrNull() ?: throw RuntimeException("ORA-01403: 未找到任何数据")
            val tb93 = jdbc.queryForList("SELECT * FROM v_ab01_tb90_tb93 WHERE atb930=?::numeric", atb930)
                .firstOrNull() ?: throw RuntimeException("ORA-01403: 未找到任何数据")
            val cbj = jdbc.queryForList(
                """SELECT COALESCE(atb90z_1,0) z1, COALESCE(atb90z_2,0) z2 FROM tb93_cbj
                   WHERE aae001=?::numeric AND atb930=?::numeric""",
                aae002?.let { if (it.length >= 4) it.substring(0, 4) else it }, atb930).firstOrNull()
            val z1 = cbj?.get("z1") as? BigDecimal ?: BigDecimal.ZERO
            val z2 = cbj?.get("z2") as? BigDecimal ?: BigDecimal.ZERO
            val atb90y = jdbc.queryForList("SELECT atb90y FROM tb93 WHERE atb930=?::numeric", atb930)
                .firstOrNull()?.get("atb90y") ?: "0"
            // MONTHS_BETWEEN(月序差)+1; 格式错时 Oracle 抛→外层; PG 用解析失败即异常同判
            val bm = monthBeg?.let { it.toBigDecimalOrNull() } ?: throw RuntimeException("ORA-01843: 无效的月份")
            val em = monthEnd?.let { it.toBigDecimalOrNull() } ?: throw RuntimeException("ORA-01843: 无效的月份")
            val nMonths = (em.toInt() / 100 * 12 + em.toInt() % 100) - (bm.toInt() / 100 * 12 + bm.toInt() % 100) + 1
            jdbc.update(
                """DELETE FROM tj02_cs WHERE id_cs IN (SELECT id FROM tc8u_cs
                   WHERE aae002=?::numeric AND month_beg=?::numeric AND month_end=?::numeric
                   AND atb930=?::numeric)""", aae002, monthBeg, monthEnd, atb930)
            jdbc.update(
                """DELETE FROM tc8u_cs WHERE aae002=?::numeric AND month_beg=?::numeric
                   AND month_end=?::numeric AND atb930=?::numeric""",
                aae002, monthBeg, monthEnd, atb930)
            var prmId: Long? = null
            if (nMonths > 0) {
                val cnt = jdbc.queryForObject(
                    """SELECT COUNT(1) FROM tj02 WHERE atc930>0 AND islock='1' AND atc937='1'
                       AND atj02e='0' AND aae002=?::numeric AND atb930=?::numeric""",
                    Long::class.java, aae002, atb930)!!
                if (cnt > 0) {
                    val idCs = jdbc.queryForObject("SELECT nextval('seq_tc8u_cs_id')", Long::class.java)
                    prmId = idCs
                    val csCols = listOf(
                        "atj025", "atj029", "atc933", "atj021", "atj022", "aaa301", "baa001", "bba001",
                        "baa003", "bba003", "baa002", "bba002", "bba005", "bba004", "aaa303", "caa002",
                        "caa001", "atj023", "atj024", "atj026", "atj027", "atc93s", "atb90z", "atj028",
                        "aab004", "atb90k", "atb90l", "atb90m", "atb90n", "atb90o", "atb90s",
                        "atb90k_", "atb90l_", "atb90m_", "atb90s_", "atj02a", "atj02b", "atj02c", "atj02d",
                        "bba000", "baa000", "bba100", "baa100", "caa101", "caa102", "atc9p5")
                    val recs = jdbc.queryForList(
                        """SELECT * FROM tj02 WHERE atc930>0 AND islock='1' AND atj02e='0'
                           AND aae002=?::numeric AND atb930=?::numeric AND tj02lb<>'8'
                           AND atc930 IN (SELECT atc930 FROM tc93 WHERE atc930=tj02.atc930 AND atc93w='0')""",
                        aae002, atb930)
                    val nm = BigDecimal(nMonths)
                    // 旧体活证(桥单060): R_TB93.ATB90A 为 NULL 时 PL/SQL NULL 传播→per-row ATJ029/ATJ028 落 NULL
                    // (汇总 SUM=NULL→0, 终值=仅 CBJ 面)——此处 NULL 不得兜 0
                    val tb90a: BigDecimal? = tb93["atb90a"] as? BigDecimal
                        ?: tb93["atb90a"]?.toString()?.toBigDecimalOrNull()
                    for (rec in recs) {
                        val row = linkedMapOf<String, Any?>(
                            "id" to jdbc.queryForObject("SELECT nextval('seq_tj02_cs_id')", Long::class.java),
                            "id_cs" to idCs, "aae002" to aae002?.toBigDecimal(),
                            "month_beg" to monthBeg?.toBigDecimal(), "month_end" to monthEnd?.toBigDecimal(),
                            "atc930" to rec["atc930"], "atb930" to atb930?.toBigDecimal(),
                            "atb931" to tb93["atb931"], "aac001" to rec["aac001"],
                            "aac002" to rec["aac002"], "aac003" to rec["aac003"])
                        val n = { v: Any? -> v as? BigDecimal ?: (v?.toString()?.toBigDecimalOrNull() ?: BigDecimal.ZERO) }
                        if (atb90y == "1") {
                            row["atj025"] = n(rec["atj022"]).subtract(n(rec["caa102"])).subtract(n(rec["baa100"]))
                                .multiply(nm).add(n(rec["caa001"]).multiply(nm)).add(n(rec["bba000"]).multiply(nm))
                                .add(n(rec["bba100"])).add(n(rec["caa101"]))
                                .add(n(rec["caa102"])).add(n(rec["baa100"]))
                            row["atj029"] = tb90a?.let {
                                n(rec["atj022"]).subtract(n(rec["caa102"])).subtract(n(rec["baa100"]))
                                    .multiply(nm).add(n(rec["atj024"]).multiply(nm)).add(n(rec["atj027"]))
                                    .add(n(rec["atj026"])).add(n(rec["atc93s"]))
                                    .add(n(rec["atb90z"]).multiply(nm)).add(n(rec["atj028"]))
                                    .add(it.multiply(nm.subtract(BigDecimal.ONE)))
                                    .add(n(rec["atc9p5"]).multiply(nm))
                            }
                        } else {
                            row["atj025"] = n(rec["caa102"]).add(n(rec["baa100"]))
                                .add(n(rec["caa002"]).multiply(nm)).add(n(rec["baa000"]).multiply(nm))
                                .add(n(rec["caa001"]).multiply(nm)).add(n(rec["bba000"]).multiply(nm))
                                .add(n(rec["bba100"])).add(n(rec["caa101"]))
                            row["atj029"] = tb90a?.let {
                                n(rec["atj023"]).multiply(nm).add(n(rec["atj024"]).multiply(nm))
                                    .add(n(rec["atj026"])).add(n(rec["atj027"]))
                                    .add(n(rec["atb90z"]).multiply(nm)).add(n(rec["atj028"]))
                                    .add(it.multiply(nm.subtract(BigDecimal.ONE)))
                                    .add(n(rec["atc9p5"]).multiply(nm))
                            }
                        }
                        row["atc933"] = n(rec["atc933"]).multiply(nm)
                        row["atj021"] = rec["atj021"]
                        for (c in csCols) {
                            if (row.containsKey(c)) continue // atj025/atj029 已设
                            if (c in listOf("aaa301", "atj021", "atj026", "atj027", "atc93s", "aab004",
                                    "atb90k", "atb90l", "atb90m", "atb90n", "atb90o", "atb90s", "atb90k_",
                                    "atb90l_", "atb90m_", "atb90s_", "atj02a", "atj02b", "atj02c", "atj02d",
                                    "bba000", "baa000", "bba100", "baa100", "caa101", "caa102", "atc9p5")) {
                                row[c] = rec[c]
                            } else {
                                row[c] = n(rec[c]).multiply(nm) // ×N_MONTHS 面
                            }
                        }
                        row["atj028"] = tb90a?.let { n(rec["atj028"]).add(it.multiply(nm.subtract(BigDecimal.ONE))) }
                        s.insertRow("tj02_cs", row)
                    }
                    // 调整金额行
                    if ((money?.toBigDecimalOrNull() ?: BigDecimal.ZERO) != BigDecimal.ZERO) {
                        val adj = linkedMapOf<String, Any?>(
                            "id" to jdbc.queryForObject("SELECT nextval('seq_tj02_cs_id')", Long::class.java),
                            "id_cs" to idCs, "aae002" to aae002?.toBigDecimal(),
                            "month_beg" to monthBeg?.toBigDecimal(), "month_end" to monthEnd?.toBigDecimal(),
                            "atc930" to 1, "atj029" to money?.toBigDecimal())
                        s.insertRow("tj02_cs", adj)
                    }
                    // 末次测算差值面
                    val last = jdbc.queryForList(
                        """SELECT * FROM tc8u_cs WHERE id=(SELECT MAX(id) FROM tc8u_cs
                           WHERE flag='1' AND atb930=?::numeric)""", atb930).singleOrNull()
                    if (last != null) {
                        // 汇总 tj02(MONTH_BEG<=月<=MONTH_END, TJ02LB 1/2) vs last 各列
                        val sums = jdbc.queryForList(
                            """SELECT COALESCE(SUM(COALESCE(atc933,0)),0) atc933,
                               COALESCE(SUM(COALESCE(atj022,0)),0) atj022,
                               COALESCE(SUM(COALESCE(baa001,0)),0) baa001, COALESCE(SUM(COALESCE(bba001,0)),0) bba001,
                               COALESCE(SUM(COALESCE(baa003,0)),0) baa003, COALESCE(SUM(COALESCE(bba003,0)),0) bba003,
                               COALESCE(SUM(COALESCE(baa002,0)),0) baa002, COALESCE(SUM(COALESCE(bba002,0)),0) bba002,
                               COALESCE(SUM(COALESCE(bba005,0)),0) bba005, COALESCE(SUM(COALESCE(bba004,0)),0) bba004,
                               COALESCE(SUM(COALESCE(caa002,0)),0) caa002, COALESCE(SUM(COALESCE(caa001,0)),0) caa001,
                               COALESCE(SUM(COALESCE(atj023,0)),0) atj023, COALESCE(SUM(COALESCE(atj024,0)),0) atj024,
                               COALESCE(SUM(COALESCE(atj025,0)),0) atj025, COALESCE(SUM(COALESCE(atj026,0)),0) atj026,
                               COALESCE(SUM(COALESCE(atj027,0)),0) atj027, COALESCE(SUM(COALESCE(atc93s,0)),0) atc93s,
                               COALESCE(SUM(COALESCE(atb90z,0)),0) atb90z, COALESCE(SUM(COALESCE(atj028,0)),0) atj028,
                               COALESCE(SUM(COALESCE(atj029,0)),0) atj029,
                               COALESCE(SUM(COALESCE(bba000,0)),0) bba000, COALESCE(SUM(COALESCE(baa000,0)),0) baa000,
                               COALESCE(SUM(COALESCE(bba100,0)),0) bba100, COALESCE(SUM(COALESCE(baa100,0)),0) baa100,
                               COALESCE(SUM(COALESCE(caa101,0)),0) caa101, COALESCE(SUM(COALESCE(caa102,0)),0) caa102,
                               COALESCE(SUM(COALESCE(atc9p5,0)),0) atc9p5
                               FROM tj02 WHERE islock='1' AND aae002>=?::numeric AND aae002<=?::numeric
                               AND atb930=?::numeric AND tj02lb IN ('1','2')
                               AND atc930 IN (SELECT atc930 FROM tc93 WHERE atc930=tj02.atc930 AND atc93w='0')""",
                            last["month_beg"], last["month_end"], atb930).firstOrNull()
                        val diffCols = listOf("atc933", "atj022", "baa001", "bba001", "baa003", "bba003",
                            "baa002", "bba002", "bba005", "bba004", "caa002", "caa001", "atj023", "atj024",
                            "atj025", "atj026", "atj027", "atc93s")
                        if ((sums?.get("bba001") as? BigDecimal) != (last["bba001"] as? BigDecimal) &&
                            (last["atj029"] as? BigDecimal) != (sums?.get("atj029") as? BigDecimal)
                        ) {
                            val dv = linkedMapOf<String, Any?>(
                                "id" to jdbc.queryForObject("SELECT nextval('seq_tc8u_cs_id')", Long::class.java),
                                "atb930" to atb930?.toBigDecimal(), "month_beg" to monthBeg?.toBigDecimal(),
                                "month_end" to monthEnd?.toBigDecimal(), "aae002" to aae002?.toBigDecimal(),
                                "atb90z" to BigDecimal.ZERO, "flag" to "2",
                                "atb931" to tb93["atb931"], "aab001" to tb93["aab001"], "aab004" to tb93["aab004"],
                                "aae011" to user["aae011"], "aae017" to user["aae017"], "aae036" to s.now(),
                                "aae019" to user["aae019"], "aae020" to user["aae020"], "aae022" to user["aae022"])
                            val n = { v: Any? -> v as? BigDecimal ?: (v?.toString()?.toBigDecimalOrNull() ?: BigDecimal.ZERO) }
                            for (c in diffCols) dv[c] = n(sums?.get(c)).subtract(n(last[c]))
                            dv["atj028"] = n(sums?.get("atj028")).subtract(n(last["atj028"]))
                            dv["atj029"] = n(sums?.get("atj025")).subtract(n(last["atj025"]))
                                .add(n(sums?.get("atj028")).subtract(n(last["atj028"])))
                            for (c in listOf("bba000", "baa000", "bba100", "baa100", "caa101", "caa102", "atc9p5"))
                                dv[c] = n(sums?.get(c)).subtract(n(last[c]))
                            s.insertRow("tc8u_cs", dv)
                        }
                    }
                    if (z1 > BigDecimal.ZERO) { /* ATB90Z_CBJ = z1 * N_MONTHS — 进汇总残保金 */ }
                    val cbjZ = if (z1 > BigDecimal.ZERO) z1.multiply(BigDecimal(nMonths)) else BigDecimal.ZERO
                    val minusAgg = jdbc.queryForList(
                        """SELECT COALESCE(SUM(COALESCE(atc933,0)),0) atc933, COALESCE(SUM(COALESCE(atj022,0)),0) atj022,
                           COALESCE(SUM(COALESCE(baa001,0)),0) baa001, COALESCE(SUM(COALESCE(bba001,0)),0) bba001,
                           COALESCE(SUM(COALESCE(baa003,0)),0) baa003, COALESCE(SUM(COALESCE(bba003,0)),0) bba003,
                           COALESCE(SUM(COALESCE(baa002,0)),0) baa002, COALESCE(SUM(COALESCE(bba002,0)),0) bba002,
                           COALESCE(SUM(COALESCE(bba005,0)),0) bba005, COALESCE(SUM(COALESCE(bba004,0)),0) bba004,
                           COALESCE(SUM(COALESCE(caa002,0)),0) caa002, COALESCE(SUM(COALESCE(caa001,0)),0) caa001,
                           COALESCE(SUM(COALESCE(atj023,0)),0) atj023, COALESCE(SUM(COALESCE(atj024,0)),0) atj024,
                           COALESCE(SUM(COALESCE(atj025,0)),0) atj025, COALESCE(SUM(COALESCE(atj026,0)),0) atj026,
                           COALESCE(SUM(COALESCE(atj027,0)),0) atj027, COALESCE(SUM(COALESCE(atc93s,0)),0) atc93s,
                           COALESCE(SUM(COALESCE(atb90z,0)),0) atb90z, COALESCE(SUM(COALESCE(atj028,0)),0) atj028,
                           COALESCE(SUM(COALESCE(atj029,0)),0) atj029,
                           COALESCE(SUM(COALESCE(bba000,0)),0) bba000, COALESCE(SUM(COALESCE(baa000,0)),0) baa000,
                           COALESCE(SUM(COALESCE(bba100,0)),0) bba100, COALESCE(SUM(COALESCE(baa100,0)),0) baa100,
                           COALESCE(SUM(COALESCE(caa101,0)),0) caa101, COALESCE(SUM(COALESCE(caa102,0)),0) caa102,
                           COALESCE(SUM(COALESCE(atc9p5,0)),0) atc9p5
                           FROM tj02_cs WHERE id_cs=?""", idCs).firstOrNull()
                    val n = { v: Any? -> v as? BigDecimal ?: (v?.toString()?.toBigDecimalOrNull() ?: BigDecimal.ZERO) }
                    val sumRow = linkedMapOf<String, Any?>(
                        "aae011" to user["aae011"], "aae017" to user["aae017"], "aae036" to s.now(),
                        "aae019" to user["aae019"], "aae020" to user["aae020"], "aae022" to user["aae022"],
                        "aae002" to aae002?.toBigDecimal(), "atb931" to tb93["atb931"],
                        "atb930" to tb93["atb930"], "aab001" to tb93["aab001"], "aab004" to tb93["aab004"],
                        "month_beg" to monthBeg?.toBigDecimal(), "month_end" to monthEnd?.toBigDecimal(),
                        "atc8u7" to "0", "atc8u9" to "01", "jinesum" to BigDecimal.ZERO, "flag" to "1")
                    // 汇总=SUM(tj02_cs)+minus 差值(残保金/费用合计再+cbj)
                    for (c in listOf("atc933", "atj022", "baa001", "bba001", "baa003", "bba003", "baa002",
                            "bba002", "bba005", "bba004", "caa002", "caa001", "atj023", "atj024", "atj025",
                            "atj026", "atj027", "atc93s", "atj028", "bba000", "baa000", "bba100", "baa100",
                            "caa101", "caa102", "atc9p5")) {
                        sumRow[c] = n(minusAgg?.get(c))
                    }
                    sumRow["atb90z"] = n(minusAgg?.get("atb90z")).add(cbjZ)
                    sumRow["atj029"] = n(minusAgg?.get("atj029")).add(cbjZ)
                    sumRow["id"] = idCs
                    s.insertRow("tc8u_cs", sumRow)
                } else {
                    return fail(err, "无基准数据!")
                }
            } else {
                return fail(err, "测算开始年月与测算结束年月关系不正确")
            }
            return fail(ok, null) + mapOf("id" to prmId)
        } catch (e: Exception) {
            return fail(err, "生成费用测算数据出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }
}

/** 五个 /proc 注册面(PKG_RCPQ_FZ) */
@Component
class TdFzPassJsProc(private val c: TdFzCases) : ProcHandler {
    override fun procName() = "PKG_RCPQ_FZ.PRC_PASS_JS"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.passJs(params)
}

@Component
class TdFzConfirmTj02Proc(private val c: TdFzCases) : ProcHandler {
    override fun procName() = "PKG_RCPQ_FZ.PRC_CONFIRM_TJ02"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.confirmTj02(params)
}

@Component
class TdFzChangeBaseProc(private val c: TdFzCases) : ProcHandler {
    override fun procName() = "PKG_RCPQ_FZ.PRC_CHANGE_BASE"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.changeBase(params)
}

@Component
class TdFzCreateCsProc(private val c: TdFzCases) : ProcHandler {
    override fun procName() = "PKG_RCPQ_FZ.PRC_CREATE_CS"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.createCs(params)
}

@Component
class TdFzGenerateTfmxProc(private val c: TdFzCases) : ProcHandler {
    override fun procName() = "PKG_RCPQ_FZ.PRC_GENERATE_TFMX"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.generateTfmx(params)
}
