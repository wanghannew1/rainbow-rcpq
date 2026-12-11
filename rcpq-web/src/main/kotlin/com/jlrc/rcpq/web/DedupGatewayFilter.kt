package com.jlrc.rcpq.web

import com.fasterxml.jackson.databind.JsonNode
import com.fasterxml.jackson.databind.ObjectMapper
import com.fasterxml.jackson.databind.node.ObjectNode
import jakarta.servlet.FilterChain
import jakarta.servlet.ReadListener
import jakarta.servlet.ServletInputStream
import jakarta.servlet.http.HttpServletRequest
import jakarta.servlet.http.HttpServletRequestWrapper
import jakarta.servlet.http.HttpServletResponse
import org.springframework.core.annotation.Order
import org.springframework.stereotype.Component
import org.springframework.web.filter.OncePerRequestFilter
import java.io.ByteArrayInputStream
import java.nio.charset.StandardCharsets
import java.security.MessageDigest
import java.util.concurrent.ConcurrentHashMap

/**
 * CC-4 网关防重复提交（单375 T4·单367 §四）。形制=Spring 栈内 OncePerRequestFilter（零新外部组件）。
 *
 * 判定域（先申报后实施·申报报桥 2026-12-11·回执 376 随附）：
 * 去重键 = SHA-256( requestURI ‖ 操作员 ‖ 规范化请求体 )
 *  - 操作员 = body 键序 aae011 → prm_aae011 → bae011 → 缺失 "unknown"
 *    （/proc 参数形 prm_aae011 / /interaction 整行 aae011 / wb push 顶层 aae011 三形全覆盖）
 *  - 规范化请求体 = JSON 对象键递归排序+紧凑化（同载荷异键序同键）；非 JSON 原文兜底
 *  - 碰撞面 = 同端点+同操作员+同载荷「三者同时并发在途」才拒——恰=双击/重放面
 *
 * 作用面：仅 POST 且 ①/proc/{name}（业务过程）②/interaction/{单段码}（行编辑保存）。
 * 排除：GET 全部（查询零副作用）·/interaction/export-csv（导出）·/{code}/validate（只读校验深路径）·
 * /wb、/import、/sync 三族（不在两网关面）。
 *
 * 窗口语义：仅并发在途（in-flight）——putIfAbsent 登记，第一请求完成 finally 移除，60s 陈旧清扫兜底。
 * 非幂等持久窗口：完成后重放放行（治双击并发；事后重放属 CC-2 读回校验域·如实申报）。
 * 正常单人操作零影响：顺序时序下第一请求 finally 移除后才可能有第二请求→键已空→零触发。
 *
 * 拒绝行为（新拟报文如实申报非移植）：HTTP 200 +
 *   proc 形 {"appCode":-1,"errMsg":"操作正在处理中，请勿重复提交","code":-30051}
 *   interaction 形 {"error":"操作正在处理中，请勿重复提交","code":-30051}
 * （-30051 与 CC-2 读回冲突 -30001 区分）；audit 留痕（铁律8）。
 */
@Component
@Order(1)
class DedupGatewayFilter(
    private val audit: AuditLog,
    private val om: ObjectMapper,
) : OncePerRequestFilter() {

    companion object {
        /** 在途登记陈旧兜底（finally 理论不可达面防御）：60s 后放行 */
        private const val STALE_MS = 60_000L
        /** 拒绝码：网关防重复提交（与 CC-2 读回冲突 -30001 区分） */
        private const val CODE = -30051
        private const val MSG = "操作正在处理中，请勿重复提交"
    }

    /** 键 → 首达时刻（在途登记·完成即移除） */
    private val inflight = ConcurrentHashMap<String, Long>()

    override fun shouldNotFilter(request: HttpServletRequest): Boolean {
        if (request.method != "POST") return true
        val seg = request.requestURI.split('/').filter { it.isNotEmpty() }
        return when {
            seg.size >= 2 && seg[0] == "proc" -> false
            seg.size == 2 && seg[0] == "interaction" && seg[1] != "export-csv" -> false
            else -> true
        }
    }

    override fun doFilterInternal(
        request: HttpServletRequest,
        response: HttpServletResponse,
        chain: FilterChain,
    ) {
        val body = try {
            request.inputStream.readBytes()
        } catch (e: Exception) {
            ByteArray(0)
        }
        val text = String(body, StandardCharsets.UTF_8)
        val op = extractOp(text)
        val key = sha256("${request.requestURI}|$op|${canon(text)}")
        val now = System.currentTimeMillis()
        inflight.entries.removeIf { now - it.value > STALE_MS } // 陈旧兜底清扫
        if (inflight.putIfAbsent(key, now) != null) {
            audit.log(op, "dedup:reject", request.requestURI,
                "并发在途重复提交拦截(key尾8=${key.takeLast(8)})")
            response.status = 200
            response.contentType = "application/json;charset=UTF-8"
            val face = if (request.requestURI.startsWith("/proc/")) {
                mapOf("appCode" to -1, "errMsg" to MSG, "code" to CODE)
            } else {
                mapOf("error" to MSG, "code" to CODE)
            }
            response.writer.write(om.writeValueAsString(face))
            return
        }
        try {
            chain.doFilter(BufferedRequestWrapper(request, body), response)
        } finally {
            inflight.remove(key) // 在途窗口=第一请求生命周期（顺序重发零影响）
        }
    }

    /** 操作员提取（判定域申报：body 键序 aae011 → prm_aae011 → bae011 → 缺失 unknown） */
    private fun extractOp(body: String): String {
        if (body.isBlank()) return "unknown"
        return try {
            val n = om.readTree(body)
            listOf("aae011", "prm_aae011", "bae011").firstNotNullOfOrNull { k ->
                (n as? ObjectNode)?.get(k)?.takeIf { !it.isNull }?.asText()
            } ?: "unknown"
        } catch (e: Exception) {
            "unknown"
        }
    }

    /** 请求体规范化（碰撞面申报：JSON 键递归排序+紧凑化；非 JSON 原文） */
    private fun canon(body: String): String = try {
        canonNode(om.readTree(body))
    } catch (e: Exception) {
        body
    }

    private fun canonNode(n: JsonNode): String = when {
        n.isObject -> n.fields().asSequence().sortedBy { it.key }
            .joinToString(",", "{", "}") { f -> om.writeValueAsString(f.key) + ":" + canonNode(f.value) }
        n.isArray -> n.toList().joinToString(",", "[", "]") { canonNode(it) }
        else -> n.toString()
    }

    private fun sha256(s: String): String =
        MessageDigest.getInstance("SHA-256").digest(s.toByteArray(StandardCharsets.UTF_8))
            .joinToString("") { "%02x".format(it) }

    /** 全量缓存请求体包装器：过滤器已消费原始流，供下游 @RequestBody 重读 */
    private class BufferedRequestWrapper(
        request: HttpServletRequest,
        private val body: ByteArray,
    ) : HttpServletRequestWrapper(request) {
        override fun getInputStream(): ServletInputStream = object : ServletInputStream() {
            private val buf = ByteArrayInputStream(body)
            override fun read(): Int = buf.read()
            override fun available(): Int = buf.available()
            override fun isFinished(): Boolean = buf.available() == 0
            override fun isReady(): Boolean = true
            override fun setReadListener(l: ReadListener?) {}
        }
        override fun getContentLength(): Int = body.size
        override fun getContentLengthLong(): Long = body.size.toLong()
    }
}
