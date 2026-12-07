# I021-tdgf 个人信息更新——B1 第 55 份全键级（237 批·2026-12-08）

> worklist 位 54 `{"in":"I021","code":"tdgf","n":1,"title":"个人信息更新","risk":"结合部","vols":["10"],"rns":["R223"]}`
> **判定＝已接（①1④1⑤1＝3 行档·立档 1）**·R223 判词「一致（只读）」判词域＝查询主腿·**(只读) 限定三证呼应恰合维持**·新侧＝approval.js GRIDS 族 tdgf 页签（:47-:50 配置 readOnly:true·:441 导入 note tip）
> **title 四处一致无出入 ✓**（worklist＝盘点表 :234＝10册 :37 行名＝新 label approval.js :47「个人信息更新」——与位 53/55 出入案对照·本例四证同名）

## ① 判定证据链（查询主腿同号直用已接面＋(只读) 三证呼应）

- **旧查询主腿**：tdgf_cont.js 101 行全卷亲读——page_init :11-24〔:14 btn_query→doQuery＋:15 btn_reset→doReset＋:16 btn_confirm→doConfirm＋:21 `form_aae100.setValue("1")` 预置＋:23 btn_export→doExport·connect 5 条全活〕；doQuery :45-52〔:47 `setCondition(createCondition("form_1"))`＋:48 `getDS("tc90Store_grid").setInteraction("REQ-tdgf_cont-tc90Store-Q")`＋:49-:51 query 回调 grid_1 绑定〕。母锚 10册 :37 行 7 verbatim「7 ｜个人信息更新(tdgf)｜td/g/f/tdgf｜个人信息更新（审批.md:248…）｜tc90Store_grid→TC90（ds.js:17；_query 同实体）｜tdgf_cont.js:48（REQ-tdgf_cont-tc90Store-Q）｜tc90Store/TC90 52,949 行（同实体异 store 名）｜一致（只读）｜」——REQ 锚 :48＋ds 三证亲读恰合。
- **ds 三证**：tc90Store_grid.ds.js :17 rowSetName `com.neusoft.lemis.apps.entities.baseDB.T.TC90`（atc900 主键「流水号」）＋tc90Store_query.ds.js :17 同 rowSetName T.TC90（条件绑定 store·**双 store 同实体恰合母锚「_query 同实体」**·form_1 binding :26 tc90Store_query＋grid_1 binding :98 tc90Store_grid）。
- **新侧已接（GRIDS 配置驱动）**：approval.js :47-:50 tdgf 项亲读——`label: "个人信息更新"`＋`area: "员工个人编号信息列表"`＋`readOnly: true`＋note「TC90 203 列选关键列只读; 导出列表/个人编号导入更新=无后端 tip(导入通道属 import 域)」＋g 配置 `{t:"TC90 个人编号", store:"tc90Store", q:"REQ-tdgf_cont-tc90Store-Q", pk:"atc900", cols:[atc900,aac003,aac002,atc904,atc90a,aae100,aab004]}`——**q 码同号直用恰合**（:48↔:49）。
- **store 名形制甄别**：新 GRIDS store=「tc90Store」单数（虚拟名）vs 旧侧双 store tc90Store_grid/_query——registry 卡 REQ-tdgf_cont-tc90Store-Q（:3031·type Q·method query·bean LemisBusinessMgrPoJo）stores `[tc90Store_grid, tc90Store_query]` 双支候选链 safe（I037 先例形制·无 pin 落首支）＝probe220 运行时铁证 `store=tc90Store` 直传路由成功＋API 直击 table=TC90 返回——**10册 :60 引判在案 verbatim「`REQ-tdgf_cont-tc90Store-Q`→tc90Store/TC90（与旧 tc90Store_grid 同实体，无害）」本批复核恰合维持**。
- **(只读) 三证呼应恰合（237 单义务·判词限定维持）**：
  - 证①〔旧·代码〕tdgf_cont.js 零直接写 REQ（四函数 doQuery/doReset/doConfirm/doExport 全卷 grep 写码零·写路径全在导入弹窗 Service 直调 `tdgfService.do?method=getExcal` 非 REQ 通道·dialog_import.js :22-:23 亲读）＋**旧网格无 edit 属性**（jsp :98 grid_1 无 edit·vs tdgi jsp :25 `edit="{editType:'rowEdit',singleClickEdit:true}"` 有编辑对照——只读网格实证）。
  - 证②〔新·代码〕approval.js :47 `readOnly: true` verbatim＋:10 头注释「纯查询页(azad/tdgf 查询腿)只读」。
  - 证③〔新·消费面〕GRIDS g 无 save 键→saveG :114 `if (!g.save) return ElMessage.warning("该页无保存通道(只读)")` 双保险＋导出列表/个人编号导入更新两键 disabled tip（:435-:441 tip 区＋:441 note「未接线: 旧端 tdgf_dialog_import 无注册码, 导入通道属 /import 域二阶段」）＝**probe220 新页截图两键灰置 disabled 在网实拍**。
  - 三面互洽＝R223「一致（只读）」判词域＝查询主腿维持·写路径（导入弹窗/导出）系判词域外如实分记（§④ 既有注记段）。
- **registry 甄别卡**（恒行：卡数＝registry page 同前缀码数）：grep page=tdgf 仅 :3032 一处＝1 卡（`"REQ-tdgf_cont` 前缀计数=1 恰合）·**dialog_import 无卡**（getExcal 系 Service servlet 直调非 REQ 通道·10册 :112「:264-266 导入子页（无注册码）」既有考据恰合）。
- **probe220 运行时铁证**：URL verbatim `/interaction/REQ-tdgf_cont-tc90Store-Q?store=tc90Store&page=1&pageSize=10`（点击 #tab-tdgf·reqs 在网·GRIDS 首签课恒行以目标 REQ 命中判定）。
- **API 直击**：`/interaction/REQ-tdgf_cont-tc90Store-Q?store=tc90Store&page=1&pageSize=1` → routedTo=LemisBusinessMgrPoJo.query·store=tc90Store·**table=TC90**·**cols_n=203**·rows_n=1·**total=53017**——恰合 10册「TC90 203 列选关键列」203 列口径＋PG 同值（§⑩）。
- **PG 实测**：tc90=53,017（§⑩）。

## ② R223 亲读段（判词「一致（只读）」·判词域＝查询主腿）

- 盘点表 :234 verbatim `| R223 | 审批面(10) | :37 | 一致（只读） | 个人信息更新(tdgf) | 结合部 | 批1 |`——判词行本体纯一致（只读）限定·判词域＝查询主腿通路（10册 :37 母锚 REQ :48＋ds 三证恰合·本批三证呼应亲读维持）。
- 10册 :110-:117 判定节亲读：证① 审批.md:248/:250/:252＋:262 查询接口＋**:264-266 导入子页（无注册码）**；证② ds :17；证③ tdgf_cont.js:48；新侧 :47-:50 readOnly＋「实弹 TC90 52,949 行；导出列表/个人编号导入更新两键 tip disabled（approval.js:387-394）＝旧键（审批.md:259 按键：导出列表｜个人编号导入更新）无后端诚实面〔行漂注 238 验收 11③：approval.js 232 批 47ec74f 后 tip 区实锚 :435-:441·10册 :110-:117 所引 :387-:394 系写作期旧行号〕。

## ③ registry 三卡甄别段（237 单义务·恒行卡数=page 同前缀码数）

- tdgf 域 registry 全卡 1 张：REQ-tdgf_cont-tc90Store-Q（type Q·method query·stores [tc90Store_grid, tc90Store_query] 双支同实体）＝查询腿一码满配·**零写码零备码**（写路径 Service 直调 getExcal 不走 REQ·registry 不登·与 I037 PRC 直调「网关未注册」同族判明）。
- 前缀甄别：`"REQ-tdgf_cont` grep 计数=1＝卡数恰合（恒行自洽·w1 五码课收编形制）。

## ④ 真缺口立档 1（④P4 列族漂移·交集型）＋既有注记分记段

- **④P4 列族漂移（立档 1·I038/I051/I046/I041 交集型同款口径）**：旧网格 9 列（fixed 2＝aac003 姓名/aac002 公民身份号码＋header 7＝aab004 结算单元名称/aaa001 社保个人编号/aaa004 公积金账号/aaa003 医保卡编号/aae019 经办人/aae020 经办机构/aae036 经办日期·jsp :100-:110＋probe220 旧截图中文列头 verbatim）vs 新默认 7 列（cols 字段名 atc900/aac003/aac002/atc904/atc90a/aae100/aab004·approval.js :50＋probe220 新截图 verbatim·TC90 池 203 列可勾选）＝**交集 3**（aac003/aac002/aab004）·旧 6 列新无（含 aaa001/aaa004/aaa003 社保个人编号/公积金账号/医保卡编号三列＝**恰系导入腿更新目标三列**（doConfirm 确认文案「将更新对应人员的社保个人编号、公积金账号和医保卡编号」·导入结果回显面受损·如实记））·新 4 列旧无（atc900/atc904/atc90a/aae100）。
- **既有注记分记段（10册判定节已载·不占立档行·如实记）**：
  - 导入腿：doConfirm :79-101 确认文案 verbatim「导入xls文件，将更新对应人员的社保个人编号、公积金账号和医保卡编号，是否确定导入文件。」＋DialogUtil tdgf_dialog_import.jsp 690×150「导入个人编号信息[请选择xls文件]」＋dialog 双键「导入数据/关闭窗口」＋fileFilter xls＋**dojo.io.iframe.send→tdgfService.do?method=getExcal**（:22-:23 亲读·三错误提示 sheet 页错误/格式不满足/完成）＝新侧 :441 note「导入通道属 /import 域二阶段」挂账＋10册 :112「无注册码」在案·两键 tip disabled 诚实面已建（probe220 实拍）。
  - 导出腿：doExport :25-34 HQL 明文 `select atc900,aac003,aac002,aaa001,aaa004,aaa003 from TC90`＋excelTitle「个人信息更新名册」＋hqlTitle「流水号(勿动)，姓名，公民身份证号，社保个人编号，公积金账号，医保卡号，tdgf_export」＋specialExport2＝新侧通用「导出列表」disabled tip 键在网（approval.js :436-:438 note「未接线: 无后端导出通道(报盘 POI 域另行评估)」·GRIDS 通用模板）。
  - 条件族七字段未逐字段接线＝查询面工作台化通例（10册 :116-:117 注记 verbatim＋09册 §6 行 5-6 同口径）＋日期区间算子缺口 tip（approval.js :5-:6）。
- **aae100='1' 预置甄别段（237 单义务·实读后申报·勿预判兑现）**：旧系 **form 条件默认值**形制（page_init :21 `form_aae100.setValue("1")`＋doReset :64-67 重置后再预置·jsp :68 readonly 下拉 codelist lemis_codelist_aae100）——**非 store 活过滤**（vs tdgi :6 setCondition store 层活过滤异形制·vs I032 qs_1.setBindingVars 活过滤亦异）＝用户可改可清的查询默认值·probe220 旧截图「有效标记 [1]」在网实拍运行时铁证。新侧 GRIDS 无 fixed 键＋条件面板无默认值＝**首查行集行为差**（旧点查询带 aae100='1'→PG 48,887 行 vs 新首查全量 53,017 行·差 4,130·PG 双数在案＋新截图 aae100 列 1/0 混合实拍）——**归属判定：照 10册「条件区七字段未逐字段接线＝查询面工作台化通例」既有注记口径·非②P4 立档**（②P4 先例 I032 系 store 活过滤行集恒收窄·本例系可清除的查询默认值·形制不同如实分记）·行为差数字如实记（48,887/53,017）。

## ⑤ ⑤1 形制注（不立档·如实记·1 行档来源）

- **⑤1-1 条件族形制**：旧 7 条件（姓名 like/公民身份号码 rlike/协议编号/结算单元名称 like/有效标记默认 1/登记日期 >= 至 <+·jsp :39-:82）→新通用条件面板＋日期区间算子 tip——10册通例注记口径。
- **⑤1-2 进页形制**：旧进页无自动查询（page_init :11-24 只 connect＋预置不调 doQuery·probe220 旧 reqs **零 action POST** 实锤 30 reqs 全系 screen js 静态资源）＋新 lazy-load 点击页签即查＝**两侧均非自动查询 safe 同款**（I041 先例口径）。
- **⑤1-3 排序形制**：旧无 setOrder（doQuery :45-52 无排序键）vs 新通用 sort=aae036 desc——probe220 URL 无 sort 参数（q 配置无 sort 键·I037 同款两侧同款无排序·URL verbatim 证）——**两侧同款无排序**如实记（新侧 GRIDS 分页器注「主键升序同旧系统」系分页形制非查询排序）。
- **⑤1-4 列头形制注**：GRIDS cols 字段名直用无中文 label（新表头 atc900/aac003/… verbatim）vs 旧中文列头「姓名/公民身份号码/结算单元名称/…」（jsp renderType meta＋probe220 旧截图 verbatim）——I022 tdgj 同款·列头中文化候选候二阶段。
- **⑤1-5 store 名形制**：新单数 tc90Store（GRIDS 虚拟名直传）vs 旧双 store _grid/_query 同实体——10册 :60「同实体无害」引判·候选链 safe·形制记。

## ⑥ 死组（申报不占行）

- tdgf_cont.js 101 行全活零注释死（`grep '^\s*//'`=0·grep_exit=1 真值·214 课重定向法）＝⑥死组空卷申报。dialog jsp templateDownload `display:none`（:25·隐藏模板下载链接·如实记）＋downTemplateForm 隐藏表单（:35-:38）＝非死代码系静态隐藏面如实记。

## ⑦ probe220 四段＋API 直击＋探针课

- **旧 tdgf（8091）**：btns4 verbatim「查询/重置/导出列表/个人编号导入更新」＋条件 7 字段（有效标记 [1] 预置实拍）＋网格 9 中文列头＋**网格 0 行**「本页共0条记录 共0条记录」（进页未查 safe 铁证）＋reqs **零 action POST**（30 reqs 全系 screen js 静态资源＝进页无自动查询实锤）＋**导出/导入两键红线不点**＋pgerr 0。
- **旧 tdgi（8091·乙册共段）**：见 I020 册。
- **新 8080 tab-tdgf**：tabhit true＋reqs 铁证 REQ-tdgf_cont-tc90Store-Q?store=tc90Store&page=1&pageSize=10 verbatim（无 sort 参数恰合⑤1-3）＋表头 7 列字段名＋10 行实数据＋「共 53017 条」＋**导出列表/个人编号导入更新两键灰置 disabled 在网实拍**＋pgerr 0。
- **API 直击双通**（乙册共段）：tdgf→table=TC90 cols_n=203 total=53017；tdgi→table=AA99 cols_n=15 total=1（带 aaa991=2 参数·五字段全录 probe220_live.json）。
- **探针课**：①panes 选择器零命中（lemis.layout.TitlePane 自定义元素未达·tdhaa 先例同款·以 jsp :25/:97 亲读铁证为准）②ths 全 DOM 前段系隐藏页签残留元数据（t1 课再现·真默认列以截图为准）③GRIDS 首签先于目标页签=判定以目标 REQ 命中为准（219 课恒行）。

## ⑧ 错配六卷＋双副本

- 错配六卷全零（grep_exit 真值经文件重定向·产物 work/mg_237_*.txt）：tdgf 卷 `tdgi|tdgj|tdgc|tdgg|tdgh` PCRE 零（mg_237_f_fam.txt·GRIDS 六签一字差族互锁）＋tdgi 卷 tdgf 串零＋五族 PCRE 零（mg_237_i_fam.txt）＋word-boundary 集外双零（mg_237_f_oob.txt/mg_237_i_oob.txt·td/g/f 6 文件＋td/g/i 3 文件归属单一）。
- **tc90Store 同名陷阱专条**：tc90Store* store 名全域 ~170 处（td/b/a~td/b/s 十余页＋td/c 族十余页＋td/d 族＋td/h/m＋td/h/y＋td/i/w＋td/n/a——TC90 基表全系统高频绑定）·各页同名异目录 ds.js jsid 页作用域隔离无害＝**本卷页属 td/g/f 双 ds（_grid/_query）甄别恰合**·错配 grep 互锁中 tdiw（td/i/w·I063 已立档域）word-boundary 零吸恰合。
- **双副本 diff -rq 全 IDENTICAL**：td/g/f 6=6 文件（cont jsp/js＋dialog_import jsp/js＋双 ds）＋td/g/i 3=3 文件（乙册）〔真路径=src/main/webapp/pages↔work/rcpq_backup_20261126_pre_fresh/lemis/pages·228 裁准形制〕。

## ⑨ title 段（四处一致无出入 ✓）

- worklist 位54 title「个人信息更新」＝盘点表 :234 行名＝10册 :37 行名「个人信息更新(tdgf)」＝新 label approval.js :47「个人信息更新」＝probe220 新页签高亮 verbatim——**五证同名·零出入**（vs 位55 tdgi 第四例出入案对照·本例无申报）。

## ⑩ PG 实测汇总

- tc90=53,017（API total 同值恰合·**10册 :37 快照 52,949 系同步漂 +68**——231 批 I032 册实测 tc90=53,017 同值稳定·只数不判漂照单载口径）·tc90 aae100='1'=48,887（I032 批同值稳定·④段行为差证据）·aa99 全表=2（乙册）。

## ⑪ 清册联动预告（237 批·python 实算闭合）

- 档位 54→56 两行（I021＝①1④1⑤1=3 行档〔立档 1〕·I020＝①1④2⑤1=4 行档〔立档 2〕）＋§二标题 141→**144**（+3＝I021 节 1＋I020 节 2〔**②④型占行·①⑤1 不占**照 I067「②1④2⑤1=4 行档→节 3 行」/I063「④2⑤1=3 行档→节 2 行」先例·〔预告初稿按行档总数 +7 误算 141→148·自查勘正如实申报〕〕）＋立档节两节（I021 节 1 行·I020 节 2 行·插 I023 节后）＋§三(a) 131→**134**（pending 133·池④ 65→68 强 32 弱 35 未标 1）＋§四 130→**133**＋§六 +2 源行（I021=1·I020=2·54→56 源）＋合计行 141→**144**（134a+9b+1c）·自查正则照 link_231.py 先例（seg 切分＋I\d{3} 全口径·池④标题行恒入清单·锚取全文行尾 verbatim）。

## ⑫ 遗留申报

- aae100='1' 默认值行为差（差 4,130 行）照通例注记口径不立档·如实分记（§④）——候指导方认可口径。
- 列头中文化候选候二阶段（§⑤1-4）。
- 导入/导出两腿既有挂账维持（/import 域＋报盘 POI 域二阶段·§④分记）。
