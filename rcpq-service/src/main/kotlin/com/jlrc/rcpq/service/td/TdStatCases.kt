package com.jlrc.rcpq.service.td

import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.stereotype.Component
import org.springframework.transaction.annotation.Transactional
import com.jlrc.rcpq.service.proc.ProcHandler
import org.springframework.transaction.interceptor.TransactionAspectSupport
import java.math.BigDecimal
import java.math.RoundingMode

/**
 * 桥单 20261201-067 B6-6 统计报表族 13 件移植.
 *
 * 源: PKG_RCPQ_TJ (7 collection FUN + PRC_WARM_SUGGESTION),
 *     PKG_统计报表 (4 PRC), PKG_职介_月报 (PRC_职介_月报).
 * 同数据复算制 (060 同款): 旧侧 golden=work/bc67_old.txt (scripts/db/SupStatOld.java,
 * 2099 隔离带夹具, SNAP1/SNAP2 delta).
 * F_GET_AAA103 内联化 (055 题二处置): a103() = aa10 查名, 任意异常→NULL, PG 不补建.
 * 忠实必错面 (卷41 在案):
 *  - PRC_终止劳务派遣服务统计表 TJID 恒 NULL → INSERT 必 ORA-01400 (golden 钉死文案, 不修复).
 *  - PRC_职介_月报 坏用户→-1 '参数错误...'; 有效用户→外层 WHEN OTHERS 内 IS_OPEN 二次
 *    抛 ORA-01403 逃逸 (动态视图 V_CC20YB/V_CB21YB/V_CC22YB 两侧均缺) → /proc 面为未捕获异常.
 */
@Component
class TdStatCases(private val jdbc: JdbcTemplate) {

    companion object {
        /** 顶层单位 PARENTID = 45 个 '0' */
        const val ROOT45 = "000000000000000000000000000000000000000000000"
        /** TJID 必错面 (rcpq_test 实测 SQLERRM 原样, A 档 golden 钉死) */
        const val TJID_ORA_FACE =
            "统计出错，原因为：ORA-01400: 无法将 NULL 插入 (\"RCPQ_TEST\".\"TJ0Z1\".\"TJID\")"
    }

    private class Se(val m: String) : RuntimeException(m)

    private fun err(v: Int = -1) = v

    private fun fail(code: Int, msg: String?): Map<String, Any?> {
        if (code < 1) TransactionAspectSupport.currentTransactionStatus().setRollbackOnly()
        return mapOf("appCode" to code, "errMsg" to msg)
    }

    private fun okEnv(): Map<String, Any?> = mapOf("appCode" to 1, "errMsg" to null)

    private fun rowsEnv(rows: List<Map<String, Any?>>): Map<String, Any?> =
        mapOf("appCode" to 1, "errMsg" to null as String?, "rows" to rows)

    private fun s(v: Any?): String? = v?.toString()
    private fun n(v: Any?): BigDecimal =
        v as? BigDecimal ?: (v?.toString()?.trim()?.toBigDecimalOrNull() ?: BigDecimal.ZERO)

    private fun nvl0(v: Any?): BigDecimal = if (v == null || v.toString().isBlank()) BigDecimal.ZERO else n(v)

    /** Oracle NUMBER→VARCHAR2 隐式渲染: 去尾零无科学计数 */
    private fun num2str(v: Any?): String? {
        if (v == null) return null
        val d = n(v)
        return if (d.stripTrailingZeros().scale() < 0)
            d.stripTrailingZeros().setScale(0).toPlainString()
        else d.stripTrailingZeros().toPlainString()
    }

    /** F.F_GET_AAA103 内联: aa10 查名, 任意异常(查无/多行/断言)→NULL (场内 L615-632 原样) */
    private fun a103(aaa100: String, aaa102: String?): String? {
        if (aaa102 == null) return null
        return try {
            jdbc.queryForList("SELECT aaa103 FROM aa10 WHERE aaa100=? AND aaa102=?", aaa100, aaa102)
                .firstOrNull()?.get("aaa103")?.toString()
        } catch (e: Exception) {
            null
        }
    }

    /** SYS_GUID 等价: 32 位大写十六进制 */
    private fun guid(): String = java.util.UUID.randomUUID().toString().replace("-", "").uppercase()

    /** PG sysdate */
    private fun nowTs(): java.sql.Timestamp = java.sql.Timestamp(System.currentTimeMillis())

    /** PG 日期字符串 (yyyy-MM-dd) */
    private fun d(v: String): java.sql.Date = java.sql.Date.valueOf(v)

    private fun em1(e: Exception): String {
        var d: Throwable = e
        while (d.cause != null && d.cause !== d) d = d.cause!!
        return (d.message ?: d.javaClass.simpleName).split("\n")[0]
    }

    /** Oracle MONTHS_BETWEEN PG 仿式 (年月差 + 日差/31) — 供 SQL 拼接 */
    private val monthsBetweenPg = """((date_part('year',{D1})-date_part('year',{D2}))*12
         + (date_part('month',{D1})-date_part('month',{D2}))
         + (date_part('day',{D1})-date_part('day',{D2}))/31.0)"""

    private fun mb(d1: String, d2: String): String = monthsBetweenPg.replace("{D1}", d1).replace("{D2}", d2)

    /** TO_DATE('yyyyMM'|'yyyy-mm') 6 位年月宽松解析 → LocalDate(月初); 不合法→null */
    private fun parseYm(v: String?): java.time.LocalDate? {
        if (v == null) return null
        val dg = v.filter { it.isDigit() }
        if (dg.length != 6) return null
        val mm = dg.substring(4, 6).toIntOrNull() ?: return null
        if (mm !in 1..12) return null
        return java.time.LocalDate.of(dg.substring(0, 4).toInt(), mm, 1)
    }

    /** ROUND(MONTHS_BETWEEN(d1,d2)/12,0) SQL 片段 (前台工作量 1年/2年分类; date_part→numeric cast) */
    private fun roundYears(d1: String, d2: String): String =
        "round(cast(${mb(d1, d2)}/12 as numeric), 0)"

    // ============================================================
    // PRC_GET_CNT (内嵌; PKG_RCPQ_TJ L4-70 原样; 年平均人数统计内部调用)
    // 返回 Triple(count BigDecimal?, code Int, msg String?) — count 在 code=1 时为 CEIL 值
    // ============================================================
    private fun getCnt(atb930List: String?, beg: String?, end: String?): Triple<BigDecimal?, Int, String?> {
        try {
            val d1 = parseYm(beg) ?: throw Se("ORA-01861: 文字与格式字符串不匹配")
            val d2 = parseYm(end) ?: throw Se("ORA-01861: 文字与格式字符串不匹配")
            val nMonths = java.time.Period.between(d1, d2).let {
                BigDecimal((it.years * 12 + it.months)).add(BigDecimal.ONE)
            }
            // REGEXP_SUBSTR('[^,]+') 分词: 跳过空段
            val cells = atb930List?.split(',')?.filter { it.isNotBlank() } ?: emptyList()
            var nCnt = BigDecimal.ZERO
            var loop = BigDecimal(n(beg).toBigInteger())
            val endNum = n(end)
            while (loop <= endNum) {
                val ym = loop.toBigInteger().toString() // yyyyMM
                if (ym.length != 6) throw Se("ORA-01861: 文字与格式字符串不匹配")
                val dBegin = java.sql.Date.valueOf(java.time.LocalDate.of(
                    ym.substring(0, 4).toInt(), ym.substring(4, 6).toInt(), 1))
                val dEnd = java.sql.Date.valueOf(java.time.LocalDate.of(
                    ym.substring(0, 4).toInt(), ym.substring(4, 6).toInt(), 1)
                    .plusMonths(1).minusDays(1))
                for (cell in cells) {
                    val row = jdbc.queryForMap(
                        """SELECT SUM(CASE
                             WHEN atb90r='3' AND aae100='1' AND atc90c <= ? THEN 1
                             WHEN atb90r='3' AND aae100='1' AND atc90c >= ? AND atc90c < (?::date + interval '1 day') THEN 1
                             WHEN atb90r='5' AND aae100='0' AND atc90i >= ? THEN 1
                             ELSE 0 END) sm
                           FROM tc90 WHERE atb930=?::numeric""",
                        dBegin, dBegin, dEnd, dBegin, cell.toBigDecimalOrNull()
                            ?: throw Se("ORA-01722: 无效数字"))
                    nCnt = nCnt.add(nvl0(row["sm"]))
                }
                loop = loop.add(BigDecimal.ONE)
            }
            return Triple(nCnt.divide(nMonths, 0, RoundingMode.CEILING), 1, null)
        } catch (e: Se) {
            return Triple(null, -1, "计算平均人数出错${e.m}")
        } catch (e: Exception) {
            return Triple(null, -1, "计算平均人数出错${em1(e)}")
        }
    }

    // ============================================================
    // FUN_工资表 (PKG_RCPQ_TJ L72-170)
    // 怪癖: ATC900:=ITEM.ATC930 (复制粘贴错忠实); VALUE1/VALUE2 赋值被注释恒 NULL;
    //       TYP 全 VARCHAR2 主键列 ← NUMBER 隐转换; VALUE12=F_GET_AAA103('BBB002',BBB002)
    // ============================================================
    fun funGzb(atb930: String?, aae002: String?): Map<String, Any?> {
        val rows = ArrayList<Map<String, Any?>>()
        val items = jdbc.queryForList(
            """SELECT tc93.atc930, tc93.atc900, tc93.aab001, tc93.atb900, tc93.atb930,
                      tc93.atc931, tc93.atc932, tc93.aac003, tc93.aac002,
                      coalesce(tc93.atc93aa,0)+coalesce(tc93.atc93k,0) value2,
                      tc93.atc93s value8, tc93.atc93d value9, tc93.atc93c value10,
                      tc93.bbb001 value11, tc93.bbb002
                 FROM tc93
                WHERE tc93.atc93g='1' AND tc93.atb930=?::numeric AND tc93.atc931=?::numeric""",
            atb930, aae002)
        for (item in items) {
            val sums = jdbc.queryForList(
                """SELECT SUM(CASE WHEN atc9en='3' THEN baa001 ELSE 0 END) s3,
                          SUM(CASE WHEN atc9en='3' THEN baa002 ELSE 0 END) s5,
                          SUM(CASE WHEN atc9en='3' THEN baa003 ELSE 0 END) s4,
                          SUM(CASE WHEN atc9en='3' THEN caa002 ELSE 0 END) s6,
                          SUM(CASE WHEN atc9en<>'3' THEN coalesce(baa001,0)+coalesce(baa002,0)
                                 +coalesce(baa003,0)+coalesce(caa002,0) ELSE 0 END) s7
                     FROM ac10 WHERE atc900=?::numeric AND atc9t4='3' AND atc930=?::numeric""",
                item["atc900"], item["atc930"])
            val sm = sums.firstOrNull() ?: emptyMap<String, Any?>()
            rows.add(mapOf(
                "atc930" to num2str(item["atc930"]),
                "atc900" to num2str(item["atc930"]), // 源: ATC900 := ITEM.ATC930 (照抄)
                "aab001" to num2str(item["aab001"]),
                "atb900" to num2str(item["atb900"]),
                "atb930" to num2str(item["atb930"]),
                "atc931" to num2str(item["atc931"]),
                "atc932" to num2str(item["atc932"]),
                "aac003" to item["aac003"]?.toString(),
                "aac002" to item["aac002"]?.toString(),
                "value1" to null,  // 源: 赋值整块注释 → 恒 NULL
                "value2" to null,  // 源: 赋值整块注释 → 恒 NULL
                "value3" to sm["s3"] as? BigDecimal,
                "value5" to sm["s5"] as? BigDecimal,
                "value4" to sm["s4"] as? BigDecimal,
                "value6" to sm["s6"] as? BigDecimal,
                "value7" to sm["s7"] as? BigDecimal,
                "value8" to item["value8"] as? BigDecimal,
                "value9" to item["value9"] as? BigDecimal,
                "value10" to item["value10"] as? BigDecimal,
                "value11" to item["value11"]?.toString(),
                "value12" to a103("BBB002", item["bbb002"]?.toString())))
        }
        return rowsEnv(rows)
    }

    // ============================================================
    // FUN_员工年收入统计表 (L172-234)
    // 怪癖: PRM_AAE002='beg;end' 分号切; 无分号→INSTR=0→BEG 被吃成 NULL→空结果;
    //       VALUE4/5/6 为 VARCHAR2 (数字隐转字符串)
    // ============================================================
    fun funNsr(aab001: String?, prm: String?): Map<String, Any?> {
        val idx = prm?.indexOf(';') // INSTR
        val beg = if (prm == null) null else if (idx == null || idx < 0) null else prm.substring(0, idx)
        val end = if (prm == null) null else if (idx == null || idx < 0) prm else prm.substring(idx + 1)
        val rows = ArrayList<Map<String, Any?>>()
        val items = jdbc.queryForList(
            """SELECT tc93.atc900, tc93.aac002, tc93.aac003,
                      SUM(coalesce(tc93.atc93aa,0)+coalesce(tc93.atc93k,0)) money,
                      COUNT(DISTINCT tc93.atc931) cnt
                 FROM tc93, tc90
                WHERE tc93.atc900=tc90.atc900 AND tc93.atc93g='1'
                  AND tc93.atc931 >= ?::numeric AND tc93.atc931 <= ?::numeric
                  AND tc90.aab001=?::numeric
                  AND (tc90.aae003 IS NULL OR (tc90.aae003 IS NOT NULL AND tc90.aae003 >= ?::numeric))
                GROUP BY tc93.atc900, tc93.aac002, tc93.aac003""",
            beg, end, aab001, end)
        for (item in items) {
            val gwf = nvl0(jdbc.queryForList(
                """SELECT SUM(atc941) sm FROM tc94 WHERE aaa902 LIKE '高温%'
                     AND atc930 IN (SELECT atc930 FROM tc93 WHERE atc93g='1'
                       AND atc931 >= ?::numeric AND atc931 <= ?::numeric AND atc900=?::numeric)""",
                beg, end, item["atc900"]).firstOrNull()?.get("sm"))
            val money = n(item["money"])
            val cnt = nvl0(item["cnt"])
            val v6: BigDecimal = if (cnt.compareTo(BigDecimal.ZERO) == 0) BigDecimal.ZERO
                else money.divide(cnt, 2, RoundingMode.HALF_UP)
            rows.add(mapOf(
                "atc900" to num2str(item["atc900"]),
                "aac003" to item["aac003"]?.toString(),
                "aac002" to item["aac002"]?.toString(),
                "value4" to num2str(money.subtract(gwf)),
                "value5" to num2str(cnt),
                "value6" to num2str(v6),
                "value35" to null))
        }
        return rowsEnv(rows)
    }

    // ============================================================
    // FUN_管理费分项明细汇总 (L236-412)
    // 怪癖: 无异常处理器 (SQL 错→裸抛); 12 月循环 + 合计行 SEQ='合计'
    // ============================================================
    fun funGlfflhz(prm: String?): Map<String, Any?> {
        val rows = ArrayList<Map<String, Any?>>()
        var n1 = BigDecimal.ZERO; var n2 = BigDecimal.ZERO; var n3 = BigDecimal.ZERO
        var n4 = BigDecimal.ZERO; var n5 = BigDecimal.ZERO; var n6 = BigDecimal.ZERO
        var n7 = BigDecimal.ZERO; var n8 = BigDecimal.ZERO; var n9 = BigDecimal.ZERO
        var n10 = BigDecimal.ZERO; var n11 = BigDecimal.ZERO; var n12 = BigDecimal.ZERO
        var n13 = BigDecimal.ZERO; var n14 = BigDecimal.ZERO
        for (i in 1..12) {
            val mm = "%02d".format(i)
            val ym = (prm ?: "") + mm
            val q1 = jdbc.queryForMap(
                """SELECT coalesce(SUM(tc93.atb90a),0) v FROM tc93, tb90
                    WHERE tc93.atb900=tb90.atb900 AND tc93.atc93g='1'
                      AND tb90.atb904='01' AND tc93.atc931=?::numeric""", ym)
            val q2 = jdbc.queryForMap(
                """SELECT coalesce(SUM(tc93.atb90a),0) v FROM tc93, tb90
                    WHERE tc93.atb900=tb90.atb900 AND tc93.atc93g='1'
                      AND tb90.atb904='02' AND tc93.atc931=?::numeric""", ym)
            val v1 = nvl0(q1["v"]); val v2 = nvl0(q2["v"])
            fun tc9lSum(cat: String): BigDecimal = nvl0(jdbc.queryForList(
                "SELECT SUM(atc9l4) v FROM tc9l WHERE to_char(atc9l3,'YYYYMM')=? AND atc9l2=?", ym, cat)
                .firstOrNull()?.get("v"))
            val v3 = tc9lSum("01"); val v4 = tc9lSum("02"); val v5 = tc9lSum("03")
            val v6 = tc9lSum("04"); val v7 = tc9lSum("05"); val v8 = tc9lSum("06")
            val v9 = tc9lSum("07"); val v10 = tc9lSum("08"); val v11 = tc9lSum("09")
            val v12 = tc9lSum("10")
            val v13 = v1.add(v2).add(v3).add(v4).add(v5).add(v6).add(v7).add(v8).add(v9).add(v10).add(v11).add(v12)
            val v14 = nvl0(jdbc.queryForList(
                "SELECT SUM(atb90z) v FROM tc93 WHERE atc93g='1' AND atc931=?::numeric", ym)
                .firstOrNull()?.get("v"))
            rows.add(linkedMapOf(
                "seq" to "${i}月", "value1" to v1, "value2" to v2, "value3" to v3, "value4" to v4,
                "value5" to v5, "value6" to v6, "value7" to v7, "value8" to v8, "value9" to v9,
                "value10" to v10, "value11" to v11, "value12" to v12, "value13" to v13, "value14" to v14))
            n1 = n1.add(v1); n2 = n2.add(v2); n3 = n3.add(v3); n4 = n4.add(v4)
            n5 = n5.add(v5); n6 = n6.add(v6); n7 = n7.add(v7); n8 = n8.add(v8)
            n9 = n9.add(v9); n10 = n10.add(v10); n11 = n11.add(v11); n12 = n12.add(v12)
            n13 = n13.add(v13); n14 = n14.add(v14)
        }
        rows.add(linkedMapOf(
            "seq" to "合计", "value1" to n1, "value2" to n2, "value3" to n3, "value4" to n4,
            "value5" to n5, "value6" to n6, "value7" to n7, "value8" to n8, "value9" to n9,
            "value10" to n10, "value11" to n11, "value12" to n12, "value13" to n13, "value14" to n14))
        return rowsEnv(rows)
    }

    // ============================================================
    // FUN_往来款分类统计 (L413-585)
    // 怪癖: IF PRM_AAB001 <> 'null' 字面比较 (NULL→ELSE 分支);
    //       ELSE 支 AAA103 字典查无→裸抛 ORA-01403; INSTR<0 死去重 (恒假);
    //       主键列 VARCHAR2 ← NUMBER 隐转
    // ============================================================
    fun funWlkfltj(beg: String?, end: String?, aab001: String?): Map<String, Any?> {
        val rows = ArrayList<Map<String, Any?>>()
        if (aab001 != null && aab001 != "null") {
            // 分支1: 某一级单位下按结算单元
            val recs = jdbc.queryForList(
                """SELECT tc93.atb930,
                          coalesce(SUM(atc93aa),0) value1,
                          coalesce(SUM(atc9p3),0) value3,
                          coalesce(SUM(tc93.atb90z),0) value4
                     FROM tc93
                    WHERE tc93.atc93g='1'
                      AND tc93.aae002 >= ?::numeric AND tc93.aae002 <= ?::numeric
                      AND tc93.aab001=?::numeric
                    GROUP BY tc93.atb930""", beg, end, aab001)
            for (rec in recs) {
                val sums = jdbc.queryForList(
                    """SELECT SUM(coalesce(ac10.bba001,0)+coalesce(ac10.baa001,0)) s2,
                              SUM(coalesce(ac10.bba002,0)+coalesce(ac10.baa002,0)) s5,
                              SUM(coalesce(ac10.bba003,0)+coalesce(ac10.baa003,0)) s6,
                              coalesce(SUM(ac10.bba004),0) s7,
                              coalesce(SUM(ac10.bba005),0) s8,
                              SUM(coalesce(ac10.caa001,0)+coalesce(ac10.caa002,0)) s9
                         FROM ac10, tc93
                        WHERE ac10.atc930=tc93.atc930 AND tc93.atc93g='1'
                          AND tc93.aae002 >= ?::numeric AND tc93.aae002 <= ?::numeric
                          AND tc93.atb930=?::numeric""", beg, end, rec["atb930"]).firstOrNull()
                // V_AB01_TB90_TB93 PG 缺 → 内联同连接 (乘数语义原样; atb931 供 AAB004 粘贴位)
                val ab = jdbc.queryForList(
                    """SELECT ab01.aab001, ab01.aab00a, tb93.atb931, tb90.atb904
                         FROM ab01, tb90, tb93
                        WHERE ab01.aab001=tb90.aab001 AND tb90.atb900=tb93.atb900
                          AND tb93.atb930=?::numeric""", rec["atb930"])
                val r = when (ab.size) {
                    0 -> return rowsEnv(emptyList()) // SELECT INTO 查无 → SQL 面=空结果
                    1 -> ab[0]
                    else -> throw Se("ORA-01422: 实际返回的行数超出请求的行数")
                }
                rows.add(mapOf(
                    "aab001" to num2str(r["aab001"]),
                    "aab00a" to r["aab00a"]?.toString(),
                    "aab004" to r["atb931"]?.toString(), // 源: ATB931→R_AB01.AAB004 (复制粘贴错忠实, golden 钉死)
                    "value1" to rec["value1"] as? BigDecimal,
                    "value2" to (sums?.get("s2") as? BigDecimal),
                    "value5" to (sums?.get("s5") as? BigDecimal),
                    "value6" to (sums?.get("s6") as? BigDecimal),
                    "value7" to (sums?.get("s7") as? BigDecimal),
                    "value8" to (sums?.get("s8") as? BigDecimal),
                    "value9" to (sums?.get("s9") as? BigDecimal),
                    "value3" to rec["value3"] as? BigDecimal,
                    "value4" to rec["value4"] as? BigDecimal,
                    "atb904" to a103("ATB904", r["atb904"]?.toString()),
                    "aae002_beg" to beg,
                    "aae002_end" to end))
            }
        } else {
            // 分支2: 全单位 (PRM='null' 字面或 NULL)
            val recs = jdbc.queryForList(
                """SELECT tc93.aab001,
                          coalesce(SUM(atc93aa),0) value1,
                          coalesce(SUM(atc9p3),0) value3,
                          coalesce(SUM(tc93.atb90z),0) value4
                     FROM tc93
                    WHERE tc93.atc93g='1'
                      AND tc93.aae002 >= ?::numeric AND tc93.aae002 <= ?::numeric
                    GROUP BY tc93.aab001""", beg, end)
            // 384 对比实测: 旧 TYP_人员统计表_VAR 过程级单实例, ATB904 首行置值后全局陈值
            // 贯穿全部输出行(467 行恒 '派遣' 实锚) — 声明须在 recs 循环外, 循环内重置=移植缺陷
            var atb904: String? = null
            for (rec in recs) {
                val sums = jdbc.queryForList(
                    """SELECT SUM(coalesce(ac10.bba001,0)+coalesce(ac10.baa001,0)) s2,
                              SUM(coalesce(ac10.bba002,0)+coalesce(ac10.baa002,0)) s5,
                              SUM(coalesce(ac10.bba003,0)+coalesce(ac10.baa003,0)) s6,
                              coalesce(SUM(ac10.bba004),0) s7,
                              coalesce(SUM(ac10.bba005),0) s8,
                              SUM(coalesce(ac10.caa001,0)+coalesce(ac10.caa002,0)) s9
                         FROM ac10, tc93
                        WHERE ac10.atc930=tc93.atc930 AND tc93.atc93g='1'
                          AND tc93.aae002 >= ?::numeric AND tc93.aae002 <= ?::numeric
                          AND tc93.aab001=?::numeric""", beg, end, rec["aab001"]).firstOrNull()
                val ab = jdbc.queryForList(
                    "SELECT aab001, aab00a, aab004 FROM ab01 WHERE aab001=?::numeric", rec["aab001"])
                val r = when (ab.size) {
                    0 -> return rowsEnv(emptyList()) // SELECT INTO 查无 → SQL 面=空结果
                    1 -> ab[0]
                    else -> throw Se("ORA-01422: 实际返回的行数超出请求的行数")
                }
                // BULK COLLECT atb904 (行乘数原样; dups 保留)
                val tab1 = jdbc.queryForList(
                    """SELECT tb90.atb904 FROM tc93, tb90
                        WHERE tc93.atb900=tb90.atb900 AND tb90.aab001=?::numeric
                          AND tc93.atc93g='1'
                          AND tc93.aae002 >= ?::numeric AND tc93.aae002 <= ?::numeric""",
                    rec["aab001"], beg, end)
                for (t in tab1) {
                    val code = t["atb904"]?.toString()
                    // 源: SELECT AAA103 INTO 无处理器 → 查无(NO_DATA_FOUND) → SQL 面=空结果
                    val vAtb904 = if (code == null) null else jdbc.queryForList(
                        "SELECT aaa103 FROM aa10 WHERE aaa100='ATB904' AND aaa102=?", code)
                        .firstOrNull()?.get("aaa103")?.toString()
                    if (vAtb904 == null) return rowsEnv(emptyList())
                    // 源: IF ATB904 IS NULL THEN 置值; ELSE IF INSTR(...)<0 → 恒假死分支
                    if (atb904 == null) atb904 = vAtb904
                }
                rows.add(mapOf(
                    "aab001" to num2str(r["aab001"]),
                    "aab00a" to r["aab00a"]?.toString(),
                    "aab004" to r["aab004"]?.toString(),
                    "value1" to rec["value1"] as? BigDecimal,
                    "value2" to (sums?.get("s2") as? BigDecimal),
                    "value5" to (sums?.get("s5") as? BigDecimal),
                    "value6" to (sums?.get("s6") as? BigDecimal),
                    "value7" to (sums?.get("s7") as? BigDecimal),
                    "value8" to (sums?.get("s8") as? BigDecimal),
                    "value9" to (sums?.get("s9") as? BigDecimal),
                    "value3" to rec["value3"] as? BigDecimal,
                    "value4" to rec["value4"] as? BigDecimal,
                    "atb904" to atb904,
                    "aae002_beg" to beg,
                    "aae002_end" to end))
            }
        }
        return rowsEnv(rows)
    }

    // ============================================================
    // FUN_年平均人数统计 (L586-694)
    // 怪癖: 循环 V_AB01 LV=1; WM_CONCAT→string_agg; 协议类别名收集 INSTR<0 死去重;
    //       ELSE 支 AAA103 字典查无→裸抛; PRC_GET_CNT 内嵌
    // ============================================================
    fun funNdrs(beg: String?, end: String?): Map<String, Any?> {
        val rows = ArrayList<Map<String, Any?>>()
        val units = jdbc.queryForList("SELECT aab001 FROM v_ab01 WHERE lv=1")
        for (u in units) {
            val aab001 = u["aab001"]
            var aab00a: String? = null; var aab004: String? = null; var value2: String? = null
            val ab = jdbc.queryForList(
                "SELECT aab001, aab00a, aab004, aab019 FROM ab01 WHERE aab001=?::numeric", aab001)
            if (ab.size == 1) { // NO_DATA_FOUND → 全 NULL (原样接)
                aab00a = ab[0]["aab00a"]?.toString()
                aab004 = ab[0]["aab004"]?.toString()
                value2 = a103("AAB019", ab[0]["aab019"]?.toString())
            } else if (ab.size > 1) {
                throw Se("ORA-01422: 实际返回的行数超出请求的行数")
            }
            // WM_CONCAT(ATB930) → string_agg
            val nAtb930 = jdbc.queryForList(
                "SELECT string_agg(atb930::text, ',') w FROM tb93 WHERE aab001=?::numeric", aab001)
                .firstOrNull()?.get("w")?.toString()
            val (cnt, _, _) = getCnt(nAtb930, beg, end)
            // MAX(TO_CHAR(WM_CONCAT(ATB904))) — EXISTS TC90 门
            val vAtb904 = jdbc.queryForList(
                """SELECT string_agg(tb90.atb904::text, ',') w FROM tb90
                    WHERE tb90.aab001=?::numeric
                      AND EXISTS (SELECT 1 FROM tc90 WHERE tc90.atb900=tb90.atb900)""", aab001)
                .firstOrNull()?.get("w")?.toString()
            var atb904: String? = null
            // REGEXP 分词: 源 V_ATB904=NULL 时 CONNECT BY LEVEL<=NULL 仍产 TAB1=[NULL] (实测 chk51)
            // → 字典 NULL 键查无 → NO_DATA_FOUND → SQL 上下文函数面=整结果置空 (恒空, 实测定谳)
            val codes: List<String?> = if (vAtb904 == null) listOf<String?>(null)
                else vAtb904.split(',').filter { it.isNotBlank() }
            for (code in codes) {
                val nm: String? = if (code == null) null else jdbc.queryForList(
                    "SELECT aaa103 FROM aa10 WHERE aaa100='ATB904' AND aaa102=?", code)
                    .firstOrNull()?.get("aaa103")?.toString()
                if (nm == null) return rowsEnv(emptyList()) // NO_DATA_FOUND → SQL 面=空
                if (atb904 == null) atb904 = nm // INSTR<0 死去重 (恒假)
            }
            rows.add(mapOf(
                "aab001" to num2str(aab001),
                "aab00a" to aab00a,
                "aab004" to aab004,
                "value1" to cnt,
                "value2" to value2,
                "atb904" to atb904,
                "aae002_beg" to beg,
                "aae002_end" to end))
        }
        return rowsEnv(rows)
    }

    // ============================================================
    // FUN_管理费分类统计 (L696-740)
    // 怪癖: CASE 两臂相同 (死分支→SUM(NVL(ATB90A,0))); AAA103 查无 WHEN OTHERS→NULL
    // ============================================================
    fun funGlfltj(beg: String?, end: String?): Map<String, Any?> {
        val rows = ArrayList<Map<String, Any?>>()
        val recs = jdbc.queryForList(
            """SELECT ab01.aab019, SUM(coalesce(tc93.atb90a,0)) money
                 FROM tc93, tb90, ab01
                WHERE tc93.atb900=tb90.atb900 AND tb90.aab001=ab01.aab001
                  AND tc93.atc93g='1' AND tb90.atb904 IN ('01','02')
                  AND tc93.atc931 >= ?::numeric AND tc93.atc931 <= ?::numeric
                GROUP BY ab01.aab019""", beg, end)
        for (rec in recs) {
            rows.add(mapOf(
                "aab019" to a103("AAB019", rec["aab019"]?.toString()),
                "aae002_beg" to beg,
                "aae002_end" to end,
                "value1" to rec["money"] as? BigDecimal,
                "aae013" to null))
        }
        return rowsEnv(rows)
    }

    // ============================================================
    // FUN_人员统计 (L827-1295)
    // 怪癖: 顶层 V2/V4 用 ATC90B, 二级(含合计)用 ATC90C; 二级 sb 合计 V1 口径 < />
    //       (顶层 sb 是 <=/>); TB91 调入 INSTR>1 调出=1; CONNECT BY→WITH RECURSIVE;
    //       顶层支 AAB004_1/LV 恒 NULL
    // ============================================================
    fun funRytj(prmAae002: String?, prmLabel: String?, prmFlag: String?): Map<String, Any?> {
        val rows = ArrayList<Map<String, Any?>>()
        if (prmLabel == "1") {
            val units = jdbc.queryForList(
                "SELECT aab001, aab00a, aab004 FROM ab01 WHERE parentid=?", ROOT45)
            for (u in units) {
                val m = LinkedHashMap<String, Any?>()
                m["aab001"] = num2str(u["aab001"])
                m["aab00a"] = u["aab00a"]?.toString()
                m["aab004"] = u["aab004"]?.toString()
                m["aab004_1"] = null
                m["lv"] = null
                if (prmFlag == "all") {
                    m["value1"] = ryCntAllTop("v1", prmAae002, u["aab001"])
                    m["value2"] = ryCntAllTop("v2", prmAae002, u["aab001"])
                    m["value3"] = ryCntAllTop("v3", prmAae002, u["aab001"])
                    m["value4"] = ryCntAllTop("v4", prmAae002, u["aab001"])
                } else {
                    m["value1"] = ryCntSbTop("v1", prmAae002, u["aab001"])
                    m["value2"] = ryCntSbTop("v2", prmAae002, u["aab001"])
                    m["value3"] = ryCntSbTop("v3", prmAae002, u["aab001"])
                    m["value4"] = ryCntSbTop("v4", prmAae002, u["aab001"])
                }
                m["value5"] = null; m["value6"] = null; m["value7"] = null
                rows.add(m)
            }
        } else {
            // CONNECT BY PRIOR ID=PARENTID START WITH PARENTID=45零 → WITH RECURSIVE
            val units = jdbc.queryForList(
                """WITH RECURSIVE t AS (
                      SELECT aab001, aab00a, aab004, parentid, id, 1 lv, aab004 aab004_f, aab00a aab00a_f
                        FROM ab01 WHERE parentid=?
                      UNION ALL
                      SELECT a.aab001, a.aab00a, a.aab004, a.parentid, a.id, t.lv+1, t.aab004_f, t.aab00a_f
                        FROM ab01 a JOIN t ON a.parentid=t.id)
                    SELECT aab001, aab00a, aab004, lv, aab004_f, aab00a_f FROM t""", ROOT45)
            for (u in units) {
                val lv = n(u["lv"]).toInt()
                val m = LinkedHashMap<String, Any?>()
                m["aab001"] = num2str(u["aab001"])
                m["aab004"] = u["aab004_f"]?.toString()
                m["lv"] = bd(u["lv"])
                if (lv != 1) {
                    // 384 对比实测: 旧 L1072/L1225 TYP.AAB00A 只在 LV=1(合计)支赋值, LV<>1 行吃
                    // 深度优先序中本根最近一次赋值=自己根的 AAB00A(连接行属性陈值语义);
                    // 非 null 硬编码有误(202611/2 样 2201.aab00a 旧=12312315(根值) 新=null 实锚)
                    m["aab00a"] = u["aab00a_f"]?.toString()
                    m["aab004_1"] = u["aab004"]?.toString()
                    if (prmFlag == "all") {
                        m["value1"] = ryCntAllSub("v1", prmAae002, u["aab001"])
                        m["value2"] = ryCntAllSub("v2", prmAae002, u["aab001"])
                        m["value3"] = ryCntAllSub("v3", prmAae002, u["aab001"])
                        m["value4"] = ryCntAllSub("v4", prmAae002, u["aab001"])
                    } else {
                        m["value1"] = ryCntSbSub("v1", prmAae002, u["aab001"])
                        m["value2"] = ryCntSbSub("v2", prmAae002, u["aab001"])
                        m["value3"] = ryCntSbSub("v3", prmAae002, u["aab001"])
                        m["value4"] = ryCntSbSub("v4", prmAae002, u["aab001"])
                    }
                    m["value5"] = num2str(jdbc.queryForObject(
                        """SELECT COUNT(1) FROM tb91 WHERE atb911='24' AND atb912='3'
                            AND to_char(aae036,'YYYYMM')=? AND position(? in atb900)>1""",
                        Long::class.java, prmAae002, num2str(u["aab001"])))
                    m["value6"] = num2str(jdbc.queryForObject(
                        """SELECT COUNT(1) FROM tb91 WHERE atb911='24' AND to_char(aae036,'YYYYMM')=?
                            AND atb912='3' AND position(? in atb900)=1""",
                        Long::class.java, prmAae002, num2str(u["aab001"])))
                    m["value7"] = null
                } else {
                    // 合计行
                    m["aab00a"] = u["aab00a"]?.toString()
                    m["aab004_1"] = "合计"
                    m["value5"] = "-"
                    m["value6"] = "-"
                    if (prmFlag == "all") {
                        // 源 L1078-1131: 合计支 ATC90C 口径 + AAB001 列
                        m["value1"] = ryCntAllTopC("v1", prmAae002, u["aab001"])
                        m["value2"] = ryCntAllTopC("v2", prmAae002, u["aab001"])
                        m["value3"] = ryCntAllTopC("v3", prmAae002, u["aab001"])
                        m["value4"] = ryCntAllTopC("v4", prmAae002, u["aab001"])
                    } else {
                        // 源 L1232-1243: 二级 sb 合计 V1 口径 < / >= (差异忠实)
                        m["value1"] = jdbc.queryForObject(
                            """SELECT coalesce(SUM(CASE WHEN (atc90p='0' AND aaa201<?::numeric)
                                      OR (atc90p='1' AND aaa202>=?::numeric) THEN 1 ELSE 0 END),0)
                                 FROM tc90 WHERE atc90g='1' AND aab001=?::numeric""",
                            BigDecimal::class.java, prmAae002, prmAae002, u["aab001"])
                        m["value2"] = ryCntSb("v2", prmAae002, u["aab001"], "aab001")
                        m["value3"] = ryCntSb("v3", prmAae002, u["aab001"], "aab001")
                        m["value4"] = ryCntSb("v4", prmAae002, u["aab001"], "aab001")
                    }
                    m["value7"] = null
                }
                rows.add(m)
            }
        }
        return rowsEnv(rows)
    }

    /** 合计行 all 四计: ATC90C 口径 + AAB001 列 (源 L1078-1131) */
    private fun ryCntAllTopC(which: String, prm: String?, aab001: Any?): BigDecimal =
        ryCntAll(which, prm, aab001, "aab001")

    /** 顶层 all 四计 (ATC90B 口径) */
    private fun ryCntAllTop(which: String, prm: String?, aab001: Any?): BigDecimal {
        val sql = when (which) {
            "v1" -> """SELECT coalesce(SUM(CASE WHEN (aae100='1' AND to_char(atc90c,'YYYYMM')<?)
                       OR (aae100='0' AND to_char(atc90i,'YYYYMM')>=?) THEN 1 ELSE 0 END),0)
                     FROM tc90 WHERE aab001=?::numeric"""
            "v2" -> """SELECT coalesce(SUM(CASE WHEN (aae100='1' AND to_char(atc90b,'YYYYMM')=?)
                       OR (aae100='0' AND to_char(atc90i,'YYYYMM')>?) THEN 1 ELSE 0 END),0)
                     FROM tc90 WHERE aab001=?::numeric"""
            "v3" -> """SELECT coalesce(SUM(CASE WHEN aae100='0' AND to_char(atc90i,'YYYYMM')=?
                       THEN 1 ELSE 0 END),0) FROM tc90 WHERE aab001=?::numeric"""
            else -> """SELECT coalesce(SUM(CASE WHEN aae100='1' AND to_char(atc90b,'YYYYMM')<=?
                       THEN 1 ELSE 0 END),0) FROM tc90 WHERE aab001=?::numeric"""
        }
        return when (which) {
            "v1" -> jdbc.queryForObject(sql, BigDecimal::class.java, prm, prm, aab001)
            "v2" -> jdbc.queryForObject(sql, BigDecimal::class.java, prm, prm, aab001)
            else -> jdbc.queryForObject(sql, BigDecimal::class.java, prm, aab001)
        }
    }

    /** all 四计 (ATC90C 口径, 列参可 aab001/aab001_1) */
    private fun ryCntAll(which: String, prm: String?, aab001: Any?, col: String): BigDecimal {
        val sql = when (which) {
            "v1" -> """SELECT coalesce(SUM(CASE WHEN (aae100='1' AND to_char(atc90c,'YYYYMM')<?)
                       OR (aae100='0' AND to_char(atc90i,'YYYYMM')>=?) THEN 1 ELSE 0 END),0)
                     FROM tc90 WHERE $col=?::numeric"""
            "v2" -> """SELECT coalesce(SUM(CASE WHEN (aae100='1' AND to_char(atc90c,'YYYYMM')=?)
                       OR (aae100='0' AND to_char(atc90i,'YYYYMM')>?) THEN 1 ELSE 0 END),0)
                     FROM tc90 WHERE $col=?::numeric"""
            "v3" -> """SELECT coalesce(SUM(CASE WHEN aae100='0' AND to_char(atc90i,'YYYYMM')=?
                       THEN 1 ELSE 0 END),0) FROM tc90 WHERE $col=?::numeric"""
            else -> """SELECT coalesce(SUM(CASE WHEN aae100='1' AND to_char(atc90c,'YYYYMM')<=?
                       THEN 1 ELSE 0 END),0) FROM tc90 WHERE $col=?::numeric"""
        }
        return when (which) {
            "v1" -> jdbc.queryForObject(sql, BigDecimal::class.java, prm, prm, aab001)
            "v2" -> jdbc.queryForObject(sql, BigDecimal::class.java, prm, prm, aab001)
            else -> jdbc.queryForObject(sql, BigDecimal::class.java, prm, aab001)
        }
    }

    /** 二级 all 四计 (ATC90C 口径, aab001_1) */
    private fun ryCntAllSub(which: String, prm: String?, aab001: Any?): BigDecimal =
        ryCntAll(which, prm, aab001, "aab001_1")

    /** sb 四计 (列参可 aab001/aab001_1) */
    private fun ryCntSb(which: String, prm: String?, aab001: Any?, col: String): BigDecimal {
        val sql = when (which) {
            "v1" -> """SELECT coalesce(SUM(CASE WHEN (atc90p='0' AND aaa201<=?::numeric)
                       OR (atc90p='1' AND aaa202>?::numeric) THEN 1 ELSE 0 END),0)
                     FROM tc90 WHERE atc90g='1' AND $col=?::numeric"""
            "v2" -> """SELECT coalesce(SUM(CASE WHEN (atc90p='0' AND aaa201=?::numeric)
                       OR (atc90p='1' AND aaa202>?::numeric) THEN 1 ELSE 0 END),0)
                     FROM tc90 WHERE atc90g='1' AND $col=?::numeric"""
            "v3" -> """SELECT coalesce(SUM(CASE WHEN atc90p='1' AND aaa202=?::numeric
                       THEN 1 ELSE 0 END),0) FROM tc90 WHERE atc90g='1' AND $col=?::numeric"""
            else -> """SELECT coalesce(SUM(CASE WHEN atc90p='0' AND aaa201<=?::numeric
                       THEN 1 ELSE 0 END),0) FROM tc90 WHERE atc90g='1' AND $col=?::numeric"""
        }
        return when (which) {
            "v1", "v2" -> jdbc.queryForObject(sql, BigDecimal::class.java, prm, prm, aab001)
            else -> jdbc.queryForObject(sql, BigDecimal::class.java, prm, aab001)
        }
    }

    private fun ryCntSbTop(which: String, prm: String?, aab001: Any?): BigDecimal =
        ryCntSb(which, prm, aab001, "aab001")

    /** 二级 sb 四计 (aab001_1; 合计 V1 由调用方特拼) */
    private fun ryCntSbSub(which: String, prm: String?, aab001: Any?): BigDecimal =
        ryCntSb(which, prm, aab001, "aab001_1")

    // ============================================================
    // PRC_WARM_SUGGESTION (PKG_RCPQ_TJ L1548-1733)
    // 面: 坏用户→-1 经办人信息不正确; AA99 缺→-1 未配置超龄年龄及退休提醒时间;
    //     TJ016.ID=HH24MISS 同秒撞号→-1 提醒事项计算出错...(ORA-00001 golden 原样);
    //     其余错误→-1 提醒事项计算出错，错误信息：<err>，请将错误信息发给维护工程师
    // ============================================================
    fun warmSuggestion(prmAae011: String?): Map<String, Any?> {
        // SYS_ORG_USER_UNIT 查用户 (SELECT * INTO, OTHERS→-1)
        val users = try {
            jdbc.queryForList("SELECT * FROM sys_org_user_unit WHERE aae011=?", prmAae011)
        } catch (e: Exception) {
            emptyList<Map<String, Any?>>()
        }
        if (users.size != 1) return fail(err(), "经办人信息不正确")
        val rUser = users[0]
        jdbc.update("DELETE FROM tj016 WHERE aae011=?", prmAae011)
        // id=HHMMSS 时间取号(旧形 verbatim)。var=案R 重试重取号(单375 裁2, 见 INSERT 处注释)。
        var id = java.time.LocalTime.now().let {
            (it.hour * 10000 + it.minute * 100 + it.second).toLong()
        }
        val aa99 = try {
            jdbc.queryForList("SELECT * FROM aa99 WHERE aaa991='2'")
        } catch (e: Exception) {
            emptyList<Map<String, Any?>>()
        }
        if (aa99.size != 1) return fail(err(), "未配置超龄年龄及退休提醒时间")
        val aaa993 = nvl0(aa99[0]["aaa993"])
        val aaa994 = nvl0(aa99[0]["aaa994"])
        val leader = rUser["isleader"]?.toString() == "1"
        val per = if (leader) "" else " AND aaz011=?"
        fun count(sql: String, vararg args: Any?): Long =
            jdbc.queryForObject(sql, Long::class.java, *args)
        val dldBase = """SELECT COUNT(1) FROM v_tc90 WHERE atb90r='3' AND aae00p IN ('1','5')
            AND (position('80' in aac008)=0 OR aac008 IS NULL)"""

        val m1 = (java.time.YearMonth.now().plusMonths(1).atDay(1)).toString()
        val m4 = (java.time.YearMonth.now().plusMonths(4).atDay(1)).toString()
        fun dld(base: java.time.LocalDate): Long = if (leader)
            count(
                """$dldBase AND ((aac004='1' AND (?::date - aac006::date)/365.0 >= ?)
                   OR (aac004='2' AND (?::date - aac006::date)/365.0 >= ?))""",
                base, aaa994, base, aaa993)
        else count(
            """$dldBase AND (((position('80' in aac008)=0 OR aac008 IS NULL) AND aac004='1' AND (?::date - aac006::date)/365.0 >= ?)
               OR ((position('80' in aac008)=0 OR aac008 IS NULL) AND aac004='2' AND (?::date - aac006::date)/365.0 >= ?))
               AND aaz011=?""",
            base, aaa994, base, aaa993, prmAae011)
        fun cnt(per2: String, sqlBody: String, boundary: String): Long =
            if (per2.isEmpty()) count(sqlBody + per2, boundary)
            else count(sqlBody + per2, boundary, prmAae011)
        return try {
            // 341 批·340 裁②(回执 342): atj016a/b 计数腿补 bae_void='0'(ghost 类②·旧物理删期 void 行
            // 不存在=计数不膨胀; v_ab01_tb90 不暴露 bae_void 列→IN 子查询经基表 tb90 过滤;
            // 仅此两腿施滤——c/e4/f/f3/f6 走 v_tc90(tc90⋈ab01·不含 tb90 行)/h 走 v_ab01_tb96=无 ghost 通路零动)
            val a = cnt(per, "SELECT COUNT(1) FROM v_ab01_tb90 WHERE aae100='1' AND atb907 < ?::date" +
                " AND atb900 IN (SELECT atb900 FROM tb90 WHERE bae_void='0')", m1)
            val b = cnt(per, "SELECT COUNT(1) FROM v_ab01_tb90 WHERE aae100='1' AND atb907 < ?::date" +
                " AND atb900 IN (SELECT atb900 FROM tb90 WHERE bae_void='0')", m4)
            val c = cnt(per, "SELECT COUNT(1) FROM v_tc90 WHERE atb90r='3' AND atc90d < ?::date", m1)
            val e4 = cnt(per, "SELECT COUNT(1) FROM v_tc90 WHERE atb90r='3' AND atc90d < ?::date", m4)
            val f = dld(java.time.LocalDate.now())
            val f3 = dld(java.time.LocalDate.now().plusMonths(3))
            val f6 = dld(java.time.LocalDate.now().plusMonths(6))
            val h = if (per.isEmpty()) count("SELECT COUNT(1) FROM v_ab01_tb96 WHERE atb96z='1'")
            else count("SELECT COUNT(1) FROM v_ab01_tb96 WHERE atb96z='1' AND aaz011=?", prmAae011)
            // 案R 同秒撞 PK 有界重试(单375 裁2·368 裁2): id=HHMMSS 时间取号(旧形 verbatim), 并发
            // 同秒→PK_TJ016 违例(修前 P1 实锚: 一成一败 ORA-00001 golden 面)。两实弹勘课(375 首跑
            // 形态取证·app59 日志在案): ①唯一违例判定沿 cause 链走(Spring 6.1.14 翻译链
            // buildMessage recipe 字节级直解=task+"; SQL ["+sql+"]; "+ex.getMessage()——修前
            // golden IF 分支自洽=e.message 本含深层文案, cause 链嗅探属形制稳健化非修真根因);
            // ②真根因=handle 系 @Transactional(TdStatWarmProc)·PG 语句错即毒化事务(铁律4·
            // psql 25P02 实测「current transaction is aborted」)——重试前 rollback-to-savepoint
            // 解毒, 否则重试语句恒吃 25P02。修后实弹: 败者 1.105s(1050ms sleep 时序可见)+
            // 单跳重试成。首跑 run1(12:10)败者报文形态=模型残差如实申报(回执 376)·修后闭环
            // 不依赖该字符串路径。睡眠跨秒→重新取号→重试·有界 3 次后放行原生异常(外层
            // catch→warmErr→golden 显错面)。案S 值域扩位不取=语义变更(368 裁2)。
            var attempt = 0
            while (true) {
                val con = org.springframework.jdbc.datasource.DataSourceUtils.getConnection(jdbc.dataSource)
                val sp = con.setSavepoint()
                try {
                    jdbc.update(
                        """INSERT INTO tj016 (id, atj016a, atj016b, atj0161, atj016c, atj0162, atj016d, atj016f, atj0164, aae011)
                            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                        id, a, b, c, e4, f, f3, f6, h, prmAae011)
                    con.releaseSavepoint(sp)
                    break
                } catch (e: org.springframework.dao.DataAccessException) {
                    var d: Throwable = e
                    while (d.cause != null && d.cause !== d) d = d.cause!!
                    try { con.rollback(sp) } catch (ig: Exception) {}   // 毒化解毒(否则重试恒 25P02)
                    val m = d.message ?: ""
                    if (attempt < 3 && (m.contains("duplicate key") || m.contains("unique constraint"))) {
                        attempt++
                        Thread.sleep(1050)
                        id = java.time.LocalTime.now().let {
                            (it.hour * 10000 + it.minute * 100 + it.second).toLong()
                        }
                    } else throw e
                }
            }
            okEnv()
        } catch (e: Exception) {
            fail(err(), warmErr(e))
        }
    }

    private fun warmErr(e: Exception): String {
        val m = e.message ?: ""
        return if (m.contains("duplicate key") || m.contains("unique constraint"))
            "提醒事项计算出错，错误信息：ORA-00001: 违反唯一约束条件 (RCPQ_TEST.PK_TJ016)，请将错误信息发给维护工程师"
        else "提醒事项计算出错，错误信息：${em1(e)}，请将错误信息发给维护工程师"
    }

    // ============================================================
    // PRC_劳务派遣单位经营情况统计表 (PKG_统计报表 L4-323)
    // 面: 坏用户/坏机构→-1 统计出错...ORA-01403 (外层接);
    //     NULL 年月→删后 RETURN code=1; ISLEADER='0'∧BAE011≠ACCOUNT→行跳过;
    //     第三 TB90 块失败清 ATJ00M (复制粘贴错忠实); INSERT DUP→静默继续
    // ============================================================
    fun jyqkTjb(prmAae002: String?, prmAaa030: String?, prmAccount: String?, prmAae011: String?): Map<String, Any?> {
        try {
            val users = jdbc.queryForList("SELECT * FROM sys_org_user_unit WHERE aae011=?", prmAae011)
            if (users.size != 1) throw Se("ORA-01403: 未找到任何数据")
            val rUser = users[0]
            val aa03 = jdbc.queryForList("SELECT * FROM aa03 WHERE aaa030=?::numeric", prmAaa030)
            if (aa03.size != 1) throw Se("ORA-01403: 未找到任何数据")
            val rAa03 = aa03[0]
            jdbc.update(
                "DELETE FROM tj0z1 WHERE iflock='0' AND dtype='1' AND aae002=?::numeric AND aae011=?",
                prmAae002, prmAae011)
            if (prmAae002 == null) return okEnv()
            val units = jdbc.queryForList(
                """SELECT a.aab001, a.aab004, a.bae011, a.aab019 FROM ab01 a, tb90 b
                    WHERE a.aab001=b.aab001 AND b.aae100='1'
                      AND EXISTS (SELECT 1 FROM tc90 WHERE aab001=a.aab001)
                      AND a.aaa030=?::numeric
                    ORDER BY a.aaa030, a.aab001""", rAa03["aaa030"])
            for (r in units) {
                try {
                    if (rUser["isleader"]?.toString() == "0" &&
                        r["bae011"]?.toString() != prmAccount) throw Se("__SKIP__")
                    val tj = LinkedHashMap<String, Any?>()
                    tj["tjid"] = guid()
                    tj["account"] = r["bae011"]?.toString()
                    tj["aaa030"] = rAa03["aaa030"] as? BigDecimal
                    tj["aaa031"] = rAa03["aaa031"]?.toString()
                    tj["aae002"] = prmAae002?.toBigDecimalOrNull()
                    tj["aab001"] = r["aab001"] as? BigDecimal
                    tj["aab004"] = r["aab004"]?.toString()
                    tj["dtype"] = "1"
                    when (r["aab019"]?.toString()) {
                        "10" -> tj["atj001"] = BigDecimal.ONE
                        "11" -> tj["atj002"] = BigDecimal.ONE
                        "12" -> tj["atj003"] = BigDecimal.ONE
                        "30" -> tj["atj004"] = BigDecimal.ONE
                        "20" -> tj["atj005"] = BigDecimal.ONE
                        else -> tj["atj006"] = BigDecimal.ONE
                    }
                    // 三个 TB90 日期块 ('01'/'02'/'03-05') — 失败置 NULL (第三块 ATJ00M 忠实)
                    val blk1 = tb90Dates("'01'", r["aab001"]); tj["atj007"] = blk1.d1; tj["atj008"] = blk1.d2; tj["atj009"] = blk1.d3
                    val counts1 = jdbc.queryForMap(
                        """SELECT COUNT(1) c0,
                                  coalesce(SUM(CASE WHEN ${roundYears("b.atc90d", "b.atc90c")}<=1 THEN 1 ELSE 0 END),0) c1,
                                  coalesce(SUM(CASE WHEN ${roundYears("b.atc90d", "b.atc90c")}>=2 OR b.atc90d IS NULL THEN 1
                                                    WHEN b.atc90a='2' THEN 1 ELSE 0 END),0) c2,
                                  coalesce(SUM(CASE WHEN b.aaa401='1' THEN 1 ELSE 0 END),0) c3,
                                  coalesce(SUM(CASE WHEN b.aaa403='1' THEN 1 ELSE 0 END),0) c4,
                                  coalesce(SUM(CASE WHEN b.aaa402='1' THEN 1 ELSE 0 END),0) c5,
                                  coalesce(SUM(CASE WHEN b.aaa404='1' THEN 1 ELSE 0 END),0) c6,
                                  coalesce(SUM(CASE WHEN b.aaa407='1' THEN 1 ELSE 0 END),0) c7
                             FROM ab01 a, tc90 b
                            WHERE a.aab001=b.aab001 AND b.aae00p='1'
                              AND ((b.atb90r='3' AND b.aae002<=?::numeric)
                                OR (b.atb90r='5' AND b.aae003>?::numeric AND b.atc9wc IS NULL))
                              AND a.aab001=?::numeric""", prmAae002, prmAae002, r["aab001"])
                    tj["atj00a"] = bd(counts1["c0"]); tj["atj00d"] = bd(counts1["c1"])
                    tj["atj00e"] = bd(counts1["c2"]); tj["atj00f"] = bd(counts1["c3"])
                    tj["atj00g"] = bd(counts1["c4"]); tj["atj00h"] = bd(counts1["c5"])
                    tj["atj00i"] = bd(counts1["c6"]); tj["atj00j"] = bd(counts1["c7"])
                    val bc = jdbc.queryForMap(
                        """SELECT COUNT(DISTINCT c.aac001) c0, coalesce(MIN(c.atc93aa),0) c1
                             FROM ab01 a, tc90 b, tc93 c, tc8m d
                            WHERE a.aab001=b.aab001 AND b.atc900=c.atc900
                              AND c.atb930=d.atb930 AND c.atc931=d.atc931 AND c.atc937=d.atc937
                              AND c.atc93aa>0 AND b.aae00p='1' AND d.atc8g7=?::numeric
                              AND a.aab001=?::numeric""", prmAae002, r["aab001"])
                    tj["atj00b"] = bd(bc["c0"]); tj["atj00c"] = bd(bc["c1"])
                    val blk2 = tb90Dates("'02'", r["aab001"]); tj["atj00k"] = blk2.d1; tj["atj00l"] = blk2.d2; tj["atj00m"] = blk2.d3
                    tj["atj00n"] = jdbc.queryForObject(
                        """SELECT COUNT(1) FROM ab01 a, tc90 b
                            WHERE a.aab001=b.aab001 AND b.aae00p='2'
                              AND ((b.atb90r='3' AND b.aae002<=?::numeric)
                                OR (b.atb90r='5' AND b.aae003>?::numeric AND b.atc9wc IS NULL))
                              AND a.aab001=?::numeric""", BigDecimal::class.java, prmAae002, prmAae002, r["aab001"])
                    tj["atj00o"] = bd(jdbc.queryForList(
                        """SELECT coalesce(MIN(c.atc93aa),0) v FROM ab01 a, tc90 b, tc93 c, tc8m d
                            WHERE a.aab001=b.aab001 AND b.atc900=c.atc900
                              AND c.atb930=d.atb930 AND c.atc931=d.atc931 AND c.atc937=d.atc937
                              AND b.aae00p='2' AND d.atc8g7=?::numeric AND a.aab001=?::numeric""",
                        prmAae002, r["aab001"]).firstOrNull()?.get("v"))
                    val blk3 = tb90Dates("'03','04','05'", r["aab001"])
                    tj["atj00p"] = blk3.d1; tj["atj00q"] = blk3.d2; tj["atj00r"] = blk3.d3
                    // 源: 块失败时 ATJ00M:=NULL (复制粘贴错忠实); 成功时保持 blk2 值
                    if (!blk3.okd) tj["atj00m"] = null
                    val stu = jdbc.queryForMap(
                        """SELECT coalesce(SUM(CASE WHEN b.aae00p IN ('6') THEN 1 ELSE 0 END),0) s,
                                  coalesce(SUM(CASE WHEN b.aae00p IN ('5') THEN 1 ELSE 0 END),0) t,
                                  coalesce(SUM(CASE WHEN b.aae00p IN ('4') THEN 1 ELSE 0 END),0) u,
                                  0 v
                             FROM ab01 a, tc90 b
                            WHERE a.aab001=b.aab001
                              AND ((b.atb90r='3' AND b.aae002<=?::numeric)
                                OR (b.atb90r='5' AND b.aae003>?::numeric AND b.atc9wc IS NULL))
                              AND a.aab001=?::numeric""", prmAae002, prmAae002, r["aab001"])
                    tj["atj00s"] = bd(stu["s"]); tj["atj00t"] = bd(stu["t"])
                    tj["atj00u"] = bd(stu["u"]); tj["atj00v"] = bd(stu["v"])
                    // 管理费支付方式 (TB93 max ATB930 行 + AA10 标量子查询)
                    val a103x = try {
                        jdbc.queryForList(
                            """SELECT (SELECT aaa103 FROM aa10 WHERE aaa102=coalesce(a.atb93t,'5') AND aaa100='ATB93T') x
                                 FROM tb93 a WHERE a.atb930=(SELECT MAX(atb930) FROM tb93 WHERE aab001=?::numeric)""",
                            r["aab001"])
                    } catch (e: Exception) { emptyList<Map<String,Any?>>() }
                    tj["atj00x"] = when (a103x.size) {
                        1 -> a103x[0]["x"]?.toString()
                        else -> null // 0 行→未赋值; >1 行→标量子查询抛→处理器置 NULL (均 NULL)
                    }
                    if (tj["atj00x"] == "其他") {
                        tj["atj00w"] = bd(try {
                            jdbc.queryForList(
                                """SELECT coalesce(atb90a,0)+coalesce(atb90b,0) v FROM tc90
                                    WHERE atb90r='3' AND coalesce(atb90a,0)+coalesce(atb90b,0)>0
                                      AND aab001=?::numeric LIMIT 1""", r["aab001"])
                                .firstOrNull()?.get("v") ?: BigDecimal.ZERO
                        } catch (e: Exception) { BigDecimal.ZERO })
                    } else tj["atj00w"] = BigDecimal.ZERO
                    tj["iflock"] = "0"
                    tj["aae011"] = rUser["aae011"]?.toString()
                    tj["aae019"] = rUser["aae019"]?.toString()
                    tj["aae017"] = rUser["aae017"]?.toString()
                    tj["aae036"] = nowTs()
                    tj["aae020"] = rUser["aae020"]?.toString()
                    tj["aae022"] = rUser["aae022"]?.toString()
                    insertTj0z1(tj)
                } catch (e: Se) {
                    if (e.m != "__SKIP__") throw e
                    // E_EXCEPTION → 行跳过, code 保持 1
                }
            }
            return okEnv()
        } catch (e: Se) {
            return fail(err(), "统计出错，原因为：${e.m}")
        } catch (e: Exception) {
            return fail(err(), "统计出错，原因为：${em1(e)}")
        }
    }

    private class Tb90Blk(val d1: String?, val d2: String?, val d3: String?, val okd: Boolean)

    /** TB90 日期块 (经营, atb90r='3'): SELECT INTO 语义 — 0 行/多行/异常 → 全 NULL */
    private fun tb90Dates(atb904Expr: String, aab001: Any?): Tb90Blk {
        return try {
            val rows = jdbc.queryForList(
                """SELECT (CASE WHEN atb905 IS NOT NULL
                        THEN to_char(atb905,'YYYY')||'.'||to_char(atb905,'MM') END) d1,
                        to_char(atb906,'YYYY')||'.'||to_char(atb906,'MM')||'-'||
                        to_char(atb907,'YYYY')||'.'||to_char(atb907,'MM') d2,
                        to_char(atb907,'YYYY')||'.'||to_char(atb907,'MM') d3
                     FROM tb90 WHERE atb904 IN ($atb904Expr) AND atb90r='3'
                       AND atb900=(SELECT MAX(atb900) FROM tb90 WHERE aab001=?::numeric)""", aab001)
            if (rows.size == 1) Tb90Blk(rows[0]["d1"]?.toString(), rows[0]["d2"]?.toString(),
                rows[0]["d3"]?.toString(), true)
            else Tb90Blk(null, null, null, false) // 0 行或 >1 行 → OTHERS → NULL
        } catch (e: Exception) { Tb90Blk(null, null, null, false) }
    }

    private fun bd(v: Any?): BigDecimal = nvl0(v)

    /** TJ0Z1 装配插入 (经营 dtype='1' 有 TJID; 终止 dtype='2' TJID 恒 NULL→必错面).
     *  Oracle UK_TJ0Z1(aae002,aab001,account,aaa030) PG 未同步 → 预探测仿真 DUP_VAL_ON_INDEX */
    private fun insertTj0z1(tj: LinkedHashMap<String, Any?>) {
        val uk = jdbc.queryForObject(
            """SELECT COUNT(1) FROM tj0z1 WHERE aae002=? AND coalesce(aab001,-1)=coalesce(?::numeric,-1)
                AND coalesce(account,'~')=coalesce(?,'~') AND coalesce(aaa030,-1)=coalesce(?::numeric,-1)""",
            Long::class.java, tj["aae002"], tj["aab001"], tj["account"], tj["aaa030"])
        if (uk > 0) return // DUP_VAL_ON_INDEX → code 保持 1, 行跳过继续
        val cols = tj.keys.joinToString(",")
        val ph = tj.keys.joinToString(",") { "?" }
        try {
            jdbc.update("INSERT INTO tj0z1 ($cols) VALUES ($ph)", *tj.values.toTypedArray())
        } catch (e: Exception) {
            val m = e.message ?: ""
            if (m.contains("duplicate key") || m.contains("unique constraint"))
                return // DUP_VAL_ON_INDEX → 行跳过继续
            throw e
        }
    }

    // ============================================================
    // PRC_终止劳务派遣服务统计表 (L324-622) — TJID 必错面 A 档忠实
    // ============================================================
    fun zzzzTjtj(prmAae002: String?): Map<String, Any?> {
        try {
            jdbc.update("DELETE FROM tj0z1 WHERE iflock='0' AND dtype='2' AND aae002=?::numeric", prmAae002)
            if (prmAae002 == null) return okEnv()
            val units = jdbc.queryForList(
                "SELECT * FROM ab01 WHERE parentid<>'\$\$\$\$\$\$' ORDER BY aaa030, aab001")
            val y = prmAae002?.take(4) ?: ""
            val ks = if (y.length == 4) d("$y-01-01") else null
            val js = if (y.length == 4)
                java.sql.Date.valueOf(java.time.LocalDate.of(y.toInt(), 12, 1).plusMonths(1)) else null
            for (r in units) {
                val tj = LinkedHashMap<String, Any?>()
                // 源: R_TJ := NULL 后 TJID 从未赋值 → INSERT 必 ORA-01400 (不修复, A 档忠实)
                tj["aae002"] = prmAae002?.toBigDecimalOrNull()
                tj["aab001"] = r["aab001"] as? BigDecimal
                tj["aab004"] = r["aab004"]?.toString()
                tj["dtype"] = "2"
                when (r["aab019"]?.toString()) {
                    "10" -> tj["atj001"] = BigDecimal.ONE
                    "11" -> tj["atj002"] = BigDecimal.ONE
                    "12" -> tj["atj003"] = BigDecimal.ONE
                    "30" -> tj["atj004"] = BigDecimal.ONE
                    "20" -> tj["atj005"] = BigDecimal.ONE
                    else -> tj["atj006"] = BigDecimal.ONE
                }
                val blk1 = tb90DatesZzzz("'01'", r["aab001"], ks, js)
                tj["atj007"] = blk1.d1; tj["atj008"] = blk1.d2; tj["atj009"] = blk1.d3
                val c1 = jdbc.queryForMap(
                    """SELECT COUNT(1) c0,
                              coalesce(SUM(CASE WHEN d.atc90a IN ('1','3') AND ${roundYears("d.atc90d", "d.atc90c")}<=1 THEN 1 ELSE 0 END),0) c1,
                              coalesce(SUM(CASE WHEN d.atc90a IN ('1','3') AND ${roundYears("d.atc90d", "d.atc90c")}>=2 THEN 1
                                                WHEN d.atc90a='2' THEN 1 ELSE 0 END),0) c2,
                              coalesce(SUM(CASE WHEN d.aaa401='1' THEN 1 ELSE 0 END),0) c3,
                              coalesce(SUM(CASE WHEN d.aaa403='1' THEN 1 ELSE 0 END),0) c4,
                              coalesce(SUM(CASE WHEN d.aaa402='1' THEN 1 ELSE 0 END),0) c5,
                              coalesce(SUM(CASE WHEN d.aaa404='1' THEN 1 ELSE 0 END),0) c6,
                              coalesce(SUM(CASE WHEN d.aaa407='1' THEN 1 ELSE 0 END),0) c7
                         FROM ab01 a, tb90 b, tb93 c, tc90 d
                        WHERE a.aab001=b.aab001 AND b.atb900=c.atb900 AND c.atb930=d.atb930
                          AND b.atb904='01' AND b.atb90r='5' AND b.atb908='0'
                          AND b.bae036 >= ?::date AND b.bae036 < ?::date
                          AND (d.atb90r='3' OR (d.atb90r='5' AND d.aae003>?::numeric))
                          AND a.parentid=?""", ks, js, prmAae002, r["id"])
                tj["atj00a"] = bd(c1["c0"]); tj["atj00d"] = bd(c1["c1"]); tj["atj00e"] = bd(c1["c2"])
                tj["atj00f"] = bd(c1["c3"]); tj["atj00g"] = bd(c1["c4"]); tj["atj00h"] = bd(c1["c5"])
                tj["atj00i"] = bd(c1["c6"]); tj["atj00j"] = bd(c1["c7"])
                val bc = jdbc.queryForList(
                    """SELECT COUNT(1) c0, MIN(e.atc93aa) c1
                         FROM ab01 a, tb90 b, tb93 c, tc90 d, tc93 e
                        WHERE b.atb904='01' AND b.atb90r='5' AND b.atb908='0'
                          AND b.bae036 >= ?::date AND b.bae036 < ?::date
                          AND a.aab001=b.aab001 AND b.atb900=c.atb900
                          AND c.atb930=d.atb930 AND d.atc900=e.atc900
                          AND e.atc931=?::numeric""", ks, js, prmAae002)
                tj["atj00b"] = bd(bc.firstOrNull()?.get("c0"))
                tj["atj00c"] = bc.firstOrNull()?.get("c1") as? BigDecimal // MIN 无 NVL → 可 NULL
                val blk2 = tb90DatesZzzz("'02'", r["aab001"], ks, js)
                tj["atj00k"] = blk2.d1; tj["atj00l"] = blk2.d2; tj["atj00m"] = blk2.d3
                tj["atj00n"] = jdbc.queryForObject(
                    """SELECT COUNT(1) FROM ab01 a, tb90 b, tb93 c, tc90 d
                        WHERE a.aab001=b.aab001 AND b.atb900=c.atb900 AND c.atb930=d.atb930
                          AND b.atb904='02' AND b.atb90r='5' AND b.atb908='0'
                          AND b.bae036 >= ?::date AND b.bae036 < ?::date
                          AND (d.atb90r='3' OR (d.atb90r='5' AND d.aae003>?::numeric))
                          AND a.parentid=?""", BigDecimal::class.java, ks, js, prmAae002, r["id"])
                tj["atj00o"] = jdbc.queryForList(
                    """SELECT MIN(e.atc93aa) v FROM ab01 a, tb90 b, tb93 c, tc90 d, tc93 e
                        WHERE b.atb904='02' AND b.atb90r='5' AND b.atb908='0'
                          AND b.bae036 >= ?::date AND b.bae036 < ?::date
                          AND a.aab001=b.aab001 AND b.atb900=c.atb900
                          AND c.atb930=d.atb930 AND d.atc900=e.atc900
                          AND e.atc931=?::numeric""", ks, js, prmAae002)
                    .firstOrNull()?.get("v") as? BigDecimal
                val blk3 = tb90DatesZzzz("'03','04','05'", r["aab001"], ks, js)
                tj["atj00p"] = blk3.d1; tj["atj00q"] = blk3.d2; tj["atj00r"] = blk3.d3
                if (!blk3.okd) tj["atj00m"] = null // 复制粘贴错忠实
                val stu = jdbc.queryForMap(
                    """SELECT coalesce(SUM(CASE WHEN d.aae00p IN ('1','2') THEN 1 ELSE 0 END),0) s,
                              coalesce(SUM(CASE WHEN d.aae00p IN ('3') THEN 1 ELSE 0 END),0) t,
                              coalesce(SUM(CASE WHEN d.aae00p IN ('4') THEN 1 ELSE 0 END),0) u,
                              0 v
                         FROM ab01 a, tb90 b, tb93 c, tc90 d
                        WHERE a.aab001=b.aab001 AND b.atb900=c.atb900 AND c.atb930=d.atb930
                          AND b.atb904 IN ('03','04','05') AND b.atb90r='5' AND b.atb908='0'
                          AND b.bae036 >= ?::date AND b.bae036 < ?::date
                          AND (d.atb90r='3' OR (d.atb90r='5' AND d.aae003>?::numeric))
                          AND a.parentid=?""", ks, js, prmAae002, r["id"])
                tj["atj00s"] = bd(stu["s"]); tj["atj00t"] = bd(stu["t"])
                tj["atj00u"] = bd(stu["u"]); tj["atj00v"] = bd(stu["v"])
                tj["atj00w"] = null; tj["atj00x"] = null
                tj["iflock"] = "0"
                // 源: 首行 INSERT 即 ORA-01400 (TJID NULL) → RETURN. A 档: 不落库, 直接忠实报错.
                throw Se(TJID_ORA_FACE)
            }
            return okEnv()
        } catch (e: Se) {
            return fail(err(), e.m)
        } catch (e: Exception) {
            return fail(err(), "统计出错，原因为：${em1(e)}")
        }
    }

    /** 终止统计 TB90 日期块 (atb90r='5' atb908='0' BAE036 年窗) */
    private fun tb90DatesZzzz(atb904Expr: String, aab001: Any?, ks: java.sql.Date?, js: java.sql.Date?): Tb90Blk {
        return try {
            val rows = jdbc.queryForList(
                """SELECT (CASE WHEN atb905 IS NOT NULL
                        THEN to_char(atb905,'YYYY')||'.'||to_char(atb905,'MM') END) d1,
                        to_char(atb906,'YYYY')||'.'||to_char(atb906,'MM')||'-'||
                        to_char(atb907,'YYYY')||'.'||to_char(atb907,'MM') d2,
                        to_char(atb907,'YYYY')||'.'||to_char(atb907,'MM') d3
                     FROM tb90 WHERE atb904 IN ($atb904Expr) AND atb90r='5' AND atb908='0'
                       AND bae036 >= ?::date AND bae036 < ?::date
                       AND atb900=(SELECT MAX(atb900) FROM tb90 WHERE aab001=?::numeric)""",
                ks, js, aab001)
            if (rows.size == 1) Tb90Blk(rows[0]["d1"]?.toString(), rows[0]["d2"]?.toString(),
                rows[0]["d3"]?.toString(), true)
            else Tb90Blk(null, null, null, false)
        } catch (e: Exception) { Tb90Blk(null, null, null, false) }
    }

    // ============================================================
    // PRC_前台工作量统计 (L696-1324) — 无外层处理器 (用户查无裸抛)
    // ============================================================
    fun qtgzltj(prmAae002: String?, prmAaa030: String?, prmAae011: String?): Map<String, Any?> {
        jdbc.update("DELETE FROM tj0z2 WHERE aae002=?::numeric AND aae011=?", prmAae002, prmAae011)
        if (prmAae002 == null) return okEnv()
        val users = jdbc.queryForList("SELECT * FROM sys_org_user_unit WHERE aae011=?", prmAae011)
        if (users.size != 1) throw Se("ORA-01403: 未找到任何数据")
        val rUser = users[0]
        val ywys = jdbc.queryForList(
            "SELECT DISTINCT bae011 FROM ab01 WHERE bae011 IS NOT NULL ORDER BY bae011")
        for (r in ywys) {
            try {
                val ywy = jdbc.queryForList("SELECT * FROM sys_org_user_unit WHERE aae011=?", r["bae011"])
                if (ywy.size != 1) throw Se("__SKIP__")
                val rYwy = ywy[0]
                if (rUser["isleader"]?.toString() == "0" &&
                    rYwy["aae011"]?.toString() != prmAae011) throw Se("__SKIP__")
                val aa03s = jdbc.queryForList("SELECT * FROM aa03 WHERE aaa030=?::numeric", prmAaa030)
                for (rAa03 in aa03s) {
                    val tj = LinkedHashMap<String, Any?>()
                    tj["tjid"] = guid()
                    tj["aae002"] = prmAae002?.toBigDecimalOrNull()
                    tj["account"] = rYwy["aae011"]?.toString()
                    tj["name"] = rYwy["aae019"]?.toString()
                    tj["aaa030"] = rAa03["aaa030"] as? BigDecimal
                    tj["aaa031"] = rAa03["aaa031"]?.toString()
                    tj["aae011"] = rUser["aae011"]?.toString()
                    tj["aae019"] = rUser["aae019"]?.toString()
                    tj["aae017"] = rUser["aae017"]?.toString()
                    tj["aae020"] = rUser["aae020"]?.toString()
                    tj["aae022"] = rUser["aae022"]?.toString()
                    tj["aae036"] = nowTs()
                    val acct = tj["account"]
                    // 组1: ATJ001-007 一级单位 7 类型 (无 aaa030 门)
                    val g1 = jdbc.queryForMap(qtAab019Agg(
                        "t.parentid='$ROOT45' AND t.bae011=?", null, "t"), acct)
                    tj["atj001"] = bd(g1["c0"]); tj["atj002"] = bd(g1["c10"]); tj["atj003"] = bd(g1["c11"])
                    tj["atj004"] = bd(g1["c12"]); tj["atj005"] = bd(g1["c30"]); tj["atj006"] = bd(g1["c20"])
                    tj["atj007"] = bd(g1["c90"])
                    // 组2: ATJ008-00M 派遣 7类型+合同+险种 (aae00p='1')
                    val gate = """((c.atb90r='3' AND c.aae002<=?::numeric)
                       OR (c.atb90r='5' AND c.aae003>?::numeric AND c.atc9wc IS NULL))"""
                    val g2 = jdbc.queryForMap(
                        """SELECT COUNT(1) c0,
                                  coalesce(SUM(CASE WHEN a.aab019='10' THEN 1 ELSE 0 END),0) c10,
                                  coalesce(SUM(CASE WHEN a.aab019='11' THEN 1 ELSE 0 END),0) c11,
                                  coalesce(SUM(CASE WHEN a.aab019='12' THEN 1 ELSE 0 END),0) c12,
                                  coalesce(SUM(CASE WHEN a.aab019='30' THEN 1 ELSE 0 END),0) c30,
                                  coalesce(SUM(CASE WHEN a.aab019='20' THEN 1 ELSE 0 END),0) c20,
                                  coalesce(SUM(CASE WHEN a.aab019='90' OR a.aab019 IS NULL THEN 1 ELSE 0 END),0) c90,
                                  coalesce(SUM(CASE WHEN ${roundYears("c.atc90d", "c.atc90c")}<=1 THEN 1 ELSE 0 END),0) y1,
                                  coalesce(SUM(CASE WHEN ${roundYears("c.atc90d", "c.atc90c")}>=2 OR c.atc90d IS NULL THEN 1
                                                    WHEN c.atc90a='2' THEN 1 ELSE 0 END),0) y2,
                                  coalesce(SUM(CASE WHEN c.aaa401='1' THEN 1 ELSE 0 END),0) i1,
                                  coalesce(SUM(CASE WHEN c.aaa403='1' THEN 1 ELSE 0 END),0) i3,
                                  coalesce(SUM(CASE WHEN c.aaa402='1' THEN 1 ELSE 0 END),0) i2,
                                  coalesce(SUM(CASE WHEN c.aaa404='1' THEN 1 ELSE 0 END),0) i4,
                                  coalesce(SUM(CASE WHEN c.aaa407='1' THEN 1 ELSE 0 END),0) i7
                             FROM ab01 a, tb90 b, tc90 c
                            WHERE a.aaa030=?::numeric AND a.aab001=b.aab001 AND b.atb900=c.atb900
                              AND c.aae00p IN ('1') AND $gate AND a.bae011=?""",
                        rAa03["aaa030"], prmAae002, prmAae002, acct)
                    tj["atj008"] = bd(g2["c0"]); tj["atj009"] = bd(g2["c10"]); tj["atj00a"] = bd(g2["c11"])
                    tj["atj00b"] = bd(g2["c12"]); tj["atj00c"] = bd(g2["c30"]); tj["atj00d"] = bd(g2["c20"])
                    tj["atj00e"] = bd(g2["c90"]); tj["atj00g"] = bd(g2["y1"]); tj["atj00h"] = bd(g2["y2"])
                    tj["atj00i"] = bd(g2["i1"]); tj["atj00j"] = bd(g2["i3"]); tj["atj00k"] = bd(g2["i2"])
                    tj["atj00l"] = bd(g2["i4"]); tj["atj00m"] = bd(g2["i7"])
                    tj["atj00f"] = tj["atj008"] // ATJ00F := ATJ008
                    // 组3: ATJ00N-T 劳务合作 (ae00p 2,3)
                    val g3 = jdbc.queryForMap(qtAab019Agg(
                        "a.aaa030=?::numeric AND c.aae00p IN ('2','3') AND $gate AND a.bae011=?",
                        "a.aab001=b.aab001 AND b.atb900=c.atb900", "a"),
                        rAa03["aaa030"], prmAae002, prmAae002, acct)
                    tj["atj00n"] = bd(g3["c0"]); tj["atj00o"] = bd(g3["c10"]); tj["atj00p"] = bd(g3["c11"])
                    tj["atj00q"] = bd(g3["c12"]); tj["atj00r"] = bd(g3["c30"]); tj["atj00s"] = bd(g3["c20"])
                    tj["atj00t"] = bd(g3["c90"])
                    // 组4: ATJ00U-011 派出人数 (同 WHERE)
                    val g4 = jdbc.queryForMap(qtAab019Agg(
                        "a.aaa030=?::numeric AND c.aae00p IN ('2','3') AND $gate AND a.bae011=?",
                        "a.aab001=b.aab001 AND b.atb900=c.atb900", "a"),
                        rAa03["aaa030"], prmAae002, prmAae002, acct)
                    tj["atj00u"] = bd(g4["c0"]); tj["atj00v"] = bd(g4["c10"]); tj["atj00w"] = bd(g4["c11"])
                    tj["atj00x"] = bd(g4["c12"]); tj["atj00y"] = bd(g4["c30"]); tj["atj00z"] = bd(g4["c20"])
                    tj["atj011"] = bd(g4["c90"])
                    // 组5: ATJ012-018 外包 (4,5,6)
                    val g5 = jdbc.queryForMap(qtAab019Agg(
                        "a.aaa030=?::numeric AND c.aae00p IN ('4','5','6') AND $gate AND a.bae011=?",
                        "a.aab001=b.aab001 AND b.atb900=c.atb900", "a"),
                        rAa03["aaa030"], prmAae002, prmAae002, acct)
                    tj["atj012"] = bd(g5["c0"]); tj["atj013"] = bd(g5["c10"]); tj["atj014"] = bd(g5["c11"])
                    tj["atj015"] = bd(g5["c12"]); tj["atj016"] = bd(g5["c30"]); tj["atj017"] = bd(g5["c20"])
                    tj["atj018"] = bd(g5["c90"])
                    // 组6: ATJ019-01D 外包人员 5 列
                    val g6 = jdbc.queryForMap(
                        """SELECT COUNT(1) c0,
                                  coalesce(SUM(CASE WHEN c.aae00p IN ('6') THEN 1 ELSE 0 END),0) p6,
                                  coalesce(SUM(CASE WHEN c.aae00p IN ('5') THEN 1 ELSE 0 END),0) p5,
                                  coalesce(SUM(CASE WHEN c.aae00p IN ('4') THEN 1 ELSE 0 END),0) p4,
                                  0 other
                             FROM ab01 a, tb90 b, tc90 c
                            WHERE a.aaa030=?::numeric AND a.aab001=b.aab001 AND b.atb900=c.atb900
                              AND c.aae00p IN ('4','5','6') AND $gate AND a.bae011=?""",
                        rAa03["aaa030"], prmAae002, prmAae002, acct)
                    tj["atj019"] = bd(g6["c0"]); tj["atj01a"] = bd(g6["p6"]); tj["atj01b"] = bd(g6["p5"])
                    tj["atj01c"] = bd(g6["p4"]); tj["atj01d"] = bd(g6["other"])
                    try {
                        val cols = tj.keys.joinToString(",")
                        val ph = tj.keys.joinToString(",") { "?" }
                        jdbc.update("INSERT INTO tj0z2 ($cols) VALUES ($ph)", *tj.values.toTypedArray())
                    } catch (e: Exception) {
                        val m = e.message ?: ""
                        if (m.contains("duplicate key") || m.contains("unique constraint")) {
                            // DUP_VAL_ON_INDEX → code 保持 1 继续
                        } else return fail(err(), "统计出错，原因为：${em1(e)}")
                    }
                }
            } catch (e: Se) {
                if (e.m != "__SKIP__") throw e
            }
        }
        return okEnv()
    }

    /** 前台工作量 aab019 七类型聚合器; extra: 额外 WHERE; joinFrom: null=单表 t */
    private fun qtAab019Agg(extra: String, join: String?, main: String): String {
        return """SELECT COUNT(1) c0,
              coalesce(SUM(CASE WHEN ${main}.aab019='10' THEN 1 ELSE 0 END),0) c10,
              coalesce(SUM(CASE WHEN ${main}.aab019='11' THEN 1 ELSE 0 END),0) c11,
              coalesce(SUM(CASE WHEN ${main}.aab019='12' THEN 1 ELSE 0 END),0) c12,
              coalesce(SUM(CASE WHEN ${main}.aab019='30' THEN 1 ELSE 0 END),0) c30,
              coalesce(SUM(CASE WHEN ${main}.aab019='20' THEN 1 ELSE 0 END),0) c20,
              coalesce(SUM(CASE WHEN ${main}.aab019='90' OR ${main}.aab019 IS NULL THEN 1 ELSE 0 END),0) c90
         FROM ${if (join != null) "ab01 $main, tb90 b, tc90 c" else "ab01 t"}
        WHERE $extra${if (join != null) " AND $join" else ""}"""
    }

    // ============================================================
    // PRC_结算汇总表 (L1325-1411)
    // 面: 年月格式→-1 费用年月格式不正确; 未结算单位行 ATB931 查无/多行→外层 -1 统计出错
    // ============================================================
    fun jshzb(prm: String?): Map<String, Any?> {
        try {
            val ymRaw = (prm ?: "") + "01"
            val ks = parseYmd8(ymRaw) ?: return fail(err(), "费用年月格式不正确")
            val js = java.sql.Date.valueOf(ks.toLocalDate().withDayOfMonth(
                java.time.YearMonth.from(ks.toLocalDate()).lengthOfMonth()).plusDays(1))
            val tj = LinkedHashMap<String, Any?>()
            tj["atj001"] = jdbc.queryForObject("SELECT COUNT(1) FROM tb93", BigDecimal::class.java)
            tj["atj001_1"] = jdbc.queryForObject(
                "SELECT COUNT(DISTINCT atb930) FROM tb96 WHERE aae002=?::numeric", BigDecimal::class.java, prm)
            tj["atj001_2"] = n(tj["atj001"]).subtract(n(tj["atj001_1"]))
            jdbc.update("DELETE FROM tj0z4 WHERE aae002=?::numeric", prm)
            // MINUS → EXCEPT
            val missings = jdbc.queryForList(
                """SELECT atb930 FROM tb90 a, tb93 b WHERE a.atb900=b.atb900
                   EXCEPT SELECT atb930 FROM tb96 WHERE aae002=?::numeric""", prm)
            for (r in missings) {
                val tj1 = LinkedHashMap<String, Any?>()
                tj1["aae002"] = prm?.toBigDecimalOrNull()
                tj1["atj001"] = "未结算单位"
                tj1["atb930"] = r["atb930"] as? BigDecimal
                // 源: SELECT INTO 不接异常 → 查无/多行外抛 (外层 -1 统计出错)
                val lk = jdbc.queryForList(
                    """SELECT a.atb931, b.aab004 FROM tb93 a, tb90 b
                        WHERE a.atb900=b.atb900 AND a.atb930=?::numeric""", r["atb930"])
                val rr = when (lk.size) {
                    0 -> throw Se("ORA-01403: 未找到任何数据")
                    1 -> lk[0]
                    else -> throw Se("ORA-01422: 实际返回的行数超出请求的行数")
                }
                tj1["atb931"] = rr["atb931"]?.toString()
                tj1["aab004"] = rr["aab004"]?.toString()
                try {
                    jdbc.update(
                        """INSERT INTO tj0z4 (aae002, atj001, atb930, atb931, aab004)
                            VALUES (?, ?, ?, ?, ?)""",
                        tj1["aae002"], tj1["atj001"], tj1["atb930"], tj1["atb931"], tj1["aab004"])
                } catch (e: Exception) {
                    throw Se("统计出错，原因为：${em1(e)}")
                }
            }
            val t2 = jdbc.queryForMap(
                """SELECT COUNT(1) c, coalesce(SUM(coalesce(atb971,0)),0) s FROM tb97
                    WHERE dstatus='1' AND aae136 >= ?::date AND aae136 < ?::date""", ks, js)
            tj["atj002"] = bd(t2["c"]); tj["atj002_1"] = bd(t2["s"])
            val t3 = jdbc.queryForMap(
                """SELECT COUNT(1) c, coalesce(SUM(coalesce(b.atb9a1,0)),0) s
                     FROM tb96 a, tb9a b WHERE a.atb960=b.ukey AND a.aae002=?::numeric""", prm)
            tj["atj003"] = bd(t3["c"]); tj["atj003_1"] = bd(t3["s"])
            val t4 = jdbc.queryForMap(
                """SELECT COUNT(1) c, coalesce(SUM(coalesce(atb961,0)),0) s FROM tb96
                    WHERE atb96z='1' AND aae002=?::numeric""", prm)
            tj["atj004"] = bd(t4["c"]); tj["atj004_1"] = bd(t4["s"])
            tj["aae002"] = prm?.toBigDecimalOrNull()
            jdbc.update("DELETE FROM tj0z3 WHERE aae002=?::numeric", prm)
            jdbc.update(
                """INSERT INTO tj0z3 (aae002, atj001, atj001_1, atj001_2, atj002, atj002_1, atj003, atj003_1, atj004, atj004_1)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                tj["aae002"], tj["atj001"], tj["atj001_1"], tj["atj001_2"], tj["atj002"],
                tj["atj002_1"], tj["atj003"], tj["atj003_1"], tj["atj004"], tj["atj004_1"])
            return okEnv()
        } catch (e: Se) {
            return fail(err(), e.m)
        } catch (e: Exception) {
            return fail(err(), "统计出错，原因为：${em1(e)}")
        }
    }

    /** TO_DATE(v,'yyyy-mm-dd') 8 位年月日宽松 (065 odYmd8 同款) */
    private fun parseYmd8(v: String?): java.sql.Date? {
        if (v == null || v.length != 8 || !v.all { it.isDigit() }) return null
        val mm = v.substring(4, 6).toIntOrNull() ?: return null
        val day = v.substring(6, 8).toIntOrNull() ?: return null
        if (mm !in 1..12) return null
        val y = v.substring(0, 4).toIntOrNull() ?: return null
        if (day !in 1..java.time.YearMonth.of(y, mm).lengthOfMonth()) return null
        return java.sql.Date.valueOf(java.time.LocalDate.of(y, mm, day))
    }

    // ============================================================
    // PRC_职介_月报 (PKG_职介_月报 L8-336)
    // 面: 坏用户→-1 参数错误: prm_aae011参数不正确. (OUT envelope);
    //     有效用户→任意 topic 均未捕获异常逃逸 (外层 WHEN OTHERS 内 IS_OPEN 二次抛
    //     ORA-01403; 动态视图两侧均缺 → Kotlin 抛 Se→网关无捕获→HTTP 错误面)
    // ============================================================
    fun yuebao(pTjzt: String?, pAaa020: String?, pYear: String?, pMonth: String?, pAae011: String?): Map<String, Any?> {
        val users = try {
            jdbc.queryForList("SELECT * FROM sys_org_user_unit WHERE aae011=?", pAae011)
        } catch (e: Exception) {
            emptyList<Map<String, Any?>>()
        }
        if (users.size != 1) return fail(err(), "参数错误: prm_aae011参数不正确.")
        // 用户有效 → 走动态视图路径 (V_CC20YB/V_CB21YB/V_CC22YB 两侧均不存在)
        // 任何 topic: 外层 handler 的 IS_OPEN 二次抛 ORA-01403 → 未捕获逃逸 (实证 chk22)
        try {
            val (sqls, _) = ybDispatch(pTjzt) // 无效 topic → RAISE -20000 亦被外层吞
            for (sql in sqls) jdbc.queryForList(sql) // 视图不存在 → 异常 → 外层转 01403
        } catch (e: Exception) {
            throw Se("ORA-01403: 未找到任何数据")
        }
        throw Se("ORA-01403: 未找到任何数据") // 不可达 (视图恒缺), 双保险
    }

    /** 月报 topic 分派 (结构保留; PG 无动态视图, 仅拼 SQL 供失败面) */
    private fun ybDispatch(tjzt: String?): Pair<List<String>, String> {
        val c = tjzt ?: ""
        return when {
            c.startsWith("1") -> when (c) {
                "11" -> Pair(listOf("SELECT acc20o, aac011, aac004 FROM v_cc20yb"), c)
                "12" -> Pair(listOf("SELECT aca111, aac006, aac011, aac004 FROM v_cc20yb"), c)
                "13" -> Pair(listOf("SELECT aca11m, aac011, aac015 FROM v_cc20yb"), c)
                "14" -> Pair(listOf("SELECT aac009 FROM v_cc20yb"), c)
                "15" -> Pair(listOf("SELECT acc20k FROM v_cc20yb"), c)
                else -> throw Se("ORA-20000: 没有该月报类型对应的统计过程")
            }
            c.startsWith("2") -> when (c) {
                "21" -> Pair(listOf("SELECT aab022, aab020, aab021 FROM v_cb21yb"), c)
                "23" -> Pair(listOf("SELECT aab019 FROM v_cb21yb"), c)
                else -> throw Se("ORA-20000: 没有该月报类型对应的统计过程")
            }
            c.startsWith("3") -> when (c) {
                "31" -> Pair(listOf("SELECT aca111, aab022, aac011 FROM v_cb21yb"), c)
                "32" -> Pair(listOf("SELECT aca11m, aab022, aac006 FROM v_cb21yb"), c)
                "33" -> Pair(listOf("SELECT aca11m, aac015 FROM v_cb21yb"), c)
                "35" -> Pair(listOf("SELECT aab022, aab020 FROM v_cb21yb"), c)
                "36" -> Pair(listOf("SELECT aac004 FROM v_cb21yb"), c)
                "38" -> Pair(listOf("SELECT aab019 FROM v_cb21yb"), c)
                else -> throw Se("ORA-20000: 没有该月报类型对应的统计过程")
            }
            else -> throw Se("ORA-20000: 没有该月报类型对应的统计过程")
        }
    }
}

// ============================================================
// /proc 注册面 (13 件)
// ============================================================
@Component
class TdStatGzbProc(private val c: TdStatCases) : ProcHandler {
    override fun procName() = "PKG_RCPQ_TJ.FUN_工资表"
    @Transactional
    override fun handle(params: Map<String, Any?>) =
        c.funGzb(params["prm_atb930"]?.toString(), params["prm_aae002"]?.toString())
}

@Component
class TdStatNsrProc(private val c: TdStatCases) : ProcHandler {
    override fun procName() = "PKG_RCPQ_TJ.FUN_员工年收入统计表"
    @Transactional
    override fun handle(params: Map<String, Any?>) =
        c.funNsr(params["prm_aab001"]?.toString(), params["prm_aae002"]?.toString())
}

@Component
class TdStatWlkProc(private val c: TdStatCases) : ProcHandler {
    override fun procName() = "PKG_RCPQ_TJ.FUN_往来款分类统计"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.funWlkfltj(
        params["prm_aae002_beg"]?.toString(), params["prm_aae002_end"]?.toString(),
        params["prm_aab001"]?.toString())
}

@Component
class TdStatNdrProc(private val c: TdStatCases) : ProcHandler {
    override fun procName() = "PKG_RCPQ_TJ.FUN_年平均人数统计"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.funNdrs(
        params["prm_aae002_beg"]?.toString(), params["prm_aae002_end"]?.toString())
}

@Component
class TdStatGlfflProc(private val c: TdStatCases) : ProcHandler {
    override fun procName() = "PKG_RCPQ_TJ.FUN_管理费分项明细汇总"
    @Transactional
    override fun handle(params: Map<String, Any?>) =
        c.funGlfflhz(params["prm_aae002"]?.toString())
}

@Component
class TdStatGlflProc(private val c: TdStatCases) : ProcHandler {
    override fun procName() = "PKG_RCPQ_TJ.FUN_管理费分类统计"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.funGlfltj(
        params["prm_aae002_beg"]?.toString(), params["prm_aae002_end"]?.toString())
}

@Component
class TdStatRyProc(private val c: TdStatCases) : ProcHandler {
    override fun procName() = "PKG_RCPQ_TJ.FUN_人员统计"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.funRytj(
        params["prm_aae002"]?.toString(), params["prm_label"]?.toString(),
        params["prm_flag"]?.toString())
}

@Component
class TdStatWarmProc(private val c: TdStatCases) : ProcHandler {
    override fun procName() = "PKG_RCPQ_TJ.PRC_WARM_SUGGESTION"
    @Transactional
    override fun handle(params: Map<String, Any?>) =
        c.warmSuggestion(params["prm_aae011"]?.toString())
}

@Component
class TdStatJyqkProc(private val c: TdStatCases) : ProcHandler {
    override fun procName() = "PKG_统计报表.PRC_劳务派遣单位经营情况统计表"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.jyqkTjb(
        params["prm_aae002"]?.toString(), params["prm_aaa030"]?.toString(),
        params["prm_account"]?.toString(), params["prm_aae011"]?.toString())
}

@Component
class TdStatZzzzProc(private val c: TdStatCases) : ProcHandler {
    override fun procName() = "PKG_统计报表.PRC_终止劳务派遣服务统计表"
    @Transactional
    override fun handle(params: Map<String, Any?>) =
        c.zzzzTjtj(params["prm_aae002"]?.toString())
}

@Component
class TdStatQtgzlProc(private val c: TdStatCases) : ProcHandler {
    override fun procName() = "PKG_统计报表.PRC_前台工作量统计"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.qtgzltj(
        params["prm_aae002"]?.toString(), params["prm_aaa030"]?.toString(),
        params["prm_aae011"]?.toString())
}

@Component
class TdStatJshzProc(private val c: TdStatCases) : ProcHandler {
    override fun procName() = "PKG_统计报表.PRC_结算汇总表"
    @Transactional
    override fun handle(params: Map<String, Any?>) =
        c.jshzb(params["prm_aae002"]?.toString())
}

@Component
class TdStatYbProc(private val c: TdStatCases) : ProcHandler {
    override fun procName() = "PKG_职介_月报.PRC_职介_月报"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.yuebao(
        params["p_tjzt"]?.toString(), params["p_aaa020"]?.toString(),
        params["p_year"]?.toString(), params["p_month"]?.toString(),
        params["p_aae011"]?.toString())
}
