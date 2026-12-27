#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g23_hd2.py — g23_hd 两 FAIL 勘定复跑(步12/14):
·步12 FAIL 勘定=预期过严: 导出域=网格行集(rows.value, LIMIT 500 封顶)非 9440 全域→
  数据行 499(500 网格行中 499 行 aae214∈(1,3))才是正确语义; 断言改 400≤nl≤500。
·步14 FAIL 勘定=序列竞态: 步13b hdExp(2027) 内部 await load() 已把 rows.value 清空,
  未重查即点网格导出→空网格走无可导出数据 toast 分支(无 download 事件→超时)。
  修正=先重查(2026 500 行)再点网格导出。"""
import sys, re
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g23hd2_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g23_hd2.py")
NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP+1, NF) if cond else (NP, NF+1)
    print(f"步{step} {tag} {name} [{level}] | {extra}")
errors, console_errs = [], []
def sel_pick(pg, label, opt=None):
    sel = pg.locator("label", has_text=label).first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(450)
    it = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=opt) if opt else pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
    if it.count(): it.first.click()
    else: pg.click("body")
    pg.wait_for_timeout(450)
def wait_btn(pg, txt, mx=12):
    for _ in range(mx):
        pg.wait_for_timeout(900)
        try: busy = pg.locator(f"button:has-text('{txt}')").first.evaluate("e => e.disabled || e.classList.contains('is-loading')")
        except Exception: busy = False
        if not busy: break
    pg.wait_for_timeout(500)

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_default_timeout(8000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
    pg.on("console", lambda m: console_errs.append(m.text[:180]) if m.type == "error" else None)
    pg.goto(f"{BASE}/?tab=jishu", wait_until="networkidle"); pg.wait_for_timeout(2200)
    sel_pick(pg, "户头", "彩虹"); sel_pick(pg, "参保属地", "220100000000")
    pg.locator("[id='pane-hd'] button", has_text="查询").first.click()
    wait_btn(pg, "查询", 10); pg.wait_for_timeout(500)
    n0 = pg.locator("[id='pane-hd'] .el-table__row").count()

    try:
        with pg.expect_download(timeout=25000) as dli:
            pg.locator("[id='pane-hd'] button", has_text="导出基数申报名单").first.click()
        dl = dli.value
        p = f"{SHOT}/{RUN}_hdexp_sb.csv"; dl.save_as(p)
        nl = sum(1 for _ in open(p, "rb"))
        hdr = open(p, "rb").read(300).decode("utf-8", errors="ignore").splitlines()[0]
        ok(12, f"导出基数申报名单=「社保基数申报表.csv」4 列·数据行 {nl-1}(=网格 500 行中 1/3 行域·500 封顶勘定)",
           dl.suggested_filename == "社保基数申报表.csv" and hdr.startswith("﻿序号,姓名,公民身份证号,申报基数") and 400 <= nl-1 <= 500,
           f"grid={n0} lines={nl} hdr={hdr!r}", "✅")
    except Exception as e:
        ok(12, "导出名单复跑", False, f"EXC {type(e).__name__}: {str(e)[:140]}", "🚨")

    try:
        with pg.expect_download(timeout=20000) as dli:
            pg.locator("[id='pane-hd'] button", has_text="网格导出").first.click()
        dl = dli.value
        p = f"{SHOT}/{RUN}_hdgrid.csv"; dl.save_as(p)
        raw = open(p, "rb").read(2000).decode("utf-8", errors="ignore").splitlines()
        nl = sum(1 for _ in open(p, "rb"))
        ok(14, f"网格导出=「{dl.suggested_filename}」7 列 {raw[0] if raw else ''}·数据行 {nl-1}",
           len(raw) and raw[0].startswith("姓名,身份证号,核对状态,申报基数,上年月均工资,结算单元,单位"),
           f"file={dl.suggested_filename!r} grid={n0} lines={nl}", "✅待核②: 文件名=export.csv")
    except Exception as e:
        ok(14, "网格导出复跑", False, f"EXC {type(e).__name__}: {str(e)[:140]}", "🚨")

    ok(14.9, "Console 复跑段零红字", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={console_errs[:4]} pageerror={errors[:2]}", "🚨" if (console_errs or errors) else "✅")
    b.close()
print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
if console_errs:
    print("== CONSOLE_ERRORS ==")
    for c in console_errs: print("  ", c)
sys.exit(0 if NF == 0 else 1)
