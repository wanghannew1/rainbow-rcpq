#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g23_hd.py — 单486 组β 指导书23册(基数申报年度) 页签一「核对 / 确认×4」步1-14。
DB 预勘定谳(2026-12-22 .70 实拍, work/ddcp486/g23_survey2.sql 全程):
  · 户头1+长春+2026 社保线 aa97 = 9440 行(9421 已确认'1' + 19 '0')→ 核对 fire 命中
    heduiGuard(Jishu5Cases.kt:368-378 任一'1'→skipped='已确认年度不重新核对' rows=0 marked=0
    零写)→实弹安全; 确认 fire 只动 aae214_1='3' 行=0 行→零写; 待核① 无户头 fire→
    qrCall 参数门(:452 缺少参数 appCode=-1 零写)。
  · 步12 hdExp 会重发核对过程=同 guard 保护零写; 步13b 用 2027 空年=零写。
全程零真实数据写入; 下载 CSV 存 work/ddcp486/。"""
import sys, re
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g23hd_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g23_hd.py")
NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP+1, NF) if cond else (NP, NF+1)
    print(f"步{step} {tag} {name} [{level}] | {extra}")
errors, console_errs = [], []
proc_calls, aa97_gets = [], []
def toast(pg, tmo=3000):
    try:
        pg.wait_for_selector(".el-message", timeout=tmo)
        return pg.locator(".el-message").evaluate_all("els => els.map(e => e.textContent.trim())")
    except Exception: return []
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
def sel_clear(pg, label):
    root = pg.locator("label", has_text=label).first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    root.hover(); pg.wait_for_timeout(400)
    ic = root.locator(".el-icon").last
    if ic.count():
        ic.click(); pg.wait_for_timeout(400); return True
    pg.click("body"); return False
def inp_by_label(pg, label):
    return pg.locator("label", has_text=label).first.locator("xpath=following::input[1]").first
def kvs(pg):
    return pg.locator(".kv").evaluate_all("els => els.map(e => e.textContent.trim())")
def wait_btn(pg, txt, mx=12):
    for _ in range(mx):
        pg.wait_for_timeout(900)
        try: busy = pg.locator(f"button:has-text('{txt}')").first.evaluate("e => e.disabled || e.classList.contains('is-loading')")
        except Exception: busy = False
        if not busy: break
    pg.wait_for_timeout(500)
def heads_of(pg):
    return pg.locator("[id='pane-hd'] .el-table th").evaluate_all("els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")
def rows_texts(pg):
    return pg.locator("[id='pane-hd'] .el-table__row").evaluate_all("els => els.slice(0,6).map(e => e.innerText.replace(/\\s+/g,' ').trim())")
def rows_n(pg):
    return pg.locator("[id='pane-hd'] .el-table__row").count()

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_default_timeout(8000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
    pg.on("console", lambda m: console_errs.append(m.text[:180]) if m.type == "error" else None)
    def _on_req(r):
        try:
            if "/proc/" in r.url and r.post_data:
                proc_calls.append((r.url.split("/")[-1], r.post_data[:150]))
        except Exception: pass
    def _on_resp(r):
        try:
            if "/wb/jishu/aa97" in r.url:
                aa97_gets.append((r.url.split("?")[1][:80], r.status))
        except Exception: pass
    pg.on("request", _on_req); pg.on("response", _on_resp)
    pg.goto(f"{BASE}/?tab=jishu", wait_until="networkidle"); pg.wait_for_timeout(2200)

    # ══ 步1 条件区三框 + 四页签 ══
    try:
        tabs = pg.locator(".el-tabs__item").evaluate_all("els => els.map(e => e.textContent.trim())")
        y = inp_by_label(pg, "调整年度").input_value()
        ph_head = pg.locator("label", has_text="户头").first.locator("xpath=following::*[contains(@class,'el-select')][1]").first.inner_text()
        ph_dist = pg.locator("label", has_text="参保属地").first.locator("xpath=following::*[contains(@class,'el-select')][1]").first.inner_text()
        ok(1, "条件区: 调整年度=2026/户头 ph=AAA030 户头/属地 ph=区划/四页签齐",
           y == "2026" and "AAA030 户头" in ph_head and "区划" in ph_dist
           and any("核对" in t for t in tabs) and any("基数导入" in t for t in tabs)
           and any("公积金上下限" in t for t in tabs) and any("未申报名单" in t for t in tabs),
           f"year={y!r} ph={ph_head!r}/{ph_dist!r} tabs={tabs}", "" if y == "2026" else "⚠️")
    except Exception as e:
        ok(1, "条件区", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步6 (执行序提前) 无户头点查询=静默 ══
    try:
        pg.locator("[id='pane-hd'] button", has_text="查询").first.click(); pg.wait_for_timeout(1200)
        ts = toast(pg, 1500)
        ok(6, f"无户头点[查询]=静默无反应(load :48 无 aaa030 直 return)·toast={ts!r} aa97请求={len(aa97_gets)}",
           not ts and len(aa97_gets) == 0 and rows_n(pg) == 0,
           f"rows={rows_n(pg)} gets={aa97_gets}", "✅" if (not ts and len(aa97_gets) == 0) else "⚠️")
    except Exception as e:
        ok(6, "无户头查询", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步2/3/4/5 条件选置 ══
    try:
        o1 = sel_pick(pg, "户头", "彩虹")
        ok(2, "户头下拉任选(记码: 吉林省彩虹人才市场=1)", "1" in sel_text(pg, "户头"),
           f"opts={o1[:4]} now={sel_text(pg,'户头')!r}", "" if "1" in sel_text(pg, "户头") else "🚨")
        o2 = sel_pick(pg, "参保属地", "220100000000")
        t2 = sel_text(pg, "参保属地")
        ok(3, "参保属地任选(记码: 吉林省长春市=220100000000)", "220100000000" in t2,
           f"opts={o2[:4]} now={t2!r}", "" if "220100000000" in t2 else "🚨")
        radios = pg.locator("[id='pane-hd'] .el-radio-button").evaluate_all(
            "els => els.map(e => [e.textContent.trim(), e.className])")
        act = [t for t, c in radios if "is-active" in c]
        ok(4, "险种四钮 社保/医保/公积金/工伤 默认亮社保", [t for t, _ in radios] == ["社保", "医保", "公积金", "工伤"] and act == ["社保"],
           f"radios={[t for t,_ in radios]} active={act}", "" if act == ["社保"] else "⚠️")
        inp_by_label(pg, "确认生效年月").fill("202701"); pg.click("body"); pg.wait_for_timeout(300)
        ok(5, "确认生效年月改 202701", inp_by_label(pg, "确认生效年月").input_value() == "202701",
           f"v={inp_by_label(pg,'确认生效年月').input_value()!r}")
    except Exception as e:
        ok(2, "条件选置", False, f"EXC {type(e).__name__}: {str(e)[:140]}", "🚨")

    # ══ 步7 查询出行(9440 行域 LIMIT 500) ══
    try:
        pg.locator("[id='pane-hd'] button", has_text="查询").first.click()
        wait_btn(pg, "查询", 10); pg.wait_for_timeout(600)
        n = rows_n(pg)
        ok(7, f"查询出行(rows={n}, DB 域 9440 行 LIMIT 500) aa97 GET {aa97_gets[:2]}",
           n > 0 and len(aa97_gets) > 0, f"rows={n}", "" if n else "⚠️")
    except Exception as e:
        ok(7, "查询出行", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步8 网格 7 列 + 核对状态中文 + 申报基数 ══
    try:
        hs = [h for h in heads_of(pg) if h]
        st_cells = pg.locator("[id='pane-hd'] .el-table__row td:nth-child(3)").evaluate_all(
            "els => els.slice(0,120).map(e => e.textContent.trim())")
        base_cells = pg.locator("[id='pane-hd'] .el-table__row td:nth-child(4)").evaluate_all(
            "els => els.slice(0,120).map(e => e.textContent.trim())")
        st_seen = sorted(set(st_cells)); base_seen = sorted(set(base_cells))[:6]
        ok(8, f"网格 7 列(姓名/身份证号/核对状态/申报基数/上年月均工资/结算单元/单位)·状态中文实拍 {st_seen}·基数样例 {base_seen}",
           len(hs) == 7 and hs[0] == "姓名" and "核对状态" in hs and all(s in ("未核对/被退回", "已核对待确认", "已确认", "未校验") for s in st_seen),
           f"heads={hs}", "" if len(hs) == 7 else "⚠️")
    except Exception as e:
        ok(8, "网格列集", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步9 清条件→核对→门 toast ══
    try:
        c1 = sel_clear(pg, "户头"); c2 = sel_clear(pg, "参保属地")
        pg.locator("[id='pane-hd'] button", has_text="核对").first.click(); pg.wait_for_timeout(1200)
        ts = toast(pg)
        ok(9, f"清户头属地点[核对]=黄 toast 先选户头与参保属地({c1}/{c2})",
           any("先选户头与参保属地" in t for t in ts),
           f"toast={ts!r}", "✅" if any("先选户头与参保属地" in t for t in ts) else "🚨")
        sel_pick(pg, "户头", "彩虹"); sel_pick(pg, "参保属地", "220100000000")
    except Exception as e:
        ok(9, "核对门", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步10 核对实弹(guard 分支·零写) ══
    try:
        pg.locator("[id='pane-hd'] button", has_text="核对").first.click()
        wait_btn(pg, "核对", 12); pg.wait_for_timeout(700)
        kv = next((x for x in kvs(pg) if "核对完成" in x), "")
        ok(10, f"核对实弹(guard: 域内 9421 行已确认→零写)=kv「{kv}」",
           "核对完成" in kv and "已确认年度不重新核对" in kv,
           f"kv={kv!r} proc={proc_calls[-1] if proc_calls else None}", "✅零写" if kv else "🚨")
    except Exception as e:
        ok(10, "核对实弹", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步11 确认实弹('3'=0 行零写) ══
    try:
        pg.locator("[id='pane-hd'] button", has_text="确认").first.click()
        wait_btn(pg, "确认", 12); pg.wait_for_timeout(700)
        kv = next((x for x in kvs(pg) if "确认完成" in x), "")
        ok(11, f"确认实弹(域内 aae214='3' 行=0→零写)=kv「{kv}」",
           "确认完成: 0 行" in kv, f"kv={kv!r}", "✅零写" if "确认完成: 0 行" in kv else "🚨")
    except Exception as e:
        ok(11, "确认实弹", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步11b 待核① 无户头直点确认 → 后端参数门红 toast ══
    try:
        sel_clear(pg, "户头"); sel_clear(pg, "参保属地"); pg.wait_for_timeout(300)
        pg.locator("[id='pane-hd'] button", has_text="确认").first.click()
        wait_btn(pg, "确认", 8); pg.wait_for_timeout(600)
        ts = toast(pg)
        hit = next((t for t in ts if "缺少参数" in t), "")
        ok("11①", f"待核①答案: 无户头属地直点确认→红 toast「{hit}」(qrCall 参数门 appCode=-1 零写)",
           "缺少参数(需 aae001/aaa030/aaa020/aae002/aae011)" in hit,
           f"toast={ts!r}", "✅待核①" if hit else "🚨")
        sel_pick(pg, "户头", "彩虹"); sel_pick(pg, "参保属地", "220100000000")
    except Exception as e:
        ok("11①", "待核① 无户头确认", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步12 导出基数申报名单(guard 保护重发+CSV 4 列·9421 行) ══
    try:
        with pg.expect_download(timeout=25000) as dli:
            pg.locator("[id='pane-hd'] button", has_text="导出基数申报名单").first.click()
        dl = dli.value
        p = f"{SHOT}/{RUN}_hdexp_sb.csv"
        dl.save_as(p)
        import io
        with open(p, "rb") as f:
            raw = f.read(4000).decode("utf-8", errors="ignore").splitlines()
        ncols = len(raw[0].split(",")) if raw else 0
        nl = sum(1 for _ in open(p, "rb"))
        ok(12, f"导出基数申报名单=CSV「{dl.suggested_filename}」4 列 {raw[0] if raw else ''}·数据行 {nl-1}(核对状态 1/3 行域)",
           dl.suggested_filename == "社保基数申报表.csv" and ncols == 4 and nl > 9000,
           f"file={dl.suggested_filename} cols={ncols} lines={nl} hdr={raw[:1]}", "✅" if ncols == 4 else "⚠️")
    except Exception as e:
        ok(12, "导出基数申报名单", False, f"EXC {type(e).__name__}: {str(e)[:140]}", "🚨")

    # ══ 步13 导出两门(清条件=请校验必录项!·2027 空年=无可导出数据) ══
    try:
        sel_clear(pg, "户头"); sel_clear(pg, "参保属地"); pg.wait_for_timeout(300)
        pg.locator("[id='pane-hd'] button", has_text="导出基数申报名单").first.click(); pg.wait_for_timeout(1200)
        ts1 = toast(pg)
        ok("13a", f"清条件点导出名单=黄 toast「请校验必录项!」(半角叹号)",
           any(t.strip().endswith("请校验必录项!") for t in ts1), f"toast={ts1!r}",
           "✅" if any("请校验必录项!" in t for t in ts1) else "🚨")
        sel_pick(pg, "户头", "彩虹"); sel_pick(pg, "参保属地", "220100000000")
        inp_by_label(pg, "调整年度").fill("2027"); pg.click("body"); pg.wait_for_timeout(400)
        pg.locator("[id='pane-hd'] button", has_text="导出基数申报名单").first.click()
        wait_btn(pg, "导出基数申报名单", 10); pg.wait_for_timeout(600)
        ts2 = toast(pg)
        ok("13b", f"2027 空年(零写重发)点导出名单=「无可导出数据，请重新设置查询条件后再导出」",
           any("无可导出数据" in t for t in ts2), f"toast={ts2!r}",
           "✅" if any("无可导出数据" in t for t in ts2) else "🚨")
        inp_by_label(pg, "调整年度").fill("2026"); pg.click("body"); pg.wait_for_timeout(300)
    except Exception as e:
        ok("13", "导出两门", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步14 网格导出(纯客户端 CSV·待核② 文件名) ══
    try:
        n0 = rows_n(pg)
        with pg.expect_download(timeout=20000) as dli:
            pg.locator("[id='pane-hd'] button", has_text="网格导出").first.click()
        dl = dli.value
        p = f"{SHOT}/{RUN}_hdgrid.csv"
        dl.save_as(p)
        with open(p, "rb") as f:
            raw = f.read(2000).decode("utf-8", errors="ignore").splitlines()
        ok(14, f"网格导出=CSV「{dl.suggested_filename}」7 列 {raw[0] if raw else ''}·行 {n0}(待核②答案: 文件名实见)",
           len(raw) and raw[0].startswith("姓名,身份证号,核对状态,申报基数,上年月均工资,结算单元,单位"),
           f"file={dl.suggested_filename!r} hdr={raw[:1]} gridrows={n0}", "✅待核②")
    except Exception as e:
        ok(14, "网格导出", False, f"EXC {type(e).__name__}: {str(e)[:140]}", "🚨")

    try: pg.screenshot(path=f"{SHOT}/{RUN}_final.png")
    except Exception: pass
    ok(14.9, "Console 页签一段零红字", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={console_errs[:4]} pageerror={errors[:2]}", "🚨" if (console_errs or errors) else "✅")
    b.close()
print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
print("== PROC_CALLS ==")
for u, b_ in proc_calls[:12]: print(f"  {u}: {b_}")
if console_errs:
    print("== CONSOLE_ERRORS ==")
    for c in console_errs: print("  ", c)
sys.exit(0 if NF == 0 else 1)
