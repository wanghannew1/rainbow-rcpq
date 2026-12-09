# I025-tddb 导出应发工资名册 全键级（B1 第 13 份）

> 来源单：20261207-195（指导方，桥 5a46edd）｜产出方：rcpq-main｜基线：e4ef198（回执 194 签收后）
> 旧页：pages/td/d/b/tddb_cont.jsp（189L）+ tddb_cont.js（304L）+ tddb_dialog_export.jsp（181L）+ tddb_dialog_export.js（379L），双副本（src/main/webapp 与 lemis/pages）diff **IDENTICAL**（本批亲验，八件同验）。
> 三证合一：①02册〔菜单按键分析二期/02-派遣费用管理.md〕§3 :65-89（[实测 3 键]+弹窗 :75-89，btn_excel「隐藏 js:20，连接仍活」官方在册）；②ds＝applicationContext-tddb_cont.jsp.xml（v_ab01_tb90_tb93Store_L/_Q 引用+REQ-tddb_cont-tb90Store-Q :19）＋applicationContext-tddb_dialog_export.jsp.xml（六 datastore+三 REQ :20/:34/:48）；③cont 实挂＝tddb_cont.js :74 REQ-tddb_cont-tb90Store-Q＋tddb_dialog_export.js :45/:69 双 REQ 实挂。02册 行号系早期快照（与实文系统性漂移 ±1~±22），本册行锚一律以源码亲读为准。
> 运行时一证：verdict=true（§八，probe195_live.json，只读未点写键）。

## 一 甄别

- 旧页＝派遣费用管理→导出应发工资名册（菜单序 3，02册 :5）。主面 3 键（查询/重置/工资名册）+弹窗 6 键（导出工资名册/导出全部工资名册〔隐藏〕/勾选导出名册〔隐藏〕/显示全部/快查/关闭）+选行带出隐行为。
- 新侧＝salary.js ④页签「导出工资名册」（:165-198 逻辑段+模板 :393-432；头注 :10-11「④导出工资名册(tddb…)→PKG_工资发放.PRC_修改工资细项模板(…名字叫模板实为名册导出面)」＝00-总表「码注×59」载体之一）。已接但**半链**：三导出键只接检测腿（04册 :144 行 13「有意差异（发现 7）」在册）。
- **本批新申报缺陷 2 件（同根链）**：
  1. **主面 store 错挂（根因行）**：新侧 tddbLoad :169-178 以 `store: "tb90Store"` 调 REQ-tddb_cont-tb90Store-Q——重放网关回 `"table":"TB90"`（本批 8080 实测），即 TB90 **裸表直查**；旧主网格挂 v_ab01_tb90_tb93Store_L **视图联查**（ds XML :12-13），行含 atb930/atb931/atb90aa/atb90ae 等联查域。新侧行集无 atb930（TB90 无此列），模板列 7 列全 TB90 域（atb900/atb903/atb904/atb905/atb907/atb90r/aae100）。
  2. **atb900/atb930 字段错位（下游代偿）**：tddbDlg :179-188 传 `atb930: tddb.sel.atb900`、tddbExport :188-198 同取 `atb930: String(tddb.sel.atb900)`——把协议流水号（本批 PG 实测值域 61xxx）填进结算单元流水号键（值域 41xxx）。旧侧两键分明（doConfirm dialogData :197 `{atb900:atb900,…,atb930:atb930,…}`）。**8080 Q 通道实证**：`REQ-tddb_dialog_export-tc90Store-Q?store=tc90Store&atb930=41501`→3 行，`atb930=61434`→**0 行**＝弹窗员工列表恒空+PRC_修改工资细项模板 PRM_ATB930 参数错位（因该 proc PRM_FLAG 恒'0' 怪癖，症状静默——详见 §二 corpus 与 §三）。
- 00-总表 :78 现行「已接（salary.js:10(码注×59)）」维持，本批精化 R 列（§七）。

## 二 旧链考据

### 2.1 主面（tddb_cont）

- **键位**：btn_query「查询」/btn_reset「重置」/btn_confirm「工资名册」:181（弹窗入口）。选行带出：dojo.connect(grid_1 SelectionManager onAfterSelect→doCheckSelect) :30 **挂活**；doCheckSelect :38-55——ATB90AE 三支推 atc932（'01'当月发上月险金→lastMonth/'02'→currentMonth/'03'→nextMonth）、ATB90AA 两支推 atc931（'01'当月发当月工资→currentMonth/'02'→lastMonth）。02册 :70「自动推 ATC932/ATC931 (js:37-54)」＝同物（行漂 +1）。
- **查询**：doQuery :70-78——活条件 :73 `atb90r='3' and atb90p='1' and atb90y='1'`（**只列代发单元**，02册 :67 同）+REQ-tddb_cont-tb90Store-Q :74；aae017 :71 死变量。条件面 10 件（aab004/aab00a/aab998 like+aab020/atb904/atb90y/atb90aa/atb90t/aab00e 码表/atb931 like，JSP form_1；探针 label 实读 10 件全活＝「单位名称/单位编号/统一社会信用代码/经济类型/协议类别/是否代发工资/代发情况/协议类型/结算单元名称/组别」）。
- **网格**：grid_1 selection single :119＋toolbar export="1" print="0" :136；fixed aab004＋header 11 列（atb931/atb90aa/**atb90ae**/aab00e/atb903/atb904/atb90r/atb905/atb906/atb907/atb90t）。
- **form_2**（弹窗前置推算展示，:138 起）：ATC932/ATC931/ATC937 三件（探针 label 实读「社保所属年月/工资所属年月/工资发放次数」）。
- **doConfirm 六道闸** :106-205：①atc931 空→「请输入工资所属年月！」:116；②atc937→「请选择**是**工资发放次数！」:145（错字忠实在册）；③后续次已生成拒 :148-155；④暂存人员拒（TC90 atb90r='2'）:157-160；⑤前一次未生成拒 :163-169；⑥本次已核算拒（atc93g='1'**and 无空格**，HQL 怪癖）:172-175。过闸→DialogUtil.showDialog :190-200（title「导出生成工资名册」600×1200，dialogData :197 `{atb900,atc931,atc932,atb930,flag:"1",atc937}`——atb900/atb930 两键分明）；未选行→「请选择一条结算单元信息！」:202。
- **死件组**：doChangeAtc931 :207-255/doChangeAtc932 :257-305 函数体在、connect :24-25 **注释态**＝死函数；注释死块 jsid_flag :129-133/atc937 max :135-141/首月险金 :179-188；残留件：debugger（dialog js :96/:112 两处）＋alert(paraIn) 调试残留（dialog :335）＋dialog condition 同文二声明 :65/:74＋aae017 死变量 :71。02册 :89「debugger js:96,112,335」勘材料：:335 实为 alert 非 debugger（本批亲读 :328-340 定谳）。

### 2.2 弹窗（tddb_dialog_export）

- **「隐藏但连接活」双证（本单核心形态，双证齐）**：
  - btn_excel「导出全部工资名册」：connect :21 **挂**＋display:none :20 **藏**＋doExcel :157-305 **函数体活**；运行时 hidden 实拍（§八 probe195）。02册 :81「btn_excel，**隐藏** js:20，连接仍活」官方在册；02册 :321 死代码成片清单同列。
  - id_choose「勾选导出名册」：connect :23 **挂**＋display:none :39 **藏**＋doChoose :311-354 **函数体活**；运行时 hidden 实拍（§八）。
  - flag 参数语义（02册 :87 ⚠ 官方警示）：'0'=只新增人员、'1'=全部——三导出键共用 prc_工资名册导出保存，按钮文案与实际范围由隐藏状态决定。
- **btn_excel_new（可见）doExcelNew :80-153 四步链**：①AA90 门 acb208='0' 无细项拒 :82-89→②PKG_工资发放.PRC_修改工资细项模板 4 入参 :92-95（proName1 :92；debugger :96）→返回 '1' 则「工资模板细项存在变动…」改点提示 :105→③prc_工资名册导出保存 7 参 **flag='0'** :108-111（debugger :112）→④prc_生成工资名头 :120-123 取表头→specialExport2(hqlTitle,hqlExport) :137；hqlExport :131 8 列（atc930/aac003/aac002/**b.aae00b**/atc931/atb931/F_GET_AAA103('ATC93N',atc93n)/atc93x，TC93 a,TC90 b 别名形）。
- **doExcel（btn_excel 链）:157-305**：prc_工资名册导出保存 **flag='1'** :170-172；hqlTitle=title+","+atb930+",tddb_exportAll" :180；hqlExport :181 8 列 tc90.**aae00a**＋order by tc93.atc900；注释残块两段 :191-223（PKG_RCPQ_FZ 版）+:227-298（pkg_人才派遣 版）含 5 次上限死码。
- **doChoose :311-354**：PKG_工资发放.prc_工资名册勾选保存 8 参 :333-334（paraIn=[atb930,"",atc931,atc932,atc937,"1",aae011,atc900]——P_FLAG 传**空串**、P_ISALL='1'）；**alert(paraIn) 调试残留 :335**；8 列 title :330（与生成名头固定前缀同构）；hqlExport 用 currMonth 非 atc931 :345。
- **弹窗面**：jsid_form_tb93 结算单元信息 15 字段只读（探针 label 实读 13 项可见）；jsid_all「显示全部」:136＋jsid_quick 快查（QuickSearch configId=tc90）:137；grid_1 multiple :139 fixed aac003/aac002＋16 列＋foot 提示行「如果发上个月的工资，则虽合同已终止，但仍需结算上个月的工资；」:164（探针 body 文本命中 ✓）；js_titlepane 标题 :73 动态（探针实读「导出生成工资名册（工资所属年月202611）,第1次」）。
- **tc90 列表条件**（resetForm :42-76）：v_ab01_tb90_tb93Store setCondition `atb930 = atb930` :44＋REQ-tddb_dialog_export-tb90Store-Q :45；tc90Store_grid 活条件 :65 **逐字**：`(aae100='1' and atb90r='3' or aae003>="+atc931+" or ( aae003>="+atc932+" and atc90g='1' ) ) and ( aae002<= "+atc931+"  or (aae002<="+atc932+" and atc90g='1') ) and atb930="+atb930`（首块 AND/OR 无括号怪癖）＋REQ-tddb_dialog_export-tc90Store-Q :69；**condition 同文二声明 :74** 喂 jsid_quick :75；注释残块内 AC10 exists 版条件 :63。
- **死引入**：tc93Store_save.ds.js/tc94Store_save.ds.js JSP :21-22 引入、js 零引用＝死 DS×2；REQ-tddb_dialog_export-tc93Store-Q XML :48 注册、JS 无实挂＝死 REQ。

### 2.3 proc corpus 逐段（旧源实文：work/pkg_all/PACKAGE_BODY_PKG_工资发放.sql，本批亲读；**铁律1**：PKG_工资发放 INVALID 在册〔CLAUDE.md 铁律1 增补 2026-11-11 清单〕，corpus 取材按双轨制申报）

| proc（dump:行） | 签名/要点（亲读） | 新侧 |
|---|---|---|
| PRC_修改工资细项模板 :193-276 | 7 参（ATB930/ATC931/ATC932/ATC937/**PRM_FLAG OUT**/2 OUT）。TC93 ATC93W='0' 五键计数 N_CNT=0→FLAG='0'；否则两差集（TC94 细项 MINUS AA90 模板→TAB_MIN1〔取行 MIN(ATC930)〕＋AA90 MINUS TC94→TAB_MIN2〔取行 ROWNUM=1，两支取行机制不同〕）；**怪癖实锤：`IF TAB_MIN2.COUNT=0 AND TAB_MIN1.COUNT=0 THEN PRM_FLAG:='0' ELSE PRM_FLAG:='0'`——两分支同赋'0'恒值**（检测永不触发）；EXCEPTION 文案「获取缴费月数失败…」＝复制残留 | TdWageCases.kt xiugaiMuban :384（头注 :30「**A 档怪癖: PRM_FLAG 恒 '0'**(两差集死码, 保留执行面=错误面) 照抄」＝怪癖忠实在册）；procName :518 |
| PRC_工资名册导出保存 :796-1171 | 9 参（ATB930/FLAG 是否包含离职员工/ATC931/ATC932〔注释「工资发放年月」〕/ATC937/ISALL/AAE011/2 OUT）。INSERT TC93 :942 VALUES 亲读：**ATC93P='0' 恒值**（VALUES 逐位 :1043）、ATC93N='1' 恒、ATC93G='0'、备注 **'导出名册生成'** :1062、ATC932 列落 P_ATC932、DECODE(R_DW.ATB90AC,'01','2',NULL)、N_MONTH | **未移植**（212 清单 grep 0 命中，本批亲测）〔197 勘误追记〔行漂族第七例·196 验收备案⑴〕：两 dump 锚漂系本册引注粗，实锚＝VALUES 审核标记 '0' **:1048**、备注'导出名册生成' **:1072**（本批 grep 复验命中，原文语义均准不动）〕 |
| PRC_生成工资名头 :93-190 | 5 参（ATB900/ATB930/HEADER OUT/2 OUT）。8 组 AA90 分组循环**整段注释死块**；活体＝单循环 AA90（ATB930+ACB208='0' ORDER BY AAA901,AAA900）拼 AAA902；固定前缀 8 列「主键,姓名,身份证号,职工号,工资所属年月,所属用人单位,是否包含上月工资,基本工资」 | **未移植**（212 ✗） |
| PRC_工资名册勾选保存 :277-795 | 10 参（…+ISALL+AAE011+**P_ATC900 勾选串**/2 OUT）。双 INSERT TC93 块 :388（ATC93N='1'/ATC93P='0' 恒/备注'导出名册生成'）与 :592（**ATC93P=DECODE(R_DW.ATB90Y,'0','0','1') :646——代发单元免审其余需审**＋备注'导出名册生成' :651）＋TC94 细项循环 :658 起 | **未移植**（212 ✗） |

- **04册 :45 张冠李戴勘误申报（新发现）**：04册〔工资域链〕§1 :45 叙「prc_工资名册导出保存…落 TC93 当月行；ATC93P 初值=DECODE(R_DW.ATB90Y,'0','0','1')…[旧·代码] PACKAGE_BODY_PKG_工资发放.sql:646」——本批亲读定谳：DECODE(ATB90Y) 全 dump 唯一命中 **:646 实落 PRC_工资名册勾选保存体内**（:277-795 区间）；**导出保存体（:796-1171）ATC93P='0' 恒值**（VALUES :1043 逐位对齐）。即「代发免审 DECODE」语义属勾选保存腿，非导出保存腿；04册 :45 行锚/过程归属候勘误（标注式追记，原文不动，随对账批口径）。

## 三 新系统对照

### 3.1 proc 接线表

| 旧键/链 | 旧 proc（dump） | 新侧状态（212 清单本批亲测） | 新接线 |
|---|---|---|---|
| btn_excel_new ② | PRC_修改工资细项模板 :193-276 | **在册**（registry grep 1 命中） | salary.js tddbExport :188-198 → api.proc（参数 atb930〔**值取 sel.atb900 错位**〕/atc931/atc932/atc937/aae011 多传，proc 无 aae011 参＝惰性） |
| btn_excel_new ③④ | prc_工资名册导出保存 :796 / prc_生成工资名头 :93 | **未移植**（212 ✗×2） | 无 |
| btn_excel_new ①/⑤ | AA90 门 :82-89 / specialExport2 :137 | 前端门缺/服务端 excel 通道缺 | 无 |
| btn_excel 全链 | 同 ③＋flag='1' 全量语义 | — | 无（键隐藏未接） |
| id_choose 全链 | prc_工资名册勾选保存 :277 | **未移植**（212 ✗） | 无（键隐藏未接） |

### 3.2 ③.9 按键对应关系（六类闭合；行口径＝表行）

| 类 | P 号 | 旧（源锚） | 新 | 断言 |
|---|---|---|---|---|
| ①直映 | P1 | btn_query 查询（doQuery :70-78，REQ 同号） | tddbLoad :169-178 同 REQ 直用 | 键直映；条件 10→1、视图→裸表差异入 ④P11/P12 |
| ①直映 | P2 | btn_confirm「工资名册」开弹窗（doConfirm :106-205→DialogUtil :190-200） | 「工资名册」按钮 tddbDlg :179-188（sel 判断） | 交互直映；六道闸缺入 ④P14 |
| ①直映 | P3 | btn_close 关闭（:307-309） | 弹窗「关闭」按钮 | 直映 |
| ②通路 | P4 | 弹窗 tc90 员工列表（REQ-tddb_dialog_export-tc90Store-Q 同号；旧条件 :65 复杂区间串+16 列） | iquery 同号直用（等值 atb930 参数；5 列 atc900/aac003/aac002/atc905/atb90r） | 通路替换＋**缺陷：atb930 键取 sel.atb900→恒空实证（§一）**；列差/条件差入 ④P15 |
| ④真缺口→**已实施候验**（299 批） | P11 | 主面条件 9 件（aab00a/aab998/aab020/atb904/atb90y/atb90aa/atb90t/aab00e/atb931；新侧仅 aab004__like） | salary.js tddb.q 组合条件 9 件（QueryExecutor __fx 绑参） | 已实施候验（299 批摘池·清册 P11 行随动） |
| ④真缺口→**已实施候验**（299 批） | P12 | **主面 store 视图域**（v_ab01_tb90_tb93Store_L 联查：atb930/atb931/atb90aa/atb90ae/aab00e/atb906/atb90t 列域；新侧 TB90 裸表 7 列＝**store 错挂根因行**） | tb90Store 根修＝绑 v_ab01_tb90_tb93Store_L 视图（195 批缺陷申报①兑现·295 批判定表裸表锚随批勘正） | 已实施候验（299 批摘池·清册 P12 行随动） |
| ④真缺口→**已实施候验**（299 批） | P13 | 选行带出 doCheckSelect（connect :30＋:38-55 atb90ae 三支/atb90aa 两支推算） | 选行带出已接（atb90ae/atb90aa 推算件·运行时带出演证实拍） | 已实施候验（299 批摘池·清册 P13 行随动） |
| ④真缺口→**已实施候验**（303 批回执 304） | P14 | doConfirm 六道闸（:116-175 六门+文案×2+form_2 带出） | salary.js tddbDlg 六道闸串行 first-hit：门 1「请选择一条结算单元信息！」verbatim（**勘正**＝旧实现「先选结算单元行」自创文案）＋门 2「请输入工资所属年月！」+atc932 同步＋门 3/4＋门 5-8=POST /wb/tddb-confirm-gate 新端（WorkbenchController·count 键域忠实 TC93 atc937 串比较/atc932::numeric/atc931::numeric/atb930·TC90 atb90r='2'+aae002=atc931·文案标点 verbatim）＋主面三件（工资年月 picker/社保年月 readonly＝jsp:161/次数下拉 1-5＝jsp:158-:173 同构）·实弹 W1-W9 六态串行全绿（probe303 run3-7·门 5 n=5 跳过支 W9 真点） | 已实施候验（摘池·04-gap §二 I025 P14 行） |
| ④真缺口→**已实施候验**（297 批） | P15 | 弹窗 AA90 acb208='0' 门（:82-89）＋tc90 列表条件区间串/16 列（:65/:139）＋后三步链（导出保存 flag='0' :108＋生成名头 :120＋specialExport2 :137＝三 proc 297 批全移植）＋「模板细项存在变动」提示 :105 | salary.js tddbExportNew〔FLAG 门文案 verbatim→导出保存 isall'0'→名头→CSV 重建〔specialExport2 恒死四象定谳＝A55 已裁〕〕＋两 proc＝TdWageCases.kt daochuBaocun/shengchengMingtou〔黄金对拍名头 header 逐字全等＋导出全量 1613=1613〕 | 已实施候验（297 批摘池·清册 P15 行随动·有意差异四条申报） |
| ④真缺口→**已实施候验**（297 批） | P16 | btn_excel「导出全部工资名册」整链（隐藏但连接活双证齐：connect :21＋display:none :20＋doExcel :157-190〔⭐文件名归属勘正＝实在 tddb_dialog_export.js·295 判定表注记 tddb_cont.js :157-305 勘正〕；flag='1' 全量；8 列 tc90 联查 :181） | salary.js tddbExportAll〔导出保存 isall'1' 全量→CSV·文件名 unitName+atc931+「工资名册.csv」〕＋导出保存 proc＝daochuBaocun〔旧 display:none 隐藏活键＝新侧三键全可见可用重建·A55 同族〕 | 已实施候验（297 批摘池·清册 P16 行随动） |
| ④真缺口→**已实施候验**（297 批） | P17 | id_choose「勾选导出名册」整链（隐藏但连接活双证齐：connect :23＋display:none :39＋doChoose :311-354；prc_工资名册勾选保存 8 参 297 批移植；alert :335 调试残留不复刻） | salary.js tddbExport〔勾选串→勾选保存 8 参→勾选过滤 CSV〕＋gouxuanBaocun〔游标 NOT EXISTS 五条件防重 verbatim·xiugaiMuban 方言改写 EXCEPT/LIMIT 1·黄金对拍两支落行 diff=0/178×2·多值串报错同构〕 | 已实施候验（297 批摘池·清册 P17 行随动） |
| ④真缺口→**已实施候验**（299 批） | P18 | jsid_all「显示全部」＋jsid_quick 快查（:37-38 connect；quick 同喂 :74-75） | 「显示全部」全量拉行＋快查同喂条件（salary.js tddb 页签） | 已实施候验（299 批摘池·清册 P18 行随动） |
| ④真缺口→**已实施候验**（295 批） | P19 | 主面 grid toolbar export="1" print="0"（tddb_cont.jsp :136，读面导出工具栏） | salary.js tddb 页签「导出」split-button 双支〔tddbExpServer :404＋tddbExpClient :411·TDDB_COLS 7 列 :402·模板 :753-759〕→POST /interaction/export-csv（REQ-tddb_cont-tb90Store-Q·**store=v_ab01_tb90_tb93Store_L〔299 批 P12 根修对齐·295 时点 tb90Store 裸表口径已勘正〕**）全量 CSV＋客户端当前页 Blob；实弹 tb90 929 行形状逐支验证〔BOM/表头/="58202"/"" NULL/前导零="01"/日期 2019/08/08/文件名 verbatim export.csv/audit 留痕〕 | 已实施候验（295 批摘池·清册 P19 行随动·导出族承接件同族共用） |
| ④真缺口（附件级）→**已实施候验**（303 批回执 304） | P20 | 弹窗 foot 提示行「如果发上个月的工资…」:164＋jsid_form_tb93 只读带出 15 字段＋js_titlepane 动态标题 :73 | 三件全落：foot「提示：如果发上个月的工资，则虽合同已终止，但仍需结算上个月的工资;」verbatim（**实文半角 ;**＝铁律 10 回源 tddb_dialog_export.jsp :162-:166 勘正转述全角）＋带出区 **13 字段**（desc :44-:124 计数勘正＝「15 字段」笔记误记）TDDB13_COLS 三列 grid=tddb.unitRow 反查行快照＋动态标题「导出生成工资名册（工资所属年月X）,第N次」（:73 setTitle·开窗时刻快照串=旧 dialogData 同语义） | 已实施候验（摘池·04-gap §二 I025 P20 行） |
| ⑤新增 | P21 | — | 工作台化形态（atc931/atc932 默认 _now＋atc937 1-9 手输＋log 面板＋wb-pager＋wb-dsf-tip 标注） | 形态新增（无旧对应） |
| ⑥死 | P22 | 死件组：doChangeAtc931/doChangeAtc932 死函数（connect :24-25 注释态）＋死 DS×2（tc93/tc94Store_save JSP :21-22）＋死 REQ（tc93Store-Q XML :48 无挂）＋注释死块 4 段（:129-133/:135-141/:179-188/dialog :191-223+:227-298） | 无（零复活） | 死面结案 |

计数：①3＋②1＋④10（型④ 9＋附件级 1；已实施候验 4＝P19〔295 批〕＋P15/P16/P17〔297 批〕·真缺口余 5＋附件级 1）＋⑤1＋⑥1＝16 行；**④表行 9＋附件级 1＝10**。〔299 批回执 300：④P11/P12/P13/P18 已实施摘池＝4 行（P12 store 根修绑 v_ab01_tb90_tb93Store_L）；单301 T1.3 勘正：原记「②P3/P4＋④P11/P12/P13/P18＝4 行」表述歧义删除——②族无 P3 行（②表仅 P4 一行·:71 ②通路 tc90 员工列表 iquery 同号直用系 152/112 批既施非 299 摘池域），摘池 4 行全在④族〕

## 四 判定

- **已接·半链**（发现 7 维持）：主面查询/弹窗打开/关闭直映，弹窗 tc90 列表通路替换；导出面只接检测腿（PRC_修改工资细项模板），后三步 proc 三件未移植（212 ✗×3），btn_excel/id_choose 双隐藏键整链未接。〔**297 批更新＝半链升全链**：三 proc 全移植＋三导出键真接〔落库面 verbatim＋下载面 CSV 重建＝specialExport2 恒死定谳 A55 已裁〕·AA90 细项空门前端门省略＝有意差异申报〕
- **有意差异备案（维持 04册 :144 行 13 判语）**：tddb 三导出键串联→新侧单键单腿。
- **本批新申报缺陷 2 件**（§一）：store 错挂（根因）＋atb900/atb930 错位（下游）——Q 通道对照实证（41501→3 行/61434→0 行）；因 PRM_FLAG 恒'0' 怪癖 + 检测单腿，错位在现行面**症状静默**（无导出落库），候导出族施工批一并修（修法：主面改挂视图 store 或显式联查，弹窗/proc 取 sel.atb930）〔**297 批兑现**＝tddbDlg 经联合视图 v_ab01_tb90_tb93Store_Q 以 atb900 反查 atb930（salary.js :373-383·真发现12 根修落码）〕。
- **新发现考据勘误申报 1 件**：04册 :45 DECODE 归属张冠李戴（§二 2.3）——候标注式追记，原文不动。
- **02册微勘申报 1 件**：:89「debugger js:96,112,335」→ 实为 debugger×2（:96/:112）＋alert(paraIn)×1（:335）；:76/:281 等 tddb/tddaf 行号系快照漂（±1~±22），语义均准。

## 五 隔离月候选

1. **tddb 导出全链实弹**（写库：INSERT TC93/TC94＋ATC93P 按 ATB90Y/ATB90AC 语义）：真数据单元走 btn_excel_new 四步→specialExport2 产物 vs 旧 8091 产物双跑逐列 diff（豁免序列/时间戳）；验证 PRM_FLAG 恒'0' 下提示分支死、导出保存 ATC93P='0' 恒落表形态。
2. **勾选保存腿**（P_ATC900 勾选串 8 参；两 INSERT 块分支语义+DECODE(ATB90Y) 免审）：候隔离月编译态实测（PKG_工资发放 INVALID 在册＝铁律1 双轨，旧源实文已 corpus 在册）。
3. **全量导出腿**（flag='1' 含离职）：同上双跑口径。
4. **差集二 `AND ROWNUM=1` Oracle-ism 候选缺陷（215 批新证·候裁勿径改·静态对拍未实弹）**：xiugaiMuban 差集二（TdWageCases.kt:404-410）`AND ROWNUM=1` 系旧源 Oracle-ism（body:261）照抄进 PG SQL——PG 无 ROWNUM，`cnt>0` 支若执行必 42703「column "rownum" does not exist」→ :414 catch → appCode=-1「获取缴费月数失败…」（文案与旧 :275 EXCEPTION 同形·成因不同）。e2e 双态（bc62:186-189）均断 appCode==1 实测绿→探针时点两态 cnt 必=0，**cnt>0 支未被 e2e 覆盖**；cnt>0 新侧可达（TdSettleSupport.kt:176 置 atc93w='0'）〔**216 验收⑻1 勘正＝可达性锚误挂（217 勘误批 n①·标注式原文不动）**：:176 系 TC93 行默认值 map·与 xiugaiMuban 零调用关系；**真调用方＝TdWageCases.kt:520**（`override fun handle(params) = c.xiugaiMuban(params)`·case handler·网关 REQ 分发）＋定义 :384·cat -n 亲读实锚（TdRosterCases.kt:66 atc93w='0' 默认值行佐证 :176 所在段系 map 非 caller）·隔离月实弹走网关 REQ 通道〕。候隔离月真单元实弹定谳；若裁准修复＝`LIMIT 1` 子查询（须与「怪癖忠实」口径并案裁决）。

## 六 复测指引

1. 8091 只读探针复跑：`python3 work/probe195_live.py`（tddb 主面 3 键+条件 label+弹窗 6 键可见性+双隐藏键实拍+typeof 四函数+foot 提示）。
2. 8080 Q 通道错位对照：`curl -s 'localhost:8080/interaction/REQ-tddb_dialog_export-tc90Store-Q?store=tc90Store&atb930=41501'`（3 行）vs `atb930=61434`（0 行）；主面 REQ `store=tb90Store` 回 `"table":"TB90"`（裸表直证）。
3. corpus 复核：dump 四 proc 行锚（:193/:796/:93/:277）＋怪癖双分支同赋'0'（:258-262 区间）＋DECODE :646。
   〔197 勘误追记〔行漂族第七例·196 验收备案⑴〕：怪癖区间实锚＝PRM_FLAG 双分支同赋 '0' **:266-270**（IF TAB_MIN2.COUNT=0…PRM_FLAG:='0' ELSE PRM_FLAG:='0' END IF，本批 grep 复验命中）；:258-262 系引注粗漂 8 行，原文语义不动。〕

## 七 R 核销与归属裁决

- **R072 补挂（本档正主）**：盘点表 :83 全行亲读＝「R072 | 工资域(04) | :145 | 一致（怪癖忠实） | 修改工资细项模板 PRM_FLAG 恒 '0'，两差集分支=错误面（工资发放 body:193 起） | 写表金额状态 | 批1」；源锚 04册 :145 亲验命中（＝行 14「PRM_FLAG 恒 '0' 怪癖同构（TdWageCases.kt:384-417 注释）」）；旧源 body:193 起＝dump :193 亲读 ✓；怪癖新侧照抄锚 TdWageCases.kt :30 头注。三点互洽→R072 归 I025-tddb，00-总表 :78/00b:133 本批落挂。〔**215 批复核勘正（标注式原文不动）**：04册现行版实测 :145＝表行13「tddb 弹窗三导出键串联」·**PRM_FLAG 行真锚＝:146**（§12 表行14）——195 批「:145＝行 14」系锚漂 +1 之误记（盘点表工资域段锚列系统性错位族又一例·I064 §七勘误2 互洽·归对账批重钉）；判词「怪癖忠实」复核维持（双侧实文对拍六行在 215 批考据材料 A/B 段）〕
- **R063 归属裁决（单据任务③·双证制）**：
  - 证①：盘点表 :74 全行亲读＝「R063 | 工资域(04) | :40 | 一致 | **重算经济补偿金** | 写表金额状态 | 批1」（实锚 ：74，指导方自纠行漂在案）。
  - 证②：源锚 04册 :40 亲读＝行 11「重算经济补偿金 | **tddx 重新计算键** | PRC_计算补偿金 body:1210 | tddx 重算键 | 同名 proc（TdWageCases.kt:182-251） | 一致」——旧源调用面落 **tddx 重算键（I030-tddx 域，PRC_计算补偿金）**，非 tddb。
  - 两证互洽→**改判：R063 真身＝重算经济补偿金（tddx 域），00b:133/00-总表 :78 现挂 tddb 系错挂**。落法＝勘误追记式〔195 裁决〕：00b:133、00-总表 :78 R 列标注修正（原文不动注记式）；R063 在 tddx 侧的补挂候指导方裁（I030 R 核销已定谳三行 R062/R074/R251 在册，本批不径增）。R063 相邻三例（R061/R157/R192）189/191 批已定谳在案，本件为同连环第六例收口。
- **对账批联动注记**：盘点表工资域段锚列系统性错位（R057-77 段）与 R 总账 R064-77 整体 -1 两件维持候对账批（本批 R072 :83/R063 :74 两行实锚亲读无漂，不改该两件口径）。

## 八 运行时一证（8091 只读探针＋8080 Q 通道，verdict=true）

- 证据：work/probe195_live.json＋work/tddb_live.png＋tddb_dlg_live.png（JSESSIONID 取 cj_legacy_local.txt；replay2 本地 Tomcat）。
- 主面：3 键 label 全活（查询/重置/工资名册）；条件 label 实读 13 项（form_1 10 件+form_2 3 件）全数命中；pageerrors 空。
- 弹窗（DialogUtil 直开，dialogData 真值 atb900=61434/atb930=41501，只读）：六键实拍——btn_excel_new「导出工资名册」可见／**btn_excel「导出全部工资名册」visible=false 隐藏实拍**／**id_choose「勾选导出名册」visible=false 隐藏实拍**／jsid_all「显示全部」可见／jsid_quick 可见／btn_close「关闭」可见；typeof doExcelNew/doExcel/doChoose/doClose 全＝function（**隐藏但连接活运行时半证：藏键实拍＋函数体在＋connect 静态 :20-24，三证齐**）；foot 提示文本命中；js_titlepane 标题动态串逐字。
- 选行带出运行时未演（主面网格无数据行可选，查询键重放环境 REQ 不点——只读纪律），活体以 connect :30＋函数体 :38-55＋02册 :70 叙述三重静态证申报。
- 旧弹窗 tc90 查询重放环境返回 0 行（rsCount=0）＝环境性（REQ 重放不达），不影响键面/隐藏态断言；行级对照以 8080 Q 通道为准（41501→3 行/61434→0 行）。
- 只读纪律：未点任何导出/提交写键 ✓。
