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

TABS iw 项 :29 verbatim（key iw/label 省医保退休补缴/page 派遣医保 tdiw_cont/note TC40 退休补缴行(SERVICE)/sort aae036/q REQ-b1e29c1de5714354b5dbc9e157872a36·**无 save 键＝写腿零接线**）＝query.js 头注释「配置驱动·通道=GET REQ-Q→QueryExecutor(回填清单自动解析 store, 零新增后端)」形制＋通用网格动态列（localStorage wb.qcols 族）＋wb-pager。**probe215 实拍**（p215_new_iw.png）：tabhit true＋reqs 铁证 `/interaction/REQ-b1e29c1de5714354b5dbc9e157872a36?page=1&pageSize=10&sort=aae036&order=desc` verbatim（TABS sort 字段驱动通用排序）＋pgerr 0（点击页签自动查询＝读操作·写键无）。registry 四码全在册：REQ-b1e29c1d…（page=tdiw_cont.jsp·Q·query·stores [tc40Store,tc40Store_1]＝**新侧消费**）＋REQ-3e6e79c3…（page=tdiw_cont.jsp·Q·**update**〔registry type 标 Q method=update 元数据如实记〕·stores [tc40Store,tc40Store_1]＝零消费）＋REQ-26f2b364799842588b187e82d4beb77d（page=tdiw_dialog_addmodify.jsp·Q·query·stores [tc40Store,tc90Store]＝零消费）＋REQ-0b280d12ad4b4d9f863402ac1ecee592（page=tdiw_dialog_addmodify.jsp·Q·update＝零消费）＝**四码三备一用如实记**。〔**349 批 兑现＝写腿三键＋弹窗腿整域已接＝三写码全转消费（REQ-0b280d12 保存链 iwSave＋REQ-26f2b364 弹窗 M 载入＋REQ-3e6e79c3 删除腿网关拦截＝TdiwCases.deleteTc40Logical 逻辑删·四码三备一用→四码全消费·铁律8 TC40 bae_void 列改造随批＝337/345 先例形·发号抬段 seq_tc40_atc400 1e7＝净发现·probe349 12/12＋ui349 13/13·回执 350）**〕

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
| ④P3（强） | 界面件池〔**349 批 P3 实施摘池＝已实施候验·回执 350**〕 | **写腿三键＋弹窗腿整域未迁**（新增 doAdd 弹窗「补缴信息新增」＋修改 doMod 单选门＋flag M atc400＋删除 doDel confirm「请确认是否删除此条数据。」＋deleteRow＋REQ-3e6e79c3 save＝**deleteRow+update 物理删铁律 8 候选族·隔离月候选**〔同 I068 删除腿族〕＋弹窗 16 字段整域：M 支 REQ-26f2b364799842588b187e82d4beb77d 载入＋qsSelectAac002 tc90Store 选人带出 copyFrom＋xmChange atc405-408 自动合计 atc409＋resetForm 预填＋doSave REQ-0b280d12＋「保存成功。」·registry 四码在册新前端零消费＝四码三备一用） | tdiw_cont.js :37-98 verbatim＋tdiw_dialog_addmodify.js :3-:78 全文＋interactions.json 四码 |
| ④P4 | 界面件池（弱） | **导出腿未迁**（doExport :99-126 HQL 明文 select rownum,aab004,aac003,1,aac002,atc401-409 from tc40＋module=tdiw_export＋xls＋specialExport1＝tdhm HQL 导出族同款〔已裁决安全升级白名单口径〕＋**三 if 全拼 aac003 列旧缺陷面如实记不搬**：:110 aac003 正确/:113 aac002 值错拼 aac003/:116 aab004 值错拼 aac003＝导出条件列错挂旧 bug） | tdiw_cont.js :99-:126 verbatim |
| ⑤1 | —（不立档） | 进页形制形变（旧点击查询 vs 新 TABS 点击页签自动查询＋sort=aae036 通用排序）＋条件 3→通用形制（TABS 配置驱动全族一致非专属缺口）＋无 store pin 候选链 safe＋旧缺陷文案两处不搬（doDel :96「请选择一条到账信息！」＋弹窗 TitlePane「到账信息」vs dialog 标题「补缴信息新增/修改」） | — |

## ⑧ ⑥死组申报（不占行）

cont :15-19 resetForm 整函数注释死＋dialog :8 btn_add connect 注释死＋dialog :41-57 doAdd 整函数注释死（弹窗内重复新增函数＝旧缺陷面不搬）＋cont :119 tc9wStore_query createCondition 注释死（tc9wStore 非 tdiw 3 ds＝跨域死引用）＋**doMod :64 atb976_flag 未定义死分支**（grep 两 js+jsp 全域 atb976_flag 仅 :64 一处命中零定义·typeof undefined≠1→else 支·if/else 两支同体 doQuery()＝行为等效死分支如实记）；debugger 残迹域如实记。

## ⑨ probe215 运行时一证（只读·写键全不点）

verdict=true·证据 work/probe215_live.json＋p215_old_tdiw.png＋p215_new_iw.png：旧 tdiw（8091 td/i/w/tdiw_cont.jsp·JSESSIONID cookie 注入）：btns 6 verbatim＋labels 3 verbatim＋flds 28＋funcs 六函数全 function＋pgerr 0（**写键新增/修改/删除/导出全不点红线**·gridRows 15 系骨架如实记·点击查询不点＝旧面无自动查询）。新 8080 ?tab=query＋点击页签法 tab-iw（213d 课）：tabhit true＋reqs 铁证 REQ-b1e29c1d…?page=1&pageSize=10&sort=aae036&order=desc verbatim＋pgerr 0（点击页签自动查询＝读操作·TAB 通用写键无）。PG 侧不涉（TC40 行集系 09册 :29 在册登记·查询腿通路 probe215 实弹已证）。

## ⑩ 错配专条＋三层存活性

tdiw 短码 word-boundary 从严三查全过：①find 全域 `*tdiw*` 仅 td/i/w/ 4 文件（cont jsp/js＋dialog jsp/js·2 ds tc40 系不含 tdiw 串的目录内 ds）＝边界干净；②`grep -rl "td/i/w"` 集外目录引用**零命中**（无他页引用 tdiw 件）；③query.js :29 TABS iw 项系新侧配置非旧卷不涉＋tdiw 卷反向 grep az 串 6 行全＝baz001/baz002 表固有字段（word-boundary 判明 baz≠azad·work/mg_tdiw_az.txt）；azad 卷 grep tdiw 零命中（work/mg_az_td.txt 0 行）。三层：键层＝probe215 旧 6 键实拍（查询/重置/新增/修改/删除/导出）＋新 TABS 页签实拍（tabhit·写键无）；connect 层＝6 条全活＋4 处注释死如实记；REQ registry 层＝四码全在册实查（interactions.json page 字段 tdiw_cont.jsp×2＋tdiw_dialog_addmodify.jsp×2）＋查询码新侧同号直用实文亲读（query.js :29 q 键）＋probe215 运行时 URL verbatim＋三写码零消费如实记。

## ⑪ 349 批 P3 兑现（写腿三键＋弹窗腿整域摘池·回执 350）

- **T1 落地面**（query.js iw 页签·app50）：三写键接线＝新增 iwAdd（弹窗「补缴信息新增」flag A）＋修改 iwMod（「补缴信息修改」flag M·单选门「请选择一条补缴信息！」:73 verbatim）＋删除 iwDel（confirm「请确认是否删除此条数据。」:79 verbatim→REQ-3e6e79c3 deleted 行→网关 tc40Store 拦截＝TdiwCases.deleteTc40Logical 逻辑删→「保存成功」:87 无句号 verbatim→重查）；弹窗 16 字段整域＝QS 检索选人区（iwPick 隐藏列 atc900/aac001/atb930/931/900 映射＝旧 qsSelectAac002 copyFrom tc90→tc40 all/all 等价）＋IW_EDIT 九可编辑件（atc401-408＋aae013＝kanA【4】控件形制实锚：plain div 无 meta readonly=可编辑）＋只读六件（atc409 合计/aac003/aac004/aab004/aae019/aae036/aae020 meta readonly:'true'）＋iwSum 合计联动（atc405-408 四 onChange→atc409=旧 xmChange :34-40 语义·atc401 基数不联动）＋iwSave REQ-0b280d12（isNew 服务端 seq 发号 atc400≥1e7/modified 整行回存两支·「保存成功。」:74 带句号 verbatim·弹窗不关=旧同款）＋M 支 REQ-26f2b364 载入（旧 :15 等价）。QS 形变申报：旧=aac002 字段内嵌 QuickSearch 弹选（dialog jsp meta configId=tc90_2）→新=弹窗顶部检索选人区（承载形变·行为等价=检索→选行→带入）候追认；空选门「请选择一条到账信息！」:97 与 doMod 门文案不统一＝旧面真实差异 verbatim 不改写如实申报。
- **T2 铁律8 判定（二态申报制兑现）**：TC40 物理删 javap 链全程亲读（REQ-3e6e79c3 基类 LemisBusinessMgr.update→HibernatePojoMgr→PojoList.deletePojo→HibernateTemplate.delete＝物理 SQL DELETE·javap 实录 work/ddcp349/349_LemisBusinessMgr_javap.txt 等）→判定=有物理删→列改造随批：DDL tc40 bae_void（NOT NULL DEFAULT '0'·scripts/ddcp349/349_ddl_tc40_bae_void.sql·仅 rainbow_rcpq）＋xa-metadata tc40Store/tc40Store_1 追加列＋网关拦截路由＋iw 主网格查询 bae_void='0' 固定过滤（QueryExecutor fixed）；同步面 UPSERT 列交集不含 bae_void→夜间同步不复位（337 tb90 族同判）；等价面三断 probe 实证（查询不见/物理 COUNT 不减/值域 '1'）。
- **净发现＝发号抬段**：seq_tc40_atc400 同步键域（probe349 S0 实拍序列值 2 千万内 1e7 以下域）→抬段 1e7（scripts/db/seq_offset.sql 349 段·347 净③先例形·不回落教义 305 勘A）；probe349 W1 generatedPk≥1e7 断言=活钉。

## ⑫ 349 批实施备案（T2 双层＋六绿＋三证＋取材课·复测指引）

- **T2 双层实弹**：probe349 12/12（run7 权威·scripts/ddcp349/probe349.py·带 900034900-999 与 347/345/341 各带互斥·S0 带定界重入自清＋夹具 FX1/2/3 显式 9e8 键零序列消耗＋SEQS snap＋AU0=max(id) 基线；W1 新增行 generatedPk≥1e7＋bae_void='0'＋aae011=jiaq·W3 修改 atc405 落行·W3n 负支零写·W4 删除腿=逻辑删 EQ 两行·EQ-post cnt==基线+1 AND 被删行 fx23='2'·AU audit Δ=5 逐 POST 留痕·S9 SWEEP 零＋seq 账平 tc40+1/audit+5）＋ui349 13/13（run6·playwright 真点击：U0 真点击顶层页签〔345 课深链接 sub 静默 no-op〕＋U1 双门 verbatim 零 POST＋U2 新增弹窗 QS 检索选人带入＋U3 保存链 isNew body 无 atc400＋服务端发号 10000009＋合计联动 123.45＋「保存成功。」＋U4 修改腿 title 当场拍＋66.66 落行＋U5 删除腿 confirm→逻辑删 EQ1 滤后 0 行＋EQ2 COUNT=4＋EQ3 bae_void=1＋「保存成功」无句号＋U12 零 pageerror＋S9 seq 账平+1/audit+3；CAP hook=Request 本体 r.method＋post_data JSON=345 课）＋三重放全绿（probe347 21/21＋probe345 16/16＋probe341 26/26·work/ddcp349/349_replay_*.log）。
- **六绿谱系**：seq_lineage349.sh 十二序列五 snap 包四 gate 全绿（smoke_fee283 46/0＋e2e_business 24/24＋e2e_import_sys 113/113＋api_coverage 全 PASS＋frame 只进不退 PASS 零负·段级 deltas audit +8/+15/+62/+17=gate 自耗与 345/337/347 frame 同形非本批面·probe/ui 段 seq 自录互恰：probe349=tc40+1/audit+5·ui349=tc40+1/audit+3·本批新入册写面序列 seq_tc40_atc400 不在 frame canonical 集内=段级自录如实注记）。
- **三证**：app50 PID 1321321＋jar mtime 23:40＋Started 2026-12-10T23:40:46.579（work/ddcp349/349_runtime_three_proofs.log·重建史 app46→47(写腿编码)→48(模板引号修)→49(IW_MONEY return 修)→50(IW_EDIT 形制修)=jar 重建后重启进程 LaunchedURLClassLoader 恒行）。
- **取材课九件**（probe/ui 五连败真因全录·后继批次防复发）：①**URL 双前缀**＝qurl() 已含 BASE 而 get()/post() 再拼 BASE→netloc='127.0.0.1:8080http:'→getaddrinfo ENOTFOUND 四连炸（环境 DNS 假象·炸点 debug-print URL repr 定谳）→get/post 全 URL 语义；②**Vue 模板属性裸双引号**＝wb-dsf-tip note 属性内 dialogData{flag:"A"} 裸双引号→HTML 属性提前截断→Vue 运行时模板编译 new Function SyntaxError→整页零渲染（node --check 过=JS 语法与模板语法两回事·浏览器内 Vue.compile 分段二分定谳）→内层改单引号；③**323 课 setup return 再现×2**＝IW_MONEY/IW_EDIT 模板引用未进 setup return→undefined.includes→表单子树静默不渲染（console warning 非 pageerror）；④**IW_EDIT 形制定谳**＝kanA【4】回源实文：plain div 无 meta readonly=可编辑八件＋aae013·meta readonly:'true'=只读六件·首版 IW_MONEY 四件=联动输入位非可编辑全集；⑤**闸3 id 基线**＝count 基线当 id 阈值→明细显示错→AU0=max(id)；⑥**EQ2 基线时点**＝W1 前拍照→合法新增污染→改断言 cnt==基线+1 AND 被删行值域精断；⑦**S dict bool 化**＝真值链尾返回字符串混入 S→sum TypeError→check 内 bool(ok)；⑧**列表差同码 dedup**＝[x not in snapshot] 对同码多次 POST 误吞（U4 REQ-0b280d12 与 U3 同串）→len 计数差；⑨**EP toast 3 秒栈存＋locator 惰性求值**＝U4 残留「保存成功。」被 U5 .first 误抓（iwDel 实写无句号 verbatim 在册=产品面无恙）→先 detached 排空再断言精确文本＋title count 须弹窗开时当场拍（check 时已关=恒 0）。
- **恒行**：本批自产物=probe/ui 测试夹具行（tc40 atc400 显式 9e8 键域零序列消耗＋S0 带定界重入自清＋S9 终清＋SWEEP 全零盘档·用毕即清）＋audit 行留痕不清场（probe+5/ui+3 如实累计）＋零真域写面（写面全经前端同款 /proc＋/interaction 通道＋ui 真点击·夹具 tc90 悬空 atc900 隔离）＋DDL 面=仅 rainbow_rcpq tc40 bae_void 加列（RCPQ_TEST/旧库零 DDL=边界铁线）＋rainbowpq 仓零写＋零部署树写＋凭据零字面量（PGPASSWORD env 不入 git）＋文案 verbatim 零杜撰（七门文案全 kanA 亲读实录在册）＋seq 烧号如实账（run5 约束回滚 attempt 烧 seq_tc40_atc400 若干=序列非事务性·S0 snap 吸收如实申报）＋SX 同步面如实（TC40∈同步族·UPSERT 列交集不含 bae_void=同步不复位判据在册）。
- **复测指引**：python3 scripts/ddcp349/probe349.py → python3 scripts/ddcp349/ui349.py（自仓根可复跑·stdout-only）＋bash scripts/ddcp349/seq_lineage349.sh > work/ddcp349/349_seq_lineage.log（四 gate≈3 分钟）＋python3 scripts/ddcp349/349_v3_checks.py＋python3 scripts/ddcp349/349_final_count_check.py。
## ⑬ 单361 活面静态基线抽查备案（2026-12-11·iwFp 预填值件①·declare-only 零池动）

单361＝活面静态基线抽查批（普查终态 2026-12-12 待核 3 件余 2 件之一·azad 已 357/358 结案）·
纯考据 declare-only：旧侧只读亲引＋8091 只读实拍（零写入）＋新侧只读对照（app54·8080）·
零径改零池动。探针＝scripts/ddcp361/probe361.py（run7 权威 24/24 ALL PASS·log＝work/ddcp361/
361_probe_run7.log·废跑谱系 run1 evaluate Array.from 覆写返 None 课/run2 fill 不触发逐键课/
run3-4 popup 未达课/run5-6 MessageBox 挡焦点课·dbg361_frame/frame2/frame3/qs/qs2-qs10 诊断链
在 work/ddcp361/ gitignore）。

**旧源锚（grep -n 实测·勘C 段锚+点锚分层）**：tdiw_dialog_addmodify.js＝page_init :3·
七 connect :5-12（btn_add :8 活）·flag=="M" :13-19（setCondition atc400+REQ-26f2b364 重查
bind）·qsSelectAac002 :23-33（resetForm :24＋tc90Store setCondition atc900 :26＋setInteraction
REQ-26f2b364799842588b187e82d4beb77d :27＋**copyFrom(getRow("tc40Store",0),getRow
("tc90Store",0),"all","all",["system"]) :29**＝全列对拷除 system）·xmChange :34-40（atc409=
parseFloat 四额和·toFixed(2)）·resetForm :58-66（getRS("tc40Store").reset :59＋addRow 三件
:60-63＝aae019:getUserInfo()["aae019"]＋aae020:getUserInfo()["aae020"]＋aae036:lemis.util.
getCurrentDBTime()＋form_1 bind :64）·doSave :67-74（REQ-0b280d12＋「保存成功。」）·
doClose :76。JSP＝:42 aac002 QuickSearch meta（editorClass lemis.form.QuickSearch·configId
tc90_2·iconEnable false·popup 500×200 三列 身份证号 200/姓名 100/单位名称 200）·:138/:144/
:150 三件 readonly div。

**实拍定谳（P1 经办三件预填）**：
- 旧运行态＝**唯 aae036 预填有值（date-only 形「2026-12-11」·readonly input 实拍）·
  aae019/aae020 恒空**（jiaq＋zhanghsh 两会话独立实测同形＝双用户定谳）——getUserInfo()
  键面运行态缺 aae019/aae020（第三证＝hac src aae011=undefined·见 I048 册 §⑬）——
  **源码三件字面 vs 运行态一件有值＝源在运行态缺差异申报面**
- 新运行态＝三件有值（aae019=贾悫·aae020=吉林省彩虹人才开发咨询服务有限公司·aae036=
  datetime 形「2026-12-11 05:14:15」＝iwTpl query.js api.store.oper 在册）
- 裁决＝**差异申报候裁勿径改**：①值面（旧两件空 vs 新两件有值＝新侧 oper 在册＝可用性增强）
  ②形制（aae036 旧 date-only vs 新 datetime 全形）·候选处置＝维持（建议）·候指导方裁

**实拍定谳（P2 选人带出列集）**：
- 旧 copyFrom("all","all",["system"])＝全列对拷——**运行态死链**：QS 检索（2201+Enter
  真键盘路径）服务端响应 code -30010「QuickSearch[tc90_2]错误: null」
  NPE@QuickSearchService.query(QuickSearchService.java:44)（经 LemisBusinessDispatcher.
  dispatch :101）·popup 零候选行→copyFrom 带出面**不可达**（三证互洽：真键盘路径响应
  verbatim＋同步直调 requestData 响应无 quickSearch store＋检索前后非空控件 1→1 恒）
  ·触发机制实文＝form/QuickSearch.js _onKeyDown keyCode 13→_queryData（:302-316）·
  请求通道 RIA_POJO_URL=/ria_pojo.do?method=action
- 新＝12 列白名单（atc900/aac001/aac002/aac003/aac004/aab001/aab004/aaa030/aaa031/atb930/
  atb931/atb900）＋iwTpl 三件不覆盖＋iwSum 联动——带出面实测 7 字段变更
  （aac002/aac003/aac004/aab004 四带出＋atc409 ""→"0.00" iwSum＋检索串自变更）
- L7 表级实算（PG information_schema）：tc90 203 列∩tc40 32 列＝18 列——旧上界带出而新
  白名单不带 9 列（aae011/aae013/aae017/aae019/aae020/aae022/aae036/baz001/baz002）·
  新白名单在交集外 3 列（aaa030/aaa031/atb931＝tc90 表无此三列＝白名单三列带出恒空·
  如实申报）——copyFrom 实际生效面＝store 查回行列集⊆表级交集（运行态 dump 因死链未拍·
  表级上界为主判据·两形并报）
- 裁决＝**差异申报（死链系）**：旧 QS 选人主路径运行态死（服务端 NPE）→新检索选人系
  **可用重建**（347 批 azaa 判例形「可用重建 vs 严格复刻锚」同构）·列集形制差异（全列上界
  vs 12 列白名单）随死链申报·候选处置＝维持活面（建议）·旧死面候选（门关形 vs 维持活件）
  候裁勿径改

**P3 一致维持**：xmChange :34-40 vs 新 iwSum＝parseFloat 四额和→toFixed(2) 同形
（iwNum isNaN→0 防御等价）·atc409 0.00 联动实测互洽。

**恒行申报**：本批零 DB 写零夹具带零 DDL（双侧纯读·全程未点保存/统计·旧侧零提交）·
audit 留痕不清场（新侧纯读零 POST＝audit delta 0·probe CAP 实锚）·hac 统计键零 /proc
（353 批红线裁定继承·N3-redline-zero-post POST /proc=0 实锚）·RCPQ_TEST/旧库零 DDL＝
边界铁线·rainbowpq 仓零写（只读亲读＋8091 playwright 只读实拍·8090 零触碰）·零部署树写·
凭据形制＝357_legacy_page_probe.py 先例形（jiaq 换用户＝新侧免登录态同源对照增强·
dbg361_user 实锚可登）·文案 verbatim 零杜撰（NPE 响应/门文案/预填值全实锚）·
可见性断言锚 inner_text 量纲（360 ⑦）。
