#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g23_sx2.py — g23_sx 五 FAIL 勘定复跑(步16/20/23/30/32):
·16: label 批次 .first 命中隐藏 pane-sx 同名 label(EP 隐藏 pane 留 DOM 课)→域内定位;
·20: 时刻列勾上后尾列 label=zh('aae036__ts')译文「经办日期(时分秒)」非字面 __ts→断言改译文;
·23/30: button 网格导出 .first 命中隐藏 pane-hd 同名钮→pane 域内定位(sx 域内 nth(0)=批次行导出);
·32: 审核标识下拉 teleport body 且未展开时无选项→先展开再读 :visible 项。"""
import sys, re
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g23sx2_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g23_sx2.py")
NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP+1, NF) if cond else (NP, NF+1)
    print(f"步{step} {tag} {name} [{level}] | {extra}")
errors, console_errs = [], []
def wait_btn(pg, txt, mx=8):
    for _ in range(mx):
        pg.wait_for_timeout(900)
        try: busy = pg.locator(f"button:has-text('{txt}')").first.evaluate("e => e.disabled || e.classList.contains('is-loading')")
        except Exception: busy = False
        if not busy: break
    pg.wait_for_timeout(500)
def dl_csv(pg, loc, path, tmo=20000):
    with pg.expect_download(timeout=tmo):
        loc.click()
    dl = pg.locator("download-dummy").first if False else None
    return None
def dl_csv2(pg, loc, path, tmo=20000):
    with pg.expect_download(timeout=tmo) as dli:
        loc.click()
    dl = dli.value
    dl.save_as(path)
    raw = open(path, "rb").read(3000).decode("utf-8", errors="ignore").splitlines()
    nl = sum(1 for _ in open(path, "rb"))
    return dl.suggested_filename, [h.strip() for h in raw[0].replace("﻿", "").split(",")], nl - 1

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_default_timeout(8000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
    pg.on("console", lambda m: console_errs.append(m.text[:180]) if m.type == "error" else None)
    pg.goto(f"{BASE}/?tab=jishu", wait_until="networkidle"); pg.wait_for_timeout(2200)

    # ══ 步16 批次下拉空(域内定位+展开读) ══
    try:
        pg.locator(".el-tabs__item", has_text="基数导入").first.click(); pg.wait_for_timeout(900)
        batches = pg.evaluate("fetch('/wb/jishu/batches').then(r => r.text())")
        sel = pg.locator("[id='pane-imp'] label", has_text=re.compile("^批次")).first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
        sel.click(); pg.wait_for_timeout(800)
        opts = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").evaluate_all("els => els.map(e => e.textContent.trim())")
        pg.click("body")
        ok(16, f"批次下拉空=库里无新域批次(batches={batches})·下拉项 {len(opts)}",
           "[]" in str(batches) and len(opts) == 0,
           f"batches={str(batches)[:80]} opts={opts}", "✅合法" if not opts else "⚠️")
    except Exception as e:
        ok(16, "批次下拉", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步18-20 前置: 手输 52616 查行 + 时刻列 ══
    try:
        inp = pg.locator("[id='pane-imp'] input[placeholder]").first
        inp.fill("52616"); pg.wait_for_timeout(300)
        pg.locator("[id='pane-imp'] button", has_text="查询批次行").first.click()
        wait_btn(pg, "查询批次行", 8)
        tgt = pg.locator("[id='pane-imp']").filter(has_text="时刻列").locator("label, .el-checkbox").filter(has_text="时刻列")
        tgt = pg.locator("[id='pane-imp'] .el-checkbox").filter(has_text="时刻列")
        if not tgt.count():
            tgt = pg.locator("[id='pane-imp'] label").filter(has_text="时刻列")
        tgt.first.click(); pg.wait_for_timeout(700)
        hs_on = pg.locator("[id='pane-imp'] .el-table th").evaluate_all("els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")
        tgt.first.click(); pg.wait_for_timeout(700)
        hs_off = pg.locator("[id='pane-imp'] .el-table th").evaluate_all("els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")
        on_tail, off_tail = hs_on[-1], hs_off[-1]
        ok(20, f"勾时刻列→尾列「{on_tail}」(zh 译文)·再去勾→尾列「{off_tail}」列消失",
           "经办日期" in on_tail and "__ts" not in off_tail and "经办日期" not in off_tail,
           f"on_tail={on_tail!r} off_tail={off_tail!r}", "✅" if ("经办日期" in on_tail and "经办日期" not in off_tail) else "⚠️")
    except Exception as e:
        ok(20, "时刻列复跑", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步23 批次行导出(域内钮) ══
    try:
        fn, cols, nl = dl_csv2(pg, pg.locator("[id='pane-imp'] button", has_text="网格导出").first, f"{SHOT}/{RUN}_imp_bp.csv")
        ok(23, f"网格导出=「{fn}」{len(cols)} 列·数据行 {nl}",
           fn == "基数批次行.csv" and len(cols) == 13,
           f"cols={cols}", "✅" if (fn == "基数批次行.csv" and len(cols) == 13) else "⚠️")
    except Exception as e:
        ok(23, "批次行导出", False, f"EXC {type(e).__name__}: {str(e)[:140]}", "🚨")

    # ══ 步27/30 前置: sx 批次 51533 查行 ══
    try:
        pg.locator(".el-tabs__item", has_text="公积金上下限").first.click(); pg.wait_for_timeout(900)
        u = pg.locator("[id='pane-sx'] label", has_text=re.compile("^批次")).first.locator("xpath=following::input[1]").first
        u.fill("51533"); pg.wait_for_timeout(300)
        pg.locator("[id='pane-sx'] button", has_text="查询批次行").first.click()
        wait_btn(pg, "查询批次行", 8)
        n = pg.locator("[id='pane-sx'] .el-table").first.locator(".el-table__row").count()
        fn, cols, nl = dl_csv2(pg, pg.locator("[id='pane-sx'] button", has_text="网格导出").first, f"{SHOT}/{RUN}_sx_bp.csv")
        ok(30, f"网格导出=「{fn}」{len(cols)} 列 {cols}·数据行 {nl}(批次行网格 {n} 行)",
           fn == "公积金上下限批次行.csv" and len(cols) == 11,
           f"cols={cols}", "✅" if (fn == "公积金上下限批次行.csv" and len(cols) == 11) else "⚠️")
    except Exception as e:
        ok(30, "上下限批次行导出", False, f"EXC {type(e).__name__}: {str(e)[:140]}", "🚨")

    # ══ 步32 审核标识选项(展开后读) ══
    try:
        h4 = pg.locator("[id='pane-sx'] h4").evaluate_all("els => els.map(e => e.textContent.trim())")
        ph = pg.locator("[id='pane-sx'] label", has_text="调整年月").first.locator("xpath=following::input[1]").first.evaluate("e => e.placeholder")
        sel = pg.locator("[id='pane-sx'] label", has_text="审核标识").first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
        sel.click(); pg.wait_for_timeout(800)
        opts = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").evaluate_all("els => els.map(e => e.textContent.trim())")
        pg.click("body")
        ok(32, f"审核台 h4={h4}·placeholder={ph!r}·审核标识三选项 {opts}",
           "审核台(TC0A)" in h4 and "如 202611" in ph
           and any("0 未审" in o for o in opts) and any("1 通过" in o for o in opts) and any("2 驳回" in o for o in opts),
           f"h4={h4} opts={opts}", "✅")
    except Exception as e:
        ok(32, "审核台分区", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    ok(40.9, "Console 复跑段零红字", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={console_errs[:4]} pageerror={errors[:2]}", "🚨" if (console_errs or errors) else "✅")
    b.close()
print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
if console_errs:
    print("== CONSOLE_ERRORS ==")
    for c in console_errs: print("  ", c)
sys.exit(0 if NF == 0 else 1)
