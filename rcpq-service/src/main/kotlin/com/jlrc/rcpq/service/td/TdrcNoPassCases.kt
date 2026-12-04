package com.jlrc.rcpq.service.td

import com.jlrc.rcpq.service.proc.ProcHandler
import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.stereotype.Component
import org.springframework.transaction.annotation.Transactional
import org.springframework.transaction.interceptor.TransactionAspectSupport

/**
 * PKG_人才派遣.PRC_员工批量审核不通过 补移植（桥单 120 T2；2026-12-04）。
 * 源 = work/pkg_all/PACKAGE_BODY_PKG_人才派遣.sql:3~60，逐行忠实转写。
 *
 * 语义（源码权威）：对主键串(逗号分隔 TB91.ATB910)逐行——
 *   ①取 TB91(仅 ATB910=本号, **无 ATB911 过滤**——'23'/'27' 分流在旧前端 doNoPass 被注释
 *     禁用, 忠实=含 23/27 也全走本过程, tdbd_cont.js:330-363)行；取不到/多行→行内静默跳过
 *     (E_EXCEPTION → P_APCODE:=1 继续)
 *   ②UPDATE TB91 SET ATB912='4', AAE013=PRM_MSG, BAE011/017/019/020/022=经办五件, BAE036=SYSDATE
 * 经办人查询非单行 → -1「获取经办人信息出错」；主键串含非数字 → 外层 -1「审核出错，错误信息：
 * ORA-0172 …」（Oracle TAB 为 TABLE OF NUMBER, BULK COLLECT 非数字令牌即 ORA-01722 →
 * OTHERS；SQLERRM 具体串以同包姊妹过程移植惯例近似, 已在对照表登记）。
 * ap<1 时 setRollbackOnly（旧端 caller-rollback 净效, 同 COMFIRM_SH 移植面约定）。
 */
@Component
class TdrcNoPassCases(private val jdbcTemplate: JdbcTemplate) {

    /** PRC_员工批量审核不通过：PRM_ATB910 主键串/PRM_AAE011 经办人/PRM_MSG 不通过原因（源 L3-60） */
    @Transactional
    fun auditBatchNoPass(prmAtb910: String, prmAae011: String, prmMsg: String?): Map<String, Any?> {
        return try {
            // SELECT * INTO 单行语义: 非单行(0/多)均 -1「获取经办人信息出错」（源 L15-25）
            val users = jdbcTemplate.query(
                "SELECT aae011, aae017, aae019, aae020, aae022 FROM sys_org_user_unit WHERE aae011=?",
                { rs, _ -> arrayOf(rs.getString("aae011"), rs.getString("aae017"), rs.getString("aae019"),
                    rs.getString("aae020"), rs.getString("aae022")) },
                prmAae011)
            if (users.size != 1) return fail("获取经办人信息出错")
            val user = users[0]
            // 主键串切分: REGEXP_SUBSTR '[^,]+' 跳过空段; 非数字段→NUMBER 表赋值异常→外层 -1（源 L26-30）
            val tab = prmAtb910.split(",").mapNotNull { it.trim().takeIf { s -> s.isNotEmpty() } }
                .map { it.toLong() }
            for (id in tab) {
                try {
                    // 单行取数: 0/多行 → 静默跳过（源行内 WHEN OTHERS → RAISE E_EXCEPTION → P_APCODE:=1 继续）
                    val tb91s = jdbcTemplate.query(
                        "SELECT atb910 FROM tb91 WHERE atb910=?",
                        { rs, _ -> rs.getLong("atb910") }, id)
                    if (tb91s.size != 1) continue
                    // ② 打回盖章（源 L41-50）; PRM_MSG 空串按 Oracle ''=NULL 面。
                    // 源 L44-49 映射序 bae011←AAE011/bae017←AAE017/bae019←AAE019/bae020←AAE020/
                    // bae022←AAE022 —— user 数组序 [aae011,017,019,020,022] 即 [0,1,2,3,4]
                    jdbcTemplate.update(
                        """UPDATE tb91 SET atb912='4', aae013=?,
                           bae011=?, bae017=?, bae036=now(), bae019=?, bae020=?, bae022=?
                           WHERE atb910=?""",
                        if (prmMsg.isNullOrEmpty()) null else prmMsg,
                        user[0], user[1], user[2], user[3], user[4], tb91s[0])
                } catch (e: Exception) {
                    // 源行内 WHEN E_EXCEPTION THEN P_APCODE := 1 —— 单行异常静默继续（忠实）
                }
            }
            mapOf("appCode" to 1, "errMsg" to null as String?)
        } catch (e: NumberFormatException) {
            fail("审核出错，错误信息：ORA-0172 无效数字(${e.message})，请将错误信息发给维护工程师")
        } catch (e: Exception) {
            fail("审核出错，错误信息：${e.message?.split('\n')?.first()}，请将错误信息发给维护工程师")
        }
    }

    /** -1 终态: 旧端 caller-rollback 净效(整个调用批不落库), 同 COMFIRM_SH finish 约定 */
    private fun fail(msg: String): Map<String, Any?> {
        TransactionAspectSupport.currentTransactionStatus().setRollbackOnly()
        return mapOf("appCode" to -1, "errMsg" to msg)
    }
}

/** /proc 注册面: PKG_人才派遣.PRC_员工批量审核不通过（桥单 120 T2, /proc 211→212） */
@Component
class TdrcNoPassProc(private val c: TdrcNoPassCases) : ProcHandler {
    override fun procName() = "PKG_人才派遣.PRC_员工批量审核不通过"
    override fun handle(params: Map<String, Any?>): Map<String, Any?> {
        // 传参与旧侧签名对齐(PRM_ATB910/PRM_AAE011/PRM_MSG 小写); 兼容裸列名/旧前端字段名键
        val atb910 = params["prm_atb910"]?.toString() ?: params["atb910"]?.toString()
            ?: return mapOf("appCode" to -1, "errMsg" to "缺少 prm_atb910")
        val aae011 = params["prm_aae011"]?.toString() ?: params["aae011"]?.toString()
            ?: return mapOf("appCode" to -1, "errMsg" to "缺少 prm_aae011")
        val msg = params["prm_msg"]?.toString() ?: params["aac003_1"]?.toString()
            ?: params["msg"]?.toString()
        return c.auditBatchNoPass(atb910, aae011, msg)
    }
}
