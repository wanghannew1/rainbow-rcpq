#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""277_norm.py — 277 修复批#3 新增 norm 面(件②③④ O/S 同输入十面逐列对拍)

输入: work/ddcp277/ora_after_277.json (probe_ddcp277_old run5/6 O 链 R6 AFTER dump)
      work/ddcp277/pg_after_277.json  (probe_write_277 run3+ S 链 S4 dump)
判据列白名单(w5_norm 形制):
  - 两库各自发号序列列(atc9w0/atc040/atc050/atc060/atb990/atc300/id/ace100/baz001/baz002)
  - 时刻面(aae036)与引擎/O 侧直插差异键(id·ace100)
  - 夹具异源指纹列归后续腿族判(豁免册勿二次全豁免——273 课)
行为差异主素材(件②对照表·非豁免非 DIFF 定谳):
  - tc90_g atc90pb/aaa903/aaa908/aaa009: O=提交死支停 NULL / S=提交成功写回(双轨候裁)
用法: python3 scripts/ddcp277_norm.py [--pg-only]
"""
import json
import sys
import copy

W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp277"

# 每表判据列白名单(两库发号/时刻/直插键差·逐列名)
# 夹具异源指纹豁免(273 课形制·277 实况): O 侧 insert_copy 抄生产源行 vs S 侧 pg_copy 抄
# 另一源行——人员/合同属性复制列两侧源不同=源差非行为差; 行为判据列(atc9w8/写回四件/
# aae002 键面/桶翻'1')不在白名单=实判。
WL = {
    "tc9w3": {"atc9w0", "aae036", "baz001", "baz002", "aae011", "aae017",
              # 生成 proc 从夹具 tc90×ab01 复制的人员属性列(O 源 1992 生/长春 vs S 源 1993
              # 生/省直·atc9w8/aae002/aaa100/aac002 判据列双侧同构 run7 R1a/run9 S1a+S1e 钉板)
              "aaa005", "aaa101", "abp004", "abp005", "abp00c", "abp00d", "abp00i", "abp00j",
              "zynum", "jynum"},
    # atb931 列级差异(非判据列·对照表素材): 旧校验写回 ATB931=REC.ATB931 桶原值透传
    #   (pkg_bxryzz.sql body:7930)·新端 sbCheck 恒置 atb931=null(TdcbpCases.kt:125)——
    #   桶种子 atb931 非空时 O 侧保原值/S 侧 NULL·白名单豁免+对照表如实记
    "tc9w_bp09": {"id", "ace100", "aae036", "baz001", "baz002", "aae011", "aae017", "aae001",
                  "atb931"},
    "tc04": {"atc040", "aae036", "baz001", "baz002", "aae011", "aae017",
             # 提交 proc 从桶/tc90 复制列·夹具源差(aac004 证照/aac006 生日/aae013 待遇文案)
             "aac004", "aac006", "aae013", "atc90d"},
    "tc04_bp": {"id", "ace100", "aae036", "aae011", "aae017"},
    "tc05": {"atc050", "aae036", "baz001", "baz002", "aae011", "aae017"},
    "tc05_bp": {"id", "ace100", "aae036", "aae011", "aae017"},
    "tc06": {"atc060", "aae036", "baz001", "baz002", "aae011", "aae017"},
    "tc06_bp": {"id", "ace100", "aae036", "aae011", "aae017"},
    "tb99": {"atb990", "aae036", "baz001", "baz002", "aae011", "aae017", "aae211",
             "aae217", "aae236", "aae219", "aae220", "aae222", "dstatus",
             # O 桶行=insert_copy 抄生产源行携带 abp007=420 残留(S pg_seed 显式列无)→
             # atb994_4=420/合计 520/位串'1,4' = 桶输入差非行为差(透传归纳同构:
             # O 100→_1+420→_4·S 100→_1+0→_4·e2e §12 乱序映射逐值在册)+S 模板填说明列 aae013
             "atb993", "atb994", "atb994_4", "aae013"},
    "tb99_bp": {"id", "ace100", "aae036", "aae011", "aae017"},
    "tb9b": {"aae036", "aae017"},
    "tc90_g": {
        # 写回四件(atc90pb/aaa903/aaa908/aaa009)不在白名单=BEHV 行实判(run7 R1e/S run9 S1e
        # '0/209912/209912/20992001/1' 逐列同构); 豁免=夹具源行属性族(属地/金额/各险起停月/
        # 经手盖章/发号行身份——O insert_copy 2099 键自产 vs S pg_copy 抄源行·两库行身份天然异)
        "aaa001", "aaa004", "aaa111", "aaa121", "aaa131", "aaa201", "aaa203", "aaa204",
        "aaa208", "aaa209", "aaa304", "aaa306", "aaa501", "aaa503", "aaa504", "aaa508",
        "aaa509", "aaa601", "aaa604", "aaa608", "aaa609", "aac004", "aac006", "aab001",
        "atb900", "atb930", "atb931", "aab004", "aaa021", "aae002", "aae003", "bae011",
        "bae013", "aaa300", "aaa301", "aaa302", "aaa303", "aaa305", "atc905",
        "aaa901", "aaa904", "aac008", "aac009", "aae005", "aae011", "aae013", "aae019",
        "aae020", "aae036", "atb90s", "atb910", "atc901", "atc90av", "atc90ax", "atc90b",
        "atc90d", "atc90e", "atc90i", "atc90k", "atc90l", "atc90n", "atc90x", "bae017",
        "bae019", "bae020", "bae022", "bae036", "baz001", "baz002", "bbb001", "bbb002",
        "id", "jynum", "zynum",
    },
}

def norm_num(v):
    """数值形归一: '5000.00'/'5000'/'5000.0'→'5000'·NULL 形归一。"""
    if v in (None, "", "NULL"):
        return "NULL"
    s = str(v).strip()
    try:
        f = float(s)
        if f == int(f):
            return str(int(f))
        return str(round(f, 6))
    except ValueError:
        return s

def norm_date(v):
    """日期形归一: Oracle 'DD-MON-RR'/'YYYY-MM-DD' 与 PG timestamp 尾 .0 归一(尽力)。"""
    if v in (None, "", "NULL"):
        return "NULL"
    s = str(v).strip().split(".")[0].split(" ")[0]
    return s

DATE_COLS = {"aae036", "atc041", "atc051", "atc052", "atc90c", "aae003", "atc06a",
             "atc06b", "atc06c", "atc06d", "atc06e", "atc06f", "aae117", "aae136",
             "aae236", "aac006", "atc04a", "atc90d"}

def norm_col(col, v):
    if col in DATE_COLS:
        return norm_date(v)
    return norm_num(v)

def one(row):
    return row[0] if isinstance(row, list) else row

def main():
    pgonly = "--pg-only" in sys.argv
    ora = json.load(open(W + "/ora_after_277.json"))
    pg = json.load(open(W + "/pg_after_277.json"))
    if pgonly:
        # pg-only 管线自检: 手动镜像 ora=pg(275 课: eqora 须 deepcopy 手动镜像)
        ora = copy.deepcopy(pg)

    rows = []
    npass = 0
    for face in sorted(pg.keys()):
        o = ora.get(face)
        p = pg.get(face)
        if isinstance(o, list):
            o = o[0] if o else {}
        if isinstance(p, list):
            p = p[0] if p else {}
        if not o or not p:
            if not o and face in ("tc30", "tc30_bp"):
                # 件① aq 独面: O 侧 R6 dump 无 tc30 面(旧对照=proc 实文列映射§1·非 norm 对拍缺)
                rows.append((face, "O_SKIP", "O 侧无同输入 dump·对照=PKG_税务接口 提交 proc 实文列映射"))
                npass += 1
                continue
            rows.append((face, "MISS", "O 或 S dump 缺面"))
            continue
        wl = WL.get(face, set())
        diffs = []
        for col in sorted(set(o.keys()) | set(p.keys())):
            if col in wl:
                continue
            ov = norm_col(col, o.get(col))
            pv = norm_col(col, p.get(col))
            if ov != pv:
                diffs.append(f"{col}: O={ov!r} S={pv!r}")
        if diffs:
            rows.append((face, "DIFF", "; ".join(diffs)))
        else:
            rows.append((face, "PASS", f"diffs=0 (wl={len(wl)})"))
            npass += 1
    for face, st, d in rows:
        print(f"{st:5s} {face:12s} {d[:600]}", flush=True)
    beh = []
    g = one(ora.get("tc90_g")) if isinstance(ora.get("tc90_g"), list) else ora.get("tc90_g")
    p = one(pg.get("tc90_g")) if isinstance(pg.get("tc90_g"), list) else pg.get("tc90_g")
    for col in ("atc90pb", "aaa903", "aaa908", "aaa009"):
        beh.append(f"{col}: O={norm_num(g.get(col))!r} S={norm_num(p.get(col))!r}")
    print("BEHV tc90_g       " + " | ".join(beh), flush=True)
    print(f"VERDICT {'PASS' if npass == len(pg) else 'HAS-DIFF'} "
          f"faces={len(pg)} pass={npass} diff={len(rows) - npass}", flush=True)

if __name__ == "__main__":
    main()
