# -*- coding: utf-8 -*-
"""353 防复发 v3 机械断言(351 同形第八波·实施摘池批版+第六断言第八波):
  四数: headline 52==6+1+3+40+2; 池④ 40==强 3+弱 37+未标 0; 池③ 3 恒。
  第六断言第八波: §三(a) 行内分池活头「界面件池 m」==池④节头 40、
  「铁律8 节 2＝N」==headline 52、后端过程池==池③ 3(353 bracket 前置+活头补钉后仍活)。
  A7/A8(353): 353 bracket 在册＋史 bracket 勿删史(N351=1/N349=1/N347=1/N345=1/N341=4/N339=4)
  ＋I048 P3 行 cell 已实施候验＋§六 I048 降档＋I048 册 §⑪/§⑫＋00-总表 cell。
"""
import re, pathlib
doc = pathlib.Path("docs/ui-parity/04-gap-总清册.md").read_text(encoding="utf-8")
i048 = pathlib.Path("docs/ui-parity/I048-tdhac.md").read_text(encoding="utf-8")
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
five = "五段和 6+1+3+40+2=52 互恰" in doc
five_h53 = "五段和 6+1+3+41+2=53 互恰" in doc
five_h56 = "五段和 6+1+5+42+2=56 互恰" in doc
five_h57 = "五段和 6+1+5+43+2=57 互恰" in doc
pool4 = dict(pools).get("池④ 界面件池")
pool3 = dict(pools).get("池③ 后端过程池")
# 第六断言第八波: §三(a) 行内分池活头对拍 §四(353 bracket 前置+活头补钉后仍活)
arow = next((l for l in lines if l.startswith("| (a) 待补 | **158**")), "")
a_iface = re.search(r"界面件池 (\d+)〔", arow)
a_ir8 = re.search(r"铁律8 节 2＝(\d+)〔", arow)
a_p3 = re.search(r"后端过程池 (\d+)〔", arow)
# 353 自检: bracket 形+史 bracket 勿删史+行 cell+册面+总表
n_main = doc.count("〔**353 批 -1 实施摘池不动总数（判例形·299 先例·唯勘正/结案动总数·本批系实施）")
n_head = doc.count("〔**353 批 -1 实施摘池＝53→52＝「tdhac 消费面＋写键整域批」＝I048 P3 单行强件摘池〔已实施 105→106")
n_pool4 = doc.count("（40 行〔**353 批 -1 实施摘池＝41→40＝「tdhac 消费面＋写键整域批」＝I048 P3 单行强件（强 4→3")
n_one = doc.count("353 批 -1 一步到位＝53→52·界面件池 41→40＝I048 P3 单行强件摘池")
n_total = doc.count("**强 3＋弱 37＋未标 0＝40 行**〔**353 批 -1 实施摘池＝一行强件＝I048 P3")
n_p3cell = doc.count("| I048 ③.9 P3 | (a)→**已实施候验**（353 批·回执 354） | 界面件池（强）→摘池（353 批·回执 354） |")
n_hist = {
    351: doc.count("〔**351 批 -3 摘池不动总数（判例形·299 先例·唯勘正/结案动总数）"),
    349: doc.count("〔**349 批 -1 实施摘池不动总数（299 先例·337/335/345/347 同形"),
    347: doc.count("〔**347 批 -1 实施摘池不动总数（299 先例·337/335/345 同形"),
    345: doc.count("〔**345 批 -3 实施摘池不动总数（299 先例·337/335 同形"),
    341: doc.count("〔**341 批 0 动＝TB90 ghost 清偿第二波＝裁①②兑现批"),
    339: doc.count("〔**339 批 0 动＝TB90 ghost 直连面收尾批"),
}
s6_048 = next((l for l in s6 if re.match(r"\|\s*I048", l)), "")
i_11 = "## ⑪ 兑现（353 批" in i048
i_12 = "## ⑫ 实施备案（353 批" in i048
zong_353 = zong.count("〔**353 批 兑现＝消费面＋写键整域落地摘池＝query.js hac 页签＋统计键红线裁量继承")
zong_353b = zong.count("〔**353 批 兑现摘池＝消费面＋写键整域落地·统计键红线裁量继承零实弹·回执 354**〕")
checks = [
    ("A1 §一去重==65==§六合计申报「64→65」在册", len(i1) == 65 and decl_65, f"去重={len(i1)} 串={decl_65}"),
    ("A2 §六独立I集==§一−{{I033}}(收编入合计=差恰1档)", i6 == i1 - {"I033"}, f"§六={len(i6)} diff={sorted(i6 ^ (i1-{'I033'}))}"),
    ("A3a §二Σ小节N+I033收编8==节头申报166", main_n == sub_sum + 8 == 166, f"节头={main_n} 小节数={len(sub)} ΣN={sub_sum}"),
    ("A3b §六合计行「I033收编8＝174」在册==166+8", tail_174 and main_n + 8 == 174, f"尾串={tail_174}"),
    ("A4a headline==Σ(池①-④+§五单列)==52(五段·实施摘池批)", headline == str(pool_sum) == "52", f"headline={headline} Σ={pool_sum} {[f'{p.split()[0]}{n}' for p, n in pools]}"),
    ("A4b 池④==40==强3+弱37+未标0(实施摘池批 41→40)", pool4 == int(tot) == int(strong)+int(weak)+int(untag) and pool4 == 40, f"池④={pool4} 强{strong}+弱{weak}+未标{untag}={tot}"),
    ("A4c 池③==3 恒(351 摘池后不动)", pool3 == 3, f"池③={pool3}"),
    ("A4d 五段和 6+1+3+40+2=52 串在册(史串 53/56/57 续守)", five and five_h53 and five_h56 and five_h57, f"新串={five} 史53={five_h53} 史56={five_h56} 史57={five_h57}"),
    ("A5(六·第八波) (a)行内活头「界面件池 m」==池④节头40", bool(a_iface) and int(a_iface.group(1)) == pool4 == 40, f"行内={a_iface.group(1) if a_iface else None}"),
    ("A6(六·第八波) (a)行内活头「铁律8 节 2＝N」==headline52", bool(a_ir8) and int(a_ir8.group(1)) == int(headline) == 52, f"行内={a_ir8.group(1) if a_ir8 else None}"),
    ("A6b (a)行内活头「后端过程池 n」==池③节头3", bool(a_p3) and int(a_p3.group(1)) == pool3 == 3, f"行内={a_p3.group(1) if a_p3 else None}"),
    ("A7a 353 bracket 五形在册(§三a+headline+池④+一步到位+合计)",
     n_main == 1 and n_head == 1 and n_pool4 == 1 and n_one == 1 and n_total == 1,
     f"main={n_main} head={n_head} pool4={n_pool4} one={n_one} total={n_total}"),
    ("A7b I048 P3 行 cell 已实施候验+摘池(恰1)", n_p3cell == 1, f"p3cell={n_p3cell}"),
    ("A7c 史 bracket 勿删史(N351=1/N349=1/N347=1/N345=1/N341=4/N339=4)",
     all([n_hist[351] == 1, n_hist[349] == 1, n_hist[347] == 1, n_hist[345] == 1, n_hist[341] == 4, n_hist[339] == 4]),
     f"{n_hist}"),
    ("A7d 迁移串双合法位: arow「＝pending 53→52·已实施 105→106」恰1+headline 内 105→106 恰1+§二节头恰1",
     len(re.findall(r"＝pending 53→52·已实施 105→106", arow)) == 1
     and lines[i4].count("已实施 105→106") == 1,
     f"arow={arow.count('已实施 105→106')} headline={lines[i4].count('已实施 105→106')}"),
    ("A7e 史迁移串续守: 351「＝pending 56→53·已实施 102→105」双位(§三a史+§二I007节头)+349/347/345 单位+337「96→97」",
     doc.count("＝pending 56→53·已实施 102→105") == 2 and doc.count("＝pending 57→56·已实施 101→102") == 1
     and doc.count("＝pending 58→57·已实施 100→101") == 1 and doc.count("＝pending 61→58·已实施 97→100") == 1
     and doc.count("已实施 96→97") >= 2,
     f"351={doc.count('＝pending 56→53·已实施 102→105')} 349={doc.count('＝pending 57→56·已实施 101→102')} 347={doc.count('＝pending 58→57·已实施 100→101')} 345={doc.count('＝pending 61→58·已实施 97→100')}"),
    ("A8a §六 I048 降档行 0〔353 批 -1〕在册", "| 0〔**353 批 -1＝P3 摘池＝已实施候验·回执 354**〕 |" in s6_048, s6_048[:140]),
    ("A8b §二 I048 节头 353 迁移串恰1",
     doc.count("〔**353 批＝P3 摘池＝已实施候验·pending 53→52·已实施 105→106·回执 354**〕") == 1, "节头"),
    ("A8c I048 册 §⑪兑现+§⑫实施备案 双新节", i_11 and i_12, f"§⑪={i_11} §⑫={i_12}"),
    ("A8d 00-总表 I048 双 cell 353 兑现 bracket(来源行恰1+键级行恰1)", zong_353 == 1 and zong_353b == 1, f"a={zong_353} b={zong_353b}"),
]
fails = [c for c in checks if not c[1]]
for name, ok, det in checks:
    print(f"[{'PASS' if ok else 'FAIL'}] {name} :: {det}")
ok = len(checks) - len(fails)
print(f"\n== 353_v3_checks {ok}/{len(checks)} {'ALL PASS' if not fails else 'FAIL'}")
raise SystemExit(0 if not fails else 1)
