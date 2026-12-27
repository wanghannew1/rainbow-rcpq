#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe542_legacy_r3.py — 单542 运行态收尾轮(r2 后)·纯客户端行为链(服务端 interaction -30010 缺口已定谳申报)。

r2 定谳: ria_pojo.do 全 REQ 交互 -30010「未配置该页面 Spring Bean」=8091 本地部署结构性缺口(541 E4 同款)。
r3 改道: grid store 直接灌行(纯客户端)→门链/URL 构造/弹窗抓包 verbatim 可拍:
  场IX tdix(#38): required 域回读(修正遍历)→validate 门/行选门链→主查询 con 串 verbatim(createCondition like 形)→
        store 灌行+SelectionManager 编程选中→jsid_gzmx 弹窗→tdix_dialog page_init→REQ-9e803f44 POST 抓包
        (con 残缺引号 quirk+setOrder atc900 desc 客户端构造 verbatim·服务端处理申报缺口)
  场BO tdbo(C16/C17/C18): SelectionManager 探测→v_tc90_zzStore 灌行三样(刘辉 aac009=10/张伟 aac009=20,atc90l=0/
        王中磊 zzid=99503 atc909=01)→C17 两级反弹+C18 零门 URL+C16 选中 URL「&zzid= 99503」空格 quirk
  场EXP exportNode 下拉菜单 DOM(#36/#37 导出通道形)
零写面·浏览器族禁 ulimit·evaluate 常量内嵌(470课)。
用法: python3 -u scripts/ddcp542/probe542_legacy_r3.py run3
"""
import json, os, sys, time
from datetime import datetime
from urllib.parse import unquote
from playwright.sync_api import sync_playwright
import requests

BASE = os.environ.get("BASE8091", "http://localhost:8091/rcpq")
RUN = sys.argv[1] if len(sys.argv) > 1 else "run3"
WORK = "/home/ubuntu/github/rainbow-rcpq/work/ddcp542"
LOG = f"{WORK}/probe542_legacy_{RUN}.log"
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

JS_PATCH = """() => { window.__open=[]; window.open=function(u){window.__open.push(String(u)); return null;};
  window.__msgs=[]; window.showMsg=function(m){window.__msgs.push(typeof m==='string'?m:String(m&&m.message||JSON.stringify(m)));};
  return 'patched'; }"""

def js_click(wid):
    return f"""() => {{ try {{ var w=unieap.byId({json.dumps(wid)})||window[{json.dumps(wid)}]; if(!w){{return 'NO WIDGET:{wid}';}} w.onClick(); return 'clicked'; }} catch(e) {{ return 'JSERR:'+e; }} }}"""

def safe_eval(fr, js):
    try:
        return fr.evaluate(js)
    except Exception as e:
        return f"EVALERR:{str(e)[:200]}"

def grab_open(fr, tag):
    urls = json.loads(fr.evaluate("() => JSON.stringify(window.__open)"))
    if urls:
        with open(f"{WORK}/{tag}.url.txt", "w", encoding="utf-8") as f:
            for u in urls:
                f.write("RAW: " + u + "\n\nDECODED: " + unquote(u) + "\n")
    return urls

def find_frame(pg, probe_wid):
    for fr in pg.frames:
        try:
            if fr.evaluate(f"""() => typeof getDS==='function' && typeof unieap!=='undefined' && !!(unieap.byId({json.dumps(probe_wid)})||window[{json.dumps(probe_wid)}])"""):
                return fr
        except Exception:
            continue
    return None

# tdbo 灌行(纯客户端): 清 store 行集→加目标行→回读
def bo_inject(zzid, atc900, aac003, aac002, aac009, atc90l, atc909="01"):
    vals = json.dumps({"zzid": zzid, "atc900": atc900, "aac003": aac003, "aac002": aac002,
                       "aac009": aac009, "atc90l": atc90l, "atc909": atc909})
    return f"""() => {{ try {{ var st=getDS('v_tc90_zzStore'); var rs=st.getRowSet();
      try {{ rs.clear(); }} catch(e) {{}}
      var r=rs.addRow({vals});
      var chk=rs.getRow(0);
      return JSON.stringify({{ cnt: rs.getRowCount(), zzid: chk? chk.getItemValue('zzid'):null, aac009: chk? chk.getItemValue('aac009'):null }}); }} catch(e) {{ return 'ERR:'+e; }} }}"""

def sm_select(fr, wid):
    return safe_eval(fr, f"""() => {{ var g=unieap.byId({json.dumps(wid)})||window[{json.dumps(wid)}]; if(!g) return 'NO GRID';
      var sm=g.getManager('SelectionManager');
      var names=[]; for (var k in sm) {{ if(typeof sm[k]==='function') names.push(k); }}
      var r='?';
      try {{ sm.rowSelect(0); r='rowSelect ok'; }} catch(e) {{
        try {{ sm.setSelect(0,true); r='setSelect ok'; }} catch(e2) {{ r='ERR:'+e2; }} }}
      var n=-9; try {{ n=sm.getSelectedRowIndexs().length; }} catch(e) {{}}
      return r + ' sel=' + n + ' fns=' + names.slice(0,20).join(','); }}""")

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(accept_downloads=True)
    pg = ctx.new_page()
    posts = []
    def on_request(req):
        try:
            if req.method == "POST":
                pd = ""
                try: pd = req.post_data or ""
                except Exception: pass
                posts.append({"url": req.url, "post": pd[:4000], "t": datetime.now().strftime("%H:%M:%S")})
        except Exception:
            pass
    pg.on("request", on_request)

    # 登录
    pg.goto(f"{BASE}/", wait_until="networkidle", timeout=30000)
    if pg.locator("#j_username").count():
        pg.locator("#j_username").fill(os.environ.get("OLD_USER", "zhanghsh"))
        pg.locator("#j_password").fill(os.environ.get("OLD_PASS", "888888"))
        pg.locator("#j_password").press("Enter")
        pg.wait_for_load_state("networkidle", timeout=30000)
    ok("L", "login", pg.locator("#j_username:visible").count() == 0)

    # ══ 场IX tdix(#38) ══
    pg.goto(f"{BASE}/pages/td/i/x/tdix_cont.jsp", wait_until="networkidle", timeout=60000)
    time.sleep(2)
    fr3 = find_frame(pg, "grid_1")
    ok("IX1", "frame", fr3 is not None)
    fr3.evaluate(JS_PATCH)
    # IX2a required 域回读(修正: domNode 内控件遍历·required 属性)
    req = safe_eval(fr3, """() => { var out=[]; try {
        var doc=unieap.byId('grid_1').ownerDocument || document;
        var ws=dijit.registryByClass? null : null;
        document.querySelectorAll('[widgetid],[jsid]').forEach(function(n){
          try { var w=dijit.byNode(n) || unieap.byId(n.getAttribute('widgetid')||n.getAttribute('jsid'));
            if(w && w.required) out.push((w.id||'?')+'=' + String(w.getValue())); } catch(e){} }); } catch(e){ out.push('ERR:'+e); }
      return JSON.stringify(out); }""")
    info("IX2a", "tdix required 域回读", req)
    # 设 begin/end+atb931 任意值 → validate 应过 → 空网格行选门
    fr3.evaluate("""() => { unieap.byId('jsid_begin').setValue('202501'); unieap.byId('jsid_end').setValue('202512');
      if(unieap.byId('jsid_atb931')) { try { unieap.byId('jsid_atb931').setValue('37339'); unieap.byId('jsid_atb931').setText? unieap.byId('jsid_atb931').setText('x'):0; } catch(e){} }
      return 'set'; }""")
    fr3.evaluate("() => window.__msgs=[]")
    fr3.evaluate(js_click("jsid_gzmx"))
    msgs = json.loads(fr3.evaluate("() => JSON.stringify(window.__msgs)"))
    ok("IX2", "#38 行选门「请选择一条人员信息！」", any("请选择一条人员信息" in m for m in msgs), msgs)
    # IX3 主查询 con 串 verbatim(控件设值 aac002)
    n_p0 = len(posts)
    fr3.evaluate("""() => { unieap.byId('jsid_aac002').setValue('232700199204122127'); return 'set'; }""")
    fr3.evaluate(js_click("jsid_query"))
    time.sleep(4)
    hits = [h for h in posts[n_p0:] if "ea143cb5" in h["post"]]
    with open(f"{WORK}/req_ix_ea143cb5_{RUN}.log", "w", encoding="utf-8") as f:
        for h in hits:
            f.write(f"[{h['t']}] URL: {unquote(h['url'])}\nPOST: {h['post']}\n----\n")
    cond_txt = ""
    if hits:
        import re as _re
        mm = _re.search(r'condition:"((?:[^"\\\\]|\\\\.)*)"', unquote(hits[-1]["post"]))
        cond_txt = mm.group(1) if mm else "(condition 未命中)"
    ok("IX3", "#38 主查询 con 串 verbatim 抓包", len(hits) > 0, f"condition={cond_txt}")
    # IX4 store 灌行+编程选中 → 弹窗
    inj = safe_eval(fr3, """() => { try { var st=getDS('tc93_pjgzStore_1'); var rs=st.getRowSet();
      try { rs.clear(); } catch(e) {}
      rs.addRow({aac002:'232700199204122127', aac003:'刘洋', atb930:37339, atb931:'吉林大学第二医院B', dbegin:202501, dend:202512, pjgz:5000, gzze:5000, gzys:5000});
      return 'rows=' + rs.getRowCount(); } catch(e) { return 'ERR:'+e; } }""")
    info("IX4a", "tc93_pjgzStore_1 灌行", inj)
    sel = sm_select(fr3, "grid_1")
    info("IX4b", "SelectionManager 选中", sel)
    fr3.evaluate("() => window.__msgs=[]")
    fr3.evaluate(js_click("jsid_gzmx"))
    msgs = json.loads(fr3.evaluate("() => JSON.stringify(window.__msgs)"))
    info("IX4c", "灌行选中后 gzmx msgs", msgs)
    dlg = None
    for _ in range(16):
        time.sleep(0.5)
        for f_ in pg.frames:
            try:
                if f_.url.find("tdix_dialog.jsp") >= 0:
                    dlg = f_; break
            except Exception:
                pass
        if dlg: break
    ok("IX4", "#38 弹窗 frame", dlg is not None, dlg.url[-50:] if dlg else f"未弹出 msgs={msgs}")
    if dlg:
        time.sleep(3)
        ix_hits = [h for h in posts if "9e803f44" in h["post"]]
        with open(f"{WORK}/req_ix_9e803f44_{RUN}.log", "w", encoding="utf-8") as f:
            for h in ix_hits:
                f.write(f"[{h['t']}] URL: {unquote(h['url'])}\nPOST: {h['post']}\n----\n")
        cond2 = ""
        if ix_hits:
            import re as _re
            mm = _re.search(r'condition:"((?:[^"\\\\]|\\\\.)*)"', unquote(ix_hits[-1]["post"]))
            cond2 = mm.group(1) if mm else "(未命中)"
            mo = _re.search(r'order:"([^"]*)"', unquote(ix_hits[-1]["post"]))
            cond2 += f"  order={mo.group(1) if mo else '(order 缺席)'}"
        ok("IX5", "REQ-9e803f44 弹窗抓包(con+order verbatim)", len(ix_hits) > 0, f"condition={cond2[:300]}")

    # ══ 场BO tdbo(C16/C17/C18) ══
    pg.goto(f"{BASE}/pages/td/b/o/tdbo_cont.jsp", wait_until="networkidle", timeout=60000)
    time.sleep(2)
    fr4 = find_frame(pg, "jsid_grid")
    ok("BO1", "frame", fr4 is not None)
    fr4.evaluate(JS_PATCH)
    # BO-a SelectionManager 探测+灌行选中链(王中磊 zzid=99503 atc909=01)
    inj = safe_eval(fr4, bo_inject(99503, 15643, "王中磊", "220183198504220239", "11", None, "01"))
    info("BO-a", "v_tc90_zzStore 灌行(王中磊)", inj)
    sel = sm_select(fr4, "jsid_grid")
    info("BO-b", "SelectionManager 选中", sel)
    fr4.evaluate("() => window.__open=[]")
    r = safe_eval(fr4, js_click("jsid_print"))
    urls = grab_open(fr4, "rep_bo_89d166e1")
    ok("BO-c", "C16 URL 89d166e1+「&zzid= 99503」空格 quirk", len(urls) == 1 and "89d166e1" in urls[0] and "&zzid= 99503" in unquote(urls[0]), f"click={r} url={unquote(urls[0])[:180] if urls else 'EMPTY'}")
    if urls:
        # M22 产物直拍(URL 带空格须编码)
        u = urls[0]
        full = u if u.startswith("http") else BASE.rsplit("/", 1)[0] + u
        pg2 = ctx.new_page()
        try:
            pg2.goto(full, wait_until="domcontentloaded", timeout=60000)
            prev = -1
            for _ in range(30):
                time.sleep(0.5)
                cur = len(pg2.content())
                if cur == prev and cur > 2000: break
                prev = cur
            html = pg2.content()
            with open(f"{WORK}/m22_bo_89d166e1.html", "w", encoding="utf-8") as f: f.write(html)
            ok("BO-d", "C16 M22 产物直拍", len(html) > 3000 and ("解除" in html or "劳动合同" in html), f"bytes={len(html.encode('utf-8'))}")
        except Exception as e:
            ok("BO-d", "C16 M22 产物直拍", False, f"ERR:{str(e)[:120]}")
        finally:
            pg2.close()
    # BO-e 刘辉(aac009=10) 一级反弹(恒首行·不选中)
    pg.goto(f"{BASE}/pages/td/b/o/tdbo_cont.jsp", wait_until="networkidle", timeout=60000)
    time.sleep(2)
    fr4 = find_frame(pg, "jsid_grid")
    fr4.evaluate(JS_PATCH)
    inj = safe_eval(fr4, bo_inject(68427, 68427, "刘辉", "220102196910203111", "10", "0", "01"))
    fr4.evaluate("() => window.__msgs=[]")
    r = safe_eval(fr4, js_click("btn_print"))
    msgs = json.loads(fr4.evaluate("() => JSON.stringify(window.__msgs)"))
    ok("BO-e", "C17 一级门「非农村户籍无法打印!」(aac009=10)", any("非农村户籍无法打印!" in m for m in msgs), f"inj={inj} click={r} msgs={msgs}")
    # BO-f 张伟(aac009=20 atc90l=0) 二级反弹
    inj = safe_eval(fr4, bo_inject(40775, 40775, "张伟", "220106198908102017", "20", "0", "01"))
    fr4.evaluate("() => window.__msgs=[]")
    r = safe_eval(fr4, js_click("btn_print"))
    msgs = json.loads(fr4.evaluate("() => JSON.stringify(window.__msgs)"))
    ok("BO-f", "C17 二级门「不享受失业金无法打印!」(aac009=20 atc90l=0)", any("不享受失业金无法打印!" in m for m in msgs), f"inj={inj} click={r} msgs={msgs}")
    # BO-g doPrintSY 零门恒首行 → URL 9e445be4
    fr4.evaluate("() => window.__open=[]")
    r = safe_eval(fr4, js_click("btn_print2"))
    urls = grab_open(fr4, "rep_bo_9e445be4")
    ok("BO-g", "C18 URL 9e445be4+&atc900=40775", len(urls) == 1 and "9e445be4" in urls[0] and "&atc900=40775" in unquote(urls[0]), f"click={r} url={unquote(urls[0])[:180] if urls else 'EMPTY'}")

    # ══ 场EXP exportNode 下拉菜单 DOM(#36/#37 导出通道形) ══
    pg.goto(f"{BASE}/pages/td/c/e/tdce_cont.jsp", wait_until="networkidle", timeout=60000)
    time.sleep(2)
    fr5 = find_frame(pg, "grid_1")
    if fr5:
        menu = safe_eval(fr5, """() => { var g=unieap.byId('grid_1'); if(!g) return 'NO GRID';
          var n=g.domNode.querySelector('[dojoattachpoint=exportNode]');
          if(!n) return 'NO NODE';
          var items=[]; n.querySelectorAll('[title],.u-form-dropBtn-item,[class*=item]').forEach(function(x){
            var t=(x.getAttribute('title')||x.innerText||'').trim(); if(t) items.push(t); });
          return JSON.stringify(items.slice(0,8)); }""")
        info("EXP1", "#36 tdce exportNode 菜单项", menu)

    with open(f"{WORK}/req_all_{RUN}.log", "w", encoding="utf-8") as f:
        for h in posts:
            f.write(f"[{h['t']}] URL: {unquote(h['url'])}\nPOST: {h['post']}\n----\n")
    info("Z", "抓包全录", f"{len(posts)} 条 → req_all_{RUN}.log")
    w("")
    w(f"==== DONE PASS={NP} FAIL={NF} RUN_TS={datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ====")
    out.close()
    br.close()
