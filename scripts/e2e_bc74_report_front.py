#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""桥单 20261201-077 B7-4 td/c 差集 16 页甄别+接线 e2e.
三分类: 回盘三页(ah/aj/bp)=hz.js 六险种已接; 月垫付/参保地变更/平均工资/合同报备=各页已接;
报增报减申请族 7 页=本波 report.js 接线(生成名单/报增员工 bc63 真门); 需后端 9 proc 单列。
夹具零依赖(面均确定性); 单跑不与回归并行。"""
import json
import subprocess
import sys
import urllib.request
import urllib.error
from urllib.parse import quote, urlencode

BASE = "http://localhost:8080"
PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(("✅" if ok else "❌"), name, ("— " + detail if detail else ""))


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
    st_, body = get("/interaction/" + quote(code, safe="") + "?" + urlencode(params))
    return json.loads(body) if st_ == 200 else {"__http__": st_}


def proc(name, body):
    return post("/proc/" + quote(name, safe=""), body)


USER = "jiaq"


def main():
    print("== 静态资产面 ==")
    s1, body = get("/")
    rec("工作台首页 200 + 异动申请菜单", s1 == 200 and "异动申请" in body)
    s2, b2 = get("/js/pages/report.js")
    rec("report.js 在役 (七险种+异议查询+需后端 tip)", s2 == 200 and all(k in b2 for k in
        ["PRC_社保人员增减", "PRC_省工伤人员增减", "PRC_社保报增员工", "tc9wStore_grid", "需后端"]), f"{len(b2)}B")

    print("== 甄别证据 (差集三分类) ==")
    _, hz = get("/js/pages/hz.js")
    kinds = sum(1 for k in ["smedical", "sgongshang", "mgongshang", "housingfund", "medical"]
                if k in hz)
    rec(f"回盘三页(ah 省医保/aj 公积金/bp 省工伤)=hz.js 六险种已接 ({kinds}/5 非社保 kind 串)",
        kinds == 5, f"kinds={kinds}")
    _, ins = get("/js/pages/insure.js")
    rec("参保地变更(tdcbg)=insure.js W6 已接", "变更参保地" in ins or "tdcbg" in ins)
    _, sal = get("/js/pages/salary.js")
    rec("平均工资(tdcao)=salary.js tdix 已接(075)", "PRC_按单位计算平均工资" in sal)
    _, yue = get("/js/pages/yue.js")
    rec("月垫付(tdce)=yue.js 已接", "月垫付" in yue or "垫付" in yue)

    print("== 查询腿 (接线页) ==")
    ok = 0
    QS = [("tc90", "REQ-tdca_cont-tc90Store-Q", "tc90Store"),
          ("tc9w", "REQ-tdca_cont-tc9wStore-Q", "tc9wStore_grid"),
          ("异议", "REQ-tdcan_cont-tc9wStore-Q", "tc9wStore_grid")]
    for _, c, s in QS:
        r = iquery(c, {"store": s})
        ok += 1 if "rows" in r else 0
    rec(f"查询腿 {ok}/3 全活 (QueryExecutor store 兜底)", ok == 3, f"{ok}/3")

    print("== 生成名单/报增员工 真门面 (bc63 同判) ==")
    r = proc("PKG_保险人员增减.PRC_社保人员增减",
             {"aaa030": "999999", "aae002": "209912", "flag": "1", "aae011": USER, "aaa020": "22010299"})
    rec("社保增减 户头查无 -1 '查询险金户头名称出错'", r.get("appCode") == -1 and
        r.get("errMsg") == "查询险金户头名称出错", json.dumps(r, ensure_ascii=False)[:90])
    r = proc("PKG_保险人员增减.PRC_社保人员增减",
             {"aaa030": "1", "aae002": "209912", "flag": "1", "aae011": "ZZZZZZ", "aaa020": "22010299"})
    rec("社保增减 用户查无 -1 '查询经办用户出错'", r.get("appCode") == -1 and
        r.get("errMsg") == "查询经办用户出错", json.dumps(r, ensure_ascii=False)[:90])
    r = proc("PKG_保险人员增减.PRC_社保人员增减",
             {"aaa030": "999063", "aae002": "209912", "flag": "2", "aae011": USER, "aaa020": "22010299"})
    rec("社保增减 flag=2 隔离户头 路由活 (appCode 1/-1 面)", r.get("appCode") in (1, -1),
        json.dumps(r, ensure_ascii=False)[:90])
    r = proc("PKG_保险人员增减.PRC_省工伤人员增减",
             {"aaa030": "999999", "aae002": "209912", "flag": "2", "aae011": USER, "aaa020": "22010299"})
    rec("省工伤增减 路由活 (省工伤 doc 字面调用面)", r.get("appCode") in (1, -1),
        json.dumps(r, ensure_ascii=False)[:90])
    r = proc("PKG_保险人员增减.PRC_社保报增员工",
             {"id": "20999999", "aae002": "209912", "aaa030": "1", "aaa020": "22010299", "aae011": USER})
    rec("社保报增员工 查无 -1 '未查询到员工信息' (bc63 同判)", r.get("appCode") == -1 and
        r.get("errMsg") == "未查询到员工信息", json.dumps(r, ensure_ascii=False)[:90])

    print(f"\nPASS={len(PASS)} FAIL={len(FAIL)}")
    for f in FAIL:
        print("  FAIL:", f)
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
