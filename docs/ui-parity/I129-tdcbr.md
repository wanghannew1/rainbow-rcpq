> 【327 批整理注记 2026-12-10】本文所引历史脚本（scripts/ 下 e2e_bc*/probe_ddcp*/probe_write*/w*_smoke·norm*/census*/norm281*/uat_* 族）与历史批盘档（work/ddcp257~ddcp321 系·含 _auto）已于 327 整理批挪入 `work/backup_tidy_20261210/`（原相对路径镜像保留·全程零删除·映射表 `work/ddcp327/327_move_plan.tsv`）；六绿脚本、scripts/db|replay、work/ddcp305|ddcp323 及种子迁移数据族留原位未动。按原路径经映射可溯。

# I129-tdcbr 实际纳税回盘（B1 第 38 份·221 批·回盘族三联甲）

> 项定位：旧 td/c/br/tdcbr_cont.jsp＋tdcbr_dialog.jsp（菜单登记「实际纳税回盘」·员工异动/补退费管理域）｜新工作台「税务回盘 / 报盘」br 页签（tax.js :25-28 `key:"br", id:"tc31_bp", label:"实际纳税回盘"`·index.html :98 tax 一级页签）。
> 判定：**已接（导入通路全同号直用·R167 判词「一致(BC-08)」内容锚亲读）**——①弹窗导入腿 `Import("tc31_bp")`（旧 tdcbr_dialog.js :52）＝新 br `id:"tc31_bp"`（tax.js :25）同号直用·模板落 TC31_BP（si_pg.txt :62 ENTITY_NAME=…T.TC31_BP·DESCRIPTION=实际纳税回盘 verbatim）；②弹窗批次双 store REQ `REQ-c61ca51d1d014e6d97b27583220ce54e`（旧 tdcbr_dialog.js :114-143 双 grid setInteraction）＝registry :8968 同码同 type=Q；③主查询 REQ `REQ-7ab7e47aba714d8a8f5465c34f64bfeb`（旧 tdcbr_cont.js :18 tc31Store_1 实挂）＝registry :8980 同码；④proc 两件同名直调 `PRC_实际纳税回盘校验/提交`（旧 dialog :64/:28 proName verbatim）＝TdcTaxHuipanCases.kt :531/:540 ProcHandler 注册名逐字吻合（PKG_税务接口＝BC-08 八过程清单实际纳税 L1338-1577 段·铁律 1 双轨：user_source 卷在案＋e2e_bc08 运行时 14/14）。×真缺口＝旧 cont 主查询面整面未迁（②P4）＋checkIsHave 批次守卫活门未随迁（②P3）＋批次明细面列收窄（④P3）＝立档 3。×⑥死组＝doExp 模板下载错挂 module="tc30_bp04"（旧缺陷面如实记不搬）＋:86 注释死 Import("tc9w_bp01") 泛模板块申报不占行。〔299 批回执 300：②P4/②P3 已实施摘池＝2 行（主查询面整面＋checkIsHave gate）〕
> ③.9 计数：①1②2④1⑤1＝**5 行**（⑥死组申报不占行·立档 3）。

## ① 项定位（三证）

- 旧：td/c/br/ 4 件＝tdcbr_cont.jsp（97 行）＋tdcbr_cont.js（63 行）＋tdcbr_dialog.jsp/js（弹窗 152 行）＋tc31Store/tc31Store_1 两 ds。菜单登记：02-派遣费用管理.md 员工异动/补退费域·R167 母锚＝08-导入通道链.md :65 表行22 verbatim（`| 22 | tc31_bp | TC31_BP | 37 | 1 | tax.js 实际纳税回盘 | (同上) | PKG_税务接口.PRC_实际纳税回盘校验/提交 | 一致(BC-08) |`）。
- 新：tax.js :25-28 br 页签 verbatim（`{key:"br", id:"tc31_bp", label:"实际纳税回盘", sheet:"实际纳税回盘", pkg:PKG_TAX, check:"PRC_实际纳税回盘校验", commit:"PRC_实际纳税回盘提交", page:"td/c/br 实际纳税(07 §7)", note:"Excel→TC31_BP; 门=补退税≠0 或减除费用=60000 才落 TC31; 门不过行静默不落库但标'1'"}`）＋00b :124（已接·R166→**R167 勘正候裁**）＋00-总表 :183（判定列本批键级精化）。
- 双副本：td/c/br/ 全目录 `diff -rq` **IDENTICAL 0 diff**（221 批实测）。

## ② 旧系统全链（按键级·三层存活性核查）

### 宿主页 2 键（全活·写键不点·无页签·probe212 实拍）

| 键 id | label | 通道 | 三层判定 | file:line |
|---|---|---|---|---|
| jsid_query | 查询 | dojo.connect→doQuery→tc31Store_1.setCondition(createCondition(form_1))＋setInteraction("REQ-7ab7e47a…")→query | ①活 :17 ②可见（probe212 keys 实拍）③过（XML type=Q→LemisBusinessMgrPoJo.query·registry :8980） | jsp:70；js:16-18 |
| jsid_import | 实际纳税回盘导入（**写键·弹窗口·probe212 不点**） | openDialog→tdcbr_dialog.jsp | ①活 ②可见（probe212 实拍）③弹窗内 doImport/doCommit 全写面 | jsp:71 带 |

三条件 label（probe212 COND_JS 实拍）：`aae002=税款所属期／aaa031=险金户头名称／aac002=身份证号码`；**aae002 预置当前月 202612**（probe212 截图铁证·tddag ksny 同族）＋aaa031 红框必录＋`form_1.validate()` 必录门（probe212 点查询弹「请校验必录项目！」实拍·foot 本页共0条）＋QS 户头 doSelectAa03Bz/doClearAa03Bz 双 connect（probe212 typeof 双 function）。主网格 9 列（probe212 截图 verbatim）：身份证号码/姓名/累计减除费用/累计应纳税所得额/累计应补(退)税额-税务/累计应补(退)税额-工资/补缴及退税款个人所得税/结算年月/经办日期。

### 弹窗层（tdcbr_dialog.js·写面全不点）

doCommit :27 **checkIsHave 活门**（`select count(*) from TC31_BP where ace10a='3' and ace100=`＋ace100_·verbatm 亲读）→:28 `PRC_实际纳税回盘提交` paraIn=[ace100_]；doImport :52 `Import("tc31_bp")`→:64 `PRC_实际纳税回盘校验`；doQuery :114-143 双 grid 四支（tc31_bpStore/tc31_bpStore_1·ace10a '3'/'2'/'1'/'0,2' 状态域）→REQ-c61ca51d；**doExp :144-150 模板下载 `module="tc30_bp04"`＋filename「实际纳税模板导出」＝旧侧自身错挂缺陷面**（实际纳税页下载挂新个税模块·如实记不搬）。弹窗网格 9 列：aac002/aac003/atc311/atc312/atc31z_1/atc31z_2/atc93bg/aae001/aae036。

## ③ 新侧全链（tax.js br 键级）

br 页签（:25-28）→upload 一键流 :82-102（`/import/sys/tc31_bp` 引擎模板上传＋自动校验 `PRC_实际纳税回盘校验` :110 body `{ace100, aae011}`）→commit :122-145（ElMessageBox 防呆＋`PRC_实际纳税回盘提交`）；批次面 :187〔222 验收微漂 (c) 裁定实锚 :186·我方 grep -n 复钉 :187=api.wb 行恰合·:185=门控 if·:186=try——**224 验收④申辩采认·指导方撤回自纠（:185 门控/:186 try/:187 api.wb 三行亲钉与我方一致·本锚 :187 维持）**〕 `api.wb(t.grid+"?aaa030=&aae002=")` **户头门控 lazy-load**（st.head=null :52→落页 rows=0＝形制如实记·probe212 实拍 rows=0）；**无 gate 字段**（对比 :26-27 bk `gate:["3"]`）＝②P3 缺口本体；批次明细 4 列（aac003/aac002/ace10a tag/ace10b 原因）。:120-121 注释「仅 tdcbk 有·ap/br/i 旧弹窗无此门」**与旧实文矛盾**（br :27 活门 verbatim 亲读）＝表述漂移发现。

## ④⑤ proc 腿亲读＋BC-08 判词内容锚亲读

- 六 proc 注册名逐字吻合（TdcTaxHuipanCases.kt）：薪金 :495/:504·新个税 :513/:522·**实际纳税 :531/:540**·员工族另册；xinjin 系属 tdcaq 册。
- **BC-08 内容锚（回执 052 verbatim 亲读）**：BC-08＝20261130-052 回执的复算裁决——19/19＝附件 rowdump 19 行全列同判（豁免列＝序列配号 atc900/aac001/baz001/baz002/atc300/atc310/atc320＋SYSDATE aae036·aac006 不豁免）；八过程移植面清单（源＝PACKAGE_BODY_PKG_税务接口.sql·薪金 L795-1056/新个税 L1058-1337/**实际纳税 L1338-1577**/员工 L3-224）；指导方亲跑 e2e_bc08_tax_huipan.py 14/14。本册判词「一致(BC-08)」前置满足＝实际纳税段在清单＋新侧实文（TdcTaxHuipanCases 注册+tax.js br 通道）含其面。
- e2e 直插注：scripts/e2e_bc08_tax_huipan.py :174 `INSERT INTO tc30_bp04 (…)`（新个税夹具）——**tc31_bp 夹具直插段同族**（e2e 走表直插绕引擎模板面→19/19 绿＝proc 校验/提交面·模板/引擎面另层）。

## ⑥ R 行核销＋错位一族申报（照 R122 先例候裁勿硬核）

- **本册真核销＝R167**（盘点表 :178 verbatim `| R167 | 导入通道(08) | :65 | 一致(BC-08) | tc31_bp | 写表金额状态 | 批1 |`）——锚 :65＝08册 行22 tc31_bp（sed 亲读·上表 ①）；判词内容锚亲读满足（⑤段）。
- **worklist 轮转错位一族申报**（221 单任务书 rns 预设["R166"]经回源证伪·四行盘点表各自自洽＝错位在 worklist 配对不在盘点表）：worklist 位35 I129 rns ["R166"] 应 **R167**·位36 I124 rns ["R164"] 应 **R165**（R164 真主＝08册 行19 tc9w_bp04 市医保回盘 tdcay 域＝I092 rns 缺件）·位37 I123 rns ["R165"] 应 **R166**——三行轮转+I092 漏 R164 一并候裁勘正（worklist 为 work/ 口径·00b :121/:122/:124 三行 R 列同轮转标注式勘正候裁）。

## ⑦ 真缺口立档（③.9）

| ③.9 | 池 | 内容 | 锚 |
|---|---|---|---|
| ②P4→**已实施候验**（299 批） | 查询面池 | **旧 cont 主查询面整面未迁**（TC31 主表网格 9 列＋三条件＋必录门「请校验必录项目！」＋aae002 年月预置 202612＋QS 户头双 connect）vs 新 br 页签仅批次面（户头门控 4 列）＝主查询域全缺（I093 P4 同形态） | probe212 截图铁证 |
| ②P3→**已实施候验**（299 批） | 查询面池 | **checkIsHave 批次守卫活门未随迁**（旧 doCommit :27 `TC31_BP ace10a='3'` count 门→门不过弹「无可提交数据」族；新 upload/commit 无 gate·bk `gate:["3"]` tax.js :26-27＝实现形制先例在册）＋tax.js :120-121 注释漂移 | br dialog :27 verbatim |
| ④P3 | 界面件池（弱） | **批次明细面列收窄**（弹窗双 grid 9 列 aac002/aac003/atc311/atc312/atc31z_1/atc31z_2/atc93bg/aae001/aae036 vs 新批次面 4 列 aac003/aac002/ace10a/ace10b＝回显域缩） | dialog jsp 列族 |
| ⑤1 | —（不立档） | 弹窗三键（导入→校验→提交）→tab 一键流（上传并校验＋校验＋提交）形制＋导出族（旧 grid export/specialExport1）→新无 | 如实记 |

## ⑧ ⑥死组申报（不占行）

doExp :144-150 module="tc30_bp04" 错挂（旧缺陷面如实记不搬·新侧「下载模板」键挂 tc31_bp 模块正确＝修复面）；tdcbr_dialog.js :86 注释死 `Import("tc9w_bp01")` 泛模板块（三页同款·PKG_保险人员增减.PRC_医保异动回盘校验 注释死域）。

## ⑨ probe212 运行时一证（只读·写键全不点）

verdict=true：旧 br 主面装载（2 键 label verbatim＋3 条件＋aae002 预置 202612＋9 列表头＋必录门弹「请校验必录项目！」实拍＋foot 本页共0条记录·无自动查询 safe）；写键 jsid_import/弹窗 doImport/doCommit 全不点；pageerrors 0。新 8080 `?tab=tax&sub=br`：10 页签 strip＋「下载模板/选择 Excel 上传并校验/校验/提交」键族可视＋批次面 rows=0（户头门控形制）·pageerrors 0。证据＝work/probe212_live.json＋work/tdcbr_live.png＋work/new8080_tax_br_live.png。

## ⑩ 错配专条＋三层存活性

bp 族互锁 grep 通过：br 卷 `tc9w\|tc30_bp`（排 bp04）命中仅 :86 注释死块＋tdcbr_dialog.jsp :32 codelist `lemis_codelist_atc9wc`（**codelist 名含 tc9w 子串＝字典件非 store/模块·判明合法非互吸**）；交叉 grep tdcbr↔aq/ap、tdcaq|tdcap↔br 零命中；`azaa\|azab\|tdaa\|tdhm\|tddag` 三目录零命中。双副本 IDENTICAL（①段）。三层：宿主 2 键全活＋弹窗 connect 8 条零注释死（除 :86 泛模板）＋REQ 双同号 registry 在册。
