#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
单475 批2 前置腿普查终判件生成器 (pretui_b2_final.json)
行源 = t1_475_cand_list.json B 层 82 行 + t1_475_b1_pretui_final.json B2 27 行(批1 移入原样携带)
判定依据 =
  ① wire 表×候选列 存在性/列型: information_schema 实拍(2026-12-20 本机 rainbow_rcpq, 见普查件§三)
  ② 承载: work/ddcp526/t1_475_nonzero_census_r8.txt(nonzero>0) + t1_475_census_r8.log(全组合含零行)
  ③ 面形态: Explore 代理 32 面考据 + 五页锚抽验(面板/池/网格/导出/savedShow 全实锚, 普查件§二)
verdict 规则(优先序):
  SKIP-无网格    face=hac(iframe 报表面, query.js:1387 硬编码 tab-pane, 无主网格无列池)
  DROP-无钻取列  nb/na(主面无网格统计行/钻取弹窗列集 NB_DLG_COLS:473/NA_DLG_COLS:546 verbatim 无候选列)
  DROP-wire无列  wire 表无该候选列(information_schema 零行; 含池元数据虚列形)
  DROP-date型    wire 列型=date(PG date 无时分, __ts 恒 00:00:00 无意义)
  DROP-零承载    列在(timestamp)但 census nonzero=0(全空或全零时分)
  CUT            列在(timestamp)且 nonzero>0 → 批2 落刀行
  B2-*           批1 移入 27 行原样(verdict 原文携带)
"""
import json, os, re, sys

ROOT = "/home/ubuntu/github/rainbow-rcpq"
WK = os.path.join(ROOT, "work", "ddcp526")

# ── wire 表 map(B 层 32 面·代理 per-face 穿透+双查抽验) ──
WIRE = {
    ("emplq","bt"):("tc93_check","TC93_CHECK 工伤行"), ("emplq","bc"):("v_tc90_tc90list","V_TC90_TC90LIST 合同行"),
    ("emplq","bb"):("v_tc90","V_TC90 合同宽视图"), ("emplq","bl"):("tc90","TC90 合同主表"),
    ("emplq","bo"):("v_tc90_zz","V_TC90_ZZ 转正视图"),
    ("fees","da"):("aa80","AA80 到账行"), ("fees","dab"):("tc90","TC90 台账合同行"),
    ("fees","df"):("aa80","AA80 发放行(明细弹窗 AA81)"), ("fees","dc"):("v_ab01_tb90_tb93","V_AB01_TB90_TB93 到账宽视图"),
    ("finq","lv"):("tb99","TB99 贷款行"), ("finq","lx"):("v_tb97_gr","V_TB97_GR 财政支付"),
    ("matters","ip"):("v_tc04","V_TC04 津贴视图"), ("matters","iw"):("tc40","TC40 退休补缴"),
    ("matters","tdil"):("tc02","TC02 工伤"), ("matters","tdim"):("tc02","TC02"), ("matters","tdiq"):("tc02","TC02"),
    ("matters","tdis"):("tc04","TC04 津贴"), ("matters","tdic"):("v_tc90_tb90_tb93","V_TC90_TB90_TB93 退休宽视图"),
    ("matters","tdiu"):("tc10","TC10 退休待遇"), ("matters","nb"):("tj0z3","TJ0Z3 主面=统计单行无网格+五钻取弹窗"),
    ("matters","na"):("tj016","TJ016 八计数钻取弹窗(裸SQL)"),
    ("query","hb"):("tc0a","TC0A 黑名单"), ("query","hc"):("tc93","TC93 派遣"),
    ("query","hcc"):("v_tb98","V_TB98 复合视图(TB96⋈TB98⋈AB01)"), ("query","hdd"):("v_tb99","V_TB99(fy96 弹窗读 TB96)"),
    ("query","hff"):("v_tc90_tb91","V_TC90_TB91"), ("query","hm"):("v_tc90_dzh2","V_TC90_DZH2 到期合同"),
    ("query","hq"):("v_ab01_tb90_tb93","V_AB01_TB90_TB93"), ("query","tdhaa"):("tb96","TB96 结算"),
    ("query","tdhaa2"):("v_tc93_ab01","V_TC93_AB01"), ("query","tdhz"):("tc10","TC10"),
    ("query","hac"):("(无网格)","iframe 报表面 query.js:1387 硬编码, 无主网格无列池"),
}
# ── date 型列集(information_schema 实拍 2026-12-20) ──
DATE_TYPE = {
    ("tc90","atc90au"),("tc90","atc90e"),("tc90","atc90i"),("tc90","bae036"),
    ("v_tc90","atc90au"),("v_tc90","atc90e"),("v_tc90","atc90i"),("v_tc90","bae036"),
    ("v_tc90_dzh2","atc90au"),("v_tc90_dzh2","atc90e"),("v_tc90_dzh2","atc90i"),("v_tc90_dzh2","bae036"),
    ("v_tc90_tc90list","atc90au"),("v_tc90_tc90list","atc90e"),("v_tc90_tc90list","atc90i"),("v_tc90_tc90list","bae036"),
    ("v_tc90_zz","atc90e"),
}
# ── census r8: log=全组合, txt=nonzero>0 ──
def load_census():
    bear = {}
    logp = os.path.join(WK, "t1_475_census_r8.log")
    with open(logp, encoding="utf-8") as f:
        for ln in f:
            m = re.match(r"^(\S+)\|(\S+)\|(\d+)\|(\d+)\|(\d+)\s*$", ln)
            if m:
                bear[(m.group(1), m.group(2))] = dict(total=int(m.group(3)), nonnull=int(m.group(4)), nonzero=int(m.group(5)))
    return bear

def main():
    bear = load_census()
    cand = json.load(open(os.path.join(WK, "t1_475_cand_list.json")))
    b1 = json.load(open(os.path.join(WK, "t1_475_b1_pretui_final.json")))
    b1_rows = b1["rows"] if isinstance(b1, dict) and "rows" in b1 else b1
    b2_rows = [r for r in b1_rows if str(r.get("verdict","")).startswith("B2")]

    out = []
    for r in cand["cand_rows"]:
        if r.get("layer") != "B":
            continue
        face, col = r["face"], r["col"]
        pg, pgdesc = WIRE[(face.split("|")[0], face.split("|")[1])]
        row = dict(face=face, col=col, layer="B", wire=pg, wire_desc=pgdesc)
        key = (pg, col)
        if face.endswith("|hac"):
            row.update(verdict="SKIP-无网格", bearing=None,
                       note="iframe 报表面无主网格无列池(候选列不适用)")
        elif face.endswith("|nb") or face.endswith("|na"):
            row.update(verdict="DROP-无钻取列", bearing=None,
                       note="主面统计单行无网格; 钻取弹窗列集 verbatim 无候选列(matters.js:473 NB_DLG_COLS/:546 NA_DLG_COLS/:106 470批4前证)")
        elif not col_exists(pg, col):
            row.update(verdict="DROP-wire无列", bearing=None,
                       note="wire 视图/表无该候选列(information_schema 实拍零行; 池元数据虚列形)")
        elif key in DATE_TYPE:
            row.update(verdict="DROP-date型", bearing=bear.get(key),
                       note="wire 列型=PG date 无时分(information_schema 实拍), __ts 恒 00:00:00 无意义")
        elif key in bear and bear[key]["nonzero"] > 0:
            row.update(verdict="CUT", bearing=bear[key], note="承载非零, 批2 落刀行")
        else:
            row.update(verdict="DROP-零承载", bearing=bear.get(key),
                       note="列在(timestamp)但 census r8 nonzero=0(全空或全零时分)")
        out.append(row)

    out.extend(dict(r, layer="B2", note="批1 移入行(115 行终判件原样携带·基线 82552c5d)") for r in b2_rows)
    res = dict(baseline="82552c5d", census="r8(2026-12-20 时点真新扫·1031组合/193非零)",
               rows=out,
               summary={})
    for v in ("CUT","DROP-零承载","DROP-wire无列","DROP-date型","SKIP-无网格","DROP-无钻取列"):
        res["summary"][v] = sum(1 for r in out if r["verdict"] == v)
    res["summary"]["B2-*"] = len(b2_rows)
    res["summary"]["total"] = len(out)
    cut_faces = sorted({r["face"] for r in out if r["verdict"] == "CUT"})
    res["summary"]["cut_faces"] = cut_faces
    res["summary"]["cut_rows_by_face"] = {f: [r["col"] for r in out if r["face"] == f and r["verdict"] == "CUT"] for f in cut_faces}
    dst = os.path.join(WK, "t1_475_b2_pretui_final.json")
    json.dump(res, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("rows:", len(out), "verdicts:", res["summary"])
    print("CUT faces:", len(cut_faces))
    for f, cols in res["summary"]["cut_rows_by_face"].items():
        print(" ", f, cols)

COL_EXISTS = None  # 惰性: 从 information_schema 拍件读(普查件生成前先跑 db_probe)
def col_exists(table, col):
    global COL_EXISTS
    if COL_EXISTS is None:
        p = os.path.join(WK, "t1_475_candcol_types.json")
        COL_EXISTS = set(map(tuple, json.load(open(p)))) if os.path.exists(p) else set()
    return (table, col) in COL_EXISTS

if __name__ == "__main__":
    main()
