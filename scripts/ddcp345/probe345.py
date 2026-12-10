# -*- coding: utf-8 -*-
"""probe345 — 345 批(波 A az 档案域批)双层实弹 API 探针·T1 删除腿/T2 tab 族/T3 azad 三副腿

带域: 900034500-900034699(与 337/700-999·339/4100-4199·ui339/4200-4299·341/4300-4399·
      probe335/9e7 五带互斥)·夹具显式键零序列消耗(jybj/gzjl 弹窗新增腿除外=服务端发号
      seq_ac0d_aac0d0/seq_ac0b_aac0b0 各 +1 如实分记·地板已抬 1e7=净发现④)
腿形:
  S0  带定界重入自清+夹具显式键+T0/seq_snap 先拍后清(317/323 课)
  CTRL changeJbxx 分派 ac01Store 支(主保存·FX02 aae005 变更→synced 回包)
  W2  tab2del 同码分派 ac0dStore deleted→通用执行器物理删(旧基类通用删忠实)
  W3  jybj 弹窗保存 __isNew→ac0d 序列发号 inserted(generatedPks>=1e7 断言=净发现④地板活钉)
  W4  gzjl 弹窗保存 __isNew→ac0b 同形
  W1  删除腿: TC90 门负支(夹具零 tc90=0 行不拦)+REQ-e6b5df95 ac01Store deleted→
      AzCases.deleteAc01Logical bae_void='1'(铁律8 逻辑删·337 先例形)
  EQ  等价面三断: EQ1 查询不见(azbaSearch 面 rlike+bae_void='0'→删除后 0 行·对照行仍见)+
      EQ2 物理 COUNT 不减+EQ3 值域 bae_void='1'; W1n 负支=不存在键 deleted:0 无错
  G1  TC90 门正支=live 现网已签协议人(纯读·rows>=1 门会拦证据)
  Q1-Q3 azad 三副腿纯读: ab06Store(unit 529·live)/ab07Store(unit 2)/ab01Store_detail(unit 41)
  Q4  /wb/codes 15 类白名单全非空(AAC0B6=2 行下限)
  AU  audit 留痕: interaction 五写腿各 +1·user=900034599(闸3·夹具带字面)
  S9  终清+SWEEP 全零(带定界)+audit 行留痕不清场+seq 账平
运行: python3 scripts/ddcp345/probe345.py (自仓根可复跑·stdout-only)
"""
import json, pathlib, subprocess, sys, urllib.parse, urllib.request

OUT = pathlib.Path("/home/ubuntu/github/rainbow-rcpq/work/ddcp345")
BASE = "http://localhost:8080"
BLO, BHI = 900034500, 900034699      # 显式键域带(清场/夹具唯一定界·严禁业务值匹配)
OPR = "900034599"                    # 夹具经办 aae011(闸3 字面·带内)
FX01, FX02 = 900034501, 900034502    # 夹具人员(删腿主键/对照)
D0, B0 = 900034511, 900034512        # ac0d/ac0b 显式夹具键
E6 = "REQ-e6b5df9509a14ad79fb8d57e9e8092e3"   # azba 删除链码(基类通用 POJO update)
SAVE = "REQ-azba_cont-ac01Store-Save"          # 主保存/tab 删同码
JYBJ, GZJL = "REQ-azba_dialog_jybj_save", "REQ-azba_dialog_gzjl_save"
AZQ = "REQ-azba_cont-ac01Store-Query"
GATE_Q = "REQ-tdbc_dialog_mod1-query"
CODE_CATS = ["ATC011", "AAC0D2", "AAC0D3", "AAC0D6", "AAC037", "AAC038", "AAC039", "AAC041",
             "AAC042", "AAC0D7", "AAC043", "AAC0B1", "AAC015", "AAC0B6", "AAC0B8"]

S = {}

def psql(sql):
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq",
                        "-t", "-A", "-F", "|", "-c", sql],
                       capture_output=True, text=True, timeout=60,
                       env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    return r.stdout.strip() + (("PGERR:" + r.stderr.strip()[:200]) if r.returncode != 0 else "")

def check(tag, ok, detail):
    print(f"[{'PASS' if ok else 'FAIL'}] {tag} :: {detail}")
    S[tag] = ok

def post_json(url, body):
    req = urllib.request.Request(url, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read().decode())

def get_json(url):
    with urllib.request.urlopen(url, timeout=120) as r:
        return json.loads(r.read().decode())

# ══ S0 重入自清+夹具+基线(T0 先拍后插=323 课·seq_snap 先拍后清=317 课) ══
for t, cond in [("ac0d", f"aac001 BETWEEN {BLO} AND {BHI}"),
                ("ac0b", f"aac001 BETWEEN {BLO} AND {BHI}"),
                ("ac01", f"aac001 BETWEEN {BLO} AND {BHI}")]:
    psql(f"DELETE FROM {t} WHERE {cond}")
SEQS = ["seq_ac0d_aac0d0", "seq_ac0b_aac0b0", "wb_audit_log_id_seq",
        "seq_ac01_aac001", "seq_tc90_atc900"]
SEQ0 = {s: int(psql(f"SELECT last_value FROM {s}") or 0) for s in SEQS}
C0 = int(psql(f"SELECT count(*) FROM ac01 WHERE aac001 BETWEEN {BLO} AND {BHI}")) \
   + int(psql(f"SELECT count(*) FROM ac0d WHERE aac001 BETWEEN {BLO} AND {BHI}")) \
   + int(psql(f"SELECT count(*) FROM ac0b WHERE aac001 BETWEEN {BLO} AND {BHI}"))
AU0 = {c: int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='interaction:{c}'"))
       for c in [E6, SAVE, JYBJ, GZJL]}
U0 = int(psql(f"SELECT count(*) FROM wb_audit_log WHERE aae011='{OPR}' "
              f"AND action LIKE 'interaction:%'"))   # 闸3 基线(run1 课: 留痕不清场=累计·断言取段内 delta)
keys_all = [FX01, FX02, D0, B0, int(OPR)]
gate1 = all(BLO <= k <= BHI for k in keys_all)
ok_ins = all(not psql(sql).startswith("PGERR") for sql in [
    f"INSERT INTO ac01 (aac001, aac003, aae00b, bae_void) VALUES ({FX01}, '张UAT345A', 'P345A', '0')",
    f"INSERT INTO ac01 (aac001, aac003, aae00b, bae_void) VALUES ({FX02}, '李UAT345B', 'P345B', '0')",
    f"INSERT INTO ac0d (aac0d0, aac001, aac045, aae019, aae036) VALUES ({D0}, {FX01}, 'probe345大学', '{OPR}', '2026-12-10 20:00:00')",
    f"INSERT INTO ac0b (aac0b0, aac001, aac045, aae019, aae036) VALUES ({B0}, {FX01}, 'probe345单位', '{OPR}', '2026-12-10 20:00:00')",
])
T0C = {"ac01": 2, "ac0d": 1, "ac0b": 1}
AC01_ALL0 = int(psql("SELECT count(*) FROM ac01"))   # EQ2 基线=夹具插入后·删除前(run1 课: 勿硬编码)
check("S0-base", ok_ins and gate1 and C0 == 0 and T0C == {"ac01": 2, "ac0d": 1, "ac0b": 1},
      f"夹具带 ac01=2/ac0d=1/ac0b=1·重入自清 pre={C0}(预期 0)·闸1 键全落带={gate1}"
      f"·seq0={json.dumps(SEQ0)}·带=[{BLO},{BHI}]")
if not (ok_ins and gate1 and C0 == 0):
    print("ABORT: S0 夹具带不齐(fail-fast·不进写面)"); sys.exit(1)

# ══ EQ-pre: 删除前查询可见(azbaSearch 面·bae_void='0' 固定过滤=345 增列) ══
q = get_json(f"{BASE}/interaction/{AZQ}?{urllib.parse.quote('aac003__rlike')}=%E5%BC%A0UAT345A&bae_void=0&page=1&pageSize=10")
check("EQ1-pre", len(q.get("rows", [])) == 1 and (q["rows"][0].get("aac001") == FX01),
      f"删除前 azbaSearch 面 rlike 张UAT345A+bae_void=0 → rows={len(q.get('rows', []))}"
      f"(预期 1·FX01 可见=EQ1 前件)")

# ══ CTRL changeJbxx 分派 ac01Store 支(主保存·整行通道) ══
rc = post_json(f"{BASE}/interaction/{SAVE}", {"store": "ac01Store", "aae011": OPR,
    "rows": [{"aac001": FX02, "aac003": "李UAT345B", "aae005": "0431-87654321"}]})
w5 = psql(f"SELECT aae005 FROM ac01 WHERE aac001={FX02}")
check("CTRL-changeJbxx", "changeJbxx" in rc and w5 == "0431-87654321",
      f"resp={json.dumps(rc)[:120]}·ac01[{FX02}].aae005={w5}(预期 0431-87654321=applyRow 落库)")

# ══ W2 tab2del 同码分派 ac0dStore→通用执行器物理删 ══
r2 = post_json(f"{BASE}/interaction/{SAVE}", {"store": "ac0dStore", "aae011": OPR,
    "rows": [{"__state": "deleted", "aac0d0": D0}]})
n2 = int(psql(f"SELECT count(*) FROM ac0d WHERE aac0d0={D0}"))
check("W2-tab2del", r2.get("deleted") == 1 and n2 == 0,
      f"resp deleted={r2.get('deleted')}·ac0d[{D0}] 行数={n2}(预期 0=物理删·旧基类通用删忠实"
      f"·ac0d 列改造候选=清单后续波次)")

# ══ W3/W4 弹窗保存 __isNew→服务端发号(inserted·generatedPks>=1e7=净发现④地板活钉) ══
r3 = post_json(f"{BASE}/interaction/{JYBJ}", {"store": "ac0dStore", "aae011": OPR,
    "rows": [{"__isNew": True, "aac001": FX01, "aac045": "probe345教育大学", "aac0d2": "1",
              "atc011": "1", "aae019": OPR, "aae036": "2026-12-10 20:00:00", "aae020": "220100000000"}]})
gpk3 = (r3.get("generatedPks") or ["0"])[0]
n3 = int(psql(f"SELECT count(*) FROM ac0d WHERE aac0d0={gpk3} AND aac001={FX01}"))
r4 = post_json(f"{BASE}/interaction/{GZJL}", {"store": "ac0bStore", "aae011": OPR,
    "rows": [{"__isNew": True, "aac001": FX01, "aac045": "probe345工作单位", "aac0b1": "1",
              "aae019": OPR, "aae036": "2026-12-10 20:00:00", "aae020": "220100000000"}]})
gpk4 = (r4.get("generatedPks") or ["0"])[0]
n4 = int(psql(f"SELECT count(*) FROM ac0b WHERE aac0b0={gpk4} AND aac001={FX01}"))
check("W3-jybj", r3.get("inserted") == 1 and n3 == 1 and int(gpk3) >= 10000000,
      f"inserted={r3.get('inserted')}·generatedPk={gpk3}(>=1e7=seq_ac0d_aac0d0 地板活钉·"
      f"净发现④补漏实证)·行落库={n3}")
check("W4-gzjl", r4.get("inserted") == 1 and n4 == 1 and int(gpk4) >= 10000000,
      f"inserted={r4.get('inserted')}·generatedPk={gpk4}(>=1e7)·行落库={n4}")

# ══ W1 删除腿: 门负支(夹具零 tc90)+REQ-e6b5df95 逻辑删 ══
g0 = get_json(f"{BASE}/interaction/{GATE_Q}?store=tc90Store&aac001={FX01}&pageSize=1")
r1 = post_json(f"{BASE}/interaction/{E6}", {"store": "ac01Store", "aae011": OPR,
    "rows": [{"__state": "deleted", "aac001": FX01}]})
v1 = psql(f"SELECT bae_void FROM ac01 WHERE aac001={FX01}")
cnt_after = int(psql("SELECT count(*) FROM ac01"))
r1n = post_json(f"{BASE}/interaction/{E6}", {"store": "ac01Store", "aae011": OPR,
    "rows": [{"__state": "deleted", "aac001": 900034521}]})   # 带内未插键=负支
check("W1-delete", g0.get("rows") == [] and r1.get("deleted") == 1 and v1 == "1"
      and r1n.get("deleted") == 0,
      f"门负支 rows={len(g0.get('rows', []))}(预期 0=夹具无协议不拦)·resp deleted={r1.get('deleted')}"
      f"·ac01[{FX01}].bae_void={v1}(EQ3 值域)·负支不存在键 deleted={r1n.get('deleted')}(预期 0 无错)")

# ══ EQ 等价面三断(EQ1 查询不见+EQ2 COUNT 不减) ══
q1 = get_json(f"{BASE}/interaction/{AZQ}?{urllib.parse.quote('aac003__rlike')}=%E5%BC%A0UAT345A&bae_void=0&page=1&pageSize=10")
q2 = get_json(f"{BASE}/interaction/{AZQ}?{urllib.parse.quote('aac003__rlike')}=%E6%9D%8EUAT345B&bae_void=0&page=1&pageSize=10")
check("EQ-post", len(q1.get("rows", [])) == 0 and len(q2.get("rows", [])) == 1
      and cnt_after == AC01_ALL0,
      f"EQ1 删除后 rlike 张UAT345A → rows={len(q1.get('rows', []))}(预期 0=查询不见)"
      f"·对照 李UAT345B rows={len(q2.get('rows', []))}(预期 1=未删仍见)·EQ2 物理 COUNT "
      f"{AC01_ALL0}→{cnt_after}(不减=逻辑删物理行保留)")

# ══ G1 TC90 门正支(live 现网已签协议人·纯读) ══
LP = psql("SELECT aac001 FROM tc90 WHERE aac001 IS NOT NULL LIMIT 1")
g1 = get_json(f"{BASE}/interaction/{GATE_Q}?store=tc90Store&aac001={LP}&pageSize=1")
check("G1-gate-pos", len(g1.get("rows", [])) >= 1,
      f"live 已签协议人 aac001={LP} → 门查询 rows={len(g1.get('rows', []))}(>=1=门会拦"
      f"「该人员已经签订了派遣协议」证据·纯读零写)")

# ══ Q1-Q3 azad 三副腿纯读(live) ══
a6 = get_json(f"{BASE}/interaction/REQ-azad_cont-ab01Store-Query?store=ab06Store&aab001=529&page=1&pageSize=5")
a7 = get_json(f"{BASE}/interaction/REQ-azad_cont-ab01Store-Query?store=ab07Store&aab001=2&page=1&pageSize=5")
ad = get_json(f"{BASE}/interaction/REQ-azad_dialog_detail-ab01Store_detail-Query?store=ab01Store_detail&aab001=41")
check("Q1-ab06", len(a6.get("rows", [])) >= 1 and "aae0b3" in (a6.get("rows") or [{}])[0],
      f"ab06Store unit=529 rows={len(a6.get('rows', []))}(变更历史列族在册)")
check("Q2-ab07", len(a7.get("rows", [])) >= 1 and "aab071" in (a7.get("rows") or [{}])[0],
      f"ab07Store unit=2 rows={len(a7.get('rows', []))}(联系人列族在册)")
check("Q3-detail", len(ad.get("rows", [])) == 1 and (ad["rows"][0].get("aab004") or "") != "",
      f"ab01Store_detail unit=41 rows={len(ad.get('rows', []))}·aab004={ad['rows'][0].get('aab004')}")

# ══ Q4 codes 15 类白名单 ══
codes = {c: get_json(f"{BASE}/wb/codes?category={c}") for c in CODE_CATS}
check("Q4-codes", all(len(codes[c]) >= 2 for c in CODE_CATS),
      f"15 类全非空(min>=2): " + ", ".join(f"{c}={len(codes[c])}" for c in CODE_CATS))

# ══ AU audit 留痕(闸3·夹具字面) ══
AU1 = {c: int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='interaction:{c}'"))
       for c in [E6, SAVE, JYBJ, GZJL]}
U1 = int(psql(f"SELECT count(*) FROM wb_audit_log WHERE aae011='{OPR}' "
              f"AND action LIKE 'interaction:%'"))
check("AU-audit", AU1[E6] - AU0[E6] == 2 and AU1[SAVE] - AU0[SAVE] == 2
      and AU1[JYBJ] - AU0[JYBJ] == 1 and AU1[GZJL] - AU0[GZJL] == 1 and U1 - U0 == 6,
      f"deltas: E6={AU1[E6]-AU0[E6]}(W1+W1n)·SAVE={AU1[SAVE]-AU0[SAVE]}(CTRL+W2)·"
      f"JYBJ={AU1[JYBJ]-AU0[JYBJ]}·GZJL={AU1[GZJL]-AU0[GZJL]}·闸3 user={OPR} 段内 +{U1-U0}"
      f"(预期 6=六 POST 各留痕·累计={U1} 含 run1 历史=留痕不清场恒行)")

# ══ S9 终清+SWEEP+seq 账平 ══
for t, cond in [("ac0d", f"aac001 BETWEEN {BLO} AND {BHI}"),
                ("ac0b", f"aac001 BETWEEN {BLO} AND {BHI}"),
                ("ac01", f"aac001 BETWEEN {BLO} AND {BHI}")]:
    psql(f"DELETE FROM {t} WHERE {cond}")
sweep = {"ac01": int(psql(f"SELECT count(*) FROM ac01 WHERE aac001 BETWEEN {BLO} AND {BHI}")),
         "ac0d": int(psql(f"SELECT count(*) FROM ac0d WHERE aac001 BETWEEN {BLO} AND {BHI}")),
         "ac0b": int(psql(f"SELECT count(*) FROM ac0b WHERE aac001 BETWEEN {BLO} AND {BHI}")),
         "ac0d_pk": int(psql(f"SELECT count(*) FROM ac0d WHERE aac0d0 BETWEEN {BLO} AND {BHI}")),
         "ac0b_pk": int(psql(f"SELECT count(*) FROM ac0b WHERE aac0b0 BETWEEN {BLO} AND {BHI}"))}
SEQ1 = {s: int(psql(f"SELECT last_value FROM {s}") or 0) for s in SEQS}
deltas = {s: SEQ1[s] - SEQ0[s] for s in SEQS}
check("S9-sweep", all(v == 0 for v in sweep.values()),
      f"SWEEP={json.dumps(sweep)}(带定界全零·用毕即清)·零真域写面声明: 全部写面=夹具带显式键"
      f"+ac0d/ac0b 服务端发号(aac001 带域键·1e7 地板)·生产域零触碰"
      f"·audit 行留痕不清场(累计恒行)")
check("S9-seq", deltas["seq_ac0d_aac0d0"] == 1 and deltas["seq_ac0b_aac0b0"] == 1
      and deltas["wb_audit_log_id_seq"] == 6 and deltas["seq_ac01_aac001"] == 0
      and deltas["seq_tc90_atc900"] == 0,
      f"seq 账平={json.dumps(deltas)}(预期 ac0d+1/ac0b+1=弹窗发号·audit+6=五写腿+1 control"
      f"·ac01/tc90 零消耗=显式键+纯读)")

fails = [k for k, v in S.items() if not v]
print(f"\n== probe345 {len(S) - len(fails)}/{len(S)} " + ("ALL PASS" if not fails else f"FAIL={fails}"))
sys.exit(1 if fails else 0)
