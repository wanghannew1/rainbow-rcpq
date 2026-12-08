#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe_ddcp267_health.py — 267 R-W2·页健康预检(指导单 §一·E4 azaa 先例)

O 侧(8091)七页 init 探测: tdab_cont/tdab_dialog_xq/tdab_dialog_zz/tdhz_cont/
tdck_cont/tdcbf_cont/azba_cont——pageerror+关键 widget 存活判据(方法存在性·非 typeof,
266 run12 named-access 假象课)。init 断裂即记档→主探针走 store 直连等价面。
S 侧(8080)三入口(?tab=approval&sub=tdab / ?tab=hz / ?tab=query&sub=ip)随主探针
probe_write_W3 复跑自证(253 波已钉, 本波不单列)。
恒行: 只读探测零写入·凭据零字面量(cookie 文件只读直用)。
输出: work/ddcp267/health_probe.json
"""
import json, os, sys
from playwright.sync_api import sync_playwright

OLD = "http://localhost:8091/rcpq"
W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp267"
CJ = os.environ.get("COOKIE", "/home/ubuntu/github/rainbowpq/work/cj_8091_263.txt")

PAGES = [
    # (页, 断言 JS 源(无参 IIFE→{widget: alive?}), 关键 widget 判据说明)
    ("tdab_cont", """(() => { try {
      var r = {};
      r.grid = (typeof grid_1 !== 'undefined' && grid_1.getManager) ? 'ok' : 'MISS';
      r.btn_confirm = (typeof btn_confirm !== 'undefined' && btn_confirm.onClick) ? 'ok' : 'MISS';
      r.btn_cancel = (typeof btn_cancel !== 'undefined' && btn_cancel.onClick) ? 'ok' : 'MISS';
      r.ds = (typeof getDS === 'function' && getDS('v_ab01_tb90Store_1')) ? 'ok' : 'MISS';
      return JSON.stringify(r); } catch(e) { return 'THROW ' + e.message.slice(0,100); } })()""",
     "grid_1+btn_confirm(续签申请)+btn_cancel(终/中止)+行集 v_ab01_tb90Store_1"),
    ("tdab_dialog_xq", """(() => { try {
      var r = {};
      r.btn_confirm = (typeof btn_confirm !== 'undefined' && btn_confirm.onClick) ? 'ok' : 'MISS';
      r.form_1 = (typeof form_1 !== 'undefined' && form_1.getDescendants) ? 'ok' : 'MISS';
      r.form_2 = (typeof form_2 !== 'undefined' && form_2.getDescendants) ? 'ok' : 'MISS';
      r.qs = (typeof qs_aab004 !== 'undefined' && qs_aab004.getValue) ? 'ok' : 'MISS';
      return JSON.stringify(r); } catch(e) { return 'THROW ' + e.message.slice(0,100); } })()""",
     "btn_confirm(doConfirm 全门)+form_1(form_2)+qs_aab004"),
    ("tdab_dialog_zz", """(() => { try {
      var r = {};
      r.btn_confirm = (typeof btn_confirm !== 'undefined' && btn_confirm.onClick) ? 'ok' : 'MISS';
      r.form_1 = (typeof form_1 !== 'undefined' && form_1.getDescendants) ? 'ok' : 'MISS';
      r.form_2 = (typeof form_2 !== 'undefined' && form_2.getDescendants) ? 'ok' : 'MISS';
      r.atb90v = (function(){ try { var ws = form_1.getDescendants(); for (var i=0;i<ws.length;i++){ var b = ws[i].getBinding ? ws[i].getBinding() : null; if (b && b.name=='atb90v') return ws[i].setValue ? 'ok' : 'no-set'; } return 'no-widget'; } catch(e) { return 'probe-err'; } })();
      return JSON.stringify(r); } catch(e) { return 'THROW ' + e.message.slice(0,100); } })()""",
     "btn_confirm+form_1(form_2)+atb90v 输入件"),
    ("tdhz_cont", """(() => { try {
      var r = {};
      r.grid = (typeof grid_1 !== 'undefined' && grid_1.getManager) ? 'ok' : 'MISS';
      r.btn_query = (typeof btn_query !== 'undefined' && btn_query.onClick) ? 'ok' : 'MISS';
      r.ds = (typeof getDS === 'function' && getDS('tc10Store')) ? 'ok' : 'MISS';
      return JSON.stringify(r); } catch(e) { return 'THROW ' + e.message.slice(0,100); } })()""",
     "grid_1+btn_query+tc10Store(报增名册查询 REQ-1066d…)"),
    ("tdck_cont", """(() => { try {
      var r = {};
      r.q_query_bz = (typeof jsid_query_bz !== 'undefined' && jsid_query_bz.onClick) ? 'ok' : 'MISS';
      r.btn_all = (typeof btn_all !== 'undefined' && btn_all.onClick) ? 'ok' : 'HIDDEN-OR-MISS';
      r.btn_all_vis = (function(){ try { var s = (btn_all.domNode.style.display||'') + '/' + (btn_all.domNode.style.visibility||''); return s || 'default'; } catch(e) { return 'probe-err'; } })();
      r.next_bz_vis = (function(){ try { var s = (jsid_next_bz.domNode.style.display||'') + '/' + (jsid_next_bz.domNode.style.visibility||''); return s || 'default'; } catch(e) { return 'probe-err'; } })();
      r.grid_bz = (typeof grid_bz !== 'undefined' && grid_bz.getManager) ? 'ok' : 'MISS';
      r.ds = (typeof getDS === 'function' && getDS('tc9wStore_grid')) ? 'ok' : 'MISS';
      r.doAjax = (typeof doAjax === 'function') ? 'ok' : 'MISS';
      return JSON.stringify(r); } catch(e) { return 'THROW ' + e.message.slice(0,100); } })()""",
     "tdck: 查询件+grid_bz+doAjax; btn_all(报增成功)/jsid_next_bz 可见性(page_init :15/:25 隐藏考据)"),
    ("tdcbf_cont", """(() => { try {
      var r = {};
      r.grid = (typeof grid_1 !== 'undefined' && grid_1.getManager) ? 'ok' : 'MISS';
      r.ds = (typeof getDS === 'function' && getDS('tc04Store_grid')) ? 'ok' : 'MISS';
      return JSON.stringify(r); } catch(e) { return 'THROW ' + e.message.slice(0,100); } })()""",
     "tdcbf(缴费明细=新端 query/ip 同源页): grid_1+tc04Store_grid"),
    ("azba_cont", """(() => { try {
      var r = {};
      r.ds = (typeof getDS === 'function' && getDS('ac01Store')) ? 'ok' : 'MISS';
      r.form = (typeof root_1_3 !== 'undefined' && root_1_3.getBinding) ? 'ok' : 'MISS';
      return JSON.stringify(r); } catch(e) { return 'THROW ' + e.message.slice(0,100); } })()""",
     "azba(个人维护·azba 哨兵宿主页): ac01Store+root_1_3(azba_cont.js:106 bind 实锚)"),
]

def cookie():
    for ln in open(CJ):
        if "JSESSIONID" in ln and not ln.startswith("#"):
            return ln.strip().split("\t")[-1]
    raise SystemExit("no JSESSIONID in " + CJ)

out = {"pages": [], "verdict": "PASS"}
with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    ctx = b.new_context(viewport={"width": 1700, "height": 1050})
    ctx.add_cookies([{"name": "JSESSIONID", "value": cookie(), "domain": "localhost", "path": "/rcpq"}])
    pg = ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:160]))
    def _rewrite(route):
        route.continue_(url=route.request.url.replace("/rcpq/pages/", "/rcpq/lemis/pages/"))
    ctx.route("**/rcpq/pages/**", _rewrite)

    for name, probe, note in PAGES:
        url = f"{OLD}/lemis/pages/td/a/b/{name}.jsp" if name.startswith("tdab") else (
              f"{OLD}/lemis/pages/td/h/z/{name}.jsp" if name == "tdhz_cont" else (
              f"{OLD}/lemis/pages/td/c/k/{name}.jsp" if name == "tdck_cont" else (
              f"{OLD}/lemis/pages/td/c/bf/{name}.jsp" if name == "tdcbf_cont" else
              f"{OLD}/lemis/pages/az/b/a/{name}.jsp")))
        sub = []
        sub_errs0 = len(errs)
        try:
            pg.goto(url, wait_until="load", timeout=45000)
            pg.wait_for_timeout(5000)
            r_raw = pg.evaluate(probe)
            try:
                r = json.loads(r_raw) if isinstance(r_raw, str) and r_raw not in ("no-fetch",) else {"RAW": str(r_raw)}
            except Exception:
                r = {"RAW": str(r_raw)[:200]}
            # dialog 页需要 dialogData(直开 JSP 无 object→atb900 undefined)——只验 widget 注册面
            e_page = errs[sub_errs0:]
        except Exception as ex:
            r, e_page = {"GOTO-THROW": str(ex)[:120]}, []
        bad = (not isinstance(r, dict)) or ("THROW" in r) or ("GOTO-THROW" in r) or \
              any(v in ("MISS", "no-widget-id") for v in r.values())
        rec = {"page": name, "url": url, "widgets": r, "pageerrors": e_page[:4],
               "verdict": "BREAK" if bad else "OK", "note": note}
        out["pages"].append(rec)
        print(("BREAK " if bad else "OK    ") + name + " :: " + json.dumps(r, ensure_ascii=False)[:220])
        if bad:
            out["verdict"] = "BREAK"
    ctx.close(); b.close()

os.makedirs(W, exist_ok=True)
json.dump(out, open(f"{W}/health_probe.json", "w"), ensure_ascii=False, indent=1)
print("VERDICT:", out["verdict"], "-> work/ddcp267/health_probe.json")
sys.exit(0 if out["verdict"] == "PASS" else 2)
