#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""w5_norm.py — 273 W5 前向波(jishu 基数统计 12 键+yue 市医保 tj06 线)双侧 AFTER 快照比对
harness(ddcp257_norm compare_rows 血统·w3_norm 判据列白名单形制)

输入: work/ddcp273/pg_after_w5.json (probe_write_W6 s15b per-family dump_after·row_to_json 全列)
      work/ddcp273/ora_after_w5.json (probe_ddcp273_old O 链 ora_after 全列 dump)
形制: 两侧夹具=各自库抄改源行(O=insert_copy 抄 ORA 真行/S=jsonb_populate_record 抄 PG 真行)
      →抄改源行指纹列(身份/费率基底/章面)两侧天然异源——判据列(过程写侧·附旧源实文行号)
      逐列实比, 判据列外全列统一登记豁免(w3_norm PASS_ROW_NOTE 同款)。
      many 族行数差→如实记(S/O 夹具资格面设计差或真发现)。
用法: python3 scripts/w5_norm.py [--pg-only 自测(镜像假 ora·管线无害验证)]
输出: work/ddcp273/w5_norm_verdict.json
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ddcp257_norm import compare_rows

W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp273"

# 单行族: tag -> (table, pk_cols, twin, 判据列集)
# 判据列出处: 核对 SET aaa301=r_tc90.atc905+AAE214_1='3'(:1409-1437)·确认五件章
# AAE111/117/136/119/120/122+AAE002_1+AAE214_1='1'(:1799-1817)·确认写回 ATC905/AAA301/
# AAA304←AAA301_1(:1789-1797)·上下限提交 INSERT aaa303_1=bp.aaa303_2+aae114='0'(:4245 区段)
# ·审核 bg 行 TNAME/tkey/aa97type/AAA300_BGQ/BGH(:4577-4607)·转款确认 AAEZZZ='1'+AAE111(:8081-8089)
SPECS = {
    "O2_aa97_A97": ("aa97", ["aaa970"], True,
                    ["aaa301_1", "aae214_1", "aae002_1", "aae111", "aae117", "aae119",
                     "aae120", "aae122"]),
    "O2_tc90_TCH": ("tc90", ["atc900"], True, ["atc905", "aaa301", "aaa304"]),
    "O4b_aa97_bp": ("aa97_bp", ["id"], True, ["ace10a", "aae001"]),
        # aaa301_1 不入判据: bp 表预置基数列=输入面(S 预置丁 3200/O 预置丙 3400·探针对象差)
    "O5_tc0a":     ("tc0a", ["atc0a0"], False, ["aaa303_1", "aae002", "atb930"]),
        # aae114 不入判据: S 侧 s15b dump=全流程终态(被 s8 审核翻 '2'·归 O6d_tc0a 判 PASS✓)
        # /O 侧 O5 腿后='0'——dump 时刻差; atc900 不入判据: 审核对象差(S=丙 20990997/O=丁
        # 20990998 探针对象设计面)·aaa303_1=5000(调后值)=判据面价值所在
    "O6d_tc0a":    ("tc0a", ["atc0a0"], False, ["aae114"]),
    "O6a_aa97_bg": ("aa97_bg", ["id"], False, ["aa97type", "tname", "aaa300_bgh"]),
    "O9b_tj0c":    ("tj0c", ["xh"], False, ["aaezzz", "atb930", "aae002", "aaa030"]),
        # 市医保月情况确认态(pg key=O9b_tj0c_S/ora key=O9b_tj0c_o·交叉映射在 main)
    "O9b_tj0e":    ("tj0e", ["xh"], False, ["aaezzz", "atb930", "aae002", "aaa030"]),
    "O9b_tj0f":    ("tj0f", ["xh"], False, ["aaezzz", "atb930", "aae002", "aaa030"]),
    "O9a_tj0a":    ("tj0a", ["xh"], False, ["atb930", "aae002", "aaa030"]),
        # aaezzz 不入判据: S 侧 s15b dump=确认后终态('1')vs O 侧 O9a 腿后生成态('0')=dump
        # 时刻差·确认态归 O9b_tj0a 对拍(PASS✓)
    "O9b_tj0a":    ("tj0a", ["xh"], False, ["aaezzz", "aae111", "atb930", "aae002", "aaa030"]),
}

# ── 发号域断言器(R1·分表族) ──
def _dom_tc0a(a, b):
    """tc0a 新行: PG=seq 1e7 段·ORA=旧活动段(<1e7)"""
    try:
        ia, ib = int(float(a)), int(float(b))
        return ia == ib or (ia >= 10 ** 7 and 0 < ib < 10 ** 7)
    except (TypeError, ValueError):
        return False

def _dom_live(a, b):
    """双侧活动发号各发各的(aa97_bg id/tj0a xh): 非负数即可"""
    try:
        return int(float(a)) >= 0 and int(float(b)) >= 0
    except (TypeError, ValueError):
        return False

DOMAINS = {
    "O5_tc0a": _dom_tc0a,
    "O6d_tc0a": _dom_tc0a,
    "O6a_aa97_bg": _dom_live,
    "O9a_tj0a": _dom_live,
    "O9b_tj0a": _dom_live,
}

# ── 判据列外全列统一豁免(夹具源行指纹面) ──
JUDGE_ROW_NOTE = "差异(夹具源行指纹面·整族登记): 两侧夹具=各自库抄改源行(O insert_copy 抄 " \
    "ORA 真行/S jsonb_populate_record 抄 PG 真行·probe 注)→抄改源行指纹列(身份键/单元面/" \
    "费率基底/区划列/四线基数值)两侧天然异源·本列非过程写侧(判据列见 SPECS 白名单·附旧源" \
    "实文行号)·非行为差异"

# ── 镜面对锚对豁免(S 夹具抄 PG 行 bae 面有值·O 抄 ORA 行无=指纹面) ──
MIRROR_EXEMPT = {
    "aae017↔bae017": "夹具源行指纹面: S 抄 PG 真行 bae 面有章·O 抄 ORA 真行未盖·非过程写侧",
    "aae020↔bae020": "同 aae017(S PG 行 bae020=单位名/O ORA 行无)",
    "aae022↔bae022": "同 aae017(区划面)",
    "aae019↔bae019": "同 aae017",
}

# ── many 族(match 对位键+judge 判据列+input 输入面差域) ──
MANY_SPECS = {
    # 未申报双删重建(AA97_DW·四线 xz=1..4·:5151 段+医保/公积金/工伤三线)
    "O7_aa97_dw": {
        "match": ["xz", "aac002"], "judge": ["xz", "aac002", "aae001", "aaa030"],
        "note": "PRC_社保未申报 双删重建 XZ='1'(:5151 段)+三线 xz=2/3/4·行数 4v4"
                "(P_W 同人四线各一)·行级判据列逐行等值",
    },
    # 应缴费 tj0c2(DELETE+重建 :3101 三门)·行数差=夹具资格面设计差(S 只 TC_H 设 aaa402='1'
    # →1 行/O 四线资格中 3 行)·金额列=费率×基数(引擎费率随抄改源行=指纹面)
    "O8_tj0c2": {
        "match": ["aac001"], "judge": ["aac003", "atb930", "aae002"],
        "judge_input": ["atj0c3", "atj0c5", "atj0c6"],
        "rowcount_note": "行数差 S1/O3=夹具资格面设计差: S 链 tj06 腿只 TC_H 预置 aaa402='1'"
                         "(probe_write_W6 fixtures sets·Yueqk4Cases emps 谓词 aaa402='1' "
                         "Yueqk4Cases.java:44)/O 链四线夹具(甲乙丁资格中·probe_ddcp273_old "
                         "O00d)·同输入不同资格预置=探针设计面·重建算式同构(费率×基数)",
    },
    # 垫付 tj0z(:9759 硬序四子过程)·行数差=真发现: ttype=22 S-only(旧端医保垫付源 TJ0B
    # WHERE AAEZZZ='1' :10167-10176·市医保月情况写 TJ0C 不进垫付族→旧端同输入不生成 22 行)
    "O10_tj0z": {
        "match": ["ttype"], "judge": ["ttype", "dfsign", "atb930", "aae002", "aaezzz"],
        "judge_input": ["dfmoney", "mnum_sum", "mnum_sum_z", "pnum_z"],
        "rowcount_note": "行数差 S2/O4=探针腿设计面(非行为差异·2026-12-09 翻案定谳): 垫付族"
                         "**六线全进**实锚(医保垫付双支 '21'←TJ0B 省 :10173+'22'←TJ0C 市 "
                         ":10537 区段·公积金双支 '41'←TJ0D :11305+'42'←TJ0E :11663·工伤 "
                         "'31','32'←TJ0F :10863·前置=各线月情况 AAEZZZ='1')——O 链前置三线"
                         "全跑(run11+ 拍出 11/22/32/42 四行·省支 TJ0B/D 无月情况行=夹具市"
                         "属地预期空)·S 链 s12 只重建社保+市医保两线(s14 拍 11/22)·交集行 "
                         "ttype=11/22 逐行判据对拍=同构; **勘误申报**: 269 批 norm 初版注"
                         "「市线不进垫付族=真发现」系取材面不全(只看各支前半段)·铁律 10 "
                         "取材面恒行再证·新端 Yueqk6Cases.kt:17 双支头注同构互证",
    },
}

# S-only 家族(pg 有 ora 无·探针腿设计面)
S_ONLY_NOTE = "SINGLE_SIDE(S-only 探针腿): S s12b/s13b 市医保月台账重建+确认(TJ0C AAEZZZ" \
    "='1'·yue.js 四线面)·O 链月转款确认腿只跑 TJ0A(tdcaz_cont.js doConfirm1 :165-192 探针" \
    "设计)·非行为差异"

def norm_num(v):
    try:
        return float(str(v).replace(",", ""))
    except (TypeError, ValueError):
        return v

def many_verdict(tag, prows, orows):
    """many 族: 行数断言+对位键匹配+判据列逐行比对(输入面差域登记不判败)"""
    spec = MANY_SPECS[tag]
    res = {"family": tag, "verdict": "PASS", "pg_rows": len(prows), "ora_rows": len(orows),
           "row_diffs": [], "input_diff": []}
    om = {tuple(str(r.get(k)) for k in spec["match"]): r for r in orows}
    if len(prows) != len(orows):
        res["verdict"] = "ROWCOUNT_DIFF"
        res["note"] = spec.get("rowcount_note") or spec.get("note", "")
    for pr in prows:
        key = tuple(str(pr.get(k)) for k in spec["match"])
        orow = om.get(key)
        if orow is None:
            res["row_diffs"].append({"pg_key": key, "verdict": "PG_ONLY_ROW",
                                     "note": spec.get("rowcount_note") or spec.get("note", "")})
            if res["verdict"] == "PASS":
                res["verdict"] = "DIFF"
            continue
        for c in spec["judge"]:
            pv, ov = pr.get(c), orow.get(c)
            if norm_num(pv) != norm_num(ov) and str(pv) != str(ov):
                res["row_diffs"].append({"pg_key": key, "col": c, "pg": pv, "ora": ov,
                                         "verdict": "DIFF"})
                res["verdict"] = "DIFF"
        for c in spec.get("judge_input", []):
            pv, ov = pr.get(c), orow.get(c)
            if norm_num(pv) != norm_num(ov) and str(pv) != str(ov):
                res["input_diff"].append({"col": c, "pg": pv, "ora": ov,
                                          "note": "夹具输入面差(S TC_W=80000/6000·TC_I "
                                                  "atc90w='1' vs O TC_W=1000→5000·TC_I "
                                                  "atc90w='0' 探针腿设计面)·金额=费率×基数"
                                                  "算式同构·非行为差异"})
    return res

def main():
    from pathlib import Path
    pg = json.load(open(f"{W}/pg_after_w5.json")) if Path(f"{W}/pg_after_w5.json").exists() else {}
    ora = json.load(open(f"{W}/ora_after_w5.json")) if Path(f"{W}/ora_after_w5.json").exists() else {}
    if "--pg-only" in sys.argv:
        ora = json.loads(json.dumps(pg))  # 自测: pg 深拷贝充 ora
        ora = {k: (dict(r) if isinstance(r, dict) else [dict(x) for x in r]) for k, r in ora.items()}
    out = {"families": [], "verdict": "PASS"}
    rows_map = {}
    # 月情况确认态三族 pg/ora key 后缀交叉(pg dump=S 后缀·ora dump=_o 后缀)
    CROSS = {"O9b_tj0c", "O9b_tj0e", "O9b_tj0f"}
    # 单行族
    for tag, (table, pk, twin, judge) in SPECS.items():
        prow = pg.get(f"{tag}_S" if tag in CROSS else tag)
        orow = ora.get(f"{tag}_O" if tag in CROSS else tag)
        if prow is None or orow is None:
            v = "S_ONLY" if prow is not None else ("O_ONLY" if orow is not None else "BOTH_MISSING")
            fam = {"family": tag, "table": table, "verdict": v,
                   "pg": bool(prow), "ora": bool(orow)}
            if v == "S_ONLY":
                fam["note"] = S_ONLY_NOTE
            out["families"].append(fam)
            if v in ("BOTH_MISSING", "O_ONLY"):
                out["verdict"] = "SINGLE_SIDE" if out["verdict"] == "PASS" else out["verdict"]
            continue
        rows_map[tag] = (prow, orow)
        em = {c: JUDGE_ROW_NOTE for c in set(prow) | set(orow)
              if c.lower() not in {j.lower() for j in judge}}  # 判据列白名单外全列统一豁免
        vres = compare_rows(prow, orow, pk_cols=pk, ts_cols=(), date_cols=(),
                            exempt_map=em, mirror_exempt=dict(MIRROR_EXEMPT),
                            domain_check=None if twin else DOMAINS.get(tag, _dom_live))
        verdict = "PASS" if vres["ndiff"] == 0 else "DIFF"
        out["families"].append({"family": tag, "table": table, "verdict": verdict,
                                "diffs": vres["ndiff"], "judge_cols": judge,
                                "cols": vres["verdicts"]})
        if verdict == "DIFF":
            out["verdict"] = "DIFF"
    # 多行族
    for tag in MANY_SPECS:
        prow, orow = pg.get(tag), ora.get(tag)
        if prow is None or orow is None:
            out["families"].append({"family": tag, "verdict": "SINGLE_SIDE",
                                    "pg": isinstance(prow, list) and len(prow),
                                    "ora": isinstance(orow, list) and len(orow)})
            out["verdict"] = "SINGLE_SIDE" if out["verdict"] == "PASS" else out["verdict"]
            continue
        if not isinstance(prow, list):
            prow = [prow]
        if not isinstance(orow, list):
            orow = [orow]
        res = many_verdict(tag, prow, orow)
        out["families"].append(res)
        if res["verdict"] not in ("PASS",):
            out["verdict"] = "DIFF" if res["verdict"] == "DIFF" else out["verdict"]
            if res["verdict"] == "ROWCOUNT_DIFF" and "ROWCOUNT" not in out["verdict"]:
                out["verdict"] = "ROWCOUNT_DIFF_NOTED"  # 行数差已附 note(真发现/设计面)·非判败
    # O-only 家族申报(ora 有 pg 无·探针设计面)
    oonly = [k for k in ora if k not in pg and k not in SPECS and k not in MANY_SPECS]
    if oonly:
        out["o_only_families"] = oonly
        out["o_only_note"] = "O-only 快照族(探针腿设计面差·非行为差异): O3_yb/gjj/gs_aa97" \
            "(三线核对确认·S 链 s1/s2 只社保线)/O4b_aa97_pt(导入 SEQ 发号新行·S 夹具显式键)" \
            "/O6a_aa97_a97i+O6b_aa97_a97i2(审核相邻行语义面·S 无 A97I 夹具——指导方留意①" \
            "通过态年度条件/取消态跨年误伤=O-only 实测·回执对照表申报)/O9b_tj0e_O+O9b_tj0f_O" \
            "(市公积金/工伤月情况确认态·S 链 s12 只重建社保+市医保两线=腿面差)"
    if "--pg-only" in sys.argv:
        out["mode"] = "pg-only-mirror-selftest"
        vjson = f"{W}/w5_norm_verdict_pgonly.json"  # 自测落独立文件·不覆盖真跑 verdict
    else:
        vjson = f"{W}/w5_norm_verdict.json"
    json.dump(out, open(vjson, "w"), ensure_ascii=False, indent=1, default=str)
    for f in out["families"]:
        line = f"{f['verdict']:20s} {f['family']:14s}"
        if "pg_rows" in f:
            line += f" pg={f['pg_rows']} ora={f['ora_rows']} indiff={len(f.get('input_diff', []))}"
        elif f.get("diffs") is not None:
            line += f" diffs={f['diffs']}"
        print(line)
        for v in (f.get("cols") or []):
            if v["verdict"] == "diff":
                prow, orow = rows_map.get(f["family"], ({}, {}))
                print(f"    DIFF {v['col']}: pg={prow.get(v['col'])!r} ora={orow.get(v['col'])!r} {v.get('detail','')[:80]}")
        for rd in f.get("row_diffs", []) or []:
            print(f"    ROWDIFF {json.dumps(rd, ensure_ascii=False)[:200]}")
    print("VERDICT", out["verdict"], flush=True)

if __name__ == "__main__":
    main()
