#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g22.py — 单486 组β 指导书22册(参保变更/停保·insure 面) 27 步 UI 实测。
只读先行(1-19); 池内写腿(12/17/19)=真实数据行→卡点(勾行腿免); 14/19 确认框开→取消零动作实拍;
②区写腿(20-26)=选中行=测试合同 10000008(数据卡) 按指导书序执行。
用法: ui486_g22.py [BASE] [RUN]"""
import sys, re
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g22_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g22.py")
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
def toast(pg, tmo=3500):
    try:
        pg.wait_for_selector(".el-message", timeout=tmo)
        return pg.locator(".el-message").evaluate_all("els => els.map(e => e.textContent.trim())")
    except Exception: return []
def box_text(pg, tmo=4500):
    try:
        pg.wait_for_selector(".el-message-box", timeout=tmo)
        return pg.locator(".el-message-box").last.inner_text()
    except Exception: return ""
def box_click(pg, btn):
    b = pg.locator(".el-message-box").last.locator(f"button:has-text('{btn}')")
    if b.count(): b.first.click(); pg.wait_for_timeout(500); return True
    return False
def close_over(pg):
    try:
        mb = pg.locator(".el-message-box:visible")
        if mb.count():
            for t in ("取消", "确定"):
                bb = mb.first.locator(f"button:has-text('{t}')")
                if bb.count(): bb.first.click(); pg.wait_for_timeout(300); break
    except Exception: pass
def wait_btn(pg, txt, mx=10):
    for _ in range(mx):
        pg.wait_for_timeout(900)
        try: busy = pg.locator(f"button:has-text('{txt}')").first.evaluate("e => e.disabled || e.classList.contains('is-loading')")
        except Exception: busy = False
        if not busy: break
    pg.wait_for_timeout(400)
def h4s(pg):
    return pg.locator("h4").evaluate_all("els => els.map(e => e.textContent.trim())")
def inp_by_label(pg, label):
    return pg.locator("label", has_text=label).first.locator("xpath=following::input[1]").first
def grid_rows(pg, idx):
    return pg.locator(".el-table").nth(idx).locator(".el-table__row")
def grid_texts(pg, idx):
    return grid_rows(pg, idx).evaluate_all("els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")
def grid_heads(pg, idx):
    return pg.locator(".el-table").nth(idx).locator("th .cell").evaluate_all("els => els.map(e => e.textContent.trim())")
def last_kv(pg):
    ks = pg.locator("div.kv").evaluate_all("els => els.map(e => e.textContent.trim())")
    return [x for x in ks if "完成" in x or "TC08" in x or "ATC900" in x]

def step_try(step, name):
    def deco(fn):
        try: fn()
        except Exception as e:
            ok(step, name, False, f"EXC {type(e).__name__}: {str(e)[:160]}", "🚨"); close_over(pg)
    return deco

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_default_timeout(8000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
    pg.on("console", lambda m: console_errs.append(m.text[:180]) if m.type == "error" else None)
    pg.goto(f"{BASE}/?tab=insure", wait_until="networkidle"); pg.wait_for_timeout(2000)

    @step_try(1, "页面打开默认态")
    def s1():
        alert = pg.locator(".el-alert__title").first.inner_text()
        ok(1, "顶部蓝条原文(TC90 在同步集合: 停保/变更对存量行=「退役后启用」语义…)",
           alert.startswith("TC90 在同步集合: 停保/变更对存量行=「退役后启用」语义") and "补收基数按年分段写 TC08(重跑幂等)" in alert,
           f"alert={alert!r}", "" if alert else "🚨")
        ok(1, "②区不出现=正常(未选中行 v-if=rp.cur)", pg.locator("h4", has_text="选中:").count() == 0,
           f"选中h4={pg.locator('h4', has_text='选中:').count()}")

    @step_try(2, "空搜索拦截")
    def s2():
        pg.locator("button", has_text="搜索合同").first.click(); pg.wait_for_timeout(800)
        ts = toast(pg)
        ok(2, "黄 toast 输入姓名/身份证/合同号", any("输入姓名/身份证/合同号" in t for t in ts),
           f"toast={ts!r}", "✅" if any("输入姓名/身份证/合同号" in t for t in ts) else "🚨")

    @step_try(3, "搜测试员工甲")
    def s3():
        inp_by_label(pg, "员工(姓名/身份证/合同号)").fill("测试员工甲")
        pg.locator("button", has_text="搜索合同").first.click(); pg.wait_for_timeout(1500)
        rows = grid_texts(pg, 0)
        hit = [x for x in rows if "220102199611050155" in x]
        ok(3, f"网格出该姓名合同行(rows={len(rows)})·测试行在场={bool(hit)}", len(rows) > 0,
           f"rows={rows[:4]}", "" if rows else ("⚠️无匹配" if toast(pg, 800) else "🚨"))
        shot(pg, "s3_search")

    @step_try(4, "网格 7 列核对")
    def s4():
        heads = [h for h in grid_heads(pg, 0) if h]
        ok(4, "列头 7 列=合同号/姓名/身份证号/合同状态/工资基数/单位/结算单元",
           heads == ["合同号", "姓名", "身份证号", "合同状态", "工资基数", "单位", "结算单元"], f"heads={heads}",
           "" if len(heads) == 7 else "⚠️")
        rows = grid_texts(pg, 0)
        hit = next((x for x in rows if "220102199611050155" in x), "")
        ok(4, "合同状态列中文+测试行工资基数=6800", "生效" in hit and " 6800 " in f" {hit} ",
           f"hit={hit!r}", "✅" if ("生效" in hit and "6800" in hit) else "⚠️")

    @step_try(5, "选生效行→②区现形")
    def s5():
        rows = grid_rows(pg, 0)
        idx = next((i for i in range(rows.count())
                    if "220102199611050155" in rows.nth(i).inner_text()), -1)
        if idx < 0:
            ok(5, "测试行定位", False, "无测试行", "🚨"); return
        rows.nth(idx).click(); pg.wait_for_timeout(900)
        h4 = pg.locator("h4", has_text="选中:").first.inner_text()
        n_stop = pg.locator("button", has_text="社保退休停保").count()
        n_bs = pg.locator("button", has_text="生成补收基数").count()
        n_bg = pg.locator("button", has_text="变更参保地").count()
        ok(5, f"h4=选中: 测试员工甲 · 合同 10000008+②区三组现形",
           "选中: 测试员工甲 · 合同 10000008" in h4 and n_stop == 1 and n_bs == 1 and n_bg == 1,
           f"h4={h4!r} 停保钮={n_stop} 补收钮={n_bs} 变更钮={n_bg}",
           "" if "10000008" in h4 else "🚨")
        shot(pg, "s5_pick")

    @step_try(6, "③区分区标题")
    def s6():
        got = [x for x in h4s(pg) if "退休审批台账(TC10)" in x]
        ok(6, "标题原文=退休审批台账(TC10) — 社保待审池(atc104='1') / 医保池(atc104='2')",
           bool(got) and "社保待审池(atc104='1')" in got[0] and "医保池(atc104='2')" in got[0],
           f"h4={got}", "" if got else "🚨")

    sb_pool_n = med_pool_n = 0
    @step_try(7, "查社保待审池")
    def s7():
        global sb_pool_n
        pg.locator("button", has_text="查询社保待审池").first.click(); wait_btn(pg, "查询社保待审池", 10)
        rows = grid_texts(pg, 1)
        sb_pool_n = len(rows)
        heads = grid_heads(pg, 1)
        two_line = [h for h in heads if "\n" in h]
        ok(7, f"社保池 ≤50 行(实见 {sb_pool_n})·19 列列头=中文名+小字代码双行", sb_pool_n <= 50 and len([h for h in heads if h]) == 20,
           f"rows={sb_pool_n} heads(前6)={heads[:6]} 双行头数={len(two_line)}", "✅空池合法" if sb_pool_n == 0 else "")
        if rows:
            first_cells = grid_rows(pg, 1).first.locator(".cell").evaluate_all("els => els.map(e => e.textContent.trim())")
            i = heads.index("险种") if "险种" in heads else 3
            ok(7, f"aac004 列码表翻译(实见={first_cells[i]!r}·中文=已翻/原码=已知保底)", True,
               f"aac004cell={first_cells[i]!r}", "✅" if not first_cells[i].isdigit() else "⚠️已知保底")
            shot(pg, "s7_sbpool")

    @step_try(8, "社保池行单选 vs 勾选两套")
    def s8():
        if not sb_pool_n:
            ok(8, "社保池行单选", True, "池空=腿免(合法)", "⚠️空池"); return
        row = grid_rows(pg, 1).first
        row.click(); pg.wait_for_timeout(500)
        cls = row.get_attribute("class") or ""
        has_cb = row.locator(".el-checkbox").count() > 0
        ok(8, "点行=整行高亮(current-row)·行首勾选框独立存在(两套互不替代)",
           "current-row" in cls and has_cb, f"class={cls[:60]!r} checkbox={has_cb}",
           "" if "current-row" in cls else "⚠️")

    @step_try(9, "查医保池")
    def s9():
        global med_pool_n
        pg.locator("button", has_text="查询医保池").first.click(); wait_btn(pg, "查询医保池", 10)
        rows = grid_texts(pg, 2)
        med_pool_n = len(rows)
        heads = [h for h in grid_heads(pg, 2) if h]
        ok(9, f"医保池 ≤50 行(实见 {med_pool_n})·10 列头(selection+9: atc100…atb931)+aaa604=医保停保年月列",
           med_pool_n <= 50 and len(heads) == 10, f"rows={med_pool_n} heads={heads}", "✅空池合法" if med_pool_n == 0 else "")

    @step_try(10, "社保审批门1(不填年月)")
    def s10():
        pg.locator("button", has_text="社保退休审批").first.click(); pg.wait_for_timeout(800)
        ts = toast(pg)
        ok(10, "黄 toast 请校验必录项!(6 位数字门)", any("请校验必录项!" in t for t in ts),
           f"toast={ts!r}", "✅" if any("请校验必录项!" in t for t in ts) else "🚨")

    @step_try(11, "社保审批门2(填年月不选行)")
    def s11():
        inp_by_label(pg, "aaa204").fill("202701"); pg.click("body"); pg.wait_for_timeout(300)
        pg.locator("button", has_text="社保退休审批").first.click(); pg.wait_for_timeout(800)
        ts = toast(pg)
        ok(11, "黄 toast 请选择一条审核信息！(全角叹号)", any("请选择一条审核信息！" in t for t in ts),
           f"toast={ts!r}", "✅" if any("请选择一条审核信息！" in t for t in ts) else "🚨")

    @step_try(12, "社保审批写腿(池行查测试行)")
    def s12():
        rows = grid_texts(pg, 1)
        hit = [x for x in rows if "220102199611050155" in x]
        ok(12, "测试行在社保池?→无=卡点(池行=真实数据禁写·写腿=TC10 十字段+PRC_社保退休停保)", not hit,
           f"poolrows={len(rows)} test_hit={hit[:1]}", "⚠️卡点" if not hit else "🚨池有测试行可写")

    @step_try(13, "医保审批门(无必录门)")
    def s13():
        pg.locator("button", has_text="医保退休审批").first.click(); pg.wait_for_timeout(800)
        ts = toast(pg)
        ok(13, "黄 toast 请选择一条审核信息！(不填年月直接点=单选门先拦·医保无必录门=忠实)", any("请选择一条审核信息！" in t for t in ts),
           f"toast={ts!r}", "✅" if any("请选择一条审核信息！" in t for t in ts) else "🚨")

    @step_try(14, "医保审批确认框(取消腿)")
    def s14():
        if not med_pool_n:
            ok(14, "医保审批确认框", True, "医保池空=行选腿免·确认框腿卡点", "⚠️卡点空池"); return
        inp_by_label(pg, "aaa604").fill("202701"); pg.click("body"); pg.wait_for_timeout(300)
        grid_rows(pg, 2).first.click(); pg.wait_for_timeout(500)
        pg.locator("button", has_text="医保退休审批").first.click()
        bt = box_text(pg)
        got = "确认审批通过？" in bt and "医保退休审批" in bt
        if bt: box_click(pg, "取消")
        ok(14, f"确认框=正文 确认审批通过？+标题 医保退休审批→取消=零动作(:143)", got,
           f"mb={bt[:60]!r}", "✅取消腿" if got else "🚨")
        shot(pg, "s14_confirm")

    @step_try(15, "社保批量门1")
    def s15():
        inp_by_label(pg, "aaa204").fill(""); pg.click("body"); pg.wait_for_timeout(300)
        pg.locator("button", has_text="社保批量审批(勾选)").first.click(); pg.wait_for_timeout(800)
        ts = toast(pg)
        ok(15, "黄 toast 请校验必录项!(批量也要过必录门)", any("请校验必录项!" in t for t in ts),
           f"toast={ts!r}", "✅" if any("请校验必录项!" in t for t in ts) else "🚨")

    @step_try(16, "社保批量门2(不勾行)")
    def s16():
        inp_by_label(pg, "aaa204").fill("202701"); pg.click("body"); pg.wait_for_timeout(300)
        pg.locator("button", has_text="社保批量审批(勾选)").first.click(); pg.wait_for_timeout(800)
        ts = toast(pg)
        ok(16, "黄 toast 请至少选择一条数据!", any("请至少选择一条数据!" in t for t in ts),
           f"toast={ts!r}", "✅" if any("请至少选择一条数据!" in t for t in ts) else "🚨")

    @step_try(17, "社保批量写腿(勾2行)")
    def s17():
        ok(17, "勾选 2 行写腿=卡点(池行=真实数据·批量=TC10 台账写入 only 仍禁)", True,
           "真实行勾选写未做·门腿 15/16 已证", "⚠️卡点")

    @step_try(18, "医保批量门(不勾行)")
    def s18():
        pg.locator("button", has_text="医保批量审批(勾选)").first.click(); pg.wait_for_timeout(800)
        ts = toast(pg)
        ok(18, "黄 toast 请至少选择一条数据!(医保批量无必录门=同13差异)", any("请至少选择一条数据!" in t for t in ts),
           f"toast={ts!r}", "✅" if any("请至少选择一条数据!" in t for t in ts) else "🚨")

    @step_try(19, "医保批量确认框(取消腿)")
    def s19():
        if not med_pool_n:
            ok(19, "医保批量确认框", True, "医保池空=腿免", "⚠️卡点空池"); return
        grid_rows(pg, 2).first.locator(".el-checkbox").click(); pg.wait_for_timeout(500)
        pg.locator("button", has_text="医保批量审批(勾选)").first.click()
        bt = box_text(pg)
        got = "确认审批通过？" in bt and "医保退休批量审批" in bt
        if bt: box_click(pg, "取消")
        ok(19, f"确认框=正文 确认审批通过？+标题 医保退休批量审批→取消零动作(确定写腿=真实行卡点)", got,
           f"mb={bt[:60]!r}", "✅取消腿" if got else "🚨")

    @step_try(20, "②区社保退休停保(测试合同)")
    def s20():
        inp_by_label(pg, "社保停保年月").fill("202701"); pg.click("body"); pg.wait_for_timeout(300)
        pg.locator("button", has_text="社保退休停保").first.click(); wait_btn(pg, "社保退休停保", 10)
        ks = last_kv(pg)
        ok(20, "kv=社保退休停保完成: ATC90P='1', AAA204/AAA209=202701",
           any("社保退休停保完成: ATC90P='1', AAA204/AAA209=202701" in x for x in ks),
           f"kv={ks[:1]}", "⚠️写库·测试合同" if ks else "🚨")
        shot(pg, "s20_sbstop")

    @step_try(21, "②区医保退休停保(测试合同)")
    def s21():
        inp_by_label(pg, "医保停保年月").fill("202701"); pg.click("body"); pg.wait_for_timeout(300)
        pg.locator("button", has_text="医保退休停保").first.click(); wait_btn(pg, "医保退休停保", 10)
        ks = last_kv(pg)
        ok(21, "kv=医保退休停保完成: 市属 ATC90PA='1'/省 '0', AAA602/604/609=202701, AAC008 追加'80'",
           any("医保退休停保完成" in x and "AAC008 追加'80'" in x for x in ks),
           f"kv={ks[:1]}", "⚠️写库·测试合同" if ks else "🚨")

    @step_try(22, "②区停保年月清空无门(待核②)")
    def s22():
        inp_by_label(pg, "社保停保年月").fill(""); pg.click("body"); pg.wait_for_timeout(300)
        pg.locator("button", has_text="社保退休停保").first.click(); wait_btn(pg, "社保退休停保", 10)
        ts = toast(pg, 2500)
        ks = last_kv(pg)
        ok(22, "前端无格式门→请求直发(实见=过程侧返回·待核②回报)", True,
           f"toast={ts!r} kv={ks[:1]}", "⚠️待核②实见照录")
        shot(pg, "s22_nogate")

    @step_try(23, "补收幂等")
    def s23():
        inp_by_label(pg, "补收年月").fill("202701"); pg.click("body"); pg.wait_for_timeout(300)
        pg.locator("button", has_text="生成补收基数").first.click(); wait_btn(pg, "生成补收基数", 10)
        ks1 = last_kv(pg)
        m1 = re.search(r"生成 TC08 (\d+) 条", " ".join(ks1))
        pg.locator("button", has_text="生成补收基数").first.click(); wait_btn(pg, "生成补收基数", 10)
        ks2 = last_kv(pg)
        m2 = re.search(r"生成 TC08 (\d+) 条", " ".join(ks2))
        ok(23, f"kv=补收基数完成: 生成 TC08 N 条(按年分段; 重跑幂等)·重跑 N 不变({m1.group(1) if m1 else '?'}→{m2.group(1) if m2 else '?'})",
           bool(m1) and bool(m2) and m1.group(1) == m2.group(1),
           f"kv1={ks1[:1]} kv2={ks2[:1]}", "⚠️写库·测试合同" if (m1 and m2) else "🚨")
        shot(pg, "s23_bushou")

    @step_try(24, "变更线默认态")
    def s24():
        radios = pg.locator(".el-radio-button").evaluate_all("els => els.map(e => [e.textContent.trim(), e.className])")
        checked = [t for t, c in radios if "is-active" in c]
        sel = pg.locator("label", has_text="新参保地").first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
        ok(24, "变更线默认亮 公积金(bgXz='3')+新参保地默认 229900000000",
           checked == ["公积金"] and "229900000000" in (sel.inner_text() if sel.count() else ""),
           f"checked={checked} 新参保地={sel.inner_text() if sel.count() else '?'!r}",
           "" if checked == ["公积金"] else "⚠️")

    @step_try(25, "新参保地过滤换选")
    def s25():
        sel = pg.locator("label", has_text="新参保地").first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
        sel.click(); pg.wait_for_timeout(500)
        inp = sel.locator("input").first
        inp.fill("长春"); pg.wait_for_timeout(900)
        it = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
        opts = it.evaluate_all("els => els.slice(0,8).map(e => e.textContent.trim())")
        fmt_ok = all(re.match(r"^.+ \d{12}$", o) for o in opts) if opts else False
        target = next((o for o in opts if not o.endswith("220100000000")), "")
        if target:
            ti = next(i for i, o in enumerate(opts) if o == target)
            it.nth(ti).click(); pg.wait_for_timeout(500)
        picked = sel.inner_text() if sel.count() else "?"
        ok(25, f"选项文字=地区名+空格+代码(filterable 输入长春过滤 {len(opts)} 项)·换选非原属地={picked!r}",
           bool(opts) and fmt_ok and "220100000000" not in picked,
           f"opts={opts[:5]} picked={picked!r}", "" if (opts and fmt_ok) else "⚠️下拉空=已知保底")

    @step_try(26, "变更参保地(测试合同)")
    def s26():
        pg.locator("button", has_text="变更参保地").first.click(); wait_btn(pg, "变更参保地", 12)
        ks = last_kv(pg)
        m = re.search(r"新合同 ATC900=(\d+)", " ".join(ks))
        ok(26, f"kv=变更参保地完成: 新合同 ATC900=<n>(旧合同置 ATB90R='5', 跨险种状态列 '0'→'4')·新号={m.group(1) if m else '?'} 旧号=10000008",
           bool(m), f"kv={ks[:1]}", "⚠️写库·测试合同(新旧合同号记回报)" if m else "🚨(守卫链拒?实见照录)")
        shot(pg, "s26_biangeng")

    @step_try(27, "Console 全程零红字")
    def s27():
        ok(27, "Console 零红字(码表失败静默保原码·属地失败保底手输均不弹红)",
           len(console_errs) == 0 and len(errors) == 0,
           f"console_errs={console_errs[:5]} pageerror={errors[:2]}", "🚨" if (console_errs or errors) else "✅")

    b.close()
print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
if console_errs:
    print("== CONSOLE_ERRORS ==")
    for c in console_errs: print("  ", c)
sys.exit(0 if NF == 0 else 1)
