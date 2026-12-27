#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g08diag.py — 一次性诊断: finq lv 快捷条件真实结构/atb99y 选项/查询请求参数/网格回数。
只读不写。用法: ui486_g08diag.py [BASE]"""
import sys, os, time, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui486_gb import *   # noqa
from playwright.sync_api import sync_playwright

init_args("g08diag")
TQ = "测试员工甲单位发票抬头"
CAP = {}

with sync_playwright() as pw:
    b, pg = launch(pw)

    def on_req(r):
        if "REQ-9c6f77fe" in r.url:
            try:
                CAP["req"] = r.post_data[:600]
            except Exception:
                CAP["req"] = "?"

    pg.on("request", on_req)
    goto(pg, "finq&sub=lv", 3200)
    pane = pg.locator(".el-tab-pane:visible").first
    labs = pane.locator("label").evaluate_all("els => els.map(e => e.textContent.trim())")
    print("labels_visible:", labs)
    btns = pane.locator("button:visible").evaluate_all("els => els.map(e => e.textContent.trim())")
    print("buttons_visible:", btns)
    # 开条件列下拉全量快照
    lab = pane.locator("label:visible", has_text="条件列").first
    sel = lab.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(800)
    opts = opts_vis(pg).evaluate_all("els => els.map(e => e.textContent.trim())")
    print("cond_opts(", len(opts), "):", [o for o in opts if "atb99" in o or "抬头" in o][:8], "...")
    hit = opts_vis(pg).filter(has_text="atb99y")
    if hit.count():
        hit.first.click(); pg.wait_for_timeout(400)
    else:
        pg.keyboard.press("Escape"); pg.wait_for_timeout(300)
    # 匹配下拉
    mlab = pane.locator("label:visible", has_text="匹配").first
    if mlab.count():
        msel = mlab.locator("xpath=following::*[contains(@class,'el-select')][1]").first
        msel.click(); pg.wait_for_timeout(700)
        mopts = opts_vis(pg).evaluate_all("els => els.map(e => e.textContent.trim())")
        print("match_opts:", mopts)
        mh = opts_vis(pg).filter(has_text="精确")
        if mh.count():
            mh.first.click(); pg.wait_for_timeout(400)
    # 值输入
    vals = pane.locator("label:visible", has_text="值").evaluate_all("els => els.map(e => e.textContent.trim())")
    print("值labels:", vals)
    vin = pane.locator("label:visible", has_text="值").first.locator("xpath=following::input[1]").first
    vin.fill(TQ); pg.wait_for_timeout(300)
    btn(pg, "查询").click(); pg.wait_for_timeout(2500)
    print("rows_after_query:", row_count(pg), "sample:", rows_txt(pg)[:2])
    print("CAP.req:", CAP.get("req", "(未捕获)"))
    b.close()
summary_extra()
exit_code()
