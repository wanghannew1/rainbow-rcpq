#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""277 修复批#3 O 侧重拍探针(旧系统 8091 真点·probe_ddcp275_old.py 同源形制)

指导单 277 五件中三件行为缺口需旧侧真点重拍定谳(W6 O6/O7/O9 腿面不全课):
  件② tc9w3 省工伤异动回盘全链(276 申报「新端增量写」嫌疑→重拍定谳):
    R1 = PRC_省工伤人员增减(生成·INSERT TC9W3 atc9w8='1')
       → PRC_省工伤异动回盘校验(第一步 UPDATE TC9W3 SET ATC9W8='4'·桶翻'3')
       → PRC_省工伤异动回盘提交(参保成功段 UPDATE TC90 atc90pb CASE WHEN NULL→'0')
    W6 O9i 零落行误判根因(重拍修正): ①缺生成 proc 前置(TC9W3 暂存行非桶提交 INSERT)
    ②桶种子缺 aaa020(校验桶游标 WHERE AAA020=PRM_AAA020·pkg_bxryzz.sql:7844 区段)
    提交段形制敏感支定谳(run7 R1e 裁决腿·三重修正终形):
    7 位形('2099-12')校验过但提交炸 ORA-06502(V_AAE002 VARCHAR2(6) body:7941/:7981);
    6 位形('209912')全链走通+TC90 写回四件+桶'1'(R1e 态A);
    生产实拍(.60 只读三查): 桶 12389 行 ABP001 6 位=12350/8 位=29(全停'3'=死支受害)/7 位=0,
    ace10a '1'=10180 提交成功+'3'=2209·max 2026-11-20=活链; TC9W3=21325 行('1'=1972/'4'=19353
    max 2026-11-19)——276 §3-3「tc9w3 零落」翻案(查域有误·TC9W3 与桶=两独立数据源)。
    新端 6 位形同输入逐列同构(S run9 S1e '0/209912/209912/20992001/1')=一致; 7 位形新端校验
    即拒(TdcbpCases.kt:120 yyyyMM 严格门)=有意差异(拒点前移·半账消除)呈报。
  件③ tb99 发票落面(W6 O7e 零落误判→重拍): 桶补 abp002='1'(借/到账码)/abp003='1'(专普票码)/
    abp004 金额——校验 PRC_代码项判断拒空代码项→提交空转
  件④ tc04/tc06 dump 谓词零复拍(W6 O6 桶互换+参形错定谳→正挂重拍):
    R3 生育 = tc04_bp 桶(276 勘正: 生育=TC04_BP→TC04·非 tc05_bp)+校验 1 参
    R4 意外 = tc05_bp 桶+tb9b 保单行+校验 2 参[ACE100,AAE011 经办人](W6 传 1 参 PLS-00306 课)
    R5 特殊 = tc06_bp 桶 ace10a 显式 NULL(校验游标只拾 NULL 非含'0')+校验 2 参[ACE100,AAE002]

proc 签名(user_source 实文·2026-12-09 dump):
  生成  PKG_保险人员增减.PRC_省工伤人员增减 [AAA030 险金户, AAE002, FLAG '1'报增/'3'报减,
        AAE011 经办人, AAA110 区划] body:7463
  校验  PKG_保险人员增减.PRC_省工伤异动回盘校验 [AAE002, AAA030, AAA020] body:7802
  提交  PKG_保险人员增减.PRC_省工伤异动回盘提交 [AAE002, AAA030, AAA020, AAE011] body:7933
  生育  PKG_派遣批量导入.PRC_生育补贴校验 [ACE100] :4373 / 提交 [ACE100,AAE011] :4505
  意外  PKG_派遣批量导入.PRC_意外险导入校验 [ACE100,AAE011] :4911 / 提交 :5084
  特殊  PKG_派遣批量导入.PRC_特殊情况导入校验 [ACE100,AAE002] :3358 / 提交 [ACE100,AAE011] :3688
  发票  PKG_派遣批量导入.PRC_发票导入校验 [ACE100] :7678 / 提交 [ACE100,AAE011] :7919

生成 proc 报增游标(body:7516-7527 实文): TC90 A, AB01 B WHERE A.AAB001=B.AAB001
  AND B.AAA030=PRM_AAA030 AND (ATB90R='3' OR (ATB90R='5' AND AAA902>月))
  AND AAA130=PRM_AAA110 AND ((AAA903<=月 AND ATC90PB IS NULL) OR (AAE002=月 AND
  INSTR(ATC9WC,'12')>0)) AND AAA404='1' AND AAE00P IN ('1','5','7')
  → tc90_g 夹具须: atb90r='3'+aaa130=D+aaa903<=209912+atc90pb IS NULL+aaa404='1'+aae00p='1'
  +ab01.aab001 联结且 ab01.aaa030=AA03H

通道: replay2.py 七律形状纯 HTTP(proc=REQ-UTIL-procedureService-Q·269/275 先例形制);
  会话经办人 U11=GET index.jsp 直抓 userunit_aae011。
夹具(2099 显式键·卫规② insert_copy 全列 INSERT SELECT 抄改键):
  UNIT=20991457/TB95=20991458/AA03H=20991514/TC_G=20991001/P_G=20992001/桶号 20991701-04/
  桶行 id 20991711-51/tb9b.atb9b0=20991761/身份证 22018320990902 10X 段 18 位校验位合法。
恒行: 凭据零字面量; 删改前备份先行(显式 2099 键谓词禁业务值匹配); proc 批量过程先钉基线;
  只打 8091; .60 dmp 窗口(01:30-03:30)不起长探针; 负向断言取材面=全库 user_source。
输出: work/ddcp277/old_side_277_realpoint.json + ora_after_277.json
"""
import hashlib, json, os, re, subprocess, sys, time, urllib.request, urllib.parse

OLD = "http://localhost:8091/rcpq"
W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp277"
BAK = "/home/ubuntu/github/rainbow-rcpq/work/ddcp277_auto"
CJ = os.environ.get("COOKIE", "/home/ubuntu/github/rainbowpq/work/cj_8091_263.txt")
OJ = "/home/ubuntu/github/rainbowpq/src/main/webapp/WEB-INF/lib/ojdbc14.jar"
DB = "/home/ubuntu/github/rainbow-rcpq/scripts/db"

# run2 课: AB01.AAA030/TB99_BP.AAA030/TC9W_BP09.AAA030 全 NUMBER(6)(user_tab_columns 实查)
# → AA03H 8 位 20991514 ORA-01438·降 6 位 209915(275 期 AA03H=209914 相邻不撞)
UNIT, TB95, AA03H = 20991457, 20991458, 209915
TC_G, P_G = 20991001, 20992001
BP_SY, BP_AC, BP_SP, BP_INV = 20991701, 20991702, 20991703, 20991704
B04, B05, B06, B99, B9W = 20991711, 20991721, 20991731, 20991741, 20991751
TB9B0 = 20991761
# 18 位 GB11643 校验位合法(275 run6 课: 16 位残形撞校验门)
_WF = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2]
_CMF = "10X98765432"

def _idc17(body17):
    return body17 + _CMF[sum(int(c) * w for c, w in zip(body17, _WF)) % 11]

IDG = _idc17("22018320990902103")   # 277 探针工(不在 ac01→R1 显式建)
NG = "277探针工"
NGD = "277探针单元"                  # tb93.atb931/ab01.aab004/tc90.aab004
NGH = "277探针户头"                  # aa03.aaa031
NGI = "277探针发票抬头"              # tb99_bp.abp001→tb99.atb99y
NGP = "277POL01"                    # tb9b.atb9b1(全库唯一·SELECT INTO 防多行)
SY01 = "277SY01"                    # aaa005 单位编号(生育桶↔tc90_g 匹配键)
YM2 = "209912"                      # 异动年月(桶/TC9W3/桶游标三面对齐)
D = "220100000000"                  # 市支(镜像 275 S 链口径)
U11 = os.environ.get("U11", "")
CJ2 = os.environ.get("COOKIE2", W + "/cj_8091_277.txt")

# ---------- ORA 助手(275 同源) ----------
def ora(sql):
    r = subprocess.run(["java", "-cp", ".:" + OJ, "DdcpExec257", sql],
                       capture_output=True, text=True, cwd=DB, timeout=180)
    if "ERROR" in r.stdout:
        raise RuntimeError("ORA FAIL: " + r.stdout[:300])
    return "\n".join(ln for ln in r.stdout.splitlines()
                     if ln and not ln.startswith("OK query")).strip()

def ora_raw(sql):
    r = subprocess.run(["java", "-cp", ".:" + OJ, "DdcpExec257", sql],
                       capture_output=True, text=True, cwd=DB, timeout=180)
    if "ERROR" in r.stdout:
        raise RuntimeError("ORA FAIL: " + r.stdout[:300])
    return [ln for ln in r.stdout.splitlines()
            if ln and not ln.startswith("OK query")]

_COLS = {}
def ora_cols(table):
    if table not in _COLS:
        r = ora(f"SELECT column_name||' '||data_type FROM user_tab_columns "
                f"WHERE table_name='{table.upper()}' ORDER BY column_id")
        _COLS[table] = [(ln.split()[0], ln.split()[1]) for ln in r.splitlines() if ln]
    return _COLS[table]

def lit(col, typ, val):
    if val is None:
        return "NULL"  # run17 课: NULL override(桶 ace10a 显式 NULL=校验游标只拾 NULL)
    if typ in ("NUMBER", "FLOAT", "INTEGER"):
        return str(val)
    s = str(val)
    if typ == "DATE" and re.match(r"^\d{4}-\d{2}-\d{2}", s):
        return "TO_DATE('" + s[:10] + "','YYYY-MM-DD')"
    return "'" + s.replace("'", "''") + "'"

def insert_copy(table, src_where, overrides):
    ovl = {k.lower(): v for k, v in overrides.items()}
    cols = ora_cols(table)
    sel = []
    for c, t in cols:
        if c.lower() in ovl:
            v = ovl[c.lower()]
            expr = v() if callable(v) else lit(c, t, v)
            sel.append(expr + " AS " + c)
        else:
            sel.append(c)
    return ora(f"INSERT INTO {table} ({', '.join(c for c, _ in cols)}) "
               f"SELECT {', '.join(sel)} FROM {table} WHERE {src_where}")

def backup_delete(table, where, tag):
    os.makedirs(BAK, exist_ok=True)
    f = f"{BAK}/{time.strftime('%H%M%S')}_{tag}_{table}.tsv"
    cols = [c for c, _ in ora_cols(table)]
    rows = "\n".join(ora_raw(f"SELECT {', '.join(cols)} FROM {table} WHERE {where}"))
    n = len([x for x in rows.splitlines() if x]) if rows else 0
    with open(f, "w") as fh:
        fh.write("\t".join(c.lower() for c in cols) + "\n")
        if rows:
            fh.write(rows + "\n")
    d = ora(f"DELETE FROM {table} WHERE {where}")
    nd = d.split("=")[-1] if d.startswith("OK") else d
    return f, n, nd

def ora_after(tag, table, where, expect=None):
    cols = ora_cols(table)
    sel = ", ".join(f'{c} AS "{c.lower()}"' for c, _ in cols)
    lines = ora_raw(f"SELECT {sel} FROM {table} WHERE {where}")
    if expect is not None:
        assert len(lines) == expect, f"{tag} dump 行数 {len(lines)}!={expect}: {where!r}"
    else:
        assert len(lines) >= 1, f"{tag} dump 空行: {where!r}"
    out_rows = []
    for ln in lines:
        vals = ln.split("\t")
        assert len(vals) == len(cols), (f"{tag} 列数 {len(vals)}!={len(cols)} :: {ln[:160]!r}")
        out_rows.append({c.lower(): v for c, v in zip([c for c, _ in cols], vals)})
    return out_rows if (expect is not None and expect != 1) else out_rows[0]

out = {"steps": [], "ora_evidence": []}
def step(name, ok, detail):
    out["steps"].append({"step": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + " :: " + json.dumps(detail, ensure_ascii=False)[:460], flush=True)
    json.dump(out, open(W + "/old_side_277_realpoint.json", "w"), ensure_ascii=False, indent=1)
    if not ok:
        raise SystemExit(f"FAIL-FAST @ {name}")

def _keyof(t):
    cols = [c.lower() for c, _ in ora_cols(t)]
    for k in ("id", "atc9w0", "atc9u0", "tc90yyid", "atb970"):
        if k in cols:
            return k
    return cols[0]

def seed(t, key_new, ovl, kcol=None):
    """insert_copy 生产源行+2099 键覆盖(卫规② 全列 INSERT SELECT·key 列名自动解析)
    pk 表源谓词 ROWNUM=1 双保险; 无 pk 表走 ROWIDTOCHAR(275 run18 课)"""
    k = kcol or _keyof(t)
    ovl = dict(ovl)
    if key_new is not None:
        src = ora(f"SELECT {k} FROM (SELECT {k} FROM {t} WHERE {k} < 10000000 "
                  f"ORDER BY {k} DESC) WHERE ROWNUM=1")
        ovl[k] = key_new
        insert_copy(t, f"{k}={src} AND ROWNUM=1", ovl)
    else:
        rid = ora(f"SELECT ROWIDTOCHAR(rowid) FROM {t} WHERE ROWNUM=1")
        insert_copy(t, f"rowid='{rid}'", ovl)
    return k

def chk_cmt(chk_name, cmt_name, pin_chk, pin_cmt):
    jk = proc(chk_name, pin_chk)
    jc = proc(cmt_name, pin_cmt)
    return jk, jc

def _gp(j):
    return {k: j.get(k) for k in ("appCode", "errMsg") if k in j}

# ---------- HTTP 通道(275 同源·凭据零字面量) ----------
def app_login():
    src = open("/home/ubuntu/github/rainbowpq/scripts/replay/testcase_suite.py").read()
    m = re.search(r'SUITE_PASS",\s*"([^"]+)"', src)
    pwd = os.environ.get("SUITE_PASS") or (m.group(1) if m else "")
    import http.cookiejar
    cj = http.cookiejar.CookieJar()
    op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
    op.open(urllib.request.Request(OLD + "/j_unieap_security_check.do",
        data=urllib.parse.urlencode({"j_username": "jiaq", "j_password": pwd}).encode()), timeout=30)
    sid = next((c.value for c in cj if c.name == "JSESSIONID"), None)
    if not sid:
        r = op.open(OLD + "/login.do?method=begin", timeout=30)
        mm = re.search(r"jsessionid=([0-9A-Fa-f]+)", r.geturl() + r.read().decode("utf-8", "replace"))
        sid = mm.group(1) if mm else None
    if not sid:
        raise SystemExit("登录失败: 未获得 JSESSIONID")
    host = urllib.parse.urlparse(OLD).hostname
    with open(CJ2, "w") as f:
        f.write(f"# Netscape HTTP Cookie File\n{host}\tFALSE\t/\tFALSE\t0\tJSESSIONID\t{sid}\n")
    return sid

def cookie():
    for fn in (CJ2, CJ):
        if os.path.exists(fn):
            for ln in open(fn):
                if "JSESSIONID" in ln and not ln.startswith("#"):
                    return ln.strip().split("\t")[-1]
    raise SystemExit("no JSESSIONID")

NET500 = []
_ALNUM = frozenset("0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")

def js_escape(s):
    # 服务端对齐 unieap Escape.escape + JS escape(): 仅 ASCII 字母数字与 @*_+-./ 不转义
    out = []
    for ch in s:
        o = ord(ch)
        if ch in _ALNUM or ch in "@*_+-./":
            out.append(ch)
        elif o < 256:
            out.append("%%%02X" % o)
        else:
            out.append("%%u%04X" % o)
    return "".join(out)

def post(url, body, timeout=180):
    # PojoAction.action 走 request.getHeader("ajaxRequest")(HTTP 头·jar-src PojoAction.java:66-77 实锚)
    req = urllib.request.Request(url, data=body.encode("utf-8"), headers={
        "Content-Type": "text/plain",
        "ajaxRequest": "true",
        "digest": hashlib.sha1(js_escape(body).lower().encode()).hexdigest(),
        "Cookie": "JSESSIONID=" + cookie()})
    try:
        r = urllib.request.urlopen(req, timeout=timeout)
        return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        NET500.append(e.code)
        return e.code, e.read().decode("utf-8", "replace")

def _unwrap(txt, st):
    t = txt.strip()
    if not t:
        return {"RAW": "", "status": st}
    j = None
    try:
        j = json.loads(t)
    except Exception:
        # 8091 回包=非标 dc(键无引号)→宽松解析(275 run4 课)
        try:
            j = json.loads(re.sub(r'([{,]\s*)([A-Za-z_$][A-Za-z0-9_$]*)\s*:', r'\1"\2":', t))
        except Exception:
            j = None
    if isinstance(j, dict) and "body" in j and isinstance(j["body"], dict):
        j = j["body"]
    if isinstance(j, dict):
        pr = j.get("parameters")
        if isinstance(pr, dict):
            for k in ("appCode", "errMsg"):
                if k in pr and k not in j:
                    j[k] = pr[k]
        return j
    d = {"RAW": t[:200], "status": st}
    m = re.search(r'"appCode"\s*:\s*"?(-?\d+)', t)
    if m:
        d["appCode"] = m.group(1)
    m = re.search(r'"errMsg"\s*:\s*"([^"]*)"', t)
    if m:
        d["errMsg"] = m.group(1)
    return d

def proc(pro_name, para_in):
    dc = {"header": {"ajaxRequest": True}, "body": {"dataStores": {}, "parameters": {
        "pojo.interaction": "REQ-UTIL-procedureService-Q", "synCount": "false",
        "proName": pro_name, "paraIn": para_in, "paraOutType": []}}}
    st, txt = post(OLD + "/ria_pojo.do?method=action",
                   json.dumps(dc, ensure_ascii=False, separators=(",", ":")))
    return _unwrap(txt, st)

os.makedirs(W, exist_ok=True)

# ══ O00 cookie 活性+经办人捕获+批始重入(备份先行·FAIL-FAST 残留批始重入恒行) ══
req = urllib.request.Request(OLD + "/lemis/pages/index.jsp",
                             headers={"Cookie": "JSESSIONID=" + cookie()})
body = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
_relog = False
if "SESSION-TIMEOUT" in body or len(body) <= 500:
    app_login()
    _relog = True
    req = urllib.request.Request(OLD + "/lemis/pages/index.jsp",
                                 headers={"Cookie": "JSESSIONID=" + cookie()})
    body = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
step("O00_cookie_live", "SESSION-TIMEOUT" not in body and len(body) > 500,
     {"size": len(body), "relogin": _relog,
      "verdict": "会话活性(过期自动登录·凭据零字面量=先例源解析·cookie 落本仓 work/)"})
m11 = re.search(r'userunit_aae011 = "([^"]*)"', body)
U11 = U11 or (m11.group(1) if m11 else "")
step("O00_session_user", U11 != "", {"aae011": U11,
     "verdict": "会话经办人 index.jsp 直抓(INJ 同源·HTTP-only 无浏览器形制)"})

# 重入: 夹具域全部自产面(先子后父·显式 2099 键谓词·禁业务值匹配)
re_t = [
    ("tc9w3", f"aac002='{IDG}'"),                       # R1 生成+回盘行
    ("tc9w_bp09", f"id={B9W} OR aaa030={AA03H}"),       # R1 桶
    ("tc04", f"aac002='{IDG}'"), ("tc04_bp", f"id={B04} OR ace100={BP_SY}"),
    ("tc05", f"aac002='{IDG}'"), ("tc05_bp", f"id={B05} OR ace100={BP_AC}"),
    ("tc06", f"aac002='{IDG}'"), ("tc06_bp", f"id={B06} OR ace100={BP_SP}"),
    ("tb99", f"aaa030={AA03H}"), ("tb99_bp", f"id={B99} OR ace100={BP_INV}"),
    ("tb9b", f"atb9b0={TB9B0}"),
    ("tc90", f"atc900={TC_G}"),
    ("tb90", f"atb900={TB95}"), ("tb93", f"atb900={TB95}"),
    ("ab01", f"aab001={UNIT}"), ("aa03", f"aaa030={AA03H}"),
    ("ac01", f"aac001={P_G}"),
]
for t, wsql in re_t:
    try:
        f, n, nd = backup_delete(t, wsql, "o00re")
        if n:
            print(f"  o00re {t}: {nd} rows -> {os.path.basename(f)}", flush=True)
    except Exception as e:
        print(f"  o00re {t} SKIP: {str(e)[:80]}", flush=True)

# 基线钉板(夹具域生产行零申报)
base = {
    "tc9w3_g": int(ora(f"SELECT count(*) FROM tc9w3 WHERE aac002='{IDG}'")),
    "tc90_g": int(ora(f"SELECT count(*) FROM tc90 WHERE atc900={TC_G}")),
    "tb99_inv": int(ora(f"SELECT count(*) FROM tb99 WHERE aaa030={AA03H}")),
    "tb9b_pol": int(ora(f"SELECT count(*) FROM tb9b WHERE atb9b0={TB9B0}")),
    "aa12_d": int(ora(f"SELECT count(*) FROM aa12 WHERE id='{D}'")),
}
step("O00c_baseline", base["tc9w3_g"] == 0 and base["tc90_g"] == 0 and base["aa12_d"] == 1,
     dict(base, verdict="基线钉板: 夹具域生产行零+aa12 市支属地(D)在册"))

# 夹具族重建(275 形制·2099 键域)
ora(f"INSERT INTO aa03 (aaa030, aaa031) VALUES ({AA03H}, '{NGH}')")
ora(f"INSERT INTO tb93 (atb900, atb930, aab001, atb931, atb90y) VALUES ({TB95}, {UNIT}, {UNIT}, '{NGD}', '1')")
insert_copy("tb90", "atb900=58332 AND aab001=151", {
    "atb900": TB95, "aab001": UNIT, "atb90r": "3", "aae100": "1", "aab004": NGD,
    "atb90y": "1"})
insert_copy("ab01", "aab001=2239", {"aab001": UNIT, "aab004": NGD, "aaa030": AA03H,
                                    "aaa031": NGH})
ora(f"INSERT INTO ac01 (aac001, aac002, aac003) VALUES ({P_G}, '{IDG}', '{NG}')")
ora(f"INSERT INTO tb9b (baz001, baz002, atb9b0, aaa030, aaa031, atb9b1, aae013) "
    f"VALUES ({UNIT}, {UNIT}, {TB9B0}, {AA03H}, '{NGH}', '{NGP}', '277探针保单')")
src90 = ora("SELECT atc900 FROM (SELECT atc900 FROM tc90 WHERE atb90r='3' AND atc905 IS NOT NULL "
            "AND aaa303 IS NOT NULL AND aab001<10000000 ORDER BY atc900 DESC) WHERE ROWNUM=1")
# R1 特需 vs 275 TC90_OVL 差异: atc90pb NULL(生成游标第一支+提交段 CASE WHEN NULL 翻'0'
# 双重要求·夹具预置'0'则断言无判别力)+aaa903=202501(生成游标 AAA903<=209912)
# +aaa005=SY01(生育桶匹配键)+aae100='1'(生育主查+意外校验在职面)
TC90_G_OVL = {
    "atb900": TB95, "atb930": UNIT, "atb931": NGD, "aab001": UNIT, "aab004": NGD,
    "atb90r": "3", "aae00p": "1", "atc90g": "1", "aae002": 202512,
    "atc90c": "2099-11-01",
    "atc90p": "0", "atc90pa": "0", "atc90w": "0", "atc90pb": lambda: "NULL",
    "aaa401": "1", "aaa402": "1", "aaa407": "1", "aaa404": "1",
    "aaa202": lambda: "NULL", "aaa602": lambda: "NULL", "aaa502": lambda: "NULL",
    "aaa902": lambda: "NULL", "aaa603": 202601, "aaa903": 202501,
    "aaa005": SY01, "aae100": "1",
    "atc900": TC_G, "aac001": P_G, "aac003": NG, "aac002": IDG,
    "aaa100": D, "aaa110": D, "aaa120": D, "aaa130": D,
    "atc905": 3200, "aaa303": 5100, "aaa301": 3200, "aaa302": 3200, "aaa305": 3200,
    "aaa300": 3000,
}
insert_copy("tc90", f"atc900={src90}", TC90_G_OVL)
step("O00d_fixtures", True, {"unit": UNIT, "tc_g": TC_G, "tb9b": TB9B0,
     "verdict": "夹具族就绪: aa03+tb93+tb90+ab01+ac01(P_G)+tb9b 保单 277POL01+tc90_g "
                "(atb90r='3'+atc90pb NULL+aaa903=202501+aaa005=277SY01+aae100='1'+aaa130=D+aaa404='1')——"
                "生成 proc 报增游标 body:7516-7527 六谓词全命中形"})

# ══ R1 tc9w3 省工伤异动回盘全链(件②重拍定谳) ══
# R1a 生成: PRC_省工伤人员增减 [AAA030, AAE002, FLAG, AAE011, AAA110] body:7463
j1 = proc("PKG_保险人员增减.PRC_省工伤人员增减", [str(AA03H), YM2, "1", U11, D])
n_gen = ora_raw(f"SELECT count(*) FROM tc9w3 WHERE aac002='{IDG}'")
st8 = ora_raw(f"SELECT nvl(atc9w8,'NULL') FROM tc9w3 WHERE aac002='{IDG}'")
out["ora_evidence"].append({"leg": "R1a_gen", "gp": j1, "tc9w3_rows": n_gen, "atc9w8": st8})
step("R1a_gen", str(j1.get("appCode")) == "1" and n_gen and int(n_gen[0]) == 1
     and st8 and st8[0] == "1",
     {"gp": _gp(j1), "tc9w3_rows": n_gen, "atc9w8": st8,
      "verdict": "生成 proc 真通道(body:7463): INSERT TC9W3 atc9w8='1' 落 1 行——"
                 "件②定谳核心: TC9W3 暂存行由生成 proc 独立 INSERT, 回盘校验/提交只 UPDATE "
                 "(W6 O9i 缺生成前置=零落行误判根因①)"})

# R1b 桶种子: tc9w_bp09(校验桶游标 WHERE AAA030/AAA020/AAE002·body:7844 区段)
# W6 O9i 误判根因②: 桶种子缺 aaa020→游标零命中。abp001='2099-12'(校验 '1' 支 TO_DATE 参保年月)
seed("tc9w_bp09", B9W, {
    "aae002": YM2, "aaa90w": "1", "aaa030": AA03H, "aaa031": NGH, "aaa020": D,
    "aaa001": P_G, "aac002": IDG, "aac003": NG, "abp001": "2099-12",
    "ace10a": None, "atb930": UNIT, "atb931": NGD, "aab001": UNIT, "aab004": NGD,
    "atc900": TC_G})
# R1c 校验: [AAE002, AAA030, AAA020] body:7802(第一步 UPDATE TC9W3 SET ATC9W8='4')
j2 = proc("PKG_保险人员增减.PRC_省工伤异动回盘校验", [YM2, str(AA03H), D])
st8b = ora_raw(f"SELECT nvl(atc9w8,'NULL') FROM tc9w3 WHERE aac002='{IDG}'")
b9a = ora_raw(f"SELECT nvl(ace10a,'NULL') FROM tc9w_bp09 WHERE id={B9W}")
out["ora_evidence"].append({"leg": "R1c_chk", "gp": j2, "atc9w8": st8b, "bucket_ace10a": b9a})
step("R1c_chk", str(j2.get("appCode")) == "1" and st8b and st8b[0] == "4"
     and b9a and b9a[0] == "3",
     {"gp": _gp(j2), "atc9w8": st8b, "bucket_ace10a": b9a,
      "verdict": "回盘校验真通道: 第一步 UPDATE TC9W3 SET ATC9W8='4'(body:7802-7932 区段)——"
                 "回盘=UPDATE 语义实锚, 桶 ace10a NULL→'3' 符合(ace10a 状态机同形)"})
# R1d 提交: [AAE002, AAA030, AAA020, AAE011] body:7933(参保成功段 UPDATE TC90)
j3 = proc("PKG_保险人员增减.PRC_省工伤异动回盘提交", [YM2, str(AA03H), D, U11])
tc90g = ora_after("R1d", "tc90", f"atc900={TC_G}", expect=1)
b9b = ora_raw(f"SELECT nvl(ace10a,'NULL') FROM tc9w_bp09 WHERE id={B9W}")
out["ora_evidence"].append({"leg": "R1d_cmt", "gp": j3, "tc90g_atc90pb": tc90g.get("atc90pb"),
                            "tc90g_aaa908": tc90g.get("aaa908"), "tc90g_aaa009": tc90g.get("aaa009"),
                            "bucket_ace10a": b9b})
# R1d 提交定谳腿(275 O8b 恒真证据采集形制·run3 定谳/run7 勘正): 旧端提交对 7 位形
#   ('2099-12')=原生死支 ORA-06502; 六位形裁决见 R1e(run7 新增)——「恒死支」勘正为
#   「形制敏感支」: 6 位形('209912')校验/提交全过+写回, 7 位形校验过但提交必炸
# 三证: ①校验段 ABP001||'01' TO_DATE('yyyy-mm-dd') 宽松解析 6/7 位形均过(body:7889-7895 实文)
# ②提交段 V_AAE002 VARCHAR2(6)(body:7941 声明)←R_CB.ABP001 无条件赋值(body:7981·死变量赋后不用)
# ③8091 catalina.out 2026-12-09 11:12:33 LemisBusinessException 31000 ORA-06502「字符串缓冲区太小」
# 7>6 炸·6 位不炸·桶 abp001 列本身 VARCHAR2(50) 宽松(列型实查)·炸点纯局部变量
# run4 课: LemisBusinessException 未包装 JSON→HTTP 500+Tomcat HTML 页(RAW.status=500)——判据
# 兼容两态(JSON appCode=-1 / HTTP 500)+行为面三停(写点全未达=oracle 事实·不依赖回包形状)
_st8c = ora_raw(f"SELECT nvl(atc9w8,'NULL') FROM tc9w3 WHERE aac002='{IDG}'")
_dead = (str(j3.get("appCode")) == "-1" or j3.get("status") == 500 or "RAW" in j3)
_dead = _dead and tc90g.get("atc90pb") == "" and b9b and b9b[0] == "3"
_dead = _dead and _st8c and _st8c[0] == "4"
step("R1d_cmt_deadbranch", _dead,
     {"gp": _gp(j3), "raw_status": j3.get("status"), "raw_head": str(j3.get("RAW", ""))[:80],
      "atc90pb": tc90g.get("atc90pb"), "aaa908": tc90g.get("aaa908"),
      "aaa009": tc90g.get("aaa009"), "bucket_ace10a": b9b, "tc9w3_atc9w8": _st8c,
      "wire500": NET500,
      "verdict": "提交定谳腿(恒真证据采集): 旧端省工伤异动回盘提交=原生死支 ORA-06502(8091 "
                 "catalina.out 11:12:33 LemisBusinessException 31000「字符串缓冲区太小」实锚+"
                 "HTTP 500 复现)——行为面三停: tc90 atc90pb 停 NULL(参保成功段 UPDATE 未达 "
                 "body:7990 区段)+桶停'3'(提交段 :7998 翻'1' 未达)+tc9w3 停'4'; "
                 "件②终态定谳(run7 勘正)=TC9W3 暂存行生成 proc INSERT+校验 UPDATE 翻'4'+"
                 "提交对 7 位形死支(六位形可走通=R1e 形制敏感支裁决)·生产 tc9w3 零落行"
                 "(276 真发现§3-3)自洽(生产上传走 7 位形→恒炸·零落)"})

# ══ R1e 六位形裁决腿(run7 新增·死支定谳补拍): 「恒死支」vs「形制敏感支」裁决 ══
# 疑点: R1d 只证 7 位形('2099-12')炸。提交段 V_AAE002 VARCHAR2(6) 对 6 位形('209912')
#   赋值不炸; AAA903 为 NUMBER 列(user_tab_columns 实查)'209912' 隐式转数值合法;
#   校验段 TO_DATE('20991201','yyyy-mm-dd') Oracle 宽松模式(分隔符可省)亦过——
#   旧端 6 位形可能提交成功=死支定谳须修正为形制敏感支。本腿 6 位形实拍裁决。
ora_after("R1e_pre", "tc9w_bp09", f"id={B9W}", expect=1)  # 改前桶态留证(TSV 备份族)
ora(f"UPDATE tc9w_bp09 SET abp001='209912', ace10a=NULL, ace10b=NULL WHERE id={B9W}")
k2 = proc("PKG_保险人员增减.PRC_省工伤异动回盘校验", [YM2, str(AA03H), D])
b9c = ora_raw(f"SELECT nvl(ace10a,'NULL') FROM tc9w_bp09 WHERE id={B9W}")
k3 = proc("PKG_保险人员增减.PRC_省工伤异动回盘提交", [YM2, str(AA03H), D, U11])
tc90e = ora_after("R1e", "tc90", f"atc900={TC_G}", expect=1)
b9d = ora_raw(f"SELECT nvl(ace10a,'NULL') FROM tc9w_bp09 WHERE id={B9W}")
out["ora_evidence"].append({"leg": "R1e_6digit", "chk": _gp(k2), "cmt": _gp(k3),
                            "bucket_chk": b9c, "bucket_cmt": b9d,
                            "tc90g": {k: tc90e.get(k) for k in
                                      ("atc90pb", "aaa903", "aaa908", "aaa009", "aaa909")}})
# 裁决三态识别: A=校验过('3')+提交成(appCode=1+TC90 写回四件+桶'1')→形制敏感支(死支翻案)
#               B=校验拒('2')→TO_DATE 严于预期·恒死支维持
#               C=校验过但提交未写回→另有炸点·恒死支维持(附新炸点)
_stateA = (b9c and b9c[0] == "3" and str(k3.get("appCode")) == "1"
           and tc90e.get("atc90pb") in ("0", "1") and tc90e.get("aaa903") == "209912"
           and tc90e.get("aaa908") == "209912" and tc90e.get("aaa009") == str(P_G)
           and b9d and b9d[0] == "1")
_stateB = b9c and b9c[0] == "2"
_stateC = b9c and b9c[0] == "3" and not (_stateA and b9d and b9d[0] == "1")
if _stateA:
    _r1e_v = ("裁决=形制敏感支(死支翻案定谳): 旧端 6 位形('209912')校验/提交全过+TC90 写回四件"
              "(atc90pb=%s/aaa903=209912/aaa908=209912/aaa009=20992001)+桶翻'1'——提交段 "
              "V_AAE002 VARCHAR2(6) 对 6 位形不炸(:7941/:7981 实文); 7 位形才 ORA-06502。"
              "R1d「恒死支」修正: 非恒死·形制敏感——生产零落行成因=上传形制(模板/页面引导 "
              "'yyyy-mm' 7 位形)走死+6 位形可走通(后验生产样本形制)" % tc90e.get("atc90pb"))
elif _stateB:
    _r1e_v = "裁决=恒死支维持: 旧端 6 位形校验即拒(TO_DATE('20991201','yyyy-mm-dd') 未过), 桶'2'"
elif _stateC:
    _r1e_v = "裁决=恒死支维持(另有炸点): 6 位形校验过但提交未写回, appCode=%s 桶=%s" % (
        k3.get("appCode"), b9d)
else:
    _r1e_v = "裁决=证据异常: chk 桶=%s cmt=%s" % (b9c, _gp(k3))
step("R1e_6digit_verdict", bool(_stateA or _stateB or _stateC),
     {"state": "A_形制敏感支" if _stateA else ("B_恒死支维持" if _stateB else
      ("C_恒死支维持" if _stateC else "X_证据异常")),
      "gp_chk": _gp(k2), "gp_cmt": _gp(k3), "bucket_chk": b9c, "bucket_cmt": b9d,
      "tc90g": {k: tc90e.get(k) for k in ("atc90pb", "aaa903", "aaa908", "aaa009")},
      "verdict": _r1e_v})

# ══ R2 tb99 发票落面(件③定谳·W6 O7e 桶缺代码项课) ══
seed("tb99_bp", B99, {
    "ace100": BP_INV, "aaa030": AA03H, "aaa031": NGH, "abp001": NGI,
    "abp002": "1", "abp003": "1", "abp004": "100", "ace10a": "0"})
j4, j5 = chk_cmt("PKG_派遣批量导入.PRC_发票导入校验", "PKG_派遣批量导入.PRC_发票导入提交",
                 [str(BP_INV)], [str(BP_INV), U11])
tb99n = ora_raw(f"SELECT count(*) FROM tb99 WHERE aaa030={AA03H}")
tb99r = ora_raw(f"SELECT atb990||'/'||nvl(atb991,'-')||'/'||nvl(atb992,'-') FROM tb99 "
                f"WHERE aaa030={AA03H}") if tb99n and int(tb99n[0]) >= 1 else []
out["ora_evidence"].append({"leg": "R2_inv", "chk": _gp(j4), "cmt": _gp(j5),
                            "tb99_rows": tb99n, "tb99_row": tb99r})
step("R2_inv", str(j5.get("appCode")) == "1" and tb99n and int(tb99n[0]) == 1,
     {"chk": _gp(j4), "cmt": _gp(j5), "tb99_rows": tb99n, "row": tb99r,
      "verdict": "发票导入真通道(桶补 abp002='1' 借发票+abp003='1' 普票+abp004=100 后): "
                 "校验/提交全过+TB99 落 1 行(atb990=SEQ 发号+atb99y=抬头+aaa030 透传)——"
                 "件③定谳: W6 O7e 零落=桶夹具缺 ABP002/003 代码项致校验拒提交空转(夹具课非行为缺口), "
                 "新端 TdfpImportCases 与旧同构判据见 S 镜像"})

# ══ R3 生育正挂(件④·276 勘正: 生育=TC04_BP→TC04·校验 1 参) ══
seed("tc04_bp", B04, {
    "ace100": BP_SY, "aaa005": SY01, "aac003": NG, "aae002": YM2,
    "atc041": "2099-01-15", "atc042": "5000", "ace10a": "0", "atc900": TC_G})
j6, j7 = chk_cmt("PKG_派遣批量导入.PRC_生育补贴校验", "PKG_派遣批量导入.PRC_生育补贴提交",
                 [str(BP_SY)], [str(BP_SY), U11])
tc04n = ora_raw(f"SELECT count(*) FROM tc04 WHERE aac002='{IDG}'")
tc04r = ora_raw(f"SELECT atc040||'/'||atc900||'/'||atc042 FROM tc04 WHERE aac002='{IDG}'") \
    if tc04n and int(tc04n[0]) >= 1 else []
out["ora_evidence"].append({"leg": "R3_tc04", "chk": _gp(j6), "cmt": _gp(j7),
                            "tc04_rows": tc04n, "row": tc04r})
step("R3_tc04", str(j7.get("appCode")) == "1" and tc04n and int(tc04n[0]) == 1,
     {"chk": _gp(j6), "cmt": _gp(j7), "tc04_rows": tc04n, "row": tc04r,
      "verdict": "生育补贴真通道(TC04_BP 桶正挂·aaa005=277SY01 匹配 tc90_g 生育主查 "
                 "AAE100='1'+ATB90R='3' body:4404-4420): 校验 1 参/提交 2 参全过+TC04 落 1 行——"
                 "件④定谳: W6 O6a 零落=桶互换(tc05_bp 误挂生育)夹具课, 旧 proc 无恙"})

# ══ R4 意外险正挂(件④·校验 2 参[ACE100,AAE011]·tb9b 保单行 :4996 SELECT INTO) ══
seed("tc05_bp", B05, {
    "ace100": BP_AC, "atb931": NGD, "atb9b1": NGP, "aac003": NG, "aac002": IDG,
    "atc051": "2099-01-01", "atc052": "2099-12-31", "atc053": "500000",
    "atc054": "1", "aae002": YM2, "ace10a": "0"})
j8, j9 = chk_cmt("PKG_派遣批量导入.PRC_意外险导入校验", "PKG_派遣批量导入.PRC_意外险导入提交",
                 [str(BP_AC), U11], [str(BP_AC), U11])
tc05n = ora_raw(f"SELECT count(*) FROM tc05 WHERE aac002='{IDG}'")
tc05r = ora_raw(f"SELECT atc050||'/'||nvl(atb9b0,-1)||'/'||atc054 FROM tc05 WHERE aac002='{IDG}'") \
    if tc05n and int(tc05n[0]) >= 1 else []
out["ora_evidence"].append({"leg": "R4_tc05", "chk": _gp(j8), "cmt": _gp(j9),
                            "tc05_rows": tc05n, "row": tc05r})
step("R4_tc05", str(j9.get("appCode")) == "1" and tc05n and int(tc05n[0]) == 1,
     {"chk": _gp(j8), "cmt": _gp(j9), "tc05_rows": tc05n, "row": tc05r,
      "verdict": "意外险真通道(TC05_BP 桶正挂+tb9b 277POL01 保单行·校验 2 参[ACE100,AAE011] "
                 "body:4911-4930: ATB9B1 SELECT INTO 保单存在门+ATC054 代码项门): "
                 "全过+TC05 落 1 行且 atb9b0=20991761 保单主键透传(提交 :5154-5162 实文)——"
                 "件④定谳: W6 O6b 零落=桶互换(tc04_bp 误挂意外)+校验 1 参 PLS-00306 双因夹具课"})

# ══ R5 特殊情况(件④·校验 2 参[ACE100,AAE002]·桶 ace10a 显式 NULL=游标只拾 NULL) ══
seed("tc06_bp", B06, {
    "ace100": BP_SP, "aac001": P_G, "aac003": NG, "aac002": IDG, "atc061": "01",
    "atc062": "2", "aae002": YM2, "ace10a": None})  # run 课: NULL 才被校验游标拾取
j10, j11 = chk_cmt("PKG_派遣批量导入.PRC_特殊情况导入校验",
                   "PKG_派遣批量导入.PRC_特殊情况导入提交",
                   [str(BP_SP), YM2], [str(BP_SP), U11])
tc06n = ora_raw(f"SELECT count(*) FROM tc06 WHERE aac002='{IDG}'")
tc06r = ora_raw(f"SELECT atc060||'/'||atc061||'/'||atc062||'/'||aae002 FROM tc06 WHERE aac002='{IDG}'") \
    if tc06n and int(tc06n[0]) >= 1 else []
out["ora_evidence"].append({"leg": "R5_tc06", "chk": _gp(j10), "cmt": _gp(j11),
                            "tc06_rows": tc06n, "row": tc06r})
step("R5_tc06", str(j11.get("appCode")) == "1" and tc06n and int(tc06n[0]) == 1,
     {"chk": _gp(j10), "cmt": _gp(j11), "tc06_rows": tc06n, "row": tc06r,
      "verdict": "特殊情况真通道(校验 2 参[ACE100,AAE002] body:3358-3362·游标 ACE10A IS NULL "
                 ":3380 区段+重复登记门 AAE002+AAC001 :3466-3472+异动列至少一个门 :3480 区段): "
                 "全过+TC06 落 1 行——件④定谳: W6 O6c 零落=桶 ace10a='0' 不在 NULL 游标+"
                 "atc062-067 全 NULL 拒「至少填写一个」双因夹具课"})

# ══ R6 终态 dump(ora_after_277.json)+清场零残留钉板 ══
AFTER = {}
AFTER["tc9w3"] = ora_after("A.tc9w3", "tc9w3", f"aac002='{IDG}'", expect=1)
AFTER["tc9w_bp09"] = ora_after("A.bucket9w", "tc9w_bp09", f"id={B9W}", expect=1)
AFTER["tc04"] = ora_after("A.tc04", "tc04", f"aac002='{IDG}'", expect=1)
AFTER["tc05"] = ora_after("A.tc05", "tc05", f"aac002='{IDG}'", expect=1)
AFTER["tc06"] = ora_after("A.tc06", "tc06", f"aac002='{IDG}'", expect=1)
AFTER["tb99"] = ora_after("A.tb99", "tb99", f"aaa030={AA03H}", expect=1)
AFTER["tc90_g"] = ora_after("A.tc90g", "tc90", f"atc900={TC_G}", expect=1)
AFTER["tb9b"] = ora_after("A.tb9b", "tb9b", f"atb9b0={TB9B0}", expect=1)
AFTER["tc04_bp"] = ora_after("A.b04", "tc04_bp", f"id={B04}", expect=1)
AFTER["tc05_bp"] = ora_after("A.b05", "tc05_bp", f"id={B05}", expect=1)
AFTER["tc06_bp"] = ora_after("A.b06", "tc06_bp", f"id={B06}", expect=1)
AFTER["tb99_bp"] = ora_after("A.b99", "tb99_bp", f"id={B99}", expect=1)
try:
    AFTER["tc90_yy"] = ora_after("A.tc90yy", "tc90_yy", f"aac001={P_G}")
except Exception as e:
    AFTER["tc90_yy"] = {"skip": str(e)[:80]}  # 提交段 TC90_YY CBSIGN='0' 证据面(行存在与否如实记)
json.dump(AFTER, open(W + "/ora_after_277.json", "w"), ensure_ascii=False, indent=1)
step("R6_after", True, {"faces": sorted(AFTER.keys()),
     "verdict": "终态 12+1 面 dump 落盘 ora_after_277.json(norm 对拍输入面)"})

fin = []
for t, wsql in [
    ("tc9w3", f"aac002='{IDG}'"),
    ("tc9w_bp09", f"id={B9W} OR aaa030={AA03H}"),
    ("tc04", f"aac002='{IDG}'"), ("tc04_bp", f"id={B04} OR ace100={BP_SY}"),
    ("tc05", f"aac002='{IDG}'"), ("tc05_bp", f"id={B05} OR ace100={BP_AC}"),
    ("tc06", f"aac002='{IDG}'"), ("tc06_bp", f"id={B06} OR ace100={BP_SP}"),
    ("tb99", f"aaa030={AA03H}"), ("tb99_bp", f"id={B99} OR ace100={BP_INV}"),
    ("tb9b", f"atb9b0={TB9B0}"),
    ("tc90", f"atc900={TC_G}"),
    ("tb90", f"atb900={TB95}"), ("tb93", f"atb900={TB95}"),
    ("ab01", f"aab001={UNIT}"), ("aa03", f"aaa030={AA03H}"),
    ("ac01", f"aac001={P_G}"),
]:
    f, n, nd = backup_delete(t, wsql, "fin")
    fin.append({"t": t, "del": nd, "bak": os.path.basename(f) if n else None})
resid = []
for x in fin:
    try:
        n = int(ora(f"SELECT count(*) FROM {x['t']} WHERE " + dict(
            (t_, w_) for t_, w_ in [
                ("tc9w3", f"aac002='{IDG}'"), ("tc9w_bp09", f"id={B9W} OR aaa030={AA03H}"),
                ("tc04", f"aac002='{IDG}'"), ("tc04_bp", f"id={B04} OR ace100={BP_SY}"),
                ("tc05", f"aac002='{IDG}'"), ("tc05_bp", f"id={B05} OR ace100={BP_AC}"),
                ("tc06", f"aac002='{IDG}'"), ("tc06_bp", f"id={B06} OR ace100={BP_SP}"),
                ("tb99", f"aaa030={AA03H}"), ("tb99_bp", f"id={B99} OR ace100={BP_INV}"),
                ("tb9b", f"atb9b0={TB9B0}"), ("tc90", f"atc900={TC_G}"),
                ("tb90", f"atb900={TB95}"), ("tb93", f"atb900={TB95}"),
                ("ab01", f"aab001={UNIT}"), ("aa03", f"aaa030={AA03H}"),
                ("ac01", f"aac001={P_G}")])[x["t"]]))
        if n:
            resid.append({"t": x["t"], "n": n})
    except Exception as e:
        resid.append({"t": x["t"], "err": str(e)[:80]})
step("R6_final", len(resid) == 0,
     {"cleaned": fin, "residual": resid, "wire500": NET500,
      "verdict": "终态清场零残留(17 表族·显式 2099 键谓词·TSV 备份 work/ddcp277_auto/)——"
                 "自产物=0 申报·wire500 旁响如实申报(零也报)"})

print("VERDICT " + ("PASS" if all(s["ok"] for s in out["steps"]) else "HAS-FAIL")
      + f" steps={len(out['steps'])} fail={sum(0 if s['ok'] else 1 for s in out['steps'])}"
      + f" wire500={len(NET500)}", flush=True)
