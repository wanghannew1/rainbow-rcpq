#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g19_recheck.py — 单486 组β g19 六个 FAIL 步复测(锚修正重测·只读为主·无新写腿)。
步14 字段(6/7) roster 面板 / 步31 af重置current-row / 步37 导出新参保expect_download /
步38 跨年补缴门(重载后空户头) / 步50 pane域kv。"""
import sys, re
from datetime import date
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g19r_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g19_recheck.py")
NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP+1, NF) if cond else (NP, NF+1)
    print(f"步{step} {tag} {name} [{level}] | {extra}")

errors, console_errs = [], []
d = date.today(); CURYM = str(d.year)+str(d.month).rjust(2,"0"); CURYM_D = CURYM[:4]+"-"+CURYM[4:]
def pane(pg): return pg.locator(".el-tab-pane:visible").first
def pick_hu(pg):
    sel = pg.locator("label", has_text="险金户头").first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(400)
    dd = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
    if dd.count(): dd.first.click(); pg.wait_for_timeout(500)
def fill_ym(pg, val):
    inp = pg.locator("label", has_text="业务年月").first.locator("xpath=following::input[1]").first
    inp.fill(val); inp.press("Enter"); pg.click("body"); pg.wait_for_timeout(300)
def toast(pg, tmo=3500):
    try:
        pg.wait_for_selector(".el-message", timeout=tmo)
        return pg.locator(".el-message").evaluate_all("els => els.map(e => e.textContent.trim())")
    except Exception: return []

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_default_timeout(8000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
    pg.on("console", lambda m: console_errs.append(m.text[:150]) if m.type == "error" else None)
    pg.goto(f"{BASE}/?tab=report", wait_until="networkidle"); pg.wait_for_timeout(2000)

    # ── 步14 复测: roster 网格 字段(6/7) 面板勾 aae036__ts ──
    try:
        pane(pg).locator("button", has_text="查询合同").first.click(); pg.wait_for_timeout(1200)
        tbl = pane(pg).locator(".el-table").nth(1)
        before = [h for h in tbl.locator("th .cell").evaluate_all("els => els.map(e => e.textContent.trim())") if h]
        pane(pg).locator("button", has_text="字段(6/7)").first.click(); pg.wait_for_timeout(800)
        cb = pg.locator(".el-popper:visible .el-checkbox", has_text="aae036__ts")
        if cb.count() == 0:
            # 面板可能在仿旧/简洁双模式有双份: 拍可见 popper 内容
            pop = pg.locator(".el-popper:visible").evaluate_all("els => els.map(e => e.innerText.slice(0,200))")
            ok(14, "roster 列面板含 aae036__ts", False, f"popper={pop}", "🚨")
        else:
            cb.first.click(); pg.wait_for_timeout(900)
            after = tbl.locator("th .cell").evaluate_all("els => els.map(e => e.textContent.trim())")
            got = any("经办日期" in h for h in after)
            ok(14, f"勾 aae036__ts → 名单网格多出 经办日期(时分秒) 列 ({len(before)}→{len([h for h in after if h])}列)", got,
               f"after={after}", "✅" if got else "🚨")
            shot = pg.screenshot(path=f"{SHOT}/{RUN}_s14_ts_col.png")
            cb.first.click(); pg.wait_for_timeout(500)  # 还原
    except Exception as e:
        ok(14, "步14 复测", False, f"EXC {type(e).__name__}: {str(e)[:140]}", "🚨")
    pg.keyboard.press("Escape"); pg.wait_for_timeout(300)

    # ── 步31 复测: af 重置解除合同行选中(current-row) ──
    try:
        pg.locator(".el-tabs__item", has_text="市医保报减").first.click(); pg.wait_for_timeout(800)
        pane(pg).locator("button", has_text="查询合同").first.click(); pg.wait_for_timeout(1300)
        t1 = pane(pg).locator(".el-table").first
        n = t1.locator(".el-table__row").count()
        if n:
            t1.locator(".el-table__row").first.click(); pg.wait_for_timeout(500)
            cur_before = t1.locator(".el-table__row.current-row").count()
            pane(pg).locator("button", has_text="重置").first.click(); pg.wait_for_timeout(700)
            cur_after = t1.locator(".el-table__row.current-row").count()
            ok(31, f"af 重置: 合同行选中解除(current-row {cur_before}→{cur_after})", cur_before >= 1 and cur_after == 0,
               f"rows={n}", "✅" if (cur_before >= 1 and cur_after == 0) else "🚨")
        else:
            ok(31, "af 重置(0行无法验选中解除)", False, "rows=0", "⚠️")
    except Exception as e:
        ok(31, "步31 复测", False, f"EXC {type(e).__name__}: {str(e)[:140]}", "🚨")

    # ── 步37 复测: ax 导出新参保(户头+数据齐→静默下载 expect_download) ──
    try:
        pg.goto(f"{BASE}/?tab=report&sub=ax", wait_until="networkidle"); pg.wait_for_timeout(1800)
        pick_hu(pg); fill_ym(pg, "2027-01")
        pane(pg).locator("button", has_text="查询合同").first.click(); pg.wait_for_timeout(1200)
        dls = []
        pg.on("download", lambda dl: dls.append(dl.suggested_filename))
        pane(pg).locator("button", has_text="导出新参保").first.click(); pg.wait_for_timeout(3000)
        ts = toast(pg, 1500)
        ok(37, f"导出新参保: 户头齐=静默下载(无 toast 旧行为忠实) downloads={dls}", bool(dls) and not ts,
           f"toast={ts!r}", "✅" if (dls and not ts) else ("⚠️" if not dls else "🚨"))
        if dls:
            pg.screenshot(path=f"{SHOT}/{RUN}_s37_dl.png")
    except Exception as e:
        ok(37, "步37 复测", False, f"EXC {type(e).__name__}: {str(e)[:140]}", "🚨")

    # ── 步38 复测: 重载空户头 → 跨年补缴名单 → 请校验必录项! ──
    try:
        pg.goto(f"{BASE}/?tab=report&sub=ax", wait_until="networkidle"); pg.wait_for_timeout(1800)
        pane(pg).locator("button", has_text="跨年补缴名单").first.click(); pg.wait_for_timeout(1000)
        ts = toast(pg)
        dlg = pg.locator(".el-dialog:visible", has_text="跨年补缴名单").count()
        ok(38, "跨年补缴名单门(空户头): 黄 toast 请校验必录项! 且弹窗不开", any("请校验必录项!" in t for t in ts) and dlg == 0,
           f"toast={ts!r} dlg={dlg}", "✅" if (any("请校验必录项!" in t for t in ts) and dlg == 0) else "🚨")
    except Exception as e:
        ok(38, "步38 复测", False, f"EXC {type(e).__name__}: {str(e)[:140]}", "🚨")

    # ── 步50 复测: b/ag/ay/be/bo pane 域 kv 各不同 ──
    try:
        kvall = {}
        for name in ["社保报减", "公积金报减", "市医保报增", "省医保报减", "省工伤报减"]:
            pg.locator(".el-tabs__item", has_text=name).first.click(); pg.wait_for_timeout(800)
            kv = pane(pg).locator(".kv, pre").evaluate_all("els => els.map(e => e.textContent.trim())")
            kvall[name] = kv[0][:70] if kv else "(无kv)"
        uniq = len(set(kvall.values()))
        ok(50, f"b/ag/ay/be/bo 五页签灰字各不同(pane域) uniq={uniq}/5", uniq == 5 and all(v != "(无kv)" for v in kvall.values()),
           f"kv={kvall}", "✅" if uniq == 5 else "🚨")
    except Exception as e:
        ok(50, "步50 复测", False, f"EXC {type(e).__name__}: {str(e)[:140]}", "🚨")

    ok(51, "Console 全程零红字(复测段)", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={console_errs[:4]} pageerror={errors[:2]}", "🚨" if (console_errs or errors) else "✅")
    b.close()
print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
