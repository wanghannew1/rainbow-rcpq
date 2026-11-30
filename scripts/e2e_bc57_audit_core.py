#!/usr/bin/env python3
"""e2e_bc57_audit_core.py — PRC_COMFIRM_SH 批量审核中枢 17 支+'911' 穿透 新旧同判 (桥单 20261130-057, B6-1)。

对象: PKG_RCPQ.PRC_COMFIRM_SH(/proc 注册名, 7 参+尾链盖章)。
夹具: 与旧侧探针 SupAuditOld 逐字同源(业务键 209908xx/审核键 209909xx; 人=审核探针员 aac001=20990983;
  '20' 三合同 20990859 同年月正常/20990860 跨年无TC08/20990861 跨年有TC08; '21' TC92@20990862→TC90@20990863;
  '22' 已计费 202412(字典序双过往)/未计费 209912; '24' AB01@20990868; '25' TC92@20990870; '26' TB93@20990872
  + TC90_LIST 209908721/722; '12' TB90 新20990853/旧20990854; '13' TB90@20990856; '14' 源bug 键 atb910=20990858)。
判据: 旧侧基线 work/bc57_old_probe.txt(随回执附) 逐值同判 — 17 支行为面/'911' 仅尾链盖章/
  '20' 跨年门消息面(同月门全关过/跨年无TC08 -1/有TC08 过)/'21' TC90 CASE 年月组+TC90_LIST 无条件年月组/
  '22' 字典序双态(202412→新'3'/'1'旧'5'/'0'; 209901→新'3'/'0'旧'3'/'1' — Oracle NUMBER<=TO_CHAR 实测字典序,
  CmpTest 实证)/'24' 三列/'25' 证件姓名贯穿 AC01/TC90/TC90_LIST/TC93/'26' 对格式 ATB900+';' 后段+备注追加/
  YDSH 六支盖章/'51' 恒 -1 ORA-01403 面/混序吞 -1(子过程入口置 1)/查无键主 OTHERS 空 TB91 主键面。
**回滚面(新旧净效等价断言)**: -1 终态调用(setRollbackOnly)后 TB91 尾链盖章/分支写面均不落库。
用法: python3 scripts/e2e_bc57_audit_core.py
"""
import json
import subprocess
import urllib.request

PG = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
BASE = "http://localhost:8080"
PROC = "PKG_RCPQ.PRC_COMFIRM_SH"
USER = "jiaq"  # 会话经办人(bc50 先例: 场内实键, sys_org_user_unit 有行)

PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(("✅" if ok else "❌"), name, ("— " + detail if detail else ""))


def sql(q):
    r = subprocess.run(["psql", PG, "-tAc", q], capture_output=True, text=True)
    if r.returncode != 0:
        print("SQL-ERR:", q[:80], r.stderr.strip().splitlines()[:2])
    return (r.stdout or "").strip()


def dec(v):
    """数值串归一: 9999.00≡9999 (bc50 aae214 同课)"""
    from decimal import Decimal as D
    if v is None: return None
    try:
        d = D(str(v)).normalize()
        return str(d.quantize(1)) if d == d.to_integral_value() else str(d)
    except Exception: return str(v)


def one(q):
    v = sql(q)
    return None if v == "" else v


def proc(atb910):
    body = json.dumps({"atb910": atb910, "atb912": "3", "aae011": USER, "aae017": "10101",
                       "aae019": "探针经办人", "aae020": "测试经办机构", "aae022": "220100"}).encode()
    req = urllib.request.Request(f"{BASE}/proc/{PROC}", data=body,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())


# ---------------- 夹具 ----------------
def fixtures():
    # tb90 六行('11'/'12'新/旧/'13'目标/'14'bug键)
    for k, r, a100 in [("20990852", "1", "0"), ("20990853", "1", "0"), ("20990854", "3", "1"),
                       ("20990856", "1", "1"), ("20990857", "1", "1")]:
        sql(f"INSERT INTO tb90 (atb900, atb90r, aae100, aab001) VALUES ({k}, '{r}', '{a100}', 0)")
    sql("UPDATE tb90 SET atb910=20990858 WHERE atb900=20990857")
    sql("INSERT INTO tb92 (atb920, atb900, atb910, aab004_, atb90y_) VALUES (20990855, 20990856, 20990904, '变更后单位', '2')")
    # tb91 支行
    b91 = [("20990901", "911", "20990852", None), ("20990902", "11", "20990852", None),
           ("20990903", "12", "20990853", "20990854"), ("20990904", "13", "20990855", None),
           ("20990905", "14", "20990858", None), ("20990906", "20", "20990859", None),
           ("20990907", "20", "20990860", None), ("20990908", "20", "20990861", None),
           ("20990909", "21", "20990862", None), ("20990910", "22", "20990864", "20990865"),
           ("20990911", "22", "20990866", "20990867"), ("20990912", "24", "20990869", "20990868"),
           ("20990913", "25", "20990870", None), ("20990914", "26", "20990873", None),
           ("20990920", "31", "20990852", None), ("20990921", "32", "20990852", None),
           ("20990922", "52", "20990852", None), ("20990923", "35", "20990852", None),
           ("20990924", "41", "20990852", None), ("20990925", "42", "20990852", None),
           ("20990926", "51", "20990852", None)]
    for k, br, z, b900 in b91:
        sql(f"INSERT INTO tb91 (atb910, atb911, atb91z, atb912, atb900) VALUES ({k}, '{br}', {z}, '1', '{b900 or ''}')")
    sql("UPDATE tb91 SET atb900='20990980;20990872' WHERE atb910=20990914")
    # 人
    sql("INSERT INTO ac01 (aac001, aac002, aac003, aac005, aab001_1, id_1, aab004_1, cab299, cab305) "
        "VALUES (20990983, '22018319990101995', '审核探针员', '1', 0, '旧ID1', '旧部门1', '旧299', '旧305')")
    # '20' 三合同
    sql("INSERT INTO tc90 (atc900, atb90r, aaa203, aaa503, aaa603, aae002, atc90p, atc90w, atc90pa, atc90r,"
        " aab299, bab305, aae00b, aab004, aac003, aac001, aab001_1, id_1, aab004_1)"
        " VALUES (20990859, '1', 209904, 209904, 209904, 209904, '0', '0', '0', '2',"
        " '新299', '新305', 'B000099', '审核探针单位', '审核探针员', 20990983, 0, '旧ID1', '旧部门1')")
    for c in ("20990860", "20990861"):
        sql(f"INSERT INTO tc90 (atc900, atb90r, aaa203, aaa503, aaa603, aae002, atc90p, atc90w, atc90pa, atc90r,"
            f" aab299, bab305, aae00b, aab004, aac003, aac001, aab001_1, id_1, aab004_1)"
            f" VALUES ({c}, '1', 209804, 209804, 209804, 209904, NULL, NULL, NULL, '2',"
            f" '新299', '新305', 'B000099', '审核探针单位', '审核探针员', 20990983, 0, '旧ID1', '旧部门1')")
    sql("INSERT INTO tc08 (atc900, aae000, atc080) VALUES (20990861, 2098, 20990861)")
    # '21'
    sql("INSERT INTO tc92 (atc920, atc900, atb910, bbb001, bbb001_, aaa301_, aae00b_, aaa201_, aaa203_, aac012_, aaa202_) "
        "VALUES (20990862, 20990863, 20990909, NULL, '20990999', 9999, 'B000098', 209902, 209903, '1', '209901')")
    sql("INSERT INTO tc90 (atc900, atb90r, aaa301, aae00b, aaa203, aaa204, atc90p, bbb001, aac001) "
        "VALUES (20990863, '1', 1111, 'B000001', 209901, 209902, '1', NULL, 20990983)")
    sql("INSERT INTO tc90_list (ikey, atc900, atb90r, aaa301, aae00b, aac001) "
        "VALUES (209908631, 20990863, '1', 1111, 'B000001', 20990983)")
    # '22'
    sql("INSERT INTO tc90 (atc900, atb90r, aae002, aac001, aae100) VALUES (20990864, '1', 202412, 20990983, '0')")
    sql("INSERT INTO tc90 (atc900, atb90r, aae002, aac001, aae100) VALUES (20990865, '3', 209801, 20990983, '1')")
    sql("INSERT INTO tc90 (atc900, atb90r, aae002, aac001, aae100) VALUES (20990866, '1', 209912, 20990983, '0')")
    sql("INSERT INTO tc90 (atc900, atb90r, aae002, aac001, aae100) VALUES (20990867, '3', 209801, 20990983, '1')")
    # '24'
    sql("INSERT INTO ab01 (aab001, aab004, id) VALUES (20990868, '调转目标单位', '探针ID')")
    sql("INSERT INTO tc90 (atc900, atb90r, aac001) VALUES (20990869, '1', 20990983)")
    # '25'
    sql("INSERT INTO tc92 (atc920, atc900, atb910, aac001, aac002, aac002_, aac003, aac003_) "
        "VALUES (20990870, 20990859, 20990913, 20990983, '22018319990101995', '22018319990101996', '审核探针员', '审核探针员改')")
    sql("INSERT INTO tc93 (atc930, atb900, atc900, aac001, aac002, aac003) "
        "VALUES (20990871, 1, 20990859, 20990983, '22018319990101995', '审核探针员')")
    # '26'
    sql("INSERT INTO tb93 (atb930, aab001, atb931, atb900) VALUES (20990872, 20990868, '209906', 1)")
    sql("INSERT INTO tc90_list (ikey, atc900, atb910, aae100, atb90r, aae013, aac001) "
        "VALUES (209908721, 20990873, 20990914, '1', '3', '备注X', 20990983)")
    sql("INSERT INTO tc90_list (ikey, atc900, atb910, aae100, atb90r, aae013, aac001) "
        "VALUES (209908722, 20990873, 20990999, '1', '3', '备注Y', 20990983)")
    sql("INSERT INTO tc90 (atc900, atb90r, aac001, atb930, atb900) VALUES (20990873, '3', 20990983, 1, 1)")


def preflight():
    bad = []
    KEYS = [
        ("tb90", "atb900", ["20990852","20990853","20990854","20990856","20990857"]),
        ("tb90", "atb910", ["20990858"]),
        ("tb92", "atb920", ["20990855"]),
        ("tb91", "atb910", [str(k) for k in range(20990901, 20990915)] + [str(k) for k in range(20990920, 20990927)]),
        ("tc90", "atc900", ["20990859","20990860","20990861","20990863","20990864","20990865","20990866","20990867","20990869","20990873"]),
        ("tc90_list", "ikey", ["209908631","209908721","209908722"]),
        ("tc92", "atc920", ["20990862","20990870"]),
        ("tc93", "atc930", ["20990871"]),
        ("ab01", "aab001", ["20990868"]),
        ("tb93", "atb930", ["20990872"]),
        ("ac01", "aac001", ["20990983"]),
        ("tc08", "atc900", ["20990861"]),
    ]
    for t, col, ks in KEYS:
        lst = ",".join(f"'{k}'" for k in ks)
        n = one(f"SELECT count(*) FROM {t} WHERE {col}::text IN ({lst})")
        if n != "0":
            bad.append(f"{t}.{col}={n}")
    return bad


def cleanup():
    for t, col, keys in [
        ("tb90", "atb900", ["20990852","20990853","20990854","20990856","20990857"]),
        ("tb90", "atb910", ["20990858"]),
        ("tb92", "atb920", ["20990855"]),
        ("tb91", "atb910", [str(k) for k in range(20990901, 20990915)] + [str(k) for k in range(20990920, 20990927)]),
        ("tc90", "atc900", ["20990859","20990860","20990861","20990863","20990864","20990865","20990866","20990867","20990869","20990873"]),
        ("tc90_list", "ikey", ["209908631","209908721","209908722"]),
        ("tc92", "atc920", ["20990862","20990870"]),
        ("tc93", "atc930", ["20990871"]),
        ("ab01", "aab001", ["20990868"]),
        ("tb93", "atb930", ["20990872"]),
        ("ac01", "aac001", ["20990983"]),
        ("tc08", "atc900", ["20990861"])]:
        lst = ",".join(f"'{k}'" for k in keys)
        sql(f"DELETE FROM {t} WHERE {col}::text IN ({lst})")


# ---------------- 用例 ----------------
def main():
    bad = preflight()
    if bad:
        print("❌ 前置残留:", bad, "— 先清场")
        cleanup()
        bad = preflight()
        if bad:
            print("残留未清:", bad); sys.exit(1)
    print("前置无残留 ✓")
    fixtures()

    # 1 '911' 穿透: 仅尾链盖章
    r = proc("20990901")
    rec("'911' 穿透 code=1", r.get("appCode") == 1, str(r.get("errMsg")))
    v911 = one("SELECT atb912||'/'||coalesce(aae013::text,'NULL')||'/'||coalesce(bae011,'-') "
               "FROM tb91 WHERE atb910=20990901")
    rec("'911' 仅尾链盖章(3/NULL/jiaq+bae036)", v911 == "3/NULL/jiaq"
        and one("SELECT count(*) FROM tb91 WHERE atb910=20990901 AND bae036 IS NOT NULL") == "1", str(v911))

    # 2 '11'
    r = proc("20990902")
    rec("'11' code=1", r.get("appCode") == 1)
    rec("'11' TB90 '3'/'1'", one("SELECT atb90r||'/'||aae100 FROM tb90 WHERE atb900=20990852") == "3/1")

    # 3 '12'
    r = proc("20990903")
    rec("'12' code=1", r.get("appCode") == 1)
    rec("'12' 新'3'/'1' 旧'5'/'0'", one("SELECT string_agg(atb90r||'/'||aae100, ',' ORDER BY atb900) "
        "FROM tb90 WHERE atb900 IN (20990853,20990854)") == "3/1,5/0")

    # 4 '13'
    r = proc("20990904")
    rec("'13' code=1", r.get("appCode") == 1)
    rec("'13' TB90 同步+置'3'", one("SELECT aab004||'/'||atb90y||'/'||atb90r FROM tb90 WHERE atb900=20990856")
        == "变更后单位/2/3")

    # 5 '14' 源bug: 按 TB90.ATB910 匹配
    r = proc("20990905")
    rec("'14' code=1", r.get("appCode") == 1)
    rec("'14' 源bug面 atb910 匹配置'5'/'0'", one("SELECT atb90r||'/'||aae100 FROM tb90 WHERE atb910=20990858") == "5/0")

    # 6 '20' 正常(同年月+三门关)
    r = proc("20990906")
    rec("'20a' code=1", r.get("appCode") == 1, str(r.get("errMsg")))
    rec("'20a' TC90 '3'", one("SELECT atb90r FROM tc90 WHERE atc900=20990859") == "3")
    rec("'20a' AC01 回链(cab299/cab305/aae00b 异名列)", one(
        "SELECT cab299||'/'||cab305||'/'||aae00b||'/'||aab004_1||'/'||coalesce(aae00b,'x') "
        "FROM ac01 WHERE aac001=20990983") == "新299/新305/B000099/旧部门1/B000099")

    # 7 '20' 跨年无 TC08 → -1 + 回滚净效
    r = proc("20990907")
    rec("'20b' -1+消息面", r.get("appCode") == -1 and r.get("errMsg") ==
        "【审核探针单位】下【审核探针员】存在跨年补缴，需要业务员先办理跨年补缴基数确认", str(r.get("errMsg")))
    rec("'20b' 回滚: TC90 不落 '3'", one("SELECT atb90r FROM tc90 WHERE atc900=20990860") == "1")
    rec("'20b' 回滚: TB91 尾链不盖章", one("SELECT atb912 FROM tb91 WHERE atb910=20990907") == "1")

    # 8 '20' 跨年有 TC08
    r = proc("20990908")
    rec("'20c' code=1(TC08 反证放行)", r.get("appCode") == 1, str(r.get("errMsg")))
    rec("'20c' TC90 '3'", one("SELECT atb90r FROM tc90 WHERE atc900=20990861") == "3")

    # 9 '21'
    r = proc("20990909")
    rec("'21' code=1", r.get("appCode") == 1, str(r.get("errMsg")))
    rec("'21' TC90 CASE-ELSE 支+全列覆写", one(
        "SELECT aaa301::text||'/'||aae00b||'/'||aaa203::text||'/'||aaa204::text||'/'||bbb001||'/'||aac012 "
        "FROM tc90 WHERE atc900=20990863") == "/".join(["9999", "B000098", "209903", "209901", "20990999", "1"])
        or [dec(one("SELECT " + c + " FROM tc90 WHERE atc900=20990863")) for c in
            ("aaa301", "aae00b", "aaa203", "aaa204", "bbb001", "aac012")]
        == [dec(x) for x in ("9999", "B000098", "209903", "209901", "20990999", "1")],
        str([one("SELECT " + c + " FROM tc90 WHERE atc900=20990863") for c in
            ("aaa301", "aae00b", "aaa203", "aaa204", "bbb001", "aac012")]))
    rec("'21' TC90_LIST 无条件年月组(aaa201_)", [dec(one("SELECT " + c + " FROM tc90_list WHERE ikey=209908631"))
        for c in ("aaa301", "aae00b", "aaa203", "aac012")]
        == [dec(x) for x in ("9999", "B000098", "209902", "1")],
        str([one("SELECT " + c + " FROM tc90_list WHERE ikey=209908631") for c in ("aaa301", "aae00b", "aaa203", "aac012")]))

    # 10 '22a' 已计费(202412 字典序双过往)
    r = proc("20990910")
    rec("'22a' code=1", r.get("appCode") == 1)
    rec("'22a' 字典序已计费: 新'3'/'1' 旧'5'/'0'", one(
        "SELECT string_agg(atb90r||'/'||aae100, ',' ORDER BY atc900) FROM tc90 WHERE atc900 IN (20990864,20990865)")
        == "3/1,5/0")

    # 11 '22b' 未计费(209912)
    r = proc("20990911")
    rec("'22b' code=1", r.get("appCode") == 1)
    rec("'22b' 字典序未计费: 双'3' 新'0' 旧'1'", one(
        "SELECT string_agg(atb90r||'/'||aae100, ',' ORDER BY atc900) FROM tc90 WHERE atc900 IN (20990866,20990867)")
        == "3/0,3/1")

    # 12 '24'
    r = proc("20990912")
    rec("'24' code=1", r.get("appCode") == 1)
    rec("'24' 二级单位三列", one("SELECT atb90r||'/'||aab001_1||'/'||id_1||'/'||aab004_1 "
        "FROM tc90 WHERE atc900=20990869") == "3/20990868/探针ID/调转目标单位")

    # 13 '25'
    r = proc("20990913")
    rec("'25' code=1", r.get("appCode") == 1)
    rec("'25' AC01 贯穿", one("SELECT aac002||'/'||aac003 FROM ac01 WHERE aac001=20990983")
        == "22018319990101996/审核探针员改")
    rec("'25' TC90/TC93 贯穿", one("SELECT aac002 FROM tc90 WHERE atc900=20990859") == "22018319990101996"
        and one("SELECT aac003 FROM tc93 WHERE atc930=20990871") == "审核探针员改")

    # 14 '26'
    r = proc("20990914")
    rec("'26' code=1", r.get("appCode") == 1)
    rec("'26' 在册行'1'/'3'+原行'0'/'5'+备注追加", one(
        "SELECT string_agg(ikey||':'||aae100||atb90r||aae013, ',' ORDER BY ikey) FROM tc90_list "
        "WHERE ikey IN (209908721,209908722)")
        == "209908721:13备注X,209908722:05备注Y|因结算单元调转而终止")
    rec("'26' TC90 调转五列", one("SELECT aab001||'/'||aab004||'/'||atb930||'/'||atc90x||'/'||atb900 "
        "FROM tc90 WHERE atc900=20990873") == "20990868/调转目标单位/20990872/209906/1")

    # 15 YDSH 六支
    r = proc("20990920,20990921,20990922,20990923,20990924,20990925")
    rec("YDSH 六支 code=1", r.get("appCode") == 1, str(r.get("errMsg")))
    rec("YDSH 六支盖章", one("SELECT count(*) FROM tb91 WHERE atb910 BETWEEN 20990920 AND 20990925 AND atb912='3'") == "6")

    # 16 '51' 恒 -1 + 回滚净效(尾链盖章不落)
    r = proc("20990926")
    rec("'51' -1+ORA-01403 消息面", r.get("appCode") == -1 and r.get("errMsg") ==
        "退费审核失败，错误信息：ORA-01403: 未找到任何数据，请将错误信息发给维护工程师", str(r.get("errMsg")))
    rec("'51' 回滚: TB91 尾链不盖章", one("SELECT atb912 FROM tb91 WHERE atb910=20990926") == "1")

    # 17 混序
    r = proc("20990926,20990920")
    rec("混序 '51' 在前 -1 被吞(子过程入口置1)", r.get("appCode") == 1, str(r.get("errMsg")))
    r = proc("20990920,20990926")
    rec("混序 '51' 在后 终态 -1", r.get("appCode") == -1, str(r.get("errMsg")))

    # 18 查无键
    r = proc("20990999")
    rec("查无键 主 OTHERS 空 TB91 主键面", r.get("appCode") == -1 and r.get("errMsg") ==
        "生成费用清单出错，错误信息：ORA-01403: 未找到任何数据，(TB91主键)请将错误信息发给维护工程师", str(r.get("errMsg")))

    cleanup()
    bad = preflight()
    rec("清场零残留", not bad, str(bad))

    print(f"\n==== bc57 审核中枢 e2e: {len(PASS)} 绿 / {len(FAIL)} 红 ====")
    if FAIL:
        print("失败:", FAIL)
        sys.exit(1)


if __name__ == "__main__":
    import sys
    main()
