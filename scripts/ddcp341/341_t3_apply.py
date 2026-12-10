# -*- coding: utf-8 -*-
"""341 批 T4 册面随动(单 341: TB90 ghost 清偿第二波=340 裁①②兑现批·不占池行·四数恒):
  04-gap-总清册.md ×5:  §二 P5 cell VIEW/DRILL 兑现 bracket＋§三(a)/§四 headline/池④节头/合计行
                        0 动 bracket ×4(四数 158/61/47/强10 零改动=恒)
  I085-tdae.md ×2:      §十⑤ 341 兑现 bracket(勿删史·原文全保留)＋§十二实施备案新节
  00-总表.md ×1:        I085 cell 341 bracket
严格 count==1 断言·任一失配即 ABORT 不落盘(勿删史=只增不删·零既有文字移除)。
"""
import pathlib, sys

GAP = pathlib.Path("docs/ui-parity/04-gap-总清册.md")
I085 = pathlib.Path("docs/ui-parity/I085-tdae.md")
ZONG = pathlib.Path("docs/ui-parity/00-总表.md")

N341 = "〔**341 批 0 动＝TB90 ghost 清偿第二波＝裁①②兑现批（VIEW 族双视图 WHERE 补滤＋DRILL 族 tb90 腿补滤·不占池行·四数恒·probe341 26/26＋四重放全绿·回执 342）**〕"

EDITS = {
    GAP: [
        # 1. §二 P5 cell: VIEW/DRILL 挂账→341 兑现 bracket(接 339 bracket 后)
        ("·probe339 13/13＋ui339 11/11·回执 340〕 | 界面件池·强件 |",
         "·probe339 13/13＋ui339 11/11·回执 340〕〔**341 批 VIEW/DRILL 族兑现＝340 裁①②落地**＝T1 双视图(v_ab01_tb90_tb93 候选A/v_tc90_tb90_tb93 候选B)WHERE 尾 append tb90.bae_void='0'(337 v_tc90_tb91 先例形·SELECT 列清单零动·no-op 基线 1321/52795 复拍恒)+T2 DRILL 四腿补滤(atj016a/b IN 子查询+drill tb90 IN+tb901 t.bae_void·c/e4/f/f3/f6/h/tc901-905/tb93 无 ghost 通路零动＝v_tc90 定义 tc90⋈ab01 不 join tb90 实锚)+NB_DLGS.tb93 经视图承载自动清偿·probe341 26/26(unfiltered 反事实 2/3 vs 滤后 1/2＝计数膨胀真缺口承重)＋四重放全绿·回执 342〕 | 界面件池·强件 |"),
        # 2. §三(a) 0 动 bracket
        ("| (a) 待补 | **158**〔**339 批 0 动",
         f"| (a) 待补 | **158**{N341}〔**339 批 0 动"),
        # 3. §四 headline 0 动 bracket
        ("## 四 分池排波（a 类 61 pending 行）〔**339 批 0 动",
         f"## 四 分池排波（a 类 61 pending 行）{N341}〔**339 批 0 动"),
        # 4. 池④节头 0 动 bracket
        ("### 池④ 界面件池（47 行〔**339 批 0 动",
         f"### 池④ 界面件池（47 行{N341}〔**339 批 0 动"),
        # 5. 合计行 0 动 bracket
        ("**强 10＋弱 37＋未标 0＝47 行**〔**339 批 0 动",
         f"**强 10＋弱 37＋未标 0＝47 行**{N341}〔**339 批 0 动"),
    ],
    I085: [
        # 6. §十⑤ 339 清偿 bracket 后接 341 兑现 bracket
        ("〔**339 批清偿**＝列表/校验 5 面补过滤＋直连回显族按 ECHO 维持可达逐面注记候裁定·probe339 F1-F5 带/不带逐行对＋ui339 U2pre 1→U2 0 末页对拍实拍〕",
         "〔**339 批清偿**＝列表/校验 5 面补过滤＋直连回显族按 ECHO 维持可达逐面注记候裁定·probe339 F1-F5 带/不带逐行对＋ui339 U2pre 1→U2 0 末页对拍实拍〕〔**341 批 VIEW/DRILL 族兑现**＝T1 双视图 WHERE 尾 tb90.bae_void='0'(行集恒 1321/52795·夹具在场恒=无膨胀)+T2 计数/钻取四腿(a/b IN 子查询+tb90 IN+tb901 t.bae_void·余腿无 ghost 通路零动)·probe341 26/26·回执 342〕"),
    ],
    ZONG: [
        # 7. 00-总表 I085 cell append 341 bracket
        ("·probe339 13/13＋ui339 11/11·回执 340〕",
         "·probe339 13/13＋ui339 11/11·回执 340〕×TB90 ghost 清偿第二波＝**341 批 340 裁①②兑现**〔T1 双视图(v_ab01_tb90_tb93/v_tc90_tb90_tb93)WHERE 尾补 bae_void='0'＋T2 DRILL 四腿(atj016a/b+tb90/tb901)·probe341 26/26＋四重放全绿·回执 342〕"),
    ],
}

SEC12 = """
## 十二、实施备案（341 批·TB90 ghost 清偿第二波＝裁①②兑现·回执 342）

- **定谳**：340 裁①②兑现＝①T1 VIEW 族：v_ab01_tb90_tb93(候选 A·tdda/tddc/tddb/tddbExpCsv 承载)＋v_tc90_tb90_tb93(候选 B·tdic 承载)两视图 WHERE 尾 append「AND tb90.bae_void = '0'」(337 v_tc90_tb91 三支先例形·SELECT 列清单零动·scripts/ddcp341/341_view_rebuild.sql=live pg_get_viewdef 程序化生成·幂等护栏重放件)；②T2 DRILL 族四腿：TdStatCases atj016a/b 计数腿＋WorkbenchController tb90/tb901 钻取腿各补 bae_void='0'（diff 最小面·warmSuggestion 其余本体与八腿基日零动·335 T1 先例形）。
- **机制考据**：五相关视图(v_ab01_tb90/v_tc90/v_ab01_tb90_tb93/v_tc90_tb90_tb93/v_ab01_tb96)经 information_schema 实拍**均不暴露 bae_void 列**(work/ddcp341/341_recon_pre.log)→调用点 WHERE 引用视图列不可能→T2 施滤形=「atb900 IN (SELECT atb900 FROM tb90 WHERE bae_void='0')」子查询经基表(v_ab01_tb90 暴露 atb900=ab01⋈tb90 内连接 PK 非空=IN 语义精确)；tb901 腿系 inline join 基表→直引 t.bae_void='0'。**零动腿定谳**：c/e4/f/f3/f6 走 v_tc90(定义=tc90⋈ab01·不含 tb90 行=tj016 计数无 ghost 通路)＋h 走 v_ab01_tb96(tb96 族无 bae_void)＋drill tc901-905/tb93 同前——零动非遗漏=逐腿实锚。census :47 NB_DLGS.tb93 月结算钻取窗走 v_ab01_tb90_tb93Store=经 T1 视图滤自动清偿(RV6 腿实拍)。ECHO 形变申报：salary swLoadForm :342/query tdbb :1177/tddb 单元反查 :730 经视图主键直取回显=视图滤后带陈旧键深链回空＝旧物理删同态(census :48/:49/:56 预记「上遊列表已滤(若挂账裁决后)=正常流不可达」·现产 void=0 零现实行为变化)。
- **旧源锚**（转引出处指针·铁律10）：旧物理删期行为断言之实文亲读已完成于 337/339 批 kanA 实录（tdae_dialog_qxcl.js :218-234 doCheckAtb904 HQL＋:346-364 doCancel 双 DELETE＝work/ddcp339/339_kanA_ghost_src.log；337 批 337_kanA_p5_src 同族）——本批无新旧行为断言＝兑现既有裁定(340 候裁①②)·修复基准=旧物理删(void 行不存在=计数不膨胀/查询不见)。
- **T2 双层实弹**：probe341 26/26 run1 首跑全绿（scripts/ddcp341/probe341.py·带 900034300-4399 与 337/700-999·339/4100-4199·ui339/4200-4299 四带互斥·S0 带定界重入自清＋FX=900000931 canonical 夹具人复用(333/335 形)＋夹具 9e8 显式键零序列消耗＋tj016 id=HHMMSS 非序列）：夹具 ghost 全链 G1(tb90 bae_void='1'·atb90r='2'·aae100='1'·atb907=当月15)+G93(tb93)+GC(tc90 atb900=G1·atb90r='5')——承重链=CF1/CF2 unfiltered 反事实(a 窗 2/b 窗 3·v_ab01_tb90 本批零动=G1 穿视图)vs W1 滤后(a=1/b=2→delta=1 ghost=裁②计数膨胀真缺口实锚)＋CFJ1/CFJ2 基表链反事实(=1·pre-filter 世界形态)＋RV1b/RV5b/RV6 三视图消费面夹具域 0 行＋VA/VB 行集恒(1321/52795·夹具在场若视图未滤则 1322/52796→FAIL 可见)＋RV1-RV5 承载五面生产域回归(tdda/tddc/tddb/tddbExpCsv/tdic 查询腿各一绿)＋D1/D2 钻取窗滤网＋D3/D4 零动面回归＋W2 负支＋AU+2＋S9 SWEEP 八域=0|0|0|0|0|0|1321|52795(夹具全清+视图复归基线)＋seq 账平 audit+2 余十一零。四重放全绿：probe337 15/15＋probe335 20/20(期望值不变回归=单 341 验收③·夹具全活行·CD1/CD2 count==drill 双腿仍绿)＋probe333 18/18＋probe339 13/13(超单加跑·FIX 面走基表 store 与本批两面无交集·低成本回归)。
- **运行态三证制首验**（340 勘正追认恒行·本批 T2 有 jar 变更）：app40＝process PID 1160722(ps aux 亲拍)＋jar mtime 2026-12-10 19:46(ls -la 亲拍)＋Started 2026-12-10T19:47:22.386(app40.log grep)·三证合一盘档=work/ddcp341/341_runtime_three_proofs.log。
- **六绿谱系**：seq_lineage341.sh 十二序列五 snap 包四 gate(19:52:50-19:54:15·smoke_fee283 46/0 19:53:21＋e2e_business 24/24 19:53:35＋e2e_import_sys 113/113 19:54:05＋api_coverage 全 PASS 19:54:15＋frame 只进不退 PASS 零负·段级 deltas audit+8/+15/+62/+17=gate 自耗与 335/337/339 frame 同形)＋probe 段 seq 自录互恰(probe341 audit+2/probe337 重放+5/probe335 +3/probe333 +2/probe339 加跑全零·各自 log 在册)。
- **取材课**（run1 如实记·勿删史）：①psql \\pset 反馈行污染生成文件→视图 A 首执行语法错失败(『Output format is unaligned.』混入·:86)而视图 B 成功=双视图半失败态→带护栏重生成(已含 bae_void 则不重复 append=幂等保持)清洁执行 run2 全过；②断言 LIKE '%tb90.bae_void = %' 不符 pg_get_viewdef 归一化形((tb90.bae_void)::text = '0'::text)→宽松 grep bae_void＋WHERE 尾实文亲拍双证；③全库 void 分布首拍 tb92 支漏 GROUP BY→三支分开补拍(tb90=930/tb91=103578/tb92=277 全 '0')。
- **自产物注类**（329 规范）：probe341/341_t3_apply/341_v3_checks/341_final_count_check/seq_lineage341 五脚本＋341_view_rebuild.sql(DDL 复原件)＝类 2 落 scripts/ddcp341；work/ddcp341 盘档(recon/view_post/probe/replays/seq_lineage/runtime_three_proofs/ledger/trajectory/v3/final_count/t3_apply log)＝类 1 gitignore。
- **恒行**：本批自产物=probe 测试夹具行(9e8 显式键域零序列消耗·S0 带定界重入自清＋S9 终清＋SWEEP 全零盘档·用毕即清)＋audit 行留痕不清场(probe +2·四重放各按其 log 自录如实在册)＋零真域写面(唯一写面=W1/W2 proc POST 落夹具域 tj016·经前端同款 /proc 通道)＋DDL 面=仅 rainbow_rcpq 两视图定义(无列改造·表结构零动·RCPQ_TEST/旧库零 DDL=边界铁线)＋写面零改动 TdaeCancelCases 唯一入口恒行＋本批无旧端读面需求(旧行为断言转引 337/339 kanA 实录出处指针)＋rainbowpq 仓零写＋零部署树写＋凭据零字面量(PGPASSWORD env 不入 git)。
- **复测指引**：`python3 scripts/ddcp341/probe341.py`(26/26 权威档 work/ddcp341/341_probe.log)；`python3 scripts/ddcp337/probe337.py`＋`scripts/ddcp335/probe335.py`＋`scripts/ddcp333/probe333.py`＋`scripts/ddcp339/probe339.py` 四重放；`bash scripts/ddcp341/seq_lineage341.sh` 六绿 frame；`python3 scripts/ddcp341/341_v3_checks.py`；T1 视图定义复核=`psql -c "SELECT pg_get_viewdef('v_ab01_tb90_tb93'::regclass,false)"` 含 bae_void。
"""

applied = 0
for path, pairs in EDITS.items():
    txt = path.read_text(encoding="utf-8")
    for i, (old, new) in enumerate(pairs):
        n_old = txt.count(old)
        if n_old != 1:
            print(f"ABORT: {path.name} edit#{i+1} old count={n_old} (预期 1) :: {old[:60]}...")
            sys.exit(1)
        txt = txt.replace(old, new)
        applied += 1
        print(f"OK {path.name} edit#{i+1}")
    path.write_text(txt, encoding="utf-8")

# 8. I085 册 §十二新节(append·幂等闸)
txt = I085.read_text(encoding="utf-8")
if "## 十二、实施备案（341 批" in txt:
    print("SKIP: §十二 已在(重入)")
else:
    if not txt.endswith("\n"):
        txt += "\n"
    I085.write_text(txt + SEC12, encoding="utf-8")
    applied += 1
    print("OK I085-tdae.md §十二 新节 append")
print(f"== 341_t3_apply DONE ({applied} edits)")
