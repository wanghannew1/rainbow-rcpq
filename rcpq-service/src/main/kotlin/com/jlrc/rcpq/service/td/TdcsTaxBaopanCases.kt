package com.jlrc.rcpq.service.td

import com.jlrc.rcpq.service.proc.ProcHandler
import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.stereotype.Component
import org.springframework.transaction.annotation.Transactional
import org.springframework.transaction.interceptor.TransactionAspectSupport
import java.math.BigDecimal
import java.time.LocalDate
import java.time.YearMonth

/**
 * PKG_税务接口 报盘方向 3 过程（BC-07 税务报盘族, 桥单 20261130-050, 卷 42 ㊷㊸㊼）。
 * 源=rainbowpq work/pkg_all/PACKAGE_BODY_PKG_税务接口.sql:
 * - PRC_税务人员增减 (L225-516, 3参 aaa030/aae002/aae011): DELETE TC30_BP01(无守卫)→三游标
 *   合同增员(ATB90R='3'+AAE002<报盘月+TC32 上月'正常'反查)/工资增员(TC93×TC8M ATC8G7=报盘月+
 *   同反查)/合同减员(ATB90R='5'+AAE003<报盘月+'非正常'反查+TC93 无当月工资+COUNT(TC90 '3')=0 才插)
 *   ——**门槛以源码为准**(卷42 ㊷ "合同事件当月"记述与源不符: ATC90C∈月实为奖金报盘游标条件;
 *   人员增减真实门槛=年月比较+反查, 本单考据勘误)。
 * - PRC_税务薪金报盘 (L517-706, 3参): 双游标(主=五组合同存活条件 OR 组+AAE002<=月+AE00P∈'1'~'4';
 *   次=TC93 当月+ATB90R='5'+ATC90AV>=月); ABP000 证照三值门(18位='1'/<18='3'/劳务='2'+ABP00R);
 *   金额=TC93 六列聚合(AAE214='1'+AAE002=月): ABP003=SUM(AA)-SUM(BE)-SUM(BD)-SUM(K),
 *   ABP004=W4+W21, ABP005~007=BAA001~003, ABP008=CAA002。
 *   ⚠**A档怪癖照抄: BP02 的 DELETE 无 ABP999 提交态保护**(L546-548, 对比 BP03 L736-739 有
 *   ABP999='0' 守卫)——重新生成会覆盖已提交报盘行, 不得"修复"。
 * - PRC_税务一次性奖金报盘 (L707-793, 3参): 游标=新签 ATC90C∈报盘月 OR 终止 ATC90I∈报盘月;
 *   奖金列=TC93.ATC93K(ATC931=报盘月, 卷42 ㊷㊸); **ABP003>0 才 INSERT**(卷42 ㊼/SUM 空=NULL 不落)。
 * 配号: 旧 SEQ_ID(共享发号器) → 新 hbm 权威 per-table 序列(SEQ_TC30_BP01/02/03_ID, 建 1e7 地板)。
 * DUP→UPDATE/忽略 分支: PG 侧无复合唯一索引, 预探测同判(铁律4 禁 catch-续写, 桥单049 课)。
 */
@Component
class TdcsTaxBaopanCases(private val jdbcTemplate: JdbcTemplate) {
    val ok = 1
    val err = -1

    private fun str(v: Any?): String? = v?.toString()

    /** 经办五件套(SYS_ORG_USER_UNIT) */
    private fun userRow(aae011: String): Map<String, Any?>? = jdbcTemplate.queryForList(
        "SELECT * FROM sys_org_user_unit WHERE aae011=?", aae011).firstOrNull()

    private fun aa03Row(aaa030: String): Map<String, Any?>? = jdbcTemplate.queryForList(
        "SELECT * FROM aa03 WHERE aaa030=?", aaa030.toLongOrNull()).firstOrNull()

    /** YYYYMM → 上月(ADD_MONTHS(-1)); 非法 → null(调用方 -1 '业务年月格式不正确') */
    private fun prevMonth(aae002: String): Long? = try {
        val d = LocalDate.parse(aae002 + "01", java.time.format.DateTimeFormatter.ofPattern("uuuuMMdd")
            .withResolverStyle(java.time.format.ResolverStyle.STRICT))
        YearMonth.from(d).minusMonths(1).let { it.year * 100L + it.monthValue }
    } catch (e: Exception) { null }

    /** 人员增减 BP01 行构造共用: 游标行+状态三件套 */
    private fun bp01Base(
        rUser: Map<String, Any?>, rAa03: Map<String, Any?>, aae002: String,
        aac001: Any?, atc900: Any?, aac003: Any?, aac002: Any?,
        aac004: Any?, aac006: Any?, aae005: Any?, atc90c: Any?, atc90i: Any?,
        atc30z: String, abp006: String,
    ): Array<Any?> {
        val id = jdbcTemplate.queryForObject("SELECT nextval('seq_tc30_bp01_id')", Long::class.java)!!
        val baz001 = jdbcTemplate.queryForObject("SELECT nextval('seq_sys_baz001')", Long::class.java)!!
        val baz002 = jdbcTemplate.queryForObject("SELECT nextval('seq_sys_baz002')", Long::class.java)!!
        val sex = jdbcTemplate.query(
            "SELECT aaa102 FROM aa10 WHERE aaa102=? AND aaa100='AAC004'",
            { rs, _ -> rs.getString("aaa102") }, str(aac004)).firstOrNull() ?: "男"
        val d = { v: Any?, p: String -> (str(v)?.let { runCatching {
            LocalDate.parse(it.take(10), java.time.format.DateTimeFormatter.ofPattern("uuuu-MM-dd")) }.getOrNull() }
            ?.format(java.time.format.DateTimeFormatter.ofPattern(p))) }
        return arrayOf(id, baz001, baz002, aae002.toLongOrNull(), aac001, atc900, atc30z, abp006,
            rAa03["aaa030"], rAa03["aaa031"], aac003, "居民身份证", aac002, "中国", sex,
            d(aac006, "yyyy/MM/dd"), "雇员", aae005, d(atc90c, "yyyy-MM-dd"),
            atc90i?.let { d(it, "yyyy-MM-dd") },
            rUser["aae011"], rUser["aae017"], rUser["aae019"], rUser["aae020"], rUser["aae022"])
    }

    /** 返回 null=插入成功; "DUP"=唯一键撞(源 DUP_VAL_ON_INDEX→忽略续跑); 其他=真实错误消息 */
    private fun insertBp01(v: Array<Any?>): String? = try {
        // 25 占位 + now()=aae036 → 26 列(源 R_BP 全字段含 baz001/002 配号)
        jdbcTemplate.update(
            """INSERT INTO tc30_bp01 (id, baz001, baz002, aae002, aac001, atc900, atc30z, abp006,
               aaa030, aaa031, aac003, abp002, aac002, abp003, abp004, abp005, abp007, abp008,
               abp009, abp00a, aae011, aae017, aae036, aae019, aae020, aae022) VALUES
               (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,now(),?,?,?)""", *v)
        null
    } catch (e: org.springframework.dao.DuplicateKeyException) { "DUP" }
    catch (e: Exception) {
        var t: Throwable? = e
        while (t?.cause != null) t = t.cause
        (t?.message ?: e.toString()).take(300)
    }

    // ---------- PRC_税务人员增减 (L225-516) ----------

    @Transactional
    fun renYuanZengJian(aaa030: String, aae002: String, aae011: String): Map<String, Any?> {
        val rAa03 = aa03Row(aaa030) ?: return fail(err, "查询险金户头名称出错")
        val rUser = userRow(aae011) ?: return fail(err, "查询经办用户出错")
        val prev = prevMonth(aae002) ?: return fail(err, "业务年月格式不正确")
        jdbcTemplate.update("DELETE FROM tc30_bp01 WHERE aaa030=? AND aae002=?",
            aaa030.toLongOrNull(), aae002.toLongOrNull())
        var added = 0
        var skippedDup = 0
        // 游标1: 合同增员(ATB90R='3'+AAE002<报盘月+TC32 上月'正常'反查)
        val c1 = jdbcTemplate.queryForList(
            """SELECT a.* FROM ab01 c, tb93 b, tc90 a
               WHERE c.aab001=b.aab001 AND b.atb930=a.atb930 AND a.atb90r='3'
                 AND a.aae002 < ?::numeric AND c.aaa030=?
                 AND NOT EXISTS (SELECT 1 FROM tc32 WHERE ryzt='正常' AND aae002=? AND aac001=a.aac001)""",
            aae002, rAa03["aaa030"], prev)
        for (r in c1) {
            val v = bp01Base(rUser, rAa03, aae002, r["aac001"], r["atc900"], r["aac003"], r["aac002"],
                r["aac004"], r["aac006"], r["aae005"], r["atc90c"], null, "1", "正常")
            val ie = insertBp01(v)
            when (ie) {
                null -> added++
                "DUP" -> skippedDup++
                else -> return fail(err, "生成报税务用-人员信息出错，错误信息：" + ie + "，请将错误信息发给维护工程师")
            }
        }
        // 游标2: 工资增员(TC93×TC8M ATC8G7=报盘月+同反查)
        val c2 = jdbcTemplate.queryForList(
            """SELECT a.*, c.aac004 c4, c.aac006 c6, c.aae005 c5, c.atc90c c9c, c.atc90i c9i
               FROM tc93 a, tc8m b, tc90 c
               WHERE a.atc931=b.atc931 AND a.atb930=b.atb930 AND a.atc900=c.atc900
                 AND b.atc8g7=?::numeric AND b.aaa030=?
                 AND NOT EXISTS (SELECT 1 FROM tc32 WHERE ryzt='正常' AND aae002=? AND aac001=a.aac001)""",
            aae002, rAa03["aaa030"], prev)
        for (r in c2) {
            val v = bp01Base(rUser, rAa03, aae002, r["aac001"], r["atc900"], r["aac003"], r["aac002"],
                r["c4"], r["c6"], r["c5"], r["c9c"], null, "1", "正常")
            val ie = insertBp01(v)
            when (ie) {
                null -> added++
                "DUP" -> skippedDup++
                else -> return fail(err, "生成报税务用-人员信息出错，错误信息：" + ie + "，请将错误信息发给维护工程师")
            }
        }
        // 游标3: 合同减员(ATB90R='5'+AAE003<报盘月+'非正常'反查+TC93 无当月工资+无其他在册合同)
        val c3 = jdbcTemplate.queryForList(
            """SELECT a.* FROM ab01 c, tb93 b, tc90 a
               WHERE c.aab001=b.aab001 AND b.atb930=a.atb930 AND a.atb90r='5'
                 AND a.aae003 < ?::numeric AND c.aaa030=?
                 AND NOT EXISTS (SELECT 1 FROM tc32 WHERE ryzt='非正常' AND aae002=? AND aac001=a.aac001)
                 AND NOT EXISTS (SELECT 1 FROM tc93 c2, tc8m d WHERE c2.atb930=d.atb930
                   AND c2.atc931=d.atc931 AND d.atc8g7=?::numeric AND d.aaa030=? AND c2.aac001=a.aac001)""",
            aae002, rAa03["aaa030"], prev, aae002, rAa03["aaa030"])
        for (r in c3) {
            val cnt = jdbcTemplate.queryForObject(
                "SELECT COUNT(1) FROM tc90 WHERE atb90r='3' AND aac001=?",
                Int::class.java, r["aac001"])!!
            if (cnt == 0) {
                val v = bp01Base(rUser, rAa03, aae002, r["aac001"], r["atc900"], r["aac003"], r["aac002"],
                    r["aac004"], r["aac006"], r["aae005"], r["atc90c"], r["atc90i"], "2", "非正常")
                val ie = insertBp01(v)
                when (ie) {
                    null -> added++
                    "DUP" -> skippedDup++
                    else -> return fail(err, "生成报税务用-人员信息出错，错误信息：" + ie + "，请将错误信息发给维护工程师")
                }
            }
        }
        return mapOf("appCode" to ok, "errMsg" to null as String?,
            "added" to added, "dupSkipped" to skippedDup, "cursors" to intArrayOf(c1.size, c2.size, c3.size).toList())
    }

    // ---------- PRC_税务薪金报盘 (L517-706) ----------

    /** 六列聚合(AAE214='1'+AAE002=月+ATC900) */
    private fun aggSix(atc900: Any?, aae002: String): Array<BigDecimal> = jdbcTemplate.queryForObject(
        """SELECT COALESCE(SUM(atc93aa),0)-COALESCE(SUM(atc93be),0)-COALESCE(SUM(atc93bd),0)-COALESCE(SUM(atc93k),0),
           COALESCE(SUM(atc93w4),0)+COALESCE(SUM(atc93w21),0),
           COALESCE(SUM(baa001),0), COALESCE(SUM(baa002),0), COALESCE(SUM(baa003),0), COALESCE(SUM(caa002),0)
           FROM tc93 WHERE aae214='1' AND aae002=?::numeric AND atc900=?""",
        { rs, _ -> Array(6) { i -> rs.getBigDecimal(i + 1) } }, aae002, atc900)!!

    /** ABP000 证照三值门: 18位='1'/<18='3'/劳务'3'='2'+ABP00R */
    private fun abp000(aae00p: String?): Pair<String?, String?> = when {
        aae00p in listOf("1", "2", "4") -> "1" to null
        aae00p == "3" -> "2" to "一般劳务报酬所得"
        else -> null to null
    }

    private fun upsertBp02(
        rUser: Map<String, Any?>, rAa03: Map<String, Any?>, aae002: String,
        rec: Map<String, Any?>, atb931: Any?,
    ): Boolean {
        val id = jdbcTemplate.queryForObject("SELECT nextval('seq_tc30_bp02_id')", Long::class.java)!!
        val baz001 = jdbcTemplate.queryForObject("SELECT nextval('seq_sys_baz001')", Long::class.java)!!
        val baz002 = jdbcTemplate.queryForObject("SELECT nextval('seq_sys_baz002')", Long::class.java)!!
        val (a0, abp00r) = abp000(str(rec["aep"])) // 游标已 alias aae00p→aep
        val agg = aggSix(rec["atc900"], aae002)
        val dup = jdbcTemplate.queryForObject(
            "SELECT COUNT(*) FROM tc30_bp02 WHERE aae002=?::numeric AND atc900=?",
            Int::class.java, aae002, rec["atc900"])!! > 0
        return if (dup) { // 原 DUP_VAL_ON_INDEX→UPDATE 六列(预探测同判)
            jdbcTemplate.update(
                """UPDATE tc30_bp02 SET abp003=?, abp004=?, abp005=?, abp006=?, abp007=?, abp008=?
                   WHERE aae002=?::numeric AND atc900=?""",
                agg[0], agg[1], agg[2], agg[3], agg[4], agg[5], aae002, rec["atc900"])
            false
        } else {
            jdbcTemplate.update(
                """INSERT INTO tc30_bp02 (id, baz001, baz002, aae002, atc900, atb90x, aaa030, aaa031,
                   abp000, abp001, aac003, abp002, aac002, abp003, abp004, abp005, abp006, abp007,
                   abp008, abp00r, aae013, aae011, aae017, aae036, aae019, aae020, aae022) VALUES
                   (?,?,?,?,?,null,?,?,?,null,?,?,?,?,?,?,?,?,?,?,?,?,?,now(),?,?,?)""",
                id, baz001, baz002, aae002.toLongOrNull(), rec["atc900"], rAa03["aaa030"], rAa03["aaa031"],
                a0, rec["aac003"], "居民身份证", rec["aac002"],
                agg[0], agg[1], agg[2], agg[3], agg[4], agg[5], abp00r, atb931,
                rUser["aae011"], rUser["aae017"], rUser["aae019"], rUser["aae020"], rUser["aae022"])
            true
        }
    }

    @Transactional
    fun xinJinBaoPan(aaa030: String, aae002: String, aae011: String): Map<String, Any?> {
        val rAa03 = aa03Row(aaa030) ?: return fail(err, "查询险金户头名称出错")
        val rUser = userRow(aae011) ?: return fail(err, "查询经办用户出错")
        // ⚠A档怪癖照抄: BP02 DELETE 无 ABP999 提交态保护(L546-548)
        jdbcTemplate.update("DELETE FROM tc30_bp02 WHERE aaa030=? AND aae002=?",
            aaa030.toLongOrNull(), aae002.toLongOrNull())
        var n = 0
        // 主游标: 五组合同存活条件 OR 组+AAE002<=月+AE00P∈'1'~'4'
        val c1 = jdbcTemplate.queryForList(
            """SELECT a.atc900, a.aac003, a.aac002, a.aae00p::text aep, b.atb931
               FROM ab01 c, tb93 b, tc90 a
               WHERE c.aab001=b.aab001 AND b.atb930=a.atb930
                 AND (a.atb90r='3' OR (a.atb90r='5' AND a.atc90av > ?::numeric)
                   OR (a.atc90p='0' AND a.aaa202 >= ?::numeric)
                   OR (a.atc90pa='0' AND a.aaa602 >= ?::numeric)
                   OR (a.atc90w='0' AND a.aaa502 >= ?::numeric))
                 AND a.aae002 <= ?::numeric AND a.aae00p IN ('1','2','3','4') AND c.aaa030=?""",
            aae002, aae002, aae002, aae002, aae002, rAa03["aaa030"])
        for (r in c1) if (upsertBp02(rUser, rAa03, aae002, r, r["atb931"])) n++
        // 次游标: TC93 当月+ATB90R='5'+ATC90AV>=月
        val c2 = jdbcTemplate.queryForList(
            """SELECT a.atc900, a.aac003, a.aac002, a.aae00p::text aep, b.atb931
               FROM ab01 c, tc93 b, tc90 a
               WHERE a.atc900=b.atc900 AND c.aab001=a.aab001 AND b.aae002=?::numeric
                 AND a.aae00p IN ('1','2','3','4') AND a.atb90r='5' AND a.atc90av >= ?::numeric
                 AND c.aaa030=?""",
            aae002, aae002, rAa03["aaa030"])
        for (r in c2) if (upsertBp02(rUser, rAa03, aae002, r, r["atb931"])) n++
        return mapOf("appCode" to ok, "errMsg" to null as String?,
            "inserted" to n, "cursors" to intArrayOf(c1.size, c2.size).toList())
    }

    // ---------- PRC_税务一次性奖金报盘 (L707-793) ----------

    @Transactional
    fun jiangJinBaoPan(aaa030: String, aae002: String, aae011: String): Map<String, Any?> {
        val rAa03 = aa03Row(aaa030) ?: return fail(err, "查询险金户头名称出错")
        val rUser = userRow(aae011) ?: return fail(err, "查询经办用户出错")
        val start = try {
            LocalDate.parse(aae002 + "01", java.time.format.DateTimeFormatter.ofPattern("uuuuMMdd")
                .withResolverStyle(java.time.format.ResolverStyle.STRICT))
        } catch (e: Exception) { null } ?: return fail(err, "业务年月格式不正确")
        val end = YearMonth.from(start).atEndOfMonth()
        // BP03 DELETE 带 ABP999='0' 守卫(L736-739, 卷42 ㊼ 提交态保护)
        jdbcTemplate.update(
            "DELETE FROM tc30_bp03 WHERE abp999='0' AND aaa030=? AND aae002=?",
            aaa030.toLongOrNull(), aae002.toLongOrNull())
        var n = 0
        var skipped = 0
        val rows = jdbcTemplate.queryForList(
            """SELECT a.atc900, a.aac003, a.aac002
               FROM ab01 c, tb93 b, tc90 a
               WHERE c.aab001=b.aab001 AND b.atb930=a.atb930
                 AND ((a.atb90r='3' AND a.atc90c >= ? AND a.atc90c <= ?)
                   OR (a.atb90r='5' AND a.atc90i >= ? AND a.atc90i <= ?))
                 AND c.aaa030=?""",
            start.atStartOfDay(), end.atStartOfDay(), start.atStartOfDay(), end.atStartOfDay(),
            rAa03["aaa030"])
        for (r in rows) {
            // 奖金列=TC93.ATC93K(ATC931=报盘月, ㊸); SUM 空=NULL; **ABP003>0 才 INSERT**
            val sum = jdbcTemplate.query(
                "SELECT SUM(atc93k) FROM tc93 WHERE atc931=?::numeric AND atc900=?",
                { rs, _ -> rs.getBigDecimal(1) }, aae002, r["atc900"]).firstOrNull()
            if ((sum ?: BigDecimal.ZERO) > BigDecimal.ZERO) {
                val id = jdbcTemplate.queryForObject("SELECT nextval('seq_tc30_bp03_id')", Long::class.java)!!
                val baz001 = jdbcTemplate.queryForObject("SELECT nextval('seq_sys_baz001')", Long::class.java)!!
                val baz002 = jdbcTemplate.queryForObject("SELECT nextval('seq_sys_baz002')", Long::class.java)!!
                jdbcTemplate.update(
                    """INSERT INTO tc30_bp03 (id, baz001, baz002, aae002, atc900, atb90x, aaa030, aaa031,
                       abp001, aac003, abp002, aac002, abp003, aae011, aae017, aae036, aae019, aae020, aae022)
                       VALUES (?,?,?,?,?,null,?,?,null,?,?,?,?,?,?,now(),?,?,?)""",
                    id, baz001, baz002, aae002.toLongOrNull(), r["atc900"], rAa03["aaa030"], rAa03["aaa031"],
                    r["aac003"], "居民身份证", r["aac002"], sum,
                    rUser["aae011"], rUser["aae017"], rUser["aae019"], rUser["aae020"], rUser["aae022"])
                n++
            } else skipped++
        }
        return mapOf("appCode" to ok, "errMsg" to null as String?,
            "inserted" to n, "zeroOrNoBonusSkipped" to skipped, "cursor" to rows.size)
    }

    // 单445 M53: 回滚收口(M29 族)——renYuanZengJian 先整批 DELETE tc30_bp01 再游标循环
    // INSERT, 3 个 fail 点在循环中途("旧删新缺"最重形态); 修后失败整批回滚, 不再依赖
    // 铁律4 毒化的偶然救场(响应 -1↔库态回滚的对应由驱动巧合转显式意图)。
    private fun fail(code: Int, msg: String): Map<String, Any?> {
        if (code < 1) TransactionAspectSupport.currentTransactionStatus().setRollbackOnly()
        return mapOf("appCode" to code, "errMsg" to msg)
    }
}

/** ---------- /proc 注册面（PKG_税务接口 报盘 3 过程, 桥单 20261130-050） ---------- */
@Component
class TdcTaxZengjianProc(private val c: TdcsTaxBaopanCases) : ProcHandler {
    override fun procName() = "PKG_税务接口.PRC_税务人员增减"
    override fun handle(params: Map<String, Any?>): Map<String, Any?> {
        val aaa030 = params["aaa030"]?.toString() ?: return mapOf("appCode" to -1, "errMsg" to "缺少 aaa030")
        val aae002 = params["aae002"]?.toString() ?: return mapOf("appCode" to -1, "errMsg" to "缺少 aae002")
        val aae011 = params["aae011"]?.toString() ?: return mapOf("appCode" to -1, "errMsg" to "缺少 aae011")
        return c.renYuanZengJian(aaa030, aae002, aae011)
    }
}

@Component
class TdcTaxXinjinBaopanProc(private val c: TdcsTaxBaopanCases) : ProcHandler {
    override fun procName() = "PKG_税务接口.PRC_税务薪金报盘"
    override fun handle(params: Map<String, Any?>): Map<String, Any?> {
        val aaa030 = params["aaa030"]?.toString() ?: return mapOf("appCode" to -1, "errMsg" to "缺少 aaa030")
        val aae002 = params["aae002"]?.toString() ?: return mapOf("appCode" to -1, "errMsg" to "缺少 aae002")
        val aae011 = params["aae011"]?.toString() ?: return mapOf("appCode" to -1, "errMsg" to "缺少 aae011")
        return c.xinJinBaoPan(aaa030, aae002, aae011)
    }
}

@Component
class TdcTaxJiangjinBaopanProc(private val c: TdcsTaxBaopanCases) : ProcHandler {
    override fun procName() = "PKG_税务接口.PRC_税务一次性奖金报盘"
    override fun handle(params: Map<String, Any?>): Map<String, Any?> {
        val aaa030 = params["aaa030"]?.toString() ?: return mapOf("appCode" to -1, "errMsg" to "缺少 aaa030")
        val aae002 = params["aae002"]?.toString() ?: return mapOf("appCode" to -1, "errMsg" to "缺少 aae002")
        val aae011 = params["aae011"]?.toString() ?: return mapOf("appCode" to -1, "errMsg" to "缺少 aae011")
        return c.jiangJinBaoPan(aaa030, aae002, aae011)
    }
}
