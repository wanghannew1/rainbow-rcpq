#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g17b_diag.py — g17b run2 四 FAIL 只读诊断: ①xq 弹窗 input 空/select not visible
根因(innerHTML 拍+全局 vs pane 作用域双读+v-loading/base 时窗) ②S28 协议查询弹窗 rows=0
(长等双读) ③S16 descriptions 真实类名枚举。零写。用法: [BASE] [RUN]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui486_gb import *   # noqa
from ui486_gb import _root

init_args("g17b_diag")
from playwright.sync_api import sync_playwright

RESULT = {}
with sync_playwright() as pw:
    b, pg = launch(pw)
    wire(pg)
    goto(pg, "unitagr&sub=tdab", 3500)
    pd = pg.locator("[id='pane-tdab']")
    pg.wait_for_timeout(2500)
    input_by_label(pg, "单位名称", scope=pd).fill("国际交流")
    pg.wait_for_timeout(300)
    toast_after(pg, lambda: btn(pg, "查询", scope=pd).click(), w=4500)
    pg.wait_for_timeout(1500)
    i = find_row(pg, "10000130", scope=pd)

    # ── 诊① xq 弹窗 ──
    pd.locator(".el-table__row").nth(i).locator("button", has_text="续签申请").first.click()
    for w in (1500, 3000, 5000):
        pg.wait_for_timeout(w)
        n_in_pane = pd.locator(".el-dialog:visible input").count()
        n_in_body = pg.locator(".el-dialog:visible input").count()
        vals_body = pg.locator(".el-dialog:visible input").evaluate_all("els => els.map(e => e.value)")
        n_dlg = pg.locator(".el-dialog:visible").count()
        sel_vis = pg.locator(".el-dialog:visible .el-select").first.is_visible() if n_in_body or True else False
        print(f"[t+{w}] dialogs={n_dlg} pane_inputs={n_in_pane} body_inputs={n_in_body} vals={vals_body[:12]} sel_vis={sel_vis}")
        if n_in_body and any(vals_body):
            break
    html_len = 0
    try:
        html_len = len(pg.locator(".el-dialog:visible").first.inner_html())
    except Exception:
        pass
    cls = pg.locator(".el-dialog:visible").first.evaluate(
        "d => Array.from(d.querySelectorAll('[class*=descriptions],[class*=form-item]')).slice(0,6).map(e=>e.className)")
    loading = pg.locator(".el-dialog:visible .el-loading-mask").count()
    print("[xq] html_len", html_len, "loading_mask", loading, "cls_sample", cls)
    RESULT["xq"] = {"pane": n_in_pane, "body": n_in_body, "vals": vals_body[:12], "html_len": html_len,
                    "loading": loading, "cls": cls}
    pg.locator(".el-dialog:visible .el-dialog__headerbtn").first.click()
    pg.wait_for_timeout(800)

    # ── 诊② S28 协议查询 rows ──
    tab_click(pg, "协议变更申请")
    pc = pg.locator("[id='pane-tdac']")
    pg.wait_for_timeout(2200)
    btn(pg, "高级查询", scope=pc).click()
    for w in (2200, 3000, 5000):
        pg.wait_for_timeout(w)
        dlg = pg.locator(".el-dialog:visible").first
        rows = dlg.locator(".el-table__row").count()
        print(f"[qq t+{w}] rows={rows}")
        if rows:
            break
    RESULT["qq"] = {"rows": rows}
    pg.locator(".el-dialog:visible .el-dialog__headerbtn").first.click()
    pg.wait_for_timeout(600)
    shot(pg, "g17b_diag_final")
    print("[diag] errs", len(errors), "cmsg", len(console_errs), "http", len(bad_resp), bad_resp[-3:])
    b.close()
with open(f"{WORK}/G17B_DIAG_RESULT.json", "w", encoding="utf-8") as f:
    json.dump(RESULT, f, ensure_ascii=False, indent=1)
print("== DIAG ==", json.dumps(RESULT, ensure_ascii=False))
