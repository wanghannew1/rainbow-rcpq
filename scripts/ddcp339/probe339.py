# -*- coding: utf-8 -*-
"""probe339.py — 单339 TB90 ghost 直连面收尾批·T2 第一层(API 普查断言)
(337 形制延续·新形制第四波: 脚本居 scripts/ddcp339/·盘档落 work/ddcp339/)。

本批=五补过滤面普查断言(每面 void 行 0 命中=带过滤/不带过滤逐行对=过滤承重实证)
+维持可达面申报腿+天然不可见不变式腿+337 已滤面回归钉。查询 probe=零写面 POST
(写面断言腿=ui339 取消腿承担·三闸申报见腿册)。

腿册(夹具 9e8 显式键域 900034100-900034199=与 probe337 带 700-999/ui339 带 4200-4299
  三带互斥·零序列消耗·T0 先拍后插=323 课):
  S0  带定界重入自清+夹具: ab01[4198]+tb90×3[101 活对照 r=3/102 ghost r=2 void=1
      (qxcl 取消形)/103 合成态 ghost r=1+t=1 void=1(证 tdaa 过滤活性·非业务可达态如实注记)]
      +tb91×2[111 ghost 待审 912='2' void=1(tdad 域)/112 ghost 912='3' void=1(tdae 网格域)]
      +seq T0 快照+audit Q 面 T0 基线
      三闸申报: 闸1 键全落带(代码级)=兑现; 闸2 POST 域键闸/闸3 audit 上下文=本 probe
      零写面 POST 不适用→ui339 取消腿承担(如实申报形·334 追认形适配)
  F1  tdac 协议管理列表(本批 FIX·D1 实锚面): REQ-tdac_cont-tb90Store-Q tb90Store
      atb900=102 键域逐行对: 带 bae_void=0→0 行/不带→1 行(过滤承重)
  F2  tdac 高级查询弹窗(本批 FIX): REQ-tdac_dialog_query-tb90Store-Q tb90Store_query
      +三 fx(r ne 5/p ne 0/aae100 eq 1·ghost r=2 本可全穿) 带→0/不带→1
  F3  tdaa 暂存协议列表(本批 FIX): REQ-tdaa_cont-tb90Store-Q tb90Store
      合成态 103 带→0/不带→1(过滤活性)+102 状态域天然不含腿(r=2 不带过滤亦 0=NAT 双保险申报)
  F4  tdad 协议信息审核列表(本批 FIX·tb91 审批列表族): REQ-tdad_cont-tb91Store-Q
      tb91Store_grid(列 337 已增) atb910=111 带→0/不带→1
  F5  d3CheckAtb904 唯一性校验面(本批 FIX·条件校验查询面): REQ-tdae_dialog_qxcl-tb90Store-Q
      tb90Store atb904=1+aab001+atb90r__nin=5: 带→恰 1 行=活对照 101(r=3)/不带→2 行
      (ghost 102 现形=不滤则「提交审核」假冲突实证·旧 :219-233 HQL 物理删=查不到)
  F6  tdae 处理台列表(337 DONE 面·回归钉): REQ-tdae_cont-tb91Store-Q tb91Store_grid
      atb910=112 带→0/不带→1(337 EQ1 同形)
  NAT tdab 待审协议列表天然不可见不变式: REQ-tdab_cont-tb90Store-Q v_ab01_tb90Store_1
      (视图无过滤·DDL 零): aab001+atb90p=1 宽腿→3 行全现(视图本体不滤=如实)+
      面真参(+atb90r=3)→恰 101(102/103 r≠3 被 状态预滤 天然排除=TdaeCancelCases
      唯一写入口不变式 void 行 r∈{2,1} 恒≠3)
  D1E 回显面维持可达申报腿(边界④·非缺陷): REQ-tdab_dialog_detail-tb90Store-Q
      tb90Store_detail atb900=102→1 行(主键直取=维持可达逐面注记·裁定权指导方)
  AU  audit 读面零留痕: 五 Q REQ action delta 全 0(查询腿不写账=读面恒行如实)+
      probe 零 POST 申报
  SX  同步面口径: tb90/tb91 在册 tb92 不在(337 同款如实)
  S9  终清+SWEEP 带定界全零+seq 账平(十二序列全零=夹具显式键+零 POST)
运行: python3 scripts/ddcp339/probe339.py (自仓根可复跑·stdout-only, 盘档另录)
"""
import json, pathlib, subprocess, sys, urllib.parse, urllib.request

BASE = "http://localhost:8080"
FX = "900000931"
AAB = 900034198
CT90, G90, T90 = 900034101, 900034102, 900034103
G91, G91C = 900034111, 900034112
BLO, BHI = 900034100, 900034199
UNIT = "夹具单位甲339"
Q_TDAC = "REQ-tdac_cont-tb90Store-Q"
Q_TDACQ = "REQ-tdac_dialog_query-tb90Store-Q"
Q_TDAA = "REQ-tdaa_cont-tb90Store-Q"
Q_TDAD = "REQ-tdad_cont-tb91Store-Q"
Q_TDAE = "REQ-tdae_cont-tb91Store-Q"
Q_QXCL = "REQ-tdae_dialog_qxcl-tb90Store-Q"
Q_TDAB = "REQ-tdab_cont-tb90Store-Q"
Q_DET = "REQ-tdab_dialog_detail-tb90Store-Q"
FX_ARR = [{"c": "atb90r", "o": "ne", "v": "5"}, {"c": "atb90p", "o": "ne", "v": "0"},
          {"c": "aae100", "o": "eq", "v": "1"}]
TDAARR = [{"c": "atb90r", "o": "eq", "v": "1"}, {"c": "atb90t", "o": "eq", "v": "1"},
          {"c": "atb90p", "o": "ne", "v": "0"}]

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

def get_json(url):
    with urllib.request.urlopen(url, timeout=120) as r:
        return json.loads(r.read().decode())

def iq(req, **params):
    q = urllib.parse.urlencode({k: str(v) for k, v in params.items() if v is not None})
    return get_json(f"{BASE}/interaction/{req}?{q}")

def rows_of(req, **params):
    return len((iq(req, **params) or {}).get("rows") or [])

# ══ S0 重入自清+夹具+基线(T0 先拍后插=323 课) ══
keys_all = [AAB, CT90, G90, T90, G91, G91C]
gate1 = all(BLO <= k <= BHI for k in keys_all)
band_sql = {
    "tb90": f"SELECT count(*) FROM tb90 WHERE atb900 BETWEEN {BLO} AND {BHI} OR aab001={AAB}",
    "tb91": f"SELECT count(*) FROM tb91 WHERE atb910 BETWEEN {BLO} AND {BHI}",
    "tb92": f"SELECT count(*) FROM tb92 WHERE atb920 BETWEEN {BLO} AND {BHI}",
    "tb93": f"SELECT count(*) FROM tb93 WHERE atb930 BETWEEN {BLO} AND {BHI}",
}
for t, cond in [("tb93", f"atb930 BETWEEN {BLO} AND {BHI}"),
                ("tb92", f"atb920 BETWEEN {BLO} AND {BHI}"),
                ("tb91", f"atb910 BETWEEN {BLO} AND {BHI}"),
                ("tb90", f"atb900 BETWEEN {BLO} AND {BHI} OR aab001={AAB}"),
                ("ab01", f"aab001={AAB}")]:
    psql(f"DELETE FROM {t} WHERE {cond}")
T0 = {t: psql(c) for t, c in band_sql.items()}
QREQS = [Q_TDAC, Q_TDACQ, Q_TDAA, Q_TDAD, Q_TDAE, Q_QXCL, Q_TDAB, Q_DET]
AU0 = {q: int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='interaction:{q}'")) for q in QREQS}
SEQS = ["seq_tb91_atb910", "seq_tc90_list_ikey", "seq_tc90_atc900", "seq_tc93_atc930",
        "seq_tb99_atb990", "wb_audit_log_id_seq", "seq_tb96_atb960", "seq_tb97_atb970",
        "seq_tb9a_atb9a0", "seq_aa04_aaa040", "seq_sys_baz001", "seq_sys_baz002"]
SEQ0 = {s: int(psql(f"SELECT last_value FROM {s}") or 0) for s in SEQS}
ok_ins = all(not psql(sql).startswith("PGERR") for sql in [
    f"INSERT INTO ab01 (aab001, aab004, bae011) VALUES ({AAB}, '{UNIT}', '{FX}')",
    # 活对照(有效协议态·d3Check/tdab/tdac 可见对照)
    f"INSERT INTO tb90 (atb900, aab001, aab004, atb903, atb904, atb90r, aae100, atb90p) "
    f"VALUES ({CT90}, {AAB}, '{UNIT}', 'HTC339A', '1', '3', '1', '1')",
    # ghost 行(qxcl 取消形: r='2' 提交审核态·void='1'·三 fx 全可穿)
    f"INSERT INTO tb90 (atb900, aab001, aab004, atb903, atb904, atb90r, aae100, atb90p, bae_void) "
    f"VALUES ({G90}, {AAB}, '{UNIT}', 'HTC339B', '1', '2', '1', '1', '1')",
    # 合成态 ghost(证 tdaa 过滤活性: r='1'+t='1' 本可穿 tdaa 状态域·非业务可达态=如实注记)
    f"INSERT INTO tb90 (atb900, aab001, aab004, atb903, atb904, atb90r, atb90t, aae100, atb90p, bae_void) "
    f"VALUES ({T90}, {AAB}, '{UNIT}', 'HTC339C', '1', '1', '1', '1', '1', '1')",
    # tb91 ghost 待审形(tdad 域 911 in 11-14)
    f"INSERT INTO tb91 (atb910, atb911, atb912, atb91z, atb900, aab004, aab00e, aae019, aae036, bae036, bae_void) "
    f"VALUES ({G91}, '11', '2', {G90}, {G90}, '{UNIT}', '01', '夹具经办339', '2026-12-10 09:00:00', '2026-12-10 15:00:00', '1')",
    # tb91 ghost tdae 网格域形(912='3' 过 atb912__nin 1,2)
    f"INSERT INTO tb91 (atb910, atb911, atb912, atb91z, atb900, aab004, aab00e, aae019, aae036, bae036, bae_void) "
    f"VALUES ({G91C}, '11', '3', {G90}, {G90}, '{UNIT}', '01', '夹具经办339', '2026-12-10 09:00:00', '2026-12-10 15:00:00', '1')",
])
C0 = {t: int(psql(c)) for t, c in band_sql.items()}
check("S0-base", ok_ins and gate1 and C0 == {"tb90": 3, "tb91": 2, "tb92": 0, "tb93": 0},
      f"夹具带={json.dumps(C0)}(预期 tb90=3[101/102/103]/tb91=2[111/112])·ins_ok={ok_ins}"
      f"·闸1 键全落带={gate1}(代码级)·T0={json.dumps(T0)}·带=[{BLO},{BHI}]"
      f"·三闸申报: 闸2/闸3=本 probe 零写面 POST 不适用→ui339 取消腿承担(334 追认形适配)")
if not (ok_ins and gate1 and C0 == {"tb90": 3, "tb91": 2, "tb92": 0, "tb93": 0}):
    print("ABORT: S0 夹具带不齐(fail-fast·不进普查面)"); sys.exit(1)

# ══ F1 tdac 协议管理列表(本批 FIX·D1 实锚面) ══
f1h = rows_of(Q_TDAC, store="tb90Store", atb900=G90, bae_void="0", page=1, pageSize=10)
f1v = rows_of(Q_TDAC, store="tb90Store", atb900=G90, page=1, pageSize=10)
check("F1-tdac-list", f1h == 0 and f1v == 1,
      f"带 bae_void=0→{f1h} 行/不带→{f1v} 行(预期 0/1=查询不见+物理仍在=旧物理删等价"
      f"·probe337 D1 挂账清偿腿·过滤承重)")

# ══ F2 tdac 高级查询弹窗(本批 FIX·三 fx 全穿 ghost) ══
f2h = rows_of(Q_TDACQ, store="tb90Store_query", atb900=G90, bae_void="0",
              __fx=json.dumps(FX_ARR), page=1, pageSize=10)
f2v = rows_of(Q_TDACQ, store="tb90Store_query", atb900=G90,
              __fx=json.dumps(FX_ARR), page=1, pageSize=10)
check("F2-tdac-advquery", f2h == 0 and f2v == 1,
      f"带→{f2h}/不带→{f2v}(预期 0/1·ghost r='2'≠'5'+p='1'≠'0'+a100='1'=三 fx 本全穿"
      f"=旧 299 池② qs_1 预置过滤语义下 ghost 可见·本批补过滤后不见)")

# ══ F3 tdaa 暂存协议列表(本批 FIX·合成态过滤活性+NAT 双保险) ══
f3h = rows_of(Q_TDAA, store="tb90Store", atb900=T90, bae_void="0",
              __fx=json.dumps(TDAARR), page=1, pageSize=10)
f3v = rows_of(Q_TDAA, store="tb90Store", atb900=T90,
              __fx=json.dumps(TDAARR), page=1, pageSize=10)
f3n = rows_of(Q_TDAA, store="tb90Store", atb900=G90,
              __fx=json.dumps(TDAARR), page=1, pageSize=10)
check("F3-tdaa-list", f3h == 0 and f3v == 1 and f3n == 0,
      f"合成态[103](r=1+t=1)带→{f3h}/不带→{f3v}(预期 0/1=过滤活性实证)·"
      f"qxcl 形[102](r=2)不带过滤亦={f3n} 行(预期 0=状态域天然不含=NAT 双保险申报:"
      f"真取消形本就不可达·合成态系过滤活性证明夹具非业务可达态)")

# ══ F4 tdad 协议信息审核列表(本批 FIX·tb91 审批列表族·列 337 已增) ══
f4h = rows_of(Q_TDAD, store="tb91Store_grid", atb910=G91, atb911__in="11,12,13,14",
              bae_void="0", page=1, pageSize=10)
f4v = rows_of(Q_TDAD, store="tb91Store_grid", atb910=G91, atb911__in="11,12,13,14",
              page=1, pageSize=10)
check("F4-tdad-grid", f4h == 0 and f4v == 1,
      f"带→{f4h}/不带→{f4v}(预期 0/1·tb91 ghost[111] atb911='11' 在域=单 339 T1③"
      f"审批列表族 ghost 清偿·旧 tdad_cont.js:66-72 物理删期=域内行恒活行)")

# ══ F5 d3CheckAtb904 唯一性校验面(本批 FIX·条件校验查询面) ══
f5h = iq(Q_QXCL, store="tb90Store", atb904="1", aab001=str(AAB), atb90r__nin="5",
         bae_void="0", page=1, pageSize=10)
f5v = iq(Q_QXCL, store="tb90Store", atb904="1", aab001=str(AAB), atb90r__nin="5",
         page=1, pageSize=10)
f5h_keys = sorted(str(r.get("atb900")) for r in (f5h.get("rows") or []))
f5v_keys = sorted(str(r.get("atb900")) for r in (f5v.get("rows") or []))
check("F5-d3check-unique", f5h_keys == [str(CT90)]
      and f5v_keys == sorted([str(CT90), str(G90), str(T90)]),
      f"带→{f5h_keys}(预期恰 [101]=活对照 r=3 可见·ghost 102/103 双隐)·不带→{f5v_keys}"
      f"(预期 [101,102,103]=双 ghost 现形=不滤则「提交审核」(r=2)与「暂存」(r=1 合成态)"
      f"两态假冲突实证·旧 tdae_dialog_qxcl.js :219-233 HQL 物理删=查不到不可能假拦)")

# ══ F6 tdae 处理台列表(337 DONE 面·回归钉) ══
f6h = rows_of(Q_TDAE, store="tb91Store_grid", atb910=G91C, atb911__in="11,12,13,14",
              atb912__nin="1,2", bae_void="0", page=1, pageSize=10)
f6v = rows_of(Q_TDAE, store="tb91Store_grid", atb910=G91C, atb911__in="11,12,13,14",
              atb912__nin="1,2", page=1, pageSize=10)
check("F6-tdae-done337", f6h == 0 and f6v == 1,
      f"带→{f6h}/不带→{f6v}(预期 0/1·337 EQ1 同形回归钉·load3 :636 固定参在位)")

# ══ NAT tdab 待审列表天然不可见不变式(视图无过滤·状态预滤承担) ══
natw = iq(Q_TDAB, store="v_ab01_tb90Store_1", aab001=str(AAB), atb90p="1", page=1, pageSize=10)
natw_keys = sorted(str(r.get("atb900")) for r in (natw.get("rows") or []))
natf = iq(Q_TDAB, store="v_ab01_tb90Store_1", aab001=str(AAB), atb90p="1", atb90r="3",
          page=1, pageSize=10)
natf_keys = sorted(str(r.get("atb900")) for r in (natf.get("rows") or []))
check("NAT-tdab-invariant", str(CT90) in natw_keys and str(G90) in natw_keys and str(T90) in natw_keys
      and natf_keys == [str(CT90)],
      f"宽腿(p=1 无 r 参)→{natw_keys}(3 行全现=v_ab01_tb90 视图本体无过滤=DDL 零边界如实)"
      f"·面真参(+r=3·approval.js :384 同参)→{natf_keys}(预期恰 [101]: void 行 r∈{{2,1}} 恒≠3"
      f"=状态预滤天然排除=TdaeCancelCases 唯一写入口不变式·注记不改)")

# ══ D1E 回显面维持可达申报腿(边界④·非缺陷) ══
de = iq(Q_DET, store="tb90Store_detail", atb900=G90, page=1, pageSize=10)
check("D1E-echo-declared", len(de.get("rows") or []) == 1,
      f"tb90Store_detail atb900={G90}→{len(de.get('rows') or [])} 行(预期 1=维持可达照申报"
      f"·主键直取回显面勿径改·单 339 边界④·裁定权指导方·正常流上遊列表已滤=不可达"
      f"·带陈旧键深链形变=新回行/旧空行如实记)")

# ══ AU audit 读面零留痕 ══
AU1 = {q: int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='interaction:{q}'")) for q in QREQS}
nz = {q: AU1[q] - AU0[q] for q in QREQS if AU1[q] != AU0[q]}
check("AU-audit-readzero", not nz,
      f"八 Q REQ action delta={json.dumps(nz) if nz else '全 0'}(预期全 0=查询腿不写账"
      f"·读面恒行·本 probe 零写面 POST=零 audit 消耗如实)")

# ══ SX 同步面口径 ══
try:
    st = get_json(f"{BASE}/sync/tables")
    items = st if isinstance(st, list) else st.get("specs", st.get("tables", []))
    names = {(t.get("table") or t.get("tableName") or t.get("name") or "").upper() for t in items}
    mem = {t: (t.upper() in names) for t in ["tb90", "tb91", "tb92"]}
    check("SX-sync-census", mem["tb90"] and mem["tb91"] and not mem["tb92"],
          f"/sync/tables 在册={json.dumps(mem)}(tb90/tb91 在·tb92 不在=337 同款如实)"
          f"·UPSERT 列清单=Oracle 列(无 bae_void→同步行标记不被复位)·delSql=dedupeKey 域限定")
except Exception as e:
    check("SX-sync-census", False, f"/sync/tables 读取失败 {str(e)[:80]}")

# ══ S9 终清+SWEEP+seq 账平 ══
for t, cond in [("tb93", f"atb930 BETWEEN {BLO} AND {BHI}"),
                ("tb92", f"atb920 BETWEEN {BLO} AND {BHI}"),
                ("tb91", f"atb910 BETWEEN {BLO} AND {BHI}"),
                ("tb90", f"atb900 BETWEEN {BLO} AND {BHI} OR aab001={AAB}"),
                ("ab01", f"aab001={AAB}")]:
    psql(f"DELETE FROM {t} WHERE {cond}")
sweep = {t: int(psql(c)) for t, c in band_sql.items()}
sweep["ab01"] = int(psql(f"SELECT count(*) FROM ab01 WHERE aab001={AAB}"))
SEQ1 = {s: int(psql(f"SELECT last_value FROM {s}") or 0) for s in SEQS}
delta = {s: SEQ1[s] - SEQ0[s] for s in SEQS}
snz = {s: d for s, d in delta.items() if d != 0}
check("S9-sweep", all(v == 0 for v in sweep.values()),
      f"SWEEP={json.dumps(sweep)}(带定界全零·用毕即清)·零真域写面声明: 本 probe 零 POST"
      f"·全部夹具=带 [{BLO},{BHI}] 显式键·jiaq/生产域零触碰·audit 行零新增(读面)")
check("S9-seq", not snz,
      f"seq 账平={json.dumps(snz) if snz else '十二序列全零'}(预期全零=夹具显式键零发号"
      f"+零 POST 零 audit)")

fails = [k for k, v in S.items() if not v]
print(f"\n== probe339 {len(S) - len(fails)}/{len(S)} " + ("ALL PASS" if not fails else f"FAIL={fails}"))
sys.exit(1 if fails else 0)
