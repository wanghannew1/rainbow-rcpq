#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe535_renew_multimatch.py — 单535 change 续签腿多匹配即拒 红/绿腿(单488 裁③执行·API 全链)。

三腿(令文任务3·时序课守=独立人员+自插生效合同·勿复用姜宇晴污染证物态):
  双合同腿 同人(aac002+aac003)两条生效合同(atb90r='3'·aae100='1')续签:
       修前(red) 校验过('3')→提交成功→qdls 恰+1·atc90f 恰一行翻'2'另行'1'(任抓病灶实拍·抓哪份不定)
       修后(green) 校验行拒('2'+旧形文案)→提交 proc appCode=1 但空转(行∉'3','4')→qdls 零新增
                  ·atc90f 双行均'1' 零翻转·bp3 行保持'2'
  单合同腿 独立人员一条生效合同: 现行成功不回归(qdls+1·atc90f='2'·bp3 '1')——红绿同断
  零合同腿 查无人: bp3 零行(renewBatch INSERT...SELECT 零行源·单489 定谳)+qdls 零新增——红绿同断

夹具来源交代: 独立人员 gen_id 新段自插 tc90 最小行(NOT NULL 唯 atc900·information_schema 实拍
2026-12-26)·atc900 显式 1e7 域 fresh(先查后设·534 课)·自插自清残 0·零 ac01 依赖(续签链匹配
只打 tc90·renewBatch 同)·文案=旧形「根据【身份证号码+姓名】未匹配到合同信息|」零新增。
库证引锚注端: PGMODE=local 引锚=本地库 / ssh70=.70 库(回执必注)。
用法: probe535_renew_multimatch.py [BASE] [RUN] [PGMODE local|ssh70] [--red]
"""
import datetime, shlex, subprocess, sys
import requests

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "local"
RED = "--red" in sys.argv
PGEND = ".70 库" if PGMODE == "ssh70" else "本地库"
FX = "单535探针"

print(f"# BASE={BASE} run={RUN} pg={PGMODE}({PGEND}) mode={'red' if RED else 'green'} fx={FX}")  # 532 恒行

NP, NF = 0, 0
def ok(name, cond, extra=""):
    global NP, NF
    if cond: NP += 1; print(f"  PASS {name}" + (f" | {extra}" if extra else ""))
    else: NF += 1; print(f"  FAIL {name}" + (f" | {extra}" if extra else ""))

def pg(q):
    if PGMODE == "ssh70":
        r = subprocess.run(["ssh", "vodserver@172.16.0.70",
            "PGPASSWORD=rcpq_dev psql -X -A -F'|' -t -h localhost -U rcpq -d rainbow_rcpq -c " + shlex.quote(q)],
            capture_output=True, text=True, timeout=60)
    else:
        env = {"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"}
        r = subprocess.run(["psql", "-X", "-A", "-F|", "-t", "-h", "localhost",
                            "-U", "rcpq", "-d", "rainbow_rcpq", "-c", q],
                           capture_output=True, text=True, timeout=60, env=env)
    return r.stdout.strip()

# 合法身份证(e2e gen_id 同算法·GB11643)——新段 561 起(534 用 551-55x·fresh 防撞)
W = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2]
CK = "10X98765432"
def gen_id(seq):
    b = "22010219961105" + f"{seq:03d}"
    return b + CK[sum(int(b[i]) * W[i] for i in range(17)) % 11]

def fresh_id(start):
    seq = start
    while True:
        cand = gen_id(seq)
        if pg(f"SELECT count(*) FROM ac01 WHERE aac002='{cand}'") == "0" and \
           pg(f"SELECT count(*) FROM tc90 WHERE aac002='{cand}'") == "0":
            return cand
        seq += 1

# atc900 夹具域=9e8 显式段 fresh(r2 勘形: 1e7 段 max+1 拍到 2.09 亿=贴真实域·tc90∈同步表族
# 夹具须避真实域·battery 显式 9e8 键域先例形)
BASE900 = 900000001
while pg(f"SELECT count(*) FROM tc90 WHERE atc900 IN ({BASE900},{BASE900+1},{BASE900+2})") != "0":
    BASE900 += 3
IDS = {}   # tag -> id18
seq = 561
for tag in ("双合同", "单合同", "零合同"):
    IDS[tag] = fresh_id(seq); seq = int(IDS[tag][14:17]) + 1
C900 = {0: BASE900, 1: BASE900 + 1, 2: BASE900 + 2}   # 双合同两行 + 单合同一行
NAME = lambda tag: f"{FX}{tag}"

def fixture():
    """自插三人员最小 tc90 行: 双合同人两行+单合同人一行(全部 atb90r='3' aae100='1' atc90f='1')。"""
    rows = [(C900[0], IDS["双合同"], NAME("双合同")), (C900[1], IDS["双合同"], NAME("双合同")),
            (C900[2], IDS["单合同"], NAME("单合同"))]
    for atc900, id18, nm in rows:
        pg(f"INSERT INTO tc90 (atc900, aac002, aac003, aae100, atb90r, atc90f) "
           f"VALUES ({atc900}, '{id18}', '{nm}', '1', '3', '1')")
    got = pg(f"SELECT count(*) FROM tc90 WHERE atc900 IN ({C900[0]},{C900[1]},{C900[2]})")
    ok("F1 夹具三行在位", got == "3", f"got={got} atc900={C900}")

def cleanup():
    for q in (
        f"DELETE FROM tc90_qdls WHERE atc900 IN ({C900[0]},{C900[1]},{C900[2]})",
        f"DELETE FROM tc90_bp3 WHERE aac002 IN ('{IDS['双合同']}','{IDS['单合同']}','{IDS['零合同']}')",
        f"DELETE FROM tc90 WHERE atc900 IN ({C900[0]},{C900[1]},{C900[2]})",
    ):
        pg(q)
    resid = pg(f"SELECT (SELECT count(*) FROM tc90 WHERE atc900 IN ({C900[0]},{C900[1]},{C900[2]}))::text"
               f"||(SELECT count(*) FROM tc90_qdls WHERE atc900 IN ({C900[0]},{C900[1]},{C900[2]}))::text"
               f"||(SELECT count(*) FROM tc90_bp3 WHERE aac002 IN ('{IDS['双合同']}','{IDS['单合同']}','{IDS['零合同']}'))::text")
    ok("F2 夹具自清残 0", resid == "000", resid)

def renew_chain(tag, id18, nm):
    """renew-batch→校验(拍 bp_v 校验态)→提交(拍 bp_c 完成态)·返回 (校验r, 提交r, ace, bp_v, bp_c)。"""
    r = requests.post(BASE + "/wb/renew-batch",
                      json={"aac002": id18, "aac003": nm, "atc90c": "2028-01-01", "atc90d": "2030-01-01"},
                      timeout=60).json()
    ace = r.get("ace100")
    v = requests.post(BASE + "/proc/PKG_派遣批量导入.PRC_员工续签校验",
                      json={"ace100": str(ace), "aae011": "jiaq"}, timeout=60).json()
    bp_v = pg(f"SELECT COALESCE(ace10a,''),COALESCE(ace10b,'') FROM tc90_bp3 WHERE ace100={ace}")
    c = requests.post(BASE + "/proc/PKG_派遣批量导入.PRC_员工续签提交",
                      json={"ace100": str(ace), "aae011": "jiaq"}, timeout=60).json()
    bp_c = pg(f"SELECT COALESCE(ace10a,''),COALESCE(ace10b,'') FROM tc90_bp3 WHERE ace100={ace}")
    return v, c, ace, bp_v, bp_c

fixture()
try:
    # ---- 双合同腿(本单主体) ----
    tag = "双合同"
    v, c, ace, bp_v, bp_c = renew_chain(tag, IDS[tag], NAME(tag))
    qdls = pg(f"SELECT count(*) FROM tc90_qdls WHERE atc900 IN ({C900[0]},{C900[1]})")
    f2 = pg(f"SELECT COALESCE(atc90f,'null') FROM tc90 WHERE atc900={C900[0]}")
    f1 = pg(f"SELECT COALESCE(atc90f,'null') FROM tc90 WHERE atc900={C900[1]}")
    if RED:
        ok(f"{tag} R1 校验病灶=多匹配过(appCode=1)", v.get("appCode") == 1, str(v)[:120])
        ok(f"{tag} R2 bp3 校验态'3'过", bp_v.startswith("3"), f"bp_v={bp_v!r}")
        ok(f"{tag} R3 提交病灶=成功(appCode=1)", c.get("appCode") == 1, str(c)[:120])
        ok(f"{tag} R4 bp3 完成态'1'", bp_c.startswith("1"), f"bp_c={bp_c!r}")
        ok(f"{tag} R5 qdls 恰+1(任抓一份)", qdls == "1", f"got={qdls}")
        # 任抓实拍: 恰一行翻'2'另行'1'·翻哪份不定=病灶铁证(N 腿计数恰形)
        flipped = pg(f"SELECT count(*) FROM tc90 WHERE atc900 IN ({C900[0]},{C900[1]}) AND atc90f='2'")
        kept = pg(f"SELECT count(*) FROM tc90 WHERE atc900 IN ({C900[0]},{C900[1]}) AND atc90f='1'")
        ok(f"{tag} R6 atc90f 恰一行'2'一行'1'(任抓)", flipped == "1" and kept == "1",
           f"f[{C900[0]}]={f2} f[{C900[1]}]={f1} flipped={flipped} kept={kept}")
    else:
        ok(f"{tag} G1 校验批级 appCode=1(遮行级·单489 同族)", v.get("appCode") == 1, str(v)[:120])
        ok(f"{tag} G2 bp3 校验态'2'拒+旧形文案", bp_v.split("|")[0] == "2" and "根据【身份证号码+姓名】未匹配到合同信息" in bp_v,
           f"bp_v={bp_v!r}")
        ok(f"{tag} G3 提交 proc 空转形(appCode=1·行∉'3','4')", c.get("appCode") == 1, str(c)[:120])
        ok(f"{tag} G4 bp3 完成态保持'2'", bp_c.startswith("2"), f"bp_c={bp_c!r}")
        ok(f"{tag} G5 qdls 零新增", qdls == "0", f"got={qdls}")
        f0 = pg(f"SELECT count(*) FROM tc90 WHERE atc900 IN ({C900[0]},{C900[1]}) AND atc90f='2'")
        ok(f"{tag} G6 atc90f 双行零翻转", f0 == "0", f"f[{C900[0]}]={f2} f[{C900[1]}]={f1} f2cnt={f0}")

    # ---- 单合同腿(现行成功不回归·红绿同断) ----
    tag = "单合同"
    v, c, ace, bp_v, bp_c = renew_chain(tag, IDS[tag], NAME(tag))
    qdls = pg(f"SELECT count(*) FROM tc90_qdls WHERE atc900={C900[2]}")
    f2c = pg(f"SELECT COALESCE(atc90f,'null') FROM tc90 WHERE atc900={C900[2]}")
    ok(f"{tag} S1 全链成功(appCode=1+bp3'1')", v.get("appCode") == 1 and c.get("appCode") == 1 and bp_c.startswith("1"),
       f"v={str(v)[:60]} c={str(c)[:60]} bp_c={bp_c!r}")
    ok(f"{tag} S2 qdls 恰+1", qdls == "1", f"got={qdls}")
    ok(f"{tag} S3 atc90f='2'", f2c == "2", f"got={f2c}")

    # ---- 零合同腿(现行不变·红绿同断) ----
    tag = "零合同"
    r = requests.post(BASE + "/wb/renew-batch",
                      json={"aac002": IDS[tag], "aac003": NAME(tag), "atc90c": "2028-01-01", "atc90d": "2030-01-01"},
                      timeout=60).json()
    ace = r.get("ace100")
    bpn = pg(f"SELECT count(*) FROM tc90_bp3 WHERE ace100={ace}")
    b = requests.get(BASE + f"/wb/batch/{ace}", timeout=60).json()
    ok(f"{tag} Z1 bp3 零行(INSERT...SELECT 零行源)", bpn == "0", f"got={bpn}")
    ok(f"{tag} Z2 batch 端点 rows=[](单489 空批次形)", b.get("rows") == [], f"got={str(b)[:80]}")
finally:
    cleanup()

print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
