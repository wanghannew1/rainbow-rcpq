# -*- coding: utf-8 -*-
"""353 批 T4 册面随动机械施加(勿删史·每替换 count==1 断言·351_t4_apply 形制)
面1: 04-gap-总清册.md 14 处(§三(a) 353 bracket+迁移串/§四 headline/池④节头/强件 bullet/
     强弱合计+五段和/§一 I048 cell/§二 I048 节头+P3 行/§六 I048 降档/(a) 行内两活头补钉/
     建议批次候联动随记)
面2: 00-总表.md I048 两 cell(§一来源行+§键级展开行)
面3: I048-tdhac.md 册 §⑪兑现/§⑫实施备案 双新节 append
四数判例形: (a) 158 恒/pending 53→52/已实施 105→106/池④41→40 强 4→3/池①6·池②1·池③3 恒/
     五段和 6+1+3+40+2=52
"""
import pathlib

g = pathlib.Path("docs/ui-parity/04-gap-总清册.md")
z = pathlib.Path("docs/ui-parity/00-总表.md")
c = pathlib.Path("docs/ui-parity/I048-tdhac.md")
t = g.read_text(encoding="utf-8")
tz = z.read_text(encoding="utf-8")
tc = c.read_text(encoding="utf-8")

REDLINE = "红线裁量继承＝统计键 jsid_tj 写重灌面（tj0z1 DELETE+INSERT 无键域隔离·12册 §13 ⚠并发互覆盖）卷41 绝不实弹"

def rep(txt, old, new, tag):
    n = txt.count(old)
    assert n == 1, f"{tag}: anchor count={n} (expected 1)"
    print(f"[OK] {tag}")
    return txt.replace(old, new, 1)

# ── 面1: 04-gap ──
t = rep(t,
 "| (a) 待补 | **158**〔**351 批 -3 摘池不动总数（判例形·299 先例·唯勘正/结案动总数）＝pending 56→53·已实施 102→105＝波 D「tdbd 弹窗级批」",
 "| (a) 待补 | **158**〔**353 批 -1 实施摘池不动总数（判例形·299 先例·唯勘正/结案动总数·本批系实施）＝pending 53→52·已实施 105→106＝「tdhac 消费面＋写键整域批」＝I048 P3 单行强件摘池〔" + REDLINE + "——probe/ui 统计键零 /proc 调用＝空表单 validate 门真点拦截＋条件齐备态不点如实记·probe353 9/9＋ui353 10/10 纯读面·回执 354〕**〕〔**351 批 -3 摘池不动总数（判例形·299 先例·唯勘正/结案动总数）＝pending 56→53·已实施 102→105＝波 D「tdbd 弹窗级批」",
 "R01 §三(a) 353 bracket 前置+迁移串")

t = rep(t,
 "## 四 分池排波（a 类 53 pending 行）〔**351 批 -3 摘池＝56→53＝波 D「tdbd 弹窗级批」",
 "## 四 分池排波（a 类 52 pending 行）〔**353 批 -1 实施摘池＝53→52＝「tdhac 消费面＋写键整域批」＝I048 P3 单行强件摘池〔已实施 105→106·(a) 158 恒＝实施摘池不动总数（判例形·299 先例）·" + REDLINE + "·probe353 9/9＋ui353 10/10 纯读面·回执 354〕**〔**351 批 -3 摘池＝56→53＝波 D「tdbd 弹窗级批」",
 "R02 §四 headline")

t = rep(t,
 "### 池④ 界面件池（41 行〔**351 批 -1 判死结案摘池＝42→41＝波 D「tdbd 弹窗级批」＝I007 M23 判死结案（承 181 甄别判死·转已实施候验留册候翻案·强 5→4·probe351 W4 数据面通道活实证＝REQ-6fba876a registry 活查询非入口死·回执 352）**",
 "### 池④ 界面件池（40 行〔**353 批 -1 实施摘池＝41→40＝「tdhac 消费面＋写键整域批」＝I048 P3 单行强件（强 4→3·" + REDLINE + "·probe353 9/9＋ui353 10/10 纯读面·回执 354）**〔**351 批 -1 判死结案摘池＝42→41＝波 D「tdbd 弹窗级批」＝I007 M23 判死结案（承 181 甄别判死·转已实施候验留册候翻案·强 5→4·probe351 W4 数据面通道活实证＝REQ-6fba876a registry 活查询非入口死·回执 352）**",
 "R03 池④ 节头")

t = rep(t,
 "- **强件（6·**351 批 -1 判死结案摘池＝波 D 一行强件＝I007 M23〔强 5→4·承 181 甄别判死·回执 352〕**·",
 "- **强件（6·**353 批 -1 实施摘池＝一行强件＝I048 P3〔强 4→3·" + REDLINE + "·probe353 9/9＋ui353 10/10 纯读面·回执 354〕**·**351 批 -1 判死结案摘池＝波 D 一行强件＝I007 M23〔强 5→4·承 181 甄别判死·回执 352〕**·",
 "R04 强件 bullet 头")

t = rep(t,
 "**强 4＋弱 37＋未标 0＝41 行**〔**351 批 -1 判死结案摘池＝波 D 一行强件＝I007 M23〔强 5→4·池④ 42→41·五段和 6+1+3+41+2=53 互恰·probe351 12/12＋ui351 8/8·回执 352〕**〔",
 "**强 3＋弱 37＋未标 0＝40 行**〔**353 批 -1 实施摘池＝一行强件＝I048 P3〔强 4→3·池④ 41→40·五段和 6+1+3+40+2=52 互恰·" + REDLINE + "·probe353 9/9＋ui353 10/10 纯读面·回执 354〕**〔**351 批 -1 判死结案摘池＝波 D 一行强件＝I007 M23〔强 5→4·池④ 42→41·五段和 6+1+3+41+2=53 互恰·probe351 12/12＋ui351 8/8·回执 352〕**〔",
 "R05 强/弱合计+五段和串")

t = rep(t,
 "⑤1＝进页形制〔预填当前月＋validate 门两键同门＋两侧进页 safe〕） | 1 |",
 "⑤1＝进页形制〔预填当前月＋validate 门两键同门＋两侧进页 safe〔**353 批 兑现＝消费面＋写键整域落地摘池＝query.js hac 页签（硬编码 pane·azba 先例形）＋统计键红线裁量继承（写重灌面零实弹）＋消费链 /wb/report-pilot/static（4a530736 不在分发四支＝400 诚实·O04b 通道替换面申报）·probe353 9/9＋ui353 10/10 纯读面·回执 354**〕〕） | 1 |",
 "R06 §一 I048 判定 cell 随记")

t = rep(t,
 "恰合〕＋⑤1 进页形制不立档·⑥死组申报不占行〔:15/:23-:24 注释死〕）",
 "恰合〕＋⑤1 进页形制不立档·⑥死组申报不占行〔:15/:23-:24 注释死〕）〔**353 批＝P3 摘池＝已实施候验·pending 53→52·已实施 105→106·回执 354**〕",
 "R07 §二 I048-tdhac 节头")

t = rep(t,
 "全域差异呼应→池④强］ | I048 ③.9 P3 | (a) | 界面件池（强） |",
 "全域差异呼应→池④强〔**353 批整域落地＝query.js hac 页签＝统计键 hacTj（form_1.validate 门「请校验必录项目!」:55-57 半角 verbatim＋/proc PKG_统计报表.PRC_劳务派遣单位经营情况统计表 四参接线＝TdStatCases.kt :1426-1432 恰合＋「统计成功!」:48 verbatim＋成功后 initPage 刷新 :49）＋查询键 hacInitPage（:59-76 报表 iframe 540px·reportId=4a530736-cf27-4b14-abe2-dbb6290372a2 verbatim·Report-ResultAction.do→/wb/report-pilot/static 生产通道＝R 系双通道定谳·4a530736 不在分发四支＝400 诚实·O04b 通道替换面申报）＋清空键 hacReset（:26-32 label「清空」verbatim）＋条件 2 字段（aae002 预填当月＋aaa030 QS 弹窗「险金户头选择」＝REQ-b073b826 aa03Store aaa031__like 包含形＝旧 qs_aa03 LIKE '%?%' 等价·popup 三列 verbatim→EP el-dialog 承载形变申报）＝**红线裁量继承兑现**（" + REDLINE + "·probe/ui 统计零 /proc 调用·空表单门真点拦截＋条件齐备态不点如实记）·probe353 9/9＋ui353 10/10 纯读面·回执 354**〕］ | I048 ③.9 P3 | (a)→**已实施候验**（353 批·回执 354） | 界面件池（强）→摘池（353 批·回执 354） |",
 "R08 §二 P3 行 cell 三改")

t = rep(t,
 "⑥死组申报不占行〔:15/:23-:24 注释死〕） | 1 | 229 批自源随立档补列（同纪律） |",
 "⑥死组申报不占行〔:15/:23-:24 注释死〕） | 0〔**353 批 -1＝P3 摘池＝已实施候验·回执 354**〕 | 229 批自源随立档补列（同纪律） |",
 "R09 §六 I048 降档")

t = rep(t,
 "｜界面件池 41〔**351 批 -1 判死结案摘池＝42→41＝波 D 一行强件＝I007 M23（承 181 甄别判死·probe351 W4 数据面通道活＝REQ-6fba876a registry 活查询·回执 352）**〔",
 "｜界面件池 40〔**353 批 -1 实施摘池＝41→40＝一行强件＝I048 P3（" + REDLINE + "·probe353 9/9＋ui353 10/10 纯读面·回执 354）**〔**351 批 -1 判死结案摘池＝42→41＝波 D 一行强件＝I007 M23（承 181 甄别判死·probe351 W4 数据面通道活＝REQ-6fba876a registry 活查询·回执 352）**〔",
 "R10 (a) 行内界面件池活头补钉")

t = rep(t,
 "铁律8 节 2＝53〔**351 批 -1 一步到位＝56→53·界面件池 42→41·池③ 5→3＝波 D「tdbd 弹窗级批」＝M23 判死结案＋M24/M25 已实施候验摘池·probe351 12/12＋ui351 8/8·回执 352**〕〔五段和=报表引擎池 6＋查询面池 1＋后端过程池 3＋界面件池 41＋铁律8 节 2＝53＝pending（**349 批",
 "铁律8 节 2＝52〔**353 批 -1 一步到位＝53→52·界面件池 41→40＝I048 P3 单行强件摘池·probe353 9/9＋ui353 10/10 纯读面·回执 354**〕〔**351 批 -1 一步到位＝56→53·界面件池 42→41·池③ 5→3＝波 D「tdbd 弹窗级批」＝M23 判死结案＋M24/M25 已实施候验摘池·probe351 12/12＋ui351 8/8·回执 352**〕〔五段和=报表引擎池 6＋查询面池 1＋后端过程池 3＋界面件池 40＋铁律8 节 2＝52＝pending（**349 批",
 "R11 (a) 行内铁律8 活头一步到位补钉")

t = rep(t,
 "**候联动两件**＝I048 P3〔池① R2 报表模板批·proc 已注册＋report-pilot 已备＝12册 陈旧面翻案〕＋I122 P6",
 "**候联动两件**＝I048 P3〔池① R2 报表模板批·proc 已注册＋report-pilot 已备＝12册 陈旧面翻案〔**353 批兑现摘池＝消费面＋写键整域落地＝统计键红线裁量继承零实弹＋消费链 /wb/report-pilot/static（4a530736 不在分发四支＝400 诚实·报表模板 R2 迁移维持池① 候批·回执 354）**〕〕＋I122 P6",
 "R12 建议批次候联动 I048 随记")

# ── 面2: 00-总表 ──
tz = rep(tz,
 "·229 批键级精化立档·R291 分域判词第二例两半各自亲读） | 结合部 |",
 "·229 批键级精化立档·R291 分域判词第二例两半各自亲读〔**353 批 兑现＝消费面＋写键整域落地摘池＝query.js hac 页签＋统计键红线裁量继承（写重灌面零实弹）＋消费链 /wb/report-pilot/static·probe353 9/9＋ui353 10/10 纯读面·回执 354**〕） | 结合部 |",
 "R13 00-总表 I048 来源行 cell 兑现")

tz = rep(tz,
 "〔229 批键级展开立档＝部分接（过程侧在册×消费面未建④P3 强）·消费面未建系 12册 :274 行17 无报表引擎二阶段候选全域差异落点〕 |",
 "〔229 批键级展开立档＝部分接（过程侧在册×消费面未建④P3 强）·消费面未建系 12册 :274 行17 无报表引擎二阶段候选全域差异落点〔**353 批 兑现摘池＝消费面＋写键整域落地·统计键红线裁量继承零实弹·回执 354**〕〕 |",
 "R14 00-总表 I048 键级展开行随记")

# ── 面3: 册双新节 ──
append = """
## ⑪ 兑现（353 批·2026-12-11·「tdhac 消费面＋写键整域批」＝四波完结回主池首批·回执 354）

- **T1 统计写键腿（接线验证形·过程已在册）**：jsid_tj→hacTj＝form_1.validate() 门「请校验必录项目!」:55-57 半角叹号 verbatim（tj0z1Store ds 元数据 aae002/aaa030 双 nullable=false＝双必录）＋/proc PKG_统计报表.PRC_劳务派遣单位经营情况统计表 四参接线＝TdStatCases.kt :1426-1432 TdStatJyqkProc 注册恰合（prm_aae002/prm_aaa030/prm_account/prm_aae011＝旧 paraIn :38-39 getUserInfo→oper.aae011 等价）＋「统计成功!」:48 半角 verbatim＋成功后 initPage 刷新 :49。**红线裁量继承兑现**（卷41·单 353 铁条）＝统计键系写重灌面（jyqkTjb :786-788 DELETE FROM tj0z1 WHERE iflock='0' AND dtype='1' AND aae002/aae011 无键域隔离＋12册 §13 ⚠「并发两经办人统计同月会互相覆盖」）——probe/ui 统计键零 /proc 调用＝空表单 validate 门真点拦截（零库写）＋条件齐备态存在且 enabled 不点击如实记（U6 redline-notfired 腿）。
- **T2 查询消费腿＋清空键＋条件域**：jsid_query→hacInitPage :59-76 verbatim＝报表 iframe 540px（:69 iframe.domNode.style.height="540px"）＋reportId="4a530736-cf27-4b14-abe2-dbb6290372a2"//tddd_dialog2表报 :66 verbatim＋Report-ResultAction.do :67-68→**新消费通道＝GET /wb/report-pilot/static**（R 系双通道定谳：生产接线＝static 分发·salary.js :129/tddy.js :101 先例形；proxy=M15 样例保留不进生产）。**4a530736 不在 static 分发四支**（EFE_REPORT_ID/PILOT_REPORT_ID/TDDX_PRINT/TDDX_PRINT2）→**400 诚实呈现**（ReportPilotController.kt :223 else throw ResponseStatusException(BAD_REQUEST,"unknown reportId")＝O04b 旧端同参引擎错误页同形·通道替换面申报）；400 body＝Spring 默认 error JSON（server.error.include-message=never·reason 不落 body）；body 形制＝Accept 协商（浏览器 Whitelabel HTML/curl JSON·两者均 400 诚实）＝probe353 run2 取材课在册。btn_reset→hacReset :26-32 label「清空」verbatim。条件 2 字段＝aae002 预填当月 yyyyMM（page_init :11）＋aaa030 QS＝**承载形变申报**（旧 QuickSearch popup 550×200 三列〔QuickSearchConfig.xml :2986-2993 qs_aa03 verbatim：险金户头名称 aaa031 200px/社保账号 aaa032 150px/公积金账号 aaa033 150px·`FROM AA03 WHERE (aaa031 LIKE '%?%')` 包含形·defaultRowNumber 30〕→EP el-dialog「险金户头选择」640px＋显式检索键＝REQ-b073b826 aa03Store aaa031__like 包含形等价＋doSelectAa03Bz :13-19 setText(row.aaa031)→value=aaa030/显示=aaa031＋doClearAa03Bz :20-25→input @clear 承载）。「未检索到险金户头」warning＝新面承载文案（iwQSearch 349 先例形·如实申报）。
- **挂载形制**：hac＝硬编码 el-tab-pane（key/name="hac"·azba :2371 先例形）＝旧页无主网格无查询 REQ·三证齐备（12册 05-统计查询.md :151 §13 登记＋tj0z1Store.ds.js rowSetName T.TJ0Z1＋cont.js connect 5 条触发面实挂＝setInteraction 不适用 connect 即实挂）·**菜单序差异如实注记**（新面自定义面集中区与 azba 同区）；hac 非 TABS grids 键→`?tab=query&sub=hac` 深链接不适用（query.js :1673 st.grids[sub] guard）＝UI 子页签真点击激活（ui353 run1 课在册）。⑥死组不搬＝cont :15 aaa030_bz 取值注释死＋:23-24 tc9uStore_grid/grid_1 注释死（跨域死引用·kanA 在档）。
- **⭐T1.5 净发现①＝地板健康断言首验即命中实雷＋抬段**（seq_offset.sql 353 段·352 裁④ 成规首兑现）：seq_lineage353.sh FLOOR-HEALTH 段首拍 **[FAIL] seq_tc90_list_ikey next=141671 < tc90_list.ikey max=9866134**（同步族=wb_sync_log FULL 到港史 read=56729/夜三证）。写面两处活链（TdInfraCases.kt :437 nextval 单合同复制＋TdbpImportCases.kt :975 INSERT..SELECT nextval tdbp 导入批量）＝全域夹缝地雷（ikey 全域 0..986 万连续分布·即时雷区 [141671,300000] 已占 368 行）。键域考据三证（work/ddcp353/353_oracle_tc90list_probe.log·备份库 172.16.0.60 只读探针）：①旧 Hibernate generator＝SEQ_TC90_LIST_IKEY 独立序列（TC90_LIST.hbm.xml :13-14 实文·非 SEQ_SYS_BAZ002 共享域）；Oracle last_number=84373(cache=20)＝PG seq 爬行段 141670 已越过 Oracle 发号器现值＝双向夹缝带（Oracle 侧 [80000,200000] 已占 7159 行·未来爬行带与 PG 写面带在 141671+ 段重叠）；②高段 1..9870994＝历史混发域（ikey==TC90.atc900 同值 3605 行＝复制键证据·存量全集已同步＝PG 56896 行恰合·增量不再进）；③max(IKEY)=9870994 与 SEQ_SYS_BAZ002=9871707 贴合系**历史分布巧合非因果**（差点误判 baz002 域——hbm generator 实文定谳推翻·TC90_LIST 无触发器无列默认）。**抬 1e7 段定谳**＝避开爬行带（月数百级·爬到 1e7 需百年量级）＋避开封顶混发域（9870994）＋与 baz002 PG 段（5e7）不相交。抬段后 floor_health353.py 复拍 **18/18 ALL PASS**（353_floor_health_rerun.log·首拍 FAIL 史行在 353_seq_lineage.log 保留勿删）。防复发恒行兑现＝352 裁④「六绿申报增列 last_value≥表 max」本批起执行。
- **T5 双层实弹**：probe353 9/9（run3 权威·scripts/ddcp353/probe353.py·纯读面形制＝零夹具零 DELETE 循环＝零自产域如实申报〔319 先例〕·S0 tj0z1 census=6979/202611 前拍＋aa03=4＋AU0 基线＋SEQS snap·W1 /proc 注册面含 PRC_劳务派遣单位经营情况统计表〔零调用＝红线〕·W2a static 4a530736＝400 诚实〔run2 课：断言形改 status 400+status:400+path＝include-message=never〕·W2b unknown 支零 audit·W3 已分发支缺参 400 形制活证〔efe54027〕·W4 QS aa03 通路 totalCount=4 四列齐·W5 tj0z1 census 前后等零写不变式·S9 seq deltas 全零＋audit delta 全零〔全 GET 纯读面〕）＋ui353 10/10（run3·scripts/ddcp353/ui353.py·U0 真点击子页签「经营情况统计表(按单位)」→#pane-hac〔run1 课＝顶层菜单组非 role=tab＋sub=hac 深链接不适用〕·U1 业务年月 EP display 形 2026-12〔run2 课＝value-format=YYYYMM 系模型面·显示面 EP 默认 YYYY-MM＝nb 同形承载·六位真值面由 U4 URL 实证〕·U2 统计键空表单门真点拦截「请校验必录项目!」精确半角＋POST /proc delta=0＝红线零库写实锚·U3 QS 弹窗检索吉林→4 行→点首行→输入值=吉林省彩虹人才开发咨询服务有限公司·U4 查询键 CAP 捕 GET /wb/report-pilot/static?reportId=4a530736…&aae002=202612&aaa030=…&aae011=…＋iframe src 同串＋iframe body 400 呈现〔331 课轮询·三形兼容〕·U5 清空→年月回当月＋险金户清＋占位恰 1〔run2 课＝占位断言取 v-else 独有子串防 kv 头同子串二义〕·U6 红线不点腿＝统计键存在 enabled 不点击如实记·U12 零 pageerror·S9 tj0z1/aa03 前后等＋audit delta=0＋seq deltas 全零＋SWEEP 零自产域）。三重放全绿＝probe347 21/21＋probe349 12/12＋probe351 12/12（work/ddcp353 三 log·347 哨兵每批必重放）。
- **六绿谱系**＝seq_lineage353.sh 十二序列五 snap 包四 gate（smoke_fee283 46/0＋e2e_business＋e2e_import_sys＋api_coverage 全 PASS·frame 只进不退 PASS 零负·段级 deltas＝gate 自耗与 345-351 frame 同形非本批面·probe/ui 段 seq 自录互恰＝本批纯读面业务+audit 全零）＋**⭐FLOOR-HEALTH 段**（352 裁④ 首验＝PASS 15＋INVENTORY 2＋**FAIL 1＝净发现① 实锚**→抬段后复拍 18/18 ALL PASS＝353_floor_health_rerun.log）＋**三证**＝app51（PID 1336482＋jar mtime 2026-12-11 01:31:43＋Started 2026-12-11T01:36:46.057·work/ddcp353/353_runtime_three_proofs.log·jar 变更＝query.js static 资源→重建重启＝LaunchedURLClassLoader 恒行·重建史 app50→app51）。
- **恒行**：本批自产物＝零（纯读面零夹具零 DELETE 循环＝零自产域如实申报·319 纯读面合法形制）＋audit 行留痕不清场（probe/ui 全程 audit delta=0＝全 GET 纯读·如实）＋零真域写面（probe/ui 统计键零 /proc 调用＝红线裁量继承·写面唯一邻接＝净发现① setval 抬段非表数据）＋DDL 面＝零（铁律8 重灌域二态判定＝**有物理删 DELETE+INSERT 族定谳如实申报**〔jyqkTjb :786-788 DELETE 亲读＝TdStatCases.kt 在册·341 批验过〕——**重灌面列改造与否系裁件勿径改·候裁挂回执 354**·RCPQ_TEST/旧库零 DDL＝边界铁线）＋rainbowpq 仓零写（只读 sed/grep 亲读＋Oracle 备份库只读探针）＋零部署树写＋凭据零字面量（PGPASSWORD env 不入 git·Oracle 探针脚本连串带 ccrcpq/ccrc 落 work/ gitignore＝不入提交面）＋文案 verbatim 零杜撰（kanA 亲读实录 work/ddcp353/353_kanA_tdhac_src.log·「请校验必录项目!」/「统计成功!」/「清空」/qs_aa03 三列头全 verbatim·「未检索到险金户头」＝新面承载文案如实申报）＋seq 烧号如实账（本批纯读零烧号·floor 首拍废跑系只读）＋SX 同步面如实（TC90_LIST∈全量发现同步族三证在册）。
- **复测指引**：`python3 scripts/ddcp353/probe353.py`＋`python3 scripts/ddcp353/ui353.py`（自仓根·纯读面可复跑）＋`python3 scripts/ddcp353/floor_health353.py`（地板健康断言·352 裁④ 成规件）＋`bash scripts/ddcp353/seq_lineage353.sh`（tee work/ddcp353/353_seq_lineage.log）。

## ⑫ 实施备案（353 批·2026-12-11）

- 施工域＝I048 P3 单行摘池账面＋query.js hac 页签建面（产品面 1 文件）＋净发现① 抬段 seq_tc90_list_ikey（seq_offset.sql 353 段）＋floor_health353.py 成规件＋T4 册面随动。
- 单 353 预书四数＝(a) 158 恒/pending 53→52/已实施 105→106/池④41→40 强 4→3·池①6·池②1·池③3 恒/五段和 6+1+3+40+2=52——实施后册面恰合（353_v3_checks＋353_final_count_check 机械断言背书）。
- 发号抬段先查兑现＝单 353 预书「本批预期无新激活序列面」**落空＝净发现① 实锚一条**（seq_tc90_list_ikey 系既有写面序列地板落后·非新激活面·如实申报）。
- ledger 链：.pre 期望＝97c2d759（==351 批 .post 精确等·开工亲算）＋.post(working) committed 后双等复核＋trajectory 双实拍 HEAD 四数锚。
"""
tc2 = tc.rstrip("\n") + "\n" + append
print(f"[OK] R15 册 §⑪/§⑫ append ({len(append)} chars)")

g.write_text(t, encoding="utf-8")
z.write_text(tz, encoding="utf-8")
c.write_text(tc2, encoding="utf-8")
print("== t4_apply done: 04-gap 12 处＋00-总表 2 处＋册双新节")
