# I124-tdcaq 累计附加扣除回盘（B1 第 39 份·221 批·回盘族三联乙·本单重点专项）

> 项定位：旧 td/c/aq/tdcaq_cont.jsp＋tdcaq_dialog_import.jsp（13 文件·六 ds：tc30Store_grid/tc30Store_query/tc30_bpStore/tc30_bpStore_1/tc30_bp04Store/tc30_bp04Store_1＋userStore）｜新工作台 tax 页签 aq（tax.js :16-19 `key:"aq", id:"tc30_bp", label:"累计附加扣除回盘", sheet:"薪金所得回盘"`）。
> 判定：**已接（proc 腿＝BC-08 复算 19/19 面亲读满足·R165 真锚）×真缺口＝模板模块错挂强候选（②P3·本册核心发现）**——①proc 两件同名直调 `PRC_薪金所得回盘校验/提交`（旧 dialog :28 proName verbatim＋:64 族）＝TdcTaxHuipanCases.kt :495/:504 注册名逐字吻合（xinjinCheck/xinjinCommit 本册域）；②主查询 REQ `REQ-tdcaq_cont-query`（旧 cont.js :18 tc30Store_grid 实挂·可读名）＝registry :9452 同码；③弹窗批次 REQ `REQ-tdcaq_dialog_import_query`（旧 dialog :113/:119/:127/:133 四支 tc30_bpStore/_1）＝registry :9440 同码；④判词「一致(BC-08 复算 19/19)」内容锚亲读满足（19/19 清单＝薪金段 L795-1056·e2e_bc08 指导方亲跑 14/14）。×**真缺口＝引擎模板面模块错挂**：旧 `Import("tc30_bp_a")`（dialog :50）＋doExp :141 `module="tc30_bp_a"` 双腿同挂 **tc30_bp_a 29 列模板**（旧 impTemplate/tc30_bp_a.xls 实有＋si_pg.txt :61 ENTITY=…TC30_BP·DESCRIPTION=专项扣除国税回盘1·mapping 29 行含 abp003＋abp00b~r 全家）vs 新 `id:"tc30_bp"`（tax.js :16）＝**7 列模板**（mapping 7 行：aac002/aac003/atc301~305·无 abp 系业务列）→xinjinCheck :102-117 需 abp003＋九金额列（abp00b/c/d/e/f/n/o/q/r）**全不在新模板映射→引擎路实弹导入必缺列**（abp003=null→「所得期间起不能为空」族全行拒）；**tax.js :19 note 自承「所得期间起 ABP003 必填」〔222 验收微漂 (b) :18→:19 带正〕与 :16 id="tc30_bp" 7 列映射自相矛盾**（同文件两行互搏）；106 批 17 份台账（work/tpl_compare.py IDS）**不含 tc30_bp_a**＝台账未覆盖面；BC-08 e2e :136 `INSERT INTO tc30_bp (id,ace100,aac002,aac003,abp003,abp00b,…)` **直插表绕引擎模板面→19/19 绿不覆盖本缺口**；实弹验证＝写面走隔离月另批（probe 写键全不点红线）→**强候选·候裁勿径改**。×次缺口＝旧 cont 主查询面整面未迁（②P4）＋批次明细列收窄（④P3）＝立档 3。×⑥死组＝checkIsHave :25 注释死（旧侧自身死面·如实记）＋孤儿页 tdcaq_import.jsp＋:81 注释死 tc9w_bp01 不占行。〔299 批回执 300：②P4 已实施摘池·②P3 模板错挂候裁注记转挂维持 pending 勿径改〕
> ③.9 计数：①1②2④1⑤1＝**5 行**（⑥死组申报不占行·立档 3）。

## ① 项定位（三证）

- 旧：td/c/aq/ 13 文件（cont.jsp 97 行＋cont.js 59 行＋dialog_import.jsp/js＋**孤儿页 tdcaq_import.jsp/js**＋六 ds＋userStore）。菜单登记：02-派遣费用管理.md:116/:188（08册 行20 括注 verbatim）·R165 母锚＝08-导入通道链.md :63 表行20 verbatim（`| 20 | tc30_bp | TC30_BP | 7 | 1 | tax.js 累计附加扣除回盘 | (税务域, 菜单 02-派遣费用管理.md:116/:188) | PKG_税务接口.PRC_薪金所得回盘校验/提交 | 一致(BC-08 复算 19/19) |`——**列数 7＝新模板列数已载在册**·旧模板 tc30_bp_a 29 列未比对）。
- 新：tax.js :16-19 aq 页签 verbatim（note :19「Excel→TC30_BP; 校验回填 ATC900/户头/AAE002(所得期间起 ABP003 必填 yyyy-mm-dd, 宽容斜分隔/紧凑)」）＋00b :121（已接·R164→**R165 勘正候裁**）＋00-总表 :178。
- 双副本：td/c/aq/ `diff -rq` **IDENTICAL 0 diff**。

## ② 旧系统全链（probe212 实拍·写键全不点）

宿主 2 键：jsid_query「查询」＋jsid_import「累计附加扣除回盘导入」（jsp :70/:71 带·probe212 keys 实拍）；三条件 `aae001=结算年月／aaa031=险金户头名称／aac002=身份证号码`＋**aae001 预置 202612**＋必录门弹「请校验必录项目！」实拍＋QS 户头双 function；主网格 19 列族（probe212 截图可见 11 列：身份证号码/姓名/结算年月/险金户头名称/累计子女教育/累计住房贷款利息/累计住房租金/累计赡养老人/累计继续教育/累计其他扣除/税款计算-应纳税所…横向续）。弹窗：doCommit :25-46 **checkIsHave 注释死**（`// if(checkIsHave("select count(*) from TC30_BP where ace10a='3'…` :25 verbatim）→:28 PRC_薪金所得回盘提交；doImport :50 `Import("tc30_bp_a")`；doQuery :112-135 四支（tc30_bpStore ace10a '3'/'2'/'1'/'0,2'）；doExp :139-147 `module="tc30_bp_a"`＋filename「累计附加扣除模板导出」；弹窗 9 列 ace10a/ace10b/ace100/aac002/aac003/abp001/abp002/abp003/abp006。**孤儿页 tdcaq_import.jsp/js**：jsp :43 键 `id_comfirm`「提交」vs js :5 `dojo.connect(id_commit, "onClick", doCommit)`＝**键名错配死键**（id_commit 无渲染·connect 挂空）＋js :24 checkIsHave 查 **TC30_BP04 表名错挂**（aq 域查 bp04 表 verbatim）＋零引用候选（cont.jsp 只载 cont/dialog_import 两段 script）。

## ③ 模板面缺口三证链（本册核心·强候选）

1. 旧腿：dialog :50 doImport＋:141 doExp 双挂 `tc30_bp_a`·旧 impTemplate/**tc30_bp_a.xls 实有**（rainbowpq/src/main/webapp/lemis/impTemplate/ ls 实证·**tc30_bp.xls 不存在**＝旧侧模板名即 _a）。
2. 映射面：si_pg.txt :61 `IMPORT_ID=tc30_bp_a|…ENTITY_NAME=…T.TC30_BP|DESCRIPTION=专项扣除国税回盘1`（si_ora.txt :61 同 verbatim·s8_appendix86.txt :10 `tc30_bp_a(TC30_BP)`）＝mapping **29 行**（abp001~p 全家＋aac002/003＋abp003 所得期间起＋abp00b/c/d/e/f/n/o/q/r 九金额）；新 tc30_bp mapping **7 行**（aac002/aac003/atc301~305·无 abp 系）。
3. 新腿：tax.js :16 `id:"tc30_bp"`＋:19 note 自承 ABP003 必填（**同文件自相矛盾 verbatim**）；xinjinCheck :102-117（`val abp003 = rec["abp003"] as String?`＋toNum 九金额列 verbatim）→新模板导入行集无此 11 列→校验全拒候选；**新侧全仓 grep `tc30_bp_a` 零引用**（rcpq-web/src＋rcpq-service/src 实测）。
4. 台账面：work/tpl_compare.py IDS 17 份含 tc30_bp/tc30_bp04/tc31_bp **不含 tc30_bp_a**＝106 批台账未覆盖；08册 行20 列数 7 已载（旧 29 列模板当时未比对面）。
5. e2e 绕面：e2e_bc08_tax_huipan.py :136/:140 `INSERT INTO tc30_bp (id,ace100,aac002,aac003,abp003,abp00b,…)` 直插全列→BC-08 19/19＝proc 面（校验/提交过程逻辑）绿·引擎模板面缺口未暴露。
6. 判定口径：实弹（上传 Excel 走 /import/sys/tc30_bp）＝写面（INSERT tc30_bp 批次行）→**隔离月另批**·本批静态三证立档强候选·候裁勿径改（修复向＝新 aq 挂 tc30_bp_a 模块·PG mapping 29 行已备）。

## ④⑤ proc 腿亲读＋19/19 判词内容锚亲读

- xinjinCheck/xinjinCommit（TdcTaxHuipanCases.kt :76-180 亲读）：双层 TC90 匹配（atb90r='3' 恰一行→MAX(atc900)）＋ABP003 宽松日期（:102-108 parseDateLoose 宽容斜分隔/紧凑＝note :19 语义 verbatim 同源）＋九金额 toNum（:109-117 中文名逐列「累计子女教育/住房贷款利息/住房租金/赡养老人/继续教育/减除费用/已扣缴税额/3岁以下婴幼儿照护/个人养老金」）＋xinjinCommit DUP 预探测→UPDATE 八列/INSERT 二十列（铁律 4 PG 毒化口径在册）＝PKG_税务接口 薪金段 L795-1056 规格重写（BC-08 八过程清单）。
- **19/19 内容锚（回执 052 verbatim）**：附件 rowdump 19 行全列同判·豁免＝序列配号 atc900/aac001/baz001/baz002/atc300/atc310/atc320＋SYSDATE aae036·**aac006 不豁免**；指导方亲跑 e2e_bc08_tax_huipan.py 14/14。本册判词「一致(BC-08 复算 19/19)」前置满足＝19/19 系 tc30_bp 薪金夹具复算清单（e2e :136 直插）＝本域 proc 面。

## ⑥ R 行核销＋错位一族申报（照 R122 先例候裁勿硬核）

- **本册真核销＝R165**（盘点表 :176 verbatim `| R165 | 导入通道(08) | :63 | 一致(BC-08 复算 19/19) | tc30_bp | 写表金额状态 | 批1 |`）——锚 :63＝08册 行20 tc30_bp（sed 亲读）＝本域（薪金所得回盘校验/提交＋tax.js aq）。任务书预设 rns ["R164"] 经回源证伪（R164＝:62 行19 tc9w_bp04 市医保回盘 tdcay 域·与 tdcaq 无涉）。
- **判词两段式误挂申报**：任务书 R164 判词「一致(引擎路 e2e §11 另保活, 双通道)」系 08册 行19 tc9w_bp04 判词＝tdcay/市医保域（e2e_import_sys.py §11 :491-503 实证＝市医保回盘线·tc9w_bp04 表）——与 tdcaq 无涉＝**轮转错位族第三证**（worklist 位36 rns+risk[结合部] 双双错吸 R164）。
- worklist 轮转全貌＋00b :121/:122/:124 R 列同轮转→I129 册 ⑥段统一申报候裁。

## ⑦ 真缺口立档（③.9）

| ③.9 | 池 | 内容 | 锚 |
|---|---|---|---|
| ②P3（强候选）→**299 批注记转挂维持 pending 勿径改**（候裁件非条件面·单 299 边界条款执行·tax.js :19 候裁注记随行·实弹候隔离月） | 查询面池 | **引擎模板模块错挂**（29 列 tc30_bp_a→7 列 tc30_bp·下载/上传双腿 :50/:141→tax.js :16·xinjinCheck 11 业务列不在映射→引擎路导入必缺列候选·税.js :19 note 自承矛盾·台账未覆盖·e2e 直插绕面）→实弹候隔离月·**候裁勿径改** | 本册 ③段五证 |
| ②P4→**已实施候验**（299 批） | 查询面池 | **旧 cont 主查询面整面未迁**（TC30 主表网格 19 列＋三条件＋必录门＋aae001 预置＋QS 户头）vs 新 aq 仅批次面（I093 P4 同形态） | probe212 截图 |
| ④P3 | 界面件池（弱） | **批次明细面列收窄**（弹窗 9 列 ace10a/ace10b/ace100/aac002/aac003/abp001/abp002/abp003/abp006 vs 新 4 列 aac003/aac002/ace10a/ace10b） | dialog jsp |
| ⑤1 | —（不立档） | 弹窗三键→一键流形制＋导出族（specialExport1）→新无＋checkIsHave 旧注释死＝两侧同无门（行为等效如实记） | — |

## ⑧ ⑥死组申报（不占行）

checkIsHave :25 注释死（旧侧自身死面＝新侧无门行为等效·非缺口如实记）；孤儿页 tdcaq_import.jsp/js 整对（零引用候选＋id_comfirm/:43 vs id_commit/:5 键名错配死键＋:24 checkIsHave TC30_BP04 表名错挂＝旧侧自身缺陷面如实记不搬）；dialog :81 注释死 `Import("tc9w_bp01")` 泛模板块；目录残留 tc30_bp04Store(_1) 两 ds（弹窗未挂·死件如实记）。

## ⑨ probe212 运行时一证（只读·写键全不点）

verdict=true：旧 aq 主面（2 键＋3 条件＋预置 202612＋19 列族＋必录门实拍＋foot 0·无自动查询 safe）；写键全不点；pageerrors 0。新 8080 `?tab=tax&sub=aq`：10 页签＋键族可视＋批次面 rows=0（户头门控形制）·pageerrors 0。证据＝work/probe212_live.json＋work/tdcaq_live.png＋work/new8080_tax_aq_live.png。

## ⑩ 错配专条＋三层存活性

aq 卷 grep `tc30_bp\|tc9w` 逐条判明：tc30_bpStore 四支＋tc30_bp04Store 两 ds（死件注记）＋:81/:80 注释死 tc9w_bp01＋**Import/doExp tc30_bp_a（本册 ③段主体非错吸）**；交叉 grep tdcbr/tdcap 零命中；`azaa\|azab\|tdaa\|tdhm\|tddag` 零命中。三层：宿主 2 键全活＋cont.jsp 只载两 ds 形制＋REQ 双可读名 registry 在册。
