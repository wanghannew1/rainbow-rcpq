package com.jlrc.rcpq.service.td

import com.fasterxml.jackson.databind.ObjectMapper
import com.jlrc.rcpq.entity.TC9U
import jakarta.persistence.EntityManager
import java.util.concurrent.ConcurrentHashMap
import jakarta.persistence.PersistenceContext
import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.stereotype.Component
import org.springframework.transaction.annotation.Transactional
import org.springframework.transaction.interceptor.TransactionAspectSupport

/**
 * td/c 7d: 批删克隆家族参数化合并(tdca/tdcae/tdcaj) + tdcl AA97 修改保存。
 *
 * - tdca: TC9W_BP03 按 aae002 批删(delete/delete1 同语义)
 * - tdcae: TC9U_BP02 按(年月, aaa100, 户头) / TC9U_BP03 按(年月, 区划, 户头)
 * - tdcaj: TC9W_BP02 按(年月, 户头, 区划) + doSave TC9U.aaa004→TC90.AAA004 联动
 * - tdcl: AA97 整行修改保存(aa97Store_mod)
 * 键类型纪律: aae002/aaa030/aae001 为 numeric, aaa020/aaa100 为 varchar。
 */
@Component
class TdcBatchCases(
    private val jdbcTemplate: JdbcTemplate,
    private val objectMapper: ObjectMapper,
) {
    @PersistenceContext
    lateinit var em: EntityManager

    /** 列类型缓存(information_schema 权威, numeric→数值绑定避免 varchar=numeric 500) */
    private val colTypes = ConcurrentHashMap<String, String>()
    private fun typeOf(table: String, col: String): String = colTypes.computeIfAbsent("$table.$col") {
        jdbcTemplate.queryForObject(
            "SELECT data_type FROM information_schema.columns WHERE table_name=? AND column_name=?",
            String::class.java, table, col.lowercase()) ?: "character varying"
    }

    /** 列名白名单缓存(单505 L43·information_schema 与 typeOf 同源·全小写集)。
     *  MetadataRegistry 仅 xa 9 store 不含 aa97/tc9w_bp 族=不可用源(考据如实注·认领件 §二.1)。 */
    private val colCache = ConcurrentHashMap<String, Set<String>>()
    private fun colsOf(table: String): Set<String> = colCache.computeIfAbsent(table) {
        jdbcTemplate.query(
            "SELECT column_name FROM information_schema.columns WHERE table_name=?",
            { rs, _ -> rs.getString(1) }, table).toSet()
    }

    /** L43 列名白名单门(单505): 客户端键原样内插 SQL 列名=列名注入面; 旧防线=bindCol→
     *  typeOf queryForObject 0 行先抛 EmptyResultDataAccessException(实参先求值=写从未执行·
     *  零残留=偶然防线非显式设计·probe_l43 fb-r4 10/0 定谳)→500 裸栈非网关三类接收面。
     *  越界键→ConvException 既有 catch→-30001 信封(L47② 同法·472b/497 先例形)。
     *  大写键折叠放行(未加引号标识符 PG 折小写=既有行为不变·probe WX 腿锚)。 */
    private fun guardCols(table: String, keys: Collection<String>) {
        val bad = keys.filter { it.lowercase() !in colsOf(table) }
        if (bad.isNotEmpty()) throw ConvException("未登记列键: ${bad.joinToString(",")}")
    }

    // 475/L47② 值面守卫(档案 §7.1② 修=校验面非 0 兜底·纯新代码面无旧锚判性注记):
    // numeric 列 null→NULL 绑定(旧 JSP 类型化通道空输入→null·推断锚), 垃圾串→显式报错
    // (ConvException 由 delete/saveAa97 捕获转 error/code=-30001 信封=472 L47⑤ 网关错误通道
    // 先例形); 原 `?: 0L` 链尾兜底=垃圾静默落 0(L47 §六② 铁律3 族·probe_l43 B 腿实证)。
    // 列名白名单注入面属 L43 档另批(本批只动值面·不互踩)。
    private class ConvException(val msg: String) : Exception(msg)

    private fun bindCol(table: String, k: String, v: String?): Any? = when (typeOf(table, k)) {
        "numeric", "bigint", "integer", "smallint" ->
            if (v == null) null
            else v.toBigDecimalOrNull() ?: throw ConvException("${k}格式不正确(ORA-01722)")
        else -> v
    }

    fun delete(table: String, keys: Map<String, String>): Map<String, Any?> =
        try {
            // 单505 同族同刀(申报节: 四调用点 tdca/tdcae×2/tdcaj 网关硬编键名全内部常量
            // =外部仅达值面零实害·本门=加固非修缺; 防未来调用点引入外部键面)。
            guardCols(table, keys.keys)
            val ks = keys.entries.joinToString(" AND ") { "${it.key}=?" }
            val args = keys.entries.map { bindCol(table, it.key, it.value) }.toTypedArray()
            val n = jdbcTemplate.update("DELETE FROM $table WHERE $ks", *args)
            mapOf("table" to table, "deleted" to n)
        } catch (e: ConvException) {
            mapOf("error" to e.msg, "code" to -30001)
        }

    /** tdcaj doSave: TC9U 公积金户头编号联动 */
    @Transactional
    fun doSaveTc9u(tc9uRow: Map<String, Any?>): Map<String, Any?> {
        val tc9u = objectMapper.convertValue(tc9uRow.filterKeys { it != "__state" }, TC9U::class.java)
        val atc9u0 = tc9u.atc9u0 ?: throw IllegalArgumentException("缺少 atc9u0")
        val before = jdbcTemplate.queryForObject(
            "SELECT aaa004 FROM tc9u WHERE atc9u0=?", String::class.java, atc9u0)
        var synced = 0
        if (before != tc9u.aaa004) {
            synced = jdbcTemplate.update(
                "UPDATE tc90 SET aaa004=? WHERE atc900=?", tc9u.aaa004, tc9u.atc900)
        }
        em.merge(tc9u)
        return mapOf("atc9u0" to atc9u0, "tc90Synced" to synced)
    }

    /** tdcl update: AA97 整行修改保存(475/L47②: 空值→NULL 绑定·垃圾→ConvException 整批回滚转信封) */
    @Transactional
    fun saveAa97(aa97Row: Map<String, Any?>): Map<String, Any?> {
        try {
            val fields = aa97Row.filterKeys { it != "__state" }
            // 单505 L43 列名白名单门: 覆盖 INSERT(:下 cols 内插)/UPDATE(:下 SET $k 内插)
            // 双路·前置拒(修后 A3 混合键腿=合法列零触碰·pre 形靠整批回滚同保证)。
            guardCols("aa97", fields.keys)
            val keys = listOf("aae001", "aac001")
            for (k in keys) if (fields[k] == null) throw IllegalArgumentException("缺少 $k")
            // 472b/497(475 §五候裁点·495 签收函批准): 裸 toLong() NFE 500 裸栈→ConvException
            // 入既有 catch 信封通道(475② 同法·ORA-01722 文案族)。
            val aae001 = fields["aae001"].toString().toLongOrNull()
                ?: throw ConvException("aae001格式不正确(ORA-01722)")
            val aac001 = fields["aac001"].toString().toLongOrNull()
                ?: throw ConvException("aac001格式不正确(ORA-01722)")
            val current = jdbcTemplate.query(
                "SELECT 1 FROM aa97 WHERE aae001=? AND aac001=?", { rs, _ -> rs.getInt(1) },
                aae001, aac001).firstOrNull()
            if (current == null) {
                // 无既有行: 按元数据列全量插入
                val cols = fields.keys.toList()
                val placeholders = cols.joinToString(",") { "?" }
                jdbcTemplate.update(
                    "INSERT INTO aa97 (${cols.joinToString(",")}) VALUES ($placeholders)",
                    *cols.map { bindCol("aa97", it, fields[it]?.toString()?.takeIf { s -> s.isNotBlank() }) }
                        .toTypedArray())
                return mapOf("saved" to "inserted")
            }
            for ((k, v) in fields) {
                if (k in keys) continue
                jdbcTemplate.update("UPDATE aa97 SET $k=? WHERE aae001=? AND aac001=?",
                    bindCol("aa97", k, v?.toString()?.takeIf { s -> s.isNotBlank() }), aae001, aac001)
            }
            return mapOf("saved" to "updated")
        } catch (e: ConvException) {
            TransactionAspectSupport.currentTransactionStatus().setRollbackOnly() // UPDATE 逐列中炸→半程回滚
            return mapOf("error" to e.msg, "code" to -30001)
        }
    }
}
