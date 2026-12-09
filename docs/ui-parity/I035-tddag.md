# I035-tddag 险金计算器（B1 第 37 份·219 批）

> 项定位：旧 td/d/ag/tddag_cont.jsp（页面登记名「险金计算器」·09-查询面全图.md :43 表行22＝R210 母锚·07-险金结算链.md 链A）｜新工作台「查询与事项」dag 页签（query.js :58-59·label「险金计算器查询」＝152 裁决落地面）。
> 判定：**已接（查询腿 REQ 同号直用·R210 两段式两半亲验）**——①查询腿 `REQ-1ad4d531c0d245dbb60866f367945c03` 同号直用（旧 tddag_cont.js :55 实挂→新 query.js :59·registry :2496-2504 同码同 type=Q 同 store 清单〔tc01Store, tc01Store_1〕·两 ds :17 rowSetName 同 `…baseDB.T.TC01`＝同表同行集·dag 码无 pin 无中段→候选链落 spec.stores[0]=tc01Store〔I050 tc0aStore 先例同款〕）。×真缺口＝**查询面前置门族未随迁**（池② P4 立档：①旧 ：5 jsid_ksny 预置当前月〔probe211 截图铁证 202612〕→旧查询面=月面·新无 preset→全量 948＝行集差；②旧 doQuery :49-51 `form_1.validate()` 必录门〔atb930 结算单元主键必录·probe211 弹「请校验必录项!」实拍〕→新侧无门＝行为差·两件并案一行）。×写腿＝计算键 proc 已移植但前端未挂（07册 链A 发现2 已裁决·TdSettleMisc.kt :691-694 ProcHandler 在册无前端·**如实记勿新增账**·PKG_费用结算＝卷20:29 INVALID-UNVERIFIED 铁律1 运行时证据双轨）。×有意差异＝进页自动查询形制（旧手点/新自动）。×形状形变＝4 条件逐字段→通用条件列＋JSP 网格 20 列（2 fixed＋18 header）→动态列元数据（TC01 表 48 列·基础版v1.0.md :1049-1065「48 列网格」口径=表列数）。×⑥死组＝doQueryTab1 死引用（js:38 调用·全目录无定义·probe211 typeof=undefined 运行时坐实）申报不占行。〔299 批回执 300：②P4 前置门族已实施摘池（ksny 预置＋atb930 必录门）〕
> ③.9 计数：①1④1⑤1＝**3 行**（⑥死组申报不占行·立档 1）。

## ① 项定位（三证）

- 旧：td/d/ag/ 4 件＝tddag_cont.jsp（111 行）＋tddag_cont.js（65 行）＋tc01Store.ds.js（条件 form store）＋tc01Store_1.ds.js（主网格 store·两 ds :17 rowSetName 同 `…baseDB.T.TC01`）＋服务端 XML。菜单登记：09册 :43 表行22（「险金计算器」·派遣工资.md:78＋基础版v1.0.md:1049＋02-派遣费用管理.md:5 序37·tc01Store_1→TC01＋REQ-1ad4d531〔tddag_cont.js:55 与 07册 链A 同码〕）＝R210 母锚 verbatim 吻合；02册 §13 :282-290（3 键实测＋「先删后算落库持久」⚠ 注）；07册 链A 证①③（基础版v1.0.md:1049-1065＋三 connect＋proName/REQ 两锚）。
- 新：query.js :58-59 dag 页签 verbatim（`{key:"dag", label:"险金计算器查询", page:"险金计算器 tddag_cont", note:"TC01 险金计算结果行(页名按旧登记「险金计算器」更正, 09册裁决②; 原「到账批次查询」系页名错挂); 查询腿活", q:"REQ-1ad4d531c0d245dbb60866f367945c03"}`·无 store pin 无 preset）＋00b-新系统菜单索引.md（已接·R210）＋00-总表 :89（判定列本批键级精化）。
- 双副本：td/d/ 全目录 `diff -rq` **IDENTICAL 0 diff**（219 批实测）。

## ② 旧系统全链（按键级·三层存活性核查）

### 宿主页 3 键（全活·单写键·无页签）

| 键 id | label | 通道 | 三层判定 | file:line |
|---|---|---|---|---|
| btn_create | 计算（**写键**） | dojo.connect→doCreate→lemis.util.getProcedure("PKG_费用结算.PRC_险金计算器",[qs_atb931 值, jsid_ksny 值]) | ①活 :6 ②可见 ③过（proc 通道·**铁律1：PKG_费用结算 INVALID 包→行为以 e2e_bc09 五腿＋e2e_bc62 D 段运行时证据为准**） | jsp:72；js:6/:24-47/:29 |
| btn_query | 查询 | dojo.connect→doQuery→tc01Store_1.setInteraction("REQ-1ad4d531…")→query | ①活 :7 ②可见 ③过（XML type=Q→LemisBusinessMgrPoJo.query） | jsp:73；js:7/:48-59/:55 |
| btn_reset | 重置 | dojo.connect→doReset（form_1.reset＋doClearTb93 纯前端） | ①活 :8 ②可见 ③过 | jsp:74；js:8/:61-64 |

QS 双 connect：qs_atb931 onSelect→doSelectTb93（:12-18·atb930 全局变量挂）／onClear→doClearTb93（:19-22）。网格 toolbar（jsp:104 `individual paging export=1`）＝框架件；grid_1 `selection:{selectType:'single'}` height=340（jsp:79）。

### page_init 段（js:2-11 逐行）

:3 page_render()→**:5 `jsid_ksny.setValue(aae002_)`＝计算年月预置当前月**（:1 `unieap.dateFormat(lemis.util.getCurrentDBTime(),'yyyyMM')`）→:6-8 三键 connect→:9-10 QS 双 connect。无 debugger。

### doCreate :24-47 逐行（写腿·计算键不点）

:25-28 必录门（`form_1.validate()`→「请校验必录项!」）→:29 proName="PKG_费用结算.PRC_险金计算器"→:30-31 paraIn=[qs_atb931.getValue(), jsid_ksny.getValue()]（**:31 行注释「批次主键+经办人代码」与实参〔结算单元主键+计算年月〕不符＝注释错挂如实记**）→:33 getProcedure→:34-39 appCode=-1 支 errMsg 弹＋**:38 `doQueryTab1("commit")`＝死引用**（全目录 grep 无定义·probe211 typeof=undefined 运行时坐实·旧侧 err 支必 ReferenceError 二次抛＝err 支自坏面）→:40-45 ok 支「数据提交完毕！」＋doQuery()。写语义＝02册 §13 :290「先删后算落库持久：DELETE TC01 WHERE atb930=?→取 TC90（AAE00P in ('1','5') 且 ATC90R='3' 或 ATC90P/PA/W in ('0','2')）逐人调 PRC_计算险金→INSERT TC01（JSLB='2'、KSNY、ATB930）·无确认/撤销键」。

### doQuery :48-59 逐行（**前置门＋查询腿**）

- **:49-51 必录门＝`if(!form_1.validate()){ showMsg("请校验必录项!"); return; }`**——atb930（结算单元主键·jsp:39 label）必录→**查询先过门**（probe211 空表单点击即弹「请校验必录项!」提示信息对话框实拍·foot 保持「本页共0条记录 共0条记录」）。
- :53 `getDS("tc01Store_1").setCondition(getDS("tc01Store").createCondition("form_1"))`；:54 useTableAlias(false)；:55 REQ-1ad4d531…实挂；:56-58 query 回调回填 grid_1。单次 setCondition 无覆盖（R215 族对照：无 zzz011 权限过滤本页——TC01 行集本身按结算单元+月组织）。

### 条件域 4 字段（form_1 binding tc01Store·jsp:26）

atb930 结算单元主键（**必录·黄底**·qs_atb931 QS configId tdbp_tb93 单列弹窗·jsp:39/:42）｜ksny 计算年月（**预置当前月**·jsp:45/:48·js:5）｜aac003 姓名｜aac002 公民身份号码（probe211 cond 4 label 实拍 verbatim：结算单元主键/计算年月/姓名/公民身份号码）。基础版v1.0.md :1049-1065 三键＋按键→接口（计算→proc PKG_费用结算.PRC_险金计算器→ProcedureService.query）＝链A 证①互洽。

### 网格 20 列（grid_1 binding tc01Store_1·jsp:79/:81-102）

fixed 2（jsp:81-82）：aac003 姓名/aac002 公民身份号码（codelist lemis_codelist_atb912＝码表复用异象如实记）；header 18（jsp:85-102）：bba200/baa200（codelist aac012）/daa002（codelist aac009）/daa001/aaa301/aaa302/aaa303/bba001/baa001/bba003/baa003/bba002/baa002/atb90t（codelist atb90t）/bba004/bba005/caa001/caa002。基础版「48 列网格」口径＝TC01 表 48 列（PG 实数 48 吻合）非页面列数·两口径如实记。

### 后端链

registry :2496-2504：code=REQ-1ad4d531…·page=tddag_cont.jsp·type=Q·bean=LemisBusinessMgrPoJo·method=query·metadataValidate=true·stores=[tc01Store, tc01Store_1]。计算腿 proc＝TdSettleMisc.kt :509 xianjinJisuanqi（:513 `DELETE FROM tc01 WHERE atb930=?::numeric` verbatim）＋:691-694 TdSettleJisuanqiProc（procName="PKG_费用结算.PRC_险金计算器"·ProcHandler 在册）＝**proc 通路在新侧在册·唯前端无挂点**（07册 链A 链路总览行2「proc 一致/前端缺面（发现 2）」已裁决·dag 页签无计算键＝如实记不新增账）。

### ⑥死组申报（不占行）

1. js:38 doQueryTab1("commit") 死引用（doCreate err 支内·全目录无定义·probe211 typeof=undefined 运行时坐实＝err 支必抛 ReferenceError 二次错）。
2. js:31 paraIn 行注释错挂（「批次主键+经办人代码」vs 实参结算单元主键+计算年月）。
3. jsp:104 toolbar export=1（框架导出件·新侧 dag 页签无导出＝通用挂账口径）。

## ③ 新系统全链（query.js dag 页签＋QueryExecutor）

| 键 | label | 端点/通道 | file:line |
|---|---|---|---|
| 查询 | 查询（wb-dsf-tip 包裹） | GET REQ-1ad4d531…（page/pageSize/快捷条件/__f{i}） | query.js:297（dag TAB :58-59） |
| 清条件 | 清条件 | 纯前端 reset | query.js:299 |
| 字段(n/m) | 动态列勾选面板 | 纯前端 | query.js:302-306（标准件） |
| 高级条件 | __f{i} 组合行＋条件导出/导入 | GET 同码＋__f 串 | query.js:319-345（标准件） |
| wb-pager | 翻页件 | page/pageSize | query.js:361-363（标准件） |

通路三要素：①同 store＝无 pin 无中段→Gateway :114-118 落 spec.stores[0]=**tc01Store**（旧主网格 binding tc01Store_1·两 ds :17 同 rowSetName T.TC01＝同表同行集·xa-metadata 双 store 同表登记·I050 tc0aStore 先例同款·09册 §3 形状族如实记）；②同过滤＝QueryExecutor 白名单＋分型绑定；③同分页。**无 preset 无必录门＝真缺口本体**；无计算键＝07册 发现2 挂账面。

**probe211 新侧实弹**：?tab=query&sub=dag 深链接直达→进页自动查询 **total=948·rows=10**（＝PG tc01 全量 948·旧侧同界面因 ksny 预置 202612＋atb930 必录门为 0 面〔见⑥〕＝行集差实证）·页签「险金计算器查询」在册（152 裁决 label 落地面）·pageerrors 0。

## ④ 覆盖判定与计数（③.9）

| # | 类 | 内容 |
|---|---|---|
| 1 | ① | 查询腿 REQ-1ad4d531… 同号直用（js:55↔query.js :59·registry :2496 同码同 store 清单同 type=Q·候选链落 tc01Store＝同表 TC01）＋probe211 双侧实弹（旧 0 面忠实判明＋新 948） |
| 2 | ④ | **查询面前置门族未随迁**（①ksny 预置当前月 js:5→新无 preset〔hcc :7 预置同族·hdd :20-21 先例〕＝首查面行集差〔旧 0/新 948〕＋②atb930 必录门 js:49-51→新无门＝空条件直通全量·两件并案）→池② P4 立档 1 行→**已实施候验**（299 批摘池·清册 P4 行随动＝dag 页签 ksny 预置＋atb930 必录门） |
| 3 | ⑤ | 有意差异族如实记：进页自动查询形制（旧手点/新自动）＋形状形变（4 条件→通用条件列·20 列→动态列元数据·09册 §6 已裁决族）＋写腿前端缺面＝07册 发现2 已裁决挂账（勿新增账） |

⑥死组申报不占行（§② 3 件）。**立档 1 行＝查询面前置门族未随迁（池② P4）→已实施候验（299 批摘池·回执 300·清册 P4 行随动＝dag 页签 ksny 预置当前月＋atb930 必录门双件）**。

## ⑤ 测试数据与隔离月

- PG 实测：tc01 **948 行**·ksny 值域 4 组（202610=867/202603=36/202601=41/空=4）＝**无 202612 行**（旧侧 ksny 预置 202612→查询面 0＝忠实 0 面·非查询失败）；jslb='2'（计算落库标记）=0 行（新侧计算 proc 未实弹过·07册 发现2 前端缺面自洽旁证）。
- 同步表口径：TC01 在同步族（写两次同步间被覆盖）；夹具候选＝按 ksny='202610' 查询对拍（同步窗口前后 totalCount 差）。
- 隔离月：前置门族施工候裁勿径改（若采认＝dag 页签加 ksny 预置＋atb930 必录校验·与 hcc P3 预置族同批）；计算写腿勿在探针实弹（写键不点纪律·且 proc 前 DELETE 语义危险）。

## ⑥ 人工复测（probe211·219 批）

- **verdict=true**（work/probe211_live.json＋tddag_live.png＋new8080_dag_live.png·**计算键全不点**·查询键只读点击）：
  - 旧 8091 tddag（/lemis/pages/ 真路径·无自动查询 safe）：3 键 visible=true 实拍（计算/查询/重置）＋条件 4 label verbatim（结算单元主键/计算年月/姓名/公民身份号码）＋**ksny 预置 202612 截图铁证**（dijit 值域 DOM 不可读〔217 课〕·截图为准·tddag_live.png 计算年月输入框 202612 可视）＋**点击查询→「提示信息：请校验必录项!」对话框实拍**（＝js:49-51 必录门运行时实证·结算单元主键黄底必录态）＋foot「本页共0条记录 共0条记录」（0 面忠实·PG tc01 无 202612 行对拍）＋**doQueryTab1 typeof=undefined**（js:38 死引用运行时坐实）＋pageerrors 0（物理点击成功无遮罩）。
  - 新 8080 ?tab=query&sub=dag：深链接直达→自动查询 total=**948** rows=10（全量面＝前置门族行集差实证）＋页签「险金计算器查询」＋pageerrors 0。
- 三层存活性核查：宿主页三层全过（①connect 5 组全活·②3 键全可见·③REQ 通路 XML/registry 双在＋proc 通道 02册 §13/07册 链A 双锚）。
- 双副本 td/d/ IDENTICAL 0 diff；错配专条：td/d/ag/ grep `tddaf|tddae|tddab|td/d/af|td/d/ae` 零命中 ✓＋两目录 grep `azaa|azab|tdaa` 零命中 ✓。

## ⑦ R 核销

| R | 盘点表锚 | 判 | 回源实锚 |
|---|---|---|---|
| R210 | 盘点表 :221「查询面全图(09)｜:43｜一致（通路）/页签语义错挂（发现 5）→已裁决落地（152：label 更名「险金计算器查询」+note 勘正摘「未入册」）｜到账批次查询(dag)｜结合部｜批1」 | **两段式两半各自亲验·亲验保留** | ①「一致（通路）」半＝09册 :43 表行22 verbatim 回源（tc01Store_1→TC01〔tc01Store_1.ds.js :17 亲读〕＋REQ-1ad4d531…〔tddag_cont.js :55 cat -n 亲读·与 07册 链A 证③同码〕）＋新侧同号直用亲读（query.js :59＋registry :2496-2504 同 store 清单同 type=Q）＝**通路半亲验成立**；②「已裁决落地」半＝**152 裁决落地面新侧现文亲验**：query.js :58 label=「险金计算器查询」verbatim＋:58 note「页名按旧登记「险金计算器」更正, 09册裁决②; 原「到账批次查询」系页名错挂」verbatim（「未入册」字样已摘＝152 勘正落地在文）＋probe211 页签实拍「险金计算器查询」＝**落地半亲验成立**；判「一致（通路）/已裁决落地」**维持**（真缺口＝前置门族另立不翻锚·R210 锚真≠行为全覆盖同 R199 口径） |
| R122 | 盘点表 :133「发票域(06)｜:133｜一致（导入路）；写面无实弹（发现 9）｜发票族页面实弹 7/7：FP-01~07（卷50:8-14）｜结合部｜批1」 | **错吸裁定申报（不硬核·候裁）** | ①母锚回源＝06-发票域链.md :133 表行19（发票族 FP-01~07 实弹·e2e 发票导入路）——**发票域与 td/d/ag/ 到账批次查询页面域无涉**（domain 判读：发票族册批=06 卷·FP- 前缀族；tddag=险金计算器·TC01）；②双侧 grep 坐实：td/d/ag/ 全目录 grep `发票|FP-` **零命中**（219 批两跑一致）＋错配三组 grep `tddaf|tddae|tddab|azaa|azab|tdaa` 全零 ✓；③worklist 自身矛盾佐证：位 34 `n:1` 与 `rns:["R122","R210"]` 两项自相矛盾（n:1 恰=仅 R210 真账）；④裁定＝**R122 不在本册硬核·回执申报错吸候裁**（R 号归属争议以盘点表原文行＋旧源调用面为唯一裁决锚·185 先例；候裁去向：改挂发票族册批 or worklist 位 34 勘正摘除 R122）·**R210 单行核销照常已落** |

## ⑧ 候裁

1. 池② P4 查询面前置门族立档行排期（ksny 预置＋atb930 必录门并案·与 hcc P3 预置族同批施工候裁·勿径改）。
2. R122 错吸裁定（§⑦4：改挂发票族册批 or worklist 位 34 勘正摘除·候指导方裁）。
3. ⑤族追认（进页自动查询形制＋形状形变已裁决族·候追认不入新账）。
4. 02册 §13 行漂 3 处归对账批（js:12-32→实 :24-47／js:34-46→实 :48-59／js:48-51→实 :61-64·cat -n 机械钉·**表格行内锚非表格行号漂**＝02册 :283-286 三行）。
5. 基础版v1.0.md「48 列网格」口径注记（=TC01 表 48 列·页面实挂 20 列·两口径如实记·候归对账批）。
6. probe211 GRID_JS 修面申报（o①）：d_dataTr 选择器生效（tddag d=4）＋FOOT primary 口径落实（0 面以 foot+截图双证）。
