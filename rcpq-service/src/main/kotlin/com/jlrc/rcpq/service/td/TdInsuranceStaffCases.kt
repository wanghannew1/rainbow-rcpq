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
 * 桥单 20261130-062 B6-3 险种人员增减族 (源=work/pkg_all/PACKAGE_BODY_PKG_保险人员增减.sql
 * + PKG_RCPQ.PRC_GENARATE_AA97 + PKG_人才派遣.PRC_COM_TC9W; 同数据复算制=SupBxryzzOld 探针)。
 *
 * ① PRC_社保人员增减(aaa030,aae002,flag,aae011,aaa020): TC9W 报增/报减名单生成——
 *    已回盘门(atc9w8='4')→报增三循环(TC06 特殊/TC90_ZJBG 变更/TC90 主游标含跨年分段)+报减三循环
 *    (TC06 特殊 key2 回写/TC90_ZJBG/主游标)+尾离职异议 TC90_YY.cbsign='9'(safesign='1')。
 * ② PRC_社保报增员工(id,aae002,aaa030,aaa020,aae011): 逗号串逐件→赋值→插。
 * ③ PRC_社保新参保转续保(aae002): TC9W_BP03→TC9W 匹配改型(atc9w1='2'+aaa001 回写)。
 * ④ PRC_省医保人员增减(aaa030,aae002,flag,aae011,aaa110): TC9W2 内联字段图+N_XH 序号+DUP→
 *    update abp00k+尾清场(物理删!)+离职异议 safesign='2'。
 * ⑤ PRC_省医保报增员工: TC9W2 直插(无 DUP 分支, OTHERS 即返)。
 * ⑥ PRC_市医保人员增减: TC9W1+AAE036 取 TB91 盖章时间(atb911='20',atb912='3',atb91z=atc900 MAX)
 *    兜 tc90.aae036+报减 ABP016='1'+ABP00F 报减取 aae008+外层消息带 R_TC90.ATC900 前缀。
 * ⑦ PRC_市医保报增员工: TC9W1 直插。
 * ⑧ PRC_公积金人员增减: 调度器(省/市 by SUBSTR(aaa020,3,2))→TC9U/TC9U_BP01/TC0A 三表,
 *    赋值子过程 5 支(省开户/省启封封存/省补缴/市赋值/市比例调整/市补缴)。
 * ⑨ PRC_公积金报增员工: 省市分派。
 * ⑩ PRC_省工伤人员增减。
 * ⑪ PRC_GENARATE_AA97(PKG_RCPQ): AA97 年度基数生成。
 * ⑫ PRC_COM_TC9W(PKG_人才派遣): TC9W 汇总。
 *
 * 怪癖台账见 work/b63_notes.md 与回执 063。
 */
@Component
class TdInsuranceStaffCases(
    private val jdbc: JdbcTemplate,
    private val s: TdSettleSupport,
    private val bbfCases: BbfCases,
    private val calcProcs: CalcProcs,
    private val engine: InsuranceCalcEngine,
) {
    private val ok = 1
    private val err = -1

    private class Se(val msg: String) : RuntimeException(msg)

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

    private fun s(v: Any?): String? = v?.toString()

    private fun nm(v: Any?): Long? = when (v) {
        null -> null
        is BigDecimal -> if (v.stripTrailingZeros().scale() <= 0) v.stripTrailingZeros().toBigInteger().longValueExact() else null
        else -> v.toString().toLongOrNull()
            ?: v.toString().toBigDecimalOrNull()?.stripTrailingZeros()
                ?.takeIf { it.scale() <= 0 }?.toBigInteger()?.longValueExact()
    }

    private fun loadUser(aae011: String?): List<Map<String, Any?>> =
        jdbc.queryForList("SELECT * FROM sys_org_user_unit WHERE aae011=?", aae011)

    /** AA10 码表 '码 名称' 拼接(查无/异常→fallback, 源 BEGIN..EXCEPTION 语义) */
    private fun aa10(code: String?, domain: String, fallback: String): String {
        if (code == null) return fallback
        return jdbc.queryForList("SELECT aaa102||' '||aaa103 v FROM aa10 WHERE aaa102=? AND aaa100=?", code, domain)
            .firstOrNull()?.get("v")?.toString() ?: fallback
    }

    /** 序列三元组 (baz001, baz002, 业务号 atc9w0/atc9u0/atb910)——返回序固定, 解构须按此序对号 (H03 课: comTc9w 曾按旧源位置序错解构=tb91 三键列串插) */
    private fun seq3(seq: String): Triple<Long, Long, Long> = Triple(
        jdbc.queryForObject("SELECT nextval('seq_sys_baz001')", Long::class.java),
        jdbc.queryForObject("SELECT nextval('seq_sys_baz002')", Long::class.java),
        jdbc.queryForObject("SELECT nextval('$seq')", Long::class.java))

    /** 跨年判定用: TO_CHAR(atc90c,'yyyymm') — PG atc90c date */
    private fun ymOf(atc90c: Any?): String =
        (atc90c?.toString() ?: "").let { if (it.length >= 10) it.replace("-", "").substring(0, 6) else it }

    // ==================== 社保增减赋值(L470-865) ====================
    /** TC9W 行构造器(flag 1 报增/3 报减); 源 OTHERS→-1 '生成社保增减信息出错' */
    private fun buildTc9w(
        r90: Map<String, Any?>, aa03: Map<String, Any?>, user: Map<String, Any?>,
        aae002: String, flag: String,
    ): Map<String, Any?> {
        val row = linkedMapOf<String, Any?>()
        val (baz001, baz002, atc9w0) = seq3("seq_tc9w_atc9w0")
        row["baz001"] = baz001; row["baz002"] = baz002; row["atc9w0"] = atc9w0
        row["aae002"] = aae002
        row["abpzzz"] = "0"
        row["atc900"] = nm(r90["atc900"]); row["aac001"] = s(r90["aac001"])
        row["atb900"] = nm(r90["atb900"]); row["aab001"] = nm(r90["aab001"])
        row["aab004"] = s(r90["aab004"])
        row["atb90x"] = null
        row["atc9w1"] = flag
        row["aaa030"] = nm(aa03["aaa030"]); row["aaa031"] = s(aa03["aaa031"])
        val aac009 = jdbc.queryForList("SELECT aac009 v FROM ac01 WHERE aac001=?", nm(r90["aac001"]))
            .firstOrNull()?.get("v")?.toString()
        if (flag == "1") {
            row["abp001"] = "居民身份证"
            row["aac002"] = s(r90["aac002"]); row["aac003"] = s(r90["aac003"])
            row["abp002"] = fmtYmdSlash(s(r90["aac006"])) // 源 TO_CHAR(AAC006,'yyyy/mm/dd')
            row["abp003"] = aa10(s(r90["aac004"]), "AAC004", "1 男")
            row["abp004"] = aa10(s(r90["aac005"]), "AAC005", "01 汉族")
            row["abp005"] = fmtYmd(s(r90["atc90c"]))
            row["abp006"] = aa10(s(r90["aac012"]), "AAC012", "99 其他")
            row["abp007"] = aa10(s(r90["aac013"]), "AAC013", "1 原固定职工")
            // ABP008/ABP013/ABP015/ABP101/ABP109 参保时间五连: 同年取 atc90c, 跨年取 aaa203||'01'(解析失败 NULL)
            row["abp008"] = canbaoTime(r90)
            row["abp009"] = if (aac009 in listOf("20", "21", "22")) "1 是" else "0 否"
            row["abp00b"] = "0 普通人员"
            row["abp00c"] = aa10(s(r90["aac011"]), "AAC011", "90 其他")
            row["abp00g"] = s(r90["aac003"])
            row["abp00h"] = s(r90["aae005"]); row["abp00i"] = s(r90["aae005"])
            row["abp00j"] = substrb(s(r90["atc902"]), 50)
            row["abp00k"] = aa10(aac009, "AAC009", "11 本地非农业户口（本地城镇）")
            row["abp00l"] = substrb(s(r90["bab305"]), 50)
            // 跨年取基数: 源守卫=SUBSTR(AAA203,1,4) <> SUBSTR(PRM_AAE002,1,4) — AAA203 NULL→NULL→ELSE 面;
            // 补退包版 保险补收基数_个人(经办人硬编码'001') → TC08 AAA300(查无→ATC905)
            val aaa203 = s(r90["aaa203"])
            val crossYr = aaa203 != null && aaa203.take(4) != aae002!!.take(4)
            if (crossYr) {
                buShouJiShuBunei(aae002, nm(r90["atc900"])?.toString() ?: "")
            }
            row["abp012"] = if (crossYr)
                tc08Aaa300(aaa203!!.take(4), nm(r90["atc900"])) ?: s(r90["atc905"])
            else s(r90["atc905"])
            row["aaa001"] = s(r90["aaa001"])
            row["abp013"] = canbaoTime(r90)
            row["abp014"] = "6201 人员续保"
            row["abp015"] = canbaoTime(r90)
            row["atc90l"] = null
            row["atc9w8"] = "1"
            row["atc9w2"] = "0"
            row["aae013"] = null
            row["aaa100"] = s(r90["aaa100"]); row["aaa101"] = s(r90["aaa101"])
            row["atc904"] = s(r90["aaa201"])
            row["abp101"] = canbaoTime(r90)
            row["abp102"] = row["abp012"]
            row["abp103"] = aa10Raw(s(r90["aac005"]), "AAC005", "汉族")
            row["abp104"] = if (s(r90["aac012"]) == "91") "企业管理人员" else "职员"
            row["abp105"] = if (aac009 in listOf("20", "21", "22")) "是" else "否"
            row["abp106"] = aa10Raw(s(r90["aac004"]), "AAC004", "男")
            row["abp107"] = when (s(r90["aac009"])) {
                "11", "12" -> "非农"; "20", "21", "22" -> "农业"; else -> "外籍"
            }
            row["abp108"] = fmtYmd(s(r90["aac007"])) ?: fmtYmd(s(r90["atc90c"]))
            row["abp109"] = canbaoTime(r90)
            row["zynum"] = nm(r90["zynum"]); row["jynum"] = nm(r90["jynum"])
            row["aaa90x"] = "90"
            row["ifsyb"] = if (s(r90["aaa402"]) == "1" && (s(r90["aaa110"]) ?: "").let { it.length >= 4 && it.substring(2, 4) == "99" }) "1" else "0"
            // AAE003 := TO_CHAR(TO_DATE(ABP015,'yyyymmdd'),'yyyymm') — ABP015 解析失败→源 SQLERRM 外抛
            // 源: TO_DATE(NULL)=NULL → AAE003 NULL 不报错; 非空不可解析串才抛 ORA-01858 面
            val p15 = row["abp015"]?.toString()
            row["aae003"] = when {
                p15 == null -> null
                p15.length >= 6 -> p15.substring(0, 6)
                else -> throw Se("生成社保增减信息出错，错误信息：ORA-01858: 在应当出现数字的地方找到非数字字符，请将错误信息发给维护工程师")
            }
        } else {
            row["abp001"] = "居民身份证（户口簿）"
            row["aac002"] = s(r90["aac002"]); row["aac003"] = s(r90["aac003"])
            row["aaa001"] = s(r90["aaa001"])
            row["atc90l"] = s(r90["atc90l"])
            row["abp014"] = if (row["atc90l"] == "1") "在职人员解除/终止劳动合同" else "\n        \n        自动离职"
            row["abp015"] = fmtYmd(s(r90["atc90i"]))
            row["atc9w8"] = "1"
            row["atc9w2"] = "0"
            row["aae013"] = null
            row["aaa100"] = s(r90["aaa100"]); row["aaa101"] = s(r90["aaa101"])
            row["abp201"] = when {
                row["atc90l"] == "1" -> "解除合同"
                s(r90["atc90k"]) in listOf("01", "02", "03", "04", "08", "10", "11", "12", "13", "15") -> "解除合同"
                s(r90["atc90k"]) in listOf("07", "09", "14") -> "自动离职"
                else -> "其他"
            }
            row["abp202"] = fmtYmd(s(r90["atc90i"]))
            row["zynum"] = nm(r90["zynum"]); row["jynum"] = nm(r90["jynum"])
            row["aaa90x"] = "90"
            row["ifsyb"] = if (s(r90["aaa402"]) == "1" && (s(r90["aaa110"]) ?: "").let { it.length >= 4 && it.substring(2, 4) == "99" }) "1" else "0"
            row["aae003"] = aae002
        }
        row["aae011"] = user["aae011"]; row["aae017"] = user["aae017"]
        row["aae036"] = s.now()
        row["aae019"] = user["aae019"]; row["aae020"] = user["aae020"]; row["aae022"] = user["aae022"]
        return row
    }

    /** ABP008/13/15/101/109 五连: 同年(aaa203 年=atc90c 年)→atc90c yyyymmdd; 跨年→aaa203||'01' 解析失败 NULL */
    private fun canbaoTime(r90: Map<String, Any?>): String? {
        val aaa203 = s(r90["aaa203"]) ?: return null
        val c = ymOf(r90["atc90c"])
        return if (aaa203.take(4) == c.take(4)) fmtYmd(s(r90["atc90c"]))
        else runCatching {
            val t = aaa203 + "01"
            java.time.LocalDate.parse(t, java.time.format.DateTimeFormatter.ofPattern("yyyyMMdd"))
                .format(java.time.format.DateTimeFormatter.ofPattern("yyyyMMdd"))
        }.getOrNull()
    }

    /** TO_CHAR(date,'yyyymmdd') — PG date→串 */
    private fun fmtYmd(v: Any?): String? = when (v) {
        null -> null
        else -> runCatching {
            java.time.LocalDate.parse(v.toString().take(10)).format(java.time.format.DateTimeFormatter.ofPattern("yyyyMMdd"))
        }.getOrElse { v.toString() }
    }

    /** SUBSTRB(x,1,50): 字节截断(UTF-8 中文 3 字节近似 GBK 2 字节——源库 GBK, PG UTF8; 语义=截 50 字节) */
    private fun substrb(v: String?, len: Int): String? {
        if (v == null) return null
        val bytes = v.toByteArray(Charsets.UTF_8)
        if (bytes.size <= len) return v
        var cut = len
        while (cut > 0 && (bytes[cut].toInt() and 0xC0) == 0x80) cut--
        return String(bytes, 0, cut, Charsets.UTF_8)
    }

    private fun aa10Raw(code: String?, domain: String, fallback: String): String {
        if (code == null) return fallback
        return jdbc.queryForList("SELECT aaa103 v FROM aa10 WHERE aaa102=? AND aaa100=?", code, domain)
            .firstOrNull()?.get("v")?.toString() ?: fallback
    }

    /** TC08 AAA300 (年度基数回查用) */
    /** AA10 查无→NULL(源 EXCEPTION WHEN OTHERS → 置 NULL 面) */
    private fun aa10OrNull(code: String?, domain: String): String? =
        jdbc.queryForList("SELECT aaa102||' '||aaa103 v FROM aa10 WHERE aaa102=? AND aaa100=?", code, domain)
            .firstOrNull()?.get("v")?.toString()

    private fun tc08Aaa300(nf: String, atc900: Long?): String? =
        jdbc.queryForList("SELECT aaa300 v FROM tc08 WHERE aae000=?::numeric AND aaa000='1' AND atc900=?::numeric", nf, atc900)
            .firstOrNull()?.get("v")?.toString()

    /**
     * 补退包版 PRC_保险补收基数_个人 (L1335-1722; 与 TdSupplement 包内版同族——
     * 赋值跨年分支内调用, 经办人硬编码 '001'; 失败抛 Se)
     */
    private fun buShouJiShuBunei(aae002: String, atc900: String) {
        val user = loadUser("001").firstOrNull() ?: throw Se("获取经办人信息失败")
        val ymCur = aae002.take(4)
        val segs = listOf(
            Triple("aaa401", "aaa201", "aaa203"), Triple("aaa402", "aaa601", "aaa603"),
            Triple("aaa407", "aaa501", "aaa503"))
        val pCols = listOf("atc90p", "atc90pa", "atc90w")
        val baseCols = listOf("atc905", "aaa302", "aaa303")
        val aaa000s = listOf("1", "2", "3")
        val dPairs = listOf(("aaa100" to "aaa101"), ("aaa110" to "aaa111"), ("aaa120" to "aaa121"))
        for (i in segs.indices) {
            val (c40, a201, a203) = segs[i]
            val rows = jdbc.queryForList(
                """SELECT a.*, b.aaa030, b.aaa031 FROM tc90 a, ab01 b
                   WHERE a.aab001=b.aab001 AND ${c40}='1'
                     AND (($a201::numeric < ?::numeric AND ${pCols[i]} IS NULL
                         AND substr($a201::text,1,4)::numeric < ?::numeric)
                     OR ($a203::numeric < ?::numeric AND a.aaa208::numeric = ?::numeric AND ${pCols[i]}='0'
                         AND substr($a203::text,1,4) < substr(a.aaa208::text,1,4)))
                     AND a.atc900=?::numeric""",
                aae002, ymCur, aae002, aae002, atc900)
            for (r in rows) {
                val dKs = parseYmL(s(r[a201])) ?: throw Se("社保补发开始年月格式不正确，无法生成补缴基数")
                var cur = dKs
                val byYear = linkedMapOf<Int, MutableList<java.time.YearMonth>>()
                val dJs = parseYmL(aae002) ?: throw Se("补发结束年月格式不正确，无法生成补缴基数")
                while (!cur.isAfter(dJs.minusMonths(1))) {
                    byYear.getOrPut(cur.year) { mutableListOf() }.add(cur)
                    cur = cur.plusMonths(1)
                }
                for ((year, months) in byYear) {
                    if (year >= ymCur.toInt()) continue
                    val ksny = months.first().format(java.time.format.DateTimeFormatter.ofPattern("yyyyMM")).toLong()
                    val jsny = months.last().format(java.time.format.DateTimeFormatter.ofPattern("yyyyMM")).toLong()
                    val dup = jdbc.queryForObject(
                        "SELECT count(*) FROM tc08 WHERE aae000=? AND atc900=?::numeric AND aaa000=?",
                        Int::class.java, year, atc900, aaa000s[i])!! > 0
                    if (dup) continue
                    jdbc.queryForList("SELECT atb931 FROM tb93 WHERE atb930=?::numeric", nm(r["atb930"]))
                        .firstOrNull() ?: throw Se("查询结算单位名称出错")
                    // 补退包版差异: AA97 年度基数回查(AAE001=段年+1, AAC001=人) → 基数, 兜 ATC905 等原值
                    val nextYear = (year + 1).toString()
                    val aa97 = jdbc.queryForList(
                        "SELECT ${listOf("aaa301", "aaa302", "aaa303")[i]} v FROM aa97 WHERE aae001=?::numeric AND aac001=?::numeric",
                        nextYear, nm(r["aac001"])).firstOrNull()?.get("v")
                    val base = if (aa97 != null) aa97 else r[baseCols[i]]
                    try {
                        jdbc.update(
                            """INSERT INTO tc08 (aae002, aae000, atc900, aac001, aac003, aac002,
                               atb930, atb931, aaa020, aaa021, atb900, aab001, aab004,
                               aaa030, aaa031, ksny, jsny, aaa000, aaa300,
                               baz001, baz002, atc080,
                               aae011, aae017, aae036, aae019, aae020, aae022, aae013)
                               VALUES (?::numeric, ?, ?::numeric, ?::numeric, ?, ?, ?::numeric, ?, ?, ?, ?::numeric, ?::numeric, ?,
                                       ?::numeric, ?, ?::numeric, ?::numeric, ?, ?,
                                       nextval('seq_sys_baz001'), nextval('seq_sys_baz002'), nextval('seq_tc08_atc080'),
                                       ?, ?, now(), ?, ?, ?, NULL)""",
                            aae002, year, atc900, nm(r["aac001"]), s(r["aac003"]), s(r["aac002"]),
                            nm(r["atb930"]), s(r["atb931"]) ?: jdbc.queryForObject(
                                "SELECT atb931 FROM tb93 WHERE atb930=?::numeric", String::class.java, nm(r["atb930"])),
                            s(r[dPairs[i].first]), s(r[dPairs[i].second]),
                            nm(r["atb900"]), nm(r["aab001"]), s(r["aab004"]),
                            nm(r["aaa030"]), s(r["aaa031"]), ksny, jsny, aaa000s[i],
                            n(base),
                            user["aae011"], user["aae017"], user["aae019"], user["aae020"], user["aae022"])
                    } catch (e: Exception) {
                        throw Se("记录补收基数出错")
                    }
                }
            }
        }
    }

    private fun parseYmL(ym: String?): java.time.YearMonth? = runCatching {
        java.time.YearMonth.parse(ym, java.time.format.DateTimeFormatter.ofPattern("yyyyMM"))
    }.getOrNull()

    // ==================== ① PRC_社保人员增减 (L866-1395) ====================
    internal fun shebaoZengjian(
        aaa030: String?, aae002: String?, flag: String?, aae011: String?, aaa020: String?,
    ): Map<String, Any?> {
        try {
            val aa03 = jdbc.queryForList("SELECT * FROM aa03 WHERE aaa030=?::numeric", aaa030).firstOrNull()
                ?: return fail(err, "查询险金户头名称出错")
            val user = loadUser(aae011).firstOrNull() ?: return fail(err, "查询经办用户出错")
            val back = jdbc.queryForObject(
                """SELECT COUNT(1) FROM tc9w WHERE atc9w8='4' AND aaa100=? AND aaa030=?::numeric
                   AND aae002=?::numeric""", Long::class.java, aaa020, aaa030, aae002)!! > 0
            if (back) return fail(err, "当月数据已经回盘，不能重新生成，请点击查询查看历史数据")
            if (flag == "1") {
                jdbc.update(
                    """DELETE FROM tc9w WHERE atc9w1 IN ('1','2') AND atc9w8='1' AND atc9w2='0'
                       AND aaa100=? AND aaa030=?::numeric AND aae002=?::numeric""", aaa020, aaa030, aae002)
                jdbc.update("UPDATE tc06 SET key1=NULL WHERE aae002=?::numeric", aae002)
                // A) 特殊情况引起的变动
                val tc06s = jdbc.queryForList(
                    """SELECT * FROM tc06 WHERE aae100='1'
                       AND (atc061='03' OR (atc061='06' AND atc062='2') OR (atc061='07' AND atc062='2'))
                       AND aae002=?::numeric""", aae002)
                for (tc06 in tc06s) {
                    val r90 = jdbc.queryForList(
                        """SELECT a.* FROM tc90 a, ab01 b WHERE a.aab001=b.aab001 AND a.atb90r='3'
                           AND a.aaa401='1' AND a.aae00p='1' AND a.aaa100=? AND b.aaa030=?::numeric
                           AND a.aac001=?::numeric AND a.atc900=(SELECT MAX(atc900) FROM tc90 a2, ab01 b2
                             WHERE a2.aab001=b2.aab001 AND a2.atb90r='3' AND a2.aaa401='1' AND a2.aae00p='1'
                             AND a2.aaa100=? AND b2.aaa030=?::numeric AND a2.aac001=?::numeric)""",
                        aaa020, aaa030, nm(tc06["aac001"]), aaa020, aaa030, nm(tc06["aac001"])).firstOrNull()
                    if (r90 != null) {
                        val m = r90.toMutableMap()
                        m["aaa301"] = tc06["aaa301"]
                        jdbc.update("UPDATE tc90 SET aaa301=?::numeric, aaa304=?::numeric WHERE atc900=?::numeric",
                            n(tc06["aaa301"]), n(tc06["aaa301"]), nm(r90["atc900"]))
                        m["aaa203"] = s(tc06["aae002"])
                        m["aae013"] = "1"
                        val row = buildTc9w(m, aa03, user, aae002!!, flag!!)
                        insertTc9w(row, "生成社保异动信息出错")
                    }
                }
                // B) 变更引起的增加
                val zjbg = jdbc.queryForList(
                    """SELECT * FROM tc90_zjbg WHERE aae100='1'
                       AND (aaa100_1=? OR COALESCE(aaa301_1,0)>0)
                       AND aaa030=?::numeric AND aae002=?::numeric""", aaa020, aaa030, aae002)
                for (bg in zjbg) {
                    val r90 = jdbc.queryForList("SELECT * FROM tc90 WHERE atc900=?::numeric", nm(bg["atc900"])).firstOrNull()
                    if (r90 != null) {
                        val m = r90.toMutableMap()
                        m["aaa203"] = s(bg["aae002"]); m["aae013"] = "1"
                        val row = buildTc9w(m, aa03, user, aae002!!, flag!!)
                        insertTc9w(row, "生成社保异动信息出错")
                    }
                }
                // C) 主游标 + 特殊情况跳 + 跨年分段
                val mains = jdbc.queryForList(
                    """SELECT a.* FROM tc90 a, ab01 b WHERE a.aab001=b.aab001 AND b.aaa030=?::numeric
                       AND a.aae002<=?::numeric
                       AND ((a.atb90r='3') OR (a.atb90r='5' AND a.aaa204::numeric>?::numeric))
                       AND a.aaa100=?
                       AND ((TO_CHAR(a.atc90c,'yyyymm')<=? AND a.atc90p IS NULL)
                         OR (a.aae002=?::numeric AND INSTR(a.atc9wc,'13')>0 AND a.atc90p IS NULL))
                       AND a.aaa401='1' AND a.aae00p IN ('1','5','7')
                       ORDER BY a.atc90c""", aaa030, aae002, aae002, aaa020, aae002, aae002)
                for (r90 in mains) {
                    try {
                        val nNum = jdbc.queryForObject(
                            """SELECT COUNT(1) FROM tc06 WHERE aae100='1' AND atc062 IN ('1','3')
                               AND (aae002=?::numeric OR (aae002<=?::numeric AND atc06a>=?::numeric))
                               AND aac001=?::numeric""",
                            Long::class.java, aae002, aae002, aae002, nm(r90["aac001"]))!!
                        if (nNum > 0) continue // E_EXCEPTION → PRM_CODE:=1 静默跳
                        val cym = ymOf(r90["atc90c"])
                        if (cym < aae002!!.take(4)) {
                            // 跨年: 按年分段(atc90c..aae002 月序列 GROUP BY 年, ROWNUM 序)
                            var cur = parseYmL(cym)!!
                            val segs = linkedMapOf<Int, MutableList<java.time.YearMonth>>()
                            val end = parseYmL(aae002)!!
                            while (!cur.isAfter(end)) {
                                segs.getOrPut(cur.year) { mutableListOf() }.add(cur)
                                cur = cur.plusMonths(1)
                            }
                            var rn = 0L
                            for ((_, months) in segs) {
                                rn++
                                val m = r90.toMutableMap()
                                m["aaa203"] = months.first().format(java.time.format.DateTimeFormatter.ofPattern("yyyyMM"))
                                m["aae013"] = rn.toString()
                                val row = buildTc9w(m, aa03, user, aae002, flag!!)
                                insertTc9w(row, "生成社保异动信息出错")
                            }
                        } else {
                            val m = r90.toMutableMap()
                            m["aae013"] = "1"
                            val row = buildTc9w(m, aa03, user, aae002, flag!!)
                            insertTc9w(row, "生成社保异动信息出错")
                        }
                    } catch (e: Se) {
                        // 源: 赋值失败→PRM_MSG 前缀 + RETURN
                        return fail(err, "【${r90["atc900"]}】社保报增出错：${e.msg}")
                    }
                }
            }
            if (flag == "3") {
                jdbc.update(
                    """DELETE FROM tc9w WHERE atc9w1=? AND atc9w8='1' AND aaa030=?::numeric
                       AND aae002=?::numeric""", flag, aaa030, aae002)
                // A) 特殊情况引起的减少
                val tc06s = jdbc.queryForList(
                    """SELECT * FROM tc06 WHERE aae100='1'
                       AND (atc061='03' OR (atc061 IN ('07') AND atc062='3'))
                       AND aae002=?::numeric""", aae002)
                for (tc06 in tc06s) {
                    val r90 = jdbc.queryForList(
                        """SELECT a.* FROM tc90 a, ab01 b WHERE a.aab001=b.aab001 AND a.atb90r='3'
                           AND a.atc90g='1' AND b.aaa030=?::numeric AND a.aac001=?::numeric
                           AND a.atc900=(SELECT MAX(atc900) FROM tc90 a2, ab01 b2
                             WHERE a2.aab001=b2.aab001 AND a2.atb90r='3' AND a2.atc90g='1'
                             AND b2.aaa030=?::numeric AND a2.aac001=?::numeric)""",
                        aaa030, nm(tc06["aac001"]), aaa030, nm(tc06["aac001"])).firstOrNull()
                    if (r90 != null) {
                        val m = r90.toMutableMap()
                        m["aaa301"] = tc06["aaa301"]
                        val row = buildTc9w(m, aa03, user, aae002!!, flag!!)
                        val up = jdbc.update("UPDATE tc06 SET key2=? WHERE atc060=?::numeric",
                            row["atc9w0"], nm(tc06["atc060"]))
                        if (up == 0) return fail(err, "${tc06["aac003"]}特殊情况登记异常，请将错误信息发给维护工程师")
                        insertTc9w(row, "生成社保异动信息出错")
                    }
                }
                // B) 变更引起的减少
                val zjbg = jdbc.queryForList(
                    """SELECT * FROM tc90_zjbg WHERE aae100='1'
                       AND ((aaa100=? AND aaa100_1 IS NOT NULL) OR (aaa100=? AND COALESCE(aaa301_1,0)>0))
                       AND aaa030=?::numeric AND aae002=?::numeric""", aaa020, aaa020, aaa030, aae002)
                for (bg in zjbg) {
                    val r90 = jdbc.queryForList("SELECT * FROM tc90 WHERE atc900=?::numeric", nm(bg["atc900"])).firstOrNull()
                    if (r90 != null) {
                        val m = r90.toMutableMap()
                        m["aaa100"] = s(bg["aaa100"]); m["aaa101"] = s(bg["aaa101"])
                        val row = buildTc9w(m, aa03, user, aae002!!, flag!!)
                        insertTc9w(row, "生成社保异动信息出错")
                    }
                }
                // C) 主游标(退休减少段整体注释=不实现)
                val mains = jdbc.queryForList(
                    """SELECT a.* FROM tc90 a, ab01 b WHERE a.aab001=b.aab001 AND b.aaa030=?::numeric
                       AND (((a.atb90r='5' AND a.atc90p='0' AND a.aaa202=?::numeric)
                         OR (a.aae002=?::numeric AND INSTR(a.atc9wc,'14')>0)))
                       AND a.aaa301>0 AND a.aaa401='1'""", aaa030, aae002, aae002)
                for (r90 in mains) {
                    try {
                        var nNum = jdbc.queryForObject(
                            "SELECT COUNT(1) FROM tc10 WHERE atc101='1' AND aac001=?::numeric",
                            Long::class.java, nm(r90["aac001"]))!!
                        if (nNum > 0) continue
                        // 特殊情况 + atc061='01' AND atc062='1' → TC90 停保改写
                        val tc06s = jdbc.queryForList(
                            """SELECT * FROM tc06 WHERE atc062 IN ('1','3') AND aae100='1'
                               AND (aae002=?::numeric OR (aae002<=?::numeric AND atc06a>=?::numeric))
                               AND aac001=?::numeric""", aae002, aae002, aae002, nm(r90["aac001"]))
                        for (r in tc06s) {
                            nNum++
                            if (s(r["atc061"]) == "01" && s(r["atc062"]) == "1") {
                                jdbc.update("UPDATE tc90 SET atc90p='3', aaa209=?::numeric WHERE atc900=?::numeric",
                                    aae002, nm(r90["atc900"]))
                            }
                        }
                        if (nNum > 0) continue
                        val row = buildTc9w(r90, aa03, user, aae002!!, flag!!)
                        insertTc9w(row, "生成社保异动信息出错")
                    } catch (e: Se) {
                        return fail(err, e.msg)
                    }
                }
            }
            // 尾: 处理离职异议
            val lz = jdbc.queryForList("SELECT * FROM tc90 WHERE atc90p='2' AND atb90r='5'")
            for (r in lz) {
                jdbc.update("UPDATE tc90_yy SET cbsign='9' WHERE safesign='1' AND atc900=?::numeric", nm(r["atc900"]))
            }
            return fail(ok, null)
        } catch (e: Exception) {
            return fail(err, "生成社保异动信息出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    /** INSERT TC9W: DUP_VAL_ON_INDEX→code=1 静默; OTHERS→消息面 */
    private fun insertTc9w(row: Map<String, Any?>, errPrefix: String) {
        try {
            s.insertRow("tc9w", row)
        } catch (e: Exception) {
            if (s.isDup(e)) return
            throw Se("$errPrefix，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    // ==================== ② PRC_社保报增员工 (L1402-1483) ====================
    internal fun shebaoBaozeng(
        id: String?, aae002: String?, aaa030: String?, aaa020: String?, aae011: String?,
    ): Map<String, Any?> {
        try {
            val user = loadUser(aae011).firstOrNull() ?: return fail(err, "获取经办人信息出错")
            val aa03 = jdbc.queryForList("SELECT * FROM aa03 WHERE aaa030=?::numeric", aaa030).firstOrNull()
                ?: return fail(err, "获取险金户头信息出错")
            if (aae002.isNullOrBlank()) return fail(err, "业务年月不能为空")
            val ids = (id ?: "").split(',').map { it.trim() }.filter { it.isNotEmpty() }
            for (t in ids) {
                val r90 = jdbc.queryForList("SELECT * FROM tc90 WHERE atc900=?::numeric", t.toLongOrNull()).firstOrNull()
                    ?: return fail(err, "未查询到员工信息")
                val row = buildTc9w(r90, aa03, user, aae002, "1")
                insertTc9w(row, "生成社保异动信息出错")
            }
            return fail(ok, null)
        } catch (e: Exception) {
            return fail(err, "社保过月出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    // ==================== ③ PRC_社保新参保转续保 (L1484-1543) ====================
    internal fun xinCanbaoZhuanXu(aae002: String?): Map<String, Any?> {
        try {
            val recs = jdbc.queryForList("SELECT * FROM tc9w_bp03 WHERE aae002=?::numeric", aae002)
            for (rec in recs) {
                var nOk = "1"
                var vMsg: String? = null
                val r9w = jdbc.queryForList(
                    """SELECT * FROM tc9w WHERE aac003=? AND aac002=? AND aae002=?::numeric""",
                    s(rec["aac003"]), s(rec["aac002"]), aae002).firstOrNull()
                var bad = false
                if (r9w == null) {
                    nOk = "2"; vMsg = (vMsg ?: "") + "该年月未进行异动申报|"; bad = true
                } else {
                    if (rec["aaa001"] == null) {
                        nOk = "2"; vMsg = (vMsg ?: "") + "个人编号不能为空|"; bad = true
                    } else if (s(r9w["atc9w1"]) !in listOf("1", "2")) {
                        nOk = "2"; vMsg = (vMsg ?: "") + "该人员异动类型非新参保和续保不能修改|"; bad = true
                    }
                }
                if (bad) {
                    jdbc.update("UPDATE tc9w_bp03 SET ace10a=?, ace10b=? WHERE id=?::numeric", nOk, vMsg, nm(rec["id"]))
                    continue
                }
                jdbc.update("UPDATE tc9w_bp03 SET atc9w0=?, ace10a=?, ace10b=? WHERE id=?::numeric",
                    r9w!!["atc9w0"], nOk, vMsg, nm(rec["id"]))
                jdbc.update("UPDATE tc9w SET atc9w1='2', aaa001=? WHERE atc9w0=?::numeric",
                    s(rec["aaa001"]), nm(r9w["atc9w0"]))
            }
            return fail(ok, null)
        } catch (e: Exception) {
            return fail(err, "批量转续保出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    // ==================== ④ PRC_省医保人员增减 (L2014-2685, TC9W2) ====================
    /** TC9W2 内联字段图(报增/报减共用主构造; jbr=报减时 ABP00B=NULL/报增='0 非在编' 差异面外提) */
    private fun buildTc9w2(
        r90: Map<String, Any?>, aa03: Map<String, Any?>, user: Map<String, Any?>,
        aae002: String, flag: String, nXh: Long,
    ): LinkedHashMap<String, Any?> {
        val row = linkedMapOf<String, Any?>()
        val (baz001, baz002, atc9w0) = seq3("seq_tc9w_atc9w0")
        row["baz001"] = nXh; row["baz002"] = baz002; row["atc9w0"] = atc9w0
        row["aae002"] = aae002
        row["abpzzz"] = "0"
        row["atc900"] = nm(r90["atc900"]); row["atb900"] = nm(r90["atb900"])
        row["aab001"] = nm(r90["aab001"]); row["aab004"] = s(r90["aab004"])
        row["aaa100"] = s(r90["aaa110"]); row["aaa101"] = s(r90["aaa111"])
        row["aac001"] = s(r90["aac001"])
        row["atb90x"] = null
        row["atc9w1"] = flag
        row["aaa030"] = nm(aa03["aaa030"]); row["aaa031"] = s(aa03["aaa031"])
        row["abp001"] = "1 居民身份证（户口簿）"
        row["aac002"] = s(r90["aac002"]); row["aac003"] = s(r90["aac003"])
        row["abp004"] = fmtYmd(s(r90["aac006"]))
        // 源: 裸查带 EXCEPTION 置 NULL(查无→NULL 面)
        row["abp005"] = aa10OrNull(s(r90["aac004"]), "AAC004")
        row["abp006"] = aa10(s(r90["aac005"]), "AAC005", "01 汉族")
        row["abp007"] = fmtYmd(s(r90["atc90c"]))
        row["abp008"] = "0 非公务员"
        row["abp009"] = "3 合同制"
        row["abp00a"] = if (s(r90["aac012"]) == "91") "1 干部" else "0 非干部"
        row["abp00b"] = if (flag == "3") null else "0 非在编"
        row["abp00c"] = aa10(s(r90["aac009"]), "AAC009", if (flag == "1") "11 本市城镇户口" else "11 本地非农业户口（本地城镇）") // 源报增/报减兜底文案不同!
        row["abp00d"] = s(r90["aae005"])
        // 源: 报增=ATC902/报减=BAB305
        row["abp00e"] = if (flag == "3") substrb(s(r90["bab305"]), 50) else substrb(s(r90["atc902"]), 50)
        row["abp00f"] = if (flag == "3") s(r90["aae008"]) else "130000"
        row["abp00g"] = substrb(s(r90["atc902"]), 50)
        row["abp00h"] = "4 其他"
        row["abp00i"] = fmtYmd(s(r90["atc90ax"]))
        row["abp00j"] = fmtYmd(s(r90["atc90b"]))
        row["abp00k"] = s(r90["atc905"])
        row["atc9w8"] = "1"
        row["atc9w2"] = if (ymOf(r90["atc90c"]) == ymNow()) "1" else "2"
        row["aaa005"] = s(r90["aaa005"])
        row["aaa302_1"] = s(r90["atc905"])
        row["aae013"] = null
        row["aae011"] = user["aae011"]; row["aae017"] = user["aae017"]
        row["aae036"] = s.now()
        row["aae019"] = user["aae019"]; row["aae020"] = user["aae020"]; row["aae022"] = user["aae022"]
        row["zynum"] = nm(r90["zynum"]); row["jynum"] = nm(r90["jynum"])
        row["aaa90y"] = "90"
        return row
    }

    private fun ymNow(): String =
        java.time.LocalDate.now().format(java.time.format.DateTimeFormatter.ofPattern("yyyyMM"))

    /** TC9W2 插入: 报增 DUP→update abp00k; 报减 DUP→静默; OTHERS→医保消息 */
    private fun insertTc9w2(row: Map<String, Any?>, flag: String) {
        try {
            s.insertRow("tc9w2", row)
        } catch (e: Exception) {
            if (flag == "1" && s.isDup(e)) {
                jdbc.update("UPDATE tc9w2 SET abp00k=? WHERE aae002=?::numeric AND atc900=?::numeric",
                    row["abp00k"], row["aae002"], row["atc900"])
                return
            }
            if (flag == "3" && s.isDup(e)) return
            throw Se("生成医保异动信息出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    internal fun shengYibaoZengjian(
        aaa030: String?, aae002: String?, flag: String?, aae011: String?, aaa110: String?,
    ): Map<String, Any?> {
        try {
            val aa03 = jdbc.queryForList("SELECT * FROM aa03 WHERE aaa030=?::numeric", aaa030).firstOrNull()
                ?: return fail(err, "查询险金户头名称出错")
            val user = loadUser(aae011).firstOrNull() ?: return fail(err, "查询经办用户出错")
            val back = jdbc.queryForObject(
                """SELECT COUNT(1) FROM tc9w2 WHERE atc9w8='4' AND aaa030=?::numeric
                   AND aae002=?::numeric""", Long::class.java, aaa030, aae002)!! > 0
            if (back) return fail(err, "当月数据已经回盘，不能重新生成，请点击查询查看历史数据")
            if (flag == "1") {
                // 源 DELETE 注释掉=不删(与社保差异!)
                var nXh = nm(jdbc.queryForObject(
                    """SELECT COALESCE(MAX(baz001),0) FROM tc9w2 WHERE atc9w1=? AND aaa030=?::numeric
                       AND aae002=?::numeric""", BigDecimal::class.java, flag, aaa030, aae002)) ?: 0L
                // A) 变更引起的增加
                val zjbg = jdbc.queryForList(
                    """SELECT * FROM tc90_zjbg WHERE aae100='1'
                       AND (aaa110_1=? OR COALESCE(aaa302_1,0)>0)
                       AND aaa030=?::numeric AND aae002=?::numeric""", aaa110, aaa030, aae002)
                for (bg in zjbg) {
                    val r90 = jdbc.queryForList("SELECT * FROM tc90 WHERE atc900=?::numeric", nm(bg["atc900"])).firstOrNull()
                    if (r90 != null) {
                        nXh++
                        val row = buildTc9w2(r90, aa03, user, aae002!!, flag!!, nXh)
                        insertTc9w2(row, "1")
                    }
                }
                // B) 主游标
                val mains = jdbc.queryForList(
                    """SELECT a.* FROM tc90 a, ab01 b WHERE a.aab001=b.aab001 AND b.aaa030=?::numeric
                       AND a.atb90r='3' AND a.aaa110=?
                       AND ((a.aaa603::numeric<=?::numeric AND a.atc90pa IS NULL)
                         OR (a.aae002=?::numeric AND INSTR(a.atc9wc,'12')>0))
                       AND a.aaa402='1' AND a.aae00p IN ('1','5','7')""", aaa030, aaa110, aae002, aae002)
                for (r90 in mains) {
                    val nNum = jdbc.queryForObject(
                        """SELECT COUNT(1) FROM tc06 WHERE aae100='1' AND atc064 IN ('1','3')
                           AND (aae002=?::numeric OR (aae002<=?::numeric AND atc06c>=?::numeric))
                           AND aac001=?::numeric""",
                        Long::class.java, aae002, aae002, aae002, nm(r90["aac001"]))!!
                    if (nNum > 0) continue
                    nXh++
                    val row = buildTc9w2(r90, aa03, user, aae002!!, flag!!, nXh)
                    insertTc9w2(row, "1")
                }
            }
            if (flag == "3") {
                var nXh = nm(jdbc.queryForObject(
                    """SELECT COALESCE(MAX(baz001),0) FROM tc9w2 WHERE atc9w1=? AND aaa030=?::numeric
                       AND aae002=?::numeric""", BigDecimal::class.java, flag, aaa030, aae002)) ?: 0L
                // A) 变更引起的减少
                val zjbg = jdbc.queryForList(
                    """SELECT * FROM tc90_zjbg WHERE aae100='1'
                       AND ((aaa110=? AND aaa110_1 IS NOT NULL) OR (aaa110=? AND COALESCE(aaa302_1,0)>0))
                       AND aaa030=?::numeric AND aae002=?::numeric""", aaa110, aaa110, aaa030, aae002)
                for (bg in zjbg) {
                    val r90 = jdbc.queryForList("SELECT * FROM tc90 WHERE atc900=?::numeric", nm(bg["atc900"])).firstOrNull()
                    if (r90 != null) {
                        nXh++
                        val row = buildTc9w2(r90, aa03, user, aae002!!, flag!!, nXh)
                        // 变更减: AAA100/101 从 ZJBG 取(源 R_TC9W.AAA100 := REC_TCBG.AAA110)
                        row["aaa100"] = s(bg["aaa110"]); row["aaa101"] = s(bg["aaa111"])
                        insertTc9w2(row, "3")
                    }
                }
                // B) 主游标
                val mains = jdbc.queryForList(
                    """SELECT a.* FROM tc90 a, ab01 b WHERE a.aab001=b.aab001 AND b.aaa030=?::numeric
                       AND ((a.atc90pa='0' AND a.aaa602::numeric<=?::numeric)
                         OR (a.aae002=?::numeric AND INSTR(a.atc9wc,'12')>0)
                         OR (a.aae002=?::numeric AND INSTR(a.atc9wc,'15')>0))
                       AND a.aaa402='1'""", aaa030, aae002, aae002, aae002)
                for (r90 in mains) {
                    var nNum = jdbc.queryForObject(
                        "SELECT COUNT(1) FROM tc10 WHERE atc107='1' AND aac001=?::numeric",
                        Long::class.java, nm(r90["aac001"]))!!
                    if (nNum > 0) continue
                    val tc06s = jdbc.queryForList(
                        """SELECT * FROM tc06 WHERE aae100='1' AND atc064 IN ('1','3')
                           AND (aae002=?::numeric OR (aae002<=?::numeric AND atc06c>=?::numeric))
                           AND aac001=?::numeric""", aae002, aae002, aae002, nm(r90["aac001"]))
                    for (r in tc06s) {
                        nNum++
                        if (s(r["atc061"]) == "01" && s(r["atc064"]) == "1") {
                            jdbc.update("UPDATE tc90 SET atc90pa='3', aaa209=?::numeric WHERE atc900=?::numeric",
                                aae002, nm(r90["atc900"]))
                        }
                    }
                    if (nNum > 0) continue
                    nXh++
                    val row = buildTc9w2(r90, aa03, user, aae002!!, flag!!, nXh)
                    // 报减专属尾字段: ABP014='减少'/ABP015=atc90i yyyy/mm/dd
                    row["abp014"] = "减少"
                    row["abp015"] = fmtYmdSlash(s(r90["atc90i"]))
                    insertTc9w2(row, "3")
                }
            }
            // 尾清场: TC9W2 本险种本 flag 本月行, TC90 复查不中→物理 DELETE(源 ROWID 删, 忠实)
            val rows = jdbc.queryForList(
                """SELECT ctid, atc900 FROM tc9w2 WHERE atc9w1=? AND aaa030=?::numeric AND aae002=?::numeric""",
                flag, aaa030, aae002)
            for (r in rows) {
                val nCnt = if (flag == "1") jdbc.queryForObject(
                    """SELECT COUNT(1) FROM tc90 a, ab01 b WHERE a.aab001=b.aab001 AND b.aaa030=?::numeric
                       AND (a.atb90r='3' OR (a.atb90r='5' AND a.aaa602::numeric>?::numeric))
                       AND a.aaa110=? AND a.aaa603::numeric<=?::numeric
                       AND (a.atc90pa IS NULL OR a.atc90pa='2') AND a.aaa402='1' AND a.atc900=?::numeric""",
                    Long::class.java, aaa030, aae002, aaa110, aae002, nm(r["atc900"]))!!
                else jdbc.queryForObject(
                    """SELECT COUNT(1) FROM tc90 a, ab01 b WHERE a.aab001=b.aab001 AND b.aaa030=?::numeric
                       AND a.atb90r='5'
                       AND ((a.atc90pa='0' AND a.aaa602::numeric=?::numeric)
                         OR (a.aae002=?::numeric AND INSTR(a.atc9wc,'15')>0))
                       AND a.aaa110=? AND a.aaa302>0 AND a.aaa402='1' AND a.atc900=?::numeric""",
                    Long::class.java, aaa030, aae002, aae002, aaa110, nm(r["atc900"]))!!
                if (nCnt == 0L) jdbc.update("DELETE FROM tc9w2 WHERE ctid=?", r["ctid"])
            }
            // 处理离职异议(safesign='2')
            val lz = jdbc.queryForList(
                "SELECT * FROM tc90 WHERE aaa110=? AND atc90pa='2' AND atb90r='5'", aaa110)
            for (r in lz) {
                jdbc.update("UPDATE tc90_yy SET cbsign='9' WHERE safesign='2' AND atc900=?::numeric", nm(r["atc900"]))
            }
            return fail(ok, null)
        } catch (e: Exception) {
            return fail(err, "生成医保异动信息出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    private fun fmtYmdSlash(v: Any?): String? = when (v) {
        null -> null
        else -> runCatching {
            java.time.LocalDate.parse(v.toString().take(10)).format(java.time.format.DateTimeFormatter.ofPattern("yyyy/MM/dd"))
        }.getOrElse { v.toString() }
    }

    // ==================== ⑥ PRC_市医保人员增减 (L3791-4230, TC9W1) ====================
    /** AAE036: TB91 盖章时间(atb911='20',atb912='3',atb91z=atc900 的 MAX atb910)兜 tc90.aae036 */
    private fun tb91GzTime(r90: Map<String, Any?>): Any? =
        jdbc.queryForList(
            """SELECT bae036 v FROM tb91 WHERE atb910=(SELECT MAX(atb910) FROM tb91
               WHERE atb911='20' AND atb912='3' AND atb91z=?::numeric)""",
            nm(r90["atc900"])).firstOrNull()?.get("v") ?: r90["aae036"]

    /** TC9W1 内联字段图 */
    private fun buildTc9w1(
        r90: Map<String, Any?>, aa03: Map<String, Any?>, user: Map<String, Any?>,
        aae002: String, flag: String, nXh: Long, gzAae036: Boolean,
    ): LinkedHashMap<String, Any?> {
        val row = linkedMapOf<String, Any?>()
        val (baz001, baz002, atc9w0) = seq3("seq_tc9w_atc9w0")
        row["baz001"] = nXh; row["baz002"] = baz002; row["atc9w0"] = atc9w0
        row["aae002"] = aae002
        row["abpzzz"] = "0"
        row["atc900"] = nm(r90["atc900"]); row["atb900"] = nm(r90["atb900"])
        row["aab001"] = nm(r90["aab001"]); row["aab004"] = s(r90["aab004"])
        row["aaa100"] = s(r90["aaa110"]); row["aaa101"] = s(r90["aaa111"])
        row["aac001"] = s(r90["aac001"])
        row["atb90x"] = null
        row["atc9w1"] = flag
        row["aaa030"] = nm(aa03["aaa030"]); row["aaa031"] = s(aa03["aaa031"])
        row["abp001"] = "1 居民身份证（户口簿）"
        row["aac002"] = s(r90["aac002"]); row["aac003"] = s(r90["aac003"])
        row["abp004"] = fmtYmd(s(r90["aac006"]))
        // 市医保 ABP005 性别=裸 SELECT 无 EXCEPTION 包(查无→抛→外层)
        row["abp005"] = jdbc.queryForList(
            "SELECT aaa102||' '||aaa103 v FROM aa10 WHERE aaa102=? AND aaa100='AAC004'", s(r90["aac004"]))
            .firstOrNull()?.get("v")?.toString()
            ?: throw Se("生成医保异动信息出错，错误信息：ORA-01403: 未找到任何数据，请将错误信息发给维护工程师")
        row["abp006"] = aa10(s(r90["aac005"]), "AAC005", "01 汉族")
        row["abp007"] = fmtYmd(s(r90["atc90c"]))
        row["abp008"] = "0 非公务员"
        row["abp009"] = "3 合同制"
        row["abp00a"] = if (flag == "3") "0 非干部" else if (s(r90["aac012"]) == "91") "1 干部" else "0 非干部"
        row["abp00b"] = null
        // 户口 CASE 重映射(11x→非农业/2x→农业), 兜'11 本地非农业户口（本地城镇）'
        row["abp00c"] = run {
            val raw = jdbc.queryForList(
                "SELECT aaa102 v FROM aa10 WHERE aaa102=? AND aaa100='AAC009'", s(r90["aac009"]))
                .firstOrNull()?.get("v")?.toString()
            when {
                raw == null -> "11 本地非农业户口（本地城镇）"
                raw.take(1) == "1" -> "11 非农业"
                raw.take(1) == "2" -> "21 农业"
                else -> "11 非农业"
            }
        }
        row["abp00d"] = s(r90["aae005"])
        row["abp00e"] = substrb(s(r90["bab305"]), 50) // 市医保=常住地 BAB305(省医保=ATC902)
        row["abp00f"] = if (flag == "3") s(r90["aae008"]) else "130000"
        row["abp00g"] = substrb(s(r90["atc902"]), 50)
        row["abp00h"] = "4 其他"
        row["abp00i"] = fmtYmd(s(r90["atc90ax"]))
        row["abp00j"] = fmtYmd(s(r90["atc90b"]))
        row["abp00k"] = s(r90["atc905"])
        row["atc9w8"] = "1"
        row["atc9w2"] = if (ymOf(r90["atc90c"]) == ymNow()) "1" else "2"
        row["aaa005"] = s(r90["aaa005"])
        row["aaa302_1"] = s(r90["atc905"])
        row["aae013"] = null
        row["aae011"] = user["aae011"]; row["aae017"] = user["aae017"]
        row["aae036"] = if (gzAae036) tb91GzTime(r90) else s.now()
        row["aae019"] = user["aae019"]; row["aae020"] = user["aae020"]; row["aae022"] = user["aae022"]
        row["zynum"] = nm(r90["zynum"]); row["jynum"] = nm(r90["jynum"])
        row["aaa90y"] = "90"
        return row
    }

    private fun insertTc9w1(row: Map<String, Any?>, prefixAtc900: Long?): Map<String, Any?> {
        try {
            s.insertRow("tc9w1", row)
        } catch (e: Exception) {
            if (s.isDup(e)) return fail(ok, null)
            val pfx = prefixAtc900?.toString() ?: ""
            throw Se("${pfx}生成医保异动信息出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
        return mapOf()
    }

    internal fun shiYibaoZengjian(
        aaa030: String?, aae002: String?, flag: String?, aae011: String?, aaa110: String?,
    ): Map<String, Any?> {
        try {
            val aa03 = jdbc.queryForList("SELECT * FROM aa03 WHERE aaa030=?::numeric", aaa030).firstOrNull()
                ?: return fail(err, "查询险金户头名称出错")
            val user = loadUser(aae011).firstOrNull() ?: return fail(err, "查询经办用户出错")
            val back = jdbc.queryForObject(
                """SELECT COUNT(1) FROM tc9w1 WHERE atc9w8='4' AND aaa030=?::numeric
                   AND aae002=?::numeric""", Long::class.java, aaa030, aae002)!! > 0
            if (back) return fail(err, "当月数据已经回盘，不能重新生成，请点击查询查看历史数据")
            if (flag == "1") {
                // 源 DELETE 注释=不删
                var nXh = nm(jdbc.queryForObject(
                    """SELECT COALESCE(MAX(baz001),0) FROM tc9w1 WHERE atc9w1=? AND aaa030=?::numeric
                       AND aae002=?::numeric""", BigDecimal::class.java, flag, aaa030, aae002)) ?: 0L
                val mains = jdbc.queryForList(
                    """SELECT a.* FROM tc90 a, ab01 b WHERE a.aab001=b.aab001 AND b.aaa030=?::numeric
                       AND (a.atb90r='3' OR (a.atb90r='5' AND a.aaa604::numeric>?::numeric))
                       AND a.aaa110=? AND a.aae002=?::numeric
                       AND (a.atc90pa IS NULL OR a.atc90pa='2') AND a.aaa402='1'
                       AND a.aae00p IN ('1','5','7')""", aaa030, aae002, aaa110, aae002)
                for (r90 in mains) {
                    val nNum = jdbc.queryForObject(
                        """SELECT COUNT(1) FROM tc06 WHERE aae100='1' AND atc064 IN ('1','3')
                           AND (aae002=?::numeric OR (aae002<=?::numeric AND atc06c>=?::numeric))
                           AND aac001=?::numeric""",
                        Long::class.java, aae002, aae002, aae002, nm(r90["aac001"]))!!
                    if (nNum > 0) continue
                    nXh++
                    val row = buildTc9w1(r90, aa03, user, aae002!!, flag!!, nXh, true)
                    val rr = insertTc9w1(row, null)
                    if (rr.isNotEmpty()) return rr
                }
            }
            if (flag == "3") {
                var nXh = nm(jdbc.queryForObject(
                    """SELECT COALESCE(MAX(baz001),0) FROM tc9w1 WHERE atc9w1=? AND aaa100=?
                       AND aaa030=?::numeric AND aae002=?::numeric""",
                    BigDecimal::class.java, flag, aaa110, aaa030, aae002)) ?: 0L
                val mains = jdbc.queryForList(
                    """SELECT a.* FROM tc90 a, ab01 b WHERE a.aab001=b.aab001 AND b.aaa030=?::numeric
                       AND a.atb90r='5'
                       AND ((a.atc90pa='0' AND a.aaa602::numeric=?::numeric)
                         OR (a.aae002=?::numeric AND INSTR(a.atc9wc,'15')>0))
                       AND a.aaa110=? AND a.aaa302>0 AND a.aaa402='1'""",
                    aaa030, aae002, aae002, aaa110)
                for (r90 in mains) {
                    var nNum = jdbc.queryForObject(
                        "SELECT COUNT(1) FROM tc10 WHERE atc107='1' AND aac001=?::numeric",
                        Long::class.java, nm(r90["aac001"]))!!
                    if (nNum > 0) continue
                    val tc06s = jdbc.queryForList(
                        """SELECT * FROM tc06 WHERE aae100='1' AND atc064 IN ('1','3')
                           AND (aae002=?::numeric OR (aae002<=?::numeric AND atc06c>=?::numeric))
                           AND aac001=?::numeric""", aae002, aae002, aae002, nm(r90["aac001"]))
                    for (r in tc06s) {
                        nNum++
                        if (s(r["atc061"]) == "01" && s(r["atc064"]) == "1") {
                            jdbc.update("UPDATE tc90 SET atc90pa='3', aaa209=?::numeric WHERE atc900=?::numeric",
                                aae002, nm(r90["atc900"]))
                        }
                    }
                    if (nNum > 0) continue
                    nXh++
                    val row = buildTc9w1(r90, aa03, user, aae002!!, flag!!, nXh, false)
                    row["abp014"] = "减少"
                    row["abp015"] = fmtYmdSlash(s(r90["atc90i"]))
                    row["abp016"] = "1"
                    insertTc9w1(row, null)
                }
            }
            // 尾清场(物理删, 忠实)
            val rows = jdbc.queryForList(
                "SELECT ctid, atc900 FROM tc9w1 WHERE atc9w1=? AND aaa030=?::numeric AND aae002=?::numeric",
                flag, aaa030, aae002)
            for (r in rows) {
                val nCnt = if (flag == "1") jdbc.queryForObject(
                    """SELECT COUNT(1) FROM tc90 a, ab01 b WHERE a.aab001=b.aab001 AND b.aaa030=?::numeric
                       AND (a.atb90r='3' OR (a.atb90r='5' AND a.aaa602::numeric>?::numeric))
                       AND a.aaa110=? AND a.aaa603::numeric<=?::numeric
                       AND (a.atc90pa IS NULL OR a.atc90pa='2') AND a.aaa402='1' AND a.atc900=?::numeric""",
                    Long::class.java, aaa030, aae002, aaa110, aae002, nm(r["atc900"]))!!
                else jdbc.queryForObject(
                    """SELECT COUNT(1) FROM tc90 a, ab01 b WHERE a.aab001=b.aab001 AND b.aaa030=?::numeric
                       AND a.atb90r='5'
                       AND ((a.atc90pa='0' AND a.aaa602::numeric=?::numeric)
                         OR (a.aae002=?::numeric AND INSTR(a.atc9wc,'15')>0))
                       AND a.aaa110=? AND a.aaa302>0 AND a.aaa402='1' AND a.atc900=?::numeric""",
                    Long::class.java, aaa030, aae002, aae002, aaa110, nm(r["atc900"]))!!
                if (nCnt == 0L) jdbc.update("DELETE FROM tc9w1 WHERE ctid=?", r["ctid"])
            }
            // 离职异议 safesign='2'
            val lz = jdbc.queryForList(
                "SELECT * FROM tc90 WHERE aaa110=? AND atc90pa='2' AND atb90r='5'", aaa110)
            for (r in lz) {
                jdbc.update("UPDATE tc90_yy SET cbsign='9' WHERE safesign='2' AND atc900=?::numeric", nm(r["atc900"]))
            }
            return fail(ok, null)
        } catch (e: Se) {
            return fail(err, e.msg)
        } catch (e: Exception) {
            return fail(err, "生成医保异动信息出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    // ==================== ⑩ PRC_省工伤人员增减 (L7470-7808, TC9W3) ====================
    /** TC9W3 内联字段图(AAA130/131 属地; AAA009 编号; 报增 ABP00B='0 非在编'/报减 NULL; 报减 ABP00F=aae008) */
    private fun buildTc9w3(
        r90: Map<String, Any?>, aa03: Map<String, Any?>, user: Map<String, Any?>,
        aae002: String, flag: String,
    ): Map<String, Any?> {
        val row = linkedMapOf<String, Any?>()
        val (baz001, baz002, atc9w0) = seq3("seq_tc9w_atc9w0")
        row["baz001"] = baz001; row["baz002"] = baz002; row["atc9w0"] = atc9w0
        row["aae002"] = aae002
        row["abpzzz"] = "0"
        row["atc900"] = nm(r90["atc900"]); row["atb900"] = nm(r90["atb900"])
        row["aab001"] = nm(r90["aab001"]); row["aab004"] = s(r90["aab004"])
        row["aaa100"] = s(r90["aaa130"]); row["aaa101"] = s(r90["aaa131"])
        row["aac001"] = s(r90["aac001"])
        row["atb90x"] = null
        row["atc9w1"] = flag
        row["aaa030"] = nm(aa03["aaa030"]); row["aaa031"] = s(aa03["aaa031"])
        row["abp001"] = "1 居民身份证（户口簿）"
        row["aac002"] = s(r90["aac002"]); row["aac003"] = s(r90["aac003"])
        row["abp004"] = fmtYmd(s(r90["aac006"]))
        // 源: 报增=带 EXCEPTION 置 NULL; 报减=裸 SELECT(查无→外层 01403 面)
        row["abp005"] = if (flag == "3")
            aa10OrNull(s(r90["aac004"]), "AAC004")
                ?: throw Se("生成工伤异动信息出错，错误信息：ORA-01403: 未找到任何数据，请将错误信息发给维护工程师")
        else aa10OrNull(s(r90["aac004"]), "AAC004")
        row["abp006"] = aa10(s(r90["aac005"]), "AAC005", "01 汉族")
        row["abp007"] = fmtYmd(s(r90["atc90c"]))
        row["abp008"] = "0 非公务员"
        row["abp009"] = "3 合同制"
        row["abp00a"] = if (s(r90["aac012"]) == "91") "1 干部" else "0 非干部"
        row["abp00b"] = if (flag == "3") null else "0 非在编"
        row["abp00c"] = aa10(s(r90["aac009"]), "AAC009", if (flag == "1") "11 本市城镇户口" else "11 本地非农业户口（本地城镇）") // 源报增/报减兜底文案不同!
        row["abp00d"] = s(r90["aae005"])
        // 源: 报增=ATC902/报减=BAB305
        row["abp00e"] = if (flag == "3") substrb(s(r90["bab305"]), 50) else substrb(s(r90["atc902"]), 50)
        row["abp00f"] = if (flag == "3") s(r90["aae008"]) else "130000"
        row["abp00g"] = substrb(s(r90["atc902"]), 50)
        row["abp00h"] = "4 其他"
        row["abp00i"] = fmtYmd(s(r90["atc90ax"]))
        row["abp00j"] = fmtYmd(s(r90["atc90b"]))
        row["abp00k"] = s(r90["atc905"])
        row["atc9w8"] = "1"
        row["atc9w2"] = if (ymOf(r90["atc90c"]) == ymNow()) "1" else "2"
        row["aaa005"] = s(r90["aaa009"])
        row["aaa302_1"] = s(r90["atc905"])
        row["aae013"] = null
        row["aae011"] = user["aae011"]; row["aae017"] = user["aae017"]
        row["aae036"] = s.now()
        row["aae019"] = user["aae019"]; row["aae020"] = user["aae020"]; row["aae022"] = user["aae022"]
        row["zynum"] = nm(r90["zynum"]); row["jynum"] = nm(r90["jynum"])
        if (flag == "3") {
            row["abp014"] = "减少"
            row["abp015"] = fmtYmdSlash(s(r90["atc90i"]))
        }
        row["aaa90y"] = "90"
        return row
    }

    private fun insertTc9w3(row: Map<String, Any?>, flag: String) {
        try {
            s.insertRow("tc9w3", row)
        } catch (e: Exception) {
            if (s.isDup(e)) return
            // 源: 报增插入错面='生成医保异动信息出错'(医保!)+RETURN; 报减='生成工伤异动信息出错'
            val m = if (flag == "1") "生成医保异动信息出错" else "生成工伤异动信息出错"
            throw Se("$m，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    internal fun shengGongshangZengjian(
        aaa030: String?, aae002: String?, flag: String?, aae011: String?, aaa110: String?,
    ): Map<String, Any?> {
        try {
            val aa03 = jdbc.queryForList("SELECT * FROM aa03 WHERE aaa030=?::numeric", aaa030).firstOrNull()
                ?: return fail(err, "查询险金户头名称出错")
            val user = loadUser(aae011).firstOrNull() ?: return fail(err, "查询经办用户出错")
            val back = jdbc.queryForObject(
                """SELECT COUNT(1) FROM tc9w3 WHERE atc9w8='4' AND aaa030=?::numeric AND aaa100=?
                   AND aae002=?::numeric""", Long::class.java, aaa030, aaa110, aae002)!! > 0
            if (back) return fail(err, "当月数据已经回盘，不能重新生成，请点击查询查看历史数据")
            if (flag == "1") {
                jdbc.update(
                    """DELETE FROM tc9w3 WHERE atc9w1=? AND atc9w8='1' AND aaa030=?::numeric
                       AND aae002=?::numeric""", flag, aaa030, aae002)
                val mains = jdbc.queryForList(
                    """SELECT a.* FROM tc90 a, ab01 b WHERE a.aab001=b.aab001 AND b.aaa030=?::numeric
                       AND (a.atb90r='3' OR (a.atb90r='5' AND a.aaa902::numeric>?::numeric))
                       AND a.aaa130=?
                       AND ((a.aaa903::numeric<=?::numeric AND a.atc90pb IS NULL)
                         OR (a.aae002=?::numeric AND INSTR(a.atc9wc,'12')>0))
                       AND a.aaa404='1' AND a.aae00p IN ('1','5','7')""",
                    aaa030, aae002, aaa110, aae002, aae002)
                for (r90 in mains) {
                    val row = buildTc9w3(r90, aa03, user, aae002!!, flag!!)
                    insertTc9w3(row, flag)
                }
            }
            if (flag == "3") {
                jdbc.update(
                    """DELETE FROM tc9w3 WHERE atc9w1=? AND atc9w8='1' AND aaa030=?::numeric
                       AND aaa100=? AND aae002=?::numeric""", flag, aaa030, aaa110, aae002)
                val mains = jdbc.queryForList(
                    """SELECT a.* FROM tc90 a, ab01 b WHERE a.aab001=b.aab001 AND b.aaa030=?::numeric
                       AND a.atb90r='5'
                       AND ((a.atc90pb='0' AND a.aaa902::numeric<=?::numeric)
                         OR (a.aae002=?::numeric AND INSTR(a.atc9wc,'12')>0)
                         OR (a.aae002=?::numeric AND INSTR(a.atc9wc,'15')>0))
                       AND a.aaa130=? AND a.aaa305>0 AND a.aaa404='1'""",
                    aaa030, aae002, aae002, aae002, aaa110)
                for (r90 in mains) {
                    // 源: TC10 门整体注释=不实现; 特殊情况块不存在于省工伤
                    val row = buildTc9w3(r90, aa03, user, aae002!!, flag!!)
                    insertTc9w3(row, flag)
                }
            }
            // 离职异议 safesign='3'
            val lz = jdbc.queryForList(
                "SELECT * FROM tc90 WHERE aaa130=? AND atc90pb='2' AND atb90r='5'", aaa110)
            for (r in lz) {
                jdbc.update("UPDATE tc90_yy SET cbsign='9' WHERE safesign='3' AND atc900=?::numeric", nm(r["atc900"]))
            }
            return fail(ok, null)
        } catch (e: Exception) {
            return fail(err, "生成工伤异动信息出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    // ==================== ⑤/⑦ PRC_省医保/市医保报增员工 ====================
    /** 医保报增员工共用体(省=TC9W2 ABP00B NULL+ABP00K=AAA302+外层'生成省医保异动信息出错'/无 DUP 分支;
     *  市=TC9W1 同图; 源: 查无员工'未查询到员工信息', aa03 查无'获取险金户头信息出错') */
    internal fun yibaoBaozeng(
        table: String, id: String?, aae002: String?, aaa030: String?, aae011: String?, sheng: Boolean,
    ): Map<String, Any?> {
        try {
            val user = loadUser(aae011).firstOrNull() ?: return fail(err, "获取经办人信息出错")
            val aa03 = jdbc.queryForList("SELECT * FROM aa03 WHERE aaa030=?::numeric", aaa030).firstOrNull()
                ?: return fail(err, "获取险金户头信息出错")
            if (aae002.isNullOrBlank()) return fail(err, "业务年月不能为空")
            val ids = (id ?: "").split(',').map { it.trim() }.filter { it.isNotEmpty() }
            for (t in ids) {
                val r90 = jdbc.queryForList("SELECT * FROM tc90 WHERE atc900=?::numeric", t.toLongOrNull()).firstOrNull()
                    ?: return fail(err, "未查询到员工信息")
                val row = if (sheng) {
                    val (baz001, baz002, atc9w0) = seq3("seq_tc9w_atc9w0")
                    linkedMapOf<String, Any?>(
                        "baz001" to baz001, "baz002" to baz002, "atc9w0" to atc9w0,
                        "aae002" to aae002, "abpzzz" to "0",
                        "atc900" to nm(r90["atc900"]), "atb900" to nm(r90["atb900"]),
                        "aab001" to nm(r90["aab001"]), "aab004" to s(r90["aab004"]),
                        "aaa100" to s(r90["aaa110"]), "aaa101" to s(r90["aaa111"]),
                        "aac001" to s(r90["aac001"]), "atb90x" to null,
                        "atc9w1" to "1", // 源: 先按 aaa005 判 1/2 再被 '1' 无条件覆盖(死赋值忠实)
                        "aaa030" to nm(aa03["aaa030"]), "aaa031" to s(aa03["aaa031"]),
                        "abp001" to "1 居民身份证（户口簿）",
                        "aac002" to s(r90["aac002"]), "aac003" to s(r90["aac003"]),
                        "abp004" to fmtYmd(s(r90["aac006"])),
                        "abp005" to (aa10OrNull(s(r90["aac004"]), "AAC004")
                            ?: throw Se("ORA-01403: 未找到任何数据")), // 源: 报增员工裸 SELECT 无 guard
                        "abp006" to aa10(s(r90["aac005"]), "AAC005", "01 汉族"),
                        "abp007" to fmtYmd(s(r90["atc90c"])),
                        "abp008" to "0 非公务员", "abp009" to "3 合同制", "abp00a" to "0 非干部",
                        "abp00b" to null,
                        "abp00c" to aa10(s(r90["aac009"]), "AAC009", "11 本地非农业户口（本地城镇）"),
                        "abp00d" to s(r90["aae005"]),
                        "abp00e" to substrb(s(r90["bab305"]), 50),
                        "abp00f" to "130000",
                        "abp00g" to substrb(s(r90["atc902"]), 50),
                        "abp00h" to "4 其他",
                        "abp00i" to fmtYmd(s(r90["atc90ax"])),
                        "abp00j" to fmtYmd(s(r90["atc90b"])),
                        "abp00k" to s(r90["aaa302"]),
                        "atc9w8" to "1",
                        "atc9w2" to if (ymOf(r90["atc90c"]) == ymNow()) "1" else "2",
                        "aaa005" to s(r90["aaa005"]), "aaa302_1" to s(r90["aaa302"]),
                        "aae013" to null,
                        "aae011" to user["aae011"], "aae017" to user["aae017"], "aae036" to s.now(),
                        "aae019" to user["aae019"], "aae020" to user["aae020"], "aae022" to user["aae022"],
                        "aaa90y" to "90")
                } else {
                    val (baz001, baz002, atc9w0) = seq3("seq_tc9w_atc9w0")
                    linkedMapOf<String, Any?>(
                        "baz001" to baz001, "baz002" to baz002, "atc9w0" to atc9w0,
                        "aae002" to aae002, "abpzzz" to "0",
                        "atc900" to nm(r90["atc900"]), "atb900" to nm(r90["atb900"]),
                        "aab001" to nm(r90["aab001"]), "aab004" to s(r90["aab004"]),
                        "aaa100" to s(r90["aaa110"]), "aaa101" to s(r90["aaa111"]),
                        "aac001" to s(r90["aac001"]), "atb90x" to null,
                        "atc9w1" to "1",
                        "aaa030" to nm(aa03["aaa030"]), "aaa031" to s(aa03["aaa031"]),
                        "abp001" to "1 居民身份证（户口簿）",
                        "aac002" to s(r90["aac002"]), "aac003" to s(r90["aac003"]),
                        "abp004" to fmtYmd(s(r90["aac006"])),
                        "abp005" to (aa10OrNull(s(r90["aac004"]), "AAC004")
                            ?: throw Se("ORA-01403: 未找到任何数据")), // 源: 市报增员工同样裸 SELECT
                        "abp006" to aa10(s(r90["aac005"]), "AAC005", "01 汉族"),
                        "abp007" to fmtYmd(s(r90["atc90c"])),
                        "abp008" to "0 非公务员", "abp009" to "3 合同制", "abp00a" to "0 非干部",
                        "abp00b" to null,
                        "abp00c" to aa10(s(r90["aac009"]), "AAC009", "11 本地非农业户口（本地城镇）"),
                        "abp00d" to s(r90["aae005"]),
                        "abp00e" to substrb(s(r90["bab305"]), 50),
                        "abp00f" to "130000",
                        "abp00g" to substrb(s(r90["atc902"]), 50),
                        "abp00h" to "4 其他",
                        "abp00i" to fmtYmd(s(r90["atc90ax"])),
                        "abp00j" to fmtYmd(s(r90["atc90b"])),
                        "abp00k" to s(r90["aaa302"]),
                        "atc9w8" to "1",
                        "atc9w2" to if (ymOf(r90["atc90c"]) == ymNow()) "1" else "2",
                        "aaa005" to s(r90["aaa005"]), "aaa302_1" to s(r90["aaa302"]),
                        "aae013" to null,
                        "aae011" to user["aae011"], "aae017" to user["aae017"], "aae036" to s.now(),
                        "aae019" to user["aae019"], "aae020" to user["aae020"], "aae022" to user["aae022"],
                        "aaa90y" to "90")
                }
                try {
                    s.insertRow(table, row)
                } catch (e: Exception) {
                    return fail(err, "生成医保异动信息出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
                }
            }
            return fail(ok, null)
        } catch (e: Exception) {
            val pfx = if (sheng) "生成省医保异动信息出错" else "生成医保异动信息出错"
            return fail(err, "$pfx，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    // ==================== ⑧ PRC_公积金人员增减 (L4951-5562, TC9U/TC9U_BP01/TC0A) ====================
    /** TC9U 公共头 */
    private fun tc9uHead(
        r90: Map<String, Any?>, aa03: Map<String, Any?>, user: Map<String, Any?>, aae002: String,
        seq: String = "seq_tc9u_atc9u0",
    ): MutableMap<String, Any?> {
        val (baz001, baz002, atc9u0) = seq3(seq)
        val row = linkedMapOf<String, Any?>()
        row["baz001"] = baz001; row["baz002"] = baz002; row["atc9u0"] = atc9u0
        row["aae002"] = aae002
        row["aae003"] = null
        row["abpzzz"] = "0"
        row["atc900"] = nm(r90["atc900"]); row["aac001"] = s(r90["aac001"])
        row["atb900"] = nm(r90["atb900"]); row["aab001"] = nm(r90["aab001"])
        row["aab004"] = s(r90["aab004"]); row["atb90x"] = null
        row["aaa030"] = nm(aa03["aaa030"]); row["aaa031"] = s(aa03["aaa031"])
        row["aae011"] = user["aae011"]; row["aae017"] = user["aae017"]
        row["aae036"] = s.now()
        row["aae019"] = user["aae019"]; row["aae020"] = user["aae020"]; row["aae022"] = user["aae022"]
        row["aaa100"] = s(r90["aaa120"]); row["aaa101"] = s(r90["aaa121"])
        row["zynum"] = nm(r90["zynum"]); row["jynum"] = nm(r90["jynum"])
        return row
    }

    /** ATB90S '单位:个人' 比例串拆解 + 缴存额计算(ROUND TO_NUMBER 语义) */
    private fun blSplit(r90: Map<String, Any?>): Pair<String?, String?> {
        val s90 = s(r90["atb90s"]) ?: return null to null
        val i = s90.indexOf(':')
        if (i <= 0) return null to null
        return s90.substring(0, i) to s90.substring(i + 1)
    }

    private fun blCalc(base: Any?, bl: String?): BigDecimal? {
        if (bl == null) return null
        val b = n(base)
        return b.multiply(bl.toBigDecimalOrNull() ?: return null)
            .divide(BigDecimal(100), 0, RoundingMode.HALF_UP)
    }

    /** 省公积金开户赋值(L5704-5784): TC9U ATC9U1='1', ATC9UZ='10', ABP00X='4'/'21' 硬编码 */
    private fun shengKaihu(r90: Map<String, Any?>, aa03: Map<String, Any?>, user: Map<String, Any?>, aae002: String) {
        val row = tc9uHead(r90, aa03, user, aae002)
        row["atc9u1"] = "1"
        row["aaa004"] = s(r90["aaa004"])
        row["aac003"] = s(r90["aac003"])
        row["abp001"] = "01"
        row["aac002"] = s(r90["aac002"])
        row["abp008"] = s(r90["aaa303"]); row["abp009"] = s(r90["aaa303"])
        val (dw, gr) = blSplit(r90)
        row["abp00a"] = dw; row["abp00b"] = gr
        val d = blCalc(row["abp009"], dw); val e = blCalc(row["abp009"], gr)
        row["abp00d"] = d; row["abp00e"] = e
        row["abp00c"] = (d ?: BigDecimal.ZERO).add(e ?: BigDecimal.ZERO)
        row["abp00f"] = "01"
        row["abp00x"] = "4"; row["abp00i"] = "21"
        row["abp00j"] = s(r90["aae005"])
        row["abp00k"] = substrb(s(r90["atc902"]), 50)
        row["abp00l"] = "130000"
        row["abp004"] = fmtYmd(s(r90["aac006"])); row["abp005"] = s(r90["aac004"])
        row["atc9u8"] = "1"; row["atc9u2"] = "1"; row["atc9uz"] = "10"; row["abpzzz"] = "0"
        row["aae013"] = null
        try {
            s.insertRow("tc9u", row)
        } catch (e: Exception) {
            throw Se("生成省公积金新开户信息出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    /** 省公积金启封封存赋值(L5785-5868): atc9u1 2(启封 ABP00R='2',ABP00S='10')/3(封存 '1','1') */
    private fun shengQifeng(r90: Map<String, Any?>, aa03: Map<String, Any?>, user: Map<String, Any?>, aae002: String) {
        val row = tc9uHead(r90, aa03, user, aae002)
        if (r90["aaa004"] != null && s(r90["atb90r"]) == "3") {
            row["atc9u1"] = "2"; row["abp00r"] = "2"; row["abp00s"] = "10"
        } else {
            row["atc9u1"] = "3"; row["abp00r"] = "1"; row["abp00s"] = "1"
        }
        row["aaa004"] = s(r90["aaa004"])
        row["aac003"] = s(r90["aac003"])
        row["abp001"] = "01"
        row["aac002"] = s(r90["aac002"])
        row["abp009"] = s(r90["aaa303"])
        val (dw, gr) = blSplit(r90)
        row["abp00a"] = dw; row["abp00b"] = gr
        val d = blCalc(row["abp009"], dw); val e = blCalc(row["abp009"], gr)
        row["abp00d"] = d; row["abp00e"] = e
        row["abp00c"] = (d ?: BigDecimal.ZERO).add(e ?: BigDecimal.ZERO)
        row["atc9u8"] = "1"; row["atc9u2"] = "1"; row["atc9uz"] = "10"; row["abpzzz"] = "0"
        row["aae013"] = null
        try {
            s.insertRow("tc9u", row)
        } catch (e: Exception) {
            throw Se("生成省公积金启封封存信息出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    /** 省公积金补缴赋值(L5869-6000): 保险当月补缴(lb='1')→TC9U_BP01(ABP007>0 才插); ATC900=55732 死 IF */
    private fun shengBujiao(r90: Map<String, Any?>, aa03: Map<String, Any?>, user: Map<String, Any?>, aae002: String) {
        // 源顶门: IF (AAA508 < PRM_AAE002) OR AAE002 > PRM_AAE002 THEN RETURN
        val a508 = s(r90["aaa508"])
        if ((a508 != null && a508 < aae002!!) || (s(r90["aae002"]) ?: "").let { it > aae002!! }) return
        // 源: AAA501 解析失败'开始年月格式不正确，无法计算补缴信息'; TO_DATE(NULL)=NULL → 不拦截;
        // JSNY=月-1; KSNY>JSNY 静默 RETURN
        val dKs = runCatching {
            java.time.YearMonth.parse((s(r90["aaa501"]) ?: "") + "01", java.time.format.DateTimeFormatter.ofPattern("yyyyMMdd"))
        }.getOrElse { throw Se("开始年月格式不正确，无法计算补缴信息") } // 源 TO_DATE(NULL||'01')='01'→ORA-01840
        val dJs = parseYmL(aae002)?.minusMonths(1)
            ?: throw Se("结束年月格式不正确，无法计算补缴信息")
        if (dKs.isAfter(dJs)) return
        // 源: IF R_TC9U.ATC900 = 55732 THEN PRM_CODE := DEF_OK; END IF; (生产热补丁, 空体忠实)
        // 保险当月补缴(lb='1') → TC01 CAA001/002
        val tc01 = danYueBuJiao(nm(r90["atc900"])?.toString() ?: "", aae002)
        val abp005 = tc01?.get("caa001")?.let { n(it) } ?: BigDecimal.ZERO
        val abp006 = tc01?.get("caa002")?.let { n(it) } ?: BigDecimal.ZERO
        if (abp005.add(abp006) > BigDecimal.ZERO) {
            val row = tc9uHead(r90, aa03, user, aae002)
            row["aaa004"] = s(r90["aaa004"]); row["aac003"] = s(r90["aac003"])
            row["abp001"] = "01"; row["aac002"] = s(r90["aac002"])
            row["abp002"] = "2"
            row["abp005"] = abp005; row["abp006"] = abp006
            row["abp003"] = s(r90["aaa501"])
            row["abp004"] = dJs.format(java.time.format.DateTimeFormatter.ofPattern("yyyyMM"))
            row["abp007"] = abp005.add(abp006)
            row["abp00c"] = aae002
            row["aaa100"] = s(r90["aaa120"]); row["aaa101"] = s(r90["aaa121"])
            try {
                s.insertRow("tc9u_bp01", row)
            } catch (e: Exception) {
                throw Se("生成省公积金补缴信息出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
            }
        }
    }

    /** PKG_保险补退.PRC_保险当月补缴 转发(BbfCases.bfInternal, lb='1'; 失败抛 Se) */
    private fun danYueBuJiao(atc900: String, aae002: String): Map<String, Any?> {
        val r = try {
            bbfCases.bfInternal(atc900.toLong(), aae002, "1")
        } catch (e: BbfErr) {
            throw Se(e.m)
        }
        if ((r["code"] as? Int) != 1) throw Se(r["msg"]?.toString() ?: "保险当月补缴失败")
        @Suppress("UNCHECKED_CAST")
        return r["bf"] as Map<String, Any?>
    }

    /** 市公积金赋值(L6000-6101): ATC9U1/ATC9UY 五分派(新开户1/启封2/比例变更4/封存3/兜2) */
    private fun shiAssign(r90: Map<String, Any?>, aa03: Map<String, Any?>, user: Map<String, Any?>, aae002: String) {
        val row = tc9uHead(r90, aa03, user, aae002)
        val aaa004 = r90["aaa004"]; val r5 = s(r90["atb90r"]) == "5"; val r3 = s(r90["atb90r"]) == "3"
        val wc = s(r90["atc90w"]); val wc9 = s(r90["atc9wc"]) ?: ""
        when {
            aaa004 == null && r3 -> { row["atc9u1"] = "1"; row["atc9uy"] = "1" }
            aaa004 != null && r3 && wc == null -> { row["atc9u1"] = "2"; row["atc9uy"] = "2" }
            aaa004 != null && r3 && wc9.contains("11") -> { row["atc9u1"] = "4"; row["atc9uy"] = "7" }
            wc == "0" && r5 -> { row["atc9u1"] = "3"; row["atc9uy"] = "4" }
            wc == "0" && wc9.contains("16") -> { row["atc9u1"] = "3"; row["atc9uy"] = "4" }
            else -> { row["atc9u1"] = "2"; row["atc9uy"] = "2" }
        }
        row["aaa004"] = s(aaa004); row["aac003"] = s(r90["aac003"])
        row["abp001"] = "01"; row["aac002"] = s(r90["aac002"])
        row["abp00u"] = null
        // 比例类型 DECODE(ATB90S, '12:7','2', '7:7','1', '12:12','3') — 无兜底(NULL)
        row["abp00v"] = when (s(r90["atb90s"])) {
            "12:7" -> "2"; "7:7" -> "1"; "12:12" -> "3"; else -> null
        }
        row["abp009"] = s(r90["aaa303"])
        row["abp00w"] = if (r5) when (s(r90["atc90k"])) {
            "16" -> "3"; "17" -> "1"; else -> "4"
        } else null
        row["abp00j"] = s(r90["aae005"])
        row["atc9u8"] = "1"; row["atc9u2"] = "1"; row["atc9uz"] = "10"; row["abpzzz"] = "0"
        row["aae013"] = null
        try {
            s.insertRow("tc9u", row)
        } catch (e: Exception) {
            throw Se("生成市公积金信息出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    /** 市公积金比例调整赋值(L6102-6168): ATC9U1='4'/ATC9UY='7' 简体版 */
    private fun shiBiliTiaozheng(r90: Map<String, Any?>, aa03: Map<String, Any?>, user: Map<String, Any?>, aae002: String) {
        val row = tc9uHead(r90, aa03, user, aae002)
        row["atc9u1"] = "4"; row["atc9uy"] = "7"
        row["aaa004"] = s(r90["aaa004"]); row["aac003"] = s(r90["aac003"])
        row["abp001"] = "01"; row["aac002"] = s(r90["aac002"])
        row["abp00u"] = null
        // 源: DECODE(ATB90S,'12:7','2','7:7','1','8:8','3') — 比例调整版第三键=8:8(与市赋值版 12:12 不同!)
        row["abp00v"] = when (s(r90["atb90s"])) {
            "12:7" -> "2"; "7:7" -> "1"; "8:8" -> "3"; else -> null
        }
        row["abp009"] = s(r90["aaa303"]); row["abp00w"] = null
        row["abp00j"] = s(r90["aae005"])
        row["atc9u8"] = "1"; row["atc9u2"] = "1"; row["atc9uz"] = "10"; row["abpzzz"] = "0"
        row["aae013"] = null
        try {
            s.insertRow("tc9u", row)
        } catch (e: Exception) {
            throw Se("生成市公积金比例调整信息出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    /** 市公积金补缴赋值(L6169-6286): 门槛(ATC90W 0/2 AND AAA508<月) OR AAE002>月→静默 RETURN;
     *  while AAA501..月-1: 获取补退基数+计算险金引擎→CAA001/002 累加 → TC9U_BP01(ABP007>0) */
    private fun shiBujiao(r90: Map<String, Any?>, aa03: Map<String, Any?>, user: Map<String, Any?>, aae002: String) {
        val wc = s(r90["atc90w"]); val a508 = s(r90["aaa508"])
        if ((wc in listOf("0", "2") && a508 != null && a508 < aae002!!) ||
            (s(r90["aae002"]) ?: "").let { it > aae002!! }) return
        val dKs = runCatching {
            java.time.YearMonth.parse((s(r90["aaa501"]) ?: "") + "01", java.time.format.DateTimeFormatter.ofPattern("yyyyMMdd"))
        }.getOrElse { throw Se("【${r90["atc900"]}】开始年月格式不正确，无法计算补缴信息") }
        val dJs = parseYmL(aae002)?.minusMonths(1)
            ?: throw Se("【${r90["atc900"]}】开始年月格式不正确，无法计算补缴信息")
        if (dKs.isAfter(dJs)) return
        var abp005 = BigDecimal.ZERO; var abp006 = BigDecimal.ZERO
        var cur = dKs
        while (!cur.isAfter(dJs)) {
            val ny = cur.format(java.time.format.DateTimeFormatter.ofPattern("yyyyMM"))
            // 源: 获取补退基数 OUT 合并进 R_TC90 记录后传入计算险金(计算用合并后基数)
            val m90 = LinkedHashMap(r90)
            huoQuBuTuiJiShu(r90, aae002!!, ny.take(4)).forEach { (k, v) -> if (v != null) m90[k] = v }
            val tc01 = engine.calc(m90, ny, null)
            if (tc01.first == -1) throw Se("计算补发信息出错：${tc01.second}")
            val t = tc01.second as InsuranceCalcEngine.Tc01
            abp005 = abp005.add(t.caa001 ?: BigDecimal.ZERO)
            abp006 = abp006.add(t.caa002 ?: BigDecimal.ZERO)
            cur = cur.plusMonths(1)
        }
        if (abp005.add(abp006) > BigDecimal.ZERO) {
            val row = tc9uHead(r90, aa03, user, aae002!!)
            row["aaa004"] = s(r90["aaa004"]); row["aac003"] = s(r90["aac003"])
            row["abp001"] = "01"; row["aac002"] = s(r90["aac002"])
            row["abp002"] = "01"
            row["abp005"] = abp005; row["abp006"] = abp006
            row["abp003"] = s(r90["aaa501"])
            row["abp004"] = dJs.format(java.time.format.DateTimeFormatter.ofPattern("yyyyMM"))
            row["abp007"] = abp005.add(abp006)
            row["abp00c"] = aae002
            row["aaa100"] = s(r90["aaa120"]); row["aaa101"] = s(r90["aaa121"])
            try {
                s.insertRow("tc9u_bp01", row)
            } catch (e: Exception) {
                throw Se("生成市公积金补缴信息出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
            }
        }
    }

    /** PKG_保险补退.PRC_获取补退基数 等价(TdckPaymentDetail 月度版: TC08 by aae000+aae002) */
    /** PKG_保险补退.PRC_获取补退基数 等价(L23-82): TC90 兜底→跨年调补收基数_个人('001')→TC08 按 AAA000 覆盖 */
    private fun huoQuBuTuiJiShu(r90: Map<String, Any?>, aae002: String, nf: String): LinkedHashMap<String, Any?> {
        val out = linkedMapOf<String, Any?>(
            "aaa301" to r90["atc905"], "aaa304" to r90["atc905"],
            "aaa302" to r90["aaa302"], "aaa305" to r90["aaa305"],
            "aaa306" to r90["aaa306"], "aaa303" to r90["aaa303"])
        if (nf < aae002.take(4)) {
            buShouJiShuBunei(aae002, nm(r90["atc900"])?.toString() ?: "")
        }
        for (r in jdbc.queryForList(
            "SELECT aaa000, aaa300 FROM tc08 WHERE aae000=? AND aae002=?::numeric AND atc900=?::numeric",
            nf, aae002, nm(r90["atc900"]))) {
            when (s(r["aaa000"])) {
                "1" -> { out["aaa301"] = r["aaa300"]; out["aaa304"] = r["aaa300"] }
                "2" -> { out["aaa302"] = r["aaa300"]; out["aaa305"] = r["aaa300"]; out["aaa306"] = r["aaa300"] }
                "3" -> { out["aaa303"] = r["aaa300"] }
            }
        }
        return out
    }
    // ==================== 公积金人员增减 主编排 (L4951-5562) ====================
    internal fun gongjijinZengjian(
        aaa030: String?, aae002: String?, flag: String?, aae011: String?, aaa020: String?,
    ): Map<String, Any?> {
        try {
            val aa03 = jdbc.queryForList("SELECT * FROM aa03 WHERE aaa030=?::numeric", aaa030).firstOrNull()
                ?: return fail(err, "查询险金户头名称出错")
            val user = loadUser(aae011).firstOrNull() ?: return fail(err, "查询经办用户出错")
            // 源: TC9W_BP02 已回盘门整体注释+N_NUM:=0 字面(IF N_NUM>0 RETURN 恒假=不实现)
            jdbc.update("DELETE FROM tc9u WHERE aaa100=? AND aaa030=?::numeric AND aae002=?::numeric",
                aaa020, aaa030, aae002)
            jdbc.update("DELETE FROM tc9u_bp01 WHERE aaa100=? AND aaa030=?::numeric AND aae002=?::numeric",
                aaa020, aaa030, aae002)
            // 源: DELETE TC0A WHERE AAE013='自动' AND AAA030 AND AAE002 (无 AAA100 门!)
            jdbc.update("DELETE FROM tc0a WHERE aae013='自动' AND aaa030=?::numeric AND aae002=?::numeric",
                aaa030, aae002)
            val sheng = (aaa020 ?: "").let { it.length >= 4 && it.substring(2, 4) == "99" }

            // 开户+启封封存 共面(TC06 特殊/TC90_ZJBG 两循环): 无 INSTR'16' 支/无 TC06 异议门/无补缴
            fun kaihuQifeng(r90: Map<String, Any?>) {
                if (s(r90["aaa004"])?.trim().isNullOrEmpty() && s(r90["atb90r"]) == "3") {
                    if (sheng) shengKaihu(r90, aa03, user, aae002!!) else shiAssign(r90, aa03, user, aae002!!)
                }
                if ((s(r90["aaa004"])?.trim()?.isNotEmpty() == true && s(r90["atb90r"]) == "3") ||
                    (s(r90["atb90r"]) == "5" && s(r90["atc90w"]) == "0")) {
                    if (sheng) shengQifeng(r90, aa03, user, aae002!!) else shiAssign(r90, aa03, user, aae002!!)
                }
            }
            // 主游标行全支调度(含 INSTR ATC90W '16' 支+ATB90R='5' TC06 异议门+补缴)
            fun dispatch(r90: Map<String, Any?>) {
                if (s(r90["aaa004"])?.trim().isNullOrEmpty() && s(r90["atb90r"]) == "3") {
                    if (sheng) shengKaihu(r90, aa03, user, aae002!!) else shiAssign(r90, aa03, user, aae002!!)
                }
                if ((s(r90["aaa004"])?.trim()?.isNotEmpty() == true && s(r90["atb90r"]) == "3") ||
                    (s(r90["atb90r"]) == "5" && s(r90["atc90w"]) == "0") ||
                    ((s(r90["atc90w"]) ?: "").contains("16"))) {
                    // 源: IF N_NUM=0 恒真(计数注释死); ATB90R='5' → TC06 ATC067 IN(1,3) 本月异议门 RAISE E_EXCEPTION
                    if (s(r90["atb90r"]) == "5") {
                        val cnt = jdbc.queryForObject(
                            """SELECT COUNT(1) FROM tc06 WHERE aae100='1' AND atc067 IN ('1','3')
                               AND aae002=?::numeric AND aac001=?::numeric""",
                            Long::class.java, aae002, nm(r90["aac001"]))!!
                        if (cnt > 0) throw Se("__E_EXCEPTION__")
                    }
                    if (sheng) shengQifeng(r90, aa03, user, aae002!!) else shiAssign(r90, aa03, user, aae002!!)
                }
                if (s(r90["atb90r"]) == "3") {
                    if (sheng) shengBujiao(r90, aa03, user, aae002!!)
                    else if (s(r90["atc90w"]) == null || s(r90["atc90w"]) == "0")
                        shiBujiao(r90, aa03, user, aae002!!)
                }
            }
            // A) 特殊情况报增: TC06 AAE100='1' ATC061='06' 本月行 → TC90 MAX(ATB90R='3' AND ATC90G='1') 行
            val tc06s = jdbc.queryForList(
                "SELECT * FROM tc06 WHERE aae100='1' AND atc061 IN ('06') AND aae002=?::numeric", aae002)
            for (tc06 in tc06s) {
                if (s(tc06["atc061"]) == "06" && s(tc06["atc067"]) == "2") {
                    val mx = jdbc.queryForObject(
                        """SELECT MAX(a.atc900) FROM tc90 a, ab01 b WHERE a.aab001=b.aab001
                           AND a.atb90r='3' AND a.atc90g='1' AND b.aaa030=?::numeric
                           AND a.aaa120=? AND a.aac001=?::numeric""",
                        Long::class.java, aaa030, aaa020, nm(tc06["aac001"]))
                    val r90 = mx?.let {
                        jdbc.queryForList("SELECT * FROM tc90 WHERE atc900=?::numeric", it).firstOrNull()
                    }
                    if (r90 != null) kaihuQifeng(r90)
                }
            }
            // B) 变更引起的增减: TC90_ZJBG (AAA120_1=PRM OR (AAA120=PRM AND NVL(AAA303_1,0)>0))
            val zjbg = jdbc.queryForList(
                """SELECT * FROM tc90_zjbg WHERE aae100='1'
                   AND (aaa120_1=? OR (aaa120=? AND COALESCE(aaa303_1,0)>0))
                   AND aaa030=?::numeric AND aae002=?::numeric""", aaa020, aaa020, aaa030, aae002)
            for (bg in zjbg) {
                val r90 = jdbc.queryForList("SELECT * FROM tc90 WHERE atc900=?::numeric", nm(bg["atc900"])).firstOrNull()
                if (r90 != null) kaihuQifeng(r90)
            }
            // C) 主游标: 5 支 OR + AAA407='1' + AAE00P IN(1,5,7) + AAE002<=PRM
            val mains = jdbc.queryForList(
                """SELECT a.* FROM tc90 a, ab01 b WHERE a.aab001=b.aab001 AND b.aaa030=?::numeric
                   AND a.aaa407='1' AND a.aaa120=? AND a.aae00p IN ('1','5','7') AND a.aae002<=?::numeric
                   AND ((a.atb90r='3' AND a.aaa503::numeric<=?::numeric AND a.atc90w IS NULL)
                     OR (a.atb90r='3' AND a.aaa508=?::numeric AND a.atc90w='0')
                     OR (a.atb90r='5' AND a.aaa502=?::numeric AND a.atc90w='0')
                     OR (a.aae002=?::numeric AND INSTR(a.atc9wc,'11')>0)
                     OR (a.aae002=?::numeric AND INSTR(a.atc9wc,'16')>0))""",
                aaa030, aaa020, aae002, aae002, aae002, aae002, aae002, aae002)
            for (r90 in mains) {
                try {
                    dispatch(r90)
                } catch (e: Se) {
                    if (e.msg != "__E_EXCEPTION__") throw e
                }
            }
            // D) 市比例调整: TB91×TC92×TC90(ATB90S≠ATB90S_, ATC90W='0', ATB912='3', 窗口=上月15+15天..月末+1)
            if (!sheng) {
                val bilis = jdbc.queryForList(
                    """SELECT DISTINCT c.atc900 FROM tb91 a, tc92 b, tc90 c, ab01 d
                       WHERE a.atb910=b.atb910 AND b.atc900=c.atc900 AND c.aab001=d.aab001
                       AND c.atc90w='0' AND b.atb90s<>b.atb90s_ AND d.aaa030=?::numeric
                       AND a.atb912='3'
                       AND b.atc921 >= (?::text||'01')::date - INTERVAL '1 month' + INTERVAL '15 days'
                       AND b.atc921 < ((?::text||'01')::date + INTERVAL '1 month - 1 day')::date + 1""",
                    aaa030, aae002, aae002)
                for (b in bilis) {
                    val r90 = jdbc.queryForList("SELECT * FROM tc90 WHERE atc900=?::numeric", nm(b["atc900"])).firstOrNull()
                    if (r90 != null) shiBiliTiaozheng(r90, aa03, user, aae002!!)
                }
            }
            // E) 处理启封数据: TC9U_BP02 ace10a='1' → TC9U 匹配(查无/多行→'新开户') → ATC9U1 1/2/3 注 ACE10B
            val qf = jdbc.queryForList(
                """SELECT t.*, t.ctid FROM tc9u_bp02 t WHERE ace10a='1' AND aaa030=?::numeric
                   AND aaa100=? AND aae002=?::numeric""", aaa030, aaa020, aae002)
            for (r in qf) {
                val q = jdbc.queryForList(
                    """SELECT * FROM tc9u WHERE aaa030=?::numeric AND aaa100=? AND aae002=?::numeric
                       AND aac003=? AND aac002=?""",
                    aaa030, aaa020, aae002, s(r["aac003"]), s(r["aac002"]))
                var ace10b: String? = "新开户"
                if (q.size == 1) {
                    val t = s(q[0]["atc9u1"])
                    if (t == "2") ace10b = "启封"
                    else if (t == "1") ace10b = "新开户"
                    else if (t == "3") ace10b = "封存"
                    else ace10b = null
                }
                jdbc.update("UPDATE tc9u_bp02 SET ace10b=? WHERE ctid=?", ace10b, r["ctid"])
            }
            // F) AA98 名单: 省 AAA981='2'/市 AAA981='4' 本月计数 → 查 AAA985(查无/多行→0) → TC0A 名单
            val cnt99 = jdbc.queryForObject(
                "SELECT COUNT(1) FROM aa98 WHERE aaa981='2' AND aaa987=?::numeric", Long::class.java, aae002)!!
            val cnt00 = jdbc.queryForObject(
                "SELECT COUNT(1) FROM aa98 WHERE aaa981='4' AND aaa987=?::numeric", Long::class.java, aae002)!!
            if ((sheng && cnt99 > 0) || (!sheng && cnt00 > 0)) {
                val aa981 = if (sheng) "2" else "4"
                val r98 = jdbc.queryForList(
                    "SELECT * FROM aa98 WHERE aaa981=? AND aaa987::numeric<=?::numeric AND aaa988::numeric>=?::numeric",
                    aa981, aae002, aae002)
                // 源: SELECT INTO 异常(OTHERS) → AAA985:=0
                val aa985 = if (r98.size == 1) n(r98[0]["aaa985"]) else BigDecimal.ZERO
                val cands = jdbc.queryForList(
                    """SELECT a.* FROM tc90 a, ab01 b WHERE a.aab001=b.aab001
                       AND a.aaa303::numeric<? AND b.aaa030=?::numeric
                       AND a.aaa407='1' AND a.aaa120=? AND a.atc90w='0'""",
                    aa985, aaa030, aaa020)
                for (r1 in cands) {
                    try {
                        val atc0a0 = jdbc.queryForObject("SELECT nextval('seq_tc0a_atc0a0')", Long::class.java)!!
                        s.insertRow("tc0a", linkedMapOf(
                            "atc0a0" to atc0a0, "aae002" to aae002, "atc900" to nm(r1["atc900"]),
                            "atb930" to nm(r1["atb930"]), "atb931" to s(r1["aab004"]),
                            "aab001" to nm(r1["aab001"]), "aab004" to s(r1["aab004"]),
                            "aaa030" to nm(aa03["aaa030"]), "aaa031" to s(aa03["aaa031"]),
                            "aaa020" to s(r1["aaa120"]), "aaa021" to s(r1["aaa120"]),
                            "aaa001" to s(r1["aaa004"]), "aac003" to s(r1["aac003"]),
                            "aac001" to s(r1["aac001"]), "aac002" to s(r1["aac002"]),
                            "atc905" to nm(r1["atc905"]), "aaa303" to nm(r1["aaa303"]),
                            "aaa303_1" to aa985, "atc0a1" to "0", "atc0a2" to null, "atc0a3" to null,
                            "atb90s_dw" to null, "atb90s_gr" to null, "abp00c" to null, "abp00d" to null,
                            "abp00e" to null, "aae013" to "自动", "aae011" to user["aae011"],
                            "aae017" to user["aae017"], "aae036" to s.now(), "aae019" to user["aae019"],
                            "aae020" to user["aae020"], "aae022" to user["aae022"],
                            "aae114" to "1", "atc90w" to s(r1["atc90w"])))
                    } catch (e: Exception) {
                        return fail(err, "生成基数调整名单出错：${em1(e)}")
                    }
                }
                // TC0A → 公积金基数调整补缴赋值(AAE114='1' 本险种本月行 → TC9U_BP01)
                val tc0as = jdbc.queryForList(
                    """SELECT * FROM tc0a WHERE aae114='1' AND aaa020=? AND aaa030=?::numeric
                       AND aae002=?::numeric""", aaa020, aaa030, aae002)
                for (t0 in tc0as) {
                    try {
                        val row = tc9uHead(mapOf(
                            "atb900" to null, "aab001" to t0["aab001"], "aab004" to t0["aab004"],
                            "aaa004" to null, "aac003" to t0["aac003"], "aac002" to t0["aac002"],
                            "aac001" to t0["aac001"],
                        ), aa03, user, aae002!!)
                        row["aaa004"] = s(t0["aaa001"]); row["aac003"] = s(t0["aac003"])
                        row["abp001"] = "01"; row["abp002"] = "01"
                        row["abp003"] = s(t0["atc0a2"]); row["abp004"] = s(t0["atc0a3"])
                        row["abp005"] = t0["abp00d"]; row["abp006"] = t0["abp00e"]
                        row["abp007"] = t0["abp00c"]
                        row["abp00c"] = t0["aae002"]
                        row["aaa100"] = s(t0["aaa020"]); row["aaa101"] = s(t0["aaa021"])
                        s.insertRow("tc9u_bp01", row)
                    } catch (e: Exception) {
                        return fail(err, "生成省公积金补缴信息出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
                    }
                }
            }
            // 尾: 处理离职异议 safesign='4'
            val lz = jdbc.queryForList(
                "SELECT * FROM tc90 WHERE aaa120=? AND atc90w='2' AND atb90r='5'", aaa020)
            for (r in lz) {
                jdbc.update("UPDATE tc90_yy SET cbsign='9' WHERE safesign='4' AND atc900=?::numeric", nm(r["atc900"]))
            }
            return fail(ok, null)
        } catch (e: Se) {
            return fail(err, e.msg)
        } catch (e: Exception) {
            return fail(err, "生成公积金异动信息出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    // ==================== ⑨ PRC_公积金报增员工 (L5563-5703) ====================
    internal fun gongjijinBaozeng(
        id: String?, aae002: String?, aaa030: String?, aaa020: String?, aae011: String?,
    ): Map<String, Any?> {
        try {
            val user = loadUser(aae011).firstOrNull() ?: return fail(err, "获取经办人信息出错")
            val aa03 = jdbc.queryForList("SELECT * FROM aa03 WHERE aaa030=?::numeric", aaa030).firstOrNull()
                ?: return fail(err, "获取险金户头信息出错")
            if (aae002.isNullOrBlank()) return fail(err, "业务年月不能为空")
            val sheng = (aaa020 ?: "").let { it.length >= 4 && it.substring(2, 4) == "99" }
            val ids = (id ?: "").split(',').map { it.trim() }.filter { it.isNotEmpty() }
            for (t in ids) {
                val r90 = jdbc.queryForList("SELECT * FROM tc90 WHERE atc900=?::numeric", t.toLongOrNull()).firstOrNull()
                    ?: return fail(err, "未查询到员工信息")
                try {
                    // 源: 省 IF SUBSTR(,3,2)='99'(启封门=(AAA004有号 AND R3) OR R5 裸); 补缴门=R3 裸;
                    //     市 IF SUBSTR(,3,2) <> '00'(源字面! '99' 参数双支齐发=省+市两行) — 逐支齐备
                    if (sheng) {
                        if (s(r90["aaa004"]).isNullOrEmpty() && s(r90["atb90r"]) == "3")
                            shengKaihu(r90, aa03, user, aae002!!)
                        if ((s(r90["aaa004"])?.isNotEmpty() == true && s(r90["atb90r"]) == "3") ||
                            s(r90["atb90r"]) == "5")
                            shengQifeng(r90, aa03, user, aae002!!)
                        if (s(r90["atb90r"]) == "3") shengBujiao(r90, aa03, user, aae002!!)
                    }
                    if ((aaa020 ?: "").let { it.length >= 4 && it.substring(2, 4) != "00" }) {
                        if (s(r90["aaa004"]).isNullOrEmpty() && s(r90["atb90r"]) == "3")
                            shiAssign(r90, aa03, user, aae002!!)
                        if ((s(r90["aaa004"])?.isNotEmpty() == true && s(r90["atb90r"]) == "3") ||
                            s(r90["atb90r"]) == "5")
                            shiAssign(r90, aa03, user, aae002!!)
                        if (s(r90["atb90r"]) == "3") shiBujiao(r90, aa03, user, aae002!!)
                    }
                } catch (e: Se) {
                    return fail(err, e.msg)
                }
            }
            return fail(ok, null)
        } catch (e: Exception) {
            return fail(err, "生成公积金异动信息出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    // ==================== ⑪ PRC_GENARATE_AA97 (PKG_RCPQ L5461) ====================
    /** 整个 body 注释死过程 → no-op(code=1); 外层 OTHERS 保留面 */
    internal fun genarateAa97(aae002: String?, aae011: String?): Map<String, Any?> = fail(ok, null)

    // ==================== ⑫ PRC_COM_TC9W (PKG_人才派遣 L1375) ====================
    internal fun comTc9w(
        atc9w0: String?, flag: String?, aae011: String?, aae017: String?,
        aae019: String?, aae020: String?, aae022: String?,
    ): Map<String, Any?> {
        try {
            val ids = (atc9w0 ?: "").split(',').map { it.trim() }.filter { it.isNotEmpty() }
            for (t in ids) {
                val r9w = jdbc.queryForList("SELECT * FROM tc9w WHERE atc9w0=?::numeric", t.toLongOrNull()).firstOrNull()
                    ?: throw Se("生成社保异动信息出错，错误信息：ORA-01403: 未找到任何数据，请将错误信息发给维护工程师")
                // seq3 固定返回序 (baz001, baz002, 业务号)——tb91 腿第3元=atb910; 旧源 PACKAGE_BODY_PKG_人才派遣.sql:1399-1405 位置式三列一号域 (H03 修复: 原按 (atb910, baz001, baz002) 错序解构=三键列串插)
                val (baz001, baz002, atb910) = seq3("seq_tb91_atb910")
                // 源: V_ATB931 死选列(TB93 查无会抛=外层-1 面), ATB913 注释不填, UPDATE TC9W 注释不写
                jdbc.queryForObject(
                    "SELECT atb931 FROM tb93 WHERE atb930=(SELECT atb930 FROM tc90 WHERE atc900=?::numeric)",
                    String::class.java, nm(r9w["atc900"]))
                val atb911 = if (flag == "1") "31" else "32"
                jdbc.update(
                    """INSERT INTO tb91 (atb910, baz001, baz002, atb91z, atb912, atb911,
                       aae011, aae017, aae036, aae019, aae020, aae022)
                       VALUES (?::numeric, ?::numeric, ?::numeric, ?::numeric, '2', ?,
                       ?, ?, now(), ?, ?, ?)""",
                    atb910, baz001, baz002, nm(r9w["atc9w0"]), atb911,
                    aae011, aae017, aae019, aae020, aae022)
            }
            return fail(ok, null)
        } catch (e: Se) {
            return fail(err, e.msg)
        } catch (e: Exception) {
            return fail(err, "生成社保异动信息出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }
}

/** /proc 注册面 — 险种人员增减族 12 件 */
@Component
class TdInsSbZjProc(private val c: TdInsuranceStaffCases) : ProcHandler {
    override fun procName() = "PKG_保险人员增减.PRC_社保人员增减"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.run {
        shebaoZengjian(params["aaa030"]?.toString(), params["aae002"]?.toString(),
            params["flag"]?.toString(), params["aae011"]?.toString(), params["aaa020"]?.toString())
    }
}

@Component
class TdInsSbBzProc(private val c: TdInsuranceStaffCases) : ProcHandler {
    override fun procName() = "PKG_保险人员增减.PRC_社保报增员工"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.run {
        shebaoBaozeng(params["id"]?.toString(), params["aae002"]?.toString(),
            params["aaa030"]?.toString(), params["aaa020"]?.toString(), params["aae011"]?.toString())
    }
}

@Component
class TdInsSbZxbProc(private val c: TdInsuranceStaffCases) : ProcHandler {
    override fun procName() = "PKG_保险人员增减.PRC_社保新参保转续保"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.run {
        xinCanbaoZhuanXu(params["aae002"]?.toString())
    }
}

@Component
class TdInsSybZjProc(private val c: TdInsuranceStaffCases) : ProcHandler {
    override fun procName() = "PKG_保险人员增减.PRC_省医保人员增减"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.run {
        shengYibaoZengjian(params["aaa030"]?.toString(), params["aae002"]?.toString(),
            params["flag"]?.toString(), params["aae011"]?.toString(), params["aaa110"]?.toString())
    }
}

@Component
class TdInsSybBzProc(private val c: TdInsuranceStaffCases) : ProcHandler {
    override fun procName() = "PKG_保险人员增减.PRC_省医保报增员工"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.run {
        yibaoBaozeng("tc9w2", params["id"]?.toString(), params["aae002"]?.toString(),
            params["aaa030"]?.toString(), params["aae011"]?.toString(), sheng = true)
    }
}

@Component
class TdInsCybZjProc(private val c: TdInsuranceStaffCases) : ProcHandler {
    override fun procName() = "PKG_保险人员增减.PRC_市医保人员增减"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.run {
        shiYibaoZengjian(params["aaa030"]?.toString(), params["aae002"]?.toString(),
            params["flag"]?.toString(), params["aae011"]?.toString(), params["aaa110"]?.toString())
    }
}

@Component
class TdInsCybBzProc(private val c: TdInsuranceStaffCases) : ProcHandler {
    override fun procName() = "PKG_保险人员增减.PRC_市医保报增员工"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.run {
        yibaoBaozeng("tc9w1", params["id"]?.toString(), params["aae002"]?.toString(),
            params["aaa030"]?.toString(), params["aae011"]?.toString(), sheng = false)
    }
}

@Component
class TdInsGjjZjProc(private val c: TdInsuranceStaffCases) : ProcHandler {
    override fun procName() = "PKG_保险人员增减.PRC_公积金人员增减"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.run {
        gongjijinZengjian(params["aaa030"]?.toString(), params["aae002"]?.toString(),
            params["flag"]?.toString(), params["aae011"]?.toString(), params["aaa020"]?.toString())
    }
}

@Component
class TdInsGjjBzProc(private val c: TdInsuranceStaffCases) : ProcHandler {
    override fun procName() = "PKG_保险人员增减.PRC_公积金报增员工"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.run {
        gongjijinBaozeng(params["id"]?.toString(), params["aae002"]?.toString(),
            params["aaa030"]?.toString(), params["aaa020"]?.toString(), params["aae011"]?.toString())
    }
}

@Component
class TdInsSgsZjProc(private val c: TdInsuranceStaffCases) : ProcHandler {
    override fun procName() = "PKG_保险人员增减.PRC_省工伤人员增减"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.run {
        shengGongshangZengjian(params["aaa030"]?.toString(), params["aae002"]?.toString(),
            params["flag"]?.toString(), params["aae011"]?.toString(), params["aaa110"]?.toString())
    }
}

@Component
class TdInsAa97Proc(private val c: TdInsuranceStaffCases) : ProcHandler {
    override fun procName() = "PKG_RCPQ.PRC_GENARATE_AA97"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.run {
        genarateAa97(params["aae002"]?.toString(), params["aae011"]?.toString())
    }
}

@Component
class TdInsComTc9wProc(private val c: TdInsuranceStaffCases) : ProcHandler {
    override fun procName() = "PKG_人才派遣.PRC_COM_TC9W"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.run {
        comTc9w(params["atc9w0"]?.toString(), params["flag"]?.toString(),
            params["aae011"]?.toString(), params["aae017"]?.toString(),
            params["aae019"]?.toString(), params["aae020"]?.toString(), params["aae022"]?.toString())
    }
}

/**
 * 批C 乙二波 tdcaf「撤销过月」忠实报错腿(铁律 1 四证·2026-12-18):
 * PRC_医保过月撤销 在 .60 备份库不存在——①spec 304 行无声明 ②body 9424 行无定义
 * ③user_arguments 全包空(spec 从未编过·PACKAGE+BODY 双 INVALID) ④DbProcCall 直调实弹
 * PLS-00302(work/ddcp455/dbproccall_gycx_evidence.log)。
 * 旧栈同型请求=replay2.py 七律 #8(过程报错→写出器崩 500+系统错误弹窗, SYS_ERR_LOG+回滚),
 * 用户可见=系统错误弹窗, Oracle 实文只在服务端——本 handler 忠实「调用必败」语义, errMsg=
 * SYS_ERR_LOG 等价实文直出(文案比旧通用弹窗更具体=承载形变申报); 旧「撤销成功！」成功支
 * 在前端保留为不可达守卫(文案 verbatim)。接口文档 02-存储过程接口清单.md :21 虽列
 * 「IN atc9w0 OUT code/msg」但库中无体=文档与库背离, 按铁律 1 以库为准。
 */
@Component
class TdInsGycxProc : ProcHandler {
    override fun procName() = "PKG_保险人员增减.PRC_医保过月撤销"
    override fun handle(params: Map<String, Any?>): Map<String, Any?> = mapOf(
        "appCode" to -1,
        "errMsg" to ("ORA-06550: 第 1 行, 第 24 列: \nPLS-00302: 必须声明 'PRC_医保过月撤销' 组件\n" +
            "ORA-06550: 第 1 行, 第 7 列: \nPL/SQL: Statement ignored\n")) // 尾 \n=Oracle 实文组成部分(evidence log 逐字合)
}
