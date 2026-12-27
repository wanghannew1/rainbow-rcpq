#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe540_diag2.py — 捕 ria_pojo.do 查询响应体+请求载荷(诊断 store 查询 206B 错误信封)"""
import json, time
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8091/rcpq"
HU = "吉林省彩虹人才开发咨询服务有限公司"

JS_PATCH = """() => { window.__msgs=[]; window.showMsg=function(m){window.__msgs.push(typeof m==='string'?m:String(m&&m.message||JSON.stringify(m)));}; return 'patched'; }"""

def js_set(ym, reg, bz, name):
    return f"""() => {{ var r=getRow('tc9uStore_query',0);
  r.setItemValue('aae002',{json.dumps(ym)}); r.setItemValue('aaa100',{json.dumps(reg)}); r.setItemValue('aaa030',{json.dumps(bz)});
  unieap.byId('id_aae002').setValue({json.dumps(ym)});
  unieap.byId('jsid_aaa100').setValue({json.dumps(reg)});
  var b=unieap.byId('jsid_aaa030_bz'); b.setValue({json.dumps(bz)}); doSelectAa03Bz({{aaa030:{json.dumps(bz)}, aaa031:{json.dumps(name)}}});
  return 'set'; }}"""

captures = []

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context()
    pg = ctx.new_page()
    def on_resp(r):
        if "ria_pojo.do" in r.url:
            try:
                body = r.text()[:700]
            except Exception as e:
                body = f"<body err {e}>"
            captures.append((r.status, len(body), body))
    pg.on("response", on_resp)
    pg.goto(f"{BASE}/", wait_until="networkidle", timeout=30000)
    if pg.locator("#j_username").count():
        pg.locator("#j_username").fill("zhanghsh"); pg.locator("#j_password").fill("888888")
        pg.locator("#j_password").press("Enter"); pg.wait_for_load_state("networkidle", timeout=30000)
    captures.clear()  # 清登录期捕获
    pg.goto(f"{BASE}/pages/td/c/ae/tdcae_cont.jsp", wait_until="networkidle", timeout=40000)
    fr = None
    for f2 in pg.frames:
        try:
            if f2.evaluate("() => typeof getDS==='function' && !!unieap.byId('form_1')"):
                fr = f2; break
        except Exception:
            continue
    print("== 页面加载期 ria_podo 响应 ==")
    for st, ln, b in captures:
        print(f"[{st} {ln}B] {b[:250]}")
    captures.clear()
    fr.evaluate(JS_PATCH)
    fr.evaluate(js_set("202609", "229900000000", "1", HU))
    print("== btn_query 后 ==")
    fr.evaluate("() => { unieap.byId('btn_query').onClick(); return 1; }")
    time.sleep(8)
    for st, ln, b in captures:
        print(f"[{st} {ln}B] {b[:250]}")
    print("g1 rows:", fr.evaluate("() => JSON.stringify(getRS('tc9uStore_grid').getRowCount())"))
    print("msgs:", fr.evaluate("() => JSON.stringify(window.__msgs)"))
    captures.clear()
    print("== tab3 切换后 ==")
    fr.evaluate("() => { unieap.byId('tab').selectChild(unieap.byId('tab3')); return 1; }")
    time.sleep(8)
    for st, ln, b in captures:
        print(f"[{st} {ln}B] {b[:250]}")
    print("g3 rows:", fr.evaluate("() => JSON.stringify(getRS('tc9u_bp01Store').getRowCount())"))
    br.close()
