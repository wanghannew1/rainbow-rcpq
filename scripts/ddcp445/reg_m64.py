#!/usr/bin/env python3
"""reg_m64.py — 单445 批2 回归 M64：biangengCandi pCol 守卫三值坍缩修复（probe_m64.py 适配·判别翻向版）
源件: debug/rainbow-rcpq/work/probe_m64.py (fb 定谳件·8081+rainbow_rcpq_fb·244b839)
本件: BASE/PG 环境可切(REG_BASE/REG_SSH)·默认 local 8080+rainbow_rcpq·jar 0cf17787(批2 修复态)
修法(Jishu6Cases.biangengCandi :277): `bgq[pCol] != "0"` → `val pv=s(bgq[pCol]); pv != null && pv != "0"`
  (旧端 pkg_all/PACKAGE_BODY_PKG_保险人员增减.sql :7084/:7102/:7120 裸谓词 NULL→UNKNOWN→放行
  ·修前 null!="0"→一律拒·work/pkg_保险人员增减.sql 9729 行版同行异文勿混引)。
翻向: F1 atc90p=NULL bug 面 → 修复面 appCode=1+newAtc900(放行全链=旧端 UNKNOWN 语义镜像):
  旧合同 atc90p 保持 NULL·atb90r='5'·aae003=202612·P 名下 2 行; 新合同 F3-3 同款七列面。
  F1 成功写库+发新合同 → **F1 后显式重置**(删新合同+还原 X 夹具原态)再走 F2/F3
  (原探针 F1 零写入无此步·修前 F2 rows==1 断言会被 F1 新合同污染);
  F2 '2' 拒绝/F3 '0' 放行 双态同值不变。seq_tc90_atc900 消耗 2 值(F1+F3)=1e7 域正常损耗。
相邻忠实站(本件顺带锚定·不作判别): :270 col40(`!= "1"` NULL→同拒=旧端显式 IS NULL OR 支同归宿)。
A1 backsign/cbsign 休眠面(tc90_yy fb 0 行)静态在档不作运行时。
S9: tc90@P 域(旧+新合同)全清验零。"""
import json, os, shlex, subprocess, sys, urllib.parse, urllib.request

BASE = os.environ.get("REG_BASE", "http://localhost:8080")
SSH70 = os.environ.get("REG_SSH") == "1"
UNIT, SRC90, X = 38044, 27897, 209876251
P, AAC002, NAME = 99003301, "220100199001010301", "M64探针"
TGT = "110000000000"          # aa12 北京市（真实字典行·label=北京市）
YMNOW = "202612"              # 真实当月（结算守卫面）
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


def rowx(k=""):
    return sql(f"SELECT coalesce((SELECT atc90p FROM tc90 WHERE atc900={X}),'~NULL~')||'|'"
               f"||coalesce((SELECT atb90r::text FROM tc90 WHERE atc900={X}),'~NULL~')||'|'"
               f"||coalesce((SELECT aae003::text FROM tc90 WHERE atc900={X}),'~NULL~')||'|'"
               f"||(SELECT count(1) FROM tc90 WHERE aac001={P}){k}").split("|")


def newrow(newx):
    return sql(f"SELECT coalesce((SELECT aaa100 FROM tc90 WHERE atc900={newx}),'~NULL~')||'|'"
               f"||coalesce((SELECT aaa101 FROM tc90 WHERE atc900={newx}),'~NULL~')||'|'"
               f"||coalesce((SELECT atc90p FROM tc90 WHERE atc900={newx}),'~NULL~')||'|'"
               f"||coalesce((SELECT aaa208::text FROM tc90 WHERE atc900={newx}),'~NULL~')||'|'"
               f"||coalesce((SELECT aaa201::text FROM tc90 WHERE atc900={newx}),'~NULL~')||'|'"
               f"||coalesce((SELECT aaa203::text FROM tc90 WHERE atc900={newx}),'~NULL~')||'|'"
               f"||coalesce((SELECT atb90r FROM tc90 WHERE atc900={newx}),'~NULL~')||'|'"
               f"||coalesce((SELECT aac001::text FROM tc90 WHERE atc900={newx}),'~NULL~')").split("|")


NEWFACE = ("F3-3 同款新合同面: aaa100=北京市/aaa101=北京市·atc90p NULL·aaa208 NULL·"
           "aaa201=aaa203=202612·atb90r='3'（源 BGH:=BGQ 在 ATB90R='5' 赋值前·保持源值）·aac001=P")
NEWEXP = [TGT, "北京市", "~NULL~", "~NULL~", YMNOW, YMNOW, "3", str(P)]

# ── S0 ─────────────────────────────────────────────
pre = sql(f"SELECT (SELECT count(1) FROM tc90 WHERE aac001={P} OR aac002='{AAC002}' OR atc900={X})"
          f"||'/'||(SELECT count(1) FROM aa12 WHERE id='{TGT}')"
          f"||'/'||(SELECT count(1) FROM tc93 WHERE atb930={UNIT} AND atc931={YMNOW}::numeric)"
          f"||'/'||(SELECT count(1) FROM tc90 WHERE atc900={SRC90})")
rec("S0 哨兵域: 人员/合同零占用·aa12 北京市在位·真实当月 tc93@38044 零·源行在位",
    pre == "0/1/0/1", f"前置={pre}")

# ── 夹具 ───────────────────────────────────────────
copy_row("tc90", f"atc900={SRC90}", {
    "atc900": str(X), "aac001": str(P), "aac002": f"'{AAC002}'", "aac003": f"'{NAME}'",
    "atb930": str(UNIT), "aaa401": "'1'", "atc90p": "NULL", "aaa100": "NULL",
    "atc90pa": "NULL", "atc90w": "NULL", "aaa204": "NULL", "aaa209": "NULL",
    "aaa604": "NULL", "aaa609": "NULL", "aaa504": "NULL", "aaa509": "NULL"})
fx = sql(f"SELECT (SELECT count(1) FROM tc90 WHERE atc900={X} AND aac001={P} AND atb930={UNIT}"
         f" AND aaa401='1' AND atc90p IS NULL AND aaa100 IS NULL AND atc90pa IS NULL AND atc90w IS NULL)"
         f"||'/'||(SELECT count(1) FROM tc90 WHERE aac001={P})")
rec("S1 夹具: X(aaa401='1' 过 col40·atc90p=NULL·aaa100=NULL 属地必异·跨险种状态列 NULL)",
    fx == "1/1", f"夹具={fx}")
r0 = rowx()
rec("S1-2 夹具基线记录: atb90r/aae003 原值在案（F1→F2 重置对照）", r0[1] == "3",
    f"pre: atc90p={r0[0]} atb90r={r0[1]} aae003={r0[2]} rows={r0[3]}")

# ── F1: 修复面 atc90p=NULL → 放行全链（旧端 UNKNOWN 语义镜像）───────
st1, r1 = proc("/proc/PKG_保险人员增减.PRC_变更参保地",
               {"atc900": str(X), "xz": "1", "aaa020": TGT})
print(f"  F1 POST→HTTP {st1} {json.dumps(r1, ensure_ascii=False)[:200]}")
ok1 = st1 == 200 and isinstance(r1, dict) and r1.get("appCode") == 1
newX1 = str(r1.get("newAtc900") or "") if ok1 else ""
rec("F1 修复面主判别: appCode=1+newAtc900（修后 NULL 守卫跳过=放行全链·旧端 UNKNOWN 不进 THEN 同归宿/"
    "修前 null!='0' 恒真拒'该员工社保未参保成功'）",
    ok1 and newX1 != "", f"newAtc900={newX1}")
w1 = rowx()
rec("F1-2 旧合同写入面: atc90p NULL（本线不动）·atb90r='5'·aae003=202612（退役+当月戳）·P 名下 2 行",
    w1[0] == "~NULL~" and w1[1] == "5" and w1[2] == YMNOW and w1[3] == "2", f"行={w1}")
rec("F1-3 " + NEWFACE, newX1 != "" and newrow(newX1) == NEWEXP, f"新行={newrow(newX1) if newX1 else '-'}")

# ── F1→F2 重置（修复后 F1 全链写库·原探针 F1 零写入无此步）─────────
a3reset = "NULL" if r0[2] == "~NULL~" else f"'{r0[2]}'"
a3ck = "aae003 IS NULL" if a3reset == "NULL" else f"aae003={a3reset}"
sql(f"DELETE FROM tc90 WHERE atc900={newX1}")
sql(f"UPDATE tc90 SET atb90r='3', aae003={a3reset}, atc90p='2' WHERE atc900={X}")
rz = sql(f"SELECT (SELECT count(1) FROM tc90 WHERE atc900={newX1})"
         f"||'/'||(SELECT count(1) FROM tc90 WHERE atc900={X} AND atb90r='3' AND atc90p='2' AND {a3ck})"
         f"||'/'||(SELECT count(1) FROM tc90 WHERE aac001={P})")
rec("F1R 重置: F1 新合同已删(0)·X 还原夹具原态(atb90r='3'·aae003 原值·atc90p='2' 预置 F2)(1)·P 名下 1 行(1)",
    rz == "0/1/1", f"重置={rz}")

# ── F2: '2' 对照（守卫本体忠实）────────────────────
st2, r2 = proc("/proc/PKG_保险人员增减.PRC_变更参保地", {"atc900": str(X), "xz": "1", "aaa020": TGT})
em2 = (r2.get("errMsg") or "") if isinstance(r2, dict) else ""
w2 = rowx()
rec("F2 '2' 对照: appCode=-1 同文案 双态同值（'2'!='0' 双端皆真·守卫本体忠实）",
    st2 == 200 and isinstance(r2, dict) and r2.get("appCode") == -1
    and "该员工社保未参保成功" in em2 and w2[3] == "1", f"errMsg={em2} rows={w2[3]}")

# ── F3: '0' 翻转（全链放行·与 F1 同链不同态）─────────
sql(f"UPDATE tc90 SET atc90p='0' WHERE atc900={X}")
st3, r3 = proc("/proc/PKG_保险人员增减.PRC_变更参保地", {"atc900": str(X), "xz": "1", "aaa020": TGT})
print(f"  F3 POST→HTTP {st3} {json.dumps(r3, ensure_ascii=False)[:200]}")
ok3 = st3 == 200 and isinstance(r3, dict) and r3.get("appCode") == 1
newX = str(r3.get("newAtc900") or "") if ok3 else ""
rec("F3 翻转主判别: appCode=1+newAtc900（'0' 全链放行·双态同值不变）",
    ok3 and newX != "", f"newAtc900={newX}")
w3 = rowx()
rec("F3-2 旧合同面: atc90p='0'（本线不动）·atb90r='5'·aae003=202612（退役+当月戳）",
    w3[0] == "0" and w3[1] == "5" and w3[2] == YMNOW, f"行={w3}")
rec("F3-3 " + NEWFACE, newX != "" and newrow(newX) == NEWEXP, f"新行={newrow(newX) if newX else '-'}")

# ── S9 ─────────────────────────────────────────────
sql(f"DELETE FROM tc90 WHERE aac001={P}")
back = sql(f"SELECT (SELECT count(1) FROM tc90 WHERE aac001={P} OR aac002='{AAC002}' OR atc900={X}"
           f" OR aac003='{NAME}')||'/'||(SELECT count(1) FROM tc93 WHERE atb930={UNIT} AND atc931={YMNOW}::numeric)")
rec("S9 清场: tc90 人员域（旧+新合同）全零/tc93 真实当月仍零（seq_tc90_atc900 消耗 2 值=1e7 域正常损耗）",
    back == "0/0", f"终态={back}")

print(f"\n══ reg_m64 {RUN} 总结: {len(PASS)} 过 / {len(FAIL)} 挂 ══")
if FAIL:
    print("挂:", "; ".join(FAIL))
sys.exit(1 if FAIL else 0)
