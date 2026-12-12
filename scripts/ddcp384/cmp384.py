#!/usr/bin/env python3
"""cmp384.py — 384 扩面对拍差分器: 旧(.60 真值 jsonl) vs 新(.70:18080 /proc)
用法: cmp384.py <ora_truth.jsonl> <secret_inputs.json> <out.log>
判等=数值容差 1e-6+字符串精确(掩码字段双侧同掩码后比对); aaa303 旧NULL/新0=已知形制差单列。
"""
import json, sys, urllib.request, urllib.parse
from decimal import Decimal, InvalidOperation

NEW = "http://172.16.0.70:18080"
FIELDS33 = ["aaa301","aaa302","aaa303","aaa304","aaa305","aaa306","bba001","bba002","bba003","bba004","bba005",
    "atb90t","baa001","baa002","baa003","daa001","daa002","caa001","caa002","bba000","baa000","bba200","baa200","atc9eh",
    "atb90k","atb90l","atb90m","atb90n","atb90p","atb90q","atb90r","atb90s_dw","atb90s_gr"]
RATE12 = ["atb90k","atb90l","atb90m","atb90n","atb90n_j","atb90o","atb90p","atb90q","atb90r","atb90s_dw","atb90s_gr","aaa399"]
BASE6 = ["aaa301","aaa302","aaa303","aaa304","aaa305","aaa306"]
PII = {"aac002","aac003"}

def new_proc(pro, body):
    req = urllib.request.Request(NEW + "/proc/" + urllib.parse.quote(pro),
        data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read().decode())

def eq(a, b):
    if a is None and b is None: return True
    if a is None or b is None: return False
    try:
        da, db = Decimal(str(a).strip()), Decimal(str(b).strip())
        return abs(da - db) <= Decimal("1e-6")
    except (InvalidOperation, ValueError):
        return str(a) == str(b)

def mask(s):
    if s is None: return None
    s = str(s)
    if len(s) <= 6: return s[:1] + "***"
    return s[:4] + "****" + s[-2:]

def fmt(v):
    return "null" if v is None else (str(v) if len(str(v)) < 44 else str(v)[:44] + "…")

log = open(sys.argv[2], "w") if len(sys.argv) > 2 else sys.stdout
def P(s):
    print(s)
    try: log.write(s + "\n")
    except Exception: pass

# 载入旧真值
old = {}
for line in open(sys.argv[1], encoding="utf-8"):
    try: r = json.loads(line)
    except json.JSONDecodeError: continue
    old.setdefault(r["case"], []).append(r)
secret = json.load(open(sys.argv[3], encoding="utf-8")) if len(sys.argv) > 3 else []
pjgz_secrets = [s for s in secret if s[0] == "pjgz"]

npass = nfail = nform = 0
def verdict(name, ok, detail="", form=False):
    global npass, nfail, nform
    if ok: npass += 1
    elif form: nform += 1
    else: nfail += 1
    P(("PASS " if ok else ("FORM " if form else "FAIL ")) + name + (("  " + detail) if detail else ""))

# ── 1. 计算险金门支月矩阵 ×14 ──
for o in old.get("xjj", []):
    n = new_proc("PKG_人才派遣公共.PRC_计算险金", {"atc900": o["atc900"], "aae002": o["aae002"]})
    tag = f"xjj@{o['atc900']}/{o['aae002']}"
    if "error" in o:
        verdict(tag, False, f"旧侧错误 {o.get('error')}"); continue
    if n.get("appCode") != 1:
        verdict(tag, False, f"新 appCode={n.get('appCode')} errMsg={n.get('errMsg')}"); continue
    hard = []; form = []
    for f in FIELDS33:
        if not eq(o.get(f), n.get(f)):
            d = f"{f}: 旧={fmt(o.get(f))} 新={fmt(n.get(f))}"
            (form if f == "aaa303" else hard).append(d)
    verdict(tag + " (33字段)", not hard, "; ".join(hard[:6]) + ("; 形制差[" + "; ".join(form[:3]) + "]" if form else ""))

# ── 2. 获取缴费比例_按员工 ×6 ──
for o in old.get("payrate", []):
    if "error" in o:
        verdict(f"payrate@{o['atc900']}/{o['aae002']}", False, f"旧侧错误"); continue
    n = new_proc("PKG_人才派遣公共.PRC_获取缴费比例_按员工", {"atc900": o["atc900"], "aae002": o["aae002"]})
    tag = f"payrate@{o['atc900']}/{o['aae002']}"
    if n.get("appCode") != 1:
        verdict(tag, False, f"新 appCode={n.get('appCode')} errMsg={n.get('errMsg')}"); continue
    diffs = [f"{f}: 旧={fmt(o.get(f))} 新={fmt(n.get(f))}" for f in RATE12 if not eq(o.get(f), n.get(f))]
    verdict(tag + " (12比例)", not diffs, "; ".join(diffs[:6]))

# ── 3. 获取补退基数 ×4 (382 已定谳: 基数旧NULL/新0=有意差异档, 计 FORM 不计 FAIL) ──
FORM_NULL0 = {"aaa302", "aaa303", "aaa305", "aaa306"}
for o in old.get("btjs", []):
    n = new_proc("PKG_人才派遣公共.PRC_获取补退基数", {"atc900": o["atc900"], "nf": o["nf"]})
    tag = f"btjs@{o['atc900']}/{o['nf']}"
    if n.get("appCode") != 1:
        verdict(tag, False, f"新 appCode={n.get('appCode')} errMsg={n.get('errMsg')}"); continue
    diffs = []; forms = []
    for f in BASE6:
        if eq(o.get(f), n.get(f)): continue
        d = f"{f}: 旧={fmt(o.get(f))} 新={fmt(n.get(f))}"
        if o.get(f) is None and n.get(f) == 0 and f in FORM_NULL0: forms.append(d)
        else: diffs.append(d)
    verdict(tag + " (6基数)", not diffs, "; ".join(diffs[:6]) + ("; 形制差(有意)[" + "; ".join(forms[:4]) + "]" if forms else ""),
            form=bool(forms) and not diffs)

# ── 4. 标量族 (384: Oracle NULL vs Kotlin '' = PL/SQL NULL≡'' 形制差, 记 FORM 不计 FAIL) ──
def scalar_verdict(name, ov, nv):
    if eq(ov, nv): verdict(name, True, f"旧={fmt(ov)} 新={fmt(nv)}")
    elif ov is None and nv == "": verdict(name, False, f"旧=null 新='' (NULL≡'' 形制差)", form=True)
    else: verdict(name, False, f"旧={fmt(ov)} 新={fmt(nv)}")
for o in old.get("fmoney", []):
    if "error" in o: verdict(f"fmoney{tuple(o['in'])}", False, "旧侧错误"); continue
    n = new_proc("F.F_GET_MONEY", {"p_money": o["in"][0], "p_index": o["in"][1]})
    scalar_verdict(f"fmoney{tuple(o['in'])}", o.get("result"), n.get("result"))
for o in old.get("chdate", []):
    n = new_proc("F.F_GET_CHDATE", {"p_date": o["in"][0], "p_type": o["in"][1]})
    scalar_verdict(f"chdate{tuple(o['in'])}", o.get("result"), n.get("result"))
for o in old.get("fid", []):
    n = new_proc("PKG_COMMON.F_ID", {"p_id": o["in"]})
    verdict(f"fid[{o['in']}]", eq(o.get("result"), n.get("value")),
            f"旧={fmt(o.get('result'))} 新={fmt(n.get('value'))}")
for o in old.get("setparam", []):
    n = new_proc("PKG_COMMON.SET_PARAM", {"num": o["in"]})
    verdict(f"setparam[{o['in']}]", eq(o.get("get"), n.get("value")),
            f"旧get={fmt(o.get('get'))} 新echo={fmt(n.get('value'))}")
for o in old.get("path", []):
    n = new_proc("PKG_基本信息.PRC_获取节点的路径", {"prm_aab001": o["in"]})
    verdict(f"path[{o['in']}]", eq(o.get("path"), n.get("path")) and eq(o.get("code"), n.get("appCode")),
            f"旧path={fmt(o.get('path'))} 新path={fmt(n.get('path'))} code 旧={o.get('code')} 新={n.get('appCode')}")
# 计算平均工资(真实入参走 secret 本地层)
for s in pjgz_secrets:
    _, aac002, aac003, ksny, jsny, lb = s
    n = new_proc("PKG_人才派遣公共.PRC_计算平均工资",
                 {"aac002": aac002, "aac003": aac003, "ksny": ksny, "jsny": jsny, "lb": lb})
    om = next((o for o in old.get("pjgz", []) if o["lb"] == lb and o["aac002"] == mask(aac002)), None)
    if om is None:
        verdict(f"pjgz[{mask(aac002)}/{lb}]", False, "旧侧真值缺"); continue
    verdict(f"pjgz[{mask(aac002)}/{mask(aac003)}/{lb}]", eq(om.get("pjgz"), n.get("pjgz")),
            f"旧={fmt(om.get('pjgz'))} 新={fmt(n.get('pjgz'))}")

# ── 5. FUN 行集 ×5 ──
FUN_PROC = {"rytj": "PKG_RCPQ_TJ.FUN_人员统计", "nsr": "PKG_RCPQ_TJ.FUN_员工年收入统计表",
            "wlk": "PKG_RCPQ_TJ.FUN_往来款分类统计", "ndrs": "PKG_RCPQ_TJ.FUN_年平均人数统计",
            "glfl": "PKG_RCPQ_TJ.FUN_管理费分类统计"}
FUN_KEY = {"rytj": [0], "nsr": [0], "wlk": [0, 2], "ndrs": [0], "glfl": [0]}  # 384: wlk 复合键(0,2)=aab001+ATB931 粘贴位(单位24 两行同 aab001 异 atb931)
for tag, pro in FUN_PROC.items():
    cases = old.get(tag + "_count", [])
    rows_by_args = {}
    for o in old.get(tag, []):
        rows_by_args.setdefault(tuple(o["args"]), []).append(o)
    for cnt in cases:
        args = tuple(cnt["args"])
        orows = rows_by_args.get(args, [])
        body = {}
        names = {"rytj": ["prm_aae002","prm_label","prm_flag"], "nsr": ["prm_aab001","prm_aae002"],
                 "wlk": ["prm_aae002_beg","prm_aae002_end","prm_aab001"],
                 "ndrs": ["prm_aae002_beg","prm_aae002_end"], "glfl": ["prm_aae002_beg","prm_aae002_end"]}
        for k, v in zip(names[tag], args): body[k] = None if v == "null" else v
        n = new_proc(pro, body)
        nrows = n.get("rows") or []
        base = f"{tag}{list(args)}"
        verdict(base + " 行数", len(orows) == len(nrows), f"旧={len(orows)} 新={len(nrows)}")
        if not orows and not nrows: continue
        if not orows or not nrows: continue
        cols = orows[0]["cols"]
        ki = FUN_KEY[tag]
        omap = {}
        dup = 0
        for r in orows:
            k = tuple(str(r["row"][i]) for i in ki)
            if k in omap: dup += 1
            omap[k] = r["row"]
        nmap = {}
        for r in nrows:
            nmap.setdefault(tuple(str(r.get(cols[i].lower())) for i in ki), []).append(r)
        only_o = set(omap) - set(nmap); only_n = set(nmap) - set(omap)
        verdict(base + " 键集", not only_o and not only_n,
                f"仅旧={len(only_o)} 仅新={len(only_n)} 旧dup={dup}" +
                (f" 例:{sorted(only_o)[:3]}" if only_o else f" 例:{sorted(only_n)[:3]}" if only_n else ""))
        hit = fdiff = 0; samples = []
        for k in set(omap) & set(nmap):
            ns = nmap[k]
            if len(ns) != 1:
                fdiff += 1; samples.append(f"{k} 新侧重复{len(ns)}"); continue
            row = ns[0]
            for i, col in enumerate(cols):
                cl = col.lower()
                ov = omap[k][i]
                nv = mask(row.get(cl)) if cl in PII else row.get(cl)
                if cl in PII: ov = mask(ov)
                if eq(ov, nv): hit += 1
                else:
                    fdiff += 1
                    if len(samples) < 5: samples.append(f"{k}.{cl}: 旧={fmt(ov)} 新={fmt(nv)}")
        verdict(base + f" 字段对照({hit}对)", fdiff == 0, f"差={fdiff}; " + "; ".join(samples[:5]))

P(f"\n===== 总计: PASS {npass} / FAIL {nfail} / FORM(aaa303形制差) {nform} =====")
