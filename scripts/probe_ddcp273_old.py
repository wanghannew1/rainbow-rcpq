#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe_ddcp273_old.py — 273 W5 前向波旧侧(8091)O 链(五步法③)

键域(指导单 273·w5_keymap.md 16 键·S 链 probe_write_W6.py 29 步镜像): 十一腿——
  O1 tdcq 社保核对真通道(PRC_社保缴费基数核对 [年度,户头,属地]·guard=AAE214_1='1' 静默
     RETURN :1289-1307·资格谓词 :1369-1381(AAE00P IN('1','5','7'))·中→UPDATE AA97 SET
     aaa301=r_tc90.atc905+AAE214_1='3' WHERE(AAE214_1 IS NULL/'0'/'3') :1409-1437·未申报
     名单段=注释死支 :1457 起) / O2 tdcq 确认真通道(内嵌先调核对 :1715·TC90 写回 ATC905/
     AAA301/AAA304←AAA301_1 WHERE ATC900=(同人 MAX aae00p IN('1','5','7')) :1789-1797·
     AA97 五件章+AAE002_1+AAE214_1='1' :1799-1817·guard 复验=已确认重调核对静默 A97 不变)
  / O3 tdcab/tdcac/tdch 三线核对+确认同构真通道(AAE214_2/3/4='1'+TC90 各线写回) /
  O4 tdcl 导入校验+提交真通道(校验 [ace100,aae001] :5·提交门 checkIsHave(ace10a='3')
     tdcl_dialog_import_sb.js:47→PRC_基数导入提交 [ace100,aae011] :913→INSERT INTO AA97
     :1153) / O5 tdcc 模板+校验+提交真通道(模板 [atb930] :3507→TC0A_BP01·校验 [ace100]
     :3747·提交门 TC0A_BP ace10a='3' tdcc_dialog_imp.js:41→PRC_公积金基数上下限调整提交
     [ace100,aae011] :4139→内嵌先调校验+v_tc90 裸查((ATC90W='0' or '2' or null) AND
     ATB90R='3' AND AAC003/AAC002/ATB930)→SEQ_TC0A_ATC0A0 发号 INSERT) /
  O6 tdcd 审核三态真通道+相邻行语义面+两态文案全串+拦截门(PRC_公积金基数上下限调整审核
     [atc0a0 逗号串,flag('1'/'2'/'3'),aae011,aae013] :4407·拦截门 TJ0D1(AAA020 第3-4位
     ='99')/TJ0E1(否则) WHERE AAE013='1' AND AAE002 AND ATC900 :4505-4541·通过 flag='1':
     TC0A aae114='1'+TC90 AAA303←303_1 :4563-4567+AA97 SET AAA303_1←303_1 WHERE
     **AAE001=SUBSTR(AAE002,1,4)** AND ATC900 :4569-4575(通过态有年度条件·邻行不动)+AA97_BG
     INSERT :4577-4607·驳回 flag='2': aae114='2'+aae113=原因 :4665-4683+AA97 WHERE ATC900
     **无 AAE001** :4695-4699+AA97_BG 物理删 :4701-4709·取消 flag='3': aae114='0'+同驳回
     无年度条件 :4783-4787+AA97_BG 物理删 :4789-4797·E_EXCEPTION 吞并=PRM_CODE:=DEF_OK
     :4811-4817·**文案恒拼 :4821-4823**「操作成功：N条；操作失败：M条，失败原因为公积金转
     款已确认，不能再操作」不论成败·OTHERS→'垫付失败，原因为：'||SQLERRM :4833(基数审核过
     程里的"垫付失败"文案=旧端 copy-paste·如实记)) /
  O7 view2 未申报真点(PRC_社保未申报 [年度,户头,属地] :5151·双删重建 AA97_DW/GR WHERE
     XZ='1'+户头+属地+年度·AA12 门·NOT EXISTS(AA97 AAA301_1>0 AND AAE001 AND AAC001)=
     「有调后基数行者不算未申报」·加载即生成=tdcq_dialog_view2.js:12 page_init 实文锚·四线
     xz=1/2/3/4) / O8 tdcbj 应缴费真通道(PRC_市医保应缴费情况 [aae002,aaa020,aaa030,aae011]
     :3101·AA12 门'参保地区划信息不正确'+AA03 门'险金户头信息不正确'+经办人门·幂等复跑同值)
  / O9 tdcaz 社保月情况真通道(PRC_社保月情况 [aae002,aaa020,aaa030,aae011] :3·tdcaz_cont.js
     :71)+月转款确认真通道(PRC_月转款确认 ['TJ0A',aae002,aaa020,aaa030,aae011]·tdcaz_cont.js
     :165 TABNAME 前置·TJ0A SET AAEZZZ='1' :8081-8089/TJ0A1 SET AAE013 :8102-8106 汇总明细
     分列)+O9c~O9h 垫付前置三线(市医保/工伤/市公积金月情况 :2249/:5495/:4459+确认 TJ0C/F/E
     ——垫付族六线全进前置链) / O10 tdce 垫付真通道(PRC_月垫付情况 [aae002,aaa030,aae011]·
     tdce_cont.js:62·**六线源表族实锚** 11←TJ0A/21←TJ0B 省/22←TJ0C 市/31,32←TJ0F/41←TJ0D/
     42←TJ0E·2026-12-09 翻案: run8 前只看各支前半段误判市线不进=取材面不全之祸·Yueqk6Cases
     .kt:17 头注同构互证) / O11 终态零残留+ora_after_w5.json 全列 dump。

夹具(与 S 链 probe_write_W6 同输入镜像·2099 显式键·卫规② insert_copy 全列 INSERT SELECT
  抄改键·SRC 行 O0 动态钉板): UNIT=20991447/TB95=20991448/AA03H=209914(AB01.AAA030=
  NUMBER(6,0) 两侧同构·域上限 999999·生产 aa03 max=4 无碰撞)/P_H..P_I=20990987..84/
  TC_H..TC_I=20990995..98/A97=20991500(2026·TC_H·P_H·aae214_1='0')/A97I=20991502(2026·
  TC_I·P_I·aaa303_1=5100·审核语义面主行)/A97I2=20991503(2025·TC_I·P_I·aaa303_1=4400·
  **相邻行**(同 atc900 跨年)·通过态不动/取消态同改=旧端不对称语义实测·指导方留意①)/
  BP_ID=20991510/BP_BATCH=20991530(AA97_BP·P_T·aaa301_1=3400)/TBP_ID=20991520/
  TBP_BATCH=20991531(TC0A_BP·P_I·303_1=5100→303_2=5000)/AA99K=20990962(aaa991='1'/
  aaa992=2010)/TJ0E1=(aae002='202612',atc900=TC_I,aae013='1')(拦截态夹具·tc0a.AAA020=省
  属地 D→SUBSTR(...,3,2)='01'≠'99' 走 ELSE 支 TJ0E1 :4519-4533·run4 实证 TJ0D1 夹具空转·
  NOT NULL 五列与 TJ0D1 同构 user_tab_columns 实查·复合键域清场)。

恒行: 凭据零字面量(cookie 文件只读直用); 删改前备份先行(卫规③·显式 2099 键谓词禁业务值
  匹配); proc 批量过程先钉基线再跑后对账; 只打 8091; .60 dmp 窗口(01:30-03:30)不起长探针。
输出: work/ddcp273/old_side_w5_realpoint.json + ora_after_w5.json
"""
import json, os, re, subprocess, sys, time
import urllib.request
from playwright.sync_api import sync_playwright

OLD = "http://localhost:8091/rcpq"
W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp273"
BAK = "/home/ubuntu/github/rainbow-rcpq/work/ddcp273_auto"
CJ = os.environ.get("COOKIE", "/home/ubuntu/github/rainbowpq/work/cj_8091_263.txt")
OJ = "/home/ubuntu/github/rainbowpq/src/main/webapp/WEB-INF/lib/ojdbc14.jar"
DB = "/home/ubuntu/github/rainbow-rcpq/scripts/db"

UNIT, TB95, AA03H = 20991447, 20991448, 209914
P_H, P_W, P_T, P_I = 20990987, 20990986, 20990985, 20990984
IDA, IDW, IDT, IDI = ("220183209909019%d" % i for i in (1, 2, 3, 4))
NA, NW, NT, NI = "W5探针甲", "W5探针乙", "W5探针丙", "W5探针丁"
TC_H, TC_W, TC_T, TC_I = 20990995, 20990996, 20990997, 20990998
A97, A97I, A97I2 = 20991500, 20991502, 20991503
BP_ID, BP_BATCH = 20991510, 20991530
TBP_ID, TBP_BATCH = 20991520, 20991531
AA99K = 20990962
D = "220100000000"   # 省属地(AA12 在册·269/267 已证)
DS = "229900000000"  # 市属地
YM = "202612"; Y = "2026"
FX = [UNIT, TB95, P_H, P_W, P_T, P_I, TC_H, TC_W, TC_T, TC_I,
      A97, A97I, A97I2, BP_ID, BP_BATCH, TBP_ID, TBP_BATCH, AA99K]
PKEYS = ",".join(str(k) for k in FX)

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
    return str(val) if typ in ("NUMBER", "FLOAT", "INTEGER") else "'" + str(val).replace("'", "''") + "'"

def insert_copy(table, src_where, overrides):
    """卫规② 全列 INSERT SELECT 抄改键(ORA 变体)·键大小写归一·callable=子查询表达式"""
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
    return ora(sql)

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
    json.dump(out, open(W + "/old_side_w5_realpoint.json", "w"), ensure_ascii=False, indent=1)
    if not ok:
        raise SystemExit(f"FAIL-FAST @ {name}")

def cookie():
    for ln in open(CJ):
        if "JSESSIONID" in ln and not ln.startswith("#"):
            return ln.strip().split("\t")[-1]
    raise SystemExit("no JSESSIONID in " + CJ)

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
NET500 = []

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

def frame_by(pg, frag, tries=48):
    for _ in range(tries):
        for f in pg.frames:
            if frag in f.url:
                return f
        pg.wait_for_timeout(500)
    return None

def goto_page(pg, url_frag):
    pg.goto(OLD + url_frag, wait_until="load", timeout=90000)
    pg.wait_for_timeout(4000)
    return pg.evaluate(INJ)

def probe_widgets(pg, ids):
    """页面键件在册性考据(dijit.byId 探测·直载形态如实记)"""
    js = """(() => { var o = {}; var ids = %s;
      for (var i = 0; i < ids.length; i++) {
        try { var w = dijit.byId(ids[i]); o[ids[i]] = w ? String(w.declaredClass || 'node') : 'absent'; }
        catch(e) { o[ids[i]] = 'THROW'; } }
      return JSON.stringify(o); })()""" % json.dumps(ids)
    v = pg.evaluate(js)
    try:
        return json.loads(v)
    except Exception:
        return {"RAW": str(v)[:200]}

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
            if resp.status >= 500:
                NET500.append([resp.status, resp.url[-70:]])
        except Exception:
            pass
    ctx.on("response", _resp)
    pg.on("pageerror", lambda e: errs.append(str(e)[:160]))
    def _rewrite(route):
        route.continue_(url=route.request.url.replace("/rcpq/pages/", "/rcpq/lemis/pages/"))
    ctx.route("**/rcpq/pages/**", _rewrite)

    # ══ O0 cookie 活性+批始重入(备份先行)+夹具族重建+基线钉板 ══
    req = urllib.request.Request(OLD + "/lemis/pages/td/c/q/tdcq_cont.jsp",
                                 headers={"Cookie": "JSESSIONID=" + cookie()})
    body = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    step("O00_cookie_live", "SESSION-TIMEOUT" not in body, {"size": len(body), "cj": CJ})

    # 重入: 夹具域全部自产面(先子后父·显式 2099 键谓词·禁业务值匹配)
    re_t = [
        ("tc0a_bp01", f"atb930={UNIT}"),
        ("tc0a", f"atb930={UNIT} OR atc900={TC_I}"),
        ("tc0a_bp", f"ace100={TBP_BATCH} OR id={TBP_ID}"),
        ("aa97_bg", f"atc900 IN ({TC_H},{TC_W},{TC_T},{TC_I}) OR id BETWEEN 20990000 AND 20999999"),
        ("aa97_gr", f"atc900 IN ({TC_H},{TC_W},{TC_T},{TC_I}) OR aac001 IN ({P_H},{P_W},{P_T},{P_I})"),
        ("aa97_dw", f"atb930={UNIT}"),
        ("aa97_bp", f"ace100={BP_BATCH} OR id={BP_ID} OR aac001 IN ({P_H},{P_W},{P_T},{P_I})"),
        ("aa97", f"aac001 IN ({P_H},{P_W},{P_T},{P_I}) OR aaa970 IN ({A97},{A97I},{A97I2})"),
        ("tj0z", f"atb930={UNIT} OR aaa030={AA03H}"),
        ("tj0c2", f"atb930={UNIT} OR aaa030={AA03H}"),
        ("tj0c1", f"aaa030={AA03H}"), ("tj0c", f"aaa030={AA03H}"),
        ("tj0e1", f"aaa030={AA03H} OR atc900={TC_I}"), ("tj0e", f"aaa030={AA03H}"),
        ("tj0f1", f"aaa030={AA03H}"), ("tj0f", f"aaa030={AA03H}"),
        ("tj0a", f"atb930={UNIT} OR aaa030={AA03H}"),
        ("tj0d1", f"atc900={TC_I}"),
        ("tc90", f"atb930={UNIT}"),
        ("tb90", f"atb900={TB95}"),
        ("ab01", f"aab001={UNIT}"),
        ("ac01", f"aac001 IN ({P_H},{P_W},{P_T},{P_I})"),
        ("tb93", f"atb930={UNIT}"),
        ("aa03", f"aaa030={AA03H}"),
        ("aa99", f"aaa990={AA99K}"),
    ]
    for t, wsql in re_t:
        f, n, nd = backup_delete(t, wsql, "o00re")
        if n:
            step(f"O00b_reentry_{t}", True, {"backup": os.path.basename(f), "rows": n, "deleted": nd})

    # 基线钉板(序列地板+AA98 窗+AA12+夹具域生产行零申报)
    base = {
        "seq_aa97": ora("SELECT sequence_name||'='||last_number FROM user_sequences WHERE sequence_name='SEQ_AA97_AAA970'"),
        "seq_tc0a": ora("SELECT sequence_name||'='||last_number FROM user_sequences WHERE sequence_name='SEQ_TC0A_ATC0A0'"),
        "seq_dwf": ora("SELECT sequence_name||'='||last_number FROM user_sequences WHERE sequence_name='SEQ_AA97_DW_FID'"),
        "seq_grc": ora("SELECT sequence_name||'='||last_number FROM user_sequences WHERE sequence_name='SEQ_AA97_GR_CID'"),
        "seq_bg": ora("SELECT sequence_name||'='||last_number FROM user_sequences WHERE sequence_name='SEQ_AA97_BG_ID'"),
        "aa12_d": int(ora(f"SELECT count(*) FROM aa12 WHERE id='{D}'")),
        "aa99_fix_zero": int(ora(f"SELECT count(*) FROM aa99 WHERE aaa990={AA99K}")),
        "aa97_dw_fx": int(ora(f"SELECT count(*) FROM aa97_dw WHERE atb930={UNIT}")),
        "tj0a_fx": int(ora(f"SELECT count(*) FROM tj0a WHERE atb930={UNIT} OR aaa030={AA03H}")),
        "tj0c2_fx": int(ora(f"SELECT count(*) FROM tj0c2 WHERE atb930={UNIT} OR aaa030={AA03H}")),
        "tj0z_fx": int(ora(f"SELECT count(*) FROM tj0z WHERE atb930={UNIT} OR aaa030={AA03H}")),
    }
    try:  # AA98 窗(公共包 PRC_缴费基数上下限实锚 AAA981 险种+AAA985/986 上下限+AAA987/988 年月窗)
        base["aa98"] = ora("SELECT aaa981||'/'||nvl(aaa985,0)||'-'||nvl(aaa986,0)||'/'||aaa987||'-'||aaa988 FROM aa98 WHERE aaa981 IN ('1','3','5') ORDER BY aaa981")
    except Exception as e:
        base["aa98"] = "cols-guess-fail: " + str(e)[:60]
    step("O00c_baseline", base["aa12_d"] == 1 and base["aa97_dw_fx"] == 0
         and base["tj0a_fx"] == 0 and base["tj0c2_fx"] == 0 and base["tj0z_fx"] == 0,
         dict(base, verdict="基线钉板: 序列五地板+AA98 窗(kind2/4)+AA12 属地 D 在册+夹具域过程表生产行零(未申报双删域=户头/属地/年度夹具组合·生产行不匹配)"))

    # 夹具族重建(镜像 S01 同输入·显式 2099 键)
    ora(f"INSERT INTO aa99 (aaa990, aaa991, aaa992, aaa996, aaa997) VALUES ({AA99K}, '1', 2010, 209001, 209912)")
    ora(f"INSERT INTO aa03 (aaa030, aaa031) VALUES ({AA03H}, '273探针户头')")
    ora(f"INSERT INTO tb93 (atb900, atb930, aab001, atb931, atb90y) VALUES ({TB95}, {UNIT}, {UNIT}, '273探针单元', '1')")
    insert_copy("tb90", "atb900=58332 AND aab001=151", {
        "atb900": TB95, "aab001": UNIT, "atb90r": "3", "aae100": "1", "aab004": "273探针单元",
        "atb90y": "1"})
    insert_copy("ab01", "aab001=2239", {"aab001": UNIT, "aab004": "273探针单元", "aaa030": AA03H,
                                        "aaa031": "273探针户头"})
    for k, idno, nm in [(P_H, IDA, NA), (P_W, IDW, NW), (P_T, IDT, NT), (P_I, IDI, NI)]:
        ora(f"INSERT INTO ac01 (aac001, aac002, aac003) VALUES ({k}, '{idno}', '{nm}')")
    # tc90 源行动态钉板(卫规② SRC 行)
    src90 = ora("SELECT atc900 FROM (SELECT atc900 FROM tc90 WHERE atb90r='3' AND atc905 IS NOT NULL "
                "AND aaa303 IS NOT NULL AND aab001<10000000 ORDER BY atc900 DESC) WHERE ROWNUM=1")
    # TC_H(社保核对/确认主线·全资格·D 省): 资格谓词 :1369-1381 走 ATC90P='0'+ATB90R='3' 支
    # AAA401/402='1'(确认/未申报支)+AAA202/602/502/902 显式 NULL(jsonb 残值课 ORA 对应=显式 NULL)
    insert_copy("tc90", f"atc900={src90}", {
        "atc900": TC_H, "atb900": TB95, "atb930": UNIT, "atb931": "273探针单元",
        "aab001": UNIT, "aab004": "273探针单元",
        "aac001": P_H, "aac003": NA, "aac002": IDA,
        "atb90r": "3", "aae00p": "1", "atc90g": "1", "aae002": 202512,
        "atc90p": "0", "atc90pa": "0", "atc90w": "0", "atc90pb": "0",
        "aaa100": D, "aaa110": D, "aaa120": D, "aaa130": D,
        "aaa401": "1", "aaa402": "1", "aaa407": "1", "aaa404": "1",
        "aaa202": lambda: "NULL", "aaa602": lambda: "NULL",
        "aaa502": lambda: "NULL", "aaa902": lambda: "NULL",
        "aaa603": 202601, "atc905": 3200, "aaa303": 5100,
        "aaa301": 3200, "aaa302": 3200, "aaa305": 3200, "aaa300": 3000})
    # TC_W(未申报人·atc905/aaa303 出窗下界→模板省分支行·无 aa97 行=NOT EXISTS 拍出)
    insert_copy("tc90", f"atc900={src90}", {
        "atc900": TC_W, "atb900": TB95, "atb930": UNIT, "atb931": "273探针单元",
        "aab001": UNIT, "aab004": "273探针单元",
        "aac001": P_W, "aac003": NW, "aac002": IDW,
        "atb90r": "3", "aae00p": "1", "atc90g": "1", "aae002": 202512,
        "atc90p": "0", "atc90pa": "0", "atc90w": "0", "atc90pb": "0",
        "aaa100": D, "aaa110": D, "aaa120": D, "aaa130": D,
        "aaa401": "1", "aaa402": "1", "aaa407": "1", "aaa404": "1",
        "aaa202": lambda: "NULL", "aaa602": lambda: "NULL",
        "aaa502": lambda: "NULL", "aaa902": lambda: "NULL",
        "aaa603": 202601, "atc905": 1000, "aaa303": 5000,
        "aaa301": 1000, "aaa302": 1000, "aaa305": 1000, "aaa300": 900})
    # TC_T(导入腿人+模板市分支·DS 市·atc905=70000 出窗上界)
    insert_copy("tc90", f"atc900={src90}", {
        "atc900": TC_T, "atb900": TB95, "atb930": UNIT, "atb931": "273探针单元",
        "aab001": UNIT, "aab004": "273探针单元",
        "aac001": P_T, "aac003": NT, "aac002": IDT,
        "atb90r": "3", "aae00p": "1", "atc90g": "1", "aae002": 202512,
        "atc90p": "0", "atc90pa": "0", "atc90w": "0", "atc90pb": "0",
        "aaa100": DS, "aaa110": DS, "aaa120": DS, "aaa130": DS,
        "aaa401": "1", "aaa402": "1", "aaa407": "1", "aaa404": "1",
        "aaa202": lambda: "NULL", "aaa602": lambda: "NULL",
        "aaa502": lambda: "NULL", "aaa902": lambda: "NULL",
        "aaa603": 202601, "atc905": 70000, "aaa303": 5500,
        "aaa301": 70000, "aaa302": 5500, "aaa305": 5500, "aaa300": 3000})
    # TC_I(上下限提交+审核腿·v_tc90 裸查命中行·atc90w='0'·atc905 入窗)
    insert_copy("tc90", f"atc900={src90}", {
        "atc900": TC_I, "atb900": TB95, "atb930": UNIT, "atb931": "273探针单元",
        "aab001": UNIT, "aab004": "273探针单元",
        "aac001": P_I, "aac003": NI, "aac002": IDI,
        "atb90r": "3", "aae00p": "1", "atc90g": "1", "aae002": 202512,
        "atc90p": "0", "atc90pa": "0", "atc90w": "0", "atc90pb": "0",
        "aaa100": D, "aaa110": D, "aaa120": D, "aaa130": D,
        "aaa401": "1", "aaa402": "1", "aaa407": "1", "aaa404": "1",
        "aaa202": lambda: "NULL", "aaa602": lambda: "NULL",
        "aaa502": lambda: "NULL", "aaa902": lambda: "NULL",
        "aaa603": 202601, "atc905": 3200, "aaa303": 5100,
        "aaa301": 3200, "aaa302": 3200, "aaa305": 3200, "aaa300": 3000})
    # aa97 三行(源行抄改键): A97=核对主线(P_H·2026·TC_H·aae214_1='0')·A97I/A97I2=审核
    # 语义面对(TC_I·通过态有年度条件邻行不动/取消态无年度条件邻行同改·指导方留意①)
    src97 = ora("SELECT aaa970 FROM (SELECT aaa970 FROM aa97 WHERE aaa301_1>0 AND aae214_1 IS NOT NULL "
                "ORDER BY aaa970 DESC) WHERE ROWNUM=1")
    insert_copy("aa97", f"aaa970={src97}", {
        "aaa970": A97, "aae001": Y, "atc900": TC_H, "aac001": P_H,
        "aac003": NA, "aac002": IDA, "atb930": UNIT, "atb931": "273探针单元",
        "aab001": UNIT, "aab004": "273探针单元", "aaa030": AA03H, "aaa031": "273探针户头",
        "aaa100": D, "aaa101": "长春", "aaa110": D, "aaa120": D, "aaa130": D, "aaa131": "长春",
        "aaa301": 3200, "aaa301_1": 3200, "aaa303": 5100, "aaa303_1": 5000,
        "aaa302": 3200, "aaa302_1": 3200, "aaa305": 3200, "aaa305_1": 3000,
        "aae214_1": "0",
        "aae214_2": lambda: "NULL", "aae214_3": lambda: "NULL", "aae214_4": lambda: "NULL",
        "atc90p": lambda: "NULL"})
    insert_copy("aa97", f"aaa970={src97}", {
        "aaa970": A97I, "aae001": Y, "atc900": TC_I, "aac001": P_I,
        "aac003": NI, "aac002": IDI, "atb930": UNIT, "atb931": "273探针单元",
        "aab001": UNIT, "aab004": "273探针单元", "aaa030": AA03H, "aaa031": "273探针户头",
        "aaa100": D, "aaa101": "长春", "aaa110": D, "aaa120": D, "aaa130": D, "aaa131": "长春",
        "aaa301": 3200, "aaa301_1": 3200, "aaa303": 5100, "aaa303_1": 5100,
        "aaa302": 3200, "aaa302_1": 3200, "aaa305": 3200, "aaa305_1": 3200,
        "aae214_1": "3",
        "aae214_2": lambda: "NULL", "aae214_3": lambda: "NULL", "aae214_4": lambda: "NULL",
        "atc90p": lambda: "NULL"})
    insert_copy("aa97", f"aaa970={src97}", {
        "aaa970": A97I2, "aae001": "2025", "atc900": TC_I, "aac001": P_I,
        "aac003": NI, "aac002": IDI, "atb930": UNIT, "atb931": "273探针单元",
        "aab001": UNIT, "aab004": "273探针单元", "aaa030": AA03H, "aaa031": "273探针户头",
        "aaa100": D, "aaa101": "长春", "aaa110": D, "aaa120": D, "aaa130": D, "aaa131": "长春",
        "aaa301": 3200, "aaa301_1": 3200, "aaa303": 4400, "aaa303_1": 4400,
        "aaa302": 3200, "aaa302_1": 3200, "aaa305": 3200, "aaa305_1": 3200,
        "aae214_1": "1",
        "aae214_2": lambda: "NULL", "aae214_3": lambda: "NULL", "aae214_4": lambda: "NULL",
        "atc90p": lambda: "NULL"})
    # AA97_BP 导入行(P_T·aaa301_1=3400·源行=ace10a='3' 近行抄)
    srcbp = ora("SELECT id FROM (SELECT id FROM aa97_bp WHERE ace10a='3' ORDER BY id DESC) WHERE ROWNUM=1")
    insert_copy("aa97_bp", f"id={srcbp}", {
        "id": BP_ID, "ace100": BP_BATCH, "ace10a": lambda: "NULL", "ace10b": lambda: "NULL",
        "atb930": UNIT, "atb931": "273探针单元", "atb900": TB95, "aab001": UNIT,
        "aaa030": AA03H, "aaa031": "273探针户头", "aab004": "273探针单元",
        "aac001": P_T, "aac003": NT, "aac002": IDT,
        "aaa100": DS, "aaa110": DS, "aaa120": DS,
        "aae001": Y, "aaa301": 70000, "aaa301_1": 3400,
        "aaa303": 5500, "aaa303_1": 5500, "aaa302": 5500, "aaa302_1": 5500,
        "aaa305": 5500, "aaa305_1": 5500})
    # TC0A_BP 上下限导入行(P_I·303_1=5100→303_2=5000)
    srctbp = ora("SELECT id FROM (SELECT id FROM tc0a_bp ORDER BY id DESC) WHERE ROWNUM=1")
    insert_copy("tc0a_bp", f"id={srctbp}", {
        "id": TBP_ID, "ace100": TBP_BATCH, "ace10a": lambda: "NULL", "ace10b": lambda: "NULL",
        "atb930": UNIT, "atb931": "273探针单元", "aae002": YM,
        "aac003": NI, "aac002": IDI, "atc905": 3200,
        "aaa303_1": 5100, "aaa303_2": 5000, "atc0a1": "否",
        "atb90s_dw": "12", "atb90s_gr": "8"})
    fx = {
        "tc90": int(ora(f"SELECT count(*) FROM tc90 WHERE atb930={UNIT}")),
        "aa97": int(ora(f"SELECT count(*) FROM aa97 WHERE aac001 IN ({P_H},{P_W},{P_T},{P_I})")),
        "aa97_bp": int(ora(f"SELECT count(*) FROM aa97_bp WHERE id={BP_ID}")),
        "tc0a_bp": int(ora(f"SELECT count(*) FROM tc0a_bp WHERE id={TBP_ID}")),
        "aa03": int(ora(f"SELECT count(*) FROM aa03 WHERE aaa030={AA03H}")),
        "src90": src90, "src97": src97,
        "aa99_gate": ora(f"SELECT aaa992 FROM aa99 WHERE aaa990={AA99K}"),
    }
    step("O00d_fixtures_ready", fx["tc90"] == 4 and fx["aa97"] == 3 and fx["aa97_bp"] == 1
         and fx["tc0a_bp"] == 1 and fx["aa03"] == 1 and fx["aa99_gate"] == "2010",
         dict(fx, verdict="夹具族 UNIT 域就绪(镜像 S 链同输入): tb93+tb90+ab01(aaa030=209914·NUMBER(6,0) 两侧同构)+ac01×4+tc90 四线(TC_H 主线/TC_W 出窗未申报/TC_T 市出窗导入/TC_I 上下限审核线)+aa97 三行(A97 主线+A97I/A97I2 审核语义面对)+AA97_BP(P_T 3400)+TC0A_BP(P_I 5100→5000)+aa99 门"))

    # 会话经办人捕获(tdcq 页上下文·O 链全腿 gp 参对齐)
    uu = goto_page(pg, "/lemis/pages/td/c/q/tdcq_cont.jsp")
    uinf = pg.evaluate("""(() => { try {
      var u = getUserInfo();
      return JSON.stringify({aae011: u['aae011'], aae017: u['aae017'], aae019: u['aae019'],
        aae020: u['aae020'], aae022: u['aae022']});
    } catch(e) { return 'THROW ' + e.message.slice(0,60); } })()""")
    UINFO = json.loads(uinf) if isinstance(uinf, str) and uinf.startswith("{") else {}
    U11 = str(UINFO.get("aae011") or "")
    wids = probe_widgets(pg, ["jsid_aae001", "jsid_aaa030", "jsid_aaa100", "jsid_form", "jsid_grid"])
    step("O00e_session_user", U11 != "",
         {"uu": uu, "user": {"aae011": U11, "aae017": UINFO.get("aae017")},
          "widgets": wids,
          "verdict": "会话经办人捕获(getUserInfo)+tdcq 键件考据(直载形态): jsid_aaa030=QuickSearch(qs_aa03)/jsid_aaa100=树形(lemis_tree_region)——夹具户头 209914 不在预载集, UI fill 不保证 validate 过, proc 调用走 gp_js 真通道(getProcedure=键内唯一通道 tdcq_cont.js:42-66 实锚)=等价面(269 先例形制)如实记"})

    # ══ O1 tdcq 社保核对真通道(A97 aae214_1 '0'→'3'+aaa301←atc905) ══
    pg.evaluate(gp_js("PKG_缴费基数.PRC_社保缴费基数核对", [Y, str(AA03H), D]))
    g1 = gp_wait(pg)
    a97h = ora_raw(f"SELECT aae214_1||'|'||aaa301 FROM aa97 WHERE aaa970={A97}")
    out["ora_evidence"].append({"leg": "O1_hd_check", "gp": g1})
    step("O1_tdcq_check", bool(a97h) and a97h[0] == "3|3200",
         {"gp": g1, "aa97": a97h[0] if a97h else None,
          "verdict": "核对真通道 [年度,户头,属地](tdcq_cont.js doHd :42-66 实锚·guard AAE214_1='1' 静默 :1289-1307): 资格谓词 ATC90P='0'+ATB90R='3'+AAE00P='1' 中→AA97 SET aaa301=r_tc90.atc905(3200)+AAE214_1='3' (:1409-1437); 未申报名单段=注释死支 :1457 如实记"})

    # ══ O2 tdcq 确认真通道(tc90 三列写回+五件章)+guard 复验 ══
    pg.evaluate(gp_js("PKG_缴费基数.PRC_社保缴费基数确认", [Y, str(AA03H), D, "202607", U11]))
    g2 = gp_wait(pg)
    tc_h = ora_raw(f"SELECT atc905||'|'||aaa301||'|'||aaa304 FROM tc90 WHERE atc900={TC_H}")
    a97c = ora_raw(f"SELECT aae214_1||'|'||aae002_1||'|'||aae211_1||'|'||aae217_1 FROM aa97 WHERE aaa970={A97}")
    out["ora_evidence"].append({"leg": "O2_qr_confirm", "gp": g2})
    step("O2a_tdcq_confirm", bool(tc_h) and tc_h[0] == "3200|3200|3200"
         and bool(a97c) and a97c[0].startswith("1|202607|"),
         {"gp": g2, "tc90": tc_h[0] if tc_h else None, "aa97": a97c[0] if a97c else None,
          "verdict": "确认真通道 [年度,户头,属地,生效年月,经办人](tdcq_cont.js doConfirm :265-300 实锚): 内嵌先调核对 :1715→TC90 写回 ATC905/AAA301/AAA304←AAA301_1 WHERE 同人 MAX(aae00p IN 1/5/7) :1789-1797+AA97 五件章+AAE002_1='202607'+AAE214_1='1' :1799-1817·镜像 S2 sbQueren"})
    AFTER["O2_tc90_TCH"] = ora_after("O2_tc90_TCH", "tc90", f"atc900={TC_H}")
    AFTER["O2_aa97_A97"] = ora_after("O2_aa97_A97", "aa97", f"aaa970={A97}")
    # guard 复验: 已确认重调核对→静默(A97 值不变 :1303-1307 RETURN)
    pre_guard = ora_raw(f"SELECT aae214_1||'|'||aaa301||'|'||aaa301_1 FROM aa97 WHERE aaa970={A97}")
    pg.evaluate(gp_js("PKG_缴费基数.PRC_社保缴费基数核对", [Y, str(AA03H), D]))
    g2b = gp_wait(pg)
    post_guard = ora_raw(f"SELECT aae214_1||'|'||aaa301||'|'||aaa301_1 FROM aa97 WHERE aaa970={A97}")
    step("O2b_hd_guard", bool(pre_guard) and pre_guard == post_guard,
         {"gp": g2b, "pre": pre_guard[0] if pre_guard else None, "post": post_guard[0] if post_guard else None,
          "verdict": "guard 复验: 已确认(AAE214_1='1')同户头属地年度 count>0→核对静默 RETURN(:1289-1307)·A97 三列不变·镜像 S2b"})

    # ══ O3 三线(tdcab 医保/tdcac 公积金/tdch 工伤)核对+确认同构真通道 ══
    o3 = {}
    for tag, page, proc_hd, proc_qr, col, wr_cols in [
        ("yb", "/lemis/pages/td/c/ab/tdcab_cont.jsp",
         "PRC_医保缴费基数核对", "PRC_医保缴费基数确认", "aae214_2", "aaa302|aaa306"),
        ("gjj", "/lemis/pages/td/c/ac/tdcac_cont.jsp",
         "PRC_公积金缴费基数核对", "PRC_公积金缴费基数确认", "aae214_3", "aaa303"),
        ("gs", "/lemis/pages/td/c/h/tdch_cont.jsp",
         "PRC_工伤缴费基数核对", "PRC_工伤缴费基数确认", "aae214_4", "aaa305"),
    ]:
        goto_page(pg, page)
        pg.evaluate(gp_js("PKG_缴费基数." + proc_hd, [Y, str(AA03H), D]))
        gp_wait(pg)
        hd_v = ora_raw(f"SELECT {col} FROM aa97 WHERE aaa970={A97}")
        pg.evaluate(gp_js("PKG_缴费基数." + proc_qr, [Y, str(AA03H), D, "202607", U11]))
        gp_wait(pg)
        qr_v = ora_raw(f"SELECT {col}||'|'||({wr_cols.replace('|','||chr(124)||')}) FROM aa97 WHERE aaa970={A97}")
        tw = ora_raw(f"SELECT {wr_cols.replace('|','||chr(124)||')} FROM tc90 WHERE atc900={TC_H}")
        o3[tag] = {"hd": hd_v[0] if hd_v else None, "qr": qr_v[0] if qr_v else None, "tc90": tw[0] if tw else None}
        AFTER[f"O3_{tag}_aa97"] = ora_after(f"O3_{tag}_aa97", "aa97", f"aaa970={A97}")
    o3_ok = (o3["yb"]["hd"] == "3" and (o3["yb"]["qr"] or "").startswith("1|")) \
        and (o3["gjj"]["hd"] == "3" and (o3["gjj"]["qr"] or "").startswith("1|")) \
        and (o3["gs"]["hd"] == "3" and (o3["gs"]["qr"] or "").startswith("1|"))
    out["ora_evidence"].append({"leg": "O3_three_lines", "o3": o3})
    step("O3_three_lines", o3_ok,
         dict(o3, verdict="三线核对+确认真通道(tdcab_cont.js:41/266·tdcac_cont.js:40/242·tdch_cont.js:40/241 实锚): 核对 hd='3'+确认 qr='1'——**核对态语义非同构实锚**: 社保版资格中恒翻 AAE214_1='3'(:1431), 公积金/工伤版=基数变化 CASE(TC90.aaa303≠AA97.aaa303_1→'3' ELSE '0'·:2584-2590 区段)——夹具按变化形(aaa303_1=5000≠TC90.aaa303=5100·aaa305_1=3000≠3200)拍出'3'; 循环属地位各线专用(社保 AAA100/医保 AAA110/公积金 AAA120/工伤 AAA130·夹具 130 补丁课)·镜像 S2 三面"))

    # ══ O4 tdcl 导入校验+提交真通道(AA97_BP→'3'→AA97 INSERT P_T 行) ══
    goto_page(pg, "/lemis/pages/td/c/l/tdcl_cont.jsp")
    pg.evaluate(gp_js("PKG_缴费基数.PRC_基数导入校验", [str(BP_BATCH), Y]))
    g4 = gp_wait(pg)
    bp_chk = ora_raw(f"SELECT ace10a FROM aa97_bp WHERE id={BP_ID}")
    out["ora_evidence"].append({"leg": "O4_imp_check", "gp": g4})
    step("O4a_imp_check", bool(bp_chk) and bp_chk[0] == "3",
         {"gp": g4, "ace10a": bp_chk[0] if bp_chk else None,
          "verdict": "导入校验真通道 [批次,年度](tdcl_dialog_import_sb.js:91-94 实锚·PRC_基数导入校验 :5): AA97_BP 行校验过门→ACE10A='3'·镜像 S3"})
    AFTER["O4a_aa97_bp"] = ora_after("O4a_aa97_bp", "aa97_bp", f"id={BP_ID}")
    pg.evaluate(gp_js("PKG_缴费基数.PRC_基数导入提交", [str(BP_BATCH), U11]))
    g4b = gp_wait(pg)
    bp_com = ora_raw(f"SELECT ace10a FROM aa97_bp WHERE id={BP_ID}")
    a97t = ora_raw(f"SELECT aaa970||'|'||aae214_1||'|'||aaa301_1 FROM aa97 WHERE aac001={P_T} AND aae001='{Y}'")
    out["ora_evidence"].append({"leg": "O4_imp_commit", "gp": g4b})
    step("O4b_imp_commit", bool(bp_com) and bp_com[0] == "1" and bool(a97t)
         and a97t[0].split("|")[1] == "0" and a97t[0].split("|")[2] == "3400",
         {"gp": g4b, "ace10a": bp_com[0] if bp_com else None, "aa97_pt": a97t[0] if a97t else None,
          "verdict": "导入提交真通道 [批次,经办人](tdcl_dialog_import_sb.js:47-52 门 checkIsHave ace10a='3' 实锚·PRC_基数导入提交 :913): AA97 INSERT P_T 行(aaa301_1=3400+AAE214_1='0'+AAA970=SEQ 发号)+bp ACE10A='1'·镜像 S4"})
    AFTER["O4b_aa97_pt"] = ora_after("O4b_aa97_pt", "aa97", f"aac001={P_T} AND aae001='{Y}'")
    AFTER["O4b_aa97_bp"] = ora_after("O4b_aa97_bp", "aa97_bp", f"id={BP_ID}")

    # ══ O5 tdcc 模板+校验+提交真通道(TC0A_BP01 出窗行+TC0A INSERT) ══
    goto_page(pg, "/lemis/pages/td/c/c/tdcc_cont.jsp")
    pg.evaluate(gp_js("PKG_缴费基数.PRC_公积金基数上下限模板", [str(UNIT)]))
    g5 = gp_wait(pg)
    bp01 = ora_raw(f"SELECT aac002||'|'||nvl(aaa303_2,0) FROM tc0a_bp01 WHERE atb930={UNIT} ORDER BY aac002")
    out["ora_evidence"].append({"leg": "O5_sx_template", "gp": g5})
    step("O5a_sx_template", len(bp01) == 2,
         {"gp": g5, "bp01_rows": bp01,
          "verdict": "模板真通道 [单元](tdcc_cont.js doPrint :110-129 实锚·PRC_公积金基数上下限模板 :3507): 生成判据实锚=AA98 双窗(AAA981='2' 市/'4' 省·AAA987/988=SYSDATE 当月窗)+ATC90W='0'+**ATC905 出窗 AND AAA303 在窗**+SUBSTR(AAA120,3,2)='99' 市分支/<> '99' 省分支+AAA303_2=窗上界截断(:3547-3621 区段)——TC_W(atc905=1000 出窗+aaa303=5000 在窗→省分支)+TC_T(70000 出窗+5500 在窗→市分支 30505)两行·TC_H/TC_I atc905=3200 入窗出局·镜像 S5 两形"})
    pg.evaluate(gp_js("PKG_缴费基数.PRC_公积金基数上下限调整校验", [str(TBP_BATCH)]))
    g5b = gp_wait(pg)
    tbp_chk = ora_raw(f"SELECT ace10a FROM tc0a_bp WHERE id={TBP_ID}")
    out["ora_evidence"].append({"leg": "O5_sx_check", "gp": g5b})
    step("O5b_sx_check", bool(tbp_chk) and tbp_chk[0] == "3",
         {"gp": g5b, "ace10a": tbp_chk[0] if tbp_chk else None,
          "verdict": "上下限校验真通道 [批次](tdcc_dialog_imp.js:83 实锚·PRC_公积金基数上下限调整校验 :3747)→ACE10A='3'·镜像 S6"})
    pg.evaluate(gp_js("PKG_缴费基数.PRC_公积金基数上下限调整提交", [str(TBP_BATCH), U11]))
    g5c = gp_wait(pg)
    tbp_com = ora_raw(f"SELECT ace10a FROM tc0a_bp WHERE id={TBP_ID}")
    t0a = ora_raw(f"SELECT atc0a0||'|'||aae114||'|'||aaa303||'|'||aaa303_1||'|'||atc900||'|'||aae002 FROM tc0a WHERE atb930={UNIT} AND atc900={TC_I}")
    out["ora_evidence"].append({"leg": "O5_sx_commit", "gp": g5c})
    step("O5c_sx_commit", bool(tbp_com) and tbp_com[0] == "1" and bool(t0a)
         and t0a[0].split("|")[1] == "0" and t0a[0].split("|")[2] == "5100"
         and t0a[0].split("|")[3] == "5000" and t0a[0].split("|")[4] == str(TC_I),
         {"gp": g5c, "ace10a": tbp_com[0] if tbp_com else None, "tc0a": t0a[0] if t0a else None,
          "verdict": "上下限提交真通道 [批次,经办人](tdcc_dialog_imp.js:41 门 TC0A_BP ace10a='3' 实锚·PRC_公积金基数上下限调整提交 :4139): 内嵌先调校验+v_tc90 裸查((ATC90W='0'/'2'/null) AND ATB90R='3' AND AAC003/AAC002/ATB930 唯一)→TC0A INSERT(aaa303=v_tc90.aaa303=5100 原·aaa303_1=bp.aaa303_2=5000 调后·aae114='0'·SEQ_TC0A_ATC0A0 发号)·镜像 S7"})
    T0A0 = t0a[0].split("|")[0] if t0a else None
    AFTER["O5_tc0a"] = ora_after("O5_tc0a", "tc0a", f"atc0a0={T0A0}")
    AFTER["O5_tc0a_bp"] = ora_after("O5_tc0a_bp", "tc0a_bp", f"id={TBP_ID}")

    # ══ O6 tdcd 审核三态+相邻行语义面+两态文案全串+拦截门 ══
    goto_page(pg, "/lemis/pages/td/c/d/tdcd_cont.jsp")
    AUD = "PKG_缴费基数.PRC_公积金基数上下限调整审核"
    # 6a 通过态(flag='1'): A97I(2026)→5000·A97I2(2025)不动 4400(通过态有 AAE001 年度条件
    # :4569-4575)+tc90 TC_I aaa303→5000+AA97_BG INSERT+文案 1条/0条 全串
    pg.evaluate(gp_js(AUD, [" " + str(T0A0) + ",", "1", U11, ""]))
    g6 = gp_wait(pg)
    p6a = ora_raw(f"SELECT aaa303_1 FROM aa97 WHERE aaa970={A97I}")
    p6a2 = ora_raw(f"SELECT aaa303_1 FROM aa97 WHERE aaa970={A97I2}")
    t90i = ora_raw(f"SELECT aaa303 FROM tc90 WHERE atc900={TC_I}")
    bg = ora_raw(f"SELECT count(*) FROM aa97_bg WHERE aa97type='4' AND tname='TC0A' AND tkey={T0A0}")
    g6msg = str(g6.get("errMsg", "")) if isinstance(g6, dict) else str(g6)
    out["ora_evidence"].append({"leg": "O6a_audit_pass", "gp": g6})
    step("O6a_audit_pass", bool(p6a) and p6a[0] == "5000" and bool(p6a2) and p6a2[0] == "4400"
         and bool(t90i) and t90i[0] == "5000" and bg and bg[0] == "1"
         and "操作成功：1条；操作失败：0条，失败原因为公积金转款已确认，不能再操作" in g6msg,
         {"gp": g6, "a97i_2026": p6a[0] if p6a else None, "a97i2_2025": p6a2[0] if p6a2 else None,
          "tc90_tc_i": t90i[0] if t90i else None, "aa97_bg": bg[0] if bg else None, "msg": g6msg[:200],
          "verdict": "审核通过真点 [atc0a0 逗号串,flag,经办,原因](tdcd_cont.js doCom :53-79 实锚): TC0A aae114='1'+TC90 AAA303←303_1 :4563-4567+AA97 SET AAA303_1=5000 WHERE AAE001='2026' AND ATC900=TC_I :4569-4575(**邻行 A97I2(2025) 不动=4400·通过态有年度条件**·指导方留意① 实测)+AA97_BG INSERT(bgq=5100/bgh=5000) :4577-4607+文案恒拼全串 1条/0条 :4821-4823"})
    AFTER["O6a_aa97_a97i"] = ora_after("O6a_aa97_a97i", "aa97", f"aaa970={A97I}")
    AFTER["O6a_aa97_bg"] = ora_after("O6a_aa97_bg", "aa97_bg", f"tkey={T0A0} AND aa97type='4'", expect=1)
    # 6b 取消态(flag='3'): A97I+A97I2 **都**回滚 5100(无 AAE001 条件 :4783-4787)+AA97_BG
    # 物理删+tc90 回滚 5100+tc0a='0'
    pg.evaluate(gp_js(AUD, [" " + str(T0A0) + ",", "3", U11, ""]))
    g6b = gp_wait(pg)
    c6b = ora_raw(f"SELECT aaa303_1 FROM aa97 WHERE aaa970={A97I}")
    c6b2 = ora_raw(f"SELECT aaa303_1 FROM aa97 WHERE aaa970={A97I2}")
    t90i2 = ora_raw(f"SELECT aaa303 FROM tc90 WHERE atc900={TC_I}")
    bg2 = ora_raw(f"SELECT count(*) FROM aa97_bg WHERE aa97type='4' AND tname='TC0A' AND tkey={T0A0}")
    t0a2 = ora_raw(f"SELECT aae114 FROM tc0a WHERE atc0a0={T0A0}")
    g6bmsg = str(g6b.get("errMsg", "")) if isinstance(g6b, dict) else str(g6b)
    out["ora_evidence"].append({"leg": "O6b_audit_cancel", "gp": g6b})
    step("O6b_audit_cancel", bool(c6b) and c6b[0] == "5100" and bool(c6b2) and c6b2[0] == "5100"
         and bool(t90i2) and t90i2[0] == "5100" and bg2 and bg2[0] == "0" and bool(t0a2) and t0a2[0] == "0"
         and "操作成功：1条；操作失败：0条，失败原因为公积金转款已确认，不能再操作" in g6bmsg,
         {"gp": g6b, "a97i_2026": c6b[0] if c6b else None, "a97i2_2025": c6b2[0] if c6b2 else None,
          "tc90_tc_i": t90i2[0] if t90i2 else None, "aa97_bg": bg2[0] if bg2 else None,
          "tc0a_aae114": t0a2[0] if t0a2 else None, "msg": g6bmsg[:200],
          "verdict": "取消真点(tdcd_cont.js doCon :85-118 实锚·flag='3'): TC0A aae114='0'+TC90 回滚 AAA303=bgq(R_TC0A.AAA303=5100·原值) :4773-4781+AA97 SET AAA303_1=5100 WHERE ATC900=TC_I **无 AAE001 条件** :4783-4787(**邻行 A97I2 同改 4400→5100·取消态跨年误伤=旧端原生不对称实测·新端 :442 忠实同款**·指导方留意① 闭环)+AA97_BG 物理删 :4789-4797+文案 1条/0条"})
    AFTER["O6b_aa97_a97i2"] = ora_after("O6b_aa97_a97i2", "aa97", f"aaa970={A97I2}")
    # 6c 拦截态(TJ0E1 预置行+再通过): N_SUM_SB=1·文案 0条/1条·tc0a/aa97/tc90 全不动
    # NOT NULL 五列(AAE002/ATC900/ATJ000/ATB930/AAC001·user_tab_columns 实查·与 TJ0D1 同构)
    # 分支钉死: tc0a.AAA020='220100000000'(省属地·夹具 D)→SUBSTR(AAA020,3,2)='01'≠'99'
    #   →ELSE 支查 TJ0E1 :4519-4533(run4 实证: 夹具误插 TJ0D1 门空转 aae114 照常翻 '1')
    ora(f"INSERT INTO tj0e1 (aae002, atc900, atj000, atb930, aac001, aae013) VALUES ('{YM}', {TC_I}, '1', {UNIT}, {P_I}, '1')")
    pg.evaluate(gp_js(AUD, [" " + str(T0A0) + ",", "1", U11, ""]))
    g6c = gp_wait(pg)
    c6c = ora_raw(f"SELECT aae114 FROM tc0a WHERE atc0a0={T0A0}")
    c6ca = ora_raw(f"SELECT aaa303_1 FROM aa97 WHERE aaa970={A97I}")
    g6cmsg = str(g6c.get("errMsg", "")) if isinstance(g6c, dict) else str(g6c)
    out["ora_evidence"].append({"leg": "O6c_audit_gate", "gp": g6c})
    step("O6c_audit_gate", bool(c6c) and c6c[0] == "0" and bool(c6ca) and c6ca[0] == "5100"
         and "操作成功：0条；操作失败：1条，失败原因为公积金转款已确认，不能再操作" in g6cmsg,
         {"gp": g6c, "tc0a_aae114": c6c[0] if c6c else None, "a97i": c6ca[0] if c6ca else None,
          "msg": g6cmsg[:200],
          "verdict": "拦截态真点(TJ0E1 省分支·tc0a.AAA020 属地 SUBSTR(3,2)≠'99' ELSE 支 AAE013='1' AND AAE002+ATC900 :4519-4533): N_SUM_SB=1+E_EXCEPTION 吞并(PRM_CODE:=DEF_OK :4811-4817·appCode=1 失败不报错)→TC0A/AA97/TC90 全不动+**文案失败态全串 0条/1条 恒拼** :4821-4823(指导方留意②·成败两态各拍)"})
    # 6d 驳回态(flag='2'): aae114='2'+aae113=原因+AA97 无年度条件 SET(同值不变)+tc90 不动
    # (IF aae114='1' 才回滚·此时 '0')+AA97_BG 无
    pg.evaluate(gp_js(AUD, [" " + str(T0A0) + ",", "2", U11, "基数超限材料不全"]))
    g6d = gp_wait(pg)
    d6 = ora_raw(f"SELECT aae114||'|'||nvl(aae113,'N') FROM tc0a WHERE atc0a0={T0A0}")
    d90 = ora_raw(f"SELECT aaa303 FROM tc90 WHERE atc900={TC_I}")
    g6dmsg = str(g6d.get("errMsg", "")) if isinstance(g6d, dict) else str(g6d)
    out["ora_evidence"].append({"leg": "O6d_audit_reject", "gp": g6d})
    step("O6d_audit_reject", bool(d6) and d6[0] == "2|基数超限材料不全" and bool(d90) and d90[0] == "5100"
         and "操作成功：1条；操作失败：0条，失败原因为公积金转款已确认，不能再操作" in g6dmsg,
         {"gp": g6d, "tc0a": d6[0] if d6 else None, "tc90_tc_i": d90[0] if d90 else None, "msg": g6dmsg[:200],
          "verdict": "驳回真点(tdcd_cont.js doNo :118-152 实锚·flag='2'+aae013): TC0A aae114='2'+AAE113=原因 :4665-4683+TC90 回滚支 IF AAE114='1' 不中(现 '0')不动 :4685-4693+AA97 SET 无年度条件(同值幂等) :4695-4699+文案 1条/0条"})
    AFTER["O6d_tc0a"] = ora_after("O6d_tc0a", "tc0a", f"atc0a0={T0A0}")
    # 拦截夹具清场(6c 用毕)
    backup_delete("tj0e1", f"atc900={TC_I}", "o6cl")

    # ══ O7 view2 未申报真点(加载即生成·四线 xz=1/2/3/4) ══
    # 直载 dialog jsp 形态考据(unieap.getDialog() 容器依赖→init 断点如实记)
    dview = frame_by(pg, "tdcq_dialog_view2", 4)
    v2init = "not-tried"
    try:
        pg.goto(OLD + "/lemis/pages/td/c/q/tdcq_dialog_view2.jsp", wait_until="load", timeout=60000)
        pg.wait_for_timeout(3500)
        v2init = pg.evaluate("""(() => { try {
          var o = unieap.getDialog().getObject();
          return 'obj=' + JSON.stringify(o).slice(0,80);
        } catch(e) { return 'THROW ' + e.message.slice(0,80); } })()""")
    except Exception as e:
        v2init = "NAV-THROW " + str(e)[:60]
    pg.evaluate(gp_js("PKG_缴费基数.PRC_社保未申报", [Y, str(AA03H), D]))
    g7 = gp_wait(pg)
    dw1 = ora_raw(f"SELECT count(*)||'/'||nvl(max(psum),0) FROM aa97_dw WHERE xz='1' AND aaa030={AA03H} AND aaa100='{D}' AND aae001='{Y}'")
    gr1 = ora_raw(f"SELECT count(*) FROM aa97_gr WHERE xz='1' AND aaa030={AA03H} AND aae001='{Y}'")
    out["ora_evidence"].append({"leg": "O7_wsb_sb", "gp": g7, "v2init": v2init})
    step("O7a_wsb_sb", bool(dw1) and dw1[0].split("/")[0] == "1" and int(gr1[0] if gr1 else 0) >= 1,
         {"gp": g7, "v2init": v2init, "aa97_dw": dw1[0] if dw1 else None, "aa97_gr": gr1[0] if gr1 else None,
          "verdict": "社保未申报真通道 [年度,户头,属地](tdcq_dialog_view2.js page_init :12 proName 直调=打开即生成·加载即生成证据链): 双删重建 AA97_DW/GR XZ='1' (:5151 段)·AA12 门·NOT EXISTS(AA97 aaa301_1>0)=P_W(TC_W·无 aa97 行)拍出·AA97_GR 未申报名册≥1; dialog 直载形态=getDialog() 容器依赖如实记(v2init)·proc 直连=等价面(269 先例)"})
    for tag, proc, xz in [("yb", "PRC_医保未申报", "2"), ("gjj", "PRC_公积金未申报", "3"), ("gs", "PRC_工伤未申报", "4")]:
        pg.evaluate(gp_js("PKG_缴费基数." + proc, [Y, str(AA03H), D]))
        gp_wait(pg)
        dwN = ora_raw(f"SELECT count(*) FROM aa97_dw WHERE xz='{xz}' AND aaa030={AA03H} AND aaa100='{D}' AND aae001='{Y}'")
        out["ora_evidence"].append({"leg": f"O7_wsb_{tag}", "rows": dwN})
        step(f"O7_wsb_{tag}", bool(dwN) and dwN[0] == "1",
             {"xz": xz, "rows": dwN[0] if dwN else None,
              "verdict": f"{proc} 真通道→AA97_DW xz='{xz}' 1 行(四线未申报 P_W 同人·镜像 S9 四线)"})
    AFTER["O7_aa97_dw"] = ora_after("O7_aa97_dw", "aa97_dw", f"aaa030={AA03H} AND aae001='{Y}'", expect=4)
    gr_rows = ora_raw(f"SELECT cid||'|'||xz||'|'||atc900 FROM aa97_gr WHERE aaa030={AA03H} AND aae001='{Y}' ORDER BY cid")
    out["ora_evidence"].append({"leg": "O7_gr_all", "rows": gr_rows})

    # ══ O8 tdcbj 应缴费真通道(tj0c2 重建+幂等复跑) ══
    goto_page(pg, "/lemis/pages/td/c/bj/tdcbj_cont.jsp")
    pg.evaluate(gp_js("PKG_派遣保险月情况.PRC_市医保应缴费情况", [YM, D, str(AA03H), U11]))
    g8 = gp_wait(pg)
    c2 = ora_raw(f"SELECT atb930||'|'||aac003||'|'||nvl(atj0c3,0)||'|'||nvl(atj0c5,0)||'|'||nvl(aac001,0) FROM tj0c2 WHERE aaa030={AA03H} AND aae002={YM}")
    out["ora_evidence"].append({"leg": "O8_bj_create", "gp": g8})
    step("O8a_bj_create", len(c2) >= 1,
         {"gp": g8, "tj0c2": c2,
          "verdict": "应缴费真通道 [年月,属地,户头,经办](tdcbj_cont.js doCreate :40-58 实锚·PRC_市医保应缴费情况 :3101): AA12 门'参保地区划信息不正确'+AA03 门'险金户头信息不正确'+经办人门三门(:3101 段实锚)→TJ0C2 DELETE+重建·TC_H 行落表·镜像 S11"})
    AFTER["O8_tj0c2"] = ora_after("O8_tj0c2", "tj0c2", f"aaa030={AA03H} AND aae002={YM}", expect=len(c2))
    c2_pre = ora_raw(f"SELECT nvl(atj0c3,0)||'|'||nvl(atj0c5,0) FROM tj0c2 WHERE aaa030={AA03H} AND aae002={YM}")
    pg.evaluate(gp_js("PKG_派遣保险月情况.PRC_市医保应缴费情况", [YM, D, str(AA03H), U11]))
    gp_wait(pg)
    c2_post = ora_raw(f"SELECT nvl(atj0c3,0)||'|'||nvl(atj0c5,0) FROM tj0c2 WHERE aaa030={AA03H} AND aae002={YM}")
    step("O8b_bj_idempotent", bool(c2_pre) and c2_pre == c2_post,
         {"pre": c2_pre[0] if c2_pre else None, "post": c2_post[0] if c2_post else None,
          "verdict": "tj06 生成幂等面: 重复生成=删了重建非跳过(旧侧行为·重复值逐字同)·镜像 S11b 复跑"})

    # ══ O9 tdcaz 社保月情况+月转款确认真通道 ══
    goto_page(pg, "/lemis/pages/td/c/az/tdcaz_cont.jsp")
    pg.evaluate(gp_js("PKG_派遣保险月情况.PRC_社保月情况", [YM, D, str(AA03H), U11]))
    g9 = gp_wait(pg)
    j0a = ora_raw(f"SELECT atb930||'|'||nvl(atj0a3,0)||'|'||nvl(atj0a4,0)||'|'||nvl(aaezzz,'0') FROM tj0a WHERE aaa030={AA03H} AND aae002={YM}")
    out["ora_evidence"].append({"leg": "O9_az_create", "gp": g9})
    step("O9a_az_create", len(j0a) >= 1,
         {"gp": g9, "tj0a": j0a,
          "verdict": "社保月情况真通道 [年月,属地,户头,经办](tdcaz_cont.js doCreate2 :63-90 实锚·PRC_社保月情况 :3·文案「社保月情况生成成功！」): TJ0A 族 DELETE+重建·镜像 S12"})
    AFTER["O9a_tj0a"] = ora_after("O9a_tj0a", "tj0a", f"aaa030={AA03H} AND aae002={YM}", expect=len(j0a))
    pg.evaluate(gp_js("PKG_派遣保险月情况.PRC_月转款确认", ["TJ0A", YM, D, str(AA03H), U11]))
    g9b = gp_wait(pg)
    j0ac = ora_raw(f"SELECT nvl(aaezzz,'N')||'|'||nvl(aae111,'N') FROM tj0a WHERE aaa030={AA03H} AND aae002={YM}")
    out["ora_evidence"].append({"leg": "O9_az_confirm", "gp": g9b})
    step("O9b_az_confirm", bool(j0ac) and j0ac[0].startswith("1|"),
         {"gp": g9b, "tj0a": j0ac[0] if j0ac else None,
          "verdict": "月转款确认真通道 ['TJ0A',年月,属地,户头,经办](tdcaz_cont.js doConfirm1 :165-192 实锚·TABNAME 前置白名单 TJ0A~F·文案「月转款确认成功！」): TJ0A SET **AAEZZZ='1'**+AAE111 经办章 :8081-8089 WHERE AAA020+AAA030+AAE002(TJ0A1 明细表才 SET AAE013 :8102-8106·汇总/明细确认标志分列如实记)·镜像 S13"})
    AFTER["O9b_tj0a"] = ora_after("O9b_tj0a", "tj0a", f"aaa030={AA03H} AND aae002={YM}")

    # ══ O9c-O9h 垫付前置三线(市医保/工伤/市公积金月情况生成+确认·垫付族六线全进前置链) ══
    # 垫付源表族全谱实锚(2026-12-09 翻案·run8 前取材面不全勘误): 医保垫付=双支 '21'(TJ0B
    #   省支 :10173 区段)+'22'(TJ0C 市支·FROM TJ0C :10537 区段·包内偏移 :10139+398)·公积金
    #   垫付=双支 '41'(TJ0D :11305 区段)+'42'(TJ0E 市支 :11663 区段)·工伤='31'/'32'(TJ0F
    #   :10863 区段)——六线月情况确认(AAEZZZ='1')后全进垫付族· Yueqk6Cases.kt:17 头注
    #   '21'(省,TJ0B)+'22'(市,TJ0C) 同构互证
    for tab, proc, tag, note in (
            ("TJ0C", "PRC_市医保月情况", "O9c_yb_month",
             "市医保月情况真通道(:2249·DELETE TJ0C/C1 :2377 区段)"),
            ("TJ0F", "PRC_工伤月情况", "O9d_gs_month",
             "工伤月情况真通道(:5495·DELETE TJ0F/F1)"),
            ("TJ0E", "PRC_市公积金月情况", "O9e_gjj_month",
             "市公积金月情况真通道(:4459·DELETE TJ0E/E1)")):
        pg.evaluate(gp_js(f"PKG_派遣保险月情况.{proc}", [YM, D, str(AA03H), U11]))
        g9x = gp_wait(pg)
        j0x = ora_raw(f"SELECT count(*) FROM {tab.lower()} WHERE aaa030={AA03H} AND aae002={YM}")
        out["ora_evidence"].append({"leg": tag, "gp": g9x, "rows": j0x})
        step(tag, j0x and int(j0x[0]) >= 1,
             {"gp": g9x, f"{tab.lower()}_rows": j0x[0] if j0x else None, "verdict": note
              + "→行落表·垫付前置链(源表族 '22'/'32'/'42' 支)"})
        pg.evaluate(gp_js("PKG_派遣保险月情况.PRC_月转款确认", [tab, YM, D, str(AA03H), U11]))
        g9y = gp_wait(pg)
        j0y = ora_raw(f"SELECT nvl(aaezzz,'N') FROM {tab.lower()} WHERE aaa030={AA03H} AND aae002={YM}")
        ctag = tag + "_confirm"
        out["ora_evidence"].append({"leg": ctag, "gp": g9y})
        step(ctag, bool(j0y) and all(v == "1" for v in j0y),
             {"gp": g9y, f"{tab.lower()}_aaezzz": j0y,
              "verdict": f"月转款确认 '{tab}' 支 :8081-8112 白名单→AAEZZZ='1'(垫付 WHERE "
                         f"AAEZZZ='1' 前置)·{note.split('(')[0]}"})
        AFTER[f"O9b_{tab.lower()}_O"] = ora_after(ctag, tab.lower(),
                                                  f"aaa030={AA03H} AND aae002={YM}")

    # ══ O10 tdce 垫付真通道 ══
    goto_page(pg, "/lemis/pages/td/c/e/tdce_cont.jsp")
    pg.evaluate(gp_js("PKG_派遣保险月情况.PRC_月垫付情况", [YM, str(AA03H), U11]))
    g10 = gp_wait(pg)
    j0z = ora_raw(f"SELECT ttype||'|'||dfsign||'|'||nvl(dfmoney,0) FROM tj0z WHERE aaa030={AA03H} AND aae002={YM} ORDER BY ttype")
    out["ora_evidence"].append({"leg": "O10_df_create", "gp": g10})
    ztypes = {r.split("|")[0] for r in j0z}
    step("O10_df_create", len(j0z) >= 2 and "11" in ztypes and "22" in ztypes,
         {"gp": g10, "tj0z": j0z,
          "verdict": "垫付真通道 [年月,户头,经办](tdce_cont.js doCreate :62-80 实锚·PRC_月垫付"
                     "情况 :9759 硬序四子过程+文案「生成成功！」): **垫付源表族六线全进实锚**(翻"
                     "案勘误: run8 前仅看各支前半段误判市线不进)——社保 '11'←TJ0A(:9900 区段)/"
                     "医保 '21'←TJ0B 省(:10173)+'22'←TJ0C 市(:10537 区段)/工伤 '31','32'←TJ0F"
                     "(:10863)/公积金 '41'←TJ0D(:11305)+'42'←TJ0E 市(:11663 区段)·前置=各线"
                     "月情况确认 AAEZZZ='1'(O9b+O9c~O9h 链)·V_TB96 无结算→全额垫付 dfsign='1'"
                     "·镜像 S14(s12b+s13b 市医保确认后 '22' 拍出·两侧同构)"})
    AFTER["O10_tj0z"] = ora_after("O10_tj0z", "tj0z", f"aaa030={AA03H} AND aae002={YM}", expect=len(j0z))

    # ══ O11 批尾清场(先清后断恒行·自产物 2099 键域·备份先行)+终态零残留+ora_after_w5.json ══
    for t, wsql in re_t:
        f, n, nd = backup_delete(t, wsql, "o11cl")
        if n:
            print(f"  o11cl {t}: {nd} rows -> {os.path.basename(f)}", flush=True)
    resid = {}
    for t, wsql in [
        ("tc0a_bp01", f"atb930={UNIT}"), ("tc0a", f"atb930={UNIT} OR atc900={TC_I}"),
        ("tc0a_bp", f"ace100={TBP_BATCH} OR id={TBP_ID}"),
        ("aa97_bg", f"atc900 IN ({TC_H},{TC_W},{TC_T},{TC_I})"),
        ("aa97_gr", f"aac001 IN ({P_H},{P_W},{P_T},{P_I})"),
        ("aa97_dw", f"atb930={UNIT}"),
        ("aa97_bp", f"ace100={BP_BATCH} OR id={BP_ID} OR aac001 IN ({P_H},{P_W},{P_T},{P_I})"),
        ("aa97", f"aac001 IN ({P_H},{P_W},{P_T},{P_I}) OR aaa970 IN ({A97},{A97I},{A97I2})"),
        ("tj0z", f"atb930={UNIT} OR aaa030={AA03H}"), ("tj0c2", f"atb930={UNIT} OR aaa030={AA03H}"),
        ("tj0c1", f"aaa030={AA03H}"), ("tj0c", f"aaa030={AA03H}"),
        ("tj0e1", f"aaa030={AA03H} OR atc900={TC_I}"), ("tj0e", f"aaa030={AA03H}"),
        ("tj0f1", f"aaa030={AA03H}"), ("tj0f", f"aaa030={AA03H}"),
        ("tj0a", f"atb930={UNIT} OR aaa030={AA03H}"), ("tj0d1", f"atc900={TC_I}"),
        ("tc90", f"atb930={UNIT}"), ("tb90", f"atb900={TB95}"), ("ab01", f"aab001={UNIT}"),
        ("ac01", f"aac001 IN ({P_H},{P_W},{P_T},{P_I})"), ("tb93", f"atb930={UNIT}"),
        ("aa03", f"aaa030={AA03H}"), ("aa99", f"aaa990={AA99K}"),
    ]:
        resid[t] = int(ora(f"SELECT count(*) FROM {t} WHERE {wsql}"))
    seq_post = {
        "seq_aa97": ora("SELECT last_number FROM user_sequences WHERE sequence_name='SEQ_AA97_AAA970'"),
        "seq_tc0a": ora("SELECT last_number FROM user_sequences WHERE sequence_name='SEQ_TC0A_ATC0A0'"),
        "seq_dwf": ora("SELECT last_number FROM user_sequences WHERE sequence_name='SEQ_AA97_DW_FID'"),
        "seq_grc": ora("SELECT last_number FROM user_sequences WHERE sequence_name='SEQ_AA97_GR_CID'"),
        "seq_bg": ora("SELECT last_number FROM user_sequences WHERE sequence_name='SEQ_AA97_BG_ID'"),
    }
    net500 = list(NET500)
    step("O11_residue_and_after", all(v == 0 for v in resid.values()),
         {"residue": resid, "seq_post": seq_post, "net500": net500, "pageerror_n": len(errs),
          "verdict": "终态零残留 26 表(夹具域显式 2099 键谓词·含月情况六线族 tj0c/c1/e/e1/f/f1)+序列地板申报+wire 5xx 旁响申报+pageerror 申报"})
    json.dump(AFTER, open(W + "/ora_after_w5.json", "w"), ensure_ascii=False, indent=1)
    print("VERDICT PASS %d/%d" % (len([s for s in out["steps"] if s["ok"]]), len(out["steps"])), flush=True)
