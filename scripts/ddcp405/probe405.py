#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe405.py — 单405 P0-A 波实弹探针 (KINDS 报减 flag '2'→'3' × H03 tb91 三键列串插修复).

用法: probe405.py [BASE] [RUN] [PGMODE]
  BASE   默认 http://localhost:8080 ; .70 实弹: http://172.16.0.70:18080
  RUN    run 号 (申报用)
  PGMODE local | ssh70   (DB 断言通道: 本地 psql 直连 / ssh vodserver@172.16.0.70 psql)

面 (对应单405 验收 3):
  P1 报增回归: a(社保 flag='1')+ax(省医保 flag='1') 各一发 → appCode=1+落库 delta>0 (零回归)
  P2 报减腿:   b/af/ag/be/bo flag='3'(=修复后前端 KINDS 同载荷) 五面 → appCode=1+落库 delta>0
               +EXISTS 内容点查(b 社保报减行/af abp016='1'/be aaa602 恰等行/ag tc9u/be abp014='减少')
  P3 H03 断言: COM_TC9W 报减(flag='2'→atb911='32')+报增(flag='1'→atb911='31') 各一发,
     tb91 三键列逐列**恰等于**对应发号器本次 nextval
     (atb910=seq_tb91_atb910 / baz001=seq_sys_baz001 / baz002=seq_sys_baz002;
      修前 atb910 恒取 seq_sys_baz001 值=1e8 段串插实证, 修后各归其域)

夹具: bc63 209901 远月显式键域 (同源借 work/backup_tidy_20261210/scripts/e2e_bc63_insstaff.py;
  PG 同步库无 UK_TC9W 族→DUP 支不可达=H04 报减支路站点核查结论, 见回执) + be 补行
  (省医保报减尾清场用 aaa602=aae002 恰等谓词, 原 20991307 aaa602=209812 会被清 →
   新增 ac01 20991232 + tc90 20991321 aaa602=209901)。
恒行: S0 重入自清+终清场/显式键域 2099 族零序列消耗(序列消耗仅真实端点腿, 如实分记)/
  run log 禁覆盖/01:30-03:30 dmp 重建窗外运行/清场当夜完成(03:30 同步前)。
"""
import json
import subprocess
import shlex
import sys
import urllib.request
from urllib.parse import quote

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
__import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
bauth.burllib(BASE)  # 单585 改④: cookie-jar opener 登录(既有 urlopen 调用形零变)
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"
USER = "jiaq"
M = "209901"
SSH = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "vodserver@172.16.0.70"]

PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(("✅" if ok else "❌"), name, ("— " + detail if detail else ""))


def psql_args(q):
    if PGMODE == "ssh70":
        # 远端整命令须单 argv + shlex.quote——ssh 空格拼接多 argv 会把 SQL 拆词 (run70-1 废跑课)
        return SSH + ["PGPASSWORD=rcpq_dev psql -h localhost -U rcpq -d rainbow_rcpq -tAc " + shlex.quote(q)]
    return ["psql", "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq", "-tAc", q]


def sql(q):
    r = subprocess.run(psql_args(q), capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        print("SQL-ERR:", q[:90], (r.stderr or "").strip().splitlines()[:1])
    return (r.stdout or "").strip()


def rows(q):
    out = sql(q)
    return [ln for ln in out.split("\n") if ln] if out else []


def proc(name, body):
    req = urllib.request.Request(f"{BASE}/proc/{quote(name, safe='')}",
                                 data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as resp:
        return json.loads(resp.read())


def code(r):
    return r.get("appCode")


def msg(r):
    return r.get("errMsg")


def seqv(name):
    """直读序列关系 last_value (281 课: pg_sequences 视图 RESTART 后可为 NULL, 关系直读恒真)"""
    v = sql(f"SELECT last_value FROM {name}")
    return int(v) if v else -1


def count(q):
    return int(sql(q) or 0)


# ── S0 夹具 (bc63 同源 + be 补行) ──────────────────────────────────────────
TEARDOWN = [
    "DELETE FROM tc9w WHERE aaa030=999063 OR atc900 BETWEEN 20991301 AND 20991330 OR atc9w0=20999901",
    "DELETE FROM tc9w1 WHERE aaa030=999063 OR atc900 BETWEEN 20991301 AND 20991330",
    "DELETE FROM tc9w2 WHERE aaa030=999063 OR atc900 BETWEEN 20991301 AND 20991330",
    "DELETE FROM tc9w3 WHERE aaa030=999063 OR atc900 BETWEEN 20991301 AND 20991330",
    "DELETE FROM tc9u WHERE aaa030=999063 OR atc900 BETWEEN 20991301 AND 20991330",
    "DELETE FROM tc9u_bp01 WHERE aaa030=999063 OR atc900 BETWEEN 20991301 AND 20991330",
    "DELETE FROM tc0a WHERE aaa030=999063 OR atc900 BETWEEN 20991301 AND 20991330",
    "DELETE FROM tc9u_bp02 WHERE aaa030=999063",
    "DELETE FROM tb91 WHERE aae019='探针经办405'",
    "DELETE FROM tc06 WHERE atc060 IN (20991501,20991502,20991503)",
    "DELETE FROM tc90_zjbg WHERE bgid=20991601",
    "DELETE FROM tc9w_bp03 WHERE id IN (20991701,20991702)",
    "DELETE FROM tc92 WHERE atc920=20991601",
    "DELETE FROM tb91 WHERE atb910 IN (20991401,20991402)",
    "DELETE FROM aa98 WHERE id IN (20991801,20991802)",
    "DELETE FROM tc90 WHERE atc900 BETWEEN 20991301 AND 20991330",
    "DELETE FROM ac01 WHERE aac001 BETWEEN 20991211 AND 20991240",
    "DELETE FROM ab01 WHERE aab001=20991201",
    "DELETE FROM tb93 WHERE atb930=20991202",
    "DELETE FROM aa03 WHERE aaa030=999063",
]

FIX = [
    "INSERT INTO aa03 (aaa030, aaa031) VALUES (999063, '增减探针户头')",
    "INSERT INTO ab01 (aab001, aaa030, aaa031, aab004) VALUES (20991201, 999063, '增减探针户头', '增减探针单位')",
    "INSERT INTO tb93 (atb930, atb900, atb931, aab001, atb90y) VALUES (20991202, 20991251, '增减探针结算单元', 20991201, '1')",
    # ac01 20 人 (bc63 原班) + 20991232 (be 补行人)
    "INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20991232, '22018319990101232', '省医报减2')",
    # tc90: 社保 4 + 社保报减 + 转续保员
    "INSERT INTO tc90 (atc900, atb900, atb90r, atc90g, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa100, aaa401, aac008, aac006) VALUES (20991301, 20991251, '3', '1', 20991202, 20991211, '社保甲', '22018319990101211', '1', 209901, 20991201, '增减探针单位', '2099-01-03', '22010299', '1', '01', '1999-01-01')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa100, aaa401, aaa004, atc90k, aac008, aac006) VALUES (20991302, 20991251, '3', 20991202, 20991212, '社保乙', '22018319990101212', '1', 209901, 20991201, '增减探针单位', '2099-01-05', '22010299', '1', '900088', '01', '01', '1999-01-02')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa100, aaa401, aac008, aac006) VALUES (20991303, 20991251, '3', 20991202, 20991213, '社保跨年', '22018319990101213', '1', 209812, 20991201, '增减探针单位', '2098-11-20', '22010299', '1', '01', '1999-01-03')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa100, aaa401, aac008, aac006) VALUES (20991304, 20991251, '3', 20991202, 20991214, '社保跳过', '22018319990101214', '1', 209901, 20991201, '增减探针单位', '2099-01-05', '22010299', '1', '01', '1999-01-04')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atc90p, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa100, aaa401, aaa202, aaa301, atc90k, aac008, aac006) VALUES (20991305, 20991251, '5', '0', 20991202, 20991215, '社保报减', '22018319990101215', '1', 209806, 20991201, '增减探针单位', '2098-06-15', '22010299', '1', 209901, 2500, '07', '01', '1999-01-05')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa100, aaa401, aaa004, aac008, aac006) VALUES (20991318, 20991251, '3', 20991202, 20991229, '转续保员', '22018319990101229', '1', 209901, 20991201, '增减探针单位', '2099-01-05', '22010299', '1', '900088', '01', '1999-01-19')",
    # tc90: 省医保 2 (报增甲 + 原报减 aaa602=209812)
    "INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa110, aaa402, aaa603, aac004, aac005, aac008, aac006) VALUES (20991306, 20991251, '3', 20991202, 20991216, '省医甲', '22018319990101216', '1', 209901, 20991201, '增减探针单位', '2099-01-06', '22010299', '1', 209812, '1', '01', '01', '1999-01-06')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atc90pa, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa110, aaa402, aaa602, aac004, aac005, aac008, aac006) VALUES (20991307, 20991251, '5', '0', 20991202, 20991217, '省医报减', '22018319990101217', '1', 209812, 20991201, '增减探针单位', '2098-07-01', '22010299', '1', 209812, '1', '01', '01', '1999-01-07')",
    # tc90: be 补行 — aaa602=209901 恰等 (过 flag=3 主游标 且过 尾清场恰等谓词)
    "INSERT INTO tc90 (atc900, atb900, atb90r, atc90pa, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa110, aaa402, aaa602, aaa302, aac004, aac005, aac008, aac006) VALUES (20991321, 20991251, '5', '0', 20991202, 20991232, '省医报减2', '22018319990101232', '1', 209901, 20991201, '增减探针单位', '2099-01-01', '22010299', '1', 209901, 2700, '1', '01', '01', '1999-01-22')",
    # tc90: 市医保 2 (报增甲 + 报减 aaa602=209901 恰等)
    "INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa110, aaa402, aaa603, aac004, aac005, aac008, aac006) VALUES (20991308, 20991251, '3', 20991202, 20991218, '市医甲', '22018319990101218', '1', 209901, 20991201, '增减探针单位', '2099-01-06', '22010201', '1', 209812, '1', '01', '01', '1999-01-08')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atc90pa, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa110, aaa402, aaa602, aaa302, aac004, aac005, aac008, aac006) VALUES (20991309, 20991251, '5', '0', 20991202, 20991219, '市医报减', '22018319990101219', '1', 209812, 20991201, '增减探针单位', '2098-07-01', '22010201', '1', 209901, 2600, '1', '01', '01', '1999-01-09')",
    # tc90: 省工伤 2
    "INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa130, aaa404, aaa903, aac008, aac006) VALUES (20991310, 20991251, '3', 20991202, 20991220, '工伤甲', '22018319990101220', '1', 209901, 20991201, '增减探针单位', '2099-01-06', '22010299', '1', 209812, '01', '1999-01-10')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atc90pb, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa130, aaa404, aaa902, aaa305, aac004, aac005, aac008, aac006) VALUES (20991311, 20991251, '5', '0', 20991202, 20991221, '工伤报减', '22018319990101221', '1', 209812, 20991201, '增减探针单位', '2098-08-01', '22010299', '1', 209812, 200, '1', '01', '01', '1999-01-11')",
    # tc90: 公积金 省 4 + 市 3 (bc63 原班)
    "INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa120, aaa407, aaa503, aaa508, aaa501, atc905, aaa303, aac008, aac006) VALUES (20991312, 20991251, '3', 20991202, 20991222, '公积金开户', '22018319990101222', '1', 209901, 20991201, '增减探针单位', '2099-01-06', '22990299', '1', 209901, 209801, '209902', 3000, 3000, '01', '1999-01-12')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atc90w, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa120, aaa407, aaa502, aaa004, aaa303, atc905, aac008, aac006) VALUES (20991313, 20991251, '5', '0', 20991202, 20991223, '公积金启封', '22018319990101223', '1', 209809, 20991201, '增减探针单位', '2098-09-01', '22990299', '1', 209901, '900100', 3200, 3200, '01', '1999-01-13')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atc90w, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa120, aaa407, aaa508, aaa004, aaa501, aaa303, atc905, aac008, aac006) VALUES (20991314, 20991251, '3', '0', 20991202, 20991224, '公积金名单', '22018319990101224', '1', 209901, 20991201, '增减探针单位', '2099-01-06', '22990299', '1', 209901, '900101', '209902', 1500, 3000, '01', '1999-01-14')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atc90w, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa120, aaa407, aaa502, aaa004, aaa303, aac008, aac006) VALUES (20991319, 20991251, '5', '0', 20991202, 20991230, '公积金异议', '22018319990101230', '1', 209809, 20991201, '增减探针单位', '2098-09-01', '22990299', '1', 209901, '900104', 3200, '01', '1999-01-20')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa120, aaa407, aaa503, aaa501, atc905, aaa303, aac008, aac006) VALUES (20991315, 20991251, '3', 20991202, 20991225, '市开户', '22018319990101225', '1', 209901, 20991201, '增减探针单位', '2099-01-06', '22010201', '1', 209901, '209902', 3000, 3000, '01', '1999-01-15')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atc90w, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa120, aaa407, aaa502, aaa004, aaa303, atb90s, aac008, aac006) VALUES (20991316, 20991251, '5', '0', 20991202, 20991226, '市封存比', '22018319990101226', '1', 209901, 20991201, '增减探针单位', '2099-01-06', '22010201', '1', 209901, '900102', 3200, '12:7', '01', '1999-01-16')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atc90w, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa120, aaa407, aaa508, aaa004, aaa501, aaa303, aac008, aac006) VALUES (20991317, 20991251, '3', '0', 20991202, 20991227, '市名单', '22018319990101227', '1', 209901, 20991201, '增减探针单位', '2099-01-06', '22010201', '1', 209901, '900103', '209902', 1600, '01', '1999-01-17')",
    # ac01 20 人 (bc63 原班 20991211..20991230)
    "INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20991211, '22018319990101211', '社保甲')",
    "INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20991212, '22018319990101212', '社保乙')",
    "INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20991213, '22018319990101213', '社保跨年')",
    "INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20991214, '22018319990101214', '社保跳过')",
    "INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20991215, '22018319990101215', '社保报减')",
    "INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20991216, '22018319990101216', '省医甲')",
    "INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20991217, '22018319990101217', '省医报减')",
    "INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20991218, '22018319990101218', '市医甲')",
    "INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20991219, '22018319990101219', '市医报减')",
    "INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20991220, '22018319990101220', '工伤甲')",
    "INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20991221, '22018319990101221', '工伤报减')",
    "INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20991222, '22018319990101222', '公积金开户')",
    "INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20991223, '22018319990101223', '公积金启封')",
    "INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20991224, '22018319990101224', '公积金名单')",
    "INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20991225, '22018319990101225', '市开户')",
    "INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20991226, '22018319990101226', '市封存比')",
    "INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20991227, '22018319990101227', '市名单')",
    "INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20991229, '22018319990101229', '转续保员')",
    "INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20991230, '22018319990101230', '公积金异议')",
    # tc06 / tc90_zjbg / bp03 / tb91 盖章+比例 / tc92 / aa98 / tc9u_bp02 (bc63 原班)
    "INSERT INTO tc06 (atc060, aac001, aac003, aac002, atc061, atc062, aae002, aae100, aaa301) VALUES (20991501, 20991211, '社保甲', '22018319990101211', '03', '2', 209901, '1', 1234.56)",
    "INSERT INTO tc06 (atc060, aac001, aac003, aac002, atc061, atc062, aae002, aae100) VALUES (20991502, 20991214, '社保跳过', '22018319990101214', '02', '1', 209901, '1')",
    "INSERT INTO tc06 (atc060, aac001, aac003, aac002, atc061, aae002, aae100, atc067) VALUES (20991503, 20991230, '公积金异议', '22018319990101230', '05', 209901, '1', '1')",
    "INSERT INTO tc90_zjbg (bgid, atc900, aac001, aac003, aaa030, aaa100, aaa100_1, aaa301_1, aae002, aae100) VALUES (20991601, 20991302, 20991212, '社保乙', 999063, '22010299', '22010299', 2600, 209901, '1')",
    "INSERT INTO tc9w_bp03 (id, aae002, aac002, aac003, aaa001) VALUES (20991701, 209901, '22018319990101229', '转续保员', '900099')",
    "INSERT INTO tc9w_bp03 (id, aae002, aac002, aac003, aaa001) VALUES (20991702, 209901, '22018319990101215', '社保报减', '900098')",
    "INSERT INTO tb91 (atb910, atb911, atb912, atb91z) VALUES (20991401, '20', '3', 20991308)",
    "INSERT INTO tb91 (atb910, atb912) VALUES (20991402, '3')",
    "INSERT INTO tc92 (atc920, atb910, atc900, atb90s, atb90s_, atc921) VALUES (20991601, 20991402, 20991316, '12:7', '7:7', '2098-12-20')",
    "INSERT INTO aa98 (id, aaa981, aaa987, aaa988, aaa985) VALUES (20991801, '2', 209901, 209912, 1800)",
    "INSERT INTO aa98 (id, aaa981, aaa987, aaa988, aaa985) VALUES (20991802, '4', 209901, 209912, 2000)",
    "INSERT INTO tc9u_bp02 (baz001, baz002, atc9u0, aae002, aaa100, aaa030, aaa031, aac003, aac002, ace10a) VALUES (20991901, 20991901, 20991901, 209901, '22990299', 999063, '增减探针户头', '公积金启封', '22018319990101223', '1')",
    "INSERT INTO tc9u_bp02 (baz001, baz002, atc9u0, aae002, aaa100, aaa030, aaa031, aac003, aac002, ace10a) VALUES (20991902, 20991902, 20991902, 209901, '22990299', 999063, '增减探针户头', '公积金异议', '22018319990101230', '1')",
    "INSERT INTO tc9u_bp02 (baz001, baz002, atc9u0, aae002, aaa100, aaa030, aaa031, aac003, aac002, ace10a) VALUES (20991903, 20991903, 20991903, 209901, '22010201', 999063, '增减探针户头', '市开户', '22018319990101225', '1')",
]

tb91_hits = []  # P3 捕获的本跑 tb91 PK (显式清单清场 belt, aae019 标记为 suspenders)


def main():
    print(f"== probe405 {RUN} @ {BASE} (PGMODE={PGMODE}) ==")
    # ---- S0 重入自清 + 夹具 ----
    for q in TEARDOWN:
        sql(q)
    for q in FIX:
        sql(q)
    rec("S0 夹具在位", sql("SELECT COUNT(1) FROM tc90 WHERE atc900 BETWEEN 20991301 AND 20991330") == "20",
        f"tc90 夹具={sql('SELECT COUNT(1) FROM tc90 WHERE atc900 BETWEEN 20991301 AND 20991330')}(bc63 19 行+be 补行 20991321)")

    # ---- P1 报增回归 (a 社保 flag=1 / ax 省医保 flag=1) ----
    pre_w = count("SELECT COUNT(1) FROM tc9w WHERE aaa030=999063 AND atc9w1='1'")
    r = proc("PKG_保险人员增减.PRC_社保人员增减",
             {"aaa030": "999063", "aae002": M, "flag": "1", "aae011": USER, "aaa020": "22010299"})
    post_w = count("SELECT COUNT(1) FROM tc9w WHERE aaa030=999063 AND atc9w1='1'")
    rec("P1.a 社保报增 flag=1 code=1+落库", code(r) == 1 and post_w > pre_w,
        f"appCode={code(r)} delta={post_w - pre_w} msg={str(msg(r))[:80]}")
    pre_w2 = count("SELECT COUNT(1) FROM tc9w2 WHERE aaa030=999063 AND atc9w1='1'")
    r = proc("PKG_保险人员增减.PRC_省医保人员增减",
             {"aaa030": "999063", "aae002": M, "flag": "1", "aae011": USER, "aaa110": "22010299"})
    post_w2 = count("SELECT COUNT(1) FROM tc9w2 WHERE aaa030=999063 AND atc9w1='1'")
    rec("P1.ax 省医保报增 flag=1 code=1+落库", code(r) == 1 and post_w2 > pre_w2,
        f"appCode={code(r)} delta={post_w2 - pre_w2} msg={str(msg(r))[:80]}")

    # ---- P2 报减腿 (b/af/ag/be/bo flag='3' = 修复后 KINDS 同载荷) ----
    pre = count("SELECT COUNT(1) FROM tc9w WHERE aaa030=999063 AND atc9w1='3'")
    r = proc("PKG_保险人员增减.PRC_社保人员增减",
             {"aaa030": "999063", "aae002": M, "flag": "3", "aae011": USER, "aaa020": "22010299"})
    post = count("SELECT COUNT(1) FROM tc9w WHERE aaa030=999063 AND atc9w1='3'")
    rec("P2.b 社保报减 flag=3 code=1+落库>0", code(r) == 1 and post > pre,
        f"appCode={code(r)} delta={post - pre} msg={str(msg(r))[:80]}")
    got = rows("SELECT atc900, aac003 FROM tc9w WHERE aaa030=999063 AND atc9w1='3' ORDER BY atc900")
    rec("P2.b 内容点查(社保报减/社保甲/社保乙三行在)", any("20991305|社保报减" in g for g in got)
        and any("20991301|社保甲" in g for g in got) and any("20991302|社保乙" in g for g in got), str(got)[:150])
    k2 = sql("SELECT key2 IS NOT NULL FROM tc06 WHERE atc060=20991501")
    rec("P2.b TC06 key2 回写", k2 == "t", str(k2))

    pre = count("SELECT COUNT(1) FROM tc9w1 WHERE aaa030=999063 AND atc9w1='3'")
    r = proc("PKG_保险人员增减.PRC_市医保人员增减",
             {"aaa030": "999063", "aae002": M, "flag": "3", "aae011": USER, "aaa110": "22010201"})
    post = count("SELECT COUNT(1) FROM tc9w1 WHERE aaa030=999063 AND atc9w1='3'")
    rec("P2.af 市医保报减 flag=3 code=1+落库>0", code(r) == 1 and post > pre,
        f"appCode={code(r)} delta={post - pre} msg={str(msg(r))[:80]}")
    got = rows("SELECT atc900, aac003, abp014, abp016 FROM tc9w1 WHERE aaa030=999063 AND atc9w1='3' ORDER BY atc900")
    rec("P2.af 内容点查(市医报减 减少/ABP016=1)", any("20991309|市医报减|减少|1" in g for g in got), str(got)[:150])

    pre = count("SELECT COUNT(1) FROM tc9w2 WHERE aaa030=999063 AND atc9w1='3'")
    r = proc("PKG_保险人员增减.PRC_省医保人员增减",
             {"aaa030": "999063", "aae002": M, "flag": "3", "aae011": USER, "aaa110": "22010299"})
    post = count("SELECT COUNT(1) FROM tc9w2 WHERE aaa030=999063 AND atc9w1='3'")
    rec("P2.be 省医保报减 flag=3 code=1+落库>0", code(r) == 1 and post > pre,
        f"appCode={code(r)} delta={post - pre} msg={str(msg(r))[:80]}")
    got = rows("SELECT atc900, aac003, abp014 FROM tc9w2 WHERE aaa030=999063 AND atc9w1='3' ORDER BY atc900")
    rec("P2.be 内容点查(省医报减2 减少)", any("20991321|省医报减2|减少" in g for g in got), str(got)[:150])

    pre = count("SELECT COUNT(1) FROM tc9u WHERE aaa030=999063 AND aaa100='22990299'")
    r = proc("PKG_保险人员增减.PRC_公积金人员增减",
             {"aaa030": "999063", "aae002": M, "flag": "3", "aae011": USER, "aaa020": "22990299"})
    post = count("SELECT COUNT(1) FROM tc9u WHERE aaa030=999063 AND aaa100='22990299'")
    rec("P2.ag 公积金报减 flag=3 code=1+落库>0(过程不分支 flag·旧新两端同法)", code(r) == 1 and post > pre,
        f"appCode={code(r)} delta={post - pre} msg={str(msg(r))[:80]}")

    pre = count("SELECT COUNT(1) FROM tc9w3 WHERE aaa030=999063 AND atc9w1='3'")
    r = proc("PKG_保险人员增减.PRC_省工伤人员增减",
             {"aaa030": "999063", "aae002": M, "flag": "3", "aae011": USER, "aaa110": "22010299"})
    post = count("SELECT COUNT(1) FROM tc9w3 WHERE aaa030=999063 AND atc9w1='3'")
    rec("P2.bo 省工伤报减 flag=3 code=1+落库>0", code(r) == 1 and post > pre,
        f"appCode={code(r)} delta={post - pre} msg={str(msg(r))[:80]}")
    got = rows("SELECT atc900, aac003, abp014 FROM tc9w3 WHERE aaa030=999063 AND atc9w1='3' ORDER BY atc900")
    rec("P2.bo 内容点查(工伤报减 减少)", any("20991311|工伤报减|减少" in g for g in got), str(got)[:150])

    # ---- P3 H03 tb91 三键列断言 (恰等于本次 nextval·各归其域) ----
    w0_jian = sql("SELECT atc9w0 FROM tc9w WHERE aaa030=999063 AND atc9w1='3' AND aac003='社保报减' ORDER BY atc9w0 DESC LIMIT 1")
    w0_zeng = sql("SELECT atc9w0 FROM tc9w WHERE aaa030=999063 AND atc9w1='1' AND aac003='社保甲' ORDER BY atc9w0 DESC LIMIT 1")
    rec("P3 前置(报减/报增 atc9w0 各得一行)", bool(w0_jian) and bool(w0_zeng), f"jian={w0_jian} zeng={w0_zeng}")

    for tag, w0, cflag, atb911_exp in (("报减flag=2", w0_jian, "2", "32"), ("报增flag=1", w0_zeng, "1", "31")):
        pre10, pre1, pre2 = seqv("seq_tb91_atb910"), seqv("seq_sys_baz001"), seqv("seq_sys_baz002")
        r = proc("PKG_人才派遣.PRC_COM_TC9W",
                 {"atc9w0": w0, "flag": cflag, "aae011": USER, "aae017": "4101",
                  "aae019": "探针经办405", "aae020": "探针机构405", "aae022": "220100"})
        post10, post1, post2 = seqv("seq_tb91_atb910"), seqv("seq_sys_baz001"), seqv("seq_sys_baz002")
        hit = rows(f"SELECT atb910, baz001, baz002, atb911, atb912, atb91z, aae019 FROM tb91 WHERE atb91z={w0} AND atb911='{atb911_exp}'")
        ok_hit = len(hit) == 1
        rec(f"P3.{tag} COM_TC9W code=1+tb91 行落", code(r) == 1 and ok_hit,
            f"appCode={code(r)} tb91={hit}")
        if ok_hit:
            a10, b1, b2, a911, a912, a91z, a019 = hit[0].split("|")
            tb91_hits.append(a10)
            rec(f"P3.{tag} atb910 恰=seq_tb91_atb910 本次值(修前恒=baz001 域 1e8 段=串插)",
                int(a10) == post10 and pre10 < post10, f"atb910={a10} win=({pre10},{post10}]")
            rec(f"P3.{tag} baz001 恰=seq_sys_baz001 本次值", int(b1) == post1 and pre1 < post1,
                f"baz001={b1} win=({pre1},{post1}]")
            rec(f"P3.{tag} baz002 恒=seq_sys_baz002 本次值", int(b2) == post2 and pre2 < post2,
                f"baz002={b2} win=({pre2},{post2}]")
            rec(f"P3.{tag} atb911={atb911_exp}/atb912=2/三值互异", a911 == atb911_exp and a912 == "2"
                and len({a10, b1, b2}) == 3, f"{a911}/{a912}")

    # ---- 域卫生总断言: 本跑 tb91 全部 atb910<1e8(tb910 域) 且非 baz001 段 ----
    if tb91_hits:
        bad = sql(f"SELECT COUNT(1) FROM tb91 WHERE atb910 IN ({','.join(tb91_hits)}) AND atb910>=100000000")
        rec("P3 卫生: 本跑 tb91 零 1e8 段串插行", bad == "0", f"bad={bad}")

    # ---- S9 清场 ----
    for q in TEARDOWN:
        sql(q)
    left = []
    for t, q in (("tc9w", "SELECT COUNT(1) FROM tc9w WHERE aaa030=999063"),
                 ("tc9w2", "SELECT COUNT(1) FROM tc9w2 WHERE aaa030=999063"),
                 ("tb91(405)", "SELECT COUNT(1) FROM tb91 WHERE aae019='探针经办405'"),
                 ("tb91(夹具)", "SELECT COUNT(1) FROM tb91 WHERE atb910 IN (20991401,20991402)"),
                 ("tc90", "SELECT COUNT(1) FROM tc90 WHERE atc900 BETWEEN 20991301 AND 20991330")):
        left.append(f"{t}={sql(q)}")
    rec("S9 清场全零", all(x.split("=")[1] == "0" for x in left), " ".join(left))

    print(f"\n== probe405 {RUN}: PASS={len(PASS)} FAIL={len(FAIL)} ==")
    if FAIL:
        for f in FAIL:
            print("  ❌", f)
        sys.exit(1)


if __name__ == "__main__":
    main()
