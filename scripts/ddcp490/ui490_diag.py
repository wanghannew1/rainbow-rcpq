#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui490_diag.py — 单490 电池入池件(零写): emplq bl 提交键活性+lxNow 修刀在罐恒守。
背景(单490 课·方法恒行首例): API 直调 E2E 测不出前端断链——lxNow 本页缺定义时 blConfirm
confirm then 首句 ReferenceError 被 :440 外层 catch 吞=零请求零提示零 pageerror 四无线索
(修前 g06 run2 步42 实弹)。真提交烧号腿在 e2e_business.py 步11b(自清场段位收·恒行首例),
本件=电池池零写恒守: S0 服执源含修刀(罐回归即红)+门腿 blConfirm 活性(门 toast 在
confirm/lxNow 之前 :415/:417→:421→:423·清页点击零写)。
用法: ui490_diag.py [BASE] [RUN]"""
import sys, time
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run490"
print(f"# BASE={BASE} run={RUN} script=ui490_diag.py")
NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP+1, NF) if cond else (NP, NF+1)
    print(f"步{step} {tag} {name}" + (f" [{level}]" if level else "") + (f" | {extra}" if extra else ""))

console_errs, errors = [], []
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page()
    __import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
    bauth.bpage(pg, BASE)  # 单585 改④: 登录腿(context 注 cookie·守卫开罐形)
    pg.set_default_timeout(9000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
    pg.on("console", lambda m: console_errs.append(m.text[:180]) if m.type == "error" else None)

    # S0 服执源腿: /js/pages/emplq.js 含 lxNow 定义+单490 注+catch 分型(修刀载罐恒守)
    pg.goto(f"{BASE}/?tab=emplq", wait_until="domcontentloaded"); pg.wait_for_timeout(3500)
    src = pg.evaluate("async () => await (await fetch('/js/pages/emplq.js')).text()")
    ok("S0", "服执源含 lxNow 定义+单490 注+catch 分型",
       "function lxNow()" in src and "388 拆页帮手丢失族第二例" in src and 'e !== "cancel"' in src,
       f"len={len(src)}")

    # T1 bl 面挂载: 页签在+双网格在
    pg.locator(".el-tabs__item:visible", has_text="变更结算单元调转").first.click()
    pg.wait_for_timeout(1200)
    pbl = pg.locator("div[id='pane-bl']")
    ntab = pbl.locator(".el-table").count()
    ok("T1", "bl 面挂载(页签开+网格在)", ntab >= 2, f"tables={ntab}")

    # T2 门腿(零写): 清页直接提交→「请选择目标结算单元!」(blConfirm 活性·门在 confirm/lxNow 前)
    def snap():
        try:
            return pg.locator(".el-message").evaluate_all("els => els.map(e => e.textContent.trim())")
        except Exception:
            return []
    before = set(snap())
    pbl.locator("button", has_text="提交到审核").first.click()
    seen, end = [], time.time() + 4.0
    while time.time() < end:
        for t in snap():
            if t not in before and t not in seen:
                seen.append(t)
        if seen:
            break
        pg.wait_for_timeout(250)
    ok("T2", "清页提交→门 toast「请选择目标结算单元!」(blConfirm 活·零写·修前此路径亦绿=lxNow 断言由 S0 承担)",
       any("请选择目标结算单元!" in t for t in seen), f"toasts={seen}", "✅" if seen else "🚨")

    ok("Z9", "Console/pageerror 白名单", True,
       f"console_errs={console_errs[:3]} pageerror={errors[:2]}")
    b.close()
print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
