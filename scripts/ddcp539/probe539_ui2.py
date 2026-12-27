#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe539_ui2.py — 单539 ③收口补拍腿: tdcb(C1-C7) 旧侧 8091 单页断言(纯只读·零点击零写)。
probe539_ui.py O 腿 20 页清单漏 tdcb(C1-C7 旧侧未单列)——本腿闭全账。
用法: python3 -u scripts/ddcp539/probe539_ui2.py http://localhost:8091/rcpq run_8091
输出: work/ddcp539/probe539_ui2_<RUN>.log (+json)
"""
import json, os, sys
from datetime import datetime
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8091/rcpq"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run_8091"
WORK = "/home/ubuntu/github/rainbow-rcpq/work/ddcp539"
LOG = f"{WORK}/probe539_ui2_{RUN}.log"
JSN = f"{WORK}/probe539_ui2_{RUN}.json"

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

JS_OLD = """() => JSON.stringify(Array.from(document.querySelectorAll('[dojoType*="Button"],button,input[type=button],input[type=submit]')).map(b => ({
  id: b.id || '', lbl: b.getAttribute('label') || '', t: ((b.innerText || b.value || '') + '').trim().slice(0, 30),
  vis: !!(b.offsetParent || b.getClientRects().length) })))"""
JS_WID = """() => JSON.stringify(Array.from(document.querySelectorAll('[widgetid]')).map(b => ({
  id: b.getAttribute('widgetid') || '', vis: !!(b.offsetParent || b.getClientRects().length),
  lbl: b.getAttribute('label') || '' })))"""

data = {"run": RUN, "base": BASE, "ts": datetime.now().isoformat(timespec="seconds")}

with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:120]))

    # 登录(357 形·凭据 env 缺省同 ui 主腿)
    pg.goto(f"{BASE}/", wait_until="networkidle", timeout=30000)
    if pg.locator("#j_username").count():
        pg.locator("#j_username").fill(os.environ.get("OLD_USER", "zhanghsh"))
        pg.locator("#j_password").fill(os.environ.get("OLD_PASS", "888888"))
        pg.locator("#j_password").press("Enter")
        pg.wait_for_load_state("networkidle", timeout=30000)
    ok("L", "login", pg.locator("#j_username:visible").count() == 0, f"url={pg.url[-50:]}")

    pg.goto(f"{BASE}/pages/td/c/b/tdcb_cont.jsp", wait_until="networkidle", timeout=25000)
    pg.wait_for_timeout(1500)
    btns, wids = [], []
    for fr in pg.frames:  # 全 frame 扫(486 恒行)
        try:
            bs = json.loads(fr.evaluate(JS_OLD))
            for b in bs: b["frame"] = fr.url.split("/")[-1][:30]
            btns.extend(bs)
            ws = json.loads(fr.evaluate(JS_WID))
            for x in ws: x["frame"] = fr.url.split("/")[-1][:30]
            wids.extend(ws)
        except Exception:
            pass
    ids = {b["id"] for b in wids} | {b["id"] for b in btns}
    vis = {b["id"]: b["vis"] for b in wids}
    data["tdcb_wids"] = wids

    # C1-C7 七键: btn_reset(:100)/jsid_export(:119)/jsid_export1(:122)/jsid_export2(:123)/jsid_do(:125)/jsid_undo(:126)/btn_reset1(:171)
    want = {"btn_reset": "清空条件", "jsid_export": "导出", "jsid_export1": "减员申报表",
            "jsid_export2": "新系统减员报盘", "jsid_do": "已申报", "jsid_undo": "未申报", "btn_reset1": "重置"}
    got = [k for k in want if k in ids]
    miss = [k for k in want if k not in ids]
    ok("O20", "tdcb 七键在DOM(C1-C7)", len(got) == 7, f"{len(got)}/7 缺={miss}")
    lab_hit = [k for k, lb in want.items() if lb in {b.get("lbl") or b.get("t") for b in wids + btns}]
    ok("O21", "tdcb label 对拍", len(lab_hit) == 7, f"label命中={len(lab_hit)}/7")
    w("-- tdcb vis 证据: " + " ".join(f"{k}={vis.get(k)}" for k in want))
    w(f"-- pageerror={errs[:3] if errs else '无'}")

    out.close()
    json.dump(data, open(JSN, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    br.close()

print(f"== SUMMARY {RUN}: PASS={NP} FAIL={NF} log={LOG}")
