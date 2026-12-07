# I050-tdhb 公积金基数上下限调整查询（B1 第 34 份·217 批）

> 项定位：旧 td/h/b/tdhb_cont.jsp（公积金基数上下限调整查询·09-查询面全图.md :22 表行1＝R194 母锚）｜新工作台「查询与事项」hb 页签（query.js :14-15）。
> 判定：**已接（查询腿 REQ 同号直用·查询通路承诺本体亲读入册）**——①查询腿 `REQ-1c36fc32ec824b039886c2e3063a1ca5` 同号直用（旧 tdhb_cont.js :16 实挂→新 query.js :15·registry 同码同 store 清单〔tc0aStore, tc0aStore_1〕）；**同 store＋同条件→同结果行承诺＝QueryExecutor.kt :10-11 亲读**（「服务端语义保真——同 store + 同过滤条件 + 同分页 → 同结果行」verbatim·实现三要素：store 候选链 Gateway :114-118〔hb 码无中段→落 spec.stores[0]=tc0aStore＝旧主网格同名〕＋过滤白名单 QueryExecutor :39/:136-152＋分页 :117-122）。×真缺口＝**列 label 词典漂移 5 列**（池④弱 P3 立档·候裁）。×有意差异＝排序 atc0a0 asc→aae036 desc（09册 :285 行4 裁决在案）＋**非 leader 查询必坏 bug 新侧无**（＝修复·09册 :289 行8 有意差异·**probe210 运行时实证旧侧 TypeError**）＋进页自动查询形制（旧手点/新自动·09册 :297 行16 工作台化口径延伸）＋导出未接（09册 :294 行13 全域挂账·不立档）。×形状形变＝逐字段表单 8 条件→通用条件列超集＋固定 22 列→动态列默认前 12（09册 §6 行6/行12 已裁决）。
> ③.9 计数：①1④1⑤1＝**3 行**（⑥死组申报不占行·立档 1）。

## ① 项定位（三证）

- 旧：td/h/b/ 4 件＝tdhb_cont.jsp（135 行）＋tdhb_cont.js（29 行）＋tc0aStore.ds.js（条件 form store）＋tc0aStore_1.ds.js（主网格 store·两 ds rowSetName 同 `…baseDB.T.TC0A` :17）＋服务端 XML 3 件（applicationContext-tdhb_cont.jsp.xml＋两 datastore.xml）。菜单登记：角色清单/派遣前台.md :866「人才派遣管理 › 统计查询 › 公积金基数上下限调整查询」＋:868 页面路径＋:870 健康度 ✅(卷51)＋:874-879 条件 8 字段/按键 2/REQ 行。09册 :22 表行1（tc0aStore_1→TC0A＋REQ＋tdhb_cont.js:16）＝R194 母锚 verbatim 吻合。
- 新：query.js :14-15 hb 页签（`{key:"hb", label:"公积金基数上下限", page:"公积金上下限 tdhb_cont", sort:"aae036", q:"REQ-1c36fc32…"}`·无 store pin——两 store 同表 TC0A 无需 pin·候选链落 tc0aStore）＋00b-新系统菜单索引.md :73（已接·R194/R213·一多对一）＋00-总表 :104（判定列本批键级精化·册文件本批补卷〔原悬空链接〕）。
- 双副本：td/h/ 全目录（b/＋cc/ 两页合并核验）`diff -rq` **IDENTICAL 0 diff**（lemis/pages↔pages 部署双份·217 批实测）。

## ② 旧系统全链（按键级·三层存活性核查）

### 宿主页 2 键（全活·无写键·无页签·无隐藏键）

| 键 id | label | 通道 | 三层判定 | file:line |
|---|---|---|---|---|
| btn_query | 查询 | dojo.connect→doQuery→tc0aStore_1.setInteraction("REQ-1c36fc32…")→query | ①活 :3 ②可见 ③过（XML :10-14 type=Q→LemisBusinessMgrPoJo.query） | jsp:95；js:3/:7-20/:16 |
| btn_reset | 重置 | dojo.connect→resetForm（纯前端：RS reset＋addRow＋form bind＋网格清空 :21-29） | ①活 :4 ②可见 ③过 | jsp:96；js:4/:21-29 |

网格 toolbar（jsp:127 `individual="true" paging="1" export="1"`）＝unieap 框架级翻页/导出件非页面自定义键；导出新侧未接（09册 :294 行13 全域挂账）。

### page_init 段（js:1-6 逐行）

connect 清单仅 2 组（btn_query/btn_reset）均活；**:5 只调 resetForm＝无自动查询**（:26 `grid_1.getBinding().setDataStore(null)` 进页网格空·probe safe 无自动查询形·probe210 实拍 rows=0）；debugger 零。

### doQuery :7-20 逐行（**非 leader 死分支运行时实证**）

- **:8-9 非 leader 分支＝`getDS("v_tb9aStore_1").setCondition(getDS("v_tb9aStore").createCondition("form_1"," aae011= '"+getUserInfo()["aae011"]+"' "))`——本页 ds 仅 tc0aStore/tc0aStore_1 两件·v_tb9aStore 族文件不存在→getDS undefined→TypeError 必抛＝「非领导查询必坏」**（05-统计查询.md :179 静态判词＋**probe210 运行时双证**：jiaq 点查询即抛 `Cannot read properties of undefined (reading 'setCondition')`·网格保持 0 行）。isLeader 定义 common.js :2669-2678（SYS_ORG_USER_EXT_LEMIS.isleader=='1'）。
- :11 leader 分支才挂 tc0aStore（form_1 条件）；:13-16 useTableAlias(false)＋pageSize 10＋setOrder("atc0a0 asc")＋setInteraction REQ；:17-19 query 回填 grid_1。

### 条件域 8 字段（form_1 binding tc0aStore·jsp:26）

| label（逐字） | 字段 | 控件/操作 | 锚 jsp |
|---|---|---|---|
| 经办日期从 | aae036 | sqlopera `>=`（jsid_aae036_b） | :39/:42 |
| 至 | aae036_1 | sqlopera `<+`（jsid_aae036_e） | :45/:48 |
| 审核标识 | aae114 | codelist lemis_codelist_aae114 | :51/:54 |
| 基数调整年月 | aae002 | 直拼 | :59/:62 |
| 结算单元名称 | atb931 | sqlopera `like` | :65/:68 |
| 姓名 | aac003 | 直拼 | :73/:76 |
| 公民身份号码 | aac002 | 直拼 | :79/:82 |
| 是否补缴 | atc0a1 | codelist lemis_codelist_atc0a1 | :85/:88 |

QuickSearch：本页不用（td/h/b/ grep 零命中＋QuickSearchConfig.xml grep tdhb|tc0a|TC0A 零命中）。角色清单 :874/基础版v1.0.md :1502 逐字同上（三证互洽）。

### 网格 22 列（grid_1 binding tc0aStore_1·jsp:100）

fixed 5（jsp:102-106）：aac003 姓名/aac002 公民身份号码/atb931 结算单元名称（codelist **lemis_codelist_atb991**＝错挂异象）/aae114 审核标识/aae113 审核意见说明；header 17（jsp:109-125）：aae002 基数调整年月（codelist **lemis_codelist_atb992**＝错挂异象）/atc905 工资基数/aaa303 原公积金缴费基数/aaa303_1 调整后公积金缴费基数/atc0a1 是否补缴（codelist **lemis_codelist_dstatus**＝错挂异象）/atc0a2 补缴开始年月/atc0a3 补缴结束年月/atb90s_dw 单位缴存比例%/atb90s_gr 个人缴存比例%/abp00d 单位月缴存额/abp00e 个人月缴存额/abp00c 月缴存总额/aaa031 险金户头名称/aae119 审核人/aae136 审核日期/aae019 经办人/aae036 经办日期。两 ds 微差：tc0aStore.ds.js :207 aae036 label「经办日期从」＋独有 aae036_1「至」（:292-300）＝条件/网格镜像标签对（I066 册同族口径）。

### 后端链

XML（applicationContext-tdhb_cont.jsp.xml）:5 bean name=`/lemis/pages/td/h/b/tdhb_cont.jsp`；:10 code=REQ-1c36fc32…；:12 type=Q；:13 bean=LemisBusinessMgrPoJo；:14 method=query；:17 metadata_validate=true；:25-29 datastores=[tc0aStore, tc0aStore_1]。通用查询走 PojoMgr.query 无本页专用 servlet（09册 :12 通路总图判词与本 XML 实文一致）。新侧同号直用：interactions.json :3193-3203 同码同 store 清单同 type=Q。

### ⑥死组申报（不占行）

1. js:27-28 两行注释死 setValue（默认当日区间弃用）。
2. js:8-9 非 leader 运行时死分支（getDS undefined 必抛＝本页真缺陷面·新侧无此分支＝有意差异修复面·probe210 TypeError 实证）。
3. jsp:99 TitlePane title=「**发票列表**」错挂（公积金页挂发票标题·复制 tdhcc/tdhdd 族模板残留·**probe210 可视实拍**）。
4. jsp:104/:109/:113 codelist 错挂 3 处（atb931→atb991/aae002→atb992/atc0a1→dstatus＝码表复用异象·静态无从判定旧侧是否有意·如实登记）。

## ③ 新系统全链（query.js hb 页签＋QueryExecutor）

| 键 | label | 端点/通道 | file:line |
|---|---|---|---|
| 查询 | 查询（wb-dsf-tip 包裹） | GET REQ-1c36fc32…（page/pageSize/快捷条件/sort/__f{i}） | query.js:227（hb TAB :14-15） |
| 清条件 | 清条件 | 纯前端 reset | query.js:229 |
| 字段(n/m) | 动态列勾选面板（全选/默认前12列·localStorage wb.qcols.） | 纯前端 | query.js:232-236（d41eef3 标准件） |
| 高级条件 | __f{i} 组合行（且/或/加一行/清空/按组合查询/导出条件/导入条件/删） | GET 同码＋__f 串 | query.js:249-275（12c2fb2/531e528 标准件） |
| wb-pager | 翻页件 | page/pageSize | query.js:291-293（2d663c2 标准件） |

**查询通路承诺本体（QueryExecutor.kt :10-11 verbatim·217 批亲读）**：
```
 * 协议决策（docs/xa-module-spec.md §5）：新前端不使用旧 unieap JS 框架，
 * 线格式重新设计为 JSON；服务端语义保真——同 store + 同过滤条件 + 同分页 → 同结果行。
```
三要素实现：①同 store＝InteractionGatewayController :62 registry.resolve→:68 首个有 xa-metadata 的 store（hb 码 32 位哈希无中段→:107-108 storeOf 空→:114-118 落 spec.stores[0]=**tc0aStore**＝旧主网格同名·xa-metadata.json :123512 tc0aStore→TC0A/:123137 tc0aStore_1→TC0A）；②同过滤＝QueryExecutor :38-115 等值/__like/__in·__nin/__f{i}＋列名元数据白名单 :39＋jdbcType 分型绑定 :136-152；③同分页＝:117-122 page/pageSize 默认 10 上限 200。响应 store/table/cols/rows/totalCount（Gateway :72-83）。

**probe210 新侧实弹**：?tab=query&sub=hb 深链接直达→进页自动查询 **total=842·rows=10**（＝PG tc0a 全量 842·totalCount 通路实弹）·页签「公积金基数上下限」在册·pageerrors 0。

## ④ 覆盖判定与计数（③.9）

| # | 类 | 内容 |
|---|---|---|
| 1 | ① | 查询腿 REQ-1c36fc32… 同号直用（js:16↔query.js :15·同 store 清单同 type=Q·store 候选链落 tc0aStore＝旧主网格同名）＋承诺本体 QueryExecutor :10-11 亲读入册＋probe210 双侧实弹（旧 leader 面未实弹见⑥注·新 842 行） |
| 2 | ④ | **列 label 词典漂移 5 列**（aaa303「原公积金缴费基数」→「公积金缴费基数」:134／aaa303_1「调整后公积金缴费基数」→「公积金单位申报缴费基数」:136／atc905「工资基数」→「转正劳动报酬」:1228＝**语境错挂真缺陷面**／aae002「基数调整年月」→「业务年月」:416／aae114「审核标识」→「审核标记」:477·field-zh.js 全域词典非本页专属·词典精化候裁）→池④弱 P3 |
| 3 | ⑤ | 有意差异族 4 件如实记：排序 atc0a0 asc→aae036 desc（09册 :285 行4 裁决在案）＋非 leader 必坏 bug 新侧无（＝修复·:289 行8）＋进页自动查询形制（旧手点/新自动·:297 行16 工作台化延伸）＋导出未接（:294 行13 全域挂账·不立档） |

⑥死组申报不占行（§② 4 件）。**立档 1 行**（池④弱 P3）。

## ⑤ 测试数据与隔离月

- PG 实测：tc0a **842 行**（＝09册 :64「实弹 842 行」同值）；aae114 分布 '0'=834/'1'=8（审核通过仅 8 行）；aae002 区间 202107~202609；atc0a1='1'（补缴行）832（98.8%）。
- 同步表口径：TC0A 在同步族（写两次同步间窗口＋probe 标记隔离）。夹具候选=按 aae002='202609' 查询对拍（同步窗口前后 totalCount 差=同步增量面）。
- 隔离月：非 leader 必坏 bug 系旧侧缺陷不修复不补面（新侧已无）；列 label 词典精化候 P3 施工批随批改 field-zh.js 或页签级覆写（候裁）。

## ⑥ 人工复测（probe210·217 批）

- **verdict=true**（work/probe210_live.json＋tdhb_live.png＋new8080_hb_live.png·写键全不点〔本页无写键〕·查询键只读点击）：
  - 旧 8091 tdhb（/lemis/pages/ 真路径·无自动查询 safe）：键 label 实拍（查询/重置 visible=true）＋条件 8 label 全 verbatim（经办日期从/至/审核标识/基数调整年月/结算单元名称/姓名/公民身份号码/是否补缴）＋typeof page_init/doQuery/resetForm function（doReset undefined＝本页无此函数如实记）＋进页网格 0 行实拍＋**「发票列表」TitlePane 错挂可视实拍**＋**点击查询→pageerror `Cannot read properties of undefined (reading 'setCondition')`＝js:8-9 非 leader 死分支运行时实证**（探针登录 jiaq 非 leader·网格保持 0 行·05册 :179「非领导查询必坏」静态判词＋本批运行时双证·旧侧真缺陷面非环境 artifact）；leader 面未实弹（探针身份所限·如实记）。
  - 新 8080 ?tab=query&sub=hb：深链接直达→自动查询 total=**842** rows=10（＝PG 全量·REQ 通路实弹）＋页签「公积金基数上下限」＋「字段(12/42)」面板（42=TC0A 元数据列数·动态列标准件）·pageerrors 0。
  - 环境面注记：首跑经 /pages/ 镜像路径装载报 -30010「未配置该页面Spring Bean」＝本地重放通道 artifact（209 课同族·bean 注册名 /lemis/pages/…）→改真路径后消解·非旧码缺陷。
- 双副本 td/h/ IDENTICAL 0 diff。

## ⑦ R 核销

| R | 盘点表锚 | 判 | 回源实锚 |
|---|---|---|---|
| R194 | 盘点表 :205「查询面全图(09)｜:22｜一致｜公积金基数上下限(hb)｜结合部｜批1」 | **亲验保留** | 一致行复核盘点表.md :205 verbatim→09-查询面全图.md :22 表行1 verbatim（td/h/b/tdhb＋tc0aStore_1→TC0A〔tc0aStore_1.ds.js:17 亲读〕＋REQ-1c36fc32…（tdhb_cont.js:16 亲读）＋tc0aStore/TC0A 同表异 store 名）＝本册 P1 母锚；**两元第二元**：行内两锚（store/REQ）tdhb 域实文亲核吻合＋错配专条：td/h/b/ grep `hcc` 零命中 ✓（hcc 系 tdhcc 册专属·未互吸） |
| R213 | 盘点表 :224「查询面全图(09)｜:282｜一致（同 store+同条件→同结果行承诺，QueryExecutor.kt:10-11）｜查询通路｜结合部｜批1」 | **亲验保留＋承诺本体亲读** | 09册 :282 §6 行1 verbatim（cont.js setInteraction→PojoMgr.query〔XML :10-14 type=Q/query 亲读〕↔GET /interaction→QueryExecutor〔api.js/Gateway〕）＝本册 P1/P3 母锚；**217 批增量＝承诺本体亲读**：QueryExecutor.kt :10-11 verbatim 入册（§③）＋三要素实现面（store 候选链/过滤白名单/分页）逐条核＋probe210 新侧 842 行 totalCount 实弹＝「同 store+同条件→同结果行」通路验证；判「一致」维持 |

## ⑧ 候裁

1. 池④弱 P3 列 label 词典漂移 5 列补面排期（候指导方裁·与 I118 P3/I093 P4 同族批；atc905 语境错挂系真缺陷面优先级建议高·精化方式=field-zh.js 全域 or hb 页签级覆写候裁）。
2. ⑤族 4 件追认（09册 §6 已裁决项本册如实记·候追认不入新账）。
3. 进页自动查询形制差（旧手点/新自动）＝09册 :297 行16 是否补登记 hcc/hb 两签明细（候裁·工作台化口径延伸）。
4. 09册 :297 深链接行锚漂（「query.js:178-183」→实 :195-200 onMountedAll·12c2fb2 后行漂）＋09册 :285 行4/:78「V_TB98 回落主键升序」过期注记（hcc 已配 sort aae002·12c2fb2）→归对账批（与 I043 册 §⑧4 同批）。
5. probe210 grid rows DOM 计数选择器未命中（rows=0 系选择器面非数据面·截图/底栏 total 为准）＝探针器微瑕如实记·候下批修 GRID_JS 选择器。
