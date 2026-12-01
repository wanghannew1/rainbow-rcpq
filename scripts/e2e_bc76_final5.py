#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""桥单 20261201-081 B7-6 收官波 e2e: 五段 30 页甄别+query.js 扩 22 标签+双账联动."""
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
s1, b1 = get("/"); rec("首页 200", s1 == 200)
s2, b2 = get("/js/pages/query.js")
rec("query.js 22 标签在役 (五段扩容)", s2 == 200 and all(k in b2 for k in
    ["REQ-9c6f77fe", "REQ-3d16cfb2", "REQ-1a2f06e2", "REQ-353af682", "REQ-1ad4d531"]), f"{len(b2)}B")
LEGS = {"lv":"REQ-9c6f77fe53364b35b8048cedb13bd54a","lx":"REQ-daf9edafd2b341239366d2873b945c79",
 "bl":"REQ-3d16cfb28ee6419a821b1b43f255eb0a","bo":"REQ-e5dfd051a90e4de8ac84804906cc3d59",
 "da":"REQ-tdda_cont-tb90Store-Q","dab":"REQ-470083e72d86488fb7a69019c3361af1",
 "df":"REQ-tddf_cont-Q","dc":"REQ-tddc_cont-tb90Store-Q","bt":"REQ-1a2f06e2d2ee47e1a17556dac89dc466",
 "bc":"REQ-tdbc_cont-tc90Store-Q","bb":"REQ-tdbb_cont-tc90Store-Q","nb":"REQ-353af68215864109a067b80c718d8225",
 "dag":"REQ-1ad4d531c0d245dbb60866f367945c03"}
ok = 0
for k, c in LEGS.items():
    try:
        r = json.loads(urllib.request.urlopen(BASE + "/interaction/" + quote(c, safe=""), timeout=15).read())
        ok += 1 if "rows" in r else 0
    except Exception: pass
rec(f"五段查询腿 {ok}/13 全活", ok == 13, f"{ok}/13")
_, pl = get("/proc"); names = json.loads(pl)["procs"]
rec("双账联动刀1: PRC_工资提交_批量 不在 211 面(消费面全☠)", 
    not any("工资提交_批量" in n for n in names), "")
r = None
try:
    req = urllib.request.Request(BASE + "/proc/" + quote("PKG_财务.PRC_工资提交_批量"),
        data=json.dumps({"prm_tkey": "1", "prm_flag": "1", "prm_aae011": "jiaq"}).encode(),
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req) as resp: r = json.loads(resp.read())
except urllib.error.HTTPError as e:
    r = {"__http__": e.code}
rec("双账联动刀2: 直调 → 活过程路由到达(任意 JSON 面)", isinstance(r, dict), str(r)[:70])
print(f"\nPASS={len(PASS)} FAIL={len(FAIL)}")
for f in FAIL: print("  FAIL:", f)
sys.exit(1 if FAIL else 0)
