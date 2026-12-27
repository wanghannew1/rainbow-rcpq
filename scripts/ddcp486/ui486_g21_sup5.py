#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g21_sup5.py — 单486 组β g21 收尾单腿: 步57 市工伤 push(rp.log+响应体双捕)。
路线=指导书真实用户序: 先公积金段设 户头1+长春+202701(heads 对 hf+202701 非空 sup3 实证)
→切市工伤(v-model 携行: @change 只清 heads/rows/bpRows/bucket 不清 aaa030/aaa020·hz.js:380)
→生成名册并推送。push 结果走 rp.log(hz.js:72)非 toast。TC9W4=0 前轮已证零副作用。"""
import sys, re
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g21w_70"
print(f"# BASE={BASE} run={RUN} script=ui486_g21_sup5.py")
NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP+1, NF) if cond else (NP, NF+1)
    print(f"步{step} {tag} {name} [{level}] | {extra}")
errors, console_errs = [], []
resps = {}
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
def wait_btn(pg, txt, mx=14):
    for _ in range(mx):
        pg.wait_for_timeout(900)
        try: busy = pg.locator(f"button:has-text('{txt}')").first.evaluate("e => e.disabled || e.classList.contains('is-loading')")
        except Exception: busy = False
        if not busy: break
    pg.wait_for_timeout(600)

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_default_timeout(8000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
    pg.on("console", lambda m: console_errs.append(m.text[:180]) if m.type == "error" else None)
    def _on_resp(r):
        try:
            if "/hz/push" in r.url:
                resps["push#" + str(r.status) + "#" + str(len(resps))] = r.text()[:400]
        except Exception: pass
    pg.on("response", _on_resp)
    pg.goto(f"{BASE}/?tab=hz", wait_until="networkidle"); pg.wait_for_timeout(2200)
    try:
        # 1) 公积金段设条件(heads 对 hf+202701 非空)
        sel_pick(pg, "险种", "公积金"); pg.wait_for_timeout(700)
        fill_ym(pg, "2027-01")
        pg.locator("button", has_text="刷新户头").first.click(); pg.wait_for_timeout(1200)
        o1 = sel_pick(pg, "户头", "吉林省彩虹")
        ok(0, "公积金设 户头", "彩虹" in sel_text(pg, "户头"), f"opts={o1} now={sel_text(pg,'户头')!r}", "" if o1 else "🚨")
        sel_pick(pg, "参保属地", None)
        ok(0, "公积金设 属地", "长春" in sel_text(pg, "参保属地"), f"属地={sel_text(pg,'参保属地')!r}")
        # 2) 切市工伤(v-model 携行) → push
        sel_pick(pg, "险种", "市工伤"); pg.wait_for_timeout(700)
        fill_ym(pg, "2027-01")
        ok(0, "切市工伤后 户头/属地 携行", "彩虹" in sel_text(pg, "户头") and "长春" in sel_text(pg, "参保属地"),
           f"户头={sel_text(pg,'户头')!r} 属地={sel_text(pg,'参保属地')!r}")
        pg.locator("button", has_text="生成名册并推送").first.click()
        wait_btn(pg, "生成名册并推送"); pg.wait_for_timeout(900)
        logs = [x for x in kvs(pg) if ("推送" in x or "名册" in x or "跳过" in x or "aaa110" in x)]
        body = next(iter(resps.values()), "") if resps else ""
        ok(57, "市工伤 push 实拍(UI 无 aaa110 入参→rp.log/响应体照录)", bool(logs) or bool(body),
           f"log={logs[:1]} resp={body[:260]!r}", "✅" if (logs or body) else "⚠️")
    except Exception as e:
        ok(0, "sup5 段", False, f"EXC {type(e).__name__}: {str(e)[:140]}", "🚨")
    ok(59, "Console 全程零红字(补测5)", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={console_errs[:4]} pageerror={errors[:2]}", "🚨" if (console_errs or errors) else "✅")
    b.close()
print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
print("== RESPONSES ==")
for k, v in resps.items(): print(f"  {k}: {v}")
if console_errs:
    print("== CONSOLE_ERRORS ==")
    for c in console_errs: print("  ", c)
sys.exit(0 if NF == 0 else 1)
