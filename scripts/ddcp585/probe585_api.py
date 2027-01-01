#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe585_api.py — 单585 加固批 API 探针(改①会话固定/改②缺省旗/改③自助改密).

用法: probe585_api.py [BASE] [RUN] [MODE=local|ssh70]
  local  = 18080(守卫开)主靶 + 18081(显式 false)+ 18082(缺旗)+ 日志行亲拍(②四态)
  ssh70  = .70 18080 守卫开主靶(②本地三罐腿跳过·如实标注·单587 勘微①: 原 "70 = …" 旧字面量详注残留改正——字面量已统一 local|ssh70·回执 658 签收 7f3b7e6 裁定)
凭据: env RCPQ575_PW fail-fast 零落盘(585 红线)。

断言面:
  A1-A5 改① 登录换会话 ID: 首登新 ID / 预置 ID 固定攻击被换发 / 换发后会话可用 /
         登出→登录旁路新 ID / 失败重试旁路不残留固定 ID
  B1-B5 改② 缺省旗(仅 local): 缺旗罐 /proc 401(secure-by-default 活证) / 显式 false 200 /
         WARN 行亲拍(app81) / 缺旗罐无 WARN(app82) / 显式 true 罐无 WARN(app80)
  C1-C6 改③ 自助改密: 旧口令错 400 old_wrong / 新<8 400 too_short / 新=旧 400 same_as_old /
         成功 updated=1 + 旧口令登录 401 + 新口令登录 200 / audit 行在册且 detail 零明文 /
         probe575_api 形状零回归(登录/会话端点形状)
恒行: 夹具自足自清(wb_auth_user probe585 自插自删·S9 残 0 对账)。
"""
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
import base64
import hashlib

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
MODE = sys.argv[3] if len(sys.argv) > 3 else "local"
if MODE not in ("local", "ssh70"):  # 单587: fail-fast 在任何腿前(540 param-guard 律族·ui409w3 同形)——未知值原静默走 sql() 本地 DSN=.70 腿假红
    sys.exit(f"MODE 非法({MODE!r}): 只收 local|ssh70·否则静默回落本地 DSN=.70 腿假红")

ACC = "probe585"
OLD_PW = "585Probe0ld!"
NEW_PW = "585ProbeNew9x"
FIXATED = "585FIXATED0000000000000000"

fails, npass = [], 0


def chk(name, cond, detail=""):
    global npass
    print(("✅ " if cond else "❌ ") + name + (f"  [{detail}]" if detail and not cond else ""))
    if cond:
        npass += 1
    else:
        fails.append(name)


def sql(q):
    if MODE == "ssh70":  # 单587: 字面量统一 local|ssh70(多数派形·与 575/583 同口径——原 "70" 缩写漂移=585 §五.7 手跑误传之祸源·指导方链 575 误传 70 假红 44/2 同源)
        args = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "vodserver@172.16.0.70",
                "PGPASSWORD=rcpq_dev psql -h localhost -U rcpq -d rainbow_rcpq -tAc " + __import__("shlex").quote(q)]
    else:
        args = ["psql", "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq", "-tAc", q]
    r = subprocess.run(args, capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        print("SQL-ERR:", q[:90], (r.stderr or "").strip()[:120])
    return (r.stdout or "").strip()


def http(method, url, body=None, cookie=None, hdrs=None):
    """裸 urllib: 返回 (status, headers, body_text)。不跟随重定向。"""
    h = dict(hdrs or {})
    if cookie:
        h["Cookie"] = cookie
    data = json.dumps(body).encode() if body is not None else None
    if data is not None:
        h["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, dict(r.headers), r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read().decode("utf-8", "replace")


def login_sessid(username, password, cookie=None):
    """POST /auth/login → (status, 响应 JSESSIONID 值或 None)。"""
    st, hd, _ = http("POST", BASE + "/auth/login",
                     {"username": username, "password": password}, cookie=cookie)
    sc = hd.get("Set-Cookie", "")
    m = re.search(r"JSESSIONID=([^;]+)", sc)
    return st, (m.group(1) if m else None)


def pbkdf2_stored(pw):
    salt = os.urandom(16)
    dk = hashlib.pbkdf2_hmac("sha256", pw.encode(), salt, 120000, dklen=32)
    b64 = lambda b: base64.b64encode(b).decode()
    return "pbkdf2$120000$%s$%s" % (b64(salt), b64(dk))


PW = os.environ.get("RCPQ575_PW")
if not PW:
    print("ENV-FAIL: RCPQ575_PW 未设(凭据 env fail-fast·零落盘)")
    sys.exit(9)

# ── L0 主靶登录腿(改②翻转后 18080 仍守卫开·login 形状零变证) ──
st, sid = login_sessid("jiaq", PW)
chk("L0 jiaq 登录 200+新会话 ID", st == 200 and bool(sid), f"st={st} sid={bool(sid)}")
st, hd, body = http("GET", BASE + "/auth/me", cookie="JSESSIONID=" + sid)
chk("L0 /auth/me auth:true(换发后可用)", st == 200 and '"account":"jiaq"' in body.replace(" ", ""), f"st={st}")

# ══ 改① 登录换会话 ID ══
# A2 预置 ID 固定攻击: 客户端自报不存在会话的 JSESSIONID → Tomcat 按来件 ID 建会话,
# 改①后认证成功处 changeSessionId 换发 → 响应 ID ≠ 预置 ID。
st2, sid2 = login_sessid("jiaq", PW, cookie="JSESSIONID=" + FIXATED)
chk("A1 预置 ID 登录 200", st2 == 200, f"st={st2}")
chk("A2 会话固定攻击被换发(新ID≠预置ID)", sid2 is not None and sid2 != FIXATED,
    f"got={sid2}")
st, hd, body = http("GET", BASE + "/auth/me", cookie="JSESSIONID=" + (sid2 or ""))
chk("A3 换发后会话可用(/auth/me account)", st == 200 and '"account"' in body, f"st={st}")
# A4 登出→登录旁路: 两次登录间 invalidate, 新登录 ID 与首登不同
st4a, sid4a = login_sessid("jiaq", PW)
http("POST", BASE + "/auth/logout", {}, cookie="JSESSIONID=" + (sid4a or ""))
st4b, sid4b = login_sessid("jiaq", PW)
chk("A4 登出→登录旁路新 ID", st4b == 200 and sid4b and sid4b != sid4a, f"a={bool(sid4a)} b={bool(sid4b)}")
# A5 失败重试旁路: 错口令 401 后同预置 ID 登录成功 → 换发新 ID
st5a, _ = login_sessid("jiaq", "wrong-pw-585", cookie="JSESSIONID=" + FIXATED)
st5b, sid5b = login_sessid("jiaq", PW, cookie="JSESSIONID=" + FIXATED)
chk("A5 失败重试旁路(401 后成功登录换发)", st5a == 401 and st5b == 200 and sid5b != FIXATED,
    f"st5a={st5a} st5b={st5b}")

# ══ 改② 缺省旗翻转(仅 local: 三罐+两日志行·单587 字面量统一随动: B 段=local 专属腿(18082/18081 本地罐+本地 app8*.log)·.70 即跳·语义与原 "70" 判等价) ══
if MODE != "ssh70":
    st = http("GET", "http://localhost:18082/proc")[0]
    chk("B1 缺旗罐 18082 /proc=401(secure-by-default 活证)", st == 401, f"st={st}")
    st = http("GET", "http://localhost:18081/proc")[0]
    chk("B2 显式 false 罐 18081 /proc=200", st == 200, f"st={st}")
    w81 = open("work/ddcp585/app81.log", encoding="utf-8").read()
    w82 = open("work/ddcp585/app82.log", encoding="utf-8").read()
    w80 = open("work/ddcp585/app80.log", encoding="utf-8").read()
    chk("B3 18081 WARN 行亲拍(AuthDisabledWarn+端口)", "登录守卫已关闭" in w81 and "18081" in w81
        and "AuthDisabledWarn" in w81)
    chk("B4 缺旗罐 18082 无 WARN 行", "登录守卫已关闭" not in w82)
    chk("B5 显式 true 罐 18080 无 WARN 行", "登录守卫已关闭" not in w80)

# ══ 改③ 自助改密 ══
# S1 夹具: probe585 自插(wb_auth_user 应用面·自足自清)
sql(f"DELETE FROM wb_auth_user WHERE account='{ACC}'")
stored = pbkdf2_stored(OLD_PW)
sql(f"INSERT INTO wb_auth_user (account, aae011, aae019, password_hash, enabled) "
    f"VALUES ('{ACC}', '585probe', '585改密夹具', '{stored}', '1')")
row = sql(f"SELECT count(*) FROM wb_auth_user WHERE account='{ACC}'")
chk("S1 probe585 夹具在册", row == "1", f"got={row}")
# S2 probe585 自登录(顺证夹具 pbkdf2 哈希与 PasswordHash.verify 跨语言互洽)——
# 改密端点按**会话账号**落刀(r1 首版误用 jiaq 会话=old_wrong 假红六腿实因·后端行为正确),
# 改密腿必须全程在 probe585 自己的会话里做。
st_p, sid_p = login_sessid(ACC, OLD_PW)
chk("S2 probe585 旧口令登录 200(夹具哈希互洽)", st_p == 200, f"st={st_p}")

st, _, body = http("POST", BASE + "/auth/password", {"oldPassword": "wrong!", "newPassword": NEW_PW},
                   cookie="JSESSIONID=" + sid_p)
chk("C1 旧口令错 400 old_wrong", st == 400 and "old_wrong" in body, f"st={st} body={body[:80]}")
st, _, body = http("POST", BASE + "/auth/password", {"oldPassword": OLD_PW, "newPassword": "short"},
                   cookie="JSESSIONID=" + sid_p)
chk("C2 新口令<8 400 too_short", st == 400 and "too_short" in body, f"st={st} body={body[:80]}")
st, _, body = http("POST", BASE + "/auth/password", {"oldPassword": OLD_PW, "newPassword": OLD_PW},
                   cookie="JSESSIONID=" + sid_p)
chk("C3 新=旧 400 same_as_old", st == 400 and "same_as_old" in body, f"st={st} body={body[:80]}")
aud0 = int(sql(f"SELECT count(*) FROM wb_audit_log WHERE action='auth:password_change' AND target='{ACC}'") or 0)
st, _, body = http("POST", BASE + "/auth/password", {"oldPassword": OLD_PW, "newPassword": NEW_PW},
                   cookie="JSESSIONID=" + sid_p)
chk("C4 成功 updated=1", st == 200 and '"updated":1' in body.replace(" ", ""), f"st={st} body={body[:80]}")
st_old, _ = login_sessid(ACC, OLD_PW)
st_new, _ = login_sessid(ACC, NEW_PW)
chk("C5 旧口令登录 401", st_old == 401, f"st={st_old}")
chk("C6 新口令登录 200", st_new == 200, f"st={st_new}")

aud1 = int(sql(f"SELECT count(*) FROM wb_audit_log WHERE action='auth:password_change' AND target='{ACC}'") or 0)
chk("C7 audit 行 +1(前差式·留痕表只增不删重跑安全)", aud1 == aud0 + 1, f"before={aud0} after={aud1}")
leak = sql(f"SELECT count(*) FROM wb_audit_log WHERE target='{ACC}' AND "
           f"(detail LIKE '%{OLD_PW}%' OR detail LIKE '%{NEW_PW}%' OR detail LIKE '%password%\"{OLD_PW}%')")

chk("C8 audit detail 零明文(负向)", leak == "0", f"got={leak}")
st_z, _ = login_sessid("jiaq", PW)
chk("Z1 jiaq 主账号口令零波及(改密腿零外溢)", st_z == 200, f"st={st_z}")

# S9 清场: probe585 自删 + 残 0 对账
sql(f"DELETE FROM wb_auth_user WHERE account='{ACC}'")
resid = sql(f"SELECT count(*) FROM wb_auth_user WHERE account='{ACC}'")
chk("S9 probe585 清场残 0", resid == "0", f"got={resid}")

print(f"DONE PASS={npass} FAIL={len(fails)}")
if fails:
    for f in fails:
        print("  FAIL:", f)
sys.exit(1 if fails else 0)
