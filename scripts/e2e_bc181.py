#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""181 甄别批探针: M23/M24/M25 mx/mxjs 甄别后接线验证(work/batch181_kaoju.md)。
覆盖: ①AA97 未确认基数端点(四过滤列 aaa97f/aaa971/aae100/atc900 逐列证) ②PRC_CHANGE_BASE
no-op 活面(dump L1602 活体注释死, B6-2 重建轨) ③PRC_PASS_JS 重建轨(ac10 atc9t4 行翻+幂等面
+无匹配行面) ④mxjs 查询腿 REQ-91c018ad(条件+atc932 asc 排序) ⑤静态锚('27' doZhongzhi/
confirm 文案 verbatim/PASS_JS 文案 verbatim/mx 判死=audit.js 零接线/dsf-tip 两钮)。
铁律1 证据: PKG_RCPQ_FZ spec+body 双 INVALID(备份库 FzProbe 实测活调 ORA-04063/06508),
生产运行时=报错面; 新面=可用重建轨(有意差异备案)。
夹具带 209981xxx(隔离键位段, 与 bc180 209979xxx 不相交); 单跑勿与回归并行(067 课)。"""
import json
import subprocess
import datetime
import urllib.request
import urllib.error

PG = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
BASE = "http://localhost:8080"
PASS, FAIL = [], []
CUR_Y = str(datetime.datetime.now().year)

FXT = {
    "aa97_a": 209981001, "aa97_k": 209981002,   # ①AA97 活行(过滤四列全中)
    "aa97_e1": 209981011, "aa97_k1": 209981012,  # ①aae100='1' 行
    "aa97_f0": 209981021, "aa97_k0": 209981022,  # ①aaa97f='0' 行
    "aa97_y0": 209981031, "aa97_ky": 209981032,  # ①aaa971=去年 行
    "ac10_1": 209981901, "ac10_2": 209981902,    # ③PASS_JS 两行(atc932 202610/202609 排序证)
    "ac10_3": 209981903,                          # ③'4' 支
    "ac10_id1": 20998190101, "ac10_id2": 20998190102, "ac10_id3": 20998190103,
}


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(("✅" if ok else "❌"), name, ("— " + detail if detail else ""))


def sql(q):
    r = subprocess.run(["psql", PG, "-tAc", q], capture_output=True, text=True)
    if r.returncode != 0:
        print("SQL-ERR:", q[:80], r.stderr.strip().splitlines()[:1])
    return (r.stdout or "").strip()


def http(method, path, body=None):
    req = urllib.request.Request(BASE + path, method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            raw = resp.read().decode()
            try:
                return resp.status, json.loads(raw)
            except Exception:
                return resp.status, raw
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.load(e)
        except Exception:
            return e.code, {}


def clean():
    sql("; ".join([
        f"DELETE FROM aa97 WHERE aaa970 IN ({FXT['aa97_k']},{FXT['aa97_k1']},{FXT['aa97_k0']},{FXT['aa97_ky']})",
        f"DELETE FROM ac10 WHERE id IN ({FXT['ac10_id1']},{FXT['ac10_id2']},{FXT['ac10_id3']})",
    ]))


def fixture():
    clean()
    y0 = str(datetime.datetime.now().year - 1)
    sql(f"INSERT INTO aa97 (aaa970, atc900, aac001, aaa97f, aaa971, aae100) VALUES "
        f"({FXT['aa97_k']}, {FXT['aa97_a']}, 20990986, '1', '{CUR_Y}', '0'),"
        f"({FXT['aa97_k1']}, {FXT['aa97_e1']}, 20990986, '1', '{CUR_Y}', '1'),"
        f"({FXT['aa97_k0']}, {FXT['aa97_f0']}, 20990986, '0', '{CUR_Y}', '0'),"
        f"({FXT['aa97_ky']}, {FXT['aa97_y0']}, 20990986, '1', '{y0}', '0')")
    sql(f"INSERT INTO ac10 (id, atc900, aac101, atc9t4, atc932) VALUES "
        f"({FXT['ac10_id1']}, {FXT['ac10_1']}, '2', '2', 202610),"
        f"({FXT['ac10_id2']}, {FXT['ac10_1']}, '2', '2', 202609),"
        f"({FXT['ac10_id3']}, {FXT['ac10_3']}, '2', '2', 202611)")


def main():
    fixture()
    # ---------- ①AA97 未确认基数端点 ----------
    st, r = http("GET", f"/wb/aa97-unconfirmed/{FXT['aa97_a']}")
    rec("A1 活行命中 aaa970", st == 200 and r.get("aaa970") == str(FXT["aa97_k"]), str(r)[:60])
    st, r = http("GET", f"/wb/aa97-unconfirmed/{FXT['aa97_e1']}")
    rec("A2 aae100='1' 过滤", st == 200 and r.get("aaa970") is None, str(r)[:60])
    st, r = http("GET", f"/wb/aa97-unconfirmed/{FXT['aa97_f0']}")
    rec("A3 aaa97f='0' 过滤", st == 200 and r.get("aaa970") is None, str(r)[:60])
    st, r = http("GET", f"/wb/aa97-unconfirmed/{FXT['aa97_y0']}")
    rec("A4 aaa971 年段过滤", st == 200 and r.get("aaa970") is None, str(r)[:60])
    st, r = http("GET", "/wb/aa97-unconfirmed/209981999")
    rec("A5 查无行 null 面", st == 200 and r.get("aaa970") is None, str(r)[:60])

    # ---------- ④mxjs 查询腿(须在 B 段 PASS_JS 翻转前跑——atc9t4='2' 条件即被翻掉) ----------
    st, r = http("GET", f"/interaction/REQ-91c018ad83de4f87ac785f94a3bef152"
                       f"?store=ac10Store&aac101=2&atc9t4=2&atc900={FXT['ac10_1']}&sort=atc932&order=asc")
    rows = r.get("rows", []) if isinstance(r, dict) else []
    seq = [str(x.get("atc932")) for x in rows]
    rec("C1 查询腿条件命中两行", st == 200 and len(rows) == 2, str(seq)[:60])
    rec("C2 atc932 asc 排序", seq == sorted(seq, key=lambda v: int(v or 0)) and seq == ["202609", "202610"],
        str(seq)[:60])

    # ---------- ②PRC_CHANGE_BASE no-op 活面 ----------
    st, r = http("POST", "/proc/" + "PKG_RCPQ_FZ.PRC_CHANGE_BASE",
                 {"aaa970": str(FXT["aa97_k"]), "aae003": "202610", "aae011": "liuxch",
                  "aae017": "x", "aae019": "x", "aae020": "x", "aae022": "x"})
    rec("B1 CHANGE_BASE appCode=1(no-op 重建轨)", st == 200 and r.get("appCode") == 1, str(r)[:80])

    # ---------- ③PRC_PASS_JS 重建轨 ----------
    st, r = http("POST", "/proc/PKG_RCPQ_FZ.PRC_PASS_JS",
                 {"atc900": str(FXT["ac10_1"]), "atc9t4": "3"})
    n3 = sql(f"SELECT count(*) FROM ac10 WHERE atc900={FXT['ac10_1']} AND atc9t4='3'")
    rec("B2 PASS_JS('3') 两行翻", st == 200 and r.get("appCode") == 1 and n3 == "2",
        f"n3={n3}")
    st, r = http("POST", "/proc/PKG_RCPQ_FZ.PRC_PASS_JS",
                 {"atc900": str(FXT["ac10_1"]), "atc9t4": "3"})
    n2left = sql(f"SELECT count(*) FROM ac10 WHERE atc900={FXT['ac10_1']} AND atc9t4='2'")
    rec("B3 PASS_JS 幂等(WHERE atc9t4='2' 不再命中)", st == 200 and r.get("appCode") == 1 and n2left == "0",
        f"n2left={n2left}")
    st, r = http("POST", "/proc/PKG_RCPQ_FZ.PRC_PASS_JS",
                 {"atc900": str(FXT["ac10_3"]), "atc9t4": "4"})
    n4 = sql(f"SELECT atc9t4 FROM ac10 WHERE id={FXT['ac10_id3']}")
    rec("B4 PASS_JS('4') 不通过支", st == 200 and r.get("appCode") == 1 and n4 == "4", f"atc9t4={n4}")
    st, r = http("POST", "/proc/PKG_RCPQ_FZ.PRC_PASS_JS",
                 {"atc900": "209981999", "atc9t4": "3"})
    rec("B5 无匹配行 appCode=1(旧 :1881 零行 UPDATE 同面)", st == 200 and r.get("appCode") == 1, str(r)[:60])

    # ---------- ⑤静态锚 ----------
    js = open("rcpq-web/src/main/resources/static/js/pages/audit.js", encoding="utf-8").read()
    rec("S1 DLGS['27'] kind doZhongzhi", 'kind: "doZhongzhi"' in js)
    rec("S2 CHANGE_BASE 调用+aa97 端点在链", "PKG_RCPQ_FZ.PRC_CHANGE_BASE" in js and "/aa97-unconfirmed/" in js)
    ok_c = "年缴费基数已经导入,但尚未生效,是否采用新基数生成补退明细?选择”否“,在[工资基数确认]时,该人将不再生成补退明细。" in js
    rec("S3 confirm 文案 verbatim(zhongzhi_sh.js:67)", ok_c)
    ok_p = "基数调整审核通过,请继续操作。" in js and "基数调整审核不通过,请继续操作。" in js
    rec("S4 PASS_JS 文案 verbatim(mxjs.js:28/:52)", ok_p)
    rec("S5 mx 判死=audit.js 零接线(无 tdbd_dialog_mx\" 引用)", 'tdbd_dialog_mx"' not in js and "REQ-6fba876" not in js)
    rec("S6 dsf-tip mxjs 两钮+守卫链 note", js.count("tdbd_dialog_mxjs") >= 3 and "全 部 审 核 通 过" in js and "审 核 不 通 过" in js)
    kt = open("rcpq-web/src/main/kotlin/com/jlrc/rcpq/web/WorkbenchController.kt", encoding="utf-8").read()
    ok_k = '/aa97-unconfirmed/{atc900}' in kt and "aaa97f='1'" in kt and "to_char(now(),'yyyy')" in kt and "aae100='0'" in kt
    rec("S7 端点四过滤列 verbatim(旧 :64 hql 同构)", ok_k)

    clean()
    print(f"\n===== PASS={len(PASS)} FAIL={len(FAIL)} =====")
    if FAIL:
        print("FAIL:", FAIL)
    return 1 if FAIL else 0


if __name__ == "__main__":
    raise SystemExit(main())
