#!/usr/bin/env python3
"""reg_m49.py — 单445 批2 回归 M49 站点3：TdSettleCalc.finalUpdate aae013 绑定 CASE Parse 死修复
（probe_m49.py 适配·判别翻向版）
源件: debug/rainbow-rcpq/work/probe_m49.py (fb 定谳件·8081+rainbow_rcpq_fb·9455de8)
本件: BASE/PG 环境可切(REG_BASE/REG_SSH)·默认 local 8080+rainbow_rcpq·jar 0cf17787(批2 修复态)
  (原探针 F1-2/F1-3 两面读本地 PG 服务端日志锚 Parse 错——修复面无 Parse 错且 ssh 模式不可达
  ·本件撤两面·修复面以行写入+尾程完成列实拍定谳)。
修法(TdSettleCalc :289-291 注释锚·:321 SQL·:355 绑定): 大 UPDATE
  `aae013=(CASE WHEN ? IS NULL THEN '正常核算' ELSE ? END)` 绑定 rec0["aae013"] 双参
  → SQL 退化 `aae013=?` + 绑定处 `rec0["aae013"] ?: "正常核算"` 应用侧并值
  (pgjdbc 对 NULL 绑定发 unspecified OID·CASE WHEN 臂无类型上下文→Parse
  "could not determine data type of parameter $63"; 旧端 PACKAGE_BODY_PKG_费用结算.sql
  :2341-2349 行内 CASE REC 程序内存求值 NULL 行正常写 '正常核算'——应用侧并值=载体等价)。
翻向: F1 aae013=NULL bug 面 → 修复面 appCode=1·aae013='正常核算'（WHEN 臂语义）·atc93g='1'
  ·atc93p='0'·aae114='1'（尾程大 UPDATE 全列落）·月域 1 行;
  F1 成功结算行 → F1 后**删行重制夹具**(aae013='初始')再走 F2（原探针 F1 语句级零写入无此步）;
  F2 非 NULL '初始' ELSE 臂保持·atc93g='1' 不变。
S9: tc93@38044 回基线/tc90@38044+人员域全清验零。"""
import json, os, shlex, subprocess, sys, urllib.parse, urllib.request

BASE = os.environ.get("REG_BASE", "http://localhost:8080")
SSH70 = os.environ.get("REG_SSH") == "1"
UNIT, SRC90, X4, A930 = 38044, 27897, 209876221, 90000100
P4, AAC002, NAME = 99003231, "220100199001010231", "M49探针"
YM = "209901"
BODY = {"atb930": str(UNIT), "atc931": YM, "atc937": "0", "atc932": YM, "aae011": "jiaq"}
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


def row93():
    return sql(f"SELECT coalesce((SELECT aae013 FROM tc93 WHERE atc930={A930}),'~NULL~')"
               f"||'/'||(SELECT atc93g FROM tc93 WHERE atc930={A930})"
               f"||'/'||(SELECT atc93p FROM tc93 WHERE atc930={A930})"
               f"||'/'||coalesce((SELECT aae114 FROM tc93 WHERE atc930={A930}),'~NULL~')")


def mk93(a13):
    copy_row("tc93", f"atc930={SRC93}", {
        "atc930": str(A930), "atc900": str(X4), "atb930": str(UNIT),
        "aac001": str(P4), "aac002": f"'{AAC002}'", "aac003": f"'{NAME}'",
        "atc931": YM, "atc937": "'0'", "aae013": a13, "aae214": "'0'",
        "atc93g": "'0'", "atc93x3": "0", "atc93k": "0", "atc93x": "0", "atc934": "0"})


# ── S0 ─────────────────────────────────────────────
SRC93 = sql("SELECT coalesce((SELECT min(atc930)::text FROM tc93 WHERE atb930=38043),'-')")
base93 = sql(f"SELECT count(1) FROM tc93 WHERE atb930={UNIT}")
pre = sql(f"SELECT (SELECT count(1) FROM tc90 WHERE aac001={P4} OR aac002='{AAC002}')"
          f"||'/'||(SELECT count(1) FROM tc93 WHERE aac001={P4} OR aac002='{AAC002}')"
          f"||'/'||(SELECT count(1) FROM tc90 WHERE atc900={X4})"
          f"||'/'||(SELECT count(1) FROM tc93 WHERE atc930={A930})"
          f"||'/'||(SELECT count(1) FROM tc93 WHERE atb930={UNIT} AND atc931={YM}::numeric)"
          f"||'/'||(SELECT count(1) FROM tb93 WHERE atb930={UNIT})"
          f"||'/'||(SELECT count(1) FROM ab01 WHERE aab001=(SELECT aab001 FROM tb93 WHERE atb930={UNIT}))"
          f"||'/'||(SELECT count(1) FROM sys_org_user_unit WHERE aae011='jiaq')"
          f"||'/'||(SELECT count(1) FROM tc90 a, tb91 b WHERE a.atc900=b.atb91z"
          f" AND (b.atb912='2' OR a.atb90r='2') AND a.atb930={UNIT})"
          f"||'/'||(SELECT count(1) FROM tc90 a WHERE a.atb930={UNIT} AND a.aae00p IN ('6','5')"
          f" AND (a.atb90r='3' OR a.atb90r='5' OR (SUBSTR(a.aaa110,3,2)='99' AND INSTR(a.aac008,'80')>0))"
          f" AND NOT EXISTS (SELECT 1 FROM tc93 WHERE atc937='0' AND atc931={YM}::numeric"
          f" AND atb930={UNIT} AND atc900=a.atc900))"
          f"||'/'||(SELECT count(1) FROM tc90 WHERE atc900={SRC90})")
p = pre.split("/")
rec("S0 哨兵域: 双人员域零占用/合同与 tc93 键零占用/月域空/单位在位/待审核守卫 0"
    "（ab01/经办人绑定/virtualAgency 过滤=环境面 informational·r1 实锚 local↔fb 异值不作判别）",
    p[:5] == ["0", "0", "0", "0", "0"] and p[5] == "1" and p[8] == "0",
    f"前置={pre} src93={SRC93} 基线tc93@{UNIT}={base93}")
rec("S0-2 复制源在位: src90=27897·src93=38044 单元内最小键", SRC93 not in ("-", ""),
    f"src93={SRC93} 环境面: ab01={p[6]} jiaq绑定={p[7]} 过滤器={p[9]}")

# ── 夹具 ───────────────────────────────────────────
copy_row("tc90", f"atc900={SRC90}", {
    "atc900": str(X4), "aac001": str(P4), "aac002": f"'{AAC002}'", "aac003": f"'{NAME}'",
    "atb930": str(UNIT), "aae00p": "'6'", "atc90g": "'0'", "atb90r": "'3'",
    "aaa100": "NULL", "aaa110": "NULL", "aaa130": "NULL",
    "aaa401": "'0'", "aaa402": "'0'", "aaa404": "'0'", "aaa407": "'0'",
    "atc90p": "NULL", "atc90pa": "NULL", "atc90pb": "NULL", "atc90w": "NULL",
    "atc90za": "NULL"})
mk93("NULL")
fx = sql(f"SELECT (SELECT count(1) FROM tc90 WHERE atc900={X4} AND aae00p='6' AND atb930={UNIT}"
         f" AND atb90r='3' AND aaa100 IS NULL AND aaa110 IS NULL)"
         f"||'/'||(SELECT count(1) FROM tc93 WHERE atc930={A930} AND atc931={YM}::numeric"
         f" AND atc937='0' AND aae013 IS NULL AND aae214='0' AND atc93g='0')"
         f"||'/'||(SELECT count(1) FROM tc90 a WHERE a.atb930={UNIT} AND a.aae00p IN ('6','5')"
         f" AND (a.atb90r='3' OR a.atb90r='5' OR (SUBSTR(a.aaa110,3,2)='99' AND INSTR(a.aac008,'80')>0))"
         f" AND NOT EXISTS (SELECT 1 FROM tc93 WHERE atc937='0' AND atc931={YM}::numeric"
         f" AND atb930={UNIT} AND atc900=a.atc900))")
rec("S1 夹具: X4(ae00p='6'·费率门全关·atb90r='3')+tc93(aae013 NULL·待结算态)"
    "（尾段 virtualAgency 过滤计数=环境面 informational·X4 本身被 tc93 EXISTS 项排除）",
    fx.startswith("1/1"), f"夹具={fx}")

# ── F1: 修复面 aae013=NULL → 全链走通·写 '正常核算' ──
st1, r1 = proc("/proc/PKG_费用结算.PRC_费用结算", BODY)
print(f"  F1 POST→HTTP {st1} {json.dumps(r1, ensure_ascii=False)[:260]}")
rec("F1 修复面主判别: appCode=1（修后绑定处 ?: 并值·NULL 行恢复旧端 :2341-2349 行内 CASE 语义"
    "/修前 Parse 死 could not determine data type of parameter $63→-1'费用结算程序出错'）",
    st1 == 200 and isinstance(r1, dict) and r1.get("appCode") == 1,
    f"errMsg={(r1.get('errMsg') or '')[:160] if isinstance(r1, dict) else ''}")
w = row93().split("/")
n93 = sql(f"SELECT count(1) FROM tc93 WHERE atc930={A930} AND atc931={YM}::numeric")
rec("F1-2 WHEN 臂语义面: aae013='正常核算'（绑定 ?: 臂·旧端行内 CASE 同值）/atc93g='1'·atc93p='0'"
    "·aae114='1'（尾程大 UPDATE 尾列全落）·本合同行恰 1（月域总行数随环境 residual 浮动=informational）",
    w == ["正常核算", "1", "0", "1"] and n93 == "1", f"行={row93()} 本合同行={n93}")

# ── F1→F2 重置（修复后 F1 已结算行·原探针 F1 零写入无此步）─────────
sql(f"DELETE FROM tc93 WHERE atc930={A930}")
mk93("'初始'")
rz = sql(f"SELECT (SELECT count(1) FROM tc93 WHERE atc930={A930} AND atc931={YM}::numeric"
         f" AND atc937='0' AND aae013='初始' AND atc93g='0')")
rec("F1R 重置: tc93 删行重制（aae013='初始'·待结算态原样）", rz == "1", f"重置={rz}")

# ── F2: 非 NULL '初始' → ELSE 臂保持·尾程完成 ─────────
st2, r2 = proc("/proc/PKG_费用结算.PRC_费用结算", BODY)
print(f"  F2 POST→HTTP {st2} {json.dumps(r2, ensure_ascii=False)[:200]}")
rec("F2-1 非 NULL 对照: appCode=1（'初始' 绑定 varchar OID 直通·双态同值）",
    st2 == 200 and isinstance(r2, dict) and r2.get("appCode") == 1,
    f"errMsg={(r2.get('errMsg') or '')[:160] if isinstance(r2, dict) else ''}")
w2 = row93().split("/")
rec("F2-2 ELSE 臂保持面: aae013='初始'（非 NULL 原值透传·行内语义忠实）/atc93g='1'·atc93p='0'·aae114='1'",
    w2 == ["初始", "1", "0", "1"], f"行={row93()}")

# ── S9 ─────────────────────────────────────────────
sql(f"DELETE FROM tc93 WHERE atb930={UNIT} AND atc931={YM}::numeric")
sql(f"DELETE FROM tc90 WHERE atc900={X4}")
back = sql(f"SELECT (SELECT count(1) FROM tc93 WHERE atb930={UNIT})"
           f"||'/'||(SELECT count(1) FROM tc90 WHERE atb930={UNIT} OR aac001={P4})"
           f"||'/'||(SELECT count(1) FROM tc93 WHERE aac001={P4} OR aac002='{AAC002}')")
rec("S9 清场: tc93@38044 回基线/tc90@38044+人员域全零/双人员域回零",
    back == f"{base93}/0/0", f"终态={back} 基线={base93}")

print(f"\n══ reg_m49 {RUN} 总结: {len(PASS)} 过 / {len(FAIL)} 挂 ══")
if FAIL:
    print("挂:", "; ".join(FAIL))
sys.exit(1 if FAIL else 0)
