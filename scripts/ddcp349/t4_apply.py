# -*- coding: utf-8 -*-
"""349 批 T4 册面机械施加(345/347 t4_apply 同形): 每处替换 count==1 断言·勿删史(bracket 前置追加)
04-gap 10 处 + 00-总表 1 处 + I063-tdiw.md 4 处"""
import pathlib

ROOT = pathlib.Path("/home/ubuntu/github/rainbow-rcpq")
GAP = ROOT / "docs/ui-parity/04-gap-总清册.md"
ZB = ROOT / "docs/ui-parity/00-总表.md"
CE = ROOT / "docs/ui-parity/I063-tdiw.md"

R349 = ("铁律8 TC40 bae_void 列改造随批＝337/345 先例形·发号抬段 seq_tc40_atc400 1e7＝净发现·"
        "probe349 12/12＋ui349 13/13·回执 350")

def apply(path, pairs):
    txt = path.read_text(encoding="utf-8")
    for i, (old, new) in enumerate(pairs):
        n = txt.count(old)
        assert n == 1, f"{path.name} pair#{i} count={n} (预期 1): {old[:70]}…"
        txt = txt.replace(old, new)
    path.write_text(txt, encoding="utf-8")
    print(f"{path.name}: {len(pairs)} 处施加 OK")

# ── 04-gap-总清册.md 10 处 ──
apply(GAP, [
    # 1 §一 I063 判定 cell 兑现 bracket(count cell 立档 2 不动=I065 先例形)
    ("〔doDel :96「请选择一条到账信息！」＋弹窗 TitlePane「到账信息」〕） | 2 |",
     "〔doDel :96「请选择一条到账信息！」＋弹窗 TitlePane「到账信息」〕；**349 批 兑现＝P3 写腿三键＋弹窗腿整域摘池＝已实施候验（"
     + R349 + "）**） | 2 |"),
    # 2 §二 I063-tdiw 节头 bracket
    ("### I063-tdiw（2 行，全 a；227 批立档·R200 判词域=查询腿三锚全恰合；",
     "### I063-tdiw（2 行，全 a〔**349 批 -1＝P3 强件摘池＝已实施候验 1·余 (a) 1＝P4 弱·回执 350**〕；227 批立档·R200 判词域=查询腿三锚全恰合；"),
    # 3 §二 P3 行 cell4 (a)→已实施候验 + cell5 池→摘池
    ("四码三备一用→池④强］ | I063 ③.9 P3 | (a) | 界面件池（强） |",
     "四码三备一用→池④强］ | I063 ③.9 P3 | (a)→**已实施候验**（349 批 P3 摘池·回执 350：REQ-0b280d12 保存链＋REQ-26f2b364 弹窗 M 载入"
     "＋REQ-3e6e79c3 删除腿＝TdiwCases.deleteTc40Logical 逻辑删＋网关 tc40 拦截·计数如实＝UPDATE 实际命中行〔345 W1n 先例〕＋"
     + R349 + "） | 界面件池→摘池（349 批实施·回执 350） |"),
    # 4 §三(a) 行首 349 bracket 前置
    ("| (a) 待补 | **158**〔**347 批 -1 实施摘池不动总数",
     "| (a) 待补 | **158**〔**349 批 -1 实施摘池不动总数（299 先例·337/335/345/347 同形·唯勘正/结案动总数·本批系实施）＝pending 57→56·"
     "已实施 101→102＝波 C「tdiw 补缴写腿批」＝I063 P3 tdiw 写腿三键＋弹窗腿整域摘池〔" + R349 + "·单 349 预期恰合〕**〕〔**347 批 -1 实施摘池不动总数"),
    # 5 §三(a) 分池头 43→42·57→56 + 349 一步到位 bracket 前置
    ("｜铁律8 节 2＝57〔五段和=报表引擎池 6＋查询面池 1＋后端过程池 5＋界面件池 43＋铁律8 节 2＝57＝pending（**347 批 -1 一步到位＝58→57·界面件池 44→43·probe347 21/21＋ui347 17/17·回执 348**）",
     "｜铁律8 节 2＝56〔五段和=报表引擎池 6＋查询面池 1＋后端过程池 5＋界面件池 42＋铁律8 节 2＝56＝pending（**349 批 -1 一步到位＝57→56·界面件池 43→42·"
     + R349 + "**）（**347 批 -1 一步到位＝58→57·界面件池 44→43·probe347 21/21＋ui347 17/17·回执 348**）"),
    # 6 §四 headline 57→56 + 349 bracket 前置(已实施 101→102 合法位 1)
    ("## 四 分池排波（a 类 57 pending 行）〔**347 批 -1 实施摘池＝58→57＝波 B",
     "## 四 分池排波（a 类 56 pending 行）〔**349 批 -1 实施摘池＝57→56＝波 C「tdiw 补缴写腿批」＝I063 P3 tdiw 写腿三键＋弹窗腿整域"
     "〔已实施 101→102·(a) 158 恒＝实施摘池不动总数（299 先例·337/335/345/347 同形）·" + R349 + "〕**〕〔**347 批 -1 实施摘池＝58→57＝波 B"),
    # 7 池④节头 43→42 + 349 bracket 前置
    ("### 池④ 界面件池（43 行〔**347 批 -1 实施摘池＝44→43＝波 B",
     "### 池④ 界面件池（42 行〔**349 批 -1 实施摘池＝43→42＝波 C「tdiw 补缴写腿批」＝I063 P3 tdiw 写腿三键＋弹窗腿整域"
     "（强 6→5·弱 37 恒·未标 0 恒·" + R349 + "）**〔**347 批 -1 实施摘池＝44→43＝波 B"),
    # 8 强件 bullet 头 7→6(含 347 漏随补钉如实记)
    ("- **强件（7·**345 批",
     "- **强件（6·**349 批 -1 实施摘池＝波 C 一行强件＝I063 P3〔强 6→5·回执 350·347 批强 7→6 漏随本 bullet 补钉如实记＝347 池④节头 bracket 已载〕**·**345 批"),
    # 9 强/弱合计行 43→42 + 349 bracket 前置(五段和 56 串)
    ("：**强 6＋弱 37＋未标 0＝43 行**〔**347 批 -1 实施摘池＝波 B 一行强件＝I065 P3",
     "：**强 5＋弱 37＋未标 0＝42 行**〔**349 批 -1 实施摘池＝波 C 一行强件＝I063 P3〔强 6→5·池④ 43→42·五段和 6+1+5+42+2=56 互恰·"
     "probe349 12/12＋ui349 13/13·回执 350〕**〔**347 批 -1 实施摘池＝波 B 一行强件＝I065 P3"),
    # 10 §六 I063 count cell 2→1 降档 bracket
    ("·⑥死组申报不占行〔4 注释死＋atb976_flag 未定义死分支〕） | 2 | 227 批自源随立档补列（同纪律） |",
     "·⑥死组申报不占行〔4 注释死＋atb976_flag 未定义死分支〕） | 1〔**349 批 -1＝P3 实施摘池·回执 350**〕 | 227 批自源随立档补列（同纪律） |"),
])

# ── 00-总表.md 1 处(I063 cell 兑现 bracket·I065 347 同形) ──
apply(ZB, [
    ("写腿三键＋弹窗＋导出未迁④P3＋④P4·227 批立档）〔原判定「码注×1」系判定依据面误记·q 键系真实配置〕 | 结合部 | [I063-tdiw](I063-tdiw.md) | R200 |",
     "写腿三键＋弹窗＋导出未迁④P3＋④P4·227 批立档）〔原判定「码注×1」系判定依据面误记·q 键系真实配置〕〔**349 批 兑现＝P3 写腿三键＋弹窗腿整域摘池＝已实施候验（"
     + R349 + "）**〕 | 结合部 | [I063-tdiw](I063-tdiw.md) | R200 |"),
])

# ── I063-tdiw.md 4 处(§③尾 bracket+§⑦ P3 池 cell+§⑪/§⑫ 双新节) ──
ce_text = CE.read_text(encoding="utf-8")
pairs_ce = [
    # §③ 尾 兑现 bracket(四码三备一用→三写码全转消费)
    ("＝**四码三备一用如实记**。",
     "＝**四码三备一用如实记**。〔**349 批 兑现＝写腿三键＋弹窗腿整域已接＝三写码全转消费（REQ-0b280d12 保存链 iwSave＋REQ-26f2b364 弹窗 M 载入"
     "＋REQ-3e6e79c3 删除腿网关拦截＝TdiwCases.deleteTc40Logical 逻辑删·四码三备一用→四码全消费·铁律8 TC40 bae_void 列改造随批＝337/345 先例形·"
     "发号抬段 seq_tc40_atc400 1e7＝净发现·probe349 12/12＋ui349 13/13·回执 350）**〕"),
    # §⑦ P3 池 cell 摘池 bracket
    ("| ④P3（强） | 界面件池 | **写腿三键＋弹窗腿整域未迁**",
     "| ④P3（强） | 界面件池〔**349 批 P3 实施摘池＝已实施候验·回执 350**〕 | **写腿三键＋弹窗腿整域未迁**"),
]
for old, new in pairs_ce:
    n = ce_text.count(old)
    assert n == 1, f"I063-tdiw.md count={n}: {old[:60]}…"
    ce_text = ce_text.replace(old, new)

SEC1112 = """

## ⑪ 349 批 P3 兑现（写腿三键＋弹窗腿整域摘池·回执 350）

- **T1 落地面**（query.js iw 页签·app50）：三写键接线＝新增 iwAdd（弹窗「补缴信息新增」flag A）＋修改 iwMod（「补缴信息修改」flag M·单选门「请选择一条补缴信息！」:73 verbatim）＋删除 iwDel（confirm「请确认是否删除此条数据。」:79 verbatim→REQ-3e6e79c3 deleted 行→网关 tc40Store 拦截＝TdiwCases.deleteTc40Logical 逻辑删→「保存成功」:87 无句号 verbatim→重查）；弹窗 16 字段整域＝QS 检索选人区（iwPick 隐藏列 atc900/aac001/atb930/931/900 映射＝旧 qsSelectAac002 copyFrom tc90→tc40 all/all 等价）＋IW_EDIT 九可编辑件（atc401-408＋aae013＝kanA【4】控件形制实锚：plain div 无 meta readonly=可编辑）＋只读六件（atc409 合计/aac003/aac004/aab004/aae019/aae036/aae020 meta readonly:'true'）＋iwSum 合计联动（atc405-408 四 onChange→atc409=旧 xmChange :34-40 语义·atc401 基数不联动）＋iwSave REQ-0b280d12（isNew 服务端 seq 发号 atc400≥1e7/modified 整行回存两支·「保存成功。」:74 带句号 verbatim·弹窗不关=旧同款）＋M 支 REQ-26f2b364 载入（旧 :15 等价）。QS 形变申报：旧=aac002 字段内嵌 QuickSearch 弹选（dialog jsp meta configId=tc90_2）→新=弹窗顶部检索选人区（承载形变·行为等价=检索→选行→带入）候追认；空选门「请选择一条到账信息！」:97 与 doMod 门文案不统一＝旧面真实差异 verbatim 不改写如实申报。
- **T2 铁律8 判定（二态申报制兑现）**：TC40 物理删 javap 链全程亲读（REQ-3e6e79c3 基类 LemisBusinessMgr.update→HibernatePojoMgr→PojoList.deletePojo→HibernateTemplate.delete＝物理 SQL DELETE·javap 实录 work/ddcp349/349_LemisBusinessMgr_javap.txt 等）→判定=有物理删→列改造随批：DDL tc40 bae_void（NOT NULL DEFAULT '0'·scripts/ddcp349/349_ddl_tc40_bae_void.sql·仅 rainbow_rcpq）＋xa-metadata tc40Store/tc40Store_1 追加列＋网关拦截路由＋iw 主网格查询 bae_void='0' 固定过滤（QueryExecutor fixed）；同步面 UPSERT 列交集不含 bae_void→夜间同步不复位（337 tb90 族同判）；等价面三断 probe 实证（查询不见/物理 COUNT 不减/值域 '1'）。
- **净发现＝发号抬段**：seq_tc40_atc400 同步键域（probe349 S0 实拍序列值 2 千万内 1e7 以下域）→抬段 1e7（scripts/db/seq_offset.sql 349 段·347 净③先例形·不回落教义 305 勘A）；probe349 W1 generatedPk≥1e7 断言=活钉。

## ⑫ 349 批实施备案（T2 双层＋六绿＋三证＋取材课·复测指引）

- **T2 双层实弹**：probe349 12/12（run7 权威·scripts/ddcp349/probe349.py·带 900034900-999 与 347/345/341 各带互斥·S0 带定界重入自清＋夹具 FX1/2/3 显式 9e8 键零序列消耗＋SEQS snap＋AU0=max(id) 基线；W1 新增行 generatedPk≥1e7＋bae_void='0'＋aae011=jiaq·W3 修改 atc405 落行·W3n 负支零写·W4 删除腿=逻辑删 EQ 两行·EQ-post cnt==基线+1 AND 被删行 fx23='2'·AU audit Δ=5 逐 POST 留痕·S9 SWEEP 零＋seq 账平 tc40+1/audit+5）＋ui349 13/13（run6·playwright 真点击：U0 真点击顶层页签〔345 课深链接 sub 静默 no-op〕＋U1 双门 verbatim 零 POST＋U2 新增弹窗 QS 检索选人带入＋U3 保存链 isNew body 无 atc400＋服务端发号 10000009＋合计联动 123.45＋「保存成功。」＋U4 修改腿 title 当场拍＋66.66 落行＋U5 删除腿 confirm→逻辑删 EQ1 滤后 0 行＋EQ2 COUNT=4＋EQ3 bae_void=1＋「保存成功」无句号＋U12 零 pageerror＋S9 seq 账平+1/audit+3；CAP hook=Request 本体 r.method＋post_data JSON=345 课）＋三重放全绿（probe347 21/21＋probe345 16/16＋probe341 26/26·work/ddcp349/349_replay_*.log）。
- **六绿谱系**：seq_lineage349.sh 十二序列五 snap 包四 gate 全绿（smoke_fee283 46/0＋e2e_business 24/24＋e2e_import_sys 113/113＋api_coverage 全 PASS＋frame 只进不退 PASS 零负·段级 deltas audit +8/+15/+62/+17=gate 自耗与 345/337/347 frame 同形非本批面·probe/ui 段 seq 自录互恰：probe349=tc40+1/audit+5·ui349=tc40+1/audit+3·本批新入册写面序列 seq_tc40_atc400 不在 frame canonical 集内=段级自录如实注记）。
- **三证**：app50 PID 1321321＋jar mtime 23:40＋Started 2026-12-10T23:40:46.579（work/ddcp349/349_runtime_three_proofs.log·重建史 app46→47(写腿编码)→48(模板引号修)→49(IW_MONEY return 修)→50(IW_EDIT 形制修)=jar 重建后重启进程 LaunchedURLClassLoader 恒行）。
- **取材课九件**（probe/ui 五连败真因全录·后继批次防复发）：①**URL 双前缀**＝qurl() 已含 BASE 而 get()/post() 再拼 BASE→netloc='127.0.0.1:8080http:'→getaddrinfo ENOTFOUND 四连炸（环境 DNS 假象·炸点 debug-print URL repr 定谳）→get/post 全 URL 语义；②**Vue 模板属性裸双引号**＝wb-dsf-tip note 属性内 dialogData{flag:"A"} 裸双引号→HTML 属性提前截断→Vue 运行时模板编译 new Function SyntaxError→整页零渲染（node --check 过=JS 语法与模板语法两回事·浏览器内 Vue.compile 分段二分定谳）→内层改单引号；③**323 课 setup return 再现×2**＝IW_MONEY/IW_EDIT 模板引用未进 setup return→undefined.includes→表单子树静默不渲染（console warning 非 pageerror）；④**IW_EDIT 形制定谳**＝kanA【4】回源实文：plain div 无 meta readonly=可编辑八件＋aae013·meta readonly:'true'=只读六件·首版 IW_MONEY 四件=联动输入位非可编辑全集；⑤**闸3 id 基线**＝count 基线当 id 阈值→明细显示错→AU0=max(id)；⑥**EQ2 基线时点**＝W1 前拍照→合法新增污染→改断言 cnt==基线+1 AND 被删行值域精断；⑦**S dict bool 化**＝真值链尾返回字符串混入 S→sum TypeError→check 内 bool(ok)；⑧**列表差同码 dedup**＝[x not in snapshot] 对同码多次 POST 误吞（U4 REQ-0b280d12 与 U3 同串）→len 计数差；⑨**EP toast 3 秒栈存＋locator 惰性求值**＝U4 残留「保存成功。」被 U5 .first 误抓（iwDel 实写无句号 verbatim 在册=产品面无恙）→先 detached 排空再断言精确文本＋title count 须弹窗开时当场拍（check 时已关=恒 0）。
- **恒行**：本批自产物=probe/ui 测试夹具行（tc40 atc400 显式 9e8 键域零序列消耗＋S0 带定界重入自清＋S9 终清＋SWEEP 全零盘档·用毕即清）＋audit 行留痕不清场（probe+5/ui+3 如实累计）＋零真域写面（写面全经前端同款 /proc＋/interaction 通道＋ui 真点击·夹具 tc90 悬空 atc900 隔离）＋DDL 面=仅 rainbow_rcpq tc40 bae_void 加列（RCPQ_TEST/旧库零 DDL=边界铁线）＋rainbowpq 仓零写＋零部署树写＋凭据零字面量（PGPASSWORD env 不入 git）＋文案 verbatim 零杜撰（七门文案全 kanA 亲读实录在册）＋seq 烧号如实账（run5 约束回滚 attempt 烧 seq_tc40_atc400 若干=序列非事务性·S0 snap 吸收如实申报）＋SX 同步面如实（TC40∈同步族·UPSERT 列交集不含 bae_void=同步不复位判据在册）。
- **复测指引**：python3 scripts/ddcp349/probe349.py → python3 scripts/ddcp349/ui349.py（自仓根可复跑·stdout-only）＋bash scripts/ddcp349/seq_lineage349.sh > work/ddcp349/349_seq_lineage.log（四 gate≈3 分钟）＋python3 scripts/ddcp349/349_v3_checks.py＋python3 scripts/ddcp349/349_final_count_check.py。"""
ce_text = ce_text.rstrip("\n") + SEC1112
CE.write_text(ce_text, encoding="utf-8")
print("I063-tdiw.md: 2 处施加 + §⑪/§⑫ 双新节 OK")
