#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui512_diag.py — 单512 AzCases TEST_USER_AAE011('9999')三引用透传归真 红绿对照探针。

刀面(todo 20261225-512·回执 557 验收 §12 候裁①批准·全池清零终态令): AzCases.kt
  TEST_USER_AAE011="9999"(修前 :576·单510 刀后行漂·单文锚 :553)三引用改形——
  ①saveUnitTree :74→rebuildUnitChildIndex(ab01.parentid, operator) 形参 String?
  ②auditAb06(现 :415 setField)→operator 形参 ③auditAc06Field(现 :443 setField)→operator
  形参——网关三路由(InteractionGatewayController azaa_azaaService.update/azab_azabService
  .update/azbb_azbbService.update)顶层 body["aae011"] 透传(单494 :592/单508 刀①/单509
  刀②④ 同族形)。const 本体同刀删除(单508 刀③先例·全池清零终态·勿留半清态)。
调用谱考据(申报·回执随附): saveUnitTree←:728←approval.js :251/:301 体已带顶层
  aae011=oper.aae011+probe347 W2 体带 aae011='jiaq'=全调用方带键零破坏; auditUnitUpdate←
  :730(REQ-azab_cont-ab01Store-save·ui510 同码); auditPersonUpdate←:758(REQ-azbb_cont-
  ac01Store-save)。nullability 分岔: ab06/ac06 aae011 YES(载荷空=null 落列=不造数形)·
  ab01_child.aae011 NOT NULL→①刀缺键=23502 报错回滚(勿兜占位唯一忠实形·f9 裁定同意)。
腿设计:
  A 腿(azaa 树保存·rebuild 硬门): 夹具父(ab01 id='900512'+39零·aab001=190051201·parentid
    NULL=walk-up 根)+夹具子(id='900512001'+36零·aab001=190051202·显式键域零 seq 消耗)
    →REQ-azaa_cont-ab01Store-Update merge 支→ab01_child root=夹具父 恰 2 行(父 lv1+子 lv2):
    真经办腿 aae011='jiaq'(红='9999')+缺键腿(红='9999' 落列/绿=23502 报错+整事务回滚
    aab004 哨兵不落=行为级忠实锚·f9 裁定增设)。
  B 腿(azab 审核真经办+缺键): 夹具 ab01 aab001=190051211→REQ-azab_cont-ab01Store-save
    →ab06 行 aae011: 真经办='jiaq'(红='9999')/缺键=IS NULL(红='9999')(ab06 YES 落列)。
  C 腿(azbb 同形): 夹具 ac01 aac001=190051221(ui345 先例列形)→REQ-azbb_cont-ac01Store-save
    →ac06 行 aae011 同 B 分态。
  J 腿(罐字节·双层 zip BOOT-INF/lib/rcpq-service.jar): TEST_USER_AAE011 标识串全服务罐
    绝迹(红=AzCases+AzCases$Companion 双 class 在证·f9 裁定 J 腿=标识串全罐绝迹)+AzCases
    .class '9999' 计数(红≥1/绿=0)。
夹具: ab01 父/子+审核行+ac01 一行(全显式 1e7/9e8 id 键域零 seq 消耗·自插自清残 0);
  wb_audit_log 网关行=业务留痕不回滚(常设授权形·如实申报)。
用法: ui512_diag.py [BASE] [RUN] [PGMODE local|ssh70] [--red]
"""
import json, os, shlex, subprocess, sys, zipfile, io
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

print(f"# BASE={BASE} run={RUN} pg={PGMODE} mode={MODE} script=ui512_diag.py TS={TS}")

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

# 夹具键(显式域零 seq 消耗·自插自清)
PID = "900512" + "0" * 39            # 夹具父树 id(45 位·parentid NULL=walk-up 根)
CID = "900512001" + "0" * 36         # 夹具子树 id(45 位)
P_AAB, C_AAB = 190051201, 190051202  # 父/子 aab001(1e7 显式域)
B_AAB = 190051211                    # azab 审核夹具 ab01
C_AAC = 190051221                    # azbb 审核夹具 ac01
OPR = "jiaq"
REQ_AZAA = "/interaction/" + urllib.parse.quote("REQ-azaa_cont-ab01Store-Update")
REQ_AZAB = "/interaction/" + urllib.parse.quote("REQ-azab_cont-ab01Store-save")
REQ_AZBB = "/interaction/" + urllib.parse.quote("REQ-azbb_cont-ac01Store-save")

def cleanup():
    pg(f"DELETE FROM ab01_child WHERE root='{PID}'")
    pg(f"DELETE FROM ab01 WHERE aab001 IN ({P_AAB},{C_AAB},{B_AAB})")
    pg(f"DELETE FROM ab06 WHERE aab001={B_AAB}")
    pg(f"DELETE FROM ac06 WHERE aac001={C_AAC}")
    pg(f"DELETE FROM ac01 WHERE aac001={C_AAC}")
    return pg(f"SELECT (SELECT count(*) FROM ab01 WHERE aab001 IN ({P_AAB},{C_AAB},{B_AAB}))"
              f"||'/'||(SELECT count(*) FROM ab01_child WHERE root='{PID}')"
              f"||'/'||(SELECT count(*) FROM ab06 WHERE aab001={B_AAB})"
              f"||'/'||(SELECT count(*) FROM ac06 WHERE aac001={C_AAC})"
              f"||'/'||(SELECT count(*) FROM ac01 WHERE aac001={C_AAC})")

# ═══ C0 护栏前置: 夹具域零残留+夹具落位 ═══
print("\n=== C0 护栏前置 ===")
r0 = cleanup()
ok("C0", "夹具域起跑零残留(ab01×3/ab01_child/ab06/ac06/ac01)", r0 == "0/0/0/0/0", f"resid={r0}")
pg(f"INSERT INTO ab01 (aab001, id, parentid, aab004, haschild, isvalid) VALUES ({P_AAB}, '{PID}', NULL, '单512夹具父{RUN}', 'false', 'true')")
pg(f"INSERT INTO ab01 (aab001, id, parentid, aab004, haschild, isvalid) VALUES ({C_AAB}, '{CID}', '{PID}', 'PRE512', 'false', 'true')")
pg(f"INSERT INTO ab01 (aab001, aab004) VALUES ({B_AAB}, '单512夹具审核{RUN}')")
r_ac = pg(f"INSERT INTO ac01 (aac001, aac003, aae00b, bae_void) VALUES ({C_AAC}, '单512夹具人员', 'FX512A', '0')")
fx = pg(f"SELECT count(*) FROM ab01 WHERE aab001 IN ({P_AAB},{C_AAB},{B_AAB})")
fxac = pg(f"SELECT count(*) FROM ac01 WHERE aac001={C_AAC}")
ok("C0b", "夹具四行落位(ab01×3+ac01×1·显式键域)", fx == "3" and fxac == "1", f"ab01={fx} ac01={fxac}")

# ═══ A 腿·azaa 树保存 rebuild 硬门(merge 支·零 seq 消耗) ═══
print("\n=== A 腿 azaa 树保存(REQ-azaa Update·ab01_child aae011) ===")
child_row = {"aab001": str(C_AAB), "id": CID, "ordernum": CID, "parentid": PID,
             "isvalid": "true", "haschild": "false", "aab004": "NEW512A"}
sc, body = post_json(REQ_AZAA, {"rows": [child_row], "aae011": OPR})
rows_a = pg(f"SELECT lv, aab001::bigint, aae011 FROM ab01_child WHERE root='{PID}' ORDER BY lv")
EXP_OP = "9999" if RED else "jiaq"
ok("A1", "真经办硬门: ab01_child 恰 2 行(父 lv1+子 lv2) aae011='" + EXP_OP + "'",
   sc == 200 and rows_a == f"1|{P_AAB}|{EXP_OP}\n2|{C_AAB}|{EXP_OP}",
   f"HTTP={sc} rows={rows_a!r}", "🚨预期红" if RED else "")

print("\n=== A2 缺键腿(载荷无 aae011·f9 裁定增设红证) ===")
child_row2 = dict(child_row, aab004="NEW512B")
sc, body = post_json(REQ_AZAA, {"rows": [child_row2]})   # 无 aae011 键
err = body.get("error") if isinstance(body, dict) else None
sentinel = pg(f"SELECT aab004 FROM ab01 WHERE aab001={C_AAB}")
n_child = pg(f"SELECT count(*) FROM ab01_child WHERE root='{PID}'")
if RED:
    ok("A2", "红腿·缺键腿: '9999' 照落(占位兜底在证)+载荷写穿 aab004=NEW512B",
       sc == 200 and err is None and sentinel == "NEW512B" and n_child == "2",
       f"HTTP={sc} err={err} 哨兵={sentinel!r} n={n_child}", "🚨预期红")
else:
    ok("A2", "绿腿·缺键=23502 报错回滚(勿兜占位忠实形): error 透出+哨兵不落+行数保持",
       (err is not None or sc >= 400) and sentinel == "NEW512A",
       f"HTTP={sc} err={(err or '')[:80]} 哨兵={sentinel!r}(回滚=NEW512A) n={n_child}")

# ═══ B 腿·azab 单位审核(REQ-azab save·ab06 aae011) ═══
print("\n=== B 腿 azab 单位审核(ab06 aae011) ===")
sc, body = post_json(REQ_AZAB, {"rows": [{"aab001": str(B_AAB), "aab004": "NEW512C"}], "aae011": OPR})
audf = (body.get("audited") or {}).get("auditedFields", "?")
op_b = pg(f"SELECT coalesce(aae011,'<NULL>') FROM ab06 WHERE aab001={B_AAB} AND aae0b1='aab004' ORDER BY id DESC LIMIT 1")
ok("B1", "真经办硬门: auditedFields=1+ab06 aae011='jiaq'(红='9999')",
   sc == 200 and audf == 1 and op_b == ("9999" if RED else "jiaq"),
   f"HTTP={sc} audf={audf} op={op_b!r}", "🚨预期红" if RED else "")

print("\n=== B2 缺键腿(ab06 YES 落列=IS NULL/红='9999') ===")
sc, body = post_json(REQ_AZAB, {"rows": [{"aab001": str(B_AAB), "aab004": "NEW512D"}]})  # 无 aae011
audf = (body.get("audited") or {}).get("auditedFields", "?")
op_b2 = pg(f"SELECT coalesce(aae011,'<NULL>') FROM ab06 WHERE aab001={B_AAB} AND aae0b1='aab004' ORDER BY id DESC LIMIT 1")
ok("B2", "缺键腿: ab06 aae011=" + ("'9999'(占位在证)" if RED else "<NULL>(不造数落列)"),
   sc == 200 and audf == 1 and op_b2 == ("9999" if RED else "<NULL>"),
   f"HTTP={sc} audf={audf} op={op_b2!r}", "🚨预期红" if RED else "")

# ═══ C 腿·azbb 人员审核(REQ-azbb save·ac06 aae011) ═══
print("\n=== C 腿 azbb 人员审核(ac06 aae011) ===")
sc, body = post_json(REQ_AZBB, {"rows": [{"aac001": str(C_AAC), "aac003": "单512新名"}], "aae011": OPR})
audf = (body.get("audited") or {}).get("auditedFields", "?")
op_c = pg(f"SELECT coalesce(aae011,'<NULL>') FROM ac06 WHERE aac001={C_AAC} AND aae0b1='aac003' ORDER BY id DESC LIMIT 1")
ok("C1", "真经办硬门: auditedFields=1+ac06 aae011='jiaq'(红='9999')",
   sc == 200 and audf == 1 and op_c == ("9999" if RED else "jiaq"),
   f"HTTP={sc} audf={audf} op={op_c!r}", "🚨预期红" if RED else "")

print("\n=== C2 缺键腿(ac06 YES 落列=IS NULL/红='9999') ===")
sc, body = post_json(REQ_AZBB, {"rows": [{"aac001": str(C_AAC), "aac003": "单512新名B"}]})  # 无 aae011
audf = (body.get("audited") or {}).get("auditedFields", "?")
op_c2 = pg(f"SELECT coalesce(aae011,'<NULL>') FROM ac06 WHERE aac001={C_AAC} AND aae0b1='aac003' ORDER BY id DESC LIMIT 1")
ok("C2", "缺键腿: ac06 aae011=" + ("'9999'(占位在证)" if RED else "<NULL>(不造数落列)"),
   sc == 200 and audf == 1 and op_c2 == ("9999" if RED else "<NULL>"),
   f"HTTP={sc} audf={audf} op={op_c2!r}", "🚨预期红" if RED else "")

# ═══ J 腿·罐字节(TEST_USER_AAE011 标识串全服务罐绝迹+9999 计数) ═══
print("\n=== J 腿 jar 字节(AzCases/Companion·TEST_USER_AAE011 全罐绝迹) ===")
JAR = os.environ.get("JAR512") or ("work/ddcp512/red_235b8b7a_standalone.jar" if RED
                                   else "rcpq-web/build/libs/rcpq-web.jar")
try:
    with zipfile.ZipFile(JAR) as z:  # 双层: 服务类在嵌套 jar BOOT-INF/lib/rcpq-service.jar
        inner = zipfile.ZipFile(io.BytesIO(z.read("BOOT-INF/lib/rcpq-service.jar")))
    az = inner.read("com/jlrc/rcpq/service/az/AzCases.class")
    hits = [n for n in inner.namelist() if n.endswith(".class") and b"TEST_USER_AAE011" in inner.read(n)]
    if RED:
        ok("J1", "红腿·修前字节: TEST_USER_AAE011 双 class 在证(AzCases+Companion)+'9999'≥1",
           len(hits) == 2 and az.count(b"9999") >= 1,
           f"jar={JAR} hits={len(hits)} 9999={az.count(b'9999')}", "🚨预期红")
    else:
        ok("J1", "绿腿·全池清零: TEST_USER_AAE011 全服务罐绝迹+AzCases '9999'=0",
           not hits and az.count(b"9999") == 0,
           f"jar={JAR} hits={hits or 'NONE'} 9999={az.count(b'9999')}")
except Exception as e:
    ok("J1", "J 腿执行异常(如实报 FAIL)", False, f"{type(e).__name__}: {e}")

# ═══ C1x 清场: 夹具域自产行 DELETE 残 0(audit 网关行=业务留痕不回滚·申报) ═══
print("\n=== C1x 清场 ===")
r1 = cleanup()
ok("C1x", "夹具域清场残 0(ab01×3/ab01_child/ab06/ac06/ac01)", r1 == "0/0/0/0/0", f"resid={r1}")

print(f"\n═══ ui512 结果: PASS {NP} / FAIL {NF} · mode={MODE} ═══")
sys.exit(1 if NF else 0)
