#!/usr/bin/env python3
"""reg_m31.py — 单445 批2 回归 M31：FZ 新结算判零双腿分叉收敛（probe_m31.py 适配·判据翻向版）
源件: debug/rainbow-rcpq/work/probe_m31.py (fb 定谳件·8081+rainbow_rcpq_fb·9455de8)
本件: BASE/PG 环境可切(REG_BASE/REG_SSH)·默认 local 8080+rainbow_rcpq·jar 0cf17787(批2 修复态)
修法(TdFzJsCases :329-333): atb90aNew 判零 equals 族 → compareTo 数值判
  (`n(rec["atc937"]).compareTo(ONE) != 0 && n(t93["atc93aa"]).compareTo(ZERO) == 0` 等·
  与 SQL 腿 `?::numeric=0` 双腿一致——修前 BigDecimal.equals 含 scale·0.00≠0 恒 false·
  应用腿恒走 mfee=88 分支=与 SQL 腿分叉)。
判据翻向(序列分腿术·唯 seq_tc91_log_id 非事务性回滚后仍耗): M31 修复=Δ1
  （atb90aNew=0 → nMoney=0.00 → 折1 写零额流水即 break → tc91_log 一条/修前 Δ2=88 跨两折）。
怪癖面在役不变: appCode=-1 + 'ORA-0000: normal, successful completion'（PRC_SALARYCOMPUTE
  唯一入口 getPara 恒 -1→fail(-1) setRollbackOnly 整批回滚——批2 修 M31+M49 码面·怪癖保留
  =恒回滚净效不变·候用户裁·桥单 060 互引·随批2 回执申报）。
掩蔽面不变: 回滚后 tc93/tc91/tc91_log 全部原态。
MODE 双跑: 'set'=aae013='初始'（M31 纯面）; 'null'=aae013=NULL（兼作 M49 站点1 TdFzJsCases:345/:352
  修复面——修前 NULL 绑定 Parse 死 $25 过程死首行·修后应用侧并值 '正常核算' 走通全程同 Δ1）。
制数: tb93(88.00)+tc90+tc93 零合计行(atc93x=100·atc934=100→aa=0·atc90g 空→else 支
  atb90aSum=mfee)+tc91 双折子(seq1 余额 10·seq2 余额 100)。键域 20991403 族·S0 前置门+
S9 显式清场。"""
import json, os, shlex, subprocess, sys, urllib.parse, urllib.request

BASE = os.environ.get("REG_BASE", "http://localhost:8080")
SSH70 = os.environ.get("REG_SSH") == "1"
RUN = sys.argv[1] if len(sys.argv) > 1 else "ddcp445-r1"
PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(("✅ " if ok else "❌ ") + name + (" — " + detail if detail else ""))


def sql(q):
    if SSH70:
        argv = ["ssh", "-o", "BatchMode=yes", "vodserver@172.16.0.70",
                "PGPASSWORD=rcpq_dev psql -h 127.0.0.1 -U rcpq -d rainbow_rcpq -tAc " + shlex.quote(q)]
    else:
        argv = ["psql", "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq", "-tAc", q]
    r = subprocess.run(argv, capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        print("SQL-ERR:", q[:80], (r.stderr or "").splitlines()[:1])
    return (r.stdout or "").strip()


def post(path, body):
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            return resp.status, json.loads(resp.read())
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read())
        except Exception:
            return e.code, None


# ── S0 前置门（FIX-ABORT 形制）──────────────────────────────────────────
pre = sql("""SELECT (SELECT count(1) FROM tb93 WHERE atb930=20991403 OR atb900=20991403)
          ||'/'||(SELECT count(1) FROM tc90 WHERE atc900=20991431)
          ||'/'||(SELECT count(1) FROM tc93 WHERE atc930=20991441)
          ||'/'||(SELECT count(1) FROM tc91 WHERE atc900=20991431)""")
rec("S0 前置: 键域全空", pre == "0/0/0/0", f"占用={pre}")

seq0 = sql("SELECT last_value FROM seq_tc91_log_id")

# ── 制数 ───────────────────────────────────────────────────────────────
# MODE: 'set'=aae013'初始'（M31 纯面）; 'null'=aae013 NULL（兼 M49 站点1 修复面·修后走通）
MODE = sys.argv[2] if len(sys.argv) > 2 else "set"
AAE013 = "NULL" if MODE == "null" else "'初始'"
print(f"  MODE={MODE} (tc93.aae013={AAE013})")
sql("""INSERT INTO tb93 (atb930, atb900, aab001, atb931, atb90b)
        VALUES (20991403, 20991403, 20991403, 'FZ探针结算单元', '88.00')""")
sql("""INSERT INTO tc90 (atc900, atb930, aab001, aab004, aac001, aac003)
        VALUES (20991431, 20991403, 20991403, 'FZ探针单位', '20991431', 'FZ探针甲')""")
# 零合计行: atc93x=100.00 - atc934=100.00 → aa=0.00(scale2); atc90g 空 → else 支 atb90aSum=mfee
sql(f"""INSERT INTO tc93 (atc930, atb900, atc900, aac001, aac003, atc931, atc937, atb930,
        atc93g, atc93x, atc934, aae013)
        VALUES (20991441, 20991403, 20991431, '20991431', 'FZ探针甲', 209901, '0',
        20991403, '0', '100.00', '100.00', {AAE013})""")
sql("INSERT INTO tc91 (atc910, atc900, atc913, atc916, seq) VALUES (20991451, 20991431, '10.00', '0.00', 1)")
sql("INSERT INTO tc91 (atc910, atc900, atc913, atc916, seq) VALUES (20991452, 20991431, '100.00', '0.00', 2)")
n = sql("SELECT count(1) FROM tc93 WHERE atc930=20991441")
rec("制数: tb93+tc90+tc93+tc91 双折子", n == "1", f"tc93 rows={n}")

# ── 实弹：FZ 新结算 ────────────────────────────────────────────────────
st, resp = post("/proc/" + urllib.parse.quote("PKG_RCPQ_FZ_新结算.PRC_SALARYCOMPUTE"),
                {"atb900": "20991403", "atb930": "20991403", "atc931": "209901",
                 "atc937": "0", "atc932": "2099", "aae011": "jiaq"})
print(f"  结算响应: HTTP {st} body={json.dumps(resp, ensure_ascii=False)[:200] if resp else resp}")
rec("怪癖面在役: appCode=-1 + ORA-0000（getPara 恒 -1 恒回滚·批2 保留候用户裁·桥单 060）",
    st == 200 and resp and resp.get("appCode") == -1
    and "ORA-0000: normal, successful completion" in (resp.get("errMsg") or ""),
    f"appCode={resp.get('appCode') if resp else None} errMsg={str(resp.get('errMsg'))[:80] if resp else None}")

# ── 掩蔽面：回滚原态 ───────────────────────────────────────────────────
r93 = sql("SELECT atc93g||'/'||COALESCE(atb90a::text,'NULL')||'/'||COALESCE(atc93aa::text,'NULL') FROM tc93 WHERE atc930=20991441")
rec("掩蔽: tc93 行原态(atc93g='0'·atb90a/aa 未落)", r93 == "0/NULL/NULL", f"实值={r93}")
bal = sql("SELECT string_agg(atc913::text, ',' ORDER BY seq) FROM tc91 WHERE atc900=20991431")
rec("掩蔽: tc91 双折子余额原态 10/100", bal == "10.00,100.00", f"实值={bal}")
nlog = sql("SELECT count(1) FROM tc91_log WHERE atc930=20991441")
rec("掩蔽: tc91_log 零流水", nlog == "0", f"rows={nlog}")

# ── 判据：序列推进数 = 贪心扣款折子数 ──────────────────────────────────
seq1 = sql("SELECT last_value FROM seq_tc91_log_id")
delta = int(seq1) - int(seq0)
print(f"  序列分腿: seq_tc91_log_id {seq0}→{seq1} (Δ{delta}; 修前 Δ2=atb90aNew=mfee 88 跨两折=双腿"
      f"分叉在役; 修复 Δ1=nMoney=0 折1 写零额即 break)")
rec("M31 判据: Δ1 (compareTo 数值判·atb90aNew=0·双腿一致)", delta == 1, f"Δ={delta}")

# ── S9 清场 ────────────────────────────────────────────────────────────
for q in ("DELETE FROM tc91 WHERE atc900=20991431",
          "DELETE FROM tc93 WHERE atc930=20991441",
          "DELETE FROM tc90 WHERE atc900=20991431",
          "DELETE FROM tb93 WHERE atb930=20991403"):
    sql(q)
res = sql("""SELECT (SELECT count(1) FROM tb93 WHERE atb930=20991403)
          ||'/'||(SELECT count(1) FROM tc90 WHERE atc900=20991431)
          ||'/'||(SELECT count(1) FROM tc93 WHERE atc930=20991441)
          ||'/'||(SELECT count(1) FROM tc91 WHERE atc900=20991431)""")
rec("S9 清场全零", res == "0/0/0/0", f"residue={res}")

print(f"== reg_m31 {RUN} MODE={MODE}: PASS={len(PASS)} FAIL={len(FAIL)} ==")
sys.exit(1 if FAIL else 0)
