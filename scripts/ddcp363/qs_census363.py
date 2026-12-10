# -*- coding: utf-8 -*-
"""qs_census363.py — 单363 T1/T2 旧 QuickSearch configId 全量静态普查(declare-only)
区域全量计数恒行: JSP 引用出现次数 vs 行数两口径并拍·XML search 节数·唯一值数·三面交叉。
产出: work/ddcp363/qs_census_table.md 初稿(逐 configId 聚合: 引用面/页面族/XML 配置/死活初判基料)。
只读旧仓(rainbowpq)+只读新仓静态·零写入零处置。
"""
import re, pathlib, collections

RQ = pathlib.Path("/home/ubuntu/github/rainbowpq")
X = RQ / "src/main/resources/com/neusoft/lemis/apps/config/QuickSearchConfig.xml"
WEB = RQ / "src/main/webapp"
OUT = pathlib.Path("work/ddcp363")

# ── T1a JSP 引用面(双+单引号 meta 形) ─────────────────────────
ref_pat = re.compile(r"configId\s*[:=]\s*['\"]([^'\"]+)['\"]")
refs = []  # (file, lineno, configId)
for jsp in sorted(WEB.rglob("*.jsp")):
    try:
        lines = jsp.read_text(encoding="utf-8", errors="replace").splitlines()
    except Exception:
        continue
    for i, ln in enumerate(lines, 1):
        for m in ref_pat.finditer(ln):
            refs.append((jsp.relative_to(WEB).as_posix(), i, m.group(1)))
occ_jsp = len(refs)
line_jsp = len({(f, i) for f, i, _ in refs})  # 行数口径(一行可多处·与出现次数两口径并拍)
uniq_jsp = sorted({c for _, _, c in refs})

# 双树口径: webapp/lemis/pages=运行树(8091 实拍 iframe src 锚)/webapp/pages=冗余副本·分别计数
run_refs = [r for r in refs if r[0].startswith("lemis/pages/")]
dup_refs = [r for r in refs if r[0].startswith("pages/")]

# 页面族聚合: 文件名主干第一个 _ 前段(tdiw_dialog_addmodify.jsp→tdiw·azaa_cont.jsp→azaa)
def page_of(f):
    b = f.rsplit("/", 1)[-1].split(".")[0]
    return b.split("_")[0]
by_id = collections.defaultdict(list)
for f, i, c in run_refs:
    by_id[c].append((page_of(f), f, i))

# ── T1b XML 配置面 ──────────────────────────────────────────
xml_txt = X.read_text(encoding="utf-8", errors="replace")
nodes = re.findall(r'<search id="([^"]+)">(.*?)</search>', xml_txt, re.S)
xml_nodes = {nid: body for nid, body in nodes}
xml_lines = xml_txt.count('<search id=')
uniq_xml = sorted(xml_nodes)

def titles_of(popup):
    return re.findall(r"title:'([^']+)'", popup or "")

# ── T1c JS 面(全量对照组) ───────────────────────────────────
js_refs = []
for js in sorted(WEB.rglob("*.js")):
    try:
        t = js.read_text(encoding="utf-8", errors="replace")
    except Exception:
        continue
    for m in ref_pat.finditer(t):
        js_refs.append((js.relative_to(WEB).as_posix(), m.group(1)))

# ── 三面交叉 ────────────────────────────────────────────────
uniq_all = sorted(set(uniq_jsp) | {c for _, c in js_refs})
in_cfg = [c for c in uniq_all if c in xml_nodes]
no_cfg = [c for c in uniq_all if c not in xml_nodes]

# ── 新仓静态通路命中(线索列·非终判) ─────────────────────────
NQ = pathlib.Path(".")
newhits = {}
for c in uniq_all:
    stem = c.split("_", 1)[-1]  # tc90_2→tc90·qs_aa03→aa03
    hits = set()
    for jsf in (NQ / "rcpq-web/src/main/resources/static/js/pages").glob("*.js"):
        t = jsf.read_text(encoding="utf-8", errors="replace")
        for kw in {c, stem} | ({c.replace("qs_", "")} if c.startswith("qs_") else set()):
            if re.search(r"\b" + re.escape(kw) + r"\b", t):
                hits.add(jsf.stem)
    newhits[c] = sorted(hits)

# ── 产出初稿 ────────────────────────────────────────────────
L = []
L.append("# QS 族死链普查初稿(脚本生成·审校后落档)\n")
L.append("## 计数段(区域全量·双树+两口径并拍)\n")
occ_run = len(run_refs)
lines_run = len({(f, i) for f, i, _ in run_refs})
per_line = collections.Counter((f, i) for f, i, _ in run_refs)
multi = {k: v for k, v in per_line.items() if v > 1}
uniq_run = sorted({c for _, _, c in run_refs})
occ_dup = len(dup_refs)
uniq_dup = sorted({c for _, _, c in dup_refs})
L.append(f"- 运行树(lemis/pages)引用出现次数={occ_run}·含引用行数={lines_run}(同行多引用行数={len(multi)}{('·样例='+str(list(multi.items())[:3])) if multi else ''}·两口径差={occ_run-lines_run})")
L.append(f"- 冗余副本树(pages/)引用出现次数={occ_dup}·唯一={len(uniq_dup)}(与运行树唯一集{'全等' if set(uniq_run)==set(uniq_dup) else '不等·差='+str(sorted(set(uniq_run)^set(uniq_dup)))})")
L.append(f"- JS 引用={len(js_refs)}处({'·'.join(sorted({c for _,c in js_refs})) or '零'}·unieap comps-all.js 压缩库内部字符串=域外非业务面)")
L.append(f"- 运行树唯一 configId={len(uniq_run)}·全量唯一(含JS)={len(uniq_all)}")
L.append(f"- XML <search id> 行数={xml_lines}·唯一 id={len(uniq_xml)}(行数 vs 唯一{'恰等' if xml_lines==len(uniq_xml) else '不等'})")
L.append(f"- 三面交叉: 引用∧配置={len(in_cfg)}/{len(uniq_all)}·引用无配置={no_cfg}")
dup = [k for k, v in collections.Counter(n for n, _ in nodes).items() if v > 1]
L.append(f"- XML 重复 id={dup if dup else '无'}\n")
L.append("## 逐 configId 聚合表\n")
L.append("| configId | JSP引用处数 | 页面族 | XML配置 | sql摘要 | popup列(title) | defaultRowNumber | querypolicy | 新仓JS命中(线索) |")
L.append("|---|---|---|---|---|---|---|---|---|")
for c in uniq_all:
    n_refs = sum(1 for _, _, cc in run_refs if cc == c)
    fams = sorted({p for p, _, _ in by_id.get(c, [])})
    node = xml_nodes.get(c)
    if node:
        sql = re.search(r"<sql>(.*?)</sql>", node, re.S)
        pop = re.search(r"<popupConfig>(.*?)</popupConfig>", node, re.S)
        drn = re.search(r"<defaultRowNumber>(.*?)</defaultRowNumber>", node, re.S)
        qp = re.search(r"<querypolicy>(.*?)</querypolicy>", node, re.S)
        sql_s = (sql.group(1).strip()[:60] + ("…" if len(sql.group(1).strip()) > 60 else "")) if sql else "(空)"
        ts = "/".join(titles_of(pop.group(1))[:6]) if pop else ""
        drn_s = drn.group(1).strip() if drn else ""
        qp_s = qp.group(1).strip()[:30] if qp and qp.group(1).strip() else ""
        cfg = "在"
    else:
        sql_s = ts = drn_s = qp_s = ""
        cfg = "**无**"
    L.append(f"| {c} | {n_refs} | {','.join(fams[:8])}{'…' if len(fams)>8 else ''} | {cfg} | {sql_s} | {ts} | {drn_s} | {qp_s} | {','.join(newhits[c])[:60]} |")
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "qs_census_table.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print(f"census done: JSP {occ_jsp}处/{line_jsp}行·uniq_jsp={len(uniq_jsp)}·JS={len(js_refs)}·XML节={xml_lines}·交叉 in_cfg={len(in_cfg)} no_cfg={no_cfg}")
print(f"table → {OUT/'qs_census_table.md'}")
