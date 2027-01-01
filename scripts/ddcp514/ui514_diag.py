#!/usr/bin/env python3
"""ui514_diag.py — 单514 同根两点 sameDatetime 归一(回执 558 验收 §11 候裁①批准落单·todo 20261225-514)

刀面: ①AzCases.auditPersonUpdate 串比门(现 :213 `old == new || sameDatetime(old,new)`·单510
  auditUnitUpdate :117 同形推广·AC06 审计行同值异形噪声归一·行锚=现文亲读 2026-12-25)
  ②TdbcChangeCases saveUpdate 审计门(现 :115 `before == after || sameDatetime(before,after)`
  +sameDatetime/parseDatetimeLoose :209/:216 私有复用形=本文件私有申报·形参 String?·
  ui510 J 腿字节锚 AzCases.class sameDatetime 在证不动)
红绿: 红罐=work/ddcp514/red_e2b60245_standalone.jar(e2b60245 归档拷 md5 亲算·f9 勘正红腿基·
  恒行②红赶 rebuild 前)——红=AC01 守卫域同值异形噪声在证(aae036 wire 偏移形 vs 实体形→
  audited=1 噪声审计行)+TdbcChangeCases.class 无 sameDatetime(J1 分态); 绿=同值异形零新行+
  真值仍捕(T1/T2/T3)+B 腿零行为面实证(考据: AUDIT_MAP 日期字段=实体 LocalDate 型(:58/:64
  亲读)·before=origSnapshot strProp/after=toEntity+strProp 两侧 Jackson 归一同形=异形噪声
  不可能·String 字段非日期时间=守卫正确 no-op·B1 audited==1 两态同断如实注)+J1 绿 True。
r2→r3 锚列勘正(g1 翻红定谳·如实申报): ac01 PG 六 timestamp 列但实体映射 aac006/aac181/
  aac007/aac184/aac185=LocalDate(:37/:55/:97/:103/:118 亲读)+aae036 唯一 LocalDateTime(:214)
  ——old=fieldOf(实体) 恒纯日期形→sameDatetime 按单510 既立语义(纯日期不可解析→null→回落
  原串比=日期列零扰动)对五 LocalDate 列零行为面=刀①真守卫域=aae036 唯一; ac01 域存量零实弹
  (ac06 六列零行实拍 2026-12-25·ab06 域 450 行实弹单510 在证)=刀①同族收口守卫形如实申报;
  修前 A1/T 锚 aac007/aac181=锚错列(r2 红 10/10 系夹具人造分态碰中·g1 绿同噪声翻案定谳)。
腿: C0 夹具落位(ac01 aac001=190051401 带 aae036/aac181 库值+tc90 900051401+tb91 500051401+
  tc92 atc920=600051401·NOT NULL 三列 atc920/atc900/atb910 全覆盖·显式键域零 seq 消耗自插自清)/
  A1 噪声腿(REQ-azbb_cont-ac01Store-save aae036 同值异形=守卫域最强分态·单510 R 腿 ab06
  aae036 同族形)/T1·T2 真值仍捕腿(aae036 异形真变更两态同断+审计行 bgh=wire 偏移形原文不动)/
  T3 LocalDate 域真值腿(aac181 真变更两态同断·刀①对其零行为面如实注)/B1 tdbc 同值腿
  (REQ-c00760bbc00541bdac64461b4b833848 saveUpdate·atc90c_ 同值 skip 两态同断+atc90d_ 真变更
  恰 1)/B2 审计行内容(bgq/bgh 实体形两态同断·原文不动)/J 腿双层 zip(BOOT-INF/lib/
  rcpq-service.jar·TdbcChangeCases.class sameDatetime+parseDatetimeLoose 分态+AzCases
  sameDatetime 恒真锚)/C1x 清场残 0。
写面: 夹具域自产行自插自清(wb_audit_log 网关行=业务留痕申报·12-23 常设授权形); 零 DDL·
  旧仓零触碰·单486 在测域零触碰。
用法: ui514_diag.py [BASE] [RUN] [PGMODE local|ssh70] [--red]
"""
import json, os, shlex, subprocess, sys, io, zipfile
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

print(f"# BASE={BASE} run={RUN} pg={PGMODE} mode={MODE} script=ui514_diag.py TS={TS}")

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
A_AAC = 190051401                    # ac01 夹具(aac007/aac181 库值=实体形锚)
B_KEY, B910, B92 = 900051401, 500051401, 600051401   # tc90/tb91/tc92 夹具(单509 ui509 域外)
OPR = "jiaq"
WIRE_DT = "2019-08-08T10:58:04.000+08:00"            # wire 偏移形(单510 aae036 同族形)
REQ_AZBB = "/interaction/" + urllib.parse.quote("REQ-azbb_cont-ac01Store-save")
REQ_TDBC = "/interaction/" + urllib.parse.quote("REQ-c00760bbc00541bdac64461b4b833848")

def cleanup():
    pg(f"DELETE FROM ac06 WHERE aac001={A_AAC}")
    pg(f"DELETE FROM ac01 WHERE aac001={A_AAC}")
    pg(f"DELETE FROM tc92_list WHERE atc900={B_KEY}")
    pg(f"DELETE FROM tc92 WHERE atc920={B92}")
    pg(f"DELETE FROM tc90 WHERE atc900={B_KEY}")
    pg(f"DELETE FROM tb91 WHERE atb910={B910}")
    return pg(f"SELECT (SELECT count(*) FROM ac06 WHERE aac001={A_AAC})"
              f"||'/'||(SELECT count(*) FROM ac01 WHERE aac001={A_AAC})"
              f"||'/'||(SELECT count(*) FROM tc92_list WHERE atc900={B_KEY})"
              f"||'/'||(SELECT count(*) FROM tc92 WHERE atc920={B92})"
              f"||'/'||(SELECT count(*) FROM tc90 WHERE atc900={B_KEY})"
              f"||'/'||(SELECT count(*) FROM tb91 WHERE atb910={B910})")

# ═══ C0 护栏前置: 夹具域零残留+夹具落位 ═══
print("\n=== C0 护栏前置 ===")
r0 = cleanup()
ok("C0", "夹具域起跑零残留(ac06/ac01/tc92_list/tc92/tc90/tb91)", r0 == "0/0/0/0/0/0", f"resid={r0}")
pg(f"INSERT INTO ac01 (aac001, aac003, aae00b, bae_void, aae036, aac181) VALUES ({A_AAC}, '单514夹具人员', 'FX514A', '0', '2019-08-08 10:58:04', '2020-01-02 03:04:05')")
pg(f"INSERT INTO tb91 (atb910) VALUES ({B910})")
pg(f"INSERT INTO tc90 (atc900, aac003, atb910) VALUES ({B_KEY}, '单514C腿宿主', {B910})")
pg(f"INSERT INTO tc92 (atc920, atc900, atb910, atc90c_, atc90d_) VALUES ({B92}, {B_KEY}, {B910}, '2027-01-01', '2028-01-01')")
fx = pg(f"SELECT (SELECT count(*) FROM ac01 WHERE aac001={A_AAC})"
        f"||'/'||(SELECT count(*) FROM tb91 WHERE atb910={B910})"
        f"||'/'||(SELECT count(*) FROM tc90 WHERE atc900={B_KEY})"
        f"||'/'||(SELECT count(*) FROM tc92 WHERE atc920={B92})")
ok("C0b", "夹具四行落位", fx == "1/1/1/1", f"fx={fx}")

# ═══ A1 腿·AC01 守卫域同值异形噪声(REQ-azbb aae036 wire 偏移形=最强分态·刀面①·aae036 唯一 LocalDateTime 映射列 :214) ═══
print("\n=== A1 同值异形腿(刀面① azbb auditPersonUpdate·守卫域 aae036) ===")
sc, body = post_json(REQ_AZBB, {"rows": [{"aac001": str(A_AAC), "aae036": WIRE_DT}], "aae011": OPR})
audf = (body.get("audited") or {}).get("auditedFields", "?")
noise = pg(f"SELECT count(*) FROM ac06 WHERE aac001={A_AAC} AND aae0b1='aae036'")
if RED:
    ok("A1", "红腿·同值异形噪声在证(aae036 wire 偏移形 vs 实体形→噪声审计行恰1·刀面①病灶·单510 ab06 同族形)",
       sc == 200 and audf == 1 and noise == "1", f"HTTP={sc} audf={audf} noise={noise}", "🚨预期红")
else:
    ok("A1", "绿腿·同值异形归一(aae036 同值→sameDatetime skip 零新行 audited=0·单510 :117 同形)",
       sc == 200 and audf == 0 and noise == "0", f"HTTP={sc} audf={audf} noise={noise}")

# ═══ T1/T2 真值仍捕腿(aae036 守卫域·两态同断·单510 G 腿形) ═══
print("\n=== T1/T2 真值仍捕腿(aae036·两态同断) ===")
sc, body = post_json(REQ_AZBB, {"rows": [{"aac001": str(A_AAC), "aae036": "2021-03-04T05:06:07.000+08:00"}], "aae011": OPR})
audf = (body.get("audited") or {}).get("auditedFields", "?")
t1 = pg(f"SELECT count(*) FROM ac06 WHERE aac001={A_AAC} AND aae0b1='aae036' AND aae0b4='2021-03-04T05:06:07.000+08:00'")
ok("T1", "真值仍捕(aae036 真变更→sameDatetime 不拦·审计行恰1·两态同断·aae0b4 判别防 A1 红腿噪声行累计)",
   sc == 200 and audf == 1 and t1 == "1", f"HTTP={sc} audf={audf} n={t1}")
bgh = pg(f"SELECT aae0b4 FROM ac06 WHERE aac001={A_AAC} AND aae0b1='aae036' AND aae0b4='2021-03-04T05:06:07.000+08:00' LIMIT 1")
ok("T2", "审计行 bgh=wire 偏移形原文(原文不动·两态同断)",
   bgh == "2021-03-04T05:06:07.000+08:00", f"bgh={bgh!r}")

# ═══ T3 腿·LocalDate 映射域真值仍捕(aac181·刀①对其零行为面如实注) ═══
print("\n=== T3 LocalDate 域真值腿(aac181·两态同断) ===")
sc, body = post_json(REQ_AZBB, {"rows": [{"aac001": str(A_AAC), "aac181": "2021-03-04T05:06:07.000+08:00"}], "aae011": OPR})
audf = (body.get("audited") or {}).get("auditedFields", "?")
t3 = pg(f"SELECT count(*) FROM ac06 WHERE aac001={A_AAC} AND aae0b1='aac181'")
ok("T3", "LocalDate 映射域真值仍捕(aac181 真变更→审计行恰1·刀①对其零行为面·两态同断)",
   sc == 200 and audf == 1 and t3 == "1", f"HTTP={sc} audf={audf} n={t3}")

# ═══ B1/B2 腿·Tdbc 域零行为面实证(REQ-tdbc saveUpdate·刀面②) ═══
print("\n=== B1/B2 tdbc saveUpdate 同值腿(刀面②·零行为面考据在证) ===")
sc, r = post_json(REQ_TDBC, {"tc92": {"atc920": B92, "atc900": B_KEY, "atc90c_": "2027-01-01", "atc90d_": "2029-06-01"},
                             "tc90": {"atc900": B_KEY}, "aae011": OPR})
cs = (r.get("changeSaved") or {}) if isinstance(r, dict) else {}
audf = cs.get("auditedFields", "?")
n_list = pg(f"SELECT count(*) FROM tc92_list WHERE atc900={B_KEY}")
ok("B1", "Tdbc 同值腿零行为面(audited==1+tc92_list 恰1·atc90c_ 同值 skip 两态同断=before/after 同实体形同源考据在证)",
   sc == 200 and audf == 1 and n_list == "1", f"HTTP={sc} audf={audf} n_list={n_list}")
row = pg(f"SELECT bgzd||'|'||coalesce(bgq,'<NULL>')||'|'||coalesce(bgh,'<NULL>') FROM tc92_list WHERE atc900={B_KEY} ORDER BY id DESC LIMIT 1")
ok("B2", "审计行内容(LocalDate 形 bgq/bgh 两态同断·原文不动)",
   row == "合同终止日期|2028-01-01|2029-06-01", f"row={row!r}")

# ═══ J 腿·双层 zip 字节分态(TdbcChangeCases.class sameDatetime 刀②) ═══
print("\n=== J 腿 jar 字节分态 ===")
JAR = os.environ.get("JAR514") or ("work/ddcp514/red_e2b60245_standalone.jar" if RED
                                   else "rcpq-web/build/libs/rcpq-web.jar")
try:
    with zipfile.ZipFile(JAR) as z:  # 双层: 服务类在嵌套 jar BOOT-INF/lib/rcpq-service.jar(单508/512 形)
        inner = zipfile.ZipFile(io.BytesIO(z.read("BOOT-INF/lib/rcpq-service.jar")))
        tdbc = inner.read("com/jlrc/rcpq/service/td/TdbcChangeCases.class")
        azc = inner.read("com/jlrc/rcpq/service/az/AzCases.class")
    j_td = b"sameDatetime" in tdbc
    j_pl = b"parseDatetimeLoose" in tdbc
    j_az = b"sameDatetime" in azc
    exp = (False, False) if RED else (True, True)
    ok("J1", "TdbcChangeCases sameDatetime/parseDatetimeLoose " + ("红=无(修前字节)" if RED else "绿=有(刀②在罐)"),
       (j_td, j_pl) == exp, f"jar={JAR} tdbc={j_td} loose={j_pl}")
    ok("J2", "AzCases sameDatetime 恒真锚(单510 刀在罐·双态同断)",
       j_az is True, f"az={j_az}")
except Exception as e:
    ok("J1", "jar 常量池读异常(FAIL·如实申报)", False, f"jar={JAR} err={type(e).__name__}:{str(e)[:120]}")
    ok("J2", "jar 读异常(FAIL·如实申报)", False, f"jar={JAR}")

# ═══ C1x 清场 ═══
print("\n=== C1x 清场 ===")
r1 = cleanup()
ok("C1x", "夹具域清场残 0", r1 == "0/0/0/0/0/0", f"resid={r1}")

print(f"\nSUMMARY {MODE} run={RUN}: PASS={NP} FAIL={NF} RC={1 if NF else 0}")
sys.exit(1 if NF else 0)
