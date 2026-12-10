# I031-tddy 经济补偿金清单/发放表 — B1 第 10 份（全键级）

批次：B1-10｜日期：2026-12-07｜依据回执：190｜前置：189 签收（3dc6209）点单
域：人才派遣管理→派遣费用管理→经济补偿金清单/发放表（旧菜单序 29）

---

## 一、项定位

- 旧页面族 `pages/td/d/y/`（主面 tddy_cont.jsp 86L + tddy_cont.js 66L；弹窗 tddy_dialog.jsp 55L + tddy_dialog.js 46L；DS 3 件）。**双副本 IDENTICAL**（diff 实测）。页面族 446L＝B1 最小单。
- 新侧：**零面零后端**——`grep -rn tddy` 于 static/js/pages/（17 页）与 rcpq-service Kotlin 全零命中；`PRC_CONFIRM_TD04/confirmTd04` 于 proc 注册面/interactions.json 零命中。00-总表 I031「未接(无接线证据候甄别; 注意≠tddx 已接)」判定**正确维持**，本批精化为「判死依据在案的真缺口整页」。
- **R 集**：00-总表 I031 R 列「册级/无·批B」——盘点表 grep tddy/经济补偿金清单**零行实查坐实**，本单无 R 核销面（§七声明）。
- PG 侧对接面：`v_td04_tb93`/`tc8u`/`tc8umx`/`td04` 四对象 to_regclass 全非空（同步域在册）——补面时可对接，缺的是过程移植（PRC_CONFIRM_TD04 未注册）。

## 二、旧系统全链（回源实文）

### ②.0 三证合一 + 双副本

| 证 | 内容 | 出处 |
|---|---|---|
| ①菜单册 | 02册 §8（:217-228）[实测 3 键]+弹窗节：确认 jsid_comfirm/撤销键注释+隐藏/iframe reportId=efe54027/PRC_CONFIRM_TD04 ✅WY.sql——与我方实文逐项吻合 | rainbowpq docs/菜单按键分析二期/02 |
| ②DS rowSetName | 3 件：V_TD04_TB93×2（v_td04_tb93Store 条件存储+v_td04_tb93Store_1 网格存储）+**userStore rowSetName=空串**（弹窗 form binding userStore 无实字段=装饰件） | pages/td/d/y/*.ds.js |
| ③服务端通道 | cont XML：REQ-2d62dd84c1b54d85a593337c445b3628（查询 Q，LemisBusinessMgrPoJo.query）；dialog XML 无 REQ（确认走 proc＋报表走 iframe） | resources/…/td/d/y/applicationContext-*.xml |

### ②.1 主面（TD04×TB93 聚合视图 V_TD04_TB93）

- 条件区 1 件：atb931 结算单元名称（like，jsid_tb93 binding v_td04_tb93Store）。
- 网格 5 列（jsid_grid 单选，binding v_td04_tb93Store_1）：固定 2＝aae002 费用结算年月（码表 lemis_codelist_aae002）/cnt 计数；主头 3＝atd043 经济补偿金合计/atb90a/atd047。
- 按钮 3（page_init :2-9，connect :5-7）：jsid_query 查询（doQuery :57-67：createCondition(jsid_tb93)→**REQ-2d62dd84**→grid）｜jsid_print_1 发放明细（doExp :38-55：单选拦「请选择结算单元。」→**:44 `debugger;` 调试残留**→atb930+aae002→getValueByHql 查 atb931→**:52-53 `var filename` 重复声明**（首个「经济补偿金(年月 单元)」格式被第二个 `atb931+aae002+经济补偿金` 覆盖＝下载文件名旧 bug）→specialExport1(hql="",xls,filename,fields=`atb930;aae002`,module=**tddy_export**)——服务端 IOUtilTxt.object2ExcelTd04 按 fields 自组（FileDownLoadServlet.java:81，02册 :223 引）｜jsid_print_2 经济补偿金清单（doPrint :11-36：单选→DialogUtil tddy_dialog.jsp「费用清单」width=screen，dialogData{atb930,aae002,height}）。

### ②.2 弹窗（费用清单 tddy_dialog）

- dialog.js :1-2 取 dialogData{atb930,aae002}（**height 传参死传**——cont.js :32 传入，dialog.js 全文无消费；initPage iframe 高度硬编码 540px :44）。
- page_init :3-12：initPage()＋connect jsid_comfirm/doConfirm（:8）＋**jsid_cancle connect 注释态（:9）＋:11 `domNode.style.display="none"` 隐藏**——且 **doCancle 函数体在文件中根本不存在＝三重死**。
- initPage :34-46：`checkIsHave("select count(*) from TD04 where atc9p4='1' and aae002=… and atb930=…")` → 已确认则隐藏确认键 else 显示（**atc9p4 门显隐切换**）→ iframe.setSrc(**Report-ResultAction reportId=efe54027-32fb-4df1-9af0-cd2e6c779d4d&atb930=…&aae002=…**)；window.open 旧路注释态（:43）。**考据点：efe54027 与 tddx 死函数 doExport（jsid_export 死键）同 reportId——同一报表在 tddx 死、在 tddy 活**。
- 按钮 2：jsid_comfirm **费用清单确认**（**JSP :44 id 属性=`id_tj`**——非 jsid_ 前缀，189 批 `[id^="id_"]` 枚举课正好覆盖；doConfirm :14-32：**PKG_RCPQ_WY.PRC_CONFIRM_TD04**(atb930,aae002,aae011)→成功 showMsg「确认成功!」＋确认键自隐藏）｜jsid_cancle 撤销确认 ⛔三重死。

### ②.3 死件与残留清单

| 件 | 实文 | 判死 |
|---|---|---|
| jsid_cancle 撤销确认 | dialog.js :9 connect 注释＋:11 display none＋**doCancle 函数体不存在** | 三重死（02册 :228「连接注释+隐藏」半记载，函数体缺席为本批补全） |
| dialogData.height | cont.js :32 传参 vs initPage iframe 硬编码 540px（dialog.js 无消费） | 死传参 |
| doExp :44 `debugger;` | cont.js :44 | 活代码内调试残留（与 tddx doSet :258 同族） |
| doExp :52-53 filename 重复声明 | cont.js :52-53 | 旧 bug：下载文件名实际=第二声明 |

### ②.4 旧 proc 实文：PKG_RCPQ_WY.PRC_CONFIRM_TD04（corpus :66184-66365）

02册记 ✅WY.sql；铁律1 2026-11-11 备份库实测 PKG_RCPQ 系列在 INVALID 名单——**编译态候实测，本批移植证据=corpus 实文复读＋e2e 候隔离月**（181 批 FzProbe 同款双轨口径）。body 逐段：

| 段 | 旧行为（实文） |
|---|---|
| 形参 | 3 入（atb930/aae002/aae011）2 出 |
| 前置查 | SYS_ORG_USER_UNIT by aae011＋V_AB01_TB90_TB93 by atb930（tddd 主网格同视图） |
| 翻转 | `UPDATE TD04 SET ATC9P4='1' WHERE AAE114='1' AND ATC9P4='0' AND AAE002=? AND ATB930=?`——只翻已审核未结算行 |
| 汇总 | SUM(NVL(ATB90A,0))=管理费 N_ATB90A＋SUM(NVL(ATD047,0))=费用合计 N_ATD047（该单元月已结算行） |
| INSERT TC8U | 37 列：应发工资/公积金/社保族/残保金/体检全 0；**ATJ028 管理费=N_ATB90A、ATJ029 费用合计=N_ATD047、ATJ025=N_ATD047、ATC8U3 到账=0、ATC8U4 欠费金额=N_ATD047、ATC8U5 是否欠费='1'（出生即欠费态候到账核销）、ATC8U8='02'（费用类别码）**；经办五件=R_USER+SYSDATE |
| INSERT TC8UMX | 两支：N_ATD047>0→FYLB='04' 行（金额=ATD047-ATB90A 净额，已支付 0）；N_ATB90A>0→FYLB='07' 行（管理费，已支付=金额） |
| OTHERS | 「PKG_RCPQ_WY.PRC_CONFIRM_TD04，错误信息：…」 |

与 02册 :229 引「UPDATE TD04 SET ATC9P4='1' WHERE AAE114='1'…」吻合 ✓。**业务语义＝补但书确认进费用清单**（TC8U 汇总+TC8UMX '04'/'07' 明细，与 tddd PRC_生成费用清单联动字段同源）。

## 三、新系统

### ③.1 接线面：零

- 前端 17 页无 tddy/补偿金清单/发放明细入口；interactions.json 无 REQ-2d62dd84；proc 注册面无 PRC_CONFIRM_TD04。〔**319 批勘正（陈旧面·勿删史）＝本行系 190 批时点如实**——现态＝前端 19 页有 tddy.js（319 落地·「经济补偿金清单」菜单键·index.html 固定日·工资险金组）＋**interactions.json :2509 REQ-2d62dd84c1b54d85a593337c445b3628 已在册**（sed 实锚 2026-12-10·查询腿已通＝probe319 R1 逐行对拍实证）＋PRC_CONFIRM_TD04 仍未注册（P5 挂账维持）〕
- 近邻在册：TC8U 域 TdFzCases/TdSettleMisc（tddv 测算 TC8U_CS/单笔重新结算/PRC_生成费用清单 族）——tddy 确认路（TC8U '02' 类别）未含其中。
- 特殊导出路（specialExport1/tddy_export/IOUtilTxt.object2ExcelTd04）新侧无对应（二阶段报盘域）。

### ③.9 按键对应关系表（出生即带；键位口径=旧侧活 4＋死 1）

| # | 类 | 旧键位 | 新落点 | 判据 |
|---|---|---|---|---|
| P1 | ④缺口→**已实施候验**（319 批） | jsid_query 查询（REQ-2d62dd84/V_TD04_TB93 5 列聚合） | tddy.js 整页主键面〔api.iquery REQ-2d62dd84·store=v_td04_tb93Store_1 pin·atb931__like 条件（旧 sqlopera:'like'）·5 列 DS label verbatim（结算年月/发放人数/经济补偿金/管理费/费用）·wb-pager 标准件·进页不自动查询照旧 page_init·无 sort=旧 DS order 空→QueryExecutor 回退主键序（atb930 升序 run0 实证）〕·probe319 R1a-d（逐行 6 列 vs psql ORDER BY atb930）＋R2 like 43 行＋ui319 U0-U3 | 已实施候验（319 批摘池·I147 tdla.js 309 整页先例形·回执 320·清册行随动） |
| P2 | ④缺口→**已实施候验**（295 批·活面先行） | jsid_print_1 发放明细（specialExport1/tddy_export/服务端 object2ExcelTd04 自组） | special.js td04 页签「导出发放明细」键〔exportTd04 :198·模板 :260〕→GET /wb/report-pilot/static-export-td04（285 样例端点·旧 SQL verbatim·xls 8 列）·单选拦「请选择结算单元。」verbatim（tddy_cont.js doExp）·文件名旧 bug 后值如实照抄（285 T3 判例）；实弹 37312/202612→7680B OLE xls 24 数据行＝td04 JOIN tc90 实数〔count 35−11 atc900 孤儿掉行＝SQL 内联语义忠实·如实申报〕 | 已实施候验（295 批摘池·tddy 整页＝池④候波未建＝活面先行行位维持·回执 296） |
| P3 | ④缺口→**已实施候验**（319 批） | jsid_print_2 经济补偿金清单（→费用清单弹窗） | tddy.js tdyPrint 单选拦「请选择结算单元。」verbatim（doPrint :16）→页内自建弹窗「费用清单」〔窗壳同形·旧 width=screen.width 承载形变 960px 申报·feelist 窗系 salary.js 页内联模板不可跨页挂载＝自建同构（A55 族·通路复用申报）〕·ui319 U1 门＋U4a | 已实施候验（319 批摘池·回执 320·清册行随动） |
| P4 | ④缺口→**已实施候验**（319 批·**「新侧无报表后端」陈旧面勘正＝289 批已从头转译＋挂路由**〔ReportPilotEfeLayout.kt 正本＋ReportPilotController :227 efe54027 支·atb930+aae002 必需缺一 400·EfeLayout 文件头申报更正在案·勿删史〕） | 弹窗 iframe 报表 efe54027（与 tddx 死键 doExport 同 ID 的活用点） | tddy.js 弹窗 iframe src=/wb/report-pilot/static?reportId=efe54027…&atb930&aae002 逐参（参数序 initPage :40-:42 verbatim·iframe 高 540px verbatim）＋CMP 复拍 fail=0〔cmp319_efe_recheck.py·ToString(now(),'yyyy.MM.dd') 渲染时点动态列豁免在案〕·probe319 R3（五特征+落盘）/R3b（缺 aae002=400）＋ui319 U4b-d | 已实施候验（319 批摘池·宿主面接线兑现·后端零改动·回执 320·清册行随动） |
| P5 | ④缺口 | jsid_comfirm 费用清单确认（PRC_CONFIRM_TD04→UPDATE TD04 ATC9P4='1'＋INSERT TC8U/TC8UMX） | 新侧无（PG 四对象在册可对接） | 真缺口申报（含后端过程移植） |
| P6 | ⑥死 | jsid_cancle 撤销确认 | 不继承（三重死：connect 注释 :9＋隐藏 :11＋doCancle 函数体不存在） | 死面结案 |

**死件注记 3 件并入死面不另立键位**：dialogData.height 死传参/doExp :41 debugger/doExp :51-52 filename 重复声明（旧文件名 bug）。

**双向闭合自查**：旧活 4（主面 3＋弹窗确认 1）＋报表面 1 全部落 ④（①②③⑤全空＝真·未接整页）；旧死 1 组新侧无痕迹 ✓。B1 最小单（键位 6＋注记 3）。

## 四、判定

1. I031=tddy 三证合一成立（02册 §8 逐项吻合＋DS 3 件含 userStore 空串装饰件＋REQ-2d62dd84 Q 通用通道），双副本 IDENTICAL；02册 [实测 3 键]＋弹窗 2 键口径与实文一致。
2. **tddy=真·未接整页**（与 tddx 已接成 B1 对照对）：新侧零面零后端，00-总表「未接(无接线证据)」判定正确；④整页缺口 5 件申报（查询/发放明细/清单弹窗/报表 iframe/费用清单确认含过程移植），⑥1 组死结案。
3. PRC_CONFIRM_TD04 业务语义＝补但书确认进费用清单（TC8U 出生即欠费 '1'＋ATC8U8='02'＋TC8UMX '04'/'07' 两明细）；**编译态候实测**（PKG_RCPQ 系列 INVALID 名单在册，铁律1 双轨：corpus 实文＋候隔离月 e2e）。
4. 旧 bug 族如实登记不隐没：doExp filename 重复声明（下载文件名格式旧 bug）＋debugger×2 族（tddx :258/tddy :41）＋dialogData.height 死传参。
5. efe54027 双面性考据：tddx doExport（死）与 tddy initPage（活）同 reportId——死键处报表活着，补面时按 tddy 语义接。

6. 〔**319 批回执 320：④P1/P3/P4 三行已实施摘池（池④波 7·tddy 整页三件：P1 查询腿 REQ-2d62dd84/V_TD04_TB93 5 列〔probe319 R1a-d/R2＋ui319 U0-U3〕·P3 弹窗窗壳同形〔tdyPrint 单选门 verbatim＋页内自建 960px＝旧 screen.width 承载形变申报〕·P4 efe54027 宿主接线〔后端零改动＝289 已挂路由·CMP 复拍 fail=0·probe319 R3/R3b＋ui319 U4b-d〕·双层实弹 probe319 12/12＋ui319 20/20 对最终 jar 态 app21·P5 候过程批勿并入〔PRC_CONFIRM_TD04 确认键 disabled+tip 挂账实拍 ui319 U4d/U4e〕）〕

## 五、隔离月实测

候隔离月批：tddy 确认链路实弹（PRC_CONFIRM_TD04→TD04 ATC9P4 翻转＋TC8U/TC8UMX 落行）＋发放明细导出文件名 bug 复现。**写键纪律**：本批探针未点费用清单确认。

## 六、人工复测

- 旧侧：主面选单元→发放明细（下载文件名观察）→经济补偿金清单弹窗（确认键显隐随 atc9p4 态＋iframe 报表）→费用清单确认（有真实待确认数据时）。
- 新侧：无（未接，复测=补面后随补面批）。

## 七、R 核销与勘误申报

- **R 核销：无**——00-总表 I031 R 列「册级/无·批B」；盘点表 grep tddy/经济补偿金清单零行实查坐实。
- **勘误申报：无 R 号错挂**。随带备案转记（189 验收方裁定，归对账批不本批）：R 总账导入通道段错位一号实锤（总账 R189-191=盘点 R190-192 内容整体 -1 且缺 R192 行）——189 回执 §四「两表登记自洽」表述**就此撤回**，以对账批全段对齐为准。
- **189 随带①产物归属勘正已落地**：I030 §八标注＋fix 逻辑并回 live 脚本修复版复跑 verdict=true（190 回执 §一申报）。

## 八、运行时一证（8091 只读探针）

- 产物：`work/tddy_live_probe.json`＋双截图（tddy_live.png/tddy_dlg_live.png）；脚本 `work/probe_tddy_live.py`（会话 A59978CD）。
- 主面 3 键全活文案吻合（查询/发放明细/经济补偿金清单）＋条件 atb931=结算单元名称在案。
- 弹窗直开（dialogData{atb930:'37182',aae002:'202611'} 只读）：**id_tj=费用清单确认 visible=true**（JSP :44 id 属性陷阱实证——jsid_ 前缀枚举必漏，189 批 `[id^="id_"]` 课覆盖）＋**jsid_cancle=撤销确认 visible=false 隐藏实拍**（三重死之隐藏证）＋**iframe 报表 efe54027 实加载**（URL 实拍含 atb930=37182&aae002=2026…）。确认键显＝initPage 门 else 支实测（37182+202611 尚无 atc9p4='1' 行）。
- console 噪音=码表族 500＋unload policy 常态，不计 verdict。**verdict=true**（键面全证）。

---

## 九、【190 批验收备案：行号锚自勘修正，2026-12-07】

190 验收备案（非阻断）指出行号锚漂移四处（同族第四例，纯号漂内容语义全对）。本批随带自勘＝双副本 IDENTICAL 前提下亲读 `pages/td/d/y/` 实文逐锚重钉，**指导方四处全准，自勘另加四处**：

| 锚 | 原文 | 实文重钉 | 证据 |
|---|---|---|---|
| doExp debugger | :41 | **:44** | cont.js :44 `debugger;` |
| filename 重复声明 | :51-52 | **:52-53** | cont.js :52/:53 两连 `var filename`（specialExport1 调用实位 :54） |
| jsid_cancle connect 注释 | :7 | **:9** | dialog.js :9 `// dojo.connect(jsid_cancle,…) |
| display none 隐藏 | :9 | **:11** | dialog.js :11 `jsid_cancle.domNode.style.display="none"` |
| id_tj JSP | :52 | **:44** | tddy_dialog.jsp :44 `jsid="jsid_comfirm" id="id_tj"` |
| doConfirm | :15-33 | **:14-32** | dialog.js 函数体 |
| initPage | :35-49 | **:34-46** | dialog.js 函数体（setSrc :45，iframe 540px 硬编码 :44） |
| dialogData 取值 | dialog.js :2-3 | **:1-2** | dialog.js :1-2；height 死传参真锚＝**cont.js :32 传入、dialog.js 全文无消费**（原记「:4 传参」误） |

正文各锚已按实文重钉（§②.1/②.2/②.3/③.9/§八＋00-总表 :84 内嵌锚同步）。防复发：旧侧行号锚引前必 grep 锚文本验证行位（sed 分段读数错位族第三形态）。

---

## 十、【319 批实施备案：池④波 7 tddy 三行摘池，2026-12-10】

**T1（P1）整页主键面**：`static/js/pages/tddy.js` 新建（I147 tdla.js 309 整页先例形＝IIFE＋WB.pages 注册＋index.html 挂载「固定日 · 工资险金」组）——查询腿 api.iquery(REQ-2d62dd84, store=v_td04_tb93Store_1 pin)·atb931__like（旧 sqlopera:'like'）·5 列 DS label verbatim·wb-pager 标准件·**进页不自动查询照旧 page_init**（与 tdla 旧形不同分记）·**网格 5 列不含 atb931 列**（旧 JSP :66-:72 亲读·结算单元名称只作条件件＝净发现①）；单选拦双门「请选择结算单元。」verbatim（doExp :41/doPrint :16）；**doQuery validate 恒过死支「请输入查询条件。」：65 不可达照抄无门**；无 sort＝旧 DS order 空→QueryExecutor 回退主键序（atb930 升序实证）。V_TD04_TB93 PG 视图在册（7 列 86 行·先行核通过＝缺则申报条款未触发）。

**T2（P3）弹窗窗壳**：tdyPrint→页内自建 el-dialog「费用清单」（feelist 窗系 salary.js 页内联模板不可跨页挂载＝自建同构·窗壳同形通路复用申报 A55 族·旧 width=screen.width 承载形变 960px）＋确认键 disabled+wb-dsf-tip 挂账（P5 候过程批勿并入·note 含 PRC_CONFIRM_TD04 铁律8）。

**T3（P4）efe54027 宿主接线**：iframe data-wb="efe-frame" src=/wb/report-pilot/static?reportId=efe54027-32fb-4df1-9af0-cd2e6c779d4d&atb930&aae002 逐参（参数序 ：40-:42 verbatim·540px verbatim）——**后端零改动：289 批已挂路由**（ReportPilotController efe54027 支＋ReportPilotEfeLayout.kt 正本）＝**单 319 T3「285 备样在档未挂路由」陈旧面勘正**（EfeLayout 文件头申报更正在案·不强凑）。CMP 复拍抽验 fail=0（cmp319_efe_recheck.py 三层门·ToString(now(),'yyyy.MM.dd') 渲染时点动态列豁免＝双侧各自当拍值语义·289 异构要素 4 在案）。P2 导出腿复用 285/295 端点（文件名旧 bug 后值形 285 T3 判例如实照抄·audit export:pilot-td04 留痕）。

**净发现族**：①旧 face 网格 5 列不含 atb931（ui run1 断言取材错课·改判=行数+通道参+首行对 like 集对拍）②码表 lemis_codelist_aae002→PG aa10 零行缺件＝aae002 列原值直显回落申报③interactions.json :2509 REQ-2d62dd84 已在册（册 ：67「无 REQ」系 190 批陈旧面·本批勘正）④单 319 册文件名笔误（I031-tddd.md→实文 I031-tddy.md·随记）⑤**单 319 预期「池④ 55→52」与册面实态出入如实申报候裁**＝P3/P4 系池① 报表池 iframe 族行非池④（§二 :159-:162＋池① bullet :574 双处实锚）·四数按实情落＝(a)159 恒/pending 71→68/已实施 88→91/池④ 55→54（强 17 恒＋弱 37 恒＋未标 1→0）＋池① 8→6·pending 互恰复算 6+1+5+54+2=68〔若照单面 52 则 8+1+5+52+2 与池① 摘池矛盾＝单面分池定位误·317 同形先例〕⑥池① iframe 族 bullet 计头 8 vs 列名 7 项差 1（297 前已存在·本批 -2 后 6 vs 5 同差保持·不擅改候查）。运行时课：audit 表实列 id/aae036/aae011/action/target/detail/app_ip（277 课列名禁猜再现）＋playwright checkbox 反选课（已勾行再 click=取消）＋frame_locator 正确形 `pg.frame_locator("iframe[data-wb=…]")`。

**双层实弹**（最终 jar 态 app21·纯读面批＝零写腿零夹具零序列消耗）：probe319 12/12 run3（S0 七序列 snap→S9 账平零 delta＋SWEEP 只读不变式·R1a-d 逐行 6 列 vs psql ORDER BY atb930·R2 like·R3 efe 五特征+落盘·R3b 缺参 400·R4 导出 OLE+文件名后值·R4c audit 留痕不清场 317 先例）＋ui319 20/20 run3（playwright 真点击：U0 进页空网格/U1+U1b 单选拦双门/U2 表头 verbatim+首行对拍+store pin/U3 like+码表回落/U4 弹窗 src 逐参+frame 渲染+确认键 disabled+tip 悬浮/U5 下载文件名后值+成功静默/U6 console 零 pageerror/S9 账平+SWEEP·run1→run3 逐 FAIL 逐项归因全为脚本形制零产品缺陷）。**六绿全鲜**：smoke_fee283 46/46＋e2e_business 24/24＋e2e_import_sys 113/113＋api_coverage 全 PASS＋probe305 16/16＋ui305 16/16（11 批引擎专项双探针恒行族）。**seq 谱系段级逐点录**（319_seq_lineage.log·T5② 兑现＝十一序列快照包住四 gate·e2eB 段 tc93+1/baz+5/+5/tb97+1/tb91+2/tb99+1/tc90+1·e2eI 段 tc93+1/baz+21/+21/tb9a+1/tb97+3/td04+1/tb91+2/tb99+1/tc90+3·coverage 段 tc90+2·smoke 段全零·只进不退 PASS 零负·本班零废跑全 run 如实）。**T5① census 落档**（319_orphan_census.log·318 裁② 补课＝挂账波底册）：td04 全表 374〔9e7 带 28＝317 时 27+1·低段 [1e7,9e7) 0＝317 时 126→全量自动发现面同步后归零实锚候查〕＋tc06 全表 289〔317 时 155·夹具证号域 157 行〕＋tb97 全表 33639〔atb971=100 夹具形 25 行累积〕＋bp 族 td04_bp 253/tc06_bp 177/tb97_bp 2882/tc90_bp 174205/tc32_bp 0/tc93_bp 0/tc90_impnew 不在册·口径注记 4 条在档。
