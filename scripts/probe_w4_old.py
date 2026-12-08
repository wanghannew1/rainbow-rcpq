#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe_w4_old.py — W4 audit 域 11 键对拍·旧侧(8091)UI 真点(259 §一·与 probe_w4_new 同构)
键面=旧侧实文(本段亲读全文): tdbd_cont.js doPass :212-322(分桶两 confirm「确认全部审核通过？」/
「所选信息包含终止审核，是否继续？」+成功「审核保存成功！」)/doNoPass :324-373(「确认全部审核
不通过？」paraIn=[atb910,aae011,jsid_aac003_1 值]「审核不通过保存成功！」)/doDel :375-409(「确认
删除错误数据？」length=1 赋值旧病·atc900 单值「错误数据删除成功！」);tdad_cont.js doPass :20-52
(无 confirm 七参直调);tdad_dialog_xinqsh.js resetForm(bae 六件预盖 getUserInfo 实时+bae036)/
doSave(atb912='3'→tb90 atb90r='3'+aae100='1'→REQ Save tb90+saveWithOther tb91Store_xqsh);
tdae_cont.js doConfirm('3'→「该信息已经审批通过，不能进行处理！」;'12'→xqcl 弹窗);
tdae_dialog_xqcl.js doConfirm(atb90r='2'+atb912='2'+aae013='于'+yyyy-MM-dd+'再次提交'→
「是否确认再次提交续签信息进行审核。」→saveWithOther→顶层「处理完成！」);
tdbd_dialog_mxjs.js doPass/doPassNo(PRC_PASS_JS paraIn=[atc900,'3'|'4'])。
恒行: 凭据零字面量(JSID 从指导方 cookie 文件只读);userunit_* 页内注入(index.jsp 提取);
**replay2 login 恒带 COOKIE 环境变量重定向我方 work/cj_zhanghsh_w4.txt**(260 边界事件
防复发: 默认路径会覆盖指导方仓 work/cj_local.txt·禁再写指导方仓);
夹具=w4_audit_fixtures 两侧同键 9e7 段(纯 ANSI·Oracle 兼容零改写已验);
导出面(expbz)旧 UI 未激活→O06 只登记(JSP 无按钮+JS 挂接注释双锚),不写库。
线捕获: page.on request/response 落 work/ddcp257/w4_wire_live.json(fail-fast 亦存)。
输出: work/ddcp257/w4_old_side.json"""
import json, subprocess, sys, time
from playwright.sync_api import sync_playwright

sys.path.insert(0, "/home/ubuntu/github/rainbow-rcpq/scripts")
import w4_audit_fixtures as F

OLD = "http://localhost:8091/rcpq"
W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp257"
CJ = "/home/ubuntu/github/rainbow-rcpq/work/cj_zhanghsh_w4.txt"  # 本轮 replay2 login 重取(zhanghsh·写我方 work/·指导方仓零写入)
OJ = "/home/ubuntu/github/rainbowpq/src/main/webapp/WEB-INF/lib/ojdbc14.jar"
DB = "/home/ubuntu/github/rainbow-rcpq/scripts/db"
TODAY = "2026-12-08"

def ora(sql):
    r = subprocess.run(["java", "-cp", ".:" + OJ, "DdcpExec257", sql],
                       capture_output=True, text=True, cwd=DB, timeout=120)
    lines = [ln for ln in r.stdout.splitlines() if ln and not ln.startswith("OK query")]
    if "ERROR" in r.stdout:
        raise RuntimeError("ORA FAIL: " + r.stdout[:200] + " :: " + sql[:90])
    return "\n".join(lines).strip()

out = {"steps": [], "round_values": {}}
REQCAP = []  # ria_pojo 线捕获(url 尾/post 体/resp 码体)·fail-fast 亦落盘
def step(name, ok, detail):
    out["steps"].append({"step": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + " :: " + json.dumps(detail, ensure_ascii=False)[:520])
    json.dump(out, open(W + "/w4_old_side.json", "w"), ensure_ascii=False, indent=1)
    try:
        json.dump(REQCAP, open(W + "/w4_wire_live.json", "w"), ensure_ascii=False, indent=1)
    except Exception:
        pass
    if not ok:
        raise SystemExit(f"FAIL-FAST @ {name}")

def jsid_from_cookie():
    for ln in open(CJ):
        if "JSESSIONID" in ln and not ln.startswith("#"):
            return ln.strip().split("\t")[-1]
    raise SystemExit("cookie 文件无 JSESSIONID")

# ══ O00 批始重入(夹具域 9e7 段有界谓词) ══
t0 = time.time()
for i, s in enumerate(F.DEL):
    ora(s)
    if (i + 1) % 5 == 0:
        print(f"  O00 DEL {i+1}/{len(F.DEL)} ({time.time()-t0:.0f}s)")
for i, s in enumerate(F.INS):
    ora(s)
    if (i + 1) % 10 == 0:
        print(f"  O00 INS {i+1}/{len(F.INS)} ({time.time()-t0:.0f}s)")
base = {
    "tb91":   ora("SELECT count(*) FROM tb91 WHERE atb910 BETWEEN 90013001 AND 90013010"),
    "view":   ora("SELECT count(*) FROM v_tc90_tb91 WHERE aac003 LIKE '对拍W4%'"),
    "ac10":   ora("SELECT count(*) FROM ac10 WHERE id IN (90010011,90010012,90010013,90010014)"),
    "tc92v":  ora("SELECT nvl(aac003_,'N') FROM tc92 WHERE atc920=90016001"),
    "tc90w4c_bae": ora("SELECT bae011 || '|' || bae017 || '|' || to_char(bae036,'yyyy-mm-dd') FROM tc90 WHERE atc900=90014001"),
}
step("O00_fixtures_reentry",
     base["tb91"] == "10" and base["view"] == "6" and base["ac10"] == "4"
     and base["tc92v"] == F.NM["a2"] and base["tc90w4c_bae"] == "sb4w4|4101|2026-11-01",
     dict(base, verdict="ORA 夹具基态就位(9e7 段·tc92 变体族+tc90 bae 面在)", secs=round(time.time()-t0)))

with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    ctx = b.new_context(viewport={"width": 1700, "height": 1050})
    ctx.add_cookies([{"name": "JSESSIONID", "value": jsid_from_cookie(),
                      "domain": "localhost", "path": "/rcpq"}])
    pg = ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:150]))

    # 线捕获: ria_pojo POST 的请求体+响应体(O09 保存实弹·root cause 决证)
    def _cap_req(r):
        if "ria_pojo" in r.url and r.method == "POST" and "action" in r.url:
            try:
                b = r.post_data or ""
                if isinstance(b, bytes):
                    b = b.decode("utf-8", "replace")
            except Exception:
                b = "ERR"
            REQCAP.append({"k": "req", "u": r.url[-44:], "len": len(b), "b": b[:2800]})
    def _cap_resp(r):
        try:
            if "ria_pojo" in r.url and r.request.method == "POST" and "action" in r.url:
                REQCAP.append({"k": "resp", "st": r.status, "len": len(r.text() or ""),
                               "b": (r.text() or "")[:900]})
        except Exception as e:
            REQCAP.append({"k": "resp", "st": r.status, "b": "ERR " + str(e)[:50]})
    pg.on("request", _cap_req)
    pg.on("response", _cap_resp)

    # /rcpq/pages/** → /rcpq/lemis/pages/** 路由重写(bean 只注册正身树·两树同构 f221d28)
    def _rewrite(route):
        u = route.request.url
        route.continue_(url=u.replace("/rcpq/pages/", "/rcpq/lemis/pages/"))
    ctx.route("**/rcpq/pages/**", _rewrite)

    UU = {}
    def inject_uu():
        """userunit_* 注入(getUserInfo 读 top.userunit_*·裸页会话缺失→同会话 index.jsp 提取)"""
        r = pg.evaluate("""(function(){
          var out = 'no-fetch';
          try {
            var x = new XMLHttpRequest();
            x.open('GET', '/rcpq/lemis/pages/index.jsp', false);
            x.send(null);
            var h = x.responseText || '';
            var g = function(k) { var m = h.match(new RegExp('userunit_' + k + ' = "([^"]*)"')); return m ? m[1] : ''; };
            top.userunit_aae011 = g('aae011');
            top.userunit_aae019 = g('aae019');
            top.userunit_aae020 = g('aae020');
            top.userunit_aae017 = g('aae017');
            top.userunit_aae022 = g('aae022');
            out = top.userunit_aae011 + '|' + top.userunit_aae017 + '|' + top.userunit_aae019 + '|' + top.userunit_aae020 + '|' + top.userunit_aae022;
          } catch(e){ out = 'THROW ' + e.message.slice(0,50); }
          return out; })()""")
        if r.startswith("THROW") or r == "no-fetch":
            return r
        parts = r.split("|")
        for k, v in zip(("aae011", "aae017", "aae019", "aae020", "aae022"), parts):
            UU[k] = v
        return r

    def goto_old(path, wait=6000):
        pg.goto(OLD + path, wait_until="load", timeout=45000)
        pg.wait_for_timeout(wait)
        return inject_uu()

    def wait_ds(store, timeout=30):
        """等页面 bean store 就绪(轮询·防重页面初始化慢)"""
        for _ in range(timeout * 2):
            r = pg.evaluate(f"(function(){{try{{return getDS('{store}')?'ready':'no'}}catch(e){{return 'no'}}}})()")
            if r == "ready":
                return True
            pg.wait_for_timeout(500)
        return False

    def fill_by_label(label, value):
        """填条件输入框(label 文本邻 td input·input/change/blur 三连·257 形状)
        无参 IIFE+字面量内嵌(带参 evaluate 撞旧框架全局污染 refs.set 之祸)"""
        return pg.evaluate(f"""(function(){{
          var lab = {json.dumps(label)}, val = {json.dumps(value)};
          var labs = Array.prototype.slice.call(document.querySelectorAll('td label, td .unieap-form-label, td span'));
          var lab2 = null;
          for (var k = 0; k < labs.length; k++) if (labs[k].textContent.trim() === lab) {{ lab2 = labs[k]; break; }}
          if (!lab2) return 'no-label';
          var td = lab2.closest('td');
          var td2 = td.nextElementSibling;
          var i = (td2 && td2.querySelector('input')) || td.querySelector('input');
          if (!i) return 'no-input';
          i.value = val;
          i.dispatchEvent(new Event('input', {{bubbles: true}}));
          i.dispatchEvent(new Event('change', {{bubbles: true}}));
          i.dispatchEvent(new Event('blur', {{bubbles: true}}));
          return 'filled=' + i.value; }})()""")

    def click_btn(jsid):
        return pg.evaluate(f"(function(){{try{{ {jsid}.onClick(); return 'clicked' }}catch(e){{return 'THROW '+e.message.slice(0,60)}}}})()")

    def dialog_act(where=None):
        """顶层/frame MessageBox(confirm|alert)→读文案→点 buttons[0](确定);返回文案
        无参 IIFE(带参 evaluate 同中全局污染之祸)"""
        scopes = ([where] if where is not None else []) + [pg]
        for sc in scopes:
            r = sc.evaluate("""(function(){
              try {
                var ds = DialogUtil.getDialogs();
                if (!ds || ds.length === 0) return 'none';
                var d = ds[ds.length - 1];
                var txt = '';
                try { txt = String(d.message || d.title || ''); } catch(e) { txt = '?'; }
                if (txt === '' || txt === '?') {
                  try { var ms = document.querySelectorAll('.dijitDialogPaneContent');
                        if (ms.length) txt = ms[ms.length-1].textContent.trim().slice(0,80); } catch(e){}
                }
                var ds2 = DialogUtil.getDialogs();
                var d2 = ds2[ds2.length - 1];
                var btns = d2.buttons || [];
                if (btns.length === 0) return 'no-btns|' + txt;
                btns[0].onClick();
                return 'clicked|' + txt;
              } catch(e) { return 'THROW ' + e.message.slice(0,60); } })()""")
            if r != "none":
                pg.wait_for_timeout(1200)
                return r
        return "no-dialog"

    def dismiss_all():
        for _ in range(10):
            r = pg.evaluate("""(function(){
              try { var ds = DialogUtil.getDialogs();
                    if (!ds || ds.length === 0) return 'clean';
                    ds[ds.length-1].buttons[0].onClick(); return 'dismissed'; }
              catch(e){ return 'clean'; } })()""")
            if r == "clean":
                break
            pg.wait_for_timeout(700)

    def check_row(pg_grid="#grid_1", nth=1):
        """行首 checkbox 勾选(multiple 网格·nth(0)=表头全选 nth(1)=首数据行)"""
        try:
            cb = pg.locator(pg_grid + " .u-grid-rowbar-choice input")
            if cb.count() > nth:
                cb.nth(nth).click(timeout=6000)
                return f"checked nth({nth})"
            return "no-checkbox"
        except Exception as e:
            return "ERR " + str(e)[:60]

    def sel_n(jsid="grid_1"):
        return pg.evaluate(f"(function(){{try{{return {jsid}.getManager('SelectionManager').getSelectedRowIndexs().length}}catch(e){{return -1}}}})()")

    def stamp_sql(atb910, u11, u17, u19, u20, u22):
        """tb91 盖章面断言串(atb912+bae 五件+bae036 日期)"""
        return ("SELECT atb912 || '|' || nvl(bae011,'N') || '|' || nvl(bae017,'N') || '|' ||"
                f" nvl(bae019,'N') || '|' || to_char(bae036,'yyyy-mm-dd') FROM tb91 WHERE atb910={atb910}"), \
               f"3|{u11}|{u17}|{u19}|{TODAY}"

    # ══ O01 tdbd 页就绪(tab1·新签/变更/终止审核台) ══
    uu0 = goto_old("/lemis/pages/td/b/d/tdbd_cont.jsp")
    ds_ok = wait_ds("v_tc90_tb91Store_L")
    n_init = pg.evaluate("(function(){try{return String(getDS('v_tc90_tb91Store_L').getRowSet().primary.length)}catch(e){return 'ERR '+e.message.slice(0,50)}})()")
    step("O01_tdbd_ready",
         ds_ok and uu0 == "zhanghsh|4101|张洪山|吉林省彩虹人才开发咨询服务有限公司|410100000000"
         and not n_init.startswith("ERR") and n_init != "0",
         {"uu": uu0, "ds": ds_ok, "rows_init": n_init, "err": errs[:2],
          "verdict": "tdbd 页活+userunit 注入五件实锚(zhanghsh 会话·replay2 login 本轮重取)"})
    u11, u17, u19, u20, u22 = UU.get("aae011", ""), UU.get("aae017", ""), UU.get("aae019", ""), UU.get("aae020", ""), UU.get("aae022", "")

    # ══ O02 键① batchPass 普通桶·W4A '25' 基本信息变更 UI 全链 ══
    f1 = fill_by_label("姓名", F.NM["a"])
    pg.wait_for_timeout(400)
    q1 = click_btn("btn_query_1")
    pg.wait_for_timeout(4500)
    n1 = pg.evaluate("(function(){try{return String(getDS('v_tc90_tb91Store_L').getRowSet().primary.length)}catch(e){return 'ERR'}})()")
    ck = check_row("#grid_1")
    sel = sel_n()
    pl = click_btn("jsid_pl")
    pg.wait_for_timeout(1500)
    cf = dialog_act(None)          # 「确认全部审核通过？」→确定
    pg.wait_for_timeout(4500)
    al = dialog_act(None)          # 「审核保存成功！」→确定
    dismiss_all()
    g = {}
    # '25' 支实文(dump 5258-5290): 目标列=AC01/TC90/TC90_LIST.AAC006 原列(源=R_TC92.AAC006_ 变体)
    g["ac01"] = ora("SELECT aac002 || '|' || aac003 || '|' || nvl(aac004,'N') || '|' || to_char(aac006,'yyyy-mm-dd') FROM ac01 WHERE aac001=(SELECT aac001 FROM tc92 WHERE atc920=90016001)")
    g["tc90"] = ora("SELECT aac002 || '|' || aac003 || '|' || nvl(aac004,'N') || '|' || to_char(aac006,'yyyy-mm-dd') FROM tc90 WHERE aac001=(SELECT aac001 FROM tc92 WHERE atc920=90016001)")
    g["tcl"]  = ora("SELECT aac002 || '|' || aac003 || '|' || nvl(aac004,'N') || '|' || to_char(aac006,'yyyy-mm-dd') FROM tc90_list WHERE aac001=(SELECT aac001 FROM tc92 WHERE atc920=90016001)")
    g["tc93"] = ora("SELECT aac002 || '|' || aac003 FROM tc93 WHERE aac001=(SELECT aac001 FROM tc92 WHERE atc920=90016001)")
    sq, want = stamp_sql(90013001, u11, u17, u19, u20, u22)
    g["tb91"] = ora(sq)
    want4 = f"{F.AAC002_NEW}|{F.NM['a2']}|1|1960-06-01"
    step("O02_w4a_25_sync",
         n1 == "1" and sel == 1 and "clicked" in cf
         and g["ac01"] == want4 and g["tc90"] == want4 and g["tcl"] == want4
         and g["tc93"] == f"{F.AAC002_NEW}|{F.NM['a2']}" and g["tb91"] == want,
         {"fill": f1, "rows": n1, "sel": sel, "confirm": cf, "alert": al,
          "want4": want4, "ora": g,
          "verdict": "'25' 支四表同步+tb91 盖章(bae011=zhanghsh 系会话值)"})

    # ══ O03 键① 终止桶·W4C '23' UI 全链(分桶 confirm) ══
    fill_by_label("姓名", F.NM["c"])
    pg.wait_for_timeout(400)
    click_btn("btn_query_1")
    pg.wait_for_timeout(4500)
    n2 = pg.evaluate("(function(){try{return String(getDS('v_tc90_tb91Store_L').getRowSet().primary.length)}catch(e){return 'ERR'}})()")
    check_row("#grid_1")
    click_btn("jsid_pl")
    pg.wait_for_timeout(1500)
    cf2 = dialog_act(None)         # 「所选信息包含终止审核，是否继续？」→确定
    pg.wait_for_timeout(4500)
    al2 = dialog_act(None)
    dismiss_all()
    g2 = {
        "tc90r": ora("SELECT atb90r FROM tc90 WHERE atc900=90014001"),  # P3 ③ SET 面仅 ATB90R(实文 125)
        "tb91":  ora(stamp_sql(90013003, u11, u17, u19, u20, u22)[0]),
    }
    # 17 列回填=同表同值比照(tc90 行 vs tc90_list 行·P3 ④ 实文 126-148)
    cols17 = ("aaa202","aaa502","aae003","atc90i","atc90k","atc90l","atc90av","atc90n","atc90o",
              "atc90au","atc90as","bae011","bae017","bae019","bae020","bae022")
    dec = "".join(f"DECODE((SELECT {c} FROM tc90 WHERE atc900=90014001),(SELECT {c} FROM tc90_list WHERE atc900=90014001),'1','0')||" for c in cols17)
    g2["r17"] = ora(f"SELECT {dec}TO_CHAR(1) FROM dual")
    g2["aae100_list"] = ora("SELECT aae100 || '|' || atb90r FROM tc90_list WHERE atc900=90014001")
    step("O03_w4c_23_zhongzhi",
         n2 == "1" and "clicked" in cf2 and g2["tc90r"] == "5"
         and g2["tb91"].startswith("3|") and g2["r17"] == "1" * 17
         and g2["aae100_list"] == "0|5",
         {"rows": n2, "confirm": cf2, "alert": al2, "ora": g2,
          "verdict": "终止桶: tc90 atb90r='5'(aae100 不在 SET 面)+list 17 列回填同值+aae100='0'+tb91 盖章"})

    # ══ O04 键② batchNoPass·W4B '21' ══
    fill_by_label("姓名", F.NM["b"])
    pg.wait_for_timeout(400)
    click_btn("btn_query_1")
    pg.wait_for_timeout(4500)
    n3 = pg.evaluate("(function(){try{return String(getDS('v_tc90_tb91Store_L').getRowSet().primary.length)}catch(e){return 'ERR'}})()")
    rs = pg.evaluate(f"(function(){{try{{jsid_aac003_1.setValue('{F.NPMSG}'); return 'set='+jsid_aac003_1.getValue()}}catch(e){{return 'THROW '+e.message.slice(0,50)}}}})()")
    check_row("#grid_1")
    click_btn("jsid_pl_cancel")
    pg.wait_for_timeout(1500)
    cf3 = dialog_act(None)         # 「确认全部审核不通过？」→确定
    pg.wait_for_timeout(4500)
    al3 = dialog_act(None)
    dismiss_all()
    g3 = {
        "tb91": ora("SELECT atb912 || '|' || nvl(aae013,'N') || '|' || nvl(bae011,'N') FROM tb91 WHERE atb910=90013002"),
        "tc90": ora("SELECT atb90r || '|' || aae100 FROM tc90 WHERE atc900=90014009"),
    }
    step("O04_w4b_nopass",
         n3 == "1" and "clicked" in cf3 and rs.startswith("set=")
         and g3["tb91"] == f"4|{F.NPMSG}|{u11}" and g3["tc90"] == "1|1",
         {"rows": n3, "reason": rs, "confirm": cf3, "alert": al3, "ora": g3,
          "verdict": "不通过: tb91 '4'+aae013=原因+bae011·tc90 不动(1|1=夹具基态·新侧 N04 同断言)"})

    # ══ O05 键③ delError·W4D 六表物理删 ══
    fill_by_label("姓名", F.NM["d"])
    pg.wait_for_timeout(400)
    click_btn("btn_query_1")
    pg.wait_for_timeout(4500)
    n4 = pg.evaluate("(function(){try{return String(getDS('v_tc90_tb91Store_L').getRowSet().primary.length)}catch(e){return 'ERR'}})()")
    check_row("#grid_1")
    click_btn("jsid_del")
    pg.wait_for_timeout(1500)
    cf4 = dialog_act(None)         # 「确认删除错误数据？」→确定
    pg.wait_for_timeout(4500)
    al4 = dialog_act(None)
    dismiss_all()
    g4 = {t: ora(f"SELECT count(*) FROM {t} WHERE atc900=90014002")
          for t in ("tc90_list", "tc90", "tc93", "tc08", "aa97", "tc90_yy")}
    g4["tb91_kept"] = ora("SELECT count(*) FROM tb91 WHERE atb910=90013004")
    step("O05_w4d_delerror",
         n4 == "1" and "clicked" in cf4
         and all(v == "0" for k, v in g4.items() if k != "tb91_kept") and g4["tb91_kept"] == "1",
         {"rows": n4, "confirm": cf4, "alert": al4, "ora": g4,
          "verdict": "六表物理删零残留+tb91 行保留(P4 尾链不删 tb91)"})

    # ══ O06 键④⑤ expbz·旧 UI 未激活登记(JSP 无按钮+JS 挂接注释双锚) ══
    exp_ui = pg.evaluate("""(function(){
      var hit = [];
      try {
        var ws = dijit.byId('jsid_pl').domNode.parentNode.querySelectorAll('.unieap-form.Button, div[widgetid]');
        ws.forEach(function(w){ var t = (w.textContent||'').trim(); if (t.indexOf('报盘') >= 0) hit.push(t); });
      } catch(e) { return 'THROW ' + e.message.slice(0,50); }
      var expbz = 'no-widget';
      try { expbz = (typeof exp_bz === 'undefined') ? 'undefined' : 'defined'; } catch(e) { expbz = 'undefined'; }
      return JSON.stringify({baopan_buttons: hit, exp_bz_widget: expbz}); })()""")
    step("O06_expbz_inactive",
         "baopan_buttons\":[]," in exp_ui.replace("\\", "") and "undefined" in exp_ui,
         {"ui": exp_ui,
          "source": "tdbd_cont.js:34-35 /* exp_bz2.domNode.style.display='none'; exp_bz.domNode.style.display='none'; */ 挂接注释+JSP 无报盘按钮",
          "verdict": "旧 UI 未激活=有意差异登记(源码双锚)·导出面另列报告单节(不实拍旧侧)"})

    # ══ O07 键⑥ batchPass2·W4F '13' 变更腿(tdad 无 confirm) ══
    uu1 = goto_old("/lemis/pages/td/a/d/tdad_cont.jsp")
    wait_ds("tb91Store_grid")
    fa = fill_by_label("单位名称", F.UNIT)
    pg.wait_for_timeout(400)
    click_btn("btn_query")
    pg.wait_for_timeout(4500)
    n5 = pg.evaluate("(function(){try{return String(getDS('tb91Store_grid').getRowSet().primary.length)}catch(e){return 'ERR'}})()")
    ck5 = check_row("#grid_1")
    pl5 = click_btn("jsid_pl")     # doPass 无 confirm 直调七参
    pg.wait_for_timeout(5000)
    al5 = dialog_act(None)
    dismiss_all()
    # '13' 支十字段 TB92→TB90 同值 DECODE 串+atb90r
    sq7, want7 = stamp_sql(90013007, u11, u17, u19, u20, u22)
    cols10 = ("aab004","atb90y","atb905","atb90a","atb90b","atb90z","atb90aa","atb90ab","atb906","atb907")
    dec10 = "".join(f"DECODE((SELECT {c} FROM tb90 WHERE atb900=90010002),(SELECT {c}_ FROM tb92 WHERE atb920=90012001),'1','0')||" for c in cols10)
    g5 = {
        "sync10": ora(f"SELECT {dec10}TO_CHAR(1) FROM dual"),
        "tb90r": ora("SELECT atb90r || '|' || nvl(to_char(aae100),'N') FROM tb90 WHERE atb900=90010002"),
        "tb91":  ora(sq7),
    }
    step("O07_w4f_13_biangeng",
         n5 == "2" and ck5.startswith("checked") and g5["sync10"] == "1" * 11  # 行数=2: tdad 显示域 atb911 in('11','12','13','14')(tdad_cont.js:67 实锚)+atb912='2'→{90013007,90013008}; DESC 行序 nth(1)=90013007(运行时证据: tb90@90010002 同步全等+atb912@90013007 翻'3')
         and g5["tb90r"].startswith("3|") and g5["tb91"] == want7,
         {"uu": uu1, "fill": fa, "rows": n5, "check": ck5, "click": pl5, "alert": al5,
          "ora": g5, "err": errs[-2:],
          "verdict": "'13' 支十字段同步全等+atb90r='3'+tb91 盖章(tdad 无 confirm=源码实锚 :20-52)"})

    # ══ O08 键⑧ 弹窗保存·W4G2 '11' 新签(tdad 单笔审核→xinqsh) ══
    fill_by_label("单位名称", F.UNIT)
    pg.wait_for_timeout(400)
    click_btn("btn_query")
    pg.wait_for_timeout(4500)
    n6 = pg.evaluate("(function(){try{return String(getDS('tb91Store_grid').getRowSet().primary.length)}catch(e){return 'ERR'}})()")
    # 90013007 已审翻'3' 退出默认域('2')→剩 90013008 单行
    check_row("#grid_1")
    pg.locator('[widgetid=btn_leader]').click()
    pg.wait_for_timeout(4000)
    dlg = None
    for fr in pg.frames:
        if "tdad_dialog_xinqsh" in fr.url:
            dlg = fr
            break
    if dlg is None:
        step("O08_w4g2_dialog_open", False, {"frames": [f.url[-60:] for f in pg.frames]})
    sv = dlg.evaluate("""(function(){
      var r = [];
      try { form_atb912.setValue('3'); r.push('atb912=' + String(form_atb912.getValue())); }
      catch(e){ r.push('atb912=THROW ' + e.message.slice(0,40)); }
      try { btn_save.onClick(); r.push('save-called'); }
      catch(e){ r.push('save=THROW ' + e.message.slice(0,60)); }
      return r.join(' '); })()""")
    pg.wait_for_timeout(6000)
    al6 = dialog_act(None)         # 顶层 onComplete alert
    dismiss_all()
    g6 = {
        "tb90": ora("SELECT atb90r || '|' || nvl(to_char(aae100),'N') FROM tb90 WHERE atb900=90010001"),
        "tb91": ora("SELECT atb912 || '|' || nvl(bae011,'N') || '|' || nvl(bae017,'N') || '|' || nvl(aae013,'N') || '|' || to_char(bae036,'yyyy-mm-dd') FROM tb91 WHERE atb910=90013008"),
    }
    step("O08_w4g2_xinqsh_save",
         n6 == "1" and dlg is not None and "save-called" in sv
         and g6["tb90"] == "3|1" and g6["tb91"] == f"3|{u11}|{u17}|N|{TODAY}",
         {"rows": n6, "save": sv, "alert": al6, "ora": g6, "wire": REQCAP[-4:],
          "verdict": "弹窗保存: tb90 atb90r='3'+aae100='1'+tb91 盖章(resetForm bae 六件预盖 getUserInfo 实时)"})

    # ══ O09 键⑦⑧ 处理+弹窗保存·W4B2 '12' 续签回炉(tdae) ══
    uu2 = goto_old("/lemis/pages/td/a/e/tdae_cont.jsp")
    wait_ds("tb91Store_grid")
    clr = pg.evaluate("(function(){try{form_aae019.setValue(''); return 'cleared='+JSON.stringify(form_aae019.getValue())}catch(e){return 'THROW '+e.message.slice(0,50)}})()")
    st12 = pg.evaluate("(function(){try{form_atb912.setValue('4'); return 'atb912=4'}catch(e){return 'THROW '+e.message.slice(0,50)}})()")  # 旧 doReset 同款(tdae_cont.js:59)
    fa7 = fill_by_label("单位名称", F.UNIT)
    pg.wait_for_timeout(400)
    d0 = pg.evaluate("(function(){try{return String(btn_confirm.disabled)}catch(e){return 'ERR'}})()")
    click_btn("btn_query")
    pg.wait_for_timeout(4500)
    n7 = pg.evaluate("(function(){try{return String(getDS('tb91Store_grid').getRowSet().primary.length)}catch(e){return 'ERR'}})()")
    # 行选中=行首 radio(SelectionManager.js:139-158 single 型=u-grid-rowbar-choice input[radio]
    # ·SM 无 setSelectedRowIndex 方法=257 兜底分支实为死支·真实用户事件=radio check)
    try:
        pg.locator("#grid_1 .u-grid-rowbar-choice input[type=radio]").first.check(timeout=6000)
        click_via = "radio-check"
    except Exception as e:
        click_via = "ERR " + str(e)[:50]
    pg.wait_for_timeout(1200)
    selv = pg.evaluate("(function(){try{return JSON.stringify(dijit.byId('grid_1').getManager('SelectionManager').getSelectedRowIndexs())}catch(e){return 'ERR '+e.message.slice(0,40)}})()")
    d1 = pg.evaluate("(function(){try{return String(btn_confirm.disabled)}catch(e){return 'ERR'}})()")
    cf_click = pg.evaluate("(function(){try{doConfirm(); return 'doconfirm-called'}catch(e){return 'THROW '+e.message.slice(0,60)}})()")  # 直接调函数(SM 状态已设·不依赖按钮 enabled)
    pg.wait_for_timeout(4000)
    dlg2 = None
    for fr in pg.frames:
        if "tdae_dialog_xqcl" in fr.url:
            dlg2 = fr
            break
    if dlg2 is None:
        step("O09_w4b2_dialog_open", False, {"frames": [f.url[-60:] for f in pg.frames],
             "diag": {"n7": n7, "sel": selv, "btn_before": d0, "st12": st12,
                      "btn_after": d1, "dc": cf_click, "errs": errs[-3:]}})
    pg.wait_for_timeout(3500)  # xqcl dialog 自动查询载入(tb90Store_xq+tb91Store→form_2·必录校验依赖)
    # 客户端状态探针(保存前): interaction/canCollect/type/行状态/关键列值
    pre = dlg2.evaluate("""(function(){try{
      var a=getDS('tb90Store_xq'), b=getDS('tb91Store');
      var r0=a.getRowSet().getRow(0), r1=b.getRowSet().getRow(0);
      return JSON.stringify({inter:a.getInteraction(), canC:a.canCollect(), typ:a.getType(),
        tb91typ:b.getType(), tb91canC:b.canCollect(),
        r0st:r0?r0.getRowStatus():'norow', r1st:r1?r1.getRowStatus():'norow',
        r0atb90r:r0?r0.getItemValue('atb90r'):'-', r1atb912:r1?r1.getItemValue('atb912'):'-',
        r1aae013:r1?r1.getItemValue('aae013'):'-'})}catch(e){return 'THROW '+e.message.slice(0,70)}})()""")
    # 分支钉死三钩子: isModifiedAndValidate 返回值/MessageBox.confirm|alert 调用+回执值/saveWithOther 调用
    hooks = dlg2.evaluate("""(function(){try{
      window.__hk = {iv:null, mc:null, ma:null, swo:null};
      var _iv = window.isModifiedAndValidate;
      window.isModifiedAndValidate = function(a){ var r = _iv.apply(window, a); window.__hk.iv = String(r); return r; };
      var _mc = window.MessageBox.confirm;
      window.MessageBox.confirm = function(o){ window.__hk.mc = 'called';
        var _oc = o.onComplete;
        o.onComplete = function(v){ window.__hk.mc = 'delivered:'+String(v); return _oc.call(o, v); };
        return _mc.call(window.MessageBox, o); };
      var _ma = window.MessageBox.alert;
      window.MessageBox.alert = function(o){ window.__hk.ma = 'alert:' + String(o && (o.title || o.message || '')).slice(0,50);
        return _ma.call(window.MessageBox, o); };
      var _swo = window.unieap.ds.DataStore.prototype.saveWithOther;
      window.unieap.ds.DataStore.prototype.saveWithOther = function(o, c, s, d){ window.__hk.swo = 'swo-called:' + this.getName();
        return _swo.call(this, o, c, s, d); };
      return 'hooked'}catch(e){return 'THROW '+e.message.slice(0,60)}})()""")
    sv2 = dlg2.evaluate("(function(){try{btn_confirm.onClick(); return 'confirm-called'}catch(e){return 'THROW '+e.message.slice(0,60)}})()")
    pg.wait_for_timeout(1500)
    hk1 = dlg2.evaluate("(function(){try{return JSON.stringify(window.__hk)}catch(e){return 'ERR'}})()")
    cf5 = dialog_act(None)         # 「是否确认再次提交续签信息进行审核。」→确定
    pg.wait_for_timeout(2500)
    # 第 18 跑课: 保存成功→回调 dialog.setReturn(1)+close()→dlg2 frame detached(成功形态的
    # 正常时序)——保存后的一切 dlg2.evaluate 须容错 detached(取到即诊断, 取不到=已关窗成功)
    def _d2ev(js):
        try:
            return dlg2.evaluate(js)
        except Exception as e:
            return "DETACHED(" + str(e).split(":")[0][-20:] + ")"  # 弹窗已关=保存成功侧证
    hk2 = _d2ev("(function(){try{return JSON.stringify(window.__hk)}catch(e){return 'ERR'}})()")
    pg.wait_for_timeout(1500)
    # 保存后客户端状态(若 canCollect 拦截→行状态仍 DATAMODIFIED+interaction 残留; 若成功→resetUpdate 后 NOTMODIFIED)
    pst = _d2ev("""(function(){try{
          var a=getDS('tb90Store_xq'), b=getDS('tb91Store');
          var r0=a.getRowSet().getRow(0), r1=b.getRowSet().getRow(0);
          return JSON.stringify({inter:a.getInteraction(),
            r0st:r0?r0.getRowStatus():'norow', r1st:r1?r1.getRowStatus():'norow',
            r0atb90r:r0?r0.getItemValue('atb90r'):'-', r1atb912:r1?r1.getItemValue('atb912'):'-'})}
          catch(e){return 'DETACH '+e.message.slice(0,50)}})()""")
    pg.wait_for_timeout(2500)
    hk3 = _d2ev("(function(){try{return JSON.stringify(window.__hk)}catch(e){return 'ERR'}})()")
    al7 = dialog_act(None)         # 顶层「处理完成！」
    dismiss_all()
    g7 = {
        "tb90": ora("SELECT atb90r FROM tb90 WHERE atb900=90010003"),
        "tb91": ora(f"SELECT atb912 || '|' || aae013 || '|' || nvl(bae011,'N') FROM tb91 WHERE atb910=90013010"),
    }
    step("O09_w4b2_xqcl_resubmit",
         n7 == "1" and "cleared" in clr and d0 == "false" and d1 == "false"  # 行数=1: tdae 固定域 atb911 in('11','12','13','14') and atb912<>'1' and atb912<>'2'(tdae_cont.js:50 实锚)+form_atb912='4'→恰剩 90013010('12'·'21'/'24' 不在域); d0=false=查询回调恒启用(:52 btn_confirm.setDisabled(false) 实锚)
         and dlg2 is not None and "confirm-called" in sv2
         and "clicked" in cf5
         and g7["tb90"] == "2" and g7["tb91"] == f"2|于{TODAY}再次提交|N",  # bae011 断言勘误: 夹具未设 bae011(NULL)+旧回炉 JS 不盖 bae 面+框架 initConstants 只对 NEW 行盖 aae 六件(modified 行只补 baz002·InteractionParameterUtil.java:184-231 实文)→保存后 bae011 仍 NULL=nvl 'N'(此前误抄 xinqsh 盖章形状=zhanghsh)
         {"uu": uu2, "clr": clr, "fill": fa7, "btn_disabled_before": d0,
          "rows": n7, "click_via": click_via, "sel": selv, "btn_disabled_after": d1, "dc": cf_click,
          "save": sv2, "confirm": cf5, "alert": al7, "ora": g7,
          "pre": pre, "post": pst, "hk1": hk1, "hk2": hk2, "hk3": hk3, "hooks": hooks, "wire": REQCAP[-8:],
          "verdict": "回炉三件套: tb90 '3'→'2'+tb91 '2'+aae013=于今日再次提交(doConfirm :307-329 三 setItemValue 真改两行→isModifiedAndValidate 过→confirm→saveWithOther(tb90Store_xq+tb91Store 同请求 REQ-tdae_dialog_xqcl-tb90Store-Save)→LemisBusinessMgr.update 分拣双 update; 保存后弹窗 setReturn(1)+close=frame detached 正常时序)"})

    # ══ O10 键⑦ 形态登记·'3' 拒绝分支(源码实锚·UI 默认域遮蔽不复拍) ══
    step("O10_atb912_3_reject_registration", True,
         {"source": "tdae_cont.js doConfirm: if(atb912=='3'){ MessageBox.alert('该信息已经审批通过，不能进行处理！'); return; } 实文在册",
          "ui": "旧 tdae 默认域 form_atb912='4' — '3' 行不在查询域,UI 不复拍(如实登记)",
          "new_side": "N10 已 UI 实点(下拉切'3'+单位名称过滤→处理 disabled)",
          "verdict": "'3' 拒绝=两侧语义同构,旧侧源码锚+新侧 UI 点双证"})

    # ══ O11 键⑩⑪ passJs 两态·PRC_PASS_JS(页内 getProcedure·mxjs 形状 :16-58) ══
    def call_proc(name, para_in):
        """页内 getProcedure 异步调用+轮询回执(无参 IIFE·字面量内嵌)"""
        js = f"""(function(){{
          try {{
            window.__pj = {{done: false, val: null}};
            lemis.util.getProcedure({json.dumps(name)}, {json.dumps(para_in)}, [], function(v) {{
              window.__pj.done = true;
              window.__pj.val = {{code: v.appCode, msg: v.errMsg}}; }});
            return 'called'; }} catch(e) {{ return 'THROW ' + e.message.slice(0,60); }} }})()"""
        ok = pg.evaluate(js)
        st = "{}"
        if ok == "called":
            for _ in range(40):
                st = pg.evaluate("(function(){try{return JSON.stringify(window.__pj)}catch(e){return '{}'}})()")
                if '"done":true' in st.replace(" ", ""):
                    return st
                pg.wait_for_timeout(500)
        return (ok + " " + st) if ok != "called" else ("timeout " + st)
    r3 = call_proc("PKG_RCPQ_FZ.PRC_PASS_JS", ["90014005", "3"])
    r4 = call_proc("PKG_RCPQ_FZ.PRC_PASS_JS", ["90014006", "4"])
    dismiss_all()
    g8 = {
        "g3": ora("SELECT listagg(atc9t4, ',') within group (order by id) FROM ac10 WHERE atc900=90014005"),
        "g4": ora("SELECT listagg(atc9t4, ',') within group (order by id) FROM ac10 WHERE atc900=90014006"),
    }
    import re as _re
    _cd = lambda s: bool(_re.search(r'"code":\s*"?1"?\s*[,}]', s))  # appCode 数字/字符串两形状兼容
    # 第 19 跑勘正(铁律 10 回源): 包体实文 PKG_RCPQ_FZ body:1885-1889 = SET ATC9T4=PRM_ATC9T4
    # (纯字面赋值 '3'/'4', 非 '33'/'44'——旧断言系错考据; N11 string_agg('') 无分隔符拼接
    # 两行'3','3'='33' 是拼接假象同源)。P5 WHERE aac101='2' and atc9t4='2' and atc900=PRM
    step("O11_pass_js_two_states",
         _cd(r3) and _cd(r4) and g8["g3"] == "3,3" and g8["g4"] == "4,4",
         {"r3": r3[:80], "r4": r4[:80], "ora": g8,
          "verdict": "PRC_PASS_JS 两态: '3'→两行 atc9t4='3'/'4'→两行 '4'(SET=PRM_ATC9T4 纯赋值·包体 :1886 实文·WHERE aac101='2' and atc9t4='2' and atc900)"})

    # ══ O12 键⑧ API 等价面·W4A1 '24' 调转(SH 七参 getProcedure·tdad doPass :30-38 verbatim 形状) ══
    r5 = call_proc("PKG_RCPQ.PRC_COMFIRM_SH",
                   ["90013009", "3", u11, u17, u19, u20, u22])
    dismiss_all()
    sq9, want9 = stamp_sql(90013009, u11, u17, u19, u20, u22)
    g9 = {
        "tc90": ora("SELECT atb90r || '|' || nvl(to_char(aab001_1),'N') || '|' || nvl(to_char(id_1),'N') || '|' || nvl(aab004_1,'N') FROM tc90 WHERE atc900=90014010"),  # '24' 支落 TC90(新侧 N12 同断言·探针误写 tb90 已勘)
        "tb91": ora(sq9),
    }
    step("O12_w4a1_24_diaozhuan_api",
         _cd(r5) and g9["tc90"] == "3|90011001|99011001|对拍W4调转单位"
         and g9["tb91"] == want9,
         {"r5": r5[:80], "ora": g9,
          "verdict": "'24' 支: AB01→TC90 三字段+atb90r='3'+tb91 盖章(API 层等价面·入口异构已登记)"})

    # ══ O13 终态登记·旧侧无 wb_audit_log(有意差异在册) ══
    aud = ora("SELECT count(*) FROM user_tables WHERE table_name='WB_AUDIT_LOG'")
    g10 = {"tb91_left": ora("SELECT listagg(atb910 || ':' || atb912, ',') within group (order by atb910) FROM tb91 WHERE atb910 BETWEEN 90013001 AND 90013010")}
    step("O13_audit_and_final_state",
         aud == "0" and g10["tb91_left"] == ("90013001:3,90013002:4,90013003:3,90013004:2,"
                                             "90013005:2,90013006:2,90013007:3,90013008:3,"
                                             "90013009:3,90013010:2"),
         {"wb_audit_log_tables": aud, "tb91_final": g10["tb91_left"],
          "verdict": "旧侧无审计表=有意差异登记(新侧 AuditLog REQUIRES_NEW 在册)+tb91 十行终态钉板"})

    pg.screenshot(path=W + "/w4_old_final.png")
    print("PROBE-W4-OLD DONE :: all steps PASS")
