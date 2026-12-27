#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g23_wsb.py — 单486 组β 指导书23册 页签四「未申报名单」步41-45。
步43 生成清单=实弹(PRC_公积金未申报): DELETE+重建 aa97_dw/aa97_gr WHERE xz=3+户头1+长春+2026
(派生表非同步集·Jishu5WsbCases 头注「全不在同步集合可写」)——预拍 DW 3 行/GR 24 行,
跑后 DB 复拍报 f9。资格判定/AA12 门已预勘(长春 aa12 行在)。"""
import sys, re
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g23wsb_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g23_wsb.py")
NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP+1, NF) if cond else (NP, NF+1)
    print(f"步{step} {tag} {name} [{level}] | {extra}")
errors, console_errs = [], []
resps, gets = {}, {}
def sel_pick(pg, label, opt=None):
    sel = pg.locator("label", has_text=label).first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(450)
    it = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=opt) if opt else pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
    opts = it.evaluate_all("els => els.slice(0,5).map(e => e.textContent.trim())") if it.count() else []
    if it.count(): it.first.click()
    else: pg.click("body")
    pg.wait_for_timeout(450)
    return opts
def wait_btn(pg, txt, mx=14):
    for _ in range(mx):
        pg.wait_for_timeout(900)
        try: busy = pg.locator(f"button:has-text('{txt}')").first.evaluate("e => e.disabled || e.classList.contains('is-loading')")
        except Exception: busy = False
        if not busy: break
    pg.wait_for_timeout(600)

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_default_timeout(8000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
    pg.on("console", lambda m: console_errs.append(m.text[:180]) if m.type == "error" else None)
    def _on_resp(r):
        try:
            if "/proc/" in r.url:
                resps["proc_" + str(len(resps))] = (r.url.split("/")[-1][:40], r.status, r.text()[:220])
            elif "/wb/jishu/dw" in r.url:
                gets["dw#" + str(len(gets))] = (r.status, r.text()[:300])
            elif "/wb/jishu/gr" in r.url:
                gets["gr#" + str(len(gets))] = (r.status, r.text()[:300])
        except Exception: pass
    pg.on("response", _on_resp)
    pg.goto(f"{BASE}/?tab=jishu", wait_until="networkidle"); pg.wait_for_timeout(2200)

    # 共享条件区: 户头1+长春(wsb 查询/生成均带此域)
    sel_pick(pg, "户头", "彩虹"); sel_pick(pg, "参保属地", "220100000000")

    # ══ 步41 页签四 + 默认公积金 ══
    try:
        pg.locator(".el-tabs__item", has_text="未申报名单").first.click(); pg.wait_for_timeout(900)
        radios = pg.locator("[id='pane-wsb'] .el-radio-button").evaluate_all("els => els.map(e => [e.textContent.trim(), e.className])")
        act = [t for t, c in radios if "is-active" in c]
        btns = pg.locator("[id='pane-wsb'] button").evaluate_all("els => els.map(e => e.textContent.trim())")
        ok(41, f"未申报名单页签: 险种四钮默认亮公积金·[生成清单][查询清单]在",
           act == ["公积金"] and any("生成清单" in x for x in btns) and any("查询清单" in x for x in btns),
           f"radios={[t for t,_ in radios]} active={act} btns={btns}", "✅" if act == ["公积金"] else "⚠️")
    except Exception as e:
        ok(41, "页签四", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步42 查询清单(GET·预拍 3 行) ══
    try:
        pg.locator("[id='pane-wsb'] button", has_text="查询清单").first.click()
        wait_btn(pg, "查询清单", 8); pg.wait_for_timeout(400)
        rows = pg.locator("[id='pane-wsb'] .el-table").first.locator(".el-table__row").evaluate_all(
            "els => els.slice(0,8).map(e => e.innerText.replace(/\\s+/g,' ').trim())")
        hs = pg.locator("[id='pane-wsb'] .el-table th").evaluate_all("els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")
        hs = [h for h in hs if h]
        ok(42, f"查询清单→网格 {len(rows)} 行(DB 预拍 3 行·结算单元/单元名称/单位/未申报人数/险种)",
            len(rows) == 3 and hs[:5] == ["结算单元", "单元名称", "单位", "未申报人数", "险种"],
            f"heads={hs} rows={rows[:3]}", "✅" if len(rows) == 3 else "⚠️")
    except Exception as e:
        ok(42, "查询清单", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步43 生成清单实弹(派生表 xz=3 scope 重建) ══
    try:
        pg.locator("[id='pane-wsb'] button", has_text="生成清单").first.click()
        wait_btn(pg, "生成清单", 14); pg.wait_for_timeout(900)
        rows2 = pg.locator("[id='pane-wsb'] .el-table").first.locator(".el-table__row").evaluate_all(
            "els => els.slice(0,8).map(e => e.innerText.replace(/\\s+/g,' ').trim())")
        body = next((v for k, v in resps.items() if "未申报" in v[0]), ("", 0, ""))
        ok(43, f"生成清单实弹(PRC_公积金未申报·xz=3 户头1 长春 2026 派生 DELETE+重建)→自动重查 {len(rows2)} 行",
            len(rows2) >= 0 and body != ("", 0, "") and "appCode\":1" in body[2].replace("'", '"').replace(" ", ""),
            f"rows_after={len(rows2)} resp={body}", "⚠️写库·派生表(预拍 DW3/GR24·跑后 DB 复拍)")
    except Exception as e:
        ok(43, "生成清单", False, f"EXC {type(e).__name__}: {str(e)[:140]}", "🚨")

    # ══ 步44 点行出名册 ══
    try:
        pg.locator("[id='pane-wsb'] .el-table").first.locator(".el-table__row").first.click()
        pg.wait_for_timeout(1500)
        kv = [x for x in pg.locator(".kv").evaluate_all("els => els.map(e => e.textContent.trim())") if "名册" in x]
        dhs = pg.locator("[id='pane-wsb'] .el-table").nth(1).locator("th").evaluate_all(
            "els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")
        dhs = [h for h in dhs if h]
        dn = pg.locator("[id='pane-wsb'] .el-table").nth(1).locator(".el-table__row").count()
        ok(44, f"点清单行→灰字「{kv}」+名册网格 {dn} 行 5 列 {dhs}",
            bool(kv) and dhs[:5] == ["姓名", "身份证号", "个人编号", "保险状态", "保险编号"],
            f"kv={kv} dheads={dhs} drows={dn} gr_gets={[v[0] for v in gets.values() if 'gr' in str(v)]}", "✅" if kv else "⚠️")
        try: pg.screenshot(path=f"{SHOT}/{RUN}_wsb.png")
        except Exception: pass
    except Exception as e:
        ok(44, "点行出名册", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    ok(45, "Console 全程零红字", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={console_errs[:4]} pageerror={errors[:2]}", "🚨" if (console_errs or errors) else "✅")
    b.close()
print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
print("== PROC_RESPS ==")
for k, v in resps.items(): print(f"  {k}: {v}")
print("== GETS ==")
for k, v in list(gets.items())[:6]: print(f"  {k}: {v}")
if console_errs:
    print("== CONSOLE_ERRORS ==")
    for c in console_errs: print("  ", c)
sys.exit(0 if NF == 0 else 1)
