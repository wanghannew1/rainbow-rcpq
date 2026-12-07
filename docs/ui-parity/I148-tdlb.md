# I148 · 发票导入（旧 tdlb_cont ↔ 新 money 页发票块）

> 单166 批次 B1 · 八节模板（指导单169 按键级升版 v3＋指导单173 活界面实测＋174 验收双证立规）。
> 证据标记：[旧·代码]=rainbowpq 实文 file:line；[旧·文档]=rainbowpq 按键分析文档；[新·代码]=本仓实文。

## ① 项定位

| 项 | 值 |
|---|---|
| I号 | I148（worklist 9 行：R101/R102/R116/R117/R118/R121/R161/R174/R188） |
| 菜单路径（旧） | 人才派遣管理→资金管理→发票导入（派遣前台＋基础版v1.0 两角色菜单；〔派遣前台.md:1289-1312、基础版v1.0.md:4111〕） |
| 旧页面 | `pages/td/l/b/tdlb_cont.jsp`（112L，单面无页签：查询条件＋查询结果）＋`tdlb_cont.js`（105L）＋弹窗 1：`tdlb_dialog_imp.jsp/.js`（122/142L，发票信息导入，tab1/tab2 双网格） |
| 新页面 | `static/js/pages/money.js`（到账/发票页）发票块：表单导入流 invoiceRun(:214-231)＋TB99 最近读面(:396-407, /invoices)＋tb99_bp 引擎路（e2e_import_sys §12 保活） |
| 状态 | 已接（06册 域＋136/138 波；主读面/导入链/模板/引擎四路全通）——**删除腿新侧无＝②.3-① 候裁** |
| 风险层 | 结合部（直指 R 行 9） |
| 文档 | 本文件 |

## ② 旧系统全链（按键级全清单＋请求→过程→表.字段列级）

三证：①派遣前台.md:1289-1312（§发票导入，TB99 51 列全登记＋健康度「卷11 曾判死·卷34/53 复活·卷64
装载复测✓」）②`tb99Store*.ds.js`→`TB99`、`tb99_bpStore*.ds.js`→`TB99_BP`（rowSetName 实查）③
`tdlb_cont.js`/`tdlb_dialog_imp.js` 实连清单（下表，grep 闭合）。

### ②.1 主页面键全清单（JSP 8 键件；connect 6 全活）

| 区 | 键 id＝label [旧·代码 JSP:行] | connect [旧·代码] | 活/死 | 处理器→通道实文 |
|---|---|---|---|---|
| 条件 | jsid_aae036_b＝经办日期从(:15 区) | —（默认值 :7） | ✅ | doQuery 条件件 |
| 条件 | jsid_aae036_e＝至 | —（默认值 :8） | ✅ | doQuery 条件件 |
| 条件 | jsid_aaa030_bz＝险金户头 QuickSearch | :8-:9 | ✅ | doSelectAa03Bz/doClearAa03Bz（:11-:24） |
| 条件 | jsid_query＝查询 | :3 | ✅ | doQuery(:47)：form_1.validate→**isLeader() 分支**——leader `dstatus in ('0','1')` 全量／非 leader 追加 `and aae011='<当前用户>'`（:50-:54）→setOrder `atb990 asc`→setInteraction **REQ-ab43b6de6eb54e33a5e747a8be402497**→grid_1（tb99Store_1→TB99） |
| 条件 | btn_reset＝清空 | :4 | ✅ | resetForm(:26)：tb99Store reset＋addRow({})＋rebind＋默认日期＋QS 清空 |
| 结果 | grid_1（tb99Store_1→TB99 51 列） | — | ✅ | 读面（含删除族 作废八列 AAE111-136/开票族 AAE211-236/核销族 AAE311-336） |
| 结果 | btn_del＝删除 | :6 | ✅ | doDel(:87)：confirm「请确认是否删除此发票信息?」→逐行 `select count(*) from TB99 WHERE dstatus='1' and atb990=`（getCountByHql）→>0 拦「被选中的发票信息有的已开具发票，无法批量删除!」→否则 `setItemValue("dstatus","-1")`（**逻辑删除**）→setInteraction **REQ-38a9f80eaf5c4ebfa8cedaec7fb239c5** save→「保存成功!」→doQuery |
| 结果 | jsid_import＝发票导入 | :5 | ✅ | doImport(:70)：form_1.validate→DialogUtil.showDialog tdlb_dialog_imp.jsp（「发票信息导入」550×1200）→onComplete doQuery |

**无 hide/removeChild/注释 connect——主面全键活零隐藏**（173 活探针佐证，⑧）。

### ②.2 弹窗族 1（tdlb_dialog_imp，嵌套第 1 层）

| 键 [旧·代码] | 通道实文 |
|---|---|
| jsid_import＝导入(:8 connect) | form_1.validate（险金户头 QS）→`lemis.imp.Import("tb99_bp",{aaa030,aaa031})`（:55-:58）→hasImport 取 `data.ce10[0]`=ace100→**PKG_派遣批量导入.PRC_发票导入校验**（:60-:66，参 [ace100]）→appCode=-1 弹 errMsg→doQuery(ace100,"check") |
| jsid_commit＝提交(:9) | **checkIsHave** `select count(*) from TB99_BP where ace10a='3' and ace100=<ace100>`（:34-38）→空拦「无可提交数据!」→**PKG_派遣批量导入.PRC_发票导入提交**（:39-47，参 [ace100, aae011]）→doQuery(ace100,"commit") |
| jsid_close＝关闭(:10) | setReturn(null)+close |
| id_down＝模板下载(:11) | doExp(:137)：specialExport1(hql="",xls,"发票导入模板",fields="",module="tb99_bp") |
| jsid_aaa030_bz QS(:12-:13) | doSelectAa03Bz/doClearAa03Bz（弹窗内同款） |

doQuery(ace100,flag) 双网格回显（:99-:134）：check→grid1 `ace10a='3'`（符合）/grid2 `ace10a='2'`（不符）；
commit→grid1 `ace10a='1'`（成功）/grid2 `ace10a in ('0','2')`（失败）——REQ-b46059ad950c46c984cb6b048f7e15ec
（tb99_bpStore_1/2→TB99_BP）。JSP：form_1＋tab1(grid_1)＋tab2(grid_2)＋4 键（grep 闭合）。

### ②.3 按键级发现

- **①（新侧缺口候选·重，候裁不自裁）**：旧主面 **btn_del 删除腿**（已开票门＋dstatus='-1' 逻辑删＋
  REQ-38a9f80e…）——新侧 money.js 发票块**无删除键**（grep 删除 仅到账/取消确认块命中，发票块零）；
  TB99 写面仅导入链。是否补、或按「旧面可达而新侧未供」立缺口，候裁。
- **②（已备案通路替换，非新增）**：isLeader 全量腿——旧非 leader 查询 `aae011=当前用户`、leader 全量；
  新 /invoices 收敛 `aae011=会话经办人`（money.js:111-114，桥单136 T4/138 T1 备案）＝恒非 leader
  视角。已备案通路替换，不另立发现；leader 全量视角缺失随①删除腿候裁一并提示。

## ③ 新系统全链（UI→请求→服务→表.字段列级）

| 节点 | 通道 [新·代码] | 服务→表.字段 | 与旧对拍 |
|---|---|---|---|
| 发票导入（表单路） | money.js invoiceRun(:214-231)：`POST /wb/invoice-batch` {invTitle,abp004} → `PRC_发票导入校验`(:219) → `GET /wb/batch/{ace}`(:220) → ace10a='2' 存在则**自动不提交**(:221-224) → `PRC_发票导入提交`(:225-227, {ace100,aae011}) | TB99_BP→TB99（proc 同名同参；TdbpImportCases.kt 注册） | **一致（通路替换：弹窗双网格手动两段→表单路一键链；校验拒自动门 vs checkIsHave 门=R116 门点形状差异）** |
| 发票导入（引擎路） | /import/sys tb99_bp 13 列（mapping data_form 0..12） | 引擎层 tb99_bp→PRC 校验/提交 | **一致（R161 双通道；e2e §12 实弹 98/98，单138 发现9 idSeq 补 seq_tb99_id 后通）** |
| 模板 | mapping 元数据反向生成（import-template-parity 台账） | — | 一致（R117：列头文案差异无害口径） |
| TB99 读面 | `GET /wb/invoices?aae011=<会话经办人>`（money.js:114）→最近 50 | TB99 | 形状差异（R118 单网格＋标签 vs 旧双网格；主面 51 列查询条件 vs 最近 50 简读——**已备案通路替换 136/138**） |
| 透传 | {aaa030,aaa031} 直传 | — | 一致（R174） |
| **删除腿** | **无** | — | **②.3-① 候裁：缺口候选** |
| 批次读面 | R188 双归属（tdlb+tdcay），本项与 I092 各列全 | — | 一致（双通道保活） |

## ④ 判定（完整句）

**发票导入链（校验/提交 proc 同名同参＋tb99_bp 映射）＝一致（通路替换：旧弹窗手动两段↔新表单路
一键链＋引擎路双通道保活，R101/R102/R121/R161/R174）；模板＝一致（R117 台账口径）；批次回显＝
形状差异一致（R118）；TB99 读面＝已备案通路替换（136/138，aae011 收敛=恒非 leader 视角，isLeader
全量腿随删除腿一并提示）；删除腿＝②.3-① 新侧无对应，**缺口候选候裁（不自裁）**；R188 双归属
已与 I092 各列全。**

## ⑤ 测试数据

- 隔离月 209911/209912＋户头 999001＋操作员 9999（铁律）；tb99_bp 13 列模板（sys_import_mapping
  反向生成）；e2e_import_sys §12（98/98×2）＋e2e_business step9 发票导入路（R121）可复跑。
- 删除腿候裁后若补：TB99 放 dstatus='1'（已开票）与 '0' 各一行→删勾选应拦前者放后者（dstatus='-1'）。

## ⑥ 人工可复测步骤（实测账号台账：jiaq＝派遣前台复合号，175 交付.md；结构性结论非角色裁剪）

旧（8091）：
1. 资金管理→发票导入：查询（REQ-ab43b6de）→网格 atb990 asc；非 leader（jiaq 无 leader 位）应只见
   本人 aae011 行。〔173 实走 2026-12-07：查询实击 REQ 真发，jiaq 名下共0条记录——通道通✓〕
2. 发票导入→弹窗：选 Excel→导入（校验 proc）→tab1/tab2 按 ace10a 分格→提交（checkIsHave 门）。
3. 勾已开票行（dstatus='1'）→删除：预期「…已开具发票，无法批量删除!」；未开票行删除→dstatus='-1'。
新（8080 /?tab=money）：
1. 发票块：抬头+金额→一键导入（校验拒自动门/通过即提交）→最近发票表刷新。〔实走：发票块＋读面渲染✓〕
2. 引擎路：e2e §12 复跑（tb99_bp 上传→校验→提交）。

## ⑦ 覆盖映射（核销 R 号清单——9 行全列，册文判定已齐，本项汇编核销）

| R号 | 册:行 | 判定（册文原判） |
|---|---|---|
| R101 | 06:28 | 一致（PRC_发票导入校验 同名 proc） |
| R102 | 06:29 | 一致（PRC_发票导入提交 同名 proc） |
| R116 | 06:123 | 一致（门点形状差异：checkIsHave vs /batch 实数短路） |
| R117 | 06:124 | 一致（模板 specialExport1 13 列 vs mapping 反向生成；文案级待实件=发现9 台账口径） |
| R118 | 06:125 | 一致（展示形状差异：双网格 vs 单网格＋标签） |
| R121 | 06:133 | 一致（导入路；e2e step9 实弹；写面无实弹已由 e2e §12 补保活） |
| R161 | 08:59 | 一致（tb99_bp 引擎路 e2e §12 另保活，双通道） |
| R174 | 08:223 | 一致（透传 {aaa030,aaa031} 直传） |
| R188 | 08:363 | 一致（双归属 tdlb+tdcay，本项与 I092 各列全） |

## ⑧ 验收记录（留白）＋完备判据自查

- **173 活界面实测（2026-12-07，账号台账：jiaq＝派遣前台，单175 交付.md；无页签结构故无页签断言）**：
  主面 7 id 全活／0 hidden（jsid_aae036_b/aae036_e/aaa030_bz/jsid_query/btn_reset/btn_del/jsid_import，
  `work/tdlb_live.png`＋`tdlb_live_probe.json`）；**查询实击**＝REQ 真发、网格「共0条记录」（通道通，
  `work/tdlb_live_click.json`）；导入门实击＝mask 时序未采数（弹窗级留隔离月批，与非阻断声明同批）。
  新侧 `work/money_new_live.png`：发票块＋读面渲染✓。
- 裁决挂账：②.3-① 删除腿缺口候选（候裁）；②.3-② 已备案通路替换不另立。
- **完备判据（指导单169/173：②键数=旧实文 grep 键数＋活/死双证）**：主面 JSP 键件 grep=8（含 grid_1）
  ↔ ②.1 表 8 行 ✓；connect 实文 6 全活、hide/removeChild/注释 connect grep=0 ↔ 活死列＋「全键活」
  判定 ✓（**静态锚＋运行时探针双证**，174 验收§四立规）；弹窗键 grep=4＋QS 2 事件＋双 grid ↔ ②.2
  ✓；proc 两路同名同参已列（②.2）✓；R 行 9 全列（⑦）✓。**键级闭合＋运行时一证齐。**
