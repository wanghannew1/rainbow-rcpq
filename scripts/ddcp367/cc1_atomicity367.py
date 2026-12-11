# -*- coding: utf-8 -*-
"""cc1_atomicity367 — CC-1 单事务收口原子性探针(367 批·probe347 337/345 形制):
  四收口链各一证据腿, 注入点全部在链首写点(DELETE)之后, 断言=中途失败全回滚(修复目的本体):
  L1 PRC_工资花名册(roster): 夹具 tc90.atb900 NULL → 循环 insertRow 触 tc93.atb900 NOT NULL
     (非 DUP→SettleRet) 于 DELETE tc93 之后 → 预置 tc93 行须存活;
  L2 PRC_保险补退明细(detail): 夹具 tc90(aac008 含'27', aaa203 NULL, atc90p='1', aaa208>=水位)
     → sheBao '14' 农民工支 ksny==null 抛错于 DELETE tc07 之后 → 预置 tc07 行须存活;
  L3 PRC_保险补收基数(shouUnit): 跨段确定性中途失败 — 医保段(unit A 有 tb93 → tc08 入账)
     先于公积金段(unit B 无 tb93 → 「查询结算单位名称出错」) → row1 的 tc08 须被回滚清零
     (无 ORDER BY 行序不定之 273 课 → 用段序取代行序);
  L4 PRC_保险上月补退明细(lastDetail): aaa208==上月 ∧ a201<a203<tAae002 ∧ a203>上月
     → jsny==null 抛错于 DELETE tc07 之后 → 预置 tc07 行须存活。
  判别力: 无 tx 时 DELETE/INSERT 逐语句自动提交 → 预置行消失/部分行残留 → 断言 FAIL
  (修复前基线即此形态); 有 tx(REQUIRES_NEW audit 不受影响, 2026-11-20 预见注释)断言 PASS。
  三闸(347 追认形): 闸1 写面键全∈夹具显式键域 1073670000-1073670999(发号域>1e7 恒行);
  闸2 POST body 域键∈夹具字面; 闸3 audit 留痕 aae011=P367CC1T(夹具经办)。
  谱系: 五序列 S0 snap+逐腿 snap 段级分记(L1 seq_tc93_atc930+1/L3 tc08+baz001+baz002 各+1/
  L2·L4 零消耗·明示声明)+audit 每腿+1(REQUIRES_NEW 回滚不吞, 留痕不清场)。
  修复前基线(app55 无注解 jar)预期 ROLLBACK 0/4 FAIL; 修复后(app56)预期 4/4 PASS+双跑逐行等。
"""
import json
import os
import subprocess
import datetime
import urllib.parse
import urllib.request
import sys

# 凭据 env 必取形(单371 T6 勘误A整改·无默认·缺失即 SystemExit·恒行4 凭据零字面量)
PGPASSWORD = os.environ.get("PGPASSWORD")
if not PGPASSWORD:
    raise SystemExit("PGPASSWORD 未设(env 必取形·勘误A整改)")

BASE = "http://localhost:8080"
PG = ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-t", "-A"]
OPR = "P367CC1T"                      # 夹具经办人(sys_org_user_unit, 全可空表→两列轻夹具)
TAG93 = "P36"                         # roster atc937 夹具标签(列 varchar(3)·首跑废跑课: 超长标签 P367CC1TAG PGERR)
# ── 夹具显式键域 1073670000-1073670999(发号域>1e7·现有序列最高 5.0e8, 域隔离) ──
U_R, A_R, C_R, T_R = 1073670010, 1073670020, 1073670030, 1073670210   # roster: tb93.atb930/ab01.aab001/tc90.atc900/tb90·tb93.atb900
R93 = 1073670220                                                      # roster tc93 预置 atc930
U_D, A_D, C_D, P_D, S_D = 1073670050, 1073670060, 1073670040, 1073670170, 1073670070  # detail
A_U, C_U1, UA_U, C_U2, UB_U = 1073670080, 1073670090, 1073670100, 1073670110, 1073670120  # shouUnit
T_U1, T_U2 = 1073670224, 1073670225                                   # shouUnit tc90.atb900
C_L, U_L, A_L, P_L, S_L = 1073670130, 1073670140, 1073670180, 1073670160, 1073670150  # lastDetail
LO, HI = 1073670000, 1073670999
M_R, M_D, M_U, M_L = "229912", "229911", "229910", "230001"           # 四腿隔离月(远未来·生产零行)
SEQS = ["seq_tc93_atc930", "seq_tc07_atc070", "seq_tc08_atc080", "seq_sys_baz001", "seq_sys_baz002"]
FAILS = []

def psql(*stmts):
    r = subprocess.run(PG + ["-v", "ON_ERROR_STOP=1"] + sum([["-c", s] for s in stmts], []),
                       capture_output=True, text=True, env={"PGPASSWORD": PGPASSWORD, "PATH": "/usr/bin:/bin"})
    if r.returncode != 0:
        raise SystemExit(f"PGERR(基础设施错·fail-fast): {r.stderr.strip()[:300]}")
    return r.stdout.strip()

def post(path, body, timeout=120):
    req = urllib.request.Request(BASE + path, method="POST",
        data=json.dumps(body).encode("utf-8"), headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode("utf-8", "replace") or "{}")

def seq_of(name):
    row = psql(f"SELECT last_value, is_called FROM {name}").split("|")
    return int(row[0]) + (1 if row[1] == "t" else 0)

def cnt(sql):
    return int(psql(sql))

def chk(tag, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {tag}" + (f" :: {detail}" if detail else ""))
    if not ok:
        FAILS.append(tag)
    return bool(ok)

N = [0]
def sec(t):
    N[0] += 1
    print(f"\n──── {N[0]:02d} {t} ────")

print(f"cc1_atomicity367 run @ {datetime.datetime.now():%Y-%m-%d %T} (app=8080)")

# ── S0 批始: seq snap + 重入自清 + 夹具 + 基线 ──
sec("S0 批始 seq snap + 重入自清 + 夹具装载")
S0 = {s: seq_of(s) for s in SEQS}
print(f"S0 seq snap: {S0}")
AU0 = int(psql("SELECT COALESCE(max(id),0) FROM wb_audit_log") or 0)
print(f"S0 audit 基线 id>={AU0}")
c = psql(
    f"DELETE FROM tc93 WHERE atc937='{TAG93}' OR (atc930 BETWEEN {LO} AND {HI})",
    f"DELETE FROM tc07 WHERE (atc900 BETWEEN {LO} AND {HI}) OR (atc070 BETWEEN {LO} AND {HI})",
    f"DELETE FROM tc08 WHERE atc900 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tc90 WHERE (atc900 BETWEEN {LO} AND {HI}) OR (aab001 BETWEEN {LO} AND {HI})",
    f"DELETE FROM tb93 WHERE atb930 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tb90 WHERE aab001 BETWEEN {LO} AND {HI} OR atb900 BETWEEN {LO} AND {HI}",
    f"DELETE FROM ab01 WHERE aab001 BETWEEN {LO} AND {HI}",
    f"DELETE FROM sys_org_user_unit WHERE aae011='{OPR}'")
print(f"S0 重入自清: {c.splitlines()}")
c = psql(
    f"INSERT INTO sys_org_user_unit (aae011, aae017) VALUES ('{OPR}','夹具367原子性探针')",
    f"INSERT INTO ab01 (aab001, aab004) VALUES ({A_R},'夹具单位R'),({A_D},'夹具单位D'),({A_U},'夹具单位U'),({A_L},'夹具单位L')",
    f"INSERT INTO tb90 (atb900, aab001, bae_void, atb90ac) VALUES ({T_R},{A_R},'0','01')",
    f"INSERT INTO tb93 (atb930, atb900, aab001, atb931) VALUES "
    f"({U_R},{T_R},{A_R},'夹具结算单元R'),({U_D},1073670221,{A_D},'夹具D'),"
    f"({UA_U},1073670222,{A_U},'夹具单元A'),({U_L},1073670223,{A_L},'夹具L')",
    # roster 夹具 tc90: atb900 刻意缺省=NULL(注入点 L1)
    f"INSERT INTO tc90 (atc900, atb930, aab001, aac001, atb90r, aae002, atc90c) VALUES "
    f"({C_R},{U_R},{A_R},1073670230,'3','{M_R}','2299-12-01')",
    # detail 夹具 tc90: aac008 含'27'+aaa203 NULL(atc90p='1'+aaa208>=水位 → sheBao '14' 支 ksny==null)
    f"INSERT INTO tc90 (atc900, atb930, aab001, aac001, atb90r, aae002, atc90p, aaa208, aac008, aae003) VALUES "
    f"({C_D},{U_D},{A_D},{P_D},'3','{M_D}','1','229912','27','{M_D}')",
    # shouUnit 夹具 tc90×2: 医保段(unit A·aaa110 3-2位='99'+aaa601)+公积金段(unit B·aaa407+aaa501+aaa201)
    f"INSERT INTO tc90 (atc900, atb930, aab001, aac001, atb900, aac003, aac002, aae011, aaa402, aaa601, atc90pa, aaa110, aaa302, aae002, atb90r) VALUES "
    f"({C_U1},{UA_U},{A_U},1073670190,{T_U1},'夹具U1','236719001001001U1','{OPR}','1','229809',NULL,'219900000000',100,'{M_U}','3')",
    f"INSERT INTO tc90 (atc900, atb930, aab001, aac001, atb900, aac003, aac002, aae011, aaa407, aaa501, aaa201, atc90w, aae002, atb90r) VALUES "
    f"({C_U2},{UB_U},{A_U},1073670200,{T_U2},'夹具U2','236719001001001U2','{OPR}','1','229809','229809',NULL,'{M_U}','3')",
    # lastDetail 夹具 tc90: aaa208==上月(229912) ∧ a201(229901)<a203(230001)<tAae002(230006) ∧ a203>上月 → jsny==null
    f"INSERT INTO tc90 (atc900, atb930, aab001, aac001, aac003, aac002, aae002, atc90p, aaa208, aaa201, aaa203, atb90r) VALUES "
    f"({C_L},{U_L},{A_L},{P_L},'夹具367L','236719001001001L','230006','1','229912','229901','230001','3')",
    # 两预置行(DELETE 域内·回滚存活断言的判别物)
    f"INSERT INTO tc93 (atc930, atc900, atb900, atc931, atc937, atb930, aae214) VALUES "
    f"({R93},1073670231,1073670232,'{M_R}','{TAG93}',{U_R},'0')",
    f"INSERT INTO tc07 (atc070, atc900, atb930, aac001, aae002, atc07z, datasource) VALUES "
    f"({S_D},{C_D},{U_D},{P_D},'{M_D}','0','30'),({S_L},{C_L},{U_L},{P_L},'{M_L}','0','30')")
print(f"S0 夹具装载: {len(c.splitlines())} 行")
# 闸1 基线: 夹具域零残留生产行
chk("G1 夹具域基线 tc93=1(tc07=2)", cnt(f"SELECT count(*) FROM tc93 WHERE atc937='{TAG93}'") == 1
    and cnt(f"SELECT count(*) FROM tc07 WHERE atc900 BETWEEN {LO} AND {HI}") == 2)

def proc(name, body):
    return post("/proc/" + urllib.parse.quote(name), body)

def leg_snap(tag):
    d = {s: seq_of(s) for s in SEQS}
    print(f"[SNAP] {tag}: " + " ".join(f"{s.split('_',1)[1]}={d[s]-S0[s]:+d}" for s in SEQS))
    return d

# ── L1 roster: PRC_工资花名册 ──
sec("L1 roster 夹具: tc90.atb900 NULL → insertRow 触 tc93.atb900 NOT NULL(DELETE tc93 之后)")
au = int(psql("SELECT COALESCE(max(id),0) FROM wb_audit_log"))
leg_snap("L1 前")
st, r = proc("PKG_工资发放.PRC_工资花名册",
             {"atb930": str(U_R), "atc931": M_R, "atc937": TAG93, "aae011": OPR})
print(f"L1 resp: {st} {json.dumps(r, ensure_ascii=False)[:200]}")
chk("A1a appCode=-1", st == 200 and r.get("appCode") == -1, str(r.get("appCode")))
chk("A1b errMsg 保存导出工资信息出错", "保存导出工资信息出错" in str(r.get("errMsg") or ""),
    str(r.get("errMsg"))[:120])
n_c = cnt(f"SELECT count(*) FROM tc93 WHERE atc930={R93}")
chk("A1c ★回滚核心: 预置 tc93 存活", n_c == 1, f"count={n_c} (无tx时 DELETE 已提交→0)")
n_d = cnt(f"SELECT count(*) FROM tc93 WHERE atc937='{TAG93}' AND atb930={U_R}")
chk("A1d 零产出行残留", n_d == 1, f"count={n_d}")
chk("A1e audit 留痕+1",
    int(psql("SELECT COALESCE(max(id),0) FROM wb_audit_log")) > au and
    cnt(f"SELECT count(*) FROM wb_audit_log WHERE id>{au} AND aae011='{OPR}' AND action LIKE 'proc:%'") >= 1)
leg_snap("L1 后(预期 seq_tc93_atc930+1·nextval 先于 insertRow 失败·序列不回滚)")

# ── L2 detail: PRC_保险补退明细 ──
sec("L2 detail 夹具: sheBao '14' 支 ksny==null 抛错(DELETE tc07 之后)")
au = int(psql("SELECT COALESCE(max(id),0) FROM wb_audit_log"))
leg_snap("L2 前")
st, r = proc("PKG_保险补退.PRC_保险补退明细",
             {"atc900": str(C_D), "aae002": M_D, "aae011": OPR})
print(f"L2 resp: {st} {json.dumps(r, ensure_ascii=False)[:200]}")
chk("A2a appCode=-1", st == 200 and r.get("appCode") == -1, str(r.get("appCode")))
chk("A2b errMsg 计算补退起止年月出错", "计算补退起止年月出错" in str(r.get("errMsg") or ""),
    str(r.get("errMsg"))[:120])
n_c = cnt(f"SELECT count(*) FROM tc07 WHERE atc070={S_D}")
chk("A2c ★回滚核心: 预置 tc07 存活", n_c == 1, f"count={n_c}")
chk("A2d 零产出行残留(域内恰=预置行)",
    cnt(f"SELECT count(*) FROM tc07 WHERE datasource='30' AND aae002='{M_D}' AND atc900={C_D}") == 1)
chk("A2e audit 留痕+1",
    cnt(f"SELECT count(*) FROM wb_audit_log WHERE id>{au} AND aae011='{OPR}' AND action LIKE 'proc:%'") >= 1)
leg_snap("L2 后(预期五序列零消耗·throw 先于任何 ins07)")

# ── L3 shouUnit: PRC_保险补收基数 ──
sec("L3 shouUnit 夹具: 医保段(unit A 有 tb93→tc08 入账)先于公积金段(unit B 无 tb93→抛错)")
au = int(psql("SELECT COALESCE(max(id),0) FROM wb_audit_log"))
leg_snap("L3 前")
st, r = proc("PKG_保险补退.PRC_保险补收基数", {"aae002": M_U, "aae011": OPR})
print(f"L3 resp: {st} {json.dumps(r, ensure_ascii=False)[:200]}")
chk("A3a appCode=-1", st == 200 and r.get("appCode") == -1, str(r.get("appCode")))
chk("A3b errMsg 查询结算单位名称出错", "查询结算单位名称出错" in str(r.get("errMsg") or ""),
    str(r.get("errMsg"))[:120])
n_c = cnt(f"SELECT count(*) FROM tc08 WHERE aae002='{M_U}' AND atc900 IN ({C_U1},{C_U2})")
chk("A3c ★回滚核心: row1 已插 tc08 被回滚清零", n_c == 0, f"count={n_c} (无tx时=1)")
chk("A3d audit 留痕+1",
    cnt(f"SELECT count(*) FROM wb_audit_log WHERE id>{au} AND aae011='{OPR}' AND action LIKE 'proc:%'") >= 1)
leg_snap("L3 后(预期 seq_tc08_atc080/seq_sys_baz001/seq_sys_baz002 各+1·row1 三 nextval 消耗不回滚)")

# ── L4 lastDetail: PRC_保险上月补退明细 ──
sec("L4 lastDetail 夹具: aaa208==上月 ∧ a201<a203<tAae002 ∧ a203>上月 → jsny==null(DELETE tc07 之后)")
au = int(psql("SELECT COALESCE(max(id),0) FROM wb_audit_log"))
leg_snap("L4 前")
st, r = proc("PKG_保险补退.PRC_保险上月补退明细",
             {"aae002": M_L, "atc900": str(C_L), "aae011": OPR})
print(f"L4 resp: {st} {json.dumps(r, ensure_ascii=False)[:200]}")
chk("A4a appCode=-1", st == 200 and r.get("appCode") == -1, str(r.get("appCode")))
chk("A4b errMsg 计算补退起止年月出错", "计算补退起止年月出错" in str(r.get("errMsg") or ""),
    str(r.get("errMsg"))[:120])
n_c = cnt(f"SELECT count(*) FROM tc07 WHERE atc070={S_L}")
chk("A4c ★回滚核心: 预置 tc07 存活", n_c == 1, f"count={n_c}")
chk("A4d 零产出行残留(域内恰=预置行)",
    cnt(f"SELECT count(*) FROM tc07 WHERE datasource='30' AND aae002='{M_L}' AND atc900={C_L}") == 1)
chk("A4e audit 留痕+1",
    cnt(f"SELECT count(*) FROM wb_audit_log WHERE id>{au} AND aae011='{OPR}' AND action LIKE 'proc:%'") >= 1)
leg_snap("L4 后(预期五序列零消耗·throw 先于尾部单插)")

# ── S9 收尾: SWEEP 清场 + 账面申报 ──
sec("S9 SWEEP 清场 + 账面申报(自产面完整覆盖: tc93/tc07/tc08/tc90/tb93/tb90/ab01/user)")
psql(
    f"DELETE FROM tc93 WHERE atc937='{TAG93}' OR (atc930 BETWEEN {LO} AND {HI})",
    f"DELETE FROM tc07 WHERE (atc900 BETWEEN {LO} AND {HI}) OR (atc070 BETWEEN {LO} AND {HI})",
    f"DELETE FROM tc08 WHERE atc900 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tc90 WHERE (atc900 BETWEEN {LO} AND {HI}) OR (aab001 BETWEEN {LO} AND {HI})",
    f"DELETE FROM tb93 WHERE atb930 BETWEEN {LO} AND {HI}",
    f"DELETE FROM tb90 WHERE aab001 BETWEEN {LO} AND {HI} OR atb900 BETWEEN {LO} AND {HI}",
    f"DELETE FROM ab01 WHERE aab001 BETWEEN {LO} AND {HI}",
    f"DELETE FROM sys_org_user_unit WHERE aae011='{OPR}'")
SW = []
for tb, where in [("tc93", f"atc937='{TAG93}' OR atc930 BETWEEN {LO} AND {HI}"),
                  ("tc07", f"atc900 BETWEEN {LO} AND {HI} OR atc070 BETWEEN {LO} AND {HI}"),
                  ("tc08", f"atc900 BETWEEN {LO} AND {HI}"),
                  ("tc90", f"atc900 BETWEEN {LO} AND {HI} OR aab001 BETWEEN {LO} AND {HI}"),
                  ("tb93", f"atb930 BETWEEN {LO} AND {HI}"),
                  ("tb90", f"aab001 BETWEEN {LO} AND {HI} OR atb900 BETWEEN {LO} AND {HI}"),
                  ("ab01", f"aab001 BETWEEN {LO} AND {HI}"),
                  ("sys_org_user_unit", f"aae011='{OPR}'")]:
    n = cnt(f"SELECT count(*) FROM {tb} WHERE {where}")
    SW.append(chk(f"S9 清场验证 {tb}=0", n == 0, f"count={n}"))
fin = {s: seq_of(s) for s in SEQS}
deltas = {s: fin[s] - S0[s] for s in SEQS}
print(f"S9 seq 终态 deltas(序列不回滚·谱系申报): {deltas}")
exp = {"seq_tc93_atc930": 1, "seq_tc07_atc070": 0, "seq_tc08_atc080": 1,
       "seq_sys_baz001": 1, "seq_sys_baz002": 1}
chk("SQ seq 谱系=预期账(L1+1/L3 各+1/L2·L4 零)", deltas == exp, f"实={deltas} 预={exp}")
auN = int(psql("SELECT COALESCE(max(id),0) FROM wb_audit_log"))
chk("AU audit 四腿各+1(共4·REQUIRES_NEW 回滚不吞·留痕不清场)",
    cnt(f"SELECT count(*) FROM wb_audit_log WHERE id>{AU0} AND aae011='{OPR}' AND action LIKE 'proc:%'") == 4)
print(f"S9 audit 终态 id>={auN}")

core = [f for f in FAILS if "★" in f]
print(f"\n══ ROLLBACK-EVIDENCE: 核心回滚腿 {'4/4 PASS' if not core else str(4-len(core))+'/4·FAIL='+str(core)} ══")
print(f"══ 总失败项 {len(FAILS)}: {FAILS if FAILS else '无'} ══")
sys.exit(1 if FAILS else 0)
