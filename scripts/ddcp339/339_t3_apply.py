# -*- coding: utf-8 -*-
"""339 批 T3 册面随动(单 339: TB90 ghost 直连面收尾批·338 裁①挂账清偿·不占池行·四数恒):
  04-gap-总清册.md ×5:  §二 P5 cell ghost 闭合 bracket＋§三(a) 0 动 bracket＋§四 headline 0 动
                        ＋池④节头 0 动＋合计行 0 动(四数 158/61/47/强10 零改动=恒)
  I085-tdae.md ×2:      §十申报形⑤ 339 清偿 bracket(勿删史·原文保留)＋§十一实施备案新节
  00-总表.md ×1:        I085 cell 339 bracket
严格 count==1 断言·任一失配即 ABORT 不落盘(勿删史=只增不删·零既有文字移除)。
"""
import pathlib, sys

GAP = pathlib.Path("docs/ui-parity/04-gap-总清册.md")
I085 = pathlib.Path("docs/ui-parity/I085-tdae.md")
ZONG = pathlib.Path("docs/ui-parity/00-总表.md")

N339 = "〔**339 批 0 动＝TB90 ghost 直连面收尾批（338 裁①挂账清偿·不占池行·四数恒·probe339 13/13＋ui339 11/11·回执 340）**〕"

EDITS = {
    GAP: [
        # 1. §二 P5 cell ghost 闭合 bracket(338 裁①清偿实锚)
        ("·probe337 15/15＋ui337 11/11 双层实弹） | 界面件池·强件 |",
         "·probe337 15/15＋ui337 11/11 双层实弹）〔**339 批 ghost 直连面收尾＝338 裁①挂账清偿**＝24 store 双形制普查（对象参＋DLG3 位置链）→5 FIX 列表/校验面补 bae_void=0（loadTdaa/loadTdac/tdacQueryDlg/tdad load2/d3CheckAtb904·每面 diff 最小面·SELECT 列清单零动）＋ECHO 主键直取回显族维持可达逐面注记（裁定权指导方）＋probe337 D1 申报面闭合（ui339 U2pre 1→U2 0 tdac 末页对拍实拍·可见总数 932→931 恰收缩 ghost 一行）＋VIEW/DRILL 族新挂账候裁·普查清单 work/ddcp339/339_census_faces.log·probe339 13/13＋ui339 11/11·回执 340〕 | 界面件池·强件 |"),
        # 2. §三(a) 0 动 bracket
        ("| (a) 待补 | **158**〔**337 批 0 动＝实施摘池不动总数",
         f"| (a) 待补 | **158**{N339}〔**337 批 0 动＝实施摘池不动总数"),
        # 3. §四 headline 0 动 bracket
        ("## 四 分池排波（a 类 61 pending 行）〔**337 批 -1 实施摘池＝62→61＝I085 P5",
         f"## 四 分池排波（a 类 61 pending 行）{N339}〔**337 批 -1 实施摘池＝62→61＝I085 P5"),
        # 4. 池④节头 0 动 bracket
        ("### 池④ 界面件池（47 行〔**337 批 -1 实施摘池＝48→47＝I085 P5",
         f"### 池④ 界面件池（47 行{N339}〔**337 批 -1 实施摘池＝48→47＝I085 P5"),
        # 5. 合计行 0 动 bracket
        ("**强 10＋弱 37＋未标 0＝47 行**〔**337 批 -1 实施摘池＝I085 P5〔强 11→10",
         f"**强 10＋弱 37＋未标 0＝47 行**{N339}〔**337 批 -1 实施摘池＝I085 P5〔强 11→10"),
    ],
    I085: [
        # 6. §十申报形⑤ 清偿 bracket(勿删史·原文全保留)
        ("⑤TB90 ghost 挂账＝qxcl void 协议行在协议管理族 TB90 查询面/弹窗直连 Q 面（无 bae_void 过滤）仍可见＝列改造清单未完成项候后续波次（probe D1 申报腿·网格行不可达=等价成立）",
         "⑤TB90 ghost 挂账＝qxcl void 协议行在协议管理族 TB90 查询面/弹窗直连 Q 面（无 bae_void 过滤）仍可见＝列改造清单未完成项候后续波次（probe D1 申报腿·网格行不可达=等价成立）〔**339 批清偿**＝列表/校验 5 面补过滤＋直连回显族按 ECHO 维持可达逐面注记候裁定·probe339 F1-F5 带/不带逐行对＋ui339 U2pre 1→U2 0 末页对拍实拍〕"),
    ],
    ZONG: [
        # 7. I085 cell 339 bracket(cell 尾= R 号列前)
        ("＋铁律8 列改造首批＝物理 DELETE→bae_void 逻辑删〔tb90/tb91/tb92·v_tc90_tb91 三支过滤〕＋等价面三断〔原「④真缺口余＝四弹窗取消腿 4 键·PRC_取消协议续签 0 命中未移植」本批清零〕·probe337 15/15＋ui337 11/11 双层实弹·回执 338·摘池注记见 I085 ③.9/04 册 §二〕",
         "＋铁律8 列改造首批＝物理 DELETE→bae_void 逻辑删〔tb90/tb91/tb92·v_tc90_tb91 三支过滤〕＋等价面三断〔原「④真缺口余＝四弹窗取消腿 4 键·PRC_取消协议续签 0 命中未移植」本批清零〕·probe337 15/15＋ui337 11/11 双层实弹·回执 338·摘池注记见 I085 ③.9/04 册 §二〕×TB90 ghost 直连面收尾＝**339 批 338 裁①挂账清偿**〔普查 24 store 双形制→5 FIX 面补 bae_void=0＋ECHO 回显族维持可达逐面注记＋VIEW/DRILL 族挂账候裁勿径改·probe339 13/13＋ui339 11/11·回执 340〕"),
    ],
}

SEC11 = """
## 十一、实施备案（339 批·TB90 ghost 直连面收尾·回执 340）

- **定谳**：338 裁①挂账清偿＝TB90 族直连查询面普查＋补过滤。24 store 双形制扫描（`store:"X"` 对象参＋audit.js DLG3 `["REQ…","X",{…}]` 位置链）×xa-metadata 列集核对→逐面分类：**FIX 5 面**（列表/条件校验查询面＝补 `bae_void:"0"`：approval.js loadTdaa 暂存列表/loadTdac 协议管理列表〔probe337 D1 实锚面〕/tdacQueryDlg 高级查询弹窗〔void 行 r='2' 本可穿过三 fx〕＋audit.js load2 tdad 审批列表〔tb91 族·单 339 T1③ anticipate〕/d3CheckAtb904 唯一性校验〔不滤则「提交审核」假冲突＝337 引入回归面·旧 :219-233 HQL 物理删=查不到〕）；**ECHO**（主键直取回显族＝维持可达勿径改·裁定权指导方：approval :402/:512＋audit DLG3 :661/:668/:669/:675＋salary :342/:730＋query :1177）；**NAT**（状态预滤天然不含 void 行：tdab v_ab01_tb90Store_1 r='3' 预滤＝void 行 r∈{2,1} 恒≠3·TdaeCancelCases 唯一写入口不变式·probe NAT 腿钉）；**DONE337**（load3 tdae＋v_tc90_tb91 三支）；**VIEW 挂账**（视图承载列表族 tdda/tddc/tddb/tddbExpCsv/tdic＝视图 SELECT 无 bae_void→调用点参数 validCols 静默丢〔333 净发现②〕·视图加列=动 SELECT 列清单禁＋视图 WHERE=DDL 单 339 禁→双约束无合规机制=挂账候裁·候选 SQL 随回执不执行）；**DRILL 挂账**（计算路径消费面 tj016 计数腿＋/wb/tdna-drill＝ghost 类②·挂账候裁勿径改）；**W**（tb91Store 写面零触碰）＋**DEAD**（零入口 store 注记）。普查清单逐面注记＝work/ddcp339/339_census_faces.log。
- **旧源锚**（勘A 实录 work/ddcp339/339_kanA_ghost_src.log·铁律10）：tdac_cont.js :11-20 page_init/​:87-96 行点击回显链；tdaa_cont.js :60-70 picker 直取；tdad_cont.js :66-72 doQuery 域收敛（旧物理删期域内行恒活行）；tdae_dialog_qxcl.js :218-234 doCheckAtb904 HQL 实文（无 bae_void 概念=物理删期查不到不可能假拦）＋:346-364 doCancel 双 DELETE（337 亲读重录）。
- **施加形**：xa-metadata tb90Store/tb90Store_query 追加 bae_void 列（333 tj016Store aae011 增补先例形·列体逐字=337 tb91Store_grid 既有形·QueryExecutor validCols 白名单=参数过滤前提）；五调用点各一行最小 diff（SELECT 列清单零动）；维持可达面 6 处零触碰闸（count 前后等）。
- **T2 双层实弹**：probe339 13/13 run2（S0 带 900034100-4199 定界重入自清＋夹具 9e8 显式键零序列消耗＋F1-F5 五 FIX 面带/不带逐行对〔过滤承重证明=带 0 行/不带 1 行〕＋F5 双态假冲突实证〔r='5' 已取消＋r='1' 暂存合成态两 ghost 态〕＋NAT 不变式宽腿＋D1E echo 申报腿＋AU 纯读零 delta＋SX＋S9 SWEEP 全零＋seq 全零〔query-only probe 首例·319 纯读面形制〕）；ui339 11/11（playwright 真点击：U2pre 取消前 tdac 末页 ghost=1＋U1 qxcl 取消腿〔confirm 逐字＋psql void＋POST CAP 闸2〕＋U2 取消后同页 ghost=0＋可见总数 932→931 恰收缩一行＋U3 tdad FIX 面 UI 实拍＋U4 tdae 回归钉＋U12 console 零 pageerror＋S9 audit 留痕窗 user=jiaq〔闸3 UI 形〕＋seq audit+1）。三闸申报：闸1 代码级（键全落带）；闸2/闸3 由 ui339 取消腿承担（334 追认形适配·probe 纯读无 POST 面）。
- **取材课**（run1 如实记·勿删史）：①probe339 run1 F5 期望漏计合成态（r='1' 暂存行≠'5' 合法穿过校验域=第二 ghost 态）→期望扩为双态；②ui339 run1 U2 静态页号 93 在夹具自增后=倒数第 2 页（QueryExecutor 默认 PK 升序=9e8 夹具恒末页·页号须 ceil(共N条/页大小) 动态算）；③ui339 run1 U4 期望 0 行漏计活对照 L91；④ui339 run1 S9-audit 期望 probe 侧 FX=900000931 系 probe/UI 两层形制混书（UI 会话=真域经办 jiaq 登录态·319 真域形制）。
- **自产物注类**（329 规范）：339_t1_apply/339_census/probe339/ui339/339_t3_apply/339_v3_checks/seq_lineage339 七脚本＝类 2 落 scripts/ddcp339；work/ddcp339 盘档（census/kanA/probe/ui/谱系/v3/trajectory/final_count 等 log）＝类 1 gitignore。
- **恒行**：本批自产物=probe/ui 测试夹具行（9e8 显式键域零序列消耗·S0 带定界重入自清＋S9 终清＋SWEEP 全零盘档·用毕即清）＋audit 行留痕不清场（probe +0/ui +1 如实累计）＋零真域写面（唯一写面=ui339 夹具带取消腿经前端同款 interaction 通道＋真点击）＋零 DDL（单 339 边界：本批不加列·VIEW 族候选 SQL 不执行）＋写面零改动 TdaeCancelCases 唯一入口恒行＋实弹只打 8091 旧端读面＋rainbowpq 仓零写＋零部署树写＋凭据零字面量（PGPASSWORD env 不入 git）。
- **复测指引**：`python3 scripts/ddcp339/probe339.py`（run2 13/13 权威档 work/ddcp339/339_probe.log）；`python3 scripts/ddcp339/ui339.py`（11/11 权威档 work/ddcp339/339_ui.log·需 playwright＋app 8080）；`python3 scripts/ddcp337/probe337.py`＋`scripts/ddcp335/probe335.py`＋`scripts/ddcp333/probe333.py` 三回归；`bash scripts/ddcp339/seq_lineage339.sh` 六绿 frame；`python3 scripts/ddcp339/339_v3_checks.py`。
"""

applied = 0
for path, pairs in EDITS.items():
    txt = path.read_text(encoding="utf-8")
    for i, (old, new) in enumerate(pairs):
        n_old, n_new = txt.count(old), txt.count(new)
        if n_old != 1:
            print(f"ABORT: {path.name} edit#{i+1} old count={n_old} (预期 1) :: {old[:60]}...")
            sys.exit(1)
        txt = txt.replace(old, new)
        applied += 1
        print(f"OK {path.name} edit#{i+1}")
    path.write_text(txt, encoding="utf-8")

# 8. I085 册 §十一新节(append·幂等闸)
txt = I085.read_text(encoding="utf-8")
if "## 十一、实施备案（339 批" in txt:
    print("SKIP: §十一 已在(重入)")
else:
    if not txt.endswith("\n"):
        txt += "\n"
    I085.write_text(txt + SEC11, encoding="utf-8")
    applied += 1
    print("OK I085-tdae.md §十一 新节 append")
print(f"== 339_t3_apply DONE ({applied} edits)")
