#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""277 修复批#3 S 侧复拍探针(新系统 8080·e2e_import_sys.py 纯 HTTP 形制)

验收面(277 单 §三): 件① aq 路 tc30_bp_a 全链真点(修复后过门+落行逐值对照旧 proc 语义)
+件② tc9w3 全链 S 侧镜像(O 侧 R1 同输入·行为对照素材)+件③④ tb99/tc04/tc05/tc06
S 侧正挂镜像(与 O 侧 R2-R5 同形状同键·norm 对拍输入)。

键域与 O 侧 probe_ddcp277_old.py 完全同键(norm 同输入对拍):
  UNIT=20991457/TB95=20991458/AA03H=209915/TC_G=20991001/P_G=20992001/
  桶行 tb9b.atb9b0=20991761/身份证 22018320990902 10X/NG=277探针工族。
桶行造法两路:
  - tc9w_bp09 桶=PG 直插(O 侧同形状·本腿焦点=回盘 proc 链非上传通道·如实记)
  - tb99_bp/tc04_bp/tc05_bp/tc06_bp/tc30_bp_a 桶=引擎上传 Excel 真链路(get_template→填→
    multipart→ce10 批次键→/proc 校验→/proc 提交)
注意: 同步表写 2099 夹具行=W7 先例同形(同步 upsert 非全表替换=01:30 清场窗口安全+批尾清场)。
恒行: 删改前备份先行(显式 2099 键谓词); 断言按本 run 批次键圈定; audit delta 申报。
输出: work/ddcp277/side_277_realpoint.json + pg_after_277.json(norm 对拍)
"""
import datetime
import io
import json
import os
import subprocess
import urllib.parse
import urllib.request

import openpyxl

BASE = "http://localhost:8080"
W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp277"
BAK = "/home/ubuntu/github/rainbow-rcpq/work/ddcp277_auto"

UNIT, TB95, AA03H = 20991457, 20991458, 209915
TC_G, P_G = 20991001, 20992001
TB9B0 = 20991761
_WF = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2]
_CMF = "10X98765432"

def _idc17(body17):
    return body17 + _CMF[sum(int(c) * w for c, w in zip(body17, _WF)) % 11]

IDG = _idc17("22018320990902103")
NG, NGD, NGH = "277探针工", "277探针单元", "277探针户头"
NGI, NGP, SY01 = "277探针发票抬头", "277POL01", "277SY01"
YM2, D = "209912", "220100000000"

results = []

def check(label, cond, detail=""):
    print(("  PASS " if cond else "  FAIL ") + label + (f"  [{detail}]" if detail else ""), flush=True)
    results.append((label, bool(cond)))
    if not cond:
        json.dump({"results": results}, open(W + "/side_277_realpoint.json", "w"), ensure_ascii=False, indent=1)
        raise SystemExit(f"FAIL-FAST @ {label}")

def sql(q: str):
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-tAc", q],
                       capture_output=True, text=True,
                       env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    if r.returncode != 0:
        raise RuntimeError(f"SQL FAIL: {r.stderr[:200]} :: {q[:120]}")
    return (r.stdout or "").strip()

def pg_dump(table, where):
    cols = [c for c, _ in pg_cols(table)]
    q = (f"SELECT {', '.join(chr(34)+c+chr(34) for c in cols)} FROM {table} WHERE {where}")
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq",
                        "-t", "-A", "-F", "\t", "-c", q],
                       capture_output=True, text=True,
                       env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    lines = [ln for ln in (r.stdout or "").splitlines() if ln]
    assert lines, f"pg_dump 空: {table} {where[:60]} rc={r.returncode} err={r.stderr[:120]}"
    out_rows = []
    for ln in lines:
        vals = ln.split("\t")
        out_rows.append({c: v for c, v in zip(cols, vals)})
    return out_rows if len(out_rows) > 1 else out_rows[0]

def pg_backup_delete(table, where, tag):
    os.makedirs(BAK, exist_ok=True)
    f = f"{BAK}/{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}_{tag}_pg_{table}.tsv"
    r = subprocess.run(
        ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-c",
         f"\\copy (SELECT * FROM {table} WHERE {where}) TO '{f}' WITH (FORMAT text)"],
        capture_output=True, text=True,
        env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    if r.returncode != 0:
        raise RuntimeError(f"backup FAIL {table}: {r.stderr[:200]}")
    n = sql(f"SELECT count(*) FROM {table} WHERE {where}")
    sql(f"DELETE FROM {table} WHERE {where}")
    return int(n or 0)

_PGTY = {"numeric", "smallint", "integer", "bigint", "real", "double precision"}

def pg_cols(table):
    q = (f"SELECT column_name||'|'||data_type FROM information_schema.columns "
         f"WHERE table_name='{table}' ORDER BY ordinal_position")
    return [ln.split("|", 1) for ln in sql(q).splitlines() if ln]

def pg_copy(table, src_where, overrides):
    """insert_copy PG 同构: 全列 INSERT SELECT 抄生产源行+2099 键 override(卫规②)。"""
    ovl = {k.lower(): v for k, v in overrides.items()}
    cols = pg_cols(table)
    sel = []
    for c, t in cols:
        if c.lower() in ovl:
            v = ovl[c.lower()]
            if v is None:
                expr = "NULL"
            elif t in _PGTY:
                expr = str(v)
            else:
                expr = "'" + str(v).replace("'", "''") + "'"
            sel.append(expr + ' AS "' + c + '"')
        else:
            sel.append('"' + c + '"')
    collist = ", ".join('"' + c + '"' for c, _ in cols)
    sql(f"INSERT INTO {table} ({collist}) SELECT {', '.join(sel)} FROM {table} WHERE {src_where}")

def pg_seed(table, key_new, ovl):
    k = "id"
    src = sql(f"SELECT {k} FROM {table} WHERE {k} < 10000000 ORDER BY {k} DESC LIMIT 1")
    ovl = dict(ovl)
    ovl[k] = key_new
    pg_copy(table, f"{k}={src}", ovl)
    return k

def post_json(path, body):
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=120))

def proc(name, body):
    return post_json("/proc/" + urllib.parse.quote(name), body)

def multipart_upload(import_id, filename, data, params):
    boundary = "----probe277"
    parts = []
    parts.append((f"--{boundary}\r\nContent-Disposition: form-data; name=\"parameters\"\r\n\r\n"
                  + json.dumps(params) + "\r\n").encode())
    parts.append(f"--{boundary}\r\nContent-Disposition: form-data; name=\"file\"; "
                 f"filename=\"{filename}\"\r\nContent-Type: "
                 "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet\r\n\r\n".encode() + data + b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode())
    req = urllib.request.Request(BASE + "/import/sys/" + import_id, data=b"".join(parts),
                                 headers={"Content-Type": f"multipart/form-data; boundary={boundary}"})
    return json.load(urllib.request.urlopen(req, timeout=120))

def get_template(import_id):
    return urllib.request.urlopen(BASE + "/import/sys/" + import_id + "/template", timeout=60).read()

def tpl_head_row(ws, feature="姓名"):
    """自动探测列头行(前 6 行找含特征列头的行); tb99 发票模板无姓名列→feature 传「发票抬头名称」。"""
    for r in range(1, 7):
        vals = [str(ws.cell(row=r, column=c).value or "") for c in range(1, ws.max_column + 1)]
        if feature in vals:
            return r
    raise AssertionError(f"模板列头行未找到(前 6 行无「{feature}」)")

def fill_tpl(import_id, values, feature="姓名"):
    """下载模板→按列头中文定位填一行→xlsx 字节。"""
    tpl = get_template(import_id)
    wb = openpyxl.load_workbook(io.BytesIO(tpl))
    ws = wb["Sheet0"]
    hr = tpl_head_row(ws, feature)
    headers = {}
    for c in range(1, ws.max_column + 1):
        v = ws.cell(row=hr, column=c).value
        if v:
            # 列头可能重复两遍(tc04_bp 7 列×2 段=V9/V10 孪生·mapping data_form=前段)
            # →同名列头取首个(引擎按 data_form 读前段·填尾段=引擎读不到)
            headers.setdefault(str(v).strip(), c)
    missing = [k for k in values if k not in headers]
    if missing:
        raise AssertionError(f"{import_id} 模板缺列头: {missing}; 现有: {list(headers)}")
    for key, val in values.items():
        ws.cell(row=hr + 1, column=headers[key], value=val)
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue(), hr

os.makedirs(W, exist_ok=True)
AUDIT0 = int(sql("SELECT COALESCE(max(id),0) FROM wb_audit_log"))

# ══ S0 批始重入(备份先行)+夹具族(PG 与 O 侧同键同形状)+基线钉板 ══
re_t = [
    ("tc9w3", f"aac002='{IDG}'"),
    ("tc9w_bp09", f"id=20991751 OR aaa030={AA03H}"),
    ("tc30", f"aac002='{IDG}'"), ("tc30_bp", f"aac002='{IDG}'"),
    ("tc04", f"aac002='{IDG}'"), ("tc04_bp", f"id=20991711 OR ace100=20991701"),
    ("tc05", f"aac002='{IDG}'"), ("tc05_bp", f"id=20991721 OR ace100=20991702"),
    ("tc06", f"aac002='{IDG}'"), ("tc06_bp", f"id=20991731 OR ace100=20991703"),
    ("tb99", f"aaa030={AA03H}"), ("tb99_bp", f"id=20991741 OR ace100=20991704"),
    ("tb9b", f"atb9b0={TB9B0}"),
    ("tc90", f"atc900={TC_G}"),
    ("tb90", f"atb900={TB95}"), ("tb93", f"atb900={TB95}"),
    ("ab01", f"aab001={UNIT}"), ("aa03", f"aaa030={AA03H}"),
    ("ac01", f"aac001={P_G}"),
]
for t, wsql in re_t:
    try:
        n = pg_backup_delete(t, wsql, "s00re")
        if n:
            print(f"  s00re {t}: {n} rows", flush=True)
    except Exception as e:
        print(f"  s00re {t} SKIP: {str(e)[:80]}", flush=True)

check("S0 基线钉板(夹具域生产行零)", sql(
    f"SELECT (SELECT count(*) FROM tc9w3 WHERE aac002='{IDG}')||'/'||"
    f"(SELECT count(*) FROM tc90 WHERE atc900={TC_G})||'/'||"
    f"(SELECT count(*) FROM aa12 WHERE id='{D}')") == "0/0/1",
    sql(f"SELECT (SELECT count(*) FROM tc9w3 WHERE aac002='{IDG}')||'/'||"
        f"(SELECT count(*) FROM tc90 WHERE atc900={TC_G})||'/'||"
        f"(SELECT count(*) FROM aa12 WHERE id='{D}')"))

sql(f"INSERT INTO aa03 (aaa030, aaa031) VALUES ({AA03H}, '{NGH}')")
sql(f"INSERT INTO tb93 (atb900, atb930, aab001, atb931, atb90y) VALUES ({TB95}, {UNIT}, {UNIT}, '{NGD}', '1')")
pg_copy("tb90", "atb900=58332 AND aab001=151", {
    "atb900": TB95, "aab001": UNIT, "atb90r": "3", "aae100": "1", "aab004": NGD, "atb90y": "1"})
pg_copy("ab01", "aab001=2239", {"aab001": UNIT, "aab004": NGD, "aaa030": AA03H, "aaa031": NGH})
sql(f"INSERT INTO ac01 (aac001, aac002, aac003) VALUES ({P_G}, '{IDG}', '{NG}')")
sql(f"INSERT INTO tb9b (baz001, baz002, atb9b0, aaa030, aaa031, atb9b1, aae013) "
    f"VALUES ({UNIT}, {UNIT}, {TB9B0}, {AA03H}, '{NGH}', '{NGP}', '277探针保单')")
src90 = sql("SELECT atc900 FROM tc90 WHERE atb90r='3' AND atc905 IS NOT NULL AND aaa303 IS NOT NULL "
            "AND aab001<10000000 ORDER BY atc900 DESC LIMIT 1")
pg_copy("tc90", f"atc900={src90}", {
    "atb900": TB95, "atb930": UNIT, "atb931": NGD, "aab001": UNIT, "aab004": NGD,
    "atb90r": "3", "aae00p": "1", "atc90g": "1", "aae002": 202512,
    "atc90c": "2099-11-01",
    "atc90p": "0", "atc90pa": "0", "atc90w": "0", "atc90pb": None,
    "aaa401": "1", "aaa402": "1", "aaa407": "1", "aaa404": "1",
    "aaa202": None, "aaa602": None, "aaa502": None,
    "aaa902": None, "aaa603": 202601, "aaa903": 202501,
    "aaa005": SY01, "aae100": "1",
    "atc900": TC_G, "aac001": P_G, "aac003": NG, "aac002": IDG,
    "aaa100": D, "aaa110": D, "aaa120": D, "aaa130": D,
    "atc905": 3200, "aaa303": 5100, "aaa301": 3200, "aaa302": 3200, "aaa305": 3200,
    "aaa300": 3000})
check("S0 夹具族就绪(tc90_g atc90pb NULL+aaa005=277SY01+aaa130=D)", sql(
    f"SELECT count(*) FROM tc90 WHERE atc900={TC_G} AND atb90r='3' AND atc90pb IS NULL "
    f"AND aaa005='{SY01}' AND aaa130='{D}' AND aaa903=202501 AND aae100='1'") == "1")

# ══ S1 tc9w3 全链镜像(件②·O 侧 R1 同输入) ══
# 桶行 PG 直插(O 侧 R1b 同形状·如实记: 本腿焦点=回盘 proc 链, 桶造行非引擎上传通道)
pg_seed("tc9w_bp09", 20991751, {
    "aae002": YM2, "aaa90w": "1", "aaa030": AA03H, "aaa031": NGH, "aaa020": D,
    "aaa001": P_G, "aac002": IDG, "aac003": NG, "abp001": "2099-12",
    "ace10a": None, "atb930": UNIT, "atb931": NGD, "aab001": UNIT, "aab004": NGD,
    "atc900": TC_G})
j1 = proc("PKG_保险人员增减.PRC_省工伤人员增减",
          {"aaa030": str(AA03H), "aae002": YM2, "flag": "1", "aae011": "jiaq", "aaa110": D})
v1 = sql(f"SELECT count(*)||'/'||coalesce(max(atc9w8),'-') FROM tc9w3 WHERE aac002='{IDG}'")
check("S1a 生成 proc(INSERT tc9w3 atc9w8='1')", j1.get("appCode") == 1 and v1 == "1/1",
      f"appCode={j1.get('appCode')} tc9w3={v1}")
j2 = proc("PKG_保险人员增减.PRC_省工伤异动回盘校验",
          {"aae002": YM2, "aaa030": str(AA03H), "aaa020": D})
v2 = sql(f"SELECT atc9w8||'/'||(SELECT coalesce(ace10a,'-') FROM tc9w_bp09 WHERE id=20991751) "
         f"FROM tc9w3 WHERE aac002='{IDG}'")
v2b = sql(f"SELECT coalesce(ace10b,'-') FROM tc9w_bp09 WHERE id=20991751")
# 7 位形('2099-12')镜像: 旧端校验过(TO_DATE 宽松)桶'3'但提交炸 06502(O 侧 R1d);
#   新端 sbCheck yyyyMM 严格门(:120)校验即拒→桶'2'——同输入判别点不同=校验严化差异(如实记)
check("S1c 校验·7位形(新端拒'2'+拒因参保年月)", j2.get("appCode") == 1 and v2 == "4/2"
      and "参保年月" in v2b,
      f"appCode={j2.get('appCode')} row={v2} ace10b={v2b}")
# ══ S1e 六位形镜像腿(run4 新增·与 O 侧 R1e 同输入对拍): 裁决腿 ══
# 旧端 6 位形('209912')若提交成功(O R1e 裁决), 新端须同成功且写回逐列同构=一致定谳;
#   新端 yyyyMM 门(:120)天然吃 6 位形·sbCommit abp001.toLongOrNull()(:161)同形
pg_dump("tc9w_bp09", "id=20991751")  # 改前桶态留证(与 O 侧 R1e_pre 对称·TSV 备份族)
sql("UPDATE tc9w_bp09 SET abp001='209912', ace10a=NULL, ace10b=NULL WHERE id=20991751")
k2 = proc("PKG_保险人员增减.PRC_省工伤异动回盘校验",
          {"aae002": YM2, "aaa030": str(AA03H), "aaa020": D})
v4 = sql(f"SELECT atc9w8||'/'||(SELECT coalesce(ace10a,'-') FROM tc9w_bp09 WHERE id=20991751) "
         f"FROM tc9w3 WHERE aac002='{IDG}'")
k3 = proc("PKG_保险人员增减.PRC_省工伤异动回盘提交",
          {"aae002": YM2, "aaa030": str(AA03H), "aaa020": D, "aae011": "jiaq"})
v5 = sql(f"SELECT coalesce(atc90pb,'NULL')||'/'||coalesce(aaa903::text,'NULL')||'/'||"
         f"coalesce(aaa908::text,'NULL')||'/'||coalesce(aaa009::text,'NULL')||'/'||"
         f"(SELECT coalesce(ace10a,'-') FROM tc9w_bp09 WHERE id=20991751) "
         f"FROM tc90 WHERE atc900={TC_G}")
# 与 O 侧 R1e 态A 对拍: atc90pb='0'(夹具 aaa902 NULL→CASE '0' 支 body:7992-7996)
#   +AAA903=ABP001 透传('209912' NUMBER 列隐转 209912)+AAA908=PRM_AAE002('209912')
#   +AAA009=AAA001(20992001)+桶翻'1'(提交段 :8020 实文)——五件逐列同构=一致
check("S1e 六位形提交(与 O R1e 同输入对拍)", k2.get("appCode") == 1 and v4 == "4/3"
      and k3.get("appCode") == 1 and v5 == "0/209912/209912/20992001/1",
      f"chk={k2.get('appCode')} row4={v4} cmt={k3.get('appCode')} errMsg={str(k3.get('errMsg'))[:80]} "
      f"row5(atc90pb/aaa903/aaa908/aaa009/bucket)={v5}")
# S1d 已并入 S1e(7 位形=S1c 拒·6 位形=S1e 对拍)——原 S1d 双态步退役(run4 形制升格)

# ══ S2 aq 路 tc30_bp_a 全链真点(件①验收核心·修复后过门) ══
# 29 列映射(mapping 29 行实证): abp003/004 所得期间起止=件①补列——修复前恒拒「所得期间起不能为空」
AQ_VALS = {"工号": "277GH01", "姓名": NG, "证照类型": "1", "身份证号": IDG,
           "所得期间起": "2099-12-01", "所得期间止": "2099-12-31",
           "本期收入": 5000, "本期免税收入": 0,
           "基本养老保险费": 0, "基本医疗保险费": 0, "失业保险费": 0, "住房公积金": 0,
           "累计子女教育": 100, "累计住房贷款利息": 200, "累计住房租金": 300,
           "累计赡养老人": 400, "累计继续教育": 500,
           "累计3岁以下婴幼儿照护": 600, "累计个人养老金": 700,
           "减除费用": 5000, "已扣缴税额": 0}
data, hr = fill_tpl("tc30_bp_a", AQ_VALS)
check("S2a 模板 29 列含所得期间起止(件①修复面)", hr >= 1, f"head_row={hr}")
up = multipart_upload("tc30_bp_a", "tc30_bp_a夹具.xlsx", data,
                      {"aae002": YM2, "aae011": "jiaq"})
check("S2b 引擎上传 succeed", up.get("succeed") is True, str(up)[:120])
ACE_AQ = (up.get("ce10") or [0])[0]
vbp = sql(f"SELECT count(*)||'/'||coalesce(max(abp003),'-')||'/'||coalesce(max(abp004),'-') "
          f"FROM tc30_bp WHERE ace100={ACE_AQ}")
check("S2c 桶落行含 abp003/004(映射 29 列真点)", vbp == "1/2099-12-01/2099-12-31", vbp)
r = proc("PKG_税务接口.PRC_薪金所得回盘校验", {"ace100": str(ACE_AQ)})
check("S2d 校验过门 appCode=1(修复前恒拒「所得期间起不能为空」)", r.get("appCode") == 1,
      str(r)[:140])
va = sql(f"SELECT coalesce(ace10a,'-')||'/'||coalesce(aae002::text,'-')||'/'||coalesce(atc900::text,'-') "
         f"FROM tc30_bp WHERE ace100={ACE_AQ}")
check("S2e 校验后 ace10a='3'+aae002=所得期间起年月+atc900 回填", va.startswith("3/209912/20991001"), va)
r = proc("PKG_税务接口.PRC_薪金所得回盘提交", {"ace100": str(ACE_AQ)})
check("S2f 提交 appCode=1", r.get("appCode") == 1, str(r)[:140])
# tc30 落行逐值(旧 proc 语义: atc300 发号+atc301-305=abp00b-f+atc30h/i=abp00q/r+atc306=0
# +aae001=abp003 年月+八列人员单元面)
V30 = sql(f"""SELECT coalesce(round(atc301)::text,'-')||'/'||coalesce(round(atc302)::text,'-')||'/'
  ||coalesce(round(atc303)::text,'-')||'/'||coalesce(round(atc304)::text,'-')||'/'
  ||coalesce(round(atc305)::text,'-')||'/'||coalesce(round(atc306)::text,'-')||'/'
  ||coalesce(round(atc30h)::text,'-')||'/'||coalesce(round(atc30i)::text,'-')||'/'
  ||coalesce(aae001::text,'-')||'/'||coalesce(aac001::text,'-')
  FROM tc30 WHERE aac002='{IDG}'""")
EXP30 = "100/200/300/400/500/0/600/700/209912/20992001"
check("S2g tc30 落行逐值(301-305/306=0/30h/30i/aae001=209912/aac001=P_G)", V30 == EXP30, V30)
V30B = sql(f"""SELECT count(*)||'/'||coalesce(max(atc300)::text,'0')||'/'||coalesce(max(atb930::text),'-')
  FROM tc30 WHERE aac002='{IDG}'""")
check("S2h tc30 单行+atc300 发号+atb930 单元面",
      V30B.split("/")[0] == "1" and int(V30B.split("/")[1]) > 0 and V30B.split("/")[2] == str(UNIT), V30B)
vb2 = sql(f"SELECT ace10a FROM tc30_bp WHERE ace100={ACE_AQ}")
check("S2i 桶 ace10a='1' 已提交", vb2 == "1", vb2)

# ══ S3 tb99/tc04/tc05/tc06 引擎上传正挂镜像(件③④·O 侧 R2-R5 同形状) ══
# tb99(13 列·e2e §12 形制): 抬头/借到账/专普/四金额/单位/说明
tpl = openpyxl.load_workbook(io.BytesIO(get_template("tb99_bp")))
ws = tpl["Sheet0"]
# 列位=e2e §12 DATA12 同形: 列8=abp004=100(→atb994_1·O 侧 R2 桶 abp004=100 同输入)
DATA99 = [NGI, "1", "1", None, None, None, None, 100, None, None, None, NGD, "277探针发票导入"]
hr99 = tpl_head_row(ws, "发票抬头名称")  # tb99 发票模板列头 row 2(实读)·无姓名列
for _j, _v in enumerate(DATA99, start=1):
    ws.cell(row=hr99 + 1, column=_j, value=_v)
buf = io.BytesIO(); tpl.save(buf)
up = multipart_upload("tb99_bp", "277发票夹具.xlsx", buf.getvalue(),
                      {"aaa030": str(AA03H), "aaa031": NGH, "aae011": "jiaq"})
check("S3a tb99_bp 上传 succeed", up.get("succeed") is True, str(up)[:120])
ACE99 = (up.get("ce10") or [0])[0]
r = proc("PKG_派遣批量导入.PRC_发票导入校验", {"ace100": str(ACE99)})
r2 = proc("PKG_派遣批量导入.PRC_发票导入提交", {"ace100": str(ACE99), "aae011": "jiaq"})
v99 = sql(f"SELECT count(*)||'/'||coalesce(max(atb99y),'-')||'/'||coalesce(max(aaa030::text),'-') "
          f"FROM tb99 WHERE aaa030={AA03H}")
check("S3a tb99 校验/提交+落行(抬头+aaa030)", r.get("appCode") == 1 and r2.get("appCode") == 1
      and v99 == f"1/{NGI}/{AA03H}", f"chk={r.get('appCode')} cmt={r2.get('appCode')} row={v99}")

# tc04 生育: mapping 7 列实读(序号 xh/医保个人编号 aaa005/姓名/费款所属期 aae002/待遇类别
# aae013/日期 atc041/生育补助金 atc042)——费款所属期填 '209912'(O 侧桶 aae002 同值·norm 同输入)
data4, _ = fill_tpl("tc04_bp", {"序号": 1, "医保个人编号": SY01, "姓名": NG,
                                "费款所属期": "209912", "待遇类别": "1",
                                "日期": "2099-01-15", "生育补助金": 5000})
up = multipart_upload("tc04_bp", "277生育夹具.xlsx", data4,
                      {"aae011": "jiaq"})  # aae002=模板列「费款所属期」已填 209912——params 再传=INSERT 双列撞(engine column specified more than once 课)
check("S3b tc04_bp 上传 succeed", up.get("succeed") is True, str(up)[:160])
ACE04 = (up.get("ce10") or [0])[0]
v4 = sql(f"SELECT count(*)||'/'||coalesce(max(aaa005),'-')||'/'||coalesce(max(atc042::text),'-') "
         f"FROM tc04_bp WHERE ace100={ACE04}")
check("S3b tc04_bp 桶落行(aaa005=277SY01+atc042=5000)", v4 == f"1/{SY01}/5000", v4)
r = proc("PKG_派遣批量导入.PRC_生育补贴校验", {"ace100": str(ACE04)})
r2 = proc("PKG_派遣批量导入.PRC_生育补贴提交", {"ace100": str(ACE04), "aae011": "jiaq"})
v4b = sql(f"SELECT count(*)||'/'||coalesce(max(atc900::text),'-')||'/'||coalesce(max(round(atc042))::text,'-') "
          f"FROM tc04 WHERE aac002='{IDG}'")
check("S3b tc04 校验/提交+落行(atc900=TC_G 匹配+atc042=5000)",
      r.get("appCode") == 1 and r2.get("appCode") == 1 and v4b == f"1/{TC_G}/5000",
      f"chk={r.get('appCode')}/{str(r.get('errMsg'))[:80]} cmt={r2.get('appCode')} row={v4b}")

# tc05 意外险: mapping 9 列实读(结算单元名称 atb931/保险合同号码 atb9b1/姓名/公民身份号码
# aac002/意外险开始日期 atc051/意外险结束日期 atc052/意外险额度 atc053/费用承担方式
# atc054/费用结算年月 aae002)
data5, _ = fill_tpl("tc05_bp", {"结算单元名称": NGD, "保险合同号码": NGP, "姓名": NG,
                                "公民身份号码": IDG, "意外险开始日期": "2099-01-01",
                                "意外险结束日期": "2099-12-31", "意外险额度": 500000,
                                "费用承担方式": "1", "费用结算年月": "209912"})
up = multipart_upload("tc05_bp", "277意外夹具.xlsx", data5,
                      {"aae011": "jiaq"})  # aae002=模板列「费用结算年月」已填(mapping df8=aae002)——params 再传=双列撞同 S3b 课
check("S3c tc05_bp 上传 succeed", up.get("succeed") is True, str(up)[:160])
ACE05 = (up.get("ce10") or [0])[0]
r = proc("PKG_派遣批量导入.PRC_意外险导入校验", {"ace100": str(ACE05), "aae011": "jiaq"})
r2 = proc("PKG_派遣批量导入.PRC_意外险导入提交", {"ace100": str(ACE05), "aae011": "jiaq"})
v5 = sql(f"SELECT count(*)||'/'||coalesce(max(atb9b0::text),'-')||'/'||coalesce(max(atc054),'-') "
         f"FROM tc05 WHERE aac002='{IDG}'")
check("S3c tc05 校验/提交+落行(atb9b0=保单透传+atc054='1')",
      r.get("appCode") == 1 and r2.get("appCode") == 1 and v5 == f"1/{TB9B0}/1",
      f"chk={r.get('appCode')}/{str(r.get('errMsg'))[:80]} cmt={r2.get('appCode')} row={v5}")

# tc06 特殊情况: mapping 22 列(姓名 df0/身份证 df1/异动原因 df2→atc061/养老异动情况
# df3→atc062…)——模板无 aae002/aac001 映射列(特殊校验 aae002=页面参非模板列)→上传后 PG 补
# aae002/aac001 对齐 O 侧同输入(夹具手段·如实记: 引擎链桶真行+二键补齐)
data6, _ = fill_tpl("tc06_bp", {"姓名": NG, "身份证号码": IDG, "异动原因": "01",
                                "养老异动情况": "2"})
up = multipart_upload("tc06_bp", "277特殊夹具.xlsx", data6, {"aae002": YM2, "aae011": "jiaq"})
check("S3d tc06_bp 上传 succeed", up.get("succeed") is True, str(up)[:160])
ACE06 = (up.get("ce10") or [0])[0]
sql(f"UPDATE tc06_bp SET aae002='209912', aac001={P_G} WHERE ace100={ACE06}")
v6a = sql(f"SELECT coalesce(ace10a,'NULL') FROM tc06_bp WHERE ace100={ACE06}")
check("S3d tc06_bp 上传原态 ace10a=NULL(校验游标只拾 NULL)+aae002/aac001 补齐对齐 O 侧",
      v6a == "NULL", v6a)
r = proc("PKG_派遣批量导入.PRC_特殊情况导入校验", {"ace100": str(ACE06), "aae002": YM2})
r2 = proc("PKG_派遣批量导入.PRC_特殊情况导入提交", {"ace100": str(ACE06), "aae011": "jiaq"})
v6 = sql(f"SELECT count(*)||'/'||coalesce(max(atc061),'-')||'/'||coalesce(max(atc062),'-')||'/'"
         f"||coalesce(max(aae002::text),'-') FROM tc06 WHERE aac002='{IDG}'")
check("S3d tc06 校验/提交+落行(atc061='01'+atc062='2')",
      r.get("appCode") == 1 and r2.get("appCode") == 1 and v6 == f"1/01/2/{YM2}",
      f"chk={r.get('appCode')}/{str(r.get('errMsg'))[:80]} cmt={r2.get('appCode')} row={v6}")

# ══ S4 终态 dump(pg_after_277.json·norm 对拍输入)+清场零残留+audit 申报 ══

AFTER = {}
AFTER["tc9w3"] = pg_dump("tc9w3", f"aac002='{IDG}'")
AFTER["tc9w_bp09"] = pg_dump("tc9w_bp09", "id=20991751")
AFTER["tc30"] = pg_dump("tc30", f"aac002='{IDG}'")
AFTER["tc30_bp"] = pg_dump("tc30_bp", f"ace100={ACE_AQ}")
AFTER["tc04"] = pg_dump("tc04", f"aac002='{IDG}'")
AFTER["tc05"] = pg_dump("tc05", f"aac002='{IDG}'")
AFTER["tc06"] = pg_dump("tc06", f"aac002='{IDG}'")
AFTER["tb99"] = pg_dump("tb99", f"aaa030={AA03H}")
AFTER["tc90_g"] = pg_dump("tc90", f"atc900={TC_G}")
AFTER["tb9b"] = pg_dump("tb9b", f"atb9b0={TB9B0}")
json.dump(AFTER, open(W + "/pg_after_277.json", "w"), ensure_ascii=False, indent=1)
check("S4 终态 10 面 dump 落盘", True, "/".join(sorted(AFTER.keys())))

fin = []
for t, wsql in re_t + [("tc30_bp", f"aac002='{IDG}'")]:
    try:
        n = pg_backup_delete(t, wsql, "fin")
        fin.append({"t": t, "del": n})
    except Exception as e:
        fin.append({"t": t, "err": str(e)[:60]})
resid = [x["t"] for x in fin if x.get("del", 0) and x["t"] != "tc30_bp"]
# fin 清后复验零残留
r2v = sql(f"SELECT (SELECT count(*) FROM tc9w3 WHERE aac002='{IDG}')||'/'||"
          f"(SELECT count(*) FROM tc04 WHERE aac002='{IDG}')||'/'||"
          f"(SELECT count(*) FROM tc05 WHERE aac002='{IDG}')||'/'||"
          f"(SELECT count(*) FROM tc06 WHERE aac002='{IDG}')||'/'||"
          f"(SELECT count(*) FROM tb99 WHERE aaa030={AA03H})||'/'||"
          f"(SELECT count(*) FROM tc30 WHERE aac002='{IDG}')||'/'||"
          f"(SELECT count(*) FROM tc90 WHERE atc900={TC_G})")
check("S5 清场零残留+audit delta 申报",
      r2v == "0/0/0/0/0/0/0",
      {"rescan": r2v, "fin": fin,
       "audit_delta": int(sql(f"SELECT count(*) FROM wb_audit_log WHERE id>{AUDIT0}"))})

npass = sum(1 for _, ok in results if ok)
print(f"VERDICT {'PASS' if npass == len(results) else 'HAS-FAIL'} "
      f"steps={len(results)} fail={len(results) - npass} audit_delta={sql(f'SELECT count(*) FROM wb_audit_log WHERE id>{AUDIT0}')}",
      flush=True)
json.dump({"results": results, "verdict": "PASS" if npass == len(results) else "HAS-FAIL"},
          open(W + "/side_277_realpoint.json", "w"), ensure_ascii=False, indent=1)
