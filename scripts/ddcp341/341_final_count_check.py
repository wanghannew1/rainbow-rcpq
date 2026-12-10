# -*- coding: utf-8 -*-
"""341 final_count_check(339 形 14 断·恒批版·迁移串分锚续守):
  339 首验形延续: 迁移串「已实施 96→97」(337 批史实)双合法位(headline+§三(a) 行内)各恰 1=勿删史续守。
  341 恒批: 四数零动(61/47/强10/(a)158)·随动面在册(0动 bracket×4+P5 VIEW/DRILL 兑现+§十⑤ 341+§十二+总表)。
"""
import re, pathlib, datetime
doc = pathlib.Path("docs/ui-parity/04-gap-总清册.md").read_text(encoding="utf-8")
i085 = pathlib.Path("docs/ui-parity/I085-tdae.md").read_text(encoding="utf-8")
zong = pathlib.Path("docs/ui-parity/00-总表.md").read_text(encoding="utf-8")
lines = doc.splitlines()
headline_ln = next(l for l in lines if l.startswith("## 四 分池排波"))
pool4_ln = next(l for l in lines if l.startswith("### 池④"))
arow_ln = next(l for l in lines if l.startswith("| (a) 待补"))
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
n341 = doc.count("〔**341 批 0 动＝TB90 ghost 清偿第二波＝裁①②兑现批")
checks = [
    ("headline pending=61(§四行锚定)", cnt_line(headline_ln, r"a 类 61 pending 行") == 1),
    ("池④节头=47(### 池④行锚定)", cnt_line(pool4_ln, r"（47 行〔") == 1),
    ("强弱合计 10+37=47", doc.count("强 10＋弱 37＋未标 0＝47 行") == 1),
    ("五段和串 61", doc.count("五段和 6+1+5+47+2=61 互恰") >= 1),
    ("(a) 158 恒", cnt_line(arow_ln, r"\| \(a\) 待补 \| \*\*158\*\*") == 1),
    ("(a)行 迁移串「已实施 96→97」续守(上下文锚定·行内恰1)", cnt_line(arow_ln, r"＝pending 62→61·已实施 96→97") == 1),
    ("headline 迁移串「已实施 96→97」续守(上下文锚定·行内恰1)", cnt_line(headline_ln, r"已实施 96→97") == 1),
    ("§三(a) 迁移串「已实施 96→97」续守(双合法位第二位行内恰1)", cnt_line(arow_ln, r"已实施 96→97") == 1),
    ("§一 I085=1", len(i085_s1) == 1),
    ("§六 I085=1〔337 尾批锚仍置顶〕", len(i085_s6) == 1 and "337 批 P5 实施摘池" in i085_s6[0]),
    ("§二 I085 节头配比 (a) 0＋已实施候验 3", cnt_line(s2_i085, r"（3 行：\(a\) 0＋已实施候验 3") == 1),
    ("341 随动面在册(0动×4+P5兑现)", n341 == 4 and "341 批 VIEW/DRILL 族兑现＝340 裁①②落地" in doc),
    ("341 册面 I085 双件(§十⑤ 兑现+§十二)", "〔**341 批 VIEW/DRILL 族兑现**＝T1 双视图" in i085 and "## 十二、实施备案（341 批" in i085),
    ("341 00-总表 cell 在册", "341 批 340 裁①②兑现" in zong),
]
ok = 0
for tag, passed in checks:
    print(f"{'PASS' if passed else 'FAIL'} {tag}")
    ok += passed
print(f"== 341_final_count_check {ok}/{len(checks)} {datetime.datetime.now():%T}")
print("注: 迁移串分锚=337 取材课收编(双合法位各恰1)·341 恒批续守勿删史")
raise SystemExit(0 if ok == len(checks) else 1)
