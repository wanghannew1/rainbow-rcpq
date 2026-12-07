# I088-tdck 社保异动报盘回盘 — 全键级册（B1 第 30 份）

> 页身份：人才派遣管理→社保管理→社保异动报盘/回盘｜旧页 `td/c/k/tdck_cont.jsp`（cont js 937 行＋弹窗 js **10** 个＋cont jsp 436 行·ds **25** 件）｜**旧页运行时活面＝tab1「社保异动结果」唯一可见页签＋活键仅 3 个**（查询/申报结果导入/补缴明细——tab2/3/4 整页签 removeChild 下线 :42/:56/:66·注释死 connect 7 处＋隐藏键 10 处·2026-12-08 agent 亲读+本会话复核 :79-80 定谳）
> 判定：**已接（主体三腿·通路替换 /wb/hz/\*）×扩围⑤候裁（六险种化＋旧死族复活键化）×旧死族不搬如实注记（非缺口）**——①查询腿：旧 doQueryBz `REQ-tdck_cont-query`（registry :7099）→新 `/wb/hz/roster` 六险种专用端点＝**通路整体替换**（grep "REQ-tdck" static/js 零命中＝旧 REQ 族前端零挂·死通路如实记）；②导入回盘链：旧 dialog_import（Import("tc9w_bp")＋重导物理删＋PRC_社保异动回盘校验/提交）→新 uploadBp multipart＋check/commit 三键＝**01册 §5 已裁「一致」（R008 母锚）**；③补缴明细：旧 dialog_bj（page_init :10 **自动 doCommit 即写库**）→新补缴明细键＝已接。×**判定翻转申报**：211 单承接预设「真缺口＝导出族整面」被亲读推翻——旧侧导出族（网报导出/手工导出/导出已导出数据）自身即三层下线死件（注释死 connect :8/:10＋键隐藏 :9/:11/:30＋doExpYdc 守卫恒真缺陷），**新侧不搬＝如实注记非缺口**；hz.js grep「导出」零命中恰与旧侧活面吻合。
> worklist 顺位第 25 位｜n=2：R008/R279（核销见 §七：**两行亲验保留·零错吸**·R279 增量＝死族复活注记归⑤）

## 一、三证合一

| 证 | 实文 |
|---|---|
| ①旧菜单树/角色清单 | 《角色界面清单/派遣社保.md》:404-503（tdck 节：健康度「⚠️ 部分可用(卷11 判读)」·键/REQ/八弹窗子页 proc 全景·dialog_modify 挂 REQ-b35c2997→tdck_tdckService.doSave {写：TC90 读：TC9W}）＋二期《01-单位协议与档案.md》§11-12（社保域页面实测·PKG_保险人员增减 INVALID 铁律 1 双轨：页面级+库状态级证据在）＋01册《01-新签报增链.md》§5 :96-106（**回盘导入/校验/提交链·指导方回源锚：PRC_社保异动回盘校验按 AAC002 查 TC90 MAX(ATC900) 打标 ace10a 3/2〔.60 包体 L1632-1647〕·未命中 '2'"匹配员工信息出错|"·同时 tc9w 置 atc9w8='4' 办结锁·提交三段参保/停保/异议→tc90_yy 登记**）＋11册《11-市医保与专项.md》**:409 表行31**（「审核通过/延续下月｜doPass/doNextBz〔tc90.atc90p/aaa201〕[旧·代码] tdck 页（hz.js:382-389 tip 锚）｜/hz/pass :691 //hz/next :677 同语义｜一致(细节属 01 册)」） |
| ②DS rowSetName | c/k 目录 ds **25 件**全录（2026-12-08 agent 亲扫·**勘正 211 单任务口径「21」**）：tc9wStore_grid/_L/_Q/_query/_bj_grid/_bj_query 六件→`baseDB.T.TC9W`＋tc9w_bpStore/_1→`T.TC9W_BP`（import 弹窗）＋tc9w_bp05Store→`T.TC9W_BP05`（bj 弹窗）＋tc9w_bp03Store/_1→`T.TC9W_BP03`（**目录内零引用＝死 ds 候选**）＋tc9w_hzStore_bz_1/_2/_3/_4＋tc9w_hzStore_bj_1/_2 六件→`T.TC9W_HZ`（回盘导入弹窗族）＋v_tc9w_hzStore/_1→`V.V_TC9W_HZ`（error 弹窗）＋v_tc9wStore→`V.V_TC9W`（**无任何 jsp include·仅 cont.js:215 getRS reset 挂名＝doReset 空转隐患·死 ds**）＋v_tc90_ab01_tb93Store_form/_grid→`V.V_TC90_AB01_TB93`（tab1 主面绑定）＋userStore/userStore1Store→CUSTOMDS（rowSetName:""·回盘日期参数列/exp 弹窗） |
| ③cont.js 实挂 | tdck_cont.js（937 行·page_init :4-83）：活 connect 十六处（**:7** jsid_query_bz→doQueryBz·:23/:24 jsid_aaa030 onSelect/onClear·**:36** jsid_import→doImport·**:37** jsid_bt_bj→doBj·:44-51 tab2 族·:57-60 tab3 族·:67-70 tab4 族·:77/:78 setGridRowClickSelect·:80/:81 id_no/id_no_2→doQuerySB）＋**注释死 connect 7 处**（:8 doExportBz/:10 doExportBz2/:12 doImportBz/:14 doPass/:16 doNextBz/:26 doImp/:43 tab2 隐藏残留）＋**隐藏键 10 处**（:9/:11/:13/:15/:17/:27/:29/:30/:31/:32·**:79 id_no display="none"＋:80 connect＝事实死键** 2026-12-08 亲复核）＋**tab2/3/4 removeChild 下线**（:42/:56/:66）；查询挂 **REQ-tdck_cont-query**（doQueryBz :491·registry IN **:7099-7112**）＋导出保存挂 **REQ-aeff707f26934853b121827252526370**（:667/:752/:876·registry IN **:7117-7130**）；**新侧 grep "REQ-tdck" static/js 零命中＝旧 REQ 族前端零挂·整页通路替换为 /wb/hz/\***（hz.js 顶层独立菜单页「社保报增回盘」index.html:92·深链接 ？tab=hz） |

双副本：`pages/td/c/k/` **47 文件**（cont js/jsp＋弹窗 js 10＋弹窗 jsp 10＋ds 25＝2+10+10+25）vs `lemis/pages/td/c/k/` **全 IDENTICAL**（diff -rq 0 diff·0 missing·2026-12-08 实测）。

## 二、键级（活面 3 键逐字＋死族全景）

### 活面三键（旧侧运行时可达）

| 键 | 旧行为（旧源实文） | 新行为（新源） | 判定 |
|---|---|---|---|
| 查询 jsid_query_bz（JSP :92「查询」） | doQueryBz :460-501：守卫 form_1.validate()（「请校验必录项目!」:497）→con 拼接 :465 `(aaa208='…' or aaa209='…')`＋:469 atc90p＋:473 aaa030＋:477 aaa100＋:481 aac003 like＋:485 aac002＋:487 order by atc900→v_tc90_ab01_tb93Store_grid setCondition **裸串直塞**(:488·非 createCondition)→**REQ-tdck_cont-query**(:491)＝只读 | **/wb/hz/roster**（HzController :349·六险种报增查询）＝**通路替换**（hz.js「报增查询」键·agent B 实锚）；条件/列集等价性→隔离月对拍 | **一致（① P1·通路替换）** |
| 申报结果导入 jsid_import（JSP :125） | doImport :98-121：守卫「请校验必录项!」(:99-102)→弹 tdck_dialog_import（title「申报结果导入」:110-111·dialogData {aae002,aaa030,aaa031,aaa100,aaa101} :116）→弹窗内三段：Import("tc9w_bp") Excel 落暂存(:73/:114)＋**重导物理删**（「该月已存在数据，是否删除后重新导入？」:62→deleteAllRows() 物理 DELETE TC9W_BP :68-70·**铁律 8 改造清单候选·01册 §5 裁一致时形如实记**）＋PRC_社保异动回盘校验（:88-89/:129-130）＋PRC_社保异动回盘提交（:33-34·paraIn [aae002,aaa030,aaa100,aae011]）→onComplete doQueryBz(:118)；模板下载 doExp module "tc9w_bp"「社保异动导入模板」specialExport1(:211-219) | **uploadBp multipart /wb/hz/import-bp**（hz.js :94-138·HzController :849-1049·social/medical/smedical 三路·公积金/省工伤拒收待局方实样 W0#4 :859-861）＋「成功校验」键（procName("校验")＝PRC_社保异动回盘校验·hz.js :17-27 六险种组装器）＋「回盘提交」键（procName("提交")＝PRC_社保异动回盘提交·三险种门+confirm）＝**弹窗三段拆三键·01册 §5 已裁一致（R008）**；重导物理删等价性=01册§5 裁定时形 | **一致（① P2·R008 母锚）** |
| 补缴明细 jsid_bt_bj（JSP :128） | doBj :122-145：守卫「请校验必录项!」→弹 tdck_dialog_bj（title「补缴明细」:134-135·dialogData 同五键）→**弹窗 page_init :10 自动 doCommit＝弹开即写库**（PRC_社保补缴明细 paraIn [aae002,aaa030,aaa100]·bj.js proName :21/paraIn :22〔211批勘误l：:22-23 粒度勘正〕）＋查询 REQ-tdck_dialog_bj_query（tc9w_bp05Store·硬拼串条件 :41） | **「补缴明细」键**（TdckPaymentDetail.kt :137-219/:228 在库·hz.js 补缴明细键·agent B 实锚）＝**弹窗自动写库→键触发＝交互形变语义一致·如实记** | **一致（① P3）** |

### 死族全景（旧侧三层下线·新侧不搬＝注记非缺口·⑥死组申报不占缺口行）

| 旧键（label·JSP 锚） | 死因三层 | 新侧处置 |
|---|---|---|
| 网报导出 jsid_export_bz（:116） | connect 注释死 :8＋隐藏 :9 | 不搬（hz.js 零导出键＝**与旧侧活面吻合·非缺口**·specialExport2 全量导出被 doExportBz2 报表分页路线替换的旧注 :8 实文） |
| 手工导出 jsid_export_bz_2（:117） | connect 注释死 :10＋隐藏 :11 | 不搬（doExportBz2 :535-619 reportId faecfb23… 报表服务器 10 行/页·keys "null" 串缺陷 :599·孤儿函数） |
| 报增成功 btn_all（:115） | connect 注释死 :14＋隐藏 :15（doPass :433-458 孤儿） | **复活键化＝/hz/pass**（HzController :691 doAjax(atc9w0,atc900,"bz")·hz.js「审核通过(勾选)」＝**扩围⑤·死族复活**·11册 表行31 判一致＋本批增量注记） |
| 延续至下月 jsid_next_bz（:119） | connect 注释死 :16＋隐藏 :17（doNextBz :340-371 孤儿·confirm「该操作会将报增信息延续至下月报增，确认继续？」:349） | **复活键化＝/hz/next**（:677 doAjax("","bz")·hz.js「延续至下月」＝**扩围⑤**） |
| 社保报增失败导入 jsid_imoprt_bz（:118） | connect 注释死 :12＋隐藏 :13（doImportBz :671-684＋弹窗 import_bz 149L 全链死·PKG_IMP_FZ CHECK/COMM_TC9W_HZ_IMP :98/:54） | 不搬（弹窗死族） |
| 提交个人编号 btn_imp（:90）／jsid_imoprt_bz_success（:126·**label 文案撞名如实记**） | btn_imp：注释死 :26＋隐藏 :27（doImp :925-938＋弹窗 imp 68L 全链死·PKG_IMP_FZ.PRC_COMMIT_AAC001 :43-48）；jsid_imoprt_bz_success：隐藏 :32（doImportBzSuccess :895-908＋弹窗 import_bz_success 117L 事实死·CHECK/COMMIT_TC9W_HZ_SUCCESS_IMP :33/:95） | proc 面移植在册（TdcImpHzCases SUCCESS 族/COMMIT_AAC001）·前端键不搬（死族）；文案撞名（两「提交个人编号」）＝旧侧自身注记 |
| 社保成功校验 jsid_bz_success（:124） | 隐藏 :31（doImportSuccess :910-923＋弹窗 import_success 61L 事实死·PKG_IMP_FZ.PRC_CHECK_TC9W_HZ_SUCCESS_IMP2 :25-26） | 不搬（注意：hz.js「成功校验」键调 PRC_社保异动回盘校验＝**同名不同物**·旧「社保成功校验」=CHECK_TC9W_HZ_SUCCESS_IMP2 导入校验弹窗——如实甄别注记） |
| 成果确认 jsid_modify（:114） | 隐藏 :29（doModify :146-172·debugger 残留 :147·弹窗 modify 48L 事实死·REQ-b35c2997 :28 单行编辑保存 TC9W） | 复活形变＝「成果确认」/hz/confirm :462（报增成功/报增失败异议·六险种族＝**扩围⑤**·与旧 dialog_import 异议段〔aaa90w='2'→tc90_yy〕同域） |
| 导出【已导出】数据 jsid_exp（:127） | 活 connect :25 但隐藏 :30＋**doExpYdc 守卫恒真缺陷**（aaa030_bz 全文件零赋值 :1-3·:180 守卫永真→弹窗永不开＝双重死） | 不搬（死族·缺陷面注记） |
| 上期社保审核不通过数据 id_no（:91） | **隐藏 :79＋活 connect :80＝事实死**（doQuerySB :85-97→弹 error 弹窗 27L·v_tc9w_hzStore 硬编码 flag='bz' :11·REQ-18eb62c1 :14/:23·page_init 自动双查 :6-7） | 不搬（tc9w_hz PG 0 行〔2026-12-08 psql 实测〕＝域数据面亦空·如实记） |

tab2「社保报减报盘、回盘」（:132·removeChild :42）／tab3「异动结果查询(新增)」（:242·:56）／tab4「异动结果查询(减少)」（:339·:66）整页签下线＝tab2 六函数族（doQueryBj/doExportBj/doExportBj2/doImportBj/doPassBj/doNextBj）＋tab3/4 查询族全不可达（**报减域整面旧侧已下线**·新侧 hz.js 六险种含报减语义键＝扩围⑤另面）。条件域怪值：form_bj aae036_1「至」sqlopera **'<+'**（JSP :176·同 I084 册 P4 之例）。

弹窗族 10 js 全景：error 27L（id_no 死）/import 221L（**活**·P2）/bj 46L（**活**·P3·弹开即写库）/modify 48L（死）/exp 70L（死·hqlTitle 双声明第二个覆盖第一个 :32-34 复制粘贴残留）/imp 68L（死）/import_bz 149L（死）/import_bj 147L（tab2 死）/import_bz_success 117L（死）/import_success 61L（死）。

⑥死缺陷组汇总（申报不占行）：注释死 connect 7＋隐藏键 10＋tab2/3/4 下线 3＋死 ds 4（tc9w_bp03Store×2 零引用＋v_tc9wStore doReset 空转隐患）＋旧侧缺陷面八项（①aaa030_bz 零赋值恒真守卫×3〔:180/:636/:555〕②doClearAa03Bj :303 clear 事件读 row.aaa032 触发即 ReferenceError ③doClearAa03Tab4 :334 清错控件〔tab4 清 tab3 输入框·复制走样〕④doExportBj2 :875 报减保存回调刷新报增网格 ⑤keys=null 拼串产 "null…" :599/:857 ⑥debugger 残留 8 处〔cont:147/:852/:865·imp:42·modify:12/:21·import:153/:181〕⑦exp hqlTitle 双声明覆盖 ⑧form_bj aae036_1 '<+' 怪值）＋**物理删重导**（import 弹窗 :68-70 deleteAllRows 物理 DELETE TC9W_BP＝铁律 8 改造清单候选）。

## 三、通道/REQ 表

| REQ/proc | 旧挂载 | 新库 |
|---|---|---|
| REQ-tdck_cont-query | doQueryBz :491／doQuerySuccess :244／doQuerySuccess2 :268（tab1 活·tab3/4 死·type Q·TC9W/视图族） | **IN registry :7099·前端零挂＝死通路如实记**（grep "REQ-tdck" static/js 零命中·查询面替换为 /wb/hz/roster 专用端点＝通路替换 registry 证据） |
| REQ-aeff707f26934853b121827252526370 | 导出保存 :667/:752/:876（三导出族·全死） | **IN registry :7117·前端零挂＝死通路如实记**（新侧导出不搬·落库标记 ATC9WF 面随死族不搬） |
| REQ-b35c2997…（modify 保存）/REQ-18eb62c1…（error）/REQ-9d0f397b…/REQ-c2f18fb6…（success 族）/REQ-tdck_dialog_import_bz_query/-bj_query | 各死弹窗 | 死通路如实记（registry 在册·前端零挂） |
| REQ-tdck_dialog_import_query／-del/-delete | import 弹窗（活域） | 01册 §5 域（R008 已裁·del/delete＝物理删 REQ 铁律 8 改造清单候选） |
| REQ-tdck_dialog_bj_query | bj 弹窗查询（活域） | P3 已接（补缴明细键·tc9w_bp05 读面通路随键） |
| PKG_保险人员增减.PRC_社保异动回盘校验/提交（proc） | import 弹窗 :88/:33 | **同名直调**（hz.js procName("校验")/("提交")·**PKG_保险人员增减＝铁律 1 INVALID 包→运行时证据双轨**：01册 §5 指导方回源锚 .60 包体 L1632-1647＋新签导入实弹＋hz 页 tip/键实弹〔probe207〕） |
| PKG_保险人员增减.PRC_社保补缴明细（proc） | bj 弹窗 :22（弹开自动写库） | TdckPaymentDetail.kt :137-219/:228（键触发·P3） |
| PKG_IMP_FZ 六 proc（CHECK_TC9W_HZ_IMP/COMM_TC9W_HZ_IMP/CHECK_TC9W_HZ_SUCCESS_IMP/…_IMP2/COMMIT_TC9W_HZ_SUCCESS_IMP/COMMIT_AAC001） | import_bz/import_bj/import_bz_success/import_success/imp 五死弹窗 | **proc 面移植在册**（TdcImpHzCheckComm/TdcImpHzCases·后端收官波次交付·PKG_IMP_FZ＝铁律 1 三 INVALID 包之一·双轨处置随后端回执在册勿本册重开）·**前端弹窗全死族→新侧部分键化〔成功校验/回盘提交等名下 proc 不同·见 §二甄别注记〕部分不搬** |
| tdck_tdckAjax（doAjax action·非 REQ） | doPass/doNextBz/doPassBj/doNextBj（死族孤儿函数） | /hz/pass :691／/hz/next :677（**复活键化＝扩围⑤**·11册 表行31 判一致） |

**同步表口径注记**：TC9W/TC9W_BP/TC9W_HZ 族＝旧库原始同步表（全量同步族·tc9w 34603/tc9w_bp 17243/**tc9w_hz 0**〔2026-12-08 psql 实测〕）——uploadBp 落 TC9W_BP 批次表面＝bp 族写面同案（已移植在库·口径注记）。

## 四、③.9 六类闭合（机械对点：计数行＝表行）

| # | 类 | 件 |
|---|---|---|
| P1 | ① | 查询腿通路替换（doQueryBz REQ-tdck_cont-query→/wb/hz/roster 六险种·REQ 死通路如实记）＝已接面 |
| P2 | ① | 导入回盘链（dialog_import Import+物理删+校验/提交→uploadBp multipart+check/commit·01册 §5 一致·R008 母锚）＝已接面 |
| P3 | ① | 补缴明细（dialog_bj 弹开自动写库 PRC_社保补缴明细→补缴明细键 TdckPaymentDetail＝交互形变语义一致）＝已接面 |
| P4 | ⑤ | **扩围候裁申报**：①六险种化（旧 tab1 仅社保 bz 单域→新 social/medical/smedical/sgongshang/mgongshang/housingfund 六 tab 族＋push/confirm/异议/省医保补差/省工伤/工资表族）②旧死族复活键化（报增成功→/hz/pass·延续至下月→/hz/next·成果确认→/hz/confirm——旧侧三层下线孤儿函数·11册 表行31 判一致＋本批增量＝死族复活注记）·**候指导方裁**（⑤勿径改台账） |
| P5 | ⑥ | 旧死族不搬如实注记（导出族/个人编号族/上期不通过查询/tab2 报减整面/社保成功校验——**非缺口**·hz.js 零导出键恰与旧侧活面吻合＝判定翻转申报）＋⑥死缺陷组大申报（见 §二汇总·不占行） |

计数行：①3＋②0＋③0＋④0＋⑤1＋⑥0＝**4 行**（4=4 ✓·**立档 0 行**＝活面无缺口·⑤候裁不立档·死族不搬系注记·**本册零池新增**——211 单承接预设「导出族缺口→池④」经亲读推翻·如实申报翻转过程）。

## 五、隔离月候选

1. 查询腿行集对拍（v_tc90_ab01_tb93Store 裸串条件 6 项＋order by atc900 vs /wb/hz/roster 六险种条件/列集等价性·六险种逐 tab）。
2. uploadBp→check→commit 三键链与旧弹窗三段行级对拍（TC9W_BP 暂存列族＋ace10a 打标 3/2＋atc9w8='4' 办结锁＋tc90 三段更新＋tc90_yy 异议登记·01册 §5 锚复用）＋重导物理删等价性（铁律 8 改造清单候选·逻辑删替换版双录候选）。
3. /hz/pass·/hz/next 复活键对拍（doAjax tdck_tdckAjax 同 action 语义〔tc90.atc90p/aaa201〕·旧孤儿函数 vs 新活键·11册 表行31 增量注记复核）。
4. PKG_IMP_FZ 六 proc 死族面隔离口径（tc9w_hz 0 行域·前端不搬 proc 在册——补面排期候裁时再议）。

## 六、运行时一证（在册实弹＋probe207 只读探针）

**在册实弹**：01册 §5 回盘校验/提交链指导方回源锚＋新签导入实弹（R008）；hz 页六险种 tip/键实弹（probe207）；PG tc9w 34603/tc9w_bp 17243/tc9w_hz 0 行（2026-12-08 psql）。

probe207_live.json（**verdict=true**·写键全未点）：旧侧 8091 `/pages/td/c/k/tdck_cont.jsp` 浏览器装载（**page_init 无自动查询无自动写键＝safe**·agent A 亲读定谳 :4-83 仅默认值填充+setRequired）——**活键 3 个 label+visible=true 实拍**（jsid_query_bz「查询」/jsid_import「申报结果导入」/jsid_bt_bj「补缴明细」＝活面三键运行时铁证）＋**死族 visible=false 实拍 5 键**（id_no「上期社保审核不通过数据」/jsid_modify「成果确认」/jsid_bz_success「社保成功校验」/jsid_imoprt_bz_success「提交个人编号」/jsid_exp「导出【已导出】数据」）＋grid toolbar 族 5 键（jsid_export_bz「网报导出」/jsid_export_bz_2「手工导出」/btn_all「报增成功」/jsid_next_bz「延续至下月」/jsid_imoprt_bz「社保报增失败导入」）**未入 label 映射＝dojox grid toolbar 隐藏键渲染差异如实记**（死因三层静态锚 :8-:17 注释死+隐藏在册补强）＋条件域 6 label 实拍＋typeof 七函数全 function（doQueryBz/doImport/doBj/doExpYdc/doPass/doNextBz/doQuerySB＝死族孤儿函数体也在的运行时佐证）＋**doQueryBz 只读点击实弹 grid_bz 17 行**＋pageerrors 全程 0 条；新侧 8080 `?tab=hz` 深链接（报增查询只读点击实弹 **203 行**＋六险种 tab 族·写键全不点）＝/wb/hz/roster 通路实弹。产物 work/probe207_live.json＋work/tdck_live.png＋work/new8080_hz_live.png。

## 七、R 核销与归属裁决（「单载 vs 回源」对照）

| R | 单载预设（211 指导单） | 回源实锚（盘点表原文行亲读＋册实文亲读） | 判 |
|---|---|---|---|
| R008 | 挂 I088-tdck | 盘点表 :19 `｜R008｜新签报增(01)｜:150｜一致｜回盘导入｜结合部｜批1｜`→01册 :150 §5 表行＝「回盘导入/校验/提交（旧 tdck 弹窗↔新 hz 页三键）」（:96-106 亲读：Import("tc9w_bp")→PRC_社保异动回盘校验〔AAC002 查 TC90 MAX(ATC900) 打标 ace10a 3/2·.60 包体 L1632-1647 指导方回源锚〕→提交三段参保/停保/异议→tc90_yy）＝**真身 tdck 申报结果导入链吻合＝本册 P2 母锚**（01册归属新签报增域·结合部注记·不改挂） | **亲验保留** ✓ |
| R279 | 挂 I088-tdck | 盘点表 :290 `｜R279｜市医保专项(11)｜:409｜一致(细节属 01 册)｜审核通过/延续下月｜写表金额状态｜批1｜`→11册 :409 表行31＝「审核通过/延续下月｜doPass/doNextBz〔tc90.atc90p/aaa201〕[旧·代码] tdck 页（hz.js:382-389 tip 锚）｜/hz/pass :691 //hz/next :677 同语义｜一致(细节属 01 册)」＝**真身 tdck doPass/doNextBz 吻合**；**本批增量**＝agent 亲读定谳旧侧 doPass（connect 注释死 :14+隐藏 :15）/doNextBz（:16+:17）实为孤儿函数＝新侧活键属「死族复活」·11册判一致的函数级语义对照不翻·入口层差异如实注记→本册 P4 ⑤ | **亲验保留** ✓（+死族复活注记归⑤·候裁随 P4） |

**单载 vs 回源结论**：两行全保留·**零错吸**。R008 归属 01册（新签报增域）不改挂＝结合部行按原载维持·I088 册引作母锚（跨册引用非重挂·与 I107 引 11册 tj0c2 同案）。R279 增量注记不翻 11册判定（函数级语义一致仍成立·入口层死族复活系新证据→⑤候裁面）。

## 八、复测指引与探针产物

- 探针脚本 work/probe207_live.py（8091 tdck＋tdad 双页＋新侧 8080 ?tab=hz＋?tab=audit&sub=tdad）；产物 probe207_live.json＋截图，work/ 归属本批新名无覆写。
- P4 扩围⑤候裁（六险种化＋死族复活）候指导方裁勿径改台账；死族补面（导出族/个人编号族）＝**非缺口不排期**（旧侧已下线·候业务提出时再立项）；PKG_IMP_FZ 六 proc 前端面候裁时随补面批议；铁律 8 物理删重导替换＝01册 §5 域改造清单候选。
