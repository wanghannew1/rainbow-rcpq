#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe_write_W7.py — 275 W6 收官波 S 链·余量域活键全量真点

键册: work/ddcp275/w6_keymap.md(123 调用点·十域)。FAMILY 环境门逗号分隔
  (calc,insure,yy,change,social 默认全跑; imports/special/money/tax/hz 随波次追加)。

键序(本文件当前波次):
  s0 健康面(五页 init)
  s1 calc run(PRC_计算险金 只读试算·16 结果键响应断言·CalcProcs.kt:28-75)
  s2 insure×4(search 契约网格→pick→bushou TC08 三段→biangeng 旧'5'+新合同发号→
     sbStop atc90p='1'→ybStop atc90pa='1'+aac008',80'·Jishu6Cases.kt:30-53 实文)
  s3 yy×6(deal 1反馈/3转入/4取消转入/2取消反馈 状态机全四 flag·tc90_yy+tc9w1 联动
     ·ybSync abp016='0' 支 insign='1'+atc90pa=NULL·load 内嵌离职同步 wire 面
     ·Jishu6Cases.kt:16-29 实文)
  s4 change×2(renewRun /renew-batch→PRC_员工续签校验/提交→TC90_QDLS+atc90f='2';
     termRun /terminate-batch→PRC_员工终止导入校验/提交→报减名册+TB911=23)
  s5 social exportXls(报盘导出下载面·文件非空断言·无 DB 写)

夹具(UNIT=20991447 族沿 W6·探针发号域显式 2099 键):
  户头 AA03H=209914·4 人=P_H20990987/P_W20990986/P_T20990985/P_I20990984
  tc90=20990995-98(jsonb 抄真行)+ac01×4(jsonb 抄真行)·tc90_yy=20991600(P_T·
  backsign=0/insign=0/safesign='2'/aaa020=市)·tc9w1 行(aae002=YM+atc900=TC_T+
  atc9w1='1'+abp016/abp017)·tc93 当月=20991540(P_H·jsonb 抄真行·aae002=YM)
  人域分工: P_W=insure( biangeng 先行再停保防状态列守卫拒)·P_T=calc+yy·
  P_I=change(renew→term 顺链)·P_H=tax/hz/money claim(后波次)

恒行: 哨兵自备 16654 五件幂等 UPDATE·清场=显式 2099 键+户头 209914 域谓词+
  aac001 IN 4 人域·禁业务值匹配·先清后断·wire500 旁响全程计数申报·凭据零字面量。
UI 形制: insure/yy 网格=highlight-current-row @current-change(点行即选中);
  money claim=selection-change 勾选; calc 表单直填。/proc /wb 响应全量录 proclog
  (断言独立于 UI 日志形制)。
输出: work/ddcp275/side_w6_realpoint.json
"""
import json, os, re, io, subprocess, time, datetime, urllib.request
from playwright.sync_api import sync_playwright

NEW = "http://localhost:8080"
W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp275"
FAMILIES = [f.strip() for f in os.environ.get("FAMILY", "calc,insure,yy,change,social").split(",") if f.strip()]

UNIT, TB95 = 20991447, 20991448
AA03H = 209914
P_H, P_W, P_T, P_I = 20990987, 20990986, 20990985, 20990984
TC_H, TC_W, TC_T, TC_I = 20990995, 20990996, 20990997, 20990998
TCS = f"({TC_H},{TC_W},{TC_T},{TC_I})"
PCS = f"({P_H},{P_W},{P_T},{P_I})"
YYID = 20991600          # tc90_yy
T93 = 20991540           # tc93 当月(P_H)
D = "220100000000"       # 吉林省长春市(市支)
DS = "229900000000"      # 省直(biangeng 新属地)
TODAY = datetime.date.today()
_y, _m = TODAY.year, TODAY.month
YM = f"{_y}{_m:02d}"                      # 当月(相对日期恒行)
NM = f"{_y + (_m == 12)}{(_m % 12) + 1:02d}"   # 下月
Y1 = f"{TODAY.year + 1}-12-31"
M1 = f"{NM[:4]}-{NM[4:]}-01"
# 四人身份证=18 位校验位合法号(22018320990901XX 段·GB11643 W 校验位): tc06 特殊情况校验
# 走 hzCases.parseAac002 校验位验证(TdbpImportCases.kt:2166-2172 实文)——16 位/错位号恒
# 「公民身份证号码不合法」拒行(S 探针实弹 20261209)。O 链种子同值即可。
_W = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2, 1]
_CK = "10X98765432"
def _idc4(seq):
    b = "22018320990901" + f"{seq:03d}"   # 17 body + 校验位=18(段与 _gen_idc 209902 错开)
    return b + _CK[sum(int(b[i]) * _W[i] for i in range(17)) % 11]
IDC_H, IDC_W, IDC_T, IDC_I = _idc4(1), _idc4(2), _idc4(3), _idc4(4)
IDC_BK = _idc4(5)            # tax bk 路(已申报人员)过程内造新人专用第 5 人
PERSONS = [(TC_H, P_H, "273探针甲", IDC_H),
           (TC_W, P_W, "273探针乙", IDC_W),
           (TC_T, P_T, "273探针丙", IDC_T),
           (TC_I, P_I, "273探针丁", IDC_I)]

def pg1(sql):
    r = subprocess.run(["psql","-h","localhost","-U","rcpq","-d","rainbow_rcpq","-tAc",sql],
        capture_output=True,text=True,env={"PGPASSWORD":"rcpq_dev","PATH":"/usr/bin:/bin"})
    if r.returncode != 0:
        raise RuntimeError(f"SQL FAIL: {r.stderr.strip()[:160]} :: {sql[:120]}")
    return (r.stdout or "").strip()

out = {"steps": [], "wire500": 0, "audit0": 0, "families": FAMILIES}
def step(name, ok, detail):
    out["steps"].append({"step": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + " :: " + json.dumps(detail, ensure_ascii=False)[:420], flush=True)
    json.dump(out, open(W + "/side_w6_realpoint.json", "w"), ensure_ascii=False, indent=1)
    if not ok:
        cleanup()
        raise SystemExit(f"FAIL-FAST @ {name}")

def sentinel():
    for col, v in (("aae00c","13333333333"),("cab299","220100000000"),("aac013","2"),
                   ("aae00p","1"),("aae00r","0")):
        pg1(f"UPDATE ac01 SET {col}=coalesce(nullif({col},''),'{v}') WHERE aac001=16654")

def fixtures():
    sentinel()
    pg1(f"INSERT INTO tb93 (atb900, atb930, aab001, atb931, atb90y) VALUES ({TB95}, {UNIT}, {UNIT}, '273探针单元', '1')")
    # tb90 协议行: imports 三联 watch(st.aab001) 会以 agreements 过滤空集抹掉 st.atb900(探针实证)——协议下拉需 1 行
    pg1(f"""INSERT INTO tb90 SELECT (jsonb_populate_record(NULL::tb90, to_jsonb(t)||'{{"atb900":{TB95},"aab001":{UNIT},"aab004":"273探针单元"}}'::jsonb)).*
      FROM (SELECT * FROM tb90 WHERE atb900<10000000 ORDER BY atb900 DESC LIMIT 1) t""")
    # tb9b 意外险保单(NOT NULL 三列 atb9b0/aaa030/atb9b1 实查): tc05 校验按 atb9b1 匹配保单
    # (TdbpImportCases.kt:2621-2623 实文「根据保险合同编号未匹配到保险合同」)
    pg1(f"INSERT INTO tb9b (atb9b0, aaa030, aaa031, atb9b1) VALUES (20991501, {AA03H}, '273探针户头', '273POLY01')")
    pg1(f"""INSERT INTO ab01 SELECT (jsonb_populate_record(NULL::ab01, to_jsonb(t)||'{{"aab001":{UNIT},"aab004":"273探针单元",
      "aab00a":"20991999","aab301":"{D}","aab019":"10","aab020":"11","aae006":"273探针地址"}}'::jsonb)).*
      FROM (SELECT * FROM ab01 WHERE aab001<10000000 AND aab004 IS NOT NULL ORDER BY aab001 DESC LIMIT 1) t""")
    pg1(f"UPDATE ab01 SET aaa030={AA03H}, aaa031='273探针户头' WHERE aab001={UNIT}")
    pg1(f"INSERT INTO aa03 (aaa030, aaa031) VALUES ({AA03H}, '273探针户头')")
    for tc, p, nm_, idc in PERSONS:
        # ac01( jsonb 抄真行·change/claim 通道按身份证/姓名检索)
        pg1(f"""INSERT INTO ac01 SELECT (jsonb_populate_record(NULL::ac01, to_jsonb(t)||'{{"aac001":{p},"aac003":"{nm_}","aac002":"{idc}"}}'::jsonb)).*
          FROM (SELECT * FROM ac01 WHERE aac002 IS NOT NULL AND aab001<10000000 ORDER BY aac001 DESC LIMIT 1) t""")
        # tc90(同 W6: 抄真行保引擎费率列)
        keys = {"atc900": tc, "aac001": p, "aac003": nm_, "aac002": idc,
                "aab001": UNIT, "atb900": TB95, "atb930": UNIT, "atb931": "273探针单元",
                "aab004": "273探针单元", "atb90r": "3", "aae00p": "1", "atc90g": "1",
                # aae100='1'+aaa005 逐人唯一(273YB 段): tc04 生育校验主查 aae100='1'+aaa005
                # (TdbpImportCases.kt:2287 实文; 编号撞生产行会「查询到多条有效派遣劳动合同」)
                "aae100": "1", "aaa005": f"273YB{str(tc)[-3:]}",
                "aac008": "01", "aae002": 202512,
                "aaa202": None, "aaa602": None, "aaa502": None, "aaa902": None,
                "aaa401": None, "aaa402": None, "aaa407": None, "aaa404": None,
                "aaa603": 202601, "aaa100": D, "aaa110": D, "aaa120": D, "aaa130": D,
                "atc905": 3200, "aaa301": 3200, "aaa302": 3200, "aaa305": 3200,
                "aaa303": 5000, "aaa300": 3000,
                "atc90p": "0", "atc90pa": "0", "atc90w": "0", "atc90pb": "0"}
        j = json.dumps(keys, ensure_ascii=False).replace("'", "''")
        pg1(f"""INSERT INTO tc90 SELECT (jsonb_populate_record(NULL::tc90, to_jsonb(t)||'{j}'::jsonb)).*
          FROM (SELECT * FROM tc90 WHERE atb90r='3' AND atc905 IS NOT NULL AND aaa303 IS NOT NULL
                AND coalesce(aac008,'')<>'' AND aab001<10000000 ORDER BY atc900 DESC LIMIT 1) t""")
        sets = {}
        if tc == TC_W:
            # aaa401/407='1'=参保 flag(bushou 三段+biangeng 守卫); 申报/实参年月布 branch2 跨年形
            # (a203<a208 且 a208=补收年月: Jishu6Cases.kt:410-413 实文) → TC08 aae000=2025 两段
            sets = {"atc905": 80000, "aaa303": 6000, "aaa401": "1", "aaa407": "1",
                    "aaa201": 202501, "aaa203": 202511, "aaa208": 202612,
                    "aaa501": 202508, "aaa503": 202511, "aaa508": 202612}
        if tc == TC_T:
            sets = {"atc905": 70000, "aaa303": 5500, "aaa120": DS, "aaa100": D}
        if tc == TC_I:
            sets = {"atc905": 6600}
        if sets:
            if len(sets) == 1:
                k, v = next(iter(sets.items()))
                pg1(f"UPDATE tc90 SET {k}={'NULL' if v is None else v} WHERE atc900={tc}")
            else:
                setcols = ", ".join(sets.keys())
                setvals = ", ".join("NULL" if v is None else str(v) for v in sets.values())
                pg1(f"UPDATE tc90 SET ({setcols}) = ({setvals}) WHERE atc900={tc}")
    # tc93(P_H·jsonb 抄真行·atc931 显式 202601 防触 biangeng 当月结算守卫 :276)
    pg1(f"""INSERT INTO tc93 SELECT (jsonb_populate_record(NULL::tc93, to_jsonb(t)||'{{"atc930":{T93},"atc900":{TC_H},"aac001":{P_H},
      "aac003":"273探针甲","aac002":"{IDC_H}","aab001":{UNIT},"atb900":{TB95},"atb930":{UNIT},"atb931":"273探针单元",
      "aae002":{YM},"atc931":202601,"atc93d":3200,"atc93k":0,"aae214":"0"}}'::jsonb)).*
      FROM (SELECT * FROM tc93 WHERE aac001 IS NOT NULL AND aab001<10000000 ORDER BY atc930 DESC LIMIT 1) t""")
    # tc90_yy(P_T·backsign=0/insign=0/safesign='2'/cbsign='2'(yy 页默认过滤 cbsign=2+deal4 前置)/市支)
    pg1(f"""INSERT INTO tc90_yy (tc90yyid, aae002, atc900, aac001, aac003, aac002, aab001, aab004,
          atb900, atb930, atb931, aaa030, aaa031, aaa020, backsign, insign, safesign, cbsign, aae011)
          VALUES ({YYID}, {YM}, {TC_T}, {P_T}, '273探针丙', '{IDC_T}', {UNIT}, '273探针单元',
          {TB95}, {UNIT}, '273探针单元', {AA03H}, '273探针户头', '{D}', '0', '0', '2', '2', 'jiaq')""")
    # tc9w1(P_T·市医保联动面·atc9w1='1' 防 NULL<>3 不命中·无 atb930/aaa020 列=实测)
    pg1(f"""INSERT INTO tc9w1 (atc9w0, aae002, atc900, aac001, aac003, aac002, aab001, aab004,
          atb900, aaa030, aaa031, aaa100, atc9w1, abp016, abp017)
          VALUES (20991601, {YM}, {TC_T}, {P_T}, '273探针丙', '{IDC_T}', {UNIT}, '273探针单元',
          {TB95}, {AA03H}, '273探针户头', '{D}', '1', '2', '0')""")
    out["audit0"] = int(pg1("SELECT count(*) FROM wb_audit_log"))
    out["seq_floors"] = {s: {"last": int(pg1(f"SELECT last_value FROM {s}")),
                             "max": int(pg1(f"SELECT coalesce(max({c}),0) FROM {t}"))}
                         for s, t, c in (("seq_tc90_atc900","tc90","atc900"),
                                         ("seq_tb91_atb910","tb91","atb910"))}
    # 序列地板预检自愈(255 恒行·导入通道撞 pk 实弹 20261209: seq_tc05_atc050 last=20824
    # vs 同步生产 max=20897 落后 73 号→tc05 提交 INSERT 500; seq_td04_atd040 落后 9000 万号
    # 同病。seq_offset.sql 未覆盖专项五序列=真发现候裁决, 探针侧先 preflight 抬地板)
    out["seq_floor_heal"] = {}
    for s, t, c, cast in (("seq_tc04_atc040","tc04","atc040",""),("seq_tc05_atc050","tc05","atc050",""),
                    ("seq_tc06_atc060","tc06","atc060",""),("seq_tc07_atc070","tc07","atc070",""),
                    ("seq_td04_atd040","td04","atd040",""),
                    # tax 域发号面(255 课: seq 落后=撞 pk 实弹; tc30/tc31/bp01-03/ss/db/tc32/ac01)
                    # atc310=varchar 列(源 nextval::text, TdcTaxHuipanCases :341)→::bigint 数值化
                    ("seq_tc30_atc300","tc30","atc300",""),("seq_tc31_atc310","tc31","atc310","::bigint"),
                    ("seq_tc30_bp01_id","tc30_bp01","id",""),("seq_tc30_bp02_id","tc30_bp02","id",""),
                    ("seq_tc30_bp03_id","tc30_bp03","id",""),("seq_tc93_ss_id","tc93_ss","id",""),
                    ("seq_tc93_db_id","tc93_db","id",""),("seq_tc32_atc320","tc32","atc320",""),
                    ("seq_ac01_aac001","ac01","aac001",""),
                    # hz 域发号面(275: 名册六表+回盘桶九表+tc90_yy/tc08/tc09/aa97_bg; 255 课范式)
                    ("seq_tc9w_atc9w0","tc9w","atc9w0",""),("seq_tc9w1_atc9w0","tc9w1","atc9w0",""),
                    ("seq_tc9w2_atc9w0","tc9w2","atc9w0",""),("seq_tc9w3_atc9w0","tc9w3","atc9w0",""),
                    ("seq_tc9w4_atc9w0","tc9w4","atc9w0",""),("seq_tc9u_atc9u0","tc9u","atc9u0",""),
                    ("seq_tc9w_id","tc9w_bp","id",""),("seq_tc9w_bp01_atc9w0","tc9w_bp01","id",""),
                    ("seq_tc9w_bp02_atc9u0","tc9w_bp02","id",""),("seq_tc9w_bp04_id","tc9w_bp04","id",""),
                    ("seq_tc9w_bp06_id","tc9w_bp06","id",""),("seq_tc9w_bp07_id","tc9w_bp07","id",""),
                    ("seq_tc9w_bp08_id","tc9w_bp08","id",""),("seq_tc9w_bp09_id","tc9w_bp09","id",""),
                    ("seq_tc9w_bp10_id","tc9w_bp10","id",""),("seq_tc9u_bp01_atc9u0","tc9u_bp01","atc9u0",""),
                    ("seq_tc9u_bp02_atc9u0","tc9u_bp02","atc9u0",""),("seq_tc9u_bp03_atc9u0","tc9u_bp03","atc9u0",""),
                    ("seq_tc90_yy_tc90yyid","tc90_yy","tc90yyid",""),("seq_tc08_atc080","tc08","atc080",""),
                    ("seq_tc09_atc090","tc09","atc090",""),("seq_aa97_bg_id","aa97_bg","id","")):
        before = int(pg1(f"SELECT last_value FROM {s}"))
        pg1(f"SELECT setval('{s}', GREATEST((SELECT last_value FROM {s}), (SELECT coalesce(max({c}{cast}),0) FROM {t}))::bigint)")
        out["seq_floor_heal"][s] = {"before": before, "after": int(pg1(f"SELECT last_value FROM {s}"))}

HZ_SAVED = {}   # hz 块头保存的 tc90 原值(atc90c/atb90s)·cleanup(fail-fast)恢复引用
def cleanup():
    # hz 块(275·209912 隔离月)tc90 态恢复(幂等; 仅块头跑过才生效——fixtures 原态不动)
    if HZ_SAVED.get("atc90c"):
        pg1(f"""UPDATE tc90 SET aae002=202512, atc90c='{HZ_SAVED["atc90c"]}', atb90s='{HZ_SAVED.get("atb90s","12:7")}',
            aaa401=NULL, aaa402=NULL, aaa404=NULL, aaa407=NULL,
            atc90p='0', atc90pa='0', atc90w='0', atc90pb='0',
            aaa201=NULL, aaa203=NULL, aaa208=NULL, aaa204=NULL, aaa209=NULL,
            aaa601=NULL, aaa603=202601, aaa604=NULL, aaa608=NULL,
            aaa501=NULL, aaa503=NULL, aaa504=NULL, aaa508=NULL,
            aaa903=NULL, aaa904=NULL, aaa908=NULL, aaa909=NULL,
            aaa001=NULL, aaa004=NULL, aaa009=NULL, aaa005='273YB'||right(atc900::text,3)
            WHERE atc900 IN {TCS}""")
        pg1(f"""UPDATE tc90 SET aaa401='1', aaa407='1', aaa201=202501, aaa203=202511, aaa208=202612,
            aaa501=202508, aaa503=202511, aaa508=202612, atc905=80000, aaa303=6000 WHERE atc900={TC_W}""")
        pg1(f"UPDATE tc90 SET aaa120='{DS}' WHERE atc900={TC_T}")
    for sql in [
        # hz 域(275·隔离月 209912): 名册六表+回盘桶九表+落账五表, 全按 aae002=209912 有界
        f"DELETE FROM tc9w_bp05 WHERE aae002=209912",
        f"DELETE FROM tc9w_bp WHERE aae002=209912",
        f"DELETE FROM tc9w_bp01 WHERE aae002=209912",
        f"DELETE FROM tc9w_bp02 WHERE aae002=209912",
        f"DELETE FROM tc9u_bp01 WHERE aae002=209912",
        f"DELETE FROM tc9u_bp02 WHERE aae002=209912",
        f"DELETE FROM tc9u_bp03 WHERE aae002=209912",
        f"DELETE FROM tc9w_bp04 WHERE aae002=209912",
        f"DELETE FROM tc9w_bp06 WHERE aae002='209912'",   # aae002 varchar(实查)·禁 int 比较
        f"DELETE FROM tc9w_bp07 WHERE aae002=209912",
        f"DELETE FROM tc9w_bp08 WHERE aae002=209912",
        f"DELETE FROM tc9w_bp09 WHERE aae002=209912",
        f"DELETE FROM tc9w_bp10 WHERE aae002=209912",
        f"DELETE FROM tc9w WHERE aae002=209912",
        f"DELETE FROM tc9w1 WHERE aae002=209912",
        f"DELETE FROM tc9w2 WHERE aae002=209912",
        f"DELETE FROM tc9w3 WHERE aae002=209912",
        f"DELETE FROM tc9w4 WHERE aae002=209912",
        f"DELETE FROM tc9u WHERE aae002=209912",
        f"DELETE FROM tc09 WHERE aae002=209912",
        f"DELETE FROM tc09_bp WHERE aae002=209912",
        f"DELETE FROM tj0b2 WHERE aae002=209912",
        f"DELETE FROM tj0b3 WHERE aae002=209912",
        f"DELETE FROM tc90_yy WHERE tc90yyid={YYID} OR atc900 IN {TCS}",
        f"DELETE FROM tc9w1 WHERE atc9w0=20991601 OR (aae002={YM} AND atc900 IN {TCS})",
        f"DELETE FROM tc90_qdls WHERE atc900 IN {TCS}",
        f"DELETE FROM tb91 WHERE atb91z IN {TCS}",
        f"DELETE FROM tc90_bp1 WHERE aac002 IN ('{IDC_H}','{IDC_W}','{IDC_T}','{IDC_I}')",
        f"DELETE FROM tc90_bp WHERE aac002='{P_NEW}'",
        f"DELETE FROM tc90_bp2 WHERE aac002='{IDC_H}'",
        f"DELETE FROM tc90_bp3 WHERE aac002='{IDC_H}'",
        f"DELETE FROM tc90_bp4 WHERE aac002='{IDC_H}'",
        f"DELETE FROM tc04_bp WHERE aaa005 LIKE '273YB%'",
        f"DELETE FROM tc05_bp WHERE atb9b1='273POLY01'",
        f"DELETE FROM tc06_bp WHERE aac002 IN ('{IDC_H}','{IDC_W}','{IDC_T}','{IDC_I}')",
        f"DELETE FROM tc07_bp WHERE aac002 IN ('{IDC_H}','{IDC_W}','{IDC_T}','{IDC_I}')",
        f"DELETE FROM td04_bp WHERE aac002 IN ('{IDC_H}','{IDC_W}','{IDC_T}','{IDC_I}')",
        f"DELETE FROM tb9b WHERE atb9b0=20991501",
        f"DELETE FROM tc04 WHERE atc900 IN {TCS}",
        f"DELETE FROM tc05 WHERE atc900 IN {TCS}",
        f"DELETE FROM tc06 WHERE aac001 IN {PCS}",
        f"DELETE FROM tc07 WHERE atc900 IN {TCS} AND datasource='10'",
        f"DELETE FROM td04 WHERE atc900 IN {TCS}",
        # money 域: 户名/抬头=探针专属串(aab004/atb99y·有界不碰业务值)
        f"DELETE FROM tb97_bp WHERE abp002 IN ('273探针到账单笔','273探针到账工行')",
        f"DELETE FROM tb97_bp01 WHERE abp003='273探针到账建行'",
        f"DELETE FROM tb97_bp02 WHERE abp003='273探针到账吉林'",
        f"DELETE FROM tb97 WHERE aab004 IN ('273探针到账单笔','273探针到账工行','273探针到账建行','273探针到账吉林')",
        f"DELETE FROM tb99_bp WHERE abp001='273探针发票抬头'",
        f"DELETE FROM tb99 WHERE atb99y='273探针发票抬头'",
        # tax 域: 批次表按探针 IDC 段圈; 落账 tc30/tc31 按 IDC; tc93_ss/tc93_db 按 2099 隔离年;
        # 报盘三表按夹具户头 aaa030=AA03H(209914); bk 新人 ac01 按专用第 5 人 IDC
        f"DELETE FROM tc30_bp WHERE aac002 IN ('{IDC_H}','{IDC_W}','{IDC_T}','{IDC_I}','{IDC_BK}','123')",
        f"DELETE FROM tc30_bp04 WHERE aac002 IN ('{IDC_H}','{IDC_W}','{IDC_T}','{IDC_I}','{IDC_BK}')",
        f"DELETE FROM tc31_bp WHERE aac002 IN ('{IDC_H}','{IDC_W}','{IDC_T}','{IDC_I}','{IDC_BK}')",
        f"DELETE FROM tc32_bp WHERE aac002 IN ('{IDC_H}','{IDC_W}','{IDC_T}','{IDC_I}','{IDC_BK}','123')",
        f"DELETE FROM tc93_ssbp WHERE aac002 IN ('{IDC_H}','{IDC_W}','{IDC_T}','{IDC_I}','{IDC_BK}')",
        f"DELETE FROM tc30 WHERE aac002 IN ('{IDC_H}','{IDC_W}','{IDC_T}','{IDC_I}')",
        f"DELETE FROM tc31 WHERE aac002 IN ('{IDC_H}','{IDC_W}','{IDC_T}','{IDC_I}')",
        f"DELETE FROM tc32 WHERE aac002 IN ('{IDC_H}','{IDC_W}','{IDC_T}','{IDC_I}','{IDC_BK}')",
        f"DELETE FROM ac01 WHERE aac002='{IDC_BK}'",
        f"DELETE FROM tc93_ss WHERE year='2099'",
        f"DELETE FROM tc93_db WHERE aae002=2099",
        f"DELETE FROM tc30_bp01 WHERE aaa030={AA03H}",
        f"DELETE FROM tc30_bp02 WHERE aaa030={AA03H}",
        f"DELETE FROM tc30_bp03 WHERE aaa030={AA03H}",
        f"DELETE FROM tb91 WHERE atb91z IN (SELECT atc900 FROM tc90 WHERE aac002='{P_NEW}')",
        f"DELETE FROM tc90_list WHERE aac002='{P_NEW}'",
        f"DELETE FROM tc90 WHERE aac002='{P_NEW}'",
        f"DELETE FROM ac01 WHERE aac002='{P_NEW}'",
        f"DELETE FROM tc90_bp3 WHERE aac002 IN ('{IDC_H}','{IDC_W}','{IDC_T}','{IDC_I}')",
        f"DELETE FROM tc08 WHERE atc900 IN {TCS}",
        f"DELETE FROM tc93 WHERE atc930={T93} OR atc900 IN {TCS}",
        f"DELETE FROM tc90 WHERE atc900 IN {TCS} OR atb930={UNIT} OR aac001 IN {PCS}",
        f"DELETE FROM ac01 WHERE aac001 IN {PCS}",
        f"DELETE FROM aa03 WHERE aaa030={AA03H}",
        f"DELETE FROM ab01 WHERE aab001={UNIT}",
        f"DELETE FROM tb93 WHERE atb930={UNIT}",
        f"DELETE FROM tb90 WHERE atb900={TB95}",
    ]:
        try:
            pg1(sql)
        except Exception as e:
            print("cleanup:", str(e)[:100])

# ---------- 导入通道助手(e2e_import_sys 同法·该脚本无 main guard 不可 import) ----------
def _get_tpl(iid):
    return urllib.request.urlopen(f"{NEW}/import/sys/{iid}/template", timeout=60).read()

def _fill_tpl(tpl, head, values):
    """按列头中文定位填一行数据(head+1 行), 返回新 xlsx 字节。"""
    import openpyxl as ox
    wb = ox.load_workbook(io.BytesIO(tpl))
    ws = wb["Sheet0"]
    headers = {}
    for c in range(1, ws.max_column + 1):
        v = ws.cell(row=head, column=c).value
        if v:
            headers[str(v).strip()] = c
    missing = [k for k in values if k not in headers]
    if missing:
        raise AssertionError(f"模板缺列头: {missing}; 现有: {list(headers)}")
    for key, val in values.items():
        ws.cell(row=head + 1, column=headers[key], value=val)
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()

def _gen_idc(seq):
    b = "22018320990902" + f"{seq:03d}"   # 273 探针专段(与 e2e 1996 池/夹具 209901 段不撞)
    s = sum(int(b[i]) * _W[i] for i in range(17))
    return b + _CK[s % 11]

def _new_idc():
    s = 201
    while True:
        c = _gen_idc(s)
        if pg1(f"SELECT count(*) FROM ac01 WHERE aac002='{c}'") in ("0", "") and \
           pg1(f"SELECT count(*) FROM tc90 WHERE aac002='{c}'") in ("0", ""):
            return c
        s += 1
P_NEW = _new_idc()           # bp 新签路专用新人(模块级算定·cleanup/residue 引用)

# ---------- UI helpers ----------
def wait_idle(pg, cap=25):
    end = time.time() + cap
    while time.time() < end:
        if pg.locator("button.is-loading").count() == 0:
            pg.wait_for_timeout(300)
            if pg.locator("button.is-loading").count() == 0:
                return True
        pg.wait_for_timeout(200)
    return False

def kv_text(pg, nth=0):
    try:
        return pg.locator(".page .kv").nth(nth).inner_text()
    except Exception:
        return ""

def msg_text(pg):
    """ElMessage 残留文本(3s 生命周期·捕捉后立取)"""
    try:
        return " | ".join(pg.locator(".el-message").all_inner_texts())
    except Exception:
        return ""

def run():
    fixtures()
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        pg = b.new_context(viewport={"width": 1780, "height": 1150}).new_page()
        def on_resp(r):
            if r.status >= 500:
                out["wire500"] += 1
        pg.on("response", on_resp)
        proclog = {}
        from urllib.parse import unquote
        def hook_procs():
            def h(r):
                try:
                    u = r.url
                    if "/proc/" in u and r.request.method == "POST":
                        proclog[unquote(u.rsplit("/", 1)[1])] = r.json()
                    elif "/wb/" in u and r.request.method == "POST":
                        proclog["wb:" + unquote(u.rsplit("/", 1)[1])] = r.json()
                except Exception:
                    pass
            pg.on("response", h)
        def _pgq(sql):
            r = subprocess.run(["psql","-h","localhost","-U","rcpq","-d","rainbow_rcpq","-tAc",sql],
                capture_output=True,text=True,env={"PGPASSWORD":"rcpq_dev","PATH":"/usr/bin:/bin"})
            if r.returncode != 0:
                raise RuntimeError("PG FAIL: " + r.stderr[:300])
            return (r.stdout or "").strip()
        def dump_after(tag, table, where, order=None):
            q = f"SELECT * FROM {table} WHERE {where}" + (f" ORDER BY {order}" if order else "") + " LIMIT 1"
            s = _pgq(f"SELECT row_to_json(t)::text FROM ({q}) t")
            AFTER[tag] = json.loads(s) if s else None
        AFTER = {}
        # AFTER 引用提前绑定(hook 闭包)
        hook_procs()

        # ===== s0 健康面 =====
        for tab in FAMILIES:
            pg.goto(NEW + f"/?tab={tab}", wait_until="networkidle", timeout=60000)
            pg.wait_for_timeout(1500)
            n = pg.locator(".page").count()
            step(f"s0.init_{tab}", n > 0, {"page": tab, "pages": n})

        # ===== s1 calc(P_H 合同只读试算) =====
        if "calc" in FAMILIES:
            pg.goto(NEW + "/?tab=calc", wait_until="networkidle", timeout=60000); pg.wait_for_timeout(1500)
            cp = pg.locator(".page").first
            cp.locator(".el-form-item", has_text="合同号").locator("input").first.fill(str(TC_H))
            cp.locator("input[placeholder='202611']").first.fill(YM)
            cp.locator("button", has_text="计算").first.click()
            wait_idle(pg); pg.wait_for_timeout(600)
            j = proclog.get("PKG_人才派遣公共.PRC_计算险金") or {}
            body_keys = ["aaa301","atb90s_dw","bba001","baa001","caa001"]
            ok = j.get("appCode") == 1 and all(k in j for k in body_keys) and j.get("aaa301") is not None
            step("s1.calc_run", ok, {"appCode": j.get("appCode"),
                 "aaa301": j.get("aaa301"), "atb90s_dw": j.get("atb90s_dw"),
                 "keys": len([k for k in j if k not in ("appCode","errMsg")])})
            # 必填校验拦态(清空合同号点计算=warning「填合同号 ATC900」calc.js:8·不调过程)
            cp.locator(".el-form-item", has_text="合同号").locator("input").first.fill("")
            cp.locator("button", has_text="计算").first.click(); pg.wait_for_timeout(400)
            step("s1.calc_guard", "填合同号" in msg_text(pg), {"msg": msg_text(pg)[:80]})

        # ===== s2 insure×4(P_W) =====
        if "insure" in FAMILIES:
            pg.goto(NEW + "/?tab=insure", wait_until="networkidle", timeout=60000); pg.wait_for_timeout(1500)
            ip = pg.locator(".page").first
            ip.locator("input").first.fill(IDC_W)
            ip.locator("button", has_text="搜索合同").first.click()
            wait_idle(pg); pg.wait_for_timeout(500)
            row = ip.locator(".el-table__row", has_text=str(TC_W)).first
            row.click(); pg.wait_for_timeout(400)
            step("s2.pick", "选中" in ip.inner_text(),
                 {"picked": f"合同 {TC_W}"})
            # s2a bushou→TC08 三段(社保 AAA000='1'·医保省支本例市属无·公积金 '3')
            ip.locator(".el-form-item", has_text="补收年月").locator("input").first.fill(YM)
            ip.locator("button", has_text="生成补收基数").first.click()
            wait_idle(pg); pg.wait_for_timeout(500)
            t08 = _pgq(f"SELECT coalesce(string_agg(aaa000||':'||aae000||':'||ksny||'-'||jsny,',' ORDER BY atc080),'-') FROM tc08 WHERE atc900={TC_W}")
            j = proclog.get("PKG_人才派遣公共.PRC_保险补收基数_个人") or {}
            step("s2a.bushou", j.get("appCode") == 1 and t08.count(":") >= 4
                 and "1:2025" in t08 and "3:2025" in t08,
                 {"appCode": j.get("appCode"), "generated": j.get("generated"), "tc08": t08})
            dump_after("s2a_tc08", "tc08", f"atc900={TC_W} AND aaa000='1'")
            # s2b biangeng(未停保态·状态列'0'放行)→旧合同'5'+跨险种列'0'→'4'+新合同发号
            ip.locator(".el-form-item", has_text="变更线").locator(".el-radio-button", has_text="社保").first.click()
            pg.wait_for_timeout(300)
            sel = ip.locator(".el-form-item", has_text="新参保地").locator(".el-select")
            sel.click(); pg.wait_for_timeout(700)
            # 仅 2 属地·免过滤直点(/wb/districts 实测 2 行)
            # Element Plus popper teleport 到 body——dropdown 项必须 pg 级 scope(.page 级永空=teleport 课)
            pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").filter(has_text="229900").last.click()
            pg.wait_for_timeout(400)
            ip.locator("button", has_text="变更参保地").first.click()
            wait_idle(pg); pg.wait_for_timeout(600)
            old_r = _pgq(f"SELECT coalesce(atb90r,'-')||'/'||coalesce(atc90pa,'-')||'/'||coalesce(atc90w,'-')||'/'||coalesce(aae003::text,'-') FROM tc90 WHERE atc900={TC_W}")
            new_tc = _pgq(f"SELECT coalesce(max(atc900),0) FROM tc90 WHERE aac001={P_W} AND atc900<>{TC_W}")
            new_ok = int(new_tc) > 10000000
            new_r = _pgq(f"SELECT coalesce(atb90r,'-')||'/'||coalesce(aaa100,'-')||'/'||coalesce(atc90p::text,'NULL')||'/'||coalesce(aaa110,'-') FROM tc90 WHERE atc900={new_tc}") if new_ok else "-"
            # xz=1 旧合同: atb90r='5'+跨险种 atc90pa/atc90w '0'→'4'(atc90p 原值不动)+aae003=当月;
            # 新合同: aaa100=DS+atc90p=NULL, aaa110 不动(Jishu6Cases.kt:288-343 实文)
            step("s2b.biangeng", old_r == f"5/4/4/{YM}" and new_ok
                 and new_r.split("/")[0] == "3" and new_r.split("/")[1] == DS
                 and new_r.split("/")[2] == "NULL",
                 {"old": old_r, "new_tc": new_tc, "new_row": new_r})
            TC_N = int(new_tc) if new_ok else TC_W
            # 重搜并点新合同行(rp.cur 已 stale)
            ip.locator("input").first.fill(IDC_W)
            ip.locator("button", has_text="搜索合同").first.click()
            wait_idle(pg); pg.wait_for_timeout(600)
            ip.locator(".el-table__row", has_text=str(TC_N)).first.click(); pg.wait_for_timeout(400)
            # s2c sbStop(新合同·ym=上月合法 yyyymm)
            ym_prev = f"{_y - (_m == 1)}{((_m - 1) or 12):02d}"
            ip.locator(".el-form-item", has_text="社保停保年月").locator("input").first.fill(ym_prev)
            ip.locator("button", has_text="社保退休停保").first.click()
            wait_idle(pg); pg.wait_for_timeout(500)
            v = _pgq(f"SELECT coalesce(atc90p,'-')||'/'||coalesce(aaa204::text,'-')||'/'||coalesce(aaa209::text,'-') FROM tc90 WHERE atc900={TC_N}")
            step("s2c.sbstop", v == f"1/{ym_prev}/{ym_prev}", {"tc90": v, "tc_n": TC_N})
            # s2d ybStop(新合同·市支→atc90pa='1'+aac008 追加 80)
            ip.locator(".el-form-item", has_text="医保停保年月").locator("input").first.fill(ym_prev)
            ip.locator("button", has_text="医保退休停保").first.click()
            wait_idle(pg); pg.wait_for_timeout(500)
            v = _pgq(f"SELECT coalesce(atc90pa,'-')||'/'||coalesce(aaa604::text,'-')||'/'||coalesce(aac008,'-') FROM tc90 WHERE atc900={TC_N}")
            step("s2d.ybstop", v.startswith("1/") and v.endswith("80") and ",80" in v or v.split("/")[2] == "80",
                 {"tc90": v, "tc_n": TC_N})
            dump_after("s2d_tc90n", "tc90", f"atc900={TC_N}")

        # ===== s3 yy×6(P_T·tc90_yy 状态机全四 flag+ybSync) =====
        if "yy" in FAMILIES:
            pg.goto(NEW + "/?tab=yy", wait_until="networkidle", timeout=60000); pg.wait_for_timeout(2000)
            yp = pg.locator(".page").first
            yp.locator("button", has_text="查询").first.click()   # 防御性: 默认过滤 backsign=0&cbsign=2 与夹具一致
            wait_idle(pg); pg.wait_for_timeout(700)
            def yy_pick(bs, ins):
                # deal 后 load() 重灌行集→行被默认过滤剔除→current-change(null)→detail 面板卸载
                # (yy.js:125 v-if="rp.detail")——须按行新态改过滤下拉重查再点行还原面板
                def set_f(label, text):
                    fld = yp.locator(".el-form-item", has_text=label).first.locator(".el-select")
                    fld.click(); pg.wait_for_timeout(350)
                    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").filter(has_text=text).last.click()
                    pg.wait_for_timeout(250)
                set_f("反馈", bs); set_f("转入", ins)
                yp.locator("button", has_text="查询").first.click()
                wait_idle(pg); pg.wait_for_timeout(600)
                yp.locator(".el-table__row", has_text="273探针丙").first.click(); pg.wait_for_timeout(400)
            yp.locator(".el-table__row", has_text="273探针丙").first.click(); pg.wait_for_timeout(500)
            # s3a deal1 反馈(backsign 0→1+safesign'2'+市→tc9w1.abp017='1')
            yp.locator("button", has_text="反馈").first.click()
            wait_idle(pg); pg.wait_for_timeout(500)
            v = _pgq(f"SELECT coalesce(backsign,'-')||'/'||coalesce(insign,'-') FROM tc90_yy WHERE tc90yyid={YYID}")
            v17 = _pgq(f"SELECT coalesce(abp017,'-') FROM tc9w1 WHERE atc9w0=20991601")
            step("s3a.deal1", v.startswith("1/") and v17 == "1", {"yy": v, "abp017": v17})
            # s3b deal3 转入(insign 0→1+safesign'2'→abp016='0'+市支不清 atc90pa)
            yy_pick("已反馈", "未转入")
            yp.locator("button", has_text="转入").first.click()
            wait_idle(pg); pg.wait_for_timeout(500)
            v = _pgq(f"SELECT coalesce(insign,'-') FROM tc90_yy WHERE tc90yyid={YYID}")
            v16 = _pgq(f"SELECT coalesce(abp016,'-') FROM tc9w1 WHERE atc9w0=20991601")
            step("s3b.deal3", v == "1" and v16 == "0", {"insign": v, "abp016": v16})
            # s3c deal4 取消转入(cbsign='2' 前置→fixture 已备·insign 1→0+abp016='2'+atc90pa='2' 无条件)
            yy_pick("已反馈", "已转入")
            yp.locator("button", has_text="取消转入").first.click()
            wait_idle(pg); pg.wait_for_timeout(500)
            v = _pgq(f"SELECT coalesce(insign,'-') FROM tc90_yy WHERE tc90yyid={YYID}")
            v16 = _pgq(f"SELECT coalesce(abp016,'-') FROM tc9w1 WHERE atc9w0=20991601")
            vpa = _pgq(f"SELECT coalesce(atc90pa,'-') FROM tc90 WHERE atc900={TC_T}")
            step("s3c.deal4", v == "0" and v16 == "2" and vpa == "2", {"insign": v, "abp016": v16, "atc90pa": vpa})
            # s3d deal2 取消反馈(backsign 1→0·insign 已回 0 不拒)
            yy_pick("已反馈", "未转入")
            yp.locator("button", has_text="取消反馈").first.click()
            wait_idle(pg); pg.wait_for_timeout(500)
            v = _pgq(f"SELECT coalesce(backsign,'-') FROM tc90_yy WHERE tc90yyid={YYID}")
            step("s3d.deal2", v == "0", {"backsign": v})
            # s3e ybSync(abp016='0' 支: insign='1'+tc90.atc90pa→NULL)
            pg1(f"UPDATE tc9w1 SET abp016='0' WHERE atc9w0=20991601")
            yp.locator(".el-form-item", has_text="年月").locator("input").first.fill(YM)
            # EP 新版 select placeholder 在 span 上——点 wrapper(官方点击目标)后 keyboard.type 进聚焦的 filterable input
            a30w = yp.locator(".el-form-item", has_text="户头").first.locator(".el-select__wrapper").first
            a30w.click(); pg.wait_for_timeout(500)
            pg.keyboard.type("273探针"); pg.wait_for_timeout(800)
            pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").filter(has_text="273探针户头").last.click()
            pg.wait_for_timeout(300)
            yp.locator("button", has_text="执行同步").first.click()
            wait_idle(pg); pg.wait_for_timeout(600)
            j = proclog.get("PKG_保险人员增减.PRC_医保异议同步") or {}
            vi = _pgq(f"SELECT coalesce(insign,'-') FROM tc90_yy WHERE tc90yyid={YYID}")
            vpa = _pgq(f"SELECT coalesce(atc90pa::text,'NULL') FROM tc90 WHERE atc900={TC_T}")
            step("s3e.ybsync", j.get("appCode") == 1 and vi == "1" and vpa == "NULL",
                 {"appCode": j.get("appCode"), "insign": vi, "atc90pa": vpa})
            # load 内嵌离职同步=wire 面断言(调用发生+守卫不翻: atb90r='3'→cbsign 不动, 夹具恒 '2')
            vcb = _pgq(f"SELECT coalesce(cbsign,'-') FROM tc90_yy WHERE tc90yyid={YYID}")
            step("s3f.load_sync_wire", "PKG_保险人员增减.PRC_异议离职同步" in proclog and vcb == "2",
                 {"called": "PKG_保险人员增减.PRC_异议离职同步" in proclog, "cbsign": vcb})
            dump_after("s3_tc90yy", "tc90_yy", f"tc90yyid={YYID}")

        # ===== s4 change×2(P_I) =====
        if "change" in FAMILIES:
            pg.goto(NEW + "/?tab=change", wait_until="networkidle", timeout=60000); pg.wait_for_timeout(1500)
            cg = pg.locator(".page").first
            # s4a renew(身份证+姓名+新合同期→一键校验+提交)
            rf = cg.locator(".el-form-item", has_text="身份证").first
            rf.locator("input").first.fill(IDC_I)
            cg.locator(".el-form-item", has_text="姓名").first.locator("input").first.fill("273探针丁")
            panes = cg.locator(".el-tab-pane, [id^=pane-]")
            # 续签表单: 合同开始 placeholder 2028-12-01, 合同结束 placeholder 2030-12-01(change.js:75/:79)
            # EP date-picker typed-text 须 Enter 提交(W6 先例 :409·flaky 课)
            cg.locator("input[placeholder='2028-12-01']").first.fill(M1); pg.keyboard.press("Enter")
            cg.locator("input[placeholder='2030-12-01']").first.fill(Y1); pg.keyboard.press("Enter")
            cg.locator("button", has_text="校验+提交").first.click()
            wait_idle(pg, cap=40); pg.wait_for_timeout(800)
            qdls = _pgq(f"SELECT count(*) FROM tc90_qdls WHERE atc900={TC_I}")
            v = _pgq(f"SELECT coalesce(atc90f,'-')||'/'||coalesce(to_char(atc90d,'YYYY-MM-DD'),'-') FROM tc90 WHERE atc900={TC_I}")
            # atb90r='2'=续签提交后进审核流程(为 s4b 换人依据)
            step("s4a.renew", int(qdls) >= 1 and v.startswith("2/") and Y1 in v,
                 {"qdls": qdls, "tc90": v, "renew_batch": bool(proclog.get("wb:renew-batch"))})
            dump_after("s4a_tc90qdls", "tc90_qdls", f"atc900={TC_I}")
            # s4b term(终止表单: 身份证+姓名+终止日期+费用结束年月 yyyymm)
            # 用 P_T 合同(TC_T): 终止校验拒「该人员存在审核流程中合同」(atb90r NOT IN 3/5 且 aae00p∈1/3/4,
            # TdbpImportCases.kt:1009-1012 实文)——s4a 续签提交后 P_I 合同 atb90r='2' 进审核流, 同人不能再终止;
            # yy 腿(s3)只动 atc90pa/insign 不动 atb90r → P_T 仍 '3' 合法
            tbox = cg.locator("input[placeholder='2028-12-31']")
            tf = cg.locator(".el-form-item", has_text="身份证").nth(1)
            tf.locator("input").first.fill(IDC_T)
            cg.locator(".el-form-item", has_text="姓名").nth(1).locator("input").first.fill("273探针丙")
            tbox.first.fill(Y1); pg.keyboard.press("Enter")
            # type=month 的解析用显示格式 YYYY-MM(非 value-format YYYYMM)——typed "202701" 解析失败=flaky 课
            cg.locator("input[placeholder='202812']").first.fill(f"{NM[:4]}-{NM[4:]}"); pg.keyboard.press("Enter")
            cg.locator("button", has_text="校验+提交").nth(1).click()
            wait_idle(pg, cap=40); pg.wait_for_timeout(800)
            # 诊断: 本人批次行实值 + UI log 分支文本(termRun 四分支精确匹配)
            diag = _pgq(f"SELECT coalesce(ace10a,'-')||'/'||coalesce(ace10b,'-')||'/'||coalesce(atc90i::text,'-')||'/'||coalesce(aae003::text,'-')||'/'||coalesce(atc90av::text,'-') FROM tc90_bp1 WHERE aac002='{IDC_T}' ORDER BY id DESC LIMIT 1")
            log_txt = cg.inner_text()
            branches = [ln.strip() for ln in log_txt.splitlines()
                        if any(t in ln for t in ("拒绝行", "没有符合条件", "错误:", "终止已提交", "续签完成"))]
            v = _pgq(f"SELECT coalesce(atb90r,'-')||'/'||coalesce(atc90av::text,'-')||'/'||coalesce(aae003::text,'-') FROM tc90 WHERE atc900={TC_T}")
            b91 = _pgq(f"SELECT count(*) FROM tb91 WHERE atb91z={TC_T} AND atb911='23'")
            step("s4b.term", int(b91) >= 1 and v.split("/")[0] in ("5", "2"),
                 {"tc90": v, "tb91_23": b91, "bp1": diag, "branch": (" | ".join(branches))[:160],
                  "term_batch": bool(proclog.get("wb:terminate-batch"))})
            dump_after("s4b_tc90term", "tc90", f"atc900={TC_T}")

        # ===== s5 social exportXls(下载面) =====
        if "social" in FAMILIES:
            pg.goto(NEW + "/?tab=social", wait_until="networkidle", timeout=60000); pg.wait_for_timeout(1500)
            sp = pg.locator(".page").first
            # 前置门: 空行集拒导「先报盘查询，再报盘导出」(social.js:36)——先查询再导出
            sp.locator("button", has_text="报盘查询").first.click()
            wait_idle(pg); pg.wait_for_timeout(800)
            with pg.expect_download(timeout=30000) as dl:
                sp.locator("button", has_text="报盘导出").first.click()
            d = dl.value
            path = d.path()
            sz = os.path.getsize(path) if path else 0
            step("s5.social_export", sz > 100, {"file": d.suggested_filename, "bytes": sz})

        # ===== s6 imports×4(P_H 三路匹配 + P_NEW 新签·一键流 UI) =====
        if "imports" in FAMILIES:
            import openpyxl as ox
            pg.goto(NEW + "/?tab=imports", wait_until="networkidle", timeout=60000); pg.wait_for_timeout(2000)
            ip = pg.locator(".page").first
            # 结算单元一选三联: onSettleChange 自动置 atb900=TB95+aab001=UNIT(imports.js:70-76)
            ip.locator(".el-form-item", has_text="结算单元").first.locator(".el-select__wrapper").first.click()
            pg.wait_for_timeout(500)
            pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").filter(has_text=str(UNIT)).last.click()
            pg.wait_for_timeout(400)
            step("s6.base", "273探针单元" in ip.inner_text(), {"unit": UNIT})
            Y2 = f"{TODAY.year + 2}-12-31"
            def imp_wait_log(tabkey, token="校验完成"):
                for _ in range(90):
                    t = ip.inner_text()
                    if token in t:
                        return True, t
                    pg.wait_for_timeout(500)
                return False, ip.inner_text()
            def imp_commit(tabkey):
                pane = ip.locator(".el-tab-pane:visible")
                pane.locator("button", has_text="提交").first.click()
                pg.wait_for_timeout(600)
                bx = pg.locator(".el-message-box:visible")
                if bx.count():
                    bx.locator("button", has_text="确定").first.click()
                wait_idle(pg, cap=40); pg.wait_for_timeout(700)
            def imp_route(tabkey, iid, head, values, fname):
                data = _fill_tpl(_get_tpl(iid), head, values)
                path = f"{W}/tmp_{fname}.xlsx"
                open(path, "wb").write(data)
                ip.locator(f"#file_{tabkey}").set_input_files(path)
                ok, logt = imp_wait_log(tabkey)
                os.remove(path)
                return ok, logt
            # --- bp 新签(P_NEW·60 列 impnew·UI 只透传 4 参) ---
            ip.locator(".el-tabs__item", has_text="新签导入").first.click(); pg.wait_for_timeout(400)
            ok, logt = imp_route("bp", "tc90_impnew", 4, {
                "姓名": "273探针戊", "身份证号码": P_NEW, "民族": "01-汉族", "文化程度": "11-研究生",
                "联系地址": "273探针地址", "证件有效期": "2035-12-31", "个人身份": "91-其他人员",
                "员工号": "IMPE01", "户口性质": "10-城镇失业", "是否存在职业病危害": "0-否",
                "招工性质": "1-城镇新增", "用工性质": "1-派遣", "联系电话": "13900000005",
                "部门": "导入测试部", "档案号": "A001", "用工方式": "1-全职", "协议首签日期": M1,
                "合同类别": "1-固定期限", "合同开始日期": M1, "合同终止日期": Y2, "工资": 6800,
                "工时制度": "1-标准工时", "岗位": "导入测试岗", "是否签订退休三方协议": "0-否",
                "费用开始年月": NM, "是否个人社保单位承担": "0",
                "单位服务费月标准（元/人）": 150, "个人承担服务费月标准（元/人）": 0,
                "是否参加工会": "1-未参加工会",   # ATC90ZB 字典 1=未参加工会(aa10 实查·"0" 不在册)
                "是否参加养老保险": "1-是", "社保参保属地（代码）": f"{D}-吉林省长春市",
                "社保参保年月": NM, "养老缴费基数": 6800,
            }, "impnew")
            j = proclog.get("PKG_派遣批量导入.PRC_员工导入校验") or {}
            logbp = next((ln for ln in (logt or "").splitlines() if ("导入" in ln or "校验" in ln)), "-")
            step("s6.bp_upload_check", ok and j.get("appCode") == 1, {"check": j.get("appCode"), "log": logbp[:160]})
            imp_commit("bp")
            jc = proclog.get("PKG_派遣批量导入.PRC_员工导入提交") or {}
            ac = _pgq(f"SELECT count(*) FROM ac01 WHERE aac002='{P_NEW}'")
            r90 = _pgq(f"SELECT coalesce(atb90r,'-') FROM tc90 WHERE aac002='{P_NEW}' ORDER BY atc900 DESC LIMIT 1")
            b20 = _pgq(f"SELECT count(*) FROM tb91 WHERE atb911='20' AND atb91z IN (SELECT atc900 FROM tc90 WHERE aac002='{P_NEW}')")
            stbp = _pgq(f"SELECT coalesce(string_agg(ace10a,',' ORDER BY id),'-')||' r='||coalesce(max(left(ace10b,60)),'-') FROM tc90_bp WHERE aac002='{P_NEW}'")
            step("s6.bp_commit", jc.get("appCode") == 1 and ac == "1" and r90 == "2" and b20 == "1",
                 {"commit": jc.get("appCode"), "ac01": ac, "atb90r": r90, "tb91_20": b20,
                  "batch": stbp, "msg": msg_text(pg)[:100]})
            # --- bp2 更新(P_H·改电话+岗位) ---
            ip.locator(".el-tabs__item", has_text="更新导入").first.click(); pg.wait_for_timeout(400)
            ok, logt = imp_route("bp2", "tc90_bp2", 4, {
                "姓名": "273探针甲", "公民身份证号码": IDC_H, "联系电话": "13900000001", "岗位": "更新后岗位",
            }, "bp2")
            j = proclog.get("PKG_派遣批量导入.PRC_员工更新校验") or {}
            step("s6.bp2_check", ok and j.get("appCode") == 1, {"check": j.get("appCode")})
            imp_commit("bp2")
            jc = proclog.get("PKG_派遣批量导入.PRC_员工更新提交") or {}
            v = _pgq(f"SELECT coalesce(aae005,'-')||'/'||coalesce(atc908,'-') FROM tc90 WHERE atc900={TC_H}")
            step("s6.bp2_commit", jc.get("appCode") == 1 and v == "13900000001/更新后岗位",
                 {"commit": jc.get("appCode"), "tc90": v})
            # --- bp3 续签(P_H·9 列) ---
            ip.locator(".el-tabs__item", has_text="续签导入").first.click(); pg.wait_for_timeout(400)
            ok, logt = imp_route("bp3", "tc90_bp3", 4, {
                "姓名": "273探针甲", "公民身份证号码": IDC_H, "联系电话": "13900000001",
                "员工号": "IMPH01", "部门": "导入测试部", "岗位": "导入测试岗",
                "合同类别": "1-固定期限", "合同开始日期": M1, "合同终止日期": Y1,
            }, "bp3")
            j = proclog.get("PKG_派遣批量导入.PRC_员工续签校验") or {}
            step("s6.bp3_check", ok and j.get("appCode") == 1, {"check": j.get("appCode")})
            imp_commit("bp3")
            jc = proclog.get("PKG_派遣批量导入.PRC_员工续签提交") or {}
            v = _pgq(f"SELECT coalesce(atc90f,'-')||'/'||coalesce(to_char(atc90d,'YYYY-MM-DD'),'-') FROM tc90 WHERE atc900={TC_H}")
            qd = _pgq(f"SELECT count(*) FROM tc90_qdls WHERE atc900={TC_H}")
            step("s6.bp3_commit", jc.get("appCode") == 1 and v == f"2/{Y1}" and int(qd) >= 1,
                 {"commit": jc.get("appCode"), "tc90": v, "qdls": qd})
            # --- bp4 新增保险(P_H·上传+校验+提交) ---
            # ⭐真发现候查: 校验三属地列走 aa12(x,'00000000') 拼 20 位查 12 位 aa12 表(14165 行全 12 位
            # 实查)→任一属地填值恒「格式不正确」拒行; 填值带名称全形同理。旧侧语义=O 链回源
            # PRC_新增保险校验 user_source 定谳(铁律10)。S 侧取最小填值(不触三险种块)走通全链。
            ip.locator(".el-tabs__item", has_text="新增保险").first.click(); pg.wait_for_timeout(400)
            ok, logt = imp_route("bp4", "tc90_bp4", 4, {
                "姓名": "273探针甲", "公民身份证号码": IDC_H, "合同开始日期": M1,
            }, "bp4")
            j = proclog.get("PKG_派遣批量导入.PRC_新增保险校验") or {}
            st4 = _pgq(f"SELECT coalesce(string_agg(ace10a,',' ORDER BY id),'-') FROM tc90_bp4 WHERE aac002='{IDC_H}'")
            step("s6.bp4_check", ok and j.get("appCode") == 1 and st4 == "3",
                 {"check": j.get("appCode"), "ace10a": st4})
            imp_commit("bp4")
            jc = proclog.get("PKG_派遣批量导入.PRC_新增保险提交") or {}
            step("s6.bp4_commit", jc.get("appCode") == 1,
                 {"commit": jc.get("appCode"), "errMsg": str(jc.get("errMsg"))[:80]})
            dump_after("s6_tc90h", "tc90", f"atc900={TC_H}")

        # ===== s7 special×5(生育 tc04/意外 tc05/特殊 tc06/补退 tc07/补偿金 td04·一键流) =====
        # 值字典实测: ATC054「单位承担」/ATC061「07-社保个人原因增减」/ATC062「2-增员」/
        # ATD049「1-是」/ATD04C「1-通过工资表收取」(e2e_import_sys SPECIALS 已验证配方沿).
        # 三冻结门(tc9w.atc9w8/tc9w1.atc9w8/tc9u.atc9u8='3')当月全库零行实测→tc06 门不触发
        # (TdbpImportCases.kt:2146-2154 实文; tc9u 列名 atc9u8 非 atc9w8).
        if "special" in FAMILIES:
            pg.goto(NEW + "/?tab=special", wait_until="networkidle", timeout=60000); pg.wait_for_timeout(2000)
            sp = pg.locator(".page").first
            def sp_route(tabkey, iid, head, values, fname):
                data = _fill_tpl(_get_tpl(iid), head, values)
                path = f"{W}/tmp_{fname}.xlsx"
                open(path, "wb").write(data)
                sp.locator(f"#sfile_{tabkey}").set_input_files(path)
                ok = False; logt = ""
                for _ in range(90):
                    logt = sp.inner_text()
                    if "校验完成" in logt:      # check() 追加行(special.js:130)
                        ok = True; break
                    pg.wait_for_timeout(500)
                os.remove(path)
                return ok, logt
            def sp_commit():
                pane = sp.locator(".el-tab-pane:visible")
                pane.locator("button", has_text="提交").first.click()
                clicked = False                 # 确认框前有服务端实数门——轮询等框(700ms 单查曾空过)
                diag = {"msgs": [], "bx": -1, "logtail": ""}
                for _ in range(12):
                    pg.wait_for_timeout(500)
                    m = " | ".join(pg.locator(".el-message").all_inner_texts())
                    if m:
                        diag["msgs"].append(m)
                    diag["bx"] = pg.locator(".el-message-box").count()
                    bx = pg.locator(".el-message-box:visible")
                    if bx.count():
                        bx.locator("button", has_text="确定").first.click()
                        clicked = True
                        break
                wait_idle(pg, cap=40); pg.wait_for_timeout(700)
                try:
                    diag["logtail"] = pg.locator(".el-tab-pane:visible pre.log").first.inner_text()[-200:]
                except Exception:
                    pass
                sp_commit.diag = diag
                return clicked
            # --- tc04 生育补贴(P_H·医保编号 273YB995 主查 aae100='1'+(atb90r='3' OR atc90pa='0')
            #     :2287 实文; s6 bp3 后 atb90r='2' 但 atc90pa='0' 支仍命中) ---
            sp.locator(".el-tabs__item", has_text="生育补贴").first.click(); pg.wait_for_timeout(400)
            ok, logt = sp_route("tc04", "tc04_bp", 5, {
                "序号": 1, "医保个人编号": "273YB995", "姓名": "273探针甲",
                "费款所属期": NM, "待遇类别": "生育津贴", "日期": M1, "生育补助金": 5000,
            }, "tc04")
            j = proclog.get("PKG_派遣批量导入.PRC_生育补贴校验") or {}
            st4 = _pgq("SELECT coalesce(string_agg(ace10a,',' ORDER BY id),'-') FROM tc04_bp WHERE aaa005='273YB995'")
            step("s7.tc04_check", ok and j.get("appCode") == 1 and st4 == "3",
                 {"check": j.get("appCode"), "ace10a": st4, "log": (logt or "").splitlines()[-1][:100] if logt else ""})
            cf = sp_commit()
            jc = proclog.get("PKG_派遣批量导入.PRC_生育补贴提交") or {}
            v = _pgq(f"SELECT count(*) FROM tc04 WHERE atc900={TC_H} AND aae002={NM}")
            b4 = _pgq("SELECT coalesce(string_agg(ace10a,',' ORDER BY id),'-') FROM tc04_bp WHERE aaa005='273YB995'")
            step("s7.tc04_commit", jc.get("appCode") == 1 and int(v) >= 1 and b4 == "1",
                 {"commit": jc.get("appCode"), "tc04": v, "bp": b4, "confirm": cf, "diag": sp_commit.diag, "msg": msg_text(pg)[:80]})
            # --- tc05 意外险(P_T·tb93 名称+tc90 姓名/身份证(状态宽容 OR 支)+tb9b 保单号
            #     三键 :2611-2623 实文; tc93 已结算门 aae214='1' 夹具 '0' 不触发) ---
            sp.locator(".el-tabs__item", has_text="意外险").first.click(); pg.wait_for_timeout(400)
            ok, logt = sp_route("tc05", "tc05_bp", 1, {
                "结算单元名称": "273探针单元", "保险合同号码": "273POLY01",
                "姓名": "273探针丙", "公民身份号码": IDC_T,
                "意外险开始日期": M1, "意外险结束日期": Y1, "意外险额度": 500000,
                "费用承担方式": "1-单位承担",   # ATC054 全形(裸名「单位承担」缺码前缀恒拒=真发现: e2e SPECIALS 该值 ace10a='2' 其断言面未覆盖)
                "费用结算年月": NM,
            }, "tc05")
            j = proclog.get("PKG_派遣批量导入.PRC_意外险导入校验") or {}
            st5 = _pgq("SELECT coalesce(string_agg(ace10a,',' ORDER BY id),'-') FROM tc05_bp WHERE atb9b1='273POLY01'")
            step("s7.tc05_check", ok and j.get("appCode") == 1 and st5 == "3",
                 {"check": j.get("appCode"), "ace10a": st5, "log": (logt or "").splitlines()[-1][:100] if logt else ""})
            cf = sp_commit()
            jc = proclog.get("PKG_派遣批量导入.PRC_意外险导入提交") or {}
            v = _pgq(f"SELECT count(*) FROM tc05 WHERE atc900={TC_T}")
            b5 = _pgq("SELECT coalesce(string_agg(ace10a,',' ORDER BY id),'-') FROM tc05_bp WHERE atb9b1='273POLY01'")
            step("s7.tc05_commit", jc.get("appCode") == 1 and int(v) >= 1 and b5 == "1",
                 {"commit": jc.get("appCode"), "tc05": v, "bp": b5, "confirm": cf, "diag": sp_commit.diag, "msg": msg_text(pg)[:80]})
            # --- tc06 特殊情况(P_W·ac01(aac002+aac003) 匹配+ATC061 必填+≥1 险种异动
            #     :2166-2216 实文; 异动年月=UI 默认当月) ---
            sp.locator(".el-tabs__item", has_text="特殊情况").first.click(); pg.wait_for_timeout(400)
            pane = sp.locator(".el-tab-pane:visible")
            pane.locator(".el-form-item", has_text="异动年月").locator("input").first.fill(YM)
            ok, logt = sp_route("tc06", "tc06_bp", 1, {
                "姓名": "273探针乙", "身份证号码": IDC_W,
                "异动原因": "07-社保个人原因增减", "养老异动情况": "2-增员",
                "养老异动截止年月": YM, "调整后养老缴费基数": 6800,
            }, "tc06")
            j = proclog.get("PKG_派遣批量导入.PRC_特殊情况导入校验") or {}
            st6 = _pgq("SELECT coalesce(string_agg(ace10a,',' ORDER BY id),'-') FROM tc06_bp WHERE aac002='" + IDC_W + "'")
            step("s7.tc06_check", ok and j.get("appCode") == 1 and st6 == "3",
                 {"check": j.get("appCode"), "ace10a": st6, "log": (logt or "").splitlines()[-1][:100] if logt else ""})
            cf = sp_commit()
            jc = proclog.get("PKG_派遣批量导入.PRC_特殊情况导入提交") or {}
            v = _pgq(f"SELECT count(*) FROM tc06 WHERE aac001={P_W} AND aae002={YM}")
            b6 = _pgq("SELECT coalesce(string_agg(ace10a,',' ORDER BY id),'-') FROM tc06_bp WHERE aac002='" + IDC_W + "'")
            step("s7.tc06_commit", jc.get("appCode") == 1 and int(v) >= 1 and b6 == "1",
                 {"commit": jc.get("appCode"), "tc06": v, "bp": b6, "confirm": cf, "diag": sp_commit.diag, "msg": msg_text(pg)[:80]})
            # --- tc07 个人补退(P_I·结算单元透传 atb930 匹配合同 :2392-2395 实文(FB-002);
            #     提交走 V_TC90_TB90_TB93 视图 INSERT tc07 datasource='10') ---
            sp.locator(".el-tabs__item", has_text="个人补退").first.click(); pg.wait_for_timeout(400)
            pane = sp.locator(".el-tab-pane:visible")
            pane.locator(".el-form-item", has_text="补退年月").locator("input").first.fill(YM)
            pane.locator(".el-form-item", has_text="结算单元").locator(".el-select__wrapper").first.click()
            pg.wait_for_timeout(500)
            pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").filter(has_text=str(UNIT)).last.click()
            pg.wait_for_timeout(300)
            ok, logt = sp_route("tc07", "tc07_bp", 1, {
                "姓名": "273探针丁", "公民身份号码": IDC_I,
                "单位险金合计": 100, "个人险金合计": 50,
            }, "tc07")
            j = proclog.get("PKG_派遣批量导入.PRC_保险补贴导入校验") or {}
            st7 = _pgq("SELECT coalesce(string_agg(ace10a,',' ORDER BY id),'-') FROM tc07_bp WHERE aac002='" + IDC_I + "'")
            step("s7.tc07_check", ok and j.get("appCode") == 1 and st7 == "3",
                 {"check": j.get("appCode"), "ace10a": st7, "log": (logt or "").splitlines()[-1][:100] if logt else ""})
            cf = sp_commit()
            jc = proclog.get("PKG_派遣批量导入.PRC_保险补贴导入提交") or {}
            v = _pgq(f"SELECT count(*) FROM tc07 WHERE atc900={TC_I} AND datasource='10' AND aae002={YM}")
            b7 = _pgq(f"SELECT coalesce(string_agg(ace10a,',' ORDER BY id),'-') FROM tc07_bp WHERE aac002='{IDC_I}'")
            step("s7.tc07_commit", jc.get("appCode") == 1 and int(v) >= 1 and b7 == "1",
                 {"commit": jc.get("appCode"), "tc07": v, "bp": b7, "confirm": cf, "diag": sp_commit.diag, "msg": msg_text(pg)[:80]})
            # --- td04 补偿金(P_I·tc90 atb930 透传匹配 :2049-2051+ATD049/ATD04C 字典必填
            #     :2055-2061+合计中文大写回写 F_PARSE_MONEY; 结算单元承 tc07 已选 st.atb930) ---
            sp.locator(".el-tabs__item", has_text="补偿金").first.click(); pg.wait_for_timeout(400)
            ok, logt = sp_route("td04", "td04_bp", 1, {
                "姓名": "273探针丁", "身份证号码": IDC_I,
                "单位是否提前通知": "1-是", "近12个月收入": 6800, "平均月收入": 6800,
                "补偿月数": 2, "待通知金": 6800, "经济补偿金合计": 20400,
                "收取方式": "1-通过工资表收取", "费用结算年月": NM,
            }, "td04")
            j = proclog.get("PKG_派遣批量导入.PRC_补偿金导入校验") or {}
            std = _pgq("SELECT coalesce(string_agg(ace10a,',' ORDER BY id),'-') FROM td04_bp WHERE aac002='" + IDC_I + "'")
            step("s7.td04_check", ok and j.get("appCode") == 1 and std == "3",
                 {"check": j.get("appCode"), "ace10a": std, "log": (logt or "").splitlines()[-1][:100] if logt else ""})
            cf = sp_commit()
            jc = proclog.get("PKG_派遣批量导入.PRC_补偿金导入提交") or {}
            v = _pgq(f"SELECT count(*) FROM td04 WHERE atc900={TC_I} AND aae002={NM}")
            bd = _pgq(f"SELECT coalesce(string_agg(ace10a,',' ORDER BY id),'-') FROM td04_bp WHERE aac002='{IDC_I}'")
            step("s7.td04_commit", jc.get("appCode") == 1 and int(v) >= 1 and bd == "1",
                 {"commit": jc.get("appCode"), "td04": v, "bp": bd, "confirm": cf, "diag": sp_commit.diag, "msg": msg_text(pg)[:80]})
            dump_after("s7_tc04", "tc04", f"atc900={TC_H}")
            dump_after("s7_tc05", "tc05", f"atc900={TC_T}")
            dump_after("s7_tc06", "tc06", f"aac001={P_W}")
            dump_after("s7_tc07", "tc07", f"atc900={TC_I} AND datasource='10'")
            dump_after("s7_td04", "td04", f"atc900={TC_I}")

        # ===== s8 money(工行单笔+三银行 Excel+发票+认领四键+删除双键) =====
        # 实锚: 银行提交落 TB97 aab004=户名(TdbpImportCases.kt:1900 nameCol→aab004)+atb971=amt/
        # atb972=0/atc900=-1 哨兵/atb976='1'/dstatus='1'; 发票落 atb99y=抬头/dstatus='0'(:2014);
        # 认领守卫 atb972>0 拦(WorkbenchController.kt:441)/发票删守卫 dstatus='1' 拦(:389)。
        # 清场=户名/抬头探针串(有界)。金额 input-number 须 Tab 触发 change(否则 v-model 空转)。
        if "money" in FAMILIES:
            pg.goto(NEW + "/?tab=money", wait_until="networkidle", timeout=60000); pg.wait_for_timeout(2000)
            mp = pg.locator(".page").first
            def money_wait(token):
                for _ in range(60):
                    t = mp.inner_text()
                    if token in t:
                        return True, t
                    pg.wait_for_timeout(500)
                return False, mp.inner_text()
            def money_box(tokentitle=None):
                for _ in range(12):
                    pg.wait_for_timeout(500)
                    bx = pg.locator(".el-message-box:visible")
                    if bx.count():
                        if tokentitle and tokentitle not in bx.first.inner_text():
                            return None
                        return bx.first
                return None
            # --- s8a 工行单笔(日期 date-picker YYYY-MM-DD+户名+金额 Tab 触发 change) ---
            mp.locator(".el-form-item", has_text="到账日期").locator("input").first.fill(M1)
            pg.keyboard.press("Enter")
            mp.locator(".el-form-item", has_text="对方户名").locator("input").first.fill("273探针到账单笔")
            mp.locator(".el-form-item", has_text="金额").locator("input").first.fill("3000")
            pg.keyboard.press("Tab")
            mp.locator("button", has_text="导入 TB97").first.click()
            ok, logt = money_wait("到账已导入")
            j1 = proclog.get("PKG_派遣批量导入.PRC_工行到账导入校验") or {}
            j2 = proclog.get("PKG_派遣批量导入.PRC_工行到账导入提交") or {}
            v = _pgq("SELECT count(*)||'/'||coalesce(max(atb973),0)||'/'||coalesce(max(atc900),0)||'/'||coalesce(max(atb976),'-')||'/'||coalesce(max(dstatus),'-') FROM tb97 WHERE aab004='273探针到账单笔'")
            A970A = _pgq("SELECT coalesce(max(atb970),0) FROM tb97 WHERE aab004='273探针到账单笔'")
            step("s8a.arrive_single", ok and j1.get("appCode") == 1 and j2.get("appCode") == 1
                 and v == "1/3000.00/-1/1/1", {"check": j1.get("appCode"), "commit": j2.get("appCode"),
                 "tb97": v, "atb970": A970A, "log": (logt or "").splitlines()[-1][:80] if logt else ""})
            # --- s8b 三银行 Excel(银行下拉+上传导入/校验/提交·三路) ---
            BK = [("工商银行", "gs", "tb97_bp", 1, {"到账日期": M1, "金额": 3000,
                    "对方户名": "273探针到账工行", "对方账号": "622273001", "摘要": "273探针工行到账"}),
                  ("建设银行", "jh", "tb97_bp01", 1, {"到账日期": M1.replace("-", ""), "金额": 4000,
                    "对方户名": "273探针到账建行", "对方账号": "622273002", "摘要": "273探针建行到账"}),
                  ("吉林银行", "jlyh", "tb97_bp02", 1, {"到账日期": M1.replace("-", ""), "金额": 5000,
                    "对方户名": "273探针到账吉林", "对方账号": "622273003"})]
            for label, bkey, iid, head, vals in BK:
                if bkey != "gs":     # 默认工行; 银行切换=el-radio-group(money.js :297)
                    mp.locator(".el-radio-button", has_text=label).first.click()
                    pg.wait_for_timeout(400)
                data = _fill_tpl(_get_tpl(iid), head, vals)
                path = f"{W}/tmp_{bkey}.xlsx"
                open(path, "wb").write(data)
                mp.locator("#bank-file").set_input_files(path)
                mp.locator("button", has_text="上传导入").first.click()
                ok1, _ = money_wait("导入成功")
                mp.locator("button", has_text="校验").first.click()
                ok2, _ = money_wait("校验完成")
                mp.locator("button", has_text="提交").first.click()
                bx = money_box()
                if bx:
                    bx.locator("button", has_text="确定").first.click()
                ok3, logt = money_wait("提交完成")
                os.remove(path)
                jc = proclog.get("PKG_派遣批量导入." + ("PRC_工行到账导入提交" if bkey == "gs"
                     else "PRC_建行到账导入提交" if bkey == "jh" else "PRC_吉林银行到账导入提交")) or {}
                vb = _pgq(f"SELECT count(*)||'/'||coalesce(max(atc900),0) FROM tb97 WHERE aab004='{vals['对方户名']}'")
                step(f"s8b.bank_{bkey}", ok1 and ok2 and ok3 and bx is not None
                     and jc.get("appCode") == 1 and vb == "1/-1",
                     {"up": ok1, "ck": ok2, "cm": ok3, "commit": jc.get("appCode"), "tb97": vb})
            # --- s8c 发票单笔(抬头+金额→TB99 dstatus='0') ---
            mp.locator(".el-form-item", has_text="发票抬头").locator("input").first.fill("273探针发票抬头")
            mp.locator(".el-form-item", has_text="服务费金额").locator("input").first.fill("150")
            pg.keyboard.press("Tab")
            mp.locator("button", has_text="导入 TB99").first.click()
            ok, logt = money_wait("发票已导入")
            jc = proclog.get("PKG_派遣批量导入.PRC_发票导入提交") or {}
            v = _pgq("SELECT count(*)||'/'||coalesce(max(atb994),0)||'/'||coalesce(max(dstatus),'-') FROM tb99 WHERE atb99y='273探针发票抬头'")
            A990 = _pgq("SELECT coalesce(max(atb990),0) FROM tb99 WHERE atb99y='273探针发票抬头'")
            step("s8c.invoice", ok and jc.get("appCode") == 1 and v == "1/150.00/0",
                 {"commit": jc.get("appCode"), "tb99": v, "atb990": A990})
            # --- s8d 认领守卫双态(空选拦「请至少选择一条数据!」·money.js claimConfirm 第二守卫) ---
            # bank Excel 提交不刷 loadClaim(仅认领/取消/删除后刷 :153/:170/:201)→重载页刷新池表
            pg.goto(NEW + "/?tab=money", wait_until="networkidle", timeout=60000); pg.wait_for_timeout(1500)
            mp.locator(".el-form-item", has_text="员工").locator("input").first.fill(IDC_H)
            mp.locator("button", has_text="查询员工").first.click()
            wait_idle(pg); pg.wait_for_timeout(600)
            emp_txt = mp.locator(".el-form-item", has_text="查询员工").first.inner_text()
            mp.locator("button", has_text="确认认领").first.click()
            pg.wait_for_timeout(400)
            step("s8d.claim_guard", "273探针甲" in emp_txt and "请至少选择一条数据!" in msg_text(pg),
                 {"emp": emp_txt[:60], "msg": msg_text(pg)[:60]})
            # --- s8e 认领确认(池表勾单笔行→八列回填+atb976='2') ---
            pool = mp.locator(".el-table").filter(has_text="导入批次").first
            pool.locator(".el-table__row", has_text=str(A970A)).first.locator(".el-checkbox").first.click()
            pg.wait_for_timeout(400)
            mp.locator("button", has_text="确认认领").first.click()
            bx = money_box()
            if bx:
                bx.locator("button", has_text="确定").first.click()
            wait_idle(pg); pg.wait_for_timeout(800)
            v = _pgq(f"SELECT coalesce(atb976,'-')||'/'||coalesce(atc900,0)||'/'||coalesce(aac003,'-') FROM tb97 WHERE atb970={A970A}")
            step("s8e.claim_confirm", bx is not None and v == f"2/{TC_H}/273探针甲",
                 {"tb97": v, "msg": msg_text(pg)[:60]})
            # --- s8f 取消确认(atc900 回 -1+八列清空·文案「删除」=旧怪癖) ---
            claimed = mp.locator(".el-table").filter(has_text="契约").first
            claimed.locator(".el-table__row", has_text=str(A970A)).first.locator(".el-checkbox").first.click()
            pg.wait_for_timeout(400)
            mp.locator("button", has_text="取消确认").first.click()
            bx = money_box("请确认是否删除此到账信息?")
            if bx:
                bx.locator("button", has_text="确定").first.click()
            wait_idle(pg); pg.wait_for_timeout(800)
            v = _pgq(f"SELECT coalesce(atb976,'-')||'/'||coalesce(atc900,0)||'/'||coalesce(aac003,'NULL') FROM tb97 WHERE atb970={A970A}")
            step("s8f.claim_unconfirm", bx is not None and v == "1/-1/NULL", {"tb97": v})
            # --- s8g 到账删除(逻辑删 dstatus='-1') ---
            nearr = mp.locator(".el-table").filter(has_text="个人缴").first
            nearr.locator(".el-table__row", has_text="273探针到账工行").first.locator(".el-checkbox").first.click()
            pg.wait_for_timeout(400)
            mp.locator("button", has_text="删除选中").first.click()
            bx = money_box("请确认是否删除此到账信息?")
            if bx:
                bx.locator("button", has_text="确定").first.click()
            wait_idle(pg); pg.wait_for_timeout(800)
            v = _pgq("SELECT coalesce(dstatus,'-') FROM tb97 WHERE aab004='273探针到账工行' ORDER BY atb970 DESC LIMIT 1")
            step("s8g.arrival_delete", bx is not None and v == "-1", {"dstatus": v})
            # --- s8h 发票删除(逻辑删 dstatus='-1') ---
            ninv = mp.locator(".el-table").filter(has_text="项目串").first
            ninv.locator(".el-table__row", has_text="273探针发票抬头").first.locator(".el-checkbox").first.click()
            pg.wait_for_timeout(400)
            mp.locator("button", has_text="删除").last.click()   # 发票删除在 h4 内(:414), DOM 序在 删除选中 之后
            bx = money_box("请确认是否删除此发票信息?")
            if bx:
                bx.locator("button", has_text="确定").first.click()
            wait_idle(pg); pg.wait_for_timeout(800)
            v = _pgq("SELECT coalesce(dstatus,'-') FROM tb99 WHERE atb99y='273探针发票抬头'")
            step("s8h.invoice_delete", bx is not None and v == "-1", {"dstatus": v})
            dump_after("s8_tb97a", "tb97", f"atb970={A970A}")
            dump_after("s8_tb99", "tb99", "atb99y='273探针发票抬头'")

        # ===== s9 tax(回盘五路+报盘三路+tdcj 比对确认三键) =====
        # 实锚: TdcTaxHuipanCases.kt 头注 L13-17(aq=TC30_BP 但映射无 abp003→校验恒拒「所得期间起不能为空」;
        #   ap 九列; br 门=ATC93BG<>0 OR ATC311=60000 :349-351; bk 校验 ac01 查无亦过→提交过程内造新人);
        #   TdcsTaxBaopanCases.kt(ar 三游标 :93-151/as 五组合同存活+aggSix :163-266/at atc90c 月窗+SUM(atc93k)>0 :270-320);
        #   TdcsTaxImportCases.kt(latestTc93=aae002 LIKE year% pk 序 :44-51; i 路校验重复导入门 :87-93;
        #   比对 :168-235 tc93_ss(aae214 IS NULL)→DELETE+重算 tc93_db, bbb002 空跳过)。
        # 报盘月: ar/as=202601(tc90 夹具 aae002=202512<月); at=209911(抄行模板 atc90c=2099-11-01);
        # 比对隔离年 2099(tc93_ss.year+tc93_db.aae002+tc93.aae002 LIKE '2099%' 全链夹具自产面, 防重算生产行)。
        if "tax" in FAMILIES:
            # tax 域夹具: tc90 补 bbb002(比对发放银行门非空才落 db)+tc93 比对行甲乙(209901·atc93d=100)
            pg1(f"UPDATE tc90 SET bbb002='102' WHERE atc900 IN {TCS}")
            # 全 family 序下前域残留回置(游标1 谓词 atb90r='3'+aae002<报盘月·TdcsTaxBaopanCases:106-113):
            # s2 insure 变更腿置 TC_W'5'+新行·s4 change 续签腿 TC_I'2'+新行+终止腿 TC_T'5'
            # → 四合同全复'3'+续签/变更新合同行按 aab001=UNIT+非四键有界清(实弹课 run21/22: cursor1=3)
            # (实弹课 run23: at 游标 a.atc90c∈2099-11 月窗(:267-268 TIMESTAMP 比对)·s0 抄行模板不覆
            #  atc90c·前域腿改写 2 行致 skipped=2 ≠ 4 → 块头一并钉窗内值 2099-11-01 确定性入窗;
            #  ar/as 游标不用 atc90c·hz 块自带 HZ_SAVED 存取 atc90c 不受影响)
            pg1(f"UPDATE tc90 SET atb90r='3', atc90c='2099-11-01' WHERE atc900 IN {TCS}")
            pg1(f"DELETE FROM tc90 WHERE aab001={UNIT} AND atc900 NOT IN {TCS}")
            R93 = [
                '{"atc930":20990964,"atc900":' + str(TC_H) + ',"aac001":' + str(P_H) + ',"aac003":"273探针甲","aac002":"' + IDC_H + '","aab001":' + str(UNIT) + ',"atb900":' + str(TB95) + ',"atb930":' + str(UNIT) + ',"atb931":"273探针单元","aae002":209901,"atc931":209901,"atc93d":100,"atc93k":0,"aae214":"0"}',
                '{"atc930":20990965,"atc900":' + str(TC_W) + ',"aac001":' + str(P_W) + ',"aac003":"273探针乙","aac002":"' + IDC_W + '","aab001":' + str(UNIT) + ',"atb900":' + str(TB95) + ',"atb930":' + str(UNIT) + ',"atb931":"273探针单元","aae002":209901,"atc931":209901,"atc93d":100,"atc93k":0,"aae214":"0"}',
            ]
            for rj in R93:
                pg1(f"""INSERT INTO tc93 SELECT (jsonb_populate_record(NULL::tc93, to_jsonb(t)||'{rj}'::jsonb)).*
                  FROM (SELECT * FROM tc93 WHERE aac001 IS NOT NULL AND aab001<10000000 ORDER BY atc930 DESC LIMIT 1) t""")
            TAX_IIDS = {"aq": "tc30_bp", "ap": "tc30_bp04", "bk": "tc32_bp", "br": "tc31_bp", "i": "tc93_ssbp01"}
            def _save_tax_xlsx(key, head, vals):
                data = _fill_tpl(_get_tpl(TAX_IIDS[key]), head, vals)
                path = f"{W}/tmp_tax_{key}.xlsx"
                open(path, "wb").write(data)
                return path
            def _tax_ssbp_xlsx(rows):
                import openpyxl as ox
                wb = ox.load_workbook(io.BytesIO(_get_tpl("tc93_ssbp01")))
                ws = wb["Sheet0"]
                hdrs = {}
                for c in range(1, ws.max_column + 1):
                    vv = ws.cell(row=1, column=c).value
                    if vv: hdrs[str(vv).strip()] = c
                for ri, (nm9, idc9, amt) in enumerate(rows, start=2):
                    ws.cell(row=ri, column=hdrs["姓名"], value=nm9)
                    ws.cell(row=ri, column=hdrs["公民身份号码"], value=idc9)
                    ws.cell(row=ri, column=hdrs["税款所属期"], value="2099-01-01")
                    ws.cell(row=ri, column=hdrs["税收类别"], value="正常薪金所得")
                    ws.cell(row=ri, column=hdrs["税收金额"], value=amt)
                buf = io.BytesIO(); wb.save(buf)
                return buf.getvalue()
            def _tax_box(tokentitle=None):
                for _ in range(12):
                    pg.wait_for_timeout(500)
                    bx = pg.locator(".el-message-box:visible")
                    if bx.count():
                        if tokentitle and tokentitle not in bx.first.inner_text():
                            return None
                        return bx.first
                return None
            def _tax_baopan_page(key, ym="202601"):
                pg.goto(NEW + f"/?tab=tax&sub={key}", wait_until="networkidle", timeout=60000)
                pg.wait_for_timeout(1200)
                tp = pg.locator(".page").first
                tp.locator(".el-checkbox:visible").filter(has_text="显示生产户头").first.click()  # AAA03H=209914<900000 高危段
                pg.wait_for_timeout(400)
                tp.locator(".el-form-item:visible", has_text="险金户头").locator(".el-select__wrapper").first.click()
                pg.wait_for_timeout(600)
                pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").filter(has_text="273探针户头").last.click()
                pg.wait_for_timeout(300)
                tp.locator(".el-form-item:visible", has_text="报盘年月").locator("input").first.fill(ym)
                return tp
            def tax_imp(key, iid, head, vals):
                pg.goto(NEW + f"/?tab=tax&sub={key}", wait_until="networkidle", timeout=60000); pg.wait_for_timeout(1200)
                tp = pg.locator(".page").first
                data = _fill_tpl(_get_tpl(iid), head, vals)
                path = f"{W}/tmp_tax_{key}.xlsx"
                open(path, "wb").write(data)
                tp.locator(f"#tfile_{key}").set_input_files(path)   # 一键流: 选文件即自动上传+校验(tax.js :62-66)
                os.remove(path)
                for _ in range(60):
                    if "校验完成" in tp.inner_text():
                        return tp, True
                    pg.wait_for_timeout(500)
                return tp, False
            def tax_commit(tp):
                # el-tab-pane 全渲染, 非活动 pane display:none——.first 会命中 aq 隐藏按钮, 用 :visible
                tp.locator("button:visible").filter(has_text="提交").first.click()
                bx = None
                for _ in range(12):
                    pg.wait_for_timeout(500)
                    _bx = pg.locator(".el-message-box:visible")
                    if _bx.count():
                        bx = _bx.first; break
                if bx:
                    bx.locator("button", has_text="确定").first.click()
                for _ in range(30):
                    if "提交完成" in tp.inner_text():
                        return bx is not None, True
                    pg.wait_for_timeout(500)
                return bx is not None, False
            # --- s9a aq 累计附加扣除回盘: 映射仅 7 列无 abp003 → 恒拒「所得期间起不能为空」(真发现位) ---
            tp, ok1 = tax_imp("aq", "tc30_bp", 1, {"姓名": "273探针甲", "身份证号码": IDC_H,
                "累计子女教育": 100, "累计住房贷款利息": 100, "累计住房租金": 100, "累计赡养老人": 100, "累计继续教育": 100})
            jc = proclog.get("PKG_税务接口.PRC_薪金所得回盘校验") or {}
            v = _pgq(f"SELECT coalesce(ace10a,'-')||'/'||coalesce(ace10b,'') FROM tc30_bp WHERE aac002='{IDC_H}' ORDER BY id DESC LIMIT 1")
            step("s9a.aq_reject", ok1 and jc.get("appCode") == 1 and v.startswith("2/所得期间起不能为空"),
                 {"chk": jc.get("appCode"), "row": v[:60], "ok1": ok1})
            hasbx, okc = tax_commit(tp)
            jc = proclog.get("PKG_税务接口.PRC_薪金所得回盘提交") or {}
            v = _pgq(f"SELECT count(*) FROM tc30 WHERE aac002='{IDC_H}'")
            step("s9a2.aq_commit_empty", hasbx and jc.get("appCode") == 1 and v == "0",
                 {"commit": jc.get("appCode"), "tc30": v, "msg": str(jc.get("msg") or "")[:80]})
            # --- s9b ap 新个税回盘: 37 列全映射, abp003=税款所属期起(:203-205) → TC30 九列 ---
            tp, ok1 = tax_imp("ap", "tc30_bp04", 1, {"姓名": "273探针甲", "证照号码": IDC_H,
                "税款所属期起": "2026-01-01", "税款所属期止": "2026-01-31", "累计收入额": 5000})
            jc = proclog.get("PKG_税务接口.PRC_新个税回盘校验") or {}
            v = _pgq(f"SELECT coalesce(ace10a,'-') FROM tc30_bp04 WHERE aac002='{IDC_H}' ORDER BY id DESC LIMIT 1")
            step("s9b.ap_check", ok1 and jc.get("appCode") == 1 and v == "3", {"chk": jc.get("appCode"), "row": v})
            hasbx, okc = tax_commit(tp)
            jc = proclog.get("PKG_税务接口.PRC_新个税回盘提交") or {}
            v = _pgq(f"SELECT count(*) FROM tc30 WHERE aac002='{IDC_H}'")
            step("s9b2.ap_commit", hasbx and okc and jc.get("appCode") == 1 and v == "1",
                 {"commit": jc.get("appCode"), "tc30": v})
            # --- s9c bk 已申报人员(不可用通道)拦态: 非法身份证行→gate 0 '3'→「无可提交数据!」不调过程 ---
            tp, ok1 = tax_imp("bk", "tc32_bp", 1, {"工号": "BK001", "姓名": "273探针戊", "证照类型": "居民身份证",
                "身份证号": "123", "性别": "男", "出生日期": "2099-01-01", "人员状态": "正常"})
            jc = proclog.get("PKG_税务接口.PRC_税务员工导入校验") or {}
            v = _pgq(f"SELECT coalesce(ace10a,'-')||'/'||coalesce(ace10b,'') FROM tc32_bp WHERE aac002='123' ORDER BY id DESC LIMIT 1")
            tp.locator("button:visible").filter(has_text="提交").first.click()
            pg.wait_for_timeout(1500)
            step("s9c.bk_gate", ok1 and jc.get("appCode") == 1 and v.startswith("2/公民身份证号码不合法")
                 and "无可提交数据!" in msg_text(pg) and "PKG_税务接口.PRC_税务员工导入提交" not in proclog,
                 {"chk": jc.get("appCode"), "row": v[:50], "msg": msg_text(pg)[:40]})
            # --- s9c2 bk 放态: ac01 查无亦过(:410-416)→提交过程内造新人(:460+) ---
            tp.locator(f"#tfile_bk").set_input_files(_save_tax_xlsx("bk", 1, {"工号": "BK002", "姓名": "273探针戊",
                "证照类型": "居民身份证", "身份证号": IDC_BK, "性别": "男", "出生日期": "2099-01-01", "人员状态": "正常"}))
            for _ in range(60):
                if tp.inner_text().count("校验完成") >= 2:
                    break
                pg.wait_for_timeout(500)
            hasbx, okc = tax_commit(tp)
            jc = proclog.get("PKG_税务接口.PRC_税务员工导入提交") or {}
            v = _pgq(f"SELECT count(*) FROM ac01 WHERE aac002='{IDC_BK}'")
            step("s9c2.bk_commit_newperson", hasbx and okc and jc.get("appCode") == 1 and v == "1",
                 {"commit": jc.get("appCode"), "ac01": v})
            # --- s9d br 实际纳税回盘: 门=补退税<>0 OR 累计专项扣除=60000(:349-351) → TC31 ---
            tp, ok1 = tax_imp("br", "tc31_bp", 1, {"姓名": "273探针甲", "证照号码": IDC_H,
                "税款所属期起": "2026-01-01", "税款所属期止": "2026-01-31", "累计专项扣除": 60000})
            jc = proclog.get("PKG_税务接口.PRC_实际纳税回盘校验") or {}
            v = _pgq(f"SELECT coalesce(ace10a,'-') FROM tc31_bp WHERE aac002='{IDC_H}' ORDER BY id DESC LIMIT 1")
            step("s9d.br_check", ok1 and jc.get("appCode") == 1 and v == "3", {"chk": jc.get("appCode"), "row": v})
            hasbx, okc = tax_commit(tp)
            jc = proclog.get("PKG_税务接口.PRC_实际纳税回盘提交") or {}
            v = _pgq(f"SELECT count(*) FROM tc31 WHERE aac002='{IDC_H}'")
            step("s9d2.br_commit", hasbx and okc and jc.get("appCode") == 1 and v == "1",
                 {"commit": jc.get("appCode"), "tc31": v})
            # --- s9e i 实际税收导入: latestTc93('2099') 命中比对行 → tc93_ss(year=2099) 双行 ---
            tp = pg.locator(".page").first
            pg.goto(NEW + "/?tab=tax&sub=i", wait_until="networkidle", timeout=60000); pg.wait_for_timeout(1200)
            tp = pg.locator(".page").first
            data = _tax_ssbp_xlsx([("273探针甲", IDC_H, 100), ("273探针乙", IDC_W, 80)])
            path = f"{W}/tmp_tax_i.xlsx"; open(path, "wb").write(data)
            tp.locator("#tfile_i").set_input_files(path); os.remove(path)
            ok1 = False
            for _ in range(60):
                if "校验完成" in tp.inner_text():
                    ok1 = True; break
                pg.wait_for_timeout(500)
            jc = proclog.get("PKG_税务税收导入.PRC_导入校验") or {}
            v = _pgq(f"SELECT count(*)||'/'||coalesce(sum(case when ace10a='3' then 1 else 0 end),0) FROM tc93_ssbp WHERE aac002 IN ('{IDC_H}','{IDC_W}')")
            step("s9e.i_check", ok1 and jc.get("appCode") == 1 and v == "2/2", {"chk": jc.get("appCode"), "rows": v, "ok1": ok1})
            hasbx, okc = tax_commit(tp)
            jc = proclog.get("PKG_税务税收导入.PRC_导入提交") or {}
            v = _pgq("SELECT count(*)||'/'||coalesce(sum(ssje),0) FROM tc93_ss WHERE year='2099'")
            step("s9e2.i_commit", hasbx and okc and jc.get("appCode") == 1 and v == "2/180.00",
                 {"commit": jc.get("appCode"), "tc93_ss": v})
            # --- s9f ar 人员增减报盘: 高危框双态(取消拦/确定放)+三游标(游标1 合同增员 4 人) ---
            tp = _tax_baopan_page("ar")
            tp.locator("button:visible").filter(has_text="生成报盘").first.click()
            bx = _tax_box("高危操作")
            if bx:
                bx.locator("button", has_text="取消").first.click()
            pg.wait_for_timeout(1000)
            v0 = _pgq(f"SELECT count(*) FROM tc30_bp01 WHERE aaa030={AA03H}")
            gen1 = "PKG_税务接口.PRC_税务人员增减" not in proclog
            tp.locator("button:visible").filter(has_text="生成报盘").first.click()
            bx = _tax_box("高危操作")
            if bx:
                bx.locator("button", has_text="确定").first.click()
            okg = False
            for _ in range(40):
                if "生成完成" in tp.inner_text():
                    okg = True; break
                pg.wait_for_timeout(500)
            jc = proclog.get("PKG_税务接口.PRC_税务人员增减") or {}
            v = _pgq(f"SELECT count(*) FROM tc30_bp01 WHERE aaa030={AA03H} AND aae002=202601")
            step("s9f.ar_baopan", bx is not None and v0 == "0" and gen1 and okg and jc.get("appCode") == 1 and v == "4",
                 {"cancel_rows": v0, "cancel_noproc": gen1, "gen": jc.get("appCode"),
                  "resp": {kk: jc.get(kk) for kk in ("added", "cursors") if kk in jc}, "bp01": v})
            # --- s9g as 薪金报盘: 五组合同存活游标(atb90r='3'+aae002<=202601+aae00p) → BP02 4 行(aggSix 全 0 亦落) ---
            tp = _tax_baopan_page("as")
            tp.locator("button:visible").filter(has_text="生成报盘").first.click()
            bx = _tax_box("高危操作")
            if bx:
                bx.locator("button", has_text="确定").first.click()
            okg = False
            for _ in range(40):
                if "生成完成" in tp.inner_text():
                    okg = True; break
                pg.wait_for_timeout(500)
            jc = proclog.get("PKG_税务接口.PRC_税务薪金报盘") or {}
            v = _pgq(f"SELECT count(*) FROM tc30_bp02 WHERE aaa030={AA03H} AND aae002=202601")
            step("s9g.as_baopan", okg and jc.get("appCode") == 1 and v == "4",
                 {"gen": jc.get("appCode"), "bp02": v,
                  "resp": {kk: jc.get(kk) for kk in ("inserted", "cursors") if kk in jc}})
            # --- s9h at 一次性奖金报盘: atc90c 月窗(209911)游标+SUM(atc93k)>0 门双态(0→skip/500→落) ---
            tp = _tax_baopan_page("at", ym="209911")
            tp.locator("button:visible").filter(has_text="生成报盘").first.click()
            bx = _tax_box("高危操作")
            if bx:
                bx.locator("button", has_text="确定").first.click()
            for _ in range(40):
                if "生成完成" in tp.inner_text():
                    break
                pg.wait_for_timeout(500)
            jc = proclog.get("PKG_税务接口.PRC_税务一次性奖金报盘") or {}
            v0 = _pgq(f"SELECT count(*) FROM tc30_bp03 WHERE aaa030={AA03H} AND aae002=209911")
            sk = jc.get("zeroOrNoBonusSkipped")
            pg1(f"""INSERT INTO tc93 SELECT (jsonb_populate_record(NULL::tc93, to_jsonb(t)||'{{"atc930":20990963,"atc900":{TC_H},"aac001":{P_H},
              "aac003":"273探针甲","aac002":"{IDC_H}","aab001":{UNIT},"atb900":{TB95},"atb930":{UNIT},"atb931":"273探针单元",
              "aae002":209911,"atc931":209911,"atc93d":0,"atc93k":500,"aae214":"0"}}'::jsonb)).*
              FROM (SELECT * FROM tc93 WHERE aac001 IS NOT NULL AND aab001<10000000 ORDER BY atc930 DESC LIMIT 1) t""")
            tp.locator("button:visible").filter(has_text="生成报盘").first.click()
            bx = _tax_box("高危操作")
            if bx:
                bx.locator("button", has_text="确定").first.click()
            for _ in range(40):
                if tp.inner_text().count("生成完成") >= 2:
                    break
                pg.wait_for_timeout(500)
            jc = proclog.get("PKG_税务接口.PRC_税务一次性奖金报盘") or {}
            v = _pgq(f"SELECT count(*)||'/'||coalesce(max(abp003),'0') FROM tc30_bp03 WHERE aaa030={AA03H} AND aae002=209911")
            step("s9h.at_baopan", v0 == "0" and sk == 4 and v == "1/500.00" and jc.get("appCode") == 1,
                 {"pass1": v0, "skipped": sk, "pass2": v, "gen": jc.get("appCode")})
            # --- s9i tdcj 比对确认三键: registry 断言→比对(2099)→确认(甲)/不予补退(乙)/全部确认 ---
            reg = json.load(urllib.request.urlopen(NEW + "/interaction/registry", timeout=60))
            items = reg if isinstance(reg, list) else reg.get("interactions", [])
            codes = {}
            for m in ("saveConfirm", "AllConfirm", "saveNobt"):
                hit = [x for x in items if "tdcj" in str(x.get("page", "")) and x.get("method") == m]
                codes[m] = hit[0].get("code") if hit else None
            tp = pg.locator(".page").first
            pg.goto(NEW + "/?tab=tax&sub=j", wait_until="networkidle", timeout=60000); pg.wait_for_timeout(1200)
            tp = pg.locator(".page").first
            tp.locator(".el-form-item", has_text="比对年度").locator("input").first.fill("2099")
            tp.locator("button", has_text="比对").first.click()
            okc = False
            for _ in range(40):
                if "比对完成" in tp.inner_text():
                    okc = True; break
                pg.wait_for_timeout(500)
            jc = proclog.get("PKG_税务税收导入.PRC_数据比对") or {}
            step("s9i.registry_compare", all(codes.values()) and okc and jc.get("appCode") == 1
                 and jc.get("compared") == 2 and jc.get("persons") == 2,
                 {"codes": {kk: (vv or "")[:8] for kk, vv in codes.items()}, "cmp": jc.get("appCode"),
                  "compared": jc.get("compared"), "persons": jc.get("persons")})
            dtab = tp.locator(".el-table").filter(has_text="应税额").first
            dtab.locator(".el-table__row", has_text="273探针甲").first.locator("button", has_text="确认").first.click()
            for _ in range(20):
                if "已确认" in msg_text(pg):
                    break
                pg.wait_for_timeout(500)
            v = _pgq(f"SELECT coalesce(aae214,'-') FROM tc93_db WHERE aac002='{IDC_H}' AND aae002=2099")
            step("s9i2.confirm_row", v == "1", {"aae214": v, "msg": msg_text(pg)[:40]})
            dtab.locator(".el-table__row", has_text="273探针乙").first.locator("button", has_text="不予补退").first.click()
            for _ in range(20):
                if "不予补退" in msg_text(pg):
                    break
                pg.wait_for_timeout(500)
            v = _pgq(f"SELECT coalesce(isbt,'-')||'/'||coalesce(aae214,'-') FROM tc93_db WHERE aac002='{IDC_W}' AND aae002=2099")
            step("s9i3.nobt_row", v == "0/0", {"isbt_aae214": v})
            tp.locator("button", has_text="全部确认").first.click()
            bx = None
            for _ in range(12):
                pg.wait_for_timeout(500)
                _bx = pg.locator(".el-message-box:visible")
                if _bx.count():
                    bx = _bx.first; break
            if bx:
                bx.locator("button", has_text="确定").first.click()
            for _ in range(20):
                if "全部确认完成" in msg_text(pg):
                    break
                pg.wait_for_timeout(500)
            v = _pgq("SELECT count(*)||'/'||coalesce(sum(case when aae214='1' then 1 else 0 end),0) FROM tc93_db WHERE aae002=2099")
            step("s9i4.all_confirm", bx is not None and v == "2/2", {"rows_confirmed": v})
            dump_after("s9_tc30", "tc30", f"aac002='{IDC_H}'")
            dump_after("s9_tc31", "tc31", f"aac002='{IDC_H}'")
            dump_after("s9_tc93_ss", "tc93_ss", "year='2099'")
            dump_after("s9_tc93_db", "tc93_db", "aae002=2099")
            dump_after("s9_bp01", "tc30_bp01", f"aaa030={AA03H}")
            dump_after("s9_bp02", "tc30_bp02", f"aaa030={AA03H}")
            dump_after("s9_bp03", "tc30_bp03", f"aaa030={AA03H}")

        # ===== s10 hz 深流程 23 键(六险种 procName 分支全走·隔离月 209912) =====
        # 隔离月方案: hz 全域 ym=209912 防触生产行(paymentDetail 候选 aaa208=ym/commitAy
        # 前置闸全域 count/objectionAssign 触行); 块头 tc90 四人进月+参保 flag 全'1', 块尾退出
        # (布点恢复 TC_W 跨年形/TC_T 省直; 全量跑 hz 为末块, 行级删除交批尾 cleanup)
        if "hz" in FAMILIES:
            HY = "209912"
            pg.goto(NEW + "/?tab=hz", wait_until="networkidle", timeout=60000); pg.wait_for_timeout(1500)
            hp = pg.locator(".page").first
            def hz_kv(tok=None, cap=30):
                # 内容寻址: .page .kv 全集 join(hz 页 rp.log 与 bpLog 间夹说明 kv 行, 索引不稳)
                for _ in range(cap):
                    try: ts = pg.locator(".page .kv").all_inner_texts()
                    except Exception: ts = []
                    joined = " | ".join(ts)
                    if tok is None or tok in joined: return joined
                    pg.wait_for_timeout(400)
                return ""
            HZ_SAVED["atc90c"] = pg1(f"SELECT coalesce(atc90c::text,'2026-01-01') FROM tc90 WHERE atc900={TC_H}")
            HZ_SAVED["atb90s"] = pg1(f"SELECT coalesce(atb90s,'12:7') FROM tc90 WHERE atc900={TC_H}")
            # aaa601 不置 NULL: 市医保/省医保校验 AA94 大额参数窗 aaa946<=aaa601<=aaa947
            # (TdcAyCases.checkAy :139 实锚) — NULL 窗零匹配→整批拒「大病险参数设置有误」
            pg1(f"""UPDATE tc90 SET aae002=209912, atc90c='2099-12-01', atb90s='12:7',
                aaa401='1', aaa402='1', aaa404='1', aaa407='1',
                aaa100='{D}', aaa110='{D}', aaa120='{D}', aaa130='{D}',
                atc90p=NULL, atc90pa=NULL, atc90w=NULL, atc90pb=NULL,
                aaa201=NULL, aaa203=NULL, aaa208=NULL, aaa204=NULL, aaa209=NULL,
                aaa603=NULL, aaa604=NULL, aaa608=NULL,
                aaa501=NULL, aaa503=NULL, aaa504=NULL, aaa508=NULL,
                aaa903=NULL, aaa904=NULL, aaa908=NULL, aaa909=NULL WHERE atc900 IN {TCS}""")
            # tc93 209912 工资月行(bjdc aae003/jm aae002/bc commit 当月工资源·T93 行 atc931=202601 不动)
            # (实弹课 run24: 20990964 与 tax R93 TC_H 行同键·WIP 分族跑各不相遇全量首撞 pk_tc93
            #  → 让号 20990966·tax 域 R93 行须存活到批尾 norm 取证禁中途删)
            pg1(f"""INSERT INTO tc93 SELECT (jsonb_populate_record(NULL::tc93, to_jsonb(t)||'{{"atc930":20990966,"atc900":{TC_H},"aac001":{P_H},
              "aac003":"273探针甲","aac002":"{IDC_H}","aab001":{UNIT},"atb900":{TB95},"atb930":{UNIT},"atb931":"273探针单元",
              "aae002":209912,"atc931":209912,"atc93d":3200,"atc93k":0,"aae214":"0"}}'::jsonb)).*
              FROM (SELECT * FROM tc93 WHERE aac001 IS NOT NULL AND aab001<10000000 ORDER BY atc930 DESC LIMIT 1) t""")
            # 名册种子: 工伤两险种(push 恒拒真发现#1 绕行·HzController :72 实文)+social 停保腿(atc9w1='3')
            for _t9, _w0, _tc, _pp, _nm, _idc in (("tc9w3", 20991610, TC_H, P_H, "273探针甲", IDC_H),
                    ("tc9w3", 20991611, TC_W, P_W, "273探针乙", IDC_W),
                    ("tc9w4", 20991612, TC_T, P_T, "273探针丙", IDC_T)):
                pg1(f"""INSERT INTO {_t9} (atc9w0, aae002, atc900, aac001, atb900, aab001, aab004, atc9w1,
                    aaa030, aaa031, aaa100, abp001, aac002, aac003, atc9w8, aae011)
                    VALUES ({_w0}, 209912, {_tc}, {_pp}, {TB95}, {UNIT}, '273探针单元', '1',
                    {AA03H}, '273探针户头', '{D}', '居民身份证（户口簿）', '{_idc}', '{_nm}', '1', 'jiaq')""")
            pg1(f"""INSERT INTO tc9w (atc9w0, aae002, atc900, aac001, atb900, aab001, aab004, atc9w1,
                aaa030, aaa031, aaa100, abp001, aac002, aac003, atc9w8, aae011)
                VALUES (20991615, 209912, {TC_I}, {P_I}, {TB95}, {UNIT}, '273探针单元', '3',
                {AA03H}, '273探针户头', '{D}', '居民身份证（户口簿）', '{IDC_I}', '273探针丁', '1', 'jiaq')""")

            def hz_kind(label):
                hp.locator(".el-form-item:visible", has_text="险种").locator(".el-select__wrapper").first.click()
                pg.wait_for_timeout(500)
                pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").filter(has_text=label).last.click()
                pg.wait_for_timeout(700)
            def hz_ym():
                hp.locator(".el-form-item:visible", has_text="年月").locator("input").first.fill("2099-12")
                pg.wait_for_timeout(300)
            def hz_unit():
                hp.locator(".el-form-item:visible", has_text="单位(可空)").locator(".el-select__wrapper").first.click()
                pg.wait_for_timeout(500)
                pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").filter(has_text="273探针单元").last.click()
                pg.wait_for_timeout(400)
            def hz_head_loc():
                hp.locator(".el-form-item:visible", has_text="户头").locator(".el-select__wrapper").first.click()
                pg.wait_for_timeout(500)
                pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").filter(has_text="273探针户头").last.click()
                pg.wait_for_timeout(400)
                hp.locator(".el-form-item:visible", has_text="参保属地").locator(".el-select__wrapper").first.click()
                pg.wait_for_timeout(500)
                pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").filter(has_text=D).last.click()
                pg.wait_for_timeout(400)
            def hz_bucket(label):
                hp.locator(".el-form-item:visible", has_text="回盘桶").locator(".el-select__wrapper").first.click()
                pg.wait_for_timeout(500)
                pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").filter(has_text=label).last.click()
                pg.wait_for_timeout(500)
            def hz_box(tokentitle=None):
                for _ in range(14):
                    pg.wait_for_timeout(400)
                    bx = pg.locator(".el-message-box:visible")
                    if bx.count():
                        if tokentitle and tokentitle not in bx.first.inner_text():
                            return None
                        return bx.first
                return None
            def hz_confirm(action="确定"):
                bx = hz_box()
                if bx: bx.locator("button", has_text=action).first.click()
                pg.wait_for_timeout(600)
                return bx
            def hz_prompt(val):
                bx = hz_box()
                if bx and bx.locator("input").count():
                    bx.locator("input").first.fill(val)
                if bx: bx.locator("button", has_text="确定").first.click()
                pg.wait_for_timeout(500)
                return bx
            def kv_wait(tok, nth=1, cap=30):
                for _ in range(cap):
                    if tok in kv_text(pg, nth): return True
                    pg.wait_for_timeout(400)
                return False
            def msg_wait(tok, cap=16):
                for _ in range(cap):
                    if tok in msg_text(pg): return True
                    pg.wait_for_timeout(300)
                return False
            def hz_row(name):
                return hp.locator(".el-table").first.locator(".el-table__row", has_text=name).first
            def hz_push(tag, tblexpr, expect=4):
                proclog.pop("wb:push", None)   # 防 proclog 陈旧读(键落才 break)
                hp.locator("button:visible").filter(has_text="生成名册并推送").first.click()
                for _ in range(40):
                    if "wb:push" in proclog: break
                    pg.wait_for_timeout(400)
                jr = proclog.get("wb:push") or {}
                v = _pgq(tblexpr)
                step(tag, jr.get("appCode") == 1 and jr.get("pushed") == expect and v == str(expect),
                     {"pushed": jr.get("pushed"), "rows": v, "msg": str(jr.get("errMsg") or "")[:40]})
                return jr
            def hz_xlsx(cols_, rows_):
                import openpyxl as ox
                wbk = ox.Workbook(); ws = wbk.active
                for c, h in enumerate(cols_, 1): ws.cell(row=1, column=c, value=h)
                for ri, rv in enumerate(rows_, 2):
                    for c, vv in enumerate(rv, 1): ws.cell(row=ri, column=c, value=vv)
                buf = io.BytesIO(); wbk.save(buf); return buf.getvalue()
            def _wbget(prefix):
                # import-bp 走 fetch 带 query 串→hook 键=wb:import-bp?ym=... 前缀匹配取最新
                for k in proclog:
                    if k.startswith(prefix): return proclog[k]
                return None
            def hz_upload(data, tag, tblexpr, expect_imp=None):
                for k in [k for k in proclog if k.startswith("wb:import-bp")]: del proclog[k]  # 防陈旧读
                path = f"{W}/tmp_hz_bp.xlsx"; open(path, "wb").write(data)
                hp.locator("input[type=file]").first.set_input_files(path); os.remove(path)
                for _ in range(60):
                    if _wbget("wb:import-bp") is not None: break
                    pg.wait_for_timeout(500)
                jw = _wbget("wb:import-bp") or {}
                v = _pgq(tblexpr)
                eok = (jw.get("imported") == expect_imp) if expect_imp is not None else True
                step(tag, jw.get("appCode") == 1 and eok and v is not None,
                     {"imported": jw.get("imported"), "db": v, "msg": str(jw.get("msg") or "")[:60]})
                return jw
            # --- s10a social: push 4 人(aab001 过滤防全库扩散) → 户头/属地 → roster ---
            hz_kind("社保"); hz_ym(); hz_unit()
            hz_push("s10a.hz_push_social", f"SELECT count(*) FROM tc9w WHERE aae002=209912 AND atc9w8<>'9' AND atc9w0<>20991615")  # 排除停保种子 20991615
            hz_head_loc()
            hp.locator("button:visible").filter(has_text="报增查询").first.click()
            kb = bool(hz_kv("共 4 人"))
            step("s10b.hz_roster_social", kb, {"log": hz_kv(None, cap=1)[:60]})
            # --- s10c uploadBp 社保 9 列 2 行(丙成功/丁异议)·导入即自动校验 fallbackCheck ---
            data = hz_xlsx(["申报结果","保险个人编号","公民身份证号码","姓名","户口性质","业务年月","备注","养老滞纳金","失业滞纳金"],
                [["1","SB003",IDC_T,"273探针丙","10","20991201","","0","0"],
                 ["2","",IDC_I,"273探针丁","10","20991201","回盘异议","0","0"]])
            hz_upload(data, "s10c.hz_upload_social",
                "SELECT count(*)||'/'||coalesce(sum(case when ace10a='3' then 1 else 0 end),0) FROM tc9w_bp WHERE aae002=209912", 2)
            # --- s10d openOk 甲: dlg 实际参保时间 2098-12-15+编号 SB001 → tc9w_bp ---
            hz_row("273探针甲").locator("button", has_text="报增成功").first.click()
            pg.wait_for_timeout(800)
            dlg = pg.locator(".el-dialog:visible").first
            dlg.locator(".el-form-item", has_text="实际参保时间").locator("input").first.fill("2099-01-15")  # 起始 209901: 引擎费率窗只保 2099+; 2098 组无 aa94 参数会「计算补发信息出错」
            dlg.locator(".el-form-item", has_text="个人编号").locator("input").first.fill("SB001")
            dlg.locator("button", has_text="登记").first.click()
            for _ in range(20):
                if _pgq(f"SELECT count(*) FROM tc9w_bp WHERE aae002=209912 AND aac002='{IDC_H}' AND aaa001='SB001'") == "1": break
                pg.wait_for_timeout(400)
            v = _pgq(f"SELECT coalesce(aaa001,'-')||'/'||coalesce(abp001,'-') FROM tc9w_bp WHERE aae002=209912 AND aac002='{IDC_H}'")
            step("s10d.hz_openok", v == "SB001/2099-01-15", {"row": v})
            # --- s10e confirmNo 乙: 异议 prompt(默认文案改写) ---
            hz_row("273探针乙").locator("button", has_text="报增失败").first.click()
            bx = hz_prompt("回盘异议")
            for _ in range(20):
                if _pgq(f"SELECT count(*) FROM tc9w_bp WHERE aae002=209912 AND aac002='{IDC_W}'") == "1": break
                pg.wait_for_timeout(400)
            v = _pgq(f"SELECT coalesce(aaa90w,'-')||'/'||coalesce(aae013,'-') FROM tc9w_bp WHERE aae002=209912 AND aac002='{IDC_W}'")
            step("s10e.hz_confirmno", bx is not None and v == "2/回盘异议", {"row": v})
            # --- s10f loadBp: 4 行(成功 2/异议 2) ---
            hp.locator("button:visible").filter(has_text="查询批次").first.click()
            kb = bool(hz_kv("共 4 行"))
            step("s10f.hz_loadbp", kb and "成功 2/异议 2" in hz_kv(None, cap=1), {"log": hz_kv(None, cap=1)[:70]})
            # --- s10g check: 通过 4/拒绝 0 ---
            hp.locator("button:visible").filter(has_text="成功校验").first.click()
            kb = bool(hz_kv("通过 4"))
            v = _pgq("SELECT count(*) FROM tc9w_bp WHERE aae002=209912 AND ace10a='3'")
            step("s10g.hz_check_social", kb and v == "4", {"log": hz_kv(None, cap=1)[:50], "ace3": v})
            # --- s10h commit 取消态: confirm 弹取消·不调过程·未盖章 ---
            hp.locator("button:visible").filter(has_text="回盘提交").first.click()
            bx = hz_box()
            if bx: bx.locator("button", has_text="取消").first.click()
            pg.wait_for_timeout(1200)
            nop = "PKG_保险人员增减.PRC_社保异动回盘提交" not in proclog
            v = _pgq(f"SELECT coalesce(aae211,'-') FROM tc9w_bp WHERE aae002=209912 AND aac002='{IDC_H}'")
            step("s10h.hz_commit_cancel", bx is not None and nop and v == "-",
                 {"box": bx is not None, "noproc": nop, "aae211": v})
            # --- s10i commit 放态: 停保 1(TC_I 种子)/参保成功 2/异议 2+tc90 三腿+全批盖章 ---
            hp.locator("button:visible").filter(has_text="回盘提交").first.click()
            hz_confirm("确定")
            kb = bool(hz_kv("回盘提交完成"))
            v = _pgq(f"""SELECT (SELECT atc90p FROM tc90 WHERE atc900={TC_H})||'/'||(SELECT coalesce(aaa203::text,'-') FROM tc90 WHERE atc900={TC_H})
                ||'/'||(SELECT atc90p FROM tc90 WHERE atc900={TC_W})||'/'||(SELECT coalesce(atc90p,'-') FROM tc90 WHERE atc900={TC_I})
                ||'/'||(SELECT count(*) FROM tc9w_bp WHERE aae002=209912 AND aae211='jiaq')
                ||'/'||(SELECT count(*) FROM tc90_yy WHERE atc900={TC_W} AND safesign='1')""")
            jc = proclog.get("PKG_保险人员增减.PRC_社保异动回盘提交") or {}
            # 丁双腿序: 停保腿先写 atc90p='1', 异议腿(上传 9 列申报结果='2')后覆 '2' — 旧三支
            # 互不感知(TdckCases.fallbackCommit 顺序执行), 后写胜=忠实; 期望丁终态 '2'
            step("s10i.hz_commit_social", kb and v == "0/209901/2/2/4/1",
                 {"log": hz_kv(None, cap=1)[:70], "db": v,
                  "resp": {kk: jc.get(kk) for kk in ("stopApplied", "successApplied", "objectionApplied")}})
            # --- s10j loadBj: 补缴明细重建(甲 aaa203=209901<209912≤aaa208=209912 →
            # 2099 单组 11 个月 1 行; TC08=basesForMonth 读面非写面, 不入断言) ---
            hp.locator("button:visible").filter(has_text="重建并查询补缴明细").first.click()
            kb = bool(hz_kv("补缴明细重建"))
            v = _pgq("SELECT count(*)||'/'||coalesce(sum(case when coalesce(abp00d,'')<>'' AND abp00d::numeric>0 then 1 else 0 end),0) FROM tc9w_bp05 WHERE aae002=209912")
            step("s10j.hz_loadbj", kb and v == "1/1",
                 {"log": hz_kv(None, cap=1)[:90], "bp05": v})
            # --- s10k medical: push(aaa402+aaa110) → upload 16 列 2 行 → 门拦态2 → check → 种'2'拦态1 → 放态 ---
            hz_kind("市医保")
            hz_push("s10k.hz_push_medical", "SELECT count(*) FROM tc9w1 WHERE aae002=209912 AND atc9w8<>'9'")
            data = hz_xlsx(["身份证号码","姓名","人员类别","缴费标志","到账日期","缴费基数","缴费金额","基本医疗",
                "个人缴纳大额","个人缴纳医疗","单位缴纳医疗","划个人帐户","单位缴纳工伤","单位缴纳生育","费款所属期","个人编号"],
                [[IDC_T,"273探针丙","在职","1","2099-12-15","3200","280","220","10","50","180","90","20","20","209912","273YB997"],
                 [IDC_W,"273探针乙","在职","1","2099-12-15","3200","280","220","10","50","180","90","20","20","209912","273YB996"]])
            hz_upload(data, "s10l.hz_upload_medical",
                "SELECT count(*) FROM tc9w_bp04 WHERE aae002=209912", 2)
            hp.locator("button:visible").filter(has_text="回盘提交").first.click()
            kb = msg_wait("无可提交数据!")
            nop = "PKG_保险人员增减.PRC_市医保异动回盘提交" not in proclog
            step("s10m.hz_commit_gate0_med", kb and nop, {"msg": msg_text(pg)[:40], "noproc": nop})
            hp.locator("button:visible").filter(has_text="成功校验").first.click()
            kb = bool(hz_kv("通过 2"))
            v = _pgq("SELECT count(*) FROM tc9w_bp04 WHERE aae002=209912 AND ace10a='3'")
            step("s10n.hz_check_medical", kb and v == "2", {"log": hz_kv(None, cap=1)[:50], "ace3": v})
            pg1(f"""INSERT INTO tc9w_bp04 (id, aae002, aaa030, aaa020, aac002, aac003, aae003, ace10a, atc900, aab001, aab004)
                VALUES (20991617, 209912, {AA03H}, '{D}', '{IDC_I}', '273探针丁', '209912', '2', {TC_I}, {UNIT}, '273探针单元')""")
            hp.locator("button:visible").filter(has_text="回盘提交").first.click()
            kb = msg_wait("存在导入失败数据")
            nop = "PKG_保险人员增减.PRC_市医保异动回盘提交" not in proclog
            step("s10o.hz_commit_gate2_med", kb and nop, {"msg": msg_text(pg)[:40], "noproc": nop})
            pg1("DELETE FROM tc9w_bp04 WHERE id=20991617")
            hp.locator("button:visible").filter(has_text="回盘提交").first.click()
            hz_confirm("确定")
            kb = bool(hz_kv("回盘提交完成"))
            v = _pgq(f"""SELECT (SELECT coalesce(atc90pa,'-') FROM tc90 WHERE atc900={TC_T})||'/'||
                (SELECT count(*) FROM tc9w_bp04 WHERE aae002=209912 AND ace10a='1')||'/'||
                (SELECT coalesce(aaa603::text,'-') FROM tc90 WHERE atc900={TC_T})""")
            step("s10p.hz_commit_medical", kb and v == "0/2/209912", {"log": hz_kv(None, cap=1)[:60], "db": v})
            # --- s10q smedical: push(atc90pa NULL) → gzb 放态(反序先拍·done 前置 tc9w2 '4') → upload 7 列 ---
            # 场景前提重排: s10p med commit 成功腿已置乙丙 atc90pa='0'(commitAy 实锚)——smFilter
            # 须 atc90pa IS NULL(HzController push), 探针侧重置回未参保态供 sm 名册 4 人
            pg1(f"UPDATE tc90 SET atc90pa=NULL WHERE atc900 IN ({TC_W},{TC_T})")
            hz_kind("省医保")
            hz_push("s10q.hz_push_smedical", "SELECT count(*) FROM tc9w2 WHERE aae002=209912 AND atc9w8<>'9'")
            proclog.pop("PKG_保险人员增减.PRC_省医保工资表", None)
            hp.locator("button:visible").filter(has_text="工资表生成").first.click()
            # bpLog 随后置的 loadBp() 立即覆写, 断言走 proclog(hz.js gzb 成功即调 loadBp)
            for _ in range(40):
                if "PKG_保险人员增减.PRC_省医保工资表" in proclog: break
                pg.wait_for_timeout(400)
            jg = proclog.get("PKG_保险人员增减.PRC_省医保工资表") or {}
            v = _pgq("SELECT count(*) FROM tc9w_bp07 WHERE aae002=209912")
            step("s10r.hz_gzb_ok", jg.get("appCode") == 1 and int(jg.get("rows") or 0) == 4 and v == "4",
                 {"rows": jg.get("rows"), "bp07": v})
            data = hz_xlsx(["申报结果","保险个人编号","公民身份证号码","姓名","参保年月","大病险","滞纳金"],
                [["1","SB004",IDC_H,"273探针甲","209912","5","0"],
                 ["2","",IDC_W,"273探针乙","209912","","0"]])
            for _k in [k for k in proclog if k.startswith("wb:import-bp")]: del proclog[_k]
            _p7 = f"{W}/tmp_hz_bp.xlsx"; open(_p7, "wb").write(data)  # 重导框: gzb 后 bpRows=4 行
            hp.locator("input[type=file]").first.set_input_files(_p7); os.remove(_p7)
            # 无重导框: loadBp 不带 bucket(bucket 仅 hf)→控制器默认 hx→bp01 空→bpRows=[](hz.js:160/:102 实锚)
            for _ in range(60):
                if _wbget("wb:import-bp") is not None: break
                pg.wait_for_timeout(500)
            jw = _wbget("wb:import-bp") or {}
            v = _pgq("SELECT count(*)||'/'||coalesce(sum(case when aaa90w='1' then 1 else 0 end),0) FROM tc9w_bp01 WHERE aae002=209912")
            step("s10s.hz_upload_smedical", jw.get("appCode") == 1 and v == "2/1",
                 {"imported": jw.get("imported"), "bp01": v, "msg": str(jw.get("msg") or "")[:60]})
            hp.locator("button:visible").filter(has_text="回盘提交").first.click()
            kb = msg_wait("无可提交数据!")
            nop = "PKG_保险人员增减.PRC_省医保异动回盘提交" not in proclog
            step("s10t.hz_commit_gate0_sm", kb and nop, {"msg": msg_text(pg)[:40], "noproc": nop})
            hp.locator("button:visible").filter(has_text="成功校验").first.click()
            kb = bool(hz_kv("通过 2"))
            v = _pgq("SELECT count(*) FROM tc9w2 WHERE aae002=209912 AND atc9w8='4'")
            step("s10u.hz_check_smedical", kb and v == "4", {"log": hz_kv(None, cap=1)[:50], "tc9w2_4": v})
            hz_bucket("异动")
            hp.locator("button:visible").filter(has_text="回盘提交").first.click()
            hz_confirm("确定")
            kb = bool(hz_kv("回盘提交完成"))
            # smCommit 不置 ace10a='1'(只盖经办人章 aae211=TdcahCases.smCommit 全批盖章段实锚)
            v = _pgq(f"""SELECT (SELECT count(*) FROM tc9w_bp01 WHERE aae002=209912 AND aae211='jiaq')||'/'||
                (SELECT coalesce(aaa603::text,'-') FROM tc90 WHERE atc900={TC_H})""")
            step("s10v.hz_commit_smedical", kb and v == "2/209912", {"log": hz_kv(None, cap=1)[:60], "db": v})
            hp.locator("button:visible").filter(has_text="工资表生成").first.click()
            kb = bool(hz_kv("工资表生成失败"))
            step("s10w.hz_gzb_locked", kb and "当月数据已经回盘" in hz_kv(None, cap=1),
                 {"log": hz_kv(None, cap=1)[:70]})
            # --- s10x smedical bj 补差: 种 bp06 → 校验 → 提交(TJ0B2 重建) → 确认/取消双态 ---
            # 补差校验按 tc90.aaa005=医保个人编号匹配(TdcahCases.bjdcCheck :242-247 实锚)——
            # s10v smCommit 成功腿已把甲 aaa005 覆写为'SB004'(bp01.aaa001 回写), 探针重置回夹具值
            pg1(f"UPDATE tc90 SET aaa005='273YB995' WHERE atc900={TC_H}")
            pg1(f"""INSERT INTO tc9w_bp06 (id, ace100, aaa005, aac003, aae002, aae003, abp001, abp002,
                abp003, abp004, abp005, abp006, abp007, abp008, aaa030, aaa020)
                VALUES (20991618, 20991602, '273YB995', '273探针甲', '209912', '209912', '3200', '3300',
                '300', '20', '10', '5', '5', '340', {AA03H}, '{D}')""")
            hp.locator("button:visible").filter(has_text="补差校验").first.click()
            hz_prompt("20991602")
            kb = bool(hz_kv("补差校验(批次 20991602)"))
            step("s10x1.hz_bjcheck", kb and "通过 1" in hz_kv(None, cap=1), {"log": hz_kv(None, cap=1)[:60]})
            hp.locator("button:visible").filter(has_text="补差提交").first.click()
            hz_prompt("20991602")
            hz_confirm("确定")
            kb = bool(hz_kv("补差提交(批次 20991602)"))
            v = _pgq("SELECT count(*) FROM tj0b2 WHERE aae002=209912")
            step("s10x2.hz_bjcommit", kb and v == "1", {"log": hz_kv(None, cap=1)[:60], "tj0b2": v})
            hp.locator("button:visible").filter(has_text="补差确认").first.click()
            hz_confirm("确定")
            kb = bool(hz_kv("AAEZZZ=1"))
            vv = _pgq("SELECT coalesce(aaezzz::text,'-') FROM tj0b2 WHERE aae002=209912")
            step("s10x3.hz_bucha_med1", kb and vv == "1", {"aaezzz": vv})
            hp.locator("button:visible").filter(has_text="取消确认").first.click()
            hz_confirm("确定")
            kb = bool(hz_kv("AAEZZZ=0"))
            vv = _pgq("SELECT coalesce(aaezzz::text,'-') FROM tj0b2 WHERE aae002=209912")
            step("s10x4.hz_bucha_med0", kb and vv == "0", {"aaezzz": vv})
            # --- s10y gs push 恒拒(真发现#1: hz.js push 体不带 aaa110→HzController :72 恒拒) ---
            hz_kind("省工伤")
            n0 = _pgq("SELECT count(*) FROM tc9w3 WHERE aae002=209912")
            proclog.pop("wb:push", None)
            hp.locator("button:visible").filter(has_text="生成名册并推送").first.click()
            # 真发现#1 断言面: api.wb 对 {appCode:-1,errMsg}(无 error 键)不抛错(api.js:24 实锚)
            # → 无错误 toast, rp.log 落「已推送 null 人」假象; 拒态以 proclog 响应体为准
            for _ in range(40):
                if "wb:push" in proclog: break
                pg.wait_for_timeout(400)
            jr = proclog.get("wb:push") or {}
            v = _pgq("SELECT count(*) FROM tc9w3 WHERE aae002=209912")
            step("s10y.hz_push_gs_reject", jr.get("appCode") == -1
                 and "aaa110" in str(jr.get("errMsg") or "") and v == n0,
                 {"appCode": jr.get("appCode"), "errMsg": str(jr.get("errMsg") or "")[:50], "rows": v})
            # --- s10z gs confirm 双行(种子名册→UI 报增成功 273GS001/报增失败) ---
            hp.locator("button:visible").filter(has_text="报增查询").first.click()
            kb = bool(hz_kv("共 2 人"))
            hz_row("273探针甲").locator("button", has_text="报增成功").first.click()
            pg.wait_for_timeout(800)
            dlg = pg.locator(".el-dialog:visible").first
            dlg.locator(".el-form-item", has_text="实际参保时间").locator("input").first.fill("2099-12-15")
            dlg.locator(".el-form-item", has_text="个人编号").locator("input").first.fill("273GS001")
            dlg.locator("button", has_text="登记").first.click()
            for _ in range(20):
                if _pgq("SELECT count(*) FROM tc9w_bp09 WHERE aae002=209912 AND aaa90w='1'") == "1": break
                pg.wait_for_timeout(400)
            hz_row("273探针乙").locator("button", has_text="报增失败").first.click()
            hz_prompt("减免未通过")
            for _ in range(20):
                if _pgq("SELECT count(*) FROM tc9w_bp09 WHERE aae002=209912 AND aaa90w='2'") == "1": break
                pg.wait_for_timeout(400)
            v = _pgq("SELECT count(*)||'/'||coalesce(sum(case when aaa90w='1' then 1 else 0 end),0) FROM tc9w_bp09 WHERE aae002=209912")
            step("s10z.hz_confirm_gs", kb and v == "2/1", {"roster": hz_kv(None, cap=1)[:40], "bp09": v})
            hp.locator("button:visible").filter(has_text="成功校验").first.click()
            kb = bool(hz_kv("通过 2"))
            v = _pgq("SELECT count(*) FROM tc9w3 WHERE aae002=209912 AND atc9w8='4'")
            step("s10z2.hz_check_gs", kb and v == "2", {"log": hz_kv(None, cap=1)[:50], "tc9w3_4": v})
            hp.locator("button:visible").filter(has_text="回盘提交").first.click()
            hz_confirm("确定")
            kb = bool(hz_kv("回盘提交完成"))
            v = _pgq(f"""SELECT (SELECT coalesce(atc90pb,'-') FROM tc90 WHERE atc900={TC_H})||'/'||
                (SELECT coalesce(aaa903::text,'-') FROM tc90 WHERE atc900={TC_H})||'/'||
                (SELECT coalesce(aaa009,'-') FROM tc90 WHERE atc900={TC_H})||'/'||
                (SELECT coalesce(atc90pb,'-') FROM tc90 WHERE atc900={TC_W})""")
            step("s10z3.hz_commit_gs", kb and v == "0/209912/273GS001/2", {"db": v, "log": hz_kv(None, cap=1)[:60]})
            # --- s10z4 gs jm 减免: 种 tc09_bp(aaa005=甲 aaa009) → 校验 → 提交(TC09 落账) ---
            pg1(f"""INSERT INTO tc09_bp (id, ace100, aae002, aaa005, aac003, aac002, abp001, abp002,
                bba004, atc9eh, atc900, aaa030, aaa020)
                VALUES (20991640, 20991603, 209912, '273GS001', '273探针甲', '{IDC_H}', '3200', '50',
                '100', '150', {TC_H}, {AA03H}, '{D}')""")
            hp.locator("button:visible").filter(has_text="减免校验").first.click()
            hz_prompt("20991603")
            kb = bool(hz_kv("减免校验(批次 20991603)"))
            step("s10z4.hz_jmcheck", kb and "通过 1" in hz_kv(None, cap=1), {"log": hz_kv(None, cap=1)[:60]})
            hp.locator("button:visible").filter(has_text="减免提交").first.click()
            hz_prompt("20991603")
            hz_confirm("确定")
            kb = bool(hz_kv("减免提交(批次 20991603)"))
            v = _pgq("SELECT count(*) FROM tc09 WHERE aae002=209912 AND aac003='273探针甲'")
            step("s10z5.hz_jmcommit", kb and v == "1", {"log": hz_kv(None, cap=1)[:60], "tc09": v})
            # --- s10z6 gs bc 补差: 种 bp08 → 校验(缺月 209911 仍过=忠实点) → 提交(TJ0B3 摊分) → 确认双态 ---
            pg1(f"""INSERT INTO tc9w_bp08 (id, ace100, aaa009, aac003, aae003, abp006, abp008, abp001, abp002,
                aae002, aaa030, aaa020)
                VALUES (20991619, 20991604, '273GS001', '273探针甲', '209912', '300', '300', '3200', '3200',
                209912, {AA03H}, '{D}')""")
            hp.locator("button:visible").filter(has_text="补差校验").first.click()
            hz_prompt("20991604")
            kb = bool(hz_kv("补差校验(批次 20991604)"))
            step("s10z6.hz_bccheck", kb and "通过 1" in hz_kv(None, cap=1),
                 {"log": hz_kv(None, cap=1)[:60], "note": "缺月209911仍置过=忠实(TdcbpCases.bcCheck)"})
            hp.locator("button:visible").filter(has_text="补差提交").first.click()
            hz_prompt("20991604")
            kb = bool(hz_kv("补差提交(批次 20991604)"))
            v = _pgq("SELECT count(*) FROM tj0b3 WHERE aae002=209912")
            vv = _pgq("SELECT bba004::text FROM tj0b3 WHERE aae002=209912 LIMIT 1")
            step("s10z7.hz_bccommit", kb and v == "1" and vv and float(vv) == 300.0,
                 {"log": hz_kv(None, cap=1)[:60], "tj0b3": v, "bba004": vv})
            hp.locator("button:visible").filter(has_text="补差确认").first.click()
            hz_confirm("确定")
            kb = bool(hz_kv("AAEZZZ=1"))
            vv = _pgq("SELECT coalesce(aaezzz::text,'-') FROM tj0b3 WHERE aae002=209912")
            step("s10z8.hz_bucha_gs1", kb and vv == "1", {"aaezzz": vv})
            hp.locator("button:visible").filter(has_text="取消确认").first.click()
            hz_confirm("确定")
            kb = bool(hz_kv("AAEZZZ=0"))
            vv = _pgq("SELECT coalesce(aaezzz::text,'-') FROM tj0b3 WHERE aae002=209912")
            step("s10z9.hz_bucha_gs0", kb and vv == "0", {"aaezzz": vv})
            # --- s10mg mg: confirm 恒拒(真发现#2: dlg 缺基数输入→abp004 空→「须填缴费基数」) ---
            hz_kind("市工伤")
            hp.locator("button:visible").filter(has_text="报增查询").first.click()
            kb = bool(hz_kv("共 1 人"))
            hz_row("273探针丙").locator("button", has_text="报增成功").first.click()
            pg.wait_for_timeout(800)
            dlg = pg.locator(".el-dialog:visible").first
            dlg.locator(".el-form-item", has_text="个人编号").locator("input").first.fill("273MG001")
            proclog.pop("wb:confirm", None)
            dlg.locator("button", has_text="登记").first.click()
            # 真发现#2 断言面: saveOk 走 api.wb, {appCode:-1,errMsg}(无 error 键)resolve 不抛(api.js:24)
            # → 无错误 toast 且 dlg.show=false 无条件关框(hz.js:75-76), rp.log=r.msg=undefined 假象;
            #   拒态以 proclog 响应体为准(HzController confirmMGongshang:646-647 返回「须填缴费基数」)
            for _ in range(40):
                if "wb:confirm" in proclog: break
                pg.wait_for_timeout(400)
            jr = proclog.get("wb:confirm") or {}
            v = _pgq("SELECT count(*) FROM tc9w_bp10 WHERE aae002=209912")
            step("s10mg1.hz_mg_confirm_reject", jr.get("appCode") == -1
                 and "缴费基数" in str(jr.get("errMsg") or "") and v == "0",
                 {"appCode": jr.get("appCode"), "errMsg": str(jr.get("errMsg") or "")[:40], "bp10": v,
                  "note": "HzController :647 必填 vs hz.js dlg abp004 仅 medical/hf 显形(:598/:601)"})
            pg1(f"""INSERT INTO tc9w_bp10 (id, aae002, aaa030, aaa020, aac002, aac003, abp004, abp005, abp006,
                abp007, aae003, atc900, aab001, aab004)
                VALUES (20991621, 209912, {AA03H}, '{D}', '{IDC_T}', '273探针丙', '3200', '280', '20',
                '100', '209912', {TC_T}, {UNIT}, '273探针单元')""")
            hp.locator("button:visible").filter(has_text="查询批次").first.click()
            kb = bool(hz_kv("共 1 行"))
            hp.locator("button:visible").filter(has_text="成功校验").first.click()
            kb = bool(hz_kv("通过 1"))
            v = _pgq("SELECT count(*) FROM tc9w4 WHERE aae002=209912 AND atc9w8='4'")
            step("s10mg2.hz_check_mg", kb and v == "1", {"log": hz_kv(None, cap=1)[:50], "tc9w4_4": v})
            # 过程级前置闸拦态(mgCommit count '2' 全月·隔离月天然安全): 种'2'行→「校验失败数据」
            pg1(f"""INSERT INTO tc9w_bp10 (id, aae002, aaa030, aaa020, aac002, aac003, abp004, aae003,
                ace10a, atc900, aab001, aab004)
                VALUES (20991622, 209912, {AA03H}, '{D}', '{IDC_I}', '273探针丁', '3200', '209912', '2', {TC_I}, {UNIT}, '273探针单元')""")
            hp.locator("button:visible").filter(has_text="回盘提交").first.click()
            hz_confirm("确定")
            kb = bool(hz_kv("提交失败"))
            step("s10mg3.hz_commit_mg_gate", kb and "校验失败数据" in hz_kv(None, cap=1),
                 {"log": hz_kv(None, cap=1)[:70]})
            pg1("DELETE FROM tc9w_bp10 WHERE id=20991622")
            hp.locator("button:visible").filter(has_text="回盘提交").first.click()
            hz_confirm("确定")
            kb = bool(hz_kv("回盘提交完成"))
            v = _pgq(f"SELECT coalesce(atc90pb,'-')||'/'||coalesce(aaa903::text,'-') FROM tc90 WHERE atc900={TC_T}")
            step("s10mg4.hz_commit_mg", kb and v == "0/209912", {"db": v, "log": hz_kv(None, cap=1)[:60]})
            # --- s10hf housingfund: push(atb90s 比例) → confirm → check → commit(终态置位 4) ---
            hz_kind("公积金")
            hz_push("s10hfa.hz_push_hf", "SELECT count(*) FROM tc9u WHERE aae002=209912 AND atc9u8<>'9'")
            hp.locator("button:visible").filter(has_text="报增查询").first.click()
            kb = bool(hz_kv("共 4 人"))
            hz_row("273探针甲").locator("button", has_text="登记回盘结果").first.click()
            pg.wait_for_timeout(800)
            dlg = pg.locator(".el-dialog:visible").first
            dlg.locator(".el-form-item", has_text="个人编号").locator("input").first.fill("GJ001")
            dlg.locator("button", has_text="登记").first.click()
            for _ in range(20):
                if _pgq(f"SELECT count(*) FROM tc9w_bp02 WHERE aae002=209912 AND aac003='273探针甲' AND abp002='正常'") == "1": break
                pg.wait_for_timeout(400)
            v = _pgq(f"SELECT coalesce(aaa001,'-')||'/'||coalesce(abp002,'-') FROM tc9w_bp02 WHERE aae002=209912 AND aac003='273探针甲'")
            step("s10hfb.hz_confirm_hf", v == "GJ001/正常", {"row": v, "roster": hz_kv(None, cap=1)[:40]})
            hp.locator("button:visible").filter(has_text="查询批次").first.click()
            kb = bool(hz_kv("共 1 行"))
            hp.locator("button:visible").filter(has_text="异动校验").first.click()
            kb = bool(hz_kv("通过 1"))
            step("s10hfc.hz_check_hf", kb, {"log": hz_kv(None, cap=1)[:60]})
            # gjCommit 对 tc9u_bp01 只 UPDATE 不 INSERT(TdcgjCases:198)——桶行由 hf 回盘文件导入路
            # (TdInsuranceStaffCases insertRow)创建; 探针未走上传故补种一行模拟导入产物,
            # commit 后断言其 aaa004 被回写为登记值 GJ001(实锚 UPDATE 腿)
            pg1(f"""INSERT INTO tc9u_bp01 (atc9u0, aae002, aaa100, aaa101, aaa004, aac003, abp001, aac002,
                abp002, aaa030, aaa031, atc900)
                VALUES (20991633, 209912, '{D}', '吉林省长春市', 'GJ000PLACE', '273探针甲', '01', '{IDC_H}',
                '正常', {AA03H}, '273探针户头', {TC_H})""")
            hp.locator("button:visible").filter(has_text="回盘提交").first.click()
            hz_confirm("确定")
            kb = bool(hz_kv("公积金回盘提交完成"))
            v = _pgq(f"""SELECT (SELECT count(*) FROM tc9u WHERE aae002=209912 AND atc9u8='4')||'/'||
                (SELECT coalesce(atc90w,'-') FROM tc90 WHERE atc900={TC_H})||'/'||
                (SELECT coalesce(aaa004,'-') FROM tc90 WHERE atc900={TC_H})||'/'||
                (SELECT coalesce(aaa004,'-') FROM tc9u_bp01 WHERE atc9u0=20991633)""")
            step("s10hfd.hz_commit_hf", kb and v == "4/0/GJ001/GJ001",
                 {"log": hz_kv(None, cap=1)[:80], "db": v})
            # push 锁复验(API 直调·前端 pushLocked disabled 态同册·HzController :59-63 后端兜底)
            _rq = urllib.request.Request(NEW + "/wb/hz/push",
                data=json.dumps({"ym": HY, "kind": "housingfund", "aab001": UNIT, "aae011": "jiaq"}).encode(),
                headers={"Content-Type": "application/json"})
            jr = json.load(urllib.request.urlopen(_rq, timeout=60))
            step("s10hfe.hz_push_locked", jr.get("appCode") == -1 and "当月数据已经回盘" in str(jr.get("errMsg") or ""),
                 {"appCode": jr.get("appCode"), "errMsg": str(jr.get("errMsg") or "")[:50]})
            # --- s10hff hf fc 封存: 种 tc9u_bp02 乙 → 切桶 → 校验(cleaned) → 提交(新开户) ---
            pg1(f"""INSERT INTO tc9u_bp02 (atc9u0, aae002, aaa100, aaa101, aaa001, aac003, abp001, aac002,
                abp002, aaa030, aaa031)
                VALUES (20991630, 209912, '{D}', '吉林省长春市', 'GJ002', '273探针乙', '2099-12-01', '{IDC_W}',
                '封存', {AA03H}, '273探针户头')""")
            hz_bucket("封存")
            hp.locator("button:visible").filter(has_text="查询批次").first.click()
            kb = bool(hz_kv("共 1 行"))
            hp.locator("button:visible").filter(has_text="封存校验").first.click()
            kb = bool(hz_kv("封存校验"))
            step("s10hfg.hz_fccheck", kb, {"log": hz_kv(None, cap=1)[:60]})
            hp.locator("button:visible").filter(has_text="封存提交").first.click()
            kb = bool(hz_kv("封存提交"))
            v = _pgq(f"""SELECT (SELECT coalesce(aaa004,'-') FROM tc90 WHERE atc900={TC_W})||'/'||
                (SELECT coalesce(ace10a,'-')||'/'||coalesce(ace10b,'-') FROM tc9u_bp02 WHERE atc9u0=20991630)""")
            step("s10hfh.hz_fccommit", kb and v == "GJ002/1/新开户", {"log": hz_kv(None, cap=1)[:70], "db": v})
            # --- s10hfi hf yy 异议: 种 tc9u_bp03 两行(启封+异议) → 校验 → 提交(启封/异议) ---
            for _y0, _abp3 in ((20991631, "100066835,状态封存"), (20991632, "公积金缴存异议")):
                pg1(f"""INSERT INTO tc9u_bp03 (atc9u0, aae002, aaa020, aaa030, aaa031, abp001, abp002, abp003,
                    atc900, aac002, aac003)
                    VALUES ({_y0}, 209912, '{D}', {AA03H}, '273探针户头', '2099-12-01', '{IDC_W}', '{_abp3}',
                    {TC_W}, '{IDC_W}', '273探针乙')""")
            hz_bucket("异议")
            hp.locator("button:visible").filter(has_text="查询批次").first.click()
            kb = bool(hz_kv("共 2 行"))
            hp.locator("button:visible").filter(has_text="异议校验").first.click()
            kb = bool(hz_kv("异议校验"))
            step("s10hfj.hz_yycheck", kb, {"log": hz_kv(None, cap=1)[:60]})
            hp.locator("button:visible").filter(has_text="异议提交").first.click()
            kb = bool(hz_kv("异议提交"))
            v = _pgq(f"""SELECT (SELECT coalesce(atc90w,'-') FROM tc90 WHERE atc900={TC_W})||'/'||
                (SELECT coalesce(atc9u1,'-')||'/'||coalesce(atc9uy,'-') FROM tc9u WHERE atc900={TC_W} AND aae002=209912 LIMIT 1)""")
            step("s10hfk.hz_yycommit", kb and v == "2/2/2", {"log": hz_kv(None, cap=1)[:70], "db": v})
            # 块尾: tc90 四人退出隔离月(布点恢复 TC_W 跨年形/TC_T 省直/aaa303 逐人; 行级删除交批尾 cleanup)
            pg1(f"""UPDATE tc90 SET aae002=202512, atc90c='{HZ_SAVED.get("atc90c","2026-01-01")}', atb90s='{HZ_SAVED.get("atb90s","12:7")}',
                aaa401=NULL, aaa402=NULL, aaa404=NULL, aaa407=NULL,
                atc90p='0', atc90pa='0', atc90w='0', atc90pb='0',
                aaa201=NULL, aaa203=NULL, aaa208=NULL, aaa204=NULL, aaa209=NULL,
                aaa603=202601, aaa604=NULL, aaa608=NULL,
                aaa501=NULL, aaa503=NULL, aaa504=NULL, aaa508=NULL,
                aaa903=NULL, aaa904=NULL, aaa908=NULL, aaa909=NULL,
                aaa001=NULL, aaa004=NULL, aaa009=NULL, aaa005='273YB'||right(atc900::text,3)
                WHERE atc900 IN {TCS}""")
            pg1(f"""UPDATE tc90 SET aaa401='1', aaa407='1', aaa201=202501, aaa203=202511, aaa208=202612,
                aaa501=202508, aaa503=202511, aaa508=202612, atc905=80000, aaa303=6000 WHERE atc900={TC_W}""")
            pg1(f"UPDATE tc90 SET aaa120='{DS}' WHERE atc900={TC_T}")
            pg1(f"""UPDATE tc90 SET aaa303=CASE atc900 WHEN {TC_H} THEN 5000 WHEN {TC_W} THEN 6000
                WHEN {TC_T} THEN 5500 ELSE 5000 END WHERE atc900 IN {TCS}""")
            for tg, tb, wh in (("s10_tc9w_bp", "tc9w_bp", "aae002=209912"), ("s10_tc9w", "tc9w", "aae002=209912"),
                ("s10_tc9w1", "tc9w1", "aae002=209912"), ("s10_tc9w_bp04", "tc9w_bp04", "aae002=209912"),
                ("s10_tc9w2", "tc9w2", "aae002=209912"), ("s10_tc9w_bp01", "tc9w_bp01", "aae002=209912"),
                ("s10_tc9w_bp06", "tc9w_bp06", "aae002='209912'"), ("s10_tc9w_bp07", "tc9w_bp07", "aae002=209912"),
                ("s10_tj0b2", "tj0b2", "aae002=209912"), ("s10_tc9w3", "tc9w3", "aae002=209912"),
                ("s10_tc9w_bp09", "tc9w_bp09", "aae002=209912"), ("s10_tc09", "tc09", "aae002=209912"),
                ("s10_tc9w_bp08", "tc9w_bp08", "aae002=209912"), ("s10_tj0b3", "tj0b3", "aae002=209912"),
                ("s10_tc9w4", "tc9w4", "aae002=209912"), ("s10_tc9w_bp10", "tc9w_bp10", "aae002=209912"),
                ("s10_tc9u", "tc9u", "aae002=209912"), ("s10_tc9w_bp02", "tc9w_bp02", "aae002=209912"),
                ("s10_tc9u_bp02", "tc9u_bp02", "aae002=209912"), ("s10_tc9u_bp03", "tc9u_bp03", "aae002=209912"),
                ("s10_tc9w_bp05", "tc9w_bp05", "aae002=209912"),
                ("s10_tc08", "tc08", f"atc900 IN {TCS} AND aae002=209912")):
                dump_after(tg, tb, wh)

        # ===== s11 social 报盘导出(文件面断言·O 链无腿=有意增强, 键册 §三10) =====
        if "social" in FAMILIES:
            pg.goto(NEW + "/?tab=social", wait_until="networkidle", timeout=60000); pg.wait_for_timeout(1500)
            sp = pg.locator(".page").first
            sp.locator(".el-form-item:visible", has_text="年月").locator("input").first.fill("2025-12")
            pg.wait_for_timeout(300)
            sp.locator("button:visible").filter(has_text="报盘查询").first.click()
            kb = kv_wait("报增名册", nth=0)
            step("s11.social_load", kb, {"log": kv_text(pg, 0)[:50]})
            okf = False; nb = 0
            try:
                raw = urllib.request.urlopen(
                    NEW + "/wb/roster-export?kind=social&flow=add&ym=202512&aae011=jiaq", timeout=120).read()
                nb = len(raw); okf = nb > 500 and raw[:2] == b"PK"
            except Exception as e:
                pass
            step("s11.social_export", okf, {"bytes": nb})

        # ===== 批尾: audit delta + wire500 申报 =====
        a1 = int(_pgq("SELECT count(*) FROM wb_audit_log"))
        out["audit_delta"] = a1 - out.get("audit0", a1)
        out["proclog_keys"] = sorted(proclog.keys())
        step("z.wire500_note", True, {"wire500": out["wire500"], "audit_delta": out["audit_delta"]})

        json.dump(AFTER, open(W + "/pg_after_w6_partial.json", "w"), ensure_ascii=False, indent=1, default=str)
        b.close()
    cleanup()
    residue = {}
    for tbl, wh in (("tc90", f"atb930={UNIT} OR aac001 IN {PCS} OR aac002='{P_NEW}'"), ("ac01", f"aac001 IN {PCS} OR aac002='{P_NEW}' OR aac002='{IDC_BK}'"),
                    ("tc90_yy", f"tc90yyid={YYID}"), ("tc9w1", f"atc9w0=20991601"),
                    ("tc93", f"atc930={T93}"), ("tc08", f"atc900 IN {TCS}"),
                    ("tc90_qdls", f"atc900 IN {TCS}"), ("tb91", f"atb91z IN {TCS}"),
                    ("tc90_bp", f"aac002='{P_NEW}'"), ("tc90_bp2", f"aac002='{IDC_H}'"),
                    ("tc90_bp3", f"aac002='{IDC_H}'"), ("tc90_bp4", f"aac002='{IDC_H}'"),
                    ("tc90_list", f"aac002='{P_NEW}'"),
                    ("ab01", f"aab001={UNIT}"), ("tb93", f"atb930={UNIT}"),
                    ("tb90", f"atb900={TB95}"), ("aa03", f"aaa030={AA03H}"),
                    ("tc04_bp", "aaa005 LIKE '273YB%'"), ("tc05_bp", "atb9b1='273POLY01'"),
                    ("tc06_bp", f"aac002 IN ('{IDC_H}','{IDC_W}','{IDC_T}','{IDC_I}')"),
                    ("tc07_bp", f"aac002 IN ('{IDC_H}','{IDC_W}','{IDC_T}','{IDC_I}')"),
                    ("td04_bp", f"aac002 IN ('{IDC_H}','{IDC_W}','{IDC_T}','{IDC_I}')"),
                    ("tb9b", "atb9b0=20991501"),
                    ("tc04", f"atc900 IN {TCS}"), ("tc05", f"atc900 IN {TCS}"),
                    ("tc06", f"aac001 IN {PCS}"), ("tc07", f"atc900 IN {TCS} AND datasource='10'"),
                    ("td04", f"atc900 IN {TCS}"),
                    ("tb97_bp", "abp002 IN ('273探针到账单笔','273探针到账工行')"),
                    ("tb97_bp01", "abp003='273探针到账建行'"), ("tb97_bp02", "abp003='273探针到账吉林'"),
                    ("tb97", "aab004 IN ('273探针到账单笔','273探针到账工行','273探针到账建行','273探针到账吉林')"),
                    ("tb99_bp", "abp001='273探针发票抬头'"), ("tb99", "atb99y='273探针发票抬头'"),
                    ("tc30_bp", f"aac002 IN ('{IDC_H}','{IDC_W}','{IDC_T}','{IDC_I}','{IDC_BK}','123')"),
                    ("tc30_bp04", f"aac002 IN ('{IDC_H}','{IDC_W}','{IDC_T}','{IDC_I}','{IDC_BK}')"),
                    ("tc31_bp", f"aac002 IN ('{IDC_H}','{IDC_W}','{IDC_T}','{IDC_I}','{IDC_BK}')"),
                    ("tc32_bp", f"aac002 IN ('{IDC_H}','{IDC_W}','{IDC_T}','{IDC_I}','{IDC_BK}','123')"),
                    ("tc93_ssbp", f"aac002 IN ('{IDC_H}','{IDC_W}','{IDC_T}','{IDC_I}','{IDC_BK}')"),
                    ("tc30", f"aac002 IN ('{IDC_H}','{IDC_W}','{IDC_T}','{IDC_I}')"),
                    ("tc31", f"aac002 IN ('{IDC_H}','{IDC_W}','{IDC_T}','{IDC_I}')"),
                    ("tc32", f"aac002 IN ('{IDC_H}','{IDC_W}','{IDC_T}','{IDC_I}','{IDC_BK}')"),
                    ("tc93_ss", "year='2099'"), ("tc93_db", "aae002=2099"),
                    ("tc30_bp01", f"aaa030={AA03H}"), ("tc30_bp02", f"aaa030={AA03H}"),
                    ("tc30_bp03", f"aaa030={AA03H}"),
                    # hz 域(275·隔离月): 六险种名册+回盘桶+落账全按 aae002=209912; hz 种 tc93 按专用号
                    ("tc9w", "aae002=209912"), ("tc9w1", "aae002=209912"),
                    ("tc9w2", "aae002=209912"), ("tc9w3", "aae002=209912"),
                    ("tc9w4", "aae002=209912"), ("tc9u", "aae002=209912"),
                    ("tc9w_bp", "aae002=209912"), ("tc9w_bp01", "aae002=209912"),
                    ("tc9w_bp02", "aae002=209912"), ("tc9w_bp04", "aae002=209912"),
                    ("tc9w_bp05", "aae002=209912"), ("tc9w_bp06", "aae002='209912'"),
                    ("tc9w_bp07", "aae002=209912"), ("tc9w_bp08", "aae002=209912"),
                    ("tc9w_bp09", "aae002=209912"), ("tc9w_bp10", "aae002=209912"),
                    ("tc9u_bp01", "aae002=209912"), ("tc9u_bp02", "aae002=209912"),
                    ("tc9u_bp03", "aae002=209912"), ("tc09", "aae002=209912"),
                    ("tc09_bp", "aae002=209912"), ("tj0b2", "aae002=209912"),
                    ("tj0b3", "aae002=209912"), ("tc93", "atc930 IN (20990963,20990964,20990965,20990966)")):
        try:
            residue[tbl] = int(pg1(f"SELECT count(*) FROM {tbl} WHERE {wh}"))
        except Exception as e:
            residue[tbl] = str(e)[:40]
    out["residue"] = residue
    fails = [s for s in out["steps"] if not s["ok"]]
    out["verdict"] = "PASS" if not fails and all(v == 0 for v in residue.values()) else "FAIL"
    json.dump(out, open(W + "/side_w6_realpoint.json", "w"), ensure_ascii=False, indent=1)
    print("VERDICT", out["verdict"], f"steps={len(out['steps'])} fail={len(fails)} residue={residue}")

if __name__ == "__main__":
    try:
        cleanup()   # 批始重入(O00b 恒行)
    except Exception:
        pass
    run()
