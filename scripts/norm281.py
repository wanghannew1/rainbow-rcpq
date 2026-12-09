#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""norm281.py — 281 批(tddae 工资实发·PRC_工资提交_批量 五支 flag)双侧 AFTER 快照比对
harness(ddcp257_norm compare_rows 血统·277 norm 形制)

输入: work/ddcp281/pg_after_281.json + ora_after_281.json(probe_ddcp281 run14/15 S+O 链
      收官态落盘·键=atc8m0·列=CMP_COLS 17 判据列全量)
形制: 281 夹具=两侧同源同值 INSERT(非抄改源行)→无夹具源行指纹面差异——判据列
      (proc 写侧·附旧源实文 user_source :1251-:1376 行号)17 列逐列实比;
      时间列 aae136/aae236=验收标准 1 豁免列(仅序列+时间), 快照未含=天然豁免面。
      行→flag 族归属注记(run14 终态: A/C/E flag'1'·D flag'2' 后'0'·F 吞行支'0'待确认…
      详见 verdict 附注)。
用法: python3 scripts/norm281.py [--pg-only 自测(镜像假 ora=深拷 pg·管线无害验证)]
输出: work/ddcp281/norm281_verdict.json
注: 本 norm 判据行全在 1e9 显式夹具键域(双侧同值 INSERT·无 proc 发号面)——ORA 原序列域
    逐轮 nextval 递变勿作恒锚之课(282 验收 Z0·37550 残行)不暴露于本 norm; 探针
    probe_ddcp281.py 清场/Z0 谓词已升格 ∪ atb931 LIKE '281%' 标签谓词防复发(单 283 T1)。
"""
import copy, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ddcp257_norm import compare_rows

W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp281"

ROWS = ["10991511", "10991512", "10991513", "10991514",
        "10991515", "10991516", "10991517", "10999999"]
# 判据列=proc 写侧(user_source PKG_财务 body :1251-:1376 六件写组逐支映射):
#   flag'1'/'2' 写 atc8m3+aae111/117/119/120/122(+aae136 时间=豁免列)·
#   flag'3' 写 atc8m4+atc8m5·flag'4'/'5' 写 atc8m3+aae211/217/219/220/222(+aae236 豁免)
JUDGE = ["atc8m3", "atc8m4", "atc8m5", "isempty", "bbb002", "atc8m1", "atc8m2",
         "aae111", "aae117", "aae119", "aae120", "aae122",
         "aae211", "aae217", "aae219", "aae220", "aae222"]
# isempty/bbb002/atc8m1/atc8m2=seed 输入面(两侧同值同源·比等于夹具指纹恒等)=同值实比无害
FAMILY = {  # run14/15 终态行→触发腿注记(非判据·归档面)
    "10991511": "A: flag'1' 提交(S1 四行串拒回滚后 S10 空白段幂等重写'1'+O9b 对称)",
    "10991512": "B: flag'1' 提交(S1 回滚成员·S10 重写'1')",
    "10991513": "C: flag'1' 拒(m3 已'1'·S2/S5 两轮拒=门稳定)→终态'1'",
    "10991514": "D: flag'2' 取消提交(S4 回滚成员·S5 后 S 链 flag'2' 置'0')",
    "10991515": "E: flag'3' 桶(S6)+flag'4' 逆(S7)+flag'9' 越界 no-op(S9)",
    "10991516": "G: flag'4' 逆(S7)",
    "10991517": "H: flag'5' 逆(S8)",
    "10999999": "F: 吞行支(SELECT INTO 失败行内块跳行·S3/O3 实拍·不存在→'0'待确认原状)",
}


def load(side):
    with open(os.path.join(W, f"{side}_after_281.json"), encoding="utf-8") as f:
        d = json.load(f)
    for k in d:
        assert k in FAMILY, f"未知行键 {k}(夹具册外行漏进快照)"
    return d


def run(pg, ora, tag):
    rows_out, npass = [], 0
    for k in ROWS:
        a, b = pg.get(k), ora.get(k)
        if a is None and b is None:
            rows_out.append({"row": k, "family": FAMILY[k],
                             "verdict": "both-absent(吞行支 F 形·两侧一致不落)"})
            npass += 1
            continue
        if a is None or b is None:
            rows_out.append({"row": k, "family": FAMILY[k], "verdict": "ONE-SIDED",
                             "detail": "pg" if b is None else "ora"})
            continue
        r = compare_rows(a, b, pk_cols=[], calc_cols=JUDGE)
        ok = r["ndiff"] == 0
        npass += ok
        rows_out.append({"row": k, "family": FAMILY[k], "verdict": "PASS" if ok else "DIFF",
                         "cols": r["verdicts"]})
    return {"tag": tag, "rows": rows_out, "pass": npass, "total": len(ROWS)}


def main():
    pg_only = "--pg-only" in sys.argv
    pg = load("pg")
    ora = load("ora")
    results = [run(pg, ora, "real" if not pg_only else "pgonly-selftest")]
    if pg_only:  # 镜像假 ora=deepcopy(pg)·管线自测(277 形制: 独立落盘不覆真跑)
        results.append(run(pg, copy.deepcopy(pg), "pgonly-mirror"))
    report = {
        "batch": "281·tddae 工资实发 PRC_工资提交_批量 五支",
        "source": "pg_after_281.json+ora_after_281.json (probe_ddcp281 run14/15)",
        "judge_cols": JUDGE,
        "ts_exempt": ["aae136", "aae236", "atc8g7 输入面同值"],
        "results": results,
        "verdict": "PASS" if all(r["pass"] == r["total"] for r in results) else "FAIL",
    }
    out = os.path.join(W, "norm281_verdict_pgonly.json" if pg_only else "norm281_verdict.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=1)
    for r in results:
        print(f"[{r['tag']}] {r['pass']}/{r['total']} rows pass")
        for row in r["rows"]:
            if row["verdict"] not in ("PASS",):
                print("  ", row["row"], row["verdict"],
                      json.dumps(row.get("cols", row.get("detail")), ensure_ascii=False)[:300])
    print("VERDICT", report["verdict"])
    sys.exit(0 if report["verdict"] == "PASS" else 1)


if __name__ == "__main__":
    main()
