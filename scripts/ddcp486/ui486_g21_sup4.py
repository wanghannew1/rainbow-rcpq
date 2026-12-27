#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g21_sup4.py — 单486 组β g21 补测第4轮(收尾三腿·只读+零副作用 push):
①步57 市工伤 push: push() 结果走 rp.log 非 toast(hz.js:72 rp.log=r.msg||已推送 N 人)→改捕 响应体+rp.log;
   前轮已证 TC9W4=0 零副作用(aaa110=null 滤空)。
②步47 台账列集活体捕: 202701 工资表桶空(实测·g19 生成 0 行)→改用 202612 存量 5 行
   (tc9w_bp07 aaa030=1 aaa020=229900 DB 实证)只读查询捕 7 列。
③步42 同法: 202701 补差桶空→202607 存量 2 行(tc9w_bp06 实证)只读查询捕 13 列。
属地 229900=吉林省本级(存量行均此属地)。"""
import sys, re, json
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g21z_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g21_sup4.py")
NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP+1, NF) if cond else (NP, NF+1)
    print(f"步{step} {tag} {name} [{level}] | {extra}")
errors, console_errs = [], []
resps = {}
def close_over(pg):
    try:
        mb = pg.locator(".el-message-box:visible")
        if mb.count():
            for t in ("取消", "确定"):
                bb = mb.first.locator(f"button:has-text('{t}')")
                if bb.count(): bb.first.click(); pg.wait_for_timeout(300); break
    except Exception: pass
def sel_pick(pg, label, opt=None):
    sel = pg.locator("label", has_text=label).first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(450)
    it = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=opt) if opt else pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
    opts = it.evaluate_all("els => els.slice(0,8).map(e => e.textContent.trim())") if it.count() else []
    if it.count(): it.first.click()
    else: pg.click("body")
    pg.wait_for_timeout(450)
    return opts
def sel_text(pg, label):
    root = pg.locator("label", has_text=label).first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    try: return re.sub(r"\s+", " ", root.inner_text()).strip()
    except Exception: return "?"
def fill_ym(pg, val):
    inp = pg.locator("label", has_text="年月").first.locator("xpath=following::input[1]").first
    inp.fill(val); inp.press("Enter"); pg.click("body"); pg.wait_for_timeout(300)
def kvs(pg):
    return pg.locator(".kv").evaluate_all("els => els.map(e => e.textContent.trim())")
def wait_btn(pg, txt, mx=12):
    for _ in range(mx):
        pg.wait_for_timeout(900)
        try: busy = pg.locator(f"button:has-text('{txt}')").first.evaluate("e => e.disabled || e.classList.contains('is-loading')")
        except Exception: busy = False
        if not busy: break
    pg.wait_for_timeout(400)
def bp_table(pg):
    n = pg.locator(".el-table").count()
    return pg.locator(".el-table").nth(1) if n > 1 else None
def query_bp(pg):
    pg.locator("button", has_text="查询批次").first.click(); wait_btn(pg, "查询批次", 8)
    return [x for x in kvs(pg) if "回盘批次" in x]
def bp_heads(pg):
    t = bp_table(pg)
    if not (t and t.count()): return []
    return t.locator("th .cell").evaluate_all("els => els.map(e => e.textContent.trim())")
def bp_rows_n(pg):
    t = bp_table(pg)
    return t.locator(".el-table__row").count() if t and t.count() else 0
def conditions(pg, kind, ym, ssx=False):
    sel_pick(pg, "险种", kind); pg.wait_for_timeout(700)
    fill_ym(pg, ym)
    pg.locator("button", has_text="刷新户头").first.click(); pg.wait_for_timeout(1200)
    opts = sel_pick(pg, "户头", "吉林省彩虹")
    if "彩虹" not in sel_text(pg, "户头"):
        ok(0, f"[{kind}/{ym}] 户头选取", False, f"opts={opts}", "🚨"); return False
    sel_pick(pg, "参保属地", "229900" if ssx else None)
    return True

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_default_timeout(8000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
    pg.on("console", lambda m: console_errs.append(m.text[:180]) if m.type == "error" else None)
    def _on_resp(r):
        try:
            if "/hz/push" in r.url or "/hz/bp" in r.url:
                resps[r.url.split("?")[0].split("/")[-1] + "#" + r.status + "#" + str(len(resps))] = r.text()[:300]
        except Exception: pass
    pg.on("response", _on_resp)
    pg.goto(f"{BASE}/?tab=hz", wait_until="networkidle"); pg.wait_for_timeout(2200)

    # ══ ① 步57 市工伤 push(rp.log 腿) ══
    try:
        if not conditions(pg, "市工伤", "2027-01"):
            ok(57, "市工伤验选", False, "fail", "🚨")
        else:
            pg.locator("button", has_text="生成名册并推送").first.click()
            wait_btn(pg, "生成名册并推送", 14); pg.wait_for_timeout(800)
            logs = [x for x in kvs(pg) if ("推送" in x or "名册" in x or "跳过" in x)]
            body = next((v for k, v in resps.items() if k.startswith("push#")), "")
            ok(57, f"市工伤 push 实拍(UI 无 aaa110 入参)→rp.log/响应体照录", bool(logs) or bool(body),
               f"log={logs[:1]} resp={body[:200]!r}", "✅" if (logs or body) else "⚠️")
    except Exception as e:
        ok(57, "市工伤 push", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨"); close_over(pg)

    # ══ ② 步47 工资表桶列集(202612 存量·只读) ══
    try:
        if not conditions(pg, "省医保", "2026-12", ssx=True):
            ok(47, "省医保 202612 验选", False, f"属地={sel_text(pg,'参保属地')!r}", "⚠️")
        else:
            sel_pick(pg, "回盘桶", "工资表"); pg.wait_for_timeout(300)
            ll = query_bp(pg); heads = bp_heads(pg); n = bp_rows_n(pg)
            ok(47, f"工资表桶(TC9W_BP07)台账 7 列活体捕(202612 户头1 省本级存量 rows={n}·202701 桶空=卡点如实)",
               n > 0 and any("基本工资" in h for h in heads) and any("实发工资" in h for h in heads),
               f"log={ll} heads={heads}", "" if n else "⚠️")
            shot(pg, "s47_bp07_cols")
    except Exception as e:
        ok(47, "工资表桶列集", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "⚠️"); close_over(pg)

    # ══ ③ 步42 补差桶列集(202607 存量·只读) ══
    try:
        if not conditions(pg, "省医保", "2026-07", ssx=True):
            ok(42, "省医保 202607 验选", False, f"属地={sel_text(pg,'参保属地')!r}", "⚠️")
        else:
            sel_pick(pg, "回盘桶", "补差"); pg.wait_for_timeout(300)
            ll = query_bp(pg); heads = bp_heads(pg); n = bp_rows_n(pg)
            ok(42, f"补差桶(TC9W_BP06)台账 13 列活体捕(202607 户头1 省本级存量 rows={n}·202701 桶空=卡点如实)",
               n > 0 and len([h for h in heads if h]) >= 12,
               f"log={ll} heads={heads}", "" if n else "⚠️")
            shot(pg, "s42_bp06_cols")
    except Exception as e:
        ok(42, "补差桶列集", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "⚠️"); close_over(pg)

    ok(59, "Console 全程零红字(补测4)", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={console_errs[:4]} pageerror={errors[:2]}", "🚨" if (console_errs or errors) else "✅")
    b.close()
print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
print("== RESPONSES ==")
for k, v in list(resps.items())[:10]: print(f"  {k}: {v[:220]}")
if console_errs:
    print("== CONSOLE_ERRORS ==")
    for c in console_errs: print("  ", c)
sys.exit(0 if NF == 0 else 1)
