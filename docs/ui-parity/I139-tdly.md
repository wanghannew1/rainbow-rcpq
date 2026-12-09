# I139-tdly 人才派遣管理→资金管理→到账（单位）——全键级 UI 对照（B1 第 6 份，6/63）

> 批次：B1（166 §三工作队列）；模板：I148/I028 八节式；③.9 出生即带（177 任务1）。
> 本页=银行报盘批量进账入口（三银行导入管线＋到账浏览/删除），新侧=workbench money 页到账域。
> 关联册：05-到账链（主册，对照表 14 行中 1-9＋细节节属本页）、08-导入通道（三银行引擎行）、06 册（发票块边界，归 I148）。

## ① 项定位

- 00-总表 I139：人才派遣管理→资金管理→到账（单位）；旧页面 `pages/td/l/y/tdly_cont.jsp`；
  新侧接线＝`rcpq-web/src/main/resources/static/js/pages/money.js`（到账域）。
- worklist R 行真集 **20 行**（⑦节全列；186 批勘正后口径：R078-R083＋R087-R097＋R159/R160/R161）。
- 角色登记：财务管理.md:113-148＋账目信息管理.md:69＋基础版v1.0.md:3827（三角色同页面注册）。

## ② 旧系统全链

### ②.0 三证表

| 证 | 实文 |
|---|---|
| ①角色/菜单文档 | 角色界面清单/财务管理.md:113-148（35 列网格全登记＋6 键＋三弹窗接口面＋健康度「服务层存活·卷34/53 复活·装载复测✓卷64」）；菜单按键分析二期/03-资金管理.md:11（tdly=6 键）＋:28-45（§1 键表＋三银行管线列映射＋暂存表积压现状） |
| ②ds.js rowSetName | tb97Store.ds.js/tb97Store_1.ds.js＝TB97；tb97_bpStore.ds.js/tb97_bpStore_1.ds.js＝TB97_BP；tb97_bp01Store 族＝TB97_BP01；tb97_bp02Store 族＝TB97_BP02（8 件均在 pages/td/l/y/ 本目录）——与 com.neusoft.lemis.apps.entities.baseDB.T.* 四实体一一对应 |
| ③cont.js 实挂 | tdly_cont.js:3-9 六 connect（query/reset/三导入/del 全活）＋doQuery :26 REQ-376802645ecf424583ec804a52ef92f6＋doDel :110 REQ-bf843c70630d454f8beb487f4e03cb59；三弹窗 js 各 4 connect（:4-7，import/commit/close/down 全活） |

双副本复验：`src/main/webapp/pages/td/l/y` vs `src/main/webapp/lemis/pages/td/l/y`
diff -rq **exit=0 IDENTICAL**（186 批精化改引可复现仓内路径；原引 work/rcpq_backup_20261126_pre_fresh 外部备份已不存在，实体经指导方复验与本批复验均 IDENTICAL）。

### ②.1 主面（tdly_cont.jsp 105L＋tdly_cont.js 126L）

- **条件件（form_1，绑 tb97Store）**：jsid_aae036_b 经办日期从（≥）/jsid_aae036_e 至（<+）/
  aab004 派遣单位名称 rlike（div 无 jsid）［JSP:42/:48/:54］。
- **6 键**：jsid_query 查询/btn_reset 清空［JSP:70-71］；btn_del 删除（grid toolbar，JSP:91）；
  jsid_import_gh 到账导入（工行）/jsid_import_jh（建行）/jsid_import_jlyh（吉林银行）［JSP:96-98，
  网格下方 ButtonGroup］。
- **grid_1**（绑 tb97Store_1，selection multiple，paging=1 export=1）：fixed aab004(260px)＋header
  九列 atb974(125)/atb971(120)/aae013(260)/atb973(100)/atb972(100)/aae114(75,codelist)/aae019(100)/
  aae036(75)/aae020(150)［JSP:74-88］。
- **doQuery**（:20-33）：form_1.validate()→`aae011='登录人'` 硬过滤＋aae036 区间→order **atb970 asc**→
  REQ-376802645ecf424583ec804a52ef92f6——**只能看自己导入的行**（03-资金管理.md:35）。
- **resetForm**（:13-19）：tb97Store reset＋addRow＋bind＋双日期重置当前 DB 时间。
- **doImportGh/Jh/Jlyh**（:37-93）：form_1.validate() 门→DialogUtil 三弹窗（550/1200，title 逐字
  「到账信息导入（工行/建行/吉林银行）」，dialogData:{}，onComplete→doQuery）。
- **doDel**（:94-126）：空选「请至少选择一条数据!」→confirm「请确认是否删除此到账信息?」→
  逐行 `getCountByHql("select count(*) from TB97 WHERE atb972>0 and atb970="+atb970)` 守卫→
  「被选中的到账信息有的已核销欠费，无法批量删除!」整批拒→通过行 setItemValue("dstatus","-1")→
  REQ-bf843c70 save→「保存成功!」→doQuery。**旧删已逻辑删**（dstatus='-1'，非物理删）。

### ②.2 三银行导入弹窗（impgh/impjh/impjlyh，各 69L JSP＋120L JS，互为同构）

三件 diff 仅 8 处：表名/过程名/REQ/模板文件名/列宽微调——**同构确认**（diff 全文亲读）。

- **4 键**：jsid_import 导入/jsid_commit 提交/jsid_close 关闭/id_down 模板下载［JSP:42-45］。
- **双页签**：tab1「导入数据」jsid_grid_1（fixed ace10a(codelist)/ace10b＋header abp001(codelist
  abp001)/abp002/abp003(codelist aae002)/abp004(codelist aae003)/abp005(codelist abp001) 共 7 列，
  toolbar 无 export）；tab2「失败数据」jsid_grid_2（同 7 列，toolbar **export=1**）［JSP:26-62］。
- **doImport**（impgh.js:50-81）：`lemis.imp.Import("tb97_bp")` 上传落批→**上传即自动校验**
  PRC_工行到账导入校验（paraIn=[ace100]）→doQuery(ace100,"check")；建行/吉林换 tb97_bp01/bp02
  与同名 proc。
- **doCommit**（:18-49）：`checkIsHave("select count(*) from TB97_BP where ace10a='3' and ace100="+ace100_)`
  实数门→无数据「无可提交数据!」；未导入「请先选择导入文件并导入数据！」→PRC_…提交
  （paraIn=[ace100, aae011] 2 参）→doQuery(ace100,"commit")。
- **doQuery 双网格 ace10a 分格**（:83-112）：check＝'3' 网格1 符合/'2' 网格2 不符合；commit＝'1'
  网格1 成功/'0','2' 网格2 失败；REQ gh=f4832c27…/jh=5aa85064…/jlyh=5a10e654…。
- **doExp**（:113-120）：specialExport1 模板下载（工行到账导入模板.xls 等，module=tb97_bp/bp01/bp02）。
- **导入管线**（03-资金管理.md:38-40＋05 册 §2-4 实文）：校验先批级四重 REPLACE 清洗
  CHR(13)/CHR(10)/CHR(9)/空格；提交消费 ace10a='3' 行→逐条 INSERT TB97（ATB976='1' 单位/
  DSTATUS='1'/AAE114='1'/**ATC900=-1 未认领哨兵**/ATB972=0/ATB973=ATB971）。列映射：工行
  ABP001 日期（Excel 1900 序列兼容 body:7071-7087）/ABP002 户名/ABP004 备注/ABP005 金额；
  建行 ABP001 取前 8 位不回写/ABP003 户名/**ABP002 金额**/ABP005 备注（列位移 body:7300-7329）；
  吉林 ABP003 户名/ABP002 金额/ABP004 附言→ATB97Z=SUBSTRB(ABP004,1,100)＋**ATB97Y='吉林银行'**
  （body:7612-7625）。

### ②.3 旧死件

**∅（干净页）**——tdly 全族 grep 零注释 connect、JSP 零多余键件；18 键全活（与 tddd 五死件对照）。
探针 console 零错互证。

## ③ 新系统全链

### ③.1 money.js 到账域接线（工作台化重排，非逐键平移）

| 新面 | 端点/proc | 锚 |
|---|---|---|
| BANKS 三银行块 | /import/sys/{tb97_bp,bp01,bp02} 引擎上传＋PRC_…校验/提交 proc 对 | money.js:16-28（BANKS 配置含 note 列说明；gs=:17-19/jh=:20-24/jlyh=:25-28）/:35-54（uploadBank）/:74-94（commitBank，checkIsHave 门**服务端实数**，:72-73 注释引旧 impgh:26 三处）【186 批行锚复核】 |
| 模板下载 | /import/sys/{id}/template（sys_import_mapping 元数据反向生成） | money.js:96-108【186 批行锚复核】 |
| 批次回显 | /wb/batch/{ace100} 单网格＋标签 | money.js:62-63（checkBank 内）；WorkbenchController.kt:174-176 白名单列【186 批行锚复核：原引 :122-123 系认领 sel 声明行，失效摘除】 |
| 最近到账 | /wb/arrivals?aae011=会话经办人 | money.js:110-118（loadLists）；WorkbenchController.kt:352-360（**桥单136 T4 收敛** aae011 过滤=旧 tdly_cont.js:23 语义恢复；缺经办人=不见数；atb970 DESC LIMIT 50＝工作台自裁量备案）【186 批行锚复核】 |
| 到账删除 | /wb/arrival-delete | money.js:191-208（arrivalDelete）；WorkbenchController.kt:473-487（**桥单136 T3 忠实移植**：守卫 atb972>0 无 dstatus 限定＋「被选中的到账信息有的已核销欠费，无法批量删除!」verbatim＋DSTATUS='-1'＋空选「请至少选择一条数据!」；旧=客户端守卫+REQ 整行 update，新=服务端守卫+显式事务＝备案）【186 批行锚复核】 |
| 工行单笔表单 | /wb/arrival-batch | money.js:210-228（arriveRun，:213 /arrival-batch）；WorkbenchController.kt:123-125（审计 wb:arrival-batch）——⑤新有旧无（册05 发现2 备案）【186 批行锚复核：原引 :116-134/:160-171 系桥单136 认领块插入后的行漂移，该两段现为认领域 loadClaim/searchEmp/claimConfirm/claimUnconfirm】 |
| proc 对六过程 | 工行校验/提交＝TdbpImportCases.kt:1822-1864/:2847；建行＝:1928-1931/:2866-2875；吉林＝:1887-1897/:1934-1937/:2885-2894 | 05 册 §2-5 同锚 |
| e2e 运行时证据 | e2e_import_sys.py §8 三银行引擎路在册绿（59 断言套件段）；e2e_business.py 步 8 单笔链（造批→校验→提交→TB97 ≥1 行） | 仓 scripts/ |

边界：认领块/取消确认（money.js:124-176＝loadClaim :124-128/searchEmp :130-141/claimConfirm :142-156/claimUnconfirm :160-176，桥单136）＝**I150 tdld 域**，本页 ③.9 不认领；【186 批行锚复核】
发票块＝I148（06 册）。

### ③.9 按键对应关系表（177 任务1；六类封闭枚举＋修订一三分判据）

| # | 功能 | 旧键［旧·代码锚］ | 新键［新·代码锚］ | 类型 | 判定 |
|---|---|---|---|---|---|
| P1 | 主面查询 | jsid_query［cont.js:3/:20-33，REQ-3768026…，aae011 硬过滤＋aae036 区间，atb970 asc］ | 最近到账 /wb/arrivals?aae011=［money.js:110-118；WBC.kt:352-360 桥单136 T4 收敛］ | ②通路替换 | aae011 过滤语义已收敛恢复；atb970 DESC＋LIMIT 50＝自裁量备案；aab004/aae036 条件面缺＝随 P20 ④申报＝(b)备案+缺口申报 |
| P2 | 清空 | btn_reset［cont.js:4/:13-19］ | 无对象（条件面缺） | ④旧有新无 | 随查询面批次 A45 口径（同 I028 P1 网格收窄判例）；(b)备案 |
| P3 | 删除（逻辑删） | btn_del［cont.js:9/:94-126，atb972>0 守卫＋dstatus='-1'＋REQ-bf843c70］ | arrivalDelete→/wb/arrival-delete［money.js:191-208；WBC.kt:473-487 桥单136 T3，守卫+文案 verbatim］ | ①直映 | 一致（形状差异备案：旧客户端守卫+REQ 整行/新服务端守卫+显式事务）＝(a) |
| P4 | 到账导入（工行）开窗 | jsid_import_gh［cont.js:5/:37-55 弹窗门］ | BANKS·工商银行块（弹窗工作台化归并）［money.js:16-28（gs=:17-19）］ | ③合并 | 弹窗四键→块内分键承接（P7-P10）＝(b)备案 |
| P5 | 到账导入（建行）开窗 | jsid_import_jh［cont.js:6/:56-74］ | BANKS·建设银行块 | ③合并 | 同上 |
| P6 | 到账导入（吉林银行）开窗 | jsid_import_jlyh［cont.js:7/:75-93］ | BANKS·吉林银行块 | ③合并 | 同上 |
| P7 | 弹窗·导入（工行） | jsid_import［impgh.js:4/:50-81，Import("tb97_bp") 上传即校验] | uploadBank→/import/sys/tb97_bp［money.js:35-54］ | ②通路替换 | 引擎路批次机同源；上传即校验 vs 分键＝通道形状差异备案（R095）＝(b) |
| P8 | 弹窗·提交（工行） | jsid_commit［impgh.js:5/:18-49，checkIsHave 门＋PRC_工行到账导入提交 2 参］ | commitBank 同门同名 proc［money.js:74-94；TdbpImportCases.kt:2847］ | ①直映 | 一致（门点形状差异已备案 R079/R094 族）＝(a) |
| P9 | 弹窗·关闭（工行） | jsid_close［impgh.js:6/:11-15］ | 无对象（工作台无弹窗） | ④旧有新无 | 工作台化结构性吸收，非缺陷＝(b)备案 |
| P10 | 弹窗·模板下载（工行） | id_down［impgh.js:7/:113-119 specialExport1］ | /import/sys/tb97_bp/template［money.js:96-108］ | ①直映 | 一致（台账口径：列头文案差异无害，R082/R096）＝(a) |
| P11 | 弹窗·导入（建行） | jsid_import［impjh.js:4/:50-81 tb97_bp01］ | /import/sys/tb97_bp01 | ②通路替换 | 同 P7 |
| P12 | 弹窗·提交（建行） | jsid_commit［impjh.js:5/:18-49 列位移 ABP002 金额/ABP003 户名］ | commitBank→同名 proc［money.js:20-24；TdbpImportCases.kt:2866-2875］ | ①直映 | 一致（R080/R089）＝(a) |
| P13 | 弹窗·关闭（建行） | jsid_close［impjh.js:6］ | 无对象 | ④旧有新无 | 同 P9 |
| P14 | 弹窗·模板下载（建行） | id_down［impjh.js:7/:113-119］ | /import/sys/tb97_bp01/template | ①直映 | 同 P10 |
| P15 | 弹窗·导入（吉林） | jsid_import［impjlyh.js:4/:50-81 tb97_bp02］ | /import/sys/tb97_bp02 | ②通路替换 | 同 P7 |
| P16 | 弹窗·提交（吉林） | jsid_commit［impjlyh.js:5/:18-49 ATB97Y/Z 特有］ | commitBank→同名 proc［money.js:25-28；TdbpImportCases.kt:2885-2894］ | ①直映 | 一致（R081/R090）＝(a) |
| P17 | 弹窗·关闭（吉林） | jsid_close［impjlyh.js:6］ | 无对象 | ④旧有新无 | 同 P9 |
| P18 | 弹窗·模板下载（吉林） | id_down［impjlyh.js:7/:113-119 4 列模板］ | /import/sys/tb97_bp02/template | ①直映 | 同 P10 |
| P19 | 主网格 9 列浏览 | grid_1［JSP:74-88：aab004＋atb974/atb971/aae013/atb973/atb972/aae114/aae019/aae036/aae020］ | 最近到账 7 列［WBC.kt:358 SELECT atb970/atb974/aab004/atb931/atb971/atb972/atb973］ | ②通路替换 | 列集差异备案：旧 aae013/aae114/aae019/aae036/aae020 收窄未承接；新含 atb931 结算单元（旧网格无）＝(b)备案+缺口随 A45 |
| P20 | 查询条件件 | form_1 aae036_b/e＋aab004 rlike［JSP:42/:48/:54］ | 无条件面 | ④旧有新无→**已实施候验**（299 批） | 已实施候验（299 批摘池·清册 P20 行随动＝ly.q aae036_b/e＋aab004 条件件·**aab004 rlike→like 收敛如实申报**〔旧 rlike 正则→新 like 包含·域内单值等价〕） |
| P21 | 弹窗 tab1 导入数据网格 | jsid_grid_1［impgh.jsp:27-40，7 列 ace10a 分格 doQuery check/commit］ | /wb/batch/{ace100} 单网格＋标签［money.js:62-63］ | ②通路替换 | 一致（展示形状差异：双网格→单网格+标签，R083/R097）＝(b) |
| P22 | 弹窗 tab2 失败数据网格 | jsid_grid_2［impgh.jsp:48-62］ | 同上（标签分格） | ②通路替换 | 同 P21 |
| P23 | tab2 export=1 导出工具栏 | impgh.jsp:61（toolbar export="1" 仅 tab2 有；impjh/impjlyh 三 JSP :61 同行号同族） | money.js 三银行批量区「导出」键〔bankExport :114·模板 :315-316〕一件承接三弹窗族＝批次行全载客户端 Blob（api.csvDownload）；两支合并形状差如实申报（295 批回执 296） | ④旧有新无→**已实施候验**（295 批摘池） | 小件缺口→已实施（同族承接件=导出族·回执 296） |
| P24 | 工行单笔表单 | 无对应面（旧只有弹窗 Excel 入口） | arriveRun→/wb/arrival-batch［money.js:210-228］ | ⑤新有旧无 | 有意差异备案（册05 发现2：与 04 册发现 4 salary-setup 造批同型）＝(b) |

**类型合计**：①直映 7（P3/P8/P10/P12/P14/P16/P18）｜②通路替换 7（P1/P7/P11/P15/P19/P21/P22）｜
③合并 3（P4/P5/P6）｜④旧有新无 6（P2/P9/P13/P17/P20/P23，其中缺口申报 3＝P20/P23＋P19 列收窄）｜
⑤新有旧无 1（P24）｜⑥旧死新无 **0（本页无死件）**。

**双向闭合自查**：旧键全集 18（主面 6＋3 弹窗×4）逐键恰好一次＋非键件 5（grid_1/form_1/tab1/tab2/
tab2 导出工具栏）逐件恰好一次；新侧 tdly 域面（BANKS 三块 12 分键＋最近到账＋删除＋单笔＋批次回显）
逐件恰好一次，无重复认领（认领块归 I150、发票块归 I148、tc95_bp 归 I028——三边界均注明）✓。

## ④ 判定（完整句，每句回指③.9）
- 〔299 批回执 300：②P20 aae036_b/e＋aab004 条件件已实施摘池（rlike→like 收敛如实申报）〕

1. 主面查询＝②通路替换：aae011 硬过滤语义经桥单136 T4 收敛恢复（WBC.kt:352-360），排序方向与
   LIMIT 50 为工作台自裁量（备案）；条件面收窄随 A45 批次（P1/P19/P20）。
2. 删除＝①直映：桥单136 T3 忠实移植守卫与文案 verbatim、DSTATUS='-1' 逻辑删与铁律 8 同向
   （WBC.kt:473-487）；守卫主体从客户端移服务端＝备案形状差异。
3. 三银行导入链＝③合并＋①/②混合：弹窗工作台化为 BANKS 三块，六 proc 对（三校验三提交）proc 级
   一致在册（TdbpImportCases.kt），e2e_import_sys §8 三银行引擎路活证；列映射三行差异（工行
   ABP005 金额/建行 ABP002 金额/吉林 ABP002＋ATB97Y/Z）逐行忠实。
4. ④类 6 键（清空/三关闭/条件件/tab2 导出）＋⑤类 1 件（单笔表单）如实申报：关闭与清空系工作台化
   结构性吸收（无对象），条件件与导出系缺口（候 A45/二阶段），单笔表单系有意差异备案（册05 发现2）。
5. 本页无死件（⑥=∅）：18 键全活 connect＋JSP 无零元素键件，与 tddd 五死件形成对照；探针
   console 零错互证。
6. 册05 行 8/9＋发现 3/4/5 判定**过时于桥单136 现状**（起草时新侧无删除/认领面、arrivals 无过滤；
   现 T3/T4 已落）——本册按现状判定，册文六处表述随动精化申报候裁（⑦）。

## ⑤ 隔离月实测建议（174 §二.7 口径）

- 隔离键位段 2099＋户头 999001＋操作员 9999；月份段用隔离月（勿碰真过去月）。
- 三银行 UI 级：隔离 Excel（4/5/4 列各一）→BANKS 上传→校验（ace10a 3/2 分格断言）→提交
  （TB97 落行断言 ATB976='1'/DSTATUS='1'/ATC900=-1）→最近到账可见→到账删除（逻辑删 dstatus='-1'
  回收，不物理删）；建行列位移与吉林 ATB97Y/Z 逐列断言。
- API 级已活证＝e2e_import_sys §8 三银行＋e2e_business 步 8；本批补 UI 级。

## ⑥ 人工复测步骤（8091 旧侧实走台账）

1. `PAGE_ROOT="http://localhost:8091/rcpq" python3 scripts/replay/replay2.py login jiaq 888888`
   取 JSESSIONID（work/cj_legacy_local.txt）。
2. 探针 `python3 work/probe_tdly_live.py`：主面 6/6 键活＋标签逐键一致（查询/清空/删除/到账导入
   （工行/建行/吉林银行））＋双日期件＋grid_1 在；三弹窗逐一 DialogUtil 直开（同形状 cont.js
   doImportGh/Jh/Jlyh，dialogData:{}）＝4/4 键＋tab1/tab2＋双网格在。全程只读（不点导入/提交）。
3. jiaq 数据域 aae011 过滤（旧硬过滤）大概率 0 行——查询/删除实击走隔离月批（⑤）补，本批静态锚
   ＋运行时键面双证已齐（174 立规）。
4. 本批实走记录：探针输出 work/tdly_live_probe.json＋work/tdly_live.png＋work/tdly_impgh_live.png
   （2026-12-07，console_errs_main=[]）。

## ⑦ R 核销（20 行全列＋勘误申报）

| R | 盘点表锚 | 内容 | 判定 |
|---|---|---|---|
| R078 | 到账域(05):24 | 工行 Excel 导入+校验 | 一致 |
| R079 | 到账域(05):25 | 工行提交（checkIsHave 门） | 一致 |
| R080 | 到账域(05):26 | 建行导入校验/提交 | 一致 |
| R081 | 到账域(05):27 | 吉林银行导入校验/提交 | 一致 |
| R082 | 到账域(05):28 | 模板下载（台账口径） | 一致 |
| R083 | 到账域(05):29 | 批次行回显（双网格→单网格+标签） | 一致（展示形状差异） |
| R087 | 到账域(05):110 | 工行校验：四重 REPLACE＋日期双态＋三键文案 | 一致 |
| R088 | 到账域(05):111 | 工行校验回写归一化 ABP001＋ace10a/ace10b | 一致 |
| R089 | 到账域(05):112 | 建行列位移＋日期取前 8 位不回写 | 一致 |
| R090 | 到账域(05):113 | 吉林提交 ATB97Y/Z 特有 | 一致 |
| R091 | 到账域(05):114 | 提交=经办人门＋重跑校验＋消费 ace10a='3'＋INSERT TB97 | 一致 |
| R092 | 到账域(05):115 | INSERT 失败行级报错续行 | 一致 |
| R093 | 到账域(05):116 | 经办人查无文案（065 波 SQLERRM 两态既定口径） | 一致 |
| R094 | 到账域(05):117 | 提交门 ace10a='3' 实数 0 行不调过程 | 一致 |
| R095 | 到账域(05):118 | 上传即自动校验（通道形状差异结果等价） | 一致 |
| R096 | 到账域(05):119 | 模板 specialExport1 tb97_bp.xls | 一致 |
| R097 | 到账域(05):120 | 批次回显双网格 ace10a 分格 | 一致（展示形状差异） |
| R159 | 导入通道(08):56 | tb97_bp 引擎行（money.js 工商银行） | 一致 |
| R160 | 导入通道(08):57 | tb97_bp01 引擎行（money.js 建设银行） | 一致 |
| R161 | 导入通道(08):58 | tb97_bp02 引擎行（money.js 吉林银行；185 批定谳归本页） | 一致（05 册列布局勘正） |

**勘误申报（00-总表 :190 就地勘正，请指导方核）**：
1. 原 I139 R 列五号中 **R077/R158/R173 三号错挂**：R077＝册04:151 e2e 断言「费用结算确认/取消」
   （e2e_import_sys.py:378 起 §9，注释锚旧 tddd_dialog_compute doConfirm :419/doDel :232）——
   **正主=I028 tddd 域**（I028 行 R 列补入候裁，已签收行不擅动）；R158＝08:55 td04_bp（补偿金
   专项域）；R173＝08:218 tc06_bp（特殊情况专项域）。
2. **R083/R097 现挂 I150 行应转出本页**：两号册文锚均为本页弹窗双网格（05:29 impgh.js:84-110／
   05:120 同）——I150（tdld）真集仅 R084＋认领行候补，随 I150 批次勘正（本批不动 I150 行）。
3. **册05 六处表述过时于桥单136 现状**：:30 行8/:31 行9/:121 对照12/:122 对照13/发现4「新侧 TB97
   行不可删」/发现5「认领链无对应面」——现状=arrivals 已收敛 aae011（WBC.kt:352）＋删除面已落
   （:473-487）＋认领链三写键已落（money.js:124-176，186 批行锚复核精化）。册文随动精化候裁（flow-spec 已签收文书
   不静默改）。

## ⑧ 运行时一证＋完备判据自查

- 探针（work/probe_tdly_live.py，2026-12-07）：主面 keys_found 6/6＋labels 逐键一致＋form 双件＋
  grid_present=true；impgh/impjh/impjlyh 三弹窗各 opened=true＋keys_found 4/4＋labels（导入/提交/
  关闭/模板下载）＋tab_ids=[tabContainer,tabContainer_tablist,tab1,tab2]＋grids={g1:true,g2:true}；
  console_errs_main=[]。工件：work/tdly_live_probe.json＋tdly_live.png＋tdly_impgh_live.png。
- 自查：三证齐（②.0）✓；双副本 IDENTICAL ✓；键级双向闭合（③.9）✓；R 行 20 全列＋勘误 3 申报
  （⑦）✓；静态锚＋运行时一证双证齐（174 立规）✓；③.9 出生即带＋六类封闭枚举＋三分判据 ✓。
