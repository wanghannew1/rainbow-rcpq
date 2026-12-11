# -*- coding: utf-8 -*-
"""cc2_dualsession371 — CC-2 读回校验首面 B2 形双会话并发实证(单371 T4·单369 §二.4 默认路线):
  首发面=tc90 合同行(UpdateExecutor.execute modified 支·meta.table=TC90 store 族)。
  机制=行带 __dirty(客户端改动列清单)时, __dirty 以外已提交列逐一与 em.find 现值比对,
  不等即 IllegalArgumentException→网关 catch→{"error",code:-30001}·@Transactional 回滚。
  B2 判例形: 会话A/会话B 同读一行(fixture 同基线), A 先存(一成), B 以陈旧回显保存(一拒),
  库态=A 后状态(B 改动整体回滚)=静默覆盖不可能铁证。
  腿: L1 A 存(一成)/L2 B 陈旧存(一拒)/L3 库态=A 后/L4 B 刷新重存(负向腿=机制自愈)/
      L5 旧契约零回退腿(无 __dirty 整行存=旧行为)/L6 时间列豁免腿(申报面)。
  交互码=REQ-tdba_cont-tc90Store_new-Save(LemisBusinessMgrPoJo/update·storeOf=tc90Store_new
  →TC90·pk=atc900·spec 非特例分支=通用 rows 通道)。
  恒行: 夹具显式键域 1073710000-1073710999(发号域>1e7·严禁业务值匹配)·S0 重入自清+
  S9 SWEEP 自产面完整覆盖(tc90 单表·无 seq 消耗=零 nextval 面明示声明零)·audit 留痕不清场
  (每 POST 一行·aae011=P371CC2A)·凭据 env 必取形(勘误A 整改形)。
"""
import json
import os
import subprocess
import datetime
import urllib.parse
import urllib.request
import sys

BASE = "http://localhost:8080"
PG = ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-t", "-A"]
OPR = "P371CC2A"
F = 1073710410            # fixture atc900 (tc90 pk)
LO, HI = 1073710000, 1073710999
CODE = "REQ-tdba_cont-tc90Store_new-Save"
NM0 = "读回校验探针甲"     # fixture aac003 原值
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

def post(body):
    req = urllib.request.Request(BASE + "/interaction/" + urllib.parse.quote(CODE), method="POST",
        data=json.dumps(body).encode("utf-8"), headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode("utf-8", "replace") or "{}")

def chk(tag, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {tag}" + (f" :: {detail}" if detail else ""))
    if not ok:
        FAILS.append(tag)

def sec(t):
    N[0] += 1
    print(f"\n──── {N[0]:02d} {t} ────")

print(f"cc2_dualsession371 run @ {datetime.datetime.now():%Y-%m-%d %T} (app=8080·B2 双会话)")
AU0 = int(q("SELECT COALESCE(max(id),0) FROM wb_audit_log"))

sec("S0 重入自清 + 夹具(tc90 单行·显式键域)")
c = psql(
    f"DELETE FROM tc90 WHERE atc900 BETWEEN {LO} AND {HI} OR aab001 BETWEEN {LO} AND {HI}",
    f"DELETE FROM sys_org_user_unit WHERE aae011='{OPR}'",
    f"INSERT INTO sys_org_user_unit (aae011, aae017) VALUES ('{OPR}','夹具371读回探针')",
    f"INSERT INTO tc90 (atc900, atb930, aab001, aac001, atb900, aac003, aac002, aae011, atb90r, aae002, atc90c) "
    f"VALUES ({F},1073710400,1073710390,1073710411,1073710420,'{NM0}','23671900100100104','{OPR}','3',229912,'2299-12-01')")
print(f"S0: {c.splitlines()}")

rowA = {"__state": "modified", "atc900": F, "atb90r": "5", "aac003": NM0, "aae011": OPR,
        "__dirty": ["atb90r"]}          # A 只改 atb90r; aac003 回显=基线值(非 dirty·须与库等)
rowB = {"__state": "modified", "atc900": F, "atb90r": "3", "aac003": "读回校验探针乙", "aae011": OPR,
        "__dirty": ["aac003"]}          # B 只改 aac003; atb90r 回显=陈旧 '3'(A 已改 5)→必拒

sec("L1 会话A 保存(一成·__dirty=[atb90r])")
st, r = post({"rows": [rowA], "aae011": OPR})
print(f"A: {st} {json.dumps(r, ensure_ascii=False)[:160]}")
chk("L1 A updated=1(一成)", st == 200 and r.get("updated") == 1, str(r))

sec("L2 会话B 陈旧保存(一拒·静默覆盖靶)")
st, r = post({"rows": [rowB], "aae011": OPR})
print(f"B: {st} {json.dumps(r, ensure_ascii=False)[:200]}")
chk("L2 B 被拒 code=-30001(一拒)", st == 200 and r.get("code") == -30001, str(r))
chk("L2 B 报文含『已被他人修改』", "已被他人修改" in (r.get("error") or ""), str(r.get("error"))[:80])

sec("L3 库态=A 后状态(B 改动整体回滚)")
db = q(f"SELECT atb90r, aac003 FROM tc90 WHERE atc900={F}").split("|")
chk("L3 atb90r='5'(A 改动存活)", db[0] == "5", str(db))
chk("L3 aac003=原值(B 改动回滚·静默覆盖不可能)", db[1] == NM0, str(db))

sec("L4 B 刷新重存(负向腿·回显新值后机制放行)")
rowB2 = dict(rowB, atb90r="5")          # 刷新: 回显 A 后的 atb90r
st, r = post({"rows": [rowB2], "aae011": OPR})
print(f"B2: {st} {json.dumps(r, ensure_ascii=False)[:160]}")
chk("L4 B 刷新后 updated=1", st == 200 and r.get("updated") == 1, str(r))
db = q(f"SELECT aac003 FROM tc90 WHERE atc900={F}")
chk("L4 aac003=乙值(B 改动落地)", db == "读回校验探针乙", db)

sec("L5 旧契约零回退腿(无 __dirty 整行存=旧行为不变)")
rowOld = {"__state": "modified", "atc900": F, "atb90r": "3", "aac003": "读回校验探针乙",
          "aae011": OPR}                # 无 __dirty·含陈旧他列随意改=旧 last-write-wins
st, r = post({"rows": [rowOld], "aae011": OPR})
print(f"old: {st} {json.dumps(r, ensure_ascii=False)[:160]}")
chk("L5 无 __dirty updated=1(旧契约放行)", st == 200 and r.get("updated") == 1, str(r))
chk("L5 旧行为面 atb90r='3'(last-write-wins 保持)", q(f"SELECT atb90r FROM tc90 WHERE atc900={F}") == "3")

sec("L6 时间列豁免腿(atc90c 回显异值不拒·申报面)")
rowT = {"__state": "modified", "atc900": F, "atb90r": "3", "atc90c": "2000-01-01 00:00:00",
        "aae011": OPR, "__dirty": ["atb90r"]}
st, r = post({"rows": [rowT], "aae011": OPR})
print(f"t: {st} {json.dumps(r, ensure_ascii=False)[:160]}")
chk("L6 时间列豁免 updated=1(不假拒)", st == 200 and r.get("updated") == 1, str(r))

sec("S9 SWEEP 清场 + 账面申报(自产面=tc90 单表·seq 零消耗明示声明零)")
psql(f"DELETE FROM tc90 WHERE atc900 BETWEEN {LO} AND {HI}",
     f"DELETE FROM sys_org_user_unit WHERE aae011='{OPR}'")
chk("S9 tc90 清场=0", int(q(f"SELECT count(*) FROM tc90 WHERE atc900 BETWEEN {LO} AND {HI}")) == 0)
au = int(q(f"SELECT count(*) FROM wb_audit_log WHERE id>{AU0} AND aae011='{OPR}' AND action LIKE 'interaction:%'"))
print(f"S9 audit delta={au}(五 POST=5·REQUIRES_NEW 留痕不清场·如实)")
chk("AU audit 五 POST=5", au == 5)

core = [f for f in FAILS]
print(f"\n══ CC2-DUALSESSION: {'PASS' if not core else 'FAIL=' + str(core)}·总失败 {len(FAILS)} ══")
sys.exit(1 if FAILS else 0)
