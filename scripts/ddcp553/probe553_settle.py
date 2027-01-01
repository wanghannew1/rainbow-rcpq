#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe553_settle.py — 单553 改② 新员工出表清零门·结算腿探针(/proc/PKG_费用结算.PRC_费用结算)
主判别: tc93.atc93bc(大病单位承担=引擎 daa002 注入)/atc93bd——改② 门(TdSettleCalc :251-258)
  追加合取项 atc931L < 202701: ≤202612 新参保形(ATC9WC 10-16·非12月)照旧清零(红线);
  202701 起门不进→bc 保留引擎值(月征 8.33 月月体现)。
腿形:
  M1 红线   settle 202611(atc9wc='10'·aae002=202611·aaa608=202611→大额门新参保当月支,
             市 AAA944 区间 100→bc 引擎值 100)→门进→bc=0.00/bd=0.00(改前同形)
  M4 对照   同月 atc9wc=NULL→门首合取不进→bc=100.00 保留(M1 的 0 确系门清·红绿对照)
  M2 红线   settle 202612→12月合取不进+大额门 12月支→bc=100.00(改前同形)
  M3 新规则 settle 202701(aae002/aaa608 同步 202701)→改② 202701 项 false 门不进
             +大额门 改① OR 项→改④ AAA945 区间 8.33→bc=8.33(新员工月月体现)
夹具: 显式段 987654553xx 自插自清残0·真域零碰(AA94/TC90/TC93/TB93 真行不写·SRC90=27897/
  SRC93=38043 族 min 键仅作拷贝源只读)·tb93 夹具 98765455390(copy 38044·aaa803='1')
登录腿: /auth/login (jiaq·守卫开实例)——未登录 /proc 401(575 起)
范围护栏申报: 结算链写面=TdSettleCalc :127 tc93 守卫 DELETE+:314 尾程 UPDATE(tc93)——
  包装层 TdFeeSettleProc 零写·引擎 calc 零写·bbfCases 补缴门 cond=false 不进·无月情况
  对账列/回盘列写路径(实文 grep 全文件仅两写语句)。
用法: python3 -u probe553_settle.py <BASE> <RUN> [PGMODE=local|ssh70]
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
LOG = os.path.join(REPO, "work", "ddcp553", f"probe553_settle_{RUN}.log")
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

UNIT = 98765455390        # tb93 夹具(copy 38044·aaa803='1')
SRC90 = 27897             # tc90 拷贝源(真行只读)
X = 98765455311           # tc90 夹具键
P2 = 98765455398          # 夹具人员
AAC002 = "220100199001010282"
NAME = "553结算夹具"
A930 = 98765455321        # tc93 夹具键基(:21/:22/:23/:24 = 202611/202612/202701/202611 对照)
AA_S, AA_C = "989900000001", "987654553901"
YM1, YM2, YM3 = "202611", "202612", "202701"
KEYS = (A930, A930 + 1, A930 + 2, A930 + 3)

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

def settle(ym):
    return post("/proc/PKG_费用结算.PRC_费用结算",
                {"atb930": str(UNIT), "atc931": ym, "atc937": "1", "atc932": ym, "aae011": "jiaq"})

def bc_bd(key):
    """行 bc/bd → ('x.xx','x.xx') NULL→'~NULL~'"""
    v = sql(f"SELECT coalesce((SELECT round(atc93bc,2)::text FROM tc93 WHERE atc930={key}),'~NULL~')"
            f"||'/'||coalesce((SELECT round(atc93bd,2)::text FROM tc93 WHERE atc930={key}),'~NULL~')")
    return tuple(v.split("/"))

def copy_row(table, src_where, overrides):
    cols = sql(f"SELECT column_name FROM information_schema.columns "
               f"WHERE table_schema='public' AND table_name='{table}' ORDER BY ordinal_position").splitlines()
    serial = set(sql(f"SELECT column_name FROM information_schema.columns WHERE table_schema='public' "
                     f"AND table_name='{table}' AND column_default LIKE '%nextval%'").splitlines())
    ins = [c for c in cols if c not in serial]
    sel = [overrides.get(c, c) for c in ins]
    sql(f"INSERT INTO {table} ({','.join(ins)}) SELECT {','.join(sel)} FROM {table} WHERE {src_where}")

# ── L0 登录腿 ──
st, r = post("/auth/login", {"username": "jiaq", "password": PW})
ok("L0", "jiaq 登录 200", st == 200 and isinstance(r, dict) and r.get("account") == "jiaq", f"http={st}")

# ── S0 哨兵: 夹具域零占用 + 拷贝源在位 + 真域 AA94 实态申报 ──
SRC93 = sql("SELECT coalesce((SELECT min(atc930)::text FROM tc93 WHERE atb930=38043),'-')")
pre = sql(f"SELECT (SELECT count(1) FROM tc90 WHERE atc900={X} OR aac001={P2} OR aac002='{AAC002}')"
          f"||'/'||(SELECT count(1) FROM tc93 WHERE atc930 IN ({','.join(map(str, KEYS))}))"
          f"||'/'||(SELECT count(1) FROM tc93 WHERE atb930={UNIT})"
          f"||'/'||(SELECT count(1) FROM tb93 WHERE atb930={UNIT})"
          f"||'/'||(SELECT count(1) FROM aa94 WHERE aaa100 IN ('{AA_S}','{AA_C}'))"
          f"||'/'||(SELECT count(1) FROM tc90 WHERE atc900={SRC90})"
          f"||'/'||(SELECT count(1) FROM tj0b1 WHERE atc900={X} OR aac003='{NAME}')"
          f"||'/'||(SELECT count(1) FROM tc07 WHERE atc900={X} OR aac001={P2})"
          f"||'/'||(SELECT count(1) FROM aa94 WHERE aaa941='11' AND aaa944=99.96)")
p = pre.split("/")
ok("S0", "夹具域零占用(tc90/tc93×4/tc93 单位/tb93/aa94/tj0b1/tc07)", p[:4] == ["0", "0", "0", "0"] and p[4] == "0"
   and p[6] == "0" and p[7] == "0", f"前置={pre}")
ok("S0", "拷贝源在位(SRC90=27897/SRC93)", p[5] == "1" and SRC93 != "-", f"src90 在位={p[5]} src93={SRC93}")
ok("S0", "真域 AA94 大病 99.96 行=0(考据申报实拍·票面『在位』不符本地/.60 实态)", p[8] == "0", f"n={p[8]}")

# ── S1 夹具 ──
copy_row("tb93", "atb930=38044", {"atb930": str(UNIT), "aaa803": "'1'"})
for aa, k940 in ((AA_S, 98765455301), (AA_C, 98765455302)):  # 同 calc 腿: 窗口 202601-202612 年征形+202701-202712 月征形
    sql(f"INSERT INTO aa94 (aaa940, aaa100, aaa941, aaa942, aaa944, aaa945, aaa946, aaa947) VALUES "
        f"({k940}, '{aa}', '11', '11', 100.00, 100.00, 202601, 202612),"
        f"({k940 + 100}, '{aa}', '11', '11', 99.96, 8.33, 202701, 202712)")
copy_row("tc90", f"atc900={SRC90}", {
    "atc900": str(X), "aac001": str(P2), "aac002": f"'{AAC002}'", "aac003": f"'{NAME}'",
    "atb930": str(UNIT), "aae00p": "'6'", "atc90g": "'1'", "atb90r": "'3'",
    "aac008": "'01'",            # 非退休形(不含'80'): 改⑤ 外门+引擎 505 医保块均不进
    "atc9wc": "'10'",            # 改② 门首合取 ATC9WC 10-16
    "aae002": "202611",          # 大额门新参保当月支 aae002=ym + 改② substr 非 NULL(非 M67 的 NULL)
    "aaa803": "NULL",            # 回落 tb93.aaa803='1'→unitBear→DAA001=0/DAA002=nDaa(bc 主判别面)
    "aaa402": "'1'",             # 大额门首合取 AAA402='1'
    "aaa401": "'0'", "aaa404": "'0'", "aaa407": "'0'",
    "aaa601": "202001",          # ≤ym: 引擎 505 块 cmpGt 分支关+补缴 cond2 市属(sub≠'99')不进
    "aaa608": "202611",          # 大额门新参保当月支 AAA608=ym
    "aaa110": f"'{AA_C}'",       # 市夹具属地(sub(2,4)='76')
    "aaa100": "NULL", "aaa130": "NULL",
    "atc90p": "NULL", "atc90pa": "'0'", "atc90pb": "NULL", "atc90w": "NULL",
    "atc90za": "NULL"})
for k, ym in ((A930, YM1), (A930 + 1, YM2), (A930 + 2, YM3), (A930 + 3, YM1)):
    copy_row("tc93", f"atc930={SRC93}", {
        "atc930": str(k), "atc900": str(X), "atb930": str(UNIT),
        "aac001": str(P2), "aac002": f"'{AAC002}'", "aac003": f"'{NAME}'",
        "atc931": ym, "atc937": "'1'", "aae013": "'初始'", "aae002": "NULL",
        "aae214": "'0'", "atc93g": "'0'", "atc93x3": "0", "atc93k": "0",
        "atc93x": "0", "atc934": "0"})
fx = sql(f"SELECT (SELECT count(1) FROM tb93 WHERE atb930={UNIT} AND aaa803='1')"
         f"||'/'||(SELECT count(1) FROM aa94 WHERE aaa100='{AA_C}' AND aaa941='11')"
         f"||'/'||(SELECT count(1) FROM tc90 WHERE atc900={X} AND atc9wc='10' AND aae002=202611"
         f" AND aaa608=202611 AND aaa402='1' AND aaa110='{AA_C}' AND aaa803 IS NULL"
         f" AND atc90g='1' AND aac008='01' AND atc90pa='0')"
         f"||'/'||(SELECT count(1) FROM tc93 WHERE atc930 IN ({','.join(map(str, KEYS))})"
         f" AND atc937='1' AND aae013='初始' AND atc93g='0' AND atb930={UNIT})")
ok("S1", "夹具就位(tb93.aaa803='1'/aa94 市2行/tc90 新参保形/tc93×4 初始形)", fx == "1/2/1/4", f"夹具={fx}")

# ── M1 红线: 202611 新参保形 门进清零(改前同形) ──
st, r = settle(YM1)
w(f"  M1 POST→HTTP {st} {json.dumps(r, ensure_ascii=False)[:160]}")
ok("M1", "链路 appCode=1", st == 200 and isinstance(r, dict) and r.get("appCode") == 1,
   f"errMsg={r.get('errMsg') if isinstance(r, dict) else r}")
ok("M1", "行完成 atc93g='1'/aae114='1'/aae013='初始'",
   sql(f"SELECT (SELECT atc93g FROM tc93 WHERE atc930={A930})"
       f"||'/'||coalesce((SELECT aae114 FROM tc93 WHERE atc930={A930}),'~NULL~')"
       f"||'/'||coalesce((SELECT aae013 FROM tc93 WHERE atc930={A930}),'~NULL~')") == "1/1/初始")
d = bc_bd(A930)
ok("M1", "红线 改② 门进: bc=0.00/bd=0.00(引擎 AAA944 区间 100 注入 bc→新参保形清零·≤202612 旧形)",
   d == ("0.00", "0.00"), f"bc/bd={d}")

# ── M4 对照: 同月 atc9wc=NULL 门首合取不进→bc 保留(红绿对照=0 确系门清) ──
sql(f"UPDATE tc90 SET atc9wc=NULL WHERE atc900={X}")
st, r = settle(YM1)
w(f"  M4 POST→HTTP {st} {json.dumps(r, ensure_ascii=False)[:160]}")
ok("M4", "链路 appCode=1", st == 200 and isinstance(r, dict) and r.get("appCode") == 1,
   f"errMsg={r.get('errMsg') if isinstance(r, dict) else r}")
d = bc_bd(A930 + 3)
ok("M4", "对照 门首合取不进: bc=100.00(引擎值保留·M1 的 0 确系改② 门清非夹具噪声)", d == ("100.00", "0.00"),
   f"bc/bd={d}")
sql(f"UPDATE tc90 SET atc9wc='10' WHERE atc900={X}")

# ── M2 红线: 202612 12月合取不进(改前同形) ──
st, r = settle(YM2)
w(f"  M2 POST→HTTP {st} {json.dumps(r, ensure_ascii=False)[:160]}")
ok("M2", "链路 appCode=1", st == 200 and isinstance(r, dict) and r.get("appCode") == 1,
   f"errMsg={r.get('errMsg') if isinstance(r, dict) else r}")
d = bc_bd(A930 + 1)
ok("M2", "红线 12月不适用: bc=100.00(大额门 12月支→bc=100·清零门 12月合取 false 不进·≤202612 旧形)",
   d == ("100.00", "0.00"), f"bc/bd={d}")

# ── M3 新规则: 202701 门不进→月征 8.33 保留 ──
sql(f"UPDATE tc90 SET aae002=202701, aaa608=202701 WHERE atc900={X}")
st, r = settle(YM3)
w(f"  M3 POST→HTTP {st} {json.dumps(r, ensure_ascii=False)[:160]}")
ok("M3", "链路 appCode=1", st == 200 and isinstance(r, dict) and r.get("appCode") == 1,
   f"errMsg={r.get('errMsg') if isinstance(r, dict) else r}")
d = bc_bd(A930 + 2)
ok("M3", "新规则 202701 不清零: bc=8.33(改② <202701 false 门不进+改① 月征门+改④ AAA945 区间"
   "→新员工月月体现)", d == ("8.33", "0.00"), f"bc/bd={d}")

# ── S9 清场+残检(纯键位删除·真域零碰) ──
sql(f"DELETE FROM tc93 WHERE atb930={UNIT} OR aac001={P2} OR aac003='{NAME}'")
sql(f"DELETE FROM tc90 WHERE atc900={X}")
sql(f"DELETE FROM aa94 WHERE aaa100 IN ('{AA_S}','{AA_C}') OR aaa940 IN (98765455301,98765455302,98765455311,98765455312)")
sql(f"DELETE FROM tb93 WHERE atb930={UNIT}")
back = sql(f"SELECT (SELECT count(1) FROM tc93 WHERE atb930={UNIT} OR aac001={P2} OR aac002='{AAC002}')"
           f"||'/'||(SELECT count(1) FROM tc90 WHERE atc900={X} OR aac001={P2} OR aac002='{AAC002}')"
           f"||'/'||(SELECT count(1) FROM tb93 WHERE atb930={UNIT})"
           f"||'/'||(SELECT count(1) FROM aa94 WHERE aaa100 IN ('{AA_S}','{AA_C}')"
           f" OR aaa940 IN (98765455301,98765455302,98765455311,98765455312))"
           f"||'/'||(SELECT count(1) FROM tj0b1 WHERE atc900={X} OR aac003='{NAME}')"
           f"||'/'||(SELECT count(1) FROM tc07 WHERE atc900={X} OR aac001={P2})"
           f"||'/'||(SELECT count(1) FROM aa94 WHERE aaa941='11' AND aaa944=99.96)")
ok("S9", "清场残0(tc93/tc90/tb93/aa94 夹具/tj0b1/tc07·99.96 真域面只读复查=0)",
   back == "0/0/0/0/0/0/0", f"终态={back}")

w(f"\nDONE PASS={NP} FAIL={NF}")
out.close()
sys.exit(0 if NF == 0 else 1)
