# I067-azad 单位信息查询（B1 第 45 份·227 批·单位域查询面·R227）

> 项定位：旧 az/a/d/ **10 文件**（azad_cont.jsp 239 行 **73 renderType**＋azad_cont.js 173 行＋azad_dialog_detail.jsp 275 行 **66 字段**＋azad_dialog_detail.js 33 行＋6 ds：ab01Store_Query/ab01Store_QueryList/ab01Store_detail/ab06Store/ab07Store/v_ab01_ab07Store）｜新工作台 **approval 页「单位查询」页签**（approval.js :509-:529〔现行号〕＋:189-:196 loadAzad＋:64 state＋:385 lazy-load·10册 :127 记 tip 锚 :467-474 系**行漂**如实记〔勘误批 s2: 此行漂注自身失真——10册全文 406 行·:467-474 与 :517-527 两段均超 EOF·§8 行 2 真锚＝:349〕）。菜单：人才派遣管理→单位基本信息管理→单位信息查询（00-总表 :121·00b :60）。worklist 位 43：`{"in":"I067","code":"azad","n":1,"title":"单位信息查询","risk":"结合部","vols":["10"],"rns":["R227"]}`。
> 判定：**部分接（主列表腿同号直用×三副腿＋附件腿＋detail 弹窗腿未迁＝§8 行 2 挂账如实立档＋条件/列族收窄）**——R227 判词本体亲读（盘点表 :238 verbatim＋10册 :41 原文行）＝判词域＝主列表腿（10册 :41 行内自带三腿锚 ：87/:107/:150 与本批 azad_cont.js 亲读逐腿互洽）。主列表腿亲读：旧 doQuery :130-137（createCondition("root_1_1","**parentid<>'$$$$$$$'**") 预置过滤·**实锚 :131**〔勘误批 s1: 原记 :136 系函数闭括号带〕＋REQ-azad_cont-ab01Store-Query :132＋ab01Store_QueryList→grid_1）↔ 新 loadAzad :188-:196〔勘误批 s1: 实头 :188·原记 :189 系函数体首行〕**同号直用**（iquery("REQ-azad_cont-ab01Store-Query",Object.assign({store:"ab01Store_QueryList",page,pageSize},q))·registry 主码 stores 5 支全族〔ab01Store_Query/ab01Store_QueryList/ab06Store/ab07Store/v_ab01_ab07Store＝三副腿 store 同码通路备〕）＋probe215 运行时铁证 `/interaction/REQ-azad_cont-ab01Store-Query?store=ab01Store_QueryList&page=1&pageSize=10` verbatim＋页签 label「单位查询」＝10册 :41 行名 verbatim。×真缺口＝立档 3（②P4×1＋④P3×1＋④P4×1）：**②P4 预置过滤 parentid<>'$$$$$$$' 未随迁**（doQuery :136 单位树虚根过滤＝活过滤设计行为〔同 R215 族 tdhm zzz011 判明口径：aab301 tree region1 条件族配套·排除 '$$$$$$$' 占位虚根〕vs 新 loadAzad 零隐含过滤→首查行集形状差·新=AB01 全量·旧=排除虚根）；**④P3 三副腿＋附件腿＋detail 弹窗腿整域未迁**（§8 行 2 挂账·逐腿判明见 ④段 verbatim：腿1 变更历史 AB06/腿2 联系人 AB07/腿3 信封打印 v_ab01_ab07＋doFile azaa 弹窗复用＋azad_dialog_detail 66 字段弹窗〔registry detail 码在册零消费〕）；**④P4 条件族 15→1＋列族 22→8 并案**（旧 15 条件：aab004/aab00a/aab998/aab301 tree/aab003/aab020/aab048/aab054/aab022/aab021/aab00e 组别/aae036 range/aaa030 险金户主键 QS〔jsid_aaa030_bz 三列 popup：险金户头名称 aaa031/社保账号 aaa032/公积金账号 aaa033〕/aab019/bae011 vs 新 1 条件 aab004__like；旧 tab1 22 列〔fixed 2: aab004/aab00a＋header 20 含 aab00b/aab00c/aaa021/aae007/aab049/aab014/aae006/关联经办人 bae019 等〕＋toolbar export="1" print="1" vs 新 8 列 aab001/aab004/aab019/aab013/aae004/aae005/aae006/aab301〔aae004/aae005/aab301 系新增列·旧网格无〕）。×⑤1＝进页形制形变（旧进页无自动查询 safe·probe215 reqs 无 ab01 REQ·点击查询才查 vs 新 lazy-load 点击页签即查）＋10册 :467-474 行漂如实记＋00-总表 :121 旧判定「已接（approval.js:3(码注×27)）」精化为部分接（码注系头注释非实挂·但主列表腿 loadAzad 实挂真码非注释＝判定依据随键级精化如实记非翻案）。×⑥死组＝connect 10 条全活零注释死＋:8 getRS("tc9wStore_grid").reset() 死引用候选（az/a/d 6 ds 无 tc9wStore_grid）＋:163 PRINT_DESIGN 注释死（申报不占行）。〔299 批回执 300：②P4 parentid 预置过滤已实施摘池〕
> ③.9 计数：④3⑤1＝**4 行**（立档 3·⑥死组申报不占行）。

> **勘误批 s（229 批随落·228 验收四件·标注式原文不动加注）**：**s1 行锚勘正两处**＝②P4 parentid 锚 **:136→实 :131**（grep -n 机械钉·`azad_cont.js:131: getDS("ab01Store_QueryList").setCondition(...createCondition("root_1_1","parentid<>'$$$$$$$'"))` verbatim·:136 系函数闭括号带·228 批窗口推算产物）；loadAzad 实头 **:189→:188**（grep -n `188: async function loadAzad(page, size) {`·:189 系函数体首行·iquery 在 :192）。**s2 行漂注自身失真勘正**＝本册「10册 :467-474 行漂（现 :517-527）」注两段均超 EOF（10册全文 **406 行** wc -l 实测）·§8 行 2「未接线（非未验证）」真锚＝**:349**（grep -n 机械钉）。**s4 双副本制度勘正**＝228 批「work 备份已清理」前提不成立——权威第二副本 **rainbowpq/work/rcpq_backup_20261126_pre_fresh 健在**（18,385 文件·本验收 az/a/d＋td/i/w 双副本 IDENTICAL 即经它跑通）·git 对象库 diff 降级为完整性辅助（同仓提交漂移不可见）·**双副本恒以 rainbowpq/work 备份为准·执行方侧不再自建副本**（229 单 §二.4 驳回裁准落册）。

## ① 项定位（三证）

- 旧：az/a/d/ 10 文件（6 ds＋cont jsp/js＋detail 弹窗 jsp/js）。菜单登记：00-总表 :121＋00b :60＋10册 :41（行 11）。
- 新：approval.js「单位查询」页签（:509-:529 现行号）＋loadAzad（:189-:196）＋00-总表 :121（本批判定列键级精化）。
- 双副本：〔勘误批 s4 勘正（229 批）：228 批「work 备份已清理」前提不成立——**rainbowpq/work/rcpq_backup_20261126_pre_fresh 健在**（18,385 文件实查）·驳回裁准＝双副本恒以该备份为准·git 对象库 diff 降级完整性辅助·本册自 229 批起双副本 diff 恒走 rainbowpq/work 备份〕229 批 td/h/ 涉卷已按此形制复验（见 I051/I048 册）。

## ② 旧系统全链（probe215 实拍·写键全不点）

**connect 10 条全录零注释死**（azad_cont.js）：root_1_2_1_1 onClick doQuery＋root_1_2_1_2 onClick doReset＋jsid_upload onClick doFile＋jsid_print onClick doPrint＋tab onSelect tabButtonEvent＋grid 行点击族＋root_1_2_1_1_1 onClick（detail 弹窗内 doClose〔azad_dialog_detail.js :13〕）等＝10 条全活。**键族 4 键**（jsp 实拍）：root_1_2_1_1 查询 :155＋root_1_1_2_1_2 重置 :156＋jsid_upload 附件管理 :191＋jsid_print 信封打印 :192（tab1 toolbar export="1" print="1" individual）。**probe215 实拍**（work/probe215_live.json＋p215_old_azad.png）：btns 4 verbatim「查询/重置/附件管理/信封打印」＋labels 16（单位名称/单位编号/统一社会信用代码/所在地区划/组织机构代码/经济类型/经营方式/产业类别…）＋flds 72＋funcs=doQuery/doReset/doPrint/doFile/tabButtonEvent 全 function（doAdd/doMod/doDel/doExport undefined＝azad 无此四函数）＋reqs 无 ab01 REQ（**进页无自动查询 safe**·仅 ria_gearcache 字典缓存 POST〔lemis_codelist_aab00e/aab020/aab048/aab054/aab022/aab021＋aab071/aab078〕）＋pgerr 0。腿锚：**doQuery :130-137**（:136 createCondition("root_1_1","parentid<>'$$$$$$$'")＋:132 setInteraction REQ-azad_cont-ab01Store-Query＋ab01Store_QueryList→grid_1）；**doPrint :138-173**（:150 v_ab01_ab07Store＋多选 aab001 逗号串 in(...)＋:155 count!=indexs.length 提示「不存在默认联系人的单位将不会进行打印！」＋PrintCenter printInit aae011+"_AUD_1"＋azad_print 模板＋PREVIEW＋:163 PRINT_DESIGN 注释死）；**tabButtonEvent :71-115**（tab2→:87 setInteraction 同码＋ab06Store setCondition "aab001 = "+aab001→grid_2＋tab3→:107 同码＋ab07Store→grid_3·各带单选行门「请先选择一条基本信息！」＋强制回 tab1 selectChild）；**doFile :48-69**（:53 azaa_dialog_filelist.jsp 跨页复用·tableName AB01·单选门「请先选择单位基本信息！」）；doReset :116-128。**三页签列族**（jsp :160-:233）：tab1 结果列表 jsid_grid_1 22 列＋tab2 变更历史 jsid_grid_2 7 列（aae035/aae0b2 fixed＋aae0b3/aae0b4/aae019/aae020/aae036）＋tab3 联系人列表 jsid_grid_3 12 列（aab071/aab078 fixed＋aac003/aab072-77/aae019/aae020/aae036）＋LODOP object :234。

## ③ 新侧全链（approval.js 单位查询页签键级·probe215 实拍）

页签「单位查询」（:509 label verbatim＝10册 :41 行名恰合）＋条件 1 字段（aab004__like 单位名称 :511）＋tip 三处（查询 note「只读: GET REQ-azad_cont-ab01Store-Query (ab01Store_QueryList)」＋**信封打印 disabled note「未接线: 打印域无后端」**＋**附件管理 disabled note「未接线: 附件域无后端」**＝10册 :127 disabled 登记维持·行漂 :467-474→现 :517-:527 如实记）＋网格 8 列＋wb-pager＋loadAzad :189-:196（iquery 同号直用·st.azad.q 条件并参）＋:385 lazy-load（name==="azad" && !rows.length→loadAzad()＝点击页签即查）。**probe215 实拍**（p215_new_azad.png）：tabhit true＋reqs 铁证 `/interaction/REQ-azad_cont-ab01Store-Query?store=ab01Store_QueryList&page=1&pageSize=10` verbatim（同号同 store＋lazy-load 触发）＋pgerr 0（写键信封打印/附件管理全不点＝disabled 本身不触发）。registry：REQ-azad_cont-ab01Store-Query（type Q·method query·**stores 5 支全族**）＋REQ-azad_dialog_detail-ab01Store_detail-Query（page=azad_dialog_detail.jsp·type Q·stores ab01Store_detail 族）两码在册＝主码新侧消费＋detail 码**零前端消费**（static/js grep azad_dialog 零命中实查）。

## ④⑤ R227 判词复核段（判词本体亲读·三副腿逐腿判明）

- **判词本体三处亲读**：盘点表 :238 verbatim `| R227 | 审批面(10) | :41 | 一致（主列表；三副腿未接→§8） | 单位查询(azad) | 结合部 | 批1 |`；10册 :41 原文行（行 11）verbatim＝`ab01Store_QueryList→AB01（ds.js:17；ab06/ab07/v_ab01_ab07 三副 store） | azad_cont.js:132（doQuery）/:87/:107（tab 变更记录·联系人）/:150（doPrint） | ab01Store_QueryList/AB01 986 行 | 一致（主列表；三副腿未接→§8）`；10册 §8 行 2 verbatim「azad 三副腿＋azab 联系人维护键＋tdaa/tb93 弹窗新增·修改·删除键：未接线（非未验证）——通路无、行为无从对照，挂二阶段（与 09 册发现 9 同批语境）」。
- **三副腿逐腿判明（勿笼统·227 单 §一 甲要求·每腿旧源实文锚）**：
  - **腿1 变更历史（AB06）**：tabButtonEvent tab2 支 azad_cont.js :87 setInteraction("REQ-azad_cont-ab01Store-Query")＋ab06Store setCondition "aab001 = "+aab001（选中行单位主键）＋query→grid_2（jsp tab2 变更历史 7 列）·单选行门「请先选择一条基本信息！」＋未选强制 selectChild 回 tab1。registry：ab06Store 在主码 stores 3 位＝**通路备·新前端零消费**。
  - **腿2 联系人列表（AB07）**：tabButtonEvent tab3 支 :107 同码＋ab07Store setCondition aab001→grid_3（jsp tab3 联系人列表 12 列）·同款单选门＋强制回 tab1。registry：ab07Store 在主码 stores 4 位＝通路备·零消费。
  - **腿3 信封打印（V_AB01_AB07）**：doPrint :138-173＝:150 v_ab01_ab07Store（registry 主码 stores 5 位）＋多选行 aab001 逗号串拼 in(...)＋:155 count 门「不存在默认联系人的单位将不会进行打印！」＋PrintCenter LODOP 打印（jsp :234 LODOP object＋azad_print 模板＋printInit aae011+"_AUD_1"＋PREVIEW 预览）。新侧 tip disabled「未接线: 打印域无后端」＝10册 §8 行 2 挂账维持。
- **判词域分记**：判词「一致（主列表）」落点＝主列表腿（doQuery 同号直用＋probe215 运行时铁证＋AB01 986 行集）＝复核**维持**；「三副腿未接→§8」＝10册 判词行自带 ：87/:107/:150 三腿锚·与本批 cont.js 亲读逐腿坐实**完全互洽**（非新增翻案·系判词内已如实注明的挂账面本批立档细化）＋**附件腿＋detail 弹窗腿系判词行外两腿**（10册 :41 只列三副 store·doFile :53 azaa 弹窗复用与 azad_dialog_detail 66 字段弹窗未入判词行＝判词域外新发现如实立档并入 ④P3）。
- **预置过滤活过滤判明**（同 R215 族口径）：doQuery :136 parentid<>'$$$$$$$' ＝AB01 单位树虚根占位排除（aab301 所在地区划 tree region1 条件族配套·单位树页面设计过滤）＝**设计行为非 bug**·新侧 QueryExecutor 零隐含过滤＝行集形状差如实立档池②P4（候选隔离月实弹对拍）。

## ⑥ R 行核销

- **本册核销＝R227**（盘点表 :238 verbatim 见 ④段）——判词「一致（主列表；三副腿未接→§8）」亲读复核**维持**（主列表腿 probe215 铁证＋三腿锚互洽＋§8 挂账逐腿细化立档）＋**worklist 位 43 rns ["R227"] 维持零勘正**。
- 00-总表 :121 判定列键级精化（「已接（approval.js:3(码注×27)）」→「部分接（主列表腿同号直用·R227 判词域维持·三副腿+附件+detail 未迁②P4＋④P3＋④P4）」·R 列 R227 维持）＋00b :60 判定列随精化。

## ⑦ 真缺口立档（③.9）

| ③.9 | 池 | 内容 | 锚 |
|---|---|---|---|
| ②P4→**已实施候验**（299 批） | 查询面池 | **预置过滤 parentid<>'$$$$$$$' 未随迁**（旧 doQuery :136 createCondition 单位树虚根排除＝活过滤设计行为〔aab301 tree 条件族配套·同 R215 活过滤判明口径〕vs 新 loadAzad 零隐含过滤＝首查行集形状差·候选隔离月实弹对拍） | azad_cont.js :131（勘误批 s1 勘正·原 :136 系闭括号带）verbatim＋approval.js :188-:196（s1: 实头 :188） |
| ④P3（强） | 界面件池 | **三副腿＋附件腿＋detail 弹窗腿整域未迁**（§8 行 2 挂账逐腿细化：腿1 变更历史 AB06〔:87＋ab06Store＋grid_2 7 列〕＋腿2 联系人 AB07〔:107＋ab07Store＋grid_3 12 列〕＋腿3 信封打印〔:150 v_ab01_ab07Store＋LODOP＋azad_print〕＋附件腿 doFile :48-69 azaa_dialog_filelist.jsp 跨页复用＋detail 弹窗 azad_dialog_detail 66 字段〔registry detail 码在册零前端消费〕·registry 主码 5 stores 全族通路备＝ab06/ab07/v_ab01_ab07 三 store 同码在册零消费） | azad_cont.js :48-69/:71-115/:138-173 verbatim＋interactions.json 主码 5 stores＋azad_dialog_detail.js :11-19 |
| ④P4 | 界面件池（弱） | **条件族 15→1＋列族 22→8 并案**（旧 15 条件〔含 aab301 tree＋aae036 range＋aaa030 QS 三列 popup aaa031/aaa032/aaa033＋bae011〕vs 新 1 条件 aab004__like；旧 tab1 22 列〔fixed 2＋header 20·toolbar export=1 print=1〕vs 新 8 列〔aab001/aae004/aae005/aab301 系新列·旧 aab00a/aab00b/aab00c/aaa021/aab003/aab020/aab048/aab054/aab022/aab021/aae007/aab049/aab013/aab014/aae006/关联经办人 bae019 16 列新无〕） | azad_cont.jsp :28-:159/:160-:194＋approval.js :509-:529 |
| ⑤1 | —（不立档） | 进页形制形变（旧无自动查询 safe vs 新 lazy-load 点击页签即查）＋10册 行漂注（勘误批 s2 勘正：原注「:467-474→现 :517-527」两段均超 EOF 系本册注记自身失真·§8 行 2 真锚＝:349）＋00-总表 :121 码注×27 判定依据随键级精化如实记＋页签 label verbatim 恰合 | — |

## ⑧ ⑥死组申报（不占行）

connect 10 条全活（**零注释死**如实记）；**:8 getRS("tc9wStore_grid").reset() 死引用候选**（az/a/d 6 ds 全清单无 tc9wStore_grid＝page_init 引用不存在 store·行为面 reset no-op 或抛错候实弹·静态面死引用如实记）；**:163 PRINT_DESIGN 注释死**（doPrint 内打印设计模式行注释·PREVIEW 活）；debugger 残迹域如实记；detail 弹窗 jsp 内死键未逐字段考（66 字段整域未迁立档在先·弹窗内死件不另计）。

## ⑨ probe215 运行时一证（只读·写键全不点）

verdict=true·证据 work/probe215_live.json＋p215_old_azad.png＋p215_new_azad.png：旧 azad（8091 az/a/d/azad_cont.jsp·JSESSIONID cookie 注入 213 同法）btns 4 verbatim＋labels 16＋flds 72＋funcs doQuery/doReset/doPrint/doFile/tabButtonEvent 全 function＋reqs 无 ab01 REQ（进页无自动查询 safe·仅 gearcache 字典 POST 两支）＋pgerr 0（**写键附件管理/信封打印全不点红线**·gridRows 29 系网格骨架非数据行如实记）。新 8080 ?tab=approval＋点击页签法 tab-azad（213d 课形制）：tabhit true＋reqs 铁证 REQ-azad_cont-ab01Store-Query?store=ab01Store_QueryList&page=1&pageSize=10 verbatim＋pgerr 0（查询腿 lazy-load 触发＝读操作·信封打印/附件管理 disabled 全不点）。PG 侧不涉（AB01 986 行集系 10册 :41 在册登记·本册立档系前端承载面·主码通路 probe215 实弹已证）。

## ⑩ 错配专条＋三层存活性

azad 卷 grep `azaa\|azab` 命中仅 1 行＝azad_cont.js :53 azaa_dialog_filelist.jsp 附件弹窗跨页复用（**合法固有命中**·tableName AB01 附件域与 azaa 共用弹窗件）；azad jsp/detail js 零命中（work/mg_azad2.txt 0 行）；azad 卷 grep `tdaa\|tdab\|tdac\|tdca\|tdiw` **零命中**（work/mg_az_td.txt 0 行真值）；tdiw 卷反向 grep az 串 6 行全＝baz001/baz002（TC40/TC90 表固有字段·word-boundary 从严判明 baz≠azad 非页面码·work/mg_tdiw_az.txt）。三层：键层＝probe215 旧 4 键实拍（查询/重置/附件管理/信封打印）＋新页签 tip 三处实拍（信封打印/附件管理 disabled 可视）；connect 层＝10 条全活零注释死；REQ registry 层＝主码 5 stores 全族＋detail 码两码在册实查（interactions.json）＋主码新侧同号直用实文亲读（approval.js :189-:196）＋probe215 运行时 URL verbatim＋detail 码零前端消费如实记。

## ⑪ 实施备案（345 批·波 A「az 档案域批」P3 一行摘池·回执 346）

- **定谳**：单 345 波 A 兑现＝P3 三副腿+附件+detail 整域一行摘池→已实施候验（04-gap §二 P3 cell＋池④ 47→44·强 10→7·回执 346）；余 P4×2 弱维持 (a) pending（②1 预置过滤＋④1 条件/列族并案）。
- **三副腿**：腿1 变更历史 AB06＝tab2 azadLoadAb06（ab06Store setCondition aab001·grid 7 列＝旧 :87 grid_2 同构）＋腿2 联系人 AB07＝tab3 azadLoadAb07（ab07Store·grid 12 列＝旧 :107 grid_3 同构）＋腿3 detail 弹窗＝「单位基本信息查询--详细」66 字段（ab01Store_detail GET·azad_dialog_detail 承载形变）；门文案＝doFile :66「请先选择单位基本信息!」verbatim 复用（半角叹号·approval.js azadGate before-leave warning 承载形变＝旧 MessageBox.alert verbatim 文案）。
- **腿内拆挂两子腿**（335 P5 先例形·wb-dsf-tip 东软对应位置标注在册）：信封打印＝旧 doPrint :138-173 v_ab01_ab07Store 多选+PrintCenter LODOP azad_print 模板 PREVIEW——LODOP 打印域基建缺位＝子腿拆挂挂账候后续波次；附件腿＝旧 doFile :48-69 azaa_dialog_filelist 跨页弹窗（tableName AB01 附件域与 azaa 共用）——SYS_FILE 服务端基建缺位＝I065 P4 挂账批（344 裁③）候基建波次。
- **EP el-tabs 门净发现**（新取材课·与 azba 同族＝345 批唯两处）：azadGate :before-leave（未选中点变更历史→warning「请先选择一条基本信息！」verbatim 强回结果列表）＋azadTab @tab-change 装载分离（approval.js·机制定谳与 repro 见 I068 册 §⑪ 同条）；323 课 setup return 暴露恒行兑现。
- **旧源锚**（铁律10 实文亲读）：doQuery :136/doFile :48-69/doPrint :138-173/tabButtonEvent＝227 批 probe215 实录＋343 批 343_kanA_strong10.log 基线沿用；新仓注释转述只作线索不作依据。
- **T2 双层实弹**：probe345 Q1-Q3（ab06 unit529/ab07 unit2/detail unit41 纯读真接腿）＋ui345 U7（未选中点变更历史→warning 强回）＋U8（单位查询 1 行→点行→tab2 ab06Store GET→详细弹窗 ab01Store_detail GET→关闭·azad 面 POST=0 纯读）＝对 app43；三重放 probe337 15/15＋probe335 20/20＋probe341 26/26 全绿。
- **六绿谱系＋运行态三证**：seq_lineage345.sh 四 gate 全绿＋app43 三证（PID 1173755＋jar 21:16＋Started 21:16:17.319·work/ddcp345/345_runtime_three_proofs.log）＝与 I068 册 §⑪ 同批同档。
- **自产物注类**（329 规范）：与 I068 册 §⑪ 同批六脚本（scripts/ddcp345 类 2）＋work/ddcp345 盘档（类 1 gitignore）。
- **恒行**：azad 面＝纯读零 POST（U8 自证）＋本批自产物=probe/ui 夹具行（9e8 显式键·用毕即清）＋audit 留痕不清场＋DDL 面=仅 rainbow_rcpq ac01 bae_void 加列（I068 册同款）＋rainbowpq 仓零写＋零部署树写＋凭据零字面量。
- **复测指引**：`python3 scripts/ddcp345/probe345.py`（Q1-Q3 腿）＋`python3 scripts/ddcp345/ui345.py`（U7/U8 腿·work/ddcp345/345_ui_run6.log）＋`python3 scripts/ddcp345/345_v3_checks.py`。
