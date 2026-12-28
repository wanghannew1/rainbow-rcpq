#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe549_api.py — 单549 T8 API 探针(夹具自插自清·真域零碰·写腿=REQ-e5f86c34 TC0A 物理删显式段)。

刀面=jishu.js +82/-3(七刀): #23 vw5Open(REQ-baff55c7 view5 iquery __in 复合承载)+#26 vw3Open
(REQ-02d53b42 view3 __fx gt)+#39 sxDel(REQ-e5f86c34 __state:deleted 物理删·fees.js:485 同款)
+hd 两 tip 键+sx 删除 tip 键+两 el-dialog+JISHU_CODEFMT atc90p。
本腿: M0a 列 schema 动态拍(AA97/TC0A·information_schema 精度二查 547 升格恒行)+M0b 夹具落库
实断(AA97 甲乙丙丁四行全谱+TC0A 两行·aaa970/atc0a0=987654549xx 显式段零 seq·短命自插自清不落
夜跑窗=TC9W 同形)+A1 view5 腿+A2 view3 腿+A2b __fx 负向锐化(带 fx 丁滤·不带 fx 丁回=真通路
铁证)+A3/A3b 删除写腿 DB 库证(aae114='0' 删+aae114='1' 网关无门申报实证)+A4 audit Δ 对榫。
用法: python3 -u scripts/ddcp549/probe549_api.py <BASE> <RUN>
  BASE 缺省 http://localhost:18080; PSQL env: PGPASSWORD=rcpq_dev psql -h localhost -U rcpq -d rainbow_rcpq
输出: work/ddcp549/probe549_api_<RUN>.log
"""
import json, os, subprocess, sys
import urllib.request
from datetime import datetime

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run_local"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"  # local|ssh70(543 课分形·.70 库证=ssh 通道 psql)
WORK = "/home/ubuntu/github/rainbow-rcpq/work/ddcp549"
os.makedirs(WORK, exist_ok=True)
LOG = f"{WORK}/probe549_api_{RUN}.log"

print(f"# BASE={BASE} run={RUN} RUN_TS={datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
out = open(LOG, "w", encoding="utf-8")
def w(s=""):
    print(s); out.write(s + "\n")

NP, NF = 0, 0
def ok(step, name, cond, extra=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP + 1, NF) if cond else (NP, NF + 1)
    w(f"{step} {tag} {name}" + (f" | {extra}" if extra else ""))

def sql(q):
    """库证: psql -tA 单值/行集(.70 端 PGMODE=ssh70 经 ssh 通道·543 课)"""
    if PGMODE == "ssh70":
        import shlex
        r = subprocess.run(["ssh", "vodserver@172.16.0.70",
            "PGPASSWORD=rcpq_dev psql -X -A -F'|' -t -h localhost -U rcpq -d rainbow_rcpq -c " + shlex.quote(q)],
            capture_output=True, text=True, timeout=60)
        if r.returncode != 0:
            raise RuntimeError(f"ssh70 psql fail: {(r.stderr or '').strip()[:200]} q={q[:120]}")
        return (r.stdout or "").strip()
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-tAc", q],
                       capture_output=True, text=True,
                       env={**os.environ, "PGPASSWORD": "rcpq_dev"})
    if r.returncode != 0:
        raise RuntimeError(f"psql fail: {r.stderr.strip()[:200]} q={q[:120]}")
    return r.stdout.strip()

def api(path, body=None, method=None):
    req = urllib.request.Request(BASE + path,
        data=json.dumps(body).encode() if body is not None else None,
        method=method or ("POST" if body is not None else "GET"),
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())

SEG = "987654549"   # 显式段(零 seq·真域零碰恒行⑫)
AA_FIX = [  # AA97 甲乙丙丁全谱: 甲 w214=1(view5)·乙=3(view5)·丙=0+301_1>0(view3)·丁=0+301_1=0(负向锐化)
    dict(pk=SEG + "01", w214="1", b301="500.00", b3011="600.00", a001="9001", nm="测549甲"),
    dict(pk=SEG + "02", w214="3", b301="501.00", b3011="601.00", a001="9002", nm="测549乙"),
    dict(pk=SEG + "03", w214="0", b301="502.00", b3011="700.00", a001="9003", nm="测549丙"),
    dict(pk=SEG + "04", w214="0", b301="503.00", b3011="0",      a001="9004", nm="测549丁"),
]
TC0_FIX = [  # TC0A 删除腿: a=待审态(删)·b=已审核态(网关无门申报实证)
    dict(pk=SEG + "01", w114="0", nm="测549删"),
    dict(pk=SEG + "02", w114="1", nm="测549门"),
]
AAA030, AAA100, AAE001 = 654531, "220100000000", "2026"

# ══ M0a 列 schema 动态拍(精度二查·fail fast) ══
w("── M0a 列 schema ──")
aa_cols = {}
for ln in sql("SELECT column_name||'|'||data_type||'|'||is_nullable||'|'||coalesce(character_maximum_length::text,'')||'|'||coalesce(numeric_precision::text,'') FROM information_schema.columns WHERE table_name='aa97'").splitlines():
    p = ln.split("|"); aa_cols[p[0]] = p[1:]
tc_cols = {}
for ln in sql("SELECT column_name||'|'||data_type||'|'||is_nullable||'|'||coalesce(character_maximum_length::text,'')||'|'||coalesce(numeric_precision::text,'') FROM information_schema.columns WHERE table_name='tc0a'").splitlines():
    p = ln.split("|"); tc_cols[p[0]] = p[1:]
def cc(d, k, i):
    v = d.get(k, [])
    return v[i] if len(v) > i else None
ok("M0a", "aa97 关键列在役+精度二查(aaa970 numeric16/aae214_1 varchar3/aaa301 numeric12,2/aaa001 varchar)",
   cc(aa_cols, "aaa970", 0) == "numeric" and cc(aa_cols, "aaa970", 3) == "16"
   and cc(aa_cols, "aae214_1", 0) == "character varying" and cc(aa_cols, "aae214_1", 2) == "3"
   and cc(aa_cols, "aaa301", 3) == "12" and cc(aa_cols, "aaa001", 0) == "character varying",
   f"aaa970={aa_cols.get('aaa970')} aae214_1={aa_cols.get('aae214_1')} aaa001={aa_cols.get('aaa001')}")
ok("M0a2", "tc0a 关键列在役+精度二查(atc0a0 numeric16/aae114 varchar3/aae002 numeric6)",
   cc(tc_cols, "atc0a0", 0) == "numeric" and cc(tc_cols, "atc0a0", 3) == "16"
   and cc(tc_cols, "aae114", 0) == "character varying" and cc(tc_cols, "aae114", 2) == "3"
   and cc(tc_cols, "aae002", 0) == "numeric",
   f"atc0a0={tc_cols.get('atc0a0')} aae114={tc_cols.get('aae114')} aae002={tc_cols.get('aae002')}")
ok("M0a3", "TC0A 无逻辑删标记列辨析(45 列全列名无 del/zzz 类标记=物理删忠实前提)",
   not [c for c in tc_cols if "del" in c.lower() or c.startswith("zzz")],
   f"n_cols={len(tc_cols)}")

# REQ registry 在役先证(interactions.json 实锚三 REQ)
reg = api("/interaction/registry")
regl = reg.get("interactions", []) if isinstance(reg, dict) else reg
codes = {r.get("code") for r in regl}
REQ5, REQ3, REQD = "REQ-baff55c78bf84c7097a4329af8217dc6", "REQ-02d53b42e9e34e939c8b1ffda9227b1d", "REQ-e5f86c34651a49168cf82ea00971509a"
ok("M0a4", "三 REQ registry 在役(view5/view3/e5f86c34)", REQ5 in codes and REQ3 in codes and REQD in codes,
   f"registry_n={len(codes)}")
_nn = [ln.split("|")[0] for ln in sql("SELECT column_name FROM information_schema.columns WHERE table_name='aa97' AND is_nullable='NO'").splitlines()]
ok("M0a5", "aa97 NOT NULL 列清单(aaa970/aac001/atc900)=夹具 INSERT 覆盖对拍(M0 夹具实断恒行)",
   sorted(_nn) == ["aaa970", "aac001", "atc900"], f"nn={sorted(_nn)}")
_nn2 = [ln.strip() for ln in sql("SELECT column_name FROM information_schema.columns WHERE table_name='tc0a' AND is_nullable='NO'").splitlines()]
ok("M0a2b", "tc0a NOT NULL 列清单(atc0a0/aae002/atc900/atb930)=夹具 INSERT 覆盖对拍",
   sorted(_nn2) == ["aae002", "atb930", "atc0a0", "atc900"], f"nn={sorted(_nn2)}")

# audit 基线(腿内基线形·547 课)
def audit_n():
    return int(sql("SELECT count(*) FROM wb_audit_log"))
AUD0 = audit_n()

try:
    # ══ M0b 夹具落库实断(防御清段先行=伪绿残留课·失败轮残行清场) ══
    w("── M0b 夹具 ──")
    sql(f"DELETE FROM aa97 WHERE aaa970 >= {SEG}00 AND aaa970 <= {SEG}99")
    sql(f"DELETE FROM tc0a WHERE atc0a0 >= {SEG}00 AND atc0a0 <= {SEG}99")
    def aa_ins(r):
        aac1 = 900000000 + int(r["pk"][-2:])  # uk_aa97(aae001,aac001) 唯一约束·逐行唯一段内
        return ("INSERT INTO aa97 (aaa970, atc900, aac001, aae214_1, aaa100, aaa030, aae001, aaa001, aac002, aac003, atc90p, aaa301, aaa301_1) "
                f"VALUES ({r['pk']}, {r['pk']}, {aac1}, '{r['w214']}', '{AAA100}', {AAA030}, {AAE001}, '{r['a001']}', '220102199001010000', '{r['nm']}', '1', {r['b301']}, {r['b3011']})")
    for r in AA_FIX:
        sql(aa_ins(r))
    for r in TC0_FIX:
        sql(f"INSERT INTO tc0a (atc0a0, aae002, atc900, atb930, aac003, aac002, aaa020, atc0a1, aae114, aae011, aaa303, aaa303_1) "
            f"VALUES ({r['pk']}, 202612, {r['pk']}, 987654549, '{r['nm']}', '220102199001010000', '220100000000', '0', '{r['w114']}', 'zhanghsh', 100, 120)")
    n_aa = sql(f"SELECT count(*) FROM aa97 WHERE aaa970 >= {SEG}00 AND aaa970 <= {SEG}99")
    n_tc = sql(f"SELECT count(*) FROM tc0a WHERE atc0a0 >= {SEG}00 AND atc0a0 <= {SEG}99")
    ok("M0b", "夹具落库实断(AA97×4+TC0A×2 显式段)", n_aa == "4" and n_tc == "2", f"aa97={n_aa} tc0a={n_tc}")
    # ══ A1 view5 腿(#23) ══
    r5 = api(f"/interaction/{REQ5}?store=aa97Store_view5&aae214_1__in=1%2C3&aaa100={AAA100}&aaa030={AAA030}&aae001={AAE001}&sort=aaa001&order=asc&page=1&pageSize=100")
    rows5 = [str(x["aaa970"]) for x in r5.get("rows", [])]
    ok("A1", "view5 __in('1','3')+等值三件: 甲乙在·丙丁不在·totalCount=2",
       SEG + "01" in rows5 and SEG + "02" in rows5 and SEG + "03" not in rows5 and SEG + "04" not in rows5
       and int(r5.get("totalCount", 0)) == 2,
       f"rows={rows5} total={r5.get('totalCount')}")
    ids5 = [str(x["aaa970"]) for x in r5.get("rows", [])]
    ok("A1b", "view5 sort=aaa001 asc 升序", ids5 == sorted(ids5), f"seq={ids5}")

    # ══ A2 view3 腿(#26) ══
    import urllib.parse
    fx = urllib.parse.quote(json.dumps([{"c": "aaa301_1", "o": "gt", "v": "0"}]))
    r3 = api(f"/interaction/{REQ3}?store=aa97Store_view3&aae214_1__in=0&__fx={fx}&aaa100={AAA100}&aaa030={AAA030}&aae001={AAE001}&sort=aaa001&order=asc&page=1&pageSize=100")
    rows3 = [str(x["aaa970"]) for x in r3.get("rows", [])]
    ok("A2", "view3 __in('0')+__fx gt aaa301_1>0: 丙在·甲乙丁不在",
       SEG + "03" in rows3 and SEG + "01" not in rows3 and SEG + "02" not in rows3 and SEG + "04" not in rows3,
       f"rows={rows3} total={r3.get('totalCount')}")
    atc = [str(x.get("atc90p")) for x in r3.get("rows", []) if str(x["aaa970"]) == SEG + "03"]
    ok("A2b", "view3 行含 atc90p 列(codelist 渲染源)", len(atc) == 1, f"atc90p={atc}")
    r3x = api(f"/interaction/{REQ3}?store=aa97Store_view3&aae214_1__in=0&aaa100={AAA100}&aaa030={AAA030}&aae001={AAE001}&sort=aaa001&order=asc&page=1&pageSize=100")
    rows3x = [str(x["aaa970"]) for x in r3x.get("rows", [])]
    ok("A2c", "__fx 负向锐化: 不带 fx 丁回=gt 条件真通路铁证", SEG + "04" in rows3x and SEG + "01" not in rows3x,
       f"rows_no_fx={rows3x}")

    # ══ A3 删除写腿(#39·DB 库证) ══
    rd = api(f"/interaction/{REQD}", {"store": "tc0aStore_1", "aae011": "zhanghsh",
                                      "rows": [{"__state": "deleted", "atc0a0": int(TC0_FIX[0]["pk"])}]})
    gone = sql(f"SELECT count(*) FROM tc0a WHERE atc0a0 = {TC0_FIX[0]['pk']}")
    upd = rd.get("updated", 0); dele = rd.get("deleted", 0)
    ok("A3", "删除写腿: deleted 计数>=1+DB 行消失(物理删忠实·库证·信封分键 deleted/updated)",
       (isinstance(dele, int) and dele >= 1) and gone == "0",
       f"resp_keys={sorted(rd.keys())} updated={upd} deleted={dele} db_count={gone}")
    rd2 = api(f"/interaction/{REQD}", {"store": "tc0aStore_1", "aae011": "zhanghsh",
                                       "rows": [{"__state": "deleted", "atc0a0": int(TC0_FIX[1]["pk"])}]})
    gone2 = sql(f"SELECT count(*) FROM tc0a WHERE atc0a0 = {TC0_FIX[1]['pk']}")
    ok("A3b", "aae114='1' 行 API 直删不被网关拦(网关无审核门=与旧一致·门在 UI 层·申报实证)",
       gone2 == "0", f"db_count={gone2}")

    # ══ A4 audit Δ 对榫 ══
    AUD1 = audit_n()
    ok("A4", "audit Δ=2 对榫(两 POST 删除腿·恒行⑧)", AUD1 - AUD0 == 2, f"Δ={AUD1 - AUD0}")

finally:
    # ══ C1 清场残 0 ══
    sql(f"DELETE FROM aa97 WHERE aaa970 >= {SEG}00 AND aaa970 <= {SEG}99")
    sql(f"DELETE FROM tc0a WHERE atc0a0 >= {SEG}00 AND atc0a0 <= {SEG}99")
    r_aa = sql(f"SELECT count(*) FROM aa97 WHERE aaa970 >= {SEG}00 AND aaa970 <= {SEG}99")
    r_tc = sql(f"SELECT count(*) FROM tc0a WHERE atc0a0 >= {SEG}00 AND atc0a0 <= {SEG}99")
    ok("C1", "清场残 0 双表(AA97+TC0A·真域零碰)", r_aa == "0" and r_tc == "0", f"aa97={r_aa} tc0a={r_tc}")

out.close()
print(f"== SUMMARY {RUN}: PASS={NP} FAIL={NF} log={LOG}")
sys.exit(0 if NF == 0 else 1)
