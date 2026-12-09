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

- 前端 17 页无 tddy/补偿金清单/发放明细入口；interactions.json 无 REQ-2d62dd84；proc 注册面无 PRC_CONFIRM_TD04。
- 近邻在册：TC8U 域 TdFzCases/TdSettleMisc（tddv 测算 TC8U_CS/单笔重新结算/PRC_生成费用清单 族）——tddy 确认路（TC8U '02' 类别）未含其中。
- 特殊导出路（specialExport1/tddy_export/IOUtilTxt.object2ExcelTd04）新侧无对应（二阶段报盘域）。

### ③.9 按键对应关系表（出生即带；键位口径=旧侧活 4＋死 1）

| # | 类 | 旧键位 | 新落点 | 判据 |
|---|---|---|---|---|
| P1 | ④缺口 | jsid_query 查询（REQ-2d62dd84/V_TD04_TB93 5 列聚合） | 新侧无 | 真缺口申报（整页） |
| P2 | ④缺口→**已实施候验**（295 批·活面先行） | jsid_print_1 发放明细（specialExport1/tddy_export/服务端 object2ExcelTd04 自组） | special.js td04 页签「导出发放明细」键〔exportTd04 :198·模板 :260〕→GET /wb/report-pilot/static-export-td04（285 样例端点·旧 SQL verbatim·xls 8 列）·单选拦「请选择结算单元。」verbatim（tddy_cont.js doExp）·文件名旧 bug 后值如实照抄（285 T3 判例）；实弹 37312/202612→7680B OLE xls 24 数据行＝td04 JOIN tc90 实数〔count 35−11 atc900 孤儿掉行＝SQL 内联语义忠实·如实申报〕 | 已实施候验（295 批摘池·tddy 整页＝池④候波未建＝活面先行行位维持·回执 296） |
| P3 | ④缺口 | jsid_print_2 经济补偿金清单（→费用清单弹窗） | 新侧无 | 真缺口申报 |
| P4 | ④缺口 | 弹窗 iframe 报表 efe54027（与 tddx 死键 doExport 同 ID 的活用点） | 新侧无报表后端 | 真缺口申报 |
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
