#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe_ddcp281_p14.py — 281 批实弹补全: P1 生成可结算单元 + P4 更新工资发放年月 双侧逐列对照
(281 单 §四.1「P1/P4/P6/P7 四写键实弹」——主 probe_ddcp281.py 已覆 P6/P7=PRC_工资提交_批量
 run14/15 29 PASS·本件补 P1/P4 两键·ddcp275_eq 独立搭车探针形制)

通道: 新端 localhost:8080/proc/PKG_费用结算.PRC_生成可结算单元|PRC_更新工资发放年月
      (TdSettleMisc.shengChengKesuandanuan :461-485 / gengxinFafangNianyue :488-506)
      + 旧端 8091 replay(REQ-UTIL-procedureService-Q·proName 前导空格逐字 cont.js:73/:245)
旧源(user_source 亲读 DbFeiyong281·体 :3201-:3346/:3347-:3378·PKG_费用结算 BODY INVALID
  在案铁律1: 运行时证据=本探针 O 链实拍+060 批考据源实锤 TdSettleMisc:444 注记):
  P1: 门1 TC93 未确认拒(:3213-3224)→门2 已提交财务拒(:3225-3236)→经办人 SELECT INTO 拒
      (:3237-3247)→结算单元 TB93+AB01 拒(:3248-3271)→银行同步 UPDATE TC93 join TC90
      (:3273-3283)→DELETE TC8M(:3284-3287)→聚合 INSERT(SUBSTR(BBB002,1,2)||'000' GROUP BY
      :3288-3321·DUP→UPDATE :3323-3340)
  P4: FOR UPDATE TC93 SET AAE001(:3361-3368)+UPDATE TC8M SET ATC8G7(:3369-3373)·无门
夹具(双侧同构·1e9 段键域+209912 隔离月·批始重入自清+批尾清场 251 课):
  ab01(UNIT)+tb93(TB95/UNIT)+tc90(TC90H·bbb002='FT1000'/bbb001='000')+tc93×2(T93A/B·
  初始 bbb002='ZZ9000' 证同步改写·atc93c=100.5/200.25)+tc8m PRE 行(T8M_PRE·bbb002='ZZ000'
  证 DELETE 腿)。P1 后预期: tc8m 单组行 bbb002='FT000'·atc8m1=2·atc8m2=300.75·isempty=2。
序列地板(seq_offset 恒行·255 preflight 自愈范式): PG seq_tc8m_atc8m0 37705<1e7 →
  preflight RESTART 10000000(P1 生成行落保留域=可清场; Oracle 侧原序列域照旧=捕获键清除)。
输出: work/ddcp281/probe_281_p14_runN.log + pg_after_281_p14.json + ora_after_281_p14.json
"""
import hashlib, json, os, re, subprocess, sys, urllib.request, urllib.parse, urllib.error

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ddcp257_norm import compare_rows

NEW = "http://localhost:8080"
OLD = "http://localhost:8091/rcpq"
W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp281"
CJ2 = os.environ.get("COOKIE2", W + "/cj_8091_281.txt")
CJ0 = os.environ.get("COOKIE", "/home/ubuntu/github/rainbowpq/work/cj_8091_263.txt")
OJ = "/home/ubuntu/github/rainbowpq/src/main/webapp/WEB-INF/lib/ojdbc14.jar"
DB = "/home/ubuntu/github/rainbow-rcpq/scripts/db"

P1_OLD = " PKG_费用结算.PRC_生成可结算单元"   # 前导空格逐字(旧 cont.js:73)
P4_OLD = " PKG_费用结算.PRC_更新工资发放年月"  # 前导空格逐字(旧 cont.js:245)
P1_NEW, P4_NEW = P1_OLD.strip(), P4_OLD.strip()

UNIT, TB95, TC90H, AA03H = 109920001, 109940001, 109950001, 209951  # aaa030 numeric(6,0)→六位夹具值
TC90H2 = 109950002  # UK_TC93_PART=(ATC931,ATB930,ATC937,ATC900) user_cons_columns 实查→
                    # tc93 两行须异 atc900·两 tc90 行同 bbb002 保单组聚合
T93A, T93B, P93A, P93B = 109960001, 109960002, 109980001, 109980002
T8M_PRE = 109990001
YM, YM2 = "209912", "209913"
SEQ_FLOOR = 10000000
NB = "281P14探针单元"
TC93_JUDGE = ["atc930", "atb900", "atc900", "atb930", "atb931", "aac001", "aae214",
              "atc937", "atc931", "bbb002", "bbb001", "atc93c", "aae001"]
TC8M_JUDGE = ["atb930", "atb931", "aab001", "aab004", "aaa030", "aaa031", "bbb002",
              "atc8m1", "atc8m2", "isempty", "atc931", "atc937", "atc8g7",
              "atc8m3", "atc8m4", "atc8m5", "aae011", "aae017", "aae019", "aae020", "aae022"]
# 豁免(验收标准1: 序列+时间): atc8m0/baz002(双侧序列域不同·PG preflight 后=1e7+·ORA 原域)
#                            aae036(SYSDATE/now())
AUDIT_BASE = [None]
_COLSH = {}

# ---------- ORA 助手(281 主探针同源) ----------
def ora(sql, raw=False):
    r = subprocess.run(["java", "-cp", ".:" + OJ, "DdcpExec257", sql],
                       capture_output=True, text=True, cwd=DB, timeout=180)
    if "ERROR" in r.stdout:
        raise RuntimeError("ORA FAIL: " + r.stdout[:300])
    lines = [ln for ln in r.stdout.splitlines() if ln and not ln.startswith("OK query")]
    return lines if raw else "\n".join(lines).strip()

def ora_cols(table):
    if table not in _COLSH:
        r = ora(f"SELECT column_name||' '||data_type FROM user_tab_columns "
                f"WHERE table_name='{table.upper()}' ORDER BY column_id")
        _COLSH[table] = [(ln.split()[0], ln.split()[1]) for ln in r.splitlines() if ln]
    return _COLSH[table]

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

def ora_sel(cols, where):
    lines = ora("SELECT " + "||chr(9)||".join(f"NVL(TO_CHAR({c}),'~N~')" for c in cols) +
                f" FROM {where}", raw=True)
    if not lines or not lines[0]:
        return None
    vals = lines[0].split("\t")
    return {c.lower(): (None if v == "~N~" else v) for c, v in zip(cols, vals)}

# ---------- PG 助手(psql 全分离短选项形) ----------
_PGENV = {"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"}

def pg(sql, fetch=False):
    args = ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq"]
    if fetch:
        args += ["-t", "-A", "-F", "\t", "-c", sql]
    else:
        args += ["-c", sql]
    r = subprocess.run(args, capture_output=True, text=True, env=_PGENV, timeout=60)
    if r.returncode != 0:
        raise RuntimeError("PG FAIL: " + ((r.stderr or "") + (r.stdout or ""))[:300])
    if not fetch:
        return None
    return [ln for ln in (r.stdout or "").splitlines() if ln != ""]

def pg_scalar(sql):
    lines = pg(sql, fetch=True)
    return lines[0] if lines else None

def pg_sel(cols, where):
    sel = "||chr(9)||".join(f"COALESCE({c}::text,'~N~')" for c in cols)
    lines = pg(f"SELECT {sel} FROM {where}", fetch=True)
    if not lines or not lines[0]:
        return None
    vals = lines[0].split("\t")
    return {c.lower(): (None if v == "~N~" else v) for c, v in zip(cols, vals)}

# ---------- 新端 /proc ----------
def newproc(name, body):
    req = urllib.request.Request(NEW + "/proc/" + urllib.parse.quote(name, safe=""),
        data=json.dumps(body, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read().decode())
        except Exception:
            return e.code, {}

# ---------- 8091 重放(主探针同源) ----------
_ALNUM = frozenset("0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")

def js_escape(s):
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

def cookie():
    for fn in (CJ2, CJ0):
        if os.path.exists(fn):
            for ln in open(fn):
                if "JSESSIONID" in ln and not ln.startswith("#"):
                    return ln.strip().split("\t")[-1]
    return None

def oldpost(url, body, timeout=120):
    req = urllib.request.Request(url, data=body.encode("utf-8"), headers={
        "Content-Type": "text/plain", "ajaxRequest": "true",
        "digest": hashlib.sha1(js_escape(body).lower().encode()).hexdigest(),
        "Cookie": "JSESSIONID=" + str(cookie())})
    try:
        r = urllib.request.urlopen(req, timeout=timeout)
        return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")

def _unwrap(txt, st):
    t = txt.strip()
    if not t:
        return {"RAW": "", "status": st}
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
        d["appCode"] = int(m.group(1))
    m = re.search(r'"errMsg"\s*:\s*"([^"]*)"', t)
    if m:
        d["errMsg"] = m.group(1)
    return d

def oldproc(pro_name, para_in):
    dc = {"header": {"ajaxRequest": True}, "body": {"dataStores": {}, "parameters": {
        "pojo.interaction": "REQ-UTIL-procedureService-Q", "synCount": "false",
        "proName": pro_name, "paraIn": para_in, "paraOutType": []}}}
    st, txt = oldpost(OLD + "/ria_pojo.do?method=action",
                      json.dumps(dc, ensure_ascii=False, separators=(",", ":")))
    return _unwrap(txt, st)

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

def fetch_u11():
    try:
        req = urllib.request.Request(OLD + "/lemis/pages/index.jsp",
            headers={"Cookie": "JSESSIONID=" + str(cookie())})
        body = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
        m = re.search(r'userunit_aae011 = "([^"]*)"', body)
        return m.group(1) if m else ""
    except Exception:
        return ""

# ---------- 步进 ----------
out = {"steps": [], "cmp": []}
def step(name, ok, detail):
    out["steps"].append({"step": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + " :: " + json.dumps(detail, ensure_ascii=False)[:420], flush=True)
    json.dump(out, open(W + "/probe_281_p14_state.json", "w"), ensure_ascii=False, indent=1)
    if not ok:
        raise SystemExit(f"FAIL-FAST @ {name}")

# ---------- PG 夹具 ----------
def pg_clean_all():
    # Z0 谓词升格(282 验收防复发·单 283 T1): 域段 ∪ 夹具标签 atb931 LIKE '281%'
    # ——标签谓词锚住 proc 发号跨轮新行(ORA 侧原域逐轮递变·单值锚钉不住 37549→37550→…课)
    pg(f"DELETE FROM tc8m WHERE atc8m0={T8M_PRE} OR atc8m0>={SEQ_FLOOR} OR atb931 LIKE '281%'")
    pg(f"DELETE FROM tc93 WHERE atc930 IN ({T93A},{T93B})")
    pg(f"DELETE FROM tc90 WHERE atc900 IN ({TC90H},{TC90H2})")
    pg(f"DELETE FROM tb93 WHERE atb900={TB95}")
    pg(f"DELETE FROM ab01 WHERE aab001={UNIT}")

def pg_fixtures():
    pg(f"""INSERT INTO ab01 SELECT (jsonb_populate_record(NULL::ab01, to_jsonb(t)||
          '{{"aab001":{UNIT},"aab004":"{NB}","aaa030":{AA03H},"aaa031":"{NB}"}}'::jsonb)).*
          FROM (SELECT * FROM ab01 WHERE aab001<10000000 AND aab004 IS NOT NULL ORDER BY aab001 DESC LIMIT 1) t""")
    pg(f"INSERT INTO tb93 (atb900, atb930, aab001, atb931, atb90y) VALUES ({TB95}, {UNIT}, {UNIT}, '{NB}', '1')")
    for tc90k in (TC90H, TC90H2):
        pg(f"""INSERT INTO tc90 SELECT (jsonb_populate_record(NULL::tc90, to_jsonb(t)||
            '{{"atc900":{tc90k},"aab001":{UNIT},"atb900":{TB95},"atb930":{UNIT},"atb931":"{NB}",
            "bbb002":"FT1000","bbb001":"000","atb90r":"3"}}'::jsonb)).*
            FROM (SELECT * FROM tc90 WHERE atb90r='3' AND atc905 IS NOT NULL AND aab001<10000000 ORDER BY atc900 DESC LIMIT 1) t""")
    for t93, p93, nm, c, tc90k in ((T93A, P93A, "281P14探针甲", 100.5, TC90H),
                                   (T93B, P93B, "281P14探针乙", 200.25, TC90H2)):
        pg(f"""INSERT INTO tc93 SELECT (jsonb_populate_record(NULL::tc93, to_jsonb(t)||
            '{{"atc930":{t93},"atc900":{tc90k},"atb900":{TB95},"atb930":{UNIT},"atb931":"{NB}",
            "aac001":{p93},"aac003":"{nm}","aae214":"1","atc931":209912,"atc937":"1",
            "bbb002":"ZZ9000","bbb001":"999","atc93c":{c},"aae001":null}}'::jsonb)).*
            FROM (SELECT * FROM tc93 WHERE aac001 IS NOT NULL AND aab001<10000000 ORDER BY atc930 DESC LIMIT 1) t""")
    # tc8m PRE 行(证 P1 DELETE 腿): bbb002='ZZ000' 异于生成组 'FT000'(UK 四列防撞)
    pg(f"""INSERT INTO tc8m (atc8m0, baz002, atb930, atb931, aab001, aab004, aaa030, aaa031,
        bbb002, atc931, atc937, atc8g7, isempty, atc8m1, atc8m2, atc8m3, atc8m4, atc8m5)
        VALUES ({T8M_PRE}, 109990002, {UNIT}, '{NB}', {UNIT}, '{NB}', {AA03H}, '{NB}',
        'ZZ000', {YM}, '1', {YM}, 0, 1, 0, '0', '0', 0)""")

# ---------- ORA 夹具 ----------
def ora_clean_all():
    # Z0 谓词升格(282 验收防复发·单 283 T1): 域段 ∪ 夹具标签——P1 生成行 atb931=NB('281P14探针单元')
    # 随 tb93 联动带标签, LIKE '281%' 锚住跨轮原域新行(指导方宽谓词复扫同形)
    ora(f"DELETE FROM tc8m WHERE atc8m0={T8M_PRE} OR atc8m0 BETWEEN {SEQ_FLOOR} AND 10999999 OR atb931 LIKE '281%'")
    ora(f"DELETE FROM tc93 WHERE atc930 IN ({T93A},{T93B})")
    ora(f"DELETE FROM tc90 WHERE atc900 IN ({TC90H},{TC90H2})")
    ora(f"DELETE FROM tb93 WHERE atb900={TB95}")
    ora(f"DELETE FROM ab01 WHERE aab001={UNIT}")

def ora_fixtures():
    insert_copy("ab01", "aab001=2239", {"aab001": UNIT, "aab004": NB, "aaa030": AA03H, "aaa031": NB})
    ora(f"INSERT INTO tb93 (atb900, atb930, aab001, atb931, atb90y) VALUES ({TB95}, {UNIT}, {UNIT}, '{NB}', '1')")
    for tc90k in (TC90H, TC90H2):
        insert_copy("tc90", f"atc900=(SELECT atc900 FROM (SELECT atc900 FROM tc90 WHERE atb90r='3' "
                    f"AND atc905 IS NOT NULL AND aab001<10000000 ORDER BY atc900 DESC) WHERE ROWNUM=1)",
                    {"atc900": tc90k, "aab001": UNIT, "atb900": TB95, "atb930": UNIT, "atb931": NB,
                     "bbb002": "FT1000", "bbb001": "000"})
    for t93, p93, nm, c, tc90k in ((T93A, P93A, "281P14探针甲", 100.5, TC90H),
                                   (T93B, P93B, "281P14探针乙", 200.25, TC90H2)):
        insert_copy("tc93", "atc930=(SELECT atc930 FROM (SELECT atc930 FROM tc93 WHERE aac001 IS NOT NULL "
                    "AND aab001<10000000 ORDER BY atc930 DESC) WHERE ROWNUM=1)",
                    {"atc930": t93, "atc900": tc90k, "atb900": TB95, "atb930": UNIT, "atb931": NB,
                     "aac001": p93, "aac003": nm, "aae214": "1", "atc931": 209912, "atc937": "1",
                     "bbb002": "ZZ9000", "bbb001": "999", "atc93c": c, "aae001": lambda: "NULL"})
    ora(f"""INSERT INTO tc8m (atc8m0, baz002, atb930, atb931, aab001, aab004, aaa030, aaa031,
        bbb002, atc931, atc937, atc8g7, isempty, atc8m1, atc8m2, atc8m3, atc8m4, atc8m5)
        VALUES ({T8M_PRE}, 109990002, {UNIT}, '{NB}', {UNIT}, '{NB}', {AA03H}, '{NB}',
        'ZZ000', {YM}, '1', {YM}, 0, 1, 0, '0', '0', 0)""")

# ---------- 逐列对照 ----------
def dump_state():
    st = {"tc8m_gen": pg_sel(TC8M_JUDGE, f"tc8m WHERE atb930={UNIT} AND atc931={YM} AND atc937='1' AND bbb002='FT000'"),
          "tc93_a": pg_sel(TC93_JUDGE, f"tc93 WHERE atc930={T93A}"),
          "tc93_b": pg_sel(TC93_JUDGE, f"tc93 WHERE atc930={T93B}")}
    json.dump(st, open(W + "/pg_after_281_p14.json", "w"), ensure_ascii=False, indent=1)
    return st

def dump_state_ora():
    st = {"tc8m_gen": ora_sel(TC8M_JUDGE, f"tc8m WHERE atb930={UNIT} AND atc931={YM} AND atc937='1' AND bbb002='FT000'"),
          "tc93_a": ora_sel(TC93_JUDGE, f"tc93 WHERE atc930={T93A}"),
          "tc93_b": ora_sel(TC93_JUDGE, f"tc93 WHERE atc930={T93B}")}
    json.dump(st, open(W + "/ora_after_281_p14.json", "w"), ensure_ascii=False, indent=1)
    return st

def cmp_chain(pgst, orast):
    for key in ("tc8m_gen", "tc93_a", "tc93_b"):
        a, b = pgst.get(key), orast.get(key)
        if a is None or b is None:
            step("T1_" + key, False, {"verdict": "ONE-SIDED", "pg": bool(a), "ora": bool(b)})
            continue
        judge = TC8M_JUDGE if key == "tc8m_gen" else TC93_JUDGE
        r = compare_rows(a, b, pk_cols=[], calc_cols=judge)
        step("T1_" + key, r["ndiff"] == 0,
             {"rows": 1, "cols": len(judge), "verdicts": [v for v in r["verdicts"] if v["verdict"] != "same"]})

def final_clean():
    pg_clean_all()
    ora_clean_all()
    np_ = int(pg_scalar(f"SELECT count(*) FROM tc8m WHERE atc8m0={T8M_PRE} OR atc8m0>={SEQ_FLOOR} OR atb931 LIKE '281%'") or "0") \
        + int(pg_scalar(f"SELECT count(*) FROM tc93 WHERE atc930 IN ({T93A},{T93B})") or "0") \
        + int(pg_scalar(f"SELECT count(*) FROM tc90 WHERE atc900 IN ({TC90H},{TC90H2})") or "0") \
        + int(pg_scalar(f"SELECT count(*) FROM tb93 WHERE atb900={TB95}") or "0") \
        + int(pg_scalar(f"SELECT count(*) FROM ab01 WHERE aab001={UNIT}") or "0")
    no_ = int(ora(f"SELECT count(*) FROM tc8m WHERE atc8m0={T8M_PRE} OR atc8m0 BETWEEN {SEQ_FLOOR} AND 10999999 OR atb931 LIKE '281%'") or "0") \
        + int(ora(f"SELECT count(*) FROM tc93 WHERE atc930 IN ({T93A},{T93B})") or "0") \
        + int(ora(f"SELECT count(*) FROM tc90 WHERE atc900 IN ({TC90H},{TC90H2})") or "0") \
        + int(ora(f"SELECT count(*) FROM tb93 WHERE atb900={TB95}") or "0") \
        + int(ora(f"SELECT count(*) FROM ab01 WHERE aab001={UNIT}") or "0")
    step("Z0_final_clean", np_ == 0 and no_ == 0, {"pg_residue": np_, "ora_residue": no_})

# ---------- S 链(新端) ----------
def s_chain(u11):
    body = {"aae002": YM, "atb930": str(UNIT), "atc937": "1", "atc8g7": YM, "aae011": u11}
    # SP0a 序列地板(255 preflight 自愈范式): <1e7 → RESTART 1e7(保留域·可清场)
    # 重入态(floor 已≥1e7)不 assert mx——前次 FAIL-FAST 产行(255 课)由 SP0b 自清兜底
    floor = int(pg_scalar("SELECT last_value FROM seq_tc8m_atc8m0") or "0")
    mx = int(pg_scalar("SELECT coalesce(max(atc8m0),0) FROM tc8m") or "0")
    if floor < SEQ_FLOOR:
        assert mx < SEQ_FLOOR, f"tc8m 现网 max {mx} 已越 1e7·地板抬升前提不成立"
        pg(f"ALTER SEQUENCE seq_tc8m_atc8m0 RESTART WITH {SEQ_FLOOR}")
        floor2 = int(pg_scalar("SELECT last_value FROM seq_tc8m_atc8m0") or "0")
    else:
        floor2 = floor
    step("SP0a_seq_floor", floor2 >= SEQ_FLOOR and (floor >= SEQ_FLOOR or mx < SEQ_FLOOR),
         {"floor_before": floor, "floor_after": floor2, "tc8m_max": mx,
          "verdict": "seq_tc8m_atc8m0 37705<1e7 → RESTART 1e7(seq_offset 恒行·P1 生成行落保留域=可清场)"
                     + ("·重入态 mx=前次 FAIL-FAST 产行·SP0b 自清" if floor >= SEQ_FLOOR and mx >= SEQ_FLOOR else "")})
    pg_clean_all()
    step("SP0b_clean", True, {"verdict": "批始重入自清(1e9/1e7 保留域谓词禁业务值匹配·251 课)"})
    pg_fixtures()
    n93 = int(pg_scalar(f"SELECT count(*) FROM tc93 WHERE atc931={YM} AND atb930={UNIT} AND aae214='1'") or "0")
    pre = int(pg_scalar(f"SELECT count(*) FROM tc8m WHERE atc8m0={T8M_PRE}") or "0")
    step("SP0c_fixtures", n93 == 2 and pre == 1,
         {"tc93_confirmed": n93, "tc8m_pre": pre,
          "verdict": "夹具族: ab01+tb93+tc90(bbb002=FT1000/bbb001=000)+tc93×2(初始 ZZ9000/999·atc93c=100.5/200.25)+tc8m PRE(ZZ000)"})
    AUDIT_BASE[0] = int(pg_scalar("SELECT count(*) FROM wb_audit_log WHERE action LIKE 'proc:%费用结算%'") or "0")
    # SP1 门1: 该月费用清单未确认(209911 无 tc93)
    st, r1 = newproc(P1_NEW, dict(body, aae002="209911"))
    step("SP1_gate1_reject", st == 200 and r1.get("appCode") == -1
         and "费用清单未确认" in str(r1.get("errMsg", "")),
         {"resp": {"appCode": r1.get("appCode"), "errMsg": r1.get("errMsg")},
          "verdict": "user_source :3213-:3224 门1 拒同形(appCode=-1·文案透出)"})
    # SP2 P1 成功: DELETE PRE+银行同步+聚合 INSERT
    st, r2 = newproc(P1_NEW, body)
    gen = pg_sel(TC8M_JUDGE, f"tc8m WHERE atb930={UNIT} AND atc931={YM} AND atc937='1' AND bbb002='FT000'")
    gen0 = pg_scalar(f"SELECT atc8m0 FROM tc8m WHERE atb930={UNIT} AND atc931={YM} AND atc937='1' AND bbb002='FT000'")
    pre_gone = int(pg_scalar(f"SELECT count(*) FROM tc8m WHERE atc8m0={T8M_PRE}") or "0")
    sync = pg("SELECT bbb002||'/'||bbb001 FROM tc93 WHERE atc930 IN (%d,%d)" % (T93A, T93B), fetch=True)
    ok2 = (st == 200 and r2.get("appCode") == 1 and pre_gone == 0 and gen is not None
           and gen0 is not None and int(gen0) >= SEQ_FLOOR
           and gen["atc8m1"] == "2" and norm_dec(gen["atc8m2"]) == norm_dec("300.75")
           and gen["isempty"] == "2" and gen["atc8m3"] == "0" and gen["atc8m4"] == "0"
           and gen["atc8m5"] == "0" and gen["atc8g7"] == YM
           and sync == ["FT1000/000", "FT1000/000"]
           and (gen["aae011"] or "") == u11)
    step("SP2_p1_generate", ok2,
         {"resp": {"appCode": r2.get("appCode"), "errMsg": r2.get("errMsg")},
          "gen": gen, "gen_atc8m0": gen0, "pre_gone": pre_gone, "tc93_sync": sync,
          "verdict": "DELETE PRE 行+tc93 银行同步(ZZ9000→FT1000/999→000)+单组 FT000 生成"
                     "(atc8m1=2·atc8m2=300.75·isempty=2·atc8m0>=1e7 序列地板证·经办=U11)"})
    gen0 = int(gen0)
    # SP3 门2: 已提交财务拒(atc8m3 临时置'1')
    pg(f"UPDATE tc8m SET atc8m3='1' WHERE atc8m0={gen0}")
    st, r3 = newproc(P1_NEW, body)
    step("SP3_gate2_reject", st == 200 and r3.get("appCode") == -1
         and "该月已提交财务" in str(r3.get("errMsg", "")),
         {"resp": {"appCode": r3.get("appCode"), "errMsg": r3.get("errMsg")},
          "verdict": "user_source :3225-:3236 门2 拒同形(ATC8M3>='1' 字符串比较)"})
    pg(f"UPDATE tc8m SET atc8m3='0' WHERE atc8m0={gen0}")
    # SP4 P4: TC93.AAE001 连带改写+TC8M.ATC8G7
    st, r4 = newproc(P4_NEW, dict(body, atc8g7=YM2))
    a1 = pg(f"SELECT coalesce(aae001::text,'~N~') FROM tc93 WHERE atc930 IN ({T93A},{T93B}) ORDER BY atc930", fetch=True)
    g7 = pg_scalar(f"SELECT atc8g7::text FROM tc8m WHERE atc8m0={gen0}")
    step("SP4_p4_update", st == 200 and r4.get("appCode") == 1 and a1 == [YM2, YM2] and g7 == YM2,
         {"resp": {"appCode": r4.get("appCode")}, "tc93_aae001": a1, "tc8m_atc8g7": g7,
          "verdict": "user_source :3361-:3373 两 UPDATE 同形(TC93 AAE001 连带改写+TC8M ATC8G7·无门)"})
    # SP5 audit
    ad = int(pg_scalar("SELECT count(*) FROM wb_audit_log WHERE action LIKE 'proc:%费用结算%'") or "0") - AUDIT_BASE[0]
    step("SP5_audit_delta", ad == 4, {"audit_delta": int(ad),
         "verdict": "proc 网关逐调留痕(SP1-SP4=4 次调用·拒支亦留痕)"})
    return dump_state()

# ---------- O 链(8091 重放) ----------
def o_chain(u11):
    para = [YM, str(UNIT), "1", YM, u11]  # cont.js:66-71 五参字符串形
    ora_clean_all()
    base = {t: int(ora(f"SELECT count(*) FROM {t} WHERE {w}") or "0")
            for t, w in (("tc93", f"atc930 IN ({T93A},{T93B})"),
                         ("tc90", f"atc900 IN ({TC90H},{TC90H2})"),
                         ("tb93", f"atb900={TB95}"),
                         ("ab01", f"aab001={UNIT}"),
                         ("tc8m", f"atc8m0={T8M_PRE}"))}
    step("OP0a_clean_baseline", all(v == 0 for v in base.values()),
         dict(base, verdict="夹具域生产行零钉板(批始重入自清后)"))
    ora_fixtures()
    n93 = int(ora(f"SELECT count(*) FROM tc93 WHERE atc931={YM} AND atb930={UNIT} AND aae214='1'") or "0")
    pre = int(ora(f"SELECT count(*) FROM tc8m WHERE atc8m0={T8M_PRE}") or "0")
    step("OP0b_fixtures", n93 == 2 and pre == 1,
         {"tc93_confirmed": n93, "tc8m_pre": pre, "verdict": "O 侧夹具族同构(insert_copy 抄真行)"})
    # OP1 门1 拒(209911) — err 支回包两态判据兼容(277 课): 500(PojoAction 组包炸)或 JSON -1
    r1 = oldproc(P1_OLD, ["209911", str(UNIT), "1", YM, u11])
    ok1 = (r1.get("status") == 500) or (str(r1.get("appCode")) == "-1"
           and "费用清单未确认" in str(r1.get("errMsg", "")))
    step("OP1_gate1_reject", ok1,
         {"resp": {k: r1.get(k) for k in ("status", "appCode", "errMsg", "RAW")},
          "verdict": "旧 err 支回包=A54 同族(500 文案不可达)或 JSON -1·两态判据兼容"})
    # OP2 P1 成功
    r2 = oldproc(P1_OLD, para)
    gen = ora_sel(TC8M_JUDGE, f"tc8m WHERE atb930={UNIT} AND atc931={YM} AND atc937='1' AND bbb002='FT000'")
    gen0 = ora(f"SELECT atc8m0 FROM tc8m WHERE atb930={UNIT} AND atc931={YM} AND atc937='1' AND bbb002='FT000'")
    pre_gone = int(ora(f"SELECT count(*) FROM tc8m WHERE atc8m0={T8M_PRE}") or "0")
    sync = ora(f"SELECT bbb002||'/'||bbb001 FROM tc93 WHERE atc930 IN ({T93A},{T93B}) ORDER BY atc930").splitlines()
    ok2 = (str(r2.get("appCode")) == "1" and pre_gone == 0 and gen is not None
           and gen0 and int(gen0) < SEQ_FLOOR
           and gen["atc8m1"] == "2" and norm_dec(gen["atc8m2"]) == norm_dec("300.75")
           and gen["isempty"] == "2" and gen["atc8m3"] == "0" and gen["atc8m4"] == "0"
           and gen["atc8m5"] == "0" and gen["atc8g7"] == YM
           and sync == ["FT1000/000", "FT1000/000"]
           and (gen["aae011"] or "") == u11)
    step("OP2_p1_generate", ok2,
         {"resp": {k: r2.get(k) for k in ("status", "appCode", "errMsg")},
          "gen": gen, "gen_atc8m0": gen0, "pre_gone": pre_gone, "tc93_sync": sync,
          "verdict": "旧 proc 运行时证据实拍(INVALID body 在案·运行时活性实证): "
                     "DELETE PRE+银行同步+FT000 聚合生成——atc8m0=旧侧原序列域(捕获键清除)"})
    gen0 = int(gen0)
    # OP3 门2 拒
    ora(f"UPDATE tc8m SET atc8m3='1' WHERE atc8m0={gen0}")
    r3 = oldproc(P1_OLD, para)
    ok3 = (r3.get("status") == 500) or (str(r3.get("appCode")) == "-1"
           and "该月已提交财务" in str(r3.get("errMsg", "")))
    step("OP3_gate2_reject", ok3,
         {"resp": {k: r3.get(k) for k in ("status", "appCode", "errMsg", "RAW")},
          "verdict": "旧门2 拒回包两态判据兼容"})
    ora(f"UPDATE tc8m SET atc8m3='0' WHERE atc8m0={gen0}")
    # OP4 P4
    r4 = oldproc(P4_OLD, [YM, str(UNIT), "1", YM2, u11])
    a1 = ora(f"SELECT nvl(to_char(aae001),'~N~') FROM tc93 WHERE atc930 IN ({T93A},{T93B}) ORDER BY atc930").splitlines()
    g7 = ora(f"SELECT nvl(to_char(atc8g7),'~N~') FROM tc8m WHERE atc8m0={gen0}")
    ok4 = str(r4.get("appCode")) == "1" and a1 == [YM2, YM2] and g7 == YM2
    step("OP4_p4_update", ok4,
         {"resp": {k: r4.get(k) for k in ("status", "appCode")},
          "tc93_aae001": a1, "tc8m_atc8g7": g7,
          "verdict": "旧 P4 两 UPDATE 实拍(TC93 AAE001 连带改写+TC8M ATC8G7)"})
    return dump_state_ora()

def norm_dec(v):
    if v is None:
        return None
    try:
        from decimal import Decimal
        return Decimal(str(v)).normalize()
    except Exception:
        return v

# ---------- main ----------
def main():
    U11 = os.environ.get("U11", "") or fetch_u11()
    if not U11:
        app_login()
        U11 = fetch_u11()
    step("O00_session_user", U11 != "", {"aae011": U11,
         "verdict": "会话经办人 index.jsp 直抓(双侧同 U11=逐列对照前提)"})
    pgst = s_chain(U11)
    orast = o_chain(U11)
    cmp_chain(pgst, orast)
    final_clean()
    allok = all(s["ok"] for s in out["steps"])
    print("VERDICT " + ("PASS" if allok else "HAS-FAIL"), flush=True)
    json.dump(out, open(W + "/probe_281_p14_state.json", "w"), ensure_ascii=False, indent=1)
    sys.exit(0 if allok else 1)

if __name__ == "__main__":
    main()
