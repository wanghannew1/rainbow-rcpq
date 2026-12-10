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

## ⑪ 实施备案（345 批·波 A「az 档案域批」P3-1＋P3-2 两行摘池·回执 346）

- **定谳**：单 345 波 A 两行兑现＝P3-1 删除腿整腿＋P3-2 导入+学历/职业资格 tab 族整域→摘池＝已实施候验（04-gap §二 P3×2 cell＋池④ 47→44·强 10→7·回执 346）；余 P4 弱维持 (a) pending。
- **P3-1 删除腿**：REQ-e6b5df95 网关特征路由（endsWith ac01Service deleted 行拦截）→AzCases.deleteAc01Logical＝UPDATE ac01 SET bae_void='1' 逻辑删（铁律8 列改造随批＝337 tb90/tb91/tb92 先例形·DDL=scripts/ddcp345/345_ddl_ac01_bae_void.sql 仅 rainbow_rcpq·PG11+ 快速默认既有行零重写）；等价面三断＝EQ1 查询不见（face bae_void='0' 固定过滤）＋EQ2 物理 COUNT 不减＋EQ3 值域 '1'；旧门/confirm 文案 verbatim（「该人员已经签订了派遣协议，不能删除基本信息！」TC90 checkIsHave 门＋「该操作不能回退，确定删除该人员信息？」）；**净发现＝网关拦截 deleted 计数如实修复**（probe345 run1 W1n 不存在键负腿 deleted=1 虚报实锚→ndel=deleteAc01Logical 返回 UPDATE 实际命中行·InteractionGatewayController :660-680）。
- **P3-2 导入+tab 族整域**：三页签建面激活（旧 page_init :33-34 removeChild tab2/tab3＝旧运行态 tab 族不可达死支实锚→新侧建面激活＝有意差异申报候追认）＋jybj「教育背景」/gzjl「工作简历」双弹窗（500×800·字段族 jsp desc verbatim 亲读实录【jybj/gzjl descs】段·铁律10）保存链＝REQ-azba_dialog_jybj_save/ac0dStore＋REQ-azba_dialog_gzjl_save/ac0bStore＋「保存成功！」verbatim（旧 save1ButtonEvent【10/11】showMsg 后不关弹窗＝忠实不关）＋tab2del/tab3del deleteSelectedRows＋tabControl ac0d/ac0b 双 store 复挂；**净发现④＝ac0d/ac0b 发号器未抬段**（首开插入通路实弹 seq 发号=1 同步键域 258 内撞键风险·seq_ac0d_aac0d0/seq_ac0b_aac0b0 抬 1e7 段＝scripts/db/seq_offset.sql 345 段·不回落教义形 305 勘A）；导入弹窗壳候查挂账勿径跳（单 345·imp 通路候查）。
- **EP el-tabs 门净发现（新取材课·全仓同族已排查唯 azba/azad 两处）**：tab-change handler 内同步重置 v-model 在本 EP 版本不生效（"2"→"1" 双赋值同 flush＝内部 watcher 零净变更不触发→currentName 失同步不回退·最小 repro work/ddcp345/repro/t.html）→门改 EP 原生 :before-leave（return false＝切换根本不发生＝旧 tabControl selectChild 强回同末态·azbaGate 静默零提示＝旧 verbatim）＋@tab-change 只做数据装载（azbaTab/azbaLoad0/azbaLoadB 分离·query.js）；323 课 setup return 暴露恒行兑现（azbaGate 进 return）。
- **旧源锚**（铁律10 实文亲读）：doDelAc01 azba_cont.js :56-97＋page_init :33-34＋save1ButtonEvent【10/11】＋jybj/gzjl 弹窗 jsp desc 族＝work/ddcp345/345_kanA_waveA.log（343 批 343_kanA_strong10.log 十段基线沿用）；新仓注释对旧行为转述只作线索不作依据。
- **T2 双层实弹**：probe345 16/16（run3/run4 对 app43·带 900034500-4699 与 ui345/531-599 三带互斥·S0 带定界重入自清＋夹具 9e8 显式键零序列消耗＋SEQS 五件 snap＋AU0 基线+段内 delta 形＝321 课）＋ui345 13/13（run6·playwright 真点击＝U1 静默门 before-leave 强回＋U3 TC90 门拦 toast＋U5 jybj 弹窗保存链 poll＋U6 删除 EQ1 UI 级＋U7/U8 azad 面＋U12 零 pageerror·CAP hook=Request 本体 r.method＋POST store 在 r.post_data JSON 非 URL＝run3/4/5 取材课）；三重放 probe337 15/15＋probe335 20/20＋probe341 26/26 全绿。
- **六绿谱系＋运行态三证**：seq_lineage345.sh 十二序列五 snap 包四 gate 全绿（frame 只进不退 PASS 零负·seq_ac0d_aac0d0/seq_ac0b_aac0b0 新入册段级自录互恰）；三证＝app43 PID 1173755＋jar mtime 21:16＋Started 2026-12-10T21:16:17.319（work/ddcp345/345_runtime_three_proofs.log·重建史 app41→app42(W1n 修复)→app43(tab 门修复)＝LaunchedURLClassLoader 恒行）。
- **自产物注类**（329 规范）：probe345/ui345/seq_lineage345/345_t5_apply/345_v3_checks/345_final_count_check 六脚本＝类 2 落 scripts/ddcp345；work/ddcp345 盘档＝类 1 gitignore。
- **恒行**：本批自产物=probe/ui 测试夹具行（9e8 显式键域零序列消耗·S0 带定界重入自清＋S9 终清＋SWEEP 全零盘档·用毕即清·三带互斥）＋audit 行留痕不清场（probe 段 +6·ui 段 +2 如实累计·aae011=␀ 如实=UI body 无 aae011）＋零真域写面（写面全经前端同款 /interaction+/proc 通道+ui 真点击）＋DDL 面=仅 rainbow_rcpq ac01 bae_void 加列（RCPQ_TEST/旧库零 DDL=边界铁线）＋rainbowpq 仓零写＋零部署树写＋凭据零字面量（PGPASSWORD env 不入 git）。
- **复测指引**：`python3 scripts/ddcp345/probe345.py`（16/16 权威档 work/ddcp345/345_probe_run4.log）；`python3 scripts/ddcp345/ui345.py`（13/13·345_ui_run6.log）；三重放 `scripts/ddcp337/probe337.py`＋`scripts/ddcp335/probe335.py`＋`scripts/ddcp341/probe341.py`；`bash scripts/ddcp345/seq_lineage345.sh`；`python3 scripts/ddcp345/345_v3_checks.py`＋`345_final_count_check.py`。

## 单357 翻案备案〔2026-12-12 用户终裁·回执 20261213-358〕

- **翻案裁定**：单 357＝azba tab 族运行态门关形翻案批——346 裁③『tab2add/tab3add 建面激活』**翻案**改裁**门关形**（用户终裁「做实测对比就是为了重写不跑偏……**复刻锚＝旧系统运行态行为·没有特殊情况**」＝回执 346 所裁『建面激活』系有意差异申报候追认件·经旧侧死证双证+运行态实拍翻案）。
- **死证双证（勿再证）**：①旧源 azba_cont.js page_init **:30-31** 无条件 `unieap.byId("tabObj").removeChild(unieap.byId("tab2"/"tab3"))`（grep -n 实锚·**346 所书 :33-34 系行号微漂·勘C 教义 grep -n 实测为准**·三副本 md5=748dbc69 亲验）②用户实测旧页「页面能开·学历/工作经历两 tab 打不开」＋消费面弹窗无第二通路＝死支不可达。
- **门关形落地**：query.js azba 面 tab2/tab3 两 el-tab-pane 默认不渲染（`azba.tabsOn=false` 休眠 flag＋`v-if` 条件渲染·复活＝改 true 一处）；**零删除铁律**＝AZBA_D0_COLS/AZBA_B0_COLS/AZBA_DLG_JYBJ/AZBA_DLG_GZJL/AZBA_CODE_CATS/azbaDlgOpen/azbaTabDel/azbaGate 等全保留源码＝旧侧镜像（旧 tab2addButtonEvent 等亦在而不可达同形）；azbaGate/before-leave 单页签形永不触发＝自核预期。
- **数据面通道活维持**（UI 入口死≠数据面死＝351 M23 判死形同构）：REQ-azba_dialog_jybj_save/gzjl_save/ac0dStore/ac0bStore 通道 registry 在册＝probe345 W2/W3/W4 API 层实弹维持。
- **azad 对照实拍**（旧 8091 replay·work/ddcp357/357_legacy_page_probe.log 7/7 ALL PASS）：azad page_init 无 removeChild（grep 零命中 :14-20）→旧侧运行态**三 tab 全活**（.dijitTab＝结果列表/变更历史/联系人列表全 visible）＋未选中点「变更历史」→alert「请先选择一条基本信息！」verbatim 触发＋tab2 仍 dijitHidden（门拦未切换）＝tabButtonEvent :71-80 运行态活证＝新侧 ui345 U7 断言同款＝azad 与旧一致维持。azaa 实拍＝E4 死面全链实锚（树节点 DOM=0＋保存键 DOM 计数=1 而点击零响应＋pageerror=`userTrees.getDataStore is not a function`＝getRootTree 200 空 body→init_tree throw→dojo.connect 未挂）。
- **探针修订**：probe345 零修订定谳（全部断言系 API 数据面零 UI pane 断言＝门关不触及）；ui345 四断言修订门关形（U1 tabs-gate-closed 计数=1/U4 tab2-closed/U5 jybj-entry-closed/S9-seq-audit ac0d==0·audit==1）＋修订前 diff 留痕 work/ddcp357/ui345_357.diff（151 行）；修订后全绿＋probe347 哨兵 21/21。
- **ac0d/ac0b 铁律8 候选休眠注**：tab2del/tab3del 物理删族的 ac0d/ac0b 列改造候选——**面已门关·候选休眠**（UI 入口不可达＝写腿零触发面·数据面通道在册维持；候选复活随 tabsOn 翻活一并复裁）。
- **四数不动**（判例形预书·零池动）：本单纯 UI＋文档批＝账面 (a)158/pending 51/已实施 107/池④ 39 强 2 恒（356 落地现值基）。
