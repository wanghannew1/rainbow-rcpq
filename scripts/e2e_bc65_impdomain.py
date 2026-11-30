#!/usr/bin/env python3
"""e2e_bc65_impdomain.py — 导入补全族 7件 新旧同判 (桥单 20261201-065 B6-5)。
对象: PKG_IMP CHECK_TC90_IMP/COMMIT_TC90_IMP/CHECK_TC9W_IMP/COM_TC9W_IMP/CHECK_AA97_IMP/
  COM_AA97_IMP + PKG_基本信息.PRC_COMM_AC01_IMP。
夹具: 与旧侧探针 scripts/db/SupImpDomainOld.java 逐字同源(ac01 20993901-907/tc90 20993701-708/
  tc9w 20993601-605/aa97 20993501-504/ab01+tb90+tb93/bp 行 20994xxx/aa10 'ZZ-x' 探针字典/aa12 ZZD)。
判据: work/bc65_old.txt 逐值同判; 豁免列=序列配号(tc90.atc900/tb91.atb910/aa97.aaa970/ac01.aac001
  新行走 seq)+时间列(aae036/aae136)+经办人(旧=yangww 新=yangww 同名免兑)+tb91.atb913 内嵌今日。
A档怪癖(台账=work/b65_notes.md): ①CHECK_TC90 非字典错(身份证/不存在基本信息/员工号)无行级捕获
  → 整体 -1 'User-Defined Exception'(SQLERRM 英文原样); AC01 多行→ORA-01422 -1 ②字典剥离
  INSTR 式: 无 '-' 的值 SUBSTR(v,1,-1)=NULL 字段吃掉 ③COMMIT AAA401:=REC.ATB90S 复制粘贴错/
  AAA201=ADD_MONTHS(ATC90B,1) ④CHECK_TC9W bz atc9w1 列宽 3 → 招录用时间 yyyyMM 面必败
  (生产即此态) ⑤CHECK_AA97 gjj/bp/check 的 PARSE 输出无检查: REC.AAC002 被 18 位产物覆写
  (非法→NULL→后续查无), P_APCODE 逐行覆写末行胜 ⑥bp_check 的 AAA973 NULL 门只置 msg 不 RAISE
  → 穿透通过 ace10a='3' ⑦TO_NUMBER 接 NO_DATA_FOUND=死处理器(转换错→整体 -1) ⑧COM_AA97
  AA98 门 PRM 4 位年拼接('2027'||'07'='202707'); 年度=TO_CHAR(SYSDATE) 非 PRM; sb DUP 支
  AAA973/974:=R_AA97.AAA973 恒 NULL; ⑨COM 不分派 aa97_bp_check(静默 1) ⑩跨批 DELETE
  (sb type='1'/bp type='2'/check type='3' 同年度异批次) ⑪COMM_AC01 身份证/员工号 DUP 门。
用法: python3 scripts/e2e_bc65_impdomain.py
"""
import datetime
import json
import subprocess
import sys
import urllib.request
from urllib.parse import quote

PG = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
BASE = "http://localhost:8080"
U = "yangww"
Z = "220183199901013019"   # 甲
ZB = "220183199901013027"  # 乙2
ZC = "220183199901013035"  # 丙
ZD = "220183199901013043"  # 丁
ZE = "220183199901013078"  # 戊
ZF = "220183199901013086"  # 己
Z9 = "220183199901013094"  # 乙9
ZG = "220183199901013115"  # 庚
ZX = "220183199901013115"  # 辛(与庚同号异名, AC01 双行)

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


def normd(row):
    def dec(v):
        if v is None or v == "":
            return ""
        try:
            from decimal import Decimal as D
            d = D(v).normalize()
            return str(d.quantize(1)) if d == d.to_integral_value() else str(d)
        except Exception:
            return v
    return '|'.join(dec(x) if x and x.replace('.', '').replace('-', '').replace('e', '').replace('E', '').isdigit() else (x or '') for x in row.split('|'))


def proc(name, body):
    req = urllib.request.Request(f"{BASE}/proc/{quote(name, safe='')}", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())


def face(tag, name, body, ecode, emsg):
    r = proc(name, body)
    ok = r.get("appCode") == ecode and r.get("errMsg") == emsg
    rec(tag, ok, "" if ok else f"code={r.get('appCode')} msg={r.get('errMsg')}")


def dump_cmp(tag, q, expected):
    got = sorted(normd(ln) for ln in rows(q))
    exp = sorted(normd(x) for x in expected)
    rec(tag, got == exp, "" if got == exp else f"got={got} exp={exp}")


UD = "批量导入合同信息校验出错，错误信息：User-Defined Exception，请将错误信息发给维护工程师"
TM = "ORA-01422: 实际返回的行数超出请求的行数"

TEARDOWN = [
    "DELETE FROM tc9w_bp WHERE ace100 BETWEEN 20993821 AND 20993823",
    "DELETE FROM tc90_bp WHERE ace100 BETWEEN 20993801 AND 20993812",
    "DELETE FROM aa97_bp WHERE ace100 BETWEEN 20993831 AND 20993839",
    "DELETE FROM ac01_bp WHERE ace100=20993841",
    "DELETE FROM aa97 WHERE aab001=20993001",
    "DELETE FROM aa10 WHERE aaa102='ZZ' AND aaa103='探针字典'",
    "DELETE FROM aa12 WHERE id='ZZD'",
    "DELETE FROM tc9w WHERE atc9w0 BETWEEN 20993601 AND 20993605",
    "DELETE FROM tb91 WHERE aae011='yangww' AND (atb913 LIKE '%导入庚%' OR atb91z IN (SELECT atc900 FROM tc90 WHERE aab001=20993001))",
    "DELETE FROM tc90 WHERE aab001=20993001",
    "DELETE FROM ac01 WHERE (aac001 BETWEEN 20993901 AND 20993910 OR aac002 IN ('22018319990101305','22018319990101306','22018319990101913'))",
    "DELETE FROM ab01 WHERE aab001=20993001",
    "DELETE FROM tb93 WHERE atb930=20993301",
    "DELETE FROM tb90 WHERE atb900=20993201",
]

FIX = [
    # 探针字典
    *[f"INSERT INTO aa10 (aaa100, aaa102, aaa101, aaa103) VALUES ('{k}', 'ZZ', '探针字典', '探针字典')"
      for k in ["ATC90T1","ATC90T2","ATC90T3","ATC90T4","ATC90T5","ATC90T6","ATC909","ATC90A",
                "ATC907","ATC90AA","ATC90AG","ATC90AH","ATC90AJ","ATC90AM","ATC90G","ATC90H",
                "AAA401","AAA402","AAA403","AAA404","AAA405","AAA406","AAA407","AAC004","AAC009","ATC9WC","ATC9WE"]],
    "INSERT INTO aa12 (id, label) VALUES ('ZZD', '探针属地')",
    # 人员
    "INSERT INTO ac01 (aac001, aac002, aac003, aac004, aac005, aac006, aae00b, aae006, aac007, aac011, aac017) VALUES (20993901, '%s', '导入甲', '1', '01', '1999-01-01', 'E001', '甲地址', '2018-07-01', 'ZZ', '1')" % Z,
    "INSERT INTO ac01 (aac001, aac002, aac003, aac004, aac005, aac006, aae00b, aae006, aac011, aac017) VALUES (20993904, '%s', '导入庚', '1', '01', '1999-03-03', 'EG1', '庚地址', 'ZZ', '1')" % ZG,
    "INSERT INTO ac01 (aac001, aac002, aac003, aac004, aae00b) VALUES (20993903, '%s', '导入丙', '1', 'E003')" % ZC,
    "INSERT INTO ac01 (aac001, aac002, aac003, aac004) VALUES (20993905, '%s', '导入辛', '1')" % ZX,
    "INSERT INTO ac01 (aac001, aac002, aac003, aac004) VALUES (20993906, '%s', '导入辛', '1')" % ZX,
    # 合同/名册
    "INSERT INTO tc90 (atc900, aac001, aac002, aac003, aae100, atb90r, aab001, atb930, atb900, atc90i) VALUES (20993701, 20993901, '%s', '导入甲', '1', '3', 20993001, 20993301, 20993201, '2099-12-31')" % Z,
    "INSERT INTO tc90 (atc900, aac001, aac002, aac003, aae100, atb90r, aab001, atb930, atb900) VALUES (20993702, 20993901, '%s', '导入甲', '1', '2', 20993001, 20993301, 20993201)" % Z,
    "INSERT INTO tc90 (atc900, aac001, aac002, aac003, aae100, atb90r, aab001, atb930, atb900, aae00b) VALUES (20993703, 20993999, '22018319990101999', '导入重', '1', '3', 20993001, 20993301, 20993201, 'EDUP')",
    "INSERT INTO tc90 (atc900, aac001, aac002, aac003, aae100, atb90r, aab001, atb930, atb900, atc90i, aaa301, aaa303) VALUES (20993704, 20993991, '%s', '导入乙2', '1', '3', 20993001, 20993301, 20993201, '2099-12-31', 5000, 9999)" % ZB,
    "INSERT INTO tc90 (atc900, aac001, aac002, aac003, aae100, atb90r, aab001, atb930, atb900, atc90i) VALUES (20993705, 20993992, '%s', '导入乙2', '1', '3', 20993001, 20993301, 20993201, '2099-12-31')" % ZB,
    "INSERT INTO tc90 (atc900, aac001, aac002, aac003, aae100, atb90r, aab001, atb930, atb900, atc90i) VALUES (20993706, 20993993, '%s', '导入丁', '1', '3', 20993001, 20993301, 20993201, '2099-12-31')" % ZD,
    "INSERT INTO tc90 (atc900, aac001, aac002, aac003, aae100, atb90r, aab001, atb930, atb900, atc90i, aaa303) VALUES (20993707, 20993994, '%s', '导入戊', '1', '3', 20993001, 20993301, 20993201, '2099-12-31', 9999)" % ZE,
    "INSERT INTO tc90 (atc900, aac001, aac002, aac003, aae100, atb90r, aab001, atb930, atb900, atc90i) VALUES (20993708, 20993995, '%s', '导入己', '1', '3', 20993001, 20993301, 20993201, '2099-12-31')" % ZF,
    "INSERT INTO ab01 (aab001, aaa030, aaa031, aab004) VALUES (20993001, 999064, '导入探针户头', '导入探针单位')",
    "INSERT INTO tb90 (atb900, aab001, atb903, atb904, aae100, atb90r) VALUES (20993201, 20993001, '1', '1', '1', '3')",
    "INSERT INTO tb93 (atb930, atb900, atb931, aab001, bbb002, atb90ab, atb90ad, atb90y) VALUES (20993301, 20993201, '导入探针结算单元', 20993001, 'ZZ', '1', '1', '1')",
    # tc9w
    "INSERT INTO tc9w (atc9w0, atc900, atc9w9, atc9w8, aac002, aac003, aae002) VALUES (20993601, 20993701, '1', '1', '%s', '导入甲', 209901)" % Z,
    "INSERT INTO tc9w (atc9w0, atc900, atc9w9, atc9w8, aac002, aac003, aae002) VALUES (20993602, 20993701, '0', '1', '%s', '导入甲', 209902)" % Z,
    "INSERT INTO tc9w (atc9w0, atc900, atc9w9, atc9w8, aac002, aac003, aae002) VALUES (20993604, 20993701, '1', '1', '%s', '导入乙9', 209903)" % Z9,
    "INSERT INTO tc9w (atc9w0, atc900, atc9w9, atc9w8, aac002, aac003, aae002) VALUES (20993605, 20993701, '1', '1', '%s', '导入乙9', 209904)" % Z9,
    # aa97
    "INSERT INTO aa97 (aaa970, aaa971, aac001, aac002, aac003, aaa973, aaa301, aaa303_1, atb900, atb930, aab001, atc900, aae001) VALUES (20993501, '209901', 20993903, '%s', '导入丙', 2500, 2400, 8000, 20993201, 20993301, 20993001, 20993701, 9001)" % ZC,
    "INSERT INTO aa97 (aaa970, aaa971, aac001, aac002, aac003, aaa973, atb900, atb930, aab001, atc900, aae001) VALUES (20993502, '209901', 20993901, '%s', '导入甲', 2500, 20993201, 20993301, 20993001, 20993701, 9002)" % Z,
    "INSERT INTO aa97 (aaa970, aaa971, aac001, aac002, aac003, aaa301, aaa303_1, aaa973, aaa974, atb900, atb930, atb931, atc900, aab001, aab004) VALUES (20993503, '2026', 20993993, '%s', '导入丁', 1111, 100, 1111, 1111, 20993201, 20993301, '导入探针结算单元', 20993706, 20993001, '导入探针单位')" % ZD,
    "INSERT INTO aa97 (aaa970, aaa971, aac001, aac002, aac003, aaa301, aaa303_1, aaa973, aaa974, atb900, atb930, atb931, atc900, aab001, aab004) VALUES (20993504, '2026', 20993995, '%s', '导入己', 1111, 100, 1111, 1111, 20993201, 20993301, '导入探针结算单元', 20993708, 20993001, '导入探针单位')" % ZF,
    # tc90_bp 批
    "INSERT INTO tc90_bp (id, ace100, aac002, aac003, aae00b, aac001, atc907, atc908, atc909, atc90aa, atc90ah, aaa406, bbb001) VALUES (20994101, 20993801, '%s', '导入甲', 'E101', 20993901, 'ZZ-x', '岗位A', 'ZZ-x', 'ZZ-x', 'ZZ-x', 'ZZ-x', '62220001')" % Z,
    "INSERT INTO tc90_bp (id, ace100, aac002, aac003, aae00b, aac001, atc907, atc908, atc909, atc90aa, atc90ah, aaa406, bbb001) VALUES (20994102, 20993801, '%s', '导入甲', 'E102', 20993901, 'ZZ-x', '岗位A', 'QQ-x', 'ZZ-x', 'ZZ-x', 'ZZ-x', '62220001')" % Z,
    "INSERT INTO tc90_bp (id, ace100, aac002, aac003, aae00b, aac001, atc907, atc908, atc909, atc90aa, atc90ah, aaa406, bbb001) VALUES (20994103, 20993801, '%s', '导入甲', 'E103', 20993901, 'ZZ-x', '岗位A', NULL, 'ZZ-x', 'ZZ-x', 'ZZ-x', '62220001')" % Z,
    "INSERT INTO tc90_bp (id, ace100, aac002, aac003, aae00b, aac001, atc907, atc908, atc909, atc90aa, atc90ah, aaa406, bbb001) VALUES (20994104, 20993801, '%s', '导入甲', 'E104', 20993901, 'ZZ-x', '岗位A', 'ZZ-x', 'ZZ-x', 'ZZ-x', 'ZZ-x', '62220001')" % Z,
    "INSERT INTO tc90_bp (id, ace100, aac002, aac003, aae00b, aac001, atc907, atc908, atc909, atc90aa, atc90ah, aaa406, bbb001) VALUES (20994105, 20993801, '%s', '导入甲', 'E105', 20993901, 'ZZ-x', '岗位A', 'ZZ-x', 'ZZ-x', 'ZZ-x', 'ZZ-x', '62220001')" % Z,
    "INSERT INTO tc90_bp (id, ace100, aac002, aac003, aae00b, aac001, atc907, atc908, atc909, atc90aa, atc90ah, aaa406, bbb001) VALUES (20994118, 20993801, '%s', '导入庚', 'E118', 20993904, 'ZZ-x', '岗位A', 'ZZ-x', 'ZZ-x', 'ZZ-x', 'ZZ-x', '62220001')" % ZG,
    "INSERT INTO tc90_bp (id, ace100, aac002, aac003, aae00b, aac001, atc907, atc908, atc909, atc90aa, atc90ah, aaa406, bbb001) VALUES (20994106, 20993802, '22018319990101399', '导入乙99', 'E106', NULL, 'ZZ-x', '岗位A', 'ZZ-x', 'ZZ-x', 'ZZ-x', 'ZZ-x', '62220001')",
    "INSERT INTO tc90_bp (id, ace100, aac002, aac003, aae00b, aac001, atc907, atc908, atc909, atc90aa, atc90ah, aaa406, bbb001) VALUES (20994108, 20993803, '%s', '导入辛', 'E108', NULL, 'ZZ-x', '岗位A', 'ZZ-x', 'ZZ-x', 'ZZ-x', 'ZZ-x', '62220001')" % ZX,
    "INSERT INTO tc90_bp (id, ace100, aac002, aac003, aae00b, aac001, atc907, atc908, atc909, atc90aa, atc90ah, aaa406, bbb001) VALUES (20994109, 20993804, '%s', '导入甲', 'EDUP', 20993901, 'ZZ-x', '岗位A', 'ZZ-x', 'ZZ-x', 'ZZ-x', 'ZZ-x', '62220001')" % Z,
    "INSERT INTO tc90_bp (id, ace100, aac002, aac003, aae00b, aac001, atc907, atc908, atc909, atc90aa, atc90ah, aaa406, bbb001) VALUES (20994110, 20993805, '22018319990101913', '导入乙13', NULL, NULL, 'ZZ-x', '岗位A', 'ZZ-x', 'ZZ-x', 'ZZ-x', 'ZZ-x', '62220001')",
    # commit 批 (preset '3', 已剥码裸值)
    "INSERT INTO tc90_bp (id, ace100, ace10a, aac001, aac002, aac003, aae00b, atc909, atc90a, atc90b, atc90c, atc90d, atc904, atc907, atc908, atc905, atc90q, atc90aa, atc90ah, atc90g, atc90h, aaa100, aaa101, aaa301, aaa302, aaa303, aaa304, aaa305, aaa306, aaa401, aaa402, aaa403, aaa404, aaa405, aaa406, aaa407, atb90s, bbb001, atc90aq, atc90ar) VALUES (20994111, 20993810, '3', 20993904, '%s', '导入庚', 'EG1', '01', 'ZZ', '2099-01-05', '2099-01-05', '2099-12-31', '2099-02-01', 'ZZ', '岗位A', '3500', '2099-03-01', '2', '2', '1', 'ZZ', 'ZZD', '探针属地', '3000', '2000', '800', '500', '100', '99', 'ZZ', 'ZZ', 'ZZ', 'ZZ', 'ZZ', 'ZZ', 'ZZ', '10', '62220001', '5000', '209906')" % ZG,
    "INSERT INTO tc90_bp (id, ace100, ace10a, aac001, aac002, aac003, aae00b, atc909, atc907, atc908, atc90aa, atc90ah, aaa406, bbb001) VALUES (20994112, 20993812, '3', 20993901, '%s', '导入甲', 'E001', 'ZZ', 'ZZ', '岗位A', '2', '2', 'ZZ', '62220001')" % Z,
    # tc9w_bp 批
    "INSERT INTO tc9w_bp (id, ace100, aae002, aac002, aac003, aac004, atc9w1, atc9w2, atc9wc, atc909, aac009, atc902, aae007, aae005) VALUES (20994201, 20993821, 209901, '%s', '导入甲', '1', '990', '3500', 'ZZ', 'ZZ', 'ZZ', '幸福路1号', '123456', '0431-123')" % Z,
    "INSERT INTO tc9w_bp (id, ace100, aae002, aac002, aac003, aac004, atc9w1, atc9w2, atc9wc, atc909, aac009, aae007) VALUES (20994202, 20993821, 209902, '%s', '无此人', '1', '990', '3500', 'ZZ', 'ZZ', 'ZZ', '123456')" % Z,
    "INSERT INTO tc9w_bp (id, ace100, aae002, aac002, aac003, aac004, atc9w1, atc9w2, atc9wc, atc909, aac009, aae007) VALUES (20994203, 20993821, 209903, '%s', '导入甲', '1', '990', 'abc', 'ZZ', 'ZZ', 'ZZ', '123456')" % Z,
    "INSERT INTO tc9w_bp (id, ace100, aae002, aac002, aac003, atc9w2, bp1, atc9we) VALUES (20994204, 20993822, 209904, '%s', '导入甲', '100', '209906', 'ZZ')" % Z,
    "INSERT INTO tc9w_bp (id, ace100, aae002, aac002, aac003, atc9w2, atc9we) VALUES (20994205, 20993822, 209905, '%s', '导入甲', '100', 'ZZ')" % Z,
    "INSERT INTO tc9w_bp (id, ace100, aae002, aac002, aac003, aac004, atc9w1, atc9w2, atc9wc, atc909, aac009, aae007) VALUES (20994206, 20993823, 209906, '%s', '导入乙9', '1', '990', '3500', 'ZZ', 'ZZ', 'ZZ', '123456')" % Z9,
    # aa97_bp 批
    "INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003, aaa301, aaa973, aae013) VALUES (20994301, 20993831, '1', '209906', '%s', '导入甲', '3000', '2800', '5.5条')" % Z,
    "INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003, aaa301, aaa973) VALUES (20994302, 20993831, '1', '209906', '22018319990101399', '导入乙99', '3000', '2800')",
    "INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003, aaa301, aaa973) VALUES (20994303, 20993831, '1', '209906', '%s', '无合同', '3000', '2800')" % Z,
    "INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003, aaa301, aaa973) VALUES (20994304, 20993831, '1', '209906', '%s', '导入乙2', '3000', '2800')" % ZB,
    "INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003) VALUES (20994305, 20993839, '1', '209906', '%s', '导入甲')" % Z,
    "INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003, aaa973) VALUES (20994306, 20993832, '9', '209906', '%s', '导入甲', '2600')" % Z,
    "INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003, aaa973) VALUES (20994307, 20993832, '9', '209906', '22018319990101399', '导入乙99', '2600')",
    "INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003, aaa973) VALUES (20994308, 20993832, '9', '209906', '%s', '无合同', '2600')" % Z,
    "INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003, aaa973) VALUES (20994309, 20993833, '2', '209901', '%s', '导入丙', '2500')" % ZC,
    "INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003, aaa973) VALUES (20994310, 20993833, '2', '209901', '%s', '无此人', '2500')" % ZC,
    "INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003) VALUES (20994311, 20993833, '2', '209901', '%s', '导入丙')" % ZC,
    "INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003) VALUES (20994312, 20993839, '2', '209901', '%s', '导入甲')" % Z,
    "INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003, aaa973) VALUES (20994313, 20993834, '3', '209901', '%s', '导入甲', '2500')" % Z,
    "INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003, aaa973) VALUES (20994314, 20993834, '3', '209901', '%s', '导入甲', '2600')" % Z,
    "INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003) VALUES (20994315, 20993834, '3', '209901', '%s', '导入甲')" % Z,
    "INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003) VALUES (20994316, 20993839, '3', '209901', '%s', '导入甲')" % Z,
    # com 批 (preset '3')
    "INSERT INTO aa97_bp (id, ace100, ace10a, type, aaa971, aac002, aac003, aaa301, aae013, atc900, atb930, atb900, aab001, aac001, aaa979, aaa97a) VALUES (20994317, 20993835, '3', '1', '2026', '%s', '导入甲', '3000', 'sb备注', 20993701, 20993301, 20993201, 20993001, 20993901, '777', '888')" % Z,
    "INSERT INTO aa97_bp (id, ace100, ace10a, type, aaa971, aac002, aac003, aaa301, aae013, atc900, atb930, atb900, aab001, aac001) VALUES (20994318, 20993835, '3', '1', '2026', '%s', '导入丁', '3100', 'dup备注', 20993706, 20993301, 20993201, 20993001, 20993993)" % ZD,
    "INSERT INTO aa97_bp (id, ace100, ace10a, type, aaa971, aac002, aac003, aaa973, aae013, atc900, atb930, atb900, aab001, aac001) VALUES (20994319, 20993836, '3', '1', '2026', '%s', '导入戊', '2600', NULL, 20993707, 20993301, 20993201, 20993001, 20993994)" % ZE,
    "INSERT INTO aa97_bp (id, ace100, ace10a, type, aaa971, aac002, aac003, aaa973, aae013, atc900, atb930, atb900, aab001, aac001) VALUES (20994320, 20993836, '3', '1', '2026', '%s', '导入己', '2700', 'gjj备注', 20993708, 20993301, 20993201, 20993001, 20993995)" % ZF,
    "INSERT INTO aa97_bp (id, ace100, ace10a, type, aaa971, aac002, aac003, aaa973, aae013) VALUES (20994321, 20993837, '3', '7', '209901', '%s', '导入丙', '2500', 'bp备注')" % ZC,
    # ac01_bp 批
    "INSERT INTO ac01_bp (id, ace100, ace10a, aac002, aac003, aac004, aac005, aac006, aae00b, aae005, aac180, aac007) VALUES (20994401, 20993841, '3', '22018319990101305', '导入新', '2', '01', '1999-02-02', 'EN1', '0431-87654321', '导入探针学校', '2018-07-01')",
    "INSERT INTO ac01_bp (id, ace100, ace10a, aac002, aac003, aae00b) VALUES (20994402, 20993841, '3', '%s', '导入新2', 'EN2')" % Z,
    "INSERT INTO ac01_bp (id, ace100, ace10a, aac002, aac003, aae00b) VALUES (20994403, 20993841, '3', '22018319990101306', '导入新3', 'E001')",
]


def main():
    print("=== bc65 导入补全族 e2e (桥单 20261201-065) ===")
    for t in TEARDOWN:
        sql(t)
    for f in FIX:
        sql(f)

    # ---------- CHECK_TC90 ----------
    face("chk90.clean批", "PKG_IMP.PRC_CHECK_TC90_IMP", {"ace100": "20993801"}, 1, None)
    m_common = "该人员已经存在有效的派遣合同|该人员存在审核流程中的派遣合同|"
    dump_cmp("chk90.bp90a", "SELECT id, ace10a, ace10b, aac001, aac002, aac003, atc909, aae00b FROM tc90_bp WHERE ace100=20993801 ORDER BY id", [
        f"20994101|2|{m_common}|20993901|{Z}|导入甲|ZZ-x|E101",
        f"20994102|2|{m_common}【用工方式】不正确||20993901|{Z}|导入甲|QQ-x|E102",
        f"20994103|2|{m_common}【用工方式】不能为空||20993901|{Z}|导入甲||E103",
        f"20994104|2|{m_common}|20993901|{Z}|导入甲|ZZ-x|E104",
        f"20994105|2|{m_common}|20993901|{Z}|导入甲|ZZ-x|E105",
        f"20994118|3||20993904|{ZG}|导入庚|ZZ|E118",
    ])
    face("chk90.身份证非法-1", "PKG_IMP.PRC_CHECK_TC90_IMP", {"ace100": "20993802"}, -1, UD)
    face("chk90.AC01多行-1", "PKG_IMP.PRC_CHECK_TC90_IMP", {"ace100": "20993803"}, -1,
         f"批量导入合同信息校验出错，错误信息：{TM}，请将错误信息发给维护工程师")
    face("chk90.员工号重复-1", "PKG_IMP.PRC_CHECK_TC90_IMP", {"ace100": "20993804"}, -1, UD)
    face("chk90.员工号空-1", "PKG_IMP.PRC_CHECK_TC90_IMP", {"ace100": "20993805"}, -1, UD)

    # ---------- COMMIT_TC90 ----------
    face("cmt90.v视图查无-1", "PKG_IMP.PRC_COMMIT_TC90_IMP",
         {"ace100": "20993810", "aab001": "20993001", "atb930": "20999999", "aae011": U, "aae017": "100",
          "aae019": U, "aae020": "长春", "aae022": "220102"},
         -1, "批量导入合同信息提交出错，错误信息：ORA-01403: 未找到任何数据，请将错误信息发给维护工程师")
    face("cmt90.happy庚", "PKG_IMP.PRC_COMMIT_TC90_IMP",
         {"ace100": "20993810", "aab001": "20993001", "atb930": "20993301", "aae011": U, "aae017": "100",
          "aae019": U, "aae020": "长春", "aae022": "220102"}, 1, None)
    today = datetime.date.today().isoformat()
    born = "1999-03-03"
    dump_cmp("cmt90.tc90c", """SELECT aac001, aac002, aac003, aac004, aac005, aac006, aac011, atc901, atc902, atc904, atc905,
        atc907, atc908, atc909, atc90a, to_char(atc90b,'yyyy-mm-dd hh24:mi:ss'), to_char(atc90c,'yyyy-mm-dd hh24:mi:ss'),
        to_char(atc90d,'yyyy-mm-dd hh24:mi:ss'), atc90g, atc90h, aaa100, aaa101, aaa301, aaa302, aaa303, aaa401, aaa402,
        atb90s, aaa201, aaa501, atc90aa, atc90ah, atb90r, atc90af, atc90ai, atc90at, atc90f, aab001_1, aab004_1, id_1,
        bbb002, aae00b, atb903, atb904, bbb001 FROM tc90 WHERE aab001=20993001 AND atb90r='2' AND aae00b='EG1'""", [
        f"20993904|{ZG}|导入庚|1|01|{born}|ZZ|27|庚地址|209902|3500|ZZ|岗位A|01|ZZ|2099-01-05 00:00:00|2099-01-05 00:00:00|2099-12-31 00:00:00|1|ZZ|ZZD|探针属地|3000|2000|800|10|ZZ|10|209902|209902|2|2|2|0|0|0|1|20993001|导入探针单位||ZZ|EG1|1|1|62220001"])
    dump_cmp("cmt90.tb91c", "SELECT atb911, atb912, atb913 FROM tb91 WHERE aae011='yangww' AND atb911='20' AND atb913 LIKE '%导入庚%'",
             [f"20|2|导入庚于{today}新增员工信息，请审核"])
    dump_cmp("cmt90.bp90b", "SELECT id, ace10a, ace10b FROM tc90_bp WHERE ace100 IN (20993810,20993812) ORDER BY id",
             ["20994111|1|", "20994112|3|"])
    face("cmt90.行级门", "PKG_IMP.PRC_COMMIT_TC90_IMP",
         {"ace100": "20993812", "aab001": "20993001", "atb930": "20993301", "aae011": U, "aae017": "100",
          "aae019": U, "aae020": "长春", "aae022": "220102"}, 1, None)
    dump_cmp("cmt90.bp90c", "SELECT id, ace10a, ace10b FROM tc90_bp WHERE ace100=20993812 ORDER BY id",
             ["20994112|0|该人员已经存在有效的派遣合同|"])

    # ---------- CHECK_TC9W ----------
    face("chk9w.bz", "PKG_IMP.PRC_CHECK_TC9W_IMP", {"ace100": "20993821", "flag": "bz"}, 1, None)
    dump_cmp("chk9w.bp9wa", "SELECT id, ace10a, ace10b, atc9w1, aae007, aae005 FROM tc9w_bp WHERE ace100=20993821 ORDER BY id", [
        "20994201|2|招录用时间(yyyyMM)格式不正确||990|123456|0431-123",
        "20994202|2|不存在社保报增信息|招录用时间(yyyyMM)格式不正确||990|123456|",
        "20994203|2|招录用时间(yyyyMM)格式不正确|月收入格式不正确||990|123456|",
    ])
    face("chk9w.bj", "PKG_IMP.PRC_CHECK_TC9W_IMP", {"ace100": "20993822", "flag": "bj"}, 1, None)
    dump_cmp("chk9w.bp9wb", "SELECT id, ace10a, ace10b, bp1, atc9w0 FROM tc9w_bp WHERE ace100=20993822 ORDER BY id",
             ["20994204|3||209906|20993602", "20994205|2|缴费截止年月不能为空|||"])
    face("chk9w.TOO_MANY-1", "PKG_IMP.PRC_CHECK_TC9W_IMP", {"ace100": "20993823", "flag": "bz"}, -1,
         f"社保报增导入校验失败，错误信息：{TM}，请将错误信息发给维护工程师")

    # ---------- COM_TC9W ----------
    face("com9w.bz空批", "PKG_IMP.PRC_COM_TC9W_IMP", {"ace100": "20993821", "flag": "bz"}, 1, None)
    dump_cmp("com9w.tc9wa", "SELECT atc9w1, atc909, atc9w2, aae007, aae005, aac004, atc9wc, aac009, atc902 FROM tc9w WHERE atc9w0=20993601",
             ["||||||||"])
    dump_cmp("com9w.tc90t", "SELECT aac009, aae005, aae008, atc9wc FROM tc90 WHERE atc900=20993701", ["|||"])
    face("com9w.bj", "PKG_IMP.PRC_COM_TC9W_IMP", {"ace100": "20993822", "flag": "bj"}, 1, None)
    dump_cmp("com9w.tc9wb", "SELECT aaa202, atc9w2, atc9we FROM tc9w WHERE atc9w0=20993602",
             ["209906|100|ZZ"])

    # ---------- CHECK_AA97 ----------
    face("chk97.sb", "PKG_IMP.PRC_CHECK_AA97_IMP", {"ace100": "20993831", "flag": "aa97_bp_sb", "aaa971": "209906"}, 1, None)
    dump_cmp("chk97.bp97a", "SELECT id, ace10a, ace10b, atc900, atb930, atb900, aab001, aac001, aae013 FROM aa97_bp WHERE ace100=20993831 ORDER BY id", [
        "20994301|3||20993701|20993301|20993201|20993001|20993901|5",
        "20994302|2|公民身份证号码不合法|||||||",
        "20994303|2|未查询到劳动合同||||||",
        "20994304|2|查询到多条有效劳动合同||||||",
    ])
    dump_cmp("chk97.xdel1", "SELECT COUNT(1) FROM aa97_bp WHERE type='1' AND aaa971='209906' AND ace100=20993839", ["0"])
    face("chk97.gjj", "PKG_IMP.PRC_CHECK_AA97_IMP", {"ace100": "20993832", "flag": "aa97_bp_gjj", "aaa971": "209906"}, 1, None)
    dump_cmp("chk97.bp97b", "SELECT id, ace10a, ace10b FROM aa97_bp WHERE ace100=20993832 ORDER BY id", [
        "20994306|3|", "20994307|2|未查询到劳动合同", "20994308|2|未查询到劳动合同",
    ])
    face("chk97.bp", "PKG_IMP.PRC_CHECK_AA97_IMP", {"ace100": "20993833", "flag": "aa97_bp", "aaa971": "209901"}, 1, None)
    dump_cmp("chk97.bp97c", "SELECT id, ace10a, ace10b FROM aa97_bp WHERE ace100=20993833 ORDER BY id", [
        "20994309|3|", "20994310|2|未查询到此人调整基数的信息。", "20994311|2|上年度平均月工资不能为空。",
    ])
    dump_cmp("chk97.xdel2", "SELECT COUNT(1) FROM aa97_bp WHERE type='2' AND aaa971='209901' AND ace100=20993839", ["0"])
    face("chk97.check旗", "PKG_IMP.PRC_CHECK_AA97_IMP", {"ace100": "20993834", "flag": "aa97_bp_check", "aaa971": "209901"}, 1, None)
    dump_cmp("chk97.bp97d", "SELECT id, ace10a, ace10b FROM aa97_bp WHERE ace100=20993834 ORDER BY id", [
        "20994313|3|", "20994314|2|该员工2次本年度数据不一致,请重新核对", "20994315|2|上年度平均月工资不能为空。",
    ])
    dump_cmp("chk97.xdel3", "SELECT COUNT(1) FROM aa97_bp WHERE type='3' AND aaa971='209901' AND ace100=20993839", ["0"])

    # ---------- COM_AA97 (PRM=4位年, AA98 门=PRM||'07'/'06' 拼接数字比较) ----------
    face("com97.sb", "PKG_IMP.PRC_COM_AA97_IMP",
         {"ace100": "20993835", "flag": "aa97_bp_sb", "aaa971": "2027", "aae011": U, "aae017": "100",
          "aae019": U, "aae020": "长春", "aae022": "220102"}, 1, None)
    dump_cmp("com97.bp97e", "SELECT id, ace10a, ace10b FROM aa97_bp WHERE ace100 IN (20993835,20993836,20993837) ORDER BY id",
             ["20994317|1|", "20994318|1|", "20994319|3|", "20994320|3|", "20994321|3|"])
    dump_cmp("com97.aa97c", "SELECT atc900, atb930, atb931, aab001, aac001, aaa301, aaa971, aaa97a, aaa001, aaa97d, aaa972, aaa97c, aae013 FROM aa97 WHERE atc900=20993701 AND aaa971='2026'",
             ["20993701|20993301|导入探针结算单元|20993001|20993901|3000|2026|777|888|202601|202606|1|sb备注"])
    dump_cmp("com97.aa97d", "SELECT aaa970, aaa301, aaa973, aaa974, aae013 FROM aa97 WHERE aaa970=20993503",
             ["20993503|3100|||dup备注"])  # DUP 支 AAA973/974:=NULL 怪癖
    face("com97.gjj", "PKG_IMP.PRC_COM_AA97_IMP",
         {"ace100": "20993836", "flag": "aa97_bp_gjj", "aaa971": "2027", "aae011": U, "aae017": "100",
          "aae019": U, "aae020": "长春", "aae022": "220102"}, 1, None)
    dump_cmp("com97.aa97e", "SELECT atc900, aaa971, aaa97b, aaa97c, aae100, aaa974, aaa97g, aaa303_1 FROM aa97 WHERE atc900=20993707 AND aaa971='2026'",
             ["20993707|2026|0|1|0|2600|1|9999"])
    dump_cmp("com97.aa97f", "SELECT aaa970, aaa974, aaa97g FROM aa97 WHERE aaa970=20993504",
             ["20993504|2700|1"])
    face("com97.bp", "PKG_IMP.PRC_COM_AA97_IMP",
         {"ace100": "20993837", "flag": "aa97_bp", "aaa971": "2027", "aae011": U, "aae017": "100",
          "aae019": U, "aae020": "长春", "aae022": "220102"}, 1, None)
    dump_cmp("com97.aa97g", "SELECT aaa970, aaa973, aaa97f, aae013 FROM aa97 WHERE aaa970=20993501",
             ["20993501|2500|1|bp备注"])
    face("com97.批空门过", "PKG_IMP.PRC_COM_AA97_IMP",
         {"ace100": "20999999", "flag": "aa97_bp_sb", "aaa971": "2027", "aae011": U, "aae017": "100",
          "aae019": U, "aae020": "长春", "aae022": "220102"}, 1, None)
    face("com97.门败-1", "PKG_IMP.PRC_COM_AA97_IMP",
         {"ace100": "20993835", "flag": "aa97_bp_sb", "aaa971": "199801", "aae011": U, "aae017": "100",
          "aae019": U, "aae020": "长春", "aae022": "220102"}, -1, "查询社保缴费范围出错。")
    face("com97.check旗静默", "PKG_IMP.PRC_COM_AA97_IMP",
         {"ace100": "20993835", "flag": "aa97_bp_check", "aaa971": "2027", "aae011": U, "aae017": "100",
          "aae019": U, "aae020": "长春", "aae022": "220102"}, 1, None)

    # ---------- COMM_AC01 ----------
    face("ac01.comm", "PKG_基本信息.PRC_COMM_AC01_IMP",
         {"ace100": "20993841", "aae011": U, "aae017": "100", "aae019": U, "aae020": "长春", "aae022": "220102"}, 1, None)
    dump_cmp("ac01.ac01c", """SELECT aac002, aac003, aac004, aac005, to_char(aac006,'yyyy-mm-dd hh24:mi:ss'),
        aae00b, aae005, aac180, to_char(aac007,'yyyy-mm-dd hh24:mi:ss') FROM ac01 WHERE aac002='22018319990101305'""",
             ["22018319990101305|导入新|2|01|1999-02-02 00:00:00|EN1|0431-87654321|导入探针学校|2018-07-01 00:00:00"])
    dump_cmp("ac01.bp01a", "SELECT id, ace10a, ace10b FROM ac01_bp WHERE ace100=20993841 ORDER BY id", [
        "20994401|1|",
        "20994402|0|该身份证号码已经存在，不能进行新增操作|",
        "20994403|0|员工号已经存在|",
    ])

    # ---------- 清场 + 零残留 ----------
    for t in TEARDOWN:
        sql(t)
    resid = [
        ("tc90_bp", "SELECT COUNT(1) FROM tc90_bp WHERE ace100 BETWEEN 20993801 AND 20993812"),
        ("tc9w_bp", "SELECT COUNT(1) FROM tc9w_bp WHERE ace100 BETWEEN 20993821 AND 20993823"),
        ("aa97_bp", "SELECT COUNT(1) FROM aa97_bp WHERE ace100 BETWEEN 20993831 AND 20993839"),
        ("ac01_bp", "SELECT COUNT(1) FROM ac01_bp WHERE ace100=20993841"),
        ("aa97", "SELECT COUNT(1) FROM aa97 WHERE aab001=20993001"),
        ("tc9w", "SELECT COUNT(1) FROM tc9w WHERE atc9w0 BETWEEN 20993601 AND 20993605"),
        ("tc90", "SELECT COUNT(1) FROM tc90 WHERE aab001=20993001"),
        ("ac01", "SELECT COUNT(1) FROM ac01 WHERE aac001 BETWEEN 20993901 AND 20993910 OR aac002 IN ('22018319990101305','22018319990101306','22018319990101913')"),
        ("tb91", "SELECT COUNT(1) FROM tb91 WHERE aae011='yangww' AND atb913 LIKE '%导入庚%'"),
        ("ab01", "SELECT COUNT(1) FROM ab01 WHERE aab001=20993001"),
        ("aa10", "SELECT COUNT(1) FROM aa10 WHERE aaa102='ZZ' AND aaa103='探针字典'"),
    ]
    for tag, q in resid:
        v = sql(q)
        rec(f"清场.{tag}", v == "0", f"residue={v}")

    print(f"\n=== PASS={len(PASS)} FAIL={len(FAIL)} ===")
    if FAIL:
        print("FAILED:", *FAIL, sep="\n  ")
        sys.exit(1)


if __name__ == "__main__":
    main()
