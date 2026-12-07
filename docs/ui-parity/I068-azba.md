# I068-azba 个人基本信息维护（B1 第 44 份·225 批·个人档案域·R212 真主）

> 项定位：旧 az/b/a/azba_cont.jsp＋azba_cont.js（450 行·39 文件〔14 ds＋25 非 ds·226 验收勘误批 r③：原记 33 文件系计数微漂·实盘 39〕·141 renderType 字段·5 FieldSet 全 open：基本信息/学历信息/职业资格信息/用工信息/经办信息＋12 弹窗族）｜新工作台 **query 页 azba 家族页签**（query.js :295-:321 页签「员工档案变更(azba)」·检索＋3 编辑字段＋azbaSave）。菜单：人才派遣管理→个人基本信息管理→个人基本信息维护（00-总表 :122·00b·R212）。worklist 位 42：`{"in":"I068","code":"azba","n":1,"title":"个人基本信息维护","risk":"结合部","vols":["03","09"],"rns":["R212"]}`。
> 判定：**部分接（查询＋保存两腿同号直用·R212 判词「一致（104 波已验收面）」两腿复核维持×承载面收窄大族如实立档）**——R212 归属判定五步全录见 I071 册头＋盘点表 :223 原文行亲读（「员工档案变更(azba 表单)」原文点名 azba）。两腿亲读：①查询腿 azbaSearch :176-185＝REQ-azba_cont-ac01Store-Query 同号直用（registry query 在册·api.iquery params[field__like] 前缀族）；②保存腿 azbaSave :186-193＝REQ-azba_cont-ac01Store-Save 同号直用（registry method=**changeJbxx**＝AzbaService.changeJbxx·query.js :315 tip note「REQ-azba_cont-ac01Store-Save→AzbaService.changeJbxx(整行 update 通道)」verbatim·成功文案「变更已保存(changeJbxx→AC01/TC90/TC90_LIST 留痕)」＝AC01/TC90/TC90_LIST 三表留痕在册）——R212 判词「一致」落点＝104 波验收的两码通路面（09册 :45 母锚 REQ-azba_cont-ac01Store-Query/Save azba_cont.js:102/:137 与新侧两码同号·判词维持）。×真缺口＝承载面收窄＝立档 3（④P3 强×2＋④P4 弱×1）：**删除腿整腿未迁**（doDelAc01 :56-97：TC90 checkIsHave 门「该人员已经签订了派遣协议，不能删除基本信息！」＋confirm「该操作不能回退，确定删除该人员信息？」＋deleteRow(0)＋**REQ-e6b5df9509a14ad79fb8d57e9e8092e3 哈希码**〔interactions.json :10729 type M·LemisBusinessMgrPoJo.update·stores ac0d/ac0b/ac01 族〕物理删＋删后 aae019/020/036/aae00r='0' 模板行预填＋jsid_aac002/aac003 复位＝**物理删铁律 8 候选族**·新侧不搬＝档案删除功能缺失面·registry 在册零消费）＋**导入＋学历/职业资格 tab 族整域未迁**（doImport :160-176 azba_dialog_imp「个人基本信息导入」＋tab2add :356-374 azba_dialog_jybj「教育背景」＋tab3add :376-394 azba_dialog_gzjl「工作经历」＋tab2del/tab3del :396-430 deleteSelectedRows＋REQ-azba_cont-ac01Store-Save 物理删族＋tabControl :336-354 页签切换 ac0d/ac0b 双 store 复挂——**12 弹窗族**〔imp/jybj/gzjl/ac01_lb/ac07/grlb/para/query/query_xz/tcysda/frame_jtcy/gxz〕·registry 弹窗码 5 支在册〔ac01_lbStore-Query/Save·gzjl_save·jybj_save·imp-ac01_bpStore-query·tcysda-cc0pStore-Q〕零前端消费）＋**新增腿/记录事项/四校验/字段族收窄并案**（doAdd :111-127 isModified confirm＋resetForm 纯前端·doAae013 :178-193 ac07 记录事项弹窗〔**「请先保存单位基本信息!」文案错挂旧缺陷面如实记不搬**＝个人页文案说「单位」〕＋onChange 四 regex 校验未随迁〔aac002 身份证 doCheckAac002/aae00b 查重/aae00c 手机「手机号码不符合规则！」/aae008 邮编「邮编不符合规则！」〕＋141 renderType 5 FieldSet vs 新 3 编辑字段＋2 disabled）。×有意差异＝进页无自动查询 safe（新侧同·检索键需 q 前缀）＋aac002/aac003 disabled 形变＋12 位预置「220100000000」（旧 :41-42 族·107 返工同款）＋「2026-12-08」经办日期预填＋azba n=1 vs vols ["03","09"] 册03 腿盘点表无对应 R 行＝**登记面缺口候选如实申报勿虚配**＝⑤1。
> ③.9 计数：④3⑤1＝**4 行**（立档 3·⑥死组申报不占行）。

## ① 项定位（三证）

- 旧：az/b/a/ 39 文件（226 验收勘误批 r③ 勘正：原记 33 系计数微漂·实盘 39＝14 ds＋25 非 ds）（cont.jsp/js 450 行＋12 弹窗族〔ac01_lb/ac07/grlb/gzjl/imp/jybj/para/query/query_xz/tcysda/frame_jtcy/gxz〕＋13 ds：ac01Store 五变体＋ac01_bpStore 三变体＋ac0d/ac0b/ac07Store 两变体＋cc0pStore）。菜单登记：00-总表 :122＋00b。
- 新：query.js azba 家族页签（:295-:321）＋00-总表 :122（本批判定列键级精化）。
- 双副本：az/b/a/ `diff -rq` **IDENTICAL 0 diff**（39 文件·勘误批 r③ 勘正＝14 ds＋25 非 ds）。

## ② 旧系统全链（probe214 实拍·写键全不点）

**connect 18 条全录零注释死**：4 onChange 校验（jsid_aac002 doCheckAac002 :5/jsid_aae00b doCheckAae00b :6/jsid_aae00c doCheckAae00c :7/jsid_aae008 doCheckAae008 :8）＋树选 root_1_2_1 onSelect doQueryAc01 :9＋tabObj selectChild tabControl :10＋**6 写键**（save1 onClick doSave :13＋add1 onClick doAdd :14＋jsid_del onClick doDelAc01 :15＋jsid_imp onClick doImport :16＋tab2add/tab3add/tab2del/tab3del :18-21）＋id_aae013 onClick doAae013 :22＋弹窗 confirm1 :310/close1 :311。**probe214 实拍**（work/probe214_live.json＋old_azba_face.png）：btns verbatim＝五写键「导入/删除/保存/记录事项/新增」全实拍＋5 FieldSet 标题＋**「220100000000」12 位预置实拍**（居住所在地区划·107 返工同款）＋**「2026-12-08」经办日期预填实拍**（getCurrentDBTime）＋「0」＝aae00r 模板行预填＋flds 151＋labels 18（含「取得职业资格日期/取得专技资格日期」）＋funcs 九函数全 function＋gridRows 0 表单页 safe＋pgerr 0。腿锚：doSave :131-141（REQ-azba_cont-ac01Store-Save＋「个人基本信息保存成功！」＋aac002/aac003 setDisabled(true)）；doQueryAc01 :99（树选 REQ-Query :102＝09册 :45 母锚 verbatim）；doDelAc01 :56-97（TC90 门＋confirm＋deleteRow＋REQ-e6b5df95 :71）；doAdd :111-127；doImport :160-176；doAae013 :178-193（ac07 弹窗＋「请先保存单位基本信息!」文案错挂）；tab 四键＋tabControl（ac0d/ac0b REQ-Query 复挂）；:211/:285 弹窗回调 REQ-Query 重查族。

## ③ 新侧全链（query.js azba 家族页签键级·probe214 实拍）

页签「员工档案变更(azba)」（:295 label verbatim＝09册 :45 行名「员工档案变更」恰合）＋kv :297 同族自述＋检索族（aac003 姓名/aac002 身份证 field select＋q 前缀＋查询键 azbaSearch :176-185）；编辑面（azba.row 载入第一行 :182 Object.assign＋aac003/aac002 disabled＋aae005/aac010/aac009 三可编辑 :303-:313）；azbaSave :186-193（REQ-azba_cont-ac01Store-Save {rows:[azba.row]}·无 confirm 防呆直存·tip :315 verbatim「AzbaService.changeJbxx(整行 update 通道)」）。**probe214 实拍**（new8080_query_azba_tab.png）：kv verbatim＋btns「查询」＋labels「检索」＋rows=0＋reqs 无 azba REQ（检索键不点＝形制如实记）＋pgerr 0。registry azba_cont 五码在册（Query=query/Save=changeJbxx/Save1=save/ac01_lbStore-Query/Save）＝主页面两码消费＋三码备用（Save1=save 系新增保存通道·新前端零消费如实记）。

## ④⑤ R212 判词复核段＋azba 判定锚（单列必备）

- **R212 判词「一致（104 波已验收面）」两腿亲读复核维持**：09册 :45 母锚＝REQ-azba_cont-ac01Store-Query/Save（azba_cont.js:102/:137）——新侧 azbaSearch :180 同 Query 码＋azbaSave :187 同 Save 码**同号直用两腿成立**＝104 波验收的通路面今日仍在网（registry 五码实查）＝判词「一致」落点（两码通路）维持·本批申报＝判词域＝两码通路·**承载面（11 键→3 编辑字段+检索）非判词域**＝收窄以真缺口如实立档（同 R007 判词域外分记口径）。
- 09册 :45 行内三锚亲读：页名「员工档案变更(azba 表单)」＝新页签 label verbatim ✓；「ac01Store→AC01」＝registry Query store 同 ✓；「REQ-azba_cont-ac01Store-Query/:–Save（azba_cont.js:102/:137）」＝两腿实文锚 ✓（cat -n 实钉 :102 setInteraction Query/:137 setInteraction Save）。
- **azba n=1 vs vols ["03","09"] 申报**：册09 腿＝R212（本册核销）；册03 腿＝盘点表 03 卷（R033-R035 变更终止族等）无 azba 对应 R 行＝登记面缺口候选如实申报勿虚配（worklist vols 系多卷登记·R 行只挂 09＝03 腿无核销锚·同 azbb 漏登族如实记）。

## ⑥ R 行核销

- **本册核销＝R212**（盘点表 :223 verbatim `| R212 | 查询面全图(09) | :45 | 一致（104 波已验收面） | 员工档案变更(azba 表单) | 结合部 | 批1 |`）——锚 :45＝09册 表行「—」员工档案变更(azba 表单)＝本域两码通路。判词「一致」亲读复核维持（④段两腿＋三锚）＋承载面收窄立档 3 本批新立（判词落点=两码通路·收窄系判词域外如实分记）＋**worklist 位 42 rns ["R212"] 维持**（归属判定=azba 真主·零勘正）。
- 00-总表 :122 R 列维持＋判定列键级精化（「已接（query.js:174(码注×45)）」→「部分接（两腿同号直用·R212 真主·承载面收窄：删除腿/导入+tab 族/新增+记录事项+四校验+字段族 ④P3×2＋④P4）」）。

## ⑦ 真缺口立档（③.9）

| ③.9 | 池 | 内容 | 锚 |
|---|---|---|---|
| ④P3（强） | 界面件池 | **删除腿整腿未迁**（doDelAc01 :56-97：TC90 checkIsHave 门「该人员已经签订了派遣协议，不能删除基本信息！」＋confirm「该操作不能回退」＋deleteRow＋REQ-e6b5df95 哈希码 LemisBusinessMgrPoJo.update 物理删〔interactions.json :10729〕＋删后 aae019/020/036/aae00r='0' 模板行预填＝**物理删铁律 8 候选族**·新侧不搬＝档案删除功能缺失面·registry 在册零消费·隔离月候选） | azba_cont.js :56-97 verbatim＋interactions.json :10729 |
| ④P3（强） | 界面件池 | **导入＋学历/职业资格 tab 族整域未迁**（doImport imp 弹窗「个人基本信息导入」＋tab2add jybj「教育背景」＋tab3add gzjl「工作经历」＋tab2del/tab3del deleteSelectedRows＋Save 码物理删族＋tabControl ac0d/ac0b 双 store 复挂＋12 弹窗族〔registry 5 弹窗码在册零消费〕＋:211/:285 弹窗回调 Query 重查族） | azba_cont.js :160-176/:336-430 verbatim＋registry azba_dialog 五码 |
| ④P4 | 界面件池（弱） | **新增腿/记录事项/四校验/字段族收窄并案**（doAdd isModified confirm＋resetForm 纯前端＋doAae013 ac07 弹窗〔「请先保存单位基本信息!」文案错挂旧缺陷面如实记不搬〕＋onChange 四 regex 校验〔身份证/查重/手机「手机号码不符合规则！」/邮编「邮编不符合规则！」〕＋141 renderType 5 FieldSet vs 新 3 编辑字段＋Save1=save 通路零消费） | azba_cont.js :111-127/:144-158/:178-193＋probe214 labels |
| ⑤1 | —（不立档） | 进页无自动查询 safe＋disabled 形变＋12 位预置＋经办日期预填＋n=1 vols 03/09 册03 腿无 R 行登记面缺口候选申报＋azbaSave 无 confirm 防呆（旧 doSave 无 confirm·azbb 有＝两页防呆形状差如实记） | — |

## ⑧ ⑥死组申报（不占行）

azba_cont.js connect 18 条全活（**零注释死**＝大页全活如实记）；debugger 残迹域如实记；弹窗族 jsp 内死键未逐页考（12 弹窗整域未迁立档在先·弹窗内死件不另计）。

## ⑨ probe214 运行时一证（只读·写键全不点）

verdict=true·证据 work/probe214_live.json＋old_azba_face.png＋new8080_query_azba_tab.png：旧 azba（8091 az/b/a/azba_cont.jsp·JSESSIONID cookie 注入）：五写键 btns verbatim 实拍＋5 FieldSet＋220100000000 预置＋2026-12-08 经办预填＋aae00r='0' 模板＋flds 151＋labels 18＋funcs 九函数全 function＋gridRows 0＋pgerr 0（**写键 save1/add1/jsid_del/jsid_imp/id_aae013/tab2add/tab3add/tab2del/tab3del/confirm1 全不点红线**·保存腿 azbaSave 系写面同不点）。新 8080 ?tab=query＋tab-azba 点击页签法（213d 课）：kv verbatim＋查询键＋rows=0＋reqs 无 azba REQ＋pgerr 0。PG 侧不涉（ac01 表数未采——本册立档系前端承载面·两码通路 probe213d 同族已证）。

## ⑩ 错配专条＋三层存活性

azba 卷 grep `azbb` **零命中**＋azbb 卷 grep `azba` **零命中**（双向互锁）；az 两卷 grep `tdab\|tdac\|tdaa\|tdca` **零命中**＋grep `azaa\|azab\|azad` **零命中**（三组全过·grep_exit=1 真值实查）。三层：键层＝probe214 旧 11 键实拍（五写键+confirm1/close1+树选+四校验族）＋新家族页签键族实拍；connect 层＝18 条全活零注释死；REQ registry 层＝azba_cont 五码＋弹窗五码 registry 在册实查（/interaction/registry count=685）＋Query/Save 两码新侧同号直用实文亲读（query.js :180/:187）＋三码（Save1/ac01_lb 两支）零消费如实记。
