# I014-tdbt 应发工资花名册核对（B1 位 61·第 62 份·243 批）

**判定＝部分接（②1④3⑤1＝5 行档·立档 4）**·R208 判词纯一致＝查询腿通路维持·**registry 恒行变体**（实码 REQ-1a2f06e2d2ee47e1a17556dac89dc466 1 卡·grep 'REQ-tdbt'=0 勿误判无卡）·**新载体=query.js :50 查询面族非 approval.js GRIDS**（恒行不适用如实分记）·title 无出入如实记。〔299 批回执 300：②P4 QS 数据源活过滤已实施摘池（形态改铸候裁＝QS→unit 下拉）〕

母锚：盘点表 :219 verbatim `| R208 | 查询面全图(09) | :39 | 一致 | 应发工资花名册核对(bt) | 结合部 | 批1 |`；09册 :39 行 `td/b/t/tdbt·REQ-1a2f06e2…（tdbt_cont.js:62）·tc93_checkStore_1→TC93_CHECK（tc93_checkStore_1.ds.js:17）`——grep -n 实钉 verbatim 恰合**零行漂**（:62 实码＋ds :17 rowSetName 双锚恰合）＋:138 证③ `tdbt_cont.js:62` 恰合。

## ① R208 判词纯一致双腿证据链（旧源实文出处全附·铁律 10）

tdbt_cont.js 73 行全卷亲读（4 文件卷：cont js 73 行/jsp 121 行/tc93_checkStore.ds.js 与 _1.ds.js 各 536 行 63 列 IDENTICAL）：

- **查询腿（双通道）**：doQuery :46-:74〔:47 form_1.validate() 必录门＋:48-:50 三参（aae011 当前用户＋atb930 qs 结算单元＋atc931 工资所属年月）＋**:51 `var proName = "PKG_工资发放.PRC_工资花名册前台"`**＋:52 paraIn [atb930,atc931,aae011]＋:54 lemis.util.getProcedure 调用＋:55-:59 appCode==-1 errMsg 透出「生成应发工资花名册出错…」＋**:61 getDS("tc93_checkStore_1").setCondition(getDS("tc93_checkStore").createCondition("form_1",""))**＋**:62 setInteraction("REQ-1a2f06e2d2ee47e1a17556dac89dc466")**＋:63 query＋:64 grid_1.getBinding().setDataStore〕＝**过程前置重建→实码查询**双通道·else :68-:71 showMsg「请校验必录项！」。
- ↔ 新 query.js :50-:51 bt 项 verbatim：`{ key: "bt", label: "应发工资花名册核对", page: "派遣工资 tdbt_cont", note: "TC93_CHECK 核对视图(ALIVE); PRC_工资花名册前台在册", sort: "aae036", q: "REQ-1a2f06e2d2ee47e1a17556dac89dc466" }`＝**查询面族载体**（TABS 直挂 q·approval.js GRIDS 恒行不适用如实分记照 I032/I037 先例）·probe243 new_tdbt target_reqs `REQ-1a2f06e2…?page=1&pageSize=10&sort=aae036&order=desc` verbatim 命中＝首签课「目标 REQ 命中」查询面变体。
- R208 判词域＝查询腿通路（实码 REQ query 通＋TC93_CHECK 表证实 API routedTo/table）＝纯一致恰合维持。

## ② registry 恒行变体段（本单新知·恒行 2 增补）

tdbt 交互码非「REQ-tdbt」前缀——实码 `REQ-1a2f06e2d2ee47e1a17556dac89dc466`（interactions.json grep -c＝1 卡·哈希码形制）·grep 'REQ-tdbt'＝0 勿误判无卡（单载预警兑现·运行时 probe243 在网双证）。「registry 卡数=page 同前缀码数」恒行增补变体口径＝**卡数按页实码取**。

## ③ 双通道甄别段（PRC 前台过程腿）

- 旧查询动作＝**业务前置过程**：doQuery :51-:54 先 getProcedure PRC_工资花名册前台（重建 TC93_CHECK·TdWageCases.kt :31 注释「TC93_CHECK 重建(UNION 双支合同族 ORDER BY AAE036, checkid=seq)」）→成功回调才 :61-:64 实码 REQ query。
- 新侧＝tab 点击直挂 REQ 单腿（无 PRC 调用）＝**过程腿未挂**·通路在册（/proc 212 清单含 `PKG_工资发放.PRC_工资花名册前台`＋TdWageCases.kt :525 `override fun procName() = "PKG_工资发放.PRC_工资花名册前台"`＋query.js note :50「PRC_工资花名册前台在册」语源恰合）＝**通路备而 UI 缺**照 I023/I032 口径**立档④P3 弱**·行为差如实记＝新侧查询结果系同步快照非实时重建（TC93_CHECK 系同步表族 PG 只读·重建不发生）。

## ④ 真缺口立档 4

1. **②P4 QS 弹窗数据源活过滤未随迁→299 批已实施候验（清册 ②P4 行随动·形态改铸候裁＝旧 QS 弹窗 setBindingVars→新 bt 页签 unit 下拉 settle-units?zzz011 数据源收敛·操作步对照见清册）**：cont :11-:16〔:11 `if(!isLeader())`＋:12 `var value = " zzz011= '"+getUserInfo()["aae011"]+"' "`（quicksearch 过滤条件）＋:14 else "1=1"＋:16 qs_atb930.setBindingVars("value", value)〕＝**非 leader 时结算单元 QS 弹窗行集按经办人 zzz011 过滤**——I032-tdab QS 预置过滤 setBindingVars 同款形制（②P4 先例）·新 query.js 载体无此过滤（QS 通用组件无 leader 分支·grep query.js isLeader=0 实锤）＝池②立档。
2. **④P3 弱 PRC 前台过程腿**（§③·通路备而 UI 缺）＝池④弱 1。
3. **④P4 列族漂移＋QS/条件族并案**（照 I037 口径）：旧 jsp :87-:113 header 22 列 renderType（aac003 姓名/aac002 证件号/atc931 工资所属年月/atb931 结算单元名称/atc937 工资发放次数/aac004 性别/atb90r 合同状态/aaa301 社保缴费基数/aaa201 社保参保年月（前台）/aaa202 社保停保年月（前台）/aaa101 社保参保属地/aaa302 医保缴费基数/aaa601/aaa602/aaa111/aaa303/aaa501/aaa502/aaa121/aae019/aae020/aae036·probe243 旧截图 15 列可见横向截断）vs 新查询面动态列默认 12（ths atc0a0/aae002/atc900/atb930/atb931/aab001/aab004/aaa030/aaa031/aaa020/aaa021/aaa001·63 池 wb.qcols 可勾选）＝**默认面交集 1（atb931 结算单元名称）**·旧 22 列全⊂ds 63 列池（可勾选补齐）＝查询面族形制如实记照 I037/I051 口径＋qs_atb930 tb93 popup 单列（jsp :48 QuickSearch configId tb93·popup structure rows [atb931 结算单元名称 250px]）＋条件族等值六字段（工资所属年月/结算单元/工资发放次数/姓名/公民身份号码/合同状态·probe243 旧截图 labels 六字段 verbatim）＝池④弱 1。
4. **④P4-2 导出腿**：jsp :114 toolbar `individual="true" paging="1" export="1"`＋probe243 旧截图下载图标两枚实拍＋09册 :39 判定节未登记＝**本册新立档**（tdgc/tdgb/tdgh/tdgi/tdga 同款·新侧查询面通用「导出列表」disabled tip）＝池④弱 1。

## ⑤ 五形制

1. 进页 safe→lazy 形变：旧 page_init :2-:18〔:5/:6 查询/重置 connect＋:7/:8 行点击选中＋:9/:10 qs onSelect/onClear＋:17 resetForm() **无 query 直调**〕＋probe243 旧截图「本页共0条记录 共0条记录」safe 实锤（action_reqs 1 条系 qs/Cascade 初始化非 query·网格空实证）vs 新点击页签即查＝⑤1-1 如实记（I041/I021 口径）。
2. jsid_atc931 所属年度预填＝form 条件默认值形制非②P4（cont :34 `jsid_atc931.setValue(unieap.dateFormat(lemis.util.getCurrentDBTime(),'yyyyMM'))`＋probe243 旧截图「202612」实拍）＝照 tdgf aae100 通例口径·行为差如实记（旧进页预填当前月 vs 新无预填）。
3. 承载形变：表单＋网格查询面（form_1 六字段＋grid_1）→查询面族动态列面板（wb.qcols 勾选）。
4. 列头中英双行（查询面族标准形制·ths「主键atc0a0」形）。
5. 行序形变：旧 orderType:'client' 自然序＋无 setOrder vs 新 sort=aae036 desc（query.js sort 键·probe243 URL verbatim）。

## ⑥ 死组

tdbt_cont.js 73 行全活零注释死（行尾注释不算死码·死组空卷申报不占行）。

## ⑦ probe243 四段＋API/PG

- verdict=true·写键红线全不点（查询键亦未点·safe 铁证形制）·pgerr 全 0。
- **旧 tdbt（8091）**：两板「查询条件/查询结果」（jsp :25/:85·probe243 panes 探测零命中系选择器形制课·以 jsp 亲读＋截图铁证为准）＋条件区六字段（工资所属年月「202612」预填实拍＋结算单元 qs 黄底带 i/放大镜图标＋工资发放次数＋姓名＋公民身份号码＋合同状态）＋查询/重置两键（visible `jsid_query:''/jsid_reset:''`·btn_save_1/btn_save_2 absent＝无保存键实锤）＋结果网格中文列头（姓名/公民身份号码/工资所属年月/结算单元名称/工资发放次数/性别/合同状态/社保缴费基数/社保参保年月（前台）/社保停保年月（前台）/社保参保属地/医保缴费基数/…横向续）＋**「本页共0条记录 共0条记录」safe 实锤**＋下载图标两枚＋pgerr 0。
- **新 tab-bt**：tabhit/rendered 双 true＋target_reqs `REQ-1a2f06e2d2ee47e1a17556dac89dc466?page=1&pageSize=10&sort=aae036&order=desc` verbatim（sort 参数在网恰合 query.js sort 键）＋动态列面板＋pgerr 0。
- **API 直击**：store tc93_checkStore_1/table TC93_CHECK/cols_n 64（ds 63 列＋1 API 面如实两数并存照 I037 口径）/**total 93014**。
- **PG 实测**：tc93_check=93,014——**恰合 API total 零漂**·aa92=2/aa93=17（I015 册 §⑩）。

## ⑧ 错配卷＋双副本

- 错配卷：mg_243_t_fam.txt（tdbt 卷 td 他页族 PCRE 零）＋mg_243_t_oob.txt（word-boundary 集外零·td/b/t 4 文件归属单一·与 tdga 卷双向互锁）。
- 双副本 diff -rq **4=4 全 IDENTICAL**（cont jsp/js＋tc93_checkStore.ds＋tc93_checkStore_1.ds〔真路径=webapps/rcpq/pages↔webapps/rcpq/lemis/pages〕）。

## ⑨ title 无出入一句如实记

登记名「应发工资花名册核对」＝R208 行名＝09册 :39 行名＝菜单文档 应发工资花名册核对.md :5（亲读 verbatim `## 人才派遣管理 › 员工管理 › 应发工资花名册核对`）＝新 label query.js :50 verbatim 恰合——**无出入非候裁件**·旧 jsp 两板「查询条件/查询结果」无页面级板名＝三案三形第三形格局但四证（含 worklist title）恰合·00-总表 :68 页名列 verbatim 不动。

## ⑩ 业务逻辑对照表

| 行为 | 旧行为＋旧源出处 | 新行为＋新源出处 | 判定 |
|---|---|---|---|
| 进页 | safe：page_init :17 resetForm 预填当前月·无查询（tdbt_cont.js:17＋截图 0 条） | lazy-load 点击页签即查（query.js TABS） | 形变如实记（⑤1-1） |
| 查询动作 | 双通道：doQuery :51-:54 getProcedure PRC_工资花名册前台 重建 TC93_CHECK→成功后 :61-:64 实码 REQ query（tdbt_cont.js:51-:64） | tab 点击/查询直挂实码 REQ 单腿（query.js :50） | **④P3 弱立档＝过程腿未挂·通路备而 UI 缺**（查询结果=同步快照非实时重建） |
| 查询条件 | form_1 六字段＋qs_atb930 快选＋atc931 预填当前月（jsp :25-:48＋:34） | 动态列面板过滤条件（查询面族） | 形变如实记 |
| QS 弹窗数据源 | 非 leader zzz011=aae011 setBindingVars 活过滤（tdbt_cont.js:11-:16） | QS 通用组件无过滤→299 批已实施＝unit 下拉 settle-units?zzz011（query.js leaderOnly 面） | **②P4 立档**（I032 同款） |
| 列族 | header 22 列（jsp :87-:113） | 默认 12/63 池可勾选＝交集 1（atb931） | **④P4 立档**（查询面族口径） |
| 导出 | jsp :114 toolbar export="1"（下载图标两枚实拍） | 无导出通道（通用键 disabled tip） | **④P4-2 立档** |
| 行集 | 点查询后 TC93_CHECK 当次重建行集（:51-:64） | TC93_CHECK 同步快照 93,014 行（PG 恰合 API） | 行集同源（快照差如实记不判漂·231 批恒行） |

## ⑪ 联动预告

本册立档 4（②1＝池②+1＋④3＝池④弱 3）＋tdga 立档 1（池④弱 1）＋tdgc ④P4-1 裁准波 +1→清册联动 work/link_243.py。

## ⑫ 候裁汇总

title 无出入（非候裁）·approval.js/query.js note 两处「PRC_工资花名册前台在册」语源恰合在网（如实记非候裁）·registry 变体口径候指导方收编恒行 2。
