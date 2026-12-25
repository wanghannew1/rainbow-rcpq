package com.jlrc.rcpq.service.td

import com.jlrc.rcpq.entity.TB91
import com.jlrc.rcpq.entity.TB93
import com.jlrc.rcpq.entity.TC90
import com.jlrc.rcpq.entity.TC90_LIST
import jakarta.persistence.EntityManager
import jakarta.persistence.PersistenceContext
import org.springframework.stereotype.Component
import org.springframework.transaction.annotation.Transactional
import java.time.LocalDateTime

/** td/b/e 单位间转移申请 + td/b/l 结算单元调转归档（旧 tdbeService/tdblService 规格重写） */
@Component
class TdbeTdblCases(
    /** 桥单 127: 统一走 Spring ObjectMapper(JavaTimeModule+update 通道容忍面,
     *  查询腿 +08:00 时间形状整行回传可入实体); 原 new ObjectMapper() 无 jsr310 模块,
     *  任何非空日期串必 IllegalArgumentException(转 unchecked 虽可回滚但属假缺口)。 */
    private val objectMapper: com.fasterxml.jackson.databind.ObjectMapper,
) {
    @PersistenceContext
    lateinit var em: EntityManager

    /**
     * 单位间转移申请（tdbeService.update）：atc900s 为待转移合同号清单（原 "$" 分割）。
     * 每个合同: atb90r="2"(转移待审核) + 新建 TB91(atb911="24", atb912="2", 申请说明) + 回写 atb910。
     */
    @Transactional
    fun transferApply(
        atc900s: List<Long>,
        aab001: String,
        aab004: String,
        time: String,
        aae011: String?,
        // 单516: 四键第 6-9 参透传(占位归真·回执561 A案裁定·缺键=null 落列 tb91 四键可空)
        aae017: String?, aae019: String?, aae020: String?, aae022: String?,
    ): Map<String, Any?> {
        val results = mutableListOf<Map<String, Any?>>()
        for (atc900 in atc900s) {
            val tc90 = em.find(TC90::class.java, atc900)
                ?: throw IllegalArgumentException("合同不存在: $atc900")
            tc90.atb90r = "2"
            val tb91 = TB91()
            tb91.atb91z = atc900
            tb91.atb911 = "24"
            tb91.atb912 = "2"
            tb91.atb913 = "${tc90.aac003}于$time 申请从${tc90.aab004_1}调转至$aab004,请审核"
            // 单508(回执552 验收§10 裁定③同批刀面): tb91.aae011 占位→真经办——修前 :45 硬编码
            // "9999"(旧库 tb91 值域硬证=真经办分布 NULL 仅 155/'9999' 零行·单494 census 同源)。
            // 改形=载荷/会话经办同源(网关 REQ-tdbe_dialog_query-save 顶层 aae011 第 5 参透传·
            // 单494 aab004/aab998 顶层拆键同族形)·载荷空维持 null 不造数(旧端运行态 NULL 同形)。
            // 单516: 其余四件占位归真(修前字面量造数·回执561 A案透传裁定)→网关第 6-9 参透传
            // 缺键=null 落列(tb91 四键可空考据)。
            tb91.aae011 = aae011?.takeIf { it.isNotBlank() }
            tb91.aae017 = aae017?.takeIf { it.isNotBlank() }
            tb91.aae019 = aae019?.takeIf { it.isNotBlank() }
            tb91.aae036 = LocalDateTime.now()
            tb91.aae022 = aae022?.takeIf { it.isNotBlank() }
            tb91.aae020 = aae020?.takeIf { it.isNotBlank() }
            tb91.atb900 = aab001
            em.persist(tb91)
            em.flush()
            tc90.atb910 = tb91.atb910
            em.merge(tc90)
            results.add(mapOf("atc900" to atc900, "atb910" to tb91.atb910))
        }
        return mapOf("transferred" to results, "targetUnit" to aab004)
    }

    /**
     * 结算单元调转归档（tdblService.update）：TB91 置 atb912="2"；按 TB93 批次将每个合同
     * 生成 TC90_LIST 归档行（aae100="0"/atb90r="2"，含批次 5 字段覆盖）。
     * 单505: 增第 4 参 aae011 会话经办（网关顶层拆键透传·前端 emplq.js :436 已发）。
     */
    @Transactional
    fun archiveForTransfer(atc900s: List<Long>, atb930: String, tb91Row: Map<String, Any?>?, aae011: String?): Map<String, Any?> {
        // 单445 M12: 禁 toEntity+merge 整体覆写(未提供列被 null 冲掉)——atb910 在册行
        // find+applyRow 只动载荷列; 行不存在/载荷缺 atb910 时新建(仅载荷列+本函数显式
        // 列集 atb912="2"), 不再整体冲列。
        val probe = toEntity<TB91>(tb91Row ?: emptyMap())
        val tb91 = if (probe.atb910 == null) probe
                   else em.find(TB91::class.java, probe.atb910) ?: probe
        applyRow(tb91, tb91Row ?: emptyMap())
        tb91.atb912 = "2"
        // 单505: 新增行补 aae011=会话经办——旧链经办注入机制根源=Unieap interaction 通道框架层
        // (cp33.jar LemisLoggingBusinessMgr.java :70-79 AOP 环绕→InteractionParameterUtil.java
        // :198-208 对 pojo.isNewModified() 新增行无条件注入七件 baz001/aae011/017/019/020/022/036=
        // 会话经办·旧同步 26 型 926 行 aae011/017/019/020/036 全满实拍)·旧 tdblService.update 本体
        // 零填充(:40-44 整行直存)。修前新端落库 aae011 NULL(.70 50000283 库证)=写面分歧。仅新建支
        // 注入(已存在支=更新行不动·对齐旧 isDataModified 只填 baz002 语义); 载荷/会话透传缺键=
        // null 不造数(单508 :54/单516 同族形)。消费面=query.js :33 V_TC90_TB91 提交面 fixed
        // { c:"aae011", o:"eq", oper:true } 本经办人过滤——NULL 行提交人自己查不到(追溯断链)。
        if (tb91.atb910 == null) {
            tb91.aae011 = aae011?.takeIf { it.isNotBlank() }
            em.persist(tb91)
        } else em.merge(tb91)
        em.flush()
        val tb93 = em.createQuery("select t from TB93 t where t.atb930 = :atb930", TB93::class.java)
            .setParameter("atb930", atb930).resultList.firstOrNull()
            ?: throw IllegalArgumentException("TB93 批次不存在: $atb930")
        var n = 0
        for (atc900 in atc900s) {
            val tc90 = em.find(TC90::class.java, atc900)
                ?: throw IllegalArgumentException("合同不存在: $atc900")
            val l = copyToList(tc90, tb91.atb910)
            // 原文覆盖: aae100="0"/atb90r="2" 已含; 批次 5 字段
            l.atb900 = tb93.atb900
            l.atb930 = tb93.atb930
            l.atc90x = tb93.atb931
            l.bbb002 = tb93.bbb002
            l.atb90ab = tb93.atb90ab
            l.atb90ad = tb93.atb90ad
            em.persist(l)
            n++
        }
        return mapOf("archived" to n, "atb930" to atb930, "atb910" to tb91.atb910)
    }

    /** TC90 → TC90_LIST 反射全字段复制（等价原 copyProperty ~150 字段） */
    private fun copyToList(tc90: TC90, atb910: Long?): TC90_LIST {
        val dst = TC90_LIST()
        for (m in tc90.javaClass.methods.filter { it.name.startsWith("get") && it.parameterCount == 0 }) {
            val n = m.name.removePrefix("get")
            val prop = n[0].lowercaseChar() + n.substring(1)
            val setter = TC90_LIST::class.java.methods.firstOrNull {
                it.name == "set${prop.replaceFirstChar { c -> c.uppercaseChar() }}" && it.parameterCount == 1
            } ?: continue
            try {
                setter.invoke(dst, m.invoke(tc90))
            } catch (_: Exception) {
            }
        }
        dst.atb910 = atb910
        dst.aae100 = "0"      // 原文覆盖: 历史行非在执行
        dst.atb90r = "2"
        return dst
    }

    @Suppress("UNCHECKED_CAST")
    private inline fun <reified T : Any> toEntity(row: Map<String, Any?>): T =
        objectMapper.convertValue(
            row.filterKeys { it != "__state" }, T::class.java)

    /** 单445 M12: 部分载荷只动载荷列(TdbdStateMachineCases/AzCases 同款反射形) */
    private fun applyRow(target: Any, row: Map<String, Any?>) {
        for ((k, v) in row) {
            if (k.startsWith("__")) continue
            val setter = target.javaClass.methods.firstOrNull {
                it.name == "set${k.replaceFirstChar { c -> c.uppercaseChar() }}" && it.parameterCount == 1
            } ?: continue
            val pt = setter.parameterTypes[0]
            val converted: Any? = when {
                v == null -> null
                pt == java.lang.Long::class.java -> v.toString().toLongOrNull() ?: continue
                pt == java.math.BigDecimal::class.java -> v.toString().toBigDecimalOrNull() ?: continue
                pt == java.time.LocalDate::class.java ->
                    runCatching { java.time.LocalDate.parse(v.toString().take(10)) }.getOrNull() ?: continue
                pt == java.time.LocalDateTime::class.java ->
                    runCatching { java.time.LocalDateTime.parse(v.toString().replace(" ", "T").take(19)) }.getOrNull() ?: continue
                else -> v.toString()
            }
            try {
                setter.invoke(target, converted)
            } catch (_: Exception) {
            }
        }
    }
}
