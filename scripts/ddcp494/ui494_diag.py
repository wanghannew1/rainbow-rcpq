#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui494_diag.py — 单494 tb91.aae011 经办未落库验收: API+UI 双腿 save+commit 四行库证红绿对照。

病灶=TdaProtocolCases saveAgreement/commitAgreement 修前对 tb91.aae011 零触——前端载荷顶层键
  unitagr.js :306-307 {tb90, tb91, aae011: oper.aae011} 被网关 :590-601 拆行后丢弃(只喂 audit.log
  :220)→toEntity<TB91> 落 null persist=经办零落库。旧行为=tb91.aae011 恒登录人(旧库同步表实值
  分布全库真经办·NULL 仅 155)。
刀=网关顶层 aae011 第 3/5 参透传(aab004/aab998 :599 顶层透传同族先例形)+两函数 tb91 persist/merge
  前兜底(行内值优先不覆盖整行通道·载荷空维持 null 不造数=单文令)。tb93 创建支占位已由单508
  归真经办(裁定①·TdaProtocolCases 修前 :141→:147 takeIf)——A5 随动改红绿分态: 红='9999'
  占位在证(修前基)/绿='jiaq' 真经办硬门。
A 腿(API·甲单位): REQ-tdaa_cont-Save 新签 persist → 库证 tb91 save 行 aae011; REQ-tdaa_cont-Commit
  → 库证 tb91 commit 行(atb912='2') aae011+tb93 占位行登记。
U 腿(UI·乙单位·playwright 实点真通路·单490 UI 层提交腿恒行): 查单位弹窗选夹具→实点「暂存」→
  REQ 拦截载荷断(顶层 aae011 键在+tb91 行内无 aae011=载荷形状两模式同·病灶在服务端非前端)→
  实点「提交到审核」→confirm 确定→库证第二组行。
红(--red·旧罐 1b70016e 无刀)=A/U 两腿四行 tb91.aae011 全 NULL(病灶在证); 绿=四行全 'jiaq'。
夹具: ab01 两行(aab001=19049401/02·拷 aab001=21 根行模板改号·parentid=40 零根=查单位可见·
  aab004='单494夹具甲/乙')+tb90/tb91/tb93 走真通道 SEQ 发号(自产行)·测毕按 aab001=夹具号全链
  DELETE 恰行自清残 0(夹具域谓词不靠发号域=精准·<1e7 同步域不触碰)。
用法: ui494_diag.py [BASE] [RUN] [PGMODE local|ssh70] [--red]
"""
import json, os, shlex, subprocess, sys, time
import urllib.parse
from datetime import datetime

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
__import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
bauth.burllib(BASE)  # 单585 改④: 混合形补 urllib opener 登录(直连受保护 API 腿带会话)
ACCT585 = bauth._acct()  # 单585 改④: U 腿经办断言动态化(UI 载荷 aae011=登录账号·579 落裁语义·电池 zhanghsh 轨自适)
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "local"
RED = "--red" in sys.argv
MODE = "red" if RED else "green"
TS = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
SHOTDIR = "work/ddcp494"

print(f"# BASE={BASE} run={RUN} pg={PGMODE} mode={MODE} script=ui494_diag.py TS={TS}")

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

UNIT_A, UNIT_B = 19049401, 19049402
NAME_A, NAME_B = "单494夹具甲", "单494夹具乙"
ROOT = "0" * 45
AB_SRC = ("INSERT INTO ab01 SELECT (jsonb_populate_record(NULL::ab01, to_jsonb(t)||"
          "jsonb_build_object('aab001', %d::numeric, 'aab004', '%s', 'aab00a', '', 'parentid', '%s'))).*"
          " FROM ab01 t WHERE aab001=21 RETURNING aab001")

# ═══ C0 护栏前置: 夹具域零残留(夹具自足·防上轮残行搅局) ═══
print("\n=== C0 护栏前置 ===")
def cleanup():
    pg(f"DELETE FROM tb93 WHERE aab001 IN ({UNIT_A},{UNIT_B})")
    pg(f"DELETE FROM tb91 WHERE atb91z IN (SELECT atb900 FROM tb90 WHERE aab001 IN ({UNIT_A},{UNIT_B}))")
    pg(f"DELETE FROM tb90 WHERE aab001 IN ({UNIT_A},{UNIT_B})")
    pg(f"DELETE FROM ab01 WHERE aab001 IN ({UNIT_A},{UNIT_B})")
    resid = pg(f"SELECT (SELECT count(*) FROM tb90 WHERE aab001 IN ({UNIT_A},{UNIT_B}))"
               f"||'/'||(SELECT count(*) FROM ab01 WHERE aab001 IN ({UNIT_A},{UNIT_B}))")
    return resid
r0 = cleanup()
ok("C0", "夹具域清场(自足前置·残 0)", r0 == "0/0", f"resid={r0}")

# ═══ S0 夹具自插: ab01 两行(拷 aab001=21 根行模板·parentid=根→查单位可见) ═══
print("\n=== S0 夹具自插 ===")
for u, nm in ((UNIT_A, NAME_A), (UNIT_B, NAME_B)):
    r = pg(AB_SRC % (u, nm, ROOT))
    ok("S0", f"ab01 夹具行 {nm}(aab001={u}·1e7 外自选域·parentid=根)", bool(r), f"ins={r[:40]}")
vis = pg(f"SELECT count(*) FROM ab01 WHERE aab001 IN ({UNIT_A},{UNIT_B}) AND parentid='{ROOT}'")
ok("S0", "两夹具行均挂根(查单位 parentid=AB01_ROOT 过滤可见面)", vis == "2", f"n={vis}")

# ═══ A 腿·API 通道: 甲单位 save→commit ═══
print("\n=== A 腿 API save+commit ===")
TODAY = datetime.now().strftime("%Y-%m-%d")
NOWTS = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
tb90a = {"atb90r": "1", "atb90p": "1", "aae100": "0", "atb905": TODAY, "atb906": TODAY,
         "atb90t": "1", "atb904": "01", "aab001": UNIT_A, "aab004": NAME_A, "aab00a": ""}
tb91a = {"atb911": "11", "atb912": "1", "atb913": f"{NAME_A}于{TODAY}签订派遣协议，协议类别为【劳务派遣】，请审核",
         "aae036": NOWTS, "atb910": None,
         "bae011": "jiaq", "bae017": "4101", "bae019": "贾悫",
         "bae020": "吉林省彩虹人才开发咨询服务有限公司", "bae022": "410100000000"}
sc, r = post_json(req_code("REQ-tdaa_cont-Save"), {"tb90": tb90a, "tb91": tb91a, "aae011": "jiaq"})
saved = (r.get("saved") or {}) if isinstance(r, dict) else {}
atb900_a, atb910_a = saved.get("atb900"), saved.get("atb910")
ok("A1", f"API save 业务态应答(atb900={atb900_a}/atb910={atb910_a})",
   sc == 200 and atb900_a and atb910_a, f"HTTP={sc} resp={json.dumps(r, ensure_ascii=False)[:120]}")

if atb910_a:
    row = pg(f"SELECT atb910, atb91z, atb911, atb912, COALESCE(aae011,'<NULL>') FROM tb91 WHERE atb910={atb910_a}")
    shape_ok = row.startswith(f"{atb910_a}|{atb900_a}|11|1|") or row.startswith(f"{atb910_a}|{atb900_a}|11|2|")
    if RED:
        ok("A2", f"红腿·save 行经办未落库(病灶在证·tb91 行号={atb910_a})",
           row.endswith("<NULL>") and shape_ok, f"row={row}", "🚨预期红")
    else:
        ok("A2", f"save 行 aae011='jiaq' 落库(硬门①·tb91 行号={atb910_a})",
           row.endswith("|jiaq") and shape_ok, f"row={row}")

tb90c = dict(tb90a); tb90c["atb900"] = atb900_a
tb91c = dict(tb91a); tb91c.update({"atb910": atb910_a, "atb91z": atb900_a})
sc, r = post_json(req_code("REQ-tdaa_cont-Commit"), {"tb90": tb90c, "tb91": tb91c, "aae011": "jiaq"})
committed = (r.get("committed") or {}) if isinstance(r, dict) else {}
ok("A3", f"API commit 业务态应答(committed={json.dumps(committed, ensure_ascii=False)[:80]})",
   sc == 200 and committed.get("atb900") == atb900_a,
   f"HTTP={sc} resp={json.dumps(r, ensure_ascii=False)[:140]}")

row = pg(f"SELECT atb910, atb91z, atb912, COALESCE(aae011,'<NULL>') FROM tb91 WHERE atb910={atb910_a}")
n93_a = pg(f"SELECT count(*) FROM tb93 WHERE aab001={UNIT_A}")
tb93_e11 = pg(f"SELECT COALESCE(aae011,'<NULL>') FROM tb93 WHERE aab001={UNIT_A} LIMIT 1")
if RED:
    ok("A4", f"红腿·commit 行经办未落库(病灶在证·atb912='2'·tb91 行号={atb910_a})",
       row.endswith("<NULL>") and row.split("|")[2] == "2", f"row={row}", "🚨预期红")
else:
    ok("A4", f"commit 行 aae011='jiaq'+atb912='2'(硬门②·tb91 行号={atb910_a})",
       row.endswith("|jiaq") and row.split("|")[2] == "2", f"row={row}")
if RED:
    ok("A5", f"红腿·tb93 创建支占位在证(单508 刀前基·TEST '9999' 占位现行·建 {n93_a} 行)",
       n93_a == "1" and tb93_e11 == "9999", f"n={n93_a} aae011={tb93_e11}", "🚨预期红")
else:
    ok("A5", f"tb93 创建支 aae011='jiaq' 落库(单508 裁定①硬门·建 {n93_a} 行)",
       n93_a == "1" and tb93_e11 == "jiaq", f"n={n93_a} aae011={tb93_e11}")

# ═══ U 腿·UI 真通路: 乙单位 playwright 实点暂存+提交到审核 ═══
print("\n=== U 腿 UI 真通路 ===")
save_reqs, save_bodies, commit_bodies = [], [], []
try:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pgx = b.new_page(viewport={"width": 1440, "height": 900})
        __import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
        bauth.bpage(pgx, BASE)  # 单585 改④: 登录腿(context 注 cookie·守卫开罐形)
        pgx.set_default_timeout(9000)
        errors, console_errs, bad_resp = [], [], []
        pgx.on("pageerror", lambda e: errors.append(str(e)[:200]))
        pgx.on("console", lambda m: console_errs.append(m.text[:180]) if m.type == "error" else None)
        pgx.on("response", lambda r: bad_resp.append(f"{r.status} {r.url[-60:]}") if r.status >= 400 else None)
        def on_req(r):
            if r.method != "POST":
                return
            body = r.post_data
            if body is None:
                return
            if "REQ-tdaa_cont-Save" in r.url:
                save_reqs.append(r.url[-46:]); save_bodies.append(body)
            elif "REQ-tdaa_cont-Commit" in r.url:
                commit_bodies.append(body)
        pgx.on("request", on_req)

        pgx.goto(f"{BASE}/?tab=unitagr", wait_until="domcontentloaded")
        pgx.wait_for_timeout(3800)

        def toasts():
            try:
                return pgx.locator(".el-message").evaluate_all("els => els.map(e => e.textContent.trim())")
            except Exception:
                return []
        def wait_toast(want, timeout=6.0):
            seen, end = [], time.time() + timeout
            while time.time() < end:
                for t in toasts():
                    if t not in seen: seen.append(t)
                if any(w in s for s in seen for w in want): break
                pgx.wait_for_timeout(250)
            return seen

        # U1 查单位弹窗选乙
        qbox = pgx.locator(".el-input__inner[placeholder='单位名称']").first
        qbox.fill(NAME_B)
        pgx.locator("button", has_text="查单位").first.click()
        end = time.time() + 8.0
        while time.time() < end and pgx.locator(".el-dialog", has_text=NAME_B).count() < 1:
            pgx.wait_for_timeout(300)
        dlg = pgx.locator(".el-dialog", has_text=NAME_B).first
        dlg.locator(".el-table__row", has_text=NAME_B).first.click()
        pgx.wait_for_timeout(600)
        sel_vis = pgx.locator("span", has_text=NAME_B).count() >= 1
        ok("U1", "查单位弹窗选乙夹具(绑定单位显名)", sel_vis, f"sel_span_n={pgx.locator('span', has_text=NAME_B).count()}")

        # atb904 协议类别安全腿(表单主键·缺失不拦 dup 门但文案类名空=求真填上·找不到即跳过)
        c904 = pgx.locator(
            "xpath=(//label[normalize-space()='协议类别'])[1]/following::div[contains(@class,'el-select')][1]")
        if c904.count() >= 1:
            try:
                c904.first.click()
                pgx.wait_for_timeout(600)
                pgx.locator(".el-select-dropdown:visible .el-select-dropdown__item").first.click()
                pgx.wait_for_timeout(400)
                print("# atb904 已选(协议类别首项)")
            except Exception as e:
                print(f"# atb904 选腿跳过(非阻断·{type(e).__name__})")

        # U2 实点暂存(REQ 拦截·载荷形状两模式同断)
        n0 = len(save_bodies)
        with pgx.expect_request(lambda r: "REQ-tdaa_cont-Save" in r.url and r.method == "POST", timeout=12000) as reqi:
            pgx.locator("button", has_text="暂存").first.click()
            pgx.wait_for_timeout(600)
        body = json.loads(reqi.value.post_data or "{}")
        tS = wait_toast(["已暂存"])
        body_keys = sorted(body.keys())
        tb91_keys = sorted((body.get("tb91") or {}).keys())
        ok("U2", "UI REQ 载荷形状(顶层 aae011 键在+tb91 行内无 aae011=病灶形状·两模式同断)",
           "aae011" in body_keys and "aae011" not in tb91_keys and body.get("aae011") == ACCT585,
           f"top_keys={body_keys} tb91_has_aae011={'aae011' in tb91_keys} aae011={body.get('aae011')!r}")
        ok("U3", "暂存 toast(真通路·UI 层提交腿)", any("已暂存" in t for t in tS), f"toasts={tS}")

        # 库证第二组 save 行(乙·atb91z=乙协议号)
        z910 = pg(f"SELECT atb910 FROM tb91 WHERE atb91z IN (SELECT atb900 FROM tb90 WHERE aab001={UNIT_B}) "
                  f"AND atb911='11' ORDER BY atb910 DESC LIMIT 1")
        if z910:
            row = pg(f"SELECT atb910, atb912, COALESCE(aae011,'<NULL>') FROM tb91 WHERE atb910={z910}")
            if RED:
                ok("U4", f"红腿·UI save 行经办未落库(病灶在证·tb91 行号={z910})",
                   row.endswith("<NULL>"), f"row={row}", "🚨预期红")
            else:
                ok("U4", f"UI save 行 aae011='{ACCT585}'(硬门③·tb91 行号={z910})", f"|{ACCT585}" in row, f"row={row}")
        else:
            ok("U4", "UI save 行库证(行缺失=FAIL)", False, "z910 空")

        # U3b 实点提交到审核(四同名键分立各段: tdaa 主面+tdab/终止/变更三弹窗 v-if 关闭
        # =可见性扫描定位·wb-dsf-tip 包裹非直接兄弟故邻域 xpath 失效=红3 自捕课)
        cbtns = pgx.locator("button", has_text="提交到审核")
        commit_btn = None
        for i in range(cbtns.count()):
            if cbtns.nth(i).is_visible():
                commit_btn = cbtns.nth(i); break
        if commit_btn is None:
            ok("U3b", "提交到审核可见键定位(零可见=FAIL)", False, f"n={cbtns.count()}")
            raise RuntimeError("提交到审核可见键零")
        n0c = len(commit_bodies)
        commit_btn.click()
        end = time.time() + 6.0
        while time.time() < end and pgx.locator(".el-message-box").count() < 1:
            pgx.wait_for_timeout(300)
        mb = pgx.locator(".el-message-box")
        ok("U5", "提交确认弹窗(旧 doConfirm :133-135 verbatim 形制)",
           mb.count() >= 1 and "提交到审核" in (mb.inner_text() or ""), f"mb_text={(mb.inner_text() or '')[:40]!r}")
        if mb.count() >= 1:
            mb.locator("button", has_text="确定").first.click()
            pgx.wait_for_timeout(900)
        tC = wait_toast(["已提交到审核"])
        ok("U6", "提交 toast(真通路)", any("已提交到审核" in t for t in tC), f"toasts={tC}")
        ok("U7", "UI commit REQ 已发(载荷拦截计数)", len(commit_bodies) > n0c,
           f"commit_bodies={n0c}->{len(commit_bodies)}")
        if len(commit_bodies) > n0c:
            cb = json.loads(commit_bodies[-1] or "{}")
            ok("U8", "UI commit 载荷顶层 aae011+tb91 行内无(形状两模式同断)",
               cb.get("aae011") == ACCT585 and "aae011" not in sorted((cb.get("tb91") or {}).keys()),
               f"top_keys={sorted(cb.keys())}")

        zc = pg(f"SELECT atb910 FROM tb91 WHERE atb91z IN (SELECT atb900 FROM tb90 WHERE aab001={UNIT_B}) "
                f"AND atb912='2' ORDER BY atb910 DESC LIMIT 1")
        if zc:
            row = pg(f"SELECT atb910, atb912, COALESCE(aae011,'<NULL>') FROM tb91 WHERE atb910={zc}")
            if RED:
                ok("U9", f"红腿·UI commit 行经办未落库(病灶在证·tb91 行号={zc})",
                   row.endswith("<NULL>") , f"row={row}", "🚨预期红")
            else:
                ok("U9", f"UI commit 行 aae011='{ACCT585}'+atb912='2'(硬门④·tb91 行号={zc})", f"|{ACCT585}" in row, f"row={row}")
        else:
            ok("U9", "UI commit 行库证(行缺失=FAIL·红腿亦须 atb912='2' 行在)", False, "zc 空")

        pgx.screenshot(path=f"{SHOTDIR}/ui494_{MODE}_{RUN}_s1_form.png")
        pgx.screenshot(path=f"{SHOTDIR}/ui494_{MODE}_{RUN}_s2_full.png")
        ok("Z", "全程零红字(pageerror/console/4xx5xx 全零)",
           not errors and not console_errs and not bad_resp,
           f"pageerror={errors[:2]} console={console_errs[:2]} 4xx5xx={bad_resp[:3]}")
        b.close()
except ImportError as e:
    ok("S0", "playwright 不可用(环境缺依赖·非业务失败·如实申报)", False, str(e)[:80])
except Exception as e:
    ok("UI", f"UI 流程异常(如实申报) {type(e).__name__}", False, str(e)[:200])

# ═══ C 段夹具全链自清(tb93→tb91→tb90→ab01·恰行断言残 0) ═══
print("\n=== C 段夹具自清 ===")
n91 = pg(f"SELECT count(*) FROM tb91 WHERE atb91z IN (SELECT atb900 FROM tb90 WHERE aab001 IN ({UNIT_A},{UNIT_B}))")
n90 = pg(f"SELECT count(*) FROM tb90 WHERE aab001 IN ({UNIT_A},{UNIT_B})")
n93c = pg(f"SELECT count(*) FROM tb93 WHERE aab001 IN ({UNIT_A},{UNIT_B})")
pg(f"DELETE FROM tb93 WHERE aab001 IN ({UNIT_A},{UNIT_B})")
d91 = pg(f"DELETE FROM tb91 WHERE atb91z IN (SELECT atb900 FROM tb90 WHERE aab001 IN ({UNIT_A},{UNIT_B}))")
pg(f"DELETE FROM tb90 WHERE aab001 IN ({UNIT_A},{UNIT_B})")
pg(f"DELETE FROM ab01 WHERE aab001 IN ({UNIT_A},{UNIT_B})")
resid = pg(f"SELECT (SELECT count(*) FROM tb90 WHERE aab001 IN ({UNIT_A},{UNIT_B}))"
           f"||'/'||(SELECT count(*) FROM tb91 WHERE atb91z IN (SELECT atb900 FROM tb90 WHERE aab001 IN ({UNIT_A},{UNIT_B})))"
           f"||'/'||(SELECT count(*) FROM ab01 WHERE aab001 IN ({UNIT_A},{UNIT_B}))")
ok("C1", f"夹具全链自清(本跑 tb91={n91}/tb90={n90}/tb93={n93c}·发号域自产行自清例外)",
   resid == "0/0/0", f"deleted_91={d91} resid={resid}")

print(f"\n== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
