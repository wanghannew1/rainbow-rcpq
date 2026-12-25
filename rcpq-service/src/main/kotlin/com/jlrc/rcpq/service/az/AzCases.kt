package com.jlrc.rcpq.service.az

import com.fasterxml.jackson.databind.ObjectMapper
import com.github.promeg.pinyinhelper.Pinyin
import com.jlrc.rcpq.entity.AB01
import com.jlrc.rcpq.entity.AB06
import com.jlrc.rcpq.entity.AB07
import com.jlrc.rcpq.entity.AC01
import com.jlrc.rcpq.entity.AC06
import com.jlrc.rcpq.entity.TC90
import com.jlrc.rcpq.entity.TC90_LIST
import com.jlrc.rcpq.service.MetadataRegistry
import jakarta.persistence.EntityManager
import jakarta.persistence.PersistenceContext
import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.stereotype.Component
import org.springframework.transaction.annotation.Transactional

/**
 * az 模块自定义用例（单位树/人员档案），语义来源：旧 azaaService/azabService/AzbaService/
 * AzbaSave/azbbService/Azbd/Azbe 七个类（规格重写，非逐行翻译）。
 *
 * 过程移植决策（原 7 个 PL/SQL → Kotlin）：
 * - PRC_CREATE_CHILD → rebuildUnitChildIndex（WITH RECURSIVE 层级展开重建 AB01_CHILD）
 * - PRC_单位基本信息变更 → auditAb06（逐字段写 AB06；列中文注释以 ColumnMeta.label 等价）
 * - PRC_个人信息变更 → 【数据字典三重验证】旧代码调用名少"基本"二字(真实过程 PRC_个人基本信息变更
 *     存在但全库零引用=孤儿过程)，auditAc06Field 已逐列对齐真实过程语义(含 BAZ001/BAZ002/AAE035/AAE036)
 * - PRC_AC01_UPDATE_ONLY → JPA update（等价：动态更新 AC01 指定列）
 * - PKG_COMMON.P_UPDATE_VALUE / P_DELETE → broadcastUpdate / broadcastDelete
 *   （查 information_schema 动态展开含键列表；渐进迁移期仅命中已迁移表——限制已记录）
 * - pkg_pinyin.prc_create_pinyin → TinyPinyin 全拼小写（等价）
 *
 * 登录上下文：旧服务依赖 SysUserInfo，新端经办五要素=载荷/会话透传（占位族单512/516 已全池清零）。
 */
@Component
class AzCases(
    private val metadataRegistry: MetadataRegistry,
    private val jdbcTemplate: JdbcTemplate,
    private val objectMapper: ObjectMapper,
) {
    @PersistenceContext
    lateinit var em: EntityManager

    // ---------- 单位(az/a) ----------

    /** 单位树新增/更新（azaaService.update）：新节点置父 haschild；同步单位名到合同冗余列；重建子树索引 */
    @Transactional
    fun saveUnitTree(row: Map<String, Any?>, operator: String?): Map<String, Any?> {
        val ab01 = toEntity<AB01>(row)
        val isNew = ab01.aab001 == null
        if (isNew) {
            ab01.haschild = "false"
            em.persist(ab01)
            em.flush() // 使序列生成 aab001
            ab01.parentid?.takeIf { it.isNotEmpty() }?.let { pid ->
                // 树链: parentid → id 列(非主键 aab001)
                em.createQuery("select a from AB01 a where a.id = :id", AB01::class.java)
                    .setParameter("id", pid).resultList.firstOrNull()?.let { p ->
                        if (p.haschild == "false") p.haschild = "true"
                    }
            }
        } else {
            em.merge(ab01)
        }
        // 单位名称同步到合同冗余列（原 4 条 bulkUpdate）
        val name = ab01.aab004 ?: ""
        val code = ab01.aab001
        if (code != null) {
            jdbcTemplate.update("UPDATE tc90 SET aab004=? WHERE aab001=?", name, code)
            jdbcTemplate.update("UPDATE tc90_list SET aab004=? WHERE aab001=?", name, code)
            jdbcTemplate.update("UPDATE tc90 SET aab004_1=? WHERE aab001_1=?", name, code)
            jdbcTemplate.update("UPDATE tc90_list SET aab004_1=? WHERE aab001_1=?", name, code)
        }
        // 单512: operator 修前=TEST_USER_AAE011('9999' 占位·todo 20261225-512 刀③收尾)→现=
        // 网关顶层透传(body["aae011"]·单494 :592/单508 刀①/单509 刀②④ 同族形·活前端
        // approval.js :251/:301 体已带 aae011=oper.aae011 考据在证)。载荷空=null 不造数勿兜
        // 占位; ab01_child.aae011 NOT NULL(nullability 双侧考据)→null=23502 报错回滚=缺经办
        // 忠实报错形(如实申报·非静默占位)。
        rebuildUnitChildIndex(ab01.parentid, operator)
        return mapOf("aab001" to code, "id" to ab01.id, "haschild" to ab01.haschild)
    }

    /** 联系人保存（azaaService.doSave）：aab078='1' 的主联系人唯一化 */
    @Transactional
    fun saveContact(row: Map<String, Any?>): Map<String, Any?> {
        val ab07 = toEntity<AB07>(row)
        if (ab07.aab078 == "1") {
            val exclude = if (ab07.id != null) " and t.id <> :id" else ""
            val q = em.createQuery("update AB07 t set t.aab078 = null where t.aab001 = :aab001$exclude")
            q.setParameter("aab001", ab07.aab001)
            if (ab07.id != null) q.setParameter("id", ab07.id)
            q.executeUpdate()
        }
        if (ab07.id == null) em.persist(ab07) else em.merge(ab07)
        return mapOf("id" to ab07.id)
    }

    /** 单位变更审核（azabService.update）：逐字段审计写 AB06（列中文名取元数据 label）+ 保存 */
    @Transactional
    fun auditUnitUpdate(row: Map<String, Any?>, operator: String?, aae017: String?, aae019: String?, aae020: String?): Map<String, Any?> {
        val meta = metadataRegistry.meta("ab01Store")
            ?: throw IllegalArgumentException("无store元数据: ab01Store")
        val aab001 = (row["aab001"] ?: throw IllegalArgumentException("缺少 aab001")).toString().toLong()
        val orig = em.find(AB01::class.java, aab001) ?: throw IllegalArgumentException("单位不存在: $aab001")
        var n = 0
        for ((col, newVal) in row) {
            if (col.startsWith("__") || col == "aab001") continue
            val old = fieldOf(orig, col)?.toString() ?: ""
            val new = newVal?.toString() ?: ""
            // 单510: 同值异形归一（回执 548 §七.6 申报转正·todo 20261224-510）。修前纯串比:
            // 载荷偏移形 '2019-08-08T10:58:04.000+08:00'（wire ISO-T 带 .000+偏移·单500 atb907
            // 同族形）vs 库值实体形 '2019-08-08T10:58:04'（LocalDateTime.toString）串比不等
            // →同值仍生噪声 AB06 行（ab06 aab001=151 id 10000382/389/391 实文·548 转述两形写
            // 反已以留痕行实文勘正）。修后双侧均可解析为日期时间时归一比，同值零噪声；非日期
            // 列与真值变更维持原串比=零扰动。审计行 old/new 内容不动（只动比较门）·写库路径
            // applyRow 不动。同根点位 auditPersonUpdate(:199)/TdbcChangeCases(:111)候裁勿自扩。
            if (old == new || sameDatetime(old, new)) continue
            val label = meta.columns.firstOrNull { it.name == col }?.label ?: col
            // 单512: 审计行经办=网关透传 operator(修前 TEST_USER_AAE011 '9999' 占位)·载荷空=null 落列不造数(ab06.aae011 可空考据)
            auditAb06(aab001, col, label, old, new, operator, aae017, aae019, aae020)   // 单516: 017/019/020 透传
            n++
        }
        applyRow(orig, row.filterKeys { it != "__state" })
        em.merge(orig)
        return mapOf("aab001" to aab001, "auditedFields" to n)
    }

    // ---------- 人员(az/b) ----------

    /** 人员保存（AzbaSave.save）：新增取 SEQ_AC01_AAC001；四要素变更广播；AC06 日志；拼音；Cc0P 登记 */
    @Transactional
    fun savePerson(row: Map<String, Any?>): Map<String, Any?> {
        val key = row["aac001"]?.toString()
        return if (key.isNullOrEmpty() || key == "null") {
            val ac01 = toEntity<AC01>(row.filterKeys { it != "__state" })
            // 原 aae006=aac010+aac00b+c+d 拼接, 但三段属性在实体中不存在(BeanUtil 静默 null) → 实际恒等于 aac010
            ac01.aae006 = ac01.aac010
            // 原 aac022 拼音写入: AC01 无该属性, 旧系统实际未持久化 → 忠实省略
            em.persist(ac01)
            em.flush()
            logAc06(ac01, op = null)
            logCc0p(ac01, "001", "姓名：${ac01.aac003},身份证号：${ac01.aac002},于${ac01.aae036}做了基本信息登记")
            mapOf("aac001" to ac01.aac001)
        } else {
            val id = key.toLong()
            val orig = em.find(AC01::class.java, id) ?: throw IllegalArgumentException("人员不存在: $id")
            val changed = changedCore(orig, row)
            applyRow(orig, row.filterKeys { it != "__state" })
            orig.aae006 = orig.aac010
            if (changed) {
                // 单445 M34: 广播值改取 applyRow 归一后的实体现值(fieldOf 形, 同 mergePerson 正确
                // 样板)——原直取裸 row, 部分载荷缺键即 null 清穿全库含该列表(8081 实弹 tb97/aa97
                // sentinel 清穿实锚); applyRow 先行故 orig 已是新值, 缺键列广播值=库值等效不写。
                broadcastUpdate("aac001", id.toString(),
                    "aac002,aac003,aac004,aac006",
                    listOf("aac002", "aac003", "aac004", "aac006").map { fieldOf(orig, it) },
                    exclude = setOf("ac06", "cc0p"))
            }
            logAc06(orig, op = null)
            em.merge(orig)
            mapOf("aac001" to id, "changed" to changed)
        }
    }

    /** 基本信息变更同步合同（AzbaService.changeJbxx）：AC01 保存 + 约30个人字段同步到在执行合同 */
    @Transactional
    fun changeJbxx(row: Map<String, Any?>): Map<String, Any?> {
        val aac001 = (row["aac001"] ?: throw IllegalArgumentException("缺少 aac001")).toString().toLong()
        val ac01 = em.find(AC01::class.java, aac001) ?: throw IllegalArgumentException("人员不存在: $aac001")
        applyRow(ac01, row.filterKeys { it != "__state" })
        em.merge(ac01)
        var n = 0
        // 原 find 条件 aae100='1' and atb90r='3'（在执行标志）
        val tc90s = em.createQuery(
            "select t from TC90 t where t.aae100 = '1' and t.atb90r = '3' and t.aac001 = :aac001", TC90::class.java)
            .setParameter("aac001", aac001).resultList
        for (t in tc90s) {
            syncPersonFields(ac01, t); em.merge(t); n++
        }
        val lists = em.createQuery(
            "select t from TC90_LIST t where t.aae100 = '1' and t.atb90r = '3' and t.aac001 = :aac001", TC90_LIST::class.java)
            .setParameter("aac001", aac001).resultList
        for (t in lists) {
            syncPersonFieldsList(ac01, t); em.merge(t); n++
        }
        return mapOf("aac001" to aac001, "synced" to n)
    }

    /** 联系人变体保存（AzbaService.doUpdate） */
    @Transactional
    fun updateLb(row: Map<String, Any?>): Map<String, Any?> {
        val ac01Lb = toEntity<com.jlrc.rcpq.entity.AC01_LB>(row)
        return if (ac01Lb.aac001 == null) {
            em.persist(ac01Lb); mapOf("saved" to "new")
        } else {
            em.merge(ac01Lb); mapOf("saved" to ac01Lb.aac001)
        }
    }

    /** 个人信息变更审核（azbbService.update）：原 PRC_个人信息变更 在旧库不存在（坏功能），按意图等价实现 */
    @Transactional
    fun auditPersonUpdate(row: Map<String, Any?>, operator: String?, aae017: String?, aae019: String?, aae020: String?): Map<String, Any?> {
        val meta = metadataRegistry.meta("ac01Store")
            ?: throw IllegalArgumentException("无store元数据: ac01Store")
        val aac001 = (row["aac001"] ?: throw IllegalArgumentException("缺少 aac001")).toString().toLong()
        val orig = em.find(AC01::class.java, aac001) ?: throw IllegalArgumentException("人员不存在: $aac001")
        var n = 0
        for ((col, newVal) in row) {
            if (col.startsWith("__") || col == "aac001") continue
            val old = fieldOf(orig, col)?.toString() ?: ""
            val new = newVal?.toString() ?: ""
            // 单514: 同值异形归一(单510 auditUnitUpdate :112 同形·AC06 同根课二现落刀)——wire 偏移形 vs 实体形同值不生噪声行
            if (old == new || sameDatetime(old, new)) continue
            val label = meta.columns.firstOrNull { it.name == col }?.label ?: col
            // 单512: 审计行经办=网关透传 operator(修前 TEST_USER_AAE011 '9999' 占位)·载荷空=null 落列不造数(ac06.aae011 可空考据)
            auditAc06Field(aac001, col, label, old, new, operator, aae017, aae019, aae020)   // 单516: 017/019/020 透传
            n++
        }
        applyRow(orig, row.filterKeys { it != "__state" })
        em.merge(orig)
        return mapOf("aac001" to aac001, "auditedFields" to n)
    }

    /** 人员删除（Azbd.del）：aac00k='00' 解挂 → AC06 删除日志 → P_DELETE 等价广播删除（保留 AC06） */
    @Transactional
    fun deletePerson(row: Map<String, Any?>): Map<String, Any?> {
        val aac001 = (row["aac001"] ?: throw IllegalArgumentException("缺少 aac001")).toString().toLong()
        val ac01 = em.find(AC01::class.java, aac001) ?: throw IllegalArgumentException("人员不存在: $aac001")
        // 原 aac00k/cac001 解挂分支: 属性在实体中不存在, 旧系统为静默空操作 → 忠实省略
        logAc06(ac01, op = "删除")
        em.flush()
        // 广播删除子数据(AC06 日志保留); 主行由 em.remove 负责(排除避免乐观锁冲突)
        broadcastDelete("aac001", aac001.toString(), exclude = setOf("ac06", "ac01"))
        em.remove(ac01)
        return mapOf("deleted" to aac001)
    }

    /**
     * azba 删除腿·逻辑删（345 批铁律8 列改造·337 TdaeCancelCases 先例形）。
     * 旧行为：azba_cont.js doDelAc01 :56-97 deleteRow(0)+REQ-e6b5df95=cp33 基类通用 POJO
     * 物理删（基类未反编译不可回源·运行态行为面=删除成功+重查不见，亲读实录
     * work/ddcp345/345_kanA_waveA.log【1】）。铁律8：删除一律逻辑删除 →
     * ac01.bae_void 置 '1'（DDL=scripts/ddcp345/345_ddl_ac01_bae_void.sql·物理行保留）。
     * 等价面三断（337 形）：EQ1 查询不见（azbaSearch 带 bae_void='0' 固定过滤）+
     * EQ2 物理 COUNT 不减 + EQ3 值域正确（bae_void='1'）。
     * 写面唯一入口：网关 REQ-e6b5df95+ac01Store deleted 行拦截（InteractionGatewayController）。
     * 范围＝ac01 单行：旧流只删 ac01 主行（子表 ac0d/ac0b/ac07 不级联=基类单 store 删忠实）。
     */
    @Transactional
    fun deleteAc01Logical(ids: List<String>): Map<String, Any?> {
        var n = 0
        for (id in ids) {
            val aac001 = id.toLongOrNull()
                ?: throw IllegalArgumentException("aac001 非数值: $id")
            n += jdbcTemplate.update("UPDATE ac01 SET bae_void='1' WHERE aac001=?", aac001)
        }
        return mapOf("deleted" to n, "bae_void" to "1")
    }

    /** 人员合并（Azbe.save）：h1 并入 h2（key=h2 新主键），删 h1 留日志，四要素差异广播 */
    @Transactional
    fun mergePerson(h1Aac001: Long, h2Aac001: Long, key: Long): Map<String, Any?> {
        val h1 = em.find(AC01::class.java, h1Aac001) ?: throw IllegalArgumentException("人员不存在: $h1Aac001")
        val h2 = em.find(AC01::class.java, h2Aac001) ?: throw IllegalArgumentException("人员不存在: $h2Aac001")
        logAc06(h1, op = null)
        val changed = listOf("aac002", "aac003", "aac004", "aac006").any {
            fieldOf(h2, it)?.toString().orEmpty() != fieldOf(h1, it)?.toString().orEmpty()
        }
        if (changed) {
            broadcastUpdate("aac001", key.toString(),
                "aac002,aac003,aac004,aac006,aac001",
                listOf(fieldOf(h2, "aac002"), fieldOf(h2, "aac003"), fieldOf(h2, "aac004"), fieldOf(h2, "aac006"), key),
                exclude = setOf("ac06", "cc0p"))
        }
        em.flush()
        // 原 updateAc01 将 h2.aac001 改为 key: JPA 不可改主键 → 原生重键(语义等价)
        jdbcTemplate.update("UPDATE ac01 SET aac001=? WHERE aac001=?", key, h2Aac001)
        // 原 cac001 解挂分支: 属性不存在, 旧系统静默空操作 → 忠实省略
        em.remove(h1)
        return mapOf("merged" to h1Aac001, "into" to key)
    }

    /** 单位树子索引重建（PRC_CREATE_CHILD 等价：WITH RECURSIVE 展开根子树全量重写 AB01_CHILD） */
    /** 从已提交的父节点起向上找根(新节点自身未提交, 不可作为起点)。
     *  347 批净发现④(probe347 run2/run3 实锚·新腿激活前 isNew+rebuild 链从未端到端走过=移植
     *  休眠缺陷两处): (a) NOT IN 子查询遇 ab01 存量 id IS NULL 行(实拍 14 行)恒 UNKNOWN→walk-up
     *  零行→EmptyResultDataAccessException→saveUnitTree 新分支恒 500→子查询补 WHERE id IS NOT NULL
     *  (悬空 parentid 语义不变·NULL parentid 由首个 OR 支承接); (b) INSERT 列名 lvl→实列 lv
     *  (information_schema 实拍)+numeric→varchar 补 ::text(存量 lv='1'/'2' 层级串同形)·候追认挂回执 348。 */
    @Transactional
    fun rebuildUnitChildIndex(parentId: String?, operator: String?) {
        if (parentId.isNullOrEmpty()) return
        val rootId = jdbcTemplate.queryForObject(
            """WITH RECURSIVE up AS (
                 SELECT id, parentid, 0 AS lvl FROM ab01 WHERE id = ?
                 UNION ALL
                 SELECT a.id, a.parentid, up.lvl + 1 FROM ab01 a JOIN up ON a.id = up.parentid
               ) SELECT id FROM up
                 WHERE parentid IS NULL OR parentid NOT IN (SELECT id FROM ab01 WHERE id IS NOT NULL) OR lvl > 100
                 ORDER BY lvl DESC LIMIT 1""".trimIndent(),
            String::class.java, parentId) ?: return
        jdbcTemplate.update("DELETE FROM ab01_child WHERE root = ?", rootId)
        jdbcTemplate.update(
            """INSERT INTO ab01_child (seq, aab001, aab004, id, aae011, lv, root)
               SELECT nextval('seq_ab01_child_seq'), aab001, aab004, id, ?, (depth + 1)::text, ?
               FROM (WITH RECURSIVE tree AS (
                       SELECT id, parentid, aab001, aab004, 0 AS depth FROM ab01 WHERE id = ?
                       UNION ALL
                       SELECT c.id, c.parentid, c.aab001, c.aab004, t.depth + 1
                       FROM ab01 c JOIN tree t ON c.parentid = t.id
                     ) SELECT id, parentid, aab001, aab004, depth FROM tree) s""".trimIndent(),
            operator, rootId, rootId)
    }

    // ---------- 通用广播（PKG_COMMON.P_UPDATE_VALUE / P_DELETE 等价） ----------

    /** 广播更新：所有含键列的表(排除表外)按主键更新指定列(键按列类型绑定) */
    private fun broadcastUpdate(keyCol: String, id: String, cols: String, vals: List<Any?>, exclude: Set<String>) {
        val pairs = cols.split(",").zip(vals)
        val tables = tablesWithColumn(keyCol).filter { it !in exclude }
        for (tb in tables) {
            // 原 P_UPDATE_VALUE 语义: 每表只更新该表实际存在的列(列名+列型一并查)
            val colTypes = jdbcTemplate.query(
                "SELECT column_name, data_type FROM information_schema.columns " +
                    "WHERE table_schema='public' AND table_name=?",
                { rs, _ -> rs.getString(1) to rs.getString(2) }, tb).toMap()
            // 单445 M34: 值非空守卫——显式提交 null 不再清穿他表(相对旧端 null→'null' 字面串绑定
            // 的有意收严, 铁律9 对照表申报项), 兼阻断一切取值源残漏路径(M35 同面同守)。
            // 单445 M34 回归补(20261217 r1 实锚): 同名异型列类型门——aac006 在 ac01=date 而
            // tjtk1=numeric, 统一绑定把实体 LocalDate 绑 numeric 列必崩(BadSqlGrammar)。旧端
            // P_UPDATE_VALUE(PKG_COMMON 包体 :1210-1217)本就按每表 USER_TAB_COLUMNS.DATA_TYPE
            // 三分支渲染(VARCHAR2 引号串/DATE TO_DATE/NUMBER 裸值)——本门即该分支的绑定形态:
            // 字符/日期列恒收, 数值列仅收 Number/数值串, 其余类型(旧端三分支外无渲染=悬挂逗号
            // 必错)与数值列非数值值(旧端裸串算术如 1990-01-01→1988 之形)一律跳过=有意收严
            // (与 null 守卫同族申报项)。
            val present = pairs.mapNotNull { (c, v) ->
                val dt = colTypes[c] ?: return@mapNotNull null
                if (v == null) return@mapNotNull null
                val bound = bindableValue(dt, v) ?: return@mapNotNull null
                c to bound
            }
            if (present.isEmpty()) continue
            val setSql = present.joinToString(", ") { (c, _) -> "$c = ?" }
            val setVals = present.map { it.second }.toTypedArray()
            jdbcTemplate.update(
                "UPDATE $tb SET $setSql WHERE $keyCol = ${keyBind(tb, keyCol, id)}", *setVals)
        }
    }

    /**
     * 单445 M34: 列型-值绑定形态（旧端 P_UPDATE_VALUE 三分支 VARCHAR2/DATE/NUMBER 的 JDBC 对应）。
     * 返回 null=该列该表跳过——旧端三分支外无渲染(悬挂逗号即错)、数值列裸串算术(1990-01-01→1988
     * 之形)此处一律不落=有意收严(与 null 守卫同族, 铁律9 对照表申报项)。日期列串值按旧端
     * substr(...,0,19)+TO_DATE('YYYY-MM-DD HH24:MI:SS') 语义解析, 解析失败跳列。
     */
    private fun bindableValue(dataType: String, v: Any): Any? = when {
        dataType.startsWith("character") || dataType == "text" -> v.toString()
        dataType.startsWith("timestamp") || dataType == "date" -> when (v) {
            is java.time.temporal.Temporal, is java.sql.Date, is java.sql.Timestamp -> v
            is String -> runCatching {
                if (v.length <= 10) java.time.LocalDate.parse(v)
                else java.time.LocalDateTime.parse(v.replace(' ', 'T').take(19))
            }.getOrNull()
            else -> null
        }
        dataType in NUMERIC_TYPES -> when (v) {
            is Number -> v
            is String -> v.trim().toBigDecimalOrNull()
            else -> null
        }
        else -> null
    }

    /** 广播删除：所有含键列的表(排除表外)按主键删除(键按列类型内联, 白名单已过滤) */
    private fun broadcastDelete(keyCol: String, id: String, exclude: Set<String>) {
        val tables = tablesWithColumn(keyCol).filter { it !in exclude }
        for (tb in tables) {
            jdbcTemplate.update("DELETE FROM $tb WHERE $keyCol = ${keyBind(tb, keyCol, id)}")
        }
    }

    /** 键值绑定片段：数值列内联(白名单列名+数值校验), 否则参数化字符串 */
    private fun keyBind(table: String, keyCol: String, id: String): String {
        return when (jdbcTemplate.queryForObject(
            """SELECT data_type FROM information_schema.columns
               WHERE table_schema='public' AND table_name=? AND column_name=?""",
            String::class.java, table, keyCol)) {
            "bigint", "integer", "numeric", "smallint", "double precision", "real" ->
                if (id.toLongOrNull() != null) id  // 数值键须合法数字
                else "'${id.replace("'", "''")}'"
            else -> "'${id.replace("'", "''")}'"
        }
    }

    private fun tablesWithColumn(col: String): List<String> =
        jdbcTemplate.queryForList(
            """SELECT c.table_name FROM information_schema.columns c
               JOIN information_schema.tables t ON t.table_schema = c.table_schema AND t.table_name = c.table_name
               WHERE c.table_schema='public' AND c.column_name=? AND t.table_type='BASE TABLE'
               ORDER BY c.table_name""", String::class.java, col)

    // ---------- 日志与工具 ----------

    /** AB06 单位变更日志（PRC_单位基本信息变更 等价；列中文名取元数据 label） */
    private fun auditAb06(aab001: Long, col: String, label: String, before: String, after: String, operator: String?, aae017: String?, aae019: String?, aae020: String?) {
        val e = AB06()
        e.aab001 = aab001
        setField(e, "baz001", nextSeq("seq_sys_baz001"))
        setField(e, "baz002", nextSeq("seq_sys_baz002"))
        // id 不预置: AB06 @Id @GeneratedValue(SEQUENCE, SEQ_AB06_ID) JPA persist 即 nextval 发号
        // (251 W2 实弹: 手工 nextSeq 预置 id→Hibernate6 判 detached persist 炸
        //  PersistentObjectException, 同文件 auditAc06Field/azba 哨兵路径即留空范式)
        // 原过程 PRC_单位基本信息变更: aae0b1=字段名, aae0b2=列中文注释, aae0b3=旧值, aae0b4=新值
        setField(e, "aae0b1", col)
        setField(e, "aae0b2", label)
        setField(e, "aae0b3", before)
        setField(e, "aae0b4", after)
        setField(e, "aae011", operator)   // 单512: 透传经办(载荷空=null 不造数·ab06.aae011 可空)
        // 单516: 017/019/020 占位归真(修前 TEST_USER_AAE017/019/020 const 造数·回执561 A案
        // 透传裁定)——载荷空=null 不造数(ab06 三键可空考据·ab06 无 aae022 列)。
        setField(e, "aae017", aae017)
        setField(e, "aae019", aae019)
        setField(e, "aae020", aae020)
        setField(e, "aae035", java.time.LocalDateTime.now())
        em.persist(e)
    }

    /** AC06 人员变更日志（AzbaSave/Azbd 的 saveAc06 等价） */
    private fun logAc06(ac01: AC01, op: String?) {
        val e = AC06()
        copyPersonToAc06(ac01, e)
        setField(e, "aae013", op ?: "")
        em.persist(e)
    }

    /** AC06 字段级审计 — 与真实过程 PRC_个人基本信息变更 逐列对齐
     *  (修正: 旧代码调用名 PRC_个人信息变更 少"基本"二字→运行时报错; 真实过程为孤儿, 本实现对齐其语义) */
    private fun auditAc06Field(aac001: Long, col: String, label: String, before: String, after: String, operator: String?, aae017: String?, aae019: String?, aae020: String?) {
        val e = AC06()
        setField(e, "aac001", aac001)
        setField(e, "baz001", nextSeq("seq_sys_baz001"))
        setField(e, "baz002", nextSeq("seq_sys_baz002"))
        setField(e, "aae035", java.time.LocalDateTime.now())   // 审计时间
        setField(e, "aae0b1", col)
        setField(e, "aae0b2", label)
        setField(e, "aae0b3", before)
        setField(e, "aae0b4", after)
        setField(e, "aae011", operator)   // 单512: 透传经办(载荷空=null 不造数·ac06.aae011 可空)
        // 单516: 017/019/020 占位归真(同 auditAb06 形·ac06 三键可空·ac06 无 aae022 列)
        setField(e, "aae017", aae017)
        setField(e, "aae019", aae019)
        setField(e, "aae020", aae020)
        setField(e, "aae036", java.time.LocalDateTime.now())   // 业务时间
        em.persist(e)   // id 由 SEQ_AC06_ID 生成(与过程 SEQ_AC06_ID.NEXTVAL 一致)
    }

    /** Cc0P 操作日志（Cc0pUtil.saveCc0p 等价，acc0p2=操作类型码） */
    private fun logCc0p(ac01: AC01, type: String, message: String) {
        val e = com.jlrc.rcpq.entity.CC0P()
        setField(e, "acc0p2", type)
        setField(e, "aae013", message)
        setField(e, "aac001", ac01.aac001)
        em.persist(e)
    }

    private fun changedCore(orig: AC01, row: Map<String, Any?>): Boolean =
        listOf("aac002", "aac003", "aac004", "aac006").any {
            (fieldOf(orig, it)?.toString() ?: "") != (row[it]?.toString() ?: "")
        }

    private fun row0(e: AC01, col: String) = fieldOf(e, col)

    /** 元数据 label（复用注册表；实体字段→元数据列名同为小写） */
    private fun labelOf(store: String, col: String): String =
        metadataRegistry.meta(store)?.columns?.firstOrNull { it.name == col }?.label ?: col

    @Suppress("UNCHECKED_CAST")
    private inline fun <reified T : Any> toEntity(row: Map<String, Any?>): T =
        objectMapper.convertValue(row.filterKeys { it != "__state" }, T::class.java)

    /** 单510: 双侧均可解析为日期时间时归一比（同值异形→视为相等），否则 false 维持原串比 */
    private fun sameDatetime(a: String, b: String): Boolean {
        val da = parseDatetimeLoose(a) ?: return false
        val db = parseDatetimeLoose(b) ?: return false
        return da == db
    }

    /** 宽容解析: 实体形 'T'、偏移载荷形 '.000+08:00'、空格形 ' .0'、无秒形均可；纯日期等非日期时间形返回 null */
    private fun parseDatetimeLoose(s: String): java.time.LocalDateTime? =
        runCatching { java.time.OffsetDateTime.parse(s.trim()).toLocalDateTime() }.getOrNull()
            ?: runCatching {
                var v = s.trim().replace(' ', 'T')
                if (v.length == 16) v += ":00"
                java.time.LocalDateTime.parse(v.take(19))
            }.getOrNull()

    /** 反射读/写实体属性（元数据列名=属性名，小写一致） */
    private fun fieldOf(obj: Any, name: String): Any? = try {
        obj.javaClass.getMethod(propGet(name)).invoke(obj)
    } catch (e: Exception) {
        null
    }

    private fun setField(obj: Any, name: String, value: Any?) {
        val m = obj.javaClass.methods.firstOrNull { it.name == propSet(name) } ?: return
        val paramType = m.parameterTypes[0]
        val v: Any? = when (paramType) {
            java.lang.Long::class.java -> value?.toString()?.let {
                if (it.contains('.')) it.toDouble().toLong() else it.toLongOrNull() ?: return
            }
            java.time.LocalDate::class.java ->
                if (value is java.time.LocalDateTime) value.toLocalDate()
                else value?.toString()?.let { java.time.LocalDate.parse(it.take(10)) } ?: value
            java.time.LocalDateTime::class.java ->
                if (value is java.time.LocalDate) value.atStartOfDay()
                else value?.toString()?.let {
                    java.time.LocalDateTime.parse(it.replace(" ", "T").take(19))
                } ?: value
            java.math.BigDecimal::class.java -> value?.toString()?.let { java.math.BigDecimal(it) }
            else -> value
        }
        m.invoke(obj, v)
    }

    // 单502: applyRow 空串归一+typed 分支安全形(对齐 TdbeTdblCases.applyRow 同名形)——
    // 修前: 前端 azab 变更页空域 ''-ify 原样上送(unitfile.js loadAzab :302 null→"" +
    // saveAzab :309 Object.assign 零归一), '' 非 null 走裸 LocalDate.parse /
    // LocalDateTime.parse / BigDecimal(v.toString()) 炸 DateTimeParseException /
    // NumberFormatException → 500, azab 变更保存凡含空域必现(@Transactional 回滚零写库)。
    // 旧形考据(铁律10 双证): 旧 Unieap PojoUtil.java:139/:147 非 String 列 ""→null=
    // PropertyUtils.setProperty(null) 清列(非 String 列限定), getValueObj :159 空串不构造
    // 值对象; String 列旧端落 '' 原样(Oracle ''=NULL 落库同为 NULL; PG 区分 ''/NULL,
    // 新端 String 列维持落 '' 现状=有意差异申报)。空域→null 清列(旧同形);
    // 坏值(非空 parse 不动)→跳列保旧(TdbeTdbl 同形 ?: continue·静默跳过在此注留痕申报)。
    // Long 双保险形维持修前形(toLongOrNull 纯形会把 "500.0" 从 500 变跳列=额外行为变更非本单令)。
    private fun applyRow(target: Any, row: Map<String, Any?>) {
        for ((k, v) in row) {
            val getter = target.javaClass.methods.firstOrNull { it.name == propGet(k) } ?: continue
            val setter = target.javaClass.methods.firstOrNull { it.name == propSet(k) } ?: continue
            val pt = setter.parameterTypes[0]
            val vn: Any? = if (v is String && v.isBlank()) null else v // 单502: trim 后空按 null
            val converted: Any? = when {
                vn == null -> null
                pt == java.lang.Long::class.java -> vn.toString().toDoubleOrNull()?.toLong() ?: vn.toString().toLongOrNull()
                pt == java.math.BigDecimal::class.java -> vn.toString().toBigDecimalOrNull() ?: continue
                pt == java.time.LocalDate::class.java ->
                    runCatching { java.time.LocalDate.parse(vn.toString().take(10)) }.getOrNull() ?: continue
                pt == java.time.LocalDateTime::class.java ->
                    runCatching { java.time.LocalDateTime.parse(vn.toString().replace(" ", "T").take(19)) }.getOrNull() ?: continue
                else -> vn.toString()
            }
            try {
                setter.invoke(target, converted)
            } catch (_: Exception) {
            }
        }
    }

    private fun copyPersonToAc01(ac01: AC01, row: Map<String, Any?>) = applyRow(ac01, row)
    private fun copyPersonToAc06(ac01: AC01, e: AC06) {
        // AC06 与 AC01 同名列复制（原 BeanUtil.copyProperties(entityobj, entityobj_Ac06)）
        for (m in ac01.javaClass.methods.filter { it.name.startsWith("get") && it.parameterCount == 0 }) {
            val prop = m.name.removePrefix("get").replaceFirstChar { it.lowercaseChar() }
            val setter = e.javaClass.methods.firstOrNull { it.name == "set${prop.replaceFirstChar { c -> c.uppercaseChar() }}" }
            if (setter != null) {
                try { setter.invoke(e, m.invoke(ac01)) } catch (_: Exception) { /* 类型不匹配的列跳过 */ }
            }
        }
    }

    /** 姓名全拼（pkg_pinyin.prc_create_pinyin 等价；非汉字原样） */
    private fun fullPinyin(name: String?): String? {
        if (name.isNullOrEmpty()) return null
        return buildString {
            for (c in name) append(Pinyin.toPinyin(c.toString(), c.toString()))
        }
    }

    private fun propGet(name: String) = "get${name.replaceFirstChar { it.uppercaseChar() }}"
    private fun propSet(name: String) = "set${name.replaceFirstChar { it.uppercaseChar() }}"

    private fun nextSeq(seq: String): Long =
        jdbcTemplate.queryForObject("SELECT nextval('$seq')", Long::class.java)!!

    companion object {
        /** 试点固定测试用户占位族全池清零终态: TEST_USER_AAE011('9999')=单512 随三引用透传删除;
         *  TEST_USER_AAE017/019/020=单516 随 auditAb06/auditAc06Field 透传形参同刀删除
         *  (回执561 A案裁定·单508 刀③先例)——经办五要素一律网关顶层透传·缺键=null 不造数 */

        /** AC01→TC90 字段同步映射（changeJbxx 原文 30 项，含尾部覆盖语义） */
        val SYNC_FIELDS = listOf(
            "aac005", "aac009", "aac024", "aac033", "aac017", "aac007", "aae00d", "aae008", "atc90r",
            "aab299", "bab305", "aac025", "aac011", "aac181", "aac182", "aac180", "aac015", "aac184",
            "aca111", "aca112", "aac185", "aac014", "bac014", "aae00a", "aac013", "aae00p", "aac006",
        )

        /** 单445 M34 类型门数值族(information_schema.data_type 取值)——旧端 NUMBER 分支对应 */
        val NUMERIC_TYPES = setOf(
            "numeric", "integer", "bigint", "smallint", "double precision", "real",
        )
    }

    private fun syncPersonFields(ac01: AC01, t: TC90) {
        for (f in SYNC_FIELDS) copyProp(ac01, t, f)
        copyProp(ac01, t, "aae005", "aae00c")   // 原文: aae005=aae00c(尾部覆盖)
        copyProp(ac01, t, "atc902", "aae006")
        copyProp(ac01, t, "aae009", "aae009")
        copyProp(ac01, t, "bbb001", "bbb001")
    }

    private fun syncPersonFieldsList(ac01: AC01, t: TC90_LIST) {
        for (f in SYNC_FIELDS) copyProp(ac01, t, f)
        copyProp(ac01, t, "aae005", "aae00c")
        copyProp(ac01, t, "atc902", "aae006")
        copyProp(ac01, t, "aae009", "bbb001")   // 原文: aae009 最终取 bbb001
        copyProp(ac01, t, "aae005", "aae00c")
    }

    private fun copyProp(src: Any, dst: Any, srcProp: String, dstProp: String = srcProp) {
        val v = try { src.javaClass.getMethod(propGet(srcProp)).invoke(src) } catch (_: Exception) { return }
        val setter = dst.javaClass.methods.firstOrNull { it.name == propSet(dstProp) } ?: return
        try { setter.invoke(dst, v) } catch (_: Exception) { }
    }
}
