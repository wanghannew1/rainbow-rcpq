#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g22c.py — 22册 步24/25 复测(前置: 选中行→②区现形; 纯读+页面态选下拉·零服务端)。"""
import sys, re
from playwright.sync_api import sync_playwright
BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g22c_70"
print(f"# BASE={BASE} run={RUN} script=ui486_g22c.py")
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
        # 步24 作用域=变更线组
        grp = pg.locator("label", has_text="变更线").first.locator("xpath=following::*[contains(@class,'el-radio-group')][1]").first
        radios = grp.locator(".el-radio-button").evaluate_all("els => els.map(e => [e.textContent.trim(), e.className])")
        checked = [t for t, c in radios if "is-active" in c]
        sel = pg.locator("label", has_text="新参保地").first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
        ok(24, "变更线组默认亮 公积金(bgXz='3')+新参保地默认 229900000000(作用域=变更线组)",
           checked == ["公积金"] and "229900000000" in sel.inner_text(),
           f"radios={radios} checked={checked} 新参保地={sel.inner_text()!r}",
           "" if checked == ["公积金"] else "⚠️")
        # 步25 下拉过滤换选(页面态零服务端)
        sel.click(); pg.wait_for_timeout(500)
        ip = sel.locator("input").first
        ip.fill("长春"); pg.wait_for_timeout(1000)
        it = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="长春")
        opts = it.evaluate_all("els => els.slice(0,8).map(e => e.textContent.trim())")
        fmt_ok = bool(opts) and all(re.match(r"^.+ \d{12}$", o) for o in opts)
        tgt = next((o for o in opts if not o.rstrip().endswith("220100000000")), "")
        picked = ""
        if tgt:
            try:
                pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=tgt).first.click()
                pg.wait_for_timeout(600)
            except Exception:
                ip.press("Enter"); pg.wait_for_timeout(600)
            picked = sel.inner_text()
        ok(25, f"选项=地区名+空格+代码(filter 长春 {len(opts)} 项 fmt={fmt_ok})·换选非原属地={picked!r}",
           bool(opts) and fmt_ok and picked and "220100000000" not in picked,
           f"opts={opts[:5]} picked={picked!r}", "" if (opts and fmt_ok and picked) else "⚠️")
    except Exception as e:
        ok(0, "步24/25 复测", False, f"EXC {type(e).__name__}: {str(e)[:140]}", "🚨")
    ok(27, "Console 零红字(复测c)", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={console_errs[:4]}", "🚨" if (console_errs or errors) else "✅")
    b.close()
print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
