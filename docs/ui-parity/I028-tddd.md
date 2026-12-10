> 【327 批整理注记 2026-12-10】本文所引历史脚本（scripts/ 下 e2e_bc*/probe_ddcp*/probe_write*/w*_smoke·norm*/census*/norm281*/uat_* 族）与历史批盘档（work/ddcp257~ddcp321 系·含 _auto）已于 327 整理批挪入 `work/backup_tidy_20261210/`（原相对路径镜像保留·全程零删除·映射表 `work/ddcp327/327_move_plan.tsv`）；六绿脚本、scripts/db|replay、work/ddcp305|ddcp323 及种子迁移数据族留原位未动。按原路径经映射可溯。

# I028-tddd — 派遣单位月费用结算（td/d/d，全键级）

> B1 第 5 份（5/63，worklist 序；回执 176 验收指定 next=tddd）。2026-12-07，执行方 rcpq-main。
> 考据依据：三证合一（②.0）＋双副本 diff=IDENTICAL＋运行时一证（⑧，8091 活探针）。
> 文档出生即带 ③.9（177 任务1 模板；指导方 182 验收指定「tddd 回执须核出生即带 ③.9」）。

## ① 项定位

- 00-总表 I028：人才派遣管理→派遣费用管理→**派遣单位月费用结算**（菜单序 8，派遣费用组，
  菜单按键分析二期/02-派遣费用管理.md:5）。
- 旧页：`/lemis/pages/td/d/d/tddd_cont.jsp`（主面，js 327 行）＋弹窗 12 件
  （compute/imp/dialog/sm/bz/view1-5/mod/grqf/salarydetail/tc93_check）。双副本
  `pages/td/d/d` vs `lemis/pages/td/d/d` **diff -rq IDENTICAL**（本批复验，exit=0）。
- 新页：`/?tab=salary`（salary.js 五标签；本项域=②费用结算确认/取消＋③导入工资审核两标签的
  tddd 部分；①④⑤⑥标签属 I007/tdb 族他项，③.9 不重复列）。
- 册归属：册04（结算块＋一段式导入）、册07（险金结算前段＋清单 body）、册08（tc95_bp 注册行）。

## ② 旧系统全链（按键级全清单＋三证）

### ②.0 三证（考据三证合一铁规）

| # | 证 | 实文 |
|---|---|---|
| ① | 菜单文档主网格登记 | 角色界面清单/派遣工资.md:7-20：页面 tddd_cont.jsp，主网格 **v_ab01_tb90_tb93Store_L→V_AB01_TB90_TB93(59列)**，按键=导出应发花名册｜月费用结算，查询→REQ-tddd_cont-tb90Store-Q；compute 子页 15 键清单（:23-30）＋菜单按键分析二期/02-派遣费用管理.md §6:139-185（主面 4 键＋弹窗 A 19 键表＋弹窗 B/D＋风险清单 3 条） |
| ② | ds.js rowSetName | pages/td/d/d/tc93Store_grid.ds.js→`baseDB.T.TC93`（135列）；v_ab01_tb90_tb93Store(_L/_Q).ds.js→`baseDB.V.V_AB01_TB90_TB93`；tc93_bzStore→TC93_BZ；tc07Store→TC07；tc07_listStore→TC07_LIST；v_ac10_tc90Store→V.V_AC10_TC90；tc93Store_view4/view5/mod→TC93；tc94Store_×8→TC94；tc93_checkStore→TC93_CHECK；aa04Store(_1)→AA04 |
| ③ | cont.js 实挂 | tddd_cont.js:20-23 四 dojo.connect（btn_query/btn_reset/btn_confirm/btn_export）；与①的 REQ-tddd_cont-tb90Store-Q 互洽 |

**主网格视图定谳**：主面主网格=V_AB01_TB90_TB93（三证互洽）。TC93 主网格（tc93Store_grid）在
**弹窗 A** 内非主面——00-总表 I028 行「弹窗 A：工资社保结算」表述一致。

### ②.1 主面 tddd_cont（4 键＋3 事件件；键件 grep=4）

| 键 | 旧·代码锚 | 通道→表.字段 |
|---|---|---|
| 查询 (btn_query, JSP:29) | connect tddd_cont.js:20；doQuery :189-197 | v_ab01_tb90_tb93Store_L，`atb90r='3' and atb90p='1'`（js:194），REQ-tddd_cont-tb90Store-Q；form_1 十字段条件 |
| 清空条件 (btn_reset, JSP:30) | connect :21；doReset :199-204 | 前端重置，无写库 |
| 导出应发花名册 (btn_export, JSP:136) | connect :23；doExcelNew :292-328 | **PKG_工资发放.prc_工资名册导出保存** 7 参 flag='0'（js:302-303）→specialExport1 module=**tddd_export_hmc**（js:312-317；模板 /lemis/impTemplate/tddd_export_hmc.xls，IOUtilTxt.java:97）；写 TC93 当月名册行（=04册 row1 同过程） |
| 月费用结算 (btn_confirm, JSP:176) | connect :22；doConfirm :207-259 | 单选拦「请选择一条结算单元信息！」(:208)；TJ02 islock='1' 门「费用清单已经确认!」(:222-225, checkIsHave HQL)；过→DialogUtil 开 tddd_dialog_compute（js:236-254, dialogData{atb900,atb930,atc931,atc937,atc932}） |
| 事件件 | form_atc931 onChange→doChangeAtc931（connect :26）；form_atc932 onChange→doChangeAtc932（:27）；grid_1 onAfterSelect→doChangeAtc937（:28，atb90aa '01'当月发当月/'02'当月发上月） | 年月校验文案「请正确输入工资所属年月信息，例如201101！」 |

### ②.2 弹窗 A tddd_dialog_compute「工资社保结算」（650×1200；键件 grep=18=16键＋jsid_aac002 条件件＋jsid_form_tb93 表头绑定件；活 connect 15＋隐藏死键 1，js:20-40）

| 键 | 旧·代码锚 | 通道→表.字段 |
|---|---|---|
| 结算 (btn_confirm) | connect :31；doConfirm :401-509 | **PKG_费用结算.PRC_费用结算** 5参 [atb930,atc931,atc937,atc932,aae011]（:419活）「结算成功！」→TC93.ATC93G='1'＋费率重算＋联动侧写；注释死校验块 :402-415/:445-506（含 PRC_SALARYCOMPUTE 死案 :417 邻、tc93_check opener :464-465 注释死） |
| 结算信息修改 (btn_view) | connect :33；doView :56-74 | 单选拦「请选择一条工资结算信息！」→ view5 弹窗「工资详细信息」700×1200 |
| 关闭 (btn_close) | connect :34；doClose :511 | 关窗 |
| 费用清单 (btn_view1) | connect :32；doView1 :75-134 | 零选拦「请选择一条数据。」(:78)＋TC93 atc93p='1' 门「有未审核通关的工资信息，不能导出费用清单。」(:91-92·锚=tddd_dialog_compute.js doView1, tddd_cont.js 无此锚, 285 勘正)→ tddd_dialog 弹窗「费用清单」(money="0") |
| 备注 (btn_bz) | connect :39；doView2 :304-317 | → tddd_dialog_bz「月费用结算备注信息」 |
| 保险差异说明 (jsid_bxsm) | connect :37；doView3 :318-331 | **js:36 `jsid_bxsm.domNode.style.display="none"` 隐藏死键**（⛔菜单文档风险清单同判）；指向 view1 只读 |
| 保险补差明细 (jsid_bxmx) | connect :40；doView4 :332-345 | → view2（含 PRC_批量不予补退 三钮，见②.3） |
| 保险补缴明细 (jsid_bxbjmx) | connect :41；doView5 :346-359 | → view3 只读 |
| 扣税明细 (jsid_ksmx) | connect :42；doView6 :360-373 | → view4 只读 |
| 保存 (btn_save) | connect :30；doSave :256-269 | tc93Store_grid REQ-3e6d4df5… save「保存成功！」（UPDATE TC93 行内编辑） |
| 查询 (btn_query) | connect :31；queryTc93 :515-533 | REQ-tddd_dialog_compute-tc93Store-Q＋jsid_aac002 条件＋合计 getValueByHql `sum(atc93bf),sum(atc93z1)`（:528-530）「本次转款合计：…；本次实发工资总额：…」 |
| 提取上月工资 (jsid_getsygz) | connect :32；doGet :546-569 | **PKG_费用结算.PRC_提取上月工资** 4参「提取成功！」（尾调 PRC_费用结算，源 L221-232） |
| 工资信息导入 (jsid_import) | connect :33；doImport :290-303 | → tddd_dialog_imp 弹窗「导入工资结算信息[请选择xls文件]」 |
| 撤销结算清单 (btn_cancle) | connect :39；doCancle :206-231 | **PRC_生成费用清单** [atb930,atc931,atc937,**atc931**,"2",aae011]「撤销成功！」 |
| 提交结算清单 (jsid_submit) | connect :40；doSubmit :179-204 | 同 proc 第4参=atc931 "1"「提交成功！」 |
| 删除费用结算 (btn_delete) | connect :41；doDel :232-255 | **PKG_费用结算.PRC_撤销结算** 4参 [atb930,atc931,atc937,atc932]「删除成功！」（已确认门＋个人清欠门，物理删 TC93） |
| 死件 | jsid_mod：connect **:38 注释死**＋compute.jsp **零 jsid_mod 元素**（双锚死）→ tddd_dialog_mod「结算信息维护」永不可达；btn_cancle.domNode hide 注释 :37 | — |
| 开窗时 | resetForm :377-398：v_ab01_tb90_tb93Store `atb930=…` 条件→表头 jsid_form_tb93 绑定＋queryTc93 | 行着色 ATC93G!='1' 红（:535-545） |

### ②.3 弹窗 B imp「导入工资结算信息」／弹窗 D dialog「费用清单」／子弹窗群

**弹窗 B tddd_dialog_imp**（键件 grep=4：jsid_import＋jsid_close＋jsid_grid_no/jsid_grid_ok=ace10a 分色双网格）：
- 导入 (jsid_import)→doImport（imp.js:18-52）：`lemis.imp.Import("tc95_bp",{aae002:atc931,atb930,atc937})` 上传 ACE10→**PKG_工资发放.PRC_工资导入提交** 5参 [ace100,atb930,atc931,atc937,aae011]（:33）「数据提交完毕！」：读 TC95_BP→**逐行 DELETE+INSERT tc93**（body:377-378，怪癖忠实=R059）。**一段式**（无独立校验，与 tddg 两段式不同）。
- 死件：jsid_comfirm connect **imp.js:14 注释死**＋doCommit 体 :54-83 注释死（双锚）。
- 关闭 (jsid_close)：关窗。

**弹窗 D tddd_dialog「费用清单」**（键件 grep=5=3键＋id_tj＋jsid_form 非键件）：
| 键 | 旧·代码锚 | 通道 |
|---|---|---|
| 费用清单确认 (jsid_comfirm) | connect tddd_dialog.js:44；doConfirm :64-100 | confirm「确认后将不能再变更结算数据，是否继续？」(:79)→**PRC_生成费用清单** [atb930,atc931,atc937,**atc931**,"1",aae011]「确认成功！」→TB96 生成＋§0 全部联动（TC05/TD04/AC10/TC07→TB96/TB9A，02-派遣费用管理.md:27） |
| 撤销确认 (jsid_cancle) | connect :40；doCancle :35-62 | TC93 aae314='1' 过月门「已经过月，不能撤销清单确认！」(:37-40)＋TC8V 冲减门「当月费用已经发生冲减，不能撤销！」(:42-45)→同 proc […,**aae002**,"2",…]（**第4参=aae002 与 compute 的 atc931 不同**，源实证）；TB96 删除＋联动反向 |
| 费用清单说明维护 (id_qd) | connect :51；doQdwh :24-34 | → tddd_dialog_sm「维护费用清单说明」 |
| 报表区 | initPage :102-121 | iframe Report-ResultAction **reportId=bdeb761c-8e76-42c0-801f-53fa79b0fcac**（tddd_dialog2 表报，js:113；:112/:114 另两 reportId 注释死）；:122 起大段注释死（money/残保金 TB93_CBJ 分支） |

**子弹窗群**（键件 grep：sm=9=3键＋6表单件；bz=3；view5=2；view2=8；view1/3/4=3/3/4 只读件族）：
- **sm 说明维护**：id_close／id_save→doSave（sm.js:16）／id_save_1→doSaveDw（:19）；qs_atb931 onSelect→Jsdy（:20）/onClear→clrJsdy（:21）；aa04Store＋v_ab01_tb90_tb93Store REQ-322f3f60… Q＋REQ-fea6979c… save→**AA04 清单说明**。
- **bz 备注**：btn_add「请先保存再新增！」(:37)／btn_save／btn_del；tc93_bzStore REQ-ebb32353…（:21/:30）＋REQ-87d607c7…（:54/:75）→**TC93 备注列**（**单301 勘正：实=TC93_BZ 独立表 pk=id**〔rowSetName=...T.TC93_BZ 亲读〕·③.9b）。
- **view1 保险差异说明**（只读）：tc07_listStore REQ-93a59903…（:19）。
- **view2 保险补差明细**：8 connect（query/reset/close/plbt批量不予补退/plht批量回退/del删除手工补退/confirm/back）；tc07Store REQ-6fc94fb9…（:24）＋REQ-9c9aa523… save（:110/:127）「保存成功！」/「撤销成功！」＋**PRC_批量不予补退** ×3（:38/:60/:82）→AC10 补退标记。
- **view3 保险补缴明细**（只读）：v_ac10_tc90Store REQ-a21339fb…（:19）。
- **view4 扣税明细**（只读）：tc93Store_view4_grid REQ-0f4468ee…（:19）。
- **view5 结算信息修改**：btn_save（tc93Store_view5 REQ-f961d171… :11＋REQ-c952dec9… :18＋**PKG_费用结算.PRC_单笔重新结算** :21）／btn_close。

### ②.4 旧死件四件（判死须双锚，174 课口径）

| 弹窗 | 死锚 1 | 死锚 2 | 运行时 |
|---|---|---|---|
| mod 结算信息维护 | compute.jsp 零 jsid_mod 元素（grep=0） | connect compute.js:38 注释死 | 探针 absent_confirmed ✓ |
| grqf 个人欠费 | 调 **PKG_人才派遣.PRC_GRQF 不存在**（grqf.js:29；pkg_all 全库无此过程） | 全仓库零引用（菜单文档风险清单 2） | 静态双锚已足 |
| salarydetail 工资详细信息（TC94 八腿 yf/kk/bf/ms/nzj/sj/bcj/bj，REQ-tddd_dialog_salarydetail-tc94Store-Q） | 全库 grep 零 opener | —（唯一引用=自身 js/jsp） | 静态零 opener 已足 |
| tc93_check 最低工资80%名单 | opener compute.js:464-465 注释死 | PRC_SALARYCOMPUTE_CHECK 注释死链且不在 pkg_all（菜单文档风险清单 3） | 静态双锚已足 |

## ③ 新系统全链

- 页面：`/?tab=salary`（static/js/pages/salary.js，五标签）。本项域接线点：
  - **结算确认** settleRun(false)（salary.js:67-87；按钮 ：332-335，dsf-tip 菜单=工资(薪酬)·td/d/d 费用结算确认）→ `POST /proc/PKG_费用结算.PRC_费用结算` {atb930,atc931,atc932,atc937,aae011}（:77-80）——桥单 144 改接活跃键（旧 doConfirm :419）。
  - **取消结算** settleRun(true)（按钮 ：336-339）→ `/proc/PKG_费用结算.PRC_撤销结算`——旧 doDel :232（confirm 文案 ：70-73 申报物理删忠实）。
  - **结算单元下拉** loadSettleBase（:88-90）→ `GET /wb/settle-units`（旧主面查询通路替换）。
  - **导入工资审核标签**（tddg 域兼 tddd imp 通道）：下载模板（:95-107，/import/sys/tc95_bp/template）→导入 Excel（:108-124，/import/sys/tc95_bp 批次）→提交（:125-137，**PKG_工资发放.PRC_工资导入提交**）→工资行网格 tddgLoad（:138-148，**REQ-tddd_dialog_compute-tc93Store-Q** 同码）→审核通过 tddgPass（:149-163，PRC_TC93_PASS）。
- /proc 在册（活 jar 实查 212 项中本项族 12）：PKG_费用结算.PRC_费用结算/撤销结算/提取上月工资/生成费用清单/**单笔重新结算**（TdSettleMisc.kt:671，移植面 ：119，旧源 L2406-3201）/**批量不予补退**（TdSettleMisc.kt:706，移植面 ：639，旧源 L9917）/险金计算器/增加历史合同/更新工资发放年月/生成可结算单元；PKG_RCPQ_FZ.PRC_SALARYCOMPUTE/CANCLESALARYCOMPUTE（孤儿对，132 发现1 蓝本，改接备案）；PKG_工资发放.PRC_工资导入提交/PRC_TC93_PASS。
- 后端过程锚：TdFeeSettleProc=TdSettleLegs.kt:304-305（feeSettle→TdSettleCalc.kt:25-35）；TdCancelSettleProc=:315-316（cancelSettle :81-103：已确认门＋TB9A 清欠门＋物理删）；TdExtractProc=:293-294（extractPriorMonth :17-78，尾调 feeSettle）；TdGenFeeListProc=:326-327（genFeeList :109）。
- 无前端面的过程（在册未挂）：提取上月工资／生成费用清单／单笔重新结算／批量不予补退——static/js 全库 grep 零引用（本批复验）。

### ③.9 按键对应关系表（177 任务1；六类封闭枚举＋修订一三分判据）

> ④类口径互注（185 §五，183 验收 §二定谳随批落）：本表④类 P 号计 **15 行**
> （P2/P6/P7/P8/P10/P11/P12-P15/P16/P17/P18-P19/P20）；「**独立申报 10**」口径＝P13-P15 随 P12
> 费用清单窗族合计不单报（-3）、P18-P19 归 A45 查询面批次不占本页申报额（-2），15-3-2=10。
> 183 验收 §三裁定：不立总账行；P12-P15→二阶段报表引擎池候选（M15/M22 族）、P18-P19→A45 批次、
> 其余 8 项→修正波候选批次，追踪=③.9 file:line＋00-总表状态列。
> **单301 批（2026-12-10）随动**：其余 8 项（P6/P7/P8/P10/P11/P16/P17/P20）已实施候验出池
> （§③.9b·回执 302· salary.js 结算工作窗族＋bz 窗＋v2 窗＋view5＋/wb/settle-sums）＝**余 (a) 1（P2 止步立档维持）**。
> **317 批（2026-12-10）随动**：P12-P15 四行 283 批已实施候验→**终验态**（probe317+ui317 双层实弹·
> M22 pilot iframe 接线实拍·busy 缺陷修复·回执 318·册 ③.9c）；顶表四行原「无｜缺口申报候二阶段」
> 陈旧记未随 283 同步＝本批勘正（勿删史·单 317 开单取材此陈旧面＝文档缺漏类归因如实申报）＝
> **四数 (a)159/pending 71/已实施 88/池④ 55 全恒**（P12-P15 已在已实施 88 内·无池行可摘·
> 单面预期 pending-4/池④-4/已实施+3 无对应池行·按实情不强凑计数·P8/I037 判例①形制·候验收裁）。

| # | 功能 | 旧键［旧·代码锚］ | 新键［新·代码锚］ | 类型 | 判定 |
|---|---|---|---|---|---|
| P1 | 主面查询单元 | 查询 btn_query［tddd_cont.js:20/:189-197, REQ-tddd_cont-tb90Store-Q］＋清空条件 btn_reset［:21/:199-204］ | 结算单元下拉 /wb/settle-units［salary.js:88-90/:322］ | ②通路替换 | 59 列单元网格浏览收窄为下拉选单元；网格浏览面缺口申报（A45 查询面批次同族，候二阶段）＝(b)备案+缺口申报 |
| P2 | 名册导出＋下载 | 导出应发花名册 btn_export［:23/:292-328, prc_工资名册导出保存 7参＋specialExport1 tddd_export_hmc］ | 无下载面；写腿=/wb/salary-setup 逐合同通道［04册 row1/A4 裁决］ | ④旧有新无 | 写腿已 A4 裁决（通道差异保留）；**tddd_export_hmc 下载面缺口申报候二阶段**＝(b)+缺口申报 |
| P3 | 开结算工作窗 | 月费用结算 btn_confirm 主面［:22/:207-259］ | （合并入 P4 直调，无独立开窗键） | ③合并 | 旧「开窗→窗内结算」两段并新一段＝(b) 桥单144 改接备案（R128/R129） |
| P4 | 结算落账 | 结算 btn_confirm（compute）［compute.js:31/:419, PRC_费用结算 5参］ | 结算确认 settleRun(false)［salary.js:332-335→/proc :77-80］ | ①直映 | 一致（bc09 腿B 全列 diff）；(b) R124/R128 |
| P5 | 删除结算 | 删除费用结算 btn_delete（compute）［:41/:232-255, PRC_撤销结算 4参］ | 取消结算 settleRun(true)［salary.js:336-339→/proc :77］ | ①直映 | 一致（已确认门＋清欠门＋物理删忠实）；(b) R125/R129 |
| P6 | 提取上月工资 | jsid_getsygz［:32/:546-569, PRC_提取上月工资 4参］ | swGet→PRC_提取上月工资 {atb930,atc931,atc937,aae011}［salary.js 结算工作窗族·单301］ | ④旧有新无→**已实施候验**（单301 批） | 已实施候验（单301 批摘池·守卫门文案 verbatim 实弹＋克隆行 aae214='0' 落库·§③.9b） |
| P7 | 提交结算清单 | jsid_submit［:40/:179-204, PRC_生成费用清单 lb=1 第4参 atc931］ | swFee('1')→PRC_生成费用清单 6 参［salary.js·单301］ | ④旧有新无→**已实施候验**（单301 批） | 已实施候验（单301 批摘池·aae214='1'＋TB96 头插拔实拍·§③.9b） |
| P8 | 撤销结算清单 | btn_cancle［:39/:206-231, 同 proc lb=2］ | swFee('2')→同 proc lb='2'［salary.js·单301］ | ④旧有新无→**已实施候验**（单301 批） | 已实施候验（单301 批摘池·aae214 回'0'＋删头 atb960 实拍·§③.9b） |
| P9 | 工资信息导入 | jsid_import（compute）→imp 弹窗 doImport［imp.js:18-52, tc95_bp→PRC_工资导入提交 5参 一段式］ | tddg 标签 导入 Excel＋提交［salary.js:108-124/:125-137, /import/sys/tc95_bp＋同名 proc］ | ③合并 | 通道同链归并（08册 row17 一致，R163；怪癖 DELETE+INSERT 忠实 R059）；(b) |
| P10 | 结算行内编辑保存 | btn_save（compute）［:30/:256-269, REQ-3e6d4df5 save UPDATE TC93］ | swSave→REQ-3e6d4df5 store=tc93Store_grid 显式［salary.js·单301］ | ④旧有新无→**已实施候验**（单301 批） | 已实施候验（单301 批摘池·⭐候选序视图 store 坑 run2 实弹定谳＝显式 store 修复·常驻输入件形制差异申报·§③.9b） |
| P11 | 单笔重新结算窗 | 结算信息修改 btn_view→view5［:33/:56-74；view5.js:11/:18/:21 REQ save＋PRC_单笔重新结算］ | swView/v5Save→REQ-c952dec9＋PRC_单笔重新结算［salary.js·单301］ | ④旧有新无→**已实施候验**（单301 批） | 已实施候验（单301 批摘池·v5 无修改取内层文案申报·§③.9b） |
| P12 | 费用清单窗（确认/撤销/说明＋报表） | 费用清单 btn_view1→tddd_dialog［:32/:75-134；dialog.js:44/:40/:51 三键＋报表 iframe reportId=bdeb761c…（:113）］ | salary.js feelistOpen/feelistChannel→iframe /wb/report-pilot/static?reportId=bdeb761c…［283 窗面落定→287 批 M22 pilot 接线→**317 批终验**＝iframe src 全参数精确断言+渲染实拍（ui317 U1/U2）］ | ④旧有新无→**已实施终验**（283 批候验·317 批终验） | 已实施终验（317 批·R2 候裁兑现＝286 裁定① M22 正选接线实拍·probe R2 GET 200+ui U2 渲染双证；史值「**缺口申报候二阶段**；报表 iframe 依赖入**二阶段报表引擎池候选**（同 M15/M22 族，12册 §10.5 形态）」＝陈旧记未随 283 同步·本批勘正勿删史；§③.9c） |
| P13 | 费用清单确认 | jsid_comfirm（dialog）［dialog.js:44/:64-100, confirm 文案 ：79＋lb=1→TB96/TB9A 联动］ | feelistConfirm→PRC_生成费用清单 lb="1" 第4参=atc931＋「确认成功!」［salary.js·283 落定→**317 终验**＝msgbox verbatim+取消支零写面+放行落库五面（aae214='1,1'+tb96 头+tb9a 清欠+tb97 扣减·ui317 U3 双支+probe W2/G2）］ | ④旧有新无→**已实施终验**（283 批候验·317 批终验） | 已实施终验（317 批·双层实弹；史值「缺口随 P12；(b) 07册 row8 发现5 结构性修正已裁决」勿删史；§③.9c） |
| P14 | 费用清单撤销 | jsid_cancle（dialog）［:40/:35-62, aae314 过月门＋TC8V 冲减门＋lb=2 第4参 aae002］ | feelistCancel→双门 feelist-gate（aae314_cnt/tc8v_cnt）＋lb="2" 第4参=aae002＋「撤销成功!」［salary.js·283 落定→**317 终验+busy 勘正**＝两门 verbatim+放行回滚四面（ui317 U4/probe W3/G1/G3/G4）＋finally 修复（门拦 return 漏 fl.busy 复位=按钮永久 loading·ui317 run1 实锚）］ | ④旧有新无→**已实施终验**（283 批候验·317 批终验+缺陷修复） | 已实施终验（317 批·R127 垫付/清欠双门亲读＝probe G3/G4 文案 verbatim；史值「缺口随 P12；(b) R127（垫付/清欠双门）」勿删史；§③.9c） |
| P15 | 清单说明维护 | id_qd→sm［dialog.js:51/:24-34；sm.js:16/:19/:20-21, AA04］ | smOpen/smLoadCommon/smSaveCommon/smPickUnit/smSaveUnit→REQ-fea6979 save［salary.js·283 落定→**317 终验**＝双页签弹窗（通用读面+单位行真存「保存成功。」·ui317 U5+probe W4·AA04 save 283 形制=无 store 无显式键 run1 定谳）］ | ④旧有新无→**已实施终验**（283 批候验·317 批终验） | 已实施终验（317 批·史值「缺口随 P12」勿删史；§③.9c） |
| P16 | 备注 | 备注 btn_bz→bz［compute.js:39/:304-317；bz.js:37/:54-75, **单301 勘正：TC93_BZ 独立表**（原记「TC93 备注列」系误·tc93_bzStore rowSetName=...T.TC93_BZ pk=id 亲读）］ | bz 三键→REQ-ebb32353 查＋REQ-87d607c7 存［salary.js·单301］ | ④旧有新无→**已实施候验**（单301 批） | 已实施候验（单301 批摘池·seq_tc93_bz_id 地板抬段＋增改删全链实弹·物理删=铁律8 候选·§③.9b） |
| P17 | 保险补差明细（含批量不予补退） | jsid_bxmx→view2［compute.js:40/:332-345；view2.js 8 connect＋PRC_批量不予补退 ×3 :38/:60/:82＋REQ-9c9aa523 :110/:127, AC10］ | v2 窗→REQ-6fc94fb9＋REQ-9c9aa523＋PRC_批量不予补退 flag 三态［salary.js·单301］ | ④旧有新无→**已实施候验**（单301 批） | 已实施候验（单301 批摘池·flag 三态实弹＋flag 守卫 aae214·§③.9b） |
| P18 | 保险补缴明细（只读） | jsid_bxbjmx→view3［:41/:346-359, REQ-a21339fb］ | salary.js tddb 页签 bxbjmx 弹窗（REQ-a21339fb 同号只读明细） | ④旧有新无→**已实施候验**（299 批） | 已实施候验（299 批摘池·清册 P18 行随动） |
| P19 | 扣税明细（只读） | jsid_ksmx→view4［:42/:360-373, REQ-0f4468ee］ | salary.js tddb 页签 ksmx 弹窗（REQ-0f4468ee 同号只读明细） | ④旧有新无→**已实施候验**（299 批） | 已实施候验（299 批摘池·清册 P19 行随动） |
| P20 | 合计条 | 查询合计 sum(atc93bf/atc93z1)［compute.js:528-530］ | GET /wb/settle-sums［WorkbenchController 承接·单301］ | ④旧有新无→**已实施候验**（单301 批） | 已实施候验（单301 批摘池·新端点申报＋三键不含 aac002 行过滤同旧·§③.9b） |
| P21 | 保险差异说明 | jsid_bxsm［connect :37 活但 js:36 display='none' 隐藏］ | 无 | ⑥旧死新无 | **(c) 死面结案**（静态 js:36＋运行时探针 hidden_confirmed 双证） |
| P22 | 结算信息维护 | jsid_mod［compute.jsp 零元素＋connect :38 注释死］ | 无 | ⑥旧死新无 | **(c) 死面结案**（双锚＋运行时 absent_confirmed） |
| P23 | 个人欠费窗 | grqf［grqf.js:29 调 PRC_GRQF 不存在＋全库零引用］ | 无 | ⑥旧死新无 | **(c) 死面结案**（菜单文档风险清单 2 同判） |
| P24 | 工资详细信息（TC94 八腿） | salarydetail［全库零 opener］ | 无 | ⑥旧死新无 | **(c) 死面结案**（tddg 域同名弹窗另属他项，勿混） |
| P25 | 最低工资80%名单窗 | tc93_check［opener :464-465 注释死＋过程不在 pkg_all］ | 无 | ⑥旧死新无 | **(c) 死面结案**（菜单文档风险清单 3 同判） |

**类型⑤（新有旧无）=∅**：salary.js 本项域无新增业务键（深链接 ?sub=tddg 为导航件）。

**双向闭合自查（2026-12-07）**：旧键全集＝主面 4（P1×2＋P2＋P3）＋compute 16（P4×1＋P5×1＋P6×1＋
P7×1＋P8×1＋P9×1＋P10×1＋P11×1＋P12×1＋P16×1＋P17×1＋P18×1＋P19×1＋P20×1＋P21×1＋P22×1，
其中 P21 隐藏/P22 死）＋imp 活 2（P9×1＋关闭→P9 行内注）＋dialog 3（P13×1＋P14×1＋P15×1）＋
子弹窗内键 sm 3/bz 3/view5 2/view2 8（各随 P15/P16/P11/P17 行内注）＋只读件族 view1/3/4（P18/P19 行内注）
＋死弹窗 mod/grqf/salarydetail/tc93_check（P22-P25）＝**逐键恰好一次** ✓。新键全集＝结算确认→P4＋
取消结算→P5＋结算单元下拉→P1＋tddg 导入/提交→P9＋工资网格/审核通过→tddg 域他项（注明不闭合于
本表）＝逐键恰好一次 ✓。②键数=旧实文 grep 闭合：cont.jsp=4↔P1-P3＋compute.jsp=18（16键＋2 非键件）
↔表 16 行＋imp=4（活2＋死1＋网格件）↔P9＋dialog=5（3键＋2 非键件）↔P13-P15 ✓。

### ③.9a 283 批费用清单窗族落定（2026-12-09，回执 284）——P12-P15 缺口清池·窗面+三写面+通道候裁

- **P12 窗面＝落定**：salary.js ②b 窗族（:98-108 注记+feelistOpen :110-124+feelistChannel :125-128）：无选拒「请选择一条数据。」（旧 tddd_dialog_compute.js doView1 :78 verbatim）＋atc93p='1' 门「有未审核通关的工资信息,不能导出费用清单。」（:91-92 verbatim·285 勘正: 旧记 :88-94 行号误·GET /wb/feelist-gate＝WorkbenchController.kt :784-808 notpass_cnt 通道替换）→ElDialog「费用清单」窗（写面三键＋关 闭＋通道参数串 code 呈报区逐字 reportId=`bdeb761c-8e76-42c0-801f-53fa79b0fcac`&atb930&atc931&atc937&atc932&aae002＋**aab004_1=(1,2)**（tddd_dialog.js :111 逐字·tddae 侧无 ：21 两窗分叉面））。**iframe 通道可达性＝R2 报表引擎候裁呈报**：R2 裁决未下前窗内通道区＝占位呈现（候选 M15 代理转发/M22 静态复刻·禁静默失踪兑现——281「通道备 UI 活+候选呈报」形制）。
- **P13 费用清单确认＝写面落定**：feelistConfirm（salary.js :130-141·confirm 文案「确认后将不能再变更结算数据,是否继续?」旧 ：79 verbatim 红线）→PRC_生成费用清单 **lb="1" 第4参=atc931**（旧 ：84 逐字·TdGenFeeListProc 在册 TdSettleLegs.kt:327）→「确认成功!」（:93 verbatim）。**proc 面 283 忠实化修复（真发现③）**：TB96 三金额列 NULL 传播——旧 body **:9567 `SELECT SUM(ATC93BF) INTO R_TB96.ATB965` 裸 SUM 无 NVL**→夹具 atc93bf 全 NULL 时 SUM=NULL→atb965/964/961 链式 NULL（ROUND(NULL·x)=NULL·:9580 961:=965+964·else 支 ：9582 961:=965）；新端原 `COALESCE(SUM(atc93bf),0)`＝加严面→TdSettleLegs.kt genFeeList 忠实化（:145-157 atb965 nullable·**:9575 `R_TB96.ATB963 := R_AA01.AAA005` 直赋无 NVL** 同步 s.num·38147 特例 0.07·961/964 nullable）；T1a CMP 驱动（pg='0.00' vs ora=None 定谳）。另 A54 族扩及本 proc 拒支（O03/O06 实锚 8091 恒 500 文案不可达+tb96 计数佐证落库面同构·已裁维持新端）。
- **P14 撤销确认＝写面落定**：feelistCancel（:142-157·**双门前置**＝feelist-gate aae314_cnt（旧 ：37-39 过月门→「已经过月,不能撤销清单确认!」:38 verbatim）＋tc8v_cnt（旧 ：42-44 TC8V 冲减门→「当月费用已经发生冲减,不能撤销!」:43 verbatim））→**lb="2" 第4参=aae002**（旧 ：48 与 compute 支 atc931 不同·②.3 表实文同）→「撤销成功!」（:57 verbatim）。三态对拍（过月拒/冲减拒/撤销成）探针 S 链在案。
- **P15 清单说明维护＝写面落定**：smOpen/smLoadCommon/smSaveCommon/smPickUnit/smSaveUnit（salary.js :158-214·「维护费用清单说明」双页签 通用配置/单位个性化↔旧 tddd_dialog_sm）：查询腿＝REQ-322f3f603e634e8db988208b4ce28fde iquery 直挂（aa04Store type='1' 通用 ：167-175/aa04Store_1 atb930+aae001 单位 ：188-199）；写面＝REQ-fea6979ce1c94df8bb7c167c6967751b save __state:new/modified（smSaveCommon :176-187 type='1'·smSaveUnit :200-214 type='2'+atb930+aae001·旧 sm.js doSave :72-83/doSaveDw :63-71 同形）「保存成功。」；db_ym＝/wb/feelist-gate db_ym（旧 sm.js :42 getDateByHql to_char(sysdate,'yyyymm') 同源）。
- **P8（I033 键位）消费面随动**：见 I033 ③.9b——②⑦两侧复用同一 feelistOpen（side=tddd/tddae 分叉仅 aab004_1＋atb930 取数源）。
- **实弹**：probe_ddcp283 run15/16 幂等双跑 VERDICT PASS（48 PASS+12 CMP-OK：S 链 P13 确认态 TB96 头+TC93 六件套九行+TC05 联动双侧 CMP/P14 双门三态/P15 AA04 双页签写读/O 链 8091 重放对称含 O08 P5 恒死实拍 8 支）；norm283 真跑+pg-only 双 PASS 4/4（ddcp257_norm 血统）；smoke_fee283 run4 33/33；三绿 284 前缀全鲜（work/284_e2e_*.log）。

### ③.9b 单301 批结算工作窗族落定（2026-12-10，回执 302）——P6/P7/P8/P10/P11/P16/P17/P20 八行清池·窗族全键实弹

- **宿主**：salary.js 结算工作窗族（sw 状态群·swLoad/swLoadForm/swGet/swSave/swView/v5Save/swFee/bzLoad/bzAdd/bzSave/bzDel/v2 窗族/settle-sums）。**实弹探针**＝work/ddcp301/probe301_settle.py run5 全绿（S0 重入自清→R1-R6 读面→F1 roster 夹具〔roster 零行形制=297 先例〕→W1 P6→W2 P10→W3 P11→W6 P7→G1 守卫门→W7 P8→F2b/F3b tc07 夹具→W4 P17 v2 件→W5 P16 bz 三键→S9 终清场＋八表 sweep 全零＋现月真实行守恒 2=2；勘 B 数字当场 tee＝probe301_settle_run3/4/5.log）。
- **P6 提取上月工资＝落定**：swGet→PRC_提取上月工资 {atb930,atc931,atc937,aae011}（守卫 aae214='1' 计数＋prevYm 克隆＋新 atc930 走 seq＋尾调 feeSettle）——确认态守卫门「月费用清单已确认，无法提取上月工资」verbatim 实弹（probe G1 appCode=-1 文案逐字）。⭐**run2 课**：tc07 夹具前置于 P6 被 feeSettle 补退链消费（补退计算清场重建 ds30 atc07z='0' 行＝「后端实现全写集」认知课）→探针夹具次序恒行=tc07 夹具移至 P8 后（aae214 回'0' 后 flag 守卫同时成立）。
- **P7/P8 生成/撤销费用清单＝落定**：swFee('1'/'2')→PRC_生成费用清单 6 参 lb 分形——'1' 支 aae214='1,1' 落库＋**TB96 头插拔实拍**（W6p head=1·atb960=10000051 seq 键·P8 删头按 atb960 TdSettleLegs.kt:243·W7p 回 0）；⭐**tb96 月份键勘正＝aae002 numeric**（:123 COUNT 与 :186-187 dup-UPDATE WHERE 键实锚——勘A 勘正：:185 系绑参行非键行）·atb931=结算单元名称（head['atb931']=tb93.atb931 直插 :170·实拍「吉林省林业科学研究院U」）＝**勘正本批 pre-compaction「tb96 月份列=atb931 varchar」误记**（run3 读 0 系探针读错列非头未插·P7 插→P8 删终态净）。
- **P10 保存＝落定＋⭐全站唯一候选序视图 store 坑**：swSave→REQ-3e6d4df5 **显式传 store=tc93Store_grid**——run2 实弹定谳：缺 store 参时候选序（interactions.json REQ-3e6d4df5 stores 首支=v_ab01_tb90_tb93Store）经 metadataRegistry 解析=V_AB01_TB90_TB93 视图→UpdateExecutor UPDATE 视图→PG「cannot update view」=HTTP 500（work/ddcp301/w2_view500_repro301.log＝app301.log :25586-:25596 抽件·勘A 复现盘档）；旧面 getDS().save() 自带网格 ds 身份故无此病。**全站普查**＝无 store 参 rows-POST 面 34 REQ（salary/approval/audit/query 四页 grep＋xa-metadata.json 候选序×meta 表静态全查）仅此一处候选[0]=视图，余 33 面全落物理表。常驻输入件=形制差异申报（旧 rowEdit singleClickEdit）；updated=1 落库 atc93ad=999.99（run3-5 三轮复现）。
- **P11 单笔重新结算＝落定**：swView 单选门→v5Save→REQ-c952dec9〔tc93Store_view5 候选[0]=TC93 自然解析·无 store 参安全面〕＋PRC_单笔重新结算 [atc930]——updated=1＋重算后 atc93aa=atc93x=888.88 落库面如实记（roster 零行金额全 0 形下单笔重算语义）·**v5 无修改取内层文案**＝有意差异申报（旧 view5.js :21-:47 外层门文案 vs 新内层）。
- **P16 备注＝落定＋⭐TC93_BZ 独立表勘正**：bz 三键→REQ-ebb32353（读腿）＋REQ-87d607c7（存腿）＝增/改/删全链实弹（W5a generatedPks=['10000003']→W5b 改→W5c 物理删 pg_after=0）。⭐勘正：本册 ②.2/③.9 原记「TC93 备注列」系误——tc93_bzStore rowSetName=com.neusoft.lemis.apps.entities.baseDB.T.TC93_BZ＝**独立表 pk=id 流水号**（tddd_dialog_bz.js doAdd addRow{atc931,atb930,atc937,aae100:'1'} 无主键＋doQuery atb930+aae100='1' order id desc＋doDel 逻辑删后保存链亲读）；PG tc93_bz 14 列＋TC93_BZ 实体 @GeneratedValue(SEQUENCE,"SEQ_TC93_BZ_ID")。**seq_tc93_bz_id 地板抬段**＝scripts/db/seq_offset.sql 单301 段（原 last_value=3424<max(id)=3480 撞 pk 实弹防〔255 课 seq_tc95 同族〕·GREATEST 不回落式·已执行=10000001；Oracle 键域实拍 count=491/max_id=3480/SEQ_TC93_BZ_ID last_number=3484·work/ddcp301/ora_tc93bz_id301.log）。**申报**：bz 物理删=铁律8 改造清单候选＋pageSize 200 一次性拉取（旧分页形制收窄）。
- **P17 保险补差明细＝落定**：v2 窗→REQ-6fc94fb9 读腿（tc07Store→TC07）＋REQ-9c9aa523 v2Set 整行 modified（atc07z 置'9' updated=1）＋PRC_批量不予补退 **flag 三态实弹**——flag'1' '0'→'9'（ds30·pg_z=90123458:9,90123459:0）·flag'2' '9'→'0' 反向·flag'3' 物理删 datasource='10' 行（旧忠实·90123459 消失 ds30 残 1 行）；flag 守卫「该月第一次工资已确认」aae214='1' 计数＝P8 后施行（run2 课同 P6）。
- **P20 合计条＝落定（新端点申报）**：GET /wb/settle-sums（WorkbenchController 承接）{atb930,atc931,atc937}——三键不含 aac002 行过滤（旧 queryTc93 :535-537 同）·实测 10062.28/6000.0 vs PG SUM 10062.28/6000.00 全等（BigDecimal compareTo 语义 scale 无涉·铁律3）。**有意差异申报**＝旧前端合计条直算 vs 新服务端绑参端点。
- **窗内复用承接申报**：P4/P5（窗头 结算/删除费用结算 两键复用主面 settleRun 直调 proc）、P9（工资信息导入 disabled=tddg 页签承接·08册 row17）、bxbjmx/ksmx（窗内明细双键复用 299 批只读弹窗件）＝不另立新面。
- **G1 守卫门＋真实月守恒**：确认态 P6 拒门文案逐字命中；40807@202611 真实行 2 行 S0/S9 前后等值零扰动。

### ③.9c 317 批费用清单窗族终验（2026-12-10，回执 318）——P12-P15 候验→终验·R2 候裁兑现＋busy 勘正＋失败路径语义勘正

- **终验前提勘正（归因申报）**：P12-P15 非本批新实施——窗面+三写面 283 批已落定（③.9a·回执 284）、
  iframe M22 pilot 接线 287 批已落（feelistChannel→/wb/report-pilot/static 真接线·头条在网注记
  「R2 已裁 M22 静态复刻·287 批接线」）。单 317 按池④ pending 四行预期（pending-4/已实施+3/池④-4），
  册面实态＝四行已在已实施 88 内（283 摘池·分族节在案）＝**四数全恒 159/71/88/55·无池行可摘·
  不强凑计数（P8/I037 判例①形制）**；归因＝册顶表 P12-P15 行陈旧面未随 283 同步（文档缺漏类·
  本批勘正勿删史）。
- **T1 P12 终验**：iframe src 全参数精确断言（reportId=bdeb761c-8e76-42c0-801f-53fa79b0fcac&
  atb930=40807&atc931=209903&atc937=1&atc932=209903&aae002=209903&aab004_1=(1,2)·ui317
  U1-window-open 逐参相等）＋M22 转译件渲染实拍（iframe body「吉林省林业科学研究院2099年03月
  人才派遣人员工资发放表」·ui317 U2 双特征判据）＋GET /wb/report-pilot/static 200（probe R2·
  20908 bytes）。
- **T2/T3 P13/P14 终验＋净发现两件**：①**feelistCancel busy 产品缺陷**＝门 1/门 2 拦截 return
  跳过 fl.busy=false→「撤销确认」按钮永久 loading（ui317 run1 30s 超时实锚·probe 层断 gate JSON
  逮不到＝勘A 课 API 探针盲区再现·UI 层必要双实证）·修复＝finally 形制（salary.js 1 行·run3
  实证门 1 拦后按钮可再点→门 2→放行全过）。②**283 批 KDoc「失败路径整批回滚」失实**＝回源
  :9563 COMMIT 前置于 nCnt 门＋全门/报错点（:9570/:9635/:9691/:9738/:9747＋撤销三门
  :9775/:9786/:9797）一律 P_ERRMSG+RETURN 无 RAISE 无 ROLLBACK＝已写部分保留；新端 SettleRet
  catch-in-place＝旧源忠实非缺陷（TdSettleLegs.kt KDoc 勘正＋probe G5a/G5p 残留形实锚＝tb9a
  100 部分清欠+tb97 0.00/100.00 全保留·116 课「注释转述只作线索」再现）。
- **T4 P15 终验**：sm 弹窗双页签（通用配置读面 type='1' 生产行禁改＋单位个性化真存「保存成功。」·
  aae001=真月＝sm.js :42 当月同源·ui317 U5 两腿）＋AA04 save 形制勘正（probe run1 显式键+store=500
  →283 形制定谳＝无 store 无显式键·seq_aa04_aaa040 发号 generatedPks 回读）。
- **实弹**：probe317 run4（对 app20 fresh jar 全鲜·S0 重入自清+seq_snap 先拍＋R 读面 3 腿＋F 夹具
  ＋W1-W4 写腿落库验真〔TC93 六件套/TB96 头/TB9A 清欠行/TC8V 冲减夹具/tb97 扣减-回滚五面〕＋G 门族
  七支〔notpass/重复确认/aae314 过月/tc8v 冲减/垫付/清欠/未提交〕＋G5a 余额不足文案人名插值
  verbatim＋G5p 保留形＋S9 SWEEP 11 面全零＋真月守恒 40807@202611=2＋seq 只进不退·deltas 账平
  tc93+4/tb96+2/baz+4/+4/tb9a+2/aa04+1）＋ui317 run3（playwright 真点击 24/24·S0/F/U1 门+窗/
  U2 渲染/U3 确认双支/U4 撤销三门+落库/U5 说明双页签/U6 tip 悬浮/S9 三面·console 零 pageerror·
  CAP feelist POST=2·busy 修复实证）双层全绿；六绿全鲜对 app20（smoke_fee283 46/46＋e2e_business
  24/24＋e2e_import_sys 113/113〔td04_bp 自清场腿+1·316 令①〕＋api_coverage 全 PASS·
  seq_lineage 十一序列段级谱系逐点录在盘 work/ddcp317/317_seq_lineage.log·316 令②）。
- **净发现申报族**：①自毁谓词课＝probe run1/run2 tb9a 清场谓词依赖同 DELETE 列表先删表子查询
  （tc93 先删→子查询空→tb9a 永删不到）＝双批假绿·run3 发号带定界〔ukey>=批始 seq_tc93 OR
  atb9a0>=批始 seq_tb9a〕修复＝S0 seq_snap 先拍后清恒行成文；②TC93 roster 新行走共享发号器
  baz001/002 每行各 1·提取克隆行抄源行零消耗（probe run1 账平定谳·run2/3/4 deltas 全吻合）；
  ③tc8v 无 aae013/dstatus 列（夹具列清单勘正）；④e2e_import_sys 历史滞留族＝td04 153 行
  〔9e7 带 27＋低段 126〕＋tc06 155 行＋tb97 银行 3 行/run＋bp 批次表 167-171 行/表——TD04/TC06/
  TB97 同步族（TC06/TB97 在静态 specs21·TD04 在全量自动发现 ~172）＝PG 只读不碰＋同步自愈·
  本批只落 td04_bp 腿自清场向前修复（令①面）·历史面候裁；⑤G5a 文案含人名 aac003 动态插值
  ＝旧 :9748 同形；⑥seq_td04_atd040 等十一序列 standing-gates 段级谱系（smoke283 全零明示声明·
  e2eB/e2eI/coverage 逐段实拍·只进不退 PASS）。

## ④ 判定（完整句，每句回指③.9）
- 〔299 批回执 300：②P18/P19 已实施摘池＝2 行（bxbjmx/ksmx 只读明细弹窗）〕
- 〔**单301 批回执 302：③.9b 结算窗族八行已实施摘池**＝P6/P7/P8/P10/P11/P16/P17＋P20（extractPriorMonth/genFeeList/piliangBuyubuitui proc 在册＋REQ 交互通道三件＋/wb/settle-sums 新端点·probe301_settle run5 全绿）——④类 15 行余 (a) 1（P2 止步立档维持）＋已实施 14〕

1. 旧主面「查询/清空条件」两键在新侧收窄为结算单元下拉（P1）——通道通路替换，59 列单元网格浏览
   面暂缺，随 A45 查询面批次候二阶段；「导出应发花名册」的下载面（tddd_export_hmc）暂缺（P2），
   其写腿已由 A4 裁决的逐合同通道覆盖（04册 row1）。
2. 旧「开窗→窗内结算/删除」两段（P3/P4/P5）在新侧并为「结算确认/取消结算」两钮直调活跃 proc
   （桥单 144 改接，R128/R129）——行为一致（bc09 腿B/已确认门/清欠门/物理删忠实全在案）。
3. compute 弹窗其余写键六件——提取上月工资（P6）、提交/撤销结算清单（P7/P8）、行内编辑保存
   （P10）、单笔重新结算窗（P11）、保险补差明细含批量不予补退（P17）——**后端 /proc 全在册而前端
   零挂**，合计缺口申报候二阶段；费用清单窗整族（P12-P15，含 AA04 说明维护与报表 iframe）同缺，
   其报表面入二阶段报表引擎池候选。
   **【单301 补记】**上句六件（P6/P7/P8/P10/P11/P17）＋P16/P20 全部落定出池（③.9b）——
   前端零挂状态终结·本判定句历史原貌保留。
4. tddd imp 一段式导入通道（P9）已归并至新 tddg 标签同链（08册 row17 一致，R163）。
5. 旧死件五件（P21-P25）新侧不接线=忠实，全部 (c) 死面结案——其中 mod/grqf/tc93_check 与菜单
   文档风险清单同判，双锚（静态＋运行时/零引用）在案。
6. 有意差异存量：PRC_生成费用清单 第4参 compute 支=atc931 而 dialog 撤销支=aae002（②.3 实文），
   两支均以 lb 区分，新侧同名 proc（TdSettleLegs.kt:327）保持参数形状——无改写。
7. **【283 补记】**P12-P15 窗族清池（③.9a）：窗面+三写面全落定（前端 salary.js ②b＋通道
   /wb/feelist-gate＋genFeeList 忠实化），iframe 报表通道 R2 候裁呈报（占位呈现）——④类
   15 行中 P12-P15 四行出池，余 11 行（P2/P6/P7/P10/P11/P16/P17/P18/P19/P20 及 P1 缺口半）不动。
8. **【317 补记】**P12-P15 终验态（③.9c）：283 候验两悬项全兑现——R2 报表通道候裁＝M22 pilot
   真接线渲染实拍（286 裁定①正选·287 接线本批终验）、双层实弹补证＋feelistCancel busy 缺陷修复
   ＋genFeeList 失败路径语义勘正（catch-in-place=旧源忠实）；四数全恒无池行可摘（归因申报见
   ③.9c·候指导方验收裁）。

## ⑤ 测试数据（隔离铁律）

- 隔离月 **209911/209912**＋户头 **999001**＋操作员 **9999**（铁律）；TC93 名册行/TC95_BP 批次/
  TB96 清单头/TB9A 清欠均用 2099 段键位（与 bc180/181 夹具段不相交）。
- tc95_bp 模板 53 列=sys_import_mapping 反向生成（08册 row17；R163）；TJ02 门行/islock 用夹具行。
- 报表 iframe（P12）依赖 Report 引擎表——隔离月不产真实报表件，二阶段池候选处置。

## ⑥ 人工可复测步骤（实测账号台账：jiaq＝派遣前台复合号，175 交付.md；结构性结论非角色裁剪）

旧（8091，本批 ⑧ 已实走①-③）：
1. 登录后直开 `/rcpq/pages/td/d/d/tddd_cont.jsp`：四键（查询/清空条件/导出应发花名册/月费用结算）
   应全可见（work/tddd_live.png）。
2. 实击「查询」：jiaq 数据域下网格共 0 条（173 同款数据域限制，通道通=证据）。
3. doConfirm 同形状开弹窗（真键 atb930=37182/atb900=58202/atc931=202611）：「工资社保结算」窗内
   16 键全可见、文案逐键吻合（结算/结算信息修改/关闭/费用清单/备注/保存/查询/提取上月工资/工资
   信息导入/保险补差明细/保险补缴明细/扣税明细/撤销结算清单/提交结算清单/删除费用结算）；
   保险差异说明=隐藏；结算信息维护=无此键（work/tddd_compute_live.png＋tddd_live_probe.json）。
4. 业务员实走（有数据域账号）：选单元→填工资所属年月→月费用结算→窗内 提取上月工资→结算→
   提交结算清单→费用清单窗（确认→TB96 生成；撤销→垫付/清欠门）→删除费用结算=TC93 物理删。
新（8080 /?tab=salary）：
1. 结算确认/取消结算两钮（结算单元下拉+费用年月+工资年月+次第）。
2. tddg 标签：下载模板→导入 Excel→提交→工资行网格→审核通过（e2e_import_sys §9 可复跑）。

## ⑦ 覆盖映射（核销 R 号清单——全列，册文判定已齐，本项汇编核销）

| R号 | 册:行 | 判定（册文原判） |
|---|---|---|
| R059 | 04:35 | 一致（怪癖忠实）——工资一段式导入 tc95_bp 53 列（旧锚 tddd_dialog_imp doImport） |
| R123 | 07:24 | 一致——险金计算引擎（PRC_费用结算 body 调） |
| R124 | 07:26 | 一致（bc09 腿B 全列 diff）——结算主过程 |
| R125 | 07:27 | 一致（已确认门）——撤销结算 |
| R126 | 07:28 | 一致（bc09 腿A）——提取上月工资 |
| R127 | 07:30 | 一致（垫付/清欠双门）——费用清单撤销 |
| R128 | 07:31 | 一致（桥单 144 改接后）——结算确认（改接后=活跃键） |
| R129 | 07:32 | 一致（改接后；孤儿对 CANCLESALARYCOMPUTE 保留性报错语义随改接归档）——取消结算 |
| R138 | 07:126 | 一致——清单头生成（TB96） |
| R139 | 07:127 | 一致——个人清欠（TB9A） |
| R140 | 07:128 | 一致——撤销双门（分支逻辑） |
| R141 | 07:129 | 一致（物理删挂账，发现 9）——撤销反向清 |
| R142 | 07:130 | 一致（bc09 腿E :316-320）——撤销结算门 |
| R163 | 08:60 | 一致——tc95_bp 注册行（旧锚 tddd_dialog_imp.js:20） |

差异行（非盘点表行，随本项列存）：04:33 费用结算确认=有意差异（发现 1 孤儿对→桥单 144 改接闭环，
即 R128）；04:34 费用结算取消=有意差异（发现 1/2/3→改接归档）；07:29 费用清单确认=结构性修正一致
（发现 5，proc 级在案，前端面缺=P13）。
**00-总表勘正申报**：I028 行原 R 列「R058、…、R162」两号错挂——R058=04:32 工资核对提交（tddg
doCommit→PRC_COMMIT_TC93，非本页通道）；R162=08:59 tb99_bp（发票导入 tdlb 通道）；本页真集=
R059＋R123-R129＋R138-R142＋R163（含改接后 R128/R129 两行原列遗漏）。已在 00-总表就地改。

## ⑧ 验收记录（留白）＋完备判据自查

- **运行时一证（2026-12-07，8091 活探针，只读纪律）**：主面 4/4 键活＋标签实读逐键一致；
  compute 弹窗 16/16 键枚举＋文案逐键吻合＋jsid_bxsm hidden_confirmed＋jsid_mod/jsid_comfirm
  absent_confirmed（work/tddd_live_probe.json＋tddd_live.png＋tddd_compute_live.png；探针脚本
  work/probe_tddd_live.py；jiaq 名下 0 行故走 doConfirm :236-254 同形状 DialogUtil 直呼，真键
  37182/58202/202611——PG 同步库 tc93 该单元月 1694 行）。**静态锚＋运行时一证双证齐。**
- 完备判据：②键数=旧实文 grep（cont=4/compute=18=16键+2非键/imp=4/dialog=5=3键+2非键/sm=9/
  bz=3/view5=2/view2=8/view1-4 只读件族）↔③.9 逐键闭合 ✓；活/死双证（connect 实文 15＋隐藏 1
  ＋注释死 2＋零元素 1＋零 opener 2，均 file:line）✓；proc 十二路在册实查（活 jar /proc 212 项）
  ✓；R 行 14 全列＋差异行 3 存档（⑦）✓；**③.9 出生即带＋双向闭合**（177 任务1；182 验收指定）
  ✓。验收记录留白待指导方。
