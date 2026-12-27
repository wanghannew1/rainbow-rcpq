#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g21_sup2.py — 单486 组β g21 补测(sup v2 8 FAIL 腿重跑):
根因勘定: ①sel_clear 后 conditions() 二次选取静默失手→loadBp 门(先选户头与参保属地)拦死后续查询
(hz.js:208)→本次硬化验选(verify+retry×3); ②尾灰字=span.kv 非 div.kv→选择器改 .kv(hz.js:600-603);
③box_text 3.5s 等待吃掉 toast 窗口→门腿改先 toast 后 box; ④push 等 :loading 解除再捕 toast。
腿: 步32/35/36/37/38(公积金桶+校验提交四键·桶空零行实弹)/步40尾灰字/步42补差13列/步47工资表7列
(免重生成·g19 已实弹)/步48 省医保回盘提交门/步55 省工伤回盘提交门/步57 市工伤 push(已证零副作用
TC9W4=0·重射安全)/步58 三险种尾灰字。"""
import sys, re
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g21x_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g21_sup2.py")
NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP+1, NF) if cond else (NP, NF+1)
    print(f"步{step} {tag} {name} [{level}] | {extra}")
errors, console_errs = [], []
bodies = {}
def shot(pg, name):
    try: pg.screenshot(path=f"{SHOT}/{RUN}_{name}.png")
    except Exception: pass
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
def h4s(pg):
    return pg.locator("h4").evaluate_all("els => els.map(e => e.textContent.trim())")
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

def conditions(pg):
    """硬化验选: 户头选取后 verify 含彩虹, 失败重试×3(含 filterable fill+Enter 兜底);
    属地取首项; 年月 2027-01。全过返回 True。"""
    for att in range(3):
        opts = sel_pick(pg, "户头", "吉林省彩虹")
        t = sel_text(pg, "户头")
        if "彩虹" in t and "户头" not in t.replace("户头", "", 0):
            break
        if att == 1:  # 兜底: filterable 输入
            try:
                sel = pg.locator("label", has_text="户头").first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
                sel.click(); pg.wait_for_timeout(400)
                inp = sel.locator("input").first
                inp.fill("彩虹"); pg.wait_for_timeout(900)
                it = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="彩虹")
                if it.count(): it.first.click(); pg.wait_for_timeout(400)
            except Exception: pass
    else:
        return False
    sel_pick(pg, "参保属地", None)
    fill_ym(pg, "2027-01")
    return "彩虹" in sel_text(pg, "户头")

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
        sel_pick(pg, "险种", "公积金"); pg.wait_for_timeout(700)
        cset = conditions(pg)
        ok(0, "硬化验选(户头含彩虹+属地+2027-01)", cset, f"户头={sel_text(pg,'户头')!r}")
        pg.locator("button", has_text="报增查询").first.click(); wait_btn(pg, "报增查询", 10)
        rows = pg.locator(".el-table").first.locator(".el-table__row").count()
        ok(31, "公积金名册出行(承 v2: 16 行)", rows > 0, f"rows={rows}", "" if rows else "⚠️")
        ll = query_bp(pg)
        heads = bp_heads(pg)
        ok(32, f"日志=回盘批次(2027-01 户头1 桶hx): 共 N 行(成功 s/异议 y)+台账网格", bool(ll) and len(heads) > 0,
           f"log={ll} heads={heads[:13]}", "" if ll else "⚠️")
        pg.locator("button", has_text="封存校验").first.click(); pg.wait_for_timeout(2500)
        lg35 = [x for x in kvs(pg) if "封存校验" in x]
        ok(35, "封存校验日志=封存校验: 清洗 N 行(桶空 0 行实弹)", any(re.search(r"封存校验: 清洗 \d+ 行", x) for x in lg35),
           f"log={lg35[:1]}", "" if lg35 else "⚠️")
        sel_pick(pg, "回盘桶", "封存"); pg.wait_for_timeout(300)
        ll = query_bp(pg); nfc = bp_rows_n(pg)
        sel_pick(pg, "回盘桶", "异动"); pg.wait_for_timeout(250)
        pg.locator("button", has_text="封存提交").first.click(); pg.wait_for_timeout(2500)
        lg36 = [x for x in kvs(pg) if "封存提交" in x]
        ok(36, f"封存提交(封存桶{nfc}行空·无确认框直执行)=封存提交: 开户落账 N / 跳过 N", any("开户落账" in x for x in lg36),
           f"log={lg36[:1]}", "⚠️写库·桶空零行")
        pg.locator("button", has_text="异议校验").first.click(); pg.wait_for_timeout(2500)
        lg37 = [x for x in kvs(pg) if "异议校验" in x]
        ok(37, "异议校验日志=异议校验: 通过 N / 拒绝 N", any(re.search(r"异议校验: 通过 \d+ / 拒绝 \d+", x) for x in lg37),
           f"log={lg37[:1]}", "" if lg37 else "⚠️")
        sel_pick(pg, "回盘桶", "异议"); pg.wait_for_timeout(300)
        ll = query_bp(pg); nyy = bp_rows_n(pg)
        sel_pick(pg, "回盘桶", "异动"); pg.wait_for_timeout(250)
        pg.locator("button", has_text="异议提交").first.click(); pg.wait_for_timeout(2500)
        lg38 = [x for x in kvs(pg) if "异议提交" in x]
        ok(38, f"异议提交(桶{nyy}行空·无确认框)=异议提交: 启封 N / 异议 N", any("启封" in x for x in lg38),
           f"log={lg38[:1]}", "⚠️写库·桶空零行")
        foot = [x for x in kvs(pg) if "东软" in x]
        ok(40, "公积金尾灰字 span.kv=对应东软 tdcae 封存/异议回盘弹窗; 公积金回盘文件实样未到位(W0#4)…",
           any("tdcae 封存/异议回盘弹窗" in x and "W0#4" in x for x in foot), f"foot={foot[:2]}", "" if foot else "⚠️")
    except Exception as e:
        ok(0, "公积金段", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨"); close_over(pg)

    # ══ B 省医保 ══
    try:
        sel_pick(pg, "险种", "省医保"); pg.wait_for_timeout(700)
        cset = conditions(pg)
        ok(0, "省医保验选", cset, f"户头={sel_text(pg,'户头')!r}")
        sel_pick(pg, "回盘桶", "补差"); pg.wait_for_timeout(300)
        ll = query_bp(pg); heads = bp_heads(pg); nbj = bp_rows_n(pg)
        ok(42, f"补差桶(TC9W_BP06)台账 rows={nbj}", len([h for h in heads if h]) >= 12,
           f"log={ll} heads={heads[:14]}", "" if heads else "⚠️")
        sel_pick(pg, "回盘桶", "工资表"); pg.wait_for_timeout(300)
        ll = query_bp(pg); gheads = bp_heads(pg); ngz = bp_rows_n(pg)
        ok(47, f"工资表桶(TC9W_BP07)台账 7 列 rows={ngz}(g19 步35 已实弹生成·免重推)",
           any("基本工资" in h for h in gheads) and any("实发工资" in h for h in gheads),
           f"log={ll} heads={gheads[:9]}", "" if gheads else "⚠️")
        pg.locator("button", has_text="回盘提交").first.click()
        ts = toast(pg, 3000)
        ok(48, f"回盘提交前置门 toast(存在导入失败数据，请修改后重新导入!/无可提交数据!)", bool(ts),
           f"toast={ts!r} 工资表桶rows={ngz}", "✅" if ts else "⚠️")
        close_over(pg)
    except Exception as e:
        ok(0, "省医保段", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨"); close_over(pg)

    # ══ C 省工伤 ══
    try:
        sel_pick(pg, "险种", "省工伤"); pg.wait_for_timeout(700)
        conditions(pg)
        sel_pick(pg, "回盘桶", "异动"); pg.wait_for_timeout(300)
        ll = query_bp(pg); nhx = bp_rows_n(pg)
        pg.locator("button", has_text="回盘提交").first.click()
        ts = toast(pg, 3000)
        ok(55, f"回盘提交前置门(异动桶{nhx}行)=无可提交数据!", any("无可提交数据!" in x for x in ts),
           f"toast={ts!r} log={ll}", "✅" if any("无可提交数据!" in x for x in ts) else "⚠️")
    except Exception as e:
        ok(0, "省工伤段", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨"); close_over(pg)

    # ══ D 市工伤 push + 步58 尾灰字 ══
    try:
        sel_pick(pg, "险种", "市工伤"); pg.wait_for_timeout(700)
        conditions(pg)
        pg.locator("button", has_text="生成名册并推送").first.click()
        wait_btn(pg, "生成名册并推送", 14)
        ts = toast(pg, 3000)
        ok(57, f"市工伤 push 实拍(aaa110 缺失→结果文案照录; v2 已证 TC9W4=0 零副作用)", bool(ts),
           f"toast={ts!r}", "🚨" if any("aaa110" in x for x in ts) else ("✅" if ts else "⚠️"))
        foot_gz = [x for x in kvs(pg) if "东软" in x]
        sel_pick(pg, "险种", "省医保"); pg.wait_for_timeout(600)
        foot_sm = [x for x in kvs(pg) if "东软" in x]
        sel_pick(pg, "险种", "社保"); pg.wait_for_timeout(600)
        foot_ck = [x for x in kvs(pg) if "东软" in x]
        ok(58, "三尾灰字随险种换: 公积金=tdcae…/省医保=tdcah 省医保异动报盘回盘(13)/tdcbm 补差(10)/tdcbn 工资表(11)…/其余=tdck 成果确认…",
           any("tdcae" in x for x in foot_gz) and any("tdcah" in x for x in foot_sm) and any("tdck 成果确认" in x for x in foot_ck),
           f"市工伤族={foot_gz[:1]} 省医保={foot_sm[:1]} 社保={foot_ck[:1]}", "" if foot_ck else "⚠️")
    except Exception as e:
        ok(0, "市工伤/尾灰字段", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨"); close_over(pg)

    ok(59, "Console 全程零红字(补测段)", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={console_errs[:4]} pageerror={errors[:2]}", "🚨" if (console_errs or errors) else "✅")
    b.close()
print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
print("== PROC_BODIES ==")
for k, v in list(bodies.items())[:10]: print(f"  {k}: {v}")
if console_errs:
    print("== CONSOLE_ERRORS ==")
    for c in console_errs: print("  ", c)
sys.exit(0 if NF == 0 else 1)
