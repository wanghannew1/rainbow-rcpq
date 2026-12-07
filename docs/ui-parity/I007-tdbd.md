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
| 6 | 批量审核不通过 | jsid_pl_cancel（:166） | doNoPass（:18） | proc PKG_人才派遣.PRC_员工批量审核不通过(atb910串,aae011,aac003_1)（:330-363） | TB91 打回族 | ✅（新侧 disabled：audit.js:344-347） |
| 7 | 错误数据删除 | jsid_del（:167） | doDel（:20） | proc PKG_人才派遣.PRC_删除员工(atc900)（:364-392；length=1 赋值病怪癖） | 物理删（旧怪癖忠实候选） | ✅（新侧 disabled：:348-351） |

js 死码（有函数无触发面，实文证据）：doExpbz/doExpbz2（:54-76，specialExport2 十五列江南/江南-1；
**JSP 零按键＋dojo.connect 零绑定**＝死码，较 02册 §11-8「文档缺漏」更准定性=无触发面）；
doFormatter（:40-44 整段注释）＋grid 双击绑 openPage（:26/:28 均注释）。

### ②.2 弹窗族 12（嵌套第 1 层；每键 JSP 实文行锚）

| 弹窗（I号行） | 键（id=标签, JSP 行） | 通道（弹窗 js 实文） | 路由来源 | 死活 |
|---|---|---|---|---|
| xinqsh（I007.1） | btn_save=保存(:926 家族位)；btn_close=关闭 | REQ-tdbd_dialog_xinqsh-save／tb91Store-Q／tc90Store-Q | doLeader '20' | ✅ |
| bgsh（I007.3） | btn_save/btn_close | **tb91Store←REQ-1d7d5f25ee0e（:21）**；**tc92Store_cb←REQ-4cc016388145（:45/:219，保存腿）** | **doLeader '21'（:554）** | ✅（cbsh 在其 :555 被注释） |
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
| **21** | **bgsh「员工变更审核」（:552-570；cbsh 在 :555 注释）** | cbsh（:107） | **弹窗错位候选：新侧 DLGS['21']→cbsh** |
| **22** | atb91z 空→renewall 批量续签（:571-590）；非空→xuqsh（:591-609） | 「无 22 分支」 | **新侧 '22'→renewall 单值；xuqsh 分支缺** |
| **23** | zzsh，**当月门 :619-623 全注释＝门死**（:617 text 计算未用） | 当月门活（:114-122） | **门死活颠倒候选**（桥单 120 T5 新侧补门=给死门补活） |
| 24 | ygdzsh（:642-656） | 同 | 一致 |
| 25 | jbbgsh（:660-…） | 同 | 一致 |
| 26 | dzjsdy（:679-…） | 同 | 一致 |
| **27** | **zhongzhi_sh（:698-705），当月门活（:699-703 showMsg 逐字）** | 「无 27 分支」 | **'27' 单笔支新侧未设**（DLGS 回落 '23'） |

03册 R050 行已登记「openPage 当月门活／doLeader 门注释」双态并裁「统一开门面＋当月门」——
但当时未判定**哪份是活路由**（本档实文证据：活=doLeader）。'21' 弹窗错位连带：新侧 '21' 写
通道 REQ-b51805f7（cbsh 系）vs 活 bgsh 保存腿 REQ-4cc01638（tc92Store_cb 系）＝**写通道错挂
候选**。以上四项（活路由锚定/21 错位/23 门死活/27 单笔支缺）**已裁决（回执 170 §九.3①-④准，
2026-12-07）**：实文为准，02册 §3 追记勘正已落地；新侧 DLGS['21']→doCbSh 与旧活路由 bgsh 写
通道分歧另列候裁（随回执 172 §六申报）。

### ②.4 分派器与既有列级账（转引）

COMFIRM_SH 17 支＋尾链 TB91 六件盖章＝02册 §6（csh_main.txt L4852-5444 行锚全在册）；批量
不通过/错误数据删除 proc＝02册 §5。本档不重复。

## ③ 新系统全链（按键级）

| 键（audit.js 锚） | 通道 | 服务→表 | 对旧 |
|---|---|---|---|
| 查询 load（:88-98） | 同 REQ 同 store＋筛选 8 件＋分页 10 | QueryExecutor→V_TC90_TB91 | 通道一致/展示超集 |
| 批量审核通过 batchPass（:101-113） | /proc/PRC_COMFIRM_SH（:109） | TdbfAuditCoreCases.kt :90 when 17 支+stampTb91 | 通路一致/前端分流缺失（§11-2） |
| 单笔 DLGS 9 项（:29-57，路由 :131 `DLGS[key]‖DLGS[row.atb911]‖DLGS["23"]`） | 20 doNew :152-156／21 doCbSh :157-161（**裁决②准：旧活语义=bgsh 通道；裁决②准：旧活语义=bgsh 通道；**新侧分歧已裁（174 验收二.5）：改随旧行为 bgsh，修正波次挂账**）／22 doRenewAll :166-167／23 proc 员工终止审核_批量 单键 :148-151／24 update :170-173／25 doJbbg :162-165／26 doJsdy :168-169／X xuqsh／B bgsh（模板单参不可达） | 各 Cases.kt | 见②.3 |
| 撤销终止 terminateCancle | REQ-4b4e4848→doTerminateCancle（InteractionGatewayController.kt:403-407） | 17 字段+两门+TB91 留置（桥单 121 重裁，e2e_bc121 28 断言） | 一致 |
| 批量审核不通过（:344-347） | disabled＋tip（tip 文案与实文相悖勘正候选 §11-6） | proc 未移植 | 缺口忠实 |
| 错误数据删除（:348-351） | disabled | proc 未移植 | 缺口忠实 |
| 报盘导出×2 | 无键 | — | **旧=死码**（本档②.1 实文），新侧无键＝忠实，§11-8 定性可由「文档缺漏」升「死码不接」 |
| '27'/'22'分支 | DLGS 无 '27' 键（回落 '23' proc 批量单键）；xuqsh=X 冗余不可达 | — | 候裁 |

## ④ 判定（完整句）

**查询腿一致（同 REQ 同视图），展示域新侧超集；批量通过通路一致但前端 23/27 分流缺失
（§11-2 最重提请在案）；单笔四支（20/24/25/26）通道一致；'21'/'22'/'23'/'27' 四支活路由发现**已裁决准（170 §九.3）**：
21→bgsh 错位/22 双分支/23 当月门死（:613-623 注释实文）/27 zhongzhi_sh 单笔支——02册 §3 追记已落
地。**'21' 新侧接线分歧已裁（回执 174 验收二.5）：DLGS['21'] 改随旧行为 bgsh 通道（REQ-4cc01638
保存腿），列入修正波次随下批回执申报实施，牵连面大先备案挂账（牵连面清单随回执 176 §三），不得
静默**；撤销
终止＝一致（桥单 121 重裁）；批量不通过/错误数据删除＝旧活新缺（忠实缺口）；报盘导出×2＝
旧死码（实文本档②.1）新无键＝忠实。**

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
