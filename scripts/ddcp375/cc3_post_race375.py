# -*- coding: utf-8 -*-
"""cc3_post_race375 — 单375·CC-3/CC-4 修后竞态验证(app59=375 构建·jar 12:08·Started 12:09):
  修前探针(cc3_pre_race375·PASS 四面全复现)同形反转断言:
  P1 tj016 案R 重试(裁2): 双操作员同秒并发 → 双 appCode=1(败者睡眠跨秒重取号有界重试)·
     tj016 两行 id 互异(修前败者零行)。
  P2 atb903 序列化(裁1案A): 双协议并发 Commit → 两行 atb903 互异(T0 连发·地板 554·首发 0555/0556 见 12:10 run1)·
     tb93 2 行+atb900_1=atb900 忠实面保持。
  P3 aab00a 序列化(裁1案A): 并发双 GET → 互异(T0 连发·首发 98753170/71 见 12:10 run1); 顺序双 GET → 亦互异(发号即耗号
     =有意差异·修前零写入同值面)。
  P4 baz001 应用锁(裁4): 并发双推送 smedical → 组内两行 baz001 互异(pg_advisory_xact_lock
     串行化·后行者读 COMMITTED max); baz002 对照=序列互异保持。
  CC-4 四腿(判定域=URI+操作员+规范体 SHA-256·先申报后实施·指导方照准):
  C1 双击一放一拒(同端点同操作员同载荷并发在途→次者 code=-30051·proc 形报文);
  C2 顺序双发放行(第一请求 finally 移除→次者正常执行=零影响论证实弹);
  C3 异操作员并发双发双过(键含操作员不撞·亦=案R 重试第二实证);
  C4 dedup:reject audit 留痕恰数(铁律8·321 课 action 串无空格 LIKE)。
  C5 排除面负形: 并发同载荷 POST /interaction/export-csv → 双双非 -30051(作用面外零拦截)。
  60s 陈旧清扫=防御位代码路径未实弹(指导方注3·如实申报)。
  恒行: 夹具显式键域 1073750000-1073750999·操作员 900375002/900375003(9e7 域)·S0 重入自清 +
  S9 SWEEP 九域全零(tb93+tc93 分记)·audit 留痕不清场·凭据 env 必取形·发号器消耗如实分记
  (seq_tb90_atb903+2/seq_ab01_aab00a+4/baz002+2/tc9w2_atc9w0+2=本探针自耗面预期·其余零)。
"""
import json
import os
import subprocess
import datetime
import threading
import time
import urllib.parse
import urllib.request
import sys

BASE = "http://localhost:8080"
PG = ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-t", "-A"]
LO, HI = 1073750000, 1073750999
OPA, OPB = "900375002", "900375003"
U_UNIT = 1073750010
G_AAA030 = 999999
T90A, T90B = 1073750020, 1073750021
T91A, T91B = 1073750030, 1073750031
T90_PUSH = 1073750011
YM = "209912"
YM_D = YM[:4] + "-" + YM[4:] + "-01"        # '2099-12-01'(367 课日期形)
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
    """Barrier 对齐双线程并发(mkbody(i) 造各自载荷; GET 腿 mkbody=None)"""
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

print(f"cc3_post_race375 run @ {datetime.datetime.now():%Y-%m-%d %T} (app=8080·修后=375 构建 app59)")
AU0 = int(q("SELECT COALESCE(max(id),0) FROM wb_audit_log"))
SEQS = ["seq_tb91_atb910", "seq_tc90_atc900", "seq_tc93_atc930", "seq_tb90_atb903",
        "seq_ab01_aab00a", "seq_sys_baz001", "seq_sys_baz002", "seq_tc9w2_atc9w0", "seq_tc9w_atc9w0"]
SEQ0 = {s: int(q(f"SELECT last_value FROM {s}")) for s in SEQS}
print(f"S0 seq 基线(九序列·含 375 新激活/新建两件): {json.dumps(SEQ0)}")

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

sec("P1 tj016 案R 重试修后验证(双操作员同秒并发→双成)")
rs = dual("POST", "/proc/PKG_RCPQ_TJ.PRC_WARM_SUGGESTION",
          lambda i: {"prm_aae011": (OPA if i == 0 else OPB)})
codes = [r[1].get("appCode") for r in rs]
errs = [(r[1].get("errMsg") or "") for r in rs]
chk("P1 双操作员并发双成(appCode 双 1·案R 败者重试腿)", codes == [1, 1], f"codes={codes} errs={[e[:50] for e in errs]}")
ids = q(f"SELECT id FROM tj016 WHERE aae011 IN ('{OPA}','{OPB}') ORDER BY id").splitlines()
chk("P1 tj016 两行 id 互异(重试重取号实证·修前败者零行)", len(ids) == 2 and ids[0] != ids[1], str(ids))
chk("P1 golden 无 ORA-00001 报文外泄(重试成功面)", not any("ORA-00001" in e for e in errs), "双成零显错")
q(f"DELETE FROM tj016 WHERE aae011 IN ('{OPA}','{OPB}')")

sec("P2 atb903 序列化修后验证(双协议并发 Commit→互异)")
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
sfx = sorted(x[-4:] for x in a903 if x)
# 断言锚=T0 相对(375 二跑勘课·305 课序列只进不退): 「首发 0555/0556」绝对值仅修后首跑(12:10
# run1)成立, 该轮已耗号→探针跑序敏感=取材缺陷; 改 T0 基线相对(互异+连续+与基线差恰 2·强度不减)。
e903 = sorted([f"{SEQ0['seq_tb90_atb903']+1:04d}", f"{SEQ0['seq_tb90_atb903']+2:04d}"])
chk("P2 两行 atb903 互异=T0 连发(+1/+2·地板 554 序列同形面·首发形态见 12:10 run1)", sfx == e903, f"{a903} exp={e903}")
db903 = sorted(q(f"SELECT substring(atb903 from 7) FROM tb90 WHERE atb900 IN ({T90A},{T90B})").splitlines())
chk("P2 库态双行后缀互异=T0 连发同形", db903 == e903, f"{db903} exp={e903}")
tb93n = q(f"SELECT count(*) FROM tb93 WHERE atb900 IN ({T90A},{T90B})")
chk("P2 tb93 各建一批(2 行·忠实面保持)", tb93n == "2", tb93n)
b900_1 = q(f"SELECT count(*) FROM tb93 WHERE atb900 IN ({T90A},{T90B}) AND atb900_1=atb900")
chk("P2 tb93.atb900_1=atb900 忠实面(2 行)", b900_1 == "2", b900_1)
psql(
    f"DELETE FROM tb93 WHERE atb900 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tc93 WHERE atb900 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tb91 WHERE atb910 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tb90 WHERE atb900 BETWEEN {LO} AND {HI}")

sec("P3 aab00a 序列化修后验证(并发+顺序双 GET→互异=有意差异)")
rs = dual("GET", "/wb/azaa-next-aab00a")
v = [rs[0][1].get("aab00a"), rs[1][1].get("aab00a")]
chk("P3 并发双 GET 互异(序列必新值·修前同值面反转)", v[0] != v[1] and v[0] is not None, str(v))
ea0 = sorted([str(SEQ0["seq_ab01_aab00a"]+1), str(SEQ0["seq_ab01_aab00a"]+2)])
chk("P3 并发双 GET 值=T0 连发(+1/+2·地板同形面·首发形态见 12:10 run1)", sorted(v) == ea0, f"{v} exp={ea0}")
v2 = [req("GET", "/wb/azaa-next-aab00a")[1].get("aab00a"),
      req("GET", "/wb/azaa-next-aab00a")[1].get("aab00a")]
chk("P3 顺序双 GET 亦互异(发号即耗号·有意差异面申报)", v2[0] != v2[1] and v2[0] is not None, str(v2))
ea2 = sorted([str(SEQ0["seq_ab01_aab00a"]+3), str(SEQ0["seq_ab01_aab00a"]+4)])
chk("P3 顺序双 GET 值=T0 连发(+3/+4·连发连续)", sorted(v2) == ea2, f"{v2} exp={ea2}")

sec("P4 baz001 应用锁修后验证(并发双推送 smedical→组内互异)")
def push_body(i):
    return {"ym": YM, "kind": "smedical", "aab001": U_UNIT,
            "aae011": (OPA if i == 0 else OPB)}
rs = dual("POST", "/wb/hz/push", push_body)
pushed = [r[1].get("pushed") for r in rs]
chk("P4 双推送均成(pushed>=1)", all(isinstance(p, int) and p >= 1 for p in pushed), str(pushed))
bzs = sorted(q(f"SELECT baz001 FROM tc9w2 WHERE aab001={U_UNIT} AND aae002={YM} AND atc9w1='1'").splitlines())
chk("P4 组内两行 baz001 互异(锁串行化·修前同值面反转)", len(bzs) == 2 and bzs[0] != bzs[1], str(bzs))
chk("P4 组内序号=1/2 连续(组内计数语义保持)", bzs == ["1", "2"], str(bzs))
bx = sorted(q(f"SELECT baz002 FROM tc9w2 WHERE aab001={U_UNIT} AND aae002={YM}").splitlines())
chk("P4 baz002 对照=序列互异保持", len(bx) == 2 and bx[0] != bx[1], str(bx))

sec("C1 CC-4 双击一放一拒(同端点同操作员同载荷·并发在途)")
rej = None
for rnd in range(1, 4):
    q(f"DELETE FROM tj016 WHERE aae011='{OPA}'")
    rs = dual("POST", "/proc/PKG_RCPQ_TJ.PRC_WARM_SUGGESTION",
              lambda i: {"prm_aae011": OPA})   # 恒同载荷=双击面
    cds = [r[1].get("appCode") for r in rs]
    cdsj = [r[1].get("code") for r in rs]
    print(f"  轮{rnd}: appCode={cds} code={cdsj}")
    if sorted(cds) == [-1, 1] and any(c == -30051 for c in cdsj):
        rej = [i for i, c in enumerate(cdsj) if c == -30051]
        chk(f"C1 轮{rnd} 一放一拒(-30051·proc 形报文在案)", True,
            f"拒报文={json.dumps(rs[rej[0]][1], ensure_ascii=False)[:90]}")
        break
    time.sleep(1.2)  # 未撞在途窗→稍候重试轮
if rej is None:
    chk("C1 双击一放一拒 3 轮未复现(如实记)", False, "双请求未落在同一在途窗")

sec("C2 CC-4 顺序双发放行(零影响论证实弹)")
q(f"DELETE FROM tj016 WHERE aae011='{OPA}'")
r1 = req("POST", "/proc/PKG_RCPQ_TJ.PRC_WARM_SUGGESTION", {"prm_aae011": OPA})
time.sleep(0.3)  # 顺序时序(等第一请求完成窗口)
r2 = req("POST", "/proc/PKG_RCPQ_TJ.PRC_WARM_SUGGESTION", {"prm_aae011": OPA})
chk("C2 顺序双发双成(appCode 双 1·finally 移除键面)", r1[1].get("appCode") == 1 and r2[1].get("appCode") == 1,
    f"{r1[1].get('appCode')}/{r2[1].get('appCode')}")
chk("C2 顺序双发零 -30051(非持久窗口=完成即放)", r1[1].get("code") != -30051 and r2[1].get("code") != -30051,
    f"{r1[1].get('code')}/{r2[1].get('code')}")

sec("C3 CC-4 异操作员并发双发双过(键含操作员不撞)")
q(f"DELETE FROM tj016 WHERE aae011 IN ('{OPA}','{OPB}')")
rs = dual("POST", "/proc/PKG_RCPQ_TJ.PRC_WARM_SUGGESTION",
          lambda i: {"prm_aae011": (OPA if i == 0 else OPB)})
cds = [r[1].get("appCode") for r in rs]
chk("C3 异操作员并发双过(判定域操作员维度实证)", cds == [1, 1], f"codes={cds}")

sec("C5 CC-4 排除面负形(export-csv 作用面外零拦截)")
rs = dual("POST", "/interaction/export-csv", lambda i: {"code": "REQ-tdaa_cont-Save", "rows": []})
cj = [r[1].get("code") for r in rs]
chk("C5 export-csv 并发同载荷双双非 -30051(排除面)", all(c != -30051 for c in cj), f"codes={cj}")

sec("S9 SWEEP 九域全零 + 发号器/audit 分记")
psql(
    f"DELETE FROM tj016 WHERE aae011 IN ('{OPA}','{OPB}')",
    f"DELETE FROM sys_org_user_unit WHERE aae011 IN ('{OPA}','{OPB}')",
    f"DELETE FROM tb93 WHERE atb900 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tc93 WHERE atb900 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tb91 WHERE atb910 BETWEEN {LO} AND {HI} OR atb91z BETWEEN {LO} AND {HI}",
    f"DELETE FROM tb90 WHERE atb900 BETWEEN {LO} AND {HI} OR aab001 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tc9w2 WHERE aab001 BETWEEN {LO} AND {HI} OR aae002={YM}",
    f"DELETE FROM tc90 WHERE atc900 BETWEEN {LO} AND {HI} OR aab001 BETWEEN {LO} AND {HI}",
    f"DELETE FROM ab01 WHERE aab001 BETWEEN {LO} AND {HI}")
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
print(f"S9-seq deltas: {json.dumps(delta)}(预期自耗面: atb903+2 P2/aab00a+4 P3/baz002+2·tc9w2+2 P4·其余零)")
exp = {"seq_tb90_atb903": 2, "seq_ab01_aab00a": 4, "seq_sys_baz002": 2, "seq_tc9w2_atc9w0": 2}
bad = {s: (delta[s], exp.get(s, 0)) for s in SEQS if delta[s] != exp.get(s, 0)}
chk("S9-seq deltas 与预期自耗面恰等(如实分记)", not bad, str(bad))
AU1 = int(q("SELECT COALESCE(max(id),0) FROM wb_audit_log"))
DR = q(f"SELECT count(*) FROM wb_audit_log WHERE id>{AU0} AND action='dedup:reject'")
print(f"S9-audit: POST 留痕 +{AU1 - AU0}(P1×2+P2×2+P4×2+C1×2+C2×2+C3×2+C5×2=14·留痕不清场恒行)·"
      f"dedup:reject={DR}(C1 拒 1·铁律8)")
chk("S9-audit dedup:reject 恰 1(C4 留痕断言)", DR == "1", DR)

print(f"\n== 修后结论: P1案R重试={'PASS' if 'P1' not in str(FAILS) else 'FAIL'} "
      f"P2 atb903互异={'PASS' if 'P2' not in str(FAILS) else 'FAIL'} "
      f"P3 aab00a互异={'PASS' if 'P3' not in str(FAILS) else 'FAIL'} "
      f"P4 baz001互异={'PASS' if 'P4' not in str(FAILS) else 'FAIL'} "
      f"CC-4={'PASS' if not any(t.startswith(('C1','C2','C3','C5','S9-audit')) for t in FAILS) else 'FAIL'}")
print(f"══ CC3-POST-RACE-375: {'PASS(修后面全反转+CC-4 三腿在案)' if not FAILS else 'FAIL=' + str(FAILS)} ══")
sys.exit(1 if FAILS else 0)
