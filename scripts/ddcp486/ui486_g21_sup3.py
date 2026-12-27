#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g21_sup3.py — 单486 组β g21 补测第3轮(sup2 根因修复):
根因定谳(hz.js 实文): 险种 select @change="rows=[]; heads=[]; bpRows=[]; rp.bucket='hx'"(:380)
→ 切险种后 户头/属地 两下拉全空(属地 options=heads.filter(:431)); 唯一重载=push()内 await loadHeads()
或「刷新户头」键(:406)。loadRoster 只门 ym(:84)→v2 的 16 行是 aaa030/aaa020 未设的全域查询=假象。
修正序: 切险种 → fill_ym(2027-01) → 点「刷新户头」 → sel_pick 户头(verify 彩虹) → sel_pick 属地(verify 长春)。
腿: 步32(查询批次日志)/35/36/37/38(封存异议四键·桶空零行实弹)/42(补差桶)/47(工资表桶·g19 已生成行)
/48/55(回盘提交门·条件在位)/57(市工伤 push·已证零副作用)。步40/58 尾灰字 sup2 已证免重跑。"""
import sys, re
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g21y_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g21_sup3.py")
NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP+1, NF) if cond else (NP, NF+1)
    print(f"步{step} {tag} {name} [{level}] | {extra}")
errors, console_errs = [], []
bodies = {}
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
    opts = it.evaluate_all("els => els.slice(0,6).map(e => e.textContent.trim())") if it.count() else []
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
def toast(pg, tmo=3000):
    try:
        pg.wait_for_selector(".el-message", timeout=tmo)
        return pg.locator(".el-message").evaluate_all("els => els.map(e => e.textContent.trim())")
    except Exception: return []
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

def conditions(pg, kind):
    """切险种→年月 2027-01→刷新户头→户头(verify 彩虹)→属地(verify 长春)。全过 True。"""
    sel_pick(pg, "险种", kind); pg.wait_for_timeout(700)
    fill_ym(pg, "2027-01")
    pg.locator("button", has_text="刷新户头").first.click(); pg.wait_for_timeout(1200)
    ok(0, f"[{kind}] 刷新户头后 户头下拉项", True, f"opts={sel_pick(pg, '户头', '吉林省彩虹')}")
    t1 = sel_text(pg, "户头")
    if "彩虹" not in t1: return False
    sel_pick(pg, "参保属地", None)
    t2 = sel_text(pg, "参保属地")
    return "长春" in t2

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_default_timeout(8000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
    pg.on("console", lambda m: console_errs.append(m.text[:180]) if m.type == "error" else None)
    def _on_req(r):
        try:
            if ("/proc/" in r.url or "/wb/hz/" in r.url) and r.post_data:
                bodies[r.url.split("?")[0].split("/")[-1] + "#" + str(len(bodies))] = r.post_data[:200]
        except Exception: pass
    pg.on("request", _on_req)
    pg.goto(f"{BASE}/?tab=hz", wait_until="networkidle"); pg.wait_for_timeout(2200)

    # ══ A 公积金 ══
    try:
        if not conditions(pg, "公积金"):
            ok(0, "公积金验选", False, f"户头={sel_text(pg,'户头')!r} 属地={sel_text(pg,'参保属地')!r}", "🚨")
        else:
            ok(0, "公积金验选(户头彩虹+属地长春+2027-01)", True, f"户头={sel_text(pg,'户头')!r} 属地={sel_text(pg,'参保属地')!r}")
            pg.locator("button", has_text="报增查询").first.click(); wait_btn(pg, "报增查询", 10)
            rows = pg.locator(".el-table").first.locator(".el-table__row").count()
            ok(31, "公积金名册出行(条件在位)", rows > 0, f"rows={rows}", "" if rows else "⚠️")
            ll = query_bp(pg)
            heads = bp_heads(pg); n0 = bp_rows_n(pg)
            ok(32, f"查询批次日志=回盘批次(2027-01 户头1 桶hx): 共 {n0} 行(成功 0/异议 0)·台账{'在' if heads else '空不渲染(卡点: 桶0行列集无从实拍)'}",
               bool(ll), f"log={ll} heads={heads[:13]}", "" if ll else "⚠️")
            pg.locator("button", has_text="封存校验").first.click(); pg.wait_for_timeout(2500)
            lg = [x for x in kvs(pg) if "封存校验" in x]
            ok(35, "封存校验日志=封存校验: 清洗 N 行(桶空 0 行实弹)", any(re.search(r"封存校验: 清洗 \d+ 行", x) for x in lg),
               f"log={lg[:1]}", "" if lg else "⚠️")
            sel_pick(pg, "回盘桶", "封存"); pg.wait_for_timeout(300)
            ll = query_bp(pg); nfc = bp_rows_n(pg)
            sel_pick(pg, "回盘桶", "异动"); pg.wait_for_timeout(250)
            pg.locator("button", has_text="封存提交").first.click(); pg.wait_for_timeout(2500)
            lg = [x for x in kvs(pg) if "封存提交" in x]
            ok(36, f"封存提交(封存桶{nfc}行·无确认框直执行)=封存提交: 开户落账 N / 跳过 N", any("开户落账" in x for x in lg),
               f"log={lg[:1]}", "⚠️写库·桶空零行")
            pg.locator("button", has_text="异议校验").first.click(); pg.wait_for_timeout(2500)
            lg = [x for x in kvs(pg) if "异议校验" in x]
            ok(37, "异议校验日志=异议校验: 通过 N / 拒绝 N", any(re.search(r"异议校验: 通过 \d+ / 拒绝 \d+", x) for x in lg),
               f"log={lg[:1]}", "" if lg else "⚠️")
            sel_pick(pg, "回盘桶", "异议"); pg.wait_for_timeout(300)
            ll = query_bp(pg); nyy = bp_rows_n(pg)
            sel_pick(pg, "回盘桶", "异动"); pg.wait_for_timeout(250)
            pg.locator("button", has_text="异议提交").first.click(); pg.wait_for_timeout(2500)
            lg = [x for x in kvs(pg) if "异议提交" in x]
            ok(38, f"异议提交(桶{nyy}行·无确认框)=异议提交: 启封 N / 异议 N", any("启封" in x for x in lg),
               f"log={lg[:1]}", "⚠️写库·桶空零行")
    except Exception as e:
        ok(0, "公积金段", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨"); close_over(pg)

    # ══ B 省医保 ══
    try:
        if not conditions(pg, "省医保"):
            ok(0, "省医保验选", False, f"户头={sel_text(pg,'户头')!r} 属地={sel_text(pg,'参保属地')!r}", "🚨")
        else:
            sel_pick(pg, "回盘桶", "补差"); pg.wait_for_timeout(300)
            ll = query_bp(pg); heads = bp_heads(pg); nbj = bp_rows_n(pg)
            ok(42, f"补差桶(TC9W_BP06)台账 rows={nbj}{'·空桶不渲染=列集卡点' if not heads else ''}", bool(ll),
               f"log={ll} heads={heads[:14]}", "" if ll else "⚠️")
            sel_pick(pg, "回盘桶", "工资表"); pg.wait_for_timeout(300)
            ll = query_bp(pg); gheads = bp_heads(pg); ngz = bp_rows_n(pg)
            ok(47, f"工资表桶(TC9W_BP07)台账 rows={ngz}(g19 步35 已实弹生成行·免重生成)",
               ngz > 0 and any("基本工资" in h for h in gheads) and any("实发工资" in h for h in gheads),
               f"log={ll} heads={gheads[:9]}", "" if gheads else "⚠️")
            pg.locator("button", has_text="回盘提交").first.click()
            ts = toast(pg, 3000)
            gate = [x for x in ts if "导入失败" in x or "无可提交数据" in x]
            ok(48, f"回盘提交前置门(工资表桶{ngz}行·条件在位)", bool(gate), f"toast={ts!r}", "✅" if gate else "⚠️")
            close_over(pg)
    except Exception as e:
        ok(0, "省医保段", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨"); close_over(pg)

    # ══ C 省工伤 ══
    try:
        if not conditions(pg, "省工伤"):
            ok(0, "省工伤验选", False, f"户头={sel_text(pg,'户头')!r}", "🚨")
        else:
            sel_pick(pg, "回盘桶", "异动"); pg.wait_for_timeout(300)
            ll = query_bp(pg); nhx = bp_rows_n(pg)
            pg.locator("button", has_text="回盘提交").first.click()
            ts = toast(pg, 3000)
            ok(55, f"回盘提交前置门(异动桶{nhx}行)=无可提交数据!", any("无可提交数据!" in x for x in ts),
               f"toast={ts!r}", "✅" if any("无可提交数据!" in x for x in ts) else "⚠️")
    except Exception as e:
        ok(0, "省工伤段", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨"); close_over(pg)

    # ══ D 市工伤 push ══
    try:
        if not conditions(pg, "市工伤"):
            ok(0, "市工伤验选", False, f"户头={sel_text(pg,'户头')!r}", "🚨")
        else:
            pg.locator("button", has_text="生成名册并推送").first.click()
            wait_btn(pg, "生成名册并推送", 14)
            ts = toast(pg, 3000)
            ok(57, "市工伤 push 实拍(UI 无 aaa110 入参→结果文案照录; 前轮已证 TC9W4=0 零副作用)", bool(ts),
               f"toast={ts!r}", "🚨" if any("aaa110" in x for x in ts) else ("✅" if ts else "⚠️"))
    except Exception as e:
        ok(0, "市工伤段", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨"); close_over(pg)

    ok(59, "Console 全程零红字(补测3)", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={console_errs[:4]} pageerror={errors[:2]}", "🚨" if (console_errs or errors) else "✅")
    b.close()
print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
print("== PROC_BODIES ==")
for k, v in list(bodies.items())[:12]: print(f"  {k}: {v}")
if console_errs:
    print("== CONSOLE_ERRORS ==")
    for c in console_errs: print("  ", c)
sys.exit(0 if NF == 0 else 1)
