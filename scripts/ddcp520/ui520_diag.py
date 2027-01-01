#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui520_diag.py — 单520 tb91 commit 翻转腿定域写·atb913 跨会话清空病灶 红绿对照探针
(腿 A/B 时序复现+persist 支回归+全列覆写面消解·回执 569 §五/§四候选①令文原形)。

病灶(单493 定谳·回执 569): TdaProtocolCases.commitAgreement 修前 :118
  `if (tb91.atb910 == null) em.persist(tb91) else em.merge(tb91)` 之 merge 支=整对象写——
  fresh 跨会话链: 暂存→fresh reload(au 复位 unitagr.js :32 atb913="")→pickTdaa→commit→
  载荷 atb913=""(前端 au 默认值显式带键·:292 tb91 map)覆写库原行=跨会话清空(数据损坏级:
  atb913=行出生定型历史事实·旧 tdaa_cont.jsp :431 readonly 语义)。atb913 无守卫(全文件
  仅 :49/:235 注释两现)·bae 五件/其余载荷缺省列(toEntity null 初值)同理全列覆写面。
刀面(候选①批·单520 令文): merge 支改定域点名写——em.find 取库原行(TdbeTdblCases.kt
  :82-83 verbatim 先例形)+atb912 强制+atb91z/aab00e/aab004/aae011 四兜底(:105/:109/
  :114/:115 原行续用)落库+atb913 不写+bae 五件不写(旧端 commit 不点名 bae 族·整行保存
  携带 DB 原值=定域不写语义对齐)+其余载荷列零反射; find 未命中保底 merge=修前行为;
  persist 支(新签腿 atb910 null·SEQ_TB91_ATB910 发号)零变化。
腿: B0 基线/S0 kt 刀面源码静态断言(修前 merge 行 commitAgreement 域绝迹·修后 find+点名
  写五行在+四兜底行在·grep 实文)/A 腿=同会话健康链对照(直调 Save atb913=文案A→库证→
  Commit 载荷同真值→库证仍=文案A+atb912='2'·红绿同断回归守卫)/B 腿=跨会话病灶链分态主腿
  (fresh 形载荷 atb913="" 显式+aae019/baz001 缺键·照 UI map :292-296 形→库证三列分态:
  红=atb913=''病灶+aae019 NULL+baz001 NULL 三面在证; 绿=三保持+atb912='2'+四兜底同断)
  /C 腿=persist 支回归(atb910 不带直调 Commit→SEQ_TB91_ATB910 真通道发号新行 atb912='2'
  atb913=载荷值·红绿同断零变化·ui508 G 腿形)/C1 清场(夹具显式 9e8 域等值删+SEQ 发号行
  5e7 段界+aae036 时窗收·残 0 三段)。
夹具(自插自清): tb90 atb900=920520001+aab001=920520(无 ab01 行→aab00e/aab004 兜底=null
  =四兜底列红绿同断形)+tb91 atb910=920810001 atb911='11' atb912='1' atb913='夹520文案B'
  aae006='夹520地址' baz001=92099901 atb91z=920520001(抽列基线: atb913 载荷带""病灶列+
  aae006 载荷缺键无守卫+baz001 载荷缺键无守卫数值列=验收 3 三列·atb91z/aab00e/aab004/
  aae011=兜底列红绿同断基线)。bae_void 默认 '0' 兜。零 DDL·真台账零触碰·显式域零 seq
  消耗(腿 C 发号行除外=真通道语义·同窗自清)。r1 自伤勘形: 抽列 aae006 系 TB93 族列
  tb91 实无(臆造列名课·夹具列必回源 information_schema)→换 aae019(tb91 实有·11 型族
  列·UI map 不带·服务端零触·红态覆写 NULL=顺带实证全列覆写面波及 aae019 族·单521
  考据面如实申报不越界); 载荷顶层补 aab004/aab998(旧端 dc=前端 ab01Store 代查转传形·
  缺则 effAab004=null→tb93.atb931 NOT NULL 23502·r1 B1 实拍)。
写面报备: REQ-tdaa_cont-Save/Commit 业务腿 audit 留痕不回滚(12-23 常设授权形)+夹具
  自插自清残 0+腿 C SEQ 发号自产行同窗自清残 0。
用法: ui520_diag.py [BASE] [RUN] [PGMODE local|ssh70] [--red]
"""
import json, os, shlex, subprocess, sys, time
import urllib.parse, urllib.request
from datetime import datetime

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:18080"
__import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
bauth.burllib(BASE)  # 单585 改④: cookie-jar opener 登录(既有 urlopen 调用形零变)
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "local"
# r6/r7 自伤课: `BASE RUN --red ssh70` 乱序→PGMODE 静默落 local=HTTP 打 .70 而库证读本地(写库成功读错库
# 15/9 全 FAIL 假象)→两道硬失败: ①PGMODE 非法值 ②BASE=.70 而 PGMODE!=ssh70 错配门——形制恒 [BASE] [RUN] [PGMODE] [--red]
if PGMODE not in ("local", "ssh70"):
    print(f"FATAL: PGMODE={PGMODE!r} 非法(仅 local|ssh70)·形制=[BASE] [RUN] [PGMODE] [--red]·旗必须殿后"); sys.exit(2)
if "172.16.0.70" in BASE and PGMODE != "ssh70":
    print(f"FATAL: BASE={BASE} 而 PGMODE={PGMODE}——.70 BASE 必配 ssh70(错配=库证读本地假象)"); sys.exit(2)
RED = "--red" in sys.argv
MODE = "red" if RED else "green"
TS = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
K900 = 920520001          # tb90 夹具协议号(9e8 显式域)
K910 = 920810001          # tb91 夹具日志行(9e8 显式域)
TXT_A = "夹520文案A"
TXT_B = "夹520文案B"
BAZ = 92099901
NOW = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

print(f"# BASE={BASE} run={RUN} pg={PGMODE} mode={MODE} script=ui520_diag.py TS={TS}")

NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP+1, NF) if cond else (NP, NF+1)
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
    return (r.stdout or "").strip() or ((r.stderr or "").strip()[:150] if r.returncode else "")

# ── B0 基线+夹具(自插自清) ──
def post(path, payload):
    req = urllib.request.Request(BASE + path,
        data=json.dumps(payload).encode(), method="POST",
        headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read().decode("utf-8", "replace"))
    except urllib.error.HTTPError as e:
        try: return {"__http": e.code, "__body": e.read().decode("utf-8", "replace")[:300]}
        except Exception: return {"__http": e.code}
    except Exception as e:
        return {"__err": str(e)}

d = pg(f"SELECT count(*) FROM tb91 WHERE atb910 IN ({K910}) OR atb900='{K900}' "
       f"OR (atb911='11' AND atb913 LIKE '夹520%' AND atb910<900000000)")   # tb91.atb900=varchar 分号串列(单505 在册)·引号形
ok("B0a", "净域基线(夹具键+发号域夹520指纹零残留·SEQ 域 5e7 段定谳窗)", d == "0", f"cnt={d}")

ins = pg(f"INSERT INTO tb90 (atb900,aab001,aab004,atb903,atb904,atb905,atb90r) "
         f"VALUES ({K900},920520,'夹520单位','520A','01','2026-12-31','1') RETURNING atb900")
ins2 = pg(f"INSERT INTO tb91 (atb910,atb911,atb912,atb913,atb91z,aae019,baz001,aae036,atb900) "
          f"VALUES ({K910},'11','1','{TXT_B}',{K900},'夹520o',{BAZ},'{NOW}',{K900}) RETURNING atb910")
ins_f = ins.splitlines()[0] if ins else ""
ins2_f = ins2.splitlines()[0] if ins2 else ""
ok("B0b", "夹具 tb90+tb91 显式 9e8 域自插", ins_f == str(K900) and ins2_f == str(K910),
   f"tb90={ins!r} tb91={ins2!r}")   # 单508 课: psql INSERT..RETURNING 带命令标签行→首行比较
PRE = pg(f"SELECT coalesce(atb913,'<N>')||'|'||coalesce(aae019,'<N>')||'|'||coalesce(baz001::text,'<N>')||'|'||coalesce(atb912,'<N>') "
         f"||'|'||coalesce(atb91z::text,'<N>')||'|'||coalesce(aab00e,'<N>')||'|'||coalesce(aab004,'<N>')||'|'||coalesce(aae011,'<N>') "
         f"FROM tb91 WHERE atb910={K910}")
ok("B0c", "夹具行八列基线快照", PRE.startswith(f"{TXT_B}|夹520o|{BAZ}|1|{K900}"), f"pre={PRE}")

# ── S0 kt 刀面源码静态断言 ──
src = ""
try:
    with open(os.path.join(os.path.dirname(__file__), "../../rcpq-service/src/main/kotlin/com/jlrc/rcpq/service/td/TdaProtocolCases.kt"),
              encoding="utf-8") as f:
        src = f.read()
except Exception:
    src = ""
ok("S0a", "kt 源码可读", len(src) > 3000, f"len={len(src)}")
# commitAgreement 尾段精确切片(effAab998..return·r1 课=fun 起切含后续函数同形字面假红)
_ci = src.find("val effAab998")
_cj = src.find("return mapOf", _ci)
CA = src[_ci:_cj] if _ci >= 0 and _cj > _ci else ""
ok("S0b", "commitAgreement 域修前整对象 merge 行绝迹(病灶行拆解在证)",
   "if (tb91.atb910 == null) em.persist(tb91) else em.merge(tb91)" not in CA, "修前行=绝迹")
ok("S0c", "commitAgreement 域 em.find 定域写在证(先例形)", "em.find(TB91::class.java, tb91.atb910)" in CA, "")
ok("S0d", "定域点名写五行在(atb91z/atb912/aab00e/aab004/aae011)",
   all(f"db.{c} = tb91.{c}" in CA for c in ["atb91z","atb912","aab00e","aab004","aae011"]), "")
ok("S0e", "find 未命中保底 merge 在(修前行为保留)", "if (db == null) em.merge(tb91)" in CA, "")
ok("S0f", "四兜底原行续用在(:105/:109/:114/:115)",
   "tb91.aab00e == null) tb91.aab00e" in src and "tb91.aab004 == null) tb91.aab004" in src, "")
ok("S0g", "persist 支零变化(em.persist(tb91) 在)", "em.persist(tb91)" in CA, "")
ok("S0h", "saveAgreement 域未误伤(范围=commitAgreement 唯一病灶·saveAgreement merge 支原样)",
   "if (tb91.atb910 == null) {" in src and src.count("em.merge(tb91)") >= 3, f"merge_count={src.count('em.merge(tb91)')}")

# ── 载荷形(照 UI map unitagr.js :292-296·fresh 形=atb913 "" 显式·顶层 aab004/aab998=旧端 dc 代查转传形) ──
def tb91_payload(atb913, atb910=K910, aae019=None, baz001=None):
    p = {"atb911": "11", "atb912": "1", "atb913": atb913,
         "aae036": datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
         "atb910": atb910,
         "bae011": "4101", "bae017": "410100000000",
         "bae019": "吉林省彩虹人才开发咨询服务有限公司", "bae020": "贾悫", "bae022": "410100000000"}
    if aae019 is not None: p["aae019"] = aae019
    if baz001 is not None: p["baz001"] = str(baz001)   # g1 课: baz001 仅入腿 A 双载荷(Save+Commit)=夹具整形让第三抽列活到 B 腿(非 UI map 忠实形·saveAgreement 同族覆写面=单493 观察勿自扩)·B/C 腿 fresh 形不带
    return p
TB90P = {"atb900": K900, "aab001": 920520, "aab004": "夹520单位",
         "atb903": "520A", "atb904": "01", "atb905": "2026-12-31", "atb90r": "1"}
OPER = {"aae011": "jiaq", "aae017": "4101", "aae019": "吉林省彩虹人才开发咨询服务有限公司",
        "aae020": "贾悫", "aae022": "410100000000",
        "aab004": "夹520单位", "aab998": "91520100MA0夹520X"}   # 顶层 dc 转传键(commitAgreement 第 3/4 参)

def snap910():
    return pg(f"SELECT coalesce(atb913,'<N>')||'|'||coalesce(aae019,'<N>')||'|'||coalesce(baz001::text,'<N>')||'|'||coalesce(atb912,'<N>')"
              f"||'|'||coalesce(atb91z::text,'<N>')||'|'||coalesce(aab00e,'<N>')||'|'||coalesce(aab004,'<N>')||'|'||coalesce(aae011,'<N>')"
              f" FROM tb91 WHERE atb910={K910}")

# ── A 腿·同会话健康链对照(红绿同断回归守卫) ──
j1 = post("/interaction/REQ-tdaa_cont-Save", {"tb90": TB90P, "tb91": tb91_payload(TXT_A, aae019="夹520o", baz001=BAZ), **OPER})
ok("A1", "腿 A·暂存直调应答", "saved" in j1 or j1.get("appCode") in (1, None), f"keys={sorted(j1.keys())[:6]}")
SA = snap910()
ok("A2", "腿 A·暂存库证 atb913=文案A 非空(时序复现回执569 §五腿A·前半)",
   SA.startswith(TXT_A + "|"), f"snap={SA}")
j2 = post("/interaction/REQ-tdaa_cont-Commit", {"tb90": TB90P, "tb91": tb91_payload(TXT_A, baz001=BAZ), **OPER})
ok("A3", "腿 A·同会话 commit 应答", "atb900" in j2 or j2.get("appCode") in (1, None), f"keys={sorted(j2.keys())[:6]}")
SA2 = snap910()
ok("A4", "腿 A·commit 库证 atb913=文案A 保持+atb912='2'(同会话链健康·红绿同断)",
   SA2.startswith(TXT_A + "|") and "|2|" in SA2, f"snap={SA2}")

# ── B 腿·跨会话病灶链(fresh 形载荷 atb913=""·分态主腿) ──
j3 = post("/interaction/REQ-tdaa_cont-Commit", {"tb90": TB90P, "tb91": tb91_payload(""), **OPER})
ok("B1", "腿 B·fresh 形 commit 实发(appCode 分态·裸响应通道课)", j3.get("__http") is None, f"resp={str(j3)[:120]}")
SB = snap910()
if RED:
    ok("B2", "红腿·atb913='' 病灶实拍(载荷空串覆写库值·回执569 定谳复现)",
       SB.split("|")[0] == "", f"snap={SB}", "🚨预期红")
    ok("B3", "红腿·aae019 被覆写 NULL(载荷缺键 toEntity null·全列覆写面波及 aae019 族在证·单521 考据面)",
       SB.split("|")[1] == "<N>", f"snap={SB}", "🚨预期红")
    ok("B4", "红腿·baz001 被覆写 NULL(第三抽列·验收3 覆写面)",
       SB.split("|")[2] == "<N>", f"snap={SB}", "🚨预期红")
else:
    ok("B2", "绿腿·atb913=文案A 保持(fresh '' 不覆写=病灶消解主断·验收1)",
       SB.split("|")[0] == TXT_A, f"snap={SB}")
    ok("B3", "绿腿·aae019=夹520o 保持(载荷缺键列不覆写·验收3 之一)",
       SB.split("|")[1] == "夹520o", f"snap={SB}")
    ok("B4", "绿腿·baz001=92099901 保持(第三抽列保持·验收3 之二)",
       SB.split("|")[2] == str(BAZ), f"snap={SB}")
ok("B5", "腿 B·atb912='2' 强制(红绿同断)", "|2|" in SB, f"snap={SB}")
ok("B6", "腿 B·四兜底列同断基线(atb91z=K900/aab00e NULL/aab004 NULL/aae011=jiaq·兜底语义保持)",
   SB.split("|")[4] == str(K900) and SB.split("|")[5] == "<N>" and SB.split("|")[6] == "<N>" and SB.split("|")[7] == "jiaq",
   f"snap={SB}")

# ── C 腿·persist 支回归(atb910 不带→SEQ 发号新行·红绿同断) ──
# SEQ_TB91_ATB910 域定谳=5e7 段(现值 50002017 psql 亲拍·r3 课=窗下界 5e8 排除了发号行)→
# 窗=(5e7,9e8) 夹界: 上界排夹具行 9.2e8(绿态夹具 atb913 保持 TXT_B·下界排法不凑效故保留上界)·
# 下界下存量 12 行实弹(50000374~50000520·夹72提交指纹·令文勿动)以 atb913=TXT_B 精确指纹排除。
_CW = f"atb911='11' AND atb913='{TXT_B}' AND atb910>50000000 AND atb910<900000000"
C0 = pg(f"SELECT count(*) FROM tb91 WHERE {_CW}")
j4 = post("/interaction/REQ-tdaa_cont-Commit",
          {"tb90": TB90P,
           "tb91": {"atb911": "11", "atb912": "1", "atb913": TXT_B,
                    "aae036": datetime.now().strftime("%Y-%m-%dT%H:%M:%S")},   # 无 atb910=persist 支(SEQ 发号)
           **OPER})
C1n = pg(f"SELECT atb910||'|'||coalesce(atb912,'<N>')||'|'||coalesce(atb913,'<N>') FROM tb91 "
         f"WHERE {_CW} ORDER BY atb910 DESC LIMIT 1")
C0n = pg(f"SELECT count(*) FROM tb91 WHERE {_CW}")
ok("C1", "腿 C·persist 支 SEQ 发号新行恰 +1(真通道语义·红绿同断)",
   C1n != "" and int(C0n) == int(C0) + 1,
   f"j4={str(j4)[:120]} pre={C0} post={C0n} new={C1n}")
ok("C2", "腿 C·新行 atb912='2'+atb913=载荷值 persist 支零变化(红绿同断)",
   "|2|" in C1n and "|" + TXT_B in C1n, f"new={C1n}")

# ── C1 清场(夹具等值删+发号域夹520指纹收·残 0·存量 12 行夹72提交指纹不命中勿涉) ──
pg(f"DELETE FROM tb93 WHERE atb900={K900}")
pg(f"DELETE FROM tb91 WHERE atb910={K910}")
pg(f"DELETE FROM tb91 WHERE atb911='11' AND atb913 LIKE '夹520%' AND atb910<900000000")
pg(f"DELETE FROM tb90 WHERE atb900={K900}")
r1 = pg(f"SELECT count(*) FROM tb91 WHERE atb910={K910}")
r2 = pg(f"SELECT count(*) FROM tb90 WHERE atb900={K900}")
r3 = pg(f"SELECT count(*) FROM tb93 WHERE atb900={K900}")
r4 = pg(f"SELECT count(*) FROM tb91 WHERE {_CW}")
ok("C1x", "清场残 0 四段(夹具 tb90/tb91/tb93+发号域夹520指纹)", r1 == "0" and r2 == "0" and r3 == "0" and r4 == "0",
   f"tb91={r1} tb90={r2} tb93={r3} seq行={r4}")

print(f"\nSUMMARY {MODE}: PASS={NP} FAIL={NF} RC={1 if NF else 0}")
sys.exit(1 if NF else 0)
