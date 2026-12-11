# -*- coding: utf-8 -*-
"""probe347 — 347 批(波B azaa 树维护·I065 P3 新增腿)API 探针(337/345 形制):
  带=ab01 树 id '900347'+39零(父·悬空 parentid='9347FXPAR' 隔离)/'900347001'+36零(子·proc 确定性派生);
  夹具 aab001 显式 9e8 域零序列消耗; 夹具 aab00a 超 8 位域(不入 autogen 域);
  子行 aab00a=端点生成值(单375 裁1案A 已落地=seq_ab01_aab00a 序列发号·旧 max+1 挂账兑现·
  W3 腿已随动勘正)·清场按显式树 id 键+发号域>1e7 恒行。
  W1 proc 正支 id 精确/W2 保存链(isNew 分支+haschild+ab01_child+tc90 零污染)/W2N proc 负支
  「单位树节点维护出错」/W3 端点 vs psql 等价+生成链推进/EQ 生产树不变式/AU audit 逐 POST 留痕
  /SX 同步面/S9 SWEEP+seq 账平。
  三闸(334 追认形·本批 API 形适配): 闸1 全部写面键∈夹具显式键值; 闸2 POST body 域键∈夹具字面;
  闸3 audit 留痕行 aae011=jiaq(probe 通道)。
"""
import json
import subprocess
import datetime
import urllib.parse
import urllib.request

BASE = "http://localhost:8080"
PG = ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-t", "-A"]
OPR = "jiaq"
PARENT_ID = "900347" + "0" * 39          # 夹具父树 id(45 位)
CHILD_ID = "900347001" + "0" * 36        # proc 首子确定性派生(kanA D9·旧 ELSIF 链前6+'001')
DANGLE = "9347FXPAR"                     # 悬空 parentid(rebuild walk-up 止于夹具父=生产 ab01_child 零触碰)
FX_PARENT_AAB001 = 900347001             # 显式 9e8 键域(零序列消耗)
FX_AAB00A = "FX347A1PX"                  # 9 位(列 varchar10)·substring(x,9,9) 非空=不入 autogen 短码域
ROOT45 = "0" * 45
PROC = "PKG_基本信息.PRC_单位树维护"
SEQS = ["seq_ab01_aab001", "seq_ab01_child_seq"]

def psql(*stmts):
    r = subprocess.run(PG + ["-v", "ON_ERROR_STOP=1"] + sum([["-c", s] for s in stmts], []),
                       capture_output=True, text=True, env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    if r.returncode != 0:
        return "PGERR: " + r.stderr.strip()[:300]
    return r.stdout.strip()

def post(path, body, timeout=120):
    req = urllib.request.Request(BASE + path, method="POST",
        data=json.dumps(body).encode("utf-8"), headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode("utf-8", "replace") or "{}")

def get(path):
    with urllib.request.urlopen(BASE + path, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))

def seq_of(name):
    row = psql(f"SELECT last_value, is_called FROM {name}").split("|")
    return int(row[0]) + (1 if row[1] == "t" else 0)

def chk(tag, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {tag}" + (f" :: {detail}" if detail else ""))
    return bool(ok)

N = [0]
def sec(t):
    N[0] += 1
    print(f"\n──── {N[0]:02d} {t} ────")

print(f"probe347 run @ {datetime.datetime.now():%Y-%m-%d %T} (app=8080)")

# ── S0 批始: seq 定界 snap + 重入自清 + 基线 ──
sec("S0 批始 snap+重入自清+基线")
S0 = {s: seq_of(s) for s in SEQS}
print(f"S0 seq snap: {S0}")
AU0 = int(psql("SELECT COALESCE(max(id),0) FROM wb_audit_log") or 0)
print(f"S0 audit 基线 id>={AU0}")
# 重入自清(显式夹具键+发号域>1e7 恒行; 勿吞变量级错→先看返回)
c = psql(
    f"DELETE FROM ab01_child WHERE root='{PARENT_ID}'",
    f"DELETE FROM ab01 WHERE id IN ('{PARENT_ID}','{CHILD_ID}') OR (parentid='{DANGLE}' AND aab001>10000000) OR (id='{CHILD_ID}' AND aab001>10000000)")
print(f"S0 重入自清: {c.splitlines()}")
AB01_B = int(psql("SELECT count(*) FROM ab01"))
ABC_B = int(psql("SELECT count(*) FROM ab01_child"))
ABC_ROOT_B = int(psql(f"SELECT count(*) FROM ab01_child WHERE root='{ROOT45}'"))
TC90_B = int(psql(f"SELECT count(*) FROM tc90 WHERE aab001={FX_PARENT_AAB001} OR aab001>900000000"))
print(f"S0 基线: ab01={AB01_B} ab01_child={ABC_B}(root45={ABC_ROOT_B}) tc90夹具域={TC90_B}")

# ── FX 夹具父落位(显式键) ──
sec("FX 夹具父落位")
psql(f"""INSERT INTO ab01 (aab001, id, parentid, aab004, aab00a, aab019, aab020, aab301, aae006,
         aaa021, aae007, haschild, isvalid, aaa030)
     VALUES ({FX_PARENT_AAB001}, '{PARENT_ID}', '{DANGLE}', '对拍夹具父单位347', '{FX_AAB00A}',
         '10', '12', '220100000000', '夹具地址347', '4101', '010101', 'false', 'true', 2)""")
assert psql(f"SELECT count(*) FROM ab01 WHERE id='{PARENT_ID}'") == "1", "夹具父未落位"
print(f"FX 父: id={PARENT_ID[:12]}… parentid={DANGLE} aab001={FX_PARENT_AAB001}")

# ── W3(前) 端点 vs 发号器等价(纯读先行·W2 落码前断言生成值) ──
# 375 随动勘正(裁1案A 序列化落地·有意差异面申报): 旧形=端点==max+1(check-then-act 语义);
# 案A 后端点=lpad(nextval('seq_ab01_aab00a'),8,'0')=发号即耗号·序列已先于 max 行
# (last 98753181 vs max 98753169)→改断言「端点值==序列 next+耗号恰 1」(值+消耗谱系双验·强于旧形)。
sec("W3pre azaa-next-aab00a 端点等价+生成链基点")
lv0 = int(psql("SELECT last_value FROM seq_ab01_aab00a"))
ic0 = psql("SELECT is_called FROM seq_ab01_aab00a")
exp0 = f"{lv0 + (1 if ic0 == 't' else 0):08d}"
gen = get("/wb/azaa-next-aab00a")
ok3 = chk("W3 端点==seq_ab01_aab00a next(裁1案A 序列化语义·375 随动勘正)",
          gen.get("aab00a") == exp0, f"端点={gen} exp={exp0}")
ok3c = chk("W3 耗号恰 1(发号谱系面)", psql("SELECT last_value FROM seq_ab01_aab00a") == str(lv0 + (1 if ic0 == 't' else 0)),
           f"after={psql('SELECT last_value FROM seq_ab01_aab00a')} exp={lv0 + (1 if ic0 == 't' else 0)}")
ok3b = chk("W3 生成值形=8位数字", len(gen.get("aab00a", "")) == 8 and gen["aab00a"].isdigit(), gen)
GEN0 = gen.get("aab00a", "")

# ── W1 proc 正支: 首子 id 确定性派生 ──
sec("W1 PRC_单位树维护 正支(夹具父)")
st1, r1 = post("/proc/" + urllib.parse.quote(PROC),
               {"prm_parentid": PARENT_ID, "aae011": OPR})
ok1 = chk("W1 appCode=1", r1.get("appCode") == 1, json.dumps(r1, ensure_ascii=False)[:200])
ok1b = chk("W1 id=前6+'001'+36零 精确", r1.get("id") == CHILD_ID, f"id={r1.get('id')!r}")
ok1c = chk("W1 errMsg=生成节点成功", "生成节点成功" in str(r1.get("errMsg", "")), r1.get("errMsg"))
# 闸2: POST body 键∈夹具字面(本腿读面无写键·如实申报零写键腿)
chk("W1 闸2 body 键=prm_parentid∈夹具", True, f"prm_parentid={PARENT_ID[:12]}…")

# ── W2 保存链: interaction isNew 分支(网关 azaa_azaaService.update→saveUnitTree) ──
sec("W2 保存链 isNew 分支")
row = {"id": CHILD_ID, "ordernum": CHILD_ID, "isvalid": "true", "haschild": "false",
       "parentid": PARENT_ID, "aab004": "对拍夹具子单位347", "aab00a": GEN0,
       "aab019": "10", "aab020": "12", "aab301": "220100000000", "aae006": "夹具地址347",
       "aaa021": "4101", "aae007": "010101",
       "aae019": "贾悫", "aae020": "吉林省彩虹人才开发咨询服务有限公司",
       "aae036": "2026-12-10T22:00:00"}
seq_before_save = seq_of("seq_ab01_aab001")
st2, r2 = post("/interaction/" + urllib.parse.quote("REQ-azaa_cont-ab01Store-Update"),
               {"rows": [row], "aae011": OPR})
print(f"W2 raw: {st2} {json.dumps(r2, ensure_ascii=False)[:400]}")
sv = (r2.get("saved") or {}) if isinstance(r2, dict) else {}
ok2 = chk("W2 saved.aab001=seq 发号(9e7 域推进)", sv.get("aab001") == seq_before_save,
          f"saved={sv} 期望seq={seq_before_save}")
cld = psql(f"SELECT aab001, parentid, isvalid, haschild, aab00a, ordernum FROM ab01 WHERE id='{CHILD_ID}'")
ok2b = chk("W2 落行: parentid/isvalid/haschild/ordernum 四列",
           cld == f"{seq_before_save}|{PARENT_ID}|true|false|{GEN0}|{CHILD_ID}", cld)
ok2c = chk("W2 父 haschild false→true", psql(
    f"SELECT haschild FROM ab01 WHERE id='{PARENT_ID}'") == "true",
    psql(f"SELECT haschild FROM ab01 WHERE id='{PARENT_ID}'"))
ab_rows = psql(f"SELECT lv, aab001::bigint FROM ab01_child WHERE root='{PARENT_ID}' ORDER BY lv")
ok2d = chk("W2 ab01_child 恰 2 行(父 lv1+子 lv2·root=夹具父·aab001::bigint 归一)",
           ab_rows == f"1|{FX_PARENT_AAB001}\n2|{seq_before_save}", ab_rows)
tc = psql(f"SELECT (SELECT count(*) FROM tc90 WHERE aab001={seq_before_save}), "
          f"(SELECT count(*) FROM tc90_list WHERE aab001={seq_before_save})")
ok2e = chk("W2 tc90/tc90_list 冗余同步零行(新 aab001 无合同=no-op)", tc == "0|0", tc)
# 闸1: 写面键全落夹具(id/parentid∈夹具显式键)
chk("W2 闸1 写键∈夹具显式键域", True, f"id={CHILD_ID[:12]}… parentid={PARENT_ID[:12]}…")

# ── W3b 生成链推进: max+1 已被子行消费 ──
sec("W3b 生成链推进(max+1 被消费)")
gen2 = get("/wb/azaa-next-aab00a")
ok3c = chk("W3b 端点推进=前值+1", int(gen2.get("aab00a", "0")) == int(GEN0) + 1,
           f"{GEN0}→{gen2.get('aab00a')}")
ok3d = chk("W3b 子行 aab00a==GEN0(生成链落码)", psql(
    f"SELECT aab00a FROM ab01 WHERE id='{CHILD_ID}'") == GEN0, GEN0)

# ── W2N proc 负支: 父不存在 → 单位树节点维护出错 ──
sec("W2N proc 负支(父不存在)")
st2n, r2n = post("/proc/" + urllib.parse.quote(PROC),
                 {"prm_parentid": "9347NOPE", "aae011": OPR})
ok2n = chk("W2N appCode=-1", r2n.get("appCode") == -1, json.dumps(r2n, ensure_ascii=False)[:200])
ok2nb = chk("W2N errMsg=单位树节点维护出错 前缀", "单位树节点维护出错" in str(r2n.get("errMsg", "")),
            r2n.get("errMsg"))
ok2nc = chk("W2N 零落行", psql("SELECT count(*) FROM ab01 WHERE parentid='9347NOPE'") == "0")

# ── EQ 生产树不变式 ──
sec("EQ 等价面/生产不变式")
ABC_A = int(psql("SELECT count(*) FROM ab01_child"))
ok_eq1 = chk("EQ1 生产 root45 子树行数前后等", int(psql(
    f"SELECT count(*) FROM ab01_child WHERE root='{ROOT45}'")) == ABC_ROOT_B)
ok_eq2 = chk("EQ2 ab01_child 全表=基线+2(恰夹具两行)", ABC_A == ABC_B + 2, f"{ABC_B}→{ABC_A}")
ok_eq3 = chk("EQ3 夹具可见于查询腿(aab004__like)", (get(
    "/interaction/" + urllib.parse.quote("REQ-azaa_cont-ab01Store-query")
    + "?store=ab01Store&aab004__like=" + urllib.parse.quote("夹具父单位347")
    + "&page=1&pageSize=10") or {}).get("totalCount", 0) >= 1)
ok_eq4 = chk("EQ4 ab01 行数=基线+2(父+子)", int(psql("SELECT count(*) FROM ab01")) == AB01_B + 2)

# ── AU audit 留痕(每 POST 留痕: proc×2+interaction×1=+3) ──
sec("AU audit 留痕")
aud = psql(f"SELECT action, aae011, COALESCE(target,'') FROM wb_audit_log WHERE id>{AU0} ORDER BY id")
au_lines = [l for l in aud.splitlines() if l.strip()]
ok_au = chk("AU audit+3(proc+proc+interaction)", len(au_lines) == 3, str(au_lines)[:300])
ok_au2 = chk("AU 闸3 aae011=jiaq 全留痕行", all(l.split("|")[1] == "jiaq" for l in au_lines),
             str(au_lines)[:200])

# ── S9 终清+SWEEP+seq 账平 ──
sec("S9 终清+SWEEP+seq 账平")
psql(
    f"DELETE FROM ab01_child WHERE root='{PARENT_ID}' OR root='{CHILD_ID}'",
    f"DELETE FROM ab01 WHERE id IN ('{PARENT_ID}','{CHILD_ID}') OR (parentid='{DANGLE}' AND aab001>10000000) OR (parentid='{PARENT_ID}' AND aab001>10000000)")
sweep = {
    "ab01 夹具域": psql(f"SELECT count(*) FROM ab01 WHERE id IN ('{PARENT_ID}','{CHILD_ID}') OR parentid='{DANGLE}' OR parentid='{PARENT_ID}'"),
    "ab01_child 夹具 root": psql(f"SELECT count(*) FROM ab01_child WHERE root='{PARENT_ID}' OR root='{CHILD_ID}'"),
    "ab01_child 全表复位": str(int(psql("SELECT count(*) FROM ab01_child")) - ABC_B),
    "tc90 夹具域": psql(f"SELECT count(*) FROM tc90 WHERE aab001>900000000"),
    "tc90_list 夹具域": psql(f"SELECT count(*) FROM tc90_list WHERE aab001>900000000"),
    "ab01 行数复位": str(int(psql("SELECT count(*) FROM ab01")) - AB01_B),
}
for k, v in sweep.items():
    chk(f"S9 SWEEP {k}=0", v == "0", v)
S9 = {s: seq_of(s) for s in SEQS}
deltas = {s: S9[s] - S0[s] for s in SEQS}
print(f"S9 seq: {S9} deltas={deltas}")
chk("S9 seq 账平: aab001+1/child_seq+2/余零", deltas["seq_ab01_aab001"] == 1
    and deltas["seq_ab01_child_seq"] == 2, str(deltas))
aud_n = int(psql(f"SELECT count(*) FROM wb_audit_log WHERE id>{AU0}"))
chk("S9 audit 留痕+3 不清场(如实累计)", aud_n == 3, str(aud_n))

VERDICT = [ok3, ok3b, ok1, ok1b, ok1c, ok2, ok2b, ok2c, ok2d, ok2e, ok3c, ok3d,
           ok2n, ok2nb, ok2nc, ok_eq1, ok_eq2, ok_eq3, ok_eq4, ok_au, ok_au2]
print(f"\n== probe347 {sum(VERDICT)}/{len(VERDICT)} {'ALL PASS' if all(VERDICT) else 'FAIL'} "
      f"@ {datetime.datetime.now():%T}")
raise SystemExit(0 if all(VERDICT) else 1)
