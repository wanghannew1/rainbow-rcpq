#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""回执 179 修正波 e2e: '21'→bgsh 改接(174 验收二.5 裁)+M20 '22'/'X' 双分支·doXuqsh
(178 §三.2 裁准同波)+M26 DLGS['B'] 摘除(178 §三.5)+发票删除腿(176 验收候裁①, I148 ⑤计划)。
层次: 静态资产锚 → pkmap 勘正运行时证(查询参数列名过滤生效) → '21' doCbSh 不通过腿 →
doXuqsh 三行分支(aae002 已起费/未起费/'4' 不通过+temp 缺失守卫) → /invoices/delete
守卫 verbatim+整批不落库+逻辑删+审计留痕。
旧行为锚: tdbd_cont.js:554('21' 实挂 bgsh)/:571-614('22' 双分支), bgsh.js:21(保存腿
REQ-1d7d5f25)/:45(查询腿 REQ-4cc01638), xuqsh.js:93-118(doSave 三行分支), tdlb_cont.js:66-101
(doDel: confirm :71/守卫 :77-79/逻辑删/保存成功 :94)。
夹具带 209979xxx; USER=liuxch(175 修订一 §五 真实在用号, 铁律8 留痕)。单跑勿与回归并行(067 课)。"""
import json
import subprocess
import urllib.request
import urllib.error
from urllib.parse import quote

PG = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
BASE = "http://localhost:8080"
USER = "liuxch"
PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(("✅" if ok else "❌"), name, ("— " + detail if detail else ""))


def sql(q):
    r = subprocess.run(["psql", PG, "-tAc", q], capture_output=True, text=True)
    if r.returncode != 0:
        print("SQL-ERR:", q[:70], r.stderr.strip().splitlines()[:1])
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
                return resp.status, raw  # 静态资产(JS)返回原文
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.load(e)
        except Exception:
            return e.code, {}


def interact_get(code, params):
    from urllib.parse import urlencode
    return http("GET", "/interaction/" + quote(code) + "?" + urlencode(params))


def interact_post(code, body):
    return http("POST", "/interaction/" + quote(code), body)


# ---------- 夹具(209979 段) ----------
FXT = {
    "tb91_21": 209979003,   # '21' doCbSh 不通过腿
    "renew1": 209979011, "temp1": 209979012,   # doXuqsh case1: aae002 已起费(过去)
    "renew2": 209979021, "temp2": 209979022,   # case2: aae002 未起费(未来)
    "renew3": 209979031, "temp3": 209979032,   # case3: atb912='4'
    "tb91_xq": 209979013,   # doXuqsh tb91 盖章行
    "inv_1": 209979101, "inv_0": 209979102,    # tb99: dstatus '1'(已开票) / '0'
}


def setup():
    cleanup()
    sql(f"INSERT INTO tb91 (atb910, atb911, atb91z, atb912, atb900) "
        f"VALUES ({FXT['tb91_21']}, '21', 209979999, '2', '')")
    TC90_COLS = ("atc900, atb90r, aaa203, aaa503, aaa603, aae002, atc90p, atc90w, atc90pa, atc90r,"
                 " aab299, bab305, aae00b, aab004, aac003, aac001, aab001_1, id_1, aab004_1, aae100")
    # case1: aae002=202601(2026年01月, 真过去月→已起费; 课: 2099xx 是隔离键位段不是过去月!)
    # → renew aae100='1'/atb90r='3', temp atb90r='5'/aae100='0'
    sql(f"INSERT INTO tc90 ({TC90_COLS}) VALUES ({FXT['renew1']}, '2', 202504, 202504, 202504, 202601, "
        f"'0', '0', '0', '2', '新299', '新305', 'B000179', '179探针单位', '179探针员', 20990983, 0, '旧ID1', '旧部门1', '0')")
    sql(f"INSERT INTO tc90 ({TC90_COLS}) VALUES ({FXT['temp1']}, '3', 209804, 209804, 209804, 209801, "
        f"'0', '0', '0', '2', '新299', '新305', 'B000179', '179探针单位', '179探针员', 20990983, 0, '旧ID1', '旧部门1', '1')")
    # case2: aae002=209911(未起费, > 当月) → renew aae100='0'/atb90r='3', temp atb90r='3'/aae100='1'
    sql(f"INSERT INTO tc90 ({TC90_COLS}) VALUES ({FXT['renew2']}, '2', 209904, 209904, 209904, 209911, "
        f"'0', '0', '0', '2', '新299', '新305', 'B000179', '179探针单位', '179探针员', 20990983, 0, '旧ID1', '旧部门1', '0')")
    sql(f"INSERT INTO tc90 ({TC90_COLS}) VALUES ({FXT['temp2']}, '3', 209804, 209804, 209804, 209801, "
        f"'0', '0', '0', '2', '新299', '新305', 'B000179', '179探针单位', '179探针员', 20990983, 0, '旧ID1', '旧部门1', '1')")
    # case3: atb912='4' → renew atb90r='4', temp 不动(aae002 不参与该支)
    sql(f"INSERT INTO tc90 ({TC90_COLS}) VALUES ({FXT['renew3']}, '2', 202504, 202504, 202504, 202601, "
        f"'0', '0', '0', '2', '新299', '新305', 'B000179', '179探针单位', '179探针员', 20990983, 0, '旧ID1', '旧部门1', '0')")
    sql(f"INSERT INTO tc90 ({TC90_COLS}) VALUES ({FXT['temp3']}, '3', 209804, 209804, 209804, 209801, "
        f"'0', '0', '0', '2', '新299', '新305', 'B000179', '179探针单位', '179探针员', 20990983, 0, '旧ID1', '旧部门1', '1')")
    sql(f"INSERT INTO tb91 (atb910, atb911, atb91z, atb912, atb900) "
        f"VALUES ({FXT['tb91_xq']}, '22', {FXT['renew1']}, '2', '')")
    sql(f"INSERT INTO tb99 (atb990, atb99y, atb994, aab004, atb993, aae011, dstatus) VALUES "
        f"({FXT['inv_1']}, '179探针抬头甲', 111.11, '179探针单位', 'P1', '{USER}', '1')")
    sql(f"INSERT INTO tb99 (atb990, atb99y, atb994, aab004, atb993, aae011, dstatus) VALUES "
        f"({FXT['inv_0']}, '179探针抬头乙', 222.22, '179探针单位', 'P2', '{USER}', '0')")


def cleanup():
    ids = ",".join(str(v) for v in FXT.values())
    sql(f"DELETE FROM tb99 WHERE atb990 IN ({ids})")
    sql(f"DELETE FROM tb91 WHERE atb910 IN ({FXT['tb91_21']},{FXT['tb91_xq']})")
    sql(f"DELETE FROM tc90 WHERE atc900 IN ({FXT['renew1']},{FXT['temp1']},{FXT['renew2']},"
        f"{FXT['temp2']},{FXT['renew3']},{FXT['temp3']})")


def main():
    pre = sql(f"SELECT count(*) FROM tb91 WHERE atb910 BETWEEN 209979000 AND 209979999")
    if pre != "0":
        print("⚠️ 209979 段 tb91 有存量(", pre, ") 先清场")
    setup()
    try:
        # ---- §0 静态资产锚 ----
        st, auditjs = http("GET", "/js/pages/audit.js")
        body = auditjs if isinstance(auditjs, str) else json.dumps(auditjs)
        rec("S1 audit.js '21' 条目挂 bgsh(4cc01638 查询腿)",
            '"REQ-4cc016388145489591ba495440abb522", "tc92Store"' in body
            and '员工变更审核 (bgsh)' in body)
        rec("S2 audit.js '21' save=1d7d5f25(bgsh 保存腿)",
            '"REQ-1d7d5f25ee0e42488fb1d37de84f3b98", kind: "doCbSh"' in body)
        rec("S3 M26 DLGS['B'] 已摘除", '"B": { t: "员工变更审核' not in body)
        rec("S4 M20 '22' 双分支(atb91z 非空→X)",
            'if (rk === "22" && !(row.atb91z == null)) rk = "X";' in body)
        rec("S5 'X' doXuqsh kind+temp 行装载",
            'kind: "doXuqsh"' in body and '"tc90StoreTemp"' in body)
        rec("S6 pkmap 方向修正(p[rk]=row[qk])", 'p[rk2] = row[qk2]' in body or 'p[rk] = row[qk]' in body)
        st, moneyjs = http("GET", "/js/pages/money.js")
        mbody = moneyjs if isinstance(moneyjs, str) else json.dumps(moneyjs)
        rec("S7 money.js 发票删除键+confirm 逐字",
            'invoiceDelete' in mbody and '请确认是否删除此发票信息?' in mbody)

        # ---- §1 pkmap 勘正运行时证: 列名参数过滤生效(修正前 atc920 非参数名→全表) ----
        st, r = interact_get("REQ-4cc016388145489591ba495440abb522",
                             {"store": "tc92Store", "atc920": "209979999"})
        rec("A1 bgsh 查询腿 atc920 过滤生效(不存在键→0 行)",
            st == 200 and r.get("totalCount") == 0, f"totalCount={r.get('totalCount')}")

        # ---- §2 '21' doCbSh 不通过腿(atb912='4' 仅落 tb91, 不动 tc90 族=旧 doCbSh 分支) ----
        st, r = interact_post("REQ-1d7d5f25ee0e42488fb1d37de84f3b98", {
            "atc900": 209979999,
            "tb91": {"atb910": FXT["tb91_21"], "atb911": "21", "atb91z": 209979999,
                     "atb912": "4", "aae013": "179e2e不通过", "bae036": "2026-12-07 15:00:00"},
            "tc92": {}})
        ok = st == 200 and r.get("doCbSh", {}).get("applied") is False
        d = sql(f"SELECT atb912||'/'||coalesce(aae013,'') FROM tb91 WHERE atb910={FXT['tb91_21']}")
        rec("A2 '21' 不通过腿: doCbSh applied=false+tb91 落 atb912=4/aae013",
            ok and d == "4/179e2e不通过", d)

        # ---- §3 M20 doXuqsh 三行分支 ----
        XQ = "REQ-tdbd_dialog_xuqsh-tc90Store-Save"
        st, r = interact_post(XQ, {"renew": {"atc900": FXT["renew1"], "aae002": 202601},
                                   "temp": {"atc900": FXT["temp1"]},
                                   "tb91": {"atb910": FXT["tb91_xq"], "atb911": "22",
                                            "atb912": "3", "aae013": None}})
        got = r.get("doXuqsh", {})
        rec("A3 xuqsh 已起费支: renew 3/'1'+temp 5/'0'",
            st == 200 and got.get("renewAtb90r") == "3" and got.get("renewAae100") == "1"
            and got.get("tempAtb90r") == "5" and got.get("tempAae100") == "0", json.dumps(got, ensure_ascii=False))
        db1 = sql(f"SELECT atb90r||'/'||aae100 FROM tc90 WHERE atc900={FXT['temp1']}")
        rec("A4 case1 temp 落库(dstatus 链独立): atb90r=5/aae100=0", db1 == "5/0", db1)
        st, r = interact_post(XQ, {"renew": {"atc900": FXT["renew2"], "aae002": 209911},
                                   "temp": {"atc900": FXT["temp2"]},
                                   "tb91": {"atb910": FXT["tb91_xq"], "atb911": "22", "atb912": "3"}})
        got = r.get("doXuqsh", {})
        rec("A5 xuqsh 未起费支: renew 3/'0'+temp 3/'1'(原合同仍有效)",
            st == 200 and got.get("renewAtb90r") == "3" and got.get("renewAae100") == "0"
            and got.get("tempAtb90r") == "3" and got.get("tempAae100") == "1", json.dumps(got, ensure_ascii=False))
        st, r = interact_post(XQ, {"renew": {"atc900": FXT["renew3"], "aae002": 202601},
                                   "temp": {"atc900": FXT["temp3"]},
                                   "tb91": {"atb910": FXT["tb91_xq"], "atb911": "22", "atb912": "4",
                                            "aae013": "179e2e续签不通过"}})
        got = r.get("doXuqsh", {})
        rec("A6 xuqsh 不通过支: renew atb90r=4, temp 不动(3/'1')",
            st == 200 and got.get("renewAtb90r") == "4" and got.get("tempAtb90r") == "3"
            and got.get("tempAae100") == "1", json.dumps(got, ensure_ascii=False))
        d = sql(f"SELECT atb912||'/'||coalesce(aae013,'-') FROM tb91 WHERE atb910={FXT['tb91_xq']}")
        rec("A7 xuqsh tb91 盖章落库(最后一次=4/意见)", d == "4/179e2e续签不通过", d)
        st, r = interact_post(XQ, {"renew": {"atc900": FXT["renew1"], "aae002": 202601},
                                   "tb91": {"atb910": FXT["tb91_xq"], "atb912": "3"}})
        rec("A8 守卫: 缺 temp 节→-30001 错误", st == 200 and r.get("code") == -30001
            and "缺少 temp" in str(r.get("error")), str(r)[:90])

        # ---- §4 发票删除腿(P3/I148 ⑤计划) ----
        lst = json.load(urllib.request.urlopen(
            BASE + "/wb/invoices?aae011=" + quote(USER), timeout=30))
        ids0 = {x["atb990"] for x in lst}
        rec("B1 /invoices 面见两夹具行", FXT["inv_1"] in ids0 and FXT["inv_0"] in ids0)
        st, r = http("POST", "/wb/invoices/delete", {"atb990s": [FXT["inv_1"], FXT["inv_0"]]})
        rec("B2 守卫 verbatim(混 '1' 行整批拒, -30004)",
            st == 400 and r.get("code") == -30004
            and r.get("error") == "被选中的发票信息有的已开具发票，无法批量删除!", str(r)[:90])
        d = sql(f"SELECT dstatus FROM tb99 WHERE atb990 IN ({FXT['inv_1']},{FXT['inv_0']}) ORDER BY atb990")
        rec("B3 整批不落库: 两行 dstatus 原样(1/0)", d == "1\n0", d.replace("\n", "/"))
        st, r = http("POST", "/wb/invoices/delete", {"atb990s": [FXT["inv_0"]]})
        rec("B4 单删 '0' 行: 保存成功!", st == 200 and r.get("msg") == "保存成功!", str(r)[:90])
        d = sql(f"SELECT dstatus FROM tb99 WHERE atb990={FXT['inv_0']}")
        rec("B5 逻辑删落库 dstatus=-1", d == "-1", d)
        lst = json.load(urllib.request.urlopen(
            BASE + "/wb/invoices?aae011=" + quote(USER), timeout=30))
        ids1 = {x["atb990"] for x in lst}
        rec("B6 读面收敛: 删除行出列(dstatus in 0,1 域), '1' 行仍在",
            FXT["inv_0"] not in ids1 and FXT["inv_1"] in ids1)
        st, r = http("POST", "/wb/invoices/delete", {"atb990s": []})
        rec("B7 空选拦(请至少选择一条数据!)", st == 400 and "请至少选择一条数据!" in str(r.get("error")), str(r)[:60])
        n = sql("SELECT count(*) FROM wb_audit_log WHERE action='wb:invoices-delete'")
        rec("B8 审计留痕 wb:invoices-delete ≥3", int(n or 0) >= 3, n)
    finally:
        cleanup()
    print(f"\n==== 179 e2e: PASS={len(PASS)} FAIL={len(FAIL)} ====")
    if FAIL:
        print("失败项:", FAIL)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
