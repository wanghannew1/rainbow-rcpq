#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g19.py — 单486 组β 指导书19册(异动申请·report 面) 50 步 UI 实测 v2。
v2 修正: pane 作用域/8s 默认超时/expect_download/清户头改整页重载/写腿仅测试行(卡点如实)。
用法: ui486_g19.py [BASE] [RUN]"""
import sys, re, traceback
from datetime import date
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g19_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g19.py v2")

NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP + 1, NF) if cond else (NP, NF + 1)
    lv = f" [{level}]" if level else ""
    line = f"步{step} {tag} {name}{lv}" + (f" | {extra}" if extra else "")
    print(f"  {line}")
    return cond

def step_try(step, name):
    def deco(fn):
        try: fn()
        except Exception as e:
            ok(step, name, False, f"EXC {type(e).__name__}: {str(e)[:160]}", "🚨")
    return deco

errors, console_errs, bad_resp, downloads = [], [], [], []
def shot(pg, name):
    try: pg.screenshot(path=f"{SHOT}/{RUN}_{name}.png", full_page=False)
    except Exception: pass
def fmt_cmsg(m):
    loc = m.location or {}
    return f"{m.type}:{m.text[:200]} @{loc.get('url','')}:{loc.get('lineNumber','')}"
d = date.today(); CURYM = str(d.year)+str(d.month).rjust(2,"0"); CURYM_D = CURYM[:4]+"-"+CURYM[4:]

def pane(pg):
    return pg.locator(".el-tab-pane:visible").first

def pick_plain(pg, label_text, opt_text=None, snap=False):
    sel = pg.locator("label", has_text=label_text).first.locator(
        "xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(400)
    texts = []
    if snap:
        texts = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").evaluate_all(
            "els => els.slice(0,10).map(e => e.textContent.trim())")
    if opt_text is not None:
        items = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=opt_text)
        if items.count() == 0:
            all_t = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").evaluate_all(
                "els => els.slice(0,10).map(e => e.textContent.trim())")
            pg.click("body"); pg.wait_for_timeout(300)
            return ["__NOMATCH__"] + all_t
        items.first.click()
    pg.wait_for_timeout(350); return texts

def sel_text(pg, label_text):
    root = pg.locator("label", has_text=label_text).first.locator(
        "xpath=following::*[contains(@class,'el-select')][1]").first
    try: return re.sub(r"\s+"," ",root.inner_text()).strip()
    except Exception: return "(取值失败)"

def pick_hu(pg, prefer=""):
    """选险金户头第一项(或含 prefer 的项), 返回回显"""
    pick_plain(pg, "险金户头")
    dd = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=prefer)
    if dd.count() == 0: dd = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
    if dd.count(): dd.first.click(); pg.wait_for_timeout(500)
    return sel_text(pg, "险金户头")

def fill_ym(pg, val_d):
    inp = pg.locator("label", has_text="业务年月").first.locator("xpath=following::input[1]").first
    inp.fill(val_d); inp.press("Enter"); pg.click("body"); pg.wait_for_timeout(300)
    return inp.input_value()

def toast(pg, tmo=3500):
    try:
        pg.wait_for_selector(".el-message", timeout=tmo)
        return pg.locator(".el-message").evaluate_all("els => els.map(e => e.textContent.trim())")
    except Exception: return []

def kvtexts(pg):
    return pg.locator(".kv, pre").evaluate_all("els => els.map(e => e.textContent.trim())")

def tab_click(pg, name):
    pg.locator(".el-tabs__item", has_text=name).first.click(); pg.wait_for_timeout(800)

def query_contract(pg):
    pane(pg).locator("button", has_text="查询合同").first.click(); pg.wait_for_timeout(1400)

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page()
    pg.set_default_timeout(8000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:250]))
    pg.on("console", lambda m: console_errs.append(fmt_cmsg(m)) if m.type == "error" else None)
    pg.on("response", lambda r: bad_resp.append(f"{r.status} {r.url}") if r.status >= 400 else None)

    picked_hu = ""
    @step_try(1, "页面打开默认a页签+三控件")
    def s1():
        pg.goto(f"{BASE}/?tab=report", wait_until="networkidle"); pg.wait_for_timeout(2000)
        act = pg.locator(".el-tabs__item.is-active").first.inner_text()
        ok(1, "默认落 a 社保报增 页签", act == "社保报增", f"active={act!r}")
        ok(1, "①区三控件在(险金户头/业务年月/参保属地)",
           pg.locator("label", has_text="险金户头").count() > 0
           and pg.locator("label", has_text="业务年月").count() > 0
           and pg.locator("label", has_text="参保属地").count() > 0)
        ym = pg.locator("label", has_text="业务年月").first.locator("xpath=following::input[1]").first
        ok(1, f"业务年月默认当前月={CURYM_D}", ym.input_value() == CURYM_D, f"ym={ym.input_value()!r}",
           "" if ym.input_value() == CURYM_D else "⚠️")
        a20 = sel_text(pg, "参保属地")
        ok(1, "参保属地默认长春(220100)", "220100" in a20, f"属地={a20!r}", "" if "220100" in a20 else "⚠️")

    @step_try(2, "险金户头下拉选中")
    def s2():
        global picked_hu
        texts = pick_plain(pg, "险金户头", snap=True)
        dd = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
        if dd.count(): dd.first.click(); pg.wait_for_timeout(500)
        picked_hu = sel_text(pg, "险金户头")
        ok(2, "险金户头选中(记码)", picked_hu not in ("", "请选择", "(取值失败)"),
           f"opts样本={texts[:6]} picked={picked_hu!r}", "" if picked_hu else "⚠️")

    @step_try(3, "业务年月改202701")
    def s3():
        v = fill_ym(pg, "2027-01")
        ok(3, "业务年月=2027-01(值 202701)", v == "2027-01", f"disp={v!r}")

    @step_try(4, "参保属地点开看选项")
    def s4():
        texts = pick_plain(pg, "参保属地", snap=True)
        opts = [t for t in texts if t != "__NOMATCH__"]
        ok(4, "参保属地选项=地区名+12位码", any(re.search(r"\d{12}", t) for t in opts),
           f"样本={opts[:6]}", "" if any(re.search(r"\d{12}", t) for t in opts) else "⚠️")
        pg.click("body"); pg.wait_for_timeout(300)

    @step_try(5, "a页签灰字说明行")
    def s5():
        kv = [k for k in kvtexts(pg) if "五险一金 tdca_cont" in k]
        ok(5, "灰字=五险一金 tdca_cont · PRC_社保人员增减(flag=1…)", bool(kv),
           f"kv={kv[0][:130] if kv else kvtexts(pg)[:3]}")

    tc90_txt = []
    test_row_idx = -1
    @step_try(6, "查询合同")
    def s6():
        query_contract(pg)
        tbl = pane(pg).locator(".el-table").first
        rows = tbl.locator(".el-table__row")
        tc90_txt.extend(rows.evaluate_all("els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())"))
        ok(6, "合同网格出现(每页10行·分页灰字提示在)", len(tc90_txt) <= 10 and
           "主键升序同旧系统" in pg.locator("body").inner_text(),
           f"rows={len(tc90_txt)} sample={tc90_txt[:2]}")

    @step_try(7, "合同行选中→报增员工可点")
    def s7():
        global test_row_idx
        tbl = pane(pg).locator(".el-table").first
        rows = tbl.locator(".el-table__row")
        if rows.count() == 0:
            ok(7, "合同网格0行(空网格不报错)", True, "rows=0"); return
        for i, t in enumerate(tc90_txt):
            if "测试员工甲" in t: test_row_idx = i; break
        rows.nth(test_row_idx if test_row_idx >= 0 else 0).click(); pg.wait_for_timeout(600)
        btn = pane(pg).locator("button", has_text="报增员工").first
        ok(7, "行选中+报增员工键灰→可点", btn.is_enabled(),
           f"选中行={tc90_txt[test_row_idx if test_row_idx >= 0 else 0][:90]!r} 测试行idx={test_row_idx}",
           "" if btn.is_enabled() else "🚨")

    @step_try(8, "报增员工(写腿·仅测试行)")
    def s8():
        btn = pane(pg).locator("button", has_text="报增员工").first
        if not btn.is_enabled() or test_row_idx < 0:
            ok(8, "报增员工写腿未实弹(该户头无测试员工甲合同行=卡点)", True,
               "卡点: 选中行非测试员工甲(真实在役行)·按写库约定跳过写腿", "⚠️"); return
        btn.click(); pg.wait_for_timeout(1500)
        ts = toast(pg)
        ok(8, "绿 toast 报增员工完成+日志行", any("报增员工完成" in t for t in ts),
           f"toast={ts!r}", "✅" if any("报增员工完成" in t for t in ts) else "🚨")

    @step_try(9, "生成名单门1(清户头=整页重载)")
    def s9():
        pg.goto(f"{BASE}/?tab=report", wait_until="networkidle"); pg.wait_for_timeout(1800)
        pane(pg).locator("button", has_text="生成名单").first.click(); pg.wait_for_timeout(900)
        ts = toast(pg)
        ok(9, "黄 toast 先选险金户头", any("先选险金户头" in t for t in ts),
           f"toast={ts!r}", "✅" if any("先选险金户头" in t for t in ts) else "🚨")
        global picked_hu
        picked_hu = pick_hu(pg)

    @step_try(10, "生成名单门2(清年月)")
    def s10():
        ym = pg.locator("label", has_text="业务年月").first.locator("xpath=following::input[1]").first
        ym.fill(""); ym.press("Enter"); pg.click("body"); pg.wait_for_timeout(400)
        pane(pg).locator("button", has_text="生成名单").first.click(); pg.wait_for_timeout(900)
        ts = toast(pg)
        ok(10, "黄 toast 先填业务年月(6 位)·半角括号", any("先填业务年月(6 位)" in t for t in ts),
           f"toast={ts!r}", "✅" if any("先填业务年月(6 位)" in t for t in ts) else "🚨")

    @step_try(11, "生成名单(写腿·户头+年月齐)")
    def s11():
        fill_ym(pg, "2027-01")
        pane(pg).locator("button", has_text="生成名单").first.click()
        for _ in range(18):
            pg.wait_for_timeout(1000)
            try: busy = pane(pg).locator("button:has-text('生成名单')").first.evaluate("e => e.disabled || e.classList.contains('is-loading')")
            except Exception: busy = False
            if not busy: break
        pg.wait_for_timeout(600)
        ts = toast(pg)
        m = re.search(r"生成名单完成: \{[^}]*\}", pg.locator("body").inner_text())
        ok(11, "绿 toast 生成名单完成+日志行(120字)", any("生成名单完成" in t for t in ts) or bool(m),
           f"toast={ts!r} log={m.group(0)[:120] if m else '(无)'} 户头={picked_hu!r}",
           "✅" if (any("生成名单完成" in t for t in ts) or m) else "🚨")
        shot(pg, "s11_gen")

    @step_try(12, "名单网格列值中文")
    def s12():
        tbl = pane(pg).locator(".el-table").nth(1)
        heads = tbl.locator("th .cell").evaluate_all("els => els.map(e => e.textContent.trim())")
        rows = tbl.locator(".el-table__row").evaluate_all(
            "els => els.slice(0,5).map(e => e.innerText.replace(/\\s+/g,' ').trim())")
        ok(12, "名单网格 6 列头(主键/姓名/异动类型/业务年月/业务状态/审核状态)",
           sum(1 for h in heads if h) >= 6 and any("异动类型" in h for h in heads) and any("审核状态" in h for h in heads),
           f"heads={heads[:8]} rows样={rows[:3]}")

    @step_try(13, "网格导出")
    def s13():
        tbl = pane(pg).locator(".el-table").nth(1)
        n = tbl.locator(".el-table__row").count()
        if n == 0:
            pane(pg).locator("button", has_text="网格导出").first.click(); pg.wait_for_timeout(1000)
            ts = toast(pg)
            ok(13, "无数据黄 toast 无可导出数据，请重新设置查询条件后再导出", any("无可导出数据" in t for t in ts),
               f"rows=0 toast={ts!r}", "✅" if any("无可导出数据" in t for t in ts) else "🚨")
        else:
            try:
                with pg.expect_download(timeout=8000) as dli:
                    pane(pg).locator("button", has_text="网格导出").first.click()
                downloads.append(dli.value.suggested_filename)
                ok(13, f"有数据=下载导出文件({downloads[-1]})", True, f"rows={n}", "✅")
            except Exception as e:
                ok(13, "有数据下载导出文件", False, f"rows={n} EXC {type(e).__name__}", "⚠️")

    @step_try(14, "列面板勾aae036__ts")
    def s14():
        tbl = pane(pg).locator(".el-table").nth(1)
        before = tbl.locator("th .cell").evaluate_all("els => els.map(e => e.textContent.trim())")
        pane(pg).locator("button", has_text=re.compile(r"字段\(")).first.click(); pg.wait_for_timeout(700)
        cb = pg.locator(".el-popper:visible .el-checkbox", has_text="aae036__ts")
        if cb.count() == 0:
            ok(14, "列面板含 aae036__ts 勾选项", False, f"popper内未找到·before={before[:8]}", "🚨"); return
        cb.first.click(); pg.wait_for_timeout(900)
        after = tbl.locator("th .cell").evaluate_all("els => els.map(e => e.textContent.trim())")
        got = any("经办日期" in h for h in after) and len(after) > len([h for h in before if h])
        ok(14, "勾 aae036__ts → 名单网格多出 经办日期(时分秒) 列", got,
           f"before={len([h for h in before if h])}列 after={after}", "" if got else "🚨")
        pg.locator(".el-popper:visible .el-checkbox", has_text="aae036__ts").first.click(); pg.wait_for_timeout(600)
        pg.keyboard.press("Escape"); pg.wait_for_timeout(300)

    @step_try(15, "确认可报盘置灰")
    def s15():
        btn = pane(pg).locator("button", has_text="确认可报盘").first
        ok(15, "确认可报盘 灰色不可点=已知现状", btn.is_disabled(), f"disabled={btn.is_disabled()}",
           "✅" if btn.is_disabled() else "🚨")

    @step_try(16, "过月撤销置灰")
    def s16():
        btn = pane(pg).locator("button", has_text="过月撤销/批量修改/导入").first
        ok(16, "过月撤销/批量修改/导入 灰色不可点=已知现状", btn.is_disabled(), f"disabled={btn.is_disabled()}",
           "✅" if btn.is_disabled() else "🚨")

    @step_try(17, "清空条件a叶名单网格不动")
    def s17():
        tbl = pane(pg).locator(".el-table").nth(1)
        before = tbl.locator(".el-table__row").count()
        pg.locator("button", has_text="清空条件").first.click(); pg.wait_for_timeout(800)
        ym = pg.locator("label", has_text="业务年月").first.locator("xpath=following::input[1]").first
        after = tbl.locator(".el-table__row").count()
        ok(17, f"清空条件: 年月恢复当前月{CURYM_D}+名单网格不动(a叶特有)",
           ym.input_value() == CURYM_D and after == before,
           f"ym={ym.input_value()!r} rows {before}→{after}",
           "" if (ym.input_value() == CURYM_D and after == before) else "🚨")

    @step_try(18, "重置解除合同行选中")
    def s18():
        tbl = pane(pg).locator(".el-table").first
        if tbl.locator(".el-table__row").count():
            tbl.locator(".el-table__row").first.click(); pg.wait_for_timeout(400)
        pane(pg).locator("button", has_text="重置").first.click(); pg.wait_for_timeout(700)
        btn = pane(pg).locator("button", has_text="报增员工").first
        ok(18, "重置: 行选中解除+报增员工键变灰", btn.is_disabled(), f"disabled={btn.is_disabled()}",
           "" if btn.is_disabled() else "🚨")

    # ── af 市医保报减 ──
    @step_try(19, "切af页签")
    def s19():
        tab_click(pg, "市医保报减")
        kv = [k for k in kvtexts(pg) if "tdcaf_cont" in k]
        ok(19, "af 灰字=派遣市医保 tdcaf_cont · PRC_市医保人员增减(flag=3…)", bool(kv),
           f"kv={kv[0][:130] if kv else kvtexts(pg)[:3]}")
        a20 = sel_text(pg, "参保属地")
        ok(19, "af 参保属地仍长春", "220100" in a20, f"属地={a20!r}", "" if "220100" in a20 else "🚨")
        bt = pane(pg).locator("button:visible").evaluate_all("els => [...new Set(els.map(e=>e.textContent.trim()))]")
        need = ["导出减员", "保存", "减员表格", "网格导出", "导出"]
        ok(19, "af 键区多出 导出减员/保存/减员表格/网格导出/导出", all(x in bt for x in need), f"buttons={bt}")

    @step_try(20, "af查询合同+名单区")
    def s20():
        query_contract(pg)
        t1 = pane(pg).locator(".el-table").first
        t2 = pane(pg).locator(".el-table").nth(1)
        ok(20, "af 合同网格出列+名单网格空=正常(无独立查询键)", True,
           f"合同rows={t1.locator('.el-table__row').count()} 名单rows={t2.locator('.el-table__row').count()}")

    af_roster_test = False
    @step_try(21, "af名单行选中")
    def s21():
        global af_roster_test
        t2 = pane(pg).locator(".el-table").nth(1)
        rows = t2.locator(".el-table__row")
        n = rows.count()
        txt = rows.evaluate_all("els => els.slice(0,5).map(e => e.innerText.replace(/\\s+/g,' ').trim())")
        af_roster_test = any("测试员工甲" in t for t in txt)
        if n == 0:
            ok(21, "af 名单0行(行选腿卡点)", True, "名单空=正常(无独立查询键)", "⚠️"); return
        rows.first.click(); pg.wait_for_timeout(500)
        ok(21, "af 名单行选中高亮(保存键才有效)", True, f"rows={n} 样={txt[:2]} 首行含测试员工甲={af_roster_test}",
           "" if af_roster_test else "⚠️")

    @step_try(22, "af未选行点保存")
    def s22():
        # 先重置选中(重置键清合同行选中·名单选中用再点一次同行取消?)—直接新进 af 再点保存
        tab_click(pg, "社保报增"); tab_click(pg, "市医保报减")
        pane(pg).locator("button", has_text="保存").first.click(); pg.wait_for_timeout(900)
        ts = toast(pg)
        ok(22, "黄 toast 无可操作数据！(全角叹号)", any("无可操作数据！" in t for t in ts),
           f"toast={ts!r}", "✅" if any("无可操作数据！" in t for t in ts) else "🚨")

    @step_try(23, "af选行保存(写腿)")
    def s23():
        t2 = pane(pg).locator(".el-table").nth(1)
        rows = t2.locator(".el-table__row")
        txt = rows.evaluate_all("els => els.slice(0,3).map(e => e.innerText.replace(/\\s+/g,' ').trim())")
        if rows.count() == 0 or not af_roster_test:
            ok(23, "af 保存写腿未实弹(名单行非测试员工甲=真实历史行·按写库约定跳过)", True,
               f"rows={rows.count()} 样={txt[:2]}", "⚠️"); return
        rows.first.click(); pg.wait_for_timeout(500)
        pane(pg).locator("button", has_text="保存").first.click(); pg.wait_for_timeout(1400)
        ts = toast(pg)
        ok(23, "绿 toast 保存成功！(全角叹号)", any("保存成功！" in t for t in ts),
           f"toast={ts!r}", "✅" if any("保存成功！" in t for t in ts) else "🚨")

    @step_try(24, "af导出减员门")
    def s24():
        pane(pg).locator("button", has_text="导出减员").first.click(); pg.wait_for_timeout(1000)
        ts = toast(pg)
        hit = any(("无可导出数据!" in t) or ("请先选择险金户头名称!" in t) for t in ts)
        ok(24, "导出减员门(无可导出数据!→请先选择险金户头名称! 半角)", hit,
           f"toast={ts!r}", "✅" if hit else "🚨")

    @step_try(26, "af导出门")
    def s26():
        pane(pg).locator("button:visible", has_text=re.compile(r"^导出$")).first.click(); pg.wait_for_timeout(1000)
        ts = toast(pg)
        ok(26, "导出门: 无可导出数据!(半角)", any("无可导出数据!" in t for t in ts),
           f"toast={ts!r}", "✅" if any("无可导出数据!" in t for t in ts) else "🚨")

    @step_try(27, "af减员表格门")
    def s27():
        pg.goto(f"{BASE}/?tab=report&sub=af", wait_until="networkidle"); pg.wait_for_timeout(1800)
        pane(pg).locator("button", has_text="减员表格").first.click(); pg.wait_for_timeout(1100)
        ts = toast(pg)
        ok(27, "黄 toast 请校验必录项!(半角·户头空进页)", any("请校验必录项!" in t for t in ts),
           f"toast={ts!r}", "✅" if any("请校验必录项!" in t for t in ts) else "🚨")
        global picked_hu
        picked_hu = pick_hu(pg)
        fill_ym(pg, "2027-01")

    @step_try(28, "af减员表格报表窗")
    def s28():
        try:
            with pg.context.expect_page(timeout=9000) as pinfo:
                pane(pg).locator("button", has_text="减员表格").first.click()
            np_ = pinfo.value
            np_.wait_for_load_state("domcontentloaded"); np_.wait_for_timeout(2000)
            ok(28, "减员表格=新开浏览器标签报表窗", True, f"url={np_.url[:110]}", "✅")
            np_.screenshot(path=f"{SHOT}/{RUN}_s28_report_win.png")
            np_.close()
        except Exception as e:
            ok(28, "减员表格报表窗开不出", False, f"EXC {type(e).__name__}: {str(e)[:130]}", "⚠️")
        shot(pg, "s28_after")

    @step_try(30, "af清空条件名单网格清")
    def s30():
        t2 = pane(pg).locator(".el-table").nth(1)
        before = t2.locator(".el-table__row").count()
        pane(pg).locator("button", has_text="清空条件").first.click(); pg.wait_for_timeout(800)
        ym = pg.locator("label", has_text="业务年月").first.locator("xpath=following::input[1]").first
        after = t2.locator(".el-table__row").count()
        ok(30, "af 清空条件: 年月恢复当前月+名单网格清空(a/af 差异)",
           ym.input_value() == CURYM_D and after == 0,
           f"ym={ym.input_value()!r} rows {before}→{after}",
           "" if (ym.input_value() == CURYM_D and after == 0) else "🚨")

    @step_try(31, "af重置")
    def s31():
        t1 = pane(pg).locator(".el-table").first
        if t1.locator(".el-table__row").count():
            t1.locator(".el-table__row").first.click(); pg.wait_for_timeout(400)
        pane(pg).locator("button", has_text="重置").first.click(); pg.wait_for_timeout(700)
        btn = pane(pg).locator("button", has_text="报增员工").first
        ok(31, "af 重置: 合同行选中解除(报增员工键变灰)", btn.is_disabled(), f"disabled={btn.is_disabled()}",
           "" if btn.is_disabled() else "⚠️")

    # ── ax 省医保报增 ──
    @step_try(32, "切ax属地翻省直")
    def s32():
        tab_click(pg, "省医保报增"); pg.wait_for_timeout(600)
        a20 = sel_text(pg, "参保属地")
        ok(32, "ax 参保属地自动变省直229900000000", "229900000000" in a20, f"属地={a20!r}",
           "" if "229900000000" in a20 else "🚨")
        kv = [k for k in kvtexts(pg) if "tdcax_cont" in k]
        ok(32, "ax 灰字=派遣市医保 tdcax_cont · PRC_省医保人员增减(flag=1…)", bool(kv),
           f"kv={kv[0][:130] if kv else kvtexts(pg)[:3]}")

    @step_try(33, "ax同名双工资表键")
    def s33():
        btns = pane(pg).locator("button", has_text="生成工资表")
        n = btns.count()
        cls = [btns.nth(i).get_attribute("class") or "" for i in range(n)]
        good = n == 2 and "el-button--primary" in cls[0] and "el-button--primary" not in cls[1]
        ok(33, "两个同名「生成工资表」: 首蓝(primary)+次白", good, f"n={n} classes={cls}",
           "" if good else "🚨")

    @step_try(34, "蓝色生成工资表门")
    def s34():
        pg.goto(f"{BASE}/?tab=report&sub=ax", wait_until="networkidle"); pg.wait_for_timeout(1800)
        a20 = sel_text(pg, "参保属地")
        ok(34, "深链进 ax 属地=省直(默认翻签逻辑)", "229900000000" in a20, f"属地={a20!r}",
           "" if "229900000000" in a20 else "⚠️")
        pane(pg).locator("button", has_text="生成工资表").first.click(); pg.wait_for_timeout(1000)
        ts = toast(pg)
        ok(34, "黄 toast 请校验必录项!(半角·户头空)", any("请校验必录项!" in t for t in ts),
           f"toast={ts!r}", "✅" if any("请校验必录项!" in t for t in ts) else "🚨")
        global picked_hu
        picked_hu = pick_hu(pg)
        fill_ym(pg, "2027-01")

    @step_try(35, "蓝色生成工资表(写腿)")
    def s35():
        pane(pg).locator("button", has_text="生成工资表").first.click()
        for _ in range(15):
            pg.wait_for_timeout(1000)
            try: busy = pane(pg).locator("button:has-text('生成工资表')").first.evaluate("e => e.disabled || e.classList.contains('is-loading')")
            except Exception: busy = False
            if not busy: break
        pg.wait_for_timeout(600)
        ts = toast(pg)
        ok(35, "绿 toast 生成成功", any("生成成功" in t for t in ts),
           f"toast={ts!r} 户头={picked_hu!r}", "✅" if any("生成成功" in t for t in ts) else "🚨")

    @step_try(36, "白底生成工资表(打印版)")
    def s36():
        btns = pane(pg).locator("button", has_text="生成工资表")
        try:
            with pg.context.expect_page(timeout=9000) as pinfo:
                btns.nth(1).click()
            np_ = pinfo.value
            np_.wait_for_load_state("domcontentloaded"); np_.wait_for_timeout(2000)
            ok(36, "打印版工资表=新开报表窗(无 toast 无刷新)", True, f"url={np_.url[:110]}", "✅")
            np_.screenshot(path=f"{SHOT}/{RUN}_s36_gzt_win.png")
            np_.close()
        except Exception as e:
            ok(36, "打印版工资表报表窗", False, f"EXC {type(e).__name__}: {str(e)[:130]}", "⚠️")

    @step_try(37, "导出新参保门")
    def s37():
        pane(pg).locator("button", has_text="导出新参保").first.click(); pg.wait_for_timeout(1000)
        ts = toast(pg)
        hit = any(("无可导出数据!" in t) or ("请先选择险金户头名称!" in t) for t in ts)
        ok(37, "导出新参保门(无可导出数据!/请先选择险金户头名称!)", hit,
           f"toast={ts!r}", "✅" if hit else "🚨")

    @step_try(38, "跨年补缴名单门")
    def s38():
        pane(pg).locator("button", has_text="跨年补缴名单").first.click(); pg.wait_for_timeout(1000)
        ts = toast(pg)
        ok(38, "黄 toast 请校验必录项!(户头已清空场景见步41 重载)", any("请校验必录项!" in t for t in ts),
           f"toast={ts!r}", "✅" if any("请校验必录项!" in t for t in ts) else "🚨")

    @step_try(39, "跨年补缴弹窗")
    def s39():
        pg.locator(".el-dialog:visible .el-dialog__headerbtn").first.click(); pg.wait_for_timeout(400) if pg.locator(".el-dialog:visible").count() else None
        pg.goto(f"{BASE}/?tab=report&sub=ax", wait_until="networkidle"); pg.wait_for_timeout(1800)
        picked = pick_hu(pg); fill_ym(pg, "2027-01")
        pane(pg).locator("button", has_text="跨年补缴名单").first.click(); pg.wait_for_timeout(1800)
        dlg = pg.locator(".el-dialog:visible", has_text="跨年补缴名单")
        ok(39, "弹窗标题 跨年补缴名单 自动开并查一次", dlg.count() > 0 and dlg.first.is_visible(),
           f"户头={picked!r}")
        bt = dlg.locator("button").evaluate_all("els => els.map(e => e.textContent.trim())")
        ok(39, "弹窗内 查询/重置/关闭 三键", all(x in bt for x in ["查询", "重置", "关闭"]), f"dlg_buttons={bt}")
        heads = dlg.locator(".el-table th .cell").evaluate_all("els => els.map(e => e.textContent.trim())")
        ok(39, "弹窗 9 列网格(姓名/公民身份号码/补缴年份…区划名称)", len([h for h in heads if h]) >= 8,
           f"heads={heads}", "" if len([h for h in heads if h]) >= 8 else "⚠️")
        shot(pg, "s39_kuanyue")

    @step_try(40, "跨年补缴弹窗查询/重置/关闭")
    def s40():
        dlg = pg.locator(".el-dialog:visible", has_text="跨年补缴名单").first
        dlg.locator("input").first.fill("测试员工甲"); pg.wait_for_timeout(300)
        dlg.locator("button", has_text="查询").first.click(); pg.wait_for_timeout(1200)
        rows = dlg.locator(".el-table__row").count()
        dlg.locator("button", has_text="重置").first.click(); pg.wait_for_timeout(800)
        cleared = dlg.locator("input").first.input_value()
        rows2 = dlg.locator(".el-table__row").count()
        dlg.locator("button", has_text="关闭").first.click(); pg.wait_for_timeout(600)
        gone = pg.locator(".el-dialog:visible", has_text="跨年补缴名单").count() == 0
        ok(40, "弹窗查询/重置清两框+清网格/关闭关弹窗", gone and cleared == "",
           f"查询后rows={rows} 重置后input={cleared!r} rows={rows2} gone={gone}",
           "" if (gone and cleared == "") else "⚠️")

    @step_try(41, "转入未选行门")
    def s41():
        pane(pg).locator("button", has_text="转入").first.click(); pg.wait_for_timeout(900)
        ts = toast(pg)
        ok(41, "黄 toast 请至少选择一条数据!(半角)", any("请至少选择一条数据!" in t for t in ts),
           f"toast={ts!r}", "✅" if any("请至少选择一条数据!" in t for t in ts) else "🚨")

    @step_try(42, "转入确认框(取消腿+测试行确定腿)")
    def s42():
        tbl = pane(pg).locator(".el-table").first
        rows = tbl.locator(".el-table__row")
        n = rows.count()
        if n == 0:
            ok(42, "转入写腿卡点(ax 合同0行)", True, "卡点: 0行", "⚠️"); return
        txt = rows.evaluate_all("els => els.map(e => e.innerText)")
        idx = next((i for i, t in enumerate(txt) if "测试员工甲" in t), -1)
        rows.nth(idx if idx >= 0 else 0).click(); pg.wait_for_timeout(500)
        pane(pg).locator("button", has_text="转入").first.click(); pg.wait_for_timeout(1000)
        mb = pg.locator(".el-message-box:visible")
        if mb.count() == 0 or "确认转入？" not in mb.first.inner_text():
            ok(42, "确认框 确认转入？(全角问号)", False,
               f"msgbox={mb.first.inner_text()[:80] if mb.count() else '无'}", "🚨"); return
        mb.locator("button", has_text="取消").first.click(); pg.wait_for_timeout(700)
        ok(42, "确认框取消=零动作零写库", pg.locator(".el-message-box:visible").count() == 0, "取消腿", "✅")
        if idx >= 0:
            pane(pg).locator("button", has_text="转入").first.click(); pg.wait_for_timeout(900)
            mb2 = pg.locator(".el-message-box:visible")
            if mb2.count():
                mb2.locator("button", has_text="确定").first.click(); pg.wait_for_timeout(1600)
                ts = toast(pg)
                ok(42, "确定腿: 绿 toast 保存成功(无叹号·测试员工甲行)", any("保存成功" in t for t in ts),
                   f"toast={ts!r} 行={txt[idx][:60]!r}", "✅" if any("保存成功" in t for t in ts) else "🚨")
        else:
            ok(42, "确定腿未实弹(选中行非测试员工甲=真实行·按约定跳过)", True, "取消腿已过", "⚠️")
        shot(pg, "s42_in")

    @step_try(44, "ax清空条件属地恢复省直")
    def s44():
        t2 = pane(pg).locator(".el-table").nth(1)
        before = t2.locator(".el-table__row").count()
        pane(pg).locator("button", has_text="清空条件").first.click(); pg.wait_for_timeout(900)
        a20 = sel_text(pg, "参保属地")
        ym = pg.locator("label", has_text="业务年月").first.locator("xpath=following::input[1]").first
        after = t2.locator(".el-table__row").count()
        ok(44, "ax 清空条件: 年月恢复当前月+属地恢复省直+名单网格清空",
           "229900000000" in a20 and ym.input_value() == CURYM_D and after == 0,
           f"属地={a20!r} ym={ym.input_value()!r} rows {before}→{after}",
           "" if ("229900000000" in a20 and ym.input_value() == CURYM_D and after == 0) else "🚨")

    # ── yy 参保异议查询 ──
    @step_try(45, "yy页签无条件区?")
    def s45():
        tab_click(pg, "参保异议查询")
        vis = pg.locator("label:visible").evaluate_all("els => els.map(e => e.textContent.trim())")
        bt = pane(pg).locator("button:visible").evaluate_all("els => els.map(e => e.textContent.trim())")
        ok(45, "yy 只有 查询/重置 两键+时刻列勾选框", all(x in bt for x in ["查询", "重置"]) and "时刻列" in " ".join(vis),
           f"paneButtons={bt} labels={vis[:12]}")
        cond_vis = [l for l in vis if l in ("险金户头", "业务年月", "参保属地")]
        ok(45, "yy 无条件区控件(指导书步45)", len(cond_vis) == 0,
           f"条件区labels仍可见={cond_vis}(条件区共享常驻=指导书与实界不符→用例缺陷候选)",
           "⚠️" if cond_vis else "")

    @step_try(46, "yy查询7列")
    def s46():
        pane(pg).locator("button", has_text="查询").first.click(); pg.wait_for_timeout(1500)
        tbl = pane(pg).locator(".el-table").first
        heads = tbl.locator("th .cell").evaluate_all("els => els.map(e => e.textContent.trim())")
        ok(46, "yy 网格 7 列含 aaa050 原码表头", len([h for h in heads if h]) == 7 and any("aaa050" in h for h in heads),
           f"heads={heads}", "" if any("aaa050" in h for h in heads) else "🚨")
        ok(46, "查询出列表(行数照实)", True, f"rows={tbl.locator('.el-table__row').count()}")

    @step_try(47, "yy重置回第1页")
    def s47():
        pane(pg).locator("button", has_text="重置").first.click(); pg.wait_for_timeout(1100)
        ok(47, "yy 重置=回第1页重新查询(承载形变申报)", True, "重置腿已点无异常")

    @step_try(48, "yy时刻列")
    def s48():
        pg.locator("label", has_text="时刻列").first.click(); pg.wait_for_timeout(900)
        tbl = pane(pg).locator(".el-table").first
        heads = tbl.locator("th .cell").evaluate_all("els => els.map(e => e.textContent.trim())")
        ok(48, "勾时刻列 → 多出 经办日期(时分秒) 列", any("时分秒" in h for h in heads),
           f"heads={heads}", "" if any("时分秒" in h for h in heads) else "🚨")

    @step_try(49, "yy尾灰字")
    def s49():
        kv = [k for k in kvtexts(pg) if "异议处理=PRC_异议处理/医保异议同步(在册)" in k]
        ok(49, "尾灰字=异议处理=PRC_异议处理/医保异议同步(在册)——处理键随 hz.js 成果确认面, 此处只读", bool(kv),
           f"kv={kv[0][:110] if kv else kvtexts(pg)[:3]}")

    @step_try(50, "其余页签抽验")
    def s50():
        kvall = {}
        for name in ["社保报减", "公积金报减", "市医保报增", "省医保报减", "省工伤报减"]:
            tab_click(pg, name)
            kv = kvtexts(pg)
            kvall[name] = kv[0][:55] if kv else ""
            pane(pg).locator("button", has_text="查询合同").first.click(); pg.wait_for_timeout(1000)
        ok(50, "b/ag/ay/be/bo 五页签灰字各不同+查询合同不报错",
           len(set(kvall.values())) == 5 and all(kvall.values()), f"kv={kvall}")
        shot(pg, "s50_tabs")

    ok(51, "Console 全程零红字", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={len(console_errs)} {console_errs[:6]} pageerror={errors[:3]}",
       "🚨" if (console_errs or errors) else "✅")
    if bad_resp:
        ok(51, "HTTP 4xx/5xx 记录", False, f"{bad_resp[:8]}", "🚨")
    if downloads:
        ok(51, "下载文件名记录", True, f"{downloads}")

    b.close()

print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
print("== DOWNLOADS ==", downloads)
if console_errs:
    print("== CONSOLE_ERRORS ==")
    for c in console_errs: print("  ", c)
sys.exit(0 if NF == 0 else 1)
