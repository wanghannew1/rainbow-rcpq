# -*- coding: utf-8 -*-
"""355 防复发 v3 机械断言(353 同形第九波·实施摘池批版+第六断言第九波):
  四数: headline 51==6+1+3+39+2; 池④ 39==强 2+弱 37+未标 0; 池③ 3 恒。
  第六断言第九波: §三(a) 行内分池活头「界面件池 m」==池④节头 39、
  「铁律8 节 2＝N」==headline 51、后端过程池==池③ 3(355 bracket 前置+活头补钉后仍活)。
  A7/A8(355): 355 bracket 在册＋史 bracket 勿删史(N353=1/N351=1/N349=1/N347=1/N345=1/N341=4/N339=4)
  ＋I122 P6 行 cell 已实施候验＋§六 I122 降档＋I122 册 §九/§十＋00-总表 cell。
"""
import re, pathlib
doc = pathlib.Path("docs/ui-parity/04-gap-总清册.md").read_text(encoding="utf-8")
i122 = pathlib.Path("docs/ui-parity/I122-tdcaw.md").read_text(encoding="utf-8")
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
s2_head = next(l for l in lines if l.startswith("## 二 "))
main_n = int(re.search(r"## 二 清册主表（(\d+) 行）", s2_head).group(1))
s2 = section(r"^## 二 ", r"^## 三 ")
sub = [(m.group(1), int(m.group(2))) for l in s2
       for m in [re.match(r"^### (I\d{3}-\w+)（(\d+) 行", l)] if m]
sub_sum = sum(n for _, n in sub)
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
five = "五段和 6+1+3+39+2=51 互恰" in doc
five_h52 = "五段和 6+1+3+40+2=52 互恰" in doc   # 353 史串续守
five_h53 = "五段和 6+1+3+41+2=53 互恰" in doc   # 351 史串续守
five_h56 = "五段和 6+1+5+42+2=56 互恰" in doc   # 349 史串续守
five_h57 = "五段和 6+1+5+43+2=57 互恰" in doc   # 347 史串续守
pool4 = dict(pools).get("池④ 界面件池")
pool3 = dict(pools).get("池③ 后端过程池")
# 第六断言第九波: §三(a) 行内分池活头对拍 §四(355 bracket 前置+活头补钉后仍活)
arow = next((l for l in lines if l.startswith("| (a) 待补 | **158**")), "")
a_iface = re.search(r"界面件池 (\d+)〔", arow)
a_ir8 = re.search(r"铁律8 节 2＝(\d+)〔", arow)
a_pool3 = re.search(r"后端过程池 (\d+)〔", arow)
arow_a = int(re.search(r"\| \(a\) 待补 \| \*\*(\d+)\*\*", arow).group(1))
mig = re.search(r"＝pending (\d+→\d+)·已实施 (\d+→\d+)", arow)
p6 = next((l for l in lines if "| I122 ③.9 P6 |" in l), "")
p6_ok = ("(a)→**已实施候验**" in p6) and ("355 批回执 356" in p6) and ("摘池注记" in p6)
sec6_122 = next((l for l in s6 if re.match(r"\|\s*I122", l)), "")
s2_122 = next((l for l in lines if l.startswith("### I122-tdcaw")), "")
checks = [
    ("A3a §二Σ小节N+I033收编8==节头申报166", main_n == sub_sum + 8 == 166),
    ("(a)行 158 恒", arow_a == 158),
    ("迁移串=52→51·106→107", mig and mig.group(1) == "52→51" and mig.group(2) == "106→107"),
    ("headline=51", headline == "51"),
    ("池④=39", pool4 == 39),
    ("池③=3 恒", pool3 == 3),
    ("强 2 弱 37 未标 0=39", (strong, weak, untag, tot) == ("2", "37", "0", "39")),
    ("五段和 51 串在册", five),
    ("五段和史串 52/53/56/57 续守勿删史", five_h52 and five_h53 and five_h56 and five_h57),
    ("第六断言·界面件池活头==池④节头", a_iface and pool4 and int(a_iface.group(1)) == pool4),
    ("第六断言·铁律8 节活头==headline", a_ir8 and int(a_ir8.group(1)) == int(headline)),
    ("第六断言·后端过程池活头==池③", a_pool3 and pool3 and int(a_pool3.group(1)) == pool3),
    ("I122 P6 行 cell 已实施候验+355 回执锚", p6_ok),
    ("§二 I122 节头=已实施候验 2", "已实施候验 2" in s2_122 and "355 批 P6 摘池" in s2_122),
    ("§六 I122 降档=1+355 bracket", "355 批 P6 实施摘池·回执 356" in sec6_122 and re.search(r"\|\s*1〔", sec6_122) is not None),
    ("355 bracket 在册(arow)", "355 批 -1 实施摘池不动总数" in arow and "「TC06 tab1 登记表单面全件批」" in arow),
    ("史 bracket N353=1 续守", doc.count("〔**353 批 -1 实施摘池不动总数（判例形·299 先例·唯勘正/结案动总数·本批系实施）") == 1),
    ("史 bracket N351=1 续守", doc.count("〔**351 批 -3 摘池不动总数（判例形·299 先例·唯勘正/结案动总数）") == 1),
    ("史 bracket N349=1 续守", doc.count("〔**349 批 -1 实施摘池不动总数（299 先例·337/335/345/347 同形") == 1),
    ("史 bracket N347=1 续守", doc.count("〔**347 批 -1 实施摘池不动总数（299 先例·337/335/345 同形") == 1),
    ("史 bracket N345=1 续守", doc.count("〔**345 批 -3 实施摘池不动总数（299 先例·337/335 同形") == 1),
    ("史 bracket N341=4 续守", doc.count("341 批 0 动＝TB90 ghost 清偿第二波") == 4),
    ("史 bracket N339=4 续守", doc.count("339 批 0 动＝TB90 ghost 直连面收尾批") == 4),
    ("I122 册 §九兑现+§十备案", "## 九 ③.9 P6 兑现〔355 批" in i122 and "## 十 实施备案〔355 批〕" in i122),
    ("I122 册 铁律8 原生申报在册", "零列改造零 DDL 零网关拦截" in i122 and "LemisBusinessMgrPoJo" in i122),
    ("00-总表 I122 cell 355 兑现 bracket", "355 批 P6 tab1 登记面兑现" in zong),
]
npass = sum(1 for _, ok in checks if ok)
for name, ok in checks:
    print(f"[{'PASS' if ok else 'FAIL'}] {name}")
print(f"\n== 355_v3_checks {npass}/{len(checks)} {'ALL PASS' if npass == len(checks) else 'FAIL'}")
raise SystemExit(0 if npass == len(checks) else 1)
