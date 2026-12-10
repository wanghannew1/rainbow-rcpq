> 【327 批整理注记 2026-12-10】本文所引历史脚本（scripts/ 下 e2e_bc*/probe_ddcp*/probe_write*/w*_smoke·norm*/census*/norm281*/uat_* 族）与历史批盘档（work/ddcp257~ddcp321 系·含 _auto）已于 327 整理批挪入 `work/backup_tidy_20261210/`（原相对路径镜像保留·全程零删除·映射表 `work/ddcp327/327_move_plan.tsv`）；六绿脚本、scripts/db|replay、work/ddcp305|ddcp323 及种子迁移数据族留原位未动。按原路径经映射可溯。

# I144-tdlv 发票管理 — 全键级册（B1 第 26 份）

> 页身份：人才派遣管理→资金管理→发票管理｜旧页 `td/l/v/tdlv_cont.jsp`（cont js 171 行·弹窗 js/jsp 1 对〔addmodify·**不可达死件**〕·ds 4）
> 判定：**已接（查询腿）×真缺口＝三写键整面**——查询腿 REQ-9c6f77fe53364b35b8048cedb13bd54a 同号直用＋tb99Store 同 store（query.js **:33-34** lv 页签「发票管理」·note「TB99 发票管理面(SERVICE; money.js 导入配套)」·06册 :15 三证「一致」·09册 :31 表行 R202 锚·registry IN :6392）；三写键（btn_add 开具 btn_mod 作废 btn_con 取消开具·全挂 REQ-e192f58b255949fbbe3b318b86102af2 update·registry IN :6404 通路在册·**前端零键**）＝07册 §15③ :164 承接语境在册（「发票域大件…tdlv 三键…均不在本单——挂 07 册费用结算卷后统一立项〔137 验收 §二发现 8 裁定〕」·151 裁决⑧追加成员）→池④。**勿与 I142-tdlx（个人发票申请·V_TB97_GR）混域**（207 单预警坐实：R105 即混域错吸·见 §七）
> worklist 顺位第 22 位｜n=2：R105/R202（核销见 §七：R202 亲验保留·**R105 已裁准摘除＝错吸第十二例〔208 验收裁准·209 批标注式〕**）

## 一、三证合一

| 证 | 实文 |
|---|---|
| ①旧菜单树/角色清单 | 二期《03-资金管理.md》:19（tdlv 行·5 键 TB99）＋:151-161 §9「发票管理 [实测 DOM+代码级]」（查询 TB99 dstatus>'-1'〔**保留 '-2' 作废行可见**〕✅／开具发票✅＝DSTATUS '0'→'1'＋AAE111/117/136/119/120/122 经办七件套 REQ-e192f58b **不限原状态 '-2' 作废行也能再"开具"＝旧侧自身缺陷面**／作废发票✅＝DSTATUS→'-2'／取消开具✅＝DSTATUS→'0'）＋:161 DSTATUS 生命周期（0 申请→1 已开具→-2 作废；-1 删除 §10）＋:161「ATB995 核销标记无页面操作」＋:161「js:8 注释掉的 btn_del 是唯一隐藏键痕迹·btn_del 在本页 JSP 中本就不存在」＋《角色界面清单/财务管理.md》:171-190（tdlv 页全录·健康度「✅ 页面实测(卷50)」·TB99 51 列网格全录·条件 9 字段·3 键·查询→REQ-9c6f77fe·子页面 addmodify〔REQ-07d5a473 save→update＝死挂〕）＋写入重放战役《50-财务发票族.md》:3-5/:12-13（「主战场第三轮: 发票申请 tdlx/发票管理 tdlv…卷11 "PKG_财务 系死亡"判域的页面层复核」·FP-03「tdlv 维护改总额(整行+_t=3)」✅·FP-04「删除(rowSet.delete 整行)」✅＝**写通道页面级实弹在册**） |
| ②DS rowSetName | tb99Store.ds.js:17＋tb99Store_1.ds.js:17→`baseDB.T.TB99`；v_tb99Store_g.ds.js:17＋v_tb99Store_q.ds.js:17→`baseDB.V.V_TB99`（td/l/v 目录 ds 全 4 件·主面挂 tb99Store/tb99Store_1·v_tb99 双 ds＝同族视图件） |
| ③cont.js 实挂 | tdlv_cont.js:19 `REQ-9c6f77fe53364b35b8048cedb13bd54a`（doQuery·registry IN interactions.json :6392·type Q·LemisBusinessMgrPoJo.query·stores [tb99Store, tb99Store_1]）＋三写键 :90/:123/:157 `REQ-e192f58b255949fbbe3b318b86102af2`（type Q·method **update**·stores 同族·registry IN :6404）；新侧 query.js **:33-34** lv 页签同号直用（sort aae036·tb99Store 同 store·06册 :15 行漂如实记〔原标 :32-33 现锚 :34〕） |

双副本：`pages/td/l/v/` 8 文件（cont js/jsp＋addmodify 弹窗 js/jsp 对＋ds 4）vs `lemis/pages/td/l/v/` **全 IDENTICAL**（cmp 逐文件 0 diff·0 missing·2026-12-07 实测）。

## 二、键级（主面 3 写键＋查询/重置）

| 键 | 旧行为（旧源实文） | 新行为（新源） | 判定 |
|---|---|---|---|
| 开具发票 btn_add（:5 connect→doAdd·JSP 角色清单 :186「开具发票」） | doAdd :65-105：多选行 confirm「请确认是否开具此发票?」(:70)→循环 setItemValue **dstatus="1"**(:74)＋经办七件套 aae111/117/136/119/120/122(:75-80)→**REQ-e192f58b**(:90) save→「保存成功」(:92-94)＋doQuery(:95)；**不限原状态——'-2' 作废行也能再"开具"**（二期03卷 §9 :157 亲读＝旧侧自身缺陷面·移植不搬注记） | **新侧无**（lv 页签查询腿只读·三写键前端零键·07册 §15③ 承接在册） | **缺口（④ P3·强件）** |
| 作废发票 btn_mod（:6→doMod） | doMod :106-138：confirm「请确认是否作废此发票?」(:111)→**dstatus="-2"**(:115)＋同七件套(:116-121)→REQ-e192f58b(:123) save→「保存成功」+doQuery；作废操作人代码列族 AAE111/117/136（角色清单 :180-181 列注「作废操作人代码」） | **新侧无** | **缺口（并入 P3）** |
| 取消开具 btn_con（:7→doCon） | doCon :140-172：confirm「请确认是否取消开具此发票?」(:145)→**dstatus="0"**(:149)＋同七件套(:150-155)→REQ-e192f58b(:157) save→「保存成功」+doQuery | **新侧无** | **缺口（并入 P3）** |
| 查询 btn_query／重置 btn_reset（:3/:4→doQuery/resetForm·JSP :107「查询」/:108「重置」） | doQuery :15-23：tb99Store createCondition(form_1) **「dstatus>'-1' order by aae036 desc」**(:16·pageSize 10 :18)→**REQ-9c6f77fe**(:19)；resetForm :24-31（tb99Store_1 addRow＋form bind＋grid 置空＋doClearAa03Bz）；**无自动查询**（page_init :13 只 resetForm·浏览器装载零触发 safe） | **新侧 lv 页签已接**（query.js :33-34 同号直用·sort aae036 同款·实弹见 §六·**323 批净发现①补硬过滤＋引擎 collation 修复**＝lv def fixed `[{c:"dstatus",o:"gt",v:"-1"}]`〔081 落地面原缺 doQuery :16 `dstatus>'-1'` 硬过滤·live 实测 '-1' 行 215 可见＝§五 2 待验项〕＋QueryExecutor adv/fx 两支 gt/ge/lt/le 字符串列带 `COLLATE "C"`〔PG 库 zh_CN.UTF-8 把 '-' 记次级权重＝'0'>'-1' false·fx only 5752≠预期 5834＝'0' 行 82 被误排·修后逐字 Oracle BINARY 二进制序·probe323 Q0-Q4＋ui323 U0 通道证据〕·判定维持一致） | **一致（① P1·已接面不占缺口行·323 批随附两修复）** |

条件域 8 字段（JSP :39-96 亲读）：aae036_b/e「经办日期从/至」(:39-48)＋atb991「借发票/到账发票」codelist(:51-54)＋atb99y「发票抬头名称」like(:59-62)＋jsid_aaa030_bz「险金户主键」QuickSearch qs_aa03(:65-68·popup 三列同 tdla·doSelectAa03Bz :32-38/doClearAa03Bz :40-43)＋dstatus「数据状态」codelist(:73-76)＋atb996「发票号」(:79-82)＋atb99z「开票主体」codelist(:85-88)＋aae019「经办人」rlike(:93-96)＝**8 字段 7 组**。网格 51 列（角色清单 :178-181 全录·atb990/atb991/atb992/atb993/atb994＋atb994_1~8 分项金额族/atb996/dstatus/AAE111-136 作废操作族/AAE211-236 开票族/ATB995＋核销族 AAE311-336）。

⑥死缺陷组（申报不占 P 行）：①btn_del 隐藏痕迹（:8 `btn_del.domNode.style.display="none"` 注释·**btn_del 在 JSP 本就不存在**＝二期03卷 :161 亲读）；②**注释死 doAdd 弹窗版**（:44-64 20 行·引用 `tdlv_dialog_addmodify.jsp`「开具发票」title·dialogData atb990）＝**addmodify 弹窗 2 文件不可达死件**（弹窗自有 REQ-07d5a473 save→update〔角色清单 :188〕死挂·同 I044 doViewTb97 组形态）；③开具不限原状态缺陷面（'-2' 行可再开具·二期03卷 :157·移植不搬注记＝补面时应加原状态守卫候选·与业务确认）；④ATB995 核销标记无页面操作（:161·仅导入/初始 '0'＝口径注记）。

## 三、通道/REQ 表

| REQ | 旧挂载 | 新库 |
|---|---|---|
| REQ-9c6f77fe53364b35b8048cedb13bd54a | doQuery :19（type Q·tb99Store 族·dstatus>'-1' :16） | **IN registry :6392·query.js lv 页签同号直用**（:33-34·tb99Store 同 store＝06册 :15 pin 一致·09册 :31「一致」·PG tb99 6026 行〔2026-12-07 实测·dstatus '0'=61/'1'=5751/'-2'=0/'-1'=214〕） |
| REQ-e192f58b255949fbbe3b318b86102af2 | 三写键 :90/:123/:157（type Q·method **update**·tb99Store 族·整行 UPDATE〔开具/作废/取消开具三态〕） | **IN registry :6404·网关通路在册·前端零键**（07册 §15③ :164「tdlv 三键…挂 07 册费用结算卷后统一立项」＝承接语境在册·候排期） |
| REQ-07d5a4735a7d4515886d27d61e319b68 | addmodify 弹窗保存〔角色清单 :188〕 | **死挂**（弹窗不可达＝⑥②死件·新侧 0 命中＝不搬如实注记） |

**同步表口径注记**（铁律级）：TB99＝旧库原始同步表（PG 侧只读不改造·写在两次同步之间会被覆盖·含 bp 族全量同步口径 2026-11-26 勘正）——三写键补面若行级 UPDATE TB99 将落同步表面；money.js 发票导入链（tb99_bp 批次表）同族语境在册。补面排期须过同步策略裁决（与 tb99_bp 写面同案裁）。

## 四、③.9 六类闭合（机械对点：计数行＝表行）

| # | 类 | 件 |
|---|---|---|
| P1 | ① | 查询腿 REQ-9c6f77fe 同号直用＋tb99Store 同 store（query.js :33-34 lv 页签·06册 :15/09册 :31「一致」＝R202 母锚·**已接面**） |
| P2 | ② | 查询条件域 8 字段 7 组（aae036_b/e 区间＋atb991/atb99z/dstatus 三码表件＋atb99y like＋atb996＋aae019 rlike＋jsid_aaa030_bz QuickSearch）——lv 页签标准面＋高级组合条件机制已覆盖（12c2fb2 架构）＝已接面不立档·旧 8 字段专属件（码表下拉＋户头 QuickSearch）＝A45 批扩围候选注记 |
| P3 | ④旧有新无→**已实施候验（323 批摘池·回执 324）** | 三写键整面（开具 dstatus→1／作废→-2／取消开具→0·REQ-e192f58b 通路在册前端零键·07册 §15③ 承接语境·多选循环＋confirm 三文案＋经办七件套→**池④强件**·补面须过同步表口径裁决）＝**query.js lv 页签 lvAdd/lvMod/lvCon 三键＋lvWrite 共壳落地**（选中门「请选择一条发票信息！」/confirm 三文案/「保存成功」无标点/经办六件 aae111←aae011·117←aae017·136←now·119←aae019·120←aae020·122←aae022 全 verbatim·REQ-e192f58b update store=tb99Store 显式传〔301 恒行〕·单选单行＝形状差异申报〔旧多选循环·315 lxFp 先例族〕·**'-2' 再开具缺陷面不搬＝开具键前置守卫拦「已作废发票不能开具」〔新造文案＝补强差异申报候裁〕**·作废/取消开具不限原状态忠实·TB99＝同步表口径考据专段候裁不预裁〔Spec TB99 :55 静态在册＋upsert ON CONFLICT DO UPDATE 全列覆盖 :433 实锚＝旧库段行写状态次日同步回写覆盖风险·lxFp 新 INSERT 行 1e7 段 Oracle 无源行不触发 conflict＝安全〕·史注「多选循环」保留勿删史） |

计数行：①1＋②1＋③0＋④1＋⑤0＋⑥0＝**3 行**（3=3 ✓·立档 1 行＝仅 P3·①②已接面不立档·⑥死组申报不占行）。

## 五、隔离月候选

1. 三写键行级对拍（同发票行三态切换 dstatus 0↔1↔-2 逐列 diff＋经办七件套对拍·**'-2' 再开具旧侧缺陷面补守卫版双录**〔有意差异候选·与业务确认〕·REQ-e192f58b update envelope 同形性）。
2. lv 读面与旧 doQuery 行集对拍（dstatus>'-1' 过滤＋aae036 desc 排序＋createCondition form_1 8 字段组合等价性·'-1' 删除行隔离验证）——**✓ 323 批 tick：dstatus>'-1' 过滤＝323 净发现①修复（081 落地面原缺·lv def fixed __fx gt 补）＋'-1' 隔离＝probe323 Q3（修复后 215→0）＋'-2' 可见＝Q2（新旧同形·作废行不隔离）＋'0' 可见＝Q1＋Q0 引擎/psql 互恰 5838 夹具后；ui323 U0 通道 GET URL 带 `__fx dstatus gt -1`＝前端 fixed 生效 UI 半边证据＋U3 '-2' 行 UI 真点击可见。aae036 desc 排序在册（def sort 同款）；form_1 8 字段组合等价性＝A45 批扩围候选维持（§四 P2 已接面）。**
3. 同步策略裁示候选（TB99 行级写 vs 每日全量同步覆盖——tb99_bp 批次写面同案·money.js 发票导入链联动）。

## 六、运行时一证（在册实弹＋probe205 只读探针）

**在册实弹**：卷50 实弹 7/7（FP-03 tdlv 维护改总额✅·FP-04 删除✅＝写通道页面级重放在册·FP-05 V_TB99 形状✅）；健康度「✅ 页面实测(卷50)」（角色清单 :173）；PG tb99 6026 行（dstatus '0'=61/'1'=5751/'-2'=0/'-1'=214·2026-12-07 psql 实测）＝DSTATUS 生命周期全象限在库（'-2' 作废 0 行＝库内现状如实记）；新侧 lv 页签查询腿实弹（probe205 网格行数实拍）。

probe205_live.json（写键全未点·**verdict=true**）：旧侧 8091 `/pages/td/l/v/tdlv_cont.jsp` 浏览器装载（无自动查询·safe）——主面 5 键 label 实拍全中 verbatim（btn_query「查询」/btn_reset「重置」/btn_add「开具发票」/btn_mod「作废发票」/btn_con「取消开具」）＋**条件域 8 字段 label 全读**（aae036「经办日期从」/aae036_1「至」/atb991「借发票/到账发票」/atb99y「发票抬头名称」/aaa030「险金户主键」/dstatus「数据状态」/atb996「发票号」/atb99z「开票主体」/aae019「经办人」＝JSP :39-96 亲读互证）＋**typeof 五函数全 function**（doQuery/resetForm/doAdd/doMod/doCon＝三写键函数体在·与 btn_del 隐藏痕迹 :8 对照）＋doQuery 只读点击零异常（tb99 六字段 dijit 值域读值 null＝dijit widget 值域非 el.value 直读·probe 口径如实记·行集实弹以新侧 20 行＋PG 6026 行补强）＋pageerrors 全程 0 条；新侧 8080：「查询与事项」分组（LI.el-menu-item）→「发票管理」页签（DIV.el-tabs__item）两级直达点击成功＋**网格实弹 20 行**（TB99 分页首页·REQ-9c6f77fe 查询腿通路运行时实拍）。产物 work/probe205_live.json＋work/tdlv_live.png＋work/new8080_lv_live.png。

## 七、R 核销与归属裁决（「单载 vs 回源」对照——新规第三执）

| R | 单载预设（207 指导单） | 回源实锚（盘点表原文行亲读＋册实文亲读） | 判 |
|---|---|---|---|
| R105 | 挂 I144-tdlv | 盘点表 :116 `｜R105｜发票域(06)｜:33｜一致｜个人发票申请·查询腿｜分支逻辑｜批1｜`→06册《06-发票域链.md》:33 表行8＝「个人发票申请·查询腿｜v_tb97_grStore_1→V_TB97_GR（v_tb97_grStore_1.ds.js）｜REQ-daf9edafd2b341239366d2873b945c79（tdlx_cont.js）｜一致」＝**真身=tdlx 主查询**（V_TB97_GR 到账视图·非 TB99；卷50 新知识 2「tdlx 主查询≠发票表：按键"查询"绑 v_tb97_grStore_1(V_TB97_GR 到账视图)」:11-12 亲读互证）——**≠tdlv**（tdlv 主查询=tb99Store→TB99·REQ-9c6f77fe 两 REQ 两 store 全不同） | **已裁准＝错吸第十二例（208 验收裁准·209 批标注式改判）**（原「摘除候裁」作废——真身 td lx→补挂 I142-tdlx 已落地〔00-总表 I142 R 列 208 验收裁准补挂·lx 页签 query.js :35-36 REQ-daf9edaf 实接在册·dstatus='1' 预置〕·与 R202 邻行勿混） |
| R202 | 挂 I144-tdlv | 盘点表 :213 `｜R202｜查询面全图(09)｜:31｜一致｜tdlv 发票管理｜结合部｜批1｜`→09册《09-查询面全图.md》:31 表行＝「发票管理(lv)｜td/l/v/tdlv｜…｜tb99Store→TB99（tb99Store.ds.js:17）｜REQ-9c6f77fe…（tdlv_cont.js:19）｜tb99Store/TB99｜一致（三写键挂 07 册 §15③）」＝**真身 tdlv 吻合**（本册 P1 母锚·三写键承接语境同行在册） | **亲验保留** ✓（＝本册 P1） |

**单载 vs 回源结论**：一保留一摘除候裁·**错吸第十二例**（R105 真身 tdlx——与 I147 侧 R066/R071 第十三例同批连环·同祸因「worklist 就近归属＋发票域册号粗粒度」：06册 表行 8〔tdlx〕与 tdlv 行邻位，R 行按册号就近挂 tdla/tdlv 而未回源行内 store/REQ 两元）。防复发同 §七（I147）新规：R 行回源必核**行内 store/REQ＋旧挂载页路径**两元。

## 八、复测指引与探针产物

- 探针脚本 work/probe205_live.py（tdla＋tdlv 双页＋新侧 8080 query lv 页签）；产物 probe205_live.json＋截图，work/ 归属本批新名无覆写。
- P3 三写键补面随 07册 §15③ 统一立项排期（候指导方裁·含同步表口径裁决）；R105 已裁准（208 验收·209 批落册）——I142 侧补挂已落地〔00-总表 I142 R 列〕。

## ⑨ 实施备案（323 批·2026-12-10）

**定谳**：P3 三写键整面＝323 批实施摘池入已实施候验（本批真实施·非勘正）。落地面＝query.js lv 页签工具栏三键（开具发票 lvAdd/作废发票 lvMod/取消开具 lvCon）＋lvWrite 共壳；旧源 tdlv_cont.js doAdd :65-105/doMod :106-138/doCon :140-172 勘A 实录 work/ddcp323/323_kanA_tdlv_src.log。REQ-e192f58b255949fbbe3b318b86102af2 update 通路（registry :6404·type Q method update·stores [tb99Store, tb99Store_1]）＝前端零键→三键真接（store 显式传 tb99Store＝候选序首·301 恒行）。probe323＋ui323 双层实弹（回执 324 附 probe 重放面指引＝同数据复算验收适用）。

**申报形**：①选择形制＝单选 sel 单行（旧 SelectionManager 多选循环→新行点击单选·315 批 lxFp 先例族·形状差异申报）。②'-2' 再开具缺陷面处置形＝**拦**（开具键前置守卫 `dstatus===-2 → 「已作废发票不能开具」`·新造文案＝补强差异申报候裁·与 179 必录门 bundled 采信先例同族呈报；作废/取消开具两键维持旧不限原状态＝忠实）。③按钮不绑 loading＝旧同形（旧三函数无 busy 形制）。④「保存成功」无标点 verbatim（:92-94 MessageBox.alert）——与 tdlx doSave「保存成功。」句号（:115）系两页两文案如实分记。⑤**净发现①（查询腿双层面修复·本批产品面）**＝(a) lv 页签 081 落地面缺旧 doQuery :16 `dstatus>'-1'` 硬过滤——live 实测 '-1' 行 215 可见（＝§四 P4 待验②正是此项）→lv def 补 fixed `[{c:"dstatus",o:"gt",v:"-1"}]`（__fx 绑参·'-2' 作废行可见保留＝旧同形·'-1' 恒隔离）；(b) **引擎面 collation 漂移**＝PG 库 zh_CN.UTF-8 把 '-' 记次级权重（`'0'>'-1'` zh_CN=false·COLLATE "C"=true·psql 实证）→fixed 过滤初版实测 fx only 5752≠预期 5834＝'0' 行 82 被误排→QueryExecutor adv/fx 两支 gt/ge/lt/le **字符串列**带 `COLLATE "C"`＝Oracle BINARY 二进制序逐字（eq/in/like 序无关不带·数值/日期列 COLLATE 非法不带·爆炸半径核查＝现存 fx 用户全 timestamp 列＋atc8m3 数字面）。⑥**净发现②（TB99 实体类型修正）**＝aae136/aae236/aae336 三字段 `LocalDate?` 映射 timestamp without time zone 列＝Hibernate 落 midnight 丢时刻（probe323 W1 实锚写 '2026-12-10 10:00:00' 落库 '00:00:00'）→三字段 `LocalDateTime?` 同修（旧侧 getCurrentDBTime() 全时刻写入＝TB99.kt :64 注记在码；aae036 本系 LocalDateTime＝315 批 INSERT 保时刻之因）；**全库同病普查挂账候查候选**（其他实体 LocalDate-on-timestamp 面未扫·候裁）。

**TB99 同步表口径考据专段（候裁·不预裁）**：三写键＝行级 UPDATE TB99。实锚：OracleSyncJob.kt :55 `Spec("TB99", listOf("ATB990"))`＝静态 specs 在册·:431-433 upsert 语义＝`ON CONFLICT (pk) DO UPDATE SET` 全列覆盖（TB99 nonPk 列族全）→**旧库段行（atb990<1e7）被三键改写后，次日 01:30 全量同步以 Oracle 版本回写＝写状态丢失风险真实**；lxFpSave 新 INSERT 行（SEQ_TB99_ATB990 1e7 段）Oracle 无源行→ON CONFLICT 不触发＝不被覆盖。318 裁②＝静态 Spec 无 delete-orphans（同步只插/改不删）。候选形：①照旧直写 TB99＋口径注记（与在册 lx 直写 INSERT 同族·并行运行期双轨已知面·真生产切流后同步退役）／②行级 UPDATE 落挂账波候用户（tb99_bp 族同案）。裁定权指导方；本批三键移植面已落地不停摆（遵单面）。

**本批自产物**：probe323/ui323 测试夹具行（TB99 atb990=9e7 显式键域·零序列消耗·S0 带定界重入自清＋S9 终清＋SWEEP 全零盘档·用毕即清）＋audit 行留痕不清场（317 先例）。

**指导方抽检**：＿＿＿（验收时填）
