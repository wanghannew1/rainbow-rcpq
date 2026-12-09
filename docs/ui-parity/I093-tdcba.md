# I093-tdcba 市医保月转款情况 — 全键级册（B1 第 28 份）

> 页身份：人才派遣管理→员工异动/补退费管理→市医保月转款情况｜旧页 `td/c/ba/tdcba_cont.jsp`（cont js 234 行·jsp 133 行·ds 7〔JSP 载 5＋目录另存死 ds 2〕）
> 判定：**已接（主体四腿：生成腿＋确认腿双 proc 同名直调＋汇总/明细读腿通路替换）×真缺口＝tab1 保险差异说明查询面**（jsid_query_sb→tc07_listStore TC07_LIST「comm_2 is not null」条件族→新侧零读端点→**池②**·I120 P6 主页查询整页同族先例）×打印腿＝台账 **A22/C6 已收编**（「转款汇总」doPrint reportId=a96e2fdd…＝挂账候二阶段 D7·维持 11册 :39 A3/R241 判语「打印缺=有意差异」·池①精化候选申报勿径改）〔299 批回执 300：②P4 tab1 保险差异说明查询面整腿已实施摘池·转款汇总键 a96e2fdd 挂账维持〕
> worklist 顺位第 24 位｜n=2：R241/R257（核销见 §七：**两行亲验保留零错吸**——错吸止连于第十四例）

## 一、三证合一

| 证 | 实文 |
|---|---|
| ①旧菜单树/角色清单+册卷 | 《角色界面清单/派遣市医保.md》**:182-213**（tdcba 节全录·:184 页面行·健康度「**◻ 服务层存活·卷11 曾判死(依据=包 INVALID, 卷34/53 已复活)·装载复测✓(卷64)**」·:188 涉及表 TC07_LIST, TJ0C1·:190 条件 3 字段〔aae002 业务年月/aaa031 险金户头名称/aaa021 区划名称〕·:192-193 结果列表 tc07_listStore→TC07_LIST 21 列＋tj0c1Store→TJ0C1 34 列·:195 按键「查询｜重置｜生成转款汇总｜转款汇总｜转款确认」·:199-204 按键→接口五条全录〔含死键 jsid_query→REQ-745fa7f6 亦在册＝清单兼收死挂如实记〕）＋11册《11-市医保与专项.md》**:39**（A3「medical 市医保月情况 (TJ0C)＋月转款确认｜td/c/ba/tdcba_cont.jsp｜00-总览.md:18(#8)＋02-市医保组.md:49-52｜TJ0C1｜tdcba_cont.js:59-77(确认'TJ0C':60)/:80-105(doCreate2)/:131(打印)/:41(REQ-c8cef43e…)｜一致(通路替换)；打印缺=有意差异」＝R241 母锚）＋11册 :377-384（§13 表行1-6·表行1「六险种月情况重建…rebuild()→同包同名 proc 四参一致」/表行3「月转款确认…同 proc+tabname 参数＝R257 锚」/表行4「确认键摆放＝有意差异(摆位, 过程行为同)」/表行5-6 应缴费族） |
| ②DS rowSetName | JSP 载 5（:18 tj0c1Store→`TJ0C1`·:19-20 tc9w_bp04Store/​tc9w_bp04Store_1→`TC9W_BP04`×2〔**死 ds**＝JSP 加载无 DOM 挂·⑥③〕·:21 tj0aStore_form→`TJ0A`〔form_1 binding :31〕·:22 tc07_listStore→`TC07_LIST`〔grid_1 :75〕）＋目录另存 2 死 ds（tj0a1Store→`TJ0A1`/tj0aStore_grid→`TJ0A`·**JSP 不加载**＝⑥⑥）；grid_2→tj0c1Store（:93） |
| ③cont.js 实挂 | tdcba_cont.js **:41** `REQ-c8cef43ed596431c83ede5d7aa96d0b7`（tabButtonEvent→tj0c1Store·registry IN :8031·type Q）＋**:159** 同 REQ（doQuerySb→tc07_listStore）＋**:59** proc `" PKG_派遣保险月情况.PRC_月转款确认"`（**前置空格**·doConfirm1）＋**:88** proc `"PKG_派遣保险月情况.PRC_市医保月情况"`（doCreate2 :80·无空格＝同文件两写键空格不一致如实记·**211 勘误 k：原 :81 系函数体内 proc 赋值行漂·cat -n 铁证 proName 实锚 :88**）＋**:219** REQ-745fa7f6（doQuery·**死挂**＝⑥①） |

双副本：`pages/td/c/ba/` 9 文件（cont js/jsp＋7 ds）vs `lemis/pages/td/c/ba/` **全 IDENTICAL**（cmp 逐文件 0 diff·0 missing·2026-12-07 实测）。

## 二、键级（主体四腿＋tab1 查询/重置＋打印）

| 键/腿 | 旧行为（旧源实文） | 新行为（新源） | 判定 |
|---|---|---|---|
| 生成转款汇总 jsid_create2→doCreate2（:80-107） | proc `"PKG_派遣保险月情况.PRC_市医保月情况"` 四参 [aae002, aaa020, aaa030, aae011]→「市医保月情况生成成功！」(:96-100) | **已接**：yue.js rebuild :49-58（api.proc("PKG_派遣保险月情况."+L.proc, 四参同款 :54-55)·skipped/重建完成 log :56-57）↔Yueqk3Cases.kt **:256** procName＋ybYue **:37-68**：三守卫 verbatim（:42「参保地区划信息不正确」/:45「险金户头信息不正确」/:50「经办人信息不正确」）＋减员守卫 :57 `if(!sheng)`「不符合条件，原因是存在参保人员合同减员信息未审核」（**忠实注**：市医保入口有·省医保入口没有↔旧源 :1159-1175 有/:315 段无）＋已确认静默 :58-61（AAEZZZ='1' count>0→skipped「已确认月份不重建」↔旧源 :1181-1190 静默 RETURN）＋DELETE-INSERT :62-63↔旧源 :1191-1198＋委托转款情况 :1210-1551（INSERT TJ0C :1400/:1537·TJ0C1 :1350/:1485·AAEZZZ:='0' :1389/:1528·**单元 37664 硬编码排除忠实** :66-68↔旧源同款） | **一致（①·文案语义注记「生成转款汇总↔重建」＝I107 先例同款）** |
| 转款确认 jsid_confirm1→doConfirm1（:51-79） | proc `" PKG_派遣保险月情况.PRC_月转款确认"`（:59 前置空格）paraIn=['TJ0C', aae002, aaa020, aaa030_bz, aae011]→「月转款确认成功！」(:74-78)→doQuerySb 刷新 | **已接**：yue.js confirm :86-97（**:89-90 新加 ElMessageBox.confirm**「月转款确认将把…置「已确认」(AAEZZZ='1', 已确认月重建将静默跳过), 确认?」＝**纯前端防呆·不观数据行为**〔候裁台账收编〕＋:91-92 api.proc 同名五参〔tabname=L.tab='TJ0C'〕＋:185 按钮 v-if="!cur().tj06"）↔YueqkCases.kt **:245** procName＋queRen **:200-225**（tabname trim uppercase 白名单 :211→TJ0A-F 六分支·主表 AAEZZZ='1'＋经办六件套 AAE111/117/136=SYSDATE/119/120/122＋明细 TJ0x1 AAE013='1'↔旧源 work/pkg_yueqian_full.sql **:4020-4185** 亲读：经办人守卫「经办人信息不正确」:4029-4039＋TJ0C 分支 :4109-4128＋五分支注释死差异说明调用 :4117-4127 族·TJ0F 无注释块 :4172-4184＝全形状忠实） | **一致（①·确认防呆注记）** |
| 汇总/明细读腿（tabButtonEvent :23-50·tab2 激活→:41 REQ-c8cef43e→tj0c1Store→grid_2 24 列） | tab2「人员明细信息」：条件 aae002/aaa030/aaa020→tj0c1Store **REQ-c8cef43e**（:41·type Q）→grid_2（jsp :93·TJ0C1 明细）·else「请校验必录项目！」(:47) | **通路替换**：/wb/yue/main（YueViewController.kt **:24-33**·tabs map :18-21 TJ0A-F→(main,detail)·TJ0C 汇总行）＋/wb/yue/detail（row-click 带出·yue.js :78-84/:80）＝等价改写（台账不收编口径·读腿实弹见 §六） | **一致（①·通路替换）** |
| 查询/重置（tab1 保险差异说明）jsid_query_sb/jsid_reset_sb→doQuerySb :135-167/doResetSb :168-180 | doQuerySb：condition `" comm_2 is not null "`＋**aae003**＋aaa030＋**aaa110**（:140-**155**〔211 勘误 k：aaa110 拼接实锚含 :155·原 :140-152 截断〕·**注意旧条件列与 tab2 腿错位：aae003≠aae002/aaa110≠aaa020**）→tc07_listStore REQ-c8cef43e（:159）→grid_1（jsp :75·TC07_LIST·fixed atb931/aac002/aac003＋header aaa111/aaa031/**comm_2 900px**）；doResetSb 清条件 | **新侧零读端点＝真缺口**（TC07_LIST 读端点全仓 grep 零命中·PG tc07_list **1739 行**在册 2026-12-07 psql 实测）→**池②**（I120 P6 主页查询整页同族先例·comm_2 医保补退说明差异说明面） | **缺口（② P4·池②）** |
| 转款汇总（打印）jsid_export→doPrint（:108-134） | reportUrl `/Report-ResultAction.do?reportId=a96e2fdd-0dd0-4665-a47f-d1f437e8122e`＋atj000='1'（**:130-131**〔211 勘误 k：原 :131-134 行漂·cat -n 铁证〕）·**:117-128 三段必选校验注释死**（「请先录入业务年月/请先选择区划名称/请先选择险金户头名称！」＝⑥⑤·校验残迹） | **新侧无打印键**＝台账 **A22/C6 已收编**（「tdcba doPrint a96e2fdd…」A22 行文直书·挂账候二阶段 D7·回执 156 裁决不发新单）·**池①精化候选申报勿径改**（维持 R241 判语「打印缺=有意差异」） | **有意差异（⑤·已收编）** |

条件域 3 字段（form_1 binding tj0aStore_form·jsp :31 起·probe206 实拍）：aae002 业务年月/aaa031 险金户头名称（qs_aa03 QuickSearch）/aaa021 区划名称（tree lemis_tree_region）＝3 件（resetForm :181-191 预置 aaa020=220100000000 吉林省长春市＋aaa030_bz=彩虹＋addRow() 无参·page_init :2-22 预置＝**装载 safe**）。

⑥死缺陷组（申报不占 P 行）：①doQuery/doReset 注释死 connect（**:11-12**）＋grid_3 点击死（**:13**）＋**form_2/grid_3 JSP 本就不存在**（doQuery 若被调必 ReferenceError·doQuery :205-227 引 form_2/tc9w_bp04Store/REQ-745fa7f6 :219/grid_3＝**双死挂不可达**）；②tc9w_bp04Store×2 ds 死文件（JSP :19-20 加载无 DOM 挂·⑥③）＋tj0a1Store/tj0aStore_grid 非加载死 ds 2 件（⑥⑥·目录在 JSP 不载）；③REQ-745fa7f6 死挂（registry :8061 在册·新侧 0 命中）＋REQ-305fd3dea2044c31b239e3ec8b89623c（registry :8046·type Q·method **update**·**在册无前端挂**＝通路在册零键如实记）；④doPrint 三段必选校验注释死（:117-128·⑥⑤见上表）；⑤tabButtonEvent 注释 aae003/nextMonth 双月查询（:29-31·旧侧开发残迹）＋page_init 注释预设块（:19-20）。

## 三、通道/REQ 表

| REQ/proc | 旧挂载 | 新库 |
|---|---|---|
| REQ-c8cef43ed596431c83ede5d7aa96d0b7 | tabButtonEvent :41（tj0c1Store 明细）＋doQuerySb :159（tc07_listStore 差异说明）·type Q 双 store 族 | **IN registry :8031**·明细腿＝通路替换（/wb/yue/main+detail）；**tab1 腿新侧零挂**（tc07_list 读端点零命中＝本册真缺口 P4） |
| proc PKG_派遣保险月情况.PRC_市医保月情况 | doCreate2 :80·proName :88 四参〔211 勘误 k 行号精化〕 | **已移植**：Yueqk3Cases.kt :256（ybYue :37-68 全守卫+重建+37664 排除）＋yue.js rebuild :49-58 直调 |
| proc PKG_派遣保险月情况.PRC_月转款确认 | doConfirm1 :59 五参 ['TJ0C',…] | **已移植**：YueqkCases.kt :245（queRen :200-225 白名单六分支）＋yue.js confirm :91-92 直调（:185 tj06 排除） |
| REQ-745fa7f6437847ddb4f1cc1687bac26c | doQuery :219（死） | **死挂**（registry :8061 在册·form_2/grid_3 不存在＝⑥①·新侧 0 命中＝不搬如实注记） |
| REQ-305fd3dea2044c31b239e3ec8b89623c | **无旧前端挂**（registry :8046·method update） | **通路在册零键**（同 I144 REQ-e192f58b 形态如实记·候补面排查） |

**同步表口径注记**：TJ0C/TJ0C1/TC07_LIST＝旧库原始同步表族（PG 侧只读·月情况重建过程每写 TJ0C/C1＝与每日全量同步并存的一阶段既定语义·过程重建写同步表＝bp 族全量同步口径 2026-11-26 勘正同案语境）——隔离月对拍列 §五.3。

## 四、③.9 六类闭合（机械对点：计数行＝表行）

| # | 类 | 件 |
|---|---|---|
| P1 | ① | 生成腿已接：jsid_create2→PRC_市医保月情况↔yue.js rebuild :49-58＋Yueqk3Cases :256/:37-68（三守卫+减员守卫+已确认静默+DELETE-INSERT+37664 排除全忠实·旧源 :1127-1208/:1210-1551 双源亲读·**已接面**） |
| P2 | ① | 确认腿已接：jsid_confirm1→PRC_月转款确认'TJ0C'↔yue.js confirm :86-97＋YueqkCases :245/:200-225（白名单六分支+经办六件套+明细 AAE013·旧源 :4020-4185 亲读·**已接面**·新加 confirm 防呆注记） |
| P3 | ① | 汇总/明细读腿通路替换：tabButtonEvent grid_2/tj0c1Store↔/wb/yue/main+detail（YueViewController :24-33·**已接面**·probe206/11册 §13 表行3 实弹语境） |
| P4 | ② | tab1 保险差异说明查询面整腿：jsid_query_sb→TC07_LIST「comm_2 is not null」+aae003+aaa030+aaa110 条件族＋grid_1（comm_2 900px 列）＋doResetSb→**新侧零读端点**（PG tc07_list 1739 行在册）→**池②**（旧条件列错位 aae003/aaa110 如实随迁＝补面时按列语义勘正候选·与业务确认）→**已实施候验**（299 批摘池·清册 P4 行随动＝sbQuery 读腿 REQ-c8cef43e tc07_listStore＋comm_2 nn 谓词＋错位列照抄如实申报·转款汇总键 a96e2fdd 挂账维持） |
| P5 | ⑤ | 打印腿「转款汇总」doPrint a96e2fdd＝**台账 A22/C6 已收编**（挂账候二阶段 D7·池①精化候选申报勿径改） |
| P6 | ⑤ | 确认防呆新增：yue.js :89-90 ElMessageBox.confirm（旧 doConfirm1 无弹窗直发 proc）＝**纯前端防呆·不观数据行为·候裁台账收编**（现行 85 条不含·勿径改台账）；同族注记：确认键摆位=11册 §13 表行4 已裁「有意差异(摆位, 过程行为同)」不重复立行 |

计数行：①3＋②1＋③0＋④0＋⑤2＋⑥0＝**6 行**（6=6 ✓·立档 1 行＝仅 P4②池·①已接面不立档·⑤已收编/候裁不立档·⑥死组申报不占行）。

## 五、隔离月候选

1. 生成腿 proc 级对拍：同月同户头同区划 PRC_市医保月情况 重建 TJ0C/TJ0C1 逐列 diff（三守卫+减员守卫逐条触发＋已确认月静默跳过＋37664 单元排除＋AAEZZZ='0' 初值＋经险金引擎金额列对拍）。
2. 确认腿对拍：'TJ0C' 白名单确认后 TJ0C.AAEZZZ/'1'＋经办六件套逐列＋TJ0C1.AAE013='1'（envelope 同形性＋五分支注释死差异说明不触发验证）。
3. 同步共存验证：重建/确认写 TJ0C 族行隔日全量同步后存活性（TC07_LIST 只读面＋tab1 补面排期联动）。
4. tab1 补面后对拍：comm_2 is not null 条件族＋aae003/aaa110 列语义勘正版双录（旧条件列错位面与业务确认后定型）。

## 六、运行时一证（在册实弹＋probe206 只读探针）

**在册实弹**：健康度「◻ 服务层存活·卷11 曾判死(包 INVALID, 卷34/53 已复活)·装载复测✓(卷64)」（角色清单 :186＝PKG_派遣保险月情况 INVALID 判死史＋复活链在册·**铁律 1 双轨**：移植取材经卷34/53/64 复活链＋11册 §13 对照表行级锚＋本册旧源 dump 亲读三重补强）；11册 §13 表行1-6 对照表在册（一期 02-市医保组 :49-52 实测语境）；11册 A3「一致(通路替换)」＝R241 母锚。

probe206_live.json（写键全未点·**verdict=true**）：旧侧 8091 `/pages/td/c/ba/tdcba_cont.jsp` 浏览器装载（**无自动查询·page_init 只 resetForm＝safe**）——主面 5 键 label 实拍全中 verbatim（jsid_query_sb「查询」/jsid_reset_sb「重置」/jsid_create2「生成转款汇总」/jsid_export「转款汇总」/jsid_confirm1「转款确认」）＋**条件域 3 字段 label 全读**（aae002 业务年月/aaa031 险金户头名称/aaa021 区划名称＝JSP :31 段亲读互证）＋**typeof 九函数全 function**（tabButtonEvent/doConfirm1/doCreate2/doPrint/doQuerySb/doResetSb/resetForm＋死族 doQuery/doReset 亦在＝⑥①函数体残迹实证）＋**doQuerySb 只读点击实弹**（tab1 查询腿 REQ-c8cef43e→grid_1 **11 行**＝TC07_LIST comm_2 面运行时佐证·零异常）＋pageerrors 全程 0 条；新侧 8080 `?tab=yue` 深链接装载✓（险种 select「社保」默认＋重建月台账/查询台账/月转款确认键实拍·月转款确认 tip note「TABNAME 白名单(TJ0A~F)→主表 AAEZZZ='1'+经办, 明细 AAE013='1'」verbatim＝yue.js :184 与旧源互证）＋查询台账只读点击（空条件守卫·网格暂无数据如实记·写键全不点·险种不切）；pageerrors 全程 0 条。产物 work/probe206_live.json＋work/tdcba_live.png＋work/new8080_yue_live.png。

**行漂如实记（勿径改 11册·归对账批）**：11册 :39 A3 引 tdcba_cont.js「:59-77/:80-105/:131/:41」→现锚 doConfirm1 **:51-79**/doCreate2 **:80-107**/doPrint **:108-134**/REQ **:41**（确认/生成/打印三段行漂·REQ 锚合）；11册 :381 表行3 引「tdcba:59-77＋yue.js:92-95」→yue.js 现锚 confirm **:86-97**（弹窗 :89-90/proc :91-92）；11册 :379 表行1 引「yue.js:48-56」→现锚 rebuild **:49-58**。三处同段微漂＝11册 出品后 yue.js 增补（confirm 防呆等）所致·语义判定不变。

## 七、R 核销与归属裁决（「单载 vs 回源」对照——两元核验恒行·零错吸）

| R | 单载预设（209 指导单/worklist） | 回源实锚（盘点表原文行亲读＋册实文亲读·两元＝行内 proc/store/REQ＋旧挂载页路径） | 判 |
|---|---|---|---|
| R241 | 挂 I093-tdcba | 盘点表 :252 `｜R241｜市医保专项(11)｜:39｜一致(通路替换)；打印缺=有意差异｜A3｜结合部｜批1｜`→11册 :39 A3＝「medical 市医保月情况 (TJ0C)＋月转款确认｜td/c/ba/tdcba_cont.jsp｜…｜TJ0C1｜tdcba_cont.js:59-77(确认'TJ0C':60)/:80-105(doCreate2)/:131(打印)/:41(REQ-c8cef43e…)｜一致(通路替换)；打印缺=有意差异」＝**真身 tdcba 吻合**（旧挂载页路径 td/c/ba＋行内 REQ-c8cef43e/proc 三件与 §一③ cont.js 实挂逐项互洽·打印缺=A22 已收编语境同行） | **亲验保留** ✓（＝本册 §一① A3 母锚·行漂三处微漂注记见 §六） |
| R257 | 挂 I093-tdcba | 盘点表 :268 `｜R257｜市医保专项(11)｜:381｜一致｜月转款确认｜展示只读｜批3｜`→11册 :381 §13 表行3＝「月转款确认｜PRC_月转款确认 'TJ0C' 等白名单[旧·代码] tdcba:59-77｜同 proc+tabname 参数, 弹窗 AAEZZZ 文案 yue.js:92-95｜一致」＝**真身 tdcba/yue.js 吻合**（行内 proc 名＋tabname 参数与 §二 P2 逐项互洽） | **亲验保留** ✓（＝本册 §二 P2 锚·yue.js 引 :92-95 现锚 :86-97 微漂注记见 §六） |

**单载 vs 回源结论**：两行全亲验保留·零错吸候选（**错吸止连于第十四例**——本批 I118 侧 R042/R055 双摘后，本册两行即回源全真身·「同域就近」这次挂对了：tdcba 11册 A3/表行3 本系 tdcba 域专行）。两元核验：R241/R257 行内 REQ-c8cef43e/proc 名/tabname 参数＋旧挂载页 td/c/ba 两元全吻合。

## 八、复测指引与探针产物

- 探针脚本 work/probe206_live.py（与 I118 册共用本批探针·tdcba 段＋新侧 ?tab=yue 段）；产物 probe206_live.json＋tdcba_live.png＋new8080_yue_live.png，work/ 归属本批新名无覆写。
- P4 tab1 保险差异说明查询面补面随池②排期（候指导方裁·旧条件列错位 aae003/aaa110 勘正候选随面）；P5 打印面随台账 A22/C6/D7 二阶段；P6 防呆收编候裁；R241/R257 已亲验保留（无需联动登记册）。
