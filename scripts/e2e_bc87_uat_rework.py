#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""bc87 e2e (桥单 20261201-087): UAT 打回返工三根修断言.
FB-001 模板生成器按解析位铺列(tc30_bp 17列) | FB-002 tc07 弹窗 atb930 透传(special.js needMatch)
| FB-003 tc95_bp 模板端点 200(data_from=0 面) + salary.js 下载键 | 数据集 2098 专段持久在册.
双跑幂等: 各面上传→校验→清场."""
import io
import json
import subprocess
import sys
import urllib.parse
import urllib.request
import openpyxl

BASE = "http://localhost:8080"
PG = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
N = {"pass": 0, "fail": 0}


def ck(label, cond, detail=""):
    N["pass" if cond else "fail"] += 1
    print(("✅" if cond else "❌"), label, detail[:100])


def sql(q):
    r = subprocess.run(["psql", PG, "-tAc", q], capture_output=True, text=True)
    return (r.stdout or "").strip()


def get_template(tid):
    return urllib.request.urlopen(BASE + "/import/sys/" + tid + "/template", timeout=60).read()


def upload(tid, data, params):
    b = b"----bck87"
    parts = [b"--%s\r\nContent-Disposition: form-data; name=\"file\"; filename=\"%s.xlsx\"\r\n"
             b"Content-Type: application/octet-stream\r\n\r\n" % (b, tid.encode()), data,
             b"\r\n--%s\r\nContent-Disposition: form-data; name=\"parameters\"\r\n\r\n" % b,
             json.dumps(params).encode(), b"\r\n--%s--\r\n" % b]
    req = urllib.request.Request(BASE + "/import/sys/" + tid, data=b"".join(parts),
                                 headers={"Content-Type": "multipart/form-data; boundary=----bck87"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read())


def proc(name, body):
    req = urllib.request.Request(BASE + "/proc/" + urllib.parse.quote(name, safe=""),
                                 data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read())


def page_contains(path, *keys):
    s = open(path, encoding="utf-8").read()
    return all(k in s for k in keys)


N1, I1 = "张UAT一", "22018119880520001X"

# ── FB-001: tc30_bp 引擎模板按解析位铺列(17 列, 缺位空头) + 按位上传校验全绿 ──
try:
    tpl = get_template("tc30_bp")
    ws = openpyxl.load_workbook(io.BytesIO(tpl)).active
    hdr = [ws.cell(row=1, column=c).value for c in range(1, ws.max_column + 1)]
    ck("FB-001 模板 200 且 17 列", ws.max_column == 17, f"cols={ws.max_column}")
    ck("FB-001 列头落解析位(1/3/12..16)",
       hdr[1] == "姓名" and hdr[3] == "身份证号码" and hdr[12] == "累计子女教育"
       and hdr[16] == "累计继续教育" and hdr[0] in ("", None),
       f"hdr1={hdr[1]} hdr3={hdr[3]} hdr12={hdr[12]}")
    for ri, vals in enumerate([{1: N1, 3: I1, 12: 1000, 13: 12000, 14: 0, 15: 12000, 16: 400},
                               {1: "张UAT二", 3: "220181198805200028", 12: 0, 13: 0, 14: 15000, 15: 12000, 16: 0}], start=2):
        for ci, v in vals.items():
            ws.cell(row=ri, column=ci + 1, value=v)
    buf = io.BytesIO(); openpyxl.openpyxl = openpyxl
    wb = ws.parent; wb.save(buf)
    up = upload("tc30_bp", buf.getvalue(),
                {"aae011": "jiaq", "abp003": "2099-12-15", "abp004": "2099-12-31"})
    ace = (up.get("ce10") or [0])[0]
    ck("FB-001 引擎模板上传落批次", up.get("succeed") and ace, f"msg={str(up.get('msg'))[:60]}")
    pr = proc("PKG_税务接口.PRC_薪金所得回盘校验", {"ace100": str(ace), "aae011": "jiaq",
                                                  "abp003": "2099-12-15", "abp004": "2099-12-31"})
    st = sql(f"SELECT COALESCE(string_agg(DISTINCT ace10a,','),'-') FROM tc30_bp WHERE ace100={ace}")
    ck("FB-001 铺列模板上传后校验全绿(ace10a=3)", st == "3" and pr.get("appCode") == 1,
       f"ace10a={st} appCode={pr.get('appCode')}")
    sql(f"DELETE FROM tc30_bp WHERE ace100={ace}")
    ck("FB-001 清场", sql(f"SELECT COUNT(*) FROM tc30_bp WHERE ace100={ace}") == "0")
except Exception as e:
    ck("FB-001 全链", False, repr(e)[:120])

# ── FB-002: tc07 上传参数=UI 新形态 {aae011, aae002, atb930} → 校验全绿; special.js needMatch 接线 ──
try:
    tpl = get_template("tc07_bp")
    ws = openpyxl.load_workbook(io.BytesIO(tpl)).active
    hdr = {ws.cell(row=1, column=c).value: c for c in range(1, ws.max_column + 1)}
    for ri, (nm, pid) in enumerate([(N1, I1), ("张UAT二", "220181198805200028")], start=2):
        ws.cell(row=ri, column=hdr["姓名"], value=nm)
        ws.cell(row=ri, column=hdr["公民身份号码"], value=pid)
        ws.cell(row=ri, column=hdr["单位险金合计"], value=100)
        ws.cell(row=ri, column=hdr["个人险金合计"], value=50)
    buf = io.BytesIO(); ws.parent.save(buf)
    up = upload("tc07_bp", buf.getvalue(), {"aae011": "jiaq", "aae002": "209912", "atb930": 37510})
    ace = (up.get("ce10") or [0])[0]
    pr = proc("PKG_派遣批量导入.PRC_保险补贴导入校验", {"ace100": str(ace), "aae011": "jiaq",
                                                  "aae002": "209912", "atb930": 37510})
    st = sql(f"SELECT COALESCE(string_agg(DISTINCT ace10a,','),'-') FROM tc07_bp WHERE ace100={ace}")
    ck("FB-002 tc07 UI 参数形态上传校验全绿", st == "3" and pr.get("appCode") == 1,
       f"ace10a={st} appCode={pr.get('appCode')}")
    sql(f"DELETE FROM tc07_bp WHERE ace100={ace}")
    ck("FB-002 清场", sql(f"SELECT COUNT(*) FROM tc07_bp WHERE ace100={ace}") == "0")
    ck("FB-002 special.js needMatch 接线",
       page_contains("rcpq-web/src/main/resources/static/js/pages/special.js",
                     "needMatch: true", "params.atb930 = st.atb930",
                     "t.needSettle || t.needMatch", "个人补退: 先选结算单元"))
except Exception as e:
    ck("FB-002 全链", False, repr(e)[:120])

# ── FB-003: tc95_bp 模板端点 200 + 53 列 + 上传落批次; salary.js 下载键在册 ──
try:
    tpl = get_template("tc95_bp")
    ws = openpyxl.load_workbook(io.BytesIO(tpl)).active
    ck("FB-003 模板 200 且 53 列", ws.max_column == 53, f"cols={ws.max_column}")
    ck("FB-003 列头第 0 行(aac003 列='姓名')",
       str(ws.cell(row=1, column=1).value) == "姓名", f"r1c1={ws.cell(row=1, column=1).value}")
    ws.cell(row=2, column=1, value=N1); ws.cell(row=2, column=2, value=I1); ws.cell(row=2, column=3, value=6800)
    ws.cell(row=3, column=1, value="张UAT二"); ws.cell(row=3, column=2, value="220181198805200028")
    ws.cell(row=3, column=3, value=5200)
    buf = io.BytesIO(); ws.parent.save(buf)
    up = upload("tc95_bp", buf.getvalue(), {"aae011": "jiaq"})
    ace = (up.get("ce10") or [0])[0]
    n = sql(f"SELECT COUNT(*) FROM tc95_bp WHERE ace100={ace}")
    ck("FB-003 引擎模板上传落批次(表头+2数据=3行)", up.get("succeed") and n == "3",
       f"rows={n} msg={str(up.get('msg'))[:40]}")
    sql(f"DELETE FROM tc95_bp WHERE ace100={ace}")
    ck("FB-003 清场", sql(f"SELECT COUNT(*) FROM tc95_bp WHERE ace100={ace}") == "0")
    ck("FB-003 salary.js 下载键在册",
       page_contains("rcpq-web/src/main/resources/static/js/pages/salary.js",
                     "tddgTemplate", "下载模板", "import/sys/tc95_bp/template"))
except Exception as e:
    ck("FB-003 全链", False, repr(e)[:120])

# ── 数据集持久性(2098 专段): 库行在册 + 旧 2099 段退役 + 界面腿命中 ──
ck("数据集 tc90@209876001/2 在册(审核态)",
   sql("SELECT COUNT(*) FROM tc90 WHERE atc900 IN (209876001,209876002) AND atb90r='3'") == "2")
ck("数据集 ac01@209876001/2 在册",
   sql("SELECT COUNT(*) FROM ac01 WHERE aac001 IN (209876001,209876002)") == "2")
ck("旧 2099 段夹具已退役",
   sql("SELECT COUNT(*) FROM tc90 WHERE atc900 IN (209976001,209976002)") == "0")
try:
    vis = json.loads(urllib.request.urlopen(
        BASE + "/interaction/" + urllib.parse.quote("REQ-tdbc_cont-tc90Store-Q")
        + "?aac003=" + urllib.parse.quote(N1), timeout=60).read())
    names = [str(r.get("aac003") or "") for r in (vis.get("rows") or vis.get("data") or [])]
    ck("数据集界面腿(审核台 tc90Store 查询)命中", names and names[0].startswith(N1), f"rows={names[:2]}")
except Exception as e:
    ck("数据集界面腿", False, repr(e)[:100])

print(f"\n===== bc87 e2e: PASS={N['pass']} FAIL={N['fail']} =====")
sys.exit(0 if N["fail"] == 0 else 1)
