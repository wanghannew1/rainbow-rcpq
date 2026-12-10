# -*- coding: utf-8 -*-
"""359 防复发 v3 机械断言(357 同形第十一波·零池动纯 UI+文档批版):
  四数恒(判例形预书): headline 51==6+1+3+39+2; 池④ 39==强 2+弱 37+未标 0; 池③ 3 恒;
  (a) 158 恒; 迁移串仍系 355 史实「52→51·106→107」(本批零新迁移串=零池动)。
  359 新增: §一 I065 行+§三 I065 P3 行 单359 门关注(状态不回池=azba 判例形)·
  I065 册 §⑫ 门关备案节(案 b/userTrees 死证/数据面活维持/T4 对照表/四数不动/
  ui347_pre359 md5)·approval.js 门关形(azaaOn: false+v-if+单359 注)·零删除自核
  (azaa 域休眠资产全在)·ui347 修订锚·probe347 API 层零修订形制·seq_lineage359·
  挪正锚(scripts/ddcp357 legacy probe+scripts/ddcp359 widgets probe)·史 bracket 全续守。
"""
import re, pathlib
doc = pathlib.Path("docs/ui-parity/04-gap-总清册.md").read_text(encoding="utf-8")
i065 = pathlib.Path("docs/ui-parity/I065-azaa.md").read_text(encoding="utf-8")
i068 = pathlib.Path("docs/ui-parity/I068-azba.md").read_text(encoding="utf-8")
i122 = pathlib.Path("docs/ui-parity/I122-tdcaw.md").read_text(encoding="utf-8")
zong = pathlib.Path("docs/ui-parity/00-总表.md").read_text(encoding="utf-8")
qjs = pathlib.Path("rcpq-web/src/main/resources/static/js/pages/query.js").read_text(encoding="utf-8")
apjs = pathlib.Path("rcpq-web/src/main/resources/static/js/pages/approval.js").read_text(encoding="utf-8")
u347 = pathlib.Path("scripts/ddcp347/ui347.py").read_text(encoding="utf-8")
p347 = pathlib.Path("scripts/ddcp347/probe347.py").read_text(encoding="utf-8")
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
s1_i065 = next((l for l in s1 if re.match(r"\|\s*I065", l)), "")
p_i065 = next((l for l in lines if "| I065 ③.9 P3 |" in l), "")
checks = [
    ("A3a §二Σ小节N+I033收编8==节头申报166", main_n == sub_sum + 8 == 166),
    ("(a)行 158 恒(零池动)", arow_a == 158),
    ("迁移串仍系 355 史实 52→51·106→107(零池动·无 359 串·全文恰2=arow+§二节头)",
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
    ("第六断言·界面件池活头==池④节头(359 零池动后仍活)", a_iface and int(a_iface.group(1)) == 39),
    ("第六断言·铁律8 节活头==headline", a_ir8 and int(a_ir8.group(1)) == int(headline)),
    ("第六断言·后端过程池活头==池③", a_pool3 and int(a_pool3.group(1)) == 3),
    ("〔359·T3〕§一 I065 行 单359 门关注(终裁案 b+死证双证+状态不回池)",
     "单359 门关翻案" in s1_i065 and "回执 358 候裁 2 终裁案 b" in s1_i065
     and "userTrees.getDataStore" in s1_i065 and "状态不回池" in s1_i065
     and "回执 20261214-360" in s1_i065),
    ("〔359·T3〕§三 I065 P3 行 门关注+azaaOn+判例形锚",
     "单359 门关注记" in p_i065 and "状态不回池（azba P3-1/P3-2 判例形）" in p_i065
     and "azaaOn=false UI 门关休眠" in p_i065 and "复活=azaaOn 改 true 一处" in p_i065),
    ("〔359·T3〕I065 册 §⑫ 门关备案节六锚(终裁/死证/T1 三落点/T4 对照表/数据面/四数)",
     "## ⑫ 单359 门关备案" in i065 and "案 b 门关" in i065
     and "init_tree :12" in i065 and "azaaOn: false" in i065 and "azaaOn：false" not in i065
     and "新旧两侧可见件逐件对照表" in i065 and "probe347 21/21" in i065
     and "四数不动" in i065 and "ui347_pre359.py.bak" in i065
     and "6a95477d422adf9a67a1f7988f3ff6e7" in i065),
    ("〔359·T3〕I065 册 T5 挪正+357_legacy_probe 无实体勘误申报锚",
     "T5 挪正＋勘误申报" in i065 and "无脚本实体" in i065),
    ("〔359·T1〕approval.js 门关形(azaaOn: false+onTab 短路+v-if+单359 注)",
     apjs.count("azaaOn: false") == 1 and 'v-if="st.az.azaaOn"' in apjs
     and "单359 门关" in apjs and "st.az.azaaOn && !st.az.rows.length" in apjs),
    ("〔359·T1〕零删除自核(azaa 域休眠资产全在 approval.js)",
     all(s in apjs for s in ("loadAz", "newAz", "saveAz", "loadContacts", "saveContact",
                             "AZCOLS", "pickAz", "azaaAab00aGates",
                             "REQ-azaa_cont-ab01Store-query", "REQ-azaa_cont-ab01Store-Update",
                             "REQ-azaa_dialog_contact-ab07Store-query",
                             "REQ-azaa_dialog_contact-ab07Store-save", "azaa-next-aab00a"))),
    ("〔359·T2〕ui347 修订锚(门关形四腿+修订史+留底 md5)",
     "U0-pane-shell-gate-closed" in u347 and "U1-tab-zero-request" in u347
     and "U2-entries-unreachable" in u347 and "U3-dataplane-alive" in u347
     and "[359 修订]" in u347 and "ui347_pre359.py.bak" in u347),
    ("〔359·T2〕probe347 API 层零修订形制(无 playwright=纯 API 数据面)",
     "playwright" not in p347 and "urllib" in p347),
    ("〔359〕seq_lineage359 脚本在册+读自身 log 勘正",
     pathlib.Path("scripts/ddcp359/seq_lineage359.sh").exists()
     and "ddcp359/359_seq_lineage.log" in pathlib.Path("scripts/ddcp359/seq_lineage359.sh").read_text(encoding="utf-8")),
    ("〔359·T5〕挪正锚两件(legacy probe→scripts/ddcp357·widgets probe→scripts/ddcp359)",
     pathlib.Path("scripts/ddcp357/357_legacy_page_probe.py").exists()
     and pathlib.Path("scripts/ddcp359/359_azaa_widgets_probe.py").exists()),
    ("〔357〕azba 注记全续守(§一 I068+§三 P3-2+I068 册+I122 册)",
     "单357 翻案" in doc and "tabsOn=false" in doc
     and "## 单357 翻案备案" in i068 and "## 十一 勘B/勘C 随件备案" in i122),
    ("史 bracket N355=1 续守", doc.count("〔**355 批 -1 实施摘池不动总数（判例形·299 先例·唯勘正/结案动总数·本批系实施）") == 1),
    ("史 bracket N353=1 续守", doc.count("〔**353 批 -1 实施摘池不动总数（判例形·299 先例·唯勘正/结案动总数·本批系实施）") == 1),
    ("史 bracket N351=1 续守", doc.count("〔**351 批 -3 摘池不动总数（判例形·299 先例·唯勘正/结案动总数）") == 1),
    ("史 bracket N349=1 续守", doc.count("〔**349 批 -1 实施摘池不动总数（299 先例·337/335/345/347 同形") == 1),
    ("史 bracket N347=1 续守", doc.count("〔**347 批 -1 实施摘池不动总数（299 先例·337/335/345 同形") == 1),
    ("史 bracket N345=1 续守", doc.count("〔**345 批 -3 实施摘池不动总数（299 先例·337/335 同形") == 1),
    ("史 bracket N341=4 续守", doc.count("341 批 0 动＝TB90 ghost 清偿第二波") == 4),
    ("史 bracket N339=4 续守", doc.count("339 批 0 动＝TB90 ghost 直连面收尾批") == 4),
    ("I122 P6 行 cell 已实施候验续守+铁律8 原生锚",
     "I122 ③.9 P6" in doc and "(a)→**已实施候验**" in next(l for l in lines if "| I122 ③.9 P6 |" in l)),
    ("00-总表 I122 cell 355 兑现 bracket 续守", "355 批 P6 tab1 登记面兑现" in zong),
    ("史迁移串续守: 353 完整串1+headline 片段+351 双位+349/347/345 单位+337 96→97",
     doc.count("＝pending 53→52·已实施 105→106") == 1
     and len(re.findall(r"已实施 105→106", next(l for l in lines if l.startswith("## 四 ")))) == 1
     and doc.count("＝pending 56→53·已实施 102→105") == 2
     and doc.count("＝pending 57→56·已实施 101→102") == 1
     and doc.count("＝pending 58→57·已实施 100→101") == 1
     and doc.count("＝pending 61→58·已实施 97→100") == 1
     and doc.count("已实施 96→97") >= 2),
]
npass = sum(1 for _, ok in checks if ok)
for name, ok in checks:
    print(f"[{'PASS' if ok else 'FAIL'}] {name}")
print(f"\n== 359_v3_checks {npass}/{len(checks)} {'ALL PASS' if npass == len(checks) else 'FAIL'}")
raise SystemExit(0 if npass == len(checks) else 1)
