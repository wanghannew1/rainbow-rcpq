package com.jlrc.rcpq.service.td

import com.jlrc.rcpq.service.proc.ProcHandler
import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.stereotype.Component
import org.springframework.transaction.annotation.Transactional
import org.springframework.transaction.interceptor.TransactionAspectSupport

/**
 * PKG_RCPQ.PRC_COMFIRM_SH 批量审核中枢(桥单 20261130-057, B6-1, 源=测试场 user_source
 * L4851-5443, VALID 编译体逐字节=备份库 audit dump; PKG_人才派遣 L902-975/L1438-1523;
 * PKG_RCPQ L1612-1815)。ATB911 分派 17 支: 11 新签协议/12 续签协议/13 变更协议/14 终止协议/
 * 20 新增员工/21 员工变更/22 员工续签/24 调转二级单位/25 基本信息变更/26 调转结算单元/
 * 31,32,52,35,41,42→PRC_YDSH(实体=TB91 查+盖章, 业务块源内全注释)/51→PRC_TFSH。
 *
 * 忠实点(逐条对应源):
 * - 三 AA01 参数查(DBPT/KNPT/SYBX)与经办人身份查(SYS_ORG_USER_UNIT)结果未用, 查无即
 *   ORA-01403 → 主 OTHERS 面 '生成费用清单出错…(TB91主键…)';
 * - 尾链盖章在每令牌后无条件执行: ATB912 恒 '3'(PRM_ATB912 全程死参, 各分支对子过程也
 *   恒传 '3')、AAE013 置 NULL、BAE011/017/019/022/020 五件、BAE036=SYSDATE;
 * - 无 ELSE 支: 未匹配 ATB911(含任务书所称 '911')逐支穿透=仅尾链盖章(055 勘误: 源无 '911');
 * - '14' 源 bug 保留: WHERE ATB910=R_TB91.ATB91Z(TB90 上按审核表主键列过滤);
 * - '51' 传 PRM_ATB91Z=R_TC9E.ATC9E0 而 R_TC9E 全程未赋值(源 L563 已注释)=恒 NULL →
 *   TFSH 的 TC9E 查恒无行 → '退费审核失败…ORA-01403…';
 * - P_APCODE/P_ERRMSG 为共享变量语义: 子过程入口置 1, 失败置 -1 后主流程继续 → 末次写定
 *   终值('51' 在前、后随成功令牌时 -1 被吞);
 * - '20' 跨年门: ATC90R='2' 且 (跨年组×ATC90P/W/PA IS NULL) 且 TC08 无对应 AAE000 记录 →
 *   -1 '【单位】下【姓名】存在跨年补缴…' 且 RETURN(整过程终止, 尾链也不执行);
 * - AC01 回链 11 列含 CAB299←TC90.AAB299、CAB305←TC90.BAB305(跨表异名列)。
 *
 * 事务面: 旧端 ProcedureDAOUtil 对 appCode<1 连带回滚 — 新侧终态 ap<1 时
 * setRollbackOnly() + 返回 {appCode:-1} 净效等价(网关 JSON 形状不变)。
 * PG 毒化事务(铁律4): 子过程非预期 SQL 异常不 catch-续写, 归并到主 OTHERS 消息
 * (子过程各自 OTHERS 文案面仅在 Oracle 语句级回滚下可延续, 净效同为 -1+回滚)。
 * NDF 类可预判路径一律预探测(firstOrNull), 不以异常驱动。
 */
@Component
class TdbfAuditCoreCases(private val jdbcTemplate: JdbcTemplate) : ProcHandler {

    override fun procName() = "PKG_RCPQ.PRC_COMFIRM_SH"

    /** 主 OTHERS 载体(消息已按 '生成费用清单出错…' 拼好) */
    private class ShException(val msg: String) : RuntimeException(msg)

    /** P_APCODE/P_ERRMSG 共享变量(子过程入口置 1, 失败置 -1, 末次写定终值) */
    private class Ctx { var ap = 1; var em: String? = null }

    private fun others(errText: String, tb910: String?): String =
        "生成费用清单出错，错误信息：$errText，(TB91主键${tb910 ?: ""})请将错误信息发给维护工程师"

    /** 事务注解须在网关经代理调用的入口方法上(自调用不走代理, 类内转发不生效) */
    @Transactional
    override fun handle(params: Map<String, Any?>): Map<String, Any?> = comfirmSh(
        params["atb910"]?.toString(), params["atb912"]?.toString(),
        params["aae011"]?.toString(), params["aae017"]?.toString(),
        params["aae019"]?.toString(), params["aae020"]?.toString(),
        params["aae022"]?.toString())

    /** 终态: ap<1 → 旧端 caller-rollback 净效(整个调用批不落库) */
    private fun finish(ctx: Ctx): Map<String, Any?> {
        if (ctx.ap < 1) TransactionAspectSupport.currentTransactionStatus().setRollbackOnly()
        return mapOf("appCode" to ctx.ap, "errMsg" to ctx.em)
    }

    /** 单行查(查无=ORA-01403 面) */
    private fun row1(sql: String, cur: String?, vararg args: Any?): Map<String, Any?> =
        jdbcTemplate.queryForList(sql, *args).firstOrNull()
            ?: throw ShException(others("ORA-01403: 未找到任何数据", cur))

    @Transactional
    fun comfirmSh(
        atb910: String?, atb912: String?, aae011: String?, aae017: String?,
        aae019: String?, aae020: String?, aae022: String?,
    ): Map<String, Any?> {
        val ctx = Ctx()
        var cur: String? = null // 当前令牌(主 OTHERS 消息用; NDF 时保持 null=源 R_TB91 置 NULL 面)
        try {
            // 序言: 三参数查 + 经办人身份查(结果未用, 查无即 ORA-01403→OTHERS, R_TB91 尚 NULL)
            row1("SELECT aaa005 FROM aa01 WHERE aaa001='DBPT'", null)
            row1("SELECT aaa005 FROM aa01 WHERE aaa001='KNPT'", null)
            row1("SELECT aaa005 FROM aa01 WHERE aaa001='SYBX'", null)
            row1("SELECT aae011 FROM sys_org_user_unit WHERE aae011=?", null, aae011)
            // PRM_ATB910 按 ',' 切分(源 REGEXP_SUBSTR '[^,]+'=空段丢弃; NULL/空=零令牌→apcode 1)
            val tokens = atb910?.split(',')?.map { it.trim() }?.filter { it.isNotEmpty() } ?: emptyList()
            for (t in tokens) {
                cur = t
                val b91 = row1("SELECT * FROM tb91 WHERE atb910=?::numeric", null, t) // 查无时源 R_TB91=NULL→消息键空
                val atb91z = b91["atb91z"]          // numeric(业务表主键)
                val atb900 = b91["atb900"]?.toString() // varchar(协议键或 'x;y' 对)
                when (b91["atb911"]?.toString()) {
                    "11" -> // 新签协议审核
                        jdbcTemplate.update("UPDATE tb90 SET atb90r='3', aae100='1' WHERE atb900=?::numeric", atb91z?.toString())

                    "12" -> // 续签协议审核 → PKG_人才派遣.PRC_协议续签审核
                        xuqianSh(ctx, b91["atb910"], atb91z, "3", null, aae011, aae017, aae019, aae020, aae022)

                    "13" -> { // 变更协议审核: TB92 → TB90 同步(源注释列弃置)
                        val b92 = row1("SELECT * FROM tb92 WHERE atb920=?::numeric", t, atb91z?.toString())
                        jdbcTemplate.update(
                            """UPDATE tb90 SET aab004=?, atb90y=?, atb90aa=?, atb90ab=?, atb905=?,
                               atb906=?, atb907=?, atb90a=?, atb90b=?, atb90z=?, atb90r='3'
                               WHERE atb900=?::numeric""",
                            b92["aab004_"], b92["atb90y_"], b92["atb90aa_"], b92["atb90ab_"],
                            b92["atb905_"], b92["atb906_"], b92["atb907_"], b92["atb90a_"],
                            b92["atb90b_"], b92["atb90z_"], b92["atb900"])
                    }

                    "14" -> // 终/中止协议审核 — 源 bug 忠实: WHERE ATB910=ATB91Z(TB90 无此过滤语义)
                        jdbcTemplate.update("UPDATE tb90 SET atb90r='5', aae100='0' WHERE atb910=?::numeric", atb91z?.toString())

                    "20" -> { // 新增员工审核
                        val c90 = row1("SELECT * FROM tc90 WHERE atc900=?::numeric", t, atb91z?.toString())
                        val y203 = c90["aaa203"]?.toString()?.take(4)
                        val y503 = c90["aaa503"]?.toString()?.take(4)
                        val y603 = c90["aaa603"]?.toString()?.take(4)
                        val y002 = c90["aae002"]?.toString()?.take(4)
                        val ne = { a: String?, b: String? -> a != null && b != null && a != b } // Oracle NULL<>x=假
                        val gate = (ne(y203, y002) && c90["atc90p"] == null) ||
                            (ne(y503, y002) && c90["atc90w"] == null) ||
                            (ne(y603, y002) && c90["atc90pa"] == null)
                        if (gate && c90["atc90r"]?.toString() == "2") {
                            val cnt = jdbcTemplate.queryForObject(
                                """SELECT COUNT(1) FROM tc08 WHERE (aae000::text=? OR aae000::text=? OR aae000::text=?)
                                   AND atc900=?::numeric""",
                                Int::class.java, y203, y503, y603, c90["atc900"])!!
                            if (cnt == 0) {
                                ctx.ap = -1
                                ctx.em = "【${c90["aab004"]}】下【${c90["aac003"]}】存在跨年补缴，需要业务员先办理跨年补缴基数确认"
                                return finish(ctx) // RETURN: 整过程终止, 本令牌尾链不执行
                            }
                        }
                        val aae00b = c90["aae00b"]
                        jdbcTemplate.update("UPDATE tc90 SET atb90r='3', aae00b=? WHERE atc900=?::numeric", aae00b, c90["atc900"])
                        jdbcTemplate.update("UPDATE tc90_list SET atb90r='3', aae00b=? WHERE atc900=?::numeric", aae00b, c90["atc900"])
                        // AC01 回链 11 列(含跨表异名 CAB299←AAB299/CAB305←BAB305)
                        jdbcTemplate.update(
                            """UPDATE ac01 SET aac005=?, aac009=?, aab001=?, id=?, aab004=?,
                               aab001_1=?, id_1=?, aab004_1=?, cab299=?, cab305=?, aae00b=? WHERE aac001=?""",
                            c90["aac005"], c90["aac009"], c90["aab001"], c90["id"], c90["aab004"],
                            c90["aab001_1"], c90["id_1"], c90["aab004_1"], c90["aab299"], c90["bab305"],
                            aae00b, c90["aac001"])
                    }

                    "21" -> { // 员工变更审核: TC92 → TC90(条件年月组) + TC90_LIST 最新行
                        val c92 = jdbcTemplate.queryForList("SELECT * FROM tc92 WHERE atc920=?::numeric", atb91z?.toString())
                            .firstOrNull()
                        if (c92 != null && c92["atc920"] != null) {
                            if (c92["bbb001"] == null && c92["bbb001_"] != null)
                                jdbcTemplate.update("UPDATE tc8g SET bbb001=? WHERE bbb001 IS NULL AND atc900=?::numeric",
                                    c92["bbb001_"], c92["atc900"])
                            // CASE 判的是 TC90 当前值(源未加表前缀); 全列覆写含 NULL(与页面直调只写非空键不同)
                            jdbcTemplate.update(
                                """UPDATE tc90 SET
                                   atc90g=?, atc90h=?, aaa001=?, aaa002=?, aaa005=?, aaa004=?, atc9v1=?,
                                   aaa100=?, aaa101=?, aaa110=?, aaa111=?, aaa120=?, aaa121=?, aaa130=?, aaa131=?,
                                   aaa301=?, aaa302=?, aaa304=?, aaa305=?, aaa306=?, aaa303=?,
                                   aaa407=?, aaa401=?, aaa402=?, aaa404=?, atb90s=?, atc904=?, aaa406=?,
                                   atc90r=?, atc90ad=?, bbb001=?, bbb002=?, atc90u=?, atc90b=?, atc90c=?, atc90d=?,
                                   aaa201=?,
                                   aaa203=(CASE WHEN atc90p IS NULL THEN ?::numeric ELSE ?::numeric END),
                                   aaa501=?,
                                   aaa503=(CASE WHEN atc90w IS NULL THEN ?::numeric ELSE ?::numeric END),
                                   aaa601=?,
                                   aaa603=(CASE WHEN atc90pa IS NULL THEN ?::numeric ELSE ?::numeric END),
                                   aaa901=?,
                                   aaa903=(CASE WHEN atc90b IS NULL THEN ?::numeric ELSE ?::numeric END),
                                   aac012=?, atc90ah=?, atc90aj=?, atc90ak=?, atc90al=?, atc90am=?, atc90an=?,
                                   atc905=?, atb90a=?, atb90b=?, aae005=?, aae006=?, atb90c=?, aae00p=?, aaa803=?,
                                   aab004_1=?, aae00b=?, atc90av=?, aaa202=?, aaa204=?, aaa502=?, aaa504=?,
                                   aaa602=?, aaa604=?, aaa902=?, aaa904=?,
                                   atc90p=?, aaa208=?, atc90pa=?, aaa608=?, atc90pb=?, aaa908=?, atc90w=?, aaa508=?
                                   WHERE atc900=?::numeric""",
                                c92["atc90g"], c92["atc90h_"], c92["aaa001_"], c92["aaa002_"], c92["aaa005_"],
                                c92["aaa004_"], c92["aaa004_"], c92["aaa100_"], c92["aaa101_"], c92["aaa110_"],
                                c92["aaa111_"], c92["aaa120_"], c92["aaa121_"], c92["aaa130_"], c92["aaa131_"],
                                c92["aaa301_"], c92["aaa302_"], c92["aaa304_"], c92["aaa305_"], c92["aaa306_"],
                                c92["aaa303_"], c92["aaa407_"], c92["aaa401_"], c92["aaa402_"], c92["aaa404_"],
                                c92["atb90s_"], c92["atc904_"], c92["aaa406_"], c92["atc90r_"], c92["atc90ad_"],
                                c92["bbb001_"], c92["bbb002_"], c92["atc90u_"], c92["atc90b_"], c92["atc90c_"],
                                c92["atc90d_"], c92["aaa201_"],
                                c92["aaa201_"], c92["aaa203_"], c92["aaa501_"], c92["aaa501_"], c92["aaa503_"],
                                c92["aaa601_"], c92["aaa601_"], c92["aaa603_"], c92["aaa901_"], c92["aaa901_"],
                                c92["aaa903_"], c92["aac012_"], c92["atc90ah_"], c92["atc90aj_"], c92["atc90ak_"],
                                c92["atc90al_"], c92["atc90am_"], c92["atc90an_"], c92["atc905_"], c92["atb90a_"],
                                c92["atb90b_"], c92["aae005_"], c92["aae006_"], c92["atb90c_"], c92["aae00p_"],
                                c92["aaa803_"], c92["aab004_1_"], c92["aae00b_"], c92["atc90av_"], c92["aaa202_"],
                                c92["aaa202_"], c92["aaa502_"], c92["aaa502_"], c92["aaa602_"], c92["aaa602_"],
                                c92["aaa902_"], c92["aaa902_"], c92["atc90p_"], c92["aaa208_"], c92["atc90pa_"],
                                c92["aaa608_"], c92["atc90pb_"], c92["aaa908_"], c92["atc90w_"], c92["aaa508_"],
                                c92["atc900"])
                            // TC90_LIST 最新历史行: 年月组无条件取 *_1 前 ÷ 申报值(源如此, 与 TC90 的 CASE 不同)
                            jdbcTemplate.update(
                                """UPDATE tc90_list SET
                                   atc90g=?, atc90h=?, aaa001=?, aaa002=?, aaa005=?, aaa004=?, atc9v1=?,
                                   aaa100=?, aaa101=?, aaa110=?, aaa111=?, aaa120=?, aaa121=?,
                                   aaa301=?, aaa302=?, aaa304=?, aaa305=?, aaa306=?, aaa303=?,
                                   aaa407=?, aaa401=?, aaa402=?, atb90s=?, atc904=?, aaa406=?,
                                   atc90r=?, atc90ad=?, bbb001=?, bbb002=?, atc90u=?, atc90b=?, atc90c=?, atc90d=?,
                                   aaa201=?, aaa203=?, aaa501=?, aaa503=?, aaa601=?, aaa603=?,
                                   aac012=?, atc90ah=?, atc90aj=?, atc90ak=?, atc90al=?, atc90am=?, atc90an=?,
                                   atc905=?, atb90a=?, atb90b=?, aae005=?, aae006=?, atb90c=?, aae00p=?, aaa803=?,
                                   aab004_1=?, aae00b=?, atc90av=?, aaa202=?, aaa502=?, aaa602=?
                                   WHERE ikey=(SELECT MAX(ikey) FROM tc90_list WHERE atc900=?::numeric)""",
                                c92["atc90g"], c92["atc90h_"], c92["aaa001_"], c92["aaa002_"], c92["aaa005_"],
                                c92["aaa004_"], c92["aaa004_"], c92["aaa100_"], c92["aaa101_"], c92["aaa110_"],
                                c92["aaa111_"], c92["aaa120_"], c92["aaa121_"], c92["aaa301_"], c92["aaa302_"],
                                c92["aaa304_"], c92["aaa305_"], c92["aaa306_"], c92["aaa303_"], c92["aaa407_"],
                                c92["aaa401_"], c92["aaa402_"], c92["atb90s_"], c92["atc904_"], c92["aaa406_"],
                                c92["atc90r_"], c92["atc90ad_"], c92["bbb001_"], c92["bbb002_"], c92["atc90u_"],
                                c92["atc90b_"], c92["atc90c_"], c92["atc90d_"], c92["aaa201_"], c92["aaa201_"],
                                c92["aaa501_"], c92["aaa501_"], c92["aaa601_"], c92["aaa601_"], c92["aac012_"],
                                c92["atc90ah_"], c92["atc90aj_"], c92["atc90ak_"], c92["atc90al_"], c92["atc90am_"],
                                c92["atc90an_"], c92["atc905_"], c92["atb90a_"], c92["atb90b_"], c92["aae005_"],
                                c92["aae006_"], c92["atb90c_"], c92["aae00p_"], c92["aaa803_"], c92["aab004_1_"],
                                c92["aae00b_"], c92["atc90av_"], c92["aaa202_"], c92["aaa502_"], c92["aaa602_"],
                                c92["atc900"])
                        }
                    }

                    "22" -> { // 员工续签审核: 已计费(AAE002≤当月)新旧换位, 未计费旧合同仍有效由 job 刷
                        val c90 = row1("SELECT * FROM tc90 WHERE atc900=?::numeric", t, atb91z?.toString())
                        val currNy = java.time.LocalDate.now().format(java.time.format.DateTimeFormatter.ofPattern("yyyyMM"))
                        // 实测(桥单057 探针/CmpTest): Oracle NUMBER <= TO_CHAR(...) 走字典序比较
                        // ('209901' vs '202611' 第3位 '9'>'2' → FALSE→未计费支), 非数值比较; NULL→假→ELSE
                        val aae002Text = c90["aae002"]?.toString()
                        if (aae002Text != null && aae002Text <= currNy) {
                            jdbcTemplate.update("UPDATE tc90 SET atb90r='3', aae100='1' WHERE atc900=?::numeric", atb91z?.toString())
                            jdbcTemplate.update("UPDATE tc90 SET atb90r='5', aae100='0' WHERE atc900=?::numeric", atb900)
                        } else {
                            jdbcTemplate.update("UPDATE tc90 SET atb90r='3', aae100='0' WHERE atc900=?::numeric", atb91z?.toString())
                            jdbcTemplate.update("UPDATE tc90 SET atb90r='3', aae100='1' WHERE atc900=?::numeric", atb900)
                        }
                    }

                    "24" -> { // 员工调转二级单位审核: AB01(ATB900 键) → TC90 二级单位三列
                        val ab01 = row1("SELECT * FROM ab01 WHERE aab001=?::numeric", t, atb900)
                        jdbcTemplate.update(
                            "UPDATE tc90 SET atb90r='3', aab001_1=?, id_1=?, aab004_1=? WHERE atc900=?::numeric",
                            ab01["aab001"], ab01["id"], ab01["aab004"], atb91z?.toString())
                    }

                    "25" -> { // 基本信息变更审核: 证件/姓名变更按 AAC001 贯穿 AC01/TC90/TC90_LIST/TC93
                        val c92 = jdbcTemplate.queryForList("SELECT * FROM tc92 WHERE atc920=?::numeric", atb91z?.toString())
                            .firstOrNull()
                        if (c92 != null && c92["atc920"] != null) {
                            val ne = { a: Any?, b: Any? -> a != null && b != null && a.toString() != b.toString() }
                            if (ne(c92["aac002"], c92["aac002_"])) {
                                for (tab in listOf("ac01", "tc90", "tc90_list"))
                                    jdbcTemplate.update("UPDATE $tab SET aac002=?, aac004=?, aac006=? WHERE aac001=?::numeric",
                                        c92["aac002_"], c92["aac004_"], c92["aac006_"], c92["aac001"])
                                jdbcTemplate.update("UPDATE tc93 SET aac002=? WHERE aac001=?::numeric",
                                    c92["aac002_"], c92["aac001"])
                            }
                            if (ne(c92["aac003"], c92["aac003_"])) {
                                for (tab in listOf("ac01", "tc90", "tc90_list"))
                                    jdbcTemplate.update("UPDATE $tab SET aac003=? WHERE aac001=?::numeric",
                                        c92["aac003_"], c92["aac001"])
                                jdbcTemplate.update("UPDATE tc93 SET aac003=? WHERE aac001=?::numeric",
                                    c92["aac003_"], c92["aac001"])
                            }
                        }
                    }

                    "26" -> { // 员工调转结算单元审核: ATB900='x;y' 对取 ';' 后段为 TB93 批次
                        val pair = atb900 ?: ""
                        val semi = pair.indexOf(';')
                        val t930 = if (semi >= 0) pair.substring(semi + 1) else pair // 源 SUBSTR(INSTR+1); 无';'=整串
                        val b93 = row1("SELECT * FROM tb93 WHERE atb930=?::numeric", t, t930)
                        val ab01 = row1("SELECT * FROM ab01 WHERE aab001=?::numeric", t, b93["aab001"])
                        val items = jdbcTemplate.queryForList(
                            "SELECT ikey, atc900 FROM tc90_list WHERE atb910=?::numeric", b91["atb910"])
                        for (item in items) {
                            jdbcTemplate.update(
                                """UPDATE tc90_list SET aae100='0', atb90r='5',
                                   aae013 = aae013 || '|因结算单元调转而终止'
                                   WHERE aae100='1' AND atc900=?::numeric AND ikey<>?""",
                                item["atc900"], item["ikey"])
                            jdbcTemplate.update("UPDATE tc90_list SET aae100='1', atb90r='3' WHERE ikey=?", item["ikey"])
                            jdbcTemplate.update(
                                """UPDATE tc90 SET aab001=?, aab004=?, atb930=?::numeric, atc90x=?, atb900=?::numeric
                                   WHERE atc900=?::numeric""",
                                ab01["aab001"], ab01["aab004"], b93["atb930"], b93["atb931"], b93["atb900"],
                                item["atc900"])
                        }
                    }

                    "31", "32", "52", "35", "41", "42" -> { // 报增/报减/退费族 → PKG_人才派遣.PRC_YDSH
                        val tab = when (b91["atb911"]?.toString()) {
                            "31", "32" -> "TC9W"; "52" -> "TC9E"; "35" -> "TC9T"; else -> "TC9U"
                        }
                        val z = if (b91["atb911"]?.toString() == "35") null else atb91z // '35' 传 ''(Oracle 空串=NULL)
                        ydsh(ctx, b91["atb910"], z, tab, "3", null, aae011, aae017, aae019, aae020, aae022)
                    }

                    "51" -> // 社保/公积金退费审核 → PRC_TFSH; 源 L563 SELECT INTO R_TC9E 已注释
                        tfsh(ctx, b91["atb910"], null, "3", null, aae011, aae017, aae019, aae020, aae022)
                    // 无 ELSE: 未匹配 ATB911(含 '911')逐支穿透, 仅执行尾链盖章
                }
                // 尾链(每令牌无条件): ATB912 恒 '3', AAE013 置 NULL, BAE 五件+BAE036
                jdbcTemplate.update(
                    """UPDATE tb91 SET atb912='3', aae013=NULL,
                       bae011=?, bae017=?, bae019=?, bae022=?, bae020=?, bae036=now() WHERE atb910=?::numeric""",
                    aae011, aae017, aae019, aae022, aae020, t)
            }
        } catch (e: ShException) {
            ctx.ap = -1
            ctx.em = e.msg
            return finish(ctx)
        } catch (e: Exception) {
            // 主 OTHERS: 生成费用清单出错…(子过程非预期 SQL 异常因 PG 毒化事务归并至此, 见类注)
            ctx.ap = -1
            ctx.em = others((e.message ?: e.toString()).split('\n').first(), cur)
            return finish(ctx)
        }
        return finish(ctx)
    }

    /** PKG_人才派遣.PRC_协议续签审核(源 L902-975): TB91 查→TB90 新'3'/'1' 旧'5'/'0'(过)/新'4'(否)→TB91 盖章 */
    private fun xuqianSh(ctx: Ctx, atb910: Any?, atb900: Any?, atb912: String, aae013: String?,
                         aae011: String?, aae017: String?, aae019: String?, aae020: String?, aae022: String?) {
        ctx.ap = 1 // 子过程入口置 1(共享变量语义)
        val b91 = jdbcTemplate.queryForList("SELECT * FROM tb91 WHERE atb910=?::numeric", atb910).firstOrNull()
        if (b91 == null) { ctx.ap = -1; ctx.em = "未查询到审核信息"; return }
        if (atb912 == "3") {
            jdbcTemplate.update("UPDATE tb90 SET atb90r='3', aae100='1' WHERE atb900=?::numeric", atb900?.toString())
            jdbcTemplate.update("UPDATE tb90 SET atb90r='5', aae100='0' WHERE atb900=?::numeric", b91["atb900"]?.toString())
        } else {
            jdbcTemplate.update("UPDATE tb90 SET atb90r='4' WHERE atb900=?::numeric", atb900?.toString())
        }
        stampTb91(ctx, atb910, atb912, aae013, aae011, aae017, aae019, aae020, aae022)
    }

    /** PKG_人才派遣.PRC_YDSH(源 L1438-1523): TC9U/TC9W 业务块源内全注释, 实体=TB91 查+盖章 */
    private fun ydsh(ctx: Ctx, atb910: Any?, atb91z: Any?, tabname: String?, atb912: String, aae013: String?,
                     aae011: String?, aae017: String?, aae019: String?, aae020: String?, aae022: String?) {
        ctx.ap = 1
        val b91 = jdbcTemplate.queryForList("SELECT * FROM tb91 WHERE atb910=?::numeric", atb910).firstOrNull()
        if (b91 == null) { ctx.ap = -1; ctx.em = "未查询到审核信息"; return }
        stampTb91(ctx, atb910, atb912, aae013, aae011, aae017, aae019, aae020, aae022)
    }

    /** PKG_RCPQ.PRC_TFSH(源 L1612-1815): TC9T/TC9V 生成块全注释(IF 内 NULL;NULL;), 实体=两查+TC9E 盖+TB91 盖 */
    private fun tfsh(ctx: Ctx, atb910: Any?, atb91z: Any?, atb912: String, atb913: String?,
                     aae011: String?, aae017: String?, aae019: String?, aae020: String?, aae022: String?) {
        ctx.ap = 1
        if (jdbcTemplate.queryForList("SELECT * FROM tb91 WHERE atb910=?::numeric", atb910).firstOrNull() == null) {
            ctx.ap = -1; ctx.em = "退费审核失败，错误信息：ORA-01403: 未找到任何数据，请将错误信息发给维护工程师"; return
        }
        // 调度面 R_TC9E 恒 NULL → atc9e0=NULL 恒无行 → ORA-01403 面(忠实体)
        if (jdbcTemplate.queryForList("SELECT * FROM tc9e WHERE atc9e0=?::numeric", atb91z).firstOrNull() == null) {
            ctx.ap = -1; ctx.em = "退费审核失败，错误信息：ORA-01403: 未找到任何数据，请将错误信息发给维护工程师"; return
        }
        if (atb912 == "3") { /* 源两生成块全注释: NULL; NULL; */ }
        jdbcTemplate.update("UPDATE tc9e SET atc9t4=? WHERE atc9e0=?::numeric", atb912, atb91z)
        stampTb91(ctx, atb910, atb912, atb913, aae011, aae017, aae019, aae020, aae022)
    }

    /** TB91 盖章(子过程尾部共同面; AAE013 传 '' 时 Oracle 实存 NULL, 此处以 null 同体) */
    private fun stampTb91(ctx: Ctx, atb910: Any?, atb912: String?, aae013: String?,
                          aae011: String?, aae017: String?, aae019: String?, aae020: String?, aae022: String?) {
        jdbcTemplate.update(
            """UPDATE tb91 SET atb912=?, aae013=?,
               bae011=?, bae017=?, bae036=now(), bae019=?, bae020=?, bae022=? WHERE atb910=?::numeric""",
            atb912, aae013, aae011, aae017, aae019, aae020, aae022, atb910)
    }
}
