> 【327 批整理注记 2026-12-10】本文所引历史脚本（scripts/ 下 e2e_bc*/probe_ddcp*/probe_write*/w*_smoke·norm*/census*/norm281*/uat_* 族）与历史批盘档（work/ddcp257~ddcp321 系·含 _auto）已于 327 整理批挪入 `work/backup_tidy_20261210/`（原相对路径镜像保留·全程零删除·映射表 `work/ddcp327/327_move_plan.tsv`）；六绿脚本、scripts/db|replay、work/ddcp305|ddcp323 及种子迁移数据族留原位未动。按原路径经映射可溯。

# I033-tddae 工资实发 全键级考据册（B1 第 12 份）

> 波次：191 窗续产（指导方 190 签收点单「tddae 随后接续」）｜判定：**真·未接整页（后端半接态）**
> 三证合一 + 双副本 IDENTICAL + 旧源实文 corpus 逐段 + 运行时一证（8091 只读探针 verdict=true）

## §一 项定位与甄别判定

- 00-总表 ：86（主行）/ :223（副表）；菜单路径：人才派遣管理→派遣费用管理→工资实发（02册 §5 菜单清单 ：5 组内序 35）。
- 09册 §5.5 :270-272 + 发现 11 :311：p69 清单在册（td/d 六页之一），081 回执/台账无其分类行，新前端四查零面；**裁决（151 裁决③）：tddae 判活**＝081 双账联动定谳「PKG_财务.PRC_工资提交_批量 消费面全☠」清单+1（tddae_cont.js:320 亦持同 proc 引用，与 tdla 并列第二消费面，09册 :251）；新侧补面入二阶段批次（09册 T5 :335，152 波 T5 登记）。
- **本册甄别落定（191 批实测）**：
  - **新前端零面坐实**：static/js 全族 grep `tddae|生成工资发放数据|银行报盘|更新工资发放年月` 零命中；tc8m 仅 field-zh.js :1197-1201 字典（发放人数/发放总额/工资状态/工资导出状态）——字典≠面。
  - **后端半接态（与 tddy 全零成梯度对照）**：212 /proc 清单实查——`PKG_费用结算.PRC_生成可结算单元`、`PKG_费用结算.PRC_更新工资发放年月` **两支已移植在册**（TdSettleMisc.kt :461-485/:488-506，注册 ：675-687 @Transactional）；`PKG_财务.PRC_工资提交_批量` **未移植**（212 清单无+rcpq-service kt 零命中）。
  - e2e_import_sys 的「结算确认/取消」（:378-380）＝PRC_费用结算/撤销结算（tddd 链，桥单 144），**非**本页 proc——tddae 前端链路无任何 e2e 覆盖。
- R 集：**无**（盘点表 tddae 零行实查+00-总表 R 列「—」）。

## §二 旧系统全链考据

### ②.0 三证合一+双副本

| 证 | 实文 |
|---|---|
| ①菜单/按键文档 | 02册 §11 :250-264（7 键表 :254-261+两 ⚠ :263-264）+§14 状态链 ：311+§15 TOP6 :322/TOP9 :325；09册 :251/:270-272/:311/:335；角色界面清单 财务管理.md :230+基础版v1.0.md :1003/:1022（子页面 tddae_dialog 登记） |
| ②ds rowSetName | tc8mStore→`TC8M`、tc8mStore_1→`TC8M`、custom_1Store→`""`（空串装饰件，tddy userStore 同款） |
| ③REQ 实挂 | cont XML `REQ-53084192008e4a22b86937ea404aa88c`（name=查询，type=Q，LemisBusinessMgrPoJo.query，filter/metadata_validate=true）亲读；dialog XML **无 interaction 无 datastore**（纯报表 iframe 通道，tddy 弹窗同形状） |

双副本 4 文件（cont.js/jsp+dialog.js/jsp，src/main/webapp vs lemis/）**IDENTICAL**（diff 实测）。

### ②.1 主面（tddae_cont.jsp 148L + cont.js 374L）

- **条件 6 件**：qs_atb931 结算单元名称（QuickSearch configId=tdbp_tb93，单列弹窗，JSP :43；带出 doSelectTb93 js:22-29）/ jsid_atc931 工资所属年月（:49，默认当前 yyyyMM js:12）/ jsid_atc937 发放次数（lemis_codelist_atc937，:55，默认 '1' js:14）/ **死条件三件**：atc8m3 工资状态（:63）、aae136 确认可发放经办日期从（sqlopera >=，:69）、aae136_1 至（<+，:75）——三者 **div 无 jsid 属性**，doQuery 直拼（js:33-41）只消费 atc931/atc937/atb930 三件；`createCondition("form_1")` 整行注释态（js:43）。
- **网格 12 列**（grid_1 :90，selection=multiple 多选+rowNumber）：fixed atb931/atc931/atc8g7/atc937（:92-95）+header bbb002（codelist）/atc8m1/atc8m2/isempty/aaa031/atc8m3（codelist）/aae119（codelist）/aae136（:98-105）。列面载体=tc8mStore_1，REQ 同号直用（js:44）。
- **form_2**（查询结果 pane，custom_1Store）：ATC8G7 工资发放年月 jsid_atc8g7（:125，默认当前 yyyyMM js:13）。
- **按钮 7 键**（row1 :83-85+row2 :137-140）：生成工资发放数据 btn_create_gz→doCreate（js:64-93，proName **前导空格** `" PKG_费用结算.PRC_生成可结算单元"` :73，5 参 aae002/atb930/atc937/atc8g7/aae011 :74-78，成功「生成成功！」+doQuery）/ 查询 btn_query→doQuery（js:30-52，手工拼串 ：33-41+REQ :44）/ 重置 btn_reset→resetForm（js:53-63）/ 更新工资发放年月 jsid_update→doUpdate（js:216-250，form_2 门「请填写工资发放年月！」:221-224，proName :230）/ 银行报盘 btn_exp_bank→doExpot（js:125-215）/ 提交财务确认 jsid_com→doCom（js:313-343，proName :320 无前导空格）/ 取消提交财务 jsid_cancel→doCancel（js:344-374）。
- **doCom/doCancel 批量通道**（活版）：勾选行 atc8m0 逗号串拼（js:317-319/:347-349）→`PKG_财务.PRC_工资提交_批量`(tkey, flag '1'/'2', aae011) 3 参；空选「请至少选择一条数据!」；成功「操作成功！」onComplete doQuery。

### ②.2 弹窗（费用清单——**活弹窗**，与 tdix 死壳成对照）

- 行点击蓝链 doFormatter（js:94-97）→openDialog（js:98-124）→DialogUtil tddae_dialog.jsp，dialogData 12 键（atb930/atb931/atc931/atc932/atc937/**atb90y:'1'**/aae002/**aab00e:'1'**/**aae002_l**/**money:'0'**/height，:110-120）。
- tddae_dialog.jsp 28L：**iframe 载体在**（:23）；tddae_dialog.js 27L：dialogData 取值 ：1-10→initPage（:17-28）拼 para（:21）→**报表 iframe 通道 reportId=`bdeb761c-8e76-42c0-801f-53fa79b0fcac`**（:22 注释「tddd_dialog2表报」）→Report-ResultAction.do（:23-26，height 540px）。无写键（02册 :261「纯 iframe 报表…无写键」）。

### ②.3 缺陷清单（旧缺陷考据，8 件）

1. doQuery 手工拼串三条件值直串无转义（js:34/:37/:40）；atc931 可清空时 ` and atc937=…` **and 开头**（js:36-38）——tdix 同族缺陷。
2. doExpot 银行 8 分支硬编码（js:178-210：01 吉林/02 建设/03 交通/07 春城农商/06 农业/08 九台农商/05 中国/else 工商），**兜底分支条件写死 substr='04'**（:206-209）——新增银行代码静默漏行（02册 :264 ⚠）。
3. doExpot **直查 TC93 非 TC8M**（02册 :322 TOP6：与「TC8M 为唯一发放数据源」相背）。
4. doExpot 注释残块第一份 ：145-177（活段同形微差：残骸 01 分支 4 列含 F_GET_AAA103、03 分支无 rownum 等——残骸如实记）。
5. doCom/doCancel 旧版注释残块 ：251-312（`PKG_财务.PRC_工资提交确认` 6 参 flag '1'/'2'）——旧 proc+旧函数双重死（02册 :263 ⚠）。
6. resetForm store 错位怪癖：reset 的是 tc8mStore+addRow({})（js:55-56，form_1 binding store）而网格重绑 tc8mStore_1（js:57）——重置后条件店与网格店脱钩。
7. 弹窗死传参+死变量：dialogData 12 键 dialog.js 仅消费 6（atb90y/aab00e/aae002_l/money/height 五键死传参）+Tzmoney/syje/dqny 声明未用（dialog.js:10-12）——height 死传参同 tddy 族（I031 §九）。
8. doCreate/doUpdate proName 前导空格（js:73/:230，doCom :320 无——同页不一致，框架 trim 兜底，轻微）。

### ②.4 旧 proc 实文（corpus 逐段）

**PRC_生成可结算单元**（PKG_费用结算，body :57317-57462；spec :6347）：7 入 2 出。门1 TC93 AAE214='1' 计数=0→「该月费用清单未确认，无法实发工资」(:57338)；门2 TC8M ATC8M3>='1' 计数>0→「该月已提交财务，无法重新生成」(:57350)；R_USER SELECT-INTO OTHERS→「查询经办人信息出错，无法实发工资」(:57361)；R_TC8M 取 TB93×AB01 七字段 OTHERS→「查询结算单元出错，无法实发工资」(:57385)；银行账号同步 FOR 逐行 UPDATE TC93 SET BBB002/BBB001（TC90 join）；DELETE TC8M 三键；按 `SUBSTR(BBB002,1,2)||'000'` GROUP BY 聚合（ATC8M1=COUNT、ATC8M2=SUM(NVL(ATC93C,0))、ISEMPTY=SUM(BBB001 null|'000')）；逐组 INSERT TC8M VALUES R_TC8M（BAZ002/ATC8M0 双 SEQ、ATC8M3='0'、ATC8M4='0'、ATC8M5=0、经办五字段、AAE036=SYSDATE），**DUP_VAL_ON_INDEX→UPDATE（SET 五列 WHERE 无 bbb002 键=同形缺陷）**、OTHERS→「生成工资发放汇总信息出错」(:57454)；外层 OTHERS→「生成可发工资结算单元出错…」(:57461)。
※ 旁注：PKG_财务.PRC_单笔生成工资（body :95993-96116 带）双门+五条错误文案与本过程逐字同构（02卷「同构」记载吻合；已另行移植 TdFinanceCases，非本页通道）。

**PRC_更新工资发放年月**（body :57463-57495；spec :6340）：FOR TC93（AAE214='1'+三键）逐行 `UPDATE TC93 SET AAE001=PRM_ATC8G7`（**连带改写清单年月**，02册 :255 已标）+`UPDATE TC8M SET ATC8G7`；外层 OTHERS→「更新工资发放年月出错…」(:57493)；R_TC8M/R_USER/N_CNT 三变量声明未用（死变量）。

**PRC_工资提交_批量**（PKG_财务，body :96118-96246；spec :13610）：R_USER SELECT-INTO OTHERS→「操作失败，原因为无法查询到经办人信息」(:96139)；REGEXP_SUBSTR 逗号拆 TKEY；**五支 flag**：
- '1' 提交财务确认：逐行 SELECT-INTO TC8M（OTHERS→RAISE E_EXCEPTION→**外层 WHEN E_EXCEPTION THEN PRM_CODE:=DEF_OK＝行丢失静默吞行**；**【281 勘误·原位补记】**「外层」勘正为**行内块**——user_source 实位 PKG_财务 body :1296-:1298（WHEN 在 FOR 逐行块内）＝失败行跳行**续行**非整批中止；8091 实弹 run14/15 F 行（不存在键）吞行后其余行照常处理+appCode=1 实锚。判词「行丢失静默吞行」对失败行本身仍成立；行号口径并记：本册 ：96118-96246=pkg_all dump 编录位（线索），user_source 实位 body :1251-:1376+spec :68-:72=回源实文锚（铁律 10））；ISEMPTY>0→「…存在银行卡号不正确的人员」(:96161) RETURN；ATC8M3>'1'→「…存在工资已发放记录」RETURN；UPDATE SET ATC8M3='1'+AAE111/117/136/119/120/122。
- '2' 取消提交财务确认：ATC8M3>='2'→「…财务已办理工资发放」RETURN；UPDATE SET ATC8M3='0'（同经办字段）。
- '3' 工资导出报盘：ATC8M4='1'+ATC8M5+1（本页未用）。
- '4' 财务发放确认：ATC8M3='2'（WHERE ATC8M3='1'，本页未用）。
- '5' 财务取消发放确认：ATC8M3='1'（WHERE ATC8M3='2'，本页未用）。
- **无 ELSE：flag 越界静默 no-op**；无外层 EXCEPTION。flag 3~5 属 tdla/财务侧调用（02册 :263 ⚠、09册 :251）。
- 铁律1 口径：PKG_财务 编译态 INVALID 在册（CLAUDE.md 2026-11-11 备份库全清单）；**但 081 双账联动定谳「该 proc 四刀反转活 B 档」＝运行时证据在案**（09册 :251 verbatim）——双轨证据基础成立，候移植批按证据移植。

## §三 新系统甄别

### ③.1 前端

零面（§一）。字典 field-zh.js :1197-1201 有 tc8m 字段名——候补面时 wb-pager+tH(pad) 双标准件+多选批选通道直接可挂。

### ③.2 proc 对照（已移植两支逐段）

| proc | 旧源 | 新侧 | 判定 |
|---|---|---|---|
| PRC_生成可结算单元 | corpus :57317-57462 | TdSettleMisc.shengChengKesuandanuan :461-485+genTc8m :410-458（注册 ：675-680） | 双门顺序/四文案/R_USER/TB93 七字段/银行同步/DELETE/聚合式/双 SEQ/ATC8M3='0' 起态/DUP→UPDATE 同形照抄（含无 bbb002 键，:444-445 源实锤 060 考据注记）逐段一致 |
| PRC_更新工资发放年月 | corpus :57463-57495 | TdSettleMisc.gengxinFafangNianyue :488-506（注册 ：682-687） | TC93 AAE001 连带改写+TC8M ATC8G7 两 UPDATE+外层文案逐字一致 |
| PRC_工资提交_批量 | corpus :96118-96246 | **未移植**（212 清单无+kt 零） | ④ 真缺口（jsid_com/jsid_cancel 底座缺；flag 3~5 财务侧同缺） |

**同构注记（非差异）**：银行同步 FOR 逐行→UPDATE..FROM 集合式、TC93 FOR 逐行→单 UPDATE（WHERE 同）＝净效同；聚合 NVL→COALESCE 同构。

**有意差异备案 1（边界案）**：R_USER 取数旧 SELECT-INTO（TOO_MANY_ROWS→OTHERS→「查询经办人信息出错」终止）↔新 `queryForList().firstOrNull()`（多行取首行静默续跑，:411/:473）——aae011 实务唯一，病理多行案行为分歧如实标。TB93 侧新用 singleOrNull（多行→同文案错误）与旧 TOO_MANY_ROWS→同文案＝净效同，不入差异。

### ③.9 按键对应关系表（出生即带）：P1-P15 双向闭合

**①0／②0／③0／④12（真缺口申报）／⑤0／⑥3 组（死件不继承）**＝整页未接形态（tddy 同构：①②③⑤全空）。
- ④ 12：主面 7 键（P1 create_gz·proc 已移植候对接／P2 query·REQ 通道／P3 reset／P4 update·proc 已移植候对接／P5 exp_bank 8 分支导出·前后端双缺／P6 com·proc 未移植双缺／P7 cancel·proc 未移植双缺）＋费用清单弹窗报表通道 1（P8）＋条件面 6 件（P9·3 活 3 死并记）＋网格 12 列（P10）＋form_2 ATC8G7（P11）＋多选 atc8m0 串拼通道（P12）。
- ⑥ 3 组：doCom/doCancel 旧版注释残块（PRC_工资提交确认 双重死）／doExpot 注释残块第一份／弹窗死传参五键+死变量三件。
- 双向闭合自查：旧活面 7 键+条件 6+网格 12+form_2+弹窗 全落于 ④ 无遗漏 ✓；①②③⑤=0 与「新前端 grep 全零」互证 ✓。

### ③.9a 281 批整页补面落定（2026-12-09，回执 282）——④12 真缺口 → 10 接+2 报表池族不派

- **P1 生成工资发放数据＝对接完成**：salary.js tddaeCreate（api.proc PKG_费用结算.PRC_生成可结算单元 5 参 aae002/atb930/atc937/atc8g7/aae011·成功「生成成功！」+重查）↔旧 cont.js doCreate :64-93（proName 前导空格 ：73＝注册名 trim 同构·②.3-8 有意差异备案）。
- **P2 查询＝对接完成（查询腿零后端改动）**：REQ-53084192008e4a22b86937ea404aa88c 新端 interactions.json 在册（:2496·stores tc8mStore/tc8mStore_1）+tc8mStore_1 元数据 xa-metadata.json 39 列 table=TC8M→前端 iquery 直挂（store: tc8mStore_1·atc931/atc937/atb930 参数化+分页）。atc931 可空 and 开头旧缺陷（②.3-1）＝通道替换不复现，B10 有意差异族登记不修复。
- **P3 重置＝对接完成**：tddaeReset↔旧 resetForm :53-63；store 错位怪癖（②.3-6）不复刻＝新端单店无脱钩面（有意差异备案）。
- **P4 更新工资发放年月＝对接完成**：tddaeUpdate（form_2 门「请填写工资发放年月！」+proc 在册 TdSettleMisc.gengxinFafangNianyue·TC93 AAE001 连带改写）↔旧 doUpdate :216-250。
- **P6/P7 提交/取消提交财务＝移植+对接完成（本批核心后端件）**：PKG_财务.PRC_工资提交_批量 五支 flag 全移植（TdSettleMisc.gongziTijiaoPiliang+TdCaiwuGongziTijiaoProc 注册·/proc 面 213 在册）；铁律 1 双轨照 081 形制（INVALID 在册+运行时证据=081 双账活 B 档 09册 ：251+TC8M 库内三态）；前端 tddaeProc('1'/'2') 多选 atc8m0 串拼（首行前导空格+尾逗号逐字 ：317-319/:347-349）。**同池口径互恰**：flag'3'/'4'/'5'=I147-tdla 财务侧同 proc 单过程五支在册，勿再造并行状态字段（§四-4 兑现）；tdla 册如涉本 proc 引注本批移植位。
- **P9-P12＝对接完成（3 活 3 死并记）**：活三件（结算单元下拉 settleUnits/工资所属年月/发放次数）+死三件不渲染（div 无 jsid 消费面死＝死件不继承·②.1）；网格 12 列（tH 双行表头 zh 字典+atc8m3 值映射 0 待确认/1 确认可发放/2 已发放＝02册 §14 :311）+多选通道；form_2 ATC8G7 默认当前 yyyyMM；P12 atc8m0 串拼=P6/P7 载体。
- **P5/P8＝报表池族本批不派**（银行报盘 specialExport2 8 分支直查 TC93+费用清单弹窗 iframe 报表通道·随 I028 R2 窗族另批）：键位照渲染 disabled+wb-dsf-tip 注记（消费面可见不静默失踪·7 tip 在册：生成/查询/重置/更新/银行报盘/提交/取消）。
- **真发现申报（有意差异·回包面）**：旧端 err 拒支（任何拒文案）→PojoAction setTitle(null) 组包炸（net.sf.json JSONException null object·8091 catalina.out 实锚 DataCenter.setTitle:158）→恒 HTTP 500+errMsg 文案不可达用户（按钮静默无反应）+ProcedureService 层回滚当次＝**落库面当次回滚零落**（run7 变量隔离误判「部分提交」→run8 干净序列 A='0' 实锤勘正）；新端 fail(err,msg) 形制标 rollbackOnly＝落库面同构，回包 appCode=-1+errMsg 透出（文案可见）＝回包面有意差异呈报。
- **实弹与冒烟**：probe_ddcp281 run14/15 幂等双跑 VERDICT PASS（29 PASS/0 FAIL·S 链回滚/拒/吞行/五支 flag+空白段幂等重写+O 链 8091 重放对称+T1 双侧 7 行 17 列 CMP-OK（豁免=aae136/aae236 时间+atc8m0/baz002 夹具域序列）+Z0 双侧零残留）；norm281 真跑+pg-only 镜像自测双 PASS（8/8·ddcp257_norm 血统·判据列 17=proc 写侧）；UI 冒烟 smoke_tddae_281 run4 20/20（深链接 sub=tddae 直载/6 活键+银行报盘 disabled/7 tip 悬漂浮注/12 列头/查询腿 iquery 200 无失败 toast/wire500=0）。

### ③.9b 283 批 P5/P8 落定（2026-12-09，回执 284）——报表池族清池·P5 可用重建+P8 只读窗

- **P5 银行报盘＝可用重建腿落定（铁律 1 双轨·旧恒死如实入档候裁）**：salary.js tddaeExport（:218-241·前置三门逐字：「请选择结算单元」:128 verbatim/「含有没有银行账号的人员，无法导出」:138/「发放银行未填写，请先在结算单元中维护发放银行」:142+bbb002.substr(0,2) :136 同形）→ GET /wb/tddae-bank-export（WorkbenchController.kt :820-877）：8 分支 SEL 列序逐支对拍表入回执 284（'01' 吉林 3 列头 5 列含行名｜'02' 建设 9 列头 4 列｜'03''07''06''08''05' 五家 9 列头 6 列｜else 工商兜底 3 列头 3 列——**兜底 hql 硬编码 substr(bbb002,1,2)='04' 如实照抄不修**（②.3-2 同款·'04' 本身=工商正挂·其余前缀零行=照实）；直查 TC93 非 TC8M（②.3-3 旧同）；F_GET_AAA103 内联化 aa10 活字典（055 题二裁定 TdStatCases.a103 同形）；rownum→ROW_NUMBER() OVER(ORDER BY atc930)（277 先例显式定序）；xls=audit-baopan-export 同款 IOUtil 泛用形）+wb_audit_log 留痕（铁律 8·旧 specialExport2 通道无留痕＝通道差异随替换备案）。
- **旧端恒死四证（283 批真发现①·探针 run12-13 破案→run15/16 O08 恒死实拍形制定案）**：①源级＝cp33.jar `com.neusoft.lemis.cp33.hibernate.HibernateSessionFactory` 纯静态字段容器**无 static 块**（javap 定谳 work/ddcp283/servlet2_javap.txt）+全源树/部署树**零赋值点**（grep 双树）→factory 恒 null→getQueryList→factory.openSession() 必 NPE；②运行时＝8091 access log 全史 FileDownLoadServlet2 参数齐请求 **6/6 恒 500·0 成功**（4×200 全是参数缺提前 return 路径）；③catalina.out 裸 NPE×101（**JIT OmitStackTraceInFastThrow** 热路径丢栈故无栈帧）；④线序之谜＝servlet **finally 里 os.close() 先提交空 200**→容器 sendError(500) 晚于提交→**线上 200 空 body＋access log 记 500 双象**（run12 200 空档案即此形，非成功）。NPE→LemisBusinessException(-30032)→re-throw＝旧链全史不可用。处置＝新端可用重建（探针 S04b-j 8 支全绿）＋旧恒死入档候裁。
- **P8 费用清单（tddae 侧）＝只读窗落定**：tddaeFeelist（salary.js :242-246·无选拒「请选择结算单元」:128 verbatim——旧 openDialog 行点击蓝链无门＝键形新门呈报）→ feelistOpen("tddae") 与 I028 ②b 窗复用（para 无 aab004_1＝tddae_dialog.js :21 逐字·窗内无三键＝旧纯 iframe 只读同构·iframe 通道同 R2 候裁呈报见 I028 ③.9a）；281 disabled 注记摘除（salary.js :19-20/:464-465/:845 随动·tip 7→8 枚补「费用清单」注记）。
- **实弹与冒烟**：probe_ddcp283 run15/16 幂等双跑 VERDICT PASS（48 PASS+12 CMP-OK·S 链含 S04b-j 8 支全绿/O 链 O08 恒死实拍 8 支 200 空 body+tc93 计数零写/T1 双侧 TB96 头+TC93 九行多重集 CMP）；norm283 真跑+pg-only 双 PASS（4/4·ddcp257_norm 血统·tb96 判据 25 列/tc93 多重集 12 列/tc05 3 列/aa04 both-absent·豁免册＝三发号器 atb960/baz001/baz002＋aae036/aae236 时间＋aaa040）；smoke_fee283 run4 33/33（M0-M13 ②窗族+N0-N8 ⑦活键 8/8·tips 7+8/wire500=0）；三绿 284 前缀复跑全鲜（24/24+111/111+api_coverage 全 PASS·work/284_e2e_*.log）。

## §四 判定

1. **真·未接整页**成立：新前端零面（grep 全零，字典非面）。
2. **后端半接态**（本批甄别新增口径，与 tddy 全零、tdix 已接成三档梯度）：2/3 proc 已移植在册候对接，1/3（工资提交_批量）未移植。
3. 银行报盘导出（specialExport2 8 分支）前后端双缺；费用清单弹窗报表通道无新对应。
4. 02册 TOP9 :325 移植主线遵-running：TC8M 三态（0/1/2+ISEMPTY 闸+ATC8M4/5 痕迹）＝发放唯一真相，补面批须「保留单过程多分支或拆状态机，勿再造并行字段」。
5. **【281 补记】**1-3 项全数落定：整页补面完成（③.9a·10 接+2 报表池族不派随 I028 R2 另批），半接态消解（3/3 proc 在册）；「保留单过程多分支」兑现＝五支 flag 单 proc 移植零并行字段。
6. **【283 补记】**报表池族清池（③.9b）：P5 银行报盘可用重建落定（8 分支逐支对拍在案·旧端 FileDownLoadServlet2 恒死四证入档候裁——**裁决前旧链不可复现＝忠实体感差异呈报**）；P8 只读窗落定（通道 iframe R2 候裁呈报随 I028 ③.9a·占位呈现禁静默失踪）。键位 ④2 清池＝P5/P8 双双出池。

## §五 隔离月实测批候选

PRC_生成可结算单元/PRC_更新工资发放年月 实弹（写键，候隔离窗）；工资提交_批量 移植后五支 flag 对拍；银行报盘 8 分支导出文件对拍（8 家银行×标题/列形）；弹窗报表通道 bdeb761c 新侧对应物裁决。
**【281 补记】**五支 flag 对拍已落（run14/15 双跑 VERDICT PASS·③.9a）；生成/更新两 proc 实弹未单独立弹（本批经 P1/P4 前端通道+隔离月夹具域同套约束，候后续波补）；银行报盘 8 分支对拍+弹窗通道裁决随 I028 R2 窗族另批（P5/P8 不派维持）。
**【283 补记】**8 分支对拍已落（run15/16 O08 旧端恒死实拍 8 支+S04b-j 新端 8 支全绿+逐支对拍表入回执 284）；弹窗通道＝窗面落定+iframe 通道可达性 R2 报表引擎候裁呈报（占位区候选 M15 代理转发/M22 静态复刻·裁决未下不接线）。

## §六 复测指引

probe=work/probe_tddae_live.py（8091 只读；JSESSIONID work/cj_legacy_local.txt）；产物 work/tddae_live_probe.json+tddae_live.png+tddae_dlg_live.png。写键六处（doCreate/doUpdate/doCom/doCancel/btn_query 重放/弹窗无写键）均未点。

## §七 R 核销

无（盘点表 tddae 零行实查+00-总表 ：86 R 列「—」；勘误申报：无）。

## §八 运行时一证（8091 只读，会话实测）

- **主面 7 键全活**：label 逐一实读＝生成工资发放数据/查询/重置/更新工资发放年月/银行报盘/提交财务确认/取消提交财务，visible 全 true（main_pass=true）。
- 条件面 7 label 全读出（6 条件+form_2 ATC8G7）——含死条件三件照常渲染（死在 JS 消费面非渲染面）。
- **活弹窗硬证**：DialogUtil 直开（同形 openDialog :103-123 只读）→iframe src 逐字 `Report-ResultAction.do?reportId=bdeb761c-8e76-42c0-801f-53fa79b0fcac&atb930=37182&atc931=202611&atc937=1&atc932=202611&aae002=202611`（hasReport/hasReportId 双 true）——与 tdix 死壳（btn_query is not defined）成 B1 对照对。
- pageerrors_all=**空**（7 connect 全挂成功，无 tdix 型挂而即死）。
- 运行时两项 null 如实记：grid 列数枚举空（空店态 header 未渲染，列面以 JSP :92-105 实文为据）；死条件无 jsid 运行时探测 null（dojo 渲染剥 renderType 属性，无 jsid 以 JSP :63/:69/:75 实文为据）——两处均源实文锚定，不影响 verdict。
- console 噪音＝码表族 500（atc937 单+atc937/bbb002/atc8m3/aae119 多件）+unload policy+404×1，重放环境常态不计 verdict。**verdict=true**（main_pass ∧ dialog_pass）。
