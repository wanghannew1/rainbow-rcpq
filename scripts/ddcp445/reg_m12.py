#!/usr/bin/env python3
"""reg_m12.py — 单445 批1 回归 M12：部分载荷 null 冲列根除（probe_m12.py 适配·断言翻向版）
源件: debug/rainbow-rcpq/work/probe_m12.py (fb 定谳件·8081+rainbow_rcpq_fb·53d2e73)
本件: BASE/PG 环境可切(REG_BASE/REG_SSH)·默认 local 8080+rainbow_rcpq·jar 625df851(批1 修复态)
修法(档 §7.2 五站点):
  saveUpdate(TdbcChangeCases) FILL_FIELDS 循环+历史行腿加 `strProp==null continue` 守卫(179 课"不清列"口径);
  doNew/doRenewAll/doBg(TdbdStateMachineCases) merge 腿改 em.find+applyRow 只动载荷列;
  archiveForTransfer(TdbeTdblCases) 同收敛; TdbfAuditCases doXinqCommit/reCommit tb91 腿横切同修。
单448 M12-A' 档外余留收口: tc92 自身更新腿(TdbcChangeCases saveUpdate)同课 find+applyRow 只动
  载荷列——四文件形制拉齐。
翻向(§7.3):
  R1 面A: tc90.atc908/atc905 **保持原值** X2/33.00(修前 Z9/N/N)·面B: tc90_list 历史行 H2/99.00 保留;
  R3 面2: doNew merge 分支 atc908 **保持 D2**(修前 D9/N);
  R1 面A'(单448 翻向): tc92 自身行未提供列**保持 Y2/66.00**(修前 Z9/N/N 档外余留·单448 find+applyRow
  收口)。
R2 控制组不变。S9: 五 fixture 键域清场全零。"""
import json, os, shlex, subprocess, sys, urllib.request

BASE = os.environ.get("REG_BASE", "http://localhost:8080")
SSH70 = os.environ.get("REG_SSH") == "1"
REQ_SU = "REQ-c00760bbc00541bdac64461b4b833848"   # tdbc_dialog_bg_bsh → saveUpdate
REQ_NEW = "REQ-tdbd_dialog_xinqsh-save"           # tdbd_dialog_xinqsh → doNew
K1, K2, K3, K4, K5, K6 = 21992001, 21992002, 21992003, 21992101, 21992201, 21992202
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
        with urllib.request.urlopen(req, timeout=60) as resp:
            return resp.status, json.loads(resp.read())
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read())
        except Exception:
            return e.code, None


# ── S0 ─────────────────────────────────────────────────────────────────
pre = sql(f"""SELECT (SELECT count(1) FROM tc90 WHERE atc900 IN ({K1},{K4}))
          ||'/'||(SELECT count(1) FROM tc92 WHERE atc920={K2})
          ||'/'||(SELECT count(1) FROM tc90_list WHERE ikey={K3} OR atc900 IN ({K1},{K4}))
          ||'/'||(SELECT count(1) FROM tb91 WHERE atb910={K5})
          ||'/'||(SELECT count(1) FROM tc92_list WHERE atc920={K2})""")
rec("S0 前置: 键域全空", pre == "0/0/0/0/0", f"占用={pre}")

# ── 制数（面1: tc90/tc92/tc90_list 三行齐填充）────────────────────────
sql(f"INSERT INTO tb91 (atb910) VALUES ({K5})")
sql(f"""INSERT INTO tc90 (atc900, atb910, atc909, atc908, atc905)
        VALUES ({K1}, {K6}, 'X1', 'X2', 33.00)""")
sql(f"""INSERT INTO tc92 (atc920, atc900, atb910, atc909_, atc908_, atc905_)
        VALUES ({K2}, {K1}, {K6}, 'Y1', 'Y2', 66.00)""")
sql(f"""INSERT INTO tc90_list (ikey, atc900, atc909, atc908, atc905)
        VALUES ({K3}, {K1}, 'H1', 'H2', 99.00)""")
rec("制数: tb91+tc90(X1/X2/33)+tc92(Y1/Y2/66)+tc90_list(H1/H2/99)",
    sql(f"SELECT count(1) FROM tc90 WHERE atc900={K1}") == "1")

# ── R1: saveUpdate 部分载荷（仅 atc909_ 一项）——翻向: 未提供列保值 ─────
st, resp = post("/interaction/" + REQ_SU,
                {"tc92": {"atc920": K2, "atc900": K1, "atc909_": "Z9"},
                 "tc90": {"atc900": K1}})
print(f"  [R1 saveUpdate 部分载荷] HTTP {st} body={json.dumps(resp, ensure_ascii=False)[:150] if resp else resp}")
rec("R1 路由+保存应答", st == 200 and resp is not None and "changeSaved" in json.dumps(resp),
    f"resp={str(resp)[:100]}")
t90 = sql(f"SELECT COALESCE(atc909,'N')||'/'||COALESCE(atc908,'N')||'/'||COALESCE(atc905::text,'N') "
          f"FROM tc90 WHERE atc900={K1}")
rec("R1 tc90.atc909=Z9 (提供列照常更新)", t90.startswith("Z9/"), f"tc90={t90}")
rec("R1 面A 翻向: tc90.atc908/atc905 **保持原值 X2/33.00** (179 课不清列口径·修前 Z9/N/N)",
    t90 == "Z9/X2/33.00", f"tc90={t90}")
t92 = sql(f"SELECT COALESCE(atc909_,'N')||'/'||COALESCE(atc908_,'N')||'/'||COALESCE(atc905_::text,'N') "
          f"FROM tc92 WHERE atc920={K2}")
rec("R1 面A' 翻向(单448 收口): tc92 自身行未提供列**保持 Y2/66.00** (tc92 更新腿 find+applyRow"
    " 只动载荷列·修前 Z9/N/N=档外余留已收口)", t92 == "Z9/Y2/66.00", f"tc92={t92}")
hist = sql(f"SELECT COALESCE(atc909,'N')||'/'||COALESCE(atc908,'N')||'/'||COALESCE(atc905::text,'N') "
           f"FROM tc90_list WHERE ikey={K3}")
rec("R1 面B 翻向: tc90_list 历史行未提供列**保持 H2/99.00** (历史行腿同守卫·修前 Z9/N/N)",
    hist == "Z9/H2/99.00", f"hist={hist}")
naud = sql(f"SELECT count(1) FROM tc92_list WHERE atc920={K2}")
rec("R1 审计链在跑 (tc92_list 行>0)", int(naud or 0) > 0, f"rows={naud}")

# ── R2: 控制——复原制数后全 18 后缀键载荷 ─────────────────────────────
sql(f"UPDATE tc90 SET atc909='X1', atc908='X2', atc905=33.00 WHERE atc900={K1}")
sql(f"UPDATE tc92 SET atc909_='Y1', atc908_='Y2', atc905_=66.00 WHERE atc920={K2}")
FULL = {"atc909_": "F01", "atc90a_": "F02", "atc90c_": "2026-01-01", "atc90d_": "2027-01-01",
        "atc907_": "F05", "atc908_": "F06", "atc905_": "123.45", "atc90aa_": "F08",
        "atc90ab_": "2026-02-01", "atc90ac_": "2026-08-01", "atc90ad_": "55.00",
        "atc90ae_": "2026-03-01", "atc90ah_": "F13", "atc90aj_": "F14",
        "atc90ak_": "2030-01-01", "atc90al_": "2029-12-01", "atc90am_": "F17", "atc90an_": "77.00"}
st, resp = post("/interaction/" + REQ_SU,
                {"tc92": {"atc920": K2, "atc900": K1, **FULL}, "tc90": {"atc900": K1}})
print(f"  [R2 saveUpdate 全载荷] HTTP {st}")
t90b = sql(f"SELECT COALESCE(atc909,'N')||'/'||COALESCE(atc908,'N')||'/'||COALESCE(atc905::text,'N') "
           f"FROM tc90 WHERE atc900={K1}")
rec("R2 控制: 全 18 键载荷→tc90 focal 列全=载荷值无冲列(整行契约不回归)", t90b == "F01/F06/123.45", f"tc90={t90b}")

# ── R3: doNew toEntity+merge 面（既有行+单列载荷）——翻向 ──────────────
sql(f"INSERT INTO tc90 (atc900, atc909, atc908) VALUES ({K4}, 'D1', 'D2')")
st, resp = post("/interaction/" + REQ_NEW,
                {"tc90": {"atc900": K4, "atc909": "D9"}, "tb91": {"atb910": K5}})
print(f"  [R3 doNew 既有行单列] HTTP {st} body={json.dumps(resp, ensure_ascii=False)[:150] if resp else resp}")
t90c = sql(f"SELECT COALESCE(atc909,'N')||'/'||COALESCE(atc908,'N') FROM tc90 WHERE atc900={K4}")
rec("R3 面2 翻向: doNew merge 分支改 find+applyRow——atc908 **保持 D2** (修前 D9/N)",
    t90c == "D9/D2", f"tc90={t90c}")

# ── 定谳(翻向) ─────────────────────────────────────────────────────────
rec("M12 定谳翻向: 部分载荷→未提供列保值(copyProp 面+toEntity+merge 面+tc92 自身腿·三形状根除·整行契约不变)",
    t90 == "Z9/X2/33.00" and t90c == "D9/D2" and t90b == "F01/F06/123.45" and hist == "Z9/H2/99.00"
    and t92 == "Z9/Y2/66.00",
    f"R1={t90} R2={t90b} R3={t90c} 面B={hist} 面A'={t92}")

# ── S9 清场 ────────────────────────────────────────────────────────────
for q in (f"DELETE FROM tc92_list WHERE atc920={K2}",
          f"DELETE FROM tc92 WHERE atc920={K2}",
          f"DELETE FROM tc90_list WHERE ikey={K3} OR atc900 IN ({K1},{K4})",
          f"DELETE FROM tc90 WHERE atc900 IN ({K1},{K4})",
          f"DELETE FROM tb91 WHERE atb910={K5}"):
    sql(q)
res = sql(f"""SELECT (SELECT count(1) FROM tc90 WHERE atc900 IN ({K1},{K4}))
          ||'/'||(SELECT count(1) FROM tc92 WHERE atc920={K2})
          ||'/'||(SELECT count(1) FROM tc90_list WHERE ikey={K3} OR atc900 IN ({K1},{K4}))
          ||'/'||(SELECT count(1) FROM tb91 WHERE atb910={K5})
          ||'/'||(SELECT count(1) FROM tc92_list WHERE atc920={K2})""")
rec("S9 清场全零", res == "0/0/0/0/0", f"residue={res}")

print(f"== reg_m12 {RUN} @ {BASE}: PASS={len(PASS)} FAIL={len(FAIL)} ==")
sys.exit(1 if FAIL else 0)
