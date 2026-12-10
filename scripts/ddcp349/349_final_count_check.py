# -*- coding: utf-8 -*-
"""349 final_count_check(339/341/345/347 形·摘池批版·迁移串分锚续守):
  迁移串「pending 57→56·已实施 101→102」(349 批史实)双合法位(headline+§三(a) 行内)各恰 1。
  史迁移串「pending 58→57·已实施 100→101」(347)「pending 61→58·已实施 97→100」(345)
  「已实施 96→97」(337)续守勿删史。
  四数: (a) 158 恒/pending 57→56/池④ 43→42(强 6→5)/五段和 56。
"""
import re, pathlib, datetime
doc = pathlib.Path("docs/ui-parity/04-gap-总清册.md").read_text(encoding="utf-8")
i063 = pathlib.Path("docs/ui-parity/I063-tdiw.md").read_text(encoding="utf-8")
i065 = pathlib.Path("docs/ui-parity/I065-azaa.md").read_text(encoding="utf-8")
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
s6_63 = [l for l in sec6 if re.match(r"\|\s*I063", l)]
s1_63 = [l for l in lines[:next(i for i, l in enumerate(lines) if re.match(r"^## 二 ", l))]
         if re.match(r"\|\s*I063", l)]
s2_63 = next(l for l in lines if l.startswith("### I063-tdiw"))
checks = [
    ("headline pending=56(§四行锚定)", cnt_line(headline_ln, r"a 类 56 pending 行") == 1),
    ("池④节头=42(### 池④行锚定)", cnt_line(pool4_ln, r"（42 行〔") == 1),
    ("强弱合计 5+37+0=42", doc.count("强 5＋弱 37＋未标 0＝42 行") == 1),
    ("五段和串 56(恰1·史串 57/58 保留另位)", doc.count("五段和 6+1+5+42+2=56 互恰") == 1
     and doc.count("五段和 6+1+5+43+2=57 互恰") == 1),
    ("(a) 158 恒", cnt_line(arow_ln, r"\| \(a\) 待补 \| \*\*158\*\*") == 1),
    ("(a)行 迁移串「pending 57→56·已实施 101→102」(上下文锚定·行内恰1)", cnt_line(arow_ln, r"＝pending 57→56·已实施 101→102") == 1),
    ("headline 迁移串「已实施 101→102」(合法位1·行内恰1)", cnt_line(headline_ln, r"已实施 101→102") == 1),
    ("§三(a) 迁移串「已实施 101→102」(合法位2·行内恰1)", cnt_line(arow_ln, r"已实施 101→102") == 1),
    ("史迁移串「pending 58→57·已实施 100→101」续守勿删史(347)", doc.count("＝pending 58→57·已实施 100→101") == 1),
    ("史迁移串「已实施 100→101」双位续守(347·headline+§三a)", doc.count("已实施 100→101") == 2),
    ("史迁移串「pending 61→58·已实施 97→100」续守勿删史(345)", doc.count("＝pending 61→58·已实施 97→100") == 1),
    ("史迁移串「已实施 96→97」续守勿删史(337)", doc.count("已实施 96→97") >= 2),
    ("§一 I063=1 且兑现 bracket 在册", len(s1_63) == 1 and "349 批 兑现＝P3 写腿三键＋弹窗腿整域摘池" in s1_63[0]),
    ("§六 I063=1〔349 -1 尾批锚置顶〕", len(s6_63) == 1 and "1〔**349 批 -1＝P3 实施摘池" in s6_63[0]),
    ("§二 I063 节头 349 bracket", cnt_line(s2_63, r"（2 行，全 a〔\*\*349 批 -1＝P3 强件摘池＝已实施候验 1·余 \(a\) 1＝P4 弱") == 1),
    ("349 随动面在册(主 bracket×6+一步到位×1+P3cell×1)",
     doc.count("349 批 -1 实施摘池") == 6 and doc.count("349 批 -1 一步到位") == 1
     and doc.count("| (a)→**已实施候验**（349 批") == 1),
    ("347 随动面续守(主 bracket×5+一步到位×1+P3cell×1)",
     doc.count("347 批 -1 实施摘池") == 5 and doc.count("347 批 -1 一步到位") == 1
     and doc.count("| (a)→**已实施候验**（347 批") == 1),
    ("345 随动面续守(主 bracket×6+一步到位×1+P3cell×3)",
     doc.count("345 批 -3 实施摘池") == 6 and doc.count("345 批 -3 一步到位") == 1
     and doc.count("| (a)→**已实施候验**（345 批") == 3),
    ("349 册面四件(§⑪+§⑫+§③ bracket+§⑦ 池 cell)",
     "## ⑪ 349 批 P3 兑现" in i063 and "## ⑫ 349 批实施备案" in i063
     and "349 批 兑现＝写腿三键＋弹窗腿整域已接" in i063 and "349 批 P3 实施摘池＝已实施候验" in i063),
    ("347 册面双件续守(§⑨+§⑩)+I065 史 bracket 续守",
     "## ⑨ 兑现（347 批" in i065 and "## ⑩ 实施备案（347 批" in i065),
    ("00-总表 I063 cell 349 bracket(恰1)+347/345 史 cell 续守",
     zong.count("〔**349 批 兑现") == 1 and zong.count("〔**347 批 兑现") == 1
     and zong.count("〔**345 批 兑现") == 2),
]
ok = 0
for tag, passed in checks:
    print(f"{'PASS' if passed else 'FAIL'} {tag}")
    ok += passed
print(f"== 349_final_count_check {ok}/{len(checks)} {datetime.datetime.now():%T}")
print("注: 迁移串分锚=337 取材课收编(双合法位各恰1)·349 摘池批兑现+史串续守勿删史")
raise SystemExit(0 if ok == len(checks) else 1)
