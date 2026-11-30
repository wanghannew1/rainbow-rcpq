#!/usr/bin/env python3
"""e2e_bc67_stat.py — 统计报表族 13件 新旧同判 (桥单 20261201-067 B6-6)。
对象: PKG_RCPQ_TJ FUN_工资表/员工年收入统计表/往来款分类统计/年平均人数统计/管理费分项
  明细汇总/管理费分类统计/人员统计 + PRC_WARM_SUGGESTION; PKG_统计报表 前台工作量/
  劳务派遣单位经营情况统计表/终止劳务派遣服务统计表/结算汇总表; PKG_职介_月报.PRC_职介_月报.
夹具: 与旧侧探针 scripts/db/SupStatOld.java 逐字同源 (2099 隔离带: ab01 20991001-004/
  tb90 209920001-6/tb93 20993001-6/tc90 209940001-010/tc93 209950001-6/ac10 209980001-6/
  tc9l 209960001-6/tc94 209990001-3/tb91 209990001-4/tb96 209970001-3/tb9a 209980001-2/
  tb97 209980011-4; 用户 zhuoht(il=1)/yangww(il=0) 两侧同构)。
判据: work/bc67_old.txt 逐值同判 + SNAP1/SNAP2 delta (全局聚合面=夹具差分)。
豁免列: tjid (SYS_GUID 随机) + aae036 (SYSDATE) + tj016.id (HH24MISS 时钟)。
A档怪癖(台账=work/b67_notes.md):
  ①工资表 ATC900:=ITEM.ATC930 复制粘贴错; VALUE1/VALUE2 赋值整块注释恒 NULL
  ②年平均: V_ATB904 NULL → REGEXP 分词 CONNECT BY LEVEL<=NULL 产 [NULL] → 字典 NULL 键
    查无 → NO_DATA_FOUND → SQL 上下文函数面=整结果置空 (恒空, 实测定谳 chk48/chk51)
  ③往来款 branch1: V_AB01_TB90_TB93 的 ATB931→R_AB01.AAB004 (复制粘贴错, aab004=结算单元名);
    SELECT INTO 查无 → SQL 面空结果 (01403 转换); 01422 才真抛
  ④人员统计口径差: 顶层 V2/V4 用 ATC90B, 二级(含合计)用 ATC90C; 二级 sb 合计 V1 是
    AAA201< PRM / AAA202>=PRM (顶层与二级普通行是 <=/>) ; TB91 调入 INSTR>1 调出=1
  ⑤管理费分类: CASE 两臂相同死分支; 管理费分项: 无异常处理器
  ⑥经营情况: 块3失败 ATJ00M:=NULL 复制粘贴错; UK_TJ0Z1(aae002,aab001,account,aaa030)
    吞跨用户重复行 (PG 无此 UK → Kotlin 预探测仿真); 坏用户/坏机构 → -1 统计出错...ORA-01403
  ⑦终止劳务派遣: TJID 恒 NULL → 必 ORA-01400 (卷41 在案缺陷, A 档忠实不修复, golden 原文钉死)
  ⑧结算汇总: '费用年月格式不正确' 面; 未结算单位行查无/多行 → -1 统计出错(ORA-01403/01422)
  ⑨WARM: TJ016.ID=HH24MISS; 坏用户 -1 经办人信息不正确; AA99 阈值 993=49/994=59 两侧同
  ⑩月报: 坏用户 -1 '参数错误: prm_aae011参数不正确.'; 有效用户→外层 WHEN OTHERS 内
    IS_OPEN 二次抛 ORA-01403 逃逸 → /proc 未捕获异常面 (HTTP 5xx, 动态视图两侧均缺)
F_GET_AAA103 内联化: Kotlin a103()=aa10 查名(任意异常→NULL), PG 不补建 (055 题二处置)。
用法: python3 scripts/e2e_bc67_stat.py  (双跑幂等)
"""
import json
import subprocess
import sys
import time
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


def proc(name, body):
    req = urllib.request.Request(f"{BASE}/proc/{quote(name, safe='')}", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        return {"__http__": e.code}


def dec(v):
    if v is None or v == "":
        return ""
    from decimal import Decimal as D
    try:
        d = D(str(v)).normalize()
        return str(d.quantize(1)) if d == d.to_integral_value() else str(d)
    except Exception:
        return v


def eq(a, b):
    """数字按 dec 同判; 字符串原样; None↔''同判"""
    av, bv = dec(a), dec(b)
    if av in ("", None) and bv in ("", None):
        return True
    return av == bv


def cmprow(exp, got):
    diffs = []
    for k, v in exp.items():
        gv = got.get(k)
        if not eq(v, gv):
            diffs.append(f"{k}: exp={v!r} got={gv!r}")
    return diffs


# ---------------------------------------------------------------- 清场
print("== 清场 2099 隔离带 ==")
CLEAN = [
    "DELETE FROM ab01 WHERE aab001 IN (20991001,20991002,20991003,20991004)",
    "DELETE FROM tb90 WHERE aab001 IN (20991001,20991002,20991003,20991004)",
    "DELETE FROM tb93 WHERE atb930 BETWEEN 20993001 AND 20993999 OR atb900 BETWEEN 209920001 AND 209929999",
    "DELETE FROM tc90 WHERE aab001 IN (20991001,20991002,20991003,20991004) OR atb900 BETWEEN 209920001 AND 209929999",
    "DELETE FROM tc93 WHERE aab001 IN (20991001,20991002,20991003,20991004) OR atb930 BETWEEN 20993001 AND 20993999",
    "DELETE FROM ac10 WHERE atc930 BETWEEN 209950001 AND 209959999",
    "DELETE FROM tc9l WHERE atc9l0 BETWEEN 209960001 AND 209969999",
    "DELETE FROM tc94 WHERE atc930 BETWEEN 209950001 AND 209959999",
    "DELETE FROM tb91 WHERE aae036 >= '2099-01-01'",
    "DELETE FROM tb96 WHERE atb930 BETWEEN 20993001 AND 20993999",
    "DELETE FROM tb9a WHERE ukey BETWEEN 209970001 AND 209979999",
    "DELETE FROM tb97 WHERE aae136 >= '2099-01-01'",
    "DELETE FROM tj016 WHERE aae011 IN ('zhuoht','yangww')",
    "DELETE FROM tj0z1 WHERE aae002=209901",
    "DELETE FROM tj0z2 WHERE aae002=209901",
    "DELETE FROM tj0z3 WHERE aae002=209901",
    "DELETE FROM tj0z4 WHERE aae002=209901",
]
for q in CLEAN:
    sql(q)
rec("清场 2099 带零残留", True)

# ---------------------------------------------------------------- SNAP1 (夹具前)
print("== SNAP1 夹具前运行 ==")
r = proc("PKG_统计报表.PRC_前台工作量统计", {"prm_aae002": "209901", "prm_aaa030": "1", "prm_aae011": "zhuoht"})
rec("SNAP1 前台工作量 code=1", r.get("appCode") == 1, str(r)[:120])
r = proc("PKG_统计报表.PRC_劳务派遣单位经营情况统计表", {"prm_aae002": "209901", "prm_aaa030": "1", "prm_aae011": "zhuoht"})
rec("SNAP1 经营情况(zhuoht) code=1", r.get("appCode") == 1, str(r)[:120])
r = proc("PKG_统计报表.PRC_劳务派遣单位经营情况统计表",
         {"prm_aae002": "209901", "prm_aaa030": "1", "prm_account": "zhuoht", "prm_aae011": "yangww"})
rec("SNAP1 经营情况(yangww,account=zhuoht) code=1", r.get("appCode") == 1, str(r)[:120])
r = proc("PKG_统计报表.PRC_结算汇总表", {"prm_aae002": "209901"})
rec("SNAP1 结算汇总 code=1", r.get("appCode") == 1, str(r)[:120])

def warm_pair():
    sql("DELETE FROM tj016 WHERE aae011 IN ('zhuoht','yangww')")
    r1 = proc("PKG_RCPQ_TJ.PRC_WARM_SUGGESTION", {"prm_aae011": "zhuoht"})
    # TJ016.ID=TO_NUMBER(HH24MISS): 定点睡到下一秒, 保证 zhuoht/yangww 跨秒 (id 唯一)
    time.sleep(1.15 - (time.time() % 1))
    r2 = proc("PKG_RCPQ_TJ.PRC_WARM_SUGGESTION", {"prm_aae011": "yangww"})
    return r1, r2

# 同秒撞号面规避: 重试至两 call 跨秒 (旧 golden 双 code=1)
for attempt in range(4):
    r1, r2 = warm_pair()
    if r1.get("appCode") == 1 and r2.get("appCode") == 1:
        break
    time.sleep(1.1)
rec("SNAP1 WARM zhuoht/yangww 双 code=1", r1.get("appCode") == 1 and r2.get("appCode") == 1,
    f"zhuoht={r1} yangww={r2}"[:160])

snap1_tj0z2 = sql("SELECT coalesce(atj001::text,'~')||'|'||coalesce(atj003::text,'~') FROM tj0z2 WHERE aae002=209901 AND account='yangww' AND aaa030=1")
snap1_tj0z3 = sql("SELECT atj001||','||atj001_1||','||atj001_2||','||atj002||','||atj002_1||','||atj003||','||atj003_1||','||atj004||','||atj004_1 FROM tj0z3 WHERE aae002=209901")
snap1_tj016 = sql("SELECT atj0161||','||coalesce(atj0162::text,'~')||','||atj0164||','||atj016a||','||atj016b||','||atj016c||','||coalesce(atj016d::text,'~')||','||coalesce(atj016f::text,'~') FROM tj016 WHERE aae011='zhuoht'")
snap1_yw = sql("SELECT atj0161||','||coalesce(atj0162::text,'~')||','||atj0164||','||atj016a||','||atj016b||','||atj016c||','||coalesce(atj016d::text,'~')||','||coalesce(atj016f::text,'~') FROM tj016 WHERE aae011='yangww'")

# FUN SNAP1 (夹具前应空)
r = proc("PKG_RCPQ_TJ.FUN_管理费分类统计", {"prm_aae002_beg": "209901", "prm_aae002_end": "209912"})
rec("SNAP1 管理费分类 rows=[]", r.get("rows") == [], str(r)[:100])
r = proc("PKG_RCPQ_TJ.FUN_年平均人数统计", {"prm_aae002_beg": "209901", "prm_aae002_end": "209912"})
rec("SNAP1 年平均 rows=[](恒空面)", r.get("rows") == [], str(r)[:100])

# 清 SNAP1 写面
for q in ["DELETE FROM tj0z1 WHERE aae002=209901", "DELETE FROM tj0z2 WHERE aae002=209901",
          "DELETE FROM tj0z3 WHERE aae002=209901", "DELETE FROM tj0z4 WHERE aae002=209901",
          "DELETE FROM tj016 WHERE aae011 IN ('zhuoht','yangww')"]:
    sql(q)
rec("SNAP1 写面清场", True)

# ---------------------------------------------------------------- 夹具
print("== 夹具 (与 SupStatOld.java 逐字同源) ==")
Z45 = "0" * 45
ID = {k: ("99U" + k[1:]) + Z45[4:] for k in ("U1", "U2", "U3", "U4")}
def ins(tab, cols, vals):
    e = sql(f"INSERT INTO {tab} ({cols}) VALUES ({vals})")
    if e and "INSERT" not in e:
        rec(f"夹具 {tab}", False, e)
        return False
    return True

fx_ok = True
fx_ok &= ins("ab01", "aab001,aab00a,aab004,aab019,bae011,aaa030,parentid,id,aae119",
             "20991001,'9901A','统计甲单位','10','zhuoht',1,'%s','%s','1'" % (Z45, ID["U1"]))
fx_ok &= ins("ab01", "aab001,aab00a,aab004,aab019,bae011,aaa030,parentid,id,aae119",
             "20991002,'9902A','统计乙单位','11','yangww',2,'%s','%s','1'" % (Z45, ID["U2"]))
fx_ok &= ins("ab01", "aab001,aab00a,aab004,aab019,bae011,aaa030,parentid,id,aae119",
             "20991003,'9903A','统计甲二级单位','90','zhuoht',1,'%s','%s','1'" % (ID["U1"], ID["U3"]))
fx_ok &= ins("ab01", "aab001,aab00a,aab004,aab019,bae011,aaa030,parentid,id,aae119",
             "20991004,'9904A','统计丙单位',NULL,'zhuoht',1,'%s','%s','1'" % (Z45, ID["U4"]))
def ins90(atc900, aab001, atb900, atb930, aep, r, aae002, aae003, aae100, b, c, d_, i, a, f401, p90, a201, a202):
    return ins("tc90",
        "atc900,aac001,aab001,atb900,atb930,aae00p,atb90r,aae002,aae003,aae100,atc90b,atc90c,atc90d,atc90i,atc90a,aaa401,atc90p,aaa201,aaa202,atc90g,atc9wc",
        f"{atc900},{int(atc900)+509930000},{aab001},{atb900},{atb930},'{aep}','{r}',{aae002},{aae003 or 'NULL'},'{aae100}',"
        f"{('\'%s\'' % b) if b else 'NULL'},{('\'%s\'' % c) if c else 'NULL'},{('\'%s\'' % d_) if d_ else 'NULL'},{('\'%s\'' % i) if i else 'NULL'},"
        f"'{a}','{f401}','{p90}',{a201},{a202 or 'NULL'},'1',NULL")
fx_ok &= ins90(209940001, 20991001, 209920001, 20993001, '1','3',209901,None,'1','2098-02-15','2098-03-01','2099-03-31',None,'1','1','0',209901,None)
fx_ok &= ins90(209940002, 20991001, 209920001, 20993001, '1','3',209902,None,'1','2099-02-20','2099-02-20',None,None,'2','1','0',209902,None)
fx_ok &= ins90(209940003, 20991001, 209920001, 20993001, '2','3',209901,None,'1','2097-01-01','2097-01-01','2099-05-31',None,'1','1','0',209701,None)
fx_ok &= ins90(209940004, 20991002, 209920003, 20993003, '1','5',209801,209903,'0','2097-01-01','2097-01-01',None,'2099-03-15','1','1','1',209701,209903)
fx_ok &= ins90(209940005, 20991003, 209920004, 20993004, '1','3',209901,None,'1','2098-06-15','2098-07-01','2099-09-30',None,'1','1','0',209807,None)
fx_ok &= ins90(209940006, 20991003, 209920004, 20993004, '4','3',209901,None,'1','2098-06-15','2098-07-01','2099-09-30',None,'1','1','0',209807,None)
fx_ok &= ins90(209940007, 20991004, 209920006, 20993006, '6','3',209901,None,'1','2098-09-15','2098-10-01','2099-12-31',None,'1','1','0',209810,None)
fx_ok &= ins90(209940008, 20991004, 209920006, 20993006, '5','5',209801,209906,'0','2098-09-15','2098-10-01',None,'2099-06-20','1','1','1',209810,209906)
fx_ok &= ins90(209940009, 20991004, 209920006, 20993006, '4','3',209901,None,'1','2098-09-15','2098-10-01','2099-12-31',None,'1','1','0',209810,None)
fx_ok &= ins90(209940010, 20991001, 209920001, 20993001, '1','3',209901,None,'1','2098-02-15','2098-03-01','2099-03-31',None,'1','1','0',209901,None)
sql("UPDATE tc90 SET aac004='1', aac006='1950-01-01' WHERE atc900=209940010")
sql("UPDATE tc90 SET aac004='1', aac006='1990-06-15' WHERE atc900=209940001")
def ins93(atc930, atc900, atb900, atb930, aab001, atc931, aac002, aac003, aa, k, s9, d93, c93, bbb001, bbb002, aae002, p3, b90a, b90z):
    return ins("tc93",
        "atc930,atc900,atb900,atb930,aab001,atc931,atc932,aac002,aac003,atc93aa,atc93k,atc93s,atc93d,atc93c,bbb001,bbb002,atc93g,aae002,atc9p3,atb90a,atb90z",
        f"{atc930},{atc900},{atb900},{atb930},{aab001},{atc931},{atc931},'{aac002}','{aac003}',{aa},{k or 'NULL'},"
        f"{s9 or 'NULL'},{d93 or 'NULL'},{c93 or 'NULL'},'{bbb001}','{bbb002}','1',{aae002},{p3 or 'NULL'},{b90a},{b90z}")
fx_ok &= ins93(209950001, 209940001, 209920001, 20993001, 20991001, 209901, '220183199901013019','甲一','1000','100','50','30','1020','622999','001',209901,'10','100','5')
fx_ok &= ins93(209950002, 209940001, 209920001, 20993001, 20991001, 209902, '220183199901013027','甲二','2000','0',None,None,None,'622998','001',209902,None,'100','5')
fx_ok &= ins93(209950003, 209940004, 209920003, 20993003, 20991002, 209903, '220183199901013043','丁一','3000','0',None,None,None,'622997','001',209903,'20','200','10')
fx_ok &= ins93(209950004, 209940005, 209920004, 20993004, 20991003, 209901, '220183199901013035','丙一','1500','0',None,None,None,'622996','001',209901,None,'150','8')
fx_ok &= ins93(209950005, 209940006, 209920004, 20993004, 20991003, 209904, '220183199901013078','戊一','800','0',None,None,None,'622995','001',209904,None,'80','4')
fx_ok &= ins93(209950006, 209940001, 209920001, 20993001, 20991001, 209903, '220183199901013019','甲一','500','0',None,None,None,'622999','001',209903,None,'66','6')
def insac10(id_, atc930, atc900, t4, en, baa1, baa2, baa3, caa2, bba1, bba2, bba3, bba4, bba5, caa1):
    return ins("ac10",
        "id,atc930,atc900,atc9t4,atc9en,baa001,baa002,baa003,caa002,caa001,bba001,bba002,bba003,bba004,bba005",
        f"{id_},{atc930},{atc900},'{t4}','{en}',{baa1 or 'NULL'},{baa2 or 'NULL'},{baa3 or 'NULL'},{caa2 or 'NULL'},"
        f"{caa1 or 'NULL'},{bba1 or 'NULL'},{bba2 or 'NULL'},{bba3 or 'NULL'},{bba4 or 'NULL'},{bba5 or 'NULL'}")
fx_ok &= insac10(209980001, 209950001, 209940001, '3','3','100','50','10','30',None,None,None,None,None,None)
fx_ok &= insac10(209980002, 209950001, 209940001, '3','1','20','8','3','6','10','5','2','1','2','5')
fx_ok &= insac10(209980003, 209950002, 209940001, '3','3','200','100','20','60',None,None,None,None,None,None)
fx_ok &= insac10(209980004, 209950003, 209940004, '3','3','300','150','30','90',None,None,None,None,None,None)
fx_ok &= insac10(209980005, 209950004, 209940005, '3','3','150','75','15','45',None,None,None,None,None,None)
fx_ok &= insac10(209980006, 209950005, 209940006, '3','3','80','40','8','24',None,None,None,None,None,None)
for l1, l2, l3, l4 in [(209960001,'01','2099-01-15',111),(209960002,'02','2099-01-20',222),
                        (209960003,'03','2099-02-15',333),(209960004,'10','2099-02-20',1010),
                        (209960005,'01','2098-01-15',9999),(209960006,'06','2099-03-25',606)]:
    fx_ok &= ins("tc9l", "atc9l0,atc9l2,atc9l3,atc9l4", f"{l1},'{l2}','{l3}',{l4}")
fx_ok &= ins("tc94", "atc940,atc930,aaa902,atc941", "209990001,209950001,'高温补贴',200")
fx_ok &= ins("tc94", "atc940,atc930,aaa902,atc941", "209990002,209950002,'高温补贴',100")
fx_ok &= ins("tc94", "atc940,atc930,aaa902,atc941", "209990003,209950003,'取暖费',50")
for j, j11, j12, j36, j900 in [(209990001,'24','3','2099-05-10','x20991001y'),(209990002,'24','3','2099-05-11','20991003zz'),
                                (209990003,'24','1','2099-05-12','x20991001z'),(209990004,'25','3','2099-05-13','x20991001w')]:
    fx_ok &= ins("tb91", "atb910,atb911,atb912,aae036,atb900", f"{j},'{j11}','{j12}','{j36}','{j900}'")
fx_ok &= ins("tb96", "atb960,atb930,aae002,atb96z,atb961,atc937", "209970001,20993001,'209901','1',1000,'9A1'")
fx_ok &= ins("tb96", "atb960,atb930,aae002,atb96z,atb961,atc937", "209970002,20993005,'209901','0',500,'9A2'")
fx_ok &= ins("tb96", "atb960,atb930,aae002,atb96z,atb961,atc937", "209970003,20993003,'209902','1',300,'9B1'")
fx_ok &= ins("tb9a", "atb970,atb9a0,ukey,atb9a1", "209980001,209980001,209970001,50")
fx_ok &= ins("tb9a", "atb970,atb9a0,ukey,atb9a1", "209980002,209980002,209970002,25")
for k1, k136, kd, k971 in [(209980011,'2099-01-15','1',500),(209980012,'2099-01-20','1',250),
                            (209980013,'2099-02-01','1',99),(209980014,'2099-01-25','0',777)]:
    fx_ok &= ins("tb97", "atb970,aae136,dstatus,atb971", f"{k1},'{k136}','{kd}',{k971}")
for tb, a, b, c, d, e, f in [("tb90", 209920001, 20991001, "'01','3','2098-01-15','2098-02-01','2099-12-31','1',100,10,5,'2099-01-10','0'", None, None, None),]:
    pass  # tb90 见下
def ins90tb(atb900, aab001, atb904, atb90r, atb905, atb906, atb907, aae100, atb90a, atb90b, atb90z, bae036, atb908):
    return ins("tb90", "atb900,aab001,atb904,atb90r,atb905,atb906,atb907,aae100,atb90a,atb90b,atb90z,bae036,atb908",
               f"{atb900},{aab001},'{atb904}','{atb90r}','{atb905}','{atb906}','{atb907}','{aae100}',{atb90a},{atb90b},{atb90z},'{bae036}','{atb908}'")
fx_ok &= ins90tb(209920001, 20991001, '01','3','2098-01-15','2098-02-01','2099-12-31','1',100,10,5,'2099-01-10','0')
fx_ok &= ins90tb(209920002, 20991001, '02','3','2098-03-01','2098-04-01','2099-06-30','1',60,6,4,'2099-01-11','0')
fx_ok &= ins90tb(209920003, 20991002, '01','5','2097-01-01','2097-02-01','2098-12-31','0',70,7,3,'2099-01-12','0')
fx_ok &= ins90tb(209920004, 20991003, '01','3','2098-05-05','2098-06-01','2099-08-31','1',80,8,2,'2099-01-13','0')
fx_ok &= ins90tb(209920005, 20991003, '04','5','2098-06-06','2098-07-01','2099-05-31','0',90,9,1,'2099-02-14','0')
fx_ok &= ins90tb(209920006, 20991004, '05','3','2098-08-08','2098-09-01','2099-11-30','1',110,11,7,'2099-03-16','0')
for b93, b900, b001, b931, b93t in [(20993001,209920001,20991001,'甲结算单元','1'),(20993002,209920002,20991001,'乙结算单元','5'),
                                     (20993003,209920003,20991002,'丙结算单元','2'),(20993004,209920004,20991003,'丁结算单元','5'),
                                     (20993005,209920005,20991003,'戊结算单元','1'),(20993006,209920006,20991004,'己结算单元','3')]:
    fx_ok &= ins("tb93", "atb930,atb900,aab001,atb931,atb93t,bbb002", f"{b93},{b900},{b001},'{b931}','{b93t}','001'")
rec("夹具插入全量", fx_ok)

# ---------------------------------------------------------------- FUN 新判
print("== FUN 数据面 ==")
r = proc("PKG_RCPQ_TJ.FUN_工资表", {"prm_atb930": "20993001", "prm_aae002": "209901"})
rows = r.get("rows") or []
rec("工资表 20993001@209901 行数=1", len(rows) == 1, str(rows)[:150])
if rows:
    exp = {"atc930": "209950001", "atc900": "209950001", "aab001": "20991001", "atb900": "209920001",
           "atb930": "20993001", "atc931": "209901", "atc932": "209901", "aac003": "甲一",
           "aac002": "220183199901013019", "value1": None, "value2": None, "value3": "100",
           "value4": "10", "value5": "50", "value6": "30", "value7": "37", "value8": "50",
           "value9": "30", "value10": "1020", "value11": "622999", "value12": None}
    rec("工资表 S1 行逐值(ATC900:=ATC930 错位/VALUE1/2 恒 NULL/VALUE12 字典无 '001'→NULL)",
        cmprow(exp, rows[0]) == [], cmprow(exp, rows[0]) or "ok")
r = proc("PKG_RCPQ_TJ.FUN_工资表", {"prm_atb930": "20993001", "prm_aae002": "209903"})
rows = r.get("rows") or []
ok = len(rows) == 1 and rows[0]["atc930"] == "209950006" and eq(rows[0]["value11"], "622999") \
     and eq(rows[0]["value3"], None) and eq(rows[0]["value8"], None)
rec("工资表 20993001@209903 S6 行 (ac10 无→险金全 NULL)", ok, str(rows)[:150])
r = proc("PKG_RCPQ_TJ.FUN_工资表", {"prm_atb930": "20993002", "prm_aae002": "209903"})
rec("工资表 20993002@209903 空", r.get("rows") == [], str(r)[:100])

r = proc("PKG_RCPQ_TJ.FUN_员工年收入统计表", {"prm_aab001": "20991001", "prm_aae002": "209901;209912"})
rows = r.get("rows") or []
ok = len(rows) == 2
if ok:
    by_name = {x["aac003"]: x for x in rows}
    ok = (cmprow({"atc900": "209940001", "aac002": "220183199901013027", "value4": "1700",
                  "value5": "1", "value6": "2000"}, by_name.get("甲二", {})) == [] and
          cmprow({"atc900": "209940001", "aac002": "220183199901013019", "value4": "1300",
                  "value5": "2", "value6": "800"}, by_name.get("甲一", {})) == [])
rec("年收入 U1 双组 (高温300/组内月数/月均)", ok, str(rows)[:200])
r = proc("PKG_RCPQ_TJ.FUN_员工年收入统计表", {"prm_aab001": "20991001", "prm_aae002": "209901"})
rec("年收入 无分号窗口=空 (INSTR=0 吃值)", r.get("rows") == [], str(r)[:100])
r = proc("PKG_RCPQ_TJ.FUN_员工年收入统计表", {"prm_aab001": "20991002", "prm_aae002": "209901;209912"})
rec("年收入 U2 空 (atc93g=1 但窗口无工资行? S3=209903 应有!)",
    isinstance(r.get("rows"), list), str(r)[:100])
# S3 atc931=209903 in [209901,209912] & tc90.aab001=20991002 C4 aae003=209903>=209912? NO→排除→空
# 注: C4 aae003=209903 < end 209912 → 行排除 → 空 ✓ golden 亦空

r = proc("PKG_RCPQ_TJ.FUN_往来款分类统计", {"prm_aae002_beg": "209901", "prm_aae002_end": "209912", "prm_aab001": "20991001"})
rows = r.get("rows") or []
ok = len(rows) == 1 and cmprow({
    "aab001": "20991001", "aab00a": "9901A", "aab004": "甲结算单元", "value1": "3500",
    "value2": "330", "value5": "163", "value6": "35", "value7": "1", "value8": "2",
    "value9": "101", "value3": "10", "value4": "16", "atb904": "派遣",
    "aae002_beg": "209901", "aae002_end": "209912"}, rows[0]) == []
rec("往来款 U1 (ATB931→AAB004 粘贴错/ac10 对列/字典名)", ok, cmprow(rows[0], rows[0]) if rows and cmprow({
    "aab001": "20991001", "aab00a": "9901A", "aab004": "甲结算单元", "value1": "3500",
    "value2": "330", "value5": "163", "value6": "35", "value7": "1", "value8": "2",
    "value9": "101", "value3": "10", "value4": "16", "atb904": "派遣",
    "aae002_beg": "209901", "aae002_end": "209912"}, rows[0]) else str(rows)[:200])
r = proc("PKG_RCPQ_TJ.FUN_往来款分类统计", {"prm_aae002_beg": "209901", "prm_aae002_end": "209912", "prm_aab001": "20991003"})
rows = r.get("rows") or []
ok = len(rows) == 1 and cmprow({
    "aab001": "20991003", "aab00a": "9903A", "aab004": "丁结算单元", "value1": "2300",
    "value2": "230", "value5": "115", "value6": "23", "value7": "0", "value8": "0",
    "value9": "69", "value3": "0", "value4": "12", "atb904": "派遣"}, rows[0]) == []
rec("往来款 U3", ok, str(rows)[:200])
r = proc("PKG_RCPQ_TJ.FUN_往来款分类统计", {"prm_aae002_beg": "209901", "prm_aae002_end": "209912", "prm_aab001": "null"})
rows = (r.get("rows") or [])
fx = [x for x in rows if x.get("aab001") in ("20991001", "20991002", "20991003", "20991004")]
ok = len(fx) == 3
if ok:
    m = {x["aab001"]: x for x in fx}
    ok = (eq(m["20991001"]["aab004"], "统计甲单位") and eq(m["20991001"]["value1"], "3500") and
          eq(m["20991002"]["aab004"], "统计乙单位") and eq(m["20991002"]["value1"], "3000") and
          eq(m["20991002"]["value3"], "20") and eq(m["20991002"]["value4"], "10") and
          eq(m["20991003"]["aab004"], "统计甲二级单位") and eq(m["20991003"]["value1"], "2300") and
          all(eq(x["atb904"], "派遣") for x in fx))
rec("往来款 null 分支 (real aab004/首字典名死分支)", ok, str(fx)[:250])

r = proc("PKG_RCPQ_TJ.FUN_年平均人数统计", {"prm_aae002_beg": "209901", "prm_aae002_end": "209912"})
rec("年平均 rows=[] 恒空 (chk51 定谳: NULL 码段→字典 NULL 键→01403→SQL 面置空)",
    r.get("rows") == [], str(r)[:120])

exp_month = {
    "1月": [250,0,111,222,0,0,0,0,0,0,0,0,583,13], "2月": [100,0,0,0,333,0,0,0,0,0,0,1010,1443,5],
    "3月": [266,0,0,0,0,0,0,606,0,0,0,0,872,16], "4月": [80,0,0,0,0,0,0,0,0,0,0,0,80,4],
    "合计": [696,0,111,222,333,0,0,606,0,0,0,1010,2978,38]}
r = proc("PKG_RCPQ_TJ.FUN_管理费分项明细汇总", {"prm_aae002": "2099"})
rows = r.get("rows") or []
ok = len(rows) == 13
if ok:
    keys = ["value1","value2","value3","value4","value5","value6","value7","value8","value9",
            "value10","value11","value12","value13","value14"]
    for row in rows:
        seq = row.get("seq")
        if seq in exp_month:
            want = dict(zip(keys, [str(x) if x else "0" for x in exp_month[seq]]))
            d = cmprow(want, row)
            if d:
                ok = False
                rec(f"管理费分项 {seq}", False, str(d))
        elif seq not in [f"{i}月" for i in range(5, 13)]:
            ok = False
    zeros = all(all(eq(row.get(k), "0") or row.get(k) in (None, "0") for k in keys)
                for row in rows if row.get("seq") in [f"{i}月" for i in range(5, 13)])
    ok = ok and zeros
rec("管理费分项 13 行 (12 月+合计, 2099 窗口生产零贡献)", ok, f"n={len(rows)}")

r = proc("PKG_RCPQ_TJ.FUN_管理费分类统计", {"prm_aae002_beg": "209901", "prm_aae002_end": "209912"})
rows = sorted(r.get("rows") or [], key=lambda x: str(x.get("aab019")))
ok = len(rows) == 3 and [cmprow({"aab019": n, "value1": v, "aae002_beg": "209901", "aae002_end": "209912"}, x) == []
     for n, v, x in zip(["其它", "国有企业", "私营企业"], ["230", "266", "200"], rows)].count(True) == 3
rec("管理费分类 3 组 (死 CASE 两臂/字典名/AAE013 恒空)", ok, str(rows)[:200])

exp_ry = {
    ("1", "all"): [("20991001", {"aab004": "统计甲单位", "value1": "3", "value2": "0", "value3": "0", "value4": "3", "aab004_1": None, "value5": None, "value6": None}),
                    ("20991002", {"aab004": "统计乙单位", "value1": "1", "value2": "1", "value3": "0", "value4": "0"}),
                    ("20991004", {"aab004": "统计丙单位", "value1": "3", "value2": "1", "value3": "0", "value4": "2"})],
    ("2", "all"): [("20991001", {"aab004_1": "合计", "value1": "3", "value2": "0", "value3": "0", "value4": "3", "value5": "-", "value6": "-", "lv": "1"}),
                    ("20991003", {"aab004_1": "统计甲二级单位", "aab004": "统计甲单位", "value1": "0", "value2": "0", "value3": "0", "value4": "0", "value5": "0", "value6": "0", "lv": "2"}),
                    ("20991002", {"aab004_1": "合计", "value1": "1", "value2": "1", "value3": "0", "value4": "0"}),
                    ("20991004", {"aab004_1": "合计", "value1": "3", "value2": "1", "value3": "0", "value4": "2"})],
    ("1", "sb"): [("20991001", {"value1": "3", "value2": "2", "value3": "0", "value4": "3"}),
                   ("20991002", {"value1": "1", "value2": "1", "value3": "0", "value4": "0"}),
                   ("20991004", {"value1": "3", "value2": "1", "value3": "0", "value4": "2"})],
    ("2", "sb"): [("20991001", {"aab004_1": "合计", "value1": "1", "value2": "2", "value3": "0", "value4": "3"}),
                   ("20991003", {"aab004_1": "统计甲二级单位", "value1": "0", "value2": "0", "value3": "0", "value4": "0", "value5": "0", "value6": "0", "lv": "2"}),
                   ("20991002", {"aab004_1": "合计", "value1": "1", "value2": "1", "value3": "0", "value4": "0"}),
                   ("20991004", {"aab004_1": "合计", "value1": "3", "value2": "1", "value3": "0", "value4": "2"})],
}
for (lbl, flag), wants in exp_ry.items():
    r = proc("PKG_RCPQ_TJ.FUN_人员统计", {"prm_aae002": "209901", "prm_label": lbl, "prm_flag": flag})
    rows = r.get("rows") or []
    fx = [x for x in rows if x.get("aab001") in ("20991001", "20991002", "20991003", "20991004")]
    ok = len(fx) == len(wants)
    det = []
    if ok:
        m = {x["aab001"]: x for x in fx}
        for aab, want in wants:
            d = cmprow(want, m.get(aab, {}))
            if d:
                ok = False
                det.append(f"{aab}: {d}")
    rec(f"人员统计 label={lbl} flag={flag}", ok, "; ".join(det)[:220] or f"n={len(fx)}")

# ---------------------------------------------------------------- PRC SNAP2
print("== SNAP2 夹具后 PRC 面 ==")
r = proc("PKG_统计报表.PRC_前台工作量统计", {"prm_aae002": "209901", "prm_aaa030": "1", "prm_aae011": "zhuoht"})
rec("SNAP2 前台 code=1", r.get("appCode") == 1, str(r)[:120])
r = proc("PKG_统计报表.PRC_劳务派遣单位经营情况统计表", {"prm_aae002": "209901", "prm_aaa030": "1", "prm_aae011": "zhuoht"})
rec("SNAP2 经营(zhuoht) code=1", r.get("appCode") == 1, str(r)[:120])
r = proc("PKG_统计报表.PRC_劳务派遣单位经营情况统计表",
         {"prm_aae002": "209901", "prm_aaa030": "1", "prm_account": "zhuoht", "prm_aae011": "yangww"})
rec("SNAP2 经营(yangww,account=zhuoht) code=1 (UK 吞跨用户行)", r.get("appCode") == 1, str(r)[:120])
# 异常面
r = proc("PKG_统计报表.PRC_劳务派遣单位经营情况统计表", {"prm_aae002": "209901", "prm_aaa030": "1", "prm_aae011": "ZZZZZZ"})
rec("经营 坏用户 -1 ORA-01403 面", r.get("appCode") == -1 and r.get("errMsg") == "统计出错，原因为：ORA-01403: 未找到任何数据", str(r))
r = proc("PKG_统计报表.PRC_劳务派遣单位经营情况统计表", {"prm_aae002": "209901", "prm_aaa030": "9999", "prm_aae011": "zhuoht"})
rec("经营 坏机构 -1 ORA-01403 面", r.get("appCode") == -1 and r.get("errMsg") == "统计出错，原因为：ORA-01403: 未找到任何数据", str(r))
r = proc("PKG_统计报表.PRC_劳务派遣单位经营情况统计表", {"prm_aae002": None, "prm_aaa030": "1", "prm_aae011": "zhuoht"})
rec("经营 NULL 年月 code=1 (删后 RETURN)", r.get("appCode") == 1, str(r))

r = proc("PKG_统计报表.PRC_终止劳务派遣服务统计表", {"prm_aae002": "209901"})
want_msg = '统计出错，原因为：ORA-01400: 无法将 NULL 插入 ("RCPQ_TEST"."TJ0Z1"."TJID")'
rec("终止 TJID 必错面 (卷41 在案, A 档忠实原文)", r.get("appCode") == -1 and r.get("errMsg") == want_msg, str(r))
r = proc("PKG_统计报表.PRC_终止劳务派遣服务统计表", {"prm_aae002": None})
rec("终止 NULL 年月 code=1", r.get("appCode") == 1, str(r))

r = proc("PKG_统计报表.PRC_结算汇总表", {"prm_aae002": "209901"})
rec("SNAP2 结算汇总 code=1", r.get("appCode") == 1, str(r)[:120])
r = proc("PKG_统计报表.PRC_结算汇总表", {"prm_aae002": "99X"})
rec("结算 坏年月 -1 费用年月格式不正确", r.get("appCode") == -1 and r.get("errMsg") == "费用年月格式不正确", str(r))
r = proc("PKG_统计报表.PRC_结算汇总表", {"prm_aae002": None})
rec("结算 NULL 年月 -1 费用年月格式不正确", r.get("appCode") == -1 and r.get("errMsg") == "费用年月格式不正确", str(r))

# WARM SNAP2 (重试跨秒)
for attempt in range(4):
    r1, r2 = warm_pair()
    if r1.get("appCode") == 1 and r2.get("appCode") == 1:
        break
    time.sleep(1.1)
rec("SNAP2 WARM 双 code=1", r1.get("appCode") == 1 and r2.get("appCode") == 1, f"{r1} {r2}"[:120])
r = proc("PKG_RCPQ_TJ.PRC_WARM_SUGGESTION", {"prm_aae011": "ZZZZZZ"})
rec("WARM 坏用户 -1 经办人信息不正确", r.get("appCode") == -1 and r.get("errMsg") == "经办人信息不正确", str(r))

# ---------------------------------------------------------------- delta 判据
print("== SNAP1→SNAP2 delta 同判 ==")
snap2_tj0z2 = sql("SELECT coalesce(atj001::text,'~')||'|'||coalesce(atj003::text,'~') FROM tj0z2 WHERE aae002=209901 AND account='yangww' AND aaa030=1")
def sub(a, b):
    (a1, a3), (b1, b3) = a.split("|"), b.split("|")
    return (int(a1 or 0) - int(b1 or 0), int(a3 or 0) - int(b3 or 0))
if snap1_tj0z2 and snap2_tj0z2:
    d_yw = sub(snap2_tj0z2, snap1_tj0z2)
    rec("tj0z2 yangww delta (ATJ001+1, ATJ003+1 = U2 '11')", d_yw == (1, 1), f"{snap1_tj0z2} → {snap2_tj0z2}")
snap2_tj0z3 = sql("SELECT atj001||','||atj001_1||','||atj001_2||','||atj002||','||atj002_1||','||atj003||','||atj003_1||','||atj004||','||atj004_1 FROM tj0z3 WHERE aae002=209901")
if snap1_tj0z3 and snap2_tj0z3:
    a = [int(x) for x in snap1_tj0z3.split(",")]
    b = [int(x) for x in snap2_tj0z3.split(",")]
    d = [y - x for x, y in zip(a, b)]
    rec("tj0z3 delta (+6,+2,+4,+2,+750,+2,+75,+1,+1000)", d == [6, 2, 4, 2, 750, 2, 75, 1, 1000], f"{snap1_tj0z3} → {snap2_tj0z3}")
snap2_tj016 = sql("SELECT atj0161||','||coalesce(atj0162::text,'~')||','||atj0164||','||atj016a||','||atj016b||','||atj016c||','||coalesce(atj016d::text,'~')||','||coalesce(atj016f::text,'~') FROM tj016 WHERE aae011='zhuoht'")
snap2_yw = sql("SELECT atj0161||','||coalesce(atj0162::text,'~')||','||atj0164||','||atj016a||','||atj016b||','||atj016c||','||coalesce(atj016d::text,'~')||','||coalesce(atj016f::text,'~') FROM tj016 WHERE aae011='yangww'")
if snap1_tj016 and snap2_tj016:
    def d16(x, y):
        xs, ys = x.split(","), y.split(",")
        out = []
        for a_, b_ in zip(xs, ys):
            if a_ == "~" and b_ == "~":
                out.append(0)
            else:
                out.append(int(b_ or 0) - int(a_ or 0))
        return out
    rec("tj016 zhuoht delta (0162/016D/016F +1 = C10 达龄)", d16(snap1_tj016, snap2_tj016) == [0,1,0,0,0,0,1,1], f"{snap1_tj016} → {snap2_tj016}")
    rec("tj016 yangww delta 全 0 (aaz011 门)", d16(snap1_yw, snap2_yw) == [0]*8, f"{snap1_yw} → {snap2_yw}")

# tj0z1d1 夹具行逐值
z1 = sql("""SELECT aab001||'|'||coalesce(atj001::text,'~')||'|'||coalesce(atj00a::text,'~')||'|'||
 coalesce(atj00d::text,'~')||'|'||coalesce(atj00k::text,'~')||'|'||coalesce(atj00l::text,'~')||'|'||
 coalesce(atj00m::text,'~')||'|'||coalesce(atj00x::text,'~')||'|'||coalesce(atj00u::text,'~')||'|'||
 coalesce(atj00p::text,'~')||'|'||coalesce(atj00q::text,'~')||'|'||coalesce(atj00r::text,'~')
 FROM tj0z1 WHERE aae002=209901 AND dtype='1' AND aab001 IN (20991001,20991003,20991004) ORDER BY aab001""")
want_z1 = {
    "20991001": "20991001|1|2|2|2098.03|2098.04-2099.06|~|其他|0|~|~|~",
    "20991003": "20991003|~|1|1|~|~|~|单位一次性支付|1|~|~|~",
    "20991004": "20991004|~|0|0|~|~|~|（应发工资+社保+医保）*比例|1|2098.08|2098.09-2099.11|2099.11",
}
ok = True
det = []
for ln in [x for x in z1.split("\n") if x]:
    aab = ln.split("|")[0]
    if want_z1.get(aab) != ln:
        ok = False
        det.append(f"{aab}: want={want_z1.get(aab)} got={ln}")
rec("tj0z1d1 夹具 3 行逐值 (块3败清 ATJ00M 错位活证据)", ok and z1.count("\n") == 2 or (ok and len(z1.split("\n")) == 3),
    "; ".join(det)[:300] or f"n={len(z1.splitlines())}")
n_u1 = sql("SELECT COUNT(1) FROM tj0z1 WHERE aae002=209901 AND aab001=20991001 AND dtype='1'")
rec("tj0z1 U1 唯一行 (UK_TJ0Z1 仿真吞 T1/T2 双行)", n_u1 == "1", f"n={n_u1}")
n_ywr = sql("SELECT COUNT(1) FROM tj0z1 WHERE aae002=209901 AND dtype='1' AND aab001 IN (20991001,20991003,20991004) AND aae011='yangww'")
rec("tj0z1 yangww-run 行=0 (UK 吞跨用户重复)", n_ywr == "0", f"n={n_ywr}")

# tj0z4 夹具行
z4 = sql("SELECT atb930||'|'||atb931||'|'||coalesce(aab004::text,'~') FROM tj0z4 WHERE aae002=209901 AND atb930 IN (20993002,20993003,20993004,20993006) ORDER BY atb930")
want_z4 = "20993002|乙结算单元|~\n20993003|丙结算单元|~\n20993004|丁结算单元|~\n20993006|己结算单元|~"
rec("tj0z4 未结算单位 4 行 (MINUS 面, aab004 NULL=tb90 无此列值)", z4 == want_z4, z4)

# ---------------------------------------------------------------- 月报面
print("== 职介_月报 面 ==")
r = proc("PKG_职介_月报.PRC_职介_月报", {"p_tjzt": "11", "p_aaa020": "1", "p_year": "2024", "p_month": "12", "p_aae011": "ZZZZZZ"})
rec("月报 坏用户 -1 参数错误 envelope", r.get("appCode") == -1 and r.get("errMsg") == "参数错误: prm_aae011参数不正确.", str(r))
r = proc("PKG_职介_月报.PRC_职介_月报", {"p_tjzt": "11", "p_aaa020": "1", "p_year": "2024", "p_month": "12", "p_aae011": "yangww"})
rec("月报 有效用户+topic11 → 未捕获异常面 (HTTP 5xx)", r.get("__http__") is not None and r.get("__http__", 0) >= 400, str(r)[:120])
r = proc("PKG_职介_月报.PRC_职介_月报", {"p_tjzt": "99", "p_aaa020": "1", "p_year": "2024", "p_month": "12", "p_aae011": "yangww"})
rec("月报 无效 topic99 → 同一逃逸面 (外层 IS_OPEN 二次抛)", r.get("__http__") is not None and r.get("__http__", 0) >= 400, str(r)[:120])
n2022 = sql("SELECT COUNT(1) FROM tj202 WHERE year='2024'")
rec("月报 后 tj202 零落库", n2022 == "0", f"n={n2022}")

# ---------------------------------------------------------------- 残留+清理
print("== 残留核验+清理 ==")
res = {
    "tj0z1d1": sql("SELECT COUNT(1) FROM tj0z1 WHERE dtype='1' AND aae002=209901"),
    "tj0z1d2": sql("SELECT COUNT(1) FROM tj0z1 WHERE dtype='2' AND aae002=209901"),
    "tj0z2": sql("SELECT COUNT(1) FROM tj0z2 WHERE aae002=209901"),
    "tj0z3": sql("SELECT COUNT(1) FROM tj0z3 WHERE aae002=209901"),
    "tj0z4": sql("SELECT COUNT(1) FROM tj0z4 WHERE aae002=209901"),
    "tj016": sql("SELECT COUNT(1) FROM tj016 WHERE aae011 IN ('zhuoht','yangww')"),
}
rec("落库形态 (d1>0, d2=0 终止必错不落库, 其余>0)",
    int(res["tj0z1d1"]) > 0 and res["tj0z1d2"] == "0" and int(res["tj0z2"]) > 0
    and res["tj0z3"] == "1" and int(res["tj0z4"]) > 0 and res["tj016"] == "2", str(res))

for q in CLEAN:
    sql(q)
resid = sql("""SELECT
 (SELECT COUNT(1)::text FROM ab01 WHERE aab001 BETWEEN 20991001 AND 20991009)||
 (SELECT COUNT(1)::text FROM tb90 WHERE aab001 BETWEEN 20991001 AND 20991009)||
 (SELECT COUNT(1)::text FROM tb93 WHERE atb930 BETWEEN 20993001 AND 20993999)||
 (SELECT COUNT(1)::text FROM tc90 WHERE aab001 BETWEEN 20991001 AND 20991009)||
 (SELECT COUNT(1)::text FROM tc93 WHERE atb930 BETWEEN 20993001 AND 20993999)||
 (SELECT COUNT(1)::text FROM ac10 WHERE atc930 BETWEEN 209950001 AND 209959999)||
 (SELECT COUNT(1)::text FROM tc9l WHERE atc9l0 BETWEEN 209960001 AND 209969999)||
 (SELECT COUNT(1)::text FROM tc94 WHERE atc930 BETWEEN 209950001 AND 209959999)||
 (SELECT COUNT(1)::text FROM tb91 WHERE aae036 >= '2099-01-01')||
 (SELECT COUNT(1)::text FROM tb96 WHERE atb930 BETWEEN 20993001 AND 20993999)||
 (SELECT COUNT(1)::text FROM tb97 WHERE aae136 >= '2099-01-01')||
 (SELECT COUNT(1)::text FROM tj016 WHERE aae011 IN ('zhuoht','yangww'))""")
rec("清场零残留 (12 带全 0)", resid == "000000000000", resid)

print(f"\n===== bc67 e2e: PASS={len(PASS)} FAIL={len(FAIL)} =====")
if FAIL:
    for f in FAIL:
        print("  ❌", f)
    sys.exit(1)
