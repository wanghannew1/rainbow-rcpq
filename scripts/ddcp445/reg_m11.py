#!/usr/bin/env python3
"""reg_m11.py — 单445 批1 回归 M11+M50：doCbSh 键族倒置根除（probe_m11.py 适配·断言翻向版）
源件: debug/rainbow-rcpq/work/probe_m11.py (fb 定谳件·8081+rainbow_rcpq_fb·53d2e73)
本件: BASE/PG 环境可切(REG_BASE/REG_SSH)·默认 local 8080+rainbow_rcpq·jar 625df851(批1 修复态)
修法(TdbdStateMachineCases.doCbSh):
  M11 历史行腿——先滤后缀键再改键+冲突三对显式落申报值(aaa203←aaa201_/aaa503←aaa501_/aaa603←aaa601_,
  旧 tdbdService :596-655 全 get…_() :624-626 无条件)——removeSuffix 同键覆盖/键序依赖根除。
  M50 主表腿——白名单改后缀申报值键族(旧 :496-594 全 get…_() 申报值)+`!=null` 过滤去除(旧端无条件覆写)。
翻向(§7.3·键序无关定谳):
  r1/r2 历史行均=202405/202405/222(aaa201=申报值·aaa203=申报 aaa201_·aaa501=申报值——双轮同值);
  r1/r2 主表均=202405/202405(aaa201=申报值 202405 非 202301·aaa203=cond atc90p 缺省→申报 aaa201_);
  定谳翻转为「同载荷异键序→落库值恒等」。
S9: 三 fixture 行显式键清场全零。"""
import json, os, shlex, subprocess, sys, urllib.request

BASE = os.environ.get("REG_BASE", "http://localhost:8080")
SSH70 = os.environ.get("REG_SSH") == "1"
REQ = "REQ-b51805f78fbe49c2a18f52a569d36fc7"   # tdbd_dialog_cbsh.jsp → tdbdService.doCbSh
KEY90, KEYLST, KEY91 = 21991001, 21991011, 21991021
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


# ── S0 前置门 ──────────────────────────────────────────────────────────
pre = sql(f"""SELECT (SELECT count(1) FROM tc90 WHERE atc900={KEY90})
          ||'/'||(SELECT count(1) FROM tc90_list WHERE ikey={KEYLST} OR atc900={KEY90})
          ||'/'||(SELECT count(1) FROM tb91 WHERE atb910={KEY91})""")
rec("S0 前置: 键域全空", pre == "0/0/0", f"占用={pre}")

# ── 制数（三表最小行；tc90_list 哨兵原值四列异值便于辨覆盖）────────────
sql(f"INSERT INTO tb91 (atb910) VALUES ({KEY91})")
sql(f"INSERT INTO tc90 (atc900) VALUES ({KEY90})")
sql(f"""INSERT INTO tc90_list (ikey, atc900, aaa201, aaa203, aaa501, aaa503)
        VALUES ({KEYLST}, {KEY90}, 999901, 999902, 999903, 999904)""")
rec("制数: tb91+tc90+tc90_list(哨兵 1111/2222/3333/4444)",
    sql(f"SELECT count(1) FROM tc90_list WHERE ikey={KEYLST}") == "1")


def fire(tag, order):
    """order: 'plain_first' 或 'suffix_first'；载荷同值仅键序不同"""
    plain, sfx = {"aaa201": "202301", "aaa203": "202601", "aaa501": "111"}, \
                 {"aaa201_": "202405", "aaa203_": "202602", "aaa501_": "222"}
    tc92 = {**plain, **sfx} if order == "plain_first" else {**sfx, **plain}
    body = {"atc900": KEY90, "tb91": {"atb910": KEY91, "atb912": "3"}, "tc92": tc92}
    st, resp = post("/interaction/" + REQ, body)
    print(f"  [{tag}] HTTP {st} body={json.dumps(resp, ensure_ascii=False)[:160] if resp else resp}")
    return resp


def snap():
    hist = sql(f"SELECT COALESCE(aaa201::text,'N')||'/'||COALESCE(aaa203::text,'N')||'/'||"
               f"COALESCE(aaa501::text,'N') FROM tc90_list WHERE ikey={KEYLST}")
    main = sql(f"SELECT COALESCE(aaa201::text,'N')||'/'||COALESCE(aaa203::text,'N') "
               f"FROM tc90 WHERE atc900={KEY90}")
    return hist, main


# ── r1: 非后缀键在前 → 历史行/主表均取申报值(键序无关第一轮) ────────────
resp1 = fire("r1 plain_first", "plain_first")
ok_api1 = resp1 is not None and resp1.get("doCbSh", {}).get("applied") is True
rec("r1 路由+applied=true (atb912='3' 腿激活)", ok_api1, f"resp={str(resp1)[:100]}")
h1, m1 = snap()
print(f"  [r1] 历史行 aaa201/aaa203/aaa501={h1} · 主表 aaa201/aaa203={m1}")
rec("r1 历史行 aaa201=202405 (申报值·M11 修后恒取 aaa201_)", h1.startswith("202405/"), f"hist={h1}")
rec("r1 历史行 aaa203=202405 (M11 冲突对显式: aaa203←aaa201_ 申报值·非 aaa203_/非键序产物)",
    "/202405/222" in h1, f"hist={h1}")
rec("r1 主表 aaa201=202405 (M50 翻向: 申报值族·原病面=202301 变更前值回抄)", m1.startswith("202405/"), f"main={m1}")

# ── r2: 同载荷键序对调 → 落库值恒等(翻向: 不再翻转) ────────────────────
resp2 = fire("r2 suffix_first", "suffix_first")
ok_api2 = resp2 is not None and resp2.get("doCbSh", {}).get("applied") is True
rec("r2 路由+applied=true", ok_api2, f"resp={str(resp2)[:100]}")
h2, m2 = snap()
print(f"  [r2] 历史行 aaa201/aaa203/aaa501={h2} · 主表 aaa201/aaa203={m2}")
rec("r2 历史行 aaa201=202405 (键序对调仍取申报值——翻转根除)", h2.startswith("202405/"), f"hist={h2}")
rec("r2 历史行 aaa203=202405 + aaa501=222 (冲突对族恒申报值)", "/202405/222" in h2, f"hist={h2}")
rec("r2 主表 aaa201=202405 (M50 恒申报值·键序无关)", m2.startswith("202405/"), f"main={m2}")

# ── 定谳(翻向) ─────────────────────────────────────────────────────────
flip = h1 == h2 and m1 == m2 and h1 == "202405/202405/222" and m1 == "202405/202405"
rec("M11+M50 定谳翻向: 同载荷异键序→历史行/主表落库值恒等(键序依赖根除·申报值族贯通)",
    flip, f"r1={h1}|{m1} r2={h2}|{m2}")

# ── cond 组不回归(M50 注: aaa203 走 cond atc90p 缺省→取申报 aaa201_) ───
rec("cond 组回归: 主表 aaa203=202405 (atc90p 缺省→取 aaa201_ 申报值·cond 腿保持)",
    m2 == "202405/202405", f"main={m2}")

# ── S9 清场 ────────────────────────────────────────────────────────────
for q in (f"DELETE FROM tc90_list WHERE ikey={KEYLST}",
          f"DELETE FROM tc90 WHERE atc900={KEY90}",
          f"DELETE FROM tb91 WHERE atb910={KEY91}"):
    sql(q)
res = sql(f"""SELECT (SELECT count(1) FROM tc90 WHERE atc900={KEY90})
          ||'/'||(SELECT count(1) FROM tc90_list WHERE ikey={KEYLST} OR atc900={KEY90})
          ||'/'||(SELECT count(1) FROM tb91 WHERE atb910={KEY91})""")
rec("S9 清场全零", res == "0/0/0", f"residue={res}")

print(f"== reg_m11 {RUN} @ {BASE}: PASS={len(PASS)} FAIL={len(FAIL)} ==")
sys.exit(1 if FAIL else 0)
