# I115-tdcbf 人才派遣管理→员工异动/补退费管理→生育津贴回盘——全键级 UI 对照（B1 第 7 份，7/63）

> 187 批交付（随带 186 验收裁定四件先行落地：裁定① I028 R077 补入/裁定③ 册05 六处追注/备案①② I139 双副本引锚＋money.js 行锚全 doc 复核——详见回执 187 §随带）。三证＋③.9 出生即带＋运行时一证（8091 只读活探针）。铁律 1 备案：调用的
> PKG_派遣批量导入 系生产 INVALID 包（body 全文 work/pkg_paiqian_import.sql 本批复读），
> proc 面运行时证据＝e2e_import_sys.py §7（2026-11-24 提交段补齐）；本批复读双过程实文
> （:4373-4504 校验/:4505-4612 提交）与新仓逐段对照全一致（见 ③.2/④）。

## ① 项定位

- 00-总表 :168＝I115（生育津贴回盘 tdcbf），R 集 5 行：R153、R170、R247、R263、R266
  （本批 5 行全部盘点表＋册文亲读行核，未引 rn＝184 过渡纪律；结果见 ⑦）。
- 旧菜单路径：人才派遣管理→员工异动/补退费管理→生育津贴回盘（菜单按键分析/00-总览.md:38
  ＃28；组册＝05-省工伤组.md §7:65-69）。
- 新侧承载＝special.js「专项登记导入」tc04 页签（弹窗工作台化）；TC04 主面查询域归
  query.js（tdis/tdip 双页签，I059/I056 域）；本页归属＝结合部。

## ② 旧系统全链

### ②.0 三证表

| 证 | 实文 |
|---|---|
| ①角色/菜单文档 | 菜单按键分析/00-总览.md:38（＃28 生育津贴回盘 td/c/bf/tdcbf_cont.jsp→05-省工伤组）；05-省工伤组.md:65-69 §7 [代码级]：三键（生育津贴回盘导入 💾 Excel→TC04/TC04_BP／删除 💾／查询🔍）——⚠ §7 尾注「查询🔍（TC30 只读）」与实文矛盾＝误注申报（见 ⑦勘误2：实挂 TC04，tc30 双 ds 系死引用） |
| ②ds.js rowSetName | 8 件（pages/td/c/bf/ 本目录）：**活 4**＝tc04Store_grid.ds.js/tc04Store_query.ds.js＝TC04（主面）、tc04_bpStore.ds.js/tc04_bpStore_1.ds.js＝TC04_BP（弹窗双网格，同构仅 bean name 差）；**死引用 4**＝tc30Store_grid/query＝TC30（cont.jsp:18-19 引入，无 binding/connect 实挂）、tc30_bp04Store/_1＝TC30_BP04（dialog jsp:18-19 引入，同死）——与 com.neusoft.lemis.apps.entities.baseDB.T.* 实体对应 |
| ③cont.js 实挂 | tdcbf_cont.js:5 jsid_query→doQuery＋:11 jsid_import→doImport（弹窗门）＋:12 btn_del→doDel（3 connect 全活）；弹窗 tdcbf_dialog_import.js:4-7 四 connect（import/commit/close/id_down 全活） |

服务端 interaction 实文（src/main/resources/.../td/c/bf/）：
- applicationContext-tdcbf_cont.jsp.xml：REQ-5a25f270a96f4599aabedaf3b5530f34（查询，type Q，
  LemisBusinessMgrPoJo.query）＋REQ-813b17a574d94a8399552ebc68c9c313（「新建Interaction」，
  type M，LemisBusinessMgrPoJo.update——doDel 的 deleteRow→save 走此通用更新器）。
- applicationContext-tdcbf_dialog_import.jsp.xml：REQ-87a51a039c2e4189b1a34824ee8dc5a5
  （type Q query；**interaction name="tdcap_cont"**＝他页复制痕迹，如实登记）。

双副本复验：`src/main/webapp/pages/td/c/bf` vs `src/main/webapp/lemis/pages/td/c/bf`
diff -rq **exit=0 IDENTICAL**（本批复验）。

### ②.1 主面（tdcbf_cont.jsp 101L＋tdcbf_cont.js 87L）

- 查询条件 3 件（form_1 binding tc04Store_query）：aac003 姓名（meta sqlopera:'like'）/
  aac002 公民身份号码/aae002 费款所属期（JSP:41-56）。运行时标签实读见 ⑧。
- 按键 3（ButtonGroup JSP:91-94）：
  - jsid_query「查询」→doQuery（cont.js:17-31）：form_1.validate()→tc04Store_grid.createCondition
    (form_1)→useTableAlias(false)→setOrder("atc040 asc")→REQ-5a25f27 query→grid_1 绑定；
    校验失败「请校验必录项目!」。
  - jsid_import「生育津贴回盘导入」→doImport（:48-63）：DialogUtil.showDialog 弹窗
    tdcbf_dialog_import.jsp，title「生育津贴导入」，1200×550，dialogData:{}（:57 注释残迹
    aae001 传值），onComplete→doQuery() 刷新。
  - btn_del「删除」→doDel（:64-87）：取选中行（SelectionManager single），confirm「请确认是否
    删除此条数据。」→tc04Store_grid.deleteRow(num)→REQ-813b17 save→「保存成功」；空选
    「请选择一条到账信息！」（tdly 复制文案痕迹）。**TC04 无逻辑删列**（tc04Store_grid DS
    34 字段实读无 dstatus）＝REQ-813b17 update 对 deleteRow 行生效为**物理 DELETE**（铁律 8
    改造注记见 P3）。
- grid_1 九列（JSP:75-90）：fixed 2＝aac003 姓名 75px/aac002 公民身份号码 175px＋header 7＝
  aae002 费款所属期（codelist lemis_codelist_aae002）80px/atc041 95px/atc042 75px/
  aae013 175px/aae019 75px/aae036 75px/无 renderType 空列 75px；toolbar paging="1" export="1"；
  selection single。
- 死码：:6-8 默认年度/必录注释块；:9-10 户头 QuickSearch connect 注释态（连带 :32-46
  doSelectAa03Bz/doClearAa03Bz 成死函数）。

### ②.2 导入弹窗（tdcbf_dialog_import.jsp 74L＋tdcbf_dialog_import.js 147L）

- TabContainer 双页签：tab1「导入数据」/tab2「失败数据」（运行时标题实读 ⑧）。
- tab1 网格 jsid_grid_1（tc04_bpStore）七列：fixed 2＝ace10a 导入结果（codelist）120px/
  ace10b 失败原因 120px＋header 5＝aac003 姓名/aae002 费款所属期/aae013 待遇类别 200px/
  atc041 日期 110px/atc042 生育补助金 125px（JSP:29-42）。
- tab2 网格 jsid_grid_2（tc04_bpStore_1）十列：fixed 2＝ace10a/ace10b＋header 8＝ace100 批次
  110px/aac003/aaa005 医保个人编号 150px/aae002/aae013/atc041/atc042/无 renderType 空列
  （JSP:51-67）；toolbar export="1"（仅 tab2 有）。
- 按键 4（JSP:43-48）：jsid_import「导入」/jsid_commit「提交」/jsid_close「关闭」/
  id_down「模板下载」。
  - doImport（:49-78）：lemis.imp.Import("tc04_bp")（无透传参数，R170 坐实）→回调取
    ace100_=data['ce10'][0]→**上传即自动校验**：PKG_派遣批量导入.PRC_生育补贴校验（1 参
    ace100）→appCode=-1 alert errMsg/doQuery(check)，成功「数据校验完毕！」。
  - doCommit（:18-48）：ace100_ 空则「请先选择导入文件并导入数据！」；checkIsHave
    ("select count(*) from TC04_BP where ace10a='3' and ace100="+ace100_) 门（:25）——0 行
    「无可提交数据!」不调过程；过门→PKG_派遣批量导入.PRC_生育补贴提交（2 参
    ace100_+getUserInfo().aae011）（:26-27）→「数据提交完毕！」/doQuery(commit)。
  - doClose（:11-15）：setReturn(null)+close。
  - doExp（:139-146）：specialExport1(hql,"xls","生育津贴模板导出","",module="tc04_bp")。
- doQuery(ace100,flag) 分格（:109-138，REQ-87a51a03）：check→grid1 条件 ace10a='3'（符合）/
  grid2='2'（不符合）；commit→grid1='1'（成功）/grid2 ace10a in ('0','2')（失败）。
- ace10a 批次机（与 tdly 三银行同族）：'0'失败/'2'不符合/'3'待提交（符合）/'1'成功。
- TC04_BP 暂存表 DS 18 字段（tc04_bpStore.datastore.xml）：id 报盘流水号（PK）/ace100 批次
  主键/aaa005 医保个人编号/aac003/aae002/aae013/atc041/atc042/ace10a 导入结果/ace10b 失败
  原因/aae011/aae017/aae036/aae019/aae020/aae022/atc900 流水号/xh 序号。
- 死码：:79-107 注释残块＝Import("tc9w_bp01")＋PKG_保险人员增减.PRC_医保异动回盘校验
  （他页复制残迹）；:57 dialogData aae001 注释。

### ②.3 旧死件（⑥类素材）

1. tc30Store_grid/query 双 ds（cont.jsp:18-19 引入未挂）＝死引用。
2. tc30_bp04Store/_1 双 ds（dialog jsp:18-19 引入未挂）＝死引用。
3. cont.js :6-8 默认年度注释块＋:9-10 户头联动 connect 注释态（→doSelectAa03Bz/doClearAa03Bz
   :32-46 死函数）。
4. dialog_import.js :79-107 tc9w_bp01 医保异动回盘残块（注释态）。
5. 弹窗 interaction name="tdcap_cont"（XML 复制痕迹，非死件，登记备查）。

## ③ 新系统全链

### ③.1 special.js tc04 页签接线（专项登记导入工作台，special.js:13-18 定义块）

| 件 | 新侧［新·代码锚］ |
|---|---|
| 页签定义 | TABS[0] key="tc04" id="tc04_bp" label="生育补贴" sheet="生育津贴回盘" cols=7 head=5 gate=["3"] gmsg="无可提交数据!" page="td/c/bf 生育补贴(22)" note="按医保个人编号匹配合同+费款所属期查重; 列头在第 5 行"［special.js:13-18］ |
| 上传 | onFile→upload→POST /import/sys/tc04_bp（params 仅通用 aae011；tc04 无 uploadYm/needSettle/needMatch）［special.js:70-108/:89-103］ |
| 一键流 | 上传成功自动 check(t,true)（保留导入日志追加校验结果）［special.js:107］——旧"上传即自动校验"同形 |
| 校验 | check→api.proc("PKG_派遣批量导入.PRC_生育补贴校验",{ace100,aae011})［special.js:120-136；aae011 超集＝过程按名取参忽略，册11 row13 已追认］ |
| 提交门 | loadBatch 点击实查＋rows.some(gate)→gmsg verbatim［special.js:136-147；:136-138 注释直引旧弹窗五处行号含 tdcbf:25］ |
| 提交 | commit→api.proc("PKG_派遣批量导入.PRC_生育补贴提交",{ace100,aae011})＋ElMessageBox.confirm 二次确认［special.js:148-165］ |
| 批次预览 | loadBatch→GET /wb/batch/{ace100}［special.js:86-95；WorkbenchController.kt:178］ |
| 模板下载 | GET /import/sys/tc04_bp/template（sys_import_mapping 反向生成，7 列 data_form 0-6 实查＝xh/aaa005/aac003/aae002/aae013/atc041/atc042 与 special.js cols=7 一致） |

### ③.2 后端过程对照（TdbpImportCases.kt）

- checkMaternity［:2274-2326］／commitMaternity［:2328-2374］；procName 注册
  ［:2952/:2961］。逐段业务逻辑对照 15 行见 ④判定 2 附表（回执同源）。
- 旧源实文：work/pkg_paiqian_import.sql :4373-4504（校验）/:4505-4612（提交）
  （PKG_派遣批量导入 body 转储；行号与册08 row8 引用一致，本批复读坐实）。

### ③.3 TC04 主面去向（工作台化分流）

- **主网格查询＝结构性吸收**：query.js「查询与事项」双页签承载 TC04 查询域——tdis 生育津贴
  查询（REQ-tdis_cont-tc04Store-Q，query.js:69-70，已接＝152 波）＋tdip 生育津贴拨付确认
  （REQ-tdip_cont-tc04Store_new-Query，query.js:26-27，I056 面）。tdcbf 主网格语义＝导入后
  核对浏览，与 tdis 只读查询同实体同查询族；条件件列组差异随 I059 批核对（本批不越界）。
- **删除键＝真缺口**：无新面。且旧删除＝物理 DELETE（TC04 无 dstatus 列）——补面须按铁律 8
  逻辑删改造（TC04 加列＋存量口径确认），列改造清单候修正波统筹单。
- 00-总表 I059 行状态列「未接」系过时线索（query.js:69-70 实挂），候 I059 批勘正（本批不动
  他行，见 ⑦勘误3）。

### ③.9 按键对应关系表（177 任务1；六类封闭枚举＋三分判据）

| # | 功能 | 旧键［旧·代码锚］ | 新键［新·代码锚］ | 类型 | 判定 |
|---|---|---|---|---|---|
| P1 | 主面查询 | jsid_query［cont.js:5/:17-31，REQ-5a25f27，form_1 条件＋atc040 asc］ | query.js tdis 页签（REQ-tdis_cont-tc04Store-Q，query.js:69-70；tdip 同域 :26-27） | ③合并 | TC04 查询域归 query.js 承载（tdcbf 主网格＝导入后核对浏览，tdis＝只读查询族）＝(b)备案；条件件/列组差异随 I059 批核对 |
| P2 | 主面开窗「生育津贴回盘导入」 | jsid_import［cont.js:11/:48-63 DialogUtil 1200×550］ | special.js tc04 页签（弹窗工作台化归并）［special.js:13-18］ | ③合并 | 弹窗四键→页签分键承接（P4-P7）＝(b)备案 |
| P3 | 主面删除 | btn_del［cont.js:12/:64-87，confirm「请确认是否删除此条数据。」→deleteRow＋REQ-813b17 save→「保存成功」；空选「请选择一条到账信息！」］ | 无对象 | ④旧有新无 | **真缺口申报**：(a) 修正波候选；补面须逻辑删改造（TC04 无 dstatus 列＝旧物理 DELETE，铁律 8）——列改造清单候修正波统筹单 |
| P4 | 弹窗·导入 | jsid_import［dialog_import.js:4/:49-78，Import("tc04_bp") 无透传参数］ | onFile 一键流 upload→POST /import/sys/tc04_bp［special.js:70-108］ | ②通路替换 | 引擎路批次机同源（R170：旧无参↔新通用 aae011＝经办件）＝(b) |
| P5 | 弹窗·提交 | jsid_commit［dialog_import.js:5/:18-48，PRC_生育补贴提交 2 参 ace100+aae011］ | commit→同名 proc［special.js:148-165；TdbpImportCases.kt:2961 注册 :2952 校验] | ①直映 | 一致＝(a) |
| P6 | 弹窗·关闭 | jsid_close［dialog_import.js:6/:11-15 setReturn(null)+close］ | 无对象（工作台无弹窗） | ④旧有新无 | 工作台化结构性吸收，非缺陷＝(b)备案 |
| P7 | 弹窗·模板下载 | id_down［dialog_import.js:7/:139-146 specialExport1 module=tc04_bp「生育津贴模板导出」］ | GET /import/sys/tc04_bp/template［sys_import_mapping 反向生成 7 列实查一致］ | ①直映 | 一致（台账口径：列头文案差异无害）＝(a) |
| P8 | 上传即自动校验 | doImport 回调内 PRC_生育补贴校验 1 参 ace100［dialog_import.js:59-76］ | 一键流 check(t,true) 自动追加［special.js:107/:120-136］ | ①直映 | 同形（上传成功即校验）；aae011 超集无害＝册11 row13 追认口径＝(a) |
| P9 | 提交门 | checkIsHave("…ace10a='3' and ace100=…")［dialog_import.js:25；0 行「无可提交数据!」:43-46 不调过程］ | gate=["3"]＋loadBatch 点击实查＋gmsg verbatim［special.js:136-147；:136 注释直引 tdcbf:25］ | ①直映 | 一致（门点形状＝旧 HQL 实查↔新批次表实查，R266 口径）＝(a) |
| P10 | doQuery·check 分格 | grid1='3'/grid2='2'［dialog_import.js:110-123，REQ-87a51a03］ | loadBatch 单批次表＋ace10a 过滤列＋拒绝行 log［special.js:86-95/:130-133］ | ②通路替换 | 一致（展示形状差异：双网格→单表+状态列，同 I139 P21 口径 R083/R097 族）＝(b) |
| P11 | doQuery·commit 分格 | grid1='1'/grid2 in('0','2')［dialog_import.js:124-137］ | 同上 | ②通路替换 | 同 P10 |
| P12 | tab1 网格七列 | jsid_grid_1［dialog jsp:29-42，fixed ace10a/ace10b＋header aac003/aae002/aae013/atc041/atc042］ | special.js 批次预览表（ace10a/ace10b 在列） | ②通路替换 | 一致（列组以 /wb/batch 白名单为准，WBC.kt:178 族）＝(b) |
| P13 | tab2 网格十列（失败数据） | jsid_grid_2［dialog jsp:51-67，+ace100/aaa005/无名空列］ | 同上 | ②通路替换 | 同 P12（tab2 特有 ace100/aaa005 列已含于批次白名单面）＝(b) |
| P14 | tab2 export=1 导出工具栏 | dialog jsp:66（仅 tab2 有） | special.js tc04 页签「导出」键〔batchExport :184·模板 :241〕＝批次行全载客户端 Blob（api.csvDownload·列=行全字段）；无分页面客户端导出＝全量语义·两支合并形状差如实申报（295 批回执 296） | ④旧有新无→**已实施候验**（295 批摘池） | 小件缺口→已实施（同族承接件=导出族·回执 296） |
| P15 | 主面条件件 3 | aac003 like/aac002/aae002［cont jsp:41-56，form_1 binding tc04Store_query］ | 随 P1（query.js tdis 条件面） | ③合并 | 列组差异随 I059 批核对（本批不越界）＝(b) |
| P16 | 主面网格九列 | grid_1［cont jsp:75-90：fixed aac003/aac002＋header aae002/atc041/atc042/aae013/aae019/aae036/无名空列］ | 随 P1（tdis 网格列组） | ③合并 | 同 P15＝(b) |
| P17 | 主面 toolbar paging=1/export=1 | cont jsp:89 | 随 P1（query.js wb-pager 标准＋条件导出） | ③合并 | 同 P15＝(b) |
| P18 | 户头 QuickSearch 联动 | doSelectAa03Bz/doClearAa03Bz［cont.js:32-46 函数存活；:9-10 connect 注释态］ | 不搬 | ⑥旧死新无 | 死函数＋死 connect 双证＝(c)死面结案 |
| P19 | 默认年度/必录注释块 | cont.js:6-8（注释态） | 不搬 | ⑥旧死新无 | ＝(c)死面结案 |
| P20 | tc9w_bp01 医保异动回盘残块 | dialog_import.js:79-107（注释态 Import("tc9w_bp01")＋PRC_医保异动回盘校验） | 不搬 | ⑥旧死新无 | 他页复制残迹＝(c)死面结案 |
| P21 | tc30/tc30_bp04 四 ds 死引用 | cont jsp:18-19＋dialog jsp:18-19 引入，无 binding/connect 实挂 | 不搬 | ⑥旧死新无 | 引入未挂双证＝(c)死面结案（05-省工伤组「TC30 只读」误注正源，见 ⑦勘误2） |
| P22 | 弹窗 onComplete→doQuery 刷新 | cont.js:59-61 | 一键流 loadBatch 刷新［special.js:103-104］ | ②通路替换 | 一致＝(b) |
| P23 | 提交二次确认＋拒绝行结构化提示 | 无对应面（旧 doCommit 直接 alert「数据提交完毕！」） | ElMessageBox.confirm「提交批次 N(共 X 行)?」＋校验拒绝行 log［special.js:149-152/:132-133］ | ⑤新有旧无 | 工作台化增强备案（与 I139 P24 单笔表单同型＝有意差异，册05 发现2 同族口径）＝(b) |

**类型合计**：①直映 4（P5/P7/P8/P9）｜②通路替换 6（P4/P10/P11/P12/P13/P22）｜
③合并 5（P1/P2/P15/P16/P17）｜④旧有新无 3（P3/P6/P14，其中**真缺口 1＝P3 删除键**、
结构性吸收 1＝P6、小件缺口 1＝P14）｜⑤新有旧无 1（P23）｜⑥旧死新无 4（P18/P19/P20/P21）
〔295 批勘正随记：P14 已实施候验摘池（special.js tc04 页签导出键·客户端 Blob 全量语义·回执 296）——④行计数口径以上表行面为准·小结为历史记录〕。

**双向闭合自查**：旧键全集 7（主面 3＋弹窗 4）逐键恰好一次（P1/P2/P3＋P4/P5/P6/P7）＋
非键件逐件恰好一次（条件件 P15/主网格 P16/主 toolbar P17/tab1 网格 P12/tab2 网格 P13/
tab2 导出工具栏 P14/行为件 5＝P8 上传即校验·P9 提交门·P10·P11 分格·P22 刷新）＋死件
4 组（P18-P21）逐件恰好一次；新侧 special.js tc04 域件逐件恰好一次（页签块 P2/上传 P4/
校验 P8/门 P9/提交 P5/批次表 P12-P13/模板 P7/增强 P23）＋query.js TC04 查询域三行
（P1/P15/P16/P17）归 I059/I056 边界注明＋增强件 P23 唯一；无重复认领（认领块归 I150、
发票块归 I148、TC04 拨付确认归 I056——三边界均注明）✓。

## ④ 判定（完整句，每句回指③.9）

1. **弹窗路全链忠实**＝导入 ②（P4）、提交 ①（P5）、模板 ①（P7）、上传即校验 ①（P8）、
   提交门 ①（P9）、双分格 ②（P10/P11）、双网格 ②（P12/P13）、刷新 ②（P22）＋增强 ⑤
   （P23）：special.js tc04 页签＋/import/sys/tc04_bp 引擎路＋TdbpImportCases 双过程，批次机
   ace10a 四态同族（'0'/'2'/'3'/'1'），门文案「无可提交数据!」verbatim。
2. **proc 面逐段一致**（15 行对照，回执同源）：选行条件/编号清洗/合同匹配含 MAX 回退双文案/
   重复拨付文案/费款所属期校验含旧异常语义忠实（:2307 注释）/日期判据挂 ATC042 的旧源笔误
   忠实保留（:2309-2311）＝旧 :4460-4467 实文核对/补助金校验/SET ROW=REC→差异列化（:2316
   注释写明）/提交错字「为查询到经办人信息」verbatim/三序列/TB93 取名/人员五件/'0'→当月/
   双零列+AAE214='0'/INSERT 异常双文案/成功置'1'——全部一致或等价。
3. **主面查询＝③结构性吸收**（P1/P15/P16/P17）：TC04 查询域归 query.js tdis/tdip 双页签
   （已接面），tdcbf 主网格核对语义被查询族覆盖；列组差异随 I059 批核对，本批申报不裁决。
4. **主面删除＝④真缺口**（P3）：无新面；旧删除＝物理 DELETE（TC04 34 字段 DS 无 dstatus），
   新面候修正波统筹单并须按铁律 8 逻辑删改造。
5. **死件 4 组全部 ⑥结案**（P18-P21）：死引用/死函数/注释残块三类齐，(c)死面结案；
   interaction name="tdcap_cont" 复制痕迹登记备查。
6. **开窗键＝③工作台化归并**（P2/P6）：弹窗 1200×550→页签常驻，关闭键被形态吸收（④
   结构性吸收非缺陷）。

## ⑤ 隔离月实测建议（174 §二.7 口径）

- tc04_bp UI 级全链：上传→校验（ace10a='3' 落暂存）→提交→TC04 落行断言（aae214='0'/
  atc042_dw=0/atc042_gr=0/aae002 当月特殊值）——proc 面 e2e §7 已绿（2026-11-24），UI 级
  候隔离月工作台实测。
- 主面吸收面读验证：query.js tdis/tdip 读 TC04（含导入落行可见性）。
- 旧 pin：PKG_派遣批量导入 生产 INVALID（铁律 1 名单在册）；旧侧运行时证据维持 e2e 新侧
  实弹＋旧源实文本批复读双轨，隔离月如需旧侧 UI 级对照以 8091 重放为准（码表 500 环境噪音
  见 ⑧）。

## ⑥ 人工复测步骤（8091 旧侧实走台账）

1. 登录 jiaq（888888）→人才派遣管理→员工异动/补退费管理→生育津贴回盘。
2. 主面验：查询条件 3 件（姓名/公民身份号码/费款所属期）＋3 键（查询/生育津贴回盘导入/
   删除）＋网格九列。
3. 「生育津贴回盘导入」开弹窗：双页签（导入数据/失败数据）＋4 键（导入/提交/关闭/模板
   下载）＋tab1 七列/tab2 十列（含批次号/医保编号）＋tab2 导出工具栏。
4. 模板下载→填 7 列（列头第 5 行）→导入（自动校验）→tab1 符合行/tab2 不符合行分格核对→
   提交（0 符合行应「无可提交数据!」）→提交后主面查询核对 TC04 落行。
5. 删除键：选行→confirm→保存成功（⚠ 物理删，生产禁用——新侧补面前维持缺口申报）。
6. 自动化对应：work/probe_tdcbf_live.py（只读，键面 7/7＋双页签标题实读）。

## ⑦ R 核销（5 行全列＋勘误申报）

| R | 册文锚 | 内容 | 亲读结果 |
|---|---|---|---|
| R153 | 导入通道(08):48 | tc04_bp 模板行（7列5头，special.js 生育补贴，tdcbf_dialog_import.js:50，PRC_生育补贴校验/提交 :4373/:4505） | 一致：模板 7 列 PG 实查＝data_form 0-6；:4373/:4505 本批复读 pkg_paiqian_import.sql 坐实 |
| R170 | 导入通道(08):215 | tc04_bp 参数行（旧无参 tdcbf:50↔新无参 special.js） | 一致：dialog_import.js:50 Import("tc04_bp") 无 params；special.js 仅通用 aae011 |
| R247 | 市医保专项(11):50 | B1 行 tc04 生育补贴（判定一致·通路替换） | 判定成立；**行内「父 tdcabf_cont.jsp」系笔误**——tdcabf 全仓不存在（pages/＋lemis/pages/ 双查），正主 tdcbf_cont.jsp（勘误1） |
| R263 | 市医保专项(11):390【188 批行锚自勘勘正：原引 :393 系引漂，:393 实为 row15】 | row12 导入即自动校验（tdcbf:48-59 五路亲验） | 一致：doImport :48-78 上传回调内 :59 调校验过程 |
| R266 | 市医保专项(11):393【188 批行锚自勘勘正：原引 :395 系引漂，:395 实为 row17 tc07】 | row15 提交门 checkIsHave（tdcbf:25/:44） | 一致：:25 checkIsHave／:43-46 else「无可提交数据!」 |

**勘误三申报**（候裁随动，均不动他行）：
1. **册11:50 B1 行父页名笔误**：「父 tdcabf_cont.jsp」→tdcbf_cont.jsp（tdcabf 双目录查无；
   B1 判定「一致(通路替换)」不受影响）。
2. **05-省工伤组.md:69 §7 尾注误注**：「查询🔍（TC30 只读）」与实文矛盾——doQuery 实挂
   tc04Store_grid＝TC04（tdcbf_cont.js:19-24），tc30Store_grid/query 双 ds 系引入未挂死引用
   （tdcbf_cont.jsp:18-19）。参照仓只读，候指导方定夺（记录级勘误，不涉行为判定）。
3. **00-总表 I059 行状态列过时线索**：「未接（仅注释提及·候甄别(query.js:4)）」vs 现状
   query.js:69-70 tdis 页签实挂 REQ-tdis_cont-tc04Store-Q（152 波补接线，query.js:4/:324
   自述在案）——候 I059 批次勘正。

## ⑧ 运行时一证＋完备判据自查

- **probe_tdcbf_live.py**（8091 只读活探针，playwright；JSESSIONID 复用）：
  主面 3/3 键可见＋标签实读（查询/生育津贴回盘导入/删除）＋条件件 3 标签实读
  （aac003=姓名/aac002=公民身份号码/aae002=费款所属期）；弹窗 DialogUtil 直开（同形状
  cont.js doImport :50-62，dialogData:{}，无写副作用）→独立 frame 定位→4/4 键可见＋标签
  实读（导入/提交/关闭/模板下载）＋tabContainer 双页签标题实读（导入数据/失败数据）。
  产物 work/tdcbf_live_probe.json＋work/tdcbf_live.png＋work/tdcbf_imp_live.png。
- console 10 条全环境噪音已归因：4×unload-policy（headless 告警）＋6×码表服务 500
  （ria_gearcache getMultiCodeList；curl 实测 lemis_codelist_aae002/ace10a/**aac003** 均
  500＝本地重放 Tomcat 码表服务整族缺数据，非本页缺陷；键面结构 7/7＋双页签全过）。
- 自查：三证齐（②.0）✓；双副本 IDENTICAL ✓（本批复验）；键级双向闭合（③.9）✓；
  R 行 5 全列＋勘误 3 申报 ✓；回源实文（旧源 :4373-4612 复读＋旧 JSP/JS/XML 全锚＋新侧
  逐锚）✓；边界不越（I059/I056/I150/I148 四边界注明）✓。
