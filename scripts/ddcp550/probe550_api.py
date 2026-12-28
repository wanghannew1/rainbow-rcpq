#!/usr/bin/env python3
# 单550 T9 tdck 2c 五票 API 探针(C10/C11 写腿+C12/C13 翻案佐证+C14 导出读腿)
# 用法: python3 probe550_api.py [BASE] [PGMODE]
#   BASE 缺省 http://localhost:18080; PGMODE=local|ssh70(sql() 走 ssh vodserver@172.16.0.70 psql)
# 恒形守: 夹具 987654550xx 显式段零 seq 自插自清残 0·防御清段挪 try 内(549 课)·断言列名实拍
#         (TC9U NOT NULL 仅 atc9u0·TC08 14 列 nullable information_schema 实拍)·audit 腿内基线
import json, subprocess, sys, shlex, urllib.parse, urllib.request

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:18080"
PGMODE = sys.argv[2] if len(sys.argv) > 2 else "local"

def sql(q):
    if PGMODE == "ssh70":
        r = subprocess.run(["ssh", "vodserver@172.16.0.70",
            "PGPASSWORD=rcpq_dev psql -X -A -F'|' -t -h localhost -U rcpq -d rainbow_rcpq -c " + shlex.quote(q)],
            capture_output=True, text=True, timeout=60)
        return (r.stdout or "").strip()
    r = subprocess.run(["psql", "-X", "-A", "-F|", "-t", "-h", "localhost", "-U", "rcpq",
                        "-d", "rainbow_rcpq", "-c", q],
                       capture_output=True, text=True, env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    return (r.stdout or "").strip()

def api_get(path):
    try:
        with urllib.request.urlopen(BASE + path, timeout=60) as r:
            return r.status, json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")[:300]

def post(path, body):
    req = urllib.request.Request(BASE + path, method="POST",
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        try: return e.code, json.loads(e.read().decode("utf-8"))
        except Exception: return e.code, {}

RESULTS = []
def check(name, ok, note=""):
    RESULTS.append((name, ok, note))
    print(("PASS " if ok else "FAIL ") + name + ("  | " + note if note else ""))

REQ_COMMIT = "REQ-tdcae_cont-tc9uStore-Commit"
REQ_KNBJ = "REQ-72d644ba35b44b8e9c2247778e8d5549"
PROC_QR = "PKG_保险人员增减.PRC_公积金增减确认"
PROC_GYCX = "PKG_保险人员增减.PRC_公积金过月撤销"
PROC_YY = "PKG_保险人员增减.PRC_公积金异议回盘提交"
YM = "209912"
A1, A2 = 98765455001, 98765455002     # TC9U 夹具主键(显式段零 seq)
T1, T2 = 98765455003, 98765455004     # TC08 夹具主键
PLS = "PLS-00302: 必须声明"

# ══ M0a 写目标先证: information_schema 精度二查(双端同拍) ══
m0 = sql("SELECT column_name||','||data_type||','||coalesce(numeric_precision::text,'-')||','"
         "||coalesce(character_maximum_length::text,'-')||','||is_nullable FROM information_schema.columns"
         " WHERE table_name='tc9u' AND column_name IN ('atc9u0','atc9u8','aae002','aaa030') ORDER BY column_name")
check("M0a-tc9u-schema", all(x in m0 for x in
      ["atc9u0,numeric,16,-,NO", "atc9u8,character varying,-,3,YES",
       "aae002,numeric,6,-,YES", "aaa030,numeric,6,-,YES"]), f"实拍={m0[:120]}")

# ══ M0a2 NOT NULL 清单(夹具插入前置实断·TC9U+TC08 双表) ══
nn = sql("SELECT string_agg(column_name, ',' ORDER BY column_name) FROM information_schema.columns"
         " WHERE table_name='tc9u' AND is_nullable='NO'")
check("M0a2-tc9u-notnull", nn == "atc9u0", f"NOT NULL 全清单={nn}(仅主键·夹具只须 atc9u0)")
nn8 = sql("SELECT string_agg(column_name, ',' ORDER BY column_name) FROM information_schema.columns"
          " WHERE table_name='tc08' AND is_nullable='NO'")
check("M0a3-tc08-notnull", nn8 == "atc080", f"TC08 NOT NULL={nn8}(真主键 atc080·真实域 56012~10000073 实拍)")

# ══ 防御清段(挪 try 内·549 课: 失败轮残行不撞 pk) ══
try:
    sql(f"DELETE FROM tc9u WHERE atc9u0 IN ({A1},{A2})")
    sql(f"DELETE FROM tc08 WHERE atc080 IN ({A1},{A2})")

    # ══ M0b 夹具落库实断(TC9U 两行 atc9u8='1' 暂存·TC08 两行 knbj 读腿·atc080 显式段) ══
    sql(f"INSERT INTO tc9u (atc9u0, aae002, atc900, atc9u1, atc9u8, aac001, aac003, aaa030, aaa100)"
        f" VALUES ({A1},{YM},98765455003,'1','1','987654550011','测550甲',654531,'220100000000'),"
        f" ({A2},{YM},98765455004,'1','1','987654550012','测550乙',654531,'220100000000')")
    sql(f"INSERT INTO tc08 (atc080, atc900, aaa000, aaa030, aaa020, aae002, aac003, aac002,"
        f" aae000, ksny, jsny, aaa300, atb931, aaa031, aaa021)"
        f" VALUES ({A1},{T1},'3',654531,'220100000000',{YM},'测550丙','9876545500131',2026,202601,202612,300,'结算单元550','户头550','长春市'),"
        f" ({A2},{T2},'3',654531,'220100000000',{YM},'测550丁','9876545500141',2027,202701,202712,400,'结算单元550','户头550','长春市')")
    fx = sql(f"SELECT count(*) FROM tc9u WHERE atc9u0 IN ({A1},{A2}) AND atc9u8='1'")
    fx2 = sql(f"SELECT count(*) FROM tc08 WHERE atc080 IN ({A1},{A2}) AND aaa000='3'")
    check("M0b-fixtures", fx == "2" and fx2 == "2", f"tc9u 暂存={fx} tc08={fx2}")

    # ══ A1 C10 save 腿正腿: REQ Commit {store,rows[{atc9u0,atc9u8:'3',__state:modified}]}→updated=2+库证 ══
    au0 = sql("SELECT count(*) FROM wb_audit_log WHERE action LIKE 'interaction:REQ-tdcae_cont-tc9uStore-Commit'")
    st, d = post(f"/interaction/{REQ_COMMIT}", {"store": "tc9uStore_grid",
        "rows": [{"atc9u0": A1, "atc9u8": "3", "__state": "modified"},
                 {"atc9u0": A2, "atc9u8": "3", "__state": "modified"}]})
    db = sql(f"SELECT count(*) FROM tc9u WHERE atc9u0 IN ({A1},{A2}) AND atc9u8='3'")
    au1 = sql("SELECT count(*) FROM wb_audit_log WHERE action LIKE 'interaction:REQ-tdcae_cont-tc9uStore-Commit'")
    check("A1-c10-save-leg", st == 200 and d.get("updated") == 2 and db == "2",
          f"st={st} updated={d.get('updated')} DB atc9u8='3' 计数={db}(两行翻转库证·信封 updated=modified 计数)")
    check("A1b-c10-audit-delta", int(au1) == int(au0) + 1, f"audit Δ={int(au1)-int(au0)}(腿内基线)")

    # ══ A2 C10 PROC 腿负腿: appCode=-1 errMsg PLS-00302 逐字(evidence log 同串)+零写面 ══
    snap = sql(f"SELECT count(*) FROM tc9u WHERE atc9u0 IN ({A1},{A2})")
    st, d = post(f"/proc/{urllib.parse.quote(PROC_QR)}", {"aae002": YM, "aaa100": "220100000000", "flg": "1"})
    snap2 = sql(f"SELECT count(*) FROM tc9u WHERE atc9u0 IN ({A1},{A2})")
    check("A2-c10-proc-neg", st == 200 and d.get("appCode") == -1
          and PLS in str(d.get("errMsg")) and "PRC_公积金增减确认" in str(d.get("errMsg")) and snap == snap2,
          f"appCode={d.get('appCode')} errMsg 含 PLS-00302+过程名·TC9U 夹具段计数 {snap}->{snap2}(零写面)")

    # ══ A3 C11 PROC 负腿: 同形+零写面 ══
    au0b = sql("SELECT count(*) FROM wb_audit_log WHERE action LIKE 'proc:%公积金过月撤销'")
    st, d = post(f"/proc/{urllib.parse.quote(PROC_GYCX)}", {"atc9u0": str(A1)})
    au1b = sql("SELECT count(*) FROM wb_audit_log WHERE action LIKE 'proc:%公积金过月撤销'")
    snap3 = sql(f"SELECT count(*) FROM tc9u WHERE atc9u0 IN ({A1},{A2})")
    check("A3-c11-proc-neg", st == 200 and d.get("appCode") == -1
          and PLS in str(d.get("errMsg")) and "PRC_公积金过月撤销" in str(d.get("errMsg")) and snap3 == snap2,
          f"appCode={d.get('appCode')} errMsg PLS-00302 逐字·TC9U 段 {snap2}->{snap3}(零写面)")
    check("A3b-c11-audit-delta", int(au1b) == int(au0b) + 1, f"audit Δ={int(au1b)-int(au0b)}(proc 网关 handler 前留痕)")

    # ══ A4 C12 翻案佐证: 异议回盘提交在役 registry(handler 真移植 TdcgjCases:347 佐证) ══
    st, d = api_get("/proc")
    inyy = PROC_YY in (d.get("procs") or [])
    inqr = PROC_QR in (d.get("procs") or [])
    ingy = PROC_GYCX in (d.get("procs") or [])
    check("A4-c12-registry", st == 200 and inyy and inqr and ingy,
          f"registry count={d.get('count')} 异议回盘提交在役={inyy}(C12 翻案=yyCommit 已承载) 增减确认={inqr} 过月撤销={ingy}(两新 handler)")

    # ══ Q1 C14 读腿: /wb/hz/knbj 行集(夹具两行)与 export-csv 同源对拍(api.wb() 自动加 /wb 前缀) ══
    st, rows = api_get(f"/wb/hz/knbj?ym={YM}&aaa030=654531&aaa020=220100000000")
    if not isinstance(rows, list): rows = []  # 532 假绿课: HTTP 错误体非 list 须守卫
    check("Q1-knbj-rows", st == 200 and len(rows) == 2
          and {str(r.get("aac003")) for r in rows} == {"测550丙", "测550丁"},
          f"st={st} rows={len(rows)} 夹具名命中={sorted({str(r.get('aac003')) for r in rows})}")
    # C14 export-csv 真下载腿(POST form 形·交互引擎按物理列名匹配条件: aae002 非 ym[y m 非 tc08
    # 物理列=QueryExecutor 静默弃·r2 UI 探针+curl 三形 26 行实证·api r2 首轮 3 行=aaa030/aaa020
    # 恰好滤净的归因假绿非 ym 生效])·params 空值跳过[aac003/aac002 UI 空串不传]
    u = urllib.parse.urlencode({"code": REQ_KNBJ, "aae002": YM,
        "aaa030": "654531", "aaa020": "220100000000", "cols": "aac003,aac002,aae000,ksny,jsny,aaa300,atb931,aaa031,aaa021",
        "titles": "姓名|公民身份号码|补缴年份|补缴开始年月|补缴结束年月|补缴基数|结算单元名称|险金户头名称|区划名称",
        "__exp_aae011": "jiaq"}).encode()
    req = urllib.request.Request(BASE + "/interaction/export-csv", data=u, method="POST",
        headers={"Content-Type": "application/x-www-form-urlencoded;charset=UTF-8"})
    with urllib.request.urlopen(req, timeout=60) as r:
        csv_bytes = r.read()
    csv_txt = csv_bytes.decode("utf-8", "replace")
    lines = [l for l in csv_txt.splitlines() if l.strip()]
    has_jia = "测550丙" in csv_txt and "测550丁" in csv_txt
    header_ok = lines and "姓名" in lines[0] and "区划名称" in lines[0]
    no_real = "王希" not in csv_txt  # 负向锐化: 无条件全量腿=942 行真域(王希首行实拍)·滤净铁证
    check("Q2-c14-export-csv", len(lines) == 3 and has_jia and header_ok and no_real,
          f"csv 行数={len(lines)}(表头+2 夹具) 夹具名双命中={has_jia} 表头九列首串={header_ok} 真域行泄入={not no_real} 首行={lines[0][:60] if lines else '-'}")

    # ══ Q3 C14 空条件腿: 无夹具名过滤参数→全表行(负向锐化: 导出=同条件服务端拉全) ══
    check("Q3-knbj-col-domain", all(set(r.keys()) >= {"aac003","aac002","aae000","ksny","jsny","aaa300","atb931","aaa031","aaa021"} for r in rows),
          "knbj 行九域全在(C14 cols 与端点 SELECT 同源)")

finally:
    # ══ C1 残 0(双段自清+带扫) ══
    sql(f"DELETE FROM tc9u WHERE atc9u0 IN ({A1},{A2})")
    sql(f"DELETE FROM tc08 WHERE atc900 IN ({T1},{T2})")
    r1 = sql(f"SELECT count(*) FROM tc9u WHERE atc9u0 BETWEEN 98765455000 AND 98765456000")
    r2 = sql(f"SELECT count(*) FROM tc08 WHERE atc900 BETWEEN 98765455000 AND 98765456000")
    check("C1-sweep-zero", r1 == "0" and r2 == "0", f"tc9u 段残={r1} tc08 段残={r2}")

fails = [n for n, ok, _ in RESULTS if not ok]
print(f"\n{'='*20} 总账: {len(RESULTS)-len(fails)}/{len(RESULTS)}  fails={fails}")
sys.exit(1 if fails else 0)
