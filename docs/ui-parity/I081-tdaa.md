# I081-tdaa 新签单位协议申请（B1 第 31 份·213 批）

> 项定位：旧 td/a/a/tdaa_cont.jsp（单位协议档案域·10册审批面表行12）｜新工作台「审批·参数协议」?tab=approval&sub=tdaa（approval.js tdaa 区块）。
> 判定：**已接（主体四腿）**——①暂存腿 `REQ-tdaa_cont-Save` 同号直用→`TdaProtocolCases.saveAgreement`（:36-53）＝旧 tdaaService.doSave（:35-58）逐段同构（TB90 落库+SEQ 取号 :40-41／TB91 新建支 atb91z=atb900 :43＋atb912 强制'1' :44＋atb910 回写 :47-48）；②提交腿 `REQ-tdaa_cont-Commit` 同号直用→`commitAgreement`（:63-118）＝旧 doConfirm JS 三步+doCommit 服务端全链（atb903 HQL PG 方言转写（语义 verbatim·214 验收勘误随手精化）:123-126↔旧 :138-139／atb90r'2' :74/atb912'2' :77↔旧 :140-141／TB93 自建 :90-116↔旧 :79-102·**发现4 表述精化见下**）；③读腿 `REQ-tdaa_cont-tb90Store-Q` 同号直用（registry :10086·approval.js :205）＝旧 tb90Store 同 store（形态形变：旧 QuickSearch 单位快选→表单无网格 vs 新网格+表单工作台化·10册已判口径维持）；④结算单元弹窗三通道（tb93Store query :10020/save :10033＋proc PKG_SYNCHR_UPDATE.PRC_变更结算单元名称·TdInfraCellNameProc :578-584→changeCellName :482-500 三 UPDATE tb93/tc93/tc90 :492-494）。×真缺口＝**读腿暂存过滤+qsSelect 四分支状态守卫未随迁**（池②×2 行·立档）＋**表单预置族/附件键收窄**（池④弱·立档）。×有意差异＝TB93 提交门未迁+新侧自动建（§三 G 段·tip 文案勘正候选⑤·**214 裁准＝⑤台账收编 A53＋tip :548 文案已随 215 勘误批改**）＋doDel 物理删三表＝铁律8 retrofit 单列候选（注记不立档·**214 裁准采认＝清册 §五清单候选·不计 pending**）。×旧死族不搬＝非缺口（孤儿查询页整文件死+两孤儿 ds·如实记）。
> ③.9 计数：①3②2④1⑤1＝**7 行**（⑥死组申报不占行·立档 3）。

## ① 项定位（三证）

- 旧：td/a/a/tdaa_cont.jsp（456 行·宿主）＋tdaa_cont.js（928 行·23 函数）＋弹窗 2 对（tb93 271/555 行·query 189/127 行＝**孤儿**）＋ds 12 件；审批.md :351-:383；10册 :42 表行12＋§4.1 :215-:233。菜单=审批面「新签协议申请」。
- 新：rcpq-web/src/main/resources/static/js/pages/approval.js tdaa 区块（state :65-66·函数 :199-257·模板 :531-571）＋TdaProtocolCases.kt（342 行·com/jlrc/rcpq/service/td/）＋TdInfraCases.kt :578-584。菜单=工作台「审批·参数协议」→「新签协议申请」页签（深链接 ?tab=approval&sub=tdaa）。
- ds 三证：tb90Store.ds.js :17 rowSetName …baseDB.T.TB90（12 ds 族 4 装载 8 备用·双副本 16 文件 IDENTICAL 0 diff）；interactions.json tdaa 域 6 码全在册（:10020/:10033/:10046/:10058/:10072/:10086/:10100/:10114）；**registry 在册前端零引用死挂 3**（tb91Store-Q :10058/tb90Store-Save :10072/dialog_query-Q :10046——⑥死组如实记）。

## ② 旧系统全链（按键级·三层存活性核查 213 新规首执）

### 宿主页 7 键＋QuickSearch 2（三层全活·③层两页均非页签容器全目录 grep removeChild 零命中）

| 键 id | label | 通道 | 三层判定 | file:line |
|---|---|---|---|---|
| btn_save | 暂存 | REQ-tdaa_cont-Save(M)→tdaaService.doSave＋回查 REQ-tdaa_cont-tb91Store-Q | ①活 :45 ②可见（保存中 setVisible(false) :220 成功后 :247 复显＝瞬态非死）③过 | jsp:400；js:45/:219-256 |
| btn_confirm | 提交到审核 | 前置 TB93 计数门 HQL(:129)→**JS 三步 :138-150**→REQ-tdaa_cont-Commit :152→saveWithOther(tb91) :153 | ①活 :47 ②可见 ③过 | jsp:401；js:47/:119-170 |
| btn_del | 删除 | REQ-tdaa_cont-tb91Store-Q 查 tb93(:186)→REQ-tdaa_cont-tb90Store-Save 两支(:190/:197)·**TB90+TB91+TB93 三表物理删** | ①活 :46 ②可见 ③过 | jsp:404；js:46/:172-215〔铁律8 retrofit 单列候选·214 裁准采认＝清册 §五〕 |
| btn_add | 新增协议 | 纯前端 resetFormTb90:582（30 项默认预置 :585-617） | ①活 :43 ②可见 ③过 | jsp:403；js:43/:582-626 |
| jsid_reset | 清屏 | 纯前端 resetForm:573 | ①活 :44 ②可见 ③过 | jsp:402；js:44/:569-571 |
| jsid_tb93 | 结算单元 | 弹窗 tdaa_dialog_tb93.jsp（REQ-tdaa_dialog_tb93-tb93Store-query/save） | ①活 :41→doAddTb93:285（dialogData 13 字段 :311-325）②可见 ③过 | jsp:398；js:41/:285-:329 |
| jsid_upload | 附件管理 | 弹窗 az/a/a/azaa_dialog_filelist.jsp（tableName TB90） | ①活 :42→doFile:332 ②可见 ③过 | jsp:399；js:42/:332-350 |
| qs_1（toolbar） | 输入单位名称或协议编号查询已签协议信息 | **硬过滤 `atb90r='1' and atb90t='1' and atb90p<>'0'`**(:37-38)→onSelect→qsSelect:55 三 store 链（ab01:60→tb90:66→tb91:70）＋**四分支状态拦截文案 :92-114**（'2' 已提交待审核/'3'+atb90p='0' 续签冻结/'3' 转变更模块/'4' 打回转审核） | ①活 :36 ②可见 ③过 | jsp:30；js:36/:55-117 |
| qs_aab004（表单内） | 单位名称（configId=azaa_ab01） | onSelect→doSelectAb01:558（REQ-tdaa_cont-tb91Store-Q :561·**registry stores 四 store 同组别名通路**） | ①活 :18-19 ②可见 ③过 | jsp:46/:49；js:18-19/:558-567 |

域联动 connect 12 组全活（form_aab301/aab311/aab321→五险比例联动 :24-26；jsid_atb904/y :28-29；form_atb90d~i :30-35→AA94/AA95 六险费率联动 doChangeShebbl:628/doChangeYibbl:679/doChangeGjjbl:750·getValueByHql 9 处）。**注释死 connect 1 处**：js:23 doChangeWxbl（:798-928 131 行旧版五险联动＝死函数⑥死组）。

### 提交腿 JS 三步 verbatim（tdaa_cont.js:137-153·R228「发现4」关键锚·cat -n 实文）

- **步① 协议编号生成 :138-139**：HQL `select to_char(sysdate,'yyyyMM')||lpad(nvl(max(substr(atb903,7))+1,1),4,'0') from TB90`（第 7 位起 4 位序号 max+1·无锁并发可重号＝01卷 :9 已记）写回 tb90Store.atb903；
- **步② 状态迁移 :140-143**：tb90.atb90r '1'→'2'（:140）＋tb91.atb912 '1'→'2'（:141）＋tb91.aab00e/aab004 自 ab01Store 回填（:142-143）；
- **步③ 提交参数 :144-150**：DataCenter 传 aab004（:145）＋aab998（有则 :147 无则**空串** :149）→:152 REQ-tdaa_cont-Commit/:153 saveWithOther 上行＝服务端 doCommit :65-67 map.get 实参来源。

### 弹窗族（tb93 活·query 孤儿死）

- **tdaa_dialog_tb93.js**（555 行·15 函数）：page_init :15（6 connect :18-23＋**initPage :39→:428-437 弹窗打开即自动查询 tb93Store_list＋doAdd :433**＝自动查询只读 safe）；doSave :82（名称唯一 HQL 门 :92/:94＋TC93 当月工资门 :105＋五分支 REQ-save :110/:129/:139/:147/:155＋**proc PKG_RCPQ_WY.PRC_SET_TC93 工资同步 :112-126**）；doSaveAab004 :166（**proc PKG_SYNCHR_UPDATE.PRC_变更结算单元名称 :170-183**·atb930 空守卫 :184-186「请选择一个结算单元！」）；doDel :194（TB93 计数门 :199＋**TC90 人员存在门 :200**「该结算单元存在人员信息，无法删除」:202＋「派遣协议至少要有一个结算单元」:206→deleteSelectedRows :214）；doAdd :439（min(atb930) :442→有单元复制最早单元 25 字段 :456-493＋atb90ae'02'/六险'1' :486-492）；注释死 6 函数 :294-426（含 debugger :409）＋注释死 connect 6 处 :29-34。已知锚三点全中（:53/:110-155/:238）。**旧侧网格缺陷面如实记**：jsid_grid 29 header 列中 atb90e（医疗）重复两次（jsp :53/:55）＋atb90f（失业）列缺席＝旧自身渲染缺陷（不搬注记）。跨页复用 3 处（tdaa_cont.js:305/tdab_dialog_xq.js/tdac_cont.js）＝01卷「共享组件」吻合。
- **tdaa_dialog_query.jsp/js（189/127 行）＝孤儿页（文件级死·非缺口）**：5 键 connect 全活（:14-19）＋grid_1 22 列＋条件 15 字段＋doQuery 硬条件 `aae017='用户机构' and atb90r<>'2' and atb90r<>'3' and atb90r<>'5'`（js:61）——但**全 webapp 零 DialogUtil.showDialog 打开点**（唯一引用=applicationContext.xml:89 后端 bean 装配）；REQ-tdaa_dialog_query-tb90Store-Q（registry :10046）在册＝死通路如实记。三层判定＝③层文件级死。
- **两孤儿 ds**：tb90Store_tb90_contactsSet.ds.js（632 行·TB90_CONTACTS 子集）＋ab01Store_ab06Set.ds.js（784 行·AB06 子集）——全 webapp 零 script include＝前端死文件（⑥死组）。

### 条件域/网格

- 宿主页**无条件表单无网格**（10册 :42「单位快选→表单无网格」亲读吻合）——条件面=qs_1＋qs_aab004 两 QuickSearch。
- 后端 service：tdaaService.java（107 行 CFR）：doSave :35-58（TB91 新建支 atb91z :46/atb912='1' **:47**/atb910 回写 :50-51）；doCommit :60-105（map 取 aab004/aab998 :65-67→TB93 空则自建 :76-102：atb931=aab004 :83/atb90ad/aab998 :84-85/atb934="02"/atb935="1" :86-87/八字段抄 TB90 :88-95/经办五件 :96-100——**`:61 new SysUserInfo()` 空对象→经办字段全空＝旧缺陷面（01卷 :46 已记·亲读坐实）**）。

## ③ 新系统全链（approval.js tdaa 区块＋TdaProtocolCases）

| 键 | label | 端点/通道 | file:line |
|---|---|---|---|
| 表格行选 pickTdaa | — | 回填 TB90COLS 9 列表单·**无状态守卫** | approval.js:210-213（挂 :532） |
| 暂存 tdaaSave('save') | 暂存 | POST /interaction/REQ-tdaa_cont-Save `{tb90,tb91,aae011}`（**无 aab004/aab998**） | approval.js:215-226（REQ :221） |
| 提交到审核 tdaaSave('commit') | 提交到审核 | POST /interaction/REQ-tdaa_cont-Commit | approval.js:222（tip :547-550 note「TB93 门在过程内」→**与实现不符＝tip 勘正候选⑤·214 裁准采认＝文案已随 215 勘误批改**） |
| 结算单元 loadTb93 | 结算单元 | GET REQ-tdaa_dialog_tb93-tb93Store-query（弹窗打开即查） | approval.js:227-234（REQ :230·**10册 :232 漂-2 已亲核**） |
| tb93 行选 pickTb93 | — | 回填 atb931/atb900/bbb002/atb932/atb933 | approval.js:235-239（挂 :558） |
| tb93 保存 saveTb93 | 保存 | POST REQ-tdaa_dialog_tb93-tb93Store-save（rows 整行） | approval.js:240-247（REQ :242） |
| 同步结算单元名称 syncTb93 | 同步结算单元名称 | POST /proc/PKG_SYNCHR_UPDATE.PRC_变更结算单元名称（守卫 :249-250＋成功文案「三表同步改名完成 (tb93/tc93/tc90)」:254） | approval.js:248-257（proc :252-253）→TdInfraCellNameProc（TdInfraCases.kt :578-584·procName :580→changeCellName :482-500：tb93.atb931 :492/tc93.atb931+aab004 :493/tc90.aab004+atc90x :494·**no-op 语义 :477-481**：atb931 null 或 tb93 查无→appCode=1 静默＝宽松于旧守卫·如实记） |
| 清屏 newTdaa | 清屏 | 仅清表单（**无 30 项默认预置**＝收窄） | approval.js:214（挂 :555） |
| 读腿 loadTdaa | —（无查询键·页签激活 :386 或翻页 :535 懒加载） | GET REQ-tdaa_cont-tb90Store-Q `{store,page,pageSize}`（**无条件参数全表**） | approval.js:201-209（REQ :205） |

- 网格 8 列（:533 atb900/atb903/atb904/atb905/atb907/atb90a/atb90r/aae100）＋表单 TB90COLS 9（:200）＋审核域 au 3 字段（atb911 默认"11"/atb912 默认"2" :65·**atb912 新建支被服务端强制回"1" :44＝前端默认值仅提交腿前可见无实义·如实记**）。条件域**无**（st.tdaa 无 q 字段 :65）。
- **saveAgreement :36-53**（@Transactional :36）：toEntity→persist/merge :40→flush SEQ_TB90 取号 :41→TB91 无主键支 :42-48（atb91z=atb900 :43＋**atb912 强制'1' :44**＋persist :45＋flush SEQ_TB91 :46＋atb910 回写 :47-48）→return {atb900,atb910}。类头申报 :16「语义来源：旧 tdaaService.doSave/doCommit+tdabService.doContinue（规格重写）」。
- **commitAgreement :63-118**：签名含 aab004/aab998 透传参 :64-69（网关取 body InteractionGatewayController.kt:484）；atb900 空 throw :72/atb903 空→nextAtb903 :73；**atb90r="2" :74/atb912="2" :77**；**AB01 直查兜底 :78-84**（aab00e/aab004 回填 :81-82＝旧 :142-143 等值承接；`effAab004 = aab004 ?: ab01?.aab004` :83/`effAab998 = aab998 ?: ab01?.aab998 ?: ""` :84）；TB93 批次构建 :90-116（existing 空才建·atb900_1 :93/**atb931=effAab004 :95/aab998=effAab998 :97/atb934="02" :98/atb935="1" :99**/八字段抄 TB90 :100-107/TEST 五要素+aae036=now :108-113）；atb903 HQL **PG 方言转写**（nvl→coalesce/substr→substring/sysdate→now·第 7 位起 max+1 lpad4 语义 verbatim·「verbatim」用词精化＝214 验收勘误随手）:123-126↔旧 :138-139。
- **「发现4」表述精化（R228 判定维持·表述勘正）**：10册原表述「JS 三步未随迁→TB93 批次 atb931/aab998=null」按现行实文不成立——现行代码**无硬置 null**：atb931/aab998=透传参数优先（:64-69）＋AB01 直查兜底（:78-84）＋双双落空才 null/""（:83-84）；而**新前端恒不传此二参**（approval.js:221-222）→网关 :484 恒 null→TB93.atb931/aab998 完全由服务端 AB01 直查供给。准确表述＝「**aab004/aab998 前端透传腿未随迁，由服务端直查 AB01 等值替代**」（aab998 落空兜底**空串**非 null＝与旧 :149 空串语义一致）。旧侧 :61 空 SysUserInfo 经办全空缺陷→新侧 TEST 五要素 :108-113＝有意差异（试点占位·02册先例同族如实记）。

## ④ 覆盖判定与计数（③.9）

| # | 类 | 内容 |
|---|---|---|
| 1 | ① | 暂存腿 REQ-tdaa_cont-Save 同号直用→saveAgreement :36-53 同构（atb912='1' 强制+atb91z+atb910 回写全同） |
| 2 | ① | 提交腿 REQ-tdaa_cont-Commit 同号直用→commitAgreement :63-118（JS 三步全承接·atb903 HQL PG 方言转写〔语义 verbatim·214 验收精化〕） |
| 3 | ① | 读腿 REQ-tdaa_cont-tb90Store-Q 同号直用＋tb93 弹窗三通道（query/save/同步改名 proc 同名直调） |
| 4 | ② | **读腿暂存过滤未迁**（旧 qs_1 硬过滤 atb90r='1' and atb90t='1' and atb90p<>'0' :37-38 vs 新无条件全表 :205）→池② P3→**已实施候验**（299 批摘池·清册 P3 行随动＝读腿 qs_1 硬过滤三条件挂 approval.js tdaa 读面 __fx） |
| 5 | ② | **qsSelect 四分支状态守卫未迁**（'2'/'3'+'0'/'3'转变更/'4' 四文案 :92-114 vs 新 pickTdaa :210-213 无守卫）→池② P4→**已实施候验**（299 批摘池·清册 P4 行随动＝pickTdaa 四守卫 2/3+0/3/4 四文案 verbatim） |
| 6 | ④ | **表单预置族+附件键收窄**（resetFormTb90 30 项默认 :585-617＋atb913 自动文案 :231＋新增腿回填 :225-227＋jsid_upload 附件管理弹窗 vs 新 newTdaa 仅清空+无附件键）→池④弱 P5 |
| 7 | ⑤ | TB93 提交门形变（旧 doConfirm :129-132 门「请至少新增一个结算单元!」未迁 vs 新自动建 :90-116）＋tip（元素区间 :547-550·note 属 :548〔217 勘误批 n③ 精化＝:548→区间引用·cat -n 实锚 note 行 :548/按钮 :549〕）「TB93 门在过程内」与实现不符＝**tip 勘正候选⑤·214 裁准＝⑤台账收编（总账 A53·215 勘误批 m 入账）＋tip 文案已改** |

⑥死组申报（不占行）：孤儿查询页整文件死（5 键活但零打开点）＋两孤儿 ds（632/784 行）＋注释死 connect 1（doChangeWxbl 131 行死函数）＋tb93 弹窗注释死 6 函数+6 connect+debugger＋registry 死挂 3（tb91Store-Q/tb90Store-Save/dialog_query-Q）＋doDel 三表物理删（铁律8 retrofit 单列候选）＋tb93 网格 atb90e 重复/atb90f 缺席（旧自身渲染缺陷不搬）＋旧 :61 空 SysUserInfo 经办全空（不搬注记·新 TEST 五要素替代）。

**立档 3 行**（池②×2＋池④弱×1·pending (a)）。

## ⑤ 测试数据与隔离月

- PG 实测：tb90 935 行（旧 925·差 10＝同步窗口期新增如实记）＋tb91 atb912='1' 仅 3 行（暂存态存量）＋SEQ_TB90/SEQ_TB91 取号链在册。夹具候选=暂存协议一条（atb90r='1' atb90t='1'）走暂存→提交全链（atb903 序号生成+TB93 自建+TB91 盖章）；TB93 门形变面＝隔离月对拍必列（旧门拦 vs 新自动建·提交后 tb93 行数差）。
- 同步表口径：TB90/TB91/TB93 均在同步族（PG 侧只读不改造铁则）——暂存测试行写同步表＝两次同步之间窗口期操作＋行打 `__probe` 标记隔离（bp 族先例）。

## ⑥ 人工复测（probe208·213 批）

- verdict=true（work/probe208_live.json＋tdaa_live.png＋new8080_tdaa_live.png·写键全未点·pageerrors 全程 0）：旧 8091 tdaa 主面装载＝**无自动查询无写库（safe 形）**·宿主键 label 实拍（暂存/提交到审核/删除/新增协议/清屏/结算单元/附件管理）＋typeof 五函数全 function＋azab 表单 25 label 全读（含 _customlabel 关联经办人＝审批.md 漏登第四例印证）；新 8080 ?tab=approval&sub=tdaa 深链接直达＋查询实弹 **grid 12 行**＝REQ-tdaa_cont-tb90Store-Q 通路实弹。
- 双副本：td/a/a/ 16 文件 IDENTICAL 0 diff（第二副本=work/rcpq_backup_20261126_pre_fresh/lemis/pages/·任务书路径口径勘正注记）。

## ⑦ R 核销

| R | 盘点表锚 | 判 | 回源实锚 |
|---|---|---|---|
| R228 | 盘点表 :239「审批面(10)｜:42｜一致（查询/暂存/tb93/同步腿）＋发现 4（提交腿三处）｜新签协议申请(tdaa)｜结合部｜批1」 | **亲验保留** | 10册 :42 表行12 verbatim 吻合（td/a/a/tdaa＋tb90Store→TB90＋tdaa_cont.js 六锚＋tb90Store/TB90 925 行）＝本册 P1-P3 母锚；**两元第二元**：行内六锚全部 tdaa_cont.js/tdaaService.java tdaa 域实文（agent 逐锚亲核吻合·10册锚口径=交互行锚非函数行锚已注记）＋「新签」跨域预警核验：tb90Store/TB90 域自证协议档案域·零 TC90/TC9W 混入＝未吸 I009 ✓〔214 验收勘误随手精化：「零 TC90/TC9W 混入」按 16 文件全 grep 口径不确——tdaa_dialog_tb93.js:200 `select count(*) from TC90 where atb930=` 实有 1 处字面命中＝册内②节已登记的 TC90 人员存在删除门·TB93 结算单元业务自身合法跨表引用非社保报增域混入；准确表述＝「**R 归属零混入＋tb93 弹窗 TC90 删除门系册内已登记合法引用**」〕。「发现4」三处＝JS 三步 :138-150 verbatim 亲读＋服务端 :60-105 亲读＝判定链成立**判维持·表述精化**（③节） |
| R237 | 盘点表 :248「审批面(10)｜:305｜一致｜tdaa 暂存｜写表金额状态｜批1」 | **亲验保留** | 10册 :305 表行10 verbatim 吻合（doSave TB90 落库+TB91 新建 atb912='1'/atb91z 关联 tdaaService.java:35-58↔saveAgreement TdaProtocolCases.kt:33-50·**现行实锚 :36-53＝+3 漂如实注记**）＝本册 P1 母锚 |

## ⑧ 候裁

1. 池② P3/P4＋池④弱 P5 三行补面排期（候指导方裁·与 I118 P3/I084 P5 同族批）。
2. TB93 门形变＋tip（元素 :547-550·note 属 :548）文案勘正（**214 裁准＝⑤台账收编采认：总账 A53 入账＋tip 文案已随 215 勘误批改**）。
3. doDel 物理删三表＝铁律8 retrofit 单列新增候选（§五·候裁→**214 裁准＝清单候选采认·已入清册 §五〔不计 pending·213 批注记不立档口径维持〕**）。
4. 同步改名 no-op 语义（新后端静默 vs 旧前端守卫+errMsg）＝宽松差异如实记·候裁归⑤。
5. 10册 :331-332 §7 发现4 条目行锚漏改（旧 :143/:142/:146-151→实 :140/:138-139/:145-149）＝行漂申报候选归对账批＋10册 :232 漂-2 同批（**214 裁准＝归对账批采认**）。
6. 附件管理/联系人等附属键族补面归属（azaa 页已有对应件＝跨页收窄注记·候裁）。
