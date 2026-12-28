#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe548_tab2.py — 单548 C7 tab2 历史异议信息页签折叠辨析双证·第二证(8091 运行态·纯只读零写)。
539 ui2 跑档已证: 七键 DOM 7/7 在(含 btn_reset1)但 vis=False——=tab2 非激活页签伪影待辨析
(539 页签折叠伪影课: vis=False 三组成因必静态源亲读辨析)。静态第一证已在案:
tdcb_cont.jsp:132 tab2=正常 ContentPane(无 display:none)+js:39 connect 活+:42-45 隐表
(jsid_import/btn_gycx/btn_gy/jsid_commit 四件)不含 btn_reset1/btn_query1。
本腿: 点 tab2 页签(native el.click·529 恒形)→btn_reset1 vis 翻转→原生点击 btn_reset1
(resetForm1 :111-115=纯客户端 store reset+addRow+rebind 零服务端调用零写)→无 pageerror
→tab2 可达+键活定谳。若点不开/vis 恒 False→死键申报不搬。
用法: python3 -u scripts/ddcp548/probe548_tab2.py http://localhost:8091/rcpq run_8091
输出: work/ddcp548/probe548_tab2_<RUN>.log (+json)
"""
import json, os, sys
from datetime import datetime
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8091/rcpq"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run_8091"
WORK = "/home/ubuntu/github/rainbow-rcpq/work/ddcp548"
LOG = f"{WORK}/probe548_tab2_{RUN}.log"
JSN = f"{WORK}/probe548_tab2_{RUN}.json"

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

# widgetid 扫描(539 ui2 JS_WID 同形)+页签候选扫
JS_WID = """() => JSON.stringify(Array.from(document.querySelectorAll('[widgetid]')).map(b => ({
  id: b.getAttribute('widgetid') || '', vis: !!(b.offsetParent || b.getClientRects().length),
  lbl: b.getAttribute('label') || '' })))"""
JS_TABS = """() => JSON.stringify(Array.from(document.querySelectorAll(
  '.dijitTab, .tabLabel, [widgetid$="tab1"], [widgetid$="tab2"], [dojoType*="ContentPane"]')).map(b => ({
  tag: b.tagName, cls: (b.className||'').slice(0,60), wid: b.getAttribute('widgetid')||'',
  t: ((b.innerText||'')+'').trim().slice(0,20),
  vis: !!(b.offsetParent || b.getClientRects().length) })))"""

data = {"run": RUN, "base": BASE, "ts": datetime.now().isoformat(timespec="seconds")}

with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:160]))

    # 登录(539 ui2 同形·凭据 env 缺省同 ui 主腿)
    pg.goto(f"{BASE}/", wait_until="networkidle", timeout=30000)
    if pg.locator("#j_username").count():
        pg.locator("#j_username").fill(os.environ.get("OLD_USER", "zhanghsh"))
        pg.locator("#j_password").fill(os.environ.get("OLD_PASS", "888888"))
        pg.locator("#j_password").press("Enter")
        pg.wait_for_load_state("networkidle", timeout=30000)
    ok("L", "login", pg.locator("#j_username:visible").count() == 0, f"url={pg.url[-50:]}")

    pg.goto(f"{BASE}/pages/td/c/b/tdcb_cont.jsp", wait_until="networkidle", timeout=25000)
    pg.wait_for_timeout(1500)

    def scan():
        wids, tabs = [], []
        for fr in pg.frames:  # 全 frame 扫(486 恒行)
            try:
                ws = json.loads(fr.evaluate(JS_WID))
                for x in ws: x["frame"] = fr.url.split("/")[-1][:30]
                wids.extend(ws)
                ts = json.loads(fr.evaluate(JS_TABS))
                for x in ts: x["frame"] = fr.url.split("/")[-1][:30]
                tabs.extend(ts)
            except Exception:
                pass
        return wids, tabs

    wids0, tabs0 = scan()
    vis0 = {x["id"]: x["vis"] for x in wids0}
    data["before"] = {"btn_reset1": vis0.get("btn_reset1"), "btn_query1": vis0.get("btn_query1"),
                      "jsid_do": vis0.get("jsid_do")}
    w(f"T1 载入态 vis: btn_reset1={vis0.get('btn_reset1')} btn_query1={vis0.get('btn_query1')} "
      f"jsid_do(tab1 对照)={vis0.get('jsid_do')}")
    ok("T1", "载入态 btn_reset1 vis=False(页签未激活伪影基线)", vis0.get("btn_reset1") is False,
       f"btn_query1={vis0.get('btn_query1')}")
    data["tabs0"] = tabs0[:20]

    # 点 tab2 页签(候选=文本含 历史异议信息 的可点元素·native el.click 529 恒形)
    clicked = pg.evaluate("""() => {
      const cands = Array.from(document.querySelectorAll(
        '.dijitTab, .tabLabel, span, div')).filter(e =>
          ((e.innerText||'')+'').trim() === '历史异议信息' &&
          (e.offsetParent || e.getClientRects().length));
      if (!cands.length) return 'NONE';
      let el = cands[0];
      // 最近的页签形祖先(有 class 的)优先
      for (const c of cands) if ((c.className||'').match(/tab|Tab/)) { el = c; break; }
      el.click();
      return el.tagName + '|' + (el.className||'').slice(0,50);
    }""")
    pg.wait_for_timeout(1200)
    data["tab_click"] = clicked
    w(f"T2 点 tab2 页签: clicked={clicked}")

    wids1, _ = scan()
    vis1 = {x["id"]: x["vis"] for x in wids1}
    data["after"] = {"btn_reset1": vis1.get("btn_reset1"), "btn_query1": vis1.get("btn_query1"),
                     "jsid_do": vis1.get("jsid_do")}
    w(f"T3 点击后 vis: btn_reset1={vis1.get('btn_reset1')} btn_query1={vis1.get('btn_query1')} "
      f"jsid_do={vis1.get('jsid_do')}")
    ok("T2", "tab2 页签点击生效(候选命中)", clicked != "NONE", str(clicked)[:80])
    ok("T3", "btn_reset1 vis 翻转 True(tab2 可达·活键第二证)", vis1.get("btn_reset1") is True,
       f"btn_query1={vis1.get('btn_query1')}")

    # 原生点击 btn_reset1(resetForm1 纯客户端零写证明)
    r = pg.evaluate("""() => {
      const els = Array.from(document.querySelectorAll('[widgetid=btn_reset1]'))
        .filter(e => e.offsetParent || e.getClientRects().length);
      if (!els.length) return 'NOT_VISIBLE';
      els[0].click();
      return 'CLICKED';
    }""")
    pg.wait_for_timeout(1000)
    data["reset1_click"] = r
    ok("T4", "btn_reset1 可点+点击后无 pageerror(resetForm1 纯客户端零写)",
       r == "CLICKED" and not errs, f"click={r} pageerror={errs[:2] if errs else '无'}")
    w(f"-- pageerror 全程={errs[:3] if errs else '无'}")

    out.close()
    json.dump(data, open(JSN, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    br.close()

print(f"== SUMMARY {RUN}: PASS={NP} FAIL={NF} log={LOG}")
