#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g23_wsb3.py — 步44 诊断: 行点击不出 current-change 的三种点击形态对比(td 点击/坐标点击/双击)。"""
import sys, re
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g23wsb3_70"
print(f"# BASE={BASE} run={RUN} script=ui486_g23_wsb3.py")
gr_gets = []
def sel_pick(pg, label, opt=None):
    sel = pg.locator("label", has_text=label).first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(450)
    it = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=opt) if opt else pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
    if it.count(): it.first.click()
    else: pg.click("body")
    pg.wait_for_timeout(450)

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_default_timeout(8000)
    pg.on("response", lambda r: gr_gets.append(r.text()[:150]) if "/wb/jishu/gr" in r.url else None)
    pg.goto(f"{BASE}/?tab=jishu", wait_until="networkidle"); pg.wait_for_timeout(2200)
    sel_pick(pg, "户头", "彩虹"); sel_pick(pg, "参保属地", "220100000000")
    pg.locator(".el-tabs__item", has_text="未申报名单").first.click(); pg.wait_for_timeout(900)
    pg.locator("[id='pane-wsb'] button", has_text="查询清单").first.click(); pg.wait_for_timeout(1600)
    row = pg.locator("[id='pane-wsb'] .el-table").first.locator(".el-table__row").first

    print("-- 形态1: td 点击 --")
    try:
        row.locator("td").nth(1).click(timeout=4000); pg.wait_for_timeout(1400)
        print("td 点击后 gr_gets=", len(gr_gets), "kv=", pg.locator(".kv").count())
    except Exception as e: print("td EXC", str(e)[:80])
    print("-- 形态2: 坐标点击(行包围盒中心) --")
    try:
        bb = row.bounding_box(); print("bbox=", bb)
        pg.mouse.click(bb["x"] + bb["width"] / 2, bb["y"] + bb["height"] / 2); pg.wait_for_timeout(1400)
        print("坐标点击后 gr_gets=", len(gr_gets))
    except Exception as e: print("bbox EXC", str(e)[:80])
    print("-- 形态3: dblclick --")
    try:
        row.locator("td").nth(1).dblclick(timeout=4000); pg.wait_for_timeout(1400)
        print("dblclick 后 gr_gets=", len(gr_gets))
    except Exception as e: print("dbl EXC", str(e)[:80])
    for g in gr_gets[:3]: print("  GR:", g)
    b.close()
