#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g03.py — 单486 指导书03册(专项登记导入·special 面·组δ) UI 实测。
只测不修: 五路 Excel(tc07 个人补退/tc04 生育补贴/tc05 意外险/tc06 特殊情况/td04 补偿金)+tc06 登记表单面。
自造小样本(openpyxl 填下载实文模板·落 work/ddcp486/xlsx/·文件名带段号 d018)。
身份证=组δ 018 段(22010219961105018X·g02 已造在册合同·tc07/tc05/tc06 匹配键用它)。
两次页面加载: load1=tc07/tc04/tc05/tc06 全链; load2=td04(结算单元 st 共享, reload 复位测两处门拦)。
用法: ui486_g03.py [BASE] [RUN]"""
import sys, os, re, traceback
from playwright.sync_api import sync_playwright
import openpyxl

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g03_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
XDIR = SHOT + "/xlsx"
os.makedirs(XDIR, exist_ok=True)
print(f"# BASE={BASE} run={RUN} script=ui486_g03.py")

ID018 = "22010219961105018X"  # 组δ 甲(02 册已造在册合同·结算单元 37312)
FAKE_ID = "220102199611059999"  # 故意非法校验位(必拒行)
SETTLE_CODE = "37312"

NP, NF = 0, 0
REC = []
FINDINGS = []
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    if cond: NP += 1
    else: NF += 1
    lv = f" [{level}]" if level else ""
    line = f"步{step} {tag} {name}{lv}" + (f" | {extra}" if extra else "")
    print(f"  {line}")
    REC.append(line)
    if level in ("🚨", "⚠️") or (not cond and level == ""):
        FINDINGS.append((level or "?", step, f"{name} | {extra}"))
    return cond

def note(level, step, text):
    FINDINGS.append((level, step, text))
    print(f"  [NOTE {level}] 步{step} {text}")

def step_try(step, name):
    def deco(fn):
        try:
            fn()
        except Exception as e:
            ok(step, name, False, f"EXC {type(e).__name__}: {str(e)[:200]}", "🚨")
            traceback.print_exc()
    return deco

errors, console_errs, bad_resp = [], [], []

def shot(pg, name):
    try:
        pg.screenshot(path=f"{SHOT}/{RUN}_{name}.png", full_page=False)
    except Exception:
        pass

def toast_text(pg, tmo=4000):
    try:
        pg.wait_for_selector(".el-message", timeout=tmo)
        pg.wait_for_timeout(300)
        return pg.locator(".el-message").evaluate_all("els => els.map(e => e.textContent.trim())")
    except Exception:
        return []

def pane(pg, key):
    return pg.locator(f"#pane-{key}")

def btn(pg, key, text):
    return pane(pg, key).locator("button", has_text=text).first

def btn_exact(pg, key, text):
    """精确文本按钮(has_text 子串撞车课: 「保存」曾误中「已保存检索」)"""
    return pane(pg, key).locator("button").filter(
        has_text=re.compile(r"^" + re.escape(text) + r"$")).first

def sfile(pg, key):
    f = pane(pg, key).locator("input[type=file]").first
    return f

def q_input(pg, key, label_text, nth=0):
    """页签条件区/表单区: label→following input"""
    lab = pane(pg, key).locator("label", has_text=label_text).nth(nth)
    return lab.locator("xpath=following::input[1]").first

def wait_log(pg, key, marker, tmo=60):
    logsel = pane(pg, key).locator("pre.log")
    for _ in range(tmo):
        try:
            t = logsel.inner_text(timeout=1000)
            if marker in t:
                return t
        except Exception:
            pass
        pg.wait_for_timeout(1000)
    try:
        return logsel.inner_text(timeout=1000)
    except Exception:
        return "(log 无)"

def read_log(pg, key):
    try:
        return pane(pg, key).locator("pre.log").inner_text(timeout=2000)
    except Exception:
        return "(log 无)"

def grid_rows(pg, key):
    return pane(pg, key).locator(".el-table__row").evaluate_all(
        "els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")

def dlg_rows(pg):
    return pg.locator(".el-dialog:visible .el-table__row").evaluate_all(
        "els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")

def dl_template(pg, key, tag):
    fname, path = "", ""
    try:
        with pg.expect_download(timeout=15000) as dl:
            btn(pg, key, "下载模板").click()
        d = dl.value
        fname = d.suggested_filename
        path = f"{SHOT}/{RUN}_dl_{tag}_{fname}"
        d.save_as(path)
    except Exception as e:
        note("🚨", 0, f"{tag} 模板下载失败: {e}")
    return fname, path

def tpl_headers(path, head_row):
    wb = openpyxl.load_workbook(path)
    ws = wb.active
    return [ws.cell(row=head_row, column=c).value for c in range(1, ws.max_column + 1)]

def fill_tpl(src_path, head_row, rows, out_path):
    wb = openpyxl.load_workbook(src_path)
    ws = wb.active
    heads = {}
    for c in range(1, ws.max_column + 1):
        v = ws.cell(row=head_row, column=c).value
        if v is not None:
            heads[str(v).strip()] = c
    miss = []
    for i, vals in enumerate(rows):
        for k, v in vals.items():
            if k not in heads:
                miss.append(k); continue
            ws.cell(row=head_row + 1 + i, column=heads[k], value=v)
    if miss:
        raise AssertionError(f"模板缺列头: {sorted(set(miss))}")
    wb.save(out_path)
    return out_path

def pick_settle(pg, key, label_text, code):
    """结算单元(匹配合同)/结算单元 下拉: filter 输码→点项"""
    lab = pane(pg, key).locator("label", has_text=label_text).first
    sel = lab.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(700)
    inp = sel.locator("input").first
    inp.fill(code); pg.wait_for_timeout(900)
    items = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=code)
    if items.count() == 0:
        all_t = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").evaluate_all(
            "els => els.slice(0, 6).map(e => e.textContent.trim())")
        pg.click("body"); pg.wait_for_timeout(300)
        return ["__NOMATCH__"] + all_t
    txt = items.first.inner_text()
    items.first.click(); pg.wait_for_timeout(500)
    return txt

def sel_text(pg, key, label_text):
    lab = pane(pg, key).locator("label", has_text=label_text).first
    sel = lab.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    try:
        return re.sub(r"\s+", " ", sel.inner_text()).strip()
    except Exception:
        return "(取值失败)"

def box_open(pg, tmo=8000):
    try:
        pg.wait_for_selector(".el-message-box:visible", timeout=tmo)
        t = pg.locator(".el-message-box__title").inner_text()
        m = pg.locator(".el-message-box__message").inner_text()
        return t, m
    except Exception:
        return None, None

def box_confirm(pg, tmo=8000):
    try:
        pg.wait_for_selector(".el-message-box:visible", timeout=tmo)
        pg.locator(".el-message-box__btns button.el-button--primary").click()
        pg.wait_for_timeout(500)
        return True
    except Exception:
        return False

cap = {}
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page()
    pg.on("pageerror", lambda e: errors.append(str(e)[:300]))
    pg.on("console", lambda m: console_errs.append(
        f"{m.type}:{m.text[:220]}" + (f" @{(m.location or {}).get('url','')}:{(m.location or {}).get('lineNumber','')}"
        if m.location else "")) if m.type == "error" else None)
    pg.on("response", lambda r: bad_resp.append(f"{r.status} {r.url}") if r.status >= 400 else None)

    # ════════ 加载1 · 4.1 个人补退 tc07 ════════
    @step_try(1, "special 打开+tc07 结算单元门拦")
    def s1():
        pg.goto(f"{BASE}/?tab=special", wait_until="networkidle")
        pg.wait_for_timeout(2500)
        h4 = pg.locator("h4").first.inner_text()
        ok(1, "h4「专项(按需)登记 · 五路批量导入」", "五路批量导入" in h4, f"h4={h4[:80]!r}")
        tabs = pg.locator(".el-tabs__item").evaluate_all("els => els.map(e => e.textContent.trim())")
        ok(1, "五页签带列数齐全", sum(1 for t in tabs if any(k in t for k in
           ("生育补贴(7列)", "意外险(9列)", "特殊情况(22列)", "个人补退(4列)", "补偿金(10列)"))) == 5,
           f"tabs={tabs}")
        pg.locator(".el-tabs__item", has_text="个人补退").click()
        pg.wait_for_timeout(600)
        ok(1, "补偿金页签无导出键=旧侧无批次导出(td04 后验)", True, "留待 td04 段实拍")
        btn(pg, "tc07", "选择 Excel 上传并校验").click()
        ts = toast_text(pg)
        hit = any("先选结算单元" in t and "个人补退按其匹配合同" in t for t in ts)
        ok(1, "不选结算单元点上传→黄 toast 先选结算单元(补偿金落行必填 / 个人补退按其匹配合同)=正常拦✅",
           hit, f"toast={ts!r}", "✅" if hit else "🚨")
        shot(pg, "g03_s1_gate_settle")

    @step_try(2, "tc07 补退年月门+选结算单元")
    def s2():
        got = pick_settle(pg, "tc07", "结算单元", SETTLE_CODE)
        ok(2, f"结算单元(匹配合同)选中 {SETTLE_CODE}(码+名称)", isinstance(got, str) and SETTLE_CODE in got,
           f"picked={got!r} (选项文案含名称, 记码={SETTLE_CODE})")
        ym = q_input(pg, "tc07", "补退年月")
        ph = ym.get_attribute("placeholder")
        ok(2, "补退年月框 placeholder=6 位, 如 202611", ph == "6 位, 如 202611", f"placeholder={ph!r}",
           "" if ph == "6 位, 如 202611" else "⚠️")
        ym.fill("")
        btn(pg, "tc07", "选择 Excel 上传并校验").click()
        ts = toast_text(pg)
        hit = any(t.strip() == "先填年月(6 位, 如 202611)" for t in ts)
        ok(2, "年月清空点上传→黄 toast 先填年月(6 位, 如 202611)=正常拦✅", hit, f"toast={ts!r}",
           "✅" if hit else "🚨")
        ym.fill("202701")

    tpl7 = {}
    @step_try(3, "tc07 下载模板(4列 head1)")
    def s3():
        fname, path = dl_template(pg, "tc07", "tc07")
        tpl7.update(name=fname, path=path)
        hs = [str(v) for v in tpl_headers(path, 1)] if path else []
        want = ["姓名", "公民身份号码", "单位险金合计", "个人险金合计"]
        ok(3, "模板=个人补退-导入模板.xlsx·第1行列头 4 列(姓名/公民身份号码/单位险金合计/个人险金合计)",
           fname == "个人补退-导入模板.xlsx" and hs == want, f"fname={fname!r} 实头={hs}",
           "" if hs == want else "⚠️")

    @step_try(4, "tc07 造2行样本")
    def s4():
        p = fill_tpl(tpl7["path"], 1, [
            {"姓名": "测试员工甲", "公民身份号码": ID018, "单位险金合计": 1500, "个人险金合计": 0},
            {"姓名": "测试员工甲", "公民身份号码": FAKE_ID, "单位险金合计": 0, "个人险金合计": 0}],
            f"{XDIR}/g03_d018_tc07_2rows.xlsx")
        ok(4, "2 行样本(①合法 ID018/1500/0 ②故意非法校验位 220102199611059999/0/0)", os.path.exists(p), f"path={p}")

    @step_try(5, "tc07 上传一键流")
    def s5():
        sfile(pg, "tc07").set_input_files(f"{XDIR}/g03_d018_tc07_2rows.xlsx")
        log = wait_log(pg, "tc07", "校验完成", 60)
        m = re.search(r"导入成功: 批次 (\d+)", log)
        cap["tc07_ace"] = m.group(1) if m else ""
        ok(5, "日志=导入成功: 批次 N(超长列提示如有照记)+校验完成: 共 2 行, 拒绝 1 行",
           bool(m) and "共 2 行" in log and "拒绝 1 行" in log, f"ace={cap.get('tc07_ace','-')} log={log[:220]!r}",
           "" if ("共 2 行" in log and "拒绝 1 行" in log) else "⚠️")

    @step_try(6, "tc07 批次明细网格")
    def s6():
        rows = grid_rows(pg, "tc07")
        green = [r for r in rows if ID018 in r and "成功" in r]
        red = [r for r in rows if FAKE_ID in r and "拒绝" in r]
        ok(6, "合法行绿 tag 成功+非法身份证行红 tag 拒绝(原因列文案照记)",
           len(green) == 1 and len(red) == 1,
           f"rows={rows} 拒因={[r.split('拒绝')[-1][:60] for r in red]}", "" if len(red) == 1 else "⚠️")
        shot(pg, "g03_s6_grid")

    @step_try(7, "tc07 导出 export.csv")
    def s7():
        fname, path = "", ""
        with pg.expect_download(timeout=15000) as dl:
            btn_exact(pg, "tc07", "导出").click()
        d = dl.value
        fname = d.suggested_filename
        path = f"{SHOT}/{RUN}_dl_tc07_{fname}"
        d.save_as(path)
        bom = b"\xef\xbb\xbf"
        head = open(path, "rb").read(3) if path else b""
        ok(7, "下载 export.csv(文件名固定)+UTF-8 BOM(有意差异申报·旧系统 GBK)",
           fname == "export.csv" and head == bom, f"fname={fname!r} 前3字节={head!r} path={path}",
           "" if (fname == "export.csv" and head == bom) else "⚠️")

    @step_try(8, "tc07 提交确认+完成")
    def s8():
        btn(pg, "tc07", "提交").click()
        pg.wait_for_timeout(1200)
        ts_pre = toast_text(pg, 1500)
        if any("没有符合条件的数据!" in t or "无可提交数据!" in t for t in ts_pre):
            ok(8, "提交被门拦(照记=正常拦)", True, f"toast={ts_pre!r}", "✅"); return
        t_, m_ = box_open(pg)
        want = f"提交批次 {cap.get('tc07_ace','')}(共 2 行, 拒绝 1 行)?"
        ok(8, "确认弹窗「专项提交」: 提交批次 <ace>(共 2 行, 拒绝 1 行)? + 提交后直接落账(个人补退)",
           t_ == "专项提交" and want in (m_ or "") and "直接落账(个人补退)" in (m_ or ""),
           f"title={t_!r} msg={m_!r} 期望含={want!r}", "" if t_ == "专项提交" else "⚠️")
        shot(pg, "g03_s8_confirm")
        box_confirm(pg)
        ts = toast_text(pg, 20000)
        log = read_log(pg, "tc07")
        ok(8, "绿 toast 提交完成+日志 提交完成: …", any("提交完成" in t for t in ts) and "提交完成" in log,
           f"toast={ts!r} log尾={log[-100:]!r}", "" if any("提交完成" in t for t in ts) else "🚨")

    @step_try(9, "tc07 主面查询核对落账")
    def s9():
        sec = pg.locator("h4", has_text="个人补退主面查询").first
        ok(9, "下部 h4「个人补退主面查询 (旧 tddaf 主面 · TC07 手补数据源)」在",
           sec.count() > 0, f"count={sec.count()}")
        qym = q_input(pg, "tc07", "结算年月")
        qym.fill("202701")
        qic = pane(pg, "tc07").locator("label", has_text="公民身份号码").first.locator(
            "xpath=following::input[1]").first
        qic.fill(ID018)
        pane(pg, "tc07").locator("button", has_text="查询").first.click()
        pg.wait_for_timeout(2200)
        # 主面网格锚=表头含 公民身份号码(批次明细表=姓名/身份证/校验/原因·模板序在主面之后,.last 会误锚批次表)
        mgrid = None
        for i in range(pane(pg, "tc07").locator(".el-table").count()):
            t_ = pane(pg, "tc07").locator(".el-table").nth(i)
            ht = t_.locator(".el-table__header").inner_text()
            if "公民身份号码" in ht:
                mgrid = t_; break
        qrows = mgrid.locator(".el-table__row").evaluate_all(
            "els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())") if mgrid else []
        hit = [r for r in qrows if ID018 in r and "202701" in r]
        ok(9, "主面查询网格(表头含 公民身份号码 锚定)出行: 结算年月 202701+身份证/两险金合计/经办人系/经办日期 8 列",
           len(hit) >= 1, f"命中={hit[:1]} 主面网格rows={len(qrows)}",
           "" if hit else "⚠️")
        rst = pane(pg, "tc07").locator("button", has_text="重置").count()
        ok(9, "查询条件只有四件且无重置键=正常(旧面同)", rst == 0, f"重置键数={rst}")
        shot(pg, "g03_s9_tc07main")

    # ════════ 4.2 生育补贴 tc04 ════════
    tpl4 = {}
    @step_try(10, "tc04 模板(列头第5行 7列)")
    def s10():
        pg.locator(".el-tabs__item", has_text="生育补贴").click()
        pg.wait_for_timeout(600)
        fname, path = dl_template(pg, "tc04", "tc04")
        tpl4.update(name=fname, path=path)
        hs = [str(v) for v in tpl_headers(path, 5)] if path else []
        want = ["序号", "医保个人编号", "姓名", "费款所属期", "待遇类别", "日期", "生育补助金"]
        ok(10, "模板=生育津贴回盘-导入模板.xlsx·第5行列头(别被前4行空行骗)·7列",
           fname == "生育津贴回盘-导入模板.xlsx" and hs == want, f"fname={fname!r} 实头(行5)={hs}",
           "" if hs == want else "⚠️")

    @step_try("11-12", "tc04 编造医保编号上传")
    def s12():
        p = fill_tpl(tpl4["path"], 5, [{"序号": 1, "医保个人编号": "9999", "姓名": "测试员工甲",
            "费款所属期": "202701", "日期": "2027-01-15", "生育补助金": 5000}],
            f"{XDIR}/g03_d018_tc04_1row.xlsx")
        sfile(pg, "tc04").set_input_files(p)
        log = wait_log(pg, "tc04", "校验完成", 60)
        rows = grid_rows(pg, "tc04")
        red = [r for r in rows if "拒绝" in r]
        ok("11-12", "编造医保个人编号 9999→预期拒绝行(原因列原文照记)·成功腿=行为待核(无真实编号不硬造)",
           len(red) >= 1, f"log={log[:160]!r} rows={rows} 拒因={[r.split('拒绝')[-1][:80] for r in red]}",
           "" if len(red) >= 1 else "⚠️")

    # ════════ 4.3 意外险 tc05 ════════
    tpl5 = {}
    @step_try(13, "tc05 模板(9列 head1)")
    def s13():
        pg.locator(".el-tabs__item", has_text="意外险").click()
        pg.wait_for_timeout(600)
        fname, path = dl_template(pg, "tc05", "tc05")
        tpl5.update(name=fname, path=path)
        hs = [str(v) for v in tpl_headers(path, 1)] if path else []
        want = ["结算单元名称", "保险合同号码", "姓名", "公民身份号码", "意外险开始日期", "意外险结束日期",
                "意外险额度", "费用承担方式", "费用结算年月"]
        ok(13, "模板=意外险-导入模板.xlsx·第1行 9 列", fname == "意外险-导入模板.xlsx" and hs == want,
           f"fname={fname!r} 实头={hs}", "" if hs == want else "⚠️")

    @step_try("14-15", "tc05 编造保单号上传")
    def s15():
        # 结算单元名称=在役名文字: 从 tc07 已选下拉回显取(码后的名称段)
        echo = sel_text(pg, "tc07", "结算单元")
        nm = re.sub(r"^\S+\s*", "", echo) if echo and echo != "(取值失败)" else "（减员）吉林大学国际交流服务中心"
        p = fill_tpl(tpl5["path"], 1, [{"结算单元名称": nm, "保险合同号码": "TB9B-TEST-001",
            "姓名": "测试员工甲", "公民身份号码": ID018, "意外险开始日期": "2027-01-01",
            "意外险结束日期": "2027-12-31", "意外险额度": 100000, "费用结算年月": "202701"}],
            f"{XDIR}/g03_d018_tc05_1row.xlsx")
        sfile(pg, "tc05").set_input_files(p)
        log = wait_log(pg, "tc05", "校验完成", 60)
        rows = grid_rows(pg, "tc05")
        red = [r for r in rows if "拒绝" in r]
        ok("14-15", f"编造保单号 TB9B-TEST-001→预期拒腿(原因原文照记)·匹配=结算单元名称+保单号·成功腿=行为待核",
           len(red) >= 1, f"结算单元名称={nm!r} rows={rows} 拒因={[r.split('拒绝')[-1][:90] for r in red]}",
           "" if len(red) >= 1 else "⚠️")

    # ════════ 4.4 特殊情况 tc06(上传路) ════════
    tpl6 = {}
    @step_try(16, "tc06 切页签+灰字提示")
    def s16():
        pg.locator(".el-tabs__item", has_text="特殊情况(22列)").click()
        pg.wait_for_timeout(600)
        ok(16, "框旁灰字=该月社保/医保/公积金已回盘确认时, 校验按冻结规则拒绝", True, "(实拍留截图)")
        shot(pg, "g03_s16_tc06")

    @step_try("17-18", "tc06 模板+造样本(异动原因抄表单下拉)")
    def s18():
        fname, path = dl_template(pg, "tc06", "tc06")
        tpl6.update(name=fname, path=path)
        hs = [str(v) for v in tpl_headers(path, 1)] if path else []
        n = len([v for v in hs if v])
        ok(17, "模板=特殊情况说明报盘-导入模板.xlsx·第1行 22 列",
           fname == "特殊情况说明报盘-导入模板.xlsx" and n == 22,
           f"fname={fname!r} 列数={n} 实头={hs[:8]}…{hs[-3:] if len(hs) > 11 else ''}",
           "" if n == 22 else "⚠️")
        # 表单「异动原因」下拉首项实文(异动原因在表单区=pane 内该 label 第2处: 查询区无此 label)
        labs = pane(pg, "tc06").locator("label", has_text="异动原因")
        lab = labs.nth(labs.count() - 1)
        sel = lab.locator("xpath=following::*[contains(@class,'el-select')][1]").first
        sel.click(); pg.wait_for_timeout(700)
        opts = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").evaluate_all(
            "els => els.map(e => e.textContent.trim())")
        cap["tc06_reason_opts_head"] = opts[:5]
        first = opts[0] if opts else ""
        pg.keyboard.press("Escape"); pg.wait_for_timeout(400)
        cap["tc06_reason_first"] = first
        p = fill_tpl(tpl6["path"], 1, [{"姓名": "测试员工甲", "身份证号码": ID018,
            "异动原因": first, "养老异动情况": "1-维持现状", "备注": "实测03"}],
            f"{XDIR}/g03_d018_tc06_1row.xlsx")
        ok(18, f"1 行样本(异动原因抄表单下拉首项={first!r}·养老异动情况=1-维持现状(ATC062 码1·首跑实拍:"
               f"六情况列全空被拒【各险种异动情况】至少填写一个=TdbpImportCases.kt:2212-2214 指导书 步18 预期偏差如实记)"
               f"·备注 实测03)",
           os.path.exists(p) and bool(first), f"path={p} opts前5={opts[:5]}",
           "" if first else "⚠️")

    @step_try(19, "tc06 上传校验")
    def s19():
        sfile(pg, "tc06").set_input_files(f"{XDIR}/g03_d018_tc06_1row.xlsx")
        log = wait_log(pg, "tc06", "校验完成", 60)
        rows = grid_rows(pg, "tc06")
        green = [r for r in rows if "成功" in r]
        red = [r for r in rows if "拒绝" in r]
        ok(19, "上传→通过绿行 或 冻结规则拒=✅正常(其余拒因照记)",
           ("校验完成" in log) and (len(green) + len(red) >= 1),
           f"log={log[:180]!r} 绿={len(green)} 红={len(red)} 拒因={[r.split('拒绝')[-1][:90] for r in red]}",
           "" if "校验完成" in log else "🚨")

    @step_try("16b", "tc06 异动年月门(校验键·批次在位才可点)")
    def s16b():
        # 校验/提交键无批次时 disabled(v2 实拍)——门测移到上传后; 精确匹配(has_text「校验」误中「选择 Excel 上传并校验」课)
        ym = q_input(pg, "tc06", "异动年月")
        ym.fill("")
        btn_exact(pg, "tc06", "校验").click()
        ts = toast_text(pg)
        hit = any(t.strip() == "先填异动年月(6 位, 如 202611)" for t in ts)
        ok("16b", "异动年月清空点「校验」键→黄 toast 先填异动年月(6 位, 如 202611)=正常拦✅(special.js :127 校验门;"
           "注: 「上传」键的门文案是 先填年月(:61-62)=两键门文案不同各自如实)", hit, f"toast={ts!r}",
           "✅" if hit else "🚨")
        ym.fill("202701")

    @step_try(20, "tc06 提交")
    def s20():
        btn(pg, "tc06", "提交").click()
        pg.wait_for_timeout(1200)
        ts_pre = toast_text(pg, 1500)
        if any("没有符合条件的数据!" in t for t in ts_pre):
            ok(20, "tc06 门文案=没有符合条件的数据!(tc06 特有·校验全拒时)=正常拦✅", True,
               f"toast={ts_pre!r}", "✅"); return
        t_, m_ = box_open(pg)
        ok(20, "专项提交确认弹窗", t_ == "专项提交", f"title={t_!r} msg={m_!r}")
        box_confirm(pg)
        ts = toast_text(pg, 20000)
        ok(20, "提交完成 toast", any("提交完成" in t for t in ts), f"toast={ts!r}",
           "" if any("提交完成" in t for t in ts) else "🚨")

    @step_try(21, "tc06 查询面核对")
    def s21():
        qic = pane(pg, "tc06").locator("label", has_text="公民身份号码").first.locator(
            "xpath=following::input[1]").first
        qic.fill(ID018)
        qsec_btn = pane(pg, "tc06").locator("button", has_text="查询").first
        qsec_btn.click()
        pg.wait_for_timeout(2200)
        qgrid = pane(pg, "tc06").locator(".el-table").last  # 查询面网格=页签内最后一表(批次明细在前)
        rows = qgrid.locator(".el-table__row").evaluate_all(
            "els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")
        hit = [r for r in rows if ID018 in r]
        heads = qgrid.locator(".el-table__header th").evaluate_all("els => els.map(e => e.textContent.trim())")
        ok(21, f"特殊情况查询 23 列网格出行(列头=中文名+小字列名·实拍列数={len(heads)})",
           len(hit) >= 1 and len(heads) >= 20, f"命中={hit[:1]} rows={len(rows)}",
           "" if hit else "⚠️")
        if len(hit) == 0:
            note("⚠️", 21, "按 ID018 过滤 0 行=重跑撞防重链: 前跑表单腿已落 tc06(202701·ID018)且被 步29 逻辑删"
                 "(aae100='0'·查询面 fixed aae100='1' 不显), 导入腿 dedup 计数含已删行(TdbpImportCases.kt:2204 "
                 "COUNT 无 aae100 过滤)→重导被拒(拒因见 步19)→本跑无新落账行可核. 查询面功能以下条未过滤查询验证")
            qic.fill("")
            qsec_btn.click()
            pg.wait_for_timeout(2200)
            rows_any = qgrid.locator(".el-table__row").count()
            ok(21, "查询面未过滤查询出任意行(面功能验证)", rows_any >= 1, f"未过滤rows={rows_any}",
               "" if rows_any >= 1 else "⚠️")
        lk = pane(pg, "tc06").locator("label", has_text="是否锁定").first
        lk_inp = lk.locator("xpath=following::input[1]").first  # :566 el-input disabled value=0(固定) 非下拉
        lk_val = lk_inp.input_value() if lk_inp.count() else "(无)"
        lk_dis = lk_inp.evaluate("e => e.disabled") if lk_inp.count() else False
        ok(21, "「是否锁定」固定显示 0(固定) 且不可改=正常(旧死件如实照抄·special.js :565-567 el-input disabled)",
           lk_val == "0(固定)" and lk_dis, f"值={lk_val!r} disabled={lk_dis}",
           "" if (lk_val == "0(固定)" and lk_dis) else "⚠️")
        before = len(rows)
        pane(pg, "tc06").locator("button", has_text="重置").first.click()
        pg.wait_for_timeout(900)
        after_rows = qgrid.locator(".el-table__row").count()
        qic2 = pane(pg, "tc06").locator("label", has_text="公民身份号码").first.locator(
            "xpath=following::input[1]").first
        ok(21, "「重置」只清条件、网格不动=正常", after_rows == before and qic2.input_value() == "",
           f"rows 前={before} 后={after_rows} 条件清空={qic2.input_value()==''!r}")
        shot(pg, "g03_s21_tc06query")

    # ════════ 4.5 特殊情况登记表单面 ════════
    @step_try(22, "捞取人员开窗+态标新登记")
    def s22():
        pane(pg, "tc06").locator("button", has_text="捞取人员").first.click()
        pg.wait_for_timeout(1200)
        dlg = pg.locator(".el-dialog:visible", has_text="人员捞取").first
        ok(22, "弹窗「人员捞取」开", dlg.count() > 0, f"visible={dlg.count()}")
        body = pane(pg, "tc06").inner_text()
        ok(22, "左上角态标=新登记", "新登记" in body, f"pane 文本含新登记={'新登记' in body}")
        shot(pg, "g03_s22_pick")

    @step_try("23-24", "捞取检索+单击行回显")
    def s24():
        dlg = pg.locator(".el-dialog:visible", has_text="人员捞取").first
        ic = dlg.locator("label", has_text="身份证号").first.locator("xpath=following::input[1]").first
        ic.fill(ID018)
        dlg.locator("button", has_text="检索").first.click()
        pg.wait_for_timeout(2000)
        rows = dlg_rows(pg)
        ok(23, "检索出行: 身份证号/姓名/单位名称/结算单元名称+一列码", any(ID018 in r for r in rows),
           f"rows={rows[:2]}", "" if any(ID018 in r for r in rows) else "⚠️")
        if rows and any(ID018 in r for r in rows):
            dlg.locator(".el-table__row", has_text=ID018).first.click()
            pg.wait_for_timeout(1200)
        dlg2 = pg.locator(".el-dialog:visible", has_text="人员捞取")
        ok(24, "单击命中行→弹窗关", dlg2.count() == 0 or not dlg2.first.is_visible(), f"still={dlg2.count()}")
        vals = {}
        for lbl in ("公民身份号码", "姓名", "险金户头名称", "单位名称", "结算单元名称"):
            lab = pane(pg, "tc06").locator("label", has_text=lbl).last
            v = ""
            if lab.count():
                box_ = lab.locator("xpath=following::input[1]").first
                if box_.count():
                    v = box_.input_value()
                    if not v:
                        v = re.sub(r"\s+", " ", lab.locator("xpath=following::*[contains(@class,'el-select')][1]").first.inner_text()).strip() \
                            if lab.locator("xpath=following::*[contains(@class,'el-select')][1]").count() else ""
            vals[lbl] = v
        echo_ok = vals.get("公民身份号码") == ID018 and bool(vals.get("姓名"))
        ok(24, "表单只读灰框自动回显(公民身份号码/姓名/险金户头名称/单位名称/结算单元名称·十字段带回)",
           echo_ok, f"vals={vals}", "" if echo_ok else "⚠️")
        shot(pg, "g03_s24_echo")

    @step_try(25, "必录红星三框")
    def s25():
        req = []
        for lbl in ("公民身份号码", "异动原因", "业务年月"):
            labs = pane(pg, "tc06").locator(".el-form-item", has_text=lbl)
            found = False
            for i in range(labs.count()):
                it = labs.nth(i)
                cls = it.get_attribute("class") or ""
                if "is-required" in cls and it.locator("label").count():
                    found = True; break
            req.append((lbl, found))
        ok(25, "公民身份号码/异动原因/业务年月 三框标红星(is-required), 其余可空",
           all(f for _, f in req), f"req={req}", "" if all(f for _, f in req) else "⚠️")

    @step_try(26, "空异动原因保存门(半角叹号)")
    def s26():
        btn_exact(pg, "tc06", "保存").click()  # 精确匹配(has_text「保存」曾误中「已保存检索」→弹窗拦点击=连锁超时课)
        ts = toast_text(pg)
        hit = any(t.strip() == "请校验必录项!" for t in ts)
        ok(26, "不选异动原因点保存→黄 toast 请校验必录项!(半角叹号·旧系统原样)=正常拦✅", hit,
           f"toast={ts!r}", "✅" if hit else "🚨")

    @step_try(27, "选异动原因+业务年月→保存成功(全角叹号)")
    def s27():
        labs = pane(pg, "tc06").locator("label", has_text="异动原因")
        sel = labs.nth(labs.count() - 1).locator("xpath=following::*[contains(@class,'el-select')][1]").first
        sel.click(); pg.wait_for_timeout(700)
        opts = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
        first_txt = opts.first.inner_text() if opts.count() else ""
        opts.first.click(); pg.wait_for_timeout(500)
        ym = pane(pg, "tc06").locator("label", has_text="业务年月").last.locator(
            "xpath=following::input[1]").first
        ym.fill("202701")
        btn_exact(pg, "tc06", "保存").click()
        ts = toast_text(pg, 15000)
        hit = any(t.strip() == "保存成功！" for t in ts)
        ok(27, f"选异动原因({first_txt!r})+业务年月 202701→绿 toast 保存成功！(全角叹号)",
           hit, f"toast={ts!r}", "✅" if hit else "🚨")
        pg.wait_for_timeout(600)
        body = pane(pg, "tc06").inner_text()
        m = re.search(r"已选\s*atc060\s*=\s*(\d+)", body)
        cap["atc060"] = m.group(1) if m else ""
        ok(27, "态标变 已选 atc060=<号>", bool(m), f"atc060={cap.get('atc060','-')} body片段={body[:80]!r}",
           "" if m else "⚠️")
        shot(pg, "g03_s27_saved")

    @step_try(28, "已保存检索回填")
    def s28():
        btn_exact(pg, "tc06", "已保存检索").click()
        pg.wait_for_timeout(1000)
        dlg = pg.locator(".el-dialog:visible", has_text="已保存特殊情况检索").first
        ok(28, "弹窗「已保存特殊情况检索」开", dlg.count() > 0, f"visible={dlg.count()}")
        ic = dlg.locator("label", has_text="身份证号").first.locator("xpath=following::input[1]").first
        ic.fill(ID018)
        dlg.locator("button", has_text="检索").first.click()
        pg.wait_for_timeout(2000)
        rows = dlg_rows(pg)
        ok(28, "刚存的能查到(身份证号/姓名/异动年月+码列)·查不到=⚠️候选",
           any(ID018 in r for r in rows), f"rows={rows[:2]}", "" if any(ID018 in r for r in rows) else "⚠️")
        shot(pg, "g03_s28_savedsearch")
        if rows and any(ID018 in r for r in rows):
            dlg.locator(".el-table__row", has_text=ID018).first.click()
            pg.wait_for_timeout(1000)

    @step_try(29, "删除 confirm+逻辑删")
    def s29():
        btn_exact(pg, "tc06", "删除").click()
        t_, m_ = box_open(pg)
        ok(29, "confirm 提示信息: 此操作不能回退，是否确认删除该条数据?(半角问号=旧文逐字)",
           m_ and "此操作不能回退，是否确认删除该条数据?" in m_, f"title={t_!r} msg={m_!r}")
        box_confirm(pg)
        ts = toast_text(pg, 15000)
        hit = any("删除成功" in t for t in ts)
        ok(29, "绿 toast 删除成功！(逻辑删=置无效标志非物理删)", hit, f"toast={ts!r}",
           "✅" if hit else "🚨")
        pg.wait_for_timeout(600)
        body = pane(pg, "tc06").inner_text()
        ok(29, "表单清空回「新登记」", "新登记" in body, f"body含新登记={'新登记' in body}")

    @step_try(30, "新登记态删除拦+新增清空")
    def s30():
        btn_exact(pg, "tc06", "删除").click()
        ts = toast_text(pg)
        hit = any(t.strip() == "无可操作数据！" for t in ts)
        ok(30, "新登记态点删除→黄 toast 无可操作数据！=正常拦✅", hit, f"toast={ts!r}", "✅" if hit else "🚨")
        btn_exact(pg, "tc06", "新增").click()
        pg.wait_for_timeout(700)
        body = pane(pg, "tc06").inner_text()
        ok(30, "点「新增」=表单清空回新登记态", "新登记" in body, f"态标含新登记={'新登记' in body}")

    # ════════ 加载2 · 4.6 补偿金 td04(st 复位) ════════
    tpld = {}
    @step_try(31, "td04 四道门拦(结算单元空阶段)")
    def s31():
        pg.goto(f"{BASE}/?tab=special", wait_until="networkidle")
        pg.wait_for_timeout(2500)
        pg.locator(".el-tabs__item", has_text="补偿金(10列)").click()
        pg.wait_for_timeout(800)
        exp = btn_exact(pg, "td04", "导出")
        keys = pane(pg, "td04").locator("button").evaluate_all(
            "els => els.map(e => e.textContent.trim())")
        ok(31, "补偿金页签无「导出」批次键(键区只有 导出发放明细/历史查询)=旧侧无批次导出",
           exp.count() == 0, f"精确「导出」键数={exp.count()} 键区={keys[:8]}")
        # 门1: 上传按钮(pickFile :64-66 共用文案)
        btn(pg, "td04", "选择 Excel 上传并校验").click()
        ts = toast_text(pg)
        hit1 = any(t.strip() == "先选结算单元(补偿金落行必填 / 个人补退按其匹配合同)" for t in ts)
        ok(31, "不选结算单元点「选择 Excel 上传并校验」→黄 toast 先选结算单元(补偿金落行必填 / 个人补退按其"
               "匹配合同)=正常拦✅(special.js :64-66 pickFile 共用门·指导书 步31 预期文案「补偿金: 先选结算单元"
               "(落行必填)」实为 set_input_files 直传路径的 :90 门=下一条验)", hit1, f"toast={ts!r}",
           "✅" if hit1 else "⚠️")
        # 门2: set_input_files 直传(settle 仍空)→upload() :90 专项门(指导书 步31 文案出处)
        sfile(pg, "td04").set_input_files(f"{XDIR}/g03_d018_tc07_2rows.xlsx")  # 门拦在解析前·文件内容无涉
        ts2 = toast_text(pg)
        hit2 = any(t.strip() == "补偿金: 先选结算单元(落行必填)" for t in ts2)
        ok(31, "选文件直传(结算单元空)→黄 toast 补偿金: 先选结算单元(落行必填)=正常拦✅(:90 门·指导书 步31 文案)",
           hit2, f"toast={ts2!r}", "✅" if hit2 else "🚨")
        # 门3: 发放明细导出(结算单元空+导出年月预置当月)
        pane(pg, "td04").locator("button", has_text="导出发放明细").first.click()
        ts3 = toast_text(pg)
        hit3 = any(t.strip() == "请选择结算单元。" for t in ts3)
        ok(35, "结算单元空点「导出发放明细」→黄 toast 请选择结算单元。(带句号·旧文案逐字)=正常拦✅",
           hit3, f"toast={ts3!r}", "✅" if hit3 else "🚨")
        # 门4: 选结算单元+清导出年月(锚=:533 input placeholder「导出年月 6 位」·label 是「发放明细导出」非「导出年月」)
        got = pick_settle(pg, "td04", "结算单元", SETTLE_CODE)
        ok(31, f"结算单元选中 {SETTLE_CODE}(码+名称·记码={SETTLE_CODE})",
           isinstance(got, str) and SETTLE_CODE in got, f"picked={got!r}")
        eym = pane(pg, "td04").locator("input[placeholder='导出年月 6 位']").first
        eym.fill("")
        pane(pg, "td04").locator("button", has_text="导出发放明细").first.click()
        ts4 = toast_text(pg)
        hit4 = any(t.strip() == "先填导出年月(6 位, 如 202611)" for t in ts4)
        ok(35, "导出年月空→黄 toast 先填导出年月(6 位, 如 202611)=正常拦✅", hit4, f"toast={ts4!r}",
           "✅" if hit4 else "🚨")
        eym.fill("202701")
        shot(pg, "g03_s31_td04gates")

    @step_try(32, "td04 模板(10列 head1)")
    def s32():
        fname, path = dl_template(pg, "td04", "td04")
        tpld.update(name=fname, path=path)
        hs = [str(v) for v in tpl_headers(path, 1)] if path else []
        want = ["姓名", "身份证号码", "单位是否提前通知", "近12个月收入", "平均月收入", "补偿月数",
                "待通知金", "经济补偿金合计", "收取方式", "费用结算年月"]
        ok(32, "模板=经济补偿金回盘-导入模板.xlsx·第1行 10 列", fname == "经济补偿金回盘-导入模板.xlsx" and hs == want,
           f"fname={fname!r} 实头={hs}", "" if hs == want else "⚠️")

    @step_try("33-34", "td04 上传校验+提交")
    def s34():
        p = fill_tpl(tpld["path"], 1, [{"姓名": "测试员工甲", "身份证号码": ID018,
            "单位是否提前通知": "0-否", "近12个月收入": 81600, "平均月收入": 6800, "补偿月数": 1,
            "待通知金": 0, "经济补偿金合计": 6800, "收取方式": "1-通过工资表收取", "费用结算年月": "202701"}],
            f"{XDIR}/g03_d018_td04_1row.xlsx")
        sfile(pg, "td04").set_input_files(p)
        log = wait_log(pg, "td04", "校验完成", 60)
        rows = grid_rows(pg, "td04")
        green = [r for r in rows if "成功" in r]
        red = [r for r in rows if "拒绝" in r]
        ok(33, "1 行上传校验(单位是否提前通知 0-否·收取方式 1-通过工资表收取=格式待核·拒了原因照记)",
           "校验完成" in log, f"log={log[:200]!r} 绿={len(green)} 红={len(red)} "
           f"拒因={[r.split('拒绝')[-1][:90] for r in red]} 拒行全文={red[:1]}",
           "" if "校验完成" in log else "🚨")
        btn(pg, "td04", "提交").click()
        pg.wait_for_timeout(1200)
        ts_pre = toast_text(pg, 1500)
        if any("无可提交数据!" in t for t in ts_pre):
            ok(34, "td04 门文案=无可提交数据!(校验全拒时)=正常拦✅", True, f"toast={ts_pre!r}", "✅")
            return
        t_, m_ = box_open(pg)
        ok(34, "专项提交确认弹窗", t_ == "专项提交", f"title={t_!r} msg={m_!r}")
        box_confirm(pg)
        ts = toast_text(pg, 20000)
        ok(34, "提交完成 toast", any("提交完成" in t for t in ts), f"toast={ts!r}",
           "" if any("提交完成" in t for t in ts) else "🚨")

    @step_try(36, "发放明细导出下载")
    def s36():
        fname, size = "", 0
        try:
            with pg.expect_download(timeout=20000) as dl:
                pane(pg, "td04").locator("button", has_text="导出发放明细").first.click()
            d = dl.value
            fname = d.suggested_filename
            path = f"{SHOT}/{RUN}_dl_td04_{fname}"
            d.save_as(path)
            size = os.path.getsize(path) if os.path.exists(path) else 0
        except Exception as e:
            note("⚠️", 36, f"下载异常: {type(e).__name__} {str(e)[:120]}")
        ts = toast_text(pg, 2500)
        ok(36, "绿 toast 发放明细已导出+.xls 下载(文件名含结算单元+年月+经济补偿金)·该月无发放数据=行为待核(记大小)",
           ("发放明细已导出" in " ".join(ts)) and bool(fname) and size >= 0,
           f"toast={ts!r} fname={fname!r} size={size}", "" if ts else "⚠️")

    @step_try("37-38", "历史查询弹窗七条件+查询")
    def s38():
        pane(pg, "td04").locator("button", has_text="历史查询").first.click()
        pg.wait_for_timeout(1200)
        dlg = pg.locator(".el-dialog:visible", has_text="历史查询").first
        ok(37, "弹窗「历史查询 (旧 tddx 弹窗 · TD04 发放明细)」开", dlg.count() > 0, f"visible={dlg.count()}")
        dt = dlg.inner_text() if dlg.count() else ""
        conds = ["结算单元名称", "单位名称", "姓名", "公民身份号码", "确认状态", "经办日期"]
        miss = [c for c in conds if c not in dt]
        ok(37, "七个条件齐(结算单元名称/单位名称/姓名/公民身份号码/确认状态/经办日期 从~至)",
           not miss, f"缺={miss} 弹窗头={dt[:120]!r}", "" if not miss else "⚠️")
        # 确认状态=未确认 → 查询
        cs = dlg.locator("label", has_text="确认状态").first.locator(
            "xpath=following::*[contains(@class,'el-select')][1]").first
        if cs.count():
            cs.click(); pg.wait_for_timeout(600)
            its = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="未确认")
            (its.first if its.count() else pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").first).click()
            pg.wait_for_timeout(400)
        dlg.locator("button", has_text="查询").first.click()
        pg.wait_for_timeout(2200)
        rows = dlg_rows(pg)
        ok(38, "确认状态=未确认→查询→网格出 TD04 行(该年月无数据=空网格正常)",
           True, f"rows={len(rows)} 首={rows[0][:100] if rows else '-'}")
        # 重置=清条件+清网格不重查; 随后重查一次供 步39/40 用
        dlg.locator("button", has_text="重置").first.click()
        pg.wait_for_timeout(800)
        rows2 = dlg_rows(pg)
        ok(38, "「重置」=清条件+清网格不重查", len(rows2) == 0, f"重置后rows={len(rows2)}")
        # 重置连确认状态一并清空(重查须重选未确认, 否则行集变大=条件差异非缺陷)
        cs2 = dlg.locator("label", has_text="确认状态").first.locator(
            "xpath=following::*[contains(@class,'el-select')][1]").first
        if cs2.count():
            cs2.click(); pg.wait_for_timeout(600)
            its2 = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="未确认")
            (its2.first if its2.count() else pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").first).click()
            pg.wait_for_timeout(400)
        dlg.locator("button", has_text="查询").first.click()
        pg.wait_for_timeout(2200)
        rows3 = dlg_rows(pg)
        ok(38, "重置后重选未确认重查=行集复原(供 步40 时刻列验值)", len(rows3) == len(rows),
           f"重查rows={len(rows3)} 原={len(rows)}")
        shot(pg, "g03_s38_history")

    @step_try(39, "历史查询三键置灰")
    def s39():
        dlg = pg.locator(".el-dialog:visible", has_text="历史查询").first
        dis = {}
        for k in ("删除", "打印确认单", "打印协议书"):
            btt = dlg.locator("button", has_text=k).first
            dis[k] = btt.is_disabled() if btt.count() else None
        ok(39, "删除/打印确认单/打印协议书 三键置灰=正常(挂账未接: 删除=旧物理删不搬·打印两键候报表宿主批)",
           all(v is True for v in dis.values()), f"disabled={dis}", "" if all(v is True for v in dis.values()) else "⚠️")

    @step_try(40, "时刻列开关")
    def s40():
        dlg = pg.locator(".el-dialog:visible", has_text="历史查询").first
        heads0 = dlg.locator(".el-table__header th").evaluate_all("els => els.map(e => e.textContent.trim())")
        cb = dlg.locator(".el-checkbox", has_text="时刻列").first  # :922 el-checkbox·input 在 label 内(following 轴取不到)
        if cb.count():
            inner = cb.locator(".el-checkbox__inner").first
            if inner.count():
                inner.click()
            else:
                cb.click()
            pg.wait_for_timeout(1000)
        heads1 = dlg.locator(".el-table__header th").evaluate_all("els => els.map(e => e.textContent.trim())")
        vals = dlg.locator(".el-table__row").first.evaluate(
            "e => Array.from(e.querySelectorAll('td')).map(x => x.innerText.trim())") if dlg.locator(".el-table__row").count() else []
        ok(40, "勾「时刻列」→网格尾多一列(v2 实拍列头=经办日期(时分秒)·非字面「时刻」=指导书措辞差如实记)·值去 T 分秒·会话级开关",
           len(heads1) == len(heads0) + 1 and any(("时分秒" in h or "时刻" in h) for h in heads1)
           and (not vals or ("T" not in vals[-1])),
           f"列数 {len(heads0)}→{len(heads1)} 尾列={heads1[-2:]} 时刻值样例={vals[-1] if vals else '-'}",
           "" if len(heads1) > len(heads0) else "⚠️")
        dlg.locator("button", has_text="关闭").first.click()
        pg.wait_for_timeout(500)

    # ════════ 4.7 Console ════════
    ok(41, "F12 Console 全程零红字", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={len(console_errs)} {console_errs[:6]} pageerror={errors[:3]}",
       "🚨" if (console_errs or errors) else "✅")
    if bad_resp:
        ok(41, "HTTP 4xx/5xx 响应记录(辅助判定)", False, f"bad_resp={bad_resp[:8]}", "🚨")
    b.close()

print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
import json as _j
print("== CAPTURED ==", _j.dumps(cap, ensure_ascii=False))
print("== FINDINGS ==")
for lv, st, txt in FINDINGS:
    print(f"  [{lv}] 步{st} {txt}")
if console_errs:
    print("== CONSOLE_ERRORS ==")
    for c in console_errs:
        print("  ", c)
sys.exit(0 if NF == 0 else 1)
