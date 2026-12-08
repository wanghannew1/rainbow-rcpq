#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe_ddcp269_old.py — 269 R-W3·W3 工资域旧侧(8091)O 链(五步法②旧侧半)

键域(指导单 269·probe_write_W4.py 29 步底册·w3_keymap 16 键): 十腿——
  O1 tddg 选单元读面(doSelectTb93→v_ab01_tb90_tb93Store·输入面差异 旧=单元 quicksearch
     vs 新=合同 pick·如实记) / O2 CHECK+COMMIT 高值过门(bp1 SQL 预置=Import 等价面(旧模板
     文件不在册·上传真通道 S11 已证)→getProcedure 真通道 CHECK→jsid_commit 真点 COMMIT=
     PRC_SALARYCOMPUTE_SH+atc93p='0'+ace10a='1') / O2b 低值 80% 门拒态(门在 COMMIT 内:
     PKG_IMP body :5737-5755 仅 atc937='1' 且 atc93l=0 且 REC.ATC93AA<round(aaa992*0.8,2)
     →ACE10A='0'+文案 :5779 逐字「工资核对正确,但是工资总额小于最低工资的80%」) /
  O3 结算确认+撤销双态门(tddd_dialog_compute 程序化 showDialog(dialogData 同 :251 形·
     atc932=atc931)→btn_confirm 真点 PRC_费用结算 5 参→atc93g='1'→btn_delete 双态:
     AAE214='1' 拦「月费用清单已确认，无法删除，请先撤销结算」逐字(PKG_费用结算 :3163-3174)
     →'0'→TC93 物理删(:3191-3194 旧忠实)) / O4 tc93List 审核通过真点(btn_show 真点开窗
     (doShowTc93 全门)→jsid_pass_1 条件显示(atc937='1'→block=真发现①不校验键在册)→
     B 行 setRowSelected→jsid_pass 真点=PRC_TC93_PASS 7 参(逗号串+bae 五件)→atc93p='0';
     80% UI 门=nopass 全行集 aa<1608 计数) / O5 tc95_bp 预置+PRC_工资导入提交真点(getProcedure
     5 参[ace100,atb930,aae002,atc937,aae011]→AAE214 门+PRC_工资花名册 roster 重建(预置键
     必变号=按人域断言 255 课)+表头 AAC003='姓名'(:2428 谓词)+细项赋值 基本工资→ATC93X/
     年终奖→ATC93K/累计计税年月→AAE002/津贴→ATC93W12(:1780-2100 映射实锚)) /
  O6 tddb 查询+名册弹窗四门链+显示全部真点+导出 proc 直连等价面(doQuery form_1 atb931 like→
     行选→btn_confirm 真点四门(:148-175 后续次已生成/暂存人员/前续次不存在/已核算)→
     tddb_dialog_export(dialogData 同 :197 形)→jsid_all 真点(doShowAll)→btn_excel_new AA90
     门双态(无 AA90「没有设置工资细项」box→有 AA90→PRC_修改工资细项模板 4 参 getProcedure
     直连+prc_工资名册导出保存 7 参直连=文件生成面候批考据)) / O7 tdix 按应发/按实发双键真点
     (jsid_create1/2 真点→PRC_按单位计算平均工资 5 参→TC93_PJGZ 全单元重建(:12 DELETE 实锚)
     →gzze/gzys/pjgz 数值逐列(lb1 9300/3/3100·lb2 8700/3/2900)→doQuery 刷新读面) /
  O8 tddx 补偿金+insert 腿+修改腿+确认腿(doSelectTc90 程序化选合同(quicksearch 限 atb90r='5'
     =UI 过滤·proc 无此限=等价面如实记)→PRC_计算补偿金 3 入 8 出 $ 分隔回填(tddx_cont.js
     :293-338)→jsid_save 真点 INSERT(resetForm addRow __state:new·REQ-f779089b)→修改腿
     (td04Store_no 行 setItemValue+REQ 同号 verbatim save→atd043 21060→21061)→确认腿
     (jsid_confirm 真点+MessageBox.confirm→aae114='1'+七件审计面)) / O9 azba 哨兵(267 同形) /
  O10 终态零残留(UNIT4 域八表+tc95+td04+aa99+bp1 全零)。

夹具(与 S 侧 probe_write_W4 同输入镜像·UNIT4 域·显式 2099 键=探针专属发号域):
  UNIT4=20991445/TB94=20991446/AC_A,B=20990985,86/IDA,IDB=22018319990101996,97/
  NA,NB=W3探针员,乙/YM_S,C,G=209905,209906,209907/MROWS=209901-3(aa 3000/3100/3200·
  x=aa-200)/MKEYS=20990955-57/TC93_B=20990958/TD04K=20990961/AA99K=20990962(aaa992=2010
  →80% 门值 1608)/T9A=20990967,T9B=20990968(tc90 双合同·T9A 全形 atc90b 2098-06-15/
  atc90i 2099-06-15→补偿月数 1.5)/SETTLE=20990969(结算行·jsonb 抄改键 ORA 变体=列枚举
  INSERT SELECT 4545599)/CHK_HIGH=20990970(6800 过门)/CHK_LOW=20990971(500 拒态)/
  BP1_H,L=20990963,64/TC95_B=20990965/AA90K=20990980。

恒行: 凭据零字面量(cookie 文件只读直用); 删改前备份先行(卫规③ ORA 变体); 清场=显式
2099 键谓词(禁业务值匹配); PRC 批量过程先钉基线(O00c base)再跑后对账; 只打 8091。
输出: work/ddcp269/old_side_w3_realpoint.json + ora_after_w3.json
"""
import json, os, re, subprocess, sys, time
import urllib.request
from playwright.sync_api import sync_playwright

OLD = "http://localhost:8091/rcpq"
W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp269"
BAK = "/home/ubuntu/github/rainbow-rcpq/work/ddcp269_auto"
CJ = os.environ.get("COOKIE", "/home/ubuntu/github/rainbowpq/work/cj_8091_263.txt")
OJ = "/home/ubuntu/github/rainbowpq/src/main/webapp/WEB-INF/lib/ojdbc14.jar"
DB = "/home/ubuntu/github/rainbow-rcpq/scripts/db"

UNIT4, TB94 = 20991445, 20991446
AC_A, AC_B = 20990985, 20990986
IDA, IDB = "22018319990101996", "22018319990101997"
NA, NB = "W3探针员", "W3探针员乙"
YM_S, YM_C, YM_G = "209905", "209906", "209907"
MROWS = [("209901", 3000), ("209902", 3100), ("209903", 3200)]
MKEYS = {"209901": 20990955, "209902": 20990956, "209903": 20990957}
TC93_B, TD04K, AA99K = 20990958, 20990961, 20990962
T9A, T9B, SETTLE = 20990967, 20990968, 20990969
CHK_HIGH, CHK_LOW = 20990970, 20990971
BP1_H, BP1_L, TC95_B = 20990963, 20990964, 20990965
AA90K = 20990980
FX_KEYS = str([UNIT4, TB94, AC_A, AC_B, *MKEYS.values(), TC93_B, TD04K, AA99K,
               T9A, T9B, SETTLE, CHK_HIGH, CHK_LOW, AA90K]).replace("[", "(").replace("]", ")")

def ora(sql):
    r = subprocess.run(["java", "-cp", ".:" + OJ, "DdcpExec257", sql],
                       capture_output=True, text=True, cwd=DB, timeout=180)
    if "ERROR" in r.stdout:
        raise RuntimeError("ORA FAIL: " + r.stdout[:300])
    return "\n".join(ln for ln in r.stdout.splitlines()
                     if ln and not ln.startswith("OK query")).strip()

def ora_raw(sql):
    r = subprocess.run(["java", "-cp", ".:" + OJ, "DdcpExec257", sql],
                       capture_output=True, text=True, cwd=DB, timeout=180)
    if "ERROR" in r.stdout:
        raise RuntimeError("ORA FAIL: " + r.stdout[:300])
    return [ln for ln in r.stdout.splitlines()
            if ln and not ln.startswith("OK query")]

_COLS = {}
def ora_cols(table):
    if table not in _COLS:
        r = ora(f"SELECT column_name||' '||data_type FROM user_tab_columns "
                f"WHERE table_name='{table.upper()}' ORDER BY column_id")
        _COLS[table] = [(ln.split()[0], ln.split()[1]) for ln in r.splitlines() if ln]
    return _COLS[table]

def lit(col, typ, val):
    """override 字面量(数值不引·串转义)"""
    return str(val) if typ in ("NUMBER", "FLOAT", "INTEGER") else "'" + str(val).replace("'", "''") + "'"

def insert_copy(table, src_where, overrides):
    """卫规② 全列 INSERT SELECT 抄改键(ORA 变体·jsonb 不可用)
    overrides 值: 标量=字面量 / callable=原样 SQL 表达式(子查询)·键大小写归一
    (user_tab_columns 大写课: 首跑 atb900 键不中→整行原样复制撞 PK_TB90 ORA-00001)"""
    ovl = {k.lower(): v for k, v in overrides.items()}
    cols = ora_cols(table)
    sel = []
    for c, t in cols:
        if c.lower() in ovl:
            v = ovl[c.lower()]
            expr = v() if callable(v) else lit(c, t, v)
            sel.append(expr + " AS " + c)
        else:
            sel.append(c)
    sql = (f"INSERT INTO {table} ({', '.join(c for c, _ in cols)}) "
           f"SELECT {', '.join(sel)} FROM {table} WHERE {src_where}")
    r = ora(sql)
    return r

def backup_delete(table, where, tag):
    os.makedirs(BAK, exist_ok=True)
    f = f"{BAK}/{time.strftime('%H%M%S')}_{tag}_{table}.tsv"
    cols = [c for c, _ in ora_cols(table)]
    rows = "\n".join(ora_raw(f"SELECT {', '.join(cols)} FROM {table} WHERE {where}"))
    n = len([x for x in rows.splitlines() if x]) if rows else 0
    with open(f, "w") as fh:
        fh.write("\t".join(c.lower() for c in cols) + "\n")
        if rows:
            fh.write(rows + "\n")
    d = ora(f"DELETE FROM {table} WHERE {where}")
    nd = d.split("=")[-1] if d.startswith("OK") else d
    return f, n, nd

def ora_after(tag, table, where, expect=None):
    cols = ora_cols(table)
    sel = ", ".join(f'{c} AS "{c.lower()}"' for c, _ in cols)
    lines = ora_raw(f"SELECT {sel} FROM {table} WHERE {where}")
    if expect is not None:
        assert len(lines) == expect, f"{tag} dump 行数 {len(lines)}!={expect}: {where!r}"
    else:
        assert len(lines) == 1, f"{tag} dump 非单行({len(lines)}): {where!r}"
    out_rows = []
    for ln in lines:
        vals = ln.split("\t")
        assert len(vals) == len(cols), (f"{tag} 列数 {len(vals)}!={len(cols)} :: {ln[:160]!r}")
        out_rows.append({c.lower(): v for c, v in zip([c for c, _ in cols], vals)})
    return out_rows if (expect is not None and expect != 1) else out_rows[0]

out = {"steps": [], "ora_evidence": []}
def step(name, ok, detail):
    out["steps"].append({"step": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + " :: " + json.dumps(detail, ensure_ascii=False)[:460], flush=True)
    json.dump(out, open(W + "/old_side_w3_realpoint.json", "w"), ensure_ascii=False, indent=1)
    if not ok:
        raise SystemExit(f"FAIL-FAST @ {name}")

def cookie():
    for ln in open(CJ):
        if "JSESSIONID" in ln and not ln.startswith("#"):
            return ln.strip().split("\t")[-1]
    raise SystemExit("no JSESSIONID in " + CJ)

# userunit 注入(267 INJ verbatim): getUserInfo 读 top.userunit_*(Util.js:46-55 实锚·直载内容页
# top=页本身=undefined→{}·主框架 index.jsp 服务端内嵌会话操作员五件→同步 XHR 取回注入)
INJ = """(() => {
  var out = 'no-fetch';
  try {
    var x = new XMLHttpRequest();
    x.open('GET', '/rcpq/lemis/pages/index.jsp', false);
    x.send(null);
    var h = x.responseText || '';
    var g = function(k) { var m = h.match(new RegExp('userunit_' + k + ' = "([^"]*)"')); return m ? m[1] : ''; };
    top.userunit_aae011 = g('aae011'); top.userunit_aae019 = g('aae019');
    top.userunit_aae020 = g('aae020'); top.userunit_aae017 = g('aae017');
    top.userunit_aae022 = g('aae022');
    out = 'uu=' + top.userunit_aae011 + '/' + top.userunit_aae017 + '/' + top.userunit_aae022;
  } catch(e){ out = 'THROW ' + e.message.slice(0,50); }
  return out;
})()"""

AFTER = {}

def gp_js(pro, para_in, para_out=None):
    """lemis.util.getProcedure 真通道(页面上下文·回调解 window.__gp 轮询取)"""
    return """(() => {
  try {
    window.__gp = null;
    lemis.util.getProcedure(%s, %s, %s, function(v) { window.__gp = v; }, true);
    return 'called';
  } catch(e) { return 'THROW ' + e.message.slice(0,90); }
})()""" % (json.dumps(pro), json.dumps(para_in), json.dumps(para_out or []))

def gp_wait(pg, tries=40):
    for _ in range(tries):
        v = pg.evaluate("() => window.__gp === null || window.__gp === undefined ? 'pending' : JSON.stringify(window.__gp)")
        if v != "pending":
            try:
                return json.loads(v)
            except Exception:
                return {"RAW": str(v)[:200]}
        pg.wait_for_timeout(250)
    return {"TIMEOUT": True}

def mboxes_js():
    return """(() => {
      try {
        var ds = DialogUtil.getDialogs(), m = [];
        for (var k = 0; k < ds.length; k++) {
          var d = ds[k];
          if (!d) continue;
          var txt = '';
          try { var nd = d.domNode; if (nd) txt = (nd.textContent || '').replace(/[\\s]+/g, ' ').slice(0, 140); } catch(e2) {}
          m.push('[' + (d.title || '?') + ']' + txt);
        }
        return m.length ? m.join(' / ') : 'none';
      } catch(e) { return 'THROW ' + e.message.slice(0,60); }
    })()"""

def dismiss_boxes(pg):
    return pg.evaluate("""() => {
      try {
        var ds = DialogUtil.getDialogs(), r = [];
        for (var k = ds.length - 1; k >= 0; k--) {
          var d = ds[k];
          if (d && d.buttons && d.buttons.length > 0) {
            var labels = d.buttons.map(function(b) {
              try { return String(b.label || b.name || b.text || '?'); } catch(e2) { return '?'; } });
            var txt = '';
            try { txt = (d.domNode ? d.domNode.textContent : '').replace(/[\\s]+/g, ' ').slice(0, 110); } catch(e3) {}
            d.buttons[d.buttons.length - 1].onClick();
            r.push('[' + labels.join('/') + ']' + txt);
          }
        }
        return r.join(' / ') || 'none';
      } catch(e){ return 'THROW ' + e.message.slice(0,60); }
    }""")

def confirm_true(pg):
    return pg.evaluate("""() => {
      try {
        var ds = DialogUtil.getDialogs(), r = 'none';
        for (var k = ds.length - 1; k >= 0; k--) {
          var d = ds[k];
          if (d && d.buttons && d.buttons.length > 0) {
            var labels = d.buttons.map(function(b) {
              try { return String(b.label || b.name || b.text || '?'); } catch(e2) { return '?'; } });
            var hit = -1;
            for (var j = 0; j < d.buttons.length; j++) {
              if (/确定|OK|是/.test(labels[j])) { hit = j; break; }
            }
            if (hit >= 0) { d.buttons[hit].onClick(); r = 'ok:' + labels.join('/'); }
            break;
          }
        }
        return r; } catch(e){ return 'THROW ' + e.message.slice(0,60); }
    }""")

def frame_by(pg, frag, tries=48):
    # run13 课: 慢轮 12s(24×500ms)不及→None.evaluate 崩; 加长 24s+调用点 None 守卫
    for _ in range(tries):
        for f in pg.frames:
            if frag in f.url:
                return f
        pg.wait_for_timeout(500)
    return None

def dlg_open(pg, frag, reclick_js=None):
    """开弹窗守卫: 超时→可选重点一次→再超时 FAIL-FAST 带 detail"""
    f = frame_by(pg, frag)
    if f is None and reclick_js:
        pg.evaluate(reclick_js)
        f = frame_by(pg, frag)
    if f is None:
        raise RuntimeError(f"FAIL-FAST dialog {frag} 未开(frame 超时 48s)")
    return f

def wait_store_row(ev, store, key, val, tries=30):
    """轮询 store 目标行在网(慢轮守卫·run13 frame 超时/run14 O1 store 竞速连击实弹)
    ev=evaluate 可调用(主帧 pg.evaluate/弹窗 dlg.evaluate)→命中 True·超时 False——
    异步 REQ 查询在慢轮可超固定 wait"""
    js = """(() => { try {
      var rs = getRS('%s');
      for (var i = 0; i < rs.getRowCount(); i++) {
        if (String(getRow('%s', i).getItemValue('%s')) === '%s') return 'HIT@' + i;
      }
      return 'pending:' + rs.getRowCount();
    } catch(e) { return 'THROW ' + e.message.slice(0,80); } })()""" % (store, store, key, val)
    for _ in range(tries):
        v = ev(js)
        if isinstance(v, str) and v.startswith("HIT@"):
            return True
        if isinstance(v, str) and v.startswith("THROW"):
            return False
        pg.wait_for_timeout(500)
    return False

def wait_store_count(ev, store, want, tries=30):
    """轮询 store 行数到位(同上·计数面用)"""
    js = """(() => { try { return 'N:' + getRS('%s').getRowCount(); } catch(e) { return 'THROW'; } })()""" % store
    for _ in range(tries):
        v = ev(js)
        if isinstance(v, str) and v.startswith("N:") and v[2:] == str(want):
            return True
        pg.wait_for_timeout(500)
    return False

def fill_js(form_name, kv):
    return """(() => {
  var kv = %s;
  var log = [];
  try {
    var form = dijit.byId(%s) || window[%s];
    var ws = form.getDescendants();
    for (var k in kv) {
      var hit = null, how = '';
      try { hit = dijit.byId('id_' + k) || dijit.byId(k) || null; } catch(e0) {}
      if (hit) how = '@byId';
      if (!hit) {
        for (var i = 0; i < ws.length; i++) {
          try {
            var b = ws[i].getBinding ? ws[i].getBinding() : null;
            if (b && b.name == k) { hit = ws[i]; how = '@walk'; break; }
          } catch(e2) {}
        }
      }
      if (!hit) { log.push(k + '=no-widget'); continue; }
      var v = kv[k];
      var cls = ''; try { cls = String(hit.declaredClass || '?'); } catch(eC) {}
      var okSet = false, err = '';
      try { hit.setValue(v); okSet = true; } catch(e3) { err = e3.message.slice(0,40); }
      var gt = ''; try { gt = String(hit.getDisplayValue ? hit.getDisplayValue() : hit.getValue()); } catch(e5) { try { gt = String(hit.getValue()); } catch(e6) {} }
      var iv = ''; try { iv = (hit.isValid && !hit.isValid()) ? ':INVALID' : ''; } catch(e9) {}
      log.push(k + how + '/' + cls + '=' + gt + iv + (okSet ? '' : '(SET-FAIL ' + err + ')'));
    }
    var dv = '';
    try {
      var fails = form.detailValidate();
      if (fails && fails.length) {
        dv = fails.map(function(w){ try { return w.getBinding().name; } catch(e7){ return '?'; } }).join(',');
      } else dv = 'all-pass';
    } catch(e8) { dv = 'dv-THROW ' + e8.message.slice(0,40); }
    log.push('detailValidate=' + dv);
  } catch(e){ log.push('THROW ' + e.message.slice(0,80)); }
  return log.join(' || ');
})()""" % (json.dumps(kv, ensure_ascii=False), json.dumps(form_name), json.dumps(form_name))

def setmonth_js(jsid, val):
    """月件 setValue+读回验证(ATC931 形 string yyyyMM·框架 page_init 同款用法)"""
    return """(() => {
  try {
    var w = dijit.byId(%s) || window[%s];
    var pre = ''; try { pre = String(w.getValue()); } catch(e0) {}
    w.setValue(%s);
    var got = ''; try { got = String(w.getValue()); } catch(e1) {}
    return 'set:' + pre + '->' + got + (got === %s ? ':OK' : ':GARBLED');
  } catch(e) { return 'THROW ' + e.message.slice(0,80); }
})()""" % (json.dumps(jsid), json.dumps(jsid), json.dumps(val), json.dumps(val))

with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    ctx = b.new_context(viewport={"width": 1700, "height": 1050})
    ctx.add_cookies([{"name": "JSESSIONID", "value": cookie(), "domain": "localhost", "path": "/rcpq"}])
    pg = ctx.new_page()
    errs = []
    net = []
    def _resp(resp):
        try:
            if resp.request.method != "POST":
                return
            body = ""
            try:
                body = resp.text()[:250].replace("\n", " ")
            except Exception:
                body = "?"
            net.append([resp.status, (resp.request.post_data or "")[:150], resp.url[-70:], body])
        except Exception:
            pass
    ctx.on("response", _resp)
    pg.on("pageerror", lambda e: errs.append(str(e)[:160]))
    def _rewrite(route):
        route.continue_(url=route.request.url.replace("/rcpq/pages/", "/rcpq/lemis/pages/"))
    ctx.route("**/rcpq/pages/**", _rewrite)

    # ══ O00 cookie 活性+批始重入(UNIT4 域显式键集·备份先行)+夹具族重建+基线钉板 ══
    req = urllib.request.Request(OLD + "/lemis/pages/td/d/g/tddg_cont.jsp",
                                 headers={"Cookie": "JSESSIONID=" + cookie()})
    body = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    step("O00_cookie_live", "SESSION-TIMEOUT" not in body, {"size": len(body), "cj": CJ})

    # 重入: UNIT4 域全部自产面(先子后父·显式键集谓词·备份先行)——tb93 回迁恒行本波无迁移腿
    # (W3 无续签/tb93 迁移·roster 只重建 TC93·268 课① 本波以"先子后父+全列备份"履约)
    re_t = [
        ("tc95_bp", f"ace100 IN ({BP1_H},{BP1_L},{TC95_B}) OR aac003 IN ('{NA}','{NB}','姓名') AND atb930={UNIT4}"),
        ("tc93_bp1", f"ace100 IN ({BP1_H},{BP1_L})"),
        ("tc93_pjgz", f"atb930={UNIT4}"),
        ("tc93", f"atb930={UNIT4}"),
        ("td04", f"atc900 IN (SELECT atc900 FROM tc90 WHERE atb930={UNIT4}) OR atd040={TD04K}"),
        ("aa99", f"aaa990={AA99K}"),
        ("tc90", f"atb930={UNIT4}"),
        ("tb90", f"atb900={TB94}"),
        ("ab01", f"aab001={UNIT4}"),
        ("ac01", f"aac001 IN ({AC_A},{AC_B})"),
        ("tb93", f"atb930={UNIT4}"),
        ("aa90", f"aaa900={AA90K} OR atb930={UNIT4}"),
    ]
    for t, wsql in re_t:
        f, n, nd = backup_delete(t, wsql, "o00re")
        if n:
            step(f"O00b_reentry_{t}", True, {"backup": os.path.basename(f), "rows": n, "deleted": nd})

    # 夹具族重建(镜像 S01 同输入·显式 2099 键)
    ora(f"INSERT INTO aa99 (aaa990, aaa991, aaa992, aaa996, aaa997) VALUES ({AA99K}, '1', 2010, 209001, 209912)")
    # atb90aa/ae 在 TB93(doSelectTb93 自动月面读视图行 :256/:266 实锚)·tb90 仅 atb90aa
    # atb90a=50: tddx 修改腿 doSelectTb93 置 jsid_form_tb93 四件(atb930/atb931/atb90a/atb90y
    # ·tddx_cont.js doSelectTb93 实文)→td04Store_no 查询条件含 atb90a=50——夹具缺列=NULL
    # 永不匹配=run17 二连 NO-ROW 根因(生产 tb93 atb90a=40/45 数值实扫)
    ora(f"INSERT INTO tb93 (atb900, atb930, aab001, atb931, atb90y, atb90a, atb90aa, atb90ae) "
        f"VALUES ({TB94}, {UNIT4}, {UNIT4}, 'W3探针单元', '1', 50, '02', '02')")
    insert_copy("tb90", f"atb900=58332 AND aab001=151", {
        "atb900": TB94, "aab001": UNIT4, "atb90r": "3", "aae100": "1", "aab004": "W3探针单元",
        "atb90y": "1", "atb90aa": "02", "atb90p": "1"})
    insert_copy("ab01", "aab001=2239", {"aab001": UNIT4, "aab004": "W3探针单元"})
    ora(f"INSERT INTO ac01 (aac001, aac002, aac003) VALUES ({AC_A}, '{IDA}', '{NA}')")
    ora(f"INSERT INTO ac01 (aac001, aac002, aac003) VALUES ({AC_B}, '{IDB}', '{NB}')")
    ora(f"""INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae100, atc90b, atc90i, aae002, atc90za, atb90a, atb90b, aaa407, aab001, aab004)
      VALUES ({T9A}, {TB94}, '3', {UNIT4}, {AC_A}, '{NA}', '{IDA}', '1', '1', TO_DATE('2098-06-15','yyyy-mm-dd'), TO_DATE('2099-06-15','yyyy-mm-dd'), 209906, '0', 50, 20, '0', {UNIT4}, 'W3探针单元')""")
    # aae100='1': tddb_dialog_export resetForm 查询左组(:70 实锚 aae100='1' and atb90r='3' or
    # aae003>=atc931...)缺 aae100 → 左组全 FALSE → 弹窗 0 行(run7 实弹)
    ora(f"""INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aab001, aab004, aac001, aac003, aac002, aae00p, aae100, aae002, atc90za)
      VALUES ({T9B}, {TB94}, '3', {UNIT4}, {UNIT4}, 'W3探针单元', {AC_B}, '{NB}', '{IDB}', '1', '1', 209906, '0')""")
    for m, aa in MROWS:
        # atc93g='0': tddb doConfirm 门④(:172 实锚 atc93g='1' and 当月当次)会被 YM_C 月族行拦
        # 「工资已经核算」→弹窗开不了; pjgz 过程(:13-17 实锚)只滤 TC90 atb90r='3'×TB93 无 atc93g
        # 依赖→'0' 安全(镜像 S 侧口径)
        ora(f"""INSERT INTO tc93 (atc930, atc900, atb900, atb930, atb931, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93aa, atc93c, atc93x, atc93k, atc93w4, atc93w21, atc93w33, caa002, atc93p, atc93g)
          VALUES ({MKEYS[m]}, {T9A}, {TB94}, {UNIT4}, 'W3探针单元', {m}, {m}, '1', {AC_A}, '{NA}', '{IDA}', {UNIT4}, 'W3探针单元', {m}, {m}, '1', {aa}, {aa-200}, {aa}, 0, 0, 0, 0, 100, '1', '0')""")
    # 结算行(列枚举 INSERT SELECT 4545599 抄改键=ORA 变体·aac001/2/3 子查询可调)
    insert_copy("tc93", "atc930=4545599", {
        "atc930": SETTLE, "atb930": UNIT4, "atb900": TB94, "aab001": UNIT4, "aab004": "W3探针单元",
        "atc900": T9A,
        "aac001": lambda: f"(SELECT aac001 FROM tc90 WHERE atc900={T9A})",
        "aac002": lambda: f"(SELECT aac002 FROM tc90 WHERE atc900={T9A})",
        "aac003": lambda: f"(SELECT aac003 FROM tc90 WHERE atc900={T9A})",
        "atc931": YM_S, "atc932": YM_S, "atc937": "1",
        "atc93g": "0", "atc93p": "0", "aae214": "0", "aae011": "jiaq"})
    # B 行(aa=5000≥门值 1608: doPass UI 门=全行集 parseFloat(aa)<aaa992 计数拦·tc93List.js:177-190 实锚)
    ora(f"""INSERT INTO tc93 (atc930, atc900, atb900, atb930, atb931, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93aa, atc93c, atc93x, atc93p, atc93g, aae211, aae217)
      VALUES ({TC93_B}, {T9B}, {TB94}, {UNIT4}, 'W3探针单元', {YM_C}, {YM_C}, 1, {AC_B}, '{NB}', '{IDB}', {UNIT4}, 'W3探针单元', {YM_C}, {YM_C}, '0', 5000, 5000, 5000, '1', '0', '旧经办', '旧机构')""")
    ora(f"""INSERT INTO td04 (atd040, atc900, aab001, aab004, atb930, atb931, aac001, aac003, aac002, atd041, atd045, atd046, atd042, atd043, atd044, aae002)
      VALUES ({TD04K}, {T9A}, {UNIT4}, 'W3探针单元', {UNIT4}, 'W3探针单元', {AC_A}, '{NA}', '{IDA}', 16200, 3240, 3, 1.5, 21060, '1年1个月', {YM_C})""")
    base = {
        "tb93": int(ora(f"SELECT count(*) FROM tb93 WHERE atb930={UNIT4}")),
        "tb90": int(ora(f"SELECT count(*) FROM tb90 WHERE atb900={TB94}")),
        "tc90": int(ora(f"SELECT count(*) FROM tc90 WHERE atb930={UNIT4}")),
        "tc93_m": int(ora(f"SELECT count(*) FROM tc93 WHERE atb930={UNIT4}")),
        "td04": int(ora(f"SELECT count(*) FROM td04 WHERE atd040={TD04K}")),
        "minw80": ora("SELECT round(aaa992*0.8,2) FROM aa99 WHERE aaa996<=209906 AND aaa997>=209906 AND aaa991='1'"),
        "seq_td04": ora("SELECT sequence_name FROM user_sequences WHERE sequence_name LIKE '%TD04%' ORDER BY sequence_name"),
    }
    step("O00c_fixtures_ready", base["tb93"] == 1 and base["tb90"] == 1 and base["tc90"] == 2
         and base["tc93_m"] == 5 and base["td04"] == 1 and base["minw80"] == "1608",
         dict(base, verdict="夹具族 UNIT4 域就绪(镜像 S01 同输入): tb93+tb90(抄改键 atb90y=1/aa=02/ae=02)+ab01+tc90 双合同+tc93 月族3/结算1/B1+td04+aa99 门值 1608"))

    # ══ O1 tddg 选单元读面(真点: doSelectTb93 程序化=quicksearch onSelect 同 handler) ══
    pg.goto(OLD + "/lemis/pages/td/d/g/tddg_cont.jsp", wait_until="load", timeout=90000)
    pg.wait_for_timeout(5000)
    uu = pg.evaluate(INJ)
    sel1 = pg.evaluate("""(() => { try {
      doSelectTb93({atb930: '""" + str(UNIT4) + """', atb931: 'W3探针单元'});
      return 'called';
    } catch(e) { return 'THROW ' + e.message.slice(0,90); } })()""")
    wait_store_row(pg.evaluate, "v_ab01_tb90_tb93Store", "atb930", str(UNIT4))  # 慢轮守卫(run14)
    pg.wait_for_timeout(600)
    pre1 = pg.evaluate("""(() => { try {
      var r = getRow('v_ab01_tb90_tb93Store', 0);
      return JSON.stringify({atb930: r ? String(r.getItemValue('atb930')) : 'NO',
        atb931: r ? String(r.getItemValue('atb931')) : '',
        aae011_auto: '', atc931: String(jsid_atc931.getValue()), atc932: String(jsid_atc932.getValue()),
        atc937: String(jsid_atc937.getValue()), form_atb931: (typeof jsid_atb931 !== 'undefined' && jsid_atb931.getText) ? String(jsid_atb931.getText()) : ''});
    } catch(e) { return 'THROW ' + e.message.slice(0,100); } })()""")
    pre1 = json.loads(pre1) if isinstance(pre1, str) and pre1.startswith("{") else {"RAW": str(pre1)}
    # 会话经办人五件运行时捕获(td04Store_no 查询条件 aae011=getUserInfo 过滤 :205 实锚·勿硬编码)
    uinf = pg.evaluate("""(() => { try {
      var u = getUserInfo();
      return JSON.stringify({aae011: u['aae011'], aae017: u['aae017'], aae019: u['aae019'],
        aae020: u['aae020'], aae022: u['aae022']});
    } catch(e) { return 'THROW ' + e.message.slice(0,60); } })()""")
    UINFO = json.loads(uinf) if isinstance(uinf, str) and uinf.startswith("{") else {}
    U11 = str(UINFO.get("aae011") or "")
    step("O1b_session_user", U11 != "",
         {"user": {"aae011": U11, "aae017": UINFO.get("aae017")},
          "verdict": "会话经办人捕获(getUserInfo·O5 proc 参+O8 td04Store_no 过滤对齐源)"})
    # doSelectTb93 自动月面(atb90aa='02'→lastMonth/atb90ae='02'→currentMonth·实锚 :254-268)
    # →探针覆盖为夹具月(镜像 S03 ym=YM_C 输入)
    m31 = pg.evaluate(setmonth_js("jsid_atc931", YM_C))
    m32 = pg.evaluate(setmonth_js("jsid_atc932", YM_C))
    step("O1_tddg_unit_pick", pre1.get("atb930") == str(UNIT4) and "GARBLED" not in m31 and "GARBLED" not in m32,
         {"sel": sel1, "pre": pre1, "m31": m31, "m32": m32,
          "verdict": "tddg 选单元读面真点: doSelectTb93→v_ab01_tb90_tb93Store REQ-tddg_cont-Q+jsid_form_tb93 bind(atb930/atb931 在网)→探针覆盖夹具月(209906 双 set OK); 自动月面考据记档: atb90aa='02' 分支 jsid_atc931.setValue(lastMonth)(tddg_cont.js :266-269 实锚)——lastMonth/currentMonth=主框架全局(直载内容页缺位→空串·生产经主框架载入有值), 探针直载形态如实记不判败; 输入面差异(旧=单元 quicksearch vs 新=合同 pick)如实记"})

    # ══ O2 CHECK+COMMIT 高值过门(bp1 SQL 预置=Import 等价面+CHECK getProcedure 真通道+COMMIT 真点) ══
    # 预置 TC93 核对行(person A·209906·aa=6800 镜像 S03 高值·atc93p='1')
    ora(f"""INSERT INTO tc93 (atc930, atc900, atb900, atb930, atb931, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93aa, atc93c, atc93x, atc93k, atc93l, atc93m, atc93p, atc93g)
      VALUES ({CHK_HIGH}, {T9A}, {TB94}, {UNIT4}, 'W3探针单元', {YM_C}, {YM_C}, '1', {AC_A}, '{NA}', '{IDA}', {UNIT4}, 'W3探针单元', {YM_C}, {YM_C}, '0', 6800, 0, 0, 0, 0, 0, '1', '0')""")
    ora(f"""INSERT INTO tc93_bp1 (id, ace100, aac003, aac002, atc93aa, atc93k, atc93m, atc937)
      VALUES (20990975, {BP1_H}, '{NA}', '{IDA}', 6800, 0, 0, '1')""")
    chk = gp_wait(pg, 1)  # 清残
    pg.evaluate(gp_js("PKG_IMP.PRC_CHECK_TC93", [str(BP1_H), str(UNIT4), YM_C, YM_C, "1"]))
    g1 = gp_wait(pg)
    bp1 = ora_raw(f"SELECT ace10a||'|'||nvl(to_char(atc930),'N') FROM tc93_bp1 WHERE id=20990975")
    out["ora_evidence"].append({"leg": "O2_check_high", "gp": g1})
    step("O2a_check_high", bool(bp1) and bp1[0].startswith("3|"),
         {"gp": g1, "bp1": bp1[0] if bp1 else None,
          "verdict": "CHECK 真通道(getProcedure·包体 :5577-5697): bp1 匹配 TC93(单元+次+双月+证件+姓名)+金额三对(aa/k+m 一年度一次)→ace10a='3'+atc930 回填; 上传通道=SQL 预置等价面(旧模板文件不在册·S11 已证新引擎真上传)"})
    # ace100_ 页面变量前置(doCommit 门1=ace100_ 非空「请先选择导入文件」·变量由 Import 控件回填
    # —SQL 预置腿程序化赋值=等价面; 门2=checkIsHave ace10a='3' and ace100=ace100_ 同域)
    seta1 = pg.evaluate("() => { try { ace100_ = '" + str(BP1_H) + "'; return String(ace100_); } catch(e) { return 'THROW ' + e.message.slice(0,60); } }")
    commit1 = pg.evaluate("() => { try { jsid_commit.onClick(); return 'called'; } catch(e) { return 'THROW ' + e.message.slice(0,80); } }")
    pg.wait_for_timeout(6000)
    mb2 = pg.evaluate(mboxes_js())
    dismiss_boxes(pg)
    bp1c = ora_raw(f"SELECT ace10a FROM tc93_bp1 WHERE id=20990975")
    hi93 = ora(f"SELECT atc93p FROM tc93 WHERE atc930={CHK_HIGH}")
    out["ora_evidence"].append({"leg": "O2_commit_high", "mboxes": mb2, "wire": [n for n in net if "tc93_bp1" in (n[1] or "")][-1:]})
    step("O2b_commit_high", bool(bp1c) and bp1c[0] == "1" and hi93 == "0",
         {"ace100_set": seta1, "called": commit1, "mboxes": mb2[:160], "bp1_ace10a": bp1c[0] if bp1c else None,
          "tc93_atc93p": hi93,
          "verdict": "COMMIT 真点(jsid_commit 按钮实点·doCommit :96-155 全门): checkIsHave(ace10a='3')门→PRC_COMMIT_TC93 8 参(含 bae 五件)→PRC_SALARYCOMPUTE_SH+TC93 atc93p='0'+bp1 ace10a='1'(高值 6800≥1608 过门·镜像 S03)"})
    AFTER["CHECK_HIGH_tc93"] = ora_after("CHECK_HIGH_tc93", "tc93", f"atc930={CHK_HIGH}")
    AFTER["CHECK_HIGH_bp1"] = ora_after("CHECK_HIGH_bp1", "tc93_bp1", "id=20990975")

    # ══ O2c 低值 80% 门拒态(门在 COMMIT 内 :5737-5755·镜像 S07) ══
    pg.evaluate(setmonth_js("jsid_atc931", YM_G))
    pg.evaluate(setmonth_js("jsid_atc932", YM_G))
    ora(f"""INSERT INTO tc93 (atc930, atc900, atb900, atb930, atb931, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93aa, atc93c, atc93x, atc93k, atc93l, atc93m, atc93p, atc93g)
      VALUES ({CHK_LOW}, {T9A}, {TB94}, {UNIT4}, 'W3探针单元', {YM_G}, {YM_G}, '1', {AC_A}, '{NA}', '{IDA}', {UNIT4}, 'W3探针单元', {YM_G}, {YM_G}, '0', 500, 0, 0, 0, 0, 0, '1', '0')""")
    ora(f"INSERT INTO tc93_bp1 (id, ace100, aac003, aac002, atc93aa, atc93k, atc93m, atc937) VALUES (20990976, {BP1_L}, '{NA}', '{IDA}', 500, 0, 0, '1')")
    pg.evaluate(gp_js("PKG_IMP.PRC_CHECK_TC93", [str(BP1_L), str(UNIT4), YM_G, YM_G, "1"]))
    g2 = gp_wait(pg)
    bp1l = ora_raw(f"SELECT ace10a FROM tc93_bp1 WHERE id=20990976")
    seta2 = pg.evaluate("() => { try { ace100_ = '" + str(BP1_L) + "'; return String(ace100_); } catch(e) { return 'THROW ' + e.message.slice(0,60); } }")
    commit2 = pg.evaluate("() => { try { jsid_commit.onClick(); return 'called'; } catch(e) { return 'THROW ' + e.message.slice(0,80); } }")
    pg.wait_for_timeout(6000)
    mb2b = pg.evaluate(mboxes_js())
    dismiss_boxes(pg)
    bp1lc = ora_raw(f"SELECT ace10a||'|'||ace10b FROM tc93_bp1 WHERE id=20990976")
    lo93 = ora(f"SELECT atc93p FROM tc93 WHERE atc930={CHK_LOW}")
    out["ora_evidence"].append({"leg": "O2c_gate80_reject", "gp": g2, "mboxes": mb2b})
    step("O2c_gate80_reject", bool(bp1l) and bp1l[0] == "3" and bool(bp1lc)
         and bp1lc[0].startswith("0|工资核对正确,但是工资总额小于最低工资的80%") and lo93 == "1",
         {"check_bp1": bp1l[0] if bp1l else None, "ace100_set": seta2, "commit_bp1": bp1lc[0] if bp1lc else None,
          "tc93_atc93p": lo93, "mboxes": mb2b[:140],
          "verdict": "80% 门拒态真点(COMMIT 内·:5737-5755 仅 atc937='1' 且 atc93l=0 且 REC.ATC93AA<V_AAA992): ace10a='0'+文案 :5779 逐字+atc93p 保持'1'(salaryComputeSh 未跑)·镜像 S07; 门值=aa99 夹具 2010*0.8=1608"})
    AFTER["CHECK_LOW_tc93"] = ora_after("CHECK_LOW_tc93", "tc93", f"atc930={CHK_LOW}")
    AFTER["CHECK_LOW_bp1"] = ora_after("CHECK_LOW_bp1", "tc93_bp1", "id=20990976")
    # 低值腿残行清场(夹具 209907 域·镜像 S09)
    backup_delete("tc93_bp1", f"ace100={BP1_L}", "o2cl")
    backup_delete("tc93", f"atc930={CHK_LOW}", "o2cl")

    # ══ O3 结算确认+撤销双态门(程序化 showDialog 同 :251 形→btn_confirm/btn_delete 真点) ══
    pg.goto(OLD + "/lemis/pages/td/d/d/tddd_cont.jsp", wait_until="load", timeout=90000)
    pg.wait_for_timeout(5000)
    uu = pg.evaluate(INJ)
    open3_js = """(() => { try {
      DialogUtil.showDialog({
        url: unieap.appPath + "/pages/td/d/d/tddd_dialog_compute.jsp",
        title: "工资社保结算", height: "650", isClose:true, isExpand:false, width: "1200",
        dialogData: {atb900: '%s', atb930: '%s', atc931: '%s', atc937: '1', atc932: '%s'},
        onComplete: function(row){}
      });
      return 'opened';
    } catch(e) { return 'THROW ' + e.message.slice(0,80); }
    })()""" % (TB94, UNIT4, YM_S, YM_S)
    opened3 = pg.evaluate(open3_js)
    dlg3 = dlg_open(pg, "tddd_dialog_compute", open3_js)
    step("O3a_compute_dialog_open", dlg3 is not None and opened3 == "opened",
         {"opened": opened3, "err": errs[:2],
          "verdict": "结算弹窗开窗(dialogData 同 tddd_cont.doConfirm :251 逐字形·atc932=atc931): resetForm→v_ab01_tb90_tb93Store+queryTc93"})
    pg.wait_for_timeout(800)
    wait_store_row(dlg3.evaluate, "tc93Store_grid", "atb930", str(UNIT4))  # 慢轮守卫(dlg 帧)
    pg.wait_for_timeout(400)
    sel3 = dlg3.evaluate("""(() => { try {
      var rs = getRS('tc93Store_grid');
      if (rs.getRowCount() > 0) { getRow('tc93Store_grid', 0).setRowSelected(true); }
      return 'rows=' + rs.getRowCount();
    } catch(e) { return 'THROW ' + e.message.slice(0,80); } })()""")
    conf3 = dlg3.evaluate("() => { try { btn_confirm.onClick(); return 'called'; } catch(e) { return 'THROW ' + e.message.slice(0,80); } }")
    pg.wait_for_timeout(8000)
    mb3 = pg.evaluate(mboxes_js())
    dismiss_boxes(pg)
    g3 = ora(f"SELECT atc93g||'|'||aae214 FROM tc93 WHERE atc930={SETTLE}")
    out["ora_evidence"].append({"leg": "O3_confirm", "mboxes": mb3})
    step("O3b_settle_confirm", g3.startswith("1|"),
         {"sel": sel3, "called": conf3, "mboxes": mb3[:140], "flag": g3,
          "verdict": "结算确认真点(btn_confirm 实点·doConfirm :401-441): PRC_费用结算 5 参(atb930/atc931/atc937/atc932/aae011)→结算行 atc93g='1'(镜像 S04)"})
    AFTER["SETTLE_tc93"] = ora_after("SETTLE_tc93", "tc93", f"atc930={SETTLE}")
    # 撤销双态门·态1: aae214='1' 已确认 → 拦(门在过程内 :3163-3174)
    ora(f"UPDATE tc93 SET aae214='1' WHERE atc930={SETTLE}")
    del1 = dlg3.evaluate("() => { try { btn_delete.onClick(); return 'called'; } catch(e) { return 'THROW ' + e.message.slice(0,80); } }")
    pg.wait_for_timeout(4000)
    mb3b = pg.evaluate(mboxes_js())
    dismiss_boxes(pg)
    gate1 = ora(f"SELECT count(*) FROM tc93 WHERE atc930={SETTLE}")
    out["ora_evidence"].append({"leg": "O3_del_gate", "mboxes": mb3b})
    step("O3c_del_gate_confirmed", gate1 == "1" and "无法删除" in mb3b,
         {"called": del1, "mboxes": mb3b[:200], "rows_left": gate1,
          "verdict": "撤销门态1真点(btn_delete 实点·AAE214='1'): 拦+文案「月费用清单已确认，无法删除，请先撤销结算」逐字(PKG_费用结算 :3163-3174)·行仍在"})
    # 态2: aae214='0' → 物理删
    ora(f"UPDATE tc93 SET aae214='0' WHERE atc930={SETTLE}")
    del2 = dlg3.evaluate("() => { try { btn_delete.onClick(); return 'called'; } catch(e) { return 'THROW ' + e.message.slice(0,80); } }")
    pg.wait_for_timeout(5000)
    mb3c = pg.evaluate(mboxes_js())
    dismiss_boxes(pg)
    gate2 = ora(f"SELECT count(*) FROM tc93 WHERE atc930={SETTLE}")
    out["ora_evidence"].append({"leg": "O3_del_ok", "mboxes": mb3c})
    step("O3d_del_physical", gate2 == "0",
         {"called": del2, "mboxes": mb3c[:140], "rows_left": gate2,
          "verdict": "撤销门态2真点: 目标月 TC93 行物理删=旧系统忠实行为(包体 :3191-3194 DELETE 实锚)·镜像 S06"})
    dlg3.evaluate("() => { try { btn_close.onClick(); } catch(e) {} }")

    # ══ O4 tc93List 审核通过真点(btn_show 全门开窗→条件显示→行选→jsid_pass=PRC_TC93_PASS 7 参) ══
    pg.goto(OLD + "/lemis/pages/td/d/g/tddg_cont.jsp", wait_until="load", timeout=90000)
    pg.wait_for_timeout(5000)
    uu = pg.evaluate(INJ)
    # B 行夹具恢复: O2b PRC_COMMIT_TC93→PRC_SALARYCOMPUTE_SH 按(单元+月+次+证件)匹配把 O00 预置的
    # TC93_B(atc93p='1') 一并翻成 '0'(run5 实弹: nopass=0/pass=2=B行+CHK_HIGH→无行可选)——
    # O4 前重建 B 行 atc93p='1'(待审核态)=tc93Store_nopass 门语义(resetForm :298 条件实锚)
    backup_delete("tc93", f"atc930={TC93_B}", "o4fix")
    ora(f"""INSERT INTO tc93 (atc930, atc900, atb900, atb930, atb931, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93aa, atc93c, atc93x, atc93p, atc93g, aae211, aae217)
      VALUES ({TC93_B}, {T9B}, {TB94}, {UNIT4}, 'W3探针单元', {YM_C}, {YM_C}, 1, {AC_B}, '{NB}', '{IDB}', {UNIT4}, 'W3探针单元', {YM_C}, {YM_C}, '0', 5000, 5000, 5000, '1', '0', '旧经办', '旧机构')""")
    pg.evaluate("""(() => { try { doSelectTb93({atb930: '%s', atb931: 'W3探针单元'}); return 'ok'; } catch(e) { return 'THROW'; } })()""" % UNIT4)
    pg.wait_for_timeout(3000)
    pg.evaluate(setmonth_js("jsid_atc931", YM_C))
    pg.evaluate(setmonth_js("jsid_atc932", YM_C))
    pg.evaluate("() => { try { jsid_atc937.setValue('1'); return 'ok'; } catch(e) { return 'THROW'; } }")
    show4_js = "() => { try { btn_show.onClick(); return 'called'; } catch(e) { return 'THROW ' + e.message.slice(0,80); } }"
    show4 = pg.evaluate(show4_js)
    dlg4 = dlg_open(pg, "tddg_dialog_tc93List", show4_js)
    pg.wait_for_timeout(800)
    wait_store_row(dlg4.evaluate, "tc93Store_nopass", "atc930", str(TC93_B))  # 慢轮守卫(run14 同源)
    pg.wait_for_timeout(400)
    vis4 = dlg4.evaluate("""(() => { try {
      return JSON.stringify({pass_1: jsid_pass_1.domNode.style.display || 'default',
        aaa992: String(aaa992), nopass: getRS('tc93Store_nopass').getRowCount(),
        pass: getRS('tc93Store_pass').getRowCount()});
    } catch(e) { return 'THROW ' + e.message.slice(0,90); } })()""")
    vis4 = json.loads(vis4) if isinstance(vis4, str) and vis4.startswith("{") else {"RAW": str(vis4)}
    selr = dlg4.evaluate("""(() => { try {
      var rs = getRS('tc93Store_nopass');
      var hit = -1;
      for (var i = 0; i < rs.getRowCount(); i++) {
        if (String(getRow('tc93Store_nopass', i).getItemValue('atc930')) == '%s') { hit = i; break; }
      }
      if (hit < 0) return 'NO-MATCH:' + rs.getRowCount();
      var row = getRow('tc93Store_nopass', hit);
      row.setRowSelected(true);
      return 'sel@' + hit + ':' + String(row.getItemValue('atc930')) + '/aa=' + String(row.getItemValue('atc93aa'));
    } catch(e) { return 'THROW ' + e.message.slice(0,80); } })()""" % TC93_B)
    pass4 = dlg4.evaluate("() => { try { jsid_pass.onClick(); return 'called'; } catch(e) { return 'THROW ' + e.message.slice(0,80); } }")
    pg.wait_for_timeout(7000)
    mb4 = pg.evaluate(mboxes_js())
    dismiss_boxes(pg)
    p4 = ora(f"SELECT atc93p||'|'||nvl(aae211,'N') FROM tc93 WHERE atc930={TC93_B}")
    out["ora_evidence"].append({"leg": "O4_pass", "mboxes": mb4, "vis": vis4, "sel": selr})
    step("O4_tc93list_pass", p4.startswith("0|") and vis4.get("pass_1") == "block"
         and str(vis4.get("nopass")) == "1",
         {"show": show4, "vis": vis4, "sel": selr, "called": pass4, "mboxes": mb4[:140], "after": p4,
          "verdict": "审核通过真点(doShowTc93 全门→B 行 setRowSelected→jsid_pass=PRC_TC93_PASS 7 参 atc930 逗号串+bae 五件·包体 :1171-1208 REGEXP_SUBSTR 拆分+PRC_SALARYCOMPUTE_SH 循环): B 行 atc93p='1'→'0'; jsid_pass_1(不校验键)atc937='1'→display block=条件显示真点(新端无此键=真发现①在册); UI 80% 门=nopass 全行集 aa≥1608 过"})
    AFTER["PASS_tc93"] = ora_after("PASS_tc93", "tc93", f"atc930={TC93_B}")

    # ══ O5 tc95_bp 预置+PRC_工资导入提交真点(roster 重建+细项赋值) ══
    ora(f"""INSERT INTO tc95_bp (id, ace100, aae002, atb930, atc937, aac003, aac002, a1, a2, a3, a4)
      VALUES (20990977, {TC95_B}, {YM_C}, {UNIT4}, '1', '姓名', NULL, '基本工资', '年终奖', '累计计税年月', '津贴')""")
    ora(f"""INSERT INTO tc95_bp (id, ace100, aae002, atb930, atc937, aac003, aac002, a1, a2, a3, a4)
      VALUES (20990978, {TC95_B}, {YM_C}, {UNIT4}, '1', '{NB}', '{IDB}', 5000, 1000, {YM_C}, 300)""")
    pg.evaluate(gp_js("PKG_工资发放.PRC_工资导入提交", [str(TC95_B), str(UNIT4), YM_C, "1", U11]))
    g5 = gp_wait(pg)
    pg.wait_for_timeout(2000)
    ace5 = ora_raw(f"SELECT aac003||':'||ace10a FROM tc95_bp WHERE ace100={TC95_B} ORDER BY id")
    fill5 = ora(f"SELECT atc93x||'/'||atc93k||'/'||coalesce(to_char(atc93w12),'N')||'/'||aae002 FROM tc93 "
                f"WHERE aac003='{NB}' AND atb930={UNIT4} AND atc931={YM_C}")  # Oracle 无 LIMIT·n5 count=1 兜唯一
    n5 = ora(f"SELECT count(*) FROM tc93 WHERE aac003='{NB}' AND atb930={UNIT4} AND atc931={YM_C}")
    out["ora_evidence"].append({"leg": "O5_commit95", "gp": g5})
    p5 = fill5.split("/") if fill5 else []
    ok5 = (len(p5) == 4 and float(p5[0]) == 5000 and float(p5[1]) == 1000
           and float(p5[2]) == 300 and p5[3] == str(YM_C) and n5 == "1")
    step("O5_tc95_commit", ok5,
         {"gp": g5, "ace10a": ace5, "fill": fill5, "nb_rows": n5,
          "verdict": "提交真点(proc 直连 getProcedure 5 参=doImport :33-34 同参形): AAE214 门→PRC_工资花名册 roster 重建(预置 B 行必变号=按人域断言 NB 恰 1 行)→表头 AAC003='姓名'(:2428 谓词)→细项赋值(基本工资→ATC93X/年终奖→ATC93K/累计计税年月→AAE002/津贴→ATC93W12·:1780-2100 映射实锚)=5000/1000/300 逐值(镜像 S12)"})
    AFTER["FILL_tc93"] = ora_after("FILL_tc93", "tc93", f"atb930={UNIT4} AND atc931={YM_C} AND aac003='{NB}'")
    AFTER["FILL_tc95"] = ora_after("FILL_tc95", "tc95_bp", f"ace100={TC95_B} ORDER BY id", expect=2)
    # tddg 本页网格读面复核(bp1 高值批次已提交在网)
    qgrid = pg.evaluate("""(() => { try {
      getDS('tc93_bp1Store_ok').setCondition(\"ace10a='1' and ace100=%s\");
      getDS('tc93_bp1Store_ok').setInteraction('REQ-tddg_cont-Q');
      getDS('tc93_bp1Store_ok').query(function(){});
      return 'called';
    } catch(e) { return 'THROW ' + e.message.slice(0,80); } })()""" % BP1_H)
    pg.wait_for_timeout(2500)
    nq = pg.evaluate("() => { try { return String(getRS('tc93_bp1Store_ok').getRowCount()); } catch(e) { return 'THROW'; } }")
    step("O5b_tddg_grid_read", nq == "1",
         {"called": qgrid, "rows": nq,
          "verdict": "tddg 网格读面真点(REQ-tddg_cont-Q·doImp 回调同款查询 ace10a='1'): 高值批次行在网"})

    # ══ O6 tddb 查询+名册弹窗四门链+显示全部+导出等价面 ══
    pg.goto(OLD + "/lemis/pages/td/d/b/tddb_cont.jsp", wait_until="load", timeout=90000)
    pg.wait_for_timeout(5000)
    uu = pg.evaluate(INJ)
    f6 = pg.evaluate(fill_js("form_1", {"atb931": "W3探针单元", "atc931": YM_C}))
    q6 = pg.evaluate("() => { try { btn_query.onClick(); return 'called'; } catch(e) { return 'THROW ' + e.message.slice(0,80); } }")
    wait_store_row(pg.evaluate, "v_ab01_tb90_tb93Store_L", "atb900", str(TB94))  # 慢轮守卫(run14 同源)
    pg.wait_for_timeout(400)
    n6 = pg.evaluate("() => { try { return String(getRS('v_ab01_tb90_tb93Store_L').getRowCount()); } catch(e) { return 'THROW'; } }")
    sel6 = pg.evaluate("""(() => { try {
      var rs = getRS('v_ab01_tb90_tb93Store_L'), hit = -1;
      for (var i = 0; i < rs.getRowCount(); i++) {
        if (String(getRow('v_ab01_tb90_tb93Store_L', i).getItemValue('atb900')) === '%s') { hit = i; break; }
      }
      if (hit < 0) return 'NO-ROW';
      getRow('v_ab01_tb90_tb93Store_L', hit).setRowSelected(true);
      return 'sel@' + hit;
    } catch(e) { return 'THROW ' + e.message.slice(0,80); } })()""" % TB94)
    # 月=YM_C(209906): 名册弹窗 resetForm 条件含 aae002<=atc931(:70 实锚)·t9 行 aae002=209906
    # →YM_C 恰两行在网; form_atc931=form_2 页签独立月件(renderType ATC931·不在 form_1 内
    # ·page_init :32 默认当前月 202612——漏设则门链静默过+弹窗按 202612 查询=0 行假象(run7 实弹))
    m631 = pg.evaluate(setmonth_js("form_atc931", YM_C))
    m637 = pg.evaluate("() => { try { form_atc937.setValue('1'); return 'ok'; } catch(e) { return 'THROW'; } }")
    v631 = pg.evaluate("() => { try { return String(form_atc931.getValue()); } catch(e) { return 'THROW'; } }")
    conf6 = pg.evaluate("() => { try { btn_confirm.onClick(); return 'called'; } catch(e) { return 'THROW ' + e.message.slice(0,80); } }")
    pg.wait_for_timeout(3000)
    mb6 = pg.evaluate(mboxes_js())
    dismiss_boxes(pg)
    dlg6 = dlg_open(pg, "tddb_dialog_export",
                    "() => { try { btn_confirm.onClick(); return 'called'; } catch(e) { return 'THROW ' + e.message.slice(0,80); } }")
    pg.wait_for_timeout(4500)
    wait_store_count(dlg6.evaluate, "tc90Store_grid", 2)  # 慢轮守卫(名册弹窗 2 行)
    pg.wait_for_timeout(300)
    n6b = dlg6.evaluate("() => { try { return String(getRS('tc90Store_grid').getRowCount()); } catch(e) { return 'THROW'; } }")
    all6 = dlg6.evaluate("() => { try { jsid_all.onClick(); return 'called'; } catch(e) { return 'THROW ' + e.message.slice(0,80); } }")
    pg.wait_for_timeout(3000)
    n6c = dlg6.evaluate("() => { try { return String(getRS('tc90Store_grid').getRowCount()); } catch(e) { return 'THROW'; } }")
    # AA90 门双态·态1 无 AA90 → 拦
    exc6 = dlg6.evaluate("() => { try { btn_excel_new.onClick(); return 'called'; } catch(e) { return 'THROW ' + e.message.slice(0,80); } }")
    pg.wait_for_timeout(2500)
    mb6b = pg.evaluate(mboxes_js())
    dismiss_boxes(pg)
    step("O6_tddb_dialog", v631 == YM_C and n6b == "2" and n6c == "2" and "没有设置工资细项" in mb6b,
         {"fill": f6[:150], "q": q6, "rows": n6, "sel": sel6, "confirm": conf6, "m631": m631,
          "v631": v631, "m637": m637, "mboxes": mb6[:120],
          "dlg_rows": n6b, "all_rows": n6c, "excel_new": exc6, "aa90_gate": mb6b[:160],
          "verdict": "tddb 真点链: btn_query(form_1 atb931 like)→行选→btn_confirm 四门链(:148-175 同月同次域: 后续次已生成 atc937+1/暂存人员 TC90 atb90r='2'/前续次(次1跳过)/已核算 atc93g='1' 拦·月族 atc93g='0' 夹具过门)→名册弹窗 resetForm 条件(aae100='1' and atb90r='3' or aae003>=月…)and aae002<=月(:70 实锚·夹具 aae100='1' 前置)→jsid_all 显示全部真点→btn_excel_new AA90 门态1(无 AA90 拦「没有设置工资细项，不允许导出，请到工资项目细项中设置」逐字 :74-81)"})
    # 态2 AA90 夹具前置 → 修改工资细项模板 proc 直连+导出保存 proc 直连(等价面)
    # AA90 真形状(实扫: aaa901=3 字节代码'1'·aaa902=名称·acb208='0')——run8 实弹 ORA-12899
    # AAA901 装不下 8 字节'基本工资'(代码列≠名称列)
    ora(f"""INSERT INTO aa90 (aaa900, atb900, atb930, aaa901, aaa902, aae011, acb208, aae036)
      VALUES ({AA90K}, {TB94}, {UNIT4}, '1', '基本工资', 'jiaq', '0', SYSDATE)""")
    pg.evaluate(gp_js("PKG_工资发放.PRC_修改工资细项模板", [str(UNIT4), YM_C, YM_C, "1"], ["varchar"]))
    g6t = gp_wait(pg)
    pg.evaluate(gp_js("PKG_工资发放.prc_工资名册导出保存", [str(UNIT4), "", YM_C, YM_C, "1", "0", U11]))
    g6e = gp_wait(pg)
    out["ora_evidence"].append({"leg": "O6_export_procs", "tpl": g6t, "exp": g6e})
    # run9 课: wire JSON appCode 是字符串 "1"(服务器原样)——断言必须 str() 归一(==1 int 恒假)
    step("O6b_export_procs", isinstance(g6t, dict) and str(g6t.get("appCode")) == "1"
         and isinstance(g6e, dict) and str(g6e.get("appCode")) == "1",
         {"tpl_proc": g6t, "exp_proc": g6e,
          "verdict": "导出 proc 直连等价面(AA90 夹具前置·月=YM_C 同弹窗): PRC_修改工资细项模板 4 参(OutParameter varchar·para[0] 模板变动拦 :82-95 实锚)+prc_工资名册导出保存 7 参(:96-102 形)——文件生成面(specialExport2 下载)候批=键册记档; UI AA90 门态2 过=proc 双 appCode=1"})
    dlg6.evaluate("() => { try { btn_close.onClick(); } catch(e) {} }")

    # ══ O7 tdix 按应发/按实发双键真点(数值逐列) ══
    pg.goto(OLD + "/lemis/pages/td/i/x/tdix_cont.jsp", wait_until="load", timeout=90000)
    pg.wait_for_timeout(5000)
    uu = pg.evaluate(INJ)
    pg.evaluate("""(() => { try { doSelectTb93({atb930: '%s', atb931: 'W3探针单元'}); return 'ok'; } catch(e) { return 'THROW'; } })()""" % UNIT4)
    pg.wait_for_timeout(1500)
    b7 = pg.evaluate(setmonth_js("jsid_begin", MROWS[0][0]))
    e7 = pg.evaluate(setmonth_js("jsid_end", MROWS[-1][0]))
    c1 = pg.evaluate("() => { try { jsid_create1.onClick(); return 'called'; } catch(e) { return 'THROW ' + e.message.slice(0,80); } }")
    pg.wait_for_timeout(6000)
    mb7 = pg.evaluate(mboxes_js())
    dismiss_boxes(pg)
    pj1 = ora(f"SELECT coalesce(to_char(gzze),'N')||'/'||gzys||'/'||coalesce(to_char(pjgz),'N') "
              f"FROM tc93_pjgz WHERE atb930={UNIT4} AND aac003='{NA}' AND rownum=1")
    p1 = pj1.split("/") if pj1 else []
    ok1 = (len(p1) == 3 and p1[0] != "N" and p1[2] != "N"
           and float(p1[0]) == 9300 and float(p1[1]) == 3 and float(p1[2]) == 3100)
    step("O7a_tdix_lb1", ok1,
         {"begin": b7, "end": e7, "called": c1, "mboxes": mb7[:100], "pjgz_NA": pj1,
          "verdict": "按应发真点(jsid_create1 实点·lb=1 nzj=0): PRC_按单位计算平均工资(全单元 DELETE 重建 :12 实锚)→NA 行 gzze=9300/gzys=3/pjgz=3100 逐列(月段窗 ksny~jsny 内 3 行 sum(aa)·GZYS=count(distinct aae002) 窗内·S19 口径)"})
    AFTER["PJGZ_lb1"] = ora_after("PJGZ_lb1", "tc93_pjgz",
                                  f"atb930={UNIT4} AND aac003='{NA}' AND rownum=1")
    c2 = pg.evaluate("() => { try { jsid_create2.onClick(); return 'called'; } catch(e) { return 'THROW ' + e.message.slice(0,80); } }")
    pg.wait_for_timeout(6000)
    mb7b = pg.evaluate(mboxes_js())
    dismiss_boxes(pg)
    pj2 = ora(f"SELECT coalesce(to_char(gzze),'N')||'/'||gzys||'/'||coalesce(to_char(pjgz),'N') "
              f"FROM tc93_pjgz WHERE atb930={UNIT4} AND aac003='{NA}' AND rownum=1")
    out["ora_evidence"].append({"leg": "O7_tdix", "mboxes": [mb7, mb7b]})
    p2 = pj2.split("/") if pj2 else []
    ok2 = (len(p2) == 3 and p2[0] != "N" and p2[2] != "N"
           and float(p2[0]) == 8700 and float(p2[1]) == 3 and float(p2[2]) == 2900)
    step("O7b_tdix_lb2", ok2,
         {"called": c2, "mboxes": mb7b[:100], "pjgz_NA": pj2,
          "verdict": "按实发真点(jsid_create2 实点·lb=2): NA 行 gzze=8700/gzys=3/pjgz=2900(S20 绝对值镜像·月族 x=aa-200=2800/2900/3000)——gzze=gzys*pjgz 内部一致"})
    AFTER["PJGZ_lb2"] = ora_after("PJGZ_lb2", "tc93_pjgz",
                                  f"atb930={UNIT4} AND aac003='{NA}' AND rownum=1")
    q7 = pg.evaluate("""(() => { try {
      getDS('tc93_pjgzStore_1').setCondition(' atb930=%s');
      getDS('tc93_pjgzStore_1').setInteraction('REQ-ea143cb5a32f48288ab1b6effc573f9c');
      getDS('tc93_pjgzStore_1').query(function(){});
      return 'called';
    } catch(e) { return 'THROW ' + e.message.slice(0,80); } })()""" % UNIT4)
    wait_store_count(pg.evaluate, "tc93_pjgzStore_1", 2)  # 慢轮守卫
    pg.wait_for_timeout(300)
    n7 = pg.evaluate("() => { try { return String(getRS('tc93_pjgzStore_1').getRowCount()); } catch(e) { return 'THROW'; } }")
    step("O7c_tdix_read", n7 == "2",
         {"called": q7, "rows": n7,
          "verdict": "刷新读面真点(REQ-ea143cb5 tc93_pjgzStore_1·tdix_cont.js:39 同 REQ): 网格行在网(镜像 S21)"})
    backup_delete("tc93_pjgz", f"atb930={UNIT4}", "o7cl")

    # ══ O8 tddx 补偿金+insert 腿+修改腿+确认腿 ══
    pg.goto(OLD + "/lemis/pages/td/d/x/tddx_cont.jsp", wait_until="load", timeout=90000)
    pg.wait_for_timeout(5000)
    uu = pg.evaluate(INJ)
    row8 = {"atc900": str(T9A), "atb930": str(UNIT4), "aab001": str(UNIT4), "aab004": "W3探针单元",
            "atb931": "W3探针单元", "aac001": str(AC_A), "aac002": IDA, "aac003": NA, "aac004": "1",
            "atc90b": "2098-06-15", "atc90i": "2099-06-15", "bbb001": ""}
    add8 = pg.evaluate("() => { try { jsid_add.onClick(); return 'called'; } catch(e) { return 'THROW ' + e.message.slice(0,80); } }")
    sel8 = pg.evaluate("""(() => { try {
      jsid_atd049.setValue('1');
      doSelectTc90(%s);
      return 'called';
    } catch(e) { return 'THROW ' + e.message.slice(0,90); } })()""" % json.dumps(row8))
    pg.wait_for_timeout(6000)
    back8 = pg.evaluate("""(() => { try {
      var r = getRow('td04Store', 0);
      var g = function(k) { try { return String(r.getItemValue(k)); } catch(e) { return '?'; } };
      var wg = function(id) { try { var w = dijit.byId(id); return String(w.getValue()); } catch(e) { return '?'; } };
      return JSON.stringify({atd041: g('atd041'), atd044: g('atd044'), atd045: g('atd045'),
        atd042: g('atd042'), atd043: g('atd043'), atd04a: g('atd04a'), atd04b: g('atd04b'),
        atb90y: g('atb90y'),
        wg_atd041: wg('jsid_atd041'), wg_atd043: wg('jsid_atd043'), wg_atd044: wg('jsid_atd044')});
    } catch(e) { return 'THROW ' + e.message.slice(0,90); } })()""")
    back8 = json.loads(back8) if isinstance(back8, str) and back8.startswith("{") else {"RAW": str(back8)}
    # atd04c 收取方式: td04Store.ds.js nullable=false 必录(tddx_cont.jsp :151 码表下拉
    # lemis_codelist_atd04c·PRC_计算补偿金 8 出不含此件=doSelectTc90 回填不到)——
    # run10 实弹「[收取方式]校验未通过」拦 jsid_save; 业务真值域 '1'/'0'(PG td04 实扫)
    # aae002 费用结算年月: 同必录(NUMBER 6·:40 页面语义=当月 yyyyMM)——run11 实弹第二道门;
    # 取 YM_C 与 S 侧 td04 夹具同值(norm TD04_CONFIRM twin 同键等值·probe_write_W4 :222 实锚)
    fill8 = pg.evaluate(fill_js("jsid_form", {"atd04c": "1", "aae002": int(YM_C)}))
    # bbb001 银行账号: 服务端元数据校验(-30050 LemisBusinessMgr.validate 扫非 pk 全
    # nullable=false·W1 先例证 INSERT 分支 pk 先发号免扫[aa99 同形 nullable=false 无 pk
    # save 成功])→剩 bbb001 唯一空档; 无控件(不在 jsid_form)→row.setItemValue 直置。
    # 生产实锚: 2026-04~08 近行(aae114='1')bbb001 全=19 位银行卡号非空(57 NULL 行=旧数据/
    # 导入通道产物)→现行 UI 保存形状即带 bbb001; S 侧 API 面无此件(norm TD04_INSERT 豁免)
    fill8b = pg.evaluate("""(() => { try {
      getRow('td04Store', 0).setItemValue('bbb001', '6222000000000000000');
      return 'set@' + String(getRow('td04Store', 0).getItemValue('bbb001')).slice(0, 6);
    } catch(e) { return 'THROW ' + e.message.slice(0,60); } })()""")
    save8 = pg.evaluate("() => { try { jsid_save.onClick(); return 'called'; } catch(e) { return 'THROW ' + e.message.slice(0,80); } }")
    pg.wait_for_timeout(6000)
    mb8 = pg.evaluate(mboxes_js())
    dismiss_boxes(pg)
    ins8 = ora_raw(f"SELECT atd040||'/'||atd041||'/'||atd043||'/'||atd042||'/'||aae114 FROM td04 "
                   f"WHERE atc900={T9A} AND atd040<>{TD04K}")
    out["ora_evidence"].append({"leg": "O8_comp_insert", "add": add8, "mboxes": mb8, "backfill": back8})
    step("O8a_comp_insert", len(ins8) == 1 and back8.get("atd043") not in ("", "?", "null", "undefined"),
         {"add": add8, "sel": sel8, "backfill": back8, "fill": fill8[:150], "fill_bbb": fill8b, "save": save8, "mboxes": mb8[:120], "insert_row": ins8[0] if ins8 else None,
          "verdict": "补偿金真点+insert 腿(jsid_add=doAdd→resetForm addRow __state:new :287-288/:417-419 实锚→doSelectTc90 程序化选合同→PRC_计算补偿金 3 入 8 出 $ 分隔回填 :293-338→atd04c 收取方式 fill='1'(必录·ds nullable=false·PRC 8 出不含=run10 校验拦实弹)+aae002 fill=YM_C(run11 第二道门)+bbb001 row 直置(run12 -30050 服务端元数据校验第三道门·生产近行实锚)→jsid_save 真点=isModifiedAndValidate(jsid_form)+REQ-f779089b save); quicksearch 限 atb90r='5' 终止合同=UI 过滤(proc 无此限)=覆盖面差异如实记; 新端 API 层 insert vs 旧端 UI 全腿=键册 #13 记档"})
    if ins8:
        AFTER["TD04_INSERT"] = ora_after("TD04_INSERT", "td04", f"atd040={ins8[0].split('/')[0]}")
        INS8K = ins8[0].split("/")[0]
    else:
        INS8K = "0"
    # 修改腿(tab2 行级 setItemValue+REQ 同号 verbatim save·镜像 S26 21060→21061)
    # 夹具行三件齐补(diag_o8b.py wire 实文定谳): ①aae114='0'+aae011=会话经办人
    # (doQuery1 :205 createCondition 附加 HQL)②aae036=TRUNC(SYSDATE)——jsid_aae036_b/e
    # 经办日期起止控件页面 init 自动默认当日窗(wire 实文 condition="atb931=... AND
    # aae036 >= to_date(当日 0 点) AND aae036 < to_date(次日)"·夹具 NULL=窗外 NO-ROW
    # =run16-18 三连根因; atb90a/atb90y 非 td04 列被 createCondition 按目标 store 字段
    # 白名单忽略=诊断反证)
    ora(f"UPDATE td04 SET aae114='0', aae011='{U11}', aae036=TRUNC(SYSDATE) WHERE atd040={TD04K}")
    pg.evaluate("""(() => { try {
      doSelectTb93({atb930: '%s', atb931: 'W3探针单元', atb90a: '50', atb90y: '1'});
      return 'ok';
    } catch(e) { return 'THROW'; } })()""" % UNIT4)
    pg.wait_for_timeout(1500)
    q8 = pg.evaluate("() => { try { jsid_query1.onClick(); return 'called'; } catch(e) { return 'THROW ' + e.message.slice(0,80); } }")
    pg.wait_for_timeout(600)
    wait_store_row(pg.evaluate, "td04Store_no", "atd040", str(TD04K))  # 慢轮守卫(修改腿行在网)
    pg.wait_for_timeout(400)
    mod8 = pg.evaluate("""(() => { try {
      var rs = getRS('td04Store_no'), hit = -1;
      for (var i = 0; i < rs.getRowCount(); i++) {
        if (String(getRow('td04Store_no', i).getItemValue('atd040')) === '%s') { hit = i; break; }
      }
      if (hit < 0) return 'NO-ROW';
      var row = getRow('td04Store_no', hit);
      row.setItemValue('atd043', '21061');
      getDS('td04Store_no').setInteraction('REQ-f779089b55d84503869fe4a06ba7e77b');
      getDS('td04Store_no').save(function(){});
      return 'saved@' + hit;
    } catch(e) { return 'THROW ' + e.message.slice(0,80); } })()""" % TD04K)
    pg.wait_for_timeout(5000)
    v43 = ora(f"SELECT atd043 FROM td04 WHERE atd040={TD04K}")
    step("O8b_td04_modify", v43.startswith("21061"),
         {"q": q8, "mod": mod8, "after": v43,
          "verdict": "修改腿(REQ-f779089b 同号 verbatim·行级 setItemValue→save=UPDATE): 夹具 atd043 21060→21061(镜像 S26·数值断言防尾零)"})
    # 确认腿(jsid_confirm 真点+MessageBox.confirm→aae114='1'+七件·O 侧独有面=键册 #14 候带)
    selc8 = pg.evaluate("""(() => { try {
      var rs = getRS('td04Store_no'), hit = -1;
      for (var i = 0; i < rs.getRowCount(); i++) {
        if (String(getRow('td04Store_no', i).getItemValue('atd040')) === '%s') { hit = i; break; }
      }
      if (hit < 0) return 'NO-ROW';
      getRow('td04Store_no', hit).setRowSelected(true);
      return 'sel@' + hit;
    } catch(e) { return 'THROW ' + e.message.slice(0,80); } })()""" % TD04K)
    conf8 = pg.evaluate("() => { try { jsid_confirm.onClick(); return 'called'; } catch(e) { return 'THROW ' + e.message.slice(0,80); } }")
    pg.wait_for_timeout(1500)
    cf8 = confirm_true(pg)
    pg.wait_for_timeout(5000)
    c8 = ora(f"SELECT aae114||'|'||nvl(aae111,'N')||'|'||nvl(aae117,'N')||'|'||nvl(aae119,'N') FROM td04 WHERE atd040={TD04K}")
    out["ora_evidence"].append({"leg": "O8_confirm", "confirm_box": cf8})
    step("O8c_td04_confirm", c8.startswith("1|") and "N|N|N" not in c8,
         {"sel": selc8, "called": conf8, "box": cf8, "after": c8,
          "verdict": "确认腿真点(jsid_confirm 实点+MessageBox.confirm 确定实点·doConfirm :57-104): 行 aae114='1'+七件审计面(aae111/117/136/119/120/122)——O 侧独有面(新端 UI 无确认键=API 覆盖面差异键册 #14 如实记)"})
    AFTER["TD04_CONFIRM"] = ora_after("TD04_CONFIRM", "td04", f"atd040={TD04K}")
    # tddx 清场(td04 夹具+insert 行·备份先行)
    backup_delete("td04", f"atd040={TD04K} OR atd040={INS8K}", "o8cl")

    # ══ O9 azba 哨兵(267 O6 同形) ══
    pg.goto(OLD + "/lemis/pages/az/b/a/azba_cont.jsp", wait_until="load", timeout=90000)
    pg.wait_for_timeout(5000)
    uu = pg.evaluate(INJ)
    pg.evaluate("""(() => { try {
      getDS('ac01Store').setCondition('aac001 = 16654');
      getDS('ac01Store').setInteraction('REQ-azba_cont-ac01Store-Query');
      getDS('ac01Store').query(function(){});
      return 'called';
    } catch(e) { return 'THROW ' + e.message.slice(0,80); } })()""")
    pg.wait_for_timeout(600)
    wait_store_row(pg.evaluate, "ac01Store", "aac001", "16654")  # 慢轮守卫
    pg.wait_for_timeout(400)
    KV_AZBA = {"aae005": "13300002470", "aae00c": "13384467559", "cab299": "220100000000",
               "aac013": "2", "aae00p": "1", "aae00r": "0"}
    bind9 = pg.evaluate("""(() => { try {
      var row = getRow('ac01Store', 0);
      if (!row || String(row.getItemValue('aac001')) !== '16654') return 'NO-ROW';
      root_1_3.getBinding().bind(row);
      return 'bound:' + String(row.getItemValue('aae005'));
    } catch(e) { return 'THROW ' + e.message.slice(0,80); } })()""")
    set9 = pg.evaluate(fill_js("root_1_3", KV_AZBA))
    save9 = pg.evaluate("() => { try { doSave(); return 'called'; } catch(e) { return 'THROW ' + e.message.slice(0,80); } }")
    pg.wait_for_timeout(3500)
    mb9 = pg.evaluate(mboxes_js())
    v9 = ora(f"SELECT aae005 FROM ac01 WHERE aac001=16654")
    out["ora_evidence"].append({"leg": "O9_azba", "mboxes": mb9, "set": set9})
    step("O9_azba_sentinel", v9 == "13300002470",
         {"bind": bind9, "set": set9[:200], "save": save9, "after": v9, "mboxes": mb9[:90],
          "verdict": "azba 哨兵真点(267 同形): widget 六件 setValue(⑧族必录墙)→doSave(REQ-Save)→ac01.aae005 翻转"})
    ora(f"UPDATE ac01 SET aae005='13333333333', aae00c=NULL, cab299=NULL, aac013=NULL, "
        f"aae00p=NULL, aae00r=NULL WHERE aac001=16654")
    v9r = ora(f"SELECT aae005||'|'||nvl(aae00c,'N')||'|'||nvl(cab299,'N')||'|'||nvl(aac013,'N')||'|'||nvl(aae00p,'N')||'|'||nvl(aae00r,'N') FROM ac01 WHERE aac001=16654")
    step("O9b_azba_restore", v9r == "13333333333|N|N|N|N|N",
         {"restored": v9r, "note": "azba 还原: SQL 六件复原(哨兵回基态)"})

    # ══ O10 终态零残留(UNIT4 域八表+tc95+td04+aa99+bp1+aa90 全零·先备份后删=批尾全收) ══
    for t, wsql in [("tc95_bp", f"ace100 IN ({BP1_H},{BP1_L},{TC95_B})"),
                    ("tc93_bp1", f"ace100 IN ({BP1_H},{BP1_L})"),
                    ("tc93_pjgz", f"atb930={UNIT4}"),
                    ("tc93", f"atb930={UNIT4}"),
                    ("td04", f"atc900 IN (SELECT atc900 FROM tc90 WHERE atb930={UNIT4}) OR atd040={TD04K}"),
                    ("aa99", f"aaa990={AA99K}"),
                    ("aa90", f"aaa900={AA90K} OR atb930={UNIT4}"),
                    ("tc90", f"atb930={UNIT4}"),
                    ("tb90", f"atb900={TB94}"),
                    ("tb93", f"atb930={UNIT4}"),
                    ("ab01", f"aab001={UNIT4}"),
                    ("ac01", f"aac001 IN ({AC_A},{AC_B})")]:
        f, n, nd = backup_delete(t, wsql, "o10final")
    final = {
        "tc93_u4": int(ora(f"SELECT count(*) FROM tc93 WHERE atb930={UNIT4}")),
        "bp1_res": int(ora(f"SELECT count(*) FROM tc93_bp1 WHERE ace100 IN ({BP1_H},{BP1_L})")),
        "tc95_res": int(ora(f"SELECT count(*) FROM tc95_bp WHERE ace100={TC95_B}")),
        "pjgz_u4": int(ora(f"SELECT count(*) FROM tc93_pjgz WHERE atb930={UNIT4}")),
        "td04_res": int(ora(f"SELECT count(*) FROM td04 WHERE atd040={TD04K} OR atd040={INS8K}")),
        "aa99_fx": int(ora(f"SELECT count(*) FROM aa99 WHERE aaa990={AA99K}")),
        "aa90_fx": int(ora(f"SELECT count(*) FROM aa90 WHERE aaa900={AA90K}")),
        "tc90_u4": int(ora(f"SELECT count(*) FROM tc90 WHERE atb930={UNIT4}")),
        "tb90_u4": int(ora(f"SELECT count(*) FROM tb90 WHERE atb900={TB94}")),
        "tb93_u4": int(ora(f"SELECT count(*) FROM tb93 WHERE atb930={UNIT4}")),
        "ab01_u4": int(ora(f"SELECT count(*) FROM ab01 WHERE aab001={UNIT4}")),
        "ac01_fx": int(ora(f"SELECT count(*) FROM ac01 WHERE aac001 IN ({AC_A},{AC_B})")),
        "ac": ora(f"SELECT aae005 FROM ac01 WHERE aac001=16654"),
        "pgerr": [e for e in errs if "getConstructTree" not in e],
    }
    out["final"] = final
    step("O10_final_zero_residue",
         all(v == 0 for k, v in final.items() if k not in ("pgerr", "ac")) and final["ac"] == "13333333333",
         dict(final, pgerr_note="pageerror 全程台账随附申报(wire 旁响同源·268 新规)·非判据"))
    ctx.close()
    b.close()

json.dump(AFTER, open(f"{W}/ora_after_w3.json", "w"), ensure_ascii=False, indent=1)
print("AFTER faces:", sorted(AFTER.keys()), "-> work/ddcp269/ora_after_w3.json")
print("VERDICT:", "PASS" if all(s["ok"] for s in out["steps"]) else "FAIL")
