# I043-tdhcc 费用垫付查询（B1 第 35 份·217 批）

> 项定位：旧 td/h/cc/tdhcc_cont.jsp（费用垫付查询·09-查询面全图.md :24 表行3＝R196 母锚）｜新工作台「查询与事项」hcc 页签（query.js :18-19）。
> 判定：**已接（查询腿 REQ 同号直用）×R215「bug 等效·偶然一致」判词亲读复核成立**（两半证据链独立成段见下）——①查询腿 `REQ-273ac97ffe6c4f8c9f734dac951954a9` 同号直用（旧 tdhcc_cont.js :17 实挂→新 query.js :19·interactions.json 同码同 store 清单〔v_tb98Store, v_tb98Store_1〕·候选链落 v_tb98Store＝旧主网格同名）。×真缺口＝**hcc dstatus 预置缺口**（旧 js:7 `jsid_dstatus.setValue("1")` 预置→旧首查即数据状态='1' 过滤面；新 query.js :18-19 无 preset（hdd :20-21/lx 有 preset 而 hcc 无）→新首查=全量 995 vs 旧同款口径 959（PG）；09册 :292 行11 dstatus 预置签清单漏列第三签·池④弱 P3 立档候裁）。×有意差异＝权限过滤（旧 bug 失效=全员可见 vs 新通道无过滤=全员可见·**R215 判词维持**·A18 挂账）＋排序 tb98_aae036 desc→aae002 desc（09册 :285 行4）＋导出未接（:294 行13）＋进页自动查询形制（旧手点/新自动）。×判词行锚勘正申报 4 处（判词不动行号带正·归对账批·§⑧4）。〔299 批回执 300：P3 dstatus 预置（220 勘误改挂池②行）已实施摘池〕
> ③.9 计数：①1④1⑤1＝**3 行**（⑥死组申报不占行·立档 1）。

## ① 项定位（三证）

- 旧：td/h/cc/ 4 件＝tdhcc_cont.jsp（头注「导出时间:2021-06-10 导出人:李鑫」:1-4）＋tdhcc_cont.js（27 行·仅 page_init/doQuery/doReset 三函数）＋v_tb98Store.ds.js（主网格 store·rowSetName `…baseDB.V.V_TB98` :17·pageSize 10 :15·32 列元数据）＋v_tb98Store_1.ds.js（条件 form store·33 列＝主 store＋tb98_aae036_1「至」copyfrom :260-268）＋服务端 XML（applicationContext-tdhcc_cont.jsp.xml＋两 datastore.xml·:27-28 ref）。05-统计查询.md :92（页面）/:96-97（无写键＋权限过滤失效判词）。09册 :24 表行3（v_tb98Store→V_TB98＋REQ-273ac97f…＋tdhcc_cont.js:17）＝R196 母锚 verbatim 吻合。
- 新：query.js :18-19 hcc 页签（`{key:"hcc", label:"费用垫付查询", page:"财务管理 tdhcc_cont", note:"V_TB98 垫付视图(SERVICE)", sort:"aae002", q:"REQ-273ac97f…"}`·无 preset 无 store pin）＋00b-新系统菜单索引.md :75（已接·R196/R215）＋00-总表 :97（判定列本批键级精化·册文件本批补卷〔原悬空链接〕）。V_TB98 实体 30 列（rcpq-entity V_TB98.kt :10-11 @Table·:94-95 ZZZ011）。
- 双副本：td/h/ 全目录 diff -rq IDENTICAL 0 diff（217 批·与 I050 合并核验）。

## ② R215 判词本体复核（「bug 等效」＋「偶然一致」两半·旧源实文亲读·217 批独立段）

### 复核一：旧侧失效机理（tdhcc_cont.js :9-21 逐行亲读）

```
:9  function doQuery(){
:10   if(!isLeader()){
:11     getDS("v_tb98Store").setCondition(getDS("v_tb98Store_1").createCondition("form_1"," zzz011= '"+getUserInfo()["aae011"]+"' order by aae036 desc"));
:12   }else{
:13     getDS("v_tb98Store").setCondition(getDS("v_tb98Store_1").createCondition("form_1","  order by aae036 desc"));
:14   }
:15   getDS("v_tb98Store").setCondition(getDS("v_tb98Store_1").createCondition("form_1"));   ← 失效本体
:16   getDS("v_tb98Store").setOrder("tb98_aae036 desc");
:17   getDS("v_tb98Store").setInteraction("REQ-273ac97ffe6c4f8c9f734dac951954a9");
:18   getDS("v_tb98Store").query(function(){ grid_1.getBinding().setDataStore(getDS("v_tb98Store")); });
```
**失效本体＝:15**——非 leader 分支 :11 拼好的 `zzz011='<本人 aae011>'` 权限条件在 :15 被无条件第二次 setCondition（不在 if/else 内）整体覆盖为仅含 form_1 表单条件·故 leader/非 leader 两分支结果全部作废→全员可见。zzz011 列在 V_TB98 存在（v_tb98Store.ds.js :220-227·dataType 12 precision 20·无 label）＝本意作经办人权限过滤列。**写坏意图证（同族对照）**：同款双 setCondition 结构在 tdhdd 页被修正过——tdhdd_cont.js :14（非 leader `aae011='...'` 过滤）后同款无条件覆盖行在 **:18 被注释掉**（`// getDS("v_tb99Store").setCondition(...)`）＝可证 :15 系本意要过滤而未删的 bug（05-统计查询.md :97 [代码级] 同判·其括注 tdhdd_cont.js「:29」系行漂·实 :18）。权限主体＝经办人级（common.js :2669-2678 isLeader＋Util.js :46-57 getUserInfo aae011）非角色级。旧服务端 LemisBusinessMgrPoJo 系 WAR class 旧仓无源码（find 0 命中·如实记）→旧侧服务端是否有额外过滤不可直接证伪·判词依据＝旧 XML :16 filter=true 无权限 filter bean＋:17 metadata_validate＋前端构造＋05卷 [代码级] 判·可信度中高。

### 复核二：新侧等效面（query.js＋Gateway＋QueryExecutor 逐层亲读）

query.js :18-19 hcc 无 preset 无用户参数；发送面 :86-113 全为请求串透传；网关 InteractionGatewayController :57-71 dispatch 仅 @RequestParam params 透传→queryExecutor.query（:71）；执行器 QueryExecutor.kt :49-84 参数循环只认 page/pageSize/sort/order/__join/__f{i}/__in/__nin/__like/白名单等值列·:102 whereSql 仅由这些构成·**全文件无任何取当前登录用户/角色/session 的隐含过滤**＝新侧「全员可见」系通用查询通道设计态（非 bug）。

### 复核三：两半各自成立（判词合成结构）

- **「bug 等效」半**＝旧侧全员可见是缺陷态产物（设计意图 :10-14 在→被 :15 覆盖失效→tdhdd 同族已修对照→05卷同判）；新侧全员可见是设计态（A18「查询面权限过滤全域未随迁」有意差异总账 :39 挂账＋C2「查询域用户过滤机制」候二阶段 :97）。判词取「等效」指**结果行集等效**·不指成因同（旧=bug·新=设计）。
- **「偶然一致」半**＝两机制互不相涉（旧 unieap setCondition+PojoMgr.query vs 新 GET /interaction→QueryExecutor JDBC 参数绑定）；**若旧侧 bug 被修**（tdhdd 式注释 :15）旧侧行集立刻收窄为本人 zzz011 值域而新侧不变——「一致」随旧侧任一修复即消失＝偶然。
- 两层并存注记：09册 :290 行9 对实际行为（bug 态 vs 无过滤）判「一致（bug 等效）」·:295 行14 对设计意图判「有意差异」（9 签族）——R215 判词正是这两层的合成·**复核结论＝判词成立维持**。

### 复核四：同数据复算（逐值加倍口径·豁免列仅序列＋时间）

- PG rainbow_rcpq 实查：V_TB98 **995 行**（基表 tb98 1012·视图 join 后少 17）；atb980（垫付流水号主键）min=1 max=3523·995 distinct（跳号）；dstatus '1'=959/'-1'=36；aae114 '1'=946/'0'=49；**zzz011 权限字段 16 值域**（liuy 299/jiaq 247/zhangyy 211/yangww 68/zhengwq 39/wanghb 36/zhanglh 22/lichzh 19/zhangyy1 13/max 11/wangwz 8/louy 7/余 4 值 24 行）；tb98_aae019 经办人 16 值（刘悦 277/贾悫 250/孙梦瑶 202/刘晓澄 70/张立会 49/王海斌 25/李成志 24/郑文琦 17/余 8 值）。
- 对拍口径（隔离月）：R215 判「全员可见」→任意登录用户两侧首查行数应相等；逐值加倍比 **zzz011 分组 16 组计数逐值相等矩阵**＋全字段逐值相等；豁免列仅两类＝序列（atb980 及派生序）＋时间（tb98_aae036/tb96_aae036/aae136）·其余 28 列逐值可比。
- probe210 实拍：新侧首查 total=**995**（无 preset 全量）vs 旧侧首查 foot「**共946条记录**」（dstatus='1' 预置过滤面·旧 .60 Oracle 快照库；PG 同口径 959——两库快照差如实记·各自 dstatus 口径自洽 995−36=959/946+差值系 .60 与 PG 快照时点差）＝**预置缺口差异实拍**。

## ③ 旧系统全链（按键级·三层存活性核查）

### 宿主页 2 键＋预置 1（全活·无写键·无页签）

| 键 id | label | 通道 | 三层判定 | file:line |
|---|---|---|---|---|
| btn_query | 查询 | dojo.connect→doQuery :9-21→setInteraction REQ-273ac97f… :17→query | ①活 :3 ②可见 ③过（XML :12-14 type=Q→LemisBusinessMgrPoJo.query） | jsp:82；js:3/:9-21 |
| btn_reset | 重置 | dojo.connect→doReset（form_1.reset＋RS reset＋网格回绑＋**dstatus 回 '1' :26**） | ①活 :4 ②可见 ③过 | jsp:83；js:4/:22-27 |
| （预置）jsid_dstatus | 数据状态='1' | page_init `jsid_dstatus.setValue("1")` :7 | ①活 ②运行时可视（probe210 截图实拍） ③过 | js:7；jsp:51/:54 |

setGridRowClickSelect(grid_1) :5＋setGridPagingSelectOne(grid_1) :6＝框架级行选/分页件。网格 toolbar export="1"（jsp:107）＝导出键旧活新未接（行13 挂账）。

### page_init 段（js:1-8）

connect 4 组（2 键＋行选＋分页）均活；预置 dstatus='1' :7；**无自动查询**（page_init 不调 query·进页网格空·probe safe 无自动查询形·probe210 grid_before rows=0 实拍）；debugger/console/TODO 全目录 0 命中。

### 条件域 6 字段（form_1 binding v_tb98Store_1·jsp:26）

| label（逐字） | 字段 | 控件/操作 | 锚 jsp |
|---|---|---|---|
| 经办日期起 | tb98_aae036 | renderType 直连·sqlopera `>=` | :39/:42 |
| 至 | tb98_aae036_1 | renderType tb98_aae036_1·sqlopera `<+` | :45/:48 |
| 数据状态 | dstatus | codelist lemis_codelist_dstatus（**预置 '1'**） | :51/:54 |
| 结算单元名称 | atb931 | sqlopera `like` | :59/:62 |
| 垫付项目 | atb982 | codelist lemis_codelist_atb982 | :65/:68 |
| 审核标识 | aae114 | codelist lemis_codelist_aae114 | :71/:74 |

QuickSearch：本页不用（grep uickSearch|configId 零命中·条件域 form+renderType 直连）。

### 网格 14 列（grid_1 binding v_tb98Store·jsp:88）

fixed 3（:90-92）：atb931（260px）/atb982（codelist）/atb981；header 11（:95-105）：dstatus/aae002/atc937/atb961/atb96z/tb98_aae013（200px）/aae114/tb98_aae019/tb98_aae036/aae119/aae136。store 元数据全 32 列（含不显示 atb980 主键/atb930/aab001/aab004/aaa030/aaa031/atb962-965/aae013/tb96_aae036/019/020/tb98_aae020/aae120/zzz011/tkey）。

### 后端链

XML :5 bean name=`/lemis/pages/td/h/cc/tdhcc_cont.jsp`；:10 code=REQ-273ac97f…；:11 name=tdhcc；:12 type=Q；:13 bean=LemisBusinessMgrPoJo；:14 method=query；:16 filter=true；:17 metadata_validate=true。新侧同号直用：interactions.json hcc 条目同码同 store 清单（stores 顺序即旧 JSP ds.js include 序·首候选 v_tb98Store＝旧主网格一致）。

### ⑥死组申报（不占行）

1. js:11/:13 两行 setCondition 写后即被 :15 覆盖＝**效果死码（bug 产物·R215 失效载体·非注释死）**——tdhdd 同款行已注释（tdhdd_cont.js :18）可对照。
2. 死键/debugger/console/TODO：0 命中（tdhdd 的 btn_query_fy 隐藏死键系彼页·本页无）。

## ④ 新系统全链（query.js hcc 页签）

| 键 | label | 端点/通道 | file:line |
|---|---|---|---|
| 查询 | 查询（wb-dsf-tip） | GET REQ-273ac97f… | query.js:227（hcc TAB :18-19） |
| 清条件 | 清条件 | 纯前端 | query.js:229 |
| 字段(n/m) | 动态列面板（probe210 实拍「字段(12/32)」＝32 列元数据） | 纯前端 | query.js:232-236 |
| 高级条件/wb-pager | 标准件 | 同 hb | query.js:249-293 |

**probe210 新侧实弹**：?tab=query&sub=hcc 深链接直达→自动查询 **total=995·rows=10**（＝PG V_TB98 全量·REQ 通路实弹·**无 preset 全量面与旧 946 差异实拍**）·页签「费用垫付查询」在册·pageerrors 0。

## ⑤ 覆盖判定与计数（③.9）

| # | 类 | 内容 |
|---|---|---|
| 1 | ① | 查询腿 REQ-273ac97f… 同号直用（js:17↔query.js :19·同 store 清单同 type=Q·候选链落 v_tb98Store）＋probe210 双侧实弹（旧 946 预置面/新 995 全量面·totalCount 通路） |
| 2 | ④ | **hcc dstatus 预置缺口**（旧 js:7 预置 '1'→首查即过滤面 959〔PG 口径〕；新 query.js :18-19 无 preset→首查全量 995·差 36 行=dstatus '-1' 集恰吻合；09册 :292 行11 预置签清单只列 hdd/lx＝漏列第三签·hdd :20-21 preset 先例在册→补面候裁）→池④弱 P3〔220 勘误批 o 改挂池②〕→**已实施候验**（299 批摘池·清册 P3 行随动＝hcc 页签 preset dstatus=1 挂 __fx·首查行集回旧形 995→959 面） |
| 3 | ⑤ | 有意差异族如实记：权限过滤（旧 bug 失效=全员 vs 新设计态无过滤=全员·R215 判词维持·A18/C2 挂账在案不新立）＋排序 tb98_aae036 desc→aae002 desc（09册 :285 行4·:78「回落主键升序」旧注已过期如实记）＋导出未接（:294 行13）＋进页自动查询形制（旧手点/新自动） |

⑥死组申报不占行（§③ 2 件）。**立档 1 行**（池④弱 P3）。

## ⑥ 测试数据与隔离月

- PG 实测：V_TB98 995 行（基表 tb98 1012）＋dstatus '1'=959/'-1'=36＋aae114 '1'=946＋zzz011 16 值域分布（§②复核四·对拍矩阵齐备）。同步表口径：V_TB98 视图＋tb98/tb96 基表在同步族。
- 隔离月对拍：任意两登录用户（如 jiaq/liuy）同条件首查 totalCount 应相等（=995）＝「全员可见」等效复算；P3 预置补面后首查应=959（dstatus='1'）＝与旧同值。

## ⑦ 人工复测（probe210·217 批）

- **verdict=true**（work/probe210_live.json＋tdhcc_live.png＋new8080_hcc_live.png·写键全不点〔本页无写键〕·查询键只读点击）：
  - 旧 8091 tdhcc（/lemis/pages/ 真路径·无自动查询 safe）：键 label 实拍（查询/重置 visible=true）＋**dstatus 预置 '1' 可视实拍**（截图「数据状态」下拉=1·DOM value 不可读系 dijit 值域·静态锚 js:7 双证）＋条件 6 label（经办日期起/至〔_customlabel 形制〕/数据状态/结算单元名称/垫付项目/审核标识）＋typeof page_init/doQuery/doReset function（resetForm undefined＝本页无此函数如实记）＋进页网格 0 行实拍＋**点击查询实弹＝网格 10 行真数据＋底栏「本页共10条记录 共946条记录」**（dstatus='1' 过滤面·行数据：吉林吉物业/吉林银行/省高法机关服务中心等·垫付项目=10·费用清单月 202611·经办人 张艳/刘悦·审核人 白云）＝**bug 等效运行时实证**（:15 覆盖后 dstatus 仍走 form 条件·查询无 TypeError 成功返回·全员可见面）。
  - 新 8080 ?tab=query&sub=hcc：深链接直达→自动查询 total=**995** rows=10（全量面）＋页签「费用垫付查询」＋「字段(12/32)」·pageerrors 0。
  - 环境面注记：首跑 -30010 artifact 同 I050 册 §⑥（真路径修正·非旧码缺陷）。
- 双副本 td/h/ IDENTICAL 0 diff。

## ⑧ R 核销

| R | 盘点表锚 | 判 | 回源实锚 |
|---|---|---|---|
| R196 | 盘点表 :207「查询面全图(09)｜:24｜一致｜费用垫付查询(hcc)｜结合部｜批1」 | **亲验保留** | 盘点表 :207 verbatim→09册 :24 表行3 verbatim（td/h/cc/tdhcc＋v_tb98Store→V_TB98〔v_tb98Store.ds.js:17 亲读〕＋REQ-273ac97f…（tdhcc_cont.js:17 亲读 setInteraction 同码）＋v_tb98Store/V_TB98）＝本册 P1 母锚；**两元第二元**：行内两锚 hcc 域实文亲核吻合＋错配专条：td/h/cc/ grep `tdhb\|公积金基数上下限` 零命中 ✓（hb 系 tdhb 册专属·未互吸） |
| R215 | 盘点表 :226「查询面全图(09)｜:290｜一致（bug 等效，偶然一致）｜hcc 权限过滤失效｜分支逻辑｜批2」 | **亲验保留＋判词本体复核成立**（§② 独立段·判词维持） | 09册 :290 行9 verbatim（「二次 setCondition 覆盖→全员可见（tdhcc_cont.js:11/:14）↔无过滤全员可见（同效）」）＝本册 P2/P3 母锚；**217 批增量＝判词两半亲读复核全成立**（§② 复核一~四：:15 失效本体亲读＋tdhdd :18 已修对照＋新侧 QueryExecutor 零隐含过滤＋「偶然」=修复即失效推演＋同数据 16 值域对拍矩阵）——**判词行锚勘正申报 4 处**（判词不动·行号带正归对账批）：09册 :290 行9「:11/:14」→实 **:11（拼过滤）/:15（覆盖）**（:14 系 else 收尾大括号）；09册 :76「:14 覆盖/:15 setOrder」→实 **:15/:16**；05册 :97 括注「tdhdd_cont.js:29」→实 **:18**；09册 :77 新锚「query.js:16-17」→实 **:18-19**（152 波行漂） |

## ⑨ 候裁

1. 池④弱 P3 dstatus 预置缺口补面（候指导方裁·方式=query.js :18-19 hcc 加 `preset:{col:"dstatus",val:"1"}`〔hdd :20-21 同款先例·「152, 用户可清」注记同款〕·补后新首查=959 与旧同值）。
2. R215 判词维持追认（两半复核成立·候指导方复核 §② 后采认）。
3. 判词行锚 4 处漂＋09册 :285 行4/:78「回落主键升序」过期注＋09册 :297 深链接行锚漂（同 I050 册 §⑧4）→归对账批。
4. 旧服务端 LemisBusinessMgrPoJo 无源码面（WAR class·服务端额外过滤不可直接证伪）＝考据边界如实记·候业务侧如有旧服务端日志/行为证据可补强（不阻塞判定·前端构造＋XML 配置已足）。
5. probe210 grid rows 选择器未命中（同 I050 册 §⑧5·截图/底栏为准）。
