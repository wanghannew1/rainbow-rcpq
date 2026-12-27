#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe542_legacy.py — 单542 T3 杂项读腿七票 8091 运行态定谳(只读+产物直拍·零写腿)。r2

r1 课: REQ-编号在 POST body 不在 URL(全 URL 过滤 0 条)·查询腿死等 4s 不足→轮询制·
       doPrint1 空 store JS 异常炸探针→safe_eval 兜底。
场景:
  场L 登录 / 场CE tdce(#35/#36) / 场TDIV tdiv(#37 口径锚) / 场TDIX tdix(#38) / 场BO tdbo(C16/C17/C18)
零写面: 全程只 goto/读 DOM/点读类键+抓包→work/ddcp542/ 落盘。浏览器族禁 ulimit(448 课)。
540 恒形: M22 产物=浏览器真会话直开·evaluate 一律常量内嵌(470课)。
用法: python3 -u scripts/ddcp542/probe542_legacy.py run2
"""
import json, os, sys, time
from datetime import datetime
from urllib.parse import unquote
from playwright.sync_api import sync_playwright
import requests

BASE = os.environ.get("BASE8091", "http://localhost:8091/rcpq")
RUN = sys.argv[1] if len(sys.argv) > 1 else "run2"
WORK = "/home/ubuntu/github/rainbow-rcpq/work/ddcp542"
os.makedirs(WORK, exist_ok=True)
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

def m22_shoot(ctx, url, tag, wait_s=25):
    pg2 = ctx.new_page()
    try:
        pg2.goto(url if url.startswith("http") else BASE.rsplit("/", 1)[0] + url, wait_until="domcontentloaded", timeout=60000)
        prev = -1
        for _ in range(wait_s * 2):
            time.sleep(0.5)
            cur = len(pg2.content())
            if cur == prev and cur > 2000:
                break
            prev = cur
        html = pg2.content()
        with open(f"{WORK}/{tag}.html", "w", encoding="utf-8") as f:
            f.write(html)
        return html, len(html.encode("utf-8"))
    except Exception as e:
        return f"ERR:{e}", 0
    finally:
        pg2.close()

def find_frame(pg, probe_wid="grid_1"):
    for fr in pg.frames:
        try:
            if fr.evaluate(f"""() => typeof getDS==='function' && typeof unieap!=='undefined' && !!(unieap.byId({json.dumps(probe_wid)})||window[{json.dumps(probe_wid)}])"""):
                return fr
        except Exception:
            continue
    return None

def grid_rows(fr, wid):
    return safe_eval(fr, f"""() => {{ var g=unieap.byId({json.dumps(wid)})||window[{json.dumps(wid)}]; if(!g) return -1;
      try {{ var st=g.getBinding().getDataStore(); return st? st.getRowSet().getRowCount() : 'STORE NULL'; }} catch(e) {{ return 'ERR:'+e; }} }}""")

def wait_rows(fr, wid, want=-1, timeout_s=20):
    """轮询 grid store 行数至 want(>0)或稳定·返回(行数, 秒)"""
    t0 = time.time()
    prev, stable = -2, 0
    while time.time() - t0 < timeout_s:
        time.sleep(0.5)
        n = grid_rows(fr, wid)
        if want > 0 and isinstance(n, int) and n == want:
            return n, round(time.time() - t0, 1)
        if n == prev:
            stable += 1
            if stable >= 4:
                return n, round(time.time() - t0, 1)
        else:
            stable = 0
        prev = n
    return prev, round(time.time() - t0, 1)

def select_row0(fr, wid):
    return safe_eval(fr, f"""() => {{ var g=unieap.byId({json.dumps(wid)})||window[{json.dumps(wid)}]; if(!g) return 'NO GRID';
      try {{ g.getManager('SelectionManager').selectRow(0); }} catch(e) {{
        try {{ g.managers.get('SelectionManager').rowSelect(0); }} catch(e2) {{
          var r=g.domNode.querySelector('.dojoxGridRow'); if(!r) return 'NO ROWDOM';
          r.click(); }} }}
      try {{ return 'sel=' + g.getManager('SelectionManager').getSelectedRowIndexs().length; }} catch(e) {{ return 'sel?'; }} }}""")

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(accept_downloads=True)
    pg = ctx.new_page()
    # 抓包: POST 全录(REQ-编号在 POST body·r1 课)·响应对象收集事后读
    posts = []   # {url, post, t}
    resp_objs = []
    def on_request(req):
        try:
            if req.method == "POST":
                pd = ""
                try: pd = req.post_data or ""
                except Exception: pass
                posts.append({"url": req.url, "post": pd[:3000], "t": datetime.now().strftime("%H:%M:%S")})
        except Exception:
            pass
    def on_response(resp):
        try:
            if resp.request.method == "POST":
                resp_objs.append(resp)
        except Exception:
            pass
    pg.on("request", on_request)
    pg.on("response", on_response)

    def dump_posts(tag, flt=None):
        """落盘 POST 抓包(flt=body/url 子串过滤)·返回命中列表"""
        hits = [h for h in posts if (flt is None or flt in h["post"] or flt in h["url"])]
        with open(f"{WORK}/req_{tag}_{RUN}.log", "w", encoding="utf-8") as f:
            for h in hits:
                f.write(f"[{h['t']}] URL: {unquote(h['url'])}\nPOST: {h['post']}\n----\n")
        return hits

    # ── 场L 登录(357形) ──
    pg.goto(f"{BASE}/", wait_until="networkidle", timeout=30000)
    if pg.locator("#j_username").count():
        pg.locator("#j_username").fill(os.environ.get("OLD_USER", "zhanghsh"))
        pg.locator("#j_password").fill(os.environ.get("OLD_PASS", "888888"))
        pg.locator("#j_password").press("Enter")
        pg.wait_for_load_state("networkidle", timeout=30000)
    ok("L", "login", pg.locator("#j_username:visible").count() == 0, f"url={pg.url[-40:]}")

    # ══ 场CE tdce 垫付汇总表(#35/#36) ══
    pg.goto(f"{BASE}/pages/td/c/e/tdce_cont.jsp", wait_until="networkidle", timeout=60000)
    time.sleep(2)
    fr = find_frame(pg, "grid_1")
    ok("CE1", "content frame", fr is not None, fr.url[-40:] if fr else "未找到")
    if not fr:
        w("FATAL: no tdce frame"); out.close(); sys.exit(1)
    fr.evaluate(JS_PATCH)
    # CE2 门链: 空 form → 必录项门; 必录域填满 ttype 空 → ttype 门
    req = safe_eval(fr, """() => { var out={}; var f=unieap.byId('form_1');
      try { var ks=f.getAllWidgets? f.getAllWidgets() : []; for (var i=0;i<ks.length;i++){ var w2=ks[i];
        if(w2.required!==undefined && w2.required) out[w2.declaredClass+'#'+(w2.jsid||w2.id)]=String(w2.getValue()); } } catch(e){ out.err=String(e); }
      return JSON.stringify(out); }""")
    info("CE2a", "form_1 required 域回读", req)
    fr.evaluate("() => window.__msgs=[]")
    fr.evaluate(js_click("btn_print"))
    msgs = json.loads(fr.evaluate("() => JSON.stringify(window.__msgs)"))
    info("CE2", "空 form btn_print 反弹", msgs)
    fr.evaluate("""() => { unieap.byId('jsid_aae002').setValue('202604'); unieap.byId('jsid_aaa030_bz').setValue('1'); return 'set2'; }""")
    fr.evaluate("() => window.__msgs=[]")
    fr.evaluate(js_click("btn_print"))
    msgs = json.loads(fr.evaluate("() => JSON.stringify(window.__msgs)"))
    ok("CE2b", "#35 ttype 门「请选择月转款类别!」", any("请选择月转款类别!" in m for m in msgs), msgs)
    # CE3 设值 → URL 38377d9d → 产物
    fr.evaluate("""() => { unieap.byId('jsid_ttype').setValue('11'); return 'set3'; }""")
    fr.evaluate("() => window.__open=[]")
    fr.evaluate(js_click("btn_print"))
    urls = grab_open(fr, "rep_ce_ydfqk")
    ok("CE3", "#35 URL 38377d9d 捕获", len(urls) == 1 and "38377d9d" in urls[0] if urls else False, unquote(urls[0])[:220] if urls else "EMPTY")
    if urls:
        html, nb = m22_shoot(ctx, urls[0], "m22_ce_ydfqk")
        ok("CE3b", "#35 M22 产物结构", nb > 3000 and ("垫付" in html or "明细" in html), f"bytes={nb}")
    # CE4 btn_query → 轮询行数
    n_p0 = len(posts)
    fr.evaluate(js_click("btn_query"))
    rn, ts = wait_rows(fr, "grid_1")
    ok("CE4", "#36 btn_query 行数(库证 442)", rn == 442, f"rows={rn} waited={ts}s")
    hits = [h for h in posts[n_p0:]]
    with open(f"{WORK}/req_ce_query_{RUN}.log", "w", encoding="utf-8") as f:
        for h in hits:
            f.write(f"[{h['t']}] URL: {unquote(h['url'])}\nPOST: {h['post']}\n----\n")
    info("CE4b", "tdce 查询请求抓包", f"{len(hits)} 条 → req_ce_query_{RUN}.log | " + (hits[-1]["url"][-80:] + " | body: " + unquote(hits[-1]["post"])[:200] if hits else "EMPTY"))
    # 响应腿: 最近 POST 响应 status+body 头
    if resp_objs:
        try:
            r_last = resp_objs[-1]
            info("CE4c", "tdce 查询响应腿", f"status={r_last.status} url_tail={r_last.url[-60:]} body_head={r_last.text()[:200]}")
        except Exception as e:
            info("CE4c", "响应腿", f"ERR:{str(e)[:100]}")
    tb = safe_eval(fr, """() => { var g=unieap.byId('grid_1'); if(!g) return 'NO GRID';
      var n=g.domNode.querySelector('[dojoattachpoint=exportNode], .export');
      return n? n.outerHTML.slice(0,300) : '(no export node)'; }""")
    info("CE4d", "grid_1 exportNode DOM", unquote(str(tb))[:240])

    # ══ 场TDIV tdiv(#37 口径锚) ══
    pg.goto(f"{BASE}/pages/td/i/v/tdiv_cont.jsp", wait_until="networkidle", timeout=60000)
    time.sleep(2)
    fr2 = find_frame(pg, "grid_1")
    ok("TD1", "content frame", fr2 is not None, fr2.url[-40:] if fr2 else "未找到")
    if fr2:
        fr2.evaluate(JS_PATCH)
        n_p0 = len(posts)
        fr2.evaluate(js_click("btn_query"))
        rn2, ts = wait_rows(fr2, "grid_1")
        ok("TD2", "#37 口径 atc104='2' 行数(库证 160)", rn2 == 160, f"rows={rn2} waited={ts}s")
        hits = [h for h in posts[n_p0:]]
        with open(f"{WORK}/req_tdiv_query_{RUN}.log", "w", encoding="utf-8") as f:
            for h in hits:
                f.write(f"[{h['t']}] URL: {unquote(h['url'])}\nPOST: {h['post']}\n----\n")
        info("TD3", "tdiv 查询请求抓包", f"{len(hits)} 条 → req_tdiv_query_{RUN}.log | " + (unquote(hits[-1]["post"])[:220] if hits else "EMPTY"))
    else:
        ok("TD1", "tdiv frame", False, "未找到")

    # ══ 场TDIX tdix(#38) ══
    pg.goto(f"{BASE}/pages/td/i/x/tdix_cont.jsp", wait_until="networkidle", timeout=60000)
    time.sleep(2)
    fr3 = find_frame(pg, "grid_1")
    ok("IX1", "content frame", fr3 is not None, fr3.url[-40:] if fr3 else "未找到")
    if not fr3:
        w("FATAL: no tdix frame"); out.close(); sys.exit(1)
    fr3.evaluate(JS_PATCH)
    # IX2 门链: begin/end required → 先设值再空网格点 gzmx → 行选门
    fr3.evaluate("""() => { unieap.byId('jsid_begin').setValue('202501'); unieap.byId('jsid_end').setValue('202512'); return 'set'; }""")
    fr3.evaluate("() => window.__msgs=[]")
    fr3.evaluate(js_click("jsid_gzmx"))
    msgs = json.loads(fr3.evaluate("() => JSON.stringify(window.__msgs)"))
    ok("IX2", "#38 行选门「请选择一条人员信息！」(validate 后)", any("请选择一条人员信息" in m for m in msgs), msgs)
    # IX3 主查询(REQ-ea143cb5) 抓包+行数
    n_p0 = len(posts)
    fr3.evaluate("""() => { unieap.byId('jsid_aac002').setValue('232700199204122127'); return 'set'; }""")
    fr3.evaluate(js_click("jsid_query"))
    rn3, ts = wait_rows(fr3, "grid_1")
    ok("IX3", "#38 主查询行数(刘洋 pjgz 库证 1)", rn3 == 1, f"rows={rn3} waited={ts}s")
    hits = [h for h in posts[n_p0:]]
    with open(f"{WORK}/req_ix_ea143cb5_{RUN}.log", "w", encoding="utf-8") as f:
        for h in hits:
            f.write(f"[{h['t']}] URL: {unquote(h['url'])}\nPOST: {h['post']}\n----\n")
    info("IX3b", "REQ-ea143cb5 抓包", f"{len(hits)} 条 → req_ix_ea143cb5_{RUN}.log | " + (unquote(hits[-1]["post"])[:300] if hits else "EMPTY"))
    sel = select_row0(fr3, "grid_1")
    info("IX3c", "selectRow(0) 回读", sel)
    # IX4 弹窗 → page_init 自动 doQuery(REQ-9e803f44)
    fr3.evaluate(js_click("jsid_gzmx"))
    dlg = None
    for _ in range(20):
        time.sleep(0.5)
        for f_ in pg.frames:
            try:
                if f_.url.find("tdix_dialog.jsp") >= 0:
                    dlg = f_; break
            except Exception:
                pass
        if dlg: break
    ok("IX4", "#38 弹窗 frame", dlg is not None, dlg.url[-50:] if dlg else "未弹出")
    if dlg:
        time.sleep(3)
        ix_hits = [h for h in posts if "9e803f44" in h["post"]]
        with open(f"{WORK}/req_ix_9e803f44_{RUN}.log", "w", encoding="utf-8") as f:
            for h in ix_hits:
                f.write(f"[{h['t']}] URL: {unquote(h['url'])}\nPOST: {h['post']}\n----\n")
        ok("IX5", "REQ-9e803f44 弹窗查询抓包", len(ix_hits) > 0, f"{len(ix_hits)} 条 → req_ix_9e803f44_{RUN}.log")
        if ix_hits:
            info("IX5b", "弹窗 condition verbatim(POST)", unquote(ix_hits[-1]["post"])[:500])
            info("IX5c", "弹窗请求 URL", unquote(ix_hits[-1]["url"])[:200])
        # 响应体(定谳 setOrder atc900 desc 服务端行为)
        try:
            got = 0
            for resp in resp_objs:
                try:
                    if "9e803f44" in (resp.request.post_data or ""):
                        body = resp.text()
                        with open(f"{WORK}/resp_ix_9e803f44_{RUN}.json", "w", encoding="utf-8") as f:
                            f.write(f"# status={resp.status} url={unquote(resp.url)[:300]}\n")
                            f.write(body[:300000])
                        got += 1
                except Exception:
                    pass
            info("IX6", "REQ-9e803f44 响应体", f"{got} 件 → resp_ix_9e803f44_{RUN}.json")
        except Exception as e:
            info("IX6", "响应体", f"ERR:{str(e)[:120]}")
        rows_dlg = safe_eval(dlg, """() => { try { var st=getDS('v_tc93_tc9aaStore'); return st? st.getRowSet().getRowCount() : 'NULL'; } catch(e) { return 'ERR:'+e; } }""")
        info("IX7", "弹窗网格行数", rows_dlg)

    # ══ 场BO tdbo(C16/C17/C18) ══
    pg.goto(f"{BASE}/pages/td/b/o/tdbo_cont.jsp", wait_until="networkidle", timeout=60000)
    time.sleep(2)
    fr4 = find_frame(pg, "jsid_grid")
    ok("BO1", "content frame", fr4 is not None, fr4.url[-40:] if fr4 else "未找到")
    if not fr4:
        w("FATAL: no tdbo frame"); out.close(); sys.exit(1)
    fr4.evaluate(JS_PATCH)
    # BO2 空态 jsid_print(C16) 门
    fr4.evaluate("() => window.__msgs=[]")
    r = safe_eval(fr4, js_click("jsid_print"))
    msgs = json.loads(fr4.evaluate("() => JSON.stringify(window.__msgs)"))
    ok("BO2", "C16 空态门「请选择一条员工信息!」", any("请选择一条员工信息!" in m for m in msgs), f"click={r} msgs={msgs}")
    def bo_set(aac002):
        return f"""() => {{ var st=getDS('v_tc90_zzStore_1'); var rs=st.getRowSet();
      if(rs.getRowCount()==0) rs.addRow(); rs.getRow(0).setItemValue('aac002', {json.dumps(aac002)});
      var con=getDS('v_tc90_zzStore_1').createCondition('jsid_form','atc90i is not null');
      return 'set con=' + (con? (con.condition||JSON.stringify(con)).slice(0,300) : 'null'); }}"""
    def bo_flow(step, aac002, expect_rows):
        fr4.evaluate(bo_set(aac002))
        con_txt = safe_eval(fr4, """() => { try { var con=getDS('v_tc90_zzStore_1').createCondition('jsid_form','atc90i is not null');
          return JSON.stringify(con); } catch(e) { return 'ERR:'+e; } }""")
        info(f"{step}a", "createCondition verbatim", str(con_txt)[:300])
        fr4.evaluate(js_click("jsid_query"))
        rn, ts = wait_rows(fr4, "jsid_grid", want=expect_rows)
        r0 = safe_eval(fr4, """() => { try { var r=getDS('v_tc90_zzStore').getRowSet().getRow(0);
          return JSON.stringify({zzid:r.getItemValue('zzid'), atc900:r.getItemValue('atc900'), atc909:r.getItemValue('atc909'), aac003:r.getItemValue('aac003'), aac009:r.getItemValue('aac009'), atc90l:r.getItemValue('atc90l')}); } catch(e) { return 'ERR:'+e; } }""")
        return rn, ts, r0
    # BO3 王中磊(唯一行 zzid=99503 atc909=01) → C16
    rn4, ts, r0 = bo_flow("BO3", "220183198504220239", 1)
    ok("BO3", "王中磊查询行数(库证 1)", rn4 == 1, f"rows={rn4} waited={ts}s row0={r0}")
    sel = select_row0(fr4, "jsid_grid")
    info("BO3b", "selectRow(0) 回读", sel)
    fr4.evaluate("() => window.__open=[]")
    fr4.evaluate(js_click("jsid_print"))
    urls = grab_open(fr4, "rep_bo_89d166e1")
    ok("BO3c", "C16 URL 89d166e1+「&zzid= 99503」空格 quirk", len(urls) == 1 and "89d166e1" in urls[0] and "&zzid= 99503" in unquote(urls[0]), unquote(urls[0])[:200] if urls else "EMPTY")
    if urls:
        html, nb = m22_shoot(ctx, urls[0], "m22_bo_89d166e1")
        ok("BO3d", "C16 M22 产物结构", nb > 2000 and ("解除" in html or "劳动合同" in html), f"bytes={nb}")
    # BO4 刘辉(aac009=10) → doPrint1 一级反弹(恒首行)
    rn5, ts, r0 = bo_flow("BO4", "220102196910203111", 1)
    fr4.evaluate("() => window.__msgs=[]")
    r = safe_eval(fr4, js_click("btn_print"))
    msgs = json.loads(fr4.evaluate("() => JSON.stringify(window.__msgs)"))
    ok("BO4", "C17 一级门「非农村户籍无法打印!」", any("非农村户籍无法打印!" in m for m in msgs), f"click={r} row0={r0} msgs={msgs}")
    # BO5 张伟(aac009=20,atc90l=0) → 二级反弹
    rn6, ts, r0 = bo_flow("BO5", "220106198908102017", 1)
    fr4.evaluate("() => window.__msgs=[]")
    r = safe_eval(fr4, js_click("btn_print"))
    msgs = json.loads(fr4.evaluate("() => JSON.stringify(window.__msgs)"))
    ok("BO5", "C17 二级门「不享受失业金无法打印!」", any("不享受失业金无法打印!" in m for m in msgs), f"click={r} row0={r0} msgs={msgs}")
    # BO6 doPrintSY 零门恒首行 → URL 9e445be4 → 产物
    fr4.evaluate("() => window.__open=[]")
    fr4.evaluate(js_click("btn_print2"))
    urls = grab_open(fr4, "rep_bo_9e445be4")
    ok("BO6", "C18 URL 9e445be4+&atc900", len(urls) == 1 and "9e445be4" in urls[0] and "&atc900=" in unquote(urls[0]), unquote(urls[0])[:200] if urls else "EMPTY")
    if urls:
        html, nb = m22_shoot(ctx, urls[0], "m22_bo_9e445be4")
        ok("BO6b", "C18 M22 产物结构", nb > 3000 and ("失业登记" in html or "证明书" in html), f"bytes={nb}")
    # BO7 C17 全过门页面不可达(库证 0 行) → 2ce3db7c URL 直拍(张伟 atc900=40775)
    direct = BASE + "/Report-ResultAction.do?reportId=2ce3db7c-77ba-4208-abec-08a3c4d37bc3&atc900=40775"
    html, nb = m22_shoot(ctx, direct, "m22_bo_2ce3db7c")
    ok("BO7", "C17 产物直拍(2ce3db7c·页面全过门库证0行不可达)", nb > 3000 and ("生活补助" in html or "申领" in html or "一次性" in html), f"bytes={nb} 标题词={'生活补助' in html}")

    # 抓包全录+REQ 响应 status 全录
    dump_posts("all")
    with open(f"{WORK}/resp_all_{RUN}.log", "w", encoding="utf-8") as f:
        seen = set()
        for resp in resp_objs:
            key = resp.url
            if key in seen: continue
            seen.add(key)
            try: head = resp.text()[:120].replace("\n", " ")
            except Exception as e: head = f"ERR:{str(e)[:60]}"
            f.write(f"status={resp.status} url={unquote(resp.url)[:200]}\n  head={head}\n----\n")
    info("Z", "抓包全录", f"POST {len(posts)} 条 → req_all_{RUN}.log; 响应 {len(resp_objs)} 条 → resp_all_{RUN}.log")

    w("")
    w(f"==== DONE PASS={NP} FAIL={NF} RUN_TS={datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ====")
    out.close()
    br.close()
