# I009-tdbl 员工变更结算单元调转 — 全键级册（B1 第 22 份）

> 页身份：人才派遣管理›员工管理›员工变更结算单元调转｜旧页 `td/b/l/tdbl_cont.jsp`（cont js 365 行·绑定用户 30 家）
> 判定：**已接（查询腿）×真缺口＝调转操作整面**——查询腿 REQ-3d16cfb2 同号直用＋tc90Store_old 同 store（query.js :38 bl 页签·09册 :33「一致」·候选序错位已修〔152 pin 家族〕）；提交腿后端通路在（REQ-047bd90c M·tdblService.update→网关 archiveForTransfer＋TdbeTdblCases :62-89·写入重放 06 册 8091 实弹『26' 全周期打穿零残留）×**新前端无调转操作面**（穿梭双网格 4 键＋提交到审核键＋TB91 申请信息面板→池④）
> worklist 顺位第 18 位｜单载 n=3：R034/R046/R204（核销见 §七：**R034/R046 摘除候裁＝错吸第十一例**〔回源真身=tdbd〕、R204 保留）

## 一、三证合一

| 证 | 实文 |
|---|---|
| ①旧菜单树/角色清单 | rainbowpq《角色界面清单/员工结算单元调转.md》:1-23 全文（三面板七键全录：调转前〔查询/清空条件/调转>>/全部调转·tc90Store_old 203 列〕/调转后〔<<回退/全部回退·tc90Store_new 203 列〕/申请信息〔审核类型 atb911/审核内容 atb913/审核标志 atb912/备注 aae013＋提交到审核〕；:23 按键→接口＝查询→REQ-3d16cfb2→LemisBusinessMgrPoJo.query[Q]；:9 健康度「◻ 服务层存活, 页面未实测(卷11 判读)·装载复测✗(卷66)·源库同败忠实(A/B 8090): tb91Store」）；写入重放战役《06-tdbl结算单元调转.md》:1/:3/:9 **实弹在册**（2026-11-21 8091·员工4 AAC001=998004/ATC900=70767·**'26' 提交→审核 全周期打穿零残留**）；新仓 03册《03-变更与终止链.md》:66 §4＋:29 表行6；09册 :33 表行12 |
| ②DS rowSetName | 七 store：tc90Store_old/tc90Store_new→`TC90`（09册 :33 锚 tc90Store_old.ds.js:17）＋tb93Store_old/tb93Store_new→`TB93`＋tb90Store→`TB90`＋tb91Store→`TB91`＋userStore→用户表（**tb93Store_new 无 pin 实弹**＝09册 :33 口径在册；tb91Store 源库同败忠实＝装载查询败不影响提交通路，06册 :9 TB91 27152330 实弹落库为证） |
| ③cont.js 实挂 | tdbl_cont.js:98 `REQ-047bd90ca8f54b798ed71d49ba3fab1e`（doConfirm 提交·registry IN：type M·bean tdbl_tdblService·method update）＋:254 `REQ-3d16cfb28ee6419a821b1b43f255eb0a`（查询·registry IN）；新侧 query.js **:38-39** bl 页签（〔205 勘误 h：原标 :36-37 系 lx 发票申请页签行，bl 实锚 :38 起·q REQ-3d16cfb2 在 :39〕）＋InteractionGatewayController.kt :343-348（tdblService.update→archiveForTransfer）＋interactions.json :965/:982 |

双副本：`pages/td/b/l/` 9 文件 vs `lemis/pages/td/b/l/` **全 IDENTICAL**。

## 二、键级（主面 7 键）

| 键 | 旧行为（旧源实文） | 新行为（新源） | 判定 |
|---|---|---|---|
| 查询 btn_query（:20 connect〔205 勘误 h：原标 :5 系 connect 锚漂移——connect 11 条实锚 :5-:21，btn_query 实挂 :20〕） | doQueryTc90ForOld :231-258：con=「atb930='(当前选中结算单元)'」拼串＋**:238-239 注释死条件两行**（atb90r='3' and aae100='1'＋aae00p not in——**候选序错位修正案旧源实文**）＋REQ-3d16cfb2（:254） | query.js :38 bl：**REQ 同号直用**＋store tc90Store_old＋sort aae036 倒序＋A45 组合条件；note「原 TB93 路由系候选序错位已修」 | **一致（① P1·R204 母锚）**；:238-239 死条件＝候选序修正案旧源依据（⑥注记） |
| 清空条件 btn_reset（:21） | doResetTc90ForOld（实名非 doReset）→resetForm :292-317＋tb91Store addRow 预置块（atb911:'26'/atb912:'2'） | A45 清空域（工作台化） | 一致（②通路） |
| 调转>> jsid_toNew（:11〔205 勘误 h：原标 :7 锚漂移〕） | doToNew :160-187：左网格选中行迁右（tb90Store→tc90Store_new addRow＋删源行） | **无对应面** | **缺口（④ P4·池④强件·整面）** |
| 全部调转（:12〔205 勘误 h：原标 :9 锚漂移〕） | doToNewAll :189-216：全量迁移 | 同上 | 缺口（并入 P4） |
| <<回退（:14〔205 勘误 h：原标 :11 锚漂移〕） | doToOld :121-138：右网格回迁 | 同上 | 缺口（并入 P4） |
| 全部回退（:15〔205 勘误 h：原标 :13 锚漂移〕） | doToOldAll :140-157 | 同上 | 缺口（并入 P4） |
| 提交到审核（:17） | doConfirm :64-119：空选拦「请选择目标结算单元！」(:116)/「无可提交数据！」(:112)→confirm「是否确定调转？」(:75)→**atb913 拼串** (:78-84：cnt>1『${aac003}等以上${cnt}名员工于${sysdate}申请从【${atc90x}】调转到【${atb931}】，请审核』/单数版)→**atb900=getRow("userStore",0).atb930+";"+atb930_new 分号串** (:97)→**REQ-047bd90c save** (:98)→「您当前申请的《员工调转结算单元审核》已经提交成功，请等待审核！」(:101)；atb931 取值=V_AB01_TB93 hql（:70·:69 注释死 aab00e 块） | 后端通路在（网关 archiveForTransfer :344-348＋TdbeTdblCases :62-89：atb912='2'＋copyToList TC90_LIST·atb900 分号串透传）×**前端无发起面** | **后端一致（② P3）×前端缺口（并入 P4）**；06册 :9 实弹＝TB91 '26' 27152330（**ATB900='旧;新' 动态锚**）＋TC90_LIST 克隆行（ATB90R='2'/AAE100='0'） |

辅助件（不占键行）：doSelectTb93Old :218-229（tb93Store_old 选中回填 atb930_new）＋isLeader 分支 :25-31（zzz011 QuickSearch 数据域过滤）＋TB91 申请信息面板 4 字段（atb911 审核类型/atb913 审核内容/atb912 审核标志/aae013 备注——随 P4 面缺）＋TB93 双面板（调转前/后单元选择·tb93Store_old 有 pin 实弹/tb93Store_new 无＝09册 :33 口径）。

⑥死缺陷组（静态三证申报，不占 P 行）：①doConfirm :69/:85 注释死 aab00e 块两处；②doQueryTc90ForOld :238-239 注释死条件两行（候选序修正案旧源实文——query.js note 之依据，移植已采纳其修正语义）；③resetForm1 :271 `jsid_form_tb93_old.reset()` **疑复制走样**（按函数语义应 tb93_new）；④resetForm2 :321-333/:342-351 大段注释死块；⑤三 reset 函数重复 tb91Store addRow 预置块（atb911:'26'/atb912:'2'/aae019/aae020/aae036）；⑥**transferApply 同文件异域注记**（TdbeTdblCases.kt :29 atb911="24"·挂点 spec.bean endsWith tdbeService :334-341＝td/b/e 转移申请域——**防域错吸**，与 tdbl '26' archiveForTransfer :66/:343-348 各自独立）。

## 三、通道/REQ 表

| REQ | 旧挂载 | 新库 |
|---|---|---|
| REQ-3d16cfb28ee6419a821b1b43f255eb0a | 主面查询 :254（type Q） | **IN registry·query.js bl 同号直用**（tc90Store_old 同 store＝09册 :33 pin 一致） |
| REQ-047bd90ca8f54b798ed71d49ba3fab1e | doConfirm 提交 :98（type M·tdblService.update） | **IN registry·网关 :343-348→TdbeTdblCases.archiveForTransfer :62-89**（前端发起面缺＝P4） |

服务语义（06册 :18/:25 在册）：tdblService 恒 INSERT+克隆（更新会重复克隆——重放纪律注记）；**参数驱动而非行驱动**＝DC parameters 嵌套线型（律⑬：直发平铺键→map=null→NPE）；响应不回显配号＝DB 按内容标记查（律⑭）。

## 四、③.9 六类闭合（机械对点：计数行＝表行）

| # | 类 | 件 |
|---|---|---|
| P1 | ① | 查询腿 REQ-3d16cfb2 同号直用＋tc90Store_old 同 store＋aae036 倒序（query.js :38·09册 :33「一致」＝R204） |
| P2 | ② | 查询条件域（atc90x 码表＋aac002/aac003＋isLeader zzz011 QuickSearch→A45 组合条件超集吸收候选） |
| P3 | ② | 提交腿后端通路（REQ-047bd90c M→archiveForTransfer :344-348＋TdbeTdblCases :62-89·atb912='2'＋TC90_LIST 克隆＋atb900 分号串透传·06册实弹全周期） |
| P4 | ④ | 调转操作整面（穿梭 4 键 doToNew/doToNewAll/doToOld/doToOldAll＋提交到审核键 doConfirm 前端拼串链〔atb913 拼串/atb900=getRow userStore 分号串/V_AB01_TB93 hql atb931/四文案 verbatim〕＋TB91 申请信息面板 4 字段→**池④强件·整面级**） |

计数行：①1＋②2＋③0＋④1＋⑤0＋⑥0＝**4 行**（4=4 ✓）。

## 五、隔离月候选

1. P4 调转操作面补接实弹（如裁决补面：穿梭 4 键迁移对拍＋doConfirm 拼串文案逐字＋REQ-047bd90c 嵌套线型〔律⑬〕重放＝06册 :9 同款 ATB900='旧;新'/TC90_LIST 克隆行点名 diff）。
2. archiveForTransfer 行级对拍（双跑 TB91 '26'＋TC90_LIST 克隆字段逐列 diff·atb900 分号串格式锚 06册 :9）。
3. 查询腿 A45 条件域与旧 con 拼串行集对拍（含 isLeader zzz011 过滤支）。

## 六、运行时一证（在册实弹＋probe203 只读探针 verdict=true）

**旧侧 8091 实弹在册**（写入重放战役 06册，2026-11-21）：'26' 提交→审核全周期打穿零残留（员工4 AAC001=998004/ATC900=70767）——REQ-047bd90c tdblService.update DC 嵌套参数线型实弹＋TB91 '26' 27152330 落库（**ATB900='旧;新' 分号串动态实证**）＋TC90_LIST 克隆行（ATB90R='2'/AAE100='0'·目标单元字段覆盖）＋零残留清理纪律。健康度双口径调和：装载复测✗(卷66)/源库同败 tb91Store＝**tb91Store 装载查询败**（06册 律⑭ DB 内容标记查代响应回显）≠提交通路败（实弹打穿）。

probe203_live.json（写键全未点）：旧侧 8091 `/pages/td/b/l/tdbl_cont.jsp`——**主面 7 键全 visible 实拍**（btn_query「查询」/btn_reset「清空条件」/jsid_toNew「调转>>」/jsid_toNew_all「全部调转」/jsid_toOld「<<回退」/jsid_toOld_all「全部回退」/btn_confirm「提交到审核」）＋**TB91 面板 4 字段 renderType 实拍**（atb911 审核类型/atb913 审核内容/atb912 审核标志/aae013 备注）＋TB93 双面板（jsid_form_tb93_old 三条件＋查询/清空条件·jsid_form_tb93_new「结算单元」atb931）＋双网格列头从 label 捕获（jsid_grid_old 用工性质/jsid_grid_new **用工方式**列头文案差如实记；.dojoxGrid 选择器空＝卷66 装载环境性同族，tb91Store 源库同败口径在册调和不改判）＋**typeof 八函数全 function**（doQueryTc90ForOld/doResetTc90ForOld/doToNew/doToNewAll/doToOld/doToOldAll/doConfirm/doSelectTb93Old）＋**isLeader 全文实拍**（SYS_ORG_USER_EXT_LEMIS hql getValueByHql flag=='1'＝:25-31 静锚吻合）＋doQueryTc90ForOld 只读点击 pageerrors_after 0（写键穿梭/提交全未点）。新侧 8080 query.js bl 页签 REQ-3d16cfb2 静锚。pageerrors 全程 0 条。

## 七、R 核销与归属裁决（「单载 vs 回源」对照——新规首执）

| R | 单载预设（203 指导单） | 回源实锚（盘点表原文行亲读＋册实文亲读） | 判 |
|---|---|---|---|
| R034 | 挂 I009-tdbl | 盘点表 :45 `｜R034｜变更终止(03)｜:28｜一致｜基本信息变更审核 '25'｜写表金额状态｜批1｜`→03册《03-变更与终止链.md》:28＝「基本信息变更审核 '25'｜tdbd jbbgsh 子页｜doJbbg 9 表广播｜audit.js DLGS['25']｜TdbdStateMachineCases.doJbbg｜一致」＝**真身 tdbd '25'**≠tdbl（tdbl 提交 atb911='26'） | **摘除候裁＝错吸第十一例**（建议补挂 **I007-tdbd**〔其 R 列 22 行 R 族同域〕；与 tdbl 无涉） |
| R046 | 挂 I009-tdbl | 盘点表 :57 `｜R046｜变更终止(03)｜:175｜一致｜doJbbg 九表广播（AC01/TC90/TC90_LIST 3 列＋TC9W/U/E/T/V/93 1 列，tdbdServ…｜分支逻辑｜批2｜`→03册 :175＝「doJbbg 九表广播…tdbdService.java doJbbg…TdbdStateMachineCases.kt:150-182｜一致」＝**真身 tdbd**≠tdbl | **摘除候裁**（同 R034→I007-tdbd） |
| R204 | 挂 I009-tdbl | 盘点表 :215 `｜R204｜查询面全图(09)｜:33｜一致｜变更结算单元调转(bl)｜结合部｜批1｜`→09册《09-查询面全图.md》:33 表行12＝「变更结算单元调转(bl)｜td/b/l/tdbl｜员工变更结算单元调转（员工结算单元调转.md:5）｜tc90Store_old→TC90（tc90Store_old.ds.js:17）｜REQ-3d16cfb2…（tdbl_cont.js:254）｜pin tc90Store_old/TC90（无 pin 实弹=tb93Store_new/TB93）｜一致」＝**真身 tdbl 吻合** | **亲验保留** ✓（＝本册 P1 母锚） |

**错吸连环第十一例全貌申报**：R034/R046 摘除候裁 2 行（真身=tdbd '25'/doJbbg→I007-tdbd）＋R204 保留 1 行——祸因=203 单预设「I009 n=3」就近顺位推测未回源核锚（与第九/第十例同款 worklist 就近归属之祸）；**新规首执有效**：若按单载径挂，R034/R046 将错挂 tdbl 册（tdbd≠tdbl：'25' 基本信息变更审核 vs '26' 结算单元调转申请，两域两键）；建议去向候指导方裁，登记册口径不动。

## 八、复测指引与探针产物

- 探针脚本 work/probe203_live.py（tdbl＋tdcbj 双页＋新侧 yue/query）；产物 probe203_live.json＋截图，work/ 归属本批新名无覆写。
- 写入重放战役 06册实弹（:9/:18/:25/:26 律⑬⑭）＋09册 :33 pin 口径在册锚引用不重跑；P4 补面实弹候选见 §五.1。
