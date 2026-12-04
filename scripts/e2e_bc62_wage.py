#!/usr/bin/env python3
"""e2e_bc62_wage.py — 工资域 七件 新旧同判 (桥单 20261130-060 B6-2)。
对象: PKG_工资发放 六件(TC93_PASS/计算补偿金/工资导入提交/按单位计算平均工资/修改工资细项模板/
  工资花名册前台) + PKG_人才派遣公共.PRC_计算平均工资。
夹具: 与旧侧探针 SupWageOld 逐字同源(人 A=工资探针员 20990983/B=工资探针员B 20990984;
  tb93@20990871 atb900=20990852/atb90y=1; tc90 A@20990882(b=2098-06-15,i=2099-06-10)/B@20990884;
  tc93 工资五行 A@209901/2/3/5/6 aae214=1(aa=3000..3500,c=aa-200)+基行 B@209904 aae214=0;
  tc95_bp 批次 20990931(表头 a1 基本工资/a2 年终奖/a3 累计计税年月/a4 津贴; 数据行 B)。
判据: 与旧侧探针 scripts/db/SupWageOld.java 逐值同判(基线值=下方括注数字; 采数面=PL/SQL OUT
  信封 appCode/errMsg proc 级, 回执 20261204-132 验收 §三.2 定谳终态; 原引 work/bc62_wage_old.txt
  系易失件两仓已不存在, 勘误桥单 133 T4)— TC93_PASS 七列审计面/未知键 -1 面/补偿金全 OUT 面
  (16200/16200/3240/1.5/21060/贰万壹仟零陆拾元整/1年1个月)+查无文案/导入提交成功链
  (roster 造行→灌入 5000/1000/300→标注1)/按单位 11900/4/2975+B 零面/模板 flag 恒0 双态/
  前台造册+待审阻断/平均工资 12700/4=3175。
用法: python3 scripts/e2e_bc62_wage.py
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


def proc(name, body):
    b = json.dumps(body).encode()
    from urllib.parse import quote
    req = urllib.request.Request(f"{BASE}/proc/{quote(name, safe='')}", data=b,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())


KEYS90 = ["20990852"]
KEYS93T = ["20990871"]
KEYS90T = ["20990882", "20990883", "20990884"]
KEYS93 = ["20990081", "20990082", "20990083", "20990085", "20990086", "20990881"]
KEYS95 = ["20990931", "20990932"]
MONTHS = ["209901", "209902", "209903", "209905", "209906"]


def preflight():
    bad = []
    for t, col, ks in [("tb93", "atb930", KEYS93T), ("ab01", "aab001", ["20990868"]),
                       ("tb90", "atb900", KEYS90), ("ac01", "aac001", ["20990983", "20990984"]),
                       ("tc90", "atc900", KEYS90T), ("tc93", "atc930", KEYS93),
                       ("tc95_bp", "id", KEYS95), ("aa90", "aaa900", ["20990999"]),
                       ("tc94", "atc940", ["20990999"]), ("tc93_pjgz", "atb930", KEYS93T),
                       ("tc93_check", "atb930", KEYS93T)]:
        lst = ",".join(f"'{k}'" for k in ks)
        n = one(f"SELECT count(*) FROM {t} WHERE {col}::text IN ({lst})")
        if n != "0":
            bad.append(f"{t}={n}")
    return bad


def cleanup():
    for t, col, ks in [("tc93", "atc930", KEYS93), ("tc90", "atc900", KEYS90T + ["20990885"]),
                       ("tc95_bp", "id", KEYS95), ("aa90", "aaa900", ["20990999"]),
                       ("tc94", "atc940", ["20990999"]), ("tb90", "atb900", KEYS90),
                       ("tb93", "atb930", KEYS93T), ("ab01", "aab001", ["20990868"]),
                       ("ac01", "aac001", ["20990983", "20990984"]),
                       ("tc93_pjgz", "atb930", KEYS93T), ("tc93_check", "atb930", KEYS93T)]:
        lst = ",".join(f"'{k}'" for k in ks)
        sql(f"DELETE FROM {t} WHERE {col}::text IN ({lst})")


def fixtures():
    sql("INSERT INTO tb93 (atb930, atb900, atb931, aab001, atb90y) VALUES (20990871, 20990852, '工资探针单元', 20990868, '1')")
    sql("INSERT INTO ab01 (aab001, aaa030, aaa031, aab004) VALUES (20990868, 999001, '工资探针户头', '探针单位')")
    sql("INSERT INTO tb90 (atb900, atb90r, aae100, aab001) VALUES (20990852, '3', '1', 20990868)")
    sql("INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20990983, '22018319990101995', '工资探针员')")
    sql("INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20990984, '22018319990101999', '工资探针员B')")
    sql("INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, atc90b, atc90i, aae002, atc90za, atb90a, atb90b, aaa407, aab001, aab004) "
        "VALUES (20990882, 20990852, '3', 20990871, 20990983, '工资探针员', '22018319990101995', '1', '2098-06-15', '2099-06-10', 209901, '0', 50, 20, '0', 20990868, '探针单位')")
    sql("INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aab001, aab004, aac001, aac003, aac002, aae00p, aae002, atc90za) "
        "VALUES (20990884, 20990852, '3', 20990871, 20990868, '探针单位', 20990984, '工资探针员B', '22018319990101999', '1', 209901, '0')")
    AAMAP = {"209901": 3000, "209902": 3100, "209903": 3200, "209905": 3400, "209906": 3500}  # 旧探针 20990{i}*100 面
    KMAP = {"209901": 1, "209902": 2, "209903": 3, "209905": 5, "209906": 6}
    for m in MONTHS:
        aa = AAMAP[m]
        sql(f"INSERT INTO tc93 (atc930, atc900, atb900, atb930, atb931, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93aa, atc93c, atc93x, atc93k, atc93w4, atc93w21, atc93w33, caa002, atc93p, atc93g) "
            f"VALUES (2099008{KMAP[m]}, 20990882, 20990852, 20990871, '工资探针单元', {m}, {m}, '1', 20990983, '工资探针员', '22018319990101995', 20990868, '探针单位', {m}, {m}, '1', {aa}, {aa - 200}, {aa}, 0, 0, 0, 0, 100, '1', '1')")
    sql("INSERT INTO tc93 (atc930, atc900, atb900, atb930, atb931, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93aa, atc93c, atc93x, atc93p, atc93g, aae211, aae217) "
        "VALUES (20990881, 20990882, 20990852, 20990871, '工资探针单元', 209904, 209904, 1, 20990984, '工资探针员B', '22018319990101999', 20990868, '探针单位', 209904, 209904, '0', 0, 0, 0, '1', '0', '旧经办', '旧机构')")
    sql("INSERT INTO tc95_bp (id, ace100, aac003, a1, a2, a3, a4, ace10a) VALUES (20990931, 20990931, '姓名', '基本工资', '年终奖', '累计计税年月', '津贴', NULL)")
    sql("INSERT INTO tc95_bp (id, ace100, aac003, aac002, a1, a2, a3, a4, a40, a51) VALUES (20990932, 20990931, '工资探针员B', '22018319990101999', '5000', '1000', '209904', '300', 'x', 'y')")
    sql("INSERT INTO aa90 (aaa900, aaa901, aaa902, acb208, atb930, atb900) VALUES (20990999, '1', '探针细项', '0', 20990871, 20990852)")
    sql("INSERT INTO tc94 (atc940, aaa900, aaa901, aaa902, atc941, atb930) VALUES (20990999, 20990999, '1', '探针细项', 0, 20990871)")


def main():
    bad = preflight()
    if bad:
        print("前置残留:", bad, "— 清场重试")
        cleanup()
        bad = preflight()
        if bad:
            print("残留未清:", bad)
            sys.exit(1)
    print("前置无残留 ✓")
    fixtures()
    W = "PKG_工资发放."

    # 1 TC93_PASS 正常(旧面: atc93p=0+五经办+aae236 当日)
    sql("UPDATE tc93 SET atc93p='1', aae211='旧', aae217='旧2', aae219='旧3', aae220='旧4', aae222='旧5' WHERE atc930=20990081")
    r = proc(W + "PRC_TC93_PASS", {"atc930": "20990081", "atc932": "209904", "aae011": USER,
                                   "aae017": "10101", "aae019": "探针经办", "aae020": "探针机构", "aae022": "220100"})
    rec("TC93_PASS code=1", r.get("appCode") == 1, str(r.get("errMsg")))
    got = one("SELECT atc93p||'/'||aae211||'/'||aae217||'/'||coalesce(aae219,'-')||'/'||aae220||'/'||aae222 FROM tc93 WHERE atc930=20990081")
    rec("TC93_PASS 七列审计面", got == "0/jiaq/10101/探针经办/探针机构/220100", str(got))
    rec("TC93_PASS aae236 当日", one("SELECT count(*) FROM tc93 WHERE atc930=20990081 AND aae236::date=CURRENT_DATE") == "1")
    # 1b 未知键(旧=未捕获连接面; 新=-1 JSON 形状差异, 断言 -1+文本)
    r = proc(W + "PRC_TC93_PASS", {"atc930": "20999999", "atc932": "209904", "aae011": USER,
                                   "aae017": "1", "aae019": "1", "aae020": "1", "aae022": "1"})
    rec("TC93_PASS 未知键 -1(形状差异面)", r.get("appCode") == -1 and "ORA-01403" in str(r.get("errMsg")), str(r.get("errMsg")))

    # 2 计算补偿金 全 OUT 面(旧基线: 16200/16200/3240/1.5/21060/贰万壹仟零陆拾元整/1年1个月)
    r = proc(W + "PRC_计算补偿金", {"atc900": "20990882", "atb930": "20990871", "atd049": "1"})
    rec("补偿金 code=1", r.get("appCode") == 1, str(r.get("errMsg")))
    vals = [dec(r.get(k)) for k in ("atd041", "atd04a", "atd045", "atd042", "atd043")]
    rec("补偿金 数值面", vals == ["16200", "16200", "3240", "1.5", "21060"], str(vals))
    rec("补偿金 年限+大写", r.get("atd044") == "1年1个月" and r.get("atd04b") == "贰万壹仟零陆拾元整"
        and dec(r.get("atb90y")) == "1", f"{r.get('atd044')}/{r.get('atd04b')}/{r.get('atb90y')}")
    r = proc(W + "PRC_计算补偿金", {"atc900": "20990882", "atb930": "20999999", "atd049": "1"})
    rec("补偿金 查无 -1 源文案", r.get("appCode") == -1 and r.get("errMsg") ==
        "PKG_RCPQ_WY.PRC_GET_INFO调用出错，错误信息：ORA-01403: 未找到任何数据请将错误信息发给维护工程师", str(r.get("errMsg")))

    # 3 工资导入提交 成功链
    r = proc(W + "PRC_工资导入提交", {"ace100": "20990931", "atb930": "20990871", "aae002": "209904",
                                     "atc937": "1", "aae011": USER})
    rec("导入提交 code=1", r.get("appCode") == 1, str(r.get("errMsg")))
    rec("导入 表头/数据行标注1", one("SELECT ace10a FROM tc95_bp WHERE id=20990931") == "1"
        and one("SELECT ace10a FROM tc95_bp WHERE id=20990932") == "1")
    got = one("SELECT aae002||'/'||dec_atc93x FROM (SELECT aae002, atc93x dec_atc93x FROM tc93 WHERE aac003='工资探针员B' AND atc931=209904) t")
    rec("导入 灌入面(5000)", one("SELECT count(*) FROM tc93 WHERE aac003='工资探针员B' AND atc931=209904 AND atc93x=5000") == "1")
    rec("导入 年终奖/津贴/累计月", one("SELECT count(*) FROM tc93 WHERE aac003='工资探针员B' AND atc931=209904 "
                                  "AND atc93k=1000 AND atc93w12=300 AND aae002=209904 AND atc93w36=0") == "1")
    # 3b 门: 当月已确认
    r = proc(W + "PRC_工资导入提交", {"ace100": "20990931", "atb930": "20990871", "aae002": "209901",
                                     "atc937": "1", "aae011": USER})
    rec("导入 门: 已确认月 -1", r.get("appCode") == -1 and r.get("errMsg") == "不符合办理条件，原因为当月工资表已经确认", str(r.get("errMsg")))

    # 4 按单位计算平均工资 (旧面: A 11900/4/2975; B 0/0/0)
    r = proc(W + "PRC_按单位计算平均工资", {"atb930": "20990871", "ksny": "209901", "jsny": "209905", "lb": "2", "nzj": "0"})
    rec("按单位平均 code=1", r.get("appCode") == 1, str(r.get("errMsg")))
    rows = sql("SELECT aac003||'/'||coalesce(gzze::text,'N')||'/'||gzys||'/'||pjgz FROM tc93_pjgz WHERE atb930=20990871 ORDER BY aac003").splitlines()
    ok4 = len(rows) == 2 and rows[0].startswith("工资探针员/") and dec(rows[0].split("/")[1]) == "11900" \
        and dec(rows[0].split("/")[2]) == "4" and dec(rows[0].split("/")[3]) == "2975" \
        and rows[1].startswith("工资探针员B/N/0/") and dec(rows[1].split("/")[3]) == "0"
    rec("按单位平均 逐值面(含 B 零行 gzze 空)", ok4, str(rows))

    # 5 修改工资细项模板 flag 恒 0 双态
    r = proc(W + "PRC_修改工资细项模板", {"atb930": "20990871", "atc931": "209902", "atc932": "209902", "atc937": "1"})
    rec("模板 有行 flag=0", r.get("appCode") == 1 and r.get("flag") == "0", str(r.get("flag")))
    r = proc(W + "PRC_修改工资细项模板", {"atb930": "20990871", "atc931": "209912", "atc932": "209912", "atc937": "9"})
    rec("模板 无行 flag=0", r.get("appCode") == 1 and r.get("flag") == "0", str(r.get("flag")))

    # 6 工资花名册前台 造册+阻断
    r = proc(W + "PRC_工资花名册前台", {"atb930": "20990871", "atc931": "209904", "aae011": USER})
    rec("前台 code=1", r.get("appCode") == 1, str(r.get("errMsg")))
    names = sorted(l for l in sql(
        "SELECT aac003||'|'||atc937 FROM tc93_check WHERE atb930=20990871 AND atc931=209904").splitlines() if l)
    rec("前台 造册双行 atc937 恒1", names == ["工资探针员B|1", "工资探针员|1"], str(names))
    sql("INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aab001, aac001, aac003, aac002) VALUES (20990885, 20990852, '2', 20990871, 20990868, 20990984, '工资探针员B', '22018319990101999')")
    r = proc(W + "PRC_工资花名册前台", {"atb930": "20990871", "atc931": "209904", "aae011": USER})
    rec("前台 待审阻断 -1", r.get("appCode") == -1 and r.get("errMsg") == "该结算单元存在待审核员工信息，不符合核对条件", str(r.get("errMsg")))

    # 7 计算平均工资 (旧面: 12700/4=3175)
    r = proc("PKG_人才派遣公共.PRC_计算平均工资", {"aac003": "工资探针员", "aac002": "22018319990101995",
                                            "ksny": "209901", "jsny": "209905", "lb": "1"})
    rec("平均工资 3175", r.get("appCode") == 1 and dec(r.get("pjgz")) == "3175", f"pjgz={r.get('pjgz')} err={r.get('errMsg')}")

    cleanup()
    rec("清场零残留", not preflight(), str(preflight()))
    print(f"\n==== bc62 工资域 e2e: {len(PASS)} 绿 / {len(FAIL)} 红 ====")
    if FAIL:
        print("失败:", FAIL)
        sys.exit(1)


if __name__ == "__main__":
    main()
