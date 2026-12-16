#!/usr/bin/env python3
"""reg_m43.py — 单445 批1 回归 M43+M51+M52 三件一体（probe_m43.py 适配·断言翻向版）
源件: debug/rainbow-rcpq/work/probe_m43.py (fb 定谳件·8081+rainbow_rcpq_fb·53d2e73)
本件: BASE/PG 环境可切(REG_BASE/REG_SSH)·默认 local 8080+rainbow_rcpq·jar 625df851(批1 修复态)
修法(TdcImpHzCases.checkHzSuccess):
  M51 imp2 通过路径 UPDATE 分形态(imp2 版 2 占位符 2 实参 aac001/V1 版 3 占位符 3 实参+atc900,
  忠实旧端 IMP_FZ :1942-1944/:1753-1756 两版赋值差)——修前共用三实参绑 2 占位符必崩;
  M52 一致性五判逐判补 valid=false(修前只置 nOk/msg 零拒绝力);
  M43 基数 numEq(compareTo 消 scale 铁律3)/参保时间 ymEq(toLongOrNull) 归一——修前 ::text 形态比较
  "5000"≠"5000.00" 误拒; 解析失败按不等=对齐旧端 ORA-01722 失败归宿。
翻向(§7.3): R1 IMP2 一致数据('5000')→**pass** ace10a='3'+aac001 回填(imp2 形态不回填 atc900);
  R2 真不一致('8888')→**reject '2'+缴费基数不一致**(修前同崩零标记);
  R3 V1 对照不变(pass=1+双回填); R4 非法证件拒径不变。
新增: R5 格式对照组 '5000.00'→pass(M43 归一生效)·R6 脏串组 '5O00'→拒(解析失败按不等·文案同
  基数不一致=对齐旧端 ORA-01722 归宿·文案差异=有意归一如实申报)·R7 失效组 atb90r='4'→拒
  当前员工当前已失效(M52 拒绝力)·R8 参保时间组→拒 参保时间不一致。
fix(r2): R6/R7/R8 证号原造证未过 GB11643 校验和(parseAac002 code=-4→身份证不合法拒)——
  按 TdcImpHzCases.kt:31 checks="10X98765432" 实文重造 220199199001060021/070027/080022。
S9: tc9w_hz/tc90 键域清场全零。"""
import json, os, shlex, subprocess, sys, urllib.parse, urllib.request

BASE = os.environ.get("REG_BASE", "http://localhost:8080")
SSH70 = os.environ.get("REG_SSH") == "1"
PROC2 = "/proc/PKG_IMP_FZ.PRC_CHECK_TC9W_HZ_SUCCESS_IMP2"
PROC1 = "/proc/PKG_IMP_FZ.PRC_CHECK_TC9W_HZ_SUCCESS_IMP"
ACES = [4301, 4302, 4303, 4304, 4305, 4306, 4307, 4308]
C90 = [21996001, 21996002, 21996003, 21996004, 21996005, 21996006, 21996007, 21996008]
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


def post(path, body):
    url = BASE + urllib.parse.quote(path)
    req = urllib.request.Request(url, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return resp.status, json.loads(resp.read())
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read())
        except Exception:
            return e.code, None


def hz_state(ace):
    return sql(f"SELECT COALESCE(ace10a,'N')||'/'||COALESCE(ace10b,'空') FROM tc9w_hz WHERE ace100={ace}")


def fixture(ace, hzid, c90, aac001, idcard, name, w2, with_c90=True, w1="202501",
            atb90r="3", atc90p="0", c904="202501"):
    if with_c90:
        sql(f"""INSERT INTO tc90 (atc900, aac001, aac002, aac003, atb90r, atc90p, aaa301, atc904, aac009)
                VALUES ({c90}, {aac001}, '{idcard}', '{name}', '{atb90r}', '{atc90p}', 5000, {c904}, '11')""")
    sql(f"""INSERT INTO tc9w_hz (id, ace100, aac002, aac003, atc9w2, atc9w1, aac009, ace10a)
            VALUES ({hzid}, {ace}, '{idcard}', '{name}', '{w2}', '{w1}', '本市城镇户口', '0')""")


def cleanup():
    sql(f"DELETE FROM tc9w_hz WHERE ace100 IN ({','.join(map(str, ACES))})")
    sql(f"DELETE FROM tc90 WHERE atc900 IN ({','.join(map(str, C90))})")


# ── S0 ─────────────────────────────────────────────────────────────────
cleanup()
pre = sql(f"SELECT (SELECT count(1) FROM tc9w_hz WHERE ace100 IN ({','.join(map(str, ACES))}))"
          f"||'/'||(SELECT count(1) FROM tc90 WHERE atc900 IN ({','.join(map(str, C90))}))")
rec("S0 前置: 键域全空", pre == "0/0", f"占用={pre}")
aa10 = sql("SELECT count(1) FROM aa10 WHERE aaa100='AAC009' AND aaa103='本市城镇户口'")
rec("S0 种子: 户口字典 AAC009'本市城镇户口'在册(R1/R5 五判⑤依赖)", aa10 == "1", f"aa10={aa10}")

# ── F0: ::text 渲染形态 ────────────────────────────────────────────────
fixture(4301, 9001, C90[0], 21996011, "220199199001010024", "M43探针员一", "5000")
t = sql(f"SELECT aaa301::text FROM tc90 WHERE atc900={C90[0]}")
rec("F0 DB 形态: numeric ::text 恒渲染 '5000.00'（vs 回盘串 '5000'——M43 归一标的）", t == "5000.00", f"::text={t}")

# ── R1: IMP2 + 一致数据 → 翻向: pass+回填 ──────────────────────────────
st, resp = post(PROC2, {"ace100": "4301", "flag": "bz"})
print(f"  [R1 IMP2 一致数据] HTTP {st} resp={json.dumps(resp, ensure_ascii=False)[:160] if resp else resp}")
rec("R1 翻向主判: IMP2 通过路径 200+pass=1(实参分形态根除·修前绑定期崩 500)",
    st == 200 and resp is not None and resp.get("appCode") == 1 and resp.get("pass") == 1,
    f"resp={json.dumps(resp, ensure_ascii=False)[:120] if resp else resp}")
r1 = hz_state(4301)
r1back = sql("SELECT COALESCE(aac001,0)||'/'||COALESCE(atc900,0) FROM tc9w_hz WHERE ace100=4301")
rec("R1 ace10a='3' + aac001 回填·atc900 **不回填**(imp2 形态 2 占位符=忠实旧端 :1942-1944 只赋 aac001)",
    r1.startswith("3/") and r1back == "21996011/0", f"行态={r1} 回填={r1back}")

# ── R2: IMP2 + 真不一致基数 → 翻向: reject(不崩) ───────────────────────
fixture(4302, 9002, C90[1], 21996012, "22019919900102002X", "M43探针员二", "8888")
st, resp = post(PROC2, {"ace100": "4302", "flag": "bz"})
print(f"  [R2 IMP2 真不一致] HTTP {st} resp={json.dumps(resp, ensure_ascii=False)[:160] if resp else resp}")
rec("R2 翻向: 200+reject=1(M52 拒绝力生效·修前同崩零标记)", st == 200 and resp is not None
    and resp.get("reject") == 1, f"resp={json.dumps(resp, ensure_ascii=False)[:120] if resp else resp}")
rec("R2 ace10a='2'+缴费基数不一致文案", hz_state(4302).startswith("2/当前员工缴费基数不一致"),
    f"行态={hz_state(4302)}")

# ── R3: V1 对照 → 不变 ─────────────────────────────────────────────────
fixture(4303, 9003, C90[2], 21996013, "220199199001030025", "M43探针员三", "5000")
st, resp = post(PROC1, {"ace100": "4303", "flag": "bz"})
print(f"  [R3 V1 对照] HTTP {st} resp={json.dumps(resp, ensure_ascii=False)[:160] if resp else resp}")
rec("R3 V1 对照: 200 + pass=1(不回归)", st == 200 and resp is not None and resp.get("pass") == 1,
    f"resp={json.dumps(resp, ensure_ascii=False)[:120] if resp else resp}")
r3 = hz_state(4303)
r3back = sql("SELECT COALESCE(aac001,0)||'/'||COALESCE(atc900,0) FROM tc9w_hz WHERE ace100=4303")
rec("R3 V1 对照: ace10a='3' + aac001/atc900 双回填(V1 形态 3 占位符=忠实旧端 :1753-1756)",
    r3.startswith("3/") and r3back == "21996013/21996003", f"行态={r3} 回填={r3back}")

# ── R4: IMP2 + 非法证件 → 拒径不变 ─────────────────────────────────────
fixture(4304, 9004, None, None, "22019919900101002", "M43探针员四", "5000", with_c90=False)
st, resp = post(PROC2, {"ace100": "4304", "flag": "bz"})
print(f"  [R4 IMP2 非法证件] HTTP {st} resp={json.dumps(resp, ensure_ascii=False)[:160] if resp else resp}")
rec("R4 拒径对照: 200 + reject=1", st == 200 and resp is not None and resp.get("reject") == 1,
    f"resp={json.dumps(resp, ensure_ascii=False)[:120] if resp else resp}")
rec("R4 ace10a='2' + 身份证不合法文案", hz_state(4304).startswith("2/公民身份证号码不合法"),
    f"行态={hz_state(4304)}")

# ── R5: 格式对照组（新增·M43 归一生效）────────────────────────────────
fixture(4305, 9005, C90[4], 21996015, "220199199001050026", "M43探针员五", "5000.00")
st, resp = post(PROC2, {"ace100": "4305", "flag": "bz"})
rec("R5 格式对照: 回盘 '5000.00' vs 库 5000 → pass(numEq compareTo 消 scale·修前 ::text 恒等本就该过——"
    "双形态归一互证)", st == 200 and (resp or {}).get("pass") == 1 and hz_state(4305).startswith("3/"),
    f"行态={hz_state(4305)}")

# ── R6: 脏串组（新增·解析失败按不等）──────────────────────────────────
# fix(r2): 证号须过 GB11643 校验和(checks="10X98765432" 实文复核)——尾位改 '1'(rem=0)
fixture(4306, 9006, C90[5], 21996016, "220199199001060021", "M43探针员六", "5O00")
st, resp = post(PROC2, {"ace100": "4306", "flag": "bz"})
rec("R6 脏串组: '5O00'(字母 O)→ reject+基数不一致(解析失败按不等=旧端 ORA-01722 失败归宿·文案归一如实申报)",
    st == 200 and (resp or {}).get("reject") == 1
    and hz_state(4306).startswith("2/当前员工缴费基数不一致"), f"行态={hz_state(4306)}")

# ── R7: 失效组（新增·M52 五判①拒绝力）────────────────────────────────
# fix(r2): 尾位改 '7'(rem=5→checks[5]='7')
fixture(4307, 9007, C90[6], 21996017, "220199199001070027", "M43探针员七", "5000", atb90r="4")
st, resp = post(PROC2, {"ace100": "4307", "flag": "bz"})
rec("R7 失效组: atb90r='4' → reject+当前员工当前已失效(M52 修前零拒绝力放行)",
    st == 200 and (resp or {}).get("reject") == 1
    and hz_state(4307).startswith("2/当前员工当前已失效"), f"行态={hz_state(4307)}")

# ── R8: 参保时间组（新增·M52 五判④+ymEq）─────────────────────────────
# fix(r2): 尾位改 '2'(rem=10→checks[10]='2')
fixture(4308, 9008, C90[7], 21996018, "220199199001080022", "M43探针员八", "5000", w1="202502", c904="202501")
st, resp = post(PROC2, {"ace100": "4308", "flag": "bz"})
rec("R8 参保时间组: 回盘 202502 vs 库 202501 → reject+参保时间不一致",
    st == 200 and (resp or {}).get("reject") == 1
    and hz_state(4308).startswith("2/当前员工参保时间不一致"), f"行态={hz_state(4308)}")

# ── 定谳 ───────────────────────────────────────────────────────────────
rec("M43+M51+M52 定谳翻向: IMP2 pass-path 通(R1/R5)+拒绝力五判贯通(R2/R6/R7/R8)+V1 对照不回归(R3)+拒径在(R4)",
    hz_state(4301).startswith("3/") and hz_state(4302).startswith("2/")
    and hz_state(4303).startswith("3/") and hz_state(4304).startswith("2/")
    and hz_state(4305).startswith("3/") and hz_state(4306).startswith("2/")
    and hz_state(4307).startswith("2/") and hz_state(4308).startswith("2/"),
    "R1=3 R2=2 R3=3 R4=2 R5=3 R6=2 R7=2 R8=2 全串=" +
    "".join(hz_state(a)[0] for a in ACES))

# ── S9 清场 ────────────────────────────────────────────────────────────
cleanup()
res = sql(f"SELECT (SELECT count(1) FROM tc9w_hz WHERE ace100 IN ({','.join(map(str, ACES))}))"
          f"||'/'||(SELECT count(1) FROM tc90 WHERE atc900 IN ({','.join(map(str, C90))}))")
rec("S9 清场全零", res == "0/0", f"residue={res}")

print(f"== reg_m43 {RUN} @ {BASE}: PASS={len(PASS)} FAIL={len(FAIL)} ==")
sys.exit(1 if FAIL else 0)
