# I016-tdgb 社保参数——B1 第 60 份全键级（241 批·2026-12-08）

> worklist 位 59 `{"in":"I016","code":"tdgb","n":1,"title":"社保参数维护","risk":"结合部","vols":["10"],"rns":["R218"]}`
> **判定＝部分接（①1④2⑤1＝4 行档·立档 3）**·R218 判词行本体分域注型「一致（查询腿）＋发现 3（保存码错位）」**两半各自亲读**（照 R220 形制·与 R219 纯一致/R206 暗注/R207 明注异形如实分记）·新侧＝approval.js GRIDS 族 tdgb 页签（:25-:28 配置驱动＋saveG :111-:122 消费）〔313 批回执 314：④P3-1 弹窗域整域已实施摘池〕
> **发现 3 半②＝既有裁决引判不另立档**（10册 §3.2 :196-:211「通道码语义错位;更新语义可达、表同、方法同」·tdgb 系其本体案例：cont-Save 码旧端纯删除通道码）
> **title 出入第八例申报候裁勿径改**（§⑨ 四证段·tdgg 同款第三形·rns ["R218"] 不动·worklist title 不动）

## ① 判定证据链（查询腿已接面＋发现 3 半②本体）

- **旧查询腿**：tdgb_cont.js 150 行全卷亲读（grep -n 实钉）——page_init :19-:35〔:22-:24 三键 connect（btn_add→doAdd/btn_mod→doMod/btn_del→doDel）＋:29 connect btn_query→doQuery＋:30 connect btn_reset→doReset·**无 doQuery 直调＝进页 safe**（probe222 旧 action_reqs 空＋截图「本页共0条记录」双铁证）·**三键全可见无 display:none**（与 tdgc 三键隐藏异形·probe222 btn_visible `btn_add:''/btn_mod:''/btn_del:''/btn_save:absent/jsid_save:absent`＝**无保存键运行时实锤**·保存走弹窗）〕；**doQuery :51-:57**〔:52 `getDS("aa94Store").setCondition(getDS("aa94Store_1").createCondition("id_form"))`＝夹具表单条件装配＋**:53 `setInteraction("REQ-tdgb_cont-aa94Store-Q")`**〕（母锚 10册 :32「tdgb_cont.js:53（doQuery）/:135（**doDel** 删除通道）」verbatim 恰合零行漂）；**doDel :126-:151**〔:130 MessageBox.confirm「请确认是否删除此条数据。」＋:134 `deleteSelectedRows()`＋**:135 `getDS("aa94Store").setInteraction("REQ-tdgb_cont-aa94Store-Save")`＝Save 码·旧端纯删除通道**〕——**cont 层零 doSave 函数**（grep `setOrder\|doSave` exit=1 实锤·doQuery 亦无 setOrder＝自然序）＝**发现 3 半②本体实锤**：Save 码在旧端仅删除通道独用·新侧挂 g.save 作保存通道（§②）。
- **旧弹窗腿（第三码域·唯一编辑入口）**：doAdd :69-…〔:70 DialogUtil.showDialog〕＋doMod :94-…〔:99 DialogUtil.showDialog〕＋tdgb_dialog_addmodify.js 150 行全卷亲读——:19 flag 取参＋page_init :20-:38〔:26 connect id_aaa941 onBlur→xmChange＋:29-:38 **flag=="M" 修改支**：**:31 `setInteraction("REQ-tdgb_dialog_addmodify-aa94Store-Q")`** 回显查询＋:34 xmChange〕；doAdd :40-:56〔:51「数据有修改，请确认是否继续?」＝弹窗内继续新增确认〕；resetForm :57-:68〔:60 addRow 预填〕；**xmChange :69-:96 联动门**〔:70 id_aaa941 getValue＋aaa941=='11' 切换两组字段（比例组/大病组）〕；**doSave :108-:137**〔:109 isModifiedAndValidate([form_1])＋:111 取 aaa941＋:119/:124 **双 HQL 交叉区间检测**（aaa941+aaa100+aaa946 区间）＋:128 checkIsHave(hql)＋**:129 showMsg「【…】的【…】缴费比例设置时间有交叉，不能重复！」（getAa10("AAA941",…) 码表翻译文案）**＋**:132 `setInteraction("REQ-tdgb_dialog_addmodify-aa94Store-Save")`**＋:133 save〕；doClose :149。
- **ds 三证**：aa94Store.ds.js（td/g/b 副本）:7 `"filter": []`＋:17 rowSetName `com.neusoft.lemis.apps.entities.baseDB.A.AA94`（**全层无静态过滤**·三副本同实体·§③）。
- **新腿已接（GRIDS 配置驱动）**：approval.js :25-:28 tdgb 项亲读——`label: "社保参数"`＋`page: "td/g/b tdgb_cont"`＋`area: "查询列表"`＋note :26「AA94 比例/大病额/有效期; 新增修改=开夹具表单(旧端映射 Q), 删除键无独立后端 tip」＋g 配置 `{t: "AA94 社保参数", store: "aa94Store", q: "REQ-tdgb_cont-aa94Store-Q", save: "REQ-tdgb_cont-aa94Store-Save", pk: "aaa940", cols: [aaa941,aaa100,aaa942,aaa943,aaa944,aaa945,aaa946,aaa947]}`——**q 同号直用恰合**（REQ-tdgb_cont-aa94Store-Q↔旧 :53）；**save 挂 cont-Save 码（旧纯删除通道码 :135）改作保存通道＝发现 3 半②**（§②引判）；**cols 八列**＝aaa941/aaa100/aaa942/aaa943/aaa944/aaa945/aaa946/aaa947（旧 grid_1 十一列 jsp :104-:116 renderType 序 aaa941/aaa101/aaa942/aaa943/aaa946/aaa947/aaa944/aaa945/aae019/aae020/aae036＝**交集 7**·旧缺席 aaa101 参保属地/aae019 经办人/aae020 经办机构/aae036 经办日期四列·新加 aaa100 码列·§④P4-1 立档）。
- **save 消费逻辑亲读**（现行锚）：saveG :111-:122 `if (!g.save) return warning(...)`＋:118 `api.interaction(g.save, {rows:[row], aae011:…})`＝**rows 整行消费**＋:119「已保存」＋:120 loadG 刷新（tdgb save 非空→保存通道在网·走发现 3 通道码）。
- **registry 甄别**（恒行：卡数＝registry page 同前缀码数·cont/dialog 分数勿混）：grep page=tdgb_cont.jsp 恰 2 卡（interactions.json :2906 REQ-tdgb_cont-aa94Store-Q＝type Q·method query·stores [aa94Store,aa94Store_1] 双支；:2918 REQ-tdgb_cont-aa94Store-Save＝type M·method update·stores 同双支）＋grep page=tdgb_dialog_addmodify.jsp 恰 2 卡（:2930 REQ-tdgb_dialog_addmodify-aa94Store-Q；:2941 REQ-tdgb_dialog_addmodify-aa94Store-Save＝stores [aa94Store_form]）＝**cont 分数 2＋dialog 分数 2**。前缀甄别：`"REQ-tdgb` grep 恰 4＝**四码全语义前缀码**（与 tdgc 同族·与 tdgh/tdgi 哈希码异形·page 分卡数恒行自洽）。
- **消费面实数**：REQ-tdgb_cont-aa94Store-Q→approval.js :27 恰 1 处·REQ-tdgb_cont-aa94Store-Save→:27 恰 1 处·dialog 双码→approval.js 0 处＋**新前端全域 0 处**（grep exit 真值·js 全卷＋json 除 registry）＝dialog 弹窗域通路备而 UI 缺（§④P3-1）。
- **probe222 运行时铁证**：新侧 URL verbatim `/interaction/REQ-tdgb_cont-aa94Store-Q?store=aa94Store&page=1&pageSize=10`（点击 #tab-tdgb）＋旧侧 action_reqs **空**＝进页 safe 铁证＋**写键红线全不点**（新增/修改/删除三键均未点）。

## ② R218 亲读段（判词行本体分域注型·两半各自亲读照 R220 形制）

- 盘点表 :229 verbatim `| R218 | 审批面(10) | :32 | 一致（查询腿）＋发现 3（保存码错位） | 社保参数(tdgb) | 结合部 | 批1 |`——**判词行本体分域注型两半各自亲读**（照 R220/I018 形制·与 R219 纯一致/R206 暗注型/R207 节内明注型异形如实分记勿混）。
- **半①「一致（查询腿）」亲读维持**：doQuery :52-:53〔夹具表单条件装配＋REQ-tdgb_cont-aa94Store-Q〕↔新 g.q 同号直用（:27）＋registry :2906 恰合＋probe222 URL verbatim 命中＋10册 :32 母锚「:53（doQuery）」零行漂——查询腿通路完整恰合。
- **半②「发现 3（保存码错位）」亲读维持＝10册 §3.2 :196-:211 既有裁决引判**：新 save＝REQ-tdgb_cont-aa94Store-Save（旧端 :135 **纯删除通道码**·cont 层零 doSave 函数 grep exit=1 实锤）改作保存通道＝「通道码语义错位」·**既有裁决原文引判**（10册 §3.2 :196-:211）「有意差异（通道码语义错位；更新语义可达、表同、方法同）」——更新语义可达（registry :2918 type M method update 表同 AA94）·**照 I018-tdgg 发现 3 同款引判不另立档**·判词域外弹窗域＋列族＋导出腿→§④ 立档·承载形变＋条件族→§⑤ 不立档。
- **发现 3 两形甄别如实分记勿混**：tdgb＝纯删除通道码改作保存（错位成立·本体案例）；tdgg＝删除码≠保存码同款错位；**tdgc＝Save 码三用含真保存无错位**（R219 判词纯一致恰合·I017 册 §①甲-3 段）——三页三形谱系成文（073 回执课勘误采认：三页删除键实有通道·「无独立接口信号」不实）。

## ③ 三 ds 副本甄别段（241 单 §二乙义务·照 aa98Store 三副本恒行）

- **裸 aa94Store＝主网格活引用**：g.store（approval.js :27）＋cont doQuery :52-:53 消费。
- **aa94Store_1＝createCondition 夹具表单角色**：cont :52 `getDS("aa94Store_1").createCondition("id_form")`（条件装配器·非数据载入）＋registry cont 双卡 stores 双支 [aa94Store,aa94Store_1] 恰合（10册 :32「_1/_form 同实体」既有考据恰合）。
- **aa94Store_form＝弹窗域活引用**：tdgb_dialog_addmodify.jsp :18 活加载（**只看 cont 层会误判死引用**·照 I018 aa98Store 裸副本 dialog 域活引用恒行）＋dialog doSave :111 `getRow("aa94Store_form",0)`＋registry dialog 卡 stores [aa94Store_form] 恰合。
- 三副本 ：7 `filter": []` 全层无静态过滤＋:17 rowSetName 同实体 AA94（jsid 页作用域隔离无害如实分记）。

## ④ 真缺口立档 3（④P3-1 弹窗域＋④P4-1 列族交集＋④P4-2 导出腿）

- **④P3-1 弹窗域整域未迁（立档 1·池④强·I018/I023 同款口径）→**已实施候验**（313 批摘池·回执 314·清册 ④P3-1 行随动）**：旧「新增/修改」＝弹窗唯一编辑入口（doAdd :69/doMod :94 DialogUtil＋tdgb_dialog_addmodify.js 150 行〔flag M 修改支回显查询 :31 dialog-Q＋**xmChange :69-:96 联动门**（aaa941=='11' 切换比例/大病两组字段）＋**doSave :108-:137 HQL 交叉门**「【…】的【…】缴费比例设置时间有交叉，不能重复！」（getAa10 码表翻译文案）＋dialog-Save :132〕）。dialog 双码 registry 在册（:2930/:2941）**新前端零消费全域 grep=0＝通路备而 UI 缺**·note :26「新增修改=开夹具表单」＝新侧把新增/修改改作 GRIDS 行内表单（写能力保留系升级非收窄）**但 xmChange 联动门＋HQL 交叉门缺**＝行为收窄如实记（新侧行内表单无比例/大病联动切换·无防交叉校验·saveG 通用通道无 checkIsHave 门）·候二阶段。
- **④P4-1 列族漂移（交集型·立档 1·池④弱·I021 同款口径）**：旧 grid_1 **十一列**（jsp :104-:116 renderType 序 aaa941 参数项目/aaa101 参保属地/aaa942 比例（%）/aaa943 可否补结/aaa946 有效开始时间始/aaa947 有效时间止/aaa944 大病年缴费额/aaa945 大病月缴费额/aae019 经办人/aae020 经办机构/aae036 经办日期·probe222 旧截图 11 中文列头 verbatim 同序恰合）vs 新 cols **八列**＝**交集 7**（aaa941/aaa942/aaa943/aaa944/aaa945/aaa946/aaa947）·旧缺席四列＝aaa101 参保属地/aae019 经办人/aae020 经办机构/aae036 经办日期（经办三列＋属地名称列·**回显面受损**照 I021 口径）·新加 aaa100＝属地**码**列直显（旧 aaa101 系 renderType 码表翻译名称列·如实分记勿当同列）。
- **④P4-2 导出腿（立档 1·池④弱·I046/I020/I019/I017 同款口径）**：旧 jsp :118 toolbar `individual="true" paging="1" export="1"`＋probe222 旧截图分页条 excel 下载图标两枚在网实拍（10册 :32 判定节未登记＝本册新立档）·新侧 toolbar 无导出键（probe222 新页截图键区实拍：查询/新增/保存/删除四键·无导出）·导出通道挂报盘 POI 域二阶段。
- **删除腿分记不立档**：旧 doDel :134-:135 物理删（deleteSelectedRows＋Save 码）·新侧删除键灰置＝铁律 8 物理删改造清单域·073 勘误采认如实改记（删除键实有通道＝Save 码·note :26「删除键无独立后端 tip」系不实注释残留在网·**approval.js note 勘正候裁申报勿径改**·代码面候选二阶段与铁律 8 同批）。

## ⑤ ⑤1 形制注（不立档·如实记·⑤1 行档来源）

- **⑤1-1 进页 safe 两侧同款**：旧 page_init 无 doQuery 直调（:19-:35 亲读·probe222 旧 action_reqs 空铁证＋旧截图「本页共0条记录 共0条记录」）vs 新 lazy-load 点击页签即查——I041 tdhaa/I021 tdgf safe 同款口径（新侧点击页签＝显式查询动作非自动·probe222 new_tdgb rendered true＋target reqs 命中）。
- **⑤1-2 承载形变（弹窗编辑→行内表单）**：旧新增/修改＝DialogUtil 弹窗（三键可见·无保存键·btn_save/jsid_save absent probe222 实证）→新 GRIDS 行内表单＋保存绿键（note「开夹具表单」·写能力保留系升级非收窄·I022/I020 同款）·写通道语义错位归发现 3 半②（§②）不重复计。
- **⑤1-3 条件族形制形变**：旧条件区七字段两组区间算子（有效开始时间 始/至＋有效时间止 始/至·sqlopera 区间·probe222 旧截图两组「始/至」实拍）vs 新条件区八字段等值（aaa941~aaa947 单值框·probe222 新截图实拍）＝**区间算子→等值·语义收窄**照 I046/I018 条件形制先例如实记。
- **⑤1-4 列头形制注**：新表头 8 列字段名直用无中文 label vs 旧 11 中文列头（probe222 旧截图 verbatim）——交集 7 缺 4（§④P4-1）·列头中文化候选候二阶段。
- **⑤1-5 行序形变**：旧 doQuery 无 setOrder（grep exit=1 实锤·自然序）vs 新「主键升序同旧系统」（pk aaa940·wb-pager 默认）——I022 口径如实记。

## ⑥ 死组（申报不占行）

- tdgb_cont.js **6 注释死行**（:16 listData 死副本尾＋:26 setGridPagingSelectOne 注释＋:32-:34/:38 预填 aaa100 残骸「220100000000/吉林省长春市」）＋tdgb_dialog_addmodify.js **7 注释死行**（:12-:16 listData 死副本「浙江省杭州市」＋:64-:65 预填残骸）＝申报不占行（I037/I046 同款形制·死组域如实记·「aaa021 社保参保所属地名称」键名笔误系旧源原文 verbatim 如实照录）。

## ⑦ probe222 四段＋API 直击＋探针课

- **旧 tdgb（8091）**：两板 FieldSet「查询条件/查询列表」verbatim（jsp :25/:101 亲读恰合·**无页面级板名**＝title 第八例格局实证·probe222 panes 探测空以 jsp 亲读铁证为准）＋条件区七字段实拍（两组区间「始/至」）＋网格 11 中文列头 verbatim「参数项目/参保属地/比例（%）/可否补结/有效开始时间始/有效时间止/大病年缴费额/大病月缴费额/经办人/经办机构/经办日期」＋**「本页共0条记录 共0条记录」＝safe 铁证**＋btns ['查询','重置','新增','修改','删除']（visible 三键 `''`＋btn_save/jsid_save `absent`＝**三键可见无保存键运行时实锤**·保存走弹窗）＋分页条 excel 下载图标两枚（export="1" 实证·§④P4-2）＋reqs 无 action POST＝进页 safe 双铁证＋**写键红线全不点**＋pgerr 0。
- **新 8080 tab-tdgb**：tabhit true＋rendered true＋页签「社保参数」高亮 verbatim＋reqs 铁证 REQ-tdgb_cont-aa94Store-Q?store=aa94Store&page=1&pageSize=10 verbatim＋表头 8 列字段名（ths 前 12 系 aaa921 族姊妹页签残留·真列以截图为准）＋**10 行实数据**（aaa941=11/aaa100=220100000000/aaa943=0/aaa944=100/aaa945=91.67→16.67/aaa946/947=202001→202010）＋「共 185 条」19 页（恰合 PG aa94=185 零漂）＋note :26 verbatim 在网「AA94 比例/大病额/有效期; 新增修改=开夹具表单(旧端映射 Q), 删除键无独立后端 tip」（**「删除键无独立后端」系 073 课不实口径残留在网·§④勘正候裁申报**）＋板名「AA94 社保参数」（g.t）＋查询/新增/保存在网（红线未点）＋删除键灰置（铁律 8 域）＋无导出键＋pgerr 0。
- **API 直击**（本册）：routedTo=LemisBusinessMgrPoJo.query·store=aa94Store·table=AA94·cols_n=18·rows_n=1·**total=185**（恰合 10册 :32「185 行」零漂）。
- **探针课**：甲册共段（同 I017 §⑦·btn_visible 探测新增形制 probe222 落实·本页 absent 值系键不存在 DOM＝tdgb 无保存键实锤）。

## ⑧ 错配四卷＋双副本

- 错配卷全零（产物 work/mg_241_b_fam.txt·mg_241_b_oob.txt·grep_exit 真值经文件重定向）：tdgb 卷 `tdgc` 串零＋word-boundary 集外零·td/g/b 8 文件归属单一（tdgc 卷反向 tdgb 串零·双向互锁）。
- **双副本 diff -rq 全 IDENTICAL**：td/g/b 8=8 文件（cont jsp/js＋dialog jsp/js＋aa94Store.ds＋aa94Store_1.ds＋aa94Store_form.ds）〔真路径=src/main/webapp/pages↔work/rcpq_backup_20261126_pre_fresh/lemis/pages·228 裁准形制〕。

## ⑨ title 出入第八例四证段（候裁勿径改·rns 不动·worklist title 不动）

- **出入**：worklist 位59 title「社保参数维护」vs 四证齐「社保参数」——①盘点表 :229 行名 verbatim「社保参数(tdgb)」②10册 :32 行名 verbatim「社保参数(tdgb)」③新 label approval.js :25 verbatim「社保参数」④probe222 新页签高亮 verbatim「社保参数」。
- **语源考据**：worklist title 系 10册 :32 **第四列菜单文档名** verbatim「社保参数维护（审批.md:138…）」＝审批.md :138 菜单标题 verbatim（本批亲读 `## 人才派遣管理 › 参数管理 › 社保参数维护`）——**tdgg 同款第三形**：页面无板名（jsp :25/:101 两板 FieldSet「查询条件/查询列表」·probe222 旧截图两板实拍＋panes 探测空·登记名系纯菜单文档名页面无承载）·新 area＝「查询列表」恰系旧板名承载（与 tdgg area＝「结果列表」同款·照 I018 §⑨记）。
- **格局同位 48/49/53/55/56/57 先例**：纯菜单文档名（孤位）vs 裁决锚行名＋新 label＋运行时页签（三证齐）——**应勘正 worklist 位59 title「社保参数维护」→「社保参数」·申报候裁勿径改**（rns ["R218"] 不动·title 字段不动·随回执申报）。
- 差异点如实记：与第七例（tdgc·登记名=页面板名本身）异形·与第六例（tdgg·纯菜单文档名）同款——三案三形谱系第七/八例再记（tdgh 带尾非板名→tdgi/tdgc 板名本身→tdgg/tdgb 纯菜单文档名）。

## ⑩ PG 实测汇总

- aa94 全表=185（恰合 10册 :32「185 行」零漂·API total=185 恰合·probe222 新截图「共 185 条」19 页恰合）·aa95=3（甲册·§甲⑩）。

## ⑪ 清册联动预告（241 批·python 实算闭合·乙册共段）

- 档位 58→60 两行（tdgc=②1④2⑤1＝4 行档·立档 3＋tdgb=①1④2⑤1＝4 行档·立档 3 全在册·行序=位序 tdgc 前 tdgb 后）＋§二标题 148→154（+6=tdgc 节 3＋tdgb 节 3·立档件数占行·②④型占行①⑤1 不占照 I067/I063 先例）＋立档节两节（tdgc 节 3 行·tdgb 节 3 行·插 I084 节头前·节序 tdgc→tdgb→I084）＋§三(a) 138→144（pending 143·池①20 不变＋池②38→39〔+tdgc ②P4〕＋池③5 不变＋池④72→77〔强 34→36〔+tdgc P3-1+tdgb P3-1〕弱 37→40〔+tdgc P4-2+tdgb P4-1/P4-2〕未标 1〕·五段和 20+39+5+77+2=143·铁律8 节 2＝144）＋§四 137→143＋池②标题 38→39＋池④标题 72→77＋强件头 34→36＋弱件头 37→40＋强弱合计 72→77（强 36 弱 40 未标 1）＋§六+2 源行（tdgc=3·tdgb=3·58→60 源·源行=立档数照 I021/I020 先例）＋合计行 148→154 三处随动（144a+9b+1c·档位 trail 58→60）。

## ⑫ 遗留申报

- title 第八例候裁（§⑨）·approval.js note :26「删除键无独立后端」勘正候裁（§④·073 勘误采认）·rns/worklist title 均不动。
- ④P3-1 弹窗域＋xmChange/HQL 门候二阶段（dialog 双码通路备）。
- 导出腿挂报盘 POI 域二阶段（§④P4-2）·列族交集 7 缺 4 回显面（§④P4-1）·删除腿铁律 8 改造清单（§④分记）。
