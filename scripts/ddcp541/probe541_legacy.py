#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe541_legacy.py — 单541 T2 social 八票红腿 8091 运行态考据（只读+下载捕·零写腿）。

八键旧侧行为运行态实测（M22 URL verbatim/门文案 verbatim/产物标题与带结构 逐键录）:
  场L 登录(357形)
  场M tdhy 页加载态: 六 print 键+btn_view1+grid_8+toolbar DOM 存在性
  场4 养老: 空值门三连(年月门/区划门无!+户头门半角! verbatim)→设值(202612/220100000000/1)→
            点击抓 window.open URL verbatim→M22 产物浏览器直拍(标题族A 当月「社保2026年12月转款明细」)
  场5 生育: atj000 空门「请先选数据来源！」→设值(202612/229900000000/1/atj000=1)→URL+产物
            (标题族B 次月「省医保2027年1月转账明细」)
  场6 失业: 202612/220100000000/1/atj000=1→产物「市医保2027年1月医疗保险明细」
  场7 省公积金: 202304(最新有行月)/229900000000/1/atj000=1→产物+转账信息带硬编码 verbatim
            (长春省直住房公积金管理分中心/建行大经路支行/2200 1480 4000 5252 6269/526)
  场8 市公积金: 202612/220100000000/1/atj000=1→产物+转账信息带(ds5 数据驱动)
  场11 工伤: 202612/220100000000/1/atj000=1→产物
  场V #33 费用清单:
    V1 行选门(grid_8 空网格·POJODS 死)「请选择一条数据。」verbatim
    V2 tddd_dialog.jsp 直开: 三键 label(撤销确认/费用清单确认/费用清单说明维护)+双 tab 标题+
       initPage 裸全局 ReferenceError 痕迹(atb930 undefined)+iframe 空 src 证
    V3 M22 iframe URL 浏览器直拍: atb930=41100&atc931=202609&atc937=1&atc932=202609&aae002=202609
       &aab004_1=(1,2) → 产物落盘断言
  场E #34 toolbar export: grid_8 toolbar DOM 摸+客户端导出点击(空网格)→下载产物捕
零写面: 全程只 goto/读 DOM/点读类键+捕获下载→work/ddcp541/ 落盘。浏览器族禁 ulimit(448 课)。
540 恒形: M22 产物=浏览器真会话直开(requests 被 SESSION-TIMEOUT 拒)·evaluate 一律常量内嵌(470课)。
用法: python3 -u scripts/ddcp541/probe541_legacy.py run1
输出: work/ddcp541/probe541_legacy_<RUN>.log + rep_*.html/m22_*.html/exp_toolbar.* 产物
"""
import json, os, sys, time
from datetime import datetime
from urllib.parse import quote, unquote
from playwright.sync_api import sync_playwright
import requests

BASE = os.environ.get("BASE8091", "http://localhost:8091/rcpq")
RUN = sys.argv[1] if len(sys.argv) > 1 else "run1"
WORK = "/home/ubuntu/github/rainbow-rcpq/work/ddcp541"
os.makedirs(WORK, exist_ok=True)
LOG = f"{WORK}/probe541_legacy_{RUN}.log"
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

# 540 恒形: window.open 拦截+showMsg 捕获·常量内嵌(470课·带参 evaluate 必炸)
JS_PATCH = """() => { window.__open=[]; window.open=function(u){window.__open.push(String(u)); return null;};
  window.__msgs=[]; window.showMsg=function(m){window.__msgs.push(typeof m==='string'?m:String(m&&m.message||JSON.stringify(m)));};
  return 'patched'; }"""

def js_click(wid):
    return f"""() => {{ var w=unieap.byId({json.dumps(wid)})||window[{json.dumps(wid)}]; if(!w){{return 'NO WIDGET:{wid}';}} w.onClick(); return 'clicked'; }}"""

def js_set(tab, ym, reg, bz, atj=None):
    """设 tab 查询域(年月/区划/户头[/数据来源]) — setValue 回读"""
    atj_part = f"unieap.byId('jsid_tab_{tab}_atj000').setValue({json.dumps(atj)});" if atj else ""
    rd_part = f", atj:unieap.byId('jsid_tab_{tab}_atj000')?unieap.byId('jsid_tab_{tab}_atj000').getValue():null" if atj else ""
    return f"""() => {{ unieap.byId('jsid_tab_{tab}_aae002').setValue({json.dumps(ym)});
  unieap.byId('jsid_tab_{tab}_aaa020').setValue({json.dumps(reg)});
  unieap.byId('jsid_tab_{tab}_aaa030').setValue({json.dumps(bz)}); {atj_part}
  return JSON.stringify({{ym:unieap.byId('jsid_tab_{tab}_aae002').getValue(), reg:unieap.byId('jsid_tab_{tab}_aaa020').getValue(), bz:unieap.byId('jsid_tab_{tab}_aaa030').getValue(){rd_part}}}); }}"""

def js_tab(tabid):
    return f"""() => {{ unieap.byId('tab').selectChild(unieap.byId({json.dumps(tabid)})); return 'ok'; }}"""

def grab_open(fr, tag):
    """抓 __open URLs → 解码落 url.txt → 返回列表"""
    urls = json.loads(fr.evaluate("() => JSON.stringify(window.__open)"))
    if urls:
        with open(f"{WORK}/{tag}.url.txt", "w", encoding="utf-8") as f:
            for u in urls:
                f.write("RAW: " + u + "\n\nDECODED: " + unquote(u) + "\n")
    return urls

def m22_shoot(ctx, url, tag, wait_s=20):
    """540 恒形: M22 产物=浏览器新页直开→content 落盘→返回 (html, bytes)"""
    pg2 = ctx.new_page()
    try:
        pg2.goto(url if url.startswith("http") else BASE.rsplit("/", 1)[0] + url, wait_until="domcontentloaded", timeout=60000)
        # 等渲染稳定(M22 大表 HTML 渐增)
        prev = -1
        for _ in range(wait_s * 2):
            time.sleep(0.5)
            cur = len(pg2.content())
            if cur == prev and cur > 2000:
                break
            prev = cur
        html = pg2.content()
        path = f"{WORK}/{tag}.html"
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
        return html, len(html.encode("utf-8"))
    except Exception as e:
        return f"ERR:{e}", 0
    finally:
        pg2.close()

def find_frame(pg):
    for fr in pg.frames:
        try:
            if fr.evaluate("() => typeof getDS==='function' && typeof unieap!=='undefined' && !!unieap.byId('tab')"):
                return fr
        except Exception:
            continue
    return None

sess = requests.Session()

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(accept_downloads=True)
    pg = ctx.new_page()
    # ── 场L 登录(357形) ──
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

    # ══ 场M tdhy 页加载态 ══
    pg.goto(f"{BASE}/pages/td/h/y/tdhy_cont.jsp", wait_until="networkidle", timeout=60000)
    time.sleep(2)
    fr = find_frame(pg)
    ok("M1", "content frame(tab)", fr is not None, fr.url[-40:] if fr else "未找到")
    if not fr:
        w("FATAL: no content frame — abort")
        out.close()
        sys.exit(1)
    fr.evaluate(JS_PATCH)
    # 六 print 键+btn_view1+grid_8 widget 存在性
    wids = ["btn_tab4_print","btn_tab5_print","btn_tab6_print","btn_tab7_print","btn_tab8_print","btn_tab11_print","btn_view1","grid_8"]
    for wid in wids:
        ex = fr.evaluate(f"""() => {{ var w=unieap.byId('{wid}')||window['{wid}']; return w? 'Y': 'N'; }}""")
        ok(f"M2/{wid}", f"widget {wid} 存在", ex == "Y", ex)

    # ══ 场4 养老: 三门 verbatim + URL + 产物 ══
    fr.evaluate(js_tab("tab4"))
    time.sleep(1)
    # aae002 域有当月默认值(运行态发现·run1 4A 显形)——清空再拍门序
    cleared = fr.evaluate("""() => { unieap.byId('jsid_tab_sheb_aae002').setValue(null);
      return JSON.stringify({ym: unieap.byId('jsid_tab_sheb_aae002').getValue()}); }""")
    info("4A0", "aae002 清空回读", cleared)
    fr.evaluate("() => window.__msgs=[]")
    fr.evaluate(js_click("btn_tab4_print"))
    msgs = json.loads(fr.evaluate("() => JSON.stringify(window.__msgs)"))
    ok("4A", "空值门1 业务年月(无!)", any("请先录入业务年月" in m for m in msgs), msgs)
    fr.evaluate("() => window.__msgs=[]")
    fr.evaluate(js_set("sheb", "202612", "", ""))
    fr.evaluate(js_click("btn_tab4_print"))
    msgs = json.loads(fr.evaluate("() => JSON.stringify(window.__msgs)"))
    ok("4B", "空值门2 区划名称(无!)", any("请先选择区划名称" in m and "!" not in m for m in msgs), msgs)
    fr.evaluate("() => window.__msgs=[]")
    fr.evaluate(js_set("sheb", "202612", "220100000000", ""))
    fr.evaluate(js_click("btn_tab4_print"))
    msgs = json.loads(fr.evaluate("() => JSON.stringify(window.__msgs)"))
    ok("4C", "空值门3 险金户头名称!(半角!)", any("请先选择险金户头名称!" in m for m in msgs), msgs)
    fr.evaluate("() => window.__open=[]")
    fr.evaluate(js_set("sheb", "202612", "220100000000", "1"))
    fr.evaluate(js_click("btn_tab4_print"))
    urls = grab_open(fr, "rep_4_yanglao")
    ok("4D", "#27 养老 URL 捕获", len(urls) == 1 and "6a11ded6" in urls[0] if urls else False, unquote(urls[0])[:220] if urls else "EMPTY")
    if urls:
        html, nb = m22_shoot(ctx, urls[0], "m22_4_yanglao")
        has_t = "社保" in html and "2026" in html and "转款明细" in html
        has_h = ("已参保" in html and "补收" in html) or ("序号" in html and "所属单位" in html)
        has_u = "单位" in html
        ok("4E", "#27 M22 产物结构", nb > 5000 and has_t, f"bytes={nb} 标题={has_t} 表头={has_h} 单位带={has_u}")

    # ══ 场5 生育 ══
    fr.evaluate(js_tab("tab5"))
    time.sleep(1)
    fr.evaluate("() => window.__msgs=[]")
    fr.evaluate(js_set("shengyib", "202612", "229900000000", "1"))
    fr.evaluate(js_click("btn_tab5_print"))
    msgs = json.loads(fr.evaluate("() => JSON.stringify(window.__msgs)"))
    ok("5A", "数据来源门 verbatim", any("请先选数据来源" in m for m in msgs), msgs)
    fr.evaluate("() => window.__open=[]")
    fr.evaluate(js_set("shengyib", "202612", "229900000000", "1", atj="1"))
    fr.evaluate(js_click("btn_tab5_print"))
    urls = grab_open(fr, "rep_5_shengyu")
    ok("5B", "#28 生育 URL 捕获", len(urls) == 1 and "64fbe1a4" in urls[0] if urls else False, unquote(urls[0])[:220] if urls else "EMPTY")
    if urls:
        html, nb = m22_shoot(ctx, urls[0], "m22_5_shengyu")
        has_t = "省医保" in html and "转账明细" in html
        ok("5C", "#28 M22 产物结构", nb > 5000 and has_t, f"bytes={nb} 标题族B={has_t} 含2027={'2027' in html}")

    # ══ 场6 失业 ══
    fr.evaluate(js_tab("tab6"))
    time.sleep(1)
    fr.evaluate("() => window.__open=[]")
    fr.evaluate(js_set("shiyib", "202612", "220100000000", "1", atj="1"))
    fr.evaluate(js_click("btn_tab6_print"))
    urls = grab_open(fr, "rep_6_shiye")
    ok("6A", "#29 失业 URL 捕获", len(urls) == 1 and "a96e2fdd" in urls[0] if urls else False, unquote(urls[0])[:220] if urls else "EMPTY")
    if urls:
        html, nb = m22_shoot(ctx, urls[0], "m22_6_shiye")
        has_t = "市医保" in html and "明细" in html
        ok("6B", "#29 M22 产物结构", nb > 5000 and has_t, f"bytes={nb} 标题={has_t}")

    # ══ 场7 省公积金 ══
    fr.evaluate(js_tab("tab7"))
    time.sleep(1)
    fr.evaluate("() => window.__open=[]")
    fr.evaluate(js_set("shenggjj", "202304", "229900000000", "1", atj="1"))
    fr.evaluate(js_click("btn_tab7_print"))
    urls = grab_open(fr, "rep_7_shenggjj")
    ok("7A", "#30 省公积金 URL 捕获", len(urls) == 1 and "da5702c7" in urls[0] if urls else False, unquote(urls[0])[:220] if urls else "EMPTY")
    if urls:
        html, nb = m22_shoot(ctx, urls[0], "m22_7_shenggjj")
        has_t = "省公积金" in html and "明细" in html
        has_bank = "长春省直住房公积金管理分中心" in html and "建行大经路支行" in html and "2200" in html and "526" in html
        ok("7B", "#30 M22 产物+转账带硬编码 verbatim", nb > 5000 and has_t and has_bank, f"bytes={nb} 标题={has_t} 转账带={has_bank}")

    # ══ 场8 市公积金 ══
    fr.evaluate(js_tab("tab8"))
    time.sleep(1)
    fr.evaluate("() => window.__open=[]")
    fr.evaluate(js_set("shigjj", "202612", "220100000000", "1", atj="1"))
    fr.evaluate(js_click("btn_tab8_print"))
    urls = grab_open(fr, "rep_8_shigjj")
    ok("8A", "#31 市公积金 URL 捕获", len(urls) == 1 and "712a72fd" in urls[0] if urls else False, unquote(urls[0])[:220] if urls else "EMPTY")
    if urls:
        html, nb = m22_shoot(ctx, urls[0], "m22_8_shigjj")
        has_t = "市公积金" in html and "明细" in html
        ok("8B", "#31 M22 产物结构", nb > 5000 and has_t, f"bytes={nb} 标题={has_t}")

    # ══ 场11 工伤 ══
    fr.evaluate(js_tab("tab11"))
    time.sleep(1)
    fr.evaluate("() => window.__open=[]")
    fr.evaluate(js_set("gongs", "202612", "220100000000", "1", atj="1"))
    fr.evaluate(js_click("btn_tab11_print"))
    urls = grab_open(fr, "rep_11_gongs")
    ok("11A", "#32 工伤 URL 捕获", len(urls) == 1 and "cfc84eb3" in urls[0] if urls else False, unquote(urls[0])[:220] if urls else "EMPTY")
    if urls:
        html, nb = m22_shoot(ctx, urls[0], "m22_11_gongs")
        has_t = "省工伤" in html and "转账明细" in html
        ok("11B", "#32 M22 产物结构", nb > 5000 and has_t, f"bytes={nb} 标题={has_t}")

    # ══ 场V #33 费用清单 ══
    fr.evaluate("() => window.__msgs=[]")
    fr.evaluate(js_click("btn_view1"))
    msgs = json.loads(fr.evaluate("() => JSON.stringify(window.__msgs)"))
    ok("V1", "#33 行选门 verbatim", any("请选择一条数据。" in m for m in msgs), msgs)
    # V2 弹窗壳直开
    pg3 = ctx.new_page()
    try:
        pg3.goto(f"{BASE}/pages/td/d/d/tddd_dialog.jsp", wait_until="networkidle", timeout=40000)
        time.sleep(2)
        errs = []
        pg3.on("pageerror", lambda e: errs.append(str(e)))
        body = pg3.content()
        has_btns = "撤销确认" in body and "费用清单确认" in body and "费用清单说明维护" in body
        has_tabs = "费用清单(显示)" in body and "费用清单(打印)" in body
        iframe_src = pg3.evaluate("""() => { try { var f=unieap.byId('iframe'); return f? (f._url||f.url||'(attr?)') : 'NO WIDGET'; } catch(e) { return 'ERR:'+e; } }""")
        undef_check = pg3.evaluate("""() => { try { return String(typeof atb930); } catch(e) { return 'THROW:'+e; } }""")
        with open(f"{WORK}/tddd_dialog_shell.html", "w", encoding="utf-8") as f:
            f.write(body)
        ok("V2", "#33 弹窗壳三键+双tab", has_btns and has_tabs, f"三键={has_btns} 双tab={has_tabs} iframe_src={iframe_src} typeof_atb930={undef_check} errs={errs[:2]}")
    except Exception as e:
        ok("V2", "#33 弹窗壳直开", False, f"ERR:{e}")
    finally:
        pg3.close()
    # V3 M22 iframe URL 直拍(aab004_1 括号须编码防 glob/转义·BASE 已含 /rcpq 前缀)
    v3url = (BASE + "/Report-ResultAction.do?reportId=bdeb761c-8e76-42c0-801f-53fa79b0fcac"
             "&atb930=41100&atc931=202609&atc937=1&atc932=202609&aae002=202609&aab004_1=" + quote("(1,2)"))
    w(f"V3 URL={v3url[:160]}")
    html, nb = m22_shoot(ctx, v3url, "m22_V3_feiyongqingdan", wait_s=30)
    # 表报本体=工资发放表(run2 考据: bdeb761c 渲染产物标题「…2026年09月人才派遣人员工资发放表」)
    has_t = "工资发放表" in html and "填报时间" in html
    has_rows = html.count("<tr") > 300  # 1893 行 TC93 渲染
    with open(f"{WORK}/m22_V3_title.txt", "w", encoding="utf-8") as f:
        import re as _re
        f.write(_re.sub(r"\s+", " ", _re.sub(r"<[^>]+>", " ", html))[:300])
    ok("V3", "#33 M22 产物直拍(工资发放表)", nb > 100000 and has_t, f"bytes={nb} 标题={has_t} tr数={html.count('<tr')}")

    # ══ 场E #34 toolbar export(export="1"→主钮=服务端导出·rpc.do 隐藏form POST 通道) ══
    try:
        # E1 grid_8 toolbar 区 DOM(exportNode/individualNode+DropDownButton)
        tb_html = fr.evaluate("""() => { var g=unieap.byId('grid_8'); if(!g||!g.domNode) return 'NO GRID';
          var n=g.domNode.querySelector('[dojoattachpoint=exportNode], .export');
          return n? n.outerHTML.slice(0,400) : '(no export node)'; }""")
        info("E1", "grid_8 exportNode DOM", unquote(str(tb_html))[:280])
        # E2 组件态: toolbar export 属性回读+下拉菜单两项存在性
        comp = fr.evaluate("""() => { var g=unieap.byId('grid_8'); if(!g) return 'NO GRID';
          var tb=null; try { tb=g.getToolBar(); } catch(e) {}
          return JSON.stringify({ hasToolBar: !!tb, exp: tb? String(tb['export']): null,
            ind: tb? String(tb['individual']): null }); }""")
        info("E2", "grid_8 toolbar 组件态", comp)
        # E3 空行集门(lemis/rpc.js doExport 部署版实文 :rowSet.primary.length==0→MessageBox 无可导出数据)
        # hook 组件不可靠(dojo 动态加载)→改 DOM 轮询弹窗文本
        clicked = fr.evaluate("""() => { var g=unieap.byId('grid_8'); var tb=g.getToolBar();
          if(!tb) return 'NO TOOLBAR';
          try { tb.doServerExport(); return 'invoked doServerExport'; } catch(e) { return 'ERR:'+e; } }""")
        mb_txt = ""
        for _ in range(12):
            time.sleep(0.5)
            # 全 frame 扫描(MessageBox 可能挂顶层 document)
            mb_txt = pg.evaluate("""() => {
              var out=[];
              for (var fi=0; fi<window.frames.length; fi++) {
                try {
                  var doc = frames[fi].document;
                  var ds = doc.querySelectorAll('.d-dialog, .unieap-dialog, [class*=MessageBox], [class*=dialog], [class*=Dialog]');
                  for (var i=0;i<ds.length;i++){ var t=(ds[i].innerText||'').trim(); if(t) out.push('f'+fi+':'+t.slice(0,100)); }
                  if (doc.body && doc.body.innerText.indexOf('无可导出数据')>=0) out.push('f'+fi+':BODY-HIT');
                } catch(e) {}
              }
              try { var t2=(document.body.innerText||''); if(t2.indexOf('无可导出数据')>=0) out.push('top:BODY-HIT'); } catch(e) {}
              return JSON.stringify(out.slice(0,8)); }""")
            if "无可导出数据" in mb_txt:
                break
        w(f"E3 clicked={clicked} dialog_texts={mb_txt[:200]}")
        ok("E3", "#34 空行集门 verbatim(部署版 lemis/rpc.js)", "无可导出数据" in mb_txt or "BODY-HIT" in mb_txt, f"clicked={clicked} hit={mb_txt[:80]}")
        info("E4", "有数据导出通道", "8091 拍不到(空行集门中止+RIA_EXPORT_URL=/ria_pojo.do?method=export=cp33 死层同540缺口·端点实文=部署树lemis/rpc.js:35)")
    except Exception as e:
        ok("E", "#34 toolbar 导出", False, f"ERR:{str(e)[:200]}")

    w("")
    w(f"==== DONE PASS={NP} FAIL={NF} RUN_TS={datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ====")
    out.close()
    br.close()
