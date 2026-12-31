package com.jlrc.rcpq.web.auth

import java.security.MessageDigest
import java.security.SecureRandom
import java.util.Base64
import javax.crypto.SecretKeyFactory
import javax.crypto.spec.PBEKeySpec

/**
 * 口令哈希(单575·候否决点 A 申报形)。
 *
 * 形态: PBKDF2WithHmacSHA256 · 120000 迭代 · 16B 随机盐/账号 · 32B 派生键。
 * 存储串: `pbkdf2$120000$<saltB64>$<hashB64>`(标准 Base64 含填充)。
 * 与种子生成端 scripts/ddcp575/seed_accounts_575.py(hashlib.pbkdf2_hmac)同规约——
 * 跨语言标准算法规约互洽, 无自研加密。
 *
 * 不复刻旧侧: .60 UP_ORG_USER.PASSWORD 63 账号全同 24 字符值、无盐
 * (scripts/db/work/ddcp575/auth_probe_575.txt §3 实拍), 运行态形态未证
 * (acegi 0.8.3 daoAuthenticationProvider 无 passwordEncoder 属性=缺省
 * PlaintextPasswordEncoder 仅静态证据 applicationContext.xml:117-121)——
 * 复刻即引入未知明文, 不采。
 */
object PasswordHash {
    private const val ALG = "PBKDF2WithHmacSHA256"
    private const val ITER = 120_000
    private const val SALT_LEN = 16
    private const val KEY_LEN = 32

    /** 生成存储串(种子/改口令场景用) */
    fun hash(password: String): String {
        val salt = ByteArray(SALT_LEN).also { SecureRandom().nextBytes(it) }
        return "pbkdf2$$ITER$${b64(salt)}$${b64(pbkdf2(password, salt, ITER))}"
    }

    /** 校验: 存储串解析→重算→恒时比较(MessageDigest.isEqual 防时序侧信道) */
    fun verify(password: String, stored: String): Boolean {
        val parts = stored.split("$")
        if (parts.size != 4 || parts[0] != "pbkdf2") return false
        val iter = parts[1].toIntOrNull() ?: return false
        val salt = try { b64d(parts[2]) } catch (e: IllegalArgumentException) { return false }
        val expect = try { b64d(parts[3]) } catch (e: IllegalArgumentException) { return false }
        val actual = pbkdf2(password, salt, iter)
        return MessageDigest.isEqual(actual, expect)
    }

    private fun pbkdf2(password: String, salt: ByteArray, iterations: Int): ByteArray =
        SecretKeyFactory.getInstance(ALG).generateSecret(
            PBEKeySpec(password.toCharArray(), salt, iterations, KEY_LEN * 8)).encoded

    private fun b64(b: ByteArray): String = Base64.getEncoder().encodeToString(b)
    private fun b64d(s: String): ByteArray = Base64.getDecoder().decode(s)
}
