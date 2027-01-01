package com.jlrc.rcpq.web.auth

import com.jlrc.rcpq.web.AuditLog
import jakarta.servlet.http.HttpServletRequest
import org.springframework.http.ResponseEntity
import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.transaction.annotation.Transactional
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.RequestBody
import org.springframework.web.bind.annotation.RequestMapping
import org.springframework.web.bind.annotation.RestController
import java.security.SecureRandom

/**
 * 权限管理页后端(单583·用户首令「需要一个管理页」): 账号↔角色绑定 / 角色↔页组授权 /
 * 账号停用启用 / 口令重置 四功能。写活既有 wb_auth 四表(零新表), 每次变更写 wb_audit_log
 * (action=authadmin:bind/page/enable/password·detail 含前后值——补 SQL 直改无记录缺口,
 * 铁律 8 留痕族; AuditLog REQUIRES_NEW 独立事务)。
 *
 * 守卫自洽(票设计点 5): /wb/authadmin 端点族落 AuthFilter API_PREFIXES /wb 族(守卫开=未登录
 * 401 已由 Filter 拦); 控制器内再校验「会话页组含 authadmin」——与 AuthFilter tab-deny 同
 * 数据源(u.pages·登录时算好)同机制, 仅补 API 端点页键校验面(Filter 只拦页面深链)。
 * 守卫关实例(AuthFilter 不注册): 管理端点仍要求有效会话+授权页键(会话校验在控制器——
 * 管理面不随守卫旗降级, 有意申报形; 新增面无旧系统兼容要求)。
 *
 * 生效语义(v1 申报形): 会话页组=登录时算好存会话(AuthController.login→pagesOf), 角色/
 * 页组/绑定变更对在线会话不即时生效=该用户下次登录生效; 页面明示提示。在线会话强制清场
 * =候批增强不在 v1。
 *
 * 防自锁(票设计点 6·前端禁用+后端守卫双门, 三门微形申报):
 *  ①不可停用当前登录账号自身;
 *  ②不可移除自身全部角色(最后一角色移除即拒);
 *  ③不可移除自身最后一份「系统管理」绑定(无其他持权账号时=管理面整体失锁)。
 *
 * 关联表删除申报形: wb_auth_user_role / wb_auth_role_page 为纯关联面(无作废标记列),
 * 绑定/页组变更=差量物理 DELETE+INSERT——铁律 8「删除一律逻辑删除」指业务数据面
 * (有状态语义的行); 关联面无状态可作废, 前后值全量入 audit detail 可溯。账号停用=
 * wb_auth_user.enabled 置 '0'(逻辑停用, 非物理删)。
 *
 * 口令重置(候否决点 A 落裁形): PasswordHash PBKDF2WithHmacSHA256/120000/16B 盐 同规约;
 * 空口令=服务端 SecureRandom 生成 14 位(A-Za-z0-9), 明文仅随本次响应一次性返回(页面
 * 单次显示), 不落盘不落日志不进 audit detail(audit 只记 generated 标记+哈希串前缀)。
 * 口令下限 8 字符=管理面新设(旧系统无口令策略可对照·575 统一初始口令 12 位), 微形申报。
 */
@RestController
@RequestMapping("/wb/authadmin")
class AuthAdminController(
    private val jdbcTemplate: JdbcTemplate,
    private val audit: AuditLog,
) {

    data class BindReq(val account: String?, val roles: List<String>?)
    data class PagesReq(val role: String?, val pages: List<String>?)
    data class EnableReq(val account: String?, val enabled: String?)
    data class PasswordReq(val account: String?, val password: String?)

    /** 授权页键白名单(28 域=26 简洁菜单键+funds 仿旧可达页+authadmin 本页·POST /pages 校验门) */
    private val PAGE_KEYS = setOf(
        "unitagr", "audit", "unitfile", "hire", "imports", "emplq", "change", "report",
        "social", "hz", "insure", "jishu", "yue", "yy", "tax", "special", "salary", "fees",
        "tddy", "calc", "money", "finq", "tdla", "approval", "query", "matters", "funds",
        "authadmin")

    private fun user(request: HttpServletRequest): AuthUser? =
        request.getSession(false)?.getAttribute(AuthFilter.SESSION_KEY) as? AuthUser

    /** 页键校验门(tab-deny 同机制): 未登录 401(守卫关实例兜底)·无 authadmin 页键 403 */
    private fun gate(request: HttpServletRequest): ResponseEntity<Map<String, Any?>>? {
        val u = user(request) ?: return ResponseEntity.status(401)
            .body(mapOf("error" to "未登录或会话已过期", "code" to -401))
        if ("authadmin" !in u.pages) return ResponseEntity.status(403)
            .body(mapOf("error" to "无权限访问权限管理页", "code" to -403))
        return null
    }

    private fun bad(msg: String): ResponseEntity<Map<String, Any?>> =
        ResponseEntity.status(400).body(mapOf("error" to msg, "code" to -400))

    // ── 读面 ──

    /** 账号清单(43 行): account/aae011/aae019/enabled/roles(并接) */
    @GetMapping("/users")
    fun users(request: HttpServletRequest): Any? {
        gate(request)?.let { return it }
        val rows = jdbcTemplate.queryForList(
            "SELECT account, aae011, aae019, enabled FROM wb_auth_user ORDER BY account")
        val binds = jdbcTemplate.queryForList(
            "SELECT account, role_name FROM wb_auth_user_role ORDER BY account, role_name")
        val byAcct = LinkedHashMap<String, MutableList<String>>()
        for (b in binds) byAcct.getOrPut(b["account"].toString()) { mutableListOf() }
            .add(b["role_name"].toString())
        return rows.map { r ->
            r + mapOf("roles" to (byAcct[r["account"].toString()] ?: emptyList<String>())) }
    }

    /** 角色清单(29+系统管理): role_name/role_desc/active/menu_leaves/pages(并接) */
    @GetMapping("/roles")
    fun roles(request: HttpServletRequest): Any? {
        gate(request)?.let { return it }
        val rows = jdbcTemplate.queryForList(
            "SELECT role_name, role_desc, active, menu_leaves FROM wb_auth_role ORDER BY role_name")
        val pgs = jdbcTemplate.queryForList(
            "SELECT role_name, page_key FROM wb_auth_role_page ORDER BY role_name, page_key")
        val byRole = LinkedHashMap<String, MutableList<String>>()
        for (p in pgs) byRole.getOrPut(p["role_name"].toString()) { mutableListOf() }
            .add(p["page_key"].toString())
        return rows.map { r ->
            r + mapOf("pages" to (byRole[r["role_name"].toString()] ?: emptyList<String>())) }
    }

    // ── 写面(每变必 audit) ──

    /** 账号↔角色绑定(全量勾选集差量落库): 前后值全量入 audit·防自锁②③门 */
    @PostMapping("/bind")
    @Transactional
    fun bind(@RequestBody req: BindReq, request: HttpServletRequest): Any? {
        gate(request)?.let { return it }
        val u = user(request)!!
        val account = req.account?.trim().orEmpty()
        val roles = (req.roles ?: emptyList()).map { it.trim() }.filter { it.isNotEmpty() }
            .distinct().sorted()
        jdbcTemplate.queryForList("SELECT account FROM wb_auth_user WHERE account = ?", account)
            .firstOrNull() ?: return bad("账号不存在: $account")
        val valid = jdbcTemplate.queryForList(
            "SELECT role_name FROM wb_auth_role WHERE active = '1'", String::class.java).toSet()
        val unknown = roles.filter { it !in valid }
        if (unknown.isNotEmpty()) return bad("未知或停用角色: " + unknown.joinToString(","))
        if (account == u.account && roles.isEmpty()) return bad("不可移除自己的全部角色(防自锁)")
        if (account == u.account) {
            val before = currentRoles(account)
            if ("系统管理" in before && "系统管理" !in roles) {
                val others = jdbcTemplate.queryForObject(
                    "SELECT count(*) FROM wb_auth_user_role WHERE role_name = '系统管理' AND account <> ?",
                    Int::class.java, account) ?: 0
                if (others == 0) return bad("不可移除自身唯一的「系统管理」绑定(防自锁: 无其他持权账号)")
            }
        }
        val before = currentRoles(account)
        val remove = before.filter { it !in roles }
        val add = roles.filter { it !in before }
        for (r in remove) jdbcTemplate.update(
            "DELETE FROM wb_auth_user_role WHERE account = ? AND role_name = ?", account, r)
        for (r in add) jdbcTemplate.update(
            "INSERT INTO wb_auth_user_role (account, role_name) VALUES (?, ?) ON CONFLICT DO NOTHING",
            account, r)
        audit.log(u.account, "authadmin:bind", account,
            mapOf("before" to before, "after" to roles, "added" to add, "removed" to remove,
                  "op" to u.account, "ip" to request.remoteAddr), request.remoteAddr)
        return mapOf("updated" to (remove.size + add.size), "roles" to roles)
    }

    /** 角色↔页组授权(全量勾选集差量落库): 页键白名单门+防自锁③门(系统管理保留 authadmin) */
    @PostMapping("/pages")
    @Transactional
    fun pages(@RequestBody req: PagesReq, request: HttpServletRequest): Any? {
        gate(request)?.let { return it }
        val u = user(request)!!
        val role = req.role?.trim().orEmpty()
        val pages = (req.pages ?: emptyList()).map { it.trim() }.filter { it.isNotEmpty() }
            .distinct().sorted()
        jdbcTemplate.queryForList("SELECT role_name FROM wb_auth_role WHERE role_name = ?", role)
            .firstOrNull() ?: return bad("角色不存在: $role")
        val unknown = pages.filter { it !in PAGE_KEYS }
        if (unknown.isNotEmpty()) return bad("非法页键: " + unknown.joinToString(","))
        if (role == "系统管理" && "authadmin" !in pages) {
            val others = jdbcTemplate.queryForObject(
                """SELECT count(*) FROM wb_auth_role_page rp
                   JOIN wb_auth_user_role ur ON ur.role_name = rp.role_name
                   WHERE rp.role_name <> '系统管理' AND rp.page_key = 'authadmin'""",
                Int::class.java) ?: 0
            if (others == 0) return bad("不可从「系统管理」移除 authadmin 页键(防自锁: 无其他授权路径)")
        }
        val before = jdbcTemplate.queryForList(
            "SELECT page_key FROM wb_auth_role_page WHERE role_name = ? ORDER BY page_key",
            String::class.java, role)
        val remove = before.filter { it !in pages }
        val add = pages.filter { it !in before }
        for (p in remove) jdbcTemplate.update(
            "DELETE FROM wb_auth_role_page WHERE role_name = ? AND page_key = ?", role, p)
        for (p in add) jdbcTemplate.update(
            "INSERT INTO wb_auth_role_page (role_name, page_key) VALUES (?, ?) ON CONFLICT DO NOTHING",
            role, p)
        audit.log(u.account, "authadmin:page", role,
            mapOf("before" to before, "after" to pages, "added" to add, "removed" to remove,
                  "op" to u.account, "ip" to request.remoteAddr), request.remoteAddr)
        return mapOf("updated" to (remove.size + add.size), "pages" to pages)
    }

    /** 账号停用/启用(wb_auth_user.enabled '1'/'0'·防自锁①门: 自身停用即拒) */
    @PostMapping("/enable")
    @Transactional
    fun enable(@RequestBody req: EnableReq, request: HttpServletRequest): Any? {
        gate(request)?.let { return it }
        val u = user(request)!!
        val account = req.account?.trim().orEmpty()
        val enabled = req.enabled?.trim().orEmpty()
        if (enabled !in listOf("0", "1")) return bad("enabled 仅接受 '1'(启用)/'0'(停用)")
        if (account == u.account && enabled == "0") return bad("不可停用当前登录账号(防自锁)")
        val row = jdbcTemplate.queryForList(
            "SELECT enabled FROM wb_auth_user WHERE account = ?", account).firstOrNull()
            ?: return bad("账号不存在: $account")
        val before = row["enabled"].toString()
        jdbcTemplate.update("UPDATE wb_auth_user SET enabled = ? WHERE account = ?", enabled, account)
        audit.log(u.account, "authadmin:enable", account,
            mapOf("before" to before, "after" to enabled,
                  "op" to u.account, "ip" to request.remoteAddr), request.remoteAddr)
        return mapOf("updated" to 1, "enabled" to enabled)
    }

    /** 口令重置: 手输或服务端随机生成(明文仅本次响应一次性返回·audit 不含明文) */
    @PostMapping("/password")
    @Transactional
    fun password(@RequestBody req: PasswordReq, request: HttpServletRequest): Any? {
        gate(request)?.let { return it }
        val u = user(request)!!
        val account = req.account?.trim().orEmpty()
        jdbcTemplate.queryForList("SELECT account FROM wb_auth_user WHERE account = ?", account)
            .firstOrNull() ?: return bad("账号不存在: $account")
        val generated = req.password.isNullOrBlank()
        val pw = if (generated) genPassword() else req.password!!
        if (pw.length < 8) return bad("口令下限 8 字符(管理面新设·微形申报)")
        val stored = PasswordHash.hash(pw)
        jdbcTemplate.update(
            "UPDATE wb_auth_user SET password_hash = ? WHERE account = ?", stored, account)
        audit.log(u.account, "authadmin:password", account,
            mapOf("generated" to generated, "hash_head" to stored.take(24),
                  "op" to u.account, "ip" to request.remoteAddr), request.remoteAddr)
        val resp = LinkedHashMap<String, Any?>()
        resp["updated"] = 1
        resp["generated"] = generated
        if (generated) resp["password"] = pw   // 一次性明文(仅随机生成形; 手输形不回传)
        return resp
    }

    private fun currentRoles(account: String): List<String> = jdbcTemplate.queryForList(
        "SELECT role_name FROM wb_auth_user_role WHERE account = ? ORDER BY role_name",
        String::class.java, account)

    private fun genPassword(): String {
        val alphabet = ('A'..'Z') + ('a'..'z') + ('0'..'9')
        val rnd = SecureRandom()
        return (1..14).map { alphabet[rnd.nextInt(alphabet.size)] }.joinToString("")
    }
}
