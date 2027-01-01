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
 * 不复刻旧侧: .60 UP_ORG_USER.PASSWORD 63 账号全同 24 字符值——**实形=无盐 MD5·base64**
 * (单575 候否决点 A 考据勘误·2027-01-01 用户落裁+桥 646 验收补注三: 库值
 * ISGMyneATSuhkiwz4BURBQ== 与 MD5("888888") base64 逐位吻合·指导方 hashlib 亲算+执行方
 * 复证; 根因锚=旧源 src/main/java/com/neusoft/lemis/apps/lemis_ext/security/
 * WTSOrgDaoImpl.java:54 开户硬编码 CrytogramUtil.encrypt("888888", CRYPTOGRAM_ALGORITHM)
 * + EAPConfig.xml:188 <CRYPTOGRAM_ALGORITHM>MD5</>, unieap 包装层配置驱动·acegi provider
 * 本体无 passwordEncoder 句仍对; 63 全同值=全体共享初始口令 888888 的哈希非明文)。复刻即
 * 引入已被用户否决的弱哈希形, 不采——PBKDF2WithHmacSHA256 追认=A 落裁(零代码改)。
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
