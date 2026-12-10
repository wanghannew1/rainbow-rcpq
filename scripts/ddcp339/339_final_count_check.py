# -*- coding: utf-8 -*-
"""339 final_count_check(337 形 12 断·迁移串上下文锚定恒行首验):
  337 取材课收编=「已实施 96→97」迁移串在 headline 与 §三(a) 行两合法位各出现恰 1 次,
  naive grep -c=2 假 FAIL→本批起原生分锚(行内锚定各断恰 1)。
  339 恒批: 四数零动(61/47/强10/(a)158)·随动面在册(0动 bracket×4+P5 闭合+§十⑤+§十一+总表)。
"""
import re, pathlib, datetime
doc = pathlib.Path("docs/ui-parity/04-gap-总清册.md").read_text(encoding="utf-8")
i085 = pathlib.Path("docs/ui-parity/I085-tdae.md").read_text(encoding="utf-8")
zong = pathlib.Path("docs/ui-parity/00-总表.md").read_text(encoding="utf-8")
lines = doc.splitlines()
headline_ln = next(l for l in lines if l.startswith("## 四 分池排波"))
pool4_ln = next(l for l in lines if l.startswith("### 池④"))
arow_ln = next(l for l in lines if l.startswith("| (a) 待补"))
s1 = [l for l in lines]
def cnt_line(line, pat): return len(re.findall(pat, line))
s2_i085 = next(l for l in lines if l.startswith("### I085-tdae"))
sec6 = []
on = False
for l in lines:
    if re.match(r"^## 六 ", l): on = True; continue
    if on and re.match(r"^## 七 ", l): break
    if on: sec6.append(l)
i085_s6 = [l for l in sec6 if re.match(r"\|\s*I085", l)]
i085_s1 = [l for l in lines[:next(i for i,l in enumerate(lines) if re.match(r"^## 二 ",l))]
           if re.match(r"\|\s*I085", l)]
n339 = doc.count("〔**339 批 0 动＝TB90 ghost 直连面收尾批")
checks = [
    ("headline pending=61(§四行锚定)", cnt_line(headline_ln, r"a 类 61 pending 行") == 1),
    ("池④节头=47(### 池④行锚定)", cnt_line(pool4_ln, r"（47 行〔") == 1),
    ("强弱合计 10+37=47", doc.count("强 10＋弱 37＋未标 0＝47 行") == 1),
    ("五段和串 61", doc.count("五段和 6+1+5+47+2=61 互恰") >= 1),
    ("(a) 158 恒", cnt_line(arow_ln, r"\| \(a\) 待补 \| \*\*158\*\*") == 1),
    ("(a)行 pending 62→61 迁移串(上下文锚定·行内恰1)", cnt_line(arow_ln, r"＝pending 62→61·已实施 96→97") == 1),
    ("headline 已实施 96→97 迁移串(上下文锚定·行内恰1)", cnt_line(headline_ln, r"已实施 96→97") == 1),
    ("§三(a) 已实施 96→97 迁移串(上下文锚定·双合法位第二位行内恰1)", cnt_line(arow_ln, r"已实施 96→97") == 1),
    ("§一 I085=1", len(i085_s1) == 1),
    ("§六 I085=1〔337 尾批锚仍置顶〕", len(i085_s6) == 1 and "337 批 P5 实施摘池" in i085_s6[0]),
    ("§二 I085 节头配比 (a) 0＋已实施候验 3", cnt_line(s2_i085, r"（3 行：\(a\) 0＋已实施候验 3") == 1),
    ("339 随动面在册(0动×4+P5闭合+§十⑤+§十一+总表)", n339 == 4
     and "339 批 ghost 直连面收尾＝338 裁①挂账清偿" in doc
     and "〔**339 批清偿**＝列表/校验 5 面补过滤" in i085
     and "## 十一、实施备案（339 批" in i085
     and "339 批 338 裁①挂账清偿" in zong),
]
ok = 0
for tag, passed in checks:
    print(f"{'PASS' if passed else 'FAIL'} {tag}")
    ok += passed
print(f"== 339_final_count_check {ok}/{len(checks)} {datetime.datetime.now():%T}")
print("注: 迁移串上下文锚定恒行首验=337 取材课收编(双合法位 headline+§三a 行内各恰1)·本批原生分锚零 FAIL")
raise SystemExit(0 if ok == len(checks) else 1)
