#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe540_legacy.py — 单540 T1 六键红腿 8091 运行态考据（只读+下载捕·零写腿）。

六键旧侧行为运行态实测（下载文件名/字节/URL verbatim/网格行数/门文案 逐键录·时间戳现状如实录勿统一）:
  场A(省级 202609 户头1): R1 门(无户头)→R2 门(export4 省级拒)→grid_1/tab3 行数→#8 export3(19行xls)
      →#10 print1(情况说明 HTML 202609)→#13 export6 省级支(URL+0行xls·PG 省级 tc0a 无数据如实)→tab6 行数
  场B(市级 202612 户头1): tab3 行数(37)→#9 export4(37行xls)→#10 print1(202612)→#13 export6 市级支(0行)
  场C(市级 202609 户头1): #12 query_tab4(bp02 ace10a='1' 2545)→#13 export6 市级支(1行xls 数据行实证)
  场D(市级 202201 户头1): #11 knbj 跨年弹窗(tc08 aaa000='3' 预期152行)+queryTc93 未定义 quirk 实录
零写面: 全程只 goto/读 DOM/点读类键+捕获导出下载→work/ddcp540/ 落盘。浏览器族禁 ulimit(448 课)。
用法: python3 -u scripts/ddcp540/probe540_legacy.py run1
输出: work/ddcp540/probe540_legacy_<RUN>.log + exp_*.xls/.html/.txt 产物
"""
import json, os, sys, time
from datetime import datetime
from urllib.parse import quote, unquote
from playwright.sync_api import sync_playwright
import requests

BASE = os.environ.get("BASE8091", "http://localhost:8091/rcpq")
RUN = sys.argv[1] if len(sys.argv) > 1 else "run1"
WORK = "/home/ubuntu/github/rainbow-rcpq/work/ddcp540"
os.makedirs(WORK, exist_ok=True)
LOG = f"{WORK}/probe540_legacy_{RUN}.log"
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

def info(step, name, extra=""):
    w(f"{step} INFO {name}" + (f" | {extra}" if extra else ""))

HU = "吉林省彩虹人才开发咨询服务有限公司"

JS_PATCH = """() => { window.__open=[]; window.open=function(u){window.__open.push(String(u)); return null;};
  window.__msgs=[]; window.showMsg=function(m){window.__msgs.push(typeof m==='string'?m:String(m&&m.message||JSON.stringify(m)));};
  return 'patched'; }"""
# 注意: 8091 老页原型污染 → Playwright evaluate 带参报 refs.set is not a function → 一律常量内嵌(470课变体)
def js_set(ym, reg, bz, name):
    return f"""() => {{ var r=getRow('tc9uStore_query',0);
  r.setItemValue('aae002',{json.dumps(ym)}); r.setItemValue('aaa100',{json.dumps(reg)}); r.setItemValue('aaa030',{json.dumps(bz)});
  unieap.byId('id_aae002').setValue({json.dumps(ym)});
  unieap.byId('jsid_aaa100').setValue({json.dumps(reg)});
  var b=unieap.byId('jsid_aaa030_bz'); b.setValue({json.dumps(bz)}); doSelectAa03Bz({{aaa030:{json.dumps(bz)}, aaa031:{json.dumps(name)}}});
  return JSON.stringify({{ym:unieap.byId('id_aae002').getValue(), reg:unieap.byId('jsid_aaa100').getValue(), bz:window.aaa030_bz}}); }}"""

def js_click(wid):
    return f"""() => {{ var w=unieap.byId({json.dumps(wid)})||window[{json.dumps(wid)}]; if(!w){{return 'NO WIDGET:{wid}';}} w.onClick(); return 'clicked'; }}"""

def js_tab(tid):
    return f"""() => {{ unieap.byId('tab').selectChild(unieap.byId({json.dumps(tid)})); return 'ok'; }}"""

def js_cnt(store):
    return f"""() => {{ try {{ var rs=getRS({json.dumps(store)}); var rc=rs?rs.getRowCount():null; var pc=null;
  try {{ var ds=getDS({json.dumps(store)}); pc=(ds.parameters&&ds.parameters.recordCount)!=null?ds.parameters.recordCount:null; }} catch(e2){{}}
  return JSON.stringify({{rows:rc, recordCount:pc}}); }} catch(e){{ return 'ERR:'+e; }} }}"""

JS_Q93 = """() => typeof queryTc93;"""

sess = requests.Session()

def fetch_dump(tag, url, origin):
    """GET 下载 URL → 落盘字节+头 → 返回 (status, filename, size)"""
    if url.startswith("/"):
        url = origin + url
    uq = quote(url, safe="%:/?=&-_.!~*'()[]+,;@")
    r = sess.get(uq, timeout=60)
    cd = r.headers.get("Content-Disposition", "")
    fn = None
    if "filename=" in cd:
        fn = cd.split("filename=", 1)[1].strip().strip('"').strip(";")
        try:
            from urllib.parse import unquote as _uq
            fn = _uq(fn)
        except Exception:
            pass
    ext = ".html" if "text/html" in r.headers.get("Content-Type", "") else ".xls"
    path = f"{WORK}/{tag}{ext}"
    with open(path, "wb") as f:
        f.write(r.content)
    with open(f"{WORK}/{tag}.url.txt", "w", encoding="utf-8") as f:
        f.write("RAW: " + url + "\n\nDECODED: " + unquote(url) + "\n")
    with open(f"{WORK}/{tag}.headers.txt", "w", encoding="utf-8") as f:
        for k, v in r.headers.items():
            f.write(f"{k}: {v}\n")
    return r.status_code, fn, len(r.content), path, cd

def find_frame(pg):
    for fr in pg.frames:
        try:
            if fr.evaluate("() => typeof getDS==='function' && typeof unieap!=='undefined' && !!unieap.byId('form_1')"):
                return fr
        except Exception:
            continue
    return None

def wait_rows(fr, store, timeout=15, want=0):
    """轮询 store 行数> want(默认0=有行); 返回最终 JSON 串"""
    t0 = time.time()
    last = None
    while time.time() - t0 < timeout:
        try:
            last = fr.evaluate(js_cnt(store))
        except Exception as e:
            last = f"ERR:{e}"
        try:
            d = json.loads(last)
            if (d.get("rows") or 0) > want or (d.get("recordCount") or 0) > want:
                return last
        except Exception:
            pass
        time.sleep(0.6)
    return last

def scenario(pg, name, ym, reg, dumps):
    w(f"── 场{name}: ym={ym} reg={reg} bz=1({HU[:6]}…) ──")
    pg.goto(f"{BASE}/pages/td/c/ae/tdcae_cont.jsp", wait_until="networkidle", timeout=40000)
    fr = find_frame(pg)
    ok(name + "F", "content frame(form_1)", fr is not None, fr.url[-40:] if fr else "未找到")
    if not fr:
        return
    fr.evaluate(JS_PATCH)
    return fr

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(accept_downloads=True)
    pg = ctx.new_page()
    # ── 登录(357形) ──
    pg.goto(f"{BASE}/", wait_until="networkidle", timeout=30000)
    if pg.locator("#j_username").count():
        pg.locator("#j_username").fill(os.environ.get("OLD_USER", "zhanghsh"))
        pg.locator("#j_password").fill(os.environ.get("OLD_PASS", "888888"))
        pg.locator("#j_password").press("Enter")
        pg.wait_for_load_state("networkidle", timeout=30000)
    ok("L", "login", pg.locator("#j_username:visible").count() == 0, f"url={pg.url[-40:]}")
    for c in ctx.cookies(BASE.split("/rcpq")[0] + "/"):
        sess.cookies.set(c["name"], c["value"], domain=c.get("domain", ""), path=c.get("path", "/"))
    origin = BASE.rsplit("/", 1)[0] if BASE.count("/") > 2 else BASE

    # ══ 场A: 省级 202609 ══
    fr = scenario(pg, "A", None, None, None)  # goto+frame+patch
    if fr:
        # R1 门: 未选户头 export3
        fr.evaluate(js_click("jsid_export3"))
        msgs = fr.evaluate("() => JSON.stringify(window.__msgs)")
        ok("A1", "export3 无户头门文案", "请先选择险金户头名称" in msgs, msgs)
        # 设值(省级)
        setr = fr.evaluate(js_set("202609", "229900000000", "1", HU))
        ok("A2", "表单设值回读", json.loads(setr)["bz"] == "1", setr)
        # R2 门: 省级选 export4
        fr.evaluate("() => window.__msgs=[]")
        fr.evaluate(js_click("jsid_export4"))
        msgs = fr.evaluate("() => JSON.stringify(window.__msgs)")
        ok("A3", "export4 省级拒门文案", "请选择参保属地为市级" in msgs, msgs)
        # grid_1 查询
        fr.evaluate(js_click("btn_query"))
        g1 = wait_rows(fr, "tc9uStore_grid", timeout=15)
        info("A4", "tab1 grid_1 tc9uStore_grid 行数", g1)
        # tab3 + #8 export3
        fr.evaluate(js_tab("tab3"))
        g3 = wait_rows(fr, "tc9u_bp01Store", timeout=15)
        info("A5", "tab3 grid_3 tc9u_bp01Store 行数(预期19)", g3)
        fr.evaluate("() => window.__open=[]")
        fr.evaluate(js_click("jsid_export3"))
        urls = fr.evaluate("() => JSON.stringify(window.__open)")
        w(f"A6 open={unquote(urls)[:600]}")
        lst = json.loads(urls)
        if lst:
            st, fn, sz, path, cd = fetch_dump("exp_A_export3", lst[0], origin)
            ok("A6", "#8 export3 下载", st == 200 and sz > 0, f"status={st} filename={fn} size={sz} cd={cd[:80]}")
        # #10 print1 情况说明
        fr.evaluate("() => window.__open=[]")
        fr.evaluate(js_click("jsid_print1"))
        urls = json.loads(fr.evaluate("() => JSON.stringify(window.__open)"))
        w(f"A7 open={unquote(urls[0])[:400] if urls else 'EMPTY'}")
        if urls:
            st, fn, sz, path, cd = fetch_dump("bjsm_A_202609", urls[0], origin)
            raw = open(path, "rb").read()
            body = None
            for enc in ("utf-8", "gbk", "gb18030"):
                try:
                    body = raw.decode(enc)
                    break
                except Exception:
                    continue
            body = body or ""
            ok("A7", "#10 情况说明报告", st == 200 and ("情况说明" in body), f"status={st} size={sz} 含标题={'情况说明' in body}")
        # #13 export6 省级支
        fr.evaluate("() => window.__open=[]")
        fr.evaluate(js_click("jsid_export6"))
        urls = json.loads(fr.evaluate("() => JSON.stringify(window.__open)"))
        w(f"A8 open={unquote(urls[0])[:500] if urls else 'EMPTY'}")
        if urls and "tdcl_gjjsheng_export" in urls[0]:
            st, fn, sz, path, cd = fetch_dump("exp_A_export6_sheng", urls[0], origin)
            ok("A8", "#13 export6 省级支(module=tdcl_gjjsheng_export)", st == 200 and sz > 0, f"status={st} filename={fn} size={sz}(省级tc0a数据域0行·分支+模板实证)")
        else:
            ok("A8", "#13 export6 省级支", False, f"urls={urls[:1]}")
        # tab6 行数
        fr.evaluate(js_tab("tab6"))
        g6 = wait_rows(fr, "tc0aStore", timeout=12)
        info("A9", "tab6 grid_7 tc0aStore 行数(省级预期0)", g6)

    # ══ 场B: 市级 202612 ══
    fr = scenario(pg, "B", None, None, None)
    if fr:
        fr.evaluate(js_set("202612", "220100000000", "1", HU))
        fr.evaluate(js_click("btn_query"))
        wait_rows(fr, "tc9uStore_grid", timeout=15)
        fr.evaluate(js_tab("tab3"))
        g3 = wait_rows(fr, "tc9u_bp01Store", timeout=15)
        info("B1", "tab3 grid_3 行数(预期37)", g3)
        fr.evaluate("() => window.__open=[]")
        fr.evaluate(js_click("jsid_export4"))
        urls = json.loads(fr.evaluate("() => JSON.stringify(window.__open)"))
        w(f"B2 open={unquote(urls[0])[:400] if urls else 'EMPTY'}")
        if urls:
            st, fn, sz, path, cd = fetch_dump("exp_B_export4", urls[0], origin)
            ok("B2", "#9 export4 下载", st == 200 and sz > 0, f"status={st} filename={fn} size={sz}")
        fr.evaluate("() => window.__open=[]")
        fr.evaluate(js_click("jsid_print1"))
        urls = json.loads(fr.evaluate("() => JSON.stringify(window.__open)"))
        if urls:
            st, fn, sz, path, cd = fetch_dump("bjsm_B_202612", urls[0], origin)
            raw = open(path, "rb").read()
            body = ""
            for enc in ("utf-8", "gbk", "gb18030"):
                try:
                    body = raw.decode(enc)
                    break
                except Exception:
                    continue
            ok("B3", "#10 情况说明 202612", st == 200 and ("情况说明" in body), f"status={st} size={sz} 含标题={'情况说明' in body}")
        fr.evaluate("() => window.__open=[]")
        fr.evaluate(js_click("jsid_export6"))
        urls = json.loads(fr.evaluate("() => JSON.stringify(window.__open)"))
        w(f"B4 open={unquote(urls[0])[:500] if urls else 'EMPTY'}")
        if urls and "tdcl_gjjshi_export" in urls[0]:
            st, fn, sz, path, cd = fetch_dump("exp_B_export6_shi", urls[0], origin)
            ok("B4", "#13 export6 市级支(module=tdcl_gjjshi_export)", st == 200 and sz > 0, f"status={st} filename={fn} size={sz}")
        else:
            ok("B4", "#13 export6 市级支", False, f"urls={urls[:1]}")

    # ══ 场C: 市级 202609 (#12 + #13 数据行) ══
    fr = scenario(pg, "C", None, None, None)
    if fr:
        fr.evaluate(js_set("202609", "220100000000", "1", HU))
        fr.evaluate(js_click("btn_query"))
        wait_rows(fr, "tc9uStore_grid", timeout=15)
        fr.evaluate(js_tab("tab4"))
        g4 = wait_rows(fr, "tc9u_bp02Store", timeout=15)
        info("C1", "tab4 grid_4 tc9u_bp02Store 行数(doa 全量·页载≤pageSize)", g4)
        fr.evaluate(js_click("jsid_query_tab4"))
        g4b = wait_rows(fr, "tc9u_bp02Store", timeout=15)
        info("C2", "#12 查看启封名单(ace10a='1' 重查·预期2545)", g4b)
        fr.evaluate("() => window.__open=[]")
        fr.evaluate(js_click("jsid_export6"))
        urls = json.loads(fr.evaluate("() => JSON.stringify(window.__open)"))
        if urls and "tdcl_gjjshi_export" in urls[0]:
            st, fn, sz, path, cd = fetch_dump("exp_C_export6_shi_202609", urls[0], origin)
            ok("C3", "#13 export6 市级 202609(1数据行)", st == 200 and sz > 0, f"status={st} filename={fn} size={sz}")

    # ══ 场D: 市级 202201 (#11 knbj 跨年弹窗) ══
    fr = scenario(pg, "D", None, None, None)
    if fr:
        fr.evaluate(js_set("202201", "220100000000", "1", HU))
        fr.evaluate(js_click("btn_query"))
        wait_rows(fr, "tc9uStore_grid", timeout=15)
        fr.evaluate(js_click("jsid_knbj"))
        # 等弹窗 frame
        dfr = None
        t0 = time.time()
        while time.time() - t0 < 15 and not dfr:
            for f2 in pg.frames:
                try:
                    if "tdcae_dialog_knbj" in f2.url:
                        dfr = f2; break
                except Exception:
                    continue
            time.sleep(0.5)
        ok("D1", "#11 knbj 弹窗 frame(tdcae_dialog_knbj.jsp)", dfr is not None)
        if dfr:
            g8 = wait_rows(dfr, "tc08Store", timeout=15)
            info("D2", "弹窗 grid_1 tc08Store 行数(预期152)", g8)
            row0 = dfr.evaluate("""() => { try { var r=getRow('tc08Store',0); return JSON.stringify({aac003:r.getItemValue('aac003'), ksny:r.getItemValue('ksny'), jsny:r.getItemValue('jsny'), aaa300:r.getItemValue('aaa300'), atb931:r.getItemValue('atb931')}); } catch(e){ return 'ERR:'+e; } }""")
            info("D3", "弹窗行0样本", row0)
        q93 = fr.evaluate(JS_Q93)
        info("D4", "主帧 typeof queryTc93(死 onComplete quirk 实录)", q93)

    br.close()

w(f"══ probe540_legacy {RUN} 完成: PASS={NP} FAIL={NF} ══")
out.close()
print(f"log={LOG}")
