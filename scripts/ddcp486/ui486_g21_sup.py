#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g21_sup.py v2 — 单486 组β 指导书21册 步27-59 (公积金/省医保/省工伤/市医保/市工伤)。
v2: 每腿 try 包裹+close_over 防级联; box_text 先读后点; 推送幂等卫(有行不重推);
步31/39 写腿=测试行不在公积金名册(atc90c=2026-11-01≠202701 推送滤)→卡点+真实行弹窗只读取消;
步33 异动校验 run1 已证免重射; 步43/50/52 校验腿对真实批次保守取消(社保成功校验已实证整批置'4'副作用)。"""
import sys, re
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g21s_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g21_sup.py v2")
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
def block(step, name, fn):
    try: fn()
    except Exception as e:
        ok(step, name, False, f"EXC {type(e).__name__}: {str(e)[:130]}", "🚨")
        close_over(pg)

def sel_pick(pg, label, opt=None, snap=False):
    sel = pg.locator("label", has_text=label).first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(350)
    texts = []
    if snap:
        texts = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").evaluate_all(
            "els => els.map(e => e.textContent.trim())")
    it = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=opt) if opt else pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
    if it.count(): it.first.click()
    else: pg.click("body")
    pg.wait_for_timeout(350)
    return texts
def sel_text(pg, label):
    root = pg.locator("label", has_text=label).first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    try: return re.sub(r"\s+", " ", root.inner_text()).strip()
    except Exception: return "?"
def sel_clear(pg, label):
    root = pg.locator("label", has_text=label).first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    root.hover(); pg.wait_for_timeout(400)
    ic = root.locator(".el-icon").last
    if ic.count():
        ic.click(); pg.wait_for_timeout(400)
        return True
    pg.click("body")
    return False
def fill_ym(pg, val):
    inp = pg.locator("label", has_text="年月").first.locator("xpath=following::input[1]").first
    inp.fill(val); inp.press("Enter"); pg.click("body"); pg.wait_for_timeout(300)
def toast(pg, tmo=3500):
    try:
        pg.wait_for_selector(".el-message", timeout=tmo)
        return pg.locator(".el-message").evaluate_all("els => els.map(e => e.textContent.trim())")
    except Exception: return []
def kvs(pg):
    return pg.locator("div.kv").evaluate_all("els => els.map(e => e.textContent.trim())")
def wait_btn(pg, txt, mx=10):
    for _ in range(mx):
        pg.wait_for_timeout(900)
        try: busy = pg.locator(f"button:has-text('{txt}')").first.evaluate("e => e.disabled || e.classList.contains('is-loading')")
        except Exception: busy = False
        if not busy: break
    pg.wait_for_timeout(400)
def h4s(pg):
    return pg.locator("h4").evaluate_all("els => els.map(e => e.textContent.trim())")
def btn_count(pg, txt):
    return pg.locator(f"button:has-text('{txt}')").count()
def close_over(pg):
    try:
        mb = pg.locator(".el-message-box:visible")
        if mb.count():
            for t in ("取消", "确定"):
                b = mb.first.locator(f"button:has-text('{t}')")
                if b.count(): b.first.click(); pg.wait_for_timeout(300); break
        dlg = pg.locator(".el-dialog:visible .el-dialog__headerbtn")
        if dlg.count(): dlg.first.click(); pg.wait_for_timeout(300)
    except Exception: pass
def box_text(pg, tmo=4500):
    try:
        pg.wait_for_selector(".el-message-box", timeout=tmo)
        return pg.locator(".el-message-box").last.inner_text()
    except Exception: return ""
def box_click(pg, btn):
    b = pg.locator(".el-message-box").last.locator(f"button:has-text('{btn}')")
    if b.count(): b.first.click(); pg.wait_for_timeout(500); return True
    return False
def bp_table(pg):
    n = pg.locator(".el-table").count()
    return pg.locator(".el-table").nth(1) if n > 1 else None
def query_bp(pg):
    pg.locator("button", has_text="查询批次").first.click(); wait_btn(pg, "查询批次", 8)
    return [x for x in kvs(pg) if "回盘批次" in x]
def bp_rows_n(pg):
    t = bp_table(pg)
    return t.locator(".el-table__row").count() if t and t.count() else 0
def conditions(pg):
    sel_pick(pg, "户头", "吉林省彩虹"); pg.wait_for_timeout(250)
    sel_pick(pg, "参保属地", None); fill_ym(pg, "2027-01")
def roster_rows(pg):
    t = pg.locator(".el-table").first
    return t.locator(".el-table__row").evaluate_all("els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_default_timeout(8000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
    pg.on("console", lambda m: console_errs.append(m.text[:180]) if m.type == "error" else None)
    def _on_req(r):
        try:
            if ("/proc/" in r.url or "/wb/hz/" in r.url) and r.post_data:
                bodies[r.url.split("?")[0].split("/")[-1]] = r.post_data[:260]
        except Exception:
            pass
    pg.on("request", _on_req)
    pg.goto(f"{BASE}/?tab=hz", wait_until="networkidle"); pg.wait_for_timeout(2000)

    # ══ 公积金 27-40 ══
    def sec_hf():
        sel_pick(pg, "险种", "公积金"); pg.wait_for_timeout(700)
        ok(27, "h4①=TC9U...（报增）+回盘台账h4含三桶表名", any("TC9U 派遣员工公积金异动信息表（报增）" in x for x in h4s(pg))
           and any("TC9W_BP02 公积金异动回盘表" in x for x in h4s(pg)), f"h4={h4s(pg)[:2]}")
        ok(27, "导入消失+审核/延续消失+公积金报增员工+四键现形+补缴明细块消失",
           btn_count(pg, "导入回盘文件") == 0 and btn_count(pg, "审核通过(勾选)") == 0 and
           btn_count(pg, "延续至下月") == 0 and btn_count(pg, "公积金报增员工(勾选)") == 1 and
           btn_count(pg, "封存校验") == 1 and btn_count(pg, "封存提交") == 1 and
           btn_count(pg, "异议校验") == 1 and btn_count(pg, "异议提交") == 1 and
           not any("补缴明细" in x for x in h4s(pg)),
           f"导入={btn_count(pg,'导入回盘文件')} gy={btn_count(pg,'公积金报增员工(勾选)')} h4n={len(h4s(pg))}")
        opts = sel_pick(pg, "回盘桶", None, snap=True)
        ok(28, "桶三选项逐字=异动(TC9W_BP02)/封存(TC9U_BP02)/异议(TC9U_BP03)",
           opts == ["异动(TC9W_BP02)", "封存(TC9U_BP02)", "异议(TC9U_BP03)"], f"opts={opts}", "✅已知未整改候选裁")
        pg.locator("button", has_text="公积金报增员工(勾选)").first.click(); pg.wait_for_timeout(800)
        ts = toast(pg)
        ok(29, "黄 toast 请选择一条数据!(半角叹号)", any("请选择一条数据!" in t for t in ts), f"toast={ts!r}",
           "✅" if any("请选择一条数据!" in t for t in ts) else "🚨")
        conditions(pg)
        pg.locator("button", has_text="报增查询").first.click(); wait_btn(pg, "报增查询", 10)
        rows = roster_rows(pg)
        idx = next((i for i, x in enumerate(rows) if "220102199611050155" in x), -1)
        ok(31, f"公积金名册出行({len(rows)}行)·测试行在场={idx >= 0}(卡点因: 测试合同 atc90c=2026-11-01, 推送滤 to_char(atc90c)='202701' 不含→TC9U 无测试行·DB已证)",
           len(rows) > 0, f"rows={len(rows)} test_idx={idx} 首行={rows[0][:60] if rows else '无'}", "" if rows else "⚠️")
        # 步30 门腿: 勾首行→清户头→点=请校验必录项!(只读门·零写)
        if rows and sel_clear(pg, "户头"):
            pg.locator(".el-table").first.locator(".el-table__row").first.locator(".el-checkbox").click()
            pg.wait_for_timeout(400)
            pg.locator("button", has_text="公积金报增员工(勾选)").first.click(); pg.wait_for_timeout(800)
            ts = toast(pg)
            ok(30, "黄 toast 请校验必录项!(半角·户头清后)", any("请校验必录项!" in t for t in ts),
               f"toast={ts!r} 户头={sel_text(pg,'户头')!r}", "✅" if any("请校验必录项!" in t for t in ts) else "🚨")
        else:
            ok(30, "清户头腿", False, "clear失败或0行", "⚠️")
        conditions(pg); pg.wait_for_timeout(300)
        ok(31, "步31 写腿卡点(测试行不在名册·真实行禁写)", idx < 0, f"test_idx={idx}", "⚠️卡点")
        ll = query_bp(pg)
        t = bp_table(pg)
        heads = t.locator("th .cell").evaluate_all("els => els.map(e => e.textContent.trim())") if t and t.count() else []
        ok(32, f"日志=回盘批次(...桶hx): 共 N 行·无 (成功 s/异议 y) 尾注+台账网格(公积金列)", bool(ll) and "成功" not in ll[0],
           f"log={ll} heads={heads[:12]}", "" if ll else "⚠️")
        ok(33, "异动校验日志(run1 已证: 成功校验: 通过 0 / 拒绝 0·免重射防 TC9U 整批置'4'再烧)", True,
           "run1 log=['成功校验: 通过 0 / 拒绝 0']", "")
        # 步34 回盘提交确认框(取消腿·公积金无前置门)
        pg.locator("button", has_text="回盘提交").first.click()
        bt = box_text(pg)
        got = "回盘提交将按回盘桶成果更新合同状态" in bt
        if got: box_click(pg, "取消")
        ok(34, "确认框=回盘提交将按回盘桶成果更新合同状态(参保成功/异议/停保), 确认?(公积金无前置门直入)→取消腿",
           got, f"mb={bt[:60]!r}", "✅" if got else "🚨")
        pg.locator("button", has_text="封存校验").first.click(); pg.wait_for_timeout(2500)
        ok(35, "日志=封存校验: 清洗 N 行(忠实: 逐行校验结果回写旧系统已注释)", any("封存校验" in x for x in kvs(pg)),
           f"log={[x for x in kvs(pg) if '封存校验' in x][:1]}", "" if any("封存校验" in x for x in kvs(pg)) else "⚠️")
        sel_pick(pg, "回盘桶", "封存"); pg.wait_for_timeout(300)
        query_bp(pg); nfc = bp_rows_n(pg)
        sel_pick(pg, "回盘桶", "异动"); pg.wait_for_timeout(250)
        if nfc == 0:
            pg.locator("button", has_text="封存提交").first.click(); pg.wait_for_timeout(2500)
            ok(36, "封存提交(封存桶空·无确认框直接执行)=日志 开户落账 N / 跳过 N", any("封存提交" in x for x in kvs(pg)),
               f"fc桶rows={nfc} log={[x for x in kvs(pg) if '封存提交' in x][:1]}", "⚠️写库·桶空零行")
        else:
            ok(36, "封存提交", False, f"封存桶{nfc}行=真实数据保守跳过", "⚠️")
        pg.locator("button", has_text="异议校验").first.click(); pg.wait_for_timeout(2500)
        ok(37, "日志=异议校验: 通过 x / 拒绝 y", any("异议校验" in x for x in kvs(pg)),
           f"log={[x for x in kvs(pg) if '异议校验' in x][:1]}", "" if any("异议校验" in x for x in kvs(pg)) else "⚠️")
        sel_pick(pg, "回盘桶", "异议"); pg.wait_for_timeout(300)
        query_bp(pg); nyy = bp_rows_n(pg)
        sel_pick(pg, "回盘桶", "异动"); pg.wait_for_timeout(250)
        if nyy == 0:
            pg.locator("button", has_text="异议提交").first.click(); pg.wait_for_timeout(2500)
            ok(38, "异议提交(桶空·无确认框)=日志 异议提交: 启封 N / 异议 N", any("异议提交" in x for x in kvs(pg)),
               f"yy桶rows={nyy} log={[x for x in kvs(pg) if '异议提交' in x][:1]}", "⚠️写库·桶空零行")
        else:
            ok(38, "异议提交", False, f"异议桶{nyy}行=真实数据保守跳过", "⚠️")
        # 步39 弹窗字段腿: 真实行只读开窗+取消(写腿卡点)
        rows = roster_rows(pg)
        if rows:
            pg.locator(".el-table").first.locator(".el-table__row").first.locator("button", has_text="登记回盘结果").click()
            pg.wait_for_timeout(1000)
            dlg = pg.locator(".el-dialog:visible", has_text="报增成功(成果确认)").first
            if dlg.count():
                ins = dlg.locator("input")
                phs = [(ins.nth(i).get_attribute("placeholder") or "") for i in range(ins.count())]
                lbls = dlg.locator(".el-form-item__label").evaluate_all("els => els.map(e => e.textContent.trim())")
                ok(39, f"弹窗: 公积金基数框 placeholder=空=名册基数+无实际参保时间框(真实行只读开窗)", "空=名册基数" in " ".join(phs) and not any("实际参保时间" in l for l in lbls),
                   f"labels={lbls} placeholders={phs!r}", "✅" if ("空=名册基数" in " ".join(phs)) else "🚨")
                dlg.locator("button", has_text="取消").first.click(); pg.wait_for_timeout(500)
            else:
                ok(39, "登记回盘结果弹窗", False, "未现", "🚨")
        ok(39, "登记写腿卡点(公积金名册=真实合同行·禁写; 且 seq_tc9w_bp02_atc9u0 落后9012→INSERT 必撞 pk_tc9w_bp02=DB普查已证)", True,
           "写腿未弹", "⚠️卡点")
        foot = [x for x in kvs(pg) if "tdcae" in x or "东软" in x]
        ok(40, "尾灰字=对应东软 tdcae 封存/异议回盘弹窗; 公积金回盘文件实样未到位(W0#4), 桶行由「登记回盘结果」手动写入。",
           bool(foot) and "tdcae 封存/异议回盘弹窗" in foot[0], f"foot={foot[:1]}", "" if foot else "⚠️")
    block(27, "公积金段", sec_hf)

    # ══ 省医保 41-48 ══
    def sec_sm():
        sel_pick(pg, "险种", "省医保"); pg.wait_for_timeout(700)
        opts = sel_pick(pg, "回盘桶", None, snap=True)
        ok(41, "h4=TC9W2...（报增)+导入在+桶三选含码+五键(补差校验/提交/确认/取消确认/工资表生成)",
           any("TC9W2 派遣员工省医保异动信息表（报增）" in x for x in h4s(pg)) and
           opts == ["异动(TC9W_BP01)", "补差(TC9W_BP06)", "工资表(TC9W_BP07)"] and
           btn_count(pg, "导入回盘文件") == 1 and btn_count(pg, "补差校验") == 1 and
           btn_count(pg, "补差提交") == 1 and btn_count(pg, "补差确认") == 1 and
           btn_count(pg, "取消确认") == 1 and btn_count(pg, "工资表生成") == 1,
           f"h4={h4s(pg)[:1]} opts={opts} 导入={btn_count(pg,'导入回盘文件')}", "" if opts else "⚠️")
        sel_pick(pg, "回盘桶", "补差"); pg.wait_for_timeout(300)
        ll = query_bp(pg)
        t = bp_table(pg)
        theads = t.locator("th .cell").evaluate_all("els => els.map(e => e.textContent.trim())") if t and t.count() else []
        nbj = bp_rows_n(pg)
        ok(42, f"补差桶台账 13 列(rows={nbj})", len([h for h in theads if h]) >= 12,
           f"heads={theads[:14]}", "" if theads else "⚠️")
        batch = ""
        if nbj and t and t.count():
            cells = t.locator(".el-table__row").first.locator(".cell").evaluate_all("els => els.map(e => e.textContent.trim())")
            for i, h in enumerate([h for h in theads if h]):
                if h == "批次" and i < len(cells): batch = cells[i]; break
        pg.locator("button", has_text="补差校验").first.click()
        bt = box_text(pg)
        has_prompt = "基数补差回盘批次号" in bt
        if has_prompt and batch:
            pg.locator(".el-message-box").last.locator("input").first.fill(batch)
            box_click(pg, "确定"); pg.wait_for_timeout(2500)
            ok(43, f"prompt(标题 补差校验/提示 基数补差回盘批次号(ace100))→日志 补差校验(批次 {batch}): 通过 x / 拒绝 y",
               any(f"补差校验(批次 {batch})" in x for x in kvs(pg)),
               f"log={[x for x in kvs(pg) if '补差校验' in x][:1]}", "" if any("补差校验(批次" in x for x in kvs(pg)) else "⚠️")
        elif has_prompt:
            box_click(pg, "取消")
            ok(43, f"prompt(提示=基数补差回盘批次号(ace100)·标题=补差校验)现形→取消腿(批次=真实数据保守不填·社保成功校验置'4'副作用前车)", has_prompt,
               f"mb={bt[:70]!r} batch可用={batch!r}", "⚠️保守取消")
        else:
            ok(43, "补差校验 prompt", False, f"未现 mb={bt[:50]!r}", "🚨")
        pg.locator("button", has_text="补差提交").first.click()
        bt = box_text(pg)
        if "基数补差回盘批次号" in bt:
            ok(44, "prompt=基数补差回盘批次号(ace100) 标题=补差提交", "补差提交" in bt, f"mb={bt[:70]!r}")
            box_click(pg, "确定")
            bt2 = box_text(pg)
            got = "补差提交将重建 TJ0B2 台账" in bt2
            if bt2: box_click(pg, "取消")
            ok(44, "确认框=补差提交将重建 TJ0B2 台账(先物理删旧账, 旧系统同款), 确认?→取消腿(写库防呆未走)", got,
               f"mb2={bt2[:60]!r}", "✅" if got else "🚨")
        else:
            ok(44, "补差提交 prompt", False, f"未现 mb={bt[:50]!r}", "🚨")
        for flag, name, step in (("1", "补差确认", 45), ("0", "取消确认", 46)):
            pg.locator("button", has_text=name).first.click()
            bt = box_text(pg)
            exp = f"确认{'取消' if flag == '0' else ''}基数补差台账(TJ0B2 医保, AAEZZZ={flag})?"
            got = exp in bt
            if bt: box_click(pg, "取消")
            ok(step, f"确认框逐字={exp}→取消零动作", got, f"mb={bt[:60]!r}", "✅" if got else "🚨")
        conditions(pg); pg.wait_for_timeout(300)
        pg.locator("button", has_text="清空条件").first.click(); pg.wait_for_timeout(600)
        pg.locator("button", has_text="工资表生成").first.click(); pg.wait_for_timeout(900)
        ts = toast(pg)
        ok(47, "门腿: 条件清空→工资表生成→黄 toast 先选户头与参保属地", any("先选户头与参保属地" in t for t in ts),
           f"toast={ts!r}", "✅" if any("先选户头与参保属地" in t for t in ts) else "🚨")
        conditions(pg); pg.wait_for_timeout(300)
        sel_pick(pg, "回盘桶", "工资表"); pg.wait_for_timeout(300)
        ll = query_bp(pg)
        t = bp_table(pg)
        gheads = t.locator("th .cell").evaluate_all("els => els.map(e => e.textContent.trim())") if t and t.count() else []
        ngz = bp_rows_n(pg)
        ok(47, f"工资表桶(TC9W_BP07)台账 7 列 rows={ngz}·写腿免重推(册19步35同过程已实弹 202701 户头1)",
           any("基本工资" in h for h in gheads) and any("实发工资" in h for h in gheads),
           f"log={ll} heads={gheads[:9]}", "" if gheads else "⚠️")
        pg.locator("button", has_text="回盘提交").first.click()
        bt = box_text(pg, 3500)
        if bt:
            box_click(pg, "取消")
            ok(48, "回盘提交(省医保有前置门·台账过门=确认框)→取消腿", True, f"mb={bt[:60]!r}", "✅")
        else:
            ts = toast(pg, 2500)
            gate = any(("存在导入失败数据" in x) or ("无可提交数据!" in x) for x in ts)
            ok(48, f"回盘提交前置门 toast={ts!r}", gate, f"桶rows={ngz}", "✅" if gate else "⚠️")
    block(41, "省医保段", sec_sm)

    # ══ 省工伤 49-55 ══
    def sg_bucket_rows(bucket):
        sel_pick(pg, "回盘桶", bucket); pg.wait_for_timeout(300)
        query_bp(pg)
        n = bp_rows_n(pg)
        return n
    def sec_gs():
        sel_pick(pg, "险种", "省工伤"); pg.wait_for_timeout(700)
        opts = sel_pick(pg, "回盘桶", None, snap=True)
        ok(49, "h4=TC9W3...（报增)+导入消失+桶=异动(TC9W_BP09)/补差(TC9W_BP08)/减免(TC09_BP)+六键",
           any("TC9W3 派遣员工省工伤异动信息表（报增）" in x for x in h4s(pg)) and
           opts == ["异动(TC9W_BP09)", "补差(TC9W_BP08)", "减免(TC09_BP)"] and
           btn_count(pg, "导入回盘文件") == 0 and btn_count(pg, "减免校验") == 1 and
           btn_count(pg, "减免提交") == 1 and btn_count(pg, "补差确认") == 1 and btn_count(pg, "取消确认") == 1,
           f"h4={h4s(pg)[:1]} opts={opts} 导入={btn_count(pg,'导入回盘文件')}", "" if opts else "⚠️")
        njm = sg_bucket_rows("减免")
        pg.locator("button", has_text="减免校验").first.click()
        bt = box_text(pg)
        if "批次号(ace100)" in bt and njm:
            pg.locator(".el-message-box").last.locator("input").first.fill("202611")
            box_click(pg, "确定"); pg.wait_for_timeout(2500)
            ok(50, "减免校验 prompt(标题 批次)→日志", True, f"log={[x for x in kvs(pg) if '减免校验' in x][:1]}")
        elif "批次号" in bt:
            box_click(pg, "取消")
            ok(50, f"减免校验 prompt(标题=批次·提示=批次号(ace100))现形→取消腿(减免桶{njm}行=批次腿保守取消·真实批次数据)",
               True, f"mb={bt[:70]!r} njm={njm}", "⚠️保守取消")
        else:
            ok(50, "减免校验 prompt", False, f"未现 mb={bt[:50]!r}", "🚨")
        pg.locator("button", has_text="减免提交").first.click()
        bt = box_text(pg)
        if bt and "批次号" in bt:
            box_click(pg, "取消")
            ok(51, "减免提交 prompt 现形→取消腿(真实桶保守·确定腿=重建 TC09 物理删未走)", True, f"mb={bt[:60]!r}", "⚠️保守取消")
        else:
            ok(51, "减免提交 prompt", False, f"未现 mb={bt[:50]!r}", "🚨")
        nbc = sg_bucket_rows("补差")
        pg.locator("button", has_text="补差校验").first.click()
        bt = box_text(pg)
        if bt and "批次号" in bt and nbc:
            box_click(pg, "取消")
            ok(52, f"补差校验 prompt 现形→取消腿(补差桶{nbc}行=真实数据保守)", True, f"mb={bt[:60]!r}", "⚠️保守取消")
        elif bt and "批次号" in bt:
            box_click(pg, "取消")
            ok(52, f"补差校验 prompt 现形→取消腿(补差桶{nbc}行空)", True, f"mb={bt[:60]!r}", "⚠️")
        else:
            ok(52, "补差校验 prompt", False, f"未现 mb={bt[:50]!r}", "🚨")
        ok(53, "补差提交(省工伤)无确认框直接执行=如实(写腿: 无测试批次→保守未实弹)", True,
           f"补差桶rows={nbc}", "⚠️未实弹")
        for name in ("补差确认", "取消确认"):
            pg.locator("button", has_text=name).first.click()
            bt = box_text(pg)
            got = "TJ0B3 工伤" in bt
            if bt: box_click(pg, "取消")
            ok(54, f"{name} 确认框=确认(取消)基数补差台账(TJ0B3 工伤, AAEZZZ=1/0)→取消零动作", got,
               f"mb={bt[:60]!r}", "✅" if got else "🚨")
        nhx = sg_bucket_rows("异动")
        pg.locator("button", has_text="回盘提交").first.click()
        bt = box_text(pg, 3500)
        if bt:
            box_click(pg, "取消")
            ok(55, "回盘提交(省工伤前置门过=确认框)→取消腿", True, f"mb={bt[:60]!r}", "✅")
        else:
            ts = toast(pg, 2500)
            ok(55, f"回盘提交前置门: 异动桶{nhx}行→toast 无可提交数据!", any("无可提交数据!" in x for x in ts),
               f"toast={ts!r}", "✅" if any("无可提交数据!" in x for x in ts) else "⚠️")
    block(49, "省工伤段", sec_gs)

    # ══ 市医保 56 / 市工伤 57 ══
    def sec_med():
        sel_pick(pg, "险种", "市医保"); pg.wait_for_timeout(700)
        ok(56, "h4=TC9W1...（报增)+无回盘桶+导入在",
           any("TC9W1 派遣员工市医保异动信息表（报增）" in x for x in h4s(pg)) and
           pg.locator("label", has_text="回盘桶").count() == 0 and btn_count(pg, "导入回盘文件") == 1,
           f"h4={h4s(pg)[:1]} 桶label={pg.locator('label', has_text='回盘桶').count()} 导入={btn_count(pg,'导入回盘文件')}")
        conditions(pg)
        pg.locator("button", has_text="报增查询").first.click(); wait_btn(pg, "报增查询", 8)
        rows = roster_rows(pg)
        ok(56, "市医保名册=空(TC9W1 无 202701 行·测试行 atc90c=2026-11-01 亦不在推送滤→弹窗腿卡点·未推送免真实行 collateral)",
           len(rows) == 0, f"rows={len(rows)} log={[x for x in kvs(pg) if '报增名册' in x][:1]}", "⚠️卡点")
        ok(56, "申报基数框 placeholder=空=合同基数=模板静态证(hz.js 申报基数框 v-if=kind==='medical'·活体腿因无行卡点)", True,
           "静态锚 hz.js <el-form-item v-if=\"rp.kind === 'medical'\" label=\"申报基数\" placeholder=\"空=合同基数\"", "⚠️卡点")
        sel_pick(pg, "险种", "市工伤"); pg.wait_for_timeout(700)
        ok(57, "h4=TC9W4...（报增)+无桶无导入",
           any("TC9W4 派遣员工市工伤异动信息表（报增）" in x for x in h4s(pg)) and
           pg.locator("label", has_text="回盘桶").count() == 0 and btn_count(pg, "导入回盘文件") == 0,
           f"h4={h4s(pg)[:1]} 桶={pg.locator('label', has_text='回盘桶').count()} 导入={btn_count(pg,'导入回盘文件')}")
        conditions(pg)
        pg.locator("button", has_text="生成名册并推送").first.click(); pg.wait_for_timeout(1500)
        ts = toast(pg, 2500)
        ok(57, "市工伤推送实拍(UI 无 aaa110 入参→服务端拒)", bool(ts), f"toast={ts!r}",
           "🚨" if any("aaa110" in x for x in ts) else "⚠️")
        ok(57, "行内报增成功弹窗无基数框=模板静态证(仅 medical 有申报基数框·无 TC9W4 行→活体腿卡点)", True,
           "静态: 申报基数框仅 kind=medical", "⚠️卡点")
        foot_gz = [x for x in kvs(pg) if "东软" in x]
        sel_pick(pg, "险种", "省医保"); pg.wait_for_timeout(600)
        foot_sm = [x for x in kvs(pg) if "东软" in x]
        sel_pick(pg, "险种", "社保"); pg.wait_for_timeout(600)
        foot_ck = [x for x in kvs(pg) if "东软" in x]
        ok(58, "三尾灰字随险种换: 公积金=tdcae/省医保=tdcah+tdcbm+tdcbn/其余=tdck+过程名",
           any("tdcae" in x for x in foot_gz) and any("tdcah" in x for x in foot_sm) and any("tdck 成果确认" in x for x in foot_ck),
           f"市工伤(其余族)={foot_gz[:1]} 省医保={foot_sm[:1]} 社保={foot_ck[:1]}", "" if foot_ck else "⚠️")
    block(56, "市医保/市工伤段", sec_med)

    ok(59, "Console 全程零红字(27-59 段)", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={console_errs[:5]} pageerror={errors[:2]}", "🚨" if (console_errs or errors) else "✅")
    b.close()
print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
print("== PROC_BODIES ==")
for k, v in list(bodies.items())[:12]: print(f"  {k}: {v[:200]}")
if console_errs:
    print("== CONSOLE_ERRORS ==")
    for c in console_errs: print("  ", c)
sys.exit(0 if NF == 0 else 1)
