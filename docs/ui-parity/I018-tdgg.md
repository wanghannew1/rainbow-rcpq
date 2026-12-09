# I018-tdgg 平均工资基数——B1 第 58 份全键级（239 批·2026-12-08）

> worklist 位 57 `{"in":"I018","code":"tdgg","n":1,"title":"平均工资配置及缴费基数区间配置","risk":"结合部","vols":["10"],"rns":["R220"]}`
> **判定＝部分接（①1④2⑤1＝4 行档·立档 2）**·R220 判词两半各自亲读（「一致（查询腿）」半＋「发现 3（保存码错位）」半·**判词行本体分域注型**：判词行自带「＋发现 3」注·与 R206 暗注型/R207 节内明注型异形如实分记）·新侧＝approval.js GRIDS 族 tdgg 页签（:33-:36 配置驱动＋saveG :111-:122 消费）〔313 批回执 314：④P3-1 弹窗域整域已实施摘池〕
> **发现 3 有意差异注记不立档**（§② 半②·10册 §3.2 :196-:211 既有裁决引判·铁律 8 物理删改造清单）
> **title 出入第六例申报候裁勿径改**（§⑨ 四证段·rns ["R220"] 不动·worklist title 不动·照位 48/49/53/55/56 先例）

## ① 判定证据链（查询腿同号直用已接面·写域有意差异＋弹窗域缺）

- **旧查询腿**：tdgg_cont.js 179 行全卷亲读（grep -n 实钉）——page_init :2-:17〔:4 connect jsid_query→doQuery＋:5 jsid_reset→doReset＋:7 jsid_del→doDel＋:8-:15 七新增键 doAdd1-7＋doModify connect＋:16 setGridRowClickSelect·**无 doQuery 直调＝进页无自动查询 safe**〕；doQuery :173-:179〔:174 `getDS("aa98Store_query").createCondition("jsid_form")` 夹具表单条件＋**:175 `setInteraction("REQ-tdgg_cont-query")`**＋:176 query＋:177 grid 绑定〕。母锚 10册 :34 行 4 verbatim「4 ｜平均工资基数(tdgg)｜td/g/g/tdgg｜平均工资配置及缴费基数区间配置（审批.md:183；页面 :185；9 键 :197-208）｜aa98Store_list→AA98（ds.js:17；_query/_base 同实体）｜tdgg_cont.js:175（doQuery）/:149（**doDel** 删除通道）｜aa98Store_list/AA98 72 行｜一致（查询腿）＋发现 3（保存码错位）｜」——**REQ 锚 :175/:149 verbatim 恰合零行漂**（grep -n 实钉）·**10册「_query/_base 同实体」微漂如实记：实测三副本＝裸 aa98Store/aa98Store_list/aa98Store_query〔本批 find td/g/g 三件·双副本 7=7 IDENTICAL 无 _base 件〕·「_base」系 10册笔误·同实体结论不变**。
- **旧写域（发现 3 域·10册既有裁决引判）**：doDel :141-:164〔:142 行选门「请先选择一条信息!」＋:144 confirm「是否确定删除该配置信息？」＋:148 **deleteSelectedRows() 物理删前端**＋:149 REQ-tdgg_cont-update＋:150 save＋:151「删除成功！」〕（10册 §3.2 引「:141-155 verbatim 上下文」·本批实钉函数域 :141-:164·REQ 实锚 :149 恰合·函数域微差如实记不立档）。
- **旧弹窗域（九键域）**：doAdd1-7 :19-:116（七弹窗全走 tdgg_dialog_addmod.jsp·title「新增社保/省公积金/市公积金/省医保/市医保/省工伤/市工伤缴费基数区间」·dialogData 预填 aaa981 '1'-'7'＋id:""·onComplete doQuery·**doAdd4 :47 在 doAdd3 :61 前**系 js 源码序如实记·DOM 键序=新增社保/省公积金/市公积金/修改/省医保/市医保/省工伤/市工伤〔probe221 旧截图 verbatim〕）＋doModify :117-:137（行选→弹窗「缴费基数区间维护」·dialogData {id,aaa981:""}·else「无可操作数据！」）。9 键＝7 新增＋修改＋删除（00-总表 :72 键列既有口径「7×新增/修改✅、删除 (jsid_del)✅」恰合＋10册「9 键 :197-208」＋审批.md :197-:208 接口行亲读）。
- **旧弹窗业务门（dialog_addmod.js 190 行·锚族 grep）**：:39 isModifiedAndValidate＋:60 checkIsHave(hql)＋:61「【"+aaa981_text+"】的参数设置时间有交叉！」交叉门＋:79「【最低缴费基数】不能大于【最高缴费基数】！」＋:93/:110 两比例门＋:127 REQ-tdgg_dialog_addmod-query（回显查询腿）＋:65 REQ-tdgg_dialog_addmod-update（保存腿）＋:66 save「保存成功！」＋:156 addRow 预填。
- **ds 三证（三副本甄别）**：td/g/g 三 ds（裸 aa98Store/aa98Store_list/aa98Store_query）各 :17 rowSetName `...A.AA98` 同实体·全层无静态过滤。**裸 aa98Store 定谳＝dialog 弹窗域活引用非死引用**（dialog_addmod.jsp :18 活加载＋dialog_addmod.js 全卷 getDS("aa98Store")·cont.jsp :18-:19 只加载 _list/_query 两 ds·jsid 页作用域隔离无害·若只看 cont 层会误判死引用如实分记）。
- **新侧已接（GRIDS 配置驱动）**：approval.js :33-:36 tdgg 项亲读——`label: "平均工资基数"`＋`page: "td/g/g tdgg_cont"`＋`area: "结果列表"`（＝旧 jsp :83 TitlePane 名 verbatim）＋note :34「AA98 类别(社保/省公积金/市公积金/省医保/市医保/省工伤/市工伤); 9 新增键=旧端映射 Q(同夹具表单)， 卷 49 实测」＋g `{t:"AA98 基数区间", store:"aa98Store_list", q:"REQ-tdgg_cont-query", save:"REQ-tdgg_cont-update", pk:"id", cols:[aaa981-988 八列]}`（:35 单行双码 verbatim）——**q 同号直用恰合**：查询腿＝REQ-tdgg_cont-query↔旧 :175。
- **save 消费（发现 3 有意差异运行时面）**：saveG :111-:122 saveG :118 `api.interaction(g.save, {rows:[row], aae011:…})`＝**改作整行 update 通道**（旧同码系 doDel 删除通道·行集形状不同：旧=deleteSelectedRows 后的删除行·新=编辑行整行·10册 §3.2 :203-:205 verbatim 引判「同为 LemisBusinessMgrPoJo.update 同表通道…行集形状不同」＝**有意差异·通道码语义错位；更新语义可达、表同、方法同**·铁律 8 物理删改造清单如实记不立档）＋新侧「删除」键灰置（approval.js 通用族·10册 :206-:207「新侧删除键 disabled＝铁律 8 逻辑删除改造清单，如实改记」恰合）。
- **registry 甄别**（恒行：卡数＝registry page 同前缀码数·cont/dialog 分数勿混）：grep page=tdgg_cont.jsp 恰 2 卡（interactions.json :2974 REQ-tdgg_cont-query＝type Q·method query·stores [aa98Store_list, aa98Store_query] 双支候选链；:2986 REQ-tdgg_cont-update＝type M·method update）＋grep page=tdgg_dialog_addmod.jsp 恰 2 卡（:2952 REQ-tdgg_dialog_addmod-query；:2963 REQ-tdgg_dialog_addmod-update）＝**cont 分数 2＋dialog 分数 2**·四码均语义前缀码（与 tdgh 三码均哈希码异形如实分记·page 分卡数恒行自洽）。
- **消费面实数**：REQ-tdgg_cont-query→approval.js :35 恰 1 处（q）·REQ-tdgg_cont-update→:35 恰 1 处（save·单行双码）·dialog 两码→**0 处**＝弹窗域通路备而 UI 缺（§④P3-1·I032 同款口径）。
- **probe221 运行时铁证**：新侧 URL verbatim `/interaction/REQ-tdgg_cont-query?store=aa98Store_list&page=1&pageSize=10`（点击 #tab-tdgg·目标 REQ 命中·GRIDS 首签课恒行）＋旧侧 reqs **零 action POST＝进页 safe 实锤**（与 page_init 无 doQuery 直调＋probe221 旧截图「本页共0条记录」三证合一）＋**写键红线全不点**（删除/新增×3 可见/修改）。

## ② R220 判词两半各自亲读段（判词行本体分域注型）

- **判词行本体**：盘点表 :231 verbatim `| R220 | 审批面(10) | :34 | 一致（查询腿）＋发现 3（保存码错位） | 平均工资基数(tdgg) | 结合部 | 批1 |`——**判词行自带分域注**（非 R206 暗注型判词纯一致·非 R207 节内明注型判词纯一致＋节内注·系判词行本体「一致（查询腿）＋发现 3」双域并注·形制如实分记勿混）。
- **半①「一致（查询腿）」亲读维持**：判词域＝查询腿通路（10册 :34 母锚 aa98Store_list→AA98＋:175 doQuery＋72 行恰合）＋本批 probe221 API 直击 total=72＋PG aa98=72 恰合零漂（§⑩）＋新 :35 q 同号直用实挂消费。
- **半②「发现 3（保存码错位）」亲读维持**：10册 §3.2 :196-:211 节内明注 verbatim 引判——tdgg 证③ tdgg_cont.js:175（doQuery）/:149（**doDel 内** REQ-tdgg_cont-update）＋新侧 approval.js :35-36（save=REQ-tdgg_cont-update）→「**有意差异**（通道码语义错位；更新语义可达、表同、方法同）。两个 dialog 保存码在册未挂（REQ-tdgb_dialog_addmodify-aa94Store-Save/REQ-tdgg_dialog_addmod-update）」＋附带勘误候选「073 回执课『参数删除键无独立接口信号』对 tdgb/tdgc/tdgg 不实——三页删除键实有通道…旧端为物理删（deleteSelectedRows＋update）；新侧删除键 disabled＝铁律 8 逻辑删除改造清单，如实改记」＋「tdga/tdgh/tdgi/tdgj 四页旧端确无删除键」（本批 probe221 旧 tdgh 截图两键实拍恰合·§甲②互证）——**既有裁决引判·本批两半各自亲读维持·判定=部分接照 R206/I032 先例（写域非纯一致判词域）**。

## ③ 真缺口立档 2（④P3 弹窗域＋④P4-1 列族交集型）

- **④P3-1 弹窗域整域未迁（立档 1·池④强·I023 同款）→**已实施候验**（313 批摘池·回执 314·清册 ④P3 行随动）**：旧新增/修改全走弹窗（doAdd1-7＋doModify＋tdgg_dialog_addmod.jsp 122 行〔:45/:48 类别 codelist readonly＋:51-:60 生效区间＋:73 社保 FieldSet 五字段 aaa982/983/985/984/986＋:163 公积金 FieldSet aaa985_1/aaa986_1＋:213-:216 经办 readonly〕＋dialog_addmod.js 190 行全卷）＋**四业务门**（:60-:61 交叉门＋:79 最低≤最高门＋:93/:110 两比例门）＋registry dialog 两码在册（:2952/:2963）**新前端零消费 grep=0＝通路备而 UI 缺**（I023「通路备而 UI 缺」同款·与 I037「通路＋UI 双缺」异如实分记）·新侧「新增」＝GRIDS 通用 addG 行内新增（无弹窗无业务门）·九键映射面整域未迁（note :34「9 新增键=旧端映射 Q(同夹具表单)」系设计自述非通路）·候二阶段。
- **④P4-1 列族交集型漂移（立档 1·池④弱·I046/I032 先例口径）**：旧网格 11 列（aaa987 生效时间始/aaa988 生效时间止/aaa981 类别/aaa982 社会平均工资/aaa983 最低比例（%）/aaa984 最高比例（%）/aaa985 最低缴费基数/aaa986 最高缴费基数/aae019 经办人/aae020 经办机构/aae036 经办日期·jsp :86-:98＋probe221 旧截图 11 中文列头 verbatim 同序）vs 新默认 8 列（cols aaa981-988·approval.js :35＋probe221 新截图 8 列字段名 verbatim·aa98 池 15 列可勾选〔API cols_n=15〕）＝**交集 8**（aaa981-988 全在同序）·旧缺席 3＝aae019/aae020/aae036 经办三列（交集型口径如实立档·经办信息列缺席默认面）。
- 其余零缺口：查询腿✓注册四码✓消费双码✓·toolbar 无 export 属性两侧同款不立档（jsp :33-:38 toolbar 无 export·probe221 旧截图无导出图标·与 tdgh :33 export="1" 对照恰合）·删除通道＝发现 3 有意差异注记不立档（§②）。

## ④ ⑤1 形制注（不立档·如实记·⑤1 行档来源）

- **④-1 进页形制形变**：旧进页 safe（page_init 无 doQuery 直调＋probe221 零 action POST＋「本页共0条记录」三证合一·点击查询才查）vs 新 lazy-load 点击页签即查——I067 口径「进页形制形变」如实记（两侧均非「进页自动查」·触发时机异）。
- **④-2 条件族形制形变（查询语义收窄如实记）**：旧条件区三字段区间算子形制（aaa987 生效时间始 [>=]＋「至」[<=] 双控件＋aaa988 生效时间止 [>=]＋「至」[<=] 双控件＋aaa981 类别 codelist 下拉·jsp :39-:70 sqlopera 区间形制＋probe221 旧截图实拍「生效时间始 [输入] 至 [日历]/生效时间止 [输入] 至 [日历]/类别 [下拉]」）vs 新条件区八字段等值直用（aaa981-988·probe221 新截图两行八字段实拍）——**区间查询语义收窄如实记**（旧可查区间·新仅等值·照 I046「条件 10→通用形制」⑤1 不立档先例·对照表如实标）。
- **④-3 承载形变**：旧弹窗表单编辑（dialog_addmod 全卷）→新表格＋表单编辑（pickG→saveG :118 rows 整行传）·写能力保留系形变非全缺（§③P3-1 弹窗域缺如实分记）。
- **④-4 列头形制注**：新表头 aaa981-988 字段名直用无中文 label vs 旧 11 中文列头（probe221 旧截图 verbatim）——I022/I020 同款·列头中文化候选候二阶段。
- **④-5 行序不立档**：新「主键升序同旧系统」注在网＋旧无 setOrder（doQuery :173-:179 零 setOrder 亲读）＝自然序两侧同源·形制记。

## ⑤ 死组（申报不占行）

- tdgg_cont.js 179 行全活零注释死（`grep -c '^\s*//'`=0·grep_exit 真值）＝cont 死组空卷。
- tdgg_dialog_addmod.js 190 行·**:8/:10/:11 三行 connect 注释死**（doChange/doCheckAaa983/doCheckAaa984 三 connect 注释死·函数体在册未挂）＝**恰系 00-总表 :72 键列既有注「派生 doChange/doCheckAaa983/984⛔」语源实证**（10册既有考据呼应·死组 3 行申报不占行）。

## ⑥ probe221 四段＋API 直击＋探针课

- **旧 tdgg（8091）**：两 TitlePane「查询条件/结果列表」verbatim（**无页面级板名·§⑨ title 第六例格局实证**）＋条件区三字段区间形制实拍（§④-2）＋「查询/重置」两键＋网格 11 中文列头 verbatim＋**「本页共0条记录 共0条记录」进页 safe 实锤**＋键族 11 键 verbatim（查询/重置/删除/新增社保缴费基数/新增省公积金缴费基数/新增市公积金缴费基数/修改/新增省医保缴费基数/新增市医保缴费基数/新增省工伤缴费基数/新增市工伤缴费基数·DOM 键序实证）＋无导出图标＋reqs 零 action POST＋**写键红线全不点**（删除/新增/修改）＋pgerr 0。
- **新 8080 tab-tdgg**：tabhit true＋页签「平均工资基数」高亮 verbatim＋reqs 铁证 REQ-tdgg_cont-query?store=aa98Store_list&page=1&pageSize=10 verbatim（目标 REQ 命中·GRIDS 首签课恒行）＋表头 aaa981-988 八列字段名＋10 行实数据（1/4612/60/300/2767/13835/202001/202006 等·类别 1-5 多段在网）＋「共 72 条」8 页＋note :34 verbatim 在网＋查询/新增/保存键在网（新增/保存非灰·红线未点·save 通道系发现 3 有意差异域）＋删除键灰置（铁律 8 改造清单恰合）＋无导出键（两侧同款）＋pgerr 0。
- **API 直击**（本册）：REQ-tdgg_cont-query?store=aa98Store_list&page=1&pageSize=1 → routedTo=LemisBusinessMgrPoJo.query·store=aa98Store_list·table=AA98·cols_n=15·rows_n=1·**total=72**（恰合 10册 :34「72 行」＋PG 同值零漂）。
- **探针课**：甲册共段（ths 全 DOM 前段系隐藏页签残留真列以截图为准＋GRIDS 首签课恒行·本批 new_tdgg target_reqs 命中 REQ-tdgg_cont-query 定谳）。

## ⑦ 错配六卷＋双副本

- 错配卷全零（产物 work/mg_239_g_fam.txt·mg_239_g_oob.txt·grep_exit 真值经文件重定向）：tdgg 卷 tdgh 串零＋`tdgf|tdgi|tdgj|tdgc` 四族 PCRE 零＋word-boundary 集外零·td/g/g 7 文件归属单一。
- aa98Store 三副本同名甄别：三 ds 同目录同实体（裸/_list/_query·jsid 页作用域隔离无害·§① ds 三证）——与 aa99Store 跨目录姊妹段（td/g/h↔td/g/i）异形如实分记。
- **双副本 diff -rq 全 IDENTICAL**：td/g/g 7=7 文件（cont jsp/js＋dialog_addmod jsp/js＋三 ds）〔真路径=src/main/webapp/pages↔work/rcpq_backup_20261126_pre_fresh/lemis/pages·228 裁准形制〕。

## ⑧ title 出入第六例四证段（候裁勿径改·rns 不动·worklist title 不动）

- **出入**：worklist 位57 title「平均工资配置及缴费基数区间配置」vs 四证齐「平均工资基数」——①盘点表 :231 行名 verbatim「平均工资基数(tdgg)」②10册 :34 行名 verbatim「平均工资基数(tdgg)」③新 label approval.js :33 verbatim「平均工资基数」④probe221 新页签高亮 verbatim「平均工资基数」。
- **语源考据**：worklist title 系 10册 :34 **第四列菜单文档名** verbatim「平均工资配置及缴费基数区间配置（审批.md:183…）」＝审批.md :183 菜单标题 verbatim（本批亲读 `## 人才派遣管理 › 参数管理 › 平均工资配置及缴费基数区间配置`）——**tdgg 页面无页面级 TitlePane 名**（cont.jsp :25/:83 两板「查询条件/结果列表」·probe221 旧截图 verbatim）＝**登记名系纯菜单文档名·非旧页面板名**（与位 55「登记名=旧页面板名本身」·位 56「登记名带维护尾 vs 板名不带」均异·三案三形如实分记）。
- **格局同位 48/49/53/55/56 先例**：菜单文档名（孤位）vs 裁决锚行名＋新 label＋运行时页签（三证齐）——**应勘正 worklist 位57 title「平均工资配置及缴费基数区间配置」→「平均工资基数」·申报候裁勿径改**（rns ["R220"] 不动·title 字段不动·随回执申报）。
- 差异点如实记：新侧 area 字段系「结果列表」（approval.js :33·＝旧 jsp :83 结果列表板名·非菜单文档名亦非页签名）＝登记名在新侧无字段承载·仅在 00-总表/00b 菜单列保留·勘正对象＝worklist title 字段语源归属（登记名→裁决名）·非菜单文档内容。

## ⑨ PG 实测汇总

- aa98=72（恰合 10册 :34「72 行」快照零漂·API total=72 恰合）·aa99=2（甲册·aaa991='1'=1＋'2'=1）。

## ⑩ 清册联动预告（239 批·python 实算闭合·乙册主段）

- 档位 56→58 两行（I019=①1④2⑤1=4 行档·立档 2＋I018=①1④2⑤1=4 行档·立档 2·全在册）＋§二标题 144→148（+4=I019 节 2＋I018 节 2·②④型占行·①⑤1 不占照 I067/I063 先例）＋立档节两节（I019 节 2 行·I018 节 2 行·插 I020 节后）＋§三(a) 134→138（pending 137·池④ 68→72·强 32→34＋弱 35→37·未标 1·铁律 8 节 2＝138）＋§四 133→137〔x2② 241 验收勘正·130→134 系 pre-237 旧基误记〕＋池④标题 68→72＋强件头 32→34＋弱件头 35→37＋强弱合计 68→72＋§六 +2 源行（I019=2·I018=2·56→58 源）＋合计行 144→148（138a+9b+1c·档位表 58 档全在册）。

## ⑪ 遗留申报

- title 第六例候裁（§⑧）·rns/worklist title 均不动。
- ④P3-1 弹窗域＋四业务门候二阶段（dialog 两码通路备）。
- 发现 3＝既有裁决引判不立档（§②）·铁律 8 改造清单如实记。
- 10册 :34「_base」笔误微漂＋「:141-155 函数域 :141-:164」微差如实记（§①·不立档）。
- 条件族区间语义收窄（§④-2）＋列头中文化候选候二阶段。
