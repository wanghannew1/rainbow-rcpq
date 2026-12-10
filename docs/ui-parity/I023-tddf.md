> 【327 批整理注记 2026-12-10】本文所引历史脚本（scripts/ 下 e2e_bc*/probe_ddcp*/probe_write*/w*_smoke·norm*/census*/norm281*/uat_* 族）与历史批盘档（work/ddcp257~ddcp321 系·含 _auto）已于 327 整理批挪入 `work/backup_tidy_20261210/`（原相对路径镜像保留·全程零删除·映射表 `work/ddcp327/327_move_plan.tsv`）；六绿脚本、scripts/db|replay、work/ddcp305|ddcp323 及种子迁移数据族留原位未动。按原路径经映射可溯。

# I023-tddf 工资细项模板维护——B1 第 53 份全键级（235 批·2026-12-08）

> worklist 位 52 `{"in":"I023","code":"tddf","n":1,"title":"工资细项模板维护","risk":"结合部","vols":["09"],"rns":["R207"]}`
> **判定＝部分接（①1④2⑤1＝4 行·立档 2＝④P3 强＋④P4 弱）**·旧源＝td/d/f/（8 文件：cont jsp/js＋4 ds＋dialog jsp/js）·新侧＝query.js TABS 族 df 页签（:46-:47 grep 实锚·235 批机械钉）〔**305 批（2026-12-10）实施＝④P3/P4 双行已实施摘池·回执 306**：df 页签整腿落地（明细域行内编辑＋行点击带出＋保存/新增/删除＋模板弹窗＋4 写键 wb-dsf-tip·probe305 16/16＋ui305 16/16 全绿·work/ddcp305/）＝「通路备而 UI 缺」翻案；QS 两列 popup→通用条件行＝承载形变申报；死 ds aa80Store_Q 不搬如实记；⭐主网格排序勘正＝sort aae036→**aaa802 desc**＝旧服务端 aa80Store_L.datastore.xml :123 `orderby="aaa802 desc,aae036 desc"` 首键（⑤1「旧 ds 无排序键」系客户端层观察勘正·实锚亲读在册）〕
> 勘误批 v1（235 批·234 裁准②随落）：盘点表 :217 R206 判词列标注式补注「一致（保存写键未接→§6 行12·暗注型）」在册（本册同族形制参照）；09册 :153 行漂标注式勘正在册。

## ① 判定证据链（查询主腿·同号直用已接面）

- **旧主腿**：resetForm :175-184（:176 `getDS("aa80Store_L").setInteraction("REQ-tddf_cont-Q")`＋:177 query→jsid_grid 绑定）＋doSelectAa80 :104-113（:107 setCondition `aaa800=`＋:108 同码 REQ-tddf_cont-Q）＝QS 选中重查同码。母锚 09册 :37 行 16 verbatim `| 16 | 工资细项模板维护(df) | td/d/f/tddf | 工资细项模板维护（02-派遣费用管理.md:5/:33） | aa80Store_L→AA80（aa80Store_L.ds.js:17） | REQ-tddf_cont-Q（tddf_cont.js:108/:176） | aa80Store_L/AA80 | 一致 |`——:108/:176 两锚亲读恰合。
- **ds 三证**：aa80Store_L.ds.js :17 rowSetName `com.neusoft.lemis.apps.entities.baseDB.A.AA80`（pageSize=1000）；aa80Store/aa80Store_Q 同 rowSetName AA80（pageSize=10）。
- **新主腿**：query.js :46-:47（235 批 grep 机械钉·09册 :153 所引「:44-45」系 152 时点行漂·补注在册）TABS df 页签 `{ key: "df", label: "工资细项模板维护", page: "派遣工资 tddf_cont", note: "AA80 模板(SERVICE; doSaveAa80/81 路由在册)", sort: "aae036", q: "REQ-tddf_cont-Q" }`——**q 同号直用＝真实配置消费非码注**。TABS.forEach 全量建网格状态＋gridTabs filter(!t.form)＝df 无 form 标记→页签渲染点击即查。
- **probe219 运行时铁证**：URL verbatim `/interaction/REQ-tddf_cont-Q?page=1&pageSize=10&sort=aae036&order=desc`（点击 #tab-df·reqs 双 patch 在网）。
- **API 直击（232 课四恒行）**：`/interaction/REQ-tddf_cont-Q?store=aa80Store_L&page=1&pageSize=1` → routedTo=LemisBusinessMgrPoJo.query·store=aa80Store_L·**table=AA80**·cols_n=12·rows_n=1·**total=397**。
- **PG 实测**：aa80=**397**（09册 :153「实弹 397 行」152 时点快照恰合未漂）·aa81=617。
- 落点恰合的册面依据＝09册 :219 verbatim「df（tddf）因码为 3 段式中段=页面名反而正确落在 aa80Store_L——同族码两种形态命运相反，恰证中段命中规则的脆弱」（tdda 有意差异 vs tddf 正确落点·对照行 15 :35 亲读）。

## ② R207 亲读段（判词纯一致＋09册节内明注＝「节内明注型」·两半各自立档勿吞勿扩）

- **判词半**：盘点表 :218 verbatim `| R207 | 查询面全图(09) | :37 | 一致 | 工资细项模板维护(df) | 结合部 | 批1 |`——判词行本体无分域注·判词域＝查询主腿通路（母锚三证恰合·本批维持）。
- **节内明注半**：09册 :151-:154 tddf 节亲读——:152 证③「REQ-tddf_cont-Q；aa81Store 明细腿 :35/:39/:137/:142 另挂 REQ-tddf_cont-U 等」＋:153 新侧锚（行漂勘正在册）＋**:154 注记 verbatim「doSaveAa80/doSaveAa81 网关路由在册（[新·代码] InteractionGatewayController.kt:222-233）＝写键通路已备、UI 未挂」**——节内明注显性挂账写键缺面（与 R206 暗注型〔判词行本体无注·暗注在节内〕同族异形：tddf 系「明注」·判词双口径张力弱于 dab 案·故 v1 补注令仅涉 R206·R207 不在令内如实记勿越令擅改盘点表）。
- 形制申报：R207 节内明注型是否需同构补注（盘点表 :218）候指导方裁·本批不预改。

## ③ 明细腿甄别段（235 单义务·237 批 w1 增量勘正＝registry **五码**逐卡亲读＋消费面逐码 grep）

- **REQ 码全录五码**（registry 亲读·全部在册·235 批初录四码系**漏 dialog Q 码**·237 批 w1 增量令补第五卡——指导方 registry 复核新发现·执行方采认·恒行新增「registry 甄别卡数=registry page 同前缀码数」）：
  | REQ | registry method | cont.js 挂点 | 语义 |
  |---|---|---|---|
  | REQ-tddf_cont-Q | query | :35/:39/:108/:142/:176/**:190** | 主腿查询（:108/:176）＋明细重查（:39 删后/:142 存后/:190 行点击带出） |
  | REQ-tddf_cont-U | **doSaveAa81**（服务路由·非通用 update） | :137 | 明细保存腿（doSave :130-148） |
  | REQ-ca7139469c57400aa99fc390fb578490 | update（哈希码） | :35 | 明细删除腿（doDel） |
  | REQ-tddf_dialog_addAa80-Q | query | dialog addAa80.js **:37**（initPage 修改支） | **弹窗修改支回显查询腿**〔237 批 w1 补卡·registry :2572 亲读＝type Q·method=query·stores [aa80Store]·旧源 :34-:45 initPage if(aaa800) 修改支 :36 setCondition＋:37 setInteraction＋:38 query 回调 :40 jsid_form.bind 表单绑定；else 新增支 reset＋addRow 模板不挂码〕 |
  | REQ-tddf_dialog_addAa80-U | **doSaveAa80**（服务路由） | dialog addAa80.js :21 | 弹窗模板保存腿 |
- **甄别细化四条如实申报**：①09册 :152「另挂 REQ-tddf_cont-U 等」的「等」字覆盖 :35 哈希码 REQ-ca7139469（method=update）——非 REQ-tddf_cont-U·逐码正身如上表；②**:190 doCheckSelect（主网格行点击→明细带出）亦挂 REQ-tddf_cont-Q＝09册 :152 未列本挂点·本批补录**（四挂点 :35/:39/:142/:190 中三处系明细重查）；③REQ-tddf_cont-U／REQ-tddf_dialog_addAa80-U 的 registry method=doSaveAa81/doSaveAa80＝**SERVICE 服务路由码**（LemisBusinessMgrPoJo 专属方法·非通用 update 通道）——query.js :46 note「SERVICE; doSaveAa80/81 路由在册」恰合（09册 :154 InteractionGatewayController.kt:222-233 引判同源）；④**REQ-tddf_dialog_addAa80-Q 系 235 批四码甄别漏卡**（弹窗修改支回显查询腿·与新增支 reset+addRow 互补·registry :2572 在册）——237 批 w1 增量令补卡·消费面前缀 grep=0（work/mg_w1_q5.txt grep_exit=1 真值·214 课重定向法）＝**查询备码亦 UI 缺**（弹窗整域未迁判定的组成部分·不翻判定不增立档·如实记）。
- **新前端消费面 grep（逐码）**：REQ-tddf_cont-Q→**1 处实挂**（query.js :47）；REQ-tddf_cont-U→0；REQ-ca7139469→0；REQ-tddf_dialog_addAa80-Q→0（w1 补测）；REQ-tddf_dialog_addAa80-U→0＝**四写码＋一回显查询码通路备而 UI 缺**（09册 :154 明注引判）。

## ④ 真缺口立档 2

- **④P3（强）明细域＋弹窗腿＋写键整域未迁＝「通路备而 UI 缺」**〔09册 :154 明注引判·registry 五码在册〔237 批 w1 增量勘正：235 批「四码」系漏 dialog Q 码·现五码全录 §③·卡数=registry page 同前缀码数恒行〕·异 I037 hq「通路+UI 双缺」如实分记〕：
  - 明细网格腿：jsid_grid_aa81（jsp :49 binding aa81Store·**edit rowEdit singleClickEdit＝行内编辑网格**）6 列（fixed 2：aaa901 码表 lemis_codelist_aaa901＋aaa902；header 4：acb208 码表 lemis_codelist_acb208＋aae019/020/036 三列 readonly meta）——probe219 截图列头 verbatim「工资项目/工资细项名称/冻结标记/经办人/经办机构/经办日期」6 列。
  - 行点击带出：doCheckSelect :187-194（:189 setCondition aaa800＋:190 REQ-tddf_cont-Q）；编辑门 doCheckSelectAa81 :93-102（RowStatus==2＋isModified「请先保存再修改!」）。
  - 保存腿 doSave :130-148（:131 isModifiedAndValidate＋:132-136 RowStatus 2→3＋:137 REQ-tddf_cont-U「保存成功!」＋:140-:145 存后按选中 aaa800 重查）；新增腿 doAddAa81 :150-172（:152 门「请先选择工资模板信息!」＋:156 isModified 门「请先保存再新增!」＋:161-:166 addRow 模板 aaa800＋aae019/020＋aae036 getCurrentDBTime＋:169 setEdit 进编辑）；删除腿 doDel :18-51（:20 单选门「请先选择一条工资细项信息!」＋:26 checkIsHave `select count(*) from AA90 where aaa800=` **关联门**「已经与结算单位关联，不能删除!」＋:31 confirm「是否确定删除该工资明细项目？」＋:34 deleteSelectedRows＋:35 REQ-ca7139469＋:38-:42 删后重查）；**aaa902 重名双门 doAaa902 :53-90**（:62-:64 HQL count 门〔NEWMODIFIED 分支排除自身 aaa810〕＋:66-:73 getCountByHql「该细项名称已经存在，不允许重复。」＋:76-:89 行内 countValue>1 同文案＋editor onChange 挂接 :11＋半角逗号转全角 :55）。
  - 弹窗腿 doAddAa80 :115-128（DialogUtil tddf_dialog_addAa80.jsp「工资模板维护」800×500）＋dialog js doSave :9-28（:12-16 HQL 模板名称重名门〔修改支排除自身 aaa800〕「【模板名称】不能重复!」＋:21 REQ-tddf_dialog_addAa80-U「保存成功!」）＋dialog jsp :18 引 aa80Store.ds.js＋6 字段（aaa801 模板名称/aaa802 是否默认模板 码表/aae013 备注/aae019 经办人 readonly/aae020/aae036）＋保存/关闭双键 :83/:84；新增/修改共用（:1 getDialog aaa800 传值区分）。
  - 4 写键 verbatim（probe219 btns 实拍「新增模板/新增工资细项/保存/删除工资细项」）＝新 df 页签通用查询面零写键·**写键全不点红线**。
  - 候二阶段（TABS 明细子网格或表单形制接线·SERVICE 路由 doSaveAa80/81 网关在册）→池④强。
  - **〔305 批已实施候验·回执 306〕**：df 页签整腿落地（query.js df TABS 项＋dfd* 函数族·「通路备而 UI 缺」翻案＝三写码真消费 grep=0→实挂）：明细网格 6 列**行内编辑**（旧 rowEdit singleClickEdit→el-table 行内 input＝承载形变申报）＋dfdOnMaster 行点击带出（旧 doCheckSelect :187-:194 同锚 REQ-tddf_cont-Q·**aa81Store 显式传**＝301 候选序恒行·sort aaa901 asc＝旧服务端 aa81Store.datastore.xml :131 `orderby="aaa901,aae036"` 首键·次键单列形制不达＝形制申报〔**单311 升格收编**＝引擎多键扩形后前端 dfdLoad 双键真形下发 sort「aaa901,aae036」order「asc,asc」＝旧 :131 双升 verbatim·本句「单列形制不达」申报就此销账·probe311 R2/R2b 双升序对拍 17/17·回执 312〕）＋dfdRowClick 编辑门（dfdDirty=旧 isModified 同构「请先保存再修改!」/「请先保存再新增!」verbatim）＋dfdAaa902 重名双门（服务 count 修改支排自身 aaa810＋行内 countValue 同文案「该细项名称已经存在，不允许重复。」＋半角逗号转全角）＋dfdSave→POST /interaction/REQ-tddf_cont-U＝**doSaveAa81 SERVICE 真消费**（probe305 W4 新行 saved=1＋AA90 按(atb900,atb930)组克隆=0 支/W6 modified 落库/W7 update 通道 __state:deleted 三写面持久化验证）＋dfdDel→AA90 关联门双支（probe305 R5：497→14 行拦/1034→0 行放）＋confirm「是否确定删除该工资明细项目？」＋REQ-ca7139469 同号直用＋dfDlg 模板弹窗 6 字段 800×500 形（**必录门「[是否默认模板]校验未通过」先于重名门「【模板名称】不能重复!」＝门序 UI 实拍** ui305 run4）→REQ-tddf_dialog_addAa80-U＝**doSaveAa80 SERVICE 真消费**（W1 插入＋W3 切换支实弹＝新默认 aaa802='1' 清其余旧默认→外科回迁 1034 守恒复验）＋4 写键「新增模板/新增工资细项/保存/删除工资细项」wb-dsf-tip 漂浮标注＋⭐**弹窗修改支死路径定谳（净发现）**＝旧 dialogData{} 唯一入口恒空不可达（doAddAa80 :115-:128 DialogUtil 无 dialogData 传值→REQ-tddf_dialog_addAa80-Q 回显码死路径）＝新侧仅新增支可达＝旧同款如实记＋⭐**勘A 编辑态拷贝缺陷自勘修复**（初版 dfd.edit=Object.assign 拷贝致模板 `dfd.edit===s.row` 永假→行内编辑态永不激活＝API 探针盲区〔直发 rows 测不到〕UI 级复验逮住→改行实例 dfd.edit=row＋editOrig 拷贝作脏判基线＝ui305 edit_activated 实证）。
- **④P4（弱）QS 两列 popup＋条件族未随迁＋死 ds 引用**〔并案〕：QuickSearch jsp :40（popup structure 2 rows「模板名称 aaa801/是否默认模板 aaa802」·defaultText「请输入工资模板名称进行查询」·configId=tddf_aa80）未随迁（新侧通用条件行形制·QS 三列 popup 未随迁同款口径第 7 例）；aa80Store_Q.ds.js 被 cont.jsp :19 加载而 cont.js 全卷零引用＝**死 ds 引用**（活加载零消费·同 I037 tc9uStore 死引用族但系 jsp 层非注释内）；旧主网格 5 列无 toolbar export/print＝无导出两侧同款→池④弱。→**〔305 批已实施候验·回执 306〕**：QS 两列 popup→df 页签通用条件行＝**承载形变申报**（A45/299 先例族·I046 册 ⑤1「QS popup 未随迁」不立档口径同族）＋死 ds aa80Store_Q＝死面不搬如实记（新侧无此 ds·活加载零消费旧同款自然消失）＋列族超集型形制维持（TABS 默认 12 列·probe305 R1 cols_n=12 恰合）＋QS 选中重查同码细节=通用条件行查询同构。

## ⑤ ⑤1 形制注（不立档·如实记）

- **进页自动查询形变**：旧 page_init :13 调 resetForm :175 即查＝probe219 旧页 `POST /rcpq/ria_pojo.do?method=action&` action POST 铁证〔REQ 码在 POST body 不现 URL＝217 批课再现〕vs 新 lazy-load 点击页签即查。
- **排序形变**：旧 ds 无排序键（pageSize=1000 拉全量 client 分页 orderType:'client'）vs 新 sort=aae036&order=desc 通用排序。〔**305 批勘正**：本条系客户端层观察——服务端实锚亲读＝rainbowpq `src/main/resources/com/neusoft/lemis/apps/lemis/td/d/f/applicationContext-aa80Store_L.datastore.xml:123` `orderby="aaa802 desc,aae036 desc"`（旧 ds.js orderType:'client' 系前端分页形制·服务端 SQL 仍带 orderby）＝旧主网格有服务端排序·新 df 主面 sort=aaa802 desc 与旧首键恰合＝「排序形变」口径勘正为排序两侧同款（首键·次键 aae036 QueryExecutor 单列形制不达＝形制申报〔**单311 升格收编**＝引擎多键扩形后前端 df 主面双键真形下发 sort「aaa802,aae036」order「desc,desc」＝旧 :123 双降 verbatim·本句「单列形制不达」申报就此销账·probe311 R1/R1b 双降序对拍 17/17·回执 312〕）；明细 aa81Store.datastore.xml :131 `orderby="aaa901,aae036"` 同法核＝新 sort aaa901 asc 首键恰合〔单311 同法升格＝dfdLoad 双键真形 asc,asc·见 :45 行随记〕〕
- **列族＝超集型无漂移（形制注·与 I038/I051/I046/I041 交集型漂移相反）**：旧主网格 5 列（aaa801/aaa802/aae019/aae020/aae036）**全列⊂**新默认 12 列（baz001/baz002/aaa800/aaa801/aaa802/aae013/aae011/aae017/aae036/aae019/aae020/aae022·截图「字段(12/12)」verbatim·API cols_n=12 恰合 AA80 全列直通）＝旧无缺席·新超集——超集形制如实记勿按交集型口径立档。
- **QS 选中重查同码**（doSelectAa80 :104-113）系旧侧交互细节·新侧通用条件行替代。

## ⑥ 死组（申报不占行）

- cont.js 全卷零注释死（connect 7 条 :4-:12 全活）＝⑥死组仅 jsp 层死 ds 引用 aa80Store_Q（已入 ④P4 弱·此处不重复占行）。

## ⑦ probe219 四段＋API 直击＋探针课

- **旧 tddf（8091）**：btns 4 verbatim「新增模板/新增工资细项/保存/删除工资细项」＋flds 49＋gridRows 98（双网格结构行）＋TitlePane/FieldSet「工资模板信息/工资细项信息」＋主网格 9 行实数据（通用模板（勿删）aaa802=1…2020-12-09）＋分页「本页共397条记录 共397条记录」＋明细 0 行（未选主行）＋reqs `POST /rcpq/ria_pojo.do?method=action&` 进页自动查询铁证＋**4 写键红线全不点**＋pgerr 0。
- **旧 tdgj（8091·乙册共段）**：见 I022 册。
- **新 8080 tab-df**：tabhit+rendered 双 true＋reqs 铁证 REQ-tddf_cont-Q verbatim（sort=aae036&order=desc）＋截图「字段(12/12)」verbatim＋12 列两行式表头实拍＋10 行实数据（与旧同源 通用模板(勿删)/校医院(劳务)…）＋pgerr 0。
- **API 直击双通**：df→table=AA80 cols_n=12 total=397；tdgj→table=AA03 cols_n=4 total=4（五字段全录 probe219_live.json）。
- **探针课**：t1 课两录再现（ths 全 DOM 24 th 前 12 系字段面板隐藏元数据表 atc0a0 族＝真默认列以截图为准；cols_btn 打印「字段(12/42)」系 DOM 残留·截图渲染后「字段(12/12)」系真值）；**新 approval 域 reqs 默认带首签请求**（tdga aa92Store/aa93Store 两请求先于 tdgj·点击页签法后目标 REQ 在网＝判定以目标 REQ 命中为准）。

## ⑧ 错配六卷＋双副本

- 错配六卷全零（grep_exit 真值经文件重定向·产物 work/mg_df_*.txt/mg_gj_*.txt）：tddf 卷 `tdda|tddab` PCRE 零（mg_df_fam.txt·td/d/ 族一字差互锁）＋tddf 卷 tdgj 串零（mg_df_gj.txt·查询/审批域互斥）＋tdgj 卷 `tdgf|tdgi|tdgg|tdgh` PCRE 零（mg_gj_fam.txt·GRIDS 十页签一字差族互锁）＋tdgj 卷 tddf 串零（mg_gj_df.txt·域互斥反向）＋word-boundary 全域集外双零（mg_df_oob.txt/mg_gj_oob.txt·td/d/f 与 td/g/j 归属单一）。
- **双副本 diff -rq 全 IDENTICAL**：td/d/f 8=8 文件（cont jsp/js＋4 ds＋dialog jsp/js）＋td/g/j 3=3 文件（cont jsp/js＋aa03Store.ds）〔真路径=src/main/webapp/pages↔work/rcpq_backup_20261126_pre_fresh/lemis/pages·228 裁准形制〕。

## ⑨ title 四证（无出入✓·无裁决段）

- worklist 位52「工资细项模板维护」＝盘点表 :218 行名「工资细项模板维护(df)」＝09册 :37 行名同＝query.js :46 label「工资细项模板维护」＝旧 jsp TitlePane「工资模板信息」（栅栏题·页名语源 02-派遣费用管理.md:5/:33 两处登记同名）——**四处页名同名无出入**（栅栏题「工资模板信息」系旧页内 TitlePane 非页名·如实记）。

## ⑩ PG 实测汇总

- aa80=397（API total 恰合·09册 :153 快照恰合未漂）·aa81=617（明细基数备）·aa03=4（乙册）。

## ⑪ 清册联动预告（235 批·python 实算闭合）

- 档位 52→54 两行（I023＝①1④2⑤1=4 行档〔立档 2〕·I022＝①1⑤1=2 行档〔立档 0〕）＋§二标题 139→141＋立档节 I023 节 2 行（池④强+弱）＋§三(a) 129→131（pending 130·池④ 63→65 强 32 弱 32）＋§四 128→130＋池④随动＋§六 +2 源行（52→54）＋合计行 139→141（131a+9b+1c）·自查正则照 link_231.py 先例（seg 切分＋I\d{3} 全口径·234 验收恒行）。

## ⑫ 遗留申报

- 09册 :153 行漂标注式勘正已落（本批·原引文不动·「实弹 397 行」快照恰合未漂如实记）。
- R207 节内明注型是否需盘点表 :218 同构补注（v1 同族）——候指导方裁·本批不预改。
- 明细域＋弹窗＋写键候二阶段（SERVICE 路由在册·接线形制候选＝TABS 明细子网格/表单编辑）。〔**305 批兑现＝本遗留关闭**：整腿已接线（SERVICE 双码真消费·4 写键挂活·probe305 16/16＋ui305 16/16 实弹在档）〕
