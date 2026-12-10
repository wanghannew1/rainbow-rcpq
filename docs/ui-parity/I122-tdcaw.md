# I122-tdcaw 特殊情况说明 — B1 第 16 份（全键级）

> 指导单 20261207-197（worklist 顺位第 11）；基线 238ac12；双副本 4 文件 IDENTICAL
> （src/main/webapp ↔ work/rcpq_backup_20261126_pre_fresh/{pages,lemis/pages}/td/c/aw/ 逐件 diff）。

## 一 甄别

| 项 | 值 |
|---|---|
| 旧页 | 人才派遣管理→员工异动/补退费管理→特殊情况说明＝`pages/td/c/aw/tdcaw_cont.jsp/js`（双页签整页）＋导入弹窗 `tdcaw_dialog_import.jsp/js` |
| 三证 | ①菜单树文档＝角色界面清单 **派遣前台.md:1055-1076**（登记段含字段面/按键→接口全映射；健康度行「◻ 装载复测✗(卷66)·源库同败忠实(A/B 8090): tc06Store」——本批运行时复测见 §八双口径）；02-财务与社保经办.md:211／04-社保经办全流程.md:223（「保存/查询/导入/删除/新增 ⛔ PKG_财务死」旧总账口径并记 §七）✓ ②DS rowSetName＝**TC06 / TC06_BP**（tc06Store/tc06Store_form/tc06Store_grid/tc06_bpStore/tc06_bpStore_1 五件，c/aw/*.ds.js 亲读）✓ ③cont.js setInteraction 实挂＝**REQ-tdcaw_cont-tc06Store-Q/S/query 三命名族**（:93/:102/:105/:115/:135 实锚）✓ |
| 新侧 | special.js「专项登记导入」页签 **tc06 特殊情况**（special.js:24-25：`{key:"tc06", id:"tc06_bp", label:"特殊情况", sheet:"特殊情况说明报盘", …}` 22 列；页签挂载 special.js:136 区＝00b:145「已接」）＋**TdbpImportCases.kt 两 proc 注册**（:2942 PRC_特殊情况导入提交/:3011 PRC_特殊情况导入校验） |
| 判定 | **已接（导入链全：导入/校验/提交/模板下载/批次双网格）×登记表单面＋导入查询面两整页真缺口**→④ 2 行；旧侧自身死件 3 组（§2.3） |
| 域 | 结合部；册 08、11；R155、R172、R249、R267（＋R156 补挂本批，§七） |

## 二 旧系统全链（回源实文）

### 2.1 tab1「特殊情况登记」（tdcaw_cont.js :1-148；JSP :27-210）

- **qs_1 快查**（:4-6）：bindingVars `aae100='1' and atc06z='0'`；popup 三列（身份证号/姓名/异动年月）configId=tc06；onSelect→qsSelect :98-107（row.atc060→tc06Store condition＋REQ-…-Q 查询→form_1 bind row0）。
- **qs_aac002 捞人**（:11-12，QuickSearch configId=v_tc90_tb90_tb93）：onSelect→qsSelectAac002 :40-62——**doAdd() 重置行后 10 字段逐项 setItemValue**（aac001/aac003/aac002/aaa030/aaa031/atc900/atb930/atb931/aab001/aab004）；onClear→resetForm :74-79（仅 clearStateNoEvent；:75-77 三行注释死块）。**:43 第二处 debugger 实存**。
- **表单 23 字段**（JSP :43-200）：aac002〔捞取〕/aac003 姓名 ro/atc061 异动原因〔码表〕/aaa031 险金户头名称 ro/aab004 单位名称 ro/atb931 结算单元名称 ro/atb90s 公积金比例%〔码表〕/aae002 业务年月/atc062..067 六险异动情况〔各码表〕/atc06a..f 六异动截止年月/aaa301 调整后养老缴费基数/aaa304 调整后失业缴费基数/aae013 备注。
- **键 3 件**：新增 btn_add→doAdd :63-68（tc06Store reset+addRow({})+bind+qs_aac002.clearStateNoEvent）；保存 btn_save→doSave :110-123（form validate→**置 atc06z='0'〔是否锁定〕/aae100='1'〔有效〕**→REQ-tdcaw_cont-tc06Store-S save→「保存成功！」）；删除 jsid_del→doDel :126-148（行状态 NEWMODIFIED→「无可操作数据！」；否则 confirm「此操作不能回退，是否确认删除该条数据?」→**aae100→'0' 逻辑删**〔铁律 8 原生形态〕→REQ-…-S save→「删除成功！」+doAdd()）。
- **doCheckBujiao 死参实锤**（:80-89，jsid_aae002 onBlur connect :16）：`/^\d{4}?(?:0[1-9]|1[0-2])/g.test(aae001)`——**测的是未声明变量 `aae001`（应为局部 aae002_）→非严格模式 ReferenceError→业务年月 blur 即抛异常**＝校验腿功能死（静态三证：connect :16＋函数体 :83＋运行时只读未 blur 不触发〔探针 pageerrors 0，§八〕）。
- **:8 debugger 实存**（page_init 内）。

### 2.2 tab2「特殊情况导入」（tdcaw_cont.js :21-22/:69-97；JSP :211-304）

- **form_2 条件 5 件**：aac002/aac003（like）/atc061 异动原因〔码表〕/atc06z 是否锁定〔码表〕/aae002 异动年月（JSP :226-256）；btn_query→doQuery :90-97（createCondition(form_2)＋手拼 `aae100='1' and atc06z ='0'`＋REQ-tdcaw_cont-tc06Store-query）；btn_reset→resetForm2 :69-73（tc06Store_form reset+bind）。
- **grid_1 2+21 列**（tc06Store_grid，single，JSP :269-296）：fixed aac002/aac003；header 21 列＝atc061〔码表〕/aae002（**挂 lemis_codelist_aae002 年码表**＝渲染借码表，与 I142 view1 atb994 同族）/atc062..067 六列〔各码表〕/atc06a..f 六列/aaa301..306 六列/aae013；toolbar **btn_import 导入特殊情况信息**→doImport :26-39（DialogUtil 直开 tdcaw_dialog_import.jsp「特殊情况导入」，onComplete doQuery()）。

### 2.3 导入弹窗（tdcaw_dialog_import.js :1-139；JSP :1-140）

- **双页签**：tab1「导入数据」（jsid_grid_1，tc06_bpStore）＋tab2「失败数据」（jsid_grid_2，tc06_bpStore_1）（JSP :62-:103 区亲读）；**键 4 件全在 tab1 ButtonGroup**（JSP :95-98）：id_down 特殊情况导入模板下载/jsid_import 导入/jsid_commit 提交/jsid_close 关闭（运行时 4 键全活实拍 §八）。
- **jsid_aae002 异动年月**（:1/:8）：`unieap.dateFormat(当前DB时间,'yyyyMM')` 预置＋onBlur→**弹窗版 doCheckBujiao :12-21（正确版：test(aae002_)）＝与 cont.js :83 死参 aae001 成复制走样对照链**。
- **doImport**（:58-98）：**:59/:66 两处 debugger 实存**；`lemis.imp.Import("tc06_bp", {aae002})`→回调 `ace100_ = data['ce10'][0]`（**:71 赋值目标为未声明全局 ace100_**）→**PKG_派遣批量导入.PRC_特殊情况导入校验**(ace100_, aae002_)（:74-91；appCode=-1→errMsg 弹窗→doQueryTab1("check")；否则「数据导入成功！」）。
- **doCommit**（:29-57）：**`if(!ace100) return;`（:30-32）——`var ace100 = null`（:2）全文件从未被赋值（doImport 赋的是 ace100_）→提交键恒静默 return＝死锁**（静态三证：:2 声明＋:71 赋值目标错位＋:30 读取；写键只读纪律未点，运行时不证）。其后可达分支＝checkIsHave（HQL 直调 `select count(*) from TC06_BP where ace10a='3' and ace100=`＋ace100）→**PKG_派遣批量导入.PRC_特殊情况导入提交**(ace100, aae011)（:33-52；「数据提交完毕！」/errMsg→doQueryTab1("commit")）；else「没有符合条件的数据!」（:53-56——11册 :394 tc06 门文案正主）。
- **doQueryTab1**（:100-130）：**:101 第三处 debugger**；check 分支＝符合 ace10a='3'→jsid_grid_1／不符合 ace10a='2'→jsid_grid_2（:104-114）；commit 分支＝成功 ace10a='1'→jsid_grid_1／失败 `ace10a in ('0','2')`→**:127 `id_grid_1.getBinding()`——JSP 实 id=jsid_grid_1/jsid_grid_2，`id_grid_1` 不存在＝死引用**（commit 分支失败网格刷新腿 TypeError 静三证）。
- **doExp 模板下载**（:131-139）：**:132 第四处 debugger**；`specialExport1(hql="", filetype="xls", filename="特殊情况说明导入模板", fields="", module="tc06_imp")`（实锚 :131-140；11册 :411 引「tddaf :128-135」系漂锚——197 勘误批 d 已落标注）。
- 批次行状态机 ace10a：**0 待校验失败／1 提交成功／2 校验拒绝（ACE10B 落原因）／3 校验符合**（proc 实文 §2.4）。

### 2.4 proc corpus 逐段（旧源实文亲读；**铁律1**：PKG_派遣批量导入＝INVALID 三包在册〔CLAUDE.md〕，corpus 取材双轨制＋运行时证据 e2e_import_sys.py tc06_bp 全链 51 断言实弹在册）

dump＝work/pkg_all/PACKAGE_BODY_PKG_派遣批量导入.sql（8453 行）；**08链 :53 proc 锚 (:3358/:3688) 系 +1 漂——dump 实文 :3357/:3687（tc07 行同病，197 勘误批 c 同族），本册以 dump 为准**。

| proc（dump 锚） | 旧（亲读逐段） | 新侧 | 一致性 |
|---|---|---|---|
| PRC_特殊情况导入校验 :3357-3686 | 4 参（PRM_ACE100/PRM_AAE002/2 OUT）。**三表月确认门槛**（:3368-3394）：TC9W atc9w8='3'＋aae002→「…社保增减变化已经确认，无法再办理该月的特殊情况登记」；TC9W1→医保；TC9U→公积金。游标 TC06_BP WHERE ACE10A IS NULL AND ACE100=（:3396）：N_OK=3＋ACE10A:=3→**五重 REPLACE**（CHR13/CHR10/CHR9/x→X/空格×AAC002+AAC003 双字段 :3407-3417）→PRC_PARSE_AAC002 身份证校验（败「公民身份证号码不合法|」）→AC01 按 AAC002+AAC003 查 AAC001（NO_DATA_FOUND「未查询到基本信息|」）→TC06 重复登记检查（AAE002+AAC001→「特殊情况已经登记，不允许重复登记|」）→PRC_代码项判断 ATC061（IFBL='1'）＋**六险异动情况至少一**（ATC062..067 全 NULL→「【各险种异动情况】至少填写一个|」:3472-3478）＋ATC062..067 代码项×6（IFBL='0'）→**六截止年月 TO_DATE(+01) 格式校验**（ATC06A..F→「【X异动截止年月】格式不正确|」:3504-3580 区）＋**六基数 TO_NUMBER 格式校验**（AAA301..306→「【调整后X缴费基数】格式不正确|」:3581-3620 区）→**条件必填×2**：ATC061='02'→ATC06C 必填「…【02-享受生育津贴】…【医保异动截止年月】不能为空||」/ATC061='03'→AAA301 必填「…【03-社保基数调整】…【调整后养老缴费基数】不能为空||」（:3621-3636）→V_MSG 非空 RAISE→UPDATE TC06_BP SET ACE10A=N_OK, ACE10B=V_MSG WHERE ID（:3663-3670）；OTHERS→-1「批量导入特殊情况信息校验出错，错误信息：…」 | TdbpImportCases.kt **checkSpecialCase** :2146 起（三门槛 :2147-2153 同文案/五重 REPLACE :2167-2171/parseAac002/TC06 重复/六至少一/格式校验/02·03 条件必填）＋注册 :3011 | 逐段一致（e2e tc06_bp 校验腿实弹通过） |
| PRC_特殊情况导入提交 :3687-3806 | 4 参（PRM_ACE100/PRM_AAE011/2 OUT）。SYS_ORG_USER_UNIT 查经办人（败-1「查询经办人信息出错…」）→游标 TC06_BP WHERE ACE10A='3' AND ACE100=→**三发号器** SEQ_TC06_ATC060/SEQ_SYS_BAZ001/SEQ_SYS_BAZ002 NEXTVAL（:3718-3723）→TC06 行组装：AAC001/AAC002/AAC003/ATC061〔代码项判断 IFBL='1'〕/AAE002/ATC062..067〔×6〕＋**十二列照抄 ATC06A 怪癖**（:3767-3778 亲读〔199 勘误 a·198 验收行漂第八例：十二列真锚 **:3779-3791**，:3767-3778 为段前文〕：`R_TC06.ATC06B := TO_NUMBER(REC.ATC06A)` 起 ATC06B..F 六截止年月与 AAA302..306 六基数**全部误用 REC.ATC06A**——旧侧复制粘贴 bug 在册实文）＋ATC06Z='0'＋AAE011/017/036=SYSDATE/019/020/022 七经办→INSERT INTO TC06 VALUES R_TC06（OTHERS→**「插入合同信息出错」＋SQLERRM**〔文案复制残留〕:3791-3795〔199 勘误 a：该文案真锚 **:3803**，:3791-3795 为 OTHERS 段全跨度；:2279 同文案＝复制源〕）→UPDATE TC06_BP SET ACE10A='1' WHERE ID；E_EXCEPTION→UPDATE ACE10A/ACE10B；OTHERS→-1「批量导入特殊情况信息提交出错…」 | 同文件 **commitSpecialCase** 段＋注册 :2942；**十二列照抄忠实保留并头注**（Kt :2243「忠实 bug: ATC06B-F 与 AAA301-306 全部误用 REC.ATC06A(原样保留)」＋:2258-2259 atc06a×12 实落） | 逐段一致（含忠实 bug 保留；e2e tc06_bp 提交腿实弹通过） |

## 三 新系统对照

- special.js tc06 项（:24-25）：id=tc06_bp／label=特殊情况／sheet=特殊情况说明报盘／22 列；**needYm 年月块透传**（:90 注「弹窗透传参数(模板列之外): 年月块 tc06/tc07(落行 NOT NULL)」＝旧弹窗 aae002 预置+落行语义）；模板下载 `/import/sys/tc06_bp/template`（special.js downloadTemplate :159-171 区）＝引擎元数据反向生成（模板差异=08 册台账口径〔11册 :411 判语〕）。
- **checkIsHave 门忠实补齐**（special.js :136-138 注释亲读）：「旧弹窗 checkIsHave 门(tdcbf:25/tdcbi:26/**tdcaw:33**/tddaf:32/tddx_imp:26 doCommit)：点击先服务端实数符合行(ace10a='3'), 0 行 → 各弹窗提示语(gmsg, 8 支"无可提交数据!", tc06"没有符合条件的数据!")且不调过程；过程侧空选集本就静默空转, 门在前端=忠实补齐」——gmsg 同文 special.js:26（11册 :394 R267 正主）。
- 两 proc 注册名直映（TdbpImportCases.kt :2942/:3011）＋e2e_import_sys.py tc06_bp 全链断言（:289-331 导入+校验+提交）51 断言在册。
- PG 对象：tc06/tc06_bp 在册（to_regclass 本批亲测）；TC06 主键 atc060 发号器 seq_tc06_atc060 同族在册。
- **真缺口**：tab1 登记表单面（3 键+双快查+23 字段+保存置标/删除逻辑删）＝special.js 无对应面（special.js 只有导入链）；tab2 导入查询面（2 键+5 条件+21 列网格）＝同缺——TC06 行级查询/登记在新工作台无入口。

## 3.2 ③.9 按键对应关系（六类闭合；行口径＝表行）

| P | 旧（实锚） | 新 | 类 |
|---|---|---|---|
| P1 | 弹窗导入 jsid_import（lemis.imp.Import("tc06_bp") :62-64） | /import/sys tc06_bp 22 列模板直映 | ① 直映 |
| P2 | 校验 proc（PRC_特殊情况导入校验 :74-91 调用） | checkSpecialCase 直调 | ① 直映 |
| P3 | 提交门 checkIsHave＋提交 proc（:33-52） | 门=前端忠实补齐（gmsg 同文）＋commitSpecialCase | ② 通路（有意差异备案：门由前端补，special.js :136-138 自注） |
| P4 | 模板下载 doExp（specialExport1 module=tc06_imp :131-139） | /import/sys/tc06_bp/template | ② 通路（引擎反向生成） |
| P5 | 弹窗批次双网格（jsid_grid_1 导入数据/jsid_grid_2 失败数据＋ace10a 四态） | loadBatch 行列展示替代 | ② 通路 |
| P6 | tab1 登记表单面全件（btn_add/btn_save/jsid_del 3 键＋qs_1/qs_aac002＋23 字段＋保存置 atc06z/aae100＋删除 aae100→'0' 逻辑删） | **零面**（TC06 登记新工作台无入口；PG tc06 在册可对接） | ④ 真缺口（池④强·界面件） |
| P7 | tab2 导入查询面全件（btn_query/btn_reset 2 键＋form_2 5 条件＋grid 21 列＋btn_import） | **零面** | ④ 真缺口→**已实施候验**（299 批摘池·清册 P7 行随动＝special.js tc06 页签 tab2 查询面：2 键＋form_2 5 条件＋grid 21 列·aae002 码表渲染随注） |
| P8 | 弹窗提交键死锁 doCommit（ace100 恒 null :2/:30 vs 赋值 ace100_ :71） | 新侧 commit 无此死锁（r.ace 正常取值） | ⑥ 死面（旧侧自身死；静态三证·写键未点） |
| P9 | tab1 业务年月校验死参 doCheckBujiao（test(aae001) :83→ReferenceError） | 新侧年月校验活（弹窗版 :15 正确式对照） | ⑥ 死面 |
| P10 | commit 分支失败网格刷新死引用 id_grid_1（:127，JSP 实 id=jsid_grid_1/2） | 新侧无此腿 | ⑥ 死面 |

计数行 vs 表行机械对点：①2＋②3＋③0＋④2＋⑤0＋⑥3＝**10 行**（P1-P10）✓〔299 批回执 300：②P7 tab2 导入查询面已实施摘池〕

## 四 判定

**已接（导入链五件全：导入/校验/提交门+提交/模板下载/批次双网格——special.js tc06 页签＋两 proc 直映＋e2e 实弹）×登记表单面＋导入查询面两整页真缺口**。域=结合部。旧侧自身死件 3 组（提交键死锁/校验死参/死引用）随档备记勿移植；「PKG_财务死」旧总账口径〔04 手册 :223〕与 proc INVALID 实况双记（§2.4 铁律1＋e2e 实弹＝行为面活，文档判死系依赖包编译态口径）。

## 五 隔离月候选

1. tab1 登记面移植实弹：保存置标（atc06z='0'/aae100='1'）＋删除逻辑删（aae100→'0'）＋捞人 10 字段逐项落行链；
2. PRM_AAE002 三门槛实弹（TC9W/TC9W1/TC9U atc9*8='3' 月确认态下校验拒绝文案逐字）＋ATC061='02'/'03' 条件必填两支；
3. 十二列照抄 ATC06A 怪癖行级对拍（旧 proc dump :3767-3778〔199 勘误 a：真锚 :3779-3791〕↔ Kt :2258-2259 同构已核，行级落库值对照候隔离月）。

## 六 复测指引

replay2 login 后 8091 开 `/pages/td/c/aw/tdcaw_cont.jsp`：双页签「特殊情况登记/特殊情况导入」；tab1 3 键活；dijit.byId('tab').selectChild(dijit.byId('tab2')) 切换后 tab2 3 键翻活实拍；码表族 gearcache 500×12 环境性（下拉值域空）；导入弹窗直开 4 键活＋五函数 typeof 全 function。probe197_live.json＋probe197_tab2.json 可复跑。

## 七 R 核销与归属裁决

**R249、R267 亲验保留；R155、R172 错挂候选申报（双锚核）；R156 补挂本册（双证）**：

| R | 盘点表锚 | 亲读结果 | 本批动作 |
|---|---|---|---|
| R249 | 市医保专项(11) :52 | 「B3 | tc06 特殊情况 | td/c/aw/tdcaw_dialog_import.js（父 tdcaw_cont.jsp）| tc06Store/tc06_bpStore 族+tdcaw:35 提交/:76 校验+REQ-tdcaw_cont-tc06Store-Q | 一致(通路替换)」——**吻合 tdcaw** | 保留（I122 主归属坐实） |
| R267 | 市医保专项(11) :394 | 「16 | tc06 门文案 | 「没有符合条件的数据！」[旧·代码] tdcaw:54 | gmsg 同文 special.js:26 | 一致」——**吻合**（弹窗 doCommit :53-56 门文案正主） | 保留 |
| R155 | 导入通道(08) :52 | 「一致 | tc05_bp」——08链 :52 实文＝tc05_bp 行（tdcbi:52）；**tc05_bp 调用面 grep＝tdcbk/tdcbi（意外险导入），tdcaw 调用面＝tc06_bp**〔grep 亲测〕——真身＝**tdcbi 意外险导入域**，I122 系初始错吸 | 摘除候裁申报（标注式；真主候挂 tdcbi 对应册） |
| R172 | 导入通道(08) :217 | 「一致 | tc05_bp」＋08链 :217 实文＝「tc05_bp | TC05_BP | 9 | 1 | special.js 意外险 | tdcbi_dialog_import.js:52 | PRC_意外险导入校验/提交 (:4911/:5084)」——盘点表原文行＋旧源调用面**双锚同指 tdcbi**；197 单预设「涉 tc06_bp 族」经回源不成立（tc06_bp 族 R 键＝R156，见下行） | 摘除候裁申报（标注式；rule 16 两侧列全——I122 侧本行＋tdcbi 侧候挂） |
| R156（补挂） | 导入通道(08) :167〔盘点表〕 | 「R156 | 导入通道(08) | :53 | 一致 | tc06_bp」——08链 :53 实文＝「tc06_bp | TC06_BP | 22 | 1 | special.js 特殊情况 | tdcaw_dialog_import.js:62 | PRC_特殊情况导入校验/提交」；**tc06_bp 全部用主 grep＝tdcaw 四文件**〔亲测〕——195 批自 I034 摘除后候挂，真主＝**I122-tddaw 坐实（双证）** | **补挂 I122**（00-总表 :88 摘注随带改挂注；00b :146 同源句随带） |

**微勘申报 2 件**：①08链 :53 proc 锚 (:3358/:3688) vs dump 实文 **:3357/:3687**（+1 漂族——与 :54 tc07 行同病〔197 勘误批 c 已落标注〕，本行随下批同式标注，原文不动）；②04 手册 :223「特殊情况说明 tdcaw ⛔ PKG_财务死」判死口径与本批考据（REQ 命名族通用通道活＋PKG_派遣批量导入 proc＝INVALID 但 e2e PG 侧实弹活）两口径并存——非勘误，属口径并记。

## 八 运行时一证（8091 只读探针，verdict=true）

work/probe197_live.json＋work/probe197_tab2.json（probe197_live.py＋tab2 补探可复跑）：

- tab1 装载：**DOM 层装载成功**（双页签 label 实拍「特殊情况登记/特殊情况导入」）；tab1 键 3 全活（btn_add「新增」/btn_save「保存」/jsid_del「删除」）＋条件 label 28 条全读（tab1 23＋tab2 5；aae013 为弹窗备注字段不计〔199 勘误 c：原记 29 系并入备注误计〕）；qs_1/qs_aac002/jsid_aac003/jsid_aae002 四件在册。
- **tab2 页签切换实拍**：dijit.byId('tab').selectChild(dijit.byId('tab2')) 后 btn_query/btn_reset/btn_import 翻 visible=true、tab1 键翻 false——**hidden＝页签未激活非死键**（首次探针 visible=false 三键由此解释）；切换后 pageerrors=[]。
- **卷66「装载复测✗」双口径**：本次 DOM 装载完成，唯**码表族 gearcache 500×12**（lemis_codelist_atc061 单查＋getMultiCodeList 8 联查＋tab2 族 9 联查全 500＝重放环境码表服务不达，下拉值域空）——与「源库同败忠实(A/B 8090)」环境性口径吻合，页面结构活。
- 导入弹窗直开：4 键全活（jsid_import「导入」/jsid_commit「提交」/jsid_close「关闭」/id_down「特殊情况导入模板下载」label 全实拍）；五函数 typeof 全 function（doImport/doCommit/doClose/doExp/doCheckBujiao）；jsid_aae002 预置读值''（渲染时序环境性，如实记）。
- pageerrors 总账：**0 条 JS 异常**（doCheckBujiao 死参未触发＝只读纪律未 blur 业务年月控件；console 输出 16 条＝12 条码表 500 环境性＋4 条 unload noise〔199 勘误 c 并注：原记仅 12 条 err〕）；截图 tdcaw_live.png/tdcaw_tab2_live.png/tdcaw_dlg_live.png。
- 只读纪律：未点导入/提交/删除/保存任何写键；doCommit 死锁/P9 死参/P10 死引用三件＝静态三证申报（§2.3），运行时不证如实标注。

## 九 ③.9 P6 兑现〔355 批·回执 356〕

**P6 tab1 登记表单面全件摘池＝已实施候验**〔池④ 40→39·强 3→2·(a) 158 恒＝实施摘池不动总数判例形·pending 52→51·已实施 106→107〕：

1. **T1 双端落地**：special.js b06 登记面＝3 键（btn_add 新增/btn_save 保存/jsid_del 删除）＋qs_1/qs_aac002 双快查＋23 字段整域（公民身份号码 readonly/姓名 readonly/异动原因 ATC061 required/险金户头名称 readonly/单位名称 readonly/结算单元名称 readonly/公积金比例（%）〔全角括号〕ATB90S/业务年月 required/六险异动情况 ATC062-067/六截止年月 atc06a-f/调整后养老·失业缴费基数/备注＝JSP :27-210 desc verbatim 亲读实录 work/ddcp355/355_kanA_tdcaw_src.log【B】段）；保存置标 atc06z='0'/aae100='1'＝doSave :105-122 等价；删除 aae100→'0' 逻辑删＝doDel :125-147 等价。
2. **铁律8 原生申报**（=本批架构定谳）：tc06Store REQ bean＝LemisBusinessMgrPoJo 无专用网关路由→InteractionGatewayController 默认 dispatcher 直落 UpdateExecutor——new 支 persist 发号（TC06.kt @Id @GeneratedValue(SEQUENCE,"SEQ_TC06_ATC060")·generatedPks 回传）/modified 支部分列 UPDATE（未带列不动＝253 课形制）/删除＝aae100→'0' 通用通道零拦截——**零列改造零 DDL 零网关拦截**，vs 337（tb90/91/92）/345（ac01）/349（tc40）需专用拦截路由＋bae_void 加列成架构对照（旧侧 aae100 本系逻辑删标记＝铁律8 原生形态）。
3. **六门文案 verbatim**（kanA【A】cont.js 亲读）：必录门「请校验必录项!」:120 半角叹号（与 353 hac「请校验必录项目!」不同 quirk 如实记）/「保存成功！」:117 全角/「删除成功！」:143/「无可操作数据！」:129（isNew 态删除门＝NEWMODIFIED 判定）/confirm title「提示信息」message「此操作不能回退，是否确认删除该条数据？」:145-147 半角问号/doAdd 后「新登记」hint。
4. **双快查承载形变申报**（349/353 先例形）：qs_1 已保存检索（旧 popup 400×200 三列·sql=(aac002 LIKE or aac003 LIKE) and @value＋fixed aae100/atc06z＋defaultRowNumber 30＝【C】段）→EP el-dialog 620px＋显式检索键＋__f0/__f1 like＋__join=or＋__fx fixed＝QueryExecutor 精确等价；qs_aac002 捞人（旧 popup 700×200 四列·sql=(aac002 LIKE or aac003 LIKE) order by atc900 asc＝【D】段）→EP el-dialog 760px＋十字段带回＝qsSelectAac002 :52-62 逐列等价；空结果「未检索到已保存的特殊情况信息」/「未检索到人员信息」＝新面承载文案如实申报非旧文冒充。
5. **码表 8 族**：ATC061/ATB90S/ATC062/ATC063/ATC064/ATC065/ATC066/ATC067 白名单扩（WorkbenchController＝aa10 值域实拍随注：ATC061 7/ATB90S 3〔12:12/12:7/7:7 冒号值无横线＝lxOpts 整串 v 兼容·varchar(20) 宽裕〕/ATC062-066 各 3/ATC067 4）；lxOpts 拆形＝query.js :383 同形本地副本。
6. **⑥死组申报不搬**：doCheckBujiao :83 死参 aae001（旧 blur 即抛 ReferenceError＝死支）＝kanA【A】:83 实锚如实记勿移植（册 §2.3 静态三证互恰）。
7. **seq 发号抬段先查结案**：seq_tc06_atc060=10000190≥tc06.atc060 max=10000190（probe S0-FH 首拍）——343 批全量 seq_offset 已抬 1e7 段＝**零抬段需求**；六绿 FLOOR-HEALTH 段 MAP 增 seq_tc06_atc060（352 裁④ 成规随批·17 PASS+2 INVENTORY+0 FAIL）。

## 十 实施备案〔355 批〕

**双层实弹**：probe355 16/16（run2 权威·带 900035700-749 与 ui 子带 750-799 互斥·W1-new 发号 10000191≥1e7＋W2-mod 部分列＋W3-del 逻辑删＋W3n-neg 通用执行器 0 行无 updated 键取材课＋OR 检索/捞人/codes/EQ 三断/AU+4/S9 账平）；ui355 12/12（run13 权威·真点击双层＝顶层菜单组「专项登记导入」→子页签「特殊情况(22列)」→#pane-tc06·U1 门半角 verbatim＋U2 捞人十字段＋U4 夹具载入＋U5 保存落库＋U6 删除逻辑删＋U7 NEWMODIFIED 门＋U8 码表+新增清空＋U12 零 pageerror＋S9 SWEEP 全零）。三重放全绿＝probe347 21/21＋probe349 12/12＋probe353 9/9。六绿＝seq_lineage355.sh 四 gate（smoke283 46/0+e2eB 24/24+e2eI 113/113+coverage 全 PASS·frame 只进不退零负）＋FLOOR-HEALTH。三证＝app52（PID 1350563＋jar mtime 03:07:43＋Started 03:07:51.220·重建史 app51→app52＝special.js b06-form class 入 jar·LaunchedURLClassLoader 恒行·work/ddcp355/355_runtime_three_proofs.log）。

**取材课**（废跑谱系如实＝ui run1-13＋probe run1 两废）：①psql INSERT..RETURNING 回两行（值+标签行）→splitlines()[0]（run1）②strict-mode「保存」子串双命中→get_by_role exact=True 8 处（run2）③子页签 label 系拼接形「特殊情况(22列)」非短名（run3）④**patch 手术课＝python replace 把 .click() 挤进注释内＝页签从未点击**（run4-6 三废跑·二分脚本全过定谳·patch 后必须核实文语法）⑤EP el-select 裸 input 被 placeholder span 拦→点 .el-select__wrapper（run7）⑥**同 label 双 form-item 课＝查询面(P7)与登记面同 label（公民身份号码/姓名/异动原因）→pane 级 filter first 命中 DOM 序在前的查询面空 input**→登记 el-form class="b06-form" 限定作用域（run8·五轮 debug 定谳）⑦filter(has=re.Pattern) 语法错＝has 须 Locator·正则须 has_text（run9）⑧**EP form-item 全文本含 placeholder span「请选择」→^异动原因$ 不匹配→label 嵌套形 filter(has=locator(.el-form-item__label))＝pane_input 同形**（run10·315 课同族）⑨S9 psql() 单参被传 2＋EP dropdown teleport body 隐藏面板全在 DOM→n90s=5368 假象→:visible scope（run11·331 课族）⑩**UI 通道 audit aae011=␀（前端 body 无 aae011·345 批先例形）→AU1 锚 action 精确值非 aae011=jiaq**（run12·probe 通道显式带/ui 通道不带两形分记）⑪aa10 实列 aaa100/aaa102/aaa103 非猜（353 课再现）。probe 课：EQ2 基线须计 W1 新增行（run1）/EQ3 psql 回 str "1" int 比较（run1）。

**恒行**：本批自产物＝probe/ui 夹具行（tc06 atc060 显式 9e8 键域零序列消耗·S0 带定界重入自清＋S9 终清＋SWEEP 全零·两子带互斥）＋audit 行留痕不清场（probe+4/ui+2 如实累计·UI 通道 aae011=␀ 如实）＋零真域写面（写面全经前端同款 /interaction 通道＋ui 真点击）＋**DDL 面＝零**（铁律8 原生＝旧 aae100 本系逻辑删标记＝「本腿无列改造需求」如实申报）＋RCPQ_TEST/旧库零 DDL＝边界铁线＋rainbowpq 仓零写＋零部署树写＋凭据零字面量＋文案 verbatim 零杜撰（六门文案全 kanA 亲读实录）＋seq 烧号如实账（probe W3n 负支零烧号·废跑零残）＋SX 同步面如实（TC06∈同步族＝PG 自建 1e7 段行 UPSERT 零触碰·FULL=UPSERT 非 DELETE+INSERT）。

**复测指引**：python3 scripts/ddcp355/probe355.py＋ui355.py（对 app52+）；seq_lineage355.sh 六绿可复跑；wb_audit_log 段内锚 action='interaction:REQ-tdcaw_cont-tc06Store-S'。

## 十一 勘B/勘C 随件备案〔单357·回执 20261213-358〕

**勘B（回执 356 置标表述勘正·随件备案）**：回执 356 row1 曾述「旧侧系后端 bean save 面写入」——指导方勘B 勘正＝**旧源 tdcaw_cont.js doSave 系前端 setItemValue 显式置标**（grep -n 实测·路径 td/c/aw/：`getRow("tc06Store", 0).setItemValue("atc06z", "0")` :113＋`setItemValue("aae100", "1")` :114＝保存置标在前端面完成随 save 请求上送），两侧机制同形；真形异仅在请求承载（旧整行 REQ-S vs 新 modified 子集）＝253 课形制。**本册经全文核查不含该错表述**（置标三处 :57/:82/:119 均未述执行侧）——条件句「若载」不成立·备案照立防后患·原文零改动。

**勘C（行号锚段锚微漂勘正·grep -n 实测·md5=1fdd8d6c7a762154cc19a39ef5976f4c）**：§十所书段锚「doSave :105-122」实为 **:110-123**、「doDel :125-147」实为 **:126-148**（原文保留勿改·以本节实测为准·356 验收勘C 同源）；点锚精确值＝setItemValue("atc06z","0") :113／setItemValue("aae100","1") :114／「保存成功！」:117／「无可操作数据！」:128／aae100→'0' :134／「删除成功！」:137／confirm message「此操作不能回退，是否确认删除该条数据?」:146。恒行（356 勘C 收编）＝行号锚以 grep -n 实测为准·段锚＋点锚分层书写。
