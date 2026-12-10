# -*- coding: utf-8 -*-
"""probe337.py — 单337 池④波14 I085 P5 tdae 四弹窗取消提交腿批·T2 第一层(API 级)
(335 形制延续段·新形制第四波: 脚本居 scripts/ddcp337/·盘档落 work/ddcp337/)。

本批四腿=①qxcl Cancel REQ(tb90+tb91 双行逻辑删)②xqcl /proc PRC_取消协议续签
(0 命中→首移植·包体 :965-989 逐句逻辑删版)③bgcl Cancel REQ(tb90 恢复+tb92/tb91 逻辑删)
④zzcl Cancel REQ(tb90 八字段置 null+三标志+tb91 逻辑删)。
铁律8 列改造(回执 338 清单)=物理 DELETE→bae_void='1'(tb90/tb91/tb92·写面唯一入口
TdaeCancelCases); 等价面三断(单337 铁条)=查询不见/物理行 COUNT 不减/作废标记值域正确。

腿册:
  S0  四域带定界重入自清(900033700-900033999 显式键域)+夹具 9e8 显式键(零序列消耗)
      +ab01 夹具行+T0 census 先拍后插(323 课)+seq T0 快照
      ⭐净区三闸 tdae 适配(写面无月参→域键值级硬断言·334 追认形):
        闸1 夹具键常量全部落 900033700-900033999 带(代码级自证)
        闸2 每 POST body 域键∈夹具键字面集 否则 ABORT
        闸3 audit 上下文 aae011==900000931(interaction 通道 body 携带·AU 腿断言)
  W1  cancelQxcl: POST REQ-tdae_dialog_qxcl-tb90Store-Cancel →tb90Voided=1+tb91Voided=1
      +atb90r 不动(qxcl 旧 :351-352 只删行不动协议行状态)+COUNT 不减
  W2  cancelRenewProc: POST /proc/PKG_人才派遣.PRC_取消协议续签 →appCode=1 四步值级:
      续签新行 bae_void='1'(:974)+tb93 回迁旧协议(:976)+旧协议 atb90r='3'/atb90p='1'/
      aae100='1'(:978-980)+tb91 bae_void='1'(:982)
  W2N NDF 负支 atb910=899999999(带外)→appCode=-1 errMsg「未获取到审核信息」verbatim
      (包体 :984-987)+夹具域零写
  W3  cancelBgcl: POST REQ-tdae_dialog_bgcl-tb90Store-Cancel →tb90Restored=1(atb90r='3'
      +bae_void='0' 恢复腿不 void 协议行)+tb92Voided=1(atb920 键=旧 tb92Store 装载域
      atb920:atb91z)+tb91Voided=1(旧 bgcl :180-199·注释误书「取消新签」如实登记)
  W4  cancelZzcl: POST REQ-tdae_dialog_zzcl-tb90Store-Cancel →tb90 八字段全 NULL+
      atb90r='3'+aae100='1'+atb90p='1'(旧 zzcl :81-91 逐字)+tb91Voided=1
  EQ1 等价面断一(查询不见): 主网格 Q 通路 REQ-tdae_cont-tb91Store-Q 逐行对:
      带 bae_void=0→0 行(不见)/不带→1 行(物理仍在·可见性由过滤承担=旧物理删等价)
  EQ2 等价面断二(COUNT 不减): 夹具带四表行数 前==后(物理行零减少)
  EQ3 等价面断三(值域正确): 夹具行 bae_void∈('0','1')+control 行='0'+5 void 行='1'
  VW  视图防御面: v_tc90_tb91 行数==97964(DDL 后 no-op 基线·夹具 11-14 行本不在视图
      员工族 20/23/27+21/25/26 三支=行集恒)
  D1  直连面申报腿(挂账如实申报非缺陷): 弹窗 Q 通路 tb90Store atb900 直查→void 行仍在
      (物理表面无过滤·网格行不可达=等价; 直连键可达=TB90/直连 ghost 挂列改造清单后续波次)
  AU  audit 留痕: proc delta=+2(W2+W2N)+interaction 三 Cancel 码各 +1·user=900000931
      (闸3)+detail 含 atb910 键+target NULL(body 无 atc900/aae002·如实申报)
  SX  同步面口径: /sync/tables 静态 21 specs tb90/tb91 在册 tb92 不在(in-process 面)+
      UPSERT 列清单=Oracle 列(无 bae_void→同步行标记不被复位·OracleSyncJob.kt :432-435/
      :512-514 实锚)+delSql=dedupeKey 域限定 :435-436(如实申报)
  S9  终清+SWEEP 全零(带定界)+零真域写面声明+audit 行留痕不清场+seq 账平
      (audit+5 余十一零·夹具 9e8 显式键零发号)
运行: python3 scripts/ddcp337/probe337.py (自仓根可复跑·stdout-only, 盘档由落盘脚本另录)
"""
import json, pathlib, subprocess, sys, urllib.parse, urllib.request

OUT = pathlib.Path("/home/ubuntu/github/rainbow-rcpq/work/ddcp337")
BASE = "http://localhost:8080"
FX = "900000931"          # 夹具经办 aae011(=闸3 字面)
AAB = 900033799           # ab01 夹具单位
QX90, XQ90N, XQ90O, BG90, ZZ90, CT90 = (900033701, 900033702, 900033703,
                                        900033704, 900033705, 900033706)
QX91, XQ91, BG91, ZZ91 = 900033711, 900033712, 900033713, 900033714
BG92, TB930 = 900033721, 900033731
BLO, BHI = 900033700, 900033999     # 显式键域带(清场/夹具唯一定界·严禁业务值匹配)
GRID_Q = "REQ-tdae_cont-tb91Store-Q"
CANCEL = {11: "REQ-tdae_dialog_qxcl-tb90Store-Cancel",
          13: "REQ-tdae_dialog_bgcl-tb90Store-Cancel",
          14: "REQ-tdae_dialog_zzcl-tb90Store-Cancel"}
PROC = "PKG_人才派遣.PRC_取消协议续签"
QX_Q = "REQ-tdae_dialog_qxcl-tb90Store-Q"
VIEW_BASE = 97964        # 337 视图重建后 no-op 基线(337_view_rebuild.sql 落地实拍)

S, CAP = {}, {}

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

# ══ S0 重入自清+夹具+基线(带定界·T0 先拍后插=323 课) ══
FIX_TABLES = ["tb90", "tb91", "tb92", "tb93"]
band_sql = {t: f"SELECT count(*) FROM {t} WHERE " + {
    "tb90": f"atb900 BETWEEN {BLO} AND {BHI}", "tb91": f"atb910 BETWEEN {BLO} AND {BHI}",
    "tb92": f"atb920 BETWEEN {BLO} AND {BHI}", "tb93": f"atb930 BETWEEN {BLO} AND {BHI}"}[t]
    for t in FIX_TABLES}
for t, cond in [("tb93", f"atb930 BETWEEN {BLO} AND {BHI}"),
                ("tb92", f"atb920 BETWEEN {BLO} AND {BHI}"),
                ("tb91", f"atb910 BETWEEN {BLO} AND {BHI}"),
                ("tb90", f"atb900 BETWEEN {BLO} AND {BHI} OR aab001={AAB}"),
                ("ab01", f"aab001={AAB}")]:
    psql(f"DELETE FROM {t} WHERE {cond}")
T0 = {t: psql(cond) for t, cond in band_sql.items()}
AU0 = {"proc": int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='proc:{PROC}'")),
       "int": {c: int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='interaction:{c}'"))
               for c in CANCEL.values()},
       "det": int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='interaction:{CANCEL[11]}' "
                       f"AND detail LIKE '%{QX91}%'")),
       "tgt": int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='interaction:{CANCEL[11]}' "
                       f"AND target IS NULL"))}
# 闸1(代码级): 夹具键全部落带
keys_all = [QX90, XQ90N, XQ90O, BG90, ZZ90, CT90, QX91, XQ91, BG91, ZZ91, BG92, TB930, AAB]
gate1 = all(BLO <= k <= BHI for k in keys_all)
ok_ins = all(not psql(sql).startswith("PGERR") for sql in [
    f"INSERT INTO ab01 (aab001, aab004, bae011) VALUES ({AAB}, '夹具单位甲337', '{FX}')",
    # qxcl 腿: 新签协议行+审核单(11/4)
    f"INSERT INTO tb90 (atb900, aab001, aab004, atb90r, aae100, atb90p) VALUES ({QX90}, {AAB}, '夹具单位甲337', '2', '1', '0')",
    f"INSERT INTO tb91 (atb910, atb911, atb912, atb91z, atb900, aae011) VALUES ({QX91}, '11', '4', {QX90}, {XQ90O}, '{FX}')",
    # xqcl 腿: 续签新协议行+旧协议行(5/0/0 待复活态)+审核单(12/4·atb91z=新 atb900=旧)+结算单元挂新行
    f"INSERT INTO tb90 (atb900, aab001, aab004, atb90r, aae100, atb90p) VALUES ({XQ90N}, {AAB}, '夹具单位甲337', '2', '1', '0')",
    f"INSERT INTO tb90 (atb900, aab001, aab004, atb90r, aae100, atb90p) VALUES ({XQ90O}, {AAB}, '夹具单位甲337', '5', '0', '0')",
    f"INSERT INTO tb91 (atb910, atb911, atb912, atb91z, atb900, aae011) VALUES ({XQ91}, '12', '4', {XQ90N}, {XQ90O}, '{FX}')",
    f"INSERT INTO tb93 (atb930, atb900, aab001, atb931) VALUES ({TB930}, {XQ90N}, {AAB}, '夹具结算单元337')",
    # bgcl 腿: 协议行(4=变更中态)+审核单(13/4·atb91z=tb92 键=旧装载域)+变更行
    f"INSERT INTO tb90 (atb900, aab001, aab004, atb90r, aae100, atb90p) VALUES ({BG90}, {AAB}, '夹具单位甲337', '4', '1', '0')",
    f"INSERT INTO tb91 (atb910, atb911, atb912, atb91z, atb900, aae011) VALUES ({BG91}, '13', '4', {BG92}, {BG90}, '{FX}')",
    f"INSERT INTO tb92 (atb920, atb900, atb910) VALUES ({BG92}, {BG90}, {BG91})",
    # zzcl 腿: 协议行(终止待审态·八字段满值)+审核单(14/4)
    f"INSERT INTO tb90 (atb900, aab001, aab004, atb90r, aae100, atb90p, atb90u, atb90v, "
    f"bae011, bae017, bae019, bae020, bae022, bae036) VALUES "
    f"({ZZ90}, {AAB}, '夹具单位甲337', '5', '0', '0', '2026-12-31', '夹具终止原因337', "
    f"'{FX}', '4101', '吉林省彩虹人才开发咨询服务有限公司', '410100000000', '1', now())",
    f"INSERT INTO tb91 (atb910, atb911, atb912, atb91z, atb900, aae011) VALUES ({ZZ91}, '14', '4', {ZZ90}, {ZZ90}, '{FX}')",
    # control 行(只插不动·默认 '0' 值域对照)
    f"INSERT INTO tb90 (atb900, aab001, aab004, atb90r) VALUES ({CT90}, {AAB}, '夹具单位甲337', '3')",
])
SEQS = ["seq_tb91_atb910", "seq_tc90_list_ikey", "seq_tc90_atc900", "seq_tc93_atc930",
        "seq_tb99_atb990", "wb_audit_log_id_seq", "seq_tb96_atb960", "seq_tb97_atb970",
        "seq_tb9a_atb9a0", "seq_aa04_aaa040", "seq_sys_baz001", "seq_sys_baz002"]
SEQ0 = {s: int(psql(f"SELECT last_value FROM {s}") or 0) for s in SEQS}
C0 = {t: int(psql(cond)) for t, cond in band_sql.items()}
check("S0-base", ok_ins and gate1 and C0 == {"tb90": 6, "tb91": 4, "tb92": 1, "tb93": 1},
      f"夹具带={json.dumps(C0)}(预期 tb90=6[701-706]/tb91=4/tb92=1/tb93=1)·ins_ok={ok_ins}"
      f"·闸1 键全落带={gate1}·T0={json.dumps(T0)}·audit_pre proc={AU0['proc']}·带=[{BLO},{BHI}]")
if not (ok_ins and gate1 and C0 == {"tb90": 6, "tb91": 4, "tb92": 1, "tb93": 1}):
    print("ABORT: S0 夹具带不齐(fail-fast·不进写面)"); sys.exit(1)

# ══ W1 cancelQxcl(闸2: body 域键∈夹具字面集 否则 ABORT) ══
B1 = {"atb900": QX90, "atb910": QX91, "aae011": FX}
if not all(v in keys_all for v in (B1["atb900"], B1["atb910"])):
    print("ABORT: 闸2 W1 域键越带"); sys.exit(1)
r1 = post_json(f"{BASE}/interaction/{CANCEL[11]}", B1)
c1 = r1.get("cancelled") or {}
w90 = psql(f"SELECT atb90r||'|'||bae_void FROM tb90 WHERE atb900={QX90}")
w91 = psql(f"SELECT atb911||'|'||bae_void FROM tb91 WHERE atb910={QX91}")
check("W1-cancelQxcl", str(r1.get("cancelled")) is not None and c1.get("tb90Voided") == 1
      and c1.get("tb91Voided") == 1 and w90 == "2|1" and w91 == "11|1",
      f"cancelled={json.dumps(c1)}·tb90[{QX90}]=atb90r|void={w90}(预期 2|1=行删态等价·atb90r 不动"
      f"=旧 :351-352 只删行)·tb91[{QX91}]={w91}(预期 11|1)")

# ══ W2 cancelRenewProc(xqcl·0 命中→首移植) ══
if XQ91 not in keys_all:
    print("ABORT: 闸2 W2 域键越带"); sys.exit(1)
r2 = post_json(f"{BASE}/proc/{urllib.parse.quote(PROC)}", {"atb910": XQ91})
n902 = psql(f"SELECT bae_void FROM tb90 WHERE atb900={XQ90N}")
n930 = psql(f"SELECT atb900 FROM tb93 WHERE atb930={TB930}")
n903 = psql(f"SELECT atb90r||'|'||atb90p||'|'||aae100||'|'||bae_void FROM tb90 WHERE atb900={XQ90O}")
n912 = psql(f"SELECT bae_void FROM tb91 WHERE atb910={XQ91}")
check("W2-cancelRenewProc", str(r2.get("appCode")) == "1" and n902 == "1" and n930 == str(XQ90O)
      and n903 == "3|1|1|0" and n912 == "1"
      and str(r2.get("voidedRenewTb90")) == "1" and str(r2.get("movedTb93")) == "1"
      and str(r2.get("restoredOldTb90")) == "1" and str(r2.get("voidedTb91")) == "1",
      f"appCode={r2.get('appCode')}·四步: 续签新行[{XQ90N}]void={n902}(预期 1=:974)·"
      f"tb93[{TB930}]回迁 atb900={n930}(预期 {XQ90O}=:976)·旧协议[{XQ90O}]r|p|a100|void={n903}"
      f"(预期 3|1|1|0=:978-980 恢复+不 void)·tb91[{XQ91}]void={n912}(预期 1=:982)")

# ══ W2N NDF 负支(带外键·零写) ══
r2n = post_json(f"{BASE}/proc/{urllib.parse.quote(PROC)}", {"atb910": 899999999})
band_after_neg = {t: int(psql(cond)) for t, cond in band_sql.items()}
check("W2N-ndf-neg", str(r2n.get("appCode")) == "-1" and r2n.get("errMsg") == "未获取到审核信息"
      and band_after_neg == C0,
      f"appCode={r2n.get('appCode')}·errMsg={r2n.get('errMsg')!r}(包体 :984-987 verbatim)"
      f"·夹具带={json.dumps(band_after_neg)}(零写)")

# ══ W3 cancelBgcl ══
B3 = {"atb900": BG90, "atb910": BG91, "atb920": BG92, "aae011": FX}
if not all(v in keys_all for v in (B3["atb900"], B3["atb910"], B3["atb920"])):
    print("ABORT: 闸2 W3 域键越带"); sys.exit(1)
r3 = post_json(f"{BASE}/interaction/{CANCEL[13]}", B3)
c3 = r3.get("cancelled") or {}
b90 = psql(f"SELECT atb90r||'|'||bae_void FROM tb90 WHERE atb900={BG90}")
b92 = psql(f"SELECT bae_void FROM tb92 WHERE atb920={BG92}")
b91 = psql(f"SELECT bae_void FROM tb91 WHERE atb910={BG91}")
check("W3-cancelBgcl", c3.get("tb90Restored") == 1 and c3.get("tb92Voided") == 1
      and c3.get("tb91Voided") == 1 and b90 == "3|0" and b92 == "1" and b91 == "1",
      f"cancelled={json.dumps(c3)}·tb90[{BG90}]=r|void={b90}(预期 3|0=恢复腿 atb90r='3' 且协议行不 void"
      f"=旧 :185)·tb92[{BG92}]void={b92}(atb920 键=旧 tb92Store 装载域 atb920:atb91z)·tb91[{BG91}]void={b91}")

# ══ W4 cancelZzcl ══
B4 = {"atb900": ZZ90, "atb910": ZZ91, "aae011": FX}
if not all(v in keys_all for v in (B4["atb900"], B4["atb910"])):
    print("ABORT: 闸2 W4 域键越带"); sys.exit(1)
r4 = post_json(f"{BASE}/interaction/{CANCEL[14]}", B4)
c4 = r4.get("cancelled") or {}
z90 = psql(f"SELECT (atb90u IS NULL)::int||'|'||(atb90v IS NULL)::int||'|'||(bae011 IS NULL)::int"
           f"||'|'||(bae017 IS NULL)::int||'|'||(bae019 IS NULL)::int||'|'||(bae020 IS NULL)::int"
           f"||'|'||(bae022 IS NULL)::int||'|'||(bae036 IS NULL)::int||'|'||atb90r||'|'||aae100"
           f"||'|'||atb90p||'|'||bae_void FROM tb90 WHERE atb900={ZZ90}")
z91 = psql(f"SELECT bae_void FROM tb91 WHERE atb910={ZZ91}")
check("W4-cancelZzcl", c4.get("tb90Restored") == 1 and c4.get("tb91Voided") == 1
      and z90 == "1|1|1|1|1|1|1|1|3|1|1|0" and z91 == "1",
      f"cancelled={json.dumps(c4)}·tb90[{ZZ90}]八字段全 NULL|恢复三标志|void={z90}"
      f"(预期 11111111|3|1|1|0=旧 zzcl :81-91 逐字·协议行不 void)·tb91[{ZZ91}]void={z91}")

# ══ EQ1 等价面断一: 主网格 Q 通路 逐行对(带/不带 bae_void) ══
def grid_q(extra):
    q = urllib.parse.urlencode(dict(
        store="tb91Store_grid", page="1", pageSize="10",
        atb911__in="11,12,13,14", atb912__nin="1,2", **extra))
    return get_json(f"{BASE}/interaction/{GRID_Q}?{q}")
eq1_ok, eq1_det = True, []
for a91 in (QX91, XQ91, BG91, ZZ91):
    hid = grid_q({"bae_void": "0", "atb910": str(a91)})
    vis = grid_q({"atb910": str(a91)})
    ok = len(hid.get("rows") or []) == 0 and len(vis.get("rows") or []) == 1
    eq1_ok = eq1_ok and ok
    eq1_det.append(f"{a91}:带过滤={len(hid.get('rows') or [])}行/无过滤={len(vis.get('rows') or [])}行")
check("EQ1-query-invisible", eq1_ok,
      f"主网格 Q 逐行对: {' · '.join(eq1_det)}(预期各 带过滤0/无过滤1=查询不见+物理仍在"
      f"=可见性由 bae_void='0' 固定过滤承担=旧物理删等价·audit.js load3 :636 同参)")

# ══ EQ2+EQ3 等价面断二/三 ══
C1 = {t: int(psql(cond)) for t, cond in band_sql.items()}
ct = psql(f"SELECT bae_void FROM tb90 WHERE atb900={CT90}")
dom = (psql(f"SELECT count(*) FROM tb90 WHERE atb900 BETWEEN {BLO} AND {BHI} AND bae_void NOT IN ('0','1')")
       + "|" + psql(f"SELECT count(*) FROM tb91 WHERE atb910 BETWEEN {BLO} AND {BHI} AND bae_void NOT IN ('0','1')")
       + "|" + psql(f"SELECT count(*) FROM tb92 WHERE atb920 BETWEEN {BLO} AND {BHI} AND bae_void NOT IN ('0','1')"))
voided = (psql(f"SELECT count(*) FROM tb90 WHERE atb900 IN ({QX90},{XQ90N}) AND bae_void='1'")
          + "|" + psql(f"SELECT count(*) FROM tb91 WHERE atb910 IN ({QX91},{XQ91},{BG91},{ZZ91}) AND bae_void='1'")
          + "|" + psql(f"SELECT count(*) FROM tb92 WHERE atb920={BG92} AND bae_void='1'"))
check("EQ2-count-unchanged", C1 == C0,
      f"夹具带 前={json.dumps(C0)} 后={json.dumps(C1)}(物理行 COUNT 不减=逻辑删铁条)")
check("EQ3-value-domain", ct == "0" and dom == "0|0|0" and voided == "2|4|1",
      f"control[{CT90}]void={ct}(预期 0=默认值)·带外值域违例={dom}(预期 0|0|0)"
      f"·void 行计 tb90=2/tb91=4/tb92=1={voided}(预期 2|4|1=值域正确)")

# ══ VW 视图防御面 ══
vc = psql("SELECT count(*) FROM v_tc90_tb91")
vfix = psql(f"SELECT count(*) FROM v_tc90_tb91 WHERE atb910 IN ({QX91},{XQ91},{BG91},{ZZ91})")
check("VW-view-noop", vc == str(VIEW_BASE) and vfix == "0",
      f"v_tc90_tb91 行数={vc}(预期 {VIEW_BASE}=DDL 后 no-op 基线)·夹具 4 行在视图={vfix}"
      f"(预期 0=11-14 协议族本不在员工族三支 20/23/27+21/25/26·视图行集恒)")

# ══ D1 直连面申报腿(挂账如实申报·非缺陷) ══
dq = get_json(f"{BASE}/interaction/{QX_Q}?store=tb90Store&atb900={QX90}&page=1&pageSize=10")
check("D1-dialog-face-declared", len(dq.get("rows") or []) == 1,
      f"弹窗直连 Q(tb90Store atb900={QX90})→{len(dq.get('rows') or [])} 行(预期 1=void 行物理仍在"
      f"·弹窗面无 bae_void 过滤)——如实申报: 网格行不可达=旧物理删等价成立; 直连键可达面(弹窗 Q/"
      f"协议管理族 TB90 查询面 ghost)=列改造清单未完成项挂账后续波次(回执 338 申报)")

# ══ AU audit 留痕(闸3+detail+target 申报) ══
AU1 = {"proc": int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='proc:{PROC}'")),
       "int": {c: int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='interaction:{c}'"))
               for c in CANCEL.values()}}
users = psql(f"SELECT count(DISTINCT aae011) FROM wb_audit_log WHERE action IN "
             f"('interaction:{CANCEL[11]}','interaction:{CANCEL[13]}','interaction:{CANCEL[14]}') "
             f"AND aae011='{FX}'")
det91 = int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='interaction:{CANCEL[11]}' "
                 f"AND detail LIKE '%{QX91}%'"))
tgt = int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='interaction:{CANCEL[11]}' AND target IS NULL"))
check("AU-audit", AU1["proc"] - AU0["proc"] == 2 and all(AU1["int"][c] - AU0["int"][c] == 1 for c in CANCEL.values())
      and users == "1" and det91 - AU0["det"] == 1 and tgt - AU0["tgt"] == 1,
      f"proc delta={AU1['proc']-AU0['proc']}(预期 +2=W2+W2N)·interaction 三码各 +1="
      f"{ {c: AU1['int'][c]-AU0['int'][c] for c in CANCEL.values()} }·闸3 上下文 aae011={FX} 三行在册={users}"
      f"·detail 含 atb910 键 delta={det91-AU0['det']}(Jackson 无空格形·delta 制=留痕不清场冒烟先例行不污染)"
      f"·target NULL delta={tgt-AU0['tgt']}(body 无 atc900/aae002→target=null detail 前段含键可溯=如实申报)")

# ══ SX 同步面口径 ══
try:
    st = get_json(f"{BASE}/sync/tables")
    items = st if isinstance(st, list) else st.get("specs", st.get("tables", []))
    names = {(t.get("table") or t.get("tableName") or t.get("name") or "").upper() for t in items}
    mem = {t: (t.upper() in names) for t in ["tb90", "tb91", "tb92", "tb93"]}
    check("SX-sync-census", mem["tb90"] and mem["tb91"] and not mem["tb92"],
          f"/sync/tables 静态 specs 在册={json.dumps(mem)}(tb90/tb91 在·tb92 不在 in-process 面)"
          f"——同步面口径如实申报: UPSERT 列清单=Oracle 列(无 bae_void→同步行标记不被复位"
          f"·OracleSyncJob.kt :432-435/:512-514 实锚)·delSql=dedupeKey 域限定 :435-436 非全表重灌"
          f"·全量自动发现 ~172 表(sync_daily.sh 外挂面)含 tb92 同法不涉 bae_void")
except Exception as e:
    check("SX-sync-census", False, f"/sync/tables 读取失败 {str(e)[:80]}")

# ══ S9 终清+SWEEP+seq 账平 ══
for t, cond in [("tb93", f"atb930 BETWEEN {BLO} AND {BHI}"),
                ("tb92", f"atb920 BETWEEN {BLO} AND {BHI}"),
                ("tb91", f"atb910 BETWEEN {BLO} AND {BHI}"),
                ("tb90", f"atb900 BETWEEN {BLO} AND {BHI} OR aab001={AAB}"),
                ("ab01", f"aab001={AAB}")]:
    psql(f"DELETE FROM {t} WHERE {cond}")
sweep = {t: int(psql(cond)) for t, cond in band_sql.items()}
sweep["ab01"] = int(psql(f"SELECT count(*) FROM ab01 WHERE aab001={AAB}"))
AUD_LEFT = (int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='proc:{PROC}'"))
            + sum(int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='interaction:{c}'"))
                  for c in CANCEL.values()))
SEQ1 = {s: int(psql(f"SELECT last_value FROM {s}") or 0) for s in SEQS}
delta = {s: SEQ1[s] - SEQ0[s] for s in SEQS}
nz = {s: d for s, d in delta.items() if d != 0}
check("S9-sweep", all(v == 0 for v in sweep.values()),
      f"SWEEP={json.dumps(sweep)}(带定界全零·用毕即清)·零真域写面声明: 本 probe 全部写面=夹具带"
      f"9e8 显式键域·jiaq/生产域零触碰·audit 行留痕不清场(在册 {AUD_LEFT} 行=累计恒行)")
check("S9-seq", nz == {"wb_audit_log_id_seq": 5},
      f"seq 账平={json.dumps(nz)}(预期 audit+5=proc 2+interaction 3·余十一零·夹具 9e8 显式键零发号)")

fails = [k for k, v in S.items() if not v]
print(f"\n== probe337 {len(S) - len(fails)}/{len(S)} " + ("ALL PASS" if not fails else f"FAIL={fails}"))
sys.exit(1 if fails else 0)
