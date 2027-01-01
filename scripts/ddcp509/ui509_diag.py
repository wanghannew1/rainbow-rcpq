#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui509_diag.py — 单509 aae011 '9999' 占位归真 四刀面红绿对照探针(刀面③零刀候裁)。

刀面(回执554 §四登记转正·单文令=缺键/载荷空=null 不造数勿兜占位·随载荷/会话经办同源):
  ① TdcTc90ImpCommitProc(修前 :518 params["aae011"] ?: "9999"→修后缺键=null)+commitTc90Imp
    签名 String?——T 腿=/proc PKG_IMP_FZ.PRC_COMMIT_TC90_IMP 直调; 归真数据面注: aa95 无
    330100 行时 aa95 门先拒(probe480 在证·单480 考据)=写面不可达占位死支, 行为面两态同断,
    占位在证=J 腿字节定谳;
  ② TdbfAuditCases.reCommit(修前 :204 generateTfmx 第 2 参硬编码 "9999"→修后网关顶层
    aae011 第 4 参透传 aae011?.takeIf)+generateTfmx 形参 String?——R 腿=REQ-c50fe7809f1a4d1e
    83440109dedd8749 直调(前端零调用方考据申报·interactions.json tdbf_dialog_zzcl.jsp);
    第 2 参语义=旧锚 :202 user.aae011 verbatim·调用谱=reCommit 本处唯一; 包体 bodyDisabled
    (单508 案 :214-218)=运行时 no-op, 刀=占位归真零行为扰动(两态同断);
  ③ AzCases.TEST_USER_AAE011=单509 期零刀候裁→单512 批准落刀(三引用透传+const 本体删除
    全池清零终态·单508 刀③先例), J2 腿随动翻绿(单512 期勘正: 绿腿断言 AzCases '9999'=0
    清零在证·随动先例 ui507 A7/ui494 A5 同族·红腿 Jar509 覆 a9aaf1cc 归档罐仍红如实);
  ④ TdbcChangeCases.applyUser(修前 :247 l.aae011="9999"→修后形参)+saveUpdate 签名+
    网关顶层第 3 参透传(行内 tc92 载荷行值优先合并)——C 腿=REQ-c00760bbc00541bdac64461b4b
    833848 直调(前端零调用方考据申报·tdbc_dialog_bg_bsh.jsp)·载荷空=NULL 不造数最强分态。
J 腿: zip 双层读罐(服务类在嵌套 jar BOOT-INF/lib/rcpq-service.jar·单508 恒形)四 class 常量池
  bytes——红=四 class '9999' 全在(病灶字节实证·JAR509 env 可覆红罐路径)/绿=四 class 全零
  (注释不入 class·刀③已随单512 落刀=AzCases 清零随动在证)。
  ⭐r1 自捕课: 刀①修前字面量归属=TdcTc90ImpCommitProc.class(同 .kt 文件另一顶层类,
  Kotlin 顶层类各自独立 .class)——首版误扫 TdcTc90ImpCases.class(60KB 大类)致红腿 J1
  假红; MethodHandle 常量池项=4 字节(u1 tag+u1 kind+u2 ref)非 3, 写解析器勿照 Class 项抄表。
夹具: tc90 两行(atc900=900050901 R 腿宿主/900050902 C 腿宿主·C 行带 atb910=C910——
  tc92.atb910 非空列缺省取 tc90.atb910, r1 C1 23502 课)+tb91 两行(atb910=500050901 R 腿/
  500050902 C 腿·纯主键最小插)·显式键域零 seq 消耗·测毕夹具域全链 DELETE 残 0。
用法: ui509_diag.py [BASE] [RUN] [PGMODE local|ssh70] [--red]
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

print(f"# BASE={BASE} run={RUN} pg={PGMODE} mode={MODE} script=ui509_diag.py TS={TS}")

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
        with urllib.request.urlopen(req, timeout=60) as resp:
            return resp.status, json.loads(resp.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        try: return e.code, json.loads(e.read().decode() or "{}")
        except Exception: return e.code, {}

def req_code(code):
    return "/interaction/" + urllib.parse.quote(code)

R_KEY = 900050901             # R 腿 tc90 夹具(显式键域·零 seq_tc90_atc900 消耗)
C_KEY = 900050902             # C 腿 tc90 夹具
R910 = 500050901              # R 腿 tb91 夹具(显式域·纯主键最小插)
C910 = 500050902              # C 腿 tb91 夹具(tc90 C 行 atb910 缺省链源·r1 C1 23502 课)
OPER = "jiaq"
NET_ACE = "999999"            # T 腿净域批次号(probe480 同款·aa95 门先拒=零写面)
REJECT_MSG = "未查询到社保异动参数。"
REQ_RECOMMIT = "REQ-c50fe7809f1a4d1e83440109dedd8749"
REQ_SAVEUPDATE = "REQ-c00760bbc00541bdac64461b4b833848"

# ═══ C0 护栏前置: 夹具域零残留(夹具自足·防上轮残行搅局) ═══
print("\n=== C0 护栏前置 ===")
def cleanup():
    pg(f"DELETE FROM tc92_list WHERE atc900 IN ({R_KEY},{C_KEY})")
    pg(f"DELETE FROM tc92 WHERE atc900 IN ({R_KEY},{C_KEY})")
    pg(f"DELETE FROM tb91 WHERE atb910 IN ({R910},{C910})")
    pg(f"DELETE FROM tc90 WHERE atc900 IN ({R_KEY},{C_KEY})")
    return pg(f"SELECT (SELECT count(*) FROM tc90 WHERE atc900 IN ({R_KEY},{C_KEY}))"
              f"||'/'||(SELECT count(*) FROM tb91 WHERE atb910 IN ({R910},{C910}))"
              f"||'/'||(SELECT count(*) FROM tc92 WHERE atc900 IN ({R_KEY},{C_KEY}))"
              f"||'/'||(SELECT count(*) FROM tc92_list WHERE atc900 IN ({R_KEY},{C_KEY}))")
r0 = cleanup()
ok("C0", "夹具域清场(自足前置·残 0)", r0 == "0/0/0/0", f"resid={r0}")

# ═══ S0 夹具自插 ═══
print("\n=== S0 夹具自插 ===")
r = pg(f"INSERT INTO tc90 (atc900, aac003) VALUES ({R_KEY}, '单509R腿宿主') RETURNING atc900")
ok("S0", f"tc90 R 腿夹具 atc900={R_KEY}", r.splitlines()[0].strip() == str(R_KEY), f"ins={r[:40]}")
r = pg(f"INSERT INTO tc90 (atc900, aac003, atb910) VALUES ({C_KEY}, '单509C腿宿主', {C910}) RETURNING atc900")
ok("S0", f"tc90 C 腿夹具 atc900={C_KEY}(带 atb910={C910}·tc92 非空列缺省链源)", r.splitlines()[0].strip() == str(C_KEY), f"ins={r[:40]}")
r = pg(f"INSERT INTO tb91 (atb910) VALUES ({R910}) RETURNING atb910")
ok("S0", f"tb91 R 腿夹具 atb910={R910}(纯主键最小插·aae011=NULL 基线)", r.splitlines()[0].strip() == str(R910), f"ins={r[:40]}")
r = pg(f"INSERT INTO tb91 (atb910) VALUES ({C910}) RETURNING atb910")
ok("S0", f"tb91 C 腿夹具 atb910={C910}(纯主键最小插·aae011=NULL 基线)", r.splitlines()[0].strip() == str(C910), f"ins={r[:40]}")

# ═══ T 腿·刀面① /proc PKG_IMP_FZ.PRC_COMMIT_TC90_IMP(带经办/缺键 两态同断) ═══
# 归真数据面: aa95 无 330100 行=aa95 门先拒(probe480 M1/M2 在证)→占位死支写面不可达;
# 行为面断拒式逐字(两态同断=零行为扰动), 占位在证/清零=J 腿字节定谳。
print("\n=== T 腿 commitTc90Imp(刀面①·aa95 门先拒两态同断) ===")
sc, r = post_json("/proc/PKG_IMP_FZ.PRC_COMMIT_TC90_IMP", {"ace100": NET_ACE, "aae011": OPER})
ok("T1", f"commit 带经办 aae011={OPER} 拒式在证(appCode=-1·errMsg 逐字·两态同断)",
   sc == 200 and str(r.get("appCode")) == "-1" and r.get("errMsg") == REJECT_MSG,
   f"HTTP={sc} resp={json.dumps(r, ensure_ascii=False)[:120]}")
sc, r = post_json("/proc/PKG_IMP_FZ.PRC_COMMIT_TC90_IMP", {"ace100": NET_ACE})
ok("T2", "commit 缺键 aae011 同拒(缺键分态·两态同断=修前 ?: '9999' 与修后 null 在门前无行为差)",
   sc == 200 and str(r.get("appCode")) == "-1" and r.get("errMsg") == REJECT_MSG,
   f"HTTP={sc} resp={json.dumps(r, ensure_ascii=False)[:120]}")

# ═══ R 腿·刀面② tdbf reCommit 直调(no-op 行为面两态同断·载荷空 null 不造数链) ═══
print("\n=== R 腿 tdbf reCommit(刀面②·前端零调用方=API 直调) ===")
TODAY_FIX = {"aae001": 202801, "aae002": 202812}
sc, r = post_json(req_code(REQ_RECOMMIT),
                  {"tc90": {"atc900": R_KEY}, "tb91": {"atb910": R910},
                   "tc9e": dict(TODAY_FIX), "aae011": OPER})
rc = (r.get("reCommit") or {}) if isinstance(r, dict) else {}
tfmx = rc.get("tfmx") or {}
ok("R1", f"reCommit 带经办业务态应答(tfmx.appCode=1+bodyDisabled no-op 形在证·两态同断)",
   sc == 200 and rc.get("atc900") == R_KEY and str(tfmx.get("appCode")) == "1"
   and (tfmx.get("detail") or {}).get("bodyDisabled") is True,
   f"HTTP={sc} resp={json.dumps(r, ensure_ascii=False)[:160]}")
sc, r = post_json(req_code(REQ_RECOMMIT),
                  {"tc90": {"atc900": R_KEY}, "tb91": {"atb910": R910},
                   "tc9e": dict(TODAY_FIX)})
rc = (r.get("reCommit") or {}) if isinstance(r, dict) else {}
tfmx = rc.get("tfmx") or {}
row = pg(f"SELECT COALESCE(aae011,'<NULL>') FROM tb91 WHERE atb910={R910}")
ok("R2", "reCommit 缺键同应答+tb91 夹具行 aae011 维持 NULL(零写面在证·String? 透传链 null 不造数)",
   sc == 200 and str(tfmx.get("appCode")) == "1" and row == "<NULL>",
   f"HTTP={sc} aae011={row} resp={json.dumps(r, ensure_ascii=False)[:120]}")

# ═══ C 腿·刀面④ tdbc saveUpdate 直调(tc92_list 审计行 aae011 分态·最强分态=载荷空) ═══
print("\n=== C 腿 tdbc saveUpdate(刀面④·前端零调用方=API 直调) ===")
sc, r = post_json(req_code(REQ_SAVEUPDATE),
                  {"tc90": {"atc900": C_KEY, "atc90c": "2028-01-01"},
                   "tc92": {"atc900": C_KEY, "atc90c_": "2028-02-01"},
                   "aae011": OPER})
cs = (r.get("changeSaved") or {}) if isinstance(r, dict) else {}
ok("C1", f"saveUpdate 带经办业务态应答(auditedFields={cs.get('auditedFields')})",
   sc == 200 and cs.get("atc900") == C_KEY and (cs.get("auditedFields") or 0) >= 1,
   f"HTTP={sc} resp={json.dumps(r, ensure_ascii=False)[:140]}")
row1 = pg(f"SELECT bgzd, COALESCE(bgh,'<NULL>'), COALESCE(aae011,'<NULL>') FROM tc92_list "
          f"WHERE atc900={C_KEY} ORDER BY id LIMIT 1")
if RED:
    ok("C2", f"红腿·tc92_list 审计行占位在证(刀面④病灶·修前 :247 无条件 '9999'·bgzd={row1.split('|')[0] if row1 else '-'})",
       row1.endswith("|9999"), f"row={row1}", "🚨预期红")
else:
    ok("C2", f"tc92_list 审计行 aae011='{OPER}' 落库(刀面④硬门·顶层透传行)",
       row1.endswith(f"|{OPER}"), f"row={row1}")
# C3 载荷空对照腿(最强分态: 修前无条件 '9999'/修后 NULL 不造数)
sc, r = post_json(req_code(REQ_SAVEUPDATE),
                  {"tc90": {"atc900": C_KEY, "atc90c": "2028-03-01"},
                   "tc92": {"atc900": C_KEY, "atc90c_": "2028-04-01"}})
cs = (r.get("changeSaved") or {}) if isinstance(r, dict) else {}
n_list = pg(f"SELECT count(*) FROM tc92_list WHERE atc900={C_KEY}")
last11 = pg(f"SELECT COALESCE(aae011,'<NULL>') FROM tc92_list WHERE atc900={C_KEY} "
            f"ORDER BY id DESC LIMIT 1") if n_list and n_list != "0" else "<无行>"
if RED:
    n9999 = pg(f"SELECT count(*) FROM tc92_list WHERE atc900={C_KEY} AND aae011='9999'")
    ok("C3", f"红腿·载荷空亦占位(修前硬编码无条件在证·'9999' 行数={n9999}/{n_list})",
       (cs.get("auditedFields") or 0) >= 1 and n9999 == n_list and last11 == "9999",
       f"rows={n_list} last={last11}", "🚨预期红")
else:
    n_null = pg(f"SELECT count(*) FROM tc92_list WHERE atc900={C_KEY} AND aae011 IS NULL")
    ok("C3", f"载荷空→NULL 不造数(单文令最强分态在证·NULL 行数={n_null}/{n_list})",
       (cs.get("auditedFields") or 0) >= 1 and n_null == "1" and last11 == "<NULL>",
       f"rows={n_list} last={last11}")

# ═══ J 腿·罐常量池四 class 字节实证(刀①②④ 分态+刀面③零刀如实) ═══
print("\n=== J 腿 jar 常量池(四 class) ===")
JAR = os.environ.get("JAR509") or ("work/ddcp509_9999/red_a9aaf1cc_standalone.jar" if RED
                                   else "rcpq-web/build/libs/rcpq-web.jar")
CLASSES = [  # 内层 rcpq-service.jar 条目路径(外层=BOOT-INF/lib/rcpq-service.jar)
    # 刀①= TdcTc90ImpCommitProc.class 顶层类(同 .kt 文件另一顶层类·独立 .class 文件;
    # r1 课: 误扫 TdcTc90ImpCases.class 大类=假红·该类常量池无此字面量)
    "com/jlrc/rcpq/service/td/TdcTc90ImpCommitProc.class",
    "com/jlrc/rcpq/service/td/TdbfAuditCases.class",
    "com/jlrc/rcpq/service/td/TdbcChangeCases.class",
]
AZ = "com/jlrc/rcpq/service/az/AzCases.class"
try:
    import io
    hits = {}
    with zipfile.ZipFile(JAR) as z:  # 双层: 服务类在嵌套 jar BOOT-INF/lib/rcpq-service.jar
        inner = zipfile.ZipFile(io.BytesIO(z.read("BOOT-INF/lib/rcpq-service.jar")))
        for c in CLASSES + [AZ]:
            hits[c.rsplit("/", 1)[-1]] = b"9999" in inner.read(c)
    if RED:
        ok("J1", "红腿·刀①②④ 三 class 常量池占位全在(病灶字节实证)",
           all(hits[c.rsplit('/', 1)[-1]] for c in CLASSES), f"jar={JAR} hits={hits}", "🚨预期红")
        ok("J2", "红腿·AzCases 常量池占位在证(刀面③引用谱现行·零刀候裁对象)",
           hits["AzCases.class"], f"hits={hits}", "🚨预期红")
    else:
        ok("J1", "绿腿·刀①②④ 三 class 常量池占位全零(占位清零·注释不入 class)",
           len(hits) == 4 and not any(hits[c.rsplit('/', 1)[-1]] for c in CLASSES),
           f"jar={JAR} hits={hits}")
        ok("J2", "绿腿·AzCases '9999'=0 清零在证(单512 刀③落刀随动勘正·全池清零终态)",
           not hits["AzCases.class"], f"hits={hits}")
except Exception as e:
    ok("J1", "jar 常量池读异常(FAIL·如实申报)", False, f"jar={JAR} err={type(e).__name__}:{str(e)[:120]}")
    ok("J2", "jar 常量池读异常(FAIL·如实申报)", False, f"jar={JAR} err={type(e).__name__}:{str(e)[:120]}")

# ═══ C 段夹具全链自清(tc92_list→tc92→tb91→tc90·恰行断言残 0) ═══
print("\n=== C 段夹具自清 ===")
n_list = pg(f"SELECT count(*) FROM tc92_list WHERE atc900 IN ({R_KEY},{C_KEY})")
n_92 = pg(f"SELECT count(*) FROM tc92 WHERE atc900 IN ({R_KEY},{C_KEY})")
n_91 = pg(f"SELECT count(*) FROM tb91 WHERE atb910 IN ({R910},{C910})")
n_90 = pg(f"SELECT count(*) FROM tc90 WHERE atc900 IN ({R_KEY},{C_KEY})")
cleanup()
resid = pg(f"SELECT (SELECT count(*) FROM tc90 WHERE atc900 IN ({R_KEY},{C_KEY}))"
           f"||'/'||(SELECT count(*) FROM tb91 WHERE atb910 IN ({R910},{C910}))"
           f"||'/'||(SELECT count(*) FROM tc92 WHERE atc900 IN ({R_KEY},{C_KEY}))"
           f"||'/'||(SELECT count(*) FROM tc92_list WHERE atc900 IN ({R_KEY},{C_KEY}))")
ok("C1x", f"夹具全链自清(本跑 tc92_list={n_list}/tc92={n_92}/tb91={n_91}/tc90={n_90}·显式域自产行自清)",
   resid == "0/0/0/0", f"resid={resid}")

print(f"\n== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
