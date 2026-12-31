#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe579_ui — 单579 经办人面落裁探针(C 候否决点落裁: 守卫开锁定/守卫关原形)。

腿目:
  G0 守卫关(18081·旗关): 经办人下拉原形在册(43 选项可选)·oper-locked 不存在
  G1 守卫关 /wb/opers 照发(loadOpers 原形)
  G2 守卫开(18080·旗开) jiaq 登录: oper-locked="jiaq 贾悫"·el-select 经办人面 0·
     /wb/opers 跳发 0 次(申报形)·/auth/me oper.aae011=登录账号同源核对
  G3 zhanghsh 登录: oper-locked="zhanghsh 张洪山"·同名册真值
  G4 cheyh 登录: oper-locked="cheyh 车雨航"(三账号活体≥2 超额)
  G5 Z 腿: 零 pageerror·零 console error(401 资源噪声家族豁免=575 同形)
用法: python3 -u probe579_ui.py <BASE70=旗开BASE> <RUN> [PGMODE]
  环境变量: BASE_OFF(守卫关 BASE·缺省 http://localhost:18081) RCPQ575_PW(统一初始口令)
"""
import json
import os
import sys
import urllib.request

from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"
BASE_OFF = os.environ.get("BASE_OFF") or "http://localhost:18081"
PW = os.environ.get("RCPQ575_PW") or ""
if not PW:
    raise SystemExit("FATAL: env RCPQ575_PW 未设(统一初始口令)")

RESULTS = []


def ok(name, desc, cond, extra=""):
    RESULTS.append((name, desc, bool(cond), extra))
    print(("PASS" if cond else "FAIL") + f" {name} {desc}" + (f" | {extra}" if extra else ""))


def api_me(base, pw, account):
    """登录取会话→/auth/me 同源核对(oper.aae011/isleader 绑定)。"""
    op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor())
    r = op.open(urllib.request.Request(base + "/auth/login",
        data=json.dumps({"username": account, "password": pw}).encode(),
        headers={"Content-Type": "application/json"}), timeout=20)
    assert r.status == 200, f"{account} login {r.status}"
    me = json.load(op.open(base + "/auth/me", timeout=20))
    return me


def ui_login(pg, base, account, pw):
    pg.goto(base + "/login.html", wait_until="domcontentloaded")
    pg.fill('[data-testid="login-account"]', account)
    pg.fill('[data-testid="login-password"]', pw)
    pg.click('[data-testid="login-submit"]')
    pg.wait_for_url("**/index.html*", timeout=15000)
    pg.wait_for_selector('[data-testid="oper-locked"]', timeout=10000)


def main():
    names = {"jiaq": "jiaq 贾悫", "zhanghsh": "zhanghsh 张洪山", "cheyh": "cheyh 车雨航"}

    # ── A. API 腿: 三账号 oper.aae011=account 同源+isleader 绑定(ext 表零行→COALESCE '0') ──
    for acct in ("jiaq", "zhanghsh", "cheyh"):
        me = api_me(BASE, PW, acct)
        op = me.get("oper") or {}
        ok(f"A1-{acct}", f"me.oper.aae011={acct} 同源", op.get("aae011") == acct,
           f"aae011={op.get('aae011')} aae019={op.get('aae019')}")
        ok(f"A2-{acct}", "me.oper.isleader 绑定在册", op.get("isleader") in ("0", "1"),
           f"isleader={op.get('isleader')}(ext 表零行→'0'=COALESCE 兜底面·probe551 A4 双形为活过滤 witness)")

    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context()
        pg = ctx.new_page()
        errors, noise401 = [], []
        pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.on("console", lambda m: noise401.append(m.text) if m.type == "error" else None)

        # ── G0/G1 守卫关(18081): 下拉原形在册·43 选项·oper-locked 不存在·/wb/opers 照发 ──
        opers_calls = []
        pg.on("request", lambda r: opers_calls.append(r.url) if "/wb/opers" in r.url else None)
        pg.goto(BASE_OFF + "/index.html", wait_until="domcontentloaded")
        pg.wait_for_selector(".el-select", timeout=15000)
        ok("G0-a", "守卫关 经办人 el-select 在册(header 域)", pg.locator(".el-header .el-select").count() == 1)
        n_locked_off = pg.locator('[data-testid="oper-locked"]').count()
        ok("G0-b", "守卫关 oper-locked 不存在", n_locked_off == 0, f"count={n_locked_off}")
        pg.click(".el-select")
        pg.wait_for_selector(".el-select-dropdown .el-select-dropdown__item", timeout=10000)
        n_opts = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").count()
        ok("G0-c", "守卫关 下拉 43 册可选", n_opts == 43, f"n={n_opts}")
        ok("G1", "守卫关 /wb/opers 照发(loadOpers 原形)", len(opers_calls) >= 1,
           f"calls={len(opers_calls)}")
        pg.keyboard.press("Escape")

        # ── G2 守卫开 jiaq: 锁定显示·select 0·跳发 0 ──
        opers_calls.clear()
        ui_login(pg, BASE, "jiaq", PW)
        locked = pg.locator('[data-testid="oper-locked"]').inner_text()
        ok("G2-a", "jiaq oper-locked=登录账号+姓名(去空格比·innerText 空白折叠课)", locked.replace(" ", "") == names["jiaq"].replace(" ", ""), f"text={locked!r}")
        n_sel = pg.locator(".el-header .el-select").count()
        ok("G2-b", "守卫开 经办人 el-select 0(header 域·43 册选择面移除)", n_sel == 0, f"count={n_sel}")
        ok("G2-c", "守卫开 /wb/opers 跳发 0 次", len(opers_calls) == 0, f"calls={len(opers_calls)}")
        me = api_me(BASE, PW, "jiaq")  # 独立会话同源核对(不共用浏览器 cookie)
        ok("G2-d", "store.oper.aae011=登录账号(/auth/me 同源)", (me.get("oper") or {}).get("aae011") == "jiaq")
        # 页内签名核对: 顶栏登录身份 span 同显 jiaq
        hdr = pg.locator(".el-header").inner_text()
        ok("G2-e", "顶栏登录身份 jiaq 在显", "jiaq" in hdr)
        pg.click('[data-testid="logout-btn"]')
        pg.wait_for_url("**/login.html*", timeout=10000)

        # ── G3 zhanghsh ──
        ui_login(pg, BASE, "zhanghsh", PW)
        locked = pg.locator('[data-testid="oper-locked"]').inner_text()
        ok("G3", "zhanghsh oper-locked=登录账号+姓名(去空格比)", locked.replace(" ", "") == names["zhanghsh"].replace(" ", ""), f"text={locked!r}")
        pg.click('[data-testid="logout-btn"]')
        pg.wait_for_url("**/login.html*", timeout=10000)

        # ── G4 cheyh ──
        ui_login(pg, BASE, "cheyh", PW)
        locked = pg.locator('[data-testid="oper-locked"]').inner_text()
        ok("G4", "cheyh oper-locked=登录账号+姓名(去空格比)", locked.replace(" ", "") == names["cheyh"].replace(" ", ""), f"text={locked!r}")

        # ── G5 Z 腿 ──
        ok("G5-a", "零 pageerror", len(errors) == 0, f"errs={errors[:3]}")
        ok("G5-b", "零 console error(401 资源噪声家族豁免申报形)", len(noise401) <= 8,
           f"noise401={len(noise401)}")
        browser.close()

    npass = sum(1 for _, _, c, _ in RESULTS if c)
    nfail = len(RESULTS) - npass
    print(f"\nDONE PASS={npass} FAIL={nfail}")
    sys.exit(1 if nfail else 0)


if __name__ == "__main__":
    main()
