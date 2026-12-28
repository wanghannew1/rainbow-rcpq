#!/usr/bin/env python3
# 单551 T10 流程写腿六票 API 探针(C15 tdca 转入写腿+C23 ag 名单查询/导出+C24 bo 同+
# C25/C26 市医保月异议反馈 查询腿+PRC_异议处理 忠实报错腿×2+C27 e984ac68 M22 渲染+码表白名单)
# 用法: python3 probe551_api.py [BASE] [PGMODE]
#   BASE 缺省 http://localhost:18080; PGMODE=local|ssh70(sql() 走 ssh vodserver@172.16.0.70 psql)
# 恒形守: 夹具 987654551xx 显式段零 seq 自插自清残 0·防御清段挪 try 内(549 课)·断言列名实拍
#         (五表 NOT NULL information_schema 先证)·audit 腿内基线(550 形)·zzz011=ab01.bae011
#         视图定义实拍(2026-12-28 pg_get_viewdef)·操作者 aae011=jiaq(550 形)
import json, re, subprocess, sys, shlex, urllib.parse, urllib.request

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
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")[:300]

def api_get_json(path):
    st, t = api_get(path)
    try: return st, json.loads(t)
    except Exception: return st, t

def post(path, body):
    req = urllib.request.Request(BASE + path, method="POST",
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        try: return e.code, json.loads(e.read().decode("utf-8"))
        except Exception: return e.code, {}

def expcsv(code, params, cols, titles):
    # api.exportCsv 同形: x-www-form-urlencoded POST(api.js:166-168 实锚·JSON 形=400 r1 课)
    u = urllib.parse.urlencode({**{k: v for k, v in params.items() if v != "" and v is not None},
        "code": code, "cols": ",".join(cols), "titles": "|".join(titles), "__exp_aae011": OPER})
    req = urllib.request.Request(BASE + "/interaction/export-csv", method="POST",
        data=u.encode("utf-8"),
        headers={"Content-Type": "application/x-www-form-urlencoded;charset=UTF-8"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read().decode("utf-8", "replace")

RESULTS = []
def check(name, ok, note=""):
    RESULTS.append((name, ok, note))
    print(("PASS " if ok else "FAIL ") + name + ("  | " + note if note else ""))

REQ_T90Q = "REQ-tdca_cont-tc90Store-Q"
REQ_F919 = "REQ-f9192e418a4e4b85978d45b03f3685a7"
REQ_AGQ = "REQ-tdcag_cont-tc9uStore-Q"
REQ_BOQ = "REQ-3932abcb45d8416eb7cc1d2e38d9e633"
REQ_YY4Q = "REQ-tdhy_cont-tc9w_bp04Store-query"
PROC_YY = "PKG_保险人员增减.PRC_异议处理"
ID_JSTK = "e984ac68-21cc-4dac-b0f0-c86bfe562ee3"
YM = "209912"
OPER = "jiaq"
T90 = 98765455101   # TC90 夹具(C15 转入写腿目标·atc90p '1'→'')
U1 = 98765455102    # TC9U 夹具(C23 读腿)
W3 = 98765455103    # TC9W3 夹具(C24 读腿)
W1A, W1B = 98765455104, 98765455106   # TC9W1 夹具两行(C25/C26 查询腿·abp016='2')
B1, B2 = 98765455105, 98765455107     # AB01 夹具两行(bae011 jiaq/ZZZZZZ 负向锐化)
TJ1, TJ2 = 98765455111, 98765455112   # TJ0F 夹具两行(C27 渲染·atb930 NOT NULL 段内)
TJU = 987654551     # TJ0F 夹具 aaa030(段内数值)
ERR_U = "查询经办用户出错"

# ══ A0 registry 在役(五 REQ+PROC) ══
st, reg = api_get_json("/interaction/registry")
regj = reg if isinstance(reg, dict) else {}
regs = json.dumps(regj, ensure_ascii=False)
check("A0-registry-five-req", st == 200 and all(r in regs for r in
      [REQ_T90Q, REQ_F919, REQ_AGQ, REQ_BOQ, REQ_YY4Q]), f"st={st}")
st2, pr = api_get_json("/proc")
prs = json.dumps(pr, ensure_ascii=False) if not isinstance(pr, str) else pr
check("A0b-registry-proc-yy", st2 == 200 and "PKG_保险人员增减.PRC_异议处理" in prs, f"st={st2}")

# ══ M0a 写目标先证: TC90.atc90p varchar(3) + 五表 NOT NULL 清单 ══
m0 = sql("SELECT column_name||','||data_type||','||coalesce(character_maximum_length::text,'-')"
         " FROM information_schema.columns WHERE table_name='tc90' AND column_name='atc90p'")
check("M0a-tc90-atc90p-varchar3", m0 == "atc90p,character varying,3", f"实拍={m0}")
nn = sql("SELECT table_name||':'||string_agg(column_name,',' ORDER BY column_name)"
         " FROM information_schema.columns WHERE table_name IN ('tc90','tc9u','tc9w3','tc9w1')"
         " AND is_nullable='NO' GROUP BY table_name ORDER BY table_name")
check("M0a2-notnull-four", all(x in nn for x in
      ["tc90:atc900", "tc9u:atc9u0", "tc9w1:atc9w0", "tc9w3:atc9w0"]), f"实拍={nn}")
nnf = sql("SELECT string_agg(column_name,',' ORDER BY column_name) FROM information_schema.columns"
          " WHERE table_name='tj0f' AND is_nullable='NO'")
check("M0a3-tj0f-notnull", nnf == "aaa020,aae002,atb930,atj000", f"实拍={nnf}")

# ══ M0a4 视图列域(v_tc9w1_ab01 十显示列+zzz011 过滤列) ══
vc = sql("SELECT pg_get_viewdef('v_tc9w1_ab01'::regclass, true)")
check("M0a4-view-cols", all(c in vc for c in
      ["abp016", "zynum", "abp017", "aac002", "aae002", "aaa030", "abp00d", "aae013",
       "bae011 AS zzz011", "a.aab001 = b.aab001"]), "join aab001+zzz011=bae011 实拍")

# ══ 防御清段(挪 try 内·549 课) ══
try:
    sql(f"DELETE FROM tc90 WHERE atc900={T90}")
    sql(f"DELETE FROM tc9u WHERE atc9u0={U1}")
    sql(f"DELETE FROM tc9w3 WHERE atc9w0={W3}")
    sql(f"DELETE FROM tc9w1 WHERE atc9w0 IN ({W1A},{W1B})")
    sql(f"DELETE FROM ab01 WHERE aab001 IN ({B1},{B2})")
    sql(f"DELETE FROM tj0f WHERE aaa030={TJU} AND aae002={YM}")

    # ══ M0b 夹具落库实断(七表·987654551xx 显式段零 seq) ══
    sql(f"INSERT INTO tc90 (atc900, aae002, atc90p, aac003, aac001)"
        f" VALUES ({T90},{YM},'1','测551丙',98765455199)")
    sql(f"INSERT INTO tc9u (atc9u0, aae002, atc900, atc9u1, atc9u8, aac001, aac003, aaa030, aaa100)"
        f" VALUES ({U1},{YM},{T90},'3','1','98765455121','测551乙',654531,'220100000000')")
    sql(f"INSERT INTO tc9w3 (atc9w0, aae002, aaa030, atc9w1, atc9w2, atc9w8, aac003, aac001, aaa100)"
        f" VALUES ({W3},{YM},654531,'3','1','1','测551丁','98765455122','220100000000')")
    sql(f"INSERT INTO ab01 (aab001, bae011) VALUES ({B1},'{OPER}'),({B2},'ZZZZZZ')")
    sql(f"INSERT INTO tc9w1 (atc9w0, aab001, aae002, aaa030, abp016, abp017, aac003, atc9w1)"
        f" VALUES ({W1A},{B1},{YM},654531,'2','0','测551甲','3'),({W1B},{B2},{YM},654531,'2','0','测551戊','3')")
    sql(f"INSERT INTO tj0f (aaa030, aae002, aaa020, atj000, xh, atb930, atb931, atj0f2, baa002,"
        f" bba002, atb90t, bba004, bba005, daa001, atj0f6, atj0f5, aae019)"
        f" VALUES ({TJU},{YM},'220100000000','2',1,{TJ1},'测551单位甲',2,100,50,7,11,13,1,1,10,'测551制表人'),"
        f" ({TJU},{YM},'220100000000','2',2,{TJ2},'测551单位乙',3,200,60,8,12,14,2,2,20,'测551制表人')")
    fxt = sql(f"SELECT (SELECT count(*)::text FROM tc90 WHERE atc900={T90})||"
              f"(SELECT count(*)::text FROM tc9u WHERE atc9u0={U1})||"
              f"(SELECT count(*)::text FROM tc9w3 WHERE atc9w0={W3})||"
              f"(SELECT count(*)::text FROM tc9w1 WHERE atc9w0 IN ({W1A},{W1B}))||"
              f"(SELECT count(*)::text FROM ab01 WHERE aab001 IN ({B1},{B2}))||"
              f"(SELECT count(*)::text FROM tj0f WHERE aaa030={TJU} AND aae002={YM})")
    check("M0b-fixture", fxt == "111222", f"七表夹具实断={fxt}(期望 111222)")

    # ══ A1 C15 tdca 转入: 查询腿+写腿+库证+audit Δ=1 ══
    st, r = api_get_json(f"/interaction/{REQ_T90Q}?store=tc90Store&atc900={T90}")
    rows = r.get("rows", []) if isinstance(r, dict) else []
    ok = st == 200 and len(rows) == 1 and str(rows[0].get("atc90p")) == "1"
    check("A1-c15-q-tc90", ok, f"st={st} n={len(rows)} atc90p={rows[0].get('atc90p') if rows else '-'}")
    if ok:
        au0 = sql(f"SELECT count(*) FROM wb_audit_log WHERE action LIKE 'interaction:{REQ_F919}%'")
        row0 = rows[0]
        st, sv = post("/interaction/" + REQ_F919,
            {"rows": [{**row0, "atc90p": "", "__state": "modified"}], "store": "tc90Store",
             "aae011": OPER})
        svj = json.loads(sv) if isinstance(sv, str) else sv
        upd = svj.get("updated") if isinstance(svj, dict) else None
        check("A1b-c15-save", st == 200 and upd == 1, f"st={st} updated={upd}(信封分键 543 课)")
        dbv = sql(f"SELECT coalesce(nullif(atc90p,''),'<NULL>') FROM tc90 WHERE atc900={T90}")
        check("A1c-c15-db", dbv == "<NULL>", f"atc90p 清空库证={dbv}")
        au1 = sql(f"SELECT count(*) FROM wb_audit_log WHERE action LIKE 'interaction:{REQ_F919}%'")
        check("A1d-c15-audit", int(au1) == int(au0) + 1, f"audit Δ={int(au1)-int(au0)}(腿内基线)")
        # 守恒还原(C15 只清 atc90p·写腿后原行其余列不动=updated 全行 UPDATE 库证)
        back = sql(f"SELECT coalesce(aac003,'-')||','||coalesce(aae002::text,'-')"
                   f" FROM tc90 WHERE atc900={T90}")
        check("A1e-c15-row-kept", back == "测551丙," + YM, f"其余列守恒={back}")

    # ══ A2 C23 ag 公积金报减名单: 查询腿+导出 ══
    st, r = api_get_json(f"/interaction/{REQ_AGQ}?store=tc9uStore_grid&aaa030=654531&page=1&pageSize=10")
    rows = r.get("rows", []) if isinstance(r, dict) else []
    hit = [x for x in rows if str(x.get("atc9u0")) == str(U1)]
    check("A2-c23-q-tc9u", st == 200 and len(hit) == 1, f"st={st} n={len(rows)} 夹具行={len(hit)}")
    csv1 = expcsv(REQ_AGQ, {"store": "tc9uStore_grid", "aaa030": "654531"},
                  ["atc9u0", "aac003", "atc9u1", "aae002", "atc9u2", "atc9u8"],
                  ["atc9u0", "姓名", "atc9u1", "医保年月", "atc9u2", "atc9u8"])
    check("A2b-c23-export", "测551乙" in csv1 and "姓名" in csv1 and str(U1) in csv1,
          f"len={len(csv1)} 头含姓名+夹具行")

    # ══ A3 C24 bo 省工伤报减名单: 查询腿+导出(RPT_COLS 默认列) ══
    st, r = api_get_json(f"/interaction/{REQ_BOQ}?store=tc9w3Store_grid&aaa030=654531&page=1&pageSize=10")
    rows = r.get("rows", []) if isinstance(r, dict) else []
    hit = [x for x in rows if str(x.get("atc9w0")) == str(W3)]
    check("A3-c24-q-tc9w3", st == 200 and len(hit) == 1, f"st={st} n={len(rows)} 夹具行={len(hit)}")
    csv2 = expcsv(REQ_BOQ, {"store": "tc9w3Store_grid", "aaa030": "654531"},
                  ["atc9w0", "aac003", "atc9w1", "aae002", "atc9w2", "atc9w8"],
                  ["atc9w0", "姓名", "atc9w1", "医保年月", "atc9w2", "atc9w8"])
    check("A3b-c24-export", "测551丁" in csv2 and str(W3) in csv2, f"len={len(csv2)}")

    # ══ A4 C25/C26 查询腿: 非 leader 形(zzz011)+leader 形(无 zzz011 负向锐化)+abp016 过滤 ══
    st, r = api_get_json(f"/interaction/{REQ_YY4Q}?store=v_tc9w1_ab01Store&aae002={YM}"
                         f"&aaa030=654531&abp016=2&zzz011={OPER}")
    rows = r.get("rows", []) if isinstance(r, dict) else []
    ids = sorted(str(x.get("atc9w0")) for x in rows)
    check("A4-c2526-q-nonleader", st == 200 and ids == [str(W1A)],
          f"st={st} n={len(rows)} ids={ids}(zzz011={OPER} 锐化仅夹具甲)")
    st, r = api_get_json(f"/interaction/{REQ_YY4Q}?store=v_tc9w1_ab01Store&aae002={YM}"
                         f"&aaa030=654531&abp016=2")
    rows = r.get("rows", []) if isinstance(r, dict) else []
    ids = sorted(str(x.get("atc9w0")) for x in rows)
    check("A4b-c2526-q-leader-form", st == 200 and ids == sorted([str(W1A), str(W1B)]),
          f"n={len(rows)} ids={ids}(无 zzz011 两夹具行·真域 aae002={YM} 零泄入)")
    st, r = api_get_json(f"/interaction/{REQ_YY4Q}?store=v_tc9w1_ab01Store&aae002={YM}"
                         f"&aaa030=654531&abp016=0&zzz011={OPER}")
    rows = r.get("rows", []) if isinstance(r, dict) else []
    check("A4c-c2526-q-abp016-filter", st == 200 and len(rows) == 0,
          f"n={len(rows)}(abp016='0' 夹具行全滤出=过滤真通路)")

    # ══ A5 C25/C26 写腿: PRC_异议处理 忠实报错腿×2(aae011='3' 字面量)+audit Δ=2+零写面 ══
    au0 = sql("SELECT count(*) FROM wb_audit_log WHERE action LIKE 'proc:%异议处理'")
    st, p1 = post("/proc/" + urllib.parse.quote(PROC_YY),
                  {"id": str(W1A), "aae011": "3", "flag": "1"})
    p1j = json.loads(p1) if isinstance(p1, str) else p1
    em1 = p1j.get("errMsg", "") if isinstance(p1j, dict) else str(p1j)
    ac1 = p1j.get("appCode") if isinstance(p1j, dict) else None
    check("A5-c25-proc-flag1", st == 200 and ac1 == -1 and ERR_U in str(em1),
          f"st={st} appCode={ac1} errMsg={str(em1)[:60]}")
    st, p2 = post("/proc/" + urllib.parse.quote(PROC_YY),
                  {"id": str(W1A), "aae011": "3", "flag": "2"})
    p2j = json.loads(p2) if isinstance(p2, str) else p2
    em2 = p2j.get("errMsg", "") if isinstance(p2j, dict) else str(p2j)
    ac2 = p2j.get("appCode") if isinstance(p2j, dict) else None
    check("A5b-c26-proc-flag2", st == 200 and ac2 == -1 and ERR_U in str(em2),
          f"st={st} appCode={ac2} errMsg={str(em2)[:60]}")
    au1 = sql("SELECT count(*) FROM wb_audit_log WHERE action LIKE 'proc:%异议处理'")
    check("A5c-c2526-audit", int(au1) == int(au0) + 2, f"audit Δ={int(au1)-int(au0)}(两负腿各留痕)")
    zw = sql(f"SELECT (SELECT abp017 FROM tc9w1 WHERE atc9w0={W1A})||'|'||"
             f"(SELECT abp017 FROM tc9w1 WHERE atc9w0={W1B})")
    check("A5d-c2526-zerowrite", zw == "0|0", f"abp017 两行={zw}(loadUser 先抛=零写面)")

    # ══ A6 C27 e984ac68 M22 渲染: 数据带+标题 quirk+合计带+签注带+必需参 400 ══
    st, body = api_get(f"/wb/report-pilot/static?reportId={ID_JSTK}&aaa030={TJU}"
                       f"&aae002={YM}&aaa020=220100000000&atj000=2")
    # 可见串集断言(R1 L3 写死标题「市医保substr…」=cs6 rs2 span 覆盖域残骸格·新旧引擎
    # 同不渲染=Layout 63 格忠实在册·渲染可见语义断言 r3 课)
    ok = (st == 200 and "月补缴明细" in body and "省工伤" in body
          and "2100年01月" in body  # aae002=209912 +1 月=210001(ds3 AAE002+1)
          and "测551单位甲" in body and "测551单位乙" in body
          and "测551制表人" in body and "合计" in body and "单位：元" in body)
    check("A6-c27-static", ok, f"st={st} len={len(body)}(标题带+数据带+合计带+签注带)")
    st, body2 = api_get(f"/wb/report-pilot/static?reportId={ID_JSTK}&aaa030={TJU}"
                        f"&aae002={YM}&aaa020=220100000000")
    check("A6b-c27-required-400", st == 400, f"缺 atj000 st={st}(必需参自校四参形)")

    # ══ A7 码表白名单(单551 扩两族) ══
    st, c1 = api_get_json("/wb/codes?category=ABP016")
    v1 = sorted(x["aaa102"] for x in c1) if isinstance(c1, list) else []
    check("A7-codes-abp016", st == 200 and v1 == ["0", "1", "2", "6"],
          f"st={st} 码值={v1}(0新参保/1减员/2参保异议/6续保)")
    st, c2 = api_get_json("/wb/codes?category=ABP017")
    v2 = sorted(x["aaa102"] for x in c2) if isinstance(c2, list) else []
    check("A7b-codes-abp017", st == 200 and v2 == ["0", "1"], f"st={st} 码值={v2}(0未处理/1已处理)")

finally:
    # ══ 清场+残 0 双扫(真域零碰·零 seq) ══
    sql(f"DELETE FROM tc90 WHERE atc900={T90}")
    sql(f"DELETE FROM tc9u WHERE atc9u0={U1}")
    sql(f"DELETE FROM tc9w3 WHERE atc9w0={W3}")
    sql(f"DELETE FROM tc9w1 WHERE atc9w0 IN ({W1A},{W1B})")
    sql(f"DELETE FROM ab01 WHERE aab001 IN ({B1},{B2})")
    sql(f"DELETE FROM tj0f WHERE aaa030={TJU} AND aae002={YM}")
    res = sql(f"SELECT (SELECT count(*)::text FROM tc90 WHERE atc900={T90})||"
              f"(SELECT count(*)::text FROM tc9u WHERE atc9u0={U1})||"
              f"(SELECT count(*)::text FROM tc9w3 WHERE atc9w0={W3})||"
              f"(SELECT count(*)::text FROM tc9w1 WHERE atc9w0 IN ({W1A},{W1B}))||"
              f"(SELECT count(*)::text FROM ab01 WHERE aab001 IN ({B1},{B2}))||"
              f"(SELECT count(*)::text FROM tj0f WHERE aaa030={TJU} AND aae002={YM})")
    check("Z1-残0-七表", res == "000000", f"残={res}")

npass = sum(1 for _, ok, _ in RESULTS if ok)
print(f"\n==== probe551_api {PGMODE}: {npass}/{len(RESULTS)} ====")
sys.exit(0 if npass == len(RESULTS) else 1)
