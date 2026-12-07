#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""桥单 20261201-071 B7-1 审核台前端波 e2e.
面: audit.js 三标签(tdbd/tdad/tdae)+17 弹窗逐键接线; 审核按键走真 COMFIRM_SH 门。
层次: 静态资产 → 查询腿(GET REQ-Q→QueryExecutor) → 夹具走真门(批量/单笔/终止/状态机路由)。
夹具带 209971xxx (与 bc57 2099-8/9 万带错开); 单跑不与回归并行(067 课)。"""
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


def get(path):
    try:
        with urllib.request.urlopen(BASE + path) as resp:
            return resp.status, resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")


def post(path, body):
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        return {"__http__": e.code}


def iquery(code, params):
    from urllib.parse import urlencode
    st_, body = get("/interaction/" + quote(code, safe="") + "?" + urlencode(params))
    return json.loads(body) if st_ == 200 else {"__http__": st_}


OPER = {"aae011": "jiaq", "aae017": "4101", "aae019": "贾悫",
        "aae020": "吉林省彩虹人才开发咨询服务有限公司", "aae022": "410100000000"}

# 夹具带: tb90/tc900/atb910 = 209971001..209971020
TB90, TC90, B910 = 209971001, 209971101, 209971201


def cleanup():
    sql(f"DELETE FROM tb91 WHERE atb910 IN ({B910},{B910 + 1},{B910 + 2})")
    for t, c, v in [("tc90", "atc900", TC90), ("tc90_list", "atc900", TC90),
                    ("ac01", "aac001", 209970901), ("tb90", "atb900", TB90)]:
        sql(f"DELETE FROM {t} WHERE {c}={v}")


def fixtures():
    cleanup()
    # 协议 11 支腿: tb90 + tb91(11, 待审)  [tb91 基表无 aab004/aac003 — 视图经 join 带]
    sql(f"INSERT INTO tb90 (atb900, atb90r, aae100, aab001) VALUES ({TB90}, '2', '0', 20991001)")
    sql(f"INSERT INTO tb91 (atb910, atb911, atb91z, atb912, atb900) VALUES "
        f"({B910}, '11', {TB90}, '2', '')")
    # 员工 20 支腿: tc90 + ac01(回链目标) + tb91(20, 待审)
    sql(f"INSERT INTO ac01 (aac001, aab004, aac003, aac002) VALUES (209970901, '旧单位', '夹71人', '220181209971001X')")
    sql(f"INSERT INTO tc90 (atc900, atb90r, aac001, aac003, aac002, aaa203, aaa503, aaa603, aae002, "
        f"atc90p, atc90w, atc90pa, atc90r, aab004, aab001, aac005, aac009) VALUES "
        f"({TC90}, '2', 209970901, '夹71人', '220181209971001X', 202601, 202601, 202601, 202601, "
        f"'1', '1', '1', '2', '夹71单位', 20991001, '1', '1')")
    sql(f"INSERT INTO tb91 (atb910, atb911, atb91z, atb912, atb900) VALUES "
        f"({B910 + 1}, '20', {TC90}, '2', '')")
    # 员工终止 23 支腿: tb91(23, 待审) 同一 tc90 复用(终止审核批量只盖章 tb91+动 tc90 状态)
    sql(f"INSERT INTO tb91 (atb910, atb911, atb91z, atb912, atb900) VALUES "
        f"({B910 + 2}, '23', {TC90}, '2', '')")


def main():
    print("== 静态资产面 ==")
    s1, body = get("/")
    rec("工作台首页 200 + 审核台菜单", s1 == 200 and "审核台" in body)
    s2, b2 = get("/js/pages/audit.js")
    # 179 改接: '21' 挂 bgsh(174 验收二.5 裁, REQ 实文勘正 1d7d5f25=保存/4cc01638=查询), cbsh 退役
    rec("audit.js 新版在役 (三标签+COMFIRM_SH 逐键)", s2 == 200 and "COMFIRM_SH" in b2
        and "tdbd_dialog_bgsh" in b2 and "tdae" in b2, f"{len(b2)}B")
    s3, b3 = get("/js/api.js")
    rec("api.js iquery 查询腿助手在役", s3 == 200 and "iquery" in b3)

    print("== 查询腿 (GET REQ-Q → QueryExecutor) ==")
    r = iquery("REQ-tdbd_cont-tb91Store-Q", {"store": "v_tc90_tb91Store_L", "atb912": "2"})
    rec("tdbd 主查询 200 (V_TC90_TB91 队列; 视图分段 join 门=旧系统同款脸)", "rows" in r and
        (r.get("totalCount") or 0) > 0 and all(x.get("atb912") == "2" for x in r.get("rows", [])),
        f"total={r.get('totalCount')}")
    r20 = iquery("REQ-tdbd_cont-tb91Store-Q", {"store": "v_tc90_tb91Store_L", "atb912": "2", "atb911": "21"})
    rec("tdbd 过滤 atb911 全行同型 (21 段)", all(x.get("atb911") == "21" for x in r20.get("rows", [])) and
        len(r20.get("rows", [])) > 0, f"rows={len(r20.get('rows', []))}")
    r2 = iquery("REQ-tdad_cont-tb91Store-Q", {"store": "tb91Store_grid", "atb912": "2"})
    rec("tdad 主查询 200 (TB91 网格)", "rows" in r2 and "table" in r2, f"table={r2.get('table')}")
    r3 = iquery("REQ-tdae_cont-tb91Store-Q", {"store": "tb91Store_grid", "atb912": "3"})
    rec("tdae 已审队列查询 200", (r3.get("totalCount") or 0) > 0, f"total={r3.get('totalCount')}")
    dlg_qs = [("REQ-tdbd_dialog_xinqsh-tc90Store-Q", {"store": "tc90Store"}),
              ("REQ-tdbd_dialog_renewall-query", {"store": "tb91Store"}),
              ("REQ-a2095f1b762c465a88d08355f0a49614", {"store": "tc90Store"}),
              ("REQ-tdbd_dialog_ygdzsh-tc90Store-Q", {"store": "tc90Store"}),
              ("REQ-tdbd_dialog_jbbgsh-query", {"store": "tb91Store"}),
              ("REQ-3a8e273a00af485eb8a70895bcd4fb2c", {"store": "tb91Store"}),
              ("REQ-tdbd_dialog_xuqsh-tc90Store-Q", {"store": "tc90Store"}),
              ("REQ-4cc016388145489591ba495440abb522", {"store": "tc92Store"}),
              ("REQ-0f6deae5192145b1a2f6e8a72a1bf9bf", {"store": "tc92Store"}),
              ("REQ-tdad_dialog_xinqsh-tb90Store-Q", {"store": "tb90Store"}),
              ("REQ-tdae_dialog_qxcl-tb90Store-Q", {"store": "tb90Store"}),
              ("REQ-tdae_dialog_zzcl-tb90Store-Q", {"store": "tb90Store"})]
    okq = sum(1 for c, p in dlg_qs if "rows" in iquery(c, p))
    rec(f"弹窗查询腿 12 通道全活", okq == len(dlg_qs), f"{okq}/{len(dlg_qs)}")

    print("== 夹具 + 真门 (COMFIRM_SH) ==")
    fixtures()
    r = iquery("REQ-tdbd_cont-tb91Store-Q", {"store": "v_tc90_tb91Store_L", "aac003": "夹71人"})
    rec("夹具入查询腿 (tdbd 姓名=夹71人 命中 2 行 tb91)", len(r.get("rows", [])) == 2,
        f"rows={len(r.get('rows', []))}")

    # tdbd 批量审核通过: 20 支真门 (前端形状: atb910 逗号串+经办五件)
    r = post("/proc/" + quote("PKG_RCPQ.PRC_COMFIRM_SH"),
             dict(atb910=str(B910 + 1), atb912="3", **OPER))
    rec("tdbd 批量通过→真门 20 支 (跨年门过)", r.get("appCode") == 1, json.dumps(r, ensure_ascii=False)[:90])
    rec("20 支效力: tc90.atb90r='3'", sql(f"SELECT atb90r FROM tc90 WHERE atc900={TC90}") == "3",
        sql(f"SELECT atb90r FROM tc90 WHERE atc900={TC90}"))
    rec("尾链盖章: tb91.atb912='3'+bae019=贾悫",
        sql(f"SELECT atb912||'|'||bae019 FROM tb91 WHERE atb910={B910 + 1}") == "3|贾悫",
        sql(f"SELECT atb912||'|'||bae019 FROM tb91 WHERE atb910={B910 + 1}"))
    rec("20 支 AC01 回链: ac01.aab004=夹71单位",
        sql(f"SELECT aab004 FROM ac01 WHERE aac001=209970901") == "夹71单位",
        sql(f"SELECT aab004 FROM ac01 WHERE aac001=209970901"))

    # tdad 批量通过: 11 支真门
    r = post("/proc/" + quote("PKG_RCPQ.PRC_COMFIRM_SH"),
             dict(atb910=str(B910), atb912="3", **OPER))
    rec("tdad 批量通过→真门 11 支", r.get("appCode") == 1, json.dumps(r, ensure_ascii=False)[:90])
    rec("11 支效力: tb90.atb90r='3'+aae100='1'",
        sql(f"SELECT atb90r||'|'||aae100 FROM tb90 WHERE atb900={TB90}") == "3|1",
        sql(f"SELECT atb90r||'|'||aae100 FROM tb90 WHERE atb900={TB90}"))

    # 单笔终止审核 (23 支, 非分派器): 前端键=PRC_员工终止审核_批量 单键; 信封={code,msg} 异形
    r = post("/proc/" + quote("PKG_人才派遣.PRC_员工终止审核_批量"),
             {"atb910": str(B910 + 2), "aae011": OPER["aae011"]})
    rec("23 支终止审核批量(单键=旧单件等价) code=1", r.get("code") == 1, json.dumps(r, ensure_ascii=False)[:90])
    rec("23 支效力: tc90.atb90r='5'+tb91 盖章",
        sql(f"SELECT atb90r FROM tc90 WHERE atc900={TC90}") == "5" and
        sql(f"SELECT atb912 FROM tb91 WHERE atb910={B910 + 2}") == "3",
        sql(f"SELECT atb90r FROM tc90 WHERE atc900={TC90}") + "/" +
        sql(f"SELECT atb912 FROM tb91 WHERE atb910={B910 + 2}"))

    print("== 状态机保存键路由 (弹窗保存逐键) ==")
    b91row = sql(f"SELECT atb910||','||atb91z||','||atb911 FROM tb91 WHERE atb910={B910 + 1}")
    tb = dict(zip(["atb910", "atb91z", "atb911"], b91row.split(",")))
    tb.update(atb912="3", bae036="2026-12-01T10:00:00", bae011=OPER["aae011"], bae017=OPER["aae017"],
              bae019=OPER["aae019"], bae020=OPER["aae020"], bae022=OPER["aae022"])
    tc90row = sql(f"SELECT atc900||','||coalesce(aac003,'~')||','||coalesce(aab004,'~') FROM tc90 WHERE atc900={TC90}")
    tc = dict(zip(["atc900", "aac003", "aab004"], tc90row.split(",")))
    r = post("/interaction/" + quote("REQ-tdbd_dialog_xinqsh-save"),
             {"tc90": tc, "tb91": tb})
    rec("xinqsh 保存→doNew 路由 (真状态机)", "doNew" in r, json.dumps(r, ensure_ascii=False)[:100])
    r = post("/interaction/" + quote("REQ-b51805f78fbe49c2a18f52a569d36fc7"),
             {"atc900": TC90, "tb91": tb, "tc92": {}})
    rec("cbsh 保存→doCbSh 路由", "doCbSh" in r, json.dumps(r, ensure_ascii=False)[:100])
    r = post("/interaction/" + quote("REQ-f6dcdbe7e8d14efab9ff23267cf8316d"),
             {"tc92": {"aac001": "209970901", "aac002": "220181209971001X",
                       "aac002_": "220181209971002X", "aac003": "夹71人", "aac003_": "夹71人乙"},
              "tb91": tb})
    rec("jbbgsh 保存→doJbbg 路由", "doJbbg" in r, json.dumps(r, ensure_ascii=False)[:100])
    r = post("/interaction/" + quote("REQ-tdbd_dialog_renewall-save"), {"new": [], "tb91": tb})
    rec("renewall 保存→doRenewAll 路由", "doRenewAll" in r, json.dumps(r, ensure_ascii=False)[:100])
    tb930_real = sql("SELECT min(atb930) FROM tb93")
    r = post("/interaction/" + quote("REQ-0ccf1c0a605441129e959bd90d155be7"),
             {"tb91": tb, "atb930": f"1;{tb930_real}"})
    rec("dzjsdy 保存→doJsdy 路由 (真实 tb93 批次)", "doJsdy" in r, json.dumps(r, ensure_ascii=False)[:100])
    r = post("/interaction/" + quote("REQ-4b4e484807574d7ca2c0a3ff534f1f77"),
             {"tb91": tb, "atb910": str(B910 + 2), "atb911": "23"})
    # 121 重裁(119 验收裁决四): 旧源无 TB91 子表删除→留置(物理删废除, 铁律8); 复活面 atb90r='3' 保持
    rec("撤销合同终止→doTerminateCancle 路由+真效 (tc90 复活+tb91 留置)",
        "doTerminateCancle" in r and sql(f"SELECT count(1) FROM tb91 WHERE atb910={B910 + 2}") == "1" and
        sql(f"SELECT atb90r FROM tc90 WHERE atc900={TC90}") == "3",
        json.dumps(r, ensure_ascii=False)[:100])
    r = post("/interaction/" + quote("REQ-tdbd_dialog_ygdzsh-tc90Store-Save"),
             {"rows": [dict(tc, atb90r="3", aae100="1")]})
    rec("ygdzsh 保存→update 通道 (tc90Store)", "saved" in r or "store" in r or r.get("interaction"),
        json.dumps(r, ensure_ascii=False)[:100])
    r = post("/interaction/" + quote("REQ-tdad_dialog_xinqsh-tb90Store-Save"),
             {"rows": [{"atb900": TB90, "atb90r": "3", "aae100": "1"}]})
    rec("tdad xinqsh 保存→update 通道 (tb90Store)", r.get("interaction") is not None,
        json.dumps(r, ensure_ascii=False)[:100])

    print("== 深链接与清场 ==")
    s4, _ = get("/?tab=audit&sub=tdbd")
    rec("深链接 ?tab=audit&sub=tdbd 200", s4 == 200)
    cleanup()
    rec("清场零残留", sql(f"SELECT count(1) FROM tb91 WHERE atb910 IN ({B910},{B910 + 1},{B910 + 2})") == "0"
        and sql(f"SELECT count(1) FROM tc90 WHERE atc900={TC90}") == "0"
        and sql(f"SELECT count(1) FROM tb90 WHERE atb900={TB90}") == "0", "")

    print(f"\nPASS={len(PASS)} FAIL={len(FAIL)}")
    for f in FAIL:
        print("  FAIL:", f)
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
