# I007 · 员工信息审核（旧 tdbd_cont ↔ 新 audit·tdbd 页签）

> 单166 批次 B1 · 八节模板。证据标记：[旧·代码]=旧 JSP/JS/PL/SQL file:line；[旧·文档]=rainbowpq
> docs 登记；[新·代码]=本仓 Kotlin/JS file:line；[册]=docs/flow-spec 已验收册文。本项 ②③ 节
> 主锚＝02册（已验收勘误闭环，回执 119/122）与 03册（回执 128）——本册不重复展开其证，只按项
> 重组＋列级字段清单；锚点抽验见 ⑦。

## ① 项定位

| 项 | 值 |
|---|---|
| I号 | I007 |
| 菜单路径（旧） | 人才派遣管理→员工管理→员工信息审核 |
| 旧页面 | `pages/td/b/d/tdbd_cont.jsp`＋`tdbd_cont.js`（rowSet=tb91Store）＋8 子页弹窗（xinqsh/cbsh/zzsh/ygdzsh/jbbgsh/dzjsdy…） |
| 新页面 | `static/js/pages/audit.js` 页签 tdbd（审核台·员工信息审核）＋DLGS 9 项弹窗配置 |
| 状态 | 已接（audit.js:1 码注；09册 §0 行 1） |
| 风险层 | 结合部（直指 R 行 22，本项=本批最大核销件） |
| 文档 | 本文件 |

## ② 旧系统全链（UI→请求→网关/过程→表.字段列级）

主网格与查询腿：`tdbd_cont.js:493-501` doQuery＝硬条件 `atb911 in ('20','21','23','25','26','27')
order by atc900` 挂 `v_tc90_tb91Store_L`，setInteraction `REQ-tdbd_cont-tb91Store-Q`（:495）
→ 网关 GET /interaction → QueryExecutor → 视图 **V_TC90_TB91**（60 列分段 UNION ALL，首段
`atb911 IN ('20','23','27') AND atb91z=tc90.atc900`）[02册 §1，锚 tdbd_cont.js:493-495]。

按键→通道→写表列级总表（[旧·代码] tdbd_cont.js；[旧·文档] 审批.md 子页路由）：

| 按键 | 请求/过程 | 写表.字段（列级） |
|---|---|---|
| 查询 | REQ-tdbd_cont-tb91Store-Q（GET） | 只读 V_TC90_TB91 |
| 批量审核通过 doPass（:211-283） | 员工桶 `PKG_RCPQ.PRC_COMFIRM_SH(atb910串,"3",aae011,017,019,020,022)`（:234-240）；终止桶 `PKG_人才派遣.PRC_员工终止审核_批量(atb910_1串,aae011)`（:253-259） | TC90.ATB90R='3'+跨年 TC08 门；TC90_LIST；AC01 回链；TB92→TB90；TC9W/TC9U/TC9E/TC9T 六支 PRC_YDSH；尾链 **TB91.SET ATB912='3',AAE013=NULL,BAE011/017/019/020/022=PRM_*,BAE036=SYSDATE WHERE ATB910=…**（csh_main.txt:578-586） |
| 单笔审核 openPage（:85-198） | 20→xinqsh / 21→cbsh / 23→zzsh（当月门 :114-122 `当月减少的合同不能当月进行审核!`）/ 24→ygdzsh / 25→jbbgsh / 26→dzjsdy | 见下分通道 |
| ├ 20 xinqsh 保存 | REQ-tdbd_dialog_xinqsh-save→doNew | AC01+TC90_BG |
| ├ 21 cbsh 保存 | REQ-b51805f7…→doCbSh（X/B 双配置同码） | TC8G+TC9E |
| ├ 23 zzsh 保存 | proc PRC_员工终止审核（单件 10 参；AA97 补退块全注释 tdbd_dialog_zzsh.js:101-214/:143-211） | TC90 终止字段+TB91 |
| ├ 24 ygdzsh 保存 | update（tc90Store-Save） | TC90.ATB90R='3'+AAE100='1'+TB91.ATB912='3' |
| ├ 25 jbbgsh 保存 | REQ-f6dcdbe7…→doJbbg | **九表广播**：AC01/TC90/TC90_LIST 各 3 列＋TC9W/TC9U/TC9E/TC9T/TC9V/TC93 各 1 列（tdbdService.java doJbbg，[03册 :175]） |
| ├ 26 dzjsdy 保存 | REQ-0ccf1c0a…→doJsdy | TC90+TC90_LIST（atb930=TB91.ATB900 前置主键） |
| 撤销合同终止 doCancle（:391-448） | 仅 atb911∈{23,27}（:395）→ proc `PKG_RCPQ.PRC_撤销合同终止(atc900)`（reader_corpus.txt:53732-53771）→ REQ-4b4e4848 行更新 | TC90：ATB90R='3'＋置空 AAA202/AAA204/AAA502/AAA504/AAA602/AAA604/ATC90I/ATC90K/ATC90L/ATC90N+BAE 六件+ATC90AV 共 **17 字段**，不动 AAE100；两门：缺合同 -1／ATC90P/PA/W='1' 停保 -1（文案逐字）；TB91 留置 ATB912='4' |
| 批量审核不通过 doNoPass（:330-363） | proc `PKG_人才派遣.PRC_员工批量审核不通过(atb910串,aae011,aac003_1)` | TB91 打回族（**新侧未移植**） |
| 错误数据删除 doDel（:364-392） | proc `PKG_人才派遣.PRC_删除员工(atc900)` | 物理删（旧 `length=1` 赋值病判空失效＝怪癖忠实候选）（**新侧未移植**） |
| 报盘批量参保导出 doExpbz/doExpbz2（:53-81） | specialExport2 十五列×2 | 只读导出，条件 `atb911='20' and atc90g='1' and aaa030='1'|'2'`（**审批.md 未登记，新侧无键**） |

分派器（后端，055/059 已验收）：COMFIRM_SH 17 支＝11→:81/12→:86/13→:99/14→:126（源 bug
忠实：WHERE ATB910=ATB91Z）/20→:131/21→:186/22→:369/24→:390/25→:399/26→:444/31→:477/
32→:491/52→:505/35→:519/41→:534/42→:548/51→:562（TFSH 恒 ORA-01403 面 -1 忠实）＋
'23'/'27' 不走分派器（doPass 分流实文 :216-218）[02册 §6，锚 csh_main.txt L4852-5444]。

## ③ 新系统全链（UI→请求→服务→表.字段列级）

页面：`audit.js:88-98` load()＝同 REQ（REQ-tdbd_cont-tb91Store-Q）同 store（v_tc90_tb91Store_L）
＋表单筛选 8 件（atb911/atb912/结算单元/组别/身份证/姓名/职工号/险金户头，:61）＋QueryExecutor
分页 10 行/页；区间参数等值通道不生效 tip（:333-336）。

| 按键 | 通道 [新·代码] | 服务/过程→表.字段 |
|---|---|---|
| 批量审核通过 batchPass（:101-113） | `/proc/PRC_COMFIRM_SH`（:109）全选合并一桶 | `TdbfAuditCoreCases.kt` :40 注册/:53 handle/:71 comfirmSh/:90 when(atb911) 17 支（11→:91…51→:295）/:359 stampTb91 尾链盖章＝TB91 六件同旧 |
| 单笔路由（:131） | `DLGS[key]‖DLGS[row.atb911]‖DLGS["23"]`；DLGS 9 项配置 :29-57 | 20→doNew(:152-156)/21→doCbSh(:157-161)/22→doRenewAll(:166-167)/23→proc 员工终止审核_批量 单键(:148-151，信封异形裸 post)/24→update+atb90r='3'+aae100='1'+atb912='3'(:170-173)/25→doJbbg(:162-165)/26→doJsdy(:168-169) |
| 撤销终止 terminateCancle | interaction REQ-4b4e4848 → 网关 doTerminateCancle（InteractionGatewayController.kt:403-407）→ TdbdStateMachineCases.doTerminateCancle：过程面（17 字段置空+两门旧文案 {error,code:-1}）+保存面（TB91 留置 atb912='4'） | 桥单 121 T1 重裁后＝旧两步层叠合一通道；e2e_bc121 28 断言（17 字段逐项/5 多字段不写/门拒零写/tc93_tf 零删/TB91 留置）双跑绿 |
| 批量审核不通过（:344-347） | disabled＋tip「旧端亦无批量不通过独立接口」 | **tip 与实文相悖**（[旧·代码] :330-363 有 proc）→ §11-6 勘正候选 |
| 错误数据删除（:348-351） | disabled＋tip | proc 未移植（§11-7） |
| 报盘导出×2 | 无键无 tip | §11-8（文档缺漏型缺口） |

## ④ 判定（完整句）

**查询腿一致（同 REQ 同视图同分页），展示域新侧超集（旧硬条件 6 值 vs 新无强制域）；批量通过
通路一致但前端分流缺失（23/27 行并入员工桶→终止业务落账不发生，=02册 §11-2 最重提请）；单笔
六支通道一致（'23' 单件↔批量单键=已登记有意差异；'22' 触发面超集=§11-3；当月门已补，桥单 120
T5）；撤销终止经桥单 121 重裁后判定一致（过程面 17 字段+两门+文案逐字，保存面 TB91 留置）；三键
旧有新缺（批量不通过/错误数据删除/报盘导出×2）为忠实缺口非差异。**

## ⑤ 测试数据

- 库：旧 RCPQ_TEST（Oracle 172.16.0.60:1521/orcl ccrcpq/ccrc）；新 PG `rainbow_rcpq`（rcpq/rcpq_dev）。
- 隔离月 **209911/209912**；户头 `aaa030='999001'`；操作员 `aae011='9999'`。
- 查询腿：现网同步数据即可——`SELECT count(*) FROM v_tc90_tb91 WHERE atb912='2'`（PG 实证 109 行，
  02册 §0：20×4/21×50/23×55）。
- 写腿夹具（须隔离，禁生产户头）：造 1 行 TC90（atc900 取 2099 段）+TB91（atb911='21'，atb912='2'，
  atb91z=atc900，AAE011='9999'）——tb91 列 bp 夹具课：varchar 值绑 numeric 目标列显式 ::numeric。
- 撤销终止夹具：TC90 行置 ATC90P/PA/W 全 NULL（避开停保门）+ATB90R='4'，TB91 对应行 atb911='23'。

## ⑥ 人工可复测步骤

旧（http://localhost:8091，zhanghsh 登录）：
1. 人才派遣管理→员工管理→员工信息审核：网格应只见员工族 6 值（20/21/23/25/26/27）——所见=网格
   「审核类型」列值域；SQL：`SELECT atb911,count(*) FROM v_tc90_tb91 GROUP BY atb911`（旧库同款视图）。
2. 勾 1 行「21」→单笔→cbsh 弹窗→保存：预期 alert「审核完成！」；SQL：`SELECT atb912,bae011,bae036
   FROM tb91 WHERE atb910=<行号>` → '3'/操作员/时间。
3. 勾含「23」行→批量通过：预期 confirm「所选信息包含终止审核，是否继续？」；SQL：TC90 对应行
   ATB90R/终止 17 字段被过程面写（批量分支生效）。
4. 「23」行→撤销合同终止：预期 confirm 文案逐字+成功「撤销合同终止成功!」；SQL：TC90 该行
   ATB90R='3' 且 AAA202 等 17 字段 IS NULL、AAE100 不变；TB91 该行 ATB912='4' 保留。

新（http://localhost:8080 → 审核台 audit 页 → tdbd 页签）：
1. 网格展示含 11/13/14 历史值（超集面，02册 §11-1 在案）——预期所见如实标注。
2. 同一行「21」单笔→保存：SQL（PG）同上，值应同旧（'3'/9999/时间）。
3. 勾含「23」行→批量通过：**预期=分派器无 23/27 支，仅 TB91 盖章、终止落账不发生**（§11-2 提请
   裁决中，复测以此预期核对新侧现状）；SQL：TC90 终止字段应**未**被写。
4. 撤销终止键：文案逐字三段（confirm/门拒/成功）；SQL 同旧第 4 步（17 字段置空+TB91 留置'4'）。

## ⑦ 覆盖映射（核销 R 号清单——168 备案 1「列全」口径）

- **直指 22 行（全列）**：R013（02:79 '20' doNew）、R014（02:80 '21' doCbSh）、R015（02:83 '24'
  update）、R016（02:84 '25' doJbbg）、R017（02:85 '26' doJsdy）、R018（02:204 查询通道）、
  R019（02:205 网格展示域）、R020（02:206 批量通过分流）、R021（02:207 单笔路由）、R023（02:210
  撤销合同终止）、R024（02:211 批量审核不通过）、R025（02:213 报盘导出×2）、**R026（02:214 双归属
  =tdbd+tdad，本项与 I084 各列全）**、R032（03:27 '21' 变更审核）、R033（03:28 '25' 九表广播）、
  R035（03:30 '26' 调转结算单元审核）、R037（03:33 '23' 单笔当月门）、R038（03:34 '23'/'27' 批量）、
  R039（03:36 撤销终止 17 字段）、R045（03:175 doJbbg 广播列级）、R050（03:181 当月门）、
  R051（03:182 zzsh 10 参+AA97 全注释）。
- 行级三要素（旧锚/新锚/完整句）已在各 R 行原册 §对照表成立，本档②③④节为项级重组＋列级字段
  清单升级；册级挂账行（02册 :208 子页保存通道=盘点表 R022 等）见 00-总表 附录 A，随批 B 逐项落锚。

## ⑧ 验收记录（留白）

- 指导方抽检：（待填——建议抽验 ②表'23'当月门行锚 :114-122、③表 DLGS 回落链 :131、⑥步 3
  批量分流预期）
- 裁决挂账：§11-2 批量分流、§11-3 '22' 触发面、§11-6 tip 勘正（均 02册在案，本项不另立）。
