#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ddcp257_harness.py — 257 两库对拍·取数→配对→逐列归一→五要素报告 (桥 50e815c 五步法③④⑤)
用法: python3 ddcp257_harness.py <spec.json> [runid后缀]
spec.json:
{"runid":"gate1","title":"门1 夹具自对拍","input_ref":"两侧 tb91 twin atb910=90000001 同值直插",
 "tables":[{"name":"tb91","where":"atb910>=90000000","pk":["atb910"],"match":"pk",
            "code_cols":["atb911"],"ts_cols":["aae036","bae036"],"date_cols":[],"calc_cols":[],
            "exempt":{},"pk_domain_ora":[20000000,99999999],"pk_domain_pg":[20000000,99999999]}]}
match: "pk"(主键直配·双胞胎模式) | "biz:col1,col2"(业务键配对·真点模式,R1 走 pk_domain 断言)
输出: work/ddcp257/<runid>/{pg_*.csv, ora_*.tsv, report.json, report.md}
五要素: ①输入(input_ref+快照命令行) ②输出(双侧 TSV+行数) ③判定(逐列三态+规则号)
        ④豁免(登记+R6/R9 自动面+理由) ⑤结论(PASS/DIFF+差异清单+无主行)"""
import json, csv, subprocess, sys, os, io

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ddcp257_norm as N  # noqa: E402

ROOT = os.path.dirname(HERE)
WORK = os.path.join(ROOT, "work", "ddcp257")
PGCMD = ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq",
         "-At", "-v", "ON_ERROR_STOP=1", "-c"]
JAVA8 = "/usr/lib/jvm/java-8-openjdk-amd64/bin/java"
ORA_CP = ".:/home/ubuntu/github/rainbowpq/src/main/webapp/WEB-INF/lib/ojdbc14.jar"


def snap_pg(table, where, out):
    sql = ("COPY (SELECT * FROM %s WHERE %s) TO STDOUT WITH "
           "(FORMAT csv, HEADER, FORCE_QUOTE *)") % (table, where)
    env = dict(os.environ)
    env["PGPASSWORD"] = os.environ.get("PGPASSWORD", "rcpq_dev")  # 本仓 dev 惯例(CLAUDE.md 在册)
    r = subprocess.run(PGCMD + [sql], capture_output=True, text=True, env=env)
    if r.returncode != 0:
        raise RuntimeError("pg snap fail: " + r.stderr[:400])
    with open(out, "w") as f:
        f.write(r.stdout)
    return sum(1 for _ in csv.reader(io.StringIO(r.stdout))) - 1  # minus header


def snap_ora(table, where, out):
    r = subprocess.run([JAVA8, "-cp", ORA_CP, "DdcpSnap257", table, where, out],
                       capture_output=True, text=True,
                       cwd=os.path.join(ROOT, "scripts", "db"))
    if r.returncode != 0:
        raise RuntimeError("ora snap fail: " + (r.stderr or r.stdout)[:400])
    with open(out) as f:
        lines = [ln for ln in f.read().splitlines() if ln and not ln.startswith("# rows=")]
    return max(0, len(lines) - 1)


def load_rows(path, fmt):
    """→ list[dict]；pg=csv 全引号；ora=tab 分隔(NULL=空串)。"""
    rows = []
    if fmt == "pg":
        with open(path) as f:
            rd = csv.reader(f)
            header = next(rd)
            for rec in rd:
                rows.append(dict(zip(header, rec)))
    else:
        with open(path) as f:
            lines = [ln for ln in f.read().splitlines() if ln and not ln.startswith("# rows=")]
        header = lines[0].split("\t")
        for ln in lines[1:]:
            vals = ln.split("\t")
            vals += [""] * (len(header) - len(vals))  # 尾部缺列=空串兜底
            rows.append(dict(zip(header, vals)))
    return rows


def norm_key(vals, cols):
    return tuple(N.norm_num(vals.get(c, "")) for c in cols)


def pair_rows(a_rows, b_rows, spec):
    """配对返回 (pairs, a_only, b_only)。pk 模式按主键值；biz 模式按业务键。"""
    mcols = spec["pk"] if spec.get("match", "pk") == "pk" else \
        [c.strip() for c in spec["match"].split(":", 1)[1].split(",")]
    bidx = {}
    for b in b_rows:
        bidx.setdefault(norm_key(b, mcols), []).append(b)
    pairs, bused = [], set()
    for a in a_rows:
        k = norm_key(a, mcols)
        cand = [b for b in bidx.get(k, []) if id(b) not in bused]
        if cand:
            bused.add(id(cand[0]))
            pairs.append((a, cand[0]))
        else:
            pairs.append((a, None))
    a_only = [a for a, b in pairs if b is None]
    b_only = [b for b in b_rows if id(b) not in bused]
    matched = [(a, b) for a, b in pairs if b is not None]
    return matched, a_only, b_only


def domain_ok(spec, side, val):
    bands = spec.get("pk_domain_" + side)
    v = N.norm_num(val)
    if v is None or not bands:
        return True  # 未登记域=不断言
    if not isinstance(bands[0], (list, tuple)):
        bands = [bands]  # 向后兼容: 单区间 [lo,hi]
    return any(lo <= v <= hi for lo, hi in bands)  # 多段域(夹具段+发号段并存)


def compare_table(spec, run_dir):
    name = spec["name"]
    pg_csv = os.path.join(run_dir, "pg_%s.csv" % name)
    ora_tsv = os.path.join(run_dir, "ora_%s.tsv" % name)
    npg = snap_pg(name, spec["where"], pg_csv)
    nor = snap_ora(name, spec["where"], ora_tsv)
    a_rows = load_rows(ora_tsv, "ora")  # a=旧侧(Oracle)
    b_rows = load_rows(pg_csv, "pg")    # b=新侧(PG)
    matched, a_only, b_only = pair_rows(a_rows, b_rows, spec)
    code_cols = {c.lower() for c in spec.get("code_cols", [])}
    ts_cols = {c.lower() for c in spec.get("ts_cols", [])}
    date_cols = {c.lower() for c in spec.get("date_cols", [])}
    calc_cols = {c.lower() for c in spec.get("calc_cols", [])}
    exempt_map = spec.get("exempt", {})
    mirror_exempt = spec.get("mirror_exempt", {})
    results = []
    for a, b in matched:
        pkv_ora = ",".join(str(a.get(c, "")) for c in spec["pk"])
        pkv_pg = ",".join(str(b.get(c, "")) for c in spec["pk"])
        if spec.get("match", "pk") == "pk":
            dom = None  # 同 PK 双胞胎: R1 退化为相等检查(值不同即 diff)
        else:
            dom = all(domain_ok(spec, "ora", a.get(c, "")) and
                      domain_ok(spec, "pg", b.get(c, "")) for c in spec["pk"])
        dc = (lambda x, y, _d=dom: _d) if dom is not None else None
        r = N.compare_rows(a, b, pk_cols=tuple(spec["pk"]),
                           calc_cols=tuple(calc_cols), ts_cols=tuple(ts_cols),
                           code_cols=tuple(code_cols), date_cols=tuple(date_cols),
                           exempt_map=exempt_map, domain_check=dc,
                           mirror_exempt=mirror_exempt)
        results.append({"pk_ora": pkv_ora, "pk_pg": pkv_pg, "domain_ok": dom,
                        **r})
    return {"table": name, "ora_rows": nor, "pg_rows": npg, "matched": len(matched),
            "ora_only": [ {c: r.get(c, "") for c in spec["pk"]} for r in a_only ],
            "pg_only":  [ {c: r.get(c, "") for c in spec["pk"]} for r in b_only ],
            "results": results,
            "ndiff_rows": sum(1 for r in results if r["row"] == "DIFF"),
            "ndiff_cols": sum(v["verdict"] == "diff" for r in results for v in r["verdicts"]),
            "n_one_sided_cols": sum(v["verdict"] == "one-sided" for r in results for v in r["verdicts"])}


def md_table_verdicts(t):
    out = []
    for r in t["results"]:
        if r["row"] != "PASS":
            out.append("- 行 ora_pk=%s pg_pk=%s dom=%s → **%s**" %
                       (r["pk_ora"], r["pk_pg"], r["domain_ok"], r["row"]))
            for v in r["verdicts"]:
                if v["verdict"] in ("diff", "one-sided"):
                    out.append("  - `%s` %s %s %s" % (v["col"], v["verdict"],
                               v.get("rule", ""), v.get("detail", "")))
    return "\n".join(out) if out else "(全行逐列一致)"


def write_report(run_dir, title, input_ref, tables):
    ndiff = sum(t["ndiff_rows"] for t in tables)
    nounm = sum(len(t["ora_only"]) + len(t["pg_only"]) for t in tables)
    verdict = "PASS" if ndiff == 0 and nounm == 0 else "DIFF"
    md = ["# 257 对拍报告 · %s" % title, "",
          "## ① 输入", "- %s" % input_ref, "",
          "## ② 输出(双侧快照)"]
    json_tables = []
    for t in tables:
        tally = {}
        for r in t["results"]:
            for v in r["verdicts"]:
                k = "%s/%s" % (v["verdict"], v.get("rule", ""))
                tally[k] = tally.get(k, 0) + 1
        t["rule_tally"] = tally
        md.append("- `%s`: ora=%d 行 / pg=%d 行 / 配对=%d / ora无主=%d / pg无主=%d" %
                  (t["table"], t["ora_rows"], t["pg_rows"], t["matched"],
                   len(t["ora_only"]), len(t["pg_only"])))
        md.append("  - 规则频次: " + " ".join("%s×%d" % (k, c)
                  for k, c in sorted(tally.items())))
        json_tables.append(t)
    md += ["", "## ③ 判定(逐列三态·规则号)"]
    for t in tables:
        md.append("### %s" % t["table"])
        md.append(md_table_verdicts(t))
    md += ["", "## ④ 豁免",
           "- **R12-M 镜面对(真发现#15·259 〇2)**: aae013/017/019/020/022+bae013/017/019/020/022 十列不再 R6 盲豁免, 改跨面语义配对实比六对(013/017/020/022 锚对+011/019 操作者对·跨面优先/同面同值等价/两处皆无=真差); 锚对不等=diff(可 mirror_exempt 登记豁免), 操作者对不等=R12 登记; 镜面对未形成(表缺对偶列)回退 R6 盲豁免",
           "- R3 时间戳族归日比(aae036/bae036)",
           "- R9 单侧列=one-sided 记档不判败(判定清单内逐列标注)",
           "- 登记豁免见 spec exempt(引对照表 ID)", "",
           "## ⑤ 结论", "- **%s** (差异行=%d 无主行=%d)" % (verdict, ndiff, nounm)]
    with open(os.path.join(run_dir, "report.md"), "w") as f:
        f.write("\n".join(md) + "\n")
    with open(os.path.join(run_dir, "report.json"), "w") as f:
        json.dump({"title": title, "input_ref": input_ref, "verdict": verdict,
                   "tables": json_tables}, f, ensure_ascii=False, indent=1)
    return verdict


def main():
    spec_path = sys.argv[1]
    with open(spec_path) as f:
        spec = json.load(f)
    runid = spec["runid"] + (("-" + sys.argv[2]) if len(sys.argv) > 2 else "")
    run_dir = os.path.join(WORK, runid)
    os.makedirs(run_dir, exist_ok=True)
    tables = [compare_table(t, run_dir) for t in spec["tables"]]
    verdict = write_report(run_dir, spec["title"], spec["input_ref"], tables)
    print("VERDICT %s -> %s" % (verdict, run_dir))
    for t in tables:
        print("  %s: ora=%d pg=%d matched=%d diff_rows=%d diff_cols=%d one_sided=%d"
              % (t["table"], t["ora_rows"], t["pg_rows"], t["matched"],
                 t["ndiff_rows"], t["ndiff_cols"], t["n_one_sided_cols"]))
    sys.exit(0 if verdict == "PASS" else 1)


if __name__ == "__main__":
    main()
