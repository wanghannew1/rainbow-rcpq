package com.jlrc.rcpq.web

import org.springframework.http.HttpStatus
import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.transaction.annotation.Transactional
import org.springframework.web.bind.annotation.*

/** 工作台业务拒绝(守卫失败等): 400 + {"error": 文案} 透出(api.js post 取 error 字段), 不没入 Boot 默认 500 无消息体。 */
class WbReject(msg: String) : RuntimeException(msg)

/** WbReject 专属错误面——只接管本异常类型, 其余路径行为不变(桥单 127 三类面不扩)。 */
@RestControllerAdvice
class WbRejectAdvice {
    @ExceptionHandler(WbReject::class)
    @ResponseStatus(HttpStatus.BAD_REQUEST)
    fun reject(e: WbReject): Map<String, Any?> = mapOf("error" to (e.message ?: "业务拒绝"), "code" to -30004)
}

/**
 * 业务员工作台辅助端点(窄口径白名单, 供 static/index.html 使用; 无自由 SQL 面)。
 * 每个端点对应一个业务动作的批次准备/状态查询, 业务校验与提交仍走 /proc 与 /interaction。
 */
@RestController
@RequestMapping("/wb")
class WorkbenchController(private val jdbcTemplate: JdbcTemplate,
                          private val baopan: BaopanExporter,
                          private val audit: AuditLog) {

    private fun nextval(seq: String) = jdbcTemplate.queryForObject("SELECT nextval('$seq')", Long::class.java)!!

    @PostMapping("/next-batch")
    fun nextBatch(): Map<String, Any?> = mapOf("ace100" to nextval("seq_ce10_ace100"))

    /** 新签导入批次行(tc90_bp), 字段白名单逐一绑定(含校验必填: 身份证有效期/联系电话/协议首签日期/服务费标准) */
    data class HireRow(
        val aac002: String, val aac003: String, val aae00p: String,
        val atb930: Long, val atb900: Long, val aab001: Long,
        val atc90a: String, val atc90c: String, val atc90d: String?,
        val atc905: String, val aae002: String, val aaa401: String?,
        val aaa100: String?, val aaa203: String?, val aaa301: String?,
        val aab004: String?,
        val aae005: String, val atc90ax: String, val atc90b: String,
        val atb90a: String, val atb90b: String?,
    )

    @PostMapping("/hire-batch")
    fun hireBatch(@RequestBody r: HireRow): Map<String, Any?> {
        audit.log(null, "wb:hire-batch", null, r)
        val ace = nextval("seq_ce10_ace100")
        jdbcTemplate.update(
            """INSERT INTO tc90_bp (id, ace100, aac002, aac003, aac005, aac012, aae00p, aac009, atc90a,
               atc90c, atc90d, atc905, aae002, aaa401, aaa100, aaa203, aaa301,
               aae005, atc90ax, atc90b, atb90a, atb90b, atb930, atb900, aab001, aab004)
               VALUES (nextval('seq_tc90_id'), ?, ?, ?, '01-汉族', '91-其他人员', ?, '10-城镇失业',
               ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?::numeric, ?::numeric, ?, ?, ?, ?)""",
            ace, r.aac002, r.aac003, r.aae00p, r.atc90a, r.atc90c, r.atc90d, r.atc905, r.aae002,
            r.aaa401, r.aaa100, r.aaa203, r.aaa301, r.aae005, r.atc90ax, r.atc90b,
            r.atb90a, r.atb90b ?: "0", r.atb930, r.atb900, r.aab001, r.aab004 ?: "单位名")
        return mapOf("ace100" to ace)
    }

    /** 审核台: 合同行 + 待审 TB91 行(20) */
    @GetMapping("/audit-row/{atc900}")
    fun auditRow(@PathVariable atc900: Long): Map<String, Any?> {
        val tc90 = jdbcTemplate.queryForMap(
            "SELECT atc900, aac003, atb90r, aac001 FROM tc90 WHERE atc900=?", atc900)
        val tb91 = jdbcTemplate.queryForMap(
            "SELECT atb910, atb91z, atb911, atb912 FROM tb91 WHERE atb91z=? AND atb911='20' " +
                "ORDER BY atb910 DESC LIMIT 1", atc900)
        return mapOf("tc90" to tc90, "tb91" to tb91)
    }

    /** 工资核对: 编制 TC93 当月行(从合同带单位/结算单元/经办信息) + 核对批次行。
     *  桥单 20261204-133 T3(回执 132 发现 5 定谳落地): atc93p 初值按户头代发标志分道——
     *  旧 prc_工资名册导出保存按结算单元查户头 SELECT ATB90Y FROM V_AB01_TB90_TB93
     *  WHERE ATB930=?(工资发放 body:320-330)→DECODE(ATB90Y,'0','0','1')(body:646,
     *  '0'=代发单元免审, 其余含查 NULL 需审); aae011 去 'jiaq' 硬编码=会话经办人
     *  (旧=PRM_AAE011, body:318 SELECT * FROM SYS_ORG_USER_UNIT WHERE AAE011=PRM_AAE011)。 */
    data class SalarySetup(
        val atc900: Long, val ym: Long, val atc93aa: String, val atb930: Long,
        val aae011: String?,
    )

    @PostMapping("/salary-setup")
    fun salarySetup(@RequestBody r: SalarySetup): Map<String, Any?> {
        audit.log(null, "wb:salary-setup", null, r)
        val exists = jdbcTemplate.queryForObject(
            "SELECT COUNT(*) FROM tc93 WHERE atc900=? AND atc931=?",
            Int::class.java, r.atc900, r.ym) ?: 0
        if (exists == 0) {
            val atb90y = jdbcTemplate.queryForList(
                "SELECT atb90y FROM v_ab01_tb90_tb93 WHERE atb930=?", r.atb930)
                .firstOrNull()?.get("atb90y")?.toString()
            val atc93p = if (atb90y == "0") "0" else "1" // DECODE(ATB90Y,'0','0','1'): NULL→'1'
            jdbcTemplate.update(
                """INSERT INTO tc93 (atc900, atc930, baz001, baz002, atb900, aab001, aab004, atb930,
                   atb931, aac001, aac002, aac003, atc931, atc932, atc937, aae001, atc93aa, atc93x,
                   atc93p, aae011)
                   SELECT ?, nextval('seq_tc93_atc930'), nextval('seq_sys_baz001'), nextval('seq_sys_baz002'),
                   t.atb900, t.aab001, t.aab004, t.atb930, t.atc90x, t.aac001, t.aac002, t.aac003,
                   ?, ?, '1', ?, ?::numeric, ?::numeric, ?, ? FROM tc90 t WHERE t.atc900=?""",
                r.atc900, r.ym, r.ym, r.ym, r.atc93aa, r.atc93aa, atc93p, r.aae011 ?: "", r.atc900)
        }
        val atc930 = jdbcTemplate.queryForObject(
            "SELECT atc930 FROM tc93 WHERE atc900=? AND atc931=? LIMIT 1",
            Long::class.java, r.atc900, r.ym)!!
        val aac002 = jdbcTemplate.queryForObject(
            "SELECT aac002 FROM tc93 WHERE atc930=?", String::class.java, atc930)
        val aac003 = jdbcTemplate.queryForObject(
            "SELECT aac003 FROM tc93 WHERE atc930=?", String::class.java, atc930)
        val ace = nextval("seq_ce10_ace100")
        val bid = jdbcTemplate.queryForObject("SELECT COALESCE(MAX(id)+1,1) FROM tc93_bp1", Long::class.java)
        jdbcTemplate.update(
            """INSERT INTO tc93_bp1 (id, ace100, aac002, aac003, atc93aa, atc93k, atc93m)
               VALUES (?, ?, ?, ?, ?, '0', '0')""",
            bid, ace, aac002, aac003, r.atc93aa)
        return mapOf("ace100" to ace, "atc930" to atc930)
    }

    /** 到账批次行(tb97_bp) */
    data class ArrivalRow(val abp001: String, val abp002: String, val abp005: String)

    @PostMapping("/arrival-batch")
    fun arrivalBatch(@RequestBody r: ArrivalRow): Map<String, Any?> {
        audit.log(null, "wb:arrival-batch", null, r)
        val ace = nextval("seq_ce10_ace100")
        jdbcTemplate.update(
            "INSERT INTO tb97_bp (id, ace100, abp001, abp002, abp005) VALUES (nextval('seq_tb97_bp_id'), ?, ?, ?, ?)",
            ace, r.abp001, r.abp002, r.abp005)
        return mapOf("ace100" to ace)
    }

    /** 发票批次行(tb99_bp): 固定借发票/普票 + 人事代理服务费一项 */
    data class InvoiceRow(val abp001: String, val abp004: String)

    @PostMapping("/invoice-batch")
    fun invoiceBatch(@RequestBody r: InvoiceRow): Map<String, Any?> {
        audit.log(null, "wb:invoice-batch", null, r)
        val ace = nextval("seq_ce10_ace100")
        jdbcTemplate.update(
            """INSERT INTO tb99_bp (id, ace100, aaa030, aaa031, abp001, abp002, abp003, abp004)
               VALUES (nextval('seq_tb99_id'), ?, 1, '工作台', ?, '1-借发票', '1-普票', ?)""",
            ace, r.abp001, r.abp004)
        return mapOf("ace100" to ace)
    }

    /** 续签批次行(tc90_bp3), 合同要素从生效合同带出 */
    data class RenewRow(
        val aac002: String, val aac003: String, val atc90c: String, val atc90d: String,
    )

    @PostMapping("/renew-batch")
    fun renewBatch(@RequestBody r: RenewRow): Map<String, Any?> {
        audit.log(null, "wb:renew-batch", null, r)
        val ace = nextval("seq_ce10_ace100")
        jdbcTemplate.update(
            """INSERT INTO tc90_bp3 (id, ace100, aac002, aac003, atb930, aab001, aab004, aab004_1,
               aae00b, atc908, atc90a, atc90c, atc90d)
               SELECT nextval('seq_tc90_bp3_id'), ?, ?, ?, t.atb930, t.aab001, t.aab004,
               '续签', 'R1', '续签岗', '1-固定期限', ?, ? FROM tc90 t
               WHERE t.aac002=? AND t.aac003=? AND t.atb90r='3' LIMIT 1""",
            ace, r.aac002, r.aac003, r.atc90c, r.atc90d, r.aac002, r.aac003)
        return mapOf("ace100" to ace)
    }

    // ---------- 查询面(只读, 白名单列, LIMIT 封顶) ----------

    /** 待审队列: 新签审核流水 TB91(类型 20/标志 2 待审) + 合同要素 */
    @GetMapping("/audit-queue")
    fun auditQueue(): List<Map<String, Any?>> = jdbcTemplate.queryForList(
        """SELECT b.atb910, b.atb91z AS atc900, b.aae036,
           t.aac002, t.aac003, t.atc90a, t.atc90c, t.atc90d, t.atc905, t.aab004, t.atb90r
           FROM tb91 b JOIN tc90 t ON t.atc900 = b.atb91z
           WHERE b.atb911='20' AND b.atb912='2'
           ORDER BY b.atb910 DESC LIMIT 200""")

    /** 批次查询: 按白名单表序探测 ace100 所属批次表, 返回逐行 ace10a(3过/2拒/1完成)+ace10b(原因) */
    @GetMapping("/batch/{ace100}")
    fun batch(@PathVariable ace100: Long): Map<String, Any?> {
        val specs = listOf(
            "tc90_bp" to listOf("aac002", "aac003", "atc90a", "atc90c", "atc90d", "atc905", "ace10a", "ace10b"),
            "tc90_bp1" to listOf("aac002", "aac003", "atc90i", "aae003", "atc90k", "ace10a", "ace10b"),
            "tc90_bp2" to listOf("aac002", "aac003", "aae005", "atc908", "ace10a", "ace10b"),
            "tc90_bp3" to listOf("aac002", "aac003", "atc90a", "atc90c", "atc90d", "ace10a", "ace10b"),
            "tc90_bp4" to listOf("aac002", "aac003", "atc90c", "aaa100", "ace10a", "ace10b"),
            "tc93_bp1" to listOf("aac002", "aac003", "atc93aa", "ace10a", "ace10b"),
            "tb97_bp" to listOf("abp001", "abp002", "abp003", "abp005", "ace10a", "ace10b"),
            "tb97_bp01" to listOf("abp001", "abp002", "abp003", "abp005", "ace10a", "ace10b"),
            "tb97_bp02" to listOf("abp001", "abp002", "abp003", "abp004", "ace10a", "ace10b"),
            "tb99_bp" to listOf("abp001", "abp002", "abp004", "ace10a", "ace10b"),
            // 专项五套批次表(2026-11-21, 特殊登记导入页)
            "tc04_bp" to listOf("aac003", "aaa005", "aae002", "atc042", "ace10a", "ace10b"),
            "tc05_bp" to listOf("aac002", "aac003", "atb9b1", "atc051", "atc052", "atc053", "ace10a", "ace10b"),
            "tc06_bp" to listOf("aac002", "aac003", "atc061", "atc06a", "atc06c", "ace10a", "ace10b"),
            "tc07_bp" to listOf("aac002", "aac003", "bba200", "baa200", "ace10a", "ace10b"),
            "td04_bp" to listOf("aac002", "aac003", "atd041", "atd042", "atd043", "ace10a", "ace10b"),
            // 税务五套批次表(2026-11-30, 税务工作台; 桥单 056, 07-税务组 §1/2/6/7/8)
            "tc30_bp" to listOf("aac002", "aac003", "abp003", "abp00b", "abp00c", "abp00d", "abp00e", "abp00f",
                "abp00n", "abp00o", "abp00q", "abp00r", "atc900", "aae002", "ace10a", "ace10b"),
            "tc30_bp04" to listOf("aac002", "aac003", "abp003", "abp004", "abp00h", "abp00i", "abp00j", "abp00r",
                "abp00u", "abp00v", "abp00w", "abp00x", "abp00y", "atc900", "aae002", "ace10a", "ace10b"),
            "tc31_bp" to listOf("aac002", "aac003", "abp003", "abp006", "abp00h", "abp00i", "abp00j", "abp00r",
                "abp00u", "abp00v", "abp00w", "abp00x", "abp00y", "aae002", "ace10a", "ace10b"),
            "tc32_bp" to listOf("aac002", "aac003", "aae002", "abp005", "ace10a", "ace10b"),
            "tc93_ssbp" to listOf("aac002", "aac003", "s_date", "sslb", "ssje", "year", "ace10a", "ace10b"),
        )
        for ((table, cols) in specs) {
            val rows = jdbcTemplate.queryForList(
                "SELECT id, ${cols.joinToString(", ")} FROM $table WHERE ace100=? ORDER BY id", ace100)
            if (rows.isNotEmpty()) {
                val header = runCatching {
                    jdbcTemplate.queryForMap(
                        "SELECT aae019, aae036 FROM ce10 WHERE ace100=?", ace100)
                }.getOrNull()
                return mapOf("table" to table, "header" to header, "rows" to rows)
            }
        }
        return mapOf("table" to null, "header" to null, "rows" to emptyList<Map<String, Any?>>())
    }

    /** 合同搜索: 身份证/姓名模糊或合同号精确, 供各表单选择器 */
    @GetMapping("/contract-search")
    fun contractSearch(@RequestParam q: String): List<Map<String, Any?>> {
        val like = "%$q%"
        return jdbcTemplate.queryForList(
            """SELECT atc900, aac002, aac003, atb90r, atc90a, atc90c, atc90d, atc905,
               aab001, aab004, atb930, atb900 FROM tc90
               WHERE aac002 LIKE ? OR aac003 LIKE ? OR atc900::text = ?
               ORDER BY atc900 DESC LIMIT 50""", like, like, q)
    }

    /** 单位清单( distinct 单位编号+名称, 附协议数) */
    @GetMapping("/units")
    fun units(): List<Map<String, Any?>> = jdbcTemplate.queryForList(
        """SELECT aab001, aab004, count(*) AS agreements FROM tb90
           GROUP BY aab001, aab004 ORDER BY aab001 LIMIT 2000""")

    /** 派遣协议(TB90, 协议号倒序); 可按单位过滤, 不带参返回全部(带单位名做标签) */
    @GetMapping("/agreements")
    fun agreements(@RequestParam(required = false) aab001: Long?): List<Map<String, Any?>> =
        if (aab001 == null) jdbcTemplate.queryForList(
            "SELECT atb900, aab001, aab004 FROM tb90 ORDER BY atb900 DESC LIMIT 2000")
        else jdbcTemplate.queryForList(
            "SELECT atb900, aab001, aab004 FROM tb90 WHERE aab001=? ORDER BY atb900 DESC", aab001)

    /** 参保属地(区划): 从存量数据反向提取 12 位代码→名称映射(库内无区划字典表, 旧系统为手敲文本) */
    @GetMapping("/regions")
    fun regions(): List<Map<String, Any?>> {
        val raw = jdbcTemplate.queryForList(
            """SELECT DISTINCT aaa100 FROM tc90_bp WHERE aaa100 ~ '^[0-9]{12}' LIMIT 200""") +
            jdbcTemplate.queryForList(
                """SELECT DISTINCT aab301::text AS aaa100 FROM tb90
                   WHERE aab301 IS NOT NULL AND aab301 ~ '^[0-9]{12}' LIMIT 200""")
        val map = LinkedHashMap<String, String?>()
        for (row in raw) {
            val v = row["aaa100"]?.toString() ?: continue
            val code = v.substring(0, 12)
            val name = v.removePrefix(code).trimStart('-', '/', '　').ifEmpty { null }
            map.putIfAbsent(code, name)
        }
        return map.map { (code, name) -> mapOf("code" to code, "name" to (name ?: code)) }
    }

    /** 结算单元(TB93), 可按单位过滤; atb900=绑定的派遣协议(全量填充, 联动反填用)。
     *  单299 池② I064 P8/I014 P4: 带 zzz011 参走视图基查=旧 QuickSearch configId=tb93 同源
     *  (QuickSearchConfig.xml: FROM V_AB01_TB90_TB93 WHERE (aab004/ atb931 LIKE) and
     *  atb90r='3' and @value order by atb900,atb930 desc; @value=非 leader zzz011='经办')
     *  ——按面传参勿全局(既有无参面行为不变) */
    @GetMapping("/settle-units")
    fun settleUnits(@RequestParam(required = false) aab001: Long?,
                    @RequestParam(required = false) zzz011: String?): List<Map<String, Any?>> =
        when {
            !zzz011.isNullOrEmpty() -> jdbcTemplate.queryForList(
                """SELECT atb930, atb931, aab004 FROM v_ab01_tb90_tb93
                   WHERE atb90r = '3' AND zzz011 = ? ORDER BY atb900, atb930 DESC LIMIT 2000""", zzz011)
            aab001 == null -> jdbcTemplate.queryForList(
                "SELECT atb930, atb931, aab001, atb900 FROM tb93 ORDER BY atb930 LIMIT 2000")
            else -> jdbcTemplate.queryForList(
                "SELECT atb930, atb931, aab001, atb900 FROM tb93 WHERE aab001=? ORDER BY atb930", aab001)
        }

    /** 险金户头主档案(AB01.AAA030 全量 distinct) — 各工作台户头下拉的主数据源
     *  (hz/heads 为推送态下拉, 未推送月份为空时用此兜底) */
    @GetMapping("/aaa030s")
    fun aaa030s(): List<Map<String, Any?>> = jdbcTemplate.queryForList(
        """SELECT aaa030, (array_agg(aaa031 ORDER BY aae036 DESC NULLS LAST))[1] AS aaa031,
                  count(*) AS units
           FROM ab01 WHERE aaa030 IS NOT NULL GROUP BY aaa030 ORDER BY aaa030""")

    /** 参保属地(AA12 × TC90 四线属地列实际使用值; 全量 AA12 有 1.4 万区划, 只给真实使用域) */
    @GetMapping("/districts")
    fun districts(): List<Map<String, Any?>> = jdbcTemplate.queryForList(
        """SELECT a.id, a.label FROM (
             SELECT DISTINCT aaa100 AS d FROM tc90 UNION
             SELECT DISTINCT aaa110 FROM tc90 UNION
             SELECT DISTINCT aaa120 FROM tc90 UNION
             SELECT DISTINCT aaa130 FROM tc90) x
           JOIN aa12 a ON a.id = x.d WHERE x.d IS NOT NULL ORDER BY a.id""")

    /** 经办人(SYS_ORG_USER_UNIT)+isleader(SYS_ORG_USER_EXT_LEMIS)。
     *  单299 池② 活过滤基座: 旧 common.js:2671 `select isleader from SYS_ORG_USER_EXT_LEMIS
     *  where aae011='...'`(同键 aae011·LEFT JOIN 缺行='0'=非 leader, 与旧查无行同语义);
     *  旧页 doQuery 非 leader zzz011/aae011 活过滤(hm/tdhaa/bc/hff 族)以此为开关面 */
    @GetMapping("/opers")
    fun opers(): List<Map<String, Any?>> = jdbcTemplate.queryForList(
        """SELECT u.account, u.aae011, u.aae019, u.aae017, u.aae020, u.aae022,
               COALESCE(e.isleader, '0') AS isleader
           FROM sys_org_user_unit u
           LEFT JOIN sys_org_user_ext_lemis e ON e.aae011 = u.aae011
           ORDER BY u.aae011""")

    /** 码表(AA10): 白名单类别 → "代码-名称"串(库内存储格式, 如 1-派遣) */
    /** 码表(AA10): 白名单类别 → 行{aaa102, aaa103, "代码-名称"串(库内存储格式, 如 1-派遣)}。
     *  桥单 20261204-130 T1: 白名单扩 ATB911(25 码)/ATB912(4 码)两族(PG aa10 实查 2026-12-04
     *  两族有同步正本, 03 册义务 1+发现 2 立项); aaa103 裸名列新增(前端按 aaa102/aaa103 消费,
     *  既有 .item 消费面不受影响)。命中失败返回空表的语义不变。 */
    @GetMapping("/codes")
    fun codes(@RequestParam category: String): List<Map<String, Any?>> {
        val allowed = setOf("AAE00P", "ATC90A", "ATC90K", "AAC005", "AAC009",
            "AAC011", "AAC012", "ATC909", "AAC013", "ATB911", "ATB912",
            // 单299 池② I025 P11: tddb 主面条件码表 6 类(旧 tddb_cont.jsp form_1 renderType
            // 字典绑定; PG aa10 在册实拍 34/5/2/2/2/6 行·salary.js tddbLoadCodes)
            "AAB020", "ATB904", "ATB90Y", "ATB90AA", "ATB90T", "AAB00E",
            // 309 批 I147-tdla: 条件域 3 下拉+网格 4 码表列(旧 tdla_cont.jsp renderType
            // codelist lemis_codelist_* 绑定·PG aa10 在册实拍 ATC8M3 3/ATC8M4 2/ATC937 5/
            // BBB002 714/AAE119 4 行·tdla.js tdlaLoadCodes)
            "ATC8M3", "ATC8M4", "ATC937", "BBB002", "AAE119")
        if (category !in allowed) return emptyList()
        return jdbcTemplate.queryForList(
            """SELECT aaa102, aaa103, aaa102||'-'||aaa103 AS item FROM aa10
               WHERE aaa100=? ORDER BY aaa102""", category)
    }

    // ── 税务工作台查询面(桥单 056, 07-税务组; 查询面 Controller 先例, 只读) ──

    /** 险金户头(aa03×ab01, 报盘三页的 aaa030 下拉; label=aaa030+户头名) */
    @GetMapping("/tax/heads")
    fun taxHeads(): List<Map<String, Any?>> = jdbcTemplate.queryForList(
        """SELECT a.aaa030::bigint AS aaa030, b.aab001,
               COALESCE(b.aaa031, a.aaa031, '') AS aaa031
           FROM aa03 a JOIN ab01 b ON b.aaa030 = a.aaa030
           ORDER BY a.aaa030""")

    /** TC30_BP01 人员增减报盘行(报盘后预览+导出) */
    @GetMapping("/tax/bp01")
    fun taxBp01(@RequestParam aaa030: String, @RequestParam aae002: String): List<Map<String, Any?>> =
        jdbcTemplate.queryForList(
            """SELECT id, aac003, aac002, abp002, abp003, abp004, abp005, abp007, abp008, abp009,
               abp00a, atc30z, abp006, aaa030, aaa031, aac001, atc900, aae002, aae011
               FROM tc30_bp01 WHERE aaa030=? AND aae002=? ORDER BY id""", aaa030.toLong(), aae002.toLong())

    /** TC30_BP02 薪金报盘行 */
    @GetMapping("/tax/bp02")
    fun taxBp02(@RequestParam aaa030: String, @RequestParam aae002: String): List<Map<String, Any?>> =
        jdbcTemplate.queryForList(
            """SELECT id, aac003, aac002, abp000, abp00r, abp003, abp004, abp005, abp006, abp007,
               abp008, aae013, aaa030, aaa031, atc900, aae002, aae011
               FROM tc30_bp02 WHERE aaa030=? AND aae002=? ORDER BY id""", aaa030.toLong(), aae002.toLong())

    /** TC30_BP03 一次性奖金报盘行 */
    @GetMapping("/tax/bp03")
    fun taxBp03(@RequestParam aaa030: String, @RequestParam aae002: String): List<Map<String, Any?>> =
        jdbcTemplate.queryForList(
            """SELECT id, aac003, aac002, abp003, aaa030, aaa031, atc900, aae002, aae011
               FROM tc30_bp03 WHERE aaa030=? AND aae002=? ORDER BY id""", aaa030.toLong(), aae002.toLong())

    /** TC93_DB 税收比对结果行(tdcj 确认网格 + tdcm 只读查询) */
    @GetMapping("/tax/db")
    fun taxDb(@RequestParam year: String): List<Map<String, Any?>> = jdbcTemplate.queryForList(
        """SELECT id, aac003, aac002, aac001, aae002, atb900, atb930, atb931, bbb001, bbb002,
           aaa030, aaa031, atc93d, ssje, bdce, isbt, aae214, aae011
           FROM tc93_db WHERE aae002=? ORDER BY id""", year.toLong())

    /** 最近到账(TB97) */
    /** 最近到账(TB97)——桥单136 T4 收敛旧端: aae011=会话经办人过滤(旧锚 tdly_cont.js:23 硬过滤; 125 T3 查询域收敛条款)。
     *  缺经办人=不见数(旧语义: 过滤即空); 排序方向与 LIMIT 50=工作台自裁量(备案)。 */
    @GetMapping("/arrivals")
    fun arrivals(@RequestParam(required = false) aae011: String?): List<Map<String, Any?>> {
        if (aae011.isNullOrBlank()) return emptyList()
        return jdbcTemplate.queryForList(
            """SELECT atb970, atb974, aab004, atb931, atb971, atb972, atb973 FROM tb97
               WHERE aae011 = ? ORDER BY atb970 DESC LIMIT 50""", aae011)
    }

    /** 最近发票(TB99)——桥单138 T1 收敛旧端: dstatus in('0','1') AND aae011=会话经办人
     *  (旧锚 tdlb_cont.js:37 verbatim `dstatus in ('0','1') and aae011=…` 非 leader 支; leader 分支只
     *  dstatus 门=工作台无 leader 面; 125 T3 查询域收敛条款)。缺经办人=不见数; 排序方向与
     *  LIMIT 50=工作台自裁量(旧 atb990 asc, 备案)。 */
    @GetMapping("/invoices")
    fun invoices(@RequestParam(required = false) aae011: String?): List<Map<String, Any?>> {
        if (aae011.isNullOrBlank()) return emptyList()
        return jdbcTemplate.queryForList(
            """SELECT atb990, atb99y, atb994, aab004, atb993 FROM tb99
               WHERE dstatus IN ('0','1') AND aae011 = ? ORDER BY atb990 DESC LIMIT 50""", aae011)
    }

    /** 发票删除(179/P3 修正波, 176 验收候裁①落地; 旧 tdlb_cont.js doDel :66-101 忠实):
     *  confirm+空选拦在前端(文案逐字), 服务端逐行守卫 count dstatus='1' and atb990=?(旧
     *  getCountByHql :77 同构)→任一命中拦「被选中的发票信息有的已开具发票，无法批量删除!」
     *  (:79 verbatim; 抛 WbReject 在写前=整批不落库, 同旧客户端 return 前置语义)→通过=
     *  dstatus='-1' 逻辑删(铁律8)+「保存成功!」。旧=客户端 setItemValue+REQ-38a9f80e 整行
     *  update; 新=服务端守卫前置+IN 批量 update(通路形状=有意差异备案, 语义一致)。 */
    data class InvoiceDelReq(val atb990s: List<Long>)
    @PostMapping("/invoices/delete")
    @Transactional(rollbackFor = [Exception::class])
    fun invoiceDelete(@RequestBody r: InvoiceDelReq): Map<String, Any?> {
        audit.log(null, "wb:invoices-delete", null, r)
        val ids = r.atb990s.filter { it > 0 }.distinct()
        if (ids.isEmpty()) throw WbReject("请至少选择一条数据!")
        for (id in ids) {
            val c = jdbcTemplate.queryForObject(
                "SELECT count(*) FROM tb99 WHERE dstatus='1' AND atb990=?", Long::class.java, id) ?: 0L
            if (c > 0) throw WbReject("被选中的发票信息有的已开具发票，无法批量删除!")
        }
        val upd = jdbcTemplate.update(
            "UPDATE tb99 SET dstatus='-1' WHERE atb990 IN (${idsIn(ids)})")
        return mapOf("msg" to "保存成功!", "updated" to upd)
    }

    // ===== 到账认领(桥单136 T1/T2: 旧 tdld「到账(个人转账确认)」补移植; 核销弹窗族仍挂 07 册费用结算卷语境) =====

    /** 待认领池(旧 tdld doQuery1 tdld_cont.js:82-88 条件忠实: atb976='1' and atb973>0 and dstatus='1' order by aae036 desc;
     *  注: 旧同名函数双定义后者覆盖(03-资金管理.md:238), 本条件=生效定义; LIMIT 50=工作台自裁量备案) */
    @GetMapping("/claim-list")
    fun claimList(): List<Map<String, Any?>> = jdbcTemplate.queryForList(
        """SELECT atb970, atb974, aab004, atb971, atb973, atb976, aae011, aae036 FROM tb97
           WHERE atb976='1' AND atb973>0 AND dstatus='1' ORDER BY aae036 DESC LIMIT 50""")

    /** 已认领列表(旧 tdld doQuery :64-79 同源条件, atb976='2') */
    @GetMapping("/claimed-list")
    fun claimedList(): List<Map<String, Any?>> = jdbcTemplate.queryForList(
        """SELECT atb970, atb974, aab004, atb971, atb973, atb976, atc900, aac003, aae011, aae036 FROM tb97
           WHERE atb976='2' AND atb973>0 AND dstatus='1' ORDER BY aae036 DESC LIMIT 50""")

    /** 认领员工契约选择(旧 tdld qs_aac002→V_TC90_TB90_TB93 行0 八列来源; 旧 quicksearch 非 leader zzz011 过滤
     *  未复刻=备案, 与 06 册发现 5 同族候后续收敛) */
    @GetMapping("/claim-emp")
    fun claimEmp(@RequestParam kw: String): List<Map<String, Any?>> {
        val k = kw.trim()
        if (k.isEmpty()) return emptyList()
        return jdbcTemplate.queryForList(
            """SELECT atc900, aac001, aac003, aac002, atb930, atb931, aaa030, aaa031 FROM v_tc90_tb90_tb93
               WHERE aac002 = ? OR aac003 LIKE ? ORDER BY atc900 DESC LIMIT 20""", k, "%$k%")
    }

    /** 认领/取消/删除共用请求体 */
    data class ClaimReq(val aae011: String?, val atc900: Long?, val atb970s: List<Long>)

    private fun reqIds(r: ClaimReq): List<Long> = r.atb970s.filter { it > 0 }.distinct()
    private fun idsIn(ids: List<Long>) = ids.joinToString(",")

    /** 到账认领确认(旧 tdld doCon tdld_cont.js:100-151 忠实: 逐行守卫 dstatus='1' and atb972>0 →「被选中的到账信息中
     *  存在已经核销的，进行确认操作!」; 通过=八列回填(atc900/atb930/atb931/aac001/aac003/aac002/aaa030/aaa031 取自
     *  V_TC90_TB90_TB93 该契约行, 供结算到账门 atb930/aac001 对位)+ATB976 '1'→'2'。旧=客户端 setItemValue+
     *  REQ-dd268741 整行 update; 新=服务端守卫前置+显式事务(语义一致, 通路形状=有意差异备案)) */
    @PostMapping("/claim-confirm")
    @Transactional(rollbackFor = [Exception::class])
    fun claimConfirm(@RequestBody r: ClaimReq): Map<String, Any?> {
        audit.log(null, "wb:claim-confirm", null, r)
        val ids = reqIds(r); val atc = r.atc900
        if (ids.isEmpty()) throw WbReject("请至少选择一条数据!")
        if (atc == null || atc <= 0) throw WbReject("请先查询员工!")
        val hit = jdbcTemplate.queryForObject(
            "SELECT count(*) FROM tb97 WHERE dstatus='1' AND atb972>0 AND atb970 IN (${idsIn(ids)})",
            Long::class.java) ?: 0L
        if (hit > 0) throw WbReject("被选中的到账信息中存在已经核销的，进行确认操作!")
        val emp = jdbcTemplate.queryForObject(
            "SELECT count(*) FROM v_tc90_tb90_tb93 WHERE atc900=?", Long::class.java, atc) ?: 0L
        if (emp == 0L) throw WbReject("请先查询员工!")
        val upd = jdbcTemplate.update(
            """UPDATE tb97 t SET atc900=v.atc900, atb930=v.atb930, atb931=v.atb931, aac001=v.aac001,
               aac003=v.aac003, aac002=v.aac002, aaa030=v.aaa030, aaa031=v.aaa031, atb976='2'
               FROM v_tc90_tb90_tb93 v WHERE v.atc900=? AND t.atb970 IN (${idsIn(ids)})""", atc)
        return mapOf("updated" to upd)
    }

    /** 取消确认(旧 tdld doDel tdld_cont.js:153-190 忠实: 同款守卫→「被选中的到账信息中存在已经核销的，无法批量取消!」;
     *  atc900 回 -1 哨兵+八列清空(旧 setItemValue('')=Oracle 空串即 NULL)+ATB976 '2'→'1';
     *  旧确认弹窗文案「请确认是否删除此到账信息?」=旧怪癖忠实保留在前端) */
    @PostMapping("/claim-unconfirm")
    @Transactional(rollbackFor = [Exception::class])
    fun claimUnconfirm(@RequestBody r: ClaimReq): Map<String, Any?> {
        audit.log(null, "wb:claim-unconfirm", null, r)
        val ids = reqIds(r)
        if (ids.isEmpty()) throw WbReject("请至少选择一条数据!")
        val hit = jdbcTemplate.queryForObject(
            "SELECT count(*) FROM tb97 WHERE dstatus='1' AND atb972>0 AND atb970 IN (${idsIn(ids)})",
            Long::class.java) ?: 0L
        if (hit > 0) throw WbReject("被选中的到账信息中存在已经核销的，无法批量取消!")
        val upd = jdbcTemplate.update(
            """UPDATE tb97 SET atc900=-1, atb930=NULL, atb931=NULL, aac001=NULL, aac003=NULL, aac002=NULL,
               aaa030=NULL, aaa031=NULL, atb976='1' WHERE atb970 IN (${idsIn(ids)})""")
        return mapOf("updated" to upd)
    }

    /** 到账删除(桥单136 T3: 旧 tdly doDel tdly_cont.js:94-110 忠实移植——守卫 atb972>0(无 dstatus 限定, 与 tdld
     *  守卫不同源)→「被选中的到账信息有的已核销欠费，无法批量删除!」; 通过=DSTATUS='-1' 逻辑删(铁律 8)。
     *  旧=客户端守卫+REQ-bf843c70 整行 update; 新=服务端守卫+显式事务(备案)) */
    @PostMapping("/arrival-delete")
    @Transactional(rollbackFor = [Exception::class])
    fun arrivalDelete(@RequestBody r: ClaimReq): Map<String, Any?> {
        audit.log(null, "wb:arrival-delete", null, r)
        val ids = reqIds(r)
        if (ids.isEmpty()) throw WbReject("请至少选择一条数据!")
        val hit = jdbcTemplate.queryForObject(
            "SELECT count(*) FROM tb97 WHERE atb972>0 AND atb970 IN (${idsIn(ids)})",
            Long::class.java) ?: 0L
        if (hit > 0) throw WbReject("被选中的到账信息有的已核销欠费，无法批量删除!")
        val upd = jdbcTemplate.update("UPDATE tb97 SET dstatus='-1' WHERE atb970 IN (${idsIn(ids)})")
        return mapOf("updated" to upd)
    }

    /** 终止批次行(tc90_bp1), 单位要素从合同带出 */
    data class TerminateRow(
        val aac002: String, val aac003: String, val atc90i: String, val atc90av: String,
    )

    @PostMapping("/terminate-batch")
    fun terminateBatch(@RequestBody r: TerminateRow): Map<String, Any?> {
        audit.log(null, "wb:terminate-batch", null, r)
        val ace = nextval("seq_ce10_ace100")
        val bid = jdbcTemplate.queryForObject("SELECT COALESCE(MAX(id)+1,1) FROM tc90_bp1", Long::class.java)
        jdbcTemplate.update(
            """INSERT INTO tc90_bp1 (id, ace100, aac002, aac003, atb930, aab001, aab004,
               atc90i, aae003, atc90k, atc90l, atc90n, atc90av)
               SELECT ?, ?, ?, ?, t.atb930, t.aab001, t.aab004, ?, ?::numeric,
               '09-职工个人原因', '0-否', '0-否', ?::numeric FROM tc90 t
               WHERE t.aac002=? AND t.aac003=? ORDER BY t.atc900 DESC LIMIT 1""",
            bid, ace, r.aac002, r.aac003, r.atc90i, r.atc90av.substring(0, 6),
            r.atc90av, r.aac002, r.aac003)
        return mapOf("ace100" to ace)
    }

    // ---------- 五险一金报盘名册 ----------
    // 列规范 = 东软名册网格(社保 tc9wStore_grid / 医保 tc9w1Store_grid, td/h/y 与 td/c/ay);
    // 旧 TC9W/TC9W1 工作表新库为空(报增导入包生产即 INVALID 未移植), 名册从合同+人口属性推导。

    private val rosterKinds = setOf("social", "medical")
    private val rosterFlows = setOf("add", "cut")

    /** 名册数据: 返回 (列[键,标签], 行)。异动类型/证件类型等常量列在 Kotlin 侧补。 */
    private fun rosterData(kind: String, flow: String, ym: String,
                           aab001: Long?): Pair<List<Pair<String, String>>, List<Map<String, Any?>>> {
        if (kind !in rosterKinds || flow !in rosterFlows || !Regex("^\\d{6}$").matches(ym)) {
            return listOf<Pair<String, String>>() to emptyList()
        }
        val unitFilter = if (aab001 != null) " AND t.aab001=$aab001" else ""
        val colsAndSql: Pair<List<Pair<String, String>>, String> = when (kind to flow) {
            "social" to "add" -> listOf(
                "ydlx" to "异动类型", "aac002" to "身份证号码", "aac003" to "姓名",
                "xb" to "性别", "mz" to "民族", "hjxz" to "户籍性质", "ygxs" to "用工形式",
                "sbgz" to "申报缴费工资(月)", "bcqdrq" to "本次劳动合同起始时间", "cbsj" to "参保时间",
                "gw" to "岗位", "lxdh" to "联系电话", "cscd" to "社保参保属地", "aab004" to "单位名称",
            ) to ("""SELECT t.aac002, t.aac003, a.aac004 AS xb,
                COALESCE(NULLIF(t.aac005,''), a.aac005) AS mz, t.aac009 AS hjxz,
                t.aae00p AS ygxs, t.atc905 AS sbgz, t.atc90c AS bcqdrq, t.atc90c AS cbsj,
                t.atc908 AS gw, t.aae005 AS lxdh, t.aaa100 AS cscd, t.aab004
                FROM tc90 t LEFT JOIN ac01 a ON a.aac002 = t.aac002
                WHERE t.atb90r='3' AND to_char(t.atc90c,'YYYYMM')='$ym'$unitFilter
                ORDER BY t.atc900""")
            "social" to "cut" -> listOf(
                "ydlx" to "异动类型", "aac002" to "身份证号码", "aac003" to "姓名",
                "jzyy" to "减少原因", "jssj" to "减少时间", "jfjzny" to "缴费截止年月",
                "aab004" to "单位名称",
            ) to ("""SELECT t.aac002, t.aac003, t.atc90k AS jzyy, t.atc90i AS jssj,
                t.atc90av AS jfjzny, t.aab004
                FROM tc90 t
                WHERE t.atc90i IS NOT NULL AND to_char(t.atc90i,'YYYYMM')='$ym'$unitFilter
                ORDER BY t.atc900""")
            "medical" to "add" -> listOf(
                "ybny" to "医保年月", "ydlx" to "异动类型", "sfzlx" to "身份证件类型",
                "aac002" to "身份证号码", "aac003" to "姓名", "csrq" to "出生日期", "xb" to "性别",
                "mz" to "民族", "cjgzrq" to "参加工作日期", "hjxz" to "户口性质",
                "lxdh" to "联系电话", "zjyxq" to "证件有效期", "gz" to "工资",
                "sbjs" to "申报缴费基数", "cscd" to "参保属地", "aab004" to "单位名称",
            ) to ("""SELECT t.aac002, t.aac003, a.aac006 AS csrq, a.aac004 AS xb,
                COALESCE(NULLIF(t.aac005,''), a.aac005) AS mz, t.atc90c AS cjgzrq,
                t.aac009 AS hjxz, t.aae005 AS lxdh, t.atc90ax AS zjyxq, t.atc905 AS gz,
                t.aaa302 AS sbjs, COALESCE(t.aaa110, t.aaa100) AS cscd, t.aab004
                FROM tc90 t LEFT JOIN ac01 a ON a.aac002 = t.aac002
                WHERE t.atb90r='3' AND to_char(t.atc90c,'YYYYMM')='$ym'$unitFilter
                ORDER BY t.atc900""")
            else -> listOf(
                "ybny" to "医保年月", "ydlx" to "异动类型", "aac002" to "身份证号码",
                "aac003" to "姓名", "bgyy" to "变更原因", "bgsj" to "变更时间",
                "jfjzny" to "缴费截止年月", "aab004" to "单位名称",
            ) to ("""SELECT t.aac002, t.aac003, t.atc90k AS bgyy, t.atc90i AS bgsj,
                t.atc90av AS jfjzny, t.aab004
                FROM tc90 t
                WHERE t.atc90i IS NOT NULL AND to_char(t.atc90i,'YYYYMM')='$ym'$unitFilter
                ORDER BY t.atc900""")
        }
        val (cols, sql) = colsAndSql
        val raw = jdbcTemplate.queryForList(sql)
        val constCol: Map<String, String> = when (kind to flow) {
            "social" to "add" -> mapOf("ydlx" to "新参保")
            "social" to "cut" -> mapOf("ydlx" to "减少")
            "medical" to "add" -> mapOf("ydlx" to "新参保", "sfzlx" to "居民身份证")
            else -> mapOf("ydlx" to "停保")
        }
        val rows = raw.mapIndexed { i, r ->
            val out = LinkedHashMap<String, Any?>()
            out["xh"] = i + 1
            for ((k, _) in cols) {
                out[k] = if (constCol.containsKey(k)) constCol[k] else r[k]
            }
            out
        }
        val fullCols = listOf("xh" to "序号") + cols
        return fullCols to rows
    }

    /** 名册查询(JSON): 供页面表格 */
    @GetMapping("/roster")
    fun roster(@RequestParam kind: String, @RequestParam flow: String, @RequestParam ym: String,
               @RequestParam(required = false) aab001: Long?): Map<String, Any?> {
        val (cols, rows) = rosterData(kind, flow, ym, aab001)
        return mapOf(
            "columns" to cols.map { mapOf("key" to it.first, "label" to it.second) },
            "rows" to rows, "count" to rows.size)
    }

    /** 报盘行: 与名册同口径(增=当月合同开始且生效; 减=当月合同终止), 供模板导出 */
    private fun baopanRows(flow: String, ym: String, aab001: Long?): List<BaopanExporter.Row> {
        if (flow !in rosterFlows || !Regex("^\\d{6}$").matches(ym)) return emptyList()
        val unitFilter = if (aab001 != null) " AND t.aab001=$aab001" else ""
        return if (flow == "add") jdbcTemplate.query(
            """SELECT t.aac002, t.aac003, t.aac005 AS mz, t.aac009 AS hjxz, t.aac012 AS aac012,
               t.atc905 AS salary, t.atc90c AS cstart, t.aae005 AS phone, t.atc902 AS addr,
               t.aac183 AS zip, t.aaa100 AS locs, t.aaa110 AS locm, t.aaa601 AS medym,
               t.aab001, t.aab004
               FROM tc90 t
               WHERE t.atb90r='3' AND to_char(t.atc90c,'YYYYMM')='$ym'$unitFilter
               ORDER BY t.atc900""") { rs, _ ->
            BaopanExporter.Row(
                aac002 = rs.getString("aac002") ?: "", aac003 = rs.getString("aac003") ?: "",
                mz = rs.getString("mz"), hjxz = rs.getString("hjxz"), rySf = rs.getString("aac012"),
                salary = rs.getBigDecimal("salary"),
                start = rs.getDate("cstart")?.toLocalDate(),
                phone = rs.getString("phone"), addr = rs.getString("addr"), zip = rs.getString("zip"),
                locSocial = rs.getString("locs"), locMedical = rs.getString("locm"),
                medYm = rs.getObject("medym")?.let { (it as Number).toLong() },
                aab001 = rs.getObject("aab001")?.let { (it as Number).toLong() },
                aab004 = rs.getString("aab004"))
        } else jdbcTemplate.query(
            """SELECT t.aac002, t.aac003, t.atc90k AS reason, t.atc90i AS cend,
               t.aaa110 AS locm, t.aab001, t.aab004
               FROM tc90 t
               WHERE t.atc90i IS NOT NULL AND to_char(t.atc90i,'YYYYMM')='$ym'$unitFilter
               ORDER BY t.atc900""") { rs, _ ->
            BaopanExporter.Row(
                aac002 = rs.getString("aac002") ?: "", aac003 = rs.getString("aac003") ?: "",
                end = rs.getDate("cend")?.toLocalDate(), reason = rs.getString("reason"),
                locMedical = rs.getString("locm"),
                aab001 = rs.getObject("aab001")?.let { (it as Number).toLong() },
                aab004 = rs.getString("aab004"))
        }
    }

    /** 名册报盘导出: 以 resources/baopan 局方模板为底稿 POI 生成。
     *  社保增/减 = 单文件 .xlsx(企业职工批量参保登记 / 单位职工停保模板);
     *  医保增/减 = 按医保参保属地(aaa110)拆 省(2299)/市 两文件打包 .zip。 */
    @GetMapping("/roster-export")
    fun rosterExport(@RequestParam kind: String, @RequestParam flow: String,
                     @RequestParam ym: String, @RequestParam(required = false) aab001: Long?,
                     @RequestParam(required = false) aae011: String?,
                     response: jakarta.servlet.http.HttpServletResponse) {
        val rows = baopanRows(flow, ym, aab001)
        audit.log(aae011, "export:roster", "kind=$kind flow=$flow ym=$ym aab001=$aab001",
            mapOf("kind" to kind, "flow" to flow, "ym" to ym, "aab001" to aab001, "count" to rows.size))
        val xlsx = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        when {
            kind == "social" && flow == "add" -> sendFile(response, "社保增员_$ym.xlsx", xlsx,
                baopan.socialAdd(rows, aab001?.toString(), rows.firstOrNull()?.aab004))
            kind == "social" -> sendFile(response, "社保减员_$ym.xlsx", xlsx,
                baopan.socialCut(rows))
            flow == "add" -> sendFile(response, "医保增员_$ym.zip", "application/zip",
                BaopanExporter.zipFiles(baopan.medicalAdd(rows, ym)))
            else -> sendFile(response, "医保减员_$ym.zip", "application/zip",
                BaopanExporter.zipFiles(baopan.medicalCut(rows, ym)))
        }
    }

    private fun sendFile(response: jakarta.servlet.http.HttpServletResponse,
                         filename: String, contentType: String, bytes: ByteArray) {
        response.contentType = contentType
        response.setHeader("Content-Disposition",
            "attachment; filename*=UTF-8''" + java.net.URLEncoder.encode(filename, "UTF-8"))
        response.outputStream.use { it.write(bytes) }
    }

    // ---------- 审核台批量面补端点(桥单 120: T4 报盘导出双键 / T5 '23' 单笔当月门) ----------

    /** '23'/'27' 单笔终止审核当月门(桥单 120 T5; 旧 tdbd_cont.js:126-133 openPage '23' 活代码,
     *  doLeader '27' 分支 :697-703 同款活代码; doLeader '23' 分支 :619-623 已被旧端注释弃用不移植)。
     *  旧端 getValueByHql("select case when (to_number(to_char(atc90i,'yyyyMM')) >=
     *  to_number(to_char(sysdate,'yyyyMM'))) then '0' else '1' end from TC90 where atc900="+atb91z),
     *  命中 '0' → 前端拒绝, 文案逐字「当月减少的合同不能当月进行审核!」(ASCII '!')。
     *  yyyyMM 定长零填充串字符串序==数值序; atc90i NULL → 比较 UNKNOWN → CASE 走 ELSE='1' 放行;
     *  合同查无行 → 旧 getValueByHql 返回空(非'0')亦放行——两处 null 面忠实保留。 */
    @GetMapping("/terminate-month-gate/{atc900}")
    fun terminateMonthGate(@PathVariable atc900: Long): Map<String, Any?> {
        val rows = jdbcTemplate.queryForList(
            """SELECT CASE WHEN to_char(atc90i,'YYYYMM') >= to_char(now(),'YYYYMM')
               THEN '0' ELSE '1' END AS gate FROM tc90 WHERE atc900=?""", atc900)
        return mapOf("gate" to (rows.firstOrNull()?.get("gate")?.toString() ?: "1"))
    }

    /** '27' zhongzhi_sh '3' 支 AA97 未确认基数查询(180 批余项 M24/M25 甄别后接线; 旧
     *  tdbd_dialog_zhongzhi_sh.js:64 getValueByHql("select aaa970 from AA97 where aaa97f='1'
     *  and aaa971="+curr_year+" and aae100='0' and atc900="+atc900)), curr_year 旧=
     *  lemis.util.getCurrentDBTime() 年段(:27)→此处服务端 now() 年同源。aa97Store 元数据
     *  白名单缺 aaa97f/aaa971 条件列故不走 QueryExecutor(非列名参数静默丢弃=危险), 专端点
     *  先例=/terminate-month-gate(桥单 120 T5)。查无行→{aaa970:null}→前端落 proc() 直审。
     *  只读无审计(铁律 8 面向写操作)。 */
    @GetMapping("/aa97-unconfirmed/{atc900}")
    fun aa97Unconfirmed(@PathVariable atc900: Long): Map<String, Any?> {
        val rows = jdbcTemplate.queryForList(
            """SELECT aaa970 FROM aa97 WHERE aaa97f='1' AND aaa971=to_char(now(),'yyyy')
               AND aae100='0' AND atc900=?::numeric""", atc900)
        return mapOf("aaa970" to rows.firstOrNull()?.get("aaa970")?.toString())
    }

    /** 审核台报盘导出双键(桥单 120 T4; 旧 tdbd_cont.js:53-76 doExpbz/doExpbz2):
     *  - 标题 = 「企业社会保险报盘批量参保(江南)」/「(江南-1)」+ DB 时间 yyyy/MM/dd(旧
     *    unieap.dateFormat(lemis.util.getCurrentDBTime(),'yyyy/MM/dd'), 时间取 DB 面);
     *  - 15 列照录(hqlTitle 逗号串逐字含「通迅地址」旧拼写; decode(atc909) → CASE 等值改写);
     *  - 条件 = 硬条件 atb911='20' and atc90g='1' and aaa030='1'(江南)/'2'(江南-1) +
     *    可选 form_1 查询值并入(旧 createCondition("form_1",硬条件) 同层 AND, _like 字段含匹配);
     *  - 单元格全文本 String.valueOf(null→'')(IOUtil.object3Excel 泛用支
     *    rainbowpq IOUtil.java:891-920), 文件名 = 标题.xls(FileDownLoadServlet2 filetype 拼接)。
     *  旧页面 page_init :23-24 挂接被注释且 tdbd_cont.jsp 无 exp_bz 按钮(旧 UI 该键未激活)——
     *  新端按桥单 120 指令接线, 旧挂接状态=未激活, 判定=有意差异已登记。 */
    @GetMapping("/audit-baopan-export")
    fun auditBaopanExport(@RequestParam kind: String,
                          @RequestParam(required = false) aac002: String?,
                          @RequestParam(required = false) aac003: String?,
                          @RequestParam(required = false) atb931: String?,
                          @RequestParam(required = false) atb912: String?,
                          @RequestParam(required = false) aab00e: String?,
                          @RequestParam(required = false) aae00a: String?,
                          @RequestParam(required = false) aae036From: String?,
                          @RequestParam(required = false) aae036To: String?,
                          @RequestParam(required = false) aae011: String?,
                          response: jakarta.servlet.http.HttpServletResponse) {
        val (titleBase, aaa030) = if (kind == "jn1")
            "企业社会保险报盘批量参保(江南-1)" to "2"
        else "企业社会保险报盘批量参保(江南)" to "1"
        val stamp = jdbcTemplate.queryForObject("SELECT to_char(now(),'yyyy/MM/dd')", String::class.java)!!
        val title = titleBase + stamp
        // 旧 hqlTitle byte 级照录(tdbd_cont.js:55/:66)
        val headers = ("身份证号码,姓名,性别,参加工作日期(yyyymm),月工资收入,新增原因,用工形式," +
            "户口性质,通迅地址,邮编,手机号码,电子邮箱,合同开始时间,合同结束时间,岗位").split(",")
        val where = mutableListOf("atb911='20'", "atc90g='1'", "aaa030=?::numeric")
        val args = mutableListOf<Any>(aaa030)
        // form_1 可选并入: like 字段含匹配(sqlopera:'like'), 其余等值/区间
        // (PG 类型漂移铁律: 视图 aaa030/aae036 为 numeric/timestamp, 串绑定显式 ::cast)
        if (!aac002.isNullOrEmpty()) { where += "aac002 LIKE ?"; args += "%$aac002%" }
        if (!aac003.isNullOrEmpty()) { where += "aac003 LIKE ?"; args += "%$aac003%" }
        if (!atb931.isNullOrEmpty()) { where += "atb931 LIKE ?"; args += "%$atb931%" }
        if (!atb912.isNullOrEmpty()) { where += "atb912=?"; args += atb912 }
        if (!aab00e.isNullOrEmpty()) { where += "aab00e=?"; args += aab00e }
        if (!aae00a.isNullOrEmpty()) { where += "aae00a=?"; args += aae00a }
        if (!aae036From.isNullOrEmpty()) { where += "aae036>=?::timestamp"; args += aae036From }
        if (!aae036To.isNullOrEmpty()) { where += "aae036<=?::timestamp"; args += aae036To }
        // 15 列照录(旧 hql 实文 tdbd_cont.js:59/:68; 无 ORDER BY——新侧加 atc900 定序保证复算确定性)
        val colKeys = listOf("aac002", "aac003", "aac004", "atc904", "atc9w2", "atc9wc", "ygxs",
            "aac009", "atc902", "aae008", "aae005", "aae00d", "atc90c", "atc90d", "atc908")
        val rows = jdbcTemplate.queryForList(
            """SELECT aac002, aac003, aac004, atc904, atc9w2, atc9wc,
               CASE WHEN atc909='01' THEN '01' WHEN atc909='07' THEN '07' ELSE '01' END AS ygxs,
               aac009, atc902, aae008, aae005, aae00d,
               to_char(atc90c,'yyyymmdd') AS atc90c, to_char(atc90d,'yyyymmdd') AS atc90d, atc908
               FROM v_tc90_tb91 WHERE ${where.joinToString(" AND ")} ORDER BY atc900""", *args.toTypedArray())
        audit.log(aae011, "export:audit-baopan", "kind=$kind",
            mapOf("kind" to kind, "count" to rows.size, "title" to title))
        // HSSF 泛用支: row0=表头, 数据行全 String.valueOf(null→'') 文本单元格(IOUtil.java:891-920)
        val wb = org.apache.poi.hssf.usermodel.HSSFWorkbook()
        val sheet = wb.createSheet("sheet1")
        val hr = sheet.createRow(0)
        headers.forEachIndexed { i, h -> hr.createCell(i).setCellValue(h) }
        rows.forEachIndexed { r, row ->
            val dr = sheet.createRow(r + 1)
            colKeys.forEachIndexed { j, k ->
                val v = row[k]
                dr.createCell(j).setCellValue(if (v == null) "" else v.toString())
            }
        }
        val baos = java.io.ByteArrayOutputStream()
        wb.write(baos)
        wb.close()
        sendFile(response, "$title.xls",
            "application/vnd.ms-excel", baos.toByteArray())
    }

    // ---------- 费用清单窗族(283 批 T2/T3·I028 P12-P15)+银行报盘 8 分支(T4 P5) ----------

    /** 费用清单窗族门计数(283 批; 旧 tddd_dialog_compute.js doView1 :88-91 atc93p 门
     *  「有未审核通关的工资信息,不能导出费用清单。」+ tddd_dialog.js doCancle :37/:42 双门
 *  checkIsHave HQL「已经过月,不能撤销清单确认!」/「当月费用已经发生冲减,不能撤销!」):
     *  - notpass_cnt: TC93 atc93p='1' 计数(P12 打开门·域 atc931+atc937+atb930 旧 :89 同);
     *  - aae314_cnt: TC93 aae314='1' 计数(P14 门1·旧 :37 域同·不带 aae002);
     *  - tc8v_cnt: TC8V 冲减记录计数(P14 门2·旧 :42 域 atc931+atc937+aae002+atb930);
     *  - aae002s: 结算年月候选(TC93 DISTINCT·行上下文反提——旧 doView1 :95 从选中 TC93 行取
     *    aae002, 新端 ②标签无 TC93 网格面, 以单元+月+次第反提给 P13/P14 第 4 参)。
     *  只读无审计(铁律 8 面向写操作)。 */
    @GetMapping("/feelist-gate")
    fun feelistGate(@RequestParam atb930: Long, @RequestParam atc931: String,
                    @RequestParam atc937: String,
                    @RequestParam(required = false) aae002: String?): Map<String, Any?> {
        val notpass = jdbcTemplate.queryForObject(
            "SELECT count(1) FROM tc93 WHERE atc93p='1' AND atc931=?::numeric AND atc937=? AND atb930=?",
            Long::class.java, atc931.toBigDecimal(), atc937, atb930) ?: 0L
        val aae314 = jdbcTemplate.queryForObject(
            "SELECT count(1) FROM tc93 WHERE aae314='1' AND atc931=?::numeric AND atc937=? AND atb930=?",
            Long::class.java, atc931.toBigDecimal(), atc937, atb930) ?: 0L
        val tc8v = if (aae002 == null) 0L else jdbcTemplate.queryForObject(
            "SELECT count(1) FROM tc8v WHERE atc931=?::numeric AND atc937=? AND aae002=?::numeric AND atb930=?",
            Long::class.java, atc931.toBigDecimal(), atc937, aae002.toBigDecimal(), atb930) ?: 0L
        val yms = jdbcTemplate.queryForList(
            "SELECT DISTINCT to_char(aae002) FROM tc93 WHERE atb930=? AND atc931=?::numeric AND atc937=? " +
                "AND aae002 IS NOT NULL ORDER BY 1 DESC", String::class.java, atb930,
            atc931.toBigDecimal(), atc937)
        return mapOf("notpass_cnt" to notpass, "aae314_cnt" to aae314,
            "tc8v_cnt" to tc8v, "aae002s" to yms,
            // sm 窗单位页 aae001(当前月)取 DB 面(旧 sm.js :42 getDateByHql to_char(sysdate,'yyyymm') 同源)
            "db_ym" to jdbcTemplate.queryForObject("SELECT to_char(now(),'yyyyMM')", String::class.java))
    }

    /** 结算窗合计条(单301 T3·I028 P20): 旧 tddd_dialog_compute.js queryTc93 :535-537 查后合计
     *  =getValueByHql("select sum(nvl(atc93bf,0)),sum(nvl(atc93z1,0)) from TC93 where
     *  atc931=? and atc937='?' and atb930=?")——三键合计【不含】 aac002 行过滤(queryTc93 的
     *  aac002 只进行集条件不进合计)=旧语义忠实; nvl→COALESCE 同形。读面零写。 */
    @GetMapping("/settle-sums")
    fun settleSums(@RequestParam atb930: Long, @RequestParam atc931: String,
                   @RequestParam atc937: String): Map<String, Any?> {
        val r = jdbcTemplate.queryForList(
            "SELECT COALESCE(SUM(COALESCE(atc93bf,0)),0) AS bf, COALESCE(SUM(COALESCE(atc93z1,0)),0) AS z1 " +
                "FROM tc93 WHERE atc931=?::numeric AND atc937=? AND atb930=?",
            atc931.toBigDecimal(), atc937, atb930)
        val m = r.firstOrNull() ?: emptyMap()
        return mapOf("bf" to m["bf"], "z1" to m["z1"])
    }

    /** 工资名册确认门(单303 T1·I025 P14): 旧 tddb_cont.js doConfirm :106-205 八活门之后四门
     *  (门1-4=表单校验前端拦; 5-8=checkIsHave 计数门→服务端 first-hit·feelist-gate :803 同形)。
     *  文案 verbatim(半角/全角标点如实——门5「,不能再次操作第…次工资!」逗号半角尾叹号半角;
     *  门6「有人员未审核，请先处理!」逗号全角尾叹号半角; 旧源 `'1'and` 无空格 SQL 语义同)。
     *  count 键域忠实: 门5/7/8 TC93=atc937(引号串比较)+atc932+atc931+atb930 四键(旧 HQL 数字
     *  直拼→::numeric 绑参同语义); 门6 TC90=atb90r='2'+atb930+aae002=atc931。门序=旧源串行
     *  5→6→7→8 first-hit 即返。读面零写。 */
    @GetMapping("/tddb-confirm-gate")
    fun tddbConfirmGate(@RequestParam atb930: Long, @RequestParam atc931: String,
                        @RequestParam atc932: String, @RequestParam atc937: String): Map<String, Any?> {
        val n = atc937.toInt()
        fun cnt(sql: String, vararg args: Any?): Long =
            jdbcTemplate.queryForObject(sql, Long::class.java, *args) ?: 0L
        // 门5: atc937!="5" 时 n+1 次已生成拒(旧 :134-:140)
        if (n != 5) {
            val c = cnt("SELECT count(1) FROM tc93 WHERE atc937=? AND atc932=?::numeric AND atc931=?::numeric AND atb930=?",
                (n + 1).toString(), atc932.toBigDecimal(), atc931.toBigDecimal(), atb930)
            if (c > 0) return mapOf("gate" to "gate5",
                "msg" to "当月第【" + (n + 1) + "】次工资已经生成,不能再次操作第【" + atc937 + "】次工资!")
        }
        // 门6: TC90 暂存人员(旧 :143-:147)
        val c6 = cnt("SELECT count(1) FROM tc90 WHERE atb90r='2' AND atb930=? AND aae002=?::numeric",
            atb930, atc931.toBigDecimal())
        if (c6 > 0) return mapOf("gate" to "gate6", "msg" to "该结算单元有人员未审核，请先处理!")
        // 门7: atc937!="1" 时 n-1 次须已存在(旧 :150-:157)
        if (n != 1) {
            val c = cnt("SELECT count(1) FROM tc93 WHERE atc937=? AND atc932=?::numeric AND atc931=?::numeric AND atb930=?",
                (n - 1).toString(), atc932.toBigDecimal(), atc931.toBigDecimal(), atb930)
            if (c == 0L) return mapOf("gate" to "gate7",
                "msg" to "当月第【" + (n - 1) + "】次工资尚未生成,不能操作第【" + atc937 + "】次工资!")
        }
        // 门8: 当月当次已核算(旧 :160-:164)
        val c8 = cnt("SELECT count(1) FROM tc93 WHERE atc93g='1' AND atc937=? AND atc932=?::numeric AND atc931=?::numeric AND atb930=?",
            atc937, atc932.toBigDecimal(), atc931.toBigDecimal(), atb930)
        if (c8 > 0) return mapOf("gate" to "gate8", "msg" to "工资已经核算,不能再次操作该次工资!")
        return mapOf("gate" to null, "msg" to null)
    }

    /** 银行报盘导出 8 分支(283 批 T4 P5; 旧 tddae_cont.js doExpot :125-215 specialExport2→
     *  FileDownLoadServlet2): 前置双门=isempty>0 拒/!bbb002 拒(旧前端 :137-144·新端前端同形),
     *  本端点按 bbb2(=前端 bbb002.substr(0,2) 产物)选支, 分支表(user 实文 :178-:210 逐字):
     *  '01' 吉林银行 3 列头·5 列(bbb001,aac003,atc93c,1,F_GET_AAA103('BBB002',bbb002));
     *  '02' 建设银行 9 列头·4 列(rownum,bbb001,aac003,atc93c);
     *  '03'/'07'/'06'/'08'/'05' 五家 9 列头·6 列(rownum,bbb001,aac003,atc93c,1,F_GET_AAA103);
     *  else 工商银行兜底 3 列头·3 列——**hql 硬编码 substr(bbb002,1,2)='04'**(旧端如实:
     *  前缀∈{01,02,03,05,06,07,08} 之外者查 '04' 行, '04' 本身=工商正挂·其余前缀零行=照实不修);
     *  公共 where=aae214='1' and atc937 and atc931 and atb930(直查 TC93 非 TC8M·旧同)。
     *  F_GET_AAA103 内联化 per 055 题二裁定(TdStatCases.a103 同形: aa10 查名·查无→NULL·PG
     *  不补建); rownum→ROW_NUMBER() OVER (ORDER BY atc930)(277 先例: 显式定序保复算确定性);
     *  xls 形制=audit-baopan-export 同款 IOUtil 泛用支(row0=列头行·数据行 String.valueOf
     *  (null→'') 文本单元格·IOUtil.java:891-920)。 */
    @GetMapping("/tddae-bank-export")
    fun tddaeBankExport(@RequestParam atb930: Long, @RequestParam atc931: String,
                        @RequestParam atc937: String, @RequestParam bbb2: String,
                        @RequestParam atb931: String, @RequestParam aae011: String,
                        response: jakarta.servlet.http.HttpServletResponse) {
        val bank = when (bbb2) {
            "01" -> "吉林银行"; "02" -> "建设银行"; "03" -> "交通银行"
            "07" -> "春城农商行"; "06" -> "农业银行"; "08" -> "九台农商行"
            "05" -> "中国银行"; else -> "工商银行"
        }
        val title = "$atc931-$bank-$atb931"
        val dictExpr = "(SELECT aaa103 FROM aa10 WHERE aaa100='BBB002' AND aaa102=t.bbb002)"
        // (headers, select 列形)——8 分支逐支对拍表见回执 284
        val (headers, sql) = when (bbb2) {
            "01" -> listOf("收款人账户", "收款人姓名", "金额") to
                """SELECT t.bbb001, t.aac003, t.atc93c, 1, $dictExpr FROM tc93 t
                   WHERE substr(t.bbb002,1,2)='01' AND t.aae214='1' AND t.atc937=? AND t.atc931=?::numeric AND t.atb930=?"""
            "02" -> "序号,账户,户名,金额,跨行标识,行名,联行行号,摘要,备注".split(",") to
                """SELECT ROW_NUMBER() OVER (ORDER BY t.atc930), t.bbb001, t.aac003, t.atc93c FROM tc93 t
                   WHERE substr(t.bbb002,1,2)='02' AND t.aae214='1' AND t.atc937=? AND t.atc931=?::numeric AND t.atb930=?"""
            "03", "07", "06", "08", "05" -> "序号,账户,户名,金额,跨行标识,行名,联行行号,摘要,备注".split(",") to
                """SELECT ROW_NUMBER() OVER (ORDER BY t.atc930), t.bbb001, t.aac003, t.atc93c, 1, $dictExpr FROM tc93 t
                   WHERE substr(t.bbb002,1,2)='$bbb2' AND t.aae214='1' AND t.atc937=? AND t.atc931=?::numeric AND t.atb930=?"""
            else -> listOf("银行卡号", "员工姓名", "实发金额") to
                """SELECT t.bbb001, t.aac003, t.atc93c FROM tc93 t
                   WHERE substr(t.bbb002,1,2)='04' AND t.aae214='1' AND t.atc937=? AND t.atc931=?::numeric AND t.atb930=?"""
        }
        val rows = jdbcTemplate.queryForList(sql, atc937, atc931.toBigDecimal(), atb930)
        audit.log(aae011, "export:tddae-bank", "atb930=$atb930 atc931=$atc931 bbb2=$bbb2",
            mapOf("bank" to bank, "count" to rows.size, "title" to title))
        val wb = org.apache.poi.hssf.usermodel.HSSFWorkbook()
        val sheet = wb.createSheet("sheet1")
        val hr = sheet.createRow(0)
        headers.forEachIndexed { i, h -> hr.createCell(i).setCellValue(h) }
        rows.forEachIndexed { r, row ->
            val dr = sheet.createRow(r + 1)
            for (j in 0 until row.size) {
                val v = row.values.toList()[j]  // queryForList 保序 LinkedHashMap
                dr.createCell(j).setCellValue(if (v == null) "" else v.toString())
            }
        }
        val baos = java.io.ByteArrayOutputStream()
        wb.write(baos)
        wb.close()
        sendFile(response, "$title.xls", "application/vnd.ms-excel", baos.toByteArray())
    }

    /** 银行报盘导出 27 支=9 银行×aaa030 三段(309 批 T4·I147-tdla; 旧 tdla_cont.js doExpot
     *  :170-:285/doExpotPl :376-:490 逐字矩阵; specialExport2→FileDownLoadServlet2 通道
     *  (common.js :3100)替换=JS 拼 HQL 不搬注入面·二期03卷 :194): 前端三门 verbatim
     *  (未选「请选择工资信息」:119/isempty>0「含有没有银行账号的人员，无法导出」:130/
     *  !bbb002「发放银行未填写，请先在结算单元中维护发放银行」:134), 本端点按 bbb2(=前端
     *  bbb002.substr(0,2) 产物 :127)+aaa030(:171/:209/:247 三段)选支。
     *  银行名=bbb002 首两位 01吉林/02建/03交通/07春城/06农/08九台/05中/09公主岭/else 工商04
     *  (旧 :172-:285 逐支); title="$atc931-$bank-$atb931"(:173 等 verbatim)。
     *  ⭐列头/数据列错位=旧端自身 bug 照抄(铁律8·309 净发现#2): 头9数据4='02'(全段
     *  select rownum,bbb001,aac003,atc93c); 头9数据6='01'〔'1'/else 段〕与'03'/'05'/'06'/
     *  '07'/'08'/'09'(全段 select rownum,…,1,F_GET_AAA103); 3/3=工商兜底(substr 硬编码 '04'·
     *  未知前缀查 '04' 行=照实不修·tddae :885 同注)与'2'段'01'吉林(select bbb001,aac003,atc93c)。
     *  rownum→ROW_NUMBER() OVER (ORDER BY atc930)(277 先例); F_GET_AAA103 内联 aa10(055 题二
     *  裁定·tddae :903 同形); 公共 where=aae214='1' and atc937 and atc931 and atb930(直查
     *  TC93·旧同); xls 形制=tddae-bank-export 同款 HSSF(row0=列头·数据 String.valueOf
     *  (null→'')·:922-:936)+audit export:tdla-bank。批量腿=前端逐行调本端点(N 行=N 文件·
     *  旧 specialExport2 在行循环内 :524-:527)+proc 一次 flag'3' 串拼(:531)=旧形保真。 */
    @GetMapping("/tdla-bank-export")
    fun tdlaBankExport(@RequestParam atb930: Long, @RequestParam atc931: String,
                       @RequestParam atc937: String, @RequestParam bbb2: String,
                       @RequestParam atb931: String, @RequestParam aaa030: String,
                       @RequestParam aae011: String,
                       response: jakarta.servlet.http.HttpServletResponse) {
        val bank = when (bbb2) {
            "01" -> "吉林银行"; "02" -> "建设银行"; "03" -> "交通银行"
            "07" -> "春城农商行"; "06" -> "农业银行"; "08" -> "九台农商行"
            "05" -> "中国银行"; "09" -> "公主岭农商行"; else -> "工商银行"
        }
        val title = "$atc931-$bank-$atb931"
        val dictExpr = "(SELECT aaa103 FROM aa10 WHERE aaa100='BBB002' AND aaa102=t.bbb002)"
        val h9 = "序号,账户,户名,金额,跨行标识,行名,联行行号,摘要,备注".split(",")
        val rn = "ROW_NUMBER() OVER (ORDER BY t.atc930)"
        // (headers, select 列形, 前缀)——27 支矩阵收敛自旧 :170-:285 逐支对拍(两段 '01' 9列头形
        // 与 '1'/else 段同形; '2' 段 '01' 独 3列头形=吉林银行列标题两变体)
        val (headers, cols, pfx) = when {
            bbb2 == "01" && aaa030 == "2" -> Triple(
                listOf("收款人账户", "收款人姓名", "金额"),
                "t.bbb001, t.aac003, t.atc93c", "01")
            bbb2 == "01" -> Triple(h9,
                "$rn, t.bbb001, t.aac003, t.atc93c, 1, $dictExpr", "01")
            bbb2 == "02" -> Triple(h9,
                "$rn, t.bbb001, t.aac003, t.atc93c", "02")
            bbb2 in setOf("03", "05", "06", "07", "08", "09") -> Triple(h9,
                "$rn, t.bbb001, t.aac003, t.atc93c, 1, $dictExpr", bbb2)
            else -> Triple(
                listOf("银行卡号", "员工姓名", "实发金额"),
                "t.bbb001, t.aac003, t.atc93c", "04") // 旧 else 兜底 substr 硬编码 '04' 照实
        }
        val sql = """SELECT $cols FROM tc93 t
            WHERE substr(t.bbb002,1,2)='$pfx' AND t.aae214='1'
              AND t.atc937=? AND t.atc931=?::numeric AND t.atb930=?"""
        val rows = jdbcTemplate.queryForList(sql, atc937, atc931.toBigDecimal(), atb930)
        audit.log(aae011, "export:tdla-bank", "atb930=$atb930 atc931=$atc931 bbb2=$bbb2 aaa030=$aaa030",
            mapOf("bank" to bank, "count" to rows.size, "title" to title))
        val wbk = org.apache.poi.hssf.usermodel.HSSFWorkbook()
        val sheet = wbk.createSheet("sheet1")
        val hr = sheet.createRow(0)
        headers.forEachIndexed { i, h -> hr.createCell(i).setCellValue(h) }
        rows.forEachIndexed { r, row ->
            val dr = sheet.createRow(r + 1)
            for (j in 0 until row.size) {
                val v = row.values.toList()[j]  // queryForList 保序 LinkedHashMap
                dr.createCell(j).setCellValue(if (v == null) "" else v.toString())
            }
        }
        val baos = java.io.ByteArrayOutputStream()
        wbk.write(baos)
        wbk.close()
        sendFile(response, "$title.xls", "application/vnd.ms-excel", baos.toByteArray())
    }
}
