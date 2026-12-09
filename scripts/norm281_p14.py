#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""norm281_p14.py — 281 批 P1/P4 补全 norm: 生成可结算单元+更新发放年月 双侧 AFTER 比对
(norm281 血统·ddcp257_norm compare_rows 形制·判据列白名单+豁免册逐列注记)

输入: work/ddcp281/pg_after_281_p14.json + ora_after_281_p14.json(probe_ddcp281_p14 run6
      S+O 链收官态落盘·P1 生成后 P4 改写终态)
判据列: tc8m_gen 21 列(proc 写侧·user_source :3288-:3321 写组逐列)+tc93_a/b 13 列
      (:3273-:3283 银行同步+:3361-:3368 AAE001 改写判据)
豁免册(逐列注记·验收标准 1 豁免=序列+时间):
  atc8m0(序列: PG preflight 后 1e7 保留域 vs ORA 原序列域——**ora 值逐轮 nextval 递变·
  勿作恒锚**(282 验收 Z0 课: run6 时点值 37549 跨轮陈旧·37550 残行实证·探针清场/Z0
  谓词已升格 ∪ atb931 LIKE '281%' 标签谓词防复发))
  baz002(共享发号器同上·逐轮递变勿作恒锚)·aae036(SYSDATE/now() 时间·快照未含=天然豁免面)
  aae017/019/020/022(compare_rows R6 审计族自动豁免·run6 state JSON 显式逐列重比四列全
  SAME=4101/贾悫/吉林省彩虹人才开发咨询服务有限公司/410100000000——显式核锚注记)
用法: python3 scripts/norm281_p14.py [--pg-only]
输出: work/ddcp281/norm281_p14_verdict.json(+_pgonly.json)
"""
import copy, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ddcp257_norm import compare_rows

W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp281"
TC8M_JUDGE = ["atb930", "atb931", "aab001", "aab004", "aaa030", "aaa031", "bbb002",
              "atc8m1", "atc8m2", "isempty", "atc931", "atc937", "atc8g7",
              "atc8m3", "atc8m4", "atc8m5", "aae011", "aae017", "aae019", "aae020", "aae022"]
TC93_JUDGE = ["atc930", "atb900", "atc900", "atb930", "atb931", "aac001", "aae214",
              "atc937", "atc931", "bbb002", "bbb001", "atc93c", "aae001"]


def load(side):
    with open(os.path.join(W, f"{side}_after_281_p14.json"), encoding="utf-8") as f:
        return json.load(f)


def run(pg, ora, tag):
    rows_out, npass = [], 0
    for key, judge in (("tc8m_gen", TC8M_JUDGE), ("tc93_a", TC93_JUDGE), ("tc93_b", TC93_JUDGE)):
        a, b = pg.get(key), ora.get(key)
        if a is None or b is None:
            rows_out.append({"row": key, "verdict": "ONE-SIDED",
                             "detail": "pg" if b is None else "ora"})
            continue
        r = compare_rows(a, b, pk_cols=[], calc_cols=judge)
        ok = r["ndiff"] == 0
        npass += ok
        rows_out.append({"row": key, "verdict": "PASS" if ok else "DIFF", "cols": len(judge),
                         "verdicts": [v for v in r["verdicts"] if v["verdict"] != "same"]})
    return {"tag": tag, "rows": rows_out, "pass": npass, "total": 3}


def main():
    pg_only = "--pg-only" in sys.argv
    pg, ora = load("pg"), load("ora")
    results = [run(pg, ora, "real" if not pg_only else "pgonly-selftest")]
    if pg_only:  # 镜像假 ora=deepcopy(pg)·管线自测(独立落盘不覆真跑)
        results.append(run(pg, copy.deepcopy(pg), "pgonly-mirror"))
    report = {
        "batch": "281·P1 生成可结算单元+P4 更新工资发放年月(P6/P7 主件 norm281 之补)",
        "source": "pg_after_281_p14.json+ora_after_281_p14.json (probe_ddcp281_p14 run6)",
        "judge_cols": {"tc8m_gen": TC8M_JUDGE, "tc93": TC93_JUDGE},
        "exempt_registry": ["atc8m0(序列域差·pg=1e7 保留域/ora=原序列域逐轮 nextval 递变勿作恒锚·"
                            "run6 时点值 37549 跨轮陈旧=282 验收 Z0 课·谓词升格防复发在探针)",
                            "baz002(共享发号器·同上逐轮递变)", "aae036(时间)",
                            "aae017/019/020/022(R6 自动豁免·state JSON 显式重比全 SAME)"],
        "results": results,
        "verdict": "PASS" if all(r["pass"] == r["total"] for r in results) else "FAIL",
    }
    out = os.path.join(W, "norm281_p14_verdict_pgonly.json" if pg_only else "norm281_p14_verdict.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=1)
    for r in results:
        print(f"[{r['tag']}] {r['pass']}/{r['total']} rows pass")
        for row in r["rows"]:
            if row["verdict"] != "PASS":
                print("  ", row["row"], row["verdict"],
                      json.dumps(row.get("cols", row.get("detail")), ensure_ascii=False)[:300])
    print("VERDICT", report["verdict"])
    sys.exit(0 if report["verdict"] == "PASS" else 1)


if __name__ == "__main__":
    main()
