#!/usr/bin/env python3
# 单475 T3 批1 前置腿终判(f9 补腿): cand A 层 115 行 → 权威 wire 表(js 调用点实拍图谱)×census 承载×渲染槽形态
# verdict: CUT=池驱动∪承载>0 / DROP-零承载 / DROP-wire无列 / B2-无面板 / B2-固定网格 / SKIP-表单面
import json
from collections import Counter, OrderedDict

BASE = "/home/ubuntu/github/rainbow-rcpq"
cand = json.load(open(f"{BASE}/work/ddcp526/t1_475_cand_list.json"))
rows = [r for r in cand["cand_rows"] if r["layer"] == "A"]

census = {}
for line in open(f"{BASE}/work/ddcp526/t1_475_nonzero_census_r6.txt"):
    p = line.rstrip("\n").split("|")
    if len(p) >= 5:
        census[(p[0], p[1])] = (int(p[2]), int(p[3]), int(p[4]))

# 权威 wire 表(2026-12-20 js 调用点+xa-metadata+控制器实拍图谱·本 session 三迭代定谳)
WIRE = {  # face-prefix -> (table, 渲染槽形态)
    "approval|tdga":     ("aa92",      "nopanel-bear"),      # aa92/aa93 aae036 nonzero=0(试点剔正确)
    "approval|tdgh":     ("aa99",      "nopanel-bear"),
    "approval|tdgi":     ("aa99",      "nopanel-bear"),
    "approval|":        (None,        "cut-done"),          # 试点已落刀 4 面(tdgb/tdgc/tdgg/tdgf·census 全>0 复验)
    "audit|tdbd":       ("v_tc90_tb91","pool"),             # st.qc.show + qcFmt :1158
    "audit|tdad":       ("tb91",       "pool-append"),      # panel :1230(8名无候选)+colOn 逐列模板
    "audit|tdae":       ("tb91",       "pool-append"),      # panel :1299(10名含 bae036)+colOn :1318
    "money|":           ("tb97",       "nopanel"),          # :451 固定列 无面板
    "report|af":        ("tc9w1",      "pool"),             # colShow :617 可追加
    "report|ax":        ("tc9w2",      "pool"),
    "report|be":        ("tc9w2",      "pool"),
    "report|yy":        ("tc9w",       "fixed"),            # :644 固定 7 列无面板
    "report|":          ("tc9w",       "pool"),             # a/b/ag/bo
    "salary|check":     ("tc93",       "nopanel"),          # SW_COLS 固定无面板
    "salary|tddg":      ("tc93",       "panel-literal"),    # panel :1994+literal v-for :1998(面板失效缺陷)
    "salary|tddb":      ("v_ab01_tb90_tb93","wire-cols"),   # wire 列集无候选列
    "salary|tddx":      ("td04",       "pool"),             # panel+colShow(TD04COLS)
    "salary|tddae":     ("tc8m",       "pool"),             # pool 12 名含 aae136
    "special|tc04":     (None,         "nogrid"),           # 无网格
    "special|tc05":     ("tc05",       "pool"),             # QCOLS+colShow
    "special|tc06":     ("tc06",       "pool"),
    "special|tc07":     ("tc07",       "pool"),
    "special|td04":     ("td04",       "nopanel"),          # TDX_COLS 固定无面板
    "tax|aq":           ("tc30",       "wire-cols"),        # tc30 无候选列(main.cols 亦无)
    "tax|ap":           ("tc30",       "wire-cols"),
    "tax|ar":           ("tc30_bp01",  "dyn"),              # /tax/bp01 动态面
    "tax|as":           ("tc30_bp02",  "dyn"),
    "tax|at":           ("tc30_bp03",  "dyn"),
    "tax|br":           ("tc31",       "pool"),             # main.cols 含 aae036+colShow :449
    "tax|bk":           ("tc32_bp",    "nopanel-bear"),     # 已申报回盘 census 0/0
    "tax|i":            ("tc93_ssbp",  "nopanel-bear"),     # 实际税收导入(529勘微④: 真表=tc93_ssbp 无 aae036/aae236 列·tc93_ssbp01 系面 id 混入)
    "tax|j":            ("tc9w_bp01",  "dyn"),              # /tax/db WorkbenchController:649
    "tax|m":            ("tc9w_bp01",  "nopanel"),          # panel :567 8名无候选
    "tdla":             ("tc8m",       "pool"),             # REQ-1b677bd8 stores=tc8mStore/_1→TC8M(三列全承载)·colShow :282
    "unitagr|tdaa":     ("tb90",       "fixed"),            # :634 固定14列(aae036 已显)
    "unitagr|tdab":     ("v_ab01_tb90","pool"),             # colShow :752
    "unitagr|tdac":     ("tb90",       "fixed"),
    "unitfile|azaa":    ("ab01",       "literal"),          # :842 literal 无面板
    "unitfile|azab":    ("ab01",       "literal"),
    "unitfile|azad":     ("ab01",       "pool-nocand"),      # 主网格=i0 colShow 池无候选列
    "unitfile|azad/i0": ("ab01",       "pool-nocand"),      # colShow 池无候选列
    "unitfile|azad/i1": ("ab06",       "panel-literal"),    # panel :1022+literal :1024(AZAD_AB06_COLS 含 aae036)
    "unitfile|azad/i2": ("ab07",       "pool-nocand"),
    "unitfile|azba":    (None,         "form"),
    "yue|":             ("tc90_yy",    "pool"),             # colOn :309+panel(yue 主网格)
    "jishu|hd":         ("aa97",       "wire-cols"),        # SELECT aae002_1..4≠aae236_N 列名族勘误
    "jishu|":           ("aa97",       "nopanel"),
    "yy|":              ("tc90_yy",    "pool"),             # panel :132
}
res = []
for r in rows:
    face, col = r["face"], r["col"]
    wire = next((v for k, v in WIRE.items() if face.startswith(k)), None)
    if wire is None:
        res.append({"face": face, "col": col, "verdict": "UNMAPPED", "note": "无权威映射·人工"}); continue
    tbl, form = wire
    if form in ("cut-done", "nogrid", "form"):
        res.append({"face": face, "col": col, "verdict": {"cut-done":"CUT-DONE","nogrid":"SKIP-无网格","form":"SKIP-表单面"}[form]}); continue
    c = census.get((tbl, col))
    nz = c[2] if c else 0
    if c is None:
        bear = f"{tbl} 无 {col} 行(census)"
        vd = "DROP-wire无列"
    elif nz == 0:
        bear = f"{tbl} nonzero=0/{c[1]}非空/{c[0]}总"
        vd = "DROP-零承载"
    else:
        bear = f"{tbl} nonzero={nz}/{c[1]}非空/{c[0]}总"
        vd = {"pool":"CUT","pool-append":"CUT","panel-literal":"CUT-修面板失效","wire-cols":"DROP-wire无列",
              "nopanel":"B2-无面板","nopanel-bear":"DROP-零承载","fixed":"B2-固定网格","literal":"B2-固定网格","dyn":"B2-动态面","pool-nocand":"SKIP-池无候选"}[form]
        if form == "wire-cols": vd = "DROP-wire无列"
    res.append({"face": face, "col": col, "wire": tbl, "form": form, "bearing": bear, "verdict": vd})

json.dump(res, open(f"{BASE}/work/ddcp526/t1_475_b1_pretui_final.json","w"), ensure_ascii=False, indent=1)
vc = Counter(x["verdict"] for x in res)
print("verdicts:", dict(vc))
byf = OrderedDict()
for x in res: byf.setdefault((x["face"], x.get("wire")), []).append(f"{x['col']}={x['verdict']}")
for (f, t), items in byf.items():
    print(f"{f} [{t}]: {', '.join(items)}")
