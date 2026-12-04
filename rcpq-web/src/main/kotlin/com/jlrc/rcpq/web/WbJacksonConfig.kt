package com.jlrc.rcpq.web

import com.fasterxml.jackson.core.JsonParser
import com.fasterxml.jackson.core.JsonToken
import com.fasterxml.jackson.databind.DeserializationContext
import com.fasterxml.jackson.databind.JsonDeserializer
import org.springframework.boot.autoconfigure.jackson.Jackson2ObjectMapperBuilderCustomizer
import org.springframework.context.annotation.Bean
import org.springframework.context.annotation.Configuration
import java.time.LocalDate
import java.time.LocalDateTime
import java.time.OffsetDateTime
import java.time.ZoneId

/**
 * update 通道反序列化容忍面（桥单 20261204-127 T1，2026-12-04）。
 *
 * 毒源链（回执 124 §五.1 实证，work/app120.log:25517）：
 *   查询腿 QueryExecutor.queryForList 返回 java.sql.Timestamp/Date 原始 JDBC 对象，
 *   Jackson 序列化（application.yml spring.jackson.time-zone=Asia/Shanghai +
 *   Boot 默认 WRITE_DATES_AS_TIMESTAMPS=false）产出 "yyyy-MM-ddTHH:mm:ss.SSS+08:00"；
 *   前端整行回传（UpdateExecutor 既有协议：rows 整行 + __state modified）时该串撞实体
 *   LocalDate/LocalDateTime 字段 → LocalDateDeserializer 默认只认 yyyy-MM-dd →
 *   InvalidFormatException → HTTP 500（栈证据 app120.log UpdateExecutor.kt:78 updateValue）。
 *
 * 方案论证（桥单 T1 ①vs② 择①）：
 *   - ②前端回传前剥离服务端生成字段=每页 save 面各自维护字段白名单，124 波 saveDlg3
 *     最小字段集规避已证不可推广（通道契约=整行回传，逐页收敛=回归面全量重验）；
 *   - ①Jackson 层容忍=根修：查询腿产出的形状本就是本系统自己序列化的合法输出，
 *     把它定义为 update 通道合法输入即闭环；对全局 ObjectMapper 生效（updateValue/
 *     convertValue 与 @RequestBody 同用一只），所有整行回传流一次性免疫。
 *   查询腿序列化形状不动（网格展示与全部 e2e 断言依赖 +08:00 形状），写侧单向容忍。
 *
 * 覆盖面：实体字段类型普查 906 LocalDate + 414 LocalDateTime（零 java.util.Date/LocalTime），
 * 故只挂两类 deserializer；经 Jackson2ObjectMapperBuilder.deserializerByType 注册
 * （在 JavaTimeModule 之后应用=覆写默认实现，不动模块注册面）。
 */
@Configuration
class WbJacksonConfig {

    @Bean
    fun wbTolerantJsr310(): Jackson2ObjectMapperBuilderCustomizer =
        Jackson2ObjectMapperBuilderCustomizer { b ->
            b.deserializerByType(LocalDate::class.java, LocalDateTolerant)
                .deserializerByType(LocalDateTime::class.java, LocalDateTimeTolerant)
        }
}

/** 统一失败面：抛 InvalidFormatException 族（ctxt.weirdStringException），
 *  走 GatewayErrorAdvice -30002 通道；由外层 BeanDeserializer 补 reference chain。 */
private fun weird(ctxt: DeserializationContext, target: Class<*>, value: String): Nothing =
    throw ctxt.weirdStringException(value, target, "不是可识别的日期/时间串")

/**
 * LocalDate 容忍读取：
 *   "2026-01-05"（ISO，原默认路径）
 *   "2026-01-05T00:00:00[.SSS][+08:00|Z]"（查询腿 offset 形状 → 取日期段）
 *   "2026-01-05 00:00:00..."（空格分隔 → 取日期段）
 * 纯日期解析优先，保住对真正乱串的报错行为（探针 e2e_bc127 §2 依赖）。
 */
object LocalDateTolerant : JsonDeserializer<LocalDate>() {
    private val DATE_HEAD = Regex("""^(\d{4})-(\d{1,2})-(\d{1,2})([T ].*)?$""")

    override fun deserialize(p: JsonParser, ctxt: DeserializationContext): LocalDate? {
        if (p.currentToken() == JsonToken.VALUE_NULL) return null
        val s = p.valueAsString?.trim() ?: return null
        if (s.isEmpty()) return null
        runCatching { return LocalDate.parse(s) }
        val m = DATE_HEAD.matchEntire(s) ?: weird(ctxt, LocalDate::class.java, s)
        return LocalDate.of(m.groupValues[1].toInt(), m.groupValues[2].toInt(), m.groupValues[3].toInt())
    }
}

/**
 * LocalDateTime 容忍读取：
 *   "2026-01-05T00:00:00[.SSS]"（ISO 本地，原默认路径）
 *   "2026-01-05 00:00:00"（空格分隔）
 *   "2026-01-05T00:00:00.000+08:00"（查询腿 offset 形状 → 换算东八区墙钟，
 *      与 spring.jackson.time-zone=Asia/Shanghai 同源；Z 串按 UTC→+08 换算，语义为还原本系统自己的序列化）
 *   "2026-01-05"（纯日期 → 当日 00:00）
 */
object LocalDateTimeTolerant : JsonDeserializer<LocalDateTime>() {
    private val SH = ZoneId.of("Asia/Shanghai")

    override fun deserialize(p: JsonParser, ctxt: DeserializationContext): LocalDateTime? {
        if (p.currentToken() == JsonToken.VALUE_NULL) return null
        val s = p.valueAsString?.trim() ?: return null
        if (s.isEmpty()) return null
        runCatching { return LocalDateTime.parse(s) }
        runCatching { return LocalDateTime.parse(s.replace(' ', 'T')) }
        runCatching { return OffsetDateTime.parse(s).atZoneSameInstant(SH).toLocalDateTime() }
        runCatching { return LocalDate.parse(s).atStartOfDay() }
        weird(ctxt, LocalDateTime::class.java, s)
    }
}
