# -*- coding: utf-8 -*-
"""345 final_count_check(339/341 形·摘池批版·迁移串分锚续守):
  迁移串「已实施 97→100」(345 批史实)双合法位(headline+§三(a) 行内)各恰 1。
  四数: (a) 158 恒/pending 61→58/池④ 47→44(强 10→7)/五段和 58。
"""
import re, pathlib, datetime
doc = pathlib.Path("docs/ui-parity/04-gap-总清册.md").read_text(encoding="utf-8")
i068 = pathlib.Path("docs/ui-parity/I068-azba.md").read_text(encoding="utf-8")
i067 = pathlib.Path("docs/ui-parity/I067-azad.md").read_text(encoding="utf-8")
zong = pathlib.Path("docs/ui-parity/00-总表.md").read_text(encoding="utf-8")
lines = doc.splitlines()
headline_ln = next(l for l in lines if l.startswith("## 四 分池排波"))
pool4_ln = next(l for l in lines if l.startswith("### 池④"))
arow_ln = next(l for l in lines if l.startswith("| (a) 待补"))
def cnt_line(line, pat): return len(re.findall(pat, line))
sec6, on = [], False
for l in lines:
    if re.match(r"^## 六 ", l): on = True; continue
    if on and re.match(r"^## 七 ", l): break
    if on: sec6.append(l)
s6_68 = [l for l in sec6 if re.match(r"\|\s*I068", l)]
s6_67 = [l for l in sec6 if re.match(r"\|\s*I067", l)]
s1_68 = [l for l in lines[:next(i for i, l in enumerate(lines) if re.match(r"^## 二 ", l))]
         if re.match(r"\|\s*I068", l)]
s1_67 = [l for l in lines[:next(i for i, l in enumerate(lines) if re.match(r"^## 二 ", l))]
         if re.match(r"\|\s*I067", l)]
s2_68 = next(l for l in lines if l.startswith("### I068-azba"))
s2_67 = next(l for l in lines if l.startswith("### I067-azad"))
checks = [
    ("headline pending=58(§四行锚定)", cnt_line(headline_ln, r"a 类 58 pending 行") == 1),
    ("池④节头=44(### 池④行锚定)", cnt_line(pool4_ln, r"（44 行〔") == 1),
    ("强弱合计 7+37+0=44", doc.count("强 7＋弱 37＋未标 0＝44 行") == 1),
    ("五段和串 58", doc.count("五段和 6+1+5+44+2=58 互恰") == 1),
    ("(a) 158 恒", cnt_line(arow_ln, r"\| \(a\) 待补 \| \*\*158\*\*") == 1),
    ("(a)行 迁移串「pending 61→58·已实施 97→100」(上下文锚定·行内恰1)", cnt_line(arow_ln, r"＝pending 61→58·已实施 97→100") == 1),
    ("headline 迁移串「已实施 97→100」(合法位1·行内恰1)", cnt_line(headline_ln, r"已实施 97→100") == 1),
    ("§三(a) 迁移串「已实施 97→100」(合法位2·行内恰1)", cnt_line(arow_ln, r"已实施 97→100") == 1),
    ("史迁移串「已实施 96→97」续守勿删史(337)", doc.count("已实施 96→97") >= 2),
    ("§一 I068=1 且 I067=1", len(s1_68) == 1 and len(s1_67) == 1),
    ("§六 I068=1〔345 -2 尾批锚置顶〕且 I067=1〔345 -1〕",
     len(s6_68) == 1 and "1〔**345 批 -2＝P3-1＋P3-2 实施摘池" in s6_68[0]
     and len(s6_67) == 1 and "2〔**345 批 -1＝P3 实施摘池" in s6_67[0]),
    ("§二 I068 节头 345 bracket·I067 节头 345 bracket",
     cnt_line(s2_68, r"（3 行，全 a〔\*\*345 批 -2＝P3×2 摘池＝已实施候验 2·余 \(a\) 1＝P4 弱") == 1
     and cnt_line(s2_67, r"（3 行：②1＋④2，全 a〔\*\*345 批 -1＝P3 强件摘池＝已实施候验 1·余 \(a\) 2＝P4×2 弱") == 1),
    ("345 随动面在册(主 bracket×6+一步到位×1+P3cell×3)",
     doc.count("345 批 -3 实施摘池") == 6 and doc.count("345 批 -3 一步到位") == 1
     and doc.count("| (a)→**已实施候验**（345 批") == 3),
    ("345 册面双件(两册 §⑪)+00-总表 cell×2",
     "## ⑪ 实施备案（345 批" in i068 and "## ⑪ 实施备案（345 批" in i067
     and zong.count("〔**345 批 兑现") == 2),
]
ok = 0
for tag, passed in checks:
    print(f"{'PASS' if passed else 'FAIL'} {tag}")
    ok += passed
print(f"== 345_final_count_check {ok}/{len(checks)} {datetime.datetime.now():%T}")
print("注: 迁移串分锚=337 取材课收编(双合法位各恰1)·345 摘池批兑现+史串续守勿删史")
raise SystemExit(0 if ok == len(checks) else 1)
