package com.jlrc.rcpq.service

import com.jlrc.rcpq.service.model.ColumnMeta
import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.stereotype.Component

/**
 * 标准查询执行器（原 PojoMgr.query 的 PG 实现）。
 *
 * 协议决策（docs/xa-module-spec.md §5）：新前端不使用旧 unieap JS 框架，
 * 线格式重新设计为 JSON；服务端语义保真——同 store + 同过滤条件 + 同分页 → 同结果行。
 *
 * 过滤参数（在交互码解析出的 store 上）：
 *   { "<列名>": 值 }                      → 等值
 *   { "<列名>__like": "xx" }              → 包含模糊(LIKE '%xx%'; 单301 T1.1 回旧形——旧
 *                                            DataStore.js:178 like='%v%' 包含, 299 批误作前缀
 *                                            已勘正)
 *   { "<列名>__rlike": "xx" }             → 前缀模糊(LIKE 'xx%'; 单301 T1.1 新增操作符——旧
 *                                            DataStore.js:174 rlike='v%' 前缀, 299 批 rlike→like
 *                                            收敛在 like=前缀时恰等值, like 回包含后须独立通道,
 *                                            挂点 money.js aab004/azba aac003·aac002 已迁移)
 *   { "<列名>__in": "a,b,c" }             → 值域 IN(逗号分值, 按列类型绑定, 上限 50;
 *                                            桥单 120 T6: tdbd/tdad/tdae 三页查询域
 *                                            收敛旧域用——旧 doQuery 硬条件 atb911 in(...) 的
 *                                            同语义通道, 前端随查询腿下发)
 *   { "<列名>__nin": "a,b" }              → NOT IN(同上; tdae atb912<>'1','2')
 *   { "page": 1 }                         → 页码(1起, 默认1)
 *   { "pageSize": 20 }                    → 每页行数(1..200, 默认10)
 *   { "sort": "aae036", "order": "desc" } → 排序列(白名单校验)+方向(缺省 desc, 用户口径
 *                                          '查询按时间倒序最新在前'); 主键升序作次序垫底
 *                                          (同刻度行跨页不重不漏)
 *   { "sort": "aaa802,aae036",            → 多键排序(单311 引擎扩形·306 裁②既立候单): 逗号
 *     "order": "desc,desc" }                分键逐键白名单校验(任一键非法=该键静默丢弃·沿用
 *                                          单键非法列静默丢弃保守面·全非法回退主键序), 方向
 *                                          逐位对应 order 逗号分向(缺位缺省 desc 同现口径·
 *                                          order 单值=广播全键);
 *                                          NULLS LAST 逐键施加(desc 键显式 NULLS LAST·asc
 *                                          键 PG 缺省即 NULLS LAST 同向)=单键形逐键推广;
 *                                          旧源真形=服务端 datastore.xml 非 pages ds.js
 *                                          (306 排序勘正·多键仅 aa80Store_L :123
 *                                          「aaa802 desc,aae036 desc」+aa81Store :131
 *                                          「aaa901,aae036」双升两件); 主键垫底仍缀末
 *   { "__f{i}c/__f{i}o/__f{i}v": ... }    → 组合条件第 i 行(列/操作/值), i 从 0;
 *   { "__join": "and"|"or" }              → 组合条件行间关系(缺省 and), 整组括号后与
 *                                          快捷条件按 AND 外层结合
 *                                          操作集 eq/ne/like/rlike(仅字符串列)/gt/ge/lt/le,
 *                                          值按列 jdbcType 分型绑定, 上限 10 行
 *   { "__fx": JSON [{c,o,v}...] }         → 固定过滤组(单299 池②·A45 扩围): 旧页 doQuery
 *                                          硬拼/活过滤(zzz011=经办/atb911 in 值域/aae100='1')
 *                                          的绑参承接通道——列白名单+操作白名单(eq/ne/like/rlike/
 *                                          gt/ge/lt/le/in/nin)+值绑参(I064 P5 禁直拼红线),
 *                                          每行直入 where 与快捷/组合条件 AND 结合, 行数上限
 *                                          同 MAX_ADV_ROWS; 前端 fixed 配置驱动, 用户不可清
 * 列名以元数据白名单校验（防注入）；排序缺省 = 主键升序（与旧系统一致）。
 */
@Component
class QueryExecutor(private val jdbcTemplate: JdbcTemplate) {

    data class QueryResult(val rows: List<Map<String, Any?>>, val totalCount: Long, val page: Int, val pageSize: Int)

    fun query(table: String, columns: List<ColumnMeta>, pks: List<String>, params: Map<String, String>,
              pageSizeCap: Int = MAX_PAGE_SIZE): QueryResult {
        val validCols = columns.associateBy { it.name }
        val where = mutableListOf<String>()
        val args = mutableListOf<Any>()
        var page = 1
        var pageSize = DEFAULT_PAGE_SIZE
        var sortCol: String? = null
        var orderDesc = true
        // 单311 多键扩形: 逗号分键列表(逐键白名单)+逐位方向表(true=desc)
        var sortKeys: List<String>? = null
        var orderDirs: List<Boolean>? = null
        var joinOr = false
        val advParts = mutableMapOf<Int, MutableMap<String, String>>()
        val fxParts = mutableListOf<Pair<String, List<Any>>>()

        for ((key, value) in params) {
            when {
                key == "page" -> page = value.toIntOrNull()?.coerceAtLeast(1) ?: 1
                key == "pageSize" -> pageSize = value.toIntOrNull()?.coerceIn(1, pageSizeCap) ?: DEFAULT_PAGE_SIZE
                key == "sort" -> {
                    // 单311 多键扩形(306 裁②): 逗号分键逐键白名单(非法键静默丢弃=单键同保守面
                    // ·全非法 takeIf 空→null 回退主键序); 单键形收敛原路径(兼容硬约束=行为逐字不变)
                    sortKeys = value.split(",").map { it.trim() }.filter { it.isNotEmpty() }
                        .take(MAX_SORT_KEYS).filter { validCols.containsKey(it) }.takeIf { it.isNotEmpty() }
                    sortCol = sortKeys?.singleOrNull()
                }
                key == "order" -> {
                    orderDesc = !value.equals("asc", ignoreCase = true)
                    // 方向表: 有逗号逐位对应 sort 键序; 单值广播全键(order="asc" 多键=全升·旧
                    // datastore 双升真形第二表达通道); 未传 order 保持 null=逐键缺省 desc(现口径
                    // ·多键分支 getOrNull ?: true 同兜); 单键路径仍走 orderDesc(=orderDirs[0] 恒等
                    // ·兼容硬约束)
                    orderDirs = value.split(",").map { !it.trim().equals("asc", ignoreCase = true) }
                }
                key == "__join" -> joinOr = value.equals("or", ignoreCase = true)
                key == "__fx" -> parseFx(value, validCols, fxParts)
                ADV_RE.matchEntire(key) != null -> {
                    val m = ADV_RE.matchEntire(key)!!
                    advParts.getOrPut(m.groupValues[1].toInt()) { mutableMapOf() }[m.groupValues[2]] = value
                }
                key.endsWith("__nin") || key.endsWith("__in") -> {
                    // 值域 IN/NOT IN(桥单 120 T6): 逗号分值按列类型绑定; 上限 50 防滥用
                    val neg = key.endsWith("__nin")
                    val col = key.removeSuffix(if (neg) "__nin" else "__in")
                    val meta = validCols[col]
                    val vals = value.split(",").map { it.trim() }.filter { it.isNotEmpty() }.take(MAX_IN_VALUES)
                    if (meta != null && vals.isNotEmpty()) {
                        where += (if (neg) "$col NOT IN (" else "$col IN (") +
                            vals.joinToString(",") { "?" } + ")"
                        vals.forEach { args += typedValue(meta, it) }
                    }
                }
                key.endsWith("__like") -> {
                    // 单301 T1.1: like 回旧形包含 '%v%'(旧 DataStore.js:178; 299 批前缀实现勘正)
                    val col = key.removeSuffix("__like")
                    if (validCols.containsKey(col) && isStringType(validCols[col]!!.jdbcType) && value.isNotEmpty()) {
                        where += "${col} LIKE ?"
                        args += "%$value%"
                    }
                }
                key.endsWith("__rlike") -> {
                    // 单301 T1.1 新增: rlike=前缀 'v%'(旧 DataStore.js:174; 299 批 rlike→like 收敛
                    // 在 like=前缀期恰等值, like 回包含后前缀挂点走此独立通道)
                    val col = key.removeSuffix("__rlike")
                    if (validCols.containsKey(col) && isStringType(validCols[col]!!.jdbcType) && value.isNotEmpty()) {
                        where += "${col} LIKE ?"
                        args += "$value%"
                    }
                }
                validCols.containsKey(key) && value.isNotEmpty() -> {
                    where += "$key = ?"
                    args += typedValue(validCols[key]!!, value)
                }
            }
        }

        // 组合条件(高级筛选): 行间 and/or, 整组括号成一个 where 条目与快捷条件 AND 结合
        val advConds = mutableListOf<Pair<String, Any>>()
        val OPS = mapOf("eq" to "=", "ne" to "<>", "gt" to ">", "ge" to ">=", "lt" to "<", "le" to "<=")
        advParts.toSortedMap().values.take(MAX_ADV_ROWS).forEach { p ->
            val meta = p["c"]?.let { validCols[it] }
            val op = p["o"]; val v = p["v"]
            if (meta != null && !v.isNullOrEmpty()) {
                // 单301 T1.1: like=包含 '%v%'; rlike=前缀 'v%'(均仅字符串列, 同旧 DataStore.js
                // :174/:178 STR 分支语义)
                if ((op == "like" || op == "rlike") && isStringType(meta.jdbcType))
                    advConds += "${p["c"]} LIKE ?" to (if (op == "like") "%$v%" else "$v%")
                else OPS[op]?.let {
                    // 323 净发现①引擎面: 字符串列序比较带 COLLATE "C"=Oracle VARCHAR 二进制序逐字
                    // (旧 createCondition 直拼串全走 BINARY; PG 库 zh_CN.UTF-8 把 '-' 记次级权重,
                    // '0'>'-1' zh_CN=f/C=t 实证 probe323——tb99 '0' 行 82 在册差)。gt/ge/lt/le 才带
                    // (eq/in/like 序无关); 非字符串列不带(数值/日期 COLLATE 非法)。
                    advConds += (if (it in setOf(">", ">=", "<", "<=") && isStringType(meta.jdbcType))
                        "${p["c"]} COLLATE \"C\" $it ?" else "${p["c"]} $it ?") to typedValue(meta, v)
                }
            }
        }
        if (advConds.isNotEmpty()) {
            where += "(" + advConds.joinToString(if (joinOr) " OR " else " AND ") { it.first } + ")"
            advConds.forEach { args += it.second }
        }

        // 固定过滤组(单299 池②·A45 扩围): 每行直入 where(AND 结合)——旧页硬拼/活过滤逐行
        // 对位; in/nin 同 __in 语义, like/rlike 仅字符串列(单301 T1.1: like=包含/rlike=前缀),
        // 值绑参零直拼
        fxParts.forEach { (frag, fa) ->
            where += frag
            fa.forEach { args += it }
        }

        val whereSql = if (where.isEmpty()) "" else " WHERE " + where.joinToString(" AND ")
        val orderSql = when {
            // 多键形(单311): 逐键方向(缺位缺省 desc)+NULLS LAST 逐键施加(desc 显式·asc PG 缺省
            // 同向 NULLS LAST)=单键形逐键推广; 主键垫底仍缀末(跨页不重不漏)
            sortKeys != null && sortKeys!!.size > 1 -> " ORDER BY " + sortKeys!!.mapIndexed { i, c ->
                val dirs = orderDirs
                // 方向三态: 未传=null→逐键缺省 desc(现口径)/单值=广播全键(order="asc" 多键=全升·
                // 旧双升真形第二表达通道)/逗号多位=逐位对应(缺位缺省 desc)。run1 实证: 单值形若
                // 走 getOrNull(i) 键 1 起即落缺省 desc=广播失效(probe311 R7 逮住·已修)
                val desc = when {
                    dirs == null -> true
                    dirs.size == 1 -> dirs[0]
                    else -> dirs.getOrNull(i) ?: true
                }
                "$c ${if (desc) "DESC NULLS LAST" else "ASC"}"
            }.joinToString(", ") + (if (pks.isNotEmpty()) ", " + pks.joinToString(", ") else "")
            sortCol != null -> " ORDER BY $sortCol ${if (orderDesc) "DESC NULLS LAST" else "ASC"}" +
                (if (pks.isNotEmpty()) ", " + pks.joinToString(", ") else "")
            pks.isNotEmpty() -> " ORDER BY " + pks.joinToString(", ")
            else -> ""
        }
        val total = jdbcTemplate.queryForObject("SELECT count(*) FROM $table$whereSql", Long::class.java, *args.toTypedArray())
        val rows = jdbcTemplate.queryForList(
            "SELECT * FROM $table$whereSql$orderSql LIMIT $pageSize OFFSET ${(page - 1) * pageSize}",
            *args.toTypedArray(),
        )
        return QueryResult(rows, total, page, pageSize)
    }

    companion object {
        /** 旧系统 datastore pagesize 常见为 10；xa 元数据里 pagesize 属性待逐 store 接入 */
        const val DEFAULT_PAGE_SIZE = 10

        /** 前端 wb-pager 每页行数选择上限(10/20/50/100, 封顶 200 防全表拖拽) */
        const val MAX_PAGE_SIZE = 200

        /** 组合条件行键形如 __f0c/__f0o/__f0v */
        val ADV_RE = Regex("""^__f(\d+)([cov])$""")

        /** 组合条件行数上限(防滥用) */
        const val MAX_ADV_ROWS = 10

        /** __in/__nin 值域上限(防滥用) */
        const val MAX_IN_VALUES = 50

        /** 多键排序键数上限(单311 防滥用·白名单已防注入, 上限防 ORDER BY 恶意膨胀) */
        const val MAX_SORT_KEYS = 8

        /** __fx 固定过滤组 JSON 解析([{c,o,v} 行]; 恶形整组丢弃=与快捷条件静默丢弃同保守面) */
        private val FX_JSON = com.fasterxml.jackson.databind.ObjectMapper()

        /** 单299 池②·A45 扩围: __fx 行解析——列白名单+操作白名单+值按列分型绑定(禁直拼红线);
         *  操作集含 nn(=列 IS NOT NULL, 299 批新增: 旧 createCondition 直拼串 "comm_2 is not null"
         *  〔tdcba_cont.js:139〕族无条件件的绑参承接——无值谓词, v 允许缺省)
         *  与 nl(=列 IS NULL, 单433 子波2 增补: nn 镜像操作——tdlc_dialog_view4.js:14
         *  "bbb002 is null"(工资有误明细腿)无条件件的绑参承接, 同无值谓词豁免形) */
        private fun parseFx(raw: String, validCols: Map<String, ColumnMeta>,
                            out: MutableList<Pair<String, List<Any>>>) {
            val rows = runCatching {
                @Suppress("UNCHECKED_CAST")
                FX_JSON.readValue(raw, List::class.java) as List<Map<String, Any?>>
            }.getOrNull() ?: return
            val ops = mapOf("eq" to "=", "ne" to "<>", "gt" to ">", "ge" to ">=",
                "lt" to "<", "le" to "<=")
            for (row in rows.take(MAX_ADV_ROWS)) {
                val col = row["c"]?.toString() ?: continue
                val meta = validCols[col] ?: continue
                val op = row["o"]?.toString() ?: "eq"
                val v = row["v"]?.toString() ?: ""
                if (v.isEmpty() && op != "nn" && op != "nl") continue   // nn/nl=无值谓词豁免(v 允许缺省)
                when (op) {
                    "in", "nin" -> {
                        val vals = v.split(",").map { it.trim() }.filter { it.isNotEmpty() }.take(MAX_IN_VALUES)
                        if (vals.isNotEmpty()) out += (if (op == "nin") "$col NOT IN (" else "$col IN (") +
                            vals.joinToString(",") { "?" } + ")" to vals.map { typedValue(meta, it) }
                    }
                    "like" -> if (isStringType(meta.jdbcType)) out += "$col LIKE ?" to listOf<Any>("%$v%")
                    "rlike" -> if (isStringType(meta.jdbcType)) out += "$col LIKE ?" to listOf<Any>("$v%")
                    "nn" -> out += "$col IS NOT NULL" to emptyList<Any>()
                    "nl" -> out += "$col IS NULL" to emptyList<Any>()
                    else -> ops[op]?.let {
                        // 323 净发现①引擎面(同 adv 支注): 字符串列序比较 COLLATE "C"=Oracle 二进制序
                        out += (if (it in setOf(">", ">=", "<", "<=") && isStringType(meta.jdbcType))
                            "$col COLLATE \"C\" $it ?" else "$col $it ?") to listOf<Any>(typedValue(meta, v))
                    }
                }
            }
        }

        private fun isStringType(jdbcType: Int): Boolean =
            jdbcType == java.sql.Types.VARCHAR || jdbcType == java.sql.Types.CHAR

        /**
         * 等值参数按列 jdbcType 分型绑定(2026-11-27, 桥单 013 BC-04 对比中发现的移植缺陷)：
         * 全 String 绑定在 PG 报 "operator does not exist: bigint = character varying"
         * (Oracle 隐式转换宽容, PG 不行——PG 类型漂移铁律同族)。非数值/日期列维持 String;
         * 解析失败回退原串(与 SysImportController.typed 同保守策略)。
         */
        private fun typedValue(meta: ColumnMeta, value: String): Any =
            when (meta.jdbcType) {
                java.sql.Types.BIGINT, java.sql.Types.INTEGER, java.sql.Types.SMALLINT,
                java.sql.Types.TINYINT -> value.toLongOrNull() ?: value
                java.sql.Types.NUMERIC, java.sql.Types.DECIMAL, java.sql.Types.FLOAT,
                java.sql.Types.REAL, java.sql.Types.DOUBLE ->
                    value.toBigDecimalOrNull() ?: value
                java.sql.Types.TIMESTAMP, java.sql.Types.TIME ->
                    // 单433 子波2 tdlc tab1 atb96x 当日窗实弹发现: 带时分秒值("yyyy-MM-dd HH:mm:ss"
                    // ·funds.js _now()=旧 getCurrentDBTime 预填族)走 Date.valueOf 抛异常回退 String
                    // 绑定→PG timestamp 比较炸 500——先 Timestamp.valueOf(完整形)再 Date.valueOf
                    // (纯日期形)再原串, 与 SysImportController.typed 同保守策略
                    runCatching { java.sql.Timestamp.valueOf(value) }.getOrDefault(
                        runCatching { java.sql.Date.valueOf(value) }.getOrDefault(value))
                java.sql.Types.DATE ->
                    // 元数据 DATE(91) 标注+PG timestamp 实存列族单433 子波2 tdlc tab1 atb96x 实弹
                    // (旧 Oracle DATE 本含时间·MetaDataBean 导出标 91·旧侧 createCondition 直拼不走
                    // jdbc 绑定故无此撞)——带时分秒值 Date.valueOf 抛后兜 Timestamp.valueOf, 纯日期
                    // 形仍走 Date.valueOf, 解析失败回退原串同保守
                    runCatching { java.sql.Date.valueOf(value) }.getOrDefault(
                        runCatching { java.sql.Timestamp.valueOf(value) }.getOrDefault(value))
                else -> value
            }
    }
}
