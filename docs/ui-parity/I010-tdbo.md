# I010-tdbo 劳动合同终止查询（B1 位 62·第 63 份·245 批·B1 末批之一）

**判定＝部分接（①1④2⑤1＝4 行档·立档 2）**·R205 判词纯一致＝查询腿维持·判词域亲读两半各自分记（半①查询腿一致／半②结合部键面·写面甄别——判词行本体不动）·registry 实码变体页＝**恒行 2 收编后首例**（grep 'REQ-tdbo'＝0·实码 REQ-e5dfd051 计 1 卡）·查询面族载体 GRIDS 恒行不适用照 I014 口径如实分记·④P4-2 导出腿预查落空＝toolbar 无 export 属性已实证不立档如实记·发现 10 波及甄别段＝死引用三键（在案两＋新甄别一·候裁勿径改）·title 第十例候选四证段候裁勿径改。〔313 批回执 314：④P3-1 行双击员工详细信息弹窗腿已实施摘池〕〔**314 验收裁① 挂账注记（回执 315 随动·勿删史）：bo 详情弹窗照片通路＝认留·⚠ 挂账**——boDet 弹窗（query.js :764 承载形变 A55 族）照片文件域未搬＝文件上传/回显通路二阶段补搬候批（非缺陷不占池行·不设返工轮·旧 tdbb_dialog_detail.jsp 照片文件域亲读候补搬时回源）·裁处原文见回执 314〕

母锚：盘点表 :216 verbatim `| R205 | 查询面全图(09) | :34 | 一致 | 劳动合同终止查询(bo) | 结合部 | 批1 |`；09册 :34 行 verbatim `| 13 | 劳动合同终止查询(bo) | td/b/o/tdbo | 劳动合同终止员工查询（基础版v1.0.md:489） | v_tc90_zzStore→V_TC90_ZZ（v_tc90_zzStore.ds.js:17） | REQ-e5dfd051…（tdbo_cont.js:276） | pin v_tc90_zzStore/V_TC90_ZZ（无 pin 实弹=v_tc90Store/V_TC90 52944 行） | 一致 |`——grep -n 实钉 verbatim 恰合**零行漂**。

## ① 双腿证据链（旧源实文出处全附·铁律 10）

td/b/o 9 文件卷亲读（cont js 357 行＋cont jsp 169 行＋tdbo_dialog_mod js 41 行＋jsp 68 行＋userStore.ds 42 行＋v_tc90Store.ds 1306 行＋v_tc90Store_1.ds 1281 行＋v_tc90_zzStore.ds 1312 行＋v_tc90_zzStore_1.ds 1330 行）〔单载「10 文件」系笔误·枚举亦 9 项·如实记勿强改〕：

- **查询腿**：doQuery :272-:280〔**:273 getDS("v_tc90_zzStore_1").setCondition(v_tc90_zzStore_1.createCondition("jsid_form","atc90i is not null"))**＝夹具表单＋固定条件 atc90i is not null（终止日期非空＝终止合同域语义）＋:274 useTableAlias(false)＋:275 setOrder("atc90i desc")＋**:276 setInteraction("REQ-e5dfd051a90e4de8ac84804906cc3d59")＝全卷唯一 setInteraction**＋:277-:279 query 回调 grid 绑定〕·doReset :265-:270（form.reset＋id_atb90r.setValue("3") 预置）。**无 zzz011 经办人过滤**（doQuery 全卷无 leader 分支·vs tdbc/tdbt ②P4 形制异如实分记——两侧同款无过滤非缺口）。
- **进页形制**：page_init :2-:24 十 connect 无 doQuery 直调＝**safe 进页不自动查**（probe245 action_reqs 空铁证）——connect 全单：jsid_query/jsid_reset/jsid_print/jsid_history/btn_print/btn_print2＋setGridRowClickSelect(jsid_grid)＋id_hj_out/id_da_out＋jsid_grid ViewManager onRowDblClick→openDialog（:19-:23 acc041 数据过滤注释死）。
- **registry**：grep 'REQ-tdbo'＝**0**（哈希码形制页·恒行 2 收编后首例照 tdbt 先例勿误判无卡）·实码 `REQ-e5dfd051a90e4de8ac84804906cc3d59` 计 **1 卡**（interactions.json grep -o 'REQ-e5dfd051'＝1·type Q method query store v_tc90_zzStore）＝page 同前缀（实码）码数恰合。
- 新载体＝query.js :40-41 bo 项 verbatim：label「劳动合同终止查询」/page「员工信息查询 tdbo_cont」/note「V_TC90_ZZ 终止合同宽视图(旧 tdbo 主网格同款; 原 V_TC90 路由=全量合同含待审, 候选序错位已修)」/sort aae036/q `REQ-e5dfd051a90e4de8ac84804906cc3d59`/store v_tc90_zzStore——**查询面族载体·approval.js GRIDS 恒行不适用照 I014 口径如实分记**·152 pin 在册（09册 :34「pin v_tc90_zzStore/V_TC90_ZZ」）。

## ② R205 判词域亲读段（两半各自分记）

- **半①「一致」＝查询腿**：:276 实码 ↔ 新 q 同号直用（query.js :41）＋152 pin V_TC90_ZZ 路由恰合（api_tdbo table=V_TC90_ZZ 实弹）＋probe245 target_reqs verbatim 命中＝判词恰合维持·判词行本体不动（rns["R205"] 不动·盘点表 :216 不动）。
- **半②结合部键面·写面甄别（判词域外如实记·照 I015 两半形制）**：键面八键中查询/重置/行双击三键通路见①④·打印族三键④P3 申报·死引用三键⑥段申报·dialog_mod 死卷③段甄别——查询面以外结合部不沿「一致」判词顺延·逐键考据见下。

## ③ registry 实码甄别段＋第二码形态（00-总表 :64 载体注「码注×2」甄别）

- cont 全卷 setInteraction 清点＝**恰 1**（:276·grep -c setInteraction＝1）——无第二 REQ 码。
- 第二码候选甄别：tdbo_dialog_mod.js doConfirm :10-:30 `doAjax("tdbo_tdboAjax", dc)`〔atc900/atc90dOld/atc90d 三参·「保存成功」〕＝**Ajax 直调通道非 setInteraction 非 REQ 码**·且 dialog_mod 调用点＝cont :330-:357 注释死卷（旧版 openDialog atb90r=='5' 门「合同实际终止日期维护」）→ **第二码＝无**·00-总表 :64「码注×2」系载体注计数非 registry 卡数·registry 实码 1 卡对账平（恒行 2 变体口径：哈希码形制页按页实码取）。
- dialog_mod.jsp 68 行亲读：form binding userStore〔**rowSetName=""（空）**·userStore.ds.js 42 行〕＋atc90d_old 原合同终止日期（readonly）＋atc90d_new 现合同终止日期＋保存/关闭两键——整卷系死卷（文件在·调用注释死·registry 无 dialog 卡恰合）。

## ④ 真缺口立档 2

- **④P3-1 行双击员工详细信息弹窗腿（强）→**已实施候验**（313 批摘池·回执 314·清册 ④P3-1 行随动）**：jsid_grid onRowDblClick→openDialog :27-:41→`/pages/td/b/b/tdbb_dialog_detail.jsp`「员工详细信息」（dialogData atc900/atb930/aac001 三参·文件实存 td/b/b/ 卷考）＝旧端活通路（键面第 8 键）·新查询面族网格无行双击详情弹窗＝行为收窄·弹窗域 I016/I017/I018 口径立档（池④强）。
- **④P3-2 打印族三键（弱）**：doPrint :143-:189〔atc909 '01'/'02' 门 :146-:148＋:182「合同终止尚未审核通过，不能进行打印！」＋reportId=89d166e1-dca9-4b70-b56d-72079aa1d1d5〕/doPrint1 :284-:308〔aac009 农村户籍门 :286「非农村户籍无法打印！」＋atc90l 失业金门「不享受失业金无法打印！」＋reportId=2ce3db7c-77ba-4208-abec-08a3c4d37bc3〕/doPrintSY :310-:321〔无门·reportId=9e445be4-bc87-499c-9462-e4d09541f874〕——三键走旧报表引擎 `/Report-ResultAction.do`·旧端活键（probe245 visible 六键全''实拍）·新侧无打印通路（报表域 12 册另行评估·I020 导出腿「报盘 POI 域另行评估」同款口径立档弱）·旧版 doPrint :190-:242 全注释死如实记。
- **④P4-2 导出腿预查落空如实记（不立档）**：cont.jsp grid :122 无 export 属性＋toolbar :152-:161 六键 verbatim〔打印解除证明书(jsid_print)/历史合同查询(jsid_history)/打印生活补助表(btn_print)/打印失业登记证明书(btn_print2)/转出户口(id_hj_out)/转出档案(id_da_out)〕**无 export**＋probe245 旧截图六文本键无下载图标实拍＝单载预期「至少 ④P4-2」经亲查证伪·照实不立档（tdbc export="1" 立档对照见 I005 册）。
- **②P4 不成立如实分记**：doQuery 无 zzz011 leader 过滤（①段已记）·新侧同款无过滤＝两侧一致非缺口·勿按 tdbc/tdbt 族口径顺延。

## ⑤ 五形制

1. 进页形制：safe 两侧同款（旧十 connect 无自动查＋probe245 action_reqs 空 vs 新 lazy-load·I041 口径）。
2. 承载形变：整页 Grid（jsp :122 binding v_tc90_zzStore orderType:'client'）→查询面族动态列表（默认 12 列/161 池可勾选·字段(12/161) 面板）。
3. 条件族形制形变：form 十字段两组区间〔aab004/atb931 like·aab00e/atc90k codelist·aac002/aac003 like·atc90i＋atc90i_1 至·bae036＋bae036_1 至〕→等值单条件＋高级条件（语义收窄·I046 条件形制先例）。
4. 列头字段名直用（ths 中文＋字段名双行·中文化候选候二阶段）。
5. 行序形变：旧 setOrder atc90i desc（:275·终止日期倒序）→新 sort=aae036 desc（query.js TABS·经办日期倒序·I014 同款异序如实记）。

## ⑥ 死组申报不占行＋发现 10 波及甄别段（候裁勿径改）

- **死引用三键（发现 10 波及·运行时点键即死）**：①doDaOut :83→`td/f/a/tdfa_dialog_reduce.jsp`〔09册 :264/:310 在案·td/f 段物理不存在三树一致〕②doHjOut :129→`td/f/b/tdfb_dialog_reduce.jsp`〔同上〕③**doHistory :250→`td/b/m/tdbm_dialog_ht.jsp`＝本册新甄别**〔td/b 段子目录 a,b,c,d,e,f,l,o,p,q,r,s,t 无 m·webapp 全树 tdbm_dialog_ht.jsp 零命中·唯 tdbm_export.xls 模板＋tdbm_return.rdx 报表两件非 jsp·09册 发现 10 未列本键·派遣前台.md :162-:163 菜单文档登记「按键[历史合同查看]→/pages/td/b/m/tdbm_dialog_ht.jsp」在册〕——三键归属申报候裁勿径改裁（旧端已死通路非新侧收窄·不入 ④立档·照 09册 :310「死配置可裁清单」口径并入候选）·**键面八键中三键系死键如实记**。
- 注释死块三：:19-:23（acc041 数据过滤注释）＋:190-:242（旧版 doPrint）＋:330-:357（旧版 openDialog→dialog_mod 死卷入口）。
- 死卷 2 文件：tdbo_dialog_mod.jsp/js（③段甄别·registry 无卡恰合）。
- 死加载 ds：v_tc90Store.ds/v_tc90Store_1.ds〔V_TC90 对·cont.jsp :18-:19 加载·cont js 零消费＝死加载〕＋userStore.ds〔rowSetName 空·仅死卷 jsp 加载〕——活 ds＝v_tc90_zzStore（grid binding）＋v_tc90_zzStore_1（createCondition 夹具）·五 ds filter 全空无静态过滤。

## ⑦ probe245 四段＋API 直击

- verdict=true·写键红线全不点·pgerr 全 0。
- **旧 tdbo（8091）**：两板「查询条件/结果列表」（无页面级板名·截图实拍）＋条件区十字段两组「至」区间 verbatim 实拍〔单位名称/结算单元名称/组别/公民身份号码/姓名/合同终止原因/合同终止日期/至/终止解除经办日期/至〕＋八键 verbatim 在网〔查询/重置/打印解除证明书/历史合同查询/打印生活补助表/打印失业登记证明书/转出户口/转出档案〕＋btn_visible 八键全''＋**「本页共0条记录 共0条记录」safe 铁证**（action_reqs 空）＋funcs 十函数全 function＋tdbc 五函数 undefined 互锁＋无下载图标＋pgerr 0。
- **新 tab-bo**：tabhit/rendered 双 true＋target_reqs verbatim `/interaction/REQ-e5dfd051a90e4de8ac84804906cc3d59?page=1&pageSize=10&sort=aae036&order=desc&store=v_tc90_zzStore`＋页签「劳动合同终止查询」高亮＋note verbatim 在网（V_TC90_ZZ/候选序错位已修/label 三 boolean 全 true）＋字段(12/161) 面板＋10 行实数据＋pgerr 0。
- **API 直击**：routedTo LemisBusinessMgrPoJo.query/store v_tc90_zzStore/**table V_TC90_ZZ**/cols_n 161/**total 117**——恰合 PG v_tc90_zz=117 零漂·09册 :34 pin 口径兑现（无 pin 实弹系 v_tc90Store/V_TC90 52,944 行历史考据·152 pin 后实弹 V_TC90_ZZ）。
- 探针课恒行（panes 选择器零命中以 jsp :27/:121 两板亲读＋截图为准·GRIDS/查询面首签课＝目标 REQ 命中 e5dfd051 在网）。

## ⑧ 错配卷＋双副本（宣称文件投递时点实存·244 验收 12 新课兑现）

- 错配四卷实存 work/（grep_exit 真值经文件重定向）：mg_245_o_fam.txt〔tdbo 卷内姊妹串仅 2 条＝tdbo_cont.js :32 tdbb_dialog_detail（①段活引用）＋:250 tdbm_dialog_ht（⑥段死引用）·系功能引用非内容污染·tdbc 串零〕＋mg_245_o_oob.txt〔word-boundary tdbo 集外零·td/b/o 9 文件归属单一〕＋mg_245_c_fam.txt〔tdbc 卷内姊妹串仅 1 条＝:191 tdbb_dialog_detail 活引用·tdbo/tdbm 串零〕＋mg_245_c_oob.txt〔集外零·td/b/c 29 文件归属单一〕。
- 双副本两对并存非互斥（228 形制＋8091 部署面·244 验收 5 口径）：src/main/webapp/pages↔work(rcpq_backup_20261126_pre_fresh)/lemis/pages＋src/main/webapp/pages↔tomcat-rcpq-replay-8091/webapps/rcpq/pages——td/b/o 9=9=9 两对 diff -rq 全 IDENTICAL·td/b/c 29=29=29 两对全 IDENTICAL（三树一致·09册 :264 口径兑现）。

## ⑨ title 第十例四证段（候裁勿径改·rns["R205"] 不动·worklist 位62 title 不动）

登记名「劳动合同终止员工查询」＝基础版v1.0.md :489 菜单文档名（亲读 verbatim `## 人才派遣管理 › 员工管理 › 劳动合同终止员工查询`·00-总表 :64 页名/worklist 位62 title 同源）vs 09册 :34 行名/盘点表 :216 行名「劳动合同终止查询(bo)」vs 新 label「劳动合同终止查询」（query.js :40）·**旧 jsp 无页面级板名**（cont.jsp 两板 TitlePane「查询条件」:27/「结果列表」:121 亲读＋probe245 截图两板实拍）＝tdgg/tdgb 第三形格局（纯菜单文档名）。差异点＝登记名多「员工」字样带尾嫌疑·新 label 取无尾形＝09册行名 verbatim。归形＝第三形候选（登记名系纯菜单文档名·页面无板名可承载·非 tdga 第四形——tdbo 登记名与板名非双带尾而系无板名）·**第十例候裁勿径改**（四证：①基础版v1.0.md :489 登记名②jsp 两板亲读无板名③新 label 无尾④probe245 截图页签高亮+两板实拍）。

## ⑩ PG 实测

v_tc90_zz=**117**（恰合 API total 零漂）·v_tc90_tc90list=53,014／v_tc90=53,014（09册 快照 52,944→＋70 同步漂·只数不判漂 231 批恒行）·tc92=10,496（03册 :24 快照 10,428→＋68 同漂·如实记）。

## ⑪ 业务逻辑对照表

| 行为 | 旧行为＋旧源出处 | 新行为＋新源出处 | 判定 |
|---|---|---|---|
| 进页 | safe 十 connect 无自动查（tdbo_cont.js :2-:24＋probe245 action_reqs 空） | lazy-load 点击页签即查（query.js TABS） | 形变如实记（⑤1-1） |
| 查询 | :273 夹具 createCondition＋固定条件 atc90i is not null＋:275 setOrder atc90i desc＋:276 实码 REQ（tdbo_cont.js :272-:280） | tab 直挂同号 REQ＋store pin V_TC90_ZZ＋sort aae036（query.js :40-41） | 查询腿一致（R205 判词恰合）·行序异如实记（⑤1-5） |
| 查询条件 | form 十字段两组区间（jsp :28-:114 亲读＋截图实拍） | 等值单条件＋高级条件＋动态列面板 | 形变如实记（⑤1-3） |
| 行双击 | openDialog :27-:41→tdbb_dialog_detail.jsp 员工详细信息（文件实存） | 无行双击详情 | **④P3-1 立档（强）** |
| 打印三键 | doPrint/doPrint1/doPrintSY 三门＋三 reportId→旧报表引擎 /Report-ResultAction.do（:143-:321） | 无打印通路（报表域另行评估） | **④P3-2 立档（弱）** |
| 转出户口/档案·历史合同 | doHjOut/doDaOut→td/f 段（不存在）＋doHistory→td/b/m（不存在）＝运行时死键（:129/:83/:250） | 无此三键 | 死引用甄别·⑥段候裁勿径改（旧端已死非新侧收窄） |
| 导出 | toolbar 六键无 export 属性（jsp :152-:161＋截图无下载图标） | 无导出通道 | 两侧同缺·预查落空如实记不立档 |
| dialog_mod 死卷 | 注释死 openDialog :330-:357→doAjax tdbo_tdboAjax（非 REQ） | 无对应 | 死卷·③段甄别·registry 无卡恰合 |

## ⑫ 联动预告＋候裁汇总

本册立档 2（④P3-1 强＋④P3-2 弱＝池④强 1 弱 1）→清册联动 work/link_245.py（立档波＋title 第九例径改波＋§一.3 定谳化波·与 I005 册合并波）。候裁汇总：①发现 10 波及死引用三键归属（在案两＋新甄别 doHistory→td/b/m 一·候裁勿径改裁）②title 第十例（第三形候选）③REQ-tdbo 实码 1 卡恒行 2 变体口径首例（已成文随回执）·approval.js note :26 不涉本册维持不动。
