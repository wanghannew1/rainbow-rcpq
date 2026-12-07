# I071-azbb 个人基本信息变更（B1 第 43 份·225 批·个人档案域·R212 归属判定＝非本册）

> 项定位：旧 az/b/b/azbb_cont.jsp＋azbb_cont.js＋ac01Store.ds.js（**3 文件极简页**〔226 验收勘误批 r③：原记 4 文件系计数微漂·实盘 az/b/b=3（ac01Store.ds.js＋azbb_cont.js＋azbb_cont.jsp）〕·cont 137 行·jsp 108 renderType 字段·5 FieldSet：基本信息 open/学历信息 fold/职业资格信息 fold/用工信息 open/经办信息 open）｜新工作台 **query 页 azba 家族页签**（query.js :295-:321 页签「员工档案变更(azba)」·kv 自述「azba/azbb/azbd 同族一次表单化(桥单 104)」·检索两字段＋3 编辑字段＋保存）。菜单：人才派遣管理→个人基本信息管理→个人基本信息变更（00-总表 :125·00b·R212 系错挂本批勘正）。
> **R212 归属判定（225 单第一优先·五步全录）＝R212 实只配 azba·非本册**：①09册 :45 原文行亲读＝azba 单页表单行（编号列「—」·页名列 verbatim「员工档案变更(azba 表单)」·**行内自注「注意『个人基本信息变更』系同族 azbb 页名 01卷:204，勿混」＝明示 azbb 非本行面**〔勘误批 r②：该自注二级引文 01卷:204 悬空（01卷 :204 实文空行＋01卷全域 azbb 零命中＝09册 陈旧引文·不影响判定本体·归对账批引文漂族·09册 :45 已标注式注记）〕·判词「一致（104 波已验收面）」系 azba 表单·母锚 REQ-azba_cont-ac01Store-Query/Save（azba_cont.js:102/:137）全系 azba 大写码）；②旧两页调用面亲勘＝azbb 小写三码单 ds 极简页（:119/:130 `REQ-azbb_cont-ac01Store-query`＋:23 `REQ-azbb_cont-ac01Store-save`·4 文件）vs azba 大写主码＋哈希码＋33 文件 12 弹窗族大面·两页调用面零交集；③新 query.js 亲勘＝azba 33 处实挂（:174 区块＋:180 REQ-azba_cont-ac01Store-Query＋:186 azbaSave）vs **azbb 2 处纯注释**（:174/:297 零 REQ-azbb 前端引用·REQ-azbb_cont-ac01Store-query/save 两码 registry 在册〔interactions.json :10464/:10475·query=LemisBusinessMgrPoJo.query/save=azbb_azbbService.update〕＝**后端通路备·前端零消费**）；④裁决＝R212 实只配 azba——azbb 在 09 卷无 R 行（盘点表 :222 R211=tdhaa/:223 R212=azba 表单/:224 R213=查询通路承诺行·三行亲读均非 azbb 面）＝**azbb 漏登如实申报勿虚配**（185 先例·R 号归属以盘点表原文行＋旧源调用面为唯一裁决锚）；⑤判定结论入两册＋worklist/00-总表勘正随勘误批 r。
> 判定：**部分接（同族表单化承载·104 单任务书语言在册）×真缺口＝azbb 专属保存链未随迁＋字段族收窄＝立档 2**——承载判定锚＝桥单 104 done/20261201-104.rcpq-loop.md :5/:16 verbatim「query.js 待补 3 页(azba/azbb/azbd 同族一次表单化+tdhaa 标签)」＝**同族一次表单化系指导方任务书设计意图**（非本次翻案对象·I071 旧「已接（query.js:174 码注×2）」判定依据复核：码注×2 系注释自述非实挂·但承载关系真实存在＝家族页签确系 azbb 同族承载面·判定修正为部分接如实记）。×真缺口＝①**azbb 专属保存链未随迁**（旧 doSave :16-34 confirm 防呆「该操作将同步变更至相关业务表数据，是否继续保存？」＋REQ-azbb_cont-ac01Store-save→azbb_azbbService.update 同步链 vs 新侧家族表单 azbaSave 走 REQ-azba_cont-ac01Store-Save=AzbaService.changeJbxx 留痕链〔AC01/TC90/TC90_LIST·query.js :315 tip verbatim〕＝**两后端语义差：update 同步业务表 vs changeJbxx 留痕·azbb 同步链新前端零消费**·registry save=update 在册）＝池④P3；②**字段族收窄**（旧 108 renderType 5 FieldSet 表单族 vs 新 3 编辑字段 aae005 联系电话/aac010 居住地址/aac009 户口性质〔aac003/aac002 disabled〕）＝池④P4。×有意差异＝confirm 防呆未随迁（azbaSave :186-193 无 confirm 直存）＋同族表单化承载形变（kv 自述在册）＝⑤1 如实记。×⑥死组＝azbb 无注释死 connect（5 条全活·如实记）。
> ③.9 计数：④2⑤1＝**3 行**（立档 2·R212 判定段不占立档行）。

## ① 项定位（三证）

- 旧：az/b/b/ 3 文件（226 验收勘误批 r③ 勘正：原记 4 系计数微漂·实盘 3）（cont.jsp＋cont.js 137 行＋ac01Store.ds.js·**无弹窗族无第二 ds**＝az 系最简页）。菜单登记：00-总表 :125（本批勘正 R212→漏登申报·判定列键级精化）＋00b。
- 新：query.js azba 家族页签（:295-:321）＋kv :297 同族自述＋00-总表 :125。
- 双副本：az/b/b/ `diff -rq` **IDENTICAL 0 diff**（3 文件·勘误批 r③ 勘正·真路径＝src/main/webapp/pages↔work/rcpq_backup_20261126_pre_fresh/lemis/pages）。

## ② 旧系统全链（probe214 实拍·写键全不点）

**键族 4 键**（connect 5 条全录：root_1_2_1 onSelect doQueryAc01 :4＋jsid_save onClick doSave :10＋jsid_aac002 onChange doCheckAac002 :6＋jsid_aae00b onChange doCheckAae00b :7＋jsid_add onClick resetForm :9）＝树选＋保存＋两 onChange 校验＋清屏。**probe214 实拍**（work/probe214_live.json＋old_azbb_face.png）：5 FieldSet 标题 verbatim（基本信息/学历信息/职业资格信息/用工信息/经办信息）＋「保存/清屏」键族＋QS 提示「请输入公民身份号码或姓名」＋flds 144＋labels 15（公民身份号码/出生日期/户口性质/联系电话/残疾证号码/现居住地详细地址/家庭详细地址/招工性质/用工性质/经办日期族）＋funcs＝doSave/doQueryAc01/resetForm/doCheckAac002/doCheckAae00b 全 function（azba 专属 doAdd/doDelAc01/doImport/doAae013 全 undefined＝**两页函数族互斥反证**）＋gridRows 0 无网格＝表单页 safe＋pgerr 0。腿锚：doSave :16-34（isModifiedAndValidate([root_1_3])＋confirm「该操作将同步变更至相关业务表数据，是否继续保存？」＋REQ-azbb_cont-ac01Store-save :23＋save 回调「保存成功!」＋form 重绑）；doQueryAc01 :109-134（树选行→confirm 无数据提示「提示信息」:115＋REQ-azbb_cont-ac01Store-query :119/:130 两支）；doCheckAae00b :36+（aae00b 查重校验）。

## ③ 新侧全链（query.js azba 家族页签键级·probe214 实拍）

页签「员工档案变更(azba)」（:295）＋kv verbatim「azba/azbb/azbd 同族一次表单化(桥单 104): 个人基本信息变更 changeJbxx→AC01/TC90/TC90_LIST 留痕; 查询后编辑三个常用字段保存」（:297·**azbb 唯二出现之二·纯注释**）；检索族（field select aac003 姓名/aac002 身份证＋q 前缀输入＋查询键 azbaSearch）；编辑三字段（aac003/aac002 disabled＋aae005 联系电话/aac010 居住地址/aac009 户口性质三可编辑）；保存 azbaSave :186-193（REQ-azba_cont-ac01Store-Save {rows:[azba.row]}＋成功文案「变更已保存(changeJbxx→AC01/TC90/TC90_LIST 留痕)」＋tip note「REQ-azba_cont-ac01Store-Save→AzbaService.changeJbxx(整行 update 通道)」:315 verbatim）。**probe214 实拍**（new8080_query_azba_tab.png）：kv 两行 verbatim＋btns「查询」＋labels「检索」＋rows=0（检索键不点＝查询需 q 前缀非空否则 warning 弹「先输入姓名/身份证前缀」:177＝形制如实记）＋reqs 无 azba REQ＋pgerr 0。

## ④⑤ 判定依据复核段（00-总表 :125 旧「已接」判词亲读＋104 任务书锚）

- 旧判定「已接（query.js:174(码注×2)）」亲读复核：码注×2＝:174 区块头注释＋:297 kv 说明**纯注释两处**·**azbb 的两 REQ 码（query/save）新前端零实挂**（全仓 grep REQ-azbb 仅 interactions.json :10464/:10475 registry JSON 两处＋query.js 注释内无码引用）＝旧「已接」判定依据系注释非实挂·**但承载关系真实**（家族页签确承载 azbb 同族语义·kv 自述点名 azbb）→判定修正**部分接**如实记（非翻案为未接：104 单任务书语言「同族一次表单化」=指导方设计意图在册·承载即接面·差异以真缺口如实立档）。
- 104 单锚亲读：done/20261201-104.rcpq-loop.md :5「③query.js 待补 3 页(azba/azbb/azbd 同族一次表单化+tdhaa 标签)」＋:16 表行「待补 3 | azba/azbb/azbd 同族一次表单化(azba 路由已在)+tdhaa 月费用查询」＝任务书级设计语言·**非细粒度验收裁决**（三页字段族/保存链差异未在 104 单裁决面）＝本批立档不与 104 矛盾（104 承诺的是「表单化承载」·本批申报的是「azbb 专属链+字段族未入承载」）。
- **azbb_azbbService.update 同步链语义锚**：azbb doSave confirm 自述「该操作将同步变更至相关业务表数据」＋registry :10475 save→azbb_azbbService.update＝同步链在册；新 azbaSave 走 changeJbxx（AC01/TC90/TC90_LIST 留痕）＝**调用即异链**·azbb 同步语义未随迁（候选缺陷面：azbb 用户经家族表单保存=走 azba 留痕链·同步业务表行为丢失·候隔离月实弹）。

## ⑥ R 行核销（R212 归属判定段）

- **本册无 R 行核销**——worklist 位 41 rns ["R212"] 系错挂（五步判定见册头·R212 实只配 azba·azbb 在 09 卷无 R 行）＝**漏登如实申报勿虚配**（185 先例）：azbb 真配 R 应在盘点表后续批次寻或补登·本批不虚配任何 R 号。worklist 位 41 rns 勘正随勘误批 r（["R212"]→[]·n 1→0 候裁勿径改——**rns 摘除后 n 归零＝登记面缺口候选**·与 azba n=1 vols ["03","09"] 册03 腿无 R 行同族如实申报）。
- 00-总表 :125 R 列本批勘正（R212→「—（R212 归属 azba·本册漏登申报·勘误批 r）」标注式）＋判定列键级精化（「已接（query.js:174(码注×2)）」→「部分接（同族表单化承载·azbb 两码 registry 在册零消费·保存链未随迁④P3＋字段族收窄④P4）」）。

## ⑦ 真缺口立档（③.9）

| ③.9 | 池 | 内容 | 锚 |
|---|---|---|---|
| ④P3 | 界面件池（弱） | **azbb 专属保存链未随迁**（旧 doSave confirm「该操作将同步变更至相关业务表数据，是否继续保存？」防呆＋REQ-azbb_cont-ac01Store-save→azbb_azbbService.update 同步链 vs 新侧家族表单 azbaSave 走 azba changeJbxx 留痕链＝调用即异链·azbb 同步语义未随迁·registry save=update 通路在册零消费） | azbb_cont.js :16-34 verbatim＋interactions.json :10475＋query.js :186-193 |
| ④P4 | 界面件池（弱） | **字段族收窄**（旧 108 renderType 5 FieldSet〔基本信息/学历/职业资格/用工/经办〕＋残疾证号码/现居住地/家庭详细地址/招工性质/用工性质等 labels 15 实拍 vs 新 3 编辑字段 aae005/aac010/aac009＋2 disabled） | probe214 old_azbb labels＋query.js :303-:313 |
| ⑤1 | —（不立档） | confirm 防呆未随迁（azbaSave 无 confirm）＋同族表单化承载形变（104 任务书语言在册）＋5 FieldSet→单表单如实记 | — |

## ⑧ ⑥死组申报（不占行）

azbb_cont.js connect 5 条全活（**零注释死**＝az 系最简页如实记）；debugger 残迹域如实记；ac01Store.ds.js 单 ds 无死件。

## ⑨ probe214 运行时一证（只读·写键全不点）

verdict=true·证据 work/probe214_live.json＋old_azbb_face.png＋new8080_query_azba_tab.png：旧 azbb（8091 az/b/b/azbb_cont.jsp·JSESSIONID cookie 注入 probe213 同法）5 FieldSet 标题 verbatim＋保存/清屏键族＋flds 144＋labels 15＋funcs 五函数全 function＋azba 专属四函数全 undefined＝互斥反证＋gridRows 0 表单页 safe＋pgerr 0（**写键 jsid_save/jsid_add 全不点**·首跑无 cookie「会话过期,请重新登录」artifact 如实记＝probe213 同族环境面·cookie 注入后真装载）。新 8080 ?tab=query＋点击页签法 tab-azba（213d 课形制）：kv verbatim＋查询键＋检索 label＋rows=0＋reqs 无 azba REQ＋pgerr 0（保存键不点·检索键不点）。

## ⑩ 错配专条＋三层存活性

azbb 卷 grep `azba` **零命中**＋azba 卷 grep `azbb` **零命中**（双向互锁·kv 注释「azba/azbb/azbd」系 query.js 新侧文件非 az/b 卷＝不涉）；az 两卷 grep `tdab\|tdac\|tdaa\|tdca` **零命中**＋grep `azaa\|azab\|azad` **零命中**（225 单 §三 三组全过·grep_exit=1 真值）。三层：键层＝probe214 旧 4 键全实拍＋新家族页签键族实拍（查询键可视·保存/检索不点）；connect 层＝5 条全活零注释死；REQ registry 层＝REQ-azbb 两码（:10464 query/:10475 save=azbb_azbbService.update）registry 在册（/interaction/registry API count=685 内 azbb hits=2 实查）＋**新前端零消费**（query.js 零 REQ-azbb 引用）＝通路备未用如实记。
