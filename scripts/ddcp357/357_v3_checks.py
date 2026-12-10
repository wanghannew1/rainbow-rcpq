# -*- coding: utf-8 -*-
"""357 防复发 v3 机械断言(355 同形第十波·零池动纯 UI+文档批版):
  四数恒(判例形预书): headline 51==6+1+3+39+2; 池④ 39==强 2+弱 37+未标 0; 池③ 3 恒;
  (a) 158 恒; 迁移串仍系 355 史实「52→51·106→107」(本批零新迁移串=零池动)。
  第六断言第十波: §三(a) 行内分池活头「界面件池 m」==池④节头 39、
  「铁律8 节 2＝N」==headline 51、后端过程池==池③ 3(355 bracket 后仍活·零池动恒)。
  357 新增: §一 I068 行+§三 P3-2 行 单357 翻案注·I068 册翻案备案节(tabsOn/死证双证/
  ac0d/ac0b 候选休眠)·I122 册勘B/勘C 备案节(setItemValue :113-114·md5=1fdd8d6c)·
  query.js 门关形(tabsOn: false+双 v-if)·ui345 修订锚·seq_lineage357·
  史 bracket 全续守(N355/N353/N351/N349/N347/N345/N341/N339)。
"""
import re, pathlib
doc = pathlib.Path("docs/ui-parity/04-gap-总清册.md").read_text(encoding="utf-8")
i122 = pathlib.Path("docs/ui-parity/I122-tdcaw.md").read_text(encoding="utf-8")
i068 = pathlib.Path("docs/ui-parity/I068-azba.md").read_text(encoding="utf-8")
zong = pathlib.Path("docs/ui-parity/00-总表.md").read_text(encoding="utf-8")
qjs = pathlib.Path("rcpq-web/src/main/resources/static/js/pages/query.js").read_text(encoding="utf-8")
u345 = pathlib.Path("scripts/ddcp345/ui345.py").read_text(encoding="utf-8")
lines = doc.splitlines()
def section(start_pat, end_pat):
    out, on = [], False
    for ln in lines:
        if re.match(start_pat, ln): on = True; continue
        if on and re.match(end_pat, ln): break
        if on: out.append(ln)
    return out
s1 = section(r"^## 一 ", r"^## 二 ")
s2 = section(r"^## 二 ", r"^## 三 ")
def inums(sec):
    s = set()
    for ln in sec:
        if not ln.startswith("| ") or re.match(r"^\|[-\s|]+\|$", ln): continue
        m = re.match(r"\|\s*(I\d{3})(?:-\w+)?\s*\|", ln)
        if m and not ln.startswith("| **合计**"): s.add(m.group(1))
    return s
i1, i6 = inums(s1), inums(section(r"^## 六 ", r"^## 七 "))
s2_head = next(l for l in lines if l.startswith("## 二 "))
main_n = int(re.search(r"## 二 清册主表（(\d+) 行）", s2_head).group(1))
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
arow = next((l for l in lines if l.startswith("| (a) 待补 | **158**")), "")
a_iface = re.search(r"界面件池 (\d+)〔", arow)
a_ir8 = re.search(r"铁律8 节 2＝(\d+)〔", arow)
a_pool3 = re.search(r"后端过程池 (\d+)〔", arow)
arow_a = int(re.search(r"\| \(a\) 待补 \| \*\*(\d+)\*\*", arow).group(1))
mig = re.search(r"＝pending (\d+→\d+)·已实施 (\d+→\d+)", arow)
p6 = next((l for l in lines if "| I122 ③.9 P6 |" in l), "")
s1_i068 = next((l for l in s1 if re.match(r"\|\s*I068", l)), "")
p32 = next((l for l in lines if "| I068 ③.9 P3 |" in l and "tab2add" in l), "")   # run1 课: P3-1/P3-2 两行同前缀| I068 ③.9 P3 |·next() 撞 P3-1=单357 注在 P3-2→加 tab2add 锚(353 批「初版断言取材课」同族)
checks = [
    ("A3a §二Σ小节N+I033收编8==节头申报166", main_n == sub_sum + 8 == 166),
    ("(a)行 158 恒(零池动)", arow_a == 158),
    ("迁移串仍系 355 史实 52→51·106→107(零池动·无 357 串·全文恰2=arow+§二节头·353 批 351 课先例形)",
     mig and mig.group(1) == "52→51" and mig.group(2) == "106→107"
     and doc.count("＝pending 52→51·已实施 106→107") == 2),
    ("headline=51 恒", headline == "51"),
    ("池④=39 恒", dict(pools).get("池④ 界面件池") == 39),
    ("池③=3 恒", dict(pools).get("池③ 后端过程池") == 3),
    ("五段和互恰", pool_sum == int(headline) and i1 and i6),
    ("强 2 弱 37 未标 0=39 恒", (strong, weak, untag, tot) == ("2", "37", "0", "39")),
    ("五段和 51 串在册", "五段和 6+1+3+39+2=51 互恰" in doc),
    ("五段和史串 52/53/56/57 续守勿删史",
     "五段和 6+1+3+40+2=52 互恰" in doc and "五段和 6+1+3+41+2=53 互恰" in doc
     and "五段和 6+1+5+42+2=56 互恰" in doc and "五段和 6+1+5+43+2=57 互恰" in doc),
    ("第六断言·界面件池活头==池④节头(357 零池动后仍活)", a_iface and int(a_iface.group(1)) == 39),
    ("第六断言·铁律8 节活头==headline", a_ir8 and int(a_ir8.group(1)) == int(headline)),
    ("第六断言·后端过程池活头==池③", a_pool3 and int(a_pool3.group(1)) == 3),
    ("I122 P6 行 cell 已实施候验+355 回执锚续守",
     ("(a)→**已实施候验**" in p6) and ("355 批回执 356" in p6) and ("摘池注记" in p6)),
    ("〔357·T3〕§一 I068 行 单357 翻案注+azad 对照+候选休眠",
     "单357 翻案" in s1_i068 and "azad 对照实拍三 tab 全活" in s1_i068
     and "ac0d/ac0b 候选休眠" in s1_i068 and "回执 20261213-358" in s1_i068),
    ("〔357·T3〕§三 P3-2 行 单357 翻案注+removeChild :30-31 勘正",
     "单357 翻案" in p32 and ":30-31" in p32 and "死证双证" in p32
     and "tabsOn=false" in p32),
    ("〔357·T3〕I068 册翻案备案节五锚",
     "## 单357 翻案备案" in i068 and "tabsOn" in i068 and "死证双证" in i068
     and "ac0d/ac0b 铁律8 候选休眠注" in i068
     and "userTrees.getDataStore is not a function" in i068),
    ("〔357·T3〕I068 册 四数不动判例形申报", "四数不动" in i068 and "(a)158" in i068),
    ("〔357·勘B/勘C〕I122 册 §十一 备案节(setItemValue :113-114+md5+两侧同形)",
     "## 十一 勘B/勘C 随件备案" in i122 and "setItemValue(\"atc06z\", \"0\")` :113" in i122
     and "1fdd8d6c7a762154cc19a39ef5976f4c" in i122
     and "253 课形制" in i122 and "本册经全文核查不含该错表述" in i122),
    ("〔357·T1〕query.js 门关形(tabsOn: false+双 v-if+翻案注)",
     qjs.count("tabsOn: false") == 1 and qjs.count('v-if="azba.tabsOn"') == 2
     and "单357" in qjs and "748dbc69" in qjs),
    ("〔357·T1〕零删除自核(休眠资产八族全在 query.js)",
     all(s in qjs for s in ("AZBA_D0_COLS", "AZBA_B0_COLS", "AZBA_DLG_JYBJ", "AZBA_DLG_GZJL",
                             "AZBA_CODE_CATS", "azbaDlgOpen", "azbaTabDel", "azbaGate"))),
    ("〔357·T2〕ui345 修订锚四件+diff 史注",
     "U1-tabs-gate-closed" in u345 and "U4-tab2-closed" in u345
     and "U5-jybj-entry-closed" in u345 and "[357 修订]" in u345),
    ("〔357〕seq_lineage357 脚本在册", pathlib.Path("scripts/ddcp357/seq_lineage357.sh").exists()),
    ("〔357〕legacy_page_probe 脚本在册(azaa/azad 实拍·〔359 挪正〕work/→scripts/ddcp357/)",
     pathlib.Path("scripts/ddcp357/357_legacy_page_probe.py").exists()),
    ("史 bracket N355=1 续守", doc.count("〔**355 批 -1 实施摘池不动总数（判例形·299 先例·唯勘正/结案动总数·本批系实施）") == 1),
    ("史 bracket N353=1 续守", doc.count("〔**353 批 -1 实施摘池不动总数（判例形·299 先例·唯勘正/结案动总数·本批系实施）") == 1),
    ("史 bracket N351=1 续守", doc.count("〔**351 批 -3 摘池不动总数（判例形·299 先例·唯勘正/结案动总数）") == 1),
    ("史 bracket N349=1 续守", doc.count("〔**349 批 -1 实施摘池不动总数（299 先例·337/335/345/347 同形") == 1),
    ("史 bracket N347=1 续守", doc.count("〔**347 批 -1 实施摘池不动总数（299 先例·337/335/345 同形") == 1),
    ("史 bracket N345=1 续守", doc.count("〔**345 批 -3 实施摘池不动总数（299 先例·337/335 同形") == 1),
    ("史 bracket N341=4 续守", doc.count("341 批 0 动＝TB90 ghost 清偿第二波") == 4),
    ("史 bracket N339=4 续守", doc.count("339 批 0 动＝TB90 ghost 直连面收尾批") == 4),
    ("I122 册 §九/§十续守+§十一 新节", "## 九 ③.9 P6 兑现〔355 批" in i122
     and "## 十 实施备案〔355 批〕" in i122),
    ("00-总表 I122 cell 355 兑现 bracket 续守", "355 批 P6 tab1 登记面兑现" in zong),
]
npass = sum(1 for _, ok in checks if ok)
for name, ok in checks:
    print(f"[{'PASS' if ok else 'FAIL'}] {name}")
print(f"\n== 357_v3_checks {npass}/{len(checks)} {'ALL PASS' if npass == len(checks) else 'FAIL'}")
raise SystemExit(0 if npass == len(checks) else 1)
