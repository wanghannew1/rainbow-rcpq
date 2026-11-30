package com.jlrc.rcpq.service.td

import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.stereotype.Component
import org.springframework.transaction.annotation.Transactional
import com.jlrc.rcpq.service.proc.ProcHandler
import org.springframework.transaction.interceptor.TransactionAspectSupport
import java.math.BigDecimal
import java.math.BigInteger

/**
 * 桥单 20261201-069 B6-7 基建/杂项收官波 10 件移植 (11 件名单中 JOB.CHECK_TC90 死码结案).
 *
 * SET_PARAM / F_ID / P_UPDATE_VALUE / P_DELETE (PKG_COMMON 四件),
 * PRC_获取节点的路径 / PRC_单位树维护 (PKG_基本信息),
 * PRC_GET_ATC90D / PRC_CHANGE_EJDW / PRC_CREATE_XQ (PKG_RCPQ_HM 三件),
 * PRC_变更结算单元名称 (PKG_SYNCHR_UPDATE, 行39).
 * 死码结案: PKG_JOB.PRC_CHECK_TC90 (user_jobs/scheduler 双零挂载 + DB 内零调用者, 考据随回执).
 * F_ID 考据: 消费面=外部应用层经通用过程通道 (DB 内零包外调用者), 移植为独立 /proc 面.
 */
@Component
class TdInfraCases(private val jdbc: JdbcTemplate) {

    private class Se(val m: String) : RuntimeException(m)

    private fun fail(code: Int, msg: String?): Map<String, Any?> {
        if (code < 1) TransactionAspectSupport.currentTransactionStatus().setRollbackOnly()
        return mapOf("appCode" to code, "errMsg" to msg)
    }

    private fun s(v: Any?): String? = v?.toString()
    private fun n(v: Any?): BigDecimal =
        v as? BigDecimal ?: (v?.toString()?.trim()?.toBigDecimalOrNull() ?: BigDecimal.ZERO)

    private fun em1(e: Exception): String {
        var d: Throwable = e
        while (d.cause != null && d.cause !== d) d = d.cause!!
        return (d.message ?: d.javaClass.simpleName).split("\n")[0]
    }

    /** TO_DATE(v,'yyyy-mm-dd') 宽松度 (065 定谳): ASCII 标点或无分隔, 位宽 4+(1..2)+(1..2) */
    private fun odYmd(v: String?): Boolean {
        val raw = v ?: return false
        if (raw.any { !it.isDigit() && it !in "-/.,: " }) return false
        val d = raw.filter { it.isDigit() }
        if (d.length < 6 || d.length > 8) return false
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
        return day in 1..java.time.YearMonth.of(y, mm).lengthOfMonth()
    }

    private fun pd(v: String?): java.time.LocalDate? {
        if (!odYmd(v)) return null
        val d = v!!.filter { it.isDigit() }
        val rest = d.substring(4)
        val (m, dd) = when (rest.length) {
            4 -> rest.substring(0, 2) to rest.substring(2, 4)
            3 -> rest.substring(0, 1) to rest.substring(1, 3)
            else -> rest.substring(0, 1) to rest.substring(1, 2)
        }
        return java.time.LocalDate.of(d.substring(0, 4).toInt(), m.toInt(), dd.toInt())
    }

    /** FN_SPLIT (Oracle ''=NULL 语义: 尾空段丢弃) */
    private fun fnSplit(str: String?, sep: String): List<String> {
        if (str.isNullOrEmpty()) return emptyList()
        val out = ArrayList<String>()
        var rest: String? = str
        while (rest != null) {
            val i = rest.indexOf(sep)
            if (i < 0) break
            out.add(rest.substring(0, i))
            rest = rest.substring(i + sep.length)
            if (rest.isEmpty()) rest = null // Oracle '' = NULL
        }
        if (rest != null) out.add(rest)
        return out
    }

    // ============================================================
    // PKG_COMMON.SET_PARAM(NUM) — 包全局 PARAM_VALUE 赋值器 (/proc 面=回显)
    // ============================================================
    fun setParam(num: String?): Map<String, Any?> =
        mapOf("appCode" to 1, "errMsg" to null as String?, "value" to n(num))

    // ============================================================
    // PKG_COMMON.F_ID(P_ID) — 15↔18 位身份证转换
    // 15位: 前6+‘19’+次9, 加权 MOD11 校验位; 首17位含非数字→原值返回
    // ============================================================
    fun fId(pId: String?): Map<String, Any?> {
        val w = intArrayOf(7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2, 1)
        val a = arrayOf("1", "0", "X", "9", "8", "7", "6", "5", "4", "3", "2")
        var out: String? = pId
        if (pId != null && pId.length == 15) {
            val str = pId.substring(0, 6) + "19" + pId.substring(6, 15)
            try {
                var sum = 0
                for (i in 0..16) sum += str[i].toString().toInt() * w[i]
                val ai = sum % 11
                out = str + a[ai]
            } catch (e: Exception) {
                out = pId // 源: 内层 OTHERS → RETURN P_ID (原 15 位)
            }
        } // 18 位与其余长度 → 原值
        return mapOf("appCode" to 1, "errMsg" to null as String?, "value" to out)
    }

    // ============================================================
    // 动态全表扫描发现 (P_UPDATE_VALUE / P_DELETE 同款基查询):
    // USER_TAB_COLUMNS⋈TAB(TABTYPE='TABLE') 排除 BIN$, COLUMN_NAME=UPPER(key)
    // 考据定谳 (golden bc69): P_UPDATE_VALUE 的 exp 过滤器引号拼错=死码
    //   ('NOT IN ('' || PRM_EXP || '')' 字面量吞拼接); P_DELETE 的 exp 过滤器活,
    //   但 exp 空串→NOT IN('')→NULL→恒 UNKNOWN→游标零行=删除空转 (code=1)
    // ============================================================
    private fun scanTables(key: String, expFragment: String?): List<String> {
        val sql = StringBuilder(
            """SELECT lower(c.table_name) AS table_name FROM information_schema.columns c
                JOIN information_schema.tables t ON t.table_schema=c.table_schema AND t.table_name=c.table_name
               WHERE c.table_schema='public' AND t.table_type='BASE TABLE'
                 AND lower(c.column_name)=lower(?) AND c.table_name NOT LIKE 'BIN$%'""")
        if (expFragment != null) sql.append(" AND c.table_name NOT IN (").append(expFragment).append(")")
        return jdbc.queryForList(sql.toString(), key.uppercase())
            .map { it["table_name"].toString() }
    }

    /** 整行拷贝前的目标列类型对齐 (bc63 课: PG 数值列直传字符串必炸; 此处通用化) */
    private fun alignTypes(table: String, row: LinkedHashMap<String, Any?>) {
        val types = jdbc.queryForList(
            """SELECT column_name, data_type FROM information_schema.columns
                WHERE table_schema='public' AND table_name=?""", table)
            .associate { it["column_name"].toString().lowercase() to it["data_type"].toString() }
        for (e in row.entries.toList()) {
            val t = types[e.key.lowercase()] ?: continue
            val num = t.startsWith("numeric") || t.startsWith("integer") ||
                t.startsWith("bigint") || t.startsWith("smallint") || t.startsWith("real") ||
                t.startsWith("double")
            val v = e.value
            if (num && v is String) row[e.key] = v.trim().toBigDecimalOrNull() ?: v
        }
    }

    private fun pgType(dataType: String): String = when {
        dataType.startsWith("character") || dataType == "text" -> "VARCHAR2"
        dataType.startsWith("timestamp") || dataType == "date" -> "DATE"
        dataType.startsWith("numeric") -> "NUMBER"
        else -> "OTHER"
    }

    // ============================================================
    // PKG_COMMON.P_UPDATE_VALUE — 键列全表批量改值
    // 面: 分割/计数错误 RAISE -20000 → 外层 -1 '更新出错!ORA-20000: ...';
    //     单表更新失败 → -1 'TABLE$SQL$SQLERRM'; DATE 分支 SUBSTR(v,0,19) 位0视作1
    // ============================================================
    fun pUpdateValue(prmKey: String?, prmId: String?, prmColumn: String?, prmValue: String?,
                     prmExp: String?): Map<String, Any?> {
        try {
            val cols: List<String> = try {
                fnSplit(prmColumn?.uppercase(), "|")
            } catch (e: Exception) {
                throw Se("ORA-20000: 转换列串成列出错! ")
            }
            val vals: List<String> = try {
                fnSplit(prmValue, "|")
            } catch (e: Exception) {
                throw Se("ORA-20000: 转换值串成值出错! ")
            }
            if (cols.size != vals.size || cols.isEmpty() || vals.isEmpty())
                throw Se("ORA-20000: 传入的参数可能为空或列数和值数不等! ")
            for (table in scanTables(prmKey ?: "", null)) { // exp 死码: 不参与过滤
                val cnt = jdbc.queryForObject(
                    "SELECT COUNT(*) FROM ${table} WHERE ${prmKey}='${prmId}'", Long::class.java)
                if (cnt >= 1) {
                    val inList = cols.joinToString(",") { "'${it.lowercase()}'" }
                    val colRows = jdbc.queryForList(
                        """SELECT column_name, data_type FROM information_schema.columns
                            WHERE table_schema='public' AND table_name=? AND lower(column_name) IN ($inList)""",
                        table)
                    var sqlUpd = ""
                    var init = "0"
                    for (cr in colRows) {
                        val colName = cr["column_name"].toString().uppercase()
                        val type = pgType(cr["data_type"].toString())
                        for (i in cols.indices) {
                            if (cols[i] == colName) {
                                sqlUpd += if (init == "0") "" else ","
                                when (type) {
                                    "VARCHAR2" -> sqlUpd += "${colName}='${vals[i]}'"
                                    "DATE" -> {
                                        val v19 = vals[i].take(19) // SUBSTR(v,0,19) 位0视作1
                                        sqlUpd += "${colName}='${v19}'::timestamp"
                                    }
                                    "NUMBER" -> sqlUpd += "${colName}=${vals[i]}"
                                    else -> {}
                                }
                                init = "1" // 源: 非 VARCHAR2/DATE/NUMBER 列也置位 (同款烂 SQL 面)
                            }
                        }
                    }
                    if (init == "1") {
                        val full = "UPDATE ${table} set ${sqlUpd} WHERE ${prmKey}='${prmId}'"
                        try {
                            jdbc.execute(full)
                        } catch (e: Exception) {
                            return fail(-1, "${table}\$${full}\$${em1(e)}")
                        }
                    }
                }
            }
            return mapOf("appCode" to 1, "errMsg" to null as String?)
        } catch (e: Se) {
            return fail(-1, "更新出错!${e.m}")
        } catch (e: Exception) {
            return fail(-1, "更新出错!${em1(e)}")
        }
    }

    // ============================================================
    // PKG_COMMON.P_DELETE — 键列全表批量删除
    // 面: 单表删除失败 RAISE -20000 '删除表! X 发生错误！' → 外层 -1 更新出错!ORA-20000: ...
    // ============================================================
    fun pDelete(prmKey: String?, prmId: String?, prmExp: String?): Map<String, Any?> {
        try {
            // exp 活过滤器: 源引号包裹拼接 NOT IN('<exp>'); 空串→Oracle ''=NULL→零行→空转 code=1;
            // 大小写: Oracle 大写表名直比, PG 小写表名经 lower() 对齐
            val expFrag = if (prmExp.isNullOrEmpty()) "NULL" else "lower('" + prmExp + "')"
            for (table in scanTables(prmKey ?: "", expFrag)) {
                try {
                    jdbc.execute("DELETE FROM ${table} WHERE ${prmKey}='${prmId}'")
                } catch (e: Exception) {
                    throw Se("ORA-20000: 删除表! ${table.uppercase()} 发生错误！")
                }
            }
            return mapOf("appCode" to 1, "errMsg" to null as String?)
        } catch (e: Se) {
            return fail(-1, "更新出错!${e.m}")
        } catch (e: Exception) {
            return fail(-1, "更新出错!${em1(e)}")
        }
    }

    // ============================================================
    // PKG_基本信息.PRC_获取节点的路径 — 父链上溯拼路径
    // 面: 查无(任意一层) → -1 '不符合办理条件，原因为未查询到单位信息';
    //     其余错误 → -1 '获取节点路径出错! '||SQLERRM
    // ============================================================
    fun getPath(prmAab001: String?): Map<String, Any?> {
        val root45 = "000000000000000000000000000000000000000000000"
        try {
            var path1 = ""
            var cur: Map<String, Any?>? = jdbc.queryForList(
                "SELECT * FROM ab01 WHERE aab001=?::numeric", prmAab001).firstOrNull()
            if (cur == null) throw Se("__NODATA__")
            val parentId0 = cur["parentid"]?.toString()
            path1 = "/" + cur["id"]?.toString()
            var parentId = parentId0
            while (parentId != root45) {
                cur = jdbc.queryForList("SELECT * FROM ab01 WHERE id=?", parentId).firstOrNull()
                if (cur == null) throw Se("__NODATA__")
                path1 = "/" + cur["id"]?.toString() + path1
                parentId = cur["parentid"]?.toString()
            }
            return mapOf("appCode" to 1, "errMsg" to null as String?,
                "path" to "/" + root45 + path1)
        } catch (e: Se) {
            return if (e.m == "__NODATA__") fail(-1, "不符合办理条件，原因为未查询到单位信息")
            else fail(-1, "获取节点路径出错! ${e.m}")
        } catch (e: Exception) {
            return fail(-1, "获取节点路径出错! ${em1(e)}")
        }
    }

    // ============================================================
    // PKG_基本信息.PRC_单位树维护 — 45 位段式节点 ID 发生器
    // 面: 父查无/非数字 → -1 '单位树节点维护出错! '||SQLERRM; 成功 msg='生成节点成功!'
    // 怪癖: SUBSTR(v,0,n) 位0视作1; NUMBER 38 位精度(BigInteger 对稀疏段式 ID 等价, >38
    //      位有效数字理论发散—生产 ID 空间 3 段稀疏不会触发, 台账记)
    // ============================================================
    fun unitTreeMaintain(prmParentid: String?): Map<String, Any?> {
        try {
            // 首个非零位 (右→左, SUBSTR(v,0,1)=首字符)
            var nIndex: Int? = null
            val pid = prmParentid ?: ""
            for (i in pid.length downTo 0) {
                val ch = if (i == 0) pid.take(1) else pid.substring(i - 1, i)
                val v = ch.toLongOrNull() ?: throw Se("ORA-01722: 无效数字")
                if (v > 0) { nIndex = i; break }
            }
            val parent = jdbc.queryForList("SELECT * FROM ab01 WHERE id=?", prmParentid).firstOrNull()
                ?: throw Se("ORA-01403: 未找到任何数据")
            var nId: BigDecimal? = if (nIndex != null) {
                jdbc.queryForObject(
                    """SELECT coalesce(max(coalesce(nullif(substring(id,1,${nIndex + 3}),'')::numeric,0)),0)
                        FROM ab01 WHERE parentid=?""", BigDecimal::class.java, parent["id"])
            } else {
                jdbc.queryForObject(
                    """SELECT max(coalesce(nullif(substring(id,1,3),'')::numeric,0))+1
                        FROM ab01 WHERE parentid=?""", BigDecimal::class.java, parent["id"])
            }
            var v1: BigInteger?
            if (nId != null && nId.compareTo(BigDecimal.ZERO) != 0) {
                // 有兄弟: MAX(ID) + 段粒度增量
                val v = jdbc.queryForObject(
                    "SELECT max(id) FROM ab01 WHERE parentid=?", String::class.java, prmParentid)
                if (v == null) {
                    v1 = null // NULL 传播: V+1=NULL (Oracle 语义)
                } else {
                    val vId = v.padStart(45, '0')
                    val vb = BigInteger(v)
                    val zeros = { k: Int -> "0".repeat(k) }
                    v1 = when {
                        vId.substring(3) == zeros(42) -> vb.add(BigInteger("1" + zeros(42)))
                        vId.substring(6) == zeros(39) -> vb.add(BigInteger("1" + zeros(39)))
                        vId.substring(9) == zeros(36) -> vb.add(BigInteger("1" + zeros(36)))
                        vId.substring(12) == zeros(33) -> vb.add(BigInteger("1" + zeros(33)))
                        vId.substring(15) == zeros(30) -> vb.add(BigInteger("1" + zeros(30)))
                        vId.substring(18) == zeros(27) -> vb.add(BigInteger("1" + zeros(27)))
                        vId.substring(21) == zeros(24) -> vb.add(BigInteger("1" + zeros(24)))
                        vId.substring(24) == zeros(21) -> vb.add(BigInteger("1" + zeros(21)))
                        vId.substring(27) == zeros(18) -> vb.add(BigInteger("1" + zeros(18)))
                        vId.substring(30) == zeros(15) -> vb.add(BigInteger("1" + zeros(15)))
                        vId.substring(33) == zeros(12) -> vb.add(BigInteger("1" + zeros(12)))
                        vId.substring(36) == zeros(9) -> vb.add(BigInteger("1" + zeros(9)))
                        vId.substring(39) == zeros(6) -> vb.add(BigInteger("1" + zeros(6)))
                        vId.substring(42) == zeros(3) -> vb.add(BigInteger("1" + zeros(3)))
                        else -> vb.add(BigInteger.ONE)
                    }
                }
            } else {
                // 首子: 父 ID 下一段 '001'
                val zeros = { k: Int -> "0".repeat(k) }
                v1 = when {
                    pid.take(45) == zeros(45) -> BigInteger("001" + zeros(42))
                    pid.drop(3) == zeros(42) -> BigInteger(pid.take(3) + "001" + zeros(39))
                    pid.drop(6) == zeros(39) -> BigInteger(pid.take(6) + "001" + zeros(36))
                    pid.drop(9) == zeros(36) -> BigInteger(pid.take(9) + "001" + zeros(33))
                    pid.drop(12) == zeros(33) -> BigInteger(pid.take(12) + "001" + zeros(30))
                    pid.drop(15) == zeros(30) -> BigInteger(pid.take(15) + "001" + zeros(27))
                    pid.drop(18) == zeros(27) -> BigInteger(pid.take(18) + "001" + zeros(27 - 3))
                    pid.drop(21) == zeros(24) -> BigInteger(pid.take(21) + "001" + zeros(21))
                    pid.drop(24) == zeros(21) -> BigInteger(pid.take(24) + "001" + zeros(18))
                    pid.drop(27) == zeros(18) -> BigInteger(pid.take(27) + "001" + zeros(15))
                    pid.drop(30) == zeros(15) -> BigInteger(pid.take(30) + "001" + zeros(12))
                    pid.drop(33) == zeros(12) -> BigInteger(pid.take(33) + "001" + zeros(9))
                    pid.drop(36) == zeros(9) -> BigInteger(pid.take(36) + "001" + zeros(6))
                    pid.drop(39) == zeros(6) -> BigInteger(pid.take(39) + "001" + zeros(3))
                    pid.drop(42) == zeros(3) -> BigInteger(pid.take(42) + "001")
                    else -> BigInteger(pid).add(BigInteger.ONE) // 源: PRM_PARENTID + 1
                }
            }
            val myId = v1?.toString()?.padStart(45, '0')
            return mapOf("appCode" to 1, "errMsg" to "生成节点成功!", "id" to myId)
        } catch (e: Se) {
            return fail(-1, "单位树节点维护出错! ${e.m}")
        } catch (e: Exception) {
            return fail(-1, "单位树节点维护出错! ${em1(e)}")
        }
    }

    // ============================================================
    // PKG_RCPQ_HM.PRC_GET_ATC90D — 合同终止日期 = 开始 +24 月 -1 天
    // 面: 日期非法 → -1 '获取合同终止日期出错，错误信息：…，请将错误信息发给维护工程师'
    // ============================================================
    fun getAtc90d(prmAtc90c: String?): Map<String, Any?> {
        return try {
            if (prmAtc90c.isNullOrEmpty())
                return mapOf("appCode" to 1, "errMsg" to null as String?, "atc90d" to null) // TO_DATE(NULL) 链恒 NULL code=1
            val d = pd(prmAtc90c) ?: throw Se(em1(IllegalStateException("ORA-01861: 文字与格式字符串不匹配")))
            val out = d.plusMonths(24).minusDays(1)
            mapOf("appCode" to 1, "errMsg" to null as String?,
                "atc90d" to out.format(java.time.format.DateTimeFormatter.ofPattern("yyyy-MM-dd")))
        } catch (e: Exception) {
            fail(-1, "获取合同终止日期出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    // ============================================================
    // PKG_RCPQ_HM.PRC_CHANGE_EJDW — 二级单位调转 (合同重挂部门)
    // 面: AB01 查无 → -1 '获取合同终止日期出错，…' (复制粘贴文案忠实)
    // ============================================================
    fun changeEjdw(prmAab001: String?, prmKeys: String?): Map<String, Any?> {
        try {
            val ab = jdbc.queryForList("SELECT aab001, id, aab004 FROM ab01 WHERE aab001=?::numeric",
                prmAab001).firstOrNull() ?: throw Se("ORA-01403: 未找到任何数据")
            for (key in fnSplit(prmKeys, ",")) {
                jdbc.update(
                    """UPDATE tc90 SET atb90r='3', aab001_1=?::numeric, id_1=?, aab004_1=?
                        WHERE atc900=?::numeric""",
                    ab["aab001"], ab["id"], ab["aab004"], key)
                jdbc.update(
                    """UPDATE tc90_list SET atb90r='3', aab001_1=?::numeric, id_1=?, aab004_1=?
                        WHERE aae100='1' AND atc900=?::numeric""",
                    ab["aab001"], ab["id"], ab["aab004"], key)
            }
            return mapOf("appCode" to 1, "errMsg" to null as String?)
        } catch (e: Exception) {
            return fail(-1, "获取合同终止日期出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    // ============================================================
    // PKG_RCPQ_HM.PRC_CREATE_XQ — 续签数据生成 (TC90_LIST 整行拷贝)
    // 面: 用户查无 → -1 '获取经办人员账号出错。'; 日期非法 → 格式不正确;
    //     TC90 查无 → -1 '获取合同终止日期出错，…'; AAE013 拷贝被注释(新行恒 NULL)
    // ============================================================
    fun createXq(prmKeys: String?, prmAtc90a: String?, prmAtc90f: String?, prmAtc90c: String?,
                 prmAtc90d: String?, prmAae011: String?): Map<String, Any?> {
        try {
            val lj = jdbc.queryForList("SELECT * FROM sys_org_user_unit WHERE aae011=?", prmAae011)
                .firstOrNull() ?: return fail(-1, "获取经办人员账号出错。")
            var dStart: java.time.LocalDate? = null
            var nAae002: String? = null
            if (prmAtc90c != null) {
                dStart = pd(prmAtc90c) ?: return fail(-1, "合同开始日期格式不正确")
                nAae002 = "%04d%02d".format(dStart!!.year, dStart.monthValue) // TO_CHAR(atc90c,'yyyymm')
            }
            var dEnd: java.time.LocalDate? = null
            if (prmAtc90d != null) {
                dEnd = pd(prmAtc90d) ?: return fail(-1, "合同终止日期格式不正确")
            }
            val baz001 = jdbc.queryForObject("SELECT nextval('seq_sys_baz001')", Long::class.java)
            val listCols = jdbc.queryForList(
                """SELECT column_name FROM information_schema.columns
                    WHERE table_schema='public' AND table_name='tc90_list'"""
            ).map { it["column_name"].toString().lowercase() }.toSet()
            for (key in fnSplit(prmKeys, ",")) {
                val r = jdbc.queryForList("SELECT * FROM tc90 WHERE atc900=?::numeric", key)
                    .firstOrNull() ?: throw Se("ORA-01403: 未找到任何数据")
                val ikey = jdbc.queryForObject("SELECT nextval('seq_tc90_list_ikey')", Long::class.java)
                val row = LinkedHashMap<String, Any?>()
                for ((k, v) in r) if (k.lowercase() in listCols) row[k.lowercase()] = v
                row["ikey"] = ikey
                row["baz001"] = baz001
                row["atc90a"] = prmAtc90a
                row["atc90f"] = prmAtc90f
                row["atc90c"] = dStart?.let { java.sql.Date.valueOf(it) }
                row["atc90d"] = dEnd?.let { java.sql.Date.valueOf(it) }
                row["aae100"] = "1"
                row["aae011"] = lj["aae011"]?.toString()
                row["aae017"] = lj["aae017"]?.toString()
                row["aae036"] = java.sql.Timestamp(System.currentTimeMillis())
                row["aae019"] = lj["aae019"]?.toString()
                row["aae020"] = lj["aae020"]?.toString()
                row["aae022"] = lj["aae022"]?.toString()
                row["atb90r"] = "3"
                row["aae002"] = nAae002
                row.remove("aae013") // 源: AAE013 拷贝被注释 → 新行恒 NULL
                alignTypes("tc90_list", row)
                val cols = row.keys.joinToString(",")
                val ph = row.keys.joinToString(",") { "?" }
                jdbc.update("INSERT INTO tc90_list ($cols) VALUES ($ph)", *row.values.toTypedArray())
                jdbc.update(
                    """UPDATE tc90_list SET aae100='0', atb90r='5', aae013=coalesce(aae013,'')||'合同续签终止'
                        WHERE aae100='1' AND ikey<>? AND atc900=?::numeric""", ikey, key)
                jdbc.update(
                    """UPDATE tc90 SET atc90a=?, atc90f=?, atc90c=?, atc90d=?,
                        aae036=now(), aae013=NULL WHERE atc900=?::numeric""",
                    prmAtc90a, prmAtc90f, dStart?.let { java.sql.Date.valueOf(it) },
                    dEnd?.let { java.sql.Date.valueOf(it) }, key)
            }
            return mapOf("appCode" to 1, "errMsg" to null as String?, "baz001" to baz001.toString())
        } catch (e: Se) {
            return fail(-1, "获取合同终止日期出错，错误信息：${e.m}，请将错误信息发给维护工程师")
        } catch (e: Exception) {
            return fail(-1, "获取合同终止日期出错，错误信息：${em1(e)}，请将错误信息发给维护工程师")
        }
    }

    // ============================================================
    // PKG_SYNCHR_UPDATE.PRC_变更结算单元名称 — 结算单元改名三表同步
    // 面: ATB931 NULL → no-op code=1; TB93 查无/多行 → no-op code=1 (R_TB93:=NULL);
    //     其余 → -1 '变更结算单元名称出错，错误原因为:'||SQLERRM
    // ============================================================
    fun changeCellName(prmAtb930: String?, prmAtb931: String?): Map<String, Any?> {
        try {
            if (prmAtb931 == null) return mapOf("appCode" to 1, "errMsg" to null as String?)
            val r = try {
                jdbc.queryForList("SELECT * FROM tb93 WHERE atb930=?::numeric", prmAtb930)
            } catch (e: Exception) {
                emptyList<Map<String, Any?>>()
            }
            val atb930 = r.firstOrNull()?.get("atb930") // 查无/多行 → NULL → no-op
            if (atb930 != null) {
                jdbc.update("UPDATE tb93 SET atb931=? WHERE atb930=?::numeric", prmAtb931, atb930)
                jdbc.update("UPDATE tc93 SET atb931=?, aab004=? WHERE atb930=?::numeric", prmAtb931, prmAtb931, atb930)
                jdbc.update("UPDATE tc90 SET aab004=?, atc90x=? WHERE atb930=?::numeric", prmAtb931, prmAtb931, atb930)
            }
            return mapOf("appCode" to 1, "errMsg" to null as String?)
        } catch (e: Exception) {
            return fail(-1, "变更结算单元名称出错，错误原因为:${em1(e)}")
        }
    }
}

// ============================================================
// /proc 注册面 (10 件; PKG_JOB.PRC_CHECK_TC90 死码结案不注册)
// ============================================================
@Component
class TdInfraSetParamProc(private val c: TdInfraCases) : ProcHandler {
    override fun procName() = "PKG_COMMON.SET_PARAM"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.setParam(params["num"]?.toString())
}

@Component
class TdInfraFIdProc(private val c: TdInfraCases) : ProcHandler {
    override fun procName() = "PKG_COMMON.F_ID"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.fId(params["p_id"]?.toString())
}

@Component
class TdInfraPUpdProc(private val c: TdInfraCases) : ProcHandler {
    override fun procName() = "PKG_COMMON.P_UPDATE_VALUE"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.pUpdateValue(
        params["prm_key"]?.toString(), params["prm_id"]?.toString(),
        params["prm_column"]?.toString(), params["prm_value"]?.toString(),
        params["prm_exp"]?.toString())
}

@Component
class TdInfraPDelProc(private val c: TdInfraCases) : ProcHandler {
    override fun procName() = "PKG_COMMON.P_DELETE"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.pDelete(
        params["prm_key"]?.toString(), params["prm_id"]?.toString(),
        params["prm_exp"]?.toString())
}

@Component
class TdInfraPathProc(private val c: TdInfraCases) : ProcHandler {
    override fun procName() = "PKG_基本信息.PRC_获取节点的路径"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.getPath(params["prm_aab001"]?.toString())
}

@Component
class TdInfraTreeProc(private val c: TdInfraCases) : ProcHandler {
    override fun procName() = "PKG_基本信息.PRC_单位树维护"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.unitTreeMaintain(params["prm_parentid"]?.toString())
}

@Component
class TdInfraAtc90dProc(private val c: TdInfraCases) : ProcHandler {
    override fun procName() = "PKG_RCPQ_HM.PRC_GET_ATC90D"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.getAtc90d(params["prm_atc90c"]?.toString())
}

@Component
class TdInfraEjdwProc(private val c: TdInfraCases) : ProcHandler {
    override fun procName() = "PKG_RCPQ_HM.PRC_CHANGE_EJDW"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.changeEjdw(
        params["prm_aab001"]?.toString(), params["prm_keys"]?.toString())
}

@Component
class TdInfraXqProc(private val c: TdInfraCases) : ProcHandler {
    override fun procName() = "PKG_RCPQ_HM.PRC_CREATE_XQ"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.createXq(
        params["prm_keys"]?.toString(), params["prm_atc90a"]?.toString(),
        params["prm_atc90f"]?.toString(), params["prm_atc90c"]?.toString(),
        params["prm_atc90d"]?.toString(), params["prm_aae011"]?.toString())
}

@Component
class TdInfraCellNameProc(private val c: TdInfraCases) : ProcHandler {
    override fun procName() = "PKG_SYNCHR_UPDATE.PRC_变更结算单元名称"
    @Transactional
    override fun handle(params: Map<String, Any?>) = c.changeCellName(
        params["prm_atb930"]?.toString(), params["prm_atb931"]?.toString())
}
