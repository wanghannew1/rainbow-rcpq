# -*- coding: utf-8 -*-
"""355 final_count_check(353 形·实施摘池批版·迁移串分锚续守):
  迁移串「pending 52→51·已实施 106→107」(355 批史实·判例形)三合法位(arow+headline+§二节头)各恰 1。
  史迁移串「pending 53→52·已实施 105→106」(353)「56→53·102→105」(351)「57→56·101→102」(349)
  「58→57·100→101」(347)「61→58·97→100」(345)「96→97」(337)续守勿删史。
  355 专项随记: I122 P6 行 cell(铁律8 原生+承载形变+已实施候验+摘池)++活头补钉(池③3/池④39/
  铁律8 51)+§六 I122 降档(299 漏随补钉如实记)+发号先查结案随记面。
  四数: (a) 158 恒/pending 52→51/池④ 40→39(强 3→2)/池③ 3 恒/五段和 51。
"""
import re, pathlib
doc = pathlib.Path("docs/ui-parity/04-gap-总清册.md").read_text(encoding="utf-8")
i122 = pathlib.Path("docs/ui-parity/I122-tdcaw.md").read_text(encoding="utf-8")
zong = pathlib.Path("docs/ui-parity/00-总表.md").read_text(encoding="utf-8")
lines = doc.splitlines()
headline_ln = next(l for l in lines if l.startswith("## 四 分池排波"))
pool4_ln = next(l for l in lines if l.startswith("### 池④"))
pool3_ln = next(l for l in lines if l.startswith("### 池③"))
arow_ln = next(l for l in lines if l.startswith("| (a) 待补"))
s2_122 = next(l for l in lines if l.startswith("### I122-tdcaw"))
def cnt_line(line, pat): return len(re.findall(pat, line))
sec6, on = [], False
for l in lines:
    if re.match(r"^## 六 ", l): on = True; continue
    if on and re.match(r"^## 七 ", l): break
    if on: sec6.append(l)
s6_122 = next((l for l in sec6 if re.match(r"\|\s*I122", l)), "")
m_p6 = next((l for l in lines if "| I122 ③.9 P6 |" in l), "")
checks = [
    ("headline pending=51(§四行锚定)", cnt_line(headline_ln, r"a 类 51 pending 行") == 1),
    ("池④节头=39(### 池④行锚定)", cnt_line(pool4_ln, r"（39 行〔") == 1),
    ("池③节头=3 恒", cnt_line(pool3_ln, r"（3 行") == 1),
    ("arow 158 恒+迁移串 52→51·106→107 恰1",
     cnt_line(arow_ln, r"\*\*158\*\*") == 1
     and len(re.findall(r"＝pending 52→51·已实施 106→107", arow_ln)) == 1),
    ("headline 内 106→107 恰1", cnt_line(headline_ln, r"已实施 106→107") == 1),
    ("§二 I122 节头 片段 106→107 恰1(第三合法位·353 形=片段非完整串)", cnt_line(s2_122, r"已实施 106→107") == 1),
    ("五段和 51 串(新)+52/53/56/57(史)续守",
     "五段和 6+1+3+39+2=51 互恰" in doc and "五段和 6+1+3+40+2=52 互恰" in doc
     and "五段和 6+1+3+41+2=53 互恰" in doc and "五段和 6+1+5+42+2=56 互恰" in doc
     and "五段和 6+1+5+43+2=57 互恰" in doc),
    ("强/弱合计新串「强 2＋弱 37＋未标 0＝39 行」恰1",
     doc.count("强 2＋弱 37＋未标 0＝39 行") == 1),
    ("合计行 353 史值 bracket 续守(强 4→3·池④ 41→40·五段和 52)", 
     doc.count("强 4→3·池④ 41→40·五段和 6+1+3+40+2=52 互恰") >= 1),
    ("I122 P6 行 cell 已实施候验(恰1)+铁律8 原生锚",
     cnt_line(m_p6, r"\(a\)→\*\*已实施候验\*\*") == 1 and "铁律8 原生＝删除 aae100→'0' 逻辑删＝零列改造零 DDL 零网关拦截" in m_p6),
    ("§六 I122 降档 1+双 bracket(299 漏随补钉如实记)",
     cnt_line(s6_122, r"\| 1〔\*\*355 批 P6 实施摘池·回执 356\*\*〕〔299 批 P7 摘池") == 1),
    ("I122 册 §九/§十双新节", "## 九 ③.9 P6 兑现〔355 批" in i122 and "## 十 实施备案〔355 批〕" in i122),
    ("I122 册 seq 先查结案+地板健康在册", "零抬段需求" in i122 and "seq_tc06_atc060" in i122),
    ("00-总表 I122 cell 兑现 bracket", zong.count("355 批 P6 tab1 登记面兑现") == 1),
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
print(f"\n== 355_final_count_check {npass}/{len(checks)} {'ALL PASS' if npass == len(checks) else 'FAIL'}")
raise SystemExit(0 if npass == len(checks) else 1)
