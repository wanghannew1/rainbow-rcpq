#!/usr/bin/env python3
# 355 批 T4 册面机械施加(347/349/351/353 先例形·每替换 count==1 断言·勿删史)
import pathlib

GAP = pathlib.Path("docs/ui-parity/04-gap-总清册.md")
ZB = pathlib.Path("docs/ui-parity/00-总表.md")
CE = pathlib.Path("docs/ui-parity/I122-tdcaw.md")

R356 = "铁律8 原生＝删除 aae100→'0' 逻辑删＝零列改造零 DDL 零网关拦截〔通用 POJO update 通道直落 UpdateExecutor＝tc06Store 无专用路由·vs 337/345/349 专用拦截路由架构对照〕"

def apply(path, reps):
    s = path.read_text(encoding="utf-8")
    for i, (old, new) in enumerate(reps):
        n = s.count(old)
        assert n == 1, f"[{path.name}] rep#{i} count={n} (expect 1): {old[:60]}..."
        s = s.replace(old, new)
    path.write_text(s, encoding="utf-8")
    print(f"[OK] {path.name}: {len(reps)} replacements")

# ── 04-gap-总清册.md（11 处）──
apply(GAP, [
    # 1. §二节头
    ("### I122-tdcaw（2 行：(a) 1＋已实施候验 1〔299 批 P7 摘池·回执 300〕；197 批立档）",
     "### I122-tdcaw（2 行：已实施候验 2〔299 批 P7 摘池·回执 300〕〔**355 批 P6 摘池·回执 356＝tab1 登记表单面全件**〔" + R356 + "＋双快查承载形变＝popup→el-dialog＋显式检索键＝349/353 先例形·probe355 16/16＋ui355 12/12·单 355 预期恰合〕；197 批立档）"),
    # 2. P6 行 类 cell＋池列 cell（组合锚保唯一）
    ("I122 ③.9 P6 | (a) | 界面件池·强件 |",
     "I122 ③.9 P6 | (a)→**已实施候验**（355 批回执 356：special.js b06 登记面真接〔btn_add/btn_save/jsid_del 3 键＋qs_1/qs_aac002 双快查承载形变〔popup→el-dialog＋显式检索键＝349/353 先例形·空结果「未检索到已保存的特殊情况信息」/「未检索到人员信息」新面承载文案如实申报〕＋23 字段整域＋保存置标 atc06z='0'/aae100='1'＋删除 aae100→'0'＝" + R356 + "＋六门文案 verbatim〔必录「请校验必录项!」半角 :120/「保存成功！」全角 :117/「删除成功！」:143/「无可操作数据！」:129/confirm「此操作不能回退，是否确认删除该条数据?」半角问号 :145-147/「新登记」hint〕＋qs_aac002 十字段带回＝qsSelectAac002 :52-62 等价＋码表 8 族 ATC061/ATB90S/ATC062-067 白名单扩＋lxOpts 拆形＝query.js :383 同形＋⑥死组 doCheckBujiao 死参 aae001 blur 即 ReferenceError 申报不搬＝kanA【A】cont.js :83 实锚·probe355 16/16＋ui355 12/12 双层实弹〕） | 状态：已实施候验（摘池注记·与 P7 同宿主 tc06·登记面池） |"),
    # 3. §三(a) 行头部 355 bracket 前插
    ("**158**〔**353 批 -1 实施摘池不动总数（判例形·299 先例·唯勘正/结案动总数·本批系实施）＝pending 53→52·已实施 105→106＝「tdhac 消费面＋写键整域批」＝I048 P3 单行强件摘池",
     "**158**〔**355 批 -1 实施摘池不动总数（判例形·299 先例·唯勘正/结案动总数·本批系实施）＝pending 52→51·已实施 106→107＝「TC06 tab1 登记表单面全件批」＝I122 P6 单行强件摘池〔" + R356 + "＋seq_tc06_atc060 地板健康首拍 PASS＝next=10000191>max=10000190 零抬段需求〔343 批已抬 1e7 段·352 裁④ 成规随批〕＋双快查承载形变申报＋⑥死组 doCheckBujiao 申报不搬＝kanA【A】:83 实锚·probe355 16/16＋ui355 12/12 双层实弹·回执 356〕**〕〔**353 批 -1 实施摘池不动总数（判例形·299 先例·唯勘正/结案动总数·本批系实施）＝pending 53→52·已实施 105→106＝「tdhac 消费面＋写键整域批」＝I048 P3 单行强件摘池"),
    # 4. §三(a) 界面件池活头
    ("界面件池 40〔**353 批 -1 实施摘池＝41→40＝一行强件＝I048 P3（红线裁量继承",
     "界面件池 39〔**355 批 -1 实施摘池＝40→39＝一行强件＝I122 P6（" + R356 + "·probe355 16/16＋ui355 12/12·回执 356）**〔**353 批 -1 实施摘池＝41→40＝一行强件＝I048 P3（红线裁量继承"),
    # 5. §三(a) 五段和串头部数字更新＋355 bracket 前插
    ("〔五段和=报表引擎池 6＋查询面池 1＋后端过程池 3＋界面件池 40＋铁律8 节 2＝52＝pending（**349 批",
     "〔**355 批 -1 一步到位＝52→51·界面件池 40→39＝I122 P6 单行强件摘池＝「TC06 tab1 登记表单面全件批」·" + R356 + "·probe355 16/16＋ui355 12/12·回执 356**〕〔五段和=报表引擎池 6＋查询面池 1＋后端过程池 3＋界面件池 39＋铁律8 节 2＝51＝pending（**349 批"),
    # 6. §三(a) 铁律8 分池活头
    ("铁律8 节 2＝52〔**353 批 -1 一步到位＝53→52·界面件池 41→40＝I048 P",
     "铁律8 节 2＝51〔**355 批 -1 一步到位＝52→51·界面件池 40→39＝I122 P6 单行强件摘池＝「TC06 tab1 登记表单面全件批」（" + R356 + "·probe355 16/16＋ui355 12/12·回执 356）**〔**353 批 -1 一步到位＝53→52·界面件池 41→40＝I048 P"),
    # 7. §四 headline
    ("## 四 分池排波（a 类 52 pending 行）〔**353 批 -1 实施摘池＝53→52＝「tdhac 消费面＋写键整域批」＝I048 P3 单行强件摘池〔已实施 105→106·(a) 158 恒＝实施摘池不动总数（判例形·299 先例）·红线裁量继承",
     "## 四 分池排波（a 类 51 pending 行）〔**355 批 -1 实施摘池＝52→51＝「TC06 tab1 登记表单面全件批」＝I122 P6 单行强件摘池〔已实施 106→107·(a) 158 恒＝实施摘池不动总数（判例形·299 先例）·" + R356 + "·probe355 16/16＋ui355 12/12 双层实弹·回执 356〕**〔**353 批 -1 实施摘池＝53→52＝「tdhac 消费面＋写键整域批」＝I048 P3 单行强件摘池〔已实施 105→106·(a) 158 恒＝实施摘池不动总数（判例形·299 先例）·红线裁量继承"),
    # 8. 池④节头
    ("### 池④ 界面件池（40 行〔**353 批 -1 实施摘池＝41→40＝「tdhac 消费面＋写键整域批」＝I048 P3 单行强件（强 4→3·红线裁量继承",
     "### 池④ 界面件池（39 行〔**355 批 -1 实施摘池＝40→39＝「TC06 tab1 登记表单面全件批」＝I122 P6 单行强件（强 3→2·" + R356 + "·probe355 16/16＋ui355 12/12·回执 356）**〔**353 批 -1 实施摘池＝41→40＝「tdhac 消费面＋写键整域批」＝I048 P3 单行强件（强 4→3·红线裁量继承"),
    # 9. 强件 bullet（bullet 头 6 系 349 补钉后 351/353 两轮漏随陈旧值·本批勘正并如实记）
    ("- **强件（6·**353 批 -1 实施摘池＝一行强件＝I048 P3〔强 4→3·红线裁量继承",
     "- **强件（2·**355 批 -1 实施摘池＝一行强件＝I122 P6〔强 3→2·" + R356 + "·probe355 16/16＋ui355 12/12·回执 356〕**〔bullet 头勘正＝「6」系 349 批补钉(7→6)后 351/353 两轮漏随陈旧值·实值链＝4(351)→3(353)→2(355)·本批随动并申报＝246 验收 11 固定落点教义〕·**353 批 -1 实施摘池＝一行强件＝I048 P3〔强 4→3·红线裁量继承"),
    # 10. 合计行
    ("**强 3＋弱 37＋未标 0＝40 行**〔**353 批 -1 实施摘池＝一行强件＝I048 P3〔强 4→3·池④ 41→40·五段和 6+1+3+40+2=52 互恰·红线裁量继承",
     "**强 2＋弱 37＋未标 0＝39 行**〔**355 批 -1 实施摘池＝一行强件＝I122 P6〔强 3→2·池④ 40→39·五段和 6+1+3+39+2=51 互恰·" + R356 + "·probe355 16/16＋ui355 12/12·回执 356〕**〔**353 批 -1 实施摘池＝一行强件＝I048 P3〔强 4→3·池④ 41→40·五段和 6+1+3+40+2=52 互恰·红线裁量继承"),
    # 11. §六 I122 行（P7 摘池 299 批 §六漏随补钉一并如实记）
    ("| I122 | 2（197 批立档） | 2 | — |",
     "| I122 | 2（197 批立档） | 1〔**355 批 P6 实施摘池·回执 356**〕〔299 批 P7 摘池·回执 300·本格 299 漏随补钉如实记〕 | — |"),
])

# ── 00-总表.md（1 处）──
apply(ZB, [
    ("已接（导入链五件全=special.js tc06+两 proc 直映+e2e 实弹；④2 真缺口=tab1 登记表单面+tab2 导入查询面，见 I122 ③.9）",
     "已接（导入链五件全=special.js tc06+两 proc 直映+e2e 实弹；④2 真缺口=tab1 登记表单面+tab2 导入查询面，见 I122 ③.9）〔**355 批 P6 tab1 登记面兑现=special.js b06 3 键+双快查+23 字段+保存置标+铁律8 原生 aae100 逻辑删零列改造·probe355 16/16+ui355 12/12·回执 356**〕〔P7 已兑现=299 批回执 300〕"),
])

# ── I122-tdcaw.md 册尾 append 双新节 ──
appendix = """
## 九 ③.9 P6 兑现〔355 批·回执 356〕

**P6 tab1 登记表单面全件摘池＝已实施候验**〔池④ 40→39·强 3→2·(a) 158 恒＝实施摘池不动总数判例形·pending 52→51·已实施 106→107〕：

1. **T1 双端落地**：special.js b06 登记面＝3 键（btn_add 新增/btn_save 保存/jsid_del 删除）＋qs_1/qs_aac002 双快查＋23 字段整域（公民身份号码 readonly/姓名 readonly/异动原因 ATC061 required/险金户头名称 readonly/单位名称 readonly/结算单元名称 readonly/公积金比例（%）〔全角括号〕ATB90S/业务年月 required/六险异动情况 ATC062-067/六截止年月 atc06a-f/调整后养老·失业缴费基数/备注＝JSP :27-210 desc verbatim 亲读实录 work/ddcp355/355_kanA_tdcaw_src.log【B】段）；保存置标 atc06z='0'/aae100='1'＝doSave :105-122 等价；删除 aae100→'0' 逻辑删＝doDel :125-147 等价。
2. **铁律8 原生申报**（=本批架构定谳）：tc06Store REQ bean＝LemisBusinessMgrPoJo 无专用网关路由→InteractionGatewayController 默认 dispatcher 直落 UpdateExecutor——new 支 persist 发号（TC06.kt @Id @GeneratedValue(SEQUENCE,"SEQ_TC06_ATC060")·generatedPks 回传）/modified 支部分列 UPDATE（未带列不动＝253 课形制）/删除＝aae100→'0' 通用通道零拦截——**零列改造零 DDL 零网关拦截**，vs 337（tb90/91/92）/345（ac01）/349（tc40）需专用拦截路由＋bae_void 加列成架构对照（旧侧 aae100 本系逻辑删标记＝铁律8 原生形态）。
3. **六门文案 verbatim**（kanA【A】cont.js 亲读）：必录门「请校验必录项!」:120 半角叹号（与 353 hac「请校验必录项目!」不同 quirk 如实记）/「保存成功！」:117 全角/「删除成功！」:143/「无可操作数据！」:129（isNew 态删除门＝NEWMODIFIED 判定）/confirm title「提示信息」message「此操作不能回退，是否确认删除该条数据？」:145-147 半角问号/doAdd 后「新登记」hint。
4. **双快查承载形变申报**（349/353 先例形）：qs_1 已保存检索（旧 popup 400×200 三列·sql=(aac002 LIKE or aac003 LIKE) and @value＋fixed aae100/atc06z＋defaultRowNumber 30＝【C】段）→EP el-dialog 620px＋显式检索键＋__f0/__f1 like＋__join=or＋__fx fixed＝QueryExecutor 精确等价；qs_aac002 捞人（旧 popup 700×200 四列·sql=(aac002 LIKE or aac003 LIKE) order by atc900 asc＝【D】段）→EP el-dialog 760px＋十字段带回＝qsSelectAac002 :52-62 逐列等价；空结果「未检索到已保存的特殊情况信息」/「未检索到人员信息」＝新面承载文案如实申报非旧文冒充。
5. **码表 8 族**：ATC061/ATB90S/ATC062/ATC063/ATC064/ATC065/ATC066/ATC067 白名单扩（WorkbenchController＝aa10 值域实拍随注：ATC061 7/ATB90S 3〔12:12/12:7/7:7 冒号值无横线＝lxOpts 整串 v 兼容·varchar(20) 宽裕〕/ATC062-066 各 3/ATC067 4）；lxOpts 拆形＝query.js :383 同形本地副本。
6. **⑥死组申报不搬**：doCheckBujiao :83 死参 aae001（旧 blur 即抛 ReferenceError＝死支）＝kanA【A】:83 实锚如实记勿移植（册 §2.3 静态三证互恰）。
7. **seq 发号抬段先查结案**：seq_tc06_atc060=10000190≥tc06.atc060 max=10000190（probe S0-FH 首拍）——343 批全量 seq_offset 已抬 1e7 段＝**零抬段需求**；六绿 FLOOR-HEALTH 段 MAP 增 seq_tc06_atc060（352 裁④ 成规随批·17 PASS+2 INVENTORY+0 FAIL）。

## 十 实施备案〔355 批〕

**双层实弹**：probe355 16/16（run2 权威·带 900035700-749 与 ui 子带 750-799 互斥·W1-new 发号 10000191≥1e7＋W2-mod 部分列＋W3-del 逻辑删＋W3n-neg 通用执行器 0 行无 updated 键取材课＋OR 检索/捞人/codes/EQ 三断/AU+4/S9 账平）；ui355 12/12（run13 权威·真点击双层＝顶层菜单组「专项登记导入」→子页签「特殊情况(22列)」→#pane-tc06·U1 门半角 verbatim＋U2 捞人十字段＋U4 夹具载入＋U5 保存落库＋U6 删除逻辑删＋U7 NEWMODIFIED 门＋U8 码表+新增清空＋U12 零 pageerror＋S9 SWEEP 全零）。三重放全绿＝probe347 21/21＋probe349 12/12＋probe353 9/9。六绿＝seq_lineage355.sh 四 gate（smoke283 46/0+e2eB 24/24+e2eI 113/113+coverage 全 PASS·frame 只进不退零负）＋FLOOR-HEALTH。三证＝app52（PID 1350563＋jar mtime 03:07:43＋Started 03:07:51.220·重建史 app51→app52＝special.js b06-form class 入 jar·LaunchedURLClassLoader 恒行·work/ddcp355/355_runtime_three_proofs.log）。

**取材课**（废跑谱系如实＝ui run1-13＋probe run1 两废）：①psql INSERT..RETURNING 回两行（值+标签行）→splitlines()[0]（run1）②strict-mode「保存」子串双命中→get_by_role exact=True 8 处（run2）③子页签 label 系拼接形「特殊情况(22列)」非短名（run3）④**patch 手术课＝python replace 把 .click() 挤进注释内＝页签从未点击**（run4-6 三废跑·二分脚本全过定谳·patch 后必须核实文语法）⑤EP el-select 裸 input 被 placeholder span 拦→点 .el-select__wrapper（run7）⑥**同 label 双 form-item 课＝查询面(P7)与登记面同 label（公民身份号码/姓名/异动原因）→pane 级 filter first 命中 DOM 序在前的查询面空 input**→登记 el-form class="b06-form" 限定作用域（run8·五轮 debug 定谳）⑦filter(has=re.Pattern) 语法错＝has 须 Locator·正则须 has_text（run9）⑧**EP form-item 全文本含 placeholder span「请选择」→^异动原因$ 不匹配→label 嵌套形 filter(has=locator(.el-form-item__label))＝pane_input 同形**（run10·315 课同族）⑨S9 psql() 单参被传 2＋EP dropdown teleport body 隐藏面板全在 DOM→n90s=5368 假象→:visible scope（run11·331 课族）⑩**UI 通道 audit aae011=␀（前端 body 无 aae011·345 批先例形）→AU1 锚 action 精确值非 aae011=jiaq**（run12·probe 通道显式带/ui 通道不带两形分记）⑪aa10 实列 aaa100/aaa102/aaa103 非猜（353 课再现）。probe 课：EQ2 基线须计 W1 新增行（run1）/EQ3 psql 回 str "1" int 比较（run1）。

**恒行**：本批自产物＝probe/ui 夹具行（tc06 atc060 显式 9e8 键域零序列消耗·S0 带定界重入自清＋S9 终清＋SWEEP 全零·两子带互斥）＋audit 行留痕不清场（probe+4/ui+2 如实累计·UI 通道 aae011=␀ 如实）＋零真域写面（写面全经前端同款 /interaction 通道＋ui 真点击）＋**DDL 面＝零**（铁律8 原生＝旧 aae100 本系逻辑删标记＝「本腿无列改造需求」如实申报）＋RCPQ_TEST/旧库零 DDL＝边界铁线＋rainbowpq 仓零写＋零部署树写＋凭据零字面量＋文案 verbatim 零杜撰（六门文案全 kanA 亲读实录）＋seq 烧号如实账（probe W3n 负支零烧号·废跑零残）＋SX 同步面如实（TC06∈同步族＝PG 自建 1e7 段行 UPSERT 零触碰·FULL=UPSERT 非 DELETE+INSERT）。

**复测指引**：python3 scripts/ddcp355/probe355.py＋ui355.py（对 app52+）；seq_lineage355.sh 六绿可复跑；wb_audit_log 段内锚 action='interaction:REQ-tdcaw_cont-tc06Store-S'。
"""
s = CE.read_text(encoding="utf-8")
assert "## 九 ③.9 P6 兑现" not in s, "册已含九节＝重复施加防"
CE.write_text(s + appendix, encoding="utf-8")
print(f"[OK] {CE.name}: appendix +{len(appendix.splitlines())} lines")
print("== t4_apply355 ALL DONE")
