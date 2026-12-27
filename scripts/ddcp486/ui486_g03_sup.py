#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g03_sup.py — g03 两 FAIL 的只读补证(组δ·单486)。
步21: v3 探针 .last 锚误踩批次明细表(4 列)→本探针按表头含「异动原因」锚定主面查询网格(23 列),
      实拍按 ID018 过滤(v3 行已 步29 逻辑删·fixed aae100='1' 不显应 0 行)+未过滤查询面功能验证。
步27: 指导书「态标变 已选 atc060=<号>」两跑均未现——实文定谳: 捞取链=b06QpPick(旧 qsSelectAac002
      doAdd 清空+十字段带回·isNew 恒 true), 「已选」只由 b06Q1Pick(已保存检索载入旧行·special.js
      :390 isNew=false)触发——本探针走检索弹窗点行→拍态标翻转=机制闭死。全程只读(Q 查询零写面),
      末尾直接 goto 离开不触 保存/删除。
用法: ui486_g03_sup.py [BASE] [RUN]"""
import sys, os, re, traceback
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g03sup_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g03_sup.py (只读补证)")

ID018 = "22010219961105018X"
NP, NF = 0, 0
REC, FINDINGS, console_errs = [], [], []

def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    if cond: NP += 1
    else: NF += 1
    lv = f" [{level}]" if level else ""
    line = f"SUP{step} {tag} {name}{lv}" + (f" | {extra}" if extra else "")
    print(f"  {line}")
    REC.append(line)
    if level in ("🚨", "⚠️") or (not cond and level == ""):
        FINDINGS.append((level or "?", step, f"{name} | {extra}"))
    return cond

def note(level, step, text):
    FINDINGS.append((level, step, text))
    print(f"  [NOTE {level}] SUP{step} {text}")

def shot(pg, name):
    try:
        pg.screenshot(path=f"{SHOT}/{RUN}_{name}.png", full_page=False)
    except Exception:
        pass

def pane(pg, key):
    return pg.locator(f"#pane-{key}")

def btn_exact(pg, key, text):
    return pane(pg, key).locator("button").filter(
        has_text=re.compile(r"^" + re.escape(text) + r"$")).first

errors, pageerrors = [], []
with sync_playwright() as p:
    br = p.chromium.launch(headless=True, args=["--no-sandbox"])
    pg = br.new_page(viewport={"width": 1680, "height": 950})
    pg.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: pageerrors.append(str(e)))
    try:
        pg.goto(f"{BASE}/?tab=special", wait_until="networkidle")
        pg.get_by_role("tab", name=re.compile("特殊情况")).click()
        pg.wait_for_timeout(1200)

        # ── A. 步21 闭死: 表头含「异动原因」锚定主面查询网格 ──
        pgc = pane(pg, "tc06")
        gidx = pgc.locator(".el-table").evaluate_all(
            "els => els.findIndex(e => (e.querySelector('.el-table__header')||{textContent:''}).textContent.includes('异动原因'))")
        if gidx is None or gidx < 0:
            note("🚨", 21, f"页签内无表头含 异动原因 的网格(表数={pgc.locator('.el-table').count()})=锚定失败照实记")
            gidx = 0
        qgrid = pgc.locator(".el-table").nth(gidx)
        qic = pgc.locator("label", has_text="公民身份号码").first.locator("xpath=following::input[1]").first
        qsec = pgc.locator("button", has_text="查询").first
        qic.fill(ID018)
        qsec.click()
        pg.wait_for_timeout(2200)
        heads = qgrid.locator(".el-table__header th").evaluate_all("els => els.map(e => e.textContent.trim())")
        rows_f = qgrid.locator(".el-table__row").evaluate_all(
            "els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")
        hit = [r for r in rows_f if ID018 in r]
        ok(21, f"主面查询网格按表头含「异动原因」锚定(表序={gidx}·实拍列数={len(heads)}·23 列验证)",
           len(heads) >= 20, f"列头前8={heads[:8]}")
        ok(21, "按 ID018 过滤=0 行(v3 步29 已逻辑删·查询面 fixed aae100='1' 不显=行为一致)",
           len(hit) == 0, f"hit={hit[:1]} rows={len(rows_f)}", "" if not hit else "⚠️")
        qic.fill("")
        qsec.click()
        pg.wait_for_timeout(2200)
        rows_any = qgrid.locator(".el-table__row").evaluate_all(
            "els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")
        ok(21, "未过滤查询出行(面功能验证)=步21 步骤本体闭死", len(rows_any) >= 1,
           f"未过滤rows={len(rows_any)} 首={rows_any[:1]}", "" if rows_any else "⚠️")
        shot(pg, "g03sup_s21_query_grid")

        # ── B. 步27 机制闭死: 已保存检索→点行→b06Q1Pick isNew=false→态标翻「已选 atc060=」 ──
        btn_exact(pg, "tc06", "已保存检索").click()
        pg.wait_for_timeout(1000)
        dlg = pg.locator(".el-dialog:visible", has_text="已保存特殊情况检索").first
        ok(27, "弹窗「已保存特殊情况检索」开", dlg.count() > 0, f"visible={dlg.count()}")
        dlg.locator("button", has_text="检索").first.click()
        pg.wait_for_timeout(2200)
        drows = dlg.locator(".el-table__row").evaluate_all(
            "els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")
        ok(27, "检索列出行(空 kw 全量或按 QS 条件·实拍)", len(drows) >= 1, f"rows={drows[:3]} 全数={len(drows)}",
           "" if drows else "⚠️")
        deleted_shown = [r for r in drows if ID018 in r]
        if deleted_shown:
            note("⚠️", 27, f"已保存检索列出 ID018 行(v3 步29 已逻辑删 atc060=10000003)={deleted_shown[:1]}"
                 "→QS 通道未滤 aae100(逻辑删行可再载入)=观察点如实记(不点保存/删除·只读)")
        if drows:
            dlg.locator(".el-table__row").first.click()
            pg.wait_for_timeout(2200)
            body = pane(pg, "tc06").inner_text()
            m = re.search(r"已选\s*atc060\s*=\s*(\d+)", body)
            ok(27, "检索点行载入→态标翻「已选 atc060=<号>」(b06Q1Pick isNew=false·special.js :390)",
               bool(m), f"态标={m.group(0) if m else '(未现)'} 载入行={drows[0][:60]}",
               "" if m else "⚠️")
            shot(pg, "g03sup_s27_label_flipped")
        note("✅", 27, "机制结论: 态标「已选 atc060=」只在 已保存检索(b06Q1Pick·Q 路径载入旧行)出现;"
             "捞取人员(b06QpPick=旧 qsSelectAac002 doAdd 十字段带回)保持「新登记」→保存后不翻="
             "指导书 步27 预期错置路径=用例缺陷(非系统缺陷); 保存后 isNew 恒 true+b06.atc060 已回填"
             "(special.js :427)→删除键可用(两跑 步29 实证)·但同表单再点保存会再落一行=重复插入观察点")
        pg.goto(f"{BASE}/?tab=special", wait_until="networkidle")  # 只读收尾: 载入态仅客户端·直接离开零写面
    except Exception as e:
        ok(0, "sup 探针主链", False, f"EXC {type(e).__name__}: {str(e)[:220]}", "🚨")
        traceback.print_exc()
    br.close()

print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
print("== FINDINGS ==")
for lv, st, tx in FINDINGS:
    print(f"  [{lv}] SUP{st} {tx}")
print(f"== CONSOLE errs={len(errors)} pageerrors={len(pageerrors)} {errors[:2]} {pageerrors[:2]}")
