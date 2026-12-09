#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe_ddcp281.py — 281 批实弹: PKG_财务.PRC_工资提交_批量 五支 flag 双侧逐列对照
(I033-tddae 池④ P6/P7 底座·指导单 281 §四 验收标准 1/2: 四写键 VERDICT PASS 双侧落库
逐列对照+flag'1'/'2'/'3' 三支判据在册)

通道: 新端 localhost:8080/proc/{name} (Kotlin TdCaiwuGongziTijiaoProc·281 批移植)
      + 旧端 8091 重放(replay2 七律形状·REQ-UTIL-procedureService-Q·277 同源)
proc 签名(user_source 亲读双证 scripts/db/DbCaiwu281.java·体 :1251-:1376·BODY INVALID 在案
  铁律1 双轨: 081 双账活 B 档运行时证据 09册 :251+TC8M 库内 35681 行三态状态机):
  PRC_工资提交_批量 [PRM_TKEY 逗号串, PRM_FLAG '1'提交/'2'取消/'3'报盘/'4'发放确认/'5'取消发放,
  PRM_AAE011] OUT [PRM_CODE, PRM_MSG]
  语义要害(逐字对照 user_source; I033 册 ②.4「外层 WHEN」勘误候选→实文 :1296-:1298 行内块
  =跳行续行非中止): 头部 PRM_CODE:=DEF_OK 先置; REGEXP_SUBSTR('[^,]+') 拆串(空段剔除·纯空格
  段保留→numeric 转换炸吞行); '1' 支逐行 SELECT INTO 失败→E_EXCEPTION 行内块吞; ISEMPTY>0/
  ATC8M3>'1'(字符串比较)→文案 RETURN(此前行=部分提交·Oracle proc RETURN 不回滚); '2' 支
  ATC8M3>='2' 存在拒; '3' atc8m4='1'+atc8m5+1; '4' SET'2' WHERE '1'; '5' SET'1' WHERE '2';
  无 ELSE 越界 no-op 成功。mid-loop 拒=旧端部分提交→新端 err 不标 rollbackOnly 同构。

夹具(TC8M 8 行·双侧同构; NOT NULL 仅 atc8m0/atb930/atb931/aab001 双侧 information_schema/
user_tab_columns 实查一致): 1e9 段 atc8m0(现网 max 37690·seq 37705 实查=远离)+隔离月
atc931=209912+atc937='1':
  A=10991511 '0'/isempty=0   →flag'1' 成功 '0'→'1'(等值形入口)
  B=10991512 '0'/isempty=1   →flag'1' 拒「银行卡号不正确」(S1 部分提交点·A 先写)
  C=10991513 '2'/isempty=0   →flag'1' 拒「工资已发放」
  D=10991514 '2'             →flag'2' 拒「财务已办理」(S4 部分提交点·E 先写)
  E=10991515 '1'             →flag'2' 成功 '1'→'0'
  G=10991516 '1'/atc8m4='0'/atc8m5=0 →flag'3' 翻 atc8m4='1'+1 →flag'4' '2'+发放六件
  H=10991517 '2'             →flag'5' '2'→'1'
  F=(不插) atc8m0=10999999   →flag'1' 吞行(成功码·零写)
经办六件/发放六件双侧同 U11(8091 会话经办人·index.jsp 直抓)→逐列可对照(时间列 aae136/236 豁免)。

恒行: 凭据零字面量(SUITE_PASS 运行时抓); 删改前备份先行=自产夹具批始重入自清+批尾清场
(1e9 段谓词禁业务值匹配·251 课); 实弹只打 8091 隔离月; .60 dmp 窗口(01:30-03:30)外运行;
proc 批量过程先钉基线(夹具清洁断言); audit_delta=wb_audit_log 新端调用计数。
输出: work/ddcp281/probe_281_runN.log + pg_after_281.json + ora_after_281.json
"""
import hashlib, json, os, re, subprocess, sys, urllib.request, urllib.parse, urllib.error

NEW = "http://localhost:8080"
OLD = "http://localhost:8091/rcpq"
W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp281"
CJ2 = os.environ.get("COOKIE2", W + "/cj_8091_281.txt")
CJ0 = os.environ.get("COOKIE", "/home/ubuntu/github/rainbowpq/work/cj_8091_263.txt")
OJ = "/home/ubuntu/github/rainbowpq/src/main/webapp/WEB-INF/lib/ojdbc14.jar"
DB = "/home/ubuntu/github/rainbow-rcpq/scripts/db"
PROC = "PKG_财务.PRC_工资提交_批量"

U_ATB930 = 20991501
NB, NU = "281探针单元", "281探针单元"
A, B, C, D, E, G, H, F = (10991511, 10991512, 10991513, 10991514,
                          10991515, 10991516, 10991517, 10999999)
YM = "209912"
# 逐列对照集(时间列 aae136/aae236 豁免=验收标准 1)
CMP_COLS = ["atc8m3", "atc8m4", "atc8m5", "isempty", "bbb002", "atc8m1", "atc8m2",
            "aae111", "aae117", "aae119", "aae120", "aae122",
            "aae211", "aae217", "aae219", "aae220", "aae222"]
AUDIT_BASE = [None]

# ---------- ORA 助手(277 同源) ----------
def ora(sql, raw=False):
    r = subprocess.run(["java", "-cp", ".:" + OJ, "DdcpExec257", sql],
                       capture_output=True, text=True, cwd=DB, timeout=180)
    if "ERROR" in r.stdout:
        raise RuntimeError("ORA FAIL: " + r.stdout[:300])
    lines = [ln for ln in r.stdout.splitlines() if ln and not ln.startswith("OK query")]
    return lines if raw else "\n".join(lines).strip()

def ora_row(atc8m0):
    cols = CMP_COLS
    lines = ora("SELECT " + "||chr(9)||".join(f"NVL(TO_CHAR({c}),'~N~')" for c in cols) +
                f" FROM tc8m WHERE atc8m0={atc8m0}", raw=True)
    if not lines or not lines[0]:
        return None
    vals = lines[0].split("\t")
    return {c.lower(): (None if v == "~N~" else v) for c, v in zip(cols, vals)}

def ora_clean():
    # Z0 谓词升格(282 验收防复发·单 283 T1): 域段 ∪ 夹具标签 atb931 LIKE '281%'(NB='281探针单元')
    # ——自查: 主探针无 proc 发号 INSERT tc8m 路径(P6/P7 五支 flag 全 UPDATE·无跨轮 nextval 新行面),
    #   原域 10991500-10991999 谓词本自洽; 标签谓词为防御并轨(p14 同课 37550 残行教训)
    ora(f"DELETE FROM tc8m WHERE atc8m0 BETWEEN 10991500 AND 10991999 OR atb931 LIKE '281%'")

def ora_seed():
    # NOT NULL 四列具名+键域值; 经办/发放十二件 NULL 清底(对照面干净)
    # bbb002 逐行异值: UK_TC8M=(ATB930,BBB002,ATC931,ATC937)(user_cons_columns 实查)同单元月次下撞 UK
    rows = [
        (A, "0", 0, "01000", 3, 2100.0),
        (B, "0", 1, "02100", 2, 1500.0),
        (C, "2", 0, "03100", 4, 3600.0),
        (D, "2", 0, "04100", 5, 4200.0),
        (E, "1", 0, "05100", 6, 5100.0),
        (G, "1", 0, "06100", 7, 6600.0),
        (H, "2", 0, "07100", 8, 7500.0),
    ]
    for i, (k, m3, ie, b2, m1, m2) in enumerate(rows):
        ora(f"""INSERT INTO tc8m (atc8m0, baz002, atb930, atb931, aab001, aab004, aaa030, aaa031,
            bbb002, atc931, atc937, atc8g7, isempty, atc8m1, atc8m2, atc8m3, atc8m4, atc8m5)
            VALUES ({k}, {10991521 + i}, {U_ATB930}, '{NB}', 20991502, '{NU}', 209915, '{NB}',
            '{b2}', {YM}, '1', {YM}, {ie}, {m1},
            {m2}, '{m3}', '0', 0)""")

# ---------- PG 助手(psql CLI 全分离参数形·277 复合短选项课: -t -A -F -c 分离勿复合) ----------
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

def pg_clean():
    pg("DELETE FROM tc8m WHERE atc8m0 BETWEEN 10991500 AND 10991999 OR atb931 LIKE '281%'")

def pg_seed():
    # bbb002 逐行异值(UK_TC8M 四列·同 ora_seed)
    rows = [
        (A, "0", 0, "01000", 3, 2100.0),
        (B, "0", 1, "02100", 2, 1500.0),
        (C, "2", 0, "03100", 4, 3600.0),
        (D, "2", 0, "04100", 5, 4200.0),
        (E, "1", 0, "05100", 6, 5100.0),
        (G, "1", 0, "06100", 7, 6600.0),
        (H, "2", 0, "07100", 8, 7500.0),
    ]
    for i, (k, m3, ie, b2, m1, m2) in enumerate(rows):
        pg(f"""INSERT INTO tc8m (atc8m0, baz002, atb930, atb931, aab001, aab004, aaa030, aaa031,
            bbb002, atc931, atc937, atc8g7, isempty, atc8m1, atc8m2, atc8m3, atc8m4, atc8m5)
            VALUES ({k}, {10991521 + i}, {U_ATB930}, '{NB}', 20991502, '{NU}', 209915, '{NB}',
            '{b2}', {YM}, '1', {YM}, {ie}, {m1},
            {m2}, '{m3}', '0', 0)""")

def pg_row(atc8m0):
    sel = "||chr(9)||".join(f"COALESCE({c}::text,'~N~')" for c in CMP_COLS)
    lines = pg(f"SELECT {sel} FROM tc8m WHERE atc8m0={atc8m0}", fetch=True)
    if not lines or not lines[0]:
        return None
    vals = lines[0].split("\t")
    return {c.lower(): (None if v == "~N~" else v) for c, v in zip(CMP_COLS, vals)}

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

# ---------- 8091 重放(277 同源) ----------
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

def app_login():  # 277 同源: j_unieap_security_check.do+SUITE_PASS 运行时抓(凭据零字面量)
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

# ---------- 步进 ----------
out = {"steps": [], "cmp": []}
def step(name, ok, detail):
    out["steps"].append({"step": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + " :: " + json.dumps(detail, ensure_ascii=False)[:420], flush=True)
    json.dump(out, open(W + "/probe_281_state.json", "w"), ensure_ascii=False, indent=1)
    if not ok:
        raise SystemExit(f"FAIL-FAST @ {name}")

os.makedirs(W, exist_ok=True)

# ══ S 链(新端) ══
def s_chain(U11):
    step("S00_clean_pg", True, {"verdict": "批始重入自清(1e9 段谓词禁业务值匹配)"})
    pg_clean()
    n0 = int(pg_scalar("SELECT count(*) FROM tc8m WHERE atc8m0 BETWEEN 10991500 AND 10991999") or "0")
    step("S00b_clean_pg_ok", n0 == 0, {"residue": n0})
    pg_seed()
    AUDIT_BASE[0] = int(pg_scalar("SELECT count(*) FROM wb_audit_log WHERE action LIKE 'proc:%工资提交_批量%'") or "0")

    u = U11 or "jiaq"
    # S1 四行串(前导空格+尾逗号逐字对齐旧 doCont.js:317-319): A 处理→B 拒中断→当次回滚零落
    # (281 实弹翻案: 旧端 err 支=PojoAction 500+ProcedureService 回滚当次, run8 干净序列 A='0' 实锤)
    st, j = newproc(PROC, {"prmTkey": f" {A},{B},{C},{F},", "prmFlag": "1", "aae011": u})
    ra = pg_row(A)
    step("S1_flag1_rollback_on_reject",
         st == 200 and j.get("appCode") == -1 and "银行卡号不正确" in (j.get("errMsg") or "")
         and ra and ra["atc8m3"] == "0" and ra["aae111"] is None,
         {"resp": {k: j.get(k) for k in ("appCode", "errMsg")}, "A": {k: ra[k] for k in ("atc8m3", "aae111")},
          "verdict": "B 拒「银行卡号不正确」→当次回滚 A 不落('0'/经办 NULL)=与旧端 500+回滚落库面同构;"
                     "回包面差异=新端 errMsg 文案可见·旧端 500 静默(有意差异呈报)"})
    rc = pg_row(C)
    step("S1b_C_untouched", rc and rc["atc8m3"] == "2", {"C_atc8m3": rc["atc8m3"],
          "verdict": "B 拒后 C 未触=循环中止语义"})
    # S2 C 单行(已发放拒)
    st, j = newproc(PROC, {"prmTkey": f"{C},", "prmFlag": "1", "aae011": u})
    step("S2_flag1_paid_reject", j.get("appCode") == -1 and "工资已发放" in (j.get("errMsg") or ""),
         {"resp": {k: j.get(k) for k in ("appCode", "errMsg")}})
    # S3 F 单行(查行失败=行内块吞错·成功码零写)
    st, j = newproc(PROC, {"prmTkey": f"{F},", "prmFlag": "1", "aae011": u})
    nf = int(pg_scalar(f"SELECT count(*) FROM tc8m WHERE atc8m0={F}") or "0")
    step("S3_flag1_swallow_row", st == 200 and j.get("appCode") == 1 and nf == 0,
         {"resp": {k: j.get(k) for k in ("appCode", "errMsg")}, "F_rows": int(nf),
          "verdict": "E_EXCEPTION 行内块吞=PRM_CODE 头部 DEF_OK 成功码零写(:1296-1298 行内块非外层中止)"})
    # S4 flag'2' E 处理→D 拒→当次回滚(E 不落=与旧端 500+回滚同构)
    st, j = newproc(PROC, {"prmTkey": f" {E},{D},", "prmFlag": "2", "aae011": u})
    re_ = pg_row(E)
    step("S4_flag2_rollback_on_reject",
         j.get("appCode") == -1 and "财务已办理" in (j.get("errMsg") or "")
         and re_ and re_["atc8m3"] == "1" and re_["aae111"] is None,
         {"resp": {k: j.get(k) for k in ("appCode", "errMsg")}, "E": {k: re_[k] for k in ("atc8m3", "aae111")},
          "verdict": "D 拒→E UPDATE 回滚('1'/经办 NULL)=落库面同构"})
    # S5 D 单行(财务已办理拒)
    st, j = newproc(PROC, {"prmTkey": f"{D},", "prmFlag": "2", "aae011": u})
    step("S5_flag2_finished_reject", j.get("appCode") == -1 and "财务已办理" in (j.get("errMsg") or ""),
         {"resp": {k: j.get(k) for k in ("appCode", "errMsg")}})
    # S6 flag'3' G 报盘
    st, j = newproc(PROC, {"prmTkey": f"{G},", "prmFlag": "3", "aae011": u})
    rg = pg_row(G)
    step("S6_flag3_baopan", j.get("appCode") == 1 and rg["atc8m4"] == "1" and rg["atc8m5"] == "1",
         {"G": {k: rg[k] for k in ("atc8m3", "atc8m4", "atc8m5")},
          "verdict": "atc8m4='1'+atc8m5=NVL+1(I147-tdla 消费支判据)"})
    # S7 flag'4' G 发放确认('1'→'2'+发放六件)
    st, j = newproc(PROC, {"prmTkey": f"{G},", "prmFlag": "4", "aae011": u})
    rg = pg_row(G)
    step("S7_flag4_pay_confirm", j.get("appCode") == 1 and rg["atc8m3"] == "2" and rg["aae211"] == u,
         {"G": {k: rg[k] for k in ("atc8m3", "aae211")}})
    # S8 flag'5' H 取消发放('2'→'1')
    st, j = newproc(PROC, {"prmTkey": f"{H},", "prmFlag": "5", "aae011": u})
    rh = pg_row(H)
    step("S8_flag5_pay_cancel", j.get("appCode") == 1 and rh["atc8m3"] == "1" and rh["aae211"] == u,
         {"H": {k: rh[k] for k in ("atc8m3", "aae211")}})
    # S9 flag 越界 no-op 成功(E 经 S4 回滚保持 seed '1'——断言值不变)
    st, j = newproc(PROC, {"prmTkey": f"{E},", "prmFlag": "9", "aae011": u})
    re_ = pg_row(E)
    step("S9_flag9_noop", j.get("appCode") == 1 and re_["atc8m3"] == "1",
         {"verdict": "无 ELSE=越界静默 no-op(头部 DEF_OK 已置·E 值不变)"})
    # S10 纯空格段(空白段 ' '::numeric 转换炸=行内吞)+A 幂等重写
    st, j = newproc(PROC, {"prmTkey": f" {A} ,", "prmFlag": "1", "aae011": u})
    ra = pg_row(A)
    step("S10_space_segment", j.get("appCode") == 1 and ra["atc8m3"] == "1" and ra["aae111"] == u,
         {"verdict": "REGEXP [^,]+ 纯空格段保留→numeric 转换炸→行内吞; A 行幂等重写经办刷新"})
    # S11 audit
    ad = int(pg_scalar("SELECT count(*) FROM wb_audit_log WHERE action LIKE 'proc:%工资提交_批量%'") or "0") - AUDIT_BASE[0]
    step("S11_audit_delta", ad == 10, {"audit_delta": int(ad),
          "verdict": "proc 网关逐调留痕(S1-S10=10 次调用)"})
    # 落盘 pg_after
    dump = {}
    for k in (A, B, C, D, E, G, H):
        dump[str(k)] = pg_row(k)
    json.dump(dump, open(W + "/pg_after_281.json", "w"), ensure_ascii=False, indent=1)
    return dump

# ══ O 链(8091) ══
def o_chain(U11):
    ora_clean()
    n0 = int(ora("SELECT count(*) FROM tc8m WHERE atc8m0 BETWEEN 10991500 AND 10991999") or "0")
    step("O00_clean_ora", n0 == 0, {"residue": n0})
    ora_seed()
    u = U11
    # O1 同四行串——旧端 err 拒支实拍(变量隔离实证 run7 复现): PRM_CODE=DEF_ERR 支在 PojoAction
    # 组包炸 setTitle(null)(catalina.out JSONException null object·PojoAction.action:83)
    # =HTTP 500+errMsg 文案不可达用户+此前行 DML 已提交(部分提交)。500=旧端真行为非死支。
    j = oldproc(PROC, [f" {A},{B},{C},{F},", "1", u])
    ra = ora_row(A)
    step("O1_flag1_rollback_on_reject",
         j.get("status") == 500 and ra and ra["atc8m3"] == "0",
         {"resp": {"status": j.get("status")}, "A_atc8m3": ra["atc8m3"],
          "verdict": "B 拒支 500(errMsg 文案不可达·PojoAction setTitle null 炸)+A UPDATE 回滚('0' 保持)"
                     "=当次零落;新端同输入 appCode=-1 errMsg 透出=有意差异(回包面文案可见性)呈报"})
    rc = ora_row(C)
    step("O1b_C_untouched", rc and rc["atc8m3"] == "2", {"C_atc8m3": rc["atc8m3"],
          "verdict": "B 拒后 C 未触=循环中止(与新端 S1b 同构)"})
    j = oldproc(PROC, [f"{C},", "1", u])
    step("O2_flag1_paid_reject", j.get("status") == 500,
         {"resp": {"status": j.get("status")},
          "verdict": "已发放拒支恒 500——旧端用户=按钮静默无反应"})
    j = oldproc(PROC, [f"{F},", "1", u])
    nf = int(ora(f"SELECT count(*) FROM tc8m WHERE atc8m0={F}") or "0")
    step("O3_flag1_swallow_row", str(j.get("appCode")) == "1" and nf == 0,
         {"resp": {k: str(j.get(k)) for k in ("appCode", "errMsg")}, "F_rows": nf,
          "verdict": "行内块吞错支回包 appCode=1(成功态回包正常组包)——与 err 支 500 成对照"})
    j = oldproc(PROC, [f" {E},{D},", "2", u])
    re_ = ora_row(E)
    step("O4_flag2_rollback_on_reject",
         j.get("status") == 500 and re_ and re_["atc8m3"] == "1",
         {"resp": {"status": j.get("status")}, "E_atc8m3": re_["atc8m3"],
          "verdict": "D 拒支 500+E UPDATE 回滚('1' 保持)=当次零落(与新端 S4 同构)"})
    j = oldproc(PROC, [f"{D},", "2", u])
    step("O5_flag2_finished_reject", j.get("status") == 500,
         {"resp": {"status": j.get("status")}})
    j = oldproc(PROC, [f"{G},", "3", u])
    rg = ora_row(G)
    step("O6_flag3_baopan", str(j.get("appCode")) == "1" and rg["atc8m4"] == "1" and rg["atc8m5"] == "1",
         {"G": {k: rg[k] for k in ("atc8m3", "atc8m4", "atc8m5")}})
    j = oldproc(PROC, [f"{G},", "4", u])
    rg = ora_row(G)
    step("O7_flag4_pay_confirm", str(j.get("appCode")) == "1" and rg["atc8m3"] == "2",
         {"G_atc8m3": rg["atc8m3"]})
    j = oldproc(PROC, [f"{H},", "5", u])
    rh = ora_row(H)
    step("O8_flag5_pay_cancel", str(j.get("appCode")) == "1" and rh["atc8m3"] == "1",
         {"H_atc8m3": rh["atc8m3"]})
    j = oldproc(PROC, [f"{E},", "9", u])
    re_ = ora_row(E)
    step("O9_flag9_noop", str(j.get("appCode")) == "1" and re_["atc8m3"] == "1", {})
    # O9b 空白段+幂等重写(与 S10 同腿=对照面对称): A 行此时 '0'(O1 回滚)→重写 '1'+经办
    j = oldproc(PROC, [f" {A} ,", "1", u])
    ra = ora_row(A)
    step("O9b_space_segment_rewrite", str(j.get("appCode")) == "1" and ra["atc8m3"] == "1",
         {"A_atc8m3": ra["atc8m3"],
          "verdict": "REGEXP [^,]+ 纯空格段保留→numeric 转换炸吞行+A 幂等重写(与 S10 同腿对称)"})
    dump = {}
    for k in (A, B, C, D, E, G, H):
        dump[str(k)] = ora_row(k)
    json.dump(dump, open(W + "/ora_after_281.json", "w"), ensure_ascii=False, indent=1)
    return dump

# ══ 对照 ══
def cmp_chain(pgdump, oradump):
    allok = True
    for k in (A, B, C, D, E, G, H):
        pr, orr = pgdump.get(str(k)), oradump.get(str(k))
        rowok, diffs = True, []
        for c in CMP_COLS:
            pv, ov = pr.get(c), orr.get(c)
            if pv != ov:
                # 数值形归一(2100.0 vs 2100)
                try:
                    if float(pv) == float(ov):
                        continue
                except (TypeError, ValueError):
                    pass
                rowok = False
                diffs.append(f"{c}: pg={pv!r} ora={ov!r}")
        out["cmp"].append({"atc8m0": k, "ok": rowok, "diffs": diffs})
        print(("CMP-OK " if rowok else "CMP-DIFF ") + f"atc8m0={k} " + "; ".join(diffs), flush=True)
        allok = allok and rowok
    step("T1_dual_side_colcmp", allok, {"rows": 7, "cols": len(CMP_COLS),
         "verdict": "双侧落库逐列对照(豁免列=aae136/aae236 时间·序列 atc8m0/baz002 夹具域)"})
    return allok

# ══ 批尾清场 ══
def final_clean():
    pg_clean()
    ora_clean()
    np_ = int(pg_scalar("SELECT count(*) FROM tc8m WHERE atc8m0 BETWEEN 10991500 AND 10991999 OR atb931 LIKE '281%'") or "0")
    no_ = int(ora("SELECT count(*) FROM tc8m WHERE atc8m0 BETWEEN 10991500 AND 10991999 OR atb931 LIKE '281%'") or "0")
    step("Z0_final_clean", np_ == 0 and no_ == 0, {"pg_residue": int(np_), "ora_residue": no_,
         "verdict": "谓词=域段∪标签 atb931 LIKE '281%'(282 验收 Z0 课升格·指导方宽谓词复扫同形)"})

def fetch_u11():
    try:
        req = urllib.request.Request(OLD + "/lemis/pages/index.jsp",
            headers={"Cookie": "JSESSIONID=" + str(cookie())})
        body = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
        m = re.search(r'userunit_aae011 = "([^"]*)"', body)
        return m.group(1) if m else ""
    except Exception:
        return ""

def main():
    # O00 会话经办人捕获(8091 index.jsp 直抓; 会话超时即重登)
    U11 = os.environ.get("U11", "")
    if not U11:
        U11 = fetch_u11()
    if not U11:
        app_login()
        U11 = fetch_u11()
    step("O00_session_user", U11 != "", {"aae011": U11,
         "verdict": "会话经办人 index.jsp 直抓(双侧同 U11=逐列对照前提)"})

    pgdump = s_chain(U11)
    oradump = o_chain(U11)
    cmp_chain(pgdump, oradump)
    final_clean()
    allok = all(s["ok"] for s in out["steps"])
    print("VERDICT " + ("PASS" if allok else "HAS-FAIL"), flush=True)
    json.dump(out, open(W + "/probe_281_state.json", "w"), ensure_ascii=False, indent=1)
    sys.exit(0 if allok else 1)

if __name__ == "__main__":
    main()
