package com.jlrc.rcpq.web

import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

/**
 * 异议处理查询面（W6 前端, 配合 PKG_保险人员增减.PRC_异议处理/异议离职同步/医保异议同步）。
 * 页码 wb-dsf-tip: tdcf(44) 反馈侧 · tdcg(45) 转入侧 · tdcad 医保异议同步入口。
 * 只读; 旧系统 tdcf/tdcg doQuery 首步隐式跑 PRC_异议离职同步(前端包装为查询前触发)。
 */
@RestController
@RequestMapping("/wb/yy")
class YyViewController(private val jdbc: JdbcTemplate) {

    /** TC90_YY 异议列表(状态过滤可组合; 旧默认条件恒挂四支实文勘正见下注释)。 */
    @GetMapping("/list")
    fun list(@RequestParam(required = false) backsign: String?,
             @RequestParam(required = false) insign: String?,
             @RequestParam(required = false) cbsign: String?,
             @RequestParam(required = false) safesign: String?,
             @RequestParam(required = false) bae011: String?): List<Map<String, Any?>> {
        // 旧默认条件恒挂形实文勘正(修前注释「旧 tdcf 条件=cbsign='2' AND bae011=经办」系
        // 非领导支简化转述——四支全形回源: tdcf_cont.js doQuery :21 非领导=`cbsign='2' and
        // bae011='<aae011>'`/:23 领导=仅 `cbsign='2'`; tdcg_cont.js doQuery :21 非领导=仅
        // `bae011='<aae011>'`(无 cbsign)/:23 领导=无默认条件(裸 createCondition(form_1))。
        // 新页=tdcf+tdcg 合并面: cbsign 改可选过滤(旧 tdcf 恒挂'2'域+tdcg 无 cbsign 限制
        // 两语义并集)·bae011 改「仅本经办」选择性加入=页载有意差异既有案(参保异议赋值写
        // 入的是户头经办 AB01.BAE011·按经办隔离会自锁·yy.js load 注释)。
        // 单498(h): 撤 `tc90yyid >= 10000001` 硬编码地板——地板下真实域在役异议数据全部
        // 不可见(f9 β 亲读坐实·PG 实拍 2026-12-24 双端: .70 6530 行全带 1135..19732 内/
        // 本地 6678 行=带内 6529+19733..1e7 带 149·1152 课序位地板勿作业务谓词)。
        // LIMIT 200 同撤=自加帽勘正(单301 T1.2 同族: 旧 POJODS REQ 全量行集, tc90_yyStore_
        // grid.ds.js order:""·撤地板后 LIMIT 200 仍截 6529 真实域行至 45=缺陷半修)。
        // ORDER BY DESC→asc=旧形回位: tdcg_cont.js :24 setOrder("tc90yyid asc") verbatim·
        // tdcf 无显式序(DS order:"" 自然序实效 asc)。
        // 单498(i): SELECT 补 aae136(修前列域无=前端列显面板 aae136__ts 勾选后列头在值恒空
        // ·β 库内 aae136 非空 3558 行实拍)——前端 tsFmt(yy.js :97)剥 __ts 后缀读 row.aae136
        // 原键=wire 带原键即通(aae036 同族已在证)。
        // 单399 供数硬门二批: 补旧 tdcf 异议网格列域(zynum/aaa031/atc905/atc90c/atc90d/
        // aaa201/aae019/aae036) — 只读扩列: 零 DDL/零写路径/同步表不受影响, 响应只增键(迁移影响分析)。
        var sql = """SELECT tc90yyid, safesign, aae002, atc900, aac001, aac003, aac002,
                            atb930, atb931, aab004, aaa310, aaa020, aaa021,
                            backsign, insign, cbsign, aae013, aae011, aae111,
                            zynum, aaa031, atc905, atc90c, atc90d, aaa201, aae019, aae036, aae136
                     FROM tc90_yy WHERE TRUE"""
        val args = mutableListOf<Any>()
        if (!backsign.isNullOrBlank()) { sql += " AND backsign=?"; args += backsign }
        if (!insign.isNullOrBlank()) { sql += " AND insign=?"; args += insign }
        if (!cbsign.isNullOrBlank()) { sql += " AND cbsign=?"; args += cbsign }
        if (!safesign.isNullOrBlank()) { sql += " AND safesign=?"; args += safesign }
        if (!bae011.isNullOrBlank()) { sql += " AND bae011=?"; args += bae011 }
        return jdbc.queryForList("$sql ORDER BY tc90yyid", *args.toTypedArray())
    }
}
