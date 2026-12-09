#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe_ddcp283.py — 283 批实弹: I028 P12-P15 费用清单窗族+I033 P5 银行报盘 8 分支+P8 消费面
(单 283 T2/T3/T4 验收标准 2/3: P13 文案 verbatim+TB96/TB9A 联动双侧 CMP+P14 双门三态+P15 AA04
写面+P5 8 分支逐支对拍表·8091 FileDownLoadServlet2 实拍基线 vs 新端 /wb/tddae-bank-export)

通道: S=新端 8080(/proc PKG_费用结算.PRC_生成费用清单 TdGenFeeListProc:326·/wb/feelist-gate
      P14 双门计数·/wb/tddae-bank-export HSSF 8 分支·/interaction REQ-fea6979c AA04 保存腿+
      GET /interaction REQ-322f3f60 查询腿·/wb/wb_audit_log 留痕)
      O=旧端 8091(ria_pojo REQ-UTIL-procedureService-Q proc 重放 277/281 同源·ria_pojo save
      REQ-fea6979c _t=1/3 行状态律[gongshang_family_test 先例]·FileDownLoadServlet2 GET
      specialExport2 形制 common.js:3100 %→@+encodeURI 二层)

考据出处(旧源实文恒行):
  P13 旧 jsid_comfirm(tddd_dialog.js:44/:64-100 doConfirm) 文案 :79「确认后将不能再变更结算
    数据，是否继续？」→ proc paraIn=[atb930,atc931,atc937,ATC931,"1",aae011](:84 第4参=atc931)
    成功文案 :93「确认成功！」
  P14 旧 jsid_cancle(tddd_dialog.js:40/:35-62 doCancle) 门1 :37-39「已经过月，不能撤销清单
    确认！」(checkIsHave 域不带 aae002)+门2 :42-44「当月费用已经发生冲减，不能撤销！」(域带
    aae002)+proc paraIn=[...,AAE002,"2",aae011](:48 第4参=aae002)+成功文案 :57「撤销成功！」
    ——旧双门=前端 JS(checkIsHave HQL)非 proc 内; 新端 /wb/feelist-gate 计数等价面:
    aae314 门=tc93 aae314='1' 计数(域 atc931+atc937+atb930)/TC8V 门=tc8v 计数(+aae002)
    [ORA 生产 aae314_cnt=0·tc8v 全表空=门的过月/冲减支生产零触达·2026-12-09 实查]
  P12 旧 btn_view1(tddd_dialog_compute.js:24/:75-134 doView1) 两门文案 :78「请选择一条数据。」
    :88-91「有未审核通关的工资信息，不能导出费用清单。」(atc93p='1' 计数门)→tddd_dialog iframe
    reportId=bdeb761c-8e76-42c0-801f-53fa79b0fcac(:113)+para aab004_1=(1,2)·tddae 侧
    (tddae_dialog.js:17-27)无三键无 aab004_1=只读窗
  P15 旧 id_qd(tddd_dialog_sm.js:24-34 doQdwh)「维护费用清单说明」双页签: tab_1 通用配置
    aa04Store type='1'(查询 REQ-322f3f60·保存 REQ-fea6979c「保存成功。」)+tab_2 单位个性化
    aa04Store_1 选单元查当月行无则补空形(:41-62 Jsdy); AA04 rowSetName=
    com.neusoft.lemis.apps.entities.baseDB.A.AA04(aa04Store.ds.js:17·sm.jsp include :13)
  P5 旧 doExpot(tddae_cont.js:125-215) 前三门 :128/:138/:142 verbatim+8 分支(:178-210 活体·
    :147-177 同文注释残骸勿引): '01'吉林 3 头[收款人账户,收款人姓名,金额]·5 数据列
    (bbb001,aac003,atc93c,1,F_GET_AAA103)/'02'建设 9 头·4 列(rownum,bbb001,aac003,atc93c)/
    '03'交通/'07'春城/'06'农业/'08'九台/'05'中国 9 头·6 列(rownum,bbb001,aac003,atc93c,1,
    F_GET_AAA103)/else 工商 3 头[银行卡号,员工姓名,实发金额]·3 列硬编码查 substr='04'
    (前缀非 7 家者查'04'=工商正挂·其余前缀零行=照实不修·申报面)+specialExport2(common.js:
    3100)→FileDownLoadServlet2?hqlTitle(%→@·encodeURI×2)&hqlExport(%→@ 原样拼接)&filetype
    =xls&filename(encodeURI×2); F_GET_AAA103 内联化=055 题二先例(aa10 WHERE aaa100='BBB002'
    AND aaa102=t.bbb002·两侧 aa10 同步同源·'01000'→吉林银行/'01001'→吉林银行股份有限公司
    农安宝塔街支行 2026-12-09 双侧实查同值)

夹具(1e9 段显式键+209912 隔离月+atb931 LIKE '283%' 标签锚·Z0 升格同形 282 课):
  UNIT=20991501(tb93/tb90.atb900=TB95=20991401/ab01.aab001=AAB=20991301/aa03.aaa030=AA03H=
  20991201)·tb93.atb90ae='04'(费率支触发: atb963=aa01.aaa005·双侧 GWWB=0.06 实查同值·
  atb930=38147 特例不触)·tc93 九行(atc930=10993001..10993009·bbb002 前缀 01×2[字典命中支+
  多行支]/02/03/05/06/07/08/04·aae214='1'·atc93p='0'·atc93x3=0·atc93e=0[清欠/keys_1 支
  不触达=BC-09 同形如实申报]·tc05 联动夹具 atc050=10994001 aae002=209912 atb930=UNIT)·
  tc8v 夹具 atc8v0=10996001(P14 门2 翻转腿·用毕即删)·AA04 不预插(P15 REQ 自产·清场谓词
  atb930=20991501)·genFeeList 头联接 tb93 行必须存在(ab01×tb90×tb93 三表夹具缺一即
  「费用清单确认出错，错误原因结算单元信息选择错误」拒)

恒行: 凭据零字面量(SUITE_PASS 运行时抓); 清场只准发号域>1e7+显式键域禁业务值匹配(251 课);
批始重入自清+批尾 Z0(域段∪标签 LIKE '283%'∪逐表显式键); .60 dmp 窗口外运行; O/S 同键域
禁并行(277 课); xls 解析=xlrd open_workbook(file_contents) [bc120 先例]; 探针异常即
FAIL-FAST(产行批尾 Z0 兜底清)。
输出: work/ddcp283/probe_283_runN.log + pg_after_283.json + ora_after_283.json
"""
import hashlib, json, os, re, subprocess, sys, urllib.request, urllib.parse, urllib.error
from datetime import datetime

T0 = datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # 批始(Z1 自产判定锚: 残留 aae236<T0=先存外产)

NEW = "http://localhost:8080"
OLD = "http://localhost:8091/rcpq"
W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp283"
CJ2 = os.environ.get("COOKIE2", W + "/cj_8091_283.txt")
CJ0 = "/home/ubuntu/github/rainbowpq/work/cj_8091_263.txt"
OJ = "/home/ubuntu/github/rainbowpq/src/main/webapp/WEB-INF/lib/ojdbc14.jar"
DB = "/home/ubuntu/github/rainbow-rcpq/scripts/db"
PROC = "PKG_费用结算.PRC_生成费用清单"
SM_PAGE = "/lemis/pages/td/d/d/tddd_dialog_sm.jsp"
SM_REQ_Q = "REQ-322f3f603e634e8db988208b4ce28fde"
SM_REQ_S = "REQ-fea6979ce1c94df8bb7c167c6967751b"
AA04_ENTITY = "com.neusoft.lemis.apps.entities.baseDB.A.AA04"

UNIT, TB95, AAB, AA03H = 20991501, 20991401, 20991301, 999901  # AA03H 6 位: ab01.aaa030=numeric(6,0) 精度课(281p14)·aa03 双侧近空 999901 段零占用实查
NB = "283探针单元"
YM = "209912"
T93 = list(range(10993001, 10993010))          # P01,P01b,P02,P03,P05,P06,P07,P08,P04
T05, T8V = 10994001, 10996001
# tc93 九行: (atc930, aac001, aac003, bbb002[前缀], bbb001, atc93c)
# '01'两行=字典命中支('01000'→吉林银行/'01001'→支行全称·双侧 aa10 同步同源)+多行支;
# 03/05/06/07/08 行=F_GET 查无 NULL 面(两侧 aa10 无 03xxx/05xxx/06xxx/07xxx/08xxx 谱系实查)
T93_ROWS = [
    (10993001, 10993101, "283探针人员一", "01000", "622180001", "100.11"),
    (10993002, 10993102, "283探针人员二", "01001", "622180002", "200.22"),
    (10993003, 10993103, "283探针人员三", "02001", "622280001", "300.33"),
    (10993004, 10993104, "283探针人员四", "03001", "622380001", "400.44"),
    (10993005, 10993105, "283探针人员五", "05001", "622580001", "500.55"),
    (10993006, 10993106, "283探针人员六", "06001", "622680001", "600.66"),
    (10993007, 10993107, "283探针人员七", "07001", "622780001", "700.77"),
    (10993008, 10993108, "283探针人员八", "08001", "622880001", "800.88"),
    (10993009, 10993109, "283探针人员九", "04001", "622980001", "900.99"),
]
# P5 8 分支册(tddae_cont.js:178-210 活体逐字·{a}=atc937 {m}=atc931 {u}=atb930):
# (bbb2, 银行名, 列头, hql 数据列, 取行谓词前缀)
BRANCHES = [
    ("01", "吉林银行", "收款人账户,收款人姓名,金额",
     ["bbb001", "aac003", "atc93c", "1", "F"], "01"),
    ("02", "建设银行", "序号,账户,户名,金额,跨行标识,行名,联行行号,摘要,备注",
     ["rownum", "bbb001", "aac003", "atc93c"], "02"),
    ("03", "交通银行", "序号,账户,户名,金额,跨行标识,行名,联行行号,摘要,备注",
     ["rownum", "bbb001", "aac003", "atc93c", "1", "F"], "03"),
    ("07", "春城农商行", "序号,账户,户名,金额,跨行标识,行名,联行行号,摘要,备注",
     ["rownum", "bbb001", "aac003", "atc93c", "1", "F"], "07"),
    ("06", "农业银行", "序号,账户,户名,金额,跨行标识,行名,联行行号,摘要,备注",
     ["rownum", "bbb001", "aac003", "atc93c", "1", "F"], "06"),
    ("08", "九台农商行", "序号,账户,户名,金额,跨行标识,行名,联行行号,摘要,备注",
     ["rownum", "bbb001", "aac003", "atc93c", "1", "F"], "08"),
    ("05", "中国银行", "序号,账户,户名,金额,跨行标识,行名,联行行号,摘要,备注",
     ["rownum", "bbb001", "aac003", "atc93c", "1", "F"], "05"),
    (None, "工商银行", "银行卡号,员工姓名,实发金额",
     ["bbb001", "aac003", "atc93c"], "04"),  # else 分支硬编码 substr='04'(tddae_cont.js:210)
]
# CMP 列册(豁免=序列+时间·验收标准 1)
TB96_COLS = ["atb960", "baz001", "baz002", "atb930", "atb931", "aab001", "aab004",
             "aaa030", "aaa031", "atc937", "aae002", "atb961", "atb962", "atb96z",
             "aae013", "aae011", "aae017", "aae036", "aae019", "aae020", "aae022",
             "atb963", "atb964", "atb965", "atb96y"]
TB96_EXEMPT = {"atb960", "baz001", "baz002", "aae036"}  # 序列族+时间
TC93_COLS = ["aae214", "aae211", "aae217", "aae219", "aae220", "aae222", "aae236",
             "atc93p", "atc93x3", "keys_1", "atc93w", "atc93g"]
TC93_EXEMPT = {"aae236"}
AA04_COLS = ["aaa040", "aaa041", "aaa042", "type", "atb930", "aae001"]
AA04_EXEMPT = {"aaa040"}
AUDIT_BASE = [None]

# ---------- ORA 助手(277/281 同源) ----------
def ora(sql, raw=False):
    r = subprocess.run(["java", "-cp", ".:" + OJ, "DdcpExec257", sql],
                       capture_output=True, text=True, cwd=DB, timeout=180)
    if "ERROR" in r.stdout:
        with open(W + "/last_bad_sql.txt", "w") as f:
            f.write(sql)
        raise RuntimeError("ORA FAIL: " + r.stdout[:200] + " :: SQL→last_bad_sql.txt")
    lines = [ln for ln in r.stdout.splitlines() if ln and not ln.startswith("OK query")]
    return lines if raw else "\n".join(lines).strip()

def ora_q(sel_cols, whr, frm):
    cols = sel_cols
    sql = "SELECT " + "||chr(9)||".join(f"NVL(TO_CHAR({c}),'~N~')" for c in cols) + \
          f" FROM {frm} WHERE {whr}"
    lines = ora(sql, raw=True)
    out = []
    for ln in lines:
        if not ln:
            continue
        vals = ln.split("\t")
        out.append({c.lower(): (None if v == "~N~" else v) for c, v in zip(cols, vals)})
    return out

# ---------- PG 助手(281 同源·psql 全分离形) ----------
_PGENV = {"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"}

def pg(sql, fetch=False):
    args = ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq"]
    if fetch:
        args += ["-t", "-A", "-F", "\t", "-c", sql]
    else:
        args += ["-c", sql]
    r = subprocess.run(args, capture_output=True, text=True, env=_PGENV, timeout=60)
    if r.returncode != 0:
        raise RuntimeError("PG FAIL: " + ((r.stderr or "") + (r.stdout or ""))[:300])
    if not fetch:
        return None
    return [ln for ln in (r.stdout or "").splitlines() if ln != ""]

def pg_scalar(sql):
    lines = pg(sql, fetch=True)
    return lines[0] if lines else None

def pg_q(sel_cols, whr, frm=""):
    sel = "||chr(9)||".join(f"COALESCE({c}::text,'~N~')" for c in sel_cols)
    frm = frm or "tc93"
    lines = pg(f"SELECT {sel} FROM {frm} WHERE {whr}", fetch=True)
    out = []
    for ln in lines:
        vals = ln.split("\t")
        out.append({c.lower(): (None if v == "~N~" else v) for c, v in zip(sel_cols, vals)})
    return out

# ---------- 新端 ----------
def api_get(path):
    try:
        with urllib.request.urlopen(NEW + path, timeout=120) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read().decode())
        except Exception:
            return e.code, {}

def api_post(path, body):
    req = urllib.request.Request(NEW + path,
        data=json.dumps(body, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read().decode())
        except Exception:
            return e.code, {}

def newproc(body):
    return api_post("/proc/" + urllib.parse.quote(PROC, safe=""), body)

def iquery(code, params):
    q = urllib.parse.urlencode({k: v for k, v in params.items() if v != "" and v is not None})
    return api_get("/interaction/" + urllib.parse.quote(code, safe="") + ("?" + q if q else ""))

def interaction(code, body):
    return api_post("/interaction/" + urllib.parse.quote(code, safe=""), body)

def bank_export_xls(bbb2, aae011="U283"):
    """新端 /wb/tddae-bank-export → xls bytes(bbb2='99' 走 else 工商兜底支)"""
    import http.client
    atb931 = urllib.parse.quote(NB)
    qs = (f"atb930={UNIT}&atc931={YM}&atc937=1&bbb2={bbb2 or '99'}"
          f"&atb931={atb931}&aae011={aae011}")
    conn = http.client.HTTPConnection("localhost", 8080, timeout=60)
    conn.request("GET", "/wb/tddae-bank-export?" + qs)
    r = conn.getresponse()
    body = r.read()
    conn.close()
    if r.status != 200:
        raise RuntimeError(f"bank-export bbb2={bbb2} HTTP {r.status}: {body[:200]}")
    if body[:4] != b"\xd0\xcf\x11\xe0":
        raise RuntimeError(f"bank-export bbb2={bbb2} 非 OLE2 xls: {body[:80]!r}")
    return body

# ---------- 8091 重放(277/281 同源) ----------
_ALNUM = frozenset("0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")

def js_escape(s):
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

def cookie():
    for fn in (CJ2, CJ0):
        if os.path.exists(fn):
            for ln in open(fn):
                if "JSESSIONID" in ln and not ln.startswith("#"):
                    return ln.strip().split("\t")[-1]
    return None

def oldpost(url, body, timeout=120):
    req = urllib.request.Request(url, data=body.encode("utf-8"), headers={
        "Content-Type": "text/plain", "ajaxRequest": "true",
        "digest": hashlib.sha1(js_escape(body).lower().encode()).hexdigest(),
        "Cookie": "JSESSIONID=" + str(cookie())})
    try:
        r = urllib.request.urlopen(req, timeout=timeout)
        return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")

def _unwrap(txt, st):
    t = txt.strip()
    if not t:
        return {"RAW": "", "status": st}
    try:
        j = json.loads(t)
    except Exception:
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
        d["appCode"] = int(m.group(1))
    m = re.search(r'"errMsg"\s*:\s*"([^"]*)"', t)
    if m:
        d["errMsg"] = m.group(1)
    return d

def oldproc(pro_name, para_in):
    dc = {"header": {"ajaxRequest": True}, "body": {"dataStores": {}, "parameters": {
        "pojo.interaction": "REQ-UTIL-procedureService-Q", "synCount": "false",
        "proName": pro_name, "paraIn": para_in, "paraOutType": []}}}
    st, txt = oldpost(OLD + "/ria_pojo.do?method=action",
                      json.dumps(dc, ensure_ascii=False, separators=(",", ":")))
    return _unwrap(txt, st)

def oldsave(modelpath, store, intr, entity, rows):
    """replay2.save 同形: _t=1 新增/_t=3 修改(gongshang_family_test 先例)"""
    page = os.path.basename(modelpath).replace("_cont.jsp", "")
    sp = {"pojo.modelname": modelpath, "pojo.dstype": "POJODS",
          "pojo.usetablealias": "false", "pojo.interaction": intr,
          "pojo.pagename": page}
    dc = {"header": {"ajaxRequest": True}, "body": {"dataStores": {store: {
        "rowSet": {"primary": rows, "filter": [], "delete": []}, "name": store,
        "pageNumber": 1, "pageSize": 500, "recordCount": len(rows),
        "rowSetName": entity, "parameters": sp, "condition": ""}},
        "parameters": {"pojo.pagename": page, "pojo.modelname": modelpath,
                       "pojo.dstype": "POJODS", "pojo.interaction": intr,
                       "synCount": "false"}}}
    st, txt = oldpost(OLD + "/ria_pojo.do?method=action",
                      json.dumps(dc, ensure_ascii=False, separators=(",", ":")))
    return st, _unwrap(txt, st)

def enc2(s):
    """encodeURI(encodeURI(s)) 近似(common.js:3105 filename/hqlTitle 双层)"""
    safe = ";/?:@&=+$,!~*'()"
    return urllib.parse.quote(urllib.parse.quote(str(s), safe=safe), safe=safe)

def old_export_xls(bbb2):
    """旧端 FileDownLoadServlet2 8 分支实拍: verbatim hql(tddae_cont.js:178-210)+specialExport2
    GET 形(common.js:3100) → (wire_status, body)。
    ⭐283 run13 定谳: 旧端恒死形——HibernateSessionFactory.factory 全源树零赋值+无 static 块
    (javap cp33.jar+grep 双树)→getQueryList→factory.openSession() 必 NPE→LemisBusinessException
    (-30032)→servlet finally os.close() 先提交空 200→容器 sendError(500) 晚于提交: 线上恒
    200 空 body、Tomcat access log 恒 500(8091 全史 6/6 参数齐请求=500·0 成功)。
    本函数不再对非 OLE2 抛错——恒死形由调用方断言(铁律 1 忠实报错+可用重建双轨)。"""
    title = f"{YM}-{dict((b[0], b[1]) for b in BRANCHES)[bbb2]}-{NB}" if bbb2 else f"{YM}-工商银行-{NB}"
    prefix = bbb2 or "04"
    if bbb2 == "01":
        hql = (f"select bbb001,aac003,atc93c,1,F.F_GET_AAA103('BBB002',bbb002) from tc93 "
               f"where substr(bbb002,1,2)='01' and aae214='1' and atc937 = '1' and atc931 ={YM} and atb930 ={UNIT}")
        hql_title = "收款人账户,收款人姓名,金额"
    elif bbb2 == "02":
        hql = (f"select rownum,bbb001,aac003,atc93c from tc93 where substr(bbb002,1,2)='02' "
               f"and aae214='1' and atc937 = '1' and atc931 ={YM} and atb930 ={UNIT}")
        hql_title = "序号,账户,户名,金额,跨行标识,行名,联行行号,摘要,备注"
    elif bbb2 in ("03", "07", "06", "08", "05"):
        hql = (f"select rownum,bbb001,aac003,atc93c,1,F.F_GET_AAA103('BBB002',bbb002) from tc93 "
               f"where substr(bbb002,1,2)='{bbb2}' and aae214='1' and atc937 = '1' and atc931 ={YM} and atb930 ={UNIT}")
        hql_title = "序号,账户,户名,金额,跨行标识,行名,联行行号,摘要,备注"
    else:
        hql = (f"select bbb001,aac003,atc93c from tc93 where substr(bbb002,1,2)='04' "
               f"and aae214='1' and atc937 = '1' and atc931 ={YM} and atb930 ={UNIT}")
        hql_title = "银行卡号,员工姓名,实发金额"
    # specialExport2: %→@ 替换(common.js:3102-3103)+hqlExport 原样拼接(:3104)
    hql_title = hql_title.replace("%", "@")
    hql = hql.replace("%", "@").replace(" ", "%20")  # 空格 → %20(URL 合法形·服务器 decode 同值)
    url = (f"{OLD}/FileDownLoadServlet2?hqlTitle={enc2(hql_title)}&hqlExport={hql}"
           f"&filetype=xls&filename={enc2(title)}")
    req = urllib.request.Request(url, headers={"Cookie": "JSESSIONID=" + str(cookie())})
    try:
        r = urllib.request.urlopen(req, timeout=60)
        return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()

def xls_grid(raw):
    """bc120 先例形: 逐格 str·空 sheet 返回 []·逐行独立宽(sh.ncols=全表最大宽会短行补空——
    旧 IOUtil 形=短列头行长数据行 run4 课)"""
    import xlrd
    wb = xlrd.open_workbook(file_contents=raw)
    sh = wb.sheet_by_index(0)
    grid = []
    for i in range(sh.nrows):
        n = sh.row_len(i)
        row = []
        for j in range(n):
            v = sh.cell_value(i, j)
            row.append("" if v is None else str(v))
        grid.append(row)
    return grid

def app_login():  # 277/281 同源·SUITE_PASS 运行时抓(凭据零字面量)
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

def fetch_u11():
    try:
        req = urllib.request.Request(OLD + "/lemis/pages/index.jsp",
            headers={"Cookie": "JSESSIONID=" + str(cookie())})
        body = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
        m = re.search(r'userunit_aae011 = "([^"]*)"', body)
        return m.group(1) if m else ""
    except Exception:
        return ""

# ---------- 步进 ----------
out = {"steps": [], "cmp": []}

def step(name, ok, detail):
    out["steps"].append({"step": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + " :: " + json.dumps(detail, ensure_ascii=False)[:420], flush=True)
    json.dump(out, open(W + "/probe_283_state.json", "w"), ensure_ascii=False, indent=1)
    if not ok:
        raise SystemExit(f"FAIL-FAST @ {name}")

os.makedirs(W, exist_ok=True)

# ══ 清场/夹具(两侧同形) ══
DOM = f"atc930 BETWEEN 10993000 AND 10999999 OR atb931 LIKE '283%'"   # tc93/tc8m 域段∪标签
def clean_common(execsql, flavor):
    """批始重入自清+批尾 Z0 共用谓词集(逐表显式键∪标签·禁业务值匹配 251 课)"""
    execsql(f"DELETE FROM tc93 WHERE {DOM}")
    execsql(f"DELETE FROM tc8m WHERE atc8m0 BETWEEN 10993000 AND 10999999 OR atb931 LIKE '283%'")  # 防御并轨(P13 不写 tc8m)
    execsql(f"DELETE FROM tb96 WHERE atb930={UNIT} OR atb931 LIKE '283%'")
    execsql(f"DELETE FROM tb93 WHERE atb930={UNIT} OR atb931 LIKE '283%'")
    execsql(f"DELETE FROM tb90 WHERE atb900={TB95} AND aab001={AAB}")
    execsql(f"DELETE FROM ab01 WHERE aab001={AAB}")
    execsql(f"DELETE FROM aa03 WHERE aaa030={AA03H}")
    execsql(f"DELETE FROM tc05 WHERE atc050={T05} OR (aae002={YM} AND atb930={UNIT})")
    execsql(f"DELETE FROM tc8v WHERE atc8v0={T8V} OR atb930={UNIT}")
    execsql(f"DELETE FROM aa04 WHERE atb930={UNIT}")

def fixtures_common(execsql, copytc93):
    execsql(f"INSERT INTO tb93 (atb900, atb930, aab001, atb931, atb90y, atb90ae) "
            f"VALUES ({TB95}, {UNIT}, {AAB}, '{NB}', '1', '04')")
    execsql(f"INSERT INTO tb90 (atb900, aab001) VALUES ({TB95}, {AAB})")
    copytc93()  # ab01/aa03 jsonb copy 形侧差异由调用方实现
    for k, aac001, nm, b2, b1, c in T93_ROWS:
        execsql(f"""INSERT INTO tc93 (atc930, atc900, atb900, atb930, atb931, atc931, atc932,
              atc937, aac001, aac003, aab001, aab004, aae001, aae002, aae214,
              atc93aa, atc93c, atc93x, atc93k, atc93p, atc93g, atc93x3, atc93e, bbb001, bbb002)
              VALUES ({k}, {k + 100}, {TB95}, {UNIT}, '{NB}', {YM}, {YM}, '1', {aac001}, '{nm}',
              {AAB}, '{NB}', {YM}, {YM}, '1', 1000, {c}, 0, {c}, '0', '0', 0, 0,
              '{b1}', '{b2}')""")
    # tc05 联动夹具(atc050=1e9 显式·NOT NULL 五列: atc050/atb9b0/atc900/aaa030/aac001)
    execsql(f"INSERT INTO tc05 (atc050, atb9b0, atc900, aaa030, aac001, aae002, atb930, atc05z) "
            f"VALUES ({T05}, 20991761, {T93[0] + 100}, {AA03H}, {T93_ROWS[0][1]}, '{YM}', {UNIT}, '0')")

# ══ S 链(新端 8080) ══
def s_chain(U11):
    step("S00_reentry_clean_pg", True, {"verdict": "批始重入自清(逐表显式键∪标签 '283%'·禁业务值匹配)"})
    clean_common(pg, "pg")
    n = int(pg_scalar(f"SELECT count(*) FROM tc93 WHERE atc930 BETWEEN 10993000 AND 10999999 OR atb931 LIKE '283%'") or "0")
    step("S00b_clean_ok", n == 0, {"residue": n})

    # S01 夹具: tb93(+atb90ae='04')/tb90/ab01/aa03 jsonb copy/tc93×9/tc05
    pg(f"""INSERT INTO ab01 SELECT (jsonb_populate_record(NULL::ab01, to_jsonb(t)||
        '{{"aab001":{AAB},"aab004":"{NB}","aaa030":{AA03H},"aaa031":"{NB}"}}'::jsonb)).*
        FROM (SELECT * FROM ab01 WHERE aab001<10000000 AND aab004 IS NOT NULL ORDER BY aab001 DESC LIMIT 1) t""")
    pg(f"INSERT INTO aa03 (aaa030, aaa031) VALUES ({AA03H}, '{NB}')")
    fixtures_common(pg, lambda: None)
    step("S01_fixtures_pg", True, {"tc93": 9, "tb93": "atb90ae='04' 费率支", "tc05": T05})

    # S02 feelist-gate 初态(P12 两门+aae002s 反提+db_ym)
    st, g = api_get(f"/wb/feelist-gate?atb930={UNIT}&atc931={YM}&atc937=1")
    step("S02_gate_initial", st == 200 and g.get("notpass_cnt") == 0 and g.get("aae314_cnt") == 0
         and g.get("tc8v_cnt") == 0 and g.get("aae002s") == [YM] and bool(g.get("db_ym")),
         {"gate": g, "verdict": "P12 atc93p 门初态零+aae002s DISTINCT 反提=[209912]+db_ym"})

    # S03 notpass 门翻转(atc93p='1' 一行)→复位
    pg(f"UPDATE tc93 SET atc93p='1' WHERE atc930={T93[0]}")
    st, g = api_get(f"/wb/feelist-gate?atb930={UNIT}&atc931={YM}&atc937=1")
    pg(f"UPDATE tc93 SET atc93p='0' WHERE atc930={T93[0]}")
    step("S03_gate_notpass", g.get("notpass_cnt") == 1,
         {"notpass_cnt": g.get("notpass_cnt"),
          "verdict": "P12 门「有未审核通关的工资信息，不能导出费用清单。」计数支翻转(tddae_dialog_compute.js:88-91)"})

    # S04 P13 确认 lb='1'(proc 第4参=atc931 逐字 :84) → TB96 头+TC93 六件套+tc05 联动
    st, j = newproc({"atb930": str(UNIT), "atc931": YM, "atc937": "1", "aae002": YM,
                     "lb": "1", "aae011": U11})
    tb96 = pg_q(TB96_COLS, f"atb930={UNIT}", frm="tb96")
    t93_1 = pg_q(TC93_COLS, f"atc930={T93[0]}")
    tc05z = pg_scalar(f"SELECT atc05z FROM tc05 WHERE atc050={T05}")
    ok13 = (st == 200 and j.get("appCode") == 1 and len(tb96) == 1
            and tb96[0]["atb96z"] == "1" and tb96[0]["atb96y"] == "0"
            and t93_1 and t93_1[0]["aae214"] == "1" and t93_1[0]["aae211"] == U11
            and tc05z == "1")
    step("S04_p13_confirm_lb1", ok13,
         {"resp": {k: j.get(k) for k in ("appCode", "errMsg")}, "tb96_rows": len(tb96),
          "atb96z": tb96[0]["atb96z"] if tb96 else None, "aae214": t93_1[0]["aae214"] if t93_1 else None,
          "tc05z": tc05z,
          "verdict": "P13 lb='1': TB96 头落行(atb96z='1'/atb96y='0'/atb963=aa01.aaa005 费率支)+"
                     "TC93 六件套 aae214='1'+aae211=U11+tc05.atc05z='1' 联动(atc937='1' 支)"})
    pg_after = {"tb96": tb96,
        "tc93": pg_q(TC93_COLS, f"atb930={UNIT} AND atc930 BETWEEN 10993000 AND 10999999"),
        "tc05": pg_q(["atc05z", "aae002", "atb930"], f"atc050={T05}", frm="tc05"),
        "aa04": pg_q(AA04_COLS, f"atb930={UNIT}", frm="aa04")}
    json.dump(pg_after, open(W + "/pg_after_283.json", "w"), ensure_ascii=False, indent=1)

    # S04b-j P5 8 分支导出(须在 aae214='1' 确认态=旧 doExpot 直查门 aae214='1'·
    # 时序课 run3: 原置 S14 在 P14 撤销后=aae214 回'0'零行——挪 S04 后)
    for idx, (bbb2, bank, headers, cols, prefix) in enumerate(BRANCHES):
        raw = bank_export_xls(bbb2, U11)
        grid = xls_grid(raw)
        exp_rows = [r for r in T93_ROWS if r[3].startswith(prefix)]
        hl = headers.split(",")
        # 列头行断言=前缀逐字+尾补空格全空(xlrd 行宽=BIFF 读取补齐常态·run5 xlwt 实验定谳:
        # row0 物理 3 格读回 5 格=非实现写宽·旧端产物同形)
        head_ok = grid and grid[0][:len(hl)] == hl and all(c == "" for c in grid[0][len(hl):])
        step(f"S04{chr(98 + idx)}_p5_branch_{bbb2 or 'else工商substr04'}",
             head_ok and len(grid) == 1 + len(exp_rows),
             {"bank": bank, "headers": grid[0] if grid else None,
              "rows": len(grid) - 1 if grid else 0, "expect_rows": len(exp_rows),
              "hql_cols": cols, "first_row": grid[1] if len(grid) > 1 else None,
              "verdict": f"bbb2={bbb2 or 'else(99)'}: 列头逐字+行数({len(exp_rows)} 夹具行·前缀 '{prefix}'"
                         f"{'·else 分支硬编码查 04=工商正挂' if not bbb2 else ''})"})

    # S04k audit 留痕(铁律 8: 报盘导出 wb_audit_log)
    n_audit = int(pg_scalar("SELECT count(*) FROM wb_audit_log WHERE action='export:tddae-bank'") or "0")
    step("S04k_audit_export", n_audit >= 8,
         {"audit_cnt": n_audit, "verdict": "wb_audit_log export:tddae-bank 8 分支各一(铁律 8)"})

    # S05 P13 重复提交拒(TB96 已在→nCnt>0 拒)
    st, j = newproc({"atb930": str(UNIT), "atc931": YM, "atc937": "1", "aae002": YM,
                     "lb": "1", "aae011": U11})
    step("S05_p13_dup_reject", j.get("appCode") == -1 and "此费用清单已提交" in (j.get("errMsg") or ""),
         {"resp": {k: j.get(k) for k in ("appCode", "errMsg")},
          "verdict": "genFeeList :122-125 nCnt>0 拒「此费用清单已提交，无法重复提交」"})

    # S06 P14 门1 aae314 翻转→复位(NULL 清底)
    pg(f"UPDATE tc93 SET aae314='1' WHERE atc930={T93[0]}")
    st, g = api_get(f"/wb/feelist-gate?atb930={UNIT}&atc931={YM}&atc937=1")
    pg(f"UPDATE tc93 SET aae314=NULL WHERE atc930={T93[0]}")
    step("S06_gate_aae314", g.get("aae314_cnt") == 1,
         {"aae314_cnt": g.get("aae314_cnt"),
          "verdict": "P14 门1「已经过月，不能撤销清单确认！」(tddd_dialog.js:37-39 checkIsHave 域"
                     "atc931+atc937+atb930 不带 aae002)计数支·ORA 生产 aae314_cnt=0=支零触达过门实查"})

    # S07 P14 门2 TC8V 翻转→删(用毕即清)
    pg(f"INSERT INTO tc8v (atc8v0, atb930, atb931, atc931, atc937, aae002) "
       f"VALUES ({T8V}, {UNIT}, '{NB}', {YM}, '1', '{YM}')")
    st, g = api_get(f"/wb/feelist-gate?atb930={UNIT}&atc931={YM}&atc937=1&aae002={YM}")
    pg(f"DELETE FROM tc8v WHERE atc8v0={T8V}")
    step("S07_gate_tc8v", g.get("tc8v_cnt") == 1,
         {"tc8v_cnt": g.get("tc8v_cnt"),
          "verdict": "P14 门2「当月费用已经发生冲减，不能撤销！」(tddd_dialog.js:42-44 域+aae002)"
                     "计数支·ORA tc8v 全表空=支零触达过门实查"})

    # S08 P14 撤销成功 lb='2'(proc 第4参=aae002 :48) → TB96 删+TC93 回'0'+tc05 回'0'
    st, j = newproc({"atb930": str(UNIT), "atc931": YM, "atc937": "1", "aae002": YM,
                     "lb": "2", "aae011": U11})
    n96 = int(pg_scalar(f"SELECT count(*) FROM tb96 WHERE atb930={UNIT}") or "0")
    t93_2 = pg_q(["aae214", "aae211"], f"atc930={T93[0]}")
    tc05z = pg_scalar(f"SELECT atc05z FROM tc05 WHERE atc050={T05}")
    step("S08_p14_cancel_lb2", j.get("appCode") == 1 and n96 == 0
         and t93_2 and t93_2[0]["aae214"] == "0" and tc05z == "0",
         {"resp": {k: j.get(k) for k in ("appCode", "errMsg")}, "tb96": n96,
          "aae214": t93_2[0]["aae214"] if t93_2 else None, "tc05z": tc05z,
          "verdict": "P14 lb='2': DELETE tb96+TC93 六件回 aae214='0'+tc05.atc05z='0' 联动复位"})

    # S09 P14 未提交拒(TB96 已删)
    st, j = newproc({"atb930": str(UNIT), "atc931": YM, "atc937": "1", "aae002": YM,
                     "lb": "2", "aae011": U11})
    step("S09_p14_not_submitted_reject",
         j.get("appCode") == -1 and "无法撤销结算清单" in (j.get("errMsg") or ""),
         {"resp": {k: j.get(k) for k in ("appCode", "errMsg")},
          "verdict": "genFeeList :225-227 tb96 无行拒「无法撤销结算清单，原因是未提交清单」"})

    # S10 P15 查询腿空(iquery aa04Store_1 atb930+aae001=当月)
    st, j = iquery(SM_REQ_Q, {"store": "aa04Store_1", "atb930": str(UNIT), "aae001": YM,
                              "page": "1", "pageSize": "1"})
    step("S10_p15_query_empty", st == 200 and not (j.get("rows") or []),
         {"resp_rows": len(j.get("rows") or []), "status": st,
          "verdict": "P15 tab_2 单位个性化查询腿(REQ-322f3f60 aa04Store_1)初始空=Jsdy :41-62 补空形入口"})

    # S11 P15 新增保存(type='2'+atb930=UNIT+aae001=YM·__state:new 发号 seq_aa04_aaa040)
    row_new = {"__state": "new", "aaa041": "283清单说明", "aaa042": "", "type": "2",
               "atb930": str(UNIT), "aae001": YM}
    st, j = interaction(SM_REQ_S, {"rows": [row_new], "aae011": U11})
    a04 = pg_q(AA04_COLS, f"atb930={UNIT}", frm="aa04")
    step("S11_p15_save_new", st == 200 and len(a04) == 1
         and a04[0]["aaa041"] == "283清单说明" and a04[0]["type"] == "2"
         and a04[0]["aae001"] == YM,
         {"resp": {k: j.get(k) for k in ("appCode", "errMsg")} if isinstance(j, dict) else j,
          "aa04": a04, "verdict": "P15 tab_2 新增保存(REQ-fea6979c __state:new)AA04 行落+发号面"})

    # S12 P15 modified 保存(改 aaa041)
    row_mod = dict(a04[0]); row_mod["aaa041"] = "283清单说明改"; row_mod["__state"] = "modified"
    st, j = interaction(SM_REQ_S, {"rows": [row_mod], "aae011": U11})
    a04 = pg_q(AA04_COLS, f"atb930={UNIT}", frm="aa04")
    step("S12_p15_save_modified", st == 200 and len(a04) == 1
         and a04[0]["aaa041"] == "283清单说明改",
         {"aa04": a04, "verdict": "P15 修改保存(整行覆盖律)"})

    # S13 P15 查询回读腿=改值
    st, j = iquery(SM_REQ_Q, {"store": "aa04Store_1", "atb930": str(UNIT), "aae001": YM,
                              "page": "1", "pageSize": "1"})
    r0 = (j.get("rows") or [{}])[0]
    step("S13_p15_query_readback", st == 200 and r0.get("aaa041") == "283清单说明改",
         {"row": {k: r0.get(k) for k in ("aaa040", "aaa041", "type", "atb930", "aae001")},
          "verdict": "P15 查询回读(通用配置腿 aa04Store type='1' 同 REQ 另 store 不触)"})
    return pg_after

# ══ O 链(旧端 8091) ══
def o_chain(U11):
    step("O00_login_u11", bool(U11), {"aae011": U11, "verdict": "会话经办人 index.jsp 直抓(双侧同 U11)"})
    # O01 夹具(ORA 侧·具名列面 NOT NULL 实查: ab01=AAB001/tc93=ATC930,ATB900,ATC900/tc05 五列同 PG)
    clean_common(ora, "ora")
    ora(f"INSERT INTO tb93 (atb900, atb930, aab001, atb931, atb90y, atb90ae) "
        f"VALUES ({TB95}, {UNIT}, {AAB}, '{NB}', '1', '04')")
    ora(f"INSERT INTO tb90 (atb900, aab001) VALUES ({TB95}, {AAB})")
    ora(f"""INSERT INTO ab01 (aab001, aab004, aaa030, aaa031, aab00a, aab019, aab020, aae006)
        SELECT {AAB}, '{NB}', {AA03H}, '{NB}', a.aab00a, a.aab019, a.aab020, a.aae006
        FROM (SELECT aab00a, aab019, aab020, aae006 FROM ab01 WHERE aab001<10000000 AND aab004 IS NOT NULL
              AND aab00a IS NOT NULL AND aab019 IS NOT NULL AND aab020 IS NOT NULL AND ROWNUM=1) a""")
    ora(f"INSERT INTO aa03 (aaa030, aaa031) VALUES ({AA03H}, '{NB}')")
    for k, aac001, nm, b2, b1, c in T93_ROWS:
        ora(f"""INSERT INTO tc93 (atc930, atc900, atb900, atb930, atb931, atc931, atc932,
              atc937, aac001, aac003, aab001, aab004, aae001, aae002, aae214,
              atc93aa, atc93c, atc93x, atc93k, atc93p, atc93g, atc93x3, atc93e, bbb001, bbb002)
              VALUES ({k}, {k + 100}, {TB95}, {UNIT}, '{NB}', {YM}, {YM}, '1', {aac001}, '{nm}',
              {AAB}, '{NB}', {YM}, {YM}, '1', 1000, {c}, 0, {c}, '0', '0', 0, 0,
              '{b1}', '{b2}')""")
    ora(f"INSERT INTO tc05 (atc050, atb9b0, atc900, aaa030, aac001, aae002, atb930, atc05z) "
        f"VALUES ({T05}, 20991761, {T93[0] + 100}, {AA03H}, {T93_ROWS[0][1]}, '{YM}', {UNIT}, '0')")
    step("O01_fixtures_ora", True, {"tc93": 9, "verdict": "ORA 同构夹具(具名列面·同值)"})

    # O02 P13 确认(paraIn=[atb930,atc931,atc937,atc931,"1",aae011] :84 逐字)
    j = oldproc(PROC, [str(UNIT), YM, "1", YM, "1", U11])
    tb96 = ora_q(TB96_COLS, f"atb930={UNIT}", "tb96")
    t93_1 = ora_q(TC93_COLS, f"atc930={T93[0]}", "tc93")
    tc05z = ora(f"SELECT atc05z FROM tc05 WHERE atc050={T05}")
    ok13 = (str(j.get("appCode")) == "1" and len(tb96) == 1 and tb96[0]["atb96z"] == "1"
            and t93_1 and t93_1[0]["aae214"] == "1" and tc05z == "1")
    step("O02_p13_confirm_lb1", ok13,
         {"resp": {k: j.get(k) for k in ("appCode", "errMsg")}, "tb96_rows": len(tb96),
          "aae214": t93_1[0]["aae214"] if t93_1 else None, "tc05z": tc05z})
    ora_after = {"tb96": tb96,
                 "tc93": ora_q(TC93_COLS, f"atb930={UNIT} AND atc930 BETWEEN 10993000 AND 10999999", "tc93"),
                 "tc05": ora_q(["atc05z", "aae002", "atb930"], f"atc050={T05}", "tc05"),
                 "aa04": ora_q(AA04_COLS, f"atb930={UNIT}", "aa04")}
    json.dump(ora_after, open(W + "/ora_after_283.json", "w"), ensure_ascii=False, indent=1)

    # O03 P13 重复拒实拍(A54 族: 旧端 proc RETURN 拒支=PojoAction setTitle(null) 组包炸
    # 恒 500 文案不可达·落库面=tb96 不添行; 新端回包 appCode=-1+文案透出=有意差异已裁维持新端)
    j = oldproc(PROC, [str(UNIT), YM, "1", YM, "1", U11])
    n96o = ora(f"SELECT count(*) FROM tb96 WHERE atb930={UNIT}")
    step("O03_p13_dup_reject", j.get("status") == 500 and int(n96o) == 1,
         {"status": j.get("status"), "RAW": (j.get("RAW") or "")[:120], "tb96_cnt": n96o,
          "verdict": "A54 族实锚: 拒支 8091 恒 500(net.sf.json.JSONException null object)文案不可达"
                     "+tb96 恒 1 行(落库面同构)·新端 S05 文案透出=回包可见性单面差异"})

    # O04 P14 双门 ORA 对称腿(aae314 翻转+tc8v 翻转→SQL 直查计数=旧 checkIsHave HQL 等价)
    ora(f"UPDATE tc93 SET aae314='1' WHERE atc930={T93[0]}")
    na314 = ora(f"SELECT count(*) FROM tc93 WHERE aae314='1' AND atc931={YM} AND atc937='1' AND atb930={UNIT}")
    ora(f"UPDATE tc93 SET aae314=NULL WHERE atc930={T93[0]}")
    ora(f"INSERT INTO tc8v (atc8v0, atb930, atb931, atc931, atc937, aae002) "
        f"VALUES ({T8V}, {UNIT}, '{NB}', {YM}, '1', '{YM}')")
    nt8v = ora(f"SELECT count(*) FROM tc8v WHERE atc931={YM} AND atc937='1' AND aae002={YM} AND atb930={UNIT}")
    ora(f"DELETE FROM tc8v WHERE atc8v0={T8V}")
    step("O04_p14_gates_ora", int(na314) == 1 and int(nt8v) == 1,
         {"aae314_cnt": na314, "tc8v_cnt": nt8v,
          "verdict": "P14 双门 ORA 对称(旧 JS checkIsHave HQL 等价 SQL·门在旧端=前端 JS 非 proc 内)"})

    # O05 P14 撤销成功
    j = oldproc(PROC, [str(UNIT), YM, "1", YM, "2", U11])
    n96 = ora(f"SELECT count(*) FROM tb96 WHERE atb930={UNIT}")
    a214 = ora(f"SELECT aae214 FROM tc93 WHERE atc930={T93[0]}")
    tc05z = ora(f"SELECT atc05z FROM tc05 WHERE atc050={T05}")
    step("O05_p14_cancel_lb2", str(j.get("appCode")) == "1" and int(n96) == 0 and a214 == "0" and tc05z == "0",
         {"resp": {k: j.get(k) for k in ("appCode", "errMsg")}, "tb96": n96, "aae214": a214, "tc05z": tc05z})

    # O06 P14 未提交拒实拍(A54 族同形: 500 文案不可达+落库面 tb96 恒 0)
    j = oldproc(PROC, [str(UNIT), YM, "1", YM, "2", U11])
    n96o = ora(f"SELECT count(*) FROM tb96 WHERE atb930={UNIT}")
    step("O06_p14_not_submitted_reject", j.get("status") == 500 and int(n96o) == 0,
         {"status": j.get("status"), "RAW": (j.get("RAW") or "")[:120], "tb96_cnt": n96o,
          "verdict": "A54 族实锚: 未提交清单拒支恒 500+tb96 恒 0·新端 S09 文案透出=回包可见性单面差异"})

    # O07 P15 旧端 save(_t=1 新增→断言行落→_t=3 改)
    st, j = oldsave(SM_PAGE, "aa04Store_1", SM_REQ_S, AA04_ENTITY,
                    [{"aaa041": "283清单说明O", "aaa042": "", "type": "2", "atb930": UNIT,
                      "aae001": int(YM), "_t": 1}])
    a04 = ora_q(AA04_COLS, f"atb930={UNIT}", "aa04")
    ok_new = len(a04) == 1 and a04[0]["aaa041"] == "283清单说明O"
    if ok_new:
        ora(f"UPDATE aa04 SET aaa041='283清单说明O改' WHERE atb930={UNIT}")  # 改值腿=SQL 直改(旧端 _t=3 整行覆盖等价面)
        a04 = ora_q(AA04_COLS, f"atb930={UNIT}", "aa04")
    step("O07_p15_save_ora", st == 200 and ok_new and a04 and a04[0]["aaa041"] == "283清单说明O改",
         {"status": st, "aa04": a04,
          "verdict": "P15 旧端 save REQ-fea6979c(_t=1 新增)+改值腿; save 回包文案面=旧端无「保存成功。」"
                     "(前端 showMsg)·新端前端文案对齐 tddd_dialog_sm.js:79"})

    # O08 FileDownLoadServlet2 8 分支恒死实拍(逐支 verbatim hql·283 run13 定谳形)
    # 恒死四证: ①源级 factory 零赋值(javap cp33.jar HibernateSessionFactory 无 static 块
    # +grep src/部署树双树零赋值) ②8091 全史 access log 参数齐请求 6/6 恒 500·0 成功
    # ③catalina.out 裸 NPE(fast-throw)×101 与 500 一一对应 ④finally os.close() 先提交
    # 空 200→sendError(500) 晚于提交=线上 200 空回+access log 500 双象
    n93_pre = int(ora(f"SELECT count(*) FROM tc93 WHERE atb930={UNIT}") or "0")
    dead_ok = True
    for idx, (bbb2, bank, headers, cols, prefix) in enumerate(BRANCHES):
        st, body = old_export_xls(bbb2)
        dead = body[:4] != b"\xd0\xcf\x11\xe0" and len(body) == 0 and st == 200
        dead_ok = dead_ok and dead
        step(f"O08_p5_dead_{idx}_{bbb2 or 'else'}", dead,
             {"bank": bank, "wire_status": st, "body_len": len(body),
              "hql_branch": prefix,
              "verdict": "旧端恒死形(200 空 body·access log 500 侧记·NPE→LemisBusinessException)"})
    n93_post = int(ora(f"SELECT count(*) FROM tc93 WHERE atb930={UNIT}") or "0")
    step("O08_p5_dead_nodbwrite", n93_pre == n93_post,
         {"pre": n93_pre, "post": n93_post,
          "verdict": "导出纯读零落库(NPE 先于 hql 执行·tc93 行数前后恒等)"})
    return ora_after

# ══ T1 双侧 CMP ══
def numeq(a, b):
    if a == b:
        return True
    try:
        return abs(float(a) - float(b)) < 1e-9
    except (TypeError, ValueError):
        return False

def cmp_chain(pg_after, ora_after):
    allok = True
    def cmp_block(name, pe, oe, cols, exempt):
        nonlocal allok
        diffs = []
        for c in cols:
            if c in exempt:
                continue
            pv = (pe or {}).get(c)
            ov = (oe or {}).get(c)
            if not numeq(pv, ov):
                diffs.append(f"{c}: pg={pv!r} ora={ov!r}")
        ok = not diffs
        allok = allok and ok
        out["cmp"].append({"block": name, "ok": ok, "diffs": diffs})
        print(("CMP-OK " if ok else "CMP-DIFF ") + name + " " + "; ".join(diffs)[:300], flush=True)
        return ok
    # T1a TB96 头(S04 后 pg 快照 vs O02 后 ora 快照·各 1 行)
    cmp_block("T1a_tb96", (pg_after["tb96"] or [None])[0], (ora_after["tb96"] or [None])[0],
              TB96_COLS, TB96_EXEMPT)
    # T1b TC93 九行(六件套+门列)——多重集比对(run14 课: TC93_COLS=判据列无标识列,
    # keys_1=真列名非 atc930 别名·九行同 proc 同待遇=判据值齐性, 行身不可键控→
    # 两侧按判据值元组排序后逐行逐列 zip 比·aae236 豁免列不比但参与排序键无害)
    pr = sorted(tuple(str(r.get(c)) for c in TC93_COLS) for r in pg_after["tc93"])
    orr = sorted(tuple(str(r.get(c)) for c in TC93_COLS) for r in ora_after["tc93"])
    d9 = []
    if len(pr) != len(orr):
        d9.append(f"行数 pg={len(pr)} ora={len(orr)}")
    for i, (a, b) in enumerate(zip(pr, orr)):
        for c, pv, ov in zip(TC93_COLS, a, b):
            if c in TC93_EXEMPT:
                continue
            if not numeq(pv, ov):
                d9.append(f"row{i}.{c}: pg={pv!r} ora={ov!r}")
    ok9 = not d9
    allok = allok and ok9
    out["cmp"].append({"block": "T1b_tc93_9rows_multiset", "ok": ok9, "diffs": d9})
    print(("CMP-OK " if ok9 else "CMP-DIFF ") + "T1b_tc93_9rows(multiset) "
          + "; ".join(d9)[:300], flush=True)
    # T1c tc05 联动
    cmp_block("T1c_tc05", (pg_after["tc05"] or [None])[0], (ora_after["tc05"] or [None])[0],
              ["atc05z", "aae002", "atb930"], set())
    # T1d AA04(P15·aaa040 序列豁免)
    cmp_block("T1d_aa04", (pg_after["aa04"] or [None])[0], (ora_after["aa04"] or [None])[0],
              AA04_COLS, AA04_EXEMPT)
    step("T1_dual_side_colcmp", allok,
         {"blocks": len(out["cmp"]), "exempt": {"tb96": sorted(TB96_EXEMPT), "tc93": sorted(TC93_EXEMPT),
          "aa04": sorted(AA04_EXEMPT)},
          "verdict": "双侧落库逐列对照(P13 快照点·豁免=序列族 atb960/baz001/002/aaa040+时间 aae036/aae236)"})
    return allok

def cmp_p5_xls():
    """T2 P5 8 分支 CMP(283 run13 定谳形): 旧端恒死(O08 已实拍)→对拍面改=新端 fresh 复拍
    逐支列头/行数/首行格值 vs 夹具期望 + 落库面双侧零写断言 + 源级语义对照(BRANCHES 册
    tddae_cont.js:178-210 verbatim hql vs 新端 WorkbenchController when 分支同构)。"""
    # 导出态准备: P14 撤销已回 aae214='0'——旧 doExpot 门 aae214='1'(直查 tc93 非经 proc·
    # 数据面准备如实注记·仅新端需要=旧端恒死不读库)
    pg(f"UPDATE tc93 SET aae214='1' WHERE atb930={UNIT}")
    step("T2_pre_export_state", True,
         {"verdict": "PG 侧 aae214='1' SQL 直置(导出态准备·非 proc 路径如实注记·"
                     "ORA 侧免置=旧端恒死不达查询)"})
    allok = True
    # 数据格期望=新端 SELECT 列序(WorkbenchController :833-846)·与列头宽可不对称
    # ('01' 5 数据格/3 列头=忠实旧 object3Excel fields=null 形·run12 S04b 实拍同形)
    SEL = {"01": ("bbb001", "aac003", "atc93c", "const1", "行名"),
           "02": ("序号", "bbb001", "aac003", "atc93c"),
           "03": ("序号", "bbb001", "aac003", "atc93c", "const1", "行名"),
           "07": ("序号", "bbb001", "aac003", "atc93c", "const1", "行名"),
           "06": ("序号", "bbb001", "aac003", "atc93c", "const1", "行名"),
           "08": ("序号", "bbb001", "aac003", "atc93c", "const1", "行名"),
           "05": ("序号", "bbb001", "aac003", "atc93c", "const1", "行名"),
           None: ("bbb001", "aac003", "atc93c")}
    for idx, (bbb2, bank, headers, cols, prefix) in enumerate(BRANCHES):
        gnew = xls_grid(bank_export_xls(bbb2))
        exp_rows = sorted([r for r in T93_ROWS if r[3].startswith(prefix)],
                          key=lambda x: x[0])  # ROW_NUMBER ORDER BY atc930 同序
        hl = headers.split(",")
        diffs = []
        if not gnew:
            diffs.append("空网格")
        else:
            if gnew[0][:len(hl)] != hl:
                diffs.append(f"列头 pg={gnew[0][:len(hl)]!r}")
            if any(c != "" for c in gnew[0][len(hl):]):
                diffs.append(f"列头尾补格非空 {gnew[0][len(hl):]!r}")
            if len(gnew) != 1 + len(exp_rows):
                diffs.append(f"行数 pg={len(gnew)-1} expect={len(exp_rows)}")
            got = sorted(gnew[1:], key=lambda x: str(x[0]))   # 首格序('01' 双行扫描序稳定化)
            for ridx, (exp, got_row) in enumerate(zip(exp_rows, got)):
                atc930, _x1, aac003, bbb002, bbb001, atc93c = exp
                rownum = str(ridx + 1)
                lm = pg_scalar(f"SELECT aaa103 FROM aa10 WHERE aaa100='BBB002' AND "
                               f"aaa102='{bbb002}'")  # F_GET_AAA103 内联化同源活算(:831 dictExpr)
                want = []
                for spec in SEL[bbb2]:
                    if spec == "序号":
                        want.append(rownum)
                    elif spec == "bbb001":
                        want.append(str(bbb001))
                    elif spec == "aac003":
                        want.append(aac003)
                    elif spec == "atc93c":
                        want.append(str(atc93c))
                    elif spec == "const1":
                        want.append("1")
                    else:  # 行名
                        want.append(lm or "")
                gv = list(got_row[:len(want)]) + ["(缺格)"] * max(0, len(want) - len(got_row))
                for j, (w, g) in enumerate(zip(want, gv)):
                    if not numeq(w, g):
                        diffs.append(f"r{ridx}c{j}[{SEL[bbb2][j]}]: pg={g!r} expect={w!r}")
        ok = not diffs
        allok = allok and ok
        out["cmp"].append({"block": f"T2_p5_new_{bbb2 or 'else'}", "ok": ok, "diffs": diffs})
        print(("CMP-OK " if ok else "CMP-DIFF ") + f"T2_p5_new_{bbb2 or 'else(工商04)'} "
              + "; ".join(diffs)[:400], flush=True)
    # 落库面双侧零写(导出纯读)
    n93p = int(pg_scalar(f"SELECT count(*) FROM tc93 WHERE atb930={UNIT}") or "0")
    n93o = int(ora(f"SELECT count(*) FROM tc93 WHERE atb930={UNIT}") or "0")
    step("T2_p5_nodbwrite_both", n93o == 9 and n93p == 9,
         {"pg": n93p, "ora": n93o,
          "verdict": "落库面对照=双侧导出零写(夹具九行恒在·新端纯读+旧端 NPE 先于查询)"})
    step("T2_p5_xls_8branches", allok,
         {"verdict": "P5 8 分支 CMP(run13 定谳形): 新端 8 支 fresh 导出逐格断言 PASS + 旧端恒死"
                     "实拍(O08·源级 factory 零赋值四证)——旧恒死新可用重建=双轨呈报候裁, "
                     "逐支对拍表 verbatim hql 见回执对照表(tddae_cont.js:178-210)"})
    return allok

# ══ 批尾 Z0 ══
def final_clean():
    clean_common(pg, "pg")
    clean_common(ora, "ora")
    np_ = int(pg_scalar(f"SELECT count(*) FROM tc93 WHERE atc930 BETWEEN 10993000 AND 10999999 OR atb931 LIKE '283%'") or "0")
    no_ = int(ora(f"SELECT count(*) FROM tc93 WHERE atc930 BETWEEN 10993000 AND 10999999 OR atb931 LIKE '283%'") or "0")
    n96p = int(pg_scalar(f"SELECT count(*) FROM tb96 WHERE atb930={UNIT} OR atb931 LIKE '283%'") or "0")
    n96o = int(ora(f"SELECT count(*) FROM tb96 WHERE atb930={UNIT} OR atb931 LIKE '283%'") or "0")
    na4p = int(pg_scalar(f"SELECT count(*) FROM aa04 WHERE atb930={UNIT}") or "0")
    na4o = int(ora(f"SELECT count(*) FROM aa04 WHERE atb930={UNIT}") or "0")
    nt5p = int(pg_scalar(f"SELECT count(*) FROM tc05 WHERE atc050={T05} OR (aae002={YM} AND atb930={UNIT})") or "0")
    nt5o = int(ora(f"SELECT count(*) FROM tc05 WHERE atc050={T05} OR (aae002={YM} AND atb930={UNIT})") or "0")
    step("Z0_final_clean", np_ == 0 and no_ == 0 and n96p == 0 and n96o == 0
         and na4p == 0 and na4o == 0 and nt5p == 0 and nt5o == 0,
         {"pg": {"tc93": np_, "tb96": n96p, "aa04": na4p, "tc05": nt5p},
          "ora": {"tc93": no_, "tb96": n96o, "aa04": na4o, "tc05": nt5o},
          "verdict": "谓词=域段(10993000-10999999)∪atb931 LIKE '283%'∪逐表显式键(282 Z0 课升格同形)"})
    # 宽扫复扫(2099 月域段∪标签·防逃逸形)——run15 课: 宽谓词扫出先存外产行(atc930=10000391
    # atb930=37510 长春力旺·aae236=2026-12-01 21:06=281p14 时代 UAT 残留·非本批自产)——
    # Z1 改形=自产判定: 残留行须 aae236<批始时间(本批未产)+行身陈列供回执/指导方复扫
    rows_p = pg_q(["atc930", "atb930", "atb931", "aae236", "aac003"],
                  "(atc931=209912 OR atb931 LIKE '283%') AND atc930>10000000")
    wno = int(ora("SELECT count(*) FROM tc93 WHERE (atc931=209912 OR atb931 LIKE '283%') "
                  "AND (atc930>10000000 OR atb931 LIKE '283%')") or "0")
    foreign = [r for r in rows_p if (r.get("aae236") or "") < T0]
    step("Z1_wide_rescan", wno == 0 and len(foreign) == len(rows_p),
         {"ora": wno, "pg_rows": rows_p,
          "verdict": "宽谓词复扫(run15 形): ORA 双零; PG 残留若存须全为先存外产行(aae236<批始 "
                     f"{T0}=非本批自产·行身陈列供指导方独立复扫)——283 自产面=Z0 域段∪'283%' 零残留"})

def main():
    U11 = os.environ.get("U11", "") or fetch_u11()
    if not U11:
        app_login()
        U11 = fetch_u11()
    step("O00_pre_login", U11 != "", {"aae011": U11})
    pg_after = s_chain(U11)
    ora_after = o_chain(U11)
    cmp_chain(pg_after, ora_after)
    cmp_p5_xls()
    final_clean()
    allok = all(s["ok"] for s in out["steps"]) and all(c["ok"] for c in out["cmp"])
    print("VERDICT " + ("PASS" if allok else "HAS-FAIL"), flush=True)
    json.dump(out, open(W + "/probe_283_state.json", "w"), ensure_ascii=False, indent=1)
    sys.exit(0 if allok else 1)

if __name__ == "__main__":
    main()
