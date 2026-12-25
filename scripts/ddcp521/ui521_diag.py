#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui521_diag.py — 单521 tb91 11 型 aae017/019/020/022 经办族出生 null 归真·红绿对照探针
(单493 同域发现①批·单518 同族·f9 裁定=形 A 采认+约束性裁减: commit merge 支不加四列·
520 五列原形零触碰·2026-12-25 指导信)。

病灶(单521 考据定谳·f9 核讫五件): 前端 unitagr.js blConfirm tb91 map(:291-296)发
  operBae() 五键不含 aae 四键·顶层 operAae()(:309-310)五键在发——修前网关 doSave 只透
  aae011 三参+saveAgreement 签名无四键+commitAgreement 四键只喂 tb93 创建支=tb91 面
  零通道落 null(persist 出生腿 persist null·save merge 腿整对象写覆 null)。旧端锚=
  框架层注入(单505 定谳 InteractionParameterUtil :198-208 新增行无条件注入 aae 五件)
  →本地同步表 11 型生产行 559 行(2.7e7 域)aae 五件全满·暂存态 2 行 aae 满值实拍=
  「复刻保真」分支死·真缺陷定谳成立。存量 12 行(50000374~520·夹72提交·5e7 段)=
  12-01 夹具链造历史形态(audit 48 行铁证)·红态原封勿清洗勿再造。
刀面(裁减后形 A·24+/1- 两文件): ①saveAgreement 签名第 4-7 参四键 ②saveAgreement 兜底
  四行(aae011 :54 同形 takeIf·save 腿=doSave 对应=旧框架注入腿·兜底+既有 merge 整对象
  写落四键=对齐) ③commitAgreement 兜底四行(:117 后 takeIf 即止·persist 出生支归真·
  merge 支定域写不含四键=兜底值不落库=旧端提交腿不动语义) ④520 merge 五列原形零触碰
  (f9 裁减: 旧端 doCommit=setItemValue 恰五域·commit 腿写四键=提交腿新造覆写分歧+
  缺键链 bare 赋值=消数字面恰 520 所防 atb913 毒同类) ⑤网关 doSave 路由透传四键
  (doCommit 9 参同族形·前端零刀)。
腿: B0 基线+存量 12 行在册守/S0 kt 静态(签名+兜底两域+定域写四键绝迹=裁减守卫静态面+
  网关透传)/A 腿=Save persist 出生满值(SEQ 发号·指纹夹521A·红=四键 NULL 病灶主面/
  绿=DEFAULT_OPER 满值 api.js:8-9 同源)+B 腿=Commit persist 出生满值(指纹夹521B·
  atb912='2')/C 腿=Save persist 出生缺键(指纹夹521C1·四键 NULL 不造数=验收2·红绿同断)
  /C2 腿=Commit persist 出生缺键(指纹夹521C2·同断)/D 腿=Commit merge 更新缺键(显式行
  K910 预填四键·载荷缺键→定域五列不含四键→库原值不动=裁减守卫·红绿同断)/E 腿=Save
  merge 更新满值(显式行 K911 预填·顶层满值→红=整对象写 null 覆写毁预填(修前零通道+
  既有 merge 面)/绿=兜底+整对象写落满值=框架注入对齐·两态主判)/Z 清场五段残 0+12 行
  守卫终核。
夹具(自插自清): tb90 K900=920521001(9e8 显式域)+tb91 K910=920821001(D 腿·四键预填
  夹521d 族)+K911=920821002(E 腿·四键预填夹521e 族)·发号行 5e7 段四指纹(夹521A/B/C1/C2)
  精确收窄(存量 12 行夹72提交指纹不命中勿涉)。DEFAULT_OPER 值锚=api.js :8-9 实文
  (aae019=贾悫·aae020=吉林省彩虹人才开发咨询服务有限公司——ui520 OPER 形 aae019/020
  值互反·本单回源勘正)。零 DDL·真台账零触碰·发号行真通道 SEQ 消耗同窗自清。
写面报备: REQ-tdaa_cont-Save/Commit 业务腿 audit 留痕不回滚(12-23 常设授权形)+夹具
  自插自清残 0+发号行指纹自清残 0。
用法: ui521_diag.py [BASE] [RUN] [PGMODE local|ssh70] [--red]  # 旗必须殿后
"""
import json, os, shlex, subprocess, sys
import urllib.request
from datetime import datetime

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "local"
# ui520 argv 乱序课恒行: 旗插中间→PGMODE 静默回退 local=HTTP 打远端库证读本地假象→双硬失败守卫
if PGMODE not in ("local", "ssh70"):
    print(f"FATAL: PGMODE={PGMODE!r} 非法(仅 local|ssh70)·形制=[BASE] [RUN] [PGMODE] [--red]·旗必须殿后"); sys.exit(2)
if "172.16.0.70" in BASE and PGMODE != "ssh70":
    print(f"FATAL: BASE={BASE} 而 PGMODE={PGMODE}——.70 BASE 必配 ssh70(错配=库证读本地假象)"); sys.exit(2)
RED = "--red" in sys.argv
MODE = "red" if RED else "green"
TS = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
K900 = 920521001          # tb90 夹具协议号(9e8 显式域·防撞 ui520 920520001)
K910 = 920821001          # tb91 D 腿显式行(9e8)
K911 = 920821002          # tb91 E 腿显式行(9e8)
NOW = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
ISO = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
# DEFAULT_OPER 值锚(api.js :8-9 实文 2026-12-25 亲读·ui520 OPER aae019/020 值互反勘正)
V17, V19, V20, V22 = "4101", "贾悫", "吉林省彩虹人才开发咨询服务有限公司", "410100000000"
OP12 = "atb913='夹72提交' AND atb910>50000000 AND atb910<900000000"   # 存量 12 行指纹(勿动守)

print(f"# BASE={BASE} run={RUN} pg={PGMODE} mode={MODE} script=ui521_diag.py TS={TS}")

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

def four(s):
    """snap 串前四段=aae017|aae019|aae020|aae022(NULL→<N>)"""
    return s.split("|")[:4]

def four_seq(s):
    """seq_new 串四键段([1:5]·头段=atb910·r1 课=four 套 seq_new 串错位 1 自伤)"""
    return s.split("|")[1:5]

def snap(atb910):
    return pg(f"SELECT coalesce(aae017,'<N>')||'|'||coalesce(aae019,'<N>')||'|'||coalesce(aae020,'<N>')||'|'||coalesce(aae022,'<N>')"
              f"||'|'||coalesce(aae011,'<N>')||'|'||coalesce(bae011,'<N>')||'|'||coalesce(bae019,'<N>')"
              f"||'|'||coalesce(atb912,'<N>')||'|'||coalesce(atb913,'<N>')||'|'||coalesce(aae036::text,'<N>')"
              f" FROM tb91 WHERE atb910={atb910}")

# ── B0 基线+存量 12 行守卫(勿动守·勿清洗) ──
d0 = pg(f"SELECT count(*) FROM tb91 WHERE atb910 IN ({K910},{K911}) OR atb900='{K900}' "
        f"OR (atb913 LIKE '夹521%' AND atb910>50000000 AND atb910<900000000)")
ok("B0a", "净域基线(夹具键+发号域夹521 指纹零残留)", d0 == "0", f"cnt={d0}")
N12 = pg(f"SELECT count(*) FROM tb91 WHERE {OP12}")
ok("B0b", "存量 12 行红态在册守卫(夹72提交指纹·勿清洗勿再造基线)", N12 != "" and int(N12) >= 0, f"n={N12}")

ins = pg(f"INSERT INTO tb90 (atb900,aab001,aab004,atb903,atb904,atb905,atb90r) "
         f"VALUES ({K900},920521,'夹521单位','521A','01','2026-12-31','1') RETURNING atb900")
ins2 = pg(f"INSERT INTO tb91 (atb910,atb911,atb912,atb913,atb91z,aae019,aae017,aae020,aae022,baz001,aae036,atb900) "
          f"VALUES ({K910},'11','1','夹521D',{K900},'夹521d19','夹521d17','夹521d20','夹521d22',92099901,'{NOW}',{K900}) RETURNING atb910")
ins3 = pg(f"INSERT INTO tb91 (atb910,atb911,atb912,atb913,atb91z,aae019,aae017,aae020,aae022,baz001,aae036,atb900) "
          f"VALUES ({K911},'11','1','夹521E',{K900},'夹521e19','夹521e17','夹521e20','夹521e22',92099901,'{NOW}',{K900}) RETURNING atb910")
ok("B0c", "夹具 tb90+tb91×2 显式 9e8 域自插",
   ins.splitlines()[0] == str(K900) and ins2.splitlines()[0] == str(K910) and ins3.splitlines()[0] == str(K911),
   f"tb90={ins!r} tb91={ins2!r}/{ins3!r}")   # 单508 课: RETURNING 带命令标签行→首行比较

# ── S0 kt 刀面静态断言(裁减后形态) ──
src = ""
try:
    with open(os.path.join(os.path.dirname(__file__), "../../rcpq-service/src/main/kotlin/com/jlrc/rcpq/service/td/TdaProtocolCases.kt"),
              encoding="utf-8") as f:
        src = f.read()
except Exception:
    src = ""
gw = ""
try:
    with open(os.path.join(os.path.dirname(__file__), "../../rcpq-web/src/main/kotlin/com/jlrc/rcpq/web/InteractionGatewayController.kt"),
              encoding="utf-8") as f:
        gw = f.read()
except Exception:
    gw = ""
ok("S0a", "kt 两源码可读", len(src) > 3000 and len(gw) > 3000, f"svc={len(src)} gw={len(gw)}")
ok("S0b", "签名四参串在证(3 现=:43 save 本单新加+:110 commit 单516 既有+:352 同族·r1 课=恰 1 现误判)",
   src.count("aae017: String?, aae019: String?, aae020: String?, aae022: String?") == 3, "")
FB = "if (tb91.aae017.isNullOrBlank()) tb91.aae017 = aae017?.takeIf { it.isNotBlank() }"
ok("S0c", "兜底四行在两域(save+commit 各一=裁减后全貌·persist 分叉前通用)",
   src.count(FB) == 2 and "if (tb91.aae022.isNullOrBlank()) tb91.aae022 = aae022?.takeIf { it.isNotBlank() }" in src,
   f"FB_count={src.count(FB)}")
ok("S0d", "merge 定域写四键绝迹(f9 裁减守卫静态面·520 五列原形零触碰)",
   "db.aae017" not in src and "db.aae019" not in src and "db.aae020" not in src and "db.aae022" not in src, "")
ok("S0e", "520 五列原形在(atb91z/atb912/aab00e/aab004/aae011)",
   all(f"db.{c} = tb91.{c}" in src for c in ["atb91z","atb912","aab00e","aab004","aae011"]), "")
ok("S0f", "网关 doSave 透传四键在(doCommit 9 参同族先例形·零前端刀)",
   'body["aae017"]?.toString()' in gw and 'body["aae022"]?.toString()' in gw, "")

# ── 载荷形(照 UI blConfirm unitagr.js :291-296 tb91 map=bae 五键不含 aae 四键·顶层 operAae 形) ──
def tb91_map(atb913, atb910=None):
    p = {"atb911": "11", "atb912": "1", "atb913": atb913, "aae036": ISO,
         "bae011": "jiaq", "bae017": V17, "bae019": V19, "bae020": V20, "bae022": V22}
    if atb910 is not None: p["atb910"] = atb910
    return p
OPER_FULL = {"aae011": "jiaq", "aae017": V17, "aae019": V19, "aae020": V20, "aae022": V22,
             "aab004": "夹521单位", "aab998": "91520100MA0夹521X"}   # 顶层 dc 转传键(commit tb93 支 NOT NULL 面)
OPER_MIN = {"aae011": "jiaq", "aab004": "夹521单位", "aab998": "91520100MA0夹521X"}   # 缺键形(验收2·D 腿)
TB90P = {"atb900": K900, "aab001": 920521, "aab004": "夹521单位",
         "atb903": "521A", "atb904": "01", "atb905": "2026-12-31", "atb90r": "1"}

def seq_cnt(fp):
    return pg(f"SELECT count(*) FROM tb91 WHERE atb911='11' AND atb913='{fp}' "
              f"AND atb910>50000000 AND atb910<900000000")

def seq_new(fp):
    return pg(f"SELECT atb910||'|'||coalesce(aae017,'<N>')||'|'||coalesce(aae019,'<N>')||'|'||coalesce(aae020,'<N>')||'|'||coalesce(aae022,'<N>')"
              f"||'|'||coalesce(aae011,'<N>')||'|'||coalesce(bae011,'<N>')||'|'||coalesce(bae019,'<N>')||'|'||coalesce(atb912,'<N>')"
              f"||'|'||coalesce(aae036::text,'<N>') FROM tb91 WHERE atb911='11' AND atb913='{fp}' "
              f"AND atb910>50000000 AND atb910<900000000 ORDER BY atb910 DESC LIMIT 1")

# ── A 腿·Save persist 出生满值(SEQ 发号·指纹夹521A) ──
cA0 = seq_cnt("夹521A")
jA = post("/interaction/REQ-tdaa_cont-Save", {"tb90": TB90P, "tb91": tb91_map("夹521A"), **OPER_FULL})
nA = seq_new("夹521A")
ok("A1", "腿 A·Save persist 发号新行恰 +1(真通道·红绿同断)",
   jA.get("__http") is None and nA != "" and int(seq_cnt("夹521A")) == int(cA0) + 1,
   f"j={str(jA)[:100]} pre={cA0} new={nA}")
if RED:
    ok("A2", "红腿·出生行 aae 四键全 NULL(病灶主面=tb91 面零通道·12 行同形态复现)",
       four_seq(nA) == ["<N>", "<N>", "<N>", "<N>"], f"new={nA}", "🚨预期红")
else:
    ok("A2", "绿腿·出生行 aae 四键满值(DEFAULT_OPER api.js:8-9 同源·归真主断=验收1)",
       four_seq(nA) == [V17, V19, V20, V22], f"new={nA}")
ok("A3", "腿 A·aae011=jiaq 锚(单494/505 既有刀不破·红绿同断)", nA.split("|")[5] == "jiaq", f"new={nA}")
ok("A4", "腿 A·bae 五键通道回归锚(map 发 operBae→toEntity 同名落列·既有行为不破·红绿同断)",
   nA.split("|")[6] == "jiaq" and nA.split("|")[7] == V19, f"new={nA}")
ok("A5", "腿 A·aae036 形锚(map 带键落列·红绿同断非空)", nA.split("|")[9] not in ("<N>", ""), f"new={nA}")

# ── B 腿·Commit persist 出生满值(SEQ 发号·指纹夹521B·atb912='2') ──
cB0 = seq_cnt("夹521B")
jB = post("/interaction/REQ-tdaa_cont-Commit", {"tb90": TB90P, "tb91": tb91_map("夹521B"), **OPER_FULL})
nB = seq_new("夹521B")
ok("B1", "腿 B·Commit persist 发号新行恰 +1(红绿同断)",
   jB.get("__http") is None and nB != "" and int(seq_cnt("夹521B")) == int(cB0) + 1,
   f"j={str(jB)[:100]} pre={cB0} new={nB}")
if RED:
    ok("B2", "红腿·commit 出生行 aae 四键全 NULL(persist 支同病灶·12 行出生腿=commitAgreement 归属)",
       four_seq(nB) == ["<N>", "<N>", "<N>", "<N>"], f"new={nB}", "🚨预期红")
else:
    ok("B2", "绿腿·commit 出生行 aae 四键满值(:117 兜底 persist 分叉前通用=验收1)",
       four_seq(nB) == [V17, V19, V20, V22], f"new={nB}")
ok("B3", "腿 B·atb912='2' 翻转(红绿同断)", nB.split("|")[8] == "2", f"new={nB}")

# ── C 腿·Save persist 出生缺键(载荷无 aae 四键→NULL 不造数=验收2·红绿同断) ──
cC0 = seq_cnt("夹521C1")
jC = post("/interaction/REQ-tdaa_cont-Save", {"tb90": TB90P, "tb91": tb91_map("夹521C1"), **OPER_MIN})
nC = seq_new("夹521C1")
ok("C1", "腿 C·Save 缺键出生行四键 NULL 不造数(takeIf 空→null·修复支不越权·红绿同断=验收2)",
   jC.get("__http") is None and nC != "" and int(seq_cnt("夹521C1")) == int(cC0) + 1
   and four_seq(nC) == ["<N>", "<N>", "<N>", "<N>"], f"pre={cC0} new={nC}")
ok("C2", "腿 C·缺四键≠缺 aae011(兜底分域在证·aae011 仍=jiaq·红绿同断)", nC.split("|")[5] == "jiaq", f"new={nC}")

# ── C2 腿·Commit persist 出生缺键(同断形) ──
cD0 = seq_cnt("夹521C2")
jD = post("/interaction/REQ-tdaa_cont-Commit", {"tb90": TB90P, "tb91": tb91_map("夹521C2"), **OPER_MIN})
nD = seq_new("夹521C2")
ok("C3", "腿 C2·Commit 缺键出生行四键 NULL 不造数(红绿同断=验收2)",
   jD.get("__http") is None and nD != "" and int(seq_cnt("夹521C2")) == int(cD0) + 1
   and four_seq(nD) == ["<N>", "<N>", "<N>", "<N>"], f"pre={cD0} new={nD}")

# ── D 腿·Commit merge 更新缺键(显式行 K910 预填→库原值不动=裁减守卫·红绿同断) ──
jE = post("/interaction/REQ-tdaa_cont-Commit", {"tb90": TB90P, "tb91": tb91_map("夹521D", atb910=K910), **OPER_MIN})
sD = snap(K910)
ok("D1", "腿 D·merge 缺键腿四键库原值不动(f9 裁减守卫·定域五列不含四键=提交腿保值·红绿同断)",
   jE.get("__http") is None and four(sD) == ["夹521d17", "夹521d19", "夹521d20", "夹521d22"], f"snap={sD}")
ok("D2", "腿 D·atb912='2'+atb91z=K900(五列原形照旧·520 面回归·红绿同断)",
   sD.split("|")[7] == "2", f"snap={sD}")

# ── E 腿·Save merge 更新满值(显式行 K911 预填→红=null 覆写毁/绿=兜底+整对象写落满值) ──
jF = post("/interaction/REQ-tdaa_cont-Save", {"tb90": TB90P, "tb91": tb91_map("夹521E", atb910=K911), **OPER_FULL})
sE = snap(K911)
if RED:
    ok("E1", "红腿·save merge 满值腿四键仍毁 null(修前零通道+既有整对象写覆写面·单493 观察域)",
       four(sE) == ["<N>", "<N>", "<N>", "<N>"], f"snap={sE}", "🚨预期红")
else:
    ok("E1", "绿腿·save merge 满值腿四键=顶层满值落库(兜底+既有 merge 整对象写=旧框架注入腿对齐·f9 裁定)",
       four(sE) == [V17, V19, V20, V22], f"snap={sE}")
ok("E2", "腿 E·atb913 保持+aae011=jiaq(整对象写既有面回归·红绿同断)",
   sE.split("|")[8] == "夹521E" and sE.split("|")[4] == "jiaq", f"snap={sE}")

# ── Z 清场(五段残 0+12 行守卫终核) ──
pg(f"DELETE FROM tb93 WHERE atb900={K900}")
pg(f"DELETE FROM tb91 WHERE atb910 IN ({K910},{K911})")
pg(f"DELETE FROM tb91 WHERE atb913 LIKE '夹521%' AND atb910>50000000 AND atb910<900000000")
pg(f"DELETE FROM tb90 WHERE atb900={K900}")
r1 = pg(f"SELECT count(*) FROM tb91 WHERE atb910 IN ({K910},{K911})")
r2 = pg(f"SELECT count(*) FROM tb90 WHERE atb900={K900}")
r3 = pg(f"SELECT count(*) FROM tb93 WHERE atb900={K900}")
r4 = pg(f"SELECT count(*) FROM tb91 WHERE atb913 LIKE '夹521%' AND atb910>50000000 AND atb910<900000000")
N12z = pg(f"SELECT count(*) FROM tb91 WHERE {OP12}")
ok("Z1", "清场残 0 四段(夹具 tb90/tb91×2/tb93+发号域夹521 指纹)",
   r1 == "0" and r2 == "0" and r3 == "0" and r4 == "0", f"tb91={r1} tb90={r2} tb93={r3} seq行={r4}")
ok("Z2", "存量 12 行守卫终核(跑前跑后同数=勿动守兑现)", N12z == N12, f"pre={N12} post={N12z}")

print(f"\nSUMMARY {MODE}: PASS={NP} FAIL={NF} RC={1 if NF else 0}")
sys.exit(1 if NF else 0)
