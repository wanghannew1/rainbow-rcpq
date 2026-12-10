# -*- coding: utf-8 -*-
"""363 final_count_check(361 形·零池动批版·无新迁移串):
  本批=单363 qs 族 QuickSearch 死链影响面静态普查备料批(declare-only·零池动)——
  迁移串仍系 355 史实「pending 52→51·已实施 106→107」三合法位(arow+headline+§二节头)各恰 1;
  363 面断言=§三 I063/I048 两 P3 行 单363 全族普查短注各恰 1+QS-族死链普查.md 新档节;
  361 面断言续守(两 P3 行单361 短注+两册 §⑬)+357/359 面断言续守;
  史迁移串 353 完整串 1+headline 片段+351 双位+349/347/345 单位+337 96→97 续守勿删史。
"""
import re, pathlib
doc = pathlib.Path("docs/ui-parity/04-gap-总清册.md").read_text(encoding="utf-8")
i063 = pathlib.Path("docs/ui-parity/I063-tdiw.md").read_text(encoding="utf-8")
i048 = pathlib.Path("docs/ui-parity/I048-tdhac.md").read_text(encoding="utf-8")
i065 = pathlib.Path("docs/ui-parity/I065-azaa.md").read_text(encoding="utf-8")
i068 = pathlib.Path("docs/ui-parity/I068-azba.md").read_text(encoding="utf-8")
i122 = pathlib.Path("docs/ui-parity/I122-tdcaw.md").read_text(encoding="utf-8")
zong = pathlib.Path("docs/ui-parity/00-总表.md").read_text(encoding="utf-8")
qsd = pathlib.Path("docs/ui-parity/QS-族死链普查.md").read_text(encoding="utf-8")
lines = doc.splitlines()
headline_ln = next(l for l in lines if l.startswith("## 四 分池排波"))
arow_ln = next(l for l in lines if l.startswith("| (a) 待补"))
s2_122 = next(l for l in lines if l.startswith("### I122-tdcaw"))
def cnt_line(line, pat): return len(re.findall(pat, line))
p_i063 = next((l for l in lines if "| I063 ③.9 P3 |" in l), "")
p_i048 = next((l for l in lines if "| I048 ③.9 P3 |" in l), "")
s1_i065 = next((l for l in lines if l.startswith("| I065")), "")
checks = [
    ("headline pending=51 恒(§四行锚定)", cnt_line(headline_ln, r"a 类 51 pending 行") == 1),
    ("池④节头=39 恒", cnt_line(next(l for l in lines if l.startswith("### 池④")), r"（39 行〔") == 1),
    ("池③节头=3 恒", cnt_line(next(l for l in lines if l.startswith("### 池③")), r"（3 行") == 1),
    ("arow 158 恒+355 迁移串 52→51·106→107 恰1(零池动·无 363 串)",
     cnt_line(arow_ln, r"\*\*158\*\*") == 1
     and len(re.findall(r"＝pending 52→51·已实施 106→107", arow_ln)) == 1),
    ("headline 内 106→107 恰1", cnt_line(headline_ln, r"已实施 106→107") == 1),
    ("§二 I122 节头 片段 106→107 恰1(第三合法位)", cnt_line(s2_122, r"已实施 106→107") == 1),
    ("五段和 51 串+52/53/56/57 史串续守",
     "五段和 6+1+3+39+2=51 互恰" in doc and "五段和 6+1+3+40+2=52 互恰" in doc
     and "五段和 6+1+3+41+2=53 互恰" in doc and "五段和 6+1+5+42+2=56 互恰" in doc
     and "五段和 6+1+5+43+2=57 互恰" in doc),
    ("强/弱合计「强 2＋弱 37＋未标 0＝39 行」恰1", doc.count("强 2＋弱 37＋未标 0＝39 行") == 1),
    ("〔363〕§三 I063 P3 行 单363 全族普查短注恰1+回执号", cnt_line(p_i063, r"单363 全族普查＝27 configId/186 件全族死链定谳") == 1
     and "回执 20261215-364" in p_i063 and "QS-族死链普查.md" in p_i063),
    ("〔363〕§三 I048 P3 行 单363 全族普查定谳短注恰1+回执号", cnt_line(p_i048, r"单363 全族普查定谳") == 1
     and "回执 20261215-364" in p_i048 and "QS-族死链普查.md" in p_i048),
    ("〔363〕QS-族死链普查.md 新档关键串(27/186/六腿/闭环/挂账)",
     "六腿运行态实证" in qsd and "全族用户路径死" in qsd and "## 七、挂账波候裁输入" in qsd),
    ("〔361〕§三 I063 P3 行 单361 短注续守", cnt_line(p_i063, r"单361 活面抽查") == 1
     and "回执 20261215-362" in p_i063 and "NPE@QuickSearchService.java:44" in p_i063),
    ("〔361〕§三 I048 P3 行 单361 短注续守", cnt_line(p_i048, r"单361 活面抽查") == 1
     and "回执 20261215-362" in p_i048 and "aae011=undefined" in p_i048),
    ("〔361〕I063 册 §⑬ 备案节续守(P1 双用户+P2 死链)",
     "## ⑬ 单361 活面静态基线抽查备案" in i063 and "jiaq＋zhanghsh" in i063
     and "QuickSearch[tc90_2]错误: null" in i063),
    ("〔361〕I048 册 §⑬ 备案节续守(降级申报+双 configId)",
     "## ⑬ 单361 活面实拍备案" in i048 and "JS 注入降级" in i048
     and "双 configId 独立实测同死" in i048),
    ("〔359〕§一 I065 行 门关注恰1续守", cnt_line(s1_i065, r"单359 门关翻案") == 1
     and "回执 20261214-360" in s1_i065),
    ("〔359〕I065 册 §⑫ 备案节续守", "## ⑫ 单359 门关备案" in i065
     and "案 b 门关" in i065 and "userTrees.getDataStore" in i065),
    ("〔357〕I068 册翻案备案节续守", "## 单357 翻案备案" in i068
     and "tabsOn=false" in i068 and "死证双证" in i068),
    ("〔357〕I122 册勘B/勘C 备案节续守",
     "## 十一 勘B/勘C 随件备案〔单357" in i122
     and i122.count("setItemValue(\"atc06z\", \"0\")` :113") == 1
     and "1fdd8d6c7a762154cc19a39ef5976f4c" in i122),
    ("I122 P6 行 cell 已实施候验续守",
     cnt_line(next(l for l in lines if "| I122 ③.9 P6 |" in l), r"\(a\)→\*\*已实施候验\*\*") == 1),
    ("§六 I122 降档 1 双 bracket 续守",
     "| 1〔**355 批 P6 实施摘池·回执 356**〕〔299 批 P7 摘池·回执 300" in doc),
    ("00-总表 I122 cell 兑现 bracket 续守", zong.count("355 批 P6 tab1 登记面兑现") == 1),
    ("史迁移串续守: 353 完整串1+headline 片段+351 双位+349/347/345 单位+337 96→97",
     doc.count("＝pending 53→52·已实施 105→106") == 1
     and len(re.findall(r"已实施 105→106", headline_ln)) == 1
     and doc.count("＝pending 56→53·已实施 102→105") == 2
     and doc.count("＝pending 57→56·已实施 101→102") == 1
     and doc.count("＝pending 58→57·已实施 100→101") == 1
     and doc.count("＝pending 61→58·已实施 97→100") == 1
     and doc.count("已实施 96→97") >= 2),
]
npass = sum(1 for _, ok in checks if ok)
for name, ok in checks:
    print(f"[{'PASS' if ok else 'FAIL'}] {name}")
print(f"\n== 363_final_count_check {npass}/{len(checks)} {'ALL PASS' if npass == len(checks) else 'FAIL'}")
raise SystemExit(0 if npass == len(checks) else 1)
