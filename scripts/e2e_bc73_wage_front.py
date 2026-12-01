#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""桥单 20261201-075 B7-3 缺口余项波 e2e (工资域五件前端接线).
点单三族甄别: 建行/吉林到账+专项五路=前波已接(money/special, e2e_import_sys 59 断言在册);
真余项=PKG_工资发放 5 件前端面(后端 bc62 e2e 已绿) → salary.js 五标签。
层次: 静态资产 → 查询腿 → 引擎 tc95_bp 在册 → 5 proc 前端形状面(真效应归 bc62 回归)。
夹具带 209973xxx; 单跑不与回归并行。"""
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
        return {"__http__": e.code}


def iquery(code, params):
    st_, body = get("/interaction/" + quote(code, safe="") + "?" + urlencode(params))
    return json.loads(body) if st_ == 200 else {"__http__": st_}


def proc(name, body):
    return post("/proc/" + quote(name, safe=""), body)


USER = "jiaq"
TC93F = 209973001
TB93F = 209973101


def cleanup():
    sql(f"DELETE FROM tc93 WHERE atc930={TC93F}")
    sql(f"DELETE FROM tb93 WHERE atb930={TB93F}")
    sql(f"DELETE FROM tb90 WHERE atb900=209920091")
    sql(f"DELETE FROM tc90 WHERE atc900=209971901")


def main():
    print("== 静态资产面 ==")
    s1, body = get("/")
    rec("工作台首页 200", s1 == 200)
    s2, b2 = get("/js/pages/salary.js")
    rec("salary.js 五标签新版在役", s2 == 200 and all(k in b2 for k in
        ["PRC_TC93_PASS", "PRC_工资导入提交", "PRC_修改工资细项模板", "PRC_按单位计算平均工资",
         "PRC_计算补偿金", "tc95_bp"]), f"{len(b2)}B")

    print("== 查询腿 (工资域五面) ==")
    ok = 0
    QS = [("tddg tc93", "REQ-tddd_dialog_compute-tc93Store-Q", "tc93Store"),
          ("tddb tb90", "REQ-tddb_cont-tb90Store-Q", "tb90Store"),
          ("tddb tc90", "REQ-tddb_dialog_export-tc90Store-Q", "tc90Store"),
          ("tdix pjgz", "REQ-ea143cb5a32f48288ab1b6effc573f9c", "tc93_pjgzStore_1"),
          ("tddx td04", "REQ-tddg_cont-Q", "td04Store_no")]
    for _, code, store in QS:
        r = iquery(code, {"store": store})
        ok += 1 if "rows" in r else 0
    rec(f"查询腿 5/5 全活 (QueryExecutor)", ok == len(QS), f"{ok}/{len(QS)}")

    print("== 引擎面 ==")
    rec("tc95_bp 映射种子在册(工资导入模板)", sql(
        "SELECT count(1) FROM sys_import_mapping WHERE import_id='tc95_bp'").isdigit()
        and int(sql("SELECT count(1) FROM sys_import_mapping WHERE import_id='tc95_bp'")) > 0,
        sql("SELECT count(1) FROM sys_import_mapping WHERE import_id='tc95_bp'"))

    print("== 5 proc 前端形状面 (真效应归 bc62 回归 22/22 绿) ==")
    cleanup()
    sql(f"INSERT INTO tb90 (atb900, atb90r, aae100, aab001) VALUES (209920091, '3', '1', 20991001)")
    sql(f"INSERT INTO tc90 (atc900, aac003, aac002, aab001, atb930) VALUES "
        f"(209971901, '夹73人', '220181209973001X', 20991001, {TB93F})")
    sql(f"INSERT INTO tb93 (atb930, atb900, aab001, atb931, atb93t, bbb002) VALUES "
        f"({TB93F}, 209920091, 20991001, '夹73单元', '1', '001')")
    sql(f"INSERT INTO tc93 (atc930, atc900, atb900, atb930, atb931, atc931, atc932, atc937, "
        f"aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93aa, atc93c, "
        f"atc93x, atc93k, atc93w4, atc93w21, atc93w33, caa002, atc93p, atc93g) VALUES "
        f"({TC93F}, 209971901, 209920091, {TB93F}, '夹73单元', 209912, 209912, '1', 209970901, "
        f"'夹73人', '220181209973001X', 20991001, '夹73单位', 209912, 209912, '1', 5000, 4800, "
        f"5000, 0, 0, 0, 0, 100, '1', '0')")
    r = proc("PKG_工资发放.PRC_TC93_PASS",
             {"atc930": str(TC93F), "atc932": "209912", "aae011": USER})
    rec("TC93_PASS 真门 (前端形状: atc930+atc932)", r.get("appCode") == 1, json.dumps(r, ensure_ascii=False)[:90])
    rec("TC93_PASS 效力: atc93p 审计面", sql(f"SELECT atc93p FROM tc93 WHERE atc930={TC93F}") == "0",
        sql(f"SELECT atc93p||'|'||coalesce(aae236::text,'~') FROM tc93 WHERE atc930={TC93F}"))
    r = proc("PKG_工资发放.PRC_TC93_PASS", {"atc930": "209973999", "atc932": "209912", "aae011": USER})
    rec("TC93_PASS 未知键 -1 面 (bc62 同判)", r.get("appCode") == -1, json.dumps(r, ensure_ascii=False)[:80])

    r = proc("PKG_工资发放.PRC_工资导入提交",
             {"ace100": "209973999", "atb930": str(TB93F), "aae002": "209912",
              "atc937": "1", "aae011": USER})
    rec("工资导入提交 路由活 (过 tb93+DUP 门→'当月工资表已经确认'面; 真效归 bc62)",
        r.get("appCode") == -1 and "当月工资表已经确认" in str(r.get("errMsg", "")),
        json.dumps(r, ensure_ascii=False)[:100])

    r = proc("PKG_工资发放.PRC_修改工资细项模板",
             {"atb930": str(TB93F), "atc931": "209912", "atc932": "209912", "atc937": "1"})
    rec("修改工资细项模板(名册导出面) flag 面", r.get("appCode") == 1 and "flag" in r,
        json.dumps(r, ensure_ascii=False)[:90])

    r = proc("PKG_工资发放.PRC_按单位计算平均工资",
             {"atb930": str(TB93F), "ksny": "209901", "jsny": "209912", "lb": "2", "nzj": "0",
              "aae011": USER})
    rec("按单位计算平均工资 路由活 (夹具无工资行→空集面)", r.get("appCode") in (1, -1),
        json.dumps(r, ensure_ascii=False)[:90])

    r = proc("PKG_工资发放.PRC_计算补偿金",
             {"atc900": "209971901", "atb930": str(TB93F), "atd049": "1"})
    rec("计算补偿金 路由活 (atb90y 门面)", r.get("appCode") in (1, -1),
        json.dumps(r, ensure_ascii=False)[:100])

    print("== 清场 ==")
    cleanup()
    rec("清场零残留", sql(f"SELECT count(1) FROM tc93 WHERE atc930={TC93F}") == "0" and
        sql(f"SELECT count(1) FROM tb93 WHERE atb930={TB93F}") == "0", "")

    print(f"\nPASS={len(PASS)} FAIL={len(FAIL)}")
    for f in FAIL:
        print("  FAIL:", f)
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
