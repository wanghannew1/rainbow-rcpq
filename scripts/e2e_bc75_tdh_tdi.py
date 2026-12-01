#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""桥单 20261201-079 B7-5 td/h+td/i 24 页甄别+接线 e2e.
核心: 9 proc 死候选四刀证据 (user_objects/user_source 零命中经 /proc 面+dump+68 账);
九标签查询腿全活; 甄别证据 (tdix/hz/insure 已接, ☠ 名单, 无码名单)。"""
import json, sys, urllib.request, urllib.error
from urllib.parse import quote

BASE = "http://localhost:8080"
PASS, FAIL = [], []
def rec(n, ok, d=""):
    (PASS if ok else FAIL).append(n); print(("✅" if ok else "❌"), n, ("— " + d if d else ""))
def get(p):
    try:
        with urllib.request.urlopen(BASE + p) as r: return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e: return e.code, e.read().decode("utf-8", "replace")
def proc(name, body):
    req = urllib.request.Request(BASE + "/proc/" + quote(name, safe=""),
        data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as r: return json.loads(r.read())
    except urllib.error.HTTPError as e: return {"__http__": e.code}

def main():
    s1, b1 = get("/"); rec("首页 200 + 查询与事项菜单", s1 == 200 and "查询与事项" in b1)
    s2, b2 = get("/js/pages/query.js")
    rec("query.js 在役 (九标签动态列)", s2 == 200 and b2.count("REQ-") >= 9, f"{len(b2)}B")
    _, hz = get("/js/pages/hz.js"); _, sal = get("/js/pages/salary.js")
    rec("甄别: tdix 已接(075 salary) + 回盘族已接(hz 六 kind)", "PRC_按单位计算平均工资" in sal and "sgongshang" in hz)
    # 查询腿九活
    QS = {"hb": "REQ-1c36fc32ec824b039886c2e3063a1ca5", "hc": "REQ-271a67cf883f44e9977fdb56562f1b25",
          "hcc": "REQ-273ac97ffe6c4f8c9f734dac951954a9", "hdd": "REQ-85546e723be7485b84358807e9b5b820",
          "hff": "REQ-6f9ea6c45f0c4375ae983c5dfe3afa6a", "hm": "REQ-15df15bc66c5411a832461da2ae5776a",
          "ip": "REQ-cf26c434ea45471c8eac93b3028ca922", "iw": "REQ-b1e29c1de5714354b5dbc9e157872a36",
          "hq": "REQ-f819b14cd4534131ac554cc8fe9e9bcb"}
    ok = 0
    for k, c in QS.items():
        try:
            r = json.loads(urllib.request.urlopen(BASE + "/interaction/" + quote(c, safe=""), timeout=15).read())
            ok += 1 if "rows" in r else 0
        except Exception: pass
    rec(f"九标签查询腿 {ok}/9 全活", ok == 9, f"{ok}/9")
    # 9 proc 死候选: /proc 面零在册 (四刀之刀1=live /proc; 刀2/3=dump+user_source 见回执台账)
    _, pl = get("/proc")
    names = json.loads(pl)["procs"]
    missing = [n for n in names if "增减确认" in n or ("过月" in n and "保险" in n)]
    rec("刀1: /proc 211 面零增减确认/过月 proc", len(missing) == 0, str(missing))
    r = proc("PKG_保险人员增减.PRC_社保增减确认", {"aaa030": "1", "aae002": "209912", "aae011": "jiaq"})
    rec("刀2: 旧端键名直调 → 网关净面 '过程未实现或未注册'", r.get("appCode") == -1 and
        "过程未实现或未注册" in str(r.get("errMsg", "")), str(r.get("errMsg"))[:70])
    print(f"\nPASS={len(PASS)} FAIL={len(FAIL)}")
    for f in FAIL: print("  FAIL:", f)
    sys.exit(1 if FAIL else 0)

main()
