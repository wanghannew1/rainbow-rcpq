#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe549_dialogs.py — 单549 tdcq 弹窗列头 label 8091 运行态直证(纯只读)。

静态锚已拍(旧仓 pages/ 树亲读):
  doView4(tdcq_cont.js:204-223)→view5.jsp title=基数确认名单(:211)·view5 内 TitlePane
  title=社保与医保基数不符(jsp:24)·cells renderType=aaa301/aaa301_1(:31-33);
  doView2(:158-183)→view3.jsp title=未生效基数名单(:165)·TitlePane=未生效基数名单(jsp:24)
  ·cells=aac002/aaa001/atc90p(codelist atc90p)/aaa301/aaa301_1(:30-35);
  doView1→view2.jsp(=#25 已承载 wsb 页签·进窗 PROC PRC_社保未申报 真域写→禁开禁深链=静态备案);
  doView3→view4.jsp(=#24 jsid_view 自隐候裁·title=社保和医保基数不符名单 :192)。
本腿=列 label 权威直证: 深链直开 view5/view3 两弹窗 jsp(进窗只查 AA97 零写·dialogData 缺省
con 带 undefined 空集但列头先渲染=page_render 先行)+抓 th 列头文本对位 renderType。
view2 列域=既有 jishu.js wsb 区列集对照(dw aaa101/aae019/psum+gr aaa000/bxzt/aaa031)静态备案。
用法: python3 -u scripts/ddcp549/probe549_dialogs.py http://localhost:8091/rcpq run_8091
输出: work/ddcp549/probe549_dialogs_<RUN>.log (+json)
"""
import json, os, sys
from datetime import datetime
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8091/rcpq"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run_8091"
WORK = "/home/ubuntu/github/rainbow-rcpq/work/ddcp549"
os.makedirs(WORK, exist_ok=True)
LOG = f"{WORK}/probe549_dialogs_{RUN}.log"
JSN = f"{WORK}/probe549_dialogs_{RUN}.json"

print(f"# BASE={BASE} run={RUN} RUN_TS={datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
out = open(LOG, "w", encoding="utf-8")
def w(s=""):
    print(s); out.write(s + "\n")

NP, NF = 0, 0
def ok(step, name, cond, extra=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP + 1, NF) if cond else (NP, NF + 1)
    w(f"{step} {tag} {name}" + (f" | {extra}" if extra else ""))

JS_HEADERS = """() => JSON.stringify(Array.from(document.querySelectorAll('.dojoxGrid-header-cell'))
  .map(th => ({ t: (th.textContent || '').trim(), m: th.getAttribute('cellidx') || '' })))"""
JS_PANE = """() => JSON.stringify(Array.from(document.querySelectorAll('.dijitTitlePaneTitle'))
  .map(e => (e.textContent || '').trim()))"""

data = {"run": RUN, "base": BASE, "ts": datetime.now().isoformat(timespec="seconds")}

with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:160]))

    # 登录(549 legacy 同形)
    pg.goto(f"{BASE}/", wait_until="networkidle", timeout=30000)
    if pg.locator("#j_username").count():
        pg.locator("#j_username").fill(os.environ.get("OLD_USER", "zhanghsh"))
        pg.locator("#j_password").fill(os.environ.get("OLD_PASS", "888888"))
        pg.locator("#j_password").press("Enter")
        pg.wait_for_load_state("networkidle", timeout=30000)
    ok("L", "login", pg.locator("#j_username:visible").count() == 0, f"url={pg.url[-50:]}")

    # ══ view5(=新 #23 承载面·title=基数确认名单 js:211) ══
    errs.clear()
    pg.goto(f"{BASE}/pages/td/c/q/tdcq_dialog_view5.jsp", wait_until="networkidle", timeout=25000)
    pg.wait_for_timeout(2000)
    hdr = []
    for fr in pg.frames:
        try:
            hdr = json.loads(fr.evaluate(JS_HEADERS))
            if hdr: break
        except Exception: pass
    panes = []
    for fr in pg.frames:
        try:
            panes = json.loads(fr.evaluate(JS_PANE))
            if panes: break
        except Exception: pass
    w(f"view5 列头: {json.dumps(hdr, ensure_ascii=False)}")
    w(f"view5 TitlePane: {panes}")
    data["view5"] = {"headers": hdr, "panes": panes, "errs": errs[:3]}
    ok("D1", "view5 列头渲染(2 列 aaa301/aaa301_1 label 直证)", len(hdr) >= 2,
       f"n={len(hdr)} labels={[h['t'] for h in hdr]}")
    ok("D2", "view5 TitlePane=社保与医保基数不符(静态 jsp:24 对位)",
       any("社保与医保基数不符" in x for x in panes), f"panes={panes}")

    # ══ view3(=新 #26 承载面·title=未生效基数名单 js:165) ══
    errs.clear()
    pg.goto(f"{BASE}/pages/td/c/q/tdcq_dialog_view3.jsp", wait_until="networkidle", timeout=25000)
    pg.wait_for_timeout(2000)
    hdr3 = []
    for fr in pg.frames:
        try:
            hdr3 = json.loads(fr.evaluate(JS_HEADERS))
            if hdr3: break
        except Exception: pass
    panes3 = []
    for fr in pg.frames:
        try:
            panes3 = json.loads(fr.evaluate(JS_PANE))
            if panes3: break
        except Exception: pass
    w(f"view3 列头: {json.dumps(hdr3, ensure_ascii=False)}")
    w(f"view3 TitlePane: {panes3}")
    data["view3"] = {"headers": hdr3, "panes": panes3, "errs": errs[:3]}
    ok("D3", "view3 列头渲染(5 列 aac002/aaa001/atc90p/aaa301/aaa301_1 label 直证)", len(hdr3) >= 5,
       f"n={len(hdr3)} labels={[h['t'] for h in hdr3]}")
    ok("D4", "view3 TitlePane=未生效基数名单(静态 jsp:24 对位)",
       any("未生效基数名单" in x for x in panes3), f"panes={panes3}")

    out.close()
    json.dump(data, open(JSN, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    br.close()

print(f"== SUMMARY {RUN}: PASS={NP} FAIL={NF} log={LOG}")
sys.exit(0 if NF == 0 else 1)
