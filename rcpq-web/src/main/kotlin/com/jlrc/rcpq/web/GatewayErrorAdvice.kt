package com.jlrc.rcpq.web

import com.fasterxml.jackson.databind.JsonMappingException
import com.fasterxml.jackson.databind.exc.InvalidFormatException
import org.springframework.dao.DataIntegrityViolationException
import org.springframework.http.HttpStatus
import org.springframework.http.converter.HttpMessageNotReadableException
import org.springframework.web.bind.annotation.ExceptionHandler
import org.springframework.web.bind.annotation.ResponseStatus
import org.springframework.web.bind.annotation.RestControllerAdvice

/**
 * 网关错误面（桥单 20261204-127 T1 第③面）。
 *
 * 修复前失败路径以 Boot 默认错误体收场：HTTP 500 + {"status":500,"error":"Internal Server Error",
 * "path":...}——字段与原因不可见（124 §五.1 E1 实测体）。本面只接管三类可定位异常：
 *   - 反序列化（@RequestBody 不成形 / UpdateExecutor.updateValue 字段撞型）→ 400/-30002
 *   - 数据库约束冲突（唯一键/数值溢出/长度溢出，即桥单「FK/类型错」类真实失败）→ 400/-30003
 * 其余异常维持原 500 面不变：proc 网关忠实报错信封（appCode）与 bc67 依赖的 5xx 透传面
 * （ORA-01403 逃逸走 DataAccessException 族）均不经本三类，不受影响。
 *
 * 事务边界配套（UpdateExecutor.execute rollbackFor=Exception，桥单 127）：失败先整批回滚
 * 再落本错误面，500 前不再有部分提交残留。
 */
@RestControllerAdvice
class GatewayErrorAdvice {

    @ExceptionHandler(HttpMessageNotReadableException::class, JsonMappingException::class)
    @ResponseStatus(HttpStatus.BAD_REQUEST)
    fun badJson(e: Exception): Map<String, Any?> = when (e) {
        is HttpMessageNotReadableException ->
            mapOf("error" to ("请求体不可解析: " + (e.mostSpecificCause.message?.take(180) ?: "格式错误")),
                "code" to -30002)
        is JsonMappingException -> mapOf("error" to jsonFieldMessage(e), "code" to -30002)
        else -> mapOf("error" to (e.message ?: "请求体不可解析"), "code" to -30002)
    }

    @ExceptionHandler(DataIntegrityViolationException::class)
    @ResponseStatus(HttpStatus.BAD_REQUEST)
    fun constraint(e: DataIntegrityViolationException): Map<String, Any?> = mapOf(
        "error" to ("数据库约束冲突: " +
            (e.mostSpecificCause.message?.lineSequence()?.firstOrNull()?.take(200) ?: "约束校验未过")),
        "code" to -30003)

    /** 撞型错误定位：字段链取末段字段名（如 TB90["atb906"] → atb906），附期望类型与实际值。 */
    private fun jsonFieldMessage(e: JsonMappingException): String {
        val field = e.path.lastOrNull()?.fieldName
        val ife = e as? InvalidFormatException
        return when {
            field != null && ife != null ->
                "字段 $field 类型不符(期望 ${ife.targetType.simpleName}, 实际值 '${ife.value?.toString()?.take(60)}')"
            field != null -> "字段 $field 反序列化失败: ${e.originalMessage?.take(140)}"
            else -> "字段类型不符: ${e.originalMessage?.take(180)}"
        }
    }
}
