package com.jlrc.rcpq.service.td

import com.jlrc.rcpq.service.proc.ProcHandler
import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.stereotype.Component
import org.springframework.transaction.annotation.Transactional
import org.springframework.transaction.interceptor.TransactionAspectSupport
import java.math.BigDecimal
import java.time.format.DateTimeFormatter

/**
 * PKG_税务接口 回盘方向 4 对 8 过程（BC-08 个税回盘族, 桥单 20261130-049, 卷 40 ㉝㉞㉟㊱）。
 * 源=rainbowpq work/pkg_all/PACKAGE_BODY_PKG_税务接口.sql:
 * - 薪金所得回盘校验/提交   (L795-1050, 1参): TC30_BP → TC30 八列(ATC301~305/30H/30I/306 恒 0)
 * - 新个税回盘校验/提交     (L1058-1337, 1参): TC30_BP04 → TC30 九列(30E/F/G+307~30C)
 * - 实际纳税回盘校验/提交   (L1338-1577, 1参): TC31_BP → TC31(门=ATC93BG<>0 OR ATC311=60000;
 *   **门不过=静默不落库但行标 '1'** — 数据包双分支实证; ABP006>0 时 Z2=SUM(TC93.ATC93AD))
 * - 税务员工导入校验/提交   (L3-224, **2参** ace100+aae011, 卷40 ㊱): TC32_BP → AC01 过程内造新人
 *   (SEQ_AC01_AAC001/SEQ_SYS_BAZ001/002 配号)+TC32(RYZT=ABP005, DUP→UPDATE)
 * 行为面: 失败消息只写行上 ACE10B、HTTP 层 appCode=1 照常成功(卷40 ㉝); 校验聚合 rows/pass/reject。
 * DUP→UPDATE 分支按复合键预探测同判(原 DUP_VAL_ON_INDEX 语义; PG 毒化事务禁 catch-续写=铁律4;
 * PG 侧 TC30/TC31/TC32 无复合唯一索引, 预探测即 Oracle 侧唯一现实 DUP 面)。
 */
@Component
class TdcTaxHuipanCases(
    private val jdbcTemplate: JdbcTemplate,
    private val hzCases: TdcImpHzCases,
) {
    val ok = 1
    val err = -1

    private class RuleException(val msg: String) : Exception(msg)

    /**
     * Oracle TO_DATE('yyyy-mm-dd') 宽松度对齐(修单 051 任务3, 20261130 实测):
     * '2099-01-15'/'2099/01/15'(斜分隔)/'20990115'(紧凑无分隔)/'2099-1-5'(单位数) 均解析通过;
     * 月/日越界('2099-99-99'/'2099-02-30')报错(STRICT 日界, SMART 会把 02-30 收敛到月末=真偏差)。
     */
    private fun parseDateLoose(s: String?): java.time.LocalDate {
        val v = (s ?: "").trim()
        for (p in listOf("uuuu-M-d", "uuuu/M/d", "uuuuMMdd")) {
            try {
                return java.time.LocalDate.parse(v, DateTimeFormatter.ofPattern(p).withResolverStyle(java.time.format.ResolverStyle.STRICT))
            } catch (e: Exception) { /* 试下一形态 */ }
        }
        throw java.time.format.DateTimeParseException("ORA-01861/01847: 日期格式或日值越界", v, 0)
    }

    private fun clean(v: String?): String? =
        v?.replace("\r", "")?.replace("\n", "")?.replace("\t", "")?.replace("x", "X")?.replace(" ", "")

    /** Oracle TO_NUMBER 等价: NULL/'' → null(不报错), 非数值 → 行级报错 */
    private fun toNum(v: String?, label: String): BigDecimal? {
        val s = v?.trim()
        if (s.isNullOrEmpty()) return null
        return s.toBigDecimalOrNull() ?: throw RuleException("${label}格式不正确|")
    }

    /** NVL(varchar, 0) 数值面拆口径(475/L47④): null/'' → 0(旧 :1537/:1539 NVL 只兜 NULL);
     *  垃圾串→TO_NUMBER ORA-01722 同态(旧 :1537 NVL 不兜垃圾→:1574-1576 OTHERS 整批 -1),
     *  原吞 0 与同文件 toNum :53-57 忠实先例双口径已修(提交循环由 catch 统一归 OTHERS 文案) */
    private fun num0(v: String?): BigDecimal {
        val s = v?.trim()
        if (s.isNullOrEmpty()) return BigDecimal.ZERO
        return s.toBigDecimalOrNull() ?: throw RuleException("ORA-01722: 无效的数字值")
    }

    private fun ym(d: java.time.LocalDate): Long = d.year * 100L + d.monthValue

    /** 单元行(AB01 险金户头) — 查无即行级 '查询险金户头出错|' */
    private fun ab01Head(aab001: Any?): Pair<Any?, String?> {
        val r = jdbcTemplate.query(
            "SELECT aaa030, aaa031 FROM ab01 WHERE aab001=?",
            { rs, _ -> Pair(rs.getObject("aaa030"), rs.getString("aaa031")) }, aab001).firstOrNull()
            ?: throw RuleException("查询险金户头出错|")
        return r
    }

    // ---------- 薪金所得回盘校验/提交 (L795-1056) ----------

    @Transactional
    fun xinjinCheck(ace100: String): Map<String, Any?> {
        val ace = ace100.toLongOrNull() ?: return fail(err, "正常工资薪金所得校验失败，错误信息：批次号非数值，请将错误信息发给维护工程师")
        val rows = jdbcTemplate.queryForList(
            "SELECT * FROM tc30_bp WHERE (ace10a IS NULL OR ace10a='2') AND ace100=?", ace)
        var pass = 0
        var reject = 0
        for (rec in rows) {
            val id = (rec["id"] as Number).toLong()
            var nOk = "3"
            var msg: String? = null
            try {
                val aac002 = clean(rec["aac002"] as String?)
                val aac003 = clean(rec["aac003"] as String?)
                val parsed = hzCases.parseAac002(aac002 ?: "")
                if ((parsed[0] as Int) != 1) { nOk = "2"; msg = (msg ?: "") + "公民身份证号码不合法|"; throw RuleException("") }
                val id18 = parsed[3] as String?
                // 人合同匹配: 先审核态单行, 非(恰一行)→MAX(ATC900), 查无→行拒(原双层 SELECT INTO)
                var tc90: Map<String, Any?>? = jdbcTemplate.queryForList(
                    "SELECT * FROM tc90 WHERE atb90r='3' AND aac002=? AND aac003=?", id18, aac003)
                    .takeIf { it.size == 1 }?.firstOrNull()
                if (tc90 == null) {
                    tc90 = jdbcTemplate.queryForList(
                        "SELECT * FROM tc90 WHERE atc900=(SELECT max(atc900) FROM tc90 WHERE aac002=? AND aac003=?)",
                        id18, aac003).firstOrNull()
                    if (tc90 == null) { nOk = "2"; msg = (msg ?: "") + "不存在该人员的有效合同信息|"; throw RuleException("") }
                }
                val abp003 = rec["abp003"] as String?
                val d = if (abp003 != null) {
                    try { parseDateLoose(abp003) }
                    catch (e: Exception) { nOk = "2"; msg = (msg ?: "") + "所得期间起格式不正确|"; throw RuleException("") }
                } else {
                    nOk = "2"; msg = (msg ?: "") + "所得期间起不能为空，请填写年月日|"; throw RuleException("")
                }
                toNum(rec["abp00b"] as String?, "累计子女教育")
                toNum(rec["abp00c"] as String?, "累计住房贷款利息")
                toNum(rec["abp00d"] as String?, "累计住房租金")
                toNum(rec["abp00e"] as String?, "累计赡养老人")
                toNum(rec["abp00f"] as String?, "累计继续教育")
                toNum(rec["abp00n"] as String?, "减除费用")
                toNum(rec["abp00o"] as String?, "已扣缴税额")
                toNum(rec["abp00q"] as String?, "累计3岁以下婴幼儿照护")
                toNum(rec["abp00r"] as String?, "累计个人养老金")
                val head = ab01Head(tc90["aab001"])
                jdbcTemplate.update(
                    "UPDATE tc30_bp SET ace10a=?, atc900=?, aaa030=?, aaa031=?, aae002=? WHERE id=?",
                    nOk, (tc90["atc900"] as Number).toLong(), head.first, head.second, ym(d), id)
                pass++
            } catch (e: RuleException) {
                jdbcTemplate.update("UPDATE tc30_bp SET ace10a=?, ace10b=? WHERE id=?", nOk, msg, id)
                reject++
            }
        }
        return mapOf("appCode" to ok, "errMsg" to null as String?,
            "rows" to rows.size, "pass" to pass, "reject" to reject)
    }

    @Transactional
    fun xinjinCommit(ace100: String): Map<String, Any?> {
        val ace = ace100.toLongOrNull() ?: return fail(err, "正常工资薪金所得提交失败，错误信息：批次号非数值，请将错误信息发给维护工程师")
        val rows = jdbcTemplate.queryForList(
            "SELECT * FROM tc30_bp WHERE ace10a='3' AND ace100=?", ace)
        var committed = 0
        for (rec in rows) { // 原过程循环体无行级 EXCEPTION — 任一行错即整批 OTHERS → -1
            val tc90 = jdbcTemplate.queryForList("SELECT * FROM tc90 WHERE atc900=?",
                (rec["atc900"] as Number).toLong()).firstOrNull()
                ?: throw IllegalStateException("ORA-01403: no data found (TC90 ATC900=${rec["atc900"]})")
            val atc300 = jdbcTemplate.queryForObject("SELECT nextval('seq_tc30_atc300')", Long::class.java)!!
            val atb931 = jdbcTemplate.query("SELECT atb931 FROM tb93 WHERE atb930=?",
                { rs, _ -> rs.getString("atb931") }, tc90["atb930"]).firstOrNull()
                ?: throw IllegalStateException("ORA-01403: no data found (TB93 ATB930=${tc90["atb930"]})")
            val aae001 = rec["aae002"]
            val vals = listOf(
                atc300, tc90["aac001"], tc90["atc900"], tc90["aac002"], tc90["aac003"],
                tc90["aab001"], tc90["aab004"], tc90["atb930"], atb931,
                rec["aaa030"], rec["aaa031"], aae001,
                toNum(rec["abp00b"] as String?, "累计子女教育"),
                toNum(rec["abp00c"] as String?, "累计住房贷款利息"),
                toNum(rec["abp00d"] as String?, "累计住房租金"),
                toNum(rec["abp00e"] as String?, "累计赡养老人"),
                toNum(rec["abp00f"] as String?, "累计继续教育"),
                toNum(rec["abp00q"] as String?, "累计3岁以下婴幼儿照护"),
                toNum(rec["abp00r"] as String?, "累计个人养老金"),
                BigDecimal.ZERO)
            // 原 DUP_VAL_ON_INDEX→UPDATE 八列: PG 毒化事务禁 catch-续写(铁律4), 改预探测同判
            val dup = jdbcTemplate.queryForObject(
                "SELECT COUNT(*) FROM tc30 WHERE aae001=? AND atc900=?", Int::class.java, aae001, tc90["atc900"])!! > 0
            if (dup) {
                jdbcTemplate.update(
                    """UPDATE tc30 SET atc301=?, atc302=?, atc303=?, atc304=?, atc305=?, atc306=?, atc30h=?, atc30i=?
                       WHERE aae001=? AND atc900=?""",
                    vals[12], vals[13], vals[14], vals[15], vals[16], vals[17], vals[18], vals[19], aae001, tc90["atc900"])
            } else {
                jdbcTemplate.update(
                    """INSERT INTO tc30 (atc300, aac001, atc900, aac002, aac003, aab001, aab004, atb930, atb931,
                       aaa030, aaa031, aae001, atc301, atc302, atc303, atc304, atc305, atc30h, atc30i, atc306)
                       VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""", *vals.toTypedArray())
            }
            jdbcTemplate.update("UPDATE tc30_bp SET ace10a='1' WHERE id=?", (rec["id"] as Number).toLong())
            committed++
        }
        return mapOf("appCode" to ok, "errMsg" to null as String?, "committed" to committed)
    }

    // ---------- 新个税回盘校验/提交 (L1058-1337) ----------

    @Transactional
    fun xingeshuiCheck(ace100: String): Map<String, Any?> {
        val ace = ace100.toLongOrNull() ?: return fail(err, "新个税回盘校验失败，错误信息：批次号非数值，请将错误信息发给维护工程师")
        val rows = jdbcTemplate.queryForList(
            "SELECT * FROM tc30_bp04 WHERE (ace10a IS NULL OR ace10a='2') AND ace100=?", ace)
        var pass = 0
        var reject = 0
        for (rec in rows) {
            val id = (rec["id"] as Number).toLong()
            var nOk = "3"
            var msg: String? = null
            try {
                val aac002 = clean(rec["aac002"] as String?)
                val aac003 = clean(rec["aac003"] as String?)
                val parsed = hzCases.parseAac002(aac002 ?: "")
                if ((parsed[0] as Int) != 1) { nOk = "2"; msg = (msg ?: "") + "公民身份证号码不合法|"; throw RuleException("") }
                val id18 = parsed[3] as String?
                // 仅 MAX(ATC900) 匹配(审核态分支源码被注释, 忠实)
                val tc90 = jdbcTemplate.queryForList(
                    "SELECT * FROM tc90 WHERE atc900=(SELECT max(atc900) FROM tc90 WHERE aac002=? AND aac003=?)",
                    id18, aac003).firstOrNull()
                if (tc90 == null) { nOk = "2"; msg = (msg ?: "") + "不存在该人员的有效合同信息|"; throw RuleException("") }
                val abp003 = rec["abp003"] as String?
                val d = try { parseDateLoose(abp003) }
                catch (e: Exception) { nOk = "2"; msg = (msg ?: "") + "所得期间起格式不正确|"; throw RuleException("") }
                toNum(rec["abp00h"] as String?, "累计收入额")
                toNum(rec["abp00i"] as String?, "累计减除费用")
                toNum(rec["abp00j"] as String?, "累计专项扣除")
                toNum(rec["abp00r"] as String?, "累计应纳税所得额")
                toNum(rec["abp00u"] as String?, "累计应纳税额")
                toNum(rec["abp00v"] as String?, "累计减免税额")
                toNum(rec["abp00w"] as String?, "累计应扣缴税额")
                toNum(rec["abp00x"] as String?, "累计已预缴税额")
                toNum(rec["abp00y"] as String?, "累计应补(退)税额")
                val head = ab01Head(tc90["aab001"])
                jdbcTemplate.update(
                    "UPDATE tc30_bp04 SET atc900=?, aaa030=?, aaa031=?, ace10a=?, aae002=? WHERE id=?",
                    (tc90["atc900"] as Number).toLong(), head.first, head.second, nOk, ym(d), id)
                pass++
            } catch (e: RuleException) {
                jdbcTemplate.update("UPDATE tc30_bp04 SET ace10a=?, ace10b=? WHERE id=?", nOk, msg, id)
                reject++
            }
        }
        return mapOf("appCode" to ok, "errMsg" to null as String?,
            "rows" to rows.size, "pass" to pass, "reject" to reject)
    }

    @Transactional
    fun xingeshuiCommit(ace100: String): Map<String, Any?> {
        val ace = ace100.toLongOrNull() ?: return fail(err, "新个税回盘提交失败，错误信息：批次号非数值，请将错误信息发给维护工程师")
        val rows = jdbcTemplate.queryForList(
            "SELECT * FROM tc30_bp04 WHERE ace10a='3' AND ace100=?", ace)
        var committed = 0
        for (rec in rows) {
            val tc90 = jdbcTemplate.queryForList("SELECT * FROM tc90 WHERE atc900=?",
                (rec["atc900"] as Number).toLong()).firstOrNull()
                ?: throw IllegalStateException("ORA-01403: no data found (TC90 ATC900=${rec["atc900"]})")
            val atc300 = jdbcTemplate.queryForObject("SELECT nextval('seq_tc30_atc300')", Long::class.java)!!
            val atb931 = jdbcTemplate.query("SELECT atb931 FROM tb93 WHERE atb930=?",
                { rs, _ -> rs.getString("atb931") }, tc90["atb930"]).firstOrNull()
                ?: throw IllegalStateException("ORA-01403: no data found (TB93 ATB930=${tc90["atb930"]})")
            val aae001 = rec["aae002"]
            val vals = listOf(
                atc300, tc90["aac001"], tc90["atc900"], tc90["aac002"], tc90["aac003"],
                tc90["aab001"], tc90["aab004"], tc90["atb930"], atb931,
                rec["aaa030"], rec["aaa031"], aae001,
                toNum(rec["abp00h"] as String?, "累计收入额"),
                toNum(rec["abp00i"] as String?, "累计减除费用"),
                toNum(rec["abp00j"] as String?, "累计专项扣除"),
                toNum(rec["abp00r"] as String?, "累计应纳税所得额"),
                toNum(rec["abp00u"] as String?, "累计应纳税额"),
                toNum(rec["abp00v"] as String?, "累计减免税额"),
                toNum(rec["abp00w"] as String?, "累计应扣缴税额"),
                toNum(rec["abp00x"] as String?, "累计已预缴税额"),
                toNum(rec["abp00y"] as String?, "累计应补(退)税额"))
            val dup = jdbcTemplate.queryForObject(
                "SELECT COUNT(*) FROM tc30 WHERE aae001=? AND atc900=?", Int::class.java, aae001, tc90["atc900"])!! > 0
            if (dup) {
                jdbcTemplate.update(
                    """UPDATE tc30 SET atc307=?, atc308=?, atc309=?, atc30a=?, atc30b=?, atc30c=?,
                       atc30e=?, atc30f=?, atc30g=? WHERE aae001=? AND atc900=?""",
                    vals[15], vals[16], vals[17], vals[18], vals[19], vals[20], vals[12], vals[13], vals[14],
                    aae001, tc90["atc900"])
            } else {
                jdbcTemplate.update(
                    """INSERT INTO tc30 (atc300, aac001, atc900, aac002, aac003, aab001, aab004, atb930, atb931,
                       aaa030, aaa031, aae001, atc30e, atc30f, atc30g, atc307, atc308, atc309, atc30a, atc30b, atc30c)
                       VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""", *vals.toTypedArray())
            }
            jdbcTemplate.update("UPDATE tc30_bp04 SET ace10a='1' WHERE id=?", (rec["id"] as Number).toLong())
            committed++
        }
        return mapOf("appCode" to ok, "errMsg" to null as String?, "committed" to committed)
    }

    // ---------- 实际纳税回盘校验/提交 (L1338-1577) ----------

    @Transactional
    fun shijinashuiCheck(ace100: String): Map<String, Any?> {
        val ace = ace100.toLongOrNull() ?: return fail(err, "实际纳税回盘校验失败，错误信息：批次号非数值，请将错误信息发给维护工程师")
        val rows = jdbcTemplate.queryForList(
            "SELECT * FROM tc31_bp WHERE (ace10a IS NULL OR ace10a='2') AND ace100=?", ace)
        var pass = 0
        var reject = 0
        for (rec in rows) {
            val id = (rec["id"] as Number).toLong()
            var nOk = "3"
            var msg: String? = null
            try {
                val aac002 = clean(rec["aac002"] as String?)
                val aac003 = clean(rec["aac003"] as String?)
                val parsed = hzCases.parseAac002(aac002 ?: "")
                if ((parsed[0] as Int) != 1) { nOk = "2"; msg = (msg ?: "") + "公民身份证号码不合法|"; throw RuleException("") }
                val id18 = parsed[3] as String?
                // AC01 姓名+身份证双条件匹配, 查无/多行即拒(L1396-1407)
                val ac01 = jdbcTemplate.queryForList(
                    "SELECT * FROM ac01 WHERE aac003=? AND aac002=?", aac003, id18)
                    .takeIf { it.size == 1 }?.firstOrNull()
                if (ac01 == null) {
                    nOk = "2"; msg = (msg ?: "") + "根据身份证号码和姓名未匹配到基本信息|"; throw RuleException("")
                }
                val abp003 = rec["abp003"] as String?
                val d = try { parseDateLoose(abp003) }
                catch (e: Exception) { nOk = "2"; msg = (msg ?: "") + "所得期间起格式不正确|"; throw RuleException("") }
                toNum(rec["abp00h"] as String?, "累计收入额")
                toNum(rec["abp00i"] as String?, "累计减除费用")
                toNum(rec["abp00j"] as String?, "累计专项扣除")
                toNum(rec["abp00r"] as String?, "累计应纳税所得额")
                toNum(rec["abp00u"] as String?, "累计应纳税额")
                toNum(rec["abp00v"] as String?, "累计减免税额")
                toNum(rec["abp00w"] as String?, "累计应扣缴税额")
                toNum(rec["abp00x"] as String?, "累计已预缴税额")
                toNum(rec["abp00y"] as String?, "累计应补(退)税额")
                // BP 行自带 AAA030/031 直通 + AAC002 写回 18 位规范化(L1489-1495)
                jdbcTemplate.update(
                    "UPDATE tc31_bp SET aaa030=?, aaa031=?, aac002=?, ace10a=?, aae002=? WHERE id=?",
                    rec["aaa030"], rec["aaa031"], id18, nOk, ym(d), id)
                pass++
            } catch (e: RuleException) {
                jdbcTemplate.update("UPDATE tc31_bp SET ace10a=?, ace10b=? WHERE id=?", nOk, msg, id)
                reject++
            }
        }
        return mapOf("appCode" to ok, "errMsg" to null as String?,
            "rows" to rows.size, "pass" to pass, "reject" to reject)
    }

    @Transactional
    fun shijinashuiCommit(ace100: String): Map<String, Any?> {
        val ace = ace100.toLongOrNull() ?: return fail(err, "实际纳税回盘提交失败，错误信息：批次号非数值，请将错误信息发给维护工程师")
        val rows = jdbcTemplate.queryForList(
            "SELECT * FROM tc31_bp WHERE ace10a='3' AND ace100=?", ace)
        var committed = 0
        for (rec in rows) { // 循环体无行级 EXCEPTION — 任一行错即整批 OTHERS -1(旧过程循环内无 COMMIT·净效果等义)
            try {
                val ac01 = jdbcTemplate.queryForList(
                    "SELECT * FROM ac01 WHERE aac003=? AND aac002=?", rec["aac003"], rec["aac002"]).firstOrNull()
                    ?: throw IllegalStateException("ORA-01403: no data found (AC01 ${rec["aac002"]})")
                val atc310 = jdbcTemplate.queryForObject("SELECT nextval('seq_tc31_atc310')::text", String::class.java)!!
                val z1 = num0(rec["abp00y"] as String?) // NVL(ABP00Y,0)
                var z2 = BigDecimal.ZERO
                var bg = BigDecimal.ZERO
                if (num0(rec["abp006"] as String?) > BigDecimal.ZERO) { // NVL(ABP006,0)>0
                    z2 = jdbcTemplate.queryForObject(
                        "SELECT COALESCE(SUM(atc93ad),0) FROM tc93 WHERE aae214='1' AND aae002=? AND aac001=?",
                        BigDecimal::class.java, rec["aae002"], ac01["aac001"])!!
                    bg = z1.subtract(z2)
                }
                // 门: ATC93BG<>0 OR ATC311=60000 才落库; 门不过=静默不落库(数据包双分支实证)
                // 475/L47④: ATC311/ATC312 裸 TO_NUMBER NULL 传播(旧 :1534/:1536 直赋无 NVL), 去 ?: ZERO;
                // 旧 IF `ATC93BG<>0 OR ATC311=60000` 对 NULL 三值=不进(NEW 侧 null 短路同态)
                val atc311 = toNum(rec["abp00j"] as String?, "累计专项扣除")
                if (bg.compareTo(BigDecimal.ZERO) != 0 ||
                    (atc311 != null && atc311.compareTo(BigDecimal(60000)) == 0)) {
                    val vals = listOf(atc310, rec["aae002"], rec["aaa030"], rec["aaa031"],
                        ac01["aac001"], ac01["aac003"], ac01["aac002"], atc311,
                        toNum(rec["abp00r"] as String?, "累计应纳税所得额"), z1, "1", z2, bg)
                    // 原 DUP→UPDATE 六列: 预探测同判(铁律4)
                    val dup = jdbcTemplate.queryForObject(
                        "SELECT COUNT(*) FROM tc31 WHERE aae002=? AND aac001=?",
                        Int::class.java, rec["aae002"], ac01["aac001"])!! > 0
                    if (dup) {
                        jdbcTemplate.update(
                            """UPDATE tc31 SET atc311=?, atc312=?, atc31z_1=?, atc31z_2=?, atc93bg=?, aae036=now()
                               WHERE aae002=? AND aac001=?""",
                            vals[7], vals[8], vals[9], vals[11], vals[12], rec["aae002"], ac01["aac001"])
                    } else {
                        jdbcTemplate.update(
                            """INSERT INTO tc31 (atc310, aae002, aaa030, aaa031, aac001, aac003, aac002,
                               atc311, atc312, atc31z_1, aae100, atc31z_2, atc93bg)
                               VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)""", *vals.toTypedArray())
                    }
                }
                jdbcTemplate.update("UPDATE tc31_bp SET ace10a='1' WHERE id=?", (rec["id"] as Number).toLong())
                committed++
            } catch (e: RuleException) {
                // 475/L47④: 循环内数值转换(num0/toNum)垃圾串旧端同归 TO_NUMBER ORA-01722→过程级
                // OTHERS 整批 -1 中止(:1574-1576 文案模板 verbatim·SQLERRM 槽=ORA-01722 规范文;
                // 循环内 RuleException 全源皆数值转换族·固定文案=忠实; fail 回滚全事务=旧无行内 COMMIT 同态,
                // 顺修同文件 toNum 在提交循环无行级 catch 原 500 裸栈面)
                return fail(err, "实际纳税回盘提交失败，错误信息：ORA-01722: 无效的数字值，请将错误信息发给维护工程师")
            }
        }
        return mapOf("appCode" to ok, "errMsg" to null as String?, "committed" to committed)
    }

    // ---------- 税务员工导入校验/提交 (L3-224, 2参) ----------

    private fun userRow(aae011: String): Map<String, Any?>? = jdbcTemplate.queryForList(
        "SELECT * FROM sys_org_user_unit WHERE aae011=?", aae011).firstOrNull()

    @Transactional
    fun yuangongCheck(ace100: String, aae011: String): Map<String, Any?> {
        val ace = ace100.toLongOrNull() ?: return fail(err, "批量导入税务校验出错，错误信息：批次号非数值，请将错误信息发给维护工程师")
        val user = userRow(aae011) ?: return fail(err, "为查询到经办人信息") // 原文案忠实(含'为'字)
        val rows = jdbcTemplate.queryForList(
            "SELECT * FROM tc32_bp WHERE (ace10a IS NULL OR ace10a IN ('0','2','3','4')) AND ace100=?", ace)
        var pass = 0
        var reject = 0
        for (rec in rows) {
            val id = (rec["id"] as Number).toLong()
            var nOk = "3"
            var msg: String? = null
            try {
                val aac002 = clean(rec["aac002"] as String?)
                val aac003 = clean(rec["aac003"] as String?)
                val parsed = hzCases.parseAac002(aac002 ?: "")
                if ((parsed[0] as Int) != 1) { nOk = "2"; msg = (msg ?: "") + "公民身份证号码不合法|"; throw RuleException("") }
                val id18 = parsed[3] as String?
                // 基本信息存在性: 恰一行→重名核对; 多行→存在多条; 查无→可新造
                val ac01s = jdbcTemplate.query(
                    "SELECT aac001, aac003 FROM ac01 WHERE aac002=?",
                    { rs, _ -> Pair(rs.getLong("aac001"), rs.getString("aac003")) }, id18)
                if (ac01s.size > 1) { nOk = "2"; msg = (msg ?: "") + "存在多条基本信息|"; throw RuleException("") }
                if (ac01s.size == 1 && aac003 != ac01s[0].second) {
                    nOk = "2"
                    msg = (msg ?: "") + "该身份证号码已登记基本信息，姓名为【" + ac01s[0].second + "】|"
                    throw RuleException("")
                }
                jdbcTemplate.update("UPDATE tc32_bp SET ace10a=?, ace10b=? WHERE id=?", nOk, msg, id)
                pass++
            } catch (e: RuleException) {
                jdbcTemplate.update("UPDATE tc32_bp SET ace10a=?, ace10b=? WHERE id=?", nOk, msg, id)
                reject++
            }
        }
        return mapOf("appCode" to ok, "errMsg" to null as String?,
            "rows" to rows.size, "pass" to pass, "reject" to reject)
    }

    @Transactional
    fun yuangongCommit(ace100: String, aae011: String): Map<String, Any?> {
        val ace = ace100.toLongOrNull() ?: return fail(err, "税务员工信息提交出错，错误信息：批次号非数值，请将错误信息发给维护工程师")
        val user = userRow(aae011)
            ?: return fail(err, "查询经办人信息出错，错误信息：经办人不存在，请将错误信息发给维护工程师")
        yuangongCheck(ace100, aae011) // 原过程提交前重跑校验(PRM_CODE 覆写后循环照常)
        val rows = jdbcTemplate.queryForList(
            "SELECT * FROM tc32_bp WHERE ace10a IN ('3','4') AND ace100=? ORDER BY id", ace)
        var committed = 0
        for (rec in rows) {
            val id = (rec["id"] as Number).toLong()
            var nOk = "1"
            var msg: String? = null
            try {
                // 基本信息匹配(原 REC.* 原值匹配, 异常一律视为无)
                val ac01 = try {
                    jdbcTemplate.queryForList(
                        "SELECT * FROM ac01 WHERE aac003=? AND aac002=?", rec["aac003"], rec["aac002"]).single()
                } catch (e: Exception) { null }
                var aac001: Long?
                var aac002 = rec["aac002"] as String?
                var aac003 = rec["aac003"] as String?
                if (ac01 == null || ac01["aac001"] == null) { // 过程内造新人(L153-188)
                    aac001 = jdbcTemplate.queryForObject("SELECT nextval('seq_ac01_aac001')", Long::class.java)!!
                    val baz001 = jdbcTemplate.queryForObject("SELECT nextval('seq_sys_baz001')", Long::class.java)!!
                    val baz002 = jdbcTemplate.queryForObject("SELECT nextval('seq_sys_baz002')", Long::class.java)!!
                    val parsed = hzCases.parseAac002((rec["aac002"] as String?) ?: "")
                    if ((parsed[0] as Int) != 1) { nOk = "2"; msg = (msg ?: "") + "身份证格式不正确|"; throw RuleException("") }
                    aac002 = parsed[3] as String?
                    val aac006 = (parsed[2] as String?)?.let { java.sql.Date.valueOf(it) }
                    try {
                        jdbcTemplate.update(
                            """INSERT INTO ac01 (aac001, baz001, baz002, aac002, aac003, aac004, aac006,
                               aae011, aae019, aae017, aae020, aae022, aae036)
                               VALUES (?,?,?,?,?,?,?,?,?,?,?,?,now())""",
                            aac001, baz001, baz002, aac002, aac003, parsed[1] as String?, aac006,
                            user["aae011"], user["aae019"], user["aae017"], user["aae020"], user["aae022"])
                    } catch (e: Exception) {
                        return fail(err, "新增个人基本信息出错，错误信息：" + (e.message ?: "") + "，请将错误信息发给维护工程师")
                    }
                } else {
                    aac001 = (ac01["aac001"] as Number).toLong()
                }
                val atc320 = jdbcTemplate.queryForObject("SELECT nextval('seq_tc32_atc320')", Long::class.java)!!
                // 原 DUP_VAL_ON_INDEX→UPDATE RYZT: 预探测同判(铁律4); 其余异常→行级 '记录信息出错'
                val dup32 = jdbcTemplate.queryForObject(
                    "SELECT COUNT(*) FROM tc32 WHERE aae002=? AND aac003=? AND aac002=?",
                    Int::class.java, rec["aae002"], aac003, aac002)!! > 0
                if (dup32) {
                    jdbcTemplate.update(
                        "UPDATE tc32 SET ryzt=? WHERE aae002=? AND aac003=? AND aac002=?",
                        rec["abp005"], rec["aae002"], aac003, aac002)
                } else try {
                    jdbcTemplate.update(
                        "INSERT INTO tc32 (atc320, aae002, aac001, aac002, aac003, ryzt) VALUES (?,?,?,?,?,?)",
                        atc320, rec["aae002"], aac001, aac002, aac003, rec["abp005"])
                } catch (e: Exception) {
                    nOk = "2"; msg = (msg ?: "") + "记录信息出错" + (e.message ?: ""); throw RuleException("")
                }
                jdbcTemplate.update("UPDATE tc32_bp SET ace10a=? WHERE id=?", nOk, id)
                committed++
            } catch (e: RuleException) {
                jdbcTemplate.update("UPDATE tc32_bp SET ace10a=?, ace10b=? WHERE id=?", nOk, msg, id)
            }
        }
        return mapOf("appCode" to ok, "errMsg" to null as String?, "committed" to committed)
    }

    // 单445 M53: 回滚收口(M29 族)——税务员工信息提交逐行循环新户 INSERT ac01, fail 点在
    // 前若干行 INSERT 之后(毒化收窄面); 修后失败显式整批回滚, 半程面不再依赖毒化偶然性
    // (SAVEPOINT 解毒若日后引入亦不复活)。
    private fun fail(code: Int, msg: String): Map<String, Any?> {
        if (code < 1) TransactionAspectSupport.currentTransactionStatus().setRollbackOnly()
        return mapOf("appCode" to code, "errMsg" to msg)
    }
}

/** ---------- /proc 注册面（PKG_税务接口 回盘 4 对 8 过程, 桥单 20261130-049） ---------- */
@Component
class TdcTaxXinjinCheckProc(private val c: TdcTaxHuipanCases) : ProcHandler {
    override fun procName() = "PKG_税务接口.PRC_薪金所得回盘校验"
    override fun handle(params: Map<String, Any?>): Map<String, Any?> {
        val ace100 = params["ace100"]?.toString() ?: return mapOf("appCode" to -1, "errMsg" to "缺少 ace100")
        return c.xinjinCheck(ace100)
    }
}

@Component
class TdcTaxXinjinCommitProc(private val c: TdcTaxHuipanCases) : ProcHandler {
    override fun procName() = "PKG_税务接口.PRC_薪金所得回盘提交"
    override fun handle(params: Map<String, Any?>): Map<String, Any?> {
        val ace100 = params["ace100"]?.toString() ?: return mapOf("appCode" to -1, "errMsg" to "缺少 ace100")
        return c.xinjinCommit(ace100)
    }
}

@Component
class TdcTaxXingeshuiCheckProc(private val c: TdcTaxHuipanCases) : ProcHandler {
    override fun procName() = "PKG_税务接口.PRC_新个税回盘校验"
    override fun handle(params: Map<String, Any?>): Map<String, Any?> {
        val ace100 = params["ace100"]?.toString() ?: return mapOf("appCode" to -1, "errMsg" to "缺少 ace100")
        return c.xingeshuiCheck(ace100)
    }
}

@Component
class TdcTaxXingeshuiCommitProc(private val c: TdcTaxHuipanCases) : ProcHandler {
    override fun procName() = "PKG_税务接口.PRC_新个税回盘提交"
    override fun handle(params: Map<String, Any?>): Map<String, Any?> {
        val ace100 = params["ace100"]?.toString() ?: return mapOf("appCode" to -1, "errMsg" to "缺少 ace100")
        return c.xingeshuiCommit(ace100)
    }
}

@Component
class TdcTaxShijinashuiCheckProc(private val c: TdcTaxHuipanCases) : ProcHandler {
    override fun procName() = "PKG_税务接口.PRC_实际纳税回盘校验"
    override fun handle(params: Map<String, Any?>): Map<String, Any?> {
        val ace100 = params["ace100"]?.toString() ?: return mapOf("appCode" to -1, "errMsg" to "缺少 ace100")
        return c.shijinashuiCheck(ace100)
    }
}

@Component
class TdcTaxShijinashuiCommitProc(private val c: TdcTaxHuipanCases) : ProcHandler {
    override fun procName() = "PKG_税务接口.PRC_实际纳税回盘提交"
    override fun handle(params: Map<String, Any?>): Map<String, Any?> {
        val ace100 = params["ace100"]?.toString() ?: return mapOf("appCode" to -1, "errMsg" to "缺少 ace100")
        return c.shijinashuiCommit(ace100)
    }
}

@Component
class TdcTaxYuangongCheckProc(private val c: TdcTaxHuipanCases) : ProcHandler {
    override fun procName() = "PKG_税务接口.PRC_税务员工导入校验"
    override fun handle(params: Map<String, Any?>): Map<String, Any?> {
        val ace100 = params["ace100"]?.toString() ?: return mapOf("appCode" to -1, "errMsg" to "缺少 ace100")
        val aae011 = params["aae011"]?.toString() ?: return mapOf("appCode" to -1, "errMsg" to "缺少 aae011")
        return c.yuangongCheck(ace100, aae011)
    }
}

@Component
class TdcTaxYuangongCommitProc(private val c: TdcTaxHuipanCases) : ProcHandler {
    override fun procName() = "PKG_税务接口.PRC_税务员工导入提交"
    override fun handle(params: Map<String, Any?>): Map<String, Any?> {
        val ace100 = params["ace100"]?.toString() ?: return mapOf("appCode" to -1, "errMsg" to "缺少 ace100")
        val aae011 = params["aae011"]?.toString() ?: return mapOf("appCode" to -1, "errMsg" to "缺少 aae011")
        return c.yuangongCommit(ace100, aae011)
    }
}
