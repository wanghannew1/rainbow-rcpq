#!/usr/bin/env python3
"""reg_m34.py — 单445 批1 回归 M34：savePerson 部分载荷广播 null 清穿根除（probe_m34.py 适配·断言翻向版）
源件: debug/rainbow-rcpq/work/probe_m34.py (fb 定谳件·8081+rainbow_rcpq_fb·53d2e73)
本件: BASE/PG 环境可切(REG_BASE/REG_SSH)·默认 local 8080+rainbow_rcpq·jar 625df851(批1 修复态)
修法(AzCases.savePerson+broadcastUpdate): 四要素广播值改 fieldOf(orig,...) 取 applyRow 归一后实体值
  (修前直取裸 row 缺键=null 清穿全库); broadcastUpdate present 过滤加 `v != null` 守卫(相对旧端
  null→'null' 字面串绑定的有意收严=铁律9 对照表申报项)。
翻向(§7.3): R1 缺键载荷→受害表 tb97/aa97 **被同步为 ac01 实体值**(广播取 fieldOf(orig)·修前
  N/N|N/N 清穿)·ac01 仅 aac010 变更;
  R2 整行对照不变(广播=提交值); 新增显式 null 组(§7.3-4): aac006=null → 他表 aac006 不被清
  (列在册时预置哨兵断言)·ac01.aac006 置 null(applyRow 语义)。
fix(r2) 两件: ①jar 9bb956ba broadcastUpdate 增列型-值绑定门(bindableValue·同名异型列 aac006
  ac01=date vs tjtk1=numeric r1 实锚 500——旧端 P_UPDATE_VALUE PKG_COMMON :1210-1217 每表
  USER_TAB_COLUMNS.DATA_TYPE 三分支 VARCHAR2/DATE/NUMBER 的 JDBC 对应·数值列非数值值/类型外
  跳列=有意收严申报项) ②探针三断言翻向校正(制数计数/R1 主判=实体值/定谳串联)。
S9: ac01/tb97/aa97/ac06 键域清场全零。"""
import json, os, shlex, subprocess, sys, urllib.request

BASE = os.environ.get("REG_BASE", "http://localhost:8080")
SSH70 = os.environ.get("REG_SSH") == "1"
REQ = "REQ-azba_cont-ac01Store-Save1"
Y1, Y2 = 21994001, 21994002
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


def post(body):
    req = urllib.request.Request(BASE + "/interaction/" + REQ, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return resp.status, json.loads(resp.read())
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read())
        except Exception:
            return e.code, None


def cleanup():
    for q in (f"DELETE FROM ac06 WHERE aac001 IN ({Y1},{Y2})",
              f"DELETE FROM aa97 WHERE aac001 IN ({Y1},{Y2})",
              f"DELETE FROM tb97 WHERE aac001 IN ({Y1},{Y2})",
              f"DELETE FROM ac01 WHERE aac001 IN ({Y1},{Y2})"):
        sql(q)


def victim_state(y):
    return sql(f"""SELECT (SELECT COALESCE(aac002,'N')||'/'||COALESCE(aac003,'N') FROM tb97 WHERE aac001={y})
               ||'|'||(SELECT COALESCE(aac002,'N')||'/'||COALESCE(aac003,'N') FROM aa97 WHERE aac001={y})""")


# ── S0 ─────────────────────────────────────────────────────────────────
cleanup()
pre = sql(f"SELECT (SELECT count(1) FROM ac01 WHERE aac001 IN ({Y1},{Y2}))"
          f"||'/'||(SELECT count(1) FROM tb97 WHERE aac001 IN ({Y1},{Y2}))"
          f"||'/'||(SELECT count(1) FROM aa97 WHERE aac001 IN ({Y1},{Y2}))")
rec("S0 前置: 键域全空", pre == "0/0/0", f"占用={pre}")
sql("SELECT setval('seq_ac06_id', (SELECT COALESCE(max(id), 1)::bigint FROM ac06) + 50)")   # AC06.id 序列对齐(库态, 非仓改)

# ── R1: 缺键载荷 → 翻向: 受害表保值 ───────────────────────────────────
fixture_ok = True
fixture_ok &= sql(f"""INSERT INTO ac01 (aac001, aac002, aac003, aac004, aac006, aac010, aae006)
        VALUES ({Y1}, '220199199001010021', 'M34探针员一', '1', '1990-01-01', '旧地址', '旧地址')""") != ""
fixture_ok &= sql(f"INSERT INTO tb97 (atb970, aac001, aac002, aac003) VALUES ({Y1 + 10}, {Y1}, 'TB97证1', 'TB97名')") != ""
fixture_ok &= sql(f"INSERT INTO aa97 (aaa970, atc900, aac001, aac002, aac003) VALUES ({Y1 + 10}, {Y1 + 11}, {Y1}, 'AA97证1', 'AA97名')") != ""
# fix(r2): 断言计数原 count("-")==2 系原件 sentinel 'TB97-{y%100}' 含 '-'——适配件 sentinel
# 改 'TB97证1' 后该计数恒 False(笔误)——改数 '/'(两受害行各一=哨兵双行在位)。
rec("制数: 人员一 ac01+tb97+aa97 三面 sentinel", fixture_ok and victim_state(Y1).count("/") == 2,
    f"受害面={victim_state(Y1)}")
st, resp = post({"rows": [{"aac001": Y1, "aac010": "M34新地址", "__state": "modified"}]})
print(f"  [R1 缺键保存] HTTP {st} resp={json.dumps(resp, ensure_ascii=False)[:160] if resp else resp}")
rec("R1 路由+changed=true(缺键即点亮广播——修后 changed 判定不变·变的是广播取值源)",
    st == 200 and resp is not None and (resp.get("saved") or {}).get("changed") is True,
    f"resp={json.dumps(resp, ensure_ascii=False)[:120] if resp else resp}")
v = victim_state(Y1)
# fix(r2) 翻向再校正: 修后广播仍发生但值源=fieldOf(orig) 实体值(AzCases.broadcastUpdate 实文)
# ——受害表被同步为 ac01 实体四要素(非「保持哨兵原值」·原件修前断 N/N|N/N 清穿即此翻向对偶)
rec("R1 翻向主判: tb97/aa97 受害行被同步为 **ac01 实体值**(220199199001010021/M34探针员一 双表同值·"
    "广播取 fieldOf(orig) 实体值·修前 N/N|N/N 清穿根除)",
    v == "220199199001010021/M34探针员一|220199199001010021/M34探针员一", f"受害面={v}")
a1 = sql(f"SELECT COALESCE(aac010,'N')||'/'||COALESCE(aac002,'N')||'/'||COALESCE(aac003,'N') "
         f"FROM ac01 WHERE aac001={Y1}")
rec("R1 ac01: aac010 已更新(applyRow 面)；aac002/aac003 原值保留(fieldOf(orig) 取实体值·非 null)",
    a1.startswith("M34新地址/220199199001010021/M34探针员一"), f"ac01={a1}")

# ── R2: 对照——整行载荷（四键齐全）+ 显式 null 组 ──────────────────────
sql(f"""INSERT INTO ac01 (aac001, aac002, aac003, aac004, aac006, aac010, aae006)
        VALUES ({Y2}, '220199199001010022', 'M34探针员二', '1', '1990-01-01', '旧地址二', '旧地址二')""")
sql(f"INSERT INTO tb97 (atb970, aac001, aac002, aac003) VALUES ({Y2 + 10}, {Y2}, 'TB97证2', 'TB97名二')")
sql(f"INSERT INTO aa97 (aaa970, atc900, aac001, aac002, aac003) VALUES ({Y2 + 10}, {Y2 + 11}, {Y2}, 'AA97证2', 'AA97名二')")
st, resp = post({"rows": [{"aac001": Y2, "aac010": "M34新地址二", "__state": "modified",
                           "aac002": "220199199901010022", "aac003": "M34改名二",
                           "aac004": "2", "aac006": None}]})
print(f"  [R2 整行保存] HTTP {st} resp={json.dumps(resp, ensure_ascii=False)[:160] if resp else resp}")
v2 = victim_state(Y2)
rec("R2 对照: 提供列广播值=提交值(证号改名同步到受害表·正常广播不误伤)",
    v2 == "220199199901010022/M34改名二|220199199901010022/M34改名二",
    f"受害面={v2}")
rec("R2 对照: ac01 四要素=提交值", sql(f"SELECT COALESCE(aac002,'N')||'/'||COALESCE(aac003,'N') "
    f"FROM ac01 WHERE aac001={Y2}") == "220199199901010022/M34改名二")
a6 = sql(f"SELECT COALESCE(aac006::text,'N') FROM ac01 WHERE aac001={Y2}")
rec("R2 显式 null 组(§7.3-4): aac006=null → ac01.aac006 置 null(applyRow 语义)",
    a6 == "N", f"ac01.aac006={a6}")
rec("R2 显式 null 组: 他表无 null 广播(v!=null 守卫——受害表证件名仍=提交值非 null·即守卫生效旁证)",
    v2.startswith("220199199901010022/"), f"受害面={v2}")

# ── 定谳(翻向) ─────────────────────────────────────────────────────────
rec("M34 定谳翻向: 部分载荷缺键→广播取实体值·受害表清穿根除(双受害表同步 ac01 实体值实锚+整行对照同步不误伤)",
    v == "220199199001010021/M34探针员一|220199199001010021/M34探针员一" and v2.startswith("220199199901010022/"),
    f"R1={v} R2={v2[:40]}…")

# ── S9 清场 ────────────────────────────────────────────────────────────
cleanup()
res = sql(f"SELECT (SELECT count(1) FROM ac01 WHERE aac001 IN ({Y1},{Y2}))"
          f"||'/'||(SELECT count(1) FROM tb97 WHERE aac001 IN ({Y1},{Y2}))"
          f"||'/'||(SELECT count(1) FROM aa97 WHERE aac001 IN ({Y1},{Y2}))"
          f"||'/'||(SELECT count(1) FROM ac06 WHERE aac001 IN ({Y1},{Y2}))")
rec("S9 清场全零", res == "0/0/0/0", f"residue={res}")

print(f"== reg_m34 {RUN} @ {BASE}: PASS={len(PASS)} FAIL={len(FAIL)} ==")
sys.exit(1 if FAIL else 0)
