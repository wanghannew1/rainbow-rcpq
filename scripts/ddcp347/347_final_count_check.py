# -*- coding: utf-8 -*-
"""347 final_count_check(339/341/345 形·摘池批版·迁移串分锚续守):
  迁移串「pending 58→57·已实施 100→101」(347 批史实)双合法位(headline+§三(a) 行内)各恰 1。
  史迁移串「pending 61→58·已实施 97→100」(345)「已实施 96→97」(337)续守勿删史。
  四数: (a) 158 恒/pending 58→57/池④ 44→43(强 7→6)/五段和 57。
"""
import re, pathlib, datetime
doc = pathlib.Path("docs/ui-parity/04-gap-总清册.md").read_text(encoding="utf-8")
i065 = pathlib.Path("docs/ui-parity/I065-azaa.md").read_text(encoding="utf-8")
zong = pathlib.Path("docs/ui-parity/00-总表.md").read_text(encoding="utf-8")
lines = doc.splitlines()
headline_ln = next(l for l in lines if l.startswith("## 四 分池排波"))
pool4_ln = next(l for l in lines if l.startswith("### 池④"))
arow_ln = next(l for l in lines if l.startswith("| (a) 待补"))
strong_ln = next(l for l in lines if "强 6＋弱 37＋未标 0＝43 行" in l)
def cnt_line(line, pat): return len(re.findall(pat, line))
sec6, on = [], False
for l in lines:
    if re.match(r"^## 六 ", l): on = True; continue
    if on and re.match(r"^## 七 ", l): break
    if on: sec6.append(l)
s6_65 = [l for l in sec6 if re.match(r"\|\s*I065", l)]
s1_65 = [l for l in lines[:next(i for i, l in enumerate(lines) if re.match(r"^## 二 ", l))]
         if re.match(r"\|\s*I065", l)]
s2_65 = next(l for l in lines if l.startswith("### I065-azaa"))
checks = [
    ("headline pending=57(§四行锚定)", cnt_line(headline_ln, r"a 类 57 pending 行") == 1),
    ("池④节头=43(### 池④行锚定)", cnt_line(pool4_ln, r"（43 行〔") == 1),
    ("强弱合计 6+37+0=43", doc.count("强 6＋弱 37＋未标 0＝43 行") == 1),
    ("五段和串 57(恰1·史串 58 保留另位)", doc.count("五段和 6+1+5+43+2=57 互恰") == 1),
    ("(a) 158 恒", cnt_line(arow_ln, r"\| \(a\) 待补 \| \*\*158\*\*") == 1),
    ("(a)行 迁移串「pending 58→57·已实施 100→101」(上下文锚定·行内恰1)", cnt_line(arow_ln, r"＝pending 58→57·已实施 100→101") == 1),
    ("headline 迁移串「已实施 100→101」(合法位1·行内恰1)", cnt_line(headline_ln, r"已实施 100→101") == 1),
    ("§三(a) 迁移串「已实施 100→101」(合法位2·行内恰1)", cnt_line(arow_ln, r"已实施 100→101") == 1),
    ("史迁移串「pending 61→58·已实施 97→100」续守勿删史(345)", doc.count("＝pending 61→58·已实施 97→100") == 1),
    ("史迁移串「已实施 97→100」双位续守(345·headline+§三a)", doc.count("已实施 97→100") == 2),
    ("史迁移串「已实施 96→97」续守勿删史(337)", doc.count("已实施 96→97") >= 2),
    ("§一 I065=1 且兑现 bracket 在册", len(s1_65) == 1 and "347 批 兑现＝P3 新增腿整腿摘池" in s1_65[0]),
    ("§六 I065=1〔347 -1 尾批锚置顶〕", len(s6_65) == 1 and "3〔**347 批 -1＝P3 实施摘池" in s6_65[0]),
    ("§二 I065 节头 347 bracket", cnt_line(s2_65, r"（4 行，全 a〔\*\*347 批 -1＝P3 强件摘池＝已实施候验 1·余 \(a\) 3＝P4 强＋P6 弱＋P5 池③") == 1),
    ("347 随动面在册(主 bracket×5+一步到位×1+P3cell×1)",
     doc.count("347 批 -1 实施摘池") == 5 and doc.count("347 批 -1 一步到位") == 1
     and doc.count("| (a)→**已实施候验**（347 批") == 1),
    ("345 随动面续守(主 bracket×6+一步到位×1+P3cell×3)",
     doc.count("345 批 -3 实施摘池") == 6 and doc.count("345 批 -3 一步到位") == 1
     and doc.count("| (a)→**已实施候验**（345 批") == 3),
    ("347 册面双件(§⑨+§⑩)+④row4 bracket+§③勘正 bracket",
     "## ⑨ 兑现（347 批" in i065 and "## ⑩ 实施备案（347 批" in i065
     and "347 批兑现＝已实施候验" in i065 and "347 批勘正＝新增键已落" in i065),
    ("00-总表 I065 cell 347 bracket(恰1)+345 两 cell 续守",
     zong.count("〔**347 批 兑现") == 1 and zong.count("〔**345 批 兑现") == 2),
]
ok = 0
for tag, passed in checks:
    print(f"{'PASS' if passed else 'FAIL'} {tag}")
    ok += passed
print(f"== 347_final_count_check {ok}/{len(checks)} {datetime.datetime.now():%T}")
print("注: 迁移串分锚=337 取材课收编(双合法位各恰1)·347 摘池批兑现+史串续守勿删史")
raise SystemExit(0 if ok == len(checks) else 1)
