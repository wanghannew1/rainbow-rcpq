#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe540_diag.py — 单540 红腿诊断: 表单条件/校验/查询链路三查(只读)。
D1 form_1.validate() 结果+行值回读; D2 createCondition 字符串; D3 btn_query 后行数+__msgs;
D4 直设条件 store.query 对照(绕过 form); D5 ctx.request 认证 GET 对照。
用法: python3 -u scripts/ddcp540/probe540_diag.py
"""
import json, os, sys, time
from urllib.parse import quote
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8091/rcpq"
WORK = "/home/ubuntu/github/rainbow-rcpq/work/ddcp540"
HU = "吉林省彩虹人才开发咨询服务有限公司"

JS_PATCH = """() => { window.__msgs=[]; window.showMsg=function(m){window.__msgs.push(typeof m==='string'?m:String(m&&m.message||JSON.stringify(m)));}; return 'patched'; }"""

def js_set(ym, reg, bz, name):
    return f"""() => {{ var r=getRow('tc9uStore_query',0);
  r.setItemValue('aae002',{json.dumps(ym)}); r.setItemValue('aaa100',{json.dumps(reg)}); r.setItemValue('aaa030',{json.dumps(bz)});
  unieap.byId('id_aae002').setValue({json.dumps(ym)});
  unieap.byId('jsid_aaa100').setValue({json.dumps(reg)});
  var b=unieap.byId('jsid_aaa030_bz'); b.setValue({json.dumps(bz)}); doSelectAa03Bz({{aaa030:{json.dumps(bz)}, aaa031:{json.dumps(name)}}});
  return 'set'; }}"""

JS_STATE = """() => { var v={};
  try { v.validate=form_1.validate(); } catch(e){ v.validate='ERR:'+e; }
  try { var r=getRow('tc9uStore_query',0); v.row={aae002:r.getItemValue('aae002'), aaa100:r.getItemValue('aaa100'), aaa030:r.getItemValue('aaa030')}; } catch(e){ v.row='ERR:'+e; }
  try { v.wid={ym:unieap.byId('id_aae002').getValue(), reg:unieap.byId('jsid_aaa100').getValue(), bzval:unieap.byId('jsid_aaa030_bz').getValue(), bztext:(unieap.byId('jsid_aaa030_bz').getText&&unieap.byId('jsid_aaa030_bz').getText())||null}; } catch(e){ v.wid='ERR:'+e; }
  return JSON.stringify(v); }"""

JS_COND = """() => { var out={};
  try { out.g1=getDS('tc9uStore_grid').createCondition('form_1','atc9u8=\\'1\\''); } catch(e){ out.g1='ERR:'+e; }
  try { out.g3=getDS('tc9u_bp01Store').createCondition('form_1'); } catch(e){ out.g3='ERR:'+e; }
  try { out.g1s=String(out.g1); } catch(e){ out.g1s='ERR'; }
  try { out.g3s=String(out.g3); } catch(e){ out.g3s='ERR'; }
  return JSON.stringify({g1:out.g1s, g3:out.g3s}); }"""

JS_QUERY_DIRECT = """() => { try { getDS('tc9u_bp01Store').setCondition("aae002=202609 and aaa030=1 and substr(aaa100,3,2)='99'");
  getDS('tc9u_bp01Store').useTableAlias(false);
  getDS('tc9u_bp01Store').setInteraction('REQ-tdcae_cont-tc9uStore-Q');
  getDS('tc9u_bp01Store').query(function(){}); return 'fired'; } catch(e){ return 'ERR:'+e; } }"""

JS_CNT = """(st) => { try { var rs=getRS(st); return JSON.stringify({rows:rs?rs.getRowCount():null}); } catch(e){ return 'ERR:'+e; } }"""
JS_MSG = """() => JSON.stringify(window.__msgs)"""

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context()
    pg = ctx.new_page()
    pg.goto(f"{BASE}/", wait_until="networkidle", timeout=30000)
    if pg.locator("#j_username").count():
        pg.locator("#j_username").fill("zhanghsh"); pg.locator("#j_password").fill("888888")
        pg.locator("#j_password").press("Enter"); pg.wait_for_load_state("networkidle", timeout=30000)
    print("login url:", pg.url[-50:])
    fr = None
    pg.goto(f"{BASE}/pages/td/c/ae/tdcae_cont.jsp", wait_until="networkidle", timeout=40000)
    for f2 in pg.frames:
        try:
            if f2.evaluate("() => typeof getDS==='function' && !!unieap.byId('form_1')"):
                fr = f2; break
        except Exception:
            continue
    print("frame:", fr.url[-40:] if fr else None)
    fr.evaluate(JS_PATCH)
    print("set:", fr.evaluate(js_set("202609", "229900000000", "1", HU)))
    print("D1 state:", fr.evaluate(JS_STATE))
    print("D2 cond:", fr.evaluate(JS_COND))
    fr.evaluate("() => { var w=unieap.byId('btn_query'); w.onClick(); return 1; }")
    time.sleep(6)
    print("D3 g1 rows:", fr.evaluate("() => JSON.stringify(getRS('tc9uStore_grid').getRowCount())"))
    print("D3 msgs:", fr.evaluate(JS_MSG))
    print("D4 direct fire:", fr.evaluate(JS_QUERY_DIRECT))
    time.sleep(8)
    print("D4 bp01 rows after direct:", fr.evaluate("() => JSON.stringify(getRS('tc9u_bp01Store').getRowCount())"))
    # D5 ctx.request 认证 GET
    uq = quote(BASE + "/FileDownLoadServlet2?hqlTitle=x&hqlExport=select%201%20from%20dual&filetype=xls&filename=test", safe="%:/?=&-_.!~*'()[]+,;@")
    r = ctx.request.get(uq, timeout=30000)
    print("D5 ctx.request:", r.status, "len=", len(r.body()), "cd=", r.headers.get("content-disposition"), "ct=", r.headers.get("content-type"))
    br.close()
