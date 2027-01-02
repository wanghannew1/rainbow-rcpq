#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe583_api — 单583 权限管理页 API 探针(写腿全链+防自锁+audit 留痕+复原对账)。

用法: python3 -u probe583_api.py <BASE> <RUN> [PGMODE=local|ssh70]
口令: env RCPQ575_PW(统一初始口令·凭据纪律不入档不入 log; 随机生成的新口令仅内存传递,
      输出只打 pw[:2]*** 掩码)。
夹具: 自选零绑定启用账号(两端动态定靶·ORDER BY account LIMIT 1)自插自清; 绑定/停启用/
      口令三写腿全走 /wb/authadmin 端点(非直改 DB), 终态=复原对账(Z2); 无残留恒行。
负腿: 防自锁①②③/非法页键/未知角色/越权 403/未登录 401 全家——自有 4xx 豁免申报形。
"""
import json
import os
import shlex
import subprocess
import sys
from datetime import datetime

import requests

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"
if PGMODE not in ("local", "ssh70"):  # 单587: fail-fast 在任何腿前(540 param-guard 律族·ui409w3 同形)——未知值原静默走 sql() 本地 DSN=.70 腿假红(585 §五.7 手跑 argv["70"] 缩写之祸源型)
    sys.exit(f"PGMODE 非法({PGMODE!r}): 只收 local|ssh70·否则静默回落本地 DSN=.70 腿假红")
PW = os.environ.get("RCPQ575_PW") or ""
if not PW:
    print("FATAL: env RCPQ575_PW 未设(统一初始口令)"); sys.exit(3)

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
WORK = os.path.join(REPO, "work", "ddcp583")
os.makedirs(WORK, exist_ok=True)
LOG = os.path.join(WORK, f"probe583_api_{RUN}.log")
print(f"# BASE={BASE} run={RUN} PGMODE={PGMODE} RUN_TS={datetime.now():%Y-%m-%d %H:%M:%S} PW=***{PW[:2]}***")
out = open(LOG, "w", encoding="utf-8")
def w(s=""):
    print(s); out.write(s + "\n")

NP, NF = 0, 0
def ok(step, name, cond, extra=""):
    global NP, NF
    if not isinstance(cond, bool):
        w(f"{step} FAIL param-guard(name={type(name).__name__},cond={type(cond).__name__}) {name}")
        NP, NF = NP + 1, NF + 1
        return
    NP, NF = (NP + 1, NF) if cond else (NP, NF + 1)
    w(f"{step} {'PASS' if cond else 'FAIL'} {name}" + (f" | {extra}" if extra else ""))

def info(step, name, extra=""):
    w(f"{step} INFO {name}" + (f" | {extra}" if extra else ""))

def sql(q):
    if PGMODE == "ssh70":
        r = subprocess.run(["ssh", "vodserver@172.16.0.70",
            "PGPASSWORD=rcpq_dev psql -X -A -F'|' -t -h localhost -U rcpq -d rainbow_rcpq -c " + shlex.quote(q)],
            capture_output=True, text=True, timeout=60)
        return (r.stdout or "").strip()
    r = subprocess.run(["psql", "-X", "-A", "-F|", "-t", "-h", "localhost", "-U", "rcpq",
                        "-d", "rainbow_rcpq", "-c", q],
                       capture_output=True, text=True, env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    return (r.stdout or "").strip()

# 单595 B: 窗门 id 化(490 课「跨端时窗断言必 id 门」形)——原 T0 时戳窗(585 改⑤微秒形)对
# aae036 反序无免疫: 单593 r39 l10 实锤(WSL2 guest 钟回拨 chronic·systemd-resolved Clock
# change detected 全程 ~31s 周期在册+dmesg journald Time jumped backwards 晨段 25 处+
# wb_audit_log 反序普查 169 对/幅度≤3.518s·r39 复原行 aae036 回拨 ~1.1s 落 T0 刀刃下被
# 合法裁出=假红停链)。id=bigserial 单调递增(seq wb_audit_log_id_seq cache_size=1 实拍
# pg_sequences)独立于时钟, 对回拨构造性免疫。窗语义等价置换: 本跑新增 audit 行 =
# id > T0_ID(T0_ID=探针启动时只读 SELECT max(id))。捕获失败=窗语义破缺, fail-fast
# (同 PW/PGMODE 纪律)不降级。
_t0v = sql("SELECT max(id) FROM wb_audit_log")
T0_ID = int(_t0v) if (_t0v or "").isdigit() else -1
if T0_ID < 0:
    w(f"FATAL: T0_ID 捕获失败(got={_t0v!r})——窗门 id 化前置腿不可降级"); sys.exit(4)

def audit_rows(action, target):
    q = ("SELECT count(*) FROM wb_audit_log WHERE action='" + action + "'"
         " AND target='" + target.replace("'", "''") + "' AND id > " + str(T0_ID))
    v = sql(q)
    return int(v) if (v or "").isdigit() else -1

sa = requests.Session()   # adminzh 会话
sj = requests.Session()   # jiaq 会话(越权 witness)
sn = requests.Session()   # 无登录会话(401 witness)

# ── M0 种子落库四数 ──
ok("M0", "auth_role=30(系统管理在册)", sql("SELECT count(*) FROM wb_auth_role") == "30",
   f"got={sql('SELECT count(*) FROM wb_auth_role')}")
ok("M0", "binding=224(adminzh 绑定)", sql("SELECT count(*) FROM wb_auth_user_role") == "224",
   f"got={sql('SELECT count(*) FROM wb_auth_user_role')}")
ok("M0", "role_page=148(authadmin 授权)", sql("SELECT count(*) FROM wb_auth_role_page") == "148",
   f"got={sql('SELECT count(*) FROM wb_auth_role_page')}")
ok("M0", "adminzh→系统管理 绑定行", sql(
    "SELECT count(*) FROM wb_auth_user_role WHERE account='adminzh' AND role_name='系统管理'") == "1")
ok("M0", "系统管理→authadmin 授权行", sql(
    "SELECT count(*) FROM wb_auth_role_page WHERE role_name='系统管理' AND page_key='authadmin'") == "1")

# ── A0 adminzh 登录活体 ──
r = sa.post(BASE + "/auth/login", json={"username": "adminzh", "password": PW}, timeout=20)
b = r.json() if r.status_code == 200 else {}
ok("A0", "adminzh 登录 200", r.status_code == 200 and b.get("account") == "adminzh",
   f"http={r.status_code}")
ok("A0", "pages 含 authadmin", "authadmin" in (b.get("pages") or []), f"pages={b.get('pages')}")
ok("A0", "roles 含 系统管理", "系统管理" in (b.get("roles") or []), f"roles={b.get('roles')}")

# ── A1 账号清单 ──
r = sa.get(BASE + "/wb/authadmin/users", timeout=20)
rows = r.json() if r.status_code == 200 else []
ok("A1", "users 200 且 43 行", r.status_code == 200 and len(rows) == 43,
   f"http={r.status_code} n={len(rows)}")
az = next((x for x in rows if x.get("account") == "adminzh"), None)
jq = next((x for x in rows if x.get("account") == "jiaq"), None)
ok("A1", "adminzh 行 roles=[系统管理]", az is not None and az.get("roles") == ["系统管理"],
   f"roles={az and az.get('roles')}")
ok("A1", "jiaq 行 roles 非空(真域泄入 guard)", jq is not None and len(jq.get("roles") or []) > 0,
   f"roles={jq and jq.get('roles')}")
ok("A1", "行形四键齐(account/aae011/aae019/enabled/roles)",
   bool(rows) and all(("account" in x and "aae011" in x and "aae019" in x
                       and "enabled" in x and "roles" in x) for x in rows[:5]))

# ── A2 角色清单 ──
r = sa.get(BASE + "/wb/authadmin/roles", timeout=20)
rrows = r.json() if r.status_code == 200 else []
ok("A2", "roles 200 且 30 行", r.status_code == 200 and len(rrows) == 30,
   f"http={r.status_code} n={len(rrows)}")
sysr = next((x for x in rrows if x.get("role_name") == "系统管理"), None)
ok("A2", "系统管理 pages=[authadmin] active=1",
   sysr is not None and sysr.get("pages") == ["authadmin"] and sysr.get("active") == "1",
   f"row={sysr}")
pq = next((x for x in rrows if x.get("role_name") == "派遣前台"), None)
ok("A2", "派遣前台含 change/calc/imports(D 落裁维持现状 witness)",
   pq is not None and all(k in (pq.get("pages") or []) for k in ("change", "calc", "imports")),
   f"pages={pq and pq.get('pages')}")

# ── A3 越权 witness(jiaq 无 authadmin 页键) ──
rj = sj.post(BASE + "/auth/login", json={"username": "jiaq", "password": PW}, timeout=20)
ok("A3", "jiaq 登录 200(前置)", rj.status_code == 200, f"http={rj.status_code}")
r = sj.get(BASE + "/wb/authadmin/users", timeout=20)
ok("A3", "jiaq GET users 403", r.status_code == 403, f"http={r.status_code} body={r.text[:80]}")
r = sj.post(BASE + "/wb/authadmin/bind", json={"account": "jiaq", "roles": []}, timeout=20)
ok("A3", "jiaq POST bind 403(写面同拒)", r.status_code == 403, f"http={r.status_code}")

# ── A4 未登录 401(守卫开=Filter 拦/守卫关=控制器 gate 同形) ──
r = sn.get(BASE + "/wb/authadmin/users", timeout=20)
ok("A4", "未登录 GET users 401", r.status_code == 401, f"http={r.status_code} body={r.text[:60]}")

# ── 靶账号选择(两端动态·零绑定启用账号优先) ──
target = sql("SELECT u.account FROM wb_auth_user u"
             " LEFT JOIN wb_auth_user_role ur ON ur.account = u.account"
             " WHERE ur.account IS NULL AND u.enabled='1' AND u.account <> 'adminzh'"
             " ORDER BY u.account LIMIT 1")
if target:
    info("T", "零绑定靶账号", target)
    before_roles = []
else:
    target = "cheyh"
    v = sql("SELECT string_agg(role_name, ',') FROM wb_auth_user_role WHERE account='cheyh'")
    before_roles = sorted(v.split(",")) if v else []
    info("T", "零绑定缺→快照/复原靶", target)
before_enabled = sql(f"SELECT enabled FROM wb_auth_user WHERE account='{target}'") or "1"

addRole = sql("SELECT r.role_name FROM wb_auth_role r WHERE r.active='1' AND r.role_name<>'系统管理'"
              + (f" AND r.role_name NOT IN (SELECT role_name FROM wb_auth_user_role WHERE account='{target}')"
                 if target == "cheyh" else "")
              + " ORDER BY r.role_name LIMIT 1")

# ── W1 绑定写腿(加→库证+audit→复原→库证) ──
after_roles = sorted(set(before_roles) | {addRole}) if addRole else before_roles
r = sa.post(BASE + "/wb/authadmin/bind", json={"account": target, "roles": after_roles}, timeout=20)
ok("W1", f"绑定 {target}+{addRole} 200 updated=1",
   r.status_code == 200 and r.json().get("updated") == 1, f"http={r.status_code} body={r.text[:80]}")
ok("W1", "绑定库证行在", sql(
    f"SELECT count(*) FROM wb_auth_user_role WHERE account='{target}' AND role_name='{addRole}'") == "1",
   f"target={target} role={addRole}")
ok("W1", "audit authadmin:bind ×1", audit_rows("authadmin:bind", target) == 1,
   f"n={audit_rows('authadmin:bind', target)}")
r = sa.post(BASE + "/wb/authadmin/bind", json={"account": target, "roles": before_roles}, timeout=20)
ok("W1", "复原 bind 200", r.status_code == 200, f"http={r.status_code}")
ok("W1", "复原库证行灭", sql(
    f"SELECT count(*) FROM wb_auth_user_role WHERE account='{target}' AND role_name='{addRole}'") == "0")
ok("W1", "audit authadmin:bind ×2", audit_rows("authadmin:bind", target) == 2,
   f"n={audit_rows('authadmin:bind', target)}")

# ── W2 停启用写腿 ──
r = sa.post(BASE + "/wb/authadmin/enable", json={"account": target, "enabled": "0"}, timeout=20)
ok("W2", "停用 200", r.status_code == 200, f"http={r.status_code} body={r.text[:80]}")
ok("W2", "停用库证 enabled='0'",
   sql(f"SELECT enabled FROM wb_auth_user WHERE account='{target}'") == "0")
ok("W2", "audit authadmin:enable ×1", audit_rows("authadmin:enable", target) == 1,
   f"n={audit_rows('authadmin:enable', target)}")
r = sa.post(BASE + "/wb/authadmin/enable", json={"account": target, "enabled": "1"}, timeout=20)
ok("W2", "复启 200", r.status_code == 200, f"http={r.status_code}")
ok("W2", "复启库证 enabled='1'",
   sql(f"SELECT enabled FROM wb_auth_user WHERE account='{target}'") == "1")
ok("W2", "audit authadmin:enable ×2", audit_rows("authadmin:enable", target) == 2,
   f"n={audit_rows('authadmin:enable', target)}")

# ── W3 口令重置写腿(旧 401→新 200→复原 200·明文零落库) ──
r = requests.post(BASE + "/auth/login", json={"username": target, "password": PW}, timeout=20)
ok("W3", "靶账号旧口令登录 200(前置)", r.status_code == 200, f"http={r.status_code}")
r = sa.post(BASE + "/wb/authadmin/password", json={"account": target, "password": ""}, timeout=20)
b3 = r.json() if r.status_code == 200 else {}
newpw = b3.get("password") or ""
ok("W3", "随机生成重置 200 generated=true password 回传",
   r.status_code == 200 and b3.get("generated") is True and len(newpw) >= 8,
   f"http={r.status_code} generated={b3.get('generated')} pw={newpw[:2]}***")
r = requests.post(BASE + "/auth/login", json={"username": target, "password": PW}, timeout=20)
ok("W3", "旧口令 401", r.status_code == 401, f"http={r.status_code}")
r = requests.post(BASE + "/auth/login", json={"username": target, "password": newpw}, timeout=20)
ok("W3", "新口令 200", r.status_code == 200, f"http={r.status_code}")
ok("W3", "库证 hash=pbkdf2$ 形", sql(
    f"SELECT substring(password_hash,1,7) FROM wb_auth_user WHERE account='{target}'") == "pbkdf2$")
r = sa.post(BASE + "/wb/authadmin/password", json={"account": target, "password": PW}, timeout=20)
ok("W3", "复原口令 200", r.status_code == 200, f"http={r.status_code}")
r = requests.post(BASE + "/auth/login", json={"username": target, "password": PW}, timeout=20)
ok("W3", "复原后旧口令登录 200", r.status_code == 200, f"http={r.status_code}")
ok("W3", "audit authadmin:password ×2", audit_rows("authadmin:password", target) == 2,
   f"n={audit_rows('authadmin:password', target)}")

# ── W4 页组写腿(死角色·零绑定零影响) ──
dead = sql("SELECT role_name FROM wb_auth_role WHERE active='0' ORDER BY role_name LIMIT 1")
if dead:
    v = sql(f"SELECT string_agg(page_key, ',') FROM wb_auth_role_page WHERE role_name='{dead}'")
    before_pages = sorted(v.split(",")) if v else []
    addPage = next((k for k in ["money", "query", "matters"] if k not in before_pages), None)
    if addPage:
        after_pages = sorted(set(before_pages) | {addPage})
        r = sa.post(BASE + "/wb/authadmin/pages", json={"role": dead, "pages": after_pages}, timeout=20)
        ok("W4", f"死角色 {dead} 页组+{addPage} 200",
           r.status_code == 200 and r.json().get("updated") == 1,
           f"http={r.status_code} body={r.text[:80]}")
        ok("W4", "页组库证行在", sql(
            f"SELECT count(*) FROM wb_auth_role_page WHERE role_name='{dead}' AND page_key='{addPage}'") == "1")
        ok("W4", "audit authadmin:page ×1", audit_rows("authadmin:page", dead) == 1,
           f"n={audit_rows('authadmin:page', dead)}")
        r = sa.post(BASE + "/wb/authadmin/pages", json={"role": dead, "pages": before_pages}, timeout=20)
        ok("W4", "复原页组 200", r.status_code == 200, f"http={r.status_code}")
        ok("W4", "复原库证行灭", sql(
            f"SELECT count(*) FROM wb_auth_role_page WHERE role_name='{dead}' AND page_key='{addPage}'") == "0")
        ok("W4", "audit authadmin:page ×2", audit_rows("authadmin:page", dead) == 2,
           f"n={audit_rows('authadmin:page', dead)}")
    else:
        info("W4", "死角色三候选页键均已在册→写腿跳过(申报)")
else:
    info("W4", "无死角色→页组写腿走 N5 非法键负腿承载(申报)")

# ── N 防自锁/校验负腿 ──
r = sa.post(BASE + "/wb/authadmin/enable", json={"account": "adminzh", "enabled": "0"}, timeout=20)
ok("N1", "防自锁① 自停用 400", r.status_code == 400 and "防自锁" in r.text,
   f"http={r.status_code} body={r.text[:80]}")
r = sa.post(BASE + "/wb/authadmin/bind", json={"account": "adminzh", "roles": []}, timeout=20)
ok("N2", "防自锁② 自绑空集 400", r.status_code == 400 and "防自锁" in r.text,
   f"http={r.status_code} body={r.text[:80]}")
sole = sql("SELECT count(*) FROM wb_auth_user_role WHERE role_name='系统管理' AND account<>'adminzh'")
if sole == "0":
    r = sa.post(BASE + "/wb/authadmin/bind",
                json={"account": "adminzh", "roles": ["基础版v1.0"]}, timeout=20)
    ok("N3", "防自锁③ 自移唯一系统管理 400", r.status_code == 400 and "防自锁" in r.text,
       f"http={r.status_code} body={r.text[:80]}")
else:
    info("N3", "存在其他系统管理持权账号→③绑定门不触发(申报)")
r = sa.post(BASE + "/wb/authadmin/pages", json={"role": "系统管理", "pages": []}, timeout=20)
ok("N4", "防自锁③-页 系统管理摘 authadmin 400", r.status_code == 400 and "authadmin" in r.text,
   f"http={r.status_code} body={r.text[:80]}")
r = sa.post(BASE + "/wb/authadmin/pages", json={"role": "系统管理", "pages": ["no_such_583"]}, timeout=20)
ok("N5", "非法页键 400", r.status_code == 400 and "非法页键" in r.text,
   f"http={r.status_code} body={r.text[:80]}")
r = sa.post(BASE + "/wb/authadmin/bind", json={"account": target, "roles": ["不存在角色583"]}, timeout=20)
ok("N6", "未知角色 400", r.status_code == 400 and "未知或停用角色" in r.text,
   f"http={r.status_code} body={r.text[:80]}")

# ── Z1 留痕族+明文零落库 ──
v = sql(f"SELECT count(*) FROM wb_audit_log WHERE action LIKE 'authadmin:%' AND id > {T0_ID}")
ok("Z1", "authadmin:* 留痕 ≥8(bind2+enable2+password2+page2)",
   (v or "0").isdigit() and int(v) >= 8, f"n={v}")
ok("Z1", "audit 明文零落库(新口令不入 detail)",
   sql(f"SELECT count(*) FROM wb_audit_log WHERE action='authadmin:password'"
       f" AND detail LIKE '%{newpw[:10]}%'") == "0")

# ── Z2 复原对账 ──
v = sql(f"SELECT string_agg(role_name, ',') FROM wb_auth_user_role WHERE account='{target}'")
ok("Z2", "靶账号绑定复原", sorted((v.split(",") if v else [])) == before_roles, f"got={v}")
ok("Z2", "靶账号 enabled 复原",
   sql(f"SELECT enabled FROM wb_auth_user WHERE account='{target}'") == before_enabled)
if dead and addPage:
    v = sql(f"SELECT string_agg(page_key, ',') FROM wb_auth_role_page WHERE role_name='{dead}'")
    ok("Z2", "死角色页组复原", sorted((v.split(",") if v else [])) == before_pages, f"got={v}")
ok("Z2", "页组总数复原=148", sql("SELECT count(*) FROM wb_auth_role_page") == "148",
   f"got={sql('SELECT count(*) FROM wb_auth_role_page')}")
ok("Z2", "绑定总数复原=224", sql("SELECT count(*) FROM wb_auth_user_role") == "224",
   f"got={sql('SELECT count(*) FROM wb_auth_user_role')}")

w(f"DONE PASS={NP} FAIL={NF}")
out.close()
sys.exit(0 if NF == 0 else 1)
