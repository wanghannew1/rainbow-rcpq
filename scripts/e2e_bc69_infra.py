#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""桥单 20261201-069 B6-7 基建收官波 e2e (PG 侧 10 件, golden=work/bc69_old.txt).
JOB.PRC_CHECK_TC90 死码结案不在册; F_ID 考据=应用层消费面移植为 /proc.
双跑幂等: 单位树维护=纯发号器(不插行), CREATE_XQ 按 baz001 锁行断言."""
import json
import subprocess
import sys
import urllib.request
import urllib.error
from urllib.parse import quote

PG = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
BASE = "http://localhost:8080"

PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(("✅" if ok else "❌"), name, ("— " + detail if detail else ""))


def sql(q):
    r = subprocess.run(["psql", PG, "-tAc", q], capture_output=True, text=True)
    if r.returncode != 0:
        print("SQL-ERR:", q[:70], r.stderr.strip().splitlines()[:1])
    return (r.stdout or "").strip()


def proc(name, body):
    req = urllib.request.Request(f"{BASE}/proc/{quote(name, safe='')}", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        return {"__http__": e.code}


Z45 = "0" * 45
ID1 = "991" + "0" * 42
ID3 = "991001" + "0" * 39
ID4 = "991002" + "0" * 39
T_ROOT = "000000000000000000000000000000000000000000000"


def cleanup():
    for q in [
        "DELETE FROM tj016 WHERE atj0160=20990991",
        "DELETE FROM tb97 WHERE atb970=209980091",
        "DELETE FROM ab01 WHERE aab001 IN (20991011,20991013,20991014)",
        "DELETE FROM tc90_list WHERE atc900 IN (209941001,209941002)",
        "DELETE FROM tc90 WHERE atc900 IN (209941001,209941002,209941003) OR aab001 IN (20991011,20991013,20991014)",
        "DELETE FROM tc93 WHERE atb930=20993091",
        "DELETE FROM tb93 WHERE atb930=20993091",
    ]:
        sql(q)


def main():
    run = sys.argv[1] if len(sys.argv) > 1 else "run1"
    cleanup()
    print(f"== {run} 清场毕 ==")

    # ---------- Phase A 纯函数面 ----------
    r = proc("PKG_COMMON.SET_PARAM", {"num": 20999999})
    rec("SET_PARAM 回显", r.get("appCode") == 1 and str(r.get("value")) in ("20999999", "20999999.0"),
        json.dumps(r, ensure_ascii=False)[:80])

    r = proc("PKG_COMMON.F_ID", {"p_id": "220183990101303"})
    rec("F_ID 15→18 (golden 精确)", r.get("appCode") == 1 and r.get("value") == "220183199901013035",
        str(r.get("value")))
    r = proc("PKG_COMMON.F_ID", {"p_id": "220183199901013019"})
    rec("F_ID 18 位原样", r.get("value") == "220183199901013019", str(r.get("value")))
    r = proc("PKG_COMMON.F_ID", {"p_id": "99x"})
    rec("F_ID 3 位原样", r.get("value") == "99x", str(r.get("value")))
    r = proc("PKG_COMMON.F_ID", {"p_id": "22018a990101303"})
    rec("F_ID 15 位含非数字→原值 (内层 catch)", r.get("value") == "22018a990101303", str(r.get("value")))
    r = proc("PKG_COMMON.F_ID", {"p_id": None})
    rec("F_ID null→null", r.get("appCode") == 1 and r.get("value") is None, json.dumps(r, ensure_ascii=False)[:60])

    r = proc("PKG_RCPQ_HM.PRC_GET_ATC90D", {"prm_atc90c": "2099-01-15"})
    rec("GET_ATC90D +24月-1天 (golden 2101-01-14)", r.get("appCode") == 1 and r.get("atc90d") == "2101-01-14",
        json.dumps(r, ensure_ascii=False)[:80])
    r = proc("PKG_RCPQ_HM.PRC_GET_ATC90D", {"prm_atc90c": "2099/01/31"})
    rec("GET_ATC90D 斜杠日期 (golden 2101-01-30)", r.get("appCode") == 1 and r.get("atc90d") == "2101-01-30",
        str(r.get("atc90d")))
    r = proc("PKG_RCPQ_HM.PRC_GET_ATC90D", {"prm_atc90c": "20990X01"})
    rec("GET_ATC90D 坏日期 -1 ORA-01861 面", r.get("appCode") == -1 and r.get("errMsg") ==
        "获取合同终止日期出错，错误信息：ORA-01861: 文字与格式字符串不匹配，请将错误信息发给维护工程师",
        json.dumps(r, ensure_ascii=False)[:110])
    r = proc("PKG_RCPQ_HM.PRC_GET_ATC90D", {"prm_atc90c": None})
    rec("GET_ATC90D null→code=1 恒空 (golden)", r.get("appCode") == 1 and r.get("atc90d") is None,
        json.dumps(r, ensure_ascii=False)[:60])

    # ---------- Phase B 单位树/路径 ----------
    r = proc("PKG_基本信息.PRC_获取节点的路径", {"prm_aab001": "20999999"})
    rec("PATH 查无 -1 面", r.get("appCode") == -1 and r.get("errMsg") == "不符合办理条件，原因为未查询到单位信息",
        json.dumps(r, ensure_ascii=False)[:80])
    r = proc("PKG_基本信息.PRC_单位树维护", {"prm_parentid": "999999998" + "0" * 36})
    rec("TREE 数值父查无 -1 ORA-01403 面", r.get("appCode") == -1 and
        r.get("errMsg") == "单位树节点维护出错! ORA-01403: 未找到任何数据", json.dumps(r, ensure_ascii=False)[:80])
    r = proc("PKG_基本信息.PRC_单位树维护", {"prm_parentid": "99U1" + "0" * 41})
    rec("TREE 非数字父查无 -1 ORA-01403 面 (扫描先于查找止于'1')", r.get("appCode") == -1 and
        r.get("errMsg") == "单位树节点维护出错! ORA-01403: 未找到任何数据", json.dumps(r, ensure_ascii=False)[:80])

    sql(f"INSERT INTO ab01 (aab001,aab00a,aab004,aab019,bae011,aaa030,parentid,id) VALUES "
        f"(20991011,'9901B','统计甲单位B','10','zhuoht',1,'{T_ROOT}','{ID1}')")
    sql(f"INSERT INTO ab01 (aab001,aab00a,aab004,aab019,bae011,aaa030,parentid,id) VALUES "
        f"(20991013,'9903B','统计甲二级B','90','zhuoht',1,'{ID1}','{ID3}')")
    sql(f"INSERT INTO ab01 (aab001,aab00a,aab004,aab019,bae011,aaa030,parentid,id) VALUES "
        f"(20991014,'9904B','统计甲三B','90','zhuoht',1,'{ID1}','{ID4}')")

    r = proc("PKG_基本信息.PRC_获取节点的路径", {"prm_aab001": "20991013"})
    rec("PATH 孙节点 3 段 (golden 精确)", r.get("appCode") == 1 and
        r.get("path") == f"/{T_ROOT}/{ID1}/{ID3}", str(r.get("path"))[:70])
    r = proc("PKG_基本信息.PRC_获取节点的路径", {"prm_aab001": "20991011"})
    rec("PATH 子节点 2 段", r.get("appCode") == 1 and r.get("path") == f"/{T_ROOT}/{ID1}", str(r.get("path"))[:70])

    r = proc("PKG_基本信息.PRC_单位树维护", {"prm_parentid": ID1})
    rec("TREE 兄弟链 +1e39 (golden 991003)", r.get("appCode") == 1 and
        r.get("errMsg") == "生成节点成功!" and r.get("id") == "991003" + "0" * 39,
        json.dumps(r, ensure_ascii=False)[:100])
    r = proc("PKG_基本信息.PRC_单位树维护", {"prm_parentid": ID3})
    rec("TREE 首子链 991001001 (golden)", r.get("appCode") == 1 and r.get("id") == "991001001" + "0" * 36,
        str(r.get("id")))
    # 测试侧期望值: Python 侧过滤纯数字前缀 (PG 侧 ::numeric 会被 99U 等非数字 id 炸,
    # 067 回归实证——超时挟杀清场未跑时残留非数字夹具)
    mp = 0
    for v in sql(f"SELECT DISTINCT substring(id,1,3) FROM ab01 WHERE parentid='{T_ROOT}'").split("\n"):
        if v.isdigit():
            mp = max(mp, int(v))
    r = proc("PKG_基本信息.PRC_单位树维护", {"prm_parentid": T_ROOT})
    exp_root = ("%03d" % (mp + 1)) + "0" * 42
    rec(f"TREE 根 (max前缀{mp}+1 → {exp_root}, golden 992)", r.get("appCode") == 1 and r.get("id") == exp_root,
        str(r.get("id")))
    r = proc("PKG_基本信息.PRC_单位树维护", {"prm_parentid": ID1})
    rec("TREE 复调恒同 (纯发号器不插行)", r.get("id") == "991003" + "0" * 39, str(r.get("id")))

    # ---------- Phase C P_UPDATE_VALUE / P_DELETE ----------
    sql("INSERT INTO tj016 (id,atj0160,atj0161,aae011) VALUES (20990991,20990991,5,'旧经办')")
    r = proc("PKG_COMMON.P_UPDATE_VALUE",
             {"prm_key": "ATJ0160", "prm_id": "20990991", "prm_column": "ATJ0161|AAE011",
              "prm_value": "123|ZZ改", "prm_exp": ""})
    rec("UPD NUMBER+VARCHAR2 双列", r.get("appCode") == 1 and
        sql("SELECT atj0161||'|'||aae011 FROM tj016 WHERE atj0160=20990991") == "123|ZZ改",
        sql("SELECT atj0161||'|'||aae011 FROM tj016 WHERE atj0160=20990991"))
    r = proc("PKG_COMMON.P_UPDATE_VALUE",
             {"prm_key": "ATJ0160", "prm_id": "20990991", "prm_column": "ATJ0161|AAE011",
              "prm_value": "456|ZZ改2", "prm_exp": "'TJ016'"})
    rec("UPD exp='TJ016' 仍生效 (源引号错=死码过滤, golden 456)", r.get("appCode") == 1 and
        sql("SELECT atj0161||'|'||aae011 FROM tj016 WHERE atj0160=20990991") == "456|ZZ改2",
        sql("SELECT atj0161||'|'||aae011 FROM tj016 WHERE atj0160=20990991"))
    r = proc("PKG_COMMON.P_UPDATE_VALUE",
             {"prm_key": "ATJ0160", "prm_id": "20990991", "prm_column": "ATJ0161|AAE011",
              "prm_value": "123", "prm_exp": ""})
    rec("UPD 列值数不等 -1 golden 面", r.get("appCode") == -1 and
        r.get("errMsg") == "更新出错!ORA-20000: 传入的参数可能为空或列数和值数不等! ",
        json.dumps(r, ensure_ascii=False)[:100])
    r = proc("PKG_COMMON.P_UPDATE_VALUE",
             {"prm_key": "ATJ0160", "prm_id": "20990991", "prm_column": "AAE011",
              "prm_value": "2099-01-02 03:04:05.6789", "prm_exp": ""})
    pre = "tj016$UPDATE tj016 set AAE011='2099-01-02 03:04:05.6789' WHERE ATJ0160='20990991'$"
    rec("UPD 超宽单表错误 TABLE$SQL$ face (golden 形状)", r.get("appCode") == -1 and
        str(r.get("errMsg", "")).startswith(pre), json.dumps(r, ensure_ascii=False)[:150])
    rec("UPD 败后行未动 (语句级回滚)", sql("SELECT aae011 FROM tj016 WHERE atj0160=20990991") == "ZZ改2",
        sql("SELECT aae011 FROM tj016 WHERE atj0160=20990991"))

    sql("INSERT INTO tb97 (atb970,aae136,dstatus,atb971) VALUES (209980091,'2099-01-01','ZZ9',777)")
    z99 = [sql(f"SELECT count(1) FROM {t} WHERE dstatus='ZZ9'") for t in ("tb98", "tb99", "tb9a")]
    rec("夹具前置: tb98/tb99/tb9a 无 ZZ9 行", z99 == ["0", "0", "0"], str(z99))
    r = proc("PKG_COMMON.P_UPDATE_VALUE",
             {"prm_key": "DSTATUS", "prm_id": "ZZ9", "prm_column": "AAE136|DSTATUS",
              "prm_value": "2099-01-02 03:04:05.6789|ZZ0", "prm_exp": ""})
    row = sql("SELECT dstatus||'|'||aae136||'|'||atb971::int FROM tb97 WHERE atb970=209980091")
    rec("UPD DATE 分支 take(19) 秒留毫尾弃 (golden)", r.get("appCode") == 1 and
        row.startswith("ZZ0|2099-01-02 03:04:05") and row.endswith("|777"), row)
    rec("UPD 其余 dstatus 表零殃及", [sql(f"SELECT count(1) FROM {t} WHERE dstatus='ZZ0'")
                                   for t in ("tb98", "tb99", "tb9a")] == ["0", "0", "0"], "")

    r = proc("PKG_COMMON.P_DELETE", {"prm_key": "ATJ0160", "prm_id": "20990991", "prm_exp": ""})
    rec("DEL exp 空串→空转 code=1 (NOT IN NULL, golden TJ016AFTER=1)", r.get("appCode") == 1 and
        sql("SELECT count(1) FROM tj016 WHERE atj0160=20990991") == "1", json.dumps(r)[:50])
    r = proc("PKG_COMMON.P_DELETE", {"prm_key": "ATJ0160", "prm_id": "20990991", "prm_exp": "TJ016"})
    rec("DEL exp=TJ016 排除自身仍不删", r.get("appCode") == 1 and
        sql("SELECT count(1) FROM tj016 WHERE atj0160=20990991") == "1", "")
    r = proc("PKG_COMMON.P_DELETE", {"prm_key": "ATJ0160", "prm_id": "20990991", "prm_exp": "ZZZ"})
    rec("DEL exp=ZZZ 排除非在册表→真删", r.get("appCode") == 1 and
        sql("SELECT count(1) FROM tj016 WHERE atj0160=20990991") == "0", "")
    r = proc("PKG_COMMON.P_DELETE", {"prm_key": "DSTATUS", "prm_id": "ZZ0", "prm_exp": "ZZZ"})
    rec("DEL dstatus 键清 tb97 夹具", r.get("appCode") == 1 and
        sql("SELECT count(1) FROM tb97 WHERE atb970=209980091") == "0", "")

    # ---------- Phase D CHANGE_EJDW / CREATE_XQ ----------
    ik1 = sql("SELECT nextval('seq_tc90_list_ikey')")
    ik2 = sql("SELECT nextval('seq_tc90_list_ikey')")
    sql("INSERT INTO tc90 (atc900,aac001,aab001,atb930,aae00p,atb90r,aae100,atc90a,atc90c,atc90d,atb900) "
        "VALUES (209941001,209961001,20991011,20993091,'1','3','1','1','2098-01-10','2099-12-31',209920091)")
    sql("INSERT INTO tc90 (atc900,aac001,aab001,atb930,aae00p,atb90r,aae100,atc90a,atc90c,atc90d,atb900) "
        "VALUES (209941002,209961002,20991011,20993091,'1','3','1','2','2098-02-10','2099-11-30',209920091)")
    sql(f"INSERT INTO tc90_list (ikey,baz001,atc900,atb930,aab001,aac001,aae100,atb90r,atc90a,atc90c,atc90d,aae011) "
        f"VALUES ({ik1},209999001,209941001,20993091,20991011,209961001,'1','3','1','2098-01-10','2099-12-31','yangww')")
    sql(f"INSERT INTO tc90_list (ikey,baz001,atc900,atb930,aab001,aac001,aae100,atb90r,atc90a,atc90c,atc90d,aae011) "
        f"VALUES ({ik2},209999001,209941002,20993091,20991011,209961002,'1','3','2','2098-02-10','2099-11-30','yangww')")

    r = proc("PKG_RCPQ_HM.PRC_CHANGE_EJDW", {"prm_aab001": "20999999", "prm_keys": "209941001"})
    rec("EJDW 单位查无 -1 (复制粘贴文案 golden)", r.get("appCode") == -1 and
        r.get("errMsg") == "获取合同终止日期出错，错误信息：ORA-01403: 未找到任何数据，请将错误信息发给维护工程师",
        json.dumps(r, ensure_ascii=False)[:110])
    r = proc("PKG_RCPQ_HM.PRC_CHANGE_EJDW", {"prm_aab001": "20991011", "prm_keys": "209941001,209941002"})
    tc = sql("SELECT count(1) FROM tc90 WHERE atc900 IN (209941001,209941002) AND atb90r='3' "
             "AND aab001_1=20991011 AND id_1='%s' AND aab004_1='统计甲单位B'" % ID1)
    tl = sql("SELECT count(1) FROM tc90_list WHERE atc900 IN (209941001,209941002) AND atb90r='3' "
             "AND aab001_1=20991011 AND id_1='%s' AND aab004_1='统计甲单位B' AND aae100='1'" % ID1)
    rec("EJDW tc90 2 行重挂 (45位 id_1+单位名)", r.get("appCode") == 1 and tc == "2", tc)
    rec("EJDW tc90_list 有效行同改", tl == "2", tl)

    r = proc("PKG_RCPQ_HM.PRC_CREATE_XQ",
             {"prm_keys": "209941002", "prm_atc90a": "2", "prm_atc90f": "1",
              "prm_atc90c": "2099-01-10", "prm_atc90d": "2100-01-10", "prm_aae011": "zhuoht"})
    baz = r.get("baz001")
    ok_baz = baz is not None and str(baz).isdigit() and int(baz) >= 100000000
    rec("CREATE_XQ code=1 + baz001 1e8 段", r.get("appCode") == 1 and ok_baz, str(baz))
    nw = sql("SELECT count(1) FROM tc90_list WHERE baz001=%s AND atc900=209941002 AND aae100='1' AND atb90r='3' "
             "AND atc90a='2' AND atc90c='2099-01-10' AND atc90d='2100-01-10' AND aae002='209901' "
             "AND aae011='zhuoht' AND aae013 IS NULL" % baz)
    rec("CREATE_XQ 新行全字段 (aae002=TO_CHAR(atc90c), aae013 恒 NULL)", nw == "1", nw)
    old = sql(f"SELECT aae100||'|'||atb90r||'|'||aae013||'|'||atc90c FROM tc90_list WHERE ikey={ik2}")
    rec("CREATE_XQ 旧行标废 (0/5/合同续签终止/日期不动 golden)", old.startswith("0|5|合同续签终止|2098-02-10"), old)
    t90 = sql("SELECT atc90a||'|'||atc90f||'|'||atc90c||'|'||atc90d||'|'||coalesce(aae013,'~') "
              "FROM tc90 WHERE atc900=209941002")
    rec("CREATE_XQ 主表刷新+aae013 NULL (golden)", t90 == "2|1|2099-01-10|2100-01-10|~", t90)
    r = proc("PKG_RCPQ_HM.PRC_CREATE_XQ",
             {"prm_keys": "209941002", "prm_atc90a": "2", "prm_atc90f": "1",
              "prm_atc90c": "2099-01-10", "prm_atc90d": "2100-01-10", "prm_aae011": "ZZZZZZ"})
    rec("CREATE_XQ 坏用户 -1 golden 面", r.get("appCode") == -1 and r.get("errMsg") == "获取经办人员账号出错。",
        json.dumps(r, ensure_ascii=False)[:80])
    r = proc("PKG_RCPQ_HM.PRC_CREATE_XQ",
             {"prm_keys": "209941002", "prm_atc90a": "2", "prm_atc90f": "1",
              "prm_atc90c": "2099XX10", "prm_atc90d": "2100-01-10", "prm_aae011": "zhuoht"})
    rec("CREATE_XQ 开始日期非法 -1", r.get("appCode") == -1 and r.get("errMsg") == "合同开始日期格式不正确", "")
    r = proc("PKG_RCPQ_HM.PRC_CREATE_XQ",
             {"prm_keys": "209949999", "prm_atc90a": "2", "prm_atc90f": "1",
              "prm_atc90c": "2099-01-10", "prm_atc90d": "2100-01-10", "prm_aae011": "zhuoht"})
    rec("CREATE_XQ 键查无 -1 ORA-01403 面 (baz001 已取号后)", r.get("appCode") == -1 and
        r.get("errMsg") == "获取合同终止日期出错，错误信息：ORA-01403: 未找到任何数据，请将错误信息发给维护工程师",
        json.dumps(r, ensure_ascii=False)[:110])

    # ---------- Phase E 变更结算单元名称 ----------
    sql("INSERT INTO tb93 (atb930,atb900,aab001,atb931,atb93t,bbb002) VALUES "
        "(20993091,209920091,20991011,'旧名x','1','001')")
    sql("INSERT INTO tc93 (atc930,atc900,atb900,atb930,aab001,atc931,aac002,aac003,atc93aa,atc93g,aae002,atb931,aab004) "
        "VALUES (209950091,209941001,209920091,20993091,20991011,209901,'220183199901013019','改名人',1000,'1',209901,'旧名x','旧名x')")
    sql("INSERT INTO tc90 (atc900,aac001,aab001,atb930,aae00p,atb90r,aae100,aab004,atc90x) "
        "VALUES (209941003,209961003,20991011,20993091,'1','3','1','旧名x','旧名x')")
    r = proc("PKG_SYNCHR_UPDATE.PRC_变更结算单元名称", {"prm_atb930": "20993091", "prm_atb931": "新名x"})
    v1 = sql("SELECT atb931 FROM tb93 WHERE atb930=20993091")
    v2 = sql("SELECT atb931||'|'||aab004 FROM tc93 WHERE atb930=20993091")
    v3 = sql("SELECT count(1) FROM tc90 WHERE atb930=20993091 AND aab004='新名x' AND atc90x='新名x'")
    rec("CELLNAME 三表齐改 (golden)", r.get("appCode") == 1 and v1 == "新名x" and v2 == "新名x|新名x" and v3 == "3",
        f"{v1}/{v2}/{v3}")
    r = proc("PKG_SYNCHR_UPDATE.PRC_变更结算单元名称", {"prm_atb930": "20993091", "prm_atb931": None})
    rec("CELLNAME 新名 null→no-op code=1", r.get("appCode") == 1 and
        sql("SELECT atb931 FROM tb93 WHERE atb930=20993091") == "新名x", "")
    r = proc("PKG_SYNCHR_UPDATE.PRC_变更结算单元名称", {"prm_atb930": "20999999", "prm_atb931": "x"})
    rec("CELLNAME 键查无→no-op code=1 (golden)", r.get("appCode") == 1 and
        sql("SELECT atb931 FROM tb93 WHERE atb930=20993091") == "新名x", "")

    cleanup()
    print(f"\n== {run} 清场毕 ==")
    print(f"PASS={len(PASS)} FAIL={len(FAIL)}")
    for f in FAIL:
        print("  FAIL:", f)
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
