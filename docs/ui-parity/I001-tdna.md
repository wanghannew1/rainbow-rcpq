# I001-tdna 提醒事项管理 — 全键级册（B1 第 24 份）

> 页身份：人才派遣管理→提醒事项→提醒事项管理｜旧页 `td/n/a/tdna_cont.jsp`（cont js 311 行·弹窗 js/jsp 11 对·ds 15）
> 判定：**未接（整页）×后端半接**——过程面已移植（warmSuggestion TdStatCases.kt :692-767·067 波 A7 同构·12册 §2.1「过程面一致（同构＋e2e 在册）」）＋查询腿网关路由在册（REQ-02c91bcc·interactions.json :6693·实弹 TJ016 22 行·**无页面挂**＝12册 发现 2 定谳「旧活页新侧未接」）×消费面前端零键（query.js :324 未接线名单在册）→池④。**判死翻案史在册**：12册 :47 发现 2＋query.js :324 注记「待接非死件·判死翻案见回执 159」＋角色清单健康度「◻ 服务层存活·卷11 曾判死(依据=包 INVALID, 卷34/53 已复活)·装载复测✓(卷64)」（tddae 三档梯度同款）
> worklist 顺位第 20 位｜n=3：R282/R285/R287（核销见 §七：三行回源亲验全保留·单载 vs 回源零错吸）

## 一、三证合一

| 证 | 实文 |
|---|---|
| ①旧菜单树/角色清单 | 《角色界面清单/提醒事项.md》:1-58（菜单 4 项叶 2 页·绑定用户 29 家；tdna 页健康度「◻ 服务层存活·卷11 曾判死(依据=包 INVALID, 卷34/53 已复活)·装载复测✓(卷64)」:9；字段 9 计数/按键「开 始 计 算」:11-12；按键→接口 REQ-02c91bcc＋PRC_WARM_SUGGESTION :15；子页面 9 录 :17-58〔TB90/TB901/tc90tx/tc90tx_dy/tc90tx_xy/TC90/TB93/TC8F/TC9Q〕）；二期《06-参数与提醒.md》:22「TJ016 计算快照｜19 行 / 18 用户，数值非零（**活功能**）｜`PKG_RCPQ_TJ.PRC_WARM_SUGGESTION`（body:1548）写；`GetRemindServlet` 读（**双死**，见 §9）」＋:128-145 §9（「『开始计算』重算 9 项计数＋8 个只读钻取弹窗」全键实测·开始计算 ✅/8 钻取 ✅/7 死入口 ⛔）＋:150 GetRemindServlet 双死（web.xml:388-395 注册全前端零引用＋TJ016 无 MSG 列 DB 18 列实读）＋二期《00-总览.md》:13 组6（TOP「tdna 达龄三弹窗 leader 括号 bug（20 个 leader 必错）·TJ016 秒数主键撞键」）；12册 :47/:102-120 §2.1 |
| ②DS rowSetName | tj016Store.ds.js:17→`TJ016`（计算快照·每用户 9 计数·12册 §2.1 证②）；弹窗 store 族 tb90Store 族/tb93Store/tc8fStore/tc8tStore/tc9qStore/v_tc90Store 族/v_ab01_tb90Store 族/v_ab01_tb96Store（td/n/a 目录 15 ds） |
| ③cont.js 实挂 | tdna_cont.js:307 `REQ-02c91bccee684125a20e2b4370dc17a6`（registry IN interactions.json:6693·type Q·LemisBusinessMgrPoJo.query·stores [tj016Store]）＋:290-292 `PKG_RCPQ_TJ.PRC_WARM_SUGGESTION` [getUserInfo()["aae011"]+'']（doTj proc 直调）；新侧 **零页面**（query.js :324 未接线名单「tdna 提醒管理⚠待接非死件(查询腿路由在册 REQ-02c91bcc 可即挂, 实弹 22 行；判死翻案见回执 159)」·12册 :47「网关路由在册…无页面挂」） |

双副本：`pages/td/n/a/` 42 文件（cont js/jsp＋11 弹窗 js/jsp 对＋15 ds）vs `lemis/pages/td/n/a/` **全 IDENTICAL**（cmp 逐文件 0 diff·0 missing）。

## 二、键级（主面 1 键＋8 钻取弹窗＋9 计数回填面）

| 键 | 旧行为（旧源实文） | 新行为（新源） | 判定 |
|---|---|---|---|
| 开始计算 id_tj（:5 connect→doTj·JSP label「开 始 计 算」＋custom label「（计算需要时间，请您耐心等待）」） | doTj :288-304：**`PKG_RCPQ_TJ.PRC_WARM_SUGGESTION` [getUserInfo()["aae011"]+'']** (:290-292·源注释「费用测算预警」)→成功即 doQuery (:300)。语义＝按经办人重算 9 项计数快照（DELETE 本人行→INSERT 9 计数·TJ016） | **新侧前端零键**×后端 warmSuggestion 已移植（TdStatCases.kt :692-767/:1414） | **缺口（④ P3·整页面）** |
| 8 钻取弹窗（:6-7/:11-16 活 connect·页首 JSP label atj016a「当月协议到期」/atj016b「下月协议到期」/「当月合同到期」/「欠费清单」/「当月达龄」/「三个月内达龄」/「半年内达龄」） | viewAtj016a :29-44 TB90 flag='9'（dialog TB90·REQ-tdna_dialog_TB90-tb90Store-Q）；viewAtj016b :45-60 TB901 flag='9'；viewAtj0161 :109-124 TC90 flag='1'「当月合同到期」；viewAtj016c :125-140 flag='2'「下月合同到期」；viewAtj0162 :141-156 flag='3'「当月达龄」；viewAtj016d :157-172 flag='4'「三个月内达龄」；viewAtj016f :173-188 flag='5'「半年内达龄」；viewAtj0164 :189-204 TB93 flag='1'「欠费账期查看」＝8 函数→4 弹窗文件（TB90/TB901/TC90/TB93） | 新侧无（整页面缺·并入 P3） | **缺口（并入 P3）** |
| 9 计数回填面 | doQuery :305-311：tj016Store setInteraction **REQ-02c91bcc** (:307)＋id_form bind 回填表单——**无 setCondition**＝回填不按用户过滤（06卷 §9.4·12册 发现 2/发现 6「计数/弹窗口径错位与回填不按用户过滤」:181 #6〔207 勘误 i：原标 :175 行锚漂〕） | 新侧无页面（**缺陷面未随迁＝有意差异如实注记**·12册 :264 判语「旧回填不按用户过滤的缺陷面未随迁＝如实注记」） | **缺口（并入 P3·缺陷面不搬）** |

⑥死缺陷组（申报不占 P 行）：①**7 注释死 connect**（:8-10 退休族 atj0160→viewAtj0160 tc90tx/:9 atj0169→viewAtj0169 tc90tx_dy/:10 atj016e→viewAtj016e tc90tx_xy＋:17-20 开票族 atj0165→viewAtj0165 TC8F flag='6'〔207 勘误 i：inner 三处行号勘正——atj0166 实 **:18**/atj0167 实 **:19**/atj0168 实 **:20**·原标 :16/:17/:18 系写册讹·:16 实为 atj0164 活挂 viewAtj0164〕:18 atj0166→TC8F flag='7'/:19 atj0167→TC9Q flag='8'/:20 atj0168→TB93 flag='9'——函数体在 :61-108/:205-268＝06卷 :194 §12.5「弹窗文件尚在，仅前端连接被摘」〔207 勘误 i：原标 :190 行锚漂〕）；②viewAtc0164 :271-286「折子号余额不足3个月查看」**孤儿函数**（无 connect）；③GetRemindServlet 双死（web.xml:388-395 注册·全前端零引用·TJ016 无 MSG 列＝06卷 :150）；④5 不可达弹窗文件随包部署（06卷 :185 #10〔207 勘误 i：原标 :175 #10 行锚漂〕·含 applicationContext-tdna_dialog._tc90jsp.xml 命名残缺两 xml）；⑤**旧侧自身缺陷面三项申报**：leader 括号 bug（06卷 :177 #2·§9.2 实文 :147〔207 勘误 i：原标 :176 行锚漂〕·flag3/4/5 con 尾多右括号 :35/41/47 与 doQuery :78/84/90·非 leader 分支括号平衡已程序化验证·20 个 leader 达龄钻取必错）＋回填不按用户过滤（§9.4）＋TJ016 秒级主键撞键（§9.1·并发计算即失败报错文案「请将错误信息发给维护工程师」）——三者移植不搬注记（**撞号面 golden 原样保留**于 TdStatCases.kt :694 注释＋warmErr :758-764 ORA-00001 文案逐字；leader bug/不过滤两项为有意差异·重写要点 §12.5「提醒引擎重做」候选与业务确认后立批）。

## 三、通道/REQ 表

| REQ | 旧挂载 | 新库 |
|---|---|---|
| REQ-02c91bccee684125a20e2b4370dc17a6 | doQuery :307（type Q·tj016Store） | **IN registry :6693·网关路由在册·无页面挂**（实弹 TJ016 22 行·12册 §2.1＝发现 2；06卷 时点 19 行/18 用户→22 行＝同步带入增量·发现 9 无碍） |
| REQ-tdna_dialog_TB90-tb90Store-Q 等弹窗 REQ 族 | 八弹窗 setInteraction | 全 0 命中新侧（整页面缺＝P3 组成件） |

proc 面：`PKG_RCPQ_TJ.PRC_WARM_SUGGESTION`（doTj :290·旧源 PKG_RCPQ_TJ body **L1548-1733**）——**已移植** warmSuggestion（TdStatCases.kt :692-767·:706 `DELETE FROM tj016 WHERE aae011=?`/:751 INSERT 10 列·067 波 A7 同构·:694 TJ016.ID=HH24MISS 同秒撞号→-1 golden 原样·warmErr :758-764 ORA-00001 文案逐字·procName :1414·12册 :1422-1431 区段 TdStatWarmProc；过程面=①已接面不占 P 行）。

## 四、③.9 六类闭合（机械对点：计数行＝表行）

| # | 类 | 件 |
|---|---|---|
| P1 | ① | 过程面 warmSuggestion 同构移植（DELETE 本人行→INSERT 9 计数＋撞号 golden 原样·067 波 A7·12册 §2.1「过程面一致（同构＋e2e 在册）」＝R285 母锚） |
| P2 | ② | 查询腿网关路由在册（REQ-02c91bcc·interactions.json :6693·实弹 22 行·**无页面挂**＝12册 :47/:264「一致(通路)＋发现 2」＝R282/R287） |
| P3 | ④ | tdna 整页面（开始计算键 doTj＋9 计数回填面＋8 钻取弹窗窗位〔TB90/TB901/TC90 flag 1-5/TB93〕消费面全缺·query.js :324 未接线名单在册→**池④强件·整页面级**） |

计数行：①1＋②1＋③0＋④1＋⑤0＋⑥0＝**3 行**（3=3 ✓）。

## 五、隔离月候选

1. PRC_WARM_SUGGESTION 行级对拍（同经办人双跑 TJ016 9 计数逐列 diff·撞号并发态 golden 报错对拍〔warmErr ORA-00001 文案逐字〕）。
2. 整页面补接候选（如裁决补面：开始计算键＋8 钻取弹窗窗位行集对拍·TB90/TB901 flag='9'/TC90 flag 1-5/TB93 flag='1' 五 store 族）。
3. 缺陷面有意差异双录（leader 括号 bug 修复版/回填按用户过滤版——重写要点 §12.5 提醒引擎重做候选·与业务确认后立批）。

## 六、运行时一证（在册实弹＋probe204 只读探针）

**在册实弹**（12册 §2.1·[新·实测]）：PG tj016=22 行（06卷 时点 19 行/18 用户——同步带入增量·发现 9 无碍）；查询腿网关路由实弹 22 行。健康度「装载复测✓(卷64)」＝旧页装载实测在册；「⚙ 服务层存活·卷11 曾判死(包 INVALID)·卷34/53 已复活」＝判死翻案史三段在册。

probe204_live.json（写键全未点·**verdict=true**）：**tdna 页探针纪律特例如实记**——tdna_cont.js :21 page_init 尾**自动执行 doTj()＝PRC_WARM_SUGGESTION 写键自动触发面**，浏览器装载即触发写动作；探针采 **HTTP 无 JS 取回**（request.get JSP 200＋dojo 标记在·执行层零触发）＋tdna_cont.js 文本取回（200·7608 字节·PRC_WARM_SUGGESTION/REQ-02c91bcc/退休族+开票族死函数名全命中＝静锚运行时佐证）；运行时一证以 12册 §2.1 实弹（TJ016 22 行）＋健康度「装载复测✓(卷64)」在册补强。新侧 8080 同次探针：nb 页签 note verbatim 实拍「旧『提醒事项管理』tdna 经 12册考据+回执 159 裁判系旧侧活功能(判死翻案), 新前端暂未接」＝本册判定新侧口径运行时实拍。pageerrors 全程 0 条。

## 七、R 核销与归属裁决（「单载 vs 回源」对照——新规第二执）

| R | 单载预设（205 指导单） | 回源实锚（盘点表原文行亲读＋册实文亲读） | 判 |
|---|---|---|---|
| R282 | 挂 I001-tdna | 盘点表 :293 `｜R282｜统计报表(12)｜:47｜一致(通路)＋发现 2（无页面）｜2 │ （同页查询腿）｜结合部｜批1｜`→12册 :47＝「tdna 页面回填｜tj016Store｜tdna_cont.js:307（REQ-02c91bcc…）＋XML :15｜网关路由在册（interactions.json:6693），实弹 TJ016 22 行（§2.1）；无页面挂｜一致(通路)＋发现 2（无页面）」＝**真身 tdna 吻合** | **亲验保留** ✓（＝本册 P2 母锚） |
| R285 | 挂 I001-tdna | 盘点表 :296 `｜R285｜统计报表(12)｜:258｜一致(通路替换；envelope 同形)｜统计过程调用通路｜结合部｜批1｜`→12册 :258＝「统计过程调用通路｜lemis.util.getProcedure→ProcedureService（tdna_cont.js:293 等 4 页）｜POST /proc/{pkg.proc}→ProcHandler（TdStatCases.kt:1356-1456）｜一致(通路替换；envelope 同形)」＝真身吻合（本册 P1 通路母锚·跨页通路行） | **亲验保留** ✓（＝本册 P1） |
| R287 | 挂 I001-tdna | 盘点表 :298 `｜R287｜统计报表(12)｜:264｜一致(通路)＋发现 2（无页面；旧回填不按用户过滤的缺陷面未随迁＝如实注记）｜tdna 查询腿｜结合部｜批1｜`→12册 :264＝「tdna 查询腿｜tj016Store REQ-02c91bcc 回填（tdna_cont.js:305-311；不按用户过滤＝06卷 问题 4）｜网关路由在册（interactions.json:6693）实弹 22 行；**无页面挂**｜一致(通路)＋发现 2（无页面；旧回填不按用户过滤的缺陷面未随迁＝如实注记）」＝真身吻合 | **亲验保留** ✓（＝本册 P2/P3） |

**单载 vs 回源结论**：三行全一致·**零摘除零补挂**（新规第二执·本批 worklist 顺位与回源真身吻合）。

## 八、复测指引与探针产物

- 探针脚本 work/probe204_live.py（tdna＋tdnb 双页＋新侧 8080 query）；产物 probe204_live.json＋截图，work/ 归属本批新名无覆写。
- 12册 §2.1 实弹段（:102-120）＋06卷 §9/§11＋判死翻案史（回执 159/12册 :47/query.js :324）在册锚引用不重跑；P3 补面与提醒引擎重做候选见 §五.2/§五.3。
