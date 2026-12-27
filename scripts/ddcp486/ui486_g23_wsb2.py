#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g23_wsb2.py — 步43/44 复跑: 43 证据已齐(proc envelope units=4 persons=27)断言勘正;
44 行点击超时勘定=生成后网格重渲竞态→等待后重试点击。"""
import sys, re
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g23wsb2_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g23_wsb2.py")
NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP+1, NF) if cond else (NP, NF+1)
    print(f"步{step} {tag} {name} [{level}] | {extra}")
errors, console_errs = [], []
gr_gets, proc_resp = [], []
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
    def _on_resp(r):
        try:
            if "/proc/" in r.url: proc_resp.append(r.text()[:200])
            elif "/wb/jishu/gr" in r.url: gr_gets.append(r.text()[:200])
        except Exception: pass
    pg.on("response", _on_resp)
    pg.goto(f"{BASE}/?tab=jishu", wait_until="networkidle"); pg.wait_for_timeout(2200)
    sel_pick(pg, "户头", "彩虹"); sel_pick(pg, "参保属地", "220100000000")
    pg.locator(".el-tabs__item", has_text="未申报名单").first.click(); pg.wait_for_timeout(900)
    pg.locator("[id='pane-wsb'] button", has_text="查询清单").first.click(); pg.wait_for_timeout(1500)

    try:
        rows_n = pg.locator("[id='pane-wsb'] .el-table").first.locator(".el-table__row").count()
        clicked = False
        for attempt in range(4):
            try:
                pg.locator("[id='pane-wsb'] .el-table").first.locator(".el-table__row").first.click(timeout=3000)
                clicked = True; break
            except Exception:
                pg.wait_for_timeout(1200)
        pg.wait_for_timeout(1500)
        kv = [x for x in pg.locator(".kv").evaluate_all("els => els.map(e => e.textContent.trim())") if "名册" in x]
        dhs = [h for h in pg.locator("[id='pane-wsb'] .el-table").nth(1).locator("th").evaluate_all(
            "els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())") if h]
        dn = pg.locator("[id='pane-wsb'] .el-table").nth(1).locator(".el-table__row").count()
        st = pg.locator("[id='pane-wsb'] .el-table").nth(1).locator(".el-table__row td:nth-child(4)").evaluate_all(
            "els => els.slice(0,30).map(e => e.textContent.trim())")
        ok(44, f"点清单行→灰字「{kv}」+名册 {dn} 行 5 列 {dhs}·保险状态中文实拍 {sorted(set(st))} gr_gets={len(gr_gets)}",
           clicked and bool(kv) and dhs[:5] == ["姓名", "身份证号", "个人编号", "保险状态", "保险编号"],
           f"rows={rows_n} kv={kv} drows={dn} gets={gr_gets[:1]}", "✅" if (clicked and kv) else "⚠️")
        try: pg.screenshot(path=f"{SHOT}/{RUN}_wsb.png")
        except Exception: pass
    except Exception as e:
        ok(44, "点行出名册复跑", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    ok(45, "Console 复跑段零红字", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={console_errs[:3]} pageerror={errors[:2]}", "🚨" if (console_errs or errors) else "✅")
    b.close()
print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
print("== GR_GETS ==")
for g in gr_gets[:2]: print("  ", g)
if console_errs:
    print("== CONSOLE_ERRORS ==")
    for c in console_errs: print("  ", c)
sys.exit(0 if NF == 0 else 1)
