package com.jlrc.rcpq.web

import com.jlrc.rcpq.service.td.TdcImpHzCases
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
                          private val audit: AuditLog,
                          private val tdcImpHzCases: TdcImpHzCases) {

    private fun nextval(seq: String) = jdbcTemplate.queryForObject("SELECT nextval('$seq')", Long::class.java)!!

    @PostMapping("/next-batch")
    fun nextBatch(): Map<String, Any?> = mapOf("ace100" to nextval("seq_ce10_ace100"))

    /** 新签导入批次行(tc90_bp), 字段白名单逐一绑定(含校验必填: 身份证有效期/联系电话/协议首签日期/服务费标准)。
     *  单455 批A2: +31 可录域扩列(旧 tdba_cont.jsp 九组可录族·bp 列集∩校验/提交消费集·
     *  jsp_fields_tdba.md 逐域行号锚·aab004_1 部门=PRC 直引 :673/旧 qs 挂接已注释等效裸输入)——
     *  员工基本 ac01 带出族(aac004/aac006/aac017/aac024/aac033/
     *  aae006/aac180-185/aca111/aac014/aac007/aac015/atc901)不在 tc90_bp 列集=批次通路
     *  服务端提交段 ac01 带出承载(TdbpImportCases :652-655)·前端不录不传。三默认值(aac005/aac012/
     *  aac009)改真录·null 旧默认兜底(裁②)。经办戳 aae019/020/036 服务端填(旧面工资账号组自动带)。
     *  单538 勘正: 原注 aab299 名列「不在 tc90_bp 列集」族=考据误(PG information_schema 实拍
     *  tc90_bp/tc90 12 列全在 2026-12-27)·aab299 已入本单挂账 11 域扩形·其余族零动。 */
    data class HireRow(
        val aac002: String, val aac003: String, val aae00p: String,
        val atb930: Long, val atb900: Long, val aab001: Long,
        val atc90a: String, val atc90c: String, val atc90d: String?,
        val atc905: String, val aae002: String, val aaa401: String?,
        val aaa100: String?, val aaa203: String?, val aaa301: String?,
        val aab004: String?, val aab004_1: String?,
        val aae005: String, val atc90ax: String, val atc90b: String,
        val atb90a: String, val atb90b: String?,
        // 批A2 +30: 员工基本(aac005 民族/aac011 文化/aac012 人员身份/aac009 户口/aac013 招工/
        // atc902 联系地址/aae013 备注/aae00b 员工号/aae00a 职工号)+合同(atc907 工时/atc908 岗位/
        // atc909 用工方式)+退休三方(atb90c 个人社保单位承担/atc90ah 是否签订/atc90aj 类别/atc90ak/
        // atc90al 签订日期/atc90am/atc90an)+工会(atc90zb/za)+险金开关(aaa402 医保/aaa407 公积金/
        // aaa110 医保属地/aaa120 公积金属地/aaa302 医保基数/aaa303 公积金基数/atb90s 默认公积金比例)+
        // 工资账号(bbb001/bbb002)
        val aac005: String?, val aac011: String?, val aac012: String?, val aac009: String?,
        val aac013: String?, val atc902: String?, val aae013: String?, val aae00b: String?,
        val aae00a: String?, val atc907: String?, val atc908: String?, val atc909: String?,
        val atb90c: String?, val atc90ah: String?, val atc90aj: String?, val atc90ak: String?,
        val atc90al: String?, val atc90am: String?, val atc90an: String?,
        val atc90zb: String?, val atc90za: String?,
        val aaa402: String?, val aaa407: String?, val aaa110: String?, val aaa120: String?,
        // 单478: 参保年月两域+跨年标识(tc90_impnew 模板 seq38/41+ATC90R·批A2 漏网·校验派遣+参保必拦)
        val aaa603: String?, val aaa503: String?, val atc90r: String?,
        val aaa302: String?, val aaa303: String?, val atb90s: String?,
        val bbb001: String?, val bbb002: String?,
        // 单538 挂账12域入口补齐: 11 字段扩形(bbb002 上行本已·批A2 漏网 11 域)——全可空 String?
        // (存量 payload 兼容=缺字段不炸 Jackson·487 五键形零触)·基数三域 tc90_bp 列型 varchar
        // (实拍·普通 ? 占位)·aab299 值形「ID-名称」(批A2 注「不在 tc90_bp 列集」考据误勘正:
        // tc90_bp/tc90 12 列全在=PG information_schema 实拍 2026-12-27)
        val aaa403: String?, val aaa404: String?, val aaa405: String?,
        val aaa304: String?, val aaa305: String?, val aaa306: String?,
        val atc90p: String?, val atc90pa: String?, val atc90w: String?,
        val aaa605: String?, val aab299: String?,
        val aae011: String?,
    )

    @PostMapping("/hire-batch")
    fun hireBatch(@RequestBody r: HireRow): Map<String, Any?> {
        audit.log(null, "wb:hire-batch", null, r)
        val ace = nextval("seq_ce10_ace100")
        // 经办戳: 旧面工资账号组 getUserInfo() 自动带(azaa_cont.js :255-257 先例)→新链 aae011 查
        // sys_org_user_unit(opers() :363 同源·aae019/aae020 列实文)
        val oper = r.aae011?.let { op ->
            try {
                jdbcTemplate.queryForMap(
                    "SELECT aae019, aae020 FROM sys_org_user_unit WHERE aae011=?",
                    op.toLongOrNull() ?: -1L)
            } catch (e: Exception) {
                mapOf<String, Any?>("aae019" to null, "aae020" to null)
            }
        } ?: mapOf<String, Any?>("aae019" to null, "aae020" to null)
        jdbcTemplate.update(
            """INSERT INTO tc90_bp (id, ace100, aac002, aac003, aac005, aac012, aae00p, aac009, atc90a,
               atc90c, atc90d, atc905, aae002, aaa401, aaa100, aaa203, aaa301,
               aae005, atc90ax, atc90b, atb90a, atb90b, atb930, atb900, aab001, aab004, aab004_1,
               aac011, aac013, atc902, aae013, aae00b, aae00a, atc907, atc908, atc909,
               atb90c, atc90ah, atc90aj, atc90ak, atc90al, atc90am, atc90an, atc90zb, atc90za,
               aaa402, aaa603, aaa407, aaa503, aaa110, aaa120, aaa302, aaa303, atb90s, atc90r, bbb001, bbb002,
               aaa403, aaa404, aaa405, aaa304, aaa305, aaa306, atc90p, atc90pa, atc90w, aaa605, aab299,
               aae019, aae020, aae036)
               VALUES (nextval('seq_tc90_id'), ?, ?, ?, ?, ?, ?, ?, ?,
               ?, ?, ?, ?, ?, ?, ?, ?,
               ?, ?, ?, ?::numeric, ?::numeric, ?, ?, ?, ?, ?,
               ?, ?, ?, ?, ?, ?, ?, ?, ?,
               ?, ?, ?, ?, ?, ?, ?, ?, ?,
               ?, ?, ?, ?, ?, ?, ?::numeric, ?::numeric, ?, ?, ?, ?,
               ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
               ?, ?, to_char(localtimestamp,'YYYY-MM-DD HH24:MI:SS.MS'))""", // 单477 裁②: to_char 保旧形(旧库 Java 格式串「yyyy-MM-dd HH:mm:ss.SSS」逐字同构·localtimestamp 无偏移·MS=3 位毫秒·勿裸 now() 落 varchar)·单478: 列 57→60 占位符 55→58(aaa603/aaa503/atc90r)·单538: 列 60→71 占位符 58→69(挂账12域 11 列·tc90_bp 列型全 varchar=普通 ? 占位·bbb002 列本已在)
            ace, r.aac002, r.aac003,
            // 三默认值 null 兜底(裁②: 旧硬编码 '01-汉族'/'91-其他人员'/'10-城镇失业' 改真录)
            r.aac005 ?: "01-汉族", r.aac012 ?: "91-其他人员", r.aae00p, r.aac009 ?: "10-城镇失业",
            r.atc90a, r.atc90c, r.atc90d, r.atc905, r.aae002.ifEmpty { null }, // 单487: 空串 null 化=旧模板空列等价(清空走 proc「不能为空」拒绝行·非「格式不正确」勘微)
            r.aaa401, r.aaa100, r.aaa203, r.aaa301, r.aae005, r.atc90ax, r.atc90b,
            r.atb90a, r.atb90b ?: "0", r.atb930, r.atb900, r.aab001, r.aab004 ?: "单位名", r.aab004_1,
            r.aac011, r.aac013, r.atc902, r.aae013, r.aae00b, r.aae00a, r.atc907, r.atc908, r.atc909,
            r.atb90c, r.atc90ah, r.atc90aj, r.atc90ak, r.atc90al, r.atc90am, r.atc90an, r.atc90zb, r.atc90za,
            r.aaa402, r.aaa603, r.aaa407, r.aaa503, r.aaa110, r.aaa120, r.aaa302, r.aaa303, r.atb90s, r.atc90r, r.bbb001, r.bbb002,
            // 单538: 挂账11域绑定(列序=bbb002 后 aae019 前·占位符逐位对齐·单477 课 INSERT 列清单↔实参表同步律)
            r.aaa403, r.aaa404, r.aaa405, r.aaa304, r.aaa305, r.aaa306,
            r.atc90p, r.atc90pa, r.atc90w, r.aaa605, r.aab299,
            oper["aae019"], oper["aae020"]) // 单477 修: 删尾孤儿 null(56→55 对齐·22023 绑定越界根因·aae036=内联 now() 服务端经办戳保形)
        return mapOf("ace100" to ace)
    }

    /** 黑名单查询(缺键随批·裁③认): 旧 jsid_cancle→doCancle(tdba_cont.js :582-601)→
     *  tdba_dialog_aa91List.jsp 网格 12 列(aaa911/aae100/aaa912/aaa914/aaa913/bae019/bae020/
     *  bae036/aae013/aae019/aae020/aae036)·条件 aac002='...'+有效标记 aae100='1'(弹窗 js :15)。
     *  服务端校验链兜底已有(TdbpImportCases :398 同查询)·本端点=旧人工查询通路复显。
     *  旧 qsSelectAac002 atc90aw 标志位(tdba_cont.js :2529-2534)不落批次(atc90aw 非 tc90_bp
     *  列·提交段零消费)=差异申报。 */
    @GetMapping("/blacklist")
    fun blacklist(@RequestParam aac002: String): List<Map<String, Any?>> =
        jdbcTemplate.queryForList(
            """SELECT aaa911, aae100, aaa912, aaa914, aaa913, bae019, bae020, bae036,
                   aae013, aae019, aae020, aae036
               FROM aa91 WHERE aac002=? AND aae100='1' ORDER BY aae036 DESC""", aac002)

    /** 合同历史查询(缺键随批·裁③认): 旧 jsid_history→doHistory(tdba_cont.js :603-622)→
     *  tdba_dialog_tc90List.jsp 网格 31 列(fixed aab004/aab004_1+header atc90x…aaa306)·
     *  条件 aac001(弹窗 js :16 REQ-tdba_dialog_tc90List-tc90Store-query)。
     *  通路差异: 旧面 aac001 由行选带出, 新面人工键=身份证→服务端经 ac01 解析 aac001
     *  (tc90 查询条件仍=aac001 忠实); ac01 无此 aac002 → aac001=null(前端=旧门文案
     *  「请先选择个人基本信息!」doHistory :619-621 同义: 个人基本信息未登记)。 */
    @GetMapping("/contracts-history")
    fun contractsHistory(@RequestParam aac002: String): Map<String, Any?> {
        val aac001 = jdbcTemplate.queryForList(
            "SELECT aac001 FROM ac01 WHERE aac002=?", aac002)
            .firstOrNull()?.get("aac001") as? Number
        val rows = if (aac001 == null) emptyList() else jdbcTemplate.queryForList(
            """SELECT aab004, aab004_1, atc90x, aae013, aae00a, aac013, aae00p, atc90a,
                   atc909, atc90c, atc90d, atc904, atc905, atc907, atc908, atc90e, atb904,
                   atc90f, atc90g, atc90h, aaa001, aaa002, aaa003, aaa004, aaa101,
                   aaa301, aaa302, aaa303, aaa304, aaa305, aaa306
               FROM tc90 WHERE aac001=? ORDER BY atc900 DESC""", aac001.toLong())
        return mapOf("aac001" to aac001?.toLong(), "rows" to rows)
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
            ace, r.aac002, r.aac003, r.atc90c.ifEmpty { null }, r.atc90d.ifEmpty { null }, r.aac002, r.aac003) // 单487: 空串 null 化=旧模板空列等价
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
            // 批A2: 扩回显列(新录域 aac005/aac011/atc907/aaa401/402/407/302/303/bbb001
            // +校验回写派生 aaa304/305/306 — 服务端算给你看)
            "tc90_bp" to listOf("aac002", "aac003", "atc90a", "atc90c", "atc90d", "atc905",
                "aac005", "aac011", "atc907", "aaa401", "aaa402", "aaa407", "aaa302", "aaa303",
                "aaa304", "aaa305", "aaa306", "bbb001", "ace10a", "ace10b"),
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
            // 单409 子波3 (52 tddg): 工资导入批次行表=tc95_bp 批次(ace100+ace10a 校验态+ace10b 原因);
            // 旧面=失败数据/成功数据双页签 tc93_bp1Store_no/ok(tddg_cont.jsp :171/:190), 新通道=tc95_bp
            // 引擎批次(过程异名已申报族)→批次行面挂 /wb/batch 尾位(仅无更早族命中该 ace 时可达)
            "tc95_bp" to listOf("aac002", "aac003", "ace10a", "ace10b"),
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
    /** 结算单元清单。单455 批A2: aab001 支/全量支 4→15 列扩(裁②认)——旧 tdba 结算单元信息组
     *  带出 13 域(doSelectTb93 tdba_cont.js :1803-1936 v_ab01_tb90_tb93Store)回显承载, 走视图
     *  v_ab01_tb90_tb93(atb904-907/aab00a 从 ab01/tb90 join·tb93 基表无)。aae008(邮编)视图/
     *  ab01/tb93 三处均无列=数据源缺口不实补(对照表如实标注)。 */
    @GetMapping("/settle-units")
    fun settleUnits(@RequestParam(required = false) aab001: Long?,
                    @RequestParam(required = false) zzz011: String?): List<Map<String, Any?>> =
        when {
            !zzz011.isNullOrEmpty() -> jdbcTemplate.queryForList(
                """SELECT atb930, atb931, aab004 FROM v_ab01_tb90_tb93
                   WHERE atb90r = '3' AND zzz011 = ? ORDER BY atb900, atb930 DESC LIMIT 2000""", zzz011)
            aab001 == null -> jdbcTemplate.queryForList(
                """SELECT atb930, atb931, aab001, atb900, atb904, atb905, atb906, atb907,
                       atb934, atb935, atb90ad, atb90y, atb90aa, atb90ae, aab00a
                   FROM v_ab01_tb90_tb93 ORDER BY atb930 LIMIT 2000""")
            else -> jdbcTemplate.queryForList(
                """SELECT atb930, atb931, aab001, atb900, atb904, atb905, atb906, atb907,
                       atb934, atb935, atb90ad, atb90y, atb90aa, atb90ae, aab00a
                   FROM v_ab01_tb90_tb93 WHERE aab001=? ORDER BY atb930""", aab001)
        }

    /** 险金户头主档案(AB01.AAA030 全量 distinct) — 各工作台户头下拉的主数据源
     *  (hz/heads 为推送态下拉, 未推送月份为空时用此兜底) */
    @GetMapping("/aaa030s")
    fun aaa030s(): List<Map<String, Any?>> = jdbcTemplate.queryForList(
        """SELECT aaa030, (array_agg(aaa031 ORDER BY aae036 DESC NULLS LAST))[1] AS aaa031,
                  count(*) AS units
           FROM ab01 WHERE aaa030 IS NOT NULL GROUP BY aaa030 ORDER BY aaa030""")

    /** azaa 新增单位编号自动生成(347 批 I065 P3 新增腿)。旧 azaa_cont.js doNew :253
     *  getValueByHql("select lpad(nvl(max(aab00a), '0') + 1, 8, '0') from AB01 where substr(aab00a,9,9) is null")
     *  =短域 max(check-then-act 零写入发号)。考据: Oracle substr(x,9,9) IS NULL ⇔ x 为 NULL 或 length≤8,
     *  PG 转写 coalesce(substring(aab00a,9,9),'')=''(PG 越界子串='' 非 NULL); max 取字面序
     *  COLLATE "C"=Oracle BINARY(323 课: zh_CN.UTF-8 次级权重差)再数值+1。旧注释自书「不足6位」
     *  与实现 lpad(…,8,'0') 漂移=旧侧自身文案漂移(kanA【7】), 实现为准 8 位。
     *  有意差异（单375 裁1 案A 序列化·347 挂账注记兑现·368 普查 A2⑤ 竞态面）：并发双 GET 同值
     *  （375 修前 P3 实锚：双 '98753170'·顺序双发亦同值=零写入不耗号）→序列 seq_ab01_aab00a 取号
     *  （申报制通道 scripts/db/seq_cc3_375.sql·地板 98753169=短域 max 实拍·首发 98753170 与旧形
     *  逐数同形·取号语义=每次调用必新值=发号即耗号）。返回值形（lpad 8 位）不变。
     *  长域边界候裁挂账（回执 376）。地板健康断言随批（floor_health353 CUSTOM 段）。 */
    @GetMapping("/azaa-next-aab00a")
    fun azaaNextAab00a(): Map<String, Any?> = mapOf(
        "aab00a" to jdbcTemplate.queryForObject(
            "SELECT lpad(nextval('seq_ab01_aab00a')::text,8,'0')", String::class.java))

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
            // 单455 批A1: az 单位/人员四面表单码表 6 类(旧 azab_cont.jsp :102-:126 codelist
            // lemis_codelist_aab048/aab054/aab022/aab021+azba_cont.jsp :401/:173 aae00r/acc029
            // 绑定; PG aa10 在册实拍 AAB021 8/AAB022 16/AAB048 14/AAB054 4/AAE00R 2/ACC029 5
            // 行 2026-12-17·unitfile.js 单位/人员表单码表下拉)
            "AAB021", "AAB022", "AAB048", "AAB054", "AAE00R", "ACC029",
            // 单455 批A2: hire 新签工作台码表 12 类(裁认 8+候认 4·旧 tdba_cont.jsp 逐域 meta 实锚
            // 见 work/ddcp455/codes12_legacy_anchors.md·PG aa10 实拍 2026-12-17: ATC907 3/
            // ATB90C 2/AAA401 2/AAA402 2/AAA407 2/AAE00A 4/ATB90S 3/ATC90AH 2/ATC90AJ 5/
            // ATC90AM 2/ATC90ZB 3/ATC90ZA 3 行·hire.js hireLoadCodes 下拉)
            "ATC907", "ATB90C", "AAA401", "AAA402", "AAA407", "AAE00A", "ATB90S", "ATC90AH",
            "ATC90AJ", "ATC90AM", "ATC90ZB", "ATC90ZA",
            // 309 批 I147-tdla: 条件域 3 下拉+网格 4 码表列(旧 tdla_cont.jsp renderType
            // codelist lemis_codelist_* 绑定·PG aa10 在册实拍 ATC8M3 3/ATC8M4 2/ATC937 5/
            // BBB002 714/AAE119 4 行·tdla.js tdlaLoadCodes)
            "ATC8M3", "ATC8M4", "ATC937", "BBB002", "AAE119",
            // 单313 I016/I018 弹窗域族: tdgb_dialog 参数项目/可否补结+tdgg_dialog 类别显示
            // (旧弹窗 js codelist AAA941/AAA943/AAA981 绑定·PG aa10 在册实拍 12/2/7 行
            // 2026-12-10·ui313 run1 逮住=选择下拉恒空·309 批 I147 同族白名单扩面)
            "AAA941", "AAA943", "AAA981",
            // 单411 子波3 tdgf 查询条件域: 有效标记(旧 tdgf_cont.jsp :68 codelist lemis_codelist_aae100
            // 绑定·PG aa10 在册实拍 2 行 0=无效/1=有效 2026-12-16·approval.js tdgf 条件族 AAE100 下拉)
            "AAE100",
            // 单315 I142 P4 开发票申请弹窗: 借发票/到账发票+专票/普票+发票项目 multi 三族
            // (旧 tdlx_dialog.jsp :49/:55/:69 codelist lemis_codelist_atb991/992/993 绑定·
            // PG aa10 在册实拍 2/2/8 行 2026-12-10·query.js lxFp 族)
            "ATB991", "ATB992", "ATB993",
            // 单331 I002 P3 tdnb 钻取弹窗 2 族: tb96/tb9a 弹窗欠费标识+tb97 弹窗单位/个人
            // (旧 tdnb_dialog_tb96.jsp :32/tdnb_dialog_tb97.jsp :29/tdnb_dialog_tb9a.jsp :35
            // codelist lemis_codelist_atb96z/atb976 绑定·PG aa10 在册实拍 ATB96Z 3/ATB976 3 行
            // 2026-12-10·query.js nb 钻取面族)
            "ATB96Z", "ATB976",
            // 单333 I001 P3 tdna 钻取弹窗 7 族: TB90/TB901 协议类别+TC90 弹窗组别/性别/合同
            // 状态/合同类别/社保状态/医保状态/公积金状态+TB93 个人交纳现金(现金缴纳方式码表)
            // (旧 tdna_dialog_TB90.jsp :29/tdna_dialog_TB901.jsp :29 atb904·tdna_dialog_TC90.jsp
            // :54/:100/:103/:104/:108/:111/:114 aab00e/aac004/atb90r/atc90a/atc90p/atc90pa/atc90w·
            // tdna_dialog_TB93.jsp :34 atb962 codelist=atb934 绑定·PG aa10 在册实拍 ATB90R 5/
            // AAC004 2/ATC90A 3/ATC90P 5/ATC90PA 5/ATC90W 5/ATB934 2 行 2026-12-10·
            // ATB904/AAB00E/ATC937/ATB96Z 已在册直用; aae002 费用清单月码表 lemis_codelist_aae002
            // PG aa10 零行=码表缺→原值直显如实申报)
            "ATB90R", "AAC004", "ATC90A", "ATC90P", "ATC90PA", "ATC90W", "ATB934",
            // 单335 I085 P6 tdae 四弹窗族 4 类: 单位性质+是否已签垫付协议+是否个人社保单位
            // 承担+结算方式(旧 tdae_dialog_qxcl.jsp :96 aab019/:200 atb90ac/:226 atb90c/:234
            // atb90ad codelist lemis_codelist_* 绑定·PG aa10 在册实拍 AAB019 6/ATB90AC 2/
            // ATB90C 2/ATB90AD 4 行 2026-12-10·audit.js d3 弹窗回显面族)
            "AAB019", "ATB90AC", "ATB90C", "ATB90AD",
            // 单345 波A az 档案域批 15 类: azba 教育背景(jybj)/工作简历(gzjl)弹窗+grid2/grid3
            // codelist 绑定(旧 azba_dialog_jybj.jsp renderType codelist lemis_codelist_* 11 类=
            // aac0d2/aac0d3/aac0d6/atc011/aac037/aac038/aac039/aac041/aac042/aac0d7/aac043+
            // azba_dialog_gzjl.jsp 4 类=aac0b1/aac015/aac0b6/aac0b8·2026-12-10 亲读实录
            // work/ddcp345/345_kanA_waveA.log【jybj/gzjl codelists】段; PG aa10 在册实拍
            // ATC011 9/AAC0D2 4/AAC0D3 3/AAC0D6 7/AAC037 5/AAC038 25/AAC039 3/AAC041 8/
            // AAC042 4/AAC0D7 8/AAC043 7/AAC0B1 6/AAC015 5/AAC0B6 2/AAC0B8 9 行·query.js azba)
            "ATC011", "AAC0D2", "AAC0D3", "AAC0D6", "AAC037", "AAC038", "AAC039", "AAC041",
            "AAC042", "AAC0D7", "AAC043", "AAC0B1", "AAC015", "AAC0B6", "AAC0B8",
            // 单355 I122 P6 tdcaw tab1 登记表单面 8 族: 异动原因+公积金比例+六险异动情况
            // (旧 tdcaw_cont.jsp tab1 codelist lemis_codelist_atc061/:97 atb90s/atc062-067
            // 绑定亲读实录 work/ddcp355/355_kanA_tdcaw_src.log【B】段; PG aa10 在册实拍
            // ATC061 7/ATB90S 3(值域 12:12/12:7/7:7 冒号值无横线=lxOpts 整串 v 兼容)/
            // ATC062-066 各 3/ATC067 4 行 2026-12-11·special.js b06 表单族)
            "ATC061", "ATB90S", "ATC062", "ATC063", "ATC064", "ATC065", "ATC066", "ATC067",
            // 单384 后续波 audit.js AUDLG 弹窗回显面族 +45: 旧 13 单笔审核弹窗 JSP 机械提取
            // (work/ddcp_audlg/extract_dialog_fields.py)码表全族差集——是否参保六族 AAA401-407
            // 各 2·大额医疗承担方式 AAA803 2·基本信息 AAC017 5/AAC024 13/AAC033 6·协议域
            // ATB90D/E/F/G/H/I/J 各 2/ATB935 3/ATC907 3/ATC90AA 2/ATC90F 3/ATC90G 2/ATC90H 4/
            // ATC90AF 2/ATC90AG 2/ATC90AH 2/ATC90AI 2/ATC90AJ 5/ATC90AM 2/ATC90AS 2/ATC90AT 2/
            // ATC90AW 2/ATC90L 2/ATC90M 2/ATC90N 2/ATC90R 2·工伤参保状态 ATC90PB 5·合同年度
            // ATC90T1-T6 各 2·工时制度 ATC9WC 11 行(PG aa10 实拍 2026-12-14;
            // AAE002 零行不在册=弹窗原码直显如实申报)
            "AAA401", "AAA402", "AAA403", "AAA404", "AAA405", "AAA406", "AAA407", "AAA803", "AAA605",
            // 单538: AAA605 是否存在职业病危害(hire 挂账12域 hireLoadCodes 同步律——aa10 实拍
            // 2 行 1=是/0=否 2026-12-27; 旧源提交段 :1483 空值兜 '0' 语义在册)
            "AAC017", "AAC024", "AAC033", "ATB90D", "ATB90E", "ATB90F", "ATB90G", "ATB90H",
            "ATB90I", "ATB90J", "ATB935", "ATC907", "ATC90AA", "ATC90AF", "ATC90AG", "ATC90AH",
            "ATC90AI", "ATC90AJ", "ATC90AM", "ATC90AS", "ATC90AT", "ATC90AW", "ATC90F", "ATC90G",
            "ATC90H", "ATC90L", "ATC90M", "ATC90N", "ATC90R", "ATC90PB", "ATC90T1", "ATC90T2",
            "ATC90T3", "ATC90T4", "ATC90T5", "ATC90T6", "ATC9WC",
            // 单411 子波1 tdic 退休申报弹窗 3 族: 是否社保本单位退休+审批退休标识+是否医保本单位退休
            // (旧 tdic_cont.jsp :122 atc101/:137 atc104/:147 atc107 codelist lemis_codelist_atc101/
            // atc104/atc107 绑定亲读; PG aa10 在册实拍 ATC101 2/ATC104 2/ATC107 2 行 2026-12-16·
            // matters.js ic 弹窗 icCodeLoad; ui411w1 run1 逮住=下拉恒空空数组·313 I016 同族扩面)
            "ATC101", "ATC104", "ATC107",
            // 单433 子波3 tdlt/tdlz 垫付族 2 类: 垫付项目+审核标识(旧 tdlt_cont.jsp :100/:106/
            // :168/:173 atb982/aae114+tdlz_cont.jsp :55 aae114/:69 atb982 codelist
            // lemis_codelist_atb982/aae114 绑定亲读; PG aa10 在册实拍 ATB982 3(10-全额垫付/
            // 20-保险垫付/90-其他垫付)/AAE114 3(0-未审核/1-审核通过/2-审核不通过) 行 2026-12-16·
            // funds.js c982/c114+cfmt 网格码表列族; ATC937/ATB96Z/AAE119 已在册直用;
            // AAE002 零行不在册=tdlz 网格 aae002 列原值直显如实申报(333 先例))
            "ATB982", "AAE114",
            // 单468 缺翻译修复波首批 3 类(渲染层码表翻译·special/audit): 保单状态+收取方式+
            // 审核状态(旧 tdcbi_cont.jsp :95 atc05z/atd04c=tddx_dialog_imp.jsp :42/:72+
            // tddx_dialog_query.jsp :107(493 签收勘微①勘正·renderType=atd04c@lemis_codelist_atd04c
            // 亲读)/tdbd_dialog_mxjs.jsp
            // atc9t4 codelist 绑定亲读·PG aa10 在册实拍 ATC05Z 2(0-未结算/1-已结算)/
            // ATD04C 2/ATC9T4 4(1-暂存…) 行 2026-12-18·special.js SPECIAL_CODEFMT/
            // audit.js T9T4 拉取消费)
            "ATC05Z", "ATD04C", "ATC9T4",
            // 单468 续批 batch2 emplq 1 类(渲染层码表翻译·bo 网格 atc97a 档案审核状态列):
            // 旧 tdbo_cont.jsp :135 cell renderType=atc97a codelist lemis_codelist_atc97a
            // label「档案审核状态」绑定亲读 2026-12-19·PG aa10 在册实拍 ATC97A 3 行·
            // emplq.js EMPLQ_CODEFMT 19 族消费(其余 18 类 AAA401-407/AAC004/ATB904/ATB90R/
            // ATC909/ATC90A/ATC90F/ATC90G/ATC90H/ATC90K/ATC937/AAB00E 均已在册直用)
            "ATC97A",
            // 单468 批3 report 3 类(渲染层码表翻译·异动/补退费七面主名单网格+yy 参保异议):
            // 申报状态 atc9w2(旧 tdca:114/tdcaf:103/tdcb:110/tdcbe:102/tdcbo:106 codelist
            // lemis_codelist_atc9w2 亲读 2026-12-19)+审核状态 atc9w8(旧 tdcaf:93/tdcb:176/
            // tdcbe:93/tdcbo:97)+参保状态 atc9w1(旧 tdcan_cont.jsp:96·yy 面)——PG+Oracle
            // 备份库 aa10 双侧实拍逐类全同 ATC9W1 3(1-新参保/2-续保/3-停保)/ATC9W2 2
            // (0-未申报/1-已申报)/ATC9W8 4(1-暂存/2-提交审核/3-审核通过（生效）/4-结果提交
            // 前台)·report.js REPORT_CODEFMT 3 族消费。ABP001 有意不进(f9 批3 裁②: 旧
            // tdcax_cont.jsp:98 renderType="aac002" 挂 lemis_codelist_abp001=旧侧元数据
            // 错配·身份证列挂合同形态 4 码恒 miss→旧运行态=raw 直显·接线=虚翻)
            "ATC9W1", "ATC9W2", "ATC9W8",
            // 单468 批4 query 5 类(渲染层码表翻译·统计查询九子面 43 行·申报件
            // work/ddcp468/申报件_单468批4_query站范围.md·f9 五裁全准 2026-12-19+
            // 落刀前数据域全量复核勘误): 人员身份 aac008(tdhm:295)+承担方式
            // atb93t(tdhq:90)+承担方 atb99z(tdhdd:127)+退休审批 atc105(tdhz:110)+
            // 通用状态 dstatus(tdhcc:95/tdhdd:144 同名+hb atc0a1 错配按锚接线
            // tdhb:113@dstatus——tc0a.atc0a1={1:832,0:10} 命中 DSTATUS 键域 f9 批4
            // 裁①=按锚复刻与旧一致)——PG+Oracle 备份库 aa10 双侧逐类实拍全同
            // (5/5/2/2/4 行 2026-12-19)·query.js QUERY_CODEFMT 33 字段消费(其余
            // 28 类已在册直用)。AAA009/AAA901 申报 7 类撤下(数据域复核翻案:
            // v_tc90_dzh2.aaa901=年月串 hit=0 对 12 码/v_tc90_dzh2.aaa009=8 位编号
            // 串 hit=0/53008 对 2 码=ledger 同名锚但列数据恒 miss 接线=虚翻·506
            // 裁② ABP001 同律→转候裁=白名单只进消费类目)。AAC002/AAE002/ATB931/
            // ATC931 双侧零行+错配恒 miss+aaa009/aaa901/aae119 翻案 3 行+atc93w
            // 条件行 296 族=有意不进(f9 批4 裁②+数据域复核勘误·候裁不改码 12 行
            // 如实注)
            "AAC008", "ATB93T", "ATB99Z", "ATC105", "DSTATUS",
            // 单468 批5 unitfile 4 类(渲染层码表翻译·单位/个人档案站五簇 25 键·申报件
            // work/ddcp468/申报件_单468批5_unitfile站范围.md·f9 六裁全准 2026-12-19):
            // 联系人类别 aab071(azaa_dialog_contact.jsp:68 div+CL+azad_cont.jsp:215 cell+CL
            // 亲读)+是否默认联系人 aab078(azaa_dialog_contact.jsp:120+azad_cont.jsp:216)+
            // 主管部门 aab023(azad_cont.jsp:139 form div+CL+azad_dialog_detail.jsp:199
            // readonly div+CL·全空列=接线但零可观测批1 atb904 先例如实注)+技术职务
            // aac014(azba_dialog_grxz.jsp:407 cell+CL·tab3 休眠网格 azbaFmt 三元形)——
            // PG+Oracle 备份库 aa10 双侧逐类实拍全同 AAB071 5/AAB078 2/AAB023 16/
            // AAC014 5 行 2026-12-19 DbQ2·unitfile.js UNITFILE_CODEFMT 9 字段+
            // AZBA_FORM_CATS/AZBA_CODE_CATS 消费(其余 10 类 AAB019/AAB020/AAB021/
            // AAB022/AAB048/AAB054/AAC009/AAC013/AAE00P/AAE00R 均已在册直用: 单299/
            // 单335/单455 批A1 历波既扩 grep 实证)
            "AAB071", "AAB078", "AAB023", "AAC014",
            // ── 单468 批6(f9 追认令 2026-12-19·fees/matters/query 三站 +6 类·批6 其余注册键
            // 已在册直用: AAB00E/ATB904/ATB90Y/ATB90AA/ATB90R/AAC004/AAA401/ATC101/ATC104/
            // ATC105)——ATB90AE 劳务类别(fees da/dc·旧 tdda:138-142 div+CL 亲读·
            // v_ab01_tb90_tb93.atb90ae 值域{01×325,02×942,03×8,04×47} 1322/1322=100%)+
            // AAA802 模板停用标志(fees df 主网格·旧 tddf:30 aa802 cell+CL·aa80 值域{0,1}
            // 397/397=100%)+AAA901 工资项目(fees df 明细 aa81·旧 tddf:51/:55 aa901 cell+CL
            // 亲读·aa81.aaa901 值域 8 值 617/617=100%⊆AAA901 12 键——f9 注记①: 注册键=
            // fees|df|aaa901·query hm|aaa901 年月串族保持不注册·电池 PQ.13 腿 raw 断言绿)+
            // ACB208 是否冻结(fees df·旧 tddf:30/:51/:55 同面板·aa81.acb208 值域{0}⊆
            // {0,1} 616/616=100%)+AAE214 确认标记(matters ip/tdis·旧 tdip:112/tdis:115 亲读
            // ·tc04.aae214 值域{1,0} 973/973=100%)+ATC93W 发放标记(query tdhaa2·tc93.atc93w
            // 值域{0,1}⊆键域 hit=100%·直查证据 work/ddcp510/b6_query14_probe_out.txt·f9
            // 追认令准)——PG+Oracle 备份库 aa10 双侧逐类实拍全同 ATB90AE 4/AAA802 2/AAA901
            // 12/ACB208 2/AAE214 3/ATC93W 2 行 2026-12-19 DbQ2·批6 红线①遵行: 只读白名单
            // 扩=零 DDL·零表结构·零同步链触碰
            // 批7 多站 82 键 +9 类(直查尺恒行: 列数据域∩码表命中→接线显名·逐测点
            // work/ddcp510/b7_hitrate_psql.txt)——AAA921 个税起征点标志(approval aa92
            // 网格 aaa921 列 2/2=100%)+ATC0A1 是否补缴(jishu sx/审核台 atc0a1·tc0a
            // 842/842=100%·批4 错配按锚注同族)+ATD049 是否发放(salary tddx·td04
            // 219/219=100%·旧 tddx_cont.jsp:108 FilteringSelect)+ISBT 是否补退(tax
            // j/m 面·tc93_db 6542 非空全中)+ACE10A 回盘结果(hz 社医工结果网格 ace10a
            // ·tc9w_bp 17190/17190 非空全中·53 空值如实注)+ATB90W 单位性质(unitagr
            // tdab xq select·tb90 全空列=旧 select 形复刻如实注)+BACKSIGN/INSIGN/
            // SAFESIGN 反馈/转入/险种(yy·tc90_yy 6596/6596 全中)——PG+Oracle 备份库
            // aa10 双侧逐行实拍全同 AAA921 2/ATC0A1 2/ATD049 2/ISBT 2/ACE10A 5/
            // ATB90W 2/BACKSIGN 2/INSIGN 2/SAFESIGN 4 行 2026-12-19 DbQ2+psql·
            // 批7 红线①遵行: 只读白名单扩=零 DDL·零表结构·零同步链触碰
            "ATB90AE", "AAA802", "AAA901", "ACB208", "AAE214", "ATC93W",
            "AAA921", "ATC0A1", "ATD049", "ISBT", "ACE10A", "ATB90W",
            "BACKSIGN", "INSIGN", "SAFESIGN",
            // 单481: hire 结算单元带出 7 码值域显示层翻译——扩 3 类(ATB90AE 已在册单468 批6
            // 段直用勿重复·ATB904/ATB90Y/ATB90AA 单299 池②段已在): 是否提前开票 ATB934/
            // 开票类别 ATB935/结算方式 ATB90AD(旧 tdba_cont.jsp :100/:106/:112 meta codelist
            // lemis_codelist_atb934/935/90ad 绑定=旧渲染器译码·readonly 回显域·批A2 复刻漏
            // 翻译层=裸码直显; atb935 另 displayStyle:"multi" 多值形=旧 ComboBox separator
            // 默认","劈译 ComboBox.js:43/:462·PG 值形实拍 '1,2' 1 行)。PG aa10 在册实拍
            // ATB934 2 行(01-是/02-否)/ATB935 3 行(1-增值税普通发票/2-增值税专用发票/3-收据)/
            // ATB90AD 4 行(1-独立核算/2-基金会冻结/3-计财处冻结/4-非冻结) 2026-12-21·
            // hire.js SETTLE_FMT→WB.codeFmt 注册显示译(settleInfo 原始值零改动)
            "ATB934", "ATB935", "ATB90AD",
            // 单551 C25/C26: tdhy tab6-5 市医保月异议反馈网格 2 码表列(旧 tdhy_cont.jsp
            // :1727 abp016/:1734 abp017 renderType meta codelist lemis_codelist_abp016/
            // abp017 绑定亲读·同名录→AA10 族=468 批7 先例; PG aa10 在册实拍 ABP016 4 行
            // 0-新参保/1-减员/2-参保异议/6-续保+ABP017 2 行 0-未处理/1-已处理 2026-12-28·
            // social.js yy4LoadCodes 变更类型/前台反馈结果两列)
            "ABP016", "ABP017")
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
               abp00a, atc30z, abp006, aaa030, aaa031, aac001, atc900, aae002, aae011, aae036
               FROM tc30_bp01 WHERE aaa030=? AND aae002=? ORDER BY id""", aaa030.toLong(), aae002.toLong())
        // 单475 批2 只读扩列 aae036(单399 形; tc30_bp01 196166/196166 全非空·ar 栅可选时刻列供数)

    /** TC30_BP02 薪金报盘行 */
    @GetMapping("/tax/bp02")
    fun taxBp02(@RequestParam aaa030: String, @RequestParam aae002: String): List<Map<String, Any?>> =
        jdbcTemplate.queryForList(
            """SELECT id, aac003, aac002, abp000, abp00r, abp003, abp004, abp005, abp006, abp007,
               abp008, aae013, aaa030, aaa031, atc900, aae002, aae011, aae036
               FROM tc30_bp02 WHERE aaa030=? AND aae002=? ORDER BY id""", aaa030.toLong(), aae002.toLong())
        // 单475 批2 只读扩列 aae036(单399 形; tc30_bp02 29042/29042 全非空·as 栅可选时刻列供数)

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
           aaa030, aaa031, atc93d, ssje, bdce, isbt, aae214, aae011, aae036
           FROM tc93_db WHERE aae002=? ORDER BY id""", year.toLong())
        // 单475 批2 只读扩列 aae036(单399 形; tc93_db 8696/8696 全非空·j/m 栅可选时刻列供数;
        // 注意 tc93_db.aae236 全空 0/8696 → j/m aae236__ts 不落·b1 账 wire=tc9w_bp01 系上游批次表非 UI 真通路)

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
        // 单399 供数硬门二批: 补旧 tdlb 发票网格列域 17 列全集(atb991/992/atb994_1..6/994_8
        // +尾部 aae013/aaa031/aae019/aae036) — 只读扩列: 零 DDL/零写路径(删除/开具守卫不动)/
        // 同步表不受影响, 响应只增键(迁移影响分析)。
        return jdbcTemplate.queryForList(
            """SELECT atb990, atb99y, atb994, aab004, atb993,
                      atb991, atb992, atb994_1, atb994_2, atb994_3, atb994_4, atb994_5,
                      atb994_6, atb994_8, aae013, aaa031, aae019, aae036
               FROM tb99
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
            // 单487: 空串 null 化=旧模板空列等价·take(6) 替 substring(0,6)(空串 IOOBE 500 雷)+
            // 空串不进 ::numeric(PG 22P02 500 雷)——清空域落 NULL 走 proc「不能为空」拒绝行
            bid, ace, r.aac002, r.aac003, r.atc90i.ifEmpty { null }, r.atc90av.take(6).ifEmpty { null },
            r.atc90av.ifEmpty { null }, r.aac002, r.aac003)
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

    /** 费用清单 TC93 网格行集(单541 #33·tdhy tab10 费用清单区 grid_8 查询链移植)。
     *  旧链 verbatim(tdhy_cont.js:1688-1698 亲读): getDS("tc93Store_grid").setCondition(
     *  getDS("tc93Store_form").createCondition("form_8","1=1 order by atc930"))+
     *  useTableAlias(false)+setInteraction("REQ-tdhy_cont-tc93Store-query")+query——
     *  泛型 InteractionBean(applicationContext-tdhy_cont.jsp.xml :95-140
     *  LemisBusinessMgrPoJo.query·POJODS 行集)。form_8 四域(aab004/aac002/aac003/atb931
     *  ·tdhy_cont.jsp form_8 :2484)=createCondition 非空列 like '%v%' 同形; ORDER BY
     *  atc930 verbatim。列集=grid_8 fixed 三列+header 列族(tdhy_cont.jsp :2536-2594
     *  renderType 逐列 verbatim·label=tc93Store_grid.ds.js metaData columns·
     *  work/ddcp541/grid8_labels.log)+行选键族(doView1 :1923-1934 取值列); 列存在性=
     *  在役 bdeb761c ds1 SELECT 同表同列覆盖(零 DDL 面)。cap 200(交互面 MAX_PAGE_SIZE
     *  同形)。只读无审计(铁律 8)。 */
    @GetMapping("/feelist-rows")
    fun feelistRows(@RequestParam(required = false) aab004: String?,
                    @RequestParam(required = false) aac002: String?,
                    @RequestParam(required = false) aac003: String?,
                    @RequestParam(required = false) atb931: String?): Map<String, Any?> =
        mapOf("rows" to feelistQuery(aab004, aac002, aac003, atb931))

    /** grid_8 40 列展示序 verbatim(tdhy_cont.jsp :2536-2594 renderType 逐列·fixed 三列+
     *  cells 37; label=tc93Store_grid.ds.js metaData columns·work/ddcp541/grid8_labels.log;
     *  cell5/cell28 同列 atc93y1=旧网格双头重复列 verbatim)。 */
    private val FEELIST_GRID_COLS = listOf(
        "aac003" to "姓名", "aac002" to "公民身份号码", "aae00b" to "员工号",
        "atc93aa" to "本次工资总额", "atc93y1" to "扣款-单位工会经费",
        "bba200" to "当月单位险金合计", "atb90a" to "单位代理费", "atc93bf" to "转款合计",
        "aaa301" to "当月社保缴费基数", "aaa302" to "当月医保缴费基数", "aaa303" to "当月公积金缴费基数",
        "bba001" to "当月养老单位缴", "baa001" to "当月养老个人缴",
        "bba003" to "当月失业单位缴", "baa003" to "当月失业个人缴",
        "bba002" to "当月医疗单位缴", "baa002" to "当月医疗个人缴",
        "bba005" to "当月生育单位缴", "bba004" to "当月工伤单位缴",
        "caa001" to "当月单位公积金月缴存额", "caa002" to "个人公积金月缴存额",
        "atb90t" to "当月公务员医疗补助单位缴",
        "atc93ba" to "补缴及退款保险差额（单位）", "atc93be" to "补缴及退款保险差额（个人）",
        "atc93bc" to "大病险（单位承担）", "atc93bd" to "大病险（个人承担）",
        "atc93y2" to "扣款-大病险", "atc93y1" to "扣款-单位工会经费",
        "atc93y3" to "扣款-单位代理费", "atc93bb" to "意外险（单位承担）",
        "atc93x1" to "返还单位费用", "atc93x3" to "个人交纳现金", "atc93yz" to "扣款合计",
        "atc93ab" to "累计应税金额", "atc93bg" to "补缴及退款个人所得税",
        "atc93ad" to "本次个人所得税(工资部分)", "atc93z1" to "实发工资",
        "atc93z2" to "税后扣除工会会费", "atc93z3" to "税后扣除费用",
        "atc93c" to "本次实发金额(合计)")

    /** form_8 四模糊域查询体(#33/#34 共用: 行集+导出同形同 cap)。 */
    private fun feelistQuery(aab004: String?, aac002: String?, aac003: String?,
                             atb931: String?): List<Map<String, Any?>> {
        val conds = ArrayList<String>(); val args = ArrayList<Any?>()
        mapOf("aab004" to aab004, "aac002" to aac002, "aac003" to aac003,
            "atb931" to atb931).forEach { (c, v) ->
            if (!v.isNullOrBlank()) { conds.add("$c LIKE ?"); args.add("%$v%") }
        }
        val where = if (conds.isEmpty()) "" else "WHERE " + conds.joinToString(" AND ")
        return jdbcTemplate.queryForList(
            """SELECT atb930, atb931, atc931, atc932, atc937, aae002,
               aac003, aac002, aae00b,
               atc93aa, atc93y1, bba200, atb90a, atc93bf, aaa301, aaa302, aaa303,
               bba001, baa001, bba003, baa003, bba002, baa002, bba005, bba004,
               caa001, caa002, atb90t, atc93ba, atc93be, atc93bc, atc93bd,
               atc93y2, atc93y3, atc93bb, atc93x1, atc93x3, atc93yz, atc93ab,
               atc93bg, atc93ad, atc93z1, atc93z2, atc93z3, atc93c
               FROM tc93 $where ORDER BY atc930 LIMIT 200""",
            *args.toTypedArray())
    }

    /** #34 网格导出(单541·grid_8 toolbar export="1" tdhy_cont.jsp :2581 verbatim·可用重建形)。
     *  旧=unieap 网格客户端导出(comps-all.js 网格导出框架链): 空行集门文案 verbatim
     *  「无可导出数据，请重新设置查询条件后再导出」(comps-all.js MessageBox 45 字段亲读,
     *  全角逗号)→导出当前网格行集。新承载=同一查询(与 /feelist-rows 同 WHERE 同 cap 200
     *  同序)=「当前网格行集」同形; .xlsx 表头=grid_8 40 列 JSP 序 verbatim(label=
     *  tc93Store_grid.ds.js metaData·work/ddcp541/grid8_labels.log·含 cell28 atc93y1 重复
     *  cell=旧网格双带头重复列 verbatim)。文件名自拟(旧客户端导出名不适用=可用重建申报)。
     *  导出留痕(铁律 8·audit 同 roster-export 形)。 */
    @GetMapping("/feelist-export")
    fun feelistExport(@RequestParam(required = false) aab004: String?,
                      @RequestParam(required = false) aac002: String?,
                      @RequestParam(required = false) aac003: String?,
                      @RequestParam(required = false) atb931: String?,
                      @RequestParam(required = false) aae011: String?,
                      response: jakarta.servlet.http.HttpServletResponse) {
        val rows = feelistQuery(aab004, aac002, aac003, atb931)
        audit.log(aae011, "export:feelist", "aab004=$aab004 aac002=$aac002 aac003=$aac003 atb931=$atb931",
            mapOf("count" to rows.size))
        val cols = FEELIST_GRID_COLS
        org.apache.poi.xssf.usermodel.XSSFWorkbook().use { wb ->
            val sh = wb.createSheet("tc93")
            val font = wb.createFont(); font.fontName = "宋体"; font.fontHeightInPoints = 10
            val hstyle = wb.createCellStyle(); hstyle.setFont(font)
            val hr = sh.createRow(0)
            cols.forEachIndexed { i, c -> hr.createCell(i).apply { setCellValue(c.second); cellStyle = hstyle } }
            rows.forEachIndexed { r, row ->
                val dr = sh.createRow(r + 1)
                cols.forEachIndexed { i, c ->
                    val v = row[c.first]
                    dr.createCell(i).setCellValue(v?.toString() ?: "")
                }
            }
            cols.indices.forEach { sh.autoSizeColumn(it) }
            val bytes = java.io.ByteArrayOutputStream().also { wb.write(it) }.toByteArray()
            sendFile(response, "费用清单查询.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", bytes)
        }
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

    // ═══ 单492 四键波: 市医保减员/省医保新参保两导出端点(模板承载通道) ═══

    /** 市医保减员登记表导出(492 键① af 导出减员·jsid_jy 通道重建)。调用面锚: tdcaf_cont.js
     *  :16→doJy 活态 :293-316(回源亲读 2026-12-18): 两门「无可导出数据!」:296/「请先选择
     *  险金户头名称!」:300 半角(前端承载); hql 10 列 :306(select '',aaa005,aac003,
     *  SUBSTR(abp005,3,4),aac002,F.F_GET_AAA103('ABP016',abp016),'','','','' order by
     *  baz001); ⭐bz 分支与查询过滤同源一变量(:294 jsid_aaa030_bz=险金户头 select 值→
     *  :306 hql aaa030= 同值+:305 =="1"→tdcad_chjy_export else tdcad_rzjy_export)→本端点
     *  aaa030 一参双用如实承载: ==1→expfile/chjy.xls else rzjy.xls(裁定② 双模板不收敛);
     *  filename 市医保减员登记表 :311。specialExport1→FileDownLoadServlet→IOUtilTxt 模板
     *  填充 createRow(i+8)(POI createRow=覆行重建, 旧同 API 同语义)→行 8+N..23 尾部样本
     *  □/√ 不触=残留如实复刻(裁定①)。差异(申报件键①对照表): hql JS 拼→参数化(注入面,
     *  tdla 先例); F_GET_AAA103(.60 定义缺失)→aa10 内联(055 题二裁定, 查无→NULL);
     *  模板字节级拷贝(md5 abbc685b/a588044e 在册)。 */
    @GetMapping("/af-jy-export")
    fun afJyExport(@RequestParam aae002: String, @RequestParam aaa030: Long,
                   @RequestParam aaa100: String, @RequestParam(required = false) aae011: String?,
                   response: jakarta.servlet.http.HttpServletResponse) {
        val rows = jdbcTemplate.queryForList(
            """SELECT '' AS c0, t.aaa005 AS c1, t.aac003 AS c2, substr(t.abp005,3,4) AS c3,
               t.aac002 AS c4,
               (SELECT aaa103 FROM aa10 WHERE aaa100='ABP016' AND aaa102=t.abp016) AS c5,
               '' AS c6, '' AS c7, '' AS c8, '' AS c9
               FROM tc9w1 t
               WHERE t.atc9w1='3' AND t.aae002=?::numeric AND t.aaa030=?::numeric AND t.aaa100=?
               ORDER BY t.baz001""",
            aae002.toBigDecimal(), aaa030, aaa100)
        audit.log(aae011, "export:af-jy", "aae002=$aae002 aaa030=$aaa030 aaa100=$aaa100",
            mapOf("count" to rows.size, "bz" to if (aaa030 == 1L) "chjy" else "rzjy"))
        val tpl = if (aaa030 == 1L) "chjy.xls" else "rzjy.xls"
        val wb = javaClass.getResourceAsStream("/expfile/$tpl")!!.use { ins ->
            org.apache.poi.ss.usermodel.WorkbookFactory.create(ins) }
        val sheet = wb.getSheet("Sheet1")
        rows.forEachIndexed { i, row ->
            val dr = sheet.createRow(i + 8)   // 覆行重建(旧 IOUtilTxt createRow(i+8) 同语义)
            for (j in 0 until 10) {
                val v = row.values.toList()[j]  // queryForList 保序 LinkedHashMap
                dr.createCell(j).setCellValue(if (v == null) "" else v.toString())
            }
        }
        val baos = java.io.ByteArrayOutputStream()
        wb.write(baos); wb.close()
        sendFile(response, "市医保减员登记表.xls", "application/vnd.ms-excel", baos.toByteArray())
    }

    /** 省医保新参保报盘导出(492 键③ ax 导出新参保·jsid_export 通道重建)。调用面锚:
     *  tdcax_cont.js :22→doExport 活态 :316-336(回源亲读 2026-12-18): 两门同键① 形
     *  (:317/:321 半角·前端承载); hql 22 列 :326(abp001..abp00k+aab004+zynum 原值直出
     *  无翻译=裁定⑧) order by aac002; module tdcax_export·filename 省医保新参保报盘
     *  :334→IOUtilTxt :1765→tdcax_export.xls createRow(i+2)=覆行重建→行 0-1(标题块+
     *  填写规则说明)保留零改写; col21 zynum 无头尾列保留(裁定⑦ quirk)。模板=expfile/
     *  tdcax_export.xls 字节级拷贝(md5 5f31a2cf 在册)·sheet 批量导入。差异: hql JS 拼→
     *  参数化(注入面·tdla 先例)。 */
    @GetMapping("/ax-xcb-export")
    fun axXcbExport(@RequestParam aae002: String, @RequestParam aaa030: Long,
                    @RequestParam aaa100: String, @RequestParam(required = false) aae011: String?,
                    response: jakarta.servlet.http.HttpServletResponse) {
        val rows = jdbcTemplate.queryForList(
            """SELECT t.abp001 AS c0, t.aac002 AS c1, t.aac003 AS c2, t.abp005 AS c3,
               t.abp006 AS c4, t.abp004 AS c5, t.abp007 AS c6, t.abp008 AS c7, t.abp009 AS c8,
               t.abp00a AS c9, t.abp00b AS c10, t.abp00c AS c11, t.abp00d AS c12,
               t.abp00e AS c13, t.abp00f AS c14, t.abp00g AS c15, t.abp00h AS c16,
               t.abp00i AS c17, t.abp00j AS c18, t.abp00k AS c19, t.aab004 AS c20, t.zynum AS c21
               FROM tc9w2 t
               WHERE t.atc9w1='1' AND t.aae002=?::numeric AND t.aaa030=?::numeric AND t.aaa100=?
               ORDER BY t.aac002""",
            aae002.toBigDecimal(), aaa030, aaa100)
        audit.log(aae011, "export:ax-xcb", "aae002=$aae002 aaa030=$aaa030 aaa100=$aaa100",
            mapOf("count" to rows.size))
        val wb = javaClass.getResourceAsStream("/expfile/tdcax_export.xls")!!.use { ins ->
            org.apache.poi.ss.usermodel.WorkbookFactory.create(ins) }
        val sheet = wb.getSheet("批量导入")
        rows.forEachIndexed { i, row ->
            val dr = sheet.createRow(i + 2)   // 覆行重建(旧 IOUtilTxt :1765 createRow(i+2) 同)
            for (j in 0 until 22) {
                val v = row.values.toList()[j]
                dr.createCell(j).setCellValue(if (v == null) "" else v.toString())
            }
        }
        val baos = java.io.ByteArrayOutputStream()
        wb.write(baos); wb.close()
        sendFile(response, "省医保新参保报盘.xls", "application/vnd.ms-excel", baos.toByteArray())
    }

    /** 社保新参保报盘导出(单547 #1 a 导出新参保·jsid_export 通道重建)。调用面锚:
     *  tdca_cont.js :20→doExport 活态 :337-368(回源亲读 2026-12-28): 行数门「无可导出数据!」
     *  :341 半角(前端承载·doExport 无户头门=doExport1/2/3 才有, 如实分立)→39 列 hql :417
     *  (abp001..abp012·**裸 null col34=「是否参加商业意外险」恒空 quirk verbatim=SQL NULL
     *  AS c34**)·allcon=doQuery :534 固定 atc9w1='1' and aae002+aaa030(+可选域 aac002/atc9w2/
     *  ifsyb/当月=导出跟随查询屏·前端两实参承载申报)+order by atc9w0(allcon 末拼 :549);
     *  module tdca_export_xcb→FileDownLoadServlet :81 分发→IOUtilTxt.object2ExcelTc9wHtjcbaexp
     *  (:1569): 模板 impTemplate/tdca_export_xcb.xls(md5 f48690ca06e4de41765f8aacc383a9c5
     *  字节级拷贝 expfile/ 在册)·sheet1(实名 Sheet1·getSheetAt(0) 等义)·**createRow(i+1)=
     *  行0 模板表头保留·行1 起覆行重建**·全列 39(=模板表头 39 列逐位对齐·xlrd 解出在档);
     *  filename=社保新参保报盘(:416)。差异: hql JS 拼→参数化(注入面·tdla 先例)。 */
    @GetMapping("/a-xcb-export")
    fun aXcbExport(@RequestParam aae002: String, @RequestParam aaa030: Long,
                   @RequestParam(required = false) aae011: String?,
                   response: jakarta.servlet.http.HttpServletResponse) {
        val rows = jdbcTemplate.queryForList(
            """SELECT t.abp001 AS c0, t.aac002 AS c1, t.aac003 AS c2, t.abp002 AS c3,
               t.abp003 AS c4, t.abp004 AS c5, t.abp005 AS c6, t.abp006 AS c7, t.abp007 AS c8,
               t.abp008 AS c9, t.abp009 AS c10, t.abp00a AS c11, t.abp00b AS c12,
               t.abp00c AS c13, t.abp00d AS c14, t.abp00e AS c15, t.abp00f AS c16,
               t.abp00g AS c17, t.abp00h AS c18, t.abp00i AS c19, t.abp00j AS c20,
               t.abp00k AS c21, t.abp00l AS c22, t.abp00m AS c23, t.abp00n AS c24,
               t.abp00o AS c25, t.abp00p AS c26, t.abp00q AS c27, t.abp00r AS c28,
               t.abp00s AS c29, t.abp00t AS c30, t.abp00u AS c31, t.abp00v AS c32,
               t.abp00w AS c33, NULL AS c34, t.abp00x AS c35, t.abp010 AS c36,
               t.abp011 AS c37, t.abp012 AS c38
               FROM tc9w t
               WHERE t.atc9w1='1' AND t.aae002=?::numeric AND t.aaa030=?::numeric
               ORDER BY t.atc9w0""",
            aae002.toBigDecimal(), aaa030)
        audit.log(aae011, "export:a-xcb", "aae002=$aae002 aaa030=$aaa030",
            mapOf("count" to rows.size))
        val wb = javaClass.getResourceAsStream("/expfile/tdca_export_xcb.xls")!!.use { ins ->
            org.apache.poi.ss.usermodel.WorkbookFactory.create(ins) }
        val sheet = wb.getSheetAt(0)
        rows.forEachIndexed { i, row ->
            val dr = sheet.createRow(i + 1)   // 覆行重建(旧 IOUtilTxt :1583 createRow(i+1) 同·行0 表头保留)
            for (j in 0 until 39) {
                val v = row.values.toList()[j]
                dr.createCell(j).setCellValue(if (v == null) "" else v.toString())
            }
        }
        val baos = java.io.ByteArrayOutputStream()
        wb.write(baos); wb.close()
        sendFile(response, "社保新参保报盘.xls", "application/vnd.ms-excel", baos.toByteArray())
    }

    // ═══ 单313 池④波4 弹窗域族六行(旧源亲读 work/ddcp313/313_kanA_dialog_family.md) ═══
    // 服务端等价重建(HQL checkIsHave 直拼不搬=注入面; 循 852 /tddb-confirm-gate 先例族)。
    // 门谓词列值语义(2026-12-10 psql 实拍): aa94.aaa946/947·aa98.aaa987/988·aa99.aaa996/997
    // =yyyyMM 数字形(202701); aa95.aaa951=日数形(1-31); 旧 HQL 字符串插值=Oracle 隐式
    // TO_NUMBER 同语义→PG 端绑 toBigDecimal。

    /** 区域选择数据源(tdgc/tdgb 弹窗 aaa100 属地·旧 lemis_tree_region1 TreeConfig.xml :66-:84
     *  实文: FROM V_AA12 WHERE isvalid='true' AND (id LIKE %kw% OR label LIKE %kw%) AND
     *  id<>000000000000 AND id<>$$$$$$$$$$$$ ORDER BY pxh, pagenum=30; tdgb 省根
     *  220000000000→prefix=22 同构; 排除值参数化防 raw $ 模板符)。 */
    @GetMapping("/region-options")
    fun regionOptions(@RequestParam kw: String, @RequestParam(required = false) prefix: String?): List<Map<String, Any?>> {
        val args = mutableListOf<Any?>("%$kw%", "%$kw%", "000000000000", "\$\$\$\$\$\$\$\$\$\$\$\$")
        var sql = "SELECT id, label FROM v_aa12 WHERE isvalid='true' AND (id LIKE ? OR label LIKE ?)" +
            " AND id <> ? AND id <> ?"
        if (!prefix.isNullOrBlank()) { sql += " AND id LIKE ?"; args.add("$prefix%") }
        sql += " ORDER BY pxh LIMIT 30"
        return jdbcTemplate.queryForList(sql, *args.toTypedArray())
    }

    /** tdgc 弹窗重名门(旧 tdgc_dialog_addmodify.js doSave :30-:38 checkIsHave HQL 等价):
     *  aaa950 有=修改支排自身("...aaa100 = 'X' and aaa950<>N"); 无=新增支("...where aaa100 = 'X'")。
     *  aaa101 文案插值前端取行值/下拉 label(旧同源)。 */
    @GetMapping("/tdgc-dialog-gate")
    fun tdgcDialogGate(@RequestParam aaa100: String,
                       @RequestParam(required = false) aaa950: Long?): Map<String, Any?> {
        val n = if (aaa950 != null)
            jdbcTemplate.queryForObject("SELECT count(1) FROM aa95 WHERE aaa100=? AND aaa950<>?",
                Long::class.java, aaa100, aaa950) ?: 0L
        else
            jdbcTemplate.queryForObject("SELECT count(1) FROM aa95 WHERE aaa100=?",
                Long::class.java, aaa100) ?: 0L
        return mapOf("hit" to (n > 0))
    }

    /** tdgb 弹窗交叉门(旧 tdgb_dialog_addmodify.js doSave :64-:78 checkIsHave HQL 逐段等价):
     *  ( aaa946<=S and aaa947>=S or aaa946<=E and aaa947>=E or aaa946>S and aaa947<E )
     *  +修改支排自身 and aaa940<>N; AAA941 码名=getAa10("AAA941",..) 等价(aa10 AAA941 类别)。 */
    @GetMapping("/tdgb-dialog-gate")
    fun tdgbDialogGate(@RequestParam aaa941: String, @RequestParam aaa100: String,
                       @RequestParam aaa946: String, @RequestParam aaa947: String,
                       @RequestParam(required = false) aaa940: Long?): Map<String, Any?> {
        val s = aaa946.toBigDecimal(); val e = aaa947.toBigDecimal()
        var sql = "SELECT count(1) FROM aa94 WHERE aaa941=? AND aaa100=? AND " +
            "(aaa946<=? AND aaa947>=? OR aaa946<=? AND aaa947>=? OR aaa946>? AND aaa947<?)"
        val args = mutableListOf<Any?>(aaa941, aaa100, s, s, e, e, s, e)
        if (aaa940 != null) { sql += " AND aaa940<>?"; args.add(aaa940) }
        val n = jdbcTemplate.queryForObject(sql, Long::class.java, *args.toTypedArray()) ?: 0L
        val nm = jdbcTemplate.queryForObject(
            "SELECT aaa103 FROM aa10 WHERE aaa100='AAA941' AND aaa102=? LIMIT 1",
            String::class.java, aaa941)
        return mapOf("hit" to (n > 0), "aaa941Name" to nm)
    }

    /** tdgg 弹窗交叉门(旧 tdgg_dialog_addmod.js doSave :49-:59 HQL 逐段等价):
     *  aaa981='X' and ( aaa987<=S and aaa988>=S or aaa987<=E and aaa988>=E or aaa987>S and aaa988<E )
     *  +修改支 and id<>N; 类别文案插值=jsid_aaa981.getText() 前端行值(codelist 既有 codes() 通道)。 */
    @GetMapping("/tdgg-dialog-gate")
    fun tdggDialogGate(@RequestParam aaa981: String, @RequestParam aaa987: String,
                       @RequestParam aaa988: String,
                       @RequestParam(required = false) id: Long?): Map<String, Any?> {
        val s = aaa987.toBigDecimal(); val e = aaa988.toBigDecimal()
        var sql = "SELECT count(1) FROM aa98 WHERE aaa981=? AND " +
            "(aaa987<=? AND aaa988>=? OR aaa987<=? AND aaa988>=? OR aaa987>? AND aaa988<?)"
        val args = mutableListOf<Any?>(aaa981, s, s, e, e, s, e)
        if (id != null) { sql += " AND id<>?"; args.add(id) }
        val n = jdbcTemplate.queryForObject(sql, Long::class.java, *args.toTypedArray()) ?: 0L
        return mapOf("hit" to (n > 0))
    }

    /** tdgh 弹窗交叉门(旧 tdgh_dialog.js doSave :16-:26 HQL 等价·忠实旧新增支无 aaa991 维度
     *  限定无排自身/修改支排自身 aaa990<>N; 旧新增支无外括号 AND 优先级恰等价=统一括号形
     *  语义等价如实申报): ( aaa996<=S and aaa997>=S or aaa996<=E and aaa997>=E or
     *  aaa996>S and aaa997<E )。 */
    @GetMapping("/tdgh-dialog-gate")
    fun tdghDialogGate(@RequestParam aaa996: String, @RequestParam aaa997: String,
                       @RequestParam(required = false) aaa990: Long?): Map<String, Any?> {
        val s = aaa996.toBigDecimal(); val e = aaa997.toBigDecimal()
        var sql = "SELECT count(1) FROM aa99 WHERE " +
            "(aaa996<=? AND aaa997>=? OR aaa996<=? AND aaa997>=? OR aaa996>? AND aaa997<?)"
        val args = mutableListOf<Any?>(s, s, e, e, s, e)
        if (aaa990 != null) { sql += " AND aaa990<>?"; args.add(aaa990) }
        val n = jdbcTemplate.queryForObject(sql, Long::class.java, *args.toTypedArray()) ?: 0L
        return mapOf("hit" to (n > 0))
    }

    /** 提醒事项管理 8 钻取窗(单333 T1·I001 P3): 旧 tdna_dialog_TB90/TB901/TC90/TB93.js
     *  initPage con 逐字 PG 化服务端拼 SQL——达龄 flag3/4/5 OR 嵌套((aac004='1' and 男阈值)
     *  or (aac004='2' and 女阈值))不可平铺 __fx 表达=通路形变申报(律⑬); v_ab01_tb90_1 视图
     *  PG 侧缺席(pg_views 实拍, 禁 DDL)→tb901 腿 inline ab01⋈tb90 同形 join(视图列源实拍:
     *  aab004/atb904/atb906/atb907=t.*·aaz011=a.bae011)。非 leader 支恒 aaz011=? 绑参(旧 JS
     *  getUserInfo 拼串→绑参同语义防注入); isleader 参数=前端 userStore 透传(旧 isLeader()
     *  客户端分支同位)。旧锚逐字: TB90.js initPage ` aae100='1'  and atb907<trunc(last_day
     *  (sysdate)+1)`(flag:'9' 入参 TB90.js 不消费=立档在册); TB901.js 同形
     *  `last_day(add_months(sysdate,1))+1`=+2月首日——与旧 proc 计数窗 atj016b
     *  `ADD_MONTHS(SYSDATE,3)`=+4月首日(work/reader_corpus.txt:1900 实文)旧侧自身不一致,
     *  新侧两处各忠实其源(proc=后端 m4 已 R285 golden·钻取=本端点); TC90.js flag='1'
     *  `atb90r='3'  and atc90d<trunc(last_day(sysdate)+1)` / flag='2'
     *  `last_day(add_months(sysdate,3))+1`=+4月首日(与旧计数 atj016c 同式=一致·「下月」
     *  标签与窗宽错位=旧侧形态照搬); flag='3'/'4'/'5' 达龄 `atb90r='3' and aae00p in('1','5')
     *  and (instr(aac008,'80')=0 or aac008 is null) and ((aac004='1' and (trunc(d)-aac006)/365
     *  >=aaa994) or (aac004='2' and …>=aaa993))` — aaa994/aaa993 服务端读 AA99 aaa991='2'
     *  (旧 JS 顶层 getValueByHql 同源·缺行→阈值 null→恒假=空行集同态); leader 分支尾多 `)`
     *  括号不平衡 bug(TB90.js flag3/4/5 else 支 `…aaa993+)))`)=立档⑥⑤已裁不搬=修复面如实记;
     *  instr→position 同语义; Oracle date 减 date=天数→PG ::date 相减同义; /365 Oracle 数除
     *  →PG /365.0(旧 proc 计数支同形已 R285 核)。TB93.js flag='1' `atb96z='1'`(else 支
     *  flag='9' TJ017 子查=死路径 viewAtj0168 专用不搬=立档⑥①)。排序 `atc900 desc`(TC90.js
     *  setOrder verbatim·tb90/tb93 旧无 setOrder→主键 asc 自裁量备案)。列集=各弹窗 jsp 网格
     *  cell 实文(TB90/TB901 header 4 列; TC90 fixed aac002/aac003+header 18 命名列·尾空 cell
     *  省略; TB93 6 列), 日期列 to_char YYYY-MM-DD=承载形变(旧 unieap 网格显示形制)。
     *  读面零写。 */
    @GetMapping("/tdna-drill")
    fun tdnaDrill(@RequestParam kind: String, @RequestParam aae011: String,
                  @RequestParam(required = false) isleader: String?): List<Map<String, Any?>> {
        val per = if (isleader == "1") "" else " AND aaz011=?"
        val perArg = if (isleader == "1") arrayOf<Any?>() else arrayOf<Any?>(aae011)
        // 下月首/次月首/+4月首(旧 trunc(last_day(sysdate+N1))+1 与 last_day(add_months(sysdate,N))+1 两形同值)
        fun firstOf(offset: Long): String =
            java.time.YearMonth.now().plusMonths(offset).atDay(1).toString()
        return when (kind) {
            "tb90" -> jdbcTemplate.queryForList(
                // 341 批·340 裁②: tb90 钻取窗补 bae_void='0'(v_ab01_tb90 不暴露该列→IN 子查询经基表;
                // tc901-905 走 v_tc90/tb93 走 v_ab01_tb96=无 tb90 ghost 通路零动)
                """SELECT aab004, atb904, to_char(atb906,'YYYY-MM-DD') AS atb906,
                    to_char(atb907,'YYYY-MM-DD') AS atb907 FROM v_ab01_tb90
                   WHERE aae100='1' AND atb907 < ?::date AND atb900 IN (SELECT atb900 FROM tb90 WHERE bae_void='0')$per ORDER BY atb900""",
                *arrayOf<Any?>(firstOf(1), *perArg))
            "tb901" -> {
                val per1 = if (isleader == "1") "" else " AND a.bae011=?" // leader 无 aaz011 支同构
                val args1 = if (isleader == "1") arrayOf<Any?>(firstOf(2))
                            else arrayOf<Any?>(firstOf(2), aae011)
                jdbcTemplate.queryForList(
                    """SELECT t.aab004, t.atb904, to_char(t.atb906,'YYYY-MM-DD') AS atb906,
                        to_char(t.atb907,'YYYY-MM-DD') AS atb907 FROM ab01 a, tb90 t
                       WHERE a.aab001=t.aab001 AND t.aae100='1' AND t.atb907 < ?::date AND t.bae_void='0'$per1
                       ORDER BY t.atb900""", *args1) // v_ab01_tb90_1 缺→inline 同形 join(aaz011=a.bae011 实拍)·341 批裁②补 t.bae_void='0'
            }
            "tc901", "tc902", "tc903", "tc904", "tc905" -> {
                val cols = """aac002, aac003, aac004, to_char(aac006,'YYYY-MM-DD') AS aac006,
                    atc90x, atb90r, atc90a, to_char(atc90b,'YYYY-MM-DD') AS atc90b,
                    to_char(atc90c,'YYYY-MM-DD') AS atc90c, to_char(atc90d,'YYYY-MM-DD') AS atc90d,
                    atc90p, aaa101, aaa203, atc90pa, aaa111, aaa603, atc90w, aaa121, aaa503, aae00b"""
                val con: String; val args: Array<Any?>
                if (kind == "tc901" || kind == "tc902") {
                    con = "atb90r='3' AND atc90d < ?::date$per"
                    args = arrayOf<Any?>(firstOf(if (kind == "tc901") 1 else 4), *perArg)
                } else {
                    val aa99 = jdbcTemplate.queryForList(
                        "SELECT aaa993, aaa994 FROM aa99 WHERE aaa991='2' LIMIT 1")
                    if (aa99.isEmpty()) return emptyList() // 旧 getValueByHql null→阈值恒假=空集同态
                    val m = aa99[0]; val man = m["aaa994"]; val woman = m["aaa993"]
                    val base = when (kind) { // 旧 trunc(add_months(sysdate,N))=N 月同日
                        "tc903" -> java.time.LocalDate.now().toString()
                        "tc904" -> java.time.LocalDate.now().plusMonths(3).toString()
                        else -> java.time.LocalDate.now().plusMonths(6).toString()
                    }
                    con = """atb90r='3' AND aae00p IN ('1','5')
                        AND (position('80' in aac008)=0 OR aac008 IS NULL)
                        AND ((aac004='1' AND (?::date - aac006::date)::numeric/365.0 >= ?)
                          OR (aac004='2' AND (?::date - aac006::date)::numeric/365.0 >= ?))$per"""
                    args = arrayOf<Any?>(base, man, base, woman, *perArg)
                }
                jdbcTemplate.queryForList(
                    "SELECT $cols FROM v_tc90 WHERE $con ORDER BY atc900 DESC", *args)
            }
            "tb93" -> jdbcTemplate.queryForList(
                """SELECT atb931, aae002, atc937, atb961, atb962, atb96z, atb930
                    FROM v_ab01_tb96 WHERE atb96z='1'$per ORDER BY atb960""", *perArg)
            else -> emptyList()
        }
    }

    /** tdbc mod1 前置门(旧 tdbc_cont.js doModify1 :137-:140): TB91 atb911='25' atb912='2'
     *  atb900=? 有→"该派遣员工存在未审核的基本信息变更申请,请先处理再进行变更!"。 */
    @GetMapping("/tdbc-mod1-gate")
    fun tdbcMod1Gate(@RequestParam atc900: String): Map<String, Any?> {
        // tb91.atb900=varchar 列(psycopg 实拍): 绑 String 防 varchar=bigint 型错(probe313 前检实弹 500 课)
        val n = jdbcTemplate.queryForObject(
            "SELECT count(1) FROM tb91 WHERE atb911='25' AND atb912='2' AND atb900=?",
            Long::class.java, atc900) ?: 0L
        return mapOf("hit" to (n > 0))
    }

    /** tdbc htbg 前置双门(旧 tdbc_cont.js doModifySh :35-:41): TB91 atb911='21' atb912='2'
     *  →"…未审核的合同信息变更申请…"; atb911='21' atb912='4' →"…未处理的审核不通过信息…"。 */
    @GetMapping("/tdbc-htbg-gate")
    fun tdbcHtbgGate(@RequestParam atc900: String): Map<String, Any?> {
        // tb91.atb900=varchar 列: 绑 String 同上
        val n1 = jdbcTemplate.queryForObject(
            "SELECT count(1) FROM tb91 WHERE atb911='21' AND atb912='2' AND atb900=?",
            Long::class.java, atc900) ?: 0L
        val n2 = jdbcTemplate.queryForObject(
            "SELECT count(1) FROM tb91 WHERE atb911='21' AND atb912='4' AND atb900=?",
            Long::class.java, atc900) ?: 0L
        return mapOf("hit1" to (n1 > 0), "hit2" to (n2 > 0))
    }

    /** 身份证解析(旧 tdbc_dialog_mod1.js doCheckAac002 :67-:126 PKG_基本信息.PRC_PARSE_AAC002
     *  等价·getProcedure 通道新端无→服务端复用 TdcImpHzCases.parseAac002 GB11643 实现同形
     *  [appcode 1/-1/-2/-3/-4·性别·出生日期·18 位]; 旧 para "$" 四段→JSON 四键形变如实申报)。
     *  重名门(旧 :95-:103 select aac003 from AC01 where aac002=X)并入回参 dupName。 */
    @GetMapping("/parse-aac002")
    fun parseAac002(@RequestParam aac002: String, @RequestParam aae011: String): Map<String, Any?> {
        val r = tdcImpHzCases.parseAac002(aac002)
        val appCode = (r[0] as? Number)?.toInt() ?: -1
        // 无重名行 firstOrNull 防 EmptyResultDataAccessException 500(probe313 run1 G7a 实弹逮住:
        // queryForObject 零行即抛=合法假 ID 无重名支恒 500·前端 alert「身份证号码不符合规则」误示)
        val dup: String? = if (appCode == 1) jdbcTemplate.queryForList(
            "SELECT aac003 FROM ac01 WHERE aac002=? LIMIT 1", String::class.java, r[3]).firstOrNull() else null
        audit.log(aae011, "parse-aac002", "appCode=$appCode",
            mapOf("appCode" to appCode, "dup" to (dup != null)))
        return mapOf("appCode" to appCode, "aac004" to r[1], "aac006" to r[2],
            "aac002" to r[3], "dupName" to dup)
    }

    /** tdbc mod1 保存(旧 doSave :18-:47 双保存互链服务端单事务等价·链形变如实申报):
     *  旧=TC92 addRow 16 字段(atb911='25' atb912='1')+TB91 addRow(atb911='25' atb912='1')
     *  →atb910=0/atb912='2'→saveWithOther×2(pk 回填 TC92.atb910=TB91 pk·TB91.atb91z=TC92 pk);
     *  新=一事务双 insert 发号互填(终态等价)。aab00e/atb931=旧 initPage V_TC90_ZB
     *  getValueByHql 前端取→服务端自取(承载形变)。写面 audit 留痕。 */
    @PostMapping("/tdbc-mod1-save")
    @Transactional
    fun tdbcMod1Save(@RequestBody body: Map<String, Any?>): Map<String, Any?> {
        val tc92 = (body["tc92"] as? Map<*, *>) ?: throw WbReject("缺少 tc92")
        val aae011 = body["aae011"]?.toString() ?: "unknown"
        val zb = jdbcTemplate.queryForList(
            "SELECT aab00e, atb931 FROM v_tc90_zb WHERE atc900=?",
            (tc92["atc900"] as? Number)?.toLong() ?: (tc92["atc900"]?.toString()?.toLongOrNull()
                ?: throw WbReject("atc900 必填"))).firstOrNull() ?: throw WbReject("TC90 行不存在")
        val atb910 = nextval("seq_tb91_atb910")
        val atc920 = nextval("seq_tc92_atc920")
        // 空串→null(旧 setItemValue(null) 同语义·防 timestamp/numeric 列空串绑定错)
        val s = { k: String -> tc92[k]?.toString()?.takeIf { it.isNotBlank() } }
        jdbcTemplate.update(
            "INSERT INTO tb91(atb910, atb911, atb912, atb913, atb91z, atb900, aab00e, atb931," +
                " aae019, aae020, aae036) VALUES (?,?,?,?,?,?,?,?,?,?,now())",
            atb910, "25", "2", s("atb913"), atc920,
            ((tc92["atc900"] as? Number)?.toLong() ?: tc92["atc900"]?.toString()?.toLongOrNull())?.toString(),
            zb["aab00e"], zb["atb931"], s("aae019"), s("aae020"))
        // atc921/aac006/aac006_ 为 timestamp 列: 字符串绑参须显式 ::timestamp(单313 probe313 W 腿实证定形)。
        // ⭐tc92 无 atb912 列(information_schema 实拍·旧 addRow 16 字段形里 atb912 系 form 字段不持久化
        // =旧 ds 元数据同不持久·probe313 run2 W5 实弹 500 逮住); tb91.atb912 固定 '2'(待审核·前置门
        // atb912='2' 判据·run2 前稿 s("atb912")?:'2' 被 payload '1' 顶掉=G5b 假阴一并根修)。
        jdbcTemplate.update(
            "INSERT INTO tc92(atc920, atc900, aac001, atc921, aac002, aac002_, aac003, aac003_," +
                " aac004, aac004_, aac006, aac006_, atb911, atb910, aae019, aae020, aae036)" +
                " VALUES (?,?,?,?::timestamp,?,?,?,?,?,?,?::timestamp,?::timestamp,?,?, ?,?,now())",
            atc920, (tc92["atc900"] as? Number)?.toLong() ?: tc92["atc900"]?.toString()?.toLongOrNull(),
            (tc92["aac001"] as? Number)?.toLong() ?: tc92["aac001"]?.toString()?.toLongOrNull(),
            s("atc921"), s("aac002"), s("aac002_"), s("aac003"), s("aac003_"),
            s("aac004"), s("aac004_"), s("aac006"), s("aac006_"),
            "25", atb910, s("aae019"), s("aae020"))
        audit.log(aae011, "tdbc-mod1-save", "atc900=${s("atc900")} atb910=$atb910 atc920=$atc920",
            mapOf("atb910" to atb910, "atc920" to atc920))
        return mapOf("atb910" to atb910, "atc920" to atc920)
    }

    /** tdbc htbg 保存(旧 doSave :31-:56 双保存互链服务端单事务等价·atb911='21' 支):
     *  字段白名单 ~60 双轨族循环绑定(列名须 ^[a-z0-9_]+$ 防注入·值原样); confirm 门在前端
     *  (旧 MessageBox.confirm 文案前端 verbatim)。 */
    @PostMapping("/tdbc-htbg-save")
    @Transactional
    fun tdbcHtbgSave(@RequestBody body: Map<String, Any?>): Map<String, Any?> {
        val tc92 = (body["tc92"] as? Map<*, *>) ?: throw WbReject("缺少 tc92")
        val aae011 = body["aae011"]?.toString() ?: "unknown"
        val atc900 = (tc92["atc900"] as? Number)?.toLong() ?: tc92["atc900"]?.toString()?.toLongOrNull()
            ?: throw WbReject("atc900 必填")
        val zb = jdbcTemplate.queryForList(
            "SELECT aab00e, atb931 FROM v_tc90_zb WHERE atc900=?", atc900).firstOrNull()
            ?: throw WbReject("TC90 行不存在")
        val atb910 = nextval("seq_tb91_atb910")
        val atc920 = nextval("seq_tc92_atc920")
        // 空串→null(旧 setItemValue(null) 同语义·防 timestamp/numeric 列空串绑定错)
        val s = { k: String -> tc92[k]?.toString()?.takeIf { it.isNotBlank() } }
        jdbcTemplate.update(
            "INSERT INTO tb91(atb910, atb911, atb912, atb913, atb91z, atb900, aab00e, atb931," +
                " aae019, aae020, aae036) VALUES (?,?,?,?,?,?,?,?,?,?,now())",
            atb910, "21", "2", s("atb913"), atc920, atc900.toString(), zb["aab00e"], zb["atb931"],
            s("aae019"), s("aae020"))
        // 双轨白名单(旧 initPage :476-:744 setItemValue X/X_ 成对族逐一·TC92 列名实拍核对)
        val cols = mutableListOf("atc920" to atc920.toString(), "atc900" to atc900.toString(),
            "aac001" to tc92["aac001"]?.toString()?.takeIf { it.isNotBlank() },
            "atc921" to s("atc921"), "atb910" to atb910.toString(),
            "atb911" to "21", "aae019" to s("aae019"),   // tc92 无 atb912 列(同 mod1 支注·run2 500 课)
            "aae020" to s("aae020"))
        val dual = listOf("atc909", "atc90a", "atc90b", "atc90c", "atc90d", "atc90g", "atc90h",
            "aaa001", "aaa002", "aaa003", "aaa004", "aaa005", "aaa100", "aaa101", "aaa110",
            "aaa111", "aaa120", "aaa121", "aaa130", "aaa131", "aaa201", "aaa202", "aaa203",
            "aaa208", "aaa301", "aaa302", "aaa303", "aaa304", "aaa305", "aaa306", "aaa401",
            "aaa402", "aaa403", "aaa404", "aaa405", "aaa406", "aaa407", "aaa501", "aaa502",
            "aaa503", "aaa508", "aaa601", "aaa602", "aaa603", "aaa608", "aaa901", "aaa902",
            "aaa903", "aaa908", "aac002", "aac003", "aac004", "aac005", "aac006", "aac012",
            "atc904", "atc905", "atc90u", "atc90p", "atc90pa", "atc90pb", "atc90w", "atc90ah",
            "atc90aj", "atc90ak", "atc90al", "atc90am", "atc90an", "atb90a", "atb90b", "atb90s",
            "atb90c", "atb90ad", "bbb001", "bbb002", "aae005", "aae006", "aae00p", "aae00b",
            "aab004_1", "aaa803", "atc90av", "atc90r")
        for (c in dual) { cols.add(c to s(c)); cols.add("${c}_" to (s("${c}_") ?: s(c))) }
        val names = cols.map { it.first }
        names.forEach { n -> require(Regex("^[a-z0-9_]+$").matches(n)) { "非法列名 $n" } }
        // 类型感知绑定(单313): tc92 双轨族含 numeric(32)/timestamp(8) 列, 字符串绑参须显式 ::cast
        // (information_schema 运行时取型·类型映射齐全防 varchar 外列绑参错)
        val colTypes = jdbcTemplate.queryForList(
            "SELECT column_name, data_type FROM information_schema.columns WHERE table_name='tc92'")
            .associate { it["column_name"].toString() to it["data_type"].toString() }
        val phs = names.joinToString(",") { c -> when (colTypes[c]) {
            "timestamp without time zone", "timestamp with time zone" -> "?::timestamp"
            "date" -> "?::date"
            "numeric" -> "?::numeric"
            "bigint" -> "?::bigint"
            "integer", "smallint" -> "?::int"
            "boolean" -> "?::boolean"
            else -> "?"
        } }
        jdbcTemplate.update("INSERT INTO tc92(${names.joinToString(",")}) VALUES ($phs)",
            *cols.map { it.second }.toTypedArray())
        audit.log(aae011, "tdbc-htbg-save", "atc900=$atc900 atb910=$atb910 atc920=$atc920",
            mapOf("atb910" to atb910, "atc920" to atc920))
        return mapOf("atb910" to atb910, "atc920" to atc920)
    }
}
