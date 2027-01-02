#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe575_api.py — 单575 登录+分权限 API 探针(验收链 ①-⑤⑥-API 面)。

腿组:
  M0  权限面四表行数(PG 实拍: 43 user/29 role/223 binding/147 role_page)
  A1-A3 三账号登录实活(jiaq 7 角色 19 页 / zhanghsh 基础版+派遣社保 26 页 / cheyh 市医保族
       — t_gz 为旧侧 t_* 测试账号不入新库, 以真实号 cheyh 替代·申报) + 会话 oper 绑定
  A4/A5 错口令/不存在账号 401 拒(统一文案 账号或口令不正确)
  A6  audit 留痕腿(铁律8: auth:login ok≥3 fail≥2)
  G1  未登录 API 五族 401(/wb /proc /interaction /import /sync — 守卫=有意差异候否决点 B)
  G2  未登录页面 302 /login.html?next=...(/ 与 /index.html?tab= 两形·LG-001 旧 404 不复刻)
  G3  已登录越权 tab → 302 /index.html?denied=<tab>; denied 回参 200(防环)
  G4  已登录授权 tab 200
  G5  登出: 会话销毁·me/旧 cookie API 双 401
  Q1  已登录读回归两点(/wb/units 151 在册 + /proc 清单 ≥200 — 验收⑥ API 层)
  Q2  /auth/me 与 login 响应一致(会话态自洽)

口令: env RCPQ575_PW(统一初始口令·凭据纪律不入档不入 log)。
用法: python3 -u probe575_api.py <BASE> <RUN> [PGMODE=local|ssh70]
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
WORK = os.path.join(REPO, "work", "ddcp575")
os.makedirs(WORK, exist_ok=True)
LOG = os.path.join(WORK, f"probe575_api_{RUN}.log")
print(f"# BASE={BASE} run={RUN} PGMODE={PGMODE} RUN_TS={datetime.now().strftime('%Y-%m-%d %H:%M:%S')} PW=***{PW[:2]}***")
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

# 单595 B: 窗门 id 化(490 课形·probe583 同刀双修)——原 T0 时戳窗(585 改⑤微秒形)对 aae036
# 反序无免疫: 单593 r39 l10 实锤(WSL2 guest 钟回拨 chronic·656 全仓扫描仅 583:63+575:70
# 两探针具时戳窗·同病同刀刃)。id=bigserial 单调递增(seq wb_audit_log_id_seq cache_size=1
# 实拍 pg_sequences)独立于时钟, 对回拨构造性免疫。窗语义等价置换: 本跑新增 audit 行 =
# id > T0_ID(T0_ID=探针启动时只读 SELECT max(id))。捕获失败=窗语义破缺, fail-fast
# (同 PW/PGMODE 纪律)不降级。
_t0v = sql("SELECT max(id) FROM wb_audit_log")
T0_ID = int(_t0v) if (_t0v or "").isdigit() else -1
if T0_ID < 0:
    w(f"FATAL: T0_ID 捕获失败(got={_t0v!r})——窗门 id 化前置腿不可降级"); sys.exit(4)

def auth_audit_rows(flag):
    """auth:login 留痕计数(flag='true'/'false' 对 detail JSON ok 键)"""
    v = sql("SELECT count(*) FROM wb_audit_log WHERE action='auth:login'"
            f" AND detail LIKE '%\"ok\":{flag}%' AND id > {T0_ID}")
    return int(v) if (v or "").isdigit() else -1

JIAQ_PAGES = sorted(["insure", "money", "matters", "hire", "funds", "social", "report", "change",
                     "special", "salary", "jishu", "finq", "yy", "unitfile", "query", "imports",
                     "calc", "audit", "emplq"])
JIAQ_ROLES = sorted(["经济补偿金", "派遣前台", "生育津贴拨付确认", "提醒事项", "意外险",
                     "应发工资花名册核对", "员工结算单元调转"])
ZHSH_PAGES = sorted(["matters", "report", "approval", "unitfile", "money", "unitagr", "fees",
                     "emplq", "funds", "hz", "salary", "query", "audit", "finq", "yue", "yy",
                     "tdla", "hire", "insure", "jishu", "social", "special", "tax",
                     "change", "calc", "imports"])

s = requests.Session()   # jiaq 会话
sz = requests.Session()  # zhanghsh 会话
sc = requests.Session()  # cheyh 会话

# ── M0 权限面四表 ──
m0u = sql("SELECT count(*) FROM wb_auth_user")
m0r = sql("SELECT count(*) FROM wb_auth_role")
m0b = sql("SELECT count(*) FROM wb_auth_user_role")
m0p = sql("SELECT count(*) FROM wb_auth_role_page")
ok("M0", "auth_user=43", m0u == "43", f"got={m0u}")
# 单583 勘形随动(种子落库: 角色增「系统管理」1 行+绑定 1 行(adminzh 候否决点 E)+页组 1 行
# ——29/223/147→30/224/148·申报形随动同 579 U4 族)
ok("M0", "auth_role=30(单583 增系统管理)", m0r == "30", f"got={m0r}")
ok("M0", "binding=224(单583 adminzh 绑定)", m0b == "224", f"got={m0b}")
ok("M0", "role_page=148(单583 authadmin 授权)", m0p == "148", f"got={m0p}")
ok("M0", "无明文口令列", "password_hash" in sql(
    "SELECT string_agg(column_name,',') FROM information_schema.columns WHERE table_name='wb_auth_user'")
  and sql("SELECT count(*) FROM wb_auth_user WHERE password_hash LIKE 'pbkdf2$%'") == "43")

# ── A1 jiaq ──
r = s.post(BASE + "/auth/login", json={"username": "jiaq", "password": PW}, timeout=20)
ok("A1", "login jiaq http200", r.status_code == 200, f"got={r.status_code}")
b = r.json() if r.headers.get("content-type", "").startswith("application/json") else {}
ok("A1", "account=jiaq", b.get("account") == "jiaq")
ok("A1", "roles=7 精确集", sorted(b.get("roles") or []) == JIAQ_ROLES, f"got={b.get('roles')}")
ok("A1", "pages=19 精确集(16 推导+3 扩展)", sorted(b.get("pages") or []) == JIAQ_PAGES,
   f"got={sorted(b.get('pages') or [])}")
ok("A1", "oper.aae011=jiaq(会话绑定)", (b.get("oper") or {}).get("aae011") == "jiaq")
ok("A1", "JSESSIONID 下发", bool(s.cookies.get("JSESSIONID")))

# ── A2 zhanghsh(基础版+派遣社保) ──
r = sz.post(BASE + "/auth/login", json={"username": "zhanghsh", "password": PW}, timeout=20)
bz = r.json() if r.status_code == 200 else {}
ok("A2", "login zhanghsh 200", r.status_code == 200)
ok("A2", "roles=[基础版v1.0,派遣社保]", sorted(bz.get("roles") or []) == ["基础版v1.0", "派遣社保"],
   f"got={bz.get('roles')}")
ok("A2", "pages=26", sorted(bz.get("pages") or []) == ZHSH_PAGES, f"n={len(bz.get('pages') or [])}")
ok("A2", "角色对比: zhanghsh 有 tax 而 jiaq 无(页组分权实差)",
   "tax" in (bz.get("pages") or []) and "tax" not in (b.get("pages") or []))
ok("A2", "角色对比: jiaq 有 change 而 cheyh 侧后验占位", isinstance(b.get("pages"), list))

# ── A3 cheyh(市医保族·窄页组) ──
r = sc.post(BASE + "/auth/login", json={"username": "cheyh", "password": PW}, timeout=20)
bc = r.json() if r.status_code == 200 else {}
ok("A3", "login cheyh 200", r.status_code == 200)
ok("A3", "cheyh 4 角色", sorted(bc.get("roles") or []) == sorted(
    ["派遣市医保", "派遣医保", "生育津贴拨付确认", "提醒事项"]), f"got={bc.get('roles')}")
ok("A3", "cheyh 无 unitagr/hire(旧菜单无此叶·忠实)", "unitagr" not in (bc.get("pages") or [])
   and "hire" not in (bc.get("pages") or []))
ok("A3", "cheyh 页组 ⊆ 27 键域", set(bc.get("pages") or []) <= {
    "unitagr", "audit", "unitfile", "hire", "imports", "emplq", "change", "report", "social",
    "hz", "insure", "jishu", "yue", "yy", "tax", "special", "salary", "fees", "tddy", "calc",
    "money", "finq", "tdla", "approval", "query", "matters", "funds"})

# ── A4/A5 拒登 ──
r = requests.post(BASE + "/auth/login", json={"username": "jiaq", "password": PW + "x"}, timeout=20)
ok("A4", "错口令 401", r.status_code == 401)
ok("A4", "文案 账号或口令不正确", (r.json() or {}).get("error") == "账号或口令不正确")
r = requests.post(BASE + "/auth/login", json={"username": "no_such_user_575", "password": PW}, timeout=20)
ok("A5", "不存在账号 401", r.status_code == 401)

# ── A6 audit 留痕 ──
n_ok = auth_audit_rows("true")
n_fail = auth_audit_rows("false")
ok("A6", "audit login ok≥3", n_ok >= 3, f"rows={n_ok}")
ok("A6", "audit login fail≥2", n_fail >= 2, f"rows={n_fail}")

# ── G1 未登录 API 五族 401 ──
for name, path in [("/wb", "/wb/opers"), ("/proc", "/proc"), ("/interaction", "/interaction/registry"),
                   ("/import", "/import/tddc"), ("/sync", "/sync/tables")]:
    rr = requests.get(BASE + path, timeout=20)
    ok("G1", f"未登录 {path} 401", rr.status_code == 401, f"got={rr.status_code}")
r = requests.post(BASE + "/proc/PKG_派遣前台.PRC_XXX_不存在", json={}, timeout=20)
ok("G1", "未登录 POST /proc 401", r.status_code == 401, f"got={r.status_code}")

# ── G2 未登录页面 302 ──
r = requests.get(BASE + "/", timeout=20, allow_redirects=False)
ok("G2", "/ 302", r.status_code == 302, f"got={r.status_code}")
ok("G2", "落 login.html?next", "login.html?next=" in (r.headers.get("Location") or ""),
   f"loc={r.headers.get('Location')}")
r = requests.get(BASE + "/index.html?tab=yue", timeout=20, allow_redirects=False)
ok("G2", "/index.html?tab=yue 302 带 next 原串", r.status_code == 302
   and "tab%3Dyue" in requests.utils.unquote(r.headers.get("Location") or "").replace("tab=yue", "tab%3Dyue"),
   f"loc={r.headers.get('Location')}")

# ── G3 已登录越权/防环 ──
r = s.get(BASE + "/index.html?tab=tax", timeout=20, allow_redirects=False)
ok("G3", "jiaq 越权 tab=tax 302", r.status_code == 302, f"got={r.status_code}")
ok("G3", "落 denied=tax", "denied=tax" in (r.headers.get("Location") or ""), f"loc={r.headers.get('Location')}")
r = s.get(BASE + "/index.html?denied=tax", timeout=20)
ok("G3", "denied 回参 200 防环", r.status_code == 200, f"got={r.status_code}")

# ── G4 授权 tab 200 ──
r = s.get(BASE + "/index.html?tab=hire", timeout=20)
ok("G4", "jiaq tab=hire 200", r.status_code == 200, f"got={r.status_code}")

# ── G5 登出 ──
r = s.post(BASE + "/auth/logout", json={}, timeout=20)
ok("G5", "logout ok", (r.json() or {}).get("ok") is True)
r = s.get(BASE + "/auth/me", timeout=20)
ok("G5", "me 401(会话销毁)", r.status_code == 401, f"got={r.status_code}")
r = s.get(BASE + "/wb/opers", timeout=20)
ok("G5", "旧 cookie API 401", r.status_code == 401, f"got={r.status_code}")

# ── Q1 已登录读回归两点(验收⑥ API 层) ──
units = sz.get(BASE + "/wb/units", timeout=20).json()
ok("Q1", "/wb/units 含 151", any(u.get("aab001") == 151 for u in units), f"n={len(units)}")
n_proc = requests.get(BASE + "/proc", cookies=sz.cookies.get_dict(), timeout=20).json().get("count")
ok("Q1", "/proc 清单 ≥200", isinstance(n_proc, int) and n_proc >= 200, f"count={n_proc}")

# ── Q2 会话态自洽 ──
me = sz.get(BASE + "/auth/me", timeout=20).json()
ok("Q2", "me.account=zhanghsh", me.get("account") == "zhanghsh")
ok("Q2", "me.pages=26 与 login 一致", sorted(me.get("pages") or []) == ZHSH_PAGES)
ok("Q2", "me.oper=zhanghsh 绑定", (me.get("oper") or {}).get("aae011") == "zhanghsh")

w(f"\nDONE PASS={NP} FAIL={NF}")
out.close()
sys.exit(0 if NF == 0 else 1)
