# I092 · 市医保异动报盘回盘（旧 tdcay_cont ↔ 新 hz 页 medical kind）

> 单166 批次 B1 · 八节模板（指导单169 按键级升版 v3）。证据标记：[旧·代码]=rainbowpq 实文
> file:line；[旧·文档]=rainbowpq 按键分析文档；[新·代码]=本仓实文。本项 ②③ 主锚＝11册 链 C
> （回执 156，发现1 拼名阻断已修复+实弹）＋01册 行 14b（回执 117 裁决 B 落地）＋08册 申报路 19。

## ① 项定位

| 项 | 值 |
|---|---|
| I号 | I092 |
| 菜单路径（旧） | 人才派遣管理→员工异动/补退费管理→市医保异动报盘回盘 |
| 旧页面 | `pages/td/c/ay/tdcay_cont.jsp`（**静态四页签；运行时实态＝二页签**——page_init :40 removeChild(tab2) 报减、:64 removeChild(tab4) 名册读面，173 活探针实证，见②.1a）＋`tdcay_cont.js`＋弹窗 2：`tdcay_dialog_import.jsp/.js`（回盘导入）、`tdcay_dialog_modify.jsp/.js`（成果确认） |
| 新页面 | `static/js/pages/hz.js`「局方回盘」六险种 kind 架构之 **medical**（hz.js:26 拼名已修＝「市医保异动回盘」；M2 报增回盘链）＋`social.js:71`（报增联动读面） |
| 状态 | 已接（hz.js 六险种 kind，11册 链 C；077 波甄别）——**但仅报增回盘链；旧侧运行时可见面＝报增+异议读面两页签 8 连接（②.1a）；报减腿/名册读面旧侧自身即触发面死（removeChild），新侧无对应＝阶段一忠实非缺口（**⑥ 已裁死面结案，回执 174 验收二.2，2026-12-07**）** |
| 风险层 | 结合部（直指 R 行 12） |
| 文档 | 本文件 |

## ② 旧系统全链（按键级全清单＋请求→过程→表.字段列级）

三证：①02-市医保组.md:41-46（§3 代码级）②`tc9w1Store_grid.ds.js`→TC9W1／`tc9w_bp04Store.ds.js:17`→TC9W_BP04 ③`tdcay_cont.js` 实连清单（下表）。

### ②.1 主页面键全清单（JSP 实文 24 键＋QuickSearch 4 组件 8 事件；grep 闭合）

| 页签 | 键 id＝label [旧·代码 JSP:行] | connect [旧·代码] | 活/死 | 处理器→通道实文 |
|---|---|---|---|---|
| 报增 | btn_imp＝提交个人编号(:90) | :27 注释 | ⛔ 死 | doImp（死码） |
| 报增 | id_no＝上期社保审核不通过数据(:91) | :78 | ⚠ display:none 死 | doQuerySB(:83)「查询导入失败的数据」→DialogUtil.showDialog(:84)（**:77 隐藏——连接执行但不可达**） |
| 报增 | jsid_query_bz＝查询(:93) | :7 | ✅ | doQueryBz(:422)→v_tc90_ab01_tb93Store_grid.setInteraction REQ-43d22715…(:452)→grid_bz(:454)；条件 aaa201<=当月(:606-620 atc9wi 分档) |
| 报增 | jsid_modify＝成果确认(:115) | :36 | ⚠ 连接活·触发面死 | doModify(:120)→DialogUtil.showDialog tdcay_dialog_modify.jsp(:133) 传 atc9w0（**:29 `jsid_modify.domNode.style.display="none"` 运行时隐藏——「死」非无代码而是不可达；②.3-⑤ 复核申报随 171**） |
| 报增 | btn_all＝报增成功(:116) | :14 注释 | ⛔ 死 | doPass（死码；批量置 atc9wf='1' 逻辑在 :470-482 REQ-aeff707f… save 残留） |
| 报增 | jsid_export_bz＝网报导出(:117) | :8 注释 | ⛔ 死 | doExportBz（死码） |
| 报增 | jsid_export_bz_2＝手工导出(:118) | :10 注释 | ⛔ 死 | doExportBz2（死码） |
| 报增 | jsid_imoprt_bz＝社保报增失败导入(:119) | :12 注释 | ⛔ 死 | doImportBz（死码） |
| 报增 | jsid_next_bz＝延续至下月(:120) | :16 注释 | ⛔ 死 | doNextBz（死码；**新侧 hz.js:387-388 实现了「延续至下月(doNextBz)」——②.3-⑦ 候裁**） |
| 报增 | jsid_import＝申报结果导入(:125) | :35 | ✅ | doImport(:96)→DialogUtil.showDialog tdcay_dialog_import.jsp(:120) |
| 报增 | jsid_bz_success＝社保成功校验(:126) | :33 | ⚠ display:none 死 | doImportSuccess(:871)（**:31 隐藏**） |
| 报增 | jsid_imoprt_bz_success＝提交个人编号(:127) | :32 | ⚠ display:none 死 | doImportBzSuccess(:856)→弹 `td/c/k/tdck_dialog_import_bz_success.jsp`（**跨页复用 tdck 弹窗；:30 隐藏**） |
| 报增 | jsid_exp＝导出【已导出】数据(:128) | :26 注释 | ⛔ 死 | doExpYdc（死码） |
| 报减 | id_no_2＝上期社保审核不通过数据(:210) | :79 | ⚠ 触发面死(tab2 移除) | doQuerySB(:83 同上，共用)（**:40 removeChild(tab2) 整页签运行时删除**） |
| 报减 | jsid_query_bj＝查询(:212) | :42 | ⚠ 触发面死(tab2 移除) | doQueryBj(:647)→tc9wStore_bj_grid 条件 `atc9w8='3' and atc9w9='0' and atc9wb='2' and aaa202<=当月`(:653-657) |
| 报减 | jsid_all_bj＝报减成功(:232) | :46 | ⚠ 触发面死(tab2 移除) | doPassBj(:368)→tc9wStore_bj_grid 取 atc9w0/atc900(:374-375) |
| 报减 | jsid_export_bj＝网报模板导出(:233) | :43 | ⚠ 触发面死(tab2 移除) | doExportBj(:669)→window.open(url) |
| 报减 | jsid_export_bj_2＝手工模板导出(:234) | :44 | ⚠ 触发面死(tab2 移除) | doExportBj2——**双定义 :717 注释版＋:754 活版（JS 后定义胜）** |
| 报减 | jsid_import_bj＝社保报减回执导入(:235) | :45 | ⚠ 触发面死(tab2 移除) | doImportBj(:840)→弹 `td/c/k/tdck_dialog_import_bj.jsp`（跨页复用 tdck） |
| 报减 | jsid_next_bj＝延续至下月(:236) | :47 | ⚠ 触发面死(tab2 移除) | doNextBj(:335)→tc9wStore_bj_grid 取 atc900 名单(:340) |
| 读面1 | jsid_query＝查询(:296) | :55 | ✅ | doQuerySuccess(:198)→tc9w_bp04Store_1.reset(:189)＋jsid_grid_success 重绑(:190)＝**批次成功行读面** |
| 读面1 | jsid_reset＝重置(:297) | :56 | ✅ | doReset(:187) |
| 读面2 | jsid_query2＝查询(:384) | :65 | ⚠ 触发面死(tab4 移除) | doQuerySuccess2(:229)→tc9w1Store_L.reset(:195)＋jsid_grid_success2(:196)＝**名册读面** |
| 读面2 | jsid_reset2＝重置(:385) | :66 | ⚠ 触发面死(tab4 移除) | doReset2(:193)（**:64 removeChild(tab4)；活探针证 jsid_query2 已不在 DOM**） |
| QuickSearch | jsid_aaa030 onSelect/onClear | :23-24 | ✅ | doSelectAa03Bz/doClearAa03Bz（户头联动） |
| QuickSearch | jsid_aaa031_bj onSelect/onClear | :49-50 注释 | ⛔ 死 | doSelectAa03Bj/doClearAa03Bj（报减腿户头联动死） |
| QuickSearch | tab3_jsid_aaa031 onSelect/onClear | :57-58 | ✅ | doSelectAa03Tab3/doClearAa03Tab3 |
| QuickSearch | tab4_jsid_aaa031 onSelect/onClear | :67-68 | ⚠ 触发面死(tab4 移除) | doSelectAa03Tab4/doClearAa03Tab4 |

活连 23 行／注释死 9 行（:8/:10/:12/:14/:16/:26/:27/:49/:50）；函数定义 31、其中 doExportBj2 双定义。
**触发面可达（运行时可见且可点）＝仅 8 连接**（②.1a）——活连≠可达。

### ②.1a 运行时触发面实态（173 活界面实测，2026-12-07）

hide/removeChild 实文（`tdcay_cont.js` page_init 直线代码）：

| 行 | 语句 | 效果 |
|---|---|---|
| :9/:11/:13/:15/:17 | setVisible(false) | 报增腿导出×2/失败导入/报增成功(btn_all)/延续至下月 隐藏 |
| :25/:28 | setVisible(false) | jsid_exp 导出已导出／btn_imp 提交个人编号 隐藏 |
| :29 | `jsid_modify.domNode.style.display="none"` | **成果确认隐藏** |
| :30/:31 | display="none" | 提交个人编号(jsid_imoprt_bz_success)/社保成功校验(jsid_bz_success) 隐藏 |
| :40 | `tabContainer.removeChild(tab2)` | **报减页签整片移除**（报减腿 7 键+id_no_2+QS 全不可达） |
| :54 | `// tabContainer.removeChild(tab3)` 注释未删 | tab3 存活 |
| :64 | `tabContainer.removeChild(tab4)` | **名册读面页签整片移除**（jsid_query2/jsid_reset2/QS 不可达） |
| :77 | `id_no.domNode.style.display="none"` | 上期审核不通过数据 隐藏 |

**运行时可达＝8 连接**：tab1 查询(jsid_query_bz :7)＋申报结果导入(jsid_import :35)＋户头 QuickSearch
onSelect/onClear(:23-24)；tab3 查询(:55)＋重置(:56)＋户头 QuickSearch onSelect/onClear(:57-58)。

**活探针证据**（jiaq@8091 chromium 无头，探针 `work/probe_tdcay_live.py` 只读不点写键）：
`work/tdcay_live_probe.json`＋`work/tdcay_live.png`——初始化后 DOM 页签＝`['市医保异动回盘','异议结果查询']`；
jsid_modify computed `display:none`；jsid_exp `visibility:hidden`；jsid_query2（tab4 内）**已不在 DOM**；
截图见 tab 栏二页签、成果确认/申报结果导出均不渲染，查询+申报结果导入在。同法打 tdbp 页
（`work/tdbp_live.png`）：单页签「合同新增导入」、「信息更新」整片不在、jsid_down_tab2 不在 DOM、
id_down `visibility:hidden`。静态 removeChild 结论全部获运行时佐证。
（工程课：本 playwright 版函数式 evaluate 返数组/对象＝None，一律 JSON.stringify 返字符串。）

### ②.2 弹窗族 2（嵌套第 1 层）

| 弹窗 | 键 [旧·代码] | 通道 |
|---|---|---|
| tdcay_dialog_import（申报结果导入） | jsid_import＝导入(:90)／jsid_commit＝提交(:91)／jsid_close＝关闭(:92)／id_down＝模板下载(:93) | REQ-35ccdd77…／REQ-c04a905a…；proc **PKG_保险人员增减.PRC_市医保异动回盘校验**（reader_corpus.txt:41458-41742）＋**PRC_市医保异动回盘提交**；checkIsHave 先拦「存在导入失败数据，请修改后重新导入!」（:36） |
| tdcay_dialog_modify（成果确认） | jsid_save＝保存(:119)／jsid_close＝关闭(:120) | REQ-5d47c63f…／REQ-ca980873…（保存腿） |

### ②.3 按键级发现（候裁决，不自裁）

- **⑤（已裁决——回执 174 验收二.1 准，2026-12-07）**：C6 有意差异**维持**，总账 85 条维持
  （曾报回滚 84 未入账=HOLD 守约，指导方验收§一.7 采信）；死因精化口径＝**连线活·运行时死**
  （:36 连接在，:29 display:none 不可达，弹窗通路代码在）——「静态锚＋运行时一证」双证立规
  （验收§四）双方同守。总账 A23/11册 C6 已按此精化。v3 初判「实连为活」漏 hide 行＝考据不足定因
  （验收§四：双方同款缺陷，执行方 v3 与指导方 §九.3⑤⑥⑦ 同过）。
- **⑥（已裁决——174 验收二.2：二选一裁②死面结案）**：tab2 整腿旧用户从未可达（:40 removeChild，
  活探针佐证），新侧无＝**阶段一忠实非缺口**；A52 不立。**171 任务2（移植）撤销、任务5（报减腿
  e2e）撤销、任务4 转「死面精化记载随动」**（本档 ②.1/②.1a/⑦ 已收编清单＋运行时死因标注；
  R 池 291 冻结不动）。已建资产＝超集保留＋备案（二阶段候选）：/proc PRC_CHECK_TC9W_HZ_IMP＋
  PRC_COMM_TC9W_HZ_IMP、mapping tc9w_bp_bj_hz、PG tc9w_hz 表、doAjax bj 分支。
  **腿位落定（验收二.4）**：/next(:677) **保持 flag="bz"**（报增行语义，超集范围内正确——「腿位
  错挂」提法作废）；/bj(:777)＝补缴 TC9W_BP05 占名（备注立此）；v_tc9w_hz 缺视图＝二阶段候选
  （不补）；**TC9W 腿裁 A=忠实**（brokenTc9wMessage 形态维持；二阶段若复活报减腿，B 修复届时另议）。
- **⑦（已裁决——174 验收二.2③准）**：延续至下月＝**有意差异（新侧超集）**定性采纳；hz.js:387-388
  活键保留；总账备案行随动。
- 其余：报增腿导出×2/失败导入/报增成功批量/导出已导出/提交个人编号(btn_imp)＝旧侧 7 键注释死，
  新侧亦无——双向同为死，不算缺口。

## ③ 新系统全链（UI→请求→服务→表.字段列级；报增回盘链，11册 链 C＋②.3 对拍）

| 节点 | 通道 [新·代码] | 服务→表.字段 | 与旧对拍 |
|---|---|---|---|
| 报增查询（名册读面） | `hz.js:332` 报增查询（dsf-tip btn=查询(doQueryBz)）→ `GET /hz/roster`(:61) | **TC9W1**（hz.js:378 medical=「TC9W1 派遣员工市医保异动信息表」） | 对拍旧 doQueryBz 读面；11册 行 20 |
| 回盘批次读面 | `REQ-43d22715…` → `GET /hz/bp`(:159)→TC9W_BP04 | 同构（11册 行 21） | 一致 |
| 申报结果导入 | `POST /wb/hz/import-bp`（hz.js:108；08册 申报路 19）→ 引擎 tc9w_bp04 17 列 | 写 TC9W_BP04＋透传五键；按证件对齐名册（hz.js:93 注） | 对拍旧 doImport→import 弹窗 |
| 自动校验 | 挂 `PRC_市医保异动回盘校验`（发现1 拼名已修，probe 全名 appCode1） | 同名 proc 同键证件匹配，**无行序机制**（117 裁决 B） | 一致 |
| 成功校验 | hz.js:170（通过/拒绝计数） | 对拍旧 jsid_bz_success→doImportSuccess | 一致（11册 R276 对） |
| 回盘提交门 | hz.js:174-190（先拦「存在导入失败数据…」/空选集「无可提交数据！」） | 11册 行 25/26 | 一致；范围收紧=发现5 挂账 |
| 成果确认 | hz.js:420-424（报增成功=申报结果导入的单行等价） | 对拍旧 doModify→modify 弹窗（通路替换：弹窗→列内按钮）；**旧键 :29 隐藏＝运行时死** | **已裁决⑤（174 验收）：C6 有意差异维持，死因精化=连线活运行时死（超集面）** |
| 延续至下月 | hz.js:387-388（tc90.aaa201+1） | 旧 Bz 隐藏(:17)＋Bj 页签删除(:40)＝运行时整体不可达 | **已裁决⑦（174 验收）：有意差异（新侧超集）** |
| **报减腿** | **无**（hz.js grep 报减 零命中） | 旧 7 键在 tab2 内、:40 removeChild 运行时删除（触发面死，活探针佐证） | **已裁决⑥（174 验收）：裁②死面结案——阶段一忠实非缺口；已建资产超集保留备案（二阶段候选）** |

### ③.9 按键对应关系表（177 任务1；六类封闭枚举＋修订一三分判据 (a)/(b)/(c)）

| # | 功能 | 旧键（id＝标签 [旧·代码锚]） | 新键/入口 [新·代码锚] | 类型 | 判定（含挂账/备案引用） |
|---|---|---|---|---|---|
| Q1 | 报增查询 | jsid_query_bz＝查询 [JSP:93；cont.js:7→doQueryBz :422→REQ-43d22715 :452] | hz.js:331 查询(doQueryBz)→:332→GET /hz/roster :61 | ①直映 | 读面同构（11册 C1/R252；条件 aaa201<=当月分档 cont.js:606-620） |
| Q2 | （仅新侧）名册导入 | —（旧报增名册导入=生产 INVALID 死包无键） | hz.js:323 名册导入键（合同推导推送 TC9W） | ⑤新有旧无 | 等价替代已备案（hz.js:1-4 头注＋铁律1 INVALID 不移植；11册 链 A） |
| Q3 | 申报结果导入（弹窗族→页内导入区） | jsid_import＝申报结果导入 [JSP:125；cont.js:35→doImport :96 弹窗]＋弹窗 4 键 [import.jsp:90 导入/:91 提交/:92 关闭/:93 模板；dialog_import.js REQ-35ccdd77/REQ-c04a905a＋PRC_市医保异动回盘校验/提交＋checkIsHave :36] | hz.js:349 导入键（:108 POST /wb/hz/import-bp）＋成功校验（hz.js:170）＋回盘提交（:174-190） | ③合并(6:3) | 逐成员复核：导入校验（同名 proc :119 自动校验）✓；提交门两拒「存在导入失败数据，请修改后重新导入!」/「无可提交数据!」（:184/:188↔旧 dialog_import.js:36）✓；关闭/模板 2 键随弹窗形态退役＝②形状替换（模板=tc9w_bp04 mapping 反向生成，R254/11册 C3）；**门范围收紧=发现5 挂账原渠道**（R273/R276/R277） |
| Q4 | 批次成功行读面（tab3） | jsid_query＝查询 [JSP:296；cont.js:55→doQuerySuccess :198→tc9w_bp04Store_1]＋jsid_reset＝重置 [JSP:297；:56→doReset :187] | hz.js 批次读面（GET /hz/bp :159→TC9W_BP04） | ①直映 | 同构（11册 C2/R253/R272）；重置=客户端清条件等价 |
| Q5 | 成功校验 | jsid_bz_success＝社保成功校验 [JSP:126；cont.js:33→doImportSuccess :871；**:31 display:none 运行时死**] | hz.js:170 成功校验 | ⑤新有旧无→**候裁申报（总账备案行候补）** | 旧键运行时死（②.1a 双证）；新侧活实现＝超集候选，无既有备案行——**177 ③.9 产出，随回执申报候裁不静默** |
| Q6 | 成果确认 | jsid_modify [JSP:115；cont.js:36→doModify :120 弹窗；**:29 display:none**]＋modify 弹窗 2 键 [modify.jsp:119 保存/:120 关闭；REQ-5d47c63f/REQ-ca980873] | hz.js:420-424 列内按钮＋弹窗 :588 | ⑤新有旧无 | **已裁决⑤（174 验收二.1）：C6 有意差异维持，死因精化＝连线活·运行时死**（总账 A23/11册 C6）；通路替换 弹窗→列内 |
| Q7 | 延续至下月 | jsid_next_bz [JSP:120；cont.js:16 注释死→doNextBz 死码] | hz.js:387 延续至下月(doNextBz)→:387-388（aaa201+1） | ⑤新有旧无 | **已裁决⑦（174 验收二.2③准）：有意差异（新侧超集）**；TC9W 腿 A 忠实随动（hz.js:1-3 注） |
| Q8 | 上期审核不通过数据 | id_no [JSP:91；cont.js:78 连接活但 **:77 display:none**→doQuerySB :83 硬编码 flag:'bz'] | 无 | ④旧有新无→**(c) 死面结案** | 174 裁决⑤同族（连线活·运行时死）；tdck_dialog_error 弹窗通路他页可达=册外注（174 §一.5） |
| Q9 | 报增腿注释死 7 键 | btn_imp(:90,:27)／btn_all(:116,:14)／jsid_export_bz(:117,:8)／jsid_export_bz_2(:118,:10)／jsid_imoprt_bz(:119,:12)／jsid_exp(:128,:26)／jsid_imoprt_bz_success(:127,:32 display:none，弹 tdck 跨页件死面连坐) | 无 | ⑥旧死新无→(c) | 双向同死（②.3「其余」行） |
| Q10 | 报减腿 7 键＋QS | id_no_2(:210,:79)／jsid_query_bj(:212,:42)／jsid_all_bj(:232,:46)／jsid_export_bj(:233,:43)／jsid_export_bj_2(:234,:44 双定义 :717/:754)／jsid_import_bj(:235,:45)／jsid_next_bj(:236,:47)＋QS bj(:49-50 注释) | 无 | ⑥旧死新无→**已裁 (c) 死面结案** | **174 验收二.2 裁②**：tab2 :40 removeChild 整腿不可达＝阶段一忠实非缺口；已建资产超集保留备案（二阶段候选）；TC9W 腿裁 A=忠实（brokenTc9wMessage）；/bj:777 补缴占名备注（②.3-⑥） |
| Q11 | 名册读面（tab4） | jsid_query2(:384,:65)／jsid_reset2(:385,:66)＋QS tab4(:67-68) | 无 | ⑥旧死新无→**(c)** | :64 removeChild 死面结案；v_tc9w_hz 缺视图=二阶段候选不补（174 验收二.4） |
| Q12 | 户头 QuickSearch（bz/tab3） | QS jsid_aaa030 onSelect/onClear [cont.js:23-24]＋tab3_jsid_aaa031 [:57-58] | hz.js medical 户头筛选（导入自动回填 :114-118） | ①直映 | 户头联动等价（自动回填＝超集增强括注） |

**表外非键件对拍**：grid_bz/jsid_grid_success 双网格 ↔ 新 el-table 读面（随 Q1/Q4）。

## ④ 判定（完整句）

**名册/批次读面与文件导入三节点＝一致（通路替换：旧 tdcay 独页二页签（运行时实态）↔新 hz
medical kind，C1-C3；Q1/Q3/Q4）；自动校验＝一致（同名 proc 同键证件匹配；发现1 已修复+probe
实弹）；回盘匹配行序＝一致（117 裁决 B 废除新侧发明后与旧「无行序机制」对齐）；提交门两拒＝
一致（范围收紧=发现5 挂账候裁）（Q3）；成功校验＝⑤超集候选候裁申报（Q5，177 ③.9 产出，总账
备案行候补）；成果确认＝已裁决⑤（174 验收二.1）：C6 有意差异维持，死因精化＝连线活·运行时死
（Q6）；延续至下月＝有意差异（新侧超集）（⑦ 准，Q7）；报减腿/名册读面＝旧侧触发面死（:40/:64
removeChild），新侧无对应＝阶段一忠实非缺口（⑥ 裁②死面结案，已建资产超集保留备案二阶段候选；
Q10/Q11）；上期不通过数据/报增注释死 7 键＝⑥双向同死（Q8/Q9）；名册导入＝⑤等价替代已备案
（Q2，INVALID 死包）；QS＝①直映（Q12）。候裁在途＝发现5（原渠道）＋Q5 成功校验超集候选（随
回执申报），其余裁决闭环。**

## ⑤ 测试数据

- 隔离月 **209911/209912**；户头 `aaa030='999001'`；操作员 `aae011='9999'`。
- TC9W_BP04 夹具 17 列 Excel（模板=sys_import_mapping 反向生成；`scripts/e2e_import_sys.py` 107 断言
  含专项/回盘路可复跑）。
- 匹配夹具：AC01（或 TC90）放 1 行身份证与 BP04 行 AAC002 一致（15/18 位两形态各一）→ 校验应全匹配；
  再放 1 行 AAC002 无主 → 置 '2' 未命中，提交被先拦文案拦下。
- 报减腿候选补测（若 ②.3-⑥ 裁决补链）：TC9W 台账放 atc9w9='0' 报减行 → 旧 Bj 查询应出、新侧现状无面。

## ⑥ 人工可复测步骤

旧（http://localhost:8091，zhanghsh）：
1. 员工异动/补退费管理→市医保异动报盘回盘：**默认报增页签**；主网格读面行数 vs `SELECT count(*) FROM tc9w1`。
2. 申报结果导入弹窗→选 17 列 Excel→导入→自动校验提示；`SELECT aac002,匹配标志位 FROM tc9w_bp04 WHERE aae002='<月>'`。
3. 勾含未命中行→提交：预期「存在导入失败数据…」；只勾匹配行→提交成功。
4. ~~报减页签~~ **作废（173 实走 2026-12-07）**：报减页签不存在（:40 removeChild）——本步改查
   页签栏只有「市医保异动回盘/异议结果查询」两页签（活探针已证，截图 work/tdcay_live.png）。
5. ~~成果确认~~ **作废（同上）**：键 :29 隐藏不渲染——改核 grid 工具栏无「成果确认」按钮。

新（http://localhost:8080 → hz 局方回盘页 → medical 页签）：
1. 名册/批次两读面行数与旧一致；SQL 同上（PG）。
2. 导入同款 Excel：预期校验+落 TC9W_BP04；无主行=即拒（117 裁决 B 后无行序兜底）。
3. 提交门两拒文案逐字复测；成功校验计数与旧一致。
4. 成果确认列操作（对应旧弹窗通路——旧键运行时死，此处系新侧超集行为，已裁决⑤）；**报减腿操作无入口**
   （已裁决⑥：阶段一忠实非缺口，死面结案）。

## ⑦ 覆盖映射（核销 R 号清单）

- **直指 12 行（全列）**：R012（01:157 回盘匹配无行序+117 裁决 B）、R163（08:62 申报路 19）、
  R175（08:224 透传五键）、**R188（08:363 双归属=tdcay+tdlb，本项与 I148 各列全）**、R252（11:60
  C1 名册读面）、R253（11:61 C2 批次读面）、R254（11:62 C3 导入 17 列）、R271（11:398 读面行锚）、
  R272（11:399 批次 REQ）、R273（11:400 导入自动校验）、R276（11:403 提交门先拦）、R277（11:404
  空选集拒）。
- C4/C5（11册 :63-64）系缺陷基底＝不在 291 盘点（b=N）；C6（:65）**已裁决⑤：维持有意差异**
  （总账 A23 死因精化）；报减腿 ⑥ 裁死面结案**不补链**（R 池 291 冻结；旧 Bj 键 7 枚触发面死
  无直指行——与「死键不占行」口径自洽；已建资产二阶段候选若复活，届时 R 池扩容另议）。

## ⑧ 验收记录 ＋完备判据自查

- **173 活界面实测（2026-12-07，jiaq@8091，只读探针）**：见②.1a——DOM 二页签/jsid_modify display:none/
  jsid_exp hidden/jsid_query2 不在 DOM；截图 `work/tdcay_live.png`＋JSON `work/tdcay_live_probe.json`，
  脚本 `work/probe_tdcay_live.py`。
- **回执 174 验收通过（2026-12-07，read/6092869）**：§一 四条硬证据指导方亲读独立复证
  （page_init 零 if 包裹亲数/隐藏族逐行/tab2 七键全在块内/TC9W.class javap 属性表缺列）＋
  §三 173 首批核验通过＋§四 定因=考据不足（双方同款）立规=**「静态锚＋运行时一证」双证方可下
  活/死结论**（连线实挂≠可见，可见≠可达）。
- **v3→v3.1 勘正已验收**：②.1 触发面列/②.1a/⑤⑥⑦ 裁决态全部落地；HOLD 守约采信（A52 零命中、
  84 未回写）。
- 裁决挂账：发现5（门范围收紧）候裁（原渠道）；其余零在途。
- **完备判据（指导单169：②键数=旧实文 grep 键数）**：JSP 键 grep=24（报增 13＋报减 7＋查询区 4）
  ↔ ②.1 表 24 行 ✓；QuickSearch 组件 4（8 事件）↔ 表 4 行 ✓；弹窗键 grep=6（import 4＋modify 2）
  ↔ ②.2 表 6 键 ✓；connect 实文活 23/死 9 ↔ ②.1 活死列 ✓；**触发面层：hide/removeChild 行 grep
  闭合（:9-:31/:40/:54/:64/:77 全列②.1a），可达 8 连接逐行锚 ✓**；死码函数与双定义（doExportBj2
  :717/:754）已注 ✓。**键级＋触发面级双闭合；活/死结论均有静态锚+运行时探针双证（173/174 立规）。**
- **177 任务2 ③.9 双向闭合自查（2026-12-07）**：旧键全集＝24 键（报增 13：Q1/Q3/Q5/Q6/Q7/Q8/Q9；
  报减 7＋QS bj→Q10；查询区 4：Q4×2＋Q11×2）＋QS 4 组件（bz/tab3→Q12；bj→Q10；tab4→Q11）＋
  弹窗 6 键（import 4→Q3；modify 2→Q6）＝**逐键恰好一次 ✓**；新键全集＝名册导入→Q2／查询→Q1／
  导入+成功校验+提交门→Q3／批次读面→Q4／延续至下月→Q7／成果确认→Q6／户头筛选→Q12＝恰好一次 ✓；
  ④ 每句回指 Q# ✓。三分判据落位：Q10/Q11/Q8/Q9＝(c) 死面结案锚 174；Q6/Q7＝⑤已裁（174）；
  Q2＝⑤已备案（INVALID）；**Q5＝⑤候选候裁（新增申报）**。
