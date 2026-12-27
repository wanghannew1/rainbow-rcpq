#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g13.py — 指导书-13 险金测算(calc 面)逐步实测·组γ。只读测算(AC10 机器补=过程内)。
用法: ui486_g13.py [BASE] [RUN]"""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui486_gb import *   # noqa
from playwright.sync_api import sync_playwright

init_args("g13")
PART = sys.argv[3] if len(sys.argv) > 3 else "MAIN"
print("# PART =", PART)
CT = "10000008"

PROCS = []


def wire2(pg):
    from urllib.parse import unquote

    def on_r(r):
        try:
            u = r.url
            if r.request.method == "POST" and ("/proc/" in u or "/wb/" in u):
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
    for p in PROCS[-15:]:
        print("  ", p)


def vpane(pg):
    p = pg.locator(".el-tab-pane:visible")
    return p.first if p.count() else pg


F16 = ["养老缴费基数", "医保缴费基数", "公积金缴费基数", "养老单位缴", "养老个人缴", "失业单位缴",
       "失业个人缴", "医疗单位缴", "医疗个人缴", "生育单位缴", "工伤单位缴", "单位公积金月缴存额",
       "个人公积金月缴存额", "单位险金合计", "个人险金合计", "合计（险金）"]


def res_grid(pg):
    """结果块 descriptions 单元格文本列表"""
    pane = vpane(pg)
    els = pane.locator(".el-descriptions__cell, .el-descriptions-item__cell")
    return [re.sub(r"\s+", " ", e.inner_text()) for e in els.all()]


def calc_click(pg):
    pane = vpane(pg)
    btn(pg, "计算").click(); pg.wait_for_timeout(2600)


def part_main(pg):
    goto(pg, "calc", 3000)
    pane = vpane(pg)
    # 步1 表单三件+默认 202611
    fmin = pane.locator(".el-form input")
    yinp0 = pane.locator("input[placeholder='202611']").first
    ok(1, "S1 表单三件(合同号/所属年月/计算)", has_btn(pg, "计算") and fmin.count() >= 2 and yinp0.count() >= 1,
       f"form_inputs={fmin.count()} ym_ph={yinp0.count()}", "✅")
    ym = yinp0.input_value()
    ok(1, "S1 所属年月默认 202611(写死·已知)", "2026-11" in ym or "202611" in ym, f"val={ym!r}", "✅" if ("2026-11" in ym or "202611" in ym) else "⚠️")
    # 步2 空合同号拦
    ts = toast_after(pg, lambda: calc_click(pg))
    ok(2, "S2 空合同号拦 填合同号 ATC900", any("填合同号" in t for t in ts), f"toasts={ts}", "✅" if any("填合同号" in t for t in ts) else "⚠️")
    # 步3 合同号+202612 计算
    cinput = fmin.nth(0)
    cinput.fill(CT); pg.wait_for_timeout(300)
    yinp = pane.locator("input[placeholder='202611']").first
    yinp.fill("2026-12"); yinp.press("Enter"); pg.click("body"); pg.wait_for_timeout(400)
    yv3 = pane.locator("input[placeholder='202611']").first.input_value()
    print(f"  [DBG] S3 ym-after-fill={yv3!r}")
    calc_click(pg)
    cells = res_grid(pg)
    joined = " ".join(cells)
    got = [f for f in F16 if f in joined]
    ok(3, f"S3 计算结果块 16 字段齐(实得 {len(got)})", len(got) >= 14, f"got={len(got)} miss={[f for f in F16 if f not in got]}", "⚠️" if len(got) < 14 else "✅")
    shot(pg, "s3_result")
    # 步4 对账 atc9eh ≈ bba200+baa200
    def cellv(label):
        for i, c in enumerate(cells):
            if label in c:
                if i + 1 < len(cells):
                    m = re.search(r"(-?[\d,][\d,.]*)\s*$", cells[i + 1])
                    if m:
                        return float(m.group(1).replace(",", ""))
                return None
        return None
    v_bb, v_ba, v_eh = cellv("单位险金合计"), cellv("个人险金合计"), cellv("合计（险金）")
    if None not in (v_bb, v_ba, v_eh):
        ok(4, "S4 对账 合计≈单位+个人", abs(v_eh - (v_bb + v_ba)) < 0.02, f"atc9eh={v_eh} bba200={v_bb} baa200={v_ba}", "✅" if abs(v_eh - (v_bb + v_ba)) < 0.02 else "⚠️")
    else:
        ok(4, "S4 对账三值", False, f"bb={v_bb} ba={v_ba} eh={v_eh}", "⚠️")
    print(f"  [VAL] 单位险金合计={v_bb} 个人险金合计={v_ba} 合计(险金)={v_eh}")
    # 步5 换月 202611 重算
    yinp = pane.locator("input[placeholder='202611']").first
    yinp.fill("202611"); yinp.press("Enter"); pg.click("body"); pg.wait_for_timeout(400)
    calc_click(pg)
    cells5 = res_grid(pg)
    j5 = " ".join(cells5)
    err_txt = ""
    bad = pane.locator(".bad, [class*=bad]")
    if bad.count():
        err_txt = re.sub(r"\s+", " ", bad.first.inner_text())
    ok(5, "S5 换月 202611 重算=刷新或红字原文(行为待核如实录)", len(cells5) > 0 or err_txt,
       f"cells={len(cells5)} err={err_txt[:90]!r} sample={j5[:60]!r}", "⚠️")
    # 步6 假合同号
    cinput = fmin.nth(0)
    cinput.fill("999999999"); pg.wait_for_timeout(300)
    yinp = pane.locator("input[placeholder='202611']").first
    yinp.fill("2026-12"); yinp.press("Enter"); pg.click("body"); pg.wait_for_timeout(400)
    calc_click(pg)
    cells6 = res_grid(pg)
    bad = pane.locator(".bad, [class*=bad]")
    err6 = re.sub(r"\s+", " ", bad.first.inner_text()) if bad.count() else ""
    ok(6, "S6 假合同号 红字原文+页面不崩", bool(err6) or len(cells6) == 0, f"err={err6[:90]!r} cells={len(cells6)}", "⚠️" if not err6 else "✅")
    shot(pg, "s6_bad")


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
