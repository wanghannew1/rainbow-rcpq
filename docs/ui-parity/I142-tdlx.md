# I142-tdlx 发票申请（个人） — B1 第 15 份（全键级）

> 指导单 20261207-197（worklist 顺位第 10）；基线 238ac12；双副本 6 文件 IDENTICAL
> （src/main/webapp ↔ work/rcpq_backup_20261126_pre_fresh/{pages,lemis/pages}/td/l/x/ 逐件 diff）。

## 一 甄别

| 项 | 值 |
|---|---|
| 旧页 | 人才派遣管理→资金管理→发票申请（个人）＝`pages/td/l/x/tdlx_cont.jsp`＋`tdlx_cont.js`＋弹窗 `tdlx_dialog.jsp/js`＋`tdlx_dialog_view1.jsp/js` |
| 三证 | ①菜单树文档＝角色界面清单/菜单按键分析二期 **03-资金管理.md §8 :140-147**（登记行 :18「发票申请（个人）| td/l/x/tdlx_cont.jsp | 4 键 | TB99（+TB97 只读）」）✓ ②DS rowSetName＝**TB99 / V_TB99 / V_TB97_GR / V_TC93_AB01**（td/l/x/*.ds.js 亲读）✓ ③cont.js setInteraction 实挂＝doQuery :21 **REQ-daf9edafd2b341239366d2873b945c79**（弹窗族 REQ-608623d0/8097c0f7/231acdbd/f53ce4ed 见 §二）✓ |
| 新侧 | query.js「查询与事项」页签 **lx 发票申请(个人)**（query.js:36-38）：`q: "REQ-daf9edafd2b341239366d2873b945c79"`（同号直用）＋`store: "v_tb97_grStore_1"`＋`preset: {col:"dstatus", val:"1"}`（R216 本体）＋note「原 TB99 路由系候选序错位已修」 |
| 判定 | **已接（查询腿）×保存/历史/作废三腿真缺口**（REQ-8097c0f7d6904ed0814565c80e37b7dd〔发票保存〕/REQ-608623d023c74ba5bc9f8215289a2b6d〔M 分支查单〕/REQ-231acdbdf4c34d78b2554aacc2a6e226〔历史 Q＋查单〕/REQ-f53ce4edc91c45e4a44e64263d3206df〔作废 save〕新库 grep 全 0 命中，本批亲测）→④ 真缺口 3 行（见 §3.2）＋⑤ 新增 1 行 |
| 域 | 结合部；册 05、06、07、09；R104、R107、R203、R216 |

## 二 旧系统全链（回源实文）

### 2.1 主面（tdlx_cont.js :1-90；JSP :1-111）

**键 4 件**（运行时实拍全活，见 §八）：

| 键 | jsid | 实锚 | 行为 |
|---|---|---|---|
| 查询 | btn_query | doQuery :12-29 | form_1.validate()→两分支：非 leader `"(dstatus='1' and zzz011= '"+aae011+"' order by aae036 desc"`（**条件串多余左括号**〔菜单文档 03:238 在案；运行时实点未触发 pageerror＝后端包层吸收，菜单文档判语「不至报错」吻合〕）；leader `dstatus='1' order by aae036 desc`。`useTableAlias(false)+setPageSize(-1)` 全量＋setInteraction REQ-daf9edaf…→grid_1（v_tb97_grStore_1） |
| 重置 | btn_reset | resetForm :30-39 | v_tb97_grStore reset+addRow({})→form 绑定；grid 置 null；jsid_aae036_b/e 双双置当前 DB 时间 |
| 历史开票记录 | btn_ls | doView2 :77-90 | DialogUtil 直开 tdlx_dialog_view1.jsp「历史发票信息」，`width: window.screen.width`＋**dialogData `{height: window.screen.availHeight*0.95}` 死传参**（弹窗不读 height——与 I031-tddy doExp :51-52 filename 族同款死传参怪癖） |
| 开发票申请 | btn_add | doAdd :40-76 | 勾选行（SelectionManager multiple）≥1 否则「请至少选择一条到账信息!」；循环 `atb971 = parseFloat(atb971)+parseFloat(row.atb971)` **前端累加**；取末行 aac003/aaa030/aaa031；DialogUtil 直开 tdlx_dialog.jsp「发票信息新增」，dialogData `{flag:"A", atb991_flag, aac003, aaa030, aaa031, atb971}`——**atb991_flag 全局恒 undefined**（:1 `var atb991_flag;` 全文件无赋值，原样传入＝死变量）；onComplete doQuery() |

**条件 4 件**：aae036 经办日期从（`sqlopera:'>='`）/aae036_1 至（`<+`）/aac002 公民身份号码/aac003 姓名（JSP :43-70）。

**grid_1 个人到账信息**（binding v_tb97_grStore_1，JSP :84-98）：fixed 3 列 aac003/aac002/atb931（挂 lemis_codelist_atc937）；header 7 列 atb971/atb972（**同挂 atc937 码表**＝错挂候选）/atb973/atb974/aae013/aae019/aae036；toolbar btn_add；selection multiple。

V_TB97_GR 视图语义＝TB97 限 `ATB976='2'` 个人到账〔菜单文档 03 §8 :144〕。

**⚠ 缺陷语义**〔菜单文档 03:148〕：个人发票金额**纯前端累加＋手工录入**，与到账余额（ATB973）无服务端勾稽；同一笔到账可反复开票。

### 2.2 弹窗 1「发票信息新增」（tdlx_dialog.js :1-125；JSP :1-176）

- **键 2 件**：保存 btn_save→doSave :74-121；关闭 btn_close→doClose :123-125。
- **字段 18 件**（JSP :38-155，运行时 label 全实拍）：atb99y 发票抬头名称（colspan 5）/atb991 借发票-到账发票（码表 atb991，readonly）/atb992 专票-普票（码表 atb992）/atb994 发票金额合计（jsid_atb994，readonly）/atb993 发票项目（码表 atb993 multi 多选）/atb994_1..8 八明细项（1 人事代理服务费/2 劳务派遣员工工资/8 劳务派遣员工工资(保险费)/3 劳务派遣服务费/4 人事代理管理费/5 劳务派遣管理费/6 考试费/7 外包服务费——ATB993 费用类别字典 1-8〔菜单文档 03:136〕）/aae013 发票说明/aae019 经办人（ro）/aae020 经办机构（ro）/aae036 经办日期（ro）。
- **doSave**（:74-121）：isModifiedAndValidate(form_1)→八明细项逐件空补 '0'（:76-107）→`atb994 = 8 项 parseFloat 和`（:109）→与 jsid_atb994 发票总额**不等则拦截**「各项目金额合计与发票总额不一致，请核实!」（:111-114）→tb99Store setInteraction **REQ-8097c0f7d6904ed0814565c80e37b7dd** save→「保存成功。」〔INSERT TB99，菜单文档 03:146〕。
- **flag=="M" 修改分支死键**（:47-52）：flag=="M" 时 tb99Store condition `atb990=…` REQ-608623d0… 查询回绑——**主面恒传 flag:"A"（doAdd :65），无任何 M 入口＝死分支**（与菜单文档 03:238「tdls 弹窗修改分支无入口」同族；本页同病未登记，本批补记）。
- **注释死块**：:9-33 七类费用硬编码 DataStore 整段注释＋:38-46 八件 `dojo.connect(…onChange…)` 注释死挂（运行时 typeof doAtb993/doHj＝**undefined** 实拍吻合，§八）。
- **resetForm 预置**（:57-73）：addRow `{atb99z:"2"〔个人〕, atb991:"2"〔到账发票〕, aaa030/aaa031〔主面带入〕, dstatus:"0", atb995:"0"〔待核销〕, atb994:atb971〔勾选合计〕, atb99y:aac003〔姓名〕, aae019/aae020〔当前用户〕, aae036〔DB 时间〕}`→form 绑定。

### 2.3 弹窗 2「历史开票记录」（tdlx_dialog_view1.js :1-84；JSP :1-111）

- **键 4 件**：查询 btn_query→doQuery :16-35（非 leader 加 `aae011=当前用户`、leader 仅 `atb99z='2'`；setOrder `aae036 desc`；REQ-231acdbdf4c34d78b2554aacc2a6e226）；重置 btn_reset→resetForm :36-44；**取消发票申请 btn_qx→doQx :45-81**；关闭 btn_close→doClose :82-84。
- **resetForm 跨 store 绑定怪癖**（:36-44）：`getRS("v_tb99Store").reset()+addRow({})` 而 `form_1.getBinding().bind(getRow("tb99Store_1",0))`——form binding 声明 `store:'v_tb99Store'`（JSP :27）但绑的是 **tb99Store_1** 的 row0（该 store 全文件未 reset）；净效应＝**:8 `jsid_dstatus.setValue("0")` 预置被 resetForm 覆洗空**（运行时实拍 dstatus_preset=''，§八）；查询条件串手写无 dstatus 故净效应仅显示态。
- **doQx 取消发票申请**（:45-81）：勾选（single）→dstatus=='1' 拦截「无法删除，原因为该发票信息已开具」（:49-51）→MessageBox.confirm「请确认是否删除此条数据。」→取 atb990→tb99Store_1 REQ-231acdbd… 查单条→`setItemValue("dstatus","-1")`→**REQ-f53ce4edc91c45e4a44e64263d3206df** save→「保存成功」→doQuery()——**作废＝dstatus→'-1' 逻辑删**（铁律 8 原生形态；与 tdlv 发票管理面 DSTATUS→'-2' 作废〔菜单文档 03 §9〕双轨并存）。
- **取行双态怪癖**（:46-58）：`getRow("v_tb99Store_1", idxs)` 传**数组**给行索引参数，随后 :57-58 又重新 `getSelectedRowIndexs()+getDS().getRowSet().getRow(row)` 二次取行——两处取行机制不一致。
- **条件 4 件**：aae036 从/至＋dstatus 数据状态（码表 dstatus，jsid_dstatus）＋atb99y 发票抬头名称（like）（JSP :40-64）。
- **grid 2+12 列**：fixed atb99y/atb993（码表 atb993）；header atb994（**挂 lemis_codelist_aae002 年码表＝渲染错挂候选**）/atb991/atb992/aae013/atb994_1..7（7 列）/aae019/aae036——**atb994_8 明细 8 列缺席**（新增弹窗 8 项、历史列表只显 7＝展示形状差异）。

### 2.4 REQ 通道清单（旧侧四通道＋主面 Q）

| REQ | 用途 | 新库 grep |
|---|---|---|
| REQ-daf9edafd2b341239366d2873b945c79 | 主面 V_TB97_GR Q 通道 | **在册**（query.js lx 直用） |
| REQ-8097c0f7d6904ed0814565c80e37b7dd | 发票保存（INSERT TB99） | 0 命中＝真缺口 |
| REQ-608623d023c74ba5bc9f8215289a2b6d | M 分支查单 tb99 | 0 命中（且 M 分支旧侧自身死键） |
| REQ-231acdbdf4c34d78b2554aacc2a6e226 | 历史 Q＋查单 | 0 命中＝真缺口 |
| REQ-f53ce4edc91c45e4a44e64263d3206df | 作废 save（dstatus→-1） | 0 命中＝真缺口 |

## 三 新系统对照

### 3.1 已接面（query.js lx 页签）

- 页签对象（query.js:36-38）：`q` REQ-daf9edaf 同号直用＋`store: "v_tb97_grStore_1"` 同款 store＋`preset: {col:"dstatus", val:"1"}` **dstatus 预置'1'与旧网格同款默认、用户可清**＝工作台化增益（R216 本体，09 册 :292 裁决在案）＋note「原 TB99 路由系候选序错位已修」。
- PG 对象：tb99/v_tb97_gr/v_tb99 全在册（to_regclass 本批亲测）——三腿移植无表级障碍。

### 3.2 ③.9 按键对应关系（六类闭合；行口径＝表行）

| P | 旧（实锚） | 新 | 类 |
|---|---|---|---|
| P1 | 查询 btn_query（doQuery :12-29） | lx 页签查询腿 REQ 同号直用＋dstatus 预置 | ① 直映 |
| P2 | 重置 btn_reset（resetForm :30-39） | lx 页签重置 | ① 直映 |
| P3 | 非 leader zzz011 过滤怪癖（:15） | 同款 leader 过滤在册 | ① 直映 |
| P4 | dstatus='1' 条件（:15/:17） | preset dstatus='1' 用户可清 | ② 通路（R216 已裁） |
| P5 | 开发票申请 btn_add+弹窗 1 保存链（doAdd :40-76+doSave :74-121+REQ-8097c0f7 INSERT TB99+8 分项合计校验） | **零面**（REQ 0 命中；PG tb99 在册可对接） | ④ 真缺口→**已实施候验**（315 批摘池·清册 P5 行随动＝lxFpOpen 选中门「请至少选择一条到账信息!」半角 verbatim＋11 默认＋codes 三族＋弹窗 17 字段 8 明细＋lxFpSave 八明细 null→'0'＋合计门「各项目金额合计与发票总额不一致，请核实!」半角 verbatim＋REQ-8097c0f7 __state:'new' SEQ_TB99_ATB990 发号·probe W3＋ui U5 门/U6 双支落库·回执 316） |
| P6 | 历史开票记录 btn_ls+弹窗 2 整面（doView2 :77-90+doQuery :16-35+条件 4+grid 2+12 列） | **零面**（REQ-231acdbd 0 命中） | ④ 真缺口→**已实施候验**（299 批摘池·清册 P6 行随动＝发票页历史开票弹窗面：4 键＋条件 4＋grid 2+12 列·REQ-231acdbd 同号） |
| P7 | 取消发票申请 btn_qx 作废腿（doQx :45-81+REQ-f53ce4ed dstatus→-1） | **零面** | ④ 真缺口→**勘正摘池**（315 批·299 批 8a8f955 已随 P6 弹窗面落地 lxvDel 完整在网·立档「零面」前提失效·非 315 新实施＝已实施计数不增·写腿实弹本批补证＝probe G1 守卫拦（dstatus='1'→400「被选中的发票信息有的已开具发票，无法批量删除！」）＋W4 放行 dstatus='-1'＋ui U7 真点击持久化·清册 P7 行随动·回执 316） |
| P8 | atb994_8 明细 8 列历史列表缺席（JSP view1 header 无） | 展示形状差异备记 | ④ 附件级→**考据结案**（315 批·T6 裁处＝不搬即忠实：新侧 LXV_COLS 15 列＝旧 lockable2+header13 同族·view1.jsp :84-96 13 cells 无 atb994_8＝弹窗可录列表不显＝旧同形状·历史列表缺席非缺口·清册 P8 行随动·回执 316） |
| P9 | dialogData height 死传参（doView2 :85-86） | 新侧弹窗无此参数 | ⑤ 新增（死参不随迁） |

计数行 vs 表行机械对点：①3＋②1＋③0＋④4（P5-P8，含 1 附件级）＋⑤1＝**9 行**（P1-P9）✓〔299 批回执 300：②P6 历史开票弹窗面已实施摘池〕〔315 批回执 316：④P5 已实施摘池＋④P7 勘正摘池（299 漏随·不入已实施计数）＋④P8 考据结案摘池（不入已实施计数）＝清册三行随动〕

## 四 判定

〔315 批回执 316：④P5 发票保存链已实施摘池（lxFpOpen+lxFpSave+弹窗 17 字段 8 明细·合计门半角 verbatim·REQ-8097c0f7 真发号·probe W3+ui U5/U6）＋④P7 勘正摘池（lxvDel 299 批已随 P6 落地·立档「零面」失效·写腿 G1/W4/U7 本批补证）＋④P8 考据结案摘池（不搬即忠实·LXV_COLS=旧 header 同形状）＝池④波 5 三行·probe315 15/15+ui315 25/25 双层实弹〕

**已接（查询腿直映＋R216 预置已裁）×三腿真缺口**：保存链（开发票申请全链）/历史开票弹窗整面/作废腿。域=结合部。〔315 批勘正随记＝上句「三腿真缺口」立档态勿删史：P5 已实施·P7 勘正（299 漏随）·P8 结案〕旧侧自身死键 2 组（flag=="M" 死分支、atb991_flag 死变量）随档备记勿移植。

## 五 隔离月候选

1. 保存链移植实弹：tb99 INSERT＋8 分项合计校验文案「各项目金额合计与发票总额不一致，请核实!」逐字＋REQ-8097c0f7 旧 SQL 回源亲读后定忠实口径；
2. 作废腿 dstatus→'-1' 与 tdlv 管理面 '-2' 双轨并存语义核（同表两作废值并存是否旧侧实态〔V_TB99 视图 atb99z='2' 过滤下 dstatus 值域〕）；
3. 查询腿 Q 通道行级对拍（重放环境 REQ rsCount=0 环境性，行级对照走 8080 Q 通道）。

## 六 复测指引

replay2 login 后 8091 开 `/pages/td/l/x/tdlx_cont.jsp`：4 键全活；btn_query 点击无 pageerror（左括号后端包层）；弹窗 1 直开 17 字段 label〔199 勘误 b：原记 18，198 验收 JSP renderType 17 种亲数〕、typeof doAtb993=undefined；弹窗 2 直开 4 键、jsid_dstatus=''（覆洗）。probe197_live.json 可复跑。

## 七 R 核销与归属裁决

**R203、R216 亲验保留；R104、R107 错挂候选申报（两侧列全＋标注式，勿径改登记册）**：

| R | 盘点表锚 | 亲读结果 | 本批动作 |
|---|---|---|---|
| R203 | 查询面全图(09) :32 | 「一致 | 发票申请(个人)(lx)」——**吻合 tdlx 真主** | 保留（I142 主归属坐实） |
| R216 | 查询面全图(09) :292 | 「一致（预置后同值；行内可清=工作台化增益）| dstatus 默认 '1'」——**吻合 lx 页签 preset**；**双归属在册**（I142 与 I044-tdhdd 同引〔00-总表 :97/:195〕）→rule 16 两侧列全：I142 侧=P4 通路行；I044 侧=hdd 页签同款预置 | 保留＋双归属互引注记（00-总表 :195 本批精化带注；登记册不动） |
| R104 | 发票域(06) :30 | 「提交门/模板/批次回显 | checkIsHave（:39）/specialExport1（:141）/双网格（:105-134）| commitInvoice 前置实数门＋/batch＋/template | money.js:142-145/:236-245」——语义=**发票导入链（money 页）**，tdlx 无导入无批次＝**I142 初始错吸**；真身候挂 money 发票导入域 | 摘除候裁申报（标注式） |
| R107 | 发票域(06) :39 | 「发票信息查询 | tdhdd 主网格 V_TB99（tdhdd_cont.js:12-25）」——**真身=tdhdd I044**（00-总表 :97 已挂 R216 等，R107 在其列） | 摘除候裁申报（真主 I044；I044 册候补挂） |

**微勘申报 1 件**：菜单文档 03:238 旧缺陷清单有「tdlx 非 leader 条件串多余左括号」「tdls 弹窗修改分支无入口」两条；tdlx_dialog.js flag=="M" 死分支为**同族未登记例**（本批 §2.2 补记，非勘误、属增补考据）。

## 八 运行时一证（8091 只读探针，verdict=true）

work/probe197_live.json（probe197_live.py 可复跑；产物归属：probe 脚本/截图随 work/ 本批新增）：

- tdlx 主面：4 键全活（btn_query「查询」/btn_reset「重置」/btn_ls「历史开票记录」/btn_add「开发票申请」visible=true）＋条件 4 label 全读＋all_keys 6 件；btn_query 只读点击后 pageerrors_after=[]（**左括号条件串运行时零异常**）；grid 空渲染（重放 REQ 环境性，同 tddb 族口径）。
- 弹窗 1（flag:"A" 直开）：opened=true；btn_save/btn_close 活；**17 字段 label 全实拍**〔199 勘误 b：原记 18〕（8 明细项齐含 atb994_8 劳务派遣员工工资(保险费)）；typeof doSave/doClose=function、**doAtb993/doHj=undefined**（:38-46 注释死挂吻合）；preset atb994 读值''（bind 时机环境性）。
- 弹窗 2 直开：4 键全活（btn_qx「取消发票申请」label 实拍）；typeof doQuery/doQx/doClose=function、doExp=undefined（历史弹窗无导出＝实文吻合）；**jsid_dstatus=''**（:8 预置 '0' 被 :13 resetForm 覆洗＝跨 store 绑定怪癖运行时实证）。
- pageerrors 总账：0 条 JS 异常（码表 500 族 0 条——tdlx 页码表通道健康）；截图 tdlx_live.png/tdlx_dlg1_live.png/tdlx_dlg2_live.png。
- 只读纪律：未点任何保存/提交/作废写键；btn_query 为 Q 通道读键可点（195 批先例）。
