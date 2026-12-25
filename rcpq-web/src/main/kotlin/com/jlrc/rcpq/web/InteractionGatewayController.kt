package com.jlrc.rcpq.web

import com.jlrc.rcpq.service.DefaultCrudDispatcher
import com.jlrc.rcpq.service.InteractionContext
import com.jlrc.rcpq.service.MetadataRegistry
import com.jlrc.rcpq.service.QueryExecutor
import com.jlrc.rcpq.service.UpdateExecutor
import com.jlrc.rcpq.service.az.AzCases
import com.jlrc.rcpq.service.td.TdaProtocolCases
import com.jlrc.rcpq.service.td.TdbContractCases
import com.jlrc.rcpq.service.td.TdbcChangeCases
import com.jlrc.rcpq.service.td.TdbdStateMachineCases
import com.jlrc.rcpq.service.td.TdbeTdblCases
import com.jlrc.rcpq.service.td.TdboAjaxCase
import com.jlrc.rcpq.service.td.TdbfAuditCases
import com.jlrc.rcpq.service.td.TdaeCancelCases
import com.jlrc.rcpq.service.td.TdcAhCases
import com.jlrc.rcpq.service.td.TdcBatchCases
import com.jlrc.rcpq.service.td.TddCases
import com.jlrc.rcpq.service.td.TdiwCases
import com.jlrc.rcpq.service.td.TdcjCases
import com.jlrc.rcpq.service.td.TdckCases
import com.jlrc.rcpq.service.xa.XabUnitCases
import com.jlrc.rcpq.service.xa.XadCodeCases
import com.jlrc.rcpq.service.MetadataValidator
import jakarta.servlet.http.HttpServletResponse
import org.springframework.web.bind.annotation.*

/**
 * 交互网关（对应原 EAPActionServlet 的交互分发层）。
 * GET /interaction/{code} —— 按 REQ-* 交互码路由到通用分发器或自定义用例。
 * POST /interaction/{code}/validate —— 用真实列元数据校验行数据（行为对照观测面）。
 * TODO-BEHAVIOR: 返回结构需与原 dataStore JSON 对齐（前端依赖），先回显路由结果。
 */
@RestController
@RequestMapping("/interaction")
class InteractionGatewayController(
    private val registry: InteractionRegistry,
    private val dispatcher: DefaultCrudDispatcher,
    private val metadataRegistry: MetadataRegistry,
    private val queryExecutor: QueryExecutor,
    private val updateExecutor: UpdateExecutor,
    private val audit: AuditLog,
    private val xabUnitCases: XabUnitCases,
    private val azCases: AzCases,
    private val tdaCases: TdaProtocolCases,
    private val tdbCases: TdbContractCases,
    private val tdbcChangeCases: TdbcChangeCases,
    private val tdbdCases: TdbdStateMachineCases,
    private val tdbeTdblCases: TdbeTdblCases,
    private val tdbfAuditCases: TdbfAuditCases,
    private val tdaeCancelCases: TdaeCancelCases,
    private val tdboAjaxCase: TdboAjaxCase,
    private val tdckCases: TdckCases,
    private val tdcjCases: TdcjCases,
    private val tdcAhCases: TdcAhCases,
    private val tdcBatchCases: TdcBatchCases,
    private val tddCases: TddCases,
    private val tdiwCases: TdiwCases,
    private val xadCodeCases: XadCodeCases,
) {
    @GetMapping("/{code}")
    fun dispatch(
        @PathVariable code: String,
        @RequestParam params: Map<String, String>,
    ): Map<String, Any?> {
        val spec = registry.resolve(code)
            ?: return mapOf("error" to "未知交互码: $code", "code" to -30010)
        val storeCandidates = storeCandidates(code, spec, params["store"])
        return when (spec.method) {
            "query" -> {
                // 候选按序取首个有元数据的 store（码内段可能是页面名而非 store，回填清单兜底）
                val hit = storeCandidates.firstOrNull { metadataRegistry.meta(it) != null }
                val meta = hit?.let { metadataRegistry.meta(it) }
                    ?: return mapOf("error" to "无store元数据: ${storeCandidates.joinToString(",")}", "code" to -30010)
                val r = queryExecutor.query(meta.table, meta.columns, pksOf(meta), params)
                mapOf(
                    "interaction" to spec.code,
                    "routedTo" to "${spec.bean}.${spec.method}",
                    "store" to hit,
                    "table" to meta.table,
                    // 可过滤列白名单(store 元数据可能与视图物理列有差, 前端过滤下拉以此为准防静默空转)
                    "cols" to meta.columns.map { it.name },
                    "rows" to r.rows,
                    "totalCount" to r.totalCount,
                    "page" to r.page,
                    "pageSize" to r.pageSize,
                )
            }
            "doQuery" -> mapOf(
                "interaction" to spec.code,
                "routedTo" to "${spec.bean}.${spec.method}",
                "codes" to xadCodeCases.queryCodes(params["category"] ?: "健康状况"),
            )
            else -> {
                val ctx = InteractionContext(params.toMutableMap())
                val result = when (spec.method) {
                    "update" -> dispatcher.update(ctx)
                    "count" -> dispatcher.count(ctx)
                    else -> ctx
                }
                mapOf(
                    "interaction" to spec.code,
                    "routedTo" to "${spec.bean}.${spec.method}",
                    "params" to result.params,
                )
            }
        }
    }

    /**
     * 读面数据导出 CSV（295 批 T3·导出族读面 toolbar 键 W8-#6/I025 P19/I115 P14 族承接）。
     * 旧通道五级锚（295 批 T2 考据定谳）：toolbar.js:278-304（「导出」下拉两件，主键默认
     * 服务端）→ExportManager.js:106-155→lemis/rpc.js:35 RIA_EXPORT_URL=/ria_pojo.do?method=export
     * （空数据门 :767-773 前端拦）→lemis-config.xml:27 PojoAction→LemisGridExportMgr.
     * doServerExport（cp33.jar 内自带源码 :80-179 亲读）：表头=列 title、NULL→""、
     * Date→yyyy/MM/dd、数值/带毫秒日期串→="..."（防 Excel 丢格式）、含逗号/换行→引号包裹、
     * 行内 \r\n→\r、行尾 \r\n、服务端分批（batchsize=5120）全量。
     * 新形：同 store 同条件服务端分页拉全（200/页×N，同「服务端跑查询分批」语义）→CSV 下载。
     * 有意差异申报（回执 296 对照表）：①编码 GBK→UTF-8+BOM（新平台统一 UTF-8，BOM 保
     * Excel 中文识别）；②lemis_codelist_<列> 码表转译不复刻（导出=行原值）。
     * 文件名 verbatim=export.csv（PojoAction.jasm:436）。行上限 1048576=旧 maxsize=1MB
     * （pos+=batchsize 累计行数口径，LemisGridExportMgr.java:172）。
     * 用法：POST /interaction/export-csv（application/x-www-form-urlencoded，参数同查询腿：
     *       code=REQ-…[store=…][cols=a,b][titles=x|y][__exp_aae011=经办人（审计留痕键·不入查询腿，
     *       兼容旧名 aae011）][条件同 GET /{code} 查询腿]）。
     *       通道=POST 形（旧侧服务端导出走 dc.setInteraction("REQ-SysCommon-Export") POST 交互
     *       （lemis/rpc.js:788 实锚）非 GET；全列+中文标题串 hm 页签实测 12285 字节超 Tomcat
     *       maxHttpHeaderSize 8190→GET 连接器级 400（probe_fekeys_295_run2.log 实拍），POST 体无此限）
     */
    @PostMapping("/export-csv")
    fun exportCsv(@RequestParam params: Map<String, String>, response: HttpServletResponse) {
        val code = params["code"] ?: throw WbReject("缺 code 参数")
        val spec = registry.resolve(code) ?: throw WbReject("未知交互码: $code")
        val hit = storeCandidates(code, spec, params["store"]).firstOrNull { metadataRegistry.meta(it) != null }
            ?: throw WbReject("无store元数据: ${storeCandidates(code, spec, params["store"]).joinToString(",")}")
        val meta = metadataRegistry.meta(hit)!!
        // 保留键剥离(295 批实弹课: aae011 既是审计上下文又是 v_tc90_dzh2 物理列, 不剥离会
        // 泄漏成查询过滤 WHERE aae011=操作员→hm 实拍 5659/52701(probe run3+audit rows/total 在档);
        // FE 审计键=__exp_aae011(兼容旧 aae011 名), 一并剥离不入查询腿)
        val qparams = params - setOf("code", "store", "cols", "titles", "aae011", "__exp_aae011")
        // 列序：显式 cols（元数据白名单校验）> 元数据物理列序（SELECT * 同序，旧 store 全列口径）
        val valid = meta.columns.associateBy { it.name }
        val cols = (params["cols"]?.split(",")?.map { it.trim() }?.filter { it.isNotEmpty() }
            ?.takeIf { list -> list.isNotEmpty() && list.all { valid.containsKey(it) } }
            ?: meta.columns.map { it.name })
        val titleList = params["titles"]?.split("|")?.takeIf { it.size == cols.size }
        // 分页拉全（5120/页=旧 batchsize verbatim(LemisGridExportMgr.java:23「5120」·
        // pageSizeCap 出口仅本端点用，交互面 MAX_PAGE_SIZE=200 恒不变）；旧=Hibernate 分批同 5120）
        val cap = 1048576L // 旧 maxsize=1MB 累计行数口径
        val all = mutableListOf<Map<String, Any?>>()
        var page = 1
        var total = 0L
        while (true) {
            val r = queryExecutor.query(meta.table, meta.columns, pksOf(meta),
                qparams + mapOf("page" to page.toString(), "pageSize" to "5120"), pageSizeCap = 5120)
            total = r.totalCount
            all += r.rows
            if (all.size >= total || all.size >= cap || r.rows.isEmpty()) break
            page++
        }
        // CSV 形状=LemisGridExportMgr.doServerExport 逐支同形（:112/:116/:146-154/:156-157）
        val numRe = Regex("""\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\..*\d.*|-?\d*\.?\d*|-?\d+\.?\d*|\.\d+""")
        val sb = StringBuilder()
        sb.append((titleList ?: cols).joinToString(",")).append("\r\n")
        for (row in all) {
            for ((i, c) in cols.withIndex()) {
                val v = row[c]
                var s = when (v) {
                    null -> "\"\""
                    else -> {
                        var t = if (v is java.util.Date) java.text.SimpleDateFormat("yyyy/MM/dd").format(v) else v.toString()
                        if (t.indexOf(',') > -1 || t.indexOf('\n') > -1) t = "\"$t\""
                        else if (numRe.matches(t)) t = "=\"$t\""
                        t = t.replace("\r\n", "\r").replace("\n", "\r")
                        t
                    }
                }
                sb.append(s)
                if (i != cols.size - 1) sb.append(',')
            }
            sb.append("\r\n") // 行尾=每行后(LemisGridExportMgr.java:160/:177 同形)
        }
        audit.log(params["__exp_aae011"] ?: params["aae011"], "export:interaction-csv", "$code/$hit",
            mapOf("rows" to all.size, "total" to total, "cols" to cols))
        response.contentType = "text/csv;charset=UTF-8"
        response.setHeader("Content-Disposition", "attachment; filename=\"export.csv\"")
        response.outputStream.use { it.write(byteArrayOf(0xEF.toByte(), 0xBB.toByte(), 0xBF.toByte()) + sb.toString().toByteArray(Charsets.UTF_8)) }
    }

    /** 交互码 REQ-<page>-<store>-<action> → store 名（注意 3 段式 REQ-<page>-<action> 的中段是页面名，非 store） */
    private fun storeOf(code: String): String =
        code.split("-").let { if (it.size >= 3) it[it.size - 2] else "" }

    /**
     * store 候选链: 显式参数 > 码内中段 > 页面 XML datastores 回填清单。
     * 哈希交互码(354/683)无码内段；3 段式码中段是页面名——调用方按元数据命中顺序取候选。
     */
    private fun storeCandidates(code: String, spec: com.jlrc.rcpq.service.model.InteractionSpec, explicit: String?): List<String> =
        listOfNotNull(
            explicit?.takeIf { it.isNotBlank() },
            storeOf(code).takeIf { it.isNotBlank() },
        ).plus(spec.stores).distinct()

    private fun pksOf(meta: MetadataRegistry.StoreMeta): List<String> =
        meta.columns.filter { it.primaryKey }.map { it.name }

    @GetMapping("/registry")
    fun registry(): Map<String, Any> = mapOf(
        "count" to registry.size(),
        "interactions" to registry.all().map { mapOf("code" to it.code, "page" to it.page, "method" to it.method) },
    )

    /**
     * 保存通道：POST /interaction/{code}，body={"rows":[{__state:new|modified|deleted,...}]}
     * 对应原 getDS().save() 交互（method=update）。
     */
    @PostMapping("/{code}")
    fun update(@PathVariable code: String, @RequestBody body: Map<String, Any?>): Map<String, Any?> {
        audit.log(body["bae011"]?.toString() ?: body["aae011"]?.toString(),
            "interaction:$code",
            body["atc900"]?.toString() ?: body["aae002"]?.toString(), body)
        val spec = registry.resolve(code)
            ?: return mapOf("error" to "未知交互码: $code", "code" to -30010)
        val storeCandidates = storeCandidates(code, spec, body["store"]?.toString())
        val store = storeCandidates.firstOrNull { metadataRegistry.meta(it) != null } ?: ""
        // td/b/a 合同用例路由
        if (spec.bean?.endsWith("tdbaService") == true && spec.method == "update") {
            val tc90 = (body["tc90"] as? Map<String, Any?>) ?: return mapOf("error" to "缺少 tc90", "code" to -30001)
            val tb91 = (body["tb91"] as? Map<String, Any?>) ?: return mapOf("error" to "缺少 tb91", "code" to -30001)
            val tc9e = body["tc9e"] as? Map<String, Any?>
            val r = tdbCases.saveContract(tc90, tb91, tc9e)
            return mapOf("interaction" to code, "saved" to r)
        }
        if (spec.bean?.endsWith("tdbaService") == true && spec.method == "doCommit") {
            val tc90 = (body["tc90"] as? Map<String, Any?>) ?: return mapOf("error" to "缺少 tc90", "code" to -30001)
            val tb91 = (body["tb91"] as? Map<String, Any?>) ?: return mapOf("error" to "缺少 tb91", "code" to -30001)
            val r = tdbCases.commitContract(tc90, tb91)
            return mapOf("interaction" to code, "committed" to r)
        }

        // td/b/o 起始日期变更 ajax 直调（旧 SimpleAjax bean 名通道）
        if (spec.bean?.endsWith("tdboAjax") == true && spec.method == "doAjax") {
            val atc900 = (body["atc900"] ?: return mapOf("error" to "缺少 atc900", "code" to -30001))
                .toString().toLongOrNull() ?: return mapOf("error" to "atc900 非数值", "code" to -30001)
            val r = tdboAjaxCase.doAjax(
                atc900,
                body["atc90d"]?.toString() ?: return mapOf("error" to "缺少 atc90d", "code" to -30001),
                body["atc90dOld"]?.toString() ?: "",
                body["aae019"]?.toString())   // 单516: 经办人透传(修前网关不传=默认占位恒火)
            return mapOf("interaction" to code, "ajax" to r)
        }

        // td/c/k 社保报增报减中枢路由
        if (spec.bean?.endsWith("tdckService") == true) {
            when (spec.method) {
                "delete", "delete1" -> {
                    // 两 store 同语义: 按(年月,户头,区划)整批删 TC9W_BP
                    val r = tdckCases.deleteTc9wBp(
                        body["aae002"]?.toString() ?: return mapOf("error" to "缺少 aae002", "code" to -30001),
                        body["aaa030"]?.toString() ?: return mapOf("error" to "缺少 aaa030", "code" to -30001),
                        body["aaa020"]?.toString() ?: return mapOf("error" to "缺少 aaa020", "code" to -30001))
                    return mapOf("interaction" to code, "deleted" to r)
                }
                "doSave" -> {
                    val tc9w = body["tc9w"] as? Map<String, Any?>
                        ?: return mapOf("error" to "缺少 tc9w", "code" to -30001)
                    val r = tdckCases.doSave(tc9w)
                    return mapOf("interaction" to code, "doSave" to r)
                }
            }
        }

        // td/a/e tdae 四弹窗取消提交腿路由(337 批 P5·铁律8 逻辑删列改造首批; 旧 doCancel
        // qxcl :346-364/bgcl :180-199/zzcl :74-104 物理删链+xqcl 走 /proc PRC_取消协议续签;
        // 逻辑删等价面=tdae 主查询 bae_void='0' 固定过滤+物理 COUNT 不减·清单=回执 338)
        if (spec.bean?.endsWith("tdaeService") == true) {
            when (spec.method) {
                "cancelQxcl", "cancelBgcl", "cancelZzcl" -> {
                    val atb900 = body["atb900"]?.toString()?.toLongOrNull()
                        ?: return mapOf("error" to "缺少 atb900", "code" to -30001)
                    val atb910 = body["atb910"]?.toString()?.toLongOrNull()
                        ?: return mapOf("error" to "缺少 atb910", "code" to -30001)
                    val r = when (spec.method) {
                        "cancelQxcl" -> tdaeCancelCases.cancelQxcl(atb900, atb910)
                        "cancelBgcl" -> {
                            val atb920 = body["atb920"]?.toString()?.toLongOrNull()
                                ?: return mapOf("error" to "缺少 atb920", "code" to -30001)
                            tdaeCancelCases.cancelBgcl(atb900, atb910, atb920)
                        }
                        else -> tdaeCancelCases.cancelZzcl(atb900, atb910)
                    }
                    return mapOf("interaction" to code, "cancelled" to r)
                }
            }
        }

        // td/d 8a-lite: tdda/tddd/tddf 路由
        if (spec.bean?.endsWith("tddaService") == true) {
            when (spec.method) {
                "update" -> {
                    val rows = (body["rows"] as? List<Map<String, Any?>>)
                        ?: return mapOf("error" to "缺少 rows", "code" to -30001)
                    val r = tddCases.cloneTemplatesToAgreements(
                        body["atb900"]?.toString() ?: return mapOf("error" to "缺少 atb900", "code" to -30001),
                        body["atb930"]?.toString() ?: return mapOf("error" to "缺少 atb930", "code" to -30001), rows)
                    return mapOf("interaction" to code, "cloned" to r)
                }
                "updateAa90" -> {
                    val rows = (body["rows"] as? List<Map<String, Any?>>)
                        ?: return mapOf("error" to "缺少 rows", "code" to -30001)
                    return mapOf("interaction" to code, "copyUpdated" to tddCases.copyUpdateAa90(rows))
                }
            }
        }
        if (spec.bean?.endsWith("tdddService") == true) {
            when (spec.method) {
                "update" -> {
                    val rows = (body["rows"] as? List<Map<String, Any?>>)
                        ?: return mapOf("error" to "缺少 rows", "code" to -30001)
                    return mapOf("interaction" to code, "tc93Flags" to tddCases.updateTc93Flags(rows))
                }
                "doSaveTc93" -> {
                    val tc93 = body["tc93"] as? Map<String, Any?>
                        ?: return mapOf("error" to "缺少 tc93", "code" to -30001)
                    return mapOf("interaction" to code, "doSaveTc93" to tddCases.doSaveTc93(tc93))
                }
            }
        }
        if (spec.bean?.endsWith("tddfService") == true) {
            when (spec.method) {
                "doSaveAa80" -> {
                    val aa80 = body["aa80"] as? Map<String, Any?>
                        ?: return mapOf("error" to "缺少 aa80", "code" to -30001)
                    // 登录上下文: 定制服务同走审计回填(baz+审计六列, 旧 tddfService 同源)
                    return mapOf("interaction" to code, "doSaveAa80" to
                        tddCases.doSaveAa80(aa80, body["aae011"]?.toString() ?: body["bae011"]?.toString()))
                }
                "doSaveAa81" -> {
                    val rows = (body["rows"] as? List<Map<String, Any?>>)
                        ?: return mapOf("error" to "缺少 rows", "code" to -30001)
                    return mapOf("interaction" to code, "doSaveAa81" to
                        tddCases.doSaveAa81(rows, body["aae011"]?.toString() ?: body["bae011"]?.toString()))
                }
            }
        }

        // td/c 7d: 批删克隆家族(tdca/tdcae/tdcaj) + tdcl AA97 保存
        if (spec.bean?.endsWith("tdcaService") == true && spec.method in listOf("delete", "delete1")) {
            val r = tdcBatchCases.delete("tc9w_bp03", mapOf(
                "aae002" to (body["aae002"]?.toString() ?: return mapOf("error" to "缺少 aae002", "code" to -30001))))
            return mapOf("interaction" to code, "deleted" to r)
        }
        if (spec.bean?.endsWith("tdcaeService") == true && spec.method in listOf("delete", "delete1")) {
            val r = if (spec.method == "delete") tdcBatchCases.delete("tc9u_bp02", mapOf(
                "aae002" to (body["aae002"]?.toString() ?: return mapOf("error" to "缺少 aae002", "code" to -30001)),
                "aaa100" to (body["aaa100"]?.toString() ?: return mapOf("error" to "缺少 aaa100", "code" to -30001)),
                "aaa030" to (body["aaa030"]?.toString() ?: return mapOf("error" to "缺少 aaa030", "code" to -30001))))
            else tdcBatchCases.delete("tc9u_bp03", mapOf(
                "aae002" to (body["aae002"]?.toString() ?: return mapOf("error" to "缺少 aae002", "code" to -30001)),
                "aaa020" to (body["aaa020"]?.toString() ?: return mapOf("error" to "缺少 aaa020", "code" to -30001)),
                "aaa030" to (body["aaa030"]?.toString() ?: return mapOf("error" to "缺少 aaa030", "code" to -30001))))
            return mapOf("interaction" to code, "deleted" to r)
        }
        if (spec.bean?.endsWith("tdcajService") == true) {
            when (spec.method) {
                "delete", "delete1" -> {
                    val r = tdcBatchCases.delete("tc9w_bp02", mapOf(
                        "aae002" to (body["aae002"]?.toString() ?: return mapOf("error" to "缺少 aae002", "code" to -30001)),
                        "aaa030" to (body["aaa030"]?.toString() ?: return mapOf("error" to "缺少 aaa030", "code" to -30001)),
                        "aaa020" to (body["aaa020"]?.toString() ?: return mapOf("error" to "缺少 aaa020", "code" to -30001))))
                    return mapOf("interaction" to code, "deleted" to r)
                }
                "doSave" -> {
                    val tc9u = body["tc9u"] as? Map<String, Any?>
                        ?: return mapOf("error" to "缺少 tc9u", "code" to -30001)
                    return mapOf("interaction" to code, "doSave" to tdcBatchCases.doSaveTc9u(tc9u))
                }
            }
        }
        if (spec.bean?.endsWith("TdclService") == true && spec.method == "update") {
            val aa97 = body["aa97"] as? Map<String, Any?>
                ?: return mapOf("error" to "缺少 aa97", "code" to -30001)
            return mapOf("interaction" to code, "saved" to tdcBatchCases.saveAa97(aa97))
        }

        // td/c 7c: 三份 tdcahService 合并路由(ah→bp01/ay→bp04/bp→bp09)
        if (spec.bean?.endsWith("tdcahService") == true) {
            val page = spec.page
            when (spec.method) {
                "delete" -> {
                    val r = tdcAhCases.delete(page,
                        body["aae002"]?.toString() ?: return mapOf("error" to "缺少 aae002", "code" to -30001),
                        body["aaa030"]?.toString() ?: return mapOf("error" to "缺少 aaa030", "code" to -30001),
                        body["aaa020"]?.toString() ?: return mapOf("error" to "缺少 aaa020", "code" to -30001))
                    return mapOf("interaction" to code, "deleted" to r)
                }
                "delete1" -> {
                    val r = tdcAhCases.delete1(page,
                        body["aae002"]?.toString() ?: return mapOf("error" to "缺少 aae002", "code" to -30001),
                        body["aaa030"]?.toString() ?: return mapOf("error" to "缺少 aaa030", "code" to -30001),
                        body["aaa020"]?.toString() ?: "")
                    return mapOf("interaction" to code, "deleted" to r)
                }
                "doSave" -> {
                    val tc9w1 = body["tc9w1"] as? Map<String, Any?>
                        ?: return mapOf("error" to "缺少 tc9w1", "code" to -30001)
                    return mapOf("interaction" to code, "doSave" to tdcAhCases.doSave(tc9w1))
                }
            }
        }

        // td/c/j 补贴确认路由
        if (spec.bean?.endsWith("tdcjService") == true) {
            when (spec.method) {
                "saveNobt" -> {
                    val ids = (body["ids"] as? List<*>)?.mapNotNull { it?.toString()?.toLongOrNull() }
                        ?: return mapOf("error" to "缺少 ids", "code" to -30001)
                    return mapOf("interaction" to code, "saveNobt" to tdcjCases.saveNobt(ids))
                }
                "saveConfirm" -> {
                    val ids = (body["ids"] as? List<*>)?.mapNotNull { it?.toString()?.toLongOrNull() }
                        ?: return mapOf("error" to "缺少 ids", "code" to -30001)
                    return mapOf("interaction" to code, "saveConfirm" to tdcjCases.saveConfirm(ids, body["aae011"]?.toString()))
                }
                "AllConfirm" -> {
                    val year = body["year"]?.toString() ?: return mapOf("error" to "缺少 year", "code" to -30001)
                    return mapOf("interaction" to code, "allConfirm" to tdcjCases.allConfirm(year, body["aae011"]?.toString()))
                }
            }
        }

        // td/c/k 报增/报减处理 ajax 直调
        if (spec.bean?.endsWith("tdckAjax") == true && spec.method == "doAjax") {
            val r = tdckCases.doAjax(
                body["atc9w0"]?.toString() ?: "",
                body["atc900"]?.toString() ?: return mapOf("error" to "缺少 atc900", "code" to -30001),
                body["flag"]?.toString() ?: "")
            return mapOf("interaction" to code, "ajax" to r)
        }

        // td/b/e 转移申请 + td/b/l 调转归档路由
        if (spec.bean?.endsWith("tdbeService") == true && spec.method == "update") {
            val atc900s = (body["atc900s"] as? List<*>)?.mapNotNull { it?.toString()?.toLongOrNull() }
                ?: return mapOf("error" to "缺少 atc900s", "code" to -30001)
            // 单508: 顶层 aae011 经办透传第 5 参(单494 aab004/aab998 顶层拆键同族形·
            // 载荷缺键=null 透传不造数·TdbeTdblCases.transferApply 内 takeIf 兜空)。
            // 单516: 经办人/经办机构/所属单位代码/所属单位四键第 6-9 参透传(占位归真·缺键=null)。
            val r = tdbeTdblCases.transferApply(
                atc900s,
                body["aab001"]?.toString() ?: return mapOf("error" to "缺少 aab001", "code" to -30001),
                body["aab004"]?.toString() ?: return mapOf("error" to "缺少 aab004", "code" to -30001),
                body["time"]?.toString() ?: "",
                body["aae011"]?.toString(),
                body["aae017"]?.toString(),
                body["aae019"]?.toString(),
                body["aae020"]?.toString(),
                body["aae022"]?.toString())
            return mapOf("interaction" to code, "transferred" to r)
        }
        if (spec.bean?.endsWith("tdblService") == true && spec.method == "update") {
            val atc900s = (body["atc900s"] as? List<*>)?.mapNotNull { it?.toString()?.toLongOrNull() }
                ?: return mapOf("error" to "缺少 atc900s", "code" to -30001)
            // 单505: 顶层 aae011 经办第 4 参透传(前端 emplq.js :436 顶层已发·单494/单508 顶层拆键
            // 同族形·archiveForTransfer 新建支注入=旧 initConstants 新增行经办注入同源)。
            val r = tdbeTdblCases.archiveForTransfer(atc900s, body["atb930"]?.toString() ?: "", body["tb91"] as? Map<String, Any?>, body["aae011"]?.toString())
            return mapOf("interaction" to code, "archived" to r)
        }

        // td/b/f 审核处理路由 (6 方法)
        if (spec.bean?.endsWith("tdbfService") == true) {
            val tc90 = body["tc90"] as? Map<String, Any?>
            val tb91 = body["tb91"] as? Map<String, Any?> ?: return mapOf("error" to "缺少 tb91", "code" to -30001)
            when (spec.method) {
                "doXinqCommit" -> {
                    val r = tdbfAuditCases.doXinqCommit(tc90 ?: return mapOf("error" to "缺少 tc90", "code" to -30001), tb91)
                    return mapOf("interaction" to code, "doXinqCommit" to r)
                }
                "doXinqCancle" -> {
                    val r = tdbfAuditCases.doXinqCancle(tc90 ?: return mapOf("error" to "缺少 tc90", "code" to -30001), tb91)
                    return mapOf("interaction" to code, "doXinqCancle" to r)
                }
                "doRenewCancle" -> {
                    val r = tdbfAuditCases.doRenewCancle(tb91)
                    return mapOf("interaction" to code, "doRenewCancle" to r)
                }
                "doJsdyCancle" -> {
                    val r = tdbfAuditCases.doJsdyCancle(tb91)
                    return mapOf("interaction" to code, "doJsdyCancle" to r)
                }
                "terminateCancel" -> {
                    val tc9e = body["tc9e"] as? Map<String, Any?> ?: return mapOf("error" to "缺少 tc9e", "code" to -30001)
                    val r = tdbfAuditCases.terminateCancel(tc90 ?: return mapOf("error" to "缺少 tc90", "code" to -30001), tb91, tc9e)
                    return mapOf("interaction" to code, "terminateCancel" to r)
                }
                "reCommit" -> {
                    val tc9e = body["tc9e"] as? Map<String, Any?> ?: return mapOf("error" to "缺少 tc9e", "code" to -30001)
                    // 单509 刀②: 顶层 aae011 第 4 参透传(单494 :592 aab004/aab998 同族先例形·
                    // REQ-c50fe7809f1a4d1e83440109dedd8749 前端零调用方=直调通道如实申报)
                    val r = tdbfAuditCases.reCommit(tc90 ?: return mapOf("error" to "缺少 tc90", "code" to -30001), tb91, tc9e, body["aae011"]?.toString())
                    return mapOf("interaction" to code, "reCommit" to r)
                }
            }
        }

        // td/b/d 状态机路由 (8 方法)
        if (spec.bean?.endsWith("tdbdService") == true) {
            val tc90 = body["tc90"] as? Map<String, Any?>
            val tb91 = body["tb91"] as? Map<String, Any?> ?: return mapOf("error" to "缺少 tb91", "code" to -30001)
            when (spec.method) {
                "doNew" -> {
                    val r = tdbdCases.doNew(tc90 ?: return mapOf("error" to "缺少 tc90", "code" to -30001), tb91)
                    return mapOf("interaction" to code, "doNew" to r)
                }
                "doJbbg" -> {
                    val tc92 = body["tc92"] as? Map<String, Any?> ?: return mapOf("error" to "缺少 tc92", "code" to -30001)
                    val r = tdbdCases.doJbbg(tc92, tb91)
                    return mapOf("interaction" to code, "doJbbg" to r)
                }
                "doRenewAll" -> {
                    val newRows = (body["new"] as? List<Map<String, Any?>>) ?: emptyList()
                    val r = tdbdCases.doRenewAll(newRows, tb91)
                    return mapOf("interaction" to code, "doRenewAll" to r)
                }
                "doTerminateCancle" -> {
                    val r = tdbdCases.doTerminateCancle(
                        (body["atb910"] ?: return mapOf("error" to "缺少 atb910")).toString().toLong(),
                        body["atb911"]?.toString())
                    return mapOf("interaction" to code, "doTerminateCancle" to r)
                }
                "doJsdy" -> {
                    val r = tdbdCases.doJsdy(tb91, body["atb930"]?.toString())
                    return mapOf("interaction" to code, "doJsdy" to r)
                }
                "doBg" -> {
                    val r = tdbdCases.doBg(tc90 ?: return mapOf("error" to "缺少 tc90", "code" to -30001), tb91)
                    return mapOf("interaction" to code, "doBg" to r)
                }
                "doCbSh" -> {
                    val atc900 = (body["atc900"] ?: return mapOf("error" to "缺少 atc900")).toString().toLong()
                    val tc92 = body["tc92"] as? Map<String, Any?> ?: emptyMap()
                    val r = tdbdCases.doCbSh(atc900, tb91, tc92)
                    return mapOf("interaction" to code, "doCbSh" to r)
                }
            }
        }

        // td/b/d 单笔续签审核 xuqsh 三 store 原子路由(179/M20): 旧 xuqsh.js doSave :93-118
        // saveWithOther([tb91Store,tc90Store_temp]) 网关等价面。注册面 bean=LemisBusinessMgrPoJo
        // method=update 若落通用 rows 通道只更新单 store, renew/temp 两行会丢——带特征节(renew 节)
        // 的 body 才入此, 通用 update 形状不受影响(155 同款判据)。
        if (code.startsWith("REQ-tdbd_dialog_xuqsh") && body["renew"] is Map<*, *>) {
            @Suppress("UNCHECKED_CAST")
            val renew = body["renew"] as Map<String, Any?>
            val temp = (body["temp"] as? Map<String, Any?>)
                ?: return mapOf("error" to "缺少 temp", "code" to -30001)
            val xtb91 = (body["tb91"] as? Map<String, Any?>)
                ?: return mapOf("error" to "缺少 tb91", "code" to -30001)
            return mapOf("interaction" to code, "doXuqsh" to tdbdCases.doXuqsh(renew, xtb91, temp))
        }

        // td/b/d ygdzsh/jbbgsh 双 store 特征节路由(180 批): 两 REQ 注册面 bean=
        // LemisBusinessMgrPoJo method=update, 通用 rows 通道单 store 会丢 tb91 节(旧
        // saveWithOther 同 DC 双 store, ygdzsh.js :85/jbbgsh.js :37)——带特征节 body 才入此,
        // 通用 update 形状不受影响(xuqsh 同款判据)。
        if (code == "REQ-tdbd_dialog_ygdzsh-tc90Store-Save" && body["tb91"] is Map<*, *>) {
            @Suppress("UNCHECKED_CAST")
            val tc90r = body["tc90"] as? Map<String, Any?>
                ?: return mapOf("error" to "缺少 tc90", "code" to -30001)
            val b91 = body["tb91"] as? Map<String, Any?>
                ?: return mapOf("error" to "缺少 tb91", "code" to -30001)
            return mapOf("interaction" to code, "doYgdzsh" to tdbdCases.doYgdzsh(tc90r, b91))
        }
        if (code == "REQ-tdbd_dialog_jbbgsh-save" && body["tc92"] is Map<*, *> && body["tb91"] is Map<*, *>) {
            @Suppress("UNCHECKED_CAST")
            val tc92r = body["tc92"] as? Map<String, Any?>
                ?: return mapOf("error" to "缺少 tc92", "code" to -30001)
            val b91 = body["tb91"] as? Map<String, Any?>
                ?: return mapOf("error" to "缺少 tb91", "code" to -30001)
            return mapOf("interaction" to code, "doJbbgBack" to tdbdCases.doJbbgBack(tc92r, b91))
        }

        // td/b/c 合同变更用例路由
        if (spec.bean?.endsWith("TdbcService") == true && spec.method == "saveUpdate") {
            val tc92 = (body["tc92"] as? Map<String, Any?>) ?: return mapOf("error" to "缺少 tc92", "code" to -30001)
            val tc90 = (body["tc90"] as? Map<String, Any?>) ?: return mapOf("error" to "缺少 tc90", "code" to -30001)
            // 单509 刀④: 顶层 aae011 第 3 参透传(单494 :592 同族先例形·tc92 行内值优先在
            // saveUpdate 内合并·REQ-c00760bbc00541bdac64461b4b833848 前端零调用方=直调通道)
            // 单516: 经办人/经办机构/经办机构名/所属单位代码四键第 4-7 参透传(applyUser 占位归真)
            val r = tdbcChangeCases.saveUpdate(tc92, tc90, body["aae011"]?.toString(),
                body["aae017"]?.toString(), body["aae019"]?.toString(),
                body["aae020"]?.toString(), body["aae022"]?.toString())
            return mapOf("interaction" to code, "changeSaved" to r)
        }
        if (spec.bean?.endsWith("TdbcService") == true && spec.method == "changeJbxx") {
            // 单313(probe313 W7): 弹窗 rows 信封取首行=旧 dc.getDataStore("ac01Store") 行等价
            // (旧 :43-:45 row→pojo→saveOrUpdate); row 缺席时保持仅同步形(aac001 顶层兼容既存)。
            @Suppress("UNCHECKED_CAST")
            val jbRows = (body["rows"] as? List<Map<String, Any?>>) ?: emptyList()
            val aac001v = (body["aac001"]
                ?: jbRows.firstOrNull()?.get("aac001")
                ?: return mapOf("error" to "缺少 aac001", "code" to -30001)).toString().toLong()
            val r = tdbcChangeCases.changeJbxx(aac001v, jbRows.firstOrNull())
            return mapOf("interaction" to code, "changeJbxx" to r)
        }

        // td/a 协议用例路由
        if (spec.bean?.endsWith("tdaaService") == true && spec.method == "doSave") {
            val tb90 = (body["tb90"] as? Map<String, Any?>) ?: return mapOf("error" to "缺少 tb90", "code" to -30001)
            val tb91 = (body["tb91"] as? Map<String, Any?>) ?: return mapOf("error" to "缺少 tb91", "code" to -30001)
            // 单494: 顶层 aae011 透传入 tb91 兜底(修前只喂 audit.log :220=经办零落库·
            // aab004/aab998(修前 :599)顶层透传同族先例形)
            // 单521: 经办族四键第 4-7 参透传(doCommit 第 6-9 参同族形·前端 operAae() 顶层
            // 已在发=零前端刀)
            val r = tdaCases.saveAgreement(tb90, tb91, body["aae011"]?.toString(),
                body["aae017"]?.toString(), body["aae019"]?.toString(),
                body["aae020"]?.toString(), body["aae022"]?.toString())
            return mapOf("interaction" to code, "saved" to r)
        }
        if (spec.bean?.endsWith("tdaaService") == true && spec.method == "doCommit") {
            val tb90 = (body["tb90"] as? Map<String, Any?>) ?: return mapOf("error" to "缺少 tb90", "code" to -30001)
            val tb91 = (body["tb91"] as? Map<String, Any?>) ?: return mapOf("error" to "缺少 tb91", "code" to -30001)
            // 单494: 顶层 aae011 第 5 参透传(tb91 兜底·tb93 创建支占位已由单508 归真经办
            // takeIf·TdaProtocolCases 修前 :141 现 :147)。单516: 经办人/经办机构/所属单位
            // 代码/所属单位四键第 6-9 参透传(tb93 占位归真·TEST map 同刀删除)。
            val r = tdaCases.commitAgreement(tb90, tb91, body["aab004"]?.toString(), body["aab998"]?.toString(),
                body["aae011"]?.toString(), body["aae017"]?.toString(), body["aae019"]?.toString(),
                body["aae020"]?.toString(), body["aae022"]?.toString())
            return mapOf("interaction" to code, "committed" to r)
        }
        if (spec.bean?.endsWith("tdabService") == true && spec.method == "doContinue") {
            val newR = (body["new"] as? Map<String, Any?>) ?: return mapOf("error" to "缺少 new", "code" to -30001)
            val tmpR = (body["tmp"] as? Map<String, Any?>) ?: return mapOf("error" to "缺少 tmp", "code" to -30001)
            val tb91 = (body["tb91"] as? Map<String, Any?>) ?: return mapOf("error" to "缺少 tb91", "code" to -30001)
            val r = tdaCases.continueAgreement(newR, tmpR, tb91, body["atb90w"]?.toString())
            return mapOf("interaction" to code, "continued" to r)
        }

        // td/a 协议审计三链路由（桥单 155：T1 终止申请/T2 单笔审核/T3 变更提交——旧端
        // saveWithOther 跨 store 原子语义的网关等价面；带特征节的 body 才入此，通用
        // update 形状不受影响）
        if (code.startsWith("REQ-tdab_dialog_zz-") && body["tb91"] is Map<*, *>) {
            val tb90 = (body["tb90"] as? Map<String, Any?>) ?: return mapOf("error" to "缺少 tb90", "code" to -30001)
            val tb91 = (body["tb91"] as? Map<String, Any?>) ?: return mapOf("error" to "缺少 tb91", "code" to -30001)
            val r = tdaCases.terminateApply(tb90, tb91)
            return mapOf("interaction" to code, "terminated" to r)
        }
        if (code.startsWith("REQ-tdad_dialog_") && body["audit"] is Map<*, *>) {
            @Suppress("UNCHECKED_CAST")
            val au = body["audit"] as Map<String, Any?>
            val r = tdaCases.auditProtocol(
                au["atb911"]?.toString() ?: return mapOf("error" to "缺少 audit.atb911", "code" to -30001),
                au["atb912"]?.toString() ?: return mapOf("error" to "缺少 audit.atb912", "code" to -30001),
                au["aae013"]?.toString(),
                (au["atb910"] as? Number)?.toLong() ?: au["atb910"]?.toString()?.toLongOrNull(),
                (au["atb91z"] as? Number)?.toLong() ?: au["atb91z"]?.toString()?.toLongOrNull(),
                au["bae011"]?.toString(), au["bae017"]?.toString(), au["bae019"]?.toString(),
                au["bae020"]?.toString(), au["bae022"]?.toString())
            if ((r["appCode"] as Int) < 1) return mapOf("interaction" to code, "error" to r["errMsg"], "code" to -1)
            return mapOf("interaction" to code, "audited" to r)
        }
        if (code.startsWith("REQ-tdac_cont-") && body["tb92"] is Map<*, *>) {
            @Suppress("UNCHECKED_CAST")
            val tb92 = (body["tb92"] as? Map<String, Any?>) ?: return mapOf("error" to "缺少 tb92", "code" to -30001)
            val tb91 = (body["tb91"] as? Map<String, Any?>) ?: return mapOf("error" to "缺少 tb91", "code" to -30001)
            val tb90 = (body["tb90"] as? Map<String, Any?>) ?: return mapOf("error" to "缺少 tb90", "code" to -30001)
            val r = tdaCases.changeCommit(tb92, tb91, tb90)
            return mapOf("interaction" to code, "changeCommitted" to r)
        }


        @Suppress("UNCHECKED_CAST")
        val rows = (body["rows"] as? List<Map<String, Any?>>)
            ?: return mapOf("error" to "缺少 rows 数组", "code" to -30001)
        if (spec.bean == "XaabService" && spec.method == "doUpdate") {
            val saved = xabUnitCases.saveUnit(rows.first())
            return mapOf("interaction" to code, "store" to store, "saved" to saved)
        }
        if (spec.bean == "XaabService" && spec.method == "doDelete") {
            val id = rows.first()["id"]?.toString()
                ?: return mapOf("error" to "缺少 id", "code" to -30001)
            val r = xabUnitCases.deleteUnit(id)
            return mapOf("interaction" to code, "store" to store, "deleted" to r)
        }
        // 铁律8 列改造(345 批·I068 P3-1 azba 删除腿·337 TdaeCancelCases 先例形): ac01 物理删改
        // 逻辑删。旧 doDelAc01(azba_cont.js :56-97)=deleteRow+REQ-e6b5df95 基类通用 POJO 物理删
        // (亲读实录 work/ddcp345/345_kanA_waveA.log【1】)→拦截条件=码+store+deleted 行三重齐备:
        // 同码其它 store(ac0d/ac0b/ac07 删改)不受影响照走通用执行器; ac01 非 deleted 行亦照走。
        // 写面唯一入口=AzCases.deleteAc01Logical(jdbc UPDATE bae_void='1'·DDL=scripts/ddcp345/
        // 345_ddl_ac01_bae_void.sql·ac0d/ac0b 列改造候选记清单后续波次)。
        if (code == "REQ-e6b5df9509a14ad79fb8d57e9e8092e3" && store == "ac01Store") {
            val delRows = rows.filter { it["__state"] == "deleted" }
            if (delRows.isNotEmpty()) {
                val ids = delRows.map { it["aac001"]?.toString() }
                if (ids.any { it == null || it.isBlank() })
                    return mapOf("error" to "deleted 行缺 aac001", "code" to -30001)
                // 计数如实=UPDATE 实际命中行(345 probe run1 W1n 负腿定谳: 不存在键 ids.size 虚报
                // 1→改 deleteAc01Logical 返回值 n; 旧物理删语义=行不在则删 0)
                val ndel = (azCases.deleteAc01Logical(ids.filterNotNull())["deleted"] as? Int) ?: ids.size
                val rest = rows.filterNot { it["__state"] == "deleted" }.map { row ->
                    if (row["__isNew"] == true && row["__state"] == null)
                        row + mapOf("__state" to "new") else row
                }
                if (rest.isEmpty()) return mapOf(
                    "interaction" to code, "store" to store,
                    "inserted" to 0, "updated" to 0, "deleted" to ndel)
                val r2 = updateExecutor.execute(store, rest,
                    body["aae011"]?.toString() ?: body["bae011"]?.toString())
                return mapOf("interaction" to code, "store" to store,
                    "inserted" to r2.inserted, "updated" to r2.updated,
                    "deleted" to r2.deleted + ndel)
            }
        }
        // td/i/w tdiw 补缴删除腿路由(349 批 I063 P3·铁律8 TC40 列改造·345 ac01 拦截同形):
        // 旧 doDel(tdiw_cont.js :76-98)=confirm「请确认是否删除此条数据。」→deleteRow(num)+
        // REQ-3e6e79c3 save→基类通用 POJO 物理删(javap 链实锚: LemisBusinessMgr.update→
        // HibernatePojoMgr.update→$2 getDeletedPojo→HibernateTemplate.delete=物理 SQL DELETE,
        // work/ddcp349/349_kanA_tdiw_src.log【7】)→拦截条件=码+tc40 store+deleted 行三重齐备:
        // 同码 tc40 非 deleted 行(修改面)照走通用执行器。写面唯一入口=TdiwCases.deleteTc40Logical
        // (jdbc UPDATE bae_void='1'·DDL=scripts/ddcp349/349_ddl_tc40_bae_void.sql)。
        if (code == "REQ-3e6e79c35b0f4713bd5a8046b169d25b" && (store == "tc40Store" || store == "tc40Store_1")) {
            val delRows = rows.filter { it["__state"] == "deleted" }
            if (delRows.isNotEmpty()) {
                val ids = delRows.map { it["atc400"]?.toString() }
                if (ids.any { it == null || it.isBlank() })
                    return mapOf("error" to "deleted 行缺 atc400", "code" to -30001)
                // 计数如实=UPDATE 实际命中行(345 W1n 课)
                val ndel = (tdiwCases.deleteTc40Logical(ids.filterNotNull())["deleted"] as? Int) ?: ids.size
                val rest = rows.filterNot { it["__state"] == "deleted" }.map { row ->
                    if (row["__isNew"] == true && row["__state"] == null)
                        row + mapOf("__state" to "new") else row
                }
                if (rest.isEmpty()) return mapOf(
                    "interaction" to code, "store" to store,
                    "inserted" to 0, "updated" to 0, "deleted" to ndel)
                val r2 = updateExecutor.execute(store, rest,
                    body["aae011"]?.toString() ?: body["bae011"]?.toString())
                return mapOf("interaction" to code, "store" to store,
                    "inserted" to r2.inserted, "updated" to r2.updated,
                    "deleted" to r2.deleted + ndel)
            }
        }
        // az 自定义用例路由 (bean.method → AzCases)
        val azRoute = when ("${spec.bean}.${spec.method}") {
            // 单512: 三支经办=顶层 body["aae011"] 透传(修前 AzCases '9999' 占位·单494 :592/单508 刀①/单509 刀②④ 同族形·全池清零终态)
            "azaa_azaaService.update" -> { val r = azCases.saveUnitTree(rows.first(), body["aae011"]?.toString()); return mapOf("interaction" to code, "saved" to r) }
            "azaa_azaaService.doSave" -> { val r = azCases.saveContact(rows.first()); return mapOf("interaction" to code, "saved" to r) }
            // 单516: azab/azbb 两支增 017/019/020 三键透传(ab06/ac06 无 aae022 列考据)
            "azab_azabService.update" -> { val r = azCases.auditUnitUpdate(rows.first(), body["aae011"]?.toString(),
                body["aae017"]?.toString(), body["aae019"]?.toString(), body["aae020"]?.toString()); return mapOf("interaction" to code, "audited" to r) }
            "AzbaSave.save" -> { val r = azCases.savePerson(rows.first()); return mapOf("interaction" to code, "saved" to r) }
            "AzbaService.changeJbxx" -> {
                // 345 批 T2 store 分派: 旧 tab2del/tab3del 同码 REQ-azba_cont-ac01Store-Save
                // 但 body store=ac0dStore/ac0bStore（azba_cont.js tab2delButtonEvent/tab3delButtonEvent
                // setInteraction 同码+deleteSelectedRows+save·亲读实录 work/ddcp345/345_kanA_waveA.log【3】
                // :392/:417 实锚）→按 body store 分派: ac01Store=主保存（旧 AzbaService.changeJbxx
                // :121-208 只处理 ac01Store·亲读实录【20】）; ac0d/ac0b=基类通用 POJO 删改
                // （旧 changeJbxx 不触 ac0d/ac0b=AzbaService.java :121-208 实锚·新侧通用执行器等价=
                // 物理删忠实·ac0d/ac0b 列改造候选记清单后续波次）。本码 spec.method=changeJbxx≠
                // "update"→不能落通用 fallthrough（:680 method 门）→ac0d/ac0b 支就地走执行器
                // （__isNew→__state:new 翻译与 fallthrough 同形）。
                if (store == "ac01Store") {
                    val r = azCases.changeJbxx(rows.first())
                    return mapOf("interaction" to code, "changeJbxx" to r)
                }
                val translatedAz = rows.map { row ->
                    if (row["__isNew"] == true && row["__state"] == null)
                        row + mapOf("__state" to "new") else row
                }
                val r2 = updateExecutor.execute(store, translatedAz,
                    body["aae011"]?.toString() ?: body["bae011"]?.toString())
                val base2 = mapOf("interaction" to code, "store" to store,
                    "inserted" to r2.inserted, "updated" to r2.updated, "deleted" to r2.deleted)
                return if (r2.generatedPks.isEmpty()) base2
                else base2 + mapOf("generatedPks" to r2.generatedPks)
            }
            "AzbaService.doUpdate" -> { val r = azCases.updateLb(rows.first()); return mapOf("interaction" to code, "saved" to r) }
            "azbb_azbbService.update" -> { val r = azCases.auditPersonUpdate(rows.first(), body["aae011"]?.toString(),
                body["aae017"]?.toString(), body["aae019"]?.toString(), body["aae020"]?.toString()); return mapOf("interaction" to code, "audited" to r) }
            "azbd.del" -> {
                val id = rows.first()["aac001"] ?: return mapOf("error" to "缺少 aac001", "code" to -30001)
                val r = azCases.deletePerson(mapOf("aac001" to id))
                return mapOf("interaction" to code, "deleted" to r)
            }
            "azbe.save" -> {
                val r = azCases.mergePerson(
                    (body["h1Aac001"] ?: return mapOf("error" to "缺少 h1Aac001")).toString().toLong(),
                    (body["h2Aac001"] ?: return mapOf("error" to "缺少 h2Aac001")).toString().toLong(),
                    (body["key"] ?: rows.firstOrNull()?.get("aac001") ?: return mapOf("error" to "缺少 key")).toString().toLong())
                return mapOf("interaction" to code, "merged" to r)
            }
            else -> null
        }
        if (spec.method != "update") return mapOf("error" to "非保存交互: ${spec.method}", "code" to -30001)
        return try {
            // 网关翻译层（桥单 155/T7）：前端 __isNew=true 翻译为执行器 __state:"new"——
            // UpdateExecutor 读 __state 缺省 modified（:70），旧写侧 approval.js:106 发
            // __isNew 仅 /validate 识别，新增保存此前落 modified→按主键 update 静默 0 行。
            // 执行器不动，入口统一映射翻译。
            val translated = rows.map { row ->
                if (row["__isNew"] == true && row["__state"] == null)
                    row + mapOf("__state" to "new") else row
            }
            // 登录上下文传递: 新增行审计回填(DC save 框架语义移植, 桥单 dc-audit-backfill)
            val r = updateExecutor.execute(store, translated,
                body["aae011"]?.toString() ?: body["bae011"]?.toString())
            val base = mapOf("interaction" to code, "store" to store,
                "inserted" to r.inserted, "updated" to r.updated, "deleted" to r.deleted)
            // 251 第7真发现: insert 回传发号主键——前端按 pk 精确回填新行(替换可被重渲染
            // 劫持的 pk 差集定位), 跨页场景续改不再断流; 老调用方忽略新增字段=加法兼容
            if (r.generatedPks.isEmpty()) base
            else base + mapOf("generatedPks" to r.generatedPks)
        } catch (e: IllegalArgumentException) {
            mapOf("error" to (e.message ?: "参数错误"), "code" to -30001)
        }
    }

    /**
     * 行数据元数据校验。交互码形如 REQ-<page>-<store>-<action>，store 取倒数第二段。
     * body = 行数据（列名→值）；可选 "__isNew"=true 表示新增记录（主键非空校验跳过）。
     * 校验规则/错误码/文案与原系统一致（MetadataValidator）。
     */
    @PostMapping("/{code}/validate")
    fun validate(@PathVariable code: String, @RequestBody body: Map<String, Any?>): Map<String, Any?> {
        val spec = registry.resolve(code)
            ?: return mapOf("error" to "未知交互码: $code", "code" to -30010)
        val parts = code.split("-")
        val store = if (parts.size >= 3) parts[parts.size - 2] else ""
        val meta = metadataRegistry.meta(store)
            ?: return mapOf("error" to "无store元数据: $store", "code" to -30010)
        val result = MetadataValidator.validateRow(body, meta.columns, isNew = body["__isNew"] == true)
        return mapOf(
            "interaction" to code,
            "store" to store,
            "table" to meta.table,
            "valid" to result.valid,
            "code" to result.code,
            "message" to result.message,
        )
    }
}
