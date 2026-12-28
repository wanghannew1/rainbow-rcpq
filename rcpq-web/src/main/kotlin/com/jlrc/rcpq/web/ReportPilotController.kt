package com.jlrc.rcpq.web

import jakarta.servlet.http.HttpServletRequest
import jakarta.servlet.http.HttpServletResponse
import org.springframework.http.HttpStatus
import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.web.bind.annotation.*
import org.springframework.web.server.ResponseStatusException
import java.math.BigDecimal
import java.math.RoundingMode
import java.net.HttpURLConnection
import java.net.URL
import java.net.URLEncoder
import java.time.LocalDate
import java.time.format.DateTimeFormatter
import java.util.Locale

/**
 * 285 批池① R1 报表引擎双候选样例控制器(单 285 T1/T2/T3; 独立路由, 不接线 feelistChannel
 * 占位区=主窗维持 284 形零改动)。
 *
 * T1 M15 代理转发样例  GET /wb/report-pilot/proxy
 *   —— 8080 侧最小反代: 透传查询串到旧 8090/8091 Report-ResultAction.do(reportId=
 *   bdeb761c-8e76-42c0-801f-53fa79b0fcac 费用清单 tddd_dialog2 支), 回传产物。
 *   依赖面(实测记录, 详见回执 286): 旧 Tomcat 存活 / 上游会话鉴权(JSESSIONID, 懒登录
 *   j_unieap_security_check, 凭据只取环境变量 REPORT_PILOT_USER/REPORT_PILOT_PASS,
 *   代码零字面量) / 网络路径(本机回环) / Cookie 形制(JSESSIONID 单值) / 失败形态
 *   (未配凭据=诚实 JSON 错·上游不可达=502 JSON·上游会话失效=重登一次)。
 *
 * T2 M22 静态复刻样例  GET /wb/report-pilot/static
 *   —— bdeb761c 定义(CCRCPQU33.UNIEAP_REPORT_DEFINE DEFINE BLOB RDL_V3.0)逐格转译
 *   (ReportPilotLayout) + 十数据集 SQL PG 翻译 + 表达式求值 + 网格渲染(95 列可见性门/
 *   跨距收缩/样式类首现去重)→ HTML。引擎 chrome(11 外链 JS/CSS/导出条/隐藏表单域)
 *   不复刻=通道替换面如实声明。
 *   数据集名映射以定义格表达式引用为权威(普查 94/5/1/1/2/83/2): ds1 主网格·ds2 表头·
 *   ds3 非零计数(仅列门)·ds5 AAA103·ds6 TC93_BZ·ds8 TB96·ds9 SUM 合计·ds10 经办人·
 *   ds4/ds7(AA04) 零引用=定义未挂格不渲染(忠实)。
 *
 * T3 导出族样例(M22 形深入)  GET /wb/report-pilot/static-export-td04
 *   —— I031 P4 object2ExcelTd04(IOUtilTxt.class, FileDownLoadServlet module=tddy_export
 *   通道)重建: SELECT verbatim 摘自 class 常量池 + HSSF 程序生成(旧=模板填充, 模板不可考
 *   =通道替换面)。三 servlet 通道旧端恒死(285 探针 run2 三支 access log 500 实锚)→
 *   代理候选对导出族无源可转, 择 M22 形深入(择形理由见回执; A55 判例: 重建=恢复设计意图)。
 */
@RestController
@RequestMapping("/wb")
class ReportPilotController(private val jdbcTemplate: JdbcTemplate,
                            private val audit: AuditLog) {

    companion object {
        /** bdeb761c(tddd_dialog2)定义主键 — tddd_dialog.js:100-121 initPage URL 逐字同源 */
        const val PILOT_REPORT_ID = "bdeb761c-8e76-42c0-801f-53fa79b0fcac"
        /** efe54027(tddx/tddy 员工经济补偿金清单)定义主键 — tddy_dialog.js:40-42 initPage
         *  iframe.setSrc URL 逐字同源(活形); tddx_cont.js:44 doExport 同 ID=死键
         *  (connect 注释态 tddx_cont.js:33·I030 P25 死面结案不复活)。 */
        const val EFE_REPORT_ID = "efe54027-32fb-4df1-9af0-cd2e6c779d4d"
        /** 10fdedb7(tddx_print·I030 P12 经济补偿金支付表打印确认单)定义主键 —
         *  tddx_cont.js:27 doPrint connect 活态·:145-163 para=&atb930&aae036_b&aae036_e
         *  (dateFormat 'yyyy-MM-dd')·window.open 直开(宿主形=新窗口); 8091 运行时 200 实证
         *  (probe_ora_291_run1.log O03)。 */
        const val TDDX_PRINT_REPORT_ID = "10fdedb7-7637-4884-9bfc-ae0dfaedd76b"
        /** 0d265e32(tddx_print2·I030 P15 终止劳动合同协议书打印)定义主键 —
         *  tddx_cont.js:28 doPrint1 connect 活态·:165-182 para=&atd040(window.open);
         *  tddx_dialog_query.js:19 同 ID 活态; 8091 运行时 200 实证(同上 O04)。 */
        const val TDDX_PRINT2_REPORT_ID = "0d265e32-7293-481c-83eb-a469fe9596cc"
        /** 788f40a5(yb_xzry·市医保减员表格 492 键②)定义主键 — tdcaf_cont.js:17 doPrint 活态
         *  :351-375(para=&aaa030&aae002&aaa100&abp016=1&atc9w1=3 字面量·window.open 直开·
         *  无 PRC 前置); 8091 运行态 29 页实拍(work/ddcp492/ora_788f40a5_202110_*.html)。 */
        const val YB_XZRY_REPORT_ID = "788f40a5-a063-4085-9802-5dd1e8eba01f"
        /** d5506e60(tdca 增员申报表·单547 键③)定义主键 — tdca_cont.js:393-408 doPrint 活态
         *  (:22 connect jsid_export2·户头门「请先选择险金户头名称!」半角 :398·tc9wStore_query
         *  行0 取参·para=&aaa030&aae002·window.open 直开·无 PRC 前置); 定义 dump
         *  work/ddcp547/report_define_d5506e60.xml 142907B EXACT MATCH·转译数据
         *  ReportPilotTdcaLayout(COLS 16+BANDS 13 带·quirk 申报 8 件在 KDoc)。 */
        const val TDCA_ZYSB_REPORT_ID = "d5506e60-c25d-43ab-abbb-99214de8a71b"
        /** c1bd90e4(tdcb 减员申报表·单548 键③)定义主键 — tdcb_cont.js:171-183 doPrint 活态
         *  (:22 connect jsid_export1·仅户头门「请先选择险金户头名称!」半角 :174-176·
         *  tc9wStore_query 行0 取参·para=&aaa030&aae002 两参·window.open 直开·无 PRC 前置);
         *  定义 dump work/ddcp548/report_define_c1bd90e4.xml 85313B EXACT MATCH·转译数据
         *  ReportPilotTdcbLayout(COLS 10+BANDS 11 带·quirk 申报 10 件在 KDoc·含 ds3 报增
         *  条件复制残留 quirk 2 照录)。 */
        const val TDCB_JYSB_REPORT_ID = "c1bd90e4-71c7-4f49-93b8-272819e74fff"
        /** 02c4dbaa(gzb_syb·省医保工资表打印版 492 键④)定义主键 — tdcax_cont.js:51 doPrint
         *  活态 :505-529(PRC_省医保工资表 四参·appCode==-1 alert·成功支无 alert 无刷新→
         *  window.open 五参 &aaa020={aaa100}&y={aae002.substring(0,4)}&m={substr(4,6)});
         *  与 jsid_create1(:89)=同名双键分立; 10 页实拍(work/ddcp492/ora_02c4dbaa_*.html)。 */
        const val GZB_SYB_REPORT_ID = "02c4dbaa-d772-4c0d-9c31-2f829fdf6902"
        /** 68bcefbd(tdcae #10 情况说明·540 六票读腿键⑩)定义主键 — tdcae_cont.js:67-79
         *  doPrint1(:45 connect jsid_print1 活态): 无门·para=&aaa030&aaa100&aae002(表单
         *  实值)+&y&m&d(服务器DB时间 y/M/d)·window.open 直开; 8091 运行态 M22 全渲染
         *  双点互洽实拍(work/ddcp540/bjsm_A_browser.html+bjsm_B_202612_browser.html)。 */
        const val BJS_REPORT_ID = "68bcefbd-cd26-4e71-ae65-095904877ed1"
        // ── 541 social 八票读腿·转款汇总表六键(单541 T2·ticket #27-#32) ──
        // 六定义主键源=tdhy_cont.js 六 print 函数 window.open URL verbatim
        // (work/ddcp541/probe541_legacy.py run7 30/30 实拍+dump work/ddcp541/report_define_*.xml)
        /** 6a11ded6(社保转款明细 tj0a·#27 btn_tab4_print 旧键名「转款汇总表」→connect
         *  tdhy_cont.js:44→doTab4Print :430·三门: 请先录入业务年月/请先选择区划名称/
         *  请先选择险金户头名称!(半角叹号 cat -A 实证 :443)) — para=&aaa030&aae002&aaa020
         *  三参(atj000 不传=定义内 atj000='1' 硬编码·ds3 标题'社保'…互洽三证=页签
         *  「社保月转款情况」:462+jsid tab_sheb+ds3 verbatim)。 */
        const val ZKMXSHEB_REPORT_ID = "6a11ded6-4677-44db-a2a7-3921a426352b"
        /** 64fbe1a4(省医保转账明细 tj0b·#28 btn_tab5_print→connect :82→doTab5Print :677·
         *  四门含数据来源门「请先选数据来源!」:695) — para=&aaa030&aae002&aaa020&atj000
         *  四参(ds3 标题'省医保'…页签「省医保月转款情况」:867+jsid tab_shengyib)。 */
        const val ZKMXSHENGYIB_REPORT_ID = "64fbe1a4-6d5b-4fff-a111-a2a9b43f0259"
        /** a96e2fdd(市医保明细 tj0c·#29 btn_tab6_print→connect :120→doTab6Print :920·四门) —
         *  para 四参同上; 定义 quirk: ds1 WHERE atj000='1' AND atj000=? 双条件(传'2'恒零行)
         *  +ds3 AAE002+1(制表人带挂·标题列名 AAE002_1); 页签「市医保月转款情况」:1261+
         *  jsid tab_shiyib+ds3'市医保'。 */
        const val ZKMXSHIYIB_REPORT_ID = "a96e2fdd-0dd0-4665-a47f-d1f437e8122e"
        /** da5702c7(省公积金转款明细 tj0d·#30 btn_tab7_print→connect :164→doTab7Print :1282·
         *  四门) — T8-T11 转账五带硬编码字面量 verbatim(长春省直住房公积金管理分中心等);
         *  页签「省公积金月转款情况」:1748+jsid tab_shenggjj+ds3'省公积金'(定义 root id
         *  gjjzkmx_shi 与省市反挂=定义内命名 quirk 不涉行为)。 */
        const val ZKMXSGJJ_REPORT_ID = "da5702c7-e4a7-4cdc-8975-bb614ab3febb"
        /** 712a72fd(市公积金转款明细 tj0e·#31 btn_tab8_print→connect :195→doTab8Print :1497·
         *  四门) — T8-T12 数据驱动(ds5=aa03 AAA033 族+AAE013·ds6=SUM(ATJ0E5)); 页签
         *  「市公积金月转款情况」:2116+jsid tab_shigjj+ds3'市公积金'(root id gjjzkmx_sheng
         *  同上反挂 quirk)。 */
        const val ZKMXXGJJ_REPORT_ID = "712a72fd-9cde-41ff-9ec9-f6ac60d44e64"
        /** cfc84eb3(省工伤转账明细 tj0f·#32 btn_tab11_print→connect :235→doTab11Print :1753·
         *  三门 para 三参无 atj000→NULL 绑=ds1 'atj000=?' 恒零行=空骨架渲染忠实)。
         *  页签「工伤月转款情况」:2590+jsid tab_gongs+ds3'省工伤'。 */
        const val ZKMXGS_REPORT_ID = "cfc84eb3-5289-4495-a815-13117441ff74"
        /** e984ac68(tdhy 基数调整转款表 tj0f·单551 C27=邻键分立 doTab11Print1 :1775-1794
         *  活态 :236 connect btn_tab11_print1·三门同链(请先录入业务年月/请先选择区划名称/
         *  请先选择险金户头名称! 半角!)·tab_gongs 三域 jsid_tab_gongs_aaa030/aae002/
         *  aaa020→window.open 直开无 PRC 前置·atj000="2" 字面量 :1790=基数调整数据源
         *  (tj0f atj000='2' 22 行真键 202108/229900000000 PG 实拍)。
         *  ⭐翻案申报: 541 注「e984ac68 基数调整不搬」=当时票外记录非定谳禁令(引旧行为
         *  断言必回源·新仓注释转述只作线索=铁律 10), 本票面 C27 令=搬。
         *  定义 dump 74771B EXACT MATCH(work/ddcp551/report_define_e984ac68.xml·与 541
         *  独立 dump work/ddcp541/ md5 e2bd8fd1 双拍同串互证)+逐格底稿 rdx_layout_extract_
         *  e984ac68.txt·写死标题 quirk「市医保substr(aae002,1,4)年(substr(aae002,5,2)月
         *  医疗保险明细」(括号未闭合原样·省工伤表写死市医保标题=模板复制残留照录)。 */
        const val TDHY_JSTK_REPORT_ID = "e984ac68-21cc-4dac-b0f0-c86bfe562ee3"
        // ── 542 T3 杂项读腿四件(#35 tdce+C16/C17/C18 tdbo·读腿零业务写) ──
        // 四定义主键源=旧页 JS print 函数 window.open URL verbatim 运行态实拍
        // (work/ddcp542/probe542_legacy_r3/r4+rep_*.url.txt)+dump report_define_*.xml。
        /** 38377d9d(tdce 垫付汇总表打印·#35) — tdce_cont.js doPrint connect 活态
         *  :143-159(para=&aaa030&aae002&ttype 三参·window.open 直开); CMP 基准
         *  m22_ce_ydfqk.html(aaa030=1&aae002=202604&ttype=11 直拍 442 数据行+合计行)。 */
        const val YDFQK_REPORT_ID = "38377d9d-ba4e-492e-be7b-629a296ae34f"
        /** 89d166e1(tdbo 打印解除证明书·C16 jsid_print→doPrint :285-303) — para=
         *  '&zzid= '+行值(旧 JS 打字空格 quirk·引擎 trim 容忍=收 String trim 归真);
         *  CMP 基准 m22_bo_89d166e1.html(王中磊 zzid=99503 样)。ds2=死数据集
         *  (布局零格引用·541 规则⑦同形不执行)。 */
        const val JCLD_REPORT_ID = "89d166e1-dca9-4b70-b56d-72079aa1d1d5"
        /** 2ce3db7c(tdbo 打印生活补助表·C17 btn_print→doPrintSHBZ·两级户籍门在 JS 层
         *  非报表层) — para=&atc900; CMP 基准 m22_bo_2ce3db7c.html(张伟 atc900=40775 样)。 */
        const val SHBZ_REPORT_ID = "2ce3db7c-77ba-4208-abec-08a3c4d37bc3"
        /** 9e445be4(tdbo 打印失业登记证明书·C18 btn_print2→doPrintSY 零门) — para=
         *  '&atc900='+行值; CMP 基准 m22_bo_9e445be4.html(张伟 atc900=40775 样·
         *  r4 直拍)。 */
        const val SYDJ_REPORT_ID = "9e445be4-bc87-499c-9462-e4d09541f874"
        const val UPSTREAM_ENV = "REPORT_PILOT_UPSTREAM"
        const val USER_ENV = "REPORT_PILOT_USER"
        const val PASS_ENV = "REPORT_PILOT_PASS"
    }

    // =====================================================================
    // T1 M15 代理转发样例
    // =====================================================================

    /** 上游 JSESSIONID 内存缓存(懒会话) */
    @Volatile private var upstreamSid: String? = null

    @GetMapping("/report-pilot/proxy")
    fun reportPilotProxy(request: HttpServletRequest, response: HttpServletResponse) {
        val upstream = (System.getenv(UPSTREAM_ENV) ?: "http://localhost:8091/rcpq").trimEnd('/')
        val user = System.getenv(USER_ENV)
        val pass = System.getenv(PASS_ENV)
        val qs = request.queryString ?: ""
        val target = "$upstream/Report-ResultAction.do" + if (qs.isEmpty()) "" else "?$qs"

        if (user == null || pass == null) {
            // 依赖面数据: 未配置凭据 = 上游会话鉴权不可用 = 样例如实报错(不静默)
            response.status = 503
            response.contentType = "application/json;charset=UTF-8"
            response.writer.write("""{"appCode":-1,"error":"代理样例未配置上游凭据: 需环境变量 $USER_ENV / $PASS_ENV (依赖面: 8090/8091 会话鉴权)","upstream":"$upstream"}""")
            audit.log(null, "report:pilot-proxy", "reportId=${request.getParameter("reportId")}",
                mapOf("result" to "no-credentials", "upstream" to upstream))
            return
        }

        val t0 = System.currentTimeMillis()
        val res = try {
            var r = fetchUpstream(target, upstreamSid)
            if (isSessionExpired(r)) {
                // 会话失效 → 懒登录一次再试(302/登录页形态)
                val sid = loginUpstream(upstream, user, pass)
                if (sid == null) {
                    response.status = 502
                    response.contentType = "application/json;charset=UTF-8"
                    response.writer.write("""{"appCode":-1,"error":"上游登录失败(j_unieap_security_check)","upstream":"$upstream"}""")
                    return
                }
                upstreamSid = sid
                r = fetchUpstream(target, sid)
            }
            r
        } catch (e: Exception) {
            // 上游不可达 → 502 JSON(依赖面: 旧 Tomcat 存活性)
            val ms = System.currentTimeMillis() - t0
            audit.log(null, "report:pilot-proxy", "reportId=${request.getParameter("reportId")}",
                mapOf("result" to "upstream-down", "upstream" to upstream, "ms" to ms))
            response.status = 502
            response.contentType = "application/json;charset=UTF-8"
            val msg = (e.message ?: e.javaClass.simpleName).replace("\"", "'")
            response.writer.write("""{"appCode":-1,"error":"上游不可达: $msg","upstream":"$target","phase":"connect"}""")
            return
        }
        val ms = System.currentTimeMillis() - t0
        audit.log(null, "report:pilot-proxy", "reportId=${request.getParameter("reportId")}",
            mapOf("upstreamCode" to res.code, "bytes" to res.body.size, "ms" to ms))

        response.setHeader("X-Upstream-Code", res.code.toString())
        response.setHeader("X-Upstream-Ms", ms.toString())
        response.setHeader("X-Upstream-Url", target)
        response.status = if (res.code >= 400) res.code else 200
        response.contentType = res.contentType.ifEmpty { "text/html;charset=UTF-8" }
        response.outputStream.use { it.write(res.body) }
    }

    private class UpRes(val code: Int, val contentType: String, val body: ByteArray)

    private fun fetchUpstream(url: String, sid: String?): UpRes {
        val conn = URL(url).openConnection() as HttpURLConnection
        conn.connectTimeout = 10_000
        conn.readTimeout = 180_000   // 无参数形=引擎全表扫(96s 实测), 超时须宽
        conn.instanceFollowRedirects = false
        if (sid != null) conn.setRequestProperty("Cookie", "JSESSIONID=$sid")
        val code = conn.responseCode
        val stream = if (code in 200..299) conn.inputStream else conn.errorStream
        val body = stream?.readBytes() ?: ByteArray(0)
        return UpRes(code, conn.contentType ?: "", body)
    }

    private fun loginUpstream(upstream: String, user: String, pass: String): String? {
        val body = "j_username=${URLEncoder.encode(user, "UTF-8")}" +
                "&j_password=${URLEncoder.encode(pass, "UTF-8")}"
        val conn = URL("$upstream/j_unieap_security_check.do").openConnection() as HttpURLConnection
        conn.requestMethod = "POST"
        conn.doOutput = true
        conn.connectTimeout = 10_000
        conn.readTimeout = 30_000
        conn.instanceFollowRedirects = false
        conn.outputStream.use { it.write(body.toByteArray(Charsets.UTF_8)) }
        val code = conn.responseCode
        val cookies = conn.headerFields.entries
            .firstOrNull { it.key?.equals("Set-Cookie", ignoreCase = true) == true }?.value
            ?: return null
        return cookies.firstNotNullOfOrNull { c ->
            Regex("JSESSIONID=([^;]+)").find(c)?.groupValues?.get(1)
                ?.takeIf { code in 200..399 }
        }
    }

    private fun isSessionExpired(res: UpRes): Boolean {
        if (res.code in 301..399) return true
        val head = String(res.body, 0, minOf(3000, res.body.size), Charsets.UTF_8)
        val low = head.lowercase()
        return res.code == 200 && ("<html" in low) &&
                ("j_unieap_security_check" in low || "登录" in head || "login" in low)
    }

    // =====================================================================
    // T2 M22 静态复刻样例
    // =====================================================================

    /** 数据集引用列(自布局格表达式反查, 定义驱动, 不重复手抄列单) */
    private fun cellRefs(ds: String): Set<String> {
        val rx = Regex("""(?:select|get)\(\s*'($ds)'\s*,\s*'([A-Za-z0-9_]+)'\s*\)""")
        return ReportPilotLayout.BANDS.values.flatten()
            .flatMap { rx.findAll(it.value ?: "").map { m -> m.groupValues[2] }.toList() }
            .toSet()
    }

    @GetMapping("/report-pilot/static")
    fun reportPilotStatic(@RequestParam(required = false) reportId: String?,
                          @RequestParam(required = false) atb930: Long?,
                          @RequestParam(required = false) atc931: String?,
                          @RequestParam(required = false) atc937: String?,
                          @RequestParam(required = false) atc932: String?,
                          @RequestParam(required = false) aae002: String?,
                          @RequestParam(required = false) aae036_b: String?,
                          @RequestParam(required = false) aae036_e: String?,
                          @RequestParam(required = false) atd040: Long?,
                          // 492 四键波两支新参(788f40a5 五参/02c4dbaa 五参·必需自校在 when 支)
                          @RequestParam(required = false) aaa030: Long?,
                          @RequestParam(required = false) aaa100: String?,
                          @RequestParam(required = false) abp016: String?,
                          @RequestParam(required = false) atc9w1: String?,
                          @RequestParam(required = false) aaa020: String?,
                          @RequestParam(required = false) y: String?,
                          @RequestParam(required = false) m: String?,
                          // 540 键⑩ 68bcefbd 落款日参(doPrint1 para &d; 其余五支不读)
                          @RequestParam(required = false) d: String?,
                          // 541 social 八票·数据来源参(#28-32 四门 doPrint para &atj000;
                          // #27 社保定义内 atj000='1' 硬编码不传参)
                          @RequestParam(required = false) atj000: String?,
                          // 542 四件(#35 aaa030/aae002/ttype 三参+C16 zzid+C17/C18 atc900;
                          // 收 String trim 归真=旧引擎 getParameter 数值容忍形·C16 旧 JS
                          // '&zzid= '打字空格 quirk 前端不复刻·通道替换面申报)
                          @RequestParam(required = false) ttype: String?,
                          @RequestParam(required = false) zzid: String?,
                          @RequestParam(required = false) atc900: String?,
                          response: HttpServletResponse) {
        // 289 池① 第二支: reportId 分发(旧 Report-ResultAction.do 单通道按 reportId 分发同形;
        // 缺省=bdeb761c=287 接线面兼容·salary.js feelistChannel 原样传参零改动);
        // unknown reportId=400 诚实(旧端同参=引擎错误页 O04b 形·通道替换面声明)。
        // 291 批增两支(I030 P12/P15·T1 双证活形定谳): 各支必需参数自校(缺=400·与 efe
        // 缺 aae002=400 同形; 旧端缺参=200 参数面板页 92171B·通道替换面如实声明)。
        when (reportId ?: PILOT_REPORT_ID) {
            EFE_REPORT_ID -> return renderEfe54027(
                atb930 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "atb930 required"),
                aae002, response)
            PILOT_REPORT_ID -> return reportPilotStaticBde(
                atb930 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "atb930 required"),
                atc931 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "atc931 required"),
                atc937 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "atc937 required"),
                atc932 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "atc932 required"),
                aae002, response)
            TDDX_PRINT_REPORT_ID -> return renderTddxPrint(
                atb930 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "atb930 required for 10fdedb7"),
                aae036_b ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aae036_b required for 10fdedb7"),
                aae036_e ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aae036_e required for 10fdedb7"),
                response)
            TDDX_PRINT2_REPORT_ID -> return renderTddxPrint2(
                atd040 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "atd040 required for 0d265e32"),
                response)
            YB_XZRY_REPORT_ID -> return renderYbXzry(
                aaa030 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aaa030 required for 788f40a5"),
                aae002 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aae002 required for 788f40a5"),
                aaa100 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aaa100 required for 788f40a5"),
                abp016 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "abp016 required for 788f40a5"),
                atc9w1 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "atc9w1 required for 788f40a5"),
                response)
            // 单547 键③: tdca 增员申报表(旧 doPrint 两参 &aaa030&aae002·必需参自校同形)
            TDCA_ZYSB_REPORT_ID -> return renderTdcaZysb(
                aaa030 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aaa030 required for d5506e60"),
                aae002 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aae002 required for d5506e60"),
                response)
            // 单548 键③: tdcb 减员申报表(旧 doPrint 两参 &aaa030&aae002·必需参自校同形)
            TDCB_JYSB_REPORT_ID -> return renderTdcbJysb(
                aaa030 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aaa030 required for c1bd90e4"),
                aae002 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aae002 required for c1bd90e4"),
                response)
            GZB_SYB_REPORT_ID -> return renderGzbSyb(
                aae002 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aae002 required for 02c4dbaa"),
                aaa030 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aaa030 required for 02c4dbaa"),
                aaa020 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aaa020 required for 02c4dbaa"),
                y ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "y required for 02c4dbaa"),
                m ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "m required for 02c4dbaa"),
                response)
            // 540 键⑩: 无门无必需参(旧 doPrint1 空选=空串/缺参同 0 行渲染·renderBjsm KDoc)
            BJS_REPORT_ID -> return renderBjsm(
                aaa030, aaa100, aae002, y ?: "", m ?: "", d ?: "", response)
            // 541 social 八票·转款汇总表六键(#27-#32·必需参自校同形; #27 三参无 atj000)
            ZKMXSHEB_REPORT_ID -> return renderZkmxSheb(
                aae002 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aae002 required for 6a11ded6"),
                aaa020 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aaa020 required for 6a11ded6"),
                aaa030 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aaa030 required for 6a11ded6"),
                response)
            ZKMXSHENGYIB_REPORT_ID -> return renderZkmxShengyib(
                aae002 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aae002 required for 64fbe1a4"),
                aaa020 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aaa020 required for 64fbe1a4"),
                aaa030 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aaa030 required for 64fbe1a4"),
                atj000 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "atj000 required for 64fbe1a4"),
                response)
            ZKMXSHIYIB_REPORT_ID -> return renderZkmxShiyib(
                aae002 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aae002 required for a96e2fdd"),
                aaa020 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aaa020 required for a96e2fdd"),
                aaa030 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aaa030 required for a96e2fdd"),
                atj000 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "atj000 required for a96e2fdd"),
                response)
            ZKMXSGJJ_REPORT_ID -> return renderZkmxSgjj(
                aae002 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aae002 required for da5702c7"),
                aaa020 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aaa020 required for da5702c7"),
                aaa030 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aaa030 required for da5702c7"),
                atj000 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "atj000 required for da5702c7"),
                response)
            ZKMXXGJJ_REPORT_ID -> return renderZkmxXgjj(
                aae002 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aae002 required for 712a72fd"),
                aaa020 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aaa020 required for 712a72fd"),
                aaa030 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aaa030 required for 712a72fd"),
                atj000 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "atj000 required for 712a72fd"),
                response)
            ZKMXGS_REPORT_ID -> return renderZkmxGs(
                aae002 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aae002 required for cfc84eb3"),
                aaa020 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aaa020 required for cfc84eb3"),
                aaa030 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aaa030 required for cfc84eb3"),
                // atj000 可空=旧 doTab11Print 三门形忠实(tdhy_cont.js:1753 亲读: para 三参无
                // atj000)→NULL 绑=零行骨架(Oracle atj000=''≡NULL 同形·定义 Required=false
                // 无默认值亲读)。带 atj000="2" 的是邻键 doTab11Print1→单551 C27 搬(见下支)
                atj000, response)
            // 单551 键C27: tdhy 基数调整转款表(旧 doTab11Print1 四参 &aaa030&aae002&aaa020
            // &atj000="2" 字面量·必需参自校同形)
            TDHY_JSTK_REPORT_ID -> return renderTdhyJstk(
                aaa030 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aaa030 required for e984ac68"),
                aae002 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aae002 required for e984ac68"),
                aaa020 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aaa020 required for e984ac68"),
                atj000 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "atj000 required for e984ac68"),
                response)
            // 542 四件·必需参自校同形(String trim+数值归真·空/非数=400)
            YDFQK_REPORT_ID -> return renderYdfqk(
                aaa030 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aaa030 required for 38377d9d"),
                aae002 ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aae002 required for 38377d9d"),
                ttype?.trim() ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "ttype required for 38377d9d"),
                response)
            JCLD_REPORT_ID -> return renderJcld(
                (zzid?.trim()?.toLongOrNull()
                    ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "zzid numeric required for 89d166e1")),
                response)
            SHBZ_REPORT_ID -> return renderShbz(
                (atc900?.trim()?.toLongOrNull()
                    ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "atc900 numeric required for 2ce3db7c")),
                response)
            SYDJ_REPORT_ID -> return renderSydj(
                (atc900?.trim()?.toLongOrNull()
                    ?: throw ResponseStatusException(HttpStatus.BAD_REQUEST, "atc900 numeric required for 9e445be4")),
                response)
            else -> throw ResponseStatusException(HttpStatus.BAD_REQUEST, "unknown reportId: $reportId")
        }
    }

    /** efe54027 支(tddx/tddy 员工经济补偿金清单·M22 转译接线·池① 第二支)。调用面锚:
     *  tddy_dialog.js:35-49 initPage(活形·iframe.setSrc·参数只 atb930+aae002)+
     *  tddx_cont.js:37-54 doExport(死键 I030 P25·connect 注释态不复活)。页面宿主 tddy 整页
     *  =池④真缺口候波未建(前端 17 页无 tddy 入口·I031 ③.1), 本批=路由级接线; 宿主补面
     *  按 tddy 语义接(I031 判定 5: 死键处报表活着, 补面时按 tddy 语义接)。
     *  四数据集(定义双重反转义后 verbatim·work/ddcp289/):
     *  ds1=select atb931 from tb93 where atb930=$atb930(单位名);
     *  ds2=select * from td04 where aae114='1' and aae002=$aae002 and atb930=$atb930
     *      (主网格·格表达式引用列普查=ATD040/AAC003/ATD043/ATB90A/ATD047; 旧无 ORDER BY
     *       =物理任意序·新 atd040 定序=声明分歧族 bdeb 分歧 2 同族·CMP 基准=单行单元 T3 预检);
     *  ds3=to_char(sum(atd043/atb90a/atd047)) 三合计(Oracle TO_CHAR 剥尾零→sum+normVal 同形,
     *      285 ds9 先例); ds4=select aae119 .. rownum='1'(LIMIT 1 任意行·285 ds10 先例)。 */
    private fun renderEfe54027(atb930: Long, aae002: String?, response: HttpServletResponse) {
        val t0 = System.currentTimeMillis()
        if (aae002.isNullOrBlank())
            throw ResponseStatusException(HttpStatus.BAD_REQUEST, "aae002 required for efe54027")
        val ds1 = normRow(jdbcTemplate.queryForList(
            """SELECT atb931 AS "ATB931" FROM tb93 WHERE atb930=?""", atb930).firstOrNull())
        val ds2 = jdbcTemplate.queryForList(
            """SELECT atd040 AS "ATD040", aac003 AS "AAC003", atd043 AS "ATD043",
               atb90a AS "ATB90A", atd047 AS "ATD047"
               FROM td04 WHERE aae114='1' AND aae002=?::numeric AND atb930=? ORDER BY atd040""",
            aae002.toBigDecimal(), atb930).map { normRow(it) }
        val ds3 = normRow(jdbcTemplate.queryForList(
            """SELECT sum(atd043) AS "ATD043", sum(atb90a) AS "ATB90A", sum(atd047) AS "ATD047"
               FROM td04 WHERE aae114='1' AND aae002=?::numeric AND atb930=?""",
            aae002.toBigDecimal(), atb930).firstOrNull())
        val ds4 = normRow(jdbcTemplate.queryForList(
            """SELECT aae119 AS "AAE119" FROM td04
               WHERE aae114='1' AND aae002=?::numeric AND atb930=? LIMIT 1""",
            aae002.toBigDecimal(), atb930).firstOrNull())
        // 列可见性: ColGroup 无 Decode 计数门(异构要素申报 1), 首列 Visible=false(=! 恒隐)
        val vis = ReportPilotEfeLayout.COLS.associate { c -> c.idx to (c.gate == null) }
        val single = mapOf("ds1" to ds1, "ds3" to ds3, "ds4" to ds4)
        val html = renderGrid(EFE_DEF, vis, single, mapOf(4 to ds2))
        val ms = System.currentTimeMillis() - t0
        audit.log(null, "report:pilot-static", "reportId=efe54027 atb930=$atb930 aae002=$aae002",
            mapOf("rows" to ds2.size, "ms" to ms))
        response.contentType = "text/html;charset=UTF-8"
        response.outputStream.use { it.write(html.toByteArray(Charsets.UTF_8)) }
    }

    /** 10fdedb7 支(tddx_print·I030 P12 经济补偿金支付表打印确认单·M22 转译接线·池① 第二支)。
     *  调用面锚: tddx_cont.js:27 doPrint connect 活态 + :145-163(validate 门「请校验必录项目！」
     *  +atb930 空拒「请选择结算单元！」(半角)·para=&atb930&aae036_b&aae036_e dateFormat
     *  'yyyy-MM-dd'·window.open 直开宿主形)。定义 SQL verbatim(work/ddcp291/dataset_sqls291.txt):
     *  ds1_tb93=select atb931 from TB93 where atb930=$atb930(单位名);
     *  ds1_TD04=TD04 aae036 区间半开 [b, e+1)·列 TO_CHAR 裸 number → PG 原值+normVal 剥尾零
     *  同形(285 ds9 先例)·SM 串接 Oracle 空串语义 → coalesce 同形(头注申报);
     *  ORDER BY atd040=声明分歧(旧无 ORDER BY 物理序·Layout 头注 7·CMP 行多重集全等)。 */
    private fun renderTddxPrint(atb930: Long, aae036B: String, aae036E: String,
                                response: HttpServletResponse) {
        val t0 = System.currentTimeMillis()
        val dsUnit = normRow(jdbcTemplate.queryForList(
            """SELECT atb931 AS "ATB931" FROM tb93 WHERE atb930=?""", atb930).firstOrNull())
        val dsRows = jdbcTemplate.queryForList(
            """SELECT atd040 AS "ATD040", aac002 AS "AAC002", aac003 AS "AAC003",
               to_char(atc90b, 'yyyy-mm-dd') AS "ATC90B", atd044 AS "ATD044",
               atd041 AS "ATD041", atd045 AS "ATD045", atd046 AS "ATD046", atd043 AS "ATD043",
               '合同终止日期为' || coalesce(to_char(atc90i, 'yyyy-mm-dd'), '') AS "SM"
               FROM td04 WHERE aae036 >= ?::date AND aae036 < ?::date + 1 AND atb930=?
               ORDER BY atd040""",
            aae036B, aae036E, atb930).map { normRow(it) }
        val vis = ReportPilotTddxPrintLayout.COLS.associate { c -> c.idx to (c.gate == null) }
        val single = mapOf("ds1_tb93" to dsUnit)
        val html = renderGrid(TDDX_PRINT_DEF, vis, single, mapOf(4 to dsRows))
        val ms = System.currentTimeMillis() - t0
        audit.log(null, "report:pilot-static", "reportId=10fdedb7 atb930=$atb930 aae036_b=$aae036B aae036_e=$aae036E",
            mapOf("rows" to dsRows.size, "ms" to ms))
        response.contentType = "text/html;charset=UTF-8"
        response.outputStream.use { it.write(html.toByteArray(Charsets.UTF_8)) }
    }

    /** 0d265e32 支(tddx_print2·I030 P15 终止劳动合同协议书打印·M22 转译接线·池① 第二支)。
     *  调用面锚: tddx_cont.js:28 doPrint1 connect 活态 + :165-182(单选门「请选择一条信息！」
     *  全角·para=&atd040·window.open)+ tddx_dialog_query.js:19/:80-112(弹窗形同参)。
     *  ds1=TD04 WHERE atd040=$atd040 单行(Layout 头注 2 全角逗号 alias quirk 声明):
     *  ATC90I_DATE 四段 TO_CHAR 串接 → 每段 coalesce(Oracle 空串接语义同形·头注 8);
     *  四扩展带 4/5/6/8 各挂同 ds1(单行=各渲染 1 实例·Layout 头注 4);
     *  ds1 空(atd040 不存在)=四扩展带整带不渲染(Extend 0 实例语义)。 */
    private fun renderTddxPrint2(atd040: Long, response: HttpServletResponse) {
        val t0 = System.currentTimeMillis()
        val ds1 = normRow(jdbcTemplate.queryForList(
            """SELECT atd040 AS "ATD040", aac002 AS "AAC002", aac003 AS "AAC003",
               atb931 AS "ATB931", atd043 AS "ATD043", atd047 AS "ATD047",
               atd04a AS "ATD04A", atd04b AS "ATD04B",
               coalesce(to_char(atc90i, 'yyyy'), '') || '年' ||
               coalesce(to_char(atc90i, 'mm'), '') || '月' ||
               coalesce(to_char(atc90i, 'dd'), '') || '日' AS "ATC90I_DATE"
               FROM td04 WHERE atd040=?""", atd040).firstOrNull())
        val vis = ReportPilotXieyiLayout.COLS.associate { c -> c.idx to (c.gate == null) }
        val single = mapOf("ds1" to ds1)
        val rows = if (ds1 == null) emptyList() else listOf(ds1)
        val html = renderGrid(TDDX_PRINT2_DEF, vis, single,
            mapOf(4 to rows, 5 to rows, 6 to rows, 8 to rows))
        val ms = System.currentTimeMillis() - t0
        audit.log(null, "report:pilot-static", "reportId=0d265e32 atd040=$atd040",
            mapOf("rows" to rows.size, "ms" to ms))
        response.contentType = "text/html;charset=UTF-8"
        response.outputStream.use { it.write(html.toByteArray(Charsets.UTF_8)) }
    }

    /** 788f40a5 支(yb_xzry·492 键② af 减员表格·M22 转译接线)。调用面锚: tdcaf_cont.js:17
     *  doPrint 活态 :351-375(validate 门「请校验必录项!」半角=前端承载·para=&aaa030&aae002
     *  &aaa100&abp016=1&atc9w1=3 字面量·window.open 直开·无 PRC 前置)。定义 verbatim
     *  (work/ddcp492/rdx_datasets_extract.txt):
     *  ds1=TC9W1 CASE 三臂(atc9w1='3'→AAA005 / atc9w1+abp016→变更类型 / STR1 STR2 √□)+
     *      SUBSTR(ABP005,3,4)+WHERE 五参 ORDER BY BAZ001——PG 列小写 verbatim 翻写;
     *  ds4=aa03 填报日期(sysdate→now() 同形·裁定⑤)。
     *  运行时定谳五件(work/ddcp492/考据件 §三·Layout KDoc 详申报): ①副标题/「单位：元」/
     *  「或养老金」定义在册产物不渲染(跨格覆盖/隐列=引擎同构) ②Linage=10 分页(285 行 29 页)
     *  =chrome 不复刻→单页全量=旧末页结构自然推广(扩展带后无 RegionType 行仅末页渲染的
     *  p29post 实拍→单页自然含 row8-11 全带·零特判) ③seqNum() 小写 verbatim(ExprEval
     *  492 起大小写不敏感) ④引擎缺省列宽 60pt 实拍(col5/col11 显式照录) ⑤CASE 恒'停保' vs
     *  键① aa10 '减员' 异源双轨不归一(裁定收编)。 */
    private fun renderYbXzry(aaa030: Long, aae002: String, aaa100: String,
                             abp016: String, atc9w1: String, response: HttpServletResponse) {
        val t0 = System.currentTimeMillis()
        val ds1 = jdbcTemplate.queryForList(
            """SELECT baz001 AS "BAZ001",
               (CASE WHEN atc9w1='3' THEN aaa005 ELSE NULL END) AS "AAA005",
               aac003 AS "AAC003", substr(abp005,3,4) AS "ABP005", aac002 AS "AAC002",
               (CASE WHEN atc9w1='1' AND abp016='0' THEN '新参保'
                     WHEN atc9w1='1' AND abp016='6' THEN '续保'
                     WHEN atc9w1='3' THEN '停保' ELSE NULL END) AS "ABP016",
               aaa302_1 AS "AAA302_1",
               (CASE WHEN abp016 IN ('0','6') THEN '√' ELSE '□' END) AS "STR1",
               (CASE WHEN atc9w1='3' THEN '√' ELSE '□' END) AS "STR2"
               FROM tc9w1 WHERE atc9w1=? AND abp016=? AND aae002=?::numeric
                 AND aaa030=?::numeric AND aaa100=? ORDER BY baz001""",
            atc9w1, abp016, aae002.toBigDecimal(), aaa030, aaa100).map { normRow(it) }
        val ds4 = normRow(jdbcTemplate.queryForList(
            """SELECT aaa031 AS "AAA031",
               '填报日期：'||to_char(now(),'yyyy')||'年'||to_char(now(),'mm')||'月'||
               to_char(now(),'dd')||'日' AS "TBRQ"
               FROM aa03 WHERE aaa030=?::numeric""", aaa030).firstOrNull())
        val vis = ReportPilotYbXzryLayout.COLS.associate { c -> c.idx to (c.gate == null) }
        val single = mapOf("ds1" to ds1.firstOrNull(), "ds4" to ds4)
        val html = renderGrid(YB_XZRY_DEF, vis, single, mapOf(7 to ds1))
        val ms = System.currentTimeMillis() - t0
        audit.log(null, "report:pilot-static",
            "reportId=788f40a5 aaa030=$aaa030 aae002=$aae002 aaa100=$aaa100 abp016=$abp016 atc9w1=$atc9w1",
            mapOf("rows" to ds1.size, "ms" to ms))
        response.contentType = "text/html;charset=UTF-8"
        response.outputStream.use { it.write(html.toByteArray(Charsets.UTF_8)) }
    }

    /** d5506e60 支(tdca 增员申报表·单547 键③ M22 转译接线)。调用面锚:
     *  tdca_cont.js:393-408 doPrint 活态(:22 connect jsid_export2·户头门「请先选择险金户头
     *  名称!」半角 :398·tc9wStore_query 行0 取 aaa030/aae002·window.open
     *  Report-ResultAction.do?reportId=d5506e60…&aaa030&aae002 直开无 PRC 前置)。
     *  定义 verbatim(work/ddcp547/report_define_d5506e60.xml):
     *  ds1=tc9w 14 列 where atc9w8='1' and atc9w1='1' and aae002/$aaa030 order by atc9w0
     *      (:3113)——RM=旧 ROWNUM 排序前赋值物理序(老库物理删后可跳变)→新 row_number()
     *      OVER (ORDER BY atc9w0) 排序后连续序(GZB 02c4dbaa 裁定⑩同族分歧申报);
     *  ds2=sysdate 填报日期(:3165 AAE001=年月日串+sj=yyyy-mm-dd·sj 无引用格照录)——
     *      旧 substr(...,0,4) Oracle 0 起点归一 1(449 课实拍形·PG substr 0 起点会丢首
     *      字符=有意归真申报)→now() 同形(492 裁⑤);
     *  ds3=AAE019 首行(:3181 rownum='1' 字符串比较 quirk=Oracle 隐式转换实义首行→
     *      LIMIT 1 同义); 列型 psql 实拍: abp102/abp203 等全 varchar→fmt=null(492 课)
     *  等义实拍(CMP): 8091 重放 ora_d5506e60(基线在册·探针腿照 492 双点形)。 */
    private fun renderTdcaZysb(aaa030: Long, aae002: String, response: HttpServletResponse) {
        val t0 = System.currentTimeMillis()
        val ds1 = jdbcTemplate.queryForList(
            """SELECT to_char(row_number() OVER (ORDER BY atc9w0)) AS "RM",
               to_char(atc9w0) AS "ATC9W0", aac001 AS "AAC001", aac003 AS "AAC003",
               aac002 AS "AAC002", abp003 AS "ABP003", abp107 AS "ABP107",
               abp108 AS "ABP108", abp109 AS "ABP109", abp104 AS "ABP104",
               abp203 AS "ABP203", abp102 AS "ABP102", abp00b AS "ABP00B"
               FROM tc9w WHERE atc9w8='1' AND atc9w1='1'
                 AND aae002=?::numeric AND aaa030=?::numeric ORDER BY atc9w0""",
            aae002.toBigDecimal(), aaa030).map { normRow(it) }
        val ds2 = normRow(jdbcTemplate.queryForList(
            """SELECT to_char(now(),'yyyy')||'年'||to_char(now(),'mm')||'月'||
               to_char(now(),'dd')||'日' AS "AAE001", to_char(now(),'yyyy-mm-dd') AS "SJ" """
        ).firstOrNull())
        val ds3 = normRow(jdbcTemplate.queryForList(
            """SELECT aae019 AS "AAE019" FROM tc9w WHERE atc9w8='1' AND atc9w1='1'
               AND aae002=?::numeric AND aaa030=?::numeric LIMIT 1""",
            aae002.toBigDecimal(), aaa030).firstOrNull())
        val vis = ReportPilotTdcaLayout.COLS.associate { c -> c.idx to (c.gate == null) }
        val single = mapOf("ds1" to ds1.firstOrNull(), "ds2" to ds2, "ds3" to ds3)
        val html = renderGrid(TDCA_ZYSB_DEF, vis, single, mapOf(6 to ds1))
        val ms = System.currentTimeMillis() - t0
        audit.log(null, "report:pilot-static",
            "reportId=d5506e60 aaa030=$aaa030 aae002=$aae002",
            mapOf("rows" to ds1.size, "ms" to ms))
        response.contentType = "text/html;charset=UTF-8"
        response.outputStream.use { it.write(html.toByteArray(Charsets.UTF_8)) }
    }

    /** c1bd90e4 支(tdcb 减员申报表·单548 键③ M22 转译接线)。调用面锚:
     *  tdcb_cont.js:171-183 doPrint 活态(:22 connect jsid_export1·仅户头门「请先选择险金户头
     *  名称!」半角 :174-176·tc9wStore_query 行0 取 aaa030/aae002·window.open
     *  Report-ResultAction.do?reportId=c1bd90e4…&aaa030&aae002 直开无 PRC 前置)。
     *  定义 verbatim(work/ddcp548/report_define_c1bd90e4.xml):
     *  ds1=tc9w 10 列 where atc9w1='3' and atc9w8='3' and aae002/$aaa030 order by RM
     *      —RM=旧 ROWNUM 别名排序前赋值物理序→新 row_number() OVER (ORDER BY atc9w0)
     *      排序后连续序(GZB 02c4dbaa 裁定⑩/547 同族分歧申报);
     *  ds2=sysdate 填报日期(:dump AAE001=年月日串+sj=yyyy-mm-dd·sj 无引用格照录)——
     *      旧 substr(...,0,4) Oracle 0 起点归一 1(449 课·547 同申报)→now() 同形(492 裁⑤);
     *  ds3=AAE019 首行(rownum='1' 字符串比较 quirk→LIMIT 1 同义·547 同形)⭐条件
     *      atc9w8='1' and atc9w1='1'=报增条件复制残留 verbatim 照录(Layout KDoc quirk 2)
     *      ——减员表签注却查报增批次经办人=旧产物同面; 列型 psql 实拍 varchar→fmt=null(492 课)
     *  等义实拍(CMP): 8091 重放 ora_c1bd90e4(基线在册·探针腿照 492 双点形)。 */
    private fun renderTdcbJysb(aaa030: Long, aae002: String, response: HttpServletResponse) {
        val t0 = System.currentTimeMillis()
        val ds1 = jdbcTemplate.queryForList(
            """SELECT to_char(row_number() OVER (ORDER BY atc9w0)) AS "RM",
               to_char(atc9w0) AS "ATC9W0", aac001 AS "AAC001", aac003 AS "AAC003",
               aac002 AS "AAC002", abp106 AS "ABP106", abp002 AS "ABP002",
               abp203 AS "ABP203", abp201 AS "ABP201", abp011 AS "ABP011"
               FROM tc9w WHERE atc9w1='3' AND atc9w8='3'
                 AND aae002=?::numeric AND aaa030=?::numeric ORDER BY atc9w0""",
            aae002.toBigDecimal(), aaa030).map { normRow(it) }
        val ds2 = normRow(jdbcTemplate.queryForList(
            """SELECT to_char(now(),'yyyy')||'年'||to_char(now(),'mm')||'月'||
               to_char(now(),'dd')||'日' AS "AAE001", to_char(now(),'yyyy-mm-dd') AS "SJ" """
        ).firstOrNull())
        val ds3 = normRow(jdbcTemplate.queryForList(
            """SELECT aae019 AS "AAE019" FROM tc9w WHERE atc9w8='1' AND atc9w1='1'
               AND aae002=?::numeric AND aaa030=?::numeric LIMIT 1""",
            aae002.toBigDecimal(), aaa030).firstOrNull())
        val vis = ReportPilotTdcbLayout.COLS.associate { c -> c.idx to (c.gate == null) }
        val single = mapOf("ds1" to ds1.firstOrNull(), "ds2" to ds2, "ds3" to ds3)
        val html = renderGrid(TDCB_JYSB_DEF, vis, single, mapOf(6 to ds1))
        val ms = System.currentTimeMillis() - t0
        audit.log(null, "report:pilot-static",
            "reportId=c1bd90e4 aaa030=$aaa030 aae002=$aae002",
            mapOf("rows" to ds1.size, "ms" to ms))
        response.contentType = "text/html;charset=UTF-8"
        response.outputStream.use { it.write(html.toByteArray(Charsets.UTF_8)) }
    }

    /** 02c4dbaa 支(gzb_syb·492 键④ ax 生成工资表打印版·M22 转译接线)。调用面锚:
     *  tdcax_cont.js:51 doPrint 活态 :505-529(PRC_省医保工资表 四参·appCode==-1 alert
     *  errMsg return=前端 catch 承载·成功支无 alert 无刷新→window.open reportId=02c4dbaa
     *  &aae002&aaa030&aaa020={aaa100}&y=&m==report.js gzbPrint 同形)。定义 verbatim
     *  (work/ddcp492/rdx_datasets_extract.txt):
     *  ds1=TC9W_BP07 TO_CHAR(rownum) RM 十二列 where 三参——旧 rownum 物理任意序→新
     *      to_char(row_number() OVER (ORDER BY id)) 显式 id 序(裁定⑩·277 先例声明分歧族);
     *  ds2=TO_CHAR(sum(ABP002..008)) 七列——旧 TO_CHAR(sum()) 裸 number 剥尾零→PG sum()+
     *      normVal 剥尾零同形(285 ds9 先例); bp07 abp002-008 varchar 列型(psql 实拍)→
     *      sum(nullif(abp00x,'')::numeric)(''→NULL 同 Oracle 空串语义·202110 域 bp_empty=0
     *      实测), alias 照定义字段名 AS "TO_CHAR(SUM(ABP00x))" 供 band6 表达式 verbatim 引用;
     *  $y/$m 参数引用(标题计算值)=single["params"] 伪行承载(ExprEval $name 分支 492 新形制);
     *  无显式 Linage→引擎缺省分页(179 行 10 页实拍)=chrome 不复刻单页全量(788 同申报);
     *  合计行无行标 quirk 保留(裁⑪)·医疗 0.02/房积金 0.07 字面量 verbatim。 */
    private fun renderGzbSyb(aae002: String, aaa030: Long, aaa020: String,
                             y: String, m: String, response: HttpServletResponse) {
        val t0 = System.currentTimeMillis()
        val ds1 = jdbcTemplate.queryForList(
            """SELECT to_char(row_number() OVER (ORDER BY id)) AS "RM", id AS "ID",
               abpzzz AS "ABPZZZ", aac003 AS "AAC003", abp001 AS "ABP001", abp002 AS "ABP002",
               abp003 AS "ABP003", abp004 AS "ABP004", abp005 AS "ABP005", abp006 AS "ABP006",
               abp007 AS "ABP007", abp008 AS "ABP008"
               FROM tc9w_bp07 WHERE aae002=?::numeric AND aaa030=?::numeric AND aaa020=?
               ORDER BY id""",
            aae002.toBigDecimal(), aaa030, aaa020).map { normRow(it) }
        val sumCols = (2..8).map { "abp00$it" }
            .joinToString(", ") { "sum(nullif($it,'')::numeric) AS \"TO_CHAR(SUM(${it.uppercase()}))\"" }
        val ds2 = normRow(jdbcTemplate.queryForList(
            """SELECT $sumCols FROM tc9w_bp07
               WHERE aae002=?::numeric AND aaa030=?::numeric AND aaa020=?""",
            aae002.toBigDecimal(), aaa030, aaa020).firstOrNull())
        val vis = ReportPilotGzbSybLayout.COLS.associate { c -> c.idx to (c.gate == null) }
        val single = mapOf("ds1" to ds1.firstOrNull(), "ds2" to ds2,
            "params" to mapOf<String, String?>("y" to y, "m" to m))
        val html = renderGrid(GZB_SYB_DEF, vis, single, mapOf(5 to ds1))
        val ms = System.currentTimeMillis() - t0
        audit.log(null, "report:pilot-static",
            "reportId=02c4dbaa aae002=$aae002 aaa030=$aaa030 aaa020=$aaa020 y=$y m=$m",
            mapOf("rows" to ds1.size, "ms" to ms))
        response.contentType = "text/html;charset=UTF-8"
        response.outputStream.use { it.write(html.toByteArray(Charsets.UTF_8)) }
    }

    /** 68bcefbd 支(情况说明·540 六票读腿键⑩ tdcae jsid_print1 M22 转译接线)。调用面锚:
     *  tdcae_cont.js:67-79 doPrint1(:45 connect 活态): 无门·y/m/d=服务器 DB 时间
     *  (lemis.util.getCurrentDBTime dateFormat y/M/d)→新=前端本地时点传参(承时基差异
     *  申报)·para=&aaa030&aaa100&aae002(表单实值, 空选=空串)·window.open 直开。
     *  定义 verbatim(work/ddcp540/68bcefbd_report_define.xml·Layout KDoc 申报面):
     *  ds1=TO_CHAR(COUNT(1)) RS,TO_CHAR(SUM(ABP007)) HJ FROM TC9U_BP01 WHERE AAE002=
     *  $AAE002 AND AAA030=$AAA030 AND AAA100=$AAA100(聚合恒单行): abp007 varchar 列型
     *  (psql 实拍)→sum(nullif(abp007,'')::numeric)+normVal 剥尾零(TO_CHAR 同形·实拍
     *  8270/22380); 空/非数字参→NULL 绑(Oracle '=NULL 恒假' 0 行同形·count=0/hj null→
     *  空串)。ds2=select aa030,aaa031 from aa03 where AAA030=$AAA030(首行取值=引擎数据集
     *  首行语义)。$y/$m/$d=single["params"] 伪行(492 同形); 静态五带=ReportPilotBjsmLayout。 */
    private fun renderBjsm(aaa030: Long?, aaa100: String?, aae002: String?,
                           y: String, m: String, d: String, response: HttpServletResponse) {
        val t0 = System.currentTimeMillis()
        val ds1 = normRow(jdbcTemplate.queryForList(
            """SELECT count(1) AS "RS", sum(nullif(abp007,'')::numeric) AS "HJ"
               FROM tc9u_bp01 WHERE aae002=? AND aaa030=? AND aaa100=?""",
            aae002?.toLongOrNull(), aaa030, aaa100 ?: "").firstOrNull())
        val ds2 = normRow(jdbcTemplate.queryForList(
            """SELECT aaa031 AS "AAA031" FROM aa03 WHERE aaa030=?""", aaa030).firstOrNull())
        val single = mapOf("ds1" to ds1, "ds2" to ds2,
            "params" to mapOf<String, String?>("y" to y, "m" to m, "d" to d))
        val vis = ReportPilotBjsmLayout.COLS.associate { c -> c.idx to (c.gate == null) }
        val html = renderGrid(BJS_DEF, vis, single, emptyMap())
        val ms = System.currentTimeMillis() - t0
        audit.log(null, "report:pilot-static",
            "reportId=68bcefbd aaa030=$aaa030 aaa100=$aaa100 aae002=$aae002 y=$y m=$m d=$d",
            mapOf("ms" to ms))
        response.contentType = "text/html;charset=UTF-8"
        response.outputStream.use { it.write(html.toByteArray(Charsets.UTF_8)) }
    }

    // =====================================================================
    // 541 social 八票读腿·转款汇总表六键(#27-#32 六支·tdhy 转款汇总区 M22 转译接线)
    // =====================================================================
    // 六支共用 SQL 转译规则(verbatim 底稿=define_decode_census.log·出处见各支 KDoc):
    // ① ds2 sum(TO_CHAR(col))→PG sum(col)+normRow 剥尾零(TO_CHAR(NUMBER) 剥尾零同形·
    //    285 ds9 先例; 数据列全 numeric·pg541_coltype.log 实拍, 零 nullif 需求);
    //    聚合 SQL 尾 order by xh(Oracle 聚合恒单行, 死序)=声明不搬。
    // ② ds1 TO_CHAR(col) 全列→PG 原值列+normRow 同形(numeric ::text 原值尾零
    //    stripTrailingZeros 同剥·bdeb ds2 ::text 先例)。
    // ③ rownum='1'→LIMIT 1(285 ds10 先例); 标题数据集取首行=引擎数据集首行语义。
    // ④ 族A 标题 substr(AAE002,1,4)/(5,2)→substr(aae002::text,…)(aae002 numeric(6,0)
    //    ::text='202612' 同位; TO_CHAR 包裹=数值→串恒等式声明)。
    // ⑤ 族B 标题 add_months(to_date(aae002,'YYYY-MM'),1)→to_date(aae002::text,'YYYYMM')
    //    +interval '1 month'——PG 无 Oracle 宽松日期形(to_date('2026-11','YYYYMM')
    //    直接 ERROR·Db541DateFmtProbe 实测); 输入恒 YYYYMM 数字形时两形结果等价=
    //    有意差异申报(回执对照表)。无 add_months 月底钳位差异面(月初+1 月同形)。
    // ⑥ decode(atj000,'1','转账','补缴')→CASE WHEN(同值域两支)。
    // ⑦ 死数据集(定义在册布局零格引用)=不执行, 渲染面不可达(bdeb761c ds4/ds7 同形
    //    申报): #27 ds5-ds9(AAA032 族+ds8 SUM 对+AAA036)/#28 ds5(非零行计数)/
    //    #30 ds5-ds7(AAA033 族·转账五带硬编码字面量替代)/#32 ds5(非零行计数)。
    // ⑧ ds4=aa03 aaa031 户头名(引擎数据集首行→firstOrNull·renderBjsm ds2 同形)。
    // ⑨ 扩展带形=renderGrid expandBands 双键(数据行带 ds1+合计行带 ds2 聚合单行)·
    //    expandEmpty=true: 组零行=数据带整带不渲染/合计带 SUM 恒 1 行恒渲染(引擎
    //    Extend 同形); SeqNum 无引用=seq 恒 0 形(六件布局零 SeqNum 引用·生成码核)。
    private fun renderZkmx(reportId: String, def: GridDef, dataBand: Int, sumBand: Int,
                           sqlDs1: String, args1: List<Any?>,
                           sqlDs2: String, args2: List<Any?>,
                           sqlDs3: String, args3: List<Any?>,
                           aaa030: Long, auditCtx: String,
                           extraSingle: Map<String, Map<String, String?>?> = emptyMap(),
                           response: HttpServletResponse) {
        val t0 = System.currentTimeMillis()
        val ds1 = jdbcTemplate.queryForList(sqlDs1, *args1.toTypedArray()).map { normRow(it) }
        val ds2 = normRow(jdbcTemplate.queryForList(sqlDs2, *args2.toTypedArray()).firstOrNull())
        val ds3 = normRow(jdbcTemplate.queryForList(sqlDs3, *args3.toTypedArray()).firstOrNull())
        val ds4 = normRow(jdbcTemplate.queryForList(
            """SELECT aaa031 AS "AAA031" FROM aa03 WHERE aaa030=?""", aaa030).firstOrNull())
        val vis = def.cols.associate { c -> c.idx to (c.gate == null) }
        val single = mapOf("ds1" to ds1.firstOrNull(), "ds2" to ds2, "ds3" to ds3,
            "ds4" to ds4) + extraSingle
        val html = renderGrid(def, vis, single,
            mapOf(dataBand to ds1, sumBand to listOf(ds2)))
        val ms = System.currentTimeMillis() - t0
        audit.log(null, "report:pilot-static", "reportId=$reportId $auditCtx",
            mapOf("rows" to ds1.size, "ms" to ms))
        response.contentType = "text/html;charset=UTF-8"
        response.outputStream.use { it.write(html.toByteArray(Charsets.UTF_8)) }
    }

    /** 6a11ded6 支(社保转款明细 tj0a·#27 btn_tab4_print 旧键名「转款汇总表」→connect tdhy_cont.js:44→doTab4Print :430)。
     *  调用面: tab4 三门 verbatim(请先录入业务年月/请先选择区划名称/请先选择险金户头
     *  名称!)→para=&aaa030&aae002&aaa020 三参。定义 verbatim(work/ddcp541/
     *  report_define_6a11ded6.xml): ds1 16 列 WHERE t.atj000='1'(无 $atj000 参=定义
     *  硬编码, 与 tab4 无数据来源门同形) ORDER BY xh; ds3 标题='社保'||…||'月转款明细'。 */
    private fun renderZkmxSheb(aae002: String, aaa020: String, aaa030: Long,
                             response: HttpServletResponse) {
        val args = listOf<Any?>(aaa030, aaa020, aae002.toBigDecimal())
        renderZkmx(ZKMXSHEB_REPORT_ID, ZKMXSHEB_DEF, 6, 7,
            """SELECT atb930 AS "ATB930", xh AS "XH", atb931 AS "ATB931",
               atj0a2 AS "ATJ0A2", atj0a3 AS "ATJ0A3", atj0a4 AS "ATJ0A4", atj0a7 AS "ATJ0A7",
               atj0a2_b AS "ATJ0A2_B", atj0a3_b AS "ATJ0A3_B", atj0a4_b AS "ATJ0A4_B",
               atj0a5 AS "ATJ0A5", atj0a6 AS "ATJ0A6", atj0a7_b AS "ATJ0A7_B",
               atj0a3_z AS "ATJ0A3_Z", atj0a4_z AS "ATJ0A4_Z", atj0a7_z AS "ATJ0A7_Z"
               FROM tj0a WHERE atj000='1' AND aaa030=?::numeric AND aaa020=? AND aae002=?::numeric
               ORDER BY xh""",
            args,
            """SELECT sum(atj0a2) AS "ATJ0A2", sum(atj0a3) AS "ATJ0A3", sum(atj0a4) AS "ATJ0A4",
               sum(atj0a7) AS "ATJ0A7", sum(atj0a2_b) AS "ATJ0A2_B", sum(atj0a3_b) AS "ATJ0A3_B",
               sum(atj0a4_b) AS "ATJ0A4_B", sum(atj0a5) AS "ATJ0A5", sum(atj0a6) AS "ATJ0A6",
               sum(atj0a7_b) AS "ATJ0A7_B", sum(atj0a3_z) AS "ATJ0A3_Z", sum(atj0a4_z) AS "ATJ0A4_Z",
               sum(atj0a7_z) AS "ATJ0A7_Z"
               FROM tj0a WHERE atj000='1' AND aaa030=?::numeric AND aaa020=? AND aae002=?::numeric""",
            args,
            """SELECT '社保'||substr(aae002::text,1,4)||'年'||substr(aae002::text,5,2)||'月转款明细'
               AS "AAE002", aae019 AS "AAE019"
               FROM tj0a WHERE atj000='1' AND aaa030=?::numeric AND aaa020=? AND aae002=?::numeric
               LIMIT 1""",
            args,
            aaa030, "aae002=$aae002 aaa020=$aaa020 aaa030=$aaa030", response = response)
    }

    /** 64fbe1a4 支(省医保转账明细 tj0b·#28 btn_tab5_print→connect :82→doTab5Print :677)。
     *  调用面: tab5 四门(+请先选数据来源!)→para 四参 &aaa030&aae002&aaa020&atj000。
     *  定义 verbatim(report_define_64fbe1a4.xml): ds1 22 列 TO_CHAR 全列(规则②);
     *  ds3 标题='省医保'||add_months…(族B 规则⑤); ds5 非零行计数七列=死数据集(规则⑦)。 */
    private fun renderZkmxShengyib(aae002: String, aaa020: String, aaa030: Long, atj000: String,
                              response: HttpServletResponse) {
        val args = listOf<Any?>(aaa030, aaa020, aae002.toBigDecimal(), atj000)
        renderZkmx(ZKMXSHENGYIB_REPORT_ID, ZKMXSHENGYIB_DEF, 6, 7,
            """SELECT atb930 AS "ATB930", xh AS "XH", atb931 AS "ATB931",
               atj0b2 AS "ATJ0B2", baa002 AS "BAA002", bba002 AS "BBA002", atb90t AS "ATB90T",
               bba004 AS "BBA004", bba005 AS "BBA005", daa001 AS "DAA001", atj0b6 AS "ATJ0B6",
               atj0b5 AS "ATJ0B5", atj0b2_b AS "ATJ0B2_B", baa002_b AS "BAA002_B",
               bba002_b AS "BBA002_B", atb90t_b AS "ATB90T_B", bba004_b AS "BBA004_B",
               bba005_b AS "BBA005_B", daa001_b AS "DAA001_B", atj0b6_b AS "ATJ0B6_B",
               atj0b5_b AS "ATJ0B5_B", atj0b5_z AS "ATJ0B5_Z"
               FROM tj0b WHERE aaa030=?::numeric AND aaa020=? AND aae002=?::numeric AND atj000=?
               ORDER BY xh""",
            args,
            """SELECT sum(atj0b2) AS "ATJ0B2", sum(baa002) AS "BAA002", sum(bba002) AS "BBA002",
               sum(atb90t) AS "ATB90T", sum(bba004) AS "BBA004", sum(bba005) AS "BBA005",
               sum(daa001) AS "DAA001", sum(atj0b6) AS "ATJ0B6", sum(atj0b5) AS "ATJ0B5",
               sum(atj0b2_b) AS "ATJ0B2_B", sum(baa002_b) AS "BAA002_B", sum(bba002_b) AS "BBA002_B",
               sum(atb90t_b) AS "ATB90T_B", sum(bba004_b) AS "BBA004_B", sum(bba005_b) AS "BBA005_B",
               sum(daa001_b) AS "DAA001_B", sum(atj0b6_b) AS "ATJ0B6_B", sum(atj0b5_b) AS "ATJ0B5_B",
               sum(atj0b5_z) AS "ATJ0B5_Z"
               FROM tj0b WHERE aaa030=?::numeric AND aaa020=? AND aae002=?::numeric AND atj000=?""",
            args,
            """SELECT '省医保'||to_char(to_date(aae002::text,'YYYYMM') + interval '1 month','YYYY')
               ||'年'||to_char(to_date(aae002::text,'YYYYMM') + interval '1 month','MM')||'月转账明细'
               AS "AAE002", aae019 AS "AAE019"
               FROM tj0b WHERE aaa030=?::numeric AND aaa020=? AND aae002=?::numeric AND atj000=?
               LIMIT 1""",
            args,
            aaa030, "aae002=$aae002 aaa020=$aaa020 aaa030=$aaa030 atj000=$atj000",
            response = response)
    }

    /** a96e2fdd 支(市医保明细 tj0c·#29 btn_tab6_print→connect :120→doTab6Print :920·四门)。
     *  定义 quirk verbatim(report_define_a96e2fdd.xml): ①ds1/ds2 WHERE atj000='1' AND
     *  atj000=? 双条件(传≠'1'=零行·旧同形忠实); ②ds3 尾 AAE002+1 AS "AAE002" 数字加一
     *  (202612+1=202613·制表人带尾挂引用=活引用非死列·layout band8 L7); ③标题列名
     *  AAE002_1(与 AAE002 并存)。 */
    private fun renderZkmxShiyib(aae002: String, aaa020: String, aaa030: Long, atj000: String,
                             response: HttpServletResponse) {
        val args = listOf<Any?>(aaa030, aaa020, aae002.toBigDecimal(), atj000)
        renderZkmx(ZKMXSHIYIB_REPORT_ID, ZKMXSHIYIB_DEF, 6, 7,
            """SELECT atb930 AS "ATB930", xh AS "XH", atb931 AS "ATB931", atj0c2 AS "ATJ0C2",
               bba002 AS "BBA002", baa002 AS "BAA002", bba004 AS "BBA004", bba005 AS "BBA005",
               daa001 AS "DAA001", atj0c5 AS "ATJ0C5"
               FROM tj0c WHERE atj000='1' AND aaa030=?::numeric AND aaa020=? AND aae002=?::numeric
                 AND atj000=? ORDER BY xh""",
            args,
            """SELECT sum(atj0c2) AS "ATJ0C2", sum(bba002) AS "BBA002", sum(baa002) AS "BAA002",
               sum(bba004) AS "BBA004", sum(bba005) AS "BBA005", sum(daa001) AS "DAA001",
               sum(atj0c5) AS "ATJ0C5"
               FROM tj0c WHERE atj000='1' AND aaa030=?::numeric AND aaa020=? AND aae002=?::numeric
                 AND atj000=?""",
            args,
            """SELECT '市医保'||to_char(to_date(aae002::text,'YYYYMM') + interval '1 month','YYYY')
               ||'年'||to_char(to_date(aae002::text,'YYYYMM') + interval '1 month','MM')
               ||'月医疗保险明细' AS "AAE002_1", aae019 AS "AAE019", aae002 + 1 AS "AAE002"
               FROM tj0c WHERE atj000='1' AND aaa030=?::numeric AND aaa020=? AND aae002=?::numeric
                 AND atj000=? LIMIT 1""",
            args,
            aaa030, "aae002=$aae002 aaa020=$aaa020 aaa030=$aaa030 atj000=$atj000",
            response = response)
    }

    /** da5702c7 支(省公积金转款明细 tj0d·#30 btn_tab7_print→connect :164→doTab7Print :1282
     *  doTab7Print·四门)。定义 verbatim(report_define_da5702c7.xml): ds3 标题=
     *  '省公积金'||…||decode(atj000,'1','转账','补缴')||'明细'(规则⑥); T8-T11 转账
     *  四带=硬编码字面量 verbatim(长春省直住房公积金管理分中心/账号 2200 1480 4000
     *  5252 6269/建行大经路支行/单位编码 526·layout 转写件在册); T12 转账金额=
     *  select('ds8','SUM(ATJ0D5)')+'元'(PG 别名引号含括号·normRow 键大写同形);
     *  ds5-ds7(AAA033 族)=死数据集(规则⑦·硬编码替代)。 */
    private fun renderZkmxSgjj(aae002: String, aaa020: String, aaa030: Long, atj000: String,
                               response: HttpServletResponse) {
        val args = listOf<Any?>(aaa030, aaa020, aae002.toBigDecimal(), atj000)
        val ds8 = normRow(jdbcTemplate.queryForList(
            """SELECT sum(atj0d5) AS "SUM(ATJ0D5)" FROM tj0d
               WHERE aaa030=?::numeric AND aaa020=? AND aae002=?::numeric AND atj000=?""",
            aaa030, aaa020, aae002.toBigDecimal(), atj000).firstOrNull())
        renderZkmx(ZKMXSGJJ_REPORT_ID, ZKMXSGJJ_DEF, 5, 6,
            """SELECT atb930 AS "ATB930", xh AS "XH", atb931 AS "ATB931", atj0d2 AS "ATJ0D2",
               caa001 AS "CAA001", caa002 AS "CAA002", atj0d5 AS "ATJ0D5"
               FROM tj0d WHERE aaa030=?::numeric AND aaa020=? AND aae002=?::numeric AND atj000=?
               ORDER BY xh""",
            args,
            """SELECT sum(atj0d2) AS "ATJ0D2", sum(caa001) AS "CAA001", sum(caa002) AS "CAA002",
               sum(atj0d5) AS "ATJ0D5"
               FROM tj0d WHERE aaa030=?::numeric AND aaa020=? AND aae002=?::numeric AND atj000=?""",
            args,
            """SELECT '省公积金'||substr(aae002::text,1,4)||'年'||substr(aae002::text,5,2)||'月'
               ||(CASE WHEN atj000='1' THEN '转账' ELSE '补缴' END)||'明细' AS "AAE002",
               aae019 AS "AAE019"
               FROM tj0d WHERE aaa030=?::numeric AND aaa020=? AND aae002=?::numeric AND atj000=?
               LIMIT 1""",
            args,
            aaa030, "aae002=$aae002 aaa020=$aaa020 aaa030=$aaa030 atj000=$atj000",
            extraSingle = mapOf("ds8" to ds8), response = response)
    }

    /** 712a72fd 支(市公积金转款明细 tj0e·#31 btn_tab8_print→connect :195→doTab8Print :1497
     *  doTab8Print·四门)。定义 verbatim(report_define_712a72fd.xml): ds3 同 #30
     *  '市公积金'||…decode…; T8-T12 转账五带=数据驱动(ds5=aa03 AAA033_1 转账名称/
     *  AAA033 账号/AAA033_2 开户银行/AAE013 备注·ds6=SUM(ATJ0E5)); 布局值引用四列
     *  与 SUM(ATJ0E5)(layout_kt_712a72fd.txt 在册)。 */
    private fun renderZkmxXgjj(aae002: String, aaa020: String, aaa030: Long, atj000: String,
                               response: HttpServletResponse) {
        val args = listOf<Any?>(aaa030, aaa020, aae002.toBigDecimal(), atj000)
        val ds5 = normRow(jdbcTemplate.queryForList(
            """SELECT aaa033_1 AS "AAA033_1", aaa033_2 AS "AAA033_2", aaa033 AS "AAA033",
               aae013 AS "AAE013" FROM aa03 WHERE aaa030=?""",
            aaa030).firstOrNull())
        val ds6 = normRow(jdbcTemplate.queryForList(
            """SELECT sum(atj0e5) AS "SUM(ATJ0E5)" FROM tj0e
               WHERE aaa030=?::numeric AND aaa020=? AND aae002=?::numeric AND atj000=?""",
            aaa030, aaa020, aae002.toBigDecimal(), atj000).firstOrNull())
        renderZkmx(ZKMXXGJJ_REPORT_ID, ZKMXXGJJ_DEF, 5, 6,
            """SELECT atb930 AS "ATB930", xh AS "XH", atb931 AS "ATB931", atj0e2 AS "ATJ0E2",
               caa001 AS "CAA001", caa002 AS "CAA002", atj0e5 AS "ATJ0E5"
               FROM tj0e WHERE aaa030=?::numeric AND aaa020=? AND aae002=?::numeric AND atj000=?
               ORDER BY xh""",
            args,
            """SELECT sum(atj0e2) AS "ATJ0E2", sum(caa001) AS "CAA001", sum(caa002) AS "CAA002",
               sum(atj0e5) AS "ATJ0E5"
               FROM tj0e WHERE aaa030=?::numeric AND aaa020=? AND aae002=?::numeric AND atj000=?""",
            args,
            """SELECT '市公积金'||substr(aae002::text,1,4)||'年'||substr(aae002::text,5,2)||'月'
               ||(CASE WHEN atj000='1' THEN '转账' ELSE '补缴' END)||'明细' AS "AAE002",
               aae019 AS "AAE019"
               FROM tj0e WHERE aaa030=?::numeric AND aaa020=? AND aae002=?::numeric AND atj000=?
               LIMIT 1""",
            args,
            aaa030, "aae002=$aae002 aaa020=$aaa020 aaa030=$aaa030 atj000=$atj000",
            extraSingle = mapOf("ds5" to ds5, "ds6" to ds6), response = response)
    }

    /** cfc84eb3 支(省工伤转账明细 tj0f·#32 btn_tab11_print connect tdhy_cont.js:235→
     *  doTab11Print :1753·三门 para 三参)。定义 verbatim(report_define_cfc84eb3.xml):
     *  ds1 12 列 TO_CHAR 全列(规则②); ds3 标题='省工伤'||…add_months…(族B 规则⑤);
     *  ds5 非零行计数=死数据集(规则⑦)。atj000 形=可空(不传→NULL 绑→数据集零行=
     *  旧引擎缺参同形·空骨架渲染·declare 回执对照表)。 */
    private fun renderZkmxGs(aae002: String, aaa020: String, aaa030: Long, atj000: String?,
                             response: HttpServletResponse) {
        val args = listOf<Any?>(aaa030, aaa020, aae002.toBigDecimal(), atj000)
        renderZkmx(ZKMXGS_REPORT_ID, ZKMXGS_DEF, 6, 7,
            """SELECT atb930 AS "ATB930", xh AS "XH", atb931 AS "ATB931", atj0f2 AS "ATJ0F2",
               atj0f5 AS "ATJ0F5", atj0f2_b1 AS "ATJ0F2_B1", bba004_b1 AS "BBA004_B1",
               atj0f6_b1 AS "ATJ0F6_B1", atj0f5_b1 AS "ATJ0F5_B1", atj0f2_b2 AS "ATJ0F2_B2",
               atj0f5_b2 AS "ATJ0F5_B2", atj0f5_z AS "ATJ0F5_Z"
               FROM tj0f WHERE aaa030=?::numeric AND aaa020=? AND aae002=?::numeric AND atj000=?
               ORDER BY xh""",
            args,
            """SELECT sum(atj0f2) AS "ATJ0F2", sum(atj0f5) AS "ATJ0F5",
               sum(atj0f2_b1) AS "ATJ0F2_B1", sum(bba004_b1) AS "BBA004_B1",
               sum(atj0f6_b1) AS "ATJ0F6_B1", sum(atj0f5_b1) AS "ATJ0F5_B1",
               sum(atj0f2_b2) AS "ATJ0F2_B2", sum(atj0f5_b2) AS "ATJ0F5_B2",
               sum(atj0f5_z) AS "ATJ0F5_Z"
               FROM tj0f WHERE aaa030=?::numeric AND aaa020=? AND aae002=?::numeric AND atj000=?""",
            args,
            """SELECT '省工伤'||to_char(to_date(aae002::text,'YYYYMM') + interval '1 month','YYYY')
               ||'年'||to_char(to_date(aae002::text,'YYYYMM') + interval '1 month','MM')||'月转账明细'
               AS "AAE002", aae019 AS "AAE019"
               FROM tj0f WHERE aaa030=?::numeric AND aaa020=? AND aae002=?::numeric AND atj000=?
               LIMIT 1""",
            args,
            aaa030, "aae002=$aae002 aaa020=$aaa020 aaa030=$aaa030 atj000=$atj000",
            response = response)
    }

    /** e984ac68 支(tdhy 基数调整转款表 tj0f·单551 C27 M22 转译接线·renderZkmx 共用件
     *  复用=同页面同模板族 cfc84eb3 先例)。调用面锚: tdhy_cont.js doTab11Print1
     *  (:1775-1794 活态 :236 connect btn_tab11_print1·三门「请先录入业务年月」(:1779
     *  无标点)/「请选择区划名称」(:1783 无标点)/「请选择险金户头名称!」(:1787 半角!
     *  repr 直证)·tab_gongs 三域 jsid_tab_gongs_aaa030/aae002/aaa020→window.open
     *  Report-ResultAction.do?reportId=e984ac68…&aaa030&aae002&aaa020&atj000="2" 字面量
     *  (:1790 verbatim)直开无 PRC 前置)。邻键 doTab11Print(:1753 cfc84eb3 三参无 atj000)
     *  =541 已承载; 541 注「e984ac68 不搬」=当时票外记录·本票面 C27 令=搬(翻案·见常量注)。
     *  定义 verbatim(work/ddcp551/report_define_e984ac68.xml 双重反转义亲读):
     *  ds1=tj0f 12 列 verbatim(ATJ0f2/ATJ0f6/ATJ0f5 小写 f 原样→PG 列名归一) where 四参
     *      order by xh 直译(与 ZKMXGS 同形);
     *  ds2=九列 sum(TO_CHAR(col)) 无 AS(alias 即列名 ATJ0B2/BAA002/BBA002/ATB90T/BBA004/
     *      BBA005/DAA001/ATJ0B6/ATJ0B5)+order by xh 尾巴——
     *      ⭐Oracle TO_CHAR 后 sum=隐式回数(quirk)→PG sum(col) 裸数+normRow/normVal
     *      剥尾零同形(541 ZKMX 族 ds2 同形先例); 聚合+ORDER BY 非聚合列 PG=hard error
     *      →去尾巴(542 38377d9d ds2 同形先例·有意差异申报·聚合恒单行排序无语义);
     *      网格仅引四列(ATJ0B2/BBA004/ATJ0B6/ATJ0B5)其余五列无引用格照录在 SQL
     *      (定义域宽·548 ds1 同形); tj0f 九列全 numeric(psql 551 实拍)→sum 无 nullif
     *      需求(492 bp07 varchar 形不同族);
     *  ds3='省工伤'||TO_CHAR(substr(AAE002,1,4))||'年'||TO_CHAR(add_months(
     *      to_date(aae002,'YYYY-MM'),1),'MM')||'月补缴明细' AAE002,AAE019 同 where+
     *      rownum='1'(→LIMIT 1·547 GZB 02c4dbaa 裁定⑩族)+order by xh 尾(去尾巴=
     *      542 同形申报); ⭐to_date(aae002,'YYYY-MM')=旧 Oracle 非 FX 宽松形(格式标点
     *      可省='202108' 可解·202108 真键实拍)→PG 严格形 to_date(aae002::text,'YYYYMM')
     *      +interval '1 month'(541 ZkmxGs ds3 同族转译·dump 原文照录申报);
     *      ⭐标题尾='月补缴明细'(非 cfc84eb3 '月转账明细'·dump 亲拍分立锚);
     *  ds4=aa03 aaa031 where aaa030=$aaa030(首行取值=引擎数据集首行语义·68bcefbd ds2
     *      同形)=R3 户头名。AAE019=ds3 首行经办人→R8 制表人 select('ds3','AAE019')。
     *  写死标题 quirk(R1C3「市医保substr(aae002,1,4)年(substr(aae002,5,2)月医疗保险明细」
     *  括号未闭合原样)=Layout BANDS verbatim 照录非 SQL(静态字面量)。 */
    private fun renderTdhyJstk(aaa030: Long, aae002: String, aaa020: String,
                               atj000: String, response: HttpServletResponse) {
        val args = listOf<Any?>(aaa030, aae002.toBigDecimal(), aaa020, atj000)
        renderZkmx(TDHY_JSTK_REPORT_ID, TDHY_JSTK_DEF, 6, 7,
            """SELECT atb930 AS "ATB930", xh AS "XH", atb931 AS "ATB931", atj0f2 AS "ATJ0F2",
               baa002 AS "BAA002", bba002 AS "BBA002", atb90t AS "ATB90T", bba004 AS "BBA004",
               bba005 AS "BBA005", daa001 AS "DAA001", atj0f6 AS "ATJ0F6", atj0f5 AS "ATJ0F5"
               FROM tj0f WHERE aaa030=?::numeric AND aae002=?::numeric AND aaa020=? AND atj000=?
               ORDER BY xh""",
            args,
            """SELECT sum(atj0f2) AS "ATJ0B2", sum(baa002) AS "BAA002", sum(bba002) AS "BBA002",
               sum(atb90t) AS "ATB90T", sum(bba004) AS "BBA004", sum(bba005) AS "BBA005",
               sum(daa001) AS "DAA001", sum(atj0f6) AS "ATJ0B6", sum(atj0f5) AS "ATJ0B5"
               FROM tj0f WHERE aaa030=?::numeric AND aae002=?::numeric AND aaa020=? AND atj000=?""",
            args,
            """SELECT '省工伤'||to_char(to_date(aae002::text,'YYYYMM') + interval '1 month','YYYY')
               ||'年'||to_char(to_date(aae002::text,'YYYYMM') + interval '1 month','MM')
               ||'月补缴明细' AS "AAE002", aae019 AS "AAE019"
               FROM tj0f WHERE aaa030=?::numeric AND aae002=?::numeric AND aaa020=? AND atj000=?
               LIMIT 1""",
            args,
            aaa030, "aae002=$aae002 aaa020=$aaa020 aaa030=$aaa030 atj000=$atj000",
            response = response)
    }

    /** 38377d9d 支(tdce 垫付汇总表 tj0z·#35·renderZkmx 复用形 dataBand=6/sumBand=7)。
     *  调用面锚: tdce_cont.js doPrint connect :143→活态 :143-159(para=&aaa030&aae002
     *  &ttype 三参 window.open 直开· CMP 基准 m22_ce_ydfqk.html 442 数据行)。
     *  定义 verbatim(work/ddcp542/report_define_38377d9d.xml 深解码亲读):
     *  ds1 12 列 WHERE 三参 ORDER BY XH; ds2=TO_CHAR(SUM()) 六列同 WHERE+ORDER BY XH
     *  (聚合单行 ORDER BY 非聚合列 Oracle 端即非法尾巴·引擎容错执行=CMP 合计行有值
     *  实拍 9663/14698657.26/…; PG 聚合+ORDER BY 非聚合列=hard error → 去尾巴=
     *  有意差异申报·单行排序无语义); ds3 CASE 八臂标题(11/41/42 当月=substr 5,2;
     *  21/22/31/32 次月=to_date YYYYMM+interval '1 month'·541 族B 规则⑤ ZkmxGs
     *  ds3 同形先例)+ROWNUM='1'→LIMIT 1(541 同族 LIMIT+ORDER 形·多行时选行差申报:
     *  同组 aae019 恒同值 CMP 锚样证); ds4=aa03 户头名(renderZkmx 内建同形)。
     *  tj0z 列型亲读(同步库): ttype/aaa020=varchar·aae002/aaa030/数值列=numeric
     *  (aae002=202101 数字形·绑 ?::numeric)。 */
    private fun renderYdfqk(aaa030: Long, aae002: String, ttype: String,
                            response: HttpServletResponse) {
        val args = listOf<Any?>(aaa030, ttype, aae002.toBigDecimal())
        renderZkmx(YDFQK_REPORT_ID, YDFQK_DEF, 6, 7,
            """SELECT atb930 AS "ATB930", xh AS "XH", atb931 AS "ATB931",
               pnum_z AS "PNUM_Z", mnum_sum_z AS "MNUM_SUM_Z", pnum_b AS "PNUM_B",
               mnum_sum_b AS "MNUM_SUM_B", mnum_sum AS "MNUM_SUM", dfmoney AS "DFMONEY",
               zzz019 AS "ZZZ019", dfmsg AS "DFMSG", dftime AS "DFTIME"
               FROM tj0z t WHERE t.aaa030=?::numeric AND t.ttype=? AND t.aae002=?::numeric
               ORDER BY xh""",
            args,
            """SELECT sum(pnum_z) AS "PNUM_Z", sum(mnum_sum_z) AS "MNUM_SUM_Z",
               sum(pnum_b) AS "PNUM_B", sum(mnum_sum_b) AS "MNUM_SUM_B",
               sum(mnum_sum) AS "MNUM_SUM", sum(dfmoney) AS "DFMONEY"
               FROM tj0z t WHERE t.aaa030=?::numeric AND t.ttype=? AND t.aae002=?::numeric""",
            args,
            """SELECT CASE WHEN ttype='11' THEN '社保'||substr(aae002::text,1,4)||'年'||
                 substr(aae002::text,5,2)||'月转账明细'
               WHEN ttype='21' THEN '省医保'||substr(aae002::text,1,4)||'年'||
                 to_char(to_date(aae002::text,'YYYYMM')+interval '1 month','MM')||'月转账明细'
               WHEN ttype='22' THEN '市医保'||substr(aae002::text,1,4)||'年'||
                 to_char(to_date(aae002::text,'YYYYMM')+interval '1 month','MM')||'月转账明细'
               WHEN ttype='31' THEN '省工伤'||substr(aae002::text,1,4)||'年'||
                 to_char(to_date(aae002::text,'YYYYMM')+interval '1 month','MM')||'月转账明细'
               WHEN ttype='32' THEN '市工伤'||substr(aae002::text,1,4)||'年'||
                 to_char(to_date(aae002::text,'YYYYMM')+interval '1 month','MM')||'月转账明细'
               WHEN ttype='41' THEN '省公积金'||substr(aae002::text,1,4)||'年'||
                 substr(aae002::text,5,2)||'月转账明细'
               WHEN ttype='42' THEN '市公积金'||substr(aae002::text,1,4)||'年'||
                 substr(aae002::text,5,2)||'月转账明细'
               ELSE NULL END AS "AAE002", aae019 AS "AAE019"
               FROM tj0z t WHERE t.aaa030=?::numeric AND t.ttype=? AND t.aae002=?::numeric
               ORDER BY xh LIMIT 1""",
            args,
            aaa030, "aae002=$aae002 ttype=$ttype aaa030=$aaa030", response = response)
    }

    /** 89d166e1 支(tdbo 打印解除证明书·C16·TddxPrint2 单行表多扩展带形)。调用面锚:
     *  tdbo_cont.js jsid_print connect :35→doPrint :285-303(行选门「请选择要打印的
     *  记录!」全角叹号+para='&zzid= '+zzid 旧 JS 打字空格 quirk——引擎 getParameter
     *  trim 容忍=CMP 基准渲染实证; 新前端不复刻空格·dispatch 收 String trim 归真)。
     *  定义 verbatim(report_define_89d166e1.xml 深解码亲读): ds1 13 列 v_tc90_zz
     *  WHERE zzid=$zzid; F.F_GET_AAA103('AAC004',AAC004)/('ATC90K',ATC90K)→aa10
     *  内联标量子查询(WorkbenchController:1331 同形先例); TO_CHAR(ATC90I,'yyyy')||'年'
     *  ||…||'日' ATC90I_DATE 翻写 verbatim; ds2(BAE036 年+ATC90I 月混拼)=死数据集
     *  (布局零格引用·541 规则⑦不执行申报); 全角逗号三处(AAC004，/ATC90I_DATE，/
     *  BAE036，)=SQL 文本 quirk 不影响列名(引擎按 Field 取列)·PG 直写半角申报。
     *  扩展带 2,3,4,5,6,7,14,15 全挂 ds1 单行; C1 隐列(gate "!")。 */
    private fun renderJcld(zzid: Long, response: HttpServletResponse) {
        val t0 = System.currentTimeMillis()
        val ds1 = normRow(jdbcTemplate.queryForList(
            """SELECT aac002 AS "AAC002", aac003 AS "AAC003",
               (SELECT aaa103 FROM aa10 WHERE aaa100='AAC004' AND aaa102=aac004) AS "AAC004",
               atc90c AS "ATC90C", atc90b AS "ATC90B", atc908 AS "ATC908",
               (SELECT aaa103 FROM aa10 WHERE aaa100='ATC90K' AND aaa102=atc90k) AS "ATC90K",
               to_char(atc90i,'yyyy')||'年'||to_char(atc90i,'mm')||'月'||to_char(atc90i,'dd')||'日'
                 AS "ATC90I_DATE",
               atc90o AS "ATC90O", bae019 AS "BAE019",
               to_char(bae036,'yyyy')||'年'||to_char(bae036,'mm')||'月'||to_char(bae036,'dd')||'日'
                 AS "BAE036",
               atc900 AS "ATC900", zzid AS "ZZID"
               FROM v_tc90_zz WHERE zzid=?::numeric LIMIT 1""", zzid).firstOrNull())
        val vis = ReportPilotJcldLayout.COLS.associate { c -> c.idx to (c.gate == null) }
        val single = mapOf("ds1" to ds1)
        val rows = if (ds1 == null) emptyList() else listOf(ds1)
        val html = renderGrid(JCLD_DEF, vis, single,
            mapOf(2 to rows, 3 to rows, 4 to rows, 5 to rows, 6 to rows, 7 to rows,
                14 to rows, 15 to rows))
        val ms = System.currentTimeMillis() - t0
        audit.log(null, "report:pilot-static", "reportId=89d166e1 zzid=$zzid",
            mapOf("rows" to rows.size, "ms" to ms))
        response.contentType = "text/html;charset=UTF-8"
        response.outputStream.use { it.write(html.toByteArray(Charsets.UTF_8)) }
    }

    /** 2ce3db7c 支(tdbo 打印生活补助申领表·C17 doPrintSHBZ·两级户籍门在 JS 层
     *  「非农村户籍无法打印!」/「不享受失业金无法打印!」半角叹号·真过门样(五码外
     *  AND atc90l='1')备份库 0 行=页面级不可达支申报)。定义 verbatim: ds1 17 列
     *  tc90 WHERE atc900=$atc900(decode(aac004,'1','男','女')→CASE WHEN·
     *  F_GET_AAA103 AAC009/AAC011→内联·TO_CHAR(atc90i,'YYYYMM') aaa202 verbatim);
     *  ds2=v_ab01_aa03 联查 aaa031。C1 列可见+七锚格格级 hidden(布局 KDoc);
     *  表达式混合大小写→ExprEval 大写化比对归真(CMP 基准张伟样有值实拍)。 */
    private fun renderShbz(atc900: Long, response: HttpServletResponse) {
        val t0 = System.currentTimeMillis()
        val ds1 = normRow(jdbcTemplate.queryForList(
            """SELECT aac002 AS "AAC002", aac003 AS "AAC003",
               CASE WHEN aac004='1' THEN '男' ELSE '女' END AS "AAC004",
               (SELECT aaa103 FROM aa10 WHERE aaa100='AAC009' AND aaa102=aac009) AS "AAC009",
               (SELECT aaa103 FROM aa10 WHERE aaa100='AAC011' AND aaa102=aac011) AS "AAC011",
               aae005 AS "AAE005", bab305 AS "BAB305", aae006 AS "AAE006",
               aaa201 AS "AAA201", to_char(atc90i,'YYYYMM') AS "AAA202", atc90i AS "ATC90I",
               aab004 AS "AAB004", to_char(atc90i,'YYYY') AS "ATC90I_1",
               to_char(atc90i,'MM') AS "ATC90I_2", to_char(atc90i,'DD') AS "ATC90I_3",
               atc900 AS "ATC900"
               FROM tc90 WHERE atc900=?::numeric LIMIT 1""", atc900).firstOrNull())
        val ds2 = normRow(jdbcTemplate.queryForList(
            """SELECT aaa031 AS "AAA031", atc900 AS "ATC900"
               FROM v_ab01_aa03, tc90
               WHERE tc90.aab001=v_ab01_aa03.aab001 AND tc90.atc900=?::numeric LIMIT 1""",
            atc900).firstOrNull())
        val vis = ReportPilotShbzLayout.COLS.associate { c -> c.idx to (c.gate == null) }
        val single = mapOf("ds1" to ds1, "ds2" to ds2)
        val rows1 = if (ds1 == null) emptyList() else listOf(ds1)
        val rows2 = if (ds2 == null) emptyList() else listOf(ds2)
        val html = renderGrid(SHBZ_DEF, vis, single,
            mapOf(3 to rows1, 4 to rows1, 5 to rows1, 6 to rows1, 16 to rows1,
                18 to rows1, 20 to rows2))
        val ms = System.currentTimeMillis() - t0
        audit.log(null, "report:pilot-static", "reportId=2ce3db7c atc900=$atc900",
            mapOf("rows" to rows1.size, "ms" to ms))
        response.contentType = "text/html;charset=UTF-8"
        response.outputStream.use { it.write(html.toByteArray(Charsets.UTF_8)) }
    }

    /** 9e445be4 支(tdbo 打印失业登记证明书·C18 doPrintSY 零门恒首行)。定义 verbatim:
     *  ds1 3 列 tc90 单行; ds2=substr(aaa202,0,4)/(5,6) 拆分(Oracle 0 起始≡1→PG 1 起
     *  ·aaa202 numeric→::text 277 课); ds3=trunc(COUNT(DISTINCT ATC932)/12) num+
     *  mod(...,12) num2(→整数除截断/% ·正数 trunc≡截断同形)+$atc900 as atc900 锚列
     *  (全角逗号 quirk 申报·PG 直写半角); ds4..ds13 十解除原因 decode(atc90k,'码',
     *  '√','□')→CASE WHEN(码位映射: ds4='03'/ds5='01'/ds6='08'/ds7='12'/ds8='11'/
     *  ds9='07'/ds10='10'/ds11='04'/ds12='02'/ds13='13')。扩展带 3/4/5/8-14/16-18
     *  各挂 ds1..ds13 单行; R3/R4/R5 L2 锚格格级 hidden; R19 L7 死锚不编码(申报)。 */
    private fun renderSydj(atc900: Long, response: HttpServletResponse) {
        val t0 = System.currentTimeMillis()
        val ds1 = normRow(jdbcTemplate.queryForList(
            """SELECT aac002 AS "AAC002", aac003 AS "AAC003", atc900 AS "ATC900"
               FROM tc90 WHERE atc900=?::numeric LIMIT 1""", atc900).firstOrNull())
        val ds2 = normRow(jdbcTemplate.queryForList(
            """SELECT substring(aaa202::text,1,4) AS "AAA202_1",
               substring(aaa202::text,5,6) AS "AAA202_2", atc900 AS "ATC900"
               FROM tc90 WHERE atc900=?::numeric LIMIT 1""", atc900).firstOrNull())
        val ds3 = normRow(jdbcTemplate.queryForList(
            """SELECT count(DISTINCT atc932)/12 AS "NUM", count(DISTINCT atc932)%12 AS "NUM2",
               ?::numeric AS "ATC900"
               FROM ac10 WHERE baa003>0 AND aac104='1' AND atc9t4='3'
                 AND aac001=(SELECT aac001 FROM tc90 WHERE atc900=?::numeric)
                 AND aab001=(SELECT aab001 FROM tc90 WHERE atc900=?::numeric)""",
            atc900, atc900, atc900).firstOrNull())
        // 十解除原因码位 verbatim 映射(ds4..ds13 顺序)
        val kCodes = listOf("03", "01", "08", "12", "11", "07", "10", "04", "02", "13")
        val dsX = kCodes.map { code -> normRow(jdbcTemplate.queryForList(
            """SELECT CASE WHEN atc90k=? THEN '√' ELSE '□' END AS "ATC90K"
               FROM tc90 WHERE atc900=?::numeric LIMIT 1""", code, atc900).firstOrNull()) }
        val vis = ReportPilotSydjLayout.COLS.associate { c -> c.idx to (c.gate == null) }
        val single = mapOf("ds1" to ds1, "ds2" to ds2, "ds3" to ds3,
            "ds4" to dsX[0], "ds5" to dsX[1], "ds6" to dsX[2], "ds7" to dsX[3],
            "ds8" to dsX[4], "ds9" to dsX[5], "ds10" to dsX[6], "ds11" to dsX[7],
            "ds12" to dsX[8], "ds13" to dsX[9])
        val html = renderGrid(SYDJ_DEF, vis, single,
            mapOf(3 to if (ds1.isEmpty()) emptyList() else listOf(ds1),
                4 to if (ds2 == null) emptyList() else listOf(ds2),
                5 to if (ds3 == null) emptyList() else listOf(ds3),
                8 to if (dsX[0] == null) emptyList() else listOf(dsX[0]),
                9 to if (dsX[1] == null) emptyList() else listOf(dsX[1]),
                10 to if (dsX[2] == null) emptyList() else listOf(dsX[2]),
                11 to if (dsX[3] == null) emptyList() else listOf(dsX[3]),
                12 to if (dsX[4] == null) emptyList() else listOf(dsX[4]),
                13 to if (dsX[5] == null) emptyList() else listOf(dsX[5]),
                14 to if (dsX[6] == null) emptyList() else listOf(dsX[6]),
                16 to if (dsX[7] == null) emptyList() else listOf(dsX[7]),
                17 to if (dsX[8] == null) emptyList() else listOf(dsX[8]),
                18 to if (dsX[9] == null) emptyList() else listOf(dsX[9])))
        val ms = System.currentTimeMillis() - t0
        audit.log(null, "report:pilot-static", "reportId=9e445be4 atc900=$atc900",
            mapOf("rows" to ds1.size, "ms" to ms))
        response.contentType = "text/html;charset=UTF-8"
        response.outputStream.use { it.write(html.toByteArray(Charsets.UTF_8)) }
    }

    private fun reportPilotStaticBde(atb930: Long, atc931: String, atc937: String,
                                     atc932: String, aae002: String?, response: HttpServletResponse) {
        val t0 = System.currentTimeMillis()
        // ── 十数据集 PG 翻译(旧 SQL 逐条出处=dataset_sqls.txt; 格表达式引用普查定名) ──
        // ds2 表头: substr(AAE001,0,4) Oracle 0 起始≡1 → PG 1 起始(quirk 声明); rownum<2 → LIMIT 1;
        // aae001 Oracle VARCHAR2 vs PG numeric → ::text 显式转(277 课类型化列同族)
        val ds2 = normRow(jdbcTemplate.queryForList(
            """SELECT atb930 AS "ATB930", atb931 AS "ATB931", atc931 AS "ATC931",
               aab004 AS "AAB004", aae002 AS "AAE002",
               substr(aae001::text,1,4)||'年'||substr(aae001::text,5,6)||'月' AS "AAE001",
               to_char(current_date,'yyyy-mm-dd') AS "SJ"
               FROM tc93 WHERE atb930=? AND atc931=?::numeric AND atc937=?
                 AND atc932=?::numeric AND atb931 IS NOT NULL LIMIT 1""",
            atb930, atc931.toBigDecimal(), atc937, atc932.toBigDecimal()
        ).firstOrNull())
        // ds3 可见性计数: 列门(ColGroup Decode)∪ 格直接引用; 绑定正确形 ATC932=$ATC932
        val ds3Cols = (ReportPilotLayout.COLS.mapNotNull { it.gate }.filter { it != "!" } +
                cellRefs("ds3").toList()).distinct()
        val ds3Sel = ds3Cols.joinToString(", ") {
            "sum(case when ${it.lowercase()} <> 0 then 1 else 0 end) AS \"$it\""
        }
        val ds3 = normRow(jdbcTemplate.queryForList(
            "SELECT $ds3Sel FROM tc93 WHERE atc931=?::numeric AND atb930=? AND atc932=?::numeric AND atc937=?",
            atc931.toBigDecimal(), atb930, atc932.toBigDecimal(), atc937
        ).firstOrNull())
        // ds1 主网格: 定义 quirk verbatim — WHERE ATC932 = $ATC931(绑参异态, 忠实保留);
        // RM=TO_CHAR(rownum): Oracle rownum=排序前取号, PG row_number() OVER (ORDER BY
        // atc900)=排序后编号(多人单元序号列可观察分歧, 声明见回执对照表)
        val ds1Cols = (cellRefs("ds1") - "RM" - "SJ").map { it.lowercase() }.sorted().joinToString(", ")
        val ds1 = jdbcTemplate.queryForList(
            """SELECT row_number() OVER (ORDER BY atc900) AS rm, $ds1Cols
               FROM tc93 WHERE atc931=?::numeric AND atb930=? AND atc932=?::numeric AND atc937=?
               ORDER BY atc900""",
            atc931.toBigDecimal(), atb930, atc931.toBigDecimal(), atc937
        ).map { normRow(it) }
        // ds9 合计(SUM 全列, 绑定正确形; TO_CHAR(SUM(x)) Oracle 剥尾零 → normVal 同形)
        val ds9Sel = cellRefs("ds9").map { it.lowercase() }.distinct()
            .joinToString(", ") { "sum($it) AS \"${it.uppercase()}\"" }
        val ds9 = normRow(jdbcTemplate.queryForList(
            "SELECT $ds9Sel FROM tc93 WHERE atc931=?::numeric AND atb930=? AND atc932=?::numeric AND atc937=?",
            atc931.toBigDecimal(), atb930, atc932.toBigDecimal(), atc937
        ).firstOrNull())
        // ds8 TB96(定义 quirk verbatim — WHERE AAE002 = $ATC931); _1 别名=TO_CHAR(T.ATB96x) 原样
        val ds8 = normRow(jdbcTemplate.queryForList(
            """SELECT atb964 AS "ATB964_1", atb961 AS "ATB961_1"
               FROM tb96 WHERE aae002=?::numeric AND atc937=? AND atb930=?""",
            atc931.toBigDecimal(), atc937, atb930
        ).firstOrNull())
        // ds6 备注: WM_CONCAT(AAE013) → string_agg(',')(分隔符同 Oracle; 序=聚合输入序, 声明)
        val ds6 = normRow(jdbcTemplate.queryForList(
            """SELECT string_agg(aae013, ',') AS "BZ" FROM tc93_bz WHERE atb930=?""", atb930
        ).firstOrNull())
        // ds10 经办人: rownum='1' → LIMIT 1(无 ORDER BY, 两端同为任意行, 声明)
        val ds10 = normRow(jdbcTemplate.queryForList(
            """SELECT aae219 AS "AAE219", aae019 AS "AAE019" FROM tc93
               WHERE atb930=? AND atc931=?::numeric AND atc932=?::numeric AND atc937=?
               LIMIT 1""",
            atb930, atc931.toBigDecimal(), atc932.toBigDecimal(), atc937
        ).firstOrNull())
        // ds5 费率名(标题用): Oracle 逗号连接+WHERE → JOIN ON; 引擎取值=数据集首行 → LIMIT 1
        val ds5 = normRow(jdbcTemplate.queryForList(
            """SELECT a.aaa103 AS "AAA103" FROM aa10 a JOIN tb93 b ON a.aaa102 = b.atb90ae
               WHERE a.aaa100='ATB90AE' AND b.atb930=? LIMIT 1""",
            atb930
        ).firstOrNull())
        // ds4(AA04 type='1')/ds7(AA04 type='2') 定义内零格引用 = 未挂格不渲染(忠实, 考据见回执);
        // 其 SQL 绑定参数($ATB930/$AAE002)与本路由 aae002 参数消解面在此如实声明(未执行)

        // ── 可见性模型: 列门(Decode: '0'→隐, 其余含 NULL→显) + 行门(仅 Top8/9, ds8) ──
        val vis = ReportPilotLayout.COLS.associate { c ->
            c.idx to when {
                c.gate == null -> true
                c.gate == "!" -> false
                else -> (ds3[c.gate] ?: "null").let { it != "0" }
            }
        }

        // single = 静态带取数源(各数据集首行); ds1 首行入册兜底静态带 ds1 引用
        val single = mapOf(
            "ds1" to ds1.firstOrNull(),
            "ds2" to ds2, "ds3" to ds3, "ds5" to ds5, "ds6" to ds6,
            "ds8" to ds8, "ds9" to ds9, "ds10" to ds10,
        )
        val html = renderGrid(BDEB_DEF, vis, single, mapOf(6 to ds1))
        val ms = System.currentTimeMillis() - t0
        audit.log(null, "report:pilot-static", "atb930=$atb930 atc931=$atc931 atc937=$atc937",
            mapOf("rows" to ds1.size, "ms" to ms))
        response.contentType = "text/html;charset=UTF-8"
        response.outputStream.use { it.write(html.toByteArray(Charsets.UTF_8)) }
    }

    /** Oracle TO_CHAR(NUMBER) 剥尾零同形('0.00'→'0'); null 通道保留 */
    private fun normRow(r: Map<String, Any?>?): Map<String, String?> =
        r?.mapKeys { (k, _) -> k.uppercase() }?.mapValues { (_, v) -> normVal(v) } ?: emptyMap()

    private fun normVal(v: Any?): String? = when (v) {
        null -> null
        is BigDecimal -> v.stripTrailingZeros().toPlainString()
        else -> v.toString()
    }

    // ---- 表达式求值(定义内全部形制: select/get·Concat·'字面量'·+ 串接) ----
    // 行上下文带(扩展带)内: get 解析当前行(select 同行为, 定义两形混用=行 603-607 实文);
    // 静态带: 解析数据集首行(=填报时间 get('ds2','SJ') 行 276 实文同形)
    private class ExprEval(val s: String,
                           val single: Map<String, Map<String, String?>?>,
                           val rowCtx: Map<String, String?>?,
                           val seq: Int = 0) {
        var i = 0
        fun eval(): String {
            var acc = term()
            while (i < s.length && s[i] == '+') { i++; acc += term() }
            return acc
        }
        private fun term(): String = when {
            // 291: Concat N 参化(0d265e32 Row4 c2 四参实文; 两参路径行为与原实现逐位同)
            s.startsWith("Concat(", i) -> {
                i += 7                       // 越过 "Concat("
                val sb = StringBuilder()
                while (true) {
                    sb.append(term()); skip()
                    if (i < s.length && s[i] == ',') { i++; skip(); continue }
                    break
                }
                expect(')'); sb.toString()
            }
            s.startsWith("select(", i) || s.startsWith("get(", i) -> {
                val isGet = s[i] == 'g'
                i += (if (isGet) "get(" else "select(").length
                skip(); expect('\''); val ds = readUntil('\''); expect('\''); skip()
                expect(','); skip(); expect('\''); val col = readUntil('\''); expect('\''); skip()
                expect(')')
                val row = if (isGet) rowCtx else null   // get: 优先当前行; select: 数据集源
                // ⭐492 null 泄漏修正(fixture T6.2 实锤): 键在值 null ≠ 键缺——get 行内
                // null 单元格须空串臂, 不得落 single 首行(旧 elvis 形把键存在值 null 同键缺
                // 混同, 泄漏 ds1[0] 值·Z2 abp005=NULL 渲染出 Z1 '2.50' 课); containsKey
                // 分流后四支 CMP 零漂移(生产域 band 取数列零 null·788/02c4 全行多重集复验,
                // 修正前手烟 CMP 已绿=无 null 展开行)。
                // ⭐542 CMP 基准归真(2ce3db7c 实拍: get aac003→张伟/get aac009→农业户口
                // 全有值): 引擎列名匹配大小写不敏感——normRow 键全大写化, 引用列名须同
                // 大写化比对(既有 11 支引用全大写=行为零变; 小写引用从恒空归真命中)。
                // ds 名不在 normRow 键域(single 手写小写键)·照布局原样。
                val upcol = col.uppercase()
                when {
                    row != null && row.containsKey(upcol) -> row[upcol] ?: ""
                    else -> single[ds]?.get(upcol) ?: ""
                }
            }
            // 289 新形制两枚(efe54027 定义在册·bdeb761c 零引用=零漂移):
            s.regionMatches(i, "SeqNum()", 0, "SeqNum()".length, ignoreCase = true) -> {
                i += "SeqNum()".length; seq.toString() }
                // 扩展带内行序号 1..N(引擎 Extend 实例序·旧 ds2 无 ORDER BY=物理任意序族声明);
                // 492 起 ignoreCase(788f40a5 定义在册小写 seqNum() verbatim)
            s.startsWith("ToString(", i) -> {
                i += "ToString(".length; skip()
                check(s.startsWith("now()", i)) { "ToString 支持形制=now()@$i: ${s.take(40)}" }
                i += "now()".length; skip(); expect(','); skip()
                expect('\''); val fmt = readUntil('\''); expect('\''); skip(); expect(')')
                DateTimeFormatter.ofPattern(fmt).format(LocalDate.now())
            }   // 渲染时点服务端日期(与 bdeb ds2 SJ=to_char(current_date) 同族·同日拍取等值)
            // 492 新形制第三枚(02c4dbaa 标题 $y/$m 参数引用 verbatim·bdeb 族零引用=零漂移):
            // $name → single["params"] 伪行(renderGzbSyb 以 URL y/m 参注入); 无 params 键
            // 或名缺 → ""(引擎缺参空串同形)
            s[i] == '$' -> {
                i++
                val name = StringBuilder()
                while (i < s.length && (s[i].isLetterOrDigit() || s[i] == '_')) {
                    name.append(s[i]); i++
                }
                single["params"]?.get(name.toString()) ?: ""
            }
            s[i] == '\'' -> { i++; val v = readUntil('\''); i++; v }   // 消费闭引号
            else -> throw IllegalArgumentException("未知表达式形制@$i: ${s.take(60)}")
        }
        private fun skip() { while (i < s.length && s[i].isWhitespace()) i++ }
        private fun expect(c: Char) { check(i < s.length && s[i] == c) { "表达式语法错@$i: $s" }; i++ }
        private fun readUntil(c: Char): String {
            val b = StringBuilder()
            while (i < s.length && s[i] != c) { b.append(s[i]); i++ }
            return b.toString()
        }
    }

    private fun evalCell(expr: String, single: Map<String, Map<String, String?>?>,
                         rowCtx: Map<String, String?>?, seq: Int = 0): String =
        if (expr.startsWith("=")) ExprEval(expr.substring(1), single, rowCtx, seq).eval() else expr

    private fun fmtNum(raw: String, pattern: String): String {
        if (raw.isEmpty()) return ""
        val bd = raw.toBigDecimalOrNull() ?: return raw
        return if (pattern == "0") bd.setScale(0, RoundingMode.HALF_UP).toPlainString()
        else bd.setScale(2, RoundingMode.HALF_UP).toPlainString()   // "0.00" 形
    }

    // ---- 样式类: 五元组首现去重(引擎同形), CSS 同形再生 ----
    private data class StyleKey(val fs: Int, val bold: Boolean, val ha: String,
                                val va: String, val borders: String)

    private fun styleKeyOf(c: ReportPilotLayout.CellDef): StyleKey = StyleKey(
        fs = c.fs?.toIntOrNull() ?: 9,
        bold = c.bold == "1",
        ha = when (c.ha) { "1" -> "center"; "2" -> "right"; else -> "left" },
        va = if (c.va == "1") "center" else "top",
        borders = c.borders,   // TLRB 四位 0/1('1'=on)
    )

    private fun cssOf(idx: Int, k: StyleKey): String {
        val b = StringBuilder(".u_r0$idx{padding:0;background-color:rgb(255,255,255);color:rgb(0,0,0);font-size:${k.fs}pt;font-family:宋体;")
        if (k.bold) b.append("font-weight:bold;")
        b.append("text-align:${k.ha};vertical-align:${k.va};text-decoration:none;word-break:normal;;word-wrap:break-word;overflow:hidden;")
        // borders 位序 TLRB; CSS 发射序 left,top,right,bottom(引擎同形)
        val on = { p: Int -> k.borders.getOrNull(p) == '1' }
        if (on(1)) b.append("border-left:1pt solid rgb(0,0,0);")
        if (on(0)) b.append("border-top:1pt solid rgb(0,0,0);")
        if (on(2)) b.append("border-right:1pt solid rgb(0,0,0);")
        if (on(3)) b.append("border-bottom:1pt solid rgb(0,0,0);")
        b.append("}")
        return b.toString()
    }

    // ---- 网格定义束(289 引擎参数化: 四定义共用渲染管线·异构要素声明面) ----
    // 291 批: expandBand:Int? → expandBands 由调用方数据传入(renderGrid 第 4 参·键=带号)。
    // ⭐293 批: 291 引入的 spaceNbsp 支级开关退役——T2 源级定谳(HtmlExporter
    // escapePreserveSpace·makeTD 主干无条件调用)证明引擎转义恒在、无支级开关,
    // esc 已按引擎规则恒转义(见 renderGrid), 开关参数失去语义即删除(GridDef 八要素)。
    private class GridDef(val title: String,
                          val cols: List<ReportPilotLayout.ColDef>,
                          val bands: Map<Int, List<ReportPilotLayout.CellDef>>,
                          val heights: Map<Int, String>,
                          val gates: Map<Int, String>,   // 行带→门取值列(取数=gateDs 首行)
                          val gateDs: String?,           // 行门数据集名(efe/10f/xy 无行门=null)
                          val expandEmpty: Boolean)      // 扩展带空数据形: false=照渲染一次(bdeb
                                                         // 285 旧形·产物基准形)/true=整带不渲染
                                                         // (引擎 Extend 0 实例语义·efe/10f/xy 声明)

    private val BDEB_DEF = GridDef(
        "Report Pilot 285 (M22 静态复刻样例·bdeb761c)",
        ReportPilotLayout.COLS, ReportPilotLayout.BANDS, ReportPilotLayout.ROW_HEIGHTS,
        ReportPilotLayout.ROW_GATES, "ds8", false)

    private val EFE_DEF = GridDef(
        "Report Pilot 289 (M22 静态复刻·efe54027 员工经济补偿金清单)",
        ReportPilotEfeLayout.COLS, ReportPilotEfeLayout.BANDS, ReportPilotEfeLayout.ROW_HEIGHTS,
        emptyMap(), null, true)

    private val TDDX_PRINT_DEF = GridDef(
        "Report Pilot 291 (M22 静态复刻·10fdedb7 经济补偿金支付表)",
        ReportPilotTddxPrintLayout.COLS, ReportPilotTddxPrintLayout.BANDS,
        ReportPilotTddxPrintLayout.ROW_HEIGHTS, emptyMap(), null, true)

    private val TDDX_PRINT2_DEF = GridDef(
        "Report Pilot 291 (M22 静态复刻·0d265e32 终止劳动合同协议书)",
        ReportPilotXieyiLayout.COLS, ReportPilotXieyiLayout.BANDS,
        ReportPilotXieyiLayout.ROW_HEIGHTS, emptyMap(), null, true)

    private val YB_XZRY_DEF = GridDef(
        "Report Pilot 492 (M22 静态复刻·788f40a5 市医保减员表格)",
        ReportPilotYbXzryLayout.COLS, ReportPilotYbXzryLayout.BANDS,
        ReportPilotYbXzryLayout.ROW_HEIGHTS, emptyMap(), null, true)

    private val TDCA_ZYSB_DEF = GridDef(
        "Report Pilot 547 (M22 静态复刻·d5506e60 tdca 增员申报表)",
        ReportPilotTdcaLayout.COLS, ReportPilotTdcaLayout.BANDS,
        ReportPilotTdcaLayout.ROW_HEIGHTS, emptyMap(), null, true)

    private val TDCB_JYSB_DEF = GridDef(
        "Report Pilot 548 (M22 静态复刻·c1bd90e4 tdcb 减员申报表)",
        ReportPilotTdcbLayout.COLS, ReportPilotTdcbLayout.BANDS,
        ReportPilotTdcbLayout.ROW_HEIGHTS, emptyMap(), null, true)

    private val GZB_SYB_DEF = GridDef(
        "Report Pilot 492 (M22 静态复刻·02c4dbaa 省医保工资表打印版)",
        ReportPilotGzbSybLayout.COLS, ReportPilotGzbSybLayout.BANDS,
        ReportPilotGzbSybLayout.ROW_HEIGHTS, emptyMap(), null, true)

    private val BJS_DEF = GridDef(
        "Report Pilot 540 (M22 静态复刻·68bcefbd 情况说明)",
        ReportPilotBjsmLayout.COLS, ReportPilotBjsmLayout.BANDS,
        ReportPilotBjsmLayout.ROW_HEIGHTS, emptyMap(), null, true)

    // 541 六转款明细(数据行带+合计行带双扩展·扩展带号: 6a11ded6/64fbe1a4/a96e2fdd/
    // cfc84eb3=6/7·da5702c7/712a72fd=5/6 — layout_kt_*.txt 带内容核对在案)
    private val ZKMXSHEB_DEF = GridDef(
        "Report Pilot 541 (M22 静态复刻·6a11ded6 社保转款明细)",
        ReportPilotZkmxShebLayout.COLS, ReportPilotZkmxShebLayout.BANDS,
        ReportPilotZkmxShebLayout.ROW_HEIGHTS, emptyMap(), null, true)

    private val ZKMXSHENGYIB_DEF = GridDef(
        "Report Pilot 541 (M22 静态复刻·64fbe1a4 省医保转账明细)",
        ReportPilotZkmxShengyibLayout.COLS, ReportPilotZkmxShengyibLayout.BANDS,
        ReportPilotZkmxShengyibLayout.ROW_HEIGHTS, emptyMap(), null, true)

    private val ZKMXSHIYIB_DEF = GridDef(
        "Report Pilot 541 (M22 静态复刻·a96e2fdd 市医保明细)",
        ReportPilotZkmxShiyibLayout.COLS, ReportPilotZkmxShiyibLayout.BANDS,
        ReportPilotZkmxShiyibLayout.ROW_HEIGHTS, emptyMap(), null, true)

    private val ZKMXSGJJ_DEF = GridDef(
        "Report Pilot 541 (M22 静态复刻·da5702c7 省公积金转款明细)",
        ReportPilotZkmxSgjjLayout.COLS, ReportPilotZkmxSgjjLayout.BANDS,
        ReportPilotZkmxSgjjLayout.ROW_HEIGHTS, emptyMap(), null, true)

    private val ZKMXXGJJ_DEF = GridDef(
        "Report Pilot 541 (M22 静态复刻·712a72fd 市公积金转款明细)",
        ReportPilotZkmxXgjjLayout.COLS, ReportPilotZkmxXgjjLayout.BANDS,
        ReportPilotZkmxXgjjLayout.ROW_HEIGHTS, emptyMap(), null, true)

    private val ZKMXGS_DEF = GridDef(
        "Report Pilot 541 (M22 静态复刻·cfc84eb3 省工伤转账明细)",
        ReportPilotZkmxGsLayout.COLS, ReportPilotZkmxGsLayout.BANDS,
        ReportPilotZkmxGsLayout.ROW_HEIGHTS, emptyMap(), null, true)

    // 单551 C27 e984ac68(数据行带 6+合计行带 7 双扩展·ZKMXGS 同族形·底稿逐格机械直译)
    private val TDHY_JSTK_DEF = GridDef(
        "Report Pilot 551 (M22 静态复刻·e984ac68 tdhy 基数调整转款表)",
        ReportPilotTdhyLayout.COLS, ReportPilotTdhyLayout.BANDS,
        ReportPilotTdhyLayout.ROW_HEIGHTS, emptyMap(), null, true)

    // 542 四件(#35 垫付汇总表双扩展带 6/7+C16/C17/C18 单行表多扩展带·TddxPrint2 形)
    private val YDFQK_DEF = GridDef(
        "Report Pilot 542 (M22 静态复刻·38377d9d 垫付汇总表)",
        ReportPilotYdfqkLayout.COLS, ReportPilotYdfqkLayout.BANDS,
        ReportPilotYdfqkLayout.ROW_HEIGHTS, emptyMap(), null, true)

    private val JCLD_DEF = GridDef(
        "Report Pilot 542 (M22 静态复刻·89d166e1 解除劳动合同证明书)",
        ReportPilotJcldLayout.COLS, ReportPilotJcldLayout.BANDS,
        ReportPilotJcldLayout.ROW_HEIGHTS, emptyMap(), null, true)

    private val SHBZ_DEF = GridDef(
        "Report Pilot 542 (M22 静态复刻·2ce3db7c 生活补助申领表)",
        ReportPilotShbzLayout.COLS, ReportPilotShbzLayout.BANDS,
        ReportPilotShbzLayout.ROW_HEIGHTS, emptyMap(), null, true)

    private val SYDJ_DEF = GridDef(
        "Report Pilot 542 (M22 静态复刻·9e445be4 失业登记证明书)",
        ReportPilotSydjLayout.COLS, ReportPilotSydjLayout.BANDS,
        ReportPilotSydjLayout.ROW_HEIGHTS, emptyMap(), null, true)

    // ---- 网格渲染: 可见列 + 定义跨距(隐藏列收缩) + rowspan 占位 ----
    // 289 参数化面: 列数/带数/行门/扩展带改由 GridDef 驱动; bdeb761c 全参数原值传入
    // (287 CMP 门=接线后复拍产物与 285 基准逐字节等·重构后复跑 cmp_wired_recheck 复证)。
    private fun renderGrid(def: GridDef,
                           vis: Map<Int, Boolean>,
                           single: Map<String, Map<String, String?>?>,
                           expandBands: Map<Int, List<Map<String, String?>>>): String {
        val styleIdx = HashMap<StyleKey, Int>()
        val cssList = ArrayList<String>()
        fun classOf(c: ReportPilotLayout.CellDef): String {
            val k = styleKeyOf(c)
            val existing = styleIdx[k]
            if (existing != null) return "u_r0$existing"
            val id = styleIdx.size + 1
            styleIdx[k] = id
            cssList.add(cssOf(id, k))
            return "u_r0$id"
        }
        // 293 T2 源级定谳(unieap-report.jar HtmlExporter.escapePreserveSpace·逐字符
        // lookupswitch 5 分支, 盘档 work/ddcp293/HtmlExporter.jasm:3629): 空格0x20/TAB
        // 0x09/CR 0x0D→&nbsp;·LF 0x0A→<br/>·'&'→&amp;·其余原样(< > 不转义)——引擎转义
        // 无支级开关(makeTD 主干无条件调用)。291 曾按 artifact 反推"& < > 全转+支级开关"
        // =非忠实形, 本批按源级规则重译; bdeb/efe 翻 true(293 T3)四支汇合。
        fun esc(s: String?): String {
            val v = s ?: ""
            val sb = StringBuilder(v.length)
            for (ch in v) when (ch) {
                ' ', '\t', '\r' -> sb.append("&nbsp;")
                '\n' -> sb.append("<br/>")
                '&' -> sb.append("&amp;")
                else -> sb.append(ch)
            }
            return sb.toString()
        }

        // ⭐293 T1(292 验收裁定②) cssList 发射序修复: 285 批误置 style 块发射先于表格
        // 渲染=classOf 首现去重填充未发生=产物 style 块恒空·类 CSS 定义文本从未入产物
        // (285 血统三批同形; 292 验收 pg 四产物 .u_r 规则 0 条 vs 旧 15/11/9/4 定谳)。
        // 引擎同形(HtmlExporter.buildHtml): 先渲染表格再发射 style(产物位置仍在 head,
        // 与旧产物同形)。修复形=表格先渲入 body 缓冲, 后以收集完的 cssList 拼装整页。
        val body = StringBuilder()
        val totalWidth = def.cols.filter { vis[it.idx] == true }
            .sumOf { (it.widthPt?.toDoubleOrNull() ?: 45.0) }
        body.append("<div id='reportContent'><div id='Sheet_0' class=\"URSheet selectedSheet\"><div class='outerDiv'><div id='innerDiv0' class='innerDiv'>\n")
        body.append("<table id=\"dateTable\" class='dataTable' style=' border-collapse: collapse;table-layout: fixed;margin: 0px;padding: 0px;width:")
        body.append(String.format(Locale.US, "%.1f", totalWidth)).append("pt;'>\n")

        // 列宽承载行(引擎同形: 每 td 一可见列宽; 定义无宽=45pt 近似, 引擎默认宽推导不透明, 声明)
        body.append("<tr>")
        def.cols.filter { vis[it.idx] == true }.forEach { c ->
            body.append("<td style='width:${c.widthPt ?: "45"}pt; height:0pt;'/>")
        }
        body.append("</tr>\n")

        val occupied = HashMap<Int, Int>()   // colIdx → 尚被上方 rowspan 覆盖的行数(跨带延续)
        fun emitRow(cells: List<ReportPilotLayout.CellDef>, rowCtx: Map<String, String?>?,
                    height: String, seq: Int) {
            body.append("<tr style='height:${height}pt;'>")
            val byLeft = cells.associateBy { it.l }
            var c = 1
            while (c <= def.cols.size) {
                if (vis[c] != true) { c++; continue }
                if ((occupied[c] ?: 0) > 0) { occupied[c] = occupied[c]!! - 1; c++; continue }
                val cell = byLeft[c]
                if (cell == null) { body.append("<td></td>"); c++; continue }   // 定义满覆盖, 兜底
                // 有效跨列 = 定义跨距内可见列数(引擎对隐藏列收缩跨距, 产物 colspan=11 实证)
                var effCs = 0
                for (k in c until c + cell.cs) if (vis[k] == true) effCs++
                val raw = evalCell(cell.value ?: "", single, rowCtx, seq)
                // 293 T2 叠加次序定谳: ContentFormater(格式化层)先做 fmt+addIndent——
                // addIndent=前缀拼 N 个半角空格(常量池 #290=b' ' 实锚·ContentFormater.jasm
                // addIndent 方法), 导出层 escapePreserveSpace 统一转义→Indent=N 面呈
                // &nbsp;×N(291 旧产物 Row4/8/9/10 实拍同形); 前缀与文本同过转义=引擎序。
                val formatted = if (cell.fmt != null) fmtNum(raw, cell.fmt) else raw
                val shown = esc(" ".repeat(cell.indent) + formatted)
                body.append("<td class='${classOf(cell)}'")
                if (cell.hidden) body.append(" hidden='true'")   // 542: 格级 Visible=false(2ce3/9e4 锚格·引擎产物 hidden 属性同位)
                if (effCs > 1) body.append(" colspan=$effCs")
                if (cell.rs > 1) body.append(" rowspan=${cell.rs}")
                body.append(">${shown}</td>")
                if (cell.rs > 1) for (k in c until c + cell.cs) if (vis[k] == true) occupied[k] = cell.rs - 1
                c += cell.cs
            }
            body.append("</tr>\n")
        }

        for (t in 1..def.bands.size) {
            // 行门(Decode 三参形: '0'/NULL → 整行不渲染; bdeb=仅 Top8/9·余支无行门)
            val gateCol = def.gates[t]
            if (gateCol != null) {
                val v = single[def.gateDs]?.get(gateCol)
                if (v == null || v == "0") continue
            }
            val cells = def.bands[t] ?: emptyList()
            val height = def.heights[t] ?: "15"
            // 291: 扩展带由调用方数据键入(键=带号·0d265e32 四扩展带 4/5/6/8 形);
            // 空数据形: bdeb=false=照渲染一次(285 产物基准形);
            // true=整带不渲染(引擎 Extend 0 实例语义·efe/10f/xy 声明面)
            val expandRows = expandBands[t]
            if (expandRows != null) {
                if (expandRows.isEmpty()) {
                    if (!def.expandEmpty) emitRow(cells, null, height, 0)
                } else {
                    // 扩展带: 随数据集逐行展开(引擎 Extend 语义, 模板不单渲染); seq=SeqNum() 行序
                    expandRows.forEachIndexed { i, row -> emitRow(cells, row, height, i + 1) }
                }
            } else {
                emitRow(cells, null, height, 0)
            }
        }
        body.append("</table>\n</div></div></div></div>\n")

        // 渲染完成后拼装整页: style 块此时以填充完的 cssList 发射(T1 修复核心)——
        // 引擎 chrome(11 外链 JS/CSS/导出条/iframe/隐藏表单域+第二 style 块)不复刻
        // = 通道替换面声明(旧产物第二 style 块=iframe#printIFrame/icon_td/ul li 等)。
        val out = StringBuilder()
        out.append("<!DOCTYPE html PUBLIC \"-//W3C//DTD XHTML 1.0 Transitional//EN\" \"http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd\">\n")
        out.append("<html xmlns=\"http://www.w3.org/1999/xhtml\">\n<head>\n")
        out.append("<title>").append(def.title).append("</title>\n")
        out.append("<meta http-equiv=\"Content-Type\" content=\"text/html; charset=UTF-8\" />\n")
        out.append("<!-- 285 批 M22 静态复刻样例: 引擎 chrome 不复刻(通道替换面); 版式=定义转译同形再生 -->\n")
        out.append("<style type=\"text/css\">\n")
        cssList.forEach { out.append(it).append('\n') }
        out.append("</style>\n</head>\n<body>\n")
        out.append(body)
        out.append("</body>\n</html>\n")
        return out.toString()
    }

    // =====================================================================
    // T3 导出族样例(M22 形·object2ExcelTd04 重建)
    // =====================================================================

    /** I031 P4 经济补偿金导出(IOUtilTxt.object2ExcelTd04 重建)。
     *  旧 SQL verbatim(class 常量池 ldc):
     *  SELECT ROWNUM,TD04.AAC003, NVL(ATD043,0)-NVL(ATC93D,0), NVL(ATD043,0), NVL(ATC93D,0),
     *         NVL(ATD043,0)-NVL(ATC93D,0), TC90.BBB001, TD04.AAC002
     *  FROM TD04, TC90 WHERE TD04.ATC900=TC90.ATC900 AND TD04.ATB930={f0} AND TD04.AAE002={f1}
     *  ROWNUM→ROW_NUMBER() OVER ()(无 ORDER BY, 两端同为取数序, 声明);
     *  列归属考据: ATD043/ATC93D 均为 TD04 列(旧 SQL 未限定, TC90 仅出 BBB001);

     *  标题行=atb931 单位名(class ldc 同源: select atb931 from TB93 where atb930=);
     *  旧=模板 xls 填充(fileToBeReadTd04, 模板不可考) → 新=程序生成 8 列(通道替换面)。
     *  旧端三 servlet 通道恒死(285 run2 E01-E03 实锚)→ 无旧产物可比, CMP=SQL 逐字对拍。 */
    @GetMapping("/report-pilot/static-export-td04")
    fun reportPilotExportTd04(@RequestParam atb930: Long,
                              @RequestParam aae002: String,
                              @RequestParam(required = false) aae011: String?,
                              response: HttpServletResponse) {
        val unit = jdbcTemplate.queryForObject(
            "SELECT atb931 FROM tb93 WHERE atb930=?", String::class.java, atb930)
        val rows = jdbcTemplate.queryForList(
            """SELECT row_number() OVER () AS rn, t.aac003,
               coalesce(t.atd043, 0) - coalesce(t.atc93d, 0) AS diff,
               coalesce(t.atd043, 0) AS atd043, coalesce(t.atc93d, 0) AS atc93d,
               coalesce(t.atd043, 0) - coalesce(t.atc93d, 0) AS diff2,
               tc.bbb001, t.aac002
               FROM td04 t JOIN tc90 tc ON t.atc900 = tc.atc900
               WHERE t.atb930=? AND t.aae002=?::numeric""",
            atb930, aae002.toBigDecimal())
        audit.log(aae011, "export:pilot-td04", "atb930=$atb930 aae002=$aae002",
            mapOf("count" to rows.size, "unit" to (unit ?: "")))
        val wb = org.apache.poi.hssf.usermodel.HSSFWorkbook()
        val sheet = wb.createSheet("sheet1")
        val hr = sheet.createRow(0)
        listOf("序号", "姓名", "经济补偿金差额", "应缴经济补偿金", "已缴经济补偿金", "差额", "账号", "身份证号")
            .forEachIndexed { i, h -> hr.createCell(i).setCellValue(h) }
        if (!unit.isNullOrBlank()) sheet.createRow(1).createCell(0).setCellValue(unit)
        rows.forEachIndexed { r, row ->
            val dr = sheet.createRow(r + 2)
            row.values.toList().forEachIndexed { j, v ->
                dr.createCell(j).setCellValue(if (v == null) "" else normVal(v) ?: "")
            }
        }
        val baos = java.io.ByteArrayOutputStream()
        wb.write(baos); wb.close()
        // 文件名=atb931(单位名)+aae002+经济补偿金(旧 specialExport1 filename 旧 bug 后值,
        // I031 册在案; unit 缺查兜底 atb930)
        val filename = "${unit ?: atb930.toString()}${aae002}经济补偿金.xls"
        response.contentType = "application/vnd.ms-excel"
        response.setHeader("Content-Disposition",
            "attachment; filename*=UTF-8''" + URLEncoder.encode(filename, "UTF-8"))
        response.outputStream.use { it.write(baos.toByteArray()) }
    }
}
