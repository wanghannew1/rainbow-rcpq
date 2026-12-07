# I046-tdhff 提交审核信息查询（B1 第 49 份·231 批·查询域审核信息面·R198）
> **勘误批 u1（232 验收新发现·233 批随落·标注式引号重钉）**：query.js 行号 ±2 漆三处更正——项定位/①段/③段「TABS hff 项（~~:20-:21~~）」→实锚 **:22-:23**（:22 hff 行＋:23 q 行·query.js 152 波/104 波补面插行后引号时点未重钉·grep -n 机械钉三处全过）。**新恒行收编**：引 query.js 行号随批 grep 重钉＋册面插段后行号重钉（232 微漂 t1 之课）。

> 项定位：旧 td/h/ff/ 4 文件（tdhff_cont.jsp 164 行＋tdhff_cont.js 85 行＋双 ds：v_tc90_tb91Store_L/v_tc90_tb91Store_Q **两 ds :17 同 rowSetName V.V_TC90_TB91**〔I035/I063 先例同款同表同行集〕·2 键＋条件 10＋网格 fixed2+header30=32 列＋toolbar export="1"〔:157·有导出键〕·**进页自动查询** page_init :23 doQuery()）｜新工作台 query 页 TABS hff 页签（:22-:23 `{ key:"hff", label:"提交审核信息查询", page:"审批 tdhff_cont", note:"V_TC90_TB91 提交面; audit.js 审核族配套", sort:"aae036", q:"REQ-6f9ea6c45f0c4375ae983c5dfe3afa6a" }`·**q 键真实配置消费非码注**·无 store pin 候选链落 v_tc90_tb91Store_L〔09册 :26 实弹路由列已预登记·API routedTo verbatim 恰合〕）。菜单：统计查询→提交审核信息查询（09册 :26 行 5·05-统计查询.md:71）。worklist 位 47：`{"in":"I046","code":"tdhff","n":1,"title":"提交审核信息查询","risk":"结合部","vols":["07","09"],"rns":["R198"]}`。
> 判定：**部分接（查询腿同号直用·R198 判词域维持×写死过滤未随迁〔09册 §6 行 10 引判有意差异〕＋列族/导出未迁）**——R198 判词本体亲读（盘点表 :209 verbatim `| R198 | 查询面全图(09) | :26 | 一致（行集过滤差异→§6 行10） | 提交审核信息查询(hff) | 结合部 | 批1 |`＋09册 :26 母锚行 5）＝判词域＝查询通路主腿。查询腿亲读：旧 doQuery :51-:68（:61 **写死过滤** `atb911 in ('20','21','23','25','26','27') and aae011='"+getUserInfo()["aae011"]+"' order by atc900`＋:62 useTableAlias(false)＋:63 setInteraction **REQ-6f9ea6c45f0c4375ae983c5dfe3afa6a**＋:64-:67 query 回调绑 grid_1）↔ 新 TABS hff.q **同号直用**（registry page=tdhff_cont.jsp·Q·**stores [v_tc90_tb91Store_L,v_tc90_tb91Store_Q] 两支全族在册**·无 store pin 候选链＝09册 :26 实弹路由列「v_tc90_tb91Store_L/V_TC90_TB91」已预登记＝候选链 safe〔两 ds :17 同 rowSetName V_TC90_TB91 同表同行集〕·API 直击 routedTo store=v_tc90_tb91Store_L **table=V_TC90_TB91 verbatim 恰合**）＋probe217 运行时铁证 `/interaction/REQ-6f9ea6c4…?page=1&pageSize=10&sort=aae036&order=desc` verbatim＋PG 实测 v_tc90_tb91=**98,041 行**（09册 :91 登记 97,926·同步漂 +115 如实记）。×真缺口＝立档 3（②P4×1＋④P4×2）：**②P4 写死过滤未随迁**〔**09册 §6 行 10 已判有意差异（发现 7 主证据·行集变宽）＝引既有裁决非新判**·旧 :61 活全类型收窄 6 类＋aae011=本经办人 vs 新零过滤全类型全经办人·probe217 网格 10 行实数据 atb911=20/21/23 族＋PG 98,041 全量·与 R215 zzz011/I067 parentid 未裁活过滤族异＝**已裁族照裁申报·候隔离月对拍与 I038 同批**〕＋**④P4 列族漂移**（旧 grid_1 32 列〔fixed2: atb911 审核类型/atb912 审核标志＋header30: aac002/aac003/aac012/aac009/atb931/aaa031/zynum/jynum/atc905/atc90c/atc90d/aaa201/aaa101/aaa301/aaa501/aaa121/atb90s/aaa303/aaa601/aaa111/aaa302/atc90l/atb913/aae013/aae019/aae020/aae036/bae019/bae020/bae036〕vs 新默认勾选 12/62〔**面板按钮「字段(12/62)」probe217 截图 verbatim·API cols_n=63 一列微漂如实记两数并存**·元数据序前 12=atc900/aac002/aac003/aae00a/aac012/atc90l/baz001/baz002/atb910/atb91z/atb911/atb912·probe217 截图两行式表头 12 列实拍〕＝**交集 6**（atb911/atb912/aac002/aac003/aac012/atc90l）·旧 26 列新默认族无·新默认 6 列旧网格无（atc900/aae00a/baz001/baz002/atb910/atb91z）·I038/I051 ④P4 同款口径）＋**④P4 导出腿未迁**（旧 toolbar export="1" :157·新 TABS hff 无导出键〔probe217 btns「查询/清条件/字段(12/62)/高级条件」实拍〕·**09册 hff 节未登记导出挂账＝本册新立档**·tdhm HQL 明文导出族〔05卷:58 注入面〕同源候考据·弱件）。×⑤1＝排序形变（旧 order by atc900 :61 vs 新 sort=aae036&order=desc·§6 行 4 已列 tdhff atc900 全局工作台化口径）＋**进页自动查询形变**（旧 page_init :23 doQuery() 进页即查＝probe217 reqs `POST /rcpq/ria_pojo.do?method=action&` 铁证〔interactionId 在 POST body·patch 捕 URL 故 REQ 码不现于 URL·如实记〕＋gridRows 9 有数据 vs 新 lazy-load 点击页签才查）＋条件族 10→通用形制（旧 10 条件：atb911 codelist/atb912 codelist/atb931 like/aab00e codelist/aae036 >=/aae036_1 <=/aac002 like/aac003 like/aae00a/**aaa031 QS 三列 popup**〔qs_aa03 aaa031/aaa032/aaa033·:102·I067 azad 同款〕）＋旧缺陷文案/头注释不搬（头注释 :1-:10「员工变更审核/tdbd_cont.js」系**复制残留**＝223 窗课「页头注释系本页自述非映射凭据」同款如实注记勿作映射凭据）。×⑥死组＝cont :52-:60 注释死 9 行（旧 atb913 过滤＋tb91Store_grid 旧条件块·**「leader 分支已注释」＝09册 :89 verbatim 恰合**）〔申报不占行〕。
> ③.9 计数：②1④2⑤1＝**4 行**（立档 3·⑥死组申报不占行）。

## ① 项定位（三证）

- 旧：td/h/ff/ 4 文件（2 ds＋cont jsp/js·文件名层 find 全域 *tdhff* 仅此 4 文件＝集外零）。菜单登记：09册 :26（行 5）＋05-统计查询.md:71。
- 新：query.js TABS hff 项（:22-:23）＋00-总表＋00b。
- 双副本：rainbowpq/work/rcpq_backup_20261126_pre_fresh（228 裁准形制·diff 留痕见 ⑩）。

## ② 旧系统全链（probe217 实拍·写键全不点）

**connect 4 条全录**（tdhff_cont.js page_init :11-:24）：btn_query_1 onClick doQuery :14＋btn_reset onClick doReset :15＋jsid_aaa030_1 onSelect doSelectAa03_1 :16＋onClear doClearAa03_1 :17＝**4 条全活**（:21 form_atb912 预填 '2'＋**:23 doQuery() 进页自动查询**）。**键族 2 键**（jsp 实拍）：btn_query_1「查询」:114＋btn_reset「清空条件」:115。**probe217 实拍**（work/probe217_live.json＋p217_old_tdhff.png）：btns 2 verbatim「查询/清空条件」＋labels 10＋flds 39＋gridRows 9（骨架口径·215 课②·有数据渲染）＋funcs doQuery/doReset/page_init 全 function（doQuery1/openDialog undefined＝探针名单模板族）＋**reqs `POST /rcpq/ria_pojo.do?method=action&`＝进页自动查询运行时铁证**（旧交互通道 POST·REQ 码在 body 如实记）＋gearcache 字典 POST 多支（atb911/atb912/aab00e/aac012 codelist 加载）＋pgerr 0。腿锚：doQuery :51-:68 全录（:61 写死过滤＋:62 useTableAlias(false)＋:63 REQ＋:64-:67 回调绑 grid_1）；doSelectAa03_1 :28-:34＋doClearAa03_1 :35-:38＝QS 三列 popup 配套；doReset :80-:83。**条件族 10 字段**（jsp :36-:102）：atb911 审核类型＋atb912 审核标志〔js :21 预填 '2'〕＋atb931 like＋aab00e 组别＋aae036 提交经办日期 >=/aae036_1 至 <=＋aac002 like＋aac003 like＋aae00a 职工号＋aaa031 险金户头名称 QS popup（qs_aa03 三列 :102）＝全可选无必录门。**列族 32 列**（jsp :121-:155）：fixed 2＋header 30＋**toolbar export="1" print="0" :157＝有导出键**·selection multiple。

## ③ 新侧全链（query.js TABS hff 键级·probe217 实拍）

TABS hff 项 :22-:23 verbatim（key hff/label 提交审核信息查询/page 审批 tdhff_cont/note V_TC90_TB91 提交面; audit.js 审核族配套/sort aae036/q REQ-6f9ea6c4…·无 preset 无 save 无 store pin）＋通用网格动态列（字段(12/62)）＋wb-pager＋通用组合条件行。**probe217 实拍**（p217_new_hff.png）：tabhit true＋rendered true＋reqs 铁证 `/interaction/REQ-6f9ea6c45f0c4375ae983c5dfe3afa6a?page=1&pageSize=10&sort=aae036&order=desc` **verbatim**＋网格真渲染默认 12 列两行式表头实拍（atc900/aac002/aac003/aae00a/aac012/atc90l/baz001/baz002/atb910/atb91z/atb911/atb912）＋10 行实数据（atb911=20/21/23 族）＋btns「查询/清条件/字段(12/62)/高级条件」＋pgerr 0。**API 直击**：routedTo=LemisBusinessMgrPoJo.query·store=v_tc90_tb91Store_L（候选链落首 store·两 ds 同 rowSetName safe）·**table=V_TC90_TB91 verbatim**·cols_n=63。registry/interactions.json：REQ-6f9ea6c4（page=tdhff_cont.jsp·Q·query·stores 两支全族）一码在册＝新侧消费（q 键）·无他码（页面无写腿无弹窗＝registry 零备码）。

## ④⑤ R198 判词复核段（判词域＝查询通路主腿·分域注「行集过滤差异→§6 行10」亲读单列）

- **判词本体两处亲读**：盘点表 :209 verbatim（见判定段）；09册 :26 母锚 verbatim（行 5）＝`| 5 | 提交审核信息查询(hff) | td/h/ff/tdhff | 提交审核信息查询（05-统计查询.md:71） | v_tc90_tb91Store_L→V_TC90_TB91（v_tc90_tb91Store_L.ds.js:17） | REQ-6f9ea6c4…（tdhff_cont.js:63） | v_tc90_tb91Store_L/V_TC90_TB91 | 一致（行集过滤差异→§6 行10） |`。
- **判词「一致」落点三锚亲读复核维持**：①REQ 码＝doQuery **:63** 与母锚「tdhff_cont.js:63」verbatim 恰合＋新 TABS hff.q 同号直用＋probe217 运行时 URL 铁证；②store＝v_tc90_tb91Store_L→V_TC90_TB91（v_tc90_tb91Store_L.ds.js :17 rowSetName V.V_TC90_TB91 verbatim 亲读＋v_tc90_tb91Store_Q.ds.js :17 同 rowSetName＝双 ds 同实体）；③实弹路由＝母锚实弹列「v_tc90_tb91Store_L/V_TC90_TB91」与 API 直击 routedTo verbatim 恰合（候选链落首 store safe）。
- **分域注「行集过滤差异→§6 行10」原文亲读**（231 单 §一.甲 亲读义务）：09册 §6 行 10 verbatim＝`| 10 | hff 写死过滤 | \`atb911 in ('20','21','23','25','26','27') and aae011=本经办人 order by atc900\`（tdhff_cont.js:61，全员生效） | 无（全类型全经办人可见，97,926 行） | 有意差异（发现 7 主证据；行集变宽） |`。旧源亲读恰合（:61 活·:52-:60 旧块注释死＝「leader 分支已注释」09册 :89 verbatim）。**判明＝行集过滤差异系 09册 已判「有意差异（发现 7 主证据）」非未裁活过滤候选**（与 R215 zzz011/I067 parentid 未裁族判明口径异）——本册立档引既有裁决（②P4）＋照 R200/R291 分域判词口径判词域外分记·严禁吞进「一致」亦不越域扩面。**PG v_tc90_tb91=98,041**（09册 97,926 同步漂 +115 如实记）。

## ⑥ R 行核销

- **本册核销＝R198**（盘点表 :209 verbatim 见 ④段）——判词「一致（行集过滤差异→§6 行10）」两半亲读复核**维持**＋**worklist 位 47 rns ["R198"] 维持零勘正**。
- 00-总表判定列键级精化＋00b 判定列随精化（231 批）。

## ⑦ 真缺口立档（③.9）

| ③.9 | 池 | 内容 | 锚 |
|---|---|---|---|
| ②P4 | 查询池 | **写死过滤未随迁**〔09册 §6 行 10 **已判有意差异（发现 7 主证据·行集变宽）＝引既有裁决**：旧 atb911 in 6 类＋aae011=本经办人（tdhff_cont.js :61 全员生效·leader 分支已注释 :52-:60）vs 新零过滤全类型全经办人（PG 98,041 全量·probe217 网格 10 行 atb911=20/21/23 族实拍）·候隔离月实弹对拍与 I038 zzz011 同批〕 | tdhff_cont.js :61 verbatim＋09册 §6 行 10 verbatim＋probe217 截图 |
| ④P4 | 界面件池（弱） | **列族漂移**（旧 32 列 fixed2+header30 vs 新默认 12/62〔面板按钮 verbatim·API cols_n=63 微漂如实记〕＝交集 6（atb911/atb912/aac002/aac003/aac012/atc90l）·旧 26 列新默认族无·新默认 6 列旧网格无·I038/I051 ④P4 同款口径） | tdhff_cont.jsp :121-:157 verbatim＋probe217 两行式表头 12 列实拍 |
| ④P4 | 界面件池（弱） | **导出腿未迁**（旧 toolbar export="1" :157·新 TABS 无导出键·09册 hff 节未登记导出挂账＝本册新立档·tdhm HQL 明文导出族〔05卷:58 注入面〕同源候考据） | tdhff_cont.jsp :157 verbatim＋probe217 新 btns 实拍 |
| ⑤1 | —（不立档） | 排序形变（order by atc900 vs sort=aae036 desc·§6 行 4）＋进页自动查询形变（旧 :23 进页即查 vs 新 lazy-load）＋条件 10→通用形制＋QS 三列 popup 未随迁＋头注释复制残留注记（223 窗课） | — |

## ⑧ ⑥死组申报（不占行）

cont :52-:60 注释死 9 行（旧 atb913 过滤＋tb91Store_grid 旧条件块·旧 store 名 tb91Store_grid 在本卷 ds 无＝注释死恰证）＋头注释 :1-:10「员工变更审核/tdbd_cont.js」复制残留（223 窗课如实注记·勿作映射凭据）；:62 useTableAlias(false) 活调用如实记。

## ⑨ probe217 运行时一证（只读·写键全不点）

verdict=true·证据 work/probe217_live.json＋p217_old_tdhff.png＋p217_new_hff.png：旧 tdhff（8091·JSESSIONID 注入）：btns 2 verbatim「查询/清空条件」＋labels 10＋flds 39＋gridRows 9＋reqs `POST ria_pojo.do?method=action&` 进页自动查询铁证＋pgerr 0（2 键全读面·无写键）。新 8080 点击页签法 #tab-hff（213d 课）＋渲染完成课（t1 落实）：tabhit true＋reqs 铁证 verbatim＋网格真默认 12 列两行式表头＋10 行实数据＋字段(12/62)＋pgerr 0。**PG 实测**：v_tc90_tb91=**98,041**（09册 97,926 同步漂+115）·tc93=**180 列**（t1 分母双证复核维持）。**探针课两录（231 批新增）**：①`python3 -I` 排除 ~/.local site-packages（216 课延续·probe 自建脚本普通 python3）；②**旧交互通道 POST 形制**＝ria_pojo.do?method=action·REQ 码在 POST body（patch 捕 URL 截 200 故 REQ 码不现于 URL·reqs_hit 按码过滤旧侧会假阴·按 action POST＋gridRows 渲染佐证）。

## ⑩ 错配专条＋三层存活性＋双副本

错配专条六组全过（grep_exit 真值经文件重定向）：①tdhff 卷 grep PCRE `tdhaa|tdhac|tdhb|tdhcc|tdhdd|tdhc(?!f)` **零命中**（work/mg_hff_fam.txt exit=1·h 家族六卷互锁）；②tdhaa 卷反向 grep PCRE `tdhff|tdhac|tdhb|tdhcc|tdhdd|tdha(?!a)` **零命中**（work/mg_haa_fam.txt exit=1·tdhaa↔tdha 一字差双向互锁）；③tdhaa 卷 grep `azaa` **零命中**（work/mg_haa_azaa.txt exit=1·I081 附件域勿吸）；④tdhff 卷 grep 审核操作链锚 `checkPass|doConfirm|tdbPass|auditCommit|REQ-…(save|update|pass|confirm)` **零命中**（work/mg_hff_audit.txt exit=1·查询域只读承诺·vols 07 审核操作域勿吸）；⑤word-boundary 全域 `grep -rlnw "tdhff"` **零命中**（work/mg_hff_oob.txt exit=1＝全域内容不含字面·集外零＋自身卷内容亦零〔自述不含 tdhff 字面·文件名层 find 全域 *tdhff* 仅 td/h/ff/ 4 文件坐实归属单一〕·**与 229 批 tdhc 形制差如实记：tdhc 卷内容自含字面·tdhff 卷不自含**）；⑥word-boundary 全域 `grep -rlnw "tdhaa"` **零命中**（work/mg_haa_oob.txt exit=1·同款形制）。三层：键层＝probe217 旧 2 键/新 4 键实拍；connect 层＝4 条全活＋:52-:60 注释死申报；REQ registry 层＝REQ-6f9ea6c4 stores 两支全族在册实查＋q 键实文亲读＋probe217 运行时 URL verbatim＋API 直击 table=V_TC90_TB91。双副本：rainbowpq/work/rcpq_backup_20261126_pre_fresh/pages↔lemis/pages `diff -rq` ff 卷 IDENTICAL 0 diff（**4=4 文件**〔cont jsp/js＋2 ds·231 批实测勘正：初稿误记 3=3 漏计双 ds〕·228 裁准形制）。
