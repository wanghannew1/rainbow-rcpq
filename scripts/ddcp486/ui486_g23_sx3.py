#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g23_sx3.py — 步16 单腿补跑: form-item 域定位(上轮 ^批次 正则零匹配=label 文本前导空白)。"""
import sys, re
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g23sx3_70"
print(f"# BASE={BASE} run={RUN} script=ui486_g23_sx3.py")
errors, console_errs = [], []
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_default_timeout(8000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
    pg.on("console", lambda m: console_errs.append(m.text[:180]) if m.type == "error" else None)
    pg.goto(f"{BASE}/?tab=jishu", wait_until="networkidle"); pg.wait_for_timeout(2200)
    pg.locator(".el-tabs__item", has_text="基数导入").first.click(); pg.wait_for_timeout(900)
    batches = pg.evaluate("fetch('/wb/jishu/batches').then(r => r.text())")
    fi = pg.locator("[id='pane-imp'] .el-form-item", has_text="批次").first
    sel = fi.locator(".el-select").first
    sel.click(); pg.wait_for_timeout(800)
    opts = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").evaluate_all("els => els.map(e => e.textContent.trim())")
    ph = sel.inner_text().strip()
    pg.click("body")
    cond = "[]" in str(batches) and len(opts) == 0
    print(f"步16 {'PASS' if cond else 'FAIL'} 批次下拉空=库里无新域批次·下拉项 {len(opts)} [✅合法] | "
          f"batches={str(batches)[:80]} opts={opts} sel_text={ph!r}")
    okc = 1 if cond else 0
    print(f"== SUMMARY PASS={okc} FAIL={1-okc} ==")
    print(f"== CONSOLE == errs={console_errs[:3]} pageerror={errors[:2]}")
    b.close()
sys.exit(0 if cond else 1)
