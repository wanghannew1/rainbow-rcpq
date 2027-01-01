#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui505_diag.py — 单505 tb91.aae011 写面分歧 红绿对照探针(UI 真提交腿+库证腿+消费面列表腿)。

写面分歧考据(令文三件齐·todo/20261223-505):
  旧写点锚=非页面/服务层——Unieap interaction 通道框架层注入: cp33.jar
  LemisLoggingBusinessMgr.java :70-79(AOP 环绕一切 interaction·对每 dataStore 调 initConstants)
  →InteractionParameterUtil.java :198-208(pojo.isNewModified() 新增行无条件注入七件
  baz001/aae011/017/019/020/022/036=会话经办·context 注入 :88)。旧页面 tdbl_cont.js :278-286
  addRow 五件(atb911:'26'/atb912:'2'/aae019/aae020/aae036·不含 aae011)+tdblService.java :40-44
  整行直存本体零填充——运行时证据: 旧同步 26 型 926 行 aae011/017/019/020/036 全 926/926 满值
  (本地 PG 实拍·liuy 283/jiaq 81/zhangyy 83…)。
  新写点锚=emplq.js blConfirm(:427-434 tb91 map 八键与旧 addRow+doConfirm 同形 verbatim·
  :436 载荷顶层 aae011: u.aae011 已发)→InteractionGatewayController :464 archiveForTransfer
  三参不收顶层 aae011→TdbeTdblCases.archiveForTransfer applyRow 只落 tb91 map 载荷列→
  落库 aae011 NULL(.70 50000283 库证·单490)。
  消费面定谳=活(query.js :27-36 hff「提交审核信息查询」页签·V_TC90_TB91 提交面·
  REQ-6f9ea6c45f0c4375ae983c5dfe3afa6a·fixed 过滤 [{c:atb911,in,v:20,21,23,25,26,27},
  {c:aae011,eq,oper:true}]=旧 tdhff_cont.js :61 硬拼逐字·wire 组装 :257-264 __fx JSON)——
  aae011 NULL→提交人自己查不到已提交行(eq 不命中 NULL)=追溯断链实锤→支持修刀。
刀面(服务端写面·令文域·transferApply :54 单508 同族形):
  TdbeTdblCases.archiveForTransfer 增第 4 参 aae011:String?(网关 :464 顶层拆键透传)·
  仅新建支(atb910==null)注入=旧 initConstants isNewModified 语义(已存在支=更新行不动·
  对齐旧 isDataModified 只填 baz002)·载荷/会话透传缺键=null 不造数。
  同根候裁申报勿自扩: 旧注入七件族——新端同型缺口 aae017/aae022 在证(旧落库全满·新端
  archiveForTransfer 不收不填落 NULL)·令文刀向只点名 aae011→017/022 回执候裁。
探针腿:
  S0 服执源恒守(ui490 同码零写)+U 腿=playwright emplq bl 真提交恰一次(e2e 步11b 同流形·
  候选序 39612/37225/37226 出行→迁入→提交→confirm 确定→alert 成功+REQ-047bd90c 实发);
  D 腿=库证(D1 恰+1/D2 aae011 非空两态同断·单518 勘形=单505 修在基线罐/D3 绿=jiaq wire DEFAULT_OPER 同源/
  D4 列形基线逐列对照 .70 50000283 形 atb911/atb912/atb913 拼串/atb900 分号串/atb931/019/020/036
  红绿同断=基线形回归证)+单518: D4i/D4j aae017/aae022 分态(红=NULL 病灶在证/绿=DEFAULT_OPER
  同源 4101/410100000000·候选 B=前端 map 补键 applyRow 反射落列零服务端刀)+N 腿=空载荷腿
  (直调 REQ-047bd90c tb91 map 恰缺 017/022·缺键=null 不造数两态同断·真通道 SEQ 发号自产行
  C1 同窗自清)+L 腿=消费面列表腿(GET REQ-6f9e __fx eq jiaq 真 wire 复刻 query.js
  buildQ 形·单518 勘形=hits=1 两态同断·单505 修在基线)+C1 清场(tb91 26 型三界收 atb910>B0+
  atb911='26'+aae036>=TS / tc90_list 归档行段位收 atb910>B0·e2e 步12 同形)残 0。
写面报备: UI 真提交腿=REQ 业务腿 audit 留痕不回滚(12-23 常设授权形)+自产 tb91/tc90_list 行
  段位时窗双界自清(e2e 步12 恒行先例·同步表自产段收形); 零 DDL·零夹具插入(真台账行只读)。
用法: ui505_diag.py [BASE] [RUN] [PGMODE local|ssh70] [--red]
"""
import json, os, shlex, subprocess, sys, time
import urllib.parse, urllib.request
from datetime import datetime

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
__import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
bauth.burllib(BASE)  # 单585 改④: 混合形补 urllib opener 登录(直连受保护 API 腿带会话)
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "local"
RED = "--red" in sys.argv
MODE = "red" if RED else "green"
TS = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

print(f"# BASE={BASE} run={RUN} pg={PGMODE} mode={MODE} script=ui505_diag.py TS={TS}")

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
    return (r.stdout or "").strip()

# ── B0 段位/时窗基线(e2e 步12 同形) ──
B0 = pg("SELECT coalesce(max(atb910),0) FROM tb91")
ok("B0", "段位基线+时窗取定", B0.isdigit(), f"B0={B0} TS={TS}")

# ── S0 服执源恒守腿(ui490 同码·零写) ──
import urllib.request as _ur
src = ""
try:
    with _ur.urlopen(BASE + "/js/pages/emplq.js", timeout=15) as r:
        src = r.read().decode("utf-8", "replace")
except Exception as e:
    src = ""
ok("S0", "服执源含 lxNow 定义+单490 注+catch 分型(恒守)",
   "function lxNow()" in src and "388 拆页帮手丢失族第二例" in src and 'e !== "cancel"' in src,
   f"len={len(src)}")

# ── U 腿: playwright emplq bl 真提交恰一次(e2e 步11b 同流形) ──
new_atb910 = None
try:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pgp = b.new_page()
        __import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
        bauth.bpage(pgp, BASE)  # 单585 改④: 登录腿(context 注 cookie·守卫开罐形)
        pgp.set_default_timeout(9000)
        cap = []
        pgp.on("response", lambda r: cap.append(r.status) if "REQ-047bd90c" in r.url else None)
        pgp.goto(f"{BASE}/?tab=emplq", wait_until="domcontentloaded")
        pgp.wait_for_timeout(3500)
        pbl = pgp.locator("div[id='pane-bl']")
        pgp.locator(".el-tabs__item:visible", has_text="变更结算单元调转").first.click()
        pgp.wait_for_timeout(1200)

        def sel_of(label):
            return pbl.locator("label", has_text=label).first.locator(
                "xpath=following::*[contains(@class,'el-select')][1]").first

        def opts_now():
            return pgp.locator(".el-select-dropdown:visible .el-select-dropdown__item").evaluate_all(
                "els => els.map(e => e.textContent.trim())")

        chosen = None
        for cand in ["(39612)", "(37225)", "(37226)"]:   # e2e 步11b 同候选序(单486 g06 t33 形)
            sel = sel_of("调转前结算单元")
            sel.click(); pgp.wait_for_timeout(600)
            items = pgp.locator(".el-select-dropdown:visible .el-select-dropdown__item")
            texts = opts_now()
            hit = next((i for i, t in enumerate(texts) if cand in (t or "")), None)
            if hit is None:
                pgp.click("body"); pgp.wait_for_timeout(300)
                continue
            items.nth(hit).click(); pgp.wait_for_timeout(2800)
            if pbl.locator(".el-table").nth(0).locator(".el-table__row").count() >= 1:
                chosen = texts[hit]
                break
        ok("U1", "UI 腿·调转前单元出行", bool(chosen), f"unit={chosen!r}")
        sel2 = sel_of("调转后结算单元")
        sel2.click(); pgp.wait_for_timeout(600)
        items = pgp.locator(".el-select-dropdown:visible .el-select-dropdown__item")
        texts = opts_now()
        tgt = None
        for i, t in enumerate(texts):          # 目标须异单元(旧守卫: 同单元拦)
            if t and t != chosen:
                items.nth(i).click(); tgt = t; break
        pgp.wait_for_timeout(500)
        row = pbl.locator(".el-table").nth(0).locator(".el-table__row").first
        row.locator(".el-checkbox").first.click(); pgp.wait_for_timeout(400)
        pbl.locator("button:visible", has_text="调转>>").first.click()
        pgp.wait_for_timeout(1000)
        rr = pbl.locator(".el-table").nth(1).locator(".el-table__row").count()
        ok("U2", "UI 腿·行迁入待调转清单", rr == 1, f"right={rr} target={tgt!r}")
        pbl.locator("button", has_text="提交到审核").first.click()
        pgp.wait_for_timeout(1000)
        ctext = atext = ""
        try:
            mb = pgp.locator(".el-message-box:visible").first
            ctext = mb.inner_text() if mb.count() else ""
            mb.locator("button", has_text="确定").first.click()
            pgp.wait_for_timeout(2500)
            mb2 = pgp.locator(".el-message-box:visible").first
            atext = mb2.inner_text() if mb2.count() else ""   # 成功 alert 异步二段读(g06 t31 形)
            if atext:
                mb2.locator("button", has_text="确定").first.click()
        except Exception as e:
            atext = f"EXC {type(e).__name__}: {str(e)[:80]}"
        ok("U3", "UI 腿·提交成功 alert+REQ-047bd90c 实发",
           "已经提交成功" in atext and len(cap) >= 1,
           f"confirm={ctext[:16]!r} alert={atext[:44]!r} reqs={cap}")
        pgp.wait_for_timeout(1500)
        b.close()
except ImportError as e:
    ok("U1", "UI 腿·playwright 不可用(环境缺依赖·非业务失败)", False, str(e)[:80], "ENV")
except Exception as e:
    ok("U1", "UI 腿·UI 流程异常(如实申报)", False, f"{type(e).__name__}: {str(e)[:120]}")

# ── D 腿: 库证 ──
rows = pg(f"SELECT atb910, coalesce(atb911,'<NULL>'), coalesce(atb912,'<NULL>'), "
          f"coalesce(atb913,'<NULL>'), coalesce(atb900,'<NULL>'), coalesce(atb931,'<NULL>'), "
          f"coalesce(aae011,'<NULL>'), coalesce(aae017,'<NULL>'), coalesce(aae019,'<NULL>'), "
          f"coalesce(aae020,'<NULL>'), coalesce(aae022,'<NULL>'), coalesce(aae036::text,'<NULL>') "
          f"FROM tb91 WHERE atb911='26' AND atb910>{B0} AND aae036>='{TS}'::timestamp ORDER BY atb910")
n_new = len(rows.splitlines()) if rows else 0
ok("D1", "tb91 26 型新行恰+1", n_new == 1, f"n={n_new}")

if n_new >= 1:
    r0 = rows.splitlines()[0].split("|")
    new_atb910 = r0[0]
    e011, e017, e019, e020, e022, e036 = r0[6], r0[7], r0[8], r0[9], r0[10], r0[11]
    # D2 aae011 分态(单518 勘形: 单505 修已在基线罐 27c7295e·两态同断回归守卫)
    ok("D2", "aae011 非空(单505 修在基线·两态同断)", e011 not in ("<NULL>", ""), f"aae011={e011}")
    if not RED:
        ok("D3", "aae011=wire 会话经办 jiaq(DEFAULT_OPER 同源)", e011 == "jiaq", f"aae011={e011}")
    # D4 列形基线逐列(对照 .70 50000283 形·红绿同断=基线形回归证)
    ok("D4a", "atb911='26'", r0[1] == "26", f"atb911={r0[1]}")
    ok("D4b", "atb912='2'", r0[2] == "2", f"atb912={r0[2]}")
    ok("D4c", "atb913 拼串 verbatim(含『,请审核』)", "，请审核" in r0[3] or ",请审核" in r0[3], f"atb913={r0[3][:50]!r}")
    ok("D4d", "atb900 旧;新 分号串", ";" in r0[4], f"atb900={r0[4]!r}")
    ok("D4e", "atb931 非空(目标单元名)", r0[5] not in ("<NULL>", ""), f"atb931={r0[5]!r}")
    ok("D4f", "aae019 非空", e019 not in ("<NULL>", ""), f"aae019={e019}")
    ok("D4g", "aae020 非空", e020 not in ("<NULL>", ""), f"aae020={e020}")
    ok("D4h", "aae036 非空", e036 not in ("<NULL>", ""), f"aae036={e036}")
    # D4i/D4j 单518: aae017/aae022 分态(候选 B map 补键·红=NULL 病灶在证/绿=DEFAULT_OPER 同源真值)
    if RED:
        ok("D4i", "aae017 修前=NULL(红病灶在证)", e017 == "<NULL>", f"aae017={e017}")
        ok("D4j", "aae022 修前=NULL(红病灶在证)", e022 == "<NULL>", f"aae022={e022}")
    else:
        ok("D4i", "aae017 修后=4101(DEFAULT_OPER 同源·分歧闭合)", e017 == "4101", f"aae017={e017}")
        ok("D4j", "aae022 修后=410100000000(DEFAULT_OPER 同源·分歧闭合)", e022 == "410100000000", f"aae022={e022}")
else:
    ok("D2", "aae011 分态(无新行·D1 已 FAIL)", False, "skip")

# ── N 腿(单518·缺键=null 不造数空载荷腿·两态同断): 直调 REQ-047bd90c·tb91 map 照 UI 形但
# 恰缺 017/022(顶层 aae011 照发)——applyRow 反射只落 map 键→缺键列 NULL 不造数。UI 行链回读
# (atb900 分号串+tc90_list atc900s)·真通道 SEQ 发号自产行·C1 同窗自清。 ──
if new_atb910:
    _r1 = pg(f"SELECT atb900, coalesce(atb931,'<NULL>'), coalesce(atb913,'<NULL>') FROM tb91 WHERE atb910={new_atb910}")
    _a90s = pg(f"SELECT string_agg(atc900::text, ',' ORDER BY atc900) FROM tc90_list WHERE atb910={new_atb910}")
    if _r1 and "|" in _r1 and _a90s:
        _p = _r1.split("|")
        _ab900, _ab931, _a913 = _p[0], _p[1], _p[2]
        _ab930n = _ab900.split(";")[-1]
        _body = {"atc900s": [int(x) for x in _a90s.split(",")], "atb930": _ab930n,
                 "tb91": {"atb911": "26", "atb912": "2", "atb913": _a913, "atb931": _ab931,
                          "atb900": _ab900, "aae019": "贾悫", "aae020": "吉林省彩虹人才开发咨询服务有限公司",
                          "aae036": datetime.now().strftime("%Y-%m-%d %H:%M:%S")},
                 "aae011": "jiaq"}
        _err = ""
        try:
            _rq = urllib.request.Request(
                f"{BASE}/interaction/REQ-047bd90ca8f54b798ed71d49ba3fab1e",
                data=json.dumps(_body).encode("utf-8"), headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(_rq, timeout=30) as _r:
                _r.read()
        except Exception as e:
            _err = f"{type(e).__name__}: {str(e)[:80]}"
        _cnt = pg(f"SELECT count(*) FROM tb91 WHERE atb911='26' AND atb910>{B0} AND aae036>='{TS}'::timestamp")
        _nmax = pg(f"SELECT coalesce(max(atb910),0) FROM tb91 WHERE atb911='26' AND atb910>{B0} AND aae036>='{TS}'::timestamp")
        _got = pg(f"SELECT coalesce(aae011,'<NULL>'), coalesce(aae017,'<NULL>'), coalesce(aae022,'<NULL>') "
                  f"FROM tb91 WHERE atb910={_nmax}") if (_cnt == "2" and _nmax != str(new_atb910)) else ""
        if _got and "|" in _got:
            _np = _got.split("|")
            ok("N1", "空载荷腿·缺 017/022 落 NULL 不造数(两态同断)",
               _np[1] == "<NULL>" and _np[2] == "<NULL>",
               f"n={_cnt} atb910={_nmax} 011={_np[0]} 017={_np[1]} 022={_np[2]} err={_err}")
        else:
            ok("N1", "空载荷腿·新行未落/计数不合(直调失败如实报)", False,
               f"n={_cnt} max={_nmax} expect=2 err={_err}")
    else:
        ok("N1", "空载荷腿·UI 行链回读缺(skip·如实报)", False, f"r1={_r1!r} a90s={_a90s!r}")
else:
    print("# NOTE N 腿 skip(无 UI 新行)")

# ── L 腿: 消费面列表腿(query.js hff 真 wire 复刻·buildQ :257-264 __fx JSON 形) ──
def hff_query(aae011_val, atb910=None):
    fx = json.dumps([
        {"c": "atb911", "o": "in", "v": "20,21,23,25,26,27"},
        {"c": "aae011", "o": "eq", "v": aae011_val}])
    pr = {"__fx": fx, "page": "1", "pageSize": "50"}
    if atb910: pr["atb910"] = str(atb910)   # QueryExecutor 等值绑参(buildQ fields 同形)·收窄到本行防主键升序分页假象
    q = urllib.parse.urlencode(pr)
    try:
        with _ur.urlopen(f"{BASE}/interaction/REQ-6f9ea6c45f0c4375ae983c5dfe3afa6a?{q}", timeout=30) as r:
            return json.loads(r.read().decode("utf-8", "replace"))
    except Exception as e:
        return {"error": str(e)[:120]}

if new_atb910:
    rj = hff_query("jiaq", new_atb910)
    hits = [row for row in (rj.get("rows") or []) if str(row.get("atb910")) == str(new_atb910)]
    # L1 单518 勘形: aae011 已修在基线→eq 命中两态同断(单505 修复回归守卫)
    ok("L1", "消费面列表腿·eq jiaq 查得到本行(单505 修在基线·两态同断)",
       len(hits) == 1, f"total={rj.get('totalCount')} hits={len(hits)} err={rj.get('error','')}")

# ── C1 清场腿(tb91 三界收+tc90_list 段位收·e2e 步12 同形·同步表自产段收形) ──
d1 = pg(f"DELETE FROM tb91 WHERE atb911='26' AND atb910>{B0} AND aae036>='{TS}'::timestamp")
d2 = pg(f"DELETE FROM tc90_list WHERE atb910>{B0} AND aae100='0' AND atb90r='2' AND atc90x IS NOT NULL")
r0c = pg(f"SELECT (SELECT count(*) FROM tb91 WHERE atb911='26' AND atb910>{B0} AND aae036>='{TS}'::timestamp)"
         f"||'/'||(SELECT count(*) FROM tc90_list WHERE atb910>{B0} AND aae100='0' AND atb90r='2' AND atc90x IS NOT NULL)")
ok("C1", "清场残 0(tb91 三界+tc90_list 段位)", r0c == "0/0", f"resid={r0c} del={d1}/{d2}")

print(f"# DONE {MODE} run={RUN} PASS={NP} FAIL={NF} RC={0 if NF == 0 else 1}")
sys.exit(0 if NF == 0 else 1)
