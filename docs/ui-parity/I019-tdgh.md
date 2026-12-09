# I019-tdgh 最低工资——B1 第 57 份全键级（239 批·2026-12-08）

> worklist 位 56 `{"in":"I019","code":"tdgh","n":1,"title":"最低工资标准维护","risk":"结合部","vols":["10"],"rns":["R221"]}`
> **判定＝已接（①1④2⑤1＝4 行档·立档 2）**·R221 判词「一致」判词域＝查询＋保存双腿通路（旧 cont 48 行＋dialog 50 行极简卷·I020 tdgi 同表双段姊妹形制）·新侧＝approval.js GRIDS 族 tdgh 页签（:37-:41 配置驱动＋saveG :111-:122 消费）〔313 批回执 314：④P3-1 弹窗新增腿＋HQL 交叉校验门已实施摘池〕
> **aaa991='1' 预置过滤甄别定谳＝已随迁·非②P4 缺口**（§③ 五重证据照 tdgi 路径·fixed 机制＋probe221 运行时铁证＋API 带/不带双通）
> **title 出入第五例申报候裁勿径改**（§⑨ 四证段·rns ["R221"] 不动·worklist title 不动·照位 48/49/53/55 先例）

## ① 判定证据链（双腿同号直用已接面）

- **旧双腿**：tdgh_cont.js 48 行全卷亲读（grep -n 实钉）——page_init :2-:11〔:3 page_render＋**:6 `doQuery()`＝进页自动查询**＋:8 connect btn_save_1→doSave1＋:10 connect id_add→doAdd「新增参数」〕；doQuery :27-:36〔:29 `getDS("aa99Store").setCondition("aaa991 ='1'")` 预置过滤＋:30 `setOrder("aaa990 desc")`＋**:31 `setInteraction("REQ-ae2d6c175d8e46c4b93cfdeaf1674d7d")`**＋:32 query 回调 ：33 grid 绑定〕；doSave1 :37-:48〔:39 `isModifiedAndValidate([grid_1])`＋**:40 `setInteraction("REQ-a711678dd2f04e0ead33b960a4c9a070")`**（update）＋:41 save＋:43「保存成功」〕。母锚 10册 :35 行 5 verbatim「5 ｜最低工资(tdgh)｜td/g/h/tdgh｜最低工资标准维护（审批.md:214…）｜aa99Store→AA99（ds.js:17）｜tdgh_cont.js:31（REQ-ae2d6c17…）/:40（REQ-a711678d…）｜aa99Store/AA99 aaa991='1'→1 行｜一致｜」——**双 REQ 锚 :31/:40 verbatim 恰合零行漂**（grep -n 实钉复核）＋10册「tdga/tdgh/tdgi/tdgj 四页旧端确无删除键（审批.md 各节按键行）」既有考据（§3.2 :210-:211）＋probe221 旧截图键族实拍恰合（「新增参数/保存参数」两键·无删除键）。
- **旧弹窗腿（第三码域）**：doAdd :12-:26〔DialogUtil.showDialog tdgh_dialog.jsp·title「最低工资标准新增」·height 400·onComplete doQuery〕＋tdgh_dialog.js 50 行全卷亲读——page_init :2-:9〔:5 resetForm＋:7 connect id_save＋:8 connect id_close〕；doSave :10-:36〔:11 isModifiedAndValidate([id_form])＋**:16-:26 HQL 交叉区间检测**（aaa990 有值排除自身·无值全表）＋:27 checkIsHave(hql)＋:28「最低工资标准设置时间有交叉，不能重复！」＋**:31 `setInteraction("REQ-0d95e101a46f4d09837f97622a7f406b")`**（update）＋:32 save＋:33「保存成功。」〕；resetForm :37-:47〔:39 reset＋:40 addRow 预填 aae019/aae020 用户＋aae036 当前时间＋**:44 `aaa991:'1'`**＋:46 id_form bind〕。
- **ds 三证**：aa99Store.ds.js（td/g/h 副本）:17 rowSetName `com.neusoft.lemis.apps.entities.baseDB.A.AA99`（aaa990 主键·aaa991 字段在册 ：28·**全层无静态过滤**）。
- **新双腿已接（GRIDS 配置驱动）**：approval.js :37-:41 tdgh 项亲读——`label: "最低工资"`＋`page: "td/g/h tdgh_cont"`＋`area: "最低工资标准"`＋note :38「AA99 aaa991='1' 段； 新增参数=旧端映射 Q， 卷 49 实测」＋g 配置 `{store:"aa99Store", q:"REQ-ae2d6c175d8e46c4b93cfdeaf1674d7d", save:"REQ-a711678dd2f04e0ead33b960a4c9a070", pk:"aaa990", fixed:{aaa991:"1"}, cols:[aaa992,aaa996,aaa997,aae013]}`——**q/save 双码各归恰合**：查询腿＝REQ-ae2d6c17↔旧 :31·保存腿＝REQ-a711678d↔旧 :40·**cols 四列恰＝旧 jsp :28-:31 renderType 四列同序同源**（aaa992 最低工资/aaa996 生效时间始/aaa997 生效时间止/aae013 备注·probe221 新旧两截图列族对照 4=4 零漂移）。
- **save 消费逻辑亲读**（现行锚）：saveG :111-:122 `if (!g.save) return warning("该页无保存通道(只读)")`（:114·tdgh save 非空→有保存通道）＋:118 `api.interaction(g.save, {rows:[row], aae011:…})`＝**rows 整行消费**＋:119「已保存 (改 X 增 Y)」＋:120 loadG 刷新。
- **registry 甄别**（恒行：卡数＝registry page 同前缀码数·cont/dialog 分数勿混）：grep page=tdgh_cont.jsp 恰 2 卡（interactions.json :3009 REQ-ae2d6c17＝type Q·method query·stores [aa99Store]；:3020 REQ-a711678d＝**type M·method update**·stores [aa99Store]）＋grep page=tdgh_dialog.jsp 恰 1 卡（:2998 REQ-0d95e101＝type M·method update·stores [aa99Store]·metadataValidate true）＝**cont 分数 2＋dialog 分数 1**。前缀甄别：`"REQ-tdgh` grep 计数=0（grep_exit=1 真值）＝**三码均哈希码非 tdgh 前缀码**（照 I022/I032 哈希码先例甄别·page 分卡数恒行自洽）。
- **消费面实数**：REQ-ae2d6c17→approval.js :39 恰 1 处·REQ-a711678d→:40 恰 1 处·REQ-0d95e101→**0 处**＝dialog 弹窗腿通路备而 UI 缺（§④P3-1）。
- **probe221 运行时铁证**：新侧 URL verbatim `/interaction/REQ-ae2d6c175d8e46c4b93cfdeaf1674d7d?store=aa99Store&page=1&pageSize=10&aaa991=1`（点击 #tab-tdgh·**`&aaa991=1` fixed 参数进 URL 实锤**）＋旧侧 `POST /rcpq/ria_pojo.do?method=action&` **进页自动查询铁证**（REQ 码在 POST body·217 课形制）＋**两写键红线不点**。

## ② R221 亲读段（判词纯一致·判词域双腿维持）

- 盘点表 :232 verbatim `| R221 | 审批面(10) | :35 | 一致 | 最低工资(tdgh) | 结合部 | 批1 |`——判词行本体纯一致·判词域＝查询＋保存双腿通路（10册 :35 母锚双 REQ :31/:40＋ds 三证恰合·本批两半亲读维持）。
- 10册 :35 行 5 亲读：「aa99Store/AA99 aaa991='1'→1 行」＋判词「一致」——本批 probe221 API 直击带 aaa991=1 total=1 恰合＋PG 同值（§⑩）。
- 判词域外如实分记（同 R222/R224 口径）：弹窗新增腿＋导出腿→§④ 立档·承载形变＋进页自动查询形变＋预置过滤形制→§⑤1 形制注·不立档。

## ③ aaa991='1' 预置过滤甄别定谳段（239 单义务·五重证据照 tdgi 路径·非②P4 缺口）

- **义务原文兑现**：239 单 §二甲「fixed aaa991='1' 五重证据照 tdgi 路径」。
- **证① 旧侧实读**：aa99Store.ds.js（td/g/h 副本）全层无 aaa991 静态过滤——**活过滤系 cont 层**（doQuery :29 `setCondition("aaa991 ='1'")` 每查设置·store 层活过滤形制·tdgi :6 同族）。
- **证② 新侧静态**：GRIDS tdgh 项 `fixed: { aaa991: "1" }`（:40 verbatim）。
- **证③ 消费实锚**：loadG :94 `iquery(g.q, Object.assign({store, page, pageSize}, g.fixed || {}))`＝fixed 并入 query 参数直传服务端。
- **证④ 运行时铁证**：probe221 新侧 URL verbatim `&aaa991=1` 在网。
- **证⑤ API 带/不带双通**：带 aaa991=1 → **total=1**（服务端过滤生效·恰合 10册「aaa991='1'→1 行」）；不带 → **total=2**（AA99 全表·238 验收 API 双通恒行·指导方 tdgi 段独立复现同款）。
- **辅助锚**：pickG/newG :109 `if (g.fixed) Object.assign(cfg.form, g.fixed)`＝新增/编辑时 aaa991 段值保持＋tdgi 姊妹页 `fixed: { aaa991: "2" }`（:45·AA99 同表双段互锁·tdgh='1'/tdgi='2' 段值互斥恰合 PG aa99 段各 1）。
- **定谳：已随迁·非②P4 缺口**（10册 :35「aaa991='1'→1 行」既有亲读本批复核恰合）——⑤1 形制形变如实记：旧 cont 层 doQuery 内 setCondition→新 query 参数 fixed（行为同款行集同源 1 行·形制异如实记）。

## ④ 真缺口立档 2（④P3 弹窗腿＋交叉校验门＋④P4-2 导出腿）

- **④P3-1 弹窗新增腿＋HQL 交叉校验门未随迁（立档 1·池④强）→**已实施候验**（313 批摘池·回执 314·清册 ④P3 行随动）**：旧「新增参数」＝doAdd :12-:26 DialogUtil.showDialog tdgh_dialog.jsp 弹窗表单（7 字段：aaa996/aaa997/aaa992/aae013＋aae019/aae020/aae036 三 readonly 预填·dialog.jsp :24-:122 亲读）＋**doSave :16-:26 HQL 交叉区间检测＋:27 checkIsHave＋:28「最低工资标准设置时间有交叉，不能重复！」业务门**（防生效区间重叠）＋REQ-0d95e101 :31 保存。REQ-0d95e101 registry 在册（:2998）**新前端零消费 grep=0＝通路备而 UI 缺**（I032 同款口径·与 I037「通路＋UI 双缺」异如实分记）·新侧「新增」＝GRIDS 通用 addG 行内新增（fixed 预填 aaa991='1'·写能力保留系升级非收窄）**但交叉检测门缺**＝行为收窄如实记（新侧行内新增无防重叠校验·saveG 通用通道无 HQL 门）·候二阶段。
- **④P4-2 导出腿（立档 1·池④弱·I046/I020 同款口径）**：旧 jsp :33 toolbar `individual="true" paging="1" export="1"`＝unieap 网格内置导出属性＋probe221 旧截图 excel 导出图标两枚在网实拍（10册 :35 判定节未登记＝本册新立档·照 I046「toolbar export="1" 导出腿未迁」先例）·新侧 toolbar 无导出键（probe221 新页截图键区实拍：查询/新增/保存/删除四键·无导出）·导出通道挂报盘 POI 域二阶段。
- 其余零缺口：查询腿✓保存腿✓注册三码✓消费双码✓预置过滤✓（§③）·**列族 4=4 零漂移不立档**（新旧同序同源恰合·§①）·旧侧无删除腿（10册 §3.2 :210-:211「tdgh 旧端确无删除键」既有考据＋probe221 旧截图两键实拍·新侧 GRIDS 通用「删除」灰置键系通用族非缺口恰合）。

## ⑤ ⑤1 形制注（不立档·如实记·⑤1 行档来源）

- **⑤1-1 进页自动查询形变**：旧 :6 doQuery() 直调进页即查（probe221 旧 `method=action&` POST 铁证·1 行实数据在网）vs 新 lazy-load 点击页签即查——I046/I063/I020 同款真形变口径。
- **⑤1-2 承载形变**：旧 4 列网格 `edit="{editType:'rowEdit',singleClickEdit:true}"`（jsp :25·行内单击编辑）＋views orderType:'client'→新 GRIDS 表格＋表单编辑（pickG→saveG :118 rows 整行传）——I022/I020 同款「写能力保留系升级非收窄」如实记。
- **⑤1-3 预置过滤形制形变**：cont 层 doQuery 内 setCondition→query 参数 fixed（§③定谳·行为同款）。
- **⑤1-4 排序形制**：旧 :30 `setOrder("aaa990 desc")`（主键降序）vs 新「主键升序同旧系统」注在网（probe221 新截图 verbatim·升序）——行序形变如实记（1 行无实感差·形制记）。
- **⑤1-5 列头形制注**：新表头 aaa992/996/997/aae013 字段名直用无中文 label vs 旧中文列头「最低工资/生效时间始/生效时间止/备 注」（probe221 旧截图 verbatim）——I022/I020 同款·列头中文化候选候二阶段。

## ⑥ 死组（申报不占行）

- tdgh_cont.js 48 行全活零注释死＋tdgh_dialog.js 50 行全活零注释死（`grep -c '^\s*//'`=0 双卷·grep_exit 真值）＝⑥死组空卷申报（I022 tdgj 27 行/I020 tdgi 24 行极简同族）。

## ⑦ probe221 四段＋API 直击＋探针课

- **旧 tdgh（8091）**：TitlePane「最低工资标准」verbatim（§⑨ title 第五例语源）＋网格 4 中文列头「最低工资/生效时间始/生效时间止/备 注」verbatim＋**1 行实数据 2010/201701/202001/吉林省标准**＋「本页共1条记录 共1条记录」＋toolbar excel 导出图标两枚（export="1" 运行时实证·§④P4-2）＋「新增参数/保存参数」两键 verbatim＋无删除键（10册 §3.2 恰合）＋reqs `POST …method=getIndividual&path=…tdgh_cont.jsp`＋`POST …method=action&` **进页自动查询铁证**＋**两写键红线全不点**＋pgerr 0。
- **新 8080 tab-tdgh**：tabhit true＋页签「最低工资」高亮 verbatim＋reqs 铁证 REQ-ae2d6c17…?store=aa99Store&page=1&pageSize=10&**aaa991=1** verbatim（fixed 进 URL）＋表头 aaa992/996/997/aae013 四列字段名＋1 行实数据（2010/201701/202001/吉林省标准·新旧同源）＋「共 1 条」＋note :38 verbatim 在网「AA99 aaa991='1' 段； 新增参数=旧端映射 Q， 卷 49 实测」＋查询/新增/保存键在网（新增/保存非灰＝写通道在网·红线未点）＋删除键灰置（GRIDS 通用族·旧侧无删除键恰合）＋无导出键（§④P4-2）＋pgerr 0。
- **API 直击双通**（本册）：带 aaa991=1 → routedTo=LemisBusinessMgrPoJo.query·store=aa99Store·table=AA99·cols_n=15·rows_n=1·**total=1**；不带 → 同五字段·**total=2**（§③证⑤）。
- **探针课**：甲册共段（panes 选择器零命中以 jsp :24 亲读铁证为准＋ths 全 DOM 前段系隐藏页签残留真列以截图为准〔本批两页 ths 首八均 aaa921 族系姊妹页签残留·tdgh 真列 aaa992 族以截图定谳〕＋GRIDS 首签课恒行·判定以目标 REQ 命中为准〔本批 new_tdgh/new_tdgg target_reqs 双命中〕）。

## ⑧ 错配六卷＋双副本

- 错配卷全零（产物 work/mg_239_h_fam.txt·mg_239_h_oob.txt·grep_exit 真值经文件重定向）：tdgh 卷 `tdgi|tdgj|tdgc|tdgg` 四族 PCRE 零＋word-boundary 集外零·td/g/h 6 文件归属单一（aa99Store 姊妹段互锁：tdgi 卷 tdgh 串零·237 批 mg_237_i_fam.txt 同款·jsid 页作用域隔离无害）。
- **双副本 diff -rq 全 IDENTICAL**：td/g/h 5=5 文件（cont jsp/js＋dialog jsp/js＋aa99Store.ds）〔真路径=src/main/webapp/pages↔work/rcpq_backup_20261126_pre_fresh/lemis/pages·228 裁准形制〕。

## ⑨ title 出入第五例四证段（候裁勿径改·rns 不动·worklist title 不动）

- **出入**：worklist 位56 title「最低工资标准维护」vs 四证齐「最低工资」——①盘点表 :232 行名 verbatim「最低工资(tdgh)」②10册 :35 行名 verbatim「最低工资(tdgh)」③新 label approval.js :37 verbatim「最低工资」④probe221 新页签高亮 verbatim「最低工资」。
- **语源考据**：worklist title 系 10册 :35 **第四列菜单文档名** verbatim「最低工资标准维护（审批.md:214…）」＝审批.md :214 菜单标题 verbatim（本批亲读 `## 人才派遣管理 › 参数管理 › 最低工资标准维护`）——**与位 55 微差异点**：tdgi 案登记名＝旧 jsp TitlePane 名本身；本案登记名「最低工资标准维护」带维护尾 vs 旧 jsp :24 TitlePane「最低工资标准」**不带维护尾**（probe221 旧截图 verbatim·登记名系菜单文档名非页面板名·两源皆在）。
- **格局同位 48/49/53/55 先例**：菜单文档名（孤位）vs 裁决锚行名＋新 label＋运行时页签（三证齐＋旧板名佐证「最低工资标准」亦不带维护尾）——**应勘正 worklist 位56 title「最低工资标准维护」→「最低工资」·申报候裁勿径改**（rns ["R221"] 不动·title 字段不动·随回执申报）。
- 差异点如实记：新侧 area 字段系「最低工资标准」（approval.js :37·恰＝旧 jsp TitlePane 名·**非**菜单文档名 verbatim——与位 55「area=登记名 verbatim」异·登记名在新侧无字段承载·仅在 00-总表/00b 菜单列保留）＝勘正对象＝worklist title 字段语源归属（登记名→裁决名）·非菜单文档内容。

## ⑩ PG 实测汇总

- aa99 全表=2·aaa991='1'=1（tdgh 段·API total=1 恰合 10册「→1 行」）·aaa991='2'=1（tdgi 段·238 批同值稳定）·aa98=72（乙册）。

## ⑪ 清册联动预告（239 批·python 实算闭合·甲册共段）

- 见 I018 册 §⑩〔x2② 241 验收交叉引勘正·⑪系⑩笔误〕（档位 56→58·I019=立档 2＋I018=立档 2〔②④型占行·①⑤1 不占照 I067/I063 先例〕·§二 144→148·§三(a) 134→138（pending 137）·池④ 68→72（强 32→34＋弱 35→37·未标 1）·§四 133→137〔x2② 241 验收勘正·130→134 系 pre-237 旧基误记〕·§六 +2 源行（I019=2·I018=2）·合计 144→148）。

## ⑫ 遗留申报

- title 第五例候裁（§⑨）·rns/worklist title 均不动。
- ④P3-1 弹窗腿＋交叉校验门候二阶段（REQ-0d95e101 通路备）。
- 导出腿挂报盘 POI 域二阶段（§④P4-2）·列头中文化候选候二阶段（§⑤1-5）。
