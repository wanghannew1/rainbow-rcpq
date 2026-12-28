#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe549_legacy.py — 单549 三面九键 8091 运行态复拍(纯只读·id_sb 死线点击零动作证)。

静态两证已在案(旧仓 pages/ 树亲读·两树 diff 同串):
  tdcl_cont.js :25/:32/:34 三 connect 注释(#19/#20/#18 死线)·:45-49 display:none 五行
  (#21/#22/#19/#20+票外 export5/import_3/check)·:41 tab2 removeChild(票外 tab 整移除);
  tdcq_cont.js :25 display:none 仅 jsid_view(#24)·:13-:17 五 connect 活;
  tdcc_cont.js :7 btn_del connect 活·jsp:110 label=删除·:81 grid_1 selectType:multiple。
本腿=运行态第三证: 九键 vis 实拍+id_sb 原生点击(doQuerySB 无 connect=零 handler→
预期零弹窗零 pageerror=可见死键定谳·548 doExport1 同形)。
用法: python3 -u scripts/ddcp549/probe549_legacy.py http://localhost:8091/rcpq run_8091
输出: work/ddcp549/probe549_legacy_<RUN>.log (+json)
"""
import json, os, sys
from datetime import datetime
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8091/rcpq"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run_8091"
WORK = "/home/ubuntu/github/rainbow-rcpq/work/ddcp549"
os.makedirs(WORK, exist_ok=True)
LOG = f"{WORK}/probe549_legacy_{RUN}.log"
JSN = f"{WORK}/probe549_legacy_{RUN}.json"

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

JS_WID = """() => JSON.stringify(Array.from(document.querySelectorAll('[widgetid]')).map(b => ({
  id: b.getAttribute('widgetid') || '', vis: !!(b.offsetParent || b.getClientRects().length),
  lbl: b.getAttribute('label') || '' })))"""
JS_NDIALOG = """() => document.querySelectorAll('.dijitDialog, .dijitDialogUnderlayWrapper').length"""

data = {"run": RUN, "base": BASE, "ts": datetime.now().isoformat(timespec="seconds")}

with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:160]))

    # 登录(548 tab2 同形)
    pg.goto(f"{BASE}/", wait_until="networkidle", timeout=30000)
    if pg.locator("#j_username").count():
        pg.locator("#j_username").fill(os.environ.get("OLD_USER", "zhanghsh"))
        pg.locator("#j_password").fill(os.environ.get("OLD_PASS", "888888"))
        pg.locator("#j_password").press("Enter")
        pg.wait_for_load_state("networkidle", timeout=30000)
    ok("L", "login", pg.locator("#j_username:visible").count() == 0, f"url={pg.url[-50:]}")

    def scan():
        wids = []
        for fr in pg.frames:  # 全 frame 扫(486 恒行)
            try:
                ws = json.loads(fr.evaluate(JS_WID))
                for x in ws: x["frame"] = fr.url.split("/")[-1][:30]
                wids.extend(ws)
            except Exception:
                pass
        return wids

    # ══ tdcl imp 面(#18-#22 五键) ══
    pg.goto(f"{BASE}/pages/td/c/l/tdcl_cont.jsp", wait_until="networkidle", timeout=25000)
    pg.wait_for_timeout(1500)
    vis = {x["id"]: x["vis"] for x in scan()}
    lbl = {x["id"]: x["lbl"] for x in scan()}
    w("── tdcl 面 vis 实拍 ──")
    for kid, expect, note in [
        ("id_sb", True, "#18 主按钮区:100·无 display:none·connect 注释 js:34=可见死键"),
        ("jsid_modify_current", False, "#19 toolbar:145·connect 注释 js:25+display:none js:48=双重死"),
        ("id_export", False, "#20 toolbar:146·connect 注释 js:32+display:none js:49=双重死"),
        ("jsid_export2", False, "#21 toolbar:147·connect 活 js:36+display:none js:45=自隐活线"),
        ("jsid_export4", False, "#22 toolbar:148·connect 活 js:37+display:none js:46=自隐活线"),
        ("jsid_query", True, "对照活键(查询 js:19 活线)"),
    ]:
        got = vis.get(kid)
        ok("C1", f"tdcl_{kid}_vis={expect}", got is expect,
           f"got={got} lbl={lbl.get(kid,'')[:20]} ({note})")
    data["tdcl_vis"] = {k: vis.get(k) for k in
                        ["id_sb", "jsid_modify_current", "id_export", "jsid_export2", "jsid_export4", "jsid_query"]}

    # id_sb 原生点击零动作证(doQuerySB 无 connect=零 handler)
    nd0 = 0
    for fr in pg.frames:
        try: nd0 += fr.evaluate(f"() => {JS_NDIALOG.rsplit('=> ',1)[1]}")
        except Exception: pass
    nd0 = pg.evaluate("() => " + JS_NDIALOG.split("() => ")[1])  # 主 frame 计
    r = pg.evaluate("""() => {
      const els = Array.from(document.querySelectorAll('[widgetid=id_sb]'))
        .filter(e => e.offsetParent || e.getClientRects().length);
      if (!els.length) return 'NOT_VISIBLE';
      els[0].click();
      return 'CLICKED';
    }""")
    pg.wait_for_timeout(1800)
    nd1 = pg.evaluate("() => " + JS_NDIALOG.split("() => ")[1])
    ok("C2", "id_sb 点击零动作(无弹窗+无 pageerror=connect 注释死线定谳·548 doExport1 同形)",
       r == "CLICKED" and nd1 == nd0 and not errs,
       f"click={r} dialog {nd0}->{nd1} pageerror={errs[:2] if errs else '无'}")
    data["id_sb_click"] = {"r": r, "nd0": nd0, "nd1": nd1, "errs": errs[:3]}

    # ══ tdcq hd 面(#23-#26 四键) ══
    pg.goto(f"{BASE}/pages/td/c/q/tdcq_cont.jsp", wait_until="networkidle", timeout=25000)
    pg.wait_for_timeout(1500)
    vis = {x["id"]: x["vis"] for x in scan()}
    lbl = {x["id"]: x["lbl"] for x in scan()}
    w("── tdcq 面 vis 实拍 ──")
    for kid, expect, note in [
        ("jsid_vhd", True, "#23 :83 查看基数确认名单·connect js:17 活·无隐藏=活键"),
        ("jsid_view", False, "#24 :106 查看超出上下限·connect js:13 活+display:none js:25=自隐活线"),
        ("jsid_view1", True, "#25 :107 查看未申报基数·connect js:14 活·无隐藏=活键"),
        ("jsid_view2", True, "#26 :108 查看未生效·connect js:15 活·无隐藏=活键"),
    ]:
        got = vis.get(kid)
        ok("C3", f"tdcq_{kid}_vis={expect}", got is expect,
           f"got={got} lbl={lbl.get(kid,'')[:24]} ({note})")
    data["tdcq_vis"] = {k: vis.get(k) for k in ["jsid_vhd", "jsid_view", "jsid_view1", "jsid_view2"]}

    # ══ tdcc sx 面(#39 btn_del) ══
    pg.goto(f"{BASE}/pages/td/c/c/tdcc_cont.jsp", wait_until="networkidle", timeout=25000)
    pg.wait_for_timeout(1500)
    vis = {x["id"]: x["vis"] for x in scan()}
    lbl = {x["id"]: x["lbl"] for x in scan()}
    w("── tdcc 面 vis 实拍 ──")
    ok("C4", "tdcc_btn_del_vis=True", vis.get("btn_del") is True,
       f"got={vis.get('btn_del')} lbl={lbl.get('btn_del','')} (jsp:110 label=删除·connect js:7 活=活键)")
    data["tdcc_vis"] = {"btn_del": vis.get("btn_del")}
    w(f"-- pageerror 全程={errs[:3] if errs else '无'}")
    ok("C5", "全程零 pageerror", not errs, "; ".join(errs[:2]))

    out.close()
    json.dump(data, open(JSN, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    br.close()

print(f"== SUMMARY {RUN}: PASS={NP} FAIL={NF} log={LOG}")
sys.exit(0 if NF == 0 else 1)
