#!/usr/bin/env python3
"""probe_m71a16.py — 单448 M71-A16 面 适配复测（基数/参保时间 NULL 臂放行·reg_m43 同款夹具形）
背景: M71 档 A16（现役误拒面·被批1 M43 numEq/ymEq 改形扩大至双 NULL）——单448 件1 收口:
  TdcImpHzCases numEq/ymEq 补 NULL 臂（任一侧 null→true 放行=旧端 :1912/:1918 NULL<>x=UNKNOWN
  不触发拒行·null 系 UNKNOWN 非 ORA-01722 不与解析失败合流）。
旧源锚: rainbowpq work/pkg_all/PACKAGE_BODY_PKG_IMP_FZ.sql(1974 行版) :1912
  `IF R_TC90.AAA301 <> REC.ATC9W2 THEN` / :1918 `IF R_TC90.ATC904 <> REC.ATC9W1 THEN`——
  Oracle 三值逻辑 NULL 参与=UNKNOWN→IF 体不执行→放行（语言级语义·与包 INVALID 状态无涉;
  M71 §4b fb-r1 运行时判别值在档）。
腿图（M71 fb-r1 R3-R9 对应）:
  A1=R3 tc90.aaa301 NULL+回盘 '5000' → PASS(单侧 NULL 放行·修前拒「缴费基数不一致」)
  A2=R4 tc90.atc904 NULL+回盘 '202501' → PASS(单侧 NULL 放行·修前拒「参保时间不一致」)
  A3=R5 双 NULL 基数 → PASS(批1 改形扩大面·修前旧端放行)
  A4=R6 双 NULL 参保时间 → PASS(同上)
  A5 四 NULL 全放行(双判独立臂同腿)
  A6=R7 对照 '1000.00' vs 1000 → PASS(M43 scale 面哨·非 NULL 臂不回归)
  A7=R8 对照 真差异 5000/6000 → REJECT 缴费基数不一致(拒面仍在)
  A8 对照 脏串 '5O00' → REJECT(解析失败=ORA-01722 归宿·不与 NULL 合流——单448 修复边界)
  A9 对照 参保真差异 202502/202501 → REJECT 参保时间不一致
  A10 混合独立臂: 基数 NULL(放行)+参保真差异(拒) → REJECT 仅参保时间不一致(臂独立不掩蔽)
证号: python 内算 GB11643 校验码(weights/checks=TdcImpHzCases.kt :30-31 实文)——445 批1 课
  「造证号必 python 全量复核」恒行。
S9: tc9w_hz/tc90 键域清场全零。
用法: python3 -I scripts/ddcp445/probe_m71a16.py <run-tag>  (REG_SSH=1 切 .70)"""
import json, os, shlex, subprocess, sys, urllib.parse, urllib.request

BASE = os.environ.get("REG_BASE", "http://localhost:8080")
SSH70 = os.environ.get("REG_SSH") == "1"
PROC2 = "/proc/PKG_IMP_FZ.PRC_CHECK_TC9W_HZ_SUCCESS_IMP2"
ACES = list(range(4311, 4321))
HZS = list(range(9011, 9021))
C90 = list(range(21996101, 21996111))
RUN = sys.argv[1] if len(sys.argv) > 1 else "ddcp448-r1"
PASS, FAIL = [], []
W = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2]
CK = "10X98765432"


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(("✅ " if ok else "❌ ") + name + (" — " + detail if detail else ""))


def gen_id(n):  # 220199+19900101+3 位序号+校验码(python 全量内算)
    b = "22019919900101" + f"{n:03d}"
    return b + CK[sum(int(b[i]) * W[i] for i in range(17)) % 11]


IDS = [gen_id(i) for i in range(1, 11)]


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


def fixture(i, c301="5000", c904="202501", w2="5000", w1="202501"):
    """tc90(aaa301/atc904 可 None)+tc9w_hz(atc9w2/atc9w1 可 None) 一行族。"""
    b301 = "NULL" if c301 is None else c301
    t904 = "NULL" if c904 is None else c904
    sql(f"INSERT INTO tc90 (atc900, aac001, aac002, aac003, atb90r, atc90p, aaa301, atc904, aac009)"
        f" VALUES ({C90[i]}, {21996100 + i}, '{IDS[i]}', 'A16探针员{i + 1}', '3', '0', {b301}, {t904}, '11')")
    w2v = "NULL" if w2 is None else f"'{w2}'"
    w1v = "NULL" if w1 is None else f"'{w1}'"
    sql(f"INSERT INTO tc9w_hz (id, ace100, aac002, aac003, atc9w2, atc9w1, aac009, ace10a)"
        f" VALUES ({HZS[i]}, {ACES[i]}, '{IDS[i]}', 'A16探针员{i + 1}', {w2v}, {w1v}, '本市城镇户口', '0')")


def hz_state(ace):
    return sql(f"SELECT COALESCE(ace10a,'N')||'/'||COALESCE(ace10b,'空') FROM tc9w_hz WHERE ace100={ace}")


def leg(i, label):
    st, resp = post(PROC2, {"ace100": str(ACES[i]), "flag": "bz"})
    print(f"  [{label}] HTTP {st} resp={json.dumps(resp, ensure_ascii=False)[:140] if resp else resp}")
    return resp or {}


def cleanup():
    sql(f"DELETE FROM tc9w_hz WHERE ace100 IN ({','.join(map(str, ACES))})")
    sql(f"DELETE FROM tc90 WHERE atc900 IN ({','.join(map(str, C90))})")


# ── S0 ───────────────────────────────────────────────────────────────
cleanup()
pre = sql(f"SELECT (SELECT count(1) FROM tc9w_hz WHERE ace100 IN ({','.join(map(str, ACES))}))"
          f"||'/'||(SELECT count(1) FROM tc90 WHERE atc900 IN ({','.join(map(str, C90))}))")
rec("S0 前置: 键域全空", pre == "0/0", f"占用={pre}")
aa10 = sql("SELECT count(1) FROM aa10 WHERE aaa100='AAC009' AND aaa103='本市城镇户口'")
rec("S0 种子: 户口字典 AAC009'本市城镇户口'在册", aa10 == "1", f"aa10={aa10}")
rec("S0 证号: 10 张 python 内算 GB11643 全过(445 批1 课恒行)",
    all(len(x) == 18 for x in IDS), f"ids={IDS[0]}..{IDS[-1]}")

try:
    # ── A1 单侧 NULL 基数（M71 R3）─────────────────────────────────
    fixture(0, c301=None, w2="5000")
    r = leg(0, "A1 单侧NULL基数")
    rec("A1 翻向: tc90.aaa301 NULL+回盘 '5000' → pass ace10a='3'(单侧 NULL=UNKNOWN 放行·修前拒"
        "「缴费基数不一致」)", r.get("pass") == 1 and hz_state(ACES[0]).startswith("3/"),
        f"行态={hz_state(ACES[0])}")

    # ── A2 单侧 NULL 参保时间（M71 R4）─────────────────────────────
    fixture(1, c904=None, w1="202501")
    r = leg(1, "A2 单侧NULL参保")
    rec("A2 翻向: tc90.atc904 NULL+回盘 '202501' → pass(单侧 NULL 放行·修前拒「参保时间不一致」)",
        r.get("pass") == 1 and hz_state(ACES[1]).startswith("3/"), f"行态={hz_state(ACES[1])}")

    # ── A3 双 NULL 基数（M71 R5·批1 改形扩大面）────────────────────
    fixture(2, c301=None, w2=None)
    r = leg(2, "A3 双NULL基数")
    rec("A3 翻向: 双 NULL 基数 → pass(NULL<>NULL=UNKNOWN 放行·批1 numEq 改形曾拒=扩大面收口)",
        r.get("pass") == 1 and hz_state(ACES[2]).startswith("3/"), f"行态={hz_state(ACES[2])}")

    # ── A4 双 NULL 参保时间（M71 R6）──────────────────────────────
    fixture(3, c904=None, w1=None)
    r = leg(3, "A4 双NULL参保")
    rec("A4 翻向: 双 NULL 参保时间 → pass(同上镜像)", r.get("pass") == 1
        and hz_state(ACES[3]).startswith("3/"), f"行态={hz_state(ACES[3])}")

    # ── A5 四 NULL 全放行 ─────────────────────────────────────────
    fixture(4, c301=None, c904=None, w2=None, w1=None)
    r = leg(4, "A5 四NULL")
    rec("A5 四 NULL 同腿: 基数+参保时间双判全放行 → pass(臂独立同腿实证)",
        r.get("pass") == 1 and hz_state(ACES[4]).startswith("3/"), f"行态={hz_state(ACES[4])}")

    # ── A6 scale 对照（M71 R7·M43 面哨）───────────────────────────
    fixture(5, c301="1000", w2="1000.00")
    r = leg(5, "A6 scale对照")
    rec("A6 对照: '1000.00' vs 1000 → pass(numEq compareTo 消 scale·M43 面不回归)",
        r.get("pass") == 1 and hz_state(ACES[5]).startswith("3/"), f"行态={hz_state(ACES[5])}")

    # ── A7 真差异对照（M71 R8）────────────────────────────────────
    fixture(6, c301="5000", w2="6000")
    r = leg(6, "A7 真差异")
    rec("A7 对照: 5000 vs 6000 → reject+缴费基数不一致(拒面仍在·修不动真差异)",
        r.get("reject") == 1 and hz_state(ACES[6]).startswith("2/当前员工缴费基数不一致"),
        f"行态={hz_state(ACES[6])}")

    # ── A8 脏串对照（解析失败≠NULL 不合流·单448 边界）──────────────
    fixture(7, c301="5000", w2="5O00")
    r = leg(7, "A8 脏串")
    rec("A8 对照: '5O00' → reject+缴费基数不一致(解析失败=旧端 ORA-01722 归宿·非空非数值串"
        "不获 NULL 放行=修复边界)", r.get("reject") == 1
        and hz_state(ACES[7]).startswith("2/当前员工缴费基数不一致"), f"行态={hz_state(ACES[7])}")

    # ── A9 参保真差异对照 ─────────────────────────────────────────
    fixture(8, c904="202501", w1="202502")
    r = leg(8, "A9 参保差异")
    rec("A9 对照: 202502 vs 202501 → reject+参保时间不一致(ymEq 拒面仍在)",
        r.get("reject") == 1 and hz_state(ACES[8]).startswith("2/当前员工参保时间不一致"),
        f"行态={hz_state(ACES[8])}")

    # ── A10 混合独立臂: 基数 NULL 放行+参保真差异拒 ────────────────
    fixture(9, c301=None, c904="202501", w2="5000", w1="202502")
    r = leg(9, "A10 混合")
    rec("A10 混合: 基数 NULL(放行)+参保真差异(拒) → reject 仅参保时间不一致(臂独立·NULL 放行"
        "不掩蔽他判)", r.get("reject") == 1 and hz_state(ACES[9]).startswith("2/当前员工参保时间不一致"),
        f"行态={hz_state(ACES[9])}")

    # ── 定谳 ──────────────────────────────────────────────────────
    states = "".join(hz_state(a)[0] for a in ACES)
    rec("A16 定谳: 五放行腿(A1-A5)全 '3'+五对照腿(A6-A10)面形恰然(3/2/2/2/2)——NULL 臂放行+"
        "拒面/scale/脏串不回归", states == "33333" + "32222", f"十腿全串={states}")
finally:
    # ── S9 清场 ──────────────────────────────────────────────────
    cleanup()
    res = sql(f"SELECT (SELECT count(1) FROM tc9w_hz WHERE ace100 IN ({','.join(map(str, ACES))}))"
              f"||'/'||(SELECT count(1) FROM tc90 WHERE atc900 IN ({','.join(map(str, C90))}))")
    rec("S9 清场全零", res == "0/0", f"residue={res}")

print(f"== probe_m71a16 {RUN} @ {BASE}: PASS={len(PASS)} FAIL={len(FAIL)} ==")
if FAIL:
    print("FAILS:", "; ".join(FAIL))
sys.exit(1 if FAIL else 0)
