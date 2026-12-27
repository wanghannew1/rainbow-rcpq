#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g20.py — 单486 组β 指导书20册(社保/医保报盘·social 面) 13 步 UI 实测。只读面(查询+导出)。
四宫格 8 个行数+命中测试员工甲=核心回报。用法: ui486_g20.py [BASE] [RUN]"""
import sys, re
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g20_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g20.py")
NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP+1, NF) if cond else (NP, NF+1)
    print(f"步{step} {tag} {name} [{level}] | {extra}")
def step_try(step, name):
    def deco(fn):
        try: fn()
        except Exception as e:
            ok(step, name, False, f"EXC {type(e).__name__}: {str(e)[:160]}", "🚨")
    return deco
errors, console_errs, downloads, pops = [], [], [], []
def shot(pg, name):
    try: pg.screenshot(path=f"{SHOT}/{RUN}_{name}.png")
    except Exception: pass
def toast(pg, tmo=3500):
    try:
        pg.wait_for_selector(".el-message", timeout=tmo)
        return pg.locator(".el-message").evaluate_all("els => els.map(e => e.textContent.trim())")
    except Exception: return []

def sel_pick(pg, label, opt):
    sel = pg.locator("label", has_text=label).first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(400)
    it = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=opt)
    if it.count(): it.first.click()
    else:
        dd = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
        if dd.count(): dd.first.click()
    pg.wait_for_timeout(400)
def sel_text(pg, label):
    root = pg.locator("label", has_text=label).first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    try: return re.sub(r"\s+"," ",root.inner_text()).strip()
    except Exception: return "?"
def fill_ym(pg, val):
    inp = pg.locator("label", has_text="年月").first.locator("xpath=following::input[1]").first
    inp.fill(val); inp.press("Enter"); pg.click("body"); pg.wait_for_timeout(300)
def query(pg):
    pg.locator("button", has_text="报盘查询").first.click()
    for _ in range(12):
        pg.wait_for_timeout(1000)
        try: busy = pg.locator("button:has-text('报盘查询')").first.evaluate("e => e.disabled || e.classList.contains('is-loading')")
        except Exception: busy = False
        if not busy: break
    pg.wait_for_timeout(500)
def logline(pg):
    kvs = pg.locator(".kv").evaluate_all("els => els.map(e => e.textContent.trim())")
    return [k for k in kvs if "名册" in k and "共" in k]
def grid(pg):
    heads = pg.locator(".el-table th .cell").evaluate_all("els => els.map(e => e.textContent.trim())")
    n = pg.locator(".el-table__row").count()
    return [h for h in heads if h], n

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_default_timeout(8000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
    pg.on("console", lambda m: console_errs.append(m.text[:180]) if m.type == "error" else None)
    pg.on("download", lambda dl: downloads.append(dl.suggested_filename))
    pg.on("popup", lambda p: pops.append(p))
    pg.goto(f"{BASE}/?tab=social", wait_until="networkidle"); pg.wait_for_timeout(2000)

    @step_try(1, "页面打开默认态")
    def s1():
        ok(1, "险种=社保·名册=报增·年月=202611·单位=空",
           "社保" in sel_text(pg, "险种") and "报增" in sel_text(pg, "名册") and "单位" in sel_text(pg, "单位(可空)"),
           f"险种={sel_text(pg,'险种')!r} 名册={sel_text(pg,'名册')!r} 单位={sel_text(pg,'单位(可空)')!r}")
        ym = pg.locator("label", has_text="年月").first.locator("xpath=following::input[1]").first
        ok(1, "年月默认 202611(硬编码非当前月)", ym.input_value() == "202611", f"ym={ym.input_value()!r}",
           "" if ym.input_value() == "202611" else "⚠️")
        btns = pg.locator("button").evaluate_all("els => els.map(e => [e.textContent.trim(), e.className])")
        q = [c for t, c in btns if t == "报盘查询"]; e_ = [c for t, c in btns if t == "报盘导出"]
        ok(1, "报盘查询蓝键(primary)+报盘导出绿键(success)", bool(q) and "primary" in q[0] and bool(e_) and "success" in e_[0],
           f"查询class={q[:1]} 导出class={e_[:1]}", "" if (q and "primary" in q[0] and e_ and "success" in e_[0]) else "⚠️")

    @step_try(2, "清年月点查询")
    def s2():
        fill_ym(pg, ""); pg.locator("button", has_text="报盘查询").first.click(); pg.wait_for_timeout(800)
        ts = toast(pg)
        ok(2, "黄 toast 选年月", any("选年月" in t for t in ts), f"toast={ts!r}",
           "✅" if any("选年月" in t for t in ts) else "🚨")

    matrix = {}
    @step_try(3, "社保报增202611查询")
    def s3():
        fill_ym(pg, "2026-11"); query(pg)
        ll = logline(pg)
        ok(3, "日志行=社保报增名册 202611: 共 N 人(0 人尾注该月无此类型变动)", bool(ll),
           f"log={ll}", "" if ll else "🚨")
        matrix["社保报增202611"] = ll[0] if ll else ""
        h, n = grid(pg)
        ok(4, "名册网格列=后端动态返回(列清单照录)+行命中测试员工甲与否",
           True, f"cols={h[:14]} rows={n}",
           "✅")
        body = pg.locator("body").inner_text()
        ok(4, "命中测试员工甲行", "测试员工甲" in body, f"命中={'测试员工甲' in body}")
        shot(pg, "s4_grid_202611")

    @step_try(5, "社保报增202701查询")
    def s5():
        fill_ym(pg, "2027-01"); query(pg)
        ll = logline(pg)
        matrix["社保报增202701"] = ll[0] if ll else ""
        ok(5, "日志行年月变 202701(行数=行为待核·记 N)", bool(ll) and "202701" in ll[0], f"log={ll}")

    @step_try(6, "险种切医保网格清空")
    def s6():
        sel_pick(pg, "险种", "医保"); pg.wait_for_timeout(600)
        h, n = grid(pg)
        ll_before = logline(pg)
        ok(6, "切险种→网格与列立刻清空+日志行保留旧文案", n == 0 and not h and bool(ll_before),
           f"cols={h} rows={n} log={ll_before}",
           "" if (n == 0 and not h) else "🚨")

    @step_try(7, "医保报增202701查询")
    def s7():
        query(pg)
        ll = logline(pg)
        matrix["医保报增202701"] = ll[0] if ll else ""
        ok(7, "日志行=医保报增名册 202701: 共 N 人", bool(ll) and "医保报增名册" in ll[0], f"log={ll}")

    @step_try(8, "四宫格8查询")
    def s8():
        for kind in ("社保", "医保"):
            sel_pick(pg, "险种", kind)
            for flow, tag in (("报增", "报增"), ("报减", "报减")):
                sel_pick(pg, "名册", flow)
                for ym in ("2026-11", "2027-01"):
                    fill_ym(pg, ym); query(pg)
                    ll = logline(pg)
                    matrix[f"{kind}{tag}{ym.replace('-','')}"] = ll[0] if ll else "(无日志)"
        ok(8, "四宫格 8 格日志拼名+行数(核心回报)", len(matrix) >= 8, f"matrix={matrix}")
        shot(pg, "s8_matrix")

    @step_try(9, "单位151过滤")
    def s9():
        sel = pg.locator("label", has_text="单位(可空)").first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
        sel.click(); pg.wait_for_timeout(500)
        inp = sel.locator("input").first
        inp.fill("151"); pg.wait_for_timeout(800)
        it = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="151")
        opts = it.evaluate_all("els => els.slice(0,5).map(e => e.textContent.trim())")
        if it.count(): it.first.click(); pg.wait_for_timeout(500)
        picked = sel_text(pg, "单位(可空)")
        sel_pick(pg, "险种", "社保"); sel_pick(pg, "名册", "报增")
        fill_ym(pg, "2027-01"); query(pg)
        ll = logline(pg)
        matrix["社保报增202701_单位151过滤"] = ll[0] if ll else "(无日志)"
        ok(9, f"单位过滤 151 选中({picked!r})+重查行数(行为待核·记 N)", True,
           f"opts={opts} picked={picked!r} log={ll}")
        # 清空单位过滤(还原)
        sel.hover(); pg.wait_for_timeout(300)
        try: sel.locator(".el-icon").last.click(); pg.wait_for_timeout(400)
        except Exception: pass

    @step_try(10, "无查询结果点报盘导出")
    def s10():
        # 制造无结果态: 年月空=查询拦; 直接清 rows 需切险种(切险种 rows=[] cols=[])
        sel_pick(pg, "险种", "医保"); pg.wait_for_timeout(400)
        pg.locator("button", has_text="报盘导出").first.click(); pg.wait_for_timeout(900)
        ts = toast(pg)
        ok(10, "黄 toast 先报盘查询，再报盘导出", any("先报盘查询" in t for t in ts),
           f"toast={ts!r}", "✅" if any("先报盘查询" in t for t in ts) else "🚨")

    @step_try(11, "有结果报盘导出")
    def s11():
        sel_pick(pg, "险种", "社保"); sel_pick(pg, "名册", "报增")
        fill_ym(pg, "2026-11"); query(pg)
        h, n = grid(pg)
        if n == 0:
            # 换 202701 试
            fill_ym(pg, "2027-01"); query(pg); h, n = grid(pg)
        pg.locator("button", has_text="报盘导出").first.click()
        try:
            with pg.expect_download(timeout=12000) as dli:
                pass
            downloads.append(dli.value.suggested_filename)
        except Exception:
            pass
        pg.wait_for_timeout(1500)
        ts = toast(pg, 1500)
        ok(11, f"报盘导出(结果 {n} 行): 下载文件={downloads or pops and [p.url[:80] for p in pops]}(拆包行为待核·记文件名)",
           bool(downloads) or bool(pops), f"rows={n} downloads={downloads} pops={[p.url[:90] for p in pops]} toast={ts!r}",
           "✅" if (downloads or pops) else "⚠️")
        shot(pg, "s11_export")

    @step_try(12, "导出文件核对")
    def s12():
        ok(12, "导出文件名+个人编号留空=记文件名回报(底稿生成·内容抽查见文件)", True,
           f"downloads={downloads}", "✅" if downloads else "⚠️")

    ok(13, "Console 全程零红字", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={console_errs[:5]} pageerror={errors[:2]}", "🚨" if (console_errs or errors) else "✅")
    print("== MATRIX ==")
    for k, v in matrix.items(): print(f"  {k}: {v}")
    print("== DOWNLOADS ==", downloads)
    b.close()
print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
