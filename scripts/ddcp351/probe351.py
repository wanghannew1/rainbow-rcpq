# -*- coding: utf-8 -*-
"""probe351 — 351 批(波D tdbd 弹窗级批·M23 判死结案+M24/M25 已实施候验摘池)API 探针(337/345/347/349 形制):
  带=ac10 id/atc900 显式 9e8 键域 [900035100,900035499](前七批互斥: 337/700-999·339/4100-4199·
  ui339/4200-4299·341/900034300-4399·345/900034500-4699·347 ab01 树 id 族+ui347/9000348xx·
  349/900034900-999 全域互斥·ac10 首用零前批占用); ui351 带=tc90/tb91 [900035550,900035599]
  (S9 SWEEP 分域双清)。
  W4 mx 只读查询腿 REQ-6fba876a(M23 数据面通道在册可用验证·atc9e0=FX 带·判死结案申报材料)
  /W1 passJs '3' 正支 POST /proc PKG_RCPQ_FZ.PRC_PASS_JS(appCode=1·FX-A 批量翻'3')
  /EQ1 过件后待审视图零行(查询不见)+EQ2 物理 COUNT 不减+EQ3 谓词排除双件(FX-B atc9t4='1' 不翻·
  FX-C aac101='5' 不翻)/W2 '4' 支(重置→'4')/W3 负支不存在键(UPDATE 0 行 appCode=1=旧静默语义)
  /AU audit delta=POST 数(id 基线 321 课·留痕不清场)
  /SEQS 12 canonical 全零 delta 段声明(写面全 UPDATE 零 INSERT·夹具显式键=零发号·
  发号抬段先查=零新激活如实申报·347 净③/349 净① 恒行兑现)
  /S9 SWEEP ac10+tb91+tc90 三带域零残留+seq 账平+audit 留痕。
  三闸: 闸1 写面键∈夹具显式键(9e8 带); 闸2 POST body atc900∈夹具字面; 闸3 audit aae011=jiaq。
"""
import json
import subprocess
import sys
import time
import datetime
import urllib.parse
import urllib.request
import urllib.error

BASE = "http://127.0.0.1:8080"
OPR = "jiaq"
BLO, BHI = 900035100, 900035499       # probe ac10 带
UBLO, UHI = 900035550, 900035599      # ui351 tc90/tb91 带(S9 跨带 SWEEP)
FXA, FXB, FXC = 900035101, 900035102, 900035103
FXE0 = 900035100                      # atc9e0 键(mx 弹窗检索键·W4)
FXN = 900035199                       # 带内未插键(负支)
PASS = "PKG_RCPQ_FZ.PRC_PASS_JS"
MXQ = "REQ-6fba876ae3094f92bcac7efba29646fb"    # mx 明细查询(旧 tdbd_dialog_mx.js:7)
JSQ = "REQ-91c018ad83de4f87ac785f94a3bef152"    # mxjs 补退明细查询(旧 tdbd_dialog_mxjs.js:8)
SEQS = ["seq_tb91_atb910", "seq_tc90_list_ikey", "seq_tc90_atc900", "seq_tc93_atc930",
        "seq_tb99_atb990", "wb_audit_log_id_seq", "seq_tb96_atb960", "seq_tb97_atb970",
        "seq_tb9a_atb9a0", "seq_aa04_aaa040", "seq_sys_baz001", "seq_sys_baz002"]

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

print(f"probe351 run @ {datetime.datetime.now():%Y-%m-%d %T} (app=8080)")

# ══ S0 批始: seq 定界 snap+重入自清+基线(T0 先拍后插=323 课·seq_snap 先拍后清=317 课) ══
sec("S0 批始 snap+重入自清+基线")
S0 = {s: seq_of(s) for s in SEQS}
print(f"S0 seq snap(12 canonical): {S0}")
AU0_ID = int(psql("SELECT COALESCE(max(id),0) FROM wb_audit_log"))
print(f"S0 audit id 基线={AU0_ID}")
c1 = psql(f"DELETE FROM ac10 WHERE id >= {BLO} AND id <= {UHI}")   # 重入自清=双带兜底(281 课)
c2 = psql(f"DELETE FROM tb91 WHERE atb910 >= {UBLO} AND atb910 <= {UHI}")
c3 = psql(f"DELETE FROM tc90 WHERE atc900 >= {UBLO} AND atc900 <= {UHI}")
print(f"S0 重入自清: ac10={c1.splitlines()} tb91={c2.splitlines()} tc90={c3.splitlines()}")
BAND0 = int(psql(f"SELECT count(*) FROM ac10 WHERE id BETWEEN {BLO} AND {UHI}"))
AC10_B = int(psql("SELECT count(*) FROM ac10"))
P22 = int(psql("SELECT count(*) FROM ac10 WHERE aac101='2' AND atc9t4='2'"))
print(f"S0 基线: ac10={AC10_B}·带内={BAND0}(预期 0)·aac101='2'∧atc9t4='2' 生产存量={P22}(待审中间态)")
if BAND0 != 0 or AC10_B == 0:
    print("ABORT: S0 夹具带不净/生产基线异常(fail-fast·不进写面)")
    sys.exit(1)

# ══ FX 夹具落位(显式键·零序列消耗) ══
sec("FX 夹具落位(3 行·9e8 显式键)")
ins = psql(
    f"INSERT INTO ac10 (id, atc900, aac101, atc9t4, atc932, atc9e0) VALUES ({FXA}, {FXA}, '2', '2', 1, {FXE0})",
    f"INSERT INTO ac10 (id, atc900, aac101, atc9t4, atc932, atc9e0) VALUES ({FXB}, {FXA}, '2', '1', 2, {FXE0})",
    f"INSERT INTO ac10 (id, atc900, aac101, atc9t4, atc932, atc9e0) VALUES ({FXC}, {FXA}, '5', '2', 3, {FXE0})")
ok_ins = not ins.startswith("PGERR")
gate1 = all(BLO <= k <= UHI for k in [FXA, FXB, FXC, FXE0])
chk("S0-FX", ok_ins and gate1,
    f"夹具 3 行落位·闸1 键∈[{BLO},{UHI}]={gate1}·零序列消耗(显式键)")
if not (ok_ins and gate1):
    print("ABORT: FX 落位失败"); sys.exit(1)
AC10_ALL0 = int(psql("SELECT count(*) FROM ac10"))   # EQ2 基线=夹具插入后(349 run6 课: 基线时点当场拍)
print(f"EQ2 基线 AC10_ALL0={AC10_ALL0}(生产 {AC10_B}+夹具 3)")

# ══ W4 mx 只读查询腿(REQ-6fba876a·M23 数据面通道在册可用·纯读) ══
sec("W4 mx 只读查询腿 REQ-6fba876a(M23 数据面通道)")
w4 = get(qurl(MXQ, f"store=ac10Store&aac101=5&atc9e0={FXE0}&page=1&pageSize=50"))
w4rows = [r for r in w4.get("rows", []) if r.get("aac101") == "5"]
chk("W4", len(w4rows) >= 1 and any(r.get("id") == FXC or int(r.get("id") or 0) == FXC for r in w4rows),
    f"aac101='5'∧atc9e0={FXE0}→{len(w4.get('rows', []))} 行·FXC(id={FXC}) 可见=旧 mx.js :6-10 查询腿等价"
    f"(M23 数据面通道 registry method:query 活·判死结案=仅 UI 入口死非数据面死)")

# ══ EQ-pre: 过件前 mxjs 待审查询可见(REQ-91c018ad·条件 aac101='2'∧atc9t4='2'∧atc900 verbatim) ══
sec("EQ-pre 过件前待审查询 1 行")
pre = get(qurl(JSQ, f"store=ac10Store&aac101=2&atc9t4=2&atc900={FXA}&sort=atc932&order=asc&page=1&pageSize=50"))
pre_ids = [int(r.get("id") or 0) for r in pre.get("rows", [])]
chk("EQ-pre", len(pre_ids) == 1 and pre_ids[0] == FXA,
    f"过件前待审视图={len(pre_ids)} 行·id={pre_ids}(预期 [FXA]·FXB atc9t4='1'/FXC aac101='5' 谓词排除)")

# ══ W1 passJs '3' 正支(全部审核通过·批量 UPDATE) ══
sec("W1 PRC_PASS_JS '3' 正支")
st, w1 = post(f"{BASE}/proc/" + urllib.parse.quote(PASS), {"atc900": str(FXA), "atc9t4": "3"})
fxa1 = psql(f"SELECT atc9t4 FROM ac10 WHERE id={FXA}")
chk("W1", st == 200 and w1.get("appCode") == 1 and fxa1 == "3",
    f"appCode={w1.get('appCode')}·FX-A atc9t4: '2'→'{fxa1}'(批量过件·闸2 atc900={FXA}∈夹具)")

# ══ EQ1/EQ2/EQ3 等价面三断(349 形) ══
sec("EQ 等价面三断")
eq1 = get(qurl(JSQ, f"store=ac10Store&aac101=2&atc9t4=2&atc900={FXA}&sort=atc932&order=asc&page=1&pageSize=50"))
AC10_ALL1 = int(psql("SELECT count(*) FROM ac10"))
eq3 = psql(f"SELECT id, atc9t4 FROM ac10 WHERE id IN ({FXA},{FXB},{FXC}) ORDER BY id")
eq3m = dict((l.split("|")[0], l.split("|")[1]) for l in eq3.splitlines())
chk("EQ1", len(eq1.get("rows", [])) == 0,
    f"过件后待审视图={len(eq1.get('rows', []))} 行(预期 0=查询不见·旧物理删同态)")
chk("EQ2", AC10_ALL1 == AC10_ALL0, f"物理 COUNT {AC10_ALL0}→{AC10_ALL1} 不减(UPDATE 非删)")
chk("EQ3", eq3m.get(str(FXA)) == "3" and eq3m.get(str(FXB)) == "1" and eq3m.get(str(FXC)) == "2",
    f"值域 FX-A='3'/FX-B='1'(atc9t4 谓词排除)/FX-C='2'(aac101 谓词排除) :: {eq3m}")

# ══ W2 '4' 支(审核不通过·重置→'4') ══
sec("W2 PRC_PASS_JS '4' 支")
rst = psql(f"UPDATE ac10 SET atc9t4='2' WHERE id={FXA}")
st, w2 = post(f"{BASE}/proc/" + urllib.parse.quote(PASS), {"atc900": str(FXA), "atc9t4": "4"})
fxa2 = psql(f"SELECT atc9t4 FROM ac10 WHERE id={FXA}")
chk("W2", st == 200 and w2.get("appCode") == 1 and fxa2 == "4",
    f"appCode={w2.get('appCode')}·FX-A atc9t4: '2'→'{fxa2}'(M25 同过程不同参数定谳·mxjs.js :17-18)")

# ══ W3 负支不存在键(UPDATE 0 行 appCode=1=旧静默语义) ══
sec("W3 负支不存在键")
st, w3 = post(f"{BASE}/proc/" + urllib.parse.quote(PASS), {"atc900": str(FXN), "atc9t4": "3"})
band3 = int(psql(f"SELECT count(*) FROM ac10 WHERE id={FXN}"))
chk("W3", st == 200 and w3.get("appCode") == 1 and band3 == 0,
    f"不存在键 {FXN}→appCode={w3.get('appCode')}·带内行={band3}(零行 UPDATE 静默=旧 :20-26 同支·W1n 计数如实族)")

# ══ AU audit 留痕(3 POST·id 基线 delta·321 课·345 先例: probe 通道 aae011=␀ 如实) ══
sec("AU audit 留痕")
au_rows = psql(f"SELECT count(*) FROM wb_audit_log WHERE id > {AU0_ID} AND action LIKE 'proc:PKG_RCPQ_FZ.PRC_PASS_JS'")
au_detail = psql(f"SELECT id, aae011, substring(detail,1,50) FROM wb_audit_log WHERE id > {AU0_ID} AND action LIKE 'proc:PKG_RCPQ_FZ.PRC_PASS_JS' ORDER BY id")
n_post = 3
gate3 = all(f'"atc900":"{k}"' in au_detail for k in [str(FXA), str(FXN)])
chk("AU", int(au_rows) == n_post and gate3,
    f"audit delta={au_rows}(预期 {n_post}=W1+W2+W3 逐 POST 留痕·闸3 detail atc900∈夹具字面={gate3})\n"
    f"  rows(aae011=␀=345 先例 probe 通道无 oper 上下文·如实): {au_detail}")

# ══ SEQS: 业务 11 seq 全零+audit_seq delta==n_post(留痕自耗互恰) ══
sec("SEQS 业务 11 seq 全零+audit_seq 自耗互恰")
S1 = {s: seq_of(s) for s in SEQS}
deltas = {s: S1[s] - S0[s] for s in SEQS}
biz_nonzero = {s: d for s, d in deltas.items() if s != "wb_audit_log_id_seq" and d != 0}
au_delta = deltas["wb_audit_log_id_seq"]
chk("SEQS-ZERO", not biz_nonzero and au_delta == n_post,
    f"业务 11 seq 全零({('异常: '+str(biz_nonzero)) if biz_nonzero else 'PASS'})"
    f"·wb_audit_log_id_seq delta={au_delta}==POST 数 {n_post}(audit 留痕自耗=互恰非业务发号)"
    f"·写面全 UPDATE 零 INSERT·发号抬段先查=零新激活如实申报")

# ══ S9 SWEEP+seq 账平 ══
sec("S9 SWEEP+seq 账平")
d1 = psql(f"DELETE FROM ac10 WHERE id >= {BLO} AND id <= {UHI}")
S2 = {s: seq_of(s) for s in SEQS}
sweep = {
    "ac10 带域": int(psql(f"SELECT count(*) FROM ac10 WHERE id BETWEEN {BLO} AND {UHI}")),
    "tb91 ui带": int(psql(f"SELECT count(*) FROM tb91 WHERE atb910 BETWEEN {UBLO} AND {UHI}")),
    "tc90 ui带": int(psql(f"SELECT count(*) FROM tc90 WHERE atc900 BETWEEN {UBLO} AND {UHI}")),
    "ac10 生产": int(psql(f"SELECT count(*) FROM ac10 WHERE id < {BLO} OR id > {UHI}")),
}
seq_ok = all(S2[s] == S1[s] for s in SEQS)
au_keep = int(psql(f"SELECT count(*) FROM wb_audit_log WHERE id > {AU0_ID} AND action LIKE 'proc:PKG_RCPQ_FZ.PRC_PASS_JS'"))
chk("S9", all(v == 0 for k, v in sweep.items() if k != "ac10 生产") and sweep["ac10 生产"] == AC10_B
    and seq_ok and au_keep == n_post,
    f"SWEEP {sweep}(生产基线 {AC10_B} 恒)·seq 账平={seq_ok}·audit 留痕 {au_keep} 行不清场\n"
    f"  S9 清场: {d1.splitlines()}")

ok = sum(1 for v in S.values() if v)
print(f"\n== probe351 {ok}/{len(S)} {'ALL PASS' if ok == len(S) else 'FAIL'} @ {datetime.datetime.now():%T}")
sys.exit(0 if ok == len(S) else 1)
