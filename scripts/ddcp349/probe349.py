# -*- coding: utf-8 -*-
"""probe349 — 349 批(波C tdiw 补缴写腿·I063 P3)API 探针(337/345/347 形制):
  带=tc40 atc400 显式 9e8 键域 [900034900,900034999](与 probe337/700-999·probe339/4100-4199·
  ui339/4200-4299·probe341/900034300-4399·probe345/900034500-4699·ui345/531-599·
  probe347 ab01 树 id 族 全域互斥·首用 tc40 零前批占用); 清场=atc400>1e7 发号域恒行
  (夹具显式 9e8 键+JPA seq 发号域同谓词覆盖·生产 max(atc400)=3 恒安全)。
  W1 新增腿 REQ-0b280d12 __isNew(generatedPks>=1e7=seq_tc40_atc400 抬段活钉·净发现 seq 抬段实证)
  /W2 修改腿 REQ-0b280d12 modified/W3 删除腿正支 REQ-3e6e79c3 deleted(tc40Store 拦截→
  TdiwCases.deleteTc40Logical 逻辑删)/W3n 负支不存在键 deleted=0(计数如实 345 W1n 课)
  /W4 混合腿 [deleted+modified] 同请求分派(拦截 rest→通用执行器)/EQ 等价面三断
  (EQ1 查询不见+对照仍见+EQ2 物理 COUNT 不减+EQ3 值域 '1')/Q1 弹窗检索腿 REQ-26f2b364
  tc90Store 纯读(G1 形·live 行)/AU audit 逐 code delta=POST 数(321 课·留痕不清场)
  /S9 SWEEP+seq 账平。
  三闸(334 追认形·本批 API 形适配): 闸1 全部写面键∈夹具显式键值(9e8 带+seq 发号域);
  闸2 POST body atc400 键∈夹具字面; 闸3 audit 留痕行 aae011=jiaq(probe 通道)。
"""
import json
import subprocess
import sys
import time
import datetime
import urllib.parse
import urllib.request
import urllib.error

BASE = "http://127.0.0.1:8080"   # 127.0.0.1 直连绕 getaddrinfo(本环境 localhost DNS 抖动·run1/run2 双炸隔离复现正常)
OPR = "jiaq"
BLO, BHI = 900034900, 900034999
FX1, FX2, FX3 = 900034901, 900034902, 900034903      # 夹具: FX1=修改靶 FX2=删除正支靶 FX3=混合腿删靶
FXN = 900034921                                       # 带内未插键(负支)
IWQ = "REQ-b1e29c1de5714354b5dbc9e157872a36"          # 主网格查询(旧 tdiw doQuery tc40Store)
SAVE = "REQ-0b280d12ad4b4d9f863402ac1ecee592"         # 弹窗保存(旧 dialog doSave REQ-0b280d12)
DEL = "REQ-3e6e79c35b0f4713bd5a8046b169d25b"          # 删除链(旧 cont doDel REQ-3e6e79c3)
QS = "REQ-26f2b364799842588b187e82d4beb77d"           # 弹窗检索 tc90Store(旧 qsSelectAac002)
SEQS = ["seq_tc40_atc400", "wb_audit_log_id_seq"]
FIX_DATE = "2026-12-10 22:30:00"                      # 确定性重放锚(323 课)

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
    # url=全形(qurl 已含 BASE·run1-4 双前缀课: get(BASE+qurl(...))=URL 拼接双前缀
    # netloc 变 '127.0.0.1:8080http:'→getaddrinfo ENOTFOUND=四连炸真因·非环境 DNS)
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

print(f"probe349 run @ {datetime.datetime.now():%Y-%m-%d %T} (app=8080)")

# ══ S0 批始: seq 定界 snap+重入自清+基线(T0 先拍后插=323 课·seq_snap 先拍后清=317 课) ══
sec("S0 批始 snap+重入自清+基线")
S0 = {s: seq_of(s) for s in SEQS}
print(f"S0 seq snap: {S0}")
AU0 = {c: int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='interaction:{c}'") or 0)
       for c in [SAVE, DEL]}
U0 = int(psql(f"SELECT count(*) FROM wb_audit_log WHERE aae011='{OPR}' AND action LIKE 'interaction:%'"))
AU0_ID = int(psql("SELECT COALESCE(max(id),0) FROM wb_audit_log"))
print(f"S0 audit 基线: per-code={AU0}·aae011={OPR} 累计={U0}·id 基线={AU0_ID}")
c = psql(f"DELETE FROM tc40 WHERE atc400 > 10000000")   # 重入自清=发号域>1e7 恒行(显式 9e8 带+seq 域)
print(f"S0 重入自清: {c.splitlines()}")
BAND0 = int(psql(f"SELECT count(*) FROM tc40 WHERE atc400 BETWEEN {BLO} AND {BHI}"))
TC40_B = int(psql("SELECT count(*) FROM tc40"))
VOID_B = psql("SELECT count(*) FROM tc40 WHERE bae_void='1'")
LIVE002 = psql("SELECT aac002 FROM tc90 WHERE aac002 IS NOT NULL AND length(aac002)=18 ORDER BY atc900 DESC LIMIT 1")
print(f"S0 基线: tc40={TC40_B}(void1={VOID_B})·带内={BAND0}(预期 0)·tc90 live 样本 aac002={LIVE002[:6]}…")
if BAND0 != 0 or TC40_B == 0:
    print("ABORT: S0 夹具带不净/生产基线异常(fail-fast·不进写面)")
    sys.exit(1)

# ══ FX 夹具落位(显式键·零序列消耗) ══
sec("FX 夹具落位(3 行·9e8 显式键)")
ins = psql(
    f"INSERT INTO tc40 (atc400, atc900, aac003, aac002, aac004, atc401, atc405, atc406, atc409, aae013, aae019, aae036, aae020, bae_void) "
    f"VALUES ({FX1}, {FX1}, '张UAT349A', '990034900001', '1', 1100.11, 5500.55, 100.01, 5500.55, 'probe349备注A', '{OPR}', '{FIX_DATE}', '220100000000', '0')",
    f"INSERT INTO tc40 (atc400, atc900, aac003, aac002, aac004, atc401, atc409, aae013, aae019, aae036, aae020, bae_void) "
    f"VALUES ({FX2}, {FX2}, '李UAT349B', '990034900002', '2', 1200.22, 1200.22, 'probe349备注B', '{OPR}', '{FIX_DATE}', '220100000000', '0')",
    f"INSERT INTO tc40 (atc400, atc900, aac003, aac002, aac004, atc401, atc409, aae013, aae019, aae036, aae020, bae_void) "
    f"VALUES ({FX3}, {FX3}, '王UAT349C', '990034900003', '1', 1300.33, 1300.33, 'probe349备注C', '{OPR}', '{FIX_DATE}', '220100000000', '0')")
ok_ins = not ins.startswith("PGERR")
gate1 = all(BLO <= k <= BHI for k in [FX1, FX2, FX3])
chk("S0-FX", ok_ins and gate1,
    f"夹具 3 行落位·闸1 键∈[{BLO},{BHI}]={gate1}·零序列消耗(显式键)")
if not (ok_ins and gate1):
    print("ABORT: FX 落位失败"); sys.exit(1)
TC40_ALL0 = int(psql("SELECT count(*) FROM tc40"))   # EQ2 基线=夹具插入后·删除前(run1 课: 勿硬编码)
print(f"EQ2 基线 TC40_ALL0={TC40_ALL0}(生产 {TC40_B}+夹具 3)")

# ══ EQ-pre: 删除前查询可见(主网格面·bae_void='0' 固定过滤=铁律8 增列·345 EQ1-pre 同形) ══
sec("EQ-pre 删除前可见")
q1 = get(qurl(IWQ, f"store=tc40Store&{urllib.parse.quote('aac003__rlike')}=%E5%BC%A0UAT349A&bae_void=0&page=1&pageSize=10"))
q2 = get(qurl(IWQ, f"store=tc40Store&{urllib.parse.quote('aac003__rlike')}=%E6%9D%8EUAT349B&bae_void=0&page=1&pageSize=10"))
chk("EQ-pre", len(q1.get("rows", [])) == 1 and len(q2.get("rows", [])) == 1
    and q1["rows"][0].get("atc400") == FX1,
    f"删除前 rlike 张UAT349A→{len(q1.get('rows', []))}·李UAT349B→{len(q2.get('rows', []))}"
    f"(预期 1/1·FX1 atc400={q1['rows'][0].get('atc400') if q1.get('rows') else '?'}=EQ1 前件)")

# ══ W1 新增腿: REQ-0b280d12 __isNew(通用执行器 insert·JPA seq 发号) ══
sec("W1 新增腿 __isNew(抬段活钉)")
w1row = {"__isNew": True, "atc900": 900034904,   # atc900 NOT NULL=旧 copyFrom(tc90→tc40) 隐藏列必带(旧系不选人直存同拒)
         "aac003": "钱UAT349D", "aac002": "990034900004", "aac004": "1",
         "atc401": "1000.00", "atc405": "5000.00", "atc409": "6000.00", "aae013": "probe349新增",
         "aae019": OPR, "aae036": FIX_DATE, "aae020": "220100000000"}
st1, r1 = post(qurl(SAVE, ""), {"store": "tc40Store", "aae011": OPR, "rows": [w1row]})
gpk1 = (r1.get("generatedPks") or ["0"])[0]
n1 = int(psql(f"SELECT count(*) FROM tc40 WHERE atc400={gpk1} AND aac003='钱UAT349D'"))
bv1 = psql(f"SELECT bae_void FROM tc40 WHERE atc400={gpk1}")
a11 = psql(f"SELECT aae011 FROM tc40 WHERE atc400={gpk1}")
chk("W1-add", st1 == 200 and r1.get("inserted") == 1 and n1 == 1 and int(gpk1) >= 10000000
    and bv1 == "0" and a11 == OPR,
    f"inserted={r1.get('inserted')}·generatedPk={gpk1}(>=1e7=seq_tc40_atc400 抬段活钉·seq_offset 349 段实证)"
    f"·行落库={n1}·bae_void={bv1}(默认'0')·aae011={a11}(auditBackfill 经办回填)")
if not S.get("W1-add"):
    print("ABORT: W1 新增腿失败(fail-fast·后继腿依赖写面通)"); sys.exit(1)

# ══ W2 修改腿: REQ-0b280d12 modified(FX1 atc405) ══
sec("W2 修改腿 modified")
st2, r2 = post(qurl(SAVE, ""), {"store": "tc40Store", "aae011": OPR,
    "rows": [{"__state": "modified", "atc400": FX1, "atc405": "6666.66"}]})
w2 = psql(f"SELECT atc405 FROM tc40 WHERE atc400={FX1}")
chk("W2-mod", st2 == 200 and r2.get("updated") == 1 and w2 == "6666.66",
    f"updated={r2.get('updated')}·tc40[{FX1}].atc405={w2}(预期 6666.66)")

# ══ W3 删除腿正支: REQ-3e6e79c3 tc40Store deleted→逻辑删 ══
sec("W3 删除腿正支(REQ-3e6e79c3 拦截→TdiwCases)")
st3, r3 = post(qurl(DEL, ""), {"store": "tc40Store", "aae011": OPR,
    "rows": [{"__state": "deleted", "atc400": FX2}]})
v3 = psql(f"SELECT bae_void FROM tc40 WHERE atc400={FX2}")
chk("W3-del", st3 == 200 and r3.get("deleted") == 1 and r3.get("updated") == 0 and v3 == "1",
    f"deleted={r3.get('deleted')}·updated={r3.get('updated')}"
    f"·tc40[{FX2}].bae_void={v3}(EQ3 值域 '1'=逻辑删)·物理行仍在(EQ2)")

# ══ W3n 负支: 不存在键 deleted=0(计数如实·345 W1n 课) ══
sec("W3n 负支不存在键")
st3n, r3n = post(qurl(DEL, ""), {"store": "tc40Store", "aae011": OPR,
    "rows": [{"__state": "deleted", "atc400": FXN}]})
chk("W3n-neg", st3n == 200 and r3n.get("deleted") == 0,
    f"deleted={r3n.get('deleted')}(预期 0 无错=UPDATE 实际命中行·ids.size 虚报已除)")

# ══ W4 混合腿: [deleted+modified] 同请求(拦截 rest→通用执行器分派) ══
sec("W4 混合腿 deleted+modified 同请求")
st4, r4 = post(qurl(DEL, ""), {"store": "tc40Store", "aae011": OPR,
    "rows": [{"__state": "deleted", "atc400": FX3},
             {"__state": "modified", "atc400": FX1, "atc406": 777.77}]})
v4 = psql(f"SELECT bae_void FROM tc40 WHERE atc400={FX3}")
w4 = psql(f"SELECT atc406 FROM tc40 WHERE atc400={FX1}")
chk("W4-mixed", st4 == 200 and r4.get("deleted") == 1 and r4.get("updated") == 1
    and v4 == "1" and w4 == "777.77",
    f"deleted={r4.get('deleted')}·updated={r4.get('updated')}·tc40[{FX3}].bae_void={v4}"
    f"·tc40[{FX1}].atc406={w4}(拦截 rest 分派=修改面照走通用执行器·同形母本 345 e6b5df95)")

# ══ EQ 等价面三断(EQ1 查询不见+对照仍见+EQ2 COUNT 不减+EQ3 已 W3) ══
sec("EQ-post 等价面三断")
q1p = get(qurl(IWQ, f"store=tc40Store&{urllib.parse.quote('aac003__rlike')}=%E6%9D%8EUAT349B&bae_void=0&page=1&pageSize=10"))
q2p = get(qurl(IWQ, f"store=tc40Store&{urllib.parse.quote('aac003__rlike')}=%E5%BC%A0UAT349A&bae_void=0&page=1&pageSize=10"))
cnt_after = int(psql("SELECT count(*) FROM tc40"))
fx23 = int(psql(f"SELECT count(*) FROM tc40 WHERE atc400 IN ({FX2},{FX3})"))
chk("EQ-post", len(q1p.get("rows", [])) == 0 and len(q2p.get("rows", [])) == 1
    and cnt_after == TC40_ALL0 + 1 and fx23 == 2,
    f"EQ1 删除后 rlike 李UAT349B→{len(q1p.get('rows', []))}(预期 0=查询不见)"
    f"·对照 张UAT349A→{len(q2p.get('rows', []))}(预期 1=未删仍见)"
    f"·EQ2 物理 COUNT {TC40_ALL0}→{cnt_after}(+1=W1 新增真写面·被删 FX2/FX3 行物理仍在 {fx23}/2"
    f"=逻辑删物理行保留)")

# ══ Q1 弹窗检索腿: REQ-26f2b364 tc90Store 纯读(live 行·G1 形) ══
sec("Q1 弹窗检索腿(纯读·G1 形)")
q1s = get(qurl(QS, f"store=tc90Store&{urllib.parse.quote('aac002__rlike')}={urllib.parse.quote(LIVE002)}&pageSize=5"))
hit = any(r.get("aac002") == LIVE002 for r in q1s.get("rows", []))
chk("Q1-qs", len(q1s.get("rows", [])) >= 1 and hit,
    f"REQ-26f2b364 aac002__rlike live 行→rows={len(q1s.get('rows', []))}"
    f"·命中={hit}(检索选人通路 live·iwPick tc90→tc40 映射=前端层 ui 覆盖)")

# ══ AU audit 逐 code delta=POST 数(321 课·留痕不清场) ══
sec("AU audit 逐 POST 留痕")
AU1 = {c: int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='interaction:{c}'") or 0)
       for c in [SAVE, DEL]}
U1 = int(psql(f"SELECT count(*) FROM wb_audit_log WHERE aae011='{OPR}' AND action LIKE 'interaction:%'"))
a3 = psql(f"SELECT count(*) FROM wb_audit_log WHERE action='interaction:{DEL}' AND id>{AU0_ID} AND aae011='{OPR}'")
postn = {SAVE: 2, DEL: 3}   # SAVE=W1+W2; DEL=W3+W3n+W4
chk("AU", all(AU1[c] - AU0[c] == postn[c] for c in postn) and U1 - U0 == 5,
    f"delta={{{', '.join(f'{c[:12]}…: {AU1[c]-AU0[c]}' for c in postn)}}}"
    f"(POST 数={postn})·aae011={OPR} 段内={U1-U0}(预期 5)·闸3 aae011=jiaq={a3}/3")

# ══ S9 终清+SWEEP+seq 账平 ══
sec("S9 终清+SWEEP+seq 账平")
c9 = psql(f"DELETE FROM tc40 WHERE atc400 > 10000000")
print(f"S9 终清: {c9.splitlines()}")
SW = {
    "tc40带内": int(psql(f"SELECT count(*) FROM tc40 WHERE atc400 BETWEEN {BLO} AND {BHI}")),
    "tc40seq域": int(psql("SELECT count(*) FROM tc40 WHERE atc400 > 10000000")),
    "tc40生产": int(psql("SELECT count(*) FROM tc40")),
    "tc40void1": int(psql("SELECT count(*) FROM tc40 WHERE bae_void='1'")),
    "ac01": int(psql("SELECT count(*) FROM ac01")),
    "tc90": int(psql("SELECT count(*) FROM tc90")),
}
S1 = {s: seq_of(s) for s in SEQS}
chk("S9-SWEEP", SW["tc40带内"] == 0 and SW["tc40seq域"] == 0 and SW["tc40生产"] == TC40_B
    and SW["tc40void1"] == 0,
    f"夹具全清(带内=0·seq域=0)·生产复归 {SW['tc40生产']}={TC40_B} 全 void='0'(void1={SW['tc40void1']})"
    f"·纯读面 ac01={SW['ac01']}/tc90={SW['tc90']} 零触碰(本批写面唯 tc40)")
chk("S9-seq", S1["seq_tc40_atc400"] - S0["seq_tc40_atc400"] == 1
    and S1["wb_audit_log_id_seq"] - S0["wb_audit_log_id_seq"] == 5,
    f"seq_tc40_atc400 {S0['seq_tc40_atc400']}→{S1['seq_tc40_atc400']}(Δ={S1['seq_tc40_atc400']-S0['seq_tc40_atc400']}"
    f"·预期 1=W1 唯一 persist·allocationSize=1)"
    f"·audit_id_seq Δ={S1['wb_audit_log_id_seq']-S0['wb_audit_log_id_seq']}(预期 5=5 POST 留痕)")

# ══ 汇总 ══
fails = [k for k, v in S.items() if not v]
print(f"\n══ probe349 汇总: {len(S)-len(fails)}/{len(S)} PASS" + (f" · FAIL={fails}" if fails else " · ALL GREEN") + " ══")
sys.exit(1 if fails else 0)
