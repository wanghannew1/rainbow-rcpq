# I022-tdgj 险金户信息——B1 第 54 份全键级（235 批·2026-12-08）

> worklist 位 53 `{"in":"I022","code":"tdgj","n":1,"title":"险金户信息维护","risk":"结合部","vols":["10"],"rns":["R224"]}`
> **判定＝已接（①1⑤1＝2 行·立档 0）**·R224 判词域＝查询＋保存双腿通路（旧 27 行极简卷·td/d/ 46 卷极简系同族）·新侧＝approval.js GRIDS 族 tdgj 页签（:51-:54 配置驱动＋saveG :110-118 消费）
> **title 出入第三例申报候裁勿径改**（§⑨ 四证段·rns ["R224"] 不动·worklist title 不动·照位 48/49 先例）

## ① 判定证据链（双腿同号直用已接面）

- **旧双腿**：tdgj_cont.js 27 行全卷亲读——page_init :2-14〔:5 connect jsid_save→doSave＋:7 PagingManager onPagingModified 置空函数（如实记不占行）＋:9 reset＋:10 `getDS("aa03Store").setInteraction("REQ-b073b826…")`＋:11 aa03Store.query()＝**进页自动查询全量 4 行**〕；doSave :16-27〔:19 `setInteraction("REQ-bbfe0e46…")`（update）＋:23「保存成功!」〕。母锚 10册 :38 行 14 verbatim「14 ｜险金户信息(tdgj)｜td/g/j/tdgj｜险金户信息维护（审批.md:268…）｜aa03Store→AA03（aa03Store.ds.js:17）｜REQ-b073b826…（:10）／REQ-bbfe0e46…（:19）｜aa03Store/AA03｜一致｜」——两 REQ 锚 :10/:19 亲读恰合。
- **ds 三证**：aa03Store.ds.js :17 rowSetName AA03（旧侧）。
- **新双腿已接（GRIDS 配置驱动）**：approval.js :51-:54 tdgj GRIDS 项亲读——`label: "险金户信息"`＋`area: "险金户头信息"`＋`note: "AA03 四列(户头名/社保账号/公积金账号)，保存=REQ update; 卷 27 实测"`＋g 配置 `{store:"aa03Store", q:"REQ-b073b82638ac4c27b2a6906fa12155dd", save:"REQ-bbfe0e465bbb4b0c8b5f31b90529b2ce", pk:"aaa030", cols:[aaa031,aaa032,aaa033]}`——**q/save 双码各归恰合**：查询腿＝REQ-b073b826↔旧 :10·保存腿＝REQ-bbfe0e46↔旧 :19。
- **save 消费逻辑亲读**：saveG :110-118 `const g=GRIDS[cur]; if(!g.save) return warning("该页无保存通道(只读)"); …api.interaction(g.save,{rows:[row],aae011:…})`＝**保存键在网**（tdgj 配 save≠空→有保存通道·rows 整行传·UpdateExecutor 元数据白名单〔头注释 :1-:14 verbatim〕）＋loadG/pickG/newG 消费 g.q/g.pk。
- **registry 双码卡片**：REQ-b073b82638ac4c27b2a6906fa12155dd＝**query**·REQ-bbfe0e465bbb4b0c8b5f31b90529b2ce＝**update**——两码全在册·新前端消费面 grep＝approval.js :53/:54 各 1 处实挂（**零零备码**·与 I023 三写码备而缺、I032 一码备而缺全异）。
- **probe219 运行时铁证**：URL verbatim `/interaction/REQ-b073b826…?store=aa03Store&page=1&pageSize=10`（点击 #tab-tdgj·reqs 在网）＋保存键红线不点（probe 只证键在网·写操作不实弹）。
- **API 直击**：`/interaction/REQ-b073b826…?store=aa03Store&page=1&pageSize=1` → routedTo=LemisBusinessMgrPoJo.query·store=aa03Store·**table=AA03**·cols_n=4·rows_n=1·**total=4**——恰合 10册 :38「4 行」旧口径（卷 27 实测同源）。
- **PG 实测**：aa03=4。

## ② R224 亲读段（判词纯一致·判词域双腿维持）

- 盘点表 :235 verbatim `| R224 | 审批域(10) | :38 | 一致 | 险金户信息(tdgj) | 结合部 | 批1 |`——判词行本体无分域注·判词域＝查询＋保存双腿通路（10册 :38 母锚两 REQ＋ds 三证恰合·本批两半亲读维持）。
- 判词域外如实分记（同 R007/R212/R200 口径）：承载形变（rowEdit 行内编辑→表单编辑）＋行序形变＋列头形制→§⑤1 形制注·不立档。

## ③ 双 REQ 甄别段（235 单义务）

- registry 两码 method 亲读如上（query/update 各一）·旧 :5 save connect 与 :19 REQ-bbfe0e46 挂接、:10 REQ-b073b826 进页挂接——**码-键-函数三向恰合**：REQ-b073b826 系查询腿（进页即查全量）·REQ-bbfe0e46 系保存腿（jsid_save 键→doSave）。
- 新侧甄别恰合度＝满配：approval.js GRIDS tdgj 项 q/save 双键齐＋pk aaa030（主键列·pickG 行选中凭据）＋cols 三列——**GRIDS 族十页签（tdga-tdgj）中 tdgj 系少数 save 非空者**（保存通道在册）。
- ⑤1 之外真缺口＝0：无写键缺、无弹窗缺、无导出腿缺（旧侧 toolbar 无 export）、无 QS popup 缺（旧侧无 QuickSearch）——**I022 系 B1 全 54 份中首个立档 0 的极简卷**（旧 27 行全活·td/d/ 46 卷极简同族口径）。

## ④ 真缺口立档 0（无 ④P3/④P4 档·如实记）

- 全键级甄别毕：查询腿✓保存腿✓注册双码✓消费双码✓·无未随迁行为（置空函数 :7 系 PagingManager 挂空·如实记不占行）。

## ⑤ ⑤1 形制注（不立档·如实记·2 行档来源）

- **⑤1-1 承载形变**：旧 3 列网格 edit rowEdit（aaa031 readonly/aaa032/aaa033 行内编辑·probe219 截图列头 verbatim「户头名称/社保账号/公积金账号」）→新 GRIDS 表格＋表单编辑（pickG 行选中→form 填充→saveG rows 整行）——azbb/I071、I032 dab「QS+表单编辑→只读网格」先例同族反向（此处系查询面→可编辑·**写能力保留系升级非收窄**·如实记）。
- **⑤1-2 行序形变**：旧自然序（ds 无排序键 4 行全量）vs 新主键升序（loadG 无 sort 键·PG 侧 aaa030 序）——4 行同源差异不显·形制记。
- **⑤1-3 列头形制注**：GRIDS cols 字段名直用无中文 label（新表头 aaa031/aaa032/aaa033 原名·probe219 截图 verbatim）vs 旧中文列头「户头名称/社保账号/公积金账号」（jsp :25-:36 header meta）——列头中文化候选候二阶段·形制如实记。
- **⑤1-4 进页自动查询形变**：旧 :11 进页即查（probe219 action POST 铁证·REQ 码在 POST body）vs 新 lazy-load 点击页签即查。

## ⑥ 死组（申报不占行）

- :7 PagingManager onPagingModified 置空函数（如实记）·cont.js 零注释死（27 行全活）＝⑥死组空卷。

## ⑦ probe219 四段＋API 直击＋探针课

- **旧 tdgj（8091）**：TitlePane「险金户头信息」＋网格 4 行实数据（医疗/养老/公积金/其它 verbatim 语源待考·以截图为准）＋保存键在网＋reqs `POST /rcpq/ria_pojo.do?method=action&` 进页自动查询铁证＋**保存键红线不点**＋pgerr 0。
- **旧 tddf（8091·甲册共段）**：见 I023 册。
- **新 8080 tab-tdgj**：tabhit true＋reqs 铁证 REQ-b073b826 verbatim（store=aa03Store）＋表头 aaa031/aaa032/aaa033 三列＋4 行实数据＋**保存键在网**（cols_btn 含「保存」·GRIDS save 配置非空）＋pgerr 0。
- **API 直击双通**（甲册共段）：tdgj→table=AA03 cols_n=4 total=4；df→table=AA80 cols_n=12 total=397（五字段全录 probe219_live.json）。
- **探针课**：新 approval 域 reqs 默认带首签请求（tdga aa92Store/aa93Store 两请求先于 tdgj·点击页签法后目标 REQ 在网＝判定以目标 REQ 命中为准）＋旧页 reqs interaction 过滤零命中系旧 URL 形制不同——铁证=`POST /rcpq/ria_pojo.do?method=action&`（217 批课再现）。

## ⑧ 错配六卷＋双副本

- 错配六卷全零（grep_exit 真值经文件重定向·产物 work/mg_gj_*.txt/mg_df_*.txt）：tdgj 卷 `tdgf|tdgi|tdgg|tdgh` PCRE 零（mg_gj_fam.txt·GRIDS 十页签一字差族互锁）＋tdgj 卷 tddf 串零（mg_gj_df.txt·查询/审批域互斥）＋tddf 卷 tdgj 串零（mg_df_gj.txt·域互斥反向）＋tddf 卷 `tdda|tddab` PCRE 零（mg_df_fam.txt）＋word-boundary 全域集外双零（mg_gj_oob.txt/mg_df_oob.txt·td/g/j 归属单一）。
- **双副本 diff -rq 全 IDENTICAL**：td/g/j 3=3 文件（cont jsp/js＋aa03Store.ds）＋td/d/f 8=8 文件（甲册）〔真路径=src/main/webapp/pages↔work/rcpq_backup_20261126_pre_fresh/lemis/pages·228 裁准形制〕。

## ⑨ title 出入第三例四证段（候裁勿径改·rns 不动·worklist title 不动）

- **出入**：worklist 位53 title「险金户信息**维护**」（带维护尾）vs 四证齐不带——①盘点表 :235 行名 verbatim「险金户信息(tdgj)」②10册 :38 行名 verbatim「险金户信息(tdgj)」③新 label approval.js :51 verbatim「险金户信息」④probe219 新页签高亮 verbatim「险金户信息」。
- **语源考据**：worklist 带维护尾系 10册 :38 **第四列菜单文档名** verbatim「险金户信息维护（审批.md:268…）」——菜单文档登记名带「维护」尾·系登记侧口径非裁决锚行名（母锚行名第二列系裁决对象）。
- **格局与位 48/49 同构**：菜单文档名（孤位）vs 裁决锚行名＋新 label＋运行时页签（三证齐）——照位 48（I041「月费用查询」→「工资发放查询」裁准径改先例·233 批落）与位 49（I037「结算单元查询」→「协议单元查询」裁准径改先例·235 批落·且孤证勘正为两份菜单文档）——**本例应勘正 worklist 位53 title「险金户信息维护」→「险金户信息」·申报候裁勿径改**（rns ["R224"] 不动·title 字段不动·随回执申报）。
- 差异点如实记：位 49 案有两份菜单文档（孤证不成立勘正）·本例菜单文档名「险金户信息维护」**恰系「维护」尾语源本身**（登记名与裁决名同源不同位·非登记错误）——勘正对象＝worklist title 字段语源归属（登记名→裁决名）·非菜单文档内容。

## ⑩ PG 实测汇总

- aa03=4（API total 恰合 10册 :38「4 行」·卷 27 同源）·aa80=397/aa81=617（甲册）。

## ⑪ 清册联动预告（235 批·python 实算闭合）

- 档位 52→54 两行（I022＝①1⑤1=2 行档〔立档 0〕·I023＝①1④2⑤1=4 行档〔立档 2〕）＋§二标题 139→141＋立档节 I023 节 2 行（I022 节 0 行不设·照 I051 已接无立档先例）＋§三(a) 129→131（pending 130·池④ 63→65 强 32 弱 32）＋§四 128→130＋§六 +2 源行（I022=0·I023=2·52→54 源）＋合计行 139→141（131a+9b+1c）·自查正则照 link_231.py 先例。

## ⑫ 遗留申报

- title 第三例候裁（§⑨）·rns/worklist title 均不动。
- 列头中文化候选候二阶段（§⑤1-3）。

## ⑬ 253 裁定补记(2026-12-08·回执 254)

- **新增键摘除(253 §三.1 裁定 G1·252 候裁件)**: 旧端无新增键(I022 全册三证在案)——新端
  GRIDS 统一框架曾带新增按钮, 251 W1 实弹暴露 AA03 无发号通路(实体无 @GeneratedValue+
  PG 无 seq_aa03)保存 500。裁定=摘新增按钮对齐旧端行为(approval.js tdgj noAdd:true+
  模板 v-if·commit 随 254); 探针 TDGJ_add_probe 改形态=按钮不在哨兵。
- **AA03 发号通路=改造清单候选**(勿动实体/勿建 seq·待用户裁决): 若将来需扩展面走通,
  候选路径=建 seq_aa03_aaa030+实体 @GeneratedValue+seq_offset 抬段, 三件齐才成立
  (发号通路+发号起点两半齐=251 第5/第9真发现口径)。
