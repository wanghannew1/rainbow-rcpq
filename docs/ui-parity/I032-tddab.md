# I032-tddab 工资账号维护（B1 第 52 份·233 批·派遣费用域工资账号面·R206）

> 项定位：旧 td/d/ab/ 3 文件（tddab_cont.jsp 153 行＋tddab_cont.js 46 行＋tc90Store.ds.js :17 rowSetName **T.TC90**·2 键＋QS 五列 popup＋**表单页非网格页**〔17 字段：16 readonly＋bbb001 工资帐号唯一可编辑〕·**进页无自动查询** page_init :1-:9 只 connect＋resetForm 预填）｜新工作台 query 页 TABS dab 页签（:44-:45 `{ key:"dab", label:"工资账号维护", page:"派遣工资 tddab_cont", note:"TC90 工资账号(SERVICE)", sort:"aae036", q:"REQ-470083e72d86488fb7a69019c3361af1" }`·**q 键同号直用**·无 store pin〔registry stores 单支 tc90Store 恰合〕）。菜单：派遣费用管理→工资账号维护（09册 :36 行 15·02-派遣费用管理.md:5/:241）。worklist 位 50：`{"in":"I032","code":"tddab","n":1,"title":"工资账号维护","risk":"结合部","vols":["09"],"rns":["R206"]}`。
> 判定：**部分接（查询腿同号直用·R206 判词纯一致＝判词域查询通路维持×:143 节内暗注「保存写键未接→§6 行12」两半各自立档〔暗注型分域：判词行本体无注·暗注在节内〕×承载形变 QS+表单编辑→只读网格＋aae100='1' QS 预置过滤未随迁＋编辑域整腿未迁＋字段族漂移）**——R206 判词本体亲读（盘点表 :217 verbatim `| R206 | 查询面全图(09) | :36 | 一致 | 工资账号维护(dab) | 结合部 | 批1 |`＋09册 :36 母锚行 15）。查询腿亲读：旧 qsSelect :10-:19（:13 setCondition `atc900 = row.atc900` 等值＋:14 setInteraction **REQ-470083e72d86488fb7a69019c3361af1**＋:15-:17 query 回调 **jsid_form_tc90.bind(getRow("tc90Store",0))**＝表单绑定非网格）↔ 新 TABS dab.q **同号直用**（registry page=tddab_cont.jsp·Q·method=**query**·stores [tc90Store] 单支恰合·API 直击 routedTo store=tc90Store **table=TC90 verbatim 恰合**〔基表非视图·cols_n=203〕）＋probe218 运行时铁证 `/interaction/REQ-470083e72d86488fb7a69019c3361af1?page=1&pageSize=10&sort=aae036&order=desc` **verbatim**＋PG 实测 tc90=53,017（231 批同值稳定）。×真缺口＝立档 3（②P4×1＋④P3×1＋④P4×1）：**②P4 QS 预置过滤 aae100='1' 未随迁**（cont :3-:4 `var value = "aae100 = '1'";// quicksearch过滤条件`＋:4 qs_1.setBindingVars＝**QS 选人组件预置活过滤**〔只筛在职〕·PG 实测 tc90 aae100='1'=**48,887** vs 全量 53,017＝差 4,130 行集收窄实证·I038 zzz011/§6 行14 活过滤族同批候隔离月）＋**④P3 强编辑域整腿未迁**〔**§6 行12＋:143 暗注双重引判**：保存腿 doSave :20-:34 validate 门「请校验必录项!」:32＋isModifiedAndValidate 门 :22＋setInteraction **REQ-08b24c93930d40c88de55e16ec4f24bc** :23（registry method=**update** 在册·**新前端零消费 grep=0 实证**）＋save :24「保存成功」:26；新增腿 resetForm :35-:46 模板预填（aae100='1' :38＋aae011/017/019/020 本用户 :39-:42＋aae036 getCurrentDBTime :43）＋「新增」键 :7；**bbb001 工资帐号＝唯一可编辑字段**（jsp :129/:132 无 readonly meta·余 16 字段全 readonly）＝保存写腿语义＝改工资帐号；新 TABS 无 save 键无表单＝编辑域整缺〕＋**④P4 字段族漂移＋QS 五列 popup 未随迁并案**（旧表单 17 字段〔jsp :41-:152：aac003/aac002/aac004/aac006/atc901/aae005/ccc001/atc90f/atb90r/atc90x/atb904/aab004/aab004_1/**bbb001**/aae019/aae020/aae036〕＋QS 五列 popup〔qs_1 configId=tc90 jsp :26：aac002/aac003/aab004/atc90f/atb90r＋defaultText「输入身份证号或姓名查询已保存的派遣员工」〕vs 新网格默认勾选 12/203〔probe218 截图「字段(12/203)」verbatim·API cols_n=203 **恰合**〕＝**交集 1**（aab004 单位名称）·旧 16 字段新默认族无·**bbb001 工资帐号系 203 池可勾选非默认＝维护目标列缺席默认面**·I038/I051/I046/I041/I037 ④P4 同款口径）＝②1④2⑤1＝**4 行**（立档 3·⑥死组申报不占行）。×⑤1＝**承载形变**（旧 QS 选人→表单编辑页 vs 新只读网格页＝azbb/I071 承载形变先例同族）＋进页形变（旧 resetForm :8 进页预填〔probe218 经办日期「2026-12-08」实拍〕vs 新 lazy-load 点击页签即查）＋排序新 sort=aae036 desc 通用形制（旧表单页无排序概念＝形变如实记）。×⑥死组＝**tddab_cont.js 46 行全活零注释死**（③.9 计数：②1④2⑤1＝4 行·立档 3）。〔299 批回执 300：②P4 aae100 预置过滤已实施摘池（形态改铸候裁＝QS→通用条件行预置·操作步对照见清册）〕

## ① 项定位（三证）

- 旧：td/d/ab/ 3 文件（1 ds＋cont jsp/js·word-boundary 全域 `grep -rlnw tddab` 集外零＝归属单一）。菜单登记：09册 :36（行 15）＋02-派遣费用管理.md:5（菜单序 32）/:241（§10 实测 2 键·09册 :144 证① verbatim）。
- 新：query.js TABS dab 项（:44-:45）＋00-总表 :86＋00b :87。
- 双副本：rainbowpq/work/rcpq_backup_20261126_pre_fresh（228 裁准形制·diff 留痕见 ⑩）。

## ② 旧系统全链（probe218 实拍·写键全不点）

**connect 4 条全录**（tddab_cont.js page_init :1-:9）：page_render :2＋qs_1 onSelect qsSelect :5＋**btn_save onClick doSave :6**＋btn_add onClick resetForm :7＋resetForm() :8（进页预填·无查询＝safe）＝**4 条全活零注释死**。**键族 2 键**（jsp 实拍 verbatim）：btn_save「保存」＋btn_add「新增」（**保存键红线不点**）。**probe218 实拍**（work/probe218_live.json＋p218_old_tddab.png）：btns 2 verbatim「保存/新增」＋labels 17 verbatim「姓名/公民身份号码/性别/出生日期/年龄/联系电话/是否已派遣/合同签订类型/合同状态/结算单元名称/协议类别/单位名称/部门/工资帐号/经办人/经办机构/经办日期」＋flds 44＋gridRows 0（**表单页**）＋funcs doSave/resetForm/qsSelect/page_init 全 function·doQuery/doReset/doDel **undefined＝QS+表单形制运行时实锤**＋**reqs interaction_hits=[]＝进页无自动查询 safe 运行时实证**＋pgerr 0。截图：TitlePane「工资账号维护」:24（页面名）＋右上 QS「输入身份证号或姓名查询已保…」＋表单 17 字段实拍（**bbb001 工资帐号黄色必录高亮**＋aae036 经办日期「2026-12-08」预填实拍＝resetForm :43 getCurrentDBTime 运行时铁证）＋底部「保存/新增」两键实拍。腿锚：qsSelect :10-:19 全录（:11 resetForm 先清＋:13 setCondition `atc900 = row.atc900`＋:14 REQ-470083e7…＋:15-:17 query 回调 jsid_form_tc90.bind(getRow("tc90Store",0))）；doSave :20-:34 全录（:21 validate 门＋:22 isModifiedAndValidate 门＋:23 **REQ-08b24c93…**＋:24 save＋:25-:29「保存成功」＋:31-:33 else「请校验必录项!」）；resetForm :35-:46 全录（:36 reset＋:37-:44 addRow 模板〔aae100='1'＋aae011/017/019/020＋aae036〕＋:45 bind）。**QS 预置过滤**：:3-:4 `var value = "aae100 = '1'";`＋`qs_1.setBindingVars("value", value)`＝quicksearch 传值活过滤（jsp :26 qs_1 configId=tc90 popup 五列）。**表单字段族 17**（jsp :41-:152）：16 readonly（aac003 :41/aac002 :47/aac004 :53/aac006 :61/atc901 :67/aae005 :73/ccc001 :81/atc90f :87/atb90r :93/atc90x :101/atb904 :107/aab004 :115/aab004_1 :121/aae019 :137/aae020 :143/aae036 :149）＋**bbb001 工资帐号 :129/:132 唯一可编辑**。

## ③ 新侧全链（query.js TABS dab 键级·probe218 实拍）

TABS dab 项 :44-:45 verbatim（key dab/label 工资账号维护/page 派遣工资 tddab_cont/note TC90 工资账号(SERVICE)/sort aae036/q REQ-470083e7…·无 preset 无 save 无 store pin）＋通用网格动态列（字段(12/203)）＋wb-pager＋通用组合条件行。**probe218 实拍**（p218_new_dab.png）：tabhit true＋rendered true＋reqs 铁证 `/interaction/REQ-470083e72d86488fb7a69019c3361af1?page=1&pageSize=10&sort=aae036&order=desc` **verbatim**＋网格真渲染默认 12 列实拍（atc900/baz001/baz002/atb930/atb900/aab001/id/aab004/aab001_1/id_1/aab004_1/aac001）＋10 行实数据（合同号 70876/20991473 族）＋页签「工资账号维护」高亮 verbatim＋note「TC90 工资账号(SERVICE)」页签上方 verbatim＋「**字段(12/203)**」＋高级条件＋pgerr 0。**API 直击**（232 验收课四）：routedTo=LemisBusinessMgrPoJo.query·store=tc90Store·**table=TC90 verbatim**（基表）·cols_n=203·rows_n=1（http 200 五字段全通）。registry/interactions.json 两码甄别：REQ-470083e7（page=tddab_cont.jsp·Q·method=**query**·stores [tc90Store]）＝新侧消费（q 键）✓；**REQ-08b24c93（page=tddab_cont.jsp·Q·method=update·stores [tc90Store]）在册＝新前端零消费**（query.js 及全 js grep=0 实证）＝保存写腿通路备而未接·恰合 09册 :148 暗注「REQ-08b24c93 在旧侧 update 通道」。

## ④⑤ R206 判词复核段（判词域＝查询通路·:143 暗注型分域两半各自亲读单列）

- **判词本体两处亲读**：盘点表 :217 verbatim（见判定段·**判词纯「一致」无行内分域注**）；09册 :36 母锚 verbatim（行 15）＝`| 15 | 工资账号维护(dab) | td/d/ab/tddab | 工资账号维护（02-派遣费用管理.md:5/:241） | tc90Store→TC90（tc90Store.ds.js:17） | REQ-470083e7…（tddab_cont.js:14） | tc90Store/TC90 | 一致 |`。
- **判词「一致」落点三锚亲读复核维持**：①REQ 码＝qsSelect **:14** 与母锚「tddab_cont.js:14」verbatim 恰合＋完整码 REQ-470083e72d86488fb7a69019c3361af1＋新 TABS dab.q 同号直用＋probe218 运行时 URL 铁证；②store＝tc90Store→TC90（tc90Store.ds.js :17 rowSetName `com.neusoft.lemis.apps.entities.baseDB.T.TC90` verbatim 亲读）；③实弹路由＝母锚 pin 列「tc90Store/TC90」与 API 直击 routedTo/store/table **verbatim 恰合**（registry 单支 stores＝候选链无歧义）。
- **:143 节内暗注原文亲读**（233 单 §一 亲读义务·09册 §2.5 td/d 组）：:141 `### 2.5 td/d 组（dab/df）`＋**:143 `- **dab 工资账号维护**（判定=一致；保存写键未接→§6 行12）`**＋:144 证①〔02-派遣费用管理.md:5（菜单序 32）/:241（§10 实测 2 键）〕＋:145 证②〔tc90Store.ds.js:17 …T.TC90〕＋:146 证③〔tddab_cont.js:14（:23 保存态 REQ-08b24c93…）〕＋**:148 `  - 注记：保存写键未接＝§6 行12（REQ-08b24c93 在旧侧 update 通道）。`**——**暗注型分域**（判词行本体 :36 纯「一致」·保存写键缺面登记在节内暗注非判词行）＝两半各自立档：查询腿半＝判词域维持「一致」·保存写键半＝§6 行12 引判（:293 行内列 `dab 保存（tddab_cont.js:23）` verbatim 恰合·判语「有意差异（查询面只读化；UI 缺面挂账→§8/发现 9）」）——本册 ④P3 立档引判·严禁吞进「一致」亦不越域扩面（R201/R291/R211 分域判词先例同款口径·第四例）。
- **网关侧甄别补记**：REQ-08b24c93 registry method=update 在册＝**interaction 通路在册**（与 I037 PRC_删除结算单元 /proc 不在册异）＝dab 保存写腿系「通路备而 UI 缺」·二阶段接线成本低如实记（hq 删除腿系「通路+UI 双缺」整链缺·两页甄别差异如实分记）。

## ⑥ R 行核销

- **本册核销＝R206**（盘点表 :217 verbatim 见 ④段）——判词「一致」查询腿三锚亲读复核**维持**＋:143 暗注保存写键半各自立档＋**worklist 位 50 rns ["R206"] 维持零勘正**。**title 四处一致✓**（worklist 位50＝盘点表 :217「工资账号维护(dab)」＝09册 :36 行名＝query.js :44 label＝旧 jsp :24 TitlePane「工资账号维护」＝probe218 双侧截图 verbatim——无出入无裁决段·与 I041/I037 title 案异如实记）。
- 00-总表 :86 判定列键级精化＋00b :87 判定列随精化（233 批）。

## ⑦ 真缺口立档（③.9）

| ③.9 | 池 | 内容 | 锚 |
|---|---|---|---|
| ②P4→**已实施候验**（299 批·形态改铸候裁＝旧 QS 弹窗 setBindingVars→新通用条件行预置） | 查询池 | **QS 预置过滤 aae100='1' 未随迁**（旧 :3-:4 qs_1.setBindingVars 活过滤只筛在职 vs 新通用条件行零预置·PG 实测 tc90 aae100='1'=**48,887** vs 全量 53,017＝差 4,130 行集收窄实证·活过滤族〔I038 zzz011/I041 §6行14/I037 aaz011 同批〕候隔离月实弹对拍） | tddab_cont.js :3-:4 verbatim＋PG 两基数实测 |
| ④P3 | 界面件池（强） | **编辑域整腿未迁**〔§6 行12＋:143 暗注双重引判「查询面只读化；UI 缺面挂账→§8/发现 9」：保存腿 doSave :20-:34（validate「请校验必录项!」＋isModifiedAndValidate＋REQ-08b24c93 :23 method=update「保存成功」）＋新增腿 resetForm :35-:46（模板预填 aae100='1'+本用户四键+aae036 当前时间·「新增」键 :7）＋**bbb001 工资帐号唯一可编辑字段 jsp :129/:132**＝保存写腿语义＝改工资帐号·REQ-08b24c93 registry 在册**新前端零消费 grep=0**＝通路备而 UI 缺〔与 I037 PRC 不在册「通路+UI 双缺」异如实分记〕·候二阶段（TABS save 键或弹窗形制接线）〕 | tddab_cont.js :20-:46 verbatim＋jsp :129/:132＋registry 两码甄别＋/proc·/interaction registry 实查 |
| ④P4 | 界面件池（弱） | **字段族漂移＋QS 五列 popup 未随迁并案**（旧表单 17 字段〔16 readonly+bbb001〕＋QS 五列 popup〔qs_1 configId=tc90 jsp :26〕vs 新网格默认 12/203〔截图 verbatim·API cols_n=203 **恰合**〕＝**交集 1**（aab004）·旧 16 字段新默认族无·bbb001 203 池可勾选非默认＝维护目标列缺席默认面·④P4 同款口径第 6 例） | tddab_cont.jsp :26/:41-:152 verbatim＋probe218 截图 |
| ⑤1 | —（不立档） | **承载形变**（QS+表单编辑页→只读网格页＝azbb/I071 先例同族）＋进页形变（旧 resetForm :8 预填〔经办日期 2026-12-08 实拍〕vs 新 lazy-load）＋排序新通用形制（旧表单无排序概念） | — |

## ⑧ ⑥死组申报（不占行）

**tddab_cont.js 46 行全活零注释死**（全卷亲读：无注释死行·无未定义死分支·:25/:27 hq 卷注释死形制此处零）——⑥死组空卷如实申报不占行。

## ⑨ probe218 运行时一证（只读·保存键红线不点）

verdict=true 四段（与 I037 同批同 json）：旧 tddab（8091·JSESSIONID 注入）：btns 2 verbatim「保存/新增」＋labels 17＋flds 44＋gridRows 0（表单页）＋reqs interaction_hits=[]＝safe＋pgerr 0（**保存键红线不点**·funcs doQuery/doReset/doDel undefined＝QS+表单形制实锤）。新 8080 点击页签法 #tab-dab（213d 课）：tabhit true＋reqs 铁证 `/interaction/REQ-470083e7…?page=1&pageSize=10&sort=aae036&order=desc` verbatim＋真默认 12 列（atc900 合同号族）＋10 行实数据＋「字段(12/203)」＋pgerr 0。**API 直击并测**（232 验收课四）：routedTo=LemisBusinessMgrPoJo.query＋store=tc90Store＋table=TC90＋cols_n=203＋rows_n=1 全通。**PG 实测**：tc90=**53,017**（231 批 probe213f 同值稳定）·tc90 aae100='1'=**48,887**（②P4 行集收窄两基数）。t1 课精化再证同 I037 ⑨（ths 全 DOM 前 12 系字段面板元数据表·真默认列以截图 verbatim 为准）。

## ⑩ 错配专条＋三层存活性＋双副本

错配专条六组全过（与 I037 同批·grep_exit 真值经文件重定向）：①td/d/ab 卷 grep `tdhq` 零（work/mg_ab_hq.txt）；②td/d/ab 卷 grep PCRE `\btdab\b|tdda\b|tdac` 零（work/mg_ab_fam.txt·**tdab 派遣协议族〔td/a/b I082〕＋tdda 工资细项设置〔02卷 :56-59 弹窗〕一字差双向从严**）；③td/d/ab 卷 grep `azaa|azab|azad` 零（work/mg_ab_az.txt）；④td/h/q 卷反向 `tddab|tdda\b|tdab[^c]|tdac` 零（work/mg_hq_dab.txt）；⑤td/h/q 卷 h 家族 PCRE 零（work/mg_hq_h.txt）；⑥word-boundary 全域 `tdhq`/`tddab` 集外双零（work/mg_hq_oob.txt/mg_ab_oob.txt）。三层：键层＝probe218 旧 2 键/新页签+字段按钮实拍；connect 层＝4 条全活零注释死；REQ registry 层＝**两码甄别**（REQ-470083e7 query 消费中＋REQ-08b24c93 update 在册零消费）＋probe218 运行时 URL verbatim＋API 直击 table=TC90 cols_n=203。双副本：rainbowpq/src/main/webapp/pages↔rainbowpq/work/rcpq_backup_20261126_pre_fresh/lemis/pages `diff -rq` **ab 卷 3=3 文件 IDENTICAL 0 diff**（1 ds＋cont jsp/js·233 批实测·228 裁准形制）。

## ⑫ 清册联动与终态（233 批·work/link_233.py 实算闭合）

档位 50→52 两行（I037 节＋本节＝3+3 行档）＋§二 133→139＋§三(a) 123→129（pending 128·池② 36→38·池④ 59→63）＋§四 122→128＋池②/池④ 随动＋§六 50→52 源＋合计 133→139（129a+9b+1c）·插段后行号重钉＋引 query.js 行号随批重钉（u1 恒行落实）。B1=52/63。
