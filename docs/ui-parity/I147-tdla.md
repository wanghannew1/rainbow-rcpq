> 【327 批整理注记 2026-12-10】本文所引历史脚本（scripts/ 下 e2e_bc*/probe_ddcp*/probe_write*/w*_smoke·norm*/census*/norm281*/uat_* 族）与历史批盘档（work/ddcp257~ddcp321 系·含 _auto）已于 327 整理批挪入 `work/backup_tidy_20261210/`（原相对路径镜像保留·全程零删除·映射表 `work/ddcp327/327_move_plan.tsv`）；六绿脚本、scripts/db|replay、work/ddcp305|ddcp323 及种子迁移数据族留原位未动。按原路径经映射可溯。

# I147-tdla 工资发放 — 全键级册（B1 第 25 份）

> 页身份：人才派遣管理→资金管理→工资发放｜旧页 `td/l/a/tdla_cont.jsp`（cont js 616 行·无自有弹窗〔费用清单弹窗跨域复用 td/d/ae〕·ds 2）
> 判定：**未接（整页）×后端零接**〔**309 批随记＝已接整页实施摘池**〔tdla 独立 Vue 页＋六写键 verbatim＋/wb/tdla-bank-export＋TC8M 状态机·probe309 23/23＋ui309 21/21·回执 310·本判定为 207-305 史态勿删史〕〕——查询腿路由在册（REQ-1b677bd855594c22a9ab43cf36d1fa4e·interactions.json :6476〔**309 批勘正**＝本册旧书 :6488 系陈旧锚·annotation 级勿删史·单 309 书 :6476 为准〕·type Q·tc8mStore 族·**无页面挂**＝query.js :324 未接线名单「财务域 8 页☠」tdla 之首〔079+081, 152 更新〕）；消费面 proc `PKG_财务.PRC_工资提交_批量` **全仓零移植**（rcpq-service Kotlin＋interactions.json procName 双 grep 零命中·2026-12-07 实扫）＝比 I001-tdna「后端半接」更深一档——过程面也未移植。〔**303 批勘正：该注记陈旧如实勘正勿删史**——PRC_工资提交_批量 已于 281 批 I033-tddae P6/P7 底座移植入 src（TdSettleMisc.kt :667/:782-:785 procName 注册·五支 flag'1'/'2'/'3'/'4'/'5' 全移植·salary.js :1032 flag'1'/'2' 真消费）＝本册缺口收敛为**纯 UI 页面级**（tdla 整页面·proc 前置已解·'3'/'4'/'5' 财务侧三态同支在册候本册补面直用）〕PKG_财务＝INVALID 整包（铁律 1 2026-11-11 在册）→补面按「忠实报错＋可用重建」双轨；运行时证据=页面级＋库状态级（二期03卷 §11-12 实测 DOM＋代码级·flag 3/4/5 三态语义·TC8M 状态机·库内 ATC8M3×ATC8M4 分布）＋同包页面层复核（卷50 发票族实弹 7/7）＋装载级（卷64 :11 td/l 十页装载✓·:24「整包编译失败类页面死亡在装载级全面证伪」），**过程级写入重放未见**→隔离月对拍必列
> 写表金额状态高危档：flag='3' UPDATE TC8M ATC8M4='1'+ATC8M5=ATC8M5+1／flag='4' ATC8M3 '1'→'2'＋经办七件套／flag='5' ATC8M3 '2'→'1'（WHERE 限 ATC8M3='2'）——语义逐字钉于 §二
> worklist 顺位第 21 位｜n=2：R066/R071（核销见 §七：**两行已裁准摘除＝错吸第十三例〔208 验收裁准·209 批标注式〕**·真身=tddg 工资导入审核域非 tdla·**309 批办结＝挂面 strike＋勘误括注引单 309**）

## 一、三证合一

| 证 | 实文 |
|---|---|
| ①旧菜单树/角色清单 | 二期《03-资金管理.md》:21（tdla 行·8 键 TC8M/TC93）＋:175-192 §11「工资发放 [实测 DOM+代码级]」（查询固定 atc8m3>='1'✅／银行报盘✅＝isempty+bbb002 双守卫＋9 银行模板＋flag'3' ATC8M4='1'+ATC8M5+1／批量报盘✅／确认发放✅＝flag'4' ATC8M3 '1'→'2'＋经办七件套／取消发放✅＝flag'5' '2'→'1' WHERE 限／批量确认/取消✅／费用清单链接🔍＝tddae_dialog 复用·:192「财务侧发放闭环后半段（生成/提交在前一页 §12）」）＋:192 TC8M 状态机（ATC8M3 0 待确认→1 确认可发放→2 已发放·ATC8M4 0 待导出/1 已导出·ATC8M5 导出次数）＋:193 银行模板 9 家＋「≈300 行复制粘贴·仅吉林银行列标题两种变体」＋:210 §13 过程存在性（PKG_财务 13 过程全在·PRC_工资提交_批量 体:1324 spec:68）＋《角色界面清单/财务管理.md》:210-226（tdla 页全录·健康度「◻ 服务层存活·卷11 曾判死(依据=包 INVALID, 卷34/53 已复活)·装载复测✓(卷64)」·TC8M 39 列·条件 9 字段·6 键·按键→接口 7 行〔6 键全挂 REQ-1b677bd8＋proc PKG_财务.PRC_工资提交_批量→ProcedureService〕·子页面「JS 打开→/pages/td/d/ae/tddae_dialog.jsp」）＋写入重放战役《45-健康度回标.md》:10（整包命中 PKG_财务＝卷11 判死依据）＋《64-待复测20页装载批量.md》:11（tdla 在 td/l 零自定义族 10 装载✓名单） |
| ②DS rowSetName | tc8mStore.ds.js:17＋tc8mStore_1.ds.js:17→`baseDB.T.TC8M`（td/l/a 目录 ds 全 2 件·主面网格挂 tc8mStore_1） |
| ③cont.js 实挂 | tdla_cont.js:52 `REQ-1b677bd855594c22a9ab43cf36d1fa4e`（doQuery·registry IN interactions.json :6476〔309 批勘正＝旧书 :6488 陈旧锚勿删史·单 309〕·type Q·LemisBusinessMgrPoJo.query·stores [tc8mStore, tc8mStore_1]）＋proc 六锚：:292/:318/:344/:531/:562/:593 `PKG_财务.PRC_工资提交_批量`（doExpot 尾/doCom/doCancel/doExpotPl/doComPl/doCancelPl·mode "3"/"4"/"5" 三态）；新侧 **零页面**（query.js :324 未接线名单「财务域 8 页☠(tdla 工资发放/tdlc 可发确认/…——卷45 BROKEN)」tdla 之首·全仓 procName 零移植） |

双副本：`pages/td/l/a/` 4 文件（cont js/jsp＋tc8mStore 族 2 ds）vs `lemis/pages/td/l/a/` **全 IDENTICAL**（cmp 逐文件 0 diff·0 missing·2026-12-07 实测）。

## 二、键级（主面 6 写键＋费用清单弹窗链接＋查询/重置）

| 键 | 旧行为（旧源实文） | 新行为（新源） | 判定 |
|---|---|---|---|
| 银行报盘 btn_exp_bank（:7 connect→doExpot·JSP :130 label「银行报盘」） | doExpot :116-310：选行校验「请选择工资信息」(:119)→**isempty>0「含有没有银行账号的人员，无法导出」**(:129-132)→**bbb002 空「发放银行未填写，请先在结算单元中维护发放银行」**(:133-136)→注释死旧分支块 :137-169→**彩虹段 aaa030 三分支**(:170-285·'1'彩虹/:209-246 '2'其他/:247-285 默认·每段 9 银行 if-else 链 BBB002 首两位 01吉林/02建/03交通/07春城/06农/08九台/05中/09公主岭/else 工商04·hql 从 tc93 aae214='1'+atc937+atc931+atb930 定位·F_GET_AAA103('BBB002',bbb002) 联行行号·吉林银行列标题两种变体「序号,账户,户名,金额,跨行标识,行名,联行行号,摘要,备注」vs「收款人账户,收款人姓名,金额」)→specialExport2 导出 xls(:286-289)→**`PKG_财务.PRC_工资提交_批量` [atc8m0, "3", aae011]**(:291-309·flag'3'＝UPDATE TC8M ATC8M4='1'+ATC8M5=ATC8M5+1〔二期03卷 §11 亲读〕·成功无 alert·doQuery :307)＝**报盘即提交** | **新侧无**（整页面缺） | **缺口（并入 P3）** |
| 银行批量报盘 btn_exp_bank_pl（:8→doExpotPl·JSP :131 label「银行批量报盘」） | doExpotPl :363-554：多选循环每行 specialExport2(:367-529·内部注释死 tc8m join 旧块 :491-523·atc8m0_ 前导空格逗号拼串 :366/:375)→**同 proc [atc8m0_拼串, "3", aae011]**(:531-549·「导出成功，请另存导出excel！」onComplete:doQuery :545-547)；未选「请至少选择一条数据!」:551 | **新侧无** | **缺口（并入 P3）** |
| 确认发放 jsid_com（:10→doCom·JSP :137 label「确认发放」） | doCom :311-336：选行校验「请选择一条工资信息」(:314)→**同 proc [atc8m0, "4", aae011]**(:317-335·flag'4'＝UPDATE TC8M ATC8M3 '1'→'2'＋AAE111/117/136/119/120/122 经办七件套〔二期03卷 §11〕·「操作成功！」:330-332·doQuery :333) | **新侧无** | **缺口（并入 P3）** |
| 取消发放 jsid_cancel（:11→doCancel·JSP :138 label「取消发放」） | doCancel :337-362：**同 proc [atc8m0, "5", aae011]**(:343-361·flag'5'＝ATC8M3 '2'→'1' WHERE 限 ATC8M3='2'〔二期03卷 §11〕·「操作成功！」+doQuery) | **新侧无** | **缺口（并入 P3）** |
| 批量确认发放 jsid_com_pl（:12→doComPl·JSP :139 label「批量确认发放」） | doComPl :555-585：多选拼串→**同 proc [拼串, "4", aae011]**(:562-580)·「操作成功！」onComplete:doQuery | **新侧无** | **缺口（并入 P3）** |
| 批量取消发放 jsid_cancel_pl（:13→doCancelPl·JSP :140 label「批量取消发放」） | doCancelPl :586-616：多选拼串→**同 proc [拼串, "5", aae011]**(:593-611)·「操作成功！」onComplete:doQuery | **新侧无** | **缺口（并入 P3）** |
| 行内费用清单链接（doFormatter :85-88 蓝链＋openDialog :89-115） | openDialog :89-115：取行 atb930/atb931/atc931/atc937→DialogUtil.showDialog **`td/d/ae/tddae_dialog.jsp`**（title「费用清单」·dialogData 10 字段 atb930/atb931/atc931/atc932/atc937/**atb90y:"1"**/aae002/**aab00e:"1"**/aae002_l/money:"0"·:95-111）＝**员工管理域费用清单弹窗跨域复用**（角色清单 :226「子页面: JS 打开→tddae_dialog.jsp」） | **新侧无**（费用清单新侧对应面=tb96 钻取族〔I044 tb96 腿/I002 view8/9〕·跨域复用弹窗并入 P3 组成件·**309 批翻案＝死面不搬**〔doFormatter :85-88/openDialog :89-115 锚 sed 亲验无漂移·tdla_cont.jsp 全卷 grep formatter/openDialog=0＝蓝链恒不渲染·openDialog 唯一调用点即死 formatter onclick〔cont.js :86〕＝挂线不存在·指导方裁定「认，准不搬」·循 303 批 I041 弹窗腿死面同形〕） | **缺口（并入 P3）→309 批翻案＝死面不搬照准**〔入 ⑥死缺陷组申报不占 P 行·回执 310 首行申报〕 |
| 查询 btn_query／重置 btn_reset（:5/:6→doQuery/doReset〔实为 resetForm〕·JSP :102「查询」/:103「重置」） | doQuery :37-60：validate「请校验必录项目！」(:57)→tc8mStore_1.createCondition(form_1) **「atc8m3>='1' order by aae036 desc」**(:49·表单默认 atc8m3='1'/atc8m4='0' :15-16)→**REQ-1b677bd8**(:52)；resetForm :73-84（form 复位＋tc8mStore addRow＋预置回填 :78-82＋doClearAa03Bz :83）；**:25 page_init 尾 doQuery() 自动执行＝只读**（浏览器装载 safe·探针口径） | **新侧无页面**（路由在册可即挂） | **缺口（并入 P3·查询腿路由在册＝P1）** |

条件域 8 字段（JSP :39-94 亲读）：aae136_b/e「经办日期从/至」(:39-48·>=/<+)＋atc8m3「工资状态」codelist(:51-54)＋atc8m4「工资导出状态」codelist(:59-62)＋**qs_atb931「结算单元名称」like(:65-68·connect 注释死 ：19-20＝死条件件)**＋jsid_aaa030_bz「险金户主键」QuickSearch qs_aa03(:71-74·popup 三列 险金户头名称/社保账号/公积金账号·doSelectAa03Bz :61-68/doClearAa03Bz :69-72)＋atc8g7「发放年月」(:79-82)＋atc931「工资所属年月」(:85-88)＋atc937「发放次数」codelist(:91-94)＝**8 字段 7 组**（aae136_b/e 区间对）。网格 39 列（角色清单 :214-218·atb931/atc931/atc8g7/atc937/atc8m4/atc8m5/bbb002/atc8m1/atc8m2/aaa031/aae019/aae036/atc8m3/aae219/aae236 等·JSP :110-126 实读 15 cell 起）。

⑥死缺陷组（申报不占 P 行）：①qs_atb931 两 connect 注释死（:19-20·结算单元 QuickSearch 死条件件）；②doQuery 注释死 con 拼串块（:39-51）；③doExpot 注释死旧 9 银行分支块（:137-169）＋doExpotPl 注释死 tc8m join 旧块（:491-523）＋doCom 成功弹窗注释块（:304-306）＝四块注释死代码；④**≈300 行银行模板复制粘贴三段**（:170-285 彩虹/:376-490 批量/:453-489·aaa030 三分支仅吉林银行列标题两变体·二期03卷 :193 亲读＝旧侧自身复制粘贴面·重写不搬注记＝收敛为服务端模板映射候选）；⑤**JS 拼 HQL 直入库执行**（specialExport2 hql 字符串拼接 :175 等＝注入面·旧侧自身风险面·二期03卷 :194「导出 HQL 直接在 JS 拼字符串，库内执行」——重写不搬注记·服务端导出候选〔309 批落位＝/wb/tdla-bank-export 服务端重建 27 支矩阵·如实申报〕）；⑥**费用清单弹窗链接列＝蓝链 formatter 零挂点死面**（doFormatter :85-88 定义在卷·tdla_cont.jsp 全卷 grep formatter/openDialog=0＝蓝链恒不渲染·openDialog :89-115 唯一调用点即死 formatter onclick〔cont.js :86〕＝挂线不存在·两锚 sed 亲读无漂移·**309 批翻案＝指导方裁定「认，准不搬」**·循 303 批 I041 弹窗腿死面同形·回执 310 首行申报）。

## 三、通道/REQ 表

| REQ | 旧挂载 | 新库 |
|---|---|---|
| REQ-1b677bd855594c22a9ab43cf36d1fa4e | doQuery :52（type Q·tc8mStore 族·「atc8m3>='1' order by aae036 desc」:49） | **IN registry :6476·网关路由在册**〔309 批勘正＝旧书 :6488 陈旧锚勿删史·单 309〕·**309 批已挂页面**＝tdla.js iquery 直击（store pin tc8mStore_1＋固定过滤 atc8m3 ge '1'＋sort aae036 desc）（query.js :324 tdla ☠ 之首＝可即挂候选〔当时态〕·PG tc8m 35640 行〔2026-12-07 实测·atc8m3='2' 已发放 24630〕） |
| proc PKG_财务.PRC_工资提交_批量 | 六写键 :292/:318/:344/:531/:562/:593（mode "3" 报盘/"4" 确认/"5" 取消·单选 atc8m0／多选前导空格逗号拼串） | **全仓零移植**（rcpq-service Kotlin procName＋interactions.json 双 grep 零命中·2026-12-07 实扫）；旧源 work/pkg_财务.sql 体:1324 spec:68（二期03卷 §13 :210 亲读·**PKG_财务 INVALID 整包**＝铁律 1 双轨）；**同 proc 双页消费＋在途申报在册**：tddae_cont.js:320 亦持同 proc（09册 :272·151 裁决③ tddae 判活）＝清册 池③ 在途备注「I033-tddae 在途申报——PKG_财务.PRC_工资提交_批量 未移植（212 清单无·081 双账定谳活 B 档）」——**I147 补面候 I033 侧 proc 先行**（同 I009 提交腿 archiveForTransfer「proc 先行批」先例·trans 银行报盘 8 分支导出同族依赖同注）〔**303 批勘正：proc 先行前置已解**＝281 批已移植（TdSettleMisc.kt :782-:785·五支全）·补面=纯 UI 级〕 |

弹窗面：tddae_dialog.jsp＝td/d/ae 域弹窗跨域复用（I147 无自有弹窗文件·dialogData 10 字段 :95-111）；新侧费用清单对应面=tb96 钻取族（I044/I002 在册）——补面时复用考据随 P3。

## 四、③.9 六类闭合（机械对点：计数行＝表行）

| # | 类 | 件 |
|---|---|---|
| P1 | ② | 查询腿网关路由在册（REQ-1b677bd8·interactions.json :6476〔309 批勘正＝旧书 :6488 陈旧锚勿删史〕·**无页面挂**＝query.js :324 tdla ☠ 之首→可即挂候选·＝tdna/tddae 三档梯度「路由在册无页面挂」同款·**309 批实现随记＝候选已兑现**〔tdla.js iquery 直击·不占池不入计数·回执 310〕） |
| P2 | ② | 查询条件域 8 字段 7 组（aae136_b/e 区间＋atc8m3/atc8m4/atc8g7/atc931/atc937 四码表件＋qs_atb931 死条件件＋jsid_aaa030_bz QuickSearch）→A45 条件件批候选·**309 批实现随记＝条件域 8 字段已随整页挂**〔tdla.js 条件域·不占池·回执 310〕 |
| P3 | ④ | tdla 整页面（6 写键〔银行报盘 2＋发放 4〕＋费用清单弹窗链接＋查询/重置·消费面 proc PRC_工资提交_批量 **后端零移植**·query.js :324 未接线名单在册→**池④强件·整页面级＋后端零接标注**·PKG_财务 INVALID 铁律 1 双轨＋隔离月 proc 级对拍必列·〔**303 批勘正**：「后端零移植」注记陈旧＝281 批 PRC_工资提交_批量 已移植入 src（TdSettleMisc.kt :782-:785）·本行缺口收敛为纯 UI 页面级〕·**309 批实施随记＝整页面落地摘池**〔tdla.js 独立 Vue 页＋六写键 verbatim＋/wb/tdla-bank-export 服务端 27 支矩阵＋TC8M 状态机三迁移 ui309 持久化亲测·probe309 23/23＋ui309 21/21·费用清单弹窗链接死面不搬＝指导方裁定照准·回执 310〕） |

计数行：①0＋②2＋③0＋④1＋⑤0＋⑥0＝**3 行**（3=3 ✓·⑥死组申报不占行）。

## 五、隔离月候选

1. PRC_工资提交_批量 过程级对拍（**候 I033 侧 proc 先行后执行**·**铁律 1 双轨前置**：同批次双跑 flag 3/4/5 三态·TC8M ATC8M3/4/5 逐列 diff＋经办七件套对拍·flag'5' WHERE 限 ATC8M3='2' 边界〔'1' 行取消应拒绝〕·INVALID 包体残骸 vs 库内 24630 已发放行状态机证据互证）。
2. 银行报盘导出面行集对拍（9 银行模板×aaa030 三段矩阵抽样·tc93 aae214='1' 过滤＋isempty/bbb002 双守卫文案逐字·**JS 拼 HQL 不搬＝服务端导出重建**·查 reset 行集「atc8m3>='1' order by aae036 desc」等价性）。
3. 查询腿即挂候选（REQ-1b677bd8 路由在册·tc8mStore 同 store 挂新页签·PG 35640 行实弹）＋费用清单弹窗复用对拍（tddae_dialog dialogData 10 字段 vs tb96 钻取族行集）。

## 六、运行时一证（在册实弹＋probe205 只读探针）

**在册实弹**：PG tc8m 35640 行（atc8m3='2' 已发放 24630·2026-12-07 psql 实测）＝TC8M 状态机全四象限在库（二期03卷 §12 时点 0/0=1078·0/1=7·1/1=9860·2/0=2913·2/1=21265→现 24630＝同步带入增量·发现 9 无碍）；健康度「装载复测✓(卷64)」（卷64 :11 td/l 十页名单 tdla 在册·:24 装载级证伪整包死亡判据）；卷50 发票族实弹 7/7＝同包（PKG_财务）页面层写通道复核可用（FP-01~07 ✅）；二期03卷 §11 [实测 DOM+代码级] 全键✅表在册。

probe205_live.json（写键全未点·**verdict=true**）：旧侧 8091 `/pages/td/l/a/tdla_cont.jsp` 浏览器装载（**:25 自动 doQuery＝只读 safe**·探针纪律：6 写键 jsid_com/jsid_cancel/jsid_com_pl/jsid_cancel_pl/btn_exp_bank/btn_exp_bank_pl 全不点）——主面 8 键 label 实拍全中 verbatim（btn_query「查询」/btn_reset「重置」/btn_exp_bank「银行报盘」/btn_exp_bank_pl「银行批量报盘」/jsid_com「确认发放」/jsid_cancel「取消发放」/jsid_com_pl「批量确认发放」/jsid_cancel_pl「批量取消发放」）＋**条件域 8 字段 label 全读**（aae136「经办日期从」/aae136_1「至」/atc8m3「工资状态」/atc8m4「工资导出状态」/atb931「结算单元名称」/aaa030「险金户主键」/atc8g7「发放年月」/atc931「工资所属年月」/atc937「发放次数」＝JSP :39-94 亲读互证）＋**typeof 七函数＋openDialog 全 function**（doQuery/doExpot/doExpotPl/doCom/doCancel/doComPl/doCancelPl/openDialog）＋**:25 自动 doQuery 装载实弹＝网格 12 行**（REQ-1b677bd8 旧侧查询腿通路运行时佐证）＋pageerrors 全程 0 条；新侧 8080：tdla 无页签（:324 ☠ 名单在册＝零面运行时实拍）。产物 work/probe205_live.json＋work/tdla_live.png。

## 七、R 核销与归属裁决（「单载 vs 回源」对照——新规第三执）

| R | 单载预设（207 指导单） | 回源实锚（盘点表原文行亲读＋册实文亲读） | 判 |
|---|---|---|---|
| R066 | ~~挂 I147-tdla~~〔**309 批摘除办结**＝错吸第十三例〔208 验收裁准·209 批落册·真身=I027-tddg 补挂在册 00-总表 I027 R 列·勘误括注引单 309〕〕 | 盘点表 :77 `｜R066｜工资域(04)｜:135｜一致｜COMMIT_TC93 80% 门＋SALARYCOMPUTE_SH＋ATC93P='0'＋ACE10A='1'（body:57…｜分支逻辑｜批2｜`→04册《04-工资域链.md》:135 表行4＝「COMMIT_TC93 80% 门＋SALARYCOMPUTE_SH＋ATC93P='0'＋ACE10A='1'（body:5719-5771）｜同构三段（TdbpImportCases.kt:2554-2592）｜一致」＝**真身=PKG_IMP.PRC_COMMIT_TC93 工资导入提交门**（tddg_cont.js:107〔＝R058 同 proc〕＋salary.js:52 直调在册·I027-tddg 域）——**≠tdla**（tdla 消费 proc=PKG_财务.PRC_工资提交_批量·包域不同〔PKG_IMP vs PKG_财务〕·页面域不同〔tddg 派遣费用管理 vs tdla 资金管理〕） | **已裁准＝错吸第十三例（208 验收裁准·209 批标注式改判）**（原「摘除候裁」作废——与 R071 两行一组·补挂 I027-tddg 已落地〔00-总表 I027 R 列 208 验收裁准补挂·R058 同 proc COMMIT_TC93 真身互洽〕） |
| R071 | ~~挂 I147-tdla~~〔**309 批摘除办结**＝错吸第十三例〔208 验收裁准·209 批落册·真身=I027-tddg 补挂在册 00-总表 I027 R 列·勘误括注引单 309〕〕 | 盘点表 :82 `｜R071｜工资域(04)｜:143｜一致｜审核七列=ATC93P='0'＋AAE211/217/236=SYSDATE＋AAE219/220/222（PROCEDURE_…｜写表金额状态｜批1｜`→04册 :143 表行12＝「审核七列=ATC93P='0'＋AAE211/217/236=SYSDATE＋AAE219/220/222（PROCEDURE_PRC_SALARYCOMPUTE_SH.sql:176-187）｜salaryComputeSh 同构（TdWageCases.kt:139-151）；e2e_bc62_wage.py:135-146 黄金对照｜一致」＝**真身=PRC_SALARYCOMPUTE_SH 审核链**（表行 11 同段：TC93_PASS 拆逗号串逐件→SALARYCOMPUTE_SH＝PKG_工资发放 body:1172-1208↔TdWageCases.kt:154-179＝tddg 弹窗审核/salary.js ③ tab `PRC_TC93_PASS` 域〔salary.js:157 直调在册〕·I027 判定已接面）——**≠tdla**（tdla 六写键 proc≠SALARYCOMPUTE_SH·域归属同上） | **已裁准＝错吸第十三例（208 验收裁准·209 批标注式改判）**（同上组·补挂 I027-tddg 已落地〔00-总表 I027 R 列〕） |

**单载 vs 回源结论**：两行全已裁准摘除（208 验收·209 批落册）·**错吸第十三例**（真身=tddg 工资导入审核域·04册 对照表行 4/12·与 R105 第十二例〔本批 I144 侧〕同批连环——**祸因=worklist 就近归属＋「工资域」册号粗粒度**：04册 对照表 13 行跨 tddb/tddg/salary/结算多页域，R 行按册号就近挂单载页而未回源到行内 proc/页面域）。防复发：R 行回源必核**行内 proc 名＋旧挂载页路径**两元（本批两案同一教训·与回执 117 新规互补）。

## 八、复测指引与探针产物

- 探针脚本 work/probe205_live.py（tdla＋tdlv 双页＋新侧 8080 query lv 页签）；产物 probe205_live.json＋截图，work/ 归属本批新名无覆写。
- P3 补面与 proc 级对拍候选见 §五.1/§五.2/§五.3；R066/R071 已裁准（208 验收·209 批落册）——I027 侧补挂已落地〔00-总表 I027 R 列〕。
- **309 批实施与复测在档**：P3 已实施摘池（单 309 独立波·回执 310）＝tdla.js 独立 Vue 页＋六写键 verbatim＋/wb/tdla-bank-export 服务端 27 支矩阵＋TC8M 状态机三迁移（ATC8M3×ATC8M4×ATC8M5）ui309 真点击持久化亲测；probe309 23/23＋ui309 21/21＋smoke_fee283 46/46＋e2e_business 24/24＋e2e_import_sys 112/112＋api_coverage 全 PASS（四绿全鲜·盘档 work/ddcp309/）；净发现如实申报＝①aae136 timestamp 上限 lt 次日界（probe R4 实证·旧 '<+' 同义）②码表 codeItems 非 reactive UI 级缺陷修复（勘A 课·API 探针盲区）③确认后行退出默认视图＝旧同款 face 非缺陷④bbb002 NULL 路径走守卫门＝微项差异⑤下载 toast 形制差异〔旧 window.open vs 新 blob a.download〕；费用清单弹窗链接死面不搬＝指导方裁定照准（⑥组申报·回执 310 首行）；R066/R071 挂面 strike 办结（§七）。
