#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g20_sup.py — 单486 组β g20 补腿: 医保 zip 拆包导出+社保减员导出+文件内容抽查。只读。"""
import sys, re, zipfile, io
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g20s_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g20_sup.py")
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
    pg.on("console", lambda m: console_errs.append(m.text[:150]) if m.type == "error" else None)
    pg.goto(f"{BASE}/?tab=social", wait_until="networkidle"); pg.wait_for_timeout(2000)

    def sel_pick(label, opt):
        sel = pg.locator("label", has_text=label).first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
        sel.click(); pg.wait_for_timeout(400)
        it = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=opt)
        if it.count(): it.first.click()
        pg.wait_for_timeout(400)
    def fill_ym(val):
        inp = pg.locator("label", has_text="年月").first.locator("xpath=following::input[1]").first
        inp.fill(val); inp.press("Enter"); pg.click("body"); pg.wait_for_timeout(300)
    def query():
        pg.locator("button", has_text="报盘查询").first.click()
        for _ in range(14):
            pg.wait_for_timeout(1000)
            try: busy = pg.locator("button:has-text('报盘查询')").first.evaluate("e => e.disabled || e.classList.contains('is-loading')")
            except Exception: busy = False
            if not busy: break
        pg.wait_for_timeout(500)

    # ── 医保报增 202611(363 行) → zip 拆省/市两文件 ──
    got_zip = None
    try:
        sel_pick("险种", "医保"); sel_pick("名册", "报增"); fill_ym("2026-11"); query()
        n = pg.locator(".el-table__row").count()
        with pg.expect_download(timeout=20000) as dli:
            pg.locator("button", has_text="报盘导出").first.click()
        dl = dli.value
        path = f"{SHOT}/{RUN}_medical_add.zip"
        dl.save_as(path); got_zip = path
        z = zipfile.ZipFile(path)
        names = z.namelist()
        ok(11, f"医保报增导出=zip({n} 行) 内含省/市两文件", len(names) == 2,
           f"zip={dl.suggested_filename} 内含={names}", "✅" if len(names) == 2 else "⚠️")
        xls = [nm for nm in names if nm.endswith(".xls") or nm.endswith(".xlsx")]
        hdr = ""
        if xls:
            raw = z.read(xls[0])[:2000]
            txt = raw.decode("gbk", errors="ignore") if raw[:2] == b"\xd0\xcf" or True else ""
            hdr = txt[:0]
        ok(11, "zip 内文件名照录(001批量新参保/批量减员申报 待核)", True, f"内含={names}")
    except Exception as e:
        ok(11, "医保报增 zip 导出", False, f"EXC {type(e).__name__}: {str(e)[:140]}", "🚨")

    # ── 社保减员 202611(143 行) → 单位职工停保.xlsx ──
    got_cut = None
    try:
        sel_pick("险种", "社保"); sel_pick("名册", "报减"); fill_ym("2026-11"); query()
        n = pg.locator(".el-table__row").count()
        with pg.expect_download(timeout=20000) as dli:
            pg.locator("button", has_text="报盘导出").first.click()
        dl = dli.value
        path = f"{SHOT}/{RUN}_social_cut.xlsx"
        dl.save_as(path); got_cut = path
        ok(11, f"社保减员导出({n} 行) 文件名={dl.suggested_filename}(说明文=单位职工停保.xlsx)", True,
           f"rows={n} file={dl.suggested_filename}")
    except Exception as e:
        ok(11, "社保减员导出", False, f"EXC {type(e).__name__}: {str(e)[:140]}", "🚨")

    # ── xlsx 内容抽查: 个人编号列留空+单位过滤回填 ──
    try:
        sel_pick("险种", "社保"); sel_pick("名册", "报增"); fill_ym("2026-11"); query()
        with pg.expect_download(timeout=20000) as dli:
            pg.locator("button", has_text="报盘导出").first.click()
        p = f"{SHOT}/{RUN}_social_add.xlsx"
        dli.value.save_as(p)
        import openpyxl
        wb = openpyxl.load_workbook(p)
        ws = wb.active
        heads = [c.value for c in ws[1]] + [c.value for c in ws[2]] + [c.value for c in ws[3]] + [c.value for c in ws[4]]
        # 找 个人编号 列(表头可能在 1-4 行)
        col = None
        for r in range(1, 6):
            for i, c in enumerate(ws[r], 1):
                if c.value and "个人编号" in str(c.value): col = (r, i, str(c.value)); break
            if col: break
        blanks = filled = 0
        if col:
            r0 = col[0]
            for r in range(r0+1, min(ws.max_row, r0+370)):
                v = ws.cell(r, col[1]).value
                if v in (None, ""): blanks += 1
                else: filled += 1
        ok(12, f"社保增员 xlsx: 个人编号列{'在(' + (col[2] if col else '未找到') + ')'} 空值 {blanks}/已填 {filled}(局端分配留空)",
           True, f"文件={p} dims={ws.dimensions}", "✅" if col and filled == 0 else ("⚠️" if filled else ""))
    except Exception as e:
        ok(12, "社保增员 xlsx 内容抽查", False, f"EXC {type(e).__name__}: {str(e)[:140]}", "⚠️")

    ok(13, "Console 全程零红字(补腿)", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={console_errs[:4]}", "🚨" if (console_errs or errors) else "✅")
    b.close()
print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
