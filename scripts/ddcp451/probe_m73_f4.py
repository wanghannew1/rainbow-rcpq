#!/usr/bin/env python3
"""probe_m73_f4.py — M73 修后翻向定谳（主库 8080+rainbow_rcpq·复制 probe_m58 fb 私靶改造）
M73: BbfCalc 已缴检查 month(String "209811" 形)绑 numeric 列（站1 社保 :222 tc93.atc931/
站2 公积金 :298 同构/站5 insAc10 第4实参 ac10.atc932）——pgjdbc varchar OID 必炸
'operator does not exist: numeric = character varying'；站5 原被 insAc10 内 catch(e){false}
静默吞=lb='2' 每月假 DUP→补发金额清零（比炸更毒·修前被 :222 先行炸掩盖）。修=month.toLong()
数值绑定（BC-09 :130 ym.toBigDecimal() 同款手法·谓词语义零变·TO_CHAR 内联等效）。
腿（判别值翻向=修前 HTTP 500 → 修后 200）:
  F1 aae00p=NULL 整门 skip 回归（M73 零触 :127 整门·skip=true 不变）
  F2 '3' 对照 skip=true 双态同（非空非 1/5/7 两端一致）
  F3 '1'+aaa401='0' ks-null 镜像: skip=false·ac10 '9' 行被 DELETE（:130 整门后·ys=0）
  F4 '1'+aaa401='1' 翻向主判别: ks1=2098-11→社保 WHILE 首月→:222 已缴检查 toLong 绑定
      →HTTP 200·skip=false·ys>0·bf 非空（修前 :222 varchar OID 500）
  F4-2 站5 insAc10 走通面: ac10 aac101='1' 补发行 ≥1（每月 insAc10 第4实参 month.toLong()
      →ac10.atc932 numeric 正常 INSERT·修前被 catch{false} 吞=假 DUP 零写入）
  F5 lb='1' 行为零变: 200·skip=false·ac10 计数不变（lb='1' 不进 :222 paid 门/
      :130 DELETE/insAc10 皆 lb='2' 专属——档 §7.3 对照腿）
  站2 公积金 :298 无运行时腿: ks3 仅 lb='1' 臂派生(BbfCalc.kt:164)·paid 门仅 lb='2'
      进入(:298)——两路皆不可达=死臂定谳，修=绑定正确性备险（回执族扫处置表申报）。
S9: ac10/tc90 人员域全清验零（自造夹具自清·seq_ac10_id 消耗=序列正常损耗）。
跑法: python3 -I scripts/ddcp451/probe_m73_f4.py <run-tag>  (REG_BASE=…REG_SSH=1 切 .70·
  441 REG_BASE/REG_SSH 双切恒行同款)。"""
import json, os, shlex, subprocess, sys, urllib.parse, urllib.request

BASE = os.environ.get("REG_BASE", "http://localhost:8080")
SSH70 = os.environ.get("REG_SSH") == "1"
UNIT, SRC90, X = 38044, 27897, 209876261
P, AAC002, NAME = 99003311, "220100199001010311", "M73探针"
YM = "209901"
RUN = sys.argv[1] if len(sys.argv) > 1 else "m73-r1"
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


def ac10state():
    return sql(f"SELECT (SELECT count(1) FROM ac10 WHERE aac001={P})||'|'"
               f"||(SELECT count(1) FROM ac10 WHERE aac001={P} AND aac101='9')||'|'"
               f"||(SELECT count(1) FROM ac10 WHERE aac001={P} AND aac101='1')").split("|")


def asnum(v):
    try:
        return int(float(v))
    except (TypeError, ValueError):
        return None


# ── S0 ─────────────────────────────────────────────
pre = sql(f"SELECT (SELECT count(1) FROM tc90 WHERE aac001={P} OR aac002='{AAC002}' OR atc900={X}"
          f" OR aac003='{NAME}')||'/'||(SELECT count(1) FROM ac10 WHERE aac001={P})"
          f"||'/'||(SELECT count(1) FROM tc90 WHERE atc900={SRC90})"
          f"||'/'||(SELECT count(1) FROM tb93 WHERE atb930={UNIT})")
rec("S0 哨兵域: 人员/合同/ac10 域零占用·源行+结算单元在位", pre == "0/0/1/1", f"前置={pre}")

# ── 夹具 ───────────────────────────────────────────
copy_row("tc90", f"atc900={SRC90}", {
    "atc900": str(X), "aac001": str(P), "aac002": f"'{AAC002}'", "aac003": f"'{NAME}'",
    "atb930": str(UNIT), "aae00p": "NULL", "aae002": YM, "aaa401": "'1'",
    "aaa402": "'0'", "aaa404": "'0'", "aaa407": "'0'", "aaa201": "209811",
    "atc9wc": "NULL", "atc90p": "NULL", "atc90pa": "NULL", "atc90w": "NULL",
    "aaa100": "NULL", "aaa110": "NULL", "aaa130": "NULL", "aac008": "'900000'"})
sql(f"INSERT INTO ac10 (id, aac001, atc900, aae002, aac101) "
    f"VALUES (nextval('seq_ac10_id'), {P}, {X}, {YM}::numeric, '9')")
fx = sql(f"SELECT (SELECT count(1) FROM tc90 WHERE atc900={X} AND aae00p IS NULL AND aaa401='1'"
         f" AND aae002={YM}::numeric AND aaa201=209811 AND atc9wc IS NULL AND atb930={UNIT})"
         f"||'/'||(SELECT count(1) FROM ac10 WHERE aac001={P} AND aac101='9')")
rec("S1 夹具: X(aae00p NULL·aaa401='1'·aae002=209901·aaa201=209811 短循环臂)+ac10 '9' 标记行",
    fx == "1/1", f"夹具={fx}")

# ── F1: aae00p=NULL 整门 skip 回归（M73 零触 :127）──
st1, r1 = proc("/proc/PKG_保险补退.PRC_保险当月补缴", {"atc900": str(X), "aae002": YM, "lb": "2"})
print(f"  F1 POST→HTTP {st1} {json.dumps(r1, ensure_ascii=False)[:200]}")
rec("F1 NULL 整门回归: appCode=1·skip=true·ys=0（M73 修:222 绑定零触 :127 整门语义）",
    st1 == 200 and isinstance(r1, dict) and r1.get("appCode") == 1 and r1.get("skip") is True
    and asnum(r1.get("ys")) == 0, f"skip={r1.get('skip')} ys={r1.get('ys')}")

# ── F2: '3' 对照（非空非 1/5/7 skip 忠实）─────────
sql(f"UPDATE tc90 SET aae00p='3' WHERE atc900={X}")
st2, r2 = proc("/proc/PKG_保险补退.PRC_保险当月补缴", {"atc900": str(X), "aae002": YM, "lb": "2"})
rec("F2 '3' 对照: skip=true 双态同（非空非 1/5/7 两端一致 skip）",
    st2 == 200 and isinstance(r2, dict) and r2.get("skip") is True, f"skip={r2.get('skip')}")

# ── F3: '1'+aaa401='0' ks-null 镜像（:222 不可达·链跑完）──
sql(f"UPDATE tc90 SET aae00p='1', aaa401='0' WHERE atc900={X}")
st3, r3 = proc("/proc/PKG_保险补退.PRC_保险当月补缴", {"atc900": str(X), "aae002": YM, "lb": "2"})
print(f"  F3 POST→HTTP {st3} {json.dumps(r3, ensure_ascii=False)[:200]}")
a3 = ac10state()
rec("F3 ks-null 镜像: appCode=1·skip=false·ys=0（ks 全 null→WHILE 不进·:222 不可达）",
    st3 == 200 and isinstance(r3, dict) and r3.get("appCode") == 1 and r3.get("skip") is False
    and asnum(r3.get("ys")) == 0, f"skip={r3.get('skip')} ys={r3.get('ys')}")
rec("F3-2 AC10 清理面: '9' 标记行被 DELETE（:130 lb='2' 整门后执行）",
    a3 == ["0", "0", "0"], f"ac10@P: 总={a3[0]} '9'标记={a3[1]} '1'补发={a3[2]}")

# ── F4: 翻向主判别（修前 :222 varchar OID 500 → 修后 200）──
sql(f"UPDATE tc90 SET aaa401='1' WHERE atc900={X}")
st4, r4 = proc("/proc/PKG_保险补退.PRC_保险当月补缴", {"atc900": str(X), "aae002": YM, "lb": "2"})
print(f"  F4 POST→HTTP {st4} {json.dumps(r4, ensure_ascii=False)[:200]}")
ys4 = asnum(r4.get("ys")) if isinstance(r4, dict) else None
amt4 = sum(asnum(r4.get(k)) or 0 for k in ("aaa301", "aaa302", "aaa304", "aaa305")) \
    if isinstance(r4, dict) else 0
rec("F4 M73 翻向主判别: ks1=2098-11→社保 WHILE 首月→:222 已缴检查 month.toLong() 绑 tc93.atc931"
    "(numeric)→HTTP 200·skip=false·ys>0+顶层金额非零（bf 平铺顶层 BbfProc.handle:343-347·"
    "修前 varchar OID 'operator does not exist' 500）",
    st4 == 200 and isinstance(r4, dict) and r4.get("skip") is False
    and ys4 is not None and ys4 > 0 and amt4 != 0, f"skip={r4.get('skip')} ys={ys4} 金额合计={amt4}")
a4 = sql(f"SELECT count(1) FROM ac10 WHERE aac001={P} AND aac101='1'")
rec("F4-2 站5 insAc10 走通面: ac10 aac101='1' 补发行 ≥1（每月 insAc10 第4实参 month.toLong()"
    "→ac10.atc932 numeric 正常 INSERT·修前被 catch(e){false} 静默吞=假 DUP 补发金额清零）",
    asnum(a4) is not None and asnum(a4) >= 1, f"ac10 '1' 行={a4}")

# ── F5: lb='1' 行为零变（不进 :222 paid 门/:130/insAc10）──
a4b = ac10state()
st5, r5 = proc("/proc/PKG_保险补退.PRC_保险当月补缴", {"atc900": str(X), "aae002": YM, "lb": "1"})
a5 = ac10state()
rec("F5 lb='1' 行为零变: HTTP 200·skip=false·ac10 计数前后不变（ks1 仅 lb='1' 走 :147 门"
    "aaa203 派生→本夹具 aaa203 缺→WHILE 不进·:130 DELETE/insAc10 皆 lb='2' 专属）",
    st5 == 200 and isinstance(r5, dict) and r5.get("skip") is False and a4b == a5,
    f"skip={r5.get('skip')} ac10 前={'/'.join(a4b)} 后={'/'.join(a5)}")

# ── S9 ─────────────────────────────────────────────
sql(f"DELETE FROM ac10 WHERE aac001={P}")
sql(f"DELETE FROM tc90 WHERE atc900={X}")
back = sql(f"SELECT (SELECT count(1) FROM ac10 WHERE aac001={P})||'/'"
           f"||(SELECT count(1) FROM tc90 WHERE atc900={X} OR aac001={P} OR aac002='{AAC002}' OR aac003='{NAME}')")
rec("S9 清场: ac10/tc90 人员域全零（seq_ac10_id 消耗 4+ 值=序列正常损耗·自造夹具自清）",
    back == "0/0", f"终态={back}")

print(f"\n══ {RUN} 总结: {len(PASS)} 过 / {len(FAIL)} 挂 ══")
if FAIL:
    print("挂:", "; ".join(FAIL))
sys.exit(1 if FAIL else 0)
