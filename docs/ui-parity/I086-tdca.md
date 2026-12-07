# I086-tdca 员工社保报增申请（B1 第 41 份·223 批·报增域·**返工版**）

> 项定位：旧 td/c/a/tdca_cont.jsp＋tdca_dialog_{import,knbj,modify}.jsp＋14 ds（cont 716 行·22 文件）｜新工作台 **report 页签 a「社保报增」**（report.js KINDS[0] :26-27 `{key:"a", label:"社保报增", page:"五险一金 tdca_cont", flag:"1", param:"aaa020", gen:"PRC_社保人员增减", emp:"PRC_社保报增员工"}`·077 桥单 B7-4 波交付面）＋hz.js push=合同推导补充路（hz 页 M2·回盘域非本册主面）。菜单：人才派遣管理→员工异动/补退费管理→员工社保报增申请（00-总表 :140·00b :64·R007）。
> **返工申报（本批如实记）**：初判误挂 hz 页签（凭 hz.js :1-4 头注释「名册由合同推导推送 TC9W」错配）——probe213e/f 补拍 report 页 a 页签实弹＋report.js :1-15 头注释亲读定谳＝**主面对应系 report.js a 页签**（头注释 verbatim「七险种报增/报减申请页(五险一金 **tdca 社保增**/…)」·00-总表原登记「report.js:2(码注×7)」系对的·00-总表 :140 本批已改回 report.js 口径＋hz=补充路注）。课＝引点单必读正文（hz.js 头注释系 hz 页自述非 tdca 映射凭据）＋00-总表既有登记系 077 波验收过的面勿轻翻。
> 判定：**已接（生成/员工查询/名册查询/报增员工四腿同号直用·R007 判词「一致」亲读维持）**——R007 母锚＝01册 对照表行 7 verbatim（01-新签报增链.md :149）：`| 7 | 报增名册生成 | tdca 生成 TC9W+L901-912 月锁 | hz/push[HzController:45, 锁:50-63 忠实]+PRC_社保人员增减[TdInsuranceStaffCases:1769] 双路 | 一致 |`——判词本体亲读满足且新侧四腿实文复核：①生成腿 gen(k) :70-86＝api.proc("PKG_保险人员增减.PRC_社保人员增减" {aaa030, aae002, flag:"1", aae011, aaa020})＝旧 doCreate :493 paraIn [aaa030_bz, aae002, "1", aae011, aaa100] **五参逐位对齐**（第三参 flag "1" verbatim·第五参旧 aaa100 vs 新 aaa020 形变如实记·tip :169 自述「旧页面传名册行 aaa100, 同属12位」在册）＋两守卫（先选险金户头/业务年月 6 位正则 :72-73＝旧 form_1.validate 必录门等值）＋proc 本体 PRC_社保人员增减 五参同构（TdInsuranceStaffCases.kt :1765-1780 TdInsSbZjProc·同名直调注册逐字）；②员工表查询腿 loadTc90 :59-69＝REQ-tdca_cont-tc90Store-Q＋显式 store tc90Store **同码直用**（probe213f 实弹 rows=10＋foot 共 53017 条＝PG tc90 全量恰合〔219 批 v_tc90_dzh2 53,001 同源视图差 16 自洽〕）；③名册查询腿 loadGrid :87-99＝REQ-tdca_cont-tc9wStore-Q＋store tc9wStore_grid **同号直用**＝旧 doQuery :553 跨 store 码 verbatim；④报增员工腿 emp(k) :96-110＝PRC_社保报增员工 同名直调＝旧 doGy :79-89（paraIn [atc900, aae002, aaa030, aaa100, aae011] 亲读·前二三五参逐位对齐＋第四参 aaa100→aaa020 形变同族如实记）。×有意差异＝生成后自动 loadGrid（旧 :510 提示手动点【查询已生成报增名单】＝UX 增强如实记）＋107 单返工 aaa020 表单属地下拉＋12 位默认 verbatim（report.js :13-15 头注释「旧 tdca_cont.js resetForm 硬编码 12 位 '220100000000' 默认」考据对齐在册）＋hz.js push 合同推导补充路（L901-912 月锁忠实 :50-63·01册 行 13 锁粒度有意差异在册）＋atc9w8='9' 作废逻辑删除（铁律 8 正当）＋INVALID 死包重建双轨（PKG_保险人员增减 BODY=INVALID DbStatus 2026-12-08 实跑＋运行时证据卷 18+insure.js W6+卷 50〔I118 册同族〕）。×真缺口＝**4 挂账键 disabled**（确认可报盘＋过月撤销/批量修改/导入合键·tip 自述「9 件清单随回执·整键待核发后接线」＝077 波已知挂账面如实记）＋导出族 5 键＋修改/已申报/未申报/跨年补缴名单/转入/第二面板 4 键未迁（键族收窄④弱）＋名册面列收窄（④弱）＝立档 2。×⑥死组＝:22/:23 同 id 双挂＋:30 注释死申报不占行。
> ③.9 计数：①1④2⑤1＝**4 行**（⑥死组申报不占行·立档 2 全池④弱）。

## ① 项定位（三证）

- 旧：td/c/a/ 22 文件（cont.jsp/js 716 行＋dialog_{import,knbj,modify}＋tc9wStore_grid/l/q/query＋tc90Store＋v_tc90_xzsbStore＋tc08Store＋tc9w_bp03Store 等 14 ds）。菜单登记：01册 :149 R007 母锚 verbatim（对照表行 7）。
- 新：report.js KINDS[0] a 页签（:26-27 verbatim·头注释 :1-15「五险一金 tdca 社保增」＋通道注释「生成名单=PRC_五险种人员增减(bc63 后端 e2e 五险种全绿); 报增员工=PRC_四险种报增员工; 网格=QueryExecutor(tc90Store/tc9wStore_grid 显式 store 兜底)」＋077 桥单 B7-4＋107 单返工 :13-15）＋00b :64（已接·R007·report.js 页签登记维持）＋00-总表 :140（本批改回 report.js 口径）。
- 双副本：td/c/a/ `diff -rq` **IDENTICAL 0 diff**（src/main/webapp/pages↔work/rcpq_backup_20261126_pre_fresh/lemis/pages·22 文件）。

## ② 旧系统全链（probe213 实拍·写键全不点）

**18 键定义＝probe 实拍 10 可见＋8 隐藏恰合**：可见 10 键 verbatim（jsid_create「生成报增名单」/btn_query「查询已生成报增名单」/btn_reset「清空条件」/jsid_export「导出新参保」/jsid_export1「导出续保」/jsid_export2「增员申报表」/jsid_export3「新系统增员报盘」/jsid_do「已申报」/jsid_undo「未申报」/jsid_knbj「跨年补缴名单」）；隐藏 8 键（jsid_modify「修改」/jsid_import「批量修改」/jsid_commit「确认可报盘」/btn_gycx「过月撤销」/btn_query1「查询」/btn_reset1「重置」/btn_gy「社保报增员工」/jsid_in「转入」＝第二面板 display:none＋操作门控族·jsp :138-148 定义在册）。**7 条件** verbatim（社保年月 aae002/身份证号码 aac002/险金户头名称 aaa031 QS/是否当月 aae013_1→atc904/社保参保属地 aaa030 tree/是否参加省医保 ifsyb/申报状态 atc9w2）。**必录门实弹**：dijit onClick 直呼 btn_query→「请校验必录项！」alerts 捕获（probe213b_live.json·doQuery :520 form_1.validate() 门实证）。foot 本页共0条＝**无自动查询 safe**。funcs 19 全 function。腿锚：doCreate :473-515（:493 PRC_社保人员增减 paraIn [aaa030_bz, aae002, "1", aae011, aaa100] verbatim＋:510「报增名册生成成功，请点击【查询已生成报增名单】进行查询！」）；doQuery :518-577（:535 硬条件 `atc9w1='1' and aae002=… and aaa030=…`＋:548 order by atc9w0 asc＋:553 **REQ-tdca_cont-tc90Store-Q 挂 tc9wStore_grid 跨 store 码**）；doGy :79-89 PRC_社保报增员工 paraIn [atc900, aae002, aaa030, aaa100, aae011] verbatim（cat -n 实钉）；doRevoke :111 PRC_社保过月撤销/doCommit :266 PRC_社保增减确认。

## ③ 新侧全链（report.js a 页签键级·probe213e/f 实拍）

a 页签 5 键族实拍（btns verbatim）：**查询合同**（loadTc90→REQ-tdca_cont-tc90Store-Q store tc90Store·**probe213f 点击实弹 rows=10＋foot 共 53017 条**＝PG tc90 全量恰合·tip note「GET REQ-tdca_cont-tc90Store-Q (tc90Store 共表, 每页 10 行)」verbatim）；**生成名单**（gen(k) 五参 :70-86·写键不点·tip verbatim「107 单返工后真数据可命中」）；**报增员工**（emp(k) :96-110·:disabled=!st.tc90sel·写键不点·tip 自述 aaa100 形变）；**确认可报盘**（**disabled 挂账键**·tip「PRC_COM_TC9W 在册但配套增减确认 proc 缺(9 件清单随回执)——整键待核发后接线」＝旧 doCommit :266 PRC_社保增减确认对应挂账）；**过月撤销/批量修改/导入**（**disabled 合键**·tip「增减确认/过月/过月撤销 3 proc 本险种缺; 批量修改/导入=旧端映射 Q 无独立后端」＝旧 btn_gycx doRevoke :111＋jsid_modify/jsid_import 对应挂账）。**双网格**：合同(TC90) 6 列（atc900/aac003/aac002/atc90a/atb930/aae100·双语表头）＋名单(TC9W) 6 列（atc9w0/aac003/atc9w1/aae002/atc9wp/atc9wq·gen 成功后自动 loadGrid）。条件三件：险金户头 el-select(/aaa030s)＋业务年月 el-date-picker 预置当前月（onMountedAll yyyyMM）＋参保属地下拉(/wb/districts·12 位·107 返工)。深链接 ?tab=report&sub=a 在册（onMountedAll :131-132）＋页签切换 KINDS 七险种同构。

## ④⑤ R007 判词内容锚亲读＋铁律 1 双轨＋返工考据课

- **判词内容锚亲读满足**：01册 行 7 三列（旧=tdca 生成 TC9W+L901-912 月锁·新=hz/push+PRC 双路·判定=一致）——旧侧 doCreate :493 PRC_社保人员增减 直调＋L901-912 月锁实文（**BODY=INVALID 在册**＝铁律 1 双轨：运行时证据＝写入重放战役卷 18＋insure.js W6+卷 50〔I118 册 §④ 同族先例 verbatim〕）；新侧判词「双路」＝PRC proc 腿（report.js gen 直调＋TdInsSbZjProc :1769 同构）＋hz/push 推导腿（HzController :45-63 月锁忠实）两路并存在册——判词维持。锁粒度有意差异行 13 verbatim 在册。
- **返工考据课（本批如实申报）**：初判凭 hz.js :1-4 头注释错挂主面→probe213e/f 补拍＋report.js :1-15 头注释亲读翻案。课＝①引点单必读正文（页头注释系本页自述非映射凭据·hz 页自述域=回盘族）②00-总表既有判定列系前波验收面（077 B7-4）勿轻翻——翻案须实文＋实弹双证。

## ⑥ R 行核销

- **本册核销＝R007**（盘点表 :18 verbatim `| R007 | 新签报增(01) | :149 | 一致 | 报增名册生成 | 结合部 | 批1 |`）——锚 :149＝01册 对照表行 7 报增名册生成＝本域生成腿。判词「一致」亲读维持（④段三列互洽＋新侧四腿实文复核）＋键级残缺口④弱 2 行本批新立（判词落点=生成腿语义·残键族系判词域外如实分记）。
- 00b :64 维持（report.js 页签登记本系对的）；00-总表 :140 判定列本批键级精化＋**改回 report.js 口径＋hz=补充路注**（初判误挂已返工如实注）。

## ⑦ 真缺口立档（③.9）

| ③.9 | 池 | 内容 | 锚 |
|---|---|---|---|
| ④P3 | 界面件池（弱） | **键族挂账收窄**（确认可报盘＋过月撤销/批量修改/导入 4 键 disabled 挂账〔tip 自述 9 件清单随回执＝077 波已知面〕＋导出族 5 键 doPrint/doExport/doExport1/doExport3/:23 死挂＋修改/已申报/未申报/跨年补缴名单/转入/第二面板 4 键未迁·旧 18 键 10 可见 vs 新 2 活键＋1 条件活键＋2 挂账键） | probe213e btns＋report.js :165-:174 verbatim |
| ④P3 | 界面件池（弱） | **名册面列收窄**（旧 tc9wStore_grid.ds.js 87 列全族〔网格显示列子集·旧面列头未 probe 实拍如实记〕vs 新名单面 6 列 atc9w0/aac003/atc9w1/aae002/atc9wp/atc9wq） | ds.js 87 label＋probe213e headCols |
| ⑤1 | —（不立档） | 生成后自动 loadGrid（UX 增强）＋aaa100→aaa020 形变（tip 自述在册）＋hz 补充路＋107 返工 verbatim＋INVALID 重建双轨＝有意差异申报如实记 | — |

## ⑧ ⑥死组申报（不占行）

tdca_cont.js :22 活挂 jsid_export2→doPrint＋:23 注释死 jsid_export2→doExport2 **同 id 双 connect 错位**（label「增员申报表」实挂 doPrint＝打印面非导出面·旧缺陷面如实记不搬）；doSelectAa03/doClearAa03 :30 注释死族；debugger 残迹域如实记。

## ⑨ probe213/e/f 运行时一证（只读·写键全不点）

verdict=true：旧 tdca 主面（**18 键 10 可见 8 隐藏 verbatim＋7 条件＋必录门「请校验必录项！」dijit onClick 实弹弹出＋foot 共0条无自动查询 safe＋funcs 19 全 function**·写键 jsid_create/jsid_commit/jsid_do/jsid_undo/jsid_knbj/jsid_in 全不点）；新 8080 `?tab=report`＋页签点击法 a（probe213e）：5 键族＋双网格 6+6 列头 verbatim＋rows=0（查询合同为手动读键形制非缺陷）＋pgerr 0；**probe213f 查询合同读键实弹：rows=10＋foot 共 53017 条**＝PG tc90 全量恰合＋pgerr 0（写键 gen/emp/确认/过月/导入全不点）。**探针课三录**：①dijit 键 el.click() 不触发 connect→dijit registry.byId(id).onClick() 直呼＝209 课第三犯（probe213b 修正）；②深链接 ?sub= 赋 st.tab 不触发 el-tabs @tab-change→pane 空＝探针姿势非缺陷（probe213d 点击页签法修正·probe208「sub=tdaa grid 12 行」条目系全页行计数=tdga 参数族非 tdaa 面数据·如实申报）；③REQ 请求监听 fetch/XHR **双 patch 才全**（probe213f 只 patch XHR 致 reqs 空·probe213d 双 patch 形制为准·本册 REQ 同号直用以代码实文＋213d 同族铁证为准）。证据＝work/probe213_live.json＋probe213b/e/f_live.json＋work/tdca_live.png＋tdca_query2.png＋new8080_report_a_tab.png＋new8080_report_a_query.png。

## ⑩ 错配专条＋三层存活性

tdca 卷 grep `tdac\b\|tdab\b`（词边界防自吸）**零命中**；三卷 grep `azaa\|azab\|azba\|azbb` 零命中。三层：键层＝probe 旧 18 键全实拍＋新 5 键族实拍（2 活＋1 条件＋2 挂账 disabled·tip 注记 verbatim）；connect 层＝:22/:30 两处注释死已申报其余活；REQ registry 层＝REQ-tdca 七码（:9076 cont-tc90Store-Q/:9093 哈希码 doCommit :278 用/:9110 cont-tc9wStore-Q/:9139 dialog_import_query 等）registry 全在册＋**两码（tc90Store-Q/tc9wStore-Q）新侧同号直用实文亲读**（report.js :61/:92）＋tc90Store-Q probe213f 实弹。
