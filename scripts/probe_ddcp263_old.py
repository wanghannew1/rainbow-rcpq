#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe_ddcp263_old.py — 263 R-W1·W1 22 键旧侧(8091)O 链真点(五步法②旧侧半·266 ④)
六 GRIDS 族+azaa/azab 旧 UI 全链: 与 S 链(probe_write_W2.py)同输入夹具逐族落库→
AFTER 全列快照 work/ddcp263/ora_after_w1.json → w1_norm.py 双侧终 VERDICT。

考据锚(w1_keymap.md·266 增补 1a 节 dialog REQ 面): 旧端新增腿走 **dialog 页面 REQ**
(tdgb_dialog_addmodify:132 / tdgc_dialog_addmodify:63 / tdgg_dialog_addmod:65 /
tdgh_dialog:31=REQ-0d95e101...), cont.js 同名 Save REQ 实为删除腿挂点(tdgb_cont:135);
tdgi 无新增键(JSP 全文仅 btn_save_1·程序化 addRow+grid save 等价面=257 O03b 记档先例);
tdgj rowEdit 行编辑(jsid_grid edit singleClickEdit·程序化 row.setItemValue 等价面→REQ-bbfe0e46);
azaa/azab QuickSearch setSelectRow→onSelect 全链(257 先例等价面)。

驱动面(widget jsid 实锚·JSP 逐件核):
- tdgb dialog: form_1(aa94Store_form)+id_aaa941/100/942/943/946/947/944/945+btn_save
- tdgc dialog: form_1(aa95Store_form)+输入件无 jsid(auto-id→getDescendants 绑定名匹配)+btn_save
- tdgg dialog: jsid_form(aa98Store)+jsid_aaa982/983/984/985/986(985_1/986_1=公积金同 renderType
  双件·绑定名同·首中即社保件)+id_aaa987/988+jsid_save
- tdgh dialog: id_form(aa99Store)+全 auto-id(getBinding().name 通用填充)+id_save
- azaa/azab: jsid_form(ab01Store)+qs_aab004+jsid_save(JSP: azaa_cont.jsp:41/46/322·azab:34/36/29)

夹具(与 S 链同输入): aa94 aaa941='1'+aaa942=0.251→改 0.30 / aa95 aaa951=28+aaa100=229900000000
/ aa98 aaa981='1'+aaa982=251123(旧 dialog 必录族 983/984/985/986+2099 带窗口=输入面差异·登记)
/ aa99 tdgh aaa992=2510+aae013(旧 dialog 必录 996/997=输入面差异·登记) / aa99 tdgi aaa992=251123
/ aa03 aaa030=4 行 aaa032 / ab01 夹具单位 aab001=20991202(克隆 unit21 全列形状·批始插·批尾删)。
恒行: 凭据零字面量(JSESSIONID 从指导方 cookie 文件只读直用·禁复制回写入库); 清场=pk/键集谓词
+删前全列 TSV 行级备份(卫规③·ORA 侧备份=DdcpExec257 TSV 落 work/ddcp263_auto/); 只打 8091。
输出: work/ddcp263/old_side_w1_realpoint.json + ora_after_w1.json
"""
import json, os, subprocess, sys, time
import urllib.request
from playwright.sync_api import sync_playwright

OLD = "http://localhost:8091/rcpq"
W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp263"
BAK = "/home/ubuntu/github/rainbow-rcpq/work/ddcp263_auto"
CJ = os.environ.get("COOKIE", "/home/ubuntu/github/rainbowpq/work/cj_8091_263.txt")  # 指导方交接(只读)
OJ = "/home/ubuntu/github/rainbowpq/src/main/webapp/WEB-INF/lib/ojdbc14.jar"
DB = "/home/ubuntu/github/rainbow-rcpq/scripts/db"
FIX_UNIT = 20991201  # 与 S 侧 probe_write_W2 夹具同键(twin 家族 pk 相等断言)
MARK = {
    "tdgb": ("aa94", "aaa940", "aaa942 IN (0.251, 0.30, 0.25) AND (aaa947=301231 OR aaa947=991231 OR aaa947 IS NULL)"),
    "tdgc": ("aa95", "aaa950", "aaa951=28 AND aaa100='229900000000'"),
    "tdgg": ("aa98", "id", "aaa981='1' AND (aaa982=251123 OR aaa987=300101)"),
    "tdgh": ("aa99", "aaa990", "aae013='wcp251tdgh' AND (aaa996=300101 OR aaa996=20990101)"),
    "tdgi": ("aa99", "aaa990", "aaa991='2' AND aaa992=251123"),
}

def ora(sql):
    r = subprocess.run(["java", "-cp", ".:" + OJ, "DdcpExec257", sql],
                       capture_output=True, text=True, cwd=DB, timeout=120)
    if "ERROR" in r.stdout:
        raise RuntimeError("ORA FAIL: " + r.stdout[:300])
    return "\n".join(ln for ln in r.stdout.splitlines()
                     if ln and not ln.startswith("OK query")).strip()

def ora_raw(sql):
    """不 strip 尾部制表符的原始行(全列 dump 用——尾列 NULL 的空槽不能丢·列数对齐赖此)"""
    r = subprocess.run(["java", "-cp", ".:" + OJ, "DdcpExec257", sql],
                       capture_output=True, text=True, cwd=DB, timeout=120)
    if "ERROR" in r.stdout:
        raise RuntimeError("ORA FAIL: " + r.stdout[:300])
    return [ln for ln in r.stdout.splitlines()
            if ln and not ln.startswith("OK query")]

_COLS = {}
def ora_cols(table):
    if table not in _COLS:
        r = ora(f"SELECT column_name FROM user_tab_columns "
                f"WHERE table_name='{table.upper()}' ORDER BY column_id")
        _COLS[table] = [ln for ln in r.splitlines() if ln]
    return _COLS[table]

def ora_pk(table, pkcol, where):
    r = ora(f"SELECT {pkcol} FROM {table} WHERE {where}")
    lines = [x for x in r.splitlines() if x]
    assert len(lines) == 1, f"{table} 定位非单行({len(lines)}): {where!r} -> {r[:150]}"
    return lines[0]

def backup_delete(table, where, tag):
    """卫规③(ORA 侧变体): 删前 SELECT 全列 TSV 行级备份落 work/ddcp263_auto/·行数入步。
    (备份走 DdcpExec257 TSV·非 psql \\copy——本侧表在 ORA, PG 库无同名表)"""
    os.makedirs(BAK, exist_ok=True)
    f = f"{BAK}/{time.strftime('%H%M%S')}_{tag}_{table}.tsv"
    cols = ora_cols(table)
    rows = "\n".join(ora_raw(f"SELECT {', '.join(cols)} FROM {table} WHERE {where}"))
    n = len([x for x in rows.splitlines() if x]) if rows else 0
    with open(f, "w") as fh:
        fh.write("\t".join(c.lower() for c in cols) + "\n")
        if rows:
            fh.write(rows + "\n")
    d = ora(f"DELETE FROM {table} WHERE {where}")
    nd = d.split("=")[-1] if d.startswith("OK") else d
    return f, n, nd

def ora_after(tag, table, where):
    """五步法③ AFTER 全列快照(显式列 TSV·11g 无 JSON 函数)→单行 dict(小写列名)"""
    cols = ora_cols(table)
    sel = ", ".join(f'{c} AS "{c.lower()}"' for c in cols)
    lines = ora_raw(f"SELECT {sel} FROM {table} WHERE {where}")
    assert len(lines) == 1, f"{tag} dump 非单行({len(lines)}): {where!r} :: {r[:150]}"
    vals = lines[0].split("\t")
    assert len(vals) == len(cols), (f"{tag} 列数 {len(vals)}!={len(cols)}(值含制表符/断列?) :: "
                                    f"ncols={len(cols)} raw0={lines[0][:220]!r}")
    return {c.lower(): v for c, v in zip(cols, vals)}

out = {"steps": [], "ora_evidence": []}
def step(name, ok, detail):
    out["steps"].append({"step": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + " :: " + json.dumps(detail, ensure_ascii=False)[:460], flush=True)
    json.dump(out, open(W + "/old_side_w1_realpoint.json", "w"), ensure_ascii=False, indent=1)
    if not ok:
        raise SystemExit(f"FAIL-FAST @ {name}")

def jsid_from_cookie():
    for ln in open(CJ):
        if "JSESSIONID" in ln and not ln.startswith("#"):
            return ln.strip().split("\t")[-1]
    raise SystemExit("cookie 文件无 JSESSIONID: " + CJ)

# ══ O00 cookie 活性预检(SESSION-TIMEOUT fail-fast·不猜口令不重登) ══
req = urllib.request.Request(OLD + "/lemis/pages/td/g/b/tdgb_cont.jsp",
                             headers={"Cookie": "JSESSIONID=" + jsid_from_cookie()})
body = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
step("O00_cookie_live", "SESSION-TIMEOUT" not in body, {"size": len(body), "cj": CJ})

# ══ O00b 批始重入(标记键集抓存量→备份先行清·防上轮 crash 残留) ══
for fam, (tbl, pkcol, where) in MARK.items():
    try:
        pk = ora_pk(tbl, pkcol, where)
        f, nb, nd = backup_delete(tbl, f"{pkcol}={pk}", "o00re_" + fam)
        step(f"O00b_reentry_{fam}", True, {"reentered_pk": pk, "backup": os.path.basename(f), "rows": nb})
    except AssertionError:
        step(f"O00b_reentry_{fam}", True, {"reentered": "无存量(首轮)"})
ora("UPDATE aa03 SET aaa032=NULL WHERE aaa030=4 AND aaa032='wcp251tdgj'")
# ab01 夹具单位(与 S 侧 AZAA/AZAB 行同形: aab004='2099审计单位'·aab00e='99'·树列 id/parentid/
# ordernum 与盖章列 aae019/020/036 全 NULL=pg_after_w1.json AZAA_mod 实锚·ab01Store 主键=aab001
# (ds.js primaryKey 实锚)故树列可 NULL 而旧侧 Update 仍按 aab001 定位)——批始插·批尾删
cols_b = ora_cols("ab01")
FIX_ID = "wcp263aznode" + "z" * 33  # 45 字树 id(run11 实锚: id NULL→旧侧 Update 服务端
       # SELECT INTO -30032 ORA-01403 未找到任何数据→树 id 必填=差异⑩ S 侧 NULL)
ovr = {"AAB001": str(FIX_UNIT), "AAB004": "'2099审计单位'", "AAB00A": "'20991299'",
       "AAB00E": "'99'", "AAB998": "NULL", "ID": f"'{FIX_ID}'", "PARENTID": "parentid",
       "ORDERNUM": f"'{FIX_ID}'", "AAE019": "NULL", "AAE020": "NULL", "AAE036": "NULL",
       # 以下=S 行同形 NULL 覆写(消差)·仅限 nullable=true 列——AAB301/AAB019/AAB020/AAE006
       # 四列旧侧 POJODS validate 必录(ab01Store.ds.js nullable=false 实锚·run17 NULL 即 -30050
       # 实证)=保留 unit21 克隆真值=差异⑪·S ''空串过新侧
       "AAA021": "NULL", "AAA030": "NULL", "AAA031": "NULL", "HASCHILD": "NULL",
       "ISVALID": "NULL"}
ff, nbf, ndf = backup_delete("ab01", "id LIKE 'wcp263aznode%' OR aab001 IN (20991201,20991202)",
                            "o00ab01pre")  # 探针专属谓词(合成 id 前缀+双夹具键·20991202=旧 FIX_UNIT 残行)
ora(f"INSERT INTO ab01 SELECT {', '.join(ovr.get(c, c) for c in cols_b)} FROM ab01 WHERE aab001=21")
ab06_pre = ora("SELECT COALESCE(max(id),0) FROM ab06")
base = {
    "aa03_4": ora("SELECT coalesce(aaa032,'<NULL>') FROM aa03 WHERE aaa030=4"),
    "ab01_fix": ora(f"SELECT aab001||'|'||aab004||'|'||coalesce(aab998,'-')||'|'||coalesce(id,'-') FROM ab01 WHERE aab001={FIX_UNIT}"),
    "aa99_n": len([x for x in ora("SELECT aaa990 FROM aa99").splitlines() if x]),
    "ab06_pre": ab06_pre,
}
step("O00c_fixtures_ready", base["aa03_4"] == "<NULL>" and base["ab01_fix"].startswith(f"{FIX_UNIT}|2099审计单位|-"),
     dict(base, verdict="旧侧夹具基态就位(aa03 aaa032 NULL·ab01 夹具单位 998备注O)+重入清零"))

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

# 通用填充器(Form.js:widget.getBinding().name 匹配·detailValidate 未过件回显)
# 值内联 JS 源(json.dumps·257 全程形状)——playwright arg 序列化器路径有 refs.set 坑不用;
# 日期件先字符串后 Date 回退
def fill_js(form_name, kv):
    return """(() => {
  var kv = %s;
  var log = [];
  try {
    var form = dijit.byId(%s) || window[%s];
    var ws = form.getDescendants();
    for (var k in kv) {
      var hit = null, how = '';
      try { hit = dijit.byId('id_' + k) || dijit.byId('jsid_' + k) || null; } catch(e0) {}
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
      // NumberTextBox(验 regExp+range+precision/scale 全走 getValue())→字符串/数字优先·Date 仅兜底
      try { hit.setValue(v); okSet = true; } catch(e3) {}
      if (!okSet && typeof v == 'string' && /^\\d{8}$/.test(v)) {
        try { hit.setValue(new Date(parseInt(v.slice(0,4)), parseInt(v.slice(4,6))-1, parseInt(v.slice(6,8)))); okSet = true; }
        catch(e4) { err = e4.message.slice(0,40); }
      }
      var gt = ''; try { gt = String(hit.getDisplayValue ? hit.getDisplayValue() : hit.getValue()); } catch(e5) { try { gt = String(hit.getValue()); } catch(e6) {} }
      var iv = ''; try { iv = (hit.isValid && !hit.isValid()) ? ':INVALID' : ''; } catch(e9) {}
      log.push(k + how + '/' + cls + '=' + gt + iv + (okSet ? '' : '(SET-FAIL ' + err + ')'));
    }
    var dv = '', dt = [];
    try {
      var fails = form.detailValidate();
      if (fails && fails.length) {
        dv = fails.map(function(w){ try { return w.getBinding().name; } catch(e7){ return '?'; } }).join(',');
        for (var j = 0; j < fails.length; j++) {
          try {
            var w2 = fails[j];
            dt.push((w2.getBinding() ? w2.getBinding().name : '?')
              + '{v=' + String(w2.getValue())
              + ',err=' + (function(){ try { return String(w2.getValidator().getErrorMsg ? w2.getValidator().getErrorMsg() : ''); } catch(eE) { return 'noErr'; } })()
              + ',range=' + JSON.stringify(w2.range || null) + ',prec=' + w2.precision + ',scale=' + w2.scale + '}');
          } catch(e10) {}
        }
      } else dv = 'all-pass';
    } catch(e8) { dv = 'dv-THROW ' + e8.message.slice(0,40); }
    log.push('detailValidate=' + dv);
    if (dt.length) log.push('dvDetail=' + dt.join(' '));
  } catch(e){ log.push('THROW ' + e.message.slice(0,80)); }
  return log.join(' || ');
})()""" % (json.dumps(kv, ensure_ascii=False), json.dumps(form_name), json.dumps(form_name))

# dvDetail 解析: field{v=...,err=...,range=...,prec=N,scale=M} → {field: (v, err, prec, scale)}
import re as _re
_DV = _re.compile(r"(\w+)\{v=(.*?),err=(.*?),range=.*?prec=(\d+),scale=(\d+)\}")

def parse_dv(fill_log):
    m = _re.search(r"dvDetail=(.*)", fill_log)
    if not m:
        return {}
    out = {}
    for f, v, err, prec, scale in _DV.findall(m.group(1)):
        out[f] = (v, err, int(prec), int(scale))
    return out

def dv_fail_names(fill_log):
    m = _re.search(r"detailValidate=([^|]*)", fill_log)
    if not m or m.group(1).strip() == "all-pass":
        return []
    return [x.strip() for x in m.group(1).strip().split(",") if x.strip()]

def auto_retry(dlg, form, kv, log):
    """widget 约束自动合规重试(如实登记): scale>0 小数截齐 / prec=6 件 8 位 yyyymmdd→6 位 yymmdd"""
    from decimal import Decimal, ROUND_HALF_UP
    fails = parse_dv(log)
    fix = {}
    for f, (v, err, prec, scale) in fails.items():
        if f not in kv:
            continue
        try:
            if scale > 0 and "." in v:
                fix[f] = str(Decimal(v).quantize(Decimal(10) ** -scale, ROUND_HALF_UP))
            elif prec == 6 and _re.fullmatch(r"\d{8}", v):
                fix[f] = v[2:]
        except Exception:
            pass
    if not fix:
        return log
    kv2 = dict(kv, **fix)
    log += " || RETRY" + dlg.evaluate(fill_js(form, kv2))
    return log

# widget 合法 6 位日期窗(旧件 prec=6·yymmdd 语义)——仅在旧 dialog 必录时补录并登记差异。
# 窗取 300101-301231: 数值高于全部现存窗口(6 位 max 209912·8 位 min 19000101>301231 恒假)
# →doSave 时间交叉 HQL 三分支均不过=必过门(990101 段曾数值落 20150101-20991231 带内=交叉被拦课)
D6 = {"aaa946": "300101", "aaa947": "301231", "aaa987": "300101",
      "aaa988": "301231", "aaa996": "300101", "aaa997": "301231"}

def pre_diag_js(store, form_jsid, fields):
    """保存前行态+mod+metadata 诊断 JS 源(无参 IIFE·定谳 doSave 静默折返根因:
    getRow(store,0) 空店 throw / isModified 假阴性 / nullable=false 族缺列)。"""
    flds = json.dumps(fields)
    return """(() => { try {
      var rs = getDS('""" + store + """').getRowSet();
      var row = getRow('""" + store + """', 0);
      var r = { n: String(rs.primary.length),
                row: row ? """ + flds + """.concat(['id','__state__']).map(function(k){ return String(row.getItemValue(k)); }).join('|') : 'NO-ROW',
                mod: String((typeof """ + form_jsid + """ !== 'undefined' && """ + form_jsid + """.isModified) ? """ + form_jsid + """.isModified() : '?') };
      var md = page_metadata['body']['dataStores']['""" + store + """']['metaData']['columns'];
      var out = [];
      for (var k in md) { var c = md[k]; var v = row ? row.getItemValue(k) : null; var vs = (v==null?'':String(v));
        if (c.nullable == false || vs.length > 0) out.push(k + '{' + (c.label||'?') + ',null=' + c.nullable + '}=' + vs.slice(0,20)); }
      r.md = out.join('  ');
      return JSON.stringify(r);
    } catch(e) { return 'THROW ' + e.message.slice(0,120); } })()"""

def mboxes_js():
    """点保存后弹窗全文捕获(“数据未发生修改”/交叉拦截提示均走 dialog)。"""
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

def frame_by(pg, frag, tries=24):
    for _ in range(tries):
        for f in pg.frames:
            if frag in f.url:
                return f
        pg.wait_for_timeout(500)
    return None

def click_ok_dialog(pg):
    """MessageBox 确认框→顶层 DialogUtil.getDialogs() buttons[0].onClick()(257 同款)"""
    return pg.evaluate("""() => {
      try {
        var ds = DialogUtil.getDialogs();
        for (var k = ds.length - 1; k >= 0; k--) {
          if (ds[k] && ds[k].buttons && ds[k].buttons.length > 0) {
            ds[k].buttons[0].onClick(); return 'ok:' + k; } }
        return 'no-dialog'; } catch(e){ return 'THROW ' + e.message.slice(0,60); }
    }""")

def save_category_safe():
    """aaa941 codelist 若拒 '1' 的回退类别(数值 clearance·D6 窗 300101 必高于该类现存 max):
    原字符串比较版对 6 位 yymmdd 值恒真=假安全(990101 落 20150101-20991231 数值带内=交叉拦课)"""
    r = ora("SELECT aaa941||'|'||max(to_number(aaa947)) FROM aa94 WHERE aaa100='220100000000' "
            "GROUP BY aaa941 ORDER BY aaa941")
    safe = []
    for ln in r.splitlines():
        if "|" in ln:
            cat, mx = ln.split("|")
            if mx and int(float(mx)) < 300101:
                safe.append(cat)
    return safe

AFTER = {}  # 五步法③ O 侧快照(族→全列 dict·与 pg_after_w1.json 同面对拍)

with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    ctx = b.new_context(viewport={"width": 1700, "height": 1050})
    ctx.add_cookies([{"name": "JSESSIONID", "value": jsid_from_cookie(),
                      "domain": "localhost", "path": "/rcpq"}])
    pg = ctx.new_page()
    errs = []
    net = []
    def _resp(resp):
        try:
            if resp.request.method != "POST":
                return
            body = ""
            try:
                body = resp.text()[:400].replace("\n", " ")
            except Exception:
                body = "?"
            net.append([resp.status, resp.request.post_data[:120] if resp.request.post_data else "", resp.url[-60:], body])
        except Exception:
            pass
    ctx.on("response", _resp)
    pg.on("pageerror", lambda e: errs.append(str(e)[:150]))
    def _rewrite(route):
        route.continue_(url=route.request.url.replace("/rcpq/pages/", "/rcpq/lemis/pages/"))
    ctx.route("**/rcpq/pages/**", _rewrite)

    # ══ O1 TDGB aa94: dialog 新增(id_aaa941 codelist)+修改腿(aaa942 0.251→0.30·S 链同时序) ══
    pg.goto(OLD + "/lemis/pages/td/g/b/tdgb_cont.jsp", wait_until="load", timeout=45000)
    pg.wait_for_timeout(6000)
    uu = pg.evaluate(INJ)
    add = pg.evaluate("() => { try { btn_add.onClick(); return 'add-called'; } catch(e) { return 'THROW ' + e.message.slice(0,60); } }")
    pg.wait_for_timeout(3500)
    dlg = frame_by(pg, "tdgb_dialog_addmodify")
    step("O1a_tdgb_dialog_open", dlg is not None, {"inj": uu, "add": add, "err": errs[:2]})
    # 首选值=与 S 链同输入(aaa941='1'/aaa942=0.251); widget 拒绝即自动合规+登记输入面差异:
    # ①aaa941 codelist 实锚 aa10 AAA941='01'-'12' 无 '1'→ComboBox 拒→回退窗口安全类别
    # ②aaa942 scale=2 拒 0.251→0.25(auto_retry)
    # ③aaa943=可否补结 flag(aa10 AAA943 '0'不可/'1'可·CHAR(1)→旧 UI 录 0.16=数据过长 wire 实锚)
    #   →旧侧径直录 '0'(S 侧 '0.16'=flag 列写比例语义·对照表登记)
    kv = {"aaa941": "1", "aaa942": "0.251", "aaa943": "0", "aaa100": "220100000000"}
    fill = dlg.evaluate(fill_js("form_1", kv))
    if "aaa941=1 " not in fill and "aaa941=1||" not in fill and not fill.startswith("aaa941=1"):
        # codelist 拒 '1' → 窗口安全类别回退(如实登记输入面差异①)
        safe = save_category_safe()
        assert safe, "无窗口安全类别可回退"
        kv = dict(kv, aaa941=safe[0])
        fill = "(fallback " + safe[0] + ") " + dlg.evaluate(fill_js("form_1", kv))
        pg.wait_for_timeout(400)
    fill = auto_retry(dlg, "form_1", kv, fill)  # ②aaa942 scale=2 拒 0.251→0.25(widget 约束登记)
    rest = [f for f in dv_fail_names(fill) if f in D6]
    if rest:
        # ③旧 dialog 必录族=required 空件→widget 合法 6 位窗补录(946/947=旧 yymmdd 语义·登记差异)
        fill += " || D6REQ" + dlg.evaluate(fill_js("form_1", {f: D6[f] for f in rest}))
        pg.wait_for_timeout(400)
    injrow = dlg.evaluate("""(() => {
      try {
        var row = getRow('aa94Store_form', 0);
        var uu = { aae011: top.userunit_aae011 || '', aae017: top.userunit_aae017 || '', aae022: top.userunit_aae022 || '' };
        var kv = { aaa101: '吉林省长春市', aae011: uu.aae011, aae017: uu.aae017, aae022: uu.aae022 };
        var set = [];
        for (var k in kv) {
          if (getDSMetaData && getDSMetaData('aa94Store_form', k)) { row.setItemValue(k, kv[k]); set.push(k); }
        }
        return 'inj[' + set.join(',') + ']=' + row.getItemValue('aaa101') + '/' + row.getItemValue('aae011');
      } catch(e) { return 'THROW ' + e.message.slice(0,80); }
    })()""")
    mdprobe = dlg.evaluate("""(() => {
      try {
        var md = page_metadata['body']['dataStores']['aa94Store_form']['metaData']['columns'];
        var row = getRow('aa94Store_form', 0);
        var out = [];
        for (var k in md) {
          var c = md[k];
          var v = row.getItemValue(k);
          var vs = (v == null ? '' : String(v));
          if (c.nullable == false || vs.length > 0)
            out.push(k + '{' + (c.label || '?') + ',null=' + c.nullable + ',len=' + (c.maxLength || c.precision || '-') + '}=' + vs.slice(0, 24));
        }
        return out.join('  ');
      } catch(e) { return 'THROW ' + e.message.slice(0,80); }
    })()""")
    clickprobe = dlg.evaluate("""(() => {
      var r = [];
      try {
        var dv = form_1.detailValidate();
        r.push('dv=' + (dv.length ? dv.map(function(w){ try { return w.getBinding().name; } catch(e){ return '?'; } }).join(',') : 'all-pass'));
        var row = getRow('aa94Store_form', 0);
        var hql = "select count(*) from AA94  where aaa941 = '" + row.getItemValue('aaa941')
          + "' and aaa100 = '" + row.getItemValue('aaa100')
          + "' and ( aaa946 <= '" + id_aaa946.getText() + "' and aaa947 >='" + id_aaa946.getText()
          + "' or aaa946 <= '" + id_aaa947.getText() + "' and aaa947 >= '" + id_aaa947.getText()
          + "' or  aaa946 > '" + id_aaa946.getText() + "' and aaa947 < '" + id_aaa947.getText() + "')";
        r.push('cross=' + String(checkIsHave(hql)));
      } catch(e) { r.push('probe-THROW ' + e.message.slice(0,100)); }
      return r.join(' || ');
    })()""")
    sv = dlg.evaluate("() => { try { btn_save.onClick(); return 'save-called'; } catch(e) { return 'THROW ' + e.message.slice(0,60); } }")
    pg.wait_for_timeout(3000)
    mboxes = pg.evaluate("""(() => {
      try {
        var ds = DialogUtil.getDialogs(), m = [];
        for (var k = 0; k < ds.length; k++) {
          var d = ds[k];
          if (!d) continue;
          var txt = '';
          try {
            var nd = d.domNode || (d._wrapper && d._wrapper.domNode);
            if (nd) txt = (nd.textContent || '').replace(/[\s]+/g, ' ').slice(0, 160);
          } catch(e2) {}
          m.push('[' + (d.title || '?') + ']' + txt);
        }
        return m.length ? m.join(' / ') : 'none';
      } catch(e) { return 'THROW ' + e.message.slice(0,60); }
    })()""")
    post = dlg.evaluate("""(() => {
      try {
        var row = getRow('aa94Store_form', 0);
        return 'mod=' + String(form_1.isModified ? form_1.isModified() : '?')
          + ' row=[' + ['aaa941','aaa942','aaa946','aaa947','aaa100','__state__'].map(function(k){ return String(row.getItemValue(k)); }).join('|') + ']'
          + ' t=' + String(id_aaa946.getText ? id_aaa946.getText() : '?') + '..' + String(id_aaa947.getText ? id_aaa947.getText() : '?');
      } catch(e) { return 'THROW ' + e.message.slice(0,80); }
    })()""")
    try:
        pk94 = ora_pk("aa94", "aaa940", "aaa942 IN (0.251, 0.30, 0.25) AND (aaa947=301231 OR aaa947=991231 OR aaa947 IS NULL)")
        shape = ora(f"SELECT aaa941||'|'||to_char(aaa942)||'|'||to_char(aaa943)||'|'||coalesce(aaa100,'-') FROM aa94 WHERE aaa940={pk94}")
        import re as _re2
        step("O1b_tdgb_insert", bool(_re2.search(r"\|\.?[0-9]*\.?25\|0\|", shape)),
             {"fill": fill, "sv": sv, "clickprobe": clickprobe, "mboxes": mboxes, "post": post,
              "injrow": injrow, "net": net[-3:], "pk": pk94, "shape": shape, "err": errs[:2]})
    except AssertionError as e:
        step("O1b_tdgb_insert", False, {"fill": fill, "sv": sv, "clickprobe": clickprobe,
                                        "mboxes": mboxes, "post": post, "injrow": injrow, "mdprobe": mdprobe, "net": net[-4:],
                                        "ora": str(e)[:200], "err": errs[:3]})
    # 修改腿(doMod 同款 dialogData M 面)
    pg.evaluate(f"""() => {{ try {{
      DialogUtil.showDialog({{ url: unieap.appPath + '/pages/td/g/b/tdgb_dialog_addmodify.jsp',
        title: '社保参数修改', height: '400', isClose: false, isExpand: false,
        width: document.body.clientWidth * 0.85,
        dialogData: {{ flag: 'M', aaa940: '{pk94}' }}, onComplete: function(row) {{}} }});
      return 'dlg-called'; }} catch(e) {{ return 'THROW ' + e.message.slice(0,60); }} }}""")
    pg.wait_for_timeout(3500)
    dlg2 = frame_by(pg, "tdgb_dialog_addmodify")
    fill2 = dlg2.evaluate(fill_js("form_1", {"aaa942": "0.30"}))
    sv2 = dlg2.evaluate("() => { try { btn_save.onClick(); return 'save-called'; } catch(e) { return 'THROW ' + e.message.slice(0,60); } }")
    pg.wait_for_timeout(3000)
    v94 = ora(f"SELECT to_char(aaa942) FROM aa94 WHERE aaa940={pk94}")
    step("O1c_tdgb_modify", v94.replace("0.", ".") == ".3", {"fill2": fill2, "sv2": sv2, "v": v94, "err": errs[:2]})
    AFTER["TDGB_new"] = ora_after("TDGB_new", "aa94", f"aaa940={pk94}")
    out["ora_evidence"].append({"leg": "O1_tdgb", "pk": pk94})
    pg.screenshot(path=W + "/old_w1_o1_tdgb.png")
    f, nb, nd = backup_delete("aa94", f"aaa940={pk94}", "o1tdgb")
    step("O1d_tdgb_cleanup", nb == 1, {"backup": os.path.basename(f), "rows": nb, "del": str(nd)[:30]})

    # ══ O2 TDGC aa95: dialog 新增(aaa100 树+aaa951=28·旧 dialog 无 aaa952 输入件=登记差异) ══
    pg.goto(OLD + "/lemis/pages/td/g/c/tdgc_cont.jsp", wait_until="load", timeout=45000)
    pg.wait_for_timeout(6000)
    pg.evaluate(INJ)
    add = pg.evaluate("() => { try { btn_add.onClick(); return 'add-called'; } catch(e) { return 'THROW ' + e.message.slice(0,60); } }")
    pg.wait_for_timeout(3500)
    dlg = frame_by(pg, "tdgc_dialog_addmodify")
    step("O2a_tdgc_dialog_open", dlg is not None, {"add": add, "err": errs[:2]})
    fill = dlg.evaluate(fill_js("form_1", {"aaa100": "229900000000", "aaa951": "28"}))
    sv = dlg.evaluate("() => { try { btn_save.onClick(); return 'save-called'; } catch(e) { return 'THROW ' + e.message.slice(0,60); } }")
    pg.wait_for_timeout(3000)
    try:
        pk95 = ora_pk("aa95", "aaa950", "aaa951=28 AND aaa100='229900000000'")
        shape = ora(f"SELECT aaa100||'|'||coalesce(aaa101,'-')||'|'||to_char(aaa951)||'|'||coalesce(to_char(aaa952),'-') FROM aa95 WHERE aaa950={pk95}")
        step("O2b_tdgc_insert", "|28|" in shape,
             {"fill": fill, "sv": sv, "pk": pk95, "shape": shape,
              "note": "旧 dialog 无 aaa952 输入件→旧侧 NULL vs S 侧 '1'=输入面差异登记", "err": errs[:2]})
    except AssertionError as e:
        step("O2b_tdgc_insert", False, {"fill": fill, "sv": sv, "ora": str(e)[:200], "err": errs[:3]})
    AFTER["TDGC_new"] = ora_after("TDGC_new", "aa95", f"aaa950={pk95}")
    out["ora_evidence"].append({"leg": "O2_tdgc", "pk": pk95})
    pg.screenshot(path=W + "/old_w1_o2_tdgc.png")
    f, nb, nd = backup_delete("aa95", f"aaa950={pk95}", "o2tdgc")
    step("O2c_tdgc_cleanup", nb == 1, {"backup": os.path.basename(f), "rows": nb})

    # ══ O3 TDGG aa98: dialog 新增1(aaa981='1' 预置·必录 982-986+2099 窗口=输入面差异登记) ══
    pg.goto(OLD + "/lemis/pages/td/g/g/tdgg_cont.jsp", wait_until="load", timeout=45000)
    pg.wait_for_timeout(6000)
    pg.evaluate(INJ)
    add = pg.evaluate("() => { try { jsid_add_1.onClick(); return 'add1-called'; } catch(e) { return 'THROW ' + e.message.slice(0,60); } }")
    pg.wait_for_timeout(3500)
    dlg = frame_by(pg, "tdgg_dialog_addmod")
    step("O3a_tdgg_dialog_open", dlg is not None, {"add": add, "err": errs[:2]})
    kv3 = {"aaa982": "251123", "aaa983": "8", "aaa984": "12", "aaa985": "2000", "aaa986": "3000",
       "aaa987": "20990101", "aaa988": "20991231"}  # 983-986 旧 UI widget 级 required(run9 实证: 空值 detailValidate 四件全拒·ds 元数据 nullable=true 但 JSP 件强制)=差异⑧ S 侧 NULL
    fill = dlg.evaluate(fill_js("jsid_form", kv3))
    fill = auto_retry(dlg, "jsid_form", kv3, fill)  # prec=6 件 987/988 8 位→6 位降级(登记)
    rest3 = [f for f in dv_fail_names(fill) if f in D6]
    if rest3:
        fill += " || D6REQ" + dlg.evaluate(fill_js("jsid_form", {f: D6[f] for f in rest3}))
        pg.wait_for_timeout(400)
    pre3 = dlg.evaluate(pre_diag_js("aa98Store", "jsid_form",
                                    ["aaa981", "aaa982", "aaa983", "aaa984", "aaa985", "aaa986", "aaa987", "aaa988"]))
    sv = dlg.evaluate("() => { try { jsid_save.onClick(); return 'save-called'; } catch(e) { return 'THROW ' + e.message.slice(0,60); } }")
    pg.wait_for_timeout(3000)
    mb3 = pg.evaluate(mboxes_js())
    try:
        pk98 = ora_pk("aa98", "id", "aaa981='1' AND (aaa982=251123 OR aaa987=300101)")
        shape = ora(f"SELECT aaa981||'|'||to_char(aaa982)||'|'||to_char(aaa987)||'|'||to_char(aaa988) FROM aa98 WHERE id={pk98}")
        step("O3b_tdgg_insert", "251123|300101|301231" in shape,
             {"fill": fill, "sv": sv, "pre3": pre3, "mboxes": mb3, "net": net[-3:],
              "pk": pk98, "shape": shape, "err": errs[:2]})
    except AssertionError as e:
        step("O3b_tdgg_insert", False, {"fill": fill, "sv": sv, "pre3": pre3, "mboxes": mb3,
                                        "net": net[-4:], "ora": str(e)[:200], "err": errs[:3]})
    AFTER["TDGG_new"] = ora_after("TDGG_new", "aa98", f"id={pk98}")
    out["ora_evidence"].append({"leg": "O3_tdgg", "pk": pk98})
    pg.screenshot(path=W + "/old_w1_o3_tdgg.png")
    f, nb, nd = backup_delete("aa98", f"id={pk98}", "o3tdgg")
    step("O3c_tdgg_cleanup", nb == 1, {"backup": os.path.basename(f), "rows": nb})

    # ══ O4 TDGH aa99: dialog 新增(aaa991='1' 预置·auto-id 件绑定名填·996/997 必录=登记差异) ══
    pg.goto(OLD + "/lemis/pages/td/g/h/tdgh_cont.jsp", wait_until="load", timeout=45000)
    pg.wait_for_timeout(6000)
    pg.evaluate(INJ)
    add = pg.evaluate("() => { try { id_add.onClick(); return 'add-called'; } catch(e) { return 'THROW ' + e.message.slice(0,60); } }")
    pg.wait_for_timeout(3500)
    dlg = frame_by(pg, "tdgh_dialog")
    step("O4a_tdgh_dialog_open", dlg is not None, {"add": add, "err": errs[:2]})
    kv4 = {"aaa992": "2510", "aae013": "wcp251tdgh", "aaa996": "20990101", "aaa997": "20991231"}
    fill = dlg.evaluate(fill_js("id_form", kv4))
    fill = auto_retry(dlg, "id_form", kv4, fill)  # prec=6 件 996/997 8 位→6 位降级(登记)
    rest4 = [f for f in dv_fail_names(fill) if f in D6]
    if rest4:
        fill += " || D6REQ" + dlg.evaluate(fill_js("id_form", {f: D6[f] for f in rest4}))
        pg.wait_for_timeout(400)
    pre4 = dlg.evaluate(pre_diag_js("aa99Store", "id_form",
                                    ["aaa991", "aaa992", "aaa996", "aaa997", "aae013"]))
    sv = dlg.evaluate("() => { try { id_save.onClick(); return 'save-called'; } catch(e) { return 'THROW ' + e.message.slice(0,60); } }")
    pg.wait_for_timeout(3000)
    mb4 = pg.evaluate(mboxes_js())
    try:
        pk9h = ora_pk("aa99", "aaa990", "aae013='wcp251tdgh' AND (aaa996=300101 OR aaa996=20990101)")
        shape = ora(f"SELECT aaa991||'|'||to_char(aaa992)||'|'||to_char(aaa996)||'|'||to_char(aaa997)||'|'||aae013 FROM aa99 WHERE aaa990={pk9h}")
        step("O4b_tdgh_insert", "wcp251tdgh" in shape and "2510|" in shape,
             {"fill": fill, "sv": sv, "pre4": pre4, "mboxes": mb4, "net": net[-3:],
              "pk": pk9h, "shape": shape, "err": errs[:2]})
    except AssertionError as e:
        step("O4b_tdgh_insert", False, {"fill": fill, "sv": sv, "pre4": pre4, "mboxes": mb4,
                                        "net": net[-4:], "ora": str(e)[:200], "err": errs[:3]})
    AFTER["TDGH_new"] = ora_after("TDGH_new", "aa99", f"aaa990={pk9h}")
    out["ora_evidence"].append({"leg": "O4_tdgh", "pk": pk9h})
    pg.screenshot(path=W + "/old_w1_o4_tdgh.png")
    f, nb, nd = backup_delete("aa99", f"aaa990={pk9h}", "o4tdgh")
    step("O4c_tdgh_cleanup", nb == 1, {"backup": os.path.basename(f), "rows": nb})

    # ══ O5 TDGI aa99: 无新增键(grid 直编页)→程序化 addRow+btn_save_1 等价面(257 O03b 记档先例) ══
    pg.goto(OLD + "/lemis/pages/td/g/i/tdgi_cont.jsp", wait_until="load", timeout=45000)
    pg.wait_for_timeout(6000)
    pg.evaluate(INJ)
    add = pg.evaluate("""() => {
      try {
        var rs = getDS('aa99Store').getRowSet();
        var n0 = rs.primary.length;
        rs.addRow({ aaa991: '2', aaa992: 251123, aaa993: 55, aaa994: 60, aaa995: 100 });
        var n1 = rs.primary.length;
        var r = getRow('aa99Store', n1 - 1);
        if (r) { r.setItemValue('aaa991', '2'); r.setItemValue('aaa992', 251123); }
        var st = r ? String(r.getItemValue('__state__')) : '?';
        return n0 + '->' + n1 + ' v=' + (r ? String(r.getItemValue('aaa992')) : 'no-row') + ' state=' + st;
      } catch(e) { return 'THROW ' + e.message.slice(0,60); }
    }""")
    sv = pg.evaluate("() => { try { btn_save_1.onClick(); return 'save1-called'; } catch(e) { return 'THROW ' + e.message.slice(0,60); } }")
    pg.wait_for_timeout(3000)
    mb5 = pg.evaluate(mboxes_js())
    try:
        pk9i = ora_pk("aa99", "aaa990", "aaa991='2' AND aaa992=251123")
        shape = ora(f"SELECT aaa991||'|'||to_char(aaa992)||'|'||to_char(aaa993)||'|'||to_char(aaa994)||'|'||to_char(aaa995) FROM aa99 WHERE aaa990={pk9i}")
        step("O5_tdgi_insert_pgr", shape == "2|251123|55|60|100",
             {"add": add, "sv": sv, "mboxes": mb5, "pk": pk9i, "shape": shape,
              "note": "输入面差异⑥: aa99 type2 行旧 UI 必录 aaa993/994/995(ds.js nullable=false 三件实锚·mbox [女超龄年龄]校验未通过 wire 证), S 侧 API 三列 NULL 无校验=缺口登记; O 侧填 55/60/100 真点路径", "err": errs[:2]})
    except AssertionError as e:
        step("O5_tdgi_insert_pgr", False, {"add": add, "sv": sv, "mboxes": mb5, "ora": str(e)[:200], "err": errs[:3]})
    AFTER["TDGI_new"] = ora_after("TDGI_new", "aa99", f"aaa990={pk9i}")
    out["ora_evidence"].append({"leg": "O5_tdgi", "pk": pk9i})
    pg.screenshot(path=W + "/old_w1_o5_tdgi.png")
    f, nb, nd = backup_delete("aa99", f"aaa990={pk9i}", "o5tdgi")
    step("O5b_tdgi_cleanup", nb == 1, {"backup": os.path.basename(f), "rows": nb})

    # ══ O6 TDGJ aa03: 行编辑腿(aaa030=4 行 aaa032·row.setItemValue 等价面→REQ-bbfe0e46) ══
    pg.goto(OLD + "/lemis/pages/td/g/j/tdgj_cont.jsp", wait_until="load", timeout=45000)
    pg.wait_for_timeout(6000)
    pg.evaluate(INJ)
    mod = pg.evaluate("""() => {
      try {
        var rs = getDS('aa03Store').getRowSet();
        var hit = null;
        for (var i = 0; i < rs.primary.length; i++) {
          var r = getRow('aa03Store', i);
          if (String(r.getItemValue('aaa030')) == '4') { hit = r; break; }
        }
        if (!hit) return 'row4-not-found n=' + rs.primary.length;
        hit.setItemValue('aaa032', 'wcp251tdgj');
        hit.setItemValue('aaa033', 'wcp263gjj');
        return 'set:' + String(hit.getItemValue('aaa032')) + '/' + String(hit.getItemValue('aaa033'));
      } catch(e) { return 'THROW ' + e.message.slice(0,60); }
    }""")
    sv = pg.evaluate("() => { try { jsid_save.onClick(); return 'save-called'; } catch(e) { return 'THROW ' + e.message.slice(0,60); } }")
    pg.wait_for_timeout(3000)
    mb6 = pg.evaluate(mboxes_js())
    v032 = ora("SELECT coalesce(to_char(aaa032),'NULL') FROM aa03 WHERE aaa030=4")
    v033 = ora("SELECT coalesce(aaa033,'NULL') FROM aa03 WHERE aaa030=4")
    step("O6_tdgj_modify", v032 == "wcp251tdgj" and v033 == "wcp263gjj",
         {"mod": mod, "sv": sv, "mboxes": mb6, "v": v032 + "/" + v033,
          "note": "输入面差异⑦: aa03 行编辑旧 UI 必录 aaa033 公积金账号(ds.js nullable=false·mbox wire 证), S 侧 API 空''直写无校验=缺口登记; O 侧补 wcp263gjj 真点", "err": errs[:2]})
    AFTER["TDGJ_mod"] = ora_after("TDGJ_mod", "aa03", "aaa030=4")
    out["ora_evidence"].append({"leg": "O6_tdgj"})
    pg.screenshot(path=W + "/old_w1_o6_tdgj.png")
    ora("UPDATE aa03 SET aaa032=NULL, aaa033=NULL WHERE aaa030=4 AND aaa032='wcp251tdgj'")
    step("O6b_tdgj_restore",
         ora("SELECT coalesce(to_char(aaa032),'NULL') FROM aa03 WHERE aaa030=4") == "NULL",
         {"restored": "NULL"})

    # ══ O7 AZAA ab01: 夹具单位修改腿(store 直连等价面·页面 init 断裂考据记档) ══
    # 考据定谳: azaa_cont.jsp 本部署确定性坏——init_tree getConstructTree.do getRootTree 恒
    # 200 空 body(浏览器+curl 复放同形)→userTrees.getDataStore throw→page_init 中断→
    # dojo.connect(jsid_save,onClick,doSave) 未挂接·widget 注册中止·jsid_* 仅剩 DOM named-access
    # 假象(typeof object 但无 getBinding/onClick·run12 bnd/mod/sv 三 THROW 实锚)→真点 UI 门
    # 不可达=按 257 O03b 先例走 store 直连等价面: setCondition+REQ-query(=doSelectAb01 中段
    # 等价·树导航 GotoNode 跳过记档)→getRow setItemValue→REQ-Update→save(azaa_cont.js doSave
    # Update 分支实锚: aab001 存在+atb90r=3=0+aab00a 数字标记兼过 regex/唯一性→纯 Update)。
    pg.goto(OLD + "/lemis/pages/az/a/a/azaa_cont.jsp", wait_until="load", timeout=45000)
    pg.wait_for_timeout(7000)
    pg.evaluate(INJ)
    g7 = pg.evaluate("""(() => {
      var r = {};
      ['jsid_save','jsid_form','qs_aab004'].forEach(function(k){ r[k] = typeof window[k]; });
      return JSON.stringify(r);
    })()""")
    q7 = pg.evaluate("""(() => {
      try {
        window.__o7 = 'pending';
        getDS('ab01Store').setCondition('aab001=""" + str(FIX_UNIT) + """');
        getDS('ab01Store').setInteraction('REQ-azaa_cont-ab01Store-query');
        getDS('ab01Store').query(function() {
          var rr = getRow('ab01Store', 0);
          window.__o7 = rr ? 'row:' + String(rr.getItemValue('aab004')) : 'no-row'; });
        return 'q-fired';
      } catch(e) { return 'THROW ' + e.message.slice(0,60); }
    })()""")
    pg.wait_for_timeout(3000)
    bound = pg.evaluate("() => window.__o7 || 'pending'")
    mod = pg.evaluate("""(() => {
      try {
        var r = getRow('ab01Store', 0);
        if (!r) return 'no-row';
        r.setItemValue('aab998', 'wcp251azaa');
        return 'set:' + String(r.getItemValue('aab998'));
      } catch(e) { return 'THROW ' + e.message.slice(0,60); }
    })()""")
    sv = pg.evaluate("""(() => {
      try {
        getDS('ab01Store').setInteraction('REQ-azaa_cont-ab01Store-Update');
        getDS('ab01Store').save(function() { window.__o7s = 'saved'; });
        return 'save-fired';
      } catch(e) { return 'THROW ' + e.message.slice(0,60); }
    })()""")
    pg.wait_for_timeout(4000)
    sv2 = pg.evaluate("() => window.__o7s || 'pending'")
    mb7 = pg.evaluate(mboxes_js())
    vaz = ora(f"SELECT coalesce(aab998,'<NULL>') FROM ab01 WHERE aab001={FIX_UNIT}")
    step("O7_azaa_modify", vaz == "wcp251azaa",
         {"globals": g7, "q": q7, "bound": bound, "mod": mod, "sv": sv, "sv2": sv2,
          "mboxes": mb7, "net": net[-3:], "v": vaz, "err": errs[:2],
          "note": "页面 init 确定性坏=考据记档(见段注)·store 直连等价面同 wire REQ-Update"})
    AFTER["AZAA_mod"] = ora_after("AZAA_mod", "ab01", f"aab001={FIX_UNIT}")
    out["ora_evidence"].append({"leg": "O7_azaa"})
    pg.screenshot(path=W + "/old_w1_o7_azaa.png")
    ora(f"UPDATE ab01 SET aab998=NULL WHERE aab001={FIX_UNIT} AND aab998='wcp251azaa'")

    # ══ O8 AZAB ab01: 单位变更腿(store 直连等价面·REQ-azab_cont-ab01Store-save·ab06 审计自产面) ══
    # 同 O7: azab_cont.js doSave 门=isModifiedAndValidate([jsid_form])+aab00a 唯一性
    # (aab00a NULL 免)→REQ-save; 页 init 同族断裂→等价面。
    pg.goto(OLD + "/lemis/pages/az/a/b/azab_cont.jsp", wait_until="load", timeout=45000)
    pg.wait_for_timeout(6000)
    pg.evaluate(INJ)
    q8 = pg.evaluate("""(() => {
      try {
        window.__o8 = 'pending';
        getDS('ab01Store').setCondition('aab001=""" + str(FIX_UNIT) + """');
        getDS('ab01Store').setInteraction('REQ-azab_cont-ab01Store-query');
        getDS('ab01Store').query(function() {
          var rr = getRow('ab01Store', 0);
          window.__o8 = rr ? 'row:' + String(rr.getItemValue('aab004')) : 'no-row'; });
        return 'q-fired';
      } catch(e) { return 'THROW ' + e.message.slice(0,60); }
    })()""")
    pg.wait_for_timeout(3000)
    bound = pg.evaluate("() => window.__o8 || 'pending'")
    mod = pg.evaluate("""(() => {
      try {
        var r = getRow('ab01Store', 0);
        if (!r) return 'no-row';
        r.setItemValue('aab998', 'wcp251azab');
        return 'set:' + String(r.getItemValue('aab998'));
      } catch(e) { return 'THROW ' + e.message.slice(0,60); }
    })()""")
    sv = pg.evaluate("""(() => {
      try {
        getDS('ab01Store').setInteraction('REQ-azab_cont-ab01Store-save');
        getDS('ab01Store').save(function() { window.__o8s = 'saved'; });
        return 'save-fired';
      } catch(e) { return 'THROW ' + e.message.slice(0,60); }
    })()""")
    pg.wait_for_timeout(4000)
    sv2 = pg.evaluate("() => window.__o8s || 'pending'")
    mb8 = pg.evaluate(mboxes_js())
    vab = ora(f"SELECT coalesce(aab998,'<NULL>') FROM ab01 WHERE aab001={FIX_UNIT}")
    ab06_delta = ora(f"SELECT count(*) FROM ab06 WHERE id > {base['ab06_pre']}")
    step("O8_azab_modify", vab == "wcp251azab",
         {"q": q8, "bound": bound, "mod": mod, "sv": sv, "sv2": sv2,
          "mboxes": mb8, "net": net[-3:], "v": vab, "ab06_delta": ab06_delta, "err": errs[:2]})
    AFTER["AZAB_mod"] = ora_after("AZAB_mod", "ab01", f"aab001={FIX_UNIT}")
    out["ora_evidence"].append({"leg": "O8_azab"})
    pg.screenshot(path=W + "/old_w1_o8_azab.png")
    ora(f"UPDATE ab01 SET aab998=NULL WHERE aab001={FIX_UNIT} AND aab998='wcp251azab'")

    # ══ O9 终态: 标记零残留+夹具单位删+ab06 自产面清(备份先行) ══
    resid = {}
    for fam, (tbl, pkcol, where) in MARK.items():
        resid[fam] = int(ora(f"SELECT count(*) FROM {tbl} WHERE {where}") or "0")
    v032f = ora("SELECT coalesce(aaa032,'<NULL>') FROM aa03 WHERE aaa030=4")
    f, nb, nd = backup_delete("ab06", f"id > {base['ab06_pre']}", "o9ab06")
    f2, nb2, nd2 = backup_delete("ab01", "id LIKE 'wcp263aznode%' OR aab001 IN (20991201,20991202)", "o9ab01")
    f3, nb3, nd3 = backup_delete("ab01_child", "root LIKE 'wcp263aznode%'", "o9ab01child")
    vch = int(ora("SELECT count(*) FROM ab01_child WHERE root LIKE 'wcp263aznode%'") or "0")
    KNOWN_PAGEERR = {"userTrees.getDataStore is not a function"}  # azaa/azab 页 init 确定性坏(考据记档)
    unknown_err = [e for e in errs if e not in KNOWN_PAGEERR]
    step("O9_final_zero_residue",
         all(v == 0 for v in resid.values()) and v032f == "<NULL>" and not unknown_err and vch == 0,
         {"mark_resid": resid, "aa03_4": v032f, "ab06_cleaned": nb,
          "ab01_fixture_cleaned": nb2, "ab01child_cleaned": nb3, "ab01child_resid": vch,
          "known_pageerr": errs[:2], "unknown_pageerr": unknown_err[:3]})

json.dump(AFTER, open(W + "/ora_after_w1.json", "w"), ensure_ascii=False, indent=1)
json.dump(out, open(W + "/old_side_w1_realpoint.json", "w"), ensure_ascii=False, indent=1)
ok_all = all(s["ok"] for s in out["steps"])
print("VERDICT:", "PASS" if ok_all else "FAIL", "-> ora_after_w1.json/old_side_w1_realpoint.json")
sys.exit(0 if ok_all else 1)
