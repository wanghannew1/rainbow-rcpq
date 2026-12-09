# I034-tddaf 个人补退（险金补退）导入 全键级（B1 第 14 份）

> 来源单：20261207-195（指导方，桥 5a46edd）｜产出方：rcpq-main｜基线：e4ef198
> 旧页：pages/td/d/af/ 四件＝tddaf_cont.jsp（101L）+ tddaf_cont.js（60L）+ tddaf_dialog_import.jsp（81L）+ tddaf_dialog_import.js（157L），双副本（src/main/webapp 与 lemis/pages）diff **IDENTICAL**（本批亲验，与 tddb 八件同批）。
> 三证合一：①02册〔02-派遣费用管理.md〕§12 :266-283（tddaf〔实测 2 键〕+弹窗 5 键；jsid_add「隐藏 js:19〔实文 ：12〕doAdd→PRC_增加历史合同 ⛔死键（隐藏但过程存在）」官方在册；:321 死代码成片清单同列）；②ds＝applicationContext-tddaf_cont.jsp.xml（tc07Store_grid/_query 双 datastore+REQ 实挂）＋弹窗侧 ds（tc07_bp 批次表族）；③cont 实挂＝tddaf_cont.js :5 jsid_query/:8 jsid_import/:9-10 qs_atb930 onSelect+onClear 三 connect＋dialog_import.js :5/:11/:16 三 connect。02册 行号系快照漂（jsid_add js:19→实文 :12、DATASOURCE js:36-45→实文 :28），以源码亲读为准。
> 运行时一证：verdict=true（§八，probe195_live.json，只读未点写键）。

## 一 甄别

- 旧页＝派遣费用管理→个人补退导入（02册 §12）。主面 2 键（查询/个人补退导入）+条件 4 件（结算年月必录/姓名/公民身份号码/结算单元 QuickSearch configId=tdba_tb93）+网格 9 列（fixed aae002/aac003+7 列，toolbar export="1"）；弹窗 4 活键（导入/提交/关闭/模板下载）+双页签（导入数据 9 列/失败数据 9 列，tab2 toolbar export="1"）+1 隐藏键（补增历史合同 jsid_add）。
- 新侧＝special.js「个人补退」页签（:30-36 TABS 五路之一：id=tc07_bp，check=PRC_保险补贴导入校验/commit=PRC_保险补贴导入提交 直挂，gate=["3"]，gmsg=「无可提交数据！」，uploadYm+needMatch；页头注「单位/个人险金合计两列; 同人已有手补行则整行覆盖(补充数据源 datasource='10'); 校验按 结算单元+姓名+身份证 匹配合同, 结算单元必选」＝旧 DATASOURCE='10' 语义转注）。**已接**：导入（tc07_bp 模板+校验 proc 同名直挂）/提交（同 proc 2 参+gate 同门）/模板下载（downloadTemplate 生成制）/批次明细 in-page 展示（aac003/aac002/校验 tag/ace10b 原因 4 列）。**缺**：主面查询条件 2 件（aac003/aac002）与 9 列网格、失败数据导出、补增历史合同入口（④，§三）。
- 铁律1 注记：PKG_派遣批量导入＝INVALID 三包之一，但其校验/提交两过程**已有运行时证据**（e2e_import_sys.py 专项五路 tc07_bp 实弹在册）＝双轨制取材达标；PRC_增加历史合同 属 PKG_费用结算包（非 INVALID 在册清单），备而不发候隔离月实弹（§五）。

## 二 旧链考据

### 2.1 主面（tddaf_cont）

- **键位**：jsid_query「查询」:5＋jsid_import「个人补退导入」:8（开弹窗）＋qs_atb930 onSelect/onClear :9-10。条件 4 件（jsid_aae002 必录/aac003/aac002/qs_atb930 configId=tdba_tb93）；grid_1 单选 fixed aae002/aac003+7 列+toolbar export="1"（JSP :91）。
- **doQuery :26-39**：tc07Store_query createCondition(form_1)＋**硬拼 `" and  DATASOURCE='10'"`（:28，and 前后双空格逐字怪癖在册）**——DATASOURCE='10'＝个人补退补充数据源标记，与新侧 special.js 页头注语义一致。
- **doImport :41-60**：dialogData 三键 `{aae002, atb930:atb930_bz, atb931:atb931_bz}` :51（此处向弹窗传值——结算单元编号+名称成对）。

### 2.2 弹窗（tddaf_dialog_import）与 jsid_add 三实锤（单据任务②）

- **键位**：jsid_import「导入」:16（doImport）＋jsid_commit「提交」:5（doCommit）＋jsid_close（doClose）＋id_down「模板下载」＋**jsid_add「补增历史合同」（tab2 toolbar 内，JSP :71；tab2 toolbar export="1" :69）**；双页签「导入数据」/「失败数据」（tab1 9 列末列 aae036 vs tab2 9 列末列 aae022）；doExp :150-157 specialExport1 module=tc07_bp（失败数据导出）；doQuery :120-149（失败数据 tab 查询）。
- **jsid_add 死键三实锤（本单核心任务，三要素全答）**：
  1. **函数体有无＝有**：doAdd :57-83（57-83 行完整函数体：PRC_增加历史合同 3 参调用 :65-66＋成功 alert「数据提交完毕！」:77——**文案复用错**：与 doCommit 成功文案同串，doAdd 语义应为补增合同完成提示，属调试期复用残留）。
  2. **connect 挂否＝挂**：:11 `dojo.connect(jsid_add,"onClick",doAdd)` 在册＋**:12 `jsid_add.domNode.style.display="none"`** 紧随藏键。
  3. **运行时表现＝不可见不可点**：probe195 实拍 **jsid_add visible=false「补增历史合同」**（§八）＋typeof doAdd＝function。即**「隐藏但连接活·旧侧自身即死面」型**（02册 ⛔「死键（隐藏但过程存在）」官方判语吻合）：藏键→用户永不可触发→doAdd 链路（含 PRC_增加历史合同）在生产从未可达；三证（connect 静态+display:none 静态+运行时 hidden 实拍）齐。**只读纪律：未在控制台强制调用 doAdd()**（该函数写库 INSERT AC01/TC90，探针不点写键）——「若强制调用会走 proc」系静态推断，如实标注未实测。
- **doCommit :24-55**：ace100_ 门（:26-31，空批次拒）＋TC07_BP ace10a='3' 校验通过门 :32＋PRC_保险补贴导入提交 2 参 :33-34。
- **doImport :84-118**：lemis.imp.Import("tc07_bp",{aae002,atb930,atb931})＋校验 2 参 :99-100。
- **doClose :17-21**；「补增历史合同」业务语义＝失败数据（ACE10B='未匹配到合同'）补建历史合同后重校验——与 PRC_增加历史合同体内 ACE10A='2' AND ACE10B='未匹配到合同|' 逐字耦合（2.3 行 3）互证。

### 2.3 proc corpus 逐段（旧源实文亲读；08册 proc 行号系 +1 漂——册引 :4690/:4791，dump 实文 :4689/:4790，本册以 dump 为准）

| proc（dump:行） | 旧（亲读逐段） | 新侧 | 一致性 |
|---|---|---|---|
| PRC_保险补贴导入校验 :4689-4788（PKG_派遣批量导入） | AAC002 **五重 REPLACE**（chr13/chr10/TAB/x→X/空格）＋AAC003 **四重 REPLACE**＋**MAX(ATC900)** 匹配合同＋四门文案逐字＋「当月已办理」拦截**注释死块**＋PRM_AAE011 **死参**（签名在册体内零引用） | TdbpImportCases.checkInsuranceSubsidy :2379-2405（五重/四重 REPLACE 逐字+MAX(atc900)+四门文案逐字+**死参 aae011 忠实保留**）＋TdSettleMisc.baoxianButieDaoruJiaoyan :559-589 **内部副本**（E'\r' PG 方言＝chr13 翻译，包内调结构同构旧包） | 逐段一致；微差：注释死块不搬（合理省略，行为等价）＋内部副本 E'\r' 方言替代（PG 无 CHR(13) 字面量直写） |
| PRC_保险补贴导入提交 :4790-4906（PKG_派遣批量导入） | **链式重调校验**开头＋ACE10A='3' 门＋V_TC90_TB90_TB93 视图联查＋**两额全零静默跳过**＋同月同人 UPDATE/INSERT TC07＋SYSDATE 落 AAE036 | TdbpImportCases.commitInsuranceSubsidy :2408-2461（链式 checkInsuranceSubsidy+ACE10A='3'+v_tc90_tb90_tb93+**全零吞行 compareTo 判**（铁律3）+28 列 INSERT **now() @25 位＝aae036 对位**（铁律5 逐一核过））；注册面 :2971/:2981 procName | 逐段一致；微差：**经办人门 errMsg 省错详情段**（旧拼完整错误细节，新侧截主干——文案级差异备案）；SELECT-INTO 多行终止 vs **firstOrNull 边界案**（合同匹配行多条时旧即中断报错、新取首行；边界案 aae011+atb930+年月三元实务唯一，净效不入总账） |
| PRC_增加历史合同 :9840-9931（**PKG_费用结算包**） | TB93 门「结算单元不正确」＋**ACE10A='2' AND ACE10B='未匹配到合同|' 逐字耦合**（只处理导入校验判未匹配的批次行）＋AC01/TC90 历史建（ATB90R='5'/ATC90G='1'/AAE00P='1'）＋**AAB004=TB93.ATB931 照抄怪癖**＋AAE013=『因为工资补退增加的历史数据』逐字＋**尾调保险补贴导入校验**（包内直调） | TdSettleMisc.zengjiaLishiHetong :596-649（TB93 门+ACE10B 逐字耦合+atb90r='5'/atc90g='1'/aae00p='1'+**aab004=tb93.atb931 照抄注释在册** :25-26 头注+aae013 逐字+尾调内部校验副本）；procName :699 | 逐段一致（双实现同构＝旧包内校验双调结构：独立注册版 TdbpImportCases+内部副本 TdSettleMisc，与旧「独立 proc+包内直调」两层同构对应） |

## 三 新系统对照

### 3.1 proc 接线表

| 旧链 | 旧 proc（dump） | 新侧状态（212 清单本批亲测：三件全在册） | 新接线 |
|---|---|---|---|
| 弹窗 doImport 校验 | PRC_保险补贴导入校验 :4689-4788 | **在册 ✓** | special.js tc07 check 直挂＋TdbpImportCases :2379-2405（独立注册）；TdSettleMisc :559-589 内部副本（供增加历史合同尾调） |
| 弹窗 doCommit 提交 | PRC_保险补贴导入提交 :4790-4906 | **在册 ✓** | special.js tc07 commit 直挂（loadBatch 实查+confirm 框）＋commitInsuranceSubsidy :2408-2461 |
| jsid_add 补增 | PRC_增加历史合同 :9840-9931 | **在册 ✓（备而不发）** | TdSettleMisc.zengjiaLishiHetong :596-649 在册可调；**前端零入口**（旧 jsid_add 自身隐藏死键，新侧未另开面）——jsid_add 死键但过程在册＝02册「死键但过程存在」新侧印证 |

### 3.2 ③.9 按键对应关系（六类闭合；行口径＝表行）

| 类 | P 号 | 旧（源锚） | 新 | 断言 |
|---|---|---|---|---|
| ①直映 | P1 | 弹窗导入链（doImport :84-118：lemis.imp.Import("tc07_bp")+校验 2 参 :99-100） | special.js tc07 上传+check 直挂（params aae002/atb930 透传落行 :93-94，FB-002 桥单 087） | 直映（模板同号 tc07_bp+校验 proc 同名） |
| ①直映 | P2 | 弹窗提交链（doCommit :24-55：ace10a='3' 门+PRC_保险补贴导入提交 2 参 :33-34） | commit 直挂（gate ["3"] 同门+loadBatch 实查+confirm 框+api.proc 同参） | 直映 |
| ①直映 | P3 | tab1 导入数据展示（9 列）＋tab2 失败数据展示（9 列，末列 aae022） | 批次明细 in-page（aac003/aac002/校验 tag/ace10b 原因 4 列核心域） | 展示直映（形式通路化）；列差/导出差入 ④P5 |
| ②通路 | P4 | id_down 模板下载（旧 .xls 模板） | downloadTemplate GET /import/sys/{id}/template（sys_import_mapping 元数据反向生成） | 通路替换；模板差异＝08 册台账口径（列头文案差异无害，import-template 台账在册）＝**R281 判语** |
| ④真缺口→**已实施候验**（299 批） | P5 | 主面查询/展示面差：条件 aac003/aac002 两件（新侧仅年月+单元两件）＋主网格 9 列（新侧批次明细 4 列）＋失败数据导出〔299 批已实施＝special.js tc07 页签主查询面：aac003/aac002 条件＋9 列＋失败数据导出 specialExport1〕（doExp specialExport1 :150-157+tab2 toolbar export="1" :69；新侧 in-page 无导出）＋DATASOURCE='10' 硬拼通路（新侧批次语义替代） | 已实施候验（299 批摘池·清册 P5 行随动） |
| ④真缺口 | P6 | jsid_add「补增历史合同」整链（**隐藏死键三实锤**：connect :11+display:none :12+doAdd :57-83 函数体活但不可达；PRC_增加历史合同 :9840-9931 新侧已移植备而不发）→ 新侧零入口 | proc 在册·前端零面 | 真缺口（弱——旧键自身即隐藏死面，补的是「潜在能力入口」非「活功能」；池④弱 候） |
| ⑤新增 | P7 | — | 工作台化形态（补退年月选择+结算单元下拉 needMatch 匹配合同语义+一键流+log 面板+wb-dsf-tip 标注+批次 ace10a 状态 tag 化） | 形态新增（无旧对应） |
| ⑥死 | P8 | 旧死件组：校验 proc「当月已办理」拦截**注释死块**＋PRM_AAE011 **死参**（签名在册体内零引用）＋doAdd alert「数据提交完毕！」**文案复用错** :77＋cont :28 `" and  DATASOURCE='10'"` 双空格硬拼怪癖 | 死块/死参不搬（行为等价）；双空格怪癖随通路退役 | 死面结案 |

计数：①3＋②1＋④2＋⑤1＋⑥1＝8 行；**④表行 2（无一附件级）**。〔299 批回执 300：②P5 主查询面已实施摘池〕

## 四 判定

- **已接**：导入/提交/模板下载/批次明细四链直映或通路替换，两 proc（校验/提交）直挂且有实弹运行时证据（e2e_import_sys 专项五路）。
- **真缺口 2 件**：主面查询/展示面差（P5，池②）＋补增历史合同入口（P6，池④弱——旧键隐藏死面，proc 备而不发）。
- **jsid_add 定谳＝「隐藏但连接活·旧侧自身即死面」**（非「函数体不存在」型死键）：三实锤闭合（§2.2）；02册 ⛔ 判语与运行时实拍互洽；不构成新侧功能回退。
- **有意差异备案 2 件**：经办人门 errMsg 省错详情段（文案级）；firstOrNull 边界案（SELECT-INTO 多行终止→取首行，实务唯一不入总账）。
- **02册/11册微勘申报 2 件**：①02册 §12 jsid_add「js:19」→实文 :12（connect :11+藏 :12）；「DATASOURCE js:36-45」→实文 :28；②11册 :411 引「tddaf :128-135」→doExp 实文 :150-157。均为快照漂微勘，语义均准，标注式候勘。

## 五 隔离月候选

1. **PRC_增加历史合同 实弹**（写库：AC01/TC90 历史建+尾调校验）：真数据造「未匹配到合同」批次行（ACE10A='2'+ACE10B='未匹配到合同|'）→直接调 proc（前端无入口）→核 AC01/TC90 落行（ATB90R='5'/AAB004=TB93.ATB931 照抄形态/AAE013 逐字）+重校验通过链。PKG_费用结算非 INVALID 在册，编译态风险低，仍候隔离月（写库过程不进只读探针）。
2. **校验/提交隔离月复核**（PKG_派遣批量导入 INVALID 在册）：虽有 e2e_import_sys 实弹在册（51 断言专项五路），候隔离月对 08册「发现 6 参数漂移」口径做编译态实测收口（R157 判语联动）。
3. **两额全零吞行对照**：造同月同人全零行批次，旧（静默跳过）vs 新（compareTo 全零跳过）行为级双跑逐列 diff（豁免序列/时间戳）。

## 六 复测指引

1. 8091 只读探针复跑：`python3 work/probe195_live.py`（tddaf 段：主面 2 键+条件 4 label+弹窗 5 键可见性〔jsid_add hidden 实拍〕+六函数 typeof+双页签）。
2. 8080：`curl -s localhost:8080/proc | grep 保险补贴\|增加历史合同`（三件在册）；`python3 scripts/e2e_import_sys.py`（专项五路 tc07_bp 实弹 51 断言）。
3. corpus 复核：dump :4689/:4790/:9840 三行锚＋校验 REPLACE 五重/四重逐字＋提交 INSERT 28 列 now() 25 位＋增加历史合同 ACE10B 逐字耦合。

## 七 R 核销与归属

- **R157 补挂（本档正主，189 勘误兑现）**：盘点表 :168 全行亲读＝「R157 | 导入通道(08) | :54 | 一致(参数漂移见发现6) | tc07_bp | …」＋08册 :54 亲读（tc07_bp 个人补退导入语义）＋I034 八件亲读（校验/提交链即 R157 所指）。三点互洽→R157 归 I034-tddaf；00-总表 :87/00b:146 本批落挂（R156/R192 摘除注记同步）。
- **R250 亲验保留**：盘点表 :261＝「一致(通路替换) | B4」＋11册 :53 亲读（B4＝模板下载族）；与 tddaf 模板下载链（P4）对应成立→保留挂 I034。
- **R281 亲验保留**：盘点表 :292＝「一致(通路替换; 模板差异=08 册台账口径) | 模板下载」＋11册 :411 亲读（引 tddaf :128-135→**实文 doExp :150-157**，微勘材料 §四）；id_down/downloadTemplate 对应成立→保留挂 I034。
- **R156 摘除申报**：盘点表 :167＝「R156 | 导入通道(08) | :53 | 一致 | **tc06_bp**」——真身＝异动导入域（tc06_bp，非本档 tc07_bp），189 批已勘；本批从 00-总表 :87/00b:146 I034 R 列摘除（标注式，原文不动）。
- **R192 摘除申报（rule 16，单据任务④）**：185 勘误回执 §四「双归属余 5（R026/R188/R192/R212/R216，明示不在本单范围、未动）」——**R192 在册**。本批初判：R192 真身＝PKG_IMP_FZ TC90_IMP 对域（盘点表 :203＝「导入通道(08) | :366 | 一致（注册面在册；独立复算未做） | PKG_IMP_FZ TC90_IMP 对 | 展示只读 | 批3」），与 I034（tc07_bp 八件亲读零 TC90_IMP 命中）无关；I034 侧系初始错吸。处置＝rule 16 勿留双口径：从 00-总表 :87 I034 R 列摘除＋注记（**不径改 185 登记册**——登记册 ：18/:36 计数〔单直指 175+双归属 5＝291〕与 TC90_IMP 归属两侧归一候指导方裁）。非 rule 17 新案，不另立初判申报单。

## 八 运行时一证（8091 只读探针，verdict=true）

- 证据：work/probe195_live.json＋work/tddaf_live.png＋tddaf_dlg_live.png。
- 主面：jsid_query「查询」＋jsid_import「个人补退导入」两键 label 全活；条件 label 实读 4 件（结算年月/姓名/公民身份号码/结算单元名称）全命中；pageerrors 空。
- 弹窗（DialogUtil 直开，dialogData 真值 aae002=202611/atb930=41501/atb931=测试单元，只读）：**jsid_add「补增历史合同」visible=false 隐藏实拍**（死键运行时半证）＋jsid_import「导入」/jsid_commit「提交」/jsid_close「关闭」/id_down「模板下载」四键可见全活；typeof doAdd/doCommit/doImport/doExp/doQuery/doClose **六函数全＝function**（connect :5/:11/:16 静态三挂＋函数体＋hidden 实拍＝jsid_add 三证齐）；双页签「导入数据」/「失败数据」实读；grid 几何选择器重放环境零命中（列数以 JSP 为准：主面 9/tab1 9/tab2 9）。
- 只读纪律：未点导入/提交/模板下载写键，**未在控制台强制调用 doAdd()**（写库函数）✓。
