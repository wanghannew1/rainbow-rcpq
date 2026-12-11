package com.jlrc.rcpq.service

import com.fasterxml.jackson.databind.ObjectMapper
import com.jlrc.rcpq.service.model.ColumnMeta
import jakarta.persistence.EntityManager
import jakarta.persistence.GeneratedValue
import jakarta.persistence.Id
import jakarta.persistence.PersistenceContext
import jakarta.persistence.SequenceGenerator
import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.stereotype.Component
import org.springframework.transaction.annotation.Transactional

/**
 * 标准保存/删除执行器（原 PojoMgr.update 的 PG 实现，xa 试点为单 store）。
 *
 * 协议（JSON 行数组，__state 标注行状态——对应原 PojoEntity 的
 * isNewModified/dataModified/deletedPojo 三态）：
 *   { "rows": [ {"__state":"new",      ...字段},      // 新增：序列主键自动生成，勿传主键；
 *               {"__state":"modified", ...字段, "主键":值},  // 修改：须带主键
 *               {"__state":"deleted",  "主键":值} ] }  // 删除：按主键
 *
 * assigned 主键表（AA12）新增时必须携带主键值。
 * 字段名 = 元数据列名（小写）= 实体属性名；值类型由实体定义转换（时间用 ISO 格式）。
 * TODO-BEHAVIOR(契约§2): 主从表（store 名含"."）保存顺序 + initPK/initPKNoM2O 外键回填——xa 无从表，随 dialog 页接入时补。
 */
@Component
class UpdateExecutor(
    private val objectMapper: ObjectMapper,
    private val metadataRegistry: MetadataRegistry,
    private val auditBackfill: AuditBackfill,
    private val jdbcTemplate: JdbcTemplate,
) {
    @PersistenceContext
    lateinit var em: EntityManager

    /** 表名 → 实体类。@Entity 全量扫描(519 实体与表同名生成；视图实体仅查询通道使用) */
    private val entityClassByTable: Map<String, Class<*>> by lazy {
        val scanner = org.springframework.context.annotation.ClassPathScanningCandidateComponentProvider(false)
        scanner.addIncludeFilter(
            org.springframework.core.type.filter.AnnotationTypeFilter(jakarta.persistence.Entity::class.java))
        val map = mutableMapOf<String, Class<*>>()
        for (bd in scanner.findCandidateComponents("com.jlrc.rcpq.entity")) {
            val cls = Class.forName(bd.beanClassName)
            val table = cls.getAnnotation(jakarta.persistence.Table::class.java)?.name ?: cls.simpleName
            map[table.uppercase()] = cls
        }
        map
    }

    data class UpdateResult(var inserted: Int = 0, var updated: Int = 0, var deleted: Int = 0,
                            val generatedPks: MutableList<String> = mutableListOf())

    /** rollbackFor=Exception(桥单 20261204-127 T1 事务边界根修, 2026-12-04 E1 实测定谳):
     *  updateValue 撞型抛 InvalidFormatException——checked IOException(Jackson JsonProcessingException 族),
     *  @Transactional 默认回滚规则只盖 RuntimeException/Error, checked 异常穿透代理时事务照常 COMMIT,
     *  commit 时 flush 把内存中已改的半行落库=500 前部分提交(回执 124 §五.1 TB90 atb90r='7' 两例实证;
     *  本波 E1 单请求单行复现: HTTP 500 且 atb90r='7' 已持久化)。rollbackFor 收口后失败路径整体回滚,
     *  DB 指纹前后不变(探针 scripts/e2e_bc127_update_channel.py §2/§3 钉面)。 */
    @Transactional(rollbackFor = [Exception::class])
    fun execute(store: String, rows: List<Map<String, Any?>>): UpdateResult =
        execute(store, rows, null)

    /** aae011: 请求经办人(登录上下文); 新增行按 DC save 框架语义回填审计列(桥单 dc-audit-backfill,
     *  旧 cp33 LemisPojoUtil.setPojoSysUserInfo 移植——modify 行不回填, BC-10 实证)。 */
    @Transactional(rollbackFor = [Exception::class])
    fun execute(store: String, rows: List<Map<String, Any?>>, aae011: String?): UpdateResult {
        val meta = metadataRegistry.meta(store)
            ?: throw IllegalArgumentException("无store元数据: $store")
        val entityClass = entityClassByTable[meta.table]
            ?: throw IllegalArgumentException("表 ${meta.table} 无实体映射")
        val pkNames = meta.columns.filter { it.primaryKey }.map { it.name }
        val colNames = meta.columns.map { it.name.lowercase() }.toSet()
        val result = UpdateResult()
        for (row in rows) {
            val state = row["__state"]?.toString() ?: "modified"
            val fields = row.filterKeys { it != "__state" }.toMutableMap()
            when (state) {
                "new" -> {
                    auditBackfill.applyToInsert(fields, colNames, aae011)
                    // 249 件1: String @Id 实体显式 nextval 发号(等价旧端「不填主键→系统自动发号」,
                    // 实文=XaaService.java:67-77)后 assigned persist 带 id=合法 INSERT;
                    // @GeneratedValue(SEQUENCE)+String id 组态 Hibernate6 persist/merge 双路全堵已根除
                    assignGeneratedStringPk(entityClass, fields)
                    val entity = objectMapper.convertValue(fields, entityClass)
                    em.persist(entity)
                    // 251 真发现(第7): 网关 insert 只回计数不带 pk——前端保存后无法定位新行,
                    // 靠「重查后 pk 差集」定位在稳定排序+跨页场景必然落空且可被重渲染期
                    // programmatic current-change 劫持(tdgb 实弹: 差集错认存量行 354→续改
                    // 静默改写生产行)。改由后端回传发号 pk(SEQUENCE 组态 persist 即发号),
                    // 前端按 pk 精确回填——旧端「保存后行在客户端可连续改」的等价机制。
                    idFieldOf(entityClass)?.let { f ->
                        f.isAccessible = true
                        (f.get(entity))?.let { result.generatedPks.add(it.toString()) }
                    }
                    result.inserted++
                }
                "modified" -> {
                    val id = pkValue(entityClass, fields, pkNames)
                        ?: throw IllegalArgumentException("修改行缺少主键: $fields")
                    val current = em.find(entityClass, id)
                        ?: throw IllegalArgumentException("修改行不存在: $id")
                    cc2ReadBackCheck(meta, fields, current)
                    objectMapper.updateValue(current, objectMapper.convertValue(fields, Map::class.java))
                    em.merge(current)
                    result.updated++
                }
                "deleted" -> {
                    val id = pkValue(entityClass, fields, pkNames)
                        ?: throw IllegalArgumentException("删除行缺少主键: $fields")
                    val current = em.find(entityClass, id)
                        ?: throw IllegalArgumentException("删除行不存在: $id")
                    em.remove(current)
                    result.deleted++
                }
                else -> throw IllegalArgumentException("未知行状态: $state")
            }
        }
        return result
    }

    /** @Id 字段反射句柄（251 第7真发现: 发号 pk 回传前端用） */
    private fun idFieldOf(entityClass: Class<*>): java.lang.reflect.Field? =
        entityClass.declaredFields.firstOrNull { it.isAnnotationPresent(Id::class.java) }

    /**
     * CC-2 读回校验（单371 T4·单369 §二.4 默认路线·零 DDL）。首发面=tc90 合同行
     * （meta.table=TC90 的 store 族·proc 侧 roster/detail/lastDetail 行锁已覆盖读面，
     * 交互保存侧是静默覆盖缺口——em.find+updateValue 纯 last-write-wins）。
     *
     * 行带 __dirty（客户端改动列清单）时：__dirty 以外的已提交列逐一与 em.find 现值比对
     * （请求内首读=库中真值），不等即抛 IllegalArgumentException——网关通用通道
     * catch(IllegalArgumentException) 原生转 {"error",code:-30001} 优雅回包（HTTP 200），
     * @Transactional(rollbackFor=Exception) 整体回滚＝B2 双会话一成一拒、静默覆盖不可能。
     * 无 __dirty 的行＝旧契约整行保存，行为零变（零回退·既有探针不受影响）；__dirty 键
     * 本身不入实体（updateValue 前同 __state 一并剥离）。前端发送侧接线随各页波次（申报）。
     *
     * 比较语义（防假拒）：时间/二进制列豁免按元数据 jdbcType（DATE/TIME/TIMESTAMP±TZ/BINARY
     * 族静态跳过·时间列序列形制差异不入判·首发面限制申报）；数值 BigDecimal compareTo（铁律3）；
     * Boolean↔'1'/'0' 等价形；其余 toString 相等。未知键跳过（与现行为同）。
     * ⭐豁免判定必须走元数据静态面：cur 是 convertValue 后的 JSON 形 map，值恒为 String/Number，
     * 运行态 raw is Date 判定=永不命中的死代码（单371 L6 时间列腿实弹逮到·回执 372 勘课）。
     */
    private fun cc2ReadBackCheck(meta: MetadataRegistry.StoreMeta, fields: Map<String, Any?>, current: Any) {
        if (!meta.table.equals("tc90", ignoreCase = true)) return
        val dirty = (fields["__dirty"] as? List<*>)
            ?.mapNotNull { it?.toString()?.lowercase() }?.toSet() ?: return
        val cur: Map<*, *> = objectMapper.convertValue(current, Map::class.java)
        val curByKey = cur.entries.associateBy { it.key.toString().lowercase() }
        for ((k, v) in fields) {
            val key = k.lowercase()
            if (key == "__state" || key == "__dirty" || key in dirty) continue
            val curEntry = curByKey[key] ?: continue
            val raw = curEntry.value
            // 时间/二进制列豁免按元数据 jdbcType（防序列形制假拒·首发面限制随回执申报）——
            // 运行态 raw is Date 判定在 JSON 形 map 上永不命中（死代码·L6 实弹课），故走静态面
            if (cc2SkipJdbcTypes.contains(cc2ColJdbcType(meta, key))) continue
            if (cc2Norm(raw) != cc2Norm(v))
                throw IllegalArgumentException(
                    "保存被拒绝：该行在您读取后已被他人修改(列 $k 现值=${raw ?: "NULL"})，请刷新后重试(CC-2 读回校验)")
        }
    }

    /** CC-2 比较归一（铁律3: 数值 compareTo 含 scale 无关；Boolean↔'1'/'0' char 列等价形） */
    private fun cc2Norm(v: Any?): String? = when (v) {
        null -> null
        is Boolean -> if (v) "1" else "0"
        is Number -> java.math.BigDecimal(v.toString()).stripTrailingZeros().toPlainString()
        else -> v.toString()
    }

    /** CC-2 时间/二进制族 java.sql.Types 豁免面（DATE/TIME/TIMESTAMP±TZ/BINARY 族·静态元数据判定） */
    private val cc2SkipJdbcTypes = setOf(
        java.sql.Types.DATE, java.sql.Types.TIME, java.sql.Types.TIMESTAMP,
        java.sql.Types.TIME_WITH_TIMEZONE, java.sql.Types.TIMESTAMP_WITH_TIMEZONE,
        java.sql.Types.BINARY, java.sql.Types.VARBINARY, java.sql.Types.LONGVARBINARY,
        java.sql.Types.BLOB)

    private fun cc2ColJdbcType(meta: MetadataRegistry.StoreMeta, key: String): Int =
        meta.columns.firstOrNull { it.name.equals(key, ignoreCase = true) }?.jdbcType ?: 0

    /** 从行数据中提取主键值（单主键直接取；复合主键转实体 @IdClass，按元数据顺序） */    private fun pkValue(entityClass: Class<*>, fields: Map<String, Any?>, pkNames: List<String>): Any? {
        if (pkNames.isEmpty()) return null
        val vals = pkNames.mapNotNull { fields[it] }
        if (vals.size != pkNames.size) return null
        if (pkNames.size == 1) return vals[0]
        val idCls = entityClass.getAnnotation(jakarta.persistence.IdClass::class.java)?.value
            ?: throw IllegalArgumentException("复合主键但实体无 @IdClass: ${entityClass.simpleName}")
        val ctor = idCls.java.constructors.first()
        return ctor.newInstance(*vals.toTypedArray())
    }

    /**
     * 249 件1 第二障碍根修（2026-12-08，回执 250 申报·252 勘误注）：String @Id + @GeneratedValue(SEQUENCE)
     * 实体 Hibernate 6 不支持自动发号（persist 抛 IdentifierGenerationException
     * "Unknown integral data type for ids : java.lang.String"——障碍期栈未归档〔多轮重启同名
     * 覆盖·全 work/ grep=0 定谳·251 勘误批〕，障碍叙事系过程申报；终态修复以三证独立成立：
     * seq_aa92_aaa921 last=9 非 NULL＋probe_write_249 A92_insert_fixed＋p249_A92_insert_fixed.png）。
     * 等价旧端机制移植：显式 nextval→toString 填主键
     * （旧端实文=rainbowpq src/main/java/com/neusoft/lemis/apps/lemis/xa/a/XaaService.java:67-77
     * "select seq_ca11_aca110.nextval from dual"→get(0).toString()→String 填入；
     * 落库形态同证=PG aa92.aaa921 存量同步行 "1"/"2" varchar 纯数字字符串）。
     * 数值 id 实体不受影响（仍走 JPA 生成）；主键已携带的行不覆盖（assigned 语义）。
     */
    private fun assignGeneratedStringPk(entityClass: Class<*>, fields: MutableMap<String, Any?>): Boolean {
        val idField = entityClass.declaredFields.firstOrNull { it.isAnnotationPresent(Id::class.java) }
            ?: return false
        if (idField.type != String::class.java) return false
        // String id+SEQUENCE 组态的 @GeneratedValue 已全量摘除(49 实体, 249 批)——发号判定改按
        // 保留的 @SequenceGenerator(sequenceName=发号序列文档源), 数值 id 实体仍走 JPA 生成
        val seqName = idField.getAnnotation(SequenceGenerator::class.java)?.sequenceName ?: return false
        val colName = idField.getAnnotation(jakarta.persistence.Column::class.java)?.name?.lowercase()
            ?: idField.name.lowercase()
        val existing = fields[colName] ?: fields[idField.name]
        if (existing != null && existing.toString().isNotBlank()) return false
        val next = jdbcTemplate.queryForObject("SELECT nextval('$seqName')", String::class.java)
        if (fields.containsKey(colName)) fields[colName] = next else fields[idField.name] = next
        return true
    }
}
