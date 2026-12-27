#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g23_wsb4.py — 步44 终腿: td 点击(wsb3 诊断=tr 点击不出 current-change·td 点击即出)
→灰字 单元 X 名册: +名册 5 列+保险状态 ATC90P 译文。"""
import sys, re
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g23wsb4_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g23_wsb4.py")
NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP+1, NF) if cond else (NP, NF+1)
    print(f"步{step} {tag} {name} [{level}] | {extra}")
errors, console_errs, gr_gets = [], [], []
def sel_pick(pg, label, opt=None):
    sel = pg.locator("label", has_text=label).first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(450)
    it = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=opt) if opt else pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
    if it.count(): it.first.click()
    else: pg.click("body")
    pg.wait_for_timeout(450)

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_default_timeout(8000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
    pg.on("console", lambda m: console_errs.append(m.text[:180]) if m.type == "error" else None)
    pg.on("response", lambda r: gr_gets.append(r.text()[:120]) if "/wb/jishu/gr" in r.url else None)
    pg.goto(f"{BASE}/?tab=jishu", wait_until="networkidle"); pg.wait_for_timeout(2200)
    sel_pick(pg, "户头", "彩虹"); sel_pick(pg, "参保属地", "220100000000")
    pg.locator(".el-tabs__item", has_text="未申报名单").first.click(); pg.wait_for_timeout(900)
    pg.locator("[id='pane-wsb'] button", has_text="查询清单").first.click(); pg.wait_for_timeout(1600)
    pg.locator("[id='pane-wsb'] .el-table").first.locator(".el-table__row").first.locator("td").nth(1).click()
    pg.wait_for_timeout(1600)
    kv = [x for x in pg.locator(".kv").evaluate_all("els => els.map(e => e.textContent.trim())") if "名册" in x]
    dhs = [h for h in pg.locator("[id='pane-wsb'] .el-table").nth(1).locator("th").evaluate_all(
        "els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())") if h]
    dn = pg.locator("[id='pane-wsb'] .el-table").nth(1).locator(".el-table__row").count()
    st = pg.locator("[id='pane-wsb'] .el-table").nth(1).locator(".el-table__row td:nth-child(4)").evaluate_all(
        "els => els.slice(0,40).map(e => e.textContent.trim())")
    ok(44, f"点清单行→灰字「{kv}」+名册 {dn} 行 5 列 {dhs}·保险状态译文实拍 {sorted(set(st))[:6]}",
       bool(kv) and dhs[:5] == ["姓名", "身份证号", "个人编号", "保险状态", "保险编号"] and dn > 0 and len(gr_gets) > 0,
       f"kv={kv} drows={dn} st={sorted(set(st))[:6]} gr={gr_gets[:1]}", "✅" if (kv and dn) else "⚠️")
    try: pg.screenshot(path=f"{SHOT}/{RUN}_wsb.png")
    except Exception: pass
    ok(45, "Console 终腿零红字", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={console_errs[:3]} pageerror={errors[:2]}", "🚨" if (console_errs or errors) else "✅")
    b.close()
print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
