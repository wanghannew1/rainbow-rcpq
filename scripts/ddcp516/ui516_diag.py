#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui516_diag.py — 单516 aae017/019/020/022 四键占位透传归真 六站点红绿对照探针(回执561 A案裁定)。

占位性质考据(单513 普查转正): 四键占位=translator 造数(TODO 注释「接入 Spring Security 后替换」
  AzCases/TdaProtocolCases 自证)·旧 proc 无此占位。修前形态六站点:
  ① TdcTc90ImpCommitProc(修前四 fallback ?: "测试用户"/"00000000"/"彩虹人才试点"/"120114"→缺键=null)
    +commitTc90Imp 签名四参 String? 放宽——T 腿=/proc PKG_IMP_FZ.PRC_COMMIT_TC90_IMP 直调;
    aa95 门先拒=写面不可达占位死支(单509 在证·ui509 T 腿同码 NET_ACE)·行为面两态同断,
    占位在证=J 腿字节定谳;
  ② TdbcChangeCases.applyUser(修前四键字面量→形参)+saveUpdate 第 4-7 参+网关透传
    ——D 腿=REQ-c00760bbc00541bdac64461b4b833848 直调(前端零调用方·ui509 同码)·tc92_list 审计行四键分态;
  ③ AzCases.auditAb06/auditAc06Field(修前 TEST_USER_AAE017/019/020 const→形参 017/019/020;
    ab06/ac06 无 aae022 列考据=三键)+auditUnitUpdate/auditPersonUpdate 签名链+网关 azab/azbb
    两支三键透传+consts 本体同刀删除——A 腿=REQ-azab_cont-ab01Store-save→ab06·
    B 腿=REQ-azbb_cont-ac01Store-save→ac06(ui512 同码)·各带载荷空对照腿;
  ④ TdbeTdblCases.transferApply(修前 tb91 四键字面量→第 6-9 参)+网关透传
    ——E 腿=REQ-tdbe_dialog_query-save 直调(前端零调用方·ui508 同码)·tb91 调转行四键分态;
  ⑤ TdaProtocolCases.commitAgreement(修前 tb93 四键 TEST[...]→第 6-9 参)+TEST map 本体删除
    ——G 腿=REQ-tdaa_cont-Save→Commit(ui494/ui508 同链·tb90/tb91/tb93 真通道 SEQ 发号)·
    tb93 创建支四键分态+载荷空对照(第二协议号新建 tb93 行);
  ⑥ TdboAjaxCase.doAjax(修前默认形参 "00000000"=网关不传恒火→String?)+网关补传
    ——H 腿=AJAX-tdbo_tdboAjax 直调·tc90.aae013 串尾分态(带键=';'+真值+':'+旧日期/缺键=null→
    PG || null 传播 aae013 整串置 NULL=承载形忠实)。
前端触发面(单516 同刀·api.operAae() 五键展开·salary.js 四点先例形): unitagr.js(站点⑤ Save/Commit)/
  unitfile.js(站点③ azab)/approval.js(561 A案点名·azaa 族网关只读 aae011=零服务端行为面如实申报)。
J 腿: zip 双层读罐(BOOT-INF/lib/rcpq-service.jar·单508 恒形)六 class 占位字节分态——
  红=恰预期命中集(四全键 class×4+AzCases 三键+TdboAjaxCase 唯 00000000)/绿=全绝零杂散(双罐预扫描定形)。
夹具: ab01×2(azab 审核宿主+G 腿单位)+ac01×1(azbb 宿主)+tc90×3(D 腿宿主带 atb910 链/E 腿宿主/
  H 腿宿主带 aae013)+tb91×1(D 腿 atb910 链源·ui509 r1 23502 课)·G 腿 tb90/tb91/tb93 真通道
  SEQ 发号(自产行·508 先例形)·显式键域零 seq 消耗·测毕夹具域全链 DELETE 残 0。
写面报备: 夹具域自产行自插自清+REQ 业务腿 audit 留痕不回滚(12-23 常设授权形)+E/G 腿真通道发号;
  零 DDL·aa95 净域零写面(T 腿门先拒)。
用法: ui516_diag.py [BASE] [RUN] [PGMODE local|ssh70] [--red]
"""
import json, os, shlex, subprocess, sys, time, zipfile, io, hashlib
import urllib.parse, urllib.request
from datetime import datetime

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
__import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
bauth.burllib(BASE)  # 单585 改④: cookie-jar opener 登录(既有 urlopen 调用形零变)
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "local"
RED = "--red" in sys.argv
MODE = "red" if RED else "green"
TS = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

print(f"# BASE={BASE} run={RUN} pg={PGMODE} mode={MODE} script=ui516_diag.py TS={TS}")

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

# ── 透传真值(api.js DEFAULT_OPER 同源同值=前端 operAae() wire 真形) ──
OPER = "jiaq"
K17, K19, K20, K22 = "4101", "贾悫", "吉林省彩虹人才开发咨询服务有限公司", "410100000000"
# 修前占位四值(translator 造数)
P17, P19, P20, P22 = "测试用户", "00000000", "彩虹人才试点", "120114"

B_AAB = 190051611            # azab 审核夹具 ab01
C_AAC = 190051621            # azbb 审核夹具 ac01
D_KEY, D910 = 900051601, 500051601   # tdbc 腿宿主 tc90 + atb910 链源 tb91
E_KEY = 900051602            # tdbe 腿宿主 tc90(atb930=900051619)
H_KEY = 900051603            # tdbo 腿宿主 tc90(aae013='FX516')
G_UNIT, NAME_G = 19051601, "单516夹具单位"
E_TARGET = "单516调转目标单元"
NET_ACE = "999999"           # T 腿净域批次号(ui509 同码·aa95 门先拒=零写面)
REJECT_MSG = "未查询到社保异动参数。"
REQ_TDDBC = "REQ-c00760bbc00541bdac64461b4b833848"
REQ_TDAA_SAVE, REQ_TDAA_COMMIT = "REQ-tdaa_cont-Save", "REQ-tdaa_cont-Commit"
TODAY = datetime.now().strftime("%Y-%m-%d")
NOWTS = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")

# ═══ C0 护栏前置: 夹具域零残留(夹具自足·防上轮残行搅局) ═══
print("\n=== C0 护栏前置 ===")
def cleanup():
    pg(f"DELETE FROM tb93 WHERE aab001={G_UNIT}")
    pg(f"DELETE FROM tb91 WHERE atb91z IN (SELECT atb900 FROM tb90 WHERE aab001={G_UNIT}) OR atb91z={E_KEY}")
    pg(f"DELETE FROM tb90 WHERE aab001={G_UNIT}")
    pg(f"DELETE FROM ab06 WHERE aab001={B_AAB}")
    pg(f"DELETE FROM ac06 WHERE aac001={C_AAC}")
    pg(f"DELETE FROM ac01 WHERE aac001={C_AAC}")
    pg(f"DELETE FROM ab01 WHERE aab001 IN ({B_AAB},{G_UNIT})")
    pg(f"DELETE FROM tc92_list WHERE atc900={D_KEY}")
    pg(f"DELETE FROM tc92 WHERE atc900={D_KEY}")
    pg(f"DELETE FROM tb91 WHERE atb910={D910}")
    pg(f"DELETE FROM tc90 WHERE atc900 IN ({D_KEY},{E_KEY},{H_KEY})")
    return pg(f"SELECT (SELECT count(*) FROM ab01 WHERE aab001 IN ({B_AAB},{G_UNIT}))"
              f"||'/'||(SELECT count(*) FROM ab06 WHERE aab001={B_AAB})"
              f"||'/'||(SELECT count(*) FROM ac01 WHERE aac001={C_AAC})"
              f"||'/'||(SELECT count(*) FROM ac06 WHERE aac001={C_AAC})"
              f"||'/'||(SELECT count(*) FROM tc90 WHERE atc900 IN ({D_KEY},{E_KEY},{H_KEY}))"
              f"||'/'||(SELECT count(*) FROM tb91 WHERE atb910={D910} OR atb91z={E_KEY})"
              f"||'/'||(SELECT count(*) FROM tc92 WHERE atc900={D_KEY})"
              f"||'/'||(SELECT count(*) FROM tc92_list WHERE atc900={D_KEY})"
              f"||'/'||(SELECT count(*) FROM tb90 WHERE aab001={G_UNIT})"
              f"||'/'||(SELECT count(*) FROM tb93 WHERE aab001={G_UNIT})")
r0 = cleanup()
ok("C0", "夹具域起跑零残留(ab01×2/ab06/ac01/ac06/tc90×3/tb91×2/tc92/tc92_list/tb90/tb93)",
   r0 == "0/0/0/0/0/0/0/0/0/0", f"resid={r0}")

# ═══ S0 夹具自插 ═══
print("\n=== S0 夹具自插 ===")
pg(f"INSERT INTO ab01 (aab001, aab004) VALUES ({B_AAB}, '单516夹具审核{RUN}')")
pg(f"INSERT INTO ac01 (aac001, aac003, aae00b, bae_void) VALUES ({C_AAC}, '单516夹具人员', 'FX516A', '0')")
pg(f"INSERT INTO ab01 (aab001, aab004) VALUES ({G_UNIT}, '{NAME_G}{RUN}')")
r = pg(f"INSERT INTO tc90 (atc900, aac003, atb910) VALUES ({D_KEY}, '单516D腿宿主', {D910}) RETURNING atc900")
ok("S0a", f"tc90 D 腿夹具 atc900={D_KEY}(带 atb910={D910}·tc92 非空列缺省链源)", r.splitlines()[0].strip() == str(D_KEY), f"ins={r[:40]}")
r = pg(f"INSERT INTO tb91 (atb910) VALUES ({D910}) RETURNING atb910")
ok("S0b", f"tb91 链源夹具 atb910={D910}(纯主键最小插·四键 NULL 基线)", r.splitlines()[0].strip() == str(D910), f"ins={r[:40]}")
r = pg(f"INSERT INTO tc90 (atc900, atb930, atc90x, aac003) VALUES ({E_KEY}, 900051619, '单516源单元', '单516调转员') RETURNING atc900")
ok("S0c", f"tc90 E 腿夹具 atc900={E_KEY}(tdbe 腿宿主·atb930 显式域)", r.splitlines()[0].strip() == str(E_KEY), f"ins={r[:40]}")
r = pg(f"INSERT INTO tc90 (atc900, aac003, aae013) VALUES ({H_KEY}, '单516H腿宿主', 'FX516') RETURNING atc900")
ok("S0d", f"tc90 H 腿夹具 atc900={H_KEY}(aae013='FX516' 基值)", r.splitlines()[0].strip() == str(H_KEY), f"ins={r[:40]}")
fx = pg(f"SELECT (SELECT count(*) FROM ab01 WHERE aab001 IN ({B_AAB},{G_UNIT}))"
        f"||'/'||(SELECT count(*) FROM ac01 WHERE aac001={C_AAC})")
ok("C0b", "夹具落位(ab01×2+ac01×1·显式键域)", fx == "2/1", f"ab01/ac01={fx}")

# ═══ T 腿·站点① /proc PKG_IMP_FZ.PRC_COMMIT_TC90_IMP(四键带/缺 两态同断·死支在证) ═══
print("\n=== T 腿 commitTc90Imp(站点①·aa95 门先拒两态同断) ===")
sc, r = post_json("/proc/PKG_IMP_FZ.PRC_COMMIT_TC90_IMP",
                  {"ace100": NET_ACE, "aae011": OPER, "aae017": K17, "aae019": K19, "aae020": K20, "aae022": K22})
ok("T1", "commit 五键全带拒式在证(appCode=-1·errMsg 逐字·两态同断=死支零写面)",
   sc == 200 and str(r.get("appCode")) == "-1" and r.get("errMsg") == REJECT_MSG,
   f"HTTP={sc} resp={json.dumps(r, ensure_ascii=False)[:120]}")
sc, r = post_json("/proc/PKG_IMP_FZ.PRC_COMMIT_TC90_IMP", {"ace100": NET_ACE})
ok("T2", "commit 全缺键同拒(缺键分态·两态同断=修前四 fallback 与修后 null 在门前无行为差)",
   sc == 200 and str(r.get("appCode")) == "-1" and r.get("errMsg") == REJECT_MSG,
   f"HTTP={sc} resp={json.dumps(r, ensure_ascii=False)[:120]}")

# ═══ D 腿·站点② tdbc saveUpdate 直调(tc92_list 审计行四键分态) ═══
print("\n=== D 腿 tdbc saveUpdate(站点②·前端零调用方=API 直调) ===")
sc, r = post_json(req_code(REQ_TDDBC),
                  {"tc90": {"atc900": D_KEY, "atc90c": "2028-01-02"},
                   "tc92": {"atc900": D_KEY, "atc90c_": "2028-02-02"},
                   "aae011": OPER, "aae017": K17, "aae019": K19, "aae020": K20, "aae022": K22})
cs = (r.get("changeSaved") or {}) if isinstance(r, dict) else {}
ok("D1", f"saveUpdate 五键全带业务态应答(auditedFields={cs.get('auditedFields')})",
   sc == 200 and cs.get("atc900") == D_KEY and (cs.get("auditedFields") or 0) >= 1,
   f"HTTP={sc} resp={json.dumps(r, ensure_ascii=False)[:140]}")
row = pg(f"SELECT COALESCE(aae017,'<NULL>'),COALESCE(aae019,'<NULL>'),COALESCE(aae020,'<NULL>'),"
         f"COALESCE(aae022,'<NULL>') FROM tc92_list WHERE atc900={D_KEY} ORDER BY id DESC LIMIT 1")
exp = "|".join([P17, P19, P20, P22]) if RED else "|".join([K17, K19, K20, K22])
if RED:
    ok("D2", f"红腿·tc92_list 审计行四键占位在证(站点②病灶·applyUser 修前字面量·row={row})",
       row == exp, f"row={row}", "🚨预期红")
else:
    ok("D2", f"tc92_list 审计行四键真值落库(站点②硬门·网关第 4-7 参透传)", row == exp, f"row={row}")
# D3 载荷空对照腿(最强分态: 修前无条件字面量/修后 null 落列)
sc, r = post_json(req_code(REQ_TDDBC),
                  {"tc90": {"atc900": D_KEY, "atc90c": "2028-03-02"},
                   "tc92": {"atc900": D_KEY, "atc90c_": "2028-04-02"}})
cs = (r.get("changeSaved") or {}) if isinstance(r, dict) else {}
row = pg(f"SELECT COALESCE(aae017,'<NULL>'),COALESCE(aae019,'<NULL>'),COALESCE(aae020,'<NULL>'),"
         f"COALESCE(aae022,'<NULL>') FROM tc92_list WHERE atc900={D_KEY} ORDER BY id DESC LIMIT 1")
exp = "|".join([P17, P19, P20, P22]) if RED else "<NULL>|<NULL>|<NULL>|<NULL>"
if RED:
    ok("D3", f"红腿·载荷空亦占位(修前硬编码无条件在证·row={row})", row == exp,
       f"auditedFields={cs.get('auditedFields')} row={row}", "🚨预期红")
else:
    ok("D3", "载荷空→四键 NULL 落列(单文令最强分态在证·缺键=null 不造数)",
       (cs.get("auditedFields") or 0) >= 1 and row == exp,
       f"auditedFields={cs.get('auditedFields')} row={row}")

# ═══ A 腿·站点③ azab→ab06 审计行三键(无 aae022 考据) ═══
print("\n=== A 腿 azab auditUnitUpdate(站点③·ui512 同码) ===")
sc, r = post_json(req_code("REQ-azab_cont-ab01Store-save"),
                  {"rows": [{"aab001": B_AAB, "aab004": f"单516审核改A{RUN}"}],
                   "aae011": OPER, "aae017": K17, "aae019": K19, "aae020": K20})
au = (r.get("audited") or {}) if isinstance(r, dict) else {}
ok("A1", f"azab 三键带业务态应答(auditedFields={au.get('auditedFields')})",
   sc == 200 and au.get("aab001") == B_AAB and (au.get("auditedFields") or 0) >= 1,
   f"HTTP={sc} resp={json.dumps(r, ensure_ascii=False)[:140]}")
row = pg(f"SELECT COALESCE(aae017,'<NULL>'),COALESCE(aae019,'<NULL>'),COALESCE(aae020,'<NULL>') "
         f"FROM ab06 WHERE aab001={B_AAB} ORDER BY id DESC LIMIT 1")
exp = "|".join([P17, P19, P20]) if RED else "|".join([K17, K19, K20])
if RED:
    ok("A2", f"红腿·ab06 审计行三键占位在证(站点③病灶·TEST_USER const·row={row})", row == exp,
       f"row={row}", "🚨预期红")
else:
    ok("A2", "ab06 审计行三键真值落库(站点③硬门·网关 azab 支三键透传)", row == exp, f"row={row}")
sc, r = post_json(req_code("REQ-azab_cont-ab01Store-save"),
                  {"rows": [{"aab001": B_AAB, "aab004": f"单516审核改B{RUN}"}]})
au = (r.get("audited") or {}) if isinstance(r, dict) else {}
row = pg(f"SELECT COALESCE(aae017,'<NULL>'),COALESCE(aae019,'<NULL>'),COALESCE(aae020,'<NULL>') "
         f"FROM ab06 WHERE aab001={B_AAB} ORDER BY id DESC LIMIT 1")
exp = "|".join([P17, P19, P20]) if RED else "<NULL>|<NULL>|<NULL>"
if RED:
    ok("A3", f"红腿·载荷空亦占位(修前 const 无条件在证·row={row})", row == exp,
       f"auditedFields={au.get('auditedFields')} row={row}", "🚨预期红")
else:
    ok("A3", "载荷空→ab06 三键 NULL 落列(ab06 三键可空考据·缺键=null 不造数)",
       (au.get("auditedFields") or 0) >= 1 and row == exp,
       f"auditedFields={au.get('auditedFields')} row={row}")

# ═══ B 腿·站点③ azbb→ac06 审计行三键 ═══
print("\n=== B 腿 azbb auditPersonUpdate(站点③·ui512/ui514 同码) ===")
sc, r = post_json(req_code("REQ-azbb_cont-ac01Store-save"),
                  {"rows": [{"aac001": C_AAC, "aae00b": f"FX516B{RUN}"}],
                   "aae011": OPER, "aae017": K17, "aae019": K19, "aae020": K20})
au = (r.get("audited") or {}) if isinstance(r, dict) else {}
ok("B1", f"azbb 三键带业务态应答(auditedFields={au.get('auditedFields')})",
   sc == 200 and au.get("aac001") == C_AAC and (au.get("auditedFields") or 0) >= 1,
   f"HTTP={sc} resp={json.dumps(r, ensure_ascii=False)[:140]}")
row = pg(f"SELECT COALESCE(aae017,'<NULL>'),COALESCE(aae019,'<NULL>'),COALESCE(aae020,'<NULL>') "
         f"FROM ac06 WHERE aac001={C_AAC} ORDER BY id DESC LIMIT 1")
exp = "|".join([P17, P19, P20]) if RED else "|".join([K17, K19, K20])
if RED:
    ok("B2", f"红腿·ac06 审计行三键占位在证(站点③病灶·row={row})", row == exp, f"row={row}", "🚨预期红")
else:
    ok("B2", "ac06 审计行三键真值落库(站点③硬门·网关 azbb 支三键透传)", row == exp, f"row={row}")
sc, r = post_json(req_code("REQ-azbb_cont-ac01Store-save"),
                  {"rows": [{"aac001": C_AAC, "aae00b": f"FX516C{RUN}"}]})
au = (r.get("audited") or {}) if isinstance(r, dict) else {}
row = pg(f"SELECT COALESCE(aae017,'<NULL>'),COALESCE(aae019,'<NULL>'),COALESCE(aae020,'<NULL>') "
         f"FROM ac06 WHERE aac001={C_AAC} ORDER BY id DESC LIMIT 1")
exp = "|".join([P17, P19, P20]) if RED else "<NULL>|<NULL>|<NULL>"
if RED:
    ok("B3", f"红腿·载荷空亦占位(修前 const 无条件在证·row={row})", row == exp,
       f"auditedFields={au.get('auditedFields')} row={row}", "🚨预期红")
else:
    ok("B3", "载荷空→ac06 三键 NULL 落列(缺键=null 不造数)",
       (au.get("auditedFields") or 0) >= 1 and row == exp,
       f"auditedFields={au.get('auditedFields')} row={row}")

# ═══ E 腿·站点④ tdbe transferApply 直调(tb91 调转行四键分态) ═══
print("\n=== E 腿 tdbe transferApply(站点④·前端零调用方=API 直调) ===")
sc, r = post_json(req_code("REQ-tdbe_dialog_query-save"),
                  {"atc900s": [E_KEY], "aab001": str(G_UNIT), "aab004": E_TARGET, "time": TODAY,
                   "aae011": OPER, "aae017": K17, "aae019": K19, "aae020": K20, "aae022": K22})
tr = (r.get("transferred") or {}) if isinstance(r, dict) else {}
tr_rows = tr.get("transferred") or []
d910 = tr_rows[0].get("atb910") if tr_rows else None
ok("E1", f"tdbe 五键全带业务态应答(transferred=1+atb910 回显={d910})",
   sc == 200 and len(tr_rows) == 1 and d910 and tr.get("targetUnit") == E_TARGET,
   f"HTTP={sc} resp={json.dumps(r, ensure_ascii=False)[:140]}")
row = pg(f"SELECT atb911, atb912, COALESCE(aae017,'<NULL>'),COALESCE(aae019,'<NULL>'),"
         f"COALESCE(aae020,'<NULL>'),COALESCE(aae022,'<NULL>') FROM tb91 WHERE atb910={d910}")
exp4 = "|".join([P17, P19, P20, P22]) if RED else "|".join([K17, K19, K20, K22])
if RED:
    ok("E2", f"红腿·tb91 调转行四键占位在证(站点④病灶·修前字面量·row={row})",
       row.startswith("24|2|") and row.split("|", 2)[2] == exp4, f"row={row}", "🚨预期红")
else:
    ok("E2", f"tb91 调转行四键真值落库(站点④硬门·atb911='24'/atb912='2'·行号={d910})",
       row.startswith("24|2|") and row.split("|", 2)[2] == exp4, f"row={row}")
r2 = pg(f"SELECT atb90r, COALESCE(atb910::text,'<NULL>') FROM tc90 WHERE atc900={E_KEY}")
ok("E3", f"tc90 转移态回写(atb90r='2'+atb910={d910}·两态同断)", r2 == f"2|{d910}", f"row={r2}")
# E4 载荷空对照腿
sc, r = post_json(req_code("REQ-tdbe_dialog_query-save"),
                  {"atc900s": [E_KEY], "aab001": str(G_UNIT), "aab004": E_TARGET, "time": TODAY})
tr = (r.get("transferred") or {}) if isinstance(r, dict) else {}
tr_rows = tr.get("transferred") or []
d910b = tr_rows[0].get("atb910") if tr_rows else None
row = pg(f"SELECT COALESCE(aae017,'<NULL>'),COALESCE(aae019,'<NULL>'),COALESCE(aae020,'<NULL>'),"
         f"COALESCE(aae022,'<NULL>') FROM tb91 WHERE atb910={d910b}") if d910b else ""
exp = "|".join([P17, P19, P20, P22]) if RED else "<NULL>|<NULL>|<NULL>|<NULL>"
if RED:
    ok("E4", f"红腿·载荷空亦占位(修前硬编码无条件在证·行号={d910b}·row={row})",
       bool(d910b) and row == exp, f"row={row}", "🚨预期红")
else:
    ok("E4", f"载荷空→四键 NULL 落列(tb91 四键可空考据·行号={d910b})",
       bool(d910b) and row == exp, f"row={row}")

# ═══ G 腿·站点⑤ tdaa Save→Commit 真通道(tb93 创建支四键分态) ═══
print("\n=== G 腿 tdaa save+commit(站点⑤·真通道 SEQ 发号·ui494/ui508 同链) ===")
tb90a = {"atb90r": "1", "atb90p": "1", "aae100": "0", "atb905": TODAY, "atb906": TODAY,
         "atb90t": "1", "atb904": "01", "aab001": G_UNIT, "aab004": f"{NAME_G}{RUN}", "aab00a": ""}
tb91a = {"atb911": "11", "atb912": "1",
         "atb913": f"{NAME_G}{RUN}于{TODAY}签订派遣协议，协议类别为【劳务派遣】，请审核",
         "aae036": NOWTS, "atb910": None}
sc, r = post_json(req_code(REQ_TDAA_SAVE),
                  {"tb90": tb90a, "tb91": tb91a, "aae011": OPER, "aae017": K17, "aae019": K19,
                   "aae020": K20, "aae022": K22})
saved = (r.get("saved") or {}) if isinstance(r, dict) else {}
atb900_a, atb910_a = saved.get("atb900"), saved.get("atb910")
ok("G1", f"save 业务态应答(atb900={atb900_a}/atb910={atb910_a})",
   sc == 200 and atb900_a and atb910_a, f"HTTP={sc} resp={json.dumps(r, ensure_ascii=False)[:120]}")
if atb900_a and atb910_a:
    tb90c = dict(tb90a); tb90c["atb900"] = atb900_a
    tb91c = dict(tb91a); tb91c.update({"atb910": atb910_a, "atb91z": atb900_a})
    sc, r = post_json(req_code(REQ_TDAA_COMMIT),
                      {"tb90": tb90c, "tb91": tb91c, "aae011": OPER, "aae017": K17, "aae019": K19,
                       "aae020": K20, "aae022": K22})
    committed = (r.get("committed") or {}) if isinstance(r, dict) else {}
    ok("G2", f"commit 业务态应答(tb93Created={committed.get('tb93Created')})",
       sc == 200 and committed.get("atb900") == atb900_a and committed.get("tb93Created") is True,
       f"HTTP={sc} resp={json.dumps(r, ensure_ascii=False)[:140]}")
    row = pg(f"SELECT COALESCE(aae017,'<NULL>'),COALESCE(aae019,'<NULL>'),COALESCE(aae020,'<NULL>'),"
             f"COALESCE(aae022,'<NULL>') FROM tb93 WHERE aab001={G_UNIT} AND atb900={atb900_a}")
    exp = "|".join([P17, P19, P20, P22]) if RED else "|".join([K17, K19, K20, K22])
    if RED:
        ok("G3", f"红腿·tb93 创建支四键占位在证(站点⑤病灶·TEST map 修前字面量·row={row})",
           row == exp, f"row={row}", "🚨预期红")
    else:
        ok("G3", f"tb93 创建支四键真值落库(站点⑤硬门·第 6-9 参透传·行 atb900={atb900_a})",
           row == exp, f"row={row}")
# G4 载荷空对照(第二协议号新建 tb93 行)
tb90b = dict(tb90a); tb90b["atb904"] = "02"
tb91b = dict(tb91a); tb91b["atb911"] = "12"
sc, r = post_json(req_code(REQ_TDAA_SAVE), {"tb90": tb90b, "tb91": tb91b})
saved2 = (r.get("saved") or {}) if isinstance(r, dict) else {}
atb900_b, atb910_b = saved2.get("atb900"), saved2.get("atb910")
if atb900_b and atb910_b:
    tb90d = dict(tb90b); tb90d["atb900"] = atb900_b
    tb91d = dict(tb91b); tb91d.update({"atb910": atb910_b, "atb91z": atb900_b})
    sc, r = post_json(req_code(REQ_TDAA_COMMIT), {"tb90": tb90d, "tb91": tb91d})
    committed2 = (r.get("committed") or {}) if isinstance(r, dict) else {}
    row = pg(f"SELECT COALESCE(aae017,'<NULL>'),COALESCE(aae019,'<NULL>'),COALESCE(aae020,'<NULL>'),"
             f"COALESCE(aae022,'<NULL>') FROM tb93 WHERE aab001={G_UNIT} AND atb900={atb900_b}")
    exp = "|".join([P17, P19, P20, P22]) if RED else "<NULL>|<NULL>|<NULL>|<NULL>"
    if RED:
        ok("G4", f"红腿·载荷空亦占位(修前 TEST map 无条件在证·行 atb900={atb900_b}·row={row})",
           committed2.get("tb93Created") is True and row == exp, f"row={row}", "🚨预期红")
    else:
        ok("G4", f"载荷空→tb93 四键 NULL 落列(tb93 四键可空考据·行 atb900={atb900_b})",
           committed2.get("tb93Created") is True and row == exp,
           f"tb93Created={committed2.get('tb93Created')} row={row}")
else:
    ok("G4", "第二协议 save 未获号(G4 跳过·如实申报 FAIL)", False, f"saved={saved2}")

# ═══ H 腿·站点⑥ tdbo doAjax 直调(aae013 串尾分态+缺键=NULL 承载形) ═══
print("\n=== H 腿 tdbo doAjax(站点⑥·AJAX-tdbo_tdboAjax 直调) ===")
sc, r = post_json(req_code("AJAX-tdbo_tdboAjax"),
                  {"atc900": H_KEY, "atc90d": "2028-06-01", "atc90dOld": "2028-01-01", "aae019": K19})
aj = (r.get("ajax") or {}) if isinstance(r, dict) else {}
ok("H1", f"doAjax 带经办人业务态应答(result={aj.get('result')})",
   sc == 200 and aj.get("result") == "1", f"HTTP={sc} resp={json.dumps(r, ensure_ascii=False)[:120]}")
row = pg(f"SELECT aae013, COALESCE(atc90i::text,'<NULL>') FROM tc90 WHERE atc900={H_KEY}")
exp = f"FX516;{K19}:2028-01-01" if not RED else f"FX516;{P19}:2028-01-01"
if RED:
    ok("H2", f"红腿·aae013 串尾占位在证(站点⑥病灶·修前默认形参恒火·row={row})", row.startswith(exp),
       f"row={row}", "🚨预期红")
else:
    ok("H2", f"aae013 串尾真值在证(';'+经办人+':'+旧日期·atc90i=2028-06-01 同断)", row.startswith(exp)
       and "|2028-06-01" in row, f"row={row}")
# H3 缺键分态: 修前默认形参恒火造数/修后 null→PG || null 传播 aae013 整串置 NULL(承载形忠实)
pg(f"UPDATE tc90 SET aae013='FX516B' WHERE atc900={H_KEY}")
sc, r = post_json(req_code("AJAX-tdbo_tdboAjax"),
                  {"atc900": H_KEY, "atc90d": "2028-07-01", "atc90dOld": "2028-02-01"})
aj = (r.get("ajax") or {}) if isinstance(r, dict) else {}
row = pg(f"SELECT COALESCE(aae013,'<NULL>') FROM tc90 WHERE atc900={H_KEY}")
if RED:
    ok("H3", f"红腿·缺键亦默认占位恒火(修前默认形参在证·row={row})",
       aj.get("result") == "1" and row == f"FX516B;{P19}:2028-02-01", f"row={row}", "🚨预期红")
else:
    ok("H3", "缺键→aae013 整串置 NULL(PG || null 传播承载形忠实·回执561 定谳形)",
       aj.get("result") == "1" and row == "<NULL>", f"row={row}")

# ═══ J 腿·罐常量池六 class 占位字节分态(双罐预扫描定形) ═══
print("\n=== J 腿 jar 常量池(六 class) ===")
JAR = os.environ.get("JAR516") or ("work/ddcp516/red_3aa474d7_standalone.jar" if RED
                                   else "rcpq-web/build/libs/rcpq-web.jar")
# 红=恰预期命中集(四全键 class×4+AzCases 三键(无 022)+TdboAjaxCase 唯 00000000)/绿=全四键全绝
EXP_RED = {
    "TdcTc90ImpCommitProc.class": [P17, P19, P20, P22],
    "TdbcChangeCases.class": [P17, P19, P20, P22],
    "AzCases.class": [P17, P19, P20],
    "TdbeTdblCases.class": [P17, P19, P20, P22],
    "TdaProtocolCases.class": [P17, P19, P20, P22],
    "TdboAjaxCase.class": [P19],
}
ALL_PATS = [P17, P19, P20, P22]
try:
    hits = {}
    with zipfile.ZipFile(JAR) as z:  # 双层: 服务类在嵌套 jar BOOT-INF/lib/rcpq-service.jar
        inner = zipfile.ZipFile(io.BytesIO(z.read("BOOT-INF/lib/rcpq-service.jar")))
        for cname, pats in EXP_RED.items():
            path = "com/jlrc/rcpq/service/" + ("az/" if cname == "AzCases.class" else "td/") + cname
            b = inner.read(path)
            hits[cname] = [p for p in ALL_PATS if p.encode() in b]
    if RED:
        ok("J1", "红腿·六 class 占位恰预期命中集(病灶字节实证·AzCases 三键/TdboAjaxCase 唯 019)",
           all(sorted(hits[c]) == sorted(p) for c, p in EXP_RED.items()),
           f"jar={JAR} hits={hits}", "🚨预期红")
    else:
        ok("J1", "绿腿·六 class 四键占位全绝(占位清零·注释不入 class·零杂散)",
           len(hits) == 6 and not any(hits.values()), f"jar={JAR} hits={hits}")
except Exception as e:
    ok("J1", "jar 常量池读异常(FAIL·如实申报)", False, f"jar={JAR} err={type(e).__name__}:{str(e)[:120]}")

# ═══ C 段夹具全链自清(恰行断言残 0) ═══
print("\n=== C 段夹具自清 ===")
n_pre = pg(f"SELECT (SELECT count(*) FROM tc92_list WHERE atc900={D_KEY})"
           f"||'/'||(SELECT count(*) FROM ab06 WHERE aab001={B_AAB})"
           f"||'/'||(SELECT count(*) FROM ac06 WHERE aac001={C_AAC})"
           f"||'/'||(SELECT count(*) FROM tb93 WHERE aab001={G_UNIT})")
cleanup()
resid = pg(f"SELECT (SELECT count(*) FROM ab01 WHERE aab001 IN ({B_AAB},{G_UNIT}))"
           f"||'/'||(SELECT count(*) FROM ab06 WHERE aab001={B_AAB})"
           f"||'/'||(SELECT count(*) FROM ac01 WHERE aac001={C_AAC})"
           f"||'/'||(SELECT count(*) FROM ac06 WHERE aac001={C_AAC})"
           f"||'/'||(SELECT count(*) FROM tc90 WHERE atc900 IN ({D_KEY},{E_KEY},{H_KEY}))"
           f"||'/'||(SELECT count(*) FROM tb91 WHERE atb910={D910} OR atb91z={E_KEY})"
           f"||'/'||(SELECT count(*) FROM tc92 WHERE atc900={D_KEY})"
           f"||'/'||(SELECT count(*) FROM tc92_list WHERE atc900={D_KEY})"
           f"||'/'||(SELECT count(*) FROM tb90 WHERE aab001={G_UNIT})"
           f"||'/'||(SELECT count(*) FROM tb93 WHERE aab001={G_UNIT})")
ok("C1x", f"夹具全链自清(本跑 tc92_list/ab06/ac06/tb93={n_pre}·显式域自产行自清+真通道发号域按属主自清)",
   resid == "0/0/0/0/0/0/0/0/0/0", f"resid={resid}")

print(f"\n== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
