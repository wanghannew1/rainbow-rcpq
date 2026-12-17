package com.jlrc.rcpq.service.td

import com.jlrc.rcpq.service.proc.ProcHandler
import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.stereotype.Component
import org.springframework.transaction.annotation.Transactional

/**
 * PKG_人才派遣.PRC_删除结算单元（单455 批C 甲腿·71 tdhq 协议单元查询「删除」键后端）。
 *
 * 旧源锚（铁律 1 双证毕）：
 * - 实文＝备份库 user_source PKG_人才派遣 包体 :1920-1933（work/ddcp455/pkg_rencai_body_dump.txt）
 *   ```
 *   PROCEDURE PRC_删除结算单元(PRM_ATB930 IN VARCHAR2, PRM_CODE OUT NUMBER, PRM_MSG OUT VARCHAR2) IS
 *     N_CNT NUMBER;
 *   BEGIN
 *     PRM_CODE := 1;
 *     SELECT COUNT(1) INTO N_CNT FROM TC90 WHERE ATB930 = PRM_ATB930;
 *     IF N_CNT > 0 THEN
 *       PRM_CODE := -1; PRM_MSG := '不允许删除，原因是该结算单元下存在人员信息'; RETURN;
 *     END IF;
 *     DELETE FROM TB93 WHERE ATB930 = PRM_ATB930;
 *   END;
 *   ```
 * - 运行时＝包体 user_objects INVALID（2026-12-18 DbStatus 实拍）但备份库实测调用 code=1 活
 *   （不存在键 DELETE 0 行零副作用·ORA-01722 首测=ATB930 列 numeric 传串转数炸非过程死）
 *   ——INVALID body 内存版本可用，移植合法。
 *
 * 旧调用链＝tdhq_cont.js:46-75 doDel→getProcedure(proName,[atb930+''])→appCode==-1→alert errMsg
 *   else alert「删除成功！」+doQuery。
 * 铁律 8：旧 DELETE TB93＝物理删，改造清单挂账逐步替换（doXinqCancle 先例），不顺手改。
 */
@Component
class TdhqDelJsdyProc(private val jdbc: JdbcTemplate) : ProcHandler {
    override fun procName() = "PKG_人才派遣.PRC_删除结算单元"

    @Transactional
    override fun handle(params: Map<String, Any?>): Map<String, Any?> {
        val raw = params["atb930"]?.toString() ?: return mapOf("appCode" to -1, "errMsg" to "缺少 atb930")
        // 旧 PRM_ATB930 IN VARCHAR2 与 ATB930 numeric 列隐式转数比较（首测 ORA-01722 同形）：
        // 非法串→appCode -1「ORA-01722: 无效数字」（旧网关 SQL 异常包装同语义）
        val atb930 = raw.toBigDecimalOrNull()
            ?: return mapOf("appCode" to -1, "errMsg" to "ORA-01722: 无效数字")
        val cnt = jdbc.queryForObject("SELECT COUNT(1) FROM tc90 WHERE atb930=?::numeric", Long::class.java, atb930)
        if (cnt != null && cnt > 0) {
            return mapOf("appCode" to -1, "errMsg" to "不允许删除，原因是该结算单元下存在人员信息")
        }
        jdbc.update("DELETE FROM tb93 WHERE atb930=?::numeric", atb930)
        return mapOf("appCode" to 1, "errMsg" to null as String?)
    }
}
