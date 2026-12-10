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
