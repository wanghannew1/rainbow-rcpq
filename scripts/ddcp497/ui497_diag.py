#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui497_diag.py — 单497 市工伤推送断链双刀验收: UI 实点推送键红绿全链+三截图+REQ 实文+零写库证。

刀①=hz.js push() 工伤态属地门+载荷接 aaa110(rp.aaa020·同页 gzb :331 同形先例)——修前载荷
  {ym,kind,aab001,aae011} 无 aaa110→服务端 HzController gsFilter 守卫(:70-72)拒
  {appCode:-1, errMsg:"工伤推送须带 aaa110 属地过滤"}=功能死。
刀②=修前 `r.msg || 已推送 ${r.pushed} 人` 成功字段读法套在错误载荷上(undefined 直露·api.js
  post() 仅 b.error 键 throw·errMsg 键透传)→修后 appCode 分态: 成功=msg/兜底旧形·错误=errMsg 原文。

A 腿 UI 全链: 切险种市工伤→刷新户头→[红]=无门(属地空点推送 REQ 照发=病灶链可达) /
  [绿]=门腿(warning「先选参保属地」+零 REQ)→年月改 200001(aaa903<=200001 候选恒空=pushed 0 零写)
  →选属地下拉首项→实点推送键→REQ 实文(post_data)→服务端应答→UI .kv log 回显。
红=REQ 无 aaa110 键+200+appCode=-1+errMsg 逐字+UI「已推送 undefined 人」直露;
绿=REQ aaa110==属地码+ym==200001+200+appCode=1+pushed=0+「推送 0 人」+零 undefined。
Z 腿: pageerror/console/4xx5xx 全零(两模式·push 恒 200 形)。C 段库证: tc9w4 pre/post 计数
diff=0(两模式零写·G 守卫腿 ym 断 200001·若 fill 漂移致 pushed>0 走自清腿=发号域>1e7 物理 DELETE
夹具自清例外+如实申报)。
用法: ui497_diag.py [BASE] [RUN] [PGMODE local|ssh70] [--red]
"""
import json, shlex, subprocess, sys, time
from datetime import datetime

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "local"
RED = "--red" in sys.argv
MODE = "red" if RED else "green"
TS = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
SHOTDIR = f"work/ddcp497"

print(f"# BASE={BASE} run={RUN} pg={PGMODE} mode={MODE} script=ui497_diag.py TS={TS}")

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
        import os
        env = {"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"}
        r = subprocess.run(["psql", "-X", "-A", "-F|", "-t", "-h", "localhost",
                            "-U", "rcpq", "-d", "rainbow_rcpq", "-c", q],
                           capture_output=True, text=True, timeout=60,
                           env={**os.environ, **env})
    return (r.stdout or "").strip()

push_reqs, push_bodies, push_resps = [], [], []
n_all_pre = pg("SELECT count(*) FROM tc9w4")  # C 段基线(起拍实锚·幻影课: 勿写拍脑袋常数)
print(f"# tc9w4 pre count={n_all_pre}")

# ═══ S0.5 夹具自适应腿: 属地选项=heads(/wb/hz/heads 从 tc9w4 历史行取 aaa100)——
# .70 tc9w4=0 行(市工伤名单从未走完=考据活旁证)→属地下拉零选项→A2 必挂。
# 夹具自插一行(heads WHERE aae002=202611 AND atc9w1='1' AND atc9w8<>'9' 命中·atc9w0
# nextval 发号域=同步序列抬段 1e7 后=自产行)·收尾 C3 段 DELETE 恰行自清
# (502 同步表面夹具先例形: 写+即清+夜跑无窗冲突)。
FIX_INS = False
n_head_src = pg("SELECT count(*) FROM tc9w4 WHERE aae002=202611 AND atc9w1='1' AND atc9w8<>'9'")
if int(n_head_src or 0) == 0:
    FIX_INS = True
    rfix = pg("INSERT INTO tc9w4 (atc9w0, aae002, aaa100, aaa101, aaa030, atc9w1, atc9w8, aab004, aae011, aae036) "
              "VALUES (nextval('seq_tc9w_atc9w0'), 202611, '220100000000', '吉林省长春市', NULL, '1', '1', "
              "'单497夹具', 'jiaq', now()) RETURNING atc9w0")
    ok("S0.5", "夹具自插 tc9w4 属地选项源行(heads 数据源自足·跑毕 C3 自清)", bool(rfix), f"atc9w0={rfix}")
else:
    ok("S0.5", "tc9w4 属地选项源已存(零插)", True, f"n={n_head_src}")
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
        pgx.on("request", lambda r: (push_reqs.append(r.url[-40:]),
                                     push_bodies.append(r.post_data)) if "/wb/hz/push" in r.url and r.method == "POST" else None)

        pgx.goto(f"{BASE}/?tab=hz", wait_until="domcontentloaded")
        pgx.wait_for_timeout(3800)

        def toasts():
            try:
                return pgx.locator(".el-message").evaluate_all("els => els.map(e => e.textContent.trim())")
            except Exception:
                return []
        def wait_toast(want, timeout=5.0):
            seen, end = [], time.time() + timeout
            while time.time() < end:
                for t in toasts():
                    if t not in seen: seen.append(t)
                if any(w in s for s in seen for w in want): break
                pgx.wait_for_timeout(250)
            return seen

        def pick_select(sel_scope, item_text, wait=700):
            sel_scope.locator(".el-select").first.click()
            pgx.wait_for_timeout(wait)
            end = time.time() + 8.0
            while time.time() < end:
                if pgx.locator(".el-select-dropdown:visible .el-select-dropdown__item").count() >= 1: break
                pgx.wait_for_timeout(300)
            pgx.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=item_text).first.click()
            pgx.wait_for_timeout(500)

        # ═══ S 段: 挂载+切市工伤+刷新户头 ═══
        kind_form = pgx.locator(".el-form-item", has=pgx.locator(".el-form-item__label", has_text="险种")).first
        pick_select(kind_form, "市工伤")
        pgx.locator("button", has_text="刷新户头").first.click()
        pgx.wait_for_timeout(1200)
        ok("S1", "切险种市工伤+刷新户头(操作腿·kind 真证在 A3 REQ body)", True,
           f"heads_loaded→属地选项走 A2")

        # ═══ A 段·门腿: 属地空点推送 ═══
        n0, b0 = len(push_reqs), len(push_bodies)
        pgx.locator("button", has_text="生成名册并推送").first.click()
        pgx.wait_for_timeout(1500)
        tA = wait_toast(["先选参保属地"])
        n1 = len(push_reqs)
        if RED:
            ok("A1", "红腿·无门: 属地空点推送 REQ 照发(病灶链可达·服务端守卫是唯一防线)",
               n1 > n0, f"reqs={n0}->{n1} toasts={tA}", "🚨预期红")
        else:
            ok("A1", "绿腿·门腿: warning「先选参保属地」+零新 REQ(拦在发请求前)",
               n1 == n0 and any("先选参保属地" in t for t in tA),
               f"reqs={n0}->{n1} toasts={tA}")

        # ═══ 年月改 200001(aaa903<=200001 候选恒空=pushed 0 零写)+选属地 ═══
        ym_input = pgx.locator(".el-form-item", has=pgx.locator(
            ".el-form-item__label", has_text="年月")).first.locator("input").first
        ym_input.fill("2000-01")
        ym_input.press("Enter")
        pgx.wait_for_timeout(600)
        dis_form = pgx.locator(".el-form-item", has=pgx.locator(
            ".el-form-item__label", has_text="参保属地")).first
        dis_form.locator(".el-select").first.click()
        pgx.wait_for_timeout(900)
        opts = pgx.locator(".el-select-dropdown:visible .el-select-dropdown__item")
        end = time.time() + 8.0
        while time.time() < end and opts.count() < 1:
            pgx.wait_for_timeout(300)
        opt_first = opts.first
        opt_text = (opt_first.inner_text() or "").strip().replace("\n", " ")
        aaa020_pick = opt_text.rsplit(" ", 1)[-1] if " " in opt_text else opt_text
        opt_first.click()
        pgx.wait_for_timeout(500)
        ok("A2", "年月=200001+属地已选(记 aaa020 值)", "2000-01" in (ym_input.input_value() or ""),
           f"ym_input={ym_input.input_value()!r} aaa020={aaa020_pick!r} opt_text={opt_text[:30]!r}")

        # ═══ A 段·推送腿: 实点推送键(REQ 实文+应答+UI 回显) ═══
        n2, b2 = len(push_reqs), len(push_bodies)
        with pgx.expect_request(lambda r: "/wb/hz/push" in r.url and r.method == "POST", timeout=12000) as reqi:
            with pgx.expect_response(lambda r: "/wb/hz/push" in r.url, timeout=12000) as respi:
                pgx.locator("button", has_text="生成名册并推送").first.click()
                pgx.wait_for_timeout(800)
        req = reqi.value
        body_raw = req.post_data or ""
        try: body = json.loads(body_raw)
        except Exception: body = {}
        resp = respi.value
        rcode = resp.status
        try: rj = resp.json()
        except Exception: rj = {}
        pgx.wait_for_timeout(800)
        pgx.screenshot(path=f"{SHOTDIR}/ui497_{MODE}_{RUN}_s1_controls.png")
        log_el = pgx.locator("div.kv").first
        log_text = log_el.inner_text() if log_el.count() >= 1 else "(log 空)"
        pgx.screenshot(path=f"{SHOTDIR}/ui497_{MODE}_{RUN}_s2_log.png")
        pgx.screenshot(path=f"{SHOTDIR}/ui497_{MODE}_{RUN}_s3_full.png")
        with open(f"{SHOTDIR}/ui497_{MODE}_{RUN}_reqbody.txt", "w") as f:
            f.write(f"# REQ POST /wb/hz/push\n{body_raw}\n\n# RESP {rcode}\n{json.dumps(rj, ensure_ascii=False)}\n\n# UI log\n{log_text}\n")
        print(f"# REQ body={body_raw[:220]}")
        print(f"# RESP={rcode} json={json.dumps(rj, ensure_ascii=False)[:200]}")
        print(f"# UI log={log_text[:80]!r} aaa020_pick={aaa020_pick!r}")

        if RED:
            ok("A3", "红腿·REQ 载荷无 aaa110 键(断点①在证·kind=mgongshang 在证)",
               "aaa110" not in body and body.get("kind") == "mgongshang",
               f"body_keys={sorted(body.keys())}", "🚨预期红")
            ok("A4", "红腿·服务端守卫应答: 200+appCode=-1+errMsg「工伤推送须带 aaa110 属地过滤」逐字",
               rcode == 200 and rj.get("appCode") == -1 and rj.get("errMsg") == "工伤推送须带 aaa110 属地过滤",
               f"HTTP={rcode} resp={json.dumps(rj, ensure_ascii=False)[:160]}", "🚨预期红")
            ok("A5", "红腿·UI 回显「已推送 undefined 人」直露+errMsg 未回显(断点②在证)",
               "已推送 undefined 人" in log_text and "工伤推送须带" not in log_text,
               f"log={log_text[:60]!r}", "🚨预期红")
        else:
            ok("A3", "绿腿·REQ 载荷含 aaa110==属地码+ym==200001(G 守卫·fill 漂移即 FAIL)",
               body.get("aaa110") == aaa020_pick and body.get("ym") == "200001" and body.get("kind") == "mgongshang",
               f"body={ {k: body.get(k) for k in ('ym','kind','aaa110','aab001')} }")
            ok("A4", "绿腿·服务端业务态应答: 200+appCode=1+pushed=0(候选空·零写)",
               rcode == 200 and rj.get("appCode") == 1 and rj.get("pushed") == 0,
               f"HTTP={rcode} resp={json.dumps(rj, ensure_ascii=False)[:160]}")
            ok("A5", "绿腿·UI 回显 errMsg/msg 原文·零 undefined 字样",
               "undefined" not in log_text and ("推送 0 人" in log_text or "工伤推送须带" in log_text or "推送" in log_text),
               f"log={log_text[:60]!r}")

        ok("Z", "全程零红字(pageerror/console/4xx5xx 全零·push 恒 200 形两模式同)",
           not errors and not console_errs and not bad_resp,
           f"pageerror={errors[:2]} console={console_errs[:2]} 4xx5xx={bad_resp[:3]}")
        b.close()
except ImportError as e:
    ok("S0", "playwright 不可用(环境缺依赖·非业务失败·如实申报)", False, str(e)[:80])
except Exception as e:
    ok("UI", f"UI 流程异常(如实申报) {type(e).__name__}", False, str(e)[:160])

# ═══ C 段库证: tc9w4 零写(pre/post 快照形·基线数实拍勿拍脑袋=幻影课) ═══
# 序恒形: C1(夹具不涉)→C3 夹具自清先行→post 拍→C2(否则 FIX 路径 post==pre 必假红)
print("\n=== C 段库证 ===")
n_ym = pg("SELECT count(*) FROM tc9w4 WHERE aae002=200001")
ok("C1", "tc9w4 aae002=200001 恒零(pushed=0 零写证)", int(n_ym or 0) == 0, f"n_200001={n_ym}")
if FIX_INS:
    rdel = pg("DELETE FROM tc9w4 WHERE aab004='单497夹具' AND aae002=202611 RETURNING atc9w0")
    n_res = pg("SELECT count(*) FROM tc9w4 WHERE aab004='单497夹具'")
    ok("C3", "夹具自清(DELETE 恰 1 行+残 0·seq 烧号=自产行申报形)", bool(rdel) and int(n_res or 0) == 0,
       f"deleted={rdel} resid={n_res}")
n_all_post = pg("SELECT count(*) FROM tc9w4")
ok("C2", "tc9w4 全表计数 post==pre(本探针零新增)", n_all_post == n_all_pre,
   f"pre={n_all_pre} post={n_all_post}")
print(f"\n== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
