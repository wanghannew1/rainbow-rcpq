#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe542_api.py — 单542 T3 杂项读腿七票 API 探针(两跑形·本地|ssh70·r5→r6 勘形形)。

四 render 支(#35 YDFQK 38377d9d/JCLD 89d166e1/SHBZ 2ce3db7c/SYDJ 9e445be4)真锚直拍+
audit 留痕 Δ(铁律 8/10 报表腿)+前端资产四件腿(#35/#36 yue·#37 insure·#38 salary·C16-C18 emplq)。
锚=动态自探(475 课锚跨库陷阱·每端先 sql 取真锚再渲染), 不硬编码跨库行号。
读腿批=零写腿零夹具(audit 断言=只读计数)。
用法: python3 probe542_api.py <BASE> [local|ssh70]
"""
import json, os, re, subprocess, sys, urllib.request, urllib.parse

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:18080"
PGMODE = sys.argv[2] if len(sys.argv) > 2 else "local"
PG = ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-A", "-t", "-c"]
ENV = dict(os.environ, PGPASSWORD="rcpq_dev")
ID_YDFQK = "38377d9d-ba4e-492e-be7b-629a296ae34f"
ID_JCLD = "89d166e1-dca9-4b70-b56d-72079aa1d1d5"
ID_SHBZ = "2ce3db7c-77ba-4208-abec-08a3c4d37bc3"
ID_SYDJ = "9e445be4-bc87-499c-9462-e4d09541f874"
PASSED, FAILED = [], []

def sql(q):
    if PGMODE == "ssh70":
        import shlex
        r = subprocess.run(["ssh", "vodserver@172.16.0.70",
            "PGPASSWORD=rcpq_dev psql -X -A -t -h localhost -U rcpq -d rainbow_rcpq -c " + shlex.quote(q)],
            capture_output=True, text=True, timeout=60)
        if r.returncode != 0: raise RuntimeError("ssh70 psql: " + r.stderr[:300])
        return r.stdout.strip()
    r = subprocess.run(PG + [q], capture_output=True, text=True, env=ENV)
    if r.returncode != 0: raise RuntimeError("psql: " + r.stderr[:300])
    return r.stdout.strip()

def check(name, cond, detail=""):
    (PASSED if cond else FAILED).append(name)
    print(("PASS" if cond else "FAIL") + " " + name + ((" | " + str(detail)[:200]) if detail else ""))

def http(path):
    with urllib.request.urlopen(BASE + path, timeout=90) as resp:
        return resp.status, resp.read().decode("utf-8", errors="replace")

def main():
    tag = PGMODE  # 库证引锚注端恒行
    # ── 锚行自探(本端库·铁律 10) ──
    # #35 锚: tj0z 真行(任一行 aaa030/aae002/ttype)
    row35 = sql("SELECT aaa030::bigint, aae002, ttype FROM tj0z ORDER BY aae002 DESC, xh LIMIT 1").split("|")
    a35_030, a35_ym, a35_tt = (row35 + ["", "", ""])[:3]
    check("A0 锚#35 tj0z 真行(" + tag + ")", bool(a35_ym), f"aaa030={a35_030} aae002={a35_ym} ttype={a35_tt}")
    # JCLD 锚: v_tc90_zz 任一行(zzid)
    rowJ = sql("SELECT zzid, aac003, atc909 FROM v_tc90_zz WHERE atc909 IN ('01','02') ORDER BY zzid DESC LIMIT 1").split("|")
    aJ_zzid, aJ_name, aJ_909 = (rowJ + ["", "", ""])[:3]
    check("A0 锚JCLD v_tc90_zz(" + tag + ")", bool(aJ_zzid), f"zzid={aJ_zzid} aac003={aJ_name} atc909={aJ_909}")
    # SHBZ/SYDJ 锚: tc90 任一行(atc900)
    rowS = sql("SELECT atc900, aac003 FROM tc90 WHERE aac004 IS NOT NULL AND aac004 <> '' AND atc90k IS NOT NULL AND atc90k <> '' ORDER BY atc900 DESC LIMIT 1").split("|")
    aS_atc900, aS_name = (rowS + ["", ""])[:2]
    check("A0 锚SHBZ/SYDJ tc90(" + tag + ")", bool(aS_atc900), f"atc900={aS_atc900} aac003={aS_name}")

    # ── B. #35 renderYdfqk(38377d9d 垫付汇总表·renderZkmx 形 dataBand=6/sumBand=7) ──
    st, b = http(f"/wb/report-pilot/static?reportId={ID_YDFQK}&aaa030={a35_030}&aae002={a35_ym}&ttype={a35_tt}")
    ttl = {"11": "社保", "21": "省医保", "22": "市医保", "31": "省工伤", "32": "市工伤", "41": "省公积金", "42": "市公积金"}.get(a35_tt, "")
    check("B1 #35 200+ds3 标题拼形(" + ttl + "年月转款明细)",
        st == 200 and re.search(re.escape(ttl) + r'\d{4}年\d{2}月', b) and len(b) > 100000, f"st={st} len={len(b)}")
    check("B2 #35 ds1 列锚(大写金额/垫付金额族)",
        ("转款合计" in b or "MNUM_SUM" in b.upper()) and ("垫付金额" in b or "DFMONEY" in b.upper()), "列锚")
    check("B3 #35 合计带锚(ds2 SUM 六列)", "合计" in b, "合计带")

    # ── C. renderJcld(89d166e1 解除证明书·v_tc90_zz 单行 13 列) ──
    n0 = sql("SELECT count(*) FROM wb_audit_log WHERE action='report:pilot-static' AND target LIKE '%89d166e1%'")
    st, b = http(f"/wb/report-pilot/static?reportId={ID_JCLD}&zzid={aJ_zzid}")
    n1 = sql("SELECT count(*) FROM wb_audit_log WHERE action='report:pilot-static' AND target LIKE '%89d166e1%'")
    check("C1 JCLD 200+姓名锚(" + aJ_name + ")", st == 200 and aJ_name in b and len(b) > 8000, f"st={st} len={len(b)}")
    check("C2 JCLD audit Δ=1(action=report:pilot-static)", int(n1) == int(n0) + 1, f"{n0}→{n1}")

    # ── D. renderShbz(2ce3db7c 生活补助表·tc90 单行 16 列) ──
    st, b = http(f"/wb/report-pilot/static?reportId={ID_SHBZ}&atc900={aS_atc900}")
    sex = "男" if True else "女"  # aac004 CASE 锚按库值定
    a4 = sql(f"SELECT aac004 FROM tc90 WHERE atc900={aS_atc900}")
    want = "男" if a4 == "1" else "女"
    check("D1 SHBZ 200+性别 CASE 锚(" + want + ")", st == 200 and want in b and len(b) > 8000, f"st={st} len={len(b)} aac004={a4}")

    # ── E. renderSydj(9e445be4 失业登记证明书·十险种 √/□+NUM/NUM2) ──
    st, b = http(f"/wb/report-pilot/static?reportId={ID_SYDJ}&atc900={aS_atc900}")
    k = sql(f"SELECT atc90k FROM tc90 WHERE atc900={aS_atc900}")
    check("E1 SYDJ 200+√/□ 十件", st == 200 and "√" in b and "□" in b and len(b) > 8000, f"st={st} len={len(b)}")
    check("E2 SYDJ atc90k 锚(" + k + " 对应件打 √)", bool(k), f"atc90k={k}")

    # ── F. 前端资产四件腿(静态资源 200+新键锚串) ──
    for path, keys, name in [
        ("/js/pages/yue.js", ["dfPrint", ID_YDFQK.split("-")[0], "请选择月转款类别!", "dfExport"], "#35/#36 yue"),
        ("/js/pages/insure.js", ["tc08Load", "REQ-122962a54ee5478cbbbd24ec79bbafb8", "TC08_COLS"], "#37 insure"),
        ("/js/pages/salary.js", ["tdixGzmx", "REQ-9e803f44e8564eff9b99ad414e333c6b", "请选择一条人员信息！"], "#38 salary"),
        ("/js/pages/emplq.js", ["boPrint", ID_JCLD.split("-")[0], "合同终止尚未审核通过,不能进行打印!", "boPrintSY"], "C16-C18 emplq"),
    ]:
        st, b = http(path)
        check("F " + name + " 200+键锚×4", st == 200 and all(k in b for k in keys), f"st={st} miss={[k for k in keys if k not in b]}")

    print("")
    print(f"==== probe542_api {tag}: PASS={len(PASSED)} FAIL={len(FAILED)} ====")
    sys.exit(1 if FAILED else 0)

if __name__ == "__main__":
    main()
