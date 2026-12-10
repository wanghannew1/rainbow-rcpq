# -*- coding: utf-8 -*-
"""351 批 T4 册面随动机械施加(勿删史·每替换 count==1 断言·349_t4_apply 形制)
面1: 04-gap-总清册.md 14 处(§三(a)/§四 headline/池③节头/池③bullet/池④节头/强件头/
     强弱合计/tdbd批联动/§六 I007 降档/I007 节头/M23/M24/M25 三行/池①iframe 随记)
面2: 00-总表.md I007 判定 cell 兑现 bracket
面3: I007-tdbd.md 册 §⑩兑现/§⑪实施备案 双新节 append
"""
import pathlib, sys

g = pathlib.Path("docs/ui-parity/04-gap-总清册.md")
z = pathlib.Path("docs/ui-parity/00-总表.md")
c = pathlib.Path("docs/ui-parity/I007-tdbd.md")
t = g.read_text(encoding="utf-8")
tz = z.read_text(encoding="utf-8")
tc = c.read_text(encoding="utf-8")

def rep(txt, old, new, tag):
    n = txt.count(old)
    assert n == 1, f"{tag}: anchor count={n} (expected 1)"
    print(f"[OK] {tag}")
    return txt.replace(old, new, 1)

# ── 面1: 04-gap ──
t = rep(t,
 "| (a) 待补 | **158**〔**349 批 -1 实施摘池不动总数",
 "| (a) 待补 | **158**〔**351 批 -3 摘池不动总数（判例形·299 先例·唯勘正/结案动总数）＝pending 56→53·已实施 102→105＝波 D「tdbd 弹窗级批」＝I007 M23 判死结案〔承 181 甄别批判死「不接线」·kanA 三锚实文亲读＝zzsh.js :16 connect 注释死＋JSP 378 行 btn_detail/doDetail 双零命中＋:60-72 取数源查询段注释死＝旧运行态不可达死支·转已实施候验留册候翻案〕＋M24/M25 已实施候验摘池〔181 批已在码验证形·PRC_PASS_JS 勘正＝已移植 TdFzCases.kt :385·id_pass_no 同过程不同参数定谳·probe351 12/12＋ui351 8/8·单 351 预期恰合·回执 352〕**〕〔**349 批 -1 实施摘池不动总数",
 "R01 §三(a) 351 bracket 前置")

t = rep(t,
 "## 四 分池排波（a 类 56 pending 行）〔**349 批 -1 实施摘池＝57→56",
 "## 四 分池排波（a 类 53 pending 行）〔**351 批 -3 摘池＝56→53＝波 D「tdbd 弹窗级批」＝I007 M23 判死结案＋M24/M25 已实施候验摘池〔已实施 102→105·(a) 158 恒＝判例形·probe351 12/12＋ui351 8/8·回执 352〕**〔**349 批 -1 实施摘池＝57→56",
 "R02 §四 headline")

t = rep(t,
 "### 池③ 后端过程池（5 行）〔**279 批 +1",
 "### 池③ 后端过程池（3 行）〔**351 批 -2＝I007 M24/M25 已实施候验摘池＝5→3**〔PRC_PASS_JS 勘正＝已移植 TdFzCases.kt :385·id_pass_no 同过程不同参数定谳＝doPassNo paraIn'4'/doPass'3'·probe351 W1-W3 实弹·回执 352〕**〔279 批 +1",
 "R03 池③ 节头")

t = rep(t,
 "I007 M24/M25（**PRC_PASS_JS** 未移植；界面依赖同批）、",
 "I007 M24/M25（**PRC_PASS_JS** 未移植；界面依赖同批〔**351 批勘正＋摘池＝PRC_PASS_JS 已移植 TdFzCases.kt :385＝343 甄别裁定·id_pass_no 定谳＝同过程不同参数·已实施候验·回执 352**〕）、",
 "R04 池③ bullet")

t = rep(t,
 "### 池④ 界面件池（42 行〔**349 批 -1 实施摘池＝43→42",
 "### 池④ 界面件池（41 行〔**351 批 -1 判死结案摘池＝42→41＝波 D「tdbd 弹窗级批」＝I007 M23 判死结案（承 181 甄别判死·转已实施候验留册候翻案·强 5→4·probe351 W4 数据面通道活实证＝REQ-6fba876a registry 活查询非入口死·回执 352）**〔**349 批 -1 实施摘池＝43→42",
 "R05 池④ 节头")

t = rep(t,
 "- **强件（6·**349 批 -1 实施摘池＝波 C 一行强件＝I063 P3〔强 6→5·回执 350",
 "- **强件（6·**351 批 -1 判死结案摘池＝波 D 一行强件＝I007 M23〔强 5→4·承 181 甄别判死·回执 352〕**·**349 批 -1 实施摘池＝波 C 一行强件＝I063 P3〔强 6→5·回执 350",
 "R06 强件 bullet 头")

t = rep(t,
 "**强 5＋弱 37＋未标 0＝42 行**〔**349 批 -1 实施摘池＝波 C 一行强件＝I063 P3〔强 6→5·池④ 43→42·五段和 6+1+5+42+2=56 互恰·probe349 12/12＋ui349 13/13·回执 350〕",
 "**强 4＋弱 37＋未标 0＝41 行**〔**351 批 -1 判死结案摘池＝波 D 一行强件＝I007 M23〔强 5→4·池④ 42→41·五段和 6+1+3+41+2=53 互恰·probe351 12/12＋ui351 8/8·回执 352〕**〔**349 批 -1 实施摘池＝波 C 一行强件＝I063 P3〔强 6→5·池④ 43→42·五段和 6+1+5+42+2=56 互恰·probe349 12/12＋ui349 13/13·回执 350〕",
 "R07 强/弱合计+五段和串")

t = rep(t,
 "tdbd 批＝M23 与池③ M24/M25 维持·史文「M20/M23」勿删史）",
 "tdbd 批＝M23 与池③ M24/M25 维持·史文「M20/M23」勿删史〔**351 批兑现＝波 D「tdbd 弹窗级批」＝M23 判死结案＋M24/M25 已实施候验摘池·同窗族批清账·回执 352·余 M15/M22 报表池＋M20 已实施候验（321）**〕）",
 "R08 池④ 建议批次 tdbd 批联动")

t = rep(t,
 "| I007 | 6（M15/M20/M22/M23/M24/M25） | 5〔**321 批 M20 勘正摘池·回执 322**〕 | — |",
 "| I007 | 6（M15/M20/M22/M23/M24/M25） | 2〔**321 批 M20 勘正摘池·回执 322**〕〔**351 批 -3＝M23 判死结案＋M24/M25 已实施候验摘池·回执 352**〕 | — |",
 "R09 §六 I007 5→2 降档")

t = rep(t,
 "### I007-tdbd（6 行＝已实施候验 1〔**321 批 M20 勘正摘池·回执 322**〕＋(a) 5）",
 "### I007-tdbd（6 行＝已实施候验 3〔321 批 M20·回执 322＋**351 批 M24/M25·回执 352**〕＋判死结案 1〔**351 批 M23·承 181 甄别判死结案转已实施候验留册**〕＋(a) 2〔M15/M22〕）〔**351 批＝pending 56→53·已实施 102→105**〕",
 "R10 I007-tdbd 节头")

t = rep(t,
 "| I007 ③.9 M23 | (a) | 界面件池·强件（随 M24/M25 批） |",
 "| I007 ③.9 M23 | (a)→**判死结案**（351 批·承 181 甄别批已验收判死「M23 mx 判死不接线」双锚——kanA 三锚实文亲读〔①zzsh.js :16 `// dojo.connect(btn_detail,\"onClick\",doDetail);` connect 注释死 ②tdbd_dialog_zzsh.jsp 378 行 grep btn_detail/doDetail 双零命中＝JSP 无按钮 ③zzsh.js :60-72 tc9eStore_tc9t 查询段整段注释死→doDetail 取数源恒空 `if(!atc9e0) return` 静默〕＝旧运行态不可达死支·数据面通道活维持＝REQ-6fba876a registry 在册 probe351 W4 实证查询可用·单 351「活打开」系 I007 立档时点判断未回源 JSP＝差因申报候追认〔定因=文档缺漏/指导有误〕·防复发=弹窗级单投前先 grep 触发面 connect＋jsp 按钮规程建议·回执 352〕 | 界面件池·强件→摘池（351 批判死结案·回执 352） |",
 "R11 M23 行判死结案")

t = rep(t,
 "| M24 | 明细全部审核通过 jsid_pass［mxjs.js:13/:17/:41 **PRC_PASS_JS 未移植**；ac10Store←REQ-91c018ad…，写面=过程批量过件］ | I007 ③.9 M24 | (a) | 后端过程池（PRC_PASS_JS）＋界面依赖同批 |",
 "| M24 | 明细全部审核通过 jsid_pass［mxjs.js:13/:17/:41 **PRC_PASS_JS 未移植**〔351 批勘正＝**已移植**＝TdFzCases.kt :385 TdFzPassJsProc 注册＋passJs :49-60 UPDATE 语义＝`UPDATE AC10 SET ATC9T4=PRM_ATC9T4 WHERE AAC101='2' AND ATC9T4='2' AND ATC900=PRM_ATC900`·旧实文锚 scripts/db/work/audit_PKG_RCPQ_FZ.sql :1878-1904·**铁律8 AC10 二态判定＝无物理删结案**〔纯 UPDATE 无 DELETE 亲读〕·错误文案 :1902 与 TdFzCases :58 逐字同形＝343 甄别裁定·回执 344〕；ac10Store←REQ-91c018ad…，写面=过程批量过件］ | I007 ③.9 M24 | (a)→**已实施候验**（181 批已在码＝audit.js :521-539 openMxjs/passJs＋:1358+ 弹窗模板〔title=员工基数调整补退明细·两键「全 部 审 核 通 过」/「审 核 不 通 过」带空格 verbatim〕·351 批接线验证形摘池＝probe351 W1-W3 双支实弹〔'3' 批量翻过＋EQ1 查询不见/EQ2 COUNT 不减/EQ3 谓词排除三断＋'4' 重置支＋W3 负支不存在键静默〕＋EQ-pre 待审视图查询链·回执 352） | 后端过程池（PRC_PASS_JS）＋界面依赖同批→摘池（351 批·回执 352） |",
 "R12 M24 行勘正+已实施候验")

t = rep(t,
 "| M25 | 明细审核不通过 id_pass_no［mxjs.js:14 同上］ | I007 ③.9 M25（同 M24） | (a) | 后端过程池（同 M24） |",
 "| M25 | 明细审核不通过 id_pass_no［mxjs.js:14 同上〔351 批定谳＝**非独立过程**＝同一 PRC_PASS_JS 不同参数〔doPassNo :17-18 paraIn=[atc900,'4'] vs doPass :41-42 paraIn=[atc900,'3']·成功文案「基数调整审核不通过，请继续操作。」/「基数调整审核通过，请继续操作。」title=提示信息 onComplete=doClose verbatim〕〕 | I007 ③.9 M25（同 M24） | (a)→**已实施候验**（181 批已在码＋351 批 W2 '4' 支实弹·回执 352） | 后端过程池（同 M24）→摘池（351 批·回执 352） |",
 "R13 M25 行 id_pass_no 定谳+已实施候验")

t = rep(t,
 "I007 M15/M22（2ce3db7c·样例）",
 "I007 M15/M22（2ce3db7c·样例〔**351 批随记＝同册 M23 判死结案＋M24/M25 已实施候验摘池＝波 D tdbd 弹窗级批·回执 352·M15/M22 本池维持候 R 系**〕）",
 "R14 池① iframe bullet 随记")

# ── 面2: 00-总表 ──
tz = rep(tz,
 "册01、02、03、10 | 已接（audit.js:1(码注×62)） | 结合部 |",
 "册01、02、03、10 | 已接（audit.js:1(码注×62)）〔**351 批 兑现＝波 D「tdbd 弹窗级批」＝M23 判死结案〔承 181 甄别判死〕＋M24/M25 已实施候验摘池〔PRC_PASS_JS 勘正＝已移植 TdFzCases.kt :385·id_pass_no 同过程定谳·probe351 12/12＋ui351 8/8·回执 352〕**〕 | 结合部 |",
 "R15 00-总表 I007 cell 兑现")

# ── 面3: 册双新节 ──
append = """
## ⑩ 兑现（351 批·2026-12-11·波 D「tdbd 弹窗级批」＝采认四波批次序收尾波·回执 352）

- **M23 判死结案**（池④ 强件 1 行摘池＝42→41·强 5→4）：承 181 甄别批已验收判死「M23 mx 判死不接线」——kanA 三锚实文亲读（work/ddcp351/351_kanA_tdbd_src.log·铁律10）：①zzsh.js :16 `// dojo.connect(btn_detail,"onClick",doDetail);` connect 注释死＝UI 入口死；②tdbd_dialog_zzsh.jsp 378 行 grep btn_detail/doDetail 双零命中＝JSP 无按钮；③zzsh.js :60-72 tc9eStore_tc9t 查询段整段注释死→doDetail 取数源恒空 `if(!atc9e0) return` 静默＝取数链死。三锚互洽＝旧运行态不可达死支。**数据面通道活维持**＝REQ-6fba876a registry 在册（method:query）＋probe351 W4 实证查询可用（aac101=5∧atc9e0 夹具带 1 行可见）＝判死系 UI 入口死非数据面死。处置＝判死结案转已实施候验留册候翻案（299 判例形·四数恰合 (a)158 恒/pending 56→53/已实施 102→105）。**差因申报**：单 351「活打开」系 I007 立档时点判断未回源 JSP（触达面 connect+jsp 按钮双查缺席）＝定因文档缺漏/指导有误·防复发规程建议＝弹窗级单投前先 grep 触发面 connect＋JSP 按钮（候追认）。
- **M24/M25 已实施候验摘池**（池③ 2 行摘池＝5→3）：全链已在码（181 批回执 182 已验收＝audit.js :521-539 openMxjs/passJs＋:1358+ 弹窗模板）＝本批接线验证形（343 批先例形·产品面零改动）。**PRC_PASS_JS 陈旧面勘正**＝04-gap M24 行「**PRC_PASS_JS 未移植**」系立档陈旧——已移植＝TdFzCases.kt :385 TdFzPassJsProc 注册＋passJs :49-60（343 甄别裁定·回执 344）；旧实文锚 scripts/db/work/audit_PKG_RCPQ_FZ.sql :1878-1904（铁律10 亲读）。**id_pass_no 定谳**＝非独立过程＝同一 PRC_PASS_JS 不同参数（doPassNo :17-18 paraIn=[atc900,'4'] vs doPass :41-42 paraIn=[atc900,'3']；成功文案「基数调整审核不通过，请继续操作。」/「基数调整审核通过，请继续操作。」title=提示信息 verbatim）。**铁律8 AC10 二态判定＝无物理删结案**＝旧实文纯 UPDATE 无 DELETE（:1878-1904 亲读·UPDATE AC10 SET ATC9T4=... WHERE AAC101='2' AND ATC9T4='2' AND ATC900=PRM_ATC900）→零列改造零 DDL。
- **净发现① 同步族序列地板回落实弹双雷＋抬段**（seq_offset.sql 351 段·305 勘A 教义）：AB01_CHILD/AC10 均属全量自动发现同步族（OracleSyncJob.kt :99-103 Oracle∩PG 双方带主键共有表全量纳入实文＋wb_sync_log 夜间 FULL 到港史 12-01..12-10＝AB01_CHILD 615→620/AC10 21936→21949 三证）；行带 Oracle 原生 seq/id（max 3519/246274）而 PG 地板不动——(a) seq_ab01_child_seq=3458<3519＝**probe347 重放 13/21 FAIL 实爆**（W2 rebuild INSERT..SELECT nextval issued 3457+3458·3458 撞 12-10 到港同步行「吉林长白山森工白河林业有限公司」→pk_ab01_child 冲突·事务回滚烧号如实账）＝生产单位维护（AzCases :286 rebuild·真用户 zhanghsh/weihx 活跃面）同路径地雷；(b) seq_ac10_id=245966<246274（245967..246274 已占 63 行）＝BbfCalc.kt :100 nextval 保险盘首插即撞（255 seq_tc95 课族再现）。两序列抬 1e7 段后 probe347 复跑 21/21 ALL PASS（351_replay_probe347_rerun.log）。防复发规程建议＝六绿谱系 gate 增列同步族序列地板健康断言（last_value≥表 max）候裁。
- **T2/T3 双层实弹**：probe351 12/12（run2·scripts/ddcp351/probe351.py·ac10 带 [900035100,900035499] 与前七批互斥·夹具 FXA/B/C 显式 9e8 键零序列消耗·W4 mx 只读查询腿＋EQ-pre 待审视图＋W1 '3' 正支＋EQ1/EQ2/EQ3 等价三断＋W2 '4' 重置支＋W3 负支不存在键静默＋AU audit+3〔aae011=␀＝345 先例 probe 通道无 oper 上下文如实〕＋SEQS 业务 11 seq 全零+audit_seq delta==3 互恰＋S9 SWEEP 三带域零·work/ddcp351/351_probe_final.log）＋ui351 8/8（run3·scripts/ddcp351/ui351.py·tc90/tb91 带 [900035550,900035599] 与 probe 带互斥·U0 真点击「审核台」→子页签「员工信息审核」（run1 课＝audit 顶层是菜单组非 role=tab·?tab=audit 落子页签组）＋U1 姓名过滤 1 行→单笔审核→当月门放行（atc90i=2026-11-15 过去月）→'27' 弹窗开〔combobox=0＝'27' 模板 v-if 仅 21/X 无审核标志下拉〕＋U2 保存链 POST 恰 1×PRC_员工终止审核_批量（b912 空→else proc() 直落·audit.js :383/:366-373 实文锚）→「已保存」→弹窗关→tb91 atb912/bae011 双 NULL＝atb911='27' 被过程 WHERE atb911='23' 静默跳过零写＝旧同形忠实断言（TdrcAuditCases 源 L84）＋U3 mxjs 不达断言（到达链常态恒死＝CHANGE_BASE B6-2 no-op para 恒 NULL＝旧运行态同形）＋U12 零 pageerror＋S9 audit+1（aae011=jiaq UI 登录态）/seq 全零·work/ddcp351/351_ui_final.log）。三重放全绿＝probe347 21/21（抬段后 rerun）＋probe349 12/12＋probe345 16/16。
- **六绿谱系**＝seq_lineage351.sh 十二序列五 snap 包四 gate 全鲜（smoke_fee283 46/0＋e2e_business 24/24＋e2e_import_sys 113/113＋api_coverage 全 PASS＋frame 只进不退 PASS 零负·段级 deltas audit +8/+15/+62/+17＝gate 自耗与 345-349 frame 同形非本批面·probe/ui 段 seq 自录互恰＝probe351 audit+3/ui351 audit+1·351 段）＋**三证**＝产品面零改动→app50 沿用复核拍（PID 1321321＋jar mtime 23:40:38＋Started 23:40:46.579·work/ddcp351/351_runtime_three_proofs.log·343 先例形无 jar 变更）。
- **恒行**：本批自产物＝probe/ui 测试夹具行（ac10/tc90/tb91 显式 9e8 键域零序列消耗·S0 带定界重入自清＋S9 终清＋SWEEP 全零盘档·用毕即清·双带互斥）＋audit 行留痕不清场（probe+3/ui+1 如实累计）＋零真域写面（写面全经前端同款 /proc＋/interaction 通道＋ui 真点击）＋DDL 面＝零（铁律8 AC10 判定＝无物理删结案如实申报）＋RCPQ_TEST/旧库零 DDL＝边界铁线＋rainbowpq 仓零写＋零部署树写＋凭据零字面量（PGPASSWORD env 不入 git）＋文案 verbatim 零杜撰（六门文案 kanA 亲读实录）＋seq 烧号如实账（probe347 废跑烧 seq_ab01_aab001 90000025+seq_ab01_child_seq 3457/3458＝实爆回滚烧号·序列非事务性·S0 snap 吸收如实申报挂回执 352）＋SX 同步面如实（AB01_CHILD/AC10∈全量发现同步族＝347 册⑤「非同步族」口径勘正随记——该册⑤原文系 21 static specs 口径非全量发现口径·史文勿删史）＋probe351 run1 9/12 三处同根因（audit aae011 过滤误设→id 基线+action LIKE 改形·SEQS-ZERO 误把 audit_seq 算业务·S9 同步修）＝run2 复跑 12/12。
- **复测指引**：`python3 scripts/ddcp351/probe351.py`＋`python3 scripts/ddcp351/ui351.py`（自仓根·S0 双带重入自清可复跑）＋`python3 scripts/ddcp347/probe347.py`（抬段后 21/21）＋`bash scripts/ddcp351/seq_lineage351.sh`（tee work/ddcp351/351_seq_lineage.log）。

## ⑪ 实施备案（351 批·2026-12-11）

- 施工域＝I007-tdbd 三行（M23/M24/M25）摘池账面＋净发现① 抬段两序列＋T4 册面随动；产品代码零改动（git diff 产品面=仅 scripts/ddcp351 七件＋seq_offset.sql 351 段＋账面三 md·TdiwCases.kt 等产品文件零触碰＝181 批已在码验证形）。
- 单 351 预书四数＝(a)158 恒/pending 56→53/已实施 102→105/池④42→41 强4·池③5→3/五段和 6+1+3+41+2=53——实施后册面恰合（351_v3_checks＋351_final_count_check 机械断言背书）。
- ledger 链：.pre 期望＝47253833（==349 批 .post 精确等·开工亲算）＋.post(working) committed 后双等复核＋trajectory 双实拍 HEAD 四数锚。
"""
tc2 = tc.rstrip("\n") + "\n" + append
print(f"[OK] R16 册 §⑩/§⑪ append ({len(append)} chars)")

g.write_text(t, encoding="utf-8")
z.write_text(tz, encoding="utf-8")
c.write_text(tc2, encoding="utf-8")
print("== t4_apply done: 04-gap 14 处＋00-总表 1 处＋册双新节")
