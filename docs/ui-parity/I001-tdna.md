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
| P3 | ④旧有新无→**已实施候验（333 批摘池·回执 334）** | tdna 整页面（开始计算键 doTj＋9 计数回填面＋8 钻取弹窗窗位〔TB90/TB901/TC90 flag 1-5/TB93〕·池④强件·整页面级·史注保留勿删史）＝**query.js na 页签整面落地**（开始计算写键 naTj＝旧 doTj :288-304 同构：页无录入件无校验门＝旧同形→api.proc PKG_RCPQ_TJ.PRC_WARM_SUGGESTION prm_aae011 具名通路形变〔旧 paraIn 位置参 [aae011+''] :291→新具名键·申报〕→成功即 naQuery＝REQ-02c91bcc 回填 :300 同构·进页自动执行＝旧 page_init :21 doTj() 自执行照搬＋页签激活重算＝旧每次页面加载同语义；8 计数钻取＝NA_STATS 8 项×NA_DLGS 动态列 el-dialog 承载形变〔旧 4 弹窗文件 8 弹窗位→新单弹窗动态 cols·各自空值门 if(!id_atj016X.getValue()) 静默拦照搬＝'0' 串真值可弹空窗同态〕＋钻取查询＝/wb/tdna-drill kind 参数化服务端组装〔WorkbenchController :1149-1206·窗式 faithful：tb90=M1〔旧 TB90.js:31〕/tb901=M2 inline join a.bae011〔旧 TB901.js:31·v_ab01_tb90_1 PG 缺＝律⑬〕/tc901=M1·tc902=M4〔旧 TC90.js:21/:27〕/tc903=今·tc904=+3月同日·tc905=+6月同日〔旧 TC90.js:33-47〕/tb93=atb96z='1'〔旧 TB93.js:31-35〕·AA99 阈值 aaa993 女/aaa994 男服务端读同式＝达龄 OR 嵌套不可平铺 __fx 通路形变申报〕＋R287 过滤面新侧恒 aae011=本经办人＝tj016Store 元数据增补 aae011 列〔旧导出 17 列残缺·物理表 18 列对齐·333 批申报·run2 实锚无此列＝参数静默丢弃全表前 10 行假回填〕＋leader 括号 bug 不搬＝有意差异〔旧 TC90.js flag3/4/5 con 尾多右括号 :35/:41/:47/:78/:84/:90·旧侧自身缺陷面·新侧服务端构条件括号平衡〕·probe333 18/18＋ui333 16/16 双层实弹·详见 §⑨） |

计数行：①1＋②1＋③0＋④1＋⑤0＋⑥0＝**3 行**（3=3 ✓）。

## 五、隔离月候选

1. PRC_WARM_SUGGESTION 行级对拍（同经办人双跑 TJ016 9 计数逐列 diff·撞号并发态 golden 报错对拍〔warmErr ORA-00001 文案逐字〕）。——**333 批部分 tick：PG 侧行级对拍已兑现（probe333 W1 夹具人 900000931 重算 tj016 行 8 计数逐值==同数据复算 [1,2,1,2,1,2,3,1]·W2 负支「经办人信息不正确」appCode=-1 零写面）＝回执 334；Oracle 侧同经办人双跑 diff＝8091 真点域候用户拍板（331 批 I002 §五.1 同口径）·撞号并发态未复跑如实记（golden 原样在 TdStatCases.kt :694 注释＋warmErr :760-765 文案逐字）**。
2. 整页面补接候选（如裁决补面：开始计算键＋8 钻取弹窗窗位行集对拍·TB90/TB901 flag='9'/TC90 flag 1-5/TB93 flag='1' 五 store 族）。——**✓ 333 批 tick：query.js na 页签整面落地（开始计算写键 naTj＋8 钻取弹窗窗位行集对拍＝probe333 Q1-Q9 九钻取腿夹具行集逐断〔TB90 flag'9'/TB901 flag'9'+2 月窗/TC90 flag 1-5/TB93 atb96z='1' 五 store 族语义全经 /wb/tdna-drill 同式〕＋ui333 U3 八窗位真点击 endpoint parity＝回执 334）**。
3. 缺陷面有意差异双录（leader 括号 bug 修复版/回填按用户过滤版——重写要点 §12.5 提醒引擎重做候选·与业务确认后立批）。——**✓ 333 批 tick（部分）：回填按用户过滤版兑现（naQuery 裸 aae011 等值参＋tj016Store 元数据增补 aae011 列＝R287 判词「缺陷面未随迁」兑现·probe333 Q0 单行实锚）＋leader 括号 bug 修复面兑现（服务端构条件括号平衡·probe333 Q6 tc904 女 D 夹具活证）；提醒引擎重做候选仍候业务确认（本批为补面非重做·回执 334）**。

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

## ⑨ 实施备案（333 批·池④波 12·2026-12-10）

**定谳**：P3 tdna 提醒事项管理整页面＝333 批实施摘池入已实施候验（本批真实施·非勘正）。落地面＝query.js na 页签整面：开始计算写键 naTj（wb-dsf-tip 东软对应位置标注·锚 tdna_cont.js:288-303）＋8 统计只读字段（NA_STATS·旧 jsp :65/:71/:89/:95/:101/:117/:123/:129 页面标签 verbatim·atj0163「折子号余额不足3个月」无 connect 无页面字段＝孤儿列立档⑥①）＋八字段点击钻取（NA_DLGS 动态列 el-dialog 承载形变·旧 4 弹窗文件 8 弹窗位·title verbatim cont js :35/:51/:115/:131/:147/:163/:179/:195）＋进页自动算两入口（query.js :1327 深链接＋:1335 页签激活·＝旧 page_init :21 doTj() 自执行同语义）。统计写键＝api.proc PKG_RCPQ_TJ.PRC_WARM_SUGGESTION（后端 warmSuggestion TdStatCases.kt :697-758 本体不改·prm_aae011 具名通路形变申报·TdStatWarmProc procName :1414）；钻取＝/wb/tdna-drill kind 参数化服务端组装（WorkbenchController.kt :1149-1206·读面零写零留痕＝ui333 S9 audit 窗自证）＝查询腿通路形变申报（律⑬：TC90 达龄三基 AA99 服务端读＋OR 嵌套不可平铺 __fx＋v_ab01_tb90_1 PG 缺〔禁 DDL〕inline join a.bae011 :1164-1171 同形）。旧源考据实锚＝备份库 all_source CCRCPQ.PKG_RCPQ_TJ body :1548-1733 只读 dump（work/ddcp333/333_old_warm_src.log·DbSrc211 同款通路）。probe333 18/18 run4＋ui333 16/16 run4 双层实弹（回执 334 附 payload 定串＝同数据复算验收适用）。

**申报形（对照表·旧行为+旧源出处｜新行为+新源出处｜判定）**：
| # | 旧行为（旧源实文） | 新行为（新源） | 判定 |
|---|---|---|---|
| ① | doTj 无校验门（tdna_cont.js :288-304·页无录入件无 validate） | naTj 同构无门（query.js :703-709） | **一致（页无录入件＝旧同形）** |
| ② | proc 调用 paraIn=[getUserInfo()["aae011"]+''] 位置参（:291 getProcedure） | api.proc 具名 prm_aae011（TdStatWarmProc :1417 具名在·probe333 W1 body 实锚） | **通路形变申报（proc 网关既有形·入参语义等值）** |
| ③ | 统计成功即 doQuery 回填（:300） | naQuery 同构（query.js :707→:711-717·ui333 U0 进页 auto 回填 GET CAP＋probe333 Q0） | **一致（:300 同构）** |
| ④ | 回填不按用户过滤＝doQuery 无 setCondition（:305-311 tj016Store 全量回填首行·12册 :264/:266 判语「缺陷面未随迁＝如实注记」） | 新侧恒 aae011=本经办人（naQuery 裸 aae011 等值参→QueryExecutor :131 白名单绑参＋tj016Store 元数据增补 aae011 列〔净发现②〕） | **有意差异（缺陷面不搬如实申报·probe333 Q0 单行实锚＝R287 兑现）** |
| ⑤ | 4 弹窗 js/jsp 文件 8 弹窗位（viewAtj016a :29-44→TB90 flag'9'·viewAtj016b :45-60→TB901 flag'9'·viewAtj0161 :109-124/016c :125-140/0162 :141-156/016d :157-172/016f :173-188→TC90 flag 1-5·viewAtj0164 :189-204→TB93 flag'1'·各函数空值门 if(!id_atj016X.getValue()) return） | 单 el-dialog 动态列承载（NA_DLGS 8 窗位·naOpenDlg 空值门照担 query.js :719-726·'0' 串真值可弹空窗同态〔jiaq 八计数无零值＝'0' 真值面 N/A 如实申报〕） | **承载形变（行集同参·NB_DLGS/331 同构形）** |
| ⑥ | 弹窗行集客户端 con 拼串（TB90.js:31-33 当月末+1/TB901.js:31-33 下月末+1/TC90.js:21-29 flag1=M1·flag2=M4/TC90.js:33-47 达龄三基=今·+3月同日·+6月同日/TB93.js:31-35 atb96z='1'·isLeader() 双支 aaz011 有无） | /wb/tdna-drill 服务端 SQL 同式（WorkbenchController :1149-1206：tb90=firstOf(1)/tb901=firstOf(2) inline join/tc901=firstOf(1)·tc902=firstOf(4)/达龄三基 now·+3 月·+6 月同日 :1187-1191/tb93=atb96z='1' :1201-1203·isleader 双支 :1152-1153·AA99 aaa993 女/aaa994 男 :1186） | **一致（窗式逐 kind faithful·六窗基日全等值·probe333 Q1-Q9 夹具行集逐断）** |
| ⑦ | leader 括号 bug＝TC90.js flag3/4/5 leader 支 con 尾多右括号（:35/:41/:47 与第二块 :78/:84/:90＝20 个 leader 达龄钻取必错·旧侧自身缺陷面·立档⑥⑤） | 不搬＝服务端构条件括号平衡（:1192-1195 单式无双支拼串） | **有意差异（缺陷面不搬如实申报·probe333 Q6 tc904 女 D 夹具活证修复面）** |
| ⑧ | 进页自动 doTj＝page_init 尾 doTj() 自执行（:21）＋每次页面加载重算 | 深链接/页签激活两入口 auto naTj（query.js :1327/:1335·每次激活重算＝旧每次加载同语义） | **一致（:21 自执行照搬）** |

**净发现**：①atj016b 计数窗 vs tb901 钻取窗不一致＝**旧侧自身即不一致如实维持**（旧计数 ATJ016B 窗=TRUNC(LAST_DAY(ADD_MONTHS(SYSDATE,3))+1)=M4〔PKG_RCPQ_TJ body :1596-1599/:1602-1605〕vs 旧钻取 TB901.js:31=TRUNC(LAST_DAY(ADD_MONTHS(SYSDATE,1))+1)=M2——两侧各自 faithful 移植（新 atj016b=m4 TdStatCases.kt :726/:742·新 tb901=firstOf(2) :1165-1166）→不一致保留＝非本批缺陷立档申报）；②tj016Store 元数据残缺＝xa-metadata.json 旧导出 17 列·物理 tj016 18 列（+aae011 varchar(20) 尾列）→QueryExecutor validCols 白名单静默丢参＝过滤 no-op→全表前 10 行假回填（probe333 run2 Q0 实锚）→**首例靶向增补** aae011 列（jdbcType 12·8f6945b 以来 untouched 文件首次增补·333 批申报候裁＝R287 过滤面修复前置）；③**f3/f6 计数基日 067 波移植偏差（源级定谳·候裁挂账）**＝旧 ATJ016D=TRUNC(ADD_MONTHS(SYSDATE,3)) **同日**（body :1670-1673/:1681-1684）·ATJ016F=TRUNC(ADD_MONTHS(SYSDATE,6)) **同日**（:1695-1698/:1706-1709）〔旧弹窗 TC90.js :39-41/:45-47 同式＝旧侧计数==钻取一致〕vs 新 f3/f6=plusMonths(3/6).atDay(1) **首日**（TdStatCases.kt :746-747）＝基日前移≤30 天→边界带人员计数偏少（jiaq 真域 live 实证 atj016f=53 首日 vs tc905=55 同日·2026-12-10 实拍）；其余六腿基日全忠实（a=M1 :725≡body :1584·b=M4 :726≡:1596·1=M1 :743≡:1614·c=M4 :744≡:1629·2=今 :745≡:1647-1659）——**后端 TdStatCases.kt 本体不改恒行→勘正候选候裁**（候选＝atj016d/atj016f 两腿基日改同日 align 旧 :1670/:1695·影响面=tj016 两列＋钻取 parity 恢复）〔**335 批定谳追记＝候裁已裁行·T1 勘正兑现**：f3/f6 改 `LocalDate.now().plusMonths(3/6)` 同日（TdStatCases.kt :746-747·atDay(1) 摘除）＝align 旧 TRUNC(ADD_MONTHS) 同日形；勘正回归 probe333 18/18 ALL PASS（work/ddcp335/335_probe333_regression.log）＋count==drill 双腿全绿（atj016f==tc905 同窗 parity 恢复）·回执 336〕；④aa99 阈值序课＝SELECT aaa993||'|'||aaa994 实测 '49|59'＝aaa993=女在前/aaa994=男在后（12册 :254 同判互恰）·probe333 run3 赋值写反→女腿落榜假 FAIL·手动复算女≥49 腿=2 恰合夹具设计定谳＝纯探针赋值错非数据错非实现错（run3 课如实申报）。

**同步面口径**：warmSuggestion 写面＝tj016 单表 DELETE+INSERT 按人重建——**tj016 不在 /sync/tables 同步面**（probe333 SX 2026-12-10 实拍·七表全 false＝夹具 9e7 行与 tj016 jiaq 真人行均无 TB99 式回写风险·写值恒留）；旧库段行改写面＝空（Oracle 侧零写）。

**本批自产物**：probe333 测试夹具行（sys_org_user_unit 900000931＋ab01 900000901＋tb90×2 900000911/912〔bae011=900000932 诱饵钉视图语义〕＋tb93 900000951＋tb96 900000941＋tc90×5 900000921-925·9e7 显式键域零序列消耗·S0 带定界重入自清＋S9 终清＋SWEEP 九域全零盘档·用毕即清）＋净区月三闸首波（332 裁③ tdna 适配形＝写面无月参→域键 aae011 值级硬断言：probe 段==夹具人 900000931/ui 段=='jiaq' 字面否则 ABORT·probe W1 前置＋ui U0/U1 双腿三闸）＋ui 段零夹具纯真域形制（319 课先例形·写面=tj016 jiaq 行 upsert 同行·六表 T0==T1 守恒）＋audit 行留痕不清场（probe +2/ui +2 如实累计·drill GET 读端点零留痕自证）＋六绿同窗谱系（work/ddcp333/333_seq_lineage.log 十二序列包住四 gate〔smoke 46/0·e2eB 24/24·e2eI 113/113·coverage 全 PASS〕·只进不退 PASS 零负·probe/ui 段 seq 自录互恰 probe audit+2/ui audit+2 余十一全零）＋考据副产物 333_old_warm_src.log（备份库 all_source 只读 dump）＝work/ddcp333 盘档。**T3 @submit.prevent 全仓同族排查**＝17 文件 95 处修复随批申报不计池（单 333 T3 项·t3_risk_list.json 28542 字节＋t3_submit_prevent_sweep.log 23796 字节＋t3_fix_apply.log 在册·residual=0）。**新形制第二波**＝probe/ui 落 scripts/ddcp333/＋盘档落 work/ddcp333/（329 批分类规范·自产物逐件注类随回执）。

**指导方抽检**：＿＿＿（验收时填）
