> 【327 批整理注记 2026-12-10】本文所引历史脚本（scripts/ 下 e2e_bc*/probe_ddcp*/probe_write*/w*_smoke·norm*/census*/norm281*/uat_* 族）与历史批盘档（work/ddcp257~ddcp321 系·含 _auto）已于 327 整理批挪入 `work/backup_tidy_20261210/`（原相对路径镜像保留·全程零删除·映射表 `work/ddcp327/327_move_plan.tsv`）；六绿脚本、scripts/db|replay、work/ddcp305|ddcp323 及种子迁移数据族留原位未动。按原路径经映射可溯。

# I048-tdhac 经营情况统计表（按单位）（B1 第 48 份·229 批·统计报表域写重灌面·R291）

> 项定位：旧 td/h/ac/ **3 文件**（tdhac_cont.jsp 75 行＋tdhac_cont.js 76 行＋tj0z1Store.ds.js 1 ds：**rowSetName T.TJ0Z1**〔ds :17 verbatim＝统计结果表〕·页面形制：3 键〔统计 jsid_tj/查询 jsid_query/清空 btn_reset〕2 条件〔aae002 业务年月＋aaa030 险金户主键 QS 三列 popup〕**统计结果 TitlePane=lemis.layout.Iframe jsid=iframe :68**＝消费面本体〔报表呈现〕）｜新侧 **前端零面**（静态 grep tdhac static/js **0 行**＋probe216 运行时 query 页签 31 键枚举零 hac＝**消费面缺如双证**〔229 单 §一.乙〕）×**过程侧 /proc 在册**（PKG_统计报表.PRC_劳务派遣单位经营情况统计表＝ProcGatewayController 清单在册·TdStatCases.kt :1422 procName 注册→:773 jyqkTjb 四参）。09册 :329 登记语境：tdhac 系「只过一证/未展开项（如实申报）」〔079 台账目录级·本批全键级展开〕。worklist 位 46：`{"in":"I048","code":"tdhac","n":1,"title":"经营情况统计表（按单位）","risk":"结合部","vols":["09","12"],"rns":["R291"]}`。
> 判定：**部分接（过程侧 jyqkTjb /proc 在册＝「一致(过程侧)」半亲读复核维持×消费面整域未建＝「消费面未建」半双证维持）**——R291 系**分域判词第二例**（R200「判词域分记」先例同款）：判词两半各自亲读复核见 ④段单列。×真缺口＝立档 1（④P3 强×1）：**④P3 强消费面＋写键整域未建**（统计键 jsid_tj :63→doTj :34-57〔validate 门「请校验必录项目!」＋**lemis.util.getProcedure("PKG_统计报表.PRC_劳务派遣单位经营情况统计表", paraIn=[aae002,aaa030,aae011,aae011], …) :38-:41 四参**〔aae011 双传＝ACCOUNT+经办人同名·卷41 :12 [ym,1,jiaq,jiaq] 恰合〕＋appCode==-1 报错 else「统计成功!」showMsg＋成功后 initPage() 刷新报表〕＋查询键 jsid_query :64→initPage :59-76〔validate 门同款＋**reportId="4a530736-cf27-4b14-abe2-dbb6290372a2"**（tddd_dialog2 表报）＋url=Report-ResultAction.do?reportId=…&aae002=…&aaa030=…&aae011=…＋iframe.setSrc 540px＝**旧消费面=iframe 报表呈现**〔12册 :274 行17「UniEAP 报表库三表＋iframe→无报表引擎（二阶段候选）·有意差异（全域）」＝消费面未建系全域有意差异的 tdhac 落点·如实记呼应〕〕＋清空键 btn_reset :65 label「清空」＋条件 2 字段〔aae002 业务年月 **预填当前月 yyyyMM** :11/:31＋aaa030 险金户主键 QS QuickSearch configId=qs_aa03 popup 三列：险金户头名称 aaa031 200px/社保账号 aaa032 150px/公积金账号 aaa033 150px :47＝I067 azad aaa030 QS 三列同族组件〕＝/proc 通路在册而前端零调用零读端点）。×⑤1＝进页形制（aae002 预填当前月＋validate 门两键同门「请校验必录项目!」＋两侧进页 safe：旧 page_init 无自动统计·probe216 旧 reqs 零 interaction＋iframe 静止未 setSrc〔probe216 iframe_stat hasIframe=true src=页面自身〕vs 新侧整页未建）。×⑥死组＝cont :15 注释死（aaa030_bz 取值行）＋:23-:24 注释死（tc9uStore 注释死＝跨域死引用·tdhac 1 ds 仅 tj0z1Store）＋doClearAa03Bz :21 clearStateNoEvent 活（申报不占行）。
> ③.9 计数：④1⑤1＝**2 行**（立档 1·⑥死组申报不占行）。

## ① 项定位（三证）

- 旧：td/h/ac/ 3 文件（1 ds tj0z1Store＋cont jsp/js·**hac 与 hc 一字差 word-boundary 从严**：grep -rln "tdhac" 全域仅 td/h/ac/ 3 文件集外零〔work/mg_hac_oob.txt 0 行〕＋tdhac 卷反向 grep `tdhc(?!a)` PCRE 负向零〔work/mg_hac_h.txt〕＝双向互锁边界干净）。菜单登记：12册 :273（行 16·R291 母锚）＋05卷语境〔12册 :274 行17 统计报表呈现〕。09册 :329「只过一证/未展开项」登记如实记。
- 新：过程侧 TdStatCases.kt :1422（procName 注册）·**前端零面**（static/js/pages 全域 grep tdhac 0 行＝work/mg_hac_new.txt）。
- 双副本：rainbowpq/work/rcpq_backup_20261126_pre_fresh（同 I051 册 ① 形制）。

## ② 旧系统全链（probe216 实拍·写键全不点·统计键红线）

**connect 5 条全录**（tdhac_cont.js page_init :3-12）：jsid_query onClick initPage :5＋btn_reset onClick resetForm :6＋**jsid_tj onClick doTj :7**（统计写键）＋jsid_aaa030_bz onSelect doSelectAa03Bz :9＋onClear doClearAa03Bz :10＝**5 条全活**＋:11 aae002 预填当前月（进页即填）。**键族 3 键**（jsp 实拍）：jsid_tj **统计** :63（lemis-icon-leval）＋jsid_query 查询 :64＋btn_reset **清空** :65（label=清空 非重置如实记）。**probe216 实拍**（work/probe216_live.json＋p216_old_tdhac.png）：btns 3 verbatim「统计/查询/清空」＋labels 2 verbatim（业务年月/险金户主键）＋flds 15＋gridRows 0（表单页无网格）＋funcs doTj=function/initPage=function/page_init=function（doReset=undefined 系探针名单模板族名·页面实际=resetForm :26·如实记）＋**reqs 零 interaction＝进页无自动统计 safe**＋**iframe_stat hasIframe=true src=页面自身**（iframe 静止未 setSrc＝统计/查询前消费面空白）＋pgerr 0（**统计键 jsid_tj 全程不点红线**）。腿锚：**doTj :34-57**（form_1.validate() 门＋aae002/aaa030 取值＋:38 **proName="PKG_统计报表.PRC_劳务派遣单位经营情况统计表"**＋:39 paraIn=[aae002+'',aaa030+'',getUserInfo()["aae011"]+'',getUserInfo()["aae011"]+''] **四参**＋:41 lemis.util.getProcedure＋:42 appCode==-1→MessageBox.alert errMsg＋:48 else showMsg「统计成功!」＋:49 initPage() 刷新报表）；**initPage :59-76**（validate 门＋:66 para="&aae002="+aae002+"&aaa030="+aaa030+"&aae011="+aae011＋:67 **reportId="4a530736-cf27-4b14-abe2-dbb6290372a2"**〔tddd_dialog2 表报〕＋:68 url=Report-ResultAction.do?reportId=…＋:70 iframe 540px＋:71 iframe.setSrc）；doSelectAa03Bz :13-19（QS 选择带出 setText aaa031）；doClearAa03Bz :20-25；resetForm :26-32（tj0z1Store reset+addRow＋aae002 预填当前月）。

## ③ 新侧全链（过程侧键级·前端零面）

**过程侧**：ProcGatewayController GET /proc 清单「PKG_统计报表.PRC_劳务派遣单位经营情况统计表」在册实查＋TdStatCases.kt **:1422** `override fun procName() = "PKG_统计报表.PRC_劳务派遣单位经营情况统计表"`→**:1424** `handle = c.jyqkTjb(...)`→**:773** `fun jyqkTjb(prmAae002, prmAaa030, prmAccount, prmAae011)` **四参**（与旧 paraIn 四参对齐·aae011 双传 ACCOUNT+经办人）。e2e 在册：scripts/e2e_bc67_stat.py :124/:126/:403-:413（BC-67 波统计域 e2e·prm_aae002/prm_aaa030/prm_aae011 三参直调〔少传 ACCOUNT 系 e2e 用例口径·Kotlin handle 四参映射如实记〕）。**前端侧零面双证**：静态证①grep -rn "tdhac" rcpq-web/src/main/resources/static/js/ **0 行**（work/mg_hac_new.txt·grep_exit=1 真值）＋运行时证②probe216 ?tab=query 页签 31 键全枚举〔tab-hb/tab-hc/tab-hcc/tab-hdd/tab-hff/tab-hm/tab-ip/tab-iw/tab-hq/tab-lv/…共 31〕**零 *hac***（tdhac_tab_hits=[]）＋nav 文本零统计页签＝**消费面缺如双证齐**（229 单 §一.乙「probe216 静态＋运行时双证」兑现）。registry：tdhac 无 REQ 码（走 /proc 通道非 interaction·registry grep tdhac/tj0z1 零命中如实记）·/proc 端点在册≠前端消费（ProcGatewayController audit 留痕·零调用如实记）。

## ④⑤ R291 分域判词复核段（两半各自亲读·单列必备）

- **判词本体两处亲读**：盘点表 :302 verbatim `| R291 | 统计报表(12) | :273 | 一致(过程侧)；消费面未建 | 结果表重灌语义 | 结合部 | 批1 |`；12册 :273 母锚 verbatim（行 16）＝`| 16 | 结果表重灌语义 | 先 DELETE 按月再整月重建＝写操作（卷 41 形状律㊴；tdhac 并发互覆盖） | 同构（各 fun/proc DELETE+INSERT 段）；新前端无键故无并发面 | 一致(过程侧)；消费面未建 |`。
- **半一「一致(过程侧)」亲读复核维持（重灌语义逐环节·229 单 §六.1）**：重灌语义本体＝**DELETE+INSERT 族（非 TRUNCATE 族）**·两侧逐环节对齐：①**旧侧本体出处链**＝12册 :273 判词引「卷 41 形状律㊴」→卷41 :35 ㊴ verbatim「统计结果表全为派生数据: 每过程先 `DELETE FROM TJxx WHERE 年月` 再整月重建」＋卷41 :12 实弹行「PRC_劳务派遣单位经营情况统计表(年月,机构,ACCOUNT,经办人) [ym,1,jiaq,jiaq] TJ0Z1 隔离月 209901=40 行 ✓ 真月 202412=46 行 ✓」＝**卷34 编译复活后 11/11 PASS 实弹**（铁律 1 运行时证据在案·非 INVALID 残骸）＋卷41 :26「6979 行全为经营统计表所写」〔终止统计 TJID 恒 NULL 从未成功＝发现②定性〕——PG tj0z1 现值 **6,979 行恰合**（2026-12-08 实测）；②**新侧逐环节亲读**（TdStatCases.kt jyqkTjb :773-:909）：用户/机构恰 1 行门 :775-:780（否则 ORA-01403 抛）→**DELETE 环节 :781-:783** `DELETE FROM tj0z1 WHERE iflock='0' AND dtype='1' AND aae002=?::numeric AND aae011=?`（按月+操作人+未锁定+经营类 dtype='1'）→NULL 年月删后短路 RETURN :784→单位游标 :785-:790（ab01×tb90 aae100='1'＋EXISTS tc90＋aaa030=入参 ORDER BY aaa030,aab001）→行循环 :791-:902〔leader 门 :793-:794（isleader='0'∧bae011≠prmAccount→行跳过 __SKIP__ code 保持 1）＋tj 组装：tjid=guid＋dtype='1'＋atj001-006 按 aab019 分类 :804-:811＋TB90 三日期块 tb90Dates('01'/'02'/'03-05') :813/:841/:854（SELECT INTO 语义 0/多行→全 NULL :911-:928·**第三块失败 ATJ00M 置 NULL＝复制粘贴错忠实 :856-:857**）＋TC90 人数块 :814-:828＋TC93×TC8M 工资块 :833-:840＋退工块 :842-:847＋学生块 :858-:869＋TB93 max(atb930)＋AA10 标量子查询 :871-:889〕→**INSERT 环节 insertTj0z1 :934-:949**（Oracle UK_TJ0Z1(aae002,aab001,account,aaa030) PG 未同步→**预探测仿真 DUP_VAL_ON_INDEX** :935-:939 uk>0 静默跳过＋异常含 duplicate key 静默跳过 :944-:948＝「INSERT DUP→静默继续」:771 忠实）→外层异常面 :904-:908「统计出错，原因为：${e.m}」（ORA-01403 文案外层接 :769）＝**「先 DELETE 按月再整月重建」逐环节坐实**；③判词「tdhac 并发互覆盖」＝DELETE 带 aae011 操作人维度＋12册 :273 旧侧注＋「新前端无键故无并发面」＝消费面未建半的并发维度·两侧各自自洽。
- **半二「消费面未建」双证亲读维持**：静态证①（grep 0 行）＋运行时证②（probe216 页签 31 键零 hac）＝新前端零键零 iframe 零读端点·12册 :274 行17「统计报表呈现：UniEAP 报表库三表＋iframe→无报表引擎（二阶段候选）·有意差异（全域）」＝全域有意差异语境的 tdhac 落点（消费面未建非 tdhac 专属缺口·系报表引擎全域未建的实例·如实记呼应）。
- **判词域外分记**：R291 判词域=重灌语义（过程侧）＋消费面缺如两面·旧页面键族/条件族/QS 组件形变系判词域外如实立档（R007/R200/R227 口径）。

## ⑥ R 行核销

- **本册核销＝R291**（盘点表 :302 verbatim 见 ④段）——判词「一致(过程侧)；消费面未建」两半亲读复核**维持**＋**worklist 位 46 rns ["R291"] 维持零勘正**。
- 00-总表判定列键级精化＋00b 判定列随精化（229 批）。

## ⑦ 真缺口立档（③.9）

| ③.9 | 池 | 内容 | 锚 |
|---|---|---|---|
| ④P3（强） | 界面件池 | **消费面＋写键整域未建**（统计键 jsid_tj→doTj :34-57 /proc 四参调用链＋「统计成功!」＋成功后 initPage 刷新＋查询键 jsid_query→initPage :59-76 报表 iframe reportId=4a530736 Report-ResultAction.do 消费链＋清空键＋条件 2 字段〔aae002 预填当前月＋aaa030 QS 三列 popup qs_aa03〕＋validate 门两键同门＝/proc 通路在册前端零调用零读端点·12册 :274 行17 无报表引擎二阶段候选全域差异呼应） | tdhac_cont.js :34-:76 verbatim＋TdStatCases.kt :1422/:773＋work/mg_hac_new.txt＋probe216 tdhac_tab_hits=[] |
| ⑤1 | —（不立档） | 进页形制（aae002 预填当前月 yyyyMM＋validate 门「请校验必录项目!」两键同门＋btn_reset label=清空＋两侧进页 safe：旧 reqs 零 interaction＋iframe 静止） | — |

## ⑧ ⑥死组申报（不占行）

cont :15 注释死（aaa030_bz 取值行）＋:23-:24 注释死（tc9uStore reset/setDataStore 注释死＝**跨域死引用**·tdhac 1 ds 仅 tj0z1Store·同 tdhc 域外死引用族如实记）；doClearAa03Bz :21 clearStateNoEvent 活调用如实记。

## ⑨ probe216 运行时一证（只读·写键全不点·统计键红线）

verdict=true·证据 work/probe216_live.json＋p216_old_tdhac.png：旧 tdhac（8091 td/h/ac/tdhac_cont.jsp·JSESSIONID cookie 注入）：btns 3 verbatim「统计/查询/清空」＋labels 2 verbatim＋flds 15＋gridRows 0（表单页）＋funcs doTj/initPage/page_init 全 function＋reqs 零 interaction（**进页无自动统计 safe**）＋iframe_stat hasIframe=true src=页面自身（**iframe 静止未 setSrc**＝消费面空白待触发）＋pgerr 0（**统计键 jsid_tj 全程不点红线**＝写重灌面绝不实弹〔重灌写操作·卷41 实弹证据已够·probe 只读红线〕）。新 8080：页签 31 键枚举零 hac（tdhac_tab_hits=[]）＋静态 grep 0 行＝双证齐。**PG 实测**：tj0z1=**6,979 行**（卷41 :26「6979 行全为经营统计表所写」恰合＝现值全系 dtype='1' 经营重灌产物·终止统计从未成功定性吻合）。

## ⑩ 错配专条＋三层存活性＋双副本

错配六组全过（grep_exit 真值经文件重定向）：①tdhac 卷 grep `tdhc(?!a)|tdhb|tdhcc|tdhdd` PCRE 负向零命中（work/mg_hac_h.txt 0 行·**hac 与 hc 一字差从严**）；②tdhac 卷 grep `tc90|v_tc90` 零命中（work/mg_hac_tc90.txt＝统计域勿吸·**tc90 消费在过程侧 Kotlin jyqkTjb :786-:867 系合法消费面**非页面级·逐条判明如实记）；③tdhac 全域集外零（work/mg_hac_oob.txt）；④tdhc 卷反向 grep h 系近名零（work/mg_hc_h.txt·互锁）；⑤tdhc 卷 grep tdhm|tddag 零（work/mg_hc_stat.txt）；⑥tdhac 无 REQ 码如实记（registry grep tdhac/tj0z1 零·走 /proc 通道）。三层：键层＝probe216 旧 3 键实拍（统计/查询/清空·统计键红线不点）＋新侧零页签实拍；connect 层＝5 条全活＋:15/:23-:24 注释死申报；REQ/proc registry 层＝/proc 清单在册实查＋TdStatCases.kt :1422 procName 注册实文＋前端零调用双证＋e2e_bc67_stat.py 在册（BC-67 波）。双副本：rainbowpq/work/rcpq_backup_20261126_pre_fresh/pages/td/h/ c＋ac 卷 diff -rq IDENTICAL 0 diff（真备份路径·229 单 §四.3 裁准形制）。

## ⑪ 兑现（353 批·2026-12-11·「tdhac 消费面＋写键整域批」＝四波完结回主池首批·回执 354）

- **T1 统计写键腿（接线验证形·过程已在册）**：jsid_tj→hacTj＝form_1.validate() 门「请校验必录项目!」:55-57 半角叹号 verbatim（tj0z1Store ds 元数据 aae002/aaa030 双 nullable=false＝双必录）＋/proc PKG_统计报表.PRC_劳务派遣单位经营情况统计表 四参接线＝TdStatCases.kt :1426-1432 TdStatJyqkProc 注册恰合（prm_aae002/prm_aaa030/prm_account/prm_aae011＝旧 paraIn :38-39 getUserInfo→oper.aae011 等价）＋「统计成功!」:48 半角 verbatim＋成功后 initPage 刷新 :49。**红线裁量继承兑现**（卷41·单 353 铁条）＝统计键系写重灌面（jyqkTjb :786-788 DELETE FROM tj0z1 WHERE iflock='0' AND dtype='1' AND aae002/aae011 无键域隔离＋12册 §13 ⚠「并发两经办人统计同月会互相覆盖」）——probe/ui 统计键零 /proc 调用＝空表单 validate 门真点拦截（零库写）＋条件齐备态存在且 enabled 不点击如实记（U6 redline-notfired 腿）。
- **T2 查询消费腿＋清空键＋条件域**：jsid_query→hacInitPage :59-76 verbatim＝报表 iframe 540px（:69 iframe.domNode.style.height="540px"）＋reportId="4a530736-cf27-4b14-abe2-dbb6290372a2"//tddd_dialog2表报 :66 verbatim＋Report-ResultAction.do :67-68→**新消费通道＝GET /wb/report-pilot/static**（R 系双通道定谳：生产接线＝static 分发·salary.js :129/tddy.js :101 先例形；proxy=M15 样例保留不进生产）。**4a530736 不在 static 分发四支**（EFE_REPORT_ID/PILOT_REPORT_ID/TDDX_PRINT/TDDX_PRINT2）→**400 诚实呈现**（ReportPilotController.kt :223 else throw ResponseStatusException(BAD_REQUEST,"unknown reportId")＝O04b 旧端同参引擎错误页同形·通道替换面申报）；400 body＝Spring 默认 error JSON（server.error.include-message=never·reason 不落 body）；body 形制＝Accept 协商（浏览器 Whitelabel HTML/curl JSON·两者均 400 诚实）＝probe353 run2 取材课在册。btn_reset→hacReset :26-32 label「清空」verbatim。条件 2 字段＝aae002 预填当月 yyyyMM（page_init :11）＋aaa030 QS＝**承载形变申报**（旧 QuickSearch popup 550×200 三列〔QuickSearchConfig.xml :2986-2993 qs_aa03 verbatim：险金户头名称 aaa031 200px/社保账号 aaa032 150px/公积金账号 aaa033 150px·`FROM AA03 WHERE (aaa031 LIKE '%?%')` 包含形·defaultRowNumber 30〕→EP el-dialog「险金户头选择」640px＋显式检索键＝REQ-b073b826 aa03Store aaa031__like 包含形等价＋doSelectAa03Bz :13-19 setText(row.aaa031)→value=aaa030/显示=aaa031＋doClearAa03Bz :20-25→input @clear 承载）。「未检索到险金户头」warning＝新面承载文案（iwQSearch 349 先例形·如实申报）。
- **挂载形制**：hac＝硬编码 el-tab-pane（key/name="hac"·azba :2371 先例形）＝旧页无主网格无查询 REQ·三证齐备（12册 05-统计查询.md :151 §13 登记＋tj0z1Store.ds.js rowSetName T.TJ0Z1＋cont.js connect 5 条触发面实挂＝setInteraction 不适用 connect 即实挂）·**菜单序差异如实注记**（新面自定义面集中区与 azba 同区）；hac 非 TABS grids 键→`?tab=query&sub=hac` 深链接不适用（query.js :1673 st.grids[sub] guard）＝UI 子页签真点击激活（ui353 run1 课在册）。⑥死组不搬＝cont :15 aaa030_bz 取值注释死＋:23-24 tc9uStore_grid/grid_1 注释死（跨域死引用·kanA 在档）。
- **⭐T1.5 净发现①＝地板健康断言首验即命中实雷＋抬段**（seq_offset.sql 353 段·352 裁④ 成规首兑现）：seq_lineage353.sh FLOOR-HEALTH 段首拍 **[FAIL] seq_tc90_list_ikey next=141671 < tc90_list.ikey max=9866134**（同步族=wb_sync_log FULL 到港史 read=56729/夜三证）。写面两处活链（TdInfraCases.kt :437 nextval 单合同复制＋TdbpImportCases.kt :975 INSERT..SELECT nextval tdbp 导入批量）＝全域夹缝地雷（ikey 全域 0..986 万连续分布·即时雷区 [141671,300000] 已占 368 行）。键域考据三证（work/ddcp353/353_oracle_tc90list_probe.log·备份库 172.16.0.60 只读探针）：①旧 Hibernate generator＝SEQ_TC90_LIST_IKEY 独立序列（TC90_LIST.hbm.xml :13-14 实文·非 SEQ_SYS_BAZ002 共享域）；Oracle last_number=84373(cache=20)＝PG seq 爬行段 141670 已越过 Oracle 发号器现值＝双向夹缝带（Oracle 侧 [80000,200000] 已占 7159 行·未来爬行带与 PG 写面带在 141671+ 段重叠）；②高段 1..9870994＝历史混发域（ikey==TC90.atc900 同值 3605 行＝复制键证据·存量全集已同步＝PG 56896 行恰合·增量不再进）；③max(IKEY)=9870994 与 SEQ_SYS_BAZ002=9871707 贴合系**历史分布巧合非因果**（差点误判 baz002 域——hbm generator 实文定谳推翻·TC90_LIST 无触发器无列默认）。**抬 1e7 段定谳**＝避开爬行带（月数百级·爬到 1e7 需百年量级）＋避开封顶混发域（9870994）＋与 baz002 PG 段（5e7）不相交。抬段后 floor_health353.py 复拍 **18/18 ALL PASS**（353_floor_health_rerun.log·首拍 FAIL 史行在 353_seq_lineage.log 保留勿删）。防复发恒行兑现＝352 裁④「六绿申报增列 last_value≥表 max」本批起执行。
- **T5 双层实弹**：probe353 9/9（run3 权威·scripts/ddcp353/probe353.py·纯读面形制＝零夹具零 DELETE 循环＝零自产域如实申报〔319 先例〕·S0 tj0z1 census=6979/202611 前拍＋aa03=4＋AU0 基线＋SEQS snap·W1 /proc 注册面含 PRC_劳务派遣单位经营情况统计表〔零调用＝红线〕·W2a static 4a530736＝400 诚实〔run2 课：断言形改 status 400+status:400+path＝include-message=never〕·W2b unknown 支零 audit·W3 已分发支缺参 400 形制活证〔efe54027〕·W4 QS aa03 通路 totalCount=4 四列齐·W5 tj0z1 census 前后等零写不变式·S9 seq deltas 全零＋audit delta 全零〔全 GET 纯读面〕）＋ui353 10/10（run3·scripts/ddcp353/ui353.py·U0 真点击子页签「经营情况统计表(按单位)」→#pane-hac〔run1 课＝顶层菜单组非 role=tab＋sub=hac 深链接不适用〕·U1 业务年月 EP display 形 2026-12〔run2 课＝value-format=YYYYMM 系模型面·显示面 EP 默认 YYYY-MM＝nb 同形承载·六位真值面由 U4 URL 实证〕·U2 统计键空表单门真点拦截「请校验必录项目!」精确半角＋POST /proc delta=0＝红线零库写实锚·U3 QS 弹窗检索吉林→4 行→点首行→输入值=吉林省彩虹人才开发咨询服务有限公司·U4 查询键 CAP 捕 GET /wb/report-pilot/static?reportId=4a530736…&aae002=202612&aaa030=…&aae011=…＋iframe src 同串＋iframe body 400 呈现〔331 课轮询·三形兼容〕·U5 清空→年月回当月＋险金户清＋占位恰 1〔run2 课＝占位断言取 v-else 独有子串防 kv 头同子串二义〕·U6 红线不点腿＝统计键存在 enabled 不点击如实记·U12 零 pageerror·S9 tj0z1/aa03 前后等＋audit delta=0＋seq deltas 全零＋SWEEP 零自产域）。三重放全绿＝probe347 21/21＋probe349 12/12＋probe351 12/12（work/ddcp353 三 log·347 哨兵每批必重放）。
- **六绿谱系**＝seq_lineage353.sh 十二序列五 snap 包四 gate（smoke_fee283 46/0＋e2e_business＋e2e_import_sys＋api_coverage 全 PASS·frame 只进不退 PASS 零负·段级 deltas＝gate 自耗与 345-351 frame 同形非本批面·probe/ui 段 seq 自录互恰＝本批纯读面业务+audit 全零）＋**⭐FLOOR-HEALTH 段**（352 裁④ 首验＝PASS 15＋INVENTORY 2＋**FAIL 1＝净发现① 实锚**→抬段后复拍 18/18 ALL PASS＝353_floor_health_rerun.log）＋**三证**＝app51（PID 1336482＋jar mtime 2026-12-11 01:31:43＋Started 2026-12-11T01:36:46.057·work/ddcp353/353_runtime_three_proofs.log·jar 变更＝query.js static 资源→重建重启＝LaunchedURLClassLoader 恒行·重建史 app50→app51）。
- **恒行**：本批自产物＝零（纯读面零夹具零 DELETE 循环＝零自产域如实申报·319 纯读面合法形制）＋audit 行留痕不清场（probe/ui 全程 audit delta=0＝全 GET 纯读·如实）＋零真域写面（probe/ui 统计键零 /proc 调用＝红线裁量继承·写面唯一邻接＝净发现① setval 抬段非表数据）＋DDL 面＝零（铁律8 重灌域二态判定＝**有物理删 DELETE+INSERT 族定谳如实申报**〔jyqkTjb :786-788 DELETE 亲读＝TdStatCases.kt 在册·341 批验过〕——**重灌面列改造与否系裁件勿径改·候裁挂回执 354**·RCPQ_TEST/旧库零 DDL＝边界铁线）＋rainbowpq 仓零写（只读 sed/grep 亲读＋Oracle 备份库只读探针）＋零部署树写＋凭据零字面量（PGPASSWORD env 不入 git·Oracle 探针脚本连串带 ccrcpq/ccrc 落 work/ gitignore＝不入提交面）＋文案 verbatim 零杜撰（kanA 亲读实录 work/ddcp353/353_kanA_tdhac_src.log·「请校验必录项目!」/「统计成功!」/「清空」/qs_aa03 三列头全 verbatim·「未检索到险金户头」＝新面承载文案如实申报）＋seq 烧号如实账（本批纯读零烧号·floor 首拍废跑系只读）＋SX 同步面如实（TC90_LIST∈全量发现同步族三证在册）。
- **复测指引**：`python3 scripts/ddcp353/probe353.py`＋`python3 scripts/ddcp353/ui353.py`（自仓根·纯读面可复跑）＋`python3 scripts/ddcp353/floor_health353.py`（地板健康断言·352 裁④ 成规件）＋`bash scripts/ddcp353/seq_lineage353.sh`（tee work/ddcp353/353_seq_lineage.log）。

## ⑫ 实施备案（353 批·2026-12-11）

- 施工域＝I048 P3 单行摘池账面＋query.js hac 页签建面（产品面 1 文件）＋净发现① 抬段 seq_tc90_list_ikey（seq_offset.sql 353 段）＋floor_health353.py 成规件＋T4 册面随动。
- 单 353 预书四数＝(a) 158 恒/pending 53→52/已实施 105→106/池④41→40 强 4→3·池①6·池②1·池③3 恒/五段和 6+1+3+40+2=52——实施后册面恰合（353_v3_checks＋353_final_count_check 机械断言背书）。
- 发号抬段先查兑现＝单 353 预书「本批预期无新激活序列面」**落空＝净发现① 实锚一条**（seq_tc90_list_ikey 系既有写面序列地板落后·非新激活面·如实申报）。
- ledger 链：.pre 期望＝97c2d759（==351 批 .post 精确等·开工亲算）＋.post(working) committed 后双等复核＋trajectory 双实拍 HEAD 四数锚。

## ⑬ 单361 活面实拍备案（2026-12-11·hac report 渲染接线件②·declare-only 零池动）

单361 纯考据 declare-only（活面静态基线抽查·azad 已 357/358 结案·iwFp 件①见 I063 册 §⑬）。
探针＝scripts/ddcp361/probe361.py（run7 权威 24/24 ALL PASS·log＝work/ddcp361/361_probe_run7.log）。

**旧源锚（grep -n 实测）**：tdhac_cont.js＝page_init :3-5（三 connect）·:11 aae002 预填
（setValue(dateFormat(lemis.util.getCurrentDBTime(),"yyyyMM"))）·doTj :34-57（统计键·写重灌
红线零调用）·initPage :59-76＝查询消费链：form_1.validate 门（:74-76 else showMsg
「请校验必录项目!」半角）→:61/:62 取值→:66 para="&aae002="+aae002+"&aaa030="+aaa030+
"&aae011="+getUserInfo()["aae011"]→:67 reportId="4a530736-cf27-4b14-abe2-dbb6290372a2"
（//tddd_dialog2表报 注释 verbatim）→:68 url=unieap.WEB_APP_NAME+"/Report-ResultAction.do?
reportId="+reportId→:70 iframe.domNode.style.height="540px"→:71 iframe.setSrc(url)。
JSP＝:41 jsid_aae002·:47 jsid_aaa030_bz（QuickSearch qs_aa03·popup 550×200 三列）·:64
jsid_query·:68 iframe（lemis.layout.Iframe）。

**实拍定谳（旧端 4a530736 产出形态＝本批定谳点）**：
- 旧 iframe src 实拍 verbatim＝`/rcpq/Report-ResultAction.do?reportId=4a530736-cf27-4b14-
  abe2-dbb6290372a2&aae002=202612&aaa030=1&aae011=undefined`（:66-68 参数形逐段吻合·
  **aae011=undefined＝getUserInfo() 键面运行态缺第三证**〔与 I063 册 §⑬ aae019/aae020
  恒空同根因〕）
- 旧端产出＝**真实报表渲染在册**：iframe body inner_text 实拍「2026年2月末劳务派遣单位
  经营情况统计表·制表时间：2026年12月11日·序号/用工…」完整统计表 HTML——旧端报表引擎
  对 4a530736 活（标题月「2026年2月末」与 aae002=202612 不同＝报表内部取数形制·如实录
  不解读）
- 达成路径申报＝**JS 注入降级**（dijit.byId('jsid_aaa030_bz').setValue('1')＝aaa030 主键·
  新侧实拍 hac.src aaa030=1 同值域）＋真点击 jsid_query＝initPage 真链路——**非真点击选行**
  如实申报：险金户 QS（吉林+Enter 真键盘路径）服务端响应 code -30010「QuickSearch[qs_aa03]
  错误: null」NPE@QuickSearchService.java:44＝**与 tc90_2 双 configId 独立实测同死**（277 课
  负向断言双腿定谳不单腿外推）＝旧 QuickSearch 通用检索组件运行态死链→险金户选行经 UI
  不可达（353 批 probe/ui 侧 hac QS 通路 totalCount=4 系**新端 aa03Store 通路**·旧端 QuickSearch
  通道两形分记勿混）
- 空态门＝点查询 body 含「请校验必录项目!」＋提示信息框（提示信息/请校验必录项目!/确定
  verbatim·run2 body 文本实锚）＝:74-76 showMsg 运行态活证

**新侧对照实拍**：hac.src＝/wb/report-pilot/static?reportId=4a530736-cf27-4b14-abe2-dbb
6290372a2&aae002=202612&aaa030=1&aae011=jiaq（参数形 verbatim·通道替换 287 批接线先例形）
·产出＝Whitelabel 400 诚实错误页（GET http=400 实锚·不在 static 分发四支·ReportPilotController
:223 O04b）·QS 险金户选行＝**活**（弹窗检索吉林 4 行→点行 aaa031 带回＝旧 doSelectAa03Bz
:13-19 同态）·空态门「请校验必录项目!」verbatim 一致。

**裁决＝已知差异维持＋运行态双实拍强化**：通道替换面申报（353 批·回执 354）维持·
池① R 系报表模板迁移批候（只注记不并批）维持——本批新增运行态双证：旧端渲染在册
（报表 HTML 实拍）＋新端 400 诚实（http 状态实锚）＝「旧活新缺」形态定谳·候裁勿径改。
附带差异如实记：aae011 旧=undefined（getUserInfo 键面运行态缺）vs 新=jiaq（oper 在册）
——统计键 paraIn :39 getUserInfo 同键面（353 批「getUserInfo→oper.aae011 等价」系源码
形等价·运行态值面旧 undefined 新有值＝差异如实补记）。

**恒行申报**：同 I063 册 §⑬（零 DB 写·统计键零 /proc POST=0 probe CAP 实锚·旧侧零提交·
零 DDL·rainbowpq 仓零写·8091 只读·凭据先例形·文案 verbatim·inner_text 量纲）。
