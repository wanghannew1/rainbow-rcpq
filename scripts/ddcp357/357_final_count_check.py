# -*- coding: utf-8 -*-
"""357 final_count_check(355 形·零池动批版·无新迁移串):
  本批=单357 纯 UI+文档批零池动(判例形预书·四数恒 158/51/107/39强2)——
  迁移串仍系 355 史实「pending 52→51·已实施 106→107」三合法位(arow+headline+§二节头片段)各恰 1;
  357 面断言=§一 I068 行+§三 P3-2 行翻案注各恰 1+I068 册/I122 册备案节+00-总表续守;
  史迁移串 353 完整串 1+headline 片段+351 双位+349/347/345 单位+337 96→97 续守勿删史。
"""
import re, pathlib
doc = pathlib.Path("docs/ui-parity/04-gap-总清册.md").read_text(encoding="utf-8")
i122 = pathlib.Path("docs/ui-parity/I122-tdcaw.md").read_text(encoding="utf-8")
i068 = pathlib.Path("docs/ui-parity/I068-azba.md").read_text(encoding="utf-8")
zong = pathlib.Path("docs/ui-parity/00-总表.md").read_text(encoding="utf-8")
lines = doc.splitlines()
headline_ln = next(l for l in lines if l.startswith("## 四 分池排波"))
pool4_ln = next(l for l in lines if l.startswith("### 池④"))
pool3_ln = next(l for l in lines if l.startswith("### 池③"))
arow_ln = next(l for l in lines if l.startswith("| (a) 待补"))
s2_122 = next(l for l in lines if l.startswith("### I122-tdcaw"))
def cnt_line(line, pat): return len(re.findall(pat, line))
sec1, on = [], False
for l in lines:
    if re.match(r"^## 一 ", l): on = True; continue
    if on and re.match(r"^## 二 ", l): break
    if on: sec1.append(l)
s1_i068 = next((l for l in sec1 if re.match(r"\|\s*I068", l)), "")
p32 = next((l for l in lines if "| I068 ③.9 P3 |" in l and "tab2add" in l), "")   # run1 课: 同前缀两行 next() 撞 P3-1·单357 注在 P3-2→tab2add 锚
checks = [
    ("headline pending=51 恒(§四行锚定)", cnt_line(headline_ln, r"a 类 51 pending 行") == 1),
    ("池④节头=39 恒", cnt_line(pool4_ln, r"（39 行〔") == 1),
    ("池③节头=3 恒", cnt_line(pool3_ln, r"（3 行") == 1),
    ("arow 158 恒+355 迁移串 52→51·106→107 恰1(零池动·无 357 串)",
     cnt_line(arow_ln, r"\*\*158\*\*") == 1
     and len(re.findall(r"＝pending 52→51·已实施 106→107", arow_ln)) == 1),
    ("headline 内 106→107 恰1", cnt_line(headline_ln, r"已实施 106→107") == 1),
    ("§二 I122 节头 片段 106→107 恰1(第三合法位)", cnt_line(s2_122, r"已实施 106→107") == 1),
    ("五段和 51 串+52/53/56/57 史串续守",
     "五段和 6+1+3+39+2=51 互恰" in doc and "五段和 6+1+3+40+2=52 互恰" in doc
     and "五段和 6+1+3+41+2=53 互恰" in doc and "五段和 6+1+5+42+2=56 互恰" in doc
     and "五段和 6+1+5+43+2=57 互恰" in doc),
    ("强/弱合计「强 2＋弱 37＋未标 0＝39 行」恰1", doc.count("强 2＋弱 37＋未标 0＝39 行") == 1),
    ("〔357〕§一 I068 行翻案注恰1", cnt_line(s1_i068, r"单357 翻案") == 1
     and "回执 20261213-358" in s1_i068),
    ("〔357〕§三 P3-2 行翻案注恰1+:30-31 勘正", cnt_line(p32, r"单357 翻案") == 1
     and ":30-31" in p32),
    ("〔357〕I068 册翻案备案节五锚",
     "## 单357 翻案备案" in i068 and "tabsOn=false" in i068 and "死证双证" in i068
     and "ac0d/ac0b 铁律8 候选休眠注" in i068 and "回执 20261213-358" in i068),
    ("〔357〕I122 册勘B/勘C 备案节(§十一·setItemValue :113-114·md5)",
     "## 十一 勘B/勘C 随件备案〔单357" in i122
     and i122.count("setItemValue(\"atc06z\", \"0\")` :113") == 1
     and "1fdd8d6c7a762154cc19a39ef5976f4c" in i122),
    ("I122 P6 行 cell 已实施候验续守+铁律8 原生锚",
     cnt_line(next(l for l in lines if "| I122 ③.9 P6 |" in l), r"\(a\)→\*\*已实施候验\*\*") == 1
     and "零列改造零 DDL 零网关拦截" in doc),
    ("§六 I122 降档 1 双 bracket 续守",
     "| 1〔**355 批 P6 实施摘池·回执 356**〕〔299 批 P7 摘池" in doc),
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
print(f"\n== 357_final_count_check {npass}/{len(checks)} {'ALL PASS' if npass == len(checks) else 'FAIL'}")
raise SystemExit(0 if npass == len(checks) else 1)
