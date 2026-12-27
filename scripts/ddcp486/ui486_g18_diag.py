#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g18_diag.py — g18 run1 四 FAIL 只读诊断: ①azab 三 select(区划/性质/经济类型)
开下拉后可见项计数双拍(500/1500ms) ②azba 检索 label/跟随后 el-select 存在性+QS 选项实拍
③步14 azaa 联系人弹窗行集循环读(1500/3000/5000)。零写零存。用法: [BASE] [RUN]"""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui486_gb import *   # noqa
from ui486_gb import _root

init_args("g18_diag")
from playwright.sync_api import sync_playwright

R = {}
with sync_playwright() as pw:
    b, pg = launch(pw)
    wire(pg)
    goto(pg, "unitfile", 3800)
    pz = pg.locator("[id='pane-azab']")
    pg.wait_for_timeout(2500)
    # 选行(后续 leg 需要 sel·diag 不保存)
    i = find_row(pg, "国际交流服务中心", scope=pz)
    if i >= 0:
        mouse_park(pg)
        pz.locator(".el-table__row").nth(i).locator("td").nth(1).click()
        pg.wait_for_timeout(1000)
    R["row_sel"] = i >= 0

    for lb in ("所在地区划", "单位性质", "经济类型"):
        try:
            sel = pz.locator(".el-form-item:has(.el-form-item__label:text-is('" + lb + "'))").first.locator(".el-select").first
            sel.click()
            for w in (500, 1500):
                pg.wait_for_timeout(w if w == 500 else 1000)
                nvis = pg.locator(".el-select-dropdown:visible").count()
                items = []
                try:
                    items = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").evaluate_all(
                        "els => els.slice(0,4).map(e => e.textContent.trim())")
                except Exception:
                    pass
                print(f"[{lb} t+{w}] visible_dropdowns={nvis} items={items}")
                if items:
                    R[lb] = {"items": items, "ok": True}
                    break
            else:
                R[lb] = {"items": [], "ok": False}
            pg.keyboard.press("Escape")
            pg.wait_for_timeout(400)
        except Exception as e:
            R[lb] = {"err": f"{type(e).__name__}: {e}"}
            print(f"[{lb}] EXC {type(e).__name__}: {e}")

    # 诊② azba 检索
    tab_click(pg, "员工档案变更")
    pb = pg.locator("[id='pane-azba']")
    pg.wait_for_timeout(2200)
    labs = pb.locator("label").evaluate_all("els => els.slice(0,6).map(e => e.textContent.trim())")
    n_sel = pb.locator("label", has_text="检索").first.locator(
        "xpath=following::*[contains(@class,'el-select')][1]").count()
    box = ""
    try:
        box = pb.locator("label", has_text="检索").first.locator(
            "xpath=following::*[contains(@class,'el-select')][1]").first.bounding_box()
    except Exception as e:
        box = f"EXC {type(e).__name__}"
    R["azba"] = {"labels": labs, "sel_cnt": n_sel, "box": box}
    print("[azba] labels", labs, "sel_cnt", n_sel, "box", box)
    try:
        pb.locator("label", has_text="检索").first.locator(
            "xpath=following::*[contains(@class,'el-select')][1]").first.click()
        pg.wait_for_timeout(700)
        qopts = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").evaluate_all(
            "els => els.map(e => e.textContent.trim())")
        R["azba"]["qs_opts"] = qopts
        print("[azba] qs_opts", qopts)
        pg.keyboard.press("Escape")
    except Exception as e:
        R["azba"]["qs_err"] = f"{type(e).__name__}: {e}"
        print("[azba] qs EXC", e)

    # 诊③ azaa 联系人弹窗行集循环读
    tab_click(pg, "单位维护")
    pa = pg.locator("[id='pane-azaa']")
    pg.wait_for_timeout(2600)
    j = -1
    for _ in range(4):
        j = find_row(pg, "国际交流服务中心", scope=pa)
        if j >= 0:
            break
        pg.wait_for_timeout(2000)
    R["azaa_row_found"] = j
    print("[azaa] row_idx", j, "rows", pa.locator(".el-table__row").count())
    if j >= 0:
        mouse_park(pg)
        pa.locator(".el-table__row").nth(j).locator("td").nth(1).click()
        pg.wait_for_timeout(1000)
    btn(pg, "联系人", scope=pa).click()
    rows_seq = []
    for w in (1500, 1500, 2000):
        pg.wait_for_timeout(w)
        dlg = pg.locator(".el-dialog:visible", has_text="单位联系人").first
        n = 0
        try:
            n = dlg.locator(".el-table__row").count()
        except Exception:
            pass
        rows_seq.append(n)
        if n:
            break
    R["contact_rows_seq"] = rows_seq
    print("[contact] rows_seq", rows_seq)
    try:
        pg.locator(".el-dialog:visible .el-dialog__headerbtn").first.click()
    except Exception:
        pass
    shot(pg, "g18_diag_final")
    print("[diag] errs", len(errors), "cmsg", len(console_errs), "http", len(bad_resp))
    b.close()
with open(f"{WORK}/G18_DIAG_RESULT.json", "w", encoding="utf-8") as f:
    json.dump(R, f, ensure_ascii=False, indent=1)
print("== DIAG ==", json.dumps(R, ensure_ascii=False))
