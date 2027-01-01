package com.jlrc.rcpq.web.auth

import jakarta.servlet.FilterChain
import jakarta.servlet.http.HttpServletRequest
import jakarta.servlet.http.HttpServletResponse
import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty
import org.springframework.core.annotation.Order
import org.springframework.stereotype.Component
import org.springframework.web.filter.OncePerRequestFilter
import java.net.URLEncoder

/**
 * 登录守卫(单575·服务端守卫=有意差异·候否决点 B): 旧系统 LG-005=无页面级鉴权
 * (108 页直挂 200, bugs-legacy 在档), 新侧补齐——候用户否决则本 Bean 不注册
 * (wb.auth.enabled=false)=回落仅菜单可见性过滤形态, 前端 /auth/me 401 自动退回
 * 无守卫行为(零回归)。
 *
 * 作用面(开启时):
 *  - API 五族 /proc /interaction /import /sync /wb → 未登录 401 JSON
 *    {"error":"未登录或会话已过期","code":-401}(api.js post() 抛 Error(b.error) 可读面)
 *  - 页面 / 与 /index.html → 未登录 302 /login.html?next=<原 URL 编码>(LG-001 对照:
 *    旧侧 terminal_redirect 404 缺陷不复刻, 新侧重定向合法落地页)
 *    已登录但 tab 不在授权页组 → 302 /index.html?denied=<tab>(前端拒绝卡; 服务端拦页·
 *    同参数 denied 放行防重定向环)
 *  - 放行面: /auth 端点族(登录自管 401)、/login.html、静态资源 /js /vendor /icon
 *    (登录页自身依赖)、其余(favicon 等)
 *
 * 排序: @Order(0) 先于 DedupGatewayFilter(@Order(1))——未登录请求先 401, 不进防重键计算。
 */
@Component
@Order(0)
// 单585 改②(secure by default): 缺省旗翻转——配置缺席(matchIfMissing=true)即守卫开,
// 显式 wb.auth.enabled=false 才守卫关(回落仅菜单可见性过滤形态)。575 形(缺省关)
// 曾以 18081 形靠缺省; 翻转后守卫关实例(18081/电池)须显式传 --wb.auth.enabled=false
// (deploy_oneclick.sh WB_AUTH_ENABLED=false·启动 WARN 行=AuthDisabledWarn 自证)。
@ConditionalOnProperty(name = ["wb.auth.enabled"], havingValue = "true", matchIfMissing = true)
class AuthFilter : OncePerRequestFilter() {

    private fun user(r: HttpServletRequest): AuthUser? =
        r.getSession(false)?.getAttribute(SESSION_KEY) as? AuthUser

    private fun isApi(path: String): Boolean = API_PREFIXES.any { path.startsWith(it) }
    private fun isPage(path: String): Boolean = path == "/" || path == "/index.html"

    override fun shouldNotFilter(request: HttpServletRequest): Boolean {
        val p = request.requestURI
        return !(isApi(p) || isPage(p))
    }

    override fun doFilterInternal(
        request: HttpServletRequest,
        response: HttpServletResponse,
        chain: FilterChain,
    ) {
        val path = request.requestURI
        val u = user(request)
        if (u == null) {
            if (isApi(path)) {
                response.status = 401
                response.contentType = "application/json;charset=UTF-8"
                response.writer.write("""{"error":"未登录或会话已过期","code":-401}""")
                return
            }
            // 页面未登录 → 登录页(带 next 回跳; LG-001 旧 terminal_redirect 404 不复刻)
            val next = path + (request.queryString?.let { "?$it" } ?: "")
            response.sendRedirect("/login.html?next=" + URLEncoder.encode(next, "UTF-8"))
            return
        }
        // 已登录页面访问: 深链 tab 授权校验(deny 卡重定向; denied 回参放行防环)
        if (isPage(path)) {
            val tab = request.getParameter("tab")
            val denied = request.getParameter("denied")
            if (!tab.isNullOrBlank() && denied == null && tab !in u.pages) {
                response.sendRedirect("/index.html?denied=" + URLEncoder.encode(tab, "UTF-8"))
                return
            }
        }
        chain.doFilter(request, response)
    }

    companion object {
        const val SESSION_KEY = "auth.user"
        private val API_PREFIXES = listOf("/proc", "/interaction", "/import", "/sync", "/wb")
    }
}
