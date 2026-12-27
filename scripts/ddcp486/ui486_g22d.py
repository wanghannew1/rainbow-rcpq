#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g22d.py — 22册 步25 终腿: 全量下拉实拍+非原属地换选(页面态·零服务端)。"""
import sys, re
from playwright.sync_api import sync_playwright
BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g22d_70"
print(f"# BASE={BASE} run={RUN} script=ui486_g22d.py")
NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP+1, NF) if cond else (NP, NF+1)
    print(f"步{step} {tag} {name} [{level}] | {extra}")
errors, console_errs = [], []
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_default_timeout(8000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
    pg.on("console", lambda m: console_errs.append(m.text[:180]) if m.type == "error" else None)
    pg.goto(f"{BASE}/?tab=insure", wait_until="networkidle"); pg.wait_for_timeout(2000)
    try:
        inp = pg.locator("label", has_text="员工(姓名/身份证/合同号)").first.locator("xpath=following::input[1]").first
        inp.fill("220102199611050155")
        pg.locator("button", has_text="搜索合同").first.click(); pg.wait_for_timeout(1500)
        rows = pg.locator(".el-table").nth(0).locator(".el-table__row")
        idx = next((i for i in range(rows.count()) if "10000012" in rows.nth(i).inner_text()), -1)
        rows.nth(idx).click(); pg.wait_for_timeout(900)
        sel = pg.locator("label", has_text="新参保地").first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
        sel.click(); pg.wait_for_timeout(700)
        it = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
        allopts = it.evaluate_all("els => els.map(e => e.textContent.trim())")
        ok(25, f"全量下拉 {len(allopts)} 项(字典实拍)", len(allopts) > 1, f"all={allopts[:12]}", "" if allopts else "⚠️下拉空=已知保底")
        tgt = next((o for o in allopts if not o.rstrip().endswith("220100000000")), "")
        picked = ""
        if tgt:
            pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=tgt).first.click()
            pg.wait_for_timeout(600)
            picked = sel.inner_text()
        ok(25, f"换选非原属地={picked!r}(原=220100000000·页面态零服务端)", bool(picked) and "220100000000" not in picked,
           f"picked={picked!r}", "" if picked else "⚠️")
    except Exception as e:
        ok(0, "步25 终腿", False, f"EXC {type(e).__name__}: {str(e)[:140]}", "🚨")
    ok(27, "Console 零红字(复测d)", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={console_errs[:4]}", "🚨" if (console_errs or errors) else "✅")
    b.close()
print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
