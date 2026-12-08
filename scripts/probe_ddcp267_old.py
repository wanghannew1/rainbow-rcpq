#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe_ddcp267_old.py — 267 R-W2·W2 A 层旧侧(8091)O 链(五步法②旧侧半)

键域(指导单 267·probe_write_W3 14 步底册): tdab 双腿(xq 续签/zz 终中止)+hz pass/next
(tdck doAjax 等价面)+query/ip 同源读面(tdcbf)+azba 哨兵。hz push=新端合成键(报增名册
导入=INVALID 死包不移植·HzController.push 对齐 PRC_社保人员增减 L901-912 回盘锁)不进
O 对拍(253 同口径)。

考据锚(w2_keymap):
- tdab_cont.js:26 v_ab01_tb90Store_1→REQ-tdab_cont-tb90Store-Q; doConfirm 弹 tdab_dialog_xq
  (dialogData{atb900,aab001}); doCancel 有 HQL 有效员工门(tdab_cont.js:74-79·count!=0 拦)
  ——S 侧 openZz 无此门=差异登记(新侧校验缺口族·候裁); O 侧 zz 腿=程序化 showDialog 绕
  cont 门走 dialog 全门真点(等价面·门差异考据如实记)。
- tdab_dialog_xq.js:313-345 doQuery(tb90Store_tmp 载原行→atb906=907+1day/now→tb90Store_xq
  addRow{atb90p:'1',aae100:'0',atb90t:'2'(续签),atb90r:'1'(暂存)}→copyByArray 33 列→
  tb91Store addRow{atb911:'12',atb912:'2',atb913 文案}); doConfirm:373-395 isModifiedAndValidate
  →确认框→atb903=to_char(sysdate,'yyyyMM')||lpad(nvl(max(substr(atb903,7))+1,1),4,'0') from
  TB90(:384 HQL 实锚)→tb90Store_tmp atb90p='0'→REQ-tdab_dialog_xq-tb90Store-Update
  saveWithOther([tb91Store,tb90Store_tmp])(:382 REQ 实锚)。
- tdab_dialog_zz.js doQuery:43-77(tb93→ab01→tb90Store_zz bind+atb90u=now+atb90r='2'+
  bae 六件→tb91 addRow{atb911:'14',atb912:'2'}→form_2 bind→doChangeAtb913 atb913 文案);
  doConfirm:68-84 isModifiedAndValidate([form_1,form_2])→tb91 atb91z=0→tb90 atb90p='0'→
  REQ-tdab_dialog_zz-tb90Store-Save saveWithOther(tb91Store,cb→atb910 回填+atb91z=旧协议号
  →第二段 saveWithOther→setReturn)(:73/:77 REQ 实锚·两段双存)。
- tdck_cont.js doPass:432-460/doNextBz:339-366=doAjax("tdck_tdckAjax",{atc9w0,atc900,flag:'bz'})
  (Util.js:32 doAjax=unieap.Action.simpleAjax)——**btn_all(:15)/jsid_next_bz(:25)
  setVisible(false) 生产部署隐藏**(健康预检 visibility:hidden 运行时双证)→O 侧等价面
  =doAjax 直调(页面上下文·servlet 真通道)。pass=atc9w0 非空/next=atc9w0 空(新端
  TdckCases.doAjax 同语义分支: 空=aaa201+1 续月·非空=atc90p='0' 审核)。
- tdcbf_cont.js:21 doQuery(form_1.validate→createCondition→REQ-5a25f270a96f4599aabedaf3b5530f34)
  =新端 query/ip 同源读面(tc04)。
- azba_cont.js:13 save1→doSave:131-138(isModifiedAndValidate([root_1_3])→REQ-azba_cont-
  ac01Store-Save→save);查询 :101-106(REQ-azba_cont-ac01Store-Query)。

夹具(与 S 侧 probe_write_W3 同输入): tb90 58202(aab001=21·atb90p='1' atb90r='3'·两侧同态
实锚)/tc90 68694(赵丽娜·atc90p=NULL aaa201=202608·两侧同态)/ac01 16654(aae005 哨兵)。
必录补录(tb90Store_xq.ds.js nullable=false 23 列·夹具 58202 空→copyByArray 拷空): 值取
ORA tb90 真形状行(61896 实扫: aab301=220100000000/aaa021=吉林省长春市/atb90y='1'/
atb90ab=15/atb90ac='02'/atb90ad='1'/五险 flag='0'/区划码族)——旧 UI 必录强制有值 vs
S API NULL=输入面差异豁免册(W1 ⑥⑦⑨⑪同族·只登记)。zz 腿 atb90v(必录 4 列之一)填标记文案。

恒行: 凭据零字面量(cookie 文件只读直用); 删改前备份先行(卫规③ ORA 变体); 清场=pk/键集
谓词+值复原(58202/68694/16654 共享夹具只 UPDATE 还原禁 DELETE); 只打 8091。
输出: work/ddcp267/old_side_w2_realpoint.json + ora_after_w2.json
"""
import json, os, re, subprocess, sys, time
import urllib.request
from playwright.sync_api import sync_playwright

OLD = "http://localhost:8091/rcpq"
W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp267"
BAK = "/home/ubuntu/github/rainbow-rcpq/work/ddcp267_auto"
CJ = os.environ.get("COOKIE", "/home/ubuntu/github/rainbowpq/work/cj_8091_263.txt")
OJ = "/home/ubuntu/github/rainbowpq/src/main/webapp/WEB-INF/lib/ojdbc14.jar"
DB = "/home/ubuntu/github/rainbow-rcpq/scripts/db"
FIX = 58202          # tdab 夹具协议号(aab001=21·两侧同态)
FIX_HZ = 68694       # hz 夹具(赵丽娜)
FIX_AC = 16654       # azba 哨兵(ac01 aae005 双向)
HQL_PASS = "SELECT count(*) FROM TC90 tc90,TB93 tb93 WHERE tc90.atb930=tb93.atb930 AND tc90.atb90r='3' AND tb93.atb900=58202"

def ora(sql):
    r = subprocess.run(["java", "-cp", ".:" + OJ, "DdcpExec257", sql],
                       capture_output=True, text=True, cwd=DB, timeout=120)
    if "ERROR" in r.stdout:
        raise RuntimeError("ORA FAIL: " + r.stdout[:300])
    return "\n".join(ln for ln in r.stdout.splitlines()
                     if ln and not ln.startswith("OK query")).strip()

def ora_raw(sql):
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

def backup_delete(table, where, tag):
    """卫规③(ORA 变体): 删前全列 TSV 行级备份落 work/ddcp267_auto/"""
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
    """五步法③ AFTER 全列快照(显式列 TSV)→单行 dict(小写列名)"""
    cols = ora_cols(table)
    sel = ", ".join(f'{c} AS "{c.lower()}"' for c in cols)
    lines = ora_raw(f"SELECT {sel} FROM {table} WHERE {where}")
    assert len(lines) == 1, f"{tag} dump 非单行({len(lines)}): {where!r}"
    vals = lines[0].split("\t")
    assert len(vals) == len(cols), (f"{tag} 列数 {len(vals)}!={len(cols)} :: raw0={lines[0][:200]!r}")
    return {c.lower(): v for c, v in zip(cols, vals)}

out = {"steps": [], "ora_evidence": []}
def step(name, ok, detail):
    out["steps"].append({"step": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + " :: " + json.dumps(detail, ensure_ascii=False)[:460], flush=True)
    json.dump(out, open(W + "/old_side_w2_realpoint.json", "w"), ensure_ascii=False, indent=1)
    if not ok:
        raise SystemExit(f"FAIL-FAST @ {name}")

def cookie():
    for ln in open(CJ):
        if "JSESSIONID" in ln and not ln.startswith("#"):
            return ln.strip().split("\t")[-1]
    raise SystemExit("no JSESSIONID in " + CJ)

AFTER = {}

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
      if (typeof v == 'string' && /^\\d{8}$/.test(v)) {
        // 日期件(DateTextBox)八位值直走 Date 对象(串 setValue 静默落 1970 零点·本波实证)
        try { hit.setValue(new Date(parseInt(v.slice(0,4)), parseInt(v.slice(4,6))-1, parseInt(v.slice(6,8)))); okSet = true; }
        catch(e4) { err = e4.message.slice(0,40); }
      }
      if (!okSet) { try { hit.setValue(v); okSet = true; } catch(e3) {} }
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

_DV = re.compile(r"(\w+)\{v=(.*?),err=(.*?),range=.*?prec=(\d+),scale=(\d+)\}")

def parse_dv(fill_log):
    m = _DV.search(r"dvDetail=(.*)", ) if False else None
    m = re.search(r"dvDetail=(.*)", fill_log)
    if not m:
        return {}
    res = {}
    for f, v, err, prec, scale in _DV.findall(m.group(1)):
        res[f] = (v, err, int(prec), int(scale))
    return res

def dv_fail_names(fill_log):
    m = re.search(r"detailValidate=([^|]*)", fill_log)
    if not m or m.group(1).strip() == "all-pass":
        return []
    return [x.strip() for x in m.group(1).strip().split(",") if x.strip()]

def row_inject_js(store, kv):
    """行级 setItemValue 兜底(widget 未 bind 到的列·getDSMetaData 守卫)"""
    return """(() => {
  try {
    var row = getRow(%s, 0);
    var kv = %s;
    var set = [];
    for (var k in kv) {
      if (getDSMetaData && getDSMetaData(%s, k)) { row.setItemValue(k, kv[k]); set.push(k); }
    }
    return 'inj[' + set.join(',') + ']';
  } catch(e) { return 'THROW ' + e.message.slice(0,80); }
})()""" % (json.dumps(store), json.dumps(kv, ensure_ascii=False), json.dumps(store))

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

def frame_by(pg, frag, tries=24):
    for _ in range(tries):
        for f in pg.frames:
            if frag in f.url:
                return f
        pg.wait_for_timeout(500)
    return None

def click_ok_dialog(pg):
    return pg.evaluate("""() => {
      try {
        var ds = DialogUtil.getDialogs();
        for (var k = ds.length - 1; k >= 0; k--) {
          var d = ds[k];
          if (d && d.buttons && d.buttons.length > 0) {
            var labels = d.buttons.map(function(b) {
              try { return String(b.label || b.name || b.text || '?'); } catch(e2) { return '?'; } });
            var txt = '';
            try { txt = (d.domNode ? d.domNode.textContent : '').replace(/[\\s]+/g, ' ').slice(0, 120); } catch(e3) {}
            var hit = -1;
            for (var j = d.buttons.length - 1; j >= 0; j--) {
              if (/确定|OK|是/.test(labels[j])) { hit = j; break; }
            }
            if (hit < 0) hit = d.buttons.length - 1;
            d.buttons[hit].onClick();
            return JSON.stringify({clicked: k + ':' + labels.join('/'), hit: hit, text: txt});
          }
        }
        return 'no-dialog'; } catch(e){ return 'THROW ' + e.message.slice(0,60); }
    }""")

# 必录补录值册(ORA tb90 真形状行 61896 实扫+真形状分布实查·非胡填): atb907 日期件
# (DateTextBox 须八位全日期·六位值落 1970 零点=校验拦之课本波实证)·atb90aa 代发情况
# (doChangeAtb90y :202-214 实锚 atb90y='1'→setRequired(true)·widget 级 required≠ds 元数据
# nullable=true=⑧族又一实例·真形状'01'=559 行主流)·atb90a/b NUMBER(服务费 2099)·
# 五险 flag='0'·区划/属地真形状
KV_XQ = {"atb90aa": "01", "atb907": "20261201", "atb90a": "2099", "atb90b": "2099", "atb90c": "0",
         "atb90d": "0", "atb90e": "0", "atb90f": "0", "atb90g": "0", "atb90h": "0",
         "atb90i": "0", "atb90j": "0", "aab301": "220100000000", "aaa021": "吉林省长春市",
         "atb90y": "1", "atb90ab": "15", "atb90ac": "02", "atb90ad": "1",
         "aab311": "220100000000", "aab321": "220100000000"}
KV_ZZ = {"atb90v": "2099探针终/中止原因"}
# azba 必录族(⑧族 widget 级 required·azba_cont.jsp 标签实锚 :127/:213/:389/:395/:401):
# 旧 UI 六件必录(aae005+五件)vs 新侧 azbaSave 单件放行=输入面差异登记; 五件值取完整人
# 14054 真形状(ac01 实查)·夹具 16654 五件原态全 NULL→清场 SQL 还原(doSave 还原再撞必录墙)
KV_AZBA = {"aae005": "13300002470", "aae00c": "13384467559", "cab299": "220100000000",
           "aac013": "2", "aae00p": "1", "aae00r": "0"}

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
                body = resp.text()[:300].replace("\n", " ")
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

    # ══ O00 cookie 活性+批始重入(标记键集抓存量→备份先行清·共享夹具值复原) ══
    req = urllib.request.Request(OLD + "/lemis/pages/td/a/b/tdab_cont.jsp",
                                 headers={"Cookie": "JSESSIONID=" + cookie()})
    body = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    step("O00_cookie_live", "SESSION-TIMEOUT" not in body, {"size": len(body), "cj": CJ})

    # xq 腿自产重入(tb90 新续签行: atb90t='2' 暂存态+非夹具号+当日·tb91 '12' 关联行)
    # ⭐tb93 回迁先于删行(267 本波课: 服务端 REQ saveWithOther 写侧含 TB93 批次迁移
    # continueAgreement 同构=旧端交互同行为·删新协议行不回迁 tb93=孤儿行·门计数 838→0
    # 实锚)——253 课④"自产物还原覆盖全部写侧"之 tb93 面
    re_xq90 = ora_raw(f"SELECT atb900 FROM tb90 WHERE atb90t='2' AND atb90r='1' AND atb900<>{FIX} "
                      f"AND TRUNC(aae036)=TRUNC(SYSDATE)")
    if re_xq90:
        pks = ",".join(x.strip() for x in re_xq90)
        ora(f"UPDATE tb93 SET atb900={FIX} WHERE atb900 IN ({pks})")
        f, nb, nd = backup_delete("tb90", f"atb900 IN ({pks})", "o00re_xq90")
        step("O00b_reentry_xq90", True, {"pks": pks, "backup": os.path.basename(f), "rows": nb,
                                         "tb93_restored": True})
        f2, nb2, nd2 = backup_delete("tb91", f"atb900='{FIX}' AND atb911='12' AND TRUNC(aae036)=TRUNC(SYSDATE)",
                                     "o00re_xq91")
        step("O00b_reentry_xq91", True, {"backup": os.path.basename(f2), "rows": nb2})
    else:
        step("O00b_reentry_xq", True, {"reentered": "无存量(首轮)"})
    # zz 腿自产重入(tb91 '14' atb91z=夹具)
    re_zz91 = ora_raw(f"SELECT atb910 FROM tb91 WHERE atb91z={FIX} AND atb911='14' AND TRUNC(aae036)=TRUNC(SYSDATE)")
    if re_zz91:
        pks = ",".join(x.strip() for x in re_zz91)
        f, nb, nd = backup_delete("tb91", f"atb910 IN ({pks})", "o00re_zz91")
        step("O00b_reentry_zz91", True, {"pks": pks, "backup": os.path.basename(f), "rows": nb})
    else:
        step("O00b_reentry_zz", True, {"reentered": "无存量(首轮)"})
    # 共享夹具值复原(重入防残留·266 bae 课+本波 bae036 框架章课): 58202 全写侧+68694+16654
    ora(f"UPDATE tb90 SET atb90p='1', atb90r='3', atb910=NULL, atb90u=NULL, atb90v=NULL, "
        f"bae011=NULL, bae017=NULL, bae019=NULL, bae020=NULL, bae022=NULL, bae036=NULL WHERE atb900={FIX}")
    ora(f"UPDATE tc90 SET atc90p=NULL, aaa201=202608 WHERE atc900={FIX_HZ}")
    ora(f"UPDATE ac01 SET aae005='13333333333' WHERE aac001={FIX_AC}")
    base = {
        "fix": ora(f"SELECT atb90p||'|'||atb90r||'|'||nvl(to_char(atb910),'N')||'|'||nvl(bae011,'N') FROM tb90 WHERE atb900={FIX}"),
        "hz": ora(f"SELECT nvl(atc90p,'N')||'|'||aaa201 FROM tc90 WHERE atc900={FIX_HZ}"),
        "gate": ora(HQL_PASS),
        "tc9w": ora(f"SELECT atc9w0||'|'||atc9w8 FROM tc9w WHERE atc900={FIX_HZ} AND aae002=202612"),
        "tc04": ora("SELECT count(*) FROM tc04"),
    }
    step("O00c_fixtures_ready", base["fix"].startswith("1|3|N|N") and base["hz"] == "N|202608",
         dict(base, verdict="夹具基态(58202=1|3·68694=N|202608)+doCancel HQL 门计数+tc9w 行+tc04 行数"))

    # ══ O1 tdab 续签腿(dialog 全门真点·入口=程序化 showDialog 复刻 doConfirm :53-73) ══
    pg.goto(OLD + "/lemis/pages/td/a/b/tdab_cont.jsp", wait_until="load", timeout=45000)
    pg.wait_for_timeout(5000)
    uu = pg.evaluate(INJ)
    # 入口: SelectionManager 真选行不可用(atb900 行非首页定位不稳)→showDialog 程序化
    # (dialogData 与 doConfirm :66 逐字同形·doConfirm 无 HQL 门=入口本身无拦截)
    opened = pg.evaluate("""(() => {
      try {
        DialogUtil.showDialog({
          url: unieap.appPath + "/pages/td/a/b/tdab_dialog_xq.jsp",
          title: "协议续签申请", height: "600", isClose:false, isExpand:false, width: "1200",
          dialogData: {atb900: '""" + str(FIX) + """', aab001: '21'},
          onComplete: function(row){}
        });
        return 'opened';
      } catch(e) { return 'THROW ' + e.message.slice(0,80); }
    })()""")
    dlg = frame_by(pg, "tdab_dialog_xq")
    step("O1a_xq_dialog_open", dlg is not None and opened == "opened",
         {"opened": opened, "inj": uu, "err": errs[:2]})
    pg.wait_for_timeout(4500)  # doQuery 链(ab01→tmp 载行→xq addRow→copyByArray→form bind→tb91 addRow)
    pre = dlg.evaluate("""(() => { try {
      var xq = getRow('tb90Store_xq', 0), tmp = getRow('tb90Store_tmp', 0), t91 = getRow('tb91Store', 0);
      return JSON.stringify({xq_state: xq ? String(xq.getItemValue('__state__')) : 'NO',
        xq_906: xq ? String(xq.getItemValue('atb906')) : '', xq_905: xq ? String(xq.getItemValue('atb905')) : '',
        tmp_900: tmp ? String(tmp.getItemValue('atb900')) : '', t91_911: t91 ? String(t91.getItemValue('atb911')) : '',
        t91_913: t91 ? String(t91.getItemValue('atb913')).slice(0,40) : ''});
    } catch(e) { return 'THROW ' + e.message.slice(0,100); } })()""")
    pre = json.loads(pre) if isinstance(pre, str) and pre.startswith("{") else {"RAW": str(pre)}
    # 判据: 预置链业务值(xq_906/905 已盖 now·tmp 载 58202·tb91 '12'+文案)——__state__ 属性
    # 名此 store 读出 null(属性名探针细节非业务面·263:612 同写法在 aa99Store 可读=store 异
    # 质如实记)→转诊断不设门
    step("O1b_xq_preset_rows", pre.get("tmp_900") == str(FIX) and pre.get("t91_911") == "12"
         and pre.get("xq_906") not in ("", "null", "undefined", "NO")
         and pre.get("t91_913", "").startswith("长春博众"),
         dict(pre, verdict="doQuery 预置面: tb90Store_xq addRow(atb906/905=now)+tb91 '12'+atb913 文案; __state__ 属性读数仅诊断"))
    # 必录补录(widget 面+行级兜底): tb90Store_xq.ds.js nullable=false 23 列中 copyByArray 源空 19 列
    fill = dlg.evaluate(fill_js("form_1", KV_XQ))
    # widget 已置位键不再行注入(setItemValue 原始串经 DATE 元数据转=静默落 1970·本波实证;
    # widget setValue(Date)→绑定为正道·行注入只兜无 widget 列)
    widget_set = set()
    for seg in fill.split(" || "):
        m = re.match(r"(\w+)@(byId|walk)/", seg.strip())
        if m and "(SET-FAIL" not in seg:
            widget_set.add(m.group(1))
    inj_kv = {k: v for k, v in KV_XQ.items() if k not in widget_set}
    inj = dlg.evaluate(row_inject_js("tb90Store_xq", inj_kv))
    step("O1c_xq_fill_required", "THROW" not in inj and "detailValidate=" in fill,
         {"fill": fill[:300], "row_inject": inj,
          "verdict": "必录补录(真形状值域·61896 实扫)=旧 UI 必录强制有值 vs S API NULL=输入面差异(登记)"})
    # doConfirm 全门: isModifiedAndValidate→确认框→atb903 HQL→saveWithOther
    saved = dlg.evaluate("() => { try { btn_confirm.onClick(); return 'called'; } catch(e) { return 'THROW ' + e.message.slice(0,80); } }")
    pg.wait_for_timeout(900)
    mboxes_pre = pg.evaluate(mboxes_js())  # 点前采样: 校验拦时此处见错误框非确认框
    confirm = click_ok_dialog(pg)
    pg.wait_for_timeout(5000)
    mboxes = pg.evaluate(mboxes_js())
    # wire 诊断: saveWithOther 走数据端点 REQ 名可能在 POST body 而非 URL(URL+body 双查)
    hits = [n for n in net if "tdab_dialog_xq" in ((n[1] or "") + n[2]) or "tb90Store" in (n[1] or "")]
    new90 = ora_raw(f"SELECT atb900||'|'||atb903||'|'||atb90p||'|'||atb90r||'|'||atb90t FROM tb90 "
                    f"WHERE atb90t='2' AND atb90r='1' AND atb900<>{FIX} AND TRUNC(aae036)=TRUNC(SYSDATE)")
    fix_p = ora(f"SELECT atb90p FROM tb90 WHERE atb900={FIX}")
    t91 = ora_raw(f"SELECT atb910||'|'||atb911||'|'||atb912||'|'||atb900||'|'||substr(atb913,1,30) FROM tb91 "
                  f"WHERE atb900='{FIX}' AND atb911='12' AND TRUNC(aae036)=TRUNC(SYSDATE)")
    out["ora_evidence"].append({"leg": "O1_xq", "mboxes_pre": mboxes_pre, "confirm": confirm,
                                "mboxes": mboxes, "wire": hits[-1] if hits else None,
                                "errs": errs[-3:]})
    # 断言以业务三证为准(新行+夹具翻转+tb91)——ORA 副作用只能经 8091 真通道产生=通道铁证;
    # wire 形态转诊断(saveWithOther 数据端点 URL 无 REQ 名之形状本波记档)
    step("O1d_xq_continue", bool(new90) and fix_p == "0" and bool(t91),
         {"saved": saved, "confirm": confirm, "mboxes_pre": mboxes_pre[:200], "mboxes": mboxes[:120],
          "new_tb90": new90[0] if new90 else None, "fix_atb90p": fix_p, "tb91": t91[0] if t91 else None,
          "wire_diag": hits[-1][0:3] if hits else None,
          "verdict": "tdab 续签腿 dialog 全门真点: 确认框(文案逐字在册)→atb903 月段 HQL(sysdate 202612 同形)→saveWithOther 三 store 联动"})
    # dump×3: 新协议行/tb91 '12' 行/夹具行(翻转态)
    new900 = new90[0].split("|")[0]
    t910 = t91[0].split("|")[0]
    AFTER["TDAB_xq_new_tb90"] = ora_after("TDAB_xq_new_tb90", "tb90", f"atb900={new900}")
    AFTER["TDAB_xq_tb91"] = ora_after("TDAB_xq_tb91", "tb91", f"atb910={t910}")
    AFTER["TDAB_xq_fix"] = ora_after("TDAB_xq_fix", "tb90", f"atb900={FIX}")
    # 清场: tb93 回迁先于删行(服务端 REQ 写侧含 TB93 批次迁移·同 O00b 课)→删 tb91 '12'
    # +tb90 新行→夹具 p 还原→门计数复核(838=tb93 链路完整性金标准)
    ora(f"UPDATE tb93 SET atb900={FIX} WHERE atb900={new900}")
    backup_delete("tb91", f"atb910={t910}", "o1tb91")
    backup_delete("tb90", f"atb900={new900}", "o1tb90new")
    # bae036=旧框架层交互保存自动盖(DB 当日·六件 bae 章之第六件·operBae 五件无此件)——还原
    ora(f"UPDATE tb90 SET atb90p='1', bae036=NULL WHERE atb900={FIX}")
    step("O1e_xq_cleanup", ora(f"SELECT atb90p FROM tb90 WHERE atb900={FIX}") == "1"
         and not ora_raw(f"SELECT atb900 FROM tb90 WHERE atb900={new900}")
         and ora(HQL_PASS) == base["gate"],
         {"note": "续签清场: tb93 回迁+tb91/tb90 新行 DELETE(备份先行)+夹具 p 还原+门计数复核",
          "gate": ora(HQL_PASS)})

    # ══ O2 tdab 终/中止腿(dialog 全门真点·入口=程序化 showDialog 绕 cont doCancel HQL 门) ══
    # 门考据: tdab_cont.js:74-79 doCancel 先 getCountByHql(有效员工)>0 即拦——夹具 58202 门计数
    # =838(O00c base.gate)>0→旧 UI 入口被拦=真点不可达·S 侧 openZz 无此门(差异登记族)
    gate_block = pg.evaluate("""(() => { try {
      var c = getCountByHql("%s", 0);
      return String(c);
    } catch(e) { return 'THROW ' + e.message.slice(0,80); } })()""" % HQL_PASS)
    opened2 = pg.evaluate("""(() => {
      try {
        DialogUtil.showDialog({
          url: unieap.appPath + "/pages/td/a/b/tdab_dialog_zz.jsp",
          title: "协议终/中止申请", height: "580", isClose:false, isExpand:false, width: "1200",
          dialogData: {atb900: '""" + str(FIX) + """', aab001: '21'},
          onComplete: function(row){}
        });
        return 'opened';
      } catch(e) { return 'THROW ' + e.message.slice(0,80); }
    })()""")
    dlg2 = frame_by(pg, "tdab_dialog_zz")
    step("O2a_zz_dialog_open", dlg2 is not None and opened2 == "opened",
         {"opened": opened2, "gate_count": gate_block,
          "verdict": "doCancel HQL 门计数>0(入口旧 UI 拦·S 无门=差异族)→showDialog 程序化绕门·dialog 全门真点照走"})
    pg.wait_for_timeout(4500)  # doQuery 链(tb93→ab01→tb90Store_zz bind+atb90u/bae 六件→tb91 addRow→form_2)
    pre2 = dlg2.evaluate("""(() => { try {
      var z = getRow('tb90Store_zz', 0), t91 = getRow('tb91Store', 0);
      return JSON.stringify({z_state: z ? String(z.getItemValue('__state__')) : 'NO',
        z_90u: z ? String(z.getItemValue('atb90u')) : '', z_90r: z ? String(z.getItemValue('atb90r')) : '',
        z_913pre: t91 ? String(t91.getItemValue('atb913')).slice(0,50) : ''});
    } catch(e) { return 'THROW ' + e.message.slice(0,100); } })()""")
    pre2 = json.loads(pre2) if isinstance(pre2, str) and pre2.startswith("{") else {"RAW": str(pre2)}
    # 判据同 O1b: 业务值(z_90r='2'+z_90u 已盖 now+atb913 文案预拼)为准·状态属性转诊断
    step("O2b_zz_preset_rows", pre2.get("z_90r") == "2" and pre2.get("z_90u") not in ("", "null", "undefined", "NO")
         and "终/中止" in pre2.get("z_913pre", ""),
         dict(pre2, verdict="doQuery 预置面: tb90Store_zz bind(载入腿 atb90u=now+atb90r='2'+bae 六件)+tb91 '14'+atb913 文案预拼; __state__ 转诊断"))
    fill2 = dlg2.evaluate(fill_js("form_1", KV_ZZ))
    inj2 = dlg2.evaluate(row_inject_js("tb90Store_zz", KV_ZZ))
    step("O2c_zz_fill_required", "THROW" not in inj2 and "detailValidate=" in fill2,
         {"fill": fill2[:260], "row_inject": inj2,
          "verdict": "atb90v 必录补录(标记文案·真形状域)=差异登记族(旧必录 vs S 空串过)"})
    saved2 = dlg2.evaluate("() => { try { btn_confirm.onClick(); return 'called'; } catch(e) { return 'THROW ' + e.message.slice(0,80); } }")
    pg.wait_for_timeout(7000)  # 两段 saveWithOther(第一段 POST+回调第二段)
    # wire 诊断(同 O1d 课: saveWithOther 数据端点 URL 无 REQ 名·URL+body 双查)
    hits2 = [n for n in net if "tdab_dialog_zz" in ((n[1] or "") + n[2]) or "tb90Store" in (n[1] or "")]
    t91z = ora_raw(f"SELECT atb910||'|'||atb911||'|'||atb912||'|'||atb91z||'|'||substr(atb913,1,30) FROM tb91 "
                   f"WHERE atb91z={FIX} AND atb911='14' AND TRUNC(aae036)=TRUNC(SYSDATE)")
    fix_pr = ora(f"SELECT atb90p||'|'||atb90r FROM tb90 WHERE atb900={FIX}")
    fix_910 = ora(f"SELECT nvl(to_char(atb910),'N') FROM tb90 WHERE atb900={FIX}")
    out["ora_evidence"].append({"leg": "O2_zz", "wire_diag": hits2[-1] if hits2 else None,
                                "errs": errs[-3:]})
    # 断言业务三证(tb91 '14'+夹具 0|2+atb910 回填=两段双存铁证: fix.atb910==tb91 主键
    # 意味第二段回调写发生)——ORA 副作用只能经 8091 真通道产生
    step("O2d_zz_terminate", bool(t91z) and fix_pr == "0|2"
         and fix_910 == t91z[0].split("|")[0],
         {"saved": saved2, "tb91_14": t91z[0] if t91z else None, "fix_pr": fix_pr,
          "fix_atb910": fix_910, "wire_rounds": len(hits2),
          "verdict": "终/中止腿 dialog 全门真点: 两段 saveWithOther(第二段 atb910 回填+atb91z=旧协议号 58202)——S 侧 TdaProtocolCases 单事务等价"})
    t910z = t91z[0].split("|")[0]
    AFTER["TDAB_zz_tb91"] = ora_after("TDAB_zz_tb91", "tb91", f"atb910={t910z}")
    AFTER["TDAB_zz_fix"] = ora_after("TDAB_zz_fix", "tb90", f"atb900={FIX}")
    # 清场: tb91 '14' 删+夹具 p/r/910/90u/90v/bae 六件(含框架章 bae036)还原
    backup_delete("tb91", f"atb910={t910z}", "o2tb91")
    ora(f"UPDATE tb90 SET atb90p='1', atb90r='3', atb910=NULL, atb90u=NULL, atb90v=NULL, "
        f"bae011=NULL, bae017=NULL, bae019=NULL, bae020=NULL, bae022=NULL, bae036=NULL WHERE atb900={FIX}")
    step("O2e_zz_cleanup",
         ora(f"SELECT atb90p||'|'||atb90r||'|'||nvl(to_char(atb910),'N')||'|'||nvl(bae011,'N')||'|'||nvl(to_char(bae036),'N') FROM tb90 WHERE atb900={FIX}") == "1|3|N|N|N",
         {"note": "终/中止清场: tb91 DELETE(备份先行)+夹具全列值复原(bae 六件含框架章 bae036·267 课)"})

    # ══ O3/O4 hz pass/next(tdck doAjax 等价面·按钮隐藏考据) ══
    pg.goto(OLD + "/lemis/pages/td/c/k/tdck_cont.jsp", wait_until="load", timeout=45000)
    pg.wait_for_timeout(5000)
    uu2 = pg.evaluate(INJ)
    vis = pg.evaluate("""(() => { try {
      var g = function(w) { try { return w.domNode.style.visibility || 'default'; } catch(e) { return '?'; } };
      return JSON.stringify({btn_all: g(btn_all), next_bz: g(jsid_next_bz), doAjax: typeof doAjax});
    } catch(e) { return 'THROW ' + e.message.slice(0,80); } })()""")
    step("O3a_tdck_hidden_buttons", isinstance(vis, str) and vis.startswith("{"),
         {"vis": vis, "verdict": "tdck 报增面 btn_all(报增成功)/jsid_next_bz visibility:hidden 运行时实证(page_init :15/:25 setVisible(false))→等价面=doAjax 直调"})
    # O3 pass(审核模式·atc9w0 非空): doAjax("tdck_tdckAjax",{atc9w0,atc900,flag:'bz'},cb,true)
    tc9w0 = base["tc9w"].split("|")[0]
    r3 = pg.evaluate("""(() => { try {
      var done = '';
      doAjax('tdck_tdckAjax',
        (function(){ var dc = new unieap.ds.DataCenter();
          dc.setParameter('atc9w0', '%s'); dc.setParameter('atc900', '%s'); dc.setParameter('flag', 'bz');
          return dc; })(),
        function(data) { window.__o3done = 'cb-ok'; }, true);
      return 'called:' + String(window.__o3done || 'pending');
    } catch(e) { return 'THROW ' + e.message.slice(0,100); } })()""" % (tc9w0, FIX_HZ))
    pg.wait_for_timeout(3000)
    # wire 诊断: doAjax 端点 URL 不含方法名(URL+body 双查)·业务翻转+回调为准
    hits3 = [n for n in net if "tdck_tdckAjax" in ((n[1] or "") + n[2]) or "tdck" in n[2]]
    p_after = ora(f"SELECT nvl(atc90p,'N') FROM tc90 WHERE atc900={FIX_HZ}")
    out["ora_evidence"].append({"leg": "O3_pass", "wire_diag": hits3[-1] if hits3 else None})
    step("O3b_hz_pass", p_after == "0",
         {"called": r3, "atc90p_pre": "N", "atc90p_post": p_after,
          "wire_diag": hits3[-1][:3] if hits3 else None, "tc9w0": tc9w0,
          "verdict": "hz pass 等价面: doAjax 审核模式(tc90.atc90p NULL→'0'·atc9w0=1397682 真点 tc9w 行)——S 侧 HzController.pass 同分支"})
    AFTER["HZ_tc90_pass"] = ora_after("HZ_tc90_pass", "tc90", f"atc900={FIX_HZ}")
    # O4 next(续月模式·atc9w0 空)
    r4 = pg.evaluate("""(() => { try {
      doAjax('tdck_tdckAjax',
        (function(){ var dc = new unieap.ds.DataCenter();
          dc.setParameter('atc9w0', ''); dc.setParameter('atc900', '%s'); dc.setParameter('flag', 'bz');
          return dc; })(),
        function(data) { window.__o4done = 'cb-ok'; }, true);
      return 'called';
    } catch(e) { return 'THROW ' + e.message.slice(0,100); } })()""" % FIX_HZ)
    pg.wait_for_timeout(3000)
    hits4 = [n for n in net if "tdck_tdckAjax" in ((n[1] or "") + n[2]) or "tdck" in n[2]]
    n_after = ora(f"SELECT aaa201||'|'||nvl(atc90p,'N') FROM tc90 WHERE atc900={FIX_HZ}")
    out["ora_evidence"].append({"leg": "O4_next", "wire_diag": hits4[-1] if hits4 else None})
    step("O4b_hz_next", n_after.startswith("202609|"),
         {"called": r4, "aaa201_pre": "202608", "after": n_after,
          "wire_diag": hits4[-1][:3] if hits4 else None,
          "verdict": "hz next 等价面: doAjax 续月模式(aaa201 202608→202609 数值+1)——S 侧 HzController.next 同分支"})
    AFTER["HZ_tc90_next"] = ora_after("HZ_tc90_next", "tc90", f"atc900={FIX_HZ}")
    ora(f"UPDATE tc90 SET atc90p=NULL, aaa201=202608 WHERE atc900={FIX_HZ}")
    step("O4c_hz_restore", ora(f"SELECT nvl(atc90p,'N')||'|'||aaa201 FROM tc90 WHERE atc900={FIX_HZ}") == "N|202608",
         {"note": "pass/next 还原(值复原·PK 定位)"})

    # ══ O5 query/ip 同源读面真点(tdcbf doQuery·REQ-5a25f wire 通道) ══
    pg.goto(OLD + "/lemis/pages/td/c/bf/tdcbf_cont.jsp", wait_until="load", timeout=45000)
    pg.wait_for_timeout(5000)
    q = pg.evaluate("""(() => { try { doQuery(); return 'called'; } catch(e) { return 'THROW ' + e.message.slice(0,80); } })()""")
    pg.wait_for_timeout(4000)
    rows5 = pg.evaluate("""(() => { try {
      var rs = getDS('tc04Store_grid').getRowSet();
      return String(rs.primary.length);
    } catch(e) { return 'THROW ' + e.message.slice(0,60); } })()""")
    # wire 诊断(同 O1d 课): interaction 端点 URL 无 REQ 名·URL+body 双查
    hits5 = [n for n in net if "5a25f270a96f4599aabedaf3b5530f34" in ((n[1] or "") + n[2])
             or "tc04Store" in (n[1] or "")]
    step("O5_ip_read_surface", q == "called" and "THROW" not in str(rows5) and rows5.isdigit()
         and int(rows5) > 0,
         {"called": q, "rows": rows5, "tc04_total": base["tc04"],
          "wire_diag": hits5[-1][:3] if hits5 else None,
          "verdict": "query/ip 同源读面(tdcbf tc04): doQuery→行集在网(10 行=页大小·总 972 如实记)·wire 诊断在册"})

    # ══ O6 azba 哨兵(ac01 修改真点·REQ-Save 全门) ══
    pg.goto(OLD + "/lemis/pages/az/b/a/azba_cont.jsp", wait_until="load", timeout=45000)
    pg.wait_for_timeout(5000)
    q6 = pg.evaluate("""(() => { try {
      getDS('ac01Store').setCondition('aac001 = %s');
      getDS('ac01Store').setInteraction('REQ-azba_cont-ac01Store-Query');
      getDS('ac01Store').query(function(){ window.__o6q = getRow('ac01Store',0).getItemValue('aac001'); });
      return 'called';
    } catch(e) { return 'THROW ' + e.message.slice(0,80); } })()""" % FIX_AC)
    pg.wait_for_timeout(3500)
    pre6 = pg.evaluate("""(() => { try {
      var row = getRow('ac01Store', 0);
      root_1_3.getBinding().bind(row);
      return JSON.stringify({aac001: String(row.getItemValue('aac001')), aae005: String(row.getItemValue('aae005'))});
    } catch(e) { return 'THROW ' + e.message.slice(0,80); } })()""")
    pre6 = json.loads(pre6) if isinstance(pre6, str) and pre6.startswith("{") else {"RAW": str(pre6)}
    # 266 O5 课: 直接 setItemValue 行值不置 form 修改态→doSave isModifiedAndValidate 走
    # 「数据未发生修改」分支不发 Save——须走 widget setValue(根 form walk 绑定名);
    # 必录墙: 旧 UI 六件必录(⑧族实例)→五件空必录一併补录(14054 真形状)
    set6 = pg.evaluate(fill_js("root_1_3", KV_AZBA))
    save6 = pg.evaluate("() => { try { doSave(); return 'called'; } catch(e) { return 'THROW ' + e.message.slice(0,80); } }")
    pg.wait_for_timeout(3500)
    mb6 = pg.evaluate(mboxes_js())
    hits6 = [n for n in net if "azba_cont-ac01Store-Save" in ((n[1] or "") + n[2]) or "ac01Store" in (n[1] or "")]
    v6 = ora(f"SELECT aae005 FROM ac01 WHERE aac001={FIX_AC}")
    out["ora_evidence"].append({"leg": "O6_azba", "wire_diag": hits6[-1] if hits6 else None,
                                "pre": pre6, "set_log": set6, "mboxes": mb6})
    step("O6_azba_sentinel", v6 == KV_AZBA["aae005"] and pre6.get("aac001") == str(FIX_AC),
         {"query": q6, "pre": pre6, "set_log": set6[:220], "save": save6, "after": v6,
          "mboxes": mb6[:100], "wire_diag": hits6[-1][:3] if hits6 else None,
          "verdict": "azba 哨兵真点: REQ-Query 定位 16654→widget 六件 setValue(⑧族必录补录)→doSave(REQ-Save)——S 侧 query.js azbaSave 同 REQ·五件补录=输入面差异登记"})
    AFTER["AZBA_ac01"] = ora_after("AZBA_ac01", "ac01", f"aac001={FIX_AC}")
    # 还原: SQL 复原(doSave 还原会再撞五件必录墙·清场面非主张面=SQL 合规·台账在册)
    ora(f"UPDATE ac01 SET aae005='13333333333', aae00c=NULL, cab299=NULL, aac013=NULL, "
        f"aae00p=NULL, aae00r=NULL WHERE aac001={FIX_AC}")
    v6r = ora(f"SELECT nvl(aae005,'N')||'|'||nvl(aae00c,'N')||'|'||nvl(cab299,'N')||'|'||nvl(aac013,'N')||'|'||nvl(aae00p,'N')||'|'||nvl(aae00r,'N') FROM ac01 WHERE aac001={FIX_AC}")
    step("O6b_azba_restore", v6r == "13333333333|N|N|N|N|N",
         {"restored": v6r, "note": "azba 还原: SQL 六件复原(五件必录补录回 NULL·哨兵回基态)"})

    # ══ O9 终态零残留 ══
    final = {
        "fix": ora(f"SELECT atb90p||'|'||atb90r||'|'||nvl(to_char(atb910),'N')||'|'||nvl(bae011,'N')||'|'||nvl(atb90v,'N')||'|'||nvl(to_char(bae036),'N') FROM tb90 WHERE atb900={FIX}"),
        "hz": ora(f"SELECT nvl(atc90p,'N')||'|'||aaa201 FROM tc90 WHERE atc900={FIX_HZ}"),
        "ac": ora(f"SELECT aae005 FROM ac01 WHERE aac001={FIX_AC}"),
        "ac5": ora(f"SELECT nvl(aae00c,'N')||'|'||nvl(cab299,'N')||'|'||nvl(aac013,'N')||'|'||nvl(aae00p,'N')||'|'||nvl(aae00r,'N') FROM ac01 WHERE aac001={FIX_AC}"),
        "gate": ora(HQL_PASS),
        "tb91_res": len(ora_raw(f"SELECT atb910 FROM tb91 WHERE (atb900='{FIX}' AND atb911='12' OR atb91z={FIX} AND atb911='14') AND TRUNC(aae036)=TRUNC(SYSDATE)")),
        "tb90_new_res": len(ora_raw(f"SELECT atb900 FROM tb90 WHERE atb90t='2' AND atb90r='1' AND atb900<>{FIX} AND TRUNC(aae036)=TRUNC(SYSDATE)")),
        "pgerr": [e for e in errs if "getConstructTree" not in e],
    }
    out["final"] = final
    step("O9_final_zero_residue",
         final["fix"] == "1|3|N|N|N|N" and final["hz"] == "N|202608" and final["ac"] == "13333333333"
         and final["ac5"] == "N|N|N|N|N" and final["gate"] == base["gate"]
         and final["tb91_res"] == 0 and final["tb90_new_res"] == 0 and not final["pgerr"],
         final)
    ctx.close()
    b.close()

json.dump(AFTER, open(f"{W}/ora_after_w2.json", "w"), ensure_ascii=False, indent=1)
print("AFTER faces:", sorted(AFTER.keys()), "-> work/ddcp267/ora_after_w2.json")
print("VERDICT:", "PASS" if all(s["ok"] for s in out["steps"]) else "FAIL")
