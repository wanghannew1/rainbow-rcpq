#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g10diag.py — C11 细项工资维护弹窗 DOM 形状诊断(dlg_by 为何视而不见)。
用法: ui486_g10diag.py [BASE]"""
import sys, os, re, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui486_gb import *   # noqa
from playwright.sync_api import sync_playwright

init_args("g10diag")
MY = ["10000008", mk_id("015"), "测试员工甲"]

with sync_playwright() as pw:
    b, pg = launch(pw, 12000)
    goto(pg, "salary&sub=tddg", 3200)
    pane = pg.locator(".el-tab-pane:visible").first
    # pick_unit 同形(内联, 不 import g10—其主块非 __main__ 保护)
    sel = pane.locator("label:visible", has_text="结算单元").first.locator(
        "xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(600)
    sel.locator("input").first.fill("37312"); pg.wait_for_timeout(900)
    items = opts_vis(pg).filter(has_text="37312")
    if items.count():
        items.first.click(); pg.wait_for_timeout(500)
    ym = pane.locator("label", has_text="费用年月").first.locator("xpath=following::input[1]").first
    ym.fill("2026-12"); ym.press("Enter"); pg.click("body"); pg.wait_for_timeout(400)
    ym = pane.locator("label", has_text="费用年月").first.locator("xpath=following::input[1]").first
    ym.fill("2026-12"); ym.press("Enter"); pg.click("body"); pg.wait_for_timeout(400)
    # 刷新工资行→网格出行
    btn(pg, "刷新工资行").click(); pg.wait_for_timeout(2600)
    # 勾 tc93 主网格(minc=8)我的行
    grids = pane.locator(".el-table")
    picked = None
    for gi in range(min(grids.count(), 8)):
        g = grids.nth(gi)
        rows = g.locator(".el-table__row")
        for ri in range(min(rows.count(), 40)):
            t = re.sub(r"\s+", " ", rows.nth(ri).inner_text())
            if MY[2] in t and rows.nth(ri).locator(".cell").count() >= 8:
                cb = rows.nth(ri).locator(".el-checkbox").first
                cb.click(); pg.wait_for_timeout(500)
                picked = (gi, ri)
                break
        if picked:
            break
    print("picked:", picked)
    btn(pg, "细项调整").click()
    for k in range(12):
        pg.wait_for_timeout(1000)
        nd = pg.locator(".el-dialog:visible").count()
        no = pg.locator(".el-overlay-dialog:visible").count()
        if k in (1, 3, 5, 7, 9, 11):
            print(f"t+{k+1}s .el-dialog:visible={nd} .el-overlay-dialog:visible={no}")
        if no:
            break
    print("== dialog inventory ==")
    dl = pg.locator(".el-dialog")
    print("el-dialog count(all):", dl.count())
    for i in range(min(dl.count(), 6)):
        d = dl.nth(i)
        try:
            vis = d.is_visible()
            lab = d.get_attribute("aria-label")
            txt = re.sub(r"\s+", " ", d.inner_text())[:80]
            print(f"  [{i}] visible={vis} aria-label={lab!r} text~{txt!r}")
        except Exception as e:
            print(f"  [{i}] err {str(e)[:60]}")
    ov = pg.locator(".el-overlay-dialog:visible")
    print("overlay-dialog visible count:", ov.count())
    print("has_text 细项工资维护 on .el-dialog:visible:",
          pg.locator(".el-dialog:visible").filter(has_text="细项工资维护").count())
    print("has_text 细项 on .el-dialog:visible:",
          pg.locator(".el-dialog:visible").filter(has_text="细项").count())
    tabs = pg.locator(".el-dialog:visible .el-tabs__item:visible").count()
    print("tabs__item:visible within .el-dialog:visible:", tabs)
    b.close()
summary_extra()
exit_code()
