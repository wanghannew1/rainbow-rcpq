#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui508_diag.py — 单508 tb93/tb91 aae011 TEST 占位归真经办 三刀面红绿对照探针。

刀面(回执552 验收§10 裁定·单文令=aae011?.takeIf 随载荷同源·不引 TEST 兜底·载荷空维持
  null 不造数):
  ① TdaProtocolCases.commitAgreement tb93 创建支(修前 :141 TEST['aae011'] 占位→现文 :147
    aae011?.takeIf)——A 腿 save/commit 两行 tb91 硬门=单494 同链(UI 层真通路=ui494 U 腿
    同池覆盖·本探针 A 腿为 API 通道);
  ② TdbeTdblCases.transferApply(修前 :45 tb91.aae011 硬编码占位→现文 :51 takeIf)+网关
    InteractionGatewayController 顶层 aae011 第 5 参透传(单494 aab004/aab998 同族形)——
    REQ-tdbe_dialog_query-save 前端零调用方(考据申报·interactions.json :1517 bean=
    tdbe_tdbeService method=update)=D 腿 API 直调;
  ③ TdbdStateMachineCases.applyTestUser 死码已删(全仓 grep 零调用=静态终证·五键占位 map
    随删)——J 腿 zip 双层读罐(服务类在嵌套 jar BOOT-INF/lib/rcpq-service.jar)三 class 常量池
    bytes 实证('9999' 复普清零动作·Kotlin 注释不入 class=刀注释零污染)。
腿形: A 腿=REQ-tdaa_cont-Save/Commit 直调(ab01 夹具甲·单494 形制); D 腿=tdbe 直调
  {atc900s,aab001,aab004,time,aae011}+载荷空对照腿(修前硬编码无条件占位/修后 NULL 不造数
  =刀面②最强分态); J 腿=红=归档罐 e822fcae 三 class '9999' 全在·绿=终罐三 class 全零
  (.70 绿腿依据=换装 md5 同串亲算·罐一致性由换装五证背书·JAR508 env 可覆)。
红(--red·修前基=work/ddcp494/rcpq-web_e822fcae_494_archive.jar 拷独立路径复起=恒行②)=
  真红腿 A5(tb93 行 '9999')+D2(tdbe 行占位)+D4(载荷空亦占位=无条件硬编码实证)+J1(三 class
  常量池全在); A2/A4=模式不变(单494 同链已修·红罐已含单494 刀·两态同断 'jiaq' 复认);
  绿=各行 'jiaq'+D4 NULL 不造数+J1 三处全零。
夹具: ab01 两行(aab001=19050801/02·拷 aab001=21 根行模板·parentid=根)+TC90 一行
  (atc900=900050801 显式键域·零 seq 消耗·probe325 形制)+tb90/tb91/tb93 真通道 SEQ 发号
  (自产行)·测毕夹具域全链 DELETE 残 0(发号域自产行自清例外)。
用法: ui508_diag.py [BASE] [RUN] [PGMODE local|ssh70] [--red]
"""
import json, os, shlex, subprocess, sys, time, zipfile
import urllib.parse
from datetime import datetime

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
__import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
bauth.burllib(BASE)  # 单585 改④: cookie-jar opener 登录(既有 urlopen 调用形零变)
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "local"
RED = "--red" in sys.argv
MODE = "red" if RED else "green"
TS = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

print(f"# BASE={BASE} run={RUN} pg={PGMODE} mode={MODE} script=ui508_diag.py TS={TS}")

NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP + 1, NF) if cond else (NP, NF + 1)
    print(f"{step} {tag} {name}" + (f" [{level}]" if level else "") + (f" | {extra}" if extra else ""))

def pg(q):
    if PGMODE == "ssh70":
        r = subprocess.run(["ssh", "vodserver@172.16.0.70",
            "PGPASSWORD=rcpq_dev psql -X -A -F'|' -t -h localhost -U rcpq -d rainbow_rcpq -c " + shlex.quote(q)],
            capture_output=True, text=True, timeout=60)
    else:
        r = subprocess.run(["psql", "-X", "-A", "-F|", "-t", "-h", "localhost",
                            "-U", "rcpq", "-d", "rainbow_rcpq", "-c", q],
                           capture_output=True, text=True, timeout=60,
                           env={**os.environ, "PGPASSWORD": "rcpq_dev"})
    return (r.stdout or "").strip()

def post_json(path, body):
    import urllib.request
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, json.loads(resp.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        try: return e.code, json.loads(e.read().decode() or "{}")
        except Exception: return e.code, {}

def req_code(code):
    return "/interaction/" + urllib.parse.quote(code)

UNIT_A = 19050801
NAME_A = "单508夹具甲"
ROOT = "0" * 45
TC_KEY = 900050801          # tdbe 腿 TC90 夹具(显式键域·零 seq_tc90_atc900 消耗)
TC_TARGET = "单508调转目标单元"
OPER = "jiaq"
AB_SRC = ("INSERT INTO ab01 SELECT (jsonb_populate_record(NULL::ab01, to_jsonb(t)||"
          "jsonb_build_object('aab001', %d::numeric, 'aab004', '%s', 'aab00a', '', 'parentid', '%s'))).*"
          " FROM ab01 t WHERE aab001=21 RETURNING aab001")

# ═══ C0 护栏前置: 夹具域零残留(夹具自足·防上轮残行搅局) ═══
print("\n=== C0 护栏前置 ===")
def cleanup():
    pg(f"DELETE FROM tb93 WHERE aab001 IN ({UNIT_A})")
    pg(f"DELETE FROM tb91 WHERE atb91z IN (SELECT atb900 FROM tb90 WHERE aab001 IN ({UNIT_A}))"
       f" OR atb91z={TC_KEY}")
    pg(f"DELETE FROM tb90 WHERE aab001 IN ({UNIT_A})")
    pg(f"DELETE FROM ab01 WHERE aab001 IN ({UNIT_A})")
    pg(f"DELETE FROM tc90 WHERE atc900={TC_KEY}")
    return pg(f"SELECT (SELECT count(*) FROM tb90 WHERE aab001 IN ({UNIT_A}))"
              f"||'/'||(SELECT count(*) FROM ab01 WHERE aab001 IN ({UNIT_A}))"
              f"||'/'||(SELECT count(*) FROM tc90 WHERE atc900={TC_KEY})"
              f"||'/'||(SELECT count(*) FROM tb91 WHERE atb91z={TC_KEY})")
r0 = cleanup()
ok("C0", "夹具域清场(自足前置·残 0)", r0 == "0/0/0/0", f"resid={r0}")

# ═══ S0 夹具自插: ab01 一行(甲) + TC90 一行(tdbe 腿宿主) ═══
print("\n=== S0 夹具自插 ===")
r = pg(AB_SRC % (UNIT_A, NAME_A, ROOT))
ok("S0", f"ab01 夹具行 {NAME_A}(aab001={UNIT_A}·1e7 外自选域·parentid=根)", bool(r), f"ins={r[:40]}")
r = pg(f"INSERT INTO tc90 (atc900, atb930, atc90x, aac003) VALUES ({TC_KEY}, 900050809, '单508源单元', '单508调转员') RETURNING atc900")
ok("S0", f"TC90 夹具行 atc900={TC_KEY}(tdbe 腿宿主·atb930=900050809 显式域)",
   r.splitlines()[0].strip() == str(TC_KEY), f"ins={r[:60]}")

# ═══ A 腿·API 通道(tdaa save→commit·刀面① tb93 创建支) ═══
print("\n=== A 腿 API save+commit(刀面① tb93 创建支) ===")
TODAY = datetime.now().strftime("%Y-%m-%d")
NOWTS = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
tb90a = {"atb90r": "1", "atb90p": "1", "aae100": "0", "atb905": TODAY, "atb906": TODAY,
         "atb90t": "1", "atb904": "01", "aab001": UNIT_A, "aab004": NAME_A, "aab00a": ""}
tb91a = {"atb911": "11", "atb912": "1", "atb913": f"{NAME_A}于{TODAY}签订派遣协议，协议类别为【劳务派遣】，请审核",
         "aae036": NOWTS, "atb910": None,
         "bae011": "jiaq", "bae017": "4101", "bae019": "贾悫",
         "bae020": "吉林省彩虹人才开发咨询服务有限公司", "bae022": "410100000000"}
sc, r = post_json(req_code("REQ-tdaa_cont-Save"), {"tb90": tb90a, "tb91": tb91a, "aae011": OPER})
saved = (r.get("saved") or {}) if isinstance(r, dict) else {}
atb900_a, atb910_a = saved.get("atb900"), saved.get("atb910")
ok("A1", f"API save 业务态应答(atb900={atb900_a}/atb910={atb910_a})",
   sc == 200 and atb900_a and atb910_a, f"HTTP={sc} resp={json.dumps(r, ensure_ascii=False)[:120]}")

if atb910_a:
    row = pg(f"SELECT atb910, atb91z, atb911, atb912, COALESCE(aae011,'<NULL>') FROM tb91 WHERE atb910={atb910_a}")
    shape_ok = row.startswith(f"{atb910_a}|{atb900_a}|11|") and row.split("|")[3] in ("1", "2")
    # 模式不变断言(save 行单494 已修·红罐 e822fcae 已含单494 刀·占位不在该行)
    ok("A2", f"save 行 aae011='{OPER}' 落库(单494 硬门复认·两态同断·tb91 行号={atb910_a})",
       row.endswith(f"|{OPER}") and shape_ok, f"row={row}")

tb90c = dict(tb90a); tb90c["atb900"] = atb900_a
tb91c = dict(tb91a); tb91c.update({"atb910": atb910_a, "atb91z": atb900_a})
sc, r = post_json(req_code("REQ-tdaa_cont-Commit"), {"tb90": tb90c, "tb91": tb91c, "aae011": OPER})
committed = (r.get("committed") or {}) if isinstance(r, dict) else {}
ok("A3", f"API commit 业务态应答(committed={json.dumps(committed, ensure_ascii=False)[:80]})",
   sc == 200 and committed.get("atb900") == atb900_a,
   f"HTTP={sc} resp={json.dumps(r, ensure_ascii=False)[:140]}")

row = pg(f"SELECT atb910, atb91z, atb912, COALESCE(aae011,'<NULL>') FROM tb91 WHERE atb910={atb910_a}")
n93_a = pg(f"SELECT count(*) FROM tb93 WHERE aab001={UNIT_A}")
tb93_row = pg(f"SELECT atb930, COALESCE(aae011,'<NULL>'), atb934, atb935 FROM tb93 WHERE aab001={UNIT_A} LIMIT 1")
tb93_e11 = tb93_row.split("|")[1] if tb93_row else "<无行>"
if RED:
    # 模式不变断言(commit 行单494 已修·红罐 e822fcae 已含单494 刀)
    ok("A4", f"commit 行 aae011='{OPER}'+atb912='2'(单494 硬门复认·两态同断·tb91 行号={atb910_a})",
       row.endswith(f"|{OPER}") and row.split("|")[2] == "2", f"row={row}")
    ok("A5", f"红腿·tb93 创建支占位在证(刀面①病灶·TEST '9999' 占位现行·建 {n93_a} 行)",
       n93_a == "1" and tb93_e11 == "9999", f"n={n93_a} atb930={tb93_row.split('|')[0] if tb93_row else '-'} aae011={tb93_e11}", "🚨预期红")
else:
    ok("A4", f"commit 行 aae011='{OPER}'+atb912='2'(单494 硬门复认·tb91 行号={atb910_a})",
       row.endswith(f"|{OPER}") and row.split("|")[2] == "2", f"row={row}")
    ok("A5", f"tb93 创建支 aae011='{OPER}' 落库(刀面①硬门·atb934='02'/atb935='1' 创建形·建 {n93_a} 行)",
       n93_a == "1" and tb93_e11 == OPER and "|02|" in tb93_row and tb93_row.endswith("|1"),
       f"n={n93_a} tb93行={tb93_row}")

# ═══ D 腿·tdbe transferApply 直调(刀面②·REQ-tdbe_dialog_query-save 前端零调用=API 直调) ═══
print("\n=== D 腿 tdbe transferApply(刀面②) ===")
sc, r = post_json(req_code("REQ-tdbe_dialog_query-save"),
                  {"atc900s": [TC_KEY], "aab001": str(UNIT_A), "aab004": TC_TARGET,
                   "time": TODAY, "aae011": OPER})
tr = (r.get("transferred") or {}) if isinstance(r, dict) else {}
tr_rows = tr.get("transferred") or []
d910 = tr_rows[0].get("atb910") if tr_rows else None
ok("D1", f"tdbe 业务态应答(transferred=1+atb910 回显={d910}·targetUnit={tr.get('targetUnit')})",
   sc == 200 and len(tr_rows) == 1 and d910 and tr.get("targetUnit") == TC_TARGET,
   f"HTTP={sc} resp={json.dumps(r, ensure_ascii=False)[:140]}")

row = pg(f"SELECT atb910, atb91z, atb911, atb912, atb900, COALESCE(aae011,'<NULL>') FROM tb91 WHERE atb910={d910}")
if RED:
    ok("D2", f"红腿·tdbe 行占位在证(刀面②病灶·修前 :45 硬编码·tb91 行号={d910})",
       row.split("|")[2] == "24" and row.split("|")[3] == "2" and row.endswith("|9999"),
       f"row={row}", "🚨预期红")
else:
    ok("D2", f"tdbe 行 aae011='{OPER}' 落库(刀面②硬门·atb911='24'/atb912='2'·tb91 行号={d910})",
       row.split("|")[2] == "24" and row.split("|")[3] == "2" and row.endswith(f"|{OPER}"),
       f"row={row}")
r2 = pg(f"SELECT atb90r, COALESCE(atb910::text,'<NULL>') FROM tc90 WHERE atc900={TC_KEY}")
ok("D3", f"tc90 转移态回写(atb90r='2'+atb910={d910} 回写)", r2 == f"2|{d910}", f"row={r2}")

# D4 载荷空对照腿(刀面②最强分态: 修前硬编码无条件 '9999'/修后 NULL 不造数)
sc, r = post_json(req_code("REQ-tdbe_dialog_query-save"),
                  {"atc900s": [TC_KEY], "aab001": str(UNIT_A), "aab004": TC_TARGET,
                   "time": TODAY})
tr = (r.get("transferred") or {}) if isinstance(r, dict) else {}
tr_rows = tr.get("transferred") or []
d910b = tr_rows[0].get("atb910") if tr_rows else None
rowb = pg(f"SELECT atb910, COALESCE(aae011,'<NULL>') FROM tb91 WHERE atb910={d910b}") if d910b else ""
if RED:
    ok("D4", f"红腿·载荷空亦占位(修前硬编码无条件在证·行号={d910b})",
       bool(d910b) and rowb.endswith("|9999"), f"row={rowb}", "🚨预期红")
else:
    ok("D4", f"载荷空→NULL 不造数(单文令在证·行号={d910b})",
       bool(d910b) and rowb.endswith("<NULL>"), f"row={rowb}")

# ═══ J 腿·罐常量池死码实证(刀面③·zip 读三 class bytes) ═══
print("\n=== J 腿 jar 常量池(刀面③ applyTestUser 死码) ===")
JAR = os.environ.get("JAR508") or ("work/ddcp494/rcpq-web_e822fcae_494_archive.jar" if RED
                                   else "rcpq-web/build/libs/rcpq-web.jar")
CLASSES = [  # 内层 rcpq-service.jar 条目路径(外层=BOOT-INF/lib/rcpq-service.jar)
    "com/jlrc/rcpq/service/td/TdaProtocolCases.class",
    "com/jlrc/rcpq/service/td/TdbeTdblCases.class",
    "com/jlrc/rcpq/service/td/TdbdStateMachineCases.class",
]
try:
    import io
    hits = {}
    with zipfile.ZipFile(JAR) as z:  # 双层: 服务类在嵌套 jar BOOT-INF/lib/rcpq-service.jar(多模块 gradle 形)
        inner = zipfile.ZipFile(io.BytesIO(z.read("BOOT-INF/lib/rcpq-service.jar")))
        for c in CLASSES:
            hits[c.rsplit("/", 1)[-1]] = b"9999" in inner.read(c)
    if RED:
        ok("J1", "红腿·三 class 常量池占位全在(刀面①②③病灶字节实证)",
           all(hits.values()) and len(hits) == 3, f"jar={JAR} hits={hits}", "🚨预期红")
    else:
        ok("J1", "绿腿·三 class 常量池占位全零(死码已删+占位清零·注释不入 class)",
           len(hits) == 3 and not any(hits.values()), f"jar={JAR} hits={hits}")
except Exception as e:
    ok("J1", "jar 常量池读异常(FAIL·如实申报)", False, f"jar={JAR} err={type(e).__name__}:{str(e)[:120]}")

# ═══ C 段夹具全链自清(tb93→tb91→tb90→ab01→tc90·恰行断言残 0) ═══
print("\n=== C 段夹具自清 ===")
n91 = pg(f"SELECT count(*) FROM tb91 WHERE atb91z IN (SELECT atb900 FROM tb90 WHERE aab001 IN ({UNIT_A})) OR atb91z={TC_KEY}")
n91_rows = pg(f"SELECT atb910||':'||COALESCE(atb91z::text,'N') FROM tb91 WHERE atb91z IN (SELECT atb900 FROM tb90 WHERE aab001 IN ({UNIT_A})) OR atb91z={TC_KEY}").replace("\n", ",")
n90 = pg(f"SELECT count(*) FROM tb90 WHERE aab001 IN ({UNIT_A})")
n93c = pg(f"SELECT count(*) FROM tb93 WHERE aab001 IN ({UNIT_A})")
n9x = pg(f"SELECT count(*) FROM tc90 WHERE atc900={TC_KEY}")
pg(f"DELETE FROM tb93 WHERE aab001 IN ({UNIT_A})")
pg(f"DELETE FROM tb91 WHERE atb91z IN (SELECT atb900 FROM tb90 WHERE aab001 IN ({UNIT_A})) OR atb91z={TC_KEY}")
pg(f"DELETE FROM tb90 WHERE aab001 IN ({UNIT_A})")
pg(f"DELETE FROM ab01 WHERE aab001 IN ({UNIT_A})")
pg(f"DELETE FROM tc90 WHERE atc900={TC_KEY}")
resid = pg(f"SELECT (SELECT count(*) FROM tb90 WHERE aab001 IN ({UNIT_A}))"
           f"||'/'||(SELECT count(*) FROM ab01 WHERE aab001 IN ({UNIT_A}))"
           f"||'/'||(SELECT count(*) FROM tc90 WHERE atc900={TC_KEY})"
           f"||'/'||(SELECT count(*) FROM tb91 WHERE atb91z={TC_KEY})")
ok("C1", f"夹具全链自清(本跑 tb91={n91}/tb90={n90}/tb93={n93c}/tc90={n9x}·发号域自产行自清例外)",
   resid == "0/0/0/0", f"rows={n91_rows} resid={resid}")

print(f"\n== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
