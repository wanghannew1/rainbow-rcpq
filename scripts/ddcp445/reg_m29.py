#!/usr/bin/env python3
"""reg_m29.py — 单445 批1 回归 M29：mgCommit 半程提交→整批回滚（probe_m29.py 适配·断言翻向版）
源件: debug/rainbow-rcpq/work/probe_m29.py (fb 定谳件·8081+rainbow_rcpq_fb·53d2e73)
本件: BASE/PG 环境可切(REG_BASE/REG_SSH)·默认 local 8080+rainbow_rcpq·jar 625df851(批1 修复态)
修法: TdcbpCases.err() 表达式体→块体+`if (err<1) setRollbackOnly()`(三 fail 样板 TdWage/TdSettleMisc/
  TdFinance 同款·11113 实锚); TdSettleCalc.feeSettle 两 catch 同补(catch 型·同批)。
翻向(§7.3): R1 响应失败面不变(-1 新参保更新出错)但 **tc90 五行全保持原值**+bp ace10a 串
  **33333(整批回滚·修前 11113 半程指纹)**; R2 对照面不变(11111)。
新增: 幂等面(§7.3)——失败后原样重跑断点不变(整批回滚后重跑=同一失败点·无二次落库指纹)。
fix(r2): t90_state 第四段读 aaa009 而 fixture 设 aac008——期望串改 "N/2/N/N"(行保值本身=修法
  生效面; fb 原件也只断言前两段 startswith)。
S0 增设护栏: 同 (aae002,aaa030) 域内 marker 外 ace10a='3' 行数=0(防真实回盘数据被 proc 波及)。
S9: tc9w_bp10/tc90 键域清场全零。
feeSettle 腿(§7.3-②)未单独实弹——AA93 30 行税档夹具重, 码面同修(catch 型同款), 如实申报候补。"""
import json, os, shlex, subprocess, sys, urllib.parse, urllib.request

BASE = os.environ.get("REG_BASE", "http://localhost:8080")
SSH70 = os.environ.get("REG_SSH") == "1"
PROC = "/proc/PKG_保险人员增减.PRC_市工伤异动回盘提交"
MONTH, U30, U20 = 202612, 1, "M29探针"
C90 = [21995101, 21995102, 21995103, 21995104, 21995105]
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
        print("SQL-ERR:", q[:120], (r.stderr or "").splitlines()[:1])
    return (r.stdout or "").strip()


def proc(body):
    path = urllib.parse.quote(PROC)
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


def t90_state(atc900):
    return sql(f"SELECT COALESCE(aaa903::text,'N')||'/'||COALESCE(atc90pb,'N')||'/'||"
               f"COALESCE(aaa908::text,'N')||'/'||COALESCE(aaa009,'N') FROM tc90 WHERE atc900={atc900}")


def cleanup():
    sql(f"DELETE FROM tc9w_bp10 WHERE aae002={MONTH} AND aaa020='{U20}'")
    sql(f"DELETE FROM tc90 WHERE atc900 IN ({','.join(map(str, C90))})")


def fixture(last_null=True):
    for k in C90:
        sql(f"INSERT INTO tc90 (atc900, atc90pb, aac008) VALUES ({k}, '2', '51')")
    for i, k in enumerate(C90, 1):
        atc = "NULL" if (i == 5 and last_null) else str(k)
        sql(f"""INSERT INTO tc9w_bp10 (id, aae002, aaa030, aaa020, aac000, aac003, atc900, ace10a)
                VALUES ({i}, {MONTH}, {U30}, '{U20}', '220190{i:02d}', 'M29员{i}', {atc}, '3')""")


# ── S0 ─────────────────────────────────────────────────────────────────
cleanup()
pre = sql(f"SELECT (SELECT count(1) FROM tc9w_bp10 WHERE aae002={MONTH} AND aaa020='{U20}')"
          f"||'/'||(SELECT count(1) FROM tc90 WHERE atc900 BETWEEN {C90[0]} AND {C90[-1]})")
rec("S0 前置: 键域全空", pre == "0/0", f"占用={pre}")
others = sql(f"SELECT count(1) FROM tc9w_bp10 WHERE aae002={MONTH} AND aaa030={U30} "
             f"AND aaa020 <> '{U20}' AND ace10a='3'")
rec("S0 护栏: 同域 marker 外待提交行=0(proc 批读不波及真实回盘数据)", others == "0", f"外域行={others}")

# ── R1: 整批回滚面（第 5 行 atc900=NULL → 循环中途 return err）─────────
fixture(last_null=True)
n_bp = sql(f"SELECT count(1) FROM tc9w_bp10 WHERE aae002={MONTH} AND aaa020='{U20}' AND ace10a='3'")
rec("制数: 批次 5 行(ace10a='3')+tc90 前四行(atc90pb='2')", n_bp == "5", f"bp 行={n_bp}")
st, resp = proc({"aae002": str(MONTH), "aaa030": str(U30), "aaa020": U20, "aae011": "001"})
print(f"  [R1 提交] HTTP {st} resp={json.dumps(resp, ensure_ascii=False)[:160] if resp else resp}")
rec("R1 响应为失败面(code=-1, 新参保更新出错)——修后不变", st == 200 and resp is not None
    and str(resp.get("appCode") or resp.get("code")) == "-1"
    and "新参保更新出错" in json.dumps(resp, ensure_ascii=False),
    f"resp={json.dumps(resp, ensure_ascii=False)[:120] if resp else resp}")
s1 = t90_state(C90[0])
rec("R1 翻向主判: tc90 第 1 行**保持原值** N/2/N/N(setRollbackOnly 生效·修前 202612/0 半程落库)",
    s1 == "N/2/N/N", f"tc90={s1}")
rec("R1 前 4 行全部保持原值(整批回滚)", all(t90_state(k) == "N/2/N/N" for k in C90[:4]),
    f"row4={t90_state(C90[3])}")
bp = sql(f"SELECT string_agg(ace10a, '' ORDER BY id) FROM tc9w_bp10 WHERE aae002={MONTH} AND aaa020='{U20}'")
rec("R1 bp 批次行翻向: 全 5 行留 '3'(**33333 整批回滚指纹**·修前 11113 半程)", bp == "33333", f"ace10a 串={bp}")

# ── R1b: 幂等面（§7.3——失败后原样重跑断点不变）────────────────────────
st, resp = proc({"aae002": str(MONTH), "aaa030": str(U30), "aaa020": U20, "aae011": "001"})
bp_re = sql(f"SELECT string_agg(ace10a, '' ORDER BY id) FROM tc9w_bp10 WHERE aae002={MONTH} AND aaa020='{U20}'")
rec("R1b 幂等面: 原样重跑仍 -1+全行原值+串 33333(无二次落库指纹)",
    st == 200 and str((resp or {}).get("appCode") or (resp or {}).get("code")) == "-1"
    and bp_re == "33333" and t90_state(C90[0]) == "N/2/N/N",
    f"重跑串={bp_re} tc90={t90_state(C90[0])}")

# ── R2: 对照面（第 5 行补 atc900 → 整批完成，排除反解释）───────────────
cleanup()
fixture(last_null=False)
st, resp = proc({"aae002": str(MONTH), "aaa030": str(U30), "aaa020": U20, "aae011": "001"})
print(f"  [R2 补齐重跑] HTTP {st} resp={json.dumps(resp, ensure_ascii=False)[:160] if resp else resp}")
rec("R2 对照: 全 5 行有 atc900 → 响应成功(正常路径不回归)", st == 200 and resp is not None
    and str(resp.get("appCode") or resp.get("code")) == "1",
    f"resp={json.dumps(resp, ensure_ascii=False)[:120] if resp else resp}")
bp2 = sql(f"SELECT string_agg(ace10a, '' ORDER BY id) FROM tc9w_bp10 WHERE aae002={MONTH} AND aaa020='{U20}'")
rec("R2 对照: 全 5 行 bp 标 '1'(11111 整批完成指纹)", bp2 == "11111", f"ace10a 串={bp2}")
rec("R2 对照: 第 5 行 tc90 亦被更新(整批=全行落库)",
    t90_state(C90[4]).startswith("202612/0/"), f"row5={t90_state(C90[4])}")

# ── S9 清场 ────────────────────────────────────────────────────────────
cleanup()
res = sql(f"SELECT (SELECT count(1) FROM tc9w_bp10 WHERE aae002={MONTH} AND aaa020='{U20}')"
          f"||'/'||(SELECT count(1) FROM tc90 WHERE atc900 BETWEEN {C90[0]} AND {C90[-1]})")
rec("S9 清场全零", res == "0/0", f"residue={res}")

print(f"== reg_m29 {RUN} @ {BASE}: PASS={len(PASS)} FAIL={len(FAIL)} ==")
sys.exit(1 if FAIL else 0)
