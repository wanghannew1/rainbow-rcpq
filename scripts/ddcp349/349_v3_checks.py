# -*- coding: utf-8 -*-
"""349 防复发 v3 机械断言(347 同形第十三波·摘池批版+第六断言第六波):
  四数: headline 56==6+1+5+42+2; 池④ 42==强 5+弱 37+未标 0。
  第六断言第六波: §三(a) 行内分池头两活头「界面件池 m」==池④节头 42、
  「铁律8 节 2＝N」==headline 56(349 bracket 前置追加后仍活)。
  A7/A8(349): 349 bracket 六形在册＋史 bracket 勿删史(N347 五形/N345/N341=4/N339=4)+
  P3 行 cell 已实施候验＋I063 册 §⑪/§⑫＋00-总表 cell。
"""
import re, pathlib
doc = pathlib.Path("docs/ui-parity/04-gap-总清册.md").read_text(encoding="utf-8")
i063 = pathlib.Path("docs/ui-parity/I063-tdiw.md").read_text(encoding="utf-8")
i065 = pathlib.Path("docs/ui-parity/I065-azaa.md").read_text(encoding="utf-8")
zong = pathlib.Path("docs/ui-parity/00-总表.md").read_text(encoding="utf-8")
lines = doc.splitlines()
def section(start_pat, end_pat):
    out, on = [], False
    for ln in lines:
        if re.match(start_pat, ln): on = True; continue
        if on and re.match(end_pat, ln): break
        if on: out.append(ln)
    return out
s1 = section(r"^## 一 ", r"^## 二 ")
s6 = section(r"^## 六 ", r"^## 七 ")
def inums(sec):
    s = set()
    for ln in sec:
        if not ln.startswith("| ") or re.match(r"^\|[-\s|]+\|$", ln): continue
        m = re.match(r"\|\s*(I\d{3})(?:-\w+)?\s*\|", ln)
        if m and not ln.startswith("| **合计**"): s.add(m.group(1))
    return s
i1, i6 = inums(s1), inums(s6)
decl_65 = re.search(r"279 批 64→65（I033-tddae 收编立档·在途转正）", doc) is not None
s2_head = next(l for l in lines if l.startswith("## 二 "))
main_n = int(re.search(r"## 二 清册主表（(\d+) 行）", s2_head).group(1))
s2 = section(r"^## 二 ", r"^## 三 ")
sub = [(m.group(1), int(m.group(2))) for l in s2
       for m in [re.match(r"^### (I\d{3}-\w+)（(\d+) 行", l)] if m]
sub_sum = sum(n for _, n in sub)
s6_total_line = next((l for l in s6 if l.startswith("| **合计**")), "")
tail_174 = re.search(r"收编立档型④行 8＝174", s6_total_line) is not None
headline = re.search(r"## 四 分池排波（a 类 (\d+) pending 行）", doc).group(1)
i4 = next(i for i, l in enumerate(lines) if re.match(r"^## 四 ", l))
pools = []
for l in lines[i4:]:
    m = re.match(r"^### (池[①-④][^（]*)（(?:A45 批扩围，)?(\d+) 行", l)
    if m: pools.append((m.group(1), int(m.group(2))))
    m5 = re.match(r"^## 五 [^（]*（(\d+) 行", l)
    if m5: pools.append(("§五单列", int(m5.group(1))))
pool_sum = sum(n for _, n in pools)
m = re.search(r"强 (\d+)＋弱 (\d+)＋未标 (\d+)＝(\d+) 行", doc)
strong, weak, untag, tot = m.groups()
five = "五段和 6+1+5+42+2=56 互恰" in doc
pool4 = dict(pools).get("池④ 界面件池")
# 第六断言第六波: §三(a) 行内分池头两活头对拍 §四(349 bracket 前置追加后仍活)
arow = next((l for l in lines if l.startswith("| (a) 待补 | **158**")), "")
a_iface = re.search(r"界面件池 (\d+)〔", arow)
a_ir8 = re.search(r"铁律8 节 2＝(\d+)〔", arow)
# 349 自检: bracket 六形+史 bracket 勿删史+P3 行 cell+册面+总表
n_main = doc.count("〔**349 批 -1 实施摘池不动总数（299 先例·337/335/345/347 同形")
n_head = doc.count("〔**349 批 -1 实施摘池＝57→56＝波 C")
n_pool = doc.count("（42 行〔**349 批 -1 实施摘池＝43→42")
n_ahead = doc.count("界面件池 42〔**349 批 -1 实施摘池＝43→42")
n_one = doc.count("349 批 -1 一步到位＝57→56")
n_p3 = doc.count("| (a)→**已实施候验**（349 批")
n347_main = doc.count("〔**347 批 -1 实施摘池不动总数（299 先例·337/335/345 同形")
n341 = doc.count("〔**341 批 0 动＝TB90 ghost 清偿第二波＝裁①②兑现批")
n339 = doc.count("〔**339 批 0 动＝TB90 ghost 直连面收尾批")
i_11 = "## ⑪ 349 批 P3 兑现" in i063
i_12 = "## ⑫ 349 批实施备案" in i063
zong_349 = zong.count("〔**349 批 兑现")
s6_63 = next((l for l in s6 if re.match(r"\|\s*I063", l)), "")
checks = [
    ("A1 §一去重==65==§六合计申报「64→65」在册", len(i1) == 65 and decl_65, f"去重={len(i1)} 串={decl_65}"),
    ("A2 §六独立I集==§一−{{I033}}(收编入合计=差恰1档)", i6 == i1 - {"I033"}, f"§六={len(i6)} diff={sorted(i6 ^ (i1-{'I033'}))}"),
    ("A3a §二Σ小节N(158)+I033收编8==节头申报166", main_n == sub_sum + 8 == 166, f"节头={main_n} 小节数={len(sub)} ΣN={sub_sum}"),
    ("A3b §六合计行「I033收编8＝174」在册==166+8", tail_174 and main_n + 8 == 174, f"尾串={tail_174}"),
    ("A4a headline==Σ(池①-④+§五单列)==56(五段·摘池批)", headline == str(pool_sum) == "56", f"headline={headline} Σ={pool_sum} {[f'{p.split()[0]}{n}' for p, n in pools]}"),
    ("A4b 池④==42==强5+弱37+未标0(摘池批 43→42)", pool4 == int(tot) == int(strong)+int(weak)+int(untag) and pool4 == 42, f"池④={pool4} 强{strong}+弱{weak}+未标{untag}={tot}"),
    ("A4c 五段和 6+1+5+42+2=56 串在册", five, "在册"),
    ("A5(六·第六波) (a)行内分池头「界面件池 m」==池④节头42", bool(a_iface) and int(a_iface.group(1)) == pool4 == 42, f"行内={a_iface.group(1) if a_iface else None}"),
    ("A6(六·第六波) (a)行内「铁律8 节 2＝N」==headline 56", bool(a_ir8) and int(a_ir8.group(1)) == int(headline) == 56, f"行内={a_ir8.group(1) if a_ir8 else None} headline={headline}"),
    ("A7 349 bracket 六形在册(§三a/headline/池④节头/(a)行内两活头/一步到位)+史 bracket 勿删史",
     n_main == 1 and n_head == 1 and n_pool == 1 and n_ahead == 1 and n_one == 1
     and n347_main == 1 and n341 == 4 and n339 == 4,
     f"main={n_main} head={n_head} pool={n_pool} ahead={n_ahead} one={n_one} N347={n347_main} N341={n341} N339={n339}"),
    ("A8 册面随动四件在册(P3 cell 已实施候验+I063 册 §⑪§⑫+00-总表 cell+史面续守)",
     n_p3 == 1 and i_11 and i_12 and zong_349 == 1
     and doc.count("| (a)→**已实施候验**（347 批") == 1
     and "## ⑨ 兑现（347 批" in i065 and zong.count("〔**347 批 兑现") == 1,
     f"P3cell349={n_p3} §⑪63={i_11} §⑫63={i_12} 总表349={zong_349} P3cell347={doc.count('| (a)→**已实施候验**（347 批')} 总表347={zong.count('〔**347 批 兑现')}"),
    ("A9 §六 行数降档在册(I063 2→1·I065 3/I068 1/I067 2 史档续守)",
     "1〔**349 批 -1＝P3 实施摘池" in s6_63
     and "3〔**347 批 -1＝P3 实施摘池" in next((l for l in s6 if re.match(r"\|\s*I065", l)), "")
     and "1〔**345 批 -2＝P3-1＋P3-2 实施摘池" in next((l for l in s6 if re.match(r"\|\s*I068", l)), ""), "在册"),
]
allok = True
for tag, ok, det in checks:
    print(f"[{'PASS' if ok else 'FAIL'}] {tag} :: {det}")
    allok &= ok
print(f"\n== 349_v3 {'ALL PASS' if allok else 'FAIL'}")
raise SystemExit(0 if allok else 1)
