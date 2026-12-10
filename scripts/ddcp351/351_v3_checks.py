# -*- coding: utf-8 -*-
"""351 防复发 v3 机械断言(349 同形第十四波·摘池批版+第六断言第七波):
  四数: headline 53==6+1+3+41+2; 池④ 41==强 4+弱 37+未标 0; 池③ 3。
  第六断言第七波: §三(a) 行内分池活头「界面件池 m」==池④节头 41、
  「铁律8 节 2＝N」==headline 53(351 bracket 前置+活头补钉后仍活)。
  A7/A8(351): 351 bracket 在册＋史 bracket 勿删史(N349/N347/N345/N341/N339)+
  M24/M25 行 cell 已实施候验＋M23 判死结案 cell＋I007 册 §⑩/§⑪＋00-总表 cell。
"""
import re, pathlib
doc = pathlib.Path("docs/ui-parity/04-gap-总清册.md").read_text(encoding="utf-8")
i007 = pathlib.Path("docs/ui-parity/I007-tdbd.md").read_text(encoding="utf-8")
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
five = "五段和 6+1+3+41+2=53 互恰" in doc
five_hist = "五段和 6+1+5+42+2=56 互恰" in doc
pool4 = dict(pools).get("池④ 界面件池")
pool3 = dict(pools).get("池③ 后端过程池")
# 第六断言第七波: §三(a) 行内分池活头对拍 §四(351 bracket 前置+活头补钉后仍活)
arow = next((l for l in lines if l.startswith("| (a) 待补 | **158**")), "")
a_iface = re.search(r"界面件池 (\d+)〔", arow)
a_ir8 = re.search(r"铁律8 节 2＝(\d+)〔", arow)
a_p3 = re.search(r"后端过程池 (\d+)〔", arow)
# 351 自检: bracket 形+史 bracket 勿删史+行 cell+册面+总表
n_main = doc.count("〔**351 批 -3 摘池不动总数（判例形·299 先例·唯勘正/结案动总数）")
n_head = doc.count("〔**351 批 -3 摘池＝56→53＝波 D")
n_pool4 = doc.count("（41 行〔**351 批 -1 判死结案摘池＝42→41")
n_pool3 = doc.count("（3 行）〔**351 批 -2＝I007 M24/M25 已实施候验摘池＝5→3")
n_one = doc.count("351 批 -1 一步到位＝56→53")
n_p3cell = doc.count("| (a)→**已实施候验**（181 批已在码")  # M24/M25 两行·cell 实串起于「（181 批已在码」
n_dead = doc.count("| I007 ③.9 M23 | (a)→**判死结案**（351 批")
n_hist = {
    349: doc.count("〔**349 批 -1 实施摘池不动总数（299 先例·337/335/345/347 同形"),
    347: doc.count("〔**347 批 -1 实施摘池不动总数（299 先例·337/335/345 同形"),
    345: doc.count("〔**345 批 -3 实施摘池不动总数（299 先例·337/335 同形"),
    341: doc.count("〔**341 批 0 动＝TB90 ghost 清偿第二波＝裁①②兑现批"),
    339: doc.count("〔**339 批 0 动＝TB90 ghost 直连面收尾批"),
}
s6_007 = next((l for l in s6 if re.match(r"\|\s*I007", l)), "")
s1_007 = next((l for l in s1 if re.match(r"\|\s*I007", l)), "")
i_10 = "## ⑩ 兑现（351 批" in i007
i_11 = "## ⑪ 实施备案（351 批" in i007
zong_351 = zong.count("〔**351 批 兑现＝波 D「tdbd 弹窗级批」")
checks = [
    ("A1 §一去重==65==§六合计申报「64→65」在册", len(i1) == 65 and decl_65, f"去重={len(i1)} 串={decl_65}"),
    ("A2 §六独立I集==§一−{{I033}}(收编入合计=差恰1档)", i6 == i1 - {"I033"}, f"§六={len(i6)} diff={sorted(i6 ^ (i1-{'I033'}))}"),
    ("A3a §二Σ小节N(158)+I033收编8==节头申报166", main_n == sub_sum + 8 == 166, f"节头={main_n} 小节数={len(sub)} ΣN={sub_sum}"),
    ("A3b §六合计行「I033收编8＝174」在册==166+8", tail_174 and main_n + 8 == 174, f"尾串={tail_174}"),
    ("A4a headline==Σ(池①-④+§五单列)==53(五段·摘池批)", headline == str(pool_sum) == "53", f"headline={headline} Σ={pool_sum} {[f'{p.split()[0]}{n}' for p, n in pools]}"),
    ("A4b 池④==41==强4+弱37+未标0(判死结案摘池批 42→41)", pool4 == int(tot) == int(strong)+int(weak)+int(untag) and pool4 == 41, f"池④={pool4} 强{strong}+弱{weak}+未标{untag}={tot}"),
    ("A4c 池③==3(M24/M25 摘池批 5→3)", pool3 == 3, f"池③={pool3}"),
    ("A4d 五段和 6+1+3+41+2=53 串在册(史串 56 续守)", five and five_hist, f"新串={five} 史串={five_hist}"),
    ("A5(六·第七波) (a)行内活头「界面件池 m」==池④节头41", bool(a_iface) and int(a_iface.group(1)) == pool4 == 41, f"行内={a_iface.group(1) if a_iface else None}"),
    ("A6(六·第七波) (a)行内活头「铁律8 节 2＝N」==headline53", bool(a_ir8) and int(a_ir8.group(1)) == int(headline) == 53, f"行内={a_ir8.group(1) if a_ir8 else None}"),
    ("A6b (a)行内活头「后端过程池 n」==池③节头3", bool(a_p3) and int(a_p3.group(1)) == pool3 == 3, f"行内={a_p3.group(1) if a_p3 else None}"),
    ("A7a 351 bracket 五形在册(§三a+headline+池④+池③+一步到位)",
     n_main == 1 and n_head == 1 and n_pool4 == 1 and n_pool3 == 1 and n_one == 1,
     f"main={n_main} head={n_head} pool4={n_pool4} pool3={n_pool3} one={n_one}"),
    ("A7b M24/M25 行 cell 已实施候验×2+M23 判死结案 cell×1", n_p3cell == 2 and n_dead == 1, f"P3cell={n_p3cell} dead={n_dead}"),
    ("A7c 史 bracket 勿删史(N349=1/N347=1/N345=1/N341=4/N339=4·349 v3 同值)",
     n_hist[349] == 1 and n_hist[347] == 1 and n_hist[345] == 1 and n_hist[341] == 4 and n_hist[339] == 4,
     f"{n_hist}"),
    ("A7d 迁移串双合法位: arow「＝pending 56→53·已实施 102→105」恰1+headline 内 102→105 恰1",
     len(re.findall(r"＝pending 56→53·已实施 102→105", arow)) == 1 and arow.count("已实施 102→105") == 1
     and "已实施 102→105" in lines[i4] and lines[i4].count("已实施 102→105") == 1,
     f"arow={arow.count('已实施 102→105')} headline={lines[i4].count('已实施 102→105')}"),
    ("A7e 史迁移串续守: 349「＝pending 57→56·已实施 101→102」+347「58→57·100→101」+345「61→58·97→100」",
     doc.count("＝pending 57→56·已实施 101→102") == 1 and doc.count("＝pending 58→57·已实施 100→101") == 1
     and doc.count("＝pending 61→58·已实施 97→100") == 1 and doc.count("已实施 96→97") >= 2,
     f"349={doc.count('＝pending 57→56·已实施 101→102')} 347={doc.count('＝pending 58→57·已实施 100→101')} 345={doc.count('＝pending 61→58·已实施 97→100')}"),
    ("A8a §一 I007 行=6 在册", "I007-tdbd" in s1_007 and "| 6 |" in s1_007, s1_007[:80]),
    ("A8b §六 I007 行 2〔321〕〔351〕降档在册",
     "| I007 | 6（M15/M20/M22/M23/M24/M25） | 2〔**321 批 M20 勘正摘池·回执 322**〕〔**351 批 -3＝M23 判死结案＋M24/M25 已实施候验摘池·回执 352**〕 |" in s6_007, s6_007[:160]),
    ("A8c §二 I007 节头 351 形(已实施候验3+判死1+(a)2+迁移串)",
     "### I007-tdbd（6 行＝已实施候验 3〔321 批 M20·回执 322＋**351 批 M24/M25·回执 352**〕＋判死结案 1〔**351 批 M23·承 181 甄别判死结案转已实施候验留册**〕＋(a) 2〔M15/M22〕）〔**351 批＝pending 56→53·已实施 102→105**〕" in doc, "节头"),
    ("A8d I007 册 §⑩兑现+§⑪实施备案 双新节", i_10 and i_11, f"§⑩={i_10} §⑪={i_11}"),
    ("A8e 00-总表 I007 cell 351 兑现 bracket(恰1)", zong_351 == 1, f"count={zong_351}"),
]
fails = [c for c in checks if not c[1]]
for name, ok, det in checks:
    print(f"[{'PASS' if ok else 'FAIL'}] {name} :: {det}")
ok = len(checks) - len(fails)
print(f"\n== 351_v3_checks {ok}/{len(checks)} {'ALL PASS' if not fails else 'FAIL'}")
raise SystemExit(0 if not fails else 1)
