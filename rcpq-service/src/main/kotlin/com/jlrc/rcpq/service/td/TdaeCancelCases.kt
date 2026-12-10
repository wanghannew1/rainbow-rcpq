package com.jlrc.rcpq.service.td

import com.jlrc.rcpq.service.proc.ProcHandler
import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.stereotype.Component
import org.springframework.transaction.annotation.Transactional

/**
 * td/a/e tdae 四弹窗取消提交腿（337 批 P5·铁律8 逻辑删列改造首批）。
 *
 * 旧源实文（勘A 实录 work/ddcp337/337_kanA_p5_src.log·rainbowpq 备份树
 * pages/td/a/e/tdae_dialog_*.js 亲读；PRC 包体 dump=work/ddcp337/337_old_cancel_src.log）：
 * - qxcl doCancel :346-364 取消新签：tb90Store+tb91Store deleteAllRows→Save 物理删链
 * - xqcl doCancel :332-359 取消续签：PKG_人才派遣.PRC_取消协议续签（包体 :965-989）
 * - bgcl doCancel :180-199 取消变更：tb90.atb90r='3' 恢复+tb92Store/tb91Store 物理删
 *   （旧注释 @description「取消新签」系旧侧误书，实为取消变更——如实登记）
 * - zzcl doCancel :74-104 取消终止：tb90 八字段置 null+atb90r='3'+aae100='1'+atb90p='1'
 *   （:81-91）+tb91Store 物理删（:92-94）
 *
 * 337 列改造（清单=回执 338）：物理 DELETE→bae_void='1' 逻辑删（tb90/tb91/tb92，
 * NOT NULL DEFAULT '0'·写面唯一入口=本类）；恢复腿逐字忠实。
 * 等价面三断（单337 铁条）：查询不见（tdae 主查询 bae_void='0' 固定过滤）+
 * 物理行 COUNT 不减+作废标记值域正确。
 * 失败支：旧 xqcl vx.errMsg :349 未定义=支死，不搬；新侧 errMsg 正常透出（如实申报）。
 */
@Component
class TdaeCancelCases(private val jdbcTemplate: JdbcTemplate) {

    /** 取消新签（旧 qxcl :346-364）：tb90 协议行+tb91 审核单 双行逻辑删 */
    @Transactional
    fun cancelQxcl(atb900: Long, atb910: Long): Map<String, Any?> {
        val n90 = jdbcTemplate.update("UPDATE tb90 SET bae_void='1' WHERE atb900=?", atb900)
        val n91 = jdbcTemplate.update("UPDATE tb91 SET bae_void='1' WHERE atb910=?", atb910)
        return mapOf("tb90Voided" to n90, "tb91Voided" to n91)
    }

    /** 取消变更（旧 bgcl :180-199）：tb90.atb90r='3' 恢复（协议行不 void）+
     *  tb92 变更行逻辑删（atb920 键=tb91.atb91z·同旧 tb92Store 装载域 atb920:atb91z）+
     *  tb91 审核单逻辑删 */
    @Transactional
    fun cancelBgcl(atb900: Long, atb910: Long, atb920: Long): Map<String, Any?> {
        val n90 = jdbcTemplate.update("UPDATE tb90 SET atb90r='3' WHERE atb900=?", atb900)
        val n92 = jdbcTemplate.update("UPDATE tb92 SET bae_void='1' WHERE atb920=?", atb920)
        val n91 = jdbcTemplate.update("UPDATE tb91 SET bae_void='1' WHERE atb910=?", atb910)
        return mapOf("tb90Restored" to n90, "tb92Voided" to n92, "tb91Voided" to n91)
    }

    /** 取消终止（旧 zzcl :74-104）：tb90 八字段置 null+atb90r='3'+aae100='1'+atb90p='1'
     *  （:81-91 逐字）+tb91 审核单逻辑删（:92 deleteAllRows 等价） */
    @Transactional
    fun cancelZzcl(atb900: Long, atb910: Long): Map<String, Any?> {
        val n90 = jdbcTemplate.update(
            "UPDATE tb90 SET atb90u=null, atb90v=null, bae011=null, bae017=null, " +
                "bae019=null, bae020=null, bae022=null, bae036=null, " +
                "atb90r='3', aae100='1', atb90p='1' WHERE atb900=?", atb900)
        val n91 = jdbcTemplate.update("UPDATE tb91 SET bae_void='1' WHERE atb910=?", atb910)
        return mapOf("tb90Restored" to n90, "tb91Voided" to n91)
    }

    /**
     * PKG_人才派遣.PRC_取消协议续签 核心（包体 :965-989 逐句·逻辑删版）。
     * :972 SELECT tb91 by atb910（:984-987 NO_DATA_FOUND 支=appCode -1+「未获取到审核信息」）
     * :974 DELETE TB90 WHERE ATB900=ATB91Z → 337 列改造 bae_void='1'
     * :976 UPDATE TB93 SET ATB900=ATB900(旧) WHERE ATB900=ATB91Z（结算单元回迁·逐字忠实）
     * :978-980 UPDATE TB90 SET ATB90R='3',ATB90P='1',AAE100='1' WHERE ATB900=旧（逐字忠实）
     * :982 DELETE TB91 WHERE ATB910 → 337 列改造 bae_void='1'
     */
    @Transactional
    fun cancelRenewProc(atb910: Long?): Map<String, Any?> {
        val row: Map<String, Any?>? = if (atb910 == null) null else jdbcTemplate.queryForList(
            "SELECT atb91z, atb900 FROM tb91 WHERE atb910=?", atb910).firstOrNull()
        if (row == null) return mapOf("appCode" to -1, "errMsg" to "未获取到审核信息")
        val atb91z = row["atb91z"]?.toString()?.toLongOrNull()
        val atb900 = row["atb900"]?.toString()?.toLongOrNull()
        // 1 删除续签申请信息（旧 NULL 键等价=零命中，计数如实 0）
        val n1 = if (atb91z == null) 0 else
            jdbcTemplate.update("UPDATE tb90 SET bae_void='1' WHERE atb900=?", atb91z)
        // 2 修改结算单元信息（回迁）
        val n2 = if (atb91z == null || atb900 == null) 0 else
            jdbcTemplate.update("UPDATE tb93 SET atb900=? WHERE atb900=?", atb900, atb91z)
        // 3 修改原来的派遣协议为有效
        val n3 = if (atb900 == null) 0 else jdbcTemplate.update(
            "UPDATE tb90 SET atb90r='3', atb90p='1', aae100='1' WHERE atb900=?", atb900)
        // 4 删除审核信息
        val n4 = jdbcTemplate.update("UPDATE tb91 SET bae_void='1' WHERE atb910=?", atb910)
        return mapOf("appCode" to 1, "errMsg" to null, "voidedRenewTb90" to n1,
            "movedTb93" to n2, "restoredOldTb90" to n3, "voidedTb91" to n4)
    }
}

/** /proc 通道注册面（PRM_ATB910→atb910·形参小写=ProcHandler 契约；337 批 0 命中→首移植） */
@Component
class TdaeCancelRenewProc(private val cases: TdaeCancelCases) : ProcHandler {
    override fun procName() = "PKG_人才派遣.PRC_取消协议续签"
    override fun handle(params: Map<String, Any?>): Map<String, Any?> =
        cases.cancelRenewProc(params["atb910"]?.toString()?.toLongOrNull())
}
