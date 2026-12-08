#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""w1_norm.py — 263 R-W1·W1 22 键双侧 AFTER 快照比对 harness(ddcp257_norm compare_rows)

输入: work/ddcp263/pg_after_w1.json(probe_write_W2 五步法③ dump_after·row_to_json 全列)
      work/ddcp263/ora_after_w1.json(probe_ddcp263_old O 链同列 dump·待 8091 cookie)
口径: R1~R13 沿 ddcp257_norm; 豁免沿 260(baz 族两侧各自发号=exempt_map/操作者 R12/
      R12-M 镜面对六对自动/审计列族回退 R6); TJ1A.FKEY 方案 A=32hex 同形必过(本表族无
      fkey 列·防御留验证面在 FKEY32 自测)。TDGJ/AZAA/AZAB=同键存量行(twin·pk 相等断言)。
用法: python3 scripts/w1_norm.py [--pg-only 自测(镜像假 ora·管线无害验证)]
输出: work/ddcp263/w1_norm_verdict.json
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ddcp257_norm import compare_rows

W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp263"

# 键族→(参照表, pk 列, ts 列, twin 同键?) — 新增族两侧各自发号=pk 走 R1 域; twin=同键必等
SPECS = {
    "TDGB_new": ("aa94", ["aaa940"], [], False),
    "TDGC_new": ("aa95", ["aaa950"], [], False),
    "TDGG_new": ("aa98", ["id"], [], False),
    "TDGH_new": ("aa99", ["aaa990"], [], False),
    "TDGI_new": ("aa99", ["aaa990"], [], False),
    "TDGJ_mod": ("aa03", ["aaa030"], [], True),
    "AZAA_mod": ("ab01", ["aab001"], [], True),
    "AZAB_mod": ("ab01", ["aab001"], [], True),
}
BAZ_EXEMPT = {"baz001": "两侧各自发号(260 口径 baz 族·SEQ_SYS_BAZ001 双库独立)",
              "baz002": "两侧各自发号(260 口径 baz 族·SEQ_SYS_BAZ002 双库独立)"}

def main():
    from pathlib import Path
    pg = json.load(open(f"{W}/pg_after_w1.json")) if Path(f"{W}/pg_after_w1.json").exists() else {}
    ora = json.load(open(f"{W}/ora_after_w1.json")) if Path(f"{W}/ora_after_w1.json").exists() else {}
    if "--pg-only" in sys.argv:
        ora = {k: dict(v) for k, v in pg.items()}  # 自测: pg 镜像充 ora
    out = {"families": [], "verdict": "PASS"}
    for tag, (table, pk, ts, twin) in SPECS.items():
        prow, orow = pg.get(tag), ora.get(tag)
        if prow is None or orow is None:
            out["families"].append({"family": tag, "table": table, "verdict": "SINGLE_SIDE",
                                    "pg": bool(prow), "ora": bool(orow)})
            out["verdict"] = "SINGLE_SIDE" if out["verdict"] == "PASS" else out["verdict"]
            continue
        vres = compare_rows(prow, orow, pk_cols=pk, ts_cols=tuple(ts),
                            exempt_map=dict(BAZ_EXEMPT))
        verdict = "PASS" if vres["ndiff"] == 0 else "DIFF"
        out["families"].append({"family": tag, "table": table, "verdict": verdict,
                                "diffs": vres["ndiff"], "cols": vres["verdicts"]})
        if verdict == "DIFF":
            out["verdict"] = "DIFF"
    if "--pg-only" in sys.argv:
        out["mode"] = "pg-only-mirror-selftest"
    json.dump(out, open(f"{W}/w1_norm_verdict.json", "w"), ensure_ascii=False, indent=1, default=str)
    for f in out["families"]:
        print(f"{f['verdict']:12s} {f['family']:10s} diffs={f.get('diffs', '-')}")
    print("VERDICT", out["verdict"], "-> work/ddcp263/w1_norm_verdict.json")
    sys.exit(0 if out["verdict"] == "PASS" else 1)

if __name__ == "__main__":
    main()
