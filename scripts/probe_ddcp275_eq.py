#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe_ddcp275_eq.py — 275 搭车件① jishu 域核对等值形分支双侧真点补拍(273 波遗留·指导单 275 §一.4)

定谳前置(回源实文 2026-12-09 全库 user_source 实读·铁律 10·PKG_缴费基数):
  - 公积金核对(body :1189-1399): guard AAE214_3='1'+AAA120+AAA030+AAE001 静默(:1200-1209)·
    cursor AAA030+AAA120+AAE001(:1211-1215)·TC90 SELECT INTO :1218·资格 :1226-1232
    (ATC90W IN('0') AND (AAA502 IS NULL OR >SYSDATE年||'01') OR (AAA407='1' AND ATC90W IS
    NULL AND ATB90R='3' AND AAE002<年||'01') OR ATC90W='3' OR (ATC90W='2' AND ATB90R='3'))
    AND AAE00P IN('1','5','7')·**等值 CASE :1276-1282**: NVL(TC90.AAA303,0)<>NVL(AA97.AAA303_1,0)
    →'3' ELSE '0'·UPDATE WHERE (NULL/'0'/'3') :1284·合格支写 ABP00C/D/E(:1247-1261)·
    Mark0 支只置 AAE214_3='0'(:1291)=ABP00C 恒 NULL→**非空=合格支判别器**
  - 工伤核对(body :1481-1660): **无等值 CASE——合格行恒翻 '3'**(:1548-1562 主支 AAE214_4='3'
    无条件·:1580-1594 ATC90PB='3' 支同)·Mark0 支 '0'(:1602 后 handler)·atc90pb 写回
    CASE(:1549-1556)=合格支判别器
  - 医保核对(body :916+): :1093 AAE214_2='3' 无条件=恒'3'同工伤
  - **274 回执对照表行 1 勘正**: 「公积金/工伤版=基数变化 CASE(:2584 区段)」半错——四线唯
    公积金有等值 CASE(:1276-1282)·工伤/医保恒'3'; 且 **:2584 锚错位**(=PRC_社保未申报
    BEGIN :2584·正确锚=公积金 :1276-1282)。273 O3 实测(变化形三线全'3')不鉴别恒翻 vs
    CASE(等值形未布置)——本探针=等值形鉴别夹具双侧补拍
  - 新端 Jishu5Cases.kt 忠实互证(零代码缺陷): 医保 :138 恒'3'/公积金 :188 compareTo 等值
    CASE(铁律 3)/工伤 gsUpdate :261 恒'3'——新端无需修·对照表文档勘误族
夹具: 与 273 UNIT 域同族键(20991447/209914·批始重入验 0)·EQ1=等值形(aaa303_1=5000=
  tc90.aaa303=5000 且 aaa305_1=3000=tc90.aaa305=3000)·EQ2=变化形(aaa303_1=5000≠5100·
  aaa305_1=3000≠3200)分行布置·aac008='01' 显式(工伤 INSTR(aac008,'80') 旁路排除)·
  aaa502/aaa902/aaa602=NULL(资格支 1)·aae002=202512<'202601'·aa98 窗消费=公积金 clamp
  303_1=5000 在窗(273 run13 先证)
恒行: 凭据零字面量; 删改前备份先行(TSV·显式 2099 键禁业务值匹配); 只打 8091/8080;
  .60 dmp 窗口(01:30-03:30)不起长探针; 负向断言取材面=全库 user_source
输出: work/ddcp275/eq_realpoint.json + ora_after_w6_eq.json + pg_after_w6_eq.json(norm 增面对照面)
"""
import hashlib, json, os, re, subprocess, sys, time, urllib.request, urllib.parse

OLD = "http://localhost:8091/rcpq"
NEW = "http://localhost:8080"
W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp275"
BAK = "/home/ubuntu/github/rainbow-rcpq/work/ddcp275_auto"
CJ2 = os.environ.get("COOKIE2", W + "/cj_8091_275.txt")
OJ = "/home/ubuntu/github/rainbowpq/src/main/webapp/WEB-INF/lib/ojdbc14.jar"
DB = "/home/ubuntu/github/rainbow-rcpq/scripts/db"

UNIT, TB95, AA03H = 20991447, 20991448, 209914
P_EQ1, P_EQ2 = 20990983, 20990982          # 等值形/变化形
TC_EQ1, TC_EQ2 = 20990990, 20990991
A97E1, A97E2 = 20991504, 20991505
D = "220100000000"
YM = time.strftime("%Y%m"); Y = "2026"
_WF = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2]
_CMF = "10X98765432"

def _idc17(body17):
    return body17 + _CMF[sum(int(c) * w for c, w in zip(body17, _WF)) % 11]

ID1 = _idc17("22018320990902101")
ID2 = _idc17("22018320990902102")
N1, N2 = "275等值甲", "275等值乙"

# ---------- ORA 助手(275 主探针同源) ----------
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
        return "NULL"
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
    return f, n, d

def ora_after(tag, table, where):
    cols = ora_cols(table)
    sel = ", ".join(f'{c} AS "{c.lower()}"' for c, _ in cols)
    lines = ora_raw(f"SELECT {sel} FROM {table} WHERE {where}")
    assert len(lines) == 1, f"{tag} dump 行数 {len(lines)}!=1: {where!r}"
    vals = lines[0].split("\t")
    assert len(vals) == len(cols), (f"{tag} 列数 {len(vals)}!={len(cols)}")
    return {c.lower(): v for c, v in zip([c for c, _ in cols], vals)}

out = {"steps": [], "ora_evidence": [], "pg_evidence": [], "wire500": 0, "audit0": 0, "audit1": 0}
def step(name, ok, detail):
    out["steps"].append({"step": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + " :: " + json.dumps(detail, ensure_ascii=False)[:460], flush=True)
    json.dump(out, open(W + "/eq_realpoint.json", "w"), ensure_ascii=False, indent=1)
    if not ok:
        raise SystemExit(f"FAIL-FAST @ {name}")

def num(v):
    try:
        return float(str(v))
    except (TypeError, ValueError):
        return None

# ---------- 8091 通道(275 主探针同源·纯 HTTP 七律形状) ----------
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
        raise SystemExit("登录失败: 未获得 JSESSIONID")
    host = urllib.parse.urlparse(OLD).hostname
    with open(CJ2, "w") as f:
        f.write(f"# Netscape HTTP Cookie File\n{host}\tFALSE\t/\tFALSE\t0\tJSESSIONID\t{sid}\n")

def cookie():
    if os.path.exists(CJ2):
        for ln in open(CJ2):
            if "JSESSIONID" in ln and not ln.startswith("#"):
                return ln.strip().split("\t")[-1]
    raise SystemExit("no JSESSIONID")

_ALNUM = frozenset("0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")

def js_escape(s):
    outl = []
    for ch in s:
        o = ord(ch)
        if ch in _ALNUM or ch in "@*_+-./":
            outl.append(ch)
        elif o < 256:
            outl.append("%%%02X" % o)
        else:
            outl.append("%%u%04X" % o)
    return "".join(outl)

def post(url, body, timeout=180):
    req = urllib.request.Request(url, data=body.encode("utf-8"), headers={
        "Content-Type": "text/plain",
        "ajaxRequest": "true",
        "digest": hashlib.sha1(js_escape(body).lower().encode()).hexdigest(),
        "Cookie": "JSESSIONID=" + cookie()})
    try:
        r = urllib.request.urlopen(req, timeout=timeout)
        return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")

def _unwrap(txt, st):
    t = txt.strip()
    if not t:
        return {"RAW": "", "status": st}
    j = None
    try:
        j = json.loads(t)
    except Exception:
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
    return d

def proc(pro_name, para_in):
    dc = {"header": {"ajaxRequest": True}, "body": {"dataStores": {}, "parameters": {
        "pojo.interaction": "REQ-UTIL-procedureService-Q", "synCount": "false",
        "proName": pro_name, "paraIn": para_in, "paraOutType": []}}}
    st, txt = post(OLD + "/ria_pojo.do?method=action",
                   json.dumps(dc, ensure_ascii=False, separators=(",", ":")))
    return _unwrap(txt, st)

# ═══════════════ O 链(8091·RCPQ_TEST) ═══════════════
def o_chain():
    # O0 会话活性+批始重入(备份先行)
    req = urllib.request.Request(OLD + "/lemis/pages/index.jsp",
                                 headers={"Cookie": "JSESSIONID=" + cookie()})
    body = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    if "SESSION-TIMEOUT" in body or len(body) <= 500:
        app_login()
    step("O00_session", True, {"verdict": "会话活性(过期自动登录·凭据零字面量=先例源解析)"})

    re_ = [
        ("aa97", f"aaa970 IN ({A97E1},{A97E2}) OR (aae001={Y} AND aaa030={AA03H})"),
        ("tc90", f"atc900 IN ({TC_EQ1},{TC_EQ2})"),
        ("ab01", f"aab001={UNIT}"),
        ("tb93", f"atb930={UNIT}"),
        ("aa03", f"aaa030={AA03H}"),
    ]
    re_ent = {}
    for t, wh in re_:
        _, _, d = backup_delete(t, wh, "o00eq")
        re_ent[t] = d
    step("O00b_reentry", True, dict(re_ent, verdict="批始重入(备份先行·显式 2099 键禁业务值匹配)"))

    # O0c 夹具族(tb93+ab01+aa03+tc90×2+aa97×2·insert_copy 抄改源行)
    ora(f"INSERT INTO tb93 (atb900, atb930, aab001, atb931, atb90y) "
        f"VALUES ({TB95}, {UNIT}, {UNIT}, '275等值探针单元', '1')")
    srcab = ora("SELECT aab001 FROM (SELECT aab001 FROM ab01 WHERE aab001<10000000 "
                "AND aab004 IS NOT NULL ORDER BY aab001 DESC) WHERE ROWNUM=1")
    insert_copy("ab01", f"aab001={srcab}", {"aab001": UNIT, "aab004": "275等值探针单元",
        "aaa030": AA03H, "aaa031": "275等值探针户头"})
    ora(f"INSERT INTO aa03 (aaa030, aaa031) VALUES ({AA03H}, '275等值探针户头')")
    src90 = ora("SELECT atc900 FROM (SELECT atc900 FROM tc90 WHERE atb90r='3' AND atc905 IS NOT NULL "
                "AND aaa303 IS NOT NULL AND aab001<10000000 ORDER BY atc900 DESC) WHERE ROWNUM=1")
    # EQ1 等值形: tc90.aaa303=5000=aa97.aaa303_1 且 tc90.aaa305=3000=aa97.aaa305_1
    # EQ2 变化形: tc90.aaa303=5100≠5000 且 tc90.aaa305=3200≠3000(分行布置·273 单 §一.4)
    for tc, p, nm_, idc, a303, a305 in [
            (TC_EQ1, P_EQ1, N1, ID1, 5000, 3000), (TC_EQ2, P_EQ2, N2, ID2, 5100, 3200)]:
        insert_copy("tc90", f"atc900={src90}", {
            "atc900": tc, "atb900": TB95, "atb930": UNIT, "atb931": "275等值探针单元",
            "aab001": UNIT, "aab004": "275等值探针单元",
            "aac001": p, "aac003": nm_, "aac002": idc, "aac008": "01",
            "atb90r": "3", "aae00p": "1", "atc90g": "1", "aae002": 202512,
            "atc90p": "0", "atc90pa": "0", "atc90w": "0", "atc90pb": "0",
            "aaa100": D, "aaa110": D, "aaa120": D, "aaa130": D,
            "aaa401": "1", "aaa402": "1", "aaa407": "1", "aaa404": "1",
            "aaa202": lambda: "NULL", "aaa602": lambda: "NULL",
            "aaa502": lambda: "NULL", "aaa902": lambda: "NULL",
            "aaa603": 202601, "atc905": 3200, "aaa303": a303, "aaa305": a305,
            "aaa301": 3200, "aaa302": 3200, "aaa300": 3000})
    src97 = ora("SELECT aaa970 FROM (SELECT aaa970 FROM aa97 WHERE aaa301_1>0 AND aae214_1 IS NOT NULL "
                "ORDER BY aaa970 DESC) WHERE ROWNUM=1")
    for a97, tc, p, nm_, idc in [(A97E1, TC_EQ1, P_EQ1, N1, ID1),
                                 (A97E2, TC_EQ2, P_EQ2, N2, ID2)]:
        insert_copy("aa97", f"aaa970={src97}", {
            "aaa970": a97, "aae001": Y, "atc900": tc, "aac001": p,
            "aac003": nm_, "aac002": idc, "atb930": UNIT, "atb931": "275等值探针单元",
            "aab001": UNIT, "aab004": "275等值探针单元", "aaa030": AA03H,
            "aaa031": "275等值探针户头",
            "aaa100": D, "aaa101": "长春", "aaa110": D, "aaa120": D, "aaa130": D, "aaa131": "长春",
            "aaa301": 3200, "aaa301_1": 3200, "aaa302": 3200, "aaa302_1": 3200,
            "aaa303": 5000, "aaa303_1": 5000, "aaa305": 3000, "aaa305_1": 3000,
            "atb90s_dw": "12", "atb90s_gr": "8",
            "aae214_1": "0", "aae214_2": lambda: "NULL", "aae214_3": lambda: "NULL",
            "aae214_4": lambda: "NULL", "atc90p": lambda: "NULL",
            "atc90w": lambda: "NULL", "atc90pa": lambda: "NULL", "atc90pb": lambda: "NULL",
            "abp00c": lambda: "NULL", "abp00d": lambda: "NULL", "abp00e": lambda: "NULL"})
    fx = {"aa97": int(ora(f"SELECT count(*) FROM aa97 WHERE aaa970 IN ({A97E1},{A97E2})")),
          "tc90": int(ora(f"SELECT count(*) FROM tc90 WHERE atc900 IN ({TC_EQ1},{TC_EQ2})")),
          "ab01": int(ora(f"SELECT count(*) FROM ab01 WHERE aab001={UNIT}"))}
    step("O00d_fixtures", fx == {"aa97": 2, "tc90": 2, "ab01": 1},
         dict(fx, verdict="等值形(EQ1)+变化形(EQ2)分行夹具就绪·aae214_3/4 初始 NULL(atc90w/pb 复位)"
                         "·abp00c/d 初始 NULL(合格支判别器)"))

    # O1 公积金核对真通道(等值 CASE 双支鉴别)
    g1 = proc("PKG_缴费基数.PRC_公积金缴费基数核对", [Y, str(AA03H), D])
    e1 = ora_raw(f"SELECT aae214_3, aaa303, abp00c, abp00d, atc90w FROM aa97 WHERE aaa970={A97E1}")[0].split("\t")
    e2 = ora_raw(f"SELECT aae214_3, aaa303, abp00c, abp00d, atc90w FROM aa97 WHERE aaa970={A97E2}")[0].split("\t")
    # 等值形: CASE ELSE 支 '0'+合格支写 abp00c=5000×8/100=400·abp00d=600·atc90w←tc90 '0'
    # 变化形: CASE WHEN 支 '3'+aaa303←tc90 5100
    ok1 = (g1.get("appCode") == "1" and e1[0] == "0" and num(e1[2]) == 400.0
           and num(e1[3]) == 600.0 and e1[4] == "0")
    ok2 = (e2[0] == "3" and num(e2[1]) == 5100.0 and num(e2[2]) == 400.0)
    out["ora_evidence"].append({"leg": "O1_gjj_eq", "gp": g1, "eq1": e1, "eq2": e2})
    step("O1_gjj_eq_case", ok1 and ok2,
         {"gp": g1, "eq1": "|".join(e1), "eq2": "|".join(e2),
          "verdict": "公积金核对等值 CASE 双支鉴别(PKG_缴费基数 :1276-1282 实文): 等值形 "
                     "NVL(TC90.AAA303,0)=NVL(AAA303_1,0)→'0'(CASE ELSE 支)+合格支 ABP00C/D "
                     "非空(5000×8/100=400·×12/100=600·:1247-1261)=Mark0 支判别; 变化形 '3'+"
                     "AAA303←TC90 5100·镜像 S2(gjj_eq)"})

    # O2 工伤核对真通道(恒'3'定谳——等值形也'3'·单 premise 勘正)
    g2 = proc("PKG_缴费基数.PRC_工伤缴费基数核对", [Y, str(AA03H), D])
    h1 = ora_raw(f"SELECT aae214_4, aaa305, atc90pb FROM aa97 WHERE aaa970={A97E1}")[0].split("\t")
    h2 = ora_raw(f"SELECT aae214_4, aaa305, atc90pb FROM aa97 WHERE aaa970={A97E2}")[0].split("\t")
    # 等值形也恒'3'(无 CASE·:1548-1562/:1580-1594)+atc90pb 写回 '0'=合格支判别
    okg = (g2.get("appCode") == "1" and h1[0] == "3" and h2[0] == "3"
           and h1[2] == "0" and h2[2] == "0")
    out["ora_evidence"].append({"leg": "O2_gs_eq", "gp": g2, "eq1": h1, "eq2": h2})
    step("O2_gs_heng3", okg,
         {"gp": g2, "eq1": "|".join(h1), "eq2": "|".join(h2),
          "verdict": "工伤核对恒'3'定谳(等值形也'3'·**274 对照表行1 勘正**: 工伤无等值 CASE——"
                     ":1548-1562 主支+ATC90PB='3' 支 :1580-1594 均 AAE214_4='3' 无条件; "
                     "「:2584 区段」锚=PRC_社保未申报 BEGIN 错位·医保核对同恒'3'(:1093)·"
                     "四线唯公积金有等值 CASE; atc90pb='0' 写回(:1549-1556 CASE)=合格支判别)·"
                     "镜像 S3(gs_eq)"})

    # O3 复跑幂等(aae214_3 域 NULL/'0'/'3' 仍中 UPDATE WHERE·值不漂移)
    g3 = proc("PKG_缴费基数.PRC_公积金缴费基数核对", [Y, str(AA03H), D])
    e1b = ora_raw(f"SELECT aae214_3, abp00c FROM aa97 WHERE aaa970={A97E1}")[0].split("\t")
    out["ora_evidence"].append({"leg": "O3_rerun", "gp": g3, "eq1": e1b})
    step("O3_rerun_idempotent", g3.get("appCode") == "1" and e1b[0] == "0" and num(e1b[1]) == 400.0,
         {"gp": g3, "eq1": "|".join(e1b),
          "verdict": "复跑幂等: UPDATE WHERE (NULL/'0'/'3') 仍中→同值重写不漂移(:1284 实文)·镜像 S4"})

    # O4 AFTER 快照(norm 增面对照面)
    AFTER = {}
    for tag, a97 in (("eq1", A97E1), ("eq2", A97E2)):
        AFTER[f"aa97_{tag}"] = ora_after(f"aa97_{tag}", "aa97", f"aaa970={a97}")
    for tag, tc in (("eq1", TC_EQ1), ("eq2", TC_EQ2)):
        AFTER[f"tc90_{tag}"] = ora_after(f"tc90_{tag}", "tc90", f"atc900={tc}")
    json.dump(AFTER, open(W + "/ora_after_w6_eq.json", "w"), ensure_ascii=False, indent=1)

    # O5 清场+零残留
    for t, wh in re_:
        backup_delete(t, wh, "o05eq")
    resid = {t: int(ora(f"SELECT count(*) FROM {t} WHERE {wh}")) for t, wh in re_}
    step("O05_final", all(v == 0 for v in resid.values()),
         dict(resid, verdict="终态清场+零残留(显式 2099 键谓词·备份 TSV work/ddcp275_auto/)"))

# ═══════════════ S 链(8080·PG rainbow_rcpq) ═══════════════
PGARGS = ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-tAc"]

def pg1(sql):
    r = subprocess.run(PGARGS + [sql], capture_output=True, text=True,
                       env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    if r.returncode != 0:
        raise RuntimeError(f"PG FAIL: {r.stderr.strip()[:160]} :: {sql[:120]}")
    return (r.stdout or "").strip()

def s_fixtures():
    s_cleanup()   # 批始重入(前轮 FAIL-FAST 残留自产夹具·显式 2099 键域·O 侧同键域 TSV 备份在册)
    pg1(f"INSERT INTO tb93 (atb900, atb930, aab001, atb931, atb90y) VALUES ({TB95}, {UNIT}, {UNIT}, '275等值探针单元', '1')")
    pg1(f"""INSERT INTO ab01 SELECT (jsonb_populate_record(NULL::ab01, to_jsonb(t)||'{{"aab001":{UNIT},"aab004":"275等值探针单元",
      "aab00a":"20991999","aab301":"{D}","aab019":"10","aab020":"11","aae006":"275等值探针地址"}}'::jsonb)).*
      FROM (SELECT * FROM ab01 WHERE aab001<10000000 AND aab004 IS NOT NULL ORDER BY aab001 DESC LIMIT 1) t""")
    pg1(f"UPDATE ab01 SET aaa030={AA03H}, aaa031='275等值探针户头' WHERE aab001={UNIT}")
    pg1(f"INSERT INTO aa03 (aaa030, aaa031) VALUES ({AA03H}, '275等值探针户头')")
    for tc, p, nm_, idc, a303, a305 in [
            (TC_EQ1, P_EQ1, N1, ID1, 5000, 3000), (TC_EQ2, P_EQ2, N2, ID2, 5100, 3200)]:
        keys = {"atc900": tc, "aac001": p, "aac003": nm_, "aac002": idc,
                "aab001": UNIT, "atb900": TB95, "atb930": UNIT, "atb931": "275等值探针单元",
                "aab004": "275等值探针单元", "atb90r": "3", "aae00p": "1", "atc90g": "1",
                "aac008": "01", "aae002": 202512,
                "aaa202": None, "aaa602": None, "aaa502": None, "aaa902": None,
                "aaa401": "1", "aaa402": "1", "aaa407": "1", "aaa404": "1",
                "aaa603": 202601, "aaa100": D, "aaa110": D, "aaa120": D, "aaa130": D,
                "atc905": 3200, "aaa301": 3200, "aaa302": 3200,
                "aaa303": a303, "aaa305": a305, "aaa300": 3000,
                "atc90p": "0", "atc90pa": "0", "atc90w": "0", "atc90pb": "0"}
        j = json.dumps(keys, ensure_ascii=False).replace("'", "''")
        pg1(f"""INSERT INTO tc90 SELECT (jsonb_populate_record(NULL::tc90, to_jsonb(t)||'{j}'::jsonb)).*
          FROM (SELECT * FROM tc90 WHERE atb90r='3' AND atc905 IS NOT NULL AND aaa303 IS NOT NULL
                AND coalesce(aac008,'')<>'' AND aab001<10000000 ORDER BY atc900 DESC LIMIT 1) t""")
    for a97, tc, p, nm_, idc in [(A97E1, TC_EQ1, P_EQ1, N1, ID1),
                                 (A97E2, TC_EQ2, P_EQ2, N2, ID2)]:
        pg1(f"""INSERT INTO aa97 (aaa970, atc900, aac001, aaa030, aaa100, aaa110, aaa120, aaa130,
              aae001, aaa301_1, aaa302_1, aaa303_1, aaa305_1, aac003, aac002, atb90s_dw, atb90s_gr)
              VALUES ({a97}, {tc}, {p}, {AA03H}, '{D}', '{D}', '{D}', '{D}',
              {Y}, 3200, 3200, 5000, 3000, '{nm_}', '{idc}', '12', '8')""")
    return {"aa97": int(pg1(f"SELECT count(*) FROM aa97 WHERE aaa970 IN ({A97E1},{A97E2})")),
            "tc90": int(pg1(f"SELECT count(*) FROM tc90 WHERE atc900 IN ({TC_EQ1},{TC_EQ2})"))}

def s_cleanup():
    for sql in [
        f"DELETE FROM aa97 WHERE aaa970 IN ({A97E1},{A97E2}) OR (aae001={Y} AND aaa030={AA03H})",
        f"DELETE FROM tc90 WHERE atc900 IN ({TC_EQ1},{TC_EQ2})",
        f"DELETE FROM ab01 WHERE aab001={UNIT}",
        f"DELETE FROM tb93 WHERE atb930={UNIT}",
        f"DELETE FROM aa03 WHERE aaa030={AA03H}",
    ]:
        try:
            pg1(sql)
        except Exception as e:
            print("cleanup:", str(e)[:100])

def s_chain():
    from playwright.sync_api import sync_playwright
    fx = s_fixtures()
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        pg = b.new_context(viewport={"width": 1780, "height": 1150}).new_page()
        pg.on("response", lambda r: out.__setitem__("wire500", out["wire500"] + 1) if r.status >= 500 else None)
        out["audit0"] = int(pg1("SELECT count(*) FROM wb_audit_log"))

        pg.goto(NEW + "/?tab=jishu", wait_until="networkidle", timeout=60000)
        pg.wait_for_timeout(2500)
        step("S0_jishu_init", pg.locator("#tab-hd").count() > 0, {"fx": fx, "page": "jishu"})

        jishu = pg.locator(".page").first

        def pick_select(scope, idx, text):
            # 下拉 teleport 到 body——选项须从 pg 根查(W6 pick_select :227 同款·实弹课:
            # scope(.page) 起查=teleport 面外恒空 30s 超时)
            sel = scope.locator(".el-select").nth(idx)
            sel.click(); pg.wait_for_timeout(500)
            sel.locator("input").first.fill(text, force=True); pg.wait_for_timeout(700)
            pg.locator(".el-select-dropdown:visible .el-select-dropdown__item") \
                .filter(has_text=text).last.click(); pg.wait_for_timeout(400)

        pick_select(jishu, 0, "275等值探针户头")
        pick_select(jishu, 1, D)
        hd = pg.locator("#pane-hd")

        def run_hd(label):
            hd.locator(".el-radio-button", has_text=label).first.click()
            pg.wait_for_timeout(400)
            hd.locator("button", has_text="核对").first.click()
            end = time.time() + 25
            while time.time() < end:
                if pg.locator("button.is-loading").count() == 0:
                    pg.wait_for_timeout(300)
                    if pg.locator("button.is-loading").count() == 0:
                        break
                pg.wait_for_timeout(200)
            pg.wait_for_timeout(400)

        # S1 公积金核对(等值 CASE 双支鉴别)
        run_hd("公积金")
        e1 = pg1(f"SELECT aae214_3||'|'||abp00c::text||'|'||abp00d::text||'|'||atc90w "
                 f"FROM aa97 WHERE aaa970={A97E1}").split("|")
        e2 = pg1(f"SELECT aae214_3||'|'||aaa303::text||'|'||abp00c::text "
                 f"FROM aa97 WHERE aaa970={A97E2}").split("|")
        ok1 = e1[0] == "0" and num(e1[1]) == 400.0 and num(e1[2]) == 600.0
        ok2 = e2[0] == "3" and num(e2[1]) == 5100.0 and num(e2[2]) == 400.0
        out["pg_evidence"].append({"leg": "S1_gjj_eq", "eq1": e1, "eq2": e2})
        step("S1_gjj_eq_case", ok1 and ok2,
             {"eq1": "|".join(e1), "eq2": "|".join(e2),
              "verdict": "公积金等值 CASE 双支(PG rainbow_rcpq·jishu.js hd 公积金→Jishu5Cases.gjjHedui "
                         ":188 compareTo CASE): 等值形'0'+ABP00C/D 400/600·变化形'3'+AAA303←TC90 5100"})

        # S2 工伤核对(恒'3'定谳)
        run_hd("工伤")
        h1 = pg1(f"SELECT aae214_4||'|'||aaa305::text||'|'||atc90pb FROM aa97 WHERE aaa970={A97E1}").split("|")
        h2 = pg1(f"SELECT aae214_4||'|'||aaa305::text FROM aa97 WHERE aaa970={A97E2}").split("|")
        okg = h1[0] == "3" and h2[0] == "3" and h1[2] == "0"
        out["pg_evidence"].append({"leg": "S2_gs_eq", "eq1": h1, "eq2": h2})
        step("S2_gs_heng3", okg,
             {"eq1": "|".join(h1), "eq2": "|".join(h2),
              "verdict": "工伤恒'3'(等值形也'3'=274 对照表行1 勘正双侧实证·gsHedui/gsUpdate :261 "
                         "无条件'3'忠实)+atc90pb='0' 合格支判别"})

        # S3 复跑幂等
        run_hd("公积金")
        e1b = pg1(f"SELECT aae214_3||'|'||abp00c::text FROM aa97 WHERE aaa970={A97E1}").split("|")
        out["pg_evidence"].append({"leg": "S3_rerun", "eq1": e1b})
        step("S3_rerun_idempotent", e1b[0] == "0" and num(e1b[1]) == 400.0,
             {"eq1": "|".join(e1b), "verdict": "复跑幂等同值"})

        # S4 AFTER 快照(norm 增面对照面)
        AFTER = {}
        for tag, a97 in (("eq1", A97E1), ("eq2", A97E2)):
            r = pg1(f"SELECT row_to_json(t)::text FROM (SELECT * FROM aa97 WHERE aaa970={a97}) t")
            AFTER[f"aa97_{tag}"] = json.loads(r) if r else None
        for tag, tc in (("eq1", TC_EQ1), ("eq2", TC_EQ2)):
            r = pg1(f"SELECT row_to_json(t)::text FROM (SELECT * FROM tc90 WHERE atc900={tc}) t")
            AFTER[f"tc90_{tag}"] = json.loads(r) if r else None
        json.dump(AFTER, open(W + "/pg_after_w6_eq.json", "w"), ensure_ascii=False, indent=1)
        out["audit1"] = int(pg1("SELECT count(*) FROM wb_audit_log"))
        b.close()

    # S5 清场+零残留
    s_cleanup()
    resid = {"aa97": int(pg1(f"SELECT count(*) FROM aa97 WHERE aaa970 IN ({A97E1},{A97E2}) OR (aae001={Y} AND aaa030={AA03H})")),
             "tc90": int(pg1(f"SELECT count(*) FROM tc90 WHERE atc900 IN ({TC_EQ1},{TC_EQ2})")),
             "ab01": int(pg1(f"SELECT count(*) FROM ab01 WHERE aab001={UNIT}")),
             "tb93": int(pg1(f"SELECT count(*) FROM tb93 WHERE atb930={UNIT}")),
             "aa03": int(pg1(f"SELECT count(*) FROM aa03 WHERE aaa030={AA03H}"))}
    step("S5_final", all(v == 0 for v in resid.values()),
         dict(resid, audit_delta=out["audit1"] - out["audit0"], wire500=out["wire500"],
              verdict="终态清场+零残留(PG rainbow_rcpq)·audit 留痕在册(/proc 覆盖)"))

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "both"
    if which in ("both", "o"):
        o_chain()
    if which in ("both", "s"):
        s_chain()
    print("VERDICT PASS", len([s for s in out["steps"] if s["ok"]]), "/", len(out["steps"]), flush=True)
