# I002-tdnb 月结算情况 — 全键级册（B1 第 23 份）

> 页身份：人才派遣管理→提醒事项→月结算情况｜旧页 `td/n/b/tdnb_cont.jsp`（cont js 156 行·弹窗 js/jsp 5 对·ds 7）
> 判定：**已接（查询腿）×真缺口＝nb 消费面整面（统计写键＋钻取弹窗族）**——查询腿 REQ-353af682 同号直用＋tj0z3Store 同 store（query.js :56-57 nb 页签·09册 :42「一致（页名重组→§4）」·12册 :49「nb 页签实接」·实弹 TJ0Z3 57 行）；统计写键（btn_query「统计」→PRC_结算汇总表）与 9 字段点击钻取（6 函数 5 弹窗文件）新侧全缺＝12册 发现 3「统计写键＋钻取键有意差异」→池④
> worklist 顺位第 19 位｜n=3：R209/R283/R286（核销见 §七：三行回源亲验全保留·单载 vs 回源零错吸）

## 一、三证合一

| 证 | 实文 |
|---|---|
| ①旧菜单树/角色清单 | 二期《06-参数与提醒.md》:23「tdnb 月结算情况｜TJ0Z3 汇总 / TJ0Z4 明细｜TJ0Z3 至 202611（现用）；TJ0Z4 29430 行｜`PKG_统计报表.PRC_结算汇总表`（body:1325）写」＋:152-175 §10（「『统计』重算月汇总＋7 个只读钻取」·全键实测表 2 键＋9 钻取全 ✅·过程体逐行「本页非纯只读——统计键会重建当月 TJ0Z3/TJ0Z4」〔207 勘误 i：实锚 **:167**·原标 :175 系 06卷 行锚漂·06卷 勘正版 05a5608 同标〕·钻取总闸怪状〔207 勘误 i：实锚 **:169**·原标 :174 同族漂〕）＋二期《00-总览.md》:13 组6 登记＋《角色界面清单/提醒事项.md》:60-91（月结算情况页·健康度「⚙ 引擎实测: PRC_结算汇总表(卷41)」:64·业务年月/按键「统计｜重置」:66-67·9 只读字段 :68·统计→REQ-353af682 :71·子页面 5 录 :73-91）；12册 :49/:122-142 §2.2 |
| ②DS rowSetName | tj0z3Store.ds.js:17＋tj0z3Store_1.ds.js:17→`TJ0Z3`；tj0z4Store.ds.js:17→`TJ0Z4`（tj0f1 未结算弹窗明细用）；钻取弹窗 store tb96Store/tb97Store/v_tb9aStore/v_ab01_tb90_tb93Store（td/n/b 目录 7 ds·12册 §2.2 证②同录） |
| ③cont.js 实挂 | tdnb_cont.js:47 `REQ-353af68215864109a067b80c718d8225`（registry IN interactions.json:6511·type Q·LemisBusinessMgrPoJo.query·stores [tj0z3Store, tj0z3Store_1]）＋:30 `PKG_统计报表.PRC_结算汇总表`（doTj proc 直调）；新侧 query.js **:56-57** nb 页签同号直用（sort aae002·页名重组「月结算汇总」·note「实接 REQ=月结算汇总统计(旧 tdnb=月结算情况)…本页签查询腿只读」） |

双副本：`pages/td/n/b/` 19 文件（cont js/jsp＋5 弹窗 js/jsp 对＋7 ds）vs `lemis/pages/td/n/b/` **全 IDENTICAL**（cmp 逐文件 0 diff·0 missing）。

## 二、键级（主面 2 键＋9 钻取字段）

| 键 | 旧行为（旧源实文） | 新行为（新源） | 判定 |
|---|---|---|---|
| 统计 btn_query（:4 connect→doTj·JSP label「统计」） | doTj :24-43：validate「请校验必录项！」(:25)→**`PKG_统计报表.PRC_结算汇总表` [aae002+'']** (:30-33·源注释「费用测算预警」)→成功即 doQuery (:40)。语义＝按月重建 TJ0Z3/TJ0Z4（06卷 :167「非纯只读」纠正线索〔207 勘误 i：原标 :175 行锚漂〕；二期 00-总览 :13 TOP「月结算"统计"键实写 TJ0Z3/TJ0Z4 非纯只读」） | **新侧无统计键**（nb 页签查询腿只读·query.js :56 note 逐字）×后端 jshzb 已移植（TdStatCases.kt :1214-1277/:1448） | **缺口（④ P3·强件·后端过程在＝半接）** |
| 重置 btn_reset（:5→doReset） | doReset :18-22：form 复位＋aae002 回当月（:1 预置当月） | A45 清空域候选（工作台化） | 一致（② P2·A45 候选） |
| 9 钻取字段 id_view1-9（:7-15 九 connect·**view4/5 双挂 view4、view6/7 双挂 view6、view8/9 双挂 view8**·JSP :76-134 renderType atj001 族 readonly meta） | view1 :52-67→tb93 弹窗「结算单元列表」（V_AB01_TB90_TB93 **全量无条件**·dialog tb93.js:5 REQ-bfc06df2）；view2 :68-86→tb96 flag='0'「已结算单位列表」（aae002 当月·REQ-a6a3755a）；view3 :87-103→tj0f1（TJ0Z4 `atj001='未结算单位'`·tj0z4Store REQ-cca32cfa）；view4/5 :104-120→tb97「到账列表」（`dstatus='1'` and aae136 当月·REQ-9b8ae8ec）；view6/7 :121-137→tb9a「清欠列表」（V_TB9A aae002 当月·REQ-fd5c7a17）；view8/9 :138-156→tb96 flag='1'＋atb96z='1'「费用清单列表」（欠费）＝6 函数 5 弹窗文件 7 弹窗位（12册 §2.2 证③口径） | **新侧 9 字段只读回填零钻取**（nb 页签无弹窗面） | **缺口（并入 P3 整面）** |

辅助件（不占键行）：doQuery :45-51（createCondition(form_1) :46＋REQ-353af682 :47＋form_2 bind 回填）；**钻取总闸怪状**（view2~9 守卫全 `if(!id_view1.getValue())` js:53/69/88/105/122/139＝06卷 :169〔207 勘误 i：原六数 :69/88/107/120/135/142 系 06卷 陈旧行号继承——实锚六数 :53/69/88/105/122/139·view1/2/3/4/6/8 六函数各一守卫·全挂 id_view1 实质不变·06卷 勘正版 05a5608 同标〕——应结算数为空则全部钻取失效而自身字段 0 仍可点开空列表·旧侧自身缺陷面）。

条件域 1 件：aae002「业务年月」（:1 预置当月）。

⑥死缺陷组（申报不占 P 行）：①九 connect **全活无注释死**（view5/7/9 系同函数复挂＝结构注记非死件）；②钻取总闸怪状＝旧侧自身缺陷面（移植不搬如实注记）；③「统计」键实写 TJ0Z3/TJ0Z4 非纯只读语义（二期 00-总览 :13 TOP 登记·jshzb 移植已按重建式同构保留＝12册 §2.2「写腿＝双表按月重灌」）。

## 三、通道/REQ 表

| REQ | 旧挂载 | 新库 |
|---|---|---|
| REQ-353af68215864109a067b80c718d8225 | 主面查询 :47（type Q·tj0z3Store 族） | **IN registry :6511·query.js nb 同号直用**（tj0z3Store 同 store＝09册 :42 pin 一致·实弹 57 行 12册 §2.2） |
| REQ-bfc06df2 / REQ-a6a3755a / REQ-cca32cfa / REQ-9b8ae8ec / REQ-fd5c7a17 | 五弹窗 setInteraction（tb93 dialog:5/tb96 dialog:12/tj0f1 dialog:7〔tj0z4Store〕/tb97 dialog:7/tb9a dialog:7） | 全 0 命中新侧（钻取缺面＝P3 组成件） |

proc 面：`PKG_统计报表.PRC_结算汇总表`（doTj :30·旧源 PACKAGE_BODY_PKG_统计报表.sql **L1325-1411**：:1356 DELETE TJ0Z4/:1372 INSERT TJ0Z4 5 列/:1398 DELETE TJ0Z3/:1399 INSERT TJ0Z3 10 列——12册 §2.2 亲验锚）——**已移植** jshzb（TdStatCases.kt :1214-1277·:1228 DELETE tj0z4/:1251 INSERT tj0z4 5 列/:1271 DELETE tj0z3/:1273 INSERT tj0z3 10 列·与旧包体四锚逐段对应·067 波 A11 怪癖同构·procName :1448；过程面=①已接面不占 P 行）。

## 四、③.9 六类闭合（机械对点：计数行＝表行）

| # | 类 | 件 |
|---|---|---|
| P1 | ① | 查询腿 REQ-353af682 同号直用＋tj0z3Store 同 store（query.js :56-57 nb·09册 :42「一致（页名重组→§4）」＝R209/R283/R286 三 R 母锚） |
| P2 | ② | 查询条件域 aae002（业务年月预置当月）→A45 条件件批候选 |
| P3 | ④ | nb 消费面整面（统计写键 btn_query「统计」→PRC_结算汇总表·后端 jshzb 在＝前端零键＋钻取弹窗族 9 字段 6 函数 5 弹窗文件 7 弹窗位全缺·12册 发现 3→**池④强件·整面级**） |

计数行：①1＋②1＋③0＋④1＋⑤0＋⑥0＝**3 行**（3=3 ✓）。

## 五、隔离月候选

1. jshzb 行级对拍（同月双跑 TJ0Z3/TJ0Z4 逐行 diff·未结算 MINUS 边界行点名·067 A11 同构复证）。
2. nb 页签读面与旧 doQuery 行集对拍（9 字段回填值域·createCondition 等价性）。
3. 钻取弹窗 5 REQ 行集对拍（如裁决补面：tb93 全量/tb96 flag 双态/tb97 dstatus/tb9a/TJ0Z4 五行集·钻取总闸怪状不搬注记复核）。

## 六、运行时一证（在册实弹＋probe204 只读探针）

**在册实弹**（12册 §2.2·[新·实测]）：PG tj0z3=57 行/tj0z4=29430 行（与 06卷:23 时点 TJ0Z4 29430 行同值）·nb 查询腿实弹 57 行（§1.2）。健康度「⚙ 引擎实测: PRC_结算汇总表(卷41)」＝过程面引擎级实测在册。

probe204_live.json（写键全未点·**verdict=true**）：旧侧 8091 `/pages/td/n/b/tdnb_cont.jsp` 浏览器装载（无自动写键）——主面 2 键 label 实拍命中（btn_query「统计」/btn_reset「重置」）＋**条件/结果 renderType 10 项全读**（aae002 业务年月＋atj001 应结算单位数/atj001_1/atj001_2/atj002/atj002_1/atj003/atj003_1/atj004/atj004_1＝9 钻取字段 readonly meta 族）＋**typeof 六函数全 function**（doTj/doReset/doQuery/view1/view2/view8＝九 connect 六函数结构佐证）＋doQuery 只读点击 pageerrors_after 0（统计写键 doTj **未点**）；aae002 预置读值 null＋tj0z3 九字段读值 null＝dijit 值域非 el.value 直读（探针口径如实记·回填实弹以新侧 20 行＋12册 57 行在册补强）。新侧 8080：**「查询与事项」分组（LI.el-menu-item）→「月结算汇总」页签（DIV.el-tabs__item）两级直达点击成功**——页签 note verbatim 实拍命中（「实接 REQ=月结算汇总统计(旧 tdnb=月结算情况)…本页签查询腿只读」）＋**网格实弹 20 行**（TJ0Z3 57 行分页首页·REQ-353af682 通路实弹）。pageerrors 全程 0 条。

## 七、R 核销与归属裁决（「单载 vs 回源」对照——新规第二执）

| R | 单载预设（205 指导单） | 回源实锚（盘点表原文行亲读＋册实文亲读） | 判 |
|---|---|---|---|
| R209 | 挂 I002-tdnb | 盘点表 :220 `｜R209｜查询面全图(09)｜:42｜一致（页名重组→§4）｜月结算汇总(nb)｜结合部｜批1｜`→09册《09-查询面全图.md》:42 表行21＝「月结算汇总(nb)｜td/n/b/tdnb｜月结算情况（06-参数与提醒.md:23/:152）｜tj0z3Store→TJ0Z3（tj0z3Store.ds.js:17）｜REQ-353af682…（tdnb_cont.js:47）｜tj0z3Store/TJ0Z3｜一致（页名重组→§4）」＝**真身 tdnb 吻合** | **亲验保留** ✓（＝本册 P1 母锚） |
| R283 | 挂 I002-tdnb | 盘点表 :294 `｜R283｜统计报表(12)｜:49｜一致(通路替换；页名重组 09 册 §4)｜4 │ （同页查询腿）｜结合部｜批1｜`→12册 :49＝「tdnb 结果列表｜tj0z3Store｜tdnb_cont.js:47（REQ-353af682…）＋XML :10｜**nb 页签实接**（query.js:56-57），实弹 TJ0Z3 57 行（§2.2）｜一致(通路替换；页名重组 09 册 §4)」＝真身吻合 | **亲验保留** ✓（＝本册 P1） |
| R286 | 挂 I002-tdnb | 盘点表 :297 `｜R286｜统计报表(12)｜:261｜一致(通路替换)｜tdnb 查询腿｜结合部｜批1｜`→12册 :261＝「tdnb 查询腿｜tj0z3Store REQ-353af682（tdnb_cont.js:47）回填 9 字段｜nb 页签同码同 store（query.js:56-57）；实弹 57 行｜一致(通路替换)」＝真身吻合 | **亲验保留** ✓（＝本册 P1） |

**单载 vs 回源结论**：三行全一致·**零摘除零补挂**（新规第二执·与 I009 十一例对比＝本批 worklist 顺位与回源真身吻合，就近归属无祸）。

## 八、复测指引与探针产物

- 探针脚本 work/probe204_live.py（tdnb＋tdna 双页＋新侧 8080 query nb 页签）；产物 probe204_live.json＋截图，work/ 归属本批新名无覆写。
- 12册 §2.2 实弹段（:122-142）＋09册 :42＋06卷 §10 在册锚引用不重跑；P3 补面实弹候选见 §五.3。
