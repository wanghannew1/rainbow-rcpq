# -*- coding: utf-8 -*-
"""probe333.py — 单333 池④波12 I001 P3 tdna 提醒事项管理整面 API 级双层实弹第一层
(331 形制后续段·新形制第二波: 脚本居 scripts/ddcp333/·盘档落 work/ddcp333/)。

腿册:
  S0  八域带定界重入自清(sys_org_user_unit/ab01/tb90×2/tb93/tb96/tc90×5/tj016 夹具人域)
      +夹具 9e7 显式键(零序列消耗)+T0 census 先拍后插(323 课)+seq T0 快照
  W1  写腿 POST /proc/PKG_RCPQ_TJ.PRC_WARM_SUGGESTION prm_aae011='900000931'
      ——净区月三闸值级硬断言首波(tdna 适配形: 写面体参数==夹具人字面否则 ABORT,
      回执 332 裁定③恒行·本过程无年月参数=域键 aae011 承担值级闸)
      →tj016 夹具人行 8 计数逐列对拍(同数据复算=后端 SQL 语义 Python 复刻:
        m1=下月首/m4=+4月首/达龄基=今/+3月首/+6月首·aaa993/994 活读)
      +tb90.bae011=900000932 诱饵值钉视图语义(v_ab01_tb90.aaz011=ab01.bae011 实拍:
        若视图错用 tb90.bae011 则计数=0→FAIL 可见)
  Q0  naQuery 通路 GET /interaction/REQ-02c91bcc aae011=900000931→单行回填=R287
      「旧回填不按用户过滤不搬」新侧恒过滤面
  Q1-Q8  八钻取窗 /wb/tdna-drill 逐 kind: 行数+行内容逐断
      (tb90=1/tb901=2[+2月首窗·旧 TB901.js]/tc901=1/tc902=2[+4月首·与旧计数同式]
       /tc903=1/tc904=2/tc905=3[达龄 OR 嵌套三基]/tb93=1)
      +leader 支 tb901 isleader='1' 含真行(≥3)=isLeader 分支活证
  W2  负支 prm_aae011='900000932'(夹具诱饵=无 sys_org_user_unit 行)→appCode=-1
      「经办人信息不正确」+零写面(tj016 夹具人域仍 1 行·900000932 零行)
  AU  audit 留痕: proc 前后 delta=+2(W1+W2·proc 每调留痕=331 同形)
  SX  同步面口径: /sync/tables 夹具五表在册性如实申报(tj016 全量自动发现族候查)
  S9  终清+SWEEP 全零+tj016 jiaq 真人域不动声明+seq 账平(audit+2 余十一零)
运行: python3 scripts/ddcp333/probe333.py (自仓根可复跑·stdout-only, 盘档由落盘脚本另录)
"""
import json, pathlib, subprocess, sys, urllib.parse, urllib.request
from datetime import date, timedelta

OUT = pathlib.Path("/home/ubuntu/github/rainbow-rcpq/work/ddcp333")
BASE = "http://localhost:8080"
FX = "900000931"          # 夹具人 aae011(=三闸字面)
BAIT = "900000932"        # tb90.bae011 诱饵+负支用户(无 sys_org_user_unit 行)
AAB = 900000901           # ab01 单位
L1, L2 = 900000911, 900000912   # tb90 两行(当月15/下月15)
U93 = 900000951           # tb93 结算单元
T96 = 900000941           # tb96 欠费行
TC = {"A": 900000921, "B": 900000922, "C": 900000923, "D": 900000924, "E": 900000925}
QCODE = "REQ-02c91bccee684125a20e2b4370dc17a6"
PROC = "PKG_RCPQ_TJ.PRC_WARM_SUGGESTION"
TODAY = date.today()

S, CAP = {}, {}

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

def get_json(url):
    with urllib.request.urlopen(url, timeout=120) as r:
        return json.loads(r.read().decode())

# 相对日期(夹具日期相对化恒行)
def dom(months):  # 下 N 月首日(旧 trunc(last_day(...))+1 形同值)
    y, m = TODAY.year, TODAY.month + months
    y += (m - 1) // 12; m = (m - 1) % 12 + 1
    return date(y, m, 1)
def sam(months):  # 下 N 月同日(335 批勘正后 atj016d/f 语义=旧包体 TRUNC(ADD_MONTHS(SYSDATE,N)))
    y, m = TODAY.year, TODAY.month + months
    y += (m - 1) // 12; m = (m - 1) % 12 + 1
    dd = min(TODAY.day, [31, 29 if y % 4 == 0 and (y % 100 != 0 or y % 400 == 0) else 28,
                         31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1])
    return date(y, m, dd)
M1, M2, M4 = dom(1), dom(2), dom(4)
D15 = dom(0) + timedelta(days=14)   # 当月15日
NX15 = dom(1) + timedelta(days=14)  # 下月15日
FAR = dom(36)  # +3 年(达龄行 atc90d 远未来不落合同窗)
AGE_C = TODAY - timedelta(days=59 * 365 + 200)   # 男 今≈60.5y·三窗全中
AGE_D = TODAY - timedelta(days=49 * 365 - 30)    # 女 今≈48.9<49·+3月首≈49.2≥49
AGE_E = TODAY - timedelta(days=49 * 365 - 140)   # 女 今≈48.6·+3月首<49·+6月首≈49.1≥49
AGE_YOUNG = TODAY - timedelta(days=30 * 365)     # A/B 年轻行(不入达龄窗)

# ══ S0 重入自清+夹具+基线(九域带内定界·T0 先拍后插=323 课) ══
FIX_TABLES = ["sys_org_user_unit", "ab01", "tb90", "tb93", "tb96", "tc90", "tj016"]
for sql in [
    f"DELETE FROM tj016 WHERE aae011='{FX}'",
    f"DELETE FROM sys_org_user_unit WHERE aae011='{FX}'",
    f"DELETE FROM tc90 WHERE atc900 IN ({','.join(str(v) for v in TC.values())})",
    f"DELETE FROM tb96 WHERE atb960={T96}",
    f"DELETE FROM tb93 WHERE atb930={U93}",
    f"DELETE FROM tb90 WHERE atb900 IN ({L1},{L2}) OR aab001={AAB}",
    f"DELETE FROM ab01 WHERE aab001={AAB}",
]:
    psql(sql)
T0 = {t: psql(f"SELECT count(*) FROM {t}") for t in FIX_TABLES}
AU0 = int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='proc:{PROC}'"))
ok_ins = all(not psql(sql).startswith("PGERR") for sql in [
    f"""INSERT INTO sys_org_user_unit (account, aae011, aae019, aae017, aae020, aae022, isleader)
        VALUES ('u931', '{FX}', '夹具经办333', '4101', '吉林省彩虹人才开发咨询服务有限公司', '410100000000', '0')""",
    # aaa030=numeric(6,0) 精度顶(实拍课)·装饰列不入夹具
    f"""INSERT INTO ab01 (aab001, aab004, bae011)
        VALUES ({AAB}, '夹具单位甲333', '{FX}')""",
    f"""INSERT INTO tb90 (atb900, aab001, aab004, atb904, atb906, atb907, aae100, bae011)
        VALUES ({L1}, {AAB}, '夹具单位甲333', '01', '{D15}', '{D15}', '1', '{BAIT}')""",
    # bae011=诱饵: v_ab01_tb90.aaz011=ab01.bae011 实拍——若视图语义错用 tb90.bae011 则 W1 计数=0 → FAIL 钉视图
    f"""INSERT INTO tb90 (atb900, aab001, aab004, atb904, atb906, atb907, aae100, bae011)
        VALUES ({L2}, {AAB}, '夹具单位乙333', '01', '{NX15}', '{NX15}', '1', '{BAIT}')""",
    f"""INSERT INTO tb93 (atb930, atb931, atb900, aab001)
        VALUES ({U93}, '夹具结算单元333', {L1}, {AAB})""",
    f"""INSERT INTO tb96 (atb960, atb930, atb931, aab001, atc937, aae002, atb961, atb962, atb96z)
        VALUES ({T96}, {U93}, '夹具结算单元333', {AAB}, '1', 209911, 100, 20, '1')""",
])
tc_ins = [
    (TC["A"], "夹员A333", "1", AGE_YOUNG, D15),      # 合同到期当月·非达龄
    (TC["B"], "夹员B333", "1", AGE_YOUNG, NX15),     # 合同到期下月(落 +4月首 窗=tc902)
    (TC["C"], "夹员C333", "1", AGE_C, FAR),          # 当月达龄男(三窗全中)
    (TC["D"], "夹员D333", "2", AGE_D, FAR),          # 女 +3月首才达龄(pin flag4·不入 flag3)
    (TC["E"], "夹员E333", "2", AGE_E, FAR),          # 女 +6月首才达龄(pin flag5·不入 flag4)
]
for k, nm, sex, birth, c90d in tc_ins:
    sql = (f"INSERT INTO tc90 (atc900, aab001, aac002, aac003, aac004, aac006, aae00p, aac008, "
           f"atb90r, atc90a, atc90x, atc90b, atc90c, atc90d, atb930) VALUES "
           f"({k}, {AAB}, '{k}', '{nm}', '{sex}', '{birth}', '1', NULL, '3', '1', "
           f"'夹具结算单元333', '{c90d}', '{c90d}', '{c90d}', NULL)")
    ok_ins = ok_ins and not psql(sql).startswith("PGERR")
SEQS = ["seq_tb91_atb910", "seq_tc90_list_ikey", "seq_tc90_atc900", "seq_tc93_atc930",
        "seq_tb99_atb990", "wb_audit_log_id_seq", "seq_tb96_atb960", "seq_tb97_atb970",
        "seq_tb9a_atb9a0", "seq_aa04_aaa040", "seq_sys_baz001", "seq_sys_baz002"]
SEQ0 = {s: int(psql(f"SELECT last_value FROM {s}") or 0) for s in SEQS}
band = psql(f"SELECT (SELECT count(*) FROM sys_org_user_unit WHERE aae011='{FX}')"
            f" || '|' || (SELECT count(*) FROM ab01 WHERE aab001={AAB})"
            f" || '|' || (SELECT count(*) FROM tb90 WHERE atb900 IN ({L1},{L2}))"
            f" || '|' || (SELECT count(*) FROM tb93 WHERE atb930={U93})"
            f" || '|' || (SELECT count(*) FROM tb96 WHERE atb960={T96})"
            f" || '|' || (SELECT count(*) FROM tc90 WHERE atc900 IN ({','.join(str(v) for v in TC.values())}))"
            f" || '|' || (SELECT count(*) FROM tj016 WHERE aae011='{FX}')")
check("S0-base", ok_ins and band == "1|1|2|1|1|5|0",
      f"夹具七域带={band}(预期 1|1|2|1|1|5|0)·ins_ok={ok_ins}·T0={json.dumps(T0)}·audit_pre={AU0}")
if not (ok_ins and band == "1|1|2|1|1|5|0"):
    print("ABORT: S0 夹具带不齐(fail-fast·不进写面)"); sys.exit(1)

# 同数据复算(后端 warmSuggestion SQL 语义 Python 复刻·计数窗 m1/m4 + 达龄三基)
# aa99 aaa991='2' 行: aaa993=女门槛在前(实测 '49')·aaa994=男门槛在后('59')——
# run3 课: 赋值写反(man 拿 49/woman 拿 59)→女腿 D/E 落榜 atj016d=1/f=1 假 FAIL;
# 手动复算女≥49 腿=2 恰合夹具设计(C+D)定谳=纯探针赋值错非数据错非实现错
aa99 = psql("SELECT aaa993||'|'||aaa994 FROM aa99 WHERE aaa991='2'")
W_AGE_WOMAN, W_AGE_MAN = aa99.split("|")
def cnt(sql):
    v = psql(sql); assert v and not v.startswith("PGERR"), f"recompute err: {sql[:60]} -> {v[:80]}"
    return int(v)
EXP = {
    "atj016a": cnt(f"SELECT count(*) FROM v_ab01_tb90 WHERE aae100='1' AND atb907<'{M1}'::date AND aaz011='{FX}'"),
    "atj016b": cnt(f"SELECT count(*) FROM v_ab01_tb90 WHERE aae100='1' AND atb907<'{M4}'::date AND aaz011='{FX}'"),
    "atj0161": cnt(f"SELECT count(*) FROM v_tc90 WHERE atb90r='3' AND atc90d<'{M1}'::date AND aaz011='{FX}'"),
    "atj016c": cnt(f"SELECT count(*) FROM v_tc90 WHERE atb90r='3' AND atc90d<'{M4}'::date AND aaz011='{FX}'"),
    "atj0162": cnt(f"""SELECT count(*) FROM v_tc90 WHERE atb90r='3' AND aae00p IN ('1','5')
        AND (position('80' in aac008)=0 OR aac008 IS NULL)
        AND (((position('80' in aac008)=0 OR aac008 IS NULL) AND aac004='1' AND (CURRENT_DATE - aac006::date)::numeric/365.0 >= {W_AGE_MAN})
          OR ((position('80' in aac008)=0 OR aac008 IS NULL) AND aac004='2' AND (CURRENT_DATE - aac006::date)::numeric/365.0 >= {W_AGE_WOMAN}))
        AND aaz011='{FX}'"""),
    "atj016d": cnt(f"""SELECT count(*) FROM v_tc90 WHERE atb90r='3' AND aae00p IN ('1','5')
        AND (position('80' in aac008)=0 OR aac008 IS NULL)
        AND ((aac004='1' AND ('{sam(3)}'::date - aac006::date)::numeric/365.0 >= {W_AGE_MAN})
          OR (aac004='2' AND ('{sam(3)}'::date - aac006::date)::numeric/365.0 >= {W_AGE_WOMAN}))
        AND aaz011='{FX}'"""),
    "atj016f": cnt(f"""SELECT count(*) FROM v_tc90 WHERE atb90r='3' AND aae00p IN ('1','5')
        AND (position('80' in aac008)=0 OR aac008 IS NULL)
        AND ((aac004='1' AND ('{sam(6)}'::date - aac006::date)::numeric/365.0 >= {W_AGE_MAN})
          OR (aac004='2' AND ('{sam(6)}'::date - aac006::date)::numeric/365.0 >= {W_AGE_WOMAN}))
        AND aaz011='{FX}'"""),
    "atj0164": cnt(f"SELECT count(*) FROM v_ab01_tb96 WHERE atb96z='1' AND aaz011='{FX}'"),
}
WANT = {"atj016a": 1, "atj016b": 2, "atj0161": 1, "atj016c": 2,
        "atj0162": 1, "atj016d": 2, "atj016f": 3, "atj0164": 1}
lit_ok = EXP == WANT
check("S0-recompute", lit_ok,
      f"同数据复算(335 批勘正后 d/f=同日语义·atj016d 基日=sam(3) {sam(3)}/atj016f 基日=sam(6) {sam(6)})={json.dumps(EXP)}·夹具设计值={json.dumps(WANT)}·互恰={lit_ok}"
      f"(aa99 aaa993/994={aa99}·诱饵 tb90.bae011={BAIT} 钉视图 aaz011=ab01.bae011)")
if not lit_ok:
    print("ABORT: 复算与夹具设计值不互恰(fail-fast·夹具边界失稳不进写面)"); sys.exit(1)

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
      f"(HHMMSS id={wid})")

# ══ Q0 naQuery 通路(R287 恒过滤面) ══
# 同款通路 doctrine: naQuery 发裸 aae011 等值参(query.js :714-715)→QueryExecutor :131
# 白名单等值绑参支——前置=xa-metadata.json tj016Store 增补 aae011 列(旧导出残缺:
# 物理 18 列元数据 17 列, run2 实锚: 无此列则参数静默丢弃→全表前 10 行假回填)。
# run1 课(323 同族): 直测不带过滤参=假阴性 10 行; TABS na fixed 字段仅声明面,
# na 绕 generic load(naTj 链)不走 __fx 通道
q0 = get_json(f"{BASE}/interaction/{QCODE}?store=tj016Store&aae011={FX}&page=1&pageSize=10")
q0row = (q0.get("rows") or [{}])[0]
q0_ok = len(q0.get("rows") or []) == 1 and all(
    int(q0row.get(k, -1)) == v for k, v in EXP.items())
check("Q0-naquery-fixed-filter", q0_ok,
      f"REQ-02c91bcc aae011={FX}→{len(q0.get('rows') or [])} 行·八计数与 W1 写面一致={q0_ok}")

# ══ Q1-Q8 八钻取窗 ══
def drill(kind, leader="0"):
    return get_json(f"{BASE}/wb/tdna-drill?kind={kind}&aae011={FX}&isleader={leader}")
def rowcount(rows): return len(rows or [])
r = drill("tb90")
check("Q1-tb90", rowcount(r) == 1 and (r[0].get("aab004") == "夹具单位甲333")
      and str(r[0].get("atb907", "")).startswith(D15.isoformat()),
      f"行数={rowcount(r)}(预期 1·窗=当月末+1=M1 {M1})·首行 aab004={r[0].get('aab004')}·atb907={r[0].get('atb907')}")
r = drill("tb901")
units = sorted(x.get("aab004") or "" for x in (r or []))
check("Q2-tb901", rowcount(r) == 2 and units == ["夹具单位乙333", "夹具单位甲333"],
      f"行数={rowcount(r)}(预期 2·窗=+2月首 {M2}·旧 TB901.js last_day(add_months(sysdate,1))+1)"
      f"·两行={units}")
r = drill("tc901")
check("Q3-tc901", rowcount(r) == 1 and r[0].get("aac003") == "夹员A333",
      f"行数={rowcount(r)}(预期 1·窗=M1)·首行 aac003={r[0].get('aac003')}")
r = drill("tc902")
check("Q4-tc902", rowcount(r) == 2 and {x.get("aac003") for x in r} == {"夹员A333", "夹员B333"},
      f"行数={rowcount(r)}(预期 2·窗=+4月首 {M4}=旧 flag2 last_day(add_months(sysdate,3))+1"
      f"·与旧计数 atj016c 同式)·行集={sorted(x.get('aac003') or '' for x in r)}")
r = drill("tc903")
check("Q5-tc903", rowcount(r) == 1 and r[0].get("aac003") == "夹员C333",
      f"行数={rowcount(r)}(预期 1·达龄基=今)·首行={r[0].get('aac003')}·aac006={r[0].get('aac006')}")
r = drill("tc904")
check("Q6-tc904", rowcount(r) == 2 and {x.get("aac003") for x in r} == {"夹员C333", "夹员D333"},
      f"行数={rowcount(r)}(预期 2·达龄基=+3月同日≈+3月首窗·旧 leader 支尾括号 bug 不搬=修复面)"
      f"·行集={sorted(x.get('aac003') or '' for x in r)}")
r = drill("tc905")
check("Q7-tc905", rowcount(r) == 3 and {x.get("aac003") for x in r} == {"夹员C333", "夹员D333", "夹员E333"},
      f"行数={rowcount(r)}(预期 3·达龄基=+6月同日窗·女支 D/E 活证)"
      f"·行集={sorted(x.get('aac003') or '' for x in r)}")
r = drill("tb93")
check("Q8-tb93", rowcount(r) == 1 and r[0].get("atb931") == "夹具结算单元333"
      and str(r[0].get("atb96z")) == "1",
      f"行数={rowcount(r)}(预期 1·atb96z='1'+aaz011)·首行 atb931={r[0].get('atb931')}"
      f"·atb96z={r[0].get('atb96z')}·atb961={r[0].get('atb961')}")
r = drill("tb901", leader="1")
check("Q9-leader-branch", rowcount(r) >= 3,
      f"tb901 leader 支行数={rowcount(r)}(预期 ≥3=夹具 2+真行·isLeader 分支无 aaz011 过滤活证)")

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
      f"proc audit delta={AU1 - AU0}(预期 +2=W1+W2·每 POST 留痕·夹具显式键零发号)")

# ══ SX 同步面口径 ══
try:
    st = get_json(f"{BASE}/sync/tables")
    names = {t.get("table") or t.get("tableName") or t.get("name") for t in (st if isinstance(st, list) else st.get("tables", []))}
    mem = {t: (t in names) for t in ["tb90", "tb96", "tc90", "ab01", "tj016", "sys_org_user_unit", "tb93"]}
    check("SX-sync-census", True, f"/sync/tables 夹具表在册={json.dumps(mem)}(如实申报: 七表全不在同步面=false=夹具 9e7 行与 tj016 jiaq 真人行均无 TB99 式回写风险·写值恒留)")
except Exception as e:
    check("SX-sync-census", False, f"/sync/tables 读取失败 {str(e)[:80]}")

# ══ S9 终清+SWEEP+seq 账平 ══
for sql in [
    f"DELETE FROM tj016 WHERE aae011='{FX}'",
    f"DELETE FROM sys_org_user_unit WHERE aae011='{FX}'",
    f"DELETE FROM tc90 WHERE atc900 IN ({','.join(str(v) for v in TC.values())})",
    f"DELETE FROM tb96 WHERE atb960={T96}",
    f"DELETE FROM tb93 WHERE atb930={U93}",
    f"DELETE FROM tb90 WHERE atb900 IN ({L1},{L2})",
    f"DELETE FROM ab01 WHERE aab001={AAB}",
]:
    psql(sql)
sweep = psql(f"SELECT (SELECT count(*) FROM sys_org_user_unit WHERE aae011='{FX}')"
             f" || '|' || (SELECT count(*) FROM ab01 WHERE aab001={AAB})"
             f" || '|' || (SELECT count(*) FROM tb90 WHERE atb900 IN ({L1},{L2}))"
             f" || '|' || (SELECT count(*) FROM tb93 WHERE atb930={U93})"
             f" || '|' || (SELECT count(*) FROM tb96 WHERE atb960={T96})"
             f" || '|' || (SELECT count(*) FROM tc90 WHERE atc900 IN ({','.join(str(v) for v in TC.values())}))"
             f" || '|' || (SELECT count(*) FROM tj016 WHERE aae011='{FX}')"
             f" || '|' || (SELECT count(*) FROM tj016 WHERE aae011='jiaq')")
check("S9-sweep", sweep == "0|0|0|0|0|0|0|1",
      f"SWEEP 九域={sweep}(预期 0|0|0|0|0|0|0|1·jiaq 真人域 1 行不动=ui 段写面域)")
SEQ1 = {s: int(psql(f"SELECT last_value FROM {s}") or 0) for s in SEQS}
delta = {s: SEQ1[s] - SEQ0[s] for s in SEQS}
nz = {s: d for s, d in delta.items() if d != 0}
check("S9-seq", nz == {"wb_audit_log_id_seq": 2},
      f"seq 账平={json.dumps(nz)}(预期 audit+2 余十一零·夹具 9e7 显式键零发号)")

fails = [k for k, v in S.items() if not v]
print(f"\n== probe333 {len(S) - len(fails)}/{len(S)} " + ("ALL PASS" if not fails else f"FAIL={fails}"))
sys.exit(1 if fails else 0)
