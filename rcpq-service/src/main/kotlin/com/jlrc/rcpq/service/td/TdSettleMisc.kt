package com.jlrc.rcpq.service.td

import com.jlrc.rcpq.service.calc.CalcProcs
import com.jlrc.rcpq.service.calc.InsuranceCalcEngine
import com.jlrc.rcpq.service.proc.ProcHandler
import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.stereotype.Component
import org.springframework.transaction.annotation.Transactional
import org.springframework.transaction.interceptor.TransactionAspectSupport
import java.math.BigDecimal
import java.math.RoundingMode

/**
 * PKG_费用结算 六件(桥单 20261130-060 B6-2, 源=work/pkg_all/PACKAGE_BODY_PKG_费用结算.sql) + 两内部依赖:
 * - PRC_单笔重新结算(L2406): 单行版费用结算(bc09 已移植批量面 TdSettleCalc — 计算核同源不重做, 逐字移植本面);
 *   gate 月确认→'【atb931】月费用清单已确认，无法重新结算'; tc90.atb930 失配→删该 tc93 行;
 *   **源 bug 照抄: R_TB93 无 SELECT INTO(恒 NULL)→保险代理(AAE00P='5')档位恒走固定额度支**;
 *   N_CNT_BJ/N_CNT_ALL 死计数器恒 0; BAA300 自乘公式照抄; AAE00P='6' 全零支; UPDATE ~90 列含
 *   KEYS_1=''、ATC93W=DECODE→COALESCE('0')、AAE013=REC 非空保留否则'正常核算'、ATC93P='0'/G='1'/114='1'/214='0'
 * - PRC_生成可结算单元(L3202)/PRC_单笔生成工资族同构面: 门两道(未确认/已提交财务)→银行同步→
 *   DELETE+GROUP BY 银行前缀三列聚合→TC8M 插入(baz002/atc8m0 双序列, DUP→UPDATE 五列预探测)
 * - PRC_更新工资发放年月(L3348): tc93(aae214='1') aae001←atc8g7 + tc8m.atc8g7
 * - PRC_险金计算器(L9806): tc01 重建(aae00p 1,5 × 参保态门), 逐行转发 InsuranceCalcEngine.calc
 *   (jslb='2', ksny=aae002, atb930=行值后插)
 * - PRC_增加历史合同(L9840): tc07_bp 未匹配行→AC01/TC90 造(**AAB004=TB93.ATB931 照抄**)→尾接
 *   PRC_保险补贴导入校验(内部移植, 派遣批量导入 L4689)
 * - PRC_批量不予补退(L9917): flag 1/2 置'9'往返(datasource='30')/3 物理删(datasource='10', 照抄)
 * - PRO_INS_TC8UMX(PKG_RCPQ_WY L2185): TC8UMX 六类目生成(05/06 首次, 01/02 应发>0, 03, 08, 09 差值>0;
 *   N_ATC93S/N_ATB90Y 查而未用死面)
 */
@Component
class TdSettleMisc(
    private val jdbc: JdbcTemplate,
    private val s: TdSettleSupport,
    private val engine: InsuranceCalcEngine,
    private val calcProcs: CalcProcs,
) {
    private val ok = 1
    private val err = -1
    private val z = BigDecimal.ZERO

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
    private fun n(v: Any?): BigDecimal = s.nvl(v)

    // ---------- PRO_INS_TC8UMX (PKG_RCPQ_WY L2185-2371) ----------
    fun insTc8umx(atc8u0: Any) {
        val u = jdbc.queryForList("SELECT * FROM tc8u WHERE atc8u0=?::numeric", atc8u0).firstOrNull()
            ?: throw Se("ORA-01403: 未找到任何数据")
        // N_ATB90Y = tb93.atb90y 查而未用(死面, 保留执行面)
        jdbc.queryForList("SELECT atb90y FROM tb93 WHERE atb930=?::numeric", u["atb930"])
        val base = listOf("atb930" to u["atb930"], "atb931" to u["atb931"], "aab001" to u["aab001"],
            "aab004" to u["aab004"], "atc931" to u["atc931"], "atc932" to u["atc932"],
            "atc937" to u["atc937"], "aae002" to u["aae002"])
        fun row(fylb: String, m1: Any?, m2: Any?, m3: Any?, m4: Any?): Map<String, Any?> {
            val r = linkedMapOf<String, Any?>(
                "id" to jdbc.queryForObject("SELECT nextval('seq_tc8umx_id')", Long::class.java),
                "atc8u0" to atc8u0, "fylb" to fylb,
                "tc8umx01" to m1, "tc8umx02" to m2, "tc8umx03" to m3, "tc8umx04" to m4)
            for ((k, v) in base) r[k] = v
            return r
        }
        val isOne = u["atc937"]?.toString() == "1"
        if (isOne) {
            // 05 社保(SUM(tj02) 查而未用死面保留)
            jdbc.queryForObject(
                """SELECT COALESCE(SUM(atc93s),0) FROM tj02 WHERE atb930=?::numeric
                   AND atc931=?::numeric AND atc932=?::numeric AND aae002=?::numeric""",
                BigDecimal::class.java, u["atb930"], u["atc931"], u["atc932"], u["aae002"])
            s.insertRow("tc8umx", row("05",
                n(u["bba000"]).add(n(u["baa000"])).add(n(u["bba100"])).add(n(u["baa100"])), z, z, z))
            // 06 公积金
            s.insertRow("tc8umx", row("06",
                n(u["caa001"]).add(n(u["caa101"])).add(n(u["caa002"])).add(n(u["caa102"])), z, z, z))
        }
        if (n(u["atj022"]) > z) {
            // 工资与个税(注释面: 无 atc931/atc932 过滤 — 照抄)
            val agg = jdbc.queryForList(
                """SELECT COALESCE(SUM(COALESCE(atc93c,0)),0) c, COALESCE(SUM(COALESCE(atc93d,0)),0) d
                   FROM tc93 WHERE atc937=? AND aae002=?::numeric AND atb930=?::numeric""",
                u["atc937"], u["aae002"], u["atb930"]).firstOrNull()
            val c = n(agg?.get("c")); val d = n(agg?.get("d"))
            s.insertRow("tc8umx", row("01", c, z, z, c))
            s.insertRow("tc8umx", row("02", d, d, z, z))
        }
        // 03 管理费(具名列 INSERT 照抄)
        val r3 = linkedMapOf<String, Any?>(
            "id" to jdbc.queryForObject("SELECT nextval('seq_tc8umx_id')", Long::class.java),
            "atc8u0" to u["atc8u0"], "fylb" to "03",
            "tc8umx01" to u["atj028"], "tc8umx02" to u["atj028"], "tc8umx03" to z, "tc8umx04" to z)
        for ((k, v) in base) r3[k] = v
        s.insertRow("tc8umx", r3)
        // 08 残保金
        s.insertRow("tc8umx", row("08", u["atb90z"], u["atb90z"], z, z))
        // 09 其他支出(前六类合计>0)
        val other = jdbc.queryForObject(
            """SELECT COALESCE(SUM(tc8umx01),0) FROM tc8umx WHERE fylb IN ('01','02','03','05','06','08')
               AND atc8u0=?::numeric""", BigDecimal::class.java, u["atc8u0"])!!
        if (other > z) {
            val sub = n(u["atj029"]).subtract(other)
            s.insertRow("tc8umx", row("09", sub, sub, z, z))
        }
    }

    // ---------- PRC_单笔重新结算 (L2406-3201) ----------
    fun danbiChongxinJiesuan(params: Map<String, Any?>): Map<String, Any?> {
        val atc930 = params["atc930"]?.toString()
        try {
            val recs = jdbc.queryForList("SELECT * FROM tc93 WHERE atc930=?::numeric", atc930)
            for (rec in recs) {
                val confirmed = jdbc.queryForObject(
                    """SELECT SUM(CASE WHEN aae214='1' THEN 1 ELSE 0 END) FROM tc93
                       WHERE atc931=?::numeric AND atc937=? AND atb930=?::numeric""",
                    Long::class.java, rec["atc931"], rec["atc937"], rec["atb930"])!!
                if (confirmed > 0) return fail(err, "【${rec["atb931"]}】${rec["atc931"]}月费用清单已确认，无法重新结算")
                try {
                    val c90 = jdbc.queryForList("SELECT * FROM tc90 WHERE atc900=?::numeric", rec["atc900"]).firstOrNull()
                        ?: throw Se("ORA-01403: 未找到任何数据")
                    // 源: R_TC90.ATB930 <> R_TC93.ATB930 → E_EXCEPTION → DELETE 该行
                    if (c90["atb930"]?.toString() != rec["atb930"]?.toString()) {
                        jdbc.update("DELETE FROM tc93 WHERE atc930=?", rec["atc930"])
                        continue
                    }
                    // 单位险金/个人险金合计
                    val t93 = rec.toMutableMap()
                    t93["bba200"] = n(rec["bba001"]).add(n(rec["bba003"])).add(n(rec["bba002"]))
                        .add(n(rec["bba004"])).add(n(rec["bba005"])).add(n(rec["atb90t"])).add(n(rec["caa001"]))
                    t93["baa200"] = n(rec["baa001"]).add(n(rec["baa002"])).add(n(rec["baa003"])).add(n(rec["caa002"]))
                    val aae00p = c90["aae00p"]?.toString()
                    // **源 bug: R_TB93 无 SELECT INTO → 保险代理档位恒 NULL → 固定额度支**; 死计数器恒 0
                    val nCntBj = z
                    val za = c90["atc90za"]?.toString()
                    val k = n(rec["atc93k"])
                    if (aae00p in listOf("1", "2", "3", "4")) {
                        val qidian = jdbc.queryForObject(
                            "SELECT aaa922 FROM aa92 WHERE aaa921=?",
                            BigDecimal::class.java, if (aae00p == "3") "2" else "1")
                        // 应发大公式
                        val aa = listOf("atc93x", "atc933", "-atc934", "-atc93l", "-atc93y", "atc935",
                            "atc93w1", "atc93w2", "atc93w3", "atc93w4", "atc93w5", "atc93w6", "-atc93w7",
                            "atc93w8", "atc93w9", "atc93w10", "atc93w11", "atc93w12", "atc93w13", "atc93w14",
                            "atc93w15", "atc93w16", "atc93w17", "-atc93w18", "-atc93w19", "-atc93w20",
                            "atc93w21", "atc93w22", "atc93w23", "atc93w24", "atc93w25", "-atc93w26",
                            "atc93w27", "atc93w33", "atc93w32")
                            .fold(z) { acc, f ->
                                if (f.startsWith("-")) acc.subtract(n(rec[f.substring(1)]))
                                else acc.add(n(rec[f]))
                            }
                        t93["atc93aa"] = aa
                        t93["atc936"] = n(rec["atc93w4"]).add(n(rec["atc93w21"])).add(n(rec["atc93w33"]))
                        t93["atc93s"] = z; t93["atc93ae"] = null; t93["keys_2"] = null
                        // 年终奖税
                        var vTaxAb = z; var vTaxAd = z; var nAtc93Ab = z; var nAtc93Ab1 = z
                        if (k > z) {
                            val tr = jdbc.queryForList(
                                """SELECT aaa933, aaa934 FROM aa93 WHERE aaa935='2'
                                   AND ?/12 > aaa931 AND ?/12 <= aaa932""", k, k).singleOrNull()
                                ?: throw Se("ORA-01403: 未找到任何数据 (AA93 年终奖档)")
                            t93["atc93ac"] = k.multiply(n(tr["aaa933"])).subtract(n(tr["aaa934"]))
                        } else t93["atc93ac"] = null
                        if ((t93["aae002"]?.toString() ?: "0").toBigDecimal() > BigDecimal(202012)) {
                            if (aa != z || (aa == z && c90["atb90r"]?.toString() == "3")) {
                                val hist = jdbc.queryForList(
                                    """SELECT COALESCE(SUM(COALESCE(atc9p3,0)),0) ab,
                                        COALESCE(SUM(COALESCE(atc93ad,0)),0) ad,
                                        COALESCE(SUM(CASE WHEN atc931=?::numeric AND atc900<>?::numeric THEN 1 ELSE 0 END),0) ab1,
                                        COALESCE(SUM(CASE WHEN aae002=?::numeric AND atc93aa>0 THEN 1 ELSE 0 END),0) ab1x
                                        FROM tc93 t
                                        WHERE aae002 >= ?::numeric
                                          AND (aae002 < ?::numeric OR (aae002=?::numeric AND atc937<=?))
                                          AND atc930<>?::numeric AND aac001=?""",
                                    rec["atc931"], rec["atc900"], rec["aae002"],
                                    (rec["aae002"]?.toString() ?: "0").let { it.substring(0, 4) + "01" }.toBigDecimal(),
                                    rec["aae002"], rec["aae002"], rec["atc937"], rec["atc930"], c90["aac001"]).firstOrNull()
                                vTaxAb = n(hist?.get("ab")); vTaxAd = n(hist?.get("ad"))
                                nAtc93Ab = n(hist?.get("ab1")); nAtc93Ab1 = n(hist?.get("ab1x"))
                                // 累计专项以当月税务回盘为准
                                val tc30 = jdbc.queryForList(
                                    """SELECT COALESCE(SUM(atc301),0) a, COALESCE(SUM(atc302),0) b,
                                        COALESCE(SUM(atc303),0) c, COALESCE(SUM(atc304),0) d,
                                        COALESCE(SUM(atc305),0) e, COALESCE(SUM(atc306),0) f
                                        FROM tc30 WHERE aae001=?::numeric AND aac001=?""",
                                    rec["aae002"], c90["aac001"]).firstOrNull()
                                if (tc30 != null) {
                                    t93["atc301"] = n(tc30["a"]); t93["atc302"] = n(tc30["b"])
                                    t93["atc303"] = n(tc30["c"]); t93["atc304"] = n(tc30["d"])
                                    t93["atc305"] = n(tc30["e"]); t93["atc306"] = n(tc30["f"])
                                }
                            } else {
                                vTaxAb = z; t93["atc93bg"] = z; vTaxAd = z
                            }
                        }
                        var nAaa922 = z
                        if (aa != z || (aa == z && n(t93["atc93x3"]) == z)) {
                            val b90r = c90["atb90r"]?.toString()
                            if (b90r == "3" || (b90r == "5" && aa != z)) {
                                // 本次应税金额
                                val p3 = aa.subtract(n(t93["baa200"]).add(n(rec["atc93be"])))
                                    .subtract(n(rec["atc93bd"])).subtract(n(rec["atc93w4"]))
                                    .subtract(n(rec["atc93w21"])).subtract(n(rec["atc93w33"]))
                                t93["atc9p3"] = p3
                                if (nAtc93Ab1 == z && aa != z) {
                                    nAaa922 = if (nAaa922 > z) nAaa922 else BigDecimal.ONE
                                    var np3 = p3
                                    if (aae00p == "3") {
                                        np3 = if (n(p3) > BigDecimal(4000)) n(p3).multiply(BigDecimal("0.8"))
                                        else n(p3).subtract(nAaa922.multiply(n(qidian)))
                                        t93["atc301"] = z; t93["atc302"] = z; t93["atc303"] = z
                                        t93["atc304"] = z; t93["atc305"] = z; t93["atc306"] = z
                                    } else {
                                        np3 = n(p3).subtract(nAaa922.multiply(n(qidian)))
                                    }
                                    t93["atc9p3"] = np3
                                }
                                // 累计应纳税所得额(外国人/劳务不累计)
                                val ab = if (c90["aac002"]?.toString()?.length == 18 && aae00p != "3")
                                    vTaxAb.add(n(t93["atc9p3"])) else n(t93["atc9p3"])
                                t93["atc93ab"] = ab
                                val taxSalary = ab.subtract(n(t93["atc301"])).subtract(n(t93["atc302"]))
                                    .subtract(n(t93["atc303"])).subtract(n(t93["atc304"]))
                                    .subtract(n(t93["atc305"])).subtract(n(t93["atc306"]))
                                val ym = (t93["aae002"]?.toString() ?: "0").toBigDecimal()
                                if (ym > BigDecimal(202012)) {
                                    if (taxSalary <= z) {
                                        t93["atc93ad"] = z; t93["atc93d"] = z
                                    } else {
                                        val band = if (aae00p == "3" && c90["aac002"]?.toString()?.length == 18) "1"
                                        else if ((c90["aac002"]?.toString()?.length ?: 0) < 18) "2" else "9"
                                        val tr = jdbc.queryForList(
                                            """SELECT aaa933, aaa934 FROM aa93 WHERE aaa935=?
                                               AND ? > aaa931 AND ? <= aaa932""",
                                            band, taxSalary, taxSalary).singleOrNull()
                                            ?: throw Se("ORA-01403: 未找到任何数据 (AA93 档)")
                                        var ad = taxSalary.multiply(n(tr["aaa933"])).subtract(n(tr["aaa934"]))
                                            .subtract(vTaxAd).subtract(n(t93["atc93bg"]))
                                        if (ad < z) ad = z
                                        t93["atc93ad"] = ad; t93["atc93d"] = ad
                                    }
                                } else {
                                    t93["atc93ad"] = n(rec["atc93ad"])
                                }
                            } else {
                                t93["atc9p3"] = z; t93["atc93ab"] = z; t93["atc93d"] = z; t93["atc93ad"] = z
                            }
                            // 实发工资
                            t93["atc93z1"] = n(t93["atc93aa"]).subtract(n(t93["atc93bg"]))
                                .subtract(n(t93["atc93ad"])).subtract(n(t93["baa200"]))
                                .subtract(n(rec["atc93be"])).subtract(n(rec["atc93bd"]))
                                .add(k).subtract(n(t93["atc93ac"])).add(n(rec["atc93m"])).add(n(rec["atc93x3"]))
                            t93["atc93y1"] = if (za == "1" || za == "3")
                                n(t93["atc93x"]).multiply(BigDecimal(2)).divide(BigDecimal(100), 2, RoundingMode.HALF_UP) else z
                            t93["atc93y2"] = n(rec["atc93bc"]).add(n(rec["atc93bd"]))
                            t93["atc93y3"] = n(rec["atb90a"])
                            t93["atc93yz"] = n(t93["bba200"]).add(n(t93["baa200"])).add(n(rec["atc93be"]))
                                .add(n(rec["atc93ba"])).add(n(t93["atc93y1"])).add(n(t93["atc93y2"]))
                                .add(n(t93["atc93y3"])).add(n(rec["atc93bb"])).add(n(rec["atc93x1"]))
                                .add(n(rec["atc93x5"])).add(n(rec["atc93w34"]))
                            t93["atc93bf"] = n(t93["atc93aa"]).add(n(t93["bba200"])).add(n(rec["atc93bc"]))
                                .add(n(rec["atb90a"])).add(n(rec["atc93ba"])).add(n(rec["atc93x1"]))
                                .add(n(rec["atc93x5"])).add(n(t93["atc93y1"])).add(n(rec["atc93bb"]))
                                .add(k).add(n(rec["atc93m"])).add(n(rec["atc93w34"]))
                            t93["atc93z2"] = if (za == "2" || za == "3")
                                n(t93["atc93z1"]).multiply(BigDecimal(5)).divide(BigDecimal(1000), 0, RoundingMode.HALF_UP) else z
                            t93["atc93c"] = n(t93["atc93z1"]).subtract(n(t93["atc93z2"]))
                                .subtract(n(rec["atc93z3"])).subtract(n(rec["baa300"]))
                                .subtract(n(rec["atc93w28"])).subtract(n(rec["atc93ag"]))
                                .subtract(n(rec["atc93bh"])).subtract(n(rec["atc93w29"]))
                            t93["atc93e"] = if (n(t93["atc93c"]) < z || n(t93["atc93z1"]) < z) n(t93["atc93c"]) else z
                        }
                        // 应发为零且个人交现金
                        if (aa == z && n(rec["atc93x3"]) > z) {
                            t93["atc93ab"] = z; t93["atc93z1"] = z; t93["atc93z2"] = z; t93["atc93y1"] = z
                            t93["atc93y2"] = n(rec["atc93bc"]); t93["atc93y3"] = n(rec["atb90a"])
                            t93["atc93yz"] = n(t93["bba200"]).add(n(t93["baa200"])).add(n(rec["atc93be"]))
                                .add(n(rec["atc93ba"])).add(n(t93["atc93y1"])).add(n(t93["atc93y2"]))
                                .add(n(t93["atc93y3"])).add(n(rec["atc93w34"]))
                            // 源: za='2' 分支 round(z1*5/1000,2) — z1 已置 0 → 恒 0, 保留分支面
                            t93["atc93z2"] = if (za == "2")
                                n(t93["atc93z1"]).multiply(BigDecimal(5)).divide(BigDecimal(1000), 2, RoundingMode.HALF_UP) else z
                            t93["atc93z1"] = n(t93["atc93aa"]).subtract(n(t93["atc93bg"]))
                                .subtract(n(t93["atc93ad"])).subtract(n(t93["baa200"]))
                                .subtract(n(rec["atc93be"])).subtract(n(rec["atc93bd"]))
                                .add(k).subtract(n(t93["atc93ac"])).add(n(rec["atc93m"])).add(n(rec["atc93x3"]))
                            t93["atc93c"] = n(rec["atc93x3"]).subtract(n(rec["baa300"]))
                                .subtract(n(t93["baa200"]).add(n(rec["atc93be"])).add(n(rec["atc93bd"])))
                            t93["atc93e"] = if (n(t93["atc93c"]) < z || n(t93["atc93z1"]) < z) n(t93["atc93c"]) else z
                            t93["bba200"] = n(t93["bba200"]).add(n(rec["atc93bb"]))
                            t93["atc93bf"] = n(t93["atc93aa"]).add(n(t93["bba200"])).add(n(rec["atc93bc"]))
                                .add(n(rec["atb90a"])).add(n(rec["atc93ba"])).add(n(rec["atc93x1"]))
                                .add(n(rec["atc93x5"])).add(n(rec["atc93m"])).add(n(rec["atc93w34"]))
                            t93["atc93d"] = z; t93["atc93ad"] = z
                        }
                    } else if (aae00p == "5") {
                        val aa = listOf("atc93x", "atc933", "-atc934", "-atc93l", "-atc93y", "atc935",
                            "atc93w1", "atc93w2", "atc93w3", "atc93w4", "atc93w5", "atc93w6", "-atc93w7",
                            "atc93w8", "atc93w9", "atc93w10", "atc93w11", "atc93w12", "atc93w13", "atc93w14",
                            "atc93w15", "atc93w16", "atc93w17", "-atc93w18", "-atc93w19", "-atc93w20",
                            "atc93w21", "atc93w22", "atc93w23", "atc93w24", "atc93w25", "-atc93w26",
                            "atc93w27", "atc93w33", "atc93w32")
                            .fold(z) { acc, f ->
                                if (f.startsWith("-")) acc.subtract(n(rec[f.substring(1)]))
                                else acc.add(n(rec[f]))
                            }
                        t93["atc93aa"] = aa
                        t93["atc936"] = n(rec["atc93w4"]).add(n(rec["atc93w21"])).add(n(rec["atc93w33"]))
                        t93["atc93s"] = z; t93["atc93ae"] = null; t93["keys_2"] = null
                        t93["atc93bg"] = z
                        if (rec["atc937"]?.toString() == "1") {
                            // **R_TB93 恒 NULL → ATB93T 空 → 固定额度支**(源 bug 照抄)
                            t93["atb90a"] = n(c90["atb90a"]).add(nCntBj)
                            t93["baa300"] = n(c90["atb90b"]).add(nCntBj)
                            if (aa.add(n(t93["bba200"])).add(n(t93["baa200"])) == z) {
                                t93["atb90a"] = z; t93["baa300"] = z
                            }
                        }
                        // 累加补缴代理费(死计数器恒 0; **baa300 自乘公式照抄**)
                        t93["atb90a"] = n(t93["atb90a"]).add(n(c90["atb90a"]).multiply(nCntBj)).add(n(rec["atc93w30"]))
                        t93["baa300"] = n(t93["baa300"]).add(n(t93["baa300"]).multiply(nCntBj)).add(n(rec["atc93w31"]))
                        t93["atc9p3"] = z; t93["atc93ab"] = z; t93["atc93ad"] = z; t93["atc93d"] = z
                        t93["atc93z1"] = n(rec["atc93m"]); t93["atc93y1"] = z
                        t93["atc93y2"] = n(rec["atc93bc"]) // 源: 无 BD(注释掉)
                        t93["atb90a"] = n(t93["atb90a"]).add(n(t93["baa300"]))
                        t93["atc93y3"] = n(t93["atb90a"])
                        t93["atc93yz"] = n(t93["bba200"]).add(n(t93["baa200"])).add(n(rec["atc93be"]))
                            .add(n(rec["atc93ba"])).add(n(t93["atc93y1"])).add(n(t93["atc93y2"]))
                            .add(n(t93["atc93y3"])).add(n(rec["atc93bb"])).add(n(rec["atc93x1"])).add(n(rec["atc93x5"]))
                        t93["bba200"] = n(t93["bba200"]).add(n(rec["atc93bb"]))
                        t93["atc93bf"] = n(t93["atc93yz"]).add(k).add(n(rec["atc93m"]))
                        t93["atc93z2"] = z; t93["atc93c"] = n(t93["atc93z1"])
                    } else if (aae00p == "6") {
                        t93["atc93aa"] = z; t93["atc93bf"] = n(rec["atb90a"])
                        t93["atc93y1"] = z; t93["atc93y2"] = z; t93["atc93y3"] = z; t93["atc93yz"] = z
                        t93["atc93s"] = z; t93["atc93ae"] = null; t93["keys_2"] = null
                        t93["atc93bg"] = z; t93["atc93ab"] = z; t93["atc93ad"] = z; t93["atc93d"] = z
                        t93["atc93z1"] = z; t93["atc93z2"] = z; t93["atc93c"] = z
                    }
                    // 大 UPDATE(照抄 ~90 列)
                    val nv = { k: String -> n(t93[k]) }
                    jdbc.update(
                        """UPDATE tc93 SET aae00b=?, atc93aa=?, atc936=?, atc93ab=?, atc9p3=?, atc93d=?,
                           atc93c=?, atc93s=?, atc93ac=?, atc93ad=?, atc93ae=?, atc93e=?, atc93m=?,
                           atb90a=?, bba200=?, baa200=?, bba300=?, baa300=?, atc9p2=0, keys_1='',
                           keys_2=?, atb90z=0, atc93w=COALESCE(atc93w,'0'),
                           aaa301=?, aaa302=?, aaa303=?, bba001=?, bba002=?, bba003=?, bba004=?, bba005=?,
                           caa001=?, atb90t=?, atc93ba=?, atc93bb=?, atc93bc=?, baa001=?, baa002=?, baa003=?,
                           caa002=?, atc93bd=?, atc93be=?, atc93bf=?, atc93bg=?,
                           atc301=?, atc302=?, atc303=?, atc304=?, atc305=?, atc306=?,
                           atc93y1=?, atc93y2=?, atc93y3=?, atc93yz=?, atc93z1=?, atc93z2=?, atc93z3=?,
                           atc93x1=?, atc93x3=?, atc93x5=?, atc93bh=?, atc93ag=?,
                           aae013=(CASE WHEN ?::varchar IS NULL THEN '正常核算' ELSE ?::varchar END),
                           atc93p='0', atc93g='1', aae114='1', aae214='0', aab004_1=?, atc908=?,
                           atc93w1=?, atc93w2=?, atc93w3=?, atc93w4=?, atc93w5=?, atc93w6=?, atc93w7=?,
                           atc93w8=?, atc93w9=?, atc93w10=?, atc93w11=?, atc93w12=?, atc93w13=?, atc93w14=?,
                           atc93w15=?, atc93w16=?, atc93w17=?, atc93w18=?, atc93w19=?, atc93w20=?, atc93w21=?,
                           atc93w22=?, atc93w23=?, atc93w24=?, atc93w25=?, atc93w26=?, atc93w27=?, atc93w28=?,
                           atc93w29=?, atc93w30=?, atc93w31=?, atc93w32=?, atc93w33=?, atc93w34=?
                           WHERE atc930=?::numeric""",
                        c90["aae00b"], nv("atc93aa"), nv("atc936"), nv("atc93ab"), nv("atc9p3"), nv("atc93d"),
                        nv("atc93c"), nv("atc93s"), nv("atc93ac"), nv("atc93ad"),
                        nv("atc93ae"), nv("atc93e"), nv("atc93m"), nv("atb90a"), nv("bba200"), nv("baa200"),
                        nv("bba300"), nv("baa300"), t93["keys_2"],
                        nv("aaa301"), nv("aaa302"), nv("aaa303"), nv("bba001"), nv("bba002"), nv("bba003"),
                        nv("bba004"), nv("bba005"), nv("caa001"), nv("atb90t"), nv("atc93ba"), nv("atc93bb"),
                        nv("atc93bc"), nv("baa001"), nv("baa002"), nv("baa003"), nv("caa002"), nv("atc93bd"),
                        nv("atc93be"), nv("atc93bf"), nv("atc93bg"),
                        nv("atc301"), nv("atc302"), nv("atc303"), nv("atc304"), nv("atc305"), nv("atc306"),
                        nv("atc93y1"), nv("atc93y2"), nv("atc93y3"), nv("atc93yz"), nv("atc93z1"), nv("atc93z2"),
                        nv("atc93z3"), nv("atc93x1"), nv("atc93x3"), nv("atc93x5"), nv("atc93bh"), nv("atc93ag"),
                        rec["aae013"], rec["aae013"], c90["aab004_1"], c90["atc908"],
                        nv("atc93w1"), nv("atc93w2"), nv("atc93w3"), nv("atc93w4"), nv("atc93w5"), nv("atc93w6"),
                        nv("atc93w7"), nv("atc93w8"), nv("atc93w9"), nv("atc93w10"), nv("atc93w11"), nv("atc93w12"),
                        nv("atc93w13"), nv("atc93w14"), nv("atc93w15"), nv("atc93w16"), nv("atc93w17"),
                        nv("atc93w18"), nv("atc93w19"), nv("atc93w20"), nv("atc93w21"), nv("atc93w22"),
                        nv("atc93w23"), nv("atc93w24"), nv("atc93w25"), nv("atc93w26"), nv("atc93w27"),
                        nv("atc93w28"), nv("atc93w29"), nv("atc93w30"), nv("atc93w31"), nv("atc93w32"),
                        nv("atc93w33"), nv("atc93w34"), rec["atc930"])
                } catch (e: Se) {
                    // 源 E_EXCEPTION → DELETE tc93 行
                    jdbc.update("DELETE FROM tc93 WHERE atc930=?::numeric", atc930)
                }
            }
            return fail(ok, null)
        } catch (e: Exception) {
            return fail(err, "费用结算程序出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    // ---------- PRC_生成可结算单元 / 单笔生成工资族共用 TC8M 面 ----------
    private fun tc8mGate(aae002: String?, atb930: String?, atc937: String?) {
        val c1 = jdbc.queryForObject(
            """SELECT COUNT(1) FROM tc93 WHERE aae214='1' AND atc937=?
               AND atc931=?::numeric AND atb930=?::numeric""", Long::class.java, atc937, aae002, atb930)!!
        if (c1 == 0L) throw Se("该月费用清单未确认，无法实发工资")
    }

    private fun genTc8m(aae002: String?, atb930: String?, atc937: String?, atc8g7: String?, aae011: String?) {
        val user = jdbc.queryForList("SELECT * FROM sys_org_user_unit WHERE aae011=?", aae011).firstOrNull()
            ?: throw Se("查询经办人信息出错，无法实发工资")
        val dw = jdbc.queryForList(
            """SELECT a.atb930, a.atb931, b.aaa030, b.aaa031, b.aab001, b.aab004, a.bbb002
               FROM tb93 a, ab01 b WHERE a.aab001=b.aab001 AND a.atb930=?::numeric""", atb930)
            .singleOrNull() ?: throw Se("查询结算单元出错，无法实发工资")
        // 同步银行账号
        jdbc.update(
            """UPDATE tc93 t SET bbb002=x.bbb002, bbb001=x.bbb001
               FROM (SELECT a.atc930, b.bbb002, b.bbb001 FROM tc93 a, tc90 b
                 WHERE a.atc900=b.atc900 AND a.aae214='1' AND a.atc937=?
                   AND a.atc931=?::numeric AND a.atb930=?::numeric) x
               WHERE t.atc930=x.atc930""", atc937, aae002, atb930)
        jdbc.update("DELETE FROM tc8m WHERE atc937=? AND atc931=?::numeric AND atb930=?::numeric",
            atc937, aae002, atb930)
        val groups = jdbc.queryForList(
            """SELECT SUBSTR(bbb002,1,2)||'000' bbb002, COUNT(1) atc8m1,
               COALESCE(SUM(COALESCE(atc93c,0)),0) atc8m2,
               SUM(CASE WHEN bbb001 IS NULL OR bbb001='000' THEN 1 ELSE 0 END) isempty
               FROM tc93 WHERE aae214='1' AND atc937=? AND atc931=?::numeric AND atb930=?::numeric
               GROUP BY SUBSTR(bbb002,1,2)||'000'""", atc937, aae002, atb930)
        for (r in groups) {
            val row = linkedMapOf<String, Any?>(
                "baz002" to jdbc.queryForObject("SELECT nextval('seq_sys_baz002')", Long::class.java),
                "atc8m0" to jdbc.queryForObject("SELECT nextval('seq_tc8m_atc8m0')", Long::class.java),
                "atb930" to dw["atb930"], "atb931" to dw["atb931"], "aaa030" to dw["aaa030"],
                "aaa031" to dw["aaa031"], "aab001" to dw["aab001"], "aab004" to dw["aab004"],
                "bbb002" to r["bbb002"], "atc8m1" to r["atc8m1"], "atc8m2" to r["atc8m2"],
                "isempty" to r["isempty"], "atc931" to aae002?.toBigDecimal(),
                "atc937" to atc937?.toBigDecimal(), "atc8g7" to atc8g7?.toBigDecimal(),
                "atc8m3" to "0", "atc8m4" to "0", "atc8m5" to 0,
                "aae011" to user["aae011"], "aae019" to user["aae019"], "aae017" to user["aae017"],
                "aae020" to user["aae020"], "aae022" to user["aae022"], "aae036" to s.now())
            // 源实锤(060 考据): DUP 分支=INSERT 抛 DUP_VAL_ON_INDEX 才走(预探测在多组时会把
            // 第二组误引到无 bbb002 键的 UPDATE 吞掉首组行), UPDATE 亦无 bbb002 键=同形照抄
            try {
                s.insertRow("tc8m", row)
            } catch (e: Exception) {
                if (s.isDup(e)) {
                    jdbc.update(
                        """UPDATE tc8m SET atc8m1=?, atc8m2=?, atc8g7=?, isempty=?, bbb002=?
                           WHERE atc937=? AND ATC931=?::numeric AND atb930=?::numeric""",
                        r["atc8m1"], r["atc8m2"], row["atc8g7"], r["isempty"], r["bbb002"],
                        atc937, aae002, atb930)
                } else throw Se("生成工资发放汇总信息出错${em1(e)}")
            }
        }
    }

    // ---------- PRC_生成可结算单元 ----------
    fun shengChengKesuandanuan(params: Map<String, Any?>): Map<String, Any?> {
        val aae002 = params["aae002"]?.toString()
        val atb930 = params["atb930"]?.toString()
        val atc937 = params["atc937"]?.toString()
        val atc8g7 = params["atc8g7"]?.toString()
        val aae011 = params["aae011"]?.toString()
        try {
            tc8mGate(aae002, atb930, atc937)
            val c2 = jdbc.queryForObject(
                """SELECT COUNT(1) FROM tc8m WHERE atc8m3>='1' AND atc937=?
                   AND atc931=?::numeric AND atb930=?::numeric""", Long::class.java, atc937, aae002, atb930)!!
            if (c2 > 0) return fail(err, "该月已提交财务，无法重新生成")
            jdbc.queryForList("SELECT * FROM sys_org_user_unit WHERE aae011=?", aae011).firstOrNull()
                ?: return fail(err, "查询经办人信息出错，无法实发工资")
            jdbc.queryForList(
                """SELECT a.atb930 FROM tb93 a, ab01 b WHERE a.aab001=b.aab001 AND a.atb930=?::numeric""",
                atb930).singleOrNull() ?: return fail(err, "查询结算单元出错，无法实发工资")
            genTc8m(aae002, atb930, atc937, atc8g7, aae011)
            return fail(ok, null)
        } catch (e: Se) {
            return fail(err, e.msg)
        } catch (e: Exception) {
            return fail(err, "生成可发工资结算单元出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    // ---------- PRC_更新工资发放年月 ----------
    fun gengxinFafangNianyue(params: Map<String, Any?>): Map<String, Any?> {
        val aae002 = params["aae002"]?.toString()
        val atb930 = params["atb930"]?.toString()
        val atc937 = params["atc937"]?.toString()
        val atc8g7 = params["atc8g7"]?.toString()
        try {
            jdbc.update(
                """UPDATE tc93 SET aae001=?::numeric WHERE aae214='1'
                   AND atc937=? AND atc931=?::numeric AND atb930=?::numeric""",
                atc8g7, atc937, aae002, atb930)
            jdbc.update(
                """UPDATE tc8m SET atc8g7=?::numeric WHERE atc937=?
                   AND atc931=?::numeric AND atb930=?::numeric""",
                atc8g7, atc937, aae002, atb930)
            return fail(ok, null)
        } catch (e: Exception) {
            return fail(err, "更新工资发放年月出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    // ---------- PRC_险金计算器 ----------
    fun xianjinJisuanqi(params: Map<String, Any?>): Map<String, Any?> {
        val atb930 = params["atb930"]?.toString()
        val aae002 = params["aae002"]?.toString()
        try {
            jdbc.update("DELETE FROM tc01 WHERE atb930=?::numeric", atb930)
            val rows = jdbc.queryForList(
                """SELECT * FROM tc90 WHERE aae00p IN ('1','5')
                   AND (atc90r='3' OR atc90p IN ('0','2') OR atc90pa IN ('0','2') OR atc90w IN ('0','2'))
                   AND atb930=?::numeric""", atb930)
            for (r in rows) {
                val atc900 = (r["atc900"] as Number).toLong()
                val row90 = calcProcs.loadTc90(atc900) ?: continue
                val (code, result) = engine.calc(row90, aae002 ?: YearMonthNow(), null)
                if (code == -1) return fail(err, result.toString())
                val t = result as InsuranceCalcEngine.Tc01
                val row = linkedMapOf<String, Any?>(
                    // 旧体活证(桥单060): R_TC01.JSLB:='2' 后被 PRC_计算险金 重建记录抹掉, 落库 NULL
                    "jslb" to null, "atc900" to t.atc900, "atb930" to r["atb930"],
                    "aac001" to t.aac001, "aac003" to t.aac003, "aac002" to t.aac002,
                    "aaa301" to t.aaa301, "aaa302" to t.aaa302, "aaa303" to t.aaa303,
                    "aaa304" to t.aaa304, "aaa305" to t.aaa305, "aaa306" to t.aaa306, "aaa308" to t.aaa308,
                    "atb90k" to t.atb90k, "atb90l" to t.atb90l, "atb90m" to t.atb90m,
                    "atb90n" to (if (t.atb90nIsNull) null else t.atb90n), "atb90n_j" to t.atb90nJ,
                    "atb90o" to t.atb90o, "aaa399" to t.aaa399, "atb90p" to t.atb90p,
                    "atb90q" to t.atb90q, "atb90r" to t.atb90r, "atb90s_dw" to t.atb90sDw,
                    "atb90s_gr" to t.atb90sGr, "bba001" to t.bba001, "bba002" to t.bba002,
                    "bba003" to t.bba003, "bba004" to (if (t.bba004IsNull) null else t.bba004),
                    "bba005" to t.bba005, "atb90t" to t.atb90t, "bba000" to t.bba000,
                    "baa001" to t.baa001, "baa002" to t.baa002, "baa003" to t.baa003,
                    "daa001" to t.daa001, "daa002" to t.daa002, "caa001" to t.caa001,
                    "caa002" to t.caa002, "bba200" to t.bba200, "baa200" to t.baa200,
                    "atc9eh" to t.atc9eh, "ksny" to aae002?.toBigDecimal())
                try {
                    s.insertRow("tc01", row)
                } catch (e: Exception) {
                    throw Se(em1(e))
                }
            }
            return fail(ok, null)
        } catch (e: Se) {
            return fail(err, "计算险金出错，错误信息：${e.msg}，请将错误信息发给维护工程师")
        } catch (e: Exception) {
            return fail(err, "计算险金出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    private fun YearMonthNow(): String =
        java.time.YearMonth.now().format(java.time.format.DateTimeFormatter.ofPattern("yyyyMM"))

    // ---------- PRC_保险补贴导入校验 (PKG_派遣批量导入 L4689, 内部移植) ----------
    fun baoxianButieDaoruJiaoyan(ace100: String?, aae011: String?): Pair<Int, String?> {
        jdbc.update(
            """UPDATE tc07_bp SET aac002=REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(aac002,E'\r',''),
               E'\n',''),E'\t',''),'x','X'),' ',''),
               aac003=REPLACE(REPLACE(REPLACE(REPLACE(aac003,E'\r',''),E'\n',''),E'\t',''),' ','')
               WHERE ace100=?::numeric""", ace100)
        val rows = jdbc.queryForList(
            """SELECT * FROM tc07_bp WHERE (ace10a IS NULL OR ace10a IN ('0','2','3'))
               AND ace100=?::numeric""", ace100)
        for (r in rows) {
            var nOk = 3
            var vMsg: String? = null
            val m = jdbc.queryForList(
                """SELECT * FROM tc90 WHERE atc900=(SELECT MAX(atc900) FROM tc90
                   WHERE atb930=?::numeric AND aac003=? AND aac002=?)""",
                r["atb930"], r["aac003"], r["aac002"]).singleOrNull()
            if (m == null) {
                markRow(r, 2, "未匹配到合同|"); continue
            }
            if (r["bba200"] == null && r["baa200"] == null) {
                markRow(r, 2, "单位险金合计和个人险金合计必须填写一个|"); continue
            }
            if (r["bba200"] != null && r["bba200"].toString().trim().toBigDecimalOrNull() == null) {
                markRow(r, 2, "单位险金合计格式不正确|"); continue
            }
            if (r["baa200"] != null && r["baa200"].toString().trim().toBigDecimalOrNull() == null) {
                markRow(r, 2, "个人险金合计格式不正确|"); continue
            }
            jdbc.update("UPDATE tc07_bp SET ace10a=?, ace10b=? WHERE id=?", nOk, vMsg, r["id"])
        }
        return ok to null
    }

    private fun markRow(r: Map<String, Any?>, nOk: Int, msg: String) {
        jdbc.update("UPDATE tc07_bp SET ace10a=?, ace10b=? WHERE id=?", nOk, msg, r["id"])
    }

    // ---------- PRC_增加历史合同 ----------
    fun zengjiaLishiHetong(params: Map<String, Any?>): Map<String, Any?> {
        val atb930 = params["atb930"]?.toString()
        val ace100 = params["ace100"]?.toString()
        val aae011 = params["aae011"]?.toString()
        try {
            val tb93 = jdbc.queryForList("SELECT * FROM tb93 WHERE atb930=?::numeric", atb930).firstOrNull()
                ?: return fail(err, "结算单元不正确")
            val rows = jdbc.queryForList(
                """SELECT * FROM tc07_bp WHERE ace10a='2' AND ace10b='未匹配到合同|'
                   AND ace100=?::numeric""", ace100)
            for (r in rows) {
                var ac01 = jdbc.queryForList(
                    "SELECT * FROM ac01 WHERE aac003=? AND aac002=?", r["aac003"], r["aac002"]).singleOrNull()
                if (ac01 == null) {
                    val newAc01 = linkedMapOf<String, Any?>(
                        "aac001" to jdbc.queryForObject("SELECT nextval('seq_ac01_aac001')", Long::class.java),
                        "aac003" to r["aac003"], "aac002" to r["aac002"])
                    s.insertRow("ac01", newAc01)
                    ac01 = newAc01
                }
                val tc90 = jdbc.queryForList(
                    "SELECT * FROM tc90 WHERE atb930=?::numeric AND aac001=?",
                    atb930, ac01!!["aac001"]).singleOrNull()
                if (tc90 == null) {
                    val newTc90 = linkedMapOf<String, Any?>(
                        "atc900" to jdbc.queryForObject("SELECT nextval('seq_tc90_atc900')", Long::class.java),
                        "aac001" to ac01["aac001"], "aac003" to ac01["aac003"], "aac002" to ac01["aac002"],
                        "atb90r" to "5", "atc90g" to "1", "aae00p" to "1",
                        "atb930" to tb93["atb930"], "atb900" to tb93["atb900"], "aab001" to tb93["aab001"],
                        "aab004" to tb93["atb931"], // **源: AAB004=TB93.ATB931 照抄**
                        "aae013" to "因为工资补退增加的历史数据", "aae011" to aae011, "aae036" to s.now())
                    s.insertRow("tc90", newTc90)
                }
            }
            val (code, msg) = baoxianButieDaoruJiaoyan(ace100, aae011)
            if (code != ok) return fail(code, msg)
            return fail(ok, null)
        } catch (e: Exception) {
            return fail(err, em1(e))
        }
    }

    // ---------- PRC_批量不予补退 ----------
    fun piliangBuyubuitui(params: Map<String, Any?>): Map<String, Any?> {
        val atb930 = params["atb930"]?.toString()
        val atc931 = params["atc931"]?.toString()
        val flag = params["flag"]?.toString()
        try {
            val cnt = jdbc.queryForObject(
                """SELECT COUNT(1) FROM tc93 WHERE aae214='1' AND atc937='1'
                   AND atc931=?::numeric AND atb930=?::numeric""",
                Long::class.java, atc931, atb930)!!
            if (cnt > 0) return fail(err, "该月第一次工资已确认，不允许操作")
            when (flag) {
                "1" -> jdbc.update(
                    """UPDATE tc07 SET atc07z='9' WHERE atc07z='0' AND datasource='30'
                       AND aae002=?::numeric AND atb930=?::numeric""", atc931, atb930)
                "2" -> jdbc.update(
                    """UPDATE tc07 SET atc07z='0' WHERE atc07z='9' AND datasource='30'
                       AND aae002=?::numeric AND atb930=?::numeric""", atc931, atb930)
                "3" -> jdbc.update(
                    """DELETE FROM tc07 WHERE datasource='10'
                       AND aae002=?::numeric AND atb930=?::numeric""", atc931, atb930)
            }
            return fail(ok, null)
        } catch (e: Exception) {
            return fail(err, em1(e))
        }
    }

    // ---------- PKG_财务.PRC_工资提交_批量 (user_source 体 :1251-:1376·281 批 I033-tddae P6/P7 底座) ----------
    // 铁律1 双轨: PKG_财务 PACKAGE VALID+BODY INVALID 备份库实查(scripts/db/DbCaiwu281.java 281 双证);
    // 运行时证据在案=081 双账定谳活 B 档(09册 :251)+TC8M 库内 ATC8M3 三态 24630 行状态机证据+
    // I147-tdla flag'3' 消费面在册。五支 flag 全移植; tddae 主面消费 '1'/'2', '3'/'4'/'5' 财务侧
    // tdla 对接面同池(互恰注记: 同一 proc 单一移植, 勿再造并行过程)。
    // 语义要害(逐字对照 user_source; dump 行号仅线索勿引):
    // - 头部先置 PRM_CODE:=DEF_OK; R_USER 查无→文案 RETURN(多行取首=有意差异备案 1 同款, I033 ③.2)
    // - REGEXP_SUBSTR('[^,]+') BULK COLLECT 同构拆串: 段数=逗号数+1, 完全空段不进匹配(剔除),
    //   纯空格段保留→' '::numeric 转换炸=ORA-01722 同构吞行
    // - flag'1' 逐行行内块: SELECT..INTO 失败→RAISE E_EXCEPTION→WHEN E_EXCEPTION THEN
    //   PRM_CODE:=DEF_OK=**跳行续下一行非中止**(实文 :1296-:1298 行内块; I033 册 ②.4 「外层 WHEN」
    //   为措辞勘误候选); ISEMPTY>0/ATC8M3>'1'(字符串比较 NULL 不进)→文案 RETURN;
    //   UPDATE 六件(aae136=SYSDATE→now())
    // - flag'2' ATC8M3>='2' 存在→文案 RETURN; SET '0'+同六件
    // - flag'3' atc8m4='1'+atc8m5+1; '4' SET '2'+发放六件 WHERE atc8m3='1'; '5' SET '1' WHERE '2'
    // - 无 ELSE: flag 越界静默 no-op 成功(头部已置 DEF_OK)
    // - **mid-loop 拒=旧端当次事务回滚**(281 实弹翻案: 8091 实拍 err 支→PojoAction 组包炸
    //   setTitle(null)→HTTP 500→ProcedureService 层回滚当次=此前行 UPDATE 不落库+errMsg 文案
    //   不可达用户(按钮静默无反应)——probe run7 变量隔离「A='1'」系先前单行成功残留非部分提交,
    //   run8 干净序列 A='0' 实锤)→新端照 fail(err) 形制标 rollbackOnly=落库面同构;
    //   回包面差异: 新端 appCode=-1+errMsg 透出(文案可见)=有意差异呈报
    fun gongziTijiaoPiliang(params: Map<String, Any?>): Map<String, Any?> {
        val tkey = params["prmTkey"]?.toString() ?: ""
        val flag = params["prmFlag"]?.toString() ?: ""
        val aae011 = params["aae011"]?.toString()
        val user = jdbc.queryForList("SELECT * FROM sys_org_user_unit WHERE aae011=?", aae011).firstOrNull()
            ?: return fail(err, "操作失败，原因为无法查询到经办人信息")
        val keys = tkey.split(",").filter { it.isNotEmpty() }
        when (flag) {
            "1" -> for (k in keys) {
                // 行内块吞错: 查行失败(无行→同构; 多行→备案 1 同款取首静默; 转换炸→ORA 同构)→跳行
                val row = try {
                    jdbc.queryForList("SELECT * FROM tc8m WHERE atc8m0=?::numeric", k).firstOrNull()
                } catch (e: Exception) { null }
                if (row != null) {
                    if (n(row["isempty"]) > z)
                        return fail(err, "操作失败，原因为选中记录中存在银行卡号不正确的人员")
                    val m3 = row["atc8m3"]?.toString()
                    if (m3 != null && m3 > "1")
                        return fail(err, "操作失败，原因为选中记录中存在工资已发放记录")
                    jdbc.update(
                        """UPDATE tc8m SET atc8m3='1', aae111=?, aae117=?, aae136=now(),
                           aae119=?, aae120=?, aae122=? WHERE atc8m0=?::numeric""",
                        user["aae011"], user["aae017"], user["aae019"], user["aae020"], user["aae022"], k)
                }
            }
            "2" -> for (k in keys) {
                val cnt = jdbc.queryForObject(
                    "SELECT COUNT(1) FROM tc8m WHERE atc8m3>='2' AND atc8m0=?::numeric",
                    Long::class.java, k)!!
                if (cnt > 0) return fail(err, "操作失败，原因为财务已办理工资发放")
                jdbc.update(
                    """UPDATE tc8m SET atc8m3='0', aae111=?, aae117=?, aae136=now(),
                       aae119=?, aae120=?, aae122=? WHERE atc8m0=?::numeric""",
                    user["aae011"], user["aae017"], user["aae019"], user["aae020"], user["aae022"], k)
            }
            "3" -> for (k in keys) jdbc.update(
                "UPDATE tc8m SET atc8m4='1', atc8m5=COALESCE(atc8m5,0)+1 WHERE atc8m0=?::numeric", k)
            "4" -> for (k in keys) jdbc.update(
                """UPDATE tc8m SET atc8m3='2', aae211=?, aae217=?, aae236=now(),
                   aae219=?, aae220=?, aae222=? WHERE atc8m3='1' AND atc8m0=?::numeric""",
                user["aae011"], user["aae017"], user["aae019"], user["aae020"], user["aae022"], k)
            "5" -> for (k in keys) jdbc.update(
                """UPDATE tc8m SET atc8m3='1', aae211=?, aae217=?, aae236=now(),
                   aae219=?, aae220=?, aae222=? WHERE atc8m3='2' AND atc8m0=?::numeric""",
                user["aae011"], user["aae017"], user["aae019"], user["aae020"], user["aae022"], k)
            // 无 ELSE: flag 越界静默 no-op(旧端无 ELSE 分支)
        }
        return fail(ok, null)
    }
}

/** 七个 /proc 注册面(PKG_费用结算 六件+PKG_财务 一件) */
@Component
class TdSettleDanbiProc(private val c: TdSettleMisc) : ProcHandler {
    override fun procName() = "PKG_费用结算.PRC_单笔重新结算"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.danbiChongxinJiesuan(params)
}

@Component
class TdSettleKesuandanuanProc(private val c: TdSettleMisc) : ProcHandler {
    override fun procName() = "PKG_费用结算.PRC_生成可结算单元"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.shengChengKesuandanuan(params)
}

@Component
class TdSettleGengxinProc(private val c: TdSettleMisc) : ProcHandler {
    override fun procName() = "PKG_费用结算.PRC_更新工资发放年月"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.gengxinFafangNianyue(params)
}

@Component
class TdSettleJisuanqiProc(private val c: TdSettleMisc) : ProcHandler {
    override fun procName() = "PKG_费用结算.PRC_险金计算器"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.xianjinJisuanqi(params)
}

@Component
class TdSettleLishiProc(private val c: TdSettleMisc) : ProcHandler {
    override fun procName() = "PKG_费用结算.PRC_增加历史合同"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.zengjiaLishiHetong(params)
}

@Component
class TdSettleBuyubutuiProc(private val c: TdSettleMisc) : ProcHandler {
    override fun procName() = "PKG_费用结算.PRC_批量不予补退"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.piliangBuyubuitui(params)
}

/** PKG_财务.PRC_工资提交_批量(281 批 I033-tddae P6/P7 底座; flag'3'/'4'/'5'=I147-tdla 财务侧同池对接) */
@Component
class TdCaiwuGongziTijiaoProc(private val c: TdSettleMisc) : ProcHandler {
    override fun procName() = "PKG_财务.PRC_工资提交_批量"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.gongziTijiaoPiliang(params)
}
