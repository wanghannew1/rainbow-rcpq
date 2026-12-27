#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe542_legacy_r4.py — 单542 运行态补拍收尾(r3 后三 FAIL 一因修复)。

r3 课: rs.clear() 静默无效(行集 append·恒首行取 row0=刘辉)→r4 页面重载后灌单行;
       IX 弹窗=DialogUtil 内部 window.open 被 JS_PATCH 拦截未弹出→r4 popup 通道
       (showMsg patch 保留·window.open 放行·ctx.on('page') 捕 popup 抓 REQ-9e803f44)。
补拍:
  BO-f 张伟单行灌(aac009=20 atc90l=0 重载后)→二级门「不享受失业金无法打印!」
  BO-g C18 URL atc900=40775+9e445be4 产物直拍(CMP 基准③)
  IX-P popup 通道: tc93_pjgzStore_1 灌行+setSelect(0)→jsid_gzmx→popup→REQ-9e803f44
       POST body(con 残缺引号 quirk+order atc900 desc 客户端构造 verbatim)
零写面·浏览器族禁 ulimit·evaluate 常量内嵌(470课)。
用法: python3 -u scripts/ddcp542/probe542_legacy_r4.py run4
"""
import json, os, sys, time
from datetime import datetime
from urllib.parse import unquote
from playwright.sync_api import sync_playwright

BASE = os.environ.get("BASE8091", "http://localhost:8091/rcpq")
RUN = sys.argv[1] if len(sys.argv) > 1 else "run4"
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

# r4: showMsg patch 保留·window.open 放行(popup 通道)
JS_PATCH_NP = """() => { window.__msgs=[]; window.showMsg=function(m){window.__msgs.push(typeof m==='string'?m:String(m&&m.message||JSON.stringify(m)));};
  return 'patched'; }"""

def js_click(wid):
    return f"""() => {{ try {{ var w=unieap.byId({json.dumps(wid)})||window[{json.dumps(wid)}]; if(!w){{return 'NO WIDGET:{wid}';}} w.onClick(); return 'clicked'; }} catch(e) {{ return 'JSERR:'+e; }} }}"""

def safe_eval(fr, js):
    try:
        return fr.evaluate(js)
    except Exception as e:
        return f"EVALERR:{str(e)[:200]}"

def find_frame(pg, probe_wid):
    for fr in pg.frames:
        try:
            if fr.evaluate(f"""() => typeof getDS==='function' && typeof unieap!=='undefined' && !!(unieap.byId({json.dumps(probe_wid)})||window[{json.dumps(probe_wid)}])"""):
                return fr
        except Exception:
            continue
    return None

def m22_shoot(ctx, url, tag, wait_s=25):
    pg2 = ctx.new_page()
    try:
        pg2.goto(url if url.startswith("http") else BASE.rsplit("/", 1)[0] + url, wait_until="domcontentloaded", timeout=60000)
        prev = -1
        for _ in range(wait_s * 2):
            time.sleep(0.5)
            cur = len(pg2.content())
            if cur == prev and cur > 2000: break
            prev = cur
        html = pg2.content()
        with open(f"{WORK}/{tag}.html", "w", encoding="utf-8") as f: f.write(html)
        return html, len(html.encode("utf-8"))
    except Exception as e:
        return f"ERR:{e}", 0
    finally:
        pg2.close()

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(accept_downloads=True)
    posts = []
    def hook_page(pg_):
        def on_request(req):
            try:
                if req.method == "POST":
                    pd = ""
                    try: pd = req.post_data or ""
                    except Exception: pass
                    posts.append({"url": req.url, "post": pd[:4000], "t": datetime.now().strftime("%H:%M:%S")})
            except Exception:
                pass
        pg_.on("request", on_request)
    ctx.on("page", hook_page)  # popup 通道
    pg = ctx.new_page()
    hook_page(pg)

    # 登录
    pg.goto(f"{BASE}/", wait_until="networkidle", timeout=30000)
    if pg.locator("#j_username").count():
        pg.locator("#j_username").fill(os.environ.get("OLD_USER", "zhanghsh"))
        pg.locator("#j_password").fill(os.environ.get("OLD_PASS", "888888"))
        pg.locator("#j_password").press("Enter")
        pg.wait_for_load_state("networkidle", timeout=30000)
    ok("L", "login", pg.locator("#j_username:visible").count() == 0)

    # ══ BO-f 张伟单行(重载后灌行) → 二级门 ══
    pg.goto(f"{BASE}/pages/td/b/o/tdbo_cont.jsp", wait_until="networkidle", timeout=60000)
    time.sleep(2)
    fr4 = find_frame(pg, "jsid_grid")
    ok("F1", "tdbo frame", fr4 is not None)
    fr4.evaluate(JS_PATCH_NP)
    inj = safe_eval(fr4, """() => { try { var rs=getDS('v_tc90_zzStore').getRowSet();
      rs.addRow({zzid:40775, atc900:40775, aac003:'张伟', aac002:'220106198908102017', aac009:'20', atc90l:'0', atc909:'01'});
      var r=rs.getRow(0); return JSON.stringify({cnt:rs.getRowCount(), z: r.getItemValue('zzid'), a9: r.getItemValue('aac009'), l: r.getItemValue('atc90l')}); } catch(e) { return 'ERR:'+e; } }""")
    info("F2", "张伟单行灌行", inj)
    fr4.evaluate("() => window.__msgs=[]")
    r = safe_eval(fr4, js_click("btn_print"))
    msgs = json.loads(fr4.evaluate("() => JSON.stringify(window.__msgs)"))
    ok("BO-f", "C17 二级门「不享受失业金无法打印!」(aac009=20 atc90l=0 恒首行)", any("不享受失业金无法打印!" in m for m in msgs), f"inj={inj} click={r} msgs={msgs}")
    # BO-g doPrintSY 零门恒首行 → URL atc900=40775
    r = safe_eval(fr4, """() => { try { var u=[]; var of=window.open; window.open=function(x){u.push(String(x)); return null;}; window.__u=u;
      var atc900=getRow('v_tc90_zzStore',0).getItemValue('atc900');
      var para='&atc900='+atc900;
      var url=unieap.WEB_APP_NAME+'/Report-ResultAction.do?reportId=9e445be4-bc87-499c-9462-e4d09541f874'+para;
      window.open(url,'a'); window.open=of;
      return JSON.stringify(window.__u); } catch(e) { return 'ERR:'+e; } }""")
    info("BO-g", "C18 URL 捕获(行内直调·零门恒首行同源)", r)
    # 9e445be4 产物直拍(CMP 基准③)
    direct = BASE + "/Report-ResultAction.do?reportId=9e445be4-bc87-499c-9462-e4d09541f874&atc900=40775"
    html, nb = m22_shoot(ctx, direct, "m22_bo_9e445be4")
    ok("BO-g2", "C18 9e445be4 产物直拍", nb > 3000 and ("失业登记" in html or "证明书" in html), f"bytes={nb} 标题词={'失业登记' in html}")

    # ══ IX-P popup 通道 ══
    pg.goto(f"{BASE}/pages/td/i/x/tdix_cont.jsp", wait_until="networkidle", timeout=60000)
    time.sleep(2)
    fr3 = find_frame(pg, "grid_1")
    ok("P1", "tdix frame", fr3 is not None)
    fr3.evaluate(JS_PATCH_NP)
    # required 三域设值(atb931/begin/end)+aac002
    fr3.evaluate("""() => { unieap.byId('jsid_atb931').setValue('37339');
      unieap.byId('jsid_begin').setValue('202501'); unieap.byId('jsid_end').setValue('202512');
      unieap.byId('jsid_aac002').setValue('232700199204122127'); return 'set'; }""")
    inj = safe_eval(fr3, """() => { try { var rs=getDS('tc93_pjgzStore_1').getRowSet();
      rs.addRow({aac002:'232700199204122127', aac003:'刘洋', atb930:37339, atb931:'吉林大学第二医院B', dbegin:202501, dend:202512, pjgz:5000, gzze:5000, gzys:5000});
      return 'rows='+rs.getRowCount(); } catch(e) { return 'ERR:'+e; } }""")
    sel = safe_eval(fr3, """() => { try { var g=unieap.byId('grid_1'); g.getManager('SelectionManager').setSelect(0,true);
      return 'sel='+g.getManager('SelectionManager').getSelectedRowIndexs().length; } catch(e) { return 'ERR:'+e; } }""")
    info("P2", "灌行+选中", f"inj={inj} sel={sel}")
    r = safe_eval(fr3, js_click("jsid_gzmx"))
    info("P3", "jsid_gzmx 点击", r)
    # popup 捕获(tdix_dialog 新窗)
    dlg_pg = None
    t0 = time.time()
    while time.time() - t0 < 12 and ctx.pages:
        for p_ in ctx.pages:
            if "tdix_dialog.jsp" in p_.url:
                dlg_pg = p_; break
        if dlg_pg: break
        time.sleep(0.5)
    # 若无新 popup: 同页 iframe 检查
    dlg_fr = None
    if not dlg_pg:
        for f_ in pg.frames:
            try:
                if f_.url.find("tdix_dialog.jsp") >= 0:
                    dlg_fr = f_; break
            except Exception:
                pass
    tgt = dlg_pg if dlg_pg else dlg_fr
    ok("P4", "#38 弹窗(popup/iframe)", tgt is not None, f"popup={dlg_pg.url[-40:] if dlg_pg else None} iframe={dlg_fr.url[-40:] if dlg_fr else None} click={r}")
    if tgt:
        time.sleep(4)  # page_init 自动 doQuery
        ix_hits = [h for h in posts if "9e803f44" in h["post"]]
        with open(f"{WORK}/req_ix_9e803f44_{RUN}.log", "w", encoding="utf-8") as f:
            for h in ix_hits:
                f.write(f"[{h['t']}] URL: {unquote(h['url'])}\nPOST: {h['post']}\n----\n")
        cond2 = ""
        if ix_hits:
            import re as _re
            body = unquote(ix_hits[-1]["post"])
            mm = _re.search(r'condition:"((?:[^"\\\\]|\\\\.)*)"', body)
            mo = _re.search(r'order:"([^"]*)"', body)
            cond2 = f"condition={mm.group(1) if mm else '(未命中)'} order={mo.group(1) if mo else '(order 缺席)'}"
        ok("P5", "REQ-9e803f44 弹窗抓包(con 残缺引号 quirk+order verbatim)", len(ix_hits) > 0, cond2[:400])
        # 弹窗页 error 录(atb930 undefined 裸全局等)
        try:
            errs = []
            tgt.on("pageerror", lambda e: errs.append(str(e)))
            info("P6", "弹窗页错误录", f"{len(errs)} 条")
        except Exception:
            pass

    with open(f"{WORK}/req_all_{RUN}.log", "w", encoding="utf-8") as f:
        for h in posts:
            f.write(f"[{h['t']}] URL: {unquote(h['url'])}\nPOST: {h['post']}\n----\n")
    info("Z", "抓包全录", f"{len(posts)} 条 → req_all_{RUN}.log")
    w("")
    w(f"==== DONE PASS={NP} FAIL={NF} RUN_TS={datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ====")
    out.close()
    br.close()
