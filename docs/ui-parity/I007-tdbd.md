> 【327 批整理注记 2026-12-10】本文所引历史脚本（scripts/ 下 e2e_bc*/probe_ddcp*/probe_write*/w*_smoke·norm*/census*/norm281*/uat_* 族）与历史批盘档（work/ddcp257~ddcp321 系·含 _auto）已于 327 整理批挪入 `work/backup_tidy_20261210/`（原相对路径镜像保留·全程零删除·映射表 `work/ddcp327/327_move_plan.tsv`）；六绿脚本、scripts/db|replay、work/ddcp305|ddcp323 及种子迁移数据族留原位未动。按原路径经映射可溯。

# I007 · 员工信息审核（旧 tdbd_cont ↔ 新 audit·tdbd 页签）

> 单166 批次 B1 · 八节模板（指导单 169 按键级演进版）。证据标记：[旧·代码]=旧 JSP/JS/PL/SQL
> file:line；[旧·文档]=rainbowpq docs 登记；[新·代码]=本仓 Kotlin/JS file:line；[册]=docs/flow-spec
> 已验收册文。**本档②节为按键级权威考据**（指导单 169 任务 1a：JSP/cont.js/弹窗 js 实文逐键，
> 嵌套逐层至叶）。**⚠ 活路由发现（单169 考据产出；已裁决——回执 170 §九.3①-④准 2026-12-07，见②.3/⑧）**：旧单笔实活路由为
> doLeader（tdbd_cont.js:527 起），02册 §3 所锚 openPage（:78-198）零活调用＝死副本。

## ① 项定位

| 项 | 值 |
|---|---|
| I号 | I007（子页面 12 行 I007.1-I007.12 已注册总表，指导单 169 任务 1b） |
| 菜单路径（旧） | 人才派遣管理→员工管理→员工信息审核 |
| 旧页面 | `pages/td/b/d/tdbd_cont.jsp`＋`tdbd_cont.js`（网格 v_tc90_tb91Store_L）＋弹窗族 12（§②.2）＋二级弹窗 2（mx/mxjs） |
| 新页面 | `static/js/pages/audit.js` 页签 tdbd＋DLGS 9 项弹窗配置（:29-57） |
| 状态 | 已接（audit.js:1 码注；09册 §0 行 1） |
| 风险层 | 结合部（直指 R 行 22） |
| 文档 | 本文件（子页面行同指本档②节） |

## ② 旧系统全链（按键级权威考据，实文逐键）

### ②.1 主页面 7 键（tdbd_cont.jsp 实文；全数 dojo.connect 活键，tdbd_cont.js:14-20）

| # | 键名 | 控件 id（JSP 行） | 绑定 handler | 通道 | 写表.字段（列级） | 死活 |
|---|---|---|---|---|---|---|
| 1 | 查询 | btn_query_1（:116） | doQuery（:14） | GET REQ-tdbd_cont-tb91Store-Q（:495 实挂） | 只读 V_TC90_TB91（硬条件 atb911 in(20,21,23,25,26,27) order by atc900 :493-501） | ✅ |
| 2 | 清空条件 | btn_reset（:117） | doReset（:15） | 客户端清表单 | — | ✅ |
| 3 | 撤销合同终止 | jsid_cancle（:163） | doCancle（:19） | proc PKG_RCPQ.PRC_撤销合同终止(atc900)（reader_corpus.txt:53732-53771）＋REQ-4b4e4848 行更新（:434-436） | TC90：ATB90R='3'＋置空 17 字段（AAA202/204,AAA502/504,AAA602/604,ATC90I/K/L/N,BAE 六件,ATC90AV），不动 AAE100；TB91 留置 ATB912='4' | ✅ |
| 4 | 批量审核通过 | jsid_pl（:164） | doPass（:17） | 员工桶 PRC_COMFIRM_SH(atb910串,"3",盖章五参)（:234-240）＋终止桶 PRC_员工终止审核_批量（:253-259），23/27 分流（:216-218） | TC90.ATB90R/TC90_LIST/AC01/TB92→TB90/TC9W,U,E,T 六支/尾链 TB91 六件盖章（csh_main.txt:578-586） | ✅ |
| 5 | 单笔审核 | btn_leader（:165） | doLeader（:16） | **活路由=doLeader（:527-720）**，见②.3 | 见②.3 分支表 | ✅ |
| 6 | 批量审核不通过 | jsid_pl_cancel（:166） | doNoPass（:18） | proc PKG_人才派遣.PRC_员工批量审核不通过(atb910串,aae011,aac003_1)（:330-363） | TB91 打回族 | ✅（新侧已接线：audit.js:521→batchNoPass:196-209，桥单120 T2——**③ 勘正**，见 M5） |
| 7 | 错误数据删除 | jsid_del（:167） | doDel（:20） | proc PKG_人才派遣.PRC_删除员工(atc900)（:364-392；length=1 赋值病怪癖） | 物理删（旧怪癖忠实候选） | ✅（新侧已接线：audit.js:525→delError:215-225，桥单120 T3——**③ 勘正**，见 M6） |

js 死码（有函数无触发面，实文证据）：doExpbz/doExpbz2（:54-76，specialExport2 十五列江南/江南-1；
**JSP 零按键＋dojo.connect 零绑定**＝死码，较 02册 §11-8「文档缺漏」更准定性=无触发面）；
doFormatter（:40-44 整段注释）＋grid 双击绑 openPage（:26/:28 均注释）。

### ②.2 弹窗族 12（嵌套第 1 层；每键 JSP 实文行锚）

| 弹窗（I号行） | 键（id=标签, JSP 行） | 通道（弹窗 js 实文） | 路由来源 | 死活 |
|---|---|---|---|---|
| xinqsh（I007.1） | btn_save=保存(:926 家族位)；btn_close=关闭 | REQ-tdbd_dialog_xinqsh-save／tb91Store-Q／tc90Store-Q | doLeader '20' | ✅ |
| bgsh（I007.3） | btn_save/btn_close | **tc92Store_cb←REQ-1d7d5f25ee0e（:21，保存腿——后随 saveWithOther）**；**tc92Store_cb←REQ-4cc016388145（:45/:219，查询腿——后随 .query()）**〔179 验收(d38012f) 亲读勘正：本行两 REQ 角色旧述颠倒，178 追记作废；防复发=REQ 角色断言必附后随操作锚〕 | **doLeader '21'（:554）** | ✅（cbsh 在其 :555 被注释） |
| cbsh（I007.2） | btn_save/btn_close | REQ-b51805f78fbe（tc90Store 系） | 仅死副本 openPage '21'（:107）引用 | ⛔ 触发面死（活路由不达，见②.3 发现） |
| zzsh（I007.4） | btn_save/btn_close/btn_print=打印生活补助表 | REQ-tdbd_dialog_zzsh-tb91Store-Q／tc90Store-Q；proc PKG_RCPQ_FZ.PRC_CHANGE_…；**二级弹窗 mx（:23-24 活）／mxjs（:177-178 注释死）** | doLeader '23' | ✅ |
| ygdzsh（I007.5） | btn_save/btn_close | REQ-tdbd_dialog_ygdzsh-tb90Store-Q／tb91Store-Q／tc90Store-Q | doLeader '24' | ✅ |
| jbbgsh（I007.6） | btn_save/btn_close | REQ-f6dcdbe7e8d1／REQ-tdbd_dialog_jbbgsh-query／-save | doLeader '25' | ✅ |
| dzjsdy（I007.7） | jsid_save/jsid_close | REQ-3a8e273a00af | doLeader '26' | ✅ |
| renewall（I007.8） | btn_save/btn_close | REQ-tdbd_dialog_renewall-query／-save | **doLeader '22' atb91z==null 分支（:571-590，批量续签）** | ✅（02册 §3「无 22 分支」系死副本口径） |
| xuqsh（I007.9） | btn_save/btn_close | REQ-tdbd_dialog_xuqsh-tb91Store-Q／tc90Store-Q／tc90Store-Save | **doLeader '22' atb91z 非空分支（:591-609）** | ✅ |
| zhongzhi_sh（I007.10） | jsid_save/jsid_close/jsid_print=打印生活补助表 | REQ-a2095f1b762c；proc PKG_人才派遣.PRC_员工终止审核；PKG_RCPQ_FZ.PRC_CHANGE_…；**二级弹窗 mxjs（:92 活）** | **doLeader '27'（:698-705，当月门活 :699-703）**「员工清单后减少审核」 | ✅ |
| mx（I007.11） | jsid_close=关闭 | REQ-6fba876ae309 | zzsh.js :23-24 | ✅（二级） |
| mxjs（I007.12） | jsid_pass=全部审核通过；id_pass_no=审核不通过 | REQ-91c018ad83de；proc PKG_RCPQ_FZ.PRC_PASS_JS | zhongzhi_sh.js :92（活）；zzsh 路已注释（死） | ✅（经 I007.10 可达） |

### ②.3 活路由发现（本档考据核心产出，候裁决）

tdbd_cont.js 实文：**单笔审核活函数＝doLeader（:527，唯一定义；btn_leader:16 连接）**；02册 §3
所锚 openPage（:78-198）的调用面＝:26/:28（双击行绑，两行均注释）＋:41 doFormatter（整段注释）
→ **openPage 零活调用＝死副本**。活路由分支实文差异：

| atb911 | 活路由（doLeader 行锚） | 02册 §3 死副本口径 | 差异 |
|---|---|---|---|
| 20 | xinqsh（:534-551） | 同 | 一致 |
| **21** | **bgsh「员工变更审核」（:552-570；cbsh 在 :555 注释）** | cbsh（:107） | ~~弹窗错位候选~~ **已闭环(179)**：新侧 DLGS['21'] 已改接 bgsh（q=4cc01638 查询腿/save=1d7d5f25 保存腿） |
| **22** | atb91z 空→renewall 批量续签（:571-590）；非空→xuqsh（:591-609） | 「无 22 分支」 | **新侧 '22'→renewall 单值；xuqsh 分支缺** |
| **23** | zzsh，**当月门 :619-623 全注释＝门死**（:617 text 计算未用） | 当月门活（:114-122） | **门死活颠倒候选**（桥单 120 T5 新侧补门=给死门补活） |
| 24 | ygdzsh（:642-656） | 同 | 一致 |
| 25 | jbbgsh（:660-…） | 同 | 一致 |
| 26 | dzjsdy（:679-…） | 同 | 一致 |
| **27** | **zhongzhi_sh（:698-705），当月门活（:699-703 showMsg 逐字）** | 「无 27 分支」 | **'27' 单笔支新侧未设**（DLGS 回落 '23'） |

03册 R050 行已登记「openPage 当月门活／doLeader 门注释」双态并裁「统一开门面＋当月门」——
但当时未判定**哪份是活路由**（本档实文证据：活=doLeader）。'21' 弹窗错位连带：新侧 '21' 写
通道 REQ-b51805f7（cbsh 系）vs 活 bgsh 保存腿＝**写通道错挂候选**〔角色旧述「活 bgsh 保存腿
REQ-4cc01638」系转写颠倒，179 验收(d38012f) 勘正：实文保存腿=1d7d5f25(:21 后随
saveWithOther)/查询腿=4cc01638(:45/:219 后随 .query())，178 追记作废互换前提〕。以上四项（活路由锚定/21 错位/23 门死活/27 单笔支缺）**已裁决（回执 170 §九.3①-④准，
2026-12-07）**：实文为准，02册 §3 追记勘正已落地；新侧 DLGS['21']→doCbSh 与旧活路由 bgsh 写
通道分歧**已裁（174 验收二.5）→已落地(179+验收 d38012f)**：DLGS['21'] 改接 bgsh
（q=4cc01638/save=1d7d5f25），REQ 域对齐旧实文（网关 1d7d5f25 与 b51805f7 同落
tdbdCases.doCbSh=行为等价备案）。

### ②.4 分派器与既有列级账（转引）

COMFIRM_SH 17 支＋尾链 TB91 六件盖章＝02册 §6（csh_main.txt L4852-5444 行锚全在册）；批量
不通过/错误数据删除 proc＝02册 §5。本档不重复。

## ③ 新系统全链（按键级）〔2026-12-07 现文回源勘正版：原表多处系 071 波旧笔记陈旧锚（batchNoPass/delError/expbz/DLGS['27'] 桥单120 已接线实现），定因=成文未回源当时实文；防复发=177 ③.9 双向闭合判据。现锚以 HEAD audit.js 为准〕

| 键（audit.js 现锚） | 通道 | 服务→表 | 对旧 |
|---|---|---|---|
| 查询 load（:510→:149-160） | 同 REQ 同 store（:152-154）＋筛选 8 件（:490-505）＋硬条件 atb911 in(20,21,23,25,26,27) order by atc900＋分页 10 | QueryExecutor→V_TC90_TB91 | 通道一致/展示超集 |
| 批量审核通过 batchPass（:517→:168-190） | 分桶忠实：23/27→PRC_员工终止审核_批量（:182-186），余→/proc PRC_COMFIRM_SH（:179）＋双 confirm 文案（:174-175） | TdbfAuditCoreCases.kt 17 支+stampTb91 | 通路一致，**23/27 前端分流已补**（桥单120 T1——§11-2 缺陷口径被覆盖，勘正申报） |
| 批量审核不通过 batchNoPass（:521→:196-209） | /proc PRC_员工批量审核不通过（:201）三参 prm_atb910/aae011/msg←npReason(:570) | TB91.ATB912='4'+AAE013+经办五件 | 直映（桥单120 T2；旧 23/27 分流在旧键内注释禁用=含终止行也走本过程，忠实） |
| 错误数据删除 delError（:525→:215-225） | /proc PRC_删除员工（:221） | 六表清理 | 直映＋旧 length=1 赋值病→仅单选收口（有意差异登记 tip :524；桥单120 T3） |
| 报盘导出×2 expbz（:529/:533→:230-237） | GET /wb/audit-baopan-export（:236）15 列+硬条件 | 旧死码接活 | **⑤新有旧无**（旧 JSP 零按键＋connect 零绑定；桥单120 T4 接线=有意差异已登记 tip :528/:532） |
| 单笔审核 openDlg（:558/行双击 :537→:265-287） | 路由 :276 `DLGS[key]‖DLGS[row.atb911]‖DLGS["23"]`；DLGS ~~10 项~~ **9 项(179 摘 B)**（：20/21/22/23/24/25/26/27/X）；23/27 当月门 :270-275 | 各 Cases.kt | 支级见 ③.9 M11-M26 |
| 撤销终止 terminateCancle（:562→:245-262） | REQ-4b4e4848→doTerminateCancle（InteractionGatewayController.kt:403-407） | 17 字段+两门+TB91 留置（桥单121） | 一致 |
| 弹窗保存/关闭（:704-706/:708，saveDlg :288-324） | save.kind 分派 proc/doNew/doCbSh/doJbbg/doRenewAll/doJsdy/update | 各 Cases.kt | 关闭族合并见 M10 |

### ③.9 按键对应关系表（177 任务1；对应类型六类封闭枚举①直映②通路替换③合并/拆分④旧有新无⑤新有旧无⑥旧死新无；旧有新无行按 177 修订一三分判据 (a)修正波/(b)已裁差异备案/(c)死面结案 挂类）

| # | 功能 | 旧键（id＝标签 [旧·代码锚]） | 新键/入口 [新·代码锚] | 类型 | 判定（含挂账/备案引用） |
|---|---|---|---|---|---|
| M1 | 查询 | btn_query_1＝查询 [tdbd_cont.jsp:116；doQuery cont.js:14；REQ 实挂 :495-501] | 查询 [audit.js:510→load :149-160 同 REQ 同 store :152-154] | ①直映 | 同 REQ 同视图同硬条件；展示列超集（R019）；分页 10/页同旧 |
| M2 | 清空条件 | btn_reset [JSP:117；doReset :15] | 清空条件 [audit.js:513→clearF :161] | ①直映 | 客户端清表单等价 |
| M3 | 撤销合同终止 | jsid_cancle [JSP:163；doCancle :19；proc+REQ-4b4e4848 :434-436] | 撤销终止（行内） [audit.js:562→:245-262] | ①直映 | 门/文案/写面 verbatim（桥单121 重裁 e2e 28 断言，R023/R039）；入口形状 勾选→行内 括注 |
| M4 | 批量审核通过 | jsid_pl [JSP:164；doPass :17 :211-283 分桶] | 批量审核通过 [audit.js:517→batchPass :168-190] | ①直映 | 分桶 23/27 双 confirm 文案逐字（:174-175↔旧 :231/:272）；**02册 §11-2「前端分流缺失」已被桥单120 T1 覆盖——勘正申报，册文不动**（R020/R038） |
| M5 | 批量审核不通过 | jsid_pl_cancel [JSP:166；doNoPass :18 :325-363] | 批量审核不通过 [audit.js:521→:196-209] | ①直映 | 同 proc 同三参；**I007 旧③「disabled :344-347」陈旧锚勘正**（桥单120 T2 已接线） |
| M6 | 错误数据删除 | jsid_del [JSP:167；doDel :20 :375-409] | 错误数据删除 [audit.js:525→delError :215-225] | ①直映 | 同 proc；旧 length=1 赋值病→仅单选收口＝有意差异登记（tip :524，桥单120 T3） |
| M7 | 单笔审核（分派器） | btn_leader [JSP:165；doLeader :16 :527-720] | 单笔审核（行内＋行双击 :537） [audit.js:558→openDlg :265-287，路由 :276] | ①直映 | 分派器等价（17 支→10 DLGS 项+当月门）；支级 M11-M26 |
| M8 | 报盘导出(江南) | doExpbz [cont.js:53-64 **死码**：JSP 零按键＋connect 零绑定] | 报盘导出(江南) [audit.js:529→expbz :230-237] | ⑤新有旧无 | 旧死码接活＝有意差异已登记（桥单120 T4，tip :528）；R025 定性「文档缺漏」升「死码接活」 |
| M9 | 报盘导出(江南-1) | doExpbz2 [cont.js:65-76 **死码**（同上）] | 报盘导出(江南-1) [audit.js:533→expbz('jn1')] | ⑤新有旧无 | 同 M8 |
| M10 | 弹窗关闭（族共用） | btn_close/jsid_close ×11 [xinqsh/bgsh/cbsh/zzsh/ygdzsh/jbbgsh/dzjsdy(renewall/xuqsh 同族)/zhongzhi_sh/mx 各弹窗 JSP] | 关闭 [audit.js:708] | ③合并(11:1) | 逐成员复核：11 键均纯客户端关闭（setReturn+close），功能可达等价 ✓ |
| M11 | '20' 新签保存 | btn_save [tdbd_dialog_xinqsh；REQ-tdbd_dialog_xinqsh-save] | DLGS['20'].save [audit.js:83→saveDlg :297-301 doNew] | ①直映 | tc90+tb91 盖章整行（R013） |
| M12 | '21' 变更保存 | btn_save [tdbd_dialog_bgsh.js 保存腿 tc92Store_cb←**REQ-1d7d5f25ee0e** :21 后随 saveWithOther（角色旧述 4cc01638=颠倒，179 验收勘正）] | DLGS['21'].save [audit.js **REQ-1d7d5f25 doCbSh**——**已改接(179+验收 d38012f)**，q=REQ-4cc01638 查询腿] | ②通路替换·~~错挂~~**已闭环** | 旧活 '21' 支挂 bgsh 保存腿；新已对齐（REQ 域归实文；网关 1d7d5f25 与 b51805f7 同落 doCbSh=行为等价备案；174 二.5＋176 §三牵连面结） |
| M13 | cbsh 保存本体 | btn_save [tdbd_dialog_cbsh.js REQ-b51805f7；触发面死：仅 openPage '21' 死副本 :107 引用] | doCbSh 本体 [audit.js:302-306，网关同落 tdbdCases.doCbSh；前端不再直挂 b51805f7] | ⑥旧死新无→**恢复⑥态(179)** | 死面忠实不接；改接后 b51805f7 前端零直挂=⑥态恢复（doCbSh 服务端本体保留='21' 真通路） |
| M14 | '23' 终止保存 | btn_save [tdbd_dialog_zzsh.js；proc PKG_RCPQ_FZ.PRC_CHANGE_…＋REQ-tb91Store-Q/tc90Store-Q] | DLGS['23'].save [audit.js:92 kind proc→:293-296 PRC_员工终止审核_批量 单键] | ②通路替换 | 单件弹窗保存→批量过程单键（021 波等价口径）；当月门旧 :619-623 注释死→新统一开门面+当月门 :270-275＝**A28/R037 补强差异维持**（170 §九.3③） |
| M15 | 打印生活补助表（zzsh） | btn_print [tdbd_dialog_zzsh.js:6 connect doPrint；doPrint :237-251 Report-ResultAction.do reportId=2ce3db7c-77ba-4208-abec-08a3c4d37bc3] | 无 | ④旧有新无→**(a) 修正波候选** | 旧活键（zzsh 弹窗经 '23' 可达）；新侧无——依赖旧报表引擎（Report-ResultAction），候裁修正波（牵连二阶段报表引擎替代候选）；静态锚已齐＋运行时实证随 tdbd 弹窗级隔离月批（174 §二.7） |
| M16 | '24' 调转二级单位保存 | btn_save [tdbd_dialog_ygdzsh.js；REQ-tb90Store-Q/tb91Store-Q/tc90Store-Q＋tc90Store-Save] | DLGS['24'].save [audit.js:99 update→saveDlg :315-318] | ①直映 | update 通道整行（R015） |
| M17 | '25' 基本信息保存 | btn_save [tdbd_dialog_jbbgsh.js；REQ-f6dcdbe7e8d1] | DLGS['25'].save [audit.js:102 doJbbg→:307-310] | ①直映 | R016/R045 列级在册 |
| M18 | '26' 结算单元保存 | jsid_save [tdbd_dialog_dzjsdy.js；REQ-3a8e273a00af＋REQ-0ccf1c0a605441] | DLGS['26'].save [audit.js:105 doJsdy→:313-314] | ①直映 | atb930←row.atb900（R017/R035） |
| M19 | '22' 续签保存（atb91z 空·批量续签） | btn_save [tdbd_dialog_renewall.js；REQ-tdbd_dialog_renewall-query/-save；旧路由 doLeader :571-590] | DLGS['22'].save [audit.js:89 doRenewAll→:311-312] | ③拆分成员1·直映 | 旧 '22' 双分支空值侧直映（170 §九.3④） |
| M20 | '22' 续签保存（atb91z 非空·续签审核） | btn_save [tdbd_dialog_xuqsh.js；REQ-…-tb91Store-Q/tc90Store-Q/-Save；旧路由 doLeader :591-609] | DLGS['X'] [audit.js:106-108 **冗余不可达**：路由 :276 无 'X' 值域] | ④旧有新无→**(a) 修正波候选**→**已实施候验（321 批勘正摘池·回执 322）** | 旧活分支（'22' 非空行走 xuqsh）新侧无路由＝单笔续签审核不可达；候裁修正波（openDlg 需 atb91z 空判分支）；**〔321 批勘正〕史注两锚系立档时点陈旧面勿删史＝全链已在码（179 修正波 7ba80fc 落地·回执 179 已验收签收）**：DLGS['X'] 完整 config :129-132〔q 双腿 renew/temp＋save kind=doXuqsh〕＋openDlg 路由分支 :304-305〔rk==="22"&&!(row.atb91z==null)→"X"＝旧 doLeader :571-614 双分支复刻〕＋saveDlg :412-419〔payload{renew,temp,tb91=stamp91}〕＋弹窗模板 :909〔atb912 下拉＋aae013 备注〕＋服务端 doXuqsh TdbdStateMachineCases :482-523＋网关特征节 InteractionGatewayController :508-519〔缺 temp/tb91→-30001〕；勘A 实录 tee work/ddcp321/321_kanA.log；**净发现＝新旧同构数据域不可达**〔旧 tdbd doQuery :493 硬条件 in('20','21','23','25','26','27') 排除 '22'＋注释旧块 :489/:491 曾含 22＝历史收窄实锚·旧 tdbf :75 同形·新侧 load() :179 atb911__in 同构＝'22' 单笔双分支两页正常查询域均不可达·行为等价维持·UI 实达 xuqsh 窗经正常查询路径不可行〕 |
| M21 | '27' 清单后减少保存 | jsid_save [tdbd_dialog_zhongzhi_sh.js:6 close/:7 print；REQ-a2095f1b762c；proc PKG_人才派遣.PRC_员工终止审核；旧路由 doLeader :698-705 当月门活] | DLGS['27'] [audit.js:94-96 **在册**：q 同 REQ-a2095f1b762c＋proc 单键；当月门 :270-275] | ①直映 | **勘正：I007 旧②.3/③「DLGS 无 '27' 回落 '23'」不实**——DLGS['27'] 4e3773b（桥单120 T5，2026-12-04）即在，早于 I007 成文；170 §九.3④ 裁决对象（旧侧活路由）不受影响；单件→批量单键等价同 M14 |
| M22 | 打印生活补助表（zhongzhi_sh） | jsid_print [tdbd_dialog_zhongzhi_sh.js:7 connect doPrint；doPrint :130-144 同 reportId=2ce3db7c] | 无 | ④旧有新无→**(a) 修正波候选** | 同 M15（报表引擎依赖） |
| M23 | 明细查看（mx 二级） | mx 弹窗数据面 [tdbd_dialog_mx.js:7 ac10Store←REQ-6fba876ae3094f92bcac7efba29646fb；zzsh.js :23-24 活打开] | 无（新弹窗 descriptions 区 :683-687 系 tc90 字段摘要≠ac10 明细面） | ④旧有新无→**(a) 修正波候选** | 关闭成员已入 M10；明细数据面新侧无对应；候裁修正波；双证运行时随弹窗级批 |
| M24 | 明细全部审核通过 | jsid_pass [tdbd_dialog_mxjs.js:13 connect doPass；proName=PKG_RCPQ_FZ.PRC_PASS_JS :17/:41；ac10Store←REQ-91c018ad83de :8；zhongzhi_sh.js:92 活打开] | 无 | ④旧有新无→**(a) 修正波候选** | 明细级批量过件新侧无（PRC_PASS_JS 未移植）；候裁修正波（/proc 补注册＋弹窗面） |
| M25 | 明细审核不通过 | id_pass_no [tdbd_dialog_mxjs.js:14 connect doPassNo；同上] | 无 | ④旧有新无→**(a) 修正波候选** | 同 M24 |
| M26 | （仅新侧）DLGS['B'] bgsh 模板项 | —（无 'B' 键位） | ~~DLGS['B']~~ [audit.js **已摘除(179)**] | ⑤新有旧无→**已裁：摘除落地(179)** | ~~超集冗余＋错位候裁~~ **179 验收(d38012f)定谳：摘除结论不变；「互换错位」前提作废**（178 追记勘正）——实文角色=1d7d5f25 保存腿（bgsh.js:21 后随 saveWithOther）/4cc01638 查询腿（:45/:219 后随 .query()），末列旧述系转写未回源；**理由勘正=恒冗余不可达（键域 ATB911 无 'B'）＋语义归一（bgsh 归 '21'）** |

**表外非键件对拍**：条件件域 旧 form 条件件（审核类型/标志/结算单元/组别/身份证/姓名/职工号/户头）↔ 新筛选件 8（:490-505）＋审核不通过原因输入（:570↔旧 form_2 jsid_aac003_1 tdbd_cont.jsp:183）；网格/分页 旧 grid_1↔新 el-table＋wb-pager（:536-567）；旧双击绑 openPage（cont.js:26/:28 注释）＋doFormatter（:40-44 注释）系注释代码非键件不入表（新行双击 :537 活入口见 M7）。

## ④ 判定（完整句）〔每句回指 ③.9 表行；2026-12-07 勘正版〕

**查询腿一致（同 REQ 同视图，M1），展示域新侧超集；批量通过通路一致且 23/27 前端分流已补
（M4，桥单120 T1——02册 §11-2「分流缺失」缺陷口径被覆盖，勘正随回执申报，册文不动）；
批量不通过/错误数据删除＝直映已接线（M5/M6，桥单120 T2/T3——本档旧③ disabled 口径勘正）；
报盘导出×2＝旧死码接活＝⑤有意差异已登记（M8/M9，桥单120 T4）；单笔四支（20/24/25/26）通道
一致（M11/M16/M17/M18）；撤销终止＝一致（M3，桥单121 重裁）；'21'/'22'/'23'/'27' 四支活路由
发现**已裁决准（170 §九.3①-④，见②.3）**：'21'→bgsh 错位（M12，**修正波挂账：174 验收二.5 裁
改随旧行为 bgsh 通道，牵连面 176 §三，随下批回执实施申报不静默**）/'22' 双分支（M19 直映＋M20
(a) 候选→**〔321 批勘正〕M20 已实施候验摘池＝全链 179 修正波 7ba80fc 落地·回执 179 已验收签收·本批勘A 定谳（史文「(a) 候选」勿删史·勘A 实录 work/ddcp321/321_kanA.log）**）/'23' 当月门死（M14，A28/R037 补强差异维持）/'27' zhongzhi_sh（M21 直映——旧③「DLGS
回落 '23'」勘正为在册）；弹窗关闭族 11:1 合并等价（M10）；打印生活补助表×2/明细 mx/过件 mxjs×2
＝④(a) 修正波候选（M15/M22/M23/M24/M25，候裁申报不静默，报表引擎/明细面依赖已注；**179 验收
(d38012f) 裁：M23/M24/M25＋决策字段族余五 kind＋stamp91 缺口=180 批**）；DLGS['B']
冗余不可达＋语义归一（M26，**已裁摘除、179 落地**）。**

## ⑤ 测试数据

- 旧 RCPQ_TEST（172.16.0.60:1521/orcl ccrcpq/ccrc）；新 PG rainbow_rcpq（rcpq/rcpq_dev）。
- 隔离月 209911/209912；户头 aaa030='999001'；操作员 aae011='9999'。
- 查询腿：现网 TB91 待审行（v_tc90_tb91 atb912='2'，PG 实证 109 行：20×4/21×50/23×55）。
- 写腿夹具：TC90（atc900=2099 段）+TB91（atb911='21'，atb912='2'，atb91z=atc900，AAE011='9999'）；
  撤销终止夹具 ATC90P/PA/W 全 NULL+ATB90R='4'。varchar 绑 numeric 显式 ::numeric。

## ⑥ 人工可复测步骤

旧（8091，zhanghsh）→人才派遣管理→员工管理→员工信息审核：
1. 网格 6 值域（20/21/23/25/26/27）；SQL `SELECT atb911,count(*) FROM v_tc90_tb91 GROUP BY atb911`。
2. **'21' 行单笔：预期弹窗标题「员工变更审核」（bgsh，:556 title 实文）**——若实见 bgsh 则②.3
   活路由发现得到运行时旁证；保存后 SQL `SELECT atc92x… FROM tc92 WHERE …`＋TB91 盖章六件。
3. '23' 行当月终止日期单笔：**预期无拦截直接弹窗**（门死，:619-623 注释）——与 02册 口径相反，
   运行时复测=裁决关键证据。
4. '27' 行当月终止日期单笔：预期「当月减少的合同不能当月进行审核!」拦截（:703）。
5. '22' 行（atb91z 空/非空各一）：预期分别弹「员工批量续签审核」/「员工续签审核」。
6. 撤销合同终止：confirm 文案逐字+成功「撤销合同终止成功!」；SQL：TC90 17 字段 IS NULL、AAE100
   不变、TB91 留置 '4'。

新（8080→审核台→tdbd 页签）：同 6 步映射（2/3/4/5 步预期=②.3 候裁后按裁决口径回填；当前
新侧现状=cbsh 弹窗/当月门活/renewall 单值/'27' 回落 23）。

## ⑦ 覆盖映射（核销 R 号清单——168 备案 1「列全」口径）

- **直指 22 行（全列）**：R013（02:79 '20' doNew）、R014（02:80 '21' doCbSh——**活路由发现涉行，
   候裁后或改挂 bgsh 通道**）、R015（02:83 '24'）、R016（02:84 '25'）、R017（02:85 '26'）、
   R018（02:204 查询通道）、R019（02:205 展示域）、R020（02:206 批量分流）、R021（02:207 单笔
   路由）、R023（02:210 撤销终止）、R024（02:211 批量不通过）、R025（02:213 报盘导出——死码
   定性升级）、**R026（02:214 双归属 tdbd+tdad，两项⑦各列全）**、R032（03:27 '21'）、R033
   （03:28 '25' 九表广播）、R035（03:30 '26'）、R037（03:33 '23' 当月门——**裁决③准：门死（:613-623 注释），新侧当月门=补强差异维持（A28 口径）**；R037 门死随动已入册）、
   R038（03:34 批量 23/27）、R039（03:36 撤销 17 字段）、R045（03:175 doJbbg 列级）、R050
   （03:181 双态门——本档②.3 即其深化）、R051（03:182 zzsh 10 参）。
- 册级挂账行（R022 子页保存通道等）见 00-总表 附录 A。

## ⑧ 验收记录（留白）

- **指导单 169 任务 1a 完备判据自查**：主页面 JSP 按键 grep=7（:116/:117/:163-167）＝②.1 表
  7 行 ✓；弹窗族 JSP 按键 grep 合计=25（bgsh2/cbsh2/dzjsdy2/jbbgsh2/mx1/mxjs2/renewall2/
  xinqsh2/xuqsh2/ygdzsh2/zhongzhi_sh3/zzsh3）＝②.2 表 25 键 ✓；js 死码 3（doExpbz/doExpbz2/
  doFormatter）已列 ✓。键数闭合。
- **活路由发现四项已裁决准（回执 170 §九.3①-④，2026-12-07）**：①活路由锚=doLeader:527
  ②'21'→bgsh（b51805f7 死通道）③'23' 当月门死 ④'27' zhongzhi_sh 活＋'22' 双分支——02册 §3
  追记已落地；**'21' 分歧已裁改随 bgsh（174 验收二.5），修正波次挂账随 176 §三牵连面清单**。
- **指导单 173 补实走·tdbd 主页面已打（2026-12-07，jiaq@8091）**：`pages/td/b/d/tdbd_cont.jsp`
  直开渲染正常（审核信息查询条件表单+网格）；键活态＝9 alive／0 hidden（btn_leader 分派器入口/
  btn_query_1/btn_reset/jsid_cancle/jsid_del/jsid_pl/jsid_pl_cancel/两 QuickSearch 字段全可见），
  截图 `work/tdbd_live.png`。**本页无页签结构**（单面 grid），②表触发面列以本实走为准；弹窗级
  （btn_leader 17 支分派、各弹窗通道）逐键双侧实测需隔离月夹具写库，按 173 口径随下一批补打。
- 指导方抽检：（待填）
- **177 任务2 ③.9 双向闭合自查（2026-12-07）**：旧键全集＝主面 7（M1-M7）＋死码函数 2（M8/M9）
  ＋弹窗族 25（保存 10→M11/M12/M13/M14/M16/M17/M18/M19/M20/M21；关闭 11→M10；打印 2→M15/M22；
  mxjs 2→M24/M25）＝**34 键件逐键恰好一次 ✓**；新键全集＝主面键 9→M1-M9/M7＋DLGS ~~10 项~~ **9 项
  （179 摘 B 追记；20/21/22/23/24/25/26/27→M11/M12/M19/M14/M16/M17/M18/M21；X→M20；~~B→M26~~ B 已摘除
  随 M26 结案）＋弹窗保存键→各支行＋弹窗
  关闭→M10＝**逐键恰好一次 ✓**；④ 每句回指 M# ✓。
- **勘正三项申报（2026-12-07，定因＝③/②.1 括注取材 071 波旧笔记未回源当时实文——与 174 验收
  定因同族；防复发＝177 ③.9 双向闭合判据落地）**：①批量不通过已接线（M5）②错误数据删除已接线
  （M6）③报盘导出×2 接活＋DLGS['27'] 在册（M8/M9/M21）——桥单120 T1-T5（commit 4e3773b，
  2026-12-04）落地早于 I007 成文；170/174 裁决文字不受影响（裁决对象＝旧侧活路由实态）。
- **新增候裁五项（③.9 产出，随回执申报不静默）**：M15/M22 打印生活补助表×2（依赖旧报表引擎
  Report-ResultAction reportId=2ce3db7c，牵连二阶段报表引擎替代候选）、M20 '22' xuqsh 分支路由
  缺失（atb91z 空判）、M23 mx 明细面、M24/M25 mxjs 过件对（PRC_PASS_JS 未移植）——均 ④(a)
  修正波候选候裁；双证运行时随 tdbd 弹窗级隔离月批（174 §二.7）补。
- 指导方抽检：（待填）

## ⑨ 实施备案（321 批·2026-12-10）

- **M20 勘正摘池定谳**（回执 322·基线 069f820）：单 321 T1 前提「DLGS['X'] 冗余不可达
  audit.js:106-108·路由 :276 无 'X' 值域」系立档时点（170 批）陈旧面——**全链已在码**：
  git log -S 双锚（`rk = "X"` 与 `fun doXuqsh`）同指 7ba80fc（2026-12-07 179 修正波批），
  回执 179 已验收签收（read/20261207-179·e2e_bc179 23 断言三支＋守卫实证·「179 验收通过
  签收」原文在档）。按 I037 判例①（299/315/317/319 先例）＝勘正摘池**不入已实施**·本批
  零代码改动（除非 probe/ui 逮出缺陷）。
- **与单 321 预期差异如实申报候裁**：单面预期 (a) 159 恒/已实施 91→92＝实施摘池预期；
  本批实勘正摘池＝(a) 159→**158**（唯勘正动总数）/pending 68→67/**已实施 91 恒**/池④
  54→53（强 17→16）——池数与单面「强 16/池④ 53」恰合·归因不同如实记。
- **净发现族**：①新旧同构数据域不可达（旧 tdbd :493/旧 tdbf :75 grid 硬条件均排除 '22'，
  注释旧块曾含 22＝历史收窄实锚；新侧 load() :179 atb911__in 同构 T6 收敛）＝'22' 单笔
  双分支两页正常查询域均不可达·行为等价维持·UI 实达 xuqsh 窗经正常查询路径不可行·
  验收标准 2 的 ui 半边以 probe API 全链＋码锚＋域同构三证替代申报候裁。②'X' 决策必录门
  补强差异（新端 saveDlg :330-334 门 applies to '21'/'X'：请选择审核标志＋审核不通过必须
  录入审核意见 vs 旧 xuqsh.jsp 全文 required=0＋doChangeAae013 connect 注释死 xuqsh.js :7
  ＝179 批照 bgsh 锚 bundled 采信·xuqsh 特定忠实性本批如实申报）。③audit 留痕断言列名
  information_schema 实查（277 课·wb_audit_log 实列 id/aae036/aae011/action/target/
  detail/app_ip）。
- **本批自产物**：probe321 夹具行（2099 段 TC90 renew/temp＋TB91 '22'·9e7 显式键域·零
  序列消耗·S0 批始重入自清带定界谓词＋S9 终清＋SWEEP 全零盘档·audit 行留痕不清场＝317
  先例）·ui321 回归腿（tdbd 页加载/查询域 6 值/网格正常/'22' 域不可达如实录）。
- 指导方抽检：（待填）

## ⑩ 兑现（351 批·2026-12-11·波 D「tdbd 弹窗级批」＝采认四波批次序收尾波·回执 352）

- **M23 判死结案**（池④ 强件 1 行摘池＝42→41·强 5→4）：承 181 甄别批已验收判死「M23 mx 判死不接线」——kanA 三锚实文亲读（work/ddcp351/351_kanA_tdbd_src.log·铁律10）：①zzsh.js :16 `// dojo.connect(btn_detail,"onClick",doDetail);` connect 注释死＝UI 入口死；②tdbd_dialog_zzsh.jsp 378 行 grep btn_detail/doDetail 双零命中＝JSP 无按钮；③zzsh.js :60-72 tc9eStore_tc9t 查询段整段注释死→doDetail 取数源恒空 `if(!atc9e0) return` 静默＝取数链死。三锚互洽＝旧运行态不可达死支。**数据面通道活维持**＝REQ-6fba876a registry 在册（method:query）＋probe351 W4 实证查询可用（aac101=5∧atc9e0 夹具带 1 行可见）＝判死系 UI 入口死非数据面死。处置＝判死结案转已实施候验留册候翻案（299 判例形·四数恰合 (a)158 恒/pending 56→53/已实施 102→105）。**差因申报**：单 351「活打开」系 I007 立档时点判断未回源 JSP（触达面 connect+jsp 按钮双查缺席）＝定因文档缺漏/指导有误·防复发规程建议＝弹窗级单投前先 grep 触发面 connect＋JSP 按钮（候追认）。
- **M24/M25 已实施候验摘池**（池③ 2 行摘池＝5→3）：全链已在码（181 批回执 182 已验收＝audit.js :521-539 openMxjs/passJs＋:1358+ 弹窗模板）＝本批接线验证形（343 批先例形·产品面零改动）。**PRC_PASS_JS 陈旧面勘正**＝04-gap M24 行「**PRC_PASS_JS 未移植**」系立档陈旧——已移植＝TdFzCases.kt :385 TdFzPassJsProc 注册＋passJs :49-60（343 甄别裁定·回执 344）；旧实文锚 scripts/db/work/audit_PKG_RCPQ_FZ.sql :1878-1904（铁律10 亲读）。**id_pass_no 定谳**＝非独立过程＝同一 PRC_PASS_JS 不同参数（doPassNo :17-18 paraIn=[atc900,'4'] vs doPass :41-42 paraIn=[atc900,'3']；成功文案「基数调整审核不通过，请继续操作。」/「基数调整审核通过，请继续操作。」title=提示信息 verbatim）。**铁律8 AC10 二态判定＝无物理删结案**＝旧实文纯 UPDATE 无 DELETE（:1878-1904 亲读·UPDATE AC10 SET ATC9T4=... WHERE AAC101='2' AND ATC9T4='2' AND ATC900=PRM_ATC900）→零列改造零 DDL。
- **净发现① 同步族序列地板回落实弹双雷＋抬段**（seq_offset.sql 351 段·305 勘A 教义）：AB01_CHILD/AC10 均属全量自动发现同步族（OracleSyncJob.kt :99-103 Oracle∩PG 双方带主键共有表全量纳入实文＋wb_sync_log 夜间 FULL 到港史 12-01..12-10＝AB01_CHILD 615→620/AC10 21936→21949 三证）；行带 Oracle 原生 seq/id（max 3519/246274）而 PG 地板不动——(a) seq_ab01_child_seq=3458<3519＝**probe347 重放 13/21 FAIL 实爆**（W2 rebuild INSERT..SELECT nextval issued 3457+3458·3458 撞 12-10 到港同步行「吉林长白山森工白河林业有限公司」→pk_ab01_child 冲突·事务回滚烧号如实账）＝生产单位维护（AzCases :286 rebuild·真用户 zhanghsh/weihx 活跃面）同路径地雷；(b) seq_ac10_id=245966<246274（245967..246274 已占 63 行）＝BbfCalc.kt :100 nextval 保险盘首插即撞（255 seq_tc95 课族再现）。两序列抬 1e7 段后 probe347 复跑 21/21 ALL PASS（351_replay_probe347_rerun.log）。防复发规程建议＝六绿谱系 gate 增列同步族序列地板健康断言（last_value≥表 max）候裁。
- **T2/T3 双层实弹**：probe351 12/12（run2·scripts/ddcp351/probe351.py·ac10 带 [900035100,900035499] 与前七批互斥·夹具 FXA/B/C 显式 9e8 键零序列消耗·W4 mx 只读查询腿＋EQ-pre 待审视图＋W1 '3' 正支＋EQ1/EQ2/EQ3 等价三断＋W2 '4' 重置支＋W3 负支不存在键静默＋AU audit+3〔aae011=␀＝345 先例 probe 通道无 oper 上下文如实〕＋SEQS 业务 11 seq 全零+audit_seq delta==3 互恰＋S9 SWEEP 三带域零·work/ddcp351/351_probe_final.log）＋ui351 8/8（run3·scripts/ddcp351/ui351.py·tc90/tb91 带 [900035550,900035599] 与 probe 带互斥·U0 真点击「审核台」→子页签「员工信息审核」（run1 课＝audit 顶层是菜单组非 role=tab·?tab=audit 落子页签组）＋U1 姓名过滤 1 行→单笔审核→当月门放行（atc90i=2026-11-15 过去月）→'27' 弹窗开〔combobox=0＝'27' 模板 v-if 仅 21/X 无审核标志下拉〕＋U2 保存链 POST 恰 1×PRC_员工终止审核_批量（b912 空→else proc() 直落·audit.js :383/:366-373 实文锚）→「已保存」→弹窗关→tb91 atb912/bae011 双 NULL＝atb911='27' 被过程 WHERE atb911='23' 静默跳过零写＝旧同形忠实断言（TdrcAuditCases 源 L84）＋U3 mxjs 不达断言（到达链常态恒死＝CHANGE_BASE B6-2 no-op para 恒 NULL＝旧运行态同形）＋U12 零 pageerror＋S9 audit+1（aae011=jiaq UI 登录态）/seq 全零·work/ddcp351/351_ui_final.log）。三重放全绿＝probe347 21/21（抬段后 rerun）＋probe349 12/12＋probe345 16/16。
- **六绿谱系**＝seq_lineage351.sh 十二序列五 snap 包四 gate 全鲜（smoke_fee283 46/0＋e2e_business 24/24＋e2e_import_sys 113/113＋api_coverage 全 PASS＋frame 只进不退 PASS 零负·段级 deltas audit +8/+15/+62/+17＝gate 自耗与 345-349 frame 同形非本批面·probe/ui 段 seq 自录互恰＝probe351 audit+3/ui351 audit+1·351 段）＋**三证**＝产品面零改动→app50 沿用复核拍（PID 1321321＋jar mtime 23:40:38＋Started 23:40:46.579·work/ddcp351/351_runtime_three_proofs.log·343 先例形无 jar 变更）。
- **恒行**：本批自产物＝probe/ui 测试夹具行（ac10/tc90/tb91 显式 9e8 键域零序列消耗·S0 带定界重入自清＋S9 终清＋SWEEP 全零盘档·用毕即清·双带互斥）＋audit 行留痕不清场（probe+3/ui+1 如实累计）＋零真域写面（写面全经前端同款 /proc＋/interaction 通道＋ui 真点击）＋DDL 面＝零（铁律8 AC10 判定＝无物理删结案如实申报）＋RCPQ_TEST/旧库零 DDL＝边界铁线＋rainbowpq 仓零写＋零部署树写＋凭据零字面量（PGPASSWORD env 不入 git）＋文案 verbatim 零杜撰（六门文案 kanA 亲读实录）＋seq 烧号如实账（probe347 废跑烧 seq_ab01_aab001 90000025+seq_ab01_child_seq 3457/3458＝实爆回滚烧号·序列非事务性·S0 snap 吸收如实申报挂回执 352）＋SX 同步面如实（AB01_CHILD/AC10∈全量发现同步族＝347 册⑤「非同步族」口径勘正随记——该册⑤原文系 21 static specs 口径非全量发现口径·史文勿删史）＋probe351 run1 9/12 三处同根因（audit aae011 过滤误设→id 基线+action LIKE 改形·SEQS-ZERO 误把 audit_seq 算业务·S9 同步修）＝run2 复跑 12/12。
- **复测指引**：`python3 scripts/ddcp351/probe351.py`＋`python3 scripts/ddcp351/ui351.py`（自仓根·S0 双带重入自清可复跑）＋`python3 scripts/ddcp347/probe347.py`（抬段后 21/21）＋`bash scripts/ddcp351/seq_lineage351.sh`（tee work/ddcp351/351_seq_lineage.log）。

## ⑪ 实施备案（351 批·2026-12-11）

- 施工域＝I007-tdbd 三行（M23/M24/M25）摘池账面＋净发现① 抬段两序列＋T4 册面随动；产品代码零改动（git diff 产品面=仅 scripts/ddcp351 七件＋seq_offset.sql 351 段＋账面三 md·TdiwCases.kt 等产品文件零触碰＝181 批已在码验证形）。
- 单 351 预书四数＝(a)158 恒/pending 56→53/已实施 102→105/池④42→41 强4·池③5→3/五段和 6+1+3+41+2=53——实施后册面恰合（351_v3_checks＋351_final_count_check 机械断言背书）。
- ledger 链：.pre 期望＝47253833（==349 批 .post 精确等·开工亲算）＋.post(working) committed 后双等复核＋trajectory 双实拍 HEAD 四数锚。
