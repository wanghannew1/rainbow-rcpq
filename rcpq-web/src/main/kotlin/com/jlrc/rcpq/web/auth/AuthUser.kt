package com.jlrc.rcpq.web.auth

import java.io.Serializable

/**
 * 会话用户(单575): 登录身份 + 经办人五要素 + 角色 + 授权页组。
 * 存 HttpSession 属性 "auth.user"。aae011 绑定=旧 console/pages/index.jsp:22
 * user.getAae011() 同语义(登录即定经办人·候否决点 C-甲形: 下拉保留可切)。
 */
data class AuthUser(
    val account: String,
    val aae011: String,
    val aae019: String?,
    val aae017: String?,
    val aae020: String?,
    val aae022: String?,
    val isleader: String,
    val roles: List<String>,
    val pages: Set<String>,
) : Serializable {
    /** 经办人五要素(aae011/17/19/20/22)·/proc 网关随行形 */
    fun operMap(): Map<String, Any?> = mapOf(
        "account" to account, "aae011" to aae011, "aae019" to aae019,
        "aae017" to aae017, "aae020" to aae020, "aae022" to aae022, "isleader" to isleader)
}
