#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g12.py — 指导书-12 经济补偿金清单(tddy 面)逐步实测·组γ。只读册(唯一写键=灰挂账)。
用法: ui486_g12.py [BASE] [RUN]"""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui486_gb import *   # noqa
from playwright.sync_api import sync_playwright

init_args("g12")
PART = sys.argv[3] if len(sys.argv) > 3 else "MAIN"
print("# PART =", PART)
WORKDIR = "work/ddcp486"
DLS = []

PROCS = []


def wire2(pg):
    from urllib.parse import unquote

    def on_r(r):
        try:
            u = r.url
            if r.request.method == "POST":
                try:
                    body = r.text()[:200].replace("\n", " ")
                except Exception:
                    body = "?"
                PROCS.append(f"{r.status} {unquote(u)[:140]} :: {body[:120]}")
        except Exception:
            pass
    pg.on("response", on_r)


def cap_dump():
    print("== REQS_CAPTURED ==", len(PROCS))
    for p in PROCS[-20:]:
        print("  ", p)


def vpane(pg):
    p = pg.locator(".el-tab-pane:visible")
    return p.first if p.count() else pg


def inp_exact(pg, txt, scope=None):
    root = scope or pg
    locs = root.locator("label:visible")
    n = min(locs.count(), 150)
    for i in range(n):
        L = locs.nth(i)
        try:
            if re.sub(r"\s+", "", L.inner_text()) == txt:
                return L.locator("xpath=following::input[1]").first
        except Exception:
            continue
    return root.locator("label:visible", has_text=txt).locator("xpath=following::input[1]").first


def hit(ts, kw):
    return any(kw in t for t in ts)


def _row_cb(pg, scope=None):
    fr = (scope or vpane(pg)).locator(".el-table__row:visible").first
    return fr.locator(".el-checkbox").first


def js_sel(pg, scope=None):
    """勾首行(EP checkbox 真点击被拦截=环境伪象·dispatch 合成点击·单486 g12 实证下载可达)"""
    cb = _row_cb(pg, scope)
    if "is-checked" in (cb.get_attribute("class") or ""):
        return False
    cb.dispatch_event("click")
    pg.wait_for_timeout(400)
    return True


def js_unsel(pg, scope=None):
    cb = _row_cb(pg, scope)
    if "is-checked" not in (cb.get_attribute("class") or ""):
        return False
    cb.dispatch_event("click")
    pg.wait_for_timeout(400)
    return True


def dlg_overlay(pg, *kws):
    """overlay-dialog 优先(g10 diag 实拍课: .el-dialog:visible 幻匹配·子树查询超时)"""
    o = pg.locator(".el-overlay-dialog:visible")
    for kw in kws:
        f = o.filter(has_text=kw)
        if f.count():
            return f.last
    if o.count():
        return o.last
    d = pg.locator(".el-dialog:visible")
    for kw in kws:
        f = d.filter(has_text=kw)
        if f.count():
            return f.last
    return d.last if d.count() else None


def gcheck(pg, kw):
    root = vpane(pg)
    grids = root.locator(".el-table")
    for gi in range(min(grids.count(), 6)):
        g = grids.nth(gi)
        try:
            rows = g.locator(".el-table__row")
            for ri in range(min(rows.count(), 60)):
                if kw in re.sub(r"\s+", " ", rows.nth(ri).inner_text()):
                    cb = rows.nth(ri).locator(".el-checkbox, input[type=checkbox]").first
                    cls = (cb.get_attribute("class") or "") + " " + (
                        (cb.locator("xpath=ancestor::*[contains(@class,'el-checkbox')][1]").get_attribute("class") or "")
                        if cb.evaluate("e => e.type") == "checkbox" else "")
                    if "is-checked" in cls or (cb.evaluate("e => e.type") == "checkbox" and cb.is_checked()):
                        return (gi, ri)
                    cb.click(); pg.wait_for_timeout(400)
                    return (gi, ri)
        except Exception:
            continue
    return None


COLS5 = ["结算年月", "发放人数", "经济补偿金", "管理费", "费用"]


def part_main(pg):
    goto(pg, "tddy", 3200)
    pane = vpane(pg)
    # 步1 进页不自动查=空网格正常
    n0 = row_count(pg)
    ok(1, "S1 进页空网格(不自动查=旧形)", n0 == 0, f"rows={n0}", "✅" if n0 == 0 else "⚠️")
    ok(1, "S1 四区齐全 h4+查询+两键", body_has(pg, "经济补偿金清单") and has_btn(pg, "发放明细") and has_btn(pg, "经济补偿金清单"), "", "✅")
    # 步2 留空查询 5 列
    btn(pg, "查询").click(); pg.wait_for_timeout(2400)
    n1 = row_count(pg)
    th = ths(pg)
    thn = [re.sub(r"\s+", "", t.split("\n")[0]) for t in th]
    miss = [c for c in COLS5 if c not in thn]
    ok(2, "S2 查询出行+5 列列头逐字", n1 > 0 and not miss, f"rows={n1} miss={miss}", "🚨" if (n1 == 0 or miss) else "✅")
    rows1 = rows_txt(pg)
    shot(pg, "s2_rows")
    # 步3 like 过滤+不存在词空
    if n1:
        kw0 = re.sub(r"\s+", " ", rows1[0])
        toks = [t for t in re.split(r"\s+", kw0) if t and not re.fullmatch(r"[\d.,]+", t)]
        kw = None
        for t in toks:
            if re.search(r"[一-龥]", t) and t not in COLS5:
                kw = t
                break
        if not kw:
            kw = "吉林"
    else:
        kw = "吉林"
    inp = inp_exact(pg, "结算单元名称")
    inp.fill(kw); pg.wait_for_timeout(300)
    btn(pg, "查询").click(); pg.wait_for_timeout(2200)
    n2 = row_count(pg)
    inp.fill("不存在单元xyz"); pg.wait_for_timeout(300)
    btn(pg, "查询").click(); pg.wait_for_timeout(2200)
    n3 = row_count(pg)
    ok(3, f"S3 like '{kw}' 收窄+不存在词空网格", n3 == 0 and (n1 == 0 or n2 <= n1),
       f"'{kw}'→{n2} 不存在→{n3}", "✅" if n3 == 0 else "⚠️")
    inp.fill(""); pg.wait_for_timeout(300)
    btn(pg, "查询").click(); pg.wait_for_timeout(2200)
    nR = row_count(pg)
    # 步4 翻页器在
    pgn = pane.locator(".el-pagination").count()
    ok(4, "S4 翻页器在", pgn >= 1, f"n={pgn}", "✅" if pgn else "⚠️")
    if nR == 0:
        ok(5, "S5/S6/S8 无在役行·勾行腿全跳", False, "空网格(非异常)·写腿下载/弹窗未实弹", "⚠️")
        return
    # 步5 发放明细 未勾门
    ts = toast_after(pg, lambda: btn(pg, "发放明细").click())
    ok(5, "S5 发放明细 未勾门 请选择结算单元。", hit(ts, "请选择结算单元"), f"toasts={ts}", "✅" if hit(ts, "请选择结算单元") else "⚠️")
    # 步6 勾行→发放明细下载(静默)
    rows_dbg = rows_txt(pg)
    row0 = rows_dbg[0]
    try:
        r0live = vpane(pg).locator(".el-table__row").first.inner_text()
    except Exception as e9:
        r0live = f"EXC:{str(e9)[:60]}"
    print(f"  [DBG] rows_txt[0]={row0[:40]!r} live[0]={r0live[:40]!r} nrows={len(rows_dbg)}")
    gres = gcheck(pg, row0[:20])
    used = f"text-match:{row0[:16]!r}"
    if gres is None:
        # 兜底: 直接点首行 checkbox(text-match 失配=inner_text 空白形差·非产品问题)
        fr = vpane(pg).locator(".el-table__row:visible").first
        try:
            fr.locator(".el-checkbox").first.click(timeout=6000)
            used = "first-row-checkbox"
        except Exception as e2:
            # 诊断: 复选框中心点 elementFromPoint=谁在拦截
            try:
                who = fr.locator(".el-checkbox").first.evaluate(
                    "e => { const r = e.getBoundingClientRect();"
                    " const el = document.elementFromPoint(r.x + r.width/2, r.y + r.height/2);"
                    " return el ? (el.tagName + '.' + (el.className||'').toString().slice(0,60)) : 'none'; }")
            except Exception as e3:
                who = f"diagEXC:{str(e3)[:50]}"
            try:
                fr.locator(".el-checkbox").first.dispatch_event("click")
                pg.wait_for_timeout(500)
                used = f"js-dispatch after real-click-blocked by={who}"
            except Exception as e4:
                used = f"fallback-EXC:{str(e2)[:120]} who={who} dispEXC:{str(e4)[:60]}"
    pg.wait_for_timeout(400)
    # 勾选态核实(防 gcheck 静默未勾)
    checked = False
    try:
        grids = vpane(pg).locator(".el-table")
        for gi in range(min(grids.count(), 6)):
            rws = grids.nth(gi).locator(".el-table__row")
            for ri in range(min(rws.count(), 60)):
                cb = rws.nth(ri).locator(".el-checkbox").first
                if "is-checked" in (cb.get_attribute("class") or ""):
                    checked = True
                    break
            if checked:
                break
    except Exception:
        pass
    nd = len(DLS)
    toasts6 = []
    try:
        with pg.expect_download(timeout=20000) as di:
            toasts6 = toast_after(pg, lambda: btn(pg, "发放明细").click())
        d = di.value
        fn = dl_name(d)
        d.save_as(os.path.join(WORKDIR, "g12_70_detail_" + fn))
        DLS.append(fn)
        ok(6, "S6 发放明细下载 xlsx(静默无 toast=旧形)", bool(fn), f"file={fn}", "✅")
        print(f"  [DL] S6 发放明细 → {fn}")
    except Exception as e:
        ok(6, "S6 发放明细下载", False, f"EXC {str(e)[:80]} checked={checked} how={used} toasts={toasts6}", "⚠️")
    # 步7 清单 未勾门(先取消勾选: 再点同行=反选)
    unsel = js_unsel(pg)
    ts = toast_after(pg, lambda: btn(pg, "经济补偿金清单").click())
    ok(7, "S7 清单 未勾门 请选择结算单元。", hit(ts, "请选择结算单元"), f"toasts={ts} unsel={unsel}", "✅" if hit(ts, "请选择结算单元") else "⚠️")
    # 步8 勾行→费用清单弹窗(顶注/code/iframe)
    js_sel(pg)
    btn(pg, "经济补偿金清单").click()
    dlg = None
    for _ in range(8):
        pg.wait_for_timeout(800)
        dlg = dlg_overlay(pg, "费用清单")
        if dlg and dlg.locator("iframe").count():
            break
    if dlg is None:
        ok(8, "S8 费用清单弹窗", False, "弹窗未开", "🚨")
        return
    dtxt = re.sub(r"\s+", " ", dlg.inner_text())
    top = ("单元" in dtxt and "费用结算年月" in dtxt)
    code = ("efe54027-32fb-4df1-9af0-cd2e6c779d4d" in dtxt) or ("reportId" in dtxt)
    nif = dlg.locator("iframe").count()
    ok(8, "S8 弹窗 顶注+报表通道 code(efe54027)+iframe(540px)", top and code and nif >= 1,
       f"top={top} code={code} iframes={nif} txt~{dtxt[:90]!r}", "🚨" if not (top and code and nif) else "✅")
    shot(pg, "s8_dialog")
    # 步9 费用清单确认 灰挂账
    bdis = False
    for bt in dlg.locator("button:visible").all():
        if "费用清单确认" in (bt.inner_text() or ""):
            bdis = bt.is_disabled()
            break
    ok(9, "S9 费用清单确认 灰不可点=已知挂账(勿报异常)", bdis, f"disabled={bdis}", "✅" if bdis else "⚠️")
    # 步10 关闭→重开
    cb = dlg.locator("button:visible").filter(has_text="关")
    if cb.count():
        cb.first.click(); pg.wait_for_timeout(900)
    closed = pg.locator(".el-overlay-dialog:visible").count() == 0
    js_sel(pg)
    btn(pg, "经济补偿金清单").click()
    dlg2 = None
    for _ in range(6):
        pg.wait_for_timeout(700)
        dlg2 = dlg_overlay(pg, "费用清单")
        if dlg2:
            break
    ok(10, "S10 关闭+重开(重新取上下文)", closed and dlg2 is not None, f"closed={closed} reopen={dlg2 is not None}", "✅" if (closed and dlg2) else "⚠️")
    if dlg2:
        c2 = dlg2.locator("button:visible").filter(has_text="关")
        if c2.count():
            c2.first.click(); pg.wait_for_timeout(700)


PARTS = {"MAIN": part_main}

with sync_playwright() as pw:
    b, pg = launch(pw)
    wire(pg)
    wire2(pg)
    try:
        PARTS[PART](pg)
    except Exception as e:
        import traceback
        ok(999, f"PART {PART} 主流程", False, f"EXC {type(e).__name__}: {str(e)[:200]}", "🚨")
        traceback.print_exc()
        try:
            cleanup_overlays(pg)
        except Exception:
            pass
    b.close()

cap_dump()
summary_extra()
print("== PART ==", PART)
exit_code()
