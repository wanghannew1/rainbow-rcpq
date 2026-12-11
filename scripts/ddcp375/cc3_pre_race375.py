# -*- coding: utf-8 -*-
"""cc3_pre_race375 — 单375·CC-3 三静默重号面 修前竞态基线(改码前·app58=371 构建):
  四面 B2 形修前复现(裁1/裁4 的靶面取证):
  P1 tj016 同秒撞 PK(旧=HH24MISS 时间取号·TdaStatCases warmSuggestion):
     双线程双操作员同秒 POST /proc/PKG_RCPQ_TJ.PRC_WARM_SUGGESTION → 一成一败
     (败=ORA-00001 golden 面·errMsg 含 PK_TJ016)。
  P2 atb903 协议号 max+1(旧 tdaa_cont.js:139 HQL verbatim·TdaProtocolCases.nextAtb903):
     双线程双协议并发 REQ-tdaa_cont-Commit → 两行 atb903 同值(静默重号·零报错)。
  P3 aab00a 单元编号 check-then-act(/wb/azaa-next-aab00a):
     并发双 GET → 同值双发(发号语义非"每次必新")。
  P4 baz001 组内序号 max+1(HzController.pushSMedical·tc9w2 组(aaa030,aae002)内计数器):
     双线程并发 POST /wb/hz/push(kind=smedical) → 组内两行 baz001 同值(静默重号)。
  恒行: 夹具显式键域 1073750000-1073750999(发号域>1e7·严禁业务值匹配)·操作员
  900375002/900375003(9e7 域夹具指纹)·S0 重入自清 + S9 SWEEP 自产面完整覆盖
  (tc9w2 按 aab001 夹具域+aae002=209912·tb90/tb91/tc93/ab01/tj016/用户表按域)·
  audit 留痕不清场·凭据 env 必取形(勘误A 整改形)·发号器消耗如实分记。
  修前语义: 本探针断言=面复现(重号/同值=PASS·即缺陷面在案)·修后探针(cc3_post_race375)
  将同形断言反转(零重号=PASS)。
  勘误(废跑谱系): 首版 P2 断言误查 tc93(花名册行表)而 TB93 实体落 tb93(派遣批次表)——
  两条 virgin 实验行实落 tb93(atb930=20990927/28·atb900_1=atb900 忠实面)·实体↔表双向零
  漂移·零产品缺陷(253/319 同族=断言取材错非行为差·tb93/tc93 表名课入册)。
"""
import json
import os
import subprocess
import datetime
import threading
import urllib.parse
import urllib.request
import sys

BASE = "http://localhost:8080"
PG = ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-t", "-A"]
LO, HI = 1073750000, 1073750999
OPA, OPB = "900375002", "900375003"          # 双操作员(sys_org_user_unit 夹具·9e7 域)
U_UNIT = 1073750010                          # ab01/tc90.aab001 单元夹具
G_AAA030 = 999999                           # 险种组标记(aaa030=numeric(6)·活值域{1,2,3,4}外·999999 活库零占用实测;
                                            # 清场不依赖此列=按 aab001 夹具域+aae002 带定界·列宽 6 装不下 1e7 域故取活值域外上界)
T90A, T90B = 1073750020, 1073750021          # 双协议 tb90 pk
T91A, T91B = 1073750030, 1073750031          # 双日志 tb91 pk
T90_PUSH = 1073750011                        # 推送腿 tc90 pk
YM = "209912"
YM_D = YM[:4] + "-" + YM[4:] + "-01"        # '2099-12-01'(367 课日期形: '209912-01' PGERR)
FAILS = []
N = [0]

def psql(*stmts):
    r = subprocess.run(PG + ["-v", "ON_ERROR_STOP=1"] + sum([["-c", s] for s in stmts], []),
                       capture_output=True, text=True,
                       env={"PGPASSWORD": os.environ["PGPASSWORD"], "PATH": "/usr/bin:/bin"})
    if r.returncode != 0:
        raise SystemExit(f"PGERR(基础设施错·fail-fast): {r.stderr.strip()[:300]}")
    return r.stdout.strip()

def q(sql):
    return psql(sql)

def req(method, path, body=None):
    data = json.dumps(body).encode("utf-8") if body is not None else None
    r = urllib.request.Request(BASE + path, method=method, data=data,
        headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(r, timeout=90) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read().decode("utf-8", "replace") or "{}")
        except Exception:
            return e.code, {}

def dual(method, path, mkbody=None):
    """Barrier 对齐双线程并发(mkbody(i) 造各自载荷·键域不同操作员→CC-4 判定域不撞; GET 腿 mkbody=None)"""
    out = [None, None]
    b = threading.Barrier(2)
    def worker(i):
        b.wait()
        out[i] = req(method, path, mkbody(i) if mkbody else None)
    ts = [threading.Thread(target=worker, args=(i,)) for i in (0, 1)]
    for t in ts: t.start()
    for t in ts: t.join()
    return out

def chk(tag, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {tag}" + (f" :: {detail}" if detail else ""))
    if not ok:
        FAILS.append(tag)

def sec(t):
    N[0] += 1
    print(f"\n──── {N[0]:02d} {t} ────")

def rowjson(sql):
    s = q(sql)
    return json.loads(s) if s else None

print(f"cc3_pre_race375 run @ {datetime.datetime.now():%Y-%m-%d %T} (app=8080·修前基线=371 构建)")
AU0 = int(q("SELECT COALESCE(max(id),0) FROM wb_audit_log"))
SEQS = ["seq_tb91_atb910", "seq_tc90_atc900", "seq_tc93_atc930",
        "seq_sys_baz001", "seq_sys_baz002", "seq_tc9w2_atc9w0", "seq_tc9w_atc9w0"]
SEQ0 = {s: int(q(f"SELECT last_value FROM {s}")) for s in SEQS}
print(f"S0 seq 基线: {json.dumps(SEQ0)}")

sec("S0 重入自清 + 夹具(显式键域)")
psql(
    f"DELETE FROM tj016 WHERE aae011 IN ('{OPA}','{OPB}')",
    f"DELETE FROM sys_org_user_unit WHERE aae011 IN ('{OPA}','{OPB}')",
    f"DELETE FROM tb93 WHERE atb900 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tc93 WHERE atb900 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tb91 WHERE atb910 BETWEEN {LO} AND {HI} OR atb91z BETWEEN {LO} AND {HI}",
    f"DELETE FROM tb90 WHERE atb900 BETWEEN {LO} AND {HI} OR aab001 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tc9w2 WHERE aab001 BETWEEN {LO} AND {HI} OR aae002={YM}",
    f"DELETE FROM tc90 WHERE atc900 BETWEEN {LO} AND {HI} OR aab001 BETWEEN {LO} AND {HI}",
    f"DELETE FROM ab01 WHERE aab001 BETWEEN {LO} AND {HI}",
    f"INSERT INTO sys_org_user_unit (aae011, aae017) VALUES ('{OPA}','夹具375竞态探针甲')",
    f"INSERT INTO sys_org_user_unit (aae011, aae017) VALUES ('{OPB}','夹具375竞态探针乙')",
    f"INSERT INTO ab01 (aab001, aab004, aab00e, aaa030, aaa031) VALUES ({U_UNIT},'预375单元','预35',{G_AAA030},NULL)",
    f"INSERT INTO tc90 (atc900, atb930, aab001, aab004, aac001, atb900, aac003, aac002, aae011, atb90r, aae002, atc90c,"
    f" aaa402, aaa110, aaa100, aaa101, aaa111, aac004, aac005, aac006, aae00p, aae005, atc905)"
    f" VALUES ({T90_PUSH},1073750400,{U_UNIT},'预375单元',1073750411,1073750420,'预375探针','23671900100100104','{OPA}','3',{YM},'{YM_D}',"
    f" '1','2299','01','01','220102','1','01','1990-01-01','1','0431-8700000',100)")
print("S0: 夹具落库(ab01×1/tc90×1/用户×2)·重入自清先行")

sec("P1 tj016 同秒撞 PK 修前复现(双操作员·至多 3 轮)")
repro1 = False
for rnd in range(1, 4):
    q(f"DELETE FROM tj016 WHERE aae011 IN ('{OPA}','{OPB}')")
    rs = dual("POST", "/proc/PKG_RCPQ_TJ.PRC_WARM_SUGGESTION",
              lambda i: {"prm_aae011": (OPA if i == 0 else OPB)})
    codes = [r[1].get("appCode") for r in rs]
    errs = [(r[1].get("errMsg") or "") for r in rs]
    print(f"  轮{rnd}: appCode={codes} errs={ [e[:60] for e in errs] }")
    if codes.count(1) == 1 and any("PK_TJ016" in e for e in errs):
        chk(f"P1 轮{rnd} 一成一败(ORA-00001 golden 面)", True,
            f"appCode={codes}·败={next(e for e in errs if 'PK_TJ016' in e)[:80]}")
        repro1 = True
        break
    print(f"  轮{rnd} 未撞秒(双成)→下一轮")
if not repro1:
    chk("P1 同秒撞 PK 3 轮未复现(如实记·时序面)", False, "双线程计数查询未落在同一秒")
q(f"DELETE FROM tj016 WHERE aae011 IN ('{OPA}','{OPB}')")

sec("P2 atb903 协议号 max+1 修前复现(双协议并发 Commit)")
suffix0 = q("SELECT coalesce(max(substring(atb903 from 7))::numeric,0)::int FROM tb90 WHERE substring(atb903 from 7) ~ '^[0-9]+$'")
print(f"  修前发号前 max(后缀)={suffix0}")
psql(
    f"INSERT INTO tb90 (atb900, aab001, atb90r) VALUES ({T90A},{U_UNIT},'1'),({T90B},{U_UNIT},'1')",
    f"INSERT INTO tb91 (atb910, atb91z, atb912) VALUES ({T91A},{T90A},'1'),({T91B},{T90B},'1')")
def body_of(a, b):
    return {"tb90": rowjson(f"SELECT row_to_json(t) FROM tb90 t WHERE atb900={a}"),
            "tb91": rowjson(f"SELECT row_to_json(t) FROM tb91 t WHERE atb910={b}")}
bA, bB = body_of(T90A, T91A), body_of(T90B, T91B)
rs = dual("POST", "/interaction/" + urllib.parse.quote("REQ-tdaa_cont-Commit"),
          lambda i: (bA if i == 0 else bB) | {"aae011": (OPA if i == 0 else OPB)})
a903 = [rs[0][1].get("committed", {}).get("atb903"), rs[1][1].get("committed", {}).get("atb903")]
okc = [r[0] == 200 and r[1].get("committed", {}).get("atb903") for r in rs]
chk("P2 双提交均成(200+atb903 回带)", all(okc), str(a903))
P2OK = a903[0] == a903[1] and a903[0] is not None
chk("P2 两行 atb903 同值(静默重号面复现)", P2OK, str(a903))
db903 = q(f"SELECT substring(atb903 from 7) FROM tb90 WHERE atb900 IN ({T90A},{T90B}) ORDER BY atb900").splitlines()
chk("P2 库态双行后缀同值", db903[0] == db903[1], str(db903))
tb93n = q(f"SELECT count(*) FROM tb93 WHERE atb900 IN ({T90A},{T90B})")
chk("P2 tb93 各建一批(2 行·服务端自动建批次面 TB93→tb93)", tb93n == "2", tb93n)
b900_1 = q(f"SELECT count(*) FROM tb93 WHERE atb900 IN ({T90A},{T90B}) AND atb900_1=atb900")
chk("P2 tb93.atb900_1=atb900 忠实面(2 行)", b900_1 == "2", b900_1)
psql(
    f"DELETE FROM tb93 WHERE atb900 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tc93 WHERE atb900 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tb91 WHERE atb910 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tb90 WHERE atb900 BETWEEN {LO} AND {HI}")

sec("P3 aab00a check-then-act 修前复现(并发双发号)")
rs = dual("GET", "/wb/azaa-next-aab00a")
v = [rs[0][1].get("aab00a"), rs[1][1].get("aab00a")]
P3OK = v[0] == v[1] and v[0] is not None
chk("P3 并发双 GET 同值(双发同号面复现)", P3OK, str(v))
v2 = [req("GET", "/wb/azaa-next-aab00a")[1].get("aab00a"),
      req("GET", "/wb/azaa-next-aab00a")[1].get("aab00a")]
chk("P3 顺序双 GET 仍同值(零写入=编号不耗·旧形)", v2[0] == v2[1], str(v2))

sec("P4 baz001 组内序号 max+1 修前复现(并发双推送 smedical)")
def push_body(i):
    return {"ym": YM, "kind": "smedical", "aab001": U_UNIT,
            "aae011": (OPA if i == 0 else OPB)}
rs = dual("POST", "/wb/hz/push", push_body)
pushed = [r[1].get("pushed") for r in rs]
chk("P4 双推送均成(pushed>=1)", all(isinstance(p, int) and p >= 1 for p in pushed), str(pushed))
bzs = q(f"SELECT baz001 FROM tc9w2 WHERE aab001={U_UNIT} AND aae002={YM} AND atc9w1='1' ORDER BY baz001").splitlines()
P4OK = len(bzs) == 2 and bzs[0] == bzs[1]
chk("P4 组内两行 baz001 同值(静默重号面复现)", P4OK, str(bzs))
bx = q(f"SELECT baz002 FROM tc9w2 WHERE aab001={U_UNIT} AND aae002={YM} ORDER BY baz002").splitlines()
chk("P4 baz002 对照=序列原值两行互异(既有序列面正常)", len(bx) == 2 and bx[0] != bx[1], str(bx))
psql(
    f"DELETE FROM tc9w2 WHERE aab001 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tc90 WHERE atc900 BETWEEN {LO} AND {HI}",
    f"DELETE FROM ab01 WHERE aab001 BETWEEN {LO} AND {HI}",
    f"DELETE FROM sys_org_user_unit WHERE aae011 IN ('{OPA}','{OPB}')")

sec("S9 SWEEP 自产面完整覆盖 + 发号器/audit 分记")
sweep = q(f"SELECT "
          f"(SELECT count(*) FROM tj016 WHERE aae011 IN ('{OPA}','{OPB}'))||'|'||"
          f"(SELECT count(*) FROM sys_org_user_unit WHERE aae011 IN ('{OPA}','{OPB}'))||'|'||"
          f"(SELECT count(*) FROM tb93 WHERE atb900 BETWEEN {LO} AND {HI})||'|'||"
          f"(SELECT count(*) FROM tc93 WHERE atb900 BETWEEN {LO} AND {HI})||'|'||"
          f"(SELECT count(*) FROM tb91 WHERE atb910 BETWEEN {LO} AND {HI})||'|'||"
          f"(SELECT count(*) FROM tb90 WHERE atb900 BETWEEN {LO} AND {HI})||'|'||"
          f"(SELECT count(*) FROM tc9w2 WHERE aab001 BETWEEN {LO} AND {HI} OR aae002={YM})||'|'||"
          f"(SELECT count(*) FROM tc90 WHERE atc900 BETWEEN {LO} AND {HI})||'|'||"
          f"(SELECT count(*) FROM ab01 WHERE aab001 BETWEEN {LO} AND {HI})")
chk("S9-sweep 带扫九域全零(tb93+tc93 分记)", sweep == "0|0|0|0|0|0|0|0|0", sweep)
SEQ1 = {s: int(q(f"SELECT last_value FROM {s}")) for s in SEQS}
delta = {s: SEQ1[s] - SEQ0[s] for s in SEQS}
nz = {s: d for s, d in delta.items() if d != 0}
print(f"S9-seq deltas: {json.dumps(delta)}(零值项略·非零如实分记)")
AU1 = int(q("SELECT COALESCE(max(id),0) FROM wb_audit_log"))
print(f"S9-audit: POST 留痕 +{AU1 - AU0}(interaction×2+proc×{2 if repro1 else 0}+push×2·留痕不清场恒行)")

print(f"\n== 修前面取证结论: P1 tj016撞PK={'复现' if repro1 else '未复现(3轮·如实)'} "
      f"P2 atb903重号={'复现' if P2OK else '未复现'} P3 aab00a双发={'复现' if P3OK else '未复现'} "
      f"P4 baz001重号={'复现' if P4OK else '未复现'}")
print(f"══ CC3-PRE-RACE-375: {'PASS(修前面全在案)' if not FAILS else 'FAIL=' + str(FAILS)} ══")
sys.exit(1 if FAILS else 0)
