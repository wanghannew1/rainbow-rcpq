# I064-tdix 平均工资（按结算单元） — B1 第 11 份（全键级）

批次：B1-11｜日期：2026-12-07｜依据回执：191｜前置：190 签收点单（R061 真主落点先闭环）
域：人才派遣管理→事项管理→平均工资（按结算单元）（旧菜单属事项管理组，td/i/x）

> **215 批换头注记（worklist 位 30 闭环）**：215 指导单排 I064 重产册——经考据本册（B1-11 全键级）即在，**位 30 实质＝R060/R072 真主补挂尾款非重建册**：R060 已补挂 I027（215 批·00-总表 I027 R 列在案）、R072 已于 195 批补挂 I025（本批复核判词维持）；本批复核五锚抽验零实质锚漂＋三层存活性补强（§二 注记）＋深链接 `?tab=salary&sub=tdix` 实证。B1 计数不因位 30 增册（真册数以 I065 后=33/63 申报）。

---

## 一、项定位

- 旧页面族 `pages/td/i/x/`（主面 tdix_cont.jsp 113L + tdix_cont.js 153L；弹窗 tdix_dialog.jsp 26L 空壳 + tdix_dialog.js 36L；DS 3 件）。**双副本 7 文件 IDENTICAL**（diff 实测）。
- 新侧：**已接**——salary.js ⑤「平均工资」页签（tdixRun :203-214 proc+tdixLoad :215-225 iquery+模板 :436-468）；query.js:3 甄别归档「tdix=salary 已接(075)」**正确**，00-总表「未接(仅注释提及·候甄别)」判定**过时**，本批甄别落定。
- 后端：**已移植**——TdWageCases.danweiPjgz :328-381，proc 注册 :511 `PKG_工资发放.PRC_按单位计算平均工资`；bc62 波 e2e 实弹 12700/4=3175 已绿（wb-dsf-tip note :447 自证）；RCPQ_TEST 场 PKG_工资发放 VALID+SupWageOld 实弹背书（回执 061）——**非 INVALID 死包**。
- **R 集**：盘点表现行编号真集=**R061、R073、R076** 三行（内容全 tdix，亲读坐实 §七）；00-总表原 R 列「R060、R072」系错挂（勘误申报 §七）。
- PG 对接面：`tc93_pjgz`/`v_tc93_tc9aa` to_regclass 全非空；xa-metadata tc93_pjgzStore :275120+v_tc93_tc9aaStore :205628 在册。

## 二、旧系统全链（回源实文）

### ②.0 三证合一 + 双副本

| 证 | 内容 | 出处 |
|---|---|---|
| ①菜单册 | 04册 §11（**真锚 :151-169**〔§11=:151-:169，§12 始 ：171〕；盘点表锚列 :38/:146/:150 系旧版错位，勘正申报 §七）[实测 5 键]+PRC 过程段+⚠两缺陷注记——与我方实文逐项吻合 | rainbowpq docs/菜单按键分析二期/04-事项管理.md |
| ②DS rowSetName | 3 件：TC93_PJGZ×2（tc93_pjgzStore 条件存储+tc93_pjgzStore_1 网格存储）+V_TC93_TC9AA（弹窗 v_tc93_tc9aaStore） | pages/td/i/x/*.ds.js |
| ③服务端通道 | cont XML：**REQ-ea143cb5a32f48288ab1b6effc573f9c**（Q，LemisBusinessMgrPoJo.query）；dialog XML：**REQ-9e803f44e8564eff9b99ad414e333c6b**（Q 同通道）——两 XML 全在（applicationContext-*.xml 亲读） | resources/…/td/i/x/ |

### ②.1 主面（TC93_PJGZ 快照表）

- 条件 6 件（form_1 binding tc93_pjgzStore）：atb931 结算单元名称（QuickSearch configId=tb93 弹窗列 1 atb931，JSP :42）｜dbegin 开始年月/dend 结束年月（:48/:54 sqlopera='='）｜**dend_1 是否包含年终奖 jsid_nzj（:62 renderType=dend_1，码表 `lemis_codelist_aaa401`——xa-metadata :3262 aaa401 label=「是否参加养老保险」，跨字段借码表怪癖）**｜aac002 公民身份号码/aac003 姓名（:68/:74）。
- 网格 6 列（grid_1 单选，binding tc93_pjgzStore_1）：fixed 2=aac002/aac003（:92-93）+header 4=aab004/pjgz/gzze/gzys（:96-99）；toolbar paging+export client。
- 按钮 5（page_init :2-9 connect 7 件：query :4/reset :5/atb931 onSelect :6+onClear :7/create1 :8/create2 :9/gzmx :10；jsid_nzj 默认 '0' :11〔215 批复核微瑕标注：page_init 段范围实为 **:1-19**（:1 函数头/:11-18 nzj 默认+leader 过滤）·行内单件锚 :4-:10 逐一全准〕）：jsid_query 查询（doQuery :20-47：**六条件手工拼串——atb930= :24/dend= :30/aac002= :33/aac003= :36 四处不加引号（aac002/aac003 dataType=12 VARCHAR），atb930 空时 and 开头**→REQ-ea143cb5）｜jsid_reset 重置（resetForm :56-64：nzj 复位 '0' :63）｜jsid_create1 按应发工资（doCreate1 :65-95：lb='1' :74→**PKG_工资发放.PRC_按单位计算平均工资**(atb930,ksny,jsny,lb,nzj) :75-80→「生成成功！」+doQuery 刷新）｜jsid_create2 按实发工资（doCreate2 :96-126：lb='2' :105 同构）｜jsid_gzmx 工资明细（doView :127-153：单选拦「请选择一条人员信息！」:151→DialogUtil tdix_dialog.jsp :138-149 dialogData{aac002,aac003,begin,end}）。
- **三层存活性补强（215 批·212 验收成文新规溯及执行）**：层1＝page_init :1-19 七 connect 全活零注释（:4-:10）·全文件 ：60-153 无第二处 connect/无注释态 connect/无 debugger/无 JS display 开关；层2＝隐藏键 0（tdix_cont.jsp+tdix_dialog.jsp grep `display:none|hidden|visibility` 零命中·五键全可见 jsp:82 查询/:83 重置/:84 按应发工资/:85 按实发工资/:103 工资明细）；层3＝无页签（TabContainer|dijitTab 零命中·记「无」·布局=FieldSet 条件区+TitlePane :89 tp_2「查询结果」）。弹窗死态复核维持（§②.2/§八·零变化）。目录 7 文件·双副本 diff -rq IDENTICAL（215 批复验）。
- **权限过滤怪癖**：非 leader 时 jsid_atb931 setBindingVars 强制 ` zzz011='经办' ` 过滤（:13-18）——quicksearch 单元域按经办收敛（与 tddx doQuery1 非 leader 强制 aae011 同族）。

### ②.2 弹窗（工资明细 tdix_dialog）——死弹窗

- **JSP 空壳实文**：body 仅一个空 `lemis.layout.Composite`（:23）——**无 form/grid/按钮任何 DOM**；仅引 v_tc93_tc9aaStore.ds.js :18+tdix_dialog.js :19。
- tdix_dialog.js 却按有键面写：page_init :5-15 connect btn_query :7/btn_reset :8/jsid_close :9+取 dialogData :10-13+**进页即 doQuery() :14**；doQuery :16-25 **坏条件串实文 :18**：` aae002>=X aae002<=Y and aac003=Z' and aac002=W'`——两区间间**无 and**+姓名/身份证**引号不配对（缺左引号）**；setOrder "atc900 desc" :20→REQ-9e803f44。
- **四重死形态**：①JSP 空壳 DOM 缺（三键无载体）②**connect btn_query undefined 挂而即死**（page_init :7 即抛、:8-14 全不执行——运行时 pageerror `btn_query is not defined` 硬证 §八）③假使 connect 静默过，进页 doQuery 坏条件串必 500 ④grid_1/form_1 引用全 undefined。R076「未使用通道」登记吻合（盘点表 :87 亲读）；04册 ⚠段仅记坏条件串（:169·两 ⚠ 同行），**空壳+挂而即死两层为本批补全**。

### ②.3 缺陷与怪癖清单

| 件 | 实文 | 判 |
|---|---|---|
| 主查询直拼不加引号+and 开头 | cont.js :24/:30/:33/:36 | 旧缺陷（04册 ⚠ 在册）：按人筛选 HQL 疑直接报错 |
| 明细弹窗死 | JSP :23 空壳+dialog.js :7/:18 | 四重死（R076 未使用通道吻合） |
| nzj 借 aaa401 码表 | cont.jsp :62 | 跨字段借码表（aaa401 label=是否参加养老保险） |
| 非 leader zzz011 过滤 | cont.js :13-18 | 权限收敛怪癖（同 tddx 族） |

### ②.4 旧 proc 实文：PKG_工资发放.PRC_按单位计算平均工资（corpus :108019-108108）

02册引 ✅body:3-92（04册 :163）；编译态=**RCPQ_TEST 场 VALID+SupWageOld 实弹**（回执 061 插桩恢复 VALID），非铁律1 死包。body 逐段：

| 段 | 旧行为（实文） |
|---|---|
| 形参 | 5 入（atb930/ksny/jsny/lb/nzj）2 出 |
| 重建 | `DELETE FROM TC93_PJGZ WHERE ATB930=?`（整单元无版本痕迹重建） |
| 循环 | TC90×TB93 WHERE ATB90R='3'（生效）AND ATB930=单元 |
| 赋值 | R_TC93 11 字段：ID=SEQ_TC93_PJGZ_ID.NEXTVAL+ATB900/ATC900/AAB001/AAB004/ATB930/ATB931/AAC003/AAC002+**DBEGIN=KSNY/DEND=JSNY**（计算区间落列） |
| 四分支 | lb'1'nzj'0'=SUM(ATC93AA)−NVL(W4)−NVL(W21)−NVL(W33)；lb'1'nzj'1'=**+NVL(SUM(NVL(ATC9AAB,0)),0)** 年终奖；lb'2'nzj'0'=SUM(ATC93C)；lb'2'nzj'1'=+年终奖；取数面=**V_TC93_TC9AA WHERE AAE002 窗 AND AAC003 AND AAC002**（按人匹配双键）；GZYS=COUNT(DISTINCT AAE002)；**四支外=GZZE/GZYS 保持 NULL**（无 ELSE 支） |
| 均价 | `IF NVL(GZYS,0)<>0 THEN PJGZ=ROUND(NVL(GZZE,0)/NVL(GZYS,0),2) ELSE 0`——**除零→0 非 OTHERS**（与 PRC_计算补偿金除零走 OTHERS 成对照） |
| 行级 EXCEPTION | INSERT VALUES R_TC93 的 per-row OTHERS→**PRM_CODE=DEF_ERR『计算平均工资出错：』+SQLERRM 但循环继续**（部分成功面） |
| 外层 OTHERS | 同文案 |

## 三、新系统

### ③.1 接线面：salary.js ⑤平均工资页签（:199-225+:436-468）

- 条件 4 件：结算单元 el-select settleUnits（:439-441）｜开始年月/结束年月 el-date-picker type=month YYYYMM（:442-443）｜含年终奖 el-select **字面 option '0 不含'/'1 含'**（:444-445）。
- 按钮 3：按应发工资 tdixRun(1)（:448，**wb-dsf-tip** :446-449 note「PKG_工资发放.PRC_按单位计算平均工资(lb=1)→tc93_pjgz; bc62 后端 e2e 12700/4=3175 已绿」）｜按实发工资 tdixRun(2)（:452 plain，wb-dsf-tip :450-453）｜刷新结果 tdixLoad()（:454）。
- tdixRun :203-214：缺单元 warning「先选结算单元」→api.proc **PRC_按单位计算平均工资** {atb930,ksny,jsny,lb,nzj,aae011}（6 参=旧 5 参+aae011 审计面，aae011 非 proc 形参系网关审计参数）→log+tdixLoad 刷新。
- tdixLoad :215-225：iquery(**REQ-ea143cb5a32f48288ab1b6effc573f9c 同号直用**, {store:"tc93_pjgzStore_1", atb930, page, pageSize})。
- 网格 7 列（:458）：aac003/aac002/dbegin/dend/pjgz/gzze/gzys（双语表头 zh(c)+wb-pager）。

### ③.2 proc 对照（corpus :108019-108108 ↔ TdWageCases.danweiPjgz :328-381）

| 段 | 判定 |
|---|---|
| DELETE+循环 TC90×TB93 ATB90R='3' | 逐段一致（:335-338） |
| 四分支公式（四 NVL 结构+年终奖 ATC9AAB） | 逐段一致（:341-348；**四支外 sel=null→GZZE/GZYS 保持空** :348 同构） |
| 取数 V_TC93_TC9AA AAE002 窗+AAC003+AAC002 | 一致（:353-356） |
| PJGZ 除零→0 | 一致（:359-360 divide HALF_UP scale 2=ROUND(,2)） |
| INSERT 显式 14 列+nextval | 一致（:361-366） |
| **行级 OTHERS 续跑** | **有意差异 1（备案）**：旧=置错码继续插入其余行（部分成功面）；新=铁律4 PG 毒化事务不可续写→**归并外层同文案『计算平均工资出错：』首败终止整体回滚**（:369-373 注释自证「净效同: -1+回滚」） |

### ③.9 按键对应关系表（出生即带；键位口径=旧主面活 5＋死弹窗面 1 组）

| # | 类 | 旧键位 | 新落点 | 判据 |
|---|---|---|---|---|
| P1 | ①直映 | jsid_create1 按应发工资（proc lb='1'） | tdixRun(1)（同名过程 5 参同序；aae011=审计面非形参） | 直映（wb-dsf-tip 在案） |
| P2 | ①直映 | jsid_create2 按实发工资（proc lb='2'） | tdixRun(2) | 直映 |
| P3 | ①直映 | jsid_query 查询（REQ-ea143cb5） | tdixLoad（**REQ 同号直用**；条件收窄拆 P4-P6） | 直映（通道同号） |
| P4 | ④缺口→**已实施候验**（299 批） | dbegin/dend 查询条件 2 件 | tdix.q dbegin/dend 区间 2 件绑参（QueryExecutor __fx） | 已实施候验（299 批摘池·清册 P4 行随动） |
| P5 | ④缺口→**已实施候验**（299 批） | aac002/aac003 条件 2 件 | tdix.q aac002/aac003 2 件绑参（I064 P5 红线兑现＝typedValue PreparedStatement 绑参非直拼） | 已实施候验（299 批摘池·清册 P5 行随动·绑参红线兑现） |
| P6 | ④缺口→**已实施候验**（299 批） | jsid_reset 重置 | 重置键已挂（仅清条件不重查·与旧 doReset 形制差异如实申报） | 已实施候验（299 批摘池·清册 P6 行随动·重置仅清不重查如实申报） |
| P7 | ④缺口→**已实施候验**（299 批） | aab004 单位名称列 | aab004 单位名称列已挂（工资核对页签列面） | 已实施候验（299 批摘池·清册 P7 行随动） |
| P8 | ④缺口→**已实施候验**（299 批） | 非 leader zzz011 QS 过滤（:13-18） | unit 下拉数据源收敛＝settle-units?zzz011（leader 全量/非 leader 本经办·数据面同构） | 已实施候验（299 批摘池·清册 P8 行随动·**形态改铸候裁＝旧 QS 弹窗 setBindingVars→新 unit 下拉**·操作步对照见清册 ②P8 行） |
| P9 | ②通路 | atb931 QuickSearch(configId=tb93) | el-select settleUnits | 通路（tddx/tddy 同款） |
| P10 | ②通路 | nzj 借 aaa401 码表（是否类，跨字段借用怪癖） | 字面 option '0 不含'/'1 含'（值域对齐 JS 消费面 nzj=='1'） | 通路（码表→枚举字面） |
| P11 | ⑤新增 | —（旧网格无区间列） | dbegin/dend 网格列 2 列（列面扩） | 新增面（如实登记） |
| P12 | ⑤新增 | — | 刷新结果按钮（tdixLoad 直呼，弱新增） | 新增面 |
| P13 | ⑥死 | jsid_gzmx 工资明细+弹窗三键（btn_query/btn_reset/jsid_close）+弹窗网格 | 不继承（**死弹窗四重死**：JSP 空壳/connect undefined 挂而即死 pageerror 实证/坏条件串/grid_1 undefined；R076「未使用通道」吻合） | 死面结案 |

**双向闭合自查**：旧活主面 5 键落 ①3/②2（P1-P3 直映+P9-P10 通路）＋④6 件（P4-P8）＋⑤2（P11-P12）；死弹窗 1 组落 ⑥（P13）新无痕迹 ✓。③合并=∅。

## 四、判定
- 〔299 批回执 300：④P4-P8 五行全已实施摘池（P5 绑参红线兑现·P8 形态改铸候裁＝QS→unit 下拉）〕

1. I064=tdix 三证合一成立（04册 §11 真锚 :151-169 逐项吻合＋DS 3 件＋双 REQ XML Q 通用通道在案），双副本 7 文件 IDENTICAL。
2. **tdix=已接（salary.js ⑤页签）**：query.js:3 甄别归档正确，00-总表「未接候甄别」判定过时本批落定——计算双键直映+查询 REQ 同号；④6 真缺口+⑤2 如实申报+⑥死弹窗结案。
3. PRC_按单位计算平均工资 逐段一致（四分支/除零→0/按 AAC003+AAC002 双键匹配同名怪癖同构）；**有意差异 1**=行级续跑→铁律4 归并外层同文案（净效同 -1+回滚，注释自证）。编译态=RCPQ_TEST VALID+SupWageOld 实弹（回执 061），非铁律1 死包。
4. 旧缺陷族如实登记：主查询直拼不加引号+and 开头（04册 ⚠ 在册）/明细弹窗四重死（本批补全空壳+挂而即死两层，R076 吻合）/nzj 跨字段借 aaa401 码表——前两者新侧参数化天然免疫。
5. R 集连环错挂新层：I064 原 R060/R072 系**旧版快照号**（真身=tddg/tddb 域），tdix 真集=R061/R073/R076——详见 §七勘误申报。

## 五、隔离月实测

候隔离月批：tdix 计算链路实弹（真结算单元+真过去月窗→TC93_PJGZ 重建行级对拍 SupWageOld 口径）＋明细弹窗死态 UI 级复核。**写键纪律**：本批探针未点按应发/按实发（=DELETE+INSERT 重建写键）。

## 六、人工复测

- 旧侧：选单元+起止年月→按应发/按实发（TC93_PJGZ 重建+网格刷新）→工资明细（死弹窗实感：白壳无界面）。
- 新侧：salary.js ⑤页签选单元→按应发/按实发→网格核对 pjgz/gzze/gzys。

## 七、R 核销与勘误申报

**核销 3 行（补挂+亲读坐实，现行盘点表编号）**：
| R | 盘点表 | 内容 | 锚勘正 |
|---|---|---|---|
| R061 | :72 | 按单位计算平均工资（tdix） | 原锚 :38 错位→真锚 04册 §11 :151-161（:38 现文=tdic 段注记行） |
| R073 | :84 | 平均工资四分支公式＋结果网格 REQ-ea143cb5（tdix_cont.js:39） | 原锚 :146 错位→真锚 :163（过程段）/ :157（查询键）〔191 验收备案行漂修正：原记 :154 系同段漂〕 |
| R076 | :87 | 明细弹窗 REQ-9e803f44 条件串引号残缺=未使用通道 | 原锚 :150 错位→真锚 :169（⚠注记·两 ⚠ 同行）〔191 验收备案行漂修正：原记 :165〕——「两侧同残缺」判定吻合（新侧无此弹窗面） |

**勘误申报四件**：
1. **I064 原 R 列 R060/R072 错挂摘除**（170 预挂系旧版快照号）：R060 盘点真身（:71 亲读）=「工资审核通过（TC93_PASS）」＝**I027-tddg** 真主（02-派遣费用管理.md :127 jsid_pass doPass〔217 勘误批 n②＝02册引用带文件名规约·215 批新增引用处随手补〕）；R072（:83 亲读）=「修改工资细项模板 PRM_FLAG 恒 '0'」＝**I025-tddb** 真主（02册 :78 btn_excel_new 族）。真主补挂候 I027/I025 增量批或对账批（不代改他单行）。I064 R 列=**R061、R073、R076**。〔**215 批落定**：R060 已真主补挂 I027（215 指导单裁准·双证锚齐·00-总表 I027 R 列在案）；R072 已于 195 批补挂 I025（本批复核判词维持＋源锚勘正 :145→:146 漂+1 归对账批）。§七勘误1 摘除申报=全案闭合〕
2. **盘点表工资域段锚列系统性错位申报**：R057-R077 段锚列与 04册现行版逐行对不上（抽核 R061/:38→tdic 注记行、R073/:146→tdiw 删除行、R076/:150→§11 前行；02册 :31-40 同不匹配＝tddf 段）——登记面快照错位族（184 定谳）扩围，归对账批（锚列按 04册现行版重钉）。
3. **R 总账工资域段整体 -1 实证**：总账 :277-286 R064=盘点 R065/R065=R066/R067=R068/R068=R069/R069=R070/R070=R071/R073=R074/R075=R076/R076=R077（锚列相同、内容右移一号）——与导入通道段 R189-191=-1（190 备案②）同模式，对账批「总账错位段对齐」清单**扩围两段**。
4. **189 批转述勘正（自纠）**：189 回执 §四与 I030-tddx.md R061 行「04:38 tdix」系转述盘点表锚列未回源 04册核锚（铁律10）——本批亲读定谳真锚 :151-161，I030 :166 行随带标注式勘正。

00-总表 I064 两处（:117/:238）+00b:134 同步精化已落（grep 同源句三处全改，190 课执行）。

## 八、运行时一证（8091 只读探针）

- 产物：`work/tdix_live_probe.json`＋双截图（tdix_live.png/tdix_dlg_live.png）；脚本 `work/probe_tdix_live.py`（会话 A59978CD）。
- 主面 5 键全活文案吻合（查询/重置/按应发工资/按实发工资/工资明细）＋条件 6 件 label 全读吻合（atb931=结算单元名称/dbegin=开始年月/dend=结束年月/dend_1=是否包含年终奖/aac002=公民身份号码/aac003=姓名）。
- **死弹窗运行时硬证**：DialogUtil 直开 tdix_dialog.jsp（dialogData 只读）→ iframe 打开成功、**btn_query/btn_reset/jsid_close 三键全缺席实拍**（dialog_keys_found={}，body html 5061 字符空壳）＋**pageerror `btn_query is not defined`**（connect undefined 挂而即死——page_init :7 即抛、进页 doQuery :14 永不执行＝致死点比 04册记载的坏条件串更早一层）。
- console 噪音=码表族 500（**lemis_codelist_aaa401 本尊在噪音列**——nzj 借码表重放环境加载失败，常态）＋unload policy，不计 verdict。**verdict=true**（主面键面全证+死弹窗断言成立）。
