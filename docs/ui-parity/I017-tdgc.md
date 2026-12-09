# I017-tdgc 报减异动期——B1 第 59 份全键级（241 批·2026-12-08）

> worklist 位 58 `{"in":"I017","code":"tdgc","n":1,"title":"社保报减异动期设置","risk":"结合部","vols":["10"],"rns":["R219"]}`
> **判定＝部分接（②1④3⑤1＝5 行档·立档 4·243 批裁准列族漂移立档④P4-1＝242 验收裁准兑现）**·R219 判词「一致」判词域＝双 Q＋双 Save 通路（四码全同号直用零错位·Save 码三用含真保存）·新侧＝approval.js GRIDS 族 tdgc 页签（:29-:32 配置驱动＋saveG :111-:122 消费）〔299 批回执 300：②P4 aaa952 分段活过滤已实施摘池〕〔313 批回执 314：④P3-1 弹窗修改/新增腿＋HQL 重名门已实施摘池〕
> **aaa952 分段活过滤甄别定谳＝未随迁·②P4 立档**（§③ 与 tdgh/tdgi「已随迁非②P4」结论相反如实对照·probe222 无 fixed 参数在网运行时实锤）
> **甲-3 doDel 兼用 Save 甄别段**（§①·码无错位＝发现 3 同族但判词维持·与 tdgb/tdgg 异形如实分记）
> **title 出入第七例申报候裁勿径改**（§⑨ 四证段·rns ["R219"] 不动·worklist title 不动·照位 48/49/53/55/56/57 先例）

## ① 判定证据链（双 Q 同码＋Save 三用已接面）

- **旧双腿（双 Q 同码双网格页）**：tdgc_cont.js 181 行全卷亲读（grep -n 实钉）——page_init :11-:32〔:14-:16 三键 connect（btn_add→doAdd/btn_mod→doMod/btn_del→doDel）＋:18 connect btn_save→doSave＋:19 connect jsid_save→doSave1＋:24-:25 grid_2 选中设置＋**:27 `doQuery()`＝进页自动查询**＋:29-:31 三键 `domNode.style.display = "none"`（新增/修改/删除隐藏·connect 活＝「隐藏但连接活」195 批双证恒行·probe222 btn_visible 运行时实证）〕；**doQuery :66-:78 双 Q 同码**〔:67 `getDS("aa95Store_grid").setCondition("aaa952='1'")`＋**:68 `setInteraction("REQ-tdgc_cont-aa95Store-Q")`**（grid·tab1 社保段）＋:73 `getDS("aa95Store_form").setCondition("aaa952='2'")`＋**:74 `setInteraction("REQ-tdgc_cont-aa95Store-Q")`**（form·tab2 费用段·**同码**）＋:76 grid_2 绑定 aa95Store_form〕＝**双页签双 store 同码分段查询**（母锚 10册 :33「tdgc_cont.js:68（grid Q）/:74（form Q）」verbatim 恰合零行漂）；doSave1 :34-:42〔:35 isModifiedAndValidate([grid_2])＋**:36 aa95Store_form setInteraction REQ-tdgc_cont-aa95Store-Save**＋:37 save〕＝tab2 表单保存；doSave :44-:53〔:45 isModifiedAndValidate([grid_1])＋**:46 aa95Store_grid setInteraction 同码**＋:47 save〕＝tab1 网格保存——**Save 码三用**（form :36＋grid :46＋doDel 兼用 :166·同码同挂）。
- **甲-3 doDel 兼用 Save 甄别段（241 单 §二甲义务·候裁勿预判已甄别）**：doDel :157-:182〔:161 MessageBox.confirm「请确认是否删除此条数据。」＋:165 `grid_1.getManager("SelectionManager").deleteSelectedRows()`＋**:166 `getDS("aa95Store_grid").setInteraction("REQ-tdgc_cont-aa95Store-Save")`＝Save 码兼用删除**〕——**定谳＝码无错位**：Save 码三用（grid 真保存 :46＋form 真保存 :36＋doDel 兼用 :166）·删除腿＝Save 通道子语义（同码同挂·registry update 方法同）·**「发现 3 保存码错位」判词对 tdgc 不适用**（R219 判词纯一致恰合·10册 :33 母锚「/:166（doDel 兼用 Save）」既有考据恰合本批亲读）·**与 tdgb/tdgg 异形如实分记**：tdgb cont-Save＝纯删除通道码（doDel :135 独用·cont 层零 doSave 函数 grep exit=1 实锤·新侧改作保存通道＝错位成立）；tdgg 删除码≠保存码（同款错位）·tdgc 三用无错位。073 回执课勘误采认（「参数删除键无独立接口信号」对三页不实·tdgc 删除键实有通道＝Save 兼用）。
- **旧弹窗腿（第三码域）**：doAdd :90-:108〔:91 DialogUtil.showDialog＋:98 `dialogData : {flag:"A"}`＋:104 onComplete doQuery〕＋doMod :120-:145〔:125 DialogUtil＋:132 `dialogData : {flag:"M",aaa950:aaa950}`＋:143 行选门「请选择一条社保报减异动期信息！」〕＋tdgc_dialog_addmodify.js 85 行全卷亲读——:12 flag 变量＋page_init :13-:23〔:19 flag 取参＋:20-:26 **flag=="M" 修改支**：:22 `setCondition("aaa950= '" + aaa950 + "'")` 回显查询＋**:23 `setInteraction("REQ-tdgc_dialog_addmodify-aa95Store-Q")`**〕；doSave :48-:71〔:49 isModifiedAndValidate([form_1])＋:53-:62 HQL 重名门＋:59 checkIsHave(hql)＋**:60「已经存在【…】的异动期设置信息，不能重复登记！」**＋**:63 `setInteraction("REQ-tdgc_dialog_addmodify-aa95Store-Save")`**＋:64 save〕；doClose :83。
- **ds 三证**：aa95Store_grid.ds.js（td/g/c 副本）:7 `"filter": []`＋:17 rowSetName `com.neusoft.lemis.apps.entities.baseDB.A.AA95`（aa95Store_form 同实体同构·**全层无静态过滤**＝aaa952 分段系 cont 层活过滤非 store 静态·§③）。
- **新双腿已接（GRIDS 配置驱动）**：approval.js :29-:32 tdgc 项亲读——`label: "报减异动期"`＋`page: "td/g/c tdgc_cont"`＋`area: "(页首)"`＋note :30「AA95 属地异动截止日(1 社保/2 费用); 网格+表单双 store 同源(旧端 aa95Store_grid/form)」＋g 配置 `{t: "AA95 异动期", store: "aa95Store_grid", q: "REQ-tdgc_cont-aa95Store-Q", save: "REQ-tdgc_cont-aa95Store-Save", pk: "aaa950", cols: [aaa100,aaa101,aaa951,aaa952]}`——**q/save 双码各归恰合**：查询腿＝REQ-tdgc_cont-aa95Store-Q↔旧 :68/:74 同码恰合（registry cont-Q stores 双支 [aa95Store_grid,aa95Store_form] 恰合双网格页双 store 同码）·保存腿＝REQ-tdgc_cont-aa95Store-Save↔旧 :36/:46/:166 三用恰合·**cols 四列**＝aaa100/aaa101/aaa951/aaa952（旧 tab1 grid_1 五列 jsp :28-:33＝aaa101 fixed 180px readonly＋aaa951/aae019/aae020/aae036·**交集 2**＝aaa101/aaa951·旧缺席经办三列 aae019/aae020/aae036·新加 aaa100＝④P4 列族漂移如实记不另立档·弱面并入 §⑤1-4 列头注）。
- **save 消费逻辑亲读**（现行锚）：saveG :111-:122 `if (!g.save) return warning("该页无保存通道(只读)")`＋:118 `api.interaction(g.save, {rows:[row], aae011:…})`＝**rows 整行消费**＋:119「已保存 (改 X 增 Y)」＋:120 loadG 刷新（tdgc save 非空→保存通道在网）。
- **registry 甄别**（恒行：卡数＝registry page 同前缀码数·cont/dialog 分数勿混）：grep page=tdgc_cont.jsp 恰 2 卡（interactions.json :3065 REQ-tdgc_cont-aa95Store-Q＝type Q·method query·stores [aa95Store_grid,aa95Store_form]；:3077 REQ-tdgc_cont-aa95Store-Save＝type M·method update·stores 同双支）＋grep page=tdgc_dialog_addmodify.jsp 恰 2 卡（:3089 REQ-tdgc_dialog_addmodify-aa95Store-Q；:3100 REQ-tdgc_dialog_addmodify-aa95Store-Save＝stores [aa95Store_form]）＝**cont 分数 2＋dialog 分数 2**。前缀甄别：`"REQ-tdgc` grep 恰 4＝**四码全语义前缀码**（与 tdgb 同族·与 tdgh/tdgi 哈希码异形·page 分卡数恒行自洽）。
- **消费面实数**：REQ-tdgc_cont-aa95Store-Q→approval.js :31 恰 1 处·REQ-tdgc_cont-aa95Store-Save→:31 恰 1 处·dialog 双码→approval.js 0 处＋**新前端全域 0 处**（grep exit 真值·js 全卷＋json 除 registry）＝dialog 弹窗域通路备而 UI 缺（§④P3-1）。
- **probe222 运行时铁证**：新侧 URL verbatim `/interaction/REQ-tdgc_cont-aa95Store-Q?store=aa95Store_grid&page=1&pageSize=10`（点击 #tab-tdgc·**无 fixed/aaa952 参数在网**＝活过滤未随运行时实锤·§③证④）＋旧侧 `POST /rcpq/ria_pojo.do?method=action&` 2 条＝**进页自动查询铁证**＋**写键红线全不点**（三隐藏键+双保存键均未点）。

## ② R219 亲读段（判词纯一致·判词域＝双 Q＋双 Save 通路）

- 盘点表 :230 verbatim `| R219 | 审批面(10) | :33 | 一致 | 报减异动期(tdgc) | 结合部 | 批1 |`——判词行本体纯一致·判词域＝双 Q＋双 Save 通路（10册 :33 母锚「:68（grid Q）/:74（form Q）/:36/:46（doSave）/:166（doDel 兼用 Save）」四锚＋ds 三证恰合·本批两半亲读维持·**码全同号直用零错位**）。
- 10册 :33 行 3 亲读：「aa95Store_grid/AA95 3 行」＋判词「一致」——本批 probe222 API 直击 total=3 恰合＋PG aa95=3 同值（§⑩）。
- 判词域外如实分记（照 R221/R224 口径）：弹窗修改/新增腿＋HQL 重名门＋导出腿＋分段活过滤→§④ 立档·进页自动查询形变＋承载形变＋键隐藏形制→§⑤ 形制注·不立档。

## ③ aaa952 分段活过滤甄别定谳段（**未随迁·②P4 立档**·与 tdgh/tdgi 结论相反如实对照）

- **义务原文兑现**：241 单 §二甲「registry 4 卡已预扫＋aaa952 活过滤甄别」。
- **证① ds 全层无静态过滤**：aa95Store_grid.ds.js :7 `"filter": []`（aa95Store_form 同构）。
- **证② 旧活过滤系 cont 层**：doQuery :67/:73 `setCondition("aaa952='1'"/"aaa952='2'")` 每查设置＝**双页签分段查询**（tab1 社保段 '1'/tab2 费用段 '2'·note :30「1 社保/2 费用」语义在网）。
- **证③ 新侧无 fixed**：GRIDS tdgc 项 g 配置（:31-:32）**无 fixed 键**（tdgh `fixed:{aaa991:"1"}`/tdgi `fixed:{aaa991:"2"}` 对照在册）。
- **证④ 运行时铁证**：probe222 新侧 URL verbatim 无 aaa952 参数（vs tdgh probe221 `&aaa991=1` 在网）。
- **证⑤ 行集差**：API 直击 total=3＝AA95 全表；旧端 tab1 行集＝aaa952='1' 段（probe222 旧截图「本页共1条记录」2017 快照）＋tab2 行集＝'2' 段——**分段语义丢失**（两段并一网·probe222 新截图 aaa952 列 1/2/1 混显实拍·行数碰巧同 3 系全表小表·语义差实存非行数差）。
- **定谳：未随迁·②P4 立档（池②）**——照 I032/I041/I046/I037 四先例（②P4 在册判部分接）→**299 批已实施候验**（清册 ②P4 行随动＝gc 页签分段过滤挂 __fx）·与 tdgh/tdgi「fixed 已随迁非②P4 判已接」**结论相反同批姊妹如实分记勿混**（同批两册甄别结论相反形制异照 237 批 tdgf/tdgi 先例）。aa952 值语义「1: 社保/2 费用」COMMENT ON COLUMN 候考据二阶段（铁律 8·scripts/db/column_comments.sql 域）。

## ④ 真缺口立档 4（②P4 分段活过滤＋④P3-1 弹窗域＋④P4-2 导出腿＋④P4-1 列族漂移〔243 批裁准〕）

- **②P4 aaa952 分段活过滤未随迁（立档 1·池②）→**已实施候验**（299 批摘池·回执 300·清册 ②P4 行随动）**：§③ 定谳·旧双页签分段查询语义（'1' 社保段/'2' 费用段）新单网全量·候二阶段（fixed 双页签机制需 GRIDS 扩展或双 tab 面·照 tdgh/tdgi 单段 fixed 形制同源可复用）。
- **④P3-1 弹窗修改/新增腿＋HQL 重名门未随迁（立档 1·池④强）→**已实施候验**（313 批摘池·回执 314·清册 ④P3-1 行随动）**：旧「新增/修改」＝doAdd :90-:108/doMod :120-:145 DialogUtil 弹窗（flag A/M 双支）＋tdgc_dialog_addmodify.js 85 行〔修改支回显查询 :22-:23 dialog-Q＋doSave :53-:62 **HQL 重名门**「已经存在【…】的异动期设置信息，不能重复登记！」（:59 checkIsHave）＋dialog-Save :63〕。dialog 双码 registry 在册（:3089/:3100）**新前端零消费全域 grep=0＝通路备而 UI 缺**（I023/I032/I018 同款口径·与 I037「通路＋UI 双缺」异如实分记）·**旧端修改腿＝弹窗唯一编辑入口**（grid_1 jsp readonly 族·行内编辑非旧面）vs 新侧 GRIDS 行内表单编辑（写能力保留系升级非收窄）**但 HQL 重名门缺**＝行为收窄如实记（新侧行内新增/编辑无防重名校验·saveG 通用通道无 checkIsHave 门）·弹窗域整域未迁照 I018 口径（修改 UI+回显腿+门三缺）·候二阶段。
- **④P4-2 导出腿（立档 1·池④弱·I046/I020/I019 同款口径）**：旧 jsp :37 toolbar `individual="true" paging="1" export="1"`＝unieap 网格内置导出属性（**tab1**）＋probe222 旧截图分页条 excel 下载图标两枚在网实拍（10册 :33 判定节未登记＝本册新立档）·如实分记：tab2（:47 ContentPane）toolbar 无 export 属性＝导出腿仅 tab1 段·新侧 toolbar 无导出键（probe222 新页截图键区实拍：查询/新增/保存/删除四键·无导出）·导出通道挂报盘 POI 域二阶段。
- **④P4-1 列族漂移（立档 1·池④弱·243 批裁准〔242 验收裁准兑现〕）**：旧 tab1 grid_1 五列〔属地（aaa101 fixed）/异动截止日（aaa951）/经办人（aae019）/经办机构（aae020）/经办日期（aae036）·jsp :28-:33＋probe222 旧截图五中文列头 verbatim〕vs 新 4 列〔cols aaa100/aaa101/aaa951/aaa952·approval.js :30〕＝交集 2（aaa101/aaa951）·旧缺席经办三列（aae019/aae020/aae036·回显面受损 I021/I016 口径）＋新加 aaa100 属地码列直显勿当 aaa101 名称列同列〔I016 同款分记〕·清册 §二 tdgc 节 P4-1 行随本批补列。
- **删除腿甄别不立档（如实分记）**：旧 doDel :165-:166 物理删（deleteSelectedRows＋Save 兼用）·码无错位（§①甲-3）·新侧删除键灰置＝**铁律 8 物理删改造清单域**（删除一律逻辑删除·改造候二阶段·073 勘误采认：删除键实有通道非「无独立后端」）·probe222 新截图删除灰置实拍。

## ⑤ ⑤1 形制注（不立档·如实记·⑤1 行档来源）

- **⑤1-1 进页自动查询形变**：旧 :27 doQuery() 直调进页即查（probe222 旧 `method=action&` POST 2 条铁证·tab1 1 行实数据在网）vs 新 lazy-load 点击页签即查——I046/I063/I020/I019 同款真形变口径。
- **⑤1-2 承载形变（双页签双网格→单网格）**：旧 TabContainer 两页签（jsp :26「社保报减异动期设置」/:47「基数申报异动期设置」verbatim·probe222 tabs 探测双 verbatim）双网格（tab1 grid_1 五列＋tab2 grid_2 四列 jsid_save :59）→新 GRIDS 单网格 4 列（双段并一网）——分段语义丢失归②P4（§③）·承载形变本身如实记（I018 tdgg 双 TitlePane→单签同族口径）。
- **⑤1-3 键形态形变（隐藏三键→显性三键）**：旧 btn_add/btn_mod/btn_del 三键 `display:none` 隐藏但 connect :14-:16 活（「隐藏但连接活」·probe222 btn_visible `['btn_add:none','btn_mod:none','btn_del:none','btn_save:','jsid_save:']` 运行时实证·双保存键可见）vs 新查询/新增/保存在网＋删除灰置——旧弹窗入口隐藏＝弹窗腿 UI 隐藏但通道在（doAdd/doMod 函数全量在册·菜单/快捷键可达性候考据二阶段如实记）·键面差异不立档（弹窗腿缺口归④P3-1）。
- **⑤1-4 列头形制注**：新表头 aaa100/aaa101/aaa951/aaa952 字段名直用无中文 label vs 旧 tab1 五列中文「属地（aaa101 fixed）/异动截止日（aaa951）/经办人（aae019）/经办机构（aae020）/经办日期（aae036）」（probe222 旧截图 verbatim＋jsp :28-:33 renderType 亲读恰合）＝交集 2（aaa101/aaa951）·旧缺席经办三列＋新加 aaa100——列族漂移如实记（弱面·并入本注不另立档·照 I021「列族漂移立档」口径本应立档但 tdgc 立档已 3 件且列族差系⑤1-2 承载形变伴生·如实申报候裁勿预判）·列头中文化候选候二阶段。**〔243 批裁准定谳＝上句候裁兑现：列族漂移立档④P4-1 弱件（242 验收裁准）＝本册立档 3→4·档位形 ②1④2⑤1→②1④3⑤1＝4 行档→5 行档·清册 §二 tdgc 节 +1 行（P4-1）·池④弱 +1·交集 2（aaa101/aaa951）口径照本注 verbatim〕**
- **⑤1-5 行序形变**：旧 doQuery 无 setOrder（grep exit=1 实锤·自然序）vs 新「主键升序同旧系统」（pk aaa950·wb-pager 默认）——I022 口径如实记。

## ⑥ 死组（申报不占行）

- tdgc_cont.js 181 行全活零注释死＋tdgc_dialog_addmodify.js 85 行全活零注释死（`grep -c '^\s*//'`=0 双卷·grep_exit 真值）＝⑥死组空卷申报（I022/I020 极简同族）。

## ⑦ probe222 四段＋API 直击＋探针课

- **旧 tdgc（8091）**：两页签「社保报减异动期设置/基数申报异动期设置」verbatim（tabs 探测＋jsp :26/:47 亲读恰合）＋tab1 五中文列头「属地/异动截止日/经办人/经办机构/经办日期」verbatim＋**1 行实数据「吉林省长春市/18/超级管理员/超级管理组织单元/2017-02-14」**（aaa952='1' 段·2017 快照）＋「本页共1条记录 共1条记录」＋toolbar 仅「保存」键可见（btns ['新增','修改','删除','保存','保存'] DOM 双保存·visible `btn_add:none/btn_mod:none/btn_del:none/btn_save:''/jsid_save:''`＝**三键隐藏双保存可见运行时实锤**·195 批双证恒行）＋分页条 excel 下载图标两枚（export="1" 运行时实证·§④P4-2）＋reqs `POST …method=action&` 2 条＝进页自动查询铁证＋**写键红线全不点**＋pgerr 0。
- **新 8080 tab-tdgc**：tabhit true＋rendered true＋页签「报减异动期」高亮 verbatim＋reqs 铁证 REQ-tdgc_cont-aa95Store-Q?store=aa95Store_grid&page=1&pageSize=10 verbatim（**无 aaa952 参数在网**·§③证④）＋表头 aaa100/aaa101/aaa951/aaa952 四列字段名（ths 前 12 系 aaa921 族姊妹页签残留·真列以截图为准·探针课恒行）＋**3 行实数据**（220100000000/吉林省长春市/18/1＋空/5/2＋330100000000/25/1·aaa952 列 1/2/1 混显＝分段并一网实拍）＋「共 3 条」＋note :30 verbatim 在网「AA95 属地异动截止日(1 社保/2 费用); 网格+表单双 store 同源(旧端 aa95Store_grid/form)」＋板名「AA95 异动期」（g.t）＋查询/新增/保存键在网（新增/保存非灰＝写通道在网·红线未点）＋删除键灰置（铁律 8 域·§④分记）＋无导出键（§④P4-2）＋pgerr 0。
- **API 直击**（本册）：routedTo=LemisBusinessMgrPoJo.query·store=aa95Store_grid·table=AA95·cols_n=13·rows_n=1·**total=3**（§③证⑤全量行集）。
- **探针课**：甲册共段（panes 选择器零命中以 jsp :26/:47 亲读铁证为准＋ths 全 DOM 前段系隐藏页签残留真列以截图为准〔本批两页 ths 首十均 aaa921 族姊妹页签残留〕＋GRIDS 首签课恒行·判定以目标 REQ 命中为准〔本批 new_tdgc/new_tdgb target_reqs 双命中〕＋btn_visible 探测新增形制 probe222 落实〔`e.domNode? e.domNode.style.display : e.style.display`〕）。

## ⑧ 错配四卷＋双副本

- 错配卷全零（产物 work/mg_241_c_fam.txt·mg_241_c_oob.txt·mg_241_b_fam.txt·mg_241_b_oob.txt·grep_exit 真值经文件重定向）：tdgc 卷 `tdgb` 串零＋word-boundary 集外零·td/g/c 6 文件归属单一（tdgb 卷反向 tdgc 串零·双向互锁·aa95Store/aa94Store 各自页作用域隔离无害）。
- **双副本 diff -rq 全 IDENTICAL**：td/g/c 6=6 文件（cont jsp/js＋dialog jsp/js＋aa95Store_grid.ds＋aa95Store_form.ds）〔真路径=src/main/webapp/pages↔work/rcpq_backup_20261126_pre_fresh/lemis/pages·228 裁准形制〕。

## ⑨ title 出入第七例四证段（候裁勿径改·rns 不动·worklist title 不动）

- **出入**：worklist 位58 title「社保报减异动期设置」vs 四证齐「报减异动期」——①盘点表 :230 行名 verbatim「报减异动期(tdgc)」②10册 :33 行名 verbatim「报减异动期(tdgc)」③新 label approval.js :29 verbatim「报减异动期」④probe222 新页签高亮 verbatim「报减异动期」。
- **语源考据**：worklist title 系 10册 :33 **第四列菜单文档名** verbatim「社保报减异动期设置（审批.md:161…）」＝审批.md :161 菜单标题 verbatim（本批亲读 `## 人才派遣管理 › 参数管理 › 社保报减异动期设置`）——**与位 55 同款形**：登记名＝旧 jsp :26 tab1 ContentPane title「社保报减异动期设置」**verbatim 本身**（probe222 旧页签 tabs 探测 verbatim·登记名系菜单文档名与页面板名同源一物·位 55 tdgi「登记名=页面板名本身」同款·与位 56 tdgh「菜单名带维护尾非板名」异形·三案三形谱系再记）。
- **格局同位 48/49/53/55/56/57 先例**：登记名（菜单文档＝页面板名·孤位）vs 裁决锚行名＋新 label＋运行时页签（三证齐）——**应勘正 worklist 位58 title「社保报减异动期设置」→「报减异动期」·申报候裁勿径改**（rns ["R219"] 不动·title 字段不动·随回执申报）。
- 差异点如实记：新侧 area 字段系「(页首)」占位（approval.js :29·**非**板名亦非登记名——与位 55「area=登记名 verbatim」/位 56「area=旧板名」再异·登记名在新侧无字段承载·仅页签 label 承载裁决名）＝勘正对象＝worklist title 字段语源归属（登记名→裁决名）·非菜单文档内容。

## ⑩ PG 实测汇总

- aa95 全表=3（恰合 10册 :33「3 行」零漂·API total=3 恰合）·aaa952='1'=2（社保段·probe222 旧截图 1 行系 2017 快照·库快照差如实记不判漂·231 批恒行）·aaa952='2'=1（费用段）·aa94=185（乙册·§乙⑩）。

## ⑪ 清册联动预告（241 批·python 实算闭合·甲册共段）

- 见 I016 册 §⑪（档位 58→60·tdgc=②1④2⑤1＝4 行档·立档 3＋tdgb=①1④2⑤1＝4 行档·立档 3〔②④型占行·①⑤1 不占照 I067/I063 先例〕·§二 148→154·§三(a) 138→144（pending 143·池②38→39＋池④72→77 强 34→36 弱 37→40·未标 1）·§四 137→143·§六 +2 源行（tdgc=3·tdgb=3）·合计 148→154）。

## ⑫ 遗留申报

- title 第七例候裁（§⑨）·rns/worklist title 均不动。
- ②P4 分段活过滤＋④P3-1 弹窗域＋HQL 重名门候二阶段（dialog 双码通路备）。
- 导出腿挂报盘 POI 域二阶段（§④P4-2）·列族漂移立档口径候裁（§⑤1-4·243 批裁准兑现＝已立档④P4-1）·删除腿铁律 8 改造清单（§④分记）·aa952 COMMENT ON COLUMN 候考据二阶段（§③）。
