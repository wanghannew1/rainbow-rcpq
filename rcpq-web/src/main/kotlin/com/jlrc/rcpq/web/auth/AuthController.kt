package com.jlrc.rcpq.web.auth

import com.jlrc.rcpq.web.AuditLog
import jakarta.servlet.http.HttpServletRequest
import jakarta.servlet.http.HttpSession
import org.springframework.http.ResponseEntity
import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.RequestBody
import org.springframework.web.bind.annotation.RestController
import java.time.Instant

/**
 * 登录会话端点(单575): POST /auth/login / GET /auth/me / POST /auth/logout。
 * 本 Controller 恒在册(守卫旗 wb.auth.enabled 只控 AuthFilter)——旗关时登录端点
 * 仍可用(建立会话但请求不拦), e2e/探针登录腿在两种形态下同形工作。
 *
 * 登录链对照(旧源实文): 旧 login.jsp:178/:256 POST /j_unieap_security_check.do
 * → acegi DaoAuthenticationProvider(LoginAdapter 加载 UP_ORG_USER·applicationContext.xml:
 * 117-125)→ LoginAction.login(cp33 LoginAction.java:83-117 session 绑定→forward success)。
 * 新侧形变申报: Spring 会话(HttpSession)直建, 无 acegi/struts 栈; 会话绑经办人
 * (旧 console/pages/index.jsp:22 user.getAae011() 同语义)。
 *
 * 留痕(铁律8): 登录成功/失败/登出均写 wb_audit_log(action=auth:login/auth:logout)。
 */
@RestController
class AuthController(
    private val jdbcTemplate: JdbcTemplate,
    private val audit: AuditLog,
) {

    data class LoginReq(val username: String?, val password: String?)

    @PostMapping("/auth/login")
    fun login(@RequestBody req: LoginReq, request: HttpServletRequest): ResponseEntity<Map<String, Any?>> {
        val account = req.username?.trim().orEmpty()
        val ip = request.remoteAddr
        val fail: (String) -> ResponseEntity<Map<String, Any?>> = { reason ->
            audit.log(account, "auth:login", account,
                mapOf("ok" to false, "reason" to reason, "ip" to ip), ip)
            ResponseEntity.status(401).body(mapOf("error" to "账号或口令不正确", "code" to -401))
        }
        if (account.isEmpty() || req.password.isNullOrEmpty()) return fail("empty")
        val row = jdbcTemplate.queryForList(
            "SELECT account, aae011, aae019, password_hash, enabled FROM wb_auth_user WHERE account = ?",
            account).firstOrNull() ?: return fail("no_user")
        if (row["enabled"] != "1") return fail("disabled")
        if (!PasswordHash.verify(req.password, row["password_hash"].toString())) return fail("bad_password")

        val oper = operByAccount(account)
        val roles = rolesOf(account)
        val pages = pagesOf(account)
        val u = AuthUser(
            account = account,
            aae011 = oper?.get("aae011")?.toString() ?: row["aae011"].toString(),
            aae019 = oper?.get("aae019")?.toString() ?: row["aae019"]?.toString(),
            aae017 = oper?.get("aae017")?.toString(),
            aae020 = oper?.get("aae020")?.toString(),
            aae022 = oper?.get("aae022")?.toString(),
            isleader = oper?.get("isleader")?.toString() ?: "0",
            roles = roles,
            pages = pages,
        )
        // 单585 改①(会话固定防护): 认证成功处换发会话 ID——认证前客户端可自报 JSESSIONID
        // (Tomcat 对不存在会话按来件 ID 建会话), 不换发则攻击者可预置 ID 固定会话。
        // request.session 先建/取会话, 再 HttpServletRequest.changeSessionId()(servlet 3.1+
        // 标准形——方法在 request 上非 HttpSession): 首登(无会话)新建筑后即换、登出→登录
        // (invalidate 后)与失败重试旁路同形覆盖; 属性迁移由容器承担, 响应 Set-Cookie 即新
        // ID(零 API 形状变更·探针全兼容)。
        val session: HttpSession = request.session
        request.changeSessionId() // 认证后新 ID(须先有 session——上一行已建/取)
        session.setAttribute(AuthFilter.SESSION_KEY, u)
        audit.log(account, "auth:login", account,
            mapOf("ok" to true, "roles" to roles, "pages" to pages.size, "ip" to ip), ip)
        return ResponseEntity.ok(meOf(u))
    }

    /** 当前会话(未登录 401——API 严格契约面: probe575_api Q2/G5 据此断) */
    @GetMapping("/auth/me")
    fun me(request: HttpServletRequest): ResponseEntity<Map<String, Any?>> {
        val u = request.getSession(false)?.getAttribute(AuthFilter.SESSION_KEY) as? AuthUser
            ?: return ResponseEntity.status(401)
                .body(mapOf("error" to "未登录", "code" to -401))
        return ResponseEntity.ok(meOf(u))
    }

    /** 前端进页自检(恒 200): 无会话 {"auth":false}——守卫关实例零 401 噪声
     *  (电池舰队「零 4xx」毯式腿兼容·r1 电池 ui497/ui494 Z 腿假红课);
     *  /auth/me 保留严格 401 形供 API 消费者。 */
    @GetMapping("/auth/session")
    fun sessionState(request: HttpServletRequest): Map<String, Any?> {
        val u = request.getSession(false)?.getAttribute(AuthFilter.SESSION_KEY) as? AuthUser
            ?: return mapOf("auth" to false)
        return meOf(u) + ("auth" to true)
    }

    /** 登出: 会话销毁(LG-001 对照申报: 旧 /login.do;method=logout terminal_redirect 404
     *  缺陷不复刻——新侧合法销毁并回登录页) */
    @PostMapping("/auth/logout")
    fun logout(request: HttpServletRequest): Map<String, Any?> {
        val u = request.getSession(false)?.getAttribute(AuthFilter.SESSION_KEY) as? AuthUser
        request.getSession(false)?.invalidate()
        if (u != null) audit.log(u.account, "auth:logout", u.account,
            mapOf("ip" to request.remoteAddr), request.remoteAddr)
        return mapOf("ok" to true)
    }

    data class PasswordChangeReq(val oldPassword: String?, val newPassword: String?)

    /**
     * 自助改密(单585·改③): POST /auth/password, 须已登录会话(端点自管 401——/auth 族
     * 在 AuthFilter 放行面, 守卫关态同样走本端点=自助面不涉页键域)。
     * 门序: 旧口令 PBKDF2 验证(错=old_wrong)→ 新口令 ≥8(too_short)→ 新≠旧(same_as_old)。
     * 落库 UPDATE wb_auth_user.password_hash; audit action=auth:password_change,
     * detail 只含 hash_head 形 24 字符**零明文**(583 管理面 authadmin:password 同形);
     * 明文仅请求体一次性消费, 响应不含。REQUIRES_NEW=AuditLog.log 自身(2026-11-20 制)。
     * 当前会话不失效(583 v1「下次登录生效」语义同形)。
     */
    @PostMapping("/auth/password")
    fun changePassword(
        @RequestBody req: PasswordChangeReq, request: HttpServletRequest
    ): ResponseEntity<Map<String, Any?>> {
        val u = request.getSession(false)?.getAttribute(AuthFilter.SESSION_KEY) as? AuthUser
            ?: return ResponseEntity.status(401).body(mapOf("error" to "未登录", "code" to -401))
        val oldPw = req.oldPassword.orEmpty()
        val newPw = req.newPassword.orEmpty()
        val row = jdbcTemplate.queryForList(
            "SELECT password_hash FROM wb_auth_user WHERE account = ?", u.account).firstOrNull()
            ?: return ResponseEntity.status(400).body(mapOf("error" to "账号不存在", "code" to -400))
        if (!PasswordHash.verify(oldPw, row["password_hash"].toString()))
            return ResponseEntity.status(400)
                .body(mapOf("error" to "旧口令不正确", "code" to -400, "reason" to "old_wrong"))
        if (newPw.length < 8)
            return ResponseEntity.status(400)
                .body(mapOf("error" to "新口令下限 8 字符", "code" to -400, "reason" to "too_short"))
        if (newPw == oldPw)
            return ResponseEntity.status(400)
                .body(mapOf("error" to "新口令不得与旧口令相同", "code" to -400, "reason" to "same_as_old"))
        val stored = PasswordHash.hash(newPw)
        jdbcTemplate.update(
            "UPDATE wb_auth_user SET password_hash = ? WHERE account = ?", stored, u.account)
        audit.log(u.account, "auth:password_change", u.account,
            mapOf("hash_head" to stored.take(24), "op" to u.account,
                  "ip" to request.remoteAddr), request.remoteAddr)
        return ResponseEntity.ok(mapOf("updated" to 1))
    }

    private fun meOf(u: AuthUser): Map<String, Any?> = mapOf(
        "account" to u.account, "aae019" to u.aae019, "loginAt" to Instant.now().toString(),
        "roles" to u.roles, "pages" to u.pages.toList(), "oper" to u.operMap())

    /** 经办人行(=WorkbenchController /wb/opers 同形按账号取行·isleader 同源
     *  sys_org_user_ext_lemis 旧 common.js:2671 语义) */
    private fun operByAccount(account: String): Map<String, Any?>? =
        jdbcTemplate.queryForList(
            """SELECT u.account, u.aae011, u.aae019, u.aae017, u.aae020, u.aae022,
                   COALESCE(e.isleader, '0') AS isleader
               FROM sys_org_user_unit u
               LEFT JOIN sys_org_user_ext_lemis e ON e.aae011 = u.aae011
               WHERE u.account = ?""", account).firstOrNull()

    private fun rolesOf(account: String): List<String> = jdbcTemplate.queryForList(
        """SELECT r.role_name FROM wb_auth_user_role ur
           JOIN wb_auth_role r ON r.role_name = ur.role_name
           WHERE ur.account = ? ORDER BY r.role_name""", String::class.java, account)

    /** 授权页组 = 所持角色页组并集(wb_auth_role_page 查表驱动·非硬编码) */
    private fun pagesOf(account: String): Set<String> = jdbcTemplate.queryForList(
        """SELECT DISTINCT rp.page_key FROM wb_auth_user_role ur
           JOIN wb_auth_role_page rp ON rp.role_name = ur.role_name
           WHERE ur.account = ?""", String::class.java, account).toSet()
}
