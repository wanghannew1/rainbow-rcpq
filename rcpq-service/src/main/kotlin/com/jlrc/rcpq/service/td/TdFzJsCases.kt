package com.jlrc.rcpq.service.td

import com.jlrc.rcpq.service.proc.ProcHandler
import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.stereotype.Component
import org.springframework.transaction.annotation.Transactional
import org.springframework.transaction.interceptor.TransactionAspectSupport
import java.math.BigDecimal
import java.math.RoundingMode
import java.time.YearMonth

/**
 * PKG_RCPQ_FZ_新结算.PRC_SALARYCOMPUTE(桥单 20261130-060 B6-2, 源=work/pkg_all/
 * PACKAGE_BODY_PKG_RCPQ_FZ_新结算.sql, 828 行, 卷53 后测试场 VALID):
 * 结算主过程(tc93 atc93g='0' 行全量): 当月 AC10 刷新(比例源=PRC_GET_PARA)→首/非次×参保/不参保
 * 险金头寸→垫付链(tc93 atc93s>0+ae='0' 历史追讨 KEYS_2)→应税/累计个税(年度逐月递推
 * MEASUREMENT_TOOLS_7+专项 tc30+tc31 回盘调整提取 AAE100 '0'→'1')→年终奖个税(MEASUREMENT_TOOLS_5:
 * 12 均摊 aa93 区间+兜底 aaa932 IS NULL)→体检费 tc9p→大 UPDATE(ATB90A 三叉 CASE/AAE214='1')→
 * N_MONEY→PRC_MOD_TC91 折子扣(TddSettlementCases.modTc91 转发)→补 UPDATE→KEYS_2 偿还行
 * atc93ae='1'→AC10 结算→TC8S 退休管理费。
 *
 * **⭐A 档怪癖(照抄+记录): 依赖 PRC_GET_PARA 活体=恒 P_APCODE:=-1**(逻辑全注释, SQLERRM 空上下文
 * →'ORA-0000: normal, successful completion')——本过程不检查其返回码, 全部计算照常执行, 但终态
 * appCode=-1 → 旧端 ProcedureDAOUtil 回滚 → **净效=零持久化**(生产即死过程); 新侧 fail() 走
 * setRollbackOnly 同净效。比例恒空→首装管理费/残保金聚合面全零亦为此怪癖真实形状。
 */
@Component
class TdFzJsCases(
    private val jdbc: JdbcTemplate,
    private val s: TdSettleSupport,
    private val tdd: TddSettlementCases,
) {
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
    private fun n(v: Any?): BigDecimal = v as? BigDecimal ?: (v?.toString()?.toBigDecimalOrNull() ?: BigDecimal.ZERO)

    /** PRC_GET_PARA 活体面: 恒 -1(见类注) */
    private fun getPara(): Pair<Int, String> = -1 to "测算出错，错误信息：ORA-0000: normal, successful completion，请将错误信息发给维护工程师"

    /** MEASUREMENT_TOOLS_5: 年终奖个税(12 均摊)。旧体活证(桥单060 实弹): 主带选多行→01422→
     *  兜底 aaa932 IS NULL(本库 0 行)→01403 嵌套栈→tools5 外层吞成 -1'测算出错'返回 NULL 税,
     *  调用方(TO_NUMBER(NULL)=NULL)继续跑——此处同语义: 失败回 (avg, null, null) 不抛 */
    private fun tools5(bonus: BigDecimal): Triple<BigDecimal?, BigDecimal?, BigDecimal?> {
        if (bonus.compareTo(BigDecimal.ZERO) == 0) return Triple(BigDecimal.ZERO, BigDecimal.ZERO, BigDecimal.ZERO)
        val avg = bonus.divide(BigDecimal(12), 2, RoundingMode.HALF_UP)
        val band = jdbc.queryForList(
            """SELECT aaa933, aaa934/12 sks FROM aa93 WHERE ? > aaa931/12 AND ? <= aaa932/12""",
            avg, avg).singleOrNull()
            ?: jdbc.queryForList(
                "SELECT aaa933, aaa934/12 sks FROM aa93 WHERE ? > aaa931/12 AND aaa932 IS NULL",
                avg).singleOrNull()
            ?: return Triple(avg, null, null)
        val rate = n(band["aaa933"]); val sks = n(band["sks"])
        var tax = bonus.multiply(rate).subtract(sks).setScale(2, RoundingMode.HALF_UP)
        if (tax < BigDecimal.ZERO) tax = BigDecimal.ZERO
        return Triple(avg, rate, tax)
    }

    /** MEASUREMENT_TOOLS_7: 年度逐月递推(断月即止) */
    private fun tools7(aac002: String?, aac003: String?, atc930: String?): Pair<BigDecimal, BigDecimal> {
        val ny = YearMonth.now().format(java.time.format.DateTimeFormatter.ofPattern("yyyy"))
        var jsny = YearMonth.now().format(java.time.format.DateTimeFormatter.ofPattern("yyyyMM")).toLong()
        val aae00r = jdbc.queryForList("SELECT aae00r FROM ac01 WHERE aac002=?", aac002)
            .firstOrNull()?.get("aae00r")?.toString()
        val qidian = jdbc.queryForObject(
            "SELECT aaa922 FROM aa92 WHERE aaa921=?", BigDecimal::class.java,
            if (aae00r == "1") "2" else "1")
        var taxSalary = BigDecimal.ZERO; var sks = BigDecimal.ZERO
        val recs = jdbc.queryForList(
            """SELECT COALESCE(SUM(COALESCE(atc93aa,0)),0) aa, aae001, COALESCE(SUM(COALESCE(atc93ab,0)),0) ab,
               COALESCE(SUM(COALESCE(atc93ad,0)),0) ad FROM tc93
               WHERE SUBSTR(aae001::text,1,4)=? AND aac002=? AND aac003=? AND atc930<>?::numeric
               AND aae001<>?::numeric GROUP BY aae001 ORDER BY aae001 DESC""",
            ny, aac002, aac003, atc930, jsny)
        for (rec in recs) {
            val m = (rec["aae001"] as Number).toLong()
            if (m != jsny - 1) return taxSalary to sks
            taxSalary = taxSalary.add(n(rec["ab"])).subtract(qidian)
            sks = sks.add(n(rec["ad"]))
            jsny -= 1
            if (jsny / 100 != ny.toLong()) return taxSalary to sks
        }
        return taxSalary to sks
    }

    fun salaryCompute(params: Map<String, Any?>): Map<String, Any?> {
        val atb900 = params["atb900"]?.toString()
        val atb930 = params["atb930"]?.toString()
        val atc931 = params["atc931"]?.toString()
        val atc937 = params["atc937"]?.toString()
        val atc932 = params["atc932"]?.toString()
        val paae011 = params["aae011"]?.toString()
        try {
            // 源: GET_PARA 入口调用(恒 -1, 共享变量语义—终态决定回滚)
            val (paraAp, paraMsg) = getPara()
            var ap = paraAp
            var em: String? = paraMsg
            // 残保金标准
            val atb90zStd = jdbc.queryForList(
                """SELECT COALESCE(atb90z_2,0) z FROM tb93_cbj WHERE aae001=?::numeric
                   AND atb930=?::numeric""",
                atc932?.let { if (it.length >= 4) it.substring(0, 4) else it }, atb930)
                .firstOrNull()?.get("z") as? BigDecimal ?: BigDecimal.ZERO
            // tb93: DECODE(atc937,'1',atb90a,atb90b), atb90y, aab001
            val tb93 = jdbc.queryForList(
                "SELECT CASE WHEN ?::numeric=1 THEN atb90a ELSE atb90b END mfee, atb90y, aab001 FROM tb93 WHERE atb930=?::numeric",
                atc937, atb930).firstOrNull() ?: throw RuntimeException("ORA-01403: 未找到任何数据 (TB93)")
            val mfee = n(tb93["mfee"])
            val vNy = YearMonth.now().format(java.time.format.DateTimeFormatter.ofPattern("yyyyMM"))
            val recs = jdbc.queryForList(
                """SELECT * FROM tc93 WHERE atc931=?::numeric AND atc937=?
                   AND atb930=?::numeric AND atc93g='0'""", atc931, atc937, atb930)
            for (rec in recs) {
                var atc9p2 = BigDecimal.ZERO; var atc9p3 = BigDecimal.ZERO; var keys1: String? = null
                val c90 = jdbc.queryForList("SELECT * FROM tc90 WHERE atc900=?::numeric", rec["atc900"])
                    .firstOrNull() ?: throw RuntimeException("ORA-01403: 未找到任何数据")
                // 1 刷新当月 AC10(比例恒空=GET_PARA 怪癖面: 基数覆写但金额=0×基数=0)
                val ac10 = jdbc.queryForList(
                    """SELECT * FROM ac10 WHERE aae001=aae002 AND aae001=?::numeric
                       AND aac103='0' AND atc9en='3' AND atc900=?::numeric""",
                    vNy, rec["atc900"]).singleOrNull()
                if (ac10 != null) {
                    if (c90["atc90g"]?.toString() == "1") {
                        jdbc.update(
                            """UPDATE ac10 SET aaa301=?, aaa302=?, aaa304=?, aaa305=?, aaa306=?,
                               bba001=0, bba002=0, bba003=0, bba004=0, bba005=0,
                               bba000=0, baa001=0, baa002=0, baa003=0, baa000=0, aac10a='0'
                               WHERE id=?""",
                            c90["aaa301"], c90["aaa302"], c90["aaa304"], c90["aaa305"], c90["aaa306"], ac10["id"])
                    }
                    if (c90["aaa407"]?.toString() == "1") {
                        jdbc.update(
                            "UPDATE ac10 SET aaa303=?, atc9u2=NULL, atc9v9=NULL, caa001=0, caa002=0 WHERE id=?",
                            c90["aaa303"], ac10["id"])
                    }
                    jdbc.update(
                        """UPDATE ac10 SET bba200=COALESCE(bba000,0)+COALESCE(caa001,0),
                           baa200=COALESCE(baa000,0)+COALESCE(caa002,0),
                           atc9eh=COALESCE(bba000,0)+COALESCE(caa001,0)+COALESCE(baa000,0)+COALESCE(caa002,0)
                           WHERE id=?""", ac10["id"])
                }
                // 2 险金头寸(首/非次×参保/否)
                var cntAc10 = BigDecimal.ZERO; var cntAll = BigDecimal.ZERO
                var baa200 = BigDecimal.ZERO; var bba200 = BigDecimal.ZERO
                var baa300 = BigDecimal.ZERO; var bba300 = BigDecimal.ZERO
                var atb90aSum = BigDecimal.ZERO; var atb90zSum = BigDecimal.ZERO
                var atc93ag = BigDecimal.ZERO
                var nMonths = BigDecimal.ONE
                if (c90["atc90g"]?.toString() == "1") {
                    if (atc937 == "1") {
                        val agg = jdbc.queryForList(
                            """SELECT SUM(CASE WHEN (aac104='1' OR aac105='1') AND atc9en<>'3' AND aac101='1' THEN 1 ELSE 0 END) c1,
                               SUM(CASE WHEN aac104='1' OR aac105='1' THEN 1 ELSE 0 END) c2,
                               SUM(CASE WHEN atc9en<>'3' THEN CASE WHEN aac104='1' THEN COALESCE(baa000,0) ELSE 0 END+CASE WHEN aac105='1' THEN COALESCE(caa002,0) ELSE 0 END ELSE 0 END) baa300,
                               SUM(CASE WHEN atc9en<>'3' THEN CASE WHEN aac104='1' THEN COALESCE(bba000,0) ELSE 0 END+CASE WHEN aac105='1' THEN COALESCE(caa001,0) ELSE 0 END ELSE 0 END) bba300,
                               SUM(CASE WHEN atc9en='3' THEN CASE WHEN aac104='1' THEN COALESCE(baa000,0) ELSE 0 END+CASE WHEN aac105='1' THEN COALESCE(caa002,0) ELSE 0 END ELSE 0 END) baa200,
                               SUM(CASE WHEN atc9en='3' THEN CASE WHEN aac104='1' THEN COALESCE(bba000,0) ELSE 0 END+CASE WHEN aac105='1' THEN COALESCE(caa001,0) ELSE 0 END ELSE 0 END) bba200
                               FROM ac10 WHERE aac103='0' AND atc9t4='3' AND aac109<>'9'
                               AND aae001=?::numeric AND aae002=?::numeric AND atc900=?::numeric""",
                            vNy, vNy, rec["atc900"]).firstOrNull()
                        if (agg != null && agg["c1"] != null) {
                            cntAc10 = n(agg["c1"]); cntAll = n(agg["c2"])
                            baa300 = n(agg["baa300"]); bba300 = n(agg["bba300"])
                            baa200 = n(agg["baa200"]); bba200 = n(agg["bba200"])
                        }
                        // 反馈失败退钱
                        val fb = jdbc.queryForList(
                            """SELECT COALESCE(SUM(CASE WHEN atc9en='1' THEN CASE WHEN aac104='1' THEN COALESCE(baa000,0) ELSE 0 END+CASE WHEN aac105='1' THEN COALESCE(caa002,0) ELSE 0 END ELSE 0 END),0) a,
                               COALESCE(SUM(CASE WHEN atc9en='1' THEN CASE WHEN aac104='1' THEN COALESCE(bba000,0) ELSE 0 END+CASE WHEN aac105='1' THEN COALESCE(caa001,0) ELSE 0 END ELSE 0 END),0) b
                               FROM ac10 WHERE atc9t4='3' AND aac109='9' AND aae002=?::numeric AND atc900=?::numeric""",
                            vNy, rec["atc900"]).firstOrNull()
                        baa300 = baa300.add(n(fb?.get("a")))
                        bba300 = bba300.add(n(fb?.get("b")))
                        // 个税调整提取(tc31)
                        atc93ag = extractTaxAdjust(rec, vNy)
                        atb90aSum = if (baa200 > BigDecimal.ZERO) mfee.multiply(cntAc10.add(BigDecimal.ONE))
                        else mfee.multiply(cntAc10)
                        if (atb90zStd > BigDecimal.ZERO && c90["atc909"]?.toString() != "03")
                            atb90zSum = atb90zStd.multiply(cntAll)
                    } else {
                        atb90aSum = mfee
                    }
                } else {
                    if (atc937 == "1") {
                        val cnt = jdbc.queryForObject(
                            """SELECT COUNT(1) FROM tc93 WHERE atc930<>?::numeric AND atc937='1'
                               AND atc900=?::numeric""", Long::class.java, rec["atc900"], c90["atc900"])!!
                        val aae002c90 = c90["aae002"]?.toString()
                        nMonths = if (cnt == 0L && aae002c90 != null && aae002c90.toLongOrNull() ?: 0 < vNy.toLong()) {
                            BigDecimal((vNy.toLong() / 100 * 12 + vNy.toLong() % 100) -
                                (aae002c90.toLong() / 100 * 12 + aae002c90.toLong() % 100) + 1)
                        } else BigDecimal.ONE
                        atc93ag = extractTaxAdjust(rec, vNy)
                        atb90aSum = mfee.multiply(nMonths)
                    } else {
                        atb90aSum = mfee
                    }
                    atb90zSum = BigDecimal.ZERO
                }
                // 3 应发(海外起征点面在 tools7; 本体 aa 公式含补偿金+免税+补发+年终奖)
                val aae00r = jdbc.queryForList("SELECT aae00r FROM ac01 WHERE aac001=?::numeric", rec["aac001"])
                    .firstOrNull()?.get("aae00r")?.toString()
                val qidian = jdbc.queryForObject(
                    "SELECT aaa922 FROM aa92 WHERE aaa921=?", BigDecimal::class.java,
                    if (aae00r == "1") "2" else "1")
                var t93 = rec.toMutableMap()
                val aa = n(rec["atc93x"]).add(n(rec["atc933"])).subtract(n(rec["atc934"]))
                    .subtract(n(rec["atc93l"])).subtract(n(rec["atc93y"])).add(n(rec["atc93m"]))
                    .add(n(rec["atc936"])).add(n(rec["atc935"])).add(n(rec["atc93k"]))
                t93["atc93aa"] = aa
                // 垫付链
                var vAtc93s = BigDecimal.ZERO
                var keys2 = ""
                for (r2 in jdbc.queryForList(
                    """SELECT * FROM tc93 WHERE atc93s>0 AND atc93ae='0' AND atc900=?::numeric
                       AND atc930<>?::numeric""", rec["atc900"], rec["atc930"])) {
                    vAtc93s = vAtc93s.add(n(r2["atc93s"]))
                    keys2 += "," + r2["atc930"]
                }
                keys2 = keys2.trim(',')
                t93["keys_2"] = keys2
                val aaNoK = aa.subtract(n(rec["atc93k"]))
                val head = baa200.add(baa300)
                if (aaNoK < head) {
                    // 当月工资不够承担险金个人部分
                    t93["atc93s"] = if (tb93["atb90y"]?.toString() == "1") head.subtract(aaNoK) else BigDecimal.ZERO
                    t93["atc93ae"] = "0"; t93["atc93ab"] = BigDecimal.ZERO; t93["atc93ad"] = BigDecimal.ZERO
                    t93["atc93ac"] = BigDecimal.ZERO; t93["atc93c"] = BigDecimal.ZERO; t93["atc93d"] = BigDecimal.ZERO
                } else {
                    var abBase: BigDecimal
                    if (aaNoK < head.add(vAtc93s)) {
                        abBase = aaNoK.subtract(head).subtract(n(rec["atc936"])).subtract(n(rec["atc93m"]))
                        t93["atc93s"] = BigDecimal.ZERO; t93["atc93ae"] = null; t93["keys_2"] = null; keys2 = ""
                    } else {
                        abBase = aaNoK.subtract(head).subtract(n(rec["atc936"])).subtract(n(rec["atc93m"])).subtract(vAtc93s)
                        t93["atc93s"] = vAtc93s.negate(); t93["atc93ae"] = null
                    }
                    // 当月其他次累计
                    val tax5 = jdbc.queryForList(
                        """SELECT COALESCE(SUM(COALESCE(atc93ab,0)),0) ab, COALESCE(SUM(COALESCE(atc93d,0)),0) d,
                           COALESCE(SUM(COALESCE(atc93k,0)),0) k, COALESCE(SUM(COALESCE(atc93ad,0)),0) ad,
                           COALESCE(SUM(COALESCE(atc93ac,0)),0) ac FROM tc93
                           WHERE atc930<>?::numeric AND aae002=?::numeric AND aac001=?""",
                        rec["atc930"], rec["aae002"], rec["aac001"]).firstOrNull()
                    val taxAb0 = n(tax5?.get("ab")); val taxAd0 = n(tax5?.get("ad"))
                    val taxK0 = n(tax5?.get("k")); val taxAc0 = n(tax5?.get("ac")); val taxD0 = n(tax5?.get("d"))
                    t93["atc93ab"] = taxAb0.add(abBase)
                    var taxSalary = if (n(t93["atc93ab"]) == taxAb0) BigDecimal.ZERO
                    else n(t93["atc93ab"]).subtract(qidian)
                    // 累计专项扣除
                    val tc30 = jdbc.queryForObject(
                        """SELECT COALESCE(SUM(COALESCE(atc301,0)+COALESCE(atc302,0)+COALESCE(atc303,0)
                           +COALESCE(atc304,0)+COALESCE(atc305,0)+COALESCE(atc306,0)),0)
                           FROM tc30 WHERE atc900=?::numeric AND aae001=?::numeric""",
                        BigDecimal::class.java, rec["atc900"], vNy)
                    // 年度递推
                    val (histTax, histSa) = tools7(rec["aac002"]?.toString(), rec["aac003"]?.toString(), rec["atc930"]?.toString())
                    taxSalary = taxSalary.add(histTax).subtract(tc30)
                    var taxSa = BigDecimal.ZERO
                    if (taxSalary > BigDecimal.ZERO) {
                        // 旧体活证(桥单060): 无 aaa935 圈定→三档集('1'工资/'2'年终奖/'9'劳务)区间重叠,
                        // 任何正应税额必中 3 行→ORA-01422 直爆外层(单行 SQLERRM 面)→终稿 -1
                        val bands = jdbc.queryForList(
                            "SELECT aaa933, aaa934 FROM aa93 WHERE ? > aaa931 AND ? <= aaa932",
                            taxSalary, taxSalary)
                        if (bands.size > 1) throw RuntimeException("ORA-01422: 实际返回的行数超出请求的行数")
                        val band = bands.singleOrNull()
                            ?: throw RuntimeException("ORA-01403: 未找到任何数据")
                        taxSa = taxSalary.multiply(n(band["aaa933"])).subtract(n(band["aaa934"]))
                    }
                    if (n(t93["atc93ab"]) == taxAb0) {
                        t93["atc93ad"] = BigDecimal.ZERO
                    } else {
                        val huipan = jdbc.queryForObject(
                            """SELECT COALESCE(SUM(COALESCE(aae31k,0)),0) FROM tc31
                               WHERE aae001=?::numeric AND aac002=? AND atc312='1'""",
                            BigDecimal::class.java, vNy, rec["aac002"])
                        t93["atc93ad"] = taxSa.subtract(taxAd0).subtract(huipan)
                    }
                    if (n(t93["atc93ad"]) < BigDecimal.ZERO) t93["atc93ad"] = BigDecimal.ZERO
                    // 年终奖个税
                    if (n(rec["atc93k"]) > BigDecimal.ZERO) {
                        val bonus = n(rec["atc93k"]).add(taxK0)
                        val (_, _, taxB) = tools5(bonus)
                        // 旧体 tools5 吞错回 NULL 税 → TO_NUMBER(NULL)=NULL → ATC93AC 置 NULL 续跑
                        t93["atc93ac"] = taxB?.subtract(taxAc0)
                    } else t93["atc93ac"] = BigDecimal.ZERO
                    t93["atc93d"] = n(t93["atc93ac"]).add(n(t93["atc93ad"]))
                    t93["atc93c"] = if (keys2 != "0")
                        aa.subtract(n(t93["atc93ac"])).subtract(n(t93["atc93ad"]))
                            .subtract(baa200).subtract(baa300).subtract(vAtc93s).add(atc93ag)
                    else aa.subtract(n(t93["atc93ac"])).subtract(n(t93["atc93ad"]))
                        .subtract(baa200).subtract(baa300).add(atc93ag)
                    if (n(t93["atc93c"]) < BigDecimal.ZERO) {
                        t93["atc93e"] = t93["atc93c"]; t93["atc93c"] = BigDecimal.ZERO
                    } else t93["atc93e"] = BigDecimal.ZERO
                    t93["atc93ab"] = n(t93["atc93ab"]).subtract(taxAb0)
                }
                // 体检费
                for (item in jdbc.queryForList(
                    """SELECT * FROM tc9p WHERE atc9p4='0' AND aae002=?::numeric
                       AND atb930=?::numeric AND aac001=?::numeric""",
                    rec["aae001"], c90["atb930"], rec["aac001"])) {
                    atc9p2 = atc9p2.add(n(item["atc9p2"]))
                    atc9p3 = atc9p3.add(n(item["atc9p3"]))
                    keys1 = (keys1 ?: "") + "," + item["atc9p0"]
                    jdbc.update("UPDATE tc9p SET atc9p4='1' WHERE atc9p0=?", item["atc9p0"])
                }
                keys1 = keys1?.trim(',')
                // 大 UPDATE(ATB90A 三叉 CASE)
                // 单445 批2 M31: 判零 equals 族收敛——BigDecimal.equals 含 scale(0.00≠0·列 scale=2 时
                // aa 判零恒 false), 改 compareTo 数值判=与 SQL 腿 :342 CASE ?::numeric=0 双腿一致(旧端
                // 新结算包体 :714-723/:750-762 两腿同款守卫·Oracle NUMBER 数值判天然一致)。atc937 判定
                // 同步收二次分叉: 字符串 != "1" → 数值判(与 SQL ?::numeric<>'1' 同语义·'01'/'1.0' 形态
                // 一致; 现网 tc93.atc937 '1'-'5' 纯数字 0 非数字形态 2026-12-17 实拍)。
                val atb90aNew = if (n(rec["atc937"]).compareTo(BigDecimal.ONE) != 0 &&
                    n(t93["atc93aa"]).compareTo(BigDecimal.ZERO) == 0)
                    BigDecimal.ZERO
                else if (atb90aSum.compareTo(BigDecimal.ZERO) == 0 && n(t93["atc93aa"]) > BigDecimal.ZERO) mfee
                else atb90aSum
                // 单445 批2 M49: 旧端行内 CASE(REC.AAE013 程序内求值·新结算包体 :735-740)直译成 SQL
                // 绑定 CASE 后 pgjdbc 对 NULL 绑定发 unspecified OID→Parse "could not determine data
                // type of parameter $25" 语句级必炸(NULL 行恰是 '正常核算' 要服务的形态)——应用侧并值
                // (绑定处 ?: '正常核算')=旧端程序内求值载体等价·NULL 行恢复旧语义写 '正常核算'。
                jdbc.update(
                    """UPDATE tc93 SET atc93aa=?, atc93ab=?, atc93d=?, atc93c=?, atc93s=?, atc93ac=?,
                       atc93ad=?, atc93ae=?, atc93e=?,
                       atb90a=(CASE WHEN ?::numeric<>'1' AND ?::numeric=0 THEN 0
                         ELSE (CASE WHEN ?::numeric=0 AND ?::numeric>0 THEN ? ELSE ? END) END),
                       bba200=?, baa200=?, bba300=?, baa300=?, atc9p2=?, atc9p3=?, keys_1=?, keys_2=?,
                       atb90z=?, atc93w=COALESCE(atc93w,'0'),
                       aae013=?,
                       atc93p='0', atc93g='1', aae114='1', aae214='1', atc93ag=?
                       WHERE atc930=?::numeric""",
                    t93["atc93aa"], t93["atc93ab"], t93["atc93d"], t93["atc93c"], t93["atc93s"],
                    t93["atc93ac"], t93["atc93ad"], t93["atc93ae"], t93["atc93e"],
                    rec["atc937"], n(t93["atc93aa"]), atb90aSum, n(t93["atc93aa"]), mfee, atb90aSum,
                    bba200, baa200, bba300, baa300, atc9p2, atc9p3, keys1, t93["keys_2"],
                    atb90zSum, rec["aae013"] ?: "正常核算", atc93ag, rec["atc930"])
                // N_MONEY → MOD_TC91
                val nMoney = n(t93["atc93aa"]).add(bba200).add(bba300).add(n(t93["atc93s"]))
                    .add(atb90aNew).add(atc9p2).add(atc9p3).add(atb90zSum)
                tdd.modTc91((rec["atc900"] as Number).toLong(), nMoney, (rec["atc930"] as Number).toLong())
                jdbc.update(
                    """UPDATE tc93 SET atc93w=COALESCE(atc93w,'0'),
                       aae013=?,
                       atc93p='0', atc93g='1', aae114='1', aae214='1' WHERE atc930=?::numeric""",
                    rec["aae013"] ?: "正常核算", rec["atc930"])
                // 偿还行
                if (rec["keys_2"] != null) {
                    for (tok in rec["keys_2"].toString().split(",").map { it.trim() }.filter { it.isNotEmpty() }) {
                        jdbc.update(
                            "UPDATE tc93 SET atc93ae='1' WHERE atc93ae='0' AND atc930=?::numeric", tok)
                    }
                }
                if (rec["atc937"]?.toString() == "1") {
                    jdbc.update(
                        """UPDATE ac10 SET atc930=?::numeric, aac103='1' WHERE aac103='0'
                           AND atc9t4='3' AND aae002=?::numeric AND aae001=?::numeric AND atc900=?::numeric""",
                        rec["atc930"], vNy, vNy, rec["atc900"])
                }
            }
            if (atc937 == "1") {
                jdbc.update(
                    """UPDATE tc8s SET atc93g='1' WHERE atc93g='0' AND atc97a='1'
                       AND aae002=?::numeric AND atb930=?::numeric""",
                    vNy, atb930)
            }
            // 终态: GET_PARA 恒 -1(共享变量末次写定; 净效=整批回滚)
            return fail(ap, em)
        } catch (e: Exception) {
            return fail(-1, "费用结算程序出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    /** tc31 个税调整提取(AAE100 '0'→'1', ATC930 回写) */
    private fun extractTaxAdjust(rec: Map<String, Any?>, vNy: String): BigDecimal {
        val cnt = jdbc.queryForObject(
            """SELECT COUNT(1) FROM tc31 WHERE aae100='0' AND aac002=? AND aac003=?
               AND aae001<=?::numeric""", Long::class.java, rec["aac002"], rec["aac003"], vNy)!!
        if (cnt > 0) {
            val sum = jdbc.queryForObject(
                """SELECT COALESCE(SUM(atc311),0) FROM tc31 WHERE aae100='0' AND aac002=?
                   AND aac003=? AND aae001<=?::numeric""",
                BigDecimal::class.java, rec["aac002"], rec["aac003"], vNy)
            jdbc.update(
                """UPDATE tc31 SET aae100='1', atc930=?::numeric WHERE aae100='0'
                   AND aac002=? AND aac003=? AND aae001<=?::numeric""",
                rec["atc930"], rec["aac002"], rec["aac003"], vNy)
            return sum
        }
        return BigDecimal.ZERO
    }
}

/** /proc 注册面: PKG_RCPQ_FZ_新结算.PRC_SALARYCOMPUTE */
@Component
class TdFzJsSalaryComputeProc(private val c: TdFzJsCases) : ProcHandler {
    override fun procName() = "PKG_RCPQ_FZ_新结算.PRC_SALARYCOMPUTE"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.salaryCompute(params)
}
