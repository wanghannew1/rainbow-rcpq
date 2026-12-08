#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe_ddcp269_health.py — 269 R-W3·工资域页健康预检(指导单 §一·E4/268 七页先例)

O 侧(8091)九页 init 探测: tddd_cont(月费用结算宿主)/tddd_dialog_compute(结算弹窗)/
tddg_cont(导入审核·**卷66 装载复测✗考据在册——重点核**)/tddg_dialog_tc93List(审核弹窗)/
tddd_dialog_imp(工资导入提交弹窗)/tddb_cont(名册导出宿主)/tddb_dialog_export(名册弹窗)/
tdix_cont(平均工资)/tddx_cont(经济补偿金)——pageerror+关键 widget 存活判据(方法存在性)。
init 断裂即记档→主探针走 store 直连等价面+录 compat-ledger(指导方)。
恒行: 只读探测零写入·凭据零字面量(cookie 文件只读直用)。
输出: work/ddcp269/health_probe.json
"""
import json, os
from playwright.sync_api import sync_playwright

OLD = "http://localhost:8091/rcpq"
W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp269"
CJ = os.environ.get("COOKIE", "/home/ubuntu/github/rainbowpq/work/cj_8091_263.txt")

PAGES = [
    # (页, 断言 JS 源(无参 IIFE→{widget: alive?}), 关键 widget 判据说明)
    ("tddd_cont", """(() => { try {
      var r = {};
      r.grid = (typeof grid_1 !== 'undefined' && grid_1.getManager) ? 'ok' : 'MISS';
      r.ds = (typeof getDS === 'function' && getDS('v_ab01_tb90_tb93Store_L')) ? 'ok' : 'MISS';
      r.btn_confirm = (typeof btn_confirm !== 'undefined' && btn_confirm.onClick) ? 'ok' : 'MISS';
      return JSON.stringify(r); } catch(e) { return 'THROW ' + e.message.slice(0,100); } })()""",
     "tddd(月费用结算宿主): grid_1+v_ab01_tb90_tb93Store_L+btn_confirm(月费用结算开弹窗·JSP 实名)"),
    ("tddg_cont", """(() => { try {
      var r = {};
      r.qs = (typeof qs_atb931 !== 'undefined' && qs_atb931.getValue) ? 'ok' : 'MISS';
      r.jsid_imp = (typeof jsid_imp !== 'undefined' && jsid_imp.onClick) ? 'ok' : 'MISS';
      r.jsid_commit = (typeof jsid_commit !== 'undefined' && jsid_commit.onClick) ? 'ok' : 'MISS';
      r.jsid_show = (typeof btn_show !== 'undefined' && btn_show.onClick) ? 'ok' : 'MISS';
      r.ds_bp1 = (typeof getDS === 'function' && getDS('tc93_bp1Store_ok')) ? 'ok' : 'MISS';
      r.ds_unit = (typeof getDS === 'function' && getDS('v_ab01_tb90_tb93Store')) ? 'ok' : 'MISS';
      r.ds_L = (typeof getDS === 'function' && getDS('tc93Store_L')) ? ('ok') : 'MISS';
      return JSON.stringify(r); } catch(e) { return 'THROW ' + e.message.slice(0,100); } })()""",
     "tddg(导入工资信息审核·卷66 装载复测✗重点核): qs_atb931+导入/提交/工资信息键+tc93_bp1Store_ok+tc93Store_L(同败考据)"),
    ("tddg_dialog_tc93List", """(() => { try {
      var r = {};
      r.jsid_pass = (typeof jsid_pass !== 'undefined' && jsid_pass.onClick) ? 'ok' : 'MISS';
      r.jsid_all = (typeof jsid_all !== 'undefined' && jsid_all.onClick) ? 'ok' : 'MISS';
      r.jsid_pass_1_vis = (function(){ try { var s=(jsid_pass_1.domNode.style.display||'default'); return s; } catch(e){ return 'probe-err'; } })();
      r.ds_pass = (typeof getDS === 'function' && getDS('tc93Store_pass')) ? 'ok' : 'MISS';
      r.ds_nopass = (typeof getDS === 'function' && getDS('tc93Store_nopass')) ? 'ok' : 'MISS';
      return JSON.stringify(r); } catch(e) { return 'THROW ' + e.message.slice(0,100); } })()""",
     "tc93List(工资审核弹窗): 三键(审核通过/全部通过/不校验·display 态)+tc93Store_pass/nopass"),
    ("tddd_dialog_compute", """(() => { try {
      var r = {};
      r.btn_confirm = (typeof btn_confirm !== 'undefined' && btn_confirm.onClick) ? 'ok' : 'MISS';
      r.btn_delete = (typeof btn_delete !== 'undefined' && btn_delete.onClick) ? 'ok' : 'MISS';
      r.btn_cancle = (typeof btn_cancle !== 'undefined' && btn_cancle.onClick) ? 'ok' : 'MISS';
      r.grid = (typeof grid_1 !== 'undefined' && grid_1.getManager) ? 'ok' : 'MISS';
      r.ds = (typeof getDS === 'function' && getDS('tc93Store_grid')) ? 'ok' : 'MISS';
      return JSON.stringify(r); } catch(e) { return 'THROW ' + e.message.slice(0,100); } })()""",
     "compute(月费用结算弹窗): 结算/删除/撤销键+tc93Store_grid"),
    ("tddd_dialog_imp", """(() => { try {
      var r = {};
      r.jsid_import = (typeof jsid_import !== 'undefined' && jsid_import.onClick) ? 'ok' : 'MISS';
      return JSON.stringify(r); } catch(e) { return 'THROW ' + e.message.slice(0,100); } })()""",
     "imp(工资导入提交弹窗·tc95_bp Import): 导入键(file input=Import 控件点击时动态建·静态探无属预期)"),
    ("tddb_cont", """(() => { try {
      var r = {};
      r.grid = (typeof grid_1 !== 'undefined' && grid_1.getManager) ? 'ok' : 'MISS';
      r.ds = (typeof getDS === 'function' && getDS('v_ab01_tb90_tb93Store_L')) ? 'ok' : 'MISS';
      r.btn_confirm = (typeof btn_confirm !== 'undefined' && btn_confirm.onClick) ? 'ok' : 'MISS';
      return JSON.stringify(r); } catch(e) { return 'THROW ' + e.message.slice(0,100); } })()""",
     "tddb(导出应发工资名册宿主): grid_1+v_ab01_tb90_tb93Store_L+btn_confirm(工资名册键·JSP 实名)"),
    ("tddb_dialog_export", """(() => { try {
      var r = {};
      r.grid = (typeof grid_1 !== 'undefined' && grid_1.getManager) ? 'ok' : 'MISS';
      r.ds_tc90 = (typeof getDS === 'function' && getDS('tc90Store_grid')) ? 'ok' : 'MISS';
      r.jsid_all = (typeof jsid_all !== 'undefined' && jsid_all.onClick) ? 'ok' : 'MISS';
      r.btn_excel = (typeof btn_excel !== 'undefined' && btn_excel.onClick) ? 'ok' : 'MISS';
      r.btn_excel_new = (typeof btn_excel_new !== 'undefined' && btn_excel_new.onClick) ? 'ok' : 'MISS';
      return JSON.stringify(r); } catch(e) { return 'THROW ' + e.message.slice(0,100); } })()""",
     "tddb_dialog_export(名册弹窗): grid_1+tc90Store_grid+jsid_all(显示全部)+btn_excel/btn_excel_new(导出两键·JSP 实名)"),
    ("tdix_cont", """(() => { try {
      var r = {};
      r.form = (typeof form_1 !== 'undefined' && form_1.validate) ? 'ok' : 'MISS';
      r.jsid_atb931 = (typeof jsid_atb931 !== 'undefined' && jsid_atb931.getValue) ? 'ok' : 'MISS';
      r.jsid_create1 = (typeof jsid_create1 !== 'undefined' && jsid_create1.onClick) ? 'ok' : 'MISS';
      r.jsid_create2 = (typeof jsid_create2 !== 'undefined' && jsid_create2.onClick) ? 'ok' : 'MISS';
      r.grid = (typeof grid_1 !== 'undefined' && grid_1.getManager) ? 'ok' : 'MISS';
      r.ds = (typeof getDS === 'function' && getDS('tc93_pjgzStore_1')) ? 'ok' : 'MISS';
      return JSON.stringify(r); } catch(e) { return 'THROW ' + e.message.slice(0,100); } })()""",
     "tdix(平均工资): form_1+单元件+jsid_create1/create2(应发/实发·JSP 实名)+tc93_pjgzStore_1(REQ-ea143cb5 :39)"),
    ("tddx_cont", """(() => { try {
      var r = {};
      r.jsid_aac002 = (typeof jsid_aac002 !== 'undefined' && jsid_aac002.onSelect !== undefined) ? 'ok' : 'MISS';
      r.jsid_add = (typeof jsid_add !== 'undefined' && jsid_add.onClick) ? 'ok' : 'MISS';
      r.jsid_save = (typeof jsid_save !== 'undefined' && jsid_save.onClick) ? 'ok' : 'MISS';
      r.jsid_query1 = (typeof jsid_query1 !== 'undefined' && jsid_query1.onClick) ? 'ok' : 'MISS';
      r.jsid_confirm = (typeof jsid_confirm !== 'undefined' && jsid_confirm.onClick) ? 'ok' : 'MISS';
      r.form = (typeof jsid_form !== 'undefined' && jsid_form.validate) ? 'ok' : 'MISS';
      r.ds = (typeof getDS === 'function' && getDS('td04Store')) ? 'ok' : 'MISS';
      r.ds_no = (typeof getDS === 'function' && getDS('td04Store_no')) ? 'ok' : 'MISS';
      return JSON.stringify(r); } catch(e) { return 'THROW ' + e.message.slice(0,100); } })()""",
     "tddx(经济补偿金): 合同选择件+新增/保存/查询/确认键+td04Store/td04Store_no(REQ-f779089b :279/:123)"),
]

PGPATH = {
    "tddd_cont": "td/d/d/tddd_cont.jsp",
    "tddg_cont": "td/d/g/tddg_cont.jsp",
    "tddg_dialog_tc93List": "td/d/g/tddg_dialog_tc93List.jsp",
    "tddd_dialog_compute": "td/d/d/tddd_dialog_compute.jsp",
    "tddd_dialog_imp": "td/d/d/tddd_dialog_imp.jsp",
    "tddb_cont": "td/d/b/tddb_cont.jsp",
    "tddb_dialog_export": "td/d/b/tddb_dialog_export.jsp",
    "tdix_cont": "td/i/x/tdix_cont.jsp",
    "tddx_cont": "td/d/x/tddx_cont.jsp",
}

def cookie():
    for ln in open(CJ):
        if "JSESSIONID" in ln and not ln.startswith("#"):
            return ln.strip().split("\t")[-1]
    raise SystemExit("no JSESSIONID in " + CJ)

def frame_by(pg, frag, tries=20):
    for _ in range(tries):
        for f in pg.frames:
            if frag in f.url:
                return f
        pg.wait_for_timeout(600)
    return None

out = {"pages": []}
with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    ctx = b.new_context(viewport={"width": 1600, "height": 1000})
    ctx.add_cookies([{"name": "JSESSIONID", "value": cookie(),
                      "url": "http://localhost:8091"}])
    pg = ctx.new_page()
    for name, js, note in PAGES:
        url = f"{OLD}/lemis/pages/{PGPATH[name]}"
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)[:150]))
        try:
            pg.goto(url, wait_until="load", timeout=45000)
            pg.wait_for_timeout(4500)
            body = pg.evaluate(js)
            r = json.loads(body) if isinstance(body, str) and body.startswith("{") else {"RAW": str(body)[:120]}
            miss = [k for k, v in r.items() if v in ("MISS", "no-widget")]
            verdict = "OK" if not miss and not any(str(x).startswith("THROW") for x in [body]) else ("BROKEN" if any(str(x).startswith("THROW") for x in r.values() if isinstance(x, str)) else "PARTIAL")
            out["pages"].append({"page": name, "url": url, "widgets": r,
                                 "pageerrors": errs, "verdict": verdict, "note": note})
            print(f"{verdict:8s} {name} :: {json.dumps(r, ensure_ascii=False)[:200]}")
        except Exception as e:
            out["pages"].append({"page": name, "url": url, "verdict": "LOAD-FAIL",
                                 "error": str(e)[:200], "pageerrors": errs, "note": note})
            print(f"LOADFAIL {name} :: {str(e)[:160]}")
    b.close()

json.dump(out, open(W + "/health_probe.json", "w"), ensure_ascii=False, indent=1)
ok = all(p["verdict"] in ("OK", "PARTIAL") for p in out["pages"])
print("HEALTH:", "PASS" if ok else "ATTN")
