#!/usr/bin/env python3
"""桥单136 e2e: 到账认领链(td/l/d 工作台化)+到账删除(tdly doDel 移植)+/arrivals aae011 收敛。
调用序列: hire-batch→校验→提交→审核通过 夹具合同(同 wb_flow_smoke ②③ 范式, 动态日期)
  → tb97 夹具直插(仅 atb970 NOT NULL; 隔离号段 max+97000000)
  → 认领查询/员工查询/确认(守卫+八列回填+atb976=2)/结算门匹配/取消(守卫+八列清空)/删除(守卫+逻辑删)
  → arrivals aae011 隔离 → tb97 夹具物理清场(合同留置同 smoke 先例)。
旧行为锚: tdld_cont.js:64-88(双查询)/100-151(doCon)/153-190(doDel), tdly_cont.js:94-110(doDel)。"""
import json
import subprocess
import urllib.request
import urllib.parse
import urllib.error
from datetime import date, timedelta

BASE = "http://localhost:8080"
CM = date.today().strftime("%Y%m")
NM = (date.today().replace(day=28) + timedelta(days=7)).strftime("%Y%m")
D1 = date.today().strftime("%Y-%m-01")


def sql(q):
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-tAc", q],
                       capture_output=True, text=True, env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    if r.returncode != 0:
        raise RuntimeError(f"SQL 失败: {r.stderr.strip()}\n{q[:200]}")
    return (r.stdout or "").strip()


def post(path, body):
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=60))


def get(path):
    return json.load(urllib.request.urlopen(BASE + path, timeout=60))


def proc(name, body):
    r = post("/proc/" + urllib.parse.quote(name), body)
    assert r.get("appCode") == 1, (name, r)
    return r


def post_expect_400(path, body, expect_msg):
    """守卫=旧 showMsg 文案 verbatim 经 WbReject→400 {"error","code":-30004}"""
    try:
        post(path, body)
    except urllib.error.HTTPError as e:
        payload = json.load(e)
        assert expect_msg in payload.get("error", ""), (path, payload)
        assert payload.get("code") == -30004, payload
        return payload
    raise AssertionError(f"{path} 应被守卫拒绝(未拒)")


N = [0]
def ok(msg):
    N[0] += 1
    print(f"✓ {msg}")


W = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2, 1]
CK = "10X98765432"
seq = 950
ID18 = "22010219961105" + f"{seq:03d}"
ID18 += CK[sum(int(ID18[i]) * W[i] for i in range(17)) % 11]
while sql(f"SELECT COUNT(*) FROM ac01 WHERE aac002='{ID18}'") not in ("0", ""):
    seq += 1
    b = "22010219961105" + f"{seq:03d}"
    ID18 = b + CK[sum(int(b[i]) * W[i] for i in range(17)) % 11]
NAME = "到账认领e2e"

# ===== 夹具合同: 新签导入→审核通过(atb90r=3, 同 wb_flow_smoke ②③ 范式) =====
r = post("/wb/hire-batch", {
    "aac002": ID18, "aac003": NAME, "aae00p": "1-派遣", "atb930": 37312, "atb900": 58332,
    "aab001": 151, "atc90a": "1-固定期限", "atc90c": D1, "atc90d": "2028-11-01",
    "atc905": "6800", "aae002": CM, "aaa401": "1-是",
    "aaa100": "220100000000-吉林省长春市", "aaa203": CM,
    "aaa301": "6800", "aab004": "长春市夹具单位bc136",
    "aae005": "13000000000", "atc90ax": "2035-12-31", "atc90b": D1,
    "atb90a": "150", "atb90b": "0"})
ace = r["ace100"]
proc("PKG_派遣批量导入.PRC_员工导入校验", {"ace100": str(ace), "aae011": "jiaq"})
proc("PKG_派遣批量导入.PRC_员工导入提交", {"ace100": str(ace), "aae011": "jiaq"})
atc900 = int(sql(f"SELECT atc900 FROM tc90 WHERE aac002='{ID18}' LIMIT 1"))
queue = get("/wb/audit-queue")
row = next(x for x in queue if x["atc900"] == atc900)
post("/interaction/" + urllib.parse.quote("REQ-tdbf__dialog_xinqcl-commit"), {
    "tc90": {"atc900": row["atc900"], "atb90r": "3", "bae011": "jiaq", "bae017": "4101",
             "bae019": "贾悫", "bae020": "吉林省彩虹人才开发咨询服务有限公司", "bae022": "410100000000"},
    "tb91": {"atb910": row["atb910"], "atb91z": row["atc900"], "atb911": "20", "atb912": "3",
             "bae036": "2026-12-04T09:00:00", "bae011": "jiaq", "bae017": "4101",
             "bae019": "贾悫", "bae020": "吉林省彩虹人才开发咨询服务有限公司", "bae022": "410100000000"}})
assert sql(f"SELECT atb90r FROM tc90 WHERE atc900={atc900}") == "3"
ok(f"夹具合同审核通过 atc900={atc900} (atb90r=3)")

# 契约视图行存在(认领八列来源)
v = sql(f"SELECT atc900 FROM v_tc90_tb90_tb93 WHERE atc900={atc900}")
assert v, "契约视图 v_tc90_tb90_tb93 缺夹具行"
ok(f"v_tc90_tb90_tb93 含契约 {atc900}")

# ===== tb97 夹具: 隔离号段直插 4 行(a=干净待认 b=已核销守卫行 c=干净已认 d=已核销删除行) =====
base_id = int(sql("SELECT COALESCE(MAX(atb970),0) FROM tb97")) + 97000000
ids = [base_id + i for i in range(1, 5)]
A, B, C, D = ids
today = date.today().strftime("%Y-%m-%d")
for i, (i_id, atb972, atb976, aae011) in enumerate([
        (A, 0, "1", "jiaq"), (B, 500, "1", "jiaq"), (C, 0, "2", "jiaq"), (D, 800, "2", "jiaq")]):
    sql(f"""INSERT INTO tb97 (atb970, atb974, aab004, atb971, atb972, atb973, atb976,
            aae011, aae036, dstatus, atc900)
            VALUES ({i_id}, '{today}', 'bc136夹具{i}', 100, {atb972}, {100 + atb972},
            '{atb976}', '{aae011}', now() - interval '{10 - i} minute', '1', -1)""")
ok(f"tb97 夹具 4 行直插 (隔离段 {base_id}+1..4)")

try:
    # ===== ① 认领查询面: 条件忠实 tdld_cont.js:82-88 (atb976='1' and atb973>0 and dstatus='1')
    # 旧行为: 已核销行(atb972>0)不预过滤——守卫只在确认时拦(tdld_cont.js:124), 池查询原样可见 =====
    pool = get("/wb/claim-list")
    pa = [x for x in pool if x["atb970"] == A]
    pb = [x for x in pool if x["atb970"] == B]
    assert pa and pb, (pa, pb)
    assert pa[0]["atb976"] == "1"
    assert not any(x["atb970"] in (C, D) for x in pool), "atb976='2' 行不应入池"
    ok("claim-list 命中 A+B(已核销行不预过滤=旧条件忠实); C/D(已认)不在池")

    # ===== ② claim-emp: 身份证精确+姓名模糊, 行0=契约 (旧 qs_aac002→V 行0) =====
    emp = get("/wb/claim-emp?kw=" + urllib.parse.quote(ID18))
    assert emp and emp[0]["atc900"] == atc900 and emp[0]["aac003"] == NAME, emp[:2]
    emp2 = get("/wb/claim-emp?kw=" + urllib.parse.quote(NAME))
    assert any(x["atc900"] == atc900 for x in emp2), "姓名模糊未命中"
    ok(f"claim-emp 身份证精确命中+姓名模糊命中 (契约 {atc900})")

    # ===== ③ 确认守卫: 已核销行 B →「进行确认操作!」(tdld_cont.js:124 verbatim) =====
    post_expect_400("/wb/claim-confirm",
                    {"aae011": "jiaq", "atc900": atc900, "atb970s": [A, B]},
                    "被选中的到账信息中存在已经核销的，进行确认操作!")
    row_b = sql(f"SELECT atb976||'/'||COALESCE(atc900::text,'NULL') FROM tb97 WHERE atb970={B}")
    assert row_b == "1/-1", f"守卫拦截后 B 被改动: {row_b}"
    ok("确认守卫拦截 B(atb972>0) 且未写任何行(整体事务语义)")

    # ===== ④ 确认成功: 八列回填+atb976='2' (tdld_cont.js:128-136 序列) =====
    rr = post("/wb/claim-confirm", {"aae011": "jiaq", "atc900": atc900, "atb970s": [A]})
    assert rr.get("updated") == 1, rr
    got = sql(f"""SELECT atb976||'|'||COALESCE(atc900::text,'N')||'|'||COALESCE(atb930::text,'N')
        ||'|'||COALESCE(atb931,'N')||'|'||COALESCE(aac001::text,'N')||'|'||COALESCE(aac003,'N')
        ||'|'||COALESCE(aac002,'N')||'|'||COALESCE(aaa030::text,'N')||'|'||COALESCE(aaa031,'N')
        FROM tb97 WHERE atb970={A}""").split("|")
    assert got[0] == "2", got
    assert got[1] == str(atc900) and got[5] == NAME and got[6] == ID18, got
    vc = sql(f"""SELECT COALESCE(atb930::text,'N')||'|'||COALESCE(atb931,'N')||'|'||
        COALESCE(aac001::text,'N')||'|'||COALESCE(aaa030::text,'N')||'|'||COALESCE(aaa031,'N')
        FROM v_tc90_tb90_tb93 WHERE atc900={atc900}""").split("|")
    assert got[2:5] == vc[0:3] and got[7:10] == vc[3:6], (got, vc)
    ok(f"确认: A 八列回填与契约视图逐列一致, atb976='2' (atc900={got[1]}, {NAME})")

    # ===== ⑤ 结算到账门匹配 (费用结算 dump:967-995: dstatus='1' and atb973>0 and atb930/aac001 对位) =====
    gate = sql(f"""SELECT COUNT(*) FROM tb97 t WHERE t.dstatus='1' AND t.atb973>0
        AND t.atb930=(SELECT v.atb930 FROM v_tc90_tb90_tb93 v WHERE v.atc900={atc900})
        AND t.aac001=(SELECT v.aac001 FROM v_tc90_tb90_tb93 v WHERE v.atc900={atc900})
        AND t.atb970={A}""")
    assert gate == "1", f"结算门未匹配认领后行: {gate}"
    ok("结算门匹配: 认领后行满足 dstatus=1+atb973>0+atb930/aac001 对位 (回执135 发现5 立项理由闭合)")

    # 已认领面出现 A (tdld_cont.js:64-79 doQuery atb976='2'; C/D 夹具本身='2' 也在面=正常)
    cl = get("/wb/claimed-list")
    assert any(x["atb970"] == A for x in cl), "A 确认后未出现在已认面"
    assert not any(x["atb970"] == B for x in cl), "B(atb976='1') 不应在已认面"
    ok("claimed-list 含 A(确认后可见); B(池态)不在已认面")

    # ===== ⑥ 取消守卫: 已核销行 D →「无法批量取消!」(tdld_cont.js:171 verbatim) =====
    post_expect_400("/wb/claim-unconfirm", {"aae011": "jiaq", "atb970s": [A, D]},
                    "被选中的到账信息中存在已经核销的，无法批量取消!")
    assert sql(f"SELECT atb976 FROM tb97 WHERE atb970={A}") == "2", "守卫拦截后 A 被改动"
    ok("取消守卫拦截 D(atb972>0) 且 A 未被改动")

    # ===== ⑦ 取消成功: atc900=-1+八列 NULL+atb976='1' (tdld_cont.js:174-182 序列, ''=NULL) =====
    rr = post("/wb/claim-unconfirm", {"aae011": "jiaq", "atb970s": [A]})
    assert rr.get("updated") == 1, rr
    got = sql(f"""SELECT atb976||'|'||COALESCE(atc900::text,'N')||'|'||
        COALESCE(atb930::text,'NN')||'|'||COALESCE(atb931,'NN')||'|'||COALESCE(aac001::text,'NN')
        ||'|'||COALESCE(aac003,'NN')||'|'||COALESCE(aac002,'NN')||'|'||COALESCE(aaa030::text,'NN')
        ||'|'||COALESCE(aaa031,'NN') FROM tb97 WHERE atb970={A}""").split("|")
    assert got[0] == "1" and got[1] == "-1", got
    assert all(g in ("NN", "N") for g in got[2:]), got  # 八列全 NULL(Oracle ''=NULL 仿真)
    assert any(x["atb970"] == A for x in get("/wb/claim-list")), "取消后未回待认池"
    ok("取消确认: atc900=-1 哨兵+八列全 NULL+atb976='1' 回池")

    # ===== ⑧ 删除守卫: 已核销行 B →「无法批量删除!」(tdly_cont.js:103 verbatim, 无 dstatus 限定) =====
    post_expect_400("/wb/arrival-delete", {"aae011": "jiaq", "atb970s": [A, B]},
                    "被选中的到账信息有的已核销欠费，无法批量删除!")
    assert sql(f"SELECT dstatus FROM tb97 WHERE atb970={A}") == "1", "守卫拦截后 A 被改动"
    ok("删除守卫拦截 B(atb972>0, 无 dstatus 限定=tdly 与 tdld 守卫不同源)")

    # ===== ⑨ 删除成功: dstatus='-1' 逻辑删, 池不再见 =====
    rr = post("/wb/arrival-delete", {"aae011": "jiaq", "atb970s": [A]})
    assert rr.get("updated") == 1, rr
    assert sql(f"SELECT dstatus FROM tb97 WHERE atb970={A}") == "-1"
    assert not any(x["atb970"] == A for x in get("/wb/claim-list")), "删除后仍在池"
    ok("删除: dstatus='-1' 逻辑删, claim-list 不再含 A (铁律8)")

    # ===== ⑩ /arrivals aae011 隔离 (tdly_cont.js:23 硬过滤; 缺=不见数) =====
    arr = get("/wb/arrivals?aae011=jiaq")
    # 夹具 C/D 仍 dstatus='1' aae011='jiaq'
    assert any(x["atb970"] == C for x in arr), "arrivals 未含本经办人行"
    arr2 = get("/wb/arrivals?aae011=zzz_absent")
    assert arr2 == [], f"异经办人应不见数: {arr2}"
    arr3 = get("/wb/arrivals")
    assert arr3 == [], "缺 aae011 参数应不见数"
    ok("arrivals 隔离: 本经办人可见/异经办人空/缺参数空")
finally:
    # ===== 清场: tb97 夹具物理删(测试夹具, 合同留置同 smoke 先例) =====
    idlist = ",".join(str(i) for i in ids)
    sql(f"DELETE FROM tb97 WHERE atb970 IN ({idlist})")
    left = sql(f"SELECT COUNT(*) FROM tb97 WHERE atb970 IN ({idlist}) OR aab004 LIKE 'bc136夹具%'")
    assert left == "0", f"清场残留 {left}"
    print(f"清场 OK: tb97 夹具 {len(ids)} 行删净 (合同 atc900={atc900} 留置)")

print(f"\n共 {N[0]} 断言组全绿 — e2e_bc136 通过")
