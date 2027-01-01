#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui498_diag.py — 单498 yy/yue 视图层三断红绿对照探针(纯读·零写面零夹具)。

刀面(单文=修形授权直刀·f9 亲读源证坐实):
  (g) YueViewController /wb/yue/detail(修前 :42-44 三 ? 占位 queryForList 零实参=
      BadSqlGrammar→500 月台账六险种点行明细全断·β app114.log:25596 curl 复现; 修前
      :43 atb930=$atb930 字符串内插值=I064 P5 绑参红线)——修后四参全绑参·atb930 空
      省略同 tj0c2 形·LIMIT 500 撤(单301 T1.2 同族自加帽勘正·旧=POJODS REQ 全量行集
      tdcaz_cont.js :109-130+tj0a1Store.ds.js pageSize:10=显示分页非查询帽)——A 腿。
  (h) YyViewController /wb/yy/list(修前 :31 `tc90yyid >= 10000001` 硬编码地板 vs 库内
      真实域 1135..19732 6529 行在役异议数据全部不可见)——修后撤地板+LIMIT 200 同撤
      (同族自加帽·撤地板后 LIMIT 200 仍截真实域至 45 行=缺陷半修)+ORDER DESC→asc
      (tdcg_cont.js :24 setOrder("tc90yyid asc") verbatim·tdcf DS order:"" 自然序实效
      asc)——B 腿。tc90yyid=10000016 合成行(册25 夹具·f9 已裁保留)=修前唯一可见行,
      修后仍在列(B2 对照锚)。
  (i) YyViewController SELECT 列域无 aae136(前端列显面板 aae136__ts 勾选后列头在值
      恒空·库内 aae136 非空 3558 行实拍)——修后补 aae136·前端 tsFmt(yy.js :97)剥
      __ts 后缀读 row.aae136 原键=wire 带原键即通——C 腿。
红(--red·修前基=在役罐 a9aaf1cc(=单508 终罐即本单修前态·md5 换装五证背书·红腿赶
  rebuild 前恒行③))=A1 detail HTTP 500+B1 yy/list 仅 ≥1e7 域行+C1 响应无 aae136 键;
  绿=200+行集非空=DB 精确等(帽撤可证:tj0a1 样本键 10724>500)+真实域样本在列+asc 序
  +aae136 键在值非空=ISO-T 形(前端 tsFmt 链)。
样本键(硬门基线 PG 实拍 2026-12-24·tj0a1_top/tj0b1_top): TJ0A=(202210,1,220100000000)
  10724 行 atb930 37182=1392 行零 NULL; TJ0B=(202601,1,229900000000) 3423 行。
用法: ui498_diag.py [BASE] [RUN] [PGMODE local|ssh70] [--red]
"""
import json, os, shlex, subprocess, sys
from datetime import datetime
import urllib.request

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
__import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
bauth.burllib(BASE)  # 单585 改④: cookie-jar opener 登录(既有 urlopen 调用形零变)
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "local"
RED = "--red" in sys.argv
MODE = "red" if RED else "green"
TS = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

print(f"# BASE={BASE} run={RUN} pg={PGMODE} mode={MODE} script=ui498_diag.py TS={TS}")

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

def get(path, timeout=120):
    """GET 返回 (status, body_obj_or_None)。"""
    try:
        with urllib.request.urlopen(BASE + path, timeout=timeout) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        try: body = json.loads(e.read().decode("utf-8"))
        except Exception: body = None
        return e.code, body

# ── S 段: DB 基线实拍(库证基线谓词恒行·样本键不硬编码幻影常数——以本跑实拍为准) ──
print("── S 段 DB 基线 ──")
yy_min, yy_max, yy_total = [x.strip() for x in pg(
    "SELECT coalesce(min(tc90yyid)::text,''),coalesce(max(tc90yyid)::text,''),count(*) FROM tc90_yy").split("|")]
yy_over = pg("SELECT count(*) FROM tc90_yy WHERE tc90yyid >= 10000001")
yy_e136 = pg("SELECT count(*) FROM tc90_yy WHERE aae136 IS NOT NULL")
yy_cb2  = pg("SELECT count(*) FROM tc90_yy WHERE cbsign = '2'")
yy_cb2r = pg("SELECT count(*) FROM tc90_yy WHERE cbsign = '2' AND tc90yyid >= 10000001")
A_YM, A_A30, A_A20 = "202210", "1", "220100000000"
B_YM, B_A30, B_A20 = "202601", "1", "229900000000"
a1_total = pg(f"SELECT count(*) FROM tj0a1 WHERE aae002={A_YM} AND aaa030={A_A30} AND aaa020='{A_A20}'")
a1_atb   = pg(f"SELECT coalesce(max(atb930)::text,''),count(*) FROM tj0a1 WHERE aae002={A_YM} AND aaa030={A_A30} AND aaa020='{A_A20}' AND atb930=(SELECT max(atb930) FROM tj0a1 WHERE aae002={A_YM} AND aaa030={A_A30} AND aaa020='{A_A20}')")
A_ATB, A_ATB_N = a1_atb.split("|")
b1_total = pg(f"SELECT count(*) FROM tj0b1 WHERE aae002={B_YM} AND aaa030={B_A30} AND aaa020='{B_A20}'")
ok("S0", f"基线实拍: yy 域 {yy_min}..{yy_max} 共 {yy_total}(≥1e7={yy_over})·aae136 非空 {yy_e136}·cbsign'2'={yy_cb2}",
   int(yy_total) > 6000 and int(yy_over) < 20 and int(yy_e136) > 3000, f"tj0a1 样本键 {A_YM}/{A_A30}/{A_A20}={a1_total} 行(atb930 max={A_ATB} {A_ATB_N} 行)·tj0b1={b1_total}")
ok("S1", "帽撤可测性前提: tj0a1 样本键行数 >500(修前帽内被截)", int(a1_total) > 500, f"{a1_total} 行")

Q_A = f"/wb/yue/detail?ym={A_YM}&tab=TJ0A&aaa030={A_A30}&aaa020={A_A20}"
Q_B = f"/wb/yue/detail?ym={B_YM}&tab=TJ0B&aaa030={B_A30}&aaa020={B_A20}"

# ── A 腿: (g) /wb/yue/detail ──
print("── A 腿 yue/detail 三参绑参修复+帽撤 ──")
st, r_full = get(Q_A)
st2, r_bind = get(Q_A + "&atb930=" + A_ATB)
if RED:
    ok("A1", "红腿: detail HTTP 500(三 ? 占位 queryForList 零实参=BadSqlGrammar·全量腿)", st == 500, f"st={st}", "🚨预期红")
    ok("A4", "红腿: atb930 绑参腿同 500(内插值红线在证·零实参总病)", st2 == 500, f"st={st2}", "🚨预期红")
else:
    ok("A1", "硬门①: detail HTTP 200+行集非空(TJ0A 社保·六险种抽一·with atb930)", st2 == 200 and r_bind and len(r_bind) > 0, f"st={st2} n={len(r_bind) if isinstance(r_bind, list) else type(r_bind).__name__}")
    ok("A2", "硬门①+候核①帽撤: 全量腿(无 atb930)行数=DB 精确等(>500=修前帽内必截)", isinstance(r_full, list) and len(r_full) == int(a1_total), f"api={len(r_full) if isinstance(r_full, list) else '?'} db={a1_total}")
    st, r = get(Q_B)
    ok("A3", "硬门①抽二: TJ0B 省医保 200+全量行数=DB 精确等", st == 200 and isinstance(r, list) and len(r) == int(b1_total), f"api={len(r) if isinstance(r, list) else '?'} db={b1_total}")
    ok("A4", "atb930 绑参正确性: 行数=DB 该 atb930 精确等+全行 atb930==样本值", isinstance(r_bind, list) and len(r_bind) == int(A_ATB_N) and all(str(x.get("atb930")) == A_ATB for x in r_bind), f"api={len(r_bind) if isinstance(r_bind, list) else '?'} db={A_ATB_N}")
    n_distinct = len(set(str(x.get("atb930")) for x in r_full)) if isinstance(r_full, list) else 0
    ok("A5", "atb930 空省略(tj0c2 形)=省略不加条件: 全量行集含多 atb930 值(非被隐式过滤)", n_distinct > 1, f"distinct_atb930={n_distinct} (A2 全量 {a1_total} 行)")

# ── B 腿: (h) /wb/yy/list 地板撤+帽撤+序归 ──
print("── B 腿 yy/list 真实域可见 ──")
st, r = get("/wb/yy/list", timeout=180)
n = len(r) if isinstance(r, list) else -1
if RED:
    ok("B1", f"红腿: 无参仅 ≥1e7 地板域行可见(DB over={yy_over})", st == 200 and n == int(yy_over), f"st={st} n={n}", "🚨预期红")
else:
    ok("B1", "硬门②: 无参返回行数=DB 全量精等(真实域全可见+LIMIT 200 撤证)", st == 200 and n == int(yy_total), f"api={n} db={yy_total}")
    ids = set(x.get("tc90yyid") for x in r) if isinstance(r, list) else set()
    mid_sample = pg("SELECT coalesce(max(tc90yyid)::text,'') FROM tc90_yy WHERE tc90yyid BETWEEN 1135 AND 19732")
    fx_in_db = pg("SELECT count(*) FROM tc90_yy WHERE tc90yyid = 10000016")
    fx_in_api = 10000016 in ids
    ok("B2", f"硬门②: 真实域样本在列(域 max+min+中域 max 三锚){' +册25 夹具 10000016 仍在列' if int(fx_in_db) else '(本地库无册25 夹具·跳过夹具锚)'}",
       int(yy_max) in ids and int(yy_min) in ids and (int(mid_sample) in ids if mid_sample else False) and (fx_in_api or not int(fx_in_db)),
       f"max({yy_max})in={int(yy_max) in ids} min({yy_min})in={int(yy_min) in ids} mid_max({mid_sample})in={int(mid_sample) in ids if mid_sample else '-'} fixture_db={fx_in_db} fixture_api={fx_in_api}")
    first_id = r[0].get("tc90yyid") if isinstance(r, list) and r else None
    ok("B3", "序归旧形 asc(tdcg setOrder tc90yyid asc verbatim·tdcf 自然序实效 asc): 首行=DB min", first_id == int(yy_min), f"first={first_id} min={yy_min}")
st, r = get("/wb/yy/list?cbsign=2", timeout=180)
if RED:
    ok("B4", "红腿: cbsign=2 过滤腿=地板域∩过滤基线(地板病在基集不在过滤)", st == 200 and isinstance(r, list) and len(r) == int(yy_cb2r), f"n={len(r) if isinstance(r, list) else '?'} db_floor∩filter={yy_cb2r}", "🚨预期红")
else:
    ok("B4", "cbsign='2' 过滤腿: 行数=DB 精确等(过滤与全量两腿互证)", st == 200 and isinstance(r, list) and len(r) == int(yy_cb2), f"api={len(r) if isinstance(r, list) else '?'} db={yy_cb2}")

# ── C 腿: (i) aae136 死列复活 ──
print("── C 腿 aae136 ──")
st, r = get("/wb/yy/list", timeout=180)
row_any = r[0] if isinstance(r, list) and r else {}
if RED:
    ok("C1", "红腿: 响应键域无 aae136(死列在证)", st == 200 and "aae136" not in row_any, f"keys_has={'aae136' in row_any}", "🚨预期红")
else:
    ok("C1", "硬门③: 响应键域含 aae136", st == 200 and "aae136" in row_any, f"keys_has={'aae136' in row_any}")
    nonnull = sum(1 for x in r if x.get("aae136")) if isinstance(r, list) else 0
    ok("C2", "硬门③: aae136 非空计数=DB 精确等(全量行集)", nonnull == int(yy_e136), f"api={nonnull} db={yy_e136}")
    sample = next((x["aae136"] for x in r if x.get("aae136")), None) if isinstance(r, list) else None
    ok("C3", "前端 tsFmt 链(yy.js :97 剥 __ts 读原键): 值形=ISO-T(可 replace T slice19)", isinstance(sample, str) and len(sample) >= 19 and sample[10] == "T", f"sample={sample}")

print(f"═══ ui498 结果: PASS {NP} / FAIL {NF} · MODE={MODE} ═══")
sys.exit(0 if NF == 0 else 1)
