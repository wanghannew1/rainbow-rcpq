# I065-azaa 单位基本信息维护（B1 第 33 份·215 批）

> 项定位：旧 az/a/a/azaa_cont.jsp（单位档案域·树+表单·10册审批面表行9）｜新工作台「审批·参数协议」?tab=approval&sub=azaa（approval.js azaa 区块·页签名「单位维护」）。
> 判定：**已接（主体三腿：查询/保存/联系人）**——①查询腿 `REQ-azaa_cont-ab01Store-query` 同号直用（registry :10851·approval.js :128）；②保存腿 `REQ-azaa_cont-ab01Store-Update` 同号直用→`AzCases.saveUnitTree`（:48-76）＝旧 azaaService.update 逐段同构（**TC90/TC90_LIST 四条冗余同步 verbatim 同构** :66-73↔java:62-65＋**PRC_CREATE_CHILD→rebuildUnitChildIndex :243-268 等价**·R234 判「一致（逐条对齐）」维持）；③联系人两腿 Q+save 同号直用→`saveContact`（:80-91·aab078='1' 唯一化 bulkUpdate 同构）。×真缺口＝**新增腿整腿未迁**（树右键 doNew 族·池④强）＋**附件管理整域未迁**（filelist+bdfj+SYS_FILE 三腿零移植·前端 disabled tip 如实记·池④强）＋**联系人经办三件套缺写＋rebuild 操作人形变**（aae019/020/036 恒 NULL＝I066 aae036 同形态·池③改挂候选·候裁）＋**附属键族/面收窄/前端三门未迁**（池④弱）。×有意差异＝**删除键未渲染**（旧 jsid_del 物理 DELETE AB01 单行不清理 AB07/SYS_FILE/子节点＝旧缺陷面·新侧不搬·铁律8 retrofit §五候选·不计 pending）＋AuditLog 留痕增强（/interaction 全写腿 wb_audit_log＝新侧增强如实记）＋单 Hibernate 流程 vs 新单事务＝**无 azab 式事务形状差**（A52 不适用本页）。×形状形变＝树导航→平铺网格+分页（10册 :146 注记维持）。
> ③.9 计数：①3④4⑤1＝**8 行**（⑥死组申报不占行·立档 4）。

## ① 项定位（三证）

- 旧：az/a/a/azaa_cont.jsp（332 行）＋azaa_cont.js（509 行）＋4 ds（ab01Store/ab07Store/ab07Store_list/sys_fileStore·rowSetName :17 四件 …baseDB.A.AB01/AB07＋S.SYS_FILE）＋弹窗三对（contact 163/91·filelist 100/151·bdfj 42/81）；审批.md 证①（**rainbowpq 原版 azaa 段 :282-307·新仓 legacy 镜像 :286-311 偏移 +4＝双副本不同步注记·引证以 rainbowpq 原版为准**；:300 登记的 checkIsHave AB07 门取自 contact.js:16-35 注释死块＝证①单点失真·以服务端 bulkUpdate java:86-90 为准）；10册 :39 表行9＋§2.3 :131-148＋§6 行17 :312。菜单=单位基本信息管理→单位基本信息维护。
- 新：approval.js azaa 区块（state :61-62·函数 :125-165·模板 :448-486·tip 4 件五件套 verbatim :451/:462/:466/:470）＋AzCases.kt（500 行·com/jlrc/rcpq/service/az/·saveUnitTree :48-76＋saveContact :80-91＋rebuildUnitChildIndex :243-268·网关 azRoute InteractionGatewayController :543/:544）。菜单=工作台「审批·参数协议」→「单位维护」页签（深链接 ?tab=approval&sub=azaa）。
- registry 7 REQ 全清单（Q3+M4）：:10851 query/:10862 save/:10873 Update/:10884 filelist-query/:10895 filelist-save/:10906 contact-query/:10918 contact-save——新旧 XML 一一对应（**:10862 非 213 批 I066 册所记「死挂」＝删除腿专用通道·勘正申报 §⑧**）。
- 双副本：az/a/a/ 12 文件 IDENTICAL 0 diff（215 批实测·真路径=rainbowpq work/rcpq_backup_20261126_pre_fresh/lemis/pages/）。

## ② 旧系统全链（按键级·三层存活性核查）

### 宿主页 4 键＋树右键 2＋QuickSearch 3（全活·无网格无页签）

| 键 id | label | 通道 | 三层判定 | file:line |
|---|---|---|---|---|
| jsid_concat | 联系人 | 弹窗 contact.jsp（空 aab001 守卫「请先保存单位基本信息!」:471-473） | ①活 :21 ②可见 ③过 | jsp:320；js:21/:468-489 |
| jsid_file | 附件管理 | 弹窗 filelist.jsp（dialogData{keyValue:aab001,tableName:"AB01"}） | ①活 :22 ②可见 ③过 | jsp:321；js:22/:491-510 |
| jsid_save | 保存 | 前置三门（isModifiedAndValidate :381＋TB90 atb90r='3' 指路门 :382-388「单位已经签订了有效的派遣协议,请至【单位基本信息变更】模块进行修改!」:385＋aab00a 纯数字 :393/唯一性 HQL :398-400「【单位编号】不能重复！」:403 **全在前端·服务端无**）→REQ-…-Update（新增 :432/修改 :447 两支同码）→azaaService.update | ①活 :15 ②可见 ③过 | jsp:322；js:15/:380-464 |
| jsid_del | 删除 | TB90 任意记录门 :76-77「该单位签订过派遣协议,不能删除!」＋confirm「该操作不能回退，确定删除该单位信息？」:82→**REQ-azaa_cont-ab01Store-save（小写 save·删除专用分码）**:86→通用 update **物理 DELETE AB01 单行**（AB07/SYS_FILE/子节点/AB06 不清理＝01卷 :141/:278 旧缺陷面） | ①活 :16 ②可见 ③过 | jsp:323；js:16/:72-105〔铁律8 §五候选〕 |
| 树 doAdd | 新增单位信息 | doNew :220-294：aab00a 自动生成 lpad(max+1,8,'0') :253＋父属地五项继承 :254-264＋经办三件套预填 :256-258＋根节点险金户默认 :274-292＋**PRC_基本信息.PRC_单位树维护**（:416·paraIn=[parentid]→新树 id·body :1154-1290） | ①右键活 :35 ②Menu display:none 系组件常态 ③过 | jsp:35；js:220-294 |
| 树 doModify | 修改单位信息 | doModify :298-364（**树 onClick 亦直挂 jsp:28＝点节点即查**→REQ-…-query :341-343）；TB90 门注释死 :335-339（该门只在 doSave :384 活） | ①活 :36/:28 ②可见 ③过 | jsp:36；js:298-364 |
| qs_aab004（单位名称） | 输入单位名称 | onSelect→doSetTree :108-114→GotoNode :116-167（PRC_获取节点的路径 :117＋REQ-…-query :144）·configId=azaa_ab01（QuickSearchConfig.xml:2961-2968 FROM V_AB01） | ①活 :18-20 ②可见 ③过 | jsp:41；xml:2961-2968 |
| jsid_aaa031 | 险金户头名称（表单内嵌 QS） | configId=qs_aa03（xml:2986-2993）·onSelect→doSelectAa03 :64-71/onClear→doClearAa03 :58-62 | ①活 :27-28 ②可见 ③过 | jsp:259-263；js:27-28 |
| jsid_bae011 | 关联经办人（表单内嵌 QS） | configId=sys_org_user_unit（xml:1231-1234）·onSelect→doSelectAae011 :34-43（写 bae019）/onClear→doClearAae011 :44-49 | ①活 :29-30 ②可见 ③过 | jsp:281-285；js:29-30 |

page_init（cont.js:10-33）：connect 全活 10 条零注释死（:12-:30 逐条）＋`debugger;` 残迹 :31＋doaaa031() :32（:50-57 纯内存预设险金户头文本「吉林省彩虹人才开发资源服务有限公司」＋aaa030='1'·不落库）。**三层存活性全过**：①无注释死 connect ②无 hidden 键（4 键全 visible·setPageUseful(false) :14 初始全禁用）③无页签（记「无」）。**page_init 无自动查询无写库＝probe safe**（树初始化 getConstructTree.do 只读·probe209 环境面如实记 §六）。

### 后端（azaaService.java 95 行）

- **update :45-79**：新增判定 aab001==null :51→haschild='false' :53/父节点置 'true' :54-59→saveOrUpdate AB01 :61→**4 条 bulkUpdate 冗余同步**（TC90.aab004/TC90_LIST.aab004/TC90.aab004_1(where aab001_1)/TC90_LIST.aab004_1 :62-65·无条件执行·新增时 WHERE 不命中=no-op）→行回写 :66-68→**PRC_CREATE_CHILD**（:69-72·paraIn=[aab001, **ab01.getAae011() 行内关联经办人**]·body PACKAGE_BODY_PKG_基本信息.sql:1329-1389〔**216 验收三漂勘正＝区间末端 :1412→:1389 带正（END PRC_CREATE_CHILD :1389 cat -n 亲读·217 勘误批 n③）**〕：定位根 :1339-1356＋DELETE ab01_child WHERE root :1358＋INSERT SELECT SEQ…CONNECT BY :1364-1374＋根行 lvl=1 :1375-1383）→appCode<1 throw -30032 :73-76→flush :77。**单 Hibernate 流程非 azab 式逐字段 COMMIT**（事务形状与新单事务无差·A52 不适用）。**AB06 留痕：无**（azaa 全腿不写 AB06）。
- 联系人 doSave :81-93：aab078='1'→bulkUpdate 唯一化 :86-90＋saveOrUpdate :91。附件：azaaFileService.java（uploadbdfj :46-131·**图片 1M 限 :65-68/文件 5M 限 :69-72——JSP 标题写 10M（bdfj.jsp:23）与实现不符＝旧侧自身文案漂移**·exe 拒收 bdfj.js:21-23·Base64 入 SYS_FILE.filevalue :80-81/:108）＋azaaFileAjax.java（下载 :27-78·Base64 解码写临时文件 :69-72）＋附件删除物理 DELETE（filelist.js doDel :121-146·confirm「是否确认删除已选择信息？」:127·铁律8 候选）。
- 注释死块登记（⑥死组·不占行）：cont.js :39/:47-48/:152-153/:159-160/:235-240/:248/:307-311/:312-318/:335-339/:441-443/:456-458＋contact.js:16-35（默认联系人 JS 守卫整段＝审批.md:300 失真源）＋`debugger;` ×3（:31/:51/:66）。

## ③ 新系统全链（approval.js azaa 区块＋AzCases）

| 键 | label | 端点/通道 | file:line |
|---|---|---|---|
| 查询 loadAz | 查询 | GET REQ-azaa_cont-ab01Store-query `{store,page,pageSize,aab004__like}` | approval.js:126-135（REQ :128·tip :451-452） |
| 表格行选 pickAz | — | 回填 AZCOLS 9 列表单 | approval.js:136-139（挂 :459-461） |
| 保存 saveAz | 保存 | POST REQ-azaa_cont-ab01Store-Update `rows:[sel+form]`+aae011 | approval.js:140-147（REQ :142·tip :462-463·文案「单位信息已保存 (saveUnitTree)」:144） |
| 联系人 loadContacts/saveContact | 联系人 | el-dialog「单位联系人」：GET REQ-azaa_dialog_contact-ab07Store-query（aab001 过滤）＋POST REQ-azaa_dialog_contact-ab07Store-save `rows:[sel+form+aab001]`（**按钮 :disabled="!st.az.sel"** :468） | approval.js:148-156/:157-165（弹窗 :475-485·tip :466-467） |
| 附件管理 | 附件管理 | **disabled 键＋tip「未接线: 附件上传域无后端通道」**（:470-473·如实记） | approval.js:470-473 |
| 删除 | —（未渲染） | tip 口径 :10「删除类键=旧端映射 Q 或逻辑删除铁律无独立后端 → tip」；技术通路在册（:10862→UpdateExecutor deleted 分支 UpdateExecutor.kt:88-95 em.remove·AB01 实体在册）＝**补面可通·未渲染=有意差异不搬** | approval.js:10；10册 :147-148 |

网格 6 列（:457 aab001/aab004/aab00a/aab019/aae005/aab998）＋表单 AZCOLS 9（:125·与 azab 共用）＋联系人弹窗网格 6 列（:478 id/aab004/aab071/aac003/aab072/aab078）＋表单 4 编辑列（:481-482）。**新增键：无**〔**347 批勘正＝新增键已落＝「新增单位信息」键＋newAz/saveAz isNew 分支（波 B P3 摘池·见 §⑨/§⑩·回执 348）**〕（树右键 doNew 族整腿无对应·st.az 无 isNew·gateway __isNew 翻译对 azaa 不生效=azRoute 提前 return）。

**saveUnitTree :48-76 逐段**：新增判定 :50↔java:51 同／haschild :52-53/:55-61↔:53/:54-59／merge :63↔saveOrUpdate :61／**4 条冗余同步 :66-73↔java:62-65 verbatim 同构**（新加 if(code!=null) 守卫 vs 旧无条件 no-op＝语义等价）／rebuildUnitChildIndex(parentid, **TEST_USER_AAE011="9999"**) :74↔java:69-72（paraIn 第二参形变＝旧行内 aae011→新 TEST 常量·:466/:33/:465 登录上下文 TODO 头注）。**rebuildUnitChildIndex :243-268＝PRC_CREATE_CHILD 等价**：向上找根 WITH RECURSIVE :248-256↔proc WHILE 循环＋DELETE :257↔:1358＋INSERT depth+1 :258-267↔:1364-1374＋根行 lvl=1 INSERT :1375-1383（等价·区间随 217 勘误批 n③ 精化）；**PG 可见性注释自证**（:244「新节点自身未提交, 不可作为起点」＝旧 proc 同事务可见性依赖的等价规避）。saveContact :80-91：aab078 唯一化 :82-88↔java:86-90 同构＋persist/merge :89↔:91。

## ④ 覆盖判定与计数（③.9）

| # | 类 | 内容 |
|---|---|---|
| 1 | ① | 查询腿 REQ-azaa_cont-ab01Store-query 同号直用（树导航→平铺网格+分页＝形状形变·10册 :146 注记维持·旧单节点条件 vs 新全量+__like 如实记） |
| 2 | ① | 保存腿 REQ-azaa_cont-ab01Store-Update 同号直用→saveUnitTree :48-76（4 条冗余同步 verbatim＋PRC_CREATE_CHILD 等价·R234 判「一致（逐条对齐）」维持） |
| 3 | ① | 联系人两腿 REQ 同号直用→saveContact :80-91（aab078 唯一化同构） |
| 4 | ④ | **新增腿整腿未迁**（doNew 族：aab00a 自动生成 :253/父属地继承 :254-264/经办三件套 :256-258/根节点险金户 :274-292/PRC_单位树维护 :416-430）→池④强件·面级〔**347 批兑现＝已实施候验（波 B P3 摘池·回执 348·aab00a=max+1 照旧形＝CC-3 挂账勿径改＋doSave 三门族随腿落＋净发现④ rebuild 休眠缺陷双修＝NOT IN NULL 陷阱＋lv 列名＋::text·probe347 21/21＋ui347 17/17）**〕 |
| 5 | ④ | **附件管理整域未迁**（filelist 查询/删除物理删/下载临时文件＋bdfj 上传 1M/5M 限+exe 拒收+Base64＋azaaFileAjax＋SYS_FILE 零引用·前端 disabled tip 如实记）→池④强件·整域级 |
| 6 | ④ | **联系人经办三件套缺写＋rebuild 操作人形变**（旧前端预填 aae019/020/036 contact.js:53-55→新恒 NULL＝I066 aae036 缺写同形态〔差在旧系前端预填非 proc 写入〕→池③改挂候选·候裁；rebuild 第二参旧行内 aae011→新 TEST_USER "9999"＝关联经办人编辑腿未迁并案） |
| 7 | ④ | **附属键族/面收窄/前端三门未迁**（险金户头 jsid_aaa031＋关联经办人 jsid_bae011 两 QS＋清屏＝I066 同形态；联系人面 13 字段→4 编辑列/12 列→6 列/修改双键无；TB90 atb90r='3' 指路门＋aab00a 双校验＋isModifiedAndValidate 三门全前端未随迁）→池④弱 |
| 8 | ⑤ | **删除键未渲染**（旧物理 DELETE AB01 单行不清理子表＝旧缺陷面·新侧不搬·§五 retrofit 候选·不计 pending）＋AuditLog 留痕增强（/interaction 全写腿 wb_audit_log＝新侧增强如实记）＋无 azab 式事务形状差（单 Hibernate↔单事务·A52 不适用如实记） |

⑥死组申报（不占行）：cont.js 注释死块 11 处＋contact.js:16-35 默认联系人守卫整段（审批.md:300 证①单点失真源）＋debugger ×3＋附件删除物理删（§五候选联动）＋bdfj.jsp:23「10M」文案漂移（旧自身·不搬注记）＋azab_cont.js:51 复用 azaa 联系人弹窗（01卷 :287 共享组件·合法非死）。

**立档 4 行**（池④强×2＋缺写 P3 池别候裁×1＋池④弱×1·pending (a)）。

## ⑤ 测试数据与隔离月

- PG 实测：ab01 989 行（旧 986）＋ab07 1 行＋sys_file 9 行＋**ab01_child 619 行（rebuild 链在库实证）**＋v_ab01 视图在册（V11__views_fix_gap.sql:2 WITH RECURSIVE＝旧 QuickSearch azaa_ab01 所用 V_AB01 等价物）。夹具候选=选一叶子单位改 aab004 走保存→验 4 条冗余同步落面（tc90/tc90_list aab004 同步）＋ab01_child 重建行集 diff；联系人新增一行走 saveContact→验 aab078 唯一化＋aae019/020/036 恒 NULL 缺口复现。
- 同步表口径：AB01/AB07/SYS_FILE 在同步族（写两次同步间窗口＋probe 标记隔离）；ab01_child=新侧自有重建表（非同步族·rebuild 全量重建幂等）。

## ⑥ 人工复测（probe209·215 批）

- verdict=true（work/probe209_live.json＋azaa_live.png＋new8080_azaa_live.png＋new8080_azaa_contact.png＋tdix_live_215.png＋new8080_tdix_live.png·写键全不点）：旧 8091 azaa 主面＝**环境面如实记：getConstructTree.do?method=getRootTree 空响应（200/0B·POST 同·curl 实测）→init_tree cont.js:182 userTrees.getDataStore 抛错→page_render 未达→statebar 键未渲染（页面卡「正在初始化」·本地重放通道 artifact 非旧代码缺陷·卷66 装载复测✓系 .60 实境）**——不受影响面＝静态 JSP 表单区 **26 label 全实拍**（25 renderType＋_customlabel「关联经办人」·与 §② A10 清单逐字吻合）＋qs_aab004 defaultText「输入单位名称」实拍＋typeof 13 函数全 function（doSave/doDel/doContact/doFile/doModify/doNew/doSetTree/GotoNode/init_tree/setPageUseful/doSelectAa03/doSelectAae011/doaaa031）＋**无网格如实断言（grid_present=false）**。新 8080 ?tab=approval&sub=azaa 深链接直达＋查询实弹 **grid 10 行**（共 989 条·主键升序注记 verbatim 实拍）＋表单 9 字段实拍＋**附件管理 disabled=true 实拍**＋联系人弹窗只读点开（行选→联系人·loadContacts 纯 Q）＝标题「单位联系人」＋6 列实拍＋0 行（ab07 该单位无联系人如实记）＋pageerrors 0。tdix 段＝215 复核补强（5 键 label 全合＋条件 6 label 全读＋typeof 六函数全 function＋查询实弹 grid 非空＋新 8080 ?tab=salary&sub=tdix 深链接直达＋「刷新结果」键+7 列表头实弹·结算单元未选 0 行如实记＝191 bc62 通路已证非反证）。
- probe 脚本：work/probe209_live.py＋work/probe209_contact_append.py（补件·联系人键 :disabled="!st.az.sel" 守卫须先点行选课在案）。

## ⑦ R 核销

| R | 盘点表锚 | 判 | 回源实锚 |
|---|---|---|---|
| R225 | 盘点表 :236「审批面(10)｜:39｜一致（形状差异注记）｜单位维护(azaa)｜结合部｜批1」 | **亲验保留** | 10册 :39 表行9 verbatim 吻合（az/a/a/azaa＋ab01Store→AB01（ds.js:17）＋ab07Store→AB07 联系人＋azaa_cont.js:144（GotoNode query）/:432/:447（doSave Update）/:86（doDel 小写 save）/:299-300 联系人＋ab01Store/AB01 986 行）＝本册 P1-P3 母锚；**两元第二元**：行内五锚全部 azaa 域实文亲核吻合（:144 GotoNode 内 setInteraction(query)✓/:86 doDel✓/:299-300 系 contact.js 锚行号略粗语义正确）＋错配专条核验：az/a/a 12 文件 grep azab 零命中·TB90 3 命中均系本页合法跨域守卫（:76 删除门活/:336 注释死/:384 doSave 门活）·TB91/TB92/TC90 零命中＝**azaa↔azab 互吸零混入·未吸 I066 ✓**（反向 azab_cont.js:51 复用联系人弹窗＝01卷 :287 共享组件合法注记） |
| R234 | 盘点表 :245「审批面(10)｜:301｜一致（逐条对齐）｜azaa 保存｜展示只读｜批3」 | **亲验保留** | 10册 :301 §6 表行6 verbatim 吻合（azaaService.update：AB01＋TC90/TC90_LIST 四条冗余同步＋PRC_CREATE_CHILD（旧 java:62-65/:69）↔AzCases.saveUnitTree 四条同构＋rebuildUnitChildIndex（AzCases.kt:69-74））＝本册 P2 母锚·**编号勘正（任务书作「:301 表行7」·实锚 :301＝§6 表行6·表行7=:302 联系人保存同属 azaa·两行双引为 R234 佐证面）**；**215 批增量亲读**：4 条同步 verbatim 同构＋rebuild :243-268 等价＋第二参 TEST_USER 形变如实记（判「一致」维持·形变注记随 ④6/⑧） |

## ⑧ 候裁

1. 池④强×2（新增腿整腿/附件管理整域）＋池④弱×1 补面排期（候指导方裁·新增腿复活键化候选＝⑤扩围族同 I088 口径勿径改）。
2. 联系人经办三件套缺写＋rebuild 操作人形变＝池③改挂候选（per 214 验收 I066 aae036 P3 改挂池③ precedent·候裁后随施工批；TEST_USER 接线＝会话经办人接线族 B8 同型）。
3. **registry :10862「死挂」口径勘正申报**（213 批 I066 册 ⑥死组所记）：该码系旧侧删除腿专用通道（azaa_cont.js:86 实挂·旧 XML 两 bean 分码 save=LemisBusinessMgrPoJo.update :29-33≠Update=azaa_azaaService.update :43-47·写入重放战役 vol31:5-8 运行时旁证 2026-11-22 插入重放 200+DB 确认）＝非死挂·系**删除腿未迁面**；I066 册 ⑥死组已随本批标注式勘正（原文不动·候指导方核）。
4. 删除键补面候选＝铁律8 retrofit（清册 §五候选 2·与 I081 doDel 同族·不计 pending·补面立项时入账）。
5. 附件域立项候裁（multipart+Base64 上传/临时文件下载/删除三腿＋1M/5M 限+exe 拒收语义·SYS_FILE 两 REQ 通道技术可通）。
6. aab00a 双校验/TB90 指路门防呆＝纯前端防呆第一阶段允许项候选（per 214 验收 aab00a 采认同族）。
7. 码注计数口径：「码注×16」（00-总表 I065 行旧值）实测 "azaa" 字符串 approval.js 14 次——本批判定列精化后以实扫口径为准（计数来源差异如实记）。
8. probe209 环境面（getConstructTree.do 空响应→azaa 主面 statebar 未渲染）＝本地重放通道 artifact——如需 azaa 键面级运行时实拍，候 .60 实境或通道修复后补probe（静态 26 label＋typeof 13 函数＋卷66 装载复测✓已足判定佐证）。


## ⑨ 兑现（347 批·波 B「azaa 树维护批」P3 一行摘池·回执 348）

- **定谳**：单 347 波 B 一行兑现＝④4 新增腿整腿→摘池＝已实施候验（04-gap §二 P3 cell＋池④ 44→43·强 7→6·(a) 158 恒＝实施摘池不动总数 299 判例形·单 347 预期恰合·回执 348）；余 P4 附件域（344 裁③挂账候基建）/P5 池③经办三件套·rebuild 操作人形变（候裁）/P6 弱维持 (a) pending。
- **④7 三门族部分兑现如实记**：TB90 atb90r='3' 指路门＋aab00a 双校验＋isModifiedAndValidate 必录门三门前置已随本批 saveAz 落（approval.js :249-263＝abRequiredCheck＋iquery atb90r='3' 门＋azaaAab00aGates·ui347 U4 必录门实弹）＝row7 三门件兑现；row7 余件（险金户头/关联经办人两 QS＋清屏＋联系人面收窄＋修改双键）维持 (a) pending·池④行数按整行摘池口径只减 P3 一行。
- **saveUnitTree isNew 分支实锚**：interaction REQ-azaa_cont-ab01Store-Update 网关 isNew（payload 无 aab001）→persist（seq_ab01_aab001 发号 9e7 域）＋父 haschild false→true＋tc90/tc90_list 4 UPDATE no-op＋rebuildUnitChildIndex；返回 saved={aab001,id,haschild}＝sel 转已存行（approval.js :286-292＝旧 :433-445 树 createNode→平铺面 loadAz 重查等价·表单不清 :441-443 注释死忠实 kanA【7】）。

## ⑩ 实施备案（347 批·波 B「azaa 树维护批」P3 摘池·回执 348）

- **双端落地面**：后端 GET /wb/azaa-next-aab00a（WorkbenchController＝aab00a=max+1 照旧形·旧 doNew :253 HQL 服务端等价·COLLATE "C"＝Oracle BINARY 323 课·coalesce(substring(aab00a,9,9),'')=''＝PG 越界子串空串等价·CC-3 挂账注记勿径改走序列）＋前端 newAz（:253/:254-264/:256-258/:267-271/:274-292 六段 verbatim·新增单位信息键 wb-dsf-tip 在册）＋saveAz isNew 支（proc PRC_单位树维护→interaction→「保存成功！」:434/:449 verbatim 勘正＝原修改支「单位信息已保存 (saveUnitTree)」非旧文）＋setup return newAz（323 课恒行）＋pickAz null guard（净发现＝重载窗口 current-change(null) TypeError 潜伏 319 课同族·随批搭救）。
- **净发现④ rebuildUnitChildIndex 休眠缺陷双修（候追认）**：(a) walk-up `parentid NOT IN (SELECT id FROM ab01)` 遇 ab01 存量 id IS NULL 行（实拍 14 行）恒 UNKNOWN→零行→EmptyResultDataAccessException→saveUnitTree 新分支恒 500（isNew+rebuild 链新腿激活前从未端到端走过＝休眠）→修子查询补 `WHERE id IS NOT NULL`；(b) INSERT 列名 lvl→实列 lv（information_schema 实拍）＋numeric→varchar 补 ::text（存量 lv='1'/'2' 层级串同形）——probe run2/run3 500 栈实锚→run6 21/21 复绿。
- **aab00a autogen SQL 等价考据**（live 双证＝端点==psql 同谓词同序同值 probe347 W3）：Oracle `substr(x,9,9) IS NULL`⇔PG `coalesce(substring(aab00a,9,9),'')=''`；`max(aab00a COLLATE "C")`＝BINARY 字面序（323 课）再 ::numeric+1→lpad 8；aab00a 列 varchar(10)·夹具 9 位值可入列且被谓词排除出 autogen 域（probe run1 课）。
- **旧源锚**（铁律10 实文亲读）：doNew/doSave/getProcedure＝azaa_cont.js :220-294/:380-464/:416-430＋PRC_单位树维护 body :1154-1290＝work/ddcp347/347_kanA_waveB.log 十段（基线 343 kanA 沿用）；45 零根行在 ab01 勘正段（kanA【9】初书误→curl+psql 复核坐实 parentid='$$$$$$' 哨兵 haschild=t）＝真生产父保存=walk-up 经根行全树 rebuild·probe/ui 禁真父保存恒行（夹具悬空 parentid 隔离形）。
- **T2 双层实弹**：probe347 21/21（run6 权威·带 ab01 树 id '900347'+39零 与 ui347 '900348'+39零 两带互斥·夹具 aab001 9e8 显式键零序列消耗·S0 带定界重入自清＋AU0 基线＋SEQS 双件 snap＝321 课·W1 proc 正支 id 精确 45 位/W2 保存链四断＋ab01_child lv|aab001::bigint 归一/W2N 负支「单位树节点维护出错」/W3 端点==psql 等价＋W3b 生成链推进/EQ 四/AU+3 逐 POST/S9 SWEEP 六面零＋seq 账平 aab001+1/child_seq+2/audit 留痕不清）＋ui347 17/17（run4·真点击顶层「单位维护」页签＝345 课深链接 sub 静默 no-op·U1 门 verbatim 零请求/U3 端点 GET 恰1＋五项继承/U4 必录门零 POST/U5 proc+interaction 各1＋「保存成功！」＋psql 四列＋父 haschild＋ab01_child 2 行/U6 root 分支 aaa031 只读 verbatim 零 POST/U12 零 pageerror/S9 seq 账平＋audit user=jiaq）＋三重放 probe345 16/16＋probe337 15/15＋probe341 26/26 全绿。
- **六绿谱系＋运行态三证**：seq_lineage347.sh 十二序列五 snap 包四 gate 全绿（frame 只进不退 PASS 零负·段级 deltas audit +8/+15/+62/+17＝gate 自耗同 345/337 frame 形非本批面）；三证＝app46 PID 1308159＋jar mtime 22:16:33＋Started 22:16:42.102（work/ddcp347/347_runtime_three_proofs.log·重建史 app43→44（净发现④a 修）→45（④b 修）→46＝jar 重建后重启进程 LaunchedURLClassLoader 恒行）。
- **取材课四件恒行成文**：①numeric 列 psql 输出尾零 `.0000000000`→断言 ::bigint 归一（323 课 num() 同族·run4/run5 W2d 假 FAIL 根因）②FAIL detail 含换行被 tail|grep 单行过滤吞第二行＝日志断言先看原始多行③夹具 aab00a 超 varchar(10) 列宽 INSERT 静默失败→探针勿吞变量级错先手动看错误（255 课再现）④psql 期望串分隔符与 SQL 侧统一（ui run3 v_ch '/' 统一）。
- **自产物注类**（329 规范）：probe347/ui347/seq_lineage347/347_t4_apply/347_v3_checks/347_final_count_check 六脚本＝类 2 落 scripts/ddcp347；work/ddcp347 盘档（kanA 十段/三证/run1-5 失败史如实留档）＝类 1 gitignore。
- **恒行**：本批自产物=probe/ui 测试夹具行（ab01 树 id 显式键域·夹具 aab001 9e8 显式键零序列消耗·S0 带定界重入自清＋S9 终清＋SWEEP 全零盘档·用毕即清·两带互斥）＋audit 行留痕不清场（probe +3·ui +2 如实累计）＋零真域写面（写面全经前端同款 /proc+/interaction 通道+ui 真点击·夹具悬空 parentid 隔离＝rebuild 只触夹具子树生产 ab01_child 零触碰）＋DDL 面=零（铁律8 判定＝「本腿无列改造需求」如实申报＝insert 面无新列）＋RCPQ_TEST/旧库零 DDL＋rainbowpq 仓零写＋零部署树写＋凭据零字面量＋seq 烧号如实账（失败 attempt 烧 seq_ab01_aab001 90000012-19＋child_seq 若干＝序列非事务性·S0 snap 吸收如实申报）。
- **复测指引**：`python3 scripts/ddcp347/probe347.py`（21/21 权威档 work/ddcp347/347_probe_run6.log）；`python3 scripts/ddcp347/ui347.py`（17/17·347_ui_run4.log）；三重放 scripts/ddcp345/probe345.py＋scripts/ddcp337/probe337.py＋scripts/ddcp341/probe341.py；v3 机械断言 `python3 scripts/ddcp347/347_v3_checks.py`＋`python3 scripts/ddcp347/347_final_count_check.py`。

## ⑪ 单357 漏项初扫随批补注〔T4 普查·回执 20261213-358〕

- **L1〔348 批对照表 row3＋裁③ 追认件·在册零落点·本批补注〕aaa031 承载形变申报候裁**：azaa 新增预填六段中 aaa031＝旧 required＋QuickSearch enabled（可改可弹选）→新侧只读展示框（347 批 root 分支 newRoot 条件渲染·ui347 U6「aaa031 只读 verbatim 零 POST」实锚）＝承载形变申报候裁（348 批裁③ face 形变申报=追认件之一·348 验收时未随册落点·本批初扫逮补）。
- **L4〔348 批 kanA【7】恒行申报尾·如实记类〕aab00a 旧注释文案漂移如实记**：旧 azaa_cont.js doNew 注释自书「不足 6 位」而实现 `lpad(nvl(max(aab00a),'0')+1,8,'0')` 补 8 位＝旧侧自身注释与实现漂移（kanA【7】实文亲读）——照旧形 lpad 8 移植＝非缺陷如实记（同 347 批 §⑩ bdfj.jsp「10M」漂移先例形）。

## ⑫ 单359 门关备案〔回执 358 候裁 2 终裁案 b·回执 20261214-360〕

- **终裁依据**：回执 358 候裁 2＝azaa E4 死面处置**案 b 门关**（案 a「维持 347 批=可用重建」系终裁前旧教义已被翻案覆盖不采）；理由链＝用户 2026-12-12 终裁「复刻锚＝旧系统运行态行为·**没有特殊情况**」＋补充裁定「保留不保留按实测对比结果为准」；处置动作收窄＝UI 门关＋探针修订＋册面注记（**非 AzCases 后端回撤**·数据面通道活维持教义适用 357 先例）＝纯 UI+文档批·零池动·与 357 同体量。
- **死证双证（在册勿再证）**：①静态=getRootTree 200 空 body 三形谱系（顶层四参 POST=200 空 body／包裹形=500 NPE@ConstructTree.java:53 源文 :49-54 getBytes null 即炸／裸 GET=500·work/ddcp357/357_legacy_probe.log）＋init_tree 死链；②运行态=8091 旧页实拍 7/7 ALL PASS（页开 body 可见文本 216 空壳＋保存键 DOM=1 而点击零响应＋树 DOM=0＋pageerror=`userTrees.getDataStore is not a function`·work/ddcp357/357_legacy_page_probe.log·指导方独立复现）；③源级=azaa_cont.js page_init :10-35 亲读＝init_tree :12 **第一句** throw→:13 page_render＋:15-30 八 dojo.connect（jsid_save :15/jsid_del :16/qs_aab004 :20/jsid_concat :21/jsid_file :22/jsid_aaa031 :27-28/jsid_bae011 :29-30）**全部未挂**＝保存/删除/检索/联系人/附件/QuickSearch 全不可达＋:31 `debugger;` 死语句（如实列报非缺陷）＝**整页死面·活件零**。
- **门关形落地（T1·approval.js 三落点）**：state `azaaOn: false`（:85·休眠 flag）＋onTab 短路 `else if (name === "azaa" && st.az.azaaOn && !st.az.rows.length) loadAz();`（:931＝门关后进页签零 GET·旧运行态 connect 全未挂零业务请求一致）＋`<template v-if="st.az.azaaOn">`（:1040）包裹面内全部活件（检索表单/六列 grid/wb-pager/AZCOLS 表单/四键/联系人弹窗）＝**面壳可见态与旧 8091 实拍精确一致**（页签开+面内活件零·旧=页开整页空壳）。复活＝azaaOn 改 true 一处（零删除律休眠资产全保留）。
- **新旧两侧可见件逐件对照表（T4 考据申报·declare-only 零径改）**：

| 件 | 旧侧（8091 实拍+cont.js 源级） | 新侧（approval.js·azaaOn=false） | 归类 |
|---|---|---|---|
| 页壳（页签「单位维护」可点开面） | 活（页开 body 216 空壳） | 活（#pane-azaa 面壳在） | 与旧一致 |
| 单位树（init_tree/createNode） | 死（throw→树 DOM=0） | 休眠（v-if 不渲染·树面零） | 门关=旧运行态一致 |
| 保存键 jsid_save | 死（DOM 在·connect 未挂点击零响应） | 休眠（键不在 DOM·v-if 同旨异形如实记） | 门关 |
| 删除键 jsid_del | 死（同上·TimeoutError 不可达实锚） | 休眠 | 门关 |
| 联系人键 jsid_concat＋ab07 弹窗 | 死（同上） | 休眠（弹窗休眠资产零删除） | 门关 |
| 附件管理 jsid_file | 死（同上·347 批前已 disabled tip） | 休眠 | 门关 |
| 检索 qs_aab004＋查询腿 | 死（:20 onSelect connect 未挂·选择零响应；loadAz 类查询旧侧 page_init 即断） | 休眠（检索表单不渲染·零 GET） | 门关 |
| QuickSearch jsid_aaa031/jsid_bae011 | 死（:27-30 connect 未挂） | 休眠（P6 候选件域） | 门关 |
| getRootTree widget parse 自动取数 | 预期分记（E4 200 空 body 复现源·非按键交互） | 无此域（Vue 面无 dojo widget） | 形变如实记 |
| 数据面通道（REQ-azaa_cont-ab01Store-query/Update·contact save/query·/wb/azaa-next-aab00a） | — | **活维持**（registry 在册·probe347 21/21 API 层照跑=351 M23 判死同构） | 活 |

- **数据面通道活维持**：REQ-azaa_cont-ab01Store-query/REQ-azaa_cont-ab01Store-Update/REQ-azaa_dialog_contact-ab07Store-query/REQ-azaa_dialog_contact-ab07Store-save 四 REQ registry 在册＋GET /wb/azaa-next-aab00a 通道 200＝probe347 **API 数据面零修订照跑 21/21**（UI 入口死≠数据面死·357 先例）。
- **T2 探针修订**：ui347 修订＝全腿门关形纯读面（S0 纯读基线/U0 面壳+活件全零/U1 零 GET 零 POST/U2 入口不可达/U3 数据面活维持申报/U12 零 pageerror/S9 只读不变式+seq 账平全零+audit 0）——修订前原版留底 work/ddcp359/ui347_pre359.py.bak（md5=6a95477d422adf9a67a1f7988f3ff6e7）＋diff 留痕 work/ddcp359/ui347_359.diff；probe347＝纯 API 层（urllib 直发无 playwright）逐条定谳全 API 数据面断言＝**零修订照跑**（申报随回执）。修订前暴露面实锚＝ui347_359_run1.log 5/8（app53 未含门关：网格载行 10＋loadAz GET＋四键 DOM 在＝判别力证明）。
- **T5 挪正＋勘误申报**：357_legacy_page_probe.py 已挪 work/ddcp357/→scripts/ddcp357/（work/ 系 gitignore 未追踪＝mv 非 git mv·357_v3_checks.py:108 路径锚随动）；**轻a 名目中 357_legacy_probe.py 无脚本实体**＝回执 358 申报误差（该三形谱系探针当时 heredoc 内联执行只落 357_legacy_probe.log 未存脚本·find 全仓仅 log）——如实申报候裁；359_azaa_widgets_probe.py 落 scripts/ddcp359/（新惯例：批脚本归 scripts/ddcpN·log 盘档归 work/ddcpN）。
- **四数不动（判例形预书）**：(a) 158／pending 51／已实施 107／池④ 39强2 零池动（347 批 P3 摘池状态不回池＝azba P3-1/P3-2 判例形·回执 358 同构）；ledger 链 .pre=d31ff0bf（==357 批 .post 精确等）。
- **取材课（如实记）**：①359_azaa_widgets_probe run1 f-string 内嵌转义 SyntaxError→`'#'+b` 拼接修；②run2 两 FAIL 甄别＝AZAA-btns-click-dead 捕获 `POST ...treeStore=userTrees` 系树 widget dojo parse 生命周期自动 getRootTree 取数（E4 200 空 body 复现源=expected 分记·非按键交互）→断言改「零业务 POST（getRootTree 域除外分记）」；AZAA-body-shell innerHTML 19826 vs 357 实拍 216＝**量纲混用**（innerHTML=markup 总长／inner_text=可见文本）→改 inner_text 同量纲（run3 7/7 权威）；③ui347 修订版 run1 IndentationError（check( 调用行误删）补回即跑。

## ⑬ 单388 页签整体隐藏追记〔回执 20261214-388·用户直令取代 §⑫ 页壳可见锚〕

- **取代链（如实记）**：单388 菜单重组批（2026-12-14）用户直令「审批·参数协议的单位维护 tab 页是空的」→ 处置＝azaa 页签**整体隐藏**（`v-if="st.az.azaaOn"` 上移到 `el-tab-pane`＝页签元素不存在），**有意差异·用户直令**＝取代 §⑫ 对照表 row 1「页壳＝活」与 T1「页壳可见态与旧 8091 实拍精确一致」锚（回执 360 B1/T4 被取代）；`azaaOn=false` 门关维持＝双保险（隐藏＋门关两层），数据面通道活维持（§⑫ U3/probe347 21/21）**不随批变动**。
- **落点（三处随批）**：unitfile.js azaa pane（v-if 上移＋面板内 388 注记）；onTab az 分支随拆页自 approval.js 迁 unitfile.js（门关逻辑逐字）；ui347.py U0/U1 再修订＝「页签元素不存在」断言（`tab count=0`＋`#pane-azaa count=0`，goto ?tab=unitfile）。
- **复活路径不变**：`st.az.azaaOn` 改 `true` 一处＝页签与面内全部休眠件恢复（零删除律资产全保留）。
- **新旧对照表 row 1 勘正**：页壳一行归类「与旧一致」→「有意差异·用户直令（388 取代）」；其余行（树/键/检索休眠·数据面活）维持。
