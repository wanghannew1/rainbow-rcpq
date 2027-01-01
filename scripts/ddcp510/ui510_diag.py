#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui510_diag.py — 单510 auditUnitUpdate diff 同值异形归一 红绿对照探针。

刀面(todo 20261224-510·回执 548 §七.6 申报转正): AzCases.auditUnitUpdate 修前 diff 纯串比
  old=fieldOf(实体).toString() vs new=载荷.toString() → 同值异形日期时间产噪声 AB06 审计行。
  噪声实文(ab06 aab001=151 id 10000382/389/391·业务留痕在库可证):
    old='2019-08-08T10:58:04'(库值实体 LocalDateTime.toString ISO-T 无偏移)
    new='2019-08-08T10:58:04.000+08:00'(wire 载荷 ISO-T 带 .000 纳秒+08:00 偏移·单500
    atb907 wire 同族形)——回执 548 §七.6 转述「空格 .0 形」两形写反, 以留痕行实文勘正。
  修后: old==new || sameDatetime(old,new) → 双侧均可解析为日期时间时归一比(偏移形取本地
  部分), 同值零噪声; 非日期列与真值变更维持原串比=零扰动; 审计行 old/new 原文不动(只动
  比较门)·写库路径 applyRow 不动。同根点位 auditPersonUpdate(:199)/TdbcChangeCases(:111)
  候裁勿自扩(回执申报)。

腿设计(端点=POST /interaction/REQ-azab_cont-ab01Store-save 载荷 {"rows":[整行],"aae011":..}
  应答 audited.auditedFields·ui502 同形):
  R 腿(最强分态·同值异形噪声): 载荷 aae036='2019-08-08T10:58:04.000+08:00'(与库值同值
    异形)+aab004 同值 → 红=auditedFields=1+ab06 噪声行恰 1+行级 aae0b3 无偏移/aae0b4 带
    偏移(噪声形态在证); 绿=auditedFields=0+ab06 零新行(噪声归一)。
  T 腿(六域真值回归·红绿同断): 回执 548 六域 aab00a/aab301/aaa021/aab019/aab020/aae006
    NULL→真值 → auditedFields=6+ab06 六行全捕(真 diff 检出不回归)。
  G 腿(日期列偏移形真值·红绿同断): aab010='2026-12-25T00:00:00.000+08:00' 库值 NULL →
    auditedFields=1+库值 aab010='2026-12-25'(applyRow take(10) 写入·旧=""→偏移串=真值
    diff 两态都捕·sameDatetime("",x)=false 因 parse("")=null)。
  S 腿(String 同值零扰动·红绿同断): aab004 同值 → auditedFields=0(串比相等 skip·非日期
    列零扰动)。
  J 腿(刀在罐·zip 双层读 BOOT-INF/lib/rcpq-service.jar·单508 恒形): AzCases.class 常量池
    'sameDatetime'/'parseDatetimeLoose'——红=不在(修前字节·JAR510 env 可覆红罐路径)/
    绿=在(方法名 UTF8 常量)。
夹具: ab01 一行(aab001=19050901 显式 1e7 键域·aab004+aae036='2019-08-08 10:58:04' 库值
  同值锚·aab010 等余列 NULL=真值腿 old="" 源)·测毕 ab06 夹具域行+ab01 夹具行 DELETE 残 0;
  wb_audit_log 网关行=业务留痕不回滚(常设授权形·如实申报)。
用法: ui510_diag.py [BASE] [RUN] [PGMODE local|ssh70] [--red]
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

print(f"# BASE={BASE} run={RUN} pg={PGMODE} mode={MODE} script=ui510_diag.py TS={TS}")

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

AAB = 19050901                 # ab01 夹具行(显式 1e7 键域·零 seq 消耗·自插自清)
ANCHOR = "2019-08-08 10:58:04"        # 夹具 aae036 库值(151 实文同款形)
OFFSET = "2019-08-08T10:58:04.000+08:00"   # wire 偏移载荷形(单500 atb907 同族)
DW = f"单510夹具单位{RUN}"
REQ_SAVE = "/interaction/" + urllib.parse.quote("REQ-azab_cont-ab01Store-save")

# ═══ C0 护栏前置: 夹具域零残留(夹具自足·防上轮残行搅局) ═══
print("\n=== C0 护栏前置 ===")
def cleanup():
    pg(f"DELETE FROM ab06 WHERE aab001={AAB}")
    pg(f"DELETE FROM ab01 WHERE aab001={AAB}")
    return pg(f"SELECT (SELECT count(*) FROM ab01 WHERE aab001={AAB})"
              f"||'/'||(SELECT count(*) FROM ab06 WHERE aab001={AAB})")
r0 = cleanup()
ok("C0", "夹具域起跑零残留(ab01/ab06 aab001=19050901)", r0 == "0/0", f"resid={r0}")
r_ins = pg(f"INSERT INTO ab01 (aab001, aab004, aae036) VALUES ({AAB}, '{DW}', '{ANCHOR}') RETURNING aab001")
ok("C0b", "夹具行插入(aab001+aae036 库值锚)", r_ins.startswith(str(AAB)), f"ret={r_ins!r}")

# B0 段位门: ab06 夹具域基线(行数断言走 id> 基线·单491 段位门形)
B06_0 = int(pg(f"SELECT coalesce(max(id),0) FROM ab06 WHERE aab001={AAB}") or 0)
AB06W = f"aab001={AAB} AND id>{B06_0}"
print(f"# B06_0={B06_0} AB06W={AB06W}")

def save_row(extra, oper):
    body = {"rows": [dict({"aab001": str(AAB)}, **extra)], "aae011": oper}
    return post_json(REQ_SAVE, body)

# ═══ R 腿·最强分态: 同值异形(aae036 偏移形 vs 库值) ═══
print("\n=== R 腿 同值异形噪声(aae036) ===")
sc, body = save_row({"aae036": OFFSET, "aab004": DW}, f"probe510_R_{RUN}")
audf = body.get("audited", {}).get("auditedFields", "?")
n_r = pg(f"SELECT count(*) FROM ab06 WHERE {AB06W}")
row_r = pg(f"SELECT aae0b1,aae0b3,aae0b4 FROM ab06 WHERE {AB06W} AND aae0b1='aae036' ORDER BY id DESC LIMIT 1")
if RED:
    ok("R1", "红腿·同值异形仍生噪声行: auditedFields=1+ab06 恰 1 新行(修前病灶在证)",
       sc == 200 and audf == 1 and n_r == "1", f"HTTP={sc} audf={audf} ab06={n_r}", "🚨预期红")
    ok("R2", "红腿·噪声形态在证: old=实体形无偏移 vs new=载荷形带偏移(同值异形实文)",
       row_r == f"aae036|{ANCHOR.replace(' ', 'T')}|{OFFSET}", f"row={row_r!r}", "🚨预期红")
else:
    ok("R1", "绿腿·同值异形零噪声: auditedFields=0+ab06 零新行(sameDatetime 归一)",
       sc == 200 and audf == 0 and n_r == "0", f"HTTP={sc} audf={audf} ab06={n_r}")
    ok("R2", "绿腿·ab06 无 aae036 行(噪声行绝迹)", row_r == "", f"row={row_r!r}")

# ═══ T 腿·六域真值回归(红绿同断·真 diff 检出不回归) ═══
print("\n=== T 腿 六域真值(回执 548 六域) ===")
SIX = {"aab00a": "220101", "aab301": "91120105", "aaa021": f"单510行业{RUN}",
       "aab019": "10", "aab020": "20", "aae006": "130000"}
sc, body = save_row(SIX, f"probe510_T_{RUN}")
audf = body.get("audited", {}).get("auditedFields", "?")
n_t = pg(f"SELECT count(*) FROM ab06 WHERE {AB06W} AND aae0b1 IN ('aab00a','aab301','aaa021','aab019','aab020','aae006')")
row_t = pg(f"SELECT aae0b3,aae0b4 FROM ab06 WHERE {AB06W} AND aae0b1='aab019' ORDER BY id DESC LIMIT 1")
ok("T1", "六域真值全捕: auditedFields=6+ab06 六行(红绿同断·真 diff 不回归)",
   sc == 200 and audf == 6 and n_t == "6", f"HTTP={sc} audf={audf} ab06={n_t}")
ok("T2", "aab019 行级 old=''→new='10'(NULL→真值原文)", row_t == "|10", f"row={row_t!r}")

# ═══ G 腿·日期列偏移形真值(红绿同断·applyRow take(10) 写入) ═══
print("\n=== G 腿 aab010 偏移形真值 ===")
sc, body = save_row({"aab010": "2026-12-25T00:00:00.000+08:00"}, f"probe510_G_{RUN}")
audf = body.get("audited", {}).get("auditedFields", "?")
n_g = pg(f"SELECT count(*) FROM ab06 WHERE {AB06W} AND aae0b1='aab010'")
dbv = pg(f"SELECT aab010::text FROM ab01 WHERE aab001={AAB}")
ok("G1", "日期偏移形真值仍捕: auditedFields=1+ab06 一行(旧=''→偏移串=真值 diff)",
   sc == 200 and audf == 1 and n_g == "1", f"HTTP={sc} audf={audf} ab06={n_g}")
ok("G2", "库值 aab010='2026-12-25'(applyRow take(10) 写入不动)", dbv == "2026-12-25", f"db={dbv!r}")

# ═══ S 腿·String 同值零扰动(红绿同断·串比相等 skip) ═══
print("\n=== S 腿 String 同值(aab004) ===")
sc, body = save_row({"aab004": DW}, f"probe510_S_{RUN}")
audf = body.get("audited", {}).get("auditedFields", "?")
n_s = pg(f"SELECT count(*) FROM ab06 WHERE {AB06W} AND aae0b1='aab004'")
ok("S1", "String 同值零行: auditedFields=0(串比相等 skip·非日期列零扰动·红绿同断)",
   sc == 200 and audf == 0 and n_s == "0", f"HTTP={sc} audf={audf} ab06={n_s}")

# ═══ J 腿·刀在罐(zip 双层读·单508 恒形) ═══
print("\n=== J 腿 jar 常量池(AzCases.class) ===")
JAR = os.environ.get("JAR510") or ("work/ddcp510/red_a9aaf1cc_standalone.jar" if RED
                                   else "rcpq-web/build/libs/rcpq-web.jar")
AZ = "com/jlrc/rcpq/service/az/AzCases.class"
try:
    import io
    with zipfile.ZipFile(JAR) as z:  # 双层: 服务类在嵌套 jar BOOT-INF/lib/rcpq-service.jar
        inner = zipfile.ZipFile(io.BytesIO(z.read("BOOT-INF/lib/rcpq-service.jar")))
        az = inner.read(AZ)
    hit_norm, hit_parse = b"sameDatetime" in az, b"parseDatetimeLoose" in az
    if RED:
        ok("J1", "红腿·AzCases 修前字节: sameDatetime/parseDatetimeLoose 均不在(病灶字节)",
           not hit_norm and not hit_parse, f"jar={JAR} norm={hit_norm} parse={hit_parse}", "🚨预期红")
    else:
        ok("J1", "绿腿·刀在罐: sameDatetime+parseDatetimeLoose 双双在证(方法名 UTF8 常量)",
           hit_norm and hit_parse, f"jar={JAR} norm={hit_norm} parse={hit_parse}")
except Exception as e:
    ok("J1", "J 腿执行异常(如实报 FAIL)", False, f"{type(e).__name__}: {e}")

# ═══ C1x 清场: 夹具域自产行 DELETE 残 0(audit 网关行=业务留痕不回滚·申报) ═══
print("\n=== C1x 清场 ===")
r1 = cleanup()
ok("C1x", "夹具域清场残 0(ab01/ab06 aab001=19050901)", r1 == "0/0", f"resid={r1}")

print(f"\n═══ ui510 结果: PASS {NP} / FAIL {NF} · mode={MODE} ═══")
sys.exit(1 if NF else 0)
