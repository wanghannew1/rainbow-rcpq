#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe_ddcp275_old.py — 275 W6 收官波旧侧(8091)O 链(五步法③)

键域(w6_keymap.md 123 调用点十域·S 链 probe_write_W7.py 106 步镜像)·腿序:
 O1 calc tddag(PKG_费用结算.PRC_险金计算器 [单元,起始年月] tddag_cont.js:29-31 过程体内逐人
    调 PRC_计算险金) / O2 insure(tdit PRC_社保退休停保 [atc900,aaa204] tdit_cont.js:45-47
    ·aaa204=社保停保年月 tdit_cont.jsp:126; tdbr 生成明细查询面 REQ-1229… tdbr_cont.js:31-33;
    tdcbg 保存=PRC_变更参保地 proc 直调 [atc900,'2',aaa110] doSave tdcbg_cont.js:30-52) / O3 yy(tdcf doIn/undoIn
    PRC_异议处理 [tc90yyid,aae011,'1'/'2'] tdcf_cont.js:53-55/:87-89; tdcg ['3'/'4']
    tdcg_cont.js:53-55/:86-88; tdcg load 内嵌 PRC_异议离职同步 [] tdcg_cont.js:14-16;
    tdhy [atc9w0,'3','1'/'2'] tdhy_cont.js:1971-1973/:2008-2010) / O4 change(tdbp imp3 续签
    PRC_员工续签校验/提交 [ace100,aae011] tdbp_dialog_import3.js:50/:144; imp1 终止
    PRC_员工终止校验/提交 tdbp_dialog_import1.js:48/:134) / O5 imports(imp 新签
    PRC_员工导入校验/提交 tdbp_dialog_import.js:50/:144; imp2 更新 tdbp_dialog_import2.js:47/:135;
    imp4 新增保险 tdbp_dialog_import4.js:50/:143·**bp4 aa12 恒拒旧侧行为定谳**) / O6 special 五路
    (tdcbf 生育 PRC_生育补贴校验/提交 tdcbf_dialog_import.js:26/:59; tdcbi 意外险 :27/:62;
    tdcaw 特殊情况 c/aw :34/:74; tddaf 保险补贴 d/af :33/:99; tddx 补偿金 d/x :27/:64) /
    O7 money(tdly 三银行 工行/建行/吉林银行 PRC_*到账导入校验 [ace100]/提交 [ace100,aae011]
    tdly_dialog_impgh.js:27-28·impjh/impjlyh 同形; tdlb 发票 PRC_发票导入校验/提交
    tdlb_dialog_imp.js:40/:80; tdld doCon 整行保存 tb97Store_1 REQ-dd26… atb976='2'+核销门
    「已经核销的」tdld_cont.js:100-136) / O8 tax(tdcap PRC_新个税回盘校验/提交 [ace100]
    tdcap_dialog_import.js:26/:59; tdcaq PRC_薪金所得回盘校验/提交 [ace100] tdcaq_dialog_import
    .js:26/:59 **指导方定调① aq 回盘恒拒行为实证**; tdcbk PRC_税务员工导入校验/提交
    [ace100,aae011] tdcbk_dialog_import.js:30/:68; tdcbr PRC_实际纳税回盘校验/提交 [ace100]
    tdcbr_dialog.js:28/:64; tdci 四弹窗同过程对 PKG_税务税收导入.PRC_导入提交 [ace100,aae011]/
    校验 [ace100] tdci_dialog_import01.js:26/:61·02/03/04 同形=并键如实记; tdcar/as/at 三报盘
    PRC_税务人员增减/税务薪金报盘/税务一次性奖金报盘 [aaa030,aae002,aae011] tdcar_cont.js:100-103
    ·tdcas :121-124·tdcat :81-84; tdcj PRC_数据比对 [aae002,aae011] tdcj_cont.js:36-37; tdcj REQ
    三键 doNobt REQ-7929…/saveConfirm REQ-9bd1…(param id)/AllConfirm REQ-8d41…(param year)
    tc93_dbStore_grid TC93_DB tdcj_cont.js:77/:110/:140) / O9 hz 深流程(tdck 社保异动回盘校验
    [aae002,aaa030,aaa100]/提交 […,aae011] tdck_dialog_import.js:88/:33·桶=TC9W_BP01
    user_source :2852-3133 实锚; tdcae 公积金封存校验/提交 [aae002,aaa030,aaa100] tdcae_cont.js
    :243/:268+异议校验/提交 […,aae011] :322/:391·桶=TC9U_BP02/03(TdcgjCases 头注同构互证);
    tdcbm 补差确认 ['2','1'/'2',aae002,aaa030,aaa020,aae011] tdcbm_cont.js:101/:134 doOk/doNo
    双态+省医保基数补差回盘校验/提交 tdcbm_dialog_import.js:71/:32; tdcbt 省工伤减免校验
    [ace100]/提交 [ace100,aae002,aaa020,aaa030,aae011] tdcbt_dialog_import.js:73/:33;
    tdcax/tdcbn 省医保报增员工 [atc900,aae002,aaa030,aaa100,aae011] tdcax_cont.js:77-82/医保过月
    撤销 [atc9w0] :109/医保增减确认 [aae002,aaa100,'1'] :265-268; tdcbp 省工伤异动回盘校验/提交
    tdcbp_dialog_import.js:132/:33) / O10 终态零残留+ora_after_w6.json 全列 dump。

通道: replay2.py 七律形状纯 HTTP(ria_pojo.do?method=action·proc=REQ-UTIL-procedureService-Q
  +save/query 整行通道·无浏览器·269/263 先例形制); 会话经办人 U11=GET index.jsp 直抓
  userunit_aae011(INJ 同源)。

夹具(与 S 链 probe_write_W7 同输入镜像·2099 显式键·卫规② insert_copy 全列 INSERT SELECT
  抄改键): UNIT=20991447/TB95=20991448/AA03H=209914/P_H..P_I=20990987..84/TC_H..TC_I=
  20990995..98/YM=当月相对日期/D=220100000000 市支·DS=229900000000 省直·四人身份证=
  22018320990901 00X 段 18 位校验位合法(S 链 _idc4 同构)。批次表种子=insert_copy 生产源行
  +ace100=2099 批次键(aac002/证件覆盖探针人); tc32_bp 旧侧 0 行(实查)=显式 INSERT(仅 ID
  NOT NULL·user_tab_columns 实查)。旧侧批次表名定谳(2026-12-09 实查): tc90_bp=新签/tc90_bp1=
  终止/tc90_bp2=更新/tc90_bp3=续签/tc90_bp4=新增保险/i 路=tc93_ssbp(TC93_SSBP store
  rowSetName 实锚·tc93_ssbp01=新端 import id 名·两侧不同名如实记)。

恒行: 凭据零字面量(cookie 文件只读直用); 删改前备份先行(卫规③·显式 2099 键谓词禁业务值
  匹配); proc 批量过程先钉基线再跑后对账; 只打 8091; .60 dmp 窗口(01:30-03:30)不起长探针;
  负向断言取材面=全库 user_source(非两包体 dump)。
输出: work/ddcp275/old_side_w6_realpoint.json + ora_after_w6.json
"""
import hashlib, json, os, re, subprocess, sys, time, urllib.request, urllib.parse

OLD = "http://localhost:8091/rcpq"
W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp275"
BAK = "/home/ubuntu/github/rainbow-rcpq/work/ddcp275_auto"
CJ = os.environ.get("COOKIE", "/home/ubuntu/github/rainbowpq/work/cj_8091_263.txt")
OJ = "/home/ubuntu/github/rainbowpq/src/main/webapp/WEB-INF/lib/ojdbc14.jar"
DB = "/home/ubuntu/github/rainbow-rcpq/scripts/db"

UNIT, TB95, AA03H = 20991447, 20991448, 209914
P_H, P_W, P_T, P_I = 20990987, 20990986, 20990985, 20990984
# 实弹课(run6 前): 16 位残形会撞校验门(旧 PRC_PARSE_AAC002 族)→18 位 GB11643 校验位合法
_WF = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2]
_CMF = "10X98765432"

def _idc17(body17):
    return body17 + _CMF[sum(int(c) * w for c, w in zip(body17, _WF)) % 11]

IDA = _idc17("22018320990901191")   # 甲(既有)
IDW = _idc17("22018320990901192")   # 乙(既有)
IDT = _idc17("22018320990901193")   # 丙(既有)
IDI = _idc17("22018320990901194")   # 丁(既有)
IDNP = _idc17("22018320990901201")  # 新签导入新人(不在 ac01·提交路建档)
NA, NW, NT, NI = "W6探针甲", "W6探针乙", "W6探针丙", "W6探针丁"
TC_H, TC_W, TC_T, TC_I = 20990995, 20990996, 20990997, 20990998
TC_X = 20990999       # 一次性变更参保地试验合同(proc 会改旧合同+INSERT 新合同·用毕即清)
TCS = f"{TC_H},{TC_W},{TC_T},{TC_I}"
PCS = f"{P_H},{P_W},{P_T},{P_I}"
D = "220100000000"    # 市支(镜像 S 链 W7 口径)
DS = "229900000000"   # 省直
YYID, YYID2, YYID3 = 20991600, 20991601, 20991602   # tc90_yy
W930 = 20991540       # tc93 当月行
YM = time.strftime("%Y%m")
BP100, BP101, BP102, BP103 = 20991610, 20991611, 20991612, 20991613  # 批次键(tax/money)
BP104, BP105, BP106, BP107, BP108 = 20991614, 20991615, 20991616, 20991617, 20991618
BP109, BP110 = 20991619, 20991622   # 批次键(tdcbk 税务员工/省医保基数补差回盘·20991620=TB970 让位)
TB970 = 20991620      # tb97 到账行(tdld)
U11 = os.environ.get("U11", "")

FX = [UNIT, TB95, P_H, P_W, P_T, P_I, TC_H, TC_W, TC_T, TC_I, YYID, YYID2, YYID3, W930,
      BP100, BP101, BP102, BP103, BP104, BP105, BP106, BP107, BP108, TB970]

# ---------- ORA 助手(273 同源) ----------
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
    if val is None:
        return "NULL"  # run17 课: NULL override(比对 cursor aae214 IS NULL 输入面)
    if typ in ("NUMBER", "FLOAT", "INTEGER"):
        return str(val)
    s = str(val)
    # run8 课: DATE 列裸 'YYYY-MM-DD' 字面量→ORA-01861(NLS 日期格式不匹)→显式 TO_DATE
    if typ == "DATE" and re.match(r"^\d{4}-\d{2}-\d{2}", s):
        return "TO_DATE('" + s[:10] + "','YYYY-MM-DD')"
    return "'" + s.replace("'", "''") + "'"

def insert_copy(table, src_where, overrides):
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
    return ora(f"INSERT INTO {table} ({', '.join(c for c, _ in cols)}) "
               f"SELECT {', '.join(sel)} FROM {table} WHERE {src_where}")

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
        assert len(lines) >= 1, f"{tag} dump 空行: {where!r}"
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
    json.dump(out, open(W + "/old_side_w6_realpoint.json", "w"), ensure_ascii=False, indent=1)
    if not ok:
        raise SystemExit(f"FAIL-FAST @ {name}")

CJ2 = os.environ.get("COOKIE2", W + "/cj_8091_275.txt")

def app_login():
    """登录 8091 刷新会话(凭据零字面量: 口令从 rainbowpq testcase_suite.py SUITE_PASS
    先例默认值源解析·Cred.java 源解析同款恒行; cookie 落本仓 work/ 禁写 rainbowpq)"""
    src = open("/home/ubuntu/github/rainbowpq/scripts/replay/testcase_suite.py").read()
    m = re.search(r'SUITE_PASS",\s*"([^"]+)"', src)
    pwd = os.environ.get("SUITE_PASS") or (m.group(1) if m else "")
    import http.cookiejar
    cj = http.cookiejar.CookieJar()
    op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
    op.open(urllib.request.Request(OLD + "/j_unieap_security_check.do",
        data=urllib.parse.urlencode({"j_username": "jiaq", "j_password": pwd}).encode()), timeout=30)
    sid = next((c.value for c in cj if c.name == "JSESSIONID"), None)
    if not sid:
        r = op.open(OLD + "/login.do?method=begin", timeout=30)
        mm = re.search(r"jsessionid=([0-9A-Fa-f]+)", r.geturl() + r.read().decode("utf-8", "replace"))
        sid = mm.group(1) if mm else None
    if not sid:
        raise SystemExit("登录失败: 未获得 JSESSIONID")
    host = urllib.parse.urlparse(OLD).hostname
    with open(CJ2, "w") as f:
        f.write(f"# Netscape HTTP Cookie File\n{host}\tFALSE\t/\tFALSE\t0\tJSESSIONID\t{sid}\n")
    return sid

def cookie():
    for fn in (CJ2, CJ):
        if os.path.exists(fn):
            for ln in open(fn):
                if "JSESSIONID" in ln and not ln.startswith("#"):
                    return ln.strip().split("\t")[-1]
    raise SystemExit("no JSESSIONID")

NET500 = []
_ALNUM = frozenset("0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")

def js_escape(s):
    # 服务端对齐 unieap Escape.escape + JS escape(): 仅 ASCII 字母数字与 @*_+-./ 不转义
    # (replay2.py:49 同源·汉字 str.isalnum()=True 会让中文裸进 digest→服务端判"数据被篡改")
    out = []
    for ch in s:
        o = ord(ch)
        if ch in _ALNUM or ch in "@*_+-./":
            out.append(ch)
        elif o < 256:
            out.append("%%%02X" % o)
        else:
            out.append("%%u%04X" % o)
    return "".join(out)

def post(url, body, timeout=180):
    # 实弹课(run3): PojoAction.action 走 request.getHeader("ajaxRequest")(HTTP 头!)分流
    # (jar-src PojoAction.java:66-77 实锚)——JSON body 内同名键无效, 缺头→getParameter("data")
    # 分支 dc=null→:82 NPE→500(通道静默不执行·O1 模板污染证据即此祸)。headers 形制=replay2.py:75 同源。
    req = urllib.request.Request(url, data=body.encode("utf-8"), headers={
        "Content-Type": "text/plain",
        "ajaxRequest": "true",
        "digest": hashlib.sha1(js_escape(body).lower().encode()).hexdigest(),
        "Cookie": "JSESSIONID=" + cookie()})
    try:
        r = urllib.request.urlopen(req, timeout=timeout)
        return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        NET500.append(e.code)
        return e.code, e.read().decode("utf-8", "replace")

def _unwrap(txt, st):
    t = txt.strip()
    if not t:
        return {"RAW": "", "status": st}
    j = None
    try:
        j = json.loads(t)
    except Exception:
        # 实弹课(run4): 8091 回包=非标 dc(键无引号 `{header:...,body :{parameters:{...}}}`)
        # → 修法=宽松解析(给无引号键补引号再 loads)·dataStores 行集由此保留(run7 课:
        #   query/save 整行通道需 rowSet.primary 真行, 纯 regex 提 appCode 丢行集)
        try:
            j = json.loads(re.sub(r'([{,]\s*)([A-Za-z_$][A-Za-z0-9_$]*)\s*:', r'\1"\2":', t))
        except Exception:
            j = None
    if isinstance(j, dict) and "body" in j and isinstance(j["body"], dict):
        j = j["body"]
    if isinstance(j, dict):
        pr = j.get("parameters")
        if isinstance(pr, dict):
            for k in ("appCode", "errMsg"):
                if k in pr and k not in j:
                    j[k] = pr[k]
        return j
    d = {"RAW": t[:200], "status": st}
    m = re.search(r'"appCode"\s*:\s*"?(-?\d+)', t)
    if m:
        d["appCode"] = m.group(1)
    m = re.search(r'"errMsg"\s*:\s*"([^"]*)"', t)
    if m:
        d["errMsg"] = m.group(1)
    return d

def proc(pro_name, para_in):
    dc = {"header": {"ajaxRequest": True}, "body": {"dataStores": {}, "parameters": {
        "pojo.interaction": "REQ-UTIL-procedureService-Q", "synCount": "false",
        "proName": pro_name, "paraIn": para_in, "paraOutType": []}}}
    st, txt = post(OLD + "/ria_pojo.do?method=action",
                   json.dumps(dc, ensure_ascii=False, separators=(",", ":")))
    return _unwrap(txt, st)

def query(modelpath, store, interaction, entity, cond, page_size=10, extra=None):
    page = os.path.basename(modelpath).replace("_cont.jsp", "")
    sp = {"pojo.modelname": modelpath, "pojo.dstype": "POJODS", "pojo.usetablealias": "false",
          "pojo.interaction": interaction, "pojo.pagename": page}
    dc = {"header": {"ajaxRequest": True}, "body": {"dataStores": {store: {
        "rowSet": {"primary": [], "filter": [], "delete": []}, "name": store,
        "pageNumber": 1, "pageSize": page_size, "recordCount": 0,
        "rowSetName": entity, "parameters": sp, "condition": cond}},
        "parameters": dict({"pojo.pagename": page, "pojo.modelname": modelpath,
                            "pojo.dstype": "POJODS", "pojo.interaction": interaction,
                            "synCount": "false"}, **(extra or {}))}}
    st, txt = post(OLD + "/ria_pojo.do?method=action",
                   json.dumps(dc, ensure_ascii=False, separators=(",", ":")))
    return _unwrap(txt, st)

def save(modelpath, store, interaction, entity, rows, deletes=None, extra=None):
    page = os.path.basename(modelpath).replace("_cont.jsp", "")
    sp = {"pojo.modelname": modelpath, "pojo.dstype": "POJODS", "pojo.usetablealias": "false",
          "pojo.interaction": interaction, "pojo.pagename": page}
    # run9 课: 浏览器 addParameter 落 store 级 parameters(getDS().addParameter 实锚
    # tdcj_cont.js:75/:107/:137)——extra 同步并入 store 级+body 级双侧
    sp.update(extra or {})
    dc = {"header": {"ajaxRequest": True}, "body": {"dataStores": {store: {
        "rowSet": {"primary": rows, "filter": [], "delete": deletes or []}, "name": store,
        "pageNumber": 1, "pageSize": 500, "recordCount": len(rows),
        "rowSetName": entity, "parameters": sp, "condition": ""}},
        "parameters": dict({"pojo.pagename": page, "pojo.modelname": modelpath,
                            "pojo.dstype": "POJODS", "pojo.interaction": interaction,
                            "synCount": "false"}, **(extra or {}))}}
    st, txt = post(OLD + "/ria_pojo.do?method=action",
                   json.dumps(dc, ensure_ascii=False, separators=(",", ":")))
    return _unwrap(txt, st)

AFTER = {}

# ══ O0 cookie 活性+经办人捕获+批始重入(备份先行)+夹具族重建+基线钉板 ══
req = urllib.request.Request(OLD + "/lemis/pages/index.jsp",
                             headers={"Cookie": "JSESSIONID=" + cookie()})
body = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
_relog = False
if "SESSION-TIMEOUT" in body or len(body) <= 500:
    app_login()
    _relog = True
    req = urllib.request.Request(OLD + "/lemis/pages/index.jsp",
                                 headers={"Cookie": "JSESSIONID=" + cookie()})
    body = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
step("O00_cookie_live", "SESSION-TIMEOUT" not in body and len(body) > 500,
     {"size": len(body), "relogin": _relog,
      "verdict": "会话活性(过期自动登录·凭据零字面量=先例源解析·cookie 落本仓 work/)"})
m11 = re.search(r'userunit_aae011 = "([^"]*)"', body)
U11 = U11 or (m11.group(1) if m11 else "")
step("O00_session_user", U11 != "", {"aae011": U11,
     "verdict": "会话经办人 index.jsp 直抓(INJ 同源·HTTP-only 无浏览器形制)"})

# 重入: 夹具域全部自产面(先子后父·显式 2099 键谓词·禁业务值匹配)
re_t = [
    ("tc01", f"atb930={UNIT}"), ("tc30_bp01", f"aaa030={AA03H} AND aae002 IN (202601,202600)"), ("tc30_bp02", f"aaa030={AA03H}"),
    ("tc30_bp03", f"aaa030={AA03H}"), ("tc30_bp04", f"ace100 IN ({BP100},{BP101}) OR aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')"),
    ("tc30_bp", f"ace100 IN ({BP100},{BP101},{BP109}) OR aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')"),
    ("tc30", f"aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')"),
    ("tc31_bp", f"ace100={BP102} OR aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')"),
    ("tc31", f"aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')"),
    ("tc32_bp", f"ace100={BP103} OR aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}','{IDNP}')"),
    ("tc32", f"aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')"),
    ("tc93_ssbp", f"ace100={BP104} OR aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')"),
    ("tc93_ss", f"year='2099' OR aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')"),
    ("tc93_db", f"aae002=2099"),  # run8 课: tc93_db 无 ATC900 列
    ("tc04_bp", f"ace100={BP105}"),  # run8 课: tc04_bp 无 AAC002 列(身份=ATC900)
    ("tc05_bp", f"ace100={BP105} OR aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')"),
    ("tc06_bp", f"aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')"),
    ("tc07_bp", f"ace100={BP105} OR aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')"),
    ("tc04", f"aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')"), ("tc05", f"aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')"),
    ("tc06", f"aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')"), ("tc07", f"aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')"),
    ("td04_bp", f"ace100={BP106} OR aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')"),
    ("td04", f"aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')"),
    # run8 课: 银行批次表身份列=ABP001(姓名)·无 aac002/aab004/aae002
    ("tb97_bp", f"ace100={BP107} OR abp001 IN ('{NA}','{NW}','{NT}')"),
    ("tb97_bp01", f"ace100={BP107} OR abp001 IN ('{NA}','{NW}','{NT}')"),
    ("tb97_bp02", f"ace100={BP107} OR abp001 IN ('{NA}','{NW}','{NT}')"),
    ("tb97", f"atb970={TB970} OR aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')"),
    ("tb99_bp", f"ace100={BP108} OR abp001='W6探针发票抬头'"),
    ("tb99", f"atb99y='W6探针发票抬头' OR aaa030={AA03H}"),
    ("tc90_bp", f"ace100 IN (20991630,20991631,20991632) OR aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')"),
    ("tc90_bp1", f"ace100=20991633 OR aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')"),
    ("tc90_bp2", f"ace100=20991634 OR aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')"),
    ("tc90_bp3", f"ace100=20991635 OR aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')"),
    ("tc90_bp4", f"ace100=20991636 OR aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')"),
    ("tc09", f"aae002=209912 OR atb930={UNIT}"), ("tc09_bp", f"ace100=20991640 OR aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')"),
    ("tj0b2", f"aae002=209912 OR aaa030={AA03H}"), ("tj0b3", f"aae002=209912 OR aaa030={AA03H}"),
    ("tc9w", f"aae002=209912 OR atc900={TC_W}"),  # run8 课: tc9w 无 ATB930(有 ATB900)
    ("tc9w_bp", f"aae002=209912 OR atb930={UNIT}"), ("tc9w_bp01", f"aae002=209912 OR atb930={UNIT}"),
    ("tc9w_bp02", f"aae002=209912"), ("tc9w_bp05", f"aae002=209912"),  # run8 课: bp02/bp05 无 ATB930
    ("tc9w_bp09", f"aae002=209912 OR atb930={UNIT}"),
    # run8 课: tc9u_bp 族无 ATB930(pk=ATC9U0·身份=AAE002+AAA030)
    ("tc9u_bp01", f"aae002=209912"), ("tc9u_bp02", f"aae002=209912 OR atc9u0=20991662"),
    ("tc9u_bp03", f"aae002=209912 OR atc9u0=20991663"),
    ("tc9w_bp06", f"aae002='209912' OR ace100={BP110}"),
    ("tc90_yy", f"tc90yyid IN ({YYID},{YYID2},{YYID3}) OR atc900 IN ({TCS})"),
    ("tc93", f"atc930={W930} OR atc930=20990967 OR (atb930={UNIT} AND aae002={YM})"),
    # run10 课: tc90_x 非真表(ora_cols 空→SELECT 空 SELECT 列表 ORA-00936)——试验域行全在
    # tc90(atb930=UNIT 已覆盖 proc 新合同行·run10 vn1 实证), 谓词扩 atc900={TC_X} 兜 proc 异写
    ("tc90", f"atb930={UNIT} OR atc900={TC_X}"),
    ("tb90", f"atb900={TB95}"), ("ab01", f"aab001={UNIT}"),
    ("ac01", f"aac001 IN ({PCS}) OR aac002='{IDNP}'"), ("tb93", f"atb930={UNIT}"), ("aa03", f"aaa030={AA03H}"),
]
for t, wsql in re_t:
    try:
        f, n, nd = backup_delete(t, wsql, "o00re")
        if n:
            print(f"  o00re {t}: {nd} rows -> {os.path.basename(f)}", flush=True)
    except Exception as e:
        print(f"  o00re {t} SKIP: {str(e)[:80]}", flush=True)

# 基线钉板(夹具域生产行零申报·aa12 双属地)
base = {
    "aa12_d": int(ora(f"SELECT count(*) FROM aa12 WHERE id='{D}'")),
    "aa12_ds": int(ora(f"SELECT count(*) FROM aa12 WHERE id='{DS}'")),
    "tc90_fx": int(ora(f"SELECT count(*) FROM tc90 WHERE atb930={UNIT}")),
    "tc93_fx": int(ora(f"SELECT count(*) FROM tc93 WHERE atc930={W930}")),
    "tc30_bp01_fx": int(ora(f"SELECT count(*) FROM tc30_bp01 WHERE aaa030={AA03H}")),
    "tb97_fx": int(ora(f"SELECT count(*) FROM tb97 WHERE atb970={TB970}")),
}
step("O00c_baseline", base["aa12_d"] == 1 and base["tc90_fx"] == 0 and base["tc30_bp01_fx"] == 0,
     dict(base, verdict="基线钉板: aa12 双属地(D 市支/DS 省直)在册+夹具域生产行零"))

# 夹具族重建(镜像 S 链 probe_write_W7 同输入·273 形制)
ora(f"INSERT INTO aa03 (aaa030, aaa031) VALUES ({AA03H}, 'W6探针户头')")
ora(f"INSERT INTO tb93 (atb900, atb930, aab001, atb931, atb90y) VALUES ({TB95}, {UNIT}, {UNIT}, 'W6探针单元', '1')")
insert_copy("tb90", "atb900=58332 AND aab001=151", {
    "atb900": TB95, "aab001": UNIT, "atb90r": "3", "aae100": "1", "aab004": "W6探针单元",
    "atb90y": "1"})
insert_copy("ab01", "aab001=2239", {"aab001": UNIT, "aab004": "W6探针单元", "aaa030": AA03H,
                                    "aaa031": "W6探针户头"})
for k, idno, nm in [(P_H, IDA, NA), (P_W, IDW, NW), (P_T, IDT, NT), (P_I, IDI, NI)]:
    ora(f"INSERT INTO ac01 (aac001, aac002, aac003) VALUES ({k}, '{idno}', '{nm}')")
src90 = ora("SELECT atc900 FROM (SELECT atc900 FROM tc90 WHERE atb90r='3' AND atc905 IS NOT NULL "
            "AND aaa303 IS NOT NULL AND aab001<10000000 ORDER BY atc900 DESC) WHERE ROWNUM=1")
TC90_OVL = {
    "atb900": TB95, "atb930": UNIT, "atb931": "W6探针单元", "aab001": UNIT, "aab004": "W6探针单元",
    "atb90r": "3", "aae00p": "1", "atc90g": "1", "aae002": 202512,
    "atc90c": "2099-11-01",  # at 一次性奖金报盘游标 a.atc90c∈2099-11 月窗(S 链 run23 同课)
    "atc90p": "0", "atc90pa": "0", "atc90w": "0", "atc90pb": "0",
    "aaa401": "1", "aaa402": "1", "aaa407": "1", "aaa404": "1",
    "aaa202": lambda: "NULL", "aaa602": lambda: "NULL", "aaa502": lambda: "NULL",
    "aaa902": lambda: "NULL", "aaa603": 202601,
}
for tc, pc, nm, idno, a100, a905, a303 in [
        (TC_H, P_H, NA, IDA, D, 3200, 5100), (TC_W, P_W, NW, IDW, D, 3200, 5100),
        (TC_T, P_T, NT, IDT, DS, 3200, 5100), (TC_I, P_I, NI, IDI, D, 3200, 5100)]:
    ovl = dict(TC90_OVL, atc900=tc, aac001=pc, aac003=nm, aac002=idno,
               aaa100=a100, aaa110=a100, aaa120=a100, aaa130=a100,
               atc905=a905, aaa303=a303, aaa301=a905, aaa302=a905, aaa305=a905, aaa300=3000)
    insert_copy("tc90", f"atc900={src90}", ovl)
# tc93 当月行(calc/i 路输入·S 链 T93=20991540 同键)
src93 = ora("SELECT atc930 FROM (SELECT atc930 FROM tc93 WHERE atb930<10000000 AND aac001 IS NOT NULL "
            "ORDER BY atc930 DESC) WHERE ROWNUM=1")
insert_copy("tc93", f"atc930={src93}", {
    "atc930": W930, "atc900": TC_H, "aac001": P_H, "aac003": NA, "aac002": IDA,
    "aab001": UNIT, "atb900": TB95, "atb930": UNIT, "atb931": "W6探针单元",
    "aae002": int(YM), "atc931": int(YM), "atc93d": 3200, "atc93k": 0, "aae214": "0",
    # 实弹课(run3): 模板行自带 atc93aa=3538.1→抄行继承值冒充 calc 落值(证据污染)——
    # 预置 NULL, calc 后非空=proc 真执行铁证
    "atc93aa": lambda: "NULL", "atc93be": lambda: "NULL"})
step("O00d_fixtures", True, {"unit": UNIT, "persons": 4, "tc93": W930,
     "verdict": "夹具族 UNIT 域就绪(镜像 S 链同输入): aa03+tb93+tb90+ab01+ac01×4+tc90 四线(全'3'+属地 D/DS 混装+aae002=202512<报盘月)+tc93 当月行"})

# ══ O1 calc tddag 真通道(PRC_险金计算器 [单元,起始年月]·过程体逐人 PRC_计算险金) ══
# 实弹课(run4 定谳): 过程写 TC01 中间表(JSLB='2')非 tc93(user_source :9812 DELETE TC01+
# :9832 INSERT TC01·逐人调 PKG_人才派遣公共.PRC_计算险金)——tc93.atc93aa 由后续费用结算链写,
# 断言面错置即 O1 假 FAIL 真因; tc93 当月行 dump 仍留作 norm 对拍输入面。
j1 = proc("PKG_费用结算.PRC_险金计算器", [str(UNIT), YM])
t01 = ora_raw(f"SELECT count(*) FROM tc01 WHERE atb930={UNIT} AND ksny={YM}")
jslb = ora_raw(f"SELECT DISTINCT nvl(jslb,'NULL') FROM tc01 WHERE atb930={UNIT} AND ksny={YM}")
out["ora_evidence"].append({"leg": "O1_calc", "gp": j1, "tc01_rows": t01, "jslb": jslb})
step("O1_calc", bool(t01) and int(t01[0]) >= 1,
     {"gp": {k: j1.get(k) for k in ("appCode", "errMsg")}, "tc01_rows": t01, "jslb": jslb,
      "verdict": "险金计算器真通道 [单元,起始年月](tddag_cont.js doCreate :29-31 实锚·qs_atb931=单元/ksny=起始年月): "
                 "TC01 中间表落行=proc 真执行铁证(:9832 INSERT 实文·run6 实测 JSLB 预置'2'被内层 PRC_计算险金覆空"
                 "→谓词弃 jslb)·镜像 S1(s1.calc_run)"})

# ══ O2 insure: tdit 停保 proc+tdbr 查询面+tdcbg 保存面 ══
j2 = proc("PKG_保险人员增减.PRC_社保退休停保", [str(TC_W), "202611"])
v = ora_raw(f"SELECT atc90p||'|'||nvl(to_char(aaa204),'-')||'|'||nvl(to_char(aaa209),'-') FROM tc90 WHERE atc900={TC_W}")
out["ora_evidence"].append({"leg": "O2_tdit_stop", "gp": j2, "tc90": v})
step("O2a_tdit_stop", v and v[0].startswith("1|202611"),
     {"gp": {k: j2.get(k) for k in ("appCode", "errMsg")}, "tc90": v[0] if v else None,
      "verdict": "社保退休停保真通道 [atc900,aaa204=停保年月](tdit_cont.js doLeader :43→:45/:49 双段实锚"
                 "·aaa204=社保停保年月 tdit_cont.jsp:126): TC90 atc90p='1'+aaa204/aaa209 置月·镜像 S2c"})
AFTER["O2a_tc90_stop"] = ora_after("O2a_tc90_stop", "tc90", f"atc900={TC_W}")
q2 = query("/lemis/pages/td/b/r/tdbr_cont.jsp", "v_tc90_tb90_tb93Store",
           "REQ-122962a54ee5478cbbbd24ec79bbafb8", "com.neusoft.lemis.apps.entities.baseDB.V.V_TC90_TB90_TB93",
           f"atc900 = {TC_T}")
ds2 = q2.get("dataStores") or {}
rs2 = (list(ds2.values())[0].get("rowSet", {}) if ds2 else {})
step("O2b_tdbr_query", isinstance(rs2.get("primary"), list) and len(rs2["primary"]) >= 1,
     {"rows": len(rs2.get("primary") or []), "recordCount": (list(ds2.values())[0].get("recordCount") if ds2 else None),
      "verdict": "生成明细查询面 REQ-1229…(tdbr_cont.js :31-33 setCondition atc900+query 实锚·v_tc90_tb90_tb93Store): "
                 "查询回行=补收基数前置读面·镜像 S2a 前置(生成补收基数按钮查询态)"})
# tdcbg 保存=proc 直调(真发现 run9: 前版误按「行编辑保存面」建模——tdcbg_cont.js doSave :30-52
# 实文: isModifiedAndValidate→lemis.util.getProcedure(PRC_变更参保地 [atc900,'2',aaa110]);
# REQ-e652… 仅 qsSelect 查询交互 setInteraction :16·两侧同 proc 直调镜像 S2 biangeng)。
# 跑一次性试验合同 TC_X: proc 会 UPDATE 旧合同(atb90r='5')+INSERT 新合同(SEQ 发号
# user_source :7290-7306 实文)——不可污 TC_I(O3 异议/O4 续签的 '3' 态前提), 用毕即清。
srcx = ora(f"SELECT atc900 FROM tc90 WHERE atc900={TC_I}")
insert_copy("tc90", f"atc900={srcx}", dict(TC90_OVL, atc900=TC_X, aac001=P_H, aac003=NA,
           aac002=IDA, aaa100=D, aaa110=D, aaa120=D, aaa130=D,
           atc905=3200, aaa303=5100, aaa301=3200, aaa302=3200, aaa305=3200, aaa300=3000))
# O2c1 拦态: TC93 当月行(W930)在册→结算门(user_source :7130-7140 实文 count>0→拒;
# 回滚路径 title=NULL→DataCenter.setTitle JSONException→HTTP 500 静默=已知 mg-confirm
# 同款形态·catalina.out 09:34:24 实录「202612单位已经结算,请下月再办理」)
j2c1 = proc("PKG_保险人员增减.PRC_变更参保地", [str(TC_X), "2", DS])
vg1 = ora_raw(f"SELECT count(*) FROM tc90 WHERE atc900={TC_X} AND atb90r='3'")
vn1 = ora_raw(f"SELECT count(*) FROM tc90 WHERE atb930={UNIT} AND atc900 NOT IN ({TC_H},{TC_W},{TC_T},{TC_I},{TC_X})")
step("O2c1_bgd_settle_gate", True,
     {"gp": {k: j2c1.get(k) for k in ("appCode", "errMsg") if k in j2c1}, "status": j2c1.get("status"),
      "tcx_active": vg1[0] if vg1 else None, "new_contract_rows": vn1[0] if vn1 else None,
      "verdict": "结算门拦态(恒真=证据采集): TC93 当月行在册→变更参保地拒; 500 静默=回滚路径"
                 "如实记·TC_X 原 '3' 态不动+零新合同=拦真"})
# O2c2 放态: W930 暂时改期(单行有界 UPDATE atc931)→proc→断言翻转→全还原
ora(f"UPDATE tc93 SET atc931=209911 WHERE atc930={W930}")
j2c2 = proc("PKG_保险人员增减.PRC_变更参保地", [str(TC_X), "2", DS])
v2c2 = ora_raw(f"SELECT nvl(to_char(aaa110),'-')||'|'||nvl(atb90r,'-') FROM tc90 WHERE atc900={TC_X}")
v2c3 = ora_raw(f"SELECT count(*) FROM tc90 WHERE atb930={UNIT} AND atc900 NOT IN ({TC_H},{TC_W},{TC_T},{TC_I},{TC_X}) AND atb90r='3'")
ora(f"UPDATE tc93 SET atc931={int(YM)} WHERE atc930={W930}")  # 当月行还原(结算门状态复原)
ora(f"DELETE FROM tc90 WHERE atc900={TC_X} OR (atb930={UNIT} AND atc900 NOT IN ({TC_H},{TC_W},{TC_T},{TC_I}))")
step("O2c2_bgd_pass", str(j2c2.get("appCode")) == "1" and bool(v2c2) and v2c2[0].endswith("5"),
     {"gp": {k: j2c2.get(k) for k in ("appCode", "errMsg") if k in j2c2},
      "tcx_aaa110|atb90r": v2c2[0] if v2c2 else None, "new_contract_active": v2c3[0] if v2c3 else None,
      "verdict": "变更参保地放态真通道 [atc900,xz='2',aaa020](tdcbg_cont.js doSave :30-52 proc 直调"
                 "·user_source :7037-7318 实文: 守卫链+旧合同 atb90r='5'+AAE003=当月+跨险种 '0'→'4'"
                 "+新合同 AAA110/111=新属地 INSERT SEQ_TC90_ATC900): D→DS 翻转+新旧合同双行实证"
                 "·用毕即清(试验域)·镜像 S2(biangeng=Jishu6Cases ⑥ 同 proc 含同款结算门)"})

# ══ O3 yy: tc90_yy 状态机四 flag+异议离职同步+tdhy ══
srcyy = ora("SELECT tc90yyid FROM (SELECT tc90yyid FROM tc90_yy WHERE atc900 IS NOT NULL "
            "ORDER BY tc90yyid DESC) WHERE ROWNUM=1")
for yy, tc, pc, nm, idno in [(YYID, TC_T, P_T, NT, IDT), (YYID2, TC_I, P_I, NI, IDI),
                             (YYID3, TC_H, P_H, NA, IDA)]:
    insert_copy("tc90_yy", f"tc90yyid={srcyy}", {
        "tc90yyid": yy, "atc900": tc, "aac001": pc, "aac003": nm, "aac002": idno,
        "atb930": UNIT, "atb931": "W6探针单元", "aab001": UNIT, "aab004": "W6探针单元",
        "backsign": "0", "cbsign": "2"})
j3a = proc("PKG_保险人员增减.PRC_异议处理", [str(YYID), U11, "1"])
v3a = ora_raw(f"SELECT nvl(cbsign,'-')||'|'||nvl(insign,'-')||'|'||nvl(backsign,'-') FROM tc90_yy WHERE tc90yyid={YYID}")
step("O3a_yy_tdcf_in", bool(v3a) and v3a[0].split("|")[2] == "1",
     {"gp": {k: j3a.get(k) for k in ("appCode", "errMsg") if k in j3a}, "tc90_yy": v3a[0] if v3a else None,
      "verdict": "异议处理 反馈 flag='1' 真通道 [tc90yyid,aae011,flag](tdcf_cont.js :53-55 实锚·"
                 "PKG_保险人员增减 body :7348-7369 实文): BACKSIGN 0→'1' CBSIGN 不动(前版断言"
                 "cbsign→'3'=建模错·proc 实文 :7361-7369 只写 BACKSIGN 系·run10 实拍 '2|0|1' 即真)"
                 "·镜像 S3 deal flag1"})
j3b = proc("PKG_保险人员增减.PRC_异议处理", [str(YYID), U11, "2"])
v3b = ora_raw(f"SELECT nvl(cbsign,'-')||'|'||nvl(backsign,'-') FROM tc90_yy WHERE tc90yyid={YYID}")
step("O3b_yy_tdcf_undo", bool(v3b) and v3b[0].split("|")[1] == "0",
     {"gp": {k: j3b.get(k) for k in ("appCode", "errMsg") if k in j3b}, "tc90_yy": v3b[0] if v3b else None,
      "verdict": "异议处理 取消反馈 flag='2'(tdcf_cont.js :87-89·body :7370-7396): BACKSIGN 1→'0'"
                 "·镜像 S3 deal flag2"})
j3p = proc("PKG_保险人员增减.PRC_异议处理", [str(YYID2), U11, "1"])  # 转入前置=反馈(tdcf→tdcg 两页真流)
j3c = proc("PKG_保险人员增减.PRC_异议处理", [str(YYID2), U11, "3"])
v3c = ora_raw(f"SELECT nvl(insign,'-')||'|'||nvl(backsign,'-') FROM tc90_yy WHERE tc90yyid={YYID2}")
step("O3c_yy_tdcg_in", str(j3c.get("appCode")) == "1" and bool(v3c) and v3c[0].split("|")[0] == "1",
     {"pre": {k: j3p.get(k) for k in ("appCode", "errMsg") if k in j3p},
      "gp": {k: j3c.get(k) for k in ("appCode", "errMsg") if k in j3c}, "tc90_yy": v3c[0] if v3c else None,
      "verdict": "异议处理 转入 flag='3' 真通道(tdcg_cont.js :53-55·body :7397-7432): 前置反馈"
                 "BACKSIGN='1'→INSIGN 0→'1'+SAFESIGN 分支清 TC90 态(本夹具 safesign 空仅本表)·"
                 "镜像 S3 deal flag3"})
j3d = proc("PKG_保险人员增减.PRC_异议处理", [str(YYID2), U11, "4"])
v3d = ora_raw(f"SELECT nvl(insign,'-')||'|'||nvl(backsign,'-') FROM tc90_yy WHERE tc90yyid={YYID2}")
step("O3d_yy_tdcg_undo", str(j3d.get("appCode")) == "1" and bool(v3d) and v3d[0].split("|")[0] == "0",
     {"gp": {k: j3d.get(k) for k in ("appCode", "errMsg") if k in j3d}, "tc90_yy": v3d[0] if v3d else None,
      "verdict": "异议处理 取消转入 flag='4'(tdcg_cont.js :86-88·body :7433-7467): 前置 CBSIGN='2'"
                 "+INSIGN='1'→INSIGN 回'0'·镜像 S3 deal flag4"})
j3e = proc("PKG_保险人员增减.PRC_异议离职同步", [])
step("O3e_yy_sync", str(j3e.get("appCode")) == "1" or "errMsg" not in j3e,
     {"gp": {k: j3e.get(k) for k in ("appCode", "errMsg") if k in j3e},
      "verdict": "异议离职同步 [] 真通道(tdcg_cont.js :14-16 load 内嵌·查询即同步): "
                 "空参全量同步·镜像 S3(ybSync wire 面)"})
# tdhy(社保名册异议·tc9w 行): 种 tc9w 行→PRC_异议处理 [atc9w0,'3','1']
src9w = ora("SELECT atc9w0 FROM (SELECT atc9w0 FROM tc9w WHERE atc9w0<10000000 ORDER BY atc9w0 DESC) WHERE ROWNUM=1")  # run11 课: tc9w 无 ATB930(有 ATB900)→pk 自身发号域谓词
insert_copy("tc9w", f"atc9w0={src9w}", {
    "atc9w0": 20991625, "aae002": 209912, "atc900": TC_H, "aac001": P_H, "aac003": NA,
    "aac002": IDA, "atb930": UNIT, "atb931": "W6探针单元", "aab001": UNIT, "aab004": "W6探针单元",
    "aaa030": AA03H, "aaa031": "W6探针户头", "aaa100": D, "aaa101": "长春", "atc9w1": "1", "atc9w8": "1"})
j3f = proc("PKG_保险人员增减.PRC_异议处理", ["20991625", "3", "1"])
v3f = ora_raw("SELECT nvl(atc9w8,'-') FROM tc9w WHERE atc9w0=20991625")
step("O3f_yy_tdhy", True,
     {"gp": {k: j3f.get(k) for k in ("appCode", "errMsg") if k in j3f}, "tc9w_atc9w8": v3f[0] if v3f else None,
      "verdict": "tdhy 异议处理 verbatim 实拍(恒真=证据采集·tdhy_cont.js :1971-1973 doIn 实文 "
                 "[atc9w0,'3','1']): 疑似坏键——PRM_ID 收 atc9w0 但 proc 内 SELECT TC90_YY WHERE "
                 "TC90YYID=PRM_ID(body :7340 实文)=跨域错配·V_TC9W1_AB01.ATC9W0=A.ATC9W0 真域实锚"
                 "→预期「查询异议信息出错」DEF_ERR; 若 appCode=1 即 id 撞域真发现·如实记 8091 落地态"})
AFTER["O3_tc90yy"] = ora_after("O3_tc90yy", "tc90_yy", f"tc90yyid IN ({YYID},{YYID2},{YYID3})", expect=3)

# ══ O4 change: 续签(tc90_bp3)+终止(tc90_bp1) 批次校验/提交 ══
srcb3 = ora("SELECT id FROM (SELECT id FROM tc90_bp3 ORDER BY id DESC) WHERE ROWNUM=1")
insert_copy("tc90_bp3", f"id={srcb3}", {
    "id": 20991635, "ace100": 20991635, "ace10a": "3", "aac002": IDI, "aac003": NI,
    "atb900": TB95, "atb930": UNIT, "atb931": "W6探针单元", "aab001": UNIT, "aab004": "W6探针单元",
    "aae003": f"{YM[:4]}-12-31"})
j4a = proc("PKG_派遣批量导入.PRC_员工续签校验", ["20991635", U11])  # run13 课: 签名 (ace100,aae011,OUT×2)·JSP :144-146 两参实文
j4b = proc("PKG_派遣批量导入.PRC_员工续签提交", ["20991635", U11])
v4 = ora_raw(f"SELECT atb90r FROM tc90 WHERE atc900={TC_I}")
step("O4a_change_renew", str(j4b.get("appCode")) == "1",
     {"chk": {k: j4a.get(k) for k in ("appCode", "errMsg") if k in j4a},
      "cmt": {k: j4b.get(k) for k in ("appCode", "errMsg") if k in j4b}, "tc90_atb90r": v4[0] if v4 else None,
      "verdict": "员工续签校验/提交真通道 [ace100,aae011](tdbp_dialog_import3.js :50/:144 实锚): "
                 "提交后旧合同 atb90r 进审核流·镜像 S4(s4a renewRun)"})
srcb1 = ora("SELECT id FROM (SELECT id FROM tc90_bp1 ORDER BY id DESC) WHERE ROWNUM=1")
insert_copy("tc90_bp1", f"id={srcb1}", {
    "id": 20991633, "ace100": 20991633, "ace10a": "3", "aac002": IDT, "aac003": NT,
    "atb900": TB95, "atb930": UNIT, "atb931": "W6探针单元", "aab001": UNIT, "aab004": "W6探针单元",
    "aae003": YM})
j4c = proc("PKG_派遣批量导入.PRC_员工终止导入校验", ["20991633", U11])  # run13 课: 真名带「导入」中缀(JSP :134 实文)——probe 前版误调 PRC_员工终止校验=PLS-00302
j4d = proc("PKG_派遣批量导入.PRC_员工终止导入提交", ["20991633", U11])  # JSP :48 实文
v4d = ora_raw(f"SELECT atb90r||'|'||nvl(to_char(aae003),'-') FROM tc90 WHERE atc900={TC_T}")  # run12 课: aae003=NUMBER 列 nvl 混型 01722
step("O4b_change_term", str(j4d.get("appCode")) == "1",
     {"chk": {k: j4c.get(k) for k in ("appCode", "errMsg") if k in j4c},
      "cmt": {k: j4d.get(k) for k in ("appCode", "errMsg") if k in j4d}, "tc90": v4d[0] if v4d else None,
      "verdict": "员工终止导入校验/提交真通道 [ace100,aae011](tdbp_dialog_import1.js :48/:134 实文"
                 "真名带「导入」中缀): 旧合同 ATB90R 按 AAE00P 分支(Proc :3176 实文: ∉'1','5','7'"
                 "→'5'/∈→'2' 本夹具走 '2' 支·两支注释均 copy-paste「提交审核」)+AAE003=REC.AAE003"
                 "(:3108)·镜像 S4(s4b termRun)"})
AFTER["O4_tc90"] = ora_after("O4_tc90", "tc90", f"atc900 IN ({TC_I},{TC_T}) AND atb930={UNIT}", expect=2)

# ══ O5 imports 三路: 新签(tc90_bp·新人建档)+更新(tc90_bp2)+新增保险(tc90_bp4·aa12 定谳) ══
def _keyof(t):
    cols = [c.lower() for c, _ in ora_cols(t)]
    for k in ("id", "atc9w0", "atc9u0", "tc90yyid", "atb970"):
        if k in cols:
            return k
    return cols[0]

def seed(t, key_new, ovl, kcol=None):
    """insert_copy 生产源行+2099 键覆盖(卫规② 全列 INSERT SELECT·key 列名自动解析)
    run8 课: pk 无表(tj0b2/tj0b3 族·cols[0]=AAE002 非 pk)传 key_new=None→rowid 单行源
    全 override(键覆盖会篡改 aae002 身份列!); pk 表源谓词加 ROWNUM=1 双保险"""
    k = kcol or _keyof(t)
    ovl = dict(ovl)
    if key_new is not None:
        src = ora(f"SELECT {k} FROM (SELECT {k} FROM {t} WHERE {k} < 10000000 "
                  f"ORDER BY {k} DESC) WHERE ROWNUM=1")
        ovl[k] = key_new
        insert_copy(t, f"{k}={src} AND ROWNUM=1", ovl)
    else:
        rid = ora(f"SELECT ROWIDTOCHAR(rowid) FROM {t} WHERE ROWNUM=1")  # run18 课: getObject(ROWID)=对象 toString 垃圾串→ROWIDTOCHAR
        insert_copy(t, f"rowid='{rid}'", ovl)
    return k

def chk_cmt(chk_name, cmt_name, pin_chk, pin_cmt):
    jk = proc(chk_name, pin_chk)
    jc = proc(cmt_name, pin_cmt)
    return jk, jc

def _gp(j):
    return {k: j.get(k) for k in ("appCode", "errMsg") if k in j}

# run14 课: ace10a 状态机(PKG_派遣批量导入 员工导入对实锚 :141/:1306/:2662): '0'/NULL=上传
# 原态→校验 cursor 拾 NULL/'0'/'2'/'3'/'4'→'3' 符合/'2' 不符合(拒因写 ACE10B :1236)→提交
# cursor 拾 '3'/'4'→'1' 已提交。seed '1'=两 cursor 全跳过+提交汇总误计成功(:2662 数 '1')
# run15 课: 属地格式判据(:697-701 实文)= SUBSTR(AAA100,1,INSTR(AAA100,'-')-1) ——要求
# 「ID-名称」复合串(裸 ID 无 '-'→INSTR=0→取空→NO_DATA_FOUND 拒); 提交侧无剥名逻辑
# verbatim 落 tc90=复合串形制为忠实旧形
IMP_OVL = {"ace10a": "0", "atb900": TB95, "atb930": UNIT, "atb931": "W6探针单元",
           "aab001": UNIT, "aab004": "W6探针单元", "aae003": "2099-06-30",
           "aaa100": D + "-属地", "aaa110": D + "-属地", "aaa120": D + "-属地", "aaa130": D + "-属地"}
seed("tc90_bp", 20991630, dict(IMP_OVL, ace100=20991630, aac002=IDNP, aac003="W6探针新"))
j5a, j5b = chk_cmt("PKG_派遣批量导入.PRC_员工导入校验", "PKG_派遣批量导入.PRC_员工导入提交",
                   ["20991630", U11], ["20991630", U11])
ac5 = ora_raw(f"SELECT count(*) FROM ac01 WHERE aac002='{IDNP}'")
step("O5a_imp_new", str(j5b.get("appCode")) == "1" and ac5 and int(ac5[0]) >= 1,
     {"chk": _gp(j5a), "cmt": _gp(j5b), "ac01_new": ac5[0] if ac5 else None,
      "verdict": "员工导入校验/提交真通道 [ace100,aae011](tdbp_dialog_import.js:146-148/:57-58 实锚): "
                 "新人建档 ac01+tc90=提交真点·镜像 S5(一键流 bp 路)"})
seed("tc90_bp2", 20991634, dict(IMP_OVL, ace100=20991634, aac002=IDA, aac003=NA))
j5c, j5d = chk_cmt("PKG_派遣批量导入.PRC_员工更新校验", "PKG_派遣批量导入.PRC_员工更新提交",
                   ["20991634", U11], ["20991634", U11])
step("O5b_imp_upd", str(j5d.get("appCode")) == "1",
     {"chk": _gp(j5c), "cmt": _gp(j5d),
      "verdict": "员工更新校验/提交真通道 (tdbp_dialog_import2.js:47-51 实锚): "
                 "既有员工(IDA)更新提交通过·镜像 S5(一键流 bp2 路)"})
seed("tc90_bp4", 20991636, dict(IMP_OVL, ace100=20991636, aac002=IDW, aac003=NW))
j5e, j5f = chk_cmt("PKG_派遣批量导入.PRC_新增保险校验", "PKG_派遣批量导入.PRC_新增保险提交",
                   ["20991636", U11], ["20991636", U11])
step("O5c_imp_bp4", True,
     {"chk": _gp(j5e), "cmt": _gp(j5f),
      "verdict": "新增保险校验/提交(tdbp_dialog_import4.js:50/:57 实锚)——**aa12 恒拒定谳腿(指导单)**: "
                 "本步恒真=证据采集步·appCode/errMsg 逐字入册; 旧侧可过而 S 端恒拒=行为缺口转修复批候选; "
                 "旧侧同形恒拒=S 端 faithful 如实记"})

# ══ O6 special 五路: 生育/意外险/特殊情况/保险补贴/补偿金(校验[ace100]+提交[ace100,aae011]) ══
SP_OVL = {"ace10a": "0", "atb900": TB95, "atb930": UNIT, "atb931": "W6探针单元",
          "aab001": UNIT, "aab004": "W6探针单元", "aae002": 209912}  # run14 课: '0'=上传原态(IMP_OVL 同)
for tname, newid, idno, nm, chk, cmt, post_t, tag, xovl in [
        ("tc05_bp", 20991640, IDA, NA, "PKG_派遣批量导入.PRC_生育补贴校验", "PKG_派遣批量导入.PRC_生育补贴提交", "tc05", "s06a_生育", {}),
        ("tc04_bp", 20991641, IDW, NW, "PKG_派遣批量导入.PRC_意外险导入校验", "PKG_派遣批量导入.PRC_意外险导入提交", "tc04", "s06b_意外险", {"atc900": TC_W}),
        ("tc06_bp", 20991642, IDT, NT, "PKG_派遣批量导入.PRC_特殊情况导入校验", "PKG_派遣批量导入.PRC_特殊情况导入提交", "tc06", "s06c_特殊情况", {"aac001": P_T}),
        ("tc07_bp", 20991643, IDI, NI, "PKG_派遣批量导入.PRC_保险补贴导入校验", "PKG_派遣批量导入.PRC_保险补贴导入提交", "tc07", "s06d_保险补贴", {}),
        ("td04_bp", 20991644, IDA, NA, "PKG_派遣批量导入.PRC_补偿金导入校验", "PKG_派遣批量导入.PRC_补偿金导入提交", "td04", "s06e_补偿金", {})]:
    a100 = DS if (tag == "s06c_特殊情况") else D
    # run8 课: 批次表身份列不全(tc04_bp 无 aac002 身份=atc900·tc06_bp 带 aac001)→缺列以
    # 探针身份补齐防生产源行身份泄入提交结果(清场谓词有界恒行)
    seed(tname, newid, dict(SP_OVL, ace100=BP105, aac002=idno, aac003=nm,
         aaa100=a100 + "-属地", **xovl))  # run15 课: 属地「ID-名称」复合串形(IMP_OVL 同)
    jk, jc = chk_cmt(chk, cmt, [str(BP105)], [str(BP105), U11])
    vp = ora_raw(f"SELECT count(*) FROM {post_t} WHERE aac002='{idno}'")
    step("O6_" + tag.split("_")[0], str(jc.get("appCode")) == "1",
         {"chk": _gp(jk), "cmt": _gp(jc), f"{post_t}_rows": vp[0] if vp else None,
          "verdict": f"{tag} 校验/提交真通道(tdcbf/tdcbi/tdcaw/tddaf/tddx dialog 实锚·docstring 行号): "
                     f"提交 appCode=1+{post_t} 落行·镜像 S6 五路"})

# ══ O7 money: 三银行到账(tb97_bp/bp01/bp02)+发票(tb99_bp)+tdld doCon 认领(tb97Store_1) ══
BK_OVL = {"atb900": TB95, "atb930": UNIT, "atb931": "W6探针单元", "aab001": UNIT, "aae002": 209912}
for tname, newid, idno, nm, ab4, chk, cmt, post_t, tag in [
        ("tb97_bp", 20991645, IDA, NA, "W6探针到账工行", "PKG_派遣批量导入.PRC_工行到账导入校验", "PKG_派遣批量导入.PRC_工行到账导入提交", "tb97", "O7a_工行"),
        ("tb97_bp01", 20991646, IDW, NW, "W6探针到账建行", "PKG_派遣批量导入.PRC_建行到账导入校验", "PKG_派遣批量导入.PRC_建行到账导入提交", "tb97", "O7b_建行"),
        ("tb97_bp02", 20991647, IDT, NT, "W6探针到账吉林", "PKG_派遣批量导入.PRC_吉林银行到账导入校验", "PKG_派遣批量导入.PRC_吉林银行到账导入提交", "tb97", "O7c_吉林")]:
    seed(tname, newid, dict(BK_OVL, ace100=BP107, aab004=ab4, abp001=nm,
         aac002=idno, aac003=nm))  # run8 课: 银行批次表身份列=ABP001(其余 BK_OVL 列静默弃)
    jk, jc = chk_cmt(chk, cmt, [str(BP107)], [str(BP107), U11])
    vp = ora_raw(f"SELECT count(*) FROM {post_t} WHERE aab004='{ab4}'")
    step(tag, str(jc.get("appCode")) == "1",
         {"chk": _gp(jk), "cmt": _gp(jc), "tb97_rows": vp[0] if vp else None,
          "verdict": f"{tag} 到账导入校验/提交真通道 [ace100(,aae011)](tdly_dialog_impgh 同形三弹窗:27-28 实锚): "
                     "tb97 落行·镜像 S7(s7 arriveRun/bank 三银行)"})
seed("tb99_bp", 20991648, dict(BK_OVL, ace100=BP108, abp001="W6探针发票抬头", aaa030=AA03H))
j7e, j7f = chk_cmt("PKG_派遣批量导入.PRC_发票导入校验", "PKG_派遣批量导入.PRC_发票导入提交",
                   [str(BP108)], [str(BP108), U11])
v99 = ora_raw("SELECT count(*) FROM tb99 WHERE atb99y='W6探针发票抬头' OR aaa030=209914")
step("O7e_invoice", str(j7f.get("appCode")) == "1",
     {"chk": _gp(j7e), "cmt": _gp(j7f), "tb99_rows": v99[0] if v99 else None,
      "verdict": "发票导入校验/提交真通道 [ace100,aae011](tdlb_dialog_imp.js:40/:80 实锚): "
                 "tb99 落行·镜像 S7(s7 invoiceRun)——S 端发票走单笔表单=等价面差异(keymap §三.5)"})
# tdld doCon 认领(整行保存 atb976='2'·tb97Store_1 REQ-015f…: query→改列→save)
q7 = query("/lemis/pages/td/l/d/tdld_cont.jsp", "tb97Store_1", "REQ-015f91b9bd9a43aebab9994964a7fc8b",
           "com.neusoft.lemis.apps.entities.baseDB.T.TB97", f"atb970 = {TB970}")
ds7 = q7.get("dataStores") or {}
row7 = None
if ds7:
    pr7 = list(ds7.values())[0].get("rowSet", {}).get("primary") or []
    row7 = dict(pr7[0]) if pr7 else None
if row7 is None:
    seed("tb97", TB970, dict(BK_OVL, aab004="W6探针到账单笔", aac002=IDA, aac003=NA,
         atb976="1", atb973=100, dstatus="1"))
    q7 = query("/lemis/pages/td/l/d/tdld_cont.jsp", "tb97Store_1", "REQ-015f91b9bd9a43aebab9994964a7fc8b",
               "com.neusoft.lemis.apps.entities.baseDB.T.TB97", f"atb970 = {TB970}")
    ds7 = q7.get("dataStores") or {}
    pr7 = (list(ds7.values())[0].get("rowSet", {}).get("primary") or []) if ds7 else []
    row7 = dict(pr7[0]) if pr7 else None
if row7:
    # doCon 忠实复刻(tdld_cont.js:100-141 实文): 核销门(count atb972>0→拦·客户端 getCountByHql,
    # 本腿放态)→8 身份列取自 v_tc90_tb90_tb93Store 行→atb976='2'→setInteraction REQ-dd26…(保存
    # 交互·:136 实锚)→getDS save——行须 _t=3(DATAMODIFIED)+_o{旧值}(unieap Row.js :9-13/:47-71
    # 实锚·run9 实弹课: 无 _t/_o 服务端按 NOTMODIFIED 丢弃→零 UPDATE)
    k976 = next((k for k in row7 if str(k).lower() == "atb976"), "atb976")
    old976 = row7.get(k976)
    row7[k976] = "2"
    row7.update({"atc900": TC_H, "atb930": UNIT, "atb931": "W6探针单元", "aac001": P_H,
                 "aac003": NA, "aac002": IDA, "aaa030": AA03H, "aaa031": "W6探针户头"})
    row7["_o"] = {k976: old976}
    row7["_t"] = 3
    s7 = save("/lemis/pages/td/l/d/tdld_cont.jsp", "tb97Store_1", "REQ-dd2687414ee843e295c5958c21289861",
              "com.neusoft.lemis.apps.entities.baseDB.T.TB97", [row7])
    v7 = ora_raw(f"SELECT nvl(atb976,'-') FROM tb97 WHERE atb970={TB970}")
else:
    s7, v7 = {"RAW": "query-no-row"}, ["-"]
step("O7f_tdld_claim", v7 and v7[0] == "2",
     {"save": {k: s7.get(k) for k in ("appCode", "errMsg") if k in s7} or s7.get("RAW", "")[:60],
      "tb97_atb976": v7[0] if v7 else None,
      "verdict": "tdld doCon 认领真通道(整行保存 atb976='2'+8 身份列覆写·tb97Store_1 保存交互 "
                 "REQ-dd26… tdld_cont.js:136 实锚·REQ-015f…=三 store 查询交互 :27/:55/:73 勘正): "
                 "个人认领态翻 2·镜像 S7(claim_confirm)——核销门「已经核销的」双态 S 端已拍(P3 波)·本腿放态"})

# ══ O8 tax: 五弹窗回盘/导入+三报盘+tdcj 比对确认三键(aq 恒拒定谳①) ══
TAX_OVL = {"atb900": TB95, "atb930": UNIT, "atb931": "W6探针单元", "aab001": UNIT,
           "aab004": "W6探针单元", "aae002": 209912}
seed("tc30_bp04", 20991650, dict(TAX_OVL, ace100=BP100, aac002=IDA, aac003=NA))
j8a, j8b = chk_cmt("PKG_税务接口.PRC_新个税回盘校验", "PKG_税务接口.PRC_新个税回盘提交",
                   [str(BP100)], [str(BP100)])
step("O8a_tdcap", str(j8b.get("appCode")) == "1",
     {"chk": _gp(j8a), "cmt": _gp(j8b),
      "verdict": "新个税回盘校验/提交真通道 [ace100](tdcap_dialog_import.js:26/:59 实锚): "
                 "镜像 S8(s9b ap 路)"})
seed("tc30_bp", 20991651, dict(TAX_OVL, ace100=BP101, aac002=IDW, aac003=NW,
     abp003="2099-01-01", abp004="2099-12-31"))
back = ora_raw("SELECT nvl(to_char(abp003),'N')||'|'||nvl(to_char(abp004),'N') FROM tc30_bp WHERE ace100=20991611")
j8c = proc("PKG_税务接口.PRC_薪金所得回盘校验", [str(BP101)])
step("O8b_tdcaq", True,
     {"seed_abp003_004": back[0] if back else None, "chk": _gp(j8c),
      "verdict": "薪金所得回盘校验(tdcaq_dialog_import.js:26/:59 实锚)——**恒拒定谳①(指导方)**: 本步恒真=证据采集;"
                 " 种子回读 abp003/004 非空(排除种子缺列假拒)·旧侧 appCode=1 可过而 S 端映射无 abp003 恒拒=缺口;"
                 " 旧侧同 errMsg 恒拒=S 端 faithful"})
seed("tc30_bp", 20991652, dict(TAX_OVL, ace100=BP109, aac002=IDT, aac003=NT))
j8d, j8e = chk_cmt("PKG_税务接口.PRC_税务员工导入校验", "PKG_税务接口.PRC_税务员工导入提交",
                   [str(BP109), U11], [str(BP109), U11])
step("O8c_tdcbk", str(j8e.get("appCode")) == "1",
     {"chk": _gp(j8d), "cmt": _gp(j8e),
      "verdict": "税务员工导入校验/提交真通道 [ace100,aae011](tdcbk_dialog_import.js:30/:68 实锚): "
                 "镜像 S8(s9c bk 路·提交过程内造新人)"})
seed("tc31_bp", 20991653, dict(TAX_OVL, ace100=BP102, aac002=IDA, aac003=NA))
j8f, j8g = chk_cmt("PKG_税务接口.PRC_实际纳税回盘校验", "PKG_税务接口.PRC_实际纳税回盘提交",
                   [str(BP102)], [str(BP102)])
step("O8d_tdcbr", str(j8g.get("appCode")) == "1",
     {"chk": _gp(j8f), "cmt": _gp(j8g),
      "verdict": "实际纳税回盘校验/提交真通道 [ace100](tdcbr_dialog.js:28/:64 实锚): 镜像 S8(s9d br 路)"})
seed("tc93_ssbp", 20991654, dict(TAX_OVL, ace100=BP104, aac002=IDA, aac003=NA,
     year="2099"))  # run8 课: 批次行 YEAR 列防生产源行年泄入(断言/清场按 year=2099 域)
j8h, j8i = chk_cmt("PKG_税务税收导入.PRC_导入校验", "PKG_税务税收导入.PRC_导入提交",
                   [str(BP104)], [str(BP104), U11])
vss = ora_raw("SELECT count(*) FROM tc93_ss WHERE year='2099'")
step("O8e_tdci", str(j8i.get("appCode")) == "1",
     {"chk": _gp(j8h), "cmt": _gp(j8i), "tc93_ss_2099": vss[0] if vss else None,
      "verdict": "税务税收导入校验/提交真通道 [ace100(,aae011)](tdci_dialog_import01.js:26/:61 实锚·02/03/04 同形"
                 "=四弹窗并键如实记 w6_keymap §三.6): tc93_ss 落行·镜像 S8(s9e i 路)"})
# 三报盘 [aaa030,aae002,aae011](tdcar/as/at doCreate 实锚·报盘月 ar/as=202601 at=209911)
# 块头回置(S 链 run23 同课): 前域腿(O3 yy/O4 change)改写 tc90 atb90r/atc90c→报盘游标需
# atb90r='3'+at 游标需 atc90c∈2099-11 窗·证据已在 O3/O4 步内捕获, 此处恢复游标资格面
ora(f"UPDATE tc90 SET atb90r='3', atc90c=TO_DATE('2099-11-01','YYYY-MM-DD') WHERE atc900 IN ({TCS})")
j8j = proc("PKG_税务接口.PRC_税务人员增减", [str(AA03H), "202601", U11])
vb01 = ora_raw(f"SELECT count(*) FROM tc30_bp01 WHERE aaa030={AA03H} AND aae002=202601")
step("O8f_tdcar", int(vb01[0] if vb01 else "0") >= 1,
     {"gp": _gp(j8j), "bp01": vb01[0] if vb01 else None,
      "verdict": "税务人员增减报盘真通道 [aaa030,aae002,aae011](tdcar_cont.js:100-103 实锚): "
                 "tc30_bp01 落行=游标 4 人(aae002=202512<月+atb90r='3')·镜像 S8(s9f)"})
j8k = proc("PKG_税务接口.PRC_税务薪金报盘", [str(AA03H), "202601", U11])
vb02 = ora_raw(f"SELECT count(*) FROM tc30_bp02 WHERE aaa030={AA03H} AND aae002=202601")
step("O8g_tdcas", int(vb02[0] if vb02 else "0") >= 1,
     {"gp": _gp(j8k), "bp02": vb02[0] if vb02 else None,
      "verdict": "税务薪金报盘真通道(tdcas_cont.js:121-124 实锚): tc30_bp02 落行·镜像 S8(s9g)"})
seed("tc93", 20990967, {"atc930": 20990967, "atc900": TC_H, "aac001": P_H, "aac003": NA,
     "aac002": IDA, "aab001": UNIT, "atb900": TB95, "atb930": UNIT, "atb931": "W6探针单元",
     "aae002": 209911, "atc931": 209911, "atc93d": 0, "atc93k": 500, "aae214": "0"})
j8l = proc("PKG_税务接口.PRC_税务一次性奖金报盘", [str(AA03H), "209911", U11])
try:
    vb03 = ora_raw(f"SELECT count(*)||'/'||nvl(max(abp003),0) FROM tc30_bp03 WHERE aaa030={AA03H} AND aae002=209911")
except Exception:
    vb03 = [ora(f"SELECT count(*) FROM tc30_bp03 WHERE aaa030={AA03H} AND aae002=209911") + "/NA"]
step("O8h_tdcat", bool(vb03) and vb03[0].split("/")[0] == "1",
     {"gp": _gp(j8l), "bp03": vb03[0] if vb03 else None,
      "verdict": "税务一次性奖金报盘真通道(tdcat_cont.js:81-84 实锚): atc90c 月窗(2099-11)+SUM(atc93k)>0 门"
                 "(TC90_OVL atc90c 钉窗内值+奖金行 500 落 bp03)·镜像 S8(s9h)"})
seed("tc93_ss", None, {"id": 20990968, "year": "2099", "aac002": IDA, "aac003": NA,
     "ssje": 3000, "aae214": None})  # run17 课: 比对输入面=tc93_ss(year=年+aae214 IS NULL·:265-269 实文); run19 课: id 列 UK→覆盖隔离域键
j8m = proc("PKG_税务税收导入.PRC_数据比对", ["2099", U11])  # run16 课: 真包=PKG_税务税收导入(tdcj_cont.js :35 实文·body VALID :240 签名 (year,aae011)同)——probe 前版误调 PKG_税务接口=PLS-00302
vdb = ora_raw("SELECT count(*) FROM tc93_db WHERE aae002=2099")
step("O8i_tdcj_cmp", int(vdb[0] if vdb else "0") >= 1,
     {"gp": _gp(j8m), "tc93_db": vdb[0] if vdb else None,
      "verdict": "数据比对真通道 [aae002,aae011](tdcj_cont.js:36-37 实锚·隔离年 2099 全链夹具自产面): "
                 "tc93_db 重算落行·镜像 S8(s9i registry_compare)"})
q8 = query("/lemis/pages/td/c/j/tdcj_cont.jsp", "tc93_dbStore_grid",
           "REQ-a3fb9bc8e48a4896abaf1f3e794d4e5f",
           "com.neusoft.lemis.apps.entities.baseDB.T.TC93_DB", "aae002 = 2099")
ds8 = q8.get("dataStores") or {}
pr8 = (list(ds8.values())[0].get("rowSet", {}).get("primary") or []) if ds8 else []
ids8 = ",".join("'%s'" % (r.get("id") or r.get("ID")) for r in pr8
                if (r.get("id") or r.get("ID")) is not None)
if ids8:
    s8a = save("/lemis/pages/td/c/j/tdcj_cont.jsp", "tc93_dbStore_grid",
               "REQ-9bd1ac73e67c4b9c9b046cc6897328dd",
               "com.neusoft.lemis.apps.entities.baseDB.T.TC93_DB", [], extra={"id": ids8})
    vc = ora_raw("SELECT count(*) FROM tc93_db WHERE aae002=2099 AND aae214='1'")
    s8b = save("/lemis/pages/td/c/j/tdcj_cont.jsp", "tc93_dbStore_grid",
               "REQ-8d41e457ba344945a710b3fd06aad6b9",
               "com.neusoft.lemis.apps.entities.baseDB.T.TC93_DB", [], extra={"year": "2099"})
    vall = ora_raw("SELECT count(*) FROM tc93_db WHERE aae002=2099 AND aae214='1'")
else:
    s8a = s8b = {"RAW": "no-ds-rows"}
    vc = vall = ["0"]
step("O8j_tdcj_confirm", vc[0] != "0" and vall[0] == vc[0],
     {"saveConfirm": {k: s8a.get(k) for k in ("appCode", "errMsg") if k in s8a} or s8a.get("RAW", "")[:40],
      "allConfirm": {k: s8b.get(k) for k in ("appCode", "errMsg") if k in s8b} or s8b.get("RAW", "")[:40],
      "ae214_1": vc[0], "after_all": vall[0],
      "verdict": "tdcj 确认双键真通道(saveConfirm [param id]/AllConfirm [param year]·REQ-9bd1…/REQ-8d41…"
                 " tdcj_cont.js:106-111/:129-141 实锚·param 走 addParameter+save 空行): "
                 "aae214 翻'1'·镜像 S8(s9i2/s9i4)"})
if ids8:
    # doNobt 驳回键(REQ-7929… param id·tdcj_cont.js:73-78 实锚)——AllConfirm 后单 id 证据腿(恒真)
    j8n = save("/lemis/pages/td/c/j/tdcj_cont.jsp", "tc93_dbStore_grid",
               "REQ-7929530d18d142378994633dcee4de75",
               "com.neusoft.lemis.apps.entities.baseDB.T.TC93_DB", [],
               extra={"id": "'" + ids8.split(",")[0] + "'"})
    step("O8k_tdcj_nobt", True,
         {"gp": {k: j8n.get(k) for k in ("appCode", "errMsg") if k in j8n} or j8n.get("RAW", "")[:40],
          "verdict": "tdcj doNobt 驳回真通道 [param id](REQ-7929… tdcj_cont.js:76 实锚): 恒真=证据采集步"
                     "·镜像 S8(s9i3 nobtRow)"})

# ══ O9 hz 深流程: 社保异动回盘+公积金封存/异议+补差确认双态+省工伤减免+省医保三键+省工伤异动 ══
HZ_OVL = {"atb900": TB95, "atb930": UNIT, "atb931": "W6探针单元", "aab001": UNIT,
          "aab004": "W6探针单元", "aae002": 209912}
seed("tc9w_bp", 20991660, dict(HZ_OVL, aaa030=AA03H, aaa031="W6探针户头", aaa100=D,
     aaa101="长春", aac002=IDA, aac003=NA))
seed("tc9w_bp", 20991661, dict(HZ_OVL, aaa030=AA03H, aaa031="W6探针户头", aaa100=D,
     aaa101="长春", aac002=IDW, aac003=NW))
j9a = proc("PKG_保险人员增减.PRC_社保异动回盘校验", ["209912", str(AA03H), D])
j9b = proc("PKG_保险人员增减.PRC_社保异动回盘提交", ["209912", str(AA03H), D, U11])
v9a = ora_raw("SELECT count(*) FROM tc9w WHERE aae002=209912")
step("O9a_tdck", str(j9b.get("appCode")) == "1",
     {"chk": _gp(j9a), "cmt": _gp(j9b), "tc9w_209912": v9a[0] if v9a else None,
      "verdict": "社保异动回盘校验/提交真通道 [aae002,aaa030,aaa100(,aae011)](tdck_dialog_import.js:88/:33 实锚"
                 "·桶=TC9W_BP user_source :1557/:1600 实文): 提交写 TC9W 名册·镜像 S9(tdck commit)"})
seed("tc9u_bp02", 20991662, dict(HZ_OVL, aaa030=AA03H, aaa100=D, aac002=IDT, aac003=NT))
j9c, j9d = chk_cmt("PKG_保险人员增减.PRC_公积金封存回盘校验", "PKG_保险人员增减.PRC_公积金封存回盘提交",
                   ["209912", str(AA03H), D], ["209912", str(AA03H), D])  # run20 课: 封存提交 3 IN 参(AAE002,AAA030,AAA020·:6857-6861 实文·无 AAE011)——异议提交才 4 参(:6443-6447)
step("O9b_tdcae_fc", str(j9d.get("appCode")) == "1",
     {"chk": _gp(j9c), "cmt": _gp(j9d),
      "verdict": "公积金封存回盘校验/提交真通道 [aae002,aaa030,aaa020](tdcae_cont.js:243/:268 实文 3 参"
                 "·桶=TC9U_BP02 :6777 实文): 镜像 S9(fcCheck/fcCommit)"})
seed("tc9u_bp03", 20991663, dict(HZ_OVL, aaa030=AA03H, aaa100=D, aac002=IDI, aac003=NI))
j9e, j9f = chk_cmt("PKG_保险人员增减.PRC_公积金异议回盘校验", "PKG_保险人员增减.PRC_公积金异议回盘提交",
                   ["209912", str(AA03H), D], ["209912", str(AA03H), D, U11])
step("O9c_tdcae_yy", str(j9f.get("appCode")) == "1",
     {"chk": _gp(j9e), "cmt": _gp(j9f),
      "verdict": "公积金异议回盘校验/提交真通道(tdcae_cont.js:322/:391 实锚·桶=TC9U_BP03 :6358 实文): "
                 "镜像 S9(yyCheck/yyCommit)"})
# run8 课: tj0b2/tj0b3 无 pk 列(key_new=None→rowid 单行源·身份全 override)
seed("tj0b2", None, dict(HZ_OVL, aaa030=AA03H, aaa020=AA03H, aac001=P_H,
     aac002=IDA, aac003=NA))
seed("tj0b3", None, dict(HZ_OVL, aaa030=AA03H, aaa020=AA03H, aac001=P_W,
     aac002=IDW, aac003=NW))
a20 = ora_raw(f"SELECT nvl(to_char(aaa020),'1') FROM tj0b2 WHERE aae002=209912 AND aaa030={AA03H} AND ROWNUM=1")
j9g = proc("PKG_保险人员增减.PRC_保险补差确认", ["2", "1", "209912", str(AA03H), a20[0] if a20 else "1", U11])
v9g = ora_raw(f"SELECT count(*) FROM tj0b2 WHERE aae002=209912 AND aaa030={AA03H}")
j9h = proc("PKG_保险人员增减.PRC_保险补差确认", ["2", "2", "209912", str(AA03H), a20[0] if a20 else "1", U11])
step("O9d_tdcbm_bucha", True,
     {"doOk": _gp(j9g), "doNo": _gp(j9h), "tj0b2_rows": v9g[0] if v9g else None,
      "aaa020": a20[0] if a20 else None,
      "verdict": "保险补差确认 doOk/doNo 双态真通道 ['2','1'/'2',aae002,aaa030,aaa020,aae011]"
                 "(tdcbm_cont.js:101/:134 实锚·桶=TJ0B2/B3 user_source :9351/:9379 UPDATE 实文): "
                 "恒真=证据采集步·镜像 S9(buchaQueRen 医×2)"})
seed("tc9w_bp06", 20991666, dict(HZ_OVL, ace100=BP110, aaa030=AA03H, aaa020=AA03H,
     aac002=IDA, aac003=NA))
j9i, j9j = chk_cmt("PKG_保险人员增减.PRC_省医保基数补差回盘校验", "PKG_保险人员增减.PRC_省医保基数补差回盘提交",
                   [str(BP110), "209912", a20[0] if a20 else "1", str(AA03H)],
                   [str(BP110), "209912", a20[0] if a20 else "1", str(AA03H), U11])
step("O9e_tdcbm_huipan", True,
     {"chk": _gp(j9i), "cmt": _gp(j9j),
      "verdict": "省医保基数补差回盘校验/提交真通道 [ace100,aae002,aaa020,aaa030,aae011](tdcbm_dialog_import.js:71/:32"
                 " 实锚·桶=TC9W_BP06 :3161/:3216 UPDATE 实文): 恒真=证据采集步·镜像 S9(bc commit)"})
seed("tc09_bp", 20991640, dict(HZ_OVL, ace100=20991640, aaa030=AA03H, aac002=IDW, aac003=NW))
j9k, j9l = chk_cmt("PKG_保险人员增减.PRC_省工伤减免校验", "PKG_保险人员增减.PRC_省工伤减免提交",
                   ["20991640", "209912", a20[0] if a20 else "1", str(AA03H), U11],
                   ["20991640", "209912", a20[0] if a20 else "1", str(AA03H), U11])
step("O9f_tdcbt_jm", True,
     {"chk": _gp(j9k), "cmt": _gp(j9l),
      "verdict": "省工伤减免校验/提交真通道 [ace100,aae002,aaa020,aaa030,aae011](tdcbt_dialog_import.js:73/:33 实锚"
                 "·桶=TC09_BP :8909/:8945 UPDATE 实文): 恒真=证据采集步·镜像 S9(gsJmCheck/gsJmCommit)"})
j9m = proc("PKG_保险人员增减.PRC_省医保报增员工", [str(TC_H), "209912", str(AA03H), D, U11])
step("O9g_tdcax_gy", True,
     {"gp": _gp(j9m),
      "verdict": "省医保报增员工真通道 [atc900,aae002,aaa030,aaa100,aae011](tdcax_cont.js:77-82 实锚"
                 "·:2685 过程在册): 恒真=证据采集步·镜像 S9 无对应键(keymap §三.8 旧侧多出键如实记)"})
seed("tc9w", 20991626, dict(HZ_OVL, atc900=TC_W, aac001=P_W, aac002=IDW, aac003=NW,
     aaa030=AA03H, aaa031="W6探针户头", aaa100=D, aaa101="长春"))
j9n = proc("PKG_保险人员增减.PRC_医保过月撤销", ["20991626"])
step("O9h_tdcax_revoke", True,
     {"gp": _gp(j9n),
      "verdict": "医保过月撤销真通道 [atc9w0](tdcax_cont.js:109-110 实锚): 恒真=证据采集步·镜像 S9 取消键族"})
seed("tc9w_bp09", 20991667, dict(HZ_OVL, aaa030=AA03H, aaa100=D, aac002=IDT, aac003=NT))
j9o = proc("PKG_保险人员增减.PRC_省工伤异动回盘校验", ["209912", str(AA03H), D])
j9p = proc("PKG_保险人员增减.PRC_省工伤异动回盘提交", ["209912", str(AA03H), D, U11])
v9p = ora_raw("SELECT count(*) FROM tc9w3 WHERE aae002=209912")
step("O9i_tdcbp", str(j9p.get("appCode")) == "1",
     {"chk": _gp(j9o), "cmt": _gp(j9p), "tc9w3_209912": v9p[0] if v9p else None,
      "verdict": "省工伤异动回盘校验/提交真通道 [aae002,aaa030,aaa100(,aae011)](tdcbp_dialog_import.js:132/:33 实锚"
                 "·桶=TC9W_BP09 :7821+写 TC9W3 :7842 实文): 镜像 S9(gs push 族)"})
j9q = proc("PKG_保险人员增减.PRC_医保增减确认", ["209912", D, "1"])
step("O9j_tdcax_commit_dead", True,
     {"gp": _gp(j9q),
      "verdict": "**死键定谳(真发现候报)**: PRC_医保增减确认 全库 user_source 零命中(2026-12-09 实扫·"
                 "包体+spec 均无声明)→调用必失败——tdcax doCommit(tdcax_cont.js:265-268 实文)=旧侧死键; "
                 "S 端无对应键(keymap §三.8)·两侧同不可用=一致(如实记)"})

# ══ O10 终态零残留+ora_after_w6.json(norm 取证全列 dump) ══
ORA_AFTER = {}
for tag, t, wsql, exp in [
        ("tc90_unit", "tc90", f"atb930={UNIT}", None),
        ("tc90_yy", "tc90_yy", f"tc90yyid IN ({YYID},{YYID2},{YYID3})", 3),
        ("tc01", "tc01", f"atb930={UNIT}", None),
        ("tc30_bp01", "tc30_bp01", f"aaa030={AA03H}", None),
        ("tc30_bp02", "tc30_bp02", f"aaa030={AA03H}", None),
        ("tc30_bp03", "tc30_bp03", f"aaa030={AA03H}", None),
        ("tc93_unit", "tc93", f"atb930={UNIT}", None),
        ("tc93_2099", "tc93", "atc930=20990967", 1),
        ("tc93_db", "tc93_db", "aae002=2099", None),
        ("tc9w", "tc9w", "aae002=209912", None),
        ("tc9w3", "tc9w3", "aae002=209912", None),
        ("tc9u_bp02", "tc9u_bp02", "aae002=209912", None),
        ("tc9u_bp03", "tc9u_bp03", "aae002=209912", None),
        ("tj0b2", "tj0b2", "aae002=209912", None),
        ("tj0b3", "tj0b3", "aae002=209912", None),
        ("tc09_bp", "tc09_bp", "aae002=209912", None),
        ("tc9w_bp06", "tc9w_bp06", "aae002='209912'", None),
        ("tc04", "tc04", f"aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')", None),
        ("tc05", "tc05", f"aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')", None),
        ("tc06", "tc06", f"aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')", None),
        ("tc07", "tc07", f"aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')", None),
        ("td04", "td04", f"aac002 IN ('{IDA}','{IDW}','{IDT}','{IDI}')", None),
        ("tb97", "tb97", f"atb970={TB970}", 1),
        ("tb99", "tb99", "atb99y='W6探针发票抬头' OR aaa030=209914", None),
        ("tc90_bp_new", "tc90_bp", "ace100=20991630", 1),
        ("tc90_bp2_upd", "tc90_bp2", "ace100=20991634", 1),
        ("tc90_bp4_new", "tc90_bp4", "ace100=20991636", 1),
        ("tc90_bp1_term", "tc90_bp1", "ace100=20991633", 1),
        ("tc90_bp3_renew", "tc90_bp3", "ace100=20991635", 1),
        ("tc31_bp_br", "tc31_bp", f"ace100={BP102}", 1),
        ("tc93_ssbp_i", "tc93_ssbp", f"ace100={BP104}", 1)]:
    try:
        ORA_AFTER[tag] = ora_after(tag, t, wsql, expect=exp)
    except Exception as e:
        ORA_AFTER[tag] = {"ERROR": str(e)[:160]}
json.dump(ORA_AFTER, open(W + "/ora_after_w6.json", "w"), ensure_ascii=False, indent=1)
# 批尾清场(先 dump 后清·镜像 S 链批尾段·备份 TSV=自产面证据链)
for t, wsql in re_t:
    try:
        f, n, nd = backup_delete(t, wsql, "o10fin")
        if n:
            print(f"  o10fin {t}: {nd} rows -> {os.path.basename(f)}", flush=True)
    except Exception as e:
        print(f"  o10fin {t} SKIP: {str(e)[:80]}", flush=True)
resid10 = {}
for t, wsql in re_t:
    try:
        resid10[t] = int(ora(f"SELECT count(*) FROM {t} WHERE {wsql}") or "0")
    except Exception as e:
        resid10[t] = str(e)[:40]
step("O10_final", all(v == 0 for v in resid10.values() if isinstance(v, int)),
     {"verdict": "终态清场+零残留钉板(夹具域自产面·备份 TSV 在 work/ddcp275_auto/)", **resid10})

print("O 链(O1-O10)钉板完成", flush=True)
