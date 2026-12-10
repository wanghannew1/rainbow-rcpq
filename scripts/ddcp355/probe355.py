# -*- coding: utf-8 -*-
"""probe355 — 355 批(池④ I122 P6 tdcaw tab1 登记表单面)API 探针(337/345/347/349 形制):
  带=tc06 atc060 显式 9e8 键域 [900035700,900035799](与 probe337/700-999·probe339/4100-4199·
  ui339/4200-4299·probe345/900034500-4699·ui345/531-599·probe347 ab01 树·probe349/900034900-999·
  ui349/950-999·351 ac10 [900035100-599]·353/900035600 段 全域互斥·tc06 首用零前批占用);
  清场=夹具显式 9e8 带+seq 发号域(>1e7+本批指纹 aac002 LIKE '9900357%')恒行。
  写面形制定谳: tc06Store=LemisBusinessMgrPoJo 通用 POJO update 通道直落(无专用路由)=铁律8 原生
  (旧侧删除即 aae100→'0' 逻辑删·零列改造零 DDL 零网关拦截·与 337/345 物理删改造形区分)。
  W1 保存 new 支 REQ-tdcaw_cont-tc06Store-S(generatedPks>=1e7=seq_tc06_atc060 发号·地板健康
  S0-FH 实拍)/W2 modified 支(部分列 UPDATE=未带列不动·253 课形制)/W3 删除腿 aae100='0' 逻辑删
  /W3n 负支不存在键 updated=0(计数如实·345 W1n 课形)/W4 qs_1 OR 检索腿(__f0/__f1+__join=or
  =旧 QS tc06 sql (aac002 LIKE or aac003 LIKE) and @value 承载)+EQ1 删除后查询不见
  /W5 捞人腿 v_tc90_tb90_tb93Store 纯读(REQ-122962a54ee5478cbbbd24ec79bbafb8·sort=atc900 asc
  =旧 QS :3071 order by 实文)/W6 codes 腿 8 族白名单(WorkbenchController 355 批扩)
  /EQ 等价三断(铁律8 原生裁剪形·指导方提醒④): EQ1 查询不见+EQ2 物理 COUNT 不减+EQ3 值域 '0'
  /AU audit 逐 code delta=POST 数(321 课·留痕不清场·aae011=jiaq 显式带=349 形)
  /S9 SWEEP+seq 账平。
  三闸: 闸1 全部写面键∈夹具显式键值(9e8 带)+seq 发号域(>1e7 自产指纹);
  闸2 POST body atc060 键∈夹具字面∪发号新键; 闸3 audit 留痕 aae011=jiaq(probe 通道显式)。
"""
import json
import subprocess
import sys
import time
import datetime
import urllib.parse
import urllib.request
import urllib.error

BASE = "http://127.0.0.1:8080"   # 127.0.0.1 直连绕 getaddrinfo(349 run1 双前缀课)
OPR = "jiaq"
BLO, BHI = 900035700, 900035799
FX1, FX2 = 900035701, 900035702                      # 夹具: FX1=修改靶 FX2=删除正支靶
FX1_AAC002, FX2_AAC002 = "990035700001", "990035700002"   # 18 位假证号·9900357 前缀=自产指纹
W1_AAC002 = "990035700003"
FIX_DATE = "2026-12-11 02:40:00"                      # 确定性重放锚(323 课)
SAVE = "REQ-tdcaw_cont-tc06Store-S"                   # tab1 保存链(旧 doSave doDel 同 REQ·LemisBusinessMgrPoJo 通用通道)
QRY = "REQ-tdcaw_cont-tc06Store-query"                # tab2 查询/qs_1 检索同 REQ
QONE = "REQ-tdcaw_cont-tc06Store-Q"                   # qsSelect 载入(单键 atc060)
PICK = "REQ-122962a54ee5478cbbbd24ec79bbafb8"         # 捞人 v_tc90_tb90_tb93Store(旧 qs_aac002 configId)
CODES8 = ["ATC061", "ATB90S", "ATC062", "ATC063", "ATC064", "ATC065", "ATC066", "ATC067"]
SEQS = ["seq_tc06_atc060", "wb_audit_log_id_seq"]

def psql(*stmts):
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq",
                        "-t", "-A", "-F", "|", "-v", "ON_ERROR_STOP=1"]
                       + sum([["-c", s] for s in stmts], []),
                       capture_output=True, text=True, timeout=60,
                       env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    if r.returncode != 0:
        return "PGERR: " + r.stderr.strip()[:300]
    return r.stdout.strip()

def post(url, body, timeout=120):
    return _retry(lambda: _post(url, body, timeout))

def _post(url, body, timeout=120):
    req = urllib.request.Request(url, method="POST",
        data=json.dumps(body).encode("utf-8"), headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode("utf-8", "replace") or "{}")

def _retry(fn, n=3):
    last = None
    for i in range(n):
        try:
            return fn()
        except (urllib.error.URLError, OSError, ConnectionError) as e:
            last = e
            print(f"  [retry {i+1}/{n}] {type(e).__name__}: {e}")
            time.sleep(1)
    raise last

def get(url):
    return _retry(lambda: _get(url))

def _get(url):
    with urllib.request.urlopen(url, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))

def qurl(code, qs):
    return f"{BASE}/interaction/{urllib.parse.quote(code)}?{qs}"

def seq_of(name):
    row = psql(f"SELECT last_value, is_called FROM {name}").split("|")
    return int(row[0]) + (1 if row[1] == "t" else 0)

S = {}
def chk(tag, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {tag}" + (f" :: {detail}" if detail else ""))
    S[tag] = bool(ok)

N = [0]
def sec(t):
    N[0] += 1
    print(f"\n──── {N[0]:02d} {t} ────")

print(f"probe355 run @ {datetime.datetime.now():%Y-%m-%d %T} (app=8080·app52)")

# ══ S0 批始: seq 定界 snap+地板健康+重入自清+基线(T0 先拍后插=323 课·seq_snap 先拍后清=317 课) ══
sec("S0 批始 snap+地板健康+重入自清+基线")
S0 = {s: seq_of(s) for s in SEQS}
print(f"S0 seq snap: {S0}")
TC06_MAX0 = int(psql("SELECT COALESCE(max(atc060),0) FROM tc06") or 0)
fh_ok = S0["seq_tc06_atc060"] > TC06_MAX0
chk("S0-FH", fh_ok, f"地板健康(352 裁④ 成规): seq_tc06_atc060 next={S0['seq_tc06_atc060']}"
    f" >= tc06 max(atc060)={TC06_MAX0} → {'PASS' if fh_ok else 'FAIL(实雷→抬段)'}")
AU0 = {c: int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='interaction:{c}'") or 0)
       for c in [SAVE]}
AU0_ID = int(psql("SELECT COALESCE(max(id),0) FROM wb_audit_log"))
print(f"S0 audit 基线: per-code={AU0}·id 基线={AU0_ID}")
c = psql(f"DELETE FROM tc06 WHERE atc060 >= 10000000 AND aac002 LIKE '9900357%'",
         f"DELETE FROM tc06 WHERE atc060 BETWEEN {BLO} AND {BHI}")
print(f"S0 重入自清: {c.splitlines()}")
BAND0 = int(psql(f"SELECT count(*) FROM tc06 WHERE atc060 BETWEEN {BLO} AND {BHI}"))
TC06_B = int(psql("SELECT count(*) FROM tc06"))
print(f"S0 基线: tc06={TC06_B}·带内={BAND0}(预期 0)·seq_tc06_atc060={S0['seq_tc06_atc060']}(1e7 段·343 批全量 seq_offset 在册=零抬段需求)")
if BAND0 != 0 or TC06_B == 0:
    print("ABORT: S0 夹具带不净/生产基线异常(fail-fast·不进写面)")
    sys.exit(1)

# ══ FX 夹具落位(显式键·零序列消耗) ══
sec("FX 夹具落位(2 行·9e8 显式键)")
ins = psql(
    f"INSERT INTO tc06 (atc060, aac001, aac002, aac003, atc061, aae002, aaa030, aaa031, atb930, atb931, aab001, aab004, atc900, aae013, atc06z, aae100, aae036) "
    f"VALUES ({FX1}, {FX1}, '{FX1_AAC002}', '钱UAT355A', '01', 202611, 1, 'FX户头355', 1, 'FX结算单元355', 1, 'FX单位355', {FX1}, 'probe355A', '0', '1', '{FIX_DATE}')",
    f"INSERT INTO tc06 (atc060, aac001, aac002, aac003, atc061, aae002, aaa031, aab004, aae013, atc06z, aae100, aae036) "
    f"VALUES ({FX2}, {FX2}, '{FX2_AAC002}', '李UAT355B', '02', 202611, 'FX户头355', 'FX单位355', 'probe355B', '0', '1', '{FIX_DATE}')")
ok_ins = not ins.startswith("PGERR")
gate1 = all(BLO <= k <= BHI for k in [FX1, FX2])
chk("S0-FX", ok_ins and gate1,
    f"夹具 2 行落位·闸1 键∈[{BLO},{BHI}]={gate1}·零序列消耗(显式键)")
if not (ok_ins and gate1):
    print("ABORT: FX 落位失败"); sys.exit(1)
TC06_ALL0 = int(psql("SELECT count(*) FROM tc06"))   # EQ2 基线=夹具插入后·删除前(run1 课)
print(f"EQ2 基线 TC06_ALL0={TC06_ALL0}(生产 {TC06_B}+夹具 2)")

# ══ EQ-pre: 删除前可见(qs_1 OR 检索面) ══
sec("EQ-pre 删除前 OR 检索可见(qs_1 通道·__join=or)")
u = urllib.parse
q_or = get(qurl(QRY, f"store=tc06Store&__fx={u.quote(json.dumps([{'c':'aae100','o':'eq','v':'1'},{'c':'atc06z','o':'eq','v':'0'}]))}"
    f"&__f0c=aac002&__f0o=like&__f0v={FX1_AAC002}&__f1c=aac003&__f1o=like&__f1v=%E6%9D%8EUAT355B&__join=or&page=1&pageSize=30"))
chk("EQ-pre", len(q_or.get("rows", [])) == 2,
    f"OR 并集(aac002 like {FX1_AAC002} OR aac003 like 李UAT355B)→{len(q_or.get('rows', []))} 行(预期 2=FX1+FX2·__join=or 承载=旧 QS tc06 sql (aac002 LIKE or aac003 LIKE) and @value)")

# ══ W1 保存 new 支: REQ-S(通用 POJO insert·JPA seq 发号) ══
sec("W1 保存 new 支(置标 atc06z='0'/aae100='1'+SEQ_TC06_ATC060 发号)")
w1row = {"__state": "new", "aac001": "900035703", "aac002": W1_AAC002, "aac003": "王UAT355C",
         "atc061": "03", "aae002": "202611", "aaa031": "FX户头355", "aab004": "FX单位355",
         "atb90s": "12:7", "atc062": "1", "atc067": "4", "atc06a": "202612",
         "aaa301": "3500.55", "aae013": "probe355新增", "aae011": OPR,
         "atc06z": "0", "aae100": "1"}   # 置标=doSave :107-108 verbatim 语义
st1, r1 = post(qurl(SAVE, ""), {"store": "tc06Store", "aae011": OPR, "rows": [w1row]})
gpk1 = str((r1.get("generatedPks") or ["0"])[0])
w1 = psql(f"SELECT atc06z, aae100, atc061, atb90s, aaa301, aae013 FROM tc06 WHERE atc060={gpk1}")
chk("W1-new", st1 == 200 and r1.get("inserted") == 1 and int(gpk1) >= 10000000
    and w1 == "0|1|03|12:7|3500.55|probe355新增",
    f"inserted={r1.get('inserted')}·generatedPk={gpk1}(>=1e7=seq_tc06_atc060 发号·343 批抬段活钉)"
    f"·落库[atc06z,aae100,atc061,atb90s,aaa301,aae013]={w1}(置标 0/1+数值/码表/数值三形落库)")
if not S.get("W1-new"):
    print("ABORT: W1 保存腿失败(fail-fast·后继腿依赖写面通)"); sys.exit(1)

# ══ W2 修改腿: modified(部分列 UPDATE=未带列不动·253 课形制) ══
sec("W2 修改腿 modified(FX1 atc061/aae013·aaa301 未带不动)")
st2, r2 = post(qurl(SAVE, ""), {"store": "tc06Store", "aae011": OPR,
    "rows": [{"__state": "modified", "atc060": FX1, "atc061": "07", "aae013": "probe355修改"}]})
w2 = psql(f"SELECT atc061, aae013, aac003, aae100, atc06z FROM tc06 WHERE atc060={FX1}")
chk("W2-mod", st2 == 200 and r2.get("updated") == 1 and w2 == "07|probe355修改|钱UAT355A|1|0",
    f"updated={r2.get('updated')}·tc06[{FX1}][atc061,aae013,aac003,aae100,atc06z]={w2}"
    f"(改两列落库+未带列 aac003/aae100/atc06z 不动=部分列 UPDATE 语义)")

# ══ W3 删除腿: aae100='0' 逻辑删(铁律8 原生·通用通道零拦截) ══
sec("W3 删除腿 aae100='0'(铁律8 原生)")
st3, r3 = post(qurl(SAVE, ""), {"store": "tc06Store", "aae011": OPR,
    "rows": [{"__state": "modified", "atc060": FX2, "aae100": "0"}]})
v3 = psql(f"SELECT aae100, atc06z, aac003 FROM tc06 WHERE atc060={FX2}")
chk("W3-del", st3 == 200 and r3.get("updated") == 1 and v3.startswith("0|"),
    f"updated={r3.get('updated')}·tc06[{FX2}][aae100,atc06z,aac003]={v3}"
    f"(aae100→'0'=旧 doDel :141 verbatim 语义·通用通道直落零拦截=铁律8 原生申报)")

# ══ W3n 负支: 不存在键 updated=0(计数如实·345 W1n 课形) ══
sec("W3n 负支不存在键")
st3n, r3n = post(qurl(SAVE, ""), {"store": "tc06Store", "aae011": OPR,
    "rows": [{"__state": "modified", "atc060": 900035799, "aae100": "0"}]})   # 带内未插键
chk("W3n-neg", st3n == 200 and int(r3n.get("updated") or 0) == 0,
    f"updated={r3n.get('updated')}(不存在键=UPDATE 命中 0=旧物理删语义行不在删 0·计数如实)")

# ══ EQ1 删除后查询不见(qs_1 OR 检索重断) ══
sec("EQ1 删除后查询不见")
q_e1 = get(qurl(QRY, f"store=tc06Store&__fx={u.quote(json.dumps([{'c':'aae100','o':'eq','v':'1'},{'c':'atc06z','o':'eq','v':'0'}]))}"
    f"&__f0c=aac002&__f0o=like&__f0v={FX1_AAC002}&__f1c=aac003&__f1o=like&__f1v=%E6%9D%8EUAT355B&__join=or&page=1&pageSize=30"))
e1_ids = sorted(str(r.get("atc060")) for r in q_e1.get("rows", []))
chk("EQ1-gone", len(q_e1.get("rows", [])) == 1 and e1_ids == [str(FX1)],
    f"删除后同检索→{len(q_e1.get('rows', []))} 行 ids={e1_ids}(预期恰 FX1·FX2 aae100='0' 被 fixed 过滤=查询不见)")

# ══ W4 qsSelect 载入腿: REQ-Q 单键(纯读) ══
sec("W4 qsSelect 载入腿 REQ-Q(纯读)")
q4 = get(qurl(QONE, f"store=tc06Store&atc060={FX1}&page=1&pageSize=10"))
r4 = (q4.get("rows") or [{}])[0]
chk("W4-load", len(q4.get("rows", [])) == 1 and str(r4.get("atc060")) == str(FX1)
    and r4.get("aac003") == "钱UAT355A" and r4.get("atc061") == "07",
    f"REQ-Q atc060={FX1}→{len(q4.get('rows', []))} 行 aac003={r4.get('aac003')}·atc061={r4.get('atc061')}"
    f"(W2 改后值·单键 eq=旧 setCondition atc060= 承载)")

# ══ W5 捞人腿: v_tc90_tb90_tb93Store 纯读(sort=atc900 asc) ══
sec("W5 捞人腿 v_tc90_tb90_tb93Store(纯读·live 数据)")
LIVE = psql("SELECT aac002 FROM v_tc90_tb90_tb93 WHERE aac002 IS NOT NULL AND length(aac002)=18 ORDER BY atc900 DESC LIMIT 1")
kw = LIVE[:10] if LIVE else "230103"
q5 = get(qurl(PICK, f"store=v_tc90_tb90_tb93Store&__f0c=aac002&__f0o=like&__f0v={kw}"
    f"&__f1c=aac003&__f1o=like&__f1v=&__join=or&sort=atc900&order=asc&page=1&pageSize=30"))
rows5 = q5.get("rows", [])
asc_ok = all(int(rows5[i]["atc900"]) <= int(rows5[i+1]["atc900"]) for i in range(len(rows5)-1))
cols_ok = all(all(k in r for k in ["aac002", "aac003", "aab004", "atb931", "aac001", "aaa030", "aaa031",
    "atc900", "atb930", "atb931", "aab001"]) for r in rows5[:3]) if rows5 else False
chk("W5-pick", q5.get("totalCount", 0) >= 1 and asc_ok and cols_ok,
    f"捞人 like '{kw}…'→totalCount={q5.get('totalCount')}·atc900 asc 序={asc_ok}"
    f"·十字段带回(qsSelectAac002 :52-62 全列)={cols_ok}·零写纯读")

# ══ W6 codes 腿: 8 族白名单(355 批扩) ══
sec("W6 codes 腿 8 族")
c61 = get(f"{BASE}/wb/codes?category=ATC061")
c90s = get(f"{BASE}/wb/codes?category=ATB90S")
c67 = get(f"{BASE}/wb/codes?category=ATC067")
vals90s = [x.get("aaa102") for x in c90s]
chk("W6-codes", len(c61) == 7 and len(c90s) == 3 and len(c67) == 4
    and vals90s == ["12:12", "12:7", "7:7"],
    f"ATC061={len(c61)}(7)·ATB90S={len(c90s)}={vals90s}(冒号值域实锚)·ATC067={len(c67)}(4)"
    f"·白名单扩 8 族(WorkbenchController 355 段)")

# ══ EQ2/EQ3 等价面断言(铁律8 原生裁剪形·指导方提醒④) ══
sec("EQ2/EQ3 等价三断")
TC06_ALL1 = int(psql("SELECT count(*) FROM tc06"))
fx2_row = psql(f"SELECT count(*) FROM tc06 WHERE atc060={FX2}")
fx2_v = psql(f"SELECT aae100 FROM tc06 WHERE atc060={FX2}")
chk("EQ2-count", TC06_ALL1 == TC06_ALL0 + 1,
    f"删除后全表 COUNT={TC06_ALL1}==基线 {TC06_ALL0}+1(W1 新增行·run1 课: EQ2 基线拍于 FX 后删除前"
    f"·W1 在删除前又插 1 行须计入)——物理行不减=逻辑删")
chk("EQ3-domain", fx2_row == "1" and fx2_v == "0",
    f"被删行物理在={fx2_row}(psql 回 str·run1 课)·aae100='{fx2_v}'(值域 '0'=铁律8 原生三断收口)")

# ══ AU audit: 逐 code delta=POST 数(321 课·留痕不清场) ══
sec("AU audit 留痕")
AU1 = {c: int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='interaction:{c}'") or 0)
       for c in [SAVE]}
au_new = int(psql(f"SELECT count(*) FROM wb_audit_log WHERE id>{AU0_ID} AND action LIKE 'interaction:%'"))
au_jiaq = psql(f"SELECT count(*) FROM wb_audit_log WHERE id>{AU0_ID} AND aae011='{OPR}'")
chk("AU", AU1[SAVE] - AU0[SAVE] == 4 and au_new == 4 and int(au_jiaq or 0) == 4,
    f"REQ-S delta={AU1[SAVE]-AU0[SAVE]}(W1/W2/W3/W3n 四 POST)·interaction 总 delta={au_new}"
    f"·aae011={OPR}={au_jiaq}(闸3·probe 显式带=349 形)·留痕不清场")

# ══ S9: SWEEP+seq 账平+终清 ══
sec("S9 SWEEP+seq 账平+终清")
band = int(psql(f"SELECT count(*) FROM tc06 WHERE atc060 BETWEEN {BLO} AND {BHI}"))
sw = psql(f"DELETE FROM tc06 WHERE atc060 >= 10000000 AND aac002 LIKE '9900357%'",
          f"DELETE FROM tc06 WHERE atc060 BETWEEN {BLO} AND {BHI}")
print(f"S9 终清: {sw.splitlines()}")
band1 = int(psql(f"SELECT count(*) FROM tc06 WHERE atc060 BETWEEN {BLO} AND {BHI}"))
newdom = int(psql("SELECT count(*) FROM tc06 WHERE atc060 >= 10000000 AND aac002 LIKE '9900357%'"))
S9 = {s: seq_of(s) for s in SEQS}
d_tc06 = S9["seq_tc06_atc060"] - S0["seq_tc06_atc060"]
d_aud = S9["wb_audit_log_id_seq"] - S0["wb_audit_log_id_seq"]
chk("S9-sweep", band1 == 0 and newdom == 0 and band == 2,
    f"清前带内={band}(夹具 2·删除靶物理仍在)·清后带域={band1}·发号域自产={newdom}(全零·SWEEP)")
chk("S9-seq", d_tc06 == 1 and d_aud == 4,
    f"seq_tc06_atc060 delta={d_tc06}(W1 一次发号·序列非事务性如实)·audit_seq delta={d_aud}(4 POST·账平)")

npass = sum(1 for v in S.values() if v)
print(f"\n== probe355 {npass}/{len(S)} {'ALL PASS' if npass == len(S) else 'FAIL'}")
raise SystemExit(0 if npass == len(S) else 1)
