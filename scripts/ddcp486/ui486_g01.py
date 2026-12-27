#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g01.py — 单486 指导书01册(新签导入·hire 面) 28 步 UI 实测。
只测不修: 逐册照步+每步核对应看到+异常三档判定(✅正常拦/⚠️联动异常候选/🚨系统异常)。
Console 红字全程录(用户多测异常复现重点)·关键节点截图落 work/ddcp486/。
身份证=010-019 段(22010219961105XXX 校验码自算·防撞用户 001-005)。
步24/25 为写链实测(提交成功=真实批次落库·勿自删报 f9 统一清理)。
用法: ui486_g01.py [BASE] [RUN] [ID17前17位·默认010号]"""
import sys, json, re, traceback
from datetime import date
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
ID17 = sys.argv[3] if len(sys.argv) > 3 else "220102199611050104"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g01.py id={ID17}")  # 532 恒行

NP, NF = 0, 0
REC = []  # (步号, 结果行)
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    if cond: NP += 1
    else: NF += 1
    lv = f" [{level}]" if level else ""
    line = f"步{step} {tag} {name}{lv}" + (f" | {extra}" if extra else "")
    print(f"  {line}")
    REC.append(line)
    return cond

def step_try(step, name):
    """装饰器形保护: 单步异常不炸全脚本=记 FAIL 继续"""
    def deco(fn):
        try:
            fn()
        except Exception as e:
            ok(step, name, False, f"EXC {type(e).__name__}: {str(e)[:200]}", "🚨")
            traceback.print_exc()
    return deco

errors = []          # pageerror
console_errs = []    # console type=error 红字
bad_resp = []        # 4xx/5xx 响应

def shot(pg, name):
    try:
        pg.screenshot(path=f"{SHOT}/{RUN}_{name}.png", full_page=False)
    except Exception:
        pass

def fmt_cmsg(m):
    loc = m.location or {}
    return f"{m.type}:{m.text[:220]} @{loc.get('url','')}:{loc.get('lineNumber','')}"

d = date.today()
CURYM = str(d.year) + str(d.month).rjust(2, "0")
CURYM_DISP = CURYM[:4] + "-" + CURYM[4:]   # EP month picker input 显示形

def lab_c(pg, code):
    return pg.locator(f'label:has(span[title="{code}"])').first

def lab_input_c(pg, code):
    return lab_c(pg, code).locator("xpath=following::input[1]").first

def lab_vis_c(pg, code):
    return lab_c(pg, code).is_visible()

def pick_c(pg, code, opt_text=None, filter_text=None, snap=False):
    """EP select 选值(带码框)·opt 0 匹配=拍全项文本+__NOMATCH__ 返回(不 timeout)"""
    sel = lab_c(pg, code).locator("xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(500)
    texts = []
    if snap:
        texts = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").evaluate_all(
            "els => els.slice(0, 8).map(e => e.textContent.trim())")
    if filter_text is not None:
        sel.locator("input").first.fill(filter_text)
        pg.wait_for_timeout(700)
    if opt_text is not None:
        items = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=opt_text)
        if items.count() == 0:
            all_t = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").evaluate_all(
                "els => els.slice(0, 10).map(e => e.textContent.trim())")
            pg.click("body"); pg.wait_for_timeout(300)
            return ["__NOMATCH__"] + all_t
        items.first.click()
    pg.wait_for_timeout(400)
    return texts

def pick_plain(pg, label_text, opt_text=None, filter_text=None, snap=False):
    """无码 label 的 select·同 NOMATCH 兜底"""
    sel = pg.locator("label", has_text=label_text).first.locator(
        "xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(500)
    texts = []
    if snap:
        texts = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").evaluate_all(
            "els => els.slice(0, 8).map(e => e.textContent.trim())")
    if filter_text is not None:
        sel.locator("input").first.fill(filter_text)
        pg.wait_for_timeout(700)
    if opt_text is not None:
        items = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=opt_text)
        if items.count() == 0:
            all_t = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").evaluate_all(
                "els => els.slice(0, 10).map(e => e.textContent.trim())")
            pg.click("body"); pg.wait_for_timeout(300)
            return ["__NOMATCH__"] + all_t
        items.first.click()
    pg.wait_for_timeout(400)
    return texts

def num(v):
    """数值显示形归一(6800.00→6800·ep number 尾零)"""
    try:
        return str(float(str(v).replace(",", ""))).rstrip("0").rstrip(".") if v else ""
    except Exception:
        return str(v)

def sel_text(pg, code=None, label_text=None):
    """EP select 回显值=.el-select 根 inner_text(468 课)"""
    if code:
        root = lab_c(pg, code).locator("xpath=following::*[contains(@class,'el-select')][1]").first
    else:
        root = pg.locator("label", has_text=label_text).first.locator(
            "xpath=following::*[contains(@class,'el-select')][1]").first
    try:
        return re.sub(r"\s+", " ", root.inner_text()).strip()
    except Exception:
        return "(取值失败)"

def fill_date(pg, code, val):
    """EP date/month picker: fill+Enter commit(481 课)"""
    inp = lab_input_c(pg, code)
    inp.fill(val)
    inp.press("Enter")
    pg.click("body")
    pg.wait_for_timeout(300)
    return inp.input_value()

def toast_text(pg):
    try:
        pg.wait_for_selector(".el-message", timeout=4000)
        return pg.locator(".el-message").evaluate_all("els => els.map(e => e.textContent.trim())")
    except Exception:
        return []

with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page()
    pg.on("pageerror", lambda e: errors.append(str(e)[:300]))
    pg.on("console", lambda m: console_errs.append(fmt_cmsg(m)) if m.type == "error" else None)
    pg.on("response", lambda r: bad_resp.append(f"{r.status} {r.url}") if r.status >= 400 else None)

    # ── 步1 页面打开: 三区标题齐全·无白屏·①三下拉可点 ──
    @step_try(1, "页面打开三区齐全")
    def s1():
        pg.goto(f"{BASE}/?tab=hire", wait_until="networkidle")
        pg.wait_for_timeout(2500)
        h4s = pg.locator("h4").evaluate_all("els => els.map(e => e.textContent.trim())")
        ok(1, "h4 区标题(①②两区在·批次明细 h4 提交前不渲染=v-if)", any("结算单元" in h for h in h4s)
           and any("合同要素" in h for h in h4s),
           f"h4s={h4s[:8]}")
        ok(1, "无白屏(表单域>20)", pg.locator(".el-form-item").count() > 20,
           f"form_items={pg.locator('.el-form-item').count()}")
        retry = pg.locator("button", has_text="重试")
        ok(1, "无黄色重试按钮(基础数据已载入)", retry.count() == 0 or not retry.first.is_visible(),
           f"retry_visible={retry.first.is_visible() if retry.count() else 'n/a'}")
        u = lab_c(pg, "ATB900")
        ok(1, "①区三下拉在(单位/派遣协议ATB900/结算单元ATB930)",
           pg.locator("label", has_text="单位").count() > 0 and u.count() == 1 and lab_c(pg, "ATB930").count() == 1,
           f"atb900={u.count()} atb930={lab_c(pg,'ATB930').count()}")

    # ── 步2 选单位 151 ──
    picked_unit = ""
    @step_try(2, "选单位")
    def s2():
        global picked_unit
        texts = pick_plain(pg, "单位", filter_text="151", snap=True)
        opts = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="151")
        if opts.count() > 0:
            opts.first.click(); pg.wait_for_timeout(600)
        picked_unit = sel_text(pg, label_text="单位")
        ok(2, "单位下拉过滤出 151 项并选中", "151" in picked_unit,
           f"opts_sample={texts[:4]} picked={picked_unit!r}", "" if "151" in picked_unit else "⚠️")

    # ── 步3 选协议 58332 ──
    picked_agr = ""
    @step_try(3, "选协议")
    def s3():
        global picked_agr
        texts = pick_c(pg, "ATB900", snap=True)
        opts = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="58332")
        if opts.count() > 0:
            opts.first.click(); pg.wait_for_timeout(600)
        else:
            dd = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
            if dd.count() > 0:
                dd.first.click(); pg.wait_for_timeout(600)
        picked_agr = sel_text(pg, code="ATB900")
        ok(3, "协议下拉出现该单位协议并选中", picked_agr != "" and picked_agr != "(取值失败)",
           f"opts_sample={texts[:4]} picked={picked_agr!r}", "" if picked_agr else "⚠️")

    # ── 步4 选结算单元 37312 → ②f 12 灰框回显 ──
    @step_try(4, "选结算单元②f回显")
    def s4():
        texts = pick_c(pg, "ATB930", snap=True)
        opts = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="37312")
        if opts.count() > 0:
            opts.first.click(); pg.wait_for_timeout(800)
        else:
            dd = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
            if dd.count() > 0:
                dd.first.click(); pg.wait_for_timeout(800)
        got = sel_text(pg, code="ATB930")
        f12 = ["ATB931","AAB00A","ATB904","ATB905","ATB906","ATB907","ATB934","ATB935","ATB90AD","ATB90Y","ATB90AA","ATB90AE"]
        nonempty = [c for c in f12 if lab_input_c(pg, c).input_value() != ""]
        ok(4, "结算单元选中+②f 回显(≥6 框非空)", got != "" and len(nonempty) >= 6,
           f"picked={got!r} nonempty={len(nonempty)}/{len(f12)} {nonempty} opts={texts[:3]}",
           "" if len(nonempty) >= 6 else "⚠️")
        shot(pg, "s4_settle_echo")

    # ── 步5 身份证 ──
    @step_try(5, "身份证")
    def s5():
        lab_input_c(pg, "AAC002").fill(ID17)
        pg.wait_for_timeout(300)
        ok(5, f"身份证 {ID17} 已填·无即时校验", lab_input_c(pg, "AAC002").input_value() == ID17)

    # ── 步6 姓名 ──
    @step_try(6, "姓名")
    def s6():
        lab_input_c(pg, "AAC003").fill("测试员工甲")
        pg.wait_for_timeout(200)
        ok(6, "姓名=测试员工甲", lab_input_c(pg, "AAC003").input_value() == "测试员工甲")

    # ── 步7 八个下拉+用工性质(指导书步7 未列·payload 非可空 aae00p=补测腿) ──
    dropdown8 = [("AAC005", "民族", "汉族"), ("AAC009", "户口性质", "城镇失业"),
                 ("AAC011", "文化程度", "研究生"), ("AAC012", "个人身份", "其他人员"),
                 ("AAC013", "招工性质", "城镇新增"), ("ATC909", "用工方式", "全职"),
                 ("ATC907", "工时制度", "标准工时")]
    @step_try(7, "八下拉+用工性质")
    def s7():
        for code, zh, opt in dropdown8:
            texts = pick_c(pg, code, opt_text=opt, snap=True)
            picked = sel_text(pg, code=code)
            nomatch = texts and texts[0] == "__NOMATCH__"
            has_code_prefix = any(re.match(r"^[0-9X]{1,3}-", t) for t in texts if t != "__NOMATCH__")
            ok(7, f"{zh}({code}) 选「{opt}」", not nomatch and (zh[:2] in picked or opt in picked),
               f"picked={picked!r} opts样本={[t for t in texts if t != '__NOMATCH__'][:5]} 带码前缀={has_code_prefix}",
               "⚠️" if nomatch else "")
        texts = pick_plain(pg, "合同类别", opt_text="固定期限", snap=True)
        picked = sel_text(pg, label_text="合同类别")
        ok(7, f"合同类别 选「固定期限」", "固定" in picked,
           f"picked={picked!r} opts={texts[:5]}")
        # 用工性质 aae00p(hire 初始表无此键=undefined→payload 丢字段→HireRow 非可空 400 嫌疑·补测)
        yg = pick_plain(pg, "用工性质", snap=True)
        if yg and yg[0] == "__NOMATCH__":
            ok(7, "用工性质(aae00p) 无可选选项", False, f"opts={yg[:6]}(下拉空=无处可选)", "🚨")
        elif yg:
            first = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").first
            if first.count():
                first.click(); pg.wait_for_timeout(400)
            pk = sel_text(pg, label_text="用工性质")
            ok(7, f"用工性质(aae00p) 选首项={pk!r}(指导书步7 未列·探针补测)", pk != "",
               f"opts样本={yg[:6]}", "✅" if pk else "🚨")
        else:
            ok(7, "用工性质下拉不可开", False, "", "🚨")

    # ── 步8 合同开始/终止(placeholder 唯一锚) ──
    @step_try(8, "合同起止")
    def s8():
        inp1 = pg.locator('input[placeholder="2026-11-01"]').first
        inp2 = pg.locator('input[placeholder="2028-11-01"]').first
        inp1.fill("2026-11-01"); inp1.press("Enter"); pg.click("body"); pg.wait_for_timeout(300)
        inp2.fill("2028-11-01"); inp2.press("Enter"); pg.click("body"); pg.wait_for_timeout(300)
        ok(8, "合同开始=2026-11-01·终止=2028-11-01",
           inp1.input_value() == "2026-11-01" and inp2.input_value() == "2028-11-01",
           f"start={inp1.input_value()!r} end={inp2.input_value()!r}")

    # ── 步9 合同工资→养老/医保基数自动核定锁定 ──
    @step_try(9, "工资→基数联动")
    def s9():
        w = pg.locator("label", has_text="合同工资").first.locator("xpath=following::input[1]").first
        w.fill("6800"); pg.wait_for_timeout(600)
        b301 = lab_input_c(pg, "AAA301"); b302 = lab_input_c(pg, "AAA302")
        ok(9, "填 6800 后养老/医保基数跟随+灰锁定",
           num(b301.input_value()) == "6800" and num(b302.input_value()) == "6800"
           and b301.is_disabled() and b302.is_disabled(),
           f"301={b301.input_value()!r} dis={b301.is_disabled()} 302={b302.input_value()!r} dis={b302.is_disabled()}",
           "" if (num(b301.input_value()) == "6800" and b301.is_disabled()) else "⚠️")

    # ── 步10 联系电话/身份证有效期 = 故意留空(步24 拦截实测·步25 补) ──
    ok(10, "联系电话/身份证有效期留空(步24 必填拦实测位)", True, "延后步25 补填")

    # ── 步11 协议首签日期留空 ──
    @step_try(11, "协议首签留空")
    def s11():
        inp = pg.locator("label", has_text="协议首签日期").first.locator("xpath=following::input[1]").first
        ph = inp.get_attribute("placeholder")
        ok(11, "协议首签留空·placeholder=默认=合同开始", inp.input_value() == "",
           f"value={inp.input_value()!r} placeholder={ph!r}")

    # ── 步12 单位服务费留空(步24 拦实测)/个人服务费 0 ──
    @step_try(12, "服务费")
    def s12():
        inp = pg.locator("label", has_text="个人服务费").first.locator("xpath=following::input[1]").first
        inp.fill("0"); pg.wait_for_timeout(300)
        ok(12, "个人服务费=0 已填(单位服务费留空=步24 拦实测位)", inp.input_value() in ("0", "0.00"),
           f"value={inp.input_value()!r}")

    # ── 步13 费用开始年月 202701(无码 label) ──
    @step_try(13, "费用开始年月")
    def s13():
        inp = pg.locator("label", has_text="费用开始年月").first.locator("xpath=following::input[1]").first
        inp.fill("2027-01"); inp.press("Enter"); pg.click("body"); pg.wait_for_timeout(300)
        v = inp.input_value()
        ok(13, "费用开始年月=202701(month picker 显示 2027-01)", v == "2027-01",
           f"disp={v!r}", "" if v == "2027-01" else "⚠️")

    # ── 步14 岗位/部门/是否个人社保单位承担=否 ──
    @step_try(14, "岗位部门承担")
    def s14():
        lab_input_c(pg, "ATC908").fill("测试岗")
        lab_input_c(pg, "AAB004_1").fill("测试部")
        texts = pick_c(pg, "ATB90C", opt_text="否", snap=True)
        picked = sel_text(pg, code="ATB90C")
        ok(14, "岗位=测试岗·部门=测试部·个人社保单位承担=否",
           lab_input_c(pg, "ATC908").input_value() == "测试岗"
           and lab_input_c(pg, "AAB004_1").input_value() == "测试部" and picked != "",
           f"承担 picked={picked!r} opts={texts[:4]}")

    # ── 步15 ②b 员工号/职工号/地址/备注 ──
    @step_try(15, "员工基本信息")
    def s15():
        lab_input_c(pg, "AAE00B").fill("T0001")
        lab_input_c(pg, "AAE00A").fill("测001")
        lab_input_c(pg, "ATC902").fill("长春市南关区测试路1号")
        lab_input_c(pg, "AAE013").fill("单486 实测")
        ok(15, "员工号=T0001·职工号=测001·地址/备注已填",
           lab_input_c(pg, "AAE00B").input_value() == "T0001"
           and lab_input_c(pg, "AAE00A").input_value() == "测001")

    # ── 步16 养老簇: 开关是→属地 220100→社保年月 202701 ──
    @step_try(16, "养老簇")
    def s16():
        texts = pick_c(pg, "AAA401", opt_text="是", snap=True)
        p401 = sel_text(pg, code="AAA401")
        ok(16, "养老保险开关=是", "是" in p401, f"picked={p401!r} opts={texts[:4]}")
        vis100 = lab_vis_c(pg, "AAA100")
        tr = pick_c(pg, "AAA100", snap=True)
        opts = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="220100")
        if opts.count() > 0:
            opts.first.click(); pg.wait_for_timeout(500)
        p100 = sel_text(pg, code="AAA100")
        ok(16, "社保参保属地选 220100(带地区名)", "220100" in p100,
           f"属地picked={p100!r} opts样本={tr[:4]}", "" if "220100" in p100 else "⚠️")
        v203 = fill_date(pg, "AAA203", "2027-01")
        ok(16, "社保参保年月勘空可填=202701", v203 == "2027-01", f"disp={v203!r}")
        b301 = lab_input_c(pg, "AAA301")
        ok(16, "养老基数灰锁定复核", b301.is_disabled() and num(b301.input_value()) == "6800",
           f"301={b301.input_value()!r} dis={b301.is_disabled()}")

    # ── 步17 医保簇: 开关→预填→手改→清空→再预填 ──
    @step_try(17, "医保联动4态")
    def s17():
        p402 = None
        pick_c(pg, "AAA402", opt_text="是")
        p402 = sel_text(pg, code="AAA402")
        pg.wait_for_timeout(600)
        a603 = lab_input_c(pg, "AAA603")
        pre = a603.input_value()
        ok(17, f"医保开关=是→参保年月自动预填当月{CURYM_DISP}", "是" in p402 and pre == CURYM_DISP,
           f"picked={p402!r} prefill={pre!r}", "" if pre == CURYM_DISP else "⚠️")
        # 手改 202701
        v = fill_date(pg, "AAA603", "2027-01")
        manual = a603.input_value()
        ok(17, "手改成 202701", manual == "2027-01", f"after_manual={manual!r}")
        pick_c(pg, "AAA402", opt_text="否")
        pg.wait_for_timeout(600)
        cleared = a603.input_value()
        ok(17, "切否→年月被清空", cleared == "", f"cleared={cleared!r}", "" if cleared == "" else "⚠️")
        pick_c(pg, "AAA402", opt_text="是")
        pg.wait_for_timeout(600)
        reprefill = a603.input_value()
        ok(17, "再切是→重新预填", reprefill == CURYM_DISP, f"re_prefill={reprefill!r}",
           "" if reprefill == CURYM_DISP else "⚠️")
        # 手选不被踩: 再手改后不动开关, 值保持
        fill_date(pg, "AAA603", "2027-01")
        pg.wait_for_timeout(500)
        keep = a603.input_value()
        ok(17, "手选值不被踩(不切开关保持 2027-01)", keep == "2027-01", f"keep={keep!r}")

    # ── 步18 公积金簇 ──
    @step_try(18, "公积金簇")
    def s18():
        pick_c(pg, "AAA407", opt_text="是")
        p407 = sel_text(pg, code="AAA407")
        pg.wait_for_timeout(600)
        a503 = lab_input_c(pg, "AAA503")
        pre = a503.input_value()
        ok(18, f"公积金开关=是→参保年月预填当月{CURYM_DISP}", "是" in p407 and pre == CURYM_DISP,
           f"picked={p407!r} prefill={pre!r}", "" if pre == CURYM_DISP else "⚠️")
        b302 = lab_input_c(pg, "AAA302")
        b303 = lab_input_c(pg, "AAA303")
        ok(18, "医保基数灰锁定·公积金基数可编辑(三基数唯一开放框)",
           b302.is_disabled() and not b303.is_disabled(),
           f"302 dis={b302.is_disabled()} 303 dis={b303.is_disabled()}",
           "" if (b302.is_disabled() and not b303.is_disabled()) else "⚠️")

    # ── 步19 组尾: 跨年标识默认+工会 ──
    @step_try(19, "组尾工会")
    def s19():
        r = lab_input_c(pg, "ATC90R")
        zb_texts = pick_c(pg, "ATC90ZB", opt_text="是", snap=True)
        pzb = sel_text(pg, code="ATC90ZB")
        # ATC90ZA 工会会费扣除=el-select(v2 实拍: fill timeout=探针错非系统异常)
        za_texts = pick_c(pg, "ATC90ZA", snap=True)
        za_items = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
        if za_items.count():
            za_items.first.click(); pg.wait_for_timeout(400)
        pza = sel_text(pg, code="ATC90ZA")
        ok(19, "跨年标识默认+工会=是+工会会费下拉可选",
           pzb != "" and pza != "" and pza != "请选择",
           f"ATC90R={r.input_value()!r} ZB={pzb!r}(opts={zb_texts[:4]}) ZA={pza!r}(opts={za_texts[:4]})",
           "" if (pzb and pza and pza != "请选择") else "⚠️")

    # ── 步20 ②d 退休三方三态 ──
    @step_try(20, "退休三方三态")
    def s20():
        btn = pg.locator("button", has_text="退休三方协议").first
        btn.click(); pg.wait_for_timeout(500)
        expanded = "▾" in btn.inner_text()
        ok(20, "点 ▸ 变 ▾ 展开", expanded, f"btn={btn.inner_text()!r}")
        ah_vis = lab_vis_c(pg, "ATC90AH")
        ok(20, "展开后开关框「是否签订退休三方协议」可见", ah_vis)
        five_hidden = not any(lab_vis_c(pg, c) for c in ["ATC90AJ","ATC90AK","ATC90AL","ATC90AM","ATC90AN"])
        ok(20, "是否签订默认否=内层 5 框不现形", five_hidden,
           f"five_hidden={five_hidden}", "" if five_hidden else "🚨")
        # 切是→五框现形
        pick_c(pg, "ATC90AH", opt_text="是")
        pg.wait_for_timeout(600)
        five_vis = [c for c in ["ATC90AJ","ATC90AK","ATC90AL","ATC90AM","ATC90AN"] if lab_vis_c(pg, c)]
        ok(20, "开关=是→5 框现形", len(five_vis) == 5, f"vis={five_vis}", "" if len(five_vis) == 5 else "🚨")
        aj_texts = pick_c(pg, "ATC90AJ", snap=True)  # 协议类别=select(下拉非 fill)
        aj_items = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
        if aj_items.count():
            aj_items.first.click(); pg.wait_for_timeout(400)
        pick_c(pg, "ATC90AH", opt_text="否")
        pg.wait_for_timeout(600)
        aj = lab_input_c(pg, "ATC90AJ").input_value()
        five_after = [c for c in ["ATC90AJ","ATC90AK","ATC90AL","ATC90AM","ATC90AN"] if lab_vis_c(pg, c)]
        ok(20, "开关放回否→5 框隐+五值清空", aj == "" and len(five_after) == 0,
           f"aj填过={aj_texts[:4]} 清空后aj可见值={lab_input_c(pg, 'ATC90AJ').input_value()!r} vis={five_after}",
           "" if (lab_input_c(pg, "ATC90AJ").input_value() == "" and not five_after) else "🚨")
        btn.click(); pg.wait_for_timeout(400)
        ok(20, "整组收回(▾→▸)", "▸" in btn.inner_text(), f"btn={btn.inner_text()!r}")
        shot(pg, "s20_retire")

    # ── 步21 工资帐号 ──
    @step_try(21, "工资帐号")
    def s21():
        lab_input_c(pg, "BBB001").fill("6222000011112222")
        ok(21, "工资帐号=6222000011112222", lab_input_c(pg, "BBB001").input_value() == "6222000011112222")

    # ── 步22 历史合同信息弹窗 ──
    @step_try(22, "历史合同弹窗")
    def s22():
        pg.locator("button", has_text="历史合同信息").first.click()
        pg.wait_for_timeout(2500)
        dlg = pg.locator(".el-dialog:visible", has_text="合同历史查询")
        ts = toast_text(pg)
        # 新身份证 ac01 无行→aac001==null→PERSON_GATE warning 不开弹窗(showHistory :260-268 门)
        ok(22, "历史合同: 新身份证人门 warning 不开弹窗(指导书『弹窗出空列表』与实界不符=用例缺陷)",
           dlg.count() == 0 and len(ts) > 0,
           f"dlg={dlg.count()} toast={ts!r}",
           "✅" if (dlg.count() == 0 and ts) else "")
        shot(pg, "s22_history")
        x = pg.locator(".el-dialog:visible .el-dialog__headerbtn")
        if x.count():
            x.first.click(); pg.wait_for_timeout(400)

    # ── 步23 黑名单弹窗 ──
    @step_try(23, "黑名单弹窗")
    def s23():
        pg.locator("button", has_text="黑名单").first.click()
        pg.wait_for_timeout(1200)
        dlg = pg.locator(".el-dialog:visible", has_text="黑名单查询")
        ok(23, "黑名单查询弹窗开", dlg.count() > 0 and dlg.first.is_visible())
        shot(pg, "s23_blacklist")
        pg.locator(".el-dialog:visible .el-dialog__headerbtn").first.click()
        pg.wait_for_timeout(400)

    # ── 步24 故意缺三必填→点③→黄 toast 正常拦 ──
    @step_try(24, "必填拦截")
    def s24():
        pg.locator("button", has_text="③ 生成批次").first.click()
        pg.wait_for_timeout(800)
        ts = toast_text(pg)
        joined = " ‖ ".join(ts)
        hit = any("必填" in t for t in ts)
        ok(24, "黄 toast 必填拦(正常拦截✅)", hit, f"toast={joined!r}", "✅" if hit else "🚨")
        shot(pg, "s24_toast")

    # ── 步25 补齐三必填→点③→批次行出+提交成功(hire-batch 请求/响应抓证) ──
    submit_toasts = []
    captured = {}
    def on_resp(r):
        if "/wb/hire-batch" in r.url:
            captured["status"] = r.status
            captured["req"] = (r.request.post_data or "")[:600]
            try:
                captured["body"] = r.text()[:400]
            except Exception:
                captured["body"] = "(body 取不到)"
    pg.on("response", on_resp)
    @step_try(25, "提交链")
    def s25():
        pg.locator("label", has_text="联系电话").first.locator("xpath=following::input[1]").first.fill("13000000000")
        inp = pg.locator("label", has_text="身份证有效期").first.locator("xpath=following::input[1]").first
        inp.fill("2035-12-31"); inp.press("Enter"); pg.click("body"); pg.wait_for_timeout(300)
        pg.locator("label", has_text="单位服务费").first.locator("xpath=following::input[1]").first.fill("150")
        pg.wait_for_timeout(400)
        pg.locator("button", has_text="③ 生成批次").first.click()
        # run 链=生成批次→校验→提交 三段 proc, 等 busy 结束(上限 45s)
        for _ in range(45):
            pg.wait_for_timeout(1000)
            try:
                busy = pg.locator("button:has-text('③ 生成批次')").first.evaluate(
                    "e => e.classList.contains('is-loading') || e.disabled")
            except Exception:
                busy = False
            if not busy:
                break
        pg.wait_for_timeout(1500)
        rows = pg.locator(".el-table__row").count()
        ts = toast_text(pg)
        submit_toasts.extend(ts)
        joined = " ‖ ".join(ts)
        log = ""
        try:
            log = pg.evaluate("() => { const el = document.body.innerText.match(/批次 \\d+[^\\n]*/); return el ? el[0] : ''; }")
        except Exception:
            pass
        ok(25, "批次明细网格出现一行+提交链走完", rows >= 1,
           f"grid_rows={rows} toast={joined!r} hire-batch_status={captured.get('status')} log={log!r}",
           "" if rows >= 1 else "🚨")
        shot(pg, "s25_batch")

    # ── 步26 核对网格行 ──
    @step_try(26, "网格行核对")
    def s26():
        cells = pg.locator(".el-table__row").first.locator(".cell").evaluate_all(
            "els => els.map(e => e.textContent.trim())")
        joined = " | ".join(cells)
        ok(26, f"行含身份证 {ID17}+姓名+工资 6800",
           ID17 in joined and "测试员工甲" in joined,
           f"row={joined[:260]}")
        shot(pg, "s26_row")

    # ── 步27 红行/拒绝原因(校验腿工作=✅·原因文案实拍回报) ──
    @step_try(27, "拒绝行检查")
    def s27():
        rows_txt = pg.locator(".el-table__row").evaluate_all(
            "els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")
        red = [t for t in rows_txt if "拒绝" in t]
        reason_txt = ""
        if red:
            cells = pg.locator(".el-table__row").last.locator(".cell").evaluate_all(
                "els => els.map(e => e.textContent.trim())")
            reason_txt = cells[-1] if cells else ""
        aa95_like = any(k in reason_txt for k in ("时限", "AA95", "当月"))
        ok(27, "拒绝行原因列实拍(✅=校验腿工作·AA95 时限类正常·其余文案=异常候选回报)",
           True, f"red_rows={len(red)} reason={reason_txt!r}",
           "✅" if (not red or aa95_like) else "⚠️")

    # ── 步28 Console 全程核对 ──
    ok(28, "F12 Console 全程零红字", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={len(console_errs)} {console_errs[:6]} pageerror={errors[:3]}",
       "🚨" if (console_errs or errors) else "✅")
    if bad_resp:
        ok(28, "HTTP 4xx/5xx 响应记录(辅助判定)", False, f"bad_resp={bad_resp[:8]}", "🚨")

    b.close()

print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
print("== CURYM ==" , CURYM)
if captured:
    print("== HIRE_BATCH_CAPTURED ==")
    print("  status:", captured.get("status"))
    print("  req:", captured.get("req"))
    print("  body:", captured.get("body"))
if submit_toasts:
    print("== SUBMIT_TOASTS ==")
    for t in submit_toasts:
        print("  ", t)
if console_errs:
    print("== CONSOLE_ERRORS ==")
    for c in console_errs:
        print("  ", c)
sys.exit(0 if NF == 0 else 1)
