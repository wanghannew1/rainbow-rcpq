#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""桥单 20261201-073 B7-2 审批余 14 叶页 e2e.
面: approval.js 14 标签(参数族 8/单位族 3/协议族 3)逐键接线; 查询腿全活+真通道 roundtrip
(AA99 保存回环/tb93 保存/tdaa doSave+doCommit 路由/tdab doContinue/azab 路由形状)。
夹具带 209972xxx; 单跑不与回归并行。"""
import json
import subprocess
import sys
import urllib.request
import urllib.error
from urllib.parse import quote, urlencode

PG = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
BASE = "http://localhost:8080"
PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(("✅" if ok else "❌"), name, ("— " + detail if detail else ""))


def sql(q):
    r = subprocess.run(["psql", PG, "-tAc", q], capture_output=True, text=True)
    if r.returncode != 0:
        print("SQL-ERR:", q[:70], r.stderr.strip().splitlines()[:1])
    return (r.stdout or "").strip()


def get(path):
    try:
        with urllib.request.urlopen(BASE + path) as resp:
            return resp.status, resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")


def post(path, body):
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        try:
            return json.loads(e.read().decode("utf-8", "replace"))
        except Exception:
            return {"__http__": e.code}


def iquery(code, params):
    st_, body = get("/interaction/" + quote(code, safe="") + "?" + urlencode(params))
    return json.loads(body) if st_ == 200 else {"__http__": st_}


AA99 = 209972001
TB93F = 209972101
TB90F = 209972201


def cleanup():
    sql(f"DELETE FROM aa99 WHERE aaa990={AA99}")
    sql(f"DELETE FROM tb90 WHERE atb900={TB90F}")
    sql(f"DELETE FROM tb91 WHERE atb91z={TB90F}")  # doSave/doCommit/doContinue 流水
    sql(f"DELETE FROM tb93 WHERE atb930={TB93F} OR atb900={TB90F}")  # doCommit 自建批次面


def main():
    print("== 静态资产面 ==")
    s1, body = get("/")
    rec("工作台首页 200 + 审批·参数协议菜单", s1 == 200 and "审批·参数协议" in body)
    s2, b2 = get("/js/pages/approval.js")
    rec("approval.js 在役 (14 标签+同步结算单元真门)", s2 == 200 and "PRC_变更结算单元名称" in b2
        and "doCommit" in b2 and "doContinue" in b2, f"{len(b2)}B")

    print("== 查询腿 14 页全活 ==")
    QS = [("tdga1", "REQ-tdga_cont-aa92Store-Q", "aa92Store"),
          ("tdga2", "REQ-tdga_cont-aa93Store-Q", "aa93Store"),
          ("tdgb", "REQ-tdgb_cont-aa94Store-Q", "aa94Store"),
          ("tdgc", "REQ-tdgc_cont-aa95Store-Q", "aa95Store_grid"),
          ("tdgg", "REQ-tdgg_cont-query", "aa98Store_list"),
          ("tdgh", "REQ-ae2d6c175d8e46c4b93cfdeaf1674d7d", "aa99Store"),
          ("tdgi", "REQ-3363f6add78f46d4b3c0841e02d82aa6", "aa99Store"),
          ("tdgf", "REQ-tdgf_cont-tc90Store-Q", "tc90Store"),
          ("tdgj", "REQ-b073b82638ac4c27b2a6906fa12155dd", "aa03Store"),
          ("azaa", "REQ-azaa_cont-ab01Store-query", "ab01Store"),
          ("azab", "REQ-azab_cont-ab01Store-query", "ab01Store"),
          ("azad", "REQ-azad_cont-ab01Store-Query", "ab01Store_QueryList"),
          ("tdaa", "REQ-tdaa_cont-tb90Store-Q", "tb90Store"),
          ("tdab", "REQ-tdab_cont-tb90Store-Q", "v_ab01_tb90Store_1"),
          ("tdac", "REQ-tdac_cont-tb90Store-Q", "tb90Store")]
    okq = 0
    for _, code, store in QS:
        r = iquery(code, {"store": store})
        if "rows" in r:
            okq += 1
        else:
            print("   查询腿败:", code, str(r)[:80])
    rec(f"查询腿 {okq}/{len(QS)} 全活 (QueryExecutor)", okq == len(QS), f"{okq}/{len(QS)}")
    dlg = [("tb93", "REQ-tdaa_dialog_tb93-tb93Store-query", "tb93Store"),
           ("tdac弹", "REQ-tdac_dialog_query-tb90Store-Q", "tb90Store_query"),
           ("tdab详情", "REQ-tdab_dialog_detail-tb90Store-Q", "tb90Store_detail"),
           ("tdab续签", "REQ-tdab_dialog_xq-tb90Store-Q", "tb90Store_xq"),
           ("tdab终中止", "REQ-tdab_dialog_zz-tb90Store-Q", "tb90Store_zz")]
    okq = sum(1 for _, c, s in dlg if "rows" in iquery(c, {"store": s}))
    rec(f"弹窗查询腿 5/5", okq == len(dlg), f"{okq}/{len(dlg)}")

    print("== 真通道 roundtrip ==")
    cleanup()
    # AA99 保存回环 (tdgi 超龄段)
    sql(f"INSERT INTO aa99 (aaa990, aaa991, aaa992, aaa993, aaa994, aaa995) VALUES "
        f"({AA99}, '2', 2099, 45, 50, 3)")
    r = post("/interaction/" + quote("REQ-0b844c5b381e4377baee5ef9aed16d97"),
             {"rows": [{"aaa990": AA99, "aaa991": "2", "aaa992": 2099, "aaa993": 46,
                        "aaa994": 51, "aaa995": 4}], "aae011": "jiaq"})
    rec("AA99 update 通道 roundtrip (updated=1)", r.get("updated") == 1, json.dumps(r)[:90])
    rec("AA99 落库验证 (aaa993=46)",
        sql(f"SELECT aaa993 FROM aa99 WHERE aaa990={AA99}") == "46",
        sql(f"SELECT aaa993 FROM aa99 WHERE aaa990={AA99}"))
    r = iquery("REQ-3363f6add78f46d4b3c0841e02d82aa6", {"store": "aa99Store", "aaa990": AA99})
    rec("AA99 查询回读 (tdgi 通道)", any(x.get("aaa990") == AA99 for x in r.get("rows", [])), "")

    # tb93 保存通道 (tdaa 结算单元弹窗)
    sql(f"INSERT INTO tb93 (atb930, atb900, aab001, atb931, atb93t, bbb002) VALUES "
        f"({TB93F}, 209920091, 20991001, '夹72单元', '1', '001')")
    r = post("/interaction/" + quote("REQ-tdaa_dialog_tb93-tb93Store-save"),
             {"rows": [{"atb930": TB93F, "atb900": 209920091, "aab001": 20991001,
                        "atb931": "夹72单元改", "atb93t": "1", "bbb002": "001"}], "aae011": "jiaq"})
    rec("tb93 保存通道 (updated=1)", r.get("updated") == 1, json.dumps(r)[:90])
    rec("tb93 落库验证", sql(f"SELECT atb931 FROM tb93 WHERE atb930={TB93F}") == "夹72单元改", "")

    # tdaa doSave/doCommit 路由 (夹具 tb90)
    sql(f"INSERT INTO tb90 (atb900, atb90r, aae100, aab001) VALUES ({TB90F}, '1', '0', 20991001)")
    tb90row = {"atb900": TB90F, "atb90r": "1", "aae100": "0", "aab001": 20991001,
               "atb903": "夹72-协议", "atb904": "1"}
    r = post("/interaction/" + quote("REQ-tdaa_cont-Save"),
             {"tb90": tb90row, "tb91": {"atb911": "11", "atb912": "2", "atb913": "夹72提交"},
              "aae011": "jiaq"})
    rec("tdaa 暂存→doSave 路由 (saved 键)", "saved" in r, json.dumps(r, ensure_ascii=False)[:100])
    r = post("/interaction/" + quote("REQ-tdaa_cont-Commit"),
             {"tb90": tb90row, "tb91": {"atb911": "11", "atb912": "2", "atb913": "夹72提交"},
              "aab004": "夹72单位", "aae011": "jiaq"})
    rec("tdaa 提交→doCommit 路由 (TB93 门面/committed)", "committed" in r or "error" in r,
        json.dumps(r, ensure_ascii=False)[:100])
    rec("doSave 效力: tb91 审核流水落库 (atb912='1')",
        sql(f"SELECT count(1) FROM tb91 WHERE atb91z={TB90F} AND atb911='11' AND atb912='1'") == "1",
        sql(f"SELECT atb910||'|'||atb912 FROM tb91 WHERE atb91z={TB90F} AND atb911='11'"))

    # tdab doContinue 路由 (原协议=夹具)
    r = post("/interaction/" + quote("REQ-tdab_dialog_xq-tb90Store-Update"),
             {"new": dict(tb90row, **{"atb903": "夹72续"}),
              "tmp": {"atb900": TB90F}, "tb91": {"atb911": "12", "atb912": "2"},
              "atb90w": "1", "aae011": "jiaq"})
    rec("tdab 续签→doContinue 路由 (continued 键)", "continued" in r, json.dumps(r, ensure_ascii=False)[:100])

    # azab 路由形状 (auditUnitUpdate 到达性: 空行→-30001 参数面非 500)
    r = post("/interaction/" + quote("REQ-azab_cont-ab01Store-save"), {"rows": [{}]})
    rec("azab 保存路由到达 (auditUnitUpdate 参数面)", "error" in r or "audited" in r,
        json.dumps(r, ensure_ascii=False)[:80])
    r = post("/interaction/" + quote("REQ-azaa_cont-ab01Store-Update"), {"rows": [{}]})
    rec("azaa 保存路由到达 (saveUnitTree 参数面)", "error" in r or "saved" in r,
        json.dumps(r, ensure_ascii=False)[:80])

    print("== 清场 ==")
    cleanup()
    rec("清场零残留", sql(f"SELECT count(1) FROM aa99 WHERE aaa990={AA99}") == "0" and
        sql(f"SELECT count(1) FROM tb90 WHERE atb900={TB90F}") == "0" and
        sql(f"SELECT count(1) FROM tb93 WHERE atb930={TB93F}") == "0", "")

    print(f"\nPASS={len(PASS)} FAIL={len(FAIL)}")
    for f in FAIL:
        print("  FAIL:", f)
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
