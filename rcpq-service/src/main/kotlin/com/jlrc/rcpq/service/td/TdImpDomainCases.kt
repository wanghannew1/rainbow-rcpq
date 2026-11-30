package com.jlrc.rcpq.service.td

import com.jlrc.rcpq.service.proc.ProcHandler
import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.stereotype.Component
import org.springframework.transaction.annotation.Transactional
import org.springframework.transaction.interceptor.TransactionAspectSupport
import java.math.BigDecimal

/**
 * B6-5 导入补全族 (桥单 20261201-065): PKG_IMP 六件 + PKG_基本信息.PRC_COMM_AC01_IMP。
 *
 * - PRC_CHECK_TC90_IMP: tc90_bp 批次行校验(证件清洗/身份证/AC01/派遣合同×2/员工号/字典×N/
 *   条件必填梯/AA12+AA94 参保属地)。**非字典类错误(身份证/不存在基本信息/员工号空/员工号重复)
 *   RAISE E_EXCEPTION 无行级捕获 → 整体 -1**; 字典/格式类只累计 msg。通过行 SET ROW=REC 语义
 *   (清洗值+aac001+aaa101 回写)。
 * - PRC_COMMIT_TC90_IMP: ace10a='3' 行 → AC01→TC90(~90 列)+TB91(20/2 审核) 双插, 老员工
 *   ATC90AF/AAA201=ADD_MONTHS(ATC90B,1)/[AAA401:=REC.ATB90S 复制粘贴错忠实]; 行级 E_EXCEPTION
 *   → ACE10A=0+ACE10B; 成功 → '1'。
 * - PRC_CHECK_TC9W_IMP: flag 'bz' 报增/其余报减; 全部非 RAISE(TOO_MANY_ROWS 例外→整体 -1)。
 * - PRC_COM_TC9W_IMP: tc9w 回写(atc9w1=TO_DATE(rec||'01','yyyy-mm-dd') 宽松度)+tc90 联动;
 *   行级 OTHERS → ACE10A='0'+SQLERRM(注意 '0' 非 '2')。
 * - PRC_CHECK_AA97_IMP: 四旗 aa97_bp_sb/gjj/bp/check; sb 有跨批次 DELETE(TYPE='1');
 *   **gjj/bp/check 的 PARSE_AAC002 返回码不检查 → P_APCODE 残留 -2/-3/-4**; check 的 AAA973
 *   NULL 门只置 msg 不 RAISE(穿透通过); TO_NUMBER 接 NO_DATA_FOUND=死处理器(转换错→整体 -1)。
 * - PRC_COM_AA97_IMP: AA98 双范围行前置查(OTHERS→-1); sb/gjj 插 AA97(DUP→预探测改 UPDATE;
 *   **sb 的 DUP 支 AAA973/AAA974:=R_AA97.AAA973 恒 NULL**); bp 改 AA97(AAA97F 低基数比对用
 *   AAA303_1 公积金列)。check 旗不在 COM 分派(静默 code=1)。
 * - PRC_COMM_AC01_IMP: ac01_bp '3' 行 → AC01 全列插(SEQ_AC01_AAC001), 身份证/员工号 DUP 门。
 *
 * A 档怪癖台账=work/b65_notes.md; 同数据复算=scripts/db/SupImpDomainOld.java ↔ scripts/e2e_bc65_impdomain.py
 */
@Component
class TdImpDomainCases(
    private val jdbc: JdbcTemplate,
    private val s: TdSettleSupport,
    private val hzCases: TdcImpHzCases,
) {
    val ok = 1
    val err = -1

    private fun s(v: Any?): String? = v?.toString()
    private fun n(v: Any?): BigDecimal =
        v as? BigDecimal ?: (v?.toString()?.trim()?.toBigDecimalOrNull() ?: BigDecimal.ZERO)
    private fun nvl0(v: Any?): BigDecimal = if (v == null || v.toString().isBlank()) BigDecimal.ZERO else n(v)

    private class Se(val m: String) : RuntimeException(m)

    /** Oracle LENGTHB@ZHS16GBK = GBK 字节数 */
    private fun lenb(v: String?): Int = v?.toByteArray(charset("GBK"))?.size ?: 0

    /** 证件清洗: CHR(13)/CHR(10)/CHR(9)/'x'→'X'(仅身份证)/空格 */
    private fun cleanId(v: String?): String? =
        v?.replace("\r", "")?.replace("\n", "")?.replace("\t", "")?.replace("x", "X")?.replace(" ", "")

    private fun cleanName(v: String?): String? =
        v?.replace("\r", "")?.replace("\n", "")?.replace("\t", "")?.replace(" ", "")

    /** SUBSTR(v,0,n) → 位0视作1: 前 n 字符 */
    private fun sub0(v: String?, ln: Int): String? = v?.take(ln)

    /** SUBSTR(v,1,INSTR(v,'-')-1): 无 '-' → INSTR=0 → SUBSTR(v,1,-1)=NULL (字段吃掉) */
    private fun stripDash(v: String?): String? {
        if (v == null) return null
        val i = v.indexOf('-')
        return if (i == -1) null else v.substring(0, i)
    }

    /** 字典校验: aa10(aaa100,aaa102) 查无=false */
    private fun dictOk(key: String, code: String?): Boolean =
        code == null || jdbc.queryForObject(
            "SELECT COUNT(1) FROM aa10 WHERE aaa100=? AND aaa102=?", Long::class.java, key, code) > 0

    /** TO_DATE(v,'yyyy-mm-dd') 宽松度(实测定谳): 分隔符限 ASCII 标点(-/.,: 空格), 无分隔符亦可; 位宽 4+(1..2)+(1..2) */
    private fun odYmd(v: String?): Boolean {
        val raw = v ?: return false
        if (raw.any { !it.isDigit() && it !in "-/.,: " }) return false
        val d = raw.filter { it.isDigit() }
        if (d.length < 6 || d.length > 8 || !d.all { it.isDigit() }) return false
        val rest = d.substring(4)
        val (m, dd) = when (rest.length) {
            4 -> rest.substring(0, 2) to rest.substring(2, 4)
            3 -> rest.substring(0, 1) to rest.substring(1, 3)
            2 -> rest.substring(0, 1) to rest.substring(1, 2)
            else -> return false
        }
        val mm = m.toIntOrNull() ?: return false
        val day = dd.toIntOrNull() ?: return false
        if (mm !in 1..12) return false
        val y = d.substring(0, 4).toIntOrNull() ?: return false
        if (day !in 1..java.time.YearMonth.of(y, mm).lengthOfMonth()) return false
        return true
    }

    /** TO_DATE(v,'yyyyMM'): 恰 6 位纯数字 */
    private fun odYm(v: String?): Boolean {
        val d = v ?: return false
        return d.length == 6 && d.all { it.isDigit() } &&
            d.substring(4, 6).toIntOrNull() in 1..12
    }

    /** TO_DATE(v,'yyyyMMdd'): 恰 8 位纯数字 */
    private fun odYmd8(v: String?): Boolean {
        val d = v ?: return false
        if (d.length != 8 || !d.all { it.isDigit() }) return false
        val mm = d.substring(4, 6).toIntOrNull() ?: return false
        val day = d.substring(6, 8).toIntOrNull() ?: return false
        if (mm !in 1..12) return false
        val y = d.substring(0, 4).toIntOrNull() ?: return false
        return day in 1..java.time.YearMonth.of(y, mm).lengthOfMonth()
    }

    /** date → 'yyyyMM' */
    private fun ymOf(d: Any?): String? = (d as? java.sql.Date)?.toLocalDate()
        ?.format(java.time.format.DateTimeFormatter.ofPattern("yyyyMM"))

    /** ADD_MONTHS(date,1) → 'yyyyMM' */
    private fun ymOfPlus1(d: Any?): String? = (d as? java.sql.Date)?.toLocalDate()
        ?.plusMonths(1)?.format(java.time.format.DateTimeFormatter.ofPattern("yyyyMM"))

    private fun fail(code: Int, msg: String?): Map<String, Any?> {
        if (code < 1) TransactionAspectSupport.currentTransactionStatus().setRollbackOnly()
        return mapOf("appCode" to code, "errMsg" to msg)
    }

    private fun ok1(): Map<String, Any?> = mapOf("appCode" to ok, "errMsg" to null)

    /** 整体 -1 面: uncaught E_EXCEPTION → Oracle SQLERRM 渲染=英文原样 */
    private fun outerCheck(msgHead: String): Map<String, Any?> =
        fail(err, "${msgHead}User-Defined Exception，请将错误信息发给维护工程师")

    private fun outerSql(msgHead: String, e: Exception): Map<String, Any?> =
        fail(err, "$msgHead${em1(e)}，请将错误信息发给维护工程师")

    /** ORA 错误首行 */
    private fun em1(e: Exception): String = (e.message ?: e.javaClass.simpleName).split("\n")[0]

    // ============================================================
    // PRC_CHECK_TC90_IMP
    // ============================================================
    fun checkTc90(ace100: String?): Map<String, Any?> = try {
        val rows = jdbc.queryForList(
            "SELECT * FROM tc90_bp WHERE ace10a IS NULL AND ace100=?::numeric ORDER BY id",
            ace100?.toLongOrNull())
        for (rec in rows) {
            var nOk = "3"
            var msg: String? = null
            val aac002 = cleanId(s(rec["aac002"]))
            val aac003 = cleanName(s(rec["aac003"]))
            val parsed = hzCases.parseAac002(aac002 ?: "")
            if (parsed[0] != 1) {
                throw Se("__USER__") // 源: RAISE E_EXCEPTION → 整体 -1(身份证不合法)
            }
            // 存在基本信息 (TOO_MANY_ROWS → 外层 -1 ORA-01422)
            val ac01s = jdbc.queryForList(
                "SELECT aac001 FROM ac01 WHERE aac002=? AND aac003=?", aac002, aac003)
            val aac001: Any? = when (ac01s.size) {
                0 -> throw Se("__USER__") // 源: '不存在基本信息|' + RAISE → 整体 -1
                1 -> ac01s[0]["aac001"]
                else -> throw Se("ORA-01422: 实际返回的行数超出请求的行数")
            }
            if (jdbc.queryForObject(
                    "SELECT COUNT(1) FROM tc90 WHERE aae100='1' AND atb90r='3' AND aac001=?::numeric",
                    Long::class.java, n(aac001)) > 0) {
                nOk = "2"; msg = (msg ?: "") + "该人员已经存在有效的派遣合同|"
            }
            if (jdbc.queryForObject(
                    "SELECT COUNT(1) FROM tc90 WHERE atb90r<>'3' AND atb90r<>'5' AND aac001=?::numeric",
                    Long::class.java, n(aac001)) > 0) {
                nOk = "2"; msg = (msg ?: "") + "该人员存在审核流程中的派遣合同|"
            }
            val aae00b = s(rec["aae00b"])
            if (!aae00b.isNullOrBlank()) {
                if (jdbc.queryForObject(
                        "SELECT COUNT(1) FROM tc90 WHERE aae00b=? AND aac001<>?::numeric",
                        Long::class.java, aae00b, n(aac001)) > 0) {
                    throw Se("__USER__") // 源: '【员工号】不能重复|' + RAISE
                }
            } else {
                throw Se("__USER__") // 源: '【员工号】不能为空|' + RAISE
            }
            // ---- 字典/格式梯 (只累计, 不 RAISE) ----
            var atc90t1 = s(rec["atc90t1"])
            if (!atc90t1.isNullOrBlank()) {
                atc90t1 = stripDash(atc90t1)
                if (!dictOk("ATC90T1", atc90t1)) { nOk = "2"; msg = (msg ?: "") + "【1寸照片】不正确|" }
            }
            var atc90t2 = s(rec["atc90t2"])
            if (!atc90t2.isNullOrBlank()) {
                atc90t2 = stripDash(atc90t2)
                if (!dictOk("ATC90T2", atc90t2)) { nOk = "2"; msg = (msg ?: "") + "【身份证复印件】不正确|" }
            }
            var atc90t3 = s(rec["atc90t3"])
            if (!atc90t3.isNullOrBlank()) {
                atc90t3 = stripDash(atc90t3)
                if (!dictOk("ATC90T3", atc90t3)) { nOk = "2"; msg = (msg ?: "") + "【户口本复印件】不正确|" }
            }
            var atc90t4 = s(rec["atc90t4"])
            if (!atc90t4.isNullOrBlank()) {
                atc90t4 = stripDash(atc90t4)
                if (!dictOk("ATC90T4", atc90t4)) { nOk = "2"; msg = (msg ?: "") + "【毕业证书复印件】不正确|" }
            }
            var atc90t5 = s(rec["atc90t5"])
            if (!atc90t5.isNullOrBlank()) {
                atc90t5 = stripDash(atc90t5)
                if (!dictOk("ATC90T5", atc90t5)) { nOk = "2"; msg = (msg ?: "") + "【学位证书复印件】不正确|" }
            }
            var atc90t6 = s(rec["atc90t6"])
            if (!atc90t6.isNullOrBlank()) {
                atc90t6 = stripDash(atc90t6)
                if (!dictOk("ATC90T6", atc90t6)) { nOk = "2"; msg = (msg ?: "") + "【派遣员工登记表】不正确|" }
            }
            var atc909 = s(rec["atc909"])
            if (!atc909.isNullOrBlank()) {
                atc909 = stripDash(atc909)
                if (!dictOk("ATC909", atc909)) { nOk = "2"; msg = (msg ?: "") + "【用工方式】不正确|" }
            } else {
                nOk = "2"; msg = (msg ?: "") + "【用工方式】不能为空|"
            }
            var atc90a = s(rec["atc90a"])
            if (!atc90a.isNullOrBlank()) {
                atc90a = stripDash(atc90a)
                if (!dictOk("ATC90A", atc90a)) { nOk = "2"; msg = (msg ?: "") + "【合同类别】不正确|" }
            } else if (atc909 == "01" || atc909 == "07") {
                nOk = "2"; msg = (msg ?: "") + "当【用工方式】为【合同工】或【编外合同工】时,【合同类别】不能为空|"
            }
            val atc90b = s(rec["atc90b"])
            if (!atc90b.isNullOrBlank()) {
                if (!odYmd(atc90b)) { nOk = "2"; msg = (msg ?: "") + "【合同/协议签订日期】格式不正确|" }
            } else if (atc909 == "01" || atc909 == "07") {
                nOk = "2"; msg = (msg ?: "") + "当【用工方式】为【合同工】或【编外合同工】时,【合同/协议签订日期】不能为空|"
            }
            val atc90c = s(rec["atc90c"])
            if (!atc90c.isNullOrBlank()) {
                if (!odYmd(atc90c)) { nOk = "2"; msg = (msg ?: "") + "【合同/协议开始日期】格式不正确|" }
            } else if (atc909 == "01" || atc909 == "07") {
                nOk = "2"; msg = (msg ?: "") + "当【用工方式】为【合同工】或【编外合同工】时,【合同/协议开始日期】不能为空|"
            }
            val atc90d = s(rec["atc90d"])
            if (!atc90d.isNullOrBlank()) {
                if (!odYmd(atc90d)) { nOk = "2"; msg = (msg ?: "") + "【合同/协议终止日期】格式不正确|" }
            } else if (atc90a in setOf("1", "3", "4", "5")) {
                nOk = "2"; msg = (msg ?: "") + "当【合同类别】为【固定期限】、【完成一定工作】、【非全日制用工】或【虚拟合同】时，【合同/协议终止日期】不能为空|"
            }
            val atc904 = s(rec["atc904"])
            if (!atc904.isNullOrBlank() && !odYmd(atc904)) {
                nOk = "2"; msg = (msg ?: "") + "【入职日期】格式不正确|"
            }
            var atc907 = s(rec["atc907"])
            if (!atc907.isNullOrBlank()) {
                atc907 = stripDash(atc907)
                if (!dictOk("ATC907", atc907)) { nOk = "2"; msg = (msg ?: "") + "【工时制度】格式不正确|" }
            } else {
                nOk = "2"; msg = (msg ?: "") + "【工时制度】不能为空|"
            }
            if (s(rec["atc908"]).isNullOrBlank()) { nOk = "2"; msg = (msg ?: "") + "【岗位】不能为空|" }
            val atc905 = s(rec["atc905"])
            if (!atc905.isNullOrBlank() && atc905.trim().toBigDecimalOrNull() == null) {
                nOk = "2"; msg = (msg ?: "") + "【转正劳动报酬】格式不正确|"
            }
            // 试用期 nest
            var atc90aa = s(rec["atc90aa"])
            if (!atc90aa.isNullOrBlank()) {
                atc90aa = stripDash(atc90aa)
                if (dictOk("ATC90AA", atc90aa)) {
                    if (atc90aa == "1") {
                        val ab = s(rec["atc90ab"])
                        if (!ab.isNullOrBlank()) {
                            if (!odYmd(ab)) { nOk = "2"; msg = (msg ?: "") + "【试用期开始时间】格式不正确|" }
                        } else { nOk = "2"; msg = (msg ?: "") + "当有试用期时，【试用期开始时间】不能为空|" }
                        val ac = s(rec["atc90ac"])
                        if (!ac.isNullOrBlank()) {
                            if (!odYmd(ac)) { nOk = "2"; msg = (msg ?: "") + "【试用期截止时间】格式不正确|" }
                        } else { nOk = "2"; msg = (msg ?: "") + "当有试用期时，【试用期截止时间】不能为空|" }
                        val ad = s(rec["atc90ad"])
                        if (!ad.isNullOrBlank()) {
                            if (ad.trim().toBigDecimalOrNull() == null) { nOk = "2"; msg = (msg ?: "") + "【试用期劳动报酬】格式不正确|" }
                        } else { nOk = "2"; msg = (msg ?: "") + "当有试用期时，【试用期劳动报酬】不能为空|" }
                        val ae = s(rec["atc90ae"])
                        if (!ae.isNullOrBlank()) {
                            if (!odYmd(ae)) { nOk = "2"; msg = (msg ?: "") + "【转正日期】格式不正确|" }
                        } else { nOk = "2"; msg = (msg ?: "") + "当有试用期时，【转正日期】不能为空|" }
                        var ag = s(rec["atc90ag"])
                        if (!ag.isNullOrBlank()) {
                            ag = stripDash(ag)
                            if (!dictOk("ATC90AG", ag)) { nOk = "2"; msg = (msg ?: "") + "【试用期是否缴纳社保】格式不正确|" }
                        } else { nOk = "2"; msg = (msg ?: "") + "当有试用期时，【试用期是否缴纳社保】不能为空|" }
                    }
                } else { nOk = "2"; msg = (msg ?: "") + "【有无试用期】格式不正确|" }
            }
            // 退休三方 nest (AL 错面文案=AK 复制粘贴)
            var atc90ah = s(rec["atc90ah"])
            if (!atc90ah.isNullOrBlank()) {
                atc90ah = stripDash(atc90ah)
                if (dictOk("ATC90AH", atc90ah)) {
                    if (atc90ah == "1") {
                        var aj = s(rec["atc90aj"])
                        if (!aj.isNullOrBlank()) {
                            aj = stripDash(aj)
                            if (!dictOk("ATC90AJ", aj)) { nOk = "2"; msg = (msg ?: "") + "【退休三方协议类别】格式不正确|" }
                        } else { nOk = "2"; msg = (msg ?: "") + "当【是否签订退休三方协议】为【是】时，【退休三方协议类别】不能为空|" }
                        val ak = s(rec["atc90ak"])
                        if (!ak.isNullOrBlank()) {
                            if (!odYmd(ak)) { nOk = "2"; msg = (msg ?: "") + "【退休时间】格式不正确|" }
                        } else { nOk = "2"; msg = (msg ?: "") + "当【是否签订退休三方协议】为【是】时，【退休时间】不能为空|" }
                        val al = s(rec["atc90al"])
                        if (!al.isNullOrBlank()) {
                            if (!odYmd(al)) { nOk = "2"; msg = (msg ?: "") + "【退休时间】格式不正确|" // 源复制粘贴
                            }
                        } else { nOk = "2"; msg = (msg ?: "") + "当【是否签订退休三方协议】为【是】时，【签订退休三方协议日期】不能为空|" }
                        var am = s(rec["atc90am"])
                        if (!am.isNullOrBlank()) {
                            am = stripDash(am)
                            if (!dictOk("ATC90AM", am)) { nOk = "2"; msg = (msg ?: "") + "【是否收管理费】格式不正确|" }
                        } else { nOk = "2"; msg = (msg ?: "") + "当【是否签订退休三方协议】为【是】时，【是否收管理费】不能为空|" }
                        val an = s(rec["atc90an"])
                        if (!an.isNullOrBlank()) {
                            if (an.trim().toBigDecimalOrNull() == null) { nOk = "2"; msg = (msg ?: "") + "【代办退休服务费】格式不正确|" }
                        } else if (am == "1") {
                            nOk = "2"; msg = (msg ?: "") + "当【是否收管理费】为【是】时，【代办退休服务费】不能为空|"
                        }
                    }
                } else { nOk = "2"; msg = (msg ?: "") + "【是否签订退休三方协议】格式不正确|" }
            } else {
                nOk = "2"; msg = (msg ?: "") + "【是否签订退休三方协议】不能为空|"
            }
            // 参保梯 (909∈01,07 才查 ATC90G)
            var atc90g = s(rec["atc90g"])
            if (atc909 == "01" || atc909 == "07") {
                if (!atc90g.isNullOrBlank()) {
                    atc90g = stripDash(atc90g)
                    if (!dictOk("ATC90G", atc90g)) { nOk = "2"; msg = (msg ?: "") + "【是否参保】格式不正确|" }
                } else {
                    nOk = "2"; msg = (msg ?: "") + "当【用工方式】选择【派遣合同】或者【编外合同工】时,【是否参保】不能为空|"
                }
            }
            var atc90h = s(rec["atc90h"])
            var aaa100 = s(rec["aaa100"])
            var aaa101: String? = s(rec["aaa101"])
            if (atc90g == "1") {
                if (!atc90h.isNullOrBlank()) {
                    atc90h = stripDash(atc90h)
                    if (!dictOk("ATC90H", atc90h)) { nOk = "2"; msg = (msg ?: "") + "【在职人员参保类型】格式不正确|" }
                } else {
                    nOk = "2"; msg = (msg ?: "") + "当【是否参保】选择【是】时,【在职人员参保类型】不能为空|"
                }
                if (!aaa100.isNullOrBlank()) {
                    val a12 = jdbc.queryForList(
                        "SELECT label FROM aa12 WHERE id=?", aaa100).firstOrNull()
                    val cnt94 = jdbc.queryForObject(
                        """SELECT COUNT(1) FROM aa94 WHERE aaa941 IN
                           ('01','02','03','04','05','06','07','08','09','10') AND aaa100=?""",
                        Long::class.java, aaa100)
                    if (a12 == null) { nOk = "2"; msg = (msg ?: "") + "【参保属地】不正确|" }
                    else {
                        aaa101 = s(a12["label"])
                        if (cnt94 != 10L) { nOk = "2"; msg = (msg ?: "") + "【参保属地】对应的社保公积金比例参数不完善|" }
                    }
                } else {
                    nOk = "2"; msg = (msg ?: "") + "当【是否参保】选择【是】时,【参保属地】不能为空|"
                }
                // 险种五旗+公积金 (工伤复用 AAA304/公积金 TO_NUMBER(AAA407) 死门)
                var aaa401 = s(rec["aaa401"])
                if (!aaa401.isNullOrBlank()) {
                    aaa401 = stripDash(aaa401)
                    if (dictOk("AAA401", aaa401) && aaa401 == "1") {
                        val b = s(rec["aaa301"])
                        if (!b.isNullOrBlank()) {
                            if (b.trim().toBigDecimalOrNull() == null) { nOk = "2"; msg = (msg ?: "") + "【养老缴费基数】格式不正确|" }
                        } else { nOk = "2"; msg = (msg ?: "") + "当【是否参加养老保险】选择【是】时,【养老缴费基数】不能为空|" }
                    } else if (!dictOk("AAA401", aaa401)) { nOk = "2"; msg = (msg ?: "") + "【是否参加养老保险】格式不正确|" }
                } else {
                    nOk = "2"; msg = (msg ?: "") + "当【是否参保】选择【是】时,【是否参加养老保险】不能为空|"
                }
                var aaa402 = s(rec["aaa402"])
                if (!aaa402.isNullOrBlank()) {
                    aaa402 = stripDash(aaa402)
                    if (dictOk("AAA402", aaa402) && aaa402 == "1") {
                        val b = s(rec["aaa302"])
                        if (!b.isNullOrBlank()) {
                            if (b.trim().toBigDecimalOrNull() == null) { nOk = "2"; msg = (msg ?: "") + "【医保缴费基数】格式不正确|" }
                        } else { nOk = "2"; msg = (msg ?: "") + "当【是否参加医疗保险】选择【是】时,【医保缴费基数】不能为空|" }
                    } else if (!dictOk("AAA402", aaa402)) { nOk = "2"; msg = (msg ?: "") + "【是否参加医疗保险】格式不正确|" }
                } else {
                    nOk = "2"; msg = (msg ?: "") + "当【是否参保】选择【是】时,【是否参加医疗保险】不能为空|"
                }
                var aaa403 = s(rec["aaa403"])
                if (!aaa403.isNullOrBlank()) {
                    aaa403 = stripDash(aaa403)
                    if (dictOk("AAA403", aaa403) && aaa403 == "1") {
                        val b = s(rec["aaa304"])
                        if (!b.isNullOrBlank()) {
                            if (b.trim().toBigDecimalOrNull() == null) { nOk = "2"; msg = (msg ?: "") + "【失业缴费基数】格式不正确|" }
                        } else { nOk = "2"; msg = (msg ?: "") + "当【是否参加失业保险】选择【是】时,【失业缴费基数】不能为空|" }
                    } else if (!dictOk("AAA403", aaa403)) { nOk = "2"; msg = (msg ?: "") + "【是否参加失业保险】格式不正确|" }
                } else {
                    nOk = "2"; msg = (msg ?: "") + "当【是否参保】选择【是】时,【是否参加失业保险】不能为空|"
                }
                var aaa404 = s(rec["aaa404"])
                if (!aaa404.isNullOrBlank()) {
                    aaa404 = stripDash(aaa404)
                    if (dictOk("AAA404", aaa404) && aaa404 == "1") {
                        val b = s(rec["aaa304"]) // 源: 工伤基数复用失业列
                        if (!b.isNullOrBlank()) {
                            if (b.trim().toBigDecimalOrNull() == null) { nOk = "2"; msg = (msg ?: "") + "【工伤缴费基数】格式不正确|" }
                        } else { nOk = "2"; msg = (msg ?: "") + "当【是否参加工伤保险】选择【是】时,【工伤缴费基数】不能为空|" }
                    } else if (!dictOk("AAA404", aaa404)) { nOk = "2"; msg = (msg ?: "") + "【是否参加工伤保险】格式不正确|" }
                } else {
                    nOk = "2"; msg = (msg ?: "") + "当【是否参加工伤保险】选择【是】时,【是否参加工伤保险】不能为空|"
                }
                var aaa405 = s(rec["aaa405"])
                if (!aaa405.isNullOrBlank()) {
                    aaa405 = stripDash(aaa405)
                    if (dictOk("AAA405", aaa405) && aaa405 == "1") {
                        val b = s(rec["aaa306"])
                        if (!b.isNullOrBlank()) {
                            if (b.trim().toBigDecimalOrNull() == null) { nOk = "2"; msg = (msg ?: "") + "【生育缴费基数】格式不正确|" }
                        } else { nOk = "2"; msg = (msg ?: "") + "当【是否参加生育保险】选择【是】时,【生育缴费基数】不能为空|" }
                    } else if (!dictOk("AAA405", aaa405)) { nOk = "2"; msg = (msg ?: "") + "【是否参加生育保险】格式不正确|" }
                } else {
                    nOk = "2"; msg = (msg ?: "") + "当【是否参保】选择【是】时,【是否参加生育保险】不能为空|"
                }
                var aaa407 = s(rec["aaa407"])
                if (!aaa407.isNullOrBlank()) {
                    aaa407 = stripDash(aaa407)
                    if (dictOk("AAA407", aaa407)) {
                        if (aaa407 == "1") {
                            // 源: IF AAA407 IS NOT NULL(恒真) TO_NUMBER(AAA407) — 旗当基数, 死门
                            val b = s(rec["atb90s"])
                            if (!b.isNullOrBlank()) {
                                if (b.trim().toBigDecimalOrNull() == null) { nOk = "2"; msg = (msg ?: "") + "【默认公积金比例】格式不正确|" }
                            } else { nOk = "2"; msg = (msg ?: "") + "当【是否缴纳公积金】选择【是】时,【默认公积金比例】不能为空|" }
                        }
                    } else { nOk = "2"; msg = (msg ?: "") + "【是否缴纳公积金】格式不正确|" }
                } else {
                    nOk = "2"; msg = (msg ?: "") + "当【是否参保】选择【是】时,【是否缴纳公积金】不能为空|"
                }
            }
            var aaa406 = s(rec["aaa406"])
            if (!aaa406.isNullOrBlank()) {
                aaa406 = stripDash(aaa406)
                if (!dictOk("AAA406", aaa406)) { nOk = "2"; msg = (msg ?: "") + "【是否参加商业意外险】格式不正确|" }
            } else {
                nOk = "2"; msg = (msg ?: "") + "【是否参加商业意外险】不能为空|"
            }
            if (s(rec["bbb001"]).isNullOrBlank()) { nOk = "2"; msg = (msg ?: "") + "【工资账号】不能为空|" }
            val atc90aq = s(rec["atc90aq"])
            if (!atc90aq.isNullOrBlank() && atc90aq.trim().toBigDecimalOrNull() == null) {
                nOk = "2"; msg = (msg ?: "") + "【年度包干经费】格式不正确|"
            }
            val atc90ar = s(rec["atc90ar"])
            if (!atc90ar.isNullOrBlank() && !odYm(atc90ar)) {
                nOk = "2"; msg = (msg ?: "") + "【调薪月份】格式不正确|"
            }
            if (nOk == "2") {
                jdbc.update("UPDATE tc90_bp SET ace10a=?, ace10b=? WHERE id=?::numeric", nOk, msg, n(rec["id"]))
            } else {
                // 源: UPDATE TC90_BP SET ROW=REC (清洗值+aac001+aaa101 回写的可观测等价)
                jdbc.update(
                    """UPDATE tc90_bp SET aac002=?, aac003=?, aac001=?::numeric, atc90t1=?, atc90t2=?, atc90t3=?,
                       atc90t4=?, atc90t5=?, atc90t6=?, atc909=?, atc90a=?, atc907=?, atc90aa=?, atc90ag=?,
                       atc90ah=?, atc90aj=?, atc90am=?, atc90g=?, atc90h=?, aaa101=?, ace10a=?
                       WHERE id=?::numeric""",
                    aac002, aac003, n(aac001), atc90t1, atc90t2, atc90t3, atc90t4, atc90t5, atc90t6,
                    atc909, atc90a, atc907, atc90aa, stripDash(s(rec["atc90ag"])),
                    atc90ah, stripDash(s(rec["atc90aj"])), stripDash(s(rec["atc90am"])),
                    atc90g, atc90h, aaa101, "3", n(rec["id"]))
            }
        }
        ok1()
    } catch (e: Se) {
        when (e.m) {
            "__USER__" -> outerCheck("批量导入合同信息校验出错，错误信息：")
            else -> fail(err, "批量导入合同信息校验出错，错误信息：${e.m}，请将错误信息发给维护工程师")
        }
    } catch (e: Exception) {
        fail(err, "批量导入合同信息校验出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
    }

    // ============================================================
    // PRC_COMMIT_TC90_IMP
    // ============================================================
    fun commitTc90(p: Map<String, Any?>): Map<String, Any?> = try {
        val ace100 = s(p["ace100"])
        val aab001 = s(p["aab001"])
        val atb930 = s(p["atb930"])
        val v93 = jdbc.queryForList(
            "SELECT * FROM v_ab01_tb90_tb93 WHERE atb930=?::numeric", atb930?.toLongOrNull()).firstOrNull()
            ?: throw Se("ORA-01403: 未找到任何数据")
        val ab01 = jdbc.queryForList(
            "SELECT * FROM ab01 WHERE aab001=?::numeric", aab001?.toLongOrNull()).firstOrNull()
            ?: throw Se("ORA-01403: 未找到任何数据")
        val rows = jdbc.queryForList(
            "SELECT * FROM tc90_bp WHERE ace10a='3' AND ace100=?::numeric ORDER BY id", ace100?.toLongOrNull())
        for (rec in rows) {
            var nOk = 1
            var msg: String? = null
            try {
                val ac01 = jdbc.queryForList(
                    "SELECT * FROM ac01 WHERE aac001=?::numeric", n(rec["aac001"])).firstOrNull()
                    ?: run {
                        nOk = 0; msg = (msg ?: "") + "获取基本信息出错|"; throw Se("__ROW__")
                    }
                if (jdbc.queryForObject(
                        "SELECT COUNT(1) FROM tc90 WHERE aae100='1' AND atb90r='3' AND aac001=?::numeric",
                        Long::class.java, n(rec["aac001"])) > 0) {
                    nOk = 0; msg = (msg ?: "") + "该人员已经存在有效的派遣合同|"; throw Se("__ROW__")
                }
                if (jdbc.queryForObject(
                        "SELECT COUNT(1) FROM tc90 WHERE atb90r<>'3' AND atb90r<>'5' AND aac001=?::numeric",
                        Long::class.java, n(rec["aac001"])) > 0) {
                    nOk = 0; msg = (msg ?: "") + "该人员存在审核流程中的派遣合同|"; throw Se("__ROW__")
                }
                val atc900 = jdbc.queryForObject("SELECT nextval('seq_tc90_atc900')", Long::class.java)
                val baz1 = jdbc.queryForObject("SELECT nextval('seq_sys_baz001')", Long::class.java)
                val baz2 = jdbc.queryForObject("SELECT nextval('seq_sys_baz002')", Long::class.java)
                val atb910 = jdbc.queryForObject("SELECT nextval('seq_tb91_atb910')", Long::class.java)
                val r90 = LinkedHashMap<String, Any?>()
                r90["atc900"] = atc900; r90["baz001"] = baz1; r90["baz002"] = baz2
                // AC01 → TC90 人员面
                val acMap = mapOf(
                    "aac001" to "aac001", "aac002" to "aac002", "aac003" to "aac003", "aac004" to "aac004",
                    "aac006" to "aac006", "aab299" to "cab299", "bab305" to "cab305", "aac017" to "aac017",
                    "aac011" to "aac011", "aac024" to "aac024", "aae006" to "aae007", "aac009" to "aac009",
                    "aac005" to "aac005", "aac033" to "aac033", "aae005" to "aae005", "aac181" to "aac181",
                    "aac180" to "aac180", "aac182" to "aac182", "aac183" to "aac183", "aac007" to "aac007",
                    "aac015" to "aac015", "aac184" to "aac184", "aca111" to "aca111", "aca112" to "aca112",
                    "aac014" to "aac014", "bac014" to "bac014", "aac185" to "aac185", "aac025" to "aac025",
                    "aae008" to "aae008", "atc902" to "aae006", "atc90r" to "atc90r", "aae009" to "aae009",
                    "aae00a" to "aae00a", "aae00b" to "aae00b", "aac013" to "aac013", "aae00p" to "aae00p")
                for ((k, src) in acMap) r90[k] = ac01[src]
                // 年龄
                val born = s(ac01["aac006"])?.take(10)
                if (born != null && born.length >= 10) try {
                    val b = java.time.LocalDate.parse(born)
                    r90["atc901"] = java.time.temporal.ChronoUnit.YEARS.between(b, java.time.LocalDate.now())
                } catch (e: Exception) { r90["atc901"] = null }
                // 老员工
                val oldCnt = jdbc.queryForObject(
                    """SELECT COUNT(1) FROM tc90 WHERE atb90r='5' AND aab001=?::numeric AND aac001=?::numeric""",
                    Long::class.java, n(v93["aab001"]), n(ac01["aac001"]))
                r90["atc90af"] = if (oldCnt > 0) "1" else "0"
                r90["aae100"] = "1"
                for (k in listOf("atb930", "atb900", "aab001", "id", "aab004", "atb90ab", "atb90ad", "atb904", "atb903", "bbb002")) {
                    r90[k] = v93[k]
                }
                r90["atc90x"] = v93["aab004"]
                r90["ccc001"] = "1"
                r90["aab001_1"] = ab01["aab001"]; r90["id_1"] = ab01["id"]; r90["aab004_1"] = ab01["aab004"]
                r90["atc90f"] = "1"
                // 源: TO_CHAR(TO_DATE(REC.ATC904,'yyyy-mm-dd'),'yyyyMM'); 格式错 → ORA-01861 → 整体 -1
                r90["atc904"] = ymOf(pd(rec["atc904"]))
                r90["atc905"] = rec["atc905"]; r90["atc907"] = rec["atc907"]; r90["atc908"] = rec["atc908"]
                r90["atc909"] = rec["atc909"]; r90["atc90a"] = rec["atc90a"]
                r90["atc90b"] = pd(rec["atc90b"]); r90["atc90c"] = pd(rec["atc90c"]); r90["atc90d"] = pd(rec["atc90d"])
                r90["atc90e"] = java.sql.Timestamp(System.currentTimeMillis())
                if (s(rec["atc909"]) in setOf("01", "07")) {
                    for (k in listOf("atc90g", "atc90h", "aaa100", "aaa101", "aaa301", "aaa302", "aaa303",
                            "aaa304", "aaa305", "aaa306", "atb90s", "aaa402", "aaa403", "aaa404", "aaa405",
                            "aaa406", "aaa407")) {
                        r90[k] = rec[k]
                    }
                    r90["aaa401"] = rec["atb90s"] // 源: R_TC90.AAA401 := REC.ATB90S 复制粘贴错, 忠实
                    if (s(rec["atc90g"]) == "1") {
                        // 源: TO_CHAR(ADD_MONTHS(R_TC90.ATC90B,1),'yyyyMM')
                        val ym = ymOfPlus1(r90["atc90b"])
                        r90["aaa201"] = ym; r90["aaa501"] = ym
                    } else { r90["aaa201"] = null; r90["aaa501"] = null }
                } else {
                    for (k in listOf("atc90h", "aaa100", "aaa101", "aaa301", "aaa302", "aaa303", "aaa304",
                            "aaa305", "aaa306", "atb90s", "aaa201", "aaa501")) r90[k] = null
                    r90["atc90g"] = "0"
                    for (k in listOf("aaa402", "aaa403", "aaa404", "aaa405", "aaa406", "aaa407")) r90[k] = "0"
                    r90["aaa401"] = null
                }
                for (k in listOf("aaa001", "aaa002", "aaa003", "aaa004", "bbb001", "atc90q", "atc90t1",
                        "atc90t2", "atc90t3", "atc90t4", "atc90t5", "atc90t6", "atc90aa", "atc90ah",
                        "atc90aj", "atc90am", "atc90an", "atc90aq", "atc90ar")) {
                    r90[k] = rec[k]
                }
                r90["atc90q"] = pd(rec["atc90q"])
                if (s(rec["atc90aa"]) == "1") {
                    r90["atc90ab"] = pd(rec["atc90ab"]); r90["atc90ac"] = pd(rec["atc90ac"])
                    r90["atc90ad"] = rec["atc90ad"]; r90["atc90ae"] = pd(rec["atc90ae"]); r90["atc90ag"] = rec["atc90ag"]
                } else {
                    for (k in listOf("atc90ab", "atc90ac", "atc90ad", "atc90ae", "atc90ag")) r90[k] = null
                }
                if (s(rec["atc90ah"]) == "1") {
                    r90["atc90aj"] = rec["atc90aj"]; r90["atc90ak"] = pd(rec["atc90ak"])
                    r90["atc90al"] = pd(rec["atc90al"]); r90["atc90am"] = rec["atc90am"]; r90["atc90an"] = rec["atc90an"]
                } else {
                    for (k in listOf("atc90aj", "atc90ak", "atc90al", "atc90am", "atc90an")) r90[k] = null
                }
                r90["aae00b"] = s(rec["aae00b"])?.take(20)
                r90["atb90r"] = "2"; r90["atb910"] = atb910
                r90["atc90ai"] = "0"; r90["atc90at"] = "0"
                r90["aae011"] = p["aae011"]; r90["aae017"] = p["aae017"]; r90["aae019"] = p["aae019"]
                r90["aae020"] = p["aae020"]; r90["aae022"] = p["aae022"]
                r90["aae036"] = java.sql.Timestamp(System.currentTimeMillis())
                try {
                    s.insertRow("tc90", r90)
                } catch (e: Exception) {
                    nOk = 0; msg = (msg ?: "") + "插入合同信息出错${em1(e)}"; throw Se("__ROW__")
                }
                val r91 = LinkedHashMap<String, Any?>()
                r91["atb910"] = atb910; r91["baz001"] = baz1; r91["baz002"] = baz2
                r91["atb91z"] = atc900; r91["atb911"] = "20"; r91["atb912"] = "2"
                r91["atb913"] = "${s(ac01["aac003"])}于${java.time.LocalDate.now()}新增员工信息，请审核"
                r91["aae011"] = p["aae011"]; r91["aae017"] = p["aae017"]; r91["aae019"] = p["aae019"]
                r91["aae020"] = p["aae020"]; r91["aae022"] = p["aae022"]
                r91["aae036"] = java.sql.Timestamp(System.currentTimeMillis())
                try {
                    s.insertRow("tb91", r91)
                } catch (e: Exception) {
                    nOk = 0; msg = (msg ?: "") + "插入审核表信息出错${em1(e)}"; throw Se("__ROW__")
                }
                jdbc.update("UPDATE tc90_bp SET ace10a='1' WHERE id=?::numeric", n(rec["id"]))
            } catch (e: Se) {
                if (e.m == "__ROW__") {
                    jdbc.update("UPDATE tc90_bp SET ace10a=?, ace10b=? WHERE id=?::numeric",
                        nOk.toString(), msg, n(rec["id"]))
                } else throw e
            }
        }
        ok1()
    } catch (e: Se) {
        fail(err, "批量导入合同信息提交出错，错误信息：${e.m}，请将错误信息发给维护工程师")
    } catch (e: Exception) {
        fail(err, "批量导入合同信息提交出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
    }

    /** yyyy-mm-dd 宽松 → java date (TO_DATE(rec,'yyyy-mm-dd')) */
    private fun pd(v: Any?): Any? {
        val raw = s(v) ?: return null
        if (!odYmd(raw)) throw Se("ORA-01861: 文字与格式字符串不匹配")
        val d = raw.filter { it.isDigit() }
        val rest = d.substring(4)
        val (mm, dd) = when (rest.length) {
            4 -> rest.substring(0, 2) to rest.substring(2, 4)
            3 -> rest.substring(0, 1) to rest.substring(1, 3)
            else -> rest.substring(0, 1) to rest.substring(1, 2)
        }
        return java.sql.Date.valueOf(
            java.time.LocalDate.of(d.substring(0, 4).toInt(), mm.toInt(), dd.toInt()))
    }

    private fun odYmStr8(v: String?): String? {
        if (v.isNullOrBlank() || !odYmd(v)) return null
        val d = v.filter { it.isDigit() }
        val rest = d.substring(4)
        val (mm, dd) = when (rest.length) {
            4 -> rest.substring(0, 2) to rest.substring(2, 4)
            3 -> rest.substring(0, 1) to rest.substring(1, 3)
            else -> rest.substring(0, 1) to rest.substring(1, 2)
        }
        return "${d.substring(0, 4)}${mm.padStart(2, '0')}"
    }

    // ============================================================
    // PRC_CHECK_TC9W_IMP
    // ============================================================
    fun checkTc9w(ace100: String?, flag: String?): Map<String, Any?> = try {
        val rows = jdbc.queryForList(
            "SELECT * FROM tc9w_bp WHERE ace10a IS NULL AND ace100=?::numeric ORDER BY id",
            ace100?.toLongOrNull())
        if (flag == "bz") {
            for (rec in rows) {
                var nOk = "3"
                var msg: String? = null
                val aac002 = cleanId(s(rec["aac002"]))
                val aac003 = cleanName(s(rec["aac003"]))
                val parsed = hzCases.parseAac002(aac002 ?: "")
                var r9w: Map<String, Any?>? = null
                if (parsed[0] != 1) {
                    nOk = "2"; msg = (msg ?: "") + "公民身份证号码不合法|"
                } else {
                    val found = jdbc.queryForList(
                        """SELECT atc9w0, atc900 FROM tc9w WHERE atc9w9='1' AND atc9w8='1'
                           AND aac002=? AND aac003=?""", aac002, aac003)
                    when (found.size) {
                        0 -> { nOk = "2"; msg = (msg ?: "") + "不存在社保报增信息|" }
                        1 -> r9w = found[0]
                        else -> throw Se("ORA-01422: 实际返回的行数超出请求的行数")
                    }
                }
                var aac004 = s(rec["aac004"])
                if (!aac004.isNullOrBlank()) {
                    aac004 = aac004.take(1)
                    if (!dictOk("AAC004", aac004)) { nOk = "2"; msg = (msg ?: "") + "性别格式不正确|" }
                } else { nOk = "2"; msg = (msg ?: "") + "性别不能为空|" }
                var atc9w1 = s(rec["atc9w1"])
                if (!atc9w1.isNullOrBlank()) {
                    if (atc9w1.contains(".")) atc9w1 = atc9w1.substringBefore(".")
                    if (!odYm(atc9w1)) { nOk = "2"; msg = (msg ?: "") + "招录用时间(yyyyMM)格式不正确|" }
                } else { nOk = "2"; msg = (msg ?: "") + "招录用时间(yyyyMM)不能为空|" }
                val atc9w2 = s(rec["atc9w2"])
                if (!atc9w2.isNullOrBlank()) {
                    if (atc9w2.trim().toBigDecimalOrNull() == null) { nOk = "2"; msg = (msg ?: "") + "月收入格式不正确|" }
                } else { nOk = "2"; msg = (msg ?: "") + "月收入不能为空|" }
                var atc9wc = s(rec["atc9wc"])
                if (!atc9wc.isNullOrBlank()) {
                    atc9wc = atc9wc.take(5)
                    if (!dictOk("ATC9WC", atc9wc)) { nOk = "2"; msg = (msg ?: "") + "新增原因格式不正确|" }
                } else { nOk = "2"; msg = (msg ?: "") + "新增原因不能为空|" }
                var atc909 = s(rec["atc909"])
                if (!atc909.isNullOrBlank()) {
                    atc909 = atc909.take(2)
                    if (!dictOk("ATC909", atc909)) { nOk = "2"; msg = (msg ?: "") + "用工性质格式不正确|" }
                } else { nOk = "2"; msg = (msg ?: "") + "用工性质不能为空|" }
                var aac009 = s(rec["aac009"])
                if (!aac009.isNullOrBlank()) {
                    aac009 = aac009.take(2)
                    if (!dictOk("AAC009", aac009)) { nOk = "2"; msg = (msg ?: "") + "户口性质格式不正确|" }
                } else { nOk = "2"; msg = (msg ?: "") + "户口性质不能为空|" }
                val atc902 = s(rec["atc902"])
                if (!atc902.isNullOrBlank() && lenb(atc902) > 200) {
                    nOk = "2"; msg = (msg ?: "") + "通信地址输入过长|"
                }
                var aae007 = s(rec["aae007"])
                if (!aae007.isNullOrBlank()) {
                    if (aae007.contains(".")) aae007 = aae007.substringBefore(".")
                    if (lenb(aae007) != 6) { nOk = "2"; msg = (msg ?: "") + "邮编长度不正确|" }
                    else if (aae007.toBigDecimalOrNull() == null) { nOk = "2"; msg = (msg ?: "") + "邮编格式不正确|" }
                } else { nOk = "2"; msg = (msg ?: "") + "邮编不能为空|" }
                var aae005 = s(rec["aae005"])
                if (!aae005.isNullOrBlank()) {
                    if (aae005.contains(".")) aae005 = aae005.substringBefore(".")
                    if (lenb(aae005) > 50) { nOk = "2"; msg = (msg ?: "") + "联系电话输入过长|" }
                }
                val aae015 = s(rec["aae015"])
                if (!aae015.isNullOrBlank() && lenb(aae015) > 50) {
                    nOk = "2"; msg = (msg ?: "") + "邮箱输入过长|"
                }
                if (nOk == "2") {
                    jdbc.update("UPDATE tc9w_bp SET ace10a='2', ace10b=? WHERE id=?::numeric", msg, n(rec["id"]))
                } else {
                    // 源: 只写 ACE10A/ATC9W1/AAE007/AAE005/ATC9W0/ATC900 (清洗的 aac002/003 不回写)
                    jdbc.update(
                        """UPDATE tc9w_bp SET ace10a='3', atc9w1=?, aae007=?, aae005=?,
                           atc9w0=?::numeric, atc900=?::numeric WHERE id=?::numeric""",
                        atc9w1, aae007, aae005, n(r9w!!["atc9w0"]), n(r9w["atc900"]), n(rec["id"]))
                }
            }
        } else {
            for (rec in rows) {
                var nOk = "3"
                var msg: String? = null
                val found = jdbc.queryForList(
                    """SELECT atc9w0, atc900 FROM tc9w WHERE atc9w9='0' AND atc9w8='1'
                       AND aac002=? AND aac003=?""", s(rec["aac002"]), s(rec["aac003"]))
                var r9w: Map<String, Any?>? = null
                when (found.size) {
                    0 -> { nOk = "2"; msg = (msg ?: "") + "不存在社保报减信息|" }
                    1 -> r9w = found[0]
                    else -> throw Se("ORA-01422: 实际返回的行数超出请求的行数")
                }
                val atc9w2 = s(rec["atc9w2"])
                if (!atc9w2.isNullOrBlank() && atc9w2.trim().toBigDecimalOrNull() == null) {
                    nOk = "2"; msg = (msg ?: "") + "申报工资格式不正确|"
                }
                var bp1 = s(rec["bp1"])
                if (!bp1.isNullOrBlank()) {
                    if (bp1.contains(".")) bp1 = bp1.substringBefore(".")
                    if (!odYm(bp1)) { nOk = "2"; msg = (msg ?: "") + "缴费截止年月格式不正确|" }
                } else { nOk = "2"; msg = (msg ?: "") + "缴费截止年月不能为空|" }
                var atc9we = s(rec["atc9we"])
                if (!atc9we.isNullOrBlank()) {
                    atc9we = atc9we.take(5)
                    if (!dictOk("ATC9WE", atc9we)) { nOk = "2"; msg = (msg ?: "") + "变动原因格式不正确|" }
                } else { nOk = "2"; msg = (msg ?: "") + "变动原因格式不能为空|" }
                if (nOk == "2") {
                    jdbc.update("UPDATE tc9w_bp SET ace10a='2', ace10b=? WHERE id=?::numeric", msg, n(rec["id"]))
                } else {
                    jdbc.update(
                        """UPDATE tc9w_bp SET ace10a='3', bp1=?, atc9w0=?::numeric, atc900=?::numeric
                           WHERE id=?::numeric""",
                        bp1, n(r9w!!["atc9w0"]), n(r9w["atc900"]), n(rec["id"]))
                }
            }
        }
        ok1()
    } catch (e: Se) {
        fail(err, "社保报增导入校验失败，错误信息：${e.m}，请将错误信息发给维护工程师")
    } catch (e: Exception) {
        fail(err, "社保报增导入校验失败，错误信息：${em1(e)}，请将错误信息发给维护工程师")
    }

    // ============================================================
    // PRC_COM_TC9W_IMP
    // ============================================================
    fun comTc9w(ace100: String?, flag: String?): Map<String, Any?> = try {
        val rows = jdbc.queryForList(
            "SELECT * FROM tc9w_bp WHERE ace10a='3' AND ace100=?::numeric ORDER BY id", ace100?.toLongOrNull())
        if (flag == "bz") {
            for (rec in rows) {
                try {
                    val w1 = s(rec["atc9w1"])
                    jdbc.update(
                        """UPDATE tc9w SET atc9w1=?,
                           atc909=?, atc9w2=?, aae007=?, aae005=?, aae015=?, atc902=?,
                           aac004=?, atc9wc=?, aac009=? WHERE atc9w0=?::numeric""",
                        if (w1.isNullOrBlank()) null else ymd01(w1),
                        sub0(s(rec["atc909"]), 2), rec["atc9w2"], rec["aae007"], rec["aae005"],
                        rec["aae015"], rec["atc902"], sub0(s(rec["aac004"]), 1),
                        sub0(s(rec["atc9wc"]), 5), sub0(s(rec["aac009"]), 2), n(rec["atc9w0"]))
                    jdbc.update(
                        """UPDATE tc90 SET aac009=?, aae005=?, aae008=?, atc9wc=? WHERE atc900=?::numeric""",
                        sub0(s(rec["aac009"]), 2), rec["aae005"], rec["aae007"],
                        sub0(s(rec["atc9wc"]), 5), n(rec["atc900"]))
                    jdbc.update("UPDATE tc9w_bp SET ace10a='1' WHERE id=?::numeric", n(rec["id"]))
                } catch (e: Exception) {
                    jdbc.update("UPDATE tc9w_bp SET ace10a='0', ace10b=? WHERE id=?::numeric",
                        em1(e), n(rec["id"]))
                }
            }
        } else {
            for (rec in rows) {
                try {
                    jdbc.update(
                        "UPDATE tc9w SET aaa202=?::numeric, atc9w2=?, atc9we=? WHERE atc9w0=?::numeric",
                        n(rec["bp1"]), rec["atc9w2"], sub0(s(rec["atc9we"]), 5), n(rec["atc9w0"]))
                    jdbc.update("UPDATE tc9w_bp SET ace10a='1' WHERE id=?::numeric", n(rec["id"]))
                } catch (e: Exception) {
                    jdbc.update("UPDATE tc9w_bp SET ace10a='0', ace10b=? WHERE id=?::numeric",
                        em1(e), n(rec["id"]))
                }
            }
        }
        ok1()
    } catch (e: Exception) {
        fail(err, "社保报增导入提交失败，错误信息：${em1(e)}，请将错误信息发给维护工程师")
    }

    /** TO_DATE(v||'01','yyyy-mm-dd') — yyyyMM 接 '01' 后按宽松 yyyy-mm-dd 解析 */
    private fun ymd01(v: String): Any? {
        if (!odYm(v)) throw Se("ORA-01861: 文字与格式字符串不匹配")
        return java.sql.Date.valueOf(java.time.LocalDate.of(
            v.substring(0, 4).toInt(), v.substring(4, 6).toInt(), 1))
    }

    // ============================================================
    // PRC_CHECK_AA97_IMP
    // ============================================================
    fun checkAa97(ace100: String?, flag: String?, aaa971: String?): Map<String, Any?> = try {
        var apcode = 1 // gjj/bp/check 旗 PARSE 返回码不回置 → 残留
        val rows = jdbc.queryForList(
            "SELECT * FROM aa97_bp WHERE ace10a IS NULL AND ace100=?::numeric ORDER BY id",
            ace100?.toLongOrNull())
        when (flag) {
            "aa97_bp_sb" -> {
                jdbc.update("DELETE FROM aa97_bp WHERE type='1' AND aaa971=? AND ace100<>?::numeric",
                    aaa971, ace100?.toLongOrNull())
                for (rec in rows) {
                    var nOk = "3"
                    var msg: String? = null
                    try {
                        val aac002 = cleanId(s(rec["aac002"]))
                        val aac003 = cleanName(s(rec["aac003"]))
                        val parsed = hzCases.parseAac002(aac002 ?: "")
                        // 源: PRM_AAC002_18 => REC.AAC002 — 解析产物覆写行 aac002 (非法→NULL)
                        val aac002v = parsed[3] as String?
                        if (parsed[0] != 1) {
                            nOk = "2"; msg = "公民身份证号码不合法|"; throw Se("__ROW__")
                        }
                        val found = jdbc.queryForList(
                            """SELECT * FROM tc90 WHERE ((atb90r='3' AND aae100='1')
                               OR (aae100='0' AND atb90r='5' AND atc90i>=?::date))
                               AND aac002=? AND aac003=?""",
                            java.sql.Date.valueOf(aaa971Month(aaa971)), aac002v, aac003)
                        val r90 = when (found.size) {
                            0 -> { nOk = "2"; msg = "未查询到劳动合同"; throw Se("__ROW__") }
                            1 -> found[0]
                            else -> { nOk = "2"; msg = "查询到多条有效劳动合同"; throw Se("__ROW__") }
                        }
                        // TO_NUMBER 接 NO_DATA_FOUND=死处理器: NULL 不报错, 转换错外抛 → 整体 -1
                        for (k in listOf("aaa301", "aaa973")) {
                            val v = s(rec[k])
                            if (!v.isNullOrBlank() && v.trim().toBigDecimalOrNull() == null) {
                                throw Se("ORA-01722: 无效数字")
                            }
                        }
                        var aae013 = s(rec["aae013"])
                        if (aae013?.contains(".") == true) aae013 = aae013.substringBefore(".")
                        jdbc.update(
                            """UPDATE aa97_bp SET aac002=?, aac003=?, atc900=?::numeric, atb930=?::numeric,
                               atb900=?::numeric, aab001=?::numeric, aac001=?::numeric, aae013=?, ace10a='3'
                               WHERE id=?::numeric""",
                            aac002v, aac003, n(r90["atc900"]), n(r90["atb930"]), n(r90["atb900"]),
                            n(r90["aab001"]), n(r90["aac001"]), aae013, n(rec["id"]))
                    } catch (e: Se) {
                        if (e.m == "__ROW__") {
                            jdbc.update("UPDATE aa97_bp SET ace10a=?, ace10b=? WHERE id=?::numeric",
                                nOk, msg, n(rec["id"]))
                        } else throw e
                    }
                }
            }
            "aa97_bp_gjj" -> {
                for (rec in rows) {
                    var nOk = "3"
                    var msg: String? = null
                    try {
                        val aac002 = cleanId(s(rec["aac002"]))
                        val aac003 = cleanName(s(rec["aac003"]))
                        val parsed = hzCases.parseAac002(aac002 ?: "")
                        // 源: PARSE 输出无检查但 PRM_APPCODE 被逐行覆写(末行胜), REC.AAC002 被覆写
                        apcode = parsed[0] as Int
                        val aac002v = parsed[3] as String?
                        val found = jdbc.queryForList(
                            """SELECT * FROM tc90 WHERE atb90r='3' AND aae100='1'
                               AND aac002=? AND aac003=?""", aac002v, aac003)
                        val r90 = when (found.size) {
                            0 -> { nOk = "2"; msg = "未查询到劳动合同"; throw Se("__ROW__") }
                            1 -> found[0]
                            else -> throw Se("ORA-01422: 实际返回的行数超出请求的行数")
                        }
                        if (s(rec["aaa973"]).isNullOrBlank()) {
                            nOk = "2"; msg = "上年度平均月工资不能为空。"; throw Se("__ROW__")
                        }
                        s(rec["aaa973"])!!.toBigDecimalOrNull() ?: throw Se("ORA-01722: 无效数字")
                        jdbc.update(
                            """UPDATE aa97_bp SET aac002=?, aac003=?, atc900=?::numeric, atb930=?::numeric,
                               atb900=?::numeric, aab001=?::numeric, aac001=?::numeric, ace10a='3'
                               WHERE id=?::numeric""",
                            aac002v, aac003, n(r90["atc900"]), n(r90["atb930"]), n(r90["atb900"]),
                            n(r90["aab001"]), n(r90["aac001"]), n(rec["id"]))
                    } catch (e: Se) {
                        if (e.m == "__ROW__") {
                            jdbc.update("UPDATE aa97_bp SET ace10a=?, ace10b=? WHERE id=?::numeric",
                                nOk, msg, n(rec["id"]))
                        } else throw e
                    }
                }
            }
            "aa97_bp" -> {
                jdbc.update("DELETE FROM aa97_bp WHERE type='2' AND aaa971=? AND ace100<>?::numeric",
                    aaa971, ace100?.toLongOrNull())
                for (rec in rows) {
                    var nOk = "3"
                    var msg: String? = null
                    try {
                        val aac002 = cleanId(s(rec["aac002"]))
                        val aac003 = cleanName(s(rec["aac003"]))
                        val parsed = hzCases.parseAac002(aac002 ?: "")
                        apcode = parsed[0] as Int // 源: 逐行覆写(末行胜)
                        val aac002v = parsed[3] as String?
                        val found = jdbc.queryForList(
                            """SELECT aaa970 FROM aa97 WHERE aaa971=? AND aac002=? AND aac003=?""",
                            s(rec["aaa971"]), aac002v, aac003)
                        if (found.isEmpty()) {
                            nOk = "2"; msg = "未查询到此人调整基数的信息。"; throw Se("__ROW__")
                        }
                        if (s(rec["aaa973"]).isNullOrBlank()) {
                            nOk = "2"; msg = "上年度平均月工资不能为空。"; throw Se("__ROW__")
                        }
                        s(rec["aaa973"])!!.toBigDecimalOrNull() ?: throw Se("ORA-01722: 无效数字")
                        var aae013 = s(rec["aae013"])
                        if (aae013?.contains(".") == true) aae013 = aae013.substringBefore(".")
                        jdbc.update(
                            """UPDATE aa97_bp SET aac002=?, aac003=?, aae013=?, ace10a='3' WHERE id=?::numeric""",
                            aac002v, aac003, aae013, n(rec["id"]))
                    } catch (e: Se) {
                        if (e.m == "__ROW__") {
                            jdbc.update("UPDATE aa97_bp SET ace10a=?, ace10b=? WHERE id=?::numeric",
                                nOk, msg, n(rec["id"]))
                        } else throw e
                    }
                }
            }
            "aa97_bp_check" -> {
                jdbc.update("DELETE FROM aa97_bp WHERE type='3' AND aaa971=? AND ace100<>?::numeric",
                    aaa971, ace100?.toLongOrNull())
                for (rec in rows) {
                    var nOk = "3"
                    var msg: String? = null
                    try {
                        val aac002 = cleanId(s(rec["aac002"]))
                        val aac003 = cleanName(s(rec["aac003"]))
                        val parsed = hzCases.parseAac002(aac002 ?: "")
                        apcode = parsed[0] as Int // 源: 逐行覆写(末行胜)
                        val aac002v = parsed[3] as String?
                        val found = jdbc.queryForList(
                            """SELECT aaa970, aaa973 FROM aa97 WHERE aaa971=? AND aac002=? AND aac003=?""",
                            s(rec["aaa971"]), aac002v, aac003)
                        val r97 = found.firstOrNull() ?: run {
                            nOk = "2"; msg = "未查询到此人调整基数的信息。"; throw Se("__ROW__")
                        }
                        // 落地体(user_source): NULL 门置 msg 后 RAISE → 行级 '2' (pkg_all dump 缺 RAISE=陈旧)
                        if (s(rec["aaa973"]).isNullOrBlank()) {
                            nOk = "2"; msg = "上年度平均月工资不能为空。"
                            throw Se("__ROW__")
                        }
                        val bpVal = s(rec["aaa973"])!!.toBigDecimalOrNull() ?: throw Se("ORA-01722: 无效数字")
                        val dbVal = r97["aaa973"]?.let { n(it) }
                        if (dbVal != null && bpVal.compareTo(dbVal) != 0) {
                            nOk = "2"; msg = "该员工2次本年度数据不一致,请重新核对"; throw Se("__ROW__")
                        }
                        jdbc.update(
                            "UPDATE aa97_bp SET aac002=?, aac003=?, ace10a='3' WHERE id=?::numeric",
                            aac002v, aac003, n(rec["id"]))
                    } catch (e: Se) {
                    when (e.m) {
                        "__ROW__" -> jdbc.update("UPDATE aa97_bp SET ace10a=?, ace10b=? WHERE id=?::numeric",
                            nOk, msg, n(rec["id"]))
                        else -> throw e
                    }
                    }
                }
            }
        }
        if (apcode != 1) mapOf("appCode" to apcode, "errMsg" to null) else ok1()
    } catch (e: Se) {
        when (e.m) {
            "ORA-01722: 无效数字" -> fail(err, "派遣员工工资基数导入校验出错，错误信息：${e.m}，请将错误信息发给维护工程师")
            else -> fail(err, "派遣员工工资基数导入校验出错，错误信息：${e.m}，请将错误信息发给维护工程师")
        }
    } catch (e: Exception) {
        fail(err, "派遣员工工资基数导入校验出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
    }

    /** TO_DATE(PRM_AAA971||'01','YYYYMM') → 'yyyy-MM-01' (yyyy=前4, mm=后2; day 被 mask 丢弃) */
    private fun aaa971Month(aaa971: String?): String {
        val v = aaa971 ?: ""
        if (v.length != 6 || !v.all { it.isDigit() }) throw Se("ORA-01861: 文字与格式字符串不匹配")
        return "${v.substring(0, 4)}-${v.substring(4, 6)}-01"
    }

    // ============================================================
    // PRC_COM_AA97_IMP
    // ============================================================
    fun comAa97(p: Map<String, Any?>): Map<String, Any?> {
        return try {
        val ace100 = s(p["ace100"])
        val flag = s(p["flag"])
        val aaa971 = s(p["aaa971"])
        val ymHi = (aaa971 ?: "") + "07"
        val ymLo = (aaa971 ?: "") + "06"
        val r98sb = jdbc.queryForList(
            """SELECT * FROM aa98 WHERE aaa981='1' AND aaa987<=?::numeric AND aaa988>=?::numeric""",
            ymHi.toLongOrNull(), ymLo.toLongOrNull()).singleOrNull()
            ?: return fail(err, "查询社保缴费范围出错。")
        val r98gjj = jdbc.queryForList(
            """SELECT * FROM aa98 WHERE aaa981='2' AND aaa987<=?::numeric AND aaa988>=?::numeric""",
            ymHi.toLongOrNull(), ymLo.toLongOrNull()).singleOrNull()
            ?: return fail(err, "查询公积金缴费范围出错。")
        val year = java.time.LocalDate.now().year.toString() // 源: TO_CHAR(SYSDATE,'YYYY')
        val rows = jdbc.queryForList(
            "SELECT * FROM aa97_bp WHERE ace10a='3' AND ace100=?::numeric ORDER BY id", ace100?.toLongOrNull())
        for (rec in rows) {
            var nOk: Any = 1
            var msg: String? = null
            try {
                when (flag) {
                    "aa97_bp_sb", "aa97_bp_gjj" -> {
                        val isSb = flag == "aa97_bp_sb"
                        val r90 = jdbc.queryForList(
                            """SELECT a.atb930, a.atb900, a.aab001, a.aac001, a.aac003, a.aac002, a.aab004,
                               a.aaa100, a.aaa101, a.aaa001, a.aaa002, a.aaa003, a.aaa004, a.aaa301,
                               a.aaa303, a.atc9v1, b.atb931
                               FROM tc90 a, tb93 b WHERE a.atb930=b.atb930 AND a.atc900=?::numeric""",
                            n(rec["atc900"])).firstOrNull() ?: run {
                            nOk = 0; msg = "未查询到合同信息"; throw Se("__ROW__")
                        }
                        val aaa970 = jdbc.queryForObject("SELECT nextval('seq_aa97_aaa970')", Long::class.java)
                        val baz1 = jdbc.queryForObject("SELECT nextval('seq_sys_baz001')", Long::class.java)
                        val baz2 = jdbc.queryForObject("SELECT nextval('seq_sys_baz002')", Long::class.java)
                        val r97 = LinkedHashMap<String, Any?>()
                        r97["aaa970"] = aaa970; r97["baz001"] = baz1; r97["baz002"] = baz2
                        r97["atc900"] = rec["atc900"]
                        r97["atb930"] = r90["atb930"]; r97["atb931"] = r90["atb931"]
                        r97["atb900"] = r90["atb900"]; r97["aab001"] = r90["aab001"]
                        r97["aac001"] = r90["aac001"]; r97["aac003"] = r90["aac003"]; r97["aac002"] = r90["aac002"]
                        r97["aab004"] = r90["aab004"]; r97["aaa100"] = r90["aaa100"]; r97["aaa101"] = r90["aaa101"]
                        r97["aaa301"] = rec["aaa301"]
                        r97["aaa301_1"] = r90["aaa301"]; r97["aaa303_1"] = r90["aaa303"]
                        r97["aaa971"] = year
                        r97["aae013"] = rec["aae013"]
                        r97["aae011"] = p["aae011"]; r97["aae017"] = p["aae017"]
                        r97["aae036"] = java.sql.Timestamp(System.currentTimeMillis())
                        r97["aae019"] = p["aae019"]; r97["aae020"] = p["aae020"]; r97["aae022"] = p["aae022"]
                        r97["aaa97a"] = rec["aaa979"] // 源: AAA97A:=REC.AAA979
                        r97["aaa001"] = rec["aaa97a"] // 源: AAA001:=REC.AAA97A (交换错忠实)
                        r97["aaa97d"] = "${year}01"; r97["aaa972"] = "${year}06"
                        r97["atc9v1"] = r90["atc9v1"]
                        r97["aaa97c"] = "1"
                        if (!isSb) {
                            r97["aae100"] = "0"; r97["aaa97b"] = "0"
                            r97["aaa974"] = rec["aaa973"]
                            r97["aaa97g"] = if (n(rec["aaa973"]).compareTo(n(r90["aaa303"])) == 0) null else "1"
                        }
                        // DUP 预探测(bc08 先例): PG 同步库无 UK, 以业务键探在
                        val dup = jdbc.queryForObject(
                            """SELECT COUNT(1) FROM aa97 WHERE atb900=?::numeric AND atc900=?::numeric
                               AND aaa971=?""",
                            Long::class.java, n(r90["atb900"]), n(rec["atc900"]), year) > 0
                        if (dup) {
                            if (isSb) {
                                jdbc.update(
                                    """UPDATE aa97 SET aaa301=?::numeric, aaa973=NULL, aaa974=NULL, aae013=?
                                       WHERE atb900=?::numeric AND atc900=?::numeric AND aaa971=?""",
                                    n(r97["aaa301"]), r97["aae013"], n(r90["atb900"]), n(rec["atc900"]), year)
                                // 源: AAA973=R_AA97.AAA973(s 分支未赋值→NULL), AAA974 同
                            } else {
                                val gjj985 = nvl0(r98gjj["aaa985"])
                                jdbc.update(
                                    """UPDATE aa97 SET aaa974=?::numeric,
                                       aaa97g=(CASE WHEN aaa303_1 < ?::numeric THEN '1'
                                                  WHEN ?::numeric = aaa303_1 THEN NULL ELSE '1' END)
                                       WHERE atb900=?::numeric AND atc900=?::numeric AND aaa971=?""",
                                    n(r97["aaa974"]), gjj985, n(rec["aaa973"]), n(r90["atb900"]),
                                    n(rec["atc900"]), year)
                            }
                        } else {
                            try {
                                s.insertRow("aa97", r97)
                            } catch (e: Exception) {
                                nOk = 0; msg = "插入工资基数表失败,${em1(e)}"; throw Se("__ROW__")
                            }
                        }
                        jdbc.update("UPDATE aa97_bp SET ace10a=? WHERE id=?::numeric", nOk.toString(), n(rec["id"]))
                    }
                    "aa97_bp" -> {
                        val r97 = jdbc.queryForList(
                            "SELECT aaa970, aaa301, aaa303_1 FROM aa97 WHERE aaa971=? AND aac002=? AND aac003=?",
                            s(rec["aaa971"]), s(rec["aac002"]), s(rec["aac003"])).firstOrNull() ?: run {
                            nOk = "2"; msg = "未查询到此人调整基数的信息。"; throw Se("__ROW__")
                        }
                        val sb985 = nvl0(r98sb["aaa985"])
                        val bpVal = n(rec["aaa973"])
                        jdbc.update(
                            """UPDATE aa97 SET aaa973=?::numeric,
                               aaa97f=(CASE WHEN aaa303_1 < ?::numeric THEN '1'
                                          WHEN ?::numeric = aaa301 THEN NULL ELSE '1' END),
                               aae013=? WHERE aaa970=?::numeric""",
                            bpVal, sb985, bpVal, rec["aae013"], n(r97["aaa970"]))
                        jdbc.update("UPDATE aa97_bp SET ace10a=? WHERE id=?::numeric", nOk.toString(), n(rec["id"]))
                    }
                    // 'aa97_bp_check' 不在 COM 分派 → 静默 (code=1)
                }
            } catch (e: Se) {
                if (e.m == "__ROW__") {
                    jdbc.update("UPDATE aa97_bp SET ace10a=?, ace10b=? WHERE id=?::numeric",
                        nOk.toString(), msg, n(rec["id"]))
                } else throw e
            }
        }
        ok1()
    } catch (e: Se) {
        fail(err, "派遣员工工资基数导入提交出错，错误信息：${e.m}，请将错误信息发给维护工程师")
    } catch (e: Exception) {
        fail(err, "派遣员工工资基数导入提交出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    // ============================================================
    // PKG_基本信息.PRC_COMM_AC01_IMP
    // ============================================================
    fun commAc01(p: Map<String, Any?>): Map<String, Any?> = try {
        val ace100 = s(p["ace100"])
        val rows = jdbc.queryForList(
            "SELECT * FROM ac01_bp WHERE ace10a='3' AND ace100=?::numeric ORDER BY id", ace100?.toLongOrNull())
        for (rec in rows) {
            var nOk = 1
            var msg: String? = null
            try {
                if (jdbc.queryForObject(
                        "SELECT COUNT(1) FROM ac01 WHERE aac002=?", Long::class.java, rec["aac002"]) > 0) {
                    nOk = 0; msg = (msg ?: "") + "该身份证号码已经存在，不能进行新增操作|"; throw Se("__ROW__")
                }
                if (jdbc.queryForObject(
                        "SELECT COUNT(1) FROM ac01 WHERE aae00b=?", Long::class.java, rec["aae00b"]) > 0) {
                    nOk = 0; msg = (msg ?: "") + "员工号已经存在|"; throw Se("__ROW__")
                }
                val aac001 = jdbc.queryForObject("SELECT nextval('seq_ac01_aac001')", Long::class.java)
                val baz1 = jdbc.queryForObject("SELECT nextval('seq_sys_baz001')", Long::class.java)
                val baz2 = jdbc.queryForObject("SELECT nextval('seq_sys_baz002')", Long::class.java)
                val r = LinkedHashMap<String, Any?>()
                r["aac001"] = aac001; r["baz001"] = baz1; r["baz002"] = baz2
                // 直拷列
                for (k in listOf("aac002", "aac003", "aac004", "aac005", "aac009", "aac024", "aac011",
                        "aac033", "aac017", "aac182", "aac183", "age", "aab299", "bab305", "cab299",
                        "cab305", "aab301", "aac010", "aac015", "aca111", "aca112", "aac014", "bac014",
                        "aae008", "atc90r", "acc029", "aac013", "aae00p")) {
                    r[k] = rec[k]
                }
                // TO_DATE('yyyy-mm-dd') 列
                for (k in listOf("aac006", "aac181", "aac007", "aac184", "aac185")) {
                    r[k] = pdOrNull(rec[k])
                }
                // SUBSTR(,0,n) 截断列
                val cuts = mapOf("aac180" to 150, "aae005" to 50, "aae006" to 200, "aae007" to 200,
                    "aac025" to 100, "aae009" to 100, "aae00a" to 20, "aae00b" to 20, "aae00c" to 20,
                    "aae00d" to 20, "aae00e" to 20, "aae00f" to 20, "aae00g" to 20, "aae00h" to 50,
                    "aae00i" to 50, "aae00j" to 50, "aae00k" to 50, "acc030" to 50, "aae00m" to 20,
                    "acc0m1" to 30, "aae00n" to 30)
                for ((k, ln) in cuts) r[k] = sub0(s(rec[k]), ln)
                r["aae011"] = p["aae011"]; r["aae017"] = p["aae017"]; r["aae019"] = p["aae019"]
                r["aae020"] = p["aae020"]; r["aae022"] = p["aae022"]
                r["aae036"] = java.sql.Timestamp(System.currentTimeMillis())
                try {
                    s.insertRow("ac01", r)
                } catch (e: Exception) {
                    nOk = 0; msg = (msg ?: "") + "插入基本信息出错${em1(e)}"; throw Se("__ROW__")
                }
                jdbc.update("UPDATE ac01_bp SET ace10a='1' WHERE id=?::numeric", n(rec["id"]))
            } catch (e: Se) {
                if (e.m == "__ROW__") {
                    jdbc.update("UPDATE ac01_bp SET ace10a=?, ace10b=? WHERE id=?::numeric",
                        nOk.toString(), msg, n(rec["id"]))
                } else throw e
            }
        }
        ok1()
    } catch (e: Se) {
        fail(err, "人员基本信息导入提交失败，错误信息：${e.m}，请将错误信息发给维护工程师")
    } catch (e: Exception) {
        fail(err, "人员基本信息导入提交失败，错误信息：${em1(e)}，请将错误信息发给维护工程师")
    }

    private fun pdOrNull(v: Any?): Any? {
        val raw = s(v) ?: return null
        if (raw.isBlank()) return null
        if (!odYmd(raw)) throw Se("ORA-01861: 文字与格式字符串不匹配")
        val d = raw.filter { it.isDigit() }
        val rest = d.substring(4)
        val (mm, dd) = when (rest.length) {
            4 -> rest.substring(0, 2) to rest.substring(2, 4)
            3 -> rest.substring(0, 1) to rest.substring(1, 3)
            else -> rest.substring(0, 1) to rest.substring(1, 2)
        }
        return java.sql.Date.valueOf(java.time.LocalDate.of(d.substring(0, 4).toInt(), mm.toInt(), dd.toInt()))
    }
}

// ============================================================
// /proc 注册面 (7 件)
// ============================================================
@Component
class TdImpChkTc90Proc(private val c: TdImpDomainCases) : ProcHandler {
    override fun procName() = "PKG_IMP.PRC_CHECK_TC90_IMP"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.checkTc90(params["ace100"]?.toString())
}

@Component
class TdImpCmtTc90Proc(private val c: TdImpDomainCases) : ProcHandler {
    override fun procName() = "PKG_IMP.PRC_COMMIT_TC90_IMP"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.commitTc90(params)
}

@Component
class TdImpChkTc9wProc(private val c: TdImpDomainCases) : ProcHandler {
    override fun procName() = "PKG_IMP.PRC_CHECK_TC9W_IMP"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.checkTc9w(params["ace100"]?.toString(), params["flag"]?.toString())
}

@Component
class TdImpComTc9wProc(private val c: TdImpDomainCases) : ProcHandler {
    override fun procName() = "PKG_IMP.PRC_COM_TC9W_IMP"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.comTc9w(params["ace100"]?.toString(), params["flag"]?.toString())
}

@Component
class TdImpChkAa97Proc(private val c: TdImpDomainCases) : ProcHandler {
    override fun procName() = "PKG_IMP.PRC_CHECK_AA97_IMP"
    @Transactional
    override fun handle(params: Map<String, Any?>) =
        c.checkAa97(params["ace100"]?.toString(), params["flag"]?.toString(), params["aaa971"]?.toString())
}

@Component
class TdImpComAa97Proc(private val c: TdImpDomainCases) : ProcHandler {
    override fun procName() = "PKG_IMP.PRC_COM_AA97_IMP"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.comAa97(params)
}

@Component
class TdImpCommAc01Proc(private val c: TdImpDomainCases) : ProcHandler {
    override fun procName() = "PKG_基本信息.PRC_COMM_AC01_IMP"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.commAc01(params)
}
