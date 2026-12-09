#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""w6_norm.py — 275 W6 收官波(calc/insure/yy/change/imports/special/money/tax/hz 全域余量键)
双侧 AFTER 快照比对 harness(ddcp257_norm compare_rows 血统·w5_norm 判据列白名单形制)

输入: work/ddcp275/pg_after_w6.json (probe_write_W7 s15b per-family dump_after·row_to_json 全列;
      由 pg_after_w6_partial.json 命名对齐而来·S 链 run25 落盘)
      work/ddcp275/ora_after_w6.json (probe_ddcp275_old run21 O 链 ora_after 全列 dump)
形制: 两侧夹具=各自库抄改源行(O=insert_copy 抄 ORA 真行/S=jsonb_populate_record 抄 PG 真行)
      →抄改源行指纹列(身份/费率基底/桶输入面)两侧天然异源——判据列(过程写侧·附旧源实文行号)
      逐列实比, 判据列外全列统一登记豁免(w5_norm JUDGE_ROW_NOTE 同款)。
      many 族行数差/单侧族→如实记(探针腿设计面差或真发现候查)。
用法: python3 scripts/w6_norm.py [--pg-only 自测(镜像假 ora·管线无害验证)]
输出: work/ddcp275/w6_norm_verdict.json
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ddcp257_norm import compare_rows

W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp275"

# ── 单行交叉族: tag -> (pg_key, ora_key, table, pk_cols, judge 判据列) ──
# 判据列出处(过程写侧/过程回声侧·run21 探针 verdicts 与旧源实文行号互证):
#   tc05 生育补贴提交落行 aab001/atb900/atb930(批次主档回声)·tc07 保险补贴 datasource='10'
#   +atb900/aab001/aac001(tddaf 提交语义)·tc93_db 比对落行(PKG_税务税收导入 :265-341
#   INSERT TC93_db)·tc30_bp01/02/03 报盘批次(aae002/aaa030 过程置·金额=输入面)·tb97 银行
#   到账 tb972 核销数·tc9w 名册 atc9w8='4'(回盘态 tdck commit 写)·tc9u_bp02/03 桶
#   aae002+aaa030(过程键)·tj0b3 减免桶 atj000·tc9w_bp06 补缴明细 aae002·td04 补偿金
#   atb930/aab001·tc9u (公积金封存/异议两桶列序=输入面异形如实记)
SPECS = {
    "tc05":        ("s7_tc05", "tc05", "tc05", ["atc050"], ["atb930", "atb900", "aab001"]),
    "tc07":        ("s7_tc07", "tc07", "tc07", ["atc070"],
                    ["atb900", "aab001", "aac001", "datasource"]),
    "td04":        ("s7_td04", "td04", "td04", ["atd040"], ["atb930", "atb900", "aab001"]),
    "tc93_db":     ("s9_tc93_db", "tc93_db", "tc93_db", ["id"],
                    ["aae002", "atb930", "atb900"]),
    "tc30_bp01":   ("s9_bp01", "tc30_bp01", "tc30_bp01", ["id"],
                    ["aae002", "aaa030", "atc30z"]),
    "tc30_bp02":   ("s9_bp02", "tc30_bp02", "tc30_bp02", ["id"], ["aae002", "aaa030", "atb90x"]),
    "tc30_bp03":   ("s9_bp03", "tc30_bp03", "tc30_bp03", ["id"], ["aae002", "aaa030"]),
    "tb97":        ("s8_tb97a", "tb97", "tb97", ["atb970"], ["atb972"]),
        # atb976 不入判据: O 腿跑了 tdld 认领 doCon(atb976→'2'·tdld_cont.js doCon :136 实锚)
        # /S s8 腿面 '1'=腿序设计面; atb973=输入面
    "tc9w":        ("s10_tc9w", "tc9w", "tc9w", ["atc9w0"], ["aae002", "atc9w8"]),
        # atc9w8='4'(回盘态)两侧等值=行为判据; atc9w1 不入判据(S '3'/O '1'=腿面·S 走 hz 深
        # 流程六险种分支/O 名册腿只社保支)
    "tc9u_bp02":   ("s10_tc9u_bp02", "tc9u_bp02", "tc9u_bp02", ["atc9u0"],
                    ["aae002", "aaa100", "aaa101", "abp002"]),
        # abp002='封存' 两侧等值(封存回盘校验/提交过程置)·abp001 不入判据(S 落日期/O 桶源
        # 行姓名残=输入面异形·如实记)
    "tc9u_bp03":   ("s10_tc9u_bp03", "tc9u_bp03", "tc9u_bp03", ["atc9u0"],
                    ["aae002", "aaa030"]),
    "tj0b3":       ("s10_tj0b3", "tj0b3", "tj0b3", ["aae002"],
                    ["atj000", "aae002", "atb930"]),
        # atc900/aaa001/aac003 不入判据: O 桶源行残(生产行 atc900=12116/aaa001=229900...)
        # =insert_copy 源指纹面·非过程写侧
    "tc9w_bp06":   ("s10_tc9w_bp06", "tc9w_bp06", "tc9w_bp06", ["id"], ["aae002"]),
        # abp001-008 金额面=桶输入面(两侧夹具差)·aae003 不入判据(O '202606' 源残/S '209912')
}

# ── 发号域断言器(R1·两侧活动发号各发各的: 非负即可) ──
def _dom_live(a, b):
    try:
        return int(float(a)) >= 0 and int(float(b)) >= 0
    except (TypeError, ValueError):
        return False

# ── 判据列外全列统一豁免(夹具源行指纹面) ──
JUDGE_ROW_NOTE = "差异(夹具源行指纹面·整族登记): 两侧夹具=各自库抄改源行(O insert_copy 抄 " \
    "ORA 真行/S jsonb_populate_record 抄 PG 真行·probe 注)→抄改源行指纹列(身份键/单元面/" \
    "桶输入金额/姓名身份证列)两侧天然异源·本列非过程写侧(判据列见 SPECS 白名单·附 run21 " \
    "verdicts+旧源实文行号)·非行为差异"

def norm_num(v):
    try:
        return float(str(v).replace(",", ""))
    except (TypeError, ValueError):
        return v

def main():
    from pathlib import Path
    pgf = f"{W}/pg_after_w6.json" if Path(f"{W}/pg_after_w6.json").exists() \
        else f"{W}/pg_after_w6_partial.json"
    pg = json.load(open(pgf)) if Path(pgf).exists() else {}
    ora = json.load(open(f"{W}/ora_after_w6.json")) if Path(f"{W}/ora_after_w6.json").exists() else {}
    if "--pg-only" in sys.argv:
        ora = json.loads(json.dumps(pg))  # 自测: pg 深拷贝充 ora(None 族键照抄=两侧同缺)
        ora = {k: (dict(r) if isinstance(r, dict) else
                   ([dict(x) for x in r] if isinstance(r, list) else r))
               for k, r in ora.items() if r is not None}
        # 键映射镜像(pg 键带 s 前缀/ora 键不带·自测须真走 compare_rows 才有管线意义)
        for _tag, (_pk, _ok, _t, _pkc, _j) in SPECS.items():
            if _pk in ora:
                ora[_ok] = json.loads(json.dumps(ora[_pk]))
        if "s3_tc90yy" in ora:
            ora["tc90_yy"] = json.loads(json.dumps(ora["s3_tc90yy"]))
    out = {"families": [], "verdict": "PASS", "input_pg_file": os.path.basename(pgf)}

    # ── 单行交叉族 ──
    for tag, (pkey, okey, table, pk, judge) in SPECS.items():
        prow, orow = pg.get(pkey), ora.get(okey)
        if prow is None or orow is None or (isinstance(orow, dict) and "ERROR" in orow):
            v = "S_ONLY" if prow is not None else ("O_ONLY" if orow is not None else "BOTH_MISSING")
            out["families"].append({"family": tag, "table": table, "verdict": v,
                                    "pg": bool(prow), "ora": bool(orow)})
            if v != "S_ONLY":
                out["verdict"] = "SINGLE_SIDE" if out["verdict"] == "PASS" else out["verdict"]
            continue
        em = {c: JUDGE_ROW_NOTE for c in set(prow) | set(orow)
              if c.lower() not in {j.lower() for j in judge}}
        vres = compare_rows(prow, orow, pk_cols=pk, ts_cols=(), date_cols=(),
                            exempt_map=em, mirror_exempt={},
                            domain_check=_dom_live)
        verdict = "PASS" if vres["ndiff"] == 0 else "DIFF"
        out["families"].append({"family": tag, "table": table, "verdict": verdict,
                                "diffs": vres["ndiff"], "judge_cols": judge,
                                "cols": vres["verdicts"]})
        if verdict == "DIFF":
            out["verdict"] = "DIFF"

    # ── 增面: 搭车件① 等值形分支(probe_ddcp275_eq 双侧 dump·在册才入判) ──
    EQ_SPECS = {
        # 判据列=核对过程写侧: eq1 等值形 aae214_3='0'+ABP00C/D(400/600·合格支判别: Mark0 支
        # 只置'0' ABP00C 恒 NULL·公积金 body :1291 vs :1247-1261)+atc90w 写回; eq2 变化形
        # aae214_3='3'+AAA303←TC90(:1276-1282 CASE)·工伤恒'3'(eq1/eq2 均·:1548-1562/:1580-1594
        # 无等值 CASE=274 对照表行1 勘正)·atc90pb 写回
        "aa97_eq1": ("aa97_eq1", "aa97_eq1", "aa97", ["aaa970"],
                     ["aae214_3", "abp00c", "abp00d", "atc90w", "aae214_4", "atc90pb"]),
        "aa97_eq2": ("aa97_eq2", "aa97_eq2", "aa97", ["aaa970"],
                     ["aae214_3", "aaa303", "aae214_4", "aaa305", "atc90pb"]),
    }
    eqpg = json.load(open(f"{W}/pg_after_w6_eq.json")) if Path(f"{W}/pg_after_w6_eq.json").exists() else {}
    eqora = json.load(open(f"{W}/ora_after_w6_eq.json")) if Path(f"{W}/ora_after_w6_eq.json").exists() else {}
    if "--pg-only" in sys.argv:
        eqora = json.loads(json.dumps(eqpg))  # 自测镜像(eq 键双侧同名·真走 compare_rows)
    if eqpg or eqora:
        for tag, (pkey, okey, table, pk, judge) in EQ_SPECS.items():
            prow, orow = eqpg.get(pkey), eqora.get(okey)
            if prow is None or orow is None:
                out["families"].append({"family": tag, "table": table, "verdict": "BOTH_MISSING" if not prow and not orow else "SINGLE_SIDE"})
                continue
            em = {c: JUDGE_ROW_NOTE for c in set(prow) | set(orow)
                  if c.lower() not in {j.lower() for j in judge}}
            # 镜面对锚对豁免(w5_norm 同款四对: 两侧夹具各抄各库源行·bae 章面天然异源·非过程写侧)
            MEQ = {
                "aae017↔bae017": "夹具源行指纹面: S 抄 PG 真行 bae 面有章·O 抄 ORA 真行未盖·非过程写侧",
                "aae020↔bae020": "同 aae017(S PG 行 bae020=单位名/O ORA 行无)",
                "aae022↔bae022": "同 aae017(区划面)",
                "aae019↔bae019": "同 aae017",
            }
            vres = compare_rows(prow, orow, pk_cols=pk, ts_cols=(), date_cols=(),
                                exempt_map=em, mirror_exempt=MEQ, domain_check=_dom_live)
            verdict = "PASS" if vres["ndiff"] == 0 else "DIFF"
            out["families"].append({"family": tag, "table": table, "verdict": verdict,
                                    "diffs": vres["ndiff"], "judge_cols": judge,
                                    "cols": vres["verdicts"]})
            if verdict == "DIFF":
                out["verdict"] = "DIFF"
        out["eq_note"] = "tc90_eq1/eq2=夹具抄改源行(输入面·非过程写侧)不入判; 判据列出处=公积金核对 " \
            "PKG_缴费基数 body :1276-1282(等值 CASE)+:1247-1261(ABP00C/D)+工伤 :1548-1562/:1580-1594" \
            "(恒'3'无 CASE·274 对照表行1 勘正)+新端 Jishu5Cases.kt :188/:261"

    # ── many 族: tc90_yy 异议三行(O 腿全跑 3 行/S 单行 tc90yyid=20991600 对位) ──
    prows, orows = pg.get("s3_tc90yy"), ora.get("tc90_yy")
    if isinstance(prows, dict):
        prows = [prows]
    if isinstance(orows, dict):
        orows = [orows]
    if prows and orows:
        res = {"family": "tc90_yy", "verdict": "PASS", "pg_rows": len(prows),
               "ora_rows": len(orows), "row_diffs": [], "input_diff": []}
        om = {str(r.get("tc90yyid")): r for r in orows}
        for pr in prows:
            key = str(pr.get("tc90yyid"))
            orow = om.get(key)
            if orow is None:
                res["row_diffs"].append({"pg_key": key, "verdict": "PG_ONLY_ROW"})
                res["verdict"] = "DIFF"
                continue
            for c in ("cbsign",):
                if str(pr.get(c)) != str(orow.get(c)):
                    res["row_diffs"].append({"pg_key": key, "col": c, "pg": pr.get(c),
                                             "ora": orow.get(c), "verdict": "DIFF"})
                    res["verdict"] = "DIFF"
            for c in ("insign", "backsign"):
                if str(pr.get(c)) != str(orow.get(c)):
                    res["input_diff"].append({
                        "col": c, "pg": pr.get(c), "ora": orow.get(c),
                        "note": "腿序设计面(S s3 deal 终态 insign='1'=转入未取消/O YYID 腿 "
                                "flag1→flag2 全 undo 终态 '0'·PRC_异议处理 flag1-4 语义 "
                                "PKG_保险人员增减 body :7348-7467 实文)·非行为差异"})
        res["note"] = (f"行数 S{len(prows)}/O{len(orows)}=腿面设计差: O 链三夹具行全跑"
                       "(20991600 flag1/2·20991601 flag1/3/4·20991602 未动)·交集行 "
                       "tc90yyid=20991600 cbsign='2' 等值")
        out["families"].append(res)
        if res["verdict"] != "PASS":
            out["verdict"] = "DIFF" if res["verdict"] == "DIFF" else out["verdict"]

    # ── 单侧族申报 ──
    out["s_only_note"] = "S-only 快照族(探针腿设计面差·非行为差异): s2a_tc08+s10_tc08(增员" \
        "读面 tc08·O 无对应腿)/s2d_tc90n+s4b_tc90term+s6_tc90h(合同状态翻转三态·O 合同面" \
        "在 tc90_unit/O4 双腿未 dump 行态)/s4a_tc90qdls(续签历史 log·O 无 dump)/s7_tc04+" \
        "s7_tc06(意外险/特殊情况落行·O 侧 tc04/tc06 dump 谓词零=见 o_error_note)/s9_tc30+" \
        "s9_tc31(报盘主表写回·O 只 dump 了 bp 批次面=dump 对位差)/s9_tc93_ss(社保年表·O " \
        "种了输入行未 dump)/s10_tc9w 族其余桶(bp01/04/05/07/08/09/10·tc9w1/2/4·tc9u 主表" \
        "·腿面六险种分支 O 只跑部分)/s10_tc09(减免主表·O dump 了 tc09_bp 批次=对位差)"
    out["o_only_note"] = "O-only 快照族(探针腿设计面差·非行为差异): tc01(险金计算中间表·S 无" \
        "对应腿)/tc90_unit+tc93_unit(夹具单元合同/结算行终态)/tc93_2099(奖金报盘输入行·S " \
        "s9 用同年不同键)/tc9w(名册·已入交叉)/tc90_bp_new/bp2_upd/bp4_new/bp1_term/bp3_renew" \
        "(imports 五路批次行·S 一键流批次面在 sys_import_batch)/tc31_bp_br(补充基数报盘" \
        "批次·S dump 了 tc31 主表)/tc93_ssbp_i(个税导入桶·S 单表并路)/tc09_bp(减免批次)"
    out["o_error_note"] = "O 侧 dump 空行族(候选查·如实记): tc04(意外险主表 dump 谓词 aac002 " \
        "IN 夹具四 ID 零命中——tc04_bp 无 aac002 列(run8 课·身份=atc900)→提交落 tc04 主表行" \
        "aac002 可能为空=谓词面非行为面·O6b 步证据 chk/cmt 双 appCode=1)/tc06(特殊情况同形" \
        "·桶带 aac001 主表 aac002 恐空)/tc9w3(省工伤回盘桶 O9i 步证据即 tc9w3_209912='0'=旧" \
        "侧提交零落行·S 侧 s10_tc9w3 有行=**真发现候报**: 旧 PRC_省工伤异动回盘提交 运行时" \
        "不落 tc9w3·新端有写=行为缺口候修复批)/tj0b2(补差桶 O9d 步证据 tj0b2_rows='1' 且 " \
        "aaa020='209914'→final dump 谓词 aae002=209912 未罩该行=桶行身份列确认时写 aaa020 " \
        "面·非零落)/tb99(发票主表 dump 谓词零命中·O7 发票腿 chk/cmt appCode 双 1——旧端发票" \
        "提交或只落 tb99_bp 或主表身份列非 atb99y=候查·S s8_tb99 有行)"

    if "--pg-only" in sys.argv:
        out["mode"] = "pg-only-mirror-selftest"
        vjson = f"{W}/w6_norm_verdict_pgonly.json"  # 自测落独立文件·不覆盖真跑 verdict
    else:
        vjson = f"{W}/w6_norm_verdict.json"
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
                print(f"    DIFF {v['col']}: pg={v.get('pg_val')!r} ora={v.get('ora_val')!r} "
                      f"{str(v.get('detail',''))[:80]}")
        for rd in f.get("row_diffs", []) or []:
            print(f"    ROWDIFF {json.dumps(rd, ensure_ascii=False)[:200]}")
    print("VERDICT", out["verdict"], flush=True)

if __name__ == "__main__":
    main()
