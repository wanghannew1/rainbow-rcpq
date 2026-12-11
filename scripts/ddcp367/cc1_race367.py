# -*- coding: utf-8 -*-
"""cc1_race367 — CC-1 随批竞态证据腿(单367 §二.4·B2 判例形双线程并发实测·probe347 形制):
  R1 同单元/同月并发双跑(roster RA 6 人×双线程 Barrier 对齐): 断言=不变式而非定值——
     tc93 新侧仅 PK(atc930) 无复合 UK(旧 UK_TC93_PART 含 ATC900 未随迁=本批普查净发现)
     ⇒ DUP 静默支(isDup)永不触发 ⇒ 双线程各产全套, 终态∈{6,12} 且逐人∈{1,2}·零丢人;
     终态=12 即 duplication face 见证(静默行翻倍零提示=四坏结局之首的实证取样),
     终态=6 即 B 的 DELETE 落在 A 提交后=正常重跑语义。两态皆如实申报(证据腿非回归门)。
  R2 跨单元并发(roster RB 2 人 vs RC 1 人·单发× Barrier 对齐): 硬门=各单元恰产自身
     人数(RB=2, RC=1)=链间零串扰(逐单元 DELETE 域隔离+行级无交叠)。
  tx 面: 双线程均走 @Transactional 收口链(修复后)——任一线程中途失败=仅己回滚不污他线程
     (R1 双成功形下表现为终态两态定界, R2 硬门定值)。
  三闸(347 追认形): 闸1 写面键全∈夹具显式键域 1073670000-1073670999(发号域>1e7 恒行);
     闸2 POST body 域键∈夹具字面; 闸3 audit 留痕 aae011=P367CC1R。
  谱系: seq_tc93_atc930 预期=12(R1 双线程 6+6·nextval 先于写入序列不回滚)+3(R2 2+1)=15,
     其余四序列零·明示声明; audit 四 POST 各+1(REQUIRES_NEW 留痕不清场)。
  运行窗: 须夜同步完成后(探针写 tc93·同步重写同步表不得并行)。
"""
import json
import os
import subprocess
import datetime
import urllib.parse
import urllib.request
import sys

# 凭据 env 必取形(单371 T6 勘误A整改·无默认·缺失即 SystemExit·恒行4 凭据零字面量)
PGPASSWORD = os.environ.get("PGPASSWORD")
if not PGPASSWORD:
    raise SystemExit("PGPASSWORD 未设(env 必取形·勘误A整改)")
import threading
import time

BASE = "http://localhost:8080"
PG = ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-t", "-A"]
OPR = "P367CC1R"                      # 竞态腿夹具经办(audit 闸3·与原子性腿 P367CC1T 分离)
TAG = "R36"                           # roster atc937 varchar(3)
U_A, A_A, T_A = 1073670310, 1073670320, 1073670330   # R1 单元 RA(ab01/tb90/tb93 链)
U_B, A_B, T_B = 1073670350, 1073670360, 1073670370   # R2 单元 RB
U_C, A_C, T_C = 1073670390, 1073670400, 1073670410   # R2 单元 RC
PA = [1073670341 + i for i in range(6)]              # RA 6 人(tc90.atc900=atb900 指回 TA)
PB = [1073670381, 1073670382]                        # RB 2 人
PC = [1073670421]                                    # RC 1 人
LO, HI = 1073670000, 1073670999
M_A, M_B, M_C = "229912", "229911", "229910"
SEQS = ["seq_tc93_atc930", "seq_tc07_atc070", "seq_tc08_atc080", "seq_sys_baz001", "seq_sys_baz002"]
N_A = len(PA)   # 6
FAILS = []

def psql(*stmts):
    r = subprocess.run(PG + ["-v", "ON_ERROR_STOP=1"] + sum([["-c", s] for s in stmts], []),
                       capture_output=True, text=True, env={"PGPASSWORD": PGPASSWORD, "PATH": "/usr/bin:/bin"})
    if r.returncode != 0:
        raise SystemExit(f"PGERR(基础设施错·fail-fast): {r.stderr.strip()[:300]}")
    return r.stdout.strip()

def post(path, body, timeout=120):
    req = urllib.request.Request(BASE + path, method="POST",
        data=json.dumps(body).encode("utf-8"), headers={"Content-Type": "application/json"})
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, json.loads(r.read().decode("utf-8")), time.time() - t0
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode("utf-8", "replace") or "{}"), time.time() - t0

def seq_of(name):
    row = psql(f"SELECT last_value, is_called FROM {name}").split("|")
    return int(row[0]) + (1 if row[1] == "t" else 0)

def cnt(sql):
    return int(psql(sql))

def chk(tag, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {tag}" + (f" :: {detail}" if detail else ""))
    if not ok:
        FAILS.append(tag)
    return bool(ok)

N = [0]
def sec(t):
    N[0] += 1
    print(f"\n──── {N[0]:02d} {t} ────")

print(f"cc1_race367 run @ {datetime.datetime.now():%Y-%m-%d %T} (app=8080·B2 判例形双线程)")

# ── S0 批始: seq snap + 重入自清 + 夹具 + 前置闸 ──
sec("S0 批始 seq snap + 重入自清 + 夹具装载(三单元链 RA6/RB2/RC1)")
S0 = {s: seq_of(s) for s in SEQS}
print(f"S0 seq snap: {S0}")
AU0 = int(psql("SELECT COALESCE(max(id),0) FROM wb_audit_log"))
print(f"S0 audit 基线 id>={AU0}")
# 闸0: tc93 复合 UK 缺席前置核实(本探针断言形状的取材锚)
uk = psql("SELECT count(*) FROM pg_constraint WHERE conrelid='tc93'::regclass AND contype='u'")
chk("G0 tc93 零复合 UK(断言取材锚·普查净发现)", uk == "0", f"u_count={uk}")
c = psql(
    f"DELETE FROM tc93 WHERE atc937='{TAG}' OR atb930 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tc07 WHERE atc900 BETWEEN {LO} AND {HI} OR atc070 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tc08 WHERE atc900 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tc90 WHERE atc900 BETWEEN {LO} AND {HI} OR aab001 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tb93 WHERE atb930 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tb90 WHERE aab001 BETWEEN {LO} AND {HI} OR atb900 BETWEEN {LO} AND {HI}",
    f"DELETE FROM ab01 WHERE aab001 BETWEEN {LO} AND {HI}",
    f"DELETE FROM sys_org_user_unit WHERE aae011='{OPR}'")
print(f"S0 重入自清: {c.splitlines()}")
def tc90_row(cid, unit, ab, person, t90, nm, cc, mm):
    return (f"({cid},{unit},{ab},{person},{t90},'{nm}','236719001001001{cc[:2]}','{OPR}','3','{mm}',"
            f"'{mm[:4]}-{mm[4:]}-01')")
ins_tc90 = ",".join(
    [tc90_row(p, U_A, A_A, 1073670500 + i, T_A, f"竞A{i}", f"PA{i}", M_A) for i, p in enumerate(PA)] +
    [tc90_row(p, U_B, A_B, 1073670600 + i, T_B, f"竞B{i}", f"PB{i}", M_B) for i, p in enumerate(PB)] +
    [tc90_row(p, U_C, A_C, 1073670700 + i, T_C, f"竞C{i}", f"PC{i}", M_C) for i, p in enumerate(PC)])
c = psql(
    f"INSERT INTO sys_org_user_unit (aae011, aae017) VALUES ('{OPR}','夹具367竞态探针')",
    f"INSERT INTO ab01 (aab001, aab004) VALUES ({A_A},'竞单元A'),({A_B},'竞单元B'),({A_C},'竞单元C')",
    f"INSERT INTO tb90 (atb900, aab001, bae_void, atb90ac) VALUES ({T_A},{A_A},'0','01'),({T_B},{A_B},'0','01'),({T_C},{A_C},'0','01')",
    f"INSERT INTO tb93 (atb930, atb900, aab001, atb931) VALUES ({U_A},{T_A},{A_A},'竞A'),({U_B},{T_B},{A_B},'竞B'),({U_C},{T_C},{A_C},'竞C')",
    f"INSERT INTO tc90 (atc900, atb930, aab001, aac001, atb900, aac003, aac002, aae011, atb90r, aae002, atc90c) VALUES {ins_tc90}")
print(f"S0 夹具装载: {len(c.splitlines())} 行")
chk("G1 夹具基线: tc90=9 tb93=3 tb90=3 ab01=3",
    cnt(f"SELECT count(*) FROM tc90 WHERE atb930 BETWEEN {LO} AND {HI}") == 9 and
    cnt(f"SELECT count(*) FROM tb93 WHERE atb930 BETWEEN {LO} AND {HI}") == 3 and
    cnt(f"SELECT count(*) FROM tb90 WHERE atb900 BETWEEN {LO} AND {HI}") == 3 and
    cnt(f"SELECT count(*) FROM ab01 WHERE aab001 BETWEEN {LO} AND {HI}") == 3)

def proc(name, body):
    return post("/proc/" + urllib.parse.quote(name), body)

def leg_snap(tag):
    d = {s: seq_of(s) for s in SEQS}
    print(f"[SNAP] {tag}: " + " ".join(f"{s.split('_',1)[1]}={d[s]-S0[s]:+d}" for s in SEQS))
    return d

# ── R1: 同单元/同月并发双跑(Barrier 对齐) ──
sec(f"R1 同单元并发: roster({U_A},{M_A},{TAG}) × 双线程 Barrier")
au = int(psql("SELECT COALESCE(max(id),0) FROM wb_audit_log"))
leg_snap("R1 前")
bar = threading.Barrier(2)
out = {}
def runner(k):
    bar.wait()
    out[k] = proc("PKG_工资发放.PRC_工资花名册",
                  {"atb930": str(U_A), "atc931": M_A, "atc937": TAG, "aae011": OPR})
t1 = threading.Thread(target=runner, args=(1,)); t2 = threading.Thread(target=runner, args=(2,))
t1.start(); t2.start(); t1.join(180); t2.join(180)
for k in (1, 2):
    st, r, dt = out[k]
    print(f"R1 t{k}: {st} {json.dumps(r, ensure_ascii=False)[:120]} ({dt:.2f}s)")
    chk(f"A1{chr(96+k)} 线程{k} appCode=1(竞态下零报错面)", st == 200 and r.get("appCode") == 1, str(r.get("appCode")))
tot = cnt(f"SELECT count(*) FROM tc93 WHERE atb930={U_A} AND atc931={M_A} AND atc937='{TAG}'")
pers = psql(f"SELECT aac001, count(*) FROM tc93 WHERE atb930={U_A} AND atc931={M_A} AND atc937='{TAG}' GROUP BY aac001").splitlines()
dist = {ln.split("|")[0]: int(ln.split("|")[1]) for ln in pers if ln}
chk("A1c 逐人计数∈{1,2}(无部分态·无丢人)",
    len(dist) == N_A and all(v in (1, 2) for v in dist.values()), f"distinct={len(dist)} dist={dist}")
dup_witnessed = tot == 2 * N_A
chk("A1d 终态∈{6,12}(定界不变式·两态语义如实)", tot in (N_A, 2 * N_A), f"total={tot}")
print(f"[R1 取样] 终态={tot} → " + ("⭐duplication face 见证(行翻倍零提示=CC-6 行锁申报核心证据)"
      if dup_witnessed else "B-DELETE 落 A 提交后=重跑语义态(face 可能性仍在=零 UK·未见证本跑)"))
chk("A1e audit 双 POST 各+1",
    cnt(f"SELECT count(*) FROM wb_audit_log WHERE id>{au} AND aae011='{OPR}' AND action LIKE 'proc:%'") == 2)
leg_snap("R1 后(预期 seq_tc93_atc930=12·双线程各 6 nextval 不回滚)")

# ── R2: 跨单元并发(硬门) ──
sec(f"R2 跨单元并发: roster({U_B},{M_B}) vs roster({U_C},{M_C}) 单发× Barrier")
au = int(psql("SELECT COALESCE(max(id),0) FROM wb_audit_log"))
leg_snap("R2 前")
bar = threading.Barrier(2)
out2 = {}
def runner_b(): bar.wait(); out2["b"] = proc("PKG_工资发放.PRC_工资花名册",
    {"atb930": str(U_B), "atc931": M_B, "atc937": TAG, "aae011": OPR})
def runner_c(): bar.wait(); out2["c"] = proc("PKG_工资发放.PRC_工资花名册",
    {"atb930": str(U_C), "atc931": M_C, "atc937": TAG, "aae011": OPR})
tb_ = threading.Thread(target=runner_b); tc_ = threading.Thread(target=runner_c)
tb_.start(); tc_.start(); tb_.join(180); tc_.join(180)
for k, r_ in (("b", "appCode"), ("c", "appCode")):
    st, r, dt = out2[k]
    print(f"R2 {k}: {st} {json.dumps(r, ensure_ascii=False)[:120]} ({dt:.2f}s)")
    chk(f"A2{k} 单元{k.upper()} appCode=1", st == 200 and r.get(r_) == 1, str(r.get(r_)))
n_b = cnt(f"SELECT count(*) FROM tc93 WHERE atb930={U_B} AND atc937='{TAG}'")
n_c = cnt(f"SELECT count(*) FROM tc93 WHERE atb930={U_C} AND atc937='{TAG}'")
chk("A2c ★跨单元硬门: RB=2 RC=1(链间零串扰)", n_b == 2 and n_c == 1, f"RB={n_b} RC={n_c}")
chk("A2d audit 双 POST 各+1",
    cnt(f"SELECT count(*) FROM wb_audit_log WHERE id>{au} AND aae011='{OPR}' AND action LIKE 'proc:%'") == 2)
leg_snap("R2 后(预期 seq_tc93_atc930 累计=15)")

# ── S9 收尾: SWEEP 清场 + 账面申报 ──
sec("S9 SWEEP 清场 + 账面申报(自产面完整覆盖: tc93/tc07/tc08/tc90/tb93/tb90/ab01/user)")
psql(
    f"DELETE FROM tc93 WHERE atc937='{TAG}' OR atb930 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tc07 WHERE atc900 BETWEEN {LO} AND {HI} OR atc070 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tc08 WHERE atc900 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tc90 WHERE atc900 BETWEEN {LO} AND {HI} OR aab001 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tb93 WHERE atb930 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tb90 WHERE aab001 BETWEEN {LO} AND {HI} OR atb900 BETWEEN {LO} AND {HI}",
    f"DELETE FROM ab01 WHERE aab001 BETWEEN {LO} AND {HI}",
    f"DELETE FROM sys_org_user_unit WHERE aae011='{OPR}'")
SW = []
for tb, where in [("tc93", f"atc937='{TAG}' OR atb930 BETWEEN {LO} AND {HI}"),
                  ("tc07", f"atc900 BETWEEN {LO} AND {HI} OR atc070 BETWEEN {LO} AND {HI}"),
                  ("tc08", f"atc900 BETWEEN {LO} AND {HI}"),
                  ("tc90", f"atc900 BETWEEN {LO} AND {HI} OR aab001 BETWEEN {LO} AND {HI}"),
                  ("tb93", f"atb930 BETWEEN {LO} AND {HI}"),
                  ("tb90", f"aab001 BETWEEN {LO} AND {HI} OR atb900 BETWEEN {LO} AND {HI}"),
                  ("ab01", f"aab001 BETWEEN {LO} AND {HI}"),
                  ("sys_org_user_unit", f"aae011='{OPR}'")]:
    n = cnt(f"SELECT count(*) FROM {tb} WHERE {where}")
    SW.append(chk(f"S9 清场验证 {tb}=0", n == 0, f"count={n}"))
fin = {s: seq_of(s) for s in SEQS}
deltas = {s: fin[s] - S0[s] for s in SEQS}
print(f"S9 seq 终态 deltas(序列不回滚·谱系申报): {deltas}")
exp = {"seq_tc93_atc930": 15, "seq_tc07_atc070": 0, "seq_tc08_atc080": 0,
       "seq_sys_baz001": 0, "seq_sys_baz002": 0}
chk("SQ seq 谱系=预期账(R1 双线程 12+R2 3=15·其余零)", deltas == exp, f"实={deltas} 预={exp}")
chk("AU audit 四 POST=4(REQUIRES_NEW 留痕不清场)",
    cnt(f"SELECT count(*) FROM wb_audit_log WHERE id>{AU0} AND aae011='{OPR}' AND action LIKE 'proc:%'") == 4)

core = [f for f in FAILS if "★" in f]
print(f"\n══ RACE-EVIDENCE: 硬门 {'PASS' if not core else 'FAIL='+str(core)}·总失败 {len(FAILS)}: {FAILS if FAILS else '无'} ══")
print(f"══ R1 duplication face 取样: {'witnessed(终态12)' if dup_witnessed else 'not-witnessed(终态6·face 可能性=零 UK 在档)'} ══")
sys.exit(1 if FAILS else 0)
