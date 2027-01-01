#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe585_ui.py — 单585 改③ 自助改密 UI 探针(真浏览器·守卫开 18080 主靶+守卫关 18081 入口腿)。

腿组:
  S1 夹具 probe585 自插(wb_auth_user·pbkdf2 形)→S9 自清残 0 对账
  W1 UI 登录 probe585(真 UI 通路)→ index 落点+改密入口「改密」键可见(会话区·守卫开)
  W2 改密弹窗渲染: 标题「修改口令」+三字段+取消/确认修改
  W3 客户端必填门: 全空提交→「旧口令与新口令均必填」(零服务端调用)
  W4 客户端一致性门: 两次新口令不一致→「两次输入的新口令不一致」
  W5 客户端长度门: <8→「新口令下限 8 字符」
  W6 服务端 400 形: 旧口令错→el-alert error「旧口令不正确」
  W7 服务端成功形: el-alert success「口令已修改——下次登录生效」(583 v1 语义同形)
  WA audit 行落库(target=probe585·UI 提交腿留痕活证)
  W8 API 复证: 旧口令登录 401+新口令登录 200(UI 提交→凭据真轮换)
  W9 守卫关 18081: jiaq 登录→改密入口同在(双态恒在·不提交·jiaq 口令零碰)
  Z1 残0: 零 pageerror
恒行: 改密提交腿全程 probe585 会话(jiaq 口令零碰=电池登录腿零波及·r1 课)。
凭据 env RCPQ575_PW fail-fast。浏览器族禁 ulimit(448 课)。
用法: python3 -u probe585_ui.py <BASE> <RUN> [PGMODE=local|ssh70]
"""
import json, os, sys, subprocess, time, urllib.error, urllib.request
from datetime import datetime
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"
PW = os.environ.get("RCPQ575_PW") or ""
if not PW:
    print("FATAL: env RCPQ575_PW 未设"); sys.exit(3)

ACC, OLD_PW, NEW_PW = "probe585", "585Probe0ld!", "585ProbeNew9x"
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
WORK = os.path.join(REPO, "work", "ddcp585")
os.makedirs(os.path.join(WORK, "shots"), exist_ok=True)
LOG = os.path.join(WORK, f"probe585_ui_{RUN}.log")
print(f"# BASE={BASE} run={RUN} PGMODE={PGMODE} RUN_TS={datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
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

def shot(name):
    pg.screenshot(path=os.path.join(WORK, "shots", f"585_{RUN}_{name}.png"))

def sql(q):
    if PGMODE == "ssh70":
        import shlex
        args = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "vodserver@172.16.0.70",
                "PGPASSWORD=rcpq_dev psql -h localhost -U rcpq -d rainbow_rcpq -tAc " + shlex.quote(q)]
    else:
        args = ["psql", "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq", "-tAc", q]
    r = subprocess.run(args, capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        w(f"SQL-ERR {q[:80]} {(r.stderr or '').strip()[:120]}")
    return (r.stdout or "").strip()

def http_status_login(user, password):
    req = urllib.request.Request(BASE.rstrip("/") + "/auth/login",
        data=json.dumps({"username": user, "password": password}).encode(),
        headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code

def ui_login(user, pw):
    pg.goto(BASE + "/login.html", wait_until="domcontentloaded")
    pg.fill("[data-testid=login-account]", user)
    pg.fill("[data-testid=login-password]", pw)
    pg.click("[data-testid=login-submit]")
    pg.wait_for_url("**/index.html*", timeout=8000)

def open_pwd_dlg():
    pg.click("[data-testid=pwd-btn]")
    pg.wait_for_selector("[data-testid=pwd-submit]", state="visible", timeout=6000)

def submit_expect_msg(msg, timeout_ms=6000):
    """点确认修改→等 pwd-msg 文本(轮询制·583 EP 关闭动画课同形)。"""
    pg.click("[data-testid=pwd-submit]")
    pg.wait_for_selector(f"[data-testid=pwd-msg]:has-text('{msg}')", state="visible",
                         timeout=timeout_ms)

ERR = {"pageerror": 0}

with sync_playwright() as p:
    browser = p.chromium.launch(args=["--no-sandbox"])
    pg = browser.new_context().new_page()
    pg.on("pageerror", lambda e: (ERR.__setitem__("pageerror", ERR["pageerror"] + 1),
                                  w("PAGEERROR " + str(e)[:200])))

    # ── S1 夹具 ──
    import base64, hashlib
    salt = os.urandom(16)
    dk = hashlib.pbkdf2_hmac("sha256", OLD_PW.encode(), salt, 120000, dklen=32)
    b64 = lambda b: base64.b64encode(b).decode()
    stored = f"pbkdf2$120000${b64(salt)}${b64(dk)}"
    sql(f"DELETE FROM wb_auth_user WHERE account='{ACC}'")
    sql(f"INSERT INTO wb_auth_user (account, aae011, aae019, password_hash, enabled) "
        f"VALUES ('{ACC}', '585probe', '585改密夹具', '{stored}', '1')")
    ok("S1", "probe585 夹具在册", sql(f"SELECT count(*) FROM wb_auth_user WHERE account='{ACC}'") == "1")

    aud0 = int(sql(f"SELECT count(*) FROM wb_audit_log WHERE action='auth:password_change' AND target='{ACC}'") or 0)

    # ── W1 UI 登录 probe585 ──
    ui_login(ACC, OLD_PW)
    pg.wait_for_selector("[data-testid=pwd-btn]", state="visible", timeout=8000)
    ok("W1", "UI 登录落 index+改密入口可见(守卫开会话区)", "/index.html" in pg.url)
    ok("W1", "「改密」键文本", pg.locator("[data-testid=pwd-btn]").inner_text().strip() == "改密")

    # ── W2 弹窗渲染 ──
    open_pwd_dlg()
    dlg = pg.locator(".el-dialog:visible", has_text="修改口令")
    ok("W2", "弹窗标题「修改口令」", dlg.count() == 1)
    for tid in ("pwd-old", "pwd-new", "pwd-new2", "pwd-cancel", "pwd-submit"):
        ok("W2", f"字段 {tid} 可见", pg.locator(f"[data-testid={tid}]:visible").count() >= 1)

    # ── W3 必填门(客户端·零服务端调用) ──
    submit_expect_msg("旧口令与新口令均必填")
    ok("W3", "全空提交→必填提示", True)
    pg.fill("[data-testid=pwd-old]", OLD_PW)

    # ── W4 一致性门 ──
    pg.fill("[data-testid=pwd-new]", NEW_PW)
    pg.fill("[data-testid=pwd-new2]", NEW_PW + "x")
    submit_expect_msg("两次输入的新口令不一致")
    ok("W4", "两次不一致→一致性提示", True)

    # ── W5 长度门 ──
    pg.fill("[data-testid=pwd-new]", "short")
    pg.fill("[data-testid=pwd-new2]", "short")
    submit_expect_msg("新口令下限 8 字符")
    ok("W5", "<8→长度提示", True)
    shot("client_checks")

    # ── W6 服务端 400 旧口令错 ──
    pg.fill("[data-testid=pwd-new]", NEW_PW)
    pg.fill("[data-testid=pwd-new2]", NEW_PW)
    pg.fill("[data-testid=pwd-old]", OLD_PW + "wrong")
    submit_expect_msg("旧口令不正确", timeout_ms=15000)
    ok("W6", "旧口令错→error alert", "el-alert--error" in
       (pg.locator("[data-testid=pwd-msg]").get_attribute("class") or ""))
    shot("server_old_wrong")

    # ── W7 服务端成功形 ──
    pg.fill("[data-testid=pwd-old]", OLD_PW)
    submit_expect_msg("口令已修改——下次登录生效", timeout_ms=15000)
    ok("W7", "成功→success alert「下次登录生效」", "el-alert--success" in
       (pg.locator("[data-testid=pwd-msg]").get_attribute("class") or ""))
    shot("server_success")
    pg.click("[data-testid=pwd-cancel]")
    pg.wait_for_selector("[data-testid=pwd-submit]", state="hidden", timeout=6000)
    ok("W7", "取消键收窗", True)

    # ── WA audit 留痕(UI 提交腿) ──
    aud1 = int(sql(f"SELECT count(*) FROM wb_audit_log WHERE action='auth:password_change' AND target='{ACC}'") or 0)
    ok("WA", "audit 行 +1(UI 提交留痕)", aud1 == aud0 + 1, f"before={aud0} after={aud1}")

    # ── W8 API 复证凭据真轮换 ──
    st_old = http_status_login(ACC, OLD_PW)
    st_new = http_status_login(ACC, NEW_PW)
    ok("W8", "旧口令登录 401+新口令登录 200", st_old == 401 and st_new == 200,
       f"old={st_old} new={st_new}")

    # ── W9 守卫关 18081 入口恒在(仅 local 形·不提交·jiaq 口令零碰) ──
    if "localhost" in BASE or "127.0.0.1" in BASE:
        pg.click("[data-testid=logout-btn]")
        pg.wait_for_url("**login.html*", timeout=8000)
        base81 = BASE.rsplit(":", 1)[0] + ":18081"
        pg.goto(base81 + "/login.html", wait_until="domcontentloaded")
        pg.fill("[data-testid=login-account]", "jiaq")
        pg.fill("[data-testid=login-password]", PW)
        pg.click("[data-testid=login-submit]")
        pg.wait_for_url("**/index.html*", timeout=8000)
        pg.wait_for_selector("[data-testid=pwd-btn]", state="visible", timeout=8000)
        ok("W9", "守卫关 18081 改密入口恒在(双态·不提交)", True)

    browser.close()

ok("Z1", "零 pageerror", ERR["pageerror"] == 0, f"errors={ERR['pageerror']}")

# S9 清场
sql(f"DELETE FROM wb_auth_user WHERE account='{ACC}'")
ok("S9", "probe585 清场残 0", sql(f"SELECT count(*) FROM wb_auth_user WHERE account='{ACC}'") == "0")

w(f"DONE PASS={NP} FAIL={NF}")
out.close()
sys.exit(1 if NF else 0)
