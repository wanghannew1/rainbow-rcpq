# -*- coding: utf-8 -*-
"""363 防复发 v3 机械断言(361 同形第十三波·零池动 declare-only 备料批版):
  四数恒(判例形预书): headline 51==6+1+3+39+2; 池④ 39==强 2+弱 37+未标 0; 池③ 3 恒;
  (a) 158 恒; 迁移串仍系 355 史实「52→51·106→107」(本批零新迁移串=零池动)。
  363 新增: §三 I063/I048 两 P3 行 单363 全族普查短注·QS-族死链普查.md 新档六锚·
  probe363 形制(双锁腿+REQ-WG-quickSearch-Q+栈锚)·seq_lineage363 读自身 log·
  t4_apply363 实体·361 锚全续守·史 bracket 全续守。
"""
import re, pathlib
doc = pathlib.Path("docs/ui-parity/04-gap-总清册.md").read_text(encoding="utf-8")
i063 = pathlib.Path("docs/ui-parity/I063-tdiw.md").read_text(encoding="utf-8")
i048 = pathlib.Path("docs/ui-parity/I048-tdhac.md").read_text(encoding="utf-8")
i065 = pathlib.Path("docs/ui-parity/I065-azaa.md").read_text(encoding="utf-8")
i068 = pathlib.Path("docs/ui-parity/I068-azba.md").read_text(encoding="utf-8")
i122 = pathlib.Path("docs/ui-parity/I122-tdcaw.md").read_text(encoding="utf-8")
zong = pathlib.Path("docs/ui-parity/00-总表.md").read_text(encoding="utf-8")
apjs = pathlib.Path("rcpq-web/src/main/resources/static/js/pages/approval.js").read_text(encoding="utf-8")
qsd = pathlib.Path("docs/ui-parity/QS-族死链普查.md").read_text(encoding="utf-8")
p363 = pathlib.Path("scripts/ddcp363/probe363.py").read_text(encoding="utf-8")
sl363 = pathlib.Path("scripts/ddcp363/seq_lineage363.sh").read_text(encoding="utf-8")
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
arow = next((l for l in lines if l.startswith("| (a) 待补")), "")
a_iface = re.search(r"界面件池 (\d+)〔", arow)
a_ir8 = re.search(r"铁律8 节 2＝(\d+)〔", arow)
a_pool3 = re.search(r"后端过程池 (\d+)〔", arow)
arow_a = int(re.search(r"\| \(a\) 待补 \| \*\*(\d+)\*\*", arow).group(1))
mig = re.search(r"＝pending (\d+→\d+)·已实施 (\d+→\d+)", arow)
p_i063 = next((l for l in lines if "| I063 ③.9 P3 |" in l), "")
p_i048 = next((l for l in lines if "| I048 ③.9 P3 |" in l), "")
s1_i065 = next((l for l in s1 if re.match(r"\|\s*I065", l)), "")
checks = [
    ("A3a §二Σ小节N+I033收编8==节头申报166", main_n == sub_sum + 8 == 166),
    ("(a)行 158 恒(零池动)", arow_a == 158),
    ("迁移串仍系 355 史实 52→51·106→107(零池动·无 363 串·全文恰2=arow+§二节头)",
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
    ("第六断言·界面件池活头==池④节头(363 零池动后仍活)", a_iface and int(a_iface.group(1)) == 39),
    ("第六断言·铁律8 节活头==headline", a_ir8 and int(a_ir8.group(1)) == int(headline)),
    ("第六断言·后端过程池活头==池③", a_pool3 and int(a_pool3.group(1)) == 3),
    ("〔363·T4〕§三 I063 P3 行 单363 全族普查短注(27 configId/186 件+两形分记+新档指向+回执号)",
     "单363 全族普查＝27 configId/186 件全族死链定谳" in p_i063
     and "可编辑形 NPE verbatim＋已选锁形双锁零请求" in p_i063
     and "QS-族死链普查.md" in p_i063 and "回执 20261215-364" in p_i063),
    ("〔363·T4〕§三 I048 P3 行 单363 全族普查定谳短注",
     "单363 全族普查定谳" in p_i048 and "QS-族死链普查.md" in p_i048
     and "回执 20261215-364" in p_i048),
    ("〔363·T4〕QS-族死链普查.md 新档七锚(计数段/NPE 机制/形制两分/双反例/六腿/闭环/挂账列报)",
     "186" in qsd and "353/350" in qsd
     and "qss.getParameters().get(\"value\").toString()" in qsd
     and "静态 meta readonly 键无判据力" in qsd
     and "已选锁形（带出后）" in qsd and ":307" in qsd
     and "六腿运行态实证" in qsd and "全族用户路径死" in qsd
     and "## 七、挂账波候裁输入" in qsd),
    ("〔363·T3〕probe363 形制(双锁腿 locked/REQ-WG-quickSearch-Q/NPE 栈锚/run2 形)",
     "readOnly=true 运行态实拍(已选锁形)" in p363
     and "REQ-WG-quickSearch-Q" in p363
     and "QuickSearchService.query" in p363),
    ("〔363〕seq_lineage363 脚本在册+读自身 log(359 勘正形)",
     "ddcp363/363_seq_lineage.log" in sl363),
    ("〔363·T4〕t4_apply363 脚本实体在册(ls 核实体·360 ①)",
     pathlib.Path("scripts/ddcp363/t4_apply363.py").exists()),
    ("〔363·T4〕qs_census363 脚本实体在册",
     pathlib.Path("scripts/ddcp363/qs_census363.py").exists()),
    ("〔361〕§三 I063 P3 行 单361 活面抽查续守(预填差异+QS 死链 NPE+L7 列集+回执号)",
     "单361 活面抽查＝iwFp 预填三件运行态双实拍" in p_i063
     and "NPE@QuickSearchService.java:44" in p_i063
     and "L7 tc90∩tc40=18 列" in p_i063 and "回执 20261215-362" in p_i063
     and "差异申报候裁勿径改" in p_i063),
    ("〔361〕§三 I048 P3 行 单361 活面抽查续守",
     "单361 活面抽查＝hac report 运行态双实拍" in p_i048
     and "aae011=undefined" in p_i048 and "旧端真实报表渲染在册" in p_i048
     and "注入 aaa030='1' 降级实拍＝非真点击如实申报" in p_i048
     and "回执 20261215-362" in p_i048),
    ("〔361〕I063 册 §⑬ 备案节续守", "## ⑬ 单361 活面静态基线抽查备案" in i063
     and "QuickSearch[tc90_2]错误: null" in i063 and "run7 权威 24/24" in i063),
    ("〔361〕I048 册 §⑬ 备案节续守", "## ⑬ 单361 活面实拍备案" in i048
     and "JS 注入降级" in i048 and "双 configId 独立实测同死" in i048),
    ("〔359〕approval.js 门关形续守(azaaOn: false+onTab 短路+v-if)",
     apjs.count("azaaOn: false") == 1 and 'v-if="st.az.azaaOn"' in apjs
     and "st.az.azaaOn && !st.az.rows.length" in apjs),
    ("〔359〕I065 册 §⑫ 门关备案节续守",
     "## ⑫ 单359 门关备案" in i065 and "案 b 门关" in i065
     and "userTrees.getDataStore" in i065 and "四数不动" in i065),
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
print(f"\n== 363_v3_checks {npass}/{len(checks)} {'ALL PASS' if npass == len(checks) else 'FAIL'}")
raise SystemExit(0 if npass == len(checks) else 1)
