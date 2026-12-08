package com.jlrc.rcpq.service.td

import com.jlrc.rcpq.service.proc.ProcHandler
import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.stereotype.Component
import org.springframework.transaction.annotation.Transactional
import org.springframework.transaction.interceptor.TransactionAspectSupport
import java.math.BigDecimal
import java.math.RoundingMode
import java.time.LocalDate

/**
 * PKG_工资发放 六件 + 依赖三件(桥单 20261130-060 B6-2, 源=work/pkg_all/PACKAGE_BODY_PKG_工资发放.sql
 * + PROCEDURE_PRC_SALARYCOMPUTE_SH.sql + func_parse_money.sql):
 * - PRC_TC93_PASS(9参, L1172): ATC930 逗号串逐件委托 PRC_SALARYCOMPUTE_SH(**活体=TC93/TC90 两查+
 *   UPDATE TC93 七列**(atc93p='0'+审计五件+AAE236); AC10 机器补/PKG_RCPQ_HM.PRC_UPDATE_TC93_AC10
 *   大段源内已注释=死块不实现); TC93_PASS 本体无异常段, NDF 直抛连接层→新侧归 -1 JSON 面(形状差异)
 * - PRC_计算补偿金(13参, L1210): 补偿月数(月>6 进整年否则+0.5, 封顶24)+近12月窗口应发和
 *   (V_TC93_TC9AA: AA-W4-W21-W33, 按 AAC003+AAC002 匹配非 aac001 — 照抄); **源怪癖: ATD049='1' 时
 *   待通知金=窗口 SUM(变量名 N_ATC93AA_LAST 实取 SUM, MAX(AAE002) 存 N_MAX 未用)** 照抄;
 *   除零→-1 'PKG_RCPQ_WY.PRC_GET_INFO调用出错…'(源文案); NULL 传播逐点对齐(ATC90I 空→全链 NULL,
 *   ATD044='个月'); 大写=F_PARSE_MONEY(...,0)
 * - PRC_工资导入提交(6参, L2366): 花名册委托 TdRosterCases.roster()(045 波在册); TC95_BP 表头行
 *   A1..A51 逐列名→TC93 列映射(PRC_工资细项赋值 L1781, 47 对, TO_NUMBER(NVL(v,0)) 失败→0);
 *   **源怪癖: A50/A51 两列均传 R.A49**; 基行存在→DELETE+INSERT 整行替换(键=基行 ATC930);
 *   AAE002 空→'累计计税年月不能为空' 整过程 RETURN(回滚净效); 行级未签订→N_OK=2 标注续行
 *   (源内 PRC_添加工资花名册 补救块已注释=不实现); 无外层异常段→意外错归 -1(形状差异)
 * - PRC_按单位计算平均工资(6参, L3): TC93_PJGZ 重建(按户头 atb90r='3' 全单元), 四分支
 *   (LB 1应发/2实发 × NZJ 0不含/1含年终奖 ATC9AAB); PJGZ=ROUND(NVL(总额,0)/月数,2), 月数0→0
 * - PRC_修改工资细项模板(5参, L193): **A 档怪癖: PRM_FLAG 恒 '0'**(两差集死码, 保留执行面=错误面) 照抄
 * - PRC_工资花名册前台(4参, L2752): TC93_CHECK 重建(UNION 双支合同族 ORDER BY AAE036, checkid=seq,
 *   atc937 恒 1), '2'待审阻断面
 * - F_PARSE_MONEY Kotlin 化: TO_CHAR 13 位域溢出面+逐位 DECODE(反序拼装)+TRANSTYPE=0 十七步清洗+
 *   前导字素剥离+首'整'→'零元整'
 */
@Component
class TdWageCases(
    private val jdbc: JdbcTemplate,
    private val s: TdSettleSupport,
    private val roster: TdRosterCases,
) {
    private val ok = 1
    private val err = -1
    private val z = BigDecimal.ZERO

    private class WageException(val msg: String) : RuntimeException(msg)

    /** 共享 apcode/msg(源 OUT 共享变量语义: 子过程入口置1, 末次写定终值) */
    private class Ctx { var ap = 1; var em: String? = null }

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

    private fun asDate(t: Any?): LocalDate? = when (t) {
        null -> null
        is java.sql.Timestamp -> t.toLocalDateTime().toLocalDate()
        is java.sql.Date -> t.toLocalDate()
        is java.time.LocalDate -> t
        else -> null
    }

    /** 名字清洗(源四 REPLACE: CR/LF/TAB/空格) */
    private fun cleanXm(x: Any?): String =
        (x?.toString() ?: "").replace("\r", "").replace("\n", "").replace("\t", "").replace(" ", "")

    /** TO_NUMBER(NVL(v,0)): null/''→0, 非数值→分支 EXCEPTION→0 */
    private fun num0(v: Any?): BigDecimal {
        val t = v?.toString()?.trim()
        return if (t.isNullOrEmpty()) z else t.toBigDecimalOrNull() ?: z
    }

    /** PRC_工资细项赋值 47 对映射(源 L1781-2120 逐对抽取) */
    private val xmCol: Map<String, String> = listOf(
        "累计计税年月" to "aae002", "工资发放年月" to "aae002",
        "基本工资" to "atc93x", "扣款" to "atc934", "补发工资" to "atc935",
        "奖金" to "atc93w1", "加班费" to "atc93w2", "餐补" to "atc93w3",
        "独生子女费（免）" to "atc93w4", "有毒有害津贴" to "atc93w5", "双一流" to "atc93w6",
        "房租" to "atc93w7", "交通费用" to "atc93w8", "岗位工资" to "atc93w9",
        "绩效奖金" to "atc93w10", "一次性奖金" to "atc93w11", "津贴" to "atc93w12",
        "合计夜餐费" to "atc93w13", "合计加班费" to "atc93w14", "补发" to "atc93w15",
        "补贴2（餐现）" to "atc93w16", "补发（体检费）" to "atc93w17",
        "病假扣款" to "atc93w18", "事假扣款" to "atc93w19", "大众班车费（扣）" to "atc93w20",
        "年终奖" to "atc93k", "采暖费（免）" to "atc93w21", "高危补助" to "atc93w22",
        "体检费" to "atc93w23", "补贴" to "atc93w24", "业绩津贴" to "atc93w25",
        "伙食费" to "atc93w26", "采访补助" to "atc93w27", "返餐费（返）" to "atc93x1",
        "福利费（返）" to "atc93x5", "个人缴纳现金（交）" to "atc93x3",
        "偶然所得税（税）" to "atc93w28", "个人所得税" to "atc93d", "个人其他调整" to "atc93ag",
        "扣伙食补助" to "atc93w29", "补收单位服务费" to "atc93w30", "补收个人服务费" to "atc93w31",
        "其他工资" to "atc93w32", "其他免税" to "atc93w33", "其他返单位" to "atc93w34",
        "交通补贴" to "atc93w35", "特殊班次补助" to "atc93w36",
    ).toMap()

    /** 重新赋值列(源 NVL(...,0) 面; aae002 直传不 NVL) */
    private val reassignCols = xmCol.values.filter { it != "aae002" }.distinct()

    // ---------- F_PARSE_MONEY (work/func_parse_money.sql) ----------
    fun parseMoney(lower: BigDecimal?, transtype: Int): String? {
        if (lower == null) return null
        val d = lower.setScale(2, RoundingMode.HALF_UP)
        if (d.abs() >= BigDecimal("10000000000000"))
            return "转换金额超过计算范围(计算范围为:计算范围为: 0 - 9,999,999,999,999.99)"
        val str = d.toPlainString().let { if (it.contains('.')) it else "$it.00" }
        val digit = mapOf('0' to "零", '1' to "壹", '2' to "贰", '3' to "叁", '4' to "肆",
            '5' to "伍", '6' to "陆", '7' to "柒", '8' to "捌", '9' to "玖", '.' to "元")
        val unit = mapOf(1 to "分", 2 to "角", 5 to "拾", 6 to "佰", 7 to "仟", 8 to "万",
            9 to "拾", 10 to "佰", 11 to "仟", 12 to "亿", 13 to "拾", 14 to "佰", 15 to "仟", 16 to "万")
        val up = StringBuilder()
        for (i in 1..str.length) {
            val ch = str[str.length - i]
            up.insert(0, (digit[ch] ?: "") + (unit[i] ?: ""))
        }
        var v = up.toString()
        if (transtype == 0) {
            for (r in listOf("零拾" to "零", "零佰" to "零", "零仟" to "零", "零零零" to "零",
                    "零零" to "零", "零角零分" to "整", "零分" to "整", "零角" to "零",
                    "零亿零万零元" to "亿元", "亿零万零元" to "亿元", "零亿零万" to "亿",
                    "零万零元" to "万元", "万零元" to "万元", "零亿" to "亿", "零万" to "万",
                    "零元" to "元", "零零" to "零")) v = v.replace(r.first, r.second)
        }
        v = v.dropWhile { it in "元零角分" }
        if (v.startsWith("整")) v = "零元整"
        return v
    }

    // ---------- PRC_SALARYCOMPUTE_SH 活体面 ----------
    private fun salaryComputeSh(ctx: Ctx, atc930: Any, aae011: String?, aae017: String?,
                                aae019: String?, aae020: String?, aae022: String?) {
        ctx.ap = 1 // 子过程入口置 1
        val t93 = jdbc.queryForList("SELECT * FROM tc93 WHERE atc930=?::numeric", atc930).firstOrNull()
            ?: throw WageException("结算工资信息出错，错误信息：ORA-01403: 未找到任何数据，请将错误信息发给维护工程师")
        jdbc.queryForList("SELECT * FROM tc90 WHERE atc900=?::numeric", t93["atc900"]).firstOrNull()
            ?: throw WageException("结算工资信息出错，错误信息：ORA-01403: 未找到任何数据，请将错误信息发给维护工程师")
        // 源 IF P_APCODE='1' — 入口恒 1(中间调用全注释) → UPDATE 恒执行
        jdbc.update(
            """UPDATE tc93 SET atc93p='0', aae211=?, aae217=?, aae236=now(),
               aae219=?, aae220=?, aae222=? WHERE aae001=?::numeric AND atb930=?::numeric""",
            aae011, aae017, aae019, aae020, aae022, t93["aae001"], t93["atb930"])
    }

    /** PKG_工资发放.PRC_TC93_PASS */
    fun tc93Pass(params: Map<String, Any?>): Map<String, Any?> {
        val ctx = Ctx()
        try {
            val tokens = params["atc930"]?.toString()
                ?.split(',')?.map { it.trim() }?.filter { it.isNotEmpty() } ?: emptyList()
            for (t in tokens) {
                val r = jdbc.queryForList("SELECT atc930, atc900, atc937 FROM tc93 WHERE atc930=?::numeric", t)
                    .firstOrNull()
                    // 源无异常段: NDF 直抛连接层 → 新侧归 -1(JSON 面, 形状差异)
                    ?: return fail(err, "ORA-01403: 未找到任何数据 (TC93.ATC930=$t)")
                try {
                    salaryComputeSh(ctx, r["atc930"] ?: t, params["aae011"]?.toString(),
                        params["aae017"]?.toString(), params["aae019"]?.toString(),
                        params["aae020"]?.toString(), params["aae022"]?.toString())
                } catch (e: WageException) {
                    // 源: 子过程 OTHERS 捕获置 -1 后返回, 主循环继续(共享变量末次写定终值)
                    ctx.ap = err; ctx.em = e.msg
                }
            }
        } catch (e: WageException) {
            return fail(err, e.msg)
        } catch (e: Exception) {
            return fail(err, em1(e))
        }
        return fail(ctx.ap, ctx.em)
    }

    // ---------- PRC_计算补偿金 ----------
    fun jisuanBuchangjin(params: Map<String, Any?>): Map<String, Any?> {
        val atc900 = params["atc900"]?.toString()
        val atb930 = params["atb930"]?.toString()
        val atd049 = params["atd049"]?.toString()
        val errMsg = { d: String? -> "PKG_RCPQ_WY.PRC_GET_INFO调用出错，错误信息：${d}请将错误信息发给维护工程师" }
        try {
            // 真发现#13(257 对拍实弹): Oracle SELECT ATB90Y INTO 对 NULL 值不抛 NO_DATA_FOUND —
            // 旧写法 firstOrNull()?.get("atb90y") ?: NDF 把"行存在但 ATB90Y=NULL"误判成未找到。
            // 行缺失才 NDF; 值 NULL 合法透传(OUT atb90y=null, appCode=1)
            val tb93Row = jdbc.queryForList("SELECT atb90y FROM tb93 WHERE atb930=?::numeric", atb930)
                .firstOrNull()
                ?: return fail(err, errMsg("ORA-01403: 未找到任何数据"))
            val atb90y = tb93Row["atb90y"]
            val c90 = jdbc.queryForList("SELECT * FROM tc90 WHERE atc900=?::numeric", atc900).firstOrNull()
                ?: return fail(err, errMsg("ORA-01403: 未找到任何数据"))

            val ymOf = { x: LocalDate? -> if (x == null) null else x.year * 12 + x.monthValue }
            val bD = asDate(c90["atc90b"]); val iD = asDate(c90["atc90i"])
            var atd042: BigDecimal? = null; var atd044: String? = null
            if (bD != null) {
                // Oracle NULL 传播: ATC90I 空 → MONTHS_BETWEEN=NULL → 全链 NULL, ATD044='个月'
                val nMonths = ymOf(iD)?.let { it - ymOf(bD)!! + 1 }
                val nYear = nMonths?.let { Math.floorDiv(it, 12) }
                val nMonth = nMonths?.let { Math.floorMod(it, 12) }
                atd042 = when {
                    nMonth == null -> null
                    nMonth > 6 -> BigDecimal(nYear!! + 1)
                    else -> BigDecimal("$nYear.5")
                }
                if (atd042 != null && atd042 > BigDecimal(24)) atd042 = BigDecimal(24)
                atd044 = if (nYear != null && nYear > 0) "${nYear}年${nMonth}个月" else "${nMonth ?: ""}个月"
            } else {
                atd042 = z; atd044 = ""
            }
            // JSNY: 合同实际终止年月, 当月无工资行则前移一月
            var jsny: String? = iD?.let { "%04d%02d".format(it.year, it.monthValue) }
            if (jsny != null) {
                val cnt = jdbc.queryForObject(
                    "SELECT COUNT(1) FROM tc93 WHERE aae002=?::numeric AND aac001=?",
                    Long::class.java, jsny.toBigDecimal(), c90["aac001"])!!
                if (cnt == 0L) jsny = s.monthAdd(jsny!!, -1)
            }
            val ksny: String? = jsny?.let { s.monthAdd(it, -11) }
            val win = { sel: String ->
                jdbc.queryForObject(
                    """SELECT $sel FROM v_tc93_tc9aa
                       WHERE aae002 >= ?::numeric AND aae002 <= ?::numeric AND aac003=? AND aac002=?""",
                    Any::class.java, ksny?.toBigDecimal(), jsny?.toBigDecimal(),
                    c90["aac003"], c90["aac002"])
            }
            val atd041 = win("SUM(atc93aa::numeric) - COALESCE(SUM(atc93w4),0) - COALESCE(SUM(atc93w21),0) - COALESCE(SUM(atc93w33),0)") as BigDecimal?
            val cnt41 = win("COUNT(DISTINCT aae002)") as Long
            val atd045: BigDecimal? = when {
                atd041 == null -> null // NULL/0 = NULL 不报错
                cnt41 == 0L -> return fail(err, errMsg("ORA-01476: 除数等于 0"))
                else -> atd041.divide(cnt41.toBigDecimal(), 2, RoundingMode.HALF_UP)
            }
            var atd043: BigDecimal? =
                if (atd045 == null || atd042 == null) null
                else atd045.multiply(atd042).setScale(2, RoundingMode.HALF_UP)
            var atd04a: BigDecimal? = null
            if (atd049 == "1") {
                atd04a = win("SUM(atc93aa::numeric) - COALESCE(SUM(atc93w4),0) - COALESCE(SUM(atc93w21),0) - COALESCE(SUM(atc93w33),0)") as BigDecimal?
                atd043 = if (atd043 == null || atd04a == null) null
                else atd043.add(atd04a).setScale(2, RoundingMode.HALF_UP)
            }
            val atd04b = parseMoney(atd043, 0)
            return fail(ok, null) + mapOf(
                "atb90y" to atb90y, "atd044" to atd044, "atd041" to atd041, "atd04a" to atd04a,
                "atd045" to atd045, "atd042" to atd042, "atd043" to atd043, "atd04b" to atd04b)
        } catch (e: Exception) {
            return fail(err, errMsg(em1(e)))
        }
    }

    // ---------- PRC_工资导入提交 ----------
    fun daoruTijiao(params: Map<String, Any?>): Map<String, Any?> {
        val ace100 = params["ace100"]?.toString()
        val atb930 = params["atb930"]?.toString()
        val aae002 = params["aae002"]?.toString()
        val atc937 = params["atc937"]?.toString()
        val aae011 = params["aae011"]?.toString()
        try {
            jdbc.queryForList("SELECT * FROM sys_org_user_unit WHERE aae011=?", aae011).firstOrNull()
                ?: return fail(err, "查询经办人信息出错，错误信息：ORA-01403: 未找到任何数据，请将错误信息发给维护工程师")
            jdbc.queryForList("SELECT * FROM tb93 WHERE atb930=?::numeric", atb930).firstOrNull()
                ?: return fail(err, "不符合办理条件，原因为获取结算单元信息失败")
            val gate = jdbc.queryForObject(
                """SELECT COUNT(1) FROM tc93 WHERE aae214='1' AND atc937=?
                   AND atc931=?::numeric AND atb930=?::numeric""",
                Long::class.java, atc937, aae002, atb930)!!
            if (gate > 0) return fail(err, "不符合办理条件，原因为当月工资表已经确认")
            try {
                roster.roster(atb930!!, aae002!!, atc937!!, aae011!!)
            } catch (e: SettleRet) {
                return fail(e.code, e.msg)
            }
            // 表头行(NDF/多行同态: Oracle SELECT INTO 0/2+ 行均抛)
            val title = jdbc.queryForList(
                "SELECT * FROM tc95_bp WHERE aac003='姓名' AND ace100=?::numeric", ace100)
                .singleOrNull()
                ?: return fail(err, "不符合办理条件，原因为获取表头失败，批次号为：$ace100")
            jdbc.update("UPDATE tc95_bp SET ace10a='1' WHERE id=?", title["id"])
            val rows = jdbc.queryForList(
                "SELECT * FROM tc95_bp WHERE aac003<>'姓名' AND ace100=?::numeric ORDER BY id", ace100)
            for (r in rows) {
                var nOk = 1
                var vMsg: String? = null
                val base = jdbc.queryForList(
                    """SELECT * FROM tc93 WHERE atc937=? AND atc931=?::numeric
                       AND atb930=?::numeric AND aac003=? AND aac002=?""",
                    atc937, aae002, atb930, r["aac003"], r["aac002"]).singleOrNull()
                if (base == null) {
                    // 源: NDF/TOO_MANY_ROWS 同入 EXCEPTION → 标注续行(添加花名册补救块已注释=不实现)
                    nOk = 2
                    vMsg = "员工未与此结算单元签订过合同"
                } else {
                    val gz = HashMap<String, BigDecimal?>()
                    for (i in 1..51) {
                        val k = "a$i"
                        val col = xmCol[cleanXm(title[k])]
                        if (col != null) gz[col] = num0(r[k]) // TO_NUMBER(NVL(v,0)) 失败→0
                    }
                    // 源怪癖: A50/A51 的 PRM_VALUE 均 R.A49 — 上面 i=50/51 取 r["a50"]/["a51"] 不对,
                    // 忠实改为: i=50,51 用 r["a49"] (见下覆写)
                    gz[xmCol[cleanXm(title["a50"])] ?: ""] = num0(r["a49"])
                    gz[xmCol[cleanXm(title["a51"])] ?: ""] = num0(r["a49"])
                    gz.remove("")
                    val aae002v = gz["aae002"]
                    if (aae002v == null) {
                        return fail(err, "累计计税年月不能为空，请下载最新工资模板！")
                    }
                    val out = base.toMutableMap()
                    for (c in reassignCols) out[c] = gz[c] ?: z // NVL(R_GZ.col, 0)
                    out["aae002"] = aae002v // 直传不 NVL
                    jdbc.update("DELETE FROM tc93 WHERE atc930=?", base["atc930"])
                    s.insertRow("tc93", out)
                }
                jdbc.update("UPDATE tc95_bp SET ace10a=?, ace10b=? WHERE id=?", nOk, vMsg, r["id"])
            }
            return fail(ok, null)
        } catch (e: SettleRet) {
            return fail(e.code, e.msg)
        } catch (e: Exception) {
            // 源无外层异常段 → 意外错归 -1(形状差异)
            return fail(err, em1(e))
        }
    }

    // ---------- PRC_按单位计算平均工资 ----------
    fun danweiPjgz(params: Map<String, Any?>): Map<String, Any?> {
        val atb930 = params["atb930"]?.toString()
        val ksny = params["ksny"]?.toString()
        val jsny = params["jsny"]?.toString()
        val lb = params["lb"]?.toString()
        val nzj = params["nzj"]?.toString()
        try {
            jdbc.update("DELETE FROM tc93_pjgz WHERE atb930=?::numeric", atb930)
            val rows = jdbc.queryForList(
                """SELECT a.*, b.atb931 FROM tc90 a, tb93 b
                   WHERE a.atb930=b.atb930 AND a.atb90r='3' AND a.atb930=?::numeric""", atb930)
            for (r in rows) {
                val binds = arrayOf<Any?>(ksny?.toBigDecimal(), jsny?.toBigDecimal(), r["aac003"], r["aac002"])
                val sel = when {
                    lb == "1" && nzj == "0" ->
                        "SUM(atc93aa::numeric) - COALESCE(SUM(atc93w4),0) - COALESCE(SUM(atc93w21),0) - COALESCE(SUM(atc93w33),0)"
                    lb == "1" && nzj == "1" ->
                        "SUM(atc93aa::numeric) + COALESCE(SUM(COALESCE(atc9aab::numeric,0)),0) - COALESCE(SUM(atc93w4),0) - COALESCE(SUM(atc93w21),0) - COALESCE(SUM(atc93w33),0)"
                    lb == "2" && nzj == "0" -> "SUM(atc93c::numeric)"
                    lb == "2" && nzj == "1" -> "SUM(atc93c::numeric) + COALESCE(SUM(COALESCE(atc9aab::numeric,0)),0)"
                    else -> null // 四支外: GZZE/GZYS 保持空
                }
                var gzze: BigDecimal? = null
                var gzys: Long? = null
                if (sel != null) {
                    gzze = jdbc.queryForObject("SELECT $sel FROM v_tc93_tc9aa WHERE aae002>=?::numeric AND aae002<=?::numeric AND aac003=? AND aac002=?",
                        BigDecimal::class.java, *binds)
                    gzys = jdbc.queryForObject("SELECT COUNT(DISTINCT aae002) FROM v_tc93_tc9aa WHERE aae002>=?::numeric AND aae002<=?::numeric AND aac003=? AND aac002=?",
                        Long::class.java, *binds)
                }
                // 源: IF NVL(GZYS,0)<>0 THEN PJGZ=ROUND(NVL(GZZE,0)/NVL(GZYS,0),2) ELSE 0
                val pjgz = if ((gzys ?: 0L) != 0L)
                    (gzze ?: z).divide(gzys!!.toBigDecimal(), 2, RoundingMode.HALF_UP) else z
                val row = linkedMapOf<String, Any?>(
                    "id" to jdbc.queryForObject("SELECT nextval('seq_tc93_pjgz_id')", Long::class.java),
                    "atb900" to r["atb900"], "atc900" to r["atc900"], "aab001" to r["aab001"],
                    "aab004" to r["aab004"], "atb930" to r["atb930"], "atb931" to r["atb931"],
                    "aac003" to r["aac003"], "aac002" to r["aac002"],
                    "dbegin" to ksny?.toBigDecimal(), "dend" to jsny?.toBigDecimal(), "gzze" to gzze, "gzys" to gzys, "pjgz" to pjgz)
                try {
                    s.insertRow("tc93_pjgz", row)
                } catch (e: Exception) {
                    // 源 per-row EXCEPTION → DEF_ERR '计算平均工资出错' 续行; PG 毒化事务不可续写(铁律4)
                    // → 归并外层同文案(净效同: -1+回滚)
                    throw WageException("计算平均工资出错：${em1(e)}")
                }
            }
            return fail(ok, null)
        } catch (e: WageException) {
            return fail(err, e.msg)
        } catch (e: Exception) {
            return fail(err, "计算平均工资出错：${em1(e)}")
        }
    }

    // ---------- PRC_修改工资细项模板 ----------
    fun xiugaiMuban(params: Map<String, Any?>): Map<String, Any?> {
        val atb930 = params["atb930"]?.toString()
        val atc931 = params["atc931"]?.toString()
        val atc932 = params["atc932"]?.toString()
        val atc937 = params["atc937"]?.toString()
        try {
            val cnt = jdbc.queryForObject(
                """SELECT COUNT(1) FROM tc93 WHERE atc93w='0' AND atb930=?::numeric
                   AND atc931=?::numeric AND atc932=?::numeric AND atc937=?""",
                Long::class.java, atb930, atc931, atc932, atc937)!!
            if (cnt > 0) {
                // 两差集(源 TAB_MIN1/TAB_MIN2)结果不进 FLAG(恒'0'怪癖), 仅保留执行面=错误面
                jdbc.queryForList(
                    """SELECT aaa900 FROM tc94 WHERE atc930=(
                         SELECT atc930 FROM tc93 WHERE atc93w='0' AND atb930=?::numeric
                           AND atc931=?::numeric AND atc932=?::numeric AND atc937=?
                           AND atc930=(SELECT MIN(atc930) FROM tc93 WHERE atc93w='0'
                             AND atb930=?::numeric AND atc931=?::numeric AND atc932=?::numeric AND atc937=?))
                       MINUS SELECT aaa900 FROM aa90 WHERE acb208='0' AND atb930=?::numeric""",
                    atb930, atc931, atc932, atc937, atb930, atc931, atc932, atc937, atb930)
                jdbc.queryForList(
                    """SELECT aaa900 FROM aa90 WHERE acb208='0' AND atb930=?::numeric
                       MINUS SELECT aaa900 FROM tc94 WHERE atc930=(
                         SELECT atc930 FROM tc93 WHERE atc93w='0' AND atb930=?::numeric
                           AND atc931=?::numeric AND atc932=?::numeric AND atc937=?
                           AND ROWNUM=1)""",
                    atb930, atb930, atc931, atc932, atc937)
                    .let { it } // 差集结果弃置(源 IF 双支均 FLAG='0')
            }
            return fail(ok, null) + mapOf("flag" to "0")
        } catch (e: Exception) {
            return fail(err, "获取缴费月数失败，错误信息：${em1(e)}请将错误信息发给维护工程师")
        }
    }

    // ---------- PRC_工资花名册前台 ----------
    fun huamingceQiantai(params: Map<String, Any?>): Map<String, Any?> {
        val atb930 = params["atb930"]?.toString()
        val atc931 = params["atc931"]?.toString()
        val aae011 = params["aae011"]?.toString()
        val emsg = { d: String? -> "生成应发工资花名册出错，错误信息：$d，请将错误信息发给维护工程师" }
        try {
            jdbc.queryForList("SELECT * FROM sys_org_user_unit WHERE aae011=?", aae011).firstOrNull()
                ?: throw WageException(emsg("ORA-01403: 未找到任何数据"))
            val dw = jdbc.queryForList("SELECT * FROM v_ab01_tb90_tb93 WHERE atb930=?::numeric", atb930)
                .firstOrNull() ?: throw WageException(emsg("ORA-01403: 未找到任何数据"))
            val nCnt = jdbc.queryForObject(
                "SELECT COUNT(1) FROM tc90 WHERE atb90r='2' AND atb930=?::numeric",
                Long::class.java, atb930)!!
            if (nCnt > 0) return fail(err, "该结算单元存在待审核员工信息，不符合核对条件")
            jdbc.update("DELETE FROM tc93_check WHERE atc931=?::numeric AND atb930=?::numeric", atc931, atb930)
            val items = jdbc.queryForList(
                """SELECT * FROM (
                     SELECT * FROM tc90 WHERE (atb90r='3'
                       OR (atb90r='5' AND atc90av>=?::numeric)
                       OR (SUBSTR(aaa110,3,2)='99' AND INSTR(aac008,'80')>0))
                       AND aae002<=?::numeric AND atb930=?::numeric
                     UNION
                     SELECT * FROM tc90 WHERE atb90r='3'
                       AND TO_CHAR(atc90c,'yyyymm')<=? AND atb930=?::numeric
                   ) ORDER BY aae036""",
                atc931, atc931, atb930, atc931, atb930)
            for (r in items) {
                val row = linkedMapOf<String, Any?>(
                    "checkid" to jdbc.queryForObject("SELECT nextval('seq_tc93_check_checkid')", Long::class.java),
                    "atb900" to dw["atb900"], "atc900" to r["atc900"], "aab001" to dw["aab001"],
                    "aab004" to dw["aab004"], "atb930" to dw["atb930"], "atb931" to dw["atb931"],
                    "atc931" to atc931?.toBigDecimal(), "atc937" to "1",
                    "aac001" to r["aac001"], "aac003" to r["aac003"], "aac002" to r["aac002"],
                    "aac004" to r["aac004"], "aac006" to r["aac006"], "aab004_1" to r["aab004_1"],
                    "aae00b" to r["aae00b"], "atc908" to r["atc908"], "aae00p" to r["aae00p"],
                    "atc905" to r["atc905"], "atb90r" to r["atb90r"], "atc90a" to r["atc90a"],
                    "atc90b" to r["atc90b"], "atc90c" to r["atc90c"], "atc90d" to r["atc90d"],
                    "atc90i" to r["atc90i"], "atc90av" to r["atc90av"], "aaa401" to r["aaa401"],
                    "atc90p" to r["atc90p"], "aaa001" to r["aaa001"], "aaa301" to r["aaa301"],
                    "aaa201" to r["aaa201"], "aaa202" to r["aaa202"], "aaa100" to r["aaa100"],
                    "aaa101" to r["aaa101"], "aaa402" to r["aaa402"], "atc90pa" to r["atc90pa"],
                    "aaa005" to r["aaa005"], "aaa302" to r["aaa302"], "aaa601" to r["aaa601"],
                    "aaa602" to r["aaa602"], "aaa110" to r["aaa110"], "aaa111" to r["aaa111"],
                    "aaa407" to r["aaa407"], "atc90w" to r["atc90w"], "aaa004" to r["aaa004"],
                    "aaa303" to r["aaa303"], "atb90s" to r["atb90s"], "aaa501" to r["aaa501"],
                    "aaa502" to r["aaa502"], "aaa120" to r["aaa120"], "aaa121" to r["aaa121"],
                    "bbb001" to r["bbb001"], "bbb002" to r["bbb002"], "atb90c" to r["atb90c"],
                    "atb90a" to r["atb90a"], "atb90b" to r["atb90b"], "aaa803" to r["aaa803"],
                    "aae100" to r["aae100"], "aae011" to r["aae011"], "aae017" to r["aae017"],
                    "aae036" to r["aae036"], "aae019" to r["aae019"], "aae020" to r["aae020"],
                    "aae022" to r["aae022"])
                try {
                    s.insertRow("tc93_check", row)
                } catch (e: Exception) {
                    // per-row EXCEPTION → err RETURN; PG 毒化不可续 → 归并同文案(净效同)
                    throw WageException(emsg(em1(e)))
                }
            }
            return fail(ok, null)
        } catch (e: WageException) {
            return fail(err, e.msg)
        } catch (e: Exception) {
            return fail(err, emsg(em1(e)))
        }
    }
}

/** 六个 /proc 注册面 */
@Component
class TdWageTc93PassProc(private val c: TdWageCases) : ProcHandler {
    override fun procName() = "PKG_工资发放.PRC_TC93_PASS"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.tc93Pass(params)
}

@Component
class TdWageBuchangjinProc(private val c: TdWageCases) : ProcHandler {
    override fun procName() = "PKG_工资发放.PRC_计算补偿金"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.jisuanBuchangjin(params)
}

@Component
class TdWageDaoruProc(private val c: TdWageCases) : ProcHandler {
    override fun procName() = "PKG_工资发放.PRC_工资导入提交"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.daoruTijiao(params)
}

@Component
class TdWagePjgzProc(private val c: TdWageCases) : ProcHandler {
    override fun procName() = "PKG_工资发放.PRC_按单位计算平均工资"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.danweiPjgz(params)
}

@Component
class TdWageMubanProc(private val c: TdWageCases) : ProcHandler {
    override fun procName() = "PKG_工资发放.PRC_修改工资细项模板"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.xiugaiMuban(params)
}

@Component
class TdWageQiantaiProc(private val c: TdWageCases) : ProcHandler {
    override fun procName() = "PKG_工资发放.PRC_工资花名册前台"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.huamingceQiantai(params)
}
