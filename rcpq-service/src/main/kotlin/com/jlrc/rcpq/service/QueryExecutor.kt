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
 *   { "<列名>__like": "xx" }              → 前缀模糊(LIKE 'xx%')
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
 *   { "__f{i}c/__f{i}o/__f{i}v": ... }    → 组合条件第 i 行(列/操作/值), i 从 0;
 *   { "__join": "and"|"or" }              → 组合条件行间关系(缺省 and), 整组括号后与
 *                                          快捷条件按 AND 外层结合
 *                                          操作集 eq/ne/like(仅字符串列)/gt/ge/lt/le,
 *                                          值按列 jdbcType 分型绑定, 上限 10 行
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
        var joinOr = false
        val advParts = mutableMapOf<Int, MutableMap<String, String>>()

        for ((key, value) in params) {
            when {
                key == "page" -> page = value.toIntOrNull()?.coerceAtLeast(1) ?: 1
                key == "pageSize" -> pageSize = value.toIntOrNull()?.coerceIn(1, pageSizeCap) ?: DEFAULT_PAGE_SIZE
                key == "sort" -> sortCol = value.takeIf { validCols.containsKey(it) }
                key == "order" -> orderDesc = !value.equals("asc", ignoreCase = true)
                key == "__join" -> joinOr = value.equals("or", ignoreCase = true)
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
                    val col = key.removeSuffix("__like")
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
                if (op == "like" && isStringType(meta.jdbcType)) advConds += "${p["c"]} LIKE ?" to "$v%"
                else OPS[op]?.let { advConds += "${p["c"]} $it ?" to typedValue(meta, v) }
            }
        }
        if (advConds.isNotEmpty()) {
            where += "(" + advConds.joinToString(if (joinOr) " OR " else " AND ") { it.first } + ")"
            advConds.forEach { args += it.second }
        }

        val whereSql = if (where.isEmpty()) "" else " WHERE " + where.joinToString(" AND ")
        val orderSql = when {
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
                java.sql.Types.DATE, java.sql.Types.TIMESTAMP, java.sql.Types.TIME ->
                    runCatching { java.sql.Date.valueOf(value) }.getOrDefault(value)
                else -> value
            }
    }
}
