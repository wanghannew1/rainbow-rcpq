#!/usr/bin/env python3
"""e2e_bc50_tax_baopan.py — BC-07 报盘族 3 过程 + BC-12 税收导入比对族 3 过程 新旧同判 (桥单 20261130-050)。

对象: PKG_税务接口 报盘方向(人员增减/薪金报盘/一次性奖金报盘, 3参)
  + PKG_税务税收导入(导入校验 1参/导入提交 2参/数据比对 2参) + tdcj 确认写面(DC 框架审计)。
夹具: 与旧侧探针 SupBaopanOld 逐字同源(隔离户头 aaa030=999001 — 生产户头 1 会全单元重算
  4.7 万行, 探针实证; ab01@20990983/atb930=20990981/atc900=20990805/07/09; 人=报盘探针员A/B卷50;
  批次 ace100=20990931; 隔离年月 2099xx; TC32 反查月 209905)。
判据: 旧侧基线 work/bc50_old_probe.txt(附件 053) 逐值同判 — 三游标增减/TC32 反查阻断面/BP02
  无守卫 DELETE+双游标+六列聚合(840=1000-100-50-10)/ABP000 三值/奖金 ABP003>0 才落/
  校验四弹(好行/坏格式/无匹配/重复导入)/提交只吃'3'/比对 BBB002 缺失分支+幂等重跑。
用法: python3 scripts/e2e_bc50_tax_baopan.py
"""
import json
import os
import subprocess
import sys
import urllib.request

PG = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
BASE = "http://localhost:8080"
A030, B301, T930, T900 = 999001, 20990983, 20990981, 20990982
C90A, C90B, C90C = 20990805, 20990807, 20990809
NM_A, NM_B = "报盘探针员A卷50", "报盘探针员B卷50"
BATCH, YM, PREV, YEAR = 20990931, "209906", "209905", "2099"

W = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2, 1]
CK = "10X98765432"

PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(("✅" if ok else "❌"), name, ("— " + detail if detail else ""))


def dec(v):
    """数值串归一: 840.00≡840"""
    from decimal import Decimal as D
    if v is None: return None
    try:
        d = D(str(v)).normalize()
        return str(d.quantize(1)) if d == d.to_integral_value() else str(d)
    except Exception: return str(v)


def id_full(base17):
    s = sum(int(base17[i]) * W[i] for i in range(17))
    return base17 + CK[s % 11]


def sql(q):
    r = subprocess.run(["psql", PG, "-tAc", q], capture_output=True, text=True)
    return (r.stdout or "").strip()


def sql_rows(q):
    out = sql(f"SELECT coalesce(string_agg(row_to_json(t)::text, E'\\n' ORDER BY 1), '') FROM ({q}) t")
    return [json.loads(l) for l in out.splitlines() if l.strip()]


def dump(label, table, where, outfile):
    rows = sql_rows(f"SELECT * FROM {table} WHERE {where} ORDER BY 1")
    with open(outfile, "a", encoding="utf-8") as f:
        for r in rows:
            f.write(f"[{label}] {table}: {json.dumps(r, ensure_ascii=False)}\n")
        f.write(f"[{label}] ROWS={len(rows)}\n")
    return rows


def proc(name, params):
    from urllib.parse import quote
    req = urllib.request.Request(BASE + "/proc/" + quote(name, safe=""),
                                 data=json.dumps(params).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def post(path, body):
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def clone(table, where, overrides):
    row = sql_rows(f"SELECT * FROM {table} WHERE {where}")[0]
    row.update(overrides)
    cols, vals = [], []
    for k, v in row.items():
        cols.append(k)
        vals.append("NULL" if v is None else "'" + str(v).replace("'", "''") + "'")
    sql(f"INSERT INTO {table} ({','.join(cols)}) VALUES ({','.join(vals)})")


def main():
    ROWDUMP = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                           "work", "bc50_tax_baopan_rowdump_new.txt")
    open(ROWDUMP, "w").close()
    id_a, id_b = id_full("22018319990101995"), id_full("22018319990101999")

    # 预检(残渣=重跑撞行)
    pre = [sql(q) for q in [
        f"SELECT COUNT(*) FROM aa03 WHERE aaa030={A030}",
        f"SELECT COUNT(*) FROM ab01 WHERE aab001={B301}",
        f"SELECT COUNT(*) FROM tb93 WHERE atb930={T930}",
        f"SELECT COUNT(*) FROM tc90 WHERE atb930={T930}",
        f"SELECT COUNT(*) FROM tc93 WHERE atb930={T930}",
        f"SELECT COUNT(*) FROM tc8m WHERE atb930={T930}",
        f"SELECT COUNT(*) FROM tc30_bp01 WHERE aaa030={A030}",
        f"SELECT COUNT(*) FROM tc30_bp02 WHERE aaa030={A030}",
        f"SELECT COUNT(*) FROM tc30_bp03 WHERE aaa030={A030}",
        f"SELECT COUNT(*) FROM tc93_ssbp WHERE ace100={BATCH}",
        f"SELECT COUNT(*) FROM tc93_db WHERE aac003 IN ('{NM_A}','{NM_B}')",
        f"SELECT COUNT(*) FROM tc32 WHERE atc320=20990999"]]
    if any(v not in ("0", "") for v in pre):
        rec("PREFLIGHT", False, f"残渣={pre}")
        return

    # 夹具(与旧探针逐字同源)
    sql(f"INSERT INTO aa03 (aaa030, aaa031) VALUES ({A030}, '报盘探针户头卷50')")
    sql(f"INSERT INTO ab01 (aab001, aaa030, aaa031) VALUES ({B301}, {A030}, '报盘探针户头卷50')")
    sql(f"INSERT INTO tb93 (atb930, atb900, atb931, aab001) VALUES ({T930}, {T900}, '报盘探针单元卷50', {B301})")
    ins_tc90 = ("INSERT INTO tc90 (atc900, aac001, aac003, aac002, aab001, aab004, atb930, atb900, atb90r, "
                "aae002, aae003, aae00p, atc90c, atc90i, bbb001, bbb002, atc90av, aac004, aac006, aae005) VALUES "
                "({atc900}, {aac001}, '{nm}', '{id}', {b301}, '报盘探针单元卷50', {t930}, {t900}, '{r5}', "
                "'209901', '209901', '1', '{c90c}', {c90i}, '01', '{bbb002}', {av}, '1', '1999-01-01', '13000000000')")
    sql(ins_tc90.format(atc900=C90A, aac001=C90A, nm=NM_A, id=id_a, b301=B301, t930=T930, t900=T900,
                        r5="3", c90c="2099-01-15", c90i="NULL", bbb002="103", av="NULL"))
    sql(ins_tc90.format(atc900=C90B, aac001=C90B, nm=NM_B, id=id_b, b301=B301, t930=T930, t900=T900,
                        r5="5", c90c="2099-01-15", c90i="'2099-01-15'", bbb002="103", av="209908"))
    sql(ins_tc90.format(atc900=C90C, aac001=C90C, nm=NM_A, id=id_a, b301=B301, t930=T930, t900=T900,
                        r5="5", c90c="2099-01-15", c90i="'2099-01-15'", bbb002="103", av="NULL"))
    sql(f"""INSERT INTO tc93 (atc930, atc900, aac003, aac002, aac001, aab001, atb930, atb900, aae002,
        aae214, atc931, atc93k, atc93aa, atc93be, atc93bd, atc93w4, atc93w21, baa001, baa002,
        baa003, caa002, atc93d, aae011) VALUES
        (20990851, {C90A}, '{NM_A}', '{id_a}', {C90A}, {B301}, {T930}, {T900}, {YM},
         '1', {YM}, 10, 1000, 100, 50, 7, 3, 11, 12, 13, 14, 450, 'jiaq')""")
    sql(f"""INSERT INTO tc93 (atc930, atc900, aac003, aac002, aac001, aab001, atb930, atb900, aae002,
        aae214, atc931, atc93k, atc93aa, atc93be, atc93bd, atc93w4, atc93w21, baa001, baa002,
        baa003, caa002, atc93d, aae011) VALUES
        (20990853, {C90B}, '{NM_B}', '{id_b}', {C90B}, {B301}, {T930}, {T900}, {YM},
         '1', NULL, 0, 800, NULL, NULL, NULL, NULL, 21, 22, 23, 24, 600, 'jiaq')""")
    clone("tc8m", "atc8m0 = (SELECT max(atc8m0) FROM tc8m)",
          {"atc8m0": 20990860, "atb930": T930, "atb931": "报盘探针单元卷50", "aab001": B301,
           "atc8g7": int(YM), "aaa030": A030, "atc931": int(YM), "aae011": "jiaq"})
    sql(f"""INSERT INTO tc93_db (id, aac003, aac002, aae002, aac001, atb900, atb930, atb931, ssje, atc93d, bdce, aae214)
        VALUES (209909399, '{NM_B}', '{id_b}', {YEAR}, {C90B}, {T900}, {T930}, '报盘探针单元卷50', 1, 0, 1, '1')""")
    rec("夹具", True, f"隔离户头 aaa030={A030} 全套 + 3 合同 + 2 TC93 + TC8M + 重复导入桩")

    # ═══ ① 人员增减: 三游标(合同增员+工资增员+合同减员) ═══
    r = proc("PKG_税务接口.PRC_税务人员增减", {"aaa030": str(A030), "aae002": YM, "aae011": "jiaq"})
    bp01 = dump("增减-BP01", "tc30_bp01", f"aaa030={A030}", ROWDUMP)
    z = [x for x in bp01 if x.get("atc30z") == "1"]
    j = [x for x in bp01 if x.get("atc30z") == "2"]
    ok = (r.get("appCode") == 1 and len(bp01) == 4 and len(z) == 2 and len(j) == 2
          and all(x.get("abp006") == "正常" for x in z)
          and all(x.get("abp006") == "非正常" for x in j)
          and all(x.get("aac001") == C90A for x in z)
          and sorted(x["aac001"] for x in j) == [C90B, C90C]
          and z[0].get("abp004") == "1" and z[0].get("abp005") == "1999/01/01"
          and z[0].get("abp009") == "2099-01-15" and z[0].get("abp002") == "居民身份证"
          and z[0].get("abp003") == "中国" and z[0].get("abp007") == "雇员"
          and j[0].get("abp00a") == "2099-01-15"
          and z[0].get("aae011") == "jiaq" and z[0].get("aae019") == "贾悫"
          and z[0].get("baz001") and z[0].get("baz002") and z[0].get("id"))
    rec("人员增减-三游标", ok,
        f"appCode={r.get('appCode')} BP01={len(bp01)}(应4: 合同增+工资增 C90A×2/减员 C90B,C90C) "
        f"增[006={z[0].get('abp006')},004={z[0].get('abp004')},005={z[0].get('abp005')},009={z[0].get('abp009')}] "
        f"减[006={j[0].get('abp006')},00a={j[0].get('abp00a')}] 配号 baz001={z[0].get('baz001')}")

    # TC32 反查: 置上月'正常'行 → 重跑增员游标被阻断(减员不受扰)
    sql(f"INSERT INTO tc32 (atc320, aae002, aac001, aac002, aac003, ryzt) VALUES (20990999, {PREV}, {C90A}, '{id_a}', '{NM_A}', '正常')")
    r = proc("PKG_税务接口.PRC_税务人员增减", {"aaa030": str(A030), "aae002": YM, "aae011": "jiaq"})
    bp01b = dump("增减反查-BP01", "tc30_bp01", f"aaa030={A030}", ROWDUMP)
    jb = [x for x in bp01b if x.get("atc30z") == "2"]
    ok = (r.get("appCode") == 1 and len(bp01b) == 2 and len(jb) == 2
          and all(x.get("aac001") == C90C or x.get("aac001") == C90B for x in bp01b))
    rec("人员增减-TC32反查", ok,
        f"appCode={r.get('appCode')} 重跑 BP01={len(bp01b)}(应2: 增员 C90A 全阻断/减员不受扰)")

    # ═══ ② 薪金报盘: BP02 无守卫 DELETE + 双游标 + 六列聚合 ═══
    r = proc("PKG_税务接口.PRC_税务薪金报盘", {"aaa030": str(A030), "aae002": YM, "aae011": "jiaq"})
    bp02 = dump("薪金盘-BP02", "tc30_bp02", f"aaa030={A030}", ROWDUMP)
    ra = [x for x in bp02 if x.get("atc900") == C90A]
    rb = [x for x in bp02 if x.get("atc900") == C90B]
    ok = (r.get("appCode") == 1 and len(bp02) == 2 and len(ra) == 1 and len(rb) == 1
          and ra[0].get("abp000") == "1" and rb[0].get("abp000") == "1"
          and dec(ra[0].get("abp003")) in ("840", "840.0", "840.00")
          and dec(ra[0].get("abp004")) == "10"
          and dec(ra[0].get("abp005")) == "11" and dec(ra[0].get("abp006")) == "12"
          and dec(ra[0].get("abp007")) in ("13", "13.0") and dec(ra[0].get("abp008")) in ("14", "14.0")
          and dec(rb[0].get("abp003")) in ("800", "800.0", "800.00") and dec(rb[0].get("abp004")) in ("0", "0.0")
          and dec(rb[0].get("abp005")) in ("21", "21.0") and dec(rb[0].get("abp008")) in ("24", "24.0")
          and ra[0].get("aae013") == "报盘探针单元卷50" and rb[0].get("aae013") == "报盘探针单元卷50")
    rec("薪金报盘-双游标", ok,
        f"appCode={r.get('appCode')} BP02={len(bp02)}(应2: 主游标 C90A+次游标 C90B@atc90av=209908) "
        f"A[000={ra[0].get('abp000')},003={ra[0].get('abp003')},004={ra[0].get('abp004')},005~008="
        f"{ra[0].get('abp005')},{ra[0].get('abp006')},{ra[0].get('abp007')},{ra[0].get('abp008')}] "
        f"B[003={rb[0].get('abp003')},004={rb[0].get('abp004')}]")

    # ═══ ③ 一次性奖金报盘: ATC90C∈月 + ATC93K>0 才落 ═══
    sql(f"UPDATE tc90 SET atc90c='2099-06-15' WHERE atc900={C90A}")
    r = proc("PKG_税务接口.PRC_税务一次性奖金报盘", {"aaa030": str(A030), "aae002": YM, "aae011": "jiaq"})
    bp03 = dump("奖金盘-BP03", "tc30_bp03", f"aaa030={A030}", ROWDUMP)
    ok = (r.get("appCode") == 1 and len(bp03) == 1 and bp03[0].get("atc900") == C90A
          and dec(bp03[0].get("abp003")) == "10")
    rec("奖金报盘-ABP003>0", ok,
        f"appCode={r.get('appCode')} BP03={len(bp03)}(应1: C90A ATC90C∈月+ATC93K=10>0) "
        f"abp003={bp03[0].get('abp003') if bp03 else None}(应10)")
    sql(f"UPDATE tc90 SET atc90c='2099-01-15' WHERE atc900={C90A}")

    # ═══ ④ BC-12 导入校验: 好行/坏格式/无匹配/重复导入 四弹 ═══
    ins = ("INSERT INTO tc93_ssbp (id, ace100, aac003, aac002, s_date, sslb, ssje) VALUES ")
    sql(ins + f"(2099093101, {BATCH}, '{NM_A}', '{id_a}', '2099-03-15', '养老', 500)")
    sql(ins + f"(2099093102, {BATCH}, '{NM_A}', '{id_a}', '2099-99-99', '养老', 100)")
    sql(ins + f"(2099093103, {BATCH}, '查无此人卷50', '{id_full('22018319990101994')}', '2099-03-15', '养老', 100)")
    sql(ins + f"(2099093104, {BATCH}, '{NM_B}', '{id_b}', '2099-03-15', '养老', 300)")
    r = proc("PKG_税务税收导入.PRC_导入校验", {"ace100": str(BATCH)})
    ssbp = dump("导入校验-SSBP", "tc93_ssbp", f"ace100={BATCH}", ROWDUMP)
    r1 = next(x for x in ssbp if x["id"] == 2099093101)
    r2_ = next(x for x in ssbp if x["id"] == 2099093102)
    r3_ = next(x for x in ssbp if x["id"] == 2099093103)
    r4_ = next(x for x in ssbp if x["id"] == 2099093104)
    exp_msg = "校验完成，共导入【4】条数据，其中【1】条数据符合要求，【3】条数据不符合要求！"
    ok = (r.get("appCode") == 1 and r1.get("ace10a") == "3" and r1.get("year") == "2099"
          and r2_.get("ace10a") == "2" and r2_.get("ace10b") == "税款所属期格式不正确|"
          and r3_.get("ace10a") == "2"
          and (r3_.get("ace10b") or "").startswith("根据姓名和身份证未查询到工资信息")
          and r4_.get("ace10a") == "2" and r4_.get("ace10b") == "已确认数据，不允许重复导入|"
          and r.get("msg") == exp_msg)
    rec("导入校验-四弹", ok,
        f"appCode={r.get('appCode')} 好行={r1.get('ace10a')}/year={r1.get('year')} "
        f"坏格式={r2_.get('ace10b')} 无匹配={r2_.get('ace10b') and r3_.get('ace10b')[:16]}… "
        f"重复={r4_.get('ace10b')} 聚合='{r.get('msg')}'")

    # ═══ ⑤ BC-12 导入提交: 只吃 '3' 行 ═══
    r = proc("PKG_税务税收导入.PRC_导入提交", {"ace100": str(BATCH), "aae011": "jiaq"})
    ss = dump("导入提交-SS", "tc93_ss", f"year='{YEAR}' AND aac003 IN ('{NM_A}','{NM_B}')", ROWDUMP)
    ssbp2 = dump("导入提交-SSBP", "tc93_ssbp", f"ace100={BATCH}", ROWDUMP)
    exp_msg2 = "提交完成，共导入【4】条数据，其中【1】条数据成功，【3】条数据失败！"
    ok = (r.get("appCode") == 1 and len(ss) == 1
          and ss[0].get("aac001") == C90A and ss[0].get("year") == "2099" and ss[0].get("month") == "03"
          and ss[0].get("sslb") == "养老" and dec(ss[0].get("ssje")) == "500"
          and ss[0].get("aae011") == "jiaq" and ss[0].get("aae214") is None
          and next(x for x in ssbp2 if x["id"] == 2099093101).get("ace10a") == "1"
          and r.get("msg") == exp_msg2)
    rec("导入提交-只吃3行", ok,
        f"appCode={r.get('appCode')} SS={len(ss)}(应1: year/month=2099/03 sslb=养老 ssje=500 aac001={C90A}) "
        f"标位1={next(x for x in ssbp2 if x['id']==2099093101).get('ace10a')} 聚合='{r.get('msg')}'")

    # ═══ ⑥ BC-12 数据比对: BBB002 缺失分支 + 人A 正常 + 幂等重跑 ═══
    sql(f"UPDATE tc90 SET bbb002=NULL WHERE atc900 IN ({C90A},{C90B})")
    r = proc("PKG_税务税收导入.PRC_数据比对", {"year": YEAR, "aae011": "jiaq"})
    db0 = dump("比对-DB(银行缺)", "tc93_db", f"aae002={YEAR} AND aac003 IN ('{NM_A}','{NM_B}')", ROWDUMP)
    ok1 = (r.get("appCode") == -1 and r.get("errMsg") == f"{NM_A}发放银行未填写|" and len(db0) == 1
           and db0[0].get("id") == 209909399)  # 仅手工重复导入桩行(人A 因银行缺未落)
    rec("数据比对-银行缺失分支", ok1,
        f"appCode={r.get('appCode')}(应-1) msg='{r.get('errMsg')}'(应 {NM_A}发放银行未填写|)")
    sql(f"UPDATE tc90 SET bbb002='103' WHERE atc900={C90A}")
    r = proc("PKG_税务税收导入.PRC_数据比对", {"year": YEAR, "aae011": "jiaq"})
    db1 = dump("比对-DB(人A过)", "tc93_db", f"aae002={YEAR} AND aac003 IN ('{NM_A}','{NM_B}')", ROWDUMP)
    da = [x for x in db1 if x.get("aac001") == C90A]
    ok = (r.get("appCode") == 1 and len(da) == 1
          and dec(da[0].get("ssje")) == "500" and dec(da[0].get("atc93d")) == "450"
          and dec(da[0].get("bdce")) == "50"
          and da[0].get("isbt") is None and dec(da[0].get("aae214")) == "0"
          and da[0].get("bbb001") == "01" and da[0].get("bbb002") == "103"
          and da[0].get("aae011") == "jiaq")
    rec("数据比对-人A全列", ok,
        f"appCode={r.get('appCode')} DB行 ssje={da[0].get('ssje') if da else None} "
        f"atc93d={da[0].get('atc93d') if da else None} bdce={da[0].get('bdce') if da else None} "
        f"isbt={da[0].get('isbt') if da else None}(空) aae214={da[0].get('aae214') if da else None}(应0) "
        f"银行={da[0].get('bbb002') if da else None}")
    r = proc("PKG_税务税收导入.PRC_数据比对", {"year": YEAR, "aae011": "jiaq"})
    db2 = dump("比对-DB(重跑)", "tc93_db", f"aae002={YEAR} AND aac003 IN ('{NM_A}','{NM_B}')", ROWDUMP)
    ok = r.get("appCode") == 1 and len(db2) == len(db1)
    rec("数据比对-幂等重跑", ok, f"重跑 DB={len(db2)}(应{len(db1)}: DELETE+重算同判)")

    # ═══ ⑦ tdcj 确认写面(DC 框架审计: payload aae011→五件套) ═══
    dbid = sql_rows(f"SELECT id FROM tc93_db WHERE aac001={C90A} AND aae002={YEAR}")[0]["id"]  # 幂等重跑换新 id
    # 交互代码=哈希态, 从注册表按 bean/method 动态解析(AllConfirm)
    reg = json.load(urllib.request.urlopen(BASE + "/interaction/registry", timeout=30))
    items = reg if isinstance(reg, list) else reg.get("interactions", [])
    code_all = next(it["code"] for it in items
                    if "tdcj" in str(it.get("page", "")) and it.get("method") == "AllConfirm")
    r = post("/interaction/" + urllib.parse.quote(code_all), {"year": YEAR, "aae011": "jiaq"})
    row = sql_rows(f"SELECT * FROM tc93_db WHERE id={dbid}")[0]
    ok = (dec(row.get("aae214")) == "1" and row.get("isbt") == "1"
          and row.get("aae211") == "jiaq" and row.get("aae219") == "贾悫"
          and row.get("aae217") == "4101" and row.get("aae236") is not None)
    rec("tdcj-全部确认+审计五件套", ok,
        f"aae214={row.get('aae214')}(应1) isbt={row.get('isbt')}(应1) "
        f"aae211={row.get('aae211')}/aae219={row.get('aae219')}/aae217={row.get('aae217')} resp={str(r)[:80]}(DC 框架 jiaq 面)")

    # ── 清场(全单元) ──
    for stmt in [
        f"DELETE FROM tc30_bp01 WHERE aaa030={A030}",
        f"DELETE FROM tc30_bp02 WHERE aaa030={A030}",
        f"DELETE FROM tc30_bp03 WHERE aaa030={A030}",
        f"DELETE FROM tc93_ssbp WHERE ace100={BATCH}",
        f"DELETE FROM tc93_ss WHERE year='{YEAR}' AND aac003 IN ('{NM_A}','{NM_B}')",
        f"DELETE FROM tc93_db WHERE aac003 IN ('{NM_A}','{NM_B}') OR id=209909399",
        f"DELETE FROM tc93 WHERE atb930={T930}",
        f"DELETE FROM tc90 WHERE atb930={T930}",
        f"DELETE FROM tc8m WHERE atb930={T930}",
        f"DELETE FROM tb93 WHERE atb930={T930}",
        f"DELETE FROM ab01 WHERE aab001={B301}",
        f"DELETE FROM aa03 WHERE aaa030={A030}",
        "DELETE FROM tc32 WHERE atc320=20990999"]:
        sql(stmt)
    left = [sql(q) for q in [
        f"SELECT COUNT(*) FROM aa03 WHERE aaa030={A030}",
        f"SELECT COUNT(*) FROM ab01 WHERE aab001={B301}",
        f"SELECT COUNT(*) FROM tb93 WHERE atb930={T930}",
        f"SELECT COUNT(*) FROM tc90 WHERE atb930={T930}",
        f"SELECT COUNT(*) FROM tc93 WHERE atb930={T930}",
        f"SELECT COUNT(*) FROM tc8m WHERE atb930={T930}",
        f"SELECT COUNT(*) FROM tc30_bp01 WHERE aaa030={A030}",
        f"SELECT COUNT(*) FROM tc30_bp02 WHERE aaa030={A030}",
        f"SELECT COUNT(*) FROM tc30_bp03 WHERE aaa030={A030}",
        f"SELECT COUNT(*) FROM tc93_ssbp WHERE ace100={BATCH}",
        f"SELECT COUNT(*) FROM tc93_db WHERE aac003 IN ('{NM_A}','{NM_B}') OR id=209909399",
        f"SELECT COUNT(*) FROM tc93_ss WHERE year='{YEAR}' AND aac003 IN ('{NM_A}','{NM_B}')",
        "SELECT COUNT(*) FROM tc32 WHERE atc320=20990999"]]
    rec("清场", all(v == "0" for v in left), f"残={left}")

    n_pass, n_all = len(PASS), len(PASS) + len(FAIL)
    print(f"\n== BC-50 报盘+导入比对 新侧同判 {n_pass}/{n_all} " + ("全绿" if not FAIL else "有 FAIL: " + ",".join(FAIL)))
    sys.exit(0 if not FAIL else 1)


if __name__ == "__main__":
    import urllib.parse
    main()
