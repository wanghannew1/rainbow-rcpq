# -*- coding: utf-8 -*-
"""O09 诊断迷你探针(259§一·第 16 跑后): 定位 xqcl form_2 detailValidate 挂哪个控件
前置: run16 已留场景(tb91@90013010 atb912='4'·tb90@90010003 atb90r='3'·zhanghsh cookie)
只读+UI 驱动, 不写库(保存链不会走到·挂校验即止)。
"""
import json, sys
sys.path.insert(0, "scripts")
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8091"
CJ = "/home/ubuntu/github/rainbow-rcpq/work/cj_zhanghsh_w4.txt"

def jsid_from_cookie():
    for ln in open(CJ):
        if "JSESSIONID" in ln and not ln.startswith("#"):
            return ln.strip().split("\t")[-1]
    raise SystemExit("no JSESSIONID")

with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    ctx = b.new_context(viewport={"width": 1700, "height": 1050})
    ctx.add_cookies([{"name": "JSESSIONID", "value": jsid_from_cookie(),
                      "domain": "localhost", "path": "/rcpq"}])
    pg = ctx.new_page()
    def _rw(route):
        route.continue_(url=route.request.url.replace("/rcpq/pages/", "/rcpq/lemis/pages/"))
    ctx.route("**/rcpq/pages/**", _rw)
    pg.goto(BASE + "/rcpq/lemis/pages/td/a/e/tdae_cont.jsp", wait_until="load", timeout=45000)
    pg.wait_for_timeout(3500)
    pg.evaluate("(function(){try{form_aae019.setValue(''); form_atb912.setValue('4'); return 'ok'}catch(e){return 'THROW '+e.message.slice(0,50)}})()")
    pg.evaluate("(function(){try{var i=document.querySelectorAll('label'); for(var k=0;k<i.length;k++){if(i[k].textContent.indexOf('单位名称')>=0){var inp=i[k].parentElement.querySelector('input'); if(inp){inp.focus(); break}}} return 'nav'}catch(e){return 'ERR'}})()")
    pg.keyboard.type("对拍W4单位")
    pg.wait_for_timeout(400)
    pg.evaluate("(function(){try{btn_query.onClick(); return 'q'}catch(e){return 'ERR'}})()")
    pg.wait_for_timeout(4500)
    n = pg.evaluate("(function(){try{return String(getDS('tb91Store_grid').getRowSet().primary.length)}catch(e){return 'ERR'}})()")
    print("rows:", n)
    pg.locator("#grid_1 .u-grid-rowbar-choice input[type=radio]").first.check(timeout=6000)
    pg.wait_for_timeout(1200)
    r = pg.evaluate("(function(){try{doConfirm(); return 'called'}catch(e){return 'THROW '+e.message.slice(0,60)}})()")
    print("doConfirm:", r)
    dlg = None
    for _ in range(12):
        pg.wait_for_timeout(500)
        for fr in pg.frames:
            if "tdae_dialog_xqcl" in fr.url:
                dlg = fr
                break
        if dlg:
            break
    if dlg is None:
        print("NO DIALOG; frames:", [f.url[-50:] for f in pg.frames])
        sys.exit(1)
    pg.wait_for_timeout(3500)
    # 挂 message 捕获钩子
    dlg.evaluate("""(function(){try{
      window.__al = [];
      var _ma = window.MessageBox.alert;
      window.MessageBox.alert = function(o){ window.__al.push(String(o && (o.title || '') + '|' + (o.message || ''))); return _ma.call(window.MessageBox, o); };
      return 'hooked'}catch(e){return 'THROW '+e.message.slice(0,50)}})()""")
    # detailValidate 直接点名
    ws = dlg.evaluate("""(function(){try{
      var w = form_2.detailValidate();
      return JSON.stringify((w||[]).map(function(x){
        var nm='-'; try{nm=x.getBinding().name}catch(e){}
        var lb='-'; try{lb=getDSMetaData('tb90Store_xq',nm)['label']}catch(e){}
        var v='-'; try{v=String(x.getValue())}catch(e){}
        return nm+'['+lb+']=' + v; }))
      }catch(e){return 'THROW '+e.message.slice(0,70)}})()""")
    print("detailValidate:", ws[:600])
    ck = dlg.evaluate("(function(){try{btn_confirm.onClick(); return 'clicked'}catch(e){return 'THROW '+e.message.slice(0,60)}})()")
    pg.wait_for_timeout(1500)
    al = dlg.evaluate("(function(){try{return JSON.stringify(window.__al)}catch(e){return 'ERR'}})()")
    print("onClick:", ck, "| alerts:", al[:400])
    pg.screenshot(path="/home/ubuntu/github/rainbow-rcpq/work/ddcp257/o09_diag.png")
    print("DIAG DONE")
