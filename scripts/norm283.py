#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""norm283.py — 283 批(费用清单窗族 P12-P15+银行报盘 P5/P8·PKG_费用结算.PRC_生成费用清单)
双侧 AFTER 快照比对(norm281 血统·ddcp257_norm compare_rows 形制·判据列白名单+豁免册逐列注记)

输入: work/ddcp283/pg_after_283.json + ora_after_283.json(probe_ddcp283 run15/16 幂等双跑
      S+O 链快照落盘·快照点=S04 后(P13 确认态)/O02 后(同态 ORA 侧))
形制: 281 夹具=两侧同源同值 INSERT→判据列(proc 写侧·附旧源实文 user_source PKG_费用结算
      PACKAGE BODY :9448-:9805 行号)逐列实比。
豁免册(验收标准 1=仅序列+时间·逐列注记):
  atb960/baz001/baz002(TB96 三发号器: PG seq_* 1e7 段 vs ORA 原序列域·逐轮 nextval 递变
  勿作恒锚——282 Z0 课同形)·aae036(TB96 经办时间 SYSDATE/now())·aae236(TC93 确认时间)
  ·aaa040(AA04 发号: PG seq 从 42 起 vs ORA 原序列域 63——两侧各自序列域)
判据内要害面: atb961/964/965 NULL 传播三列(283 批 run14 T1a 实锚→回源 :9567 裸 SUM 无 NVL
  →TdSettleLegs.kt COALESCE 加严面忠实化修复)双侧同 NULL; atb963 费率支(tb90ae='04'→
  aa01.aaa005=GWWB 双侧 0.06·:9575); atb96z='1'/atb96y='0'; TC93 六件套 aae214/211/217/
  219/220/222+联动 atc05z。
用法: python3 scripts/norm283.py [--pg-only 自测(镜像假 ora=deepcopy pg·管线无害验证)]
输出: work/ddcp283/norm283_verdict.json(+_pgonly.json)
"""
import copy, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ddcp257_norm import compare_rows

W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp283"

TB96_COLS = ["atb960", "baz001", "baz002", "atb930", "atb931", "aab001", "aab004",
             "aaa030", "aaa031", "atc937", "aae002", "atb961", "atb962", "atb96z",
             "aae013", "aae011", "aae017", "aae036", "aae019", "aae020", "aae022",
             "atb963", "atb964", "atb965", "atb96y"]
TB96_EXEMPT = {"atb960", "baz001", "baz002", "aae036"}   # 三发号器+时间(豁免册)
TC93_COLS = ["aae214", "aae211", "aae217", "aae219", "aae220", "aae222", "aae236",
             "atc93p", "atc93x3", "keys_1", "atc93w", "atc93g"]
TC93_EXEMPT = {"aae236"}
AA04_COLS = ["aaa040", "aaa041", "aaa042", "type", "atb930", "aae001"]
AA04_EXEMPT = {"aaa040"}
TC05_COLS = ["atc05z", "aae002", "atb930"]


def load(side):
    with open(os.path.join(W, f"{side}_after_283.json"), encoding="utf-8") as f:
        return json.load(f)


def run(pg, ora, tag):
    rows_out, npass = [], 0
    # T1a tb96 头(单行)
    a, b = (pg["tb96"] or [None])[0], (ora["tb96"] or [None])[0]
    if a is None or b is None:
        rows_out.append({"row": "tb96", "verdict": "ONE-SIDED"})
    else:
        r = compare_rows(a, b, pk_cols=[],
                         calc_cols=[c for c in TB96_COLS if c not in TB96_EXEMPT],
                         exempt_map={c: "283 豁免册: 发号器列(PG 1e7 段 vs ORA 原序列域·"
                                          "逐轮 nextval 递变勿作恒锚——282 Z0 课同形)"
                                     for c in ("atb960", "baz001", "baz002")})
        ok = r["ndiff"] == 0
        npass += ok
        rows_out.append({"row": "tb96", "verdict": "PASS" if ok else "DIFF",
                         "cols": len(TB96_COLS) - len(TB96_EXEMPT),
                         "verdicts": [v for v in r["verdicts"] if v["verdict"] != "same"]})
    # T1b tc93 九行多重集(判据值齐性·行身不可键控——probe run14 课)
    # 豁免列(aae236 时钟差)在排序键内掩零——否则钟差错位整个多重集对齐;
    # 数值列尾零归一(R5 形: '0.00'≡'0'·BigDecimal scale 差非行为差)。
    def _nv(v):
        try:
            return round(float(v), 9)
        except (TypeError, ValueError):
            return str(v)
    key = lambda rows: sorted(
        tuple(("" if c in TC93_EXEMPT else _nv(r.get(c))) for c in TC93_COLS)
        for r in rows)
    pk, ok_ = key(pg["tc93"]), key(ora["tc93"])
    d9 = []
    if len(pk) != len(ok_):
        d9.append(f"行数 pg={len(pk)} ora={len(ok_)}")
    for i, (ra, rb) in enumerate(zip(pk, ok_)):
        for c, va, vb in zip(TC93_COLS, ra, rb):
            if va != vb:
                d9.append(f"row{i}.{c}: pg={va!r} ora={vb!r}")
    npass += not d9
    rows_out.append({"row": "tc93_x9_multiset", "verdict": "PASS" if not d9 else "DIFF",
                     "rows": len(pk), "cols": len(TC93_COLS) - len(TC93_EXEMPT),
                     "diffs": d9[:6]})
    # T1c tc05 联动(单行)
    a, b = (pg["tc05"] or [None])[0], (ora["tc05"] or [None])[0]
    if a is None or b is None:
        rows_out.append({"row": "tc05", "verdict": "ONE-SIDED"})
    else:
        r = compare_rows(a, b, pk_cols=[], calc_cols=TC05_COLS)
        ok = r["ndiff"] == 0
        npass += ok
        rows_out.append({"row": "tc05", "verdict": "PASS" if ok else "DIFF",
                         "verdicts": [v for v in r["verdicts"] if v["verdict"] != "same"]})
    # T1d aa04(P15·快照点 aa04 双侧空=both-absent 形亦 PASS·O07/S11 后行已清)
    a, b = (pg["aa04"] or [None])[0], (ora["aa04"] or [None])[0]
    if a is None and b is None:
        rows_out.append({"row": "aa04", "verdict": "both-absent(快照点双侧无行·P15 写面由探针 "
                                                  "S11/S12/S13+O07 步内实锚·norm 面天然豁免)"})
        npass += 1
    elif a is None or b is None:
        rows_out.append({"row": "aa04", "verdict": "ONE-SIDED", "detail": "pg" if b is None else "ora"})
    else:
        r = compare_rows(a, b, pk_cols=[],
                         calc_cols=[c for c in AA04_COLS if c not in AA04_EXEMPT],
                         exempt_map={"aaa040": "283 豁免册: AA04 发号(两侧各自序列域)"})
        ok = r["ndiff"] == 0
        npass += ok
        rows_out.append({"row": "aa04", "verdict": "PASS" if ok else "DIFF",
                         "verdicts": [v for v in r["verdicts"] if v["verdict"] != "same"]})
    return {"tag": tag, "rows": rows_out, "pass": npass, "total": 4}


def main():
    pg_only = "--pg-only" in sys.argv
    pg, ora = load("pg"), load("ora")
    results = [run(pg, ora, "real" if not pg_only else "pgonly-selftest")]
    if pg_only:  # 镜像假 ora=deepcopy(pg)·管线自测(277 形制: 独立落盘不覆真跑)
        results.append(run(pg, copy.deepcopy(pg), "pgonly-mirror"))
    report = {
        "batch": "283·费用清单窗族 P12-P15+银行报盘 P5/P8(PRC_生成费用清单+T4 消费面)",
        "source": "pg_after_283.json+ora_after_283.json (probe_ddcp283 run15/16 幂等双跑)",
        "judge_cols": {"tb96": TB96_COLS, "tc93": TC93_COLS, "tc05": TC05_COLS, "aa04": AA04_COLS},
        "exempt_registry": ["atb960/baz001/baz002(TB96 三发号器·PG 1e7 段 vs ORA 原序列域逐轮递变勿作恒锚)",
                            "aae036/aae236(时间)", "aaa040(AA04 发号·两侧各自序列域)"],
        "results": results,
        "verdict": "PASS" if all(r["pass"] == r["total"] for r in results) else "FAIL",
    }
    out = os.path.join(W, "norm283_verdict_pgonly.json" if pg_only else "norm283_verdict.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=1)
    for r in results:
        print(f"[{r['tag']}] {r['pass']}/{r['total']} blocks pass")
        for row in r["rows"]:
            if row["verdict"] not in ("PASS", "both-absent(快照点双侧无行·P15 写面由探针 "
                                                 "S11/S12/S13+O07 步内实锚·norm 面天然豁免)"):
                print("  ", row["row"], row["verdict"],
                      json.dumps(row.get("verdicts", row.get("diffs", row.get("detail"))),
                                 ensure_ascii=False)[:300])
    print("VERDICT", report["verdict"])
    sys.exit(0 if report["verdict"] == "PASS" else 1)


if __name__ == "__main__":
    main()
