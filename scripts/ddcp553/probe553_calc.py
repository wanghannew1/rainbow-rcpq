#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe553_calc.py — 单553 大病月征五处改造·引擎腿探针(/proc/PKG_人才派遣公共.PRC_计算险金)
红线: ≤202612 六形与改前全等(普通月0/12月年征100/怪癖清零/市读年额列/夏遵形照收+11月豁免)
      ≥202701 新规则(省直8.33/市读月额8.33/月征逐月/补算不清/市退休单位承担列全零/省直退休继续收)
夹具: 显式段 987654553xx 自插自清残0·真域零碰·AA94/TC90 真行不写
  - tb93 夹具 atb930=98765455390 (copy 自 38044 真行·aaa803='1'→unitBear=单位承担→DAA002=nDaa)
  - aa94 夹具 aaa100='989900000001'(省直·sub(2,4)='99')/'987654553901'(市·sub(2,4)='76')
    窗口 (202601-202612: 944=100/945=100 年征形)+(202701-202712: 944=99.96/945=8.33 月征形)
    ——真域 AA94 实态(.60+本地同步 2027-01-01)无 2027 月征行(考据申报), 夹具自供参数隔离验证
  - tc90 夹具 98765455301(省直在职)/98765455302(市在职)/98765455303(补算行 aae002=202702)
    /98765455304(市退休 aac008='80')/98765455305(省直退休 aac008='80')
登录腿: /auth/login (jiaq·守卫开实例)——未登录 /proc 401
用法: python3 -u probe553_calc.py <BASE> <RUN> [PGMODE=local|ssh70]
"""
import json, os, shlex, subprocess, sys, urllib.parse, urllib.request
from datetime import datetime

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "r1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"
PW = os.environ.get("RCPQ575_PW") or ""
if not PW:
    print("FATAL: env RCPQ575_PW 未设"); sys.exit(3)

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.makedirs(os.path.join(REPO, "work", "ddcp553"), exist_ok=True)
LOG = os.path.join(REPO, "work", "ddcp553", f"probe553_calc_{RUN}.log")
print(f"# BASE={BASE} run={RUN} PGMODE={PGMODE} RUN_TS={datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
out = open(LOG, "w", encoding="utf-8")
def w(s=""):
    print(s); out.write(s + "\n")

NP, NF = 0, 0
def ok(step, name, cond, extra=""):
    global NP, NF
    if not isinstance(cond, bool):
        w(f"{step} FAIL param-guard(name={type(name).__name__},cond={type(cond).__name__}) {name}")
        NP, NF = NP + 1, NF + 1
        return
    NP, NF = (NP + 1, NF) if cond else (NP, NF + 1)
    w(f"{step} {'PASS' if cond else 'FAIL'} {name}" + (f" | {extra}" if extra else ""))

T93 = 98765455390
AA_S = "989900000001"   # 省直夹具属地(sub 2,4='99')
AA_C = "987654553901"   # 市夹具属地(sub 2,4='76')
F1, F2, F3, F4, F5 = (98765455301, 98765455302, 98765455303, 98765455304, 98765455305)
P = 98765455399         # 夹具人员 aac001

def sql(q):
    if PGMODE == "ssh70":
        argv = ["ssh", "-o", "BatchMode=yes", "vodserver@172.16.0.70",
                "PGPASSWORD=rcpq_dev psql -h 127.0.0.1 -U rcpq -d rainbow_rcpq -tAc " + shlex.quote(q)]
    else:
        argv = ["psql", "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq", "-tAc", q]
    r = subprocess.run(argv, capture_output=True, text=True, timeout=90)
    if r.returncode != 0:
        w("SQL-ERR: " + q[:160] + " | " + (r.stderr or "").splitlines()[:1].__str__())
    return (r.stdout or "").strip()

st_ = {"cookie": None}
def post(path, body):
    url = BASE + urllib.parse.quote(path)
    data = json.dumps(body).encode()
    hdr = {"Content-Type": "application/json"}
    if st_["cookie"]:
        hdr["Cookie"] = st_["cookie"]
    req = urllib.request.Request(url, data=data, headers=hdr)
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            sc = resp.headers.get("Set-Cookie")
            if sc and not st_["cookie"]:
                st_["cookie"] = sc.split(";")[0]
            return resp.status, json.loads(resp.read())
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read())
        except Exception:
            return e.code, None

def calc(atc900, ym):
    return post("/proc/PKG_人才派遣公共.PRC_计算险金", {"atc900": str(atc900), "aae002": ym})

def daa(r):
    """响应 daa001/daa002 → (str|None, str|None)"""
    if not isinstance(r, dict) or r.get("appCode") != 1:
        return ("ERR", "ERR")
    d1, d2 = r.get("daa001"), r.get("daa002")
    f = lambda v: None if v is None else f"{float(v):.2f}"
    return (f(d1), f(d2))

# ── L0 登录腿 ──
st, r = post("/auth/login", {"username": "jiaq", "password": PW})
ok("L0", "jiaq 登录 200", st == 200 and isinstance(r, dict) and r.get("account") == "jiaq", f"http={st}")

# ── S0 哨兵: 夹具域零占用 + 真域 AA94 实态申报 ──
pre = sql(f"SELECT (SELECT count(1) FROM tb93 WHERE atb930={T93})"
          f"||'/'||(SELECT count(1) FROM tc90 WHERE atc900 IN ({F1},{F2},{F3},{F4},{F5}))"
          f"||'/'||(SELECT count(1) FROM aa94 WHERE aaa100 IN ('{AA_S}','{AA_C}'))"
          f"||'/'||(SELECT count(1) FROM tc90 WHERE aac001={P})"
          f"||'/'||(SELECT count(1) FROM aa94 WHERE aaa941='11' AND aaa944=99.96)")
p = pre.split("/")
ok("S0", "夹具域零占用(tb93/tc90×5/aa94/tc90 人员)", p[:4] == ["0", "0", "0", "0"], f"前置={pre}")
ok("S0", "真域 AA94 大病 99.96 行=0(考据申报实拍·票面『在位』不符本地/.60 实态)", p[4] == "0", f"n={p[4]}")

# ── S1 夹具 ──
# tb93 夹具=整行拷贝改键(literal override 形·禁 UPDATE 真行——NOT NULL 四列 atb930/atb900/aab001/atb931)
_cols = sql("SELECT column_name FROM information_schema.columns WHERE table_schema='public' "
            "AND table_name='tb93' ORDER BY ordinal_position").splitlines()
_serial = set(sql("SELECT column_name FROM information_schema.columns WHERE table_schema='public' "
                  "AND table_name='tb93' AND column_default LIKE '%nextval%'").splitlines())
_ins = [c for c in _cols if c not in _serial]
_sel = ["98765455390" if c == "atb930" else ("'1'" if c == "aaa803" else c) for c in _ins]
sql(f"INSERT INTO tb93 ({','.join(_ins)}) SELECT {','.join(_sel)} FROM tb93 WHERE atb930=38044")
for aa, k940 in ((AA_S, 98765455301), (AA_C, 98765455302)):  # aaa940=PK(单列)·显式段值防撞真域序列
    sql(f"INSERT INTO aa94 (aaa940, aaa100, aaa941, aaa942, aaa944, aaa945, aaa946, aaa947) VALUES "
        f"({k940}, '{aa}', '11', '11', 100.00, 100.00, 202601, 202612),"
        f"({k940 + 100}, '{aa}', '11', '11', 99.96, 8.33, 202701, 202712)")
TC_COLS = ("atc900, atb930, aac001, aac003, aac002, aae00p, aaa402, aaa401, aaa404, aaa407, "
           "aaa601, aaa110, aaa100, aac008, atc90pa, aae002, aaa608, atc9wc, aaa803")
def tc90(atc900, aac003, aac008, aae002, extra="NULL"):
    """extra: 'atc90pa=...' 等"""
    return (f"INSERT INTO tc90 ({TC_COLS}) VALUES ({atc900}, {T93}, {P}, '{aac003}', "
            f"'553夹具{atc900%100:02d}', '1', '1', '0', '0', '0', 202001, "
            f"'{AA_S if atc900 in (F1, F5) else AA_C}', NULL, '{aac008}', NULL, {aae002}, NULL, NULL, NULL)")
sql(tc90(F1, "553省直", "01", 202001))
sql(tc90(F2, "553市", "01", 202001))
sql(tc90(F3, "553补算", "01", 202702))
sql(tc90(F4, "553市退", "80", 202001))
sql(tc90(F5, "553省退", "80", 202001))
fx = sql(f"SELECT (SELECT count(1) FROM tb93 WHERE atb930={T93} AND aaa803='1')"
         f"||'/'||(SELECT count(1) FROM aa94 WHERE aaa100='{AA_S}' AND aaa941='11')"
         f"||'/'||(SELECT count(1) FROM aa94 WHERE aaa100='{AA_C}' AND aaa941='11')"
         f"||'/'||(SELECT count(1) FROM tc90 WHERE atc900 IN ({F1},{F2},{F3},{F4},{F5}) AND aac001={P})")
ok("S1", "夹具就位(tb93.aaa803='1'/aa94 省直2行/市2行/tc90 5行)", fx == "1/2/2/5", f"夹具={fx}")

# ── R 组A: 红线 ≤202612 六形(与改前全等) ──
st, r = calc(F2, "202611"); d = daa(r)
ok("A1", "红线① 普通月 202611 市在职 在0(daa001=0·daa002=null)", st == 200 and d == ("0.00", None), f"http={st} daa={d}")
st, r = calc(F2, "202612"); d = daa(r)
ok("A2", "红线② 12月年征 202612 市读年额列=100(改④ ELSE AAA944 原形)", st == 200 and d == ("0.00", "100.00"), f"daa={d}")
st, r = calc(F1, "202612"); d = daa(r)
ok("A3", "红线③ 12月年征 202612 省直=100(省直恒读 AAA945 原形)", st == 200 and d == ("0.00", "100.00"), f"daa={d}")
st, r = calc(F3, "202612"); d = daa(r)
ok("A4", "红线④ 怪癖清零 202612(aae002=202702>ym·非11月·<202701 → 0)", st == 200 and d == ("0.00", "0.00"), f"daa={d}")
st, r = calc(F4, "202612"); d = daa(r)
ok("A5", "红线⑤ 夏遵形照收 202612 市退休单位承担列=100(改⑤ ≤202612 旧形状·用户明令)", st == 200 and d == ("0.00", "100.00"), f"daa={d}")
st, r = calc(F3, "202611"); d = daa(r)
ok("A6", "红线⑥ 大额门 202611 非当月非12月(改① 旧形无 202701 项→门不开 在0)", st == 200 and d == ("0.00", None), f"daa={d}")

# ── R 组B: 新规则 ≥202701 ──
st, r = calc(F1, "202701"); d = daa(r)
ok("B1", "新① 省直 202701=8.33(月征门 改① OR 项+省直 AAA945 区间)", st == 200 and d == ("0.00", "8.33"), f"daa={d}")
st, r = calc(F2, "202701"); d = daa(r)
ok("B2", "新② 市 202701=8.33 读月额列(改④ ELSIF AAA945 区间·非 AAA944)", st == 200 and d == ("0.00", "8.33"), f"daa={d}")
st, r = calc(F2, "202705"); d = daa(r)
ok("B3", "新③ 月征逐月 202705 普通月=8.33(改① OR 项承载·非12月亦算)", st == 200 and d == ("0.00", "8.33"), f"daa={d}")
st, r = calc(F3, "202701"); d = daa(r)
ok("B4", "新④ 补算不清 202701(aae002=202702>ym·改③ ym<202701 false→不清)", st == 200 and d == ("0.00", "8.33"), f"daa={d}")
st, r = calc(F4, "202703"); d = daa(r)
ok("B5", "新⑤ 市退休 202703 单位承担列全零(改⑤ ≥202701 DAA002:=0)", st == 200 and d == ("0.00", "0.00"), f"daa={d}")
st, r = calc(F5, "202703"); d = daa(r)
ok("B6", "新⑥ 省直退休 202703 继续收=8.33(省直 a110sub='99'→改⑤ 外门不进·改① 月征)", st == 200 and d == ("0.00", "8.33"), f"daa={d}")
st, r = calc(F2, "202612"); d = daa(r)   # 复拍红线(夹具被 2027 腿 UPDATE 过无? 本探针零 UPDATE tc90 → 幂等)
ok("B7", "复拍 红线② 202612 仍=100(新规则旁路不影响旧路径·逐字节全等面)", st == 200 and d == ("0.00", "100.00"), f"daa={d}")

# ── S9 清场+残检(纯键位删除·真域零碰) ──
sql(f"DELETE FROM tc90 WHERE atc900 IN ({F1},{F2},{F3},{F4},{F5})")
sql(f"DELETE FROM aa94 WHERE aaa100 IN ('{AA_S}','{AA_C}') OR aaa940 IN (98765455301,98765455302,98765455311,98765455312)")
sql(f"DELETE FROM tb93 WHERE atb930={T93}")
back = sql(f"SELECT (SELECT count(1) FROM tb93 WHERE atb930={T93})"
           f"||'/'||(SELECT count(1) FROM tc90 WHERE atc900 IN ({F1},{F2},{F3},{F4},{F5}) OR aac001={P})"
           f"||'/'||(SELECT count(1) FROM aa94 WHERE aaa100 IN ('{AA_S}','{AA_C}') OR aaa940 IN (98765455301,98765455302,98765455311,98765455312))"
           f"||'/'||(SELECT count(1) FROM aa94 WHERE aaa941='11' AND aaa944=99.96)")
ok("S9", "清场残0(tb93/tc90+人员/aa94 夹具·99.96 真域面只读复查=0)", back == "0/0/0/0", f"终态={back}")

w(f"\nDONE PASS={NP} FAIL={NF}")
out.close()
sys.exit(0 if NF == 0 else 1)
