# I118-tdcbg 医保参保地变更 — 全键级册（B1 第 27 份）

> 页身份：人才派遣管理→员工异动/补退费管理→医保参保地变更｜旧页 `td/c/bg/tdcbg_cont.jsp`（cont js 48 行·jsp 225 行·ds 1〔tc90Store〕）
> 判定：**已接（写腿 proc 已移植＋前端挂）×查询腿＝通路替换**——写腿 `PKG_保险人员增减.PRC_变更参保地` 已移植（Jishu6Cases.kt ⑥ biangengCandi **:245-353**·六守卫文案 verbatim↔旧源 work/pkg_bxryzz.sql **:7031-7312**〔PKG_保险人员增减＝铁律 1 INVALID 在册包·**移植前运行时证据**＝卷18 页面实测＋insure.js W6 交付实弹＋卷50 同包页面层实弹族〕）＋insure.js biangeng **:53-61** 挂（api.proc ZR+PRC_变更参保地 {atc900, xz, aaa020}）；查询腿 REQ-e652d03c（registry **:7482** 在册）旧 qs_1→qsSelect **:11-21** vs 新 /contract-search（WorkbenchController **:222-230**）＋/districts（**:281-288**）＝通路替换；差异面＝人员信息 24 label 只读回显 vs 新合同表 7 列＝**列收窄（④弱候选）**＋xz 旧固定 '2'（医保）vs 新 radio 1社保/2医保/3公积金 default '3'＝**UI 扩围（⑤有意差异·候裁台账收编）**＋属地 tree lemis_tree_region_220000000000 vs districts select＝通路替换＋属地字典暂缓（忠实逗号串语义·用户 2026-11-11 拍板在案）
> worklist 顺位第 23 位｜**n=0 有效**：单载预设 R042/R055 **双摘除＝错吸第十四例·已裁准**（两元核验拦下·回源真身＝tdae 协议处理台域≠tdcbg·见 §七——209 单恒行首执战果·**210 验收裁准落定·I085 侧补挂已落地〔00-总表 I085 R 列 210 验收裁准补挂〕**）

## 一、三证合一

| 证 | 实文 |
|---|---|
| ①旧菜单树/角色清单+册卷 | 《角色界面清单/派遣市医保.md》**:551-561**（tdcbg 节全录·:553 页面行·健康度「**✅ 页面实测(卷18)**」·[人员信息] 20 码表字段〔aac003/aac002/aac004/bab305/aac017/aac011/aac009/aac005/aae005/aab004/aae00p/atc90c/atc90e/aae002/aaa402/aaa005/aaa302/aaa305/aaa306/aaa111〕·按键「保存」·**保存→proc PKG_保险人员增减.PRC_变更参保地→ProcedureService.query**）＋《五险一金.md》**:1200-1218**（tdcbg 页登记·03册 :9/:18 引）＋03册《03-变更与终止链.md》**:18**（甄别行「tdcbg 变更参保地：[旧·文档] 五险一金.md:1200-1218；[旧·代码] tdcbg_cont.js:16(REQ-e652d03c)/:30(PRC_变更参保地)；[新·代码] insure.js W6:57-59＋WorkbenchController.kt:199-207」）＋**:41**（对照表 表行18「参保地变更｜tdcbg｜PRC_变更参保地｜insure.js W6｜同一 proc｜一致」）＋**:142/:144/:190**（§12 表行20「变更参保地 PRC_变更参保地（tdcbg_cont.js:30）｜同一 proc＋契约检索/属地端点｜一致」）＋09册《09-查询面全图.md》**:268**（「参保地 tdcbg=insure W6」已接 8 名单） |
| ②DS rowSetName | tc90Store.ds.js **:17**→`com.neusoft.lemis.apps.entities.baseDB.T.TC90`（169 列·含 aaa110_1 copyfrom aaa110＝变更后值列随主行形状·td/c/bg 目录 ds 全 1 件） |
| ③cont.js 实挂 | tdcbg_cont.js **:16** `REQ-e652d03ce2ff458ea79429e8860504fd`（qsSelect·registry IN :7482·type Q·LemisBusinessMgrPoJo.query）＋**:30** proc 串 `" PKG_保险人员增减.PRC_变更参保地"`（**前置空格**＝旧侧复制粘贴细节如实记） |

双副本：`pages/td/c/bg/` 3 文件（cont js/jsp＋tc90Store.ds.js）vs `lemis/pages/td/c/bg/` **全 IDENTICAL**（cmp 逐文件 0 diff·0 missing·2026-12-07 实测）。

**行漂两处如实记（勿径改·归对账批）**：03册 :18/:144/:190 引 WorkbenchController.kt **:199-207**（contract-search）→现锚 **:222-230**（/contract-search）＋**:281-288**（/districts）＝控制器扩段行漂；03册 :18 引 insure.js **W6:57-59**→现锚 biangeng **:53-61**（proc 调用 :57-58）＝同段微漂。

## 二、键级（唯一写键＋查询腿）

| 键 | 旧行为（旧源实文） | 新行为（新源） | 判定 |
|---|---|---|---|
| 保存 btn_save（**:9** connect→doSave〔211 勘误 k：原 :4 同上偏移·cat -n 铁证 :9〕·角色清单 :561「保存 → proc PKG_保险人员增减.PRC_变更参保地」） | doSave :28-48：isModifiedAndValidate([form_1])→paraIn=[atc900+'', **'2'**, jsid_aaa110_1.getValue()+'']→**proc `" PKG_保险人员增减.PRC_变更参保地"`**（:30 前置空格）→appCode==-1 时 errMsg 逐字回显 else「保存成功」（:47）·**xz 固定 '2'＝本页只办医保**（:31 第二参硬编码） | **已接**：insure.js biangeng :53-61（api.proc(ZR+"PRC_变更参保地", {atc900: rp.cur.atc900, xz: rp.bgXz, aaa020: rp.bgAaa020})·:59 log「变更参保地完成: 新合同 ATC900=…旧合同置 ATB90R='5', 跨险种状态列 '0'→'4'」）↔Jishu6Cases.kt biangengCandi **:245-353**（procName 注册 ⑥·六守卫+状态机+发号全在·见下段） | **一致（①·已接面）** |
| 查询腿 qs_1 QuickSearch→qsSelect（**:4** connect〔211 勘误 k：原 :2 系 sed 首空行吞行偏移误读·cat -n 铁证 :4〕·:11-21） | qsSelect :11-21：resetForm→setCondition aac001=X→**REQ-e652d03c**（:16·type Q）→form bind 回显 24 字段（aaa110_1 tree lemis_tree_region_220000000000 popup 300px＝唯一可编辑） | **通路替换**：/contract-search（WorkbenchController.kt **:222-230**·aac002/aac003 LIKE+atc900 精确·12 列·LIMIT 50）＋/districts（**:281-288**·AA12×TC90 四线属地实际使用域）＝等价改写非行为差异（台账不收编口径） | **一致（①·通路替换）** |

**Jishu6Cases biangengCandi :245-353 ↔ 旧源 pkg_bxryzz.sql :7031-7312 逐段吻合**（铁律 10 出处·2026-12-07 亲读双源）：六守卫文案 verbatim——「查询变更前合同出错」「变更险种格式不正确」「变更参保地格式不正确」「参保地没有变化」「该员工选择不参加社保·医保·公积金」「该员工社保·医保·公积金未参保成功」「{ym}单位已经结算，请下月再办理」「新增合同信息出错」＋旧合同置 ATB90R='5'＋跨险种状态列 '0'→'4'＋**CASE 读改后值 quirk 忠实照抄**（:294 注释在册·年月列恒 ELSE 不更新）＋新合同全列动态拷贝（information_schema 列序）＋seq_tc90_atc900 发号（1e7 段）＋per-xz 覆写 aaa110/aaa111/aaa601/aaa603＋ATC90PA=NULL/AAA608=NULL。

条件域（form_1 binding tc90Store·jsp :31 起·**probe206 实拍 24 label**）：aac003 姓名/aac002 公民身份号码/aac004 性别/bab305 户口所在地/aac017 婚姻状况/aac011 文化程度/aac009 户口性质/aac005 民族/aae005 联系电话/aab004 单位名称/aae00p 服务性质/atc90c 合同开始日期/atc90e 员工登记日期/aae002 费用开始年月/aaa402 是否参加医疗保险/aaa005 医保个人编号/aaa302 医保缴费基数/aaa305 工伤缴费基数/aaa306 生育缴费基数/aaa111 医保参保属地（以上 20＝角色清单 :557 全录·:555 健康度）＋**aaa110_1 医保参保属地（变更后）＝唯一可编辑**（tree lemis_tree_region_220000000000）＋**aae019 经办人/aae036 经办日期/aae020 经办机构**（经办三件套只读回显）＝**24 label·角色清单漏登 4 件（清单漏登第三例申报·候裁）**。

⑥死缺陷组（申报不占 P 行）：①**:5/:6/:8 三处注释死 connect**〔211 勘误 k：原「:5-8 三注释死」区间写法不准——cat -n 铁证 :5 系 setGloablVars 残迹/:6 qs_aac002/:8 btn_add_c→resetForm·函数体在＝旧侧连接摘除残迹〕；②**:14 debugger 活残留**（qsSelect 函数体内·生产带调试断点＝旧侧自身缺陷面如实记·新侧无对应）。

## 三、通道/REQ 表

| REQ/proc | 旧挂载 | 新库 |
|---|---|---|
| REQ-e652d03ce2ff458ea79429e8860504fd | qsSelect :16（type Q·tc90Store 族·aac001=X 条件） | **IN registry :7482·通路替换**（新侧 /contract-search+/districts 读端点等价·REQ 本体无新前端挂＝如实记） |
| proc PKG_保险人员增减.PRC_变更参保地 | doSave :30（paraIn=[atc900,'2',aaa110_1]·xz 固定'2'） | **已移植**：Jishu6Cases.kt biangengCandi :245-353（procName 注册·六守卫+状态机+发号）＋insure.js :57-58 直调（xz radio 1/2/3·扩围） |

**同步表口径注记**：TC90＝旧库原始同步表（PG 侧只读不改造·同步表口径铁律级）——PRC_变更参保地 写 TC90（置 ATB90R='5'＋发新 ATC900 1e7 段）＝与同步覆盖并存的一阶段既定语义（变更另发新合同 1e7 段·insure.js :1-4 头注在册·PG 序列抬段防撞号 scripts/db/seq_offset.sql）——隔离月对拍列入 §五.3。

## 四、③.9 六类闭合（机械对点：计数行＝表行）

| # | 类 | 件 |
|---|---|---|
| P1 | ① | 写腿已接：btn_save→PRC_变更参保地↔insure.js biangeng :53-61＋Jishu6Cases biangengCandi :245-353（六守卫 verbatim·旧源 :7031-7312 双源亲读·**已接面**） |
| P2 | ① | 查询腿通路替换：qs_1/REQ-e652d03c↔/contract-search :222-230＋/districts :281-288（**已接面·probe206 实弹 50 行**） |
| P3 | ④ | 人员信息列收窄：旧 form_1 24 label 只读回显（身份五件套/参保基数三件套/经办三件套等）vs 新侧合同表 7 列（atc900/aac003/aac002/atb90r/atc905/aab004/atb930）＝回显信息面收窄→**池④弱件候选**（补面=变更前信息回显板候选·随池④弱件排期） |
| P4 | ⑤ | xz UI 扩围：旧固定 '2'（医保单线）vs 新 radio 1社保/2医保/3公积金 default '3'（insure.js :13/:114-118）＝**有意差异（扩围）**·数据行为同 proc 同语义·**候裁台账收编**（现行 85 条不含·勿径改台账）；同段微瑕：dsf-tip page 串「td/c/g 变更参保地 (30)」应为 td/c/bg（:125·候选勘正勿径改） |

计数行：①2＋②0＋③0＋④1＋⑤1＋⑥0＝**4 行**（4=4 ✓·立档 1 行＝仅 P3④弱·①已接面不立档·⑤候裁不立档·⑥死组申报不占行）。

## 五、隔离月候选

1. 写腿 proc 级对拍：同一 atc900 三线（xz=1/2/3）变更后 TC90 新旧行逐列 diff（六守卫逐条触发＋ATB90R='5'＋跨险种 '0'→'4'＋CASE quirk 列对拍＋seq_tc90_atc900 发号段验证）。
2. 守卫文案对拍：六守卫逐条触发 errMsg envelope 同形性（appCode=-1 vs 新侧 YueErr 形·文案逐字）。
3. 同步共存验证：变更新合同行（1e7 段）隔日全量同步后存活性＋旧合同 '5' 行同步回写行为（TC90 同步表口径·与 money.js/tb99_bp 族同案语境）。

## 六、运行时一证（在册实弹＋probe206 只读探针）

**在册实弹**：健康度「✅ 页面实测(卷18)」（角色清单 :555·卷18 页面实测在册）；insure.js W6 交付实弹（03册 :18/:144 在册引）；卷50 同包（PKG_保险人员增减）页面层实弹族（207 批卷64 装载复测语境）。

probe206_live.json（写键全未点·**verdict=true**）：旧侧 8091 `/pages/td/c/bg/tdcbg_cont.jsp` 浏览器装载（**无自动查询·safe**·qsSelect 不点＝需弹窗选人）——主面键 label 实拍「保存」btn_save verbatim＋**条件域 24 label 全读**（20 码表字段＋aaa110_1＋经办三件套＝§二清单漏登实证）＋typeof 三函数全 function（qsSelect/doSave/resetForm＝写键函数体在）＋网格 tr=-1（本页无网格＝表单页如实记）＋pageerrors 全程 0 条；新侧 8080 `?tab=insure` 深链接装载✓（TC90 同步集合 alert verbatim 实拍）＋**搜索合同读腿实弹**（输入「王」→合同网格 **50 行**＝/contract-search LIMIT 50 逐字印证·WorkbenchController :230）＋变更 radio/select/写键全不点（合同行不点选·变更面不展开）；pageerrors 全程 0 条。产物 work/probe206_live.json＋work/tdcbg_live.png＋work/new8080_insure_live.png。

## 七、R 核销与归属裁决（「单载 vs 回源」对照——两元核验恒行·**错吸第十四例**）

| R | 单载预设（209 指导单/worklist） | 回源实锚（盘点表原文行亲读＋册实文亲读·两元＝行内 proc/store/REQ＋旧挂载页路径） | 判 |
|---|---|---|---|
| R042 | 挂 I118-tdcbg | 盘点表 :53 `｜R042｜变更终止(03)｜:40｜一致（义务 3/4 见 §12）｜协议处理台四支 11/12/13/14｜结合部｜批1｜`→03册 :40 表行17＝「协议处理台四支 11/12/13/14｜tdae qxcl/xqcl/bgcl/zzcl｜回炉三件套＋取消 X｜audit.js tdae 页签｜saveDlg3 双 store｜一致」＝**真身=tdae 协议处理台四弹窗**（audit.js DLG3·qxcl/xqcl/bgcl/zzcl·旧挂载页 td/a/e≠td/c/bg·行内无 tdcbg 元素） | **已裁准＝错吸第十四例（210 验收裁准·211 批标注式改判）**（原「摘除候裁」作废——真身 td ae→补挂 I085-tdae 已落地〔00-总表 I085 R 列 210 验收裁准补挂·R042='12' 保存 03册 :40 表行17〕·与 I118 n=0 判定并存） |
| R055 | 挂 I118-tdcbg | 盘点表 :66 `｜R055｜变更终止(03)｜:188｜一致｜tdae 处理台门 atb911∈11-14 AND atb912 NOT IN(1,2)（tdae_cont.js:46）｜分支逻辑｜批2｜`→03册 :188 §12 表行18＝「tdae 处理台门 atb911∈11-14 AND atb912 NOT IN(1,2)（tdae_cont.js:46）｜tdae 页签 atb911__in=11,12,13,14＋T912D2{3,4}（audit.js:52-53）｜一致」＝**真身=tdae 处理台门**（tdae_cont.js:46 **即 I085册 §二 P1 行同锚**〔I085-tdae.md :23 引 :45-52·atb911 in('11','12','13','14') :46〕·铁证级） | **已裁准＝错吸第十四例（210 验收裁准·211 批标注式改判）**（同上组·补挂 I085-tdae 已落地·R055=处理台门 03册 :188 表行18） |

**单载 vs 回源结论**：两行全摘除·**错吸第十四例·已裁准（210 验收·211 批标注式落定）**（真身 tdae——祸因同第十二/十三例「worklist 就近归属＋域册号粗粒度」变体：**关键词「变更」错配**——R042/R055 行文「协议处理台四支/处理台门」系 tdae 协议变更处理域，worklist 按「变更」就近挂 tdcbg 变更参保地；而 03册 真正的 tdcbg 一致行（:41 表行18/:190 表行20）**从未被任何 R 行锚过**＝tdcbg 系无 R 锚页·本册判定全凭本册三证自立体考据）。两元核验恒行（208 采认）本批首执战果：行内 proc/store/REQ＋旧挂载页路径两元全崩（tdae_cont.js:46/audit.js/td/a/e vs tdcbg_cont.js:30/tc90Store/td/c/bg）。防复发成文随册 §七（与 I147 §七 同款）。

## 八、复测指引与探针产物

- 探针脚本 work/probe206_live.py（tdcbg＋tdcba 双旧页＋新侧 8080 ?tab=insure/?tab=yue 深链接）；产物 probe206_live.json＋tdcbg_live.png＋new8080_insure_live.png，work/ 归属本批新名无覆写。
- P3 列收窄补面随池④弱件排期（候指导方裁）；P4 xz 扩围台账收编＋tip page 串勘正候裁；R042/R055 **已裁准（210 验收·211 批标注式）**＝I085 侧补挂已落地〔00-总表 I085 R 列〕·本册维持 n=0 有效＝B1 首例无 R 锚册（判定凭三证自立体考据·如实申报）；本册勘误批 k 三处随 211 批落定（connect :4/:9＋⑥① :5/:6/:8 改写·grep「211 勘误 k」）。
