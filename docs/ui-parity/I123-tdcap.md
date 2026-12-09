# I123-tdcap 新个税回盘（B1 第 40 份·221 批·回盘族三联丙）

> 项定位：旧 td/c/ap/tdcap_cont.jsp＋tdcap_dialog_import.jsp（cont＋import＋dialog_import＋tc30Store_grid/query＋tc30_bp04Store/_1＋userStore 12 文件）｜新工作台 tax 页签 ap（tax.js :20-24 `key:"ap", id:"tc30_bp04", label:"新个税回盘", sheet:"新个税回盘"`）。
> 判定：**已接（导入通路全同号直用·R166 真锚判词「一致(BC-08)」内容锚亲读）**——①弹窗导入腿 `Import("tc30_bp04")`（旧 dialog :50 verbatim）＝新 ap `id:"tc30_bp04"`（tax.js :22）同号直用·模板落 TC30_BP04（si_pg.txt :60 ENTITY=…T.TC30_BP04·DESCRIPTION=新个税回盘 verbatim）；②主查询 REQ `REQ-tdcap_cont-query`（旧 cont.js :18 tc30Store_grid 实挂·可读名）＝registry :9416 同码；③弹窗批次 REQ `REQ-tdcap_dialog_import_query`（旧 dialog :113/:119/:127/:133 四支 tc30_bp04Store/_1）＝registry :9428 同码；④proc 两件同名直调 `PRC_新个税回盘校验/提交`（旧 dialog :25-26 proName verbatim）＝TdcTaxHuipanCases.kt :513/:522 注册名逐字吻合（BC-08 八过程清单新个税 L1058-1337 段·e2e_bc08 :174 `INSERT INTO tc30_bp04` 夹具·指导方亲跑 14/14）；⑤doExp :141 `module="tc30_bp04"` 正确挂本域（对照 tdcbr doExp 错挂＝I129 册 ⑥死组）＝模板下载面同号。×真缺口＝旧 cont 主查询面整面未迁（②P4）＋checkIsHave TC30_BP04 批次守卫活门未随迁（②P3）＋批次明细列收窄（④P3）＝立档 3。×⑥死组＝:81 注释死 Import("tc9w_bp01")＋debugger 残迹申报不占行。〔299 批回执 300：②P4/②P3 已实施摘池＝2 行〕
> ③.9 计数：①1②2④1⑤1＝**5 行**（⑥死组申报不占行·立档 3）。

## ① 项定位（三证）

- 旧：td/c/ap/ 12 文件（cont.jsp/js＋dialog_import.jsp/js＋tc30Store_grid/query＋tc30_bp04Store/_1 四 ds＋userStore）。菜单登记：02-派遣费用管理.md 员工异动/补退费域·R166 母锚＝08-导入通道链.md :64 表行21 verbatim（`| 21 | tc30_bp04 | TC30_BP04 | 37 | 1 | tax.js 新个税回盘 | (同上) | PKG_税务接口.PRC_新个税回盘校验/提交 | 一致(BC-08) |`）。
- 新：tax.js :20-24 ap 页签 verbatim（`note:"Excel→TC30_BP04; 仅 MAX(ATC900) 匹配; 提交落 TC30 九列(累计收入额/减除/专项/应纳税所得额系)"`）＋00b :122（已接·R165→**R166 勘正候裁**）＋00-总表 :177。
- 双副本：td/c/ap/ `diff -rq` **IDENTICAL 0 diff**。

## ② 旧系统全链（probe212 实拍·写键全不点）

宿主 2 键：jsid_query「查询」＋jsid_import「新个税回盘导入」（jsp :70/:71 带·probe212 keys 实拍）；三条件 `aae001=结算年月／aaa031=险金户头名称／aac002=身份证号码`＋**aae001 预置 202612**（probe210 族同款）＋必录门「请校验必录项目！」＋QS 户头双 connect（probe212 typeof page_init/doQuery/doSelectAa03Bz/doClearAa03Bz 全 function·doReset undefined＝无重置键三页同形）。主网格列族同 aq 形制（TC30 主表 30 列域）。弹窗：doCommit :25 **checkIsHave 活门**（`select count(*) from TC30_BP04 where ace10a='3' and ace100=` verbatim）→:26 PRC_新个税回盘提交；doImport :50 `Import("tc30_bp04")`；doQuery :112-135 四支 ace10a 状态域；doExp :141 `module="tc30_bp04"`＋「新个税模板导出」正确。

## ③ 新侧全链（tax.js ap 键级）

ap 页签（:20-24）→upload 一键流（`/import/sys/tc30_bp04`＋自动校验）→commit（ElMessageBox＋PRC_新个税回盘提交）；**无 gate 字段**（bk 形制先例 tax.js :26-27）＝②P3 本体；批次面 :187 户头门控 lazy-load（rows=0 形制如实记·222 验收微漂 (c) 同 I129 册申辩维持）；批次明细 4 列。:120-121 注释漂移同 I129 册（「ap…旧弹窗无此门」与 :25 活门 verbatim 矛盾）。

## ④⑤ proc 腿亲读＋BC-08 判词内容锚亲读

- 注册名逐字吻合（TdcTaxHuipanCases.kt :513/:522）；校验 proc＝仅 MAX(ATC900) 匹配（tax.js :23 note＋Kotlin 实文同源·对照 xinjinCheck 双层匹配＝两域形制差如实记）；提交落 TC30 九列（累计收入额/减除/专项/应纳税所得额系）。
- **BC-08 内容锚亲读满足**：八过程清单新个税段 L1058-1337（回执 052 verbatim）＋19/19 豁免列口径（同族复算标准·本域夹具 e2e_bc08 :174 `INSERT INTO tc30_bp04 (id,ace100,aae002,aaa030,aaa031,aac002,aac003,…)` 直插）＋e2e 14/14。判词「一致(BC-08)」前置＝BC-08 裁决含新个税段＋新侧实文（:513/:522 注册＋tax.js ap 通道）含其面。

## ⑥ R 行核销＋错位一族申报（照 R122 先例候裁勿硬核）

- **本册真核销＝R166**（盘点表 :177 verbatim `| R166 | 导入通道(08) | :64 | 一致(BC-08) | tc30_bp04 | 写表金额状态 | 批1 |`）——锚 :64＝08册 行21 tc30_bp04＝本域（新个税回盘校验/提交＋tax.js ap）。任务书预设 rns ["R165"] 经回源证伪（R165＝:63 行20 tc30_bp＝tdcaq 域）。
- worklist 轮转全貌（位35/36/37 三行 rns 轮转＋I092 缺 R164＋00b 三行 R 列同轮转）→I129 册 ⑥段统一申报候裁。

## ⑦ 真缺口立档（③.9）

| ③.9 | 池 | 内容 | 锚 |
|---|---|---|---|
| ②P4→**已实施候验**（299 批） | 查询面池 | **旧 cont 主查询面整面未迁**（TC30 主表网格＋三条件＋必录门＋aae001 预置＋QS 户头）vs 新 ap 仅批次面（I093 P4 同形态） | probe212 截图 |
| ②P3→**已实施候验**（299 批） | 查询面池 | **checkIsHave TC30_BP04 批次守卫活门未随迁**（旧 doCommit :25 count 门 vs 新无 gate·bk `gate:["3"]` 形制先例）＋tax.js :120-121 注释漂移 | ap dialog :25 verbatim |
| ④P3 | 界面件池（弱） | **批次明细面列收窄**（弹窗双 grid 列族 vs 新 4 列 aac003/aac002/ace10a/ace10b） | dialog jsp |
| ⑤1 | —（不立档） | 弹窗三键→一键流形制＋导出族→新无（「下载模板」键同号 tc30_bp04 正确＝修复面对照） | — |

## ⑧ ⑥死组申报（不占行）

tdcap_dialog_import.js :81 注释死 `Import("tc9w_bp01")` 泛模板块（三页同款）；debugger 残迹域（dialog js 族·如实记）。

## ⑨ probe212 运行时一证（只读·写键全不点）

verdict=true：旧 ap 主面（2 键＋3 条件＋预置 202612＋必录门实拍＋foot 本页共0条·无自动查询 safe·funcs 全 function）；写键全不点；pageerrors 0。新 8080 `?tab=tax&sub=ap`：10 页签＋键族可视＋批次面 rows=0·pageerrors 0。证据＝work/probe212_live.json＋work/tdcap_live.png＋work/new8080_tax_ap_live.png。

## ⑩ 错配专条＋三层存活性

ap 卷 grep `bp04\|tc9w` 逐条判明：全部命中系 tc30_bp04Store 本域（2 ds＋Import :50＋四支 :112-135＋doExp :141）＋:81 注释死 tc9w_bp01；交叉 grep tdcbr/tdcaq 零命中；`azaa\|azab\|tdaa\|tdhm\|tddag` 零命中。三层：宿主 2 键全活＋弹窗 connect 全活（除 ：81 泛模板）＋REQ 双可读名 registry 在册。
