#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""w4_audit_fixtures.py — W4 audit 域 11 键对拍·夹具定义模块(两侧同键同值·9e7 夹具域)
259 §一: 键册=docs/ui-parity/05-writekey-census.md:39-50·门1 闭包=work/ddcp257/w4_gate1_closure.md。
夹具键域 9001xxxx(避开 257 夹具 90000010-71·避开生产 1e7 发号段)。
五过程闭包(包体实文行号):
  P1 COMFIRM_SH(PKG_RCPQ body:4851-5443·'24' 支 5240-5248/'25' 支 5249-5294/'13' 支 4949-4975
    尾链盖章 5427-5436)·P2 批量不通过(PKG_人才派遣 body:2-59)·P3 终止审核_批量(body:60-169
    17 列回填 126-148)·P4 删除员工(body:1797-1881 六表 DELETE 1875-1880)·
    P5 PASS_JS(PKG_RCPQ_FZ body:1876-1894)。
视图 V_TC90_TB91 三层 UNION(实锚 PG pg_get_viewdef): '20'/'23'/'27' tb91z=tc900 直联;
  '21'/'25' tc92.atc920=tb91z AND tc92.atc900=tc900 中转;'26' NULL 面。
恒行: 键域谓词有界·两侧零字面量凭据·夹具值两侧逐字节一致。"""

KEYLO, KEYHI = 90010000, 90019999  # W4 夹具全域(有界谓词用)

# ── 键位册 ──
TB91 = dict(w4a=90013001, w4b=90013002, w4c=90013003, w4d=90013004, w4e1=90013005,
            w4e2=90013006, w4f=90013007, w4g2=90013008, w4a1=90013009, w4b2=90013010)
TB90 = dict(w4g2=90010001, w4f=90010002, w4g2b=90010003)
TC90 = dict(w4c=90014001, w4d=90014002, w4e1=90014003, w4e2=90014004,
            w4a=90014008, w4b=90014009, w4a1=90014010)
LIST = dict(w4c=90015001, w4d=90015002, w4a=90015003)
TC92 = dict(w4a=90016001, w4b=90016002)
TB92 = dict(w4f=90012001)
AC01 = dict(w4a=90017001, w4b=90017002)
TC93 = dict(w4d=90018001, w4a=90018002)
TC08 = dict(w4d=90019001)
AA97 = dict(w4d=90019002)
YY = dict(w4d=90019003)
AC10 = dict(g31=90010011, g32=90010012, g41=90010013, g42=90010014)
# AC10 aac001 夹具(UK_AC10=(atc932,aac101,aac001)·ORA 实锚·NULL 组撞存量故显式给)
AC10A = dict(g31=90017008, g32=90017009, g41=90017010, g42=90017011)
AB01 = dict(zhuan=90011001, w4ab=90011002, cd=90011003, hu1=90011004, hu2=90011005)
# 夹具单位/户头(aaa030='1'/'2' 走 AB01 join——视图 aaa030 投影=j_aaa030.aaa030)

AAC002 = dict(w4a="229900196001010011", w4b="229900196001010012", w4c="229900196001010013",
              w4d="229900196001010014", w4e1="229900196001010015", w4e2="229900196001010016",
              w4a1="229900196001010017")
# 姓名: 甲(W4A·改后 甲改)/乙(W4B)/丙(W4C)/丁(W4D)/戊1(W4E1)/戊2(W4E2)/辛(W4A1)
NM = dict(a="对拍W4甲", a2="对拍W4甲改", b="对拍W4乙", c="对拍W4丙", d="对拍W4丁",
          e1="对拍W4戊1", e2="对拍W4戊2", x="对拍W4辛")
UNIT = "对拍W4单位"
NPMSG = "对拍不通过W4"
AAC002_NEW = "229900196001010099"  # W4A 变更申请新身份证(tc92.aac002_·'25' 支同步源)
# 提交五件(夹具中性值·两侧同; 审核面 bae=各侧会话操作者→R12 预期, 指导方裁4①)
AE011, AE017, AE019 = "fix4w4", "4101", "对拍提交W4"
AE020, AE022 = "对拍提交机构W4", "410100000000"

# P3 17 列回填源(TC90@w4c 夹具值·比对 TC90_LIST 回填结果; body:126-148 实文列序)
# 实型(PG information_schema 实锚): aaa202/aaa502/aae003/atc90av/atc90o=num·atc90au=date·
# atc90k/l/n/as=varchar(3)——夹具值按实型定
REFILL = dict(aaa202=201, aaa502=502, aae003=303, atc90k="K9", atc90l="1",
              atc90av=701, atc90n="N9", atc90o=801,
              atc90au="DATE '2026-06-01'", atc90as="S9")
REFILL_OLD = dict(aaa202=111, aaa502=222, aae003=333, atc90k="OK", atc90l="9",
                  atc90av=444, atc90n="ON", atc90o=555,
                  atc90au="DATE '2025-01-01'", atc90as="OS")
# W4F TB92→TB90 十字段(P1 '13' 支 body:4949-4975 实文列)
TB92_NEW = dict(aab004_="对拍W4单位改", atb90y_="A2", atb90a_="100.5",
                atb90b_="80019004", atb90z_="91")  # 实型: atb905_/906_/907_=ts(内联)·90b_/90z_=num
TB90_OLD = dict(aab004=UNIT, atb90y="A1", atb90a="88",
                atb90b="80019005", atb90z="90")  # 实型: atb905/906/907=ts(内联 DATE)·90b/90z=num

# ── DML 序(两侧同文·逐条 fail-fast; 表名两侧同名) ──
DEL = [
  # 先子后父; tb91 在前(审核行)·六表族随后·TC90 再·TB90/TB92/TC92/AC01/AB01/AC10 收
  f"DELETE FROM tb91 WHERE atb910 BETWEEN 90013000 AND 90013020",
  f"DELETE FROM tc90_list WHERE ikey BETWEEN 90015000 AND 90015010",
  f"DELETE FROM tc90_yy  WHERE tc90yyid={YY['w4d']}",
  f"DELETE FROM aa97     WHERE aaa970={AA97['w4d']}",
  f"DELETE FROM tc08     WHERE atc080={TC08['w4d']}",
  f"DELETE FROM tc93     WHERE atc930 IN ({TC93['w4d']},{TC93['w4a']})",
  f"DELETE FROM tc90     WHERE atc900 IN ({TC90['w4c']},{TC90['w4d']},{TC90['w4e1']},{TC90['w4e2']},{TC90['w4a']},{TC90['w4b']},{TC90['w4a1']})",
  f"DELETE FROM tb92     WHERE atb920={TB92['w4f']}",
  f"DELETE FROM tc92     WHERE atc920 IN ({TC92['w4a']},{TC92['w4b']})",
  f"DELETE FROM ac01     WHERE aac001 IN ({AC01['w4a']},{AC01['w4b']})",
  f"DELETE FROM tb90     WHERE atb900 IN ({TB90['w4g2']},{TB90['w4f']},{TB90['w4g2b']})",
  f"DELETE FROM ab01     WHERE aab001 IN ({AB01['zhuan']},{AB01['w4ab']},{AB01['cd']},{AB01['hu1']},{AB01['hu2']})",
  f"DELETE FROM ac10     WHERE id IN ({AC10['g31']},{AC10['g32']},{AC10['g41']},{AC10['g42']})",
]


INS = [
  # ── AB01(视图 join+调转源) ──
  f"INSERT INTO ab01 (aab001, aab004, id, aaa030) VALUES ({AB01['zhuan']}, '对拍W4调转单位', 99011001, NULL)",
  f"INSERT INTO ab01 (aab001, aab004, id, aaa030) VALUES ({AB01['w4ab']}, '{UNIT}', 99011002, NULL)",
  f"INSERT INTO ab01 (aab001, aab004, id, aaa030) VALUES ({AB01['cd']}, '{UNIT}', 99011003, NULL)",
  f"INSERT INTO ab01 (aab001, aab004, id, aaa030) VALUES ({AB01['hu1']}, '对拍W4户头1', 99011004, '1')",
  f"INSERT INTO ab01 (aab001, aab004, id, aaa030) VALUES ({AB01['hu2']}, '对拍W4户头2', 99011005, '2')",
  # ── TB90 三行(W4G2/W4F/W4G2b 共用域) ──
  (f"INSERT INTO tb90 (atb900, aab001, atb90r, aae100) VALUES ({TB90['w4g2']}, {AB01['w4ab']}, '2', NULL)"),
  (f"INSERT INTO tb90 (atb900, aab001, atb90r, aab004, atb90y, atb905, atb90a, atb90b, atb90z, "
   f"atb90aa, atb90ab, atb906, atb907) VALUES ({TB90['w4f']}, {AB01['w4ab']}, '2', '{TB90_OLD['aab004']}', '{TB90_OLD['atb90y']}', "
   f"DATE '2025-12-01', {TB90_OLD['atb90a']}, {TB90_OLD['atb90b']}, {TB90_OLD['atb90z']}, "
   f"'aa1', 11, DATE '2026-04-01', DATE '2026-11-30')"),
  # atb90r 基态勘误 '2'→'3'(第 15 跑考据: 旧 xqcl doConfirm setItemValue("atb90r","2") 遇基态 '2'
  # 即 no-op(unieap-all.js _setItemValue if(f===h)return 实文)→form_2 未改→isModifiedAndValidate
  # 弹「数据未发生修改」(Util.js:548-555 实文)→回炉死路=夹具失真非系统缺陷; 真实回炉场景旧协议行
  # atb90r='3'(审核通过)→'3'→'2' 真改→form_2 脏→confirm→保存; 双侧共用本模块同变=输入面 twin 保平)
  # 第 17 跑考据: 极简行(NULL 协议列)撞 xqcl form_2 控件校验——probe_w4_o09diag.py 实点
  # detailValidate 16 控件失败+alert「[协议签订日期]校验未通过」(Util.js:525 校验分支实锚);
  # 真实回炉行=审核通过旧协议行, 协议/险金/参保地列必有值。值系: YN 族='0'/'1'·atb90ac
  # 两位码 '01'(存量 tb90 六行实扫 01/02 分布)·参保地=12 位区划码(存量真形状
  # 220100000000 长春·tb90_realshape.tsv)。双侧共用本模块=输入面 twin 保平
  (f"INSERT INTO tb90 (atb900, aab001, atb90r, aab004, atb90y, atb905, atb90a, atb90b, atb90z, "
   f"atb90aa, atb90ab, atb906, atb907, atb90ac, atb90d, atb90e, atb90f, atb90g, atb90h, atb90i, "
   f"atb90j, aab301, aaa021, aab311, aab321) VALUES ({TB90['w4g2b']}, {AB01['w4ab']}, '3', '{UNIT}', "
   f"'{TB90_OLD['atb90y']}', DATE '2025-01-01', {TB90_OLD['atb90a']}, {TB90_OLD['atb90b']}, "
   f"{TB90_OLD['atb90z']}, 'ab1', 16, DATE '2025-01-01', DATE '2025-12-31', '01', "
   f"'0', '0', '0', '0', '0', '0', '0', '220100000000', '吉林省长春市', '220100000000', '220100000000')"),
  # ── TB92(W4F '13' 十字段源·P1 body:4949-4975 列族·实型 atb905_/906_/907_=ts·90b_/90z_/90ab_=num) ──
  (f"INSERT INTO tb92 (atb920, atb900, atb910, aab004_, atb90y_, atb905_, atb90a_, atb90b_, atb90z_, "
   f"atb90aa_, atb90ab_, atb906_, atb907_) "
   f"VALUES ({TB92['w4f']}, {TB90['w4f']}, {TB91['w4f']}, '{TB92_NEW['aab004_']}', '{TB92_NEW['atb90y_']}', "
   f"DATE '2026-12-01', {TB92_NEW['atb90a_']}, {TB92_NEW['atb90b_']}, {TB92_NEW['atb90z_']}, "
   f"'aa2', 12, DATE '2027-12-01', DATE '2028-11-30')"),
  # ── TC92(W4A/W4B·视图 '21'/'25' 中转行) ──
  # W4A 行带变更申请变体列族(P1 '25' 支 body:5259-5292 实文比较键 AAC002_<>AAC002_
  # /AAC003_<>AAC003_ → 四表同步 WHERE AAC001=R_TC92.AAC001): 旧值/新值两两成对,
  # 两支都非 NULL 且不等→确定性触发(aac004_='1'/aac006_=1960-06-01 新值随 AAC002 族同步)。
  # W4B 行仅视图可见性需要(不触发同步支)。
  (f"INSERT INTO tc92 (atc920, atc900, atb910, aac001, aac002, aac002_, aac003, aac003_, aac004, aac004_, aac006, aac006_) "
   f"VALUES ({TC92['w4a']}, {TC90['w4a']}, {TB91['w4a']}, {AC01['w4a']}, '{AAC002['w4a']}', '{AAC002_NEW}', "
   f"'{NM['a']}', '{NM['a2']}', NULL, '1', NULL, DATE '1960-06-01')"),
  (f"INSERT INTO tc92 (atc920, atc900, atb910, aac001, aac002, aac003) "
   f"VALUES ({TC92['w4b']}, {TC90['w4b']}, {TB91['w4b']}, {AC01['w4b']}, '{AAC002['w4b']}', '{NM['b']}')"),
  # ── AC01/TC93(W4A '25' 四表同步面) ──
  f"INSERT INTO ac01 (aac001, aac002, aac003) VALUES ({AC01['w4a']}, '{AAC002['w4a']}', '{NM['a']}')",
  f"INSERT INTO ac01 (aac001, aac002, aac003) VALUES ({AC01['w4b']}, '{AAC002['w4b']}', '{NM['b']}')",
  (f"INSERT INTO tc93 (atc930, atb900, atc900, aac001, aac002, aac003, aae214) "
   f"VALUES ({TC93['w4a']}, {TB90['w4g2']}, {TC90['w4a']}, {AC01['w4a']}, '{AAC002['w4a']}', '{NM['a']}', '0')"),
  # ── TC90 七行 ──
  # W4C('23' 终止桶·17 列回填源+当月门开门 atc90i=2020)
  # bae 六件=P3 ④ 回填源(TC90_LIST.BAE011..022/036 ← R_TC90 同名列, body:126-148 实文)
  # ——确定性值 sb4w4 系, 回填后 tc90_list.bae011='sb4w4'/bae036=2026-11-01 可断言
  (f"INSERT INTO tc90 (atc900, atb930, aab001, aac001, aac002, aac003, aab004, atb90r, aae100, atc90g, atc90i, "
   f"aaa202, aaa502, aae003, atc90k, atc90l, atc90av, atc90n, atc90o, atc90au, atc90as, "
   f"bae011, bae017, bae019, bae020, bae022, bae036) "
   f"VALUES ({TC90['w4c']}, 90010005, {AB01['cd']}, 90017003, '{AAC002['w4c']}', '{NM['c']}', '{UNIT}', '3', '1', '0', "
   f"DATE '2020-01-01', {REFILL['aaa202']}, {REFILL['aaa502']}, {REFILL['aae003']}, '{REFILL['atc90k']}', "
   f"'{REFILL['atc90l']}', {REFILL['atc90av']}, '{REFILL['atc90n']}', {REFILL['atc90o']}, {REFILL['atc90au']}, '{REFILL['atc90as']}', "
   f"'sb4w4', '4101', '对拍审核W4', '对拍审核机构W4', '410100000000', DATE '2026-11-01')"),
  # W4D(删除六表族·atc9wc NULL 免 ③ 支)
  (f"INSERT INTO tc90 (atc900, atb930, aab001, aac001, aac002, aac003, aab004, atb90r, aae100, atc90g, atc90i) "
   f"VALUES ({TC90['w4d']}, 90010006, {AB01['cd']}, 90017004, '{AAC002['w4d']}', '{NM['d']}', '{UNIT}', '3', '1', '0', DATE '2020-01-01')"),
  # W4E1/E2('20' 导出面·15 列夹具值·aaa030 走 AB01 hu1/hu2)
  (f"INSERT INTO tc90 (atc900, atb930, aab001, aac001, aac002, aac003, aac004, atc904, aaa301, atc9wc, atc909, "
   f"aac009, atc902, aae008, aae005, aae00d, atc90c, atc90d, atc908, atc90g, atc90i) "
   f"VALUES ({TC90['w4e1']}, 90010007, {AB01['hu1']}, 90017005, '{AAC002['w4e1']}', '{NM['e1']}', '1', '202003', 5555.5, "
   f"'6221550000001090001', '01', '01', '2', 136001, '130000', 'e1@w4.test', DATE '2026-01-01', "
   f"DATE '2027-01-01', '岗位W4E1', '1', DATE '2020-01-01')"),
  (f"INSERT INTO tc90 (atc900, atb930, aab001, aac001, aac002, aac003, aac004, atc904, aaa301, atc9wc, atc909, "
   f"aac009, atc902, aae008, aae005, aae00d, atc90c, atc90d, atc908, atc90g, atc90i) "
   f"VALUES ({TC90['w4e2']}, 90010008, {AB01['hu2']}, 90017006, '{AAC002['w4e2']}', '{NM['e2']}', '2', '202004', 6666.6, "
   f"'6221550000001090002', '07', '02', '3', 136002, '131000', 'e2@w4.test', DATE '2026-02-01', "
   f"DATE '2027-02-01', '岗位W4E2', '1', DATE '2020-01-01')"),
  # W4A/W4B(TC92.atc900 中转目 标)
  (f"INSERT INTO tc90 (atc900, atb930, aab001, aac001, aac002, aac003, aab004, atb90r, aae100) "
   f"VALUES ({TC90['w4a']}, 90010009, {AB01['w4ab']}, {AC01['w4a']}, '{AAC002['w4a']}', '{NM['a']}', '{UNIT}', '3', '1')"),
  (f"INSERT INTO tc90 (atc900, atb930, aab001, aac001, aac002, aac003, aab004, atb90r, aae100) "
   f"VALUES ({TC90['w4b']}, 90010010, {AB01['w4ab']}, {AC01['w4b']}, '{AAC002['w4b']}', '{NM['b']}', '{UNIT}', '1', '1')"),
  # W4A1('24' 调转目标)
  (f"INSERT INTO tc90 (atc900, atb930, aab001, aac001, aac002, aac003, atb90r, aae100) "
   f"VALUES ({TC90['w4a1']}, 90010011, 90011999, 90017007, '{AAC002['w4a1']}', '{NM['x']}', '3', '1')"),
  # ── TC90_LIST 三行 ──
  (f"INSERT INTO tc90_list (ikey, atc900, aac001, aac002, aac003, aae100, atb90r, aaa202, aaa502, aae003, "
   f"atc90k, atc90l, atc90av, atc90n, atc90o, atc90au, atc90as) "
   f"VALUES ({LIST['w4c']}, {TC90['w4c']}, 90017003, '{AAC002['w4c']}', '{NM['c']}', '1', '3', "
   f"{REFILL_OLD['aaa202']}, {REFILL_OLD['aaa502']}, {REFILL_OLD['aae003']}, '{REFILL_OLD['atc90k']}', '9', "
   f"{REFILL_OLD['atc90av']}, '{REFILL_OLD['atc90n']}', {REFILL_OLD['atc90o']}, {REFILL_OLD['atc90au']}, '{REFILL_OLD['atc90as']}')"),
  (f"INSERT INTO tc90_list (ikey, atc900, aac001, aac002, aac003, aae100, atb90r) "
   f"VALUES ({LIST['w4d']}, {TC90['w4d']}, 90017004, '{AAC002['w4d']}', '{NM['d']}', '1', '3')"),
  (f"INSERT INTO tc90_list (ikey, atc900, aac001, aac002, aac003, aae100, atb90r) "
   f"VALUES ({LIST['w4a']}, {TC90['w4a']}, {AC01['w4a']}, '{AAC002['w4a']}', '{NM['a']}', '1', '3')"),
  # ── 六表族其余件(W4D 删除面) ──
  (f"INSERT INTO tc93 (atc930, atb900, atc900, aac001, aac002, aac003, aae214) "
   f"VALUES ({TC93['w4d']}, {TB90['w4g2']}, {TC90['w4d']}, 90017004, '{AAC002['w4d']}', '{NM['d']}', '0')"),
  f"INSERT INTO tc08 (atc080, atc900) VALUES ({TC08['w4d']}, {TC90['w4d']})",
  f"INSERT INTO aa97 (aaa970, atc900, aac001) VALUES ({AA97['w4d']}, {TC90['w4d']}, 90017004)",
  (f"INSERT INTO tc90_yy (tc90yyid, atc900, atb930, atb931, aab001, aac001) "
   f"VALUES ({YY['w4d']}, {TC90['w4d']}, 90010006, '对拍W4结算', {AB01['cd']}, 90017004)"),
  # ── AC10 四行(W4G mxjs 两态) ──
  (f"INSERT INTO ac10 (id, atc900, aac101, aac001, atc9t4, atc932) "
   f"VALUES ({AC10['g31']}, 90014005, '2', {AC10A['g31']}, '2', '202611')"),
  (f"INSERT INTO ac10 (id, atc900, aac101, aac001, atc9t4, atc932) "
   f"VALUES ({AC10['g32']}, 90014005, '2', {AC10A['g32']}, '2', '202612')"),
  (f"INSERT INTO ac10 (id, atc900, aac101, aac001, atc9t4, atc932) "
   f"VALUES ({AC10['g41']}, 90014006, '2', {AC10A['g41']}, '2', '202611')"),
  (f"INSERT INTO ac10 (id, atc900, aac101, aac001, atc9t4, atc932) "
   f"VALUES ({AC10['g42']}, 90014006, '2', {AC10A['g42']}, '2', '202612')"),
  # ── TB91 十行(最后插·引用全齐; 提交五件+提交日期=VALUES 尾段) ──
  (f"INSERT INTO tb91 (atb910, atb911, atb912, atb91z, aab004, atb931, aae011, aae017, aae019, aae020, aae022, aae036) "
   f"VALUES ({TB91['w4a']}, '25', '2', {TC92['w4a']}, '{UNIT}', '对拍W4结算', '{AE011}', '{AE017}', '{AE019}', '{AE020}', '{AE022}', DATE '2026-12-01')"),
  (f"INSERT INTO tb91 (atb910, atb911, atb912, atb91z, aab004, atb931, aae011, aae017, aae019, aae020, aae022, aae036) "
   f"VALUES ({TB91['w4b']}, '21', '2', {TC92['w4b']}, '{UNIT}', '对拍W4结算', '{AE011}', '{AE017}', '{AE019}', '{AE020}', '{AE022}', DATE '2026-12-01')"),
  (f"INSERT INTO tb91 (atb910, atb911, atb912, atb91z, aab004, atb931, aae011, aae017, aae019, aae020, aae022, aae036) "
   f"VALUES ({TB91['w4c']}, '23', '2', {TC90['w4c']}, '{UNIT}', '对拍W4结算', '{AE011}', '{AE017}', '{AE019}', '{AE020}', '{AE022}', DATE '2026-12-01')"),
  (f"INSERT INTO tb91 (atb910, atb911, atb912, atb91z, aab004, atb931, aae011, aae017, aae019, aae020, aae022, aae036) "
   f"VALUES ({TB91['w4d']}, '23', '2', {TC90['w4d']}, '{UNIT}', '对拍W4结算', '{AE011}', '{AE017}', '{AE019}', '{AE020}', '{AE022}', DATE '2026-12-01')"),
  (f"INSERT INTO tb91 (atb910, atb911, atb912, atb91z, aab004, atb931, aae011, aae017, aae019, aae020, aae022, aae036) "
   f"VALUES ({TB91['w4e1']}, '20', '2', {TC90['w4e1']}, '{UNIT}', '对拍W4结算', '{AE011}', '{AE017}', '{AE019}', '{AE020}', '{AE022}', DATE '2026-12-01')"),
  (f"INSERT INTO tb91 (atb910, atb911, atb912, atb91z, aab004, atb931, aae011, aae017, aae019, aae020, aae022, aae036) "
   f"VALUES ({TB91['w4e2']}, '20', '2', {TC90['w4e2']}, '{UNIT}', '对拍W4结算', '{AE011}', '{AE017}', '{AE019}', '{AE020}', '{AE022}', DATE '2026-12-01')"),
  (f"INSERT INTO tb91 (atb910, atb911, atb912, atb91z, aab004, atb931, aae011, aae017, aae019, aae020, aae022, aae036) "
   f"VALUES ({TB91['w4f']}, '13', '2', {TB92['w4f']}, '{UNIT}', '对拍W4结算', '{AE011}', '{AE017}', '{AE019}', '{AE020}', '{AE022}', DATE '2026-12-01')"),
  (f"INSERT INTO tb91 (atb910, atb911, atb912, atb91z, aab004, atb931, aae011, aae017, aae019, aae020, aae022, aae036) "
   f"VALUES ({TB91['w4g2']}, '11', '2', {TB90['w4g2']}, '{UNIT}', '对拍W4结算', '{AE011}', '{AE017}', '{AE019}', '{AE020}', '{AE022}', DATE '2026-12-01')"),
  (f"INSERT INTO tb91 (atb910, atb911, atb912, atb91z, atb900, aab004, atb931, aae011, aae017, aae019, aae020, aae022, aae036) "
   f"VALUES ({TB91['w4a1']}, '24', '2', {TC90['w4a1']}, {AB01['zhuan']}, '{UNIT}', '对拍W4结算', '{AE011}', '{AE017}', '{AE019}', '{AE020}', '{AE022}', DATE '2026-12-01')"),
  (f"INSERT INTO tb91 (atb910, atb911, atb912, atb91z, aab004, atb931, aae013, aae011, aae017, aae019, aae020, aae022, aae036) "
   f"VALUES ({TB91['w4b2']}, '12', '4', {TB90['w4g2b']}, '{UNIT}', '对拍W4结算', '对拍不通过W4B2', '{AE011}', '{AE017}', '{AE019}', '{AE020}', '{AE022}', DATE '2026-12-01')"),
]

# ── 快照表族(W4 spec: 表→where 谓词·有界夹具域) ──
SNAP = [
  ("tb91",      f"atb910 BETWEEN 90013000 AND 90013020"),
  ("tb90",      f"atb900 IN ({TB90['w4g2']},{TB90['w4f']},{TB90['w4g2b']})"),
  ("tc90",      f"atc900 IN ({TC90['w4c']},{TC90['w4d']},{TC90['w4e1']},{TC90['w4e2']},{TC90['w4a']},{TC90['w4b']},{TC90['w4a1']})"),
  ("tc90_list", f"ikey BETWEEN 90015000 AND 90015010"),
  ("tc92",      f"atc920 IN ({TC92['w4a']},{TC92['w4b']})"),
  ("tb92",      f"atb920={TB92['w4f']}"),
  ("ac10",      f"id IN ({AC10['g31']},{AC10['g32']},{AC10['g41']},{AC10['g42']})"),
  ("tc93",      f"atc930 IN ({TC93['w4d']},{TC93['w4a']})"),
  ("tc08",      f"atc080={TC08['w4d']}"),
  ("aa97",      f"aaa970={AA97['w4d']}"),
  ("tc90_yy",   f"tc90yyid={YY['w4d']}"),
  ("ac01",      f"aac001 IN ({AC01['w4a']},{AC01['w4b']})"),
  ("ab01",      f"aab001 IN ({AB01['zhuan']},{AB01['w4ab']},{AB01['cd']},{AB01['hu1']},{AB01['hu2']})"),
]

if __name__ == "__main__":
    print(f"fixtures: {len(DEL)} del + {len(INS)} ins + {len(SNAP)} snap tables")
    import json
    json.dump({"tb91": TB91, "tb90": TB90, "tc90": TC90, "list": LIST, "tc92": TC92,
               "tb92": TB92, "ac01": AC01, "tc93": TC93, "tc08": TC08, "aa97": AA97,
               "yy": YY, "ac10": AC10, "ab01": AB01, "aac002": AAC002, "nm": NM},
              open("/home/ubuntu/github/rainbow-rcpq/work/ddcp257/w4_keys.json", "w"),
              ensure_ascii=False, indent=1)
    print("keys -> work/ddcp257/w4_keys.json")
