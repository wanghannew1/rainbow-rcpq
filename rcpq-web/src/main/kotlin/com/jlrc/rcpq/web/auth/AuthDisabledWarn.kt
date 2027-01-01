package com.jlrc.rcpq.web.auth

import jakarta.annotation.PostConstruct
import org.slf4j.LoggerFactory
import org.springframework.beans.factory.annotation.Value
import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty
import org.springframework.stereotype.Component

/**
 * 守卫关启动 WARN 行(单585·改②连带①): wb.auth.enabled 自 575 形「缺省关」翻转为
 * secure-by-default「缺省开」(AuthFilter matchIfMissing=true)后, 守卫关=显式 opt-out
 * 形态, 启动时打 WARN 便于识别(本地 18081/电池舰队实例·.70 生产形态恒守卫开不触发)。
 * 端口取 server.port(SERVER_PORT env/--server.port 两种启动形均绑定)。
 */
@Component
@ConditionalOnProperty(name = ["wb.auth.enabled"], havingValue = "false")
class AuthDisabledWarn(
    @Value("\${server.port:8080}") private val port: Int,
) {
    private val log = LoggerFactory.getLogger(AuthDisabledWarn::class.java)

    @PostConstruct
    fun warn() {
        log.warn(
            "登录守卫已关闭(wb.auth.enabled=false)·实例端口={}——仅限本地验证/电池实例使用(单585 改② secure-by-default 翻转后的显式 opt-out 形)",
            port)
    }
}
