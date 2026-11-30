#!/usr/bin/env python3
"""e2e_bc62_settle.py — 结算域 十三件 新旧同判 (桥单 20261130-060 B6-2 下半)。
对象: PKG_费用结算 六件(批量不予补退/单笔重新结算/生成可结算单元/更新工资发放年月/险金计算器/
  增加历史合同) + PKG_RCPQ_FZ 三件(PASS_JS/CONFIRM_TJ02/CREATE_CS) + 死过程二件
  (CHANGE_BASE/GENERATE_TFMX no-op 面) + PKG_财务 两件(生成工资/单笔生成工资) +
  PKG_RCPQ_FZ_新结算.PRC_SALARYCOMPUTE(恒 -1 怪癖: 无圈定 AA93 税带三档集重叠→ORA-01422 直爆)。
夹具: 与旧侧探针 SupSettle2Old 逐字同源(tb93@20990872/tb90@20990852/ab01@20990868;
  人 A=工资探针员 20990983/B; tc90 双合同 20990882(IC0001,bbb001空)+20990883(CC0001);
  tc93 结算行 20990091@209901(未确认)+确认行 20990092/20990093@209902+新结算行 20990094@209903;
  tj02 汇总(atc930=0)+明细(atc930=20990091); tc07 三行(UK: aae003+atc072+datasource+atc900);
  tc07_bp 20990971 未匹配行/tb96 20990951/tb93_cbj id=20990992/ac10 20990981/
  tc8u_cs 差值池 20990991/tc31 调整 20990995)。
判据: 旧侧基线 scripts/db/work/bc62_settle_old.txt 逐值同判; 豁免列=序列配号(atc8m0/atc8u0/
  ac01.aac001/tc8u_cs.id/seq)+时间列(aae236)+经办人字段(aae211/aae011 旧=yangww 新=jiaq)。
用法: python3 scripts/e2e_bc62_settle.py
"""
import json
import subprocess
import sys
import urllib.request

PG = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
BASE = "http://localhost:8080"
USER = "jiaq"

PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(("✅" if ok else "❌"), name, ("— " + detail if detail else ""))


def sql(q):
    r = subprocess.run(["psql", PG, "-tAc", q], capture_output=True, text=True)
    if r.returncode != 0:
        print("SQL-ERR:", q[:70], r.stderr.strip().splitlines()[:1])
    return (r.stdout or "").strip()


def one(q):
    v = sql(q)
    return None if v == "" else v


def dec(v):
    from decimal import Decimal as D
    if v is None:
        return None
    try:
        d = D(str(v)).normalize()
        return str(d.quantize(1)) if d == d.to_integral_value() else str(d)
    except Exception:
        return str(v)


def norm(row):
    return '|'.join(dec(x) if x and x.replace('-', '').replace('.', '').isdigit() else (x or '') for x in row.split('|'))


def normlines(txt):
    return '\n'.join(norm(ln) for ln in txt.split('\n')) if txt else txt


def proc(name, body):
    b = json.dumps(body).encode()
    from urllib.parse import quote
    req = urllib.request.Request(f"{BASE}/proc/{quote(name, safe='')}", data=b,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())


KEYS93T = ["20990872"]
KEYS90 = ["20990852"]
KEYS90T = ["20990882", "20990883", "20990885"]
KEYS93 = ["20990091", "20990092", "20990093", "20990094"]


def preflight():
    bad = []
    for t, col, ks in [("tb93", "atb930", KEYS93T), ("tb90", "atb900", KEYS90),
                       ("tc90", "atc900", KEYS90T), ("tc93", "atc930", KEYS93),
                       ("ac01", "aac001", ["20990983", "20990984"]),
                       ("tj02", "atb930", KEYS93T), ("tc07", "atc070", ["20990961", "20990962", "20990963"]),
                       ("tc07_bp", "id", ["20990971"]), ("tb96", "atb960", ["20990951"]),
                       ("tb93_cbj", "id", ["20990992"]), ("ac10", "id", ["20990981"]),
                       ("tc8u_cs", "atb930", KEYS93T), ("tc31", "atc310", ["20990995"]),
                       ("tc8m", "atb930", KEYS93T), ("tc01", "atb930", KEYS93T),
                       ("tc8u", "atb930", KEYS93T)]:
        lst = ",".join(f"'{k}'" for k in ks)
        n = one(f"SELECT count(*) FROM {t} WHERE {col}::text IN ({lst})")
        if n != "0":
            bad.append(f"{t}={n}")
    # ac01 by id2 (历史补退员)
    n = one("SELECT count(*) FROM ac01 WHERE aac002='22018319990101997'")
    if n != "0":
        bad.append(f"ac01_hist={n}")
    return bad


def cleanup():
    sql("DELETE FROM tc8umx WHERE atc8u0::text IN (SELECT atc8u0::text FROM tc8u WHERE atb930::text IN ('20990872'))")
    for t, col, ks in [("tc8u", "atb930", KEYS93T), ("tc8m", "atb930", KEYS93T),
                       ("tc01", "atb930", KEYS93T), ("tc8u_cs", "atb930", KEYS93T),
                       ("tj02_cs", "atb930", KEYS93T), ("tc93", "atc930", KEYS93),
                       ("tc90", "atc900", KEYS90T),
                       ("tc07", "atc070", ["20990961", "20990962", "20990963"]),
                       ("tc07_bp", "id", ["20990971"]), ("tb96", "atb960", ["20990951"]),
                       ("tb93_cbj", "id", ["20990992"]), ("ac10", "id", ["20990981"]),
                       ("tc31", "atc310", ["20990995"]), ("tb90", "atb900", KEYS90),
                       ("tb93", "atb930", KEYS93T), ("ab01", "aab001", ["20990868"]),
                       ("ac01", "aac001", ["20990983", "20990984"]),
                       ("tj02", "atb930", KEYS93T)]:
        lst = ",".join(f"'{k}'" for k in ks)
        sql(f"DELETE FROM {t} WHERE {col}::text IN ({lst})")
    sql("DELETE FROM ac01 WHERE aac002='22018319990101997'")
    # 历史补退 tc90 (aae013 标记)
    sql("DELETE FROM tc90 WHERE aae013='因为工资补退增加的历史数据' AND atb930::text='20990872'")


def fixtures():
    sql("INSERT INTO tb93 (atb930, atb900, atb931, aab001, atb90y, atb93u) VALUES (20990872, 20990852, '结算探针单元', 20990868, '1', 5)")
    sql("INSERT INTO ab01 (aab001, aaa030, aaa031, aab004) VALUES (20990868, 999001, '结算探针户头', '探针单位')")
    sql("INSERT INTO tb90 (atb900, atb90r, aae100, aab001, atb90a, atb90b) VALUES (20990852, '3', '1', 20990868, 50, 20)")
    sql("INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20990983, '22018319990101995', '工资探针员')")
    sql("INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20990984, '22018319990101999', '工资探针员B')")
    sql("INSERT INTO tc90 (atc900, atb900, atb90r, atc90r, atb930, aac001, aac003, aac002, aae00p, aae002, atc90za, atb90a, atb90b, aaa407, aab001, aab004, atc90g, aac008, aaa110, bbb002, atc908, aab004_1) "
        "VALUES (20990882, 20990852, '3', '3', 20990872, 20990983, '工资探针员', '22018319990101995', '1', 209901, '0', 50, 20, '0', 20990868, '探针单位', '1', '01', '22010299', 'IC0001', '01', '探针单位')")
    sql("INSERT INTO tc90 (atc900, atb900, atb90r, atc90r, atb930, aac001, aac003, aac002, aae00p, aae002, atc90za, atb90a, atb90b, aaa407, aab001, aab004, atc90g, aac008, aaa110, bbb002, bbb001, atc908, aab004_1) "
        "VALUES (20990883, 20990852, '3', '3', 20990872, 20990983, '工资探针员', '22018319990101995', '1', 209901, '0', 50, 20, '0', 20990868, '探针单位', '1', '01', '22010299', 'CC0001', 'CC0001', '01', '探针单位')")
    # 结算行 20990091(未确认)
    sql("INSERT INTO tc93 (atc930, atc900, atb900, atb930, atb931, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, "
        "atc93aa, atc936, atc93ab, atc9p3, atc93d, atc93c, atc93s, atc93ac, atc93ad, atc93e, atc93m, atb90a, bba200, baa200, bba300, baa300, "
        "atc93ba, atc93bb, atc93bc, atc93bd, atc93be, atc93bg, baa001, baa002, baa003, caa001, caa002, atb90t, bba001, bba002, bba003, bba004, bba005, "
        "aaa301, aaa302, aaa303, atc93y1, atc93y2, atc93y3, atc93w, atc93g, atc93p) "
        "VALUES (20990091, 20990882, 20990852, 20990872, '结算探针单元', 209901, 209901, '1', 20990983, '工资探针员', '22018319990101995', 20990868, '探针单位', 209901, 209901, '0', "
        "0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 10, 5, 3, 2, 1, 4, 50, 40, 30, 200, 150, 0, 100, 80, 60, 40, 20, "
        "3000, 2800, 2600, 1, 2, 3, NULL, '0', '1')")
    sql("INSERT INTO tc93 (atc930, atc900, atb900, atb930, atb931, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93c, atc93d, atc93x, atc93k, atc93w, atc93g, bbb002, atb90a) "
        "VALUES (20990092, 20990882, 20990852, 20990872, '结算探针单元', 209902, 209902, '1', 20990983, '工资探针员', '22018319990101995', 20990868, '探针单位', 209902, 209902, '1', 2800, 30, 3000, 0, NULL, '1', 'IC0001', 45)")
    sql("INSERT INTO tc93 (atc930, atc900, atb900, atb930, atb931, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93c, atc93d, atc93x, atc93k, atc93w, atc93g, bbb002, bbb001, atb90a) "
        "VALUES (20990093, 20990883, 20990852, 20990872, '结算探针单元', 209902, 209902, '1', 20990983, '工资探针员', '22018319990101995', 20990868, '探针单位', 209902, 209902, '1', 2750, 25, 2950, 0, NULL, '1', 'CC0001', 'CC0001', 45)")
    sql("INSERT INTO tj02 (atc930, atb930, atb931, atc931, atc932, atc937, aae002, islock, atj02e, tj02lb, atj022, caa001, caa002, bba000, baa000, bba100, baa100, caa101, caa102, atb90z, atj028, atc9p5, atj029, atj025, atj023, atj024, atj026, atj027, atc93s, aab004) "
        "VALUES (0, 20990872, '结算探针单元', 209902, 209902, '1', 209902, '0', '0', '1', 1000, 200, 150, 800, 600, 70, 60, 50, 40, 30, 50, 10, 1000, 900, 500, 400, 20, 10, 5, '探针单位')")
    sql("INSERT INTO tj02 (atc930, atb930, atb931, atc931, atc932, atc937, aae002, islock, atj02e, tj02lb, atj022, caa001, caa002, bba000, baa000, bba100, baa100, caa101, caa102, atb90z, atj028, atc9p5, atj029, atj025, atj023, atj024, atj026, atj027, atc93s, aab004, aac001, aac003, aac002, atc933) "
        "VALUES (20990091, 20990872, '结算探针单元', 209902, 209902, '1', 209902, '1', '0', '1', 1200, 200, 150, 800, 600, 70, 60, 50, 40, 30, 45, 10, 1210, 910, 510, 410, 20, 10, 5, '探针单位', 20990983, '工资探针员', '22018319990101995', 1200)")
    sql("INSERT INTO tc07 (atc070, atc900, aae003, atc072, datasource, aae002, atb930, atc07z, bba200) VALUES (20990961, 20990882, 209901, '1', '30', 209901, 20990872, '0', 100)")
    sql("INSERT INTO tc07 (atc070, atc900, aae003, atc072, datasource, aae002, atb930, atc07z, bba200) VALUES (20990962, 20990882, 209902, '2', '30', 209901, 20990872, '0', 80)")
    sql("INSERT INTO tc07 (atc070, atc900, aae003, atc072, datasource, aae002, atb930, atc07z, bba200) VALUES (20990963, 20990882, 209903, '3', '10', 209901, 20990872, '9', 60)")
    sql("INSERT INTO tc07_bp (id, ace100, aac003, aac002, atb930, aae002, ace10a, ace10b, bba200) "
        "VALUES (20990971, 20990941, '历史补退员', '22018319990101997', 20990872, 209901, '2', '未匹配到合同|', 100)")
    sql("INSERT INTO tb96 (atb960, atc937, aae002, atb930, atb931, aaa030, aaa031, aab001, aab004, atb96y) "
        "VALUES (20990951, '1', 209902, 20990872, '结算探针单元', 999001, '结算探针户头', 20990868, '探针单位', '0')")
    sql("INSERT INTO tb93_cbj (id, aae001, atb930, atb90z_1, atb90z_2) VALUES (20990992, '2099', 20990872, 100, 50)")
    sql("INSERT INTO ac10 (id, atc900, aac101, atc9t4, aac103, aac104, aac105, aae001, aae002, atc9en, aac109) "
        "VALUES (20990981, 20990882, '2', '2', '0', '1', '1', 209901, 209901, '3', '2')")
    sql("INSERT INTO tc8u_cs (id, atb930, atb931, aab001, aab004, aae002, month_beg, month_end, flag, jinesum, atb90z, atj029, atc8u7, atc8u9, bba001) "
        "VALUES (20990991, 20990872, '结算探针单元', 20990868, '探针单位', 209902, 209901, 209912, '1', 0, 0, 0, '0', '01', 999)")
    sql("INSERT INTO tc31 (atc310, aac002, aac003, aae001, aae100, atc311) VALUES (20990995, '22018319990101995', '工资探针员', 209901, '0', 77)")


def main():
    bad = preflight()
    if bad:
        print("前置残留:", bad, "— 清场重试")
        cleanup()
        bad = preflight()
        if bad:
            print("残留未清:", bad)
            sys.exit(1)
    cleanup()
    fixtures()

    # ==== A 批量不予补退 ====
    r = proc("PKG_费用结算.PRC_批量不予补退", {"atb930": "20990872", "atc931": "209901", "flag": "1"})
    rec("bj.flag1.code", r.get("appCode") == 1, str(r)[:80])
    zs = sql("SELECT atc070||'='||atc07z FROM tc07 WHERE atc070::text IN ('20990961','20990962','20990963') ORDER BY 1")
    rec("bj.flag1.tc07z9", zs == "20990961=9\n20990962=9\n20990963=9", zs.replace("\n", " "))
    r = proc("PKG_费用结算.PRC_批量不予补退", {"atb930": "20990872", "atc931": "209901", "flag": "2"})
    zs = sql("SELECT atc070||'='||atc07z FROM tc07 WHERE atc070::text IN ('20990961','20990962') ORDER BY 1")
    rec("bj.flag2.back0", r.get("appCode") == 1 and zs == "20990961=0\n20990962=0", zs.replace("\n", " "))
    r = proc("PKG_费用结算.PRC_批量不予补退", {"atb930": "20990872", "atc931": "209901", "flag": "3"})
    n = one("SELECT count(*) FROM tc07 WHERE atc070=20990963")
    rec("bj.flag3.del10", r.get("appCode") == 1 and n == "0", f"n={n}")
    sql("UPDATE tc93 SET aae214='1' WHERE atc930=20990091")
    r = proc("PKG_费用结算.PRC_批量不予补退", {"atb930": "20990872", "atc931": "209901", "flag": "1"})
    rec("bj.gate", r.get("appCode") == -1 and r.get("errMsg") == "该月第一次工资已确认，不允许操作", str(r.get("errMsg")))
    sql("UPDATE tc93 SET aae214='0' WHERE atc930=20990091")
    sql("INSERT INTO tc07 (atc070, atc900, aae003, atc072, datasource, aae002, atb930, atc07z, bba200) VALUES (20990963, 20990882, 209903, '3', '10', 209901, 20990872, '9', 60)")

    # ==== B 单笔重新结算 ====
    r = proc("PKG_费用结算.PRC_单笔重新结算", {"atc930": "20990091"})
    rec("db.code", r.get("appCode") == 1, str(r)[:80])
    vals = {
        "atc93aa": "0", "atc936": "0", "atc93ab": "-273", "atc9p3": "-273", "atc93d": "0",
        "atc93c": "-277", "atc93s": "0", "atc93ac": "0", "atc93ad": "0", "atc93e": "-277",
        "atc93m": "0", "atb90a": "0", "bba200": "500", "baa200": "270", "bba300": "0", "baa300": "0",
        "atc93ba": "10", "atc93bb": "5", "atc93bc": "3", "atc93bd": "2", "atc93be": "1", "atc93bg": "4",
        "atc93bf": "518", "atc93y1": "0", "atc93y2": "5", "atc93y3": "0", "atc93yz": "791",
        "atc93z1": "-277", "atc93z2": "0", "atc93z3": "0", "atc93x1": "0", "atc93x3": "0", "atc93x5": "0",
        "atc93bh": "0", "atc93ag": "0", "aaa301": "3000", "aaa302": "2800", "aaa303": "2600",
        "bba001": "100", "bba002": "80", "bba003": "60", "bba004": "40", "bba005": "20",
        "caa001": "200", "caa002": "150", "baa001": "50", "baa002": "40", "baa003": "30",
        "atb90t": "0", "atb90z": "0", "atc301": "0", "atc302": "0", "atc303": "0",
        "atc304": "0", "atc305": "0", "atc306": "0", "atc93w1": "0", "atc93w12": "0", "atc93w23": "0",
        "atc93w": "0", "aae013": "正常核算", "atc93p": "0", "atc93g": "1", "aae114": "1", "aae214": "0",
        "keys_1": None, "aab004_1": "探针单位", "atc908": "01",
    }
    mism = []
    for k, want in vals.items():
        got = one(f"SELECT {k} FROM tc93 WHERE atc930=20990091")
        gv = None if got is None else dec(got) if want not in (None, "正常核算", "探针单位", "01") and got.replace("-", "").replace(".", "").isdigit() else got
        if gv != want and not (want is None and got is None) and not (want is not None and got is not None and str(got).strip() == str(want).strip()):
            mism.append(f"{k}:{got}!={want}")
    rec("db.tc93.values", not mism, " ".join(mism[:6]))
    r = proc("PKG_费用结算.PRC_单笔重新结算", {"atc930": "20990092"})
    rec("db.gate", r.get("appCode") == -1 and r.get("errMsg") == "【结算探针单元】209902月费用清单已确认，无法重新结算", str(r.get("errMsg")))

    # ==== C 生成可结算单元 + 更新工资发放年月 + 已提交门 ====
    r = proc("PKG_费用结算.PRC_生成可结算单元", {"aae002": "209902", "atb930": "20990872", "atc937": "1", "atc8g7": "209903", "aae011": USER})
    n = one("SELECT count(*) FROM tc8m WHERE atb930=20990872")
    rec("kj.code", r.get("appCode") == 1 and n == "2", f"code={r.get('appCode')} rows={n}")
    ic = one("SELECT atc8m1||'|'||atc8m2||'|'||isempty||'|'||atc8g7||'|'||atc8m3||'|'||aae011 FROM tc8m WHERE atb930=20990872 AND bbb002='IC000'")
    cc = one("SELECT atc8m1||'|'||atc8m2||'|'||isempty||'|'||atc8g7||'|'||atc8m3||'|'||aae011 FROM tc8m WHERE atb930=20990872 AND bbb002='CC000'")
    icn = norm(ic) if ic else None
    ccn = norm(cc) if cc else None
    ok_ic = icn == "1|2800|1|209903|0|" + USER
    ok_cc = ccn == "1|2750|0|209903|0|" + USER
    rec("kj.groups", ok_ic and ok_cc, f"IC={icn} CC={ccn}")
    r = proc("PKG_费用结算.PRC_更新工资发放年月", {"aae002": "209902", "atb930": "20990872", "atc937": "1", "atc8g7": "209904", "aae011": USER})
    g = sql("SELECT aae001 FROM tc93 WHERE atc930::text IN ('20990092','20990093') ORDER BY 1")
    gm = sql("SELECT atc8g7 FROM tc8m WHERE atb930=20990872 ORDER BY 1")
    rec("gx.209904", r.get("appCode") == 1 and g == "209904\n209904" and gm == "209904\n209904", f"tc93={g} tc8m={gm}")
    r = proc("PKG_费用结算.PRC_更新工资发放年月", {"aae002": "209902", "atb930": "20990872", "atc937": "1", "atc8g7": "209905", "aae011": USER})
    gm = sql("SELECT count(*) FROM tc8m WHERE atb930=20990872 AND atc8g7::text='209905'")
    rec("gx.209905", r.get("appCode") == 1 and gm == "2", f"n={gm}")
    sql("UPDATE tc8m SET atc8g7=209903 WHERE atb930=20990872")
    sql("UPDATE tc93 SET aae001=209902 WHERE atc930::text IN ('20990092','20990093')")
    sql("UPDATE tc8m SET atc8m3='2' WHERE atb930=20990872")
    r = proc("PKG_费用结算.PRC_生成可结算单元", {"aae002": "209902", "atb930": "20990872", "atc937": "1", "atc8g7": "209903", "aae011": USER})
    rec("kj.gate.submitted", r.get("appCode") == -1 and r.get("errMsg") == "该月已提交财务，无法重新生成", str(r.get("errMsg")))
    sql("UPDATE tc8m SET atc8m3='0' WHERE atb930=20990872")

    # ==== D 险金计算器 ====
    r = proc("PKG_费用结算.PRC_险金计算器", {"atb930": "20990872", "aae002": "209902"})
    n = one("SELECT count(*) FROM tc01 WHERE atb930=20990872")
    rec("xjq.code", r.get("appCode") == 1 and n == "2", f"code={r.get('appCode')} rows={n}")
    v = normlines(sql("SELECT atc900||'|'||ksny||'|'||aaa301||'|'||atc9eh FROM tc01 WHERE atb930=20990872 ORDER BY atc900"))
    rec("xjq.values", v == "20990882|209902|0|0\n20990883|209902|0|0", v.replace("\n", " "))
    j = one("SELECT count(*) FROM tc01 WHERE atb930=20990872 AND jslb IS NOT NULL")
    rec("xjq.jslb-null", j == "0", f"jslb非空行={j}")

    # ==== E 增加历史合同 ====
    r = proc("PKG_费用结算.PRC_增加历史合同", {"atb930": "20990872", "ace100": "20990941", "aae011": USER})
    ac = one("SELECT aac001||'|'||aac003||'|'||aac002 FROM ac01 WHERE aac002='22018319990101997'")
    t9 = one("SELECT atb90r||'|'||atc90g||'|'||aae00p||'|'||atb930||'|'||aae011 FROM tc90 WHERE aae013='因为工资补退增加的历史数据' AND atb930::text='20990872'")
    bp = one("SELECT ace10a FROM tc07_bp WHERE id=20990971")
    rec("ls.ac01", r.get("appCode") == 1 and ac and ac.split("|")[1:] == ["历史补退员", "22018319990101997"], str(ac))
    rec("ls.tc90", t9 == "5|1|1|20990872|" + USER, str(t9))
    rec("ls.tc07bp", bp == "3", str(bp))

    # ==== F PASS_JS / CONFIRM_TJ02 ====
    sql("UPDATE ac10 SET aac101='2', atc9t4='2' WHERE id=20990981")
    r = proc("PKG_RCPQ_FZ.PRC_PASS_JS", {"atc900": "20990882", "atc9t4": "3"})
    v = one("SELECT atc9t4 FROM ac10 WHERE id=20990981")
    rec("passjs", r.get("appCode") == 1 and v == "3", f"atc9t4={v}")
    r = proc("PKG_RCPQ_FZ.PRC_CONFIRM_TJ02", {"atb930": "20990872", "atc931": "209902", "atc937": "1", "aae002": "209902", "lb": "1", "aae011": USER})
    rec("confirm.code", r.get("appCode") == 1, str(r)[:80])
    lk = sql("SELECT atc930||'|'||islock||'|'||COALESCE(aae211,'NULL') FROM tj02 WHERE atb930=20990872 AND aae002=209902 ORDER BY atc930")
    rec("confirm.tj02lock", lk == "0|1|" + USER + "\n20990091|1|" + USER, lk.replace("\n", " "))
    u = norm(one("SELECT coalesce(atc8u7,'N')||'|'||atc8u3||'|'||atc8u4||'|'||atc8u5||'|'||atc8u1||'|'||atj025||'|'||aae011 FROM tc8u WHERE atb930=20990872"))
    want_u = "0|0|1000|1|0|900|" + USER
    u8 = one("SELECT atc8u8 FROM tc8u WHERE atb930=20990872")
    u9 = one("SELECT atc8u9 FROM tc8u WHERE atb930=20990872")
    mx = sql("SELECT fylb||'='||tc8umx01||'/'||tc8umx02 FROM tc8umx WHERE atc8u0::text IN (SELECT atc8u0::text FROM tc8u WHERE atb930=20990872) ORDER BY fylb")
    mx = '\n'.join(f.split('=')[0] + '=' + norm(f.split('=')[1].replace('/', '|')).replace('|', '/') for f in mx.split('\n')) if mx else mx
    want_mx = "01=5550/0\n02=55/55\n03=50/50\n05=1530/0\n06=440/0\n08=30/30\n09=-6655/-6655"
    rec("confirm.tc8umx", mx == want_mx, mx.replace("\n", " "))
    js = dec(one("SELECT jinesum FROM tc8u_cs WHERE id=20990991"))
    rec("confirm.jinesum", js == "1000", f"jinesum={js}")
    r = proc("PKG_RCPQ_FZ.PRC_CONFIRM_TJ02", {"atb930": "20990872", "atc931": "209902", "atc937": "1", "aae002": "209902", "lb": "2", "aae011": USER})
    lk = sql("SELECT islock||'|'||COALESCE(aae211,'NULL') FROM tj02 WHERE atb930=20990872 AND aae002=209902 ORDER BY atc930")
    n1 = one("SELECT count(*) FROM tc8u WHERE atb930=20990872")
    n2 = one("SELECT count(*) FROM tc8umx WHERE atc8u0::text IN (SELECT atc8u0::text FROM tc8u WHERE atb930=20990872)")
    js = dec(one("SELECT jinesum FROM tc8u_cs WHERE id=20990991"))
    rec("cancel.all", r.get("appCode") == 1 and lk == "0|NULL\n0|NULL" and n1 == "0" and n2 == "0" and js == "0",
        f"lk={lk} tc8u={n1} mx={n2} jinesum={js}")

    # ==== G CREATE_CS / CHANGE_BASE / GENERATE_TFMX ====
    sql("UPDATE tj02 SET islock='1' WHERE atb930=20990872 AND aae002=209902")
    r = proc("PKG_RCPQ_FZ.PRC_CREATE_CS", {"atb930": "20990872", "aae002": "209902", "month_beg": "209901", "month_end": "209912", "aae011": USER, "money": "0"})
    rec("cs.code", r.get("appCode") == 1 and r.get("id"), str(r)[:100])
    cs = norm(one("SELECT atc933||'|'||atj022||'|'||atb90z||'|'||atj029||'|'||flag||'|'||atc8u7||'|'||jinesum||'|'||aae011 FROM tc8u_cs WHERE atb930=20990872 AND month_beg::text='209901'"))
    cs9 = one("SELECT atc8u9 FROM tc8u_cs WHERE atb930=20990872 AND month_beg::text='209901'")
    rec("cs.tc8ucs", cs == "14400|14400|1560|1200|1|0|0|" + USER and cs9 == "01", f"{cs} atc8u9={cs9}")
    tj = norm(one("SELECT atc930||'|'||atj025||'|'||atc933||'|'||atj022 FROM tj02_cs WHERE atb930=20990872"))
    rec("cs.tj02cs", tj == "20990091|25420|14400|14400", str(tj))
    r = proc("PKG_RCPQ_FZ.PRC_CHANGE_BASE", {"aaa970": "20990999", "aae003": "209901", "aae011": USER, "aae017": "10101", "aae019": "x", "aae020": "y", "aae022": "z"})
    rec("changebase.noop", r.get("appCode") == 1, str(r)[:60])
    r = proc("PKG_RCPQ_FZ.PRC_GENERATE_TFMX", {"atc900": "20990882", "aae011": USER, "atb910": "20990999", "aae001": "209901", "aae002": "209902", "atc90as": "1", "atc90m": "1"})
    rec("gen_tfmx.noop", r.get("appCode") == 1, str(r)[:60])

    # ==== H 财务 生成工资 / 单笔生成工资 ====
    r = proc("PKG_财务.PRC_生成工资", {"atb960": "20990951", "atc8g7": "209903", "aae011": USER})
    y = one("SELECT atb96y FROM tb96 WHERE atb960=20990951")
    m = normlines(sql("SELECT bbb002||'|'||atc8m1||'|'||atc8m2||'|'||isempty||'|'||atc8g7 FROM tc8m WHERE atb930=20990872 ORDER BY bbb002"))
    rec("cw.code", r.get("appCode") == 1 and r.get("errMsg") == "选中1条费用记录，共生成2工资记录，其中1条银行卡号有问题", str(r.get("errMsg")))
    rec("cw.state", y == "1" and m == "CC000|1|2750|0|209903\nIC000|1|2800|1|209903", f"y={y} tc8m={m}".replace("\n", " "))
    sql("DELETE FROM tc8m WHERE atb930=20990872")
    sql("UPDATE tb96 SET atb96y='0' WHERE atb960=20990951")
    r = proc("PKG_财务.PRC_单笔生成工资", {"aae002": "209902", "atb930": "20990872", "atc937": "1", "atc8g7": "209903", "aae011": USER})
    m = normlines(sql("SELECT bbb002||'|'||atc8m1||'|'||atc8m2||'|'||isempty||'|'||atc8g7||'|'||atc8m3 FROM tc8m WHERE atb930=20990872 ORDER BY bbb002"))
    rec("cw2", r.get("appCode") == 1 and m == "CC000|1|2750|0|209903|0\nIC000|1|2800|1|209903|0", m.replace("\n", " "))

    # ==== I 新结算 SALARYCOMPUTE (恒 -1 怪癖: 595 行无圈定 AA93 三档集重叠→ORA-01422 直爆) ====
    sql("INSERT INTO tc93 (atc930, atc900, atb900, atb930, atb931, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93x, atc933, atc934, atc93k, atc93l, atc93m, atc93y, atc935, atc936, atc93w, atc93g, atc93p) "
        "VALUES (20990094, 20990882, 20990852, 20990872, '结算探针单元', 209903, 209903, '2', 20990983, '工资探针员', '22018319990101995', 20990868, '探针单位', 209903, 209903, '0', 5000, 200, 100, 500, 0, 0, 0, 0, 0, NULL, '0', '1')")
    r = proc("PKG_RCPQ_FZ_新结算.PRC_SALARYCOMPUTE", {"atb900": "20990852", "atb930": "20990872", "atc931": "209903", "atc937": "2", "atc932": "209903", "aae011": USER})
    rec("js.face", r.get("appCode") == -1 and r.get("errMsg") == "费用结算程序出错，错误信息：ORA-01422: 实际返回的行数超出请求的行数，请将错误信息发给维护工程师", str(r.get("errMsg")))
    row = one("SELECT atc93p||'|'||atc93g||'|'||COALESCE(aae214,'N') FROM tc93 WHERE atc930=20990094")
    rec("js.tc93-untouched", row == "1|0|0", f"row={row}")
    t31 = one("SELECT aae100 FROM tc31 WHERE atc310::text='20990995'")
    t8s = one("SELECT count(*) FROM tc8s WHERE atb930=20990872")
    rec("js.side", t31 == "0" and t8s == "0", f"tc31={t31} tc8s={t8s}")

    # teardown: 结算夹具含同人多单元行, 不清场会污染工资域视图聚合面
    cleanup()
    print(f"\n==== bc62 结算域 e2e: {len(PASS)} 绿 / {len(FAIL)} 红 ====")
    if FAIL:
        for f in FAIL:
            print("  红:", f)
        sys.exit(1)


if __name__ == "__main__":
    main()
