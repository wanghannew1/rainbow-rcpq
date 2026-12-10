# -*- coding: utf-8 -*-
"""probe341.py — 单341 TB90 ghost 清偿第二波(340 裁①②兑现批·T1 VIEW 族+T2 DRILL 族)T3 双层实弹
(337/339 形制延续段·新形制第五波: 脚本居 scripts/ddcp341/·盘档落 work/ddcp341/)。

承重设计: 夹具 ghost 全链 G1(tb90 bae_void='1'·atb90r='2'·aae100='1'·atb907=当月15)+G93(tb93)+
GC(tc90 atb900=G1·atb90r='5' 不入在册计数)——三面证明=①T1 视图滤: v_ab01_tb90_tb93/v_tc90_tb90_tb93
夹具域 0 行·全库行集恒 1321/52795(夹具在场=pre-filter 形本会 +1)②T2 计数/钻取滤: W1 八计数 a=1/b=2
(unfiltered 反事实 2/3·delta=1 ghost)+drill tb90/tb901 窗 ghost 不现③基表链反事实(CF-join)=1 行
(=pre-filter 世界形态)。LIVE 行 L1/L2(bae_void 缺省 '0')为活对照=滤网不伤活行。

腿册:
  S0  带定界重入自清(900034300-4399 带+FX 900000931 经办人域·333/335 canonical 夹具人复用=重入自清形)
      +夹具 9e8 显式键(零序列消耗)+T0 census 先拍后插(323 课)+seq T0 快照
  S0-recompute  同数据复算(a/b=滤后新形 IN 子查询·c/e4/d/f/h=335 同形零动面)·EXP==夹具设计值互恰
  CF1/CF2   unfiltered 反事实(a 窗=2 b 窗=3·v_ab01_tb90 视图本批零动=G1 穿视图·delta=1 ghost 承重)
  CFJ1/CFJ2 基表链反事实(视图 A/B 四/三表基 join=G1 链 1 行=pre-filter 世界形态)
  W1  写腿 POST /proc/PKG_RCPQ_TJ.PRC_WARM_SUGGESTION prm_aae011='900000931'(三闸字面硬断言)
      →tj016 八计数逐列==EXP(a=1=滤后·若回退旧形则 2→FAIL 可见)
  D1  drill tb90 窗(firstOf(1))=恰 L1·G1 不现(aab004 逐断)
  D2  drill tb901 窗(firstOf(2))=恰 L1+L2·G1 不现
  D3  drill tc901 窗=恰 TC1(零动面回归腿·GC r='5' 不入)
  D4  drill tb93 窗=0(零动面·无 tb96 夹具)
  RV1-RV4  T1 承载四面回归(tdda/tddc/tddb/tddbExpCsv 各一绿·生产域 ≥1 行)
  RV1b/RV5b/RV6  夹具域鬼行不现(tdda aab001=G 链→0·tdic atb900=G1→0·NB_DLGS.tb93 atb930=G93→0
      =census :47 DRILL 面经 T1 视图滤自动清偿腿)
  RV5 tdic 生产域 ≥1 行(候选 B 承载面回归)
  VA/VB  全库行集恒断言(1321/52795·夹具在场=无膨胀)
  W2  负支 prm_aae011=BAIT(诱饵无 sys_org_user_unit 行)→appCode=-1 零写面
  AU  audit 留痕: proc 前后 delta=+2(W1+W2·interaction/drill GET 读面零留痕=probe339 AU 全零先例)
  SX  同步面口径: /sync/tables 夹具表在册性如实申报
  S9  终清+SWEEP 全零+seq 账平(audit+2 余十一零)
运行: python3 scripts/ddcp341/probe341.py (自仓根可复跑·stdout-only, 盘档由落盘另录)
前置: T1 视图 DDL 已执行+T2 四腿已构建重启(app40 三证=work/ddcp341/341_runtime_three_proofs.log)
"""
import json, pathlib, subprocess, sys, time, urllib.parse, urllib.request
from datetime import date, timedelta

OUT = pathlib.Path("/home/ubuntu/github/rainbow-rcpq/work/ddcp341")
BASE = "http://localhost:8080"
FX = "900000931"          # 夹具经办人 aae011(=三闸字面·333/335 canonical 复用·重入自清形)
BAIT = "900000942"        # 负支诱饵用户(无 sys_org_user_unit 行)
AAB = 900034301           # ab01 单位(341 带)
L1, L2 = 900034311, 900034312   # tb90 活对照两行(当月15/下月15·bae_void 缺省 '0')
G1 = 900034313            # tb90 ghost 行(bae_void='1'·atb90r='2'·qxcl 取消后真形)
G93 = 900034321           # tb93 ghost 链结算单元(atb900=G1)
GC = 900034331            # tc90 ghost 链(atb900=G1·atb930=G93·atb90r='5' 不入在册计数)
TC1 = 900034332           # tc90 活行(r='3'·atc90d=当月15→c/e4 窗)
Q_TDDA = "REQ-tdda_cont-tb90Store-Q"
Q_TDDC = "REQ-tddc_cont-tb90Store-Q"
Q_TDDB = "REQ-tddb_cont-tb90Store-Q"
Q_TDIC = "REQ-a7e07973764549e49c7ff812819e380d"
Q_NB93 = "REQ-bfc06df22aa84cbca2a4bb93f93ad76c"
PROC = "PKG_RCPQ_TJ.PRC_WARM_SUGGESTION"
TODAY = date.today()

S = {}

def psql(sql):
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq",
                        "-t", "-A", "-F", "|", "-c", sql],
                       capture_output=True, text=True, timeout=60,
                       env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    return r.stdout.strip() + (("PGERR:" + r.stderr.strip()[:200]) if r.returncode != 0 else "")

def check(tag, ok, detail):
    print(f"[{'PASS' if ok else 'FAIL'}] {tag} :: {detail}")
    S[tag] = ok

def post_proc(prm):
    req = urllib.request.Request(
        f"{BASE}/proc/{urllib.parse.quote(PROC)}",
        data=json.dumps({"prm_aae011": prm}).encode(),
        headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read().decode())

def rows_of(req, **kw):
    q = urllib.parse.urlencode(kw)
    with urllib.request.urlopen(f"{BASE}/interaction/{req}?{q}", timeout=120) as r:
        j = json.loads(r.read().decode())
    return j.get("rows") or []

def get_json(url):
    with urllib.request.urlopen(url, timeout=120) as r:
        return json.loads(r.read().decode())

# ── 相对日期(335 形) ──
def dom(months):
    y, m = TODAY.year, TODAY.month + months
    y += (m - 1) // 12; m = (m - 1) % 12 + 1
    return date(y, m, 1)
def sam(months):  # 下 N 月同日(335 勘正后语义=TRUNC(ADD_MONTHS(SYSDATE,N)))
    y, m = TODAY.year, TODAY.month + months
    y += (m - 1) // 12; m = (m - 1) % 12 + 1
    dd = min(TODAY.day, [31, 29 if y % 4 == 0 and (y % 100 != 0 or y % 400 == 0) else 28,
                         31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1])
    return date(y, m, dd)
M1, M2, M4 = dom(1), dom(2), dom(4)
S3, S6 = sam(3), sam(6)              # 达龄基日(f3/f6 腿=同日·335 勘正形)
D15 = dom(0) + timedelta(days=14)    # 当月15(ghost+L1 到期日)
NX15 = dom(1) + timedelta(days=14)   # 下月15(L2 到期日·b 窗+tb901 窗)
FAR = dom(36)
AGE_YOUNG = TODAY - timedelta(days=30 * 365)

# ══ S0 重入自清+夹具+基线(带定界·T0 先拍后插=323 课) ══
FIX_TABLES = ["sys_org_user_unit", "ab01", "tb90", "tb93", "tc90", "tj016"]
for sql in [
    f"DELETE FROM tj016 WHERE aae011='{FX}'",
    f"DELETE FROM sys_org_user_unit WHERE aae011='{FX}'",
    f"DELETE FROM tc90 WHERE atc900 IN ({GC},{TC1})",
    f"DELETE FROM tb93 WHERE atb930={G93}",
    f"DELETE FROM tb90 WHERE atb900 IN ({L1},{L2},{G1}) OR aab001={AAB}",
    f"DELETE FROM ab01 WHERE aab001={AAB} OR bae011='{FX}'",
]:
    psql(sql)
T0 = {t: psql(f"SELECT count(*) FROM {t}") for t in FIX_TABLES}
AU0 = int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='proc:{PROC}'"))
ok_ins = all(not psql(sql).startswith("PGERR") for sql in [
    f"""INSERT INTO sys_org_user_unit (account, aae011, aae019, aae017, aae020, aae022, isleader)
        VALUES ('u9341', '{FX}', '夹具经办341', '4101', '吉林省彩虹人才开发咨询服务有限公司', '410100000000', '0')""",
    f"""INSERT INTO ab01 (aab001, aab004, bae011)
        VALUES ({AAB}, '夹具单位甲341', '{FX}')""",
    f"""INSERT INTO tb90 (atb900, aab001, aab004, atb904, atb906, atb907, aae100, atb90r, bae011, bae_void)
        VALUES ({L1}, {AAB}, '夹具单位甲341', '01', '{D15}', '{D15}', '1', '3', '{BAIT}', '0')""",
    f"""INSERT INTO tb90 (atb900, aab001, aab004, atb904, atb906, atb907, aae100, atb90r, bae011, bae_void)
        VALUES ({L2}, {AAB}, '夹具单位乙341', '01', '{NX15}', '{NX15}', '1', '3', '{BAIT}', '0')""",
    f"""INSERT INTO tb90 (atb900, aab001, aab004, atb904, atb906, atb907, aae100, atb90r, bae011, bae_void)
        VALUES ({G1}, {AAB}, '夹具ghost单位341', '01', '{D15}', '{D15}', '1', '2', '{BAIT}', '1')""",
    f"""INSERT INTO tb93 (atb930, atb931, atb900, aab001)
        VALUES ({G93}, '夹具ghost结算单元341', {G1}, {AAB})""",
    f"""INSERT INTO tc90 (atc900, aab001, aac002, aac003, aac004, aac006, aae00p, aac008,
         atb90r, atc90a, atc90x, atc90b, atc90c, atc90d, atb930, atb900) VALUES
        ({GC}, {AAB}, '{GC}', '夹ghost员341', '1', '{AGE_YOUNG}', '1', NULL, '5', '1',
         '夹具ghost结算单元341', '{FAR}', '{FAR}', '{FAR}', {G93}, {G1})""",
    f"""INSERT INTO tc90 (atc900, aab001, aac002, aac003, aac004, aac006, aae00p, aac008,
         atb90r, atc90a, atc90x, atc90b, atc90c, atc90d, atb930, atb900) VALUES
        ({TC1}, {AAB}, '{TC1}', '夹C员341', '1', '{AGE_YOUNG}', '1', NULL, '3', '1',
         '夹具ghost结算单元341', '{D15}', '{D15}', '{D15}', NULL, NULL)""",
])
SEQS = ["seq_tb91_atb910", "seq_tc90_list_ikey", "seq_tc90_atc900", "seq_tc93_atc930",
        "seq_tb99_atb990", "wb_audit_log_id_seq", "seq_tb96_atb960", "seq_tb97_atb970",
        "seq_tb9a_atb9a0", "seq_aa04_aaa040", "seq_sys_baz001", "seq_sys_baz002"]
SEQ0 = {s: int(psql(f"SELECT last_value FROM {s}") or 0) for s in SEQS}
band = psql(f"SELECT (SELECT count(*) FROM sys_org_user_unit WHERE aae011='{FX}')"
            f" || '|' || (SELECT count(*) FROM ab01 WHERE aab001={AAB})"
            f" || '|' || (SELECT count(*) FROM tb90 WHERE atb900 IN ({L1},{L2},{G1}))"
            f" || '|' || (SELECT count(*) FROM tb93 WHERE atb930={G93})"
            f" || '|' || (SELECT count(*) FROM tc90 WHERE atc900 IN ({GC},{TC1}))"
            f" || '|' || (SELECT count(*) FROM tj016 WHERE aae011='{FX}')")
check("S0-base", ok_ins and band == "1|1|3|1|2|0",
      f"夹具六域带={band}(预期 1|1|3|1|2|0·L1/L2 活对照+G1 ghost 链)·ins_ok={ok_ins}·T0={json.dumps(T0)}"
      f"·audit_pre={AU0}·M1={M1}/M2={M2}/M4={M4}")
if not (ok_ins and band == "1|1|3|1|2|0"):
    print("ABORT: S0 夹具带不齐(fail-fast·不进写面)"); sys.exit(1)

# 同数据复算(a/b=滤后新形 IN 子查询·341 T2 逐字·c/e4/d/f/h=335 同形零动面)
aa99 = psql("SELECT aaa993||'|'||aaa994 FROM aa99 WHERE aaa991='2'")
W_AGE_WOMAN, W_AGE_MAN = aa99.split("|")
def cnt(sql):
    v = psql(sql); assert v and not v.startswith("PGERR"), f"recompute err: {sql[:60]} -> {v[:80]}"
    return int(v)
GHOST = "AND atb900 IN (SELECT atb900 FROM tb90 WHERE bae_void='0')"
EXP = {
    "atj016a": cnt(f"SELECT count(*) FROM v_ab01_tb90 WHERE aae100='1' AND atb907<'{M1}'::date AND aaz011='{FX}' {GHOST}"),
    "atj016b": cnt(f"SELECT count(*) FROM v_ab01_tb90 WHERE aae100='1' AND atb907<'{M4}'::date AND aaz011='{FX}' {GHOST}"),
    "atj0161": cnt(f"SELECT count(*) FROM v_tc90 WHERE atb90r='3' AND atc90d<'{M1}'::date AND aaz011='{FX}'"),
    "atj016c": cnt(f"SELECT count(*) FROM v_tc90 WHERE atb90r='3' AND atc90d<'{M4}'::date AND aaz011='{FX}'"),
    "atj0162": cnt(f"""SELECT count(*) FROM v_tc90 WHERE atb90r='3' AND aae00p IN ('1','5')
        AND (position('80' in aac008)=0 OR aac008 IS NULL)
        AND (((position('80' in aac008)=0 OR aac008 IS NULL) AND aac004='1' AND (CURRENT_DATE - aac006::date)::numeric/365.0 >= {W_AGE_MAN})
          OR ((position('80' in aac008)=0 OR aac008 IS NULL) AND aac004='2' AND (CURRENT_DATE - aac006::date)::numeric/365.0 >= {W_AGE_WOMAN}))
        AND aaz011='{FX}'"""),
    "atj016d": cnt(f"""SELECT count(*) FROM v_tc90 WHERE atb90r='3' AND aae00p IN ('1','5')
        AND (position('80' in aac008)=0 OR aac008 IS NULL)
        AND ((aac004='1' AND ('{S3}'::date - aac006::date)::numeric/365.0 >= {W_AGE_MAN})
          OR (aac004='2' AND ('{S3}'::date - aac006::date)::numeric/365.0 >= {W_AGE_WOMAN}))
        AND aaz011='{FX}'"""),
    "atj016f": cnt(f"""SELECT count(*) FROM v_tc90 WHERE atb90r='3' AND aae00p IN ('1','5')
        AND (position('80' in aac008)=0 OR aac008 IS NULL)
        AND ((aac004='1' AND ('{S6}'::date - aac006::date)::numeric/365.0 >= {W_AGE_MAN})
          OR (aac004='2' AND ('{S6}'::date - aac006::date)::numeric/365.0 >= {W_AGE_WOMAN}))
        AND aaz011='{FX}'"""),
    "atj0164": cnt(f"SELECT count(*) FROM v_ab01_tb96 WHERE atb96z='1' AND aaz011='{FX}'"),
}
WANT = {"atj016a": 1, "atj016b": 2, "atj0161": 1, "atj016c": 1,
        "atj0162": 0, "atj016d": 0, "atj016f": 0, "atj0164": 0}
lit_ok = EXP == WANT
check("S0-recompute", lit_ok,
      f"同数据复算(a/b=滤后 IN 形)={json.dumps(EXP)}·夹具设计值={json.dumps(WANT)}·互恰={lit_ok}"
      f"·aa99 aaa993/994={aa99}(女前/男后=净发现④恒行)·达龄窗 d/f=0(无老龄夹具·335 已钉界)")
if not lit_ok:
    print("ABORT: 复算与夹具设计值不互恰(fail-fast·夹具边界失稳不进写面)"); sys.exit(1)

# ══ CF unfiltered 反事实(v_ab01_tb90 本批零动=G1 穿视图·pre-filter 世界形态) ══
cfa = cnt(f"SELECT count(*) FROM v_ab01_tb90 WHERE aae100='1' AND atb907<'{M1}'::date AND aaz011='{FX}'")
cfb = cnt(f"SELECT count(*) FROM v_ab01_tb90 WHERE aae100='1' AND atb907<'{M4}'::date AND aaz011='{FX}'")
check("CF1-unfiltered-a", cfa == 2,
      f"unfiltered a 窗={cfa}(预期 2=L1+G1·滤后 EXP_a=1→delta=1 ghost=裁②计数膨胀真缺口实锚)")
check("CF2-unfiltered-b", cfb == 3,
      f"unfiltered b 窗={cfb}(预期 3=L1+L2+G1·滤后 EXP_b=2→delta=1 ghost)")
cfj1 = cnt(f"SELECT count(*) FROM ab01 a, tb90 t, tb93 s WHERE a.aab001=t.aab001 AND s.atb900=t.atb900 AND t.atb900={G1}")
cfj2 = cnt(f"SELECT count(*) FROM ab01 a, tb90 t, tb93 s, tc90 c WHERE a.aab001=t.aab001 AND s.atb900=t.atb900"
           f" AND c.atb900=t.atb900 AND c.atb930=s.atb930 AND c.aab001=a.aab001 AND t.atb900={G1}")
check("CFJ1-basejoin-A", cfj1 == 1, f"视图 A 基表链反事实={cfj1}(预期 1=pre-filter 世界 G1 行在)")
check("CFJ2-basejoin-B", cfj2 == 1, f"视图 B 四表基表链反事实={cfj2}(预期 1=G1+G93+GC+AAB 全链)")

# ══ W1 写腿(三闸值级硬断言: 写面体 prm_aae011==夹具人字面 否则 ABORT) ══
BODY_PRM = FX
if BODY_PRM != FX:
    print("ABORT: 三闸 900000931 违越"); sys.exit(1)
bait_user = psql(f"SELECT count(*) FROM sys_org_user_unit WHERE aae011='{BAIT}'")
if bait_user != "0":
    print(f"ABORT: 诱饵键 {BAIT} 在 sys_org_user_unit 有真行({bait_user})·W2 会误写"); sys.exit(1)
r1 = post_proc(BODY_PRM)
w1_ok = str(r1.get("appCode")) == "1"
row = psql(f"SELECT atj016a||'|'||atj016b||'|'||atj0161||'|'||atj016c||'|'||atj0162||'|'||atj016d||'|'||atj016f||'|'||atj0164"
           f" || '|' || count(*) OVER () FROM tj016 WHERE aae011='{FX}'")
got = dict(zip(["atj016a", "atj016b", "atj0161", "atj016c", "atj0162", "atj016d", "atj016f", "atj0164"],
               [int(x) for x in row.split("|")[:8]])) if row else {}
rows_n = int(row.split("|")[8]) if row else 0
wid = psql(f"SELECT id FROM tj016 WHERE aae011='{FX}'")
check("W1-write-counts", w1_ok and rows_n == 1 and got == EXP,
      f"appCode={r1.get('appCode')}·tj016 夹具人行 {rows_n} 行·8 计数={json.dumps(got)}·预期={json.dumps(EXP)}"
      f"(HHMMSS id={wid}·a=1/b=2=滤后·若后端回退无滤旧形则 a=2/b=3→FAIL 可见=裁②兑现活证)")

# ══ D1-D4 钻取窗(T2 滤网面+零动面回归) ══
def drill(kind, aae=FX, leader="0"):
    return get_json(f"{BASE}/wb/tdna-drill?kind={kind}&aae011={aae}&isleader={leader}")
r = drill("tb90")
check("D1-drill-tb90", len(r) == 1 and r[0].get("aab004") == "夹具单位甲341"
      and str(r[0].get("atb907", "")).startswith(D15.isoformat()),
      f"行数={len(r)}(预期 1=恰 L1·G1 不现=裁② tb90 窗滤网活证)·首行 aab004={r[0].get('aab004') if r else None}")
r = drill("tb901")
units = sorted(x.get("aab004") or "" for x in (r or []))
check("D2-drill-tb901", len(r) == 2 and units == ["夹具单位乙341", "夹具单位甲341"],
      f"行数={len(r)}(预期 2=恰 L1+L2·G1 不现=inline join 腿 t.bae_void 滤网活证)·两行={units}")
r = drill("tc901")
check("D3-drill-tc901", len(r) == 1 and r[0].get("aac003") == "夹C员341",
      f"行数={len(r)}(预期 1=零动面回归·GC r='5' 不入在册窗)·首行={r[0].get('aac003') if r else None}")
r = drill("tb93")
check("D4-drill-tb93", len(r) == 0,
      f"行数={len(r)}(预期 0=零动面·无 tb96 夹具)")

# ══ RV T1 承载四面回归+夹具域鬼行不现 ══
rv1 = rows_of(Q_TDDA, store="v_ab01_tb90_tb93Store_L", page=1, pageSize=5)
check("RV1-tdda-prod", len(rv1) >= 1,
      f"tdda 查询腿 rows={len(rv1)}(预期 ≥1·v_ab01_tb90_tb93 改后 1321 行生产域)")
rv1b = rows_of(Q_TDDA, store="v_ab01_tb90_tb93Store_L", aab001=str(AAB), page=1, pageSize=10)
check("RV1b-tdda-ghost", len(rv1b) == 0,
      f"tdda 夹具域(aab001={AAB}) rows={len(rv1b)}(预期 0·G1 链被视图滤拒·CFJ1 反事实=1)")
rv2 = rows_of(Q_TDDC, store="v_ab01_tb90_tb93Store_L", page=1, pageSize=5)
check("RV2-tddc-prod", len(rv2) >= 1, f"tddc 查询腿 rows={len(rv2)}(预期 ≥1)")
rv3 = rows_of(Q_TDDB, store="v_ab01_tb90_tb93Store_L", page=1, pageSize=5)
check("RV3-tddb-prod", len(rv3) >= 1, f"tddb 查询腿 rows={len(rv3)}(预期 ≥1)")
rv4 = rows_of(Q_TDDB, store="v_ab01_tb90_tb93Store_L", sort="aae036", page=1, pageSize=3)
check("RV4-tddbexp-prod", len(rv4) >= 1,
      f"tddbExpCsv 通道腿 rows={len(rv4)}(预期 ≥1·同 REQ 同 store=api.exportCsv :881 同源查询面·"
      f"导出=同条件拉全·census :54「同网格查询面导出」)")
rv5 = rows_of(Q_TDIC, store="v_tc90_tb90_tb93Store", page=1, pageSize=5)
check("RV5-tdic-prod", len(rv5) >= 1, f"tdic 查询腿 rows={len(rv5)}(预期 ≥1·v_tc90_tb90_tb93 改后 52795 行)")
rv5b = rows_of(Q_TDIC, store="v_tc90_tb90_tb93Store", atb900=str(G1), page=1, pageSize=10)
check("RV5b-tdic-ghost", len(rv5b) == 0,
      f"tdic 夹具域(atb900={G1}) rows={len(rv5b)}(预期 0·候选 B 滤网·CFJ2 反事实=1)")
rv6 = rows_of(Q_NB93, store="v_ab01_tb90_tb93Store", atb930=str(G93), page=1, pageSize=10)
check("RV6-nbdlgs-tb93-ghost", len(rv6) == 0,
      f"NB_DLGS.tb93 钻取窗(atb930={G93}) rows={len(rv6)}(预期 0·census :47 DRILL 面经 T1 视图滤自动清偿)")

# ══ VA/VB 全库行集恒(夹具在场=无膨胀) ══
va = cnt("SELECT count(*) FROM v_ab01_tb90_tb93")
vb = cnt("SELECT count(*) FROM v_tc90_tb90_tb93")
check("VA-viewA-count", va == 1321,
      f"v_ab01_tb90_tb93={va}(预期 1321 恒=改前基线·夹具 G1 链在场若视图未滤则 1322→FAIL 可见)")
check("VB-viewB-count", vb == 52795,
      f"v_tc90_tb90_tb93={vb}(预期 52795 恒·GC 链在场若视图未滤则 52796→FAIL 可见)")

# ══ W2 负支(诱饵值无 sys_org_user_unit 行) ══
r2 = post_proc(BAIT)
w2_ok = str(r2.get("appCode")) == "-1" and "经办人信息不正确" in str(r2.get("errMsg", ""))
left = psql(f"SELECT count(*) FROM tj016 WHERE aae011='{FX}'")
left2 = psql(f"SELECT count(*) FROM tj016 WHERE aae011='{BAIT}'")
check("W2-neg-user", w2_ok and left == "1" and left2 == "0",
      f"appCode={r2.get('appCode')}·errMsg={str(r2.get('errMsg'))[:40]}"
      f"·tj016 夹具人域={left}(预期 1 零扰动)·诱饵域={left2}(预期 0)")

# ══ AU audit 留痕 ══
AU1 = int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='proc:{PROC}'"))
check("AU-audit", AU1 - AU0 == 2,
      f"proc audit delta={AU1 - AU0}(预期 +2=W1+W2·每 POST 留痕·interaction/drill GET 读面零留痕"
      f"=probe339 AU 全零先例·夹具显式键零发号)")

# ══ SX 同步面口径 ══
try:
    st = get_json(f"{BASE}/sync/tables")
    names = {t.get("table") or t.get("tableName") or t.get("name") for t in (st if isinstance(st, list) else st.get("tables", []))}
    mem = {t: (t in names) for t in ["tb90", "tb93", "tc90", "ab01", "tj016", "sys_org_user_unit"]}
    check("SX-sync-census", True, f"/sync/tables 夹具表在册={json.dumps(mem)}(如实申报·视图不在同步面=视图非表"
          f"·T1 视图 DDL 无同步回写风险·夹具 9e8 行无 TB99 式回写)")
except Exception as e:
    check("SX-sync-census", False, f"/sync/tables 读取失败 {str(e)[:80]}")

# ══ S9 终清+SWEEP+seq 账平 ══
for sql in [
    f"DELETE FROM tj016 WHERE aae011='{FX}'",
    f"DELETE FROM sys_org_user_unit WHERE aae011='{FX}'",
    f"DELETE FROM tc90 WHERE atc900 IN ({GC},{TC1})",
    f"DELETE FROM tb93 WHERE atb930={G93}",
    f"DELETE FROM tb90 WHERE atb900 IN ({L1},{L2},{G1}) OR aab001={AAB}",
    f"DELETE FROM ab01 WHERE aab001={AAB} OR bae011='{FX}'",
]:
    psql(sql)
sweep = psql(f"SELECT (SELECT count(*) FROM sys_org_user_unit WHERE aae011='{FX}')"
             f" || '|' || (SELECT count(*) FROM ab01 WHERE aab001={AAB} OR bae011='{FX}')"
             f" || '|' || (SELECT count(*) FROM tb90 WHERE atb900 IN ({L1},{L2},{G1}) OR aab001={AAB})"
             f" || '|' || (SELECT count(*) FROM tb93 WHERE atb930={G93})"
             f" || '|' || (SELECT count(*) FROM tc90 WHERE atc900 IN ({GC},{TC1}))"
             f" || '|' || (SELECT count(*) FROM tj016 WHERE aae011='{FX}')"
             f" || '|' || (SELECT count(*) FROM v_ab01_tb90_tb93)"
             f" || '|' || (SELECT count(*) FROM v_tc90_tb90_tb93)")
check("S9-sweep", sweep == "0|0|0|0|0|0|1321|52795",
      f"SWEEP 八域={sweep}(预期 0|0|0|0|0|0|1321|52795·夹具全清+视图行集清后复归基线=终态恒)")
SEQ1 = {s: int(psql(f"SELECT last_value FROM {s}") or 0) for s in SEQS}
delta = {s: SEQ1[s] - SEQ0[s] for s in SEQS}
nz = {s: d for s, d in delta.items() if d != 0}
check("S9-seq", nz == {"wb_audit_log_id_seq": 2},
      f"seq 账平={json.dumps(nz)}(预期 audit+2 余十一零·夹具 9e8 显式键零发号·tj016 id=HHMMSS 非序列)")

fails = [k for k, v in S.items() if not v]
print(f"\n== probe341 {len(S) - len(fails)}/{len(S)} " + ("ALL PASS" if not fails else f"FAIL={fails}"))
sys.exit(1 if fails else 0)
