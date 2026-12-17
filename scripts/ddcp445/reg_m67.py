#!/usr/bin/env python3
"""reg_m67.py — 单445 批2 回归 M67：TdSettleCalc 两处裸 != 直译三值坍缩修复（probe_m67.py 适配·判别翻向版）
源件: debug/rainbow-rcpq/work/probe_m67.py (fb 定谳件·8081+rainbow_rcpq_fb·244b839)
本件: BASE/PG 环境可切(REG_BASE/REG_SSH)·默认 local 8080+rainbow_rcpq·jar 0cf17787(批2 修复态)
修法(TdSettleCalc 两处):
  A5(:236 清滞纳金门) `s.str(..aae002)?.takeLast(2) != "12"` → `?.let { it.takeLast(2) != "12" } == true`
    (旧端 费用结算包体 :1285-1290 substr NULL→UNKNOWN 门不进·bc/bd 保留引擎值·修前 null!="12" true 门进清零);
  A6(:267 上月补退累加) `s.str(t["atc072"]) != "80"` → `val c072=..; c072 != null && c072 != "80"`
    (旧端 :1346-1362 NULL→UNKNOWN 跳行不累加·修前 null!="80" true 累加)。
翻向: R3 atc93bd 0.00→**13.00**(征缴覆盖注入 daa001=13.00 修后保留·门不进);
  R4 atc93be/ba 10.00/12.00→**3.00/4.00**(NULL 行 7/8 修后跳·仅 '16' 行 3/4 累加);
  R1 链路/R2 行完成/F3 aae002='209912' 翻转(bd=13.00 双态同值)不变。
夹具: 单位 38044(户头3·tb93.aaa803='1'→tc90 aaa803='0' 定 unitBear)·X=209876241(aae00p='6'
  atc90g='1' atc9wc='10' aae002 NULL 费率门全关)+tc93 A930=90000101(aae013='初始'——修后 NULL
  亦通(M49 站点3 已修)但保持'初始'=ELSE 臂判别面纯净·不与 M49 判别混杂)+tj0b1 直插(bba002=20
  daa001=13)+tc07 三行 NULL(7/8)/'16'(3/4)/'80'(5/6)·atb930 NULL 防 buiTuiHistory 虚拟行。
S9: tj0b1/tc07/tc93/tc90 五面清场验零。"""
import json, os, shlex, subprocess, sys, urllib.parse, urllib.request

BASE = os.environ.get("REG_BASE", "http://localhost:8080")
SSH70 = os.environ.get("REG_SSH") == "1"
UNIT, SRC90, X, A930 = 38044, 27897, 209876241, 90000101
P, AAC002, NAME = 99003281, "220100199001010281", "M67探针"
YM = "209901"
T07 = [20990701, 20990702, 20990703]
BODY = {"atb930": str(UNIT), "atc931": YM, "atc937": "1", "atc932": YM, "aae011": "jiaq"}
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
        print("SQL-ERR:", q[:160], (r.stderr or "").splitlines()[:1])
    return (r.stdout or "").strip()


def proc(path, body):
    url = BASE + urllib.parse.quote(path)
    req = urllib.request.Request(url, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            return resp.status, json.loads(resp.read())
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read())
        except Exception:
            return e.code, None


def copy_row(table, src_where, overrides):
    cols = sql(f"SELECT column_name FROM information_schema.columns "
               f"WHERE table_schema='public' AND table_name='{table}' ORDER BY ordinal_position").splitlines()
    serial = set(sql(f"SELECT column_name FROM information_schema.columns WHERE table_schema='public' "
                     f"AND table_name='{table}' AND column_default LIKE '%nextval%'").splitlines())
    ins = [c for c in cols if c not in serial]
    sel = [overrides.get(c, c) for c in ins]
    sql(f"INSERT INTO {table} ({','.join(ins)}) SELECT {','.join(sel)} FROM {table} WHERE {src_where}")


def row93(cols):
    sel = ",".join(f"coalesce((SELECT round({c},2)::text FROM tc93 WHERE atc930={A930}),'~NULL~')" for c in cols)
    return sql(f"SELECT {sel}").split("|")


# ── S0 ─────────────────────────────────────────────
SRC93 = sql("SELECT coalesce((SELECT min(atc930)::text FROM tc93 WHERE atb930=38043),'-')")
base93 = sql(f"SELECT count(1) FROM tc93 WHERE atb930={UNIT}")
pre = sql(f"SELECT (SELECT count(1) FROM tc90 WHERE aac001={P} OR aac002='{AAC002}' OR atc900={X})"
          f"||'/'||(SELECT count(1) FROM tc93 WHERE atc930={A930})"
          f"||'/'||(SELECT count(1) FROM tc93 WHERE atb930={UNIT} AND atc931={YM}::numeric)"
          f"||'/'||(SELECT count(1) FROM tj0b1 WHERE atc900={X} OR (aae002={YM}::numeric AND atc900={X}))"
          f"||'/'||(SELECT count(1) FROM tc07 WHERE atc070 IN ({','.join(map(str, T07))}) OR atc900={X})"
          f"||'/'||(SELECT count(1) FROM tc90 WHERE atc900={SRC90})"
          f"||'/'||(SELECT count(1) FROM tc93 WHERE atc930={SRC93})"
          f"||'/'||(SELECT count(1) FROM tb93 WHERE atb930={UNIT})"
          f"||'/'||(SELECT count(1) FROM ab01 WHERE aab001=(SELECT aab001 FROM tb93 WHERE atb930={UNIT}))"
          f"||'/'||(SELECT count(1) FROM sys_org_user_unit WHERE aae011='jiaq')"
          f"||'/'||(SELECT count(1) FROM tc90 a, tb91 b WHERE a.atc900=b.atb91z"
          f" AND (b.atb912='2' OR a.atb90r='2') AND a.atb930={UNIT})"
          f"||'/'||(SELECT count(1) FROM tc90 a WHERE a.atb930={UNIT} AND a.aae00p IN ('6','5')"
          f" AND (a.atb90r='3' OR a.atb90r='5' OR (SUBSTR(a.aaa110,3,2)='99' AND INSTR(a.aac008,'80')>0))"
          f" AND NOT EXISTS (SELECT 1 FROM tc93 WHERE atc937='1' AND atc931={YM}::numeric"
          f" AND atb930={UNIT} AND atc900=a.atc900))"
          f"||'/'||coalesce((SELECT aaa803 FROM tb93 WHERE atb930={UNIT}),'~NULL~')")
p = pre.split("/")
rec("S0 哨兵域: 人员/合同/tc93 键/月域/tj0b1/tc07 零占用",
    p[:5] == ["0", "0", "0", "0", "0"], f"前置={pre}")
rec("S0 基建: 源行双在位/单位+ab01+经办人齐/待审核守卫 0/virtualAgency 过滤器 0/tb93.aaa803='1'",
    p[5] == "1" and p[6] == "1" and p[7:10] == ["1", "1", "1"] and p[10] == "0" and p[11] == "0" and p[12] == "1",
    f"src93={SRC93} base93={base93} tb93.aaa803={p[12]}")

# ── 夹具 ───────────────────────────────────────────
copy_row("tc90", f"atc900={SRC90}", {
    "atc900": str(X), "aac001": str(P), "aac002": f"'{AAC002}'", "aac003": f"'{NAME}'",
    "atb930": str(UNIT), "aae00p": "'6'", "atc90g": "'1'", "atb90r": "'3'",
    "aac008": "'800000'", "atc9wc": "'10'", "aae002": "NULL", "aaa803": "'0'",
    "aaa100": "NULL", "aaa110": "NULL", "aaa130": "NULL",
    "aaa401": "'0'", "aaa402": "'0'", "aaa404": "'0'", "aaa407": "'0'",
    "atc90p": "NULL", "atc90pa": "NULL", "atc90pb": "NULL", "atc90w": "NULL",
    "atc90za": "NULL"})
copy_row("tc93", f"atc930={SRC93}", {
    "atc930": str(A930), "atc900": str(X), "atb930": str(UNIT),
    "aac001": str(P), "aac002": f"'{AAC002}'", "aac003": f"'{NAME}'",
    "atc931": YM, "atc937": "'1'", "aae013": "'初始'", "aae002": "NULL",
    "aae214": "'0'", "atc93g": "'0'", "atc93x3": "0", "atc93k": "0",
    "atc93x": "0", "atc934": "0"})
sql(f"INSERT INTO tj0b1 (aae002, atc900, atj000, aae013, atb930, aac001, bba002, daa001, aac003) "
    f"VALUES ({YM}::numeric, {X}, '1', '1', {UNIT}, {P}, 20.00, 13.00, '{NAME}')")
for k, c72, ba, bb in [(T07[0], "NULL", "7.00", "8.00"),      # 修复面: atc072 NULL(修前累加/修后跳)
                       (T07[1], "'16'", "3.00", "4.00"),     # '16' 对照: 双态累加
                       (T07[2], "'80'", "5.00", "6.00")]:    # '80' 对照: 双态跳
    sql(f"INSERT INTO tc07 (atc070, atc900, aae002, atc07z, atc072, baa200, bba200, aac001, aac003) "
        f"VALUES ({k}, {X}, {YM}::numeric, '0', {c72}, {ba}, {bb}, {P}, '{NAME}')")
fx = sql(f"SELECT (SELECT count(1) FROM tc90 WHERE atc900={X} AND aae00p='6' AND atc90g='1'"
         f" AND atb90r='3' AND aac008='800000' AND atc9wc='10' AND aae002 IS NULL AND aaa803='0')"
         f"||'/'||(SELECT count(1) FROM tc93 WHERE atc930={A930} AND atc931={YM}::numeric"
         f" AND atc937='1' AND aae013='初始' AND atc93g='0' AND aae002 IS NULL)"
         f"||'/'||(SELECT count(1) FROM tj0b1 WHERE atc900={X} AND aae002={YM}::numeric"
         f" AND atj000='1' AND aae013='1' AND bba002=20.00 AND daa001=13.00)"
         f"||'/'||(SELECT count(1) FROM tc07 WHERE atc900={X} AND aae002={YM}::numeric"
         f" AND atc07z='0' AND atb930 IS NULL)"
         f"||'/'||(SELECT count(1) FROM tc07 WHERE atc900={X} AND atc072 IS NULL)"
         f"||'/'||(SELECT count(1) FROM tc07 WHERE atc900={X} AND atc072='16')"
         f"||'/'||(SELECT count(1) FROM tc07 WHERE atc900={X} AND atc072='80')"
         f"||'/'||(SELECT count(1) FROM tc90 a WHERE a.atb930={UNIT} AND a.aae00p IN ('6','5')"
         f" AND (a.atb90r='3' OR a.atb90r='5' OR (SUBSTR(a.aaa110,3,2)='99' AND INSTR(a.aac008,'80')>0))"
         f" AND NOT EXISTS (SELECT 1 FROM tc93 WHERE atc937='1' AND atc931={YM}::numeric"
         f" AND atb930={UNIT} AND atc900=a.atc900))")
rec("S1 夹具: X(atc90g='1'·atc9wc='10'·aae002 NULL·aaa803='0'·费率门全关)+tc93(atc937='1'·aae013='初始')"
    "+tj0b1(bba002=20·daa001=13)+tc07 三行(NULL/16/80·atb930 NULL 隔离 buiTuiHistory)+过滤器仍 0",
    fx == "1/1/1/3/1/1/1/0", f"夹具={fx}")

# ── R1-R4: 结算（修复面）───────────────────────────
st, r = proc("/proc/PKG_费用结算.PRC_费用结算", BODY)
print(f"  POST→HTTP {st} {json.dumps(r, ensure_ascii=False)[:220]}")
rec("R1 链路面: appCode=1（aae013='初始' ELSE 臂判别面纯净·全链走通）",
    st == 200 and isinstance(r, dict) and r.get("appCode") == 1,
    f"errMsg={r.get('errMsg') if isinstance(r, dict) else r}")
rec("R2 行完成面: atc93g='1'·aae114='1'·aae013='初始'（尾程大 UPDATE 写穿·ELSE 臂保持）",
    sql(f"SELECT (SELECT atc93g FROM tc93 WHERE atc930={A930})"
        f"||'/'||coalesce((SELECT aae114 FROM tc93 WHERE atc930={A930}),'~NULL~')"
        f"||'/'||coalesce((SELECT aae013 FROM tc93 WHERE atc930={A930}),'~NULL~')") == "1/1/初始")
w = row93(["atc93bd", "atc93bc", "atc93be", "atc93ba"])
rec("R3 A5 主判别 atc93bd: 修复=13.00（aae002 NULL→`?.let{..}==true`=false 门不进·征缴覆盖 :221 注入"
    "的 13.00 保留·旧端 substr NULL→UNKNOWN 同归宿/修前 null!='12' true 门进清 0.00）",
    w[0] == "13.00", f"bd={w[0]}（bc 掩蔽无关列={w[1]} 双态 0）")
rec("R4 A6 主判别 atc93be/ba: 修复=3.00/4.00（NULL 行 7/8 c072!=null false 跳·仅 '16' 行 3/4 累加"
    "·'80' 行 5/6 跳——3≠8/4≠18 反证 NULL 与 '80' 双跳·旧端同值/修前 10.00/12.00 NULL 误累加）",
    w[2] == "3.00" and w[3] == "4.00", f"be={w[2]} ba={w[3]}")

# ── F3: 12月翻转（门本体忠实面）─────────────────────
sql(f"UPDATE tc90 SET aae002='209912' WHERE atc900={X}")
st3, r3 = proc("/proc/PKG_费用结算.PRC_费用结算", BODY)
print(f"  F3 POST→HTTP {st3} {json.dumps(r3, ensure_ascii=False)[:160]}")
bd3 = sql(f"SELECT coalesce((SELECT round(atc93bd,2)::text FROM tc93 WHERE atc930={A930}),'~NULL~')")
rec("F3 翻转对照 aae002='209912': bd=13.00 双态同值（'12'!='12' false 门不进不清·:236 门本体忠实"
    "·病灶仅在 NULL 归宿）",
    st3 == 200 and isinstance(r3, dict) and r3.get("appCode") == 1 and bd3 == "13.00", f"bd={bd3}")

# ── S9 ─────────────────────────────────────────────
sql(f"DELETE FROM tj0b1 WHERE atc900={X} OR aac003='{NAME}'")
sql(f"DELETE FROM tc07 WHERE atc900={X} OR aac001={P} OR aac003='{NAME}'")
sql(f"DELETE FROM tc93 WHERE atb930={UNIT} AND atc931={YM}::numeric")
sql(f"DELETE FROM tc90 WHERE atc900={X}")
back = sql(f"SELECT (SELECT count(1) FROM tj0b1 WHERE atc900={X} OR aac003='{NAME}')"
           f"||'/'||(SELECT count(1) FROM tc07 WHERE atc900={X} OR aac003='{NAME}')"
           f"||'/'||(SELECT count(1) FROM tc93 WHERE atb930={UNIT})"
           f"||'/'||(SELECT count(1) FROM tc90 WHERE atb930={UNIT} OR aac001={P})"
           f"||'/'||(SELECT count(1) FROM tc93 WHERE aac001={P} OR aac002='{AAC002}')")
rec("S9 清场: tj0b1/tc07 全零/tc93@38044 回基线/tc90+人员域全零",
    back == f"0/0/{base93}/0/0", f"终态={back} 基线={base93}")

print(f"\n══ reg_m67 {RUN} 总结: {len(PASS)} 过 / {len(FAIL)} 挂 ══")
if FAIL:
    print("挂:", "; ".join(FAIL))
sys.exit(1 if FAIL else 0)
