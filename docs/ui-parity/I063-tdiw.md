# I063-tdiw 省医保退休补缴（B1 第 46 份·227 批·事项域医保面·R200）

> 项定位：旧 td/i/w/ **7 文件**（tdiw_cont.jsp 104 行＋tdiw_cont.js 126 行＋tdiw_dialog_addmodify.jsp 165 行 **16 字段**＋tdiw_dialog_addmodify.js 77 行＋3 ds：tc40Store/tc40Store_1/tc90Store·**双 tc40 ds 同 rowSetName T.TC40**〔两 ds :17 各自 verbatim＝I035 先例同款同表同行集〕）｜新工作台 **query 页 TABS 配置驱动 iw 页签**（query.js :29 `{ key:"iw", label:"省医保退休补缴", page:"派遣医保 tdiw_cont", note:"TC40 退休补缴行(SERVICE)", sort:"aae036", q:"REQ-b1e29c1de5714354b5dbc9e157872a36" }`·通用网格动态列·**q 键系真实配置消费非码注**〔TABS 数组项→iquery 调用·152 波配置驱动形制〕）。菜单：人才派遣管理→事项管理→省医保退休补缴（00-总表 :117·00b :80）。worklist 位 44：`{"in":"I063","code":"tdiw","n":1,"title":"省医保退休补缴","risk":"结合部","vols":["09"],"rns":["R200"]}`。
> 判定：**部分接（查询腿同号直用×写腿三键＋弹窗腿＋导出腿未迁）**——R200 判词亲读（盘点表 :211 verbatim `| R200 | 查询面全图(09) | :29 | 一致 | 省医保退休补缴(iw) | 结合部 | 批1 |`＋09册 :29 母锚 verbatim「tc40Store→TC40（tc40Store.ds.js:17） | REQ-b1e29c1d…（tdiw_cont.js:32） | tc40Store/TC40 | 一致」）＝判词域＝查询腿。查询腿亲读：旧 doQuery :30-36（getDS("tc40Store_1").createCondition("form_1","")＋setInteraction **REQ-b1e29c1de5714354b5dbc9e157872a36** :32＋tc40Store query→grid_1）↔ 新 TABS iw.q **同号直用**（registry page=tdiw_cont.jsp·type Q·method query·stores [tc40Store,tc40Store_1]·无 store pin→候选链落 tc40Store＝双 ds 同 rowSetName T.TC40 同表同行集 safe·I035 先例同款）＋probe215 运行时铁证 `/interaction/REQ-b1e29c1de5714354b5dbc9e157872a36?page=1&pageSize=10&sort=aae036&order=desc` verbatim。×真缺口＝立档 2（④P3 强×1＋④P4×1）：**④P3 写腿三键＋弹窗腿整域未迁**（新增 doAdd :37-50 弹窗「补缴信息新增」＋修改 doMod :51-74 单选门「请选择一条补缴信息！」＋flag M atc400＋删除 doDel :75-98 confirm「请确认是否删除此条数据。」＋deleteRow＋**REQ-3e6e79c35b0f4713bd5a8046b169d25b** save〔registry update·**deleteRow+update 物理删铁律 8 候选族·隔离月候选**〕＋弹窗 tdiw_dialog_addmodify 16 字段整域：M 支 REQ-26f2b364799842588b187e82d4beb77d :15 载入＋qsSelectAac002 :23-33 tc90Store 选人带出 copyFrom＋xmChange :34-40 四 onChange atc405-408 自动合计 atc409 toFixed(2)＋resetForm :58-66 aae019/020/036 预填＋doSave :67-74 **REQ-0b280d12ad4b4d9f863402ac1ecee592**＋「保存成功。」·registry 四码全在册〔page=tdiw_cont.jsp×2＋tdiw_dialog_addmodify.jsp×2〕**新前端零消费**）；**④P4 导出腿未迁**（doExport :99-126 HQL 明文 select from tc40＋module=tdiw_export＋xls＋「省医保退休补缴」＋specialExport1·**三 if 全拼 aac003 列旧缺陷面如实记不搬**〔:110 aac003 正确/:113 aac002 值错拼 aac003/:116 aab004 值错拼 aac003〕＝tdhm HQL 导出族同款·已裁决安全升级白名单口径）。×⑤1＝进页形制形变（旧点击查询 vs 新 TABS 点击页签自动查询＋sort=aae036&order=desc 通用排序）＋条件族 3→通用形制（TABS 配置驱动全族一致·非 tdiw 专属缺口·tdhm 25→通用同款如实记）＋无 store pin 候选链（同 rowSetName safe）＋旧缺陷文案两处如实记不搬（doDel :96「请选择一条到账信息！」补缴页说到账信息＋弹窗 TitlePane「到账信息」vs dialog 标题「补缴信息新增/修改」）。×⑥死组＝cont :15-19 resetForm 整函数注释死＋dialog :8 btn_add connect 注释死＋:41-57 doAdd 整函数注释死＋:119 tc9wStore_query createCondition 注释死＋**doMod :64 atb976_flag 未定义死分支**（两 js 全域零定义 grep 坐实·if/else 两支同体 doQuery() 行为等效＝申报不占行）。
> ③.9 计数：④2⑤1＝**3 行**（立档 2·⑥死组申报不占行）。

## ① 项定位（三证）

- 旧：td/i/w/ 7 文件（3 ds＋cont jsp/js＋dialog jsp/js·**iw 两字母短码 word-boundary 从严考据**：find 全域 *tdiw* 仅 4 件＋2 ds 全在 td/i/w/＝边界干净）。菜单登记：00-总表 :117＋00b :80＋09册 :29（行 8）。
- 新：query.js TABS iw 项（:29）＋00-总表 :117（本批判定列键级精化）。
- 双副本：rainbowpq git 对象库第二副本（见 I067 册 ①·两目录 17 文件全一致）。

## ② 旧系统全链（probe215 实拍·写键全不点）

**connect 6 条全录**（tdiw_cont.js page_init :2-14）：jsid_query onClick doQuery :5＋jsid_reset onClick doReset :6＋btn_add onClick doAdd :9＋btn_mod onClick doMod :10＋btn_del onClick doDel :11＋jsid_export onClick doExport :12＝**6 条全活**（:15-19 resetForm 注释死·:7/:8 setGridRowClickSelect/setGridPagingSelectOne 框架辅助非 connect）。**键族 6 键**（jsp 实拍）：jsid_query 查询 :61＋jsid_reset 重置 :62＋toolbar btn_add 新增 :92/btn_mod 修改 :93/btn_del 删除 :94/jsid_export 导出 :95。**probe215 实拍**（work/probe215_live.json＋p215_old_tdiw.png）：btns 6 verbatim「查询/重置/新增/修改/删除/导出」＋labels 3 verbatim（姓名/公民身份号码/单位名称）＋flds 28＋funcs=doQuery/doReset/doAdd/doMod/doDel/doExport 全 function＋pgerr 0。腿锚：doQuery :30-36（form_1 条件 3 字段全可选无必录门＝无池②前置门候选）；doAdd :37-50（DialogUtil tdiw_dialog_addmodify.jsp flag A「补缴信息新增」宽 85%）；doMod :51-74（单选门「请选择一条补缴信息！」＋atc400 主键传参 flag M「补缴信息修改」＋:64 atb976_flag 未定义死分支两支同体）；doDel :75-98（confirm「请确认是否删除此条数据。」＋getRS deleteRow＋REQ-3e6e79c3 :83 save＋「保存成功」＋:96「请选择一条到账信息！」文案错挂）；doExport :99-126（HQL 明文＋module=tdiw_export＋:119 tc9wStore_query 注释死＋三 if 全拼 aac003 旧缺陷面）。**弹窗腿**（tdiw_dialog_addmodify.js 77 行）：page_init :3-22（jsid_aac002 onSelect qsSelectAac002 :5＋btn_save doSave :6＋btn_close doClose :7＋:8 btn_add 注释死＋4 onChange xmChange atc405-408 :9-:12＋M 支 :13-18 REQ-26f2b364799842588b187e82d4beb77d atc400 载入 bind＋else resetForm）；qsSelectAac002 :23-33（tc90Store setCondition atc900＋同码 REQ-26f2b364799842588b187e82d4beb77d＋copyFrom tc90→tc40 all〔选人带出〕）；xmChange :34-40（atc405+406+407+408 parseFloat→atc409 toFixed(2) 自动合计）；resetForm :58-66（aae019/aae020 getUserInfo＋aae036 getCurrentDBTime 预填）；doSave :67-74（isModifiedAndValidate＋REQ-0b280d12ad4b4d9f863402ac1ecee592 :69＋「保存成功。」）。**弹窗 16 字段族**（jsp）：aac002 QS 选举＋aac003 readonly＋aac004 性别 readonly＋aab004 readonly＋atc401 补缴基数＋atc402 视同缴费月数＋atc403 实际缴费月数（含转入）＋atc404 补缴月数＋atc405 个人补缴＋atc406 单位补缴＋atc407 公务员补缴＋atc408 大额补缴＋atc409 合计 readonly＋aae013 备注＋aae019/aae036/aae020 readonly＝TitlePane「到账信息」:25（文案错挂如实记）。

## ③ 新侧全链（query.js TABS iw 页签键级·probe215 实拍）

TABS iw 项 :29 verbatim（key iw/label 省医保退休补缴/page 派遣医保 tdiw_cont/note TC40 退休补缴行(SERVICE)/sort aae036/q REQ-b1e29c1de5714354b5dbc9e157872a36·**无 save 键＝写腿零接线**）＝query.js 头注释「配置驱动·通道=GET REQ-Q→QueryExecutor(回填清单自动解析 store, 零新增后端)」形制＋通用网格动态列（localStorage wb.qcols 族）＋wb-pager。**probe215 实拍**（p215_new_iw.png）：tabhit true＋reqs 铁证 `/interaction/REQ-b1e29c1de5714354b5dbc9e157872a36?page=1&pageSize=10&sort=aae036&order=desc` verbatim（TABS sort 字段驱动通用排序）＋pgerr 0（点击页签自动查询＝读操作·写键无）。registry 四码全在册：REQ-b1e29c1d…（page=tdiw_cont.jsp·Q·query·stores [tc40Store,tc40Store_1]＝**新侧消费**）＋REQ-3e6e79c3…（page=tdiw_cont.jsp·Q·**update**〔registry type 标 Q method=update 元数据如实记〕·stores [tc40Store,tc40Store_1]＝零消费）＋REQ-26f2b364799842588b187e82d4beb77d（page=tdiw_dialog_addmodify.jsp·Q·query·stores [tc40Store,tc90Store]＝零消费）＋REQ-0b280d12ad4b4d9f863402ac1ecee592（page=tdiw_dialog_addmodify.jsp·Q·update＝零消费）＝**四码三备一用如实记**。

## ④⑤ R200 判词复核段（判词域=查询腿·单列必备）

- **判词本体两处亲读**：盘点表 :211 verbatim `| R200 | 查询面全图(09) | :29 | 一致 | 省医保退休补缴(iw) | 结合部 | 批1 |`；09册 :29 母锚 verbatim（行 8）＝`| 8 | 省医保退休补缴(iw) | td/i/w/tdiw | 省医保退休补缴（04-事项管理.md:138；派遣医保.md:538） | tc40Store→TC40（tc40Store.ds.js:17） | REQ-b1e29c1d…（tdiw_cont.js:32） | tc40Store/TC40 | 一致 |`。
- **判词「一致」落点三锚亲读复核维持**：①REQ 码＝doQuery :32 setInteraction REQ-b1e29c1de5714354b5dbc9e157872a36 与 09册 :29「REQ-b1e29c1d…（tdiw_cont.js:32）」verbatim 恰合＋新 TABS iw.q 同号直用＋probe215 运行时 URL 铁证；②store＝tc40Store（ds.js :17 rowSetName T.TC40 verbatim 亲读）与 09册 :29「tc40Store→TC40」恰合＋tc40Store_1 同 rowSetName 同表同行集（候选链 safe·I035 先例）；③判词域分记＝09册 :29 只登记查询通路（一行表行无写腿语）＝写腿三键/弹窗/导出未迁系**判词域外如实立档**（同 R007/R212 判词域外分记口径·非判词矛盾）。
- **registry type=Q method=update 元数据注记**：REQ-3e6e79c3/REQ-0b280d12 两码 registry type 标「Q」而 method=update＝registry 元数据 type 字段宽松如实记（不判 registry 缺陷·method 才系行为真锚）。

## ⑥ R 行核销

- **本册核销＝R200**（盘点表 :211 verbatim 见 ④段）——判词「一致」亲读复核**维持**（三锚全恰合）＋**worklist 位 44 rns ["R200"] 维持零勘正**。
- 00-总表 :117 判定列键级精化（「已接（query.js:29(码注×1)）」→「部分接（TABS iw.q 实挂真码同号直用〔非码注·配置驱动真消费＋probe215 铁证〕·R200 判词域查询腿维持·写腿三键+弹窗+导出未迁④P3＋④P4）」·R 列 R200 维持）＋00b :80 判定列随精化。

## ⑦ 真缺口立档（③.9）

| ③.9 | 池 | 内容 | 锚 |
|---|---|---|---|
| ④P3（强） | 界面件池 | **写腿三键＋弹窗腿整域未迁**（新增 doAdd 弹窗「补缴信息新增」＋修改 doMod 单选门＋flag M atc400＋删除 doDel confirm「请确认是否删除此条数据。」＋deleteRow＋REQ-3e6e79c3 save＝**deleteRow+update 物理删铁律 8 候选族·隔离月候选**〔同 I068 删除腿族〕＋弹窗 16 字段整域：M 支 REQ-26f2b364799842588b187e82d4beb77d 载入＋qsSelectAac002 tc90Store 选人带出 copyFrom＋xmChange atc405-408 自动合计 atc409＋resetForm 预填＋doSave REQ-0b280d12＋「保存成功。」·registry 四码在册新前端零消费＝四码三备一用） | tdiw_cont.js :37-98 verbatim＋tdiw_dialog_addmodify.js :3-:78 全文＋interactions.json 四码 |
| ④P4 | 界面件池（弱） | **导出腿未迁**（doExport :99-126 HQL 明文 select rownum,aab004,aac003,1,aac002,atc401-409 from tc40＋module=tdiw_export＋xls＋specialExport1＝tdhm HQL 导出族同款〔已裁决安全升级白名单口径〕＋**三 if 全拼 aac003 列旧缺陷面如实记不搬**：:110 aac003 正确/:113 aac002 值错拼 aac003/:116 aab004 值错拼 aac003＝导出条件列错挂旧 bug） | tdiw_cont.js :99-:126 verbatim |
| ⑤1 | —（不立档） | 进页形制形变（旧点击查询 vs 新 TABS 点击页签自动查询＋sort=aae036 通用排序）＋条件 3→通用形制（TABS 配置驱动全族一致非专属缺口）＋无 store pin 候选链 safe＋旧缺陷文案两处不搬（doDel :96「请选择一条到账信息！」＋弹窗 TitlePane「到账信息」vs dialog 标题「补缴信息新增/修改」） | — |

## ⑧ ⑥死组申报（不占行）

cont :15-19 resetForm 整函数注释死＋dialog :8 btn_add connect 注释死＋dialog :41-57 doAdd 整函数注释死（弹窗内重复新增函数＝旧缺陷面不搬）＋cont :119 tc9wStore_query createCondition 注释死（tc9wStore 非 tdiw 3 ds＝跨域死引用）＋**doMod :64 atb976_flag 未定义死分支**（grep 两 js+jsp 全域 atb976_flag 仅 :64 一处命中零定义·typeof undefined≠1→else 支·if/else 两支同体 doQuery()＝行为等效死分支如实记）；debugger 残迹域如实记。

## ⑨ probe215 运行时一证（只读·写键全不点）

verdict=true·证据 work/probe215_live.json＋p215_old_tdiw.png＋p215_new_iw.png：旧 tdiw（8091 td/i/w/tdiw_cont.jsp·JSESSIONID cookie 注入）：btns 6 verbatim＋labels 3 verbatim＋flds 28＋funcs 六函数全 function＋pgerr 0（**写键新增/修改/删除/导出全不点红线**·gridRows 15 系骨架如实记·点击查询不点＝旧面无自动查询）。新 8080 ?tab=query＋点击页签法 tab-iw（213d 课）：tabhit true＋reqs 铁证 REQ-b1e29c1d…?page=1&pageSize=10&sort=aae036&order=desc verbatim＋pgerr 0（点击页签自动查询＝读操作·TAB 通用写键无）。PG 侧不涉（TC40 行集系 09册 :29 在册登记·查询腿通路 probe215 实弹已证）。

## ⑩ 错配专条＋三层存活性

tdiw 短码 word-boundary 从严三查全过：①find 全域 `*tdiw*` 仅 td/i/w/ 4 文件（cont jsp/js＋dialog jsp/js·2 ds tc40 系不含 tdiw 串的目录内 ds）＝边界干净；②`grep -rl "td/i/w"` 集外目录引用**零命中**（无他页引用 tdiw 件）；③query.js :29 TABS iw 项系新侧配置非旧卷不涉＋tdiw 卷反向 grep az 串 6 行全＝baz001/baz002 表固有字段（word-boundary 判明 baz≠azad·work/mg_tdiw_az.txt）；azad 卷 grep tdiw 零命中（work/mg_az_td.txt 0 行）。三层：键层＝probe215 旧 6 键实拍（查询/重置/新增/修改/删除/导出）＋新 TABS 页签实拍（tabhit·写键无）；connect 层＝6 条全活＋4 处注释死如实记；REQ registry 层＝四码全在册实查（interactions.json page 字段 tdiw_cont.jsp×2＋tdiw_dialog_addmodify.jsp×2）＋查询码新侧同号直用实文亲读（query.js :29 q 键）＋probe215 运行时 URL verbatim＋三写码零消费如实记。
