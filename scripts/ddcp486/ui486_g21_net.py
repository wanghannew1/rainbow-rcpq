#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g21_net.py — 单486 组β g21 复测补腿(网络级+瞬时日志捕获):
①步16 审核通过重放(仅测试行·atc90p='0' 幂等)捕 响应状态/体+瞬时日志行(指导书验证腿=日志行 已审核通过)
②步17 延续【不重放】(+1 月不可幂等)——以 audit 22:06:00 + DB aaa201=202704 三证代 UI 腿
③步18 弹窗重开只读: nth(0)=实际参保时间默认今天(v2 读错列)+编号 placeholder+社保无基数框, 只取消
不重放腿: 延续/登记/导入(登记/导入=seq_tc9w_id 落后 109 已实弹证, 重放只烧号)。"""
import sys, re, threading, time
from datetime import date
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g21n_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g21_net.py")
NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP+1, NF) if cond else (NP, NF+1)
    print(f"步{step} {tag} {name} [{level}] | {extra}")
errors, console_errs = [], []
def shot(pg, name):
    try: pg.screenshot(path=f"{SHOT}/{RUN}_{name}.png")
    except Exception: pass
d = date.today()

def sel_pick(pg, label, opt):
    sel = pg.locator("label", has_text=label).first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(400)
    it = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=opt) if opt else pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
    if it.count(): it.first.click()
    else: pg.click("body")
    pg.wait_for_timeout(400)
def fill_ym(pg, val):
    inp = pg.locator("label", has_text="年月").first.locator("xpath=following::input[1]").first
    inp.fill(val); inp.press("Enter"); pg.click("body"); pg.wait_for_timeout(300)
def toast(pg, tmo=3500):
    try:
        pg.wait_for_selector(".el-message", timeout=tmo)
        return pg.locator(".el-message").evaluate_all("els => els.map(e => e.textContent.trim())")
    except Exception: return []
def roster_rows(pg):
    t = pg.locator(".el-table").first
    return t.locator(".el-table__row").evaluate_all("els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")

net = {}
def on_resp(r):
    if any(k in r.url for k in ("/wb/hz/", "/proc/")):
        try: net[r.url.split("?")[0].split("/")[-1] + "#" + str(r.status)] = r.text()[:300]
        except Exception: pass
log_snap = []
stop = threading.Event()
def poll_log(pg):
    while not stop.is_set():
        try: log_snap.extend(pg.locator("div.kv").evaluate_all("els => els.map(e => e.textContent.trim())"))
        except Exception: pass
        time.sleep(0.12)

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_default_timeout(8000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
    pg.on("console", lambda m: console_errs.append(m.text[:180]) if m.type == "error" else None)
    pg.on("response", on_resp)
    pg.goto(f"{BASE}/?tab=hz", wait_until="networkidle"); pg.wait_for_timeout(2200)
    sel_pick(pg, "户头", "吉林省彩虹"); pg.wait_for_timeout(300)
    sel_pick(pg, "参保属地", None); fill_ym(pg, "2027-01")
    pg.locator("button", has_text="报增查询").first.click()
    for _ in range(10):
        pg.wait_for_timeout(1000)
        try: busy = pg.locator("button:has-text('报增查询')").first.evaluate("e => e.disabled")
        except Exception: busy = False
        if not busy: break
    pg.wait_for_timeout(500)
    rows = roster_rows(pg)
    idx = next((i for i, x in enumerate(rows) if "220102199611050155" in x), -1)
    if idx < 0:
        ok(0, "测试行定位", False, "无1105行", "🚨")
    else:
        # ── 步16 重放(幂等): 捕网络体+瞬时日志 ──
        pg.locator(".el-table").first.locator(".el-table__row").nth(idx).locator(".el-checkbox").click()
        pg.wait_for_timeout(500)
        th = threading.Thread(target=poll_log, args=(pg,), daemon=True); th.start()
        pg.locator("button", has_text="审核通过(勾选)").first.click()
        pg.wait_for_timeout(4500); stop.set(); th.join(timeout=2)
        body = next((v for k, v in net.items() if "pass" in k), "")
        st = next((k.split("#")[1] for k in net if "pass" in k), "?")
        uniq = [x for x in dict.fromkeys(log_snap) if "审核" in x or "已审核" in x]
        ok(16, f"审核通过(重放·仅测试行): HTTP {st} + 瞬时日志行『已审核通过』捕获 + 响应体",
           st == "200" and any("已审核通过" in x for x in uniq),
           f"net={body[:160]!r} logseen={uniq[:2]} toast={toast(pg,1500)!r}",
           "✅" if (st == "200" and any("已审核通过" in x for x in uniq)) else "⚠️")
        ok(16, "重放请求仅含测试合同(atc900=[10000008] 无搭车)", '"atc900":[10000008]' in body,
           f"payload={body[:200]!r}", "✅" if '"atc900":[10000008]' in body else "🚨")
        shot(pg, "s16_pass")
        # ── 步18 弹窗只读复测(nth(0) 日期列) ──
        pg.locator(".el-table").first.locator(".el-table__row").nth(idx).locator("button", has_text="报增成功").click()
        pg.wait_for_timeout(1100)
        dlg = pg.locator(".el-dialog:visible", has_text="报增成功(成果确认)").first
        if dlg.count():
            ins = dlg.locator("input")
            vals = [ins.nth(i).input_value() for i in range(ins.count())]
            phs = [(ins.nth(i).get_attribute("placeholder") or "") for i in range(ins.count())]
            ok(18, f"弹窗只读: input0=实际参保时间默认今天({vals[0]!r})+编号框 placeholder=局端分配的个人编号+无基数框",
               vals[0] == str(d) and any("局端分配的个人编号" in p for p in phs) and len(vals) == 2,
               f"vals={vals!r} placeholders={phs!r}",
               "✅" if (vals[0] == str(d) and len(vals) == 2) else "⚠️")
            shot(pg, "s18_dlg_recheck")
            dlg.locator("button", has_text="取消").first.click(); pg.wait_for_timeout(600)
        else:
            ok(18, "弹窗重开", False, "未现", "🚨")
    ok(59, "Console 全程零红字(复测段·v2 的两笔 400=confirm+import-bp 同源 seq 撞号已单列)",
       len(console_errs) == 0 and len(errors) == 0, f"console_errs={console_errs[:4]}",
       "🚨" if (console_errs or errors) else "✅")
    b.close()
print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
