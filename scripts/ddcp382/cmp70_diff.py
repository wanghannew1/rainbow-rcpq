#!/usr/bin/env python3
"""cmp70_diff.py — 旧(.60 Oracle 真值 jsonl) vs 新(.70:18080 /proc) 同数据源对比差分器
用法: cmp70_diff.py <ora_truth.jsonl> <out.log>
"""
import json, sys, urllib.request, urllib.parse
from decimal import Decimal, InvalidOperation

NEW = "http://172.16.0.70:18080"
FIELDS33 = ["aaa301","aaa302","aaa303","aaa304","aaa305","aaa306","bba001","bba002","bba003","bba004","bba005",
    "atb90t","baa001","baa002","baa003","daa001","daa002","caa001","caa002","bba000","baa000","bba200","baa200","atc9eh",
    "atb90k","atb90l","atb90m","atb90n","atb90p","atb90q","atb90r","atb90s_dw","atb90s_gr"]
GZB_COLS = ["ATC930","ATC900","AAB001","ATB900","ATB930","ATC931","ATC932","AAC003","AAC002",
    "VALUE1","VALUE2","VALUE3","VALUE4","VALUE5","VALUE6","VALUE7","VALUE8","VALUE9","VALUE10","VALUE11","VALUE12"]

def new_proc(pro, body):
    req = urllib.request.Request(NEW + "/proc/" + urllib.parse.quote(pro),
        data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read().decode())

def eq(a, b):
    """数值容差 1e-6(Decimal), 其余精确; None 互等"""
    if a is None and b is None: return True
    if a is None or b is None: return False
    try:
        da, db = Decimal(str(a).strip()), Decimal(str(b).strip())
        return abs(da - db) <= Decimal("1e-6")
    except (InvalidOperation, ValueError):
        return str(a) == str(b)

def fmt(v):
    return "null" if v is None else (str(v) if len(str(v)) < 40 else str(v)[:40] + "…")

log = open(sys.argv[2], "w")
def P(s):
    print(s); log.write(s + "\n")

old = {"xjj": {}, "gzb": {"38973": [], "40518": []}, "glffl": []}
for line in open(sys.argv[1], encoding="utf-8"):
    try:
        r = json.loads(line)
    except json.JSONDecodeError:
        continue  # 旧侧 ORA 多行错误串内嵌裸换行致残行(全部 atc90d 错误例·内容已另行在档)
    if r["case"] == "xjj": old["xjj"][r["atc900"]] = r
    elif r["case"] == "gzb": old["gzb"][r["unit"]].append(r["row"])
    elif r["case"] == "glffl": old["glffl"].append(r["row"])

npass = nfail = 0
def verdict(name, ok, detail=""):
    global npass, nfail
    npass += ok; nfail += (not ok)
    P(("PASS " if ok else "FAIL ") + name + (("  " + detail) if detail else ""))

# ── Face2b: 计算险金 ×6 ──
for atc900, o in sorted(old["xjj"].items()):
    if "error" in o:
        verdict(f"xjj@{atc900}", False, f"旧侧错误 {o.get('error')}"); continue
    n = new_proc("PKG_人才派遣公共.PRC_计算险金", {"atc900": atc900, "aae002": o["aae002"]})
    diffs = []
    if n.get("appCode") != 1:
        diffs.append(f"appCode={n.get('appCode')} errMsg={n.get('errMsg')}")
    else:
        for f in FIELDS33:
            if not eq(o.get(f), n.get(f)):
                diffs.append(f"{f}: 旧={fmt(o.get(f))} 新={fmt(n.get(f))}")
    verdict(f"xjj@{atc900}/{o['aae002']} (33字段)", not diffs, "; ".join(diffs[:6]))

# ── Face3a: FUN_工资表 ×2 单位 ──
GZB_KEYS = ["atc930","atc900","aab001","atb900","atb930","atc931","atc932","aac003","aac002",
            "value1","value2","value3","value4","value5","value6","value7","value8","value9","value10","value11","value12"]
for unit, orows in sorted(old["gzb"].items()):
    n = new_proc("PKG_RCPQ_TJ.FUN_工资表", {"prm_atb930": unit, "prm_aae002": "202611"})
    nrows = n.get("rows") or []
    verdict(f"gzb@{unit} 行数", len(orows) == len(nrows), f"旧={len(orows)} 新={len(nrows)}")
    omap, ndup = {}, 0
    for r in orows:
        k = r[0]
        if k in omap: ndup += 1
        omap[k] = r
    nmap = {}
    for r in nrows:
        nmap.setdefault(str(r.get("atc930")), []).append(r)
    only_old = set(omap) - set(nmap); only_new = set(nmap) - set(omap)
    verdict(f"gzb@{unit} 键集(atc930)", not only_old and not only_new,
            f"仅旧={len(only_old)} 仅新={len(only_new)} 旧dup={ndup}" +
            (f" 例:{sorted(only_old)[:3]}" if only_old else f" 例:{sorted(only_new)[:3]}" if only_new else ""))
    fdiff = fmiss = fhit = 0; samples = []
    for k in set(omap) & set(nmap):
        o_, ns = omap[k], nmap[k]
        if len(ns) != 1:
            fmiss += 1; samples.append(f"{k} 新侧重复{len(ns)}"); continue
        row = ns[0]
        for i, col in enumerate(GZB_KEYS):
            ov = o_[i]
            nv = None if col.upper() in ("VALUE1", "VALUE2") and row.get(col) == "" else row.get(col)
            if eq(ov, nv): fhit += 1
            else:
                fdiff += 1
                if len(samples) < 5: samples.append(f"{k}.{col}: 旧={fmt(ov)} 新={fmt(nv)}")
    verdict(f"gzb@{unit} 字段对照({fhit}对)", fdiff == 0 and fmiss == 0,
            f"差={fdiff} 异常={fmiss}; " + "; ".join(samples[:5]))

# ── Face3b: FUN_管理费分项明细汇总 ──
n = new_proc("PKG_RCPQ_TJ.FUN_管理费分项明细汇总", {"prm_aae002": "202611"})
nrows = n.get("rows") or []
verdict("glffl 行数", len(old["glffl"]) == len(nrows), f"旧={len(old['glffl'])} 新={len(nrows)}")
nmap = {str(r.get("seq")): r for r in nrows}
GL = ["value1","value2","value3","value4","value5","value6","value7","value8","value9","value10","value11","value12","value13","value14"]
gl_hits = 0; gl_diffs = []
for orow in old["glffl"]:
    seq = orow[0]
    nr = nmap.get(seq)
    if nr is None:
        gl_diffs.append(f"{seq}: 新侧缺行"); continue
    for i, col in enumerate(GL, start=1):
        if eq(orow[i], nr.get(col)): gl_hits += 1
        else: gl_diffs.append(f"{seq}.{col}: 旧={fmt(orow[i])} 新={fmt(nr.get(col))}")
verdict("glffl 字段对照", not gl_diffs, f"对={gl_hits} 差={len(gl_diffs)}; " + "; ".join(gl_diffs[:6]))

P(f"\n===== 总计: PASS {npass} / FAIL {nfail} =====")
log.close()
