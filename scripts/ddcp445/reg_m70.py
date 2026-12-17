#!/usr/bin/env python3
"""reg_m70.py — 单445 批2 回归 M70：补退明细换合同门三值坍缩两向修复（probe_m70.py 适配·判别翻向版）
源件: debug/rainbow-rcpq/work/probe_m70.py (fb 定谳件·8081+rainbow_rcpq_fb·9455de8)
本件: BASE/PG 环境可切(REG_BASE/REG_SSH)·默认 local 8080+rainbow_rcpq·jar 0cf17787(批2 修复态)
修法(TdSupplement :54): `s.str(..atb90r) != "3" && s.str(..aae003)!! < aae002`
  → `val r3=..; val e3=..; r3 != null && r3 != "3" && e3 != null && e3 < aae002`
  (旧端 pkg_all/PACKAGE_BODY_PKG_保险补退.sql :2940 裸谓词 NULL→UNKNOWN→不换合同照算
  ·INVALID+RCPQ_TEST VALID 双轨·work/pkg_保险补退.sql 7926 行版同行异文勿混引)。
翻向:
  face②(X2 atb90r='5'+aae003 NULL·现役 1,022 行形态) 修前 `!!` NPE→-1'生成补退信息出错'零行
    → 修复=appCode=1+'16' 行 1（不换·本合同 X2 出补退·atc900=X2·aaa001='1'·bba200=51.00）;
  face①(X3 atb90r NULL+活业兄弟 N3·休眠形态) 修前 null!='3' 恒真换 MAX 活业 N3·aaa001='2'
    → 修复=r3=null 门不进不换·aaa001='1'（X3 本合同基座=旧端 UNKNOWN 语义）·atc900=X3 不变。
  F1-1 链路/F1-3 金额(bba200=52.00)/F1-4 反面(N3 名下无 '16')不变。
  双产者定谳(r1 分诊考据·TdSupplementSb.kt :212-214 实文): detail() 流水线 sheBao→buCha·
    '16' 行实产者随 sheBao 离职未参保门分叉——门 `atb90r=='5' && nvl(aae003)<=结算月 &&
    atc90p∈('2',NULL)` 内含 TJ0A2 块(:225-249·bba200:=atj0a1 直取 :238): X2('5'+aae003 NULL)
    门开=sheBao 产(:21 入口 bjN=0 故 zRows 命中)·buCha 被其后水位(Bc.kt:16 入口重算=209901
    →其 zRows aae003>209901 空)挡死; X3(atb90r NULL)门关=sheBao 跳过·水位仍 0·
    buCha(:16 bjN=0·Bc.kt:30-49 bba200:=bba001+bba003)承接=52.00·fb/本地双端一致。
    实弹取证 work/m70_probe_row.py(X2 行指纹 bba001=51/bba200=0.00=sheBao 形)。
  夹具 atj0a1=bba001·atj0a2=baa001 使 sheBao 形(直取)与 buCha 形(累加)同值=判别与产者无关。
夹具: 单位 38043·P2(99003211·X2=209876211)/P3(99003221·X3=209876214+N3=209876215)均 copy 27897
  (标记全关惰性·aae00p='1' 过 MAX 活业子查询)+tj0a2 两行(@X2 bba001=51·@X3 bba001=52·aae002=
  aae003=209901 哨兵·aaezzz='1'·atj000='1'·atj0a1=bba001·atj0a2=baa001)。
  POST /proc/PKG_保险补退.PRC_保险补退明细
  {atc900, aae002:"209902", aae011:"jiaq"}。S9: tc07 双人员域/tj0a2/tc90 三合同全清验零。"""
import json, os, shlex, subprocess, sys, urllib.parse, urllib.request

BASE = os.environ.get("REG_BASE", "http://localhost:8080")
SSH70 = os.environ.get("REG_SSH") == "1"
UNIT, SRC, YM, JYM = 38043, 27897, 209901, "209902"
X2 = 209876211                    # face②: atb90r='5'+aae003 NULL
X3, N3 = 209876214, 209876215     # face①: atb90r NULL + 活业兄弟
P2, P3 = 99003211, 99003221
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


def row16(aac001):
    return sql(f"SELECT (SELECT count(1) FROM tc07 WHERE aac001={aac001} AND atc072='16' AND aae003={YM})"
               f"||'/'||coalesce((SELECT atc900::text FROM tc07 WHERE aac001={aac001}"
               f" AND atc072='16' AND aae003={YM} LIMIT 1),'-')"
               f"||'/'||coalesce((SELECT aaa001 FROM tc07 WHERE aac001={aac001}"
               f" AND atc072='16' AND aae003={YM} LIMIT 1),'-')"
               f"||'/'||coalesce((SELECT bba200::text FROM tc07 WHERE aac001={aac001}"
               f" AND atc072='16' AND aae003={YM} LIMIT 1),'-')").split("/")


# ── S0 ─────────────────────────────────────────────
pre = sql(f"SELECT (SELECT count(1) FROM tc90 WHERE aac001 IN ({P2},{P3}))"
          f"||'/'||(SELECT count(1) FROM tc07 WHERE aac001 IN ({P2},{P3}))"
          f"||'/'||(SELECT count(1) FROM tj0a2 WHERE atc900 IN ({X2},{X3}))"
          f"||'/'||(SELECT max(atc900) FROM tc90)"
          f"||'/'||(SELECT count(1) FROM tc90 WHERE atc900={SRC})"
          f"||'/'||(SELECT count(1) FROM v_tc90_qpkg WHERE atc900={SRC})"
          f"||'/'||(SELECT count(1) FROM sys_org_user_unit WHERE aae011='jiaq')"
          f"||'/'||(SELECT is_nullable FROM information_schema.columns"
          f" WHERE table_name='tc90' AND column_name='atb90r')"
          f"||'/'||(SELECT is_nullable FROM information_schema.columns"
          f" WHERE table_name='tc90' AND column_name='aae003')")
p = pre.split("/")
rec("S0 哨兵域: 双人员域零占用/tj0a2 空/max900 有余量/源行+视图+经办人/可空性前提",
    p[:3] == ["0", "0", "0"] and int(p[3]) < X2 and p[4:7] == ["1", "1", "1"]
    and p[7] == "YES" and p[8] == "YES",
    f"前置={pre}")

# ── 夹具 ───────────────────────────────────────────
copy_row("tc90", f"atc900={SRC}", {"atc900": str(X2), "aac001": str(P2),
         "aac002": "'220100199001010211'", "aac003": "'M70乙'", "atb90r": "'5'",
         "aae003": "NULL", "aae00p": "'1'", "aaa001": "'1'"})
copy_row("tc90", f"atc900={SRC}", {"atc900": str(X3), "aac001": str(P3),
         "aac002": "'220100199001010221'", "aac003": "'M70甲'", "atb90r": "NULL",
         "aae003": "'202501'", "aae00p": "'1'", "aaa001": "'1'"})
copy_row("tc90", f"atc900={SRC}", {"atc900": str(N3), "aac001": str(P3),
         "aac002": "'220100199001010221'", "aac003": "'M70甲'", "atb90r": "'3'",
         "aae003": "'202501'", "aae00p": "'1'", "aaa001": "'2'"})
sql(f"INSERT INTO tj0a2 (aae002, aae003, atc900, atj000, atb930, aaezzz, bba001, bba003, baa001, baa003,"
    f" atj0a1, atj0a2) "
    f"VALUES ({YM}, {YM}, {X2}, '1', {UNIT}, '1', 51.00, 0.00, 5.00, 0.00, 51.00, 5.00)")
sql(f"INSERT INTO tj0a2 (aae002, aae003, atc900, atj000, atb930, aaezzz, bba001, bba003, baa001, baa003,"
    f" atj0a1, atj0a2) "
    f"VALUES ({YM}, {YM}, {X3}, '1', {UNIT}, '1', 52.00, 0.00, 6.00, 0.00, 52.00, 6.00)")
fx = sql(f"SELECT (SELECT count(1) FROM tc90 WHERE atc900={X2} AND atb90r='5' AND aae003 IS NULL)"
         f"||'/'||(SELECT count(1) FROM tc90 WHERE atc900={X3} AND atb90r IS NULL AND aaa001='1')"
         f"||'/'||(SELECT count(1) FROM tc90 WHERE atc900={N3} AND atb90r='3' AND aaa001='2' AND aae00p='1')"
         f"||'/'||(SELECT count(1) FROM tj0a2 WHERE atc900 IN ({X2},{X3}) AND aaezzz='1')")
rec("S1 夹具: X2(乙·'5'+a3 NULL)/X3(甲·NULL+r 实值)+N3(甲·'3'+异 aaa001)+tj0a2 两行",
    fx == "1/1/1/2", f"夹具={fx}")

# ── face②：修复面（'5'+aae003 NULL·现役形态不换照算）──
st1, r1 = proc("/proc/PKG_保险补退.PRC_保险补退明细",
               {"atc900": str(X2), "aae002": JYM, "aae011": "jiaq"})
print(f"  F2 POST→HTTP {st1} {json.dumps(r1, ensure_ascii=False)[:200]}")
rec("F2-1 face② 主判别: appCode=1（修后 e3=null 短路不换不炸·旧端 UNKNOWN 不换照算同归宿/"
    "修前 `!!` NPE→-1'生成补退信息出错'整链失败）",
    st1 == 200 and isinstance(r1, dict) and r1.get("appCode") == 1,
    f"appCode={r1.get('appCode') if isinstance(r1, dict) else r1} errMsg={(r1.get('errMsg') or '')[:120] if isinstance(r1, dict) else ''}")
w2 = row16(P2)
rec("F2-2 face② 写入面: '16' 行 1·atc900=X2（不换·本合同出补退）·aaa001='1'·bba200=51.00（tj0a2@X2·"
    "实产者=sheBao 离职门内 TJ0A2 块 Sb.kt:213 门/:238 atj0a1 直取·夹具 atj0a1=bba001 双形同值）"
    "/修前 零行（NPE 在清场 DELETE 前）",
    w2 == ["1", str(X2), "1", "51.00"], f"P2 行={w2}")

# ── face①：修复面（atb90r NULL 休眠形态不换）─────────
st2, r2 = proc("/proc/PKG_保险补退.PRC_保险补退明细",
               {"atc900": str(X3), "aae002": JYM, "aae011": "jiaq"})
print(f"  F1 POST→HTTP {st2} {json.dumps(r2, ensure_ascii=False)[:200]}")
rec("F1-1 appCode=1（双态同值·链路通）",
    st2 == 200 and isinstance(r2, dict) and r2.get("appCode") == 1,
    f"errMsg={r2.get('errMsg') if isinstance(r2, dict) else r2}")
w3 = row16(P3)
rec("F1-2 face① 主判别: '16' 行模板身份列 aaa001='1'（修后 r3=null 门不进不换·X3 本合同基座=旧端"
    " UNKNOWN 语义/修前 '2'=null!='3' 恒真换 MAX 活业 N3）·atc900=X3",
    w3[0] == "1" and w3[1] == str(X3) and w3[2] == "1", f"P3 行={w3}")
rec("F1-3 金额面（双态同值）: bba200=52.00（tj0a2@X3·实产者=buCha 补差块 Bc.kt bba001+bba003"
    "·sheBao 离职门关跳过→水位 0=buCha 承接·fb/本地双端一致）", w3[3] == "52.00", f"bba200={w3[3]}")
n16 = sql(f"SELECT count(1) FROM tc07 WHERE aac001={P3} AND atc072='16' AND atc900={N3}")
rec("F1-4 反面: N3 名下无 '16' 源行产出（tj0a2 只挂 X3）", n16 == "0", f"N3名下16={n16}")

# ── S9 ─────────────────────────────────────────────
sql(f"DELETE FROM tc07 WHERE aac001 IN ({P2},{P3})")
sql(f"DELETE FROM tj0a2 WHERE atc900 IN ({X2},{X3})")
sql(f"DELETE FROM tc90 WHERE atc900 IN ({X2},{X3},{N3})")
back = sql(f"SELECT (SELECT count(1) FROM tc07 WHERE aac001 IN ({P2},{P3}))"
           f"||'/'||(SELECT count(1) FROM tj0a2 WHERE atc900 IN ({X2},{X3}))"
           f"||'/'||(SELECT count(1) FROM tc90 WHERE atc900 IN ({X2},{X3},{N3}))")
rec("S9 清场: tc07 双人员域/tj0a2/tc90 三合同全零", back == "0/0/0", f"终态={back}")

print(f"\n══ reg_m70 {RUN} 总结: {len(PASS)} 过 / {len(FAIL)} 挂 ══")
if FAIL:
    print("挂:", "; ".join(FAIL))
sys.exit(1 if FAIL else 0)
