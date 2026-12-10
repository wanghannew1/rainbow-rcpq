# -*- coding: utf-8 -*-
"""337 防复发 v3 机械断言(335 同形·数锚 337 批更新版+第六断言首波):
  §一档位表=65 档; §六计数对账=64 独立行(I033 系 279 批收编入合计行无独立行);
  §二清册主表=61 个 ### 小节, 节头申报 166 行 == Σ小节标题申报 N(158) ＋ I033 收编 8;
  §六合计行申报链尾=「＝174」(166 主数字＋I033 8); §四 headline==Σ(池①-④＋§五单列五段)==池④==强+弱。
  337 数锚: headline 61 == 6+1+5+47+2; 池④ 47 == 强 10+弱 37+未标 0。
  第六断言(337 首波·恒行): §三(a) 行内分池头活头实数「界面件池 m」==池④节头 N、「铁律8 节 2＝N」==headline
  (正则提取实数对拍·防行内分池头与 §四 脱钩)。
  注: §六逐行「清册行数」现值和＝历史链 174 经各批摘池衰减后的现值, 非不变量, 不设断言。
"""
import re, pathlib
doc = pathlib.Path("docs/ui-parity/04-gap-总清册.md").read_text(encoding="utf-8")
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
# §二: 节头申报 N + Σ小节标题 N
s2_head = next(l for l in lines if l.startswith("## 二 "))
main_n = int(re.search(r"## 二 清册主表（(\d+) 行）", s2_head).group(1))
s2 = section(r"^## 二 ", r"^## 三 ")
sub = [(m.group(1), int(m.group(2))) for l in s2
       for m in [re.match(r"^### (I\d{3}-\w+)（(\d+) 行", l)] if m]
sub_sum = sum(n for _, n in sub)
# §六合计行: 「＝174」申报串
s6_total_line = next((l for l in s6 if l.startswith("| **合计**")), "")
tail_174 = re.search(r"收编立档型④行 8＝174", s6_total_line) is not None
# §四: headline + 五池 N + 池④强/弱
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
five = re.search(r"五段和 6\+1\+5\+47\+2=61 互恰", doc) is not None
pool4 = dict(pools).get("池④ 界面件池")
# 第六断言: §三(a) 行内分池头活头实数对拍 §四(337 首波)
arow = next((l for l in lines if l.startswith("| (a) 待补 | **158**")), "")
a_iface = re.search(r"界面件池 (\d+)〔", arow)
a_ir8 = re.search(r"铁律8 节 2＝(\d+)〔", arow)
checks = [
    ("A1 §一去重==65==§六合计申报「64→65」在册", len(i1) == 65 and decl_65, f"去重={len(i1)} 串={decl_65}"),
    ("A2 §六独立I集==§一−{{I033}}(收编入合计=差恰1档)", i6 == i1 - {"I033"}, f"§六={len(i6)} diff={sorted(i6 ^ (i1-{'I033'}))}"),
    ("A3a §二Σ小节N(158)+I033收编8==节头申报166", main_n == sub_sum + 8 == 166, f"节头={main_n} 小节数={len(sub)} ΣN={sub_sum}"),
    ("A3b §六合计行「I033收编8＝174」在册==166+8", tail_174 and main_n + 8 == 174, f"尾串={tail_174}"),
    ("A4a headline==Σ(池①-④+§五单列)==61(五段)", headline == str(pool_sum) == "61", f"headline={headline} Σ={pool_sum} {[f'{p.split()[0]}{n}' for p, n in pools]}"),
    ("A4b 池④==47==强10+弱37+未标0", pool4 == int(tot) == int(strong)+int(weak)+int(untag) and pool4 == 47, f"池④={pool4} 强{strong}+弱{weak}+未标{untag}={tot}"),
    ("A4c 五段和 6+1+5+47+2=61 串在册", five, "在册"),
    ("A5(新·六) (a)行内分池头「界面件池 m」==池④节头47", bool(a_iface) and int(a_iface.group(1)) == pool4 == 47, f"行内={a_iface.group(1) if a_iface else None}"),
    ("A6(新·六) (a)行内「铁律8 节 2＝N」==headline 61", bool(a_ir8) and int(a_ir8.group(1)) == int(headline) == 61, f"行内={a_ir8.group(1) if a_ir8 else None} headline={headline}"),
]
allok = True
for tag, ok, det in checks:
    print(f"[{'PASS' if ok else 'FAIL'}] {tag} :: {det}")
    allok &= ok
print(f"\n== 337_v3 {'ALL PASS' if allok else 'FAIL'}")
raise SystemExit(0 if allok else 1)
