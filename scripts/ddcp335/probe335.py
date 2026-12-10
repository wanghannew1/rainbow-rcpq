# -*- coding: utf-8 -*-
"""probe335.py — 单335 池④波13 I085 P6 tdae 四弹窗批·T2 第一层(API 级)=勘正回归+count==drill 一致性
(333 形制延续段·新形制第三波: 脚本居 scripts/ddcp335/·盘档落 work/ddcp335/)。

本批双层实弹=①T1 勘正回归(TdStatCases f3/f6 atj016d/atj016f 基日 atDay(1) 首日→同日
TRUNC(ADD_MONTHS(SYSDATE,3/6)) 对齐·回执 334 候裁①裁定)②count==drill 一致性新腿(夹具域
+live jiaq 域双断)。净发现③(F 界钉): 夹具员 F 女·生日恰落「+3月首日~+3月同日」9 日带内——
旧首日语义不达 49 岁门槛(不入窗)/新同日语义恰达(入窗)→atj016d 旧形=2 新形=3, 勘正方向活钉;
atj016f 同理 3→4(新形)。WANT 六腿随 F 扩容, 若后端回退首日=probe FAIL 可见。

腿册:
  S0  八域带定界重入自清(sys_org_user_unit/ab01/tb90×2/tb93/tb96/tc90×6/tj016 夹具人域)
      +夹具 9e7 显式键(零序列消耗)+T0 census 先拍后插(323 课)+seq T0 快照
      +S0-recompute 同数据复算(d/f 基日=同日 s3/s6·Python 复刻勘正后语义)
  W1  写腿 POST /proc/PKG_RCPQ_TJ.PRC_WARM_SUGGESTION prm_aae011='900000931'
      ——净区月三闸值级硬断言(tdna 适配形 334 追认: 写面体参数==夹具人字面否则 ABORT)
      →tj016 夹具人行 8 计数逐列对拍(含 F 界钉腿 d=3/f=4)
  CD1 count==drill 夹具域断言腿(新): /wb/tdna-drill kind=tc904 行数==atj016d·tc905==atj016f
      ——勘正前 mismatch 旧侧所无(live atj016f=53 vs tc905=55·净发现③), 勘正后必等
  Q0  naQuery 通路 GET /interaction/REQ-02c91bcc aae011=900000931→单行回填(R287 恒过滤面)
  Q1-Q9  九钻取窗逐 kind: 行数+行内容逐断
      (tb90=1/tb901=2[+2月首窗]/tc901=1/tc902=2[+4月首·合同窗 A/B·F 合同远未来不入]
       /tc903=1[达龄基今·C]/tc904=3[C+D+F 同日语义]/tc905=4[C+D+E+F]/tb93=1
       /leader 支 tb901 isleader='1' 含真行≥3)
  W2  负支 prm_aae011='900000932'(诱饵=无 sys_org_user_unit 行)→appCode=-1 零写面
  W3  live jiaq 域写腿: POST prm_aae011='jiaq'(真域同写·tj016 jiaq 同行 upsert=333 ui 段
      恒行域·319 先例)→CD2 count==drill live 断言: tj016 jiaq atj016d==drill tc904(jiaq) 行数
      ·atj016f==tc905(jiaq) 行数——同日基日两侧同窗(勘正兑现面)
  ⭐净发现⑤(本批新立): tj016 id=HHMMSS 秒粒度(旧包体 :1569 ID:=TO_NUMBER(TO_CHAR(
      SYSDATE,'HH24MISS'))·:1567 DELETE+INSERT 形·333_old_warm_src.log 实文)——同秒并发
      两用户统计→第二人 INSERT 撞 id PK→整个 proc 回滚报错。run1 W1(161259)与 W3(jiaq)
      同秒撞键实锚→W3 瞬态 -1; probe 加秒界防护(sleep 过秒)·缺陷=旧同款固有忠实保留,
      重建候裁挂账(列改造清单族: id 改序列域)
  AU  audit 留痕: proc 前后 delta=+3(W1+W2+W3·proc 每调留痕)
  SX  同步面口径: /sync/tables 夹具表在册性如实申报(全不在同步面=零 TB99 式回写风险)
  S9  终清+SWEEP 全零+tj016 jiaq 真人域 1 行不动声明+seq 账平(audit+3 余十一零)
运行: python3 scripts/ddcp335/probe335.py (自仓根可复跑·stdout-only, 盘档由落盘脚本另录)
"""
import json, pathlib, subprocess, sys, time, urllib.parse, urllib.request
from datetime import date, timedelta

OUT = pathlib.Path("/home/ubuntu/github/rainbow-rcpq/work/ddcp335")
BASE = "http://localhost:8080"
FX = "900000931"          # 夹具人 aae011(=三闸字面)
BAIT = "900000932"        # tb90.bae011 诱饵+负支用户(无 sys_org_user_unit 行)
LIVE = "jiaq"             # live 真域(count==drill 双断第二域·写面=同行 upsert 恒行域)
AAB = 900000901           # ab01 单位
L1, L2 = 900000911, 900000912   # tb90 两行(当月15/下月15)
U93 = 900000951           # tb93 结算单元
T96 = 900000941           # tb96 欠费行
TC = {"A": 900000921, "B": 900000922, "C": 900000923, "D": 900000924, "E": 900000925,
      "F": 900000926}     # F=界钉员(净发现③·生日落 +3月首日~同日带内)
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

# ── 相对日期(夹具日期相对化恒行) ──
def dom(months):  # 下 N 月首日(旧 TRUNC(last_day(...))+1 形同值)
    y, m = TODAY.year, TODAY.month + months
    y += (m - 1) // 12; m = (m - 1) % 12 + 1
    return date(y, m, 1)
def sam(months):  # 下 N 月同日(勘正后语义=TRUNC(ADD_MONTHS(SYSDATE,N))·LocalDate.plusMonths(N))
    y, m = TODAY.year, TODAY.month + months
    y += (m - 1) // 12; m = (m - 1) % 12 + 1
    dd = min(TODAY.day, [31, 29 if y % 4 == 0 and (y % 100 != 0 or y % 400 == 0) else 28,
                         31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1])
    return date(y, m, dd)
M1, M2, M4 = dom(1), dom(2), dom(4)
S3, S6 = sam(3), sam(6)          # 勘正后 atj016d/atj016f 基日=同日
D15 = dom(0) + timedelta(days=14)   # 当月15日
NX15 = dom(1) + timedelta(days=14)  # 下月15日
FAR = dom(36)  # +3 年(达龄行 atc90d 远未来不落合同窗)
AGE_C = TODAY - timedelta(days=59 * 365 + 200)   # 男 今≈60.5y·三窗全中
AGE_D = TODAY - timedelta(days=49 * 365 - 30)    # 女 今≈48.9·+3月首/同日均≥49
AGE_E = TODAY - timedelta(days=49 * 365 - 140)   # 女 今≈48.6·+3月(首/同日)<49·+6月≥49
K_F = (S3 - TODAY).days          # F 界钉: 生日=TODAY-(49y-K_F)→(S3-生日)=49*365 恰达/首日不达
AGE_F = TODAY - timedelta(days=49 * 365 - K_F)
AGE_YOUNG = TODAY - timedelta(days=30 * 365)     # A/B 年轻行(不入达龄窗)

# ══ S0 重入自清+夹具+基线(九域带内定界·T0 先拍后插=323 课) ══
FIX_TABLES = ["sys_org_user_unit", "ab01", "tb90", "tb93", "tb96", "tc90", "tj016"]
tc_in = ",".join(str(v) for v in TC.values())
for sql in [
    f"DELETE FROM tj016 WHERE aae011='{FX}'",
    f"DELETE FROM sys_org_user_unit WHERE aae011='{FX}'",
    f"DELETE FROM tc90 WHERE atc900 IN ({tc_in})",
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
    f"""INSERT INTO ab01 (aab001, aab004, bae011)
        VALUES ({AAB}, '夹具单位甲333', '{FX}')""",
    f"""INSERT INTO tb90 (atb900, aab001, aab004, atb904, atb906, atb907, aae100, bae011)
        VALUES ({L1}, {AAB}, '夹具单位甲333', '01', '{D15}', '{D15}', '1', '{BAIT}')""",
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
    (TC["D"], "夹员D333", "2", AGE_D, FAR),          # 女 +3月首日已达 49
    (TC["E"], "夹员E333", "2", AGE_E, FAR),          # 女 +6月才达龄(pin f 腿)
    (TC["F"], "夹员F333", "2", AGE_F, FAR),          # 女 界钉: 首日 48.9x 不达/同日恰 49 达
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
            f" || '|' || (SELECT count(*) FROM tc90 WHERE atc900 IN ({tc_in}))"
            f" || '|' || (SELECT count(*) FROM tj016 WHERE aae011='{FX}')")
check("S0-base", ok_ins and band == "1|1|2|1|1|6|0",
      f"夹具七域带={band}(预期 1|1|2|1|1|6|0·F 界钉员扩容)·ins_ok={ok_ins}·T0={json.dumps(T0)}"
      f"·audit_pre={AU0}·S3={S3}/S6={S6}/K_F={K_F}(界钉窗 {M1}→{S3})")
if not (ok_ins and band == "1|1|2|1|1|6|0"):
    print("ABORT: S0 夹具带不齐(fail-fast·不进写面)"); sys.exit(1)

# 同数据复算(勘正后语义 Python 复刻: d/f 基日=同日 S3/S6·aa99 阈值序恒行 aaa993=女前)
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
WANT = {"atj016a": 1, "atj016b": 2, "atj0161": 1, "atj016c": 2,
        "atj0162": 1, "atj016d": 3, "atj016f": 4, "atj0164": 1}
# 注: atj016c=合同窗(+4月首·F 的 atc90d=FAR 不入)=2 与 333 批同值; d/f=达龄窗(F 界钉)=3/4
lit_ok = EXP == WANT
check("S0-recompute", lit_ok,
      f"同数据复算(勘正后同日语义)={json.dumps(EXP)}·夹具设计值={json.dumps(WANT)}·互恰={lit_ok}"
      f"·aa99 aaa993/994={aa99}(女前/男后=净发现④恒行)·界钉 F: 同日 {S3} 达({(S3 - AGE_F).days / 365.0:.3f}岁)"
      f"/首日 {M1} 不达({(M1 - AGE_F).days / 365.0:.3f}岁)=勘正方向活钉·旧首日形反事实 d=2/f=3")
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
      f"(HHMMSS id={wid}·d=3/f=4=F 界钉勘正活证: 若后端回退首日旧形则 d=2/f=3→FAIL)")

# ══ CD1 count==drill 夹具域(新腿·勘正兑现面) ══
r904 = get_json(f"{BASE}/wb/tdna-drill?kind=tc904&aae011={FX}&isleader=0") or []
r905 = get_json(f"{BASE}/wb/tdna-drill?kind=tc905&aae011={FX}&isleader=0") or []
cd1_ok = len(r904) == EXP["atj016d"] and len(r905) == EXP["atj016f"]
check("CD1-count-drill-fixture", cd1_ok,
      f"tc904 行数={len(r904)}==atj016d={EXP['atj016d']}·tc905 行数={len(r905)}==atj016f={EXP['atj016f']}"
      f"(勘正前 mismatch 旧侧所无[live 53 vs 55·净发现③]·勘正后 count==drill 必等)")

# ══ Q0 naQuery 通路(R287 恒过滤面) ══
q0 = get_json(f"{BASE}/interaction/{QCODE}?store=tj016Store&aae011={FX}&page=1&pageSize=10")
q0row = (q0.get("rows") or [{}])[0]
q0_ok = len(q0.get("rows") or []) == 1 and all(
    int(q0row.get(k, -1)) == v for k, v in EXP.items())
check("Q0-naquery-fixed-filter", q0_ok,
      f"REQ-02c91bcc aae011={FX}→{len(q0.get('rows') or [])} 行·八计数与 W1 写面一致={q0_ok}")

# ══ Q1-Q9 九钻取窗 ══
def drill(kind, aae=FX, leader="0"):
    return get_json(f"{BASE}/wb/tdna-drill?kind={kind}&aae011={aae}&isleader={leader}")
r = drill("tb90")
check("Q1-tb90", len(r) == 1 and (r[0].get("aab004") == "夹具单位甲333")
      and str(r[0].get("atb907", "")).startswith(D15.isoformat()),
      f"行数={len(r)}(预期 1·窗=当月末+1=M1 {M1})·首行 aab004={r[0].get('aab004')}·atb907={r[0].get('atb907')}")
r = drill("tb901")
units = sorted(x.get("aab004") or "" for x in (r or []))
check("Q2-tb901", len(r) == 2 and units == ["夹具单位乙333", "夹具单位甲333"],
      f"行数={len(r)}(预期 2·窗=+2月首 {M2}·旧 TB901.js last_day(add_months(sysdate,1))+1)"
      f"·两行={units}")
r = drill("tc901")
check("Q3-tc901", len(r) == 1 and r[0].get("aac003") == "夹员A333",
      f"行数={len(r)}(预期 1·窗=M1)·首行 aac003={r[0].get('aac003')}")
r = drill("tc902")
check("Q4-tc902", len(r) == 2 and {x.get("aac003") for x in r} == {"夹员A333", "夹员B333"},
      f"行数={len(r)}(预期 2·合同窗=+4月首 {M4}=旧 flag2 last_day(add_months(sysdate,3))+1"
      f"·F 合同 FAR 不入=窗口正交活证)·行集={sorted(x.get('aac003') or '' for x in r)}")
r = drill("tc903")
check("Q5-tc903", len(r) == 1 and r[0].get("aac003") == "夹员C333",
      f"行数={len(r)}(预期 1·达龄基=今·F 今 48.6 不达)·首行={r[0].get('aac003')}")
r = drill("tc904")
check("Q6-tc904", len(r) == 3 and {x.get("aac003") for x in r} == {"夹员C333", "夹员D333", "夹员F333"},
      f"行数={len(r)}(预期 3·达龄基=+3月同日 {S3}·F 入=勘正活证)·行集={sorted(x.get('aac003') or '' for x in r)}")
r = drill("tc905")
check("Q7-tc905", len(r) == 4 and {x.get("aac003") for x in r} == {"夹员C333", "夹员D333", "夹员E333", "夹员F333"},
      f"行数={len(r)}(预期 4·达龄基=+6月同日 {S6}·女支 D/E/F 活证)"
      f"·行集={sorted(x.get('aac003') or '' for x in r)}")
r = drill("tb93")
check("Q8-tb93", len(r) == 1 and r[0].get("atb931") == "夹具结算单元333"
      and str(r[0].get("atb96z")) == "1",
      f"行数={len(r)}(预期 1·atb96z='1'+aaz011)·首行 atb931={r[0].get('atb931')}"
      f"·atb96z={r[0].get('atb96z')}·atb961={r[0].get('atb961')}")
r = drill("tb901", leader="1")
check("Q9-leader-branch", len(r) >= 3,
      f"tb901 leader 支行数={len(r)}(预期 ≥3=夹具 2+真行·isLeader 分支无 aaz011 过滤活证)")

# ══ W2 负支(诱饵值无 sys_org_user_unit 行) ══
r2 = post_proc(BAIT)
w2_ok = str(r2.get("appCode")) == "-1" and "经办人信息不正确" in str(r2.get("errMsg", ""))
left = psql(f"SELECT count(*) FROM tj016 WHERE aae011='{FX}'")
left2 = psql(f"SELECT count(*) FROM tj016 WHERE aae011='{BAIT}'")
check("W2-neg-user", w2_ok and left == "1" and left2 == "0",
      f"appCode={r2.get('appCode')}·errMsg={str(r2.get('errMsg'))[:40]}"
      f"·tj016 夹具人域={left}(预期 1 零扰动)·诱饵域={left2}(预期 0)")

# ══ W3+CD2 live jiaq 域 count==drill(同写同窗·勘正兑现面) ══
# 秒界防护(净发现⑤): tj016 id=HHMMSS 秒粒度, W3 与 W1 同秒插入会撞 id PK(run1 实锚
# 161259 双撞→W3 瞬态 -1 整体回滚·旧包体 :1567/:1569 同款固有忠实保留)→过秒再调
while time.strftime("%H%M%S") == wid:
    time.sleep(0.2)
r3 = post_proc(LIVE)
w3_ok = str(r3.get("appCode")) == "1"
jrow = psql(f"SELECT atj016d, atj016f FROM tj016 WHERE aae011='{LIVE}'")
jd, jf = (int(x) for x in jrow.split("|")) if "|" in jrow else (-1, -1)
jr904 = get_json(f"{BASE}/wb/tdna-drill?kind=tc904&aae011={LIVE}&isleader=0") or []
jr905 = get_json(f"{BASE}/wb/tdna-drill?kind=tc905&aae011={LIVE}&isleader=0") or []
cd2_ok = w3_ok and jd == len(jr904) and jf == len(jr905)
check("W3-CD2-count-drill-live", cd2_ok,
      f"jiaq 写面 appCode={r3.get('appCode')}·errMsg={str(r3.get('errMsg'))[:60]}·tj016 jiaq d/f={jd}/{jf}"
      f"·drill tc904/tc905(jiaq) 行数={len(jr904)}/{len(jr905)}·count==drill 双腿={w3_ok and jd == len(jr904)}"
      f"/{jf == len(jr905)}(同日基日两侧同窗·勘正兑现·写面=tj016 jiaq 同行 upsert 319 恒行域)")

# ══ AU audit 留痕 ══
AU1 = int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='proc:{PROC}'"))
check("AU-audit", AU1 - AU0 == 3,
      f"proc audit delta={AU1 - AU0}(预期 +3=W1+W2+W3·每 POST 留痕·夹具显式键零发号)")

# ══ SX 同步面口径 ══
try:
    st = get_json(f"{BASE}/sync/tables")
    names = {t.get("table") or t.get("tableName") or t.get("name") for t in (st if isinstance(st, list) else st.get("tables", []))}
    mem = {t: (t in names) for t in ["tb90", "tb96", "tc90", "ab01", "tj016", "sys_org_user_unit", "tb93"]}
    check("SX-sync-census", True, f"/sync/tables 夹具表在册={json.dumps(mem)}(如实申报: 七表全不在同步面=false="
          f"{not any(mem.values())}=夹具 9e7 行与 tj016 jiaq 真人行均无 TB99 式回写风险·写值恒留)")
except Exception as e:
    check("SX-sync-census", False, f"/sync/tables 读取失败 {str(e)[:80]}")

# ══ S9 终清+SWEEP+seq 账平 ══
for sql in [
    f"DELETE FROM tj016 WHERE aae011='{FX}'",
    f"DELETE FROM sys_org_user_unit WHERE aae011='{FX}'",
    f"DELETE FROM tc90 WHERE atc900 IN ({tc_in})",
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
             f" || '|' || (SELECT count(*) FROM tc90 WHERE atc900 IN ({tc_in}))"
             f" || '|' || (SELECT count(*) FROM tj016 WHERE aae011='{FX}')"
             f" || '|' || (SELECT count(*) FROM tj016 WHERE aae011='{LIVE}')")
check("S9-sweep", sweep == "0|0|0|0|0|0|0|1",
      f"SWEEP 九域={sweep}(预期 0|0|0|0|0|0|0|1·jiaq 真人域 1 行不动=W3 同行 upsert 自产面恒行)")
SEQ1 = {s: int(psql(f"SELECT last_value FROM {s}") or 0) for s in SEQS}
delta = {s: SEQ1[s] - SEQ0[s] for s in SEQS}
nz = {s: d for s, d in delta.items() if d != 0}
check("S9-seq", nz == {"wb_audit_log_id_seq": 3},
      f"seq 账平={json.dumps(nz)}(预期 audit+3 余十一零·夹具 9e7 显式键零发号)")

fails = [k for k, v in S.items() if not v]
print(f"\n== probe335 {len(S) - len(fails)}/{len(S)} " + ("ALL PASS" if not fails else f"FAIL={fails}"))
sys.exit(1 if fails else 0)
