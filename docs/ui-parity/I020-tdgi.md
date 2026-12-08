# I020-tdgi 超龄退休提醒——B1 第 56 份全键级（237 批·2026-12-08）

> worklist 位 55 `{"in":"I020","code":"tdgi","n":1,"title":"超龄年龄及退休提醒时间设置","risk":"结合部","vols":["10"],"rns":["R222"]}`
> **判定＝已接（①1④2⑤1＝4 行档·立档 2）**·R222 判词「一致」判词域＝查询＋保存双腿通路（旧 24 行极简卷·I022 tdgj 同族形制）·新侧＝approval.js GRIDS 族 tdgi 页签（:42-:46 配置驱动＋saveG :111-:122〔x2③ 241 验收勘正：函数体实终 :122·:123 空行 :124 注释行原误并入区间·亲验 approval.js:111-:122〕 消费）
> **aaa991='2' 预置过滤甄别定谳＝已随迁·非②P4 缺口**（§③ 实读后申报·fixed 机制＋probe220 运行时铁证双证）
> **title 出入第四例申报候裁勿径改**（§⑨ 四证段·rns ["R222"] 不动·worklist title 不动·照位 48/49/53 先例）

## ① 判定证据链（双腿同号直用已接面）

- **旧双腿**：tdgi_cont.js 24 行全卷亲读（grep -n 实钉）——page_init :1-:12〔:6 `getDS("aa99Store").setCondition("aaa991 ='2'")` 预置过滤＋**:7 `setInteraction("REQ-3363f6add78f46d4b3c0841e02d82aa6")`**＋:8-:10 `query(function(){ grid_1.getBinding().setDataStore(...) })`＝**进页自动查询**＋:12 connect btn_save_1→doSave1〕；doSave1 :13-24〔:16 `isModifiedAndValidate([grid_1])`＋**:17 `setInteraction("REQ-0b844c5b381e4377baee5ef9aed16d97")`**（update）＋:18 save＋:20「保存成功」〕。母锚 10册 :36 行 6 verbatim「6 ｜超龄退休提醒(tdgi)｜td/g/i/tdgi｜超龄年龄及退休提醒时间设置（审批.md:234…）｜aa99Store→AA99（td/g/i/aa99Store.ds.js:17）｜tdgi_cont.js:7（REQ-3363f6ad…）/:17（REQ-0b844c5b…）｜aa99Store/AA99 aaa991='2'→1 行｜一致｜」——**双 REQ 锚 :7/:17 verbatim 恰合零行漂**（grep -n 实钉复核）。
- **ds 三证**：aa99Store.ds.js :17 rowSetName `com.neusoft.lemis.apps.entities.baseDB.A.AA99`（aaa990 主键「主键」）。
- **新双腿已接（GRIDS 配置驱动）**：approval.js :42-:46 tdgi 项亲读——`label: "超龄退休提醒"`＋`area: "超龄年龄及退休提醒时间设置"`＋note「AA99 aaa991='2' 段(服务层存活页未实测卷 11)」＋g 配置 `{t:"AA99 超龄设置", store:"aa99Store", q:"REQ-3363f6add78f46d4b3c0841e02d82aa6", save:"REQ-0b844c5b381e4377baee5ef9aed16d97", pk:"aaa990", fixed:{aaa991:"2"}, cols:[aaa992,aaa993,aaa994,aaa995]}`——**q/save 双码各归恰合**：查询腿＝REQ-3363f6ad↔旧 :6·保存腿＝REQ-0b844c5b↔旧 :16。
- **save 消费逻辑亲读**：saveG :111-:122〔x2③ 241 验收勘正：函数体实终 :122·:123 空行 :124 注释行原误并入区间·亲验 approval.js:111-:122〕 `if (!g.save) return warning("该页无保存通道(只读)")`（tdgi save 非空→有保存通道）＋:118 `api.interaction(g.save, {rows:[row], aae011:…})`＝**rows 整行消费**（I022 tdgj 同款形制·UpdateExecutor 元数据白名单）＋:119「已保存 (改 X 增 Y)」＋:120 loadG 刷新。
- **registry 双卡甄别**（恒行：卡数＝registry page 同前缀码数）：grep page=tdgi_cont.jsp 恰 2 卡（:3160/:3171）——REQ-3363f6ad＝type Q·method query·stores [aa99Store]；REQ-0b844c5b＝**type M·method update**·stores [aa99Store]——**码-键-函数三向恰合**（:12 save 键→doSave1→:16 REQ）。前缀甄别：`"REQ-tdgi` grep 计数=0（grep_exit=1 真值）＝**两码均哈希码非 tdgi 前缀码**（照 I022/I032 哈希码先例甄别·page 卡数恒行自洽）。
- **probe220 运行时铁证**：URL verbatim `/interaction/REQ-3363f6add78f46d4b3c0841e02d82aa6?store=aa99Store&page=1&pageSize=10&aaa991=2`（点击 #tab-tdgi·**`&aaa991=2` fixed 参数进 URL 实锤**·reqs 在网）＋旧侧 `POST /rcpq/ria_pojo.do?method=action&` 进页自动查询铁证（REQ 码在 POST body·217 课形制）＋**保存键红线不点**。
- **API 直击**：`/interaction/REQ-3363f6ad…?store=aa99Store&page=1&pageSize=1&aaa991=2` → routedTo=LemisBusinessMgrPoJo.query·store=aa99Store·**table=AA99**·cols_n=15·rows_n=1·**total=1**——恰合 10册「aaa991='2'→1 行」＋PG 同值（§⑩）。
- **PG 实测**：aa99 全表=2·aaa991='1'=1·aaa991='2'=1（§⑩）。

## ② R222 亲读段（判词纯一致·判词域双腿维持）

- 盘点表 :233 verbatim `| R222 | 审批面(10) | :36 | 一致 | 超龄退休提醒(tdgi) | 结合部 | 批1 |`——判词行本体纯一致·判词域＝查询＋保存双腿通路（10册 :36 母锚双 REQ＋ds 三证恰合·本批两半亲读维持）。
- 10册 :96-:100 判定节亲读：「**tdgi 超龄退休提醒**（判定=一致）」＋证③ 旧 :7/:17＋「新侧 [新·代码] approval.js:44-46 同码＋`fixed: aaa991:"2"` → 实弹 1 行。AA99 同表双段（tdgh='1'/tdgi='2'）」——**fixed 机制系 10册既有亲读**·本批复核恰合（§③）。
- 判词域外如实分记（同 R007/R212/R200/R224 口径）：承载形变（rowEdit 行内编辑→表单编辑）＋进页自动查询形变＋列头形制→§⑤1 形制注·不立档。

## ③ aaa991='2' 预置过滤甄别定谳段（237 单义务·实读后申报·非②P4 缺口）

- **义务原文兑现**：237 单 §二乙「旧 store 是否带 aaa991='2' 活过滤（ds 或 cont 预置）·新侧 GRIDS q 是否同款——若未随迁系②P4 预置过滤族候（I032 aae100='1' 同族·勿预判·实读后申报）」。
- **旧侧实读**：aa99Store.ds.js 全层无 aaa991 静态过滤（ds :17 rowSetName AA99 纯实体绑定）——**活过滤系 cont 层**（page_init :6 `setCondition("aaa991 ='2'")` 进页设置·store 层活过滤形制·I032 qs_1.setBindingVars 同族）。
- **新侧实读**：GRIDS tdgi 项 `fixed: { aaa991: "2" }`（:45 verbatim）＋**消费实锚 loadG :94** `iquery(g.q, Object.assign({store, page, pageSize}, g.fixed || {}))`＝fixed 并入 query 参数直传服务端＋**运行时铁证 probe220 URL verbatim `&aaa991=2` 在网**＋**API 直击带 aaa991=2 total=1**（服务端过滤生效·不带则全表 total=2）。
- **辅助锚**：pickG/newG 表单填充（:109 `if (g.fixed) Object.assign(cfg.form, g.fixed)`＝编辑/新增时 aaa991 段值保持不被改·设计细节在网）＋tdgh 同款 `fixed: { aaa991: "1" }`（:40·AA99 同表双段姊妹页）。
- **定谳：已随迁·非②P4 缺口**（10册 :100「fixed: aaa991:'2' → 实弹 1 行」既有亲读本批复核恰合）——⑤1 形制形变如实记：旧 cont 层 store setCondition→新 query 参数 fixed（行为同款行集同源 1 行·形制异如实记）。
- 对照记：**同批 tdgf aae100='1' 系 form 条件默认值形制未随迁**（I021 册 §④·行为差 4,130 行·照通例注记口径）——同批两册预置甄别结论相反（tdgi 活过滤已随迁 vs tdgf 默认值未随迁）·形制异如实分记勿混。

## ④ 真缺口立档 2（④P4 列族微漂＋④P4 导出腿）

- **④P4-1 列族微漂（立档 1·交集型）**：旧网格 4 列（renderType aaa993/aaa994/aaa995/aae013·jsp :28-:31＋probe220 旧截图中文列头 verbatim「女超龄年龄（周岁）/男超龄年龄（周岁）/退休提醒时间/备注」）vs 新默认 4 列（cols aaa992/aaa993/aaa994/aaa995·approval.js :45＋probe220 新截图 verbatim 字段名直用·aa99 池 15 列可勾选〔API cols_n=15〕）＝**交集 3**（aaa993/994/995）·旧 aae013「备注」新无·新 aaa992 新有（probe220 实拍空值列·首列）＝列族微漂如实立档（4 列差 1·交集型口径）。
- **④P4-2 导出腿（立档 1·I046 同款口径）**：旧 jsp :33 toolbar `individual="true" paging="1" export="1"`＝**unieap 网格内置导出属性**（10册 :96-:100 判定节未登记＝本册新立档·照 I046「toolbar export="1" 导出腿未迁」先例）·新侧 GRIDS 通用「导出列表」disabled tip 键在网（approval.js :436-:438 note「未接线: 无后端导出通道(报盘 POI 域另行评估)」·probe220 新页截图灰置键区实拍）＝诚实面已建·导出通道挂报盘 POI 域二阶段。
- 其余零缺口：查询腿✓保存腿✓注册双码✓消费双码✓预置过滤✓（§③）——旧侧无弹窗无 QS popup（jsp 无 dialog 无 QuickSearch）·无独立删除腿（GRIDS 通用「删除」灰置键系新侧通用族·旧侧无删除键恰合）。

## ⑤ ⑤1 形制注（不立档·如实记·2 行档来源）

- **⑤1-1 承载形变**：旧 4 列网格 `edit="{editType:'rowEdit',singleClickEdit:true}"`（jsp :25·行内单击编辑）→新 GRIDS 表格＋表单编辑（pickG :100-:107 行选中→form 填充→saveG :118 rows 整行传）——I022 tdgj 同款「写能力保留系升级非收窄」如实记＋**固定列保序**（newG/pickG fixed 预填 aaa991 段值·§③辅助锚）。
- **⑤1-2 进页自动查询形变**：旧 :6-:10 进页即查（setCondition+setInteraction+query 直调·probe220 旧 `method=action&` POST 铁证）vs 新 lazy-load 点击页签即查——I046/I063 同款真形变口径（vs tdgf safe 同款异如实分记）。
- **⑤1-3 预置过滤形制形变**：cont 层 setCondition→query 参数 fixed（§③定谳·行为同款）。
- **⑤1-4 列头形制注**：GRIDS cols 字段名直用无中文 label（新表头 aaa992-995 verbatim）vs 旧中文列头「女超龄年龄（周岁）/男超龄年龄（周岁）/退休提醒时间/备注」（probe220 旧截图 verbatim）——I022 同款·列头中文化候选候二阶段。
- **⑤1-5 行序形制**：新侧「主键升序同旧系统」注在网（probe220 截图 verbatim）＋旧 1 行无序差——形制记。

## ⑥ 死组（申报不占行）

- tdgi_cont.js 24 行全活零注释死（`grep '^\s*//'`=0·grep_exit=1 真值）＝⑥死组空卷申报（I022 tdgj 27 行极简同族·本卷 24 行更简——无 PagingManager 置空函数）。

## ⑦ probe220 四段＋API 直击＋探针课

- **旧 tdgi（8091）**：TitlePane「超龄年龄及退休提醒时间设置」verbatim＋网格 4 中文列头＋**1 行实数据 49/59/60**（女超龄 49/男超龄 59/退休提醒 60·备注空）＋「本页共1条记录 共1条记录」＋保存键在网＋reqs `POST /rcpq/ria_pojo.do?method=getIndividual&path=…tdgi_cont.jsp`＋`POST /rcpq/ria_pojo.do?method=action&` **进页自动查询铁证**＋**保存键红线不点**＋pgerr 0。
- **新 8080 tab-tdgi**：tabhit true＋reqs 铁证 REQ-3363f6ad…?store=aa99Store&page=1&pageSize=10&**aaa991=2** verbatim（fixed 进 URL）＋表头 aaa992/993/994/995 四列字段名＋1 行实数据（49/59/60·aaa992 空）＋「共 1 条」＋查询/新增/保存键在网＋删除键灰置（GRIDS 通用族·旧侧无删除键恰合）＋pgerr 0。
- **API 直击双通**（甲册共段）：tdgi→table=AA99 cols_n=15 total=1；tdgf→table=TC90 cols_n=203 total=53017。
- **探针课**：甲册共段（panes 选择器零命中以 jsp :24 亲读铁证为准＋ths 全 DOM 前 12 系隐藏页签残留真列以截图为准＋GRIDS 首签课恒行）。

## ⑧ 错配六卷＋双副本

- 错配六卷全零（甲册共段·产物 work/mg_237_*.txt）：tdgi 卷 tdgf 串零＋`tdgf|tdgj|tdgc|tdgg|tdgh` 五族 PCRE 零（mg_237_i_fam.txt）＋word-boundary 集外零（mg_237_i_oob.txt）·td/g/i 3 文件归属单一。
- aa99Store 同名甄别：aa99Store 系 td/g/i 页属（tdgh td/h/? 页 aa99Store 异目录同实体——tdgh 系 I 系已立档域·GRIDS 双段姊妹页 fixed 异值同 store 名·jsid 页作用域隔离无害如实记）。
- **双副本 diff -rq 全 IDENTICAL**：td/g/i 3=3 文件（cont jsp/js＋aa99Store.ds）＋td/g/f 6=6（甲册）〔真路径=src/main/webapp/pages↔work/rcpq_backup_20261126_pre_fresh/lemis/pages·228 裁准形制〕。

## ⑨ title 出入第四例四证段（候裁勿径改·rns 不动·worklist title 不动）

- **出入**：worklist 位55 title「超龄年龄及退休提醒时间设置」vs 四证齐「超龄退休提醒」——①盘点表 :233 行名 verbatim「超龄退休提醒(tdgi)」②10册 :36 行名 verbatim「超龄退休提醒(tdgi)」③新 label approval.js :42 verbatim「超龄退休提醒」④probe220 新页签高亮 verbatim「超龄退休提醒」。
- **语源考据**：worklist title 系 10册 :36 **第四列菜单文档名** verbatim「超龄年龄及退休提醒时间设置（审批.md:234…）」＝旧 jsp :24 TitlePane title verbatim（**菜单文档登记名＝旧页面板名本身**）。
- **格局与位 53 同构**（第三例·险金户信息维护→险金户信息）：菜单文档名（孤位）vs 裁决锚行名＋新 label＋运行时页签（三证齐）——照位 48/49/53 先例**应勘正 worklist 位55 title「超龄年龄及退休提醒时间设置」→「超龄退休提醒」·申报候裁勿径改**（rns ["R222"] 不动·title 字段不动·随回执申报）。
- 差异点如实记：**新侧 area 字段恰系「超龄年龄及退休提醒时间设置」verbatim**（approval.js :42·area=旧页面板名·登记名在新侧 area 保留）＝登记名与裁决名同源不同位·非登记错误（位 53 同款性质）——勘正对象＝worklist title 字段语源归属（登记名→裁决名）·非菜单文档内容。

## ⑩ PG 实测汇总

- aa99 全表=2·aaa991='1'=1（tdgh 段）·aaa991='2'=1（tdgi 段·API total=1 恰合 10册「→1 行」·probe220 旧新两截图 1 行 49/59/60 同源）·tc90=53,017/aae100='1'=48,887（甲册）。

## ⑪ 清册联动预告（237 批·python 实算闭合·甲册共段）

- 见 I021 册 §⑪（档位 54→56·I021=3 行档＋I020=4 行档〔②④型占行·①⑤1 不占照 I067/I063 先例〕·§二 141→144·§三(a) 131→134（pending 133）·池④ 65→68·§四 130→133·§六 +2 源行·合计 141→144〔预告初稿 +7 误算自查勘正如实申报·甲册共段〕）。

## ⑫ 遗留申报

- title 第四例候裁（§⑨）·rns/worklist title 均不动。
- 列头中文化候选候二阶段（§⑤1-4）。
- 导出腿挂报盘 POI 域二阶段（§④P4-2·诚实面已建）。
