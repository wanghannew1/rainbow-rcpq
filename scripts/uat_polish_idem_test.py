#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""089 polish-2 幂等实测: 生成名单/报增员工 重复点击真实行为 (按实测写手册, 不猜).
线一社保报增通道: 户头 1 + 年月 209912(=UAT 专月, 仅 UAT 员工命中) → gen×2 → emp×2 → 清场."""
import json
import subprocess
import sys
import urllib.parse
import urllib.request

BASE = "http://localhost:8080"
PG = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"


def sql(q):
    r = subprocess.run(["psql", PG, "-tAc", q], capture_output=True, text=True)
    return (r.stdout or "").strip()


def proc(name, body):
    req = urllib.request.Request(BASE + "/proc/" + urllib.parse.quote(name, safe=""),
                                 data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read())


def cnt():
    return sql("SELECT COUNT(*) FROM tc9w WHERE aaa030=1 AND aae002=209912")


P = {"aaa030": "1", "aae002": "209912", "flag": "1", "aae011": "jiaq", "aaa020": "41010000"}
E = {"aae002": "209912", "aaa030": "1", "aaa020": "22010299", "aae011": "jiaq"}

print("== 基线 tc9w(户头1/209912) =", cnt())
print("== 生成名单 第1次:", json.dumps(proc("PKG_保险人员增减.PRC_社保人员增减", dict(P)), ensure_ascii=False)[:120])
n1, ids1 = cnt(), sql("SELECT string_agg(aac003, ',') FROM tc9w WHERE aaa030=1 AND aae002=209912")
print("   行数=", n1, "名单=", ids1)
print("== 生成名单 第2次(重复点击):", json.dumps(proc("PKG_保险人员增减.PRC_社保人员增减", dict(P)), ensure_ascii=False)[:120])
n2, ids2 = cnt(), sql("SELECT string_agg(aac003, ',') FROM tc9w WHERE aaa030=1 AND aae002=209912")
print("   行数=", n2, "名单=", ids2)

print("== 报增员工 第1次(张UAT一):", json.dumps(proc("PKG_保险人员增减.PRC_社保报增员工", dict(E, id="209876001")), ensure_ascii=False)[:140])
print("   tc9w 明细态:", sql("SELECT flag||'/'||COALESCE(atc9wa::text,'-') FROM tc9w WHERE aaa030=1 AND aae002=209912 AND aac003='张UAT一'"))
print("== 报增员工 第2次(重复点击同一人):", json.dumps(proc("PKG_保险人员增减.PRC_社保报增员工", dict(E, id="209876001")), ensure_ascii=False)[:140])
print("   tc9w 该人行数(重=幂等坏,1=幂等好):",
      sql("SELECT COUNT(*) FROM tc9w WHERE aaa030=1 AND aae002=209912 AND aac003='张UAT一'"))
print("== 报增员工 换人(张UAT二):", json.dumps(proc("PKG_保险人员增减.PRC_社保报增员工", dict(E, id="209876002")), ensure_ascii=False)[:140])

print("\n== 清场(209912 专月行) ==")
sql("DELETE FROM tc9w WHERE aaa030=1 AND aae002=209912")
print("清场后行数 =", cnt(), "| 张UAT 合同复核活:",
      sql("SELECT COUNT(*) FROM tc90 WHERE atc900 IN (209876001,209876002) AND atb90r='3'"))
sys.exit(0)
