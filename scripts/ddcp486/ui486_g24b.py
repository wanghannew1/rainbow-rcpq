#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g24b.py — 单486 组β 指导书24册 步17-28(tj06 线/垫付区/差异说明区/Console 终查)。
DB 预勘定谳(2026-12-22 .70 实拍, work/ddcp486/g24_survey4.sql + g24_survey5.sql):
  · tj0c2 表: 202611 户头1=0 行(指导书场景=空·合法); 202110=470 行 → 步18 加做 18b/18c
    有数月过滤实测(待核②: 无过滤 470 行→姓名过滤=该姓名行数 0<N<470→身份证过滤=0 行)=
    过滤真筛行实证; 测试员工甲在 tj0c2=0 行(从未生成)。
  · tj0z 202701=0 行且 tj0a-f 202701 全 0 → 步22 生成垫付 fire=DELETE 0+INSERT 0 零写
    (Yueqk6Cases.kt dianfu 四线编排·每线先删后插同域)。
  · tj0z 202506 户头1=1622 行 → 步21/23 有数网格(只读 GET /wb/yue/df)。
全程零真实数据写入(步22 后另以 psql 复核 tj0z 202701 仍 0 行)。"""
import sys, re
from urllib.parse import unquote
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g24b_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g24b.py")
NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP+1, NF) if cond else (NP, NF+1)
    print(f"步{step} {tag} {name} [{level}] | {extra}")
errors, console_errs = [], []
proc_calls, proc_resps, reqs = [], [], []
def toast(pg, tmo=3000):
    try:
        pg.wait_for_selector(".el-message", timeout=tmo)
        return pg.locator(".el-message").evaluate_all("els => els.map(e => e.textContent.trim())")
    except Exception: return []
def sel_pick(pg, label, opt=None):
    sel = pg.locator("label", has_text=label).first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(450)
    it = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=opt) if opt else pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
    opts = it.evaluate_all("els => els.slice(0,10).map(e => e.textContent.trim())") if it.count() else []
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
def set_ym(pg, disp):
    inp = inp_by_label(pg, "年月")
    inp.fill(disp); inp.press("Enter"); pg.wait_for_timeout(600)
    return inp.input_value()
def kvs(pg):
    return pg.locator(".kv").evaluate_all("els => els.map(e => e.textContent.trim())")
def poll_kv(pg, sub, mx=30):
    # rp.dfLog 为瞬态文案(dfCreate 置出后即被 await dfLoad() 的「垫付台账 N 行」覆写)——原子在页等待取值
    try:
        h = pg.wait_for_function(
            "() => { const e=[...document.querySelectorAll('.kv')].find(e => e.textContent.includes('%s'));"
            " return e ? e.textContent.trim() : null; }" % sub,
            timeout=mx * 100)
        return h.json_value() if h else ""
    except Exception:
        return ""
def h4s_raw(pg):
    return pg.locator("h4").evaluate_all("els => els.map(e => e.textContent.replace(/\\s+/g,' ').trim())")
def h4_follow_table(pg, h4txt):
    return pg.locator("h4", has_text=h4txt).first.locator(
        "xpath=following::*[contains(@class,'el-table')][1]")
def heads_of(t):
    return [x for x in t.locator("th").evaluate_all(
        "els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())") if x]
def rows_n(t):
    return t.locator(".el-table__row").count()

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_default_timeout(8000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
    pg.on("console", lambda m: console_errs.append(m.text[:180]) if m.type == "error" else None)
    def _on_req(r):
        try:
            if "/proc/" in r.url and r.post_data:
                proc_calls.append((unquote(r.url.split("/")[-1]), r.post_data[:160]))
            elif "/wb/yue/" in r.url:
                reqs.append(("GET", unquote(r.url.split("/wb/")[1])[:130]))
            elif "/interaction/REQ" in r.url:
                reqs.append(("IQUERY", unquote(r.url)[:200]))
        except Exception: pass
    def _on_resp(r):
        try:
            if "/proc/" in r.url:
                proc_resps.append((unquote(r.url.split("/")[-1]), r.text()[:150]))
        except Exception: pass
    pg.on("request", _on_req); pg.on("response", _on_resp)
    pg.goto(f"{BASE}/?tab=yue", wait_until="networkidle"); pg.wait_for_timeout(2400)
    sel_pick(pg, "户头", "彩虹"); sel_pick(pg, "参保属地", "220100000000")
    print(f"## setup: 户头={sel_text(pg,'户头')!r} 属地={sel_text(pg,'参保属地')!r} ym={inp_by_label(pg,'年月').input_value()!r}")

    # ══ 步17 tj06 线: 多两框+确认红钮消失 ══
    try:
        sel_pick(pg, "险种", "市医保应缴费"); pg.wait_for_timeout(700)
        bn = pg.locator("label", has_text="姓名").count()
        bi = pg.locator("label", has_text="身份证号").count()
        bc = pg.locator("button", has_text="月转款确认").count()
        ok(17, f"切市医保应缴费: 姓名框={bn}·身份证号框={bi}·确认红钮={bc}(消失)",
           bn == 1 and bi == 1 and bc == 0, f"姓名={bn} 身份证={bi} 确认钮={bc}",
           "" if (bn and bi and bc == 0) else "🚨")
    except Exception as e:
        ok(17, "tj06 两框", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步18 tj06 查询(待核②: 202611 空=合法 + 202110 有数过滤实测) ══
    try:
        pg.locator("button", has_text="查询台账").first.click(); pg.wait_for_timeout(1500)
        kv = next((x for x in kvs(pg) if "应缴费明细" in x), "")
        gets = [g for g in reqs if "tj0c2" in str(g)]
        ok("18a", f"查询 202611 无过滤: kv「{kv}」(该月 tj0c2=0 行=合法)·GET={gets[:1]}",
           "应缴费明细 0 行" in kv and "生成走【重建】" in kv and gets,
           f"kv={kv!r} gets={gets[:1]}", "" if gets else "⚠️")
        set_ym(pg, "2021-01")
        pg.locator("button", has_text="查询台账").first.click(); pg.wait_for_timeout(1800)
        kv1 = next((x for x in kvs(pg) if "应缴费明细" in x), "")
        t = h4_follow_table(pg, "明细")
        n0 = rows_n(t)
        names = t.locator(".el-table__row td:nth-child(1)").evaluate_all(
            "els => els.slice(0,3000).map(e => e.textContent.trim())")
        pick = next((x for x in names if x), "")
        expect_n = sum(1 for x in names if x == pick)
        inp_by_label(pg, "姓名").fill(pick); pg.click("body"); pg.wait_for_timeout(400)
        pg.locator("button", has_text="查询台账").first.click(); pg.wait_for_timeout(1500)
        n1 = rows_n(t)
        ok("18b", f"待核② 实测(202101 有数月 {n0} 行): 姓名={pick!r} 过滤 {n0}→{n1}(页内同名应={expect_n})",
           n0 > 0 and n1 == expect_n and 0 < n1 < n0,
           f"n0={n0} n1={n1} expect={expect_n} kv1={kv1!r}", "✅待核②" if (n0 > 0 and n1 == expect_n and n1 < n0) else "🚨")
        inp_by_label(pg, "姓名").fill("测试员工甲")
        inp_by_label(pg, "身份证号").fill("220102199611050016"); pg.click("body"); pg.wait_for_timeout(400)
        pg.locator("button", has_text="查询台账").first.click(); pg.wait_for_timeout(1500)
        n2 = rows_n(t)
        kv2 = next((x for x in kvs(pg) if "应缴费明细" in x), "")
        gets2 = [g for g in reqs if "tj0c2" in str(g)][-1:]
        ok("18c", f"待核② 收尾: 姓名=测试员工甲+身份证 220102199611050016→{n2} 行 kv「{kv2}」·两条件随 GET={gets2}",
           n2 == 0 and gets2 and "aac002" in str(gets2) and "aac003=测试员工甲" in str(gets2),
           f"n2={n2} gets={gets2}", "✅待核②" if n2 == 0 else "🚨")
        inp_by_label(pg, "姓名").fill(""); inp_by_label(pg, "身份证号").fill(""); pg.click("body")
    except Exception as e:
        ok(18, "tj06 查询腿", False, f"EXC {type(e).__name__}: {str(e)[:140]}", "🚨")

    # ══ 步19 垫付区标题+两钮 ══
    try:
        h = next((x for x in h4s_raw(pg) if "月垫付台账" in x), "")
        b1 = pg.locator("button", has_text="生成垫付台账").count()
        b2 = pg.locator("button", has_text="查询垫付台账").count()
        ok(19, f"垫付区 h4「{h}」·生成钮{b1}·查询钮{b2}",
           h == "月垫付台账 (TJ0Z, tdce:53 保险月垫付情况)" and b1 == 1 and b2 == 1,
           f"h4={h!r} btns={b1}/{b2}", "" if h and b1 and b2 else "⚠️")
    except Exception as e:
        ok(19, "垫付区头", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步20 清户头→查询垫付=门 ══
    try:
        c = sel_clear(pg, "户头")
        pg.locator("button", has_text="查询垫付台账").first.click(); pg.wait_for_timeout(1100)
        ts = toast(pg)
        ok(20, f"清户头({c})点查询垫付=黄 toast 先选户头",
           any(t.strip() == "先选户头" for t in ts), f"toast={ts!r}",
           "✅" if any("先选户头" in t for t in ts) else "🚨")
        sel_pick(pg, "户头", "彩虹")
    except Exception as e:
        ok(20, "垫付门", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步21 查询垫付 202506(1622 行域) ══
    try:
        set_ym(pg, "2025-06")
        pg.locator("button", has_text="查询垫付台账").first.click(); pg.wait_for_timeout(1800)
        kv = next((x for x in kvs(pg) if "垫付台账" in x), "")
        t = h4_follow_table(pg, "月垫付台账")
        n = rows_n(t)
        ths = heads_of(t)
        tt = t.locator(".el-table__row td:nth-child(1)").evaluate_all(
            "els => els.slice(0,200).map(e => e.textContent.trim())")
        df = t.locator(".el-table__row td:nth-child(9)").evaluate_all(
            "els => els.slice(0,200).map(e => e.textContent.trim())")
        gets = [g for g in reqs if "yue/df" in str(g)][-1:]
        exp_h = ["险种", "结算单元", "单位", "缴费人数", "缴费合计", "补缴人数", "补缴合计", "转款合计", "垫付", "垫付金额", "业务员", "经办时间"]
        ttmap = sorted(set(tt)); dfmap = sorted(set(df))
        ok(21, f"查询垫付 202506: kv「{kv}」rows={n}·12 列={ths}·险种译名 {ttmap}·垫付 tag {dfmap}·GET={gets}",
           "垫付台账" in kv and n > 0 and ths == exp_h
           and all(x in ("社保", "省医保", "市医保", "省工伤", "市工伤", "省公积金", "市公积金") for x in ttmap)
           and all(x in ("垫付", "未垫") for x in dfmap) and gets,
           f"kv={kv!r} n={n} tt={ttmap} df={dfmap} gets={gets}", "" if n else "⚠️")
    except Exception as e:
        ok(21, "查询垫付", False, f"EXC {type(e).__name__}: {str(e)[:130]}", "🚨")

    # ══ 步22 生成垫付 202701(全空月=零写) ══
    try:
        import time as _t
        def _slow_df(route):
            _t.sleep(1.0); route.continue_()
        set_ym(pg, "2027-01")
        pg.route("**/wb/yue/df*", _slow_df)  # 瞬态 dfLog 抓现辅助(腿毕即撤)
        n_proc0 = len(proc_calls)
        pg.locator("button", has_text="生成垫付台账").first.click()
        kv = poll_kv(pg, "生成完成") or poll_kv(pg, "生成失败")
        pg.wait_for_timeout(1500); pg.unroute("**/wb/yue/df*")
        pc = [c for c in proc_calls[n_proc0:]]
        pr = [r for r in proc_resps if "垫付" in r[0]][-1:]
        t = h4_follow_table(pg, "月垫付台账")
        n = rows_n(t)
        ok(22, f"生成垫付 202701(全空月·DELETE 0+INSERT 0=零写): kv「{kv}」·proc={pc[:1]}·resp={pr}·重查 rows={n}",
           "垫付台账生成完成: 0 行" in kv and "清欠级联" in kv and pc and pr and '"inserted":0' in pr[0][1].replace(" ", "") and n == 0,
           f"kv={kv!r} proc={pc[:1]} resp={pr} rows={n}", "✅零写" if "生成完成: 0 行" in kv else "🚨")
    except Exception as e:
        ok(22, "生成垫付", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步23 可选时刻列(202506 有数网格·待核③) ══
    try:
        set_ym(pg, "2025-06")
        pg.locator("button", has_text="查询垫付台账").first.click(); pg.wait_for_timeout(1700)
        t = h4_follow_table(pg, "月垫付台账")
        th0 = heads_of(t)
        pg.locator("button", has_text="字段(").first.click(); pg.wait_for_timeout(700)
        ck1 = pg.locator(".el-popover:visible .el-checkbox", has_text="aae036__ts")
        ck2 = pg.locator(".el-popover:visible .el-checkbox", has_text="aae136__ts")
        n_all = pg.locator(".el-popover:visible .el-checkbox").count()
        ck1.first.click(); pg.wait_for_timeout(700)
        ck2.first.click(); pg.wait_for_timeout(900)
        th1 = heads_of(t)
        cells = t.locator(".el-table__row").first.locator("td").evaluate_all(
            "els => els.map(e => e.textContent.trim())")
        tail = cells[-2:] if len(cells) >= 2 else []
        ok(23, f"时刻列勾现: 列数 {len(th0)}→{len(th1)}·尾两列={th1[-2:]}·首行尾两格={tail}(待核③: 值格式实见)",
           len(th1) == len(th0) + 2 and all(("aae036__ts" in h or "aae136__ts" in h or "时分秒" in h) for h in th1[-2:]),
           f"th0={len(th0)} th1={th1[-3:]} tail={tail} panel_items={n_all}", "✅待核③" if len(th1) == len(th0)+2 else "⚠️")
        ck1.first.click(); ck2.first.click(); pg.wait_for_timeout(600)  # 还原默认
        pg.click("body")
    except Exception as e:
        ok(23, "时刻列", False, f"EXC {type(e).__name__}: {str(e)[:130]}", "🚨")

    # ══ 步24 市医保→差异说明区现形 ══
    try:
        sel_pick(pg, "险种", "市医保"); pg.wait_for_timeout(800)
        h = next((x for x in h4s_raw(pg) if "保险差异说明" in x), "")
        bq = pg.locator("button", has_text="重置").count()
        note = next((x for x in kvs(pg) if "doResetSb" in x), "")
        ok(24, f"切市医保: 差异说明区 h4「{h}」·重置钮={bq}·长注在页={bool(note)}",
           h == "保险差异说明查询 (旧 tdcba tab1 · TC07_LIST)" and bq == 1 and bool(note),
           f"h4={h!r} reset={bq} note={note[:60]}…", "" if h else "⚠️")
    except Exception as e:
        ok(24, "差异说明区", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步25 差异说明查询(202108 户头1 无属地=265 行域·TC07_LIST 表该月有数) ══
    try:
        set_ym(pg, "2021-08")
        sel_clear(pg, "参保属地")
        pg.locator("h4", has_text="保险差异说明").first.locator(
            "xpath=following::button[contains(., '查询')][1]").first.click()
        pg.wait_for_timeout(2000)
        t = h4_follow_table(pg, "保险差异说明")
        ths = heads_of(t)
        n = rows_n(t)
        iq = [g for g in reqs if str(g[0]) == "IQUERY"][-1:]
        tot = pg.locator(".el-pagination").first.locator(".el-pagination__total").inner_text() if pg.locator(".el-pagination").count() else "?"
        ok(25, f"差异说明查询: 6 列={ths}·本页 {n} 行·分页器「{tot}」·iquery={iq}",
           len(ths) == 6 and n == 10 and iq and "tc07_listStore" in str(iq) and "comm_2" in str(iq),
           f"ths={ths} n={n} total={tot} iq={str(iq)[:170]}", "" if n else "⚠️")
    except Exception as e:
        ok(25, "差异说明查询", False, f"EXC {type(e).__name__}: {str(e)[:130]}", "🚨")

    # ══ 步26 分页第 2 页 ══
    try:
        t = h4_follow_table(pg, "保险差异说明")
        r1 = t.locator(".el-table__row").first.locator("td").nth(1).inner_text()
        pg.locator(".el-pagination .el-pager li").filter(has_text=re.compile(r"^2$")).first.click(); pg.wait_for_timeout(1800)
        n = rows_n(t)
        r2 = t.locator(".el-table__row").first.locator("td").nth(1).inner_text()
        cur = pg.locator(".el-pagination .el-pager li.is-active").inner_text()
        ok(26, f"翻页 2: 行数={n}·首行身份证 {r1!r}→{r2!r}·当前页={cur}",
           n == 10 and r1 != r2 and cur == "2",
           f"n={n} r1={r1!r} r2={r2!r} page={cur}", "" if (r1 != r2 and cur == "2") else "⚠️")
    except Exception as e:
        ok(26, "分页翻页", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步27 重置(只清不查) ══
    try:
        iq0 = len([g for g in reqs if str(g[0]) == "IQUERY"])
        n0 = rows_n(h4_follow_table(pg, "保险差异说明"))
        pg.locator("h4", has_text="保险差异说明").first.locator(
            "xpath=following::button[contains(., '重置')][1]").first.click()
        pg.wait_for_timeout(1100)
        ym = inp_by_label(pg, "年月").input_value()
        d = sel_text(pg, "参保属地"); h = sel_text(pg, "户头")
        iq1 = len([g for g in reqs if str(g[0]) == "IQUERY"])
        n1 = rows_n(h4_follow_table(pg, "保险差异说明"))
        ok(27, f"重置: 年月={ym!r}(当前月)·属地={d!r}(长春)·户头={h!r}(清空)·iquery Δ={iq1-iq0}·网格 {n0}→{n1}(不重查)",
           "2026-12" in ym and "220100000000" in d and ("彩虹" not in h) and iq1 == iq0 and n1 == n0,
           f"ym={ym!r} district={d!r} head={h!r} iqΔ={iq1-iq0} rows {n0}→{n1}",
           "✅" if ("2026-12" in ym and iq1 == iq0) else "⚠️")
    except Exception as e:
        ok(27, "重置", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    try: pg.screenshot(path=f"{SHOT}/{RUN}_final.png")
    except Exception: pass
    ok(28, "Console 全程零红字", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={console_errs[:4]} pageerror={errors[:2]}", "🚨" if (console_errs or errors) else "✅")
    b.close()
print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
print("== PROC_CALLS ==")
for u, b_ in proc_calls[:10]: print(f"  {u}: {b_}")
print("== PROC_RESPS ==")
for u, b_ in proc_resps[:10]: print(f"  {u}: {b_}")
print("== REQS ==")
for k, b_ in reqs[:16]: print(f"  {k}: {b_}")
if console_errs:
    print("== CONSOLE_ERRORS ==")
    for c in console_errs: print("  ", c)
sys.exit(0 if NF == 0 else 1)
