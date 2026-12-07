# I011 · 合同导入&信息更新（旧 tdbp_cont ↔ 新 imports 四路工作台＋hire 单人路＋change 批量表单路）

> 单166 批次 B1 · 八节模板（指导单169 按键级全键版）。证据标记：[旧·代码]=rainbowpq 实文
> file:line；[旧·文档]=rainbowpq 员工管理菜单按键分析/01-合同导入与信息更新.md；[新·代码]=本仓实文。
> 本项 ②③ 主锚＝08册 链路总表行 1-7（R148-R152＋发现3/发现8）＋01册 §1 行 1-2（R001/R002）
> ＋03册 链路总览行 9/14（R036/R040）。

## ① 项定位

| 项 | 值 |
|---|---|
| I号 | I011 |
| 菜单路径（旧） | 人才派遣管理→员工管理→合同导入&信息更新 |
| 旧页面 | `pages/td/b/p/tdbp_cont.jsp`（**双页签**：tab1 合同新增导入／tab2 信息更新〔cont.js:16 运行时移除〕）＋`tdbp_cont.js`＋弹窗 5：`tdbp_dialog_import{,1,2,3,4}.jsp/.js` |
| 新页面 | `static/js/pages/imports.js`（四路工作台：新签 tc90_impnew 60列／更新 tc90_bp2 15列／续签 tc90_bp3 9列／新增保险 tc90_bp4 13列）＋`hire.js`（新签单人路，hire.js:1-3 头注＝旧新签弹窗校验/提交按钮等价）＋`change.js`（终止批量 ：44-48／续签表单路 ：33-40） |
| 状态 | 已接（imports.js:1 头注「四弹窗工作台化」；终止导入=通路替换 change.js，03册 行9） |
| 风险层 | 结合部（直指 R 行 10） |
| 文档 | 本文件 |

## ② 旧系统全链（按键级全清单＋请求→过程→表.字段列级）

三证：①[旧·文档] 员工管理菜单按键分析/01-合同导入与信息更新.md（:15 弹窗↔主键映射／:26 id_down
隐藏／:8,:92-99 tab2 死线／:66 D 节模板预填）②`tc90_bp*Store*.ds.js`→TC90_BP 族＋`ac01_gxStore_L.ds.js:17`=AC01_GX
③`tdbp_cont.js`＋五弹窗 js 实连清单（下表，jsdead=0 无注释 connect）。

### ②.1 主页面键全清单（JSP 实文 12 键＋QuickSearch 1 组件 2 事件；grep 闭合）

| 页签 | 键 id＝label [旧·代码 JSP:行] | connect [旧·代码] | 触发面 | 处理器→通道实文 |
|---|---|---|---|---|
| tab1 | id_down＝合同导入模板下载(:87) | cont.js:20 | **隐藏**（cont.js:31 setVisible(false)；[旧·文档]:26）——且指旧 module `tc90_imp`（cont.js:146） | doExp(:143)→specialExport1(module=tc90_imp,「合同批量导入模板」) |
| tab1 | id_query＝查 询(:88) | :27 | ✅ | doQueryTab1(:49)→tc90Store_1.setInteraction REQ-b7236806cf384e49a25b9999a6ae0d07(:58)→id_grid(:90)；条件 aae036 日期区间(:51/:57 ≥/<+)＋aae019 经办人(:60-63 readonly)＋qs_atb930＋atb90r(:74-77)；grid 自带导出 toolbar export="1"(:119) |
| tab1 | jsid_imp_tab1＝合同新增批量导入(:124) | :21 | ✅ | doImpTab1(:63)→弹 `tdbp_dialog_import.jsp`「员工合同批量导入」(:65-66) |
| tab1 | jsid_imp_tab3＝合同批量解除及更新(:125) | :22 | ✅ | doImpTab3(:79)→弹 `tdbp_dialog_import1.jsp`「员工合同解除批量导入」(:81-82) |
| tab1 | jsid_imp_tab4＝未解除合同批量更新(:122) | :23 | ✅ | doImpTab4(:95)→弹 `tdbp_dialog_import2.jsp`「未解除合同批量更新导入」(:97-98) |
| tab1 | jsid_imp_tab5＝合同续签批量导入(:126) | :24 | ✅ | doImpTab5(:111)→弹 `tdbp_dialog_import3.jsp`「续签合同批量导入」(:113-114) |
| tab1 | jsid_imp_tab6＝批量新增保险(:123) | :25 | ✅ | doImpTab6(:127)→弹 `tdbp_dialog_import4.jsp`「新增保险批量导入」(:129-130) |
| tab1 | qs_atb930 onSelect/onClear（结算单元，configId tdba_tb93 JSP:71） | :33-34 | ✅ | doSelectForm1(:37)/resetForm1(:45) |
| tab2 | jsid_clear＝清空批次号(:167) | :7 | ⛔ **整签隐藏**（cont.js:16 `tab.removeChild(tab2)`；[旧·文档]:8,:92-99；08册 发现8 已结案） | doClearAce100_2(:212)（仅清 ace100_ac01 变量 :213） |
| tab2 | jsid_query＝查询(:168) | :8 | ⛔ 同上 | doQueryTab2(:198)→ac01_gxStore_L REQ-b7236806…(:206)→jsid_grid_2(:171) |
| tab2 | jsid_reset＝重置(:169) | :9 | ⛔ 同上 | doResetTab2(:191) |
| tab2 | jsid_down_tab2＝模板下载(:194，LinkButton) | :10 | ⛔ 同上 | doDownTab2(:187)→downFile(null,"ac01_gx.xls","信息更新.xls") |
| tab2 | jsid_imp_tab2＝导入(:195) | :11 | ⛔ 同上 | doImpTab2(:155)→`lemis.imp.Import("ac01_gx")`(:157)→**PKG_IMP.PRC_AC01_GX_IMP**(:166，paraIn=[批次主键] :167) |

connect 合计 13 行全活（无注释 connect）；隐藏 6 键＝DOM 级移除/setVisible，**接线仍在**（与 I007
注释 connect 死线不同型）。

### ②.2 弹窗族 5（嵌套第 1 层；每弹窗 4 键＋QuickSearch qs_atb931 2 事件＝10 事件）

通用两段式（[旧·文档] :11-13）：校验段=Import 上传→写 BP 暂存表＋CE10 批次→「XX校验」逐行打
ACE10A；提交段=「确认提交」→checkIsHave 数 ace10a→「XX提交」写正式表。

| 弹窗 | 键 [JSP:行] | 导入腿 | 提交腿（checkIsHave 门→proc） | 批次读面/模板 |
|---|---|---|---|---|
| import 新签「员工合同批量导入」 | id_down(:115)／jsid_imp_tab1＝合同批量导入(:116)／id_commit＝确认提交(:117)／id_close＝关闭(:118)；qs_atb931（js:10-11） | `Import("tc90_impnew")`(js:128 活；:127 注释 tc90_imp 残)→TC90_BP→**PKG_派遣批量导入.PRC_员工导入校验**(:144 活；:143 注释 PKG_IMP_FZ.PRC_TC90_IMP 残) | 门 ace10a in('3','4')(:48 活；:47 注释 '3' 残)→**PRC_员工导入提交**(:50 活；:49 注释 PKG_IMP_FZ.PRC_COMMIT_TC90_IMP 残)；写 AC01/TC90('3')/TC90_LIST/TB91('20','2')（08册 row1；[旧·文档] A 节） | grid tc90_bpStore(_1) REQ-010bbaa4…(:91/:97/:105/:111)；tb93Store_Q REQ-tdbp_cont-tb93Store-Q(:24)；doExp module=tc90_impnew(:173 活/:172 残) |
| import1 解除「员工合同解除批量导入」 | id_down(:86)／jsid_imp_tab1(:87)／id_commit(:88)／id_close(:89)；qs_atb931（js:10-11） | `Import("tc90_impdel")`(js:119)→TC90_BP1→**PRC_员工终止导入校验**(:134) | 门 '3'→**PRC_员工终止导入提交**(:48)；UPDATE TC90 报减镜像＋TB91('23')（03册 行9；[旧·文档] B 节） | grid tc90_bp1Store(_1) REQ-ff006280…(:83/:89/:97/:103)；tb93 REQ-ff006280…(:24)；doExp module=tc90_impdel(:162) |
| import2 更新「未解除合同批量更新导入」 | id_down＝合同更新模板下载(:89)／jsid_imp_tab1＝合同更新导入(:90)／id_commit(:91)／id_close(:92)；qs_atb931（js:10-11） | `Import("tc90_bp2")`(js:119 活/:118 残)→TC90_BP2→**PRC_员工更新校验**(:135 活/:134 残 PKG_IMP_FZ) | 门 '3'→**PRC_员工更新提交**(:47)；UPDATE TC90 十三列不写 TB91（08册 row3；[旧·文档] C 节） | grid tc90_bp2Store(_1) REQ-c6a472b7…(:82/:88/:96/:102)；tb93 REQ-e7f1766e…(:24)；doExp module=tc90_impupdate(:164 活/:163 残) |
| import3 续签「续签合同批量导入」 | id_down＝合同续签模板下载(:84)／jsid_imp_tab1＝合同续签导入(:85)／id_commit(:86)／id_close(:87)；qs_atb931（js:10-11） | `Import("tc90_bp3")`(js:128 活/:127 残)→TC90_BP3→**PRC_员工续签校验**(:144 活/:143 残 PKG_IMP_FZ) | 门 '3'→**PRC_员工续签提交**(:50 活/:49 残)；INSERT TC90_QDLS＋UPDATE TC90 ATC90F='2' 不写 TB91（03册 行14；[旧·文档] D 节） | grid tc90_bp3Store(_1) REQ-fc64196b…(:91/:97/:105/:111)；tb93 REQ-1c9ae415…(:24)；doExp module=tc90_impxq(:177 活/:176 残)＋**HQL 预填在保合同名单**(:175 `atb90r='3' and ATB930=…`；[旧·文档] D 节⚠；08册 :144 已登记) |
| import4 保险「新增保险批量导入」 | id_down＝新增保险模板下载(:87)／jsid_imp_tab1＝新增保险导入(:88)／id_commit(:89)／id_close(:90)；qs_atb931（js:10-11） | `Import("tc90_bp4")`(js:128 活/:127 残)→TC90_BP4→**PRC_新增保险校验**(:143 活/:142 残 PKG_IMP_FZ) | 门 '3'→**PRC_新增保险提交**(:50 活/:49 残)；INSERT TB91('21','2')＋TC92（参保生效依赖 bgsh '21' 审核；[旧·文档] E 节⚠） | grid tc90_bp4Store(_1) REQ-f131dabd…(:91/:97/:105/:111)；tb93 REQ-7b861a65…(:24)；doExp module=tc90_bp4(:172 活/:171 残) |

弹窗 js 各含提交后 doQueryTab1 刷新腿（store 名 _1/无 _1 交替混用，[旧·文档]:76,:103「提交后失败
页签不刷新」同病四弹窗）。

### ②.3 按键级发现（本项零新增候裁——三证双向闭合，仅键级补强注）

- **旧菜单文档全对上**：[旧·文档] 键表/映射/隐藏/预填/门值与本档实文逐键吻合（:15/:26/:8/:66/:13）；
  08册 §3 已锚 :128/:119/:175 通道行。**不立新候裁、不改任何已验收判定。**
- 补强注（键级新增粒度，不改判定）：①PKG_IMP_FZ 旧通道注释残共 **14 处**（import 5＋import2 3＋
  import3 3＋import4 3；import1 无）——活体全走 PKG_派遣批量导入（生产 INVALID 包之一，铁律1；
  运行时证据=黄金对照＋e2e_import_sys 实弹，08册 全册基底）；②弹窗批次读面 grid REQ 五弹窗各
  异哈希（上表末列）；③qs_atb930/qs_atb931 QuickSearch 事件锚入册。

## ③ 新系统全链（UI→请求→服务→表.字段列级）

| 节点 | 通道 [新·代码] | 服务→表.字段 | 与旧对拍 |
|---|---|---|---|
| 四路工作台 | `imports.js:15-31` TABS 配置（bp/bp2/bp3/bp4；cols 60/15/9/13；head 4；check/commit proc 名内联） | 引擎批次表 TC90_BP/BP2/BP3/BP4＋CE10 | 08册 rows1/3/4/5 一致 |
| 模板下载 | `imports.js:212` GET `/import/sys/{id}/template` | sys_import_mapping 元数据反向生成 xlsx | **有意差异（备案 106；08:344）**：旧=静态 .xls（续签 impxq 预填在保名单 ：175）；文案差异无害 |
| 上传 | `imports.js:149` POST `/import/sys/{id}`（:125 注「东软弹窗[导入]键→通用导入引擎」） | 引擎落批次 CE10.ACE100 | 一致（08册 引擎契约 15 规则） |
| 校验 | `imports.js:173` api.proc(PKG+t.check) | 同名 proc（TdbpImportCases.kt） | 一致（08册 rows1/3/4/5 proc 行） |
| 提交门 | `imports.js:182-190`（:183 注：新签门 ace10a ('3','4')、更新/续签/保险门 '3'；0 行→「没有符合条件的数据!」:190 不调过程） | — | 对拍旧 checkIsHave（R002=01:144 一致） |
| 提交 | `imports.js:200` api.proc(PKG+t.commit) | AC01/TC90/TC90_LIST/TB91（新签）；TC90 报减镜像＋TB91('23')（终止路）；ATC90F='2'＋QDLS（续签）；TB91('21','2')＋TC92（保险） | 一致（08册 五行；03册 行9/14） |
| 透传五键 | `imports.js:138` aae011=oper.aae011；非 bp 加 aae002/aaa203=nextMonth | R168（08:214） | 一致（aae011 为经办、aab004 源=旧 atb931） |
| 新签单人路 | `hire.js:1-3`（批次 tc90_bp→PRC_员工导入校验→无拒绝行才提交） | 同上四表 | 等价旧新签弹窗两段式 |
| 终止批量路 | `change.js:44-48` /wb/terminate-batch＋PRC_员工终止导入校验/提交 | TC90_BP1→TC90＋TB91('23') | **通路替换**（旧弹窗B→新 change.js 终止页签；08册 row6 发现3 已验收） |
| 续签表单路 | `change.js:33-40`（ace10a='2' 拒绝行不提交 ：34-36；PRC_员工续签提交 :39） | TC90_QDLS＋ATC90F='2' | 一致（R151「另有 change.js 表单路」） |
| 信息更新(ac01_gx) | **无**（08册 row7「在册无前端」） | PKG_IMP.PRC_AC01_GX_IMP 在册零活口 | **旧死线忠实**（旧 tab2 已删；08册 发现8/147 验收追认；本档 ②.1 补强锚=removeChild cont.js:16） |

## ④ 判定（完整句）

**四路导入引擎（入口两段式/校验提交 proc/门文案/批次表）＝一致（通路形态：旧弹窗×5↔新 imports
四页签＋hire 单人＋change 批量路，模板供给=有意差异已备案 106）；终止导入＝通路替换一致（08册
发现3）；信息更新 tab2＝旧死线忠实双向死（08册 发现8 结案追认，新侧不补=忠实）；主页模板下载
隐藏与 tab2 整签隐藏＝旧侧自身下线行为，非新侧差异。**

## ⑤ 测试数据

- 隔离段 2099（批次/操作员隔离带，e2e_import_sys 夹具口径）；结算单元取隔离户头 `999001`。
- 四路 Excel 按 sys_import_mapping 反向模板（`GET /import/sys/{id}/template` 实取）；新签 60 列
  含跨年基数标识；夹具造 ace10a='2' 拒绝行验提交门「没有符合条件的数据!」。
- 可复跑件：`scripts/e2e_import_sys.py`（合同四路实弹，当前 107 断言）＋`scripts/e2e_business.py`
  步 1-2（新签单人路）＋`work/tpl_compare.py`（17 份模板台账）。

## ⑥ 人工可复测步骤

旧（http://localhost:8091，zhanghsh）：
1. 员工管理→合同导入&信息更新：**无「信息更新」页签**（removeChild :16）；「合同导入模板下载」
   主键**不可见**（:31）；模板下载实走各弹窗内 id_down。
2. 查 询→id_grid 出 TC90 合同列表（日期区间/经办人/结算单元条件）。
3. 五导入键逐一点击：弹窗标题依次=员工合同批量导入/员工合同解除批量导入/未解除合同批量更新
   导入/续签合同批量导入/新增保险批量导入；续签弹窗模板下载应**带出该结算单元在保名单**（:175）。
4. 新签弹窗：选文件→校验（ACE10A 打标）→勾含 '2' 行提交→「没有符合条件的数据!」；只勾 '3' 行→
   提交成功，`SELECT ace10a,count(*) FROM tc90_bp GROUP BY ace10a` 对照。

新（http://localhost:8080）：
1. 新签导入页 imports：四页签（新签60列/更新15列/续签9列/新增保险13列）；hire 页单人路；
   change 页终止/续签批量。
2. 模板下载（空模板，无名单预填＝备案 106）；上传→自动校验→提交门同文案；批次明细表读
   CE10.ACE100。
3. 提交后 SQL 同上（PG 侧 tc90_bp 族）；保险路提交后 TC92 出变更单、等审核台 bgsh '21'。

## ⑦ 覆盖映射（核销 R 号清单，10 行全列）

| R号 | 锚 | 内容 | 判定 |
|---|---|---|---|
| R001 | 01:143 | 批量导入入口：tdbp 弹窗五键/TC90_BP 批次 ↔ imports 页签四路同批次表 | 一致(模板活升级: sys_import_mapping 反向生成) |
| R002 | 01:144 | 提交防呆门：checkIsHave COUNT 0 行「没有符合条件的数据!」不调过程 ↔ commit() 同条件同文案 | 一致 |
| R036 | 03:32 | 终止导入（批量）：tdbp import1 ↔ change.js 终止页签＋/wb/terminate-batch | 一致（同构 TdbpImportCases；通路替换=发现3） |
| R040 | 03:37 | 续签导入（批量）：tdbp import3 ↔ change.js 续签页签＋/wb/renew-batch | 一致(另有 change.js 表单路) |
| R148 | 08:44 | row1 tc90_impnew 60列 ↔ imports 新签 ↔ PRC_员工导入校验/提交 | 一致 |
| R149 | 08:45 | row2 tc90_bp 54列 引擎路（无前端，e2e §1 实弹；旧 :127 注释残） | 一致(引擎路) |
| R150 | 08:46 | row3 tc90_bp2 15列 ↔ imports 更新 ↔ PRC_员工更新校验/提交 | 一致 |
| R151 | 08:47 | row4 tc90_bp3 9列 ↔ imports 续签 ↔ PRC_员工续签校验/提交 | 一致(另有 change.js 表单路) |
| R152 | 08:48 | row5 tc90_bp4 13列 ↔ imports 新增保险 ↔ PRC_新增保险校验/提交 | 一致 |
| R168 | 08:214 | 透传参数 tc90_impnew {atb930,atb900,aab001,aab004:atb931} ↔ {aab001,aab004,atb900,atb930,aae011}＋非bp 加 aae002/aaa203 | 一致(aae011 为经办, aab004 源=旧 atb931) |

- row6 tc90_impdel（08:49）＝R036 同物（03册 行9 锚）；row7 ac01_gx（08:50）＝死线在册（发现8
  结案，旧侧 0 直指行→不占 R 号，本档 ②.1 键级在案即义务凭证）。

## ⑧ 验收记录（留白）＋完备判据自查

- **173 活界面实测（2026-12-07，jiaq@8091，只读探针 work/probe_tdcay_live.py）**：DOM 初始化后
  页签＝`['合同新增导入']`（「信息更新」tab2 整片不在 DOM）；jsid_down_tab2（tab2 内模板下载键）
  已不在 DOM；id_down `visibility:hidden`（隐藏锚活证）；截图 `work/tdbp_live.png`（tab1 五批量
  导入键+查询渲染，与 ②.1 tab1 锦表一致）。静态 removeChild/隐藏锚结论全部获运行时佐证。
- 指导方抽检：（待填——建议抽验 cont.js:16/:31 隐藏锚＋import3 :175 预填 hql＋R168 透传双腿）
- 裁决挂账：无（本项零候裁；发现3/发现8 均已验收结案）。
- **完备判据（指导单169：②键数=旧实文 grep 键数）**：主页面 JSP 键 grep=12（tab1 7＋tab2 5）
  ↔ ②.1 表 12 行 ✓；QuickSearch qs_atb930 1 组件 2 事件 ↔ ②.1 1 行 ✓；弹窗键 grep=5×4=20
  ↔ ②.2 表 20 键 ✓；弹窗 qs_atb931 5×2=10 事件 ↔ ②.2 各行 ✓；cont.js connect 13 全活＋弹窗
  connect 5×6=30 全活（jsdead=0，无注释 connect）↔ 活/隐藏列 ✓；隐藏键 6（DOM 级）与死码
  0 已区分 ✓；PKG_IMP_FZ 注释残 14 处清单化（②.3）✓。**零漏键闭合。**
