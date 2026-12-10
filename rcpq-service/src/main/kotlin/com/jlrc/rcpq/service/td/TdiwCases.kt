package com.jlrc.rcpq.service.td

import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.stereotype.Component
import org.springframework.transaction.annotation.Transactional

/**
 * td/i/w tdiw 补缴写腿（349 批 I063 P3·铁律8 TC40 列改造）。
 *
 * 旧源实文（kanA 实录 work/ddcp349/349_kanA_tdiw_src.log·rainbowpq 备份树
 * pages/td/i/w/tdiw_cont.js 亲读）：
 * - doDel :76-98 删除腿：空选门「请选择一条到账信息！」(:97，旧文案 quirk 如实 verbatim
 *   不改写)→confirm「请确认是否删除此条数据。」(:79)→getRS("tc40Store").deleteRow(num)
 *   (:83)→setInteraction REQ-3e6e79c35b0f4713bd5a8046b169d25b→save→MessageBox.alert
 *   「保存成功」(:85-88)；取消支静默 return (:90-91)。
 * - 物理删链（铁律10 javap 反汇编全程亲读非转述）：REQ-3e6e79c3 基类通用 POJO 保存=
 *   LemisBusinessMgr.update(cp33.jar bytecode :266 起，DataStore 逐条 PojoMgr.update)
 *   →HibernatePojoMgr.update(HibernateCallback $2)→HibernateHelper.createPojoList→
 *   PojoList.deletePojo→getDeletedPojo→HibernateTemplate.delete=物理 SQL DELETE
 *   （实录=349_kanA_tdiw_src.log【7】+349_LemisBusinessMgr_javap.txt/349_HPM2_javap.txt/
 *   349_PojoList_javap.txt）。
 *
 * 349 列改造（清单=回执 350 申报·337/345 先例形）：物理 DELETE→bae_void='1' 逻辑删
 * （tc40，NOT NULL DEFAULT '0'·DDL=scripts/ddcp349/349_ddl_tc40_bae_void.sql·
 * 写面唯一入口=本类）；等价面三断（单337 铁条）：查询不见（iw 主查询 bae_void='0'
 * 固定过滤）+物理行 COUNT 不减+作废标记值域正确。
 * 计数如实=UPDATE 实际命中行（345 W1n 课：不存在键 ids.size 虚报→旧物理删语义=
 * 行不在则删 0）。取消支静默=confirm dismiss 不发请求（前端层），服务端无须分支。
 */
@Component
class TdiwCases(private val jdbcTemplate: JdbcTemplate) {

    /** 删除腿（旧 doDel :76-98）：tc40 补缴行逻辑删（REQ-3e6e79c3 deleted 行拦截唯一入口） */
    @Transactional
    fun deleteTc40Logical(atc400s: List<String>): Map<String, Any?> {
        var n = 0
        for (id in atc400s) {
            val atc400 = id.toLongOrNull()
                ?: throw IllegalArgumentException("atc400 非数值: $id")
            n += jdbcTemplate.update("UPDATE tc40 SET bae_void='1' WHERE atc400=?", atc400)
        }
        return mapOf("deleted" to n, "bae_void" to "1")
    }
}
