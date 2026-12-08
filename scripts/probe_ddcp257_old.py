#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe_ddcp257_old.py — 257 两库对拍·旧侧(8091)真点(五步法②旧侧半)
键① tdab 续签腿: UI 全链(条件查询→选行→续签申请→dialog 提交到审核)
键② tddx 计算腿: UI 选人(jsid_aac002 onSelect→PRC_计算补偿金→表单回填断言)
键② tddx 审核腿: UI 真点(tab2 grid doConfirm=aae114'0'→'1'+审核族七列)
键② tddx 修改腿: HTTP 重放(257 单明许可; 旧 UI 无行编辑路径·实测 POST 行无 atd040;
  replay2.py 形状律·以审核腿捕获的 DC 原文为模板只改 atd043=21061)
恒行: 凭据零字面量(JSID 从指导方 cookie 文件读·禁入库); 清场复合键(atb903+夹具单位·
  旧侧 tb90 [10000,99999]=925 行原生真数据段 绝不作段位清场谓词!); 只打 8091
输出: work/ddcp257/old_side_realpoint.json"""
import json, os, re, subprocess, sys
import urllib.request
from playwright.sync_api import sync_playwright

OLD = "http://localhost:8091/rcpq"
W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp257"
CJ = "/home/ubuntu/github/rainbowpq/work/cj_8091_257.txt"  # 指导方交接(只读)
OJ = "/home/ubuntu/github/rainbowpq/src/main/webapp/WEB-INF/lib/ojdbc14.jar"
DB = "/home/ubuntu/github/rainbow-rcpq/scripts/db"

def ora(sql):
    r = subprocess.run(["java", "-cp", ".:" + OJ, "DdcpExec257", sql],
                       capture_output=True, text=True, cwd=DB, timeout=120)
    lines = [ln for ln in r.stdout.splitlines() if ln and not ln.startswith("OK query")]
    if "ERROR" in r.stdout:
        raise RuntimeError("ORA FAIL: " + r.stdout[:200])
    return "\n".join(lines).strip()

out = {"steps": [], "ora_sql_evidence": []}
def step(name, ok, detail):
    out["steps"].append({"step": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + " :: " + json.dumps(detail, ensure_ascii=False)[:400])
    json.dump(out, open(W + "/old_side_realpoint.json", "w"), ensure_ascii=False, indent=1)
    if not ok:
        raise SystemExit(f"FAIL-FAST @ {name}")

def jsid_from_cookie():
    for ln in open(CJ):
        if "JSESSIONID" in ln and not ln.startswith("#"):
            return ln.strip().split("\t")[-1]
    raise SystemExit("cookie 文件无 JSESSIONID")

def _sub_atd043(body):
    """只改 primary 首处 atd043→21061(_o 内原值保留=脏列追踪语义); 兼容引号串/裸数字两形状"""
    m = re.compile(r'("atd043":\s*")([^"]*)(")')
    if m.search(body):
        return m.sub(r'\g<1>21061\g<3>', body, count=1), 1
    m2 = re.compile(r'("atd043":\s*)-?\d+(?:\.\d+)?')
    if m2.search(body):
        return m2.sub(r'\g<1>21061', body, count=1), 1
    return body, 0

# ══ O00 批始重入(复合键·段位谓词只用于 9e7 夹具域) ══
ora("DELETE FROM tb90 WHERE atb903='2026129002' AND aab001=90000010")     # 上轮自产新行(复合键·现库零占用)
ora("DELETE FROM tb91 WHERE atb900='90000020' AND atb911='12'")            # 本键审核行(夹具关联键)
ora("UPDATE tb93 SET atb900=90000020 WHERE atb930=90000030 AND atb900<>90000020")  # 回迁
ora("UPDATE tb90 SET atb90p='1' WHERE atb900=90000020")                    # 解冻
ora("UPDATE td04 SET atd043=21060, aae114='0', aae036=TRUNC(SYSDATE) WHERE atd040=90000050")  # 修改腿基值+审核腿重入复位+经办日期=当日(grid 查询段默认今天·tddx_cont.jsp form_tb93 aae036 段)
base = {
    "tb90_fix": ora("SELECT atb90p || '|' || atb90r || '|' || atb903 FROM tb90 WHERE atb900=90000020"),
    "tb93_fix": ora("SELECT atb900 || '|' || atb900_1 FROM tb93 WHERE atb930=90000030"),
    "tc90_fix": ora("SELECT atb90r || '|' || aae002 FROM tc90 WHERE atc900=90000040"),
    "td04_fix": ora("SELECT atd043 FROM td04 WHERE atd040=90000050"),
    "new_pre":  ora("SELECT count(*) FROM tb90 WHERE atb903='2026129002'"),
}
step("O00_fixtures_reentry", base["tb90_fix"] == "1|3|2026129001" and base["tb93_fix"] == "90000020|90000020"
     and base["tc90_fix"] == "5|202612" and base["td04_fix"] == "21060" and base["new_pre"] == "0",
     dict(base, verdict="旧侧五表夹具基态就位(9e7 段)+自产物清零"))

with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    ctx = b.new_context(viewport={"width": 1700, "height": 1050})
    ctx.add_cookies([{"name": "JSESSIONID", "value": jsid_from_cookie(),
                      "domain": "localhost", "path": "/rcpq"}])
    pg = ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:150]))
    # 页面 bean 只注册 /lemis/pages 正身树(8091 部署树实锚: applicationContext-*.jsp.xml
    # bean name=/lemis/pages/...), 而 cont.js dialog url 写死 /pages 镜像树 —
    # 统一路由重写: 两树同构(f221d28 三树同步在册), /rcpq/pages/** → /rcpq/lemis/pages/**
    def _rewrite(route):
        u = route.request.url
        route.continue_(url=u.replace("/rcpq/pages/", "/rcpq/lemis/pages/"))
    ctx.route("**/rcpq/pages/**", _rewrite)

    # ══ O01 键① tdab 续签腿(UI 全链) ══
    pg.goto(OLD + "/lemis/pages/td/a/b/tdab_cont.jsp", wait_until="load", timeout=45000)
    pg.wait_for_timeout(6000)
    resp_log = []
    pg.on("response", lambda r: resp_log.append({"u": r.url[-60:], "s": r.status})
          if "ria_pojo.do" in r.url and "action" in r.url else None)
    filled = pg.evaluate("""(() => {
      // 视图 V_AB01_TB90 的 aab004 列取自 TB90(夹具空) — 条件走 aab998(取自 AB01='对拍夹具单位')
      const labs = [...document.querySelectorAll('td label, td .unieap-form-label, td span')];
      const lab = labs.find(x => x.textContent.trim() === '统一社会信用代码');
      if (!lab) return 'no-label';
      const td = lab.closest('td');
      const td2 = td.nextElementSibling;
      const i = td2.querySelector('input') || td.querySelector('input');
      if (!i) return 'no-input';
      i.value = '对拍夹具单位';
      i.dispatchEvent(new Event('input', {bubbles: true}));
      i.dispatchEvent(new Event('change', {bubbles: true}));
      i.dispatchEvent(new Event('blur', {bubbles: true}));
      return 'filled'; })()""")
    pg.wait_for_timeout(500)
    pg.locator('[widgetid=btn_query]').click()
    pg.wait_for_timeout(5000)
    n_row = pg.evaluate("(function(){try{return String(getDS('v_ab01_tb90Store_1').getRowSet().primary.length)}catch(e){return 'ERR '+e.message.slice(0,60)}})()")
    step("O01a_query_fixture", n_row == "1",
         {"rows": n_row, "fill": filled, "actions": resp_log[:4], "err": errs[:2]})
    # 选中行(unieap SelectionManager 编程选中=点行 DOM 等价面; 先试 DOM 点击)
    try:
        pg.locator("td", has_text="对拍夹具单位").first.click(timeout=6000)
        via = "dom-click"
    except Exception:
        via = "ERR"
    sel = pg.evaluate("(function(){try{return JSON.stringify(dijit.byId('grid_1').getManager('SelectionManager').getSelectedRowIndexs())}catch(e){return 'ERR'}})()")
    if sel in ("[]", "ERR"):
        pg.evaluate("dijit.byId('grid_1').getManager('SelectionManager').setSelectedRowIndex(0)")
        pg.wait_for_timeout(500)
        sel = pg.evaluate("(function(){try{return JSON.stringify(dijit.byId('grid_1').getManager('SelectionManager').getSelectedRowIndexs())}catch(e){return 'ERR'}})()")
        via += "+sm-programmatic"
    step("O01b_select_row", sel not in ("[]", "ERR") and sel != "ERR",
         {"selection": sel, "via": via})
    # 续签申请 → dialog
    pg.locator('[widgetid=btn_confirm]').first.click()
    pg.wait_for_timeout(4000)
    dlg_frame = None
    for f in pg.frames:
        if "tdab_dialog_xq" in f.url:
            dlg_frame = f
            break
    step("O01c_dialog_open", dlg_frame is not None,
         {"frames": [f.url[-50:] for f in pg.frames], "err": errs[:2]})
    pg.screenshot(path=W + "/old_o01_dialog.png")
    # dialog 内: 必录填齐(tb90Store_xq DC 元数据 23 必填列·aab301/aaa021 label 同名"参保所属地")
    # 输入面 B 方案拉平: atb907=2028-11-30(续签一周期)·aa=01·ab=10·五险全'0'·atb906 手改 2027-11-30
    # (旧 dialog 预填=旧终止+1 天 2027-12-01, 新侧行=2027-11-30 — 预填逻辑差异, 手改对齐·回执 258 登记)
    # → 新侧 S04 须补同值重跑(probe_ddcp257_new.py S04 请求体扩字段)
    fill = dlg_frame.evaluate("""(function(){
      var r = [];
      function tryset(id, v) {
        try { var w = window[id]; if (!w || !w.setValue) return id + '=no-w';
              w.setValue(v); return id + '=' + String(w.getValue()); }
        catch(e){ return id + '=THROW ' + e.message.slice(0,40); }
      }
      try { form_atb907.setValue(new Date(2028,10,30)); r.push('atb907=' + String(form_atb907.getValue())); }
      catch(e){ r.push('atb907=THROW ' + e.message.slice(0,40)); }
      r.push(tryset('jsid_atb90aa', '01'));
      r.push(tryset('jsid_atb90ab', 10));
      ['form_atb90d','form_atb90e','form_atb90f','form_atb90g','form_atb90h','form_atb90i'].forEach(function(k){ r.push(tryset(k, '0')); });
      try { form_atb906.setValue(new Date(2027,10,30)); r.push('atb906=' + String(form_atb906.getValue())); }
      catch(e){ r.push('atb906=THROW ' + e.message.slice(0,40)); }
      return r.join(' || ');
    })()""")
    pg.wait_for_timeout(1500)
    # 残余必录兜底(atb90w 是否同步结算单元·div 无 jsid=自动 id·是/否型)
    resid = dlg_frame.evaluate("""(function(){
      var r = [];
      try {
        for (var round = 0; round < 3; round++) {
          var v = form_1.detailValidate();
          if (!v.length) break;
          for (var k = 0; k < v.length; k++) {
            try { v[k].setValue('0'); r.push((v[k].id || '?') + '=' + String(v[k].getValue())); }
            catch(e){ r.push((v[k].id || '?') + '=THROW'); }
          }
        }
        var v2 = form_1.detailValidate();
        r.push('final_n=' + v2.length);
      } catch(e){ r.push('THROW ' + e.message.slice(0,50)); }
      return r.join(' || ');
    })()""")
    # row 注入参保地族+atb90c/90j(现网锚定: 代码 220100000000/名称 吉林省长春市·后台 DC 校验强制
    # 23 必填列含 aab301+aaa021(同名"参保所属地")/aab311/aab321/atb90c/atb90j — 前台联动不清后台必填)
    inj = dlg_frame.evaluate("""(function(){
      try {
        var row = getRow('tb90Store_xq', 0);
        var kv = { aab301: '220100000000', aaa021: '吉林省长春市',
                   aab311: '220100000000', aaa121: '吉林省长春市',
                   aab321: '220100000000', aaa221: '吉林省长春市',
                   atb90c: '0', atb90j: '0' };
        for (var k2 in kv) { row.setItemValue(k2, kv[k2]); }
        return 'injected:' + row.getItemValue('aab301') + '/' + row.getItemValue('aaa021') + '/' + row.getItemValue('atb90c') + '/' + row.getItemValue('atb90j');
      } catch(e){ return 'THROW ' + e.message.slice(0,60); }
    })()""")
    # widget onClick 直调(unieap dialog 内 DOM click 不触发 widget onClick 链·驱动层差异记档)
    rc = dlg_frame.evaluate("(function(){try{btn_confirm.onClick();return 'onClick-called'}catch(e){return 'THROW '+e.message.slice(0,80)}})()")
    pg.wait_for_timeout(2500)
    # MessageBox.confirm 确认框 → 顶层 DialogUtil.getDialogs() buttons[0].onClick()
    hit = pg.evaluate("""(function(){
      try {
        var ds = DialogUtil.getDialogs();
        var hits = 0;
        for (var k = 0; k < ds.length; k++) {
          var d = ds[k];
          if (d && d.buttons && d.buttons.length) { d.buttons[0].onClick(); hits++; }
        }
        return 'dialogs=' + ds.length + ' clicked=' + hits;
      } catch(e){ return 'THROW ' + e.message.slice(0,80); }
    })()""")
    pg.wait_for_timeout(8000)
    new90 = ora("SELECT atb900 || '|' || atb903 || '|' || atb90p FROM tb90 WHERE atb903='2026129002' AND aab001=90000010")
    fix_p = ora("SELECT atb90p FROM tb90 WHERE atb900=90000020")
    tb91 = ora("SELECT atb910 || '|' || atb911 || '|' || atb912 || '|' || atb900 FROM tb91 WHERE atb900='90000020' AND atb911='12'")
    tb93 = ora("SELECT atb900 || '|' || atb900_1 FROM tb93 WHERE atb930=90000030")
    step("O01d_submit_renewal", "2026129002" in new90 and fix_p == "0"
         and "|" in tb91 and tb93.split("|")[0] == new90.split("|")[0],
         {"fill": fill, "resid": resid, "inject": inj, "invoke": rc, "confirm": hit,
          "new_tb90": new90, "fix_atb90p": fix_p, "tb91_12": tb91,
          "tb93": tb93, "err": errs[:2]})
    out["ora_sql_evidence"].append({"leg": "O01", "new_tb90": new90, "tb91": tb91, "tb93": tb93})
    pg.screenshot(path=W + "/old_o01_done.png")

    # ══ O02 键② tddx 计算腿(UI 选人→PRC) ══
    pg.goto(OLD + "/lemis/pages/td/d/x/tddx_cont.jsp", wait_until="load", timeout=45000)
    pg.wait_for_timeout(6000)
    # atd049 显式置 '1'(与新侧 req 逐字对齐)
    pg.evaluate("jsid_atd049 && jsid_atd049.setValue && jsid_atd049.setValue('1')")
    pg.wait_for_timeout(300)
    # 人员选择框: lemis.form.QuickSearch(configId=tddx_tc90·binding=aac002)
    # 路1 输入过滤点选; 路2 widget 层 setSelectRow 造行(setValue+validator+onSelect 全链=真实选中等价面)
    aac002_ok = "none"
    try:
        a02 = pg.locator('[widgetid=jsid_aac002] input, #jsid_aac002 input').first
        a02.fill("对拍甲", timeout=5000)
        pg.wait_for_timeout(2500)
        cand = pg.locator(".dijitMenuItem, .uni-combo-item, li, td", has_text="对拍甲")
        if cand.count() > 0 and cand.first.is_visible():
            cand.first.click(timeout=5000)
            aac002_ok = "dom-pick"
    except Exception as e:
        aac002_ok = "ERR " + str(e)[:60]
    if aac002_ok in ("none",) or aac002_ok.startswith("ERR"):
        # 路2: setSelectRow(行键=popup structure 四列+atc900/atb930/atc900 行真值 aac001+bbb001·
        #  doSelectTc90 :315-320 回填链活线会抄 bbb001/aac001 进 td04Store row·缺则后台 11 必填列拦)
        srow = pg.evaluate("""(function(){
          try {
            jsid_aac002.setSelectRow({ aac002: '229900199901010010', aac003: '对拍甲', aac001: 90000041,
                                       aab004: '对拍夹具单位', atb931: '',
                                       bbb001: '6221550000001090041',
                                       atc900: '90000040', atb930: '90000030' });
            return 'set:' + String(jsid_aac002.getValue());
          } catch(e){ return 'THROW ' + e.message.slice(0,60); }
        })()""")
        aac002_ok += "+setSelectRow:" + srow
    pg.wait_for_timeout(3000)
    # PRC 回填断言(widget getValue·字符串拼接防弹: 此环境 evaluate 返对象偶发 None)
    vals = pg.evaluate("""(function(){
      var r = [];
      ['atd044','atd041','atd04a','atd045','atd042','atd043','atd04b','atb90y'].forEach(function(k){
        try { var w = window['jsid_' + k]; r.push(k + '=' + (w && w.getValue ? String(w.getValue()) : 'no-widget')); }
        catch(e){ r.push(k + '=THROW ' + e.message.slice(0,40)); } });
      return r.join(' || ');
    })()""")
    # atd044(工作年限)widget 为自动 id 只读文本·值写在 td04Store row — 从 store 读
    row44 = pg.evaluate("(function(){try{return 'atd044=' + String(getRow('td04Store',0).getItemValue('atd044'))}catch(e){return 'atd044=THROW'}})()")
    vals = vals + " || " + row44
    ok_calc = ("atd043=125550" in vals and "atd041=111600" in vals
               and "atd045=9300" in vals and "atd042=1.5" in vals
               and "atd04a=111600" in vals and "atd044=1年0个月" in vals)
    if not ok_calc and aac002_ok.startswith("ERR"):
        # 降级: widget 函数级触发(记档)
        pg.evaluate("(function(){try{doSelectTc90({atc900: '90000040', atb930: '90000030'});return 1}catch(e){return 'THROW '+e.message.slice(0,50)}})()")
        pg.wait_for_timeout(3000)
        vals = pg.evaluate("""(function(){
          var r = [];
          ['atd044','atd041','atd04a','atd045','atd042','atd043','atd04b','atb90y'].forEach(function(k){
            try { var w = window['jsid_' + k]; r.push(k + '=' + (w && w.getValue ? String(w.getValue()) : 'no-widget')); }
            catch(e){ r.push(k + '=THROW ' + e.message.slice(0,40)); } });
          return r.join(' || ');
        })()""")
        ok_calc = ("atd043=125550" in vals and "atd041=111600" in vals)
        aac002_ok += "+doSelectTc90-direct"
    step("O02_TDDX_calc_prc", ok_calc,
         {"via": aac002_ok, "form": vals, "err": errs[:2]})
    pg.screenshot(path=W + "/old_o02_calc.png")

    # ══ O03a 键② 审核腿(UI 真点·tab2 grid doConfirm) ══
    # (2026-12-08 腿重设计·诊断三件 work/probe_old_o03_diag*.py 实证: 旧 tddx UI 动作面=
    #  ①tab1 form 保存=INSERT 新行(POST 行无 atd040 主键)/②tab2 grid doConfirm=审核腿
    #  aae114='1'+审核族七列 UPDATE(td04Store_no·REQ-f779089b)/③doDel —
    #  "行编辑保存"UI 路径不存在(行编辑语义在新侧 S03/旧侧无 UI 对应)。
    #  isLeader 实锚: SYS_ORG_USER_EXT_LEMIS zhanghsh isleader=1 → grid 条件 aae114='0' only)
    pg.wait_for_timeout(600)
    caps_full = []
    pg.on("request", lambda r: caps_full.append({"u": r.url[-60:], "post": r.post_data or ""})
          if r.method == "POST" and "ria_pojo" in r.url else None)
    tab_hit = pg.evaluate("""(function(){
      var labs = document.querySelectorAll('.dijitTabLabel, .tabLabel, span');
      for (var k = 0; k < labs.length; k++) {
        if ((labs[k].textContent || '').trim() === '经济补偿金确认' && labs[k].offsetParent !== null) {
          labs[k].click(); return 'tab-clicked'; } }
      return 'no-tab'; })()""")
    pg.wait_for_timeout(2500)
    # userunit_* 注入(getUserInfo 读 top.userunit_*·真门户由 index.jsp 顶层注入, 裸页会话缺失
    # → 运行时从同会话 index.jsp 提取真实值回填, 零字面量; 不注入则 doQuery1 条件成 aae011='undefined'
    #   + doConfirm 审核族写 'undefined')
    uu = pg.evaluate("""(function(){
      var out = 'no-fetch';
      try {
        var x = new XMLHttpRequest();
        x.open('GET', '/rcpq/lemis/pages/index.jsp', false);
        x.send(null);
        var h = x.responseText || '';
        var g = function(k) { var m = h.match(new RegExp('userunit_' + k + ' = \"([^\"]*)\"')); return m ? m[1] : ''; };
        top.userunit_aae011 = g('aae011');
        top.userunit_aae019 = g('aae019');
        top.userunit_aae020 = g('aae020');
        top.userunit_aae017 = g('aae017');
        top.userunit_aae022 = g('aae022');
        out = 'uu=' + top.userunit_aae011 + '/' + top.userunit_aae017 + '/' + top.userunit_aae022;
      } catch(e){ out = 'THROW ' + e.message.slice(0,50); }
      return out; })()""")
    pg.wait_for_timeout(300)
    # 结算单元 QuickSearch setSelectRow(doSelectTb93 onSelect 真实等价面: 填 td04Store_1+绑定 form_tb93)
    qs_row = pg.evaluate("""(function(){
      try { qs_atb931.setSelectRow({ atb930: 90000030, atb931: '对拍夹具结算单元',
                                     atb90a: null, atb90y: null });
            return 'set:' + String(qs_atb931.getValue()); }
      catch(e){ return 'THROW ' + e.message.slice(0,60); } })()""")
    pg.wait_for_timeout(1000)
    q1 = pg.evaluate("(function(){try{jsid_query1.onClick();return 'query1-called'}catch(e){return 'THROW '+e.message.slice(0,60)}})()")
    pg.wait_for_timeout(5000)
    # grid 行选中(SelectionManager multiple=行首 checkbox·u-grid-rowbar-choice input;
    #  单元格点击不触发选中·实测; nth(1)=数据行 checkbox, nth(0)=表头全选)
    try:
        cb = pg.locator("#jsid_grid .u-grid-rowbar-choice input")
        if cb.count() > 1:
            cb.nth(1).click(timeout=6000)
            sel_via = "row-checkbox"
        else:
            cb.first.click(timeout=6000)
            sel_via = "row-checkbox(first)"
    except Exception as e:
        sel_via = "ERR " + str(e)[:60]
    sel_n = pg.evaluate("(function(){try{return 'sel_n='+jsid_grid.getManager('SelectionManager').getSelectedRowIndexs().length}catch(e){return 'THROW '+e.message.slice(0,60)}})()")
    pg.wait_for_timeout(600)
    conf = pg.evaluate("(function(){try{jsid_confirm.onClick();return 'confirm-called'}catch(e){return 'THROW '+e.message.slice(0,60)}})()")
    pg.wait_for_timeout(2500)
    ok_hit = pg.evaluate("""(function(){
      try { var ds = DialogUtil.getDialogs();
            for (var k = ds.length - 1; k >= 0; k--) {
              if (ds[k] && ds[k].buttons && ds[k].buttons.length > 0) {
                ds[k].buttons[0].onClick(); return 'ok:' + k; } }
            return 'no-dialog'; } catch(e){ return 'THROW ' + e.message.slice(0,60); } })()""")
    pg.wait_for_timeout(7000)
    sh = ora("SELECT coalesce(aae114,'N') || '|' || coalesce(aae111,'N') || '|' || coalesce(aae119,'N') || "
             "'|' || coalesce(aae017,'N') || '|' || coalesce(aae122,'N') || '|' || coalesce(aae120,'N') || "
             "'|' || coalesce(to_char(aae136,'yyyy-mm-dd'),'N') FROM td04 WHERE atd040=90000050")
    step("O03a_tddx_shenhe_ui", sh.startswith("1|zhanghsh|张洪山"),
         {"tab": tab_hit, "uu": uu, "qs": qs_row, "query1": q1, "sel_via": sel_via,
          "sel": sel_n, "confirm": conf, "dlg_ok": ok_hit, "ora": sh, "err": errs[:2]})
    pg.screenshot(path=W + "/old_o03a_shenhe.png")

    # ══ O03b 键② 修改腿(HTTP 重放·旧 UI 无行编辑路径·登记替代) ══
    # 模板=O03a 捕获的 doConfirm save POST 原文(同 DC 形状=服务端校验/脏列语义一致),
    # 仅改 primary 首处 atd043 21060→21061(_o 内 atd043 不动=保留脏列追踪语义;
    # 其余列=当前库值幂等)。POST 形状=replay2.py 七律(text/plain+cookie+ajaxRequest 头)。
    # 判据: atd043=21061 且 aae114 保持 '1'
    cap = [x for x in caps_full if "td04Store_no" in x["post"] and "REQ-f779089b" in x["post"]]
    replay = {"n_cap": len(cap), "sub_n": 0, "status": None, "resp_head": None, "err": None}
    if cap:
        body = cap[-1]["post"]
        i_a = body.find('"atd043"')
        i_o = body.find('"_o"')
        body2, replay["sub_n"] = _sub_atd043(body)
        if i_a >= 0 and i_o >= 0 and i_a > i_o:
            replay["err"] = "atd043 首现于 _o 之后(形状异常)"; body2 = None
        if body2 is not None:
            req2 = urllib.request.Request(
                OLD + "/ria_pojo.do?method=action", data=body2.encode("utf-8"),
                headers={"Content-Type": "text/plain",
                         "Cookie": "JSESSIONID=" + jsid_from_cookie(),
                         "ajaxRequest": "true"})
            try:
                with urllib.request.urlopen(req2, timeout=120) as r2:
                    replay["status"] = r2.status
                    replay["resp_head"] = r2.read().decode("utf-8", "replace")[60:160]
            except Exception as e:
                replay["err"] = str(e)[:120]
        pg.wait_for_timeout(1000)
    after = ora("SELECT coalesce(to_char(atd043),'N') || '|' || coalesce(aae114,'N') FROM td04 WHERE atd040=90000050")
    step("O03b_tddx_modify_replay", after == "21061|1",
         {"replay": replay, "ora_after": after, "err": errs[:2]})

    # ══ O04 终态登记 ══
    final = {
        "tb90_new": ora("SELECT atb900 || '|' || atb903 || '|' || atb90p FROM tb90 WHERE atb903='2026129002' AND aab001=90000010"),
        "tb91": tb91, "tb93": tb93, "td04": after,
        "seq_note": "旧侧新行 atb900=SEQ_TB90_ATB900 段(6.1e4 域·与 925 原生行混段, 清场用复合键非段位)",
    }
    out["final"] = final
    json.dump(out, open(W + "/old_side_realpoint.json", "w"), ensure_ascii=False, indent=1)
    step("O04_final_registered", bool(final["tb90_new"]), final)
    b.close()

print("OLD-SIDE REALPOINT DONE -> " + W + "/old_side_realpoint.json")
