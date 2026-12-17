package com.jlrc.rcpq.web

import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.transaction.annotation.Transactional
import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.RequestBody
import org.springframework.web.bind.annotation.RequestMapping
import org.springframework.web.bind.annotation.RestController

/**
 * 单455 批C 甲腿 51 tddc 三删族后端（导入工资信息维护·旧 tddc_dialog_import 弹窗三删键）。
 *
 * 旧源＝反编译实文 src/main/java/com/neusoft/lemis/apps/lemis/td/d/c/ajax/tddcAjax.java
 * :21-51（Struts SimpleAjax doAjax·非 PL/SQL 过程故自建 wb 端点承载，ProcHandler 名必须
 * =旧 PL/SQL 全名惯例不适用——HzController /wb/hz 同形先例）。前端宿主＝salary.js tddg
 * 审核台（官方册 51-tddc :52 通路替换申报归口：旧弹窗 8 键含三删族→新 /import/tddc＋
 * tddg(52) 审核台）。
 *
 * flag=1 删除已导入工资（doDel :442 门「是否确定删除已导入的工资信息？」）＝清列置未导入：
 *   UPDATE TC93 SET atc93x/atc933..atc936/atc93k/atc93l/atc93m/atc93y/atc938/atc939/
 *   atc93a/atc93b/atc93h/atc93i/atc93j/atc93u=null, atc93p='0'（:34 verbatim 18 列）
 *   + UPDATE TC94 SET atc941=null WHERE atc930 IN (SELECT …)（:35）
 *   条件 atc937+atc932+atc931+atb930（旧弹窗变量 atc932≡atc931=tddc_cont.js:85
 *   form_atc932.setValue(atc931) 月冗余列→新端点同值双传等义）。
 * flag=2 删除工资总额为0（doDelTc93 :130 门「是否确定删除工资总额为0的工资信息？」）＝
 *   物理删 TC94→TC93（:37-38·atc93aa=0 or null 门）。
 * flag=3 删除(工资&险金)（doDelTc93Selected :58-100 行单选＋计费区间门）＝
 *   DELETE TC94→TC93 按 atc930（:40-41）+ atc937='1' 时 DELETE AC10 aac103='0'/
 *   atc9en='3'/aae001=当前月/atc900（:42-43）。计费区间门（旧前端 HQL :88-96→新后端同判式，
 *   承载形变申报）：TC90.aae003 空或 >= 当前月 →「仍在计费区间内,不能删除!」（半角逗号
 *   verbatim :91/:94）。
 * 异常＝LemisException(-30032)（:48）→新=HTTP 500 由网关包装。
 * 铁律 8：flag2/3 物理 DELETE（bulkUpdate=Hibernate 物理删）忠实移植挂改造清单
 * （doXinqCancle 先例），不顺手改逻辑删。
 */
@RestController
@RequestMapping("/wb/tddc")
class TddcDelController(private val jdbc: JdbcTemplate, private val audit: AuditLog) {
    data class DelReq(
        val flag: String,
        val atb930: String? = null,
        val atc931: String? = null,
        val atc937: String? = null,
        val atc930: String? = null,
        val atc900: String? = null,
        val aae011: String? = null,
    )

    @PostMapping("/del")
    @Transactional
    fun del(@RequestBody r: DelReq): Map<String, Any?> {
        audit.log(r.aae011, "wb:tddc/del", "flag=${r.flag}", r)
        // 列型实拍（information_schema 2026-12-18）：tc93.atb930/atc931/atc932/atc93aa=numeric,
        // tc93.atc937=varchar, tc94.atc930/atc941=numeric, ac10.atc900/aae001=numeric,
        // ac10.aac103/atc9en=varchar —— 月值 atc931/atc932 参数化 ::numeric（旧 Oracle
        // 拼接隐转数字比较同语义；PG 显式 cast 防 42883）
        val cond = "atc937=? AND atc932=?::numeric AND atc931=?::numeric AND atb930=?::numeric"
        return when (r.flag) {
            "1" -> {
                val n = jdbc.update(
                    "UPDATE tc93 SET atc93x=NULL,atc933=NULL,atc934=NULL,atc935=NULL,atc936=NULL," +
                        "atc93k=NULL,atc93l=NULL,atc93m=NULL,atc93y=NULL,atc938=NULL,atc939=NULL," +
                        "atc93a=NULL,atc93b=NULL,atc93h=NULL,atc93i=NULL,atc93j=NULL,atc93u=NULL," +
                        "atc93p='0' WHERE $cond",
                    r.atc937, r.atc931, r.atc931, r.atb930)
                jdbc.update(
                    "UPDATE tc94 SET atc941=NULL WHERE atc930 IN " +
                        "(SELECT atc930 FROM tc93 WHERE $cond)",
                    r.atc937, r.atc931, r.atc931, r.atb930)
                mapOf("appCode" to 1, "rows" to n)
            }
            "2" -> {
                jdbc.update(
                    "DELETE FROM tc94 WHERE atc930 IN (SELECT atc930 FROM tc93 " +
                        "WHERE (atc93aa=0 OR atc93aa IS NULL) AND $cond)",
                    r.atc937, r.atc931, r.atc931, r.atb930)
                val n = jdbc.update(
                    "DELETE FROM tc93 WHERE (atc93aa=0 OR atc93aa IS NULL) AND $cond",
                    r.atc937, r.atc931, r.atc931, r.atb930)
                mapOf("appCode" to 1, "rows" to n)
            }
            "3" -> {
                // 行单选门（doDelTc93Selected :58-126「请选择一条工资数据!」verbatim）
                val atc930b = r.atc930?.toBigDecimalOrNull()
                    ?: return mapOf("appCode" to -1, "errMsg" to "请选择一条工资数据!")
                val atc900b = r.atc900?.toBigDecimalOrNull()
                // 计费区间门（旧前端 HQL :88-96 同判式）：TC90.aae003 空（未录费用结束年月）或
                // >= 当前月 → 仍在计费区间内拦删
                if (atc900b != null) {
                    val aae003v = jdbc.queryForMap(
                        "SELECT aae003 FROM tc90 WHERE atc900=?::numeric", atc900b)["aae003"]
                        ?.toString()?.toBigDecimalOrNull()
                    val curr = java.time.YearMonth.now().format(java.time.format.DateTimeFormatter.ofPattern("yyyyMM"))
                        .toBigDecimal()
                    if (aae003v == null || aae003v >= curr)
                        return mapOf("appCode" to -1, "errMsg" to "仍在计费区间内,不能删除!")
                }
                jdbc.update("DELETE FROM tc94 WHERE atc930=?::numeric", atc930b)
                val n = jdbc.update("DELETE FROM tc93 WHERE atc930=?::numeric", atc930b)
                if (r.atc937 == "1" && atc900b != null) {
                    jdbc.update(
                        "DELETE FROM ac10 WHERE aac103='0' AND atc9en='3' " +
                            "AND aae001=to_char(now(),'YYYYMM')::numeric AND atc900=?::numeric",
                        atc900b)
                }
                mapOf("appCode" to 1, "rows" to n)
            }
            else -> mapOf("appCode" to -1, "errMsg" to "缺少 flag")
        }
    }
}
