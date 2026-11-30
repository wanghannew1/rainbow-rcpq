#!/usr/bin/env python3
"""e2e_bc63_insstaff.py — 险种人员增减族 12件 新旧同判 (桥单 20261130-062 B6-3)。
对象: PKG_保险人员增减 五险种人员增减(社保/省医保/市医保/省工伤/公积金)+四报增员工(省医保/市医保/
  社保/公积金)+社保新参保转续保 + PKG_RCPQ.PRC_GENARATE_AA97(body 全注释 no-op 面) +
  PKG_人才派遣.PRC_COM_TC9W(TB91 汇总 31/32)。
夹具: 与旧侧探针 scripts/db/SupBxryzzOld.java 逐字同源(aa03@999063/ab01@20991201/tb93@20991202/
  ac01 20 人 20991211..20991230/tc90 20991301..20991320/tc06 T1-T6/tc90_zjbg 20991601/
  tc9w_bp03 B1+B2/tb91 20991401 盖章+20991402 比例/tc92 20991601/aa98 省2+市4/tc9u_bp02 三行)。
判据: work/bc63_old.txt 逐值同判; 豁免列=序列配号(atc9w0/baz001/atc9u0/atc0a0/atb910)+
  时间列(aae036)+经办人(aae011 旧=yangww 新=jiaq)。
已知库差(台账化): PG 同步库无 UK_TC9W/UK_TC9W1/UK_TC9W2(生产 Oracle 两库皆有) → DUP 静默/报增
  员工 ORA-00001 错面在 PG 侧表现为自由插入; e2e 按 PG 实相断言并注记。
用法: python3 scripts/e2e_bc63_insstaff.py
"""
import json
import subprocess
import sys
import urllib.request
from urllib.parse import quote

PG = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
BASE = "http://localhost:8080"
USER = "jiaq"
M = "209901"

PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(("✅" if ok else "❌"), name, ("— " + detail if detail else ""))


def sql(q):
    r = subprocess.run(["psql", PG, "-tAc", q], capture_output=True, text=True)
    if r.returncode != 0:
        print("SQL-ERR:", q[:70], r.stderr.strip().splitlines()[:1])
    return (r.stdout or "").strip()


def rows(q):
    out = sql(q)
    return [ln for ln in out.split("\n") if ln] if out else []


def dec(v):
    from decimal import Decimal as D
    if v is None:
        return None
    try:
        d = D(str(v)).normalize()
        return str(d.quantize(1)) if d == d.to_integral_value() else str(d)
    except Exception:
        return str(v)


def normd(row):
    return '|'.join(dec(x) if x and x.replace('.', '').replace('-', '').isdigit() else (x or '') for x in row.split('|'))


def proc(name, body):
    req = urllib.request.Request(f"{BASE}/proc/{quote(name, safe='')}", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())


def code(r):
    return r.get("appCode")


def msg(r):
    return r.get("errMsg")


TEARDOWN = [
    "DELETE FROM tc9w WHERE aaa030=999063 OR atc900 BETWEEN 20991301 AND 20991320 OR atc9w0=20999901",
    "DELETE FROM tc9w1 WHERE aaa030=999063 OR atc900 BETWEEN 20991301 AND 20991320",
    "DELETE FROM tc9w2 WHERE aaa030=999063 OR atc900 BETWEEN 20991301 AND 20991320",
    "DELETE FROM tc9w3 WHERE aaa030=999063 OR atc900 BETWEEN 20991301 AND 20991320",
    "DELETE FROM tc9u WHERE aaa030=999063 OR atc900 BETWEEN 20991301 AND 20991320",
    "DELETE FROM tc9u_bp01 WHERE aaa030=999063 OR atc900 BETWEEN 20991301 AND 20991320",
    "DELETE FROM tc0a WHERE aaa030=999063 OR atc900 BETWEEN 20991301 AND 20991320",
    "DELETE FROM tc9u_bp02 WHERE aaa030=999063",
    "DELETE FROM tc06 WHERE atc060 IN (20991501,20991502,20991503)",
    "DELETE FROM tc90_zjbg WHERE bgid=20991601",
    "DELETE FROM tc9w_bp03 WHERE id IN (20991701,20991702)",
    "DELETE FROM tc92 WHERE atc920=20991601",
    "DELETE FROM tb91 WHERE atb910 IN (20991401,20991402) OR atb91z BETWEEN 20991301 AND 20991320 OR atb911 IN ('31','32') AND aae011='jiaq'",
    "DELETE FROM aa98 WHERE id IN (20991801,20991802)",
    "DELETE FROM tc90 WHERE atc900 BETWEEN 20991301 AND 20991320",
    "DELETE FROM ac01 WHERE aac001 BETWEEN 20991211 AND 20991230",
    "DELETE FROM ab01 WHERE aab001=20991201",
    "DELETE FROM tb93 WHERE atb930=20991202",
    "DELETE FROM aa03 WHERE aaa030=999063",
]

FIX = [
    "INSERT INTO aa03 (aaa030, aaa031) VALUES (999063, '增减探针户头')",
    "INSERT INTO ab01 (aab001, aaa030, aaa031, aab004) VALUES (20991201, 999063, '增减探针户头', '增减探针单位')",
    "INSERT INTO tb93 (atb930, atb900, atb931, aab001, atb90y) VALUES (20991202, 20991251, '增减探针结算单元', 20991201, '1')",
]
_NAMES = ["社保甲", "社保乙", "社保跨年", "社保跳过", "社保报减", "省医甲", "省医报减", "市医甲", "市医报减",
          "工伤甲", "工伤报减", "公积金开户", "公积金启封", "公积金名单", "市开户", "市封存比", "市名单",
          "转续保员", "公积金异议"]
for i, nm in enumerate(_NAMES):
    FIX.append("INSERT INTO ac01 (aac001, aac002, aac003) VALUES (%d, '220183199901%05d', '%s')" % (20991211 + i, 211 + i, nm))

FIX += [
    # 社保
    "INSERT INTO tc90 (atc900, atb900, atb90r, atc90g, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa100, aaa401, aac008, aac006) VALUES (20991301, 20991251, '3', '1', 20991202, 20991211, '社保甲', '22018319990101211', '1', 209901, 20991201, '增减探针单位', '2099-01-03', '22010299', '1', '01', '1999-01-01')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa100, aaa401, aaa004, atc90k, aac008, aac006) VALUES (20991302, 20991251, '3', 20991202, 20991212, '社保乙', '22018319990101212', '1', 209901, 20991201, '增减探针单位', '2099-01-05', '22010299', '1', '900088', '01', '01', '1999-01-02')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa100, aaa401, aac008, aac006) VALUES (20991303, 20991251, '3', 20991202, 20991213, '社保跨年', '22018319990101213', '1', 209812, 20991201, '增减探针单位', '2098-11-20', '22010299', '1', '01', '1999-01-03')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa100, aaa401, aac008, aac006) VALUES (20991304, 20991251, '3', 20991202, 20991214, '社保跳过', '22018319990101214', '1', 209901, 20991201, '增减探针单位', '2099-01-05', '22010299', '1', '01', '1999-01-04')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atc90p, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa100, aaa401, aaa202, aaa301, atc90k, aac008, aac006) VALUES (20991305, 20991251, '5', '0', 20991202, 20991215, '社保报减', '22018319990101215', '1', 209806, 20991201, '增减探针单位', '2098-06-15', '22010299', '1', 209901, 2500, '07', '01', '1999-01-05')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa100, aaa401, aaa004, aac008, aac006) VALUES (20991318, 20991251, '3', 20991202, 20991229, '转续保员', '22018319990101229', '1', 209901, 20991201, '增减探针单位', '2099-01-05', '22010299', '1', '900088', '01', '1999-01-19')",
    # 省医保
    "INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa110, aaa402, aaa603, aac004, aac005, aac008, aac006) VALUES (20991306, 20991251, '3', 20991202, 20991216, '省医甲', '22018319990101216', '1', 209901, 20991201, '增减探针单位', '2099-01-06', '22010299', '1', 209812, '1', '01', '01', '1999-01-06')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atc90pa, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa110, aaa402, aaa602, aac004, aac005, aac008, aac006) VALUES (20991307, 20991251, '5', '0', 20991202, 20991217, '省医报减', '22018319990101217', '1', 209812, 20991201, '增减探针单位', '2098-07-01', '22010299', '1', 209812, '1', '01', '01', '1999-01-07')",
    # 市医保
    "INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa110, aaa402, aaa603, aac004, aac005, aac008, aac006) VALUES (20991308, 20991251, '3', 20991202, 20991218, '市医甲', '22018319990101218', '1', 209901, 20991201, '增减探针单位', '2099-01-06', '22010201', '1', 209812, '1', '01', '01', '1999-01-08')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atc90pa, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa110, aaa402, aaa602, aaa302, aac004, aac005, aac008, aac006) VALUES (20991309, 20991251, '5', '0', 20991202, 20991219, '市医报减', '22018319990101219', '1', 209812, 20991201, '增减探针单位', '2098-07-01', '22010201', '1', 209901, 2600, '1', '01', '01', '1999-01-09')",
    # 省工伤
    "INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa130, aaa404, aaa903, aac008, aac006) VALUES (20991310, 20991251, '3', 20991202, 20991220, '工伤甲', '22018319990101220', '1', 209901, 20991201, '增减探针单位', '2099-01-06', '22010299', '1', 209812, '01', '1999-01-10')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atc90pb, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa130, aaa404, aaa902, aaa305, aac004, aac005, aac008, aac006) VALUES (20991311, 20991251, '5', '0', 20991202, 20991221, '工伤报减', '22018319990101221', '1', 209812, 20991201, '增减探针单位', '2098-08-01', '22010299', '1', 209812, 200, '1', '01', '01', '1999-01-11')",
    # 公积金省 (区划 22990299: SUBSTR(,3,2)='99')
    "INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa120, aaa407, aaa503, aaa508, aaa501, atc905, aaa303, aac008, aac006) VALUES (20991312, 20991251, '3', 20991202, 20991222, '公积金开户', '22018319990101222', '1', 209901, 20991201, '增减探针单位', '2099-01-06', '22990299', '1', 209901, 209801, '209902', 3000, 3000, '01', '1999-01-12')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atc90w, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa120, aaa407, aaa502, aaa004, aaa303, atc905, aac008, aac006) VALUES (20991313, 20991251, '5', '0', 20991202, 20991223, '公积金启封', '22018319990101223', '1', 209809, 20991201, '增减探针单位', '2098-09-01', '22990299', '1', 209901, '900100', 3200, 3200, '01', '1999-01-13')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atc90w, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa120, aaa407, aaa508, aaa004, aaa501, aaa303, atc905, aac008, aac006) VALUES (20991314, 20991251, '3', '0', 20991202, 20991224, '公积金名单', '22018319990101224', '1', 209901, 20991201, '增减探针单位', '2099-01-06', '22990299', '1', 209901, '900101', '209902', 1500, 3000, '01', '1999-01-14')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atc90w, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa120, aaa407, aaa502, aaa004, aaa303, aac008, aac006) VALUES (20991319, 20991251, '5', '0', 20991202, 20991230, '公积金异议', '22018319990101230', '1', 209809, 20991201, '增减探针单位', '2098-09-01', '22990299', '1', 209901, '900104', 3200, '01', '1999-01-20')",
    # 公积金市
    "INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa120, aaa407, aaa503, aaa501, atc905, aaa303, aac008, aac006) VALUES (20991315, 20991251, '3', 20991202, 20991225, '市开户', '22018319990101225', '1', 209901, 20991201, '增减探针单位', '2099-01-06', '22010201', '1', 209901, '209902', 3000, 3000, '01', '1999-01-15')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atc90w, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa120, aaa407, aaa502, aaa004, aaa303, atb90s, aac008, aac006) VALUES (20991316, 20991251, '5', '0', 20991202, 20991226, '市封存比', '22018319990101226', '1', 209901, 20991201, '增减探针单位', '2099-01-06', '22010201', '1', 209901, '900102', 3200, '12:7', '01', '1999-01-16')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atc90w, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa120, aaa407, aaa508, aaa004, aaa501, aaa303, aac008, aac006) VALUES (20991317, 20991251, '3', '0', 20991202, 20991227, '市名单', '22018319990101227', '1', 209901, 20991201, '增减探针单位', '2099-01-06', '22010201', '1', 209901, '900103', '209902', 1600, '01', '1999-01-17')",
    # tc06/zjbg/bp03/tb91/tc92/aa98/bp02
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

TC9W_COLS = ("atc9w1,atc9w2,atc9w8,aaa100,aaa030,aae002,atc900,aac001,aac003,aae003,abp002,abp003,"
             "abp004,abp005,abp006,abp007,abp008,abp009,abp00b,abp00c,abp00g,abp00h,abp00k,abp012,"
             "abp013,abp014,abp015,abp101,abp103,abp104,abp106,abp109,abp201,abpzzz,ifsyb")
# 期望值: (atc900, aac003, 差异字段) — 豁免 atc9w0/baz001; aac003 作行锚
# A/B 循环行: aae003=月 + abp005/008/013/015/101/109=atc90c 串(跨年段=段首); C 同月行 aaa203=NULL → 派生空
def _tc9w(atc900, aac001, name, ymd, aae003, cs5, cs):
    return ("1|0|1|22010299|999063|209901|%s|%s|%s|%s|1999/%s|1 男|01 汉族|%s|99 其他|1 原固定职工|%s|0 否|"
            "0 普通人员|90 其他|%s||11 本地非农业户口（本地城镇）||%s|6201 人员续保|%s|%s|汉族|职员|男|%s||0|0") % (
        atc900, aac001, name, aae003, ymd, cs5, cs, name, aae003 and cs, cs, cs, aae003 and cs)


TC9W_EXPECT = [
    _tc9w("20991301", "20991211", "社保甲", "01/01", "209901", "20990103", "20990103"),
    _tc9w("20991302", "20991212", "社保乙", "01/02", "209901", "20990105", "20990105"),
    _tc9w("20991303", "20991213", "社保跨年", "01/03", "209811", "20981120", "20981120"),
    _tc9w("20991303", "20991213", "社保跨年", "01/03", "209901", "20981120", "20990101"),
    _tc9w("20991301", "20991211", "社保甲", "01/01", "", "20990103", ""),
    _tc9w("20991302", "20991212", "社保乙", "01/02", "", "20990105", ""),
    _tc9w("20991318", "20991229", "转续保员", "01/19", "", "20990105", ""),
]


def main():
    print("== 前置清场 ==")
    for q in TEARDOWN:
        sql(q)
    print("== 夹具 ==")
    for q in FIX:
        r = subprocess.run(["psql", PG, "-tAc", q], capture_output=True, text=True)
        if r.returncode != 0:
            print("FIX-ERR:", q[:80], r.stderr.strip().splitlines()[:1])

    # ---------- 门面 ----------
    r = proc("PKG_保险人员增减.PRC_社保人员增减", {"aaa030": "999999", "aae002": M, "flag": "1", "aae011": USER, "aaa020": "22010299"})
    rec("社保增减 户头查无 -1", code(r) == -1 and msg(r) == "查询险金户头名称出错", str(msg(r)))
    r = proc("PKG_保险人员增减.PRC_社保人员增减", {"aaa030": "999063", "aae002": M, "flag": "1", "aae011": "ZZZZZZ", "aaa020": "22010299"})
    rec("社保增减 用户查无 -1", code(r) == -1 and msg(r) == "查询经办用户出错", str(msg(r)))

    # ---------- 社保 flag=1 ----------
    r = proc("PKG_保险人员增减.PRC_社保人员增减", {"aaa030": "999063", "aae002": M, "flag": "1", "aae011": USER, "aaa020": "22010299"})
    rec("社保增减 flag=1 code=1", code(r) == 1, str(msg(r)))
    got = sorted(rows(f"SELECT {TC9W_COLS} FROM tc9w WHERE aaa030=999063 AND atc9w1='1'"))
    exp = sorted(TC9W_EXPECT)
    rec("社保报增 7行逐值(A/B/跨年两段/C 三行) P4 跳", got == exp and not any("20991304" in g for g in got),
        "" if got == exp else "\n".join("GOT " + g for g in got if g not in exp)[:400] + "\n" + "\n".join("EXP " + g for g in exp if g not in got)[:400])
    # 跨年分段 aaa203/abp008: 209811 段 abp008=20981120, 209901 段 abp008=20990101 (旧侧 #3/#4)
    seg = rows("SELECT aae003, abp008 FROM tc9w WHERE aaa030=999063 AND atc900=20991303 ORDER BY aae003")
    rec("社保跨年 分段字段", seg == ["209811|20981120", "209901|20990101"], str(seg))

    # ---------- 社保 flag=3 ----------
    r = proc("PKG_保险人员增减.PRC_社保人员增减", {"aaa030": "999063", "aae002": M, "flag": "3", "aae011": USER, "aaa020": "22010299"})
    rec("社保增减 flag=3 code=1", code(r) == 1, str(msg(r)))
    jian = rows("SELECT atc900, aac003, replace(abp014, chr(10), '¶'), abp201 FROM tc9w WHERE aaa030=999063 AND atc9w1='3' ORDER BY atc900")
    exp3 = ["20991301|社保甲|¶        ¶        自动离职|其他",
            "20991302|社保乙|¶        ¶        自动离职|解除合同",
            "20991305|社保报减|¶        ¶        自动离职|自动离职"]
    rec("社保报减 3行(ABP014 字面换行+ABP201 三分)", jian == exp3, str(jian)[:150])
    k2 = sql("SELECT key2 IS NOT NULL FROM tc06 WHERE atc060=20991501")
    rec("社保报减A TC06 key2 回写", k2 == "t", str(k2))

    # ---------- 转续保 ----------
    r = proc("PKG_保险人员增减.PRC_社保新参保转续保", {"aae002": M})
    rec("转续保 code=1(逐行 continue 面)", code(r) == 1, str(msg(r)))
    bp = rows("SELECT id, aac003, aaa001, ace10a, ace10b, atc9w0 IS NOT NULL FROM tc9w_bp03 ORDER BY id")
    expbp = ["20991701|转续保员|900099|1||t", "20991702|社保报减|900098|2|该人员异动类型非新参保和续保不能修改||f"]
    rec("转续保 BP03 双面", bp == expbp, str(bp))
    zxb = rows("SELECT atc9w1, aaa001 FROM tc9w WHERE aac001='20991229'")
    rec("转续保 TC9W 改型", zxb == ["2|900099"], str(zxb))

    # ---------- 社保报增员工 ----------
    r = proc("PKG_保险人员增减.PRC_社保报增员工", {"id": "20991301", "aae002": M, "aaa030": "999063", "aaa020": "22010299", "aae011": USER})
    rec("社保报增员工 code=1", code(r) == 1, str(msg(r)))
    r = proc("PKG_保险人员增减.PRC_社保报增员工", {"id": "20999999", "aae002": M, "aaa030": "999063", "aaa020": "22010299", "aae011": USER})
    rec("社保报增员工 查无 -1", code(r) == -1 and msg(r) == "未查询到员工信息", str(msg(r)))
    r = proc("PKG_保险人员增减.PRC_社保报增员工", {"id": "20991301", "aae002": None, "aaa030": "999063", "aaa020": "22010299", "aae011": USER})
    rec("社保报增员工 月空 -1", code(r) == -1 and msg(r) == "业务年月不能为空", str(msg(r)))
    n_p1 = sql("SELECT COUNT(1) FROM tc9w WHERE aac001='20991211' AND atc9w1='1'")
    rec("社保报增员工 P1 第三行(PG 无 UK_TC9W 自由插入, 台账面)", n_p1 == "3", str(n_p1))

    # ---------- 省医保 ----------
    r = proc("PKG_保险人员增减.PRC_省医保人员增减", {"aaa030": "999063", "aae002": M, "flag": "1", "aae011": USER, "aaa110": "22010299"})
    rec("省医保增减 flag=1", code(r) == 1, str(msg(r)))
    r = proc("PKG_保险人员增减.PRC_省医保人员增减", {"aaa030": "999063", "aae002": M, "flag": "3", "aae011": USER, "aaa110": "22010299"})
    rec("省医保增减 flag=3", code(r) == 1, str(msg(r)))
    w2 = rows("SELECT baz001, atc9w1, aaa100, aae002, atc900, aac003, abp004, abp005, abp00c, abpzzz, aaa90y FROM tc9w2 WHERE aaa030=999063")
    expw2 = ["1|1|22010299|209901|20991306|省医甲|19990106|1 男|11 本市城镇户口|0|90"]
    rec("省医保 TC9W2 报增行", w2 == expw2, str(w2))
    r = proc("PKG_保险人员增减.PRC_省医保报增员工", {"id": "20991306", "aae002": M, "aaa030": "999063", "aaa020": "22010299", "aae011": USER})
    # 旧侧=ORA-00001 错面; PG 无 UK_TC9W2 → 自由插入 happy(台账库差)
    rec("省医保报增员工 PG happy(无 UK 库差)", code(r) == 1, str(msg(r)))
    w2p7 = sql("SELECT COUNT(1) FROM tc9w2 WHERE aac001='20991216'")
    rec("省医保报增员工 P7 第二行", w2p7 == "2", str(w2p7))

    # ---------- 市医保 ----------
    r = proc("PKG_保险人员增减.PRC_市医保人员增减", {"aaa030": "999063", "aae002": M, "flag": "1", "aae011": USER, "aaa110": "22010201"})
    rec("市医保增减 flag=1", code(r) == 1, str(msg(r)))
    r = proc("PKG_保险人员增减.PRC_市医保人员增减", {"aaa030": "999063", "aae002": M, "flag": "3", "aae011": USER, "aaa110": "22010201"})
    rec("市医保增减 flag=3", code(r) == 1, str(msg(r)))
    w1 = rows("SELECT baz001, atc9w1, aaa100, atc900, aac003, abp004, abp00f, abp014, abp016 FROM tc9w1 WHERE aaa030=999063 ORDER BY atc9w1")
    expw1 = ["1|1|22010201|20991308|市医甲|19990108|130000||",
             "1|3|22010201|20991309|市医报减|19990109||减少|1"]
    rec("市医保 TC9W1 双行(ABP00F 分旗+ABP016)", w1 == expw1, str(w1))
    gz = rows("SELECT abp005, atc9w2 FROM tc9w1 WHERE aac001='20991218'")
    rec("市医保 AAE036 盖章面+业务状态", gz == ["1 男|2"], str(gz))
    r = proc("PKG_保险人员增减.PRC_市医保报增员工", {"id": "20991308", "aae002": M, "aaa030": "999063", "aaa020": "22010201", "aae011": USER})
    rec("市医保报增员工 PG happy(无 UK 库差)", code(r) == 1, str(msg(r)))
    w1p9 = sql("SELECT COUNT(1) FROM tc9w1 WHERE aac001='20991218'")
    rec("市医保报增员工 P9 第二行", w1p9 == "2", str(w1p9))

    # ---------- 省工伤 ----------
    r = proc("PKG_保险人员增减.PRC_省工伤人员增减", {"aaa030": "999063", "aae002": M, "flag": "1", "aae011": USER, "aaa110": "22010299"})
    rec("省工伤增减 flag=1", code(r) == 1, str(msg(r)))
    r = proc("PKG_保险人员增减.PRC_省工伤人员增减", {"aaa030": "999063", "aae002": M, "flag": "3", "aae011": USER, "aaa110": "22010299"})
    rec("省工伤增减 flag=3", code(r) == 1, str(msg(r)))
    w3 = rows("SELECT atc9w1, atc900, aac003, abp004, abp005, abp00c, abp00f, abp014, aaa90y, atc9w8, atc9w2, abpzzz FROM tc9w3 WHERE aaa030=999063 ORDER BY atc9w1")
    expw3 = ["1|20991310|工伤甲|19990110||11 本市城镇户口|130000||90|1|2|0",
             "3|20991311|工伤报减|19990111|1 男|11 本地非农业户口（本地城镇）||减少|90|1|2|0"]
    rec("省工伤 TC9W3 双行(报增 ABP005 NULL/报减裸查)", w3 == expw3, str(w3))

    # ---------- 公积金 省 ----------
    r = proc("PKG_保险人员增减.PRC_公积金人员增减", {"aaa030": "999063", "aae002": M, "flag": "1", "aae011": USER, "aaa020": "22990299"})
    rec("公积金省增减", code(r) == 1, str(msg(r)))
    us = rows("SELECT atc900, aac003, atc9u1, atc9uy, aaa004, abp004, abp009, atc9u8, atc9u2, atc9uz, aaa100, abpzzz FROM tc9u WHERE aaa030=999063 AND aaa100='22990299' ORDER BY aac001")
    expus = ["20991312|公积金开户|1|||19990112|3000|1|1|10|22990299|0",
             "20991313|公积金启封|3||900100||3200|1|1|10|22990299|0",
             "20991314|公积金名单|2||900101||1500|1|1|10|22990299|0"]
    rec("公积金省 TC9U 三行(开户/封存/启封)", [normd(x) for x in us] == expus, str(us))
    t0 = rows("SELECT aae002, atc900, aac003, aaa303, aaa303_1, atc0a1, aae013, aae114, aaa020, aaa021, aaa001, atc90w FROM tc0a WHERE aaa030=999063")
    expt0 = ["209901|20991314|公积金名单|1500|1800|0|自动|1|22990299|22990299|900101|0"]
    rec("公积金省 TC0A 名单", [normd(x) for x in t0] == expt0, str(t0))
    b1 = rows("SELECT aac003, abp002, abp00c, aaa100 FROM tc9u_bp01 WHERE aaa030=999063")
    expb1 = ["公积金名单|01|209901|22990299"]
    rec("公积金省 TC9U_BP01 补缴", b1 == expb1, str(b1))
    bp2 = rows("SELECT baz001, aac003, ace10a, ace10b FROM tc9u_bp02 WHERE baz001 IN (20991901,20991902,20991903) ORDER BY baz001")
    expbp2 = ["20991901|公积金启封|1|封存", "20991902|公积金异议|1|新开户", "20991903|市开户|1|"]
    rec("公积金 BP02 标注(省相: 封存/新开户/市相 NULL)", bp2 == expbp2, str(bp2))
    n_p20 = sql("SELECT COUNT(1) FROM tc9u WHERE aac001='20991230'")
    rec("公积金 P20 异议门静默跳", n_p20 == "0", str(n_p20))

    # ---------- 公积金 市 ----------
    r = proc("PKG_保险人员增减.PRC_公积金人员增减", {"aaa030": "999063", "aae002": M, "flag": "1", "aae011": USER, "aaa020": "22010201"})
    rec("公积金市增减", code(r) == 1, str(msg(r)))
    ui = rows("SELECT atc900, aac003, atc9u1, atc9uy, aaa004, abp009, abp00v, abp00w, aaa100 FROM tc9u WHERE aaa030=999063 AND aaa100='22010201' ORDER BY aac001, atc9u1")
    expui = ["20991315|市开户|1|1||3000|||22010201",
             "20991316|市封存比|3|4|900102|3200|2|4|22010201",
             "20991316|市封存比|4|7|900102|3200|2||22010201",
             "20991317|市名单|2|2|900103|1600|||22010201"]
    rec("公积金市 TC9U 四行(开户/封存/比例调整/名单启封)", [normd(x) for x in ui] == expui, str(ui))
    bp2b = sql("SELECT ace10b FROM tc9u_bp02 WHERE baz001=20991903")
    rec("公积金 BP02 市相标注=新开户", bp2b == "新开户", str(bp2b))

    # ---------- 公积金报增员工 (省市双支齐发面) ----------
    r = proc("PKG_保险人员增减.PRC_公积金报增员工", {"id": "20991312", "aae002": M, "aaa030": "999063", "aaa020": "22990299", "aae011": USER})
    rec("公积金报增员工 code=1", code(r) == 1, str(msg(r)))
    p13 = rows("SELECT atc9u1, atc9uy FROM tc9u WHERE aac001='20991222' ORDER BY atc9u0")
    exp13 = [["1", ""], ["1", ""], ["1", "1"]]  # 省编排行/报增省支行/报增市支行('99'≠'00' 双发)
    got13 = [[a or "", b or ""] for a, b in (x.split("|") for x in p13)]
    rec("公积金报增员工 P13 三行(省开户+省支+市支<>00)", got13 == exp13, str(got13))

    # ---------- AA97 no-op + COM_TC9W ----------
    r = proc("PKG_RCPQ.PRC_GENARATE_AA97", {"aae002": M, "aae011": USER})
    rec("AA97 no-op 面", code(r) == 1 and not msg(r), str(msg(r)))
    atc9w0 = sql("SELECT atc9w0 FROM tc9w WHERE aac001='20991229' LIMIT 1")
    r = proc("PKG_人才派遣.PRC_COM_TC9W", {"atc9w0": atc9w0, "flag": "1", "aae011": USER, "aae017": "10101", "aae019": "探针经办", "aae020": "探针机构", "aae022": "220100"})
    rec("COM_TC9W code=1", code(r) == 1, str(msg(r)))
    tb = rows("SELECT atb91z, atb911, atb912 FROM tb91 WHERE atb911='31' AND atb91z::text ~ '^1'")
    rec("COM_TC9W TB91 31/2 盖 atc9w0", len(tb) == 1 and tb[0].endswith("|31|2"), str(tb))
    r = proc("PKG_人才派遣.PRC_COM_TC9W", {"atc9w0": "20999999", "flag": "1", "aae011": USER, "aae017": "10101", "aae019": "探针经办", "aae020": "探针机构", "aae022": "220100"})
    rec("COM_TC9W 查无 -1(ORA-01403 文案)", code(r) == -1 and msg(r) == "生成社保异动信息出错，错误信息：ORA-01403: 未找到任何数据，请将错误信息发给维护工程师", str(msg(r)))

    # ---------- 市公积金补缴 错面 ----------
    sql("INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa120, aaa407, aaa503, aaa501, atc905, aaa303, aac008, aac006) VALUES (20991320, 20991251, '3', 20991202, 20991231, '市补缴错', '22018319990101231', '1', 209901, 20991201, '增减探针单位', '2099-01-06', '22010201', '1', 209901, NULL, 3000, 3000, '01', '1999-01-21')" if False else "INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20991231, '22018319990101231', '市补缴错')")
    sql("INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa120, aaa407, aaa503, aaa501, atc905, aaa303, aac008, aac006) VALUES (20991320, 20991251, '3', 20991202, 20991231, '市补缴错', '22018319990101231', '1', 209901, 20991201, '增减探针单位', '2099-01-06', '22010201', '1', 209901, NULL, 3000, 3000, '01', '1999-01-21')")
    r = proc("PKG_保险人员增减.PRC_公积金人员增减", {"aaa030": "999063", "aae002": M, "flag": "1", "aae011": USER, "aaa020": "22010201"})
    rec("市补缴 aaa501 NULL 错面(旧【20991320】/新同文案)", code(r) == -1 and msg(r) == "【20991320】开始年月格式不正确，无法计算补缴信息", str(msg(r)))
    n21 = sql("SELECT COUNT(1) FROM tc9u WHERE aac001='20991231'")
    rec("市补缴错面 PG 回滚零残留(旧侧残插=单事务面, 台账)", n21 == "0", str(n21))

    # ---------- 已回盘门 ----------
    sql("INSERT INTO tc9w (atc9w0, baz001, baz002, atc9w1, atc9w8, aaa100, aaa030, aae002, atc900, aac001) VALUES (20999901, 20999901, 20999901, '4', '4', '22010299', 999063, 209901, 20991301, 20991211)")
    r = proc("PKG_保险人员增减.PRC_社保人员增减", {"aaa030": "999063", "aae002": M, "flag": "1", "aae011": USER, "aaa020": "22010299"})
    rec("社保已回盘门 -1", code(r) == -1 and msg(r) == "当月数据已经回盘，不能重新生成，请点击查询查看历史数据", str(msg(r)))

    print(f"\n== bc63 e2e: PASS={len(PASS)} FAIL={len(FAIL)} ==")
    if FAIL:
        for f in FAIL:
            print("  ❌", f)
        sys.exit(1)

    print("== 终态清场 ==")
    for q in TEARDOWN:
        sql(q)
    left = sql("SELECT COUNT(1) FROM tc9w WHERE aaa030=999063") + "/" + sql("SELECT COUNT(1) FROM tc90 WHERE atc900 BETWEEN 20991301 AND 20991320")
    rec("清场零残留", left == "0/0", left)


if __name__ == "__main__":
    main()
