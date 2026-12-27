#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g02.py — 单486 指导书02册(合同批量导入·imports 面·组δ) UI 实测。
只测不修: 逐册照步+每步核对应看到+异常三档判定(✅正常拦/⚠️联动异常候选/🚨系统异常)。
Excel 批量导入=自造小样本(openpyxl 从 .70 下载实文模板填 1-2 行, 落 work/ddcp486/xlsx/, 文件名带段号 d018/d019)。
身份证=组δ 018-019 段(22010219961105+018/019·GB11643 校验码程序自算·防撞 α010-012/β013-014/γ015-017)。
写腿在 .70 允许(批次/落账/待审行留档报监督方统一清理); 过审=前置腿(指导书02 §3 前置 A 路线·本组自造员工)。
用法: ui486_g02.py [BASE] [RUN]"""
import sys, os, io, json, re, traceback
from datetime import date
from playwright.sync_api import sync_playwright
import openpyxl

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g02_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
XDIR = SHOT + "/xlsx"
os.makedirs(XDIR, exist_ok=True)
print(f"# BASE={BASE} run={RUN} script=ui486_g02.py")  # 532 恒行

W = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2]
CK = "10X98765432"
def gen_id(seq):
    b = "22010219961105" + f"{seq:03d}"
    return b + CK[sum(int(b[i]) * W[i] for i in range(17)) % 11]
ID018, ID019 = gen_id(18), gen_id(19)
print(f"# 组δ 身份证: 甲={ID018} 乙={ID019}")

NP, NF = 0, 0
REC = []
FINDINGS = []  # (级别, 步号, 描述)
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

def fmt_cmsg(m):
    loc = m.location or {}
    return f"{m.type}:{m.text[:220]} @{loc.get('url','')}:{loc.get('lineNumber','')}"

def toast_text(pg, tmo=4000):
    try:
        pg.wait_for_selector(".el-message", timeout=tmo)
        pg.wait_for_timeout(300)
        return pg.locator(".el-message").evaluate_all("els => els.map(e => e.textContent.trim())")
    except Exception:
        return []

def lab_input(pg, label_text, scope=""):
    root = pg.locator(scope + " label", has_text=label_text).first if scope else \
        pg.locator("label", has_text=label_text).first
    return root.locator("xpath=following::input[1]").first

def pane(pg, key):
    return pg.locator(f"#pane-{key}")

def btn(pg, key, text):
    return pane(pg, key).locator("button", has_text=text).first

def wait_log(pg, key, marker, tmo=60):
    """等批次链走完: pane 内 pre.log 出现 marker(上限 tmo 秒)"""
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

def dl_template(pg, key, tag):
    """点 下载模板, 捕获下载, 落盘, 返回(文件名, 本地路径)"""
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
    """在下载实文模板上填 1..n 数据行(行号=表头行+1..), 键=列头原名"""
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

def pick_plain(pg, label_text, opt_has=None, filter_text=None):
    """无码 label 的 el-select 选值(imports ①区三下拉)·NOMATCH 兜底拍全项"""
    sel = pg.locator("label", has_text=label_text).first.locator(
        "xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(600)
    if filter_text is not None:
        sel.locator("input").first.fill(filter_text)
        pg.wait_for_timeout(800)
    if opt_has is not None:
        items = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=opt_has)
        if items.count() == 0:
            all_t = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").evaluate_all(
                "els => els.slice(0, 10).map(e => e.textContent.trim())")
            pg.click("body"); pg.wait_for_timeout(300)
            return ["__NOMATCH__"] + all_t
        items.first.click()
    pg.wait_for_timeout(500)
    return []

def sel_text(pg, label_text):
    root = pg.locator("label", has_text=label_text).first.locator(
        "xpath=following::*[contains(@class,'el-select')][1]").first
    try:
        return re.sub(r"\s+", " ", root.inner_text()).strip()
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

def dlg_val(pg, label, pat):
    """审核台单笔回显窗=描述表(label/值相邻单元格, 非 el-form label)→整体 innerText 正则取值"""
    dlg = pg.locator(".el-dialog:visible").first
    if not dlg.count():
        return "(无弹窗)"
    try:
        t = re.sub(r"\s+", " ", dlg.inner_text())
        m = re.search(label + r"\s*" + pat, t)
        return m.group(1) if m else "(未命中)"
    except Exception as e:
        return f"(取值异常 {e})"

# ── 数据卡(指导书02 §3): 码-名称连写, 未提列留空 ──
def impnew_row(name, idc, staff_no):
    return {
        "姓名": name, "身份证号码": idc,
        "民族": "01-汉族", "文化程度": "11-研究生", "个人身份": "91-其他人员",
        "证件有效期": "2035-12-31",
        "员工号": staff_no, "户口性质": "10-城镇失业", "招工性质": "1-城镇新增",
        "用工性质": "1-派遣", "联系电话": "13000000000", "部门": "测试部",
        "档案号": staff_no, "用工方式": "1-全职", "协议首签日期": "2026-11-01",
        "合同类别": "1-固定期限", "合同开始日期": "2026-11-01", "合同终止日期": "2028-11-01",
        "工资": 6800, "工时制度": "1-标准工时", "岗位": "测试岗",
        "费用开始年月": "202701", "是否个人社保单位承担": "0-否",
        "单位服务费月标准（元/人）": 150, "个人承担服务费月标准（元/人）": 0,
        "是否参加工会": "1-是", "是否参加养老保险": "1-是",
        "社保参保属地（代码）": "220100000000-吉林省长春市", "社保参保年月": "202701",
        "养老缴费基数": 6800, "社保参保状态": "0-未参保", "备注": "单486 组δ02",
    }

cap = {}

with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page()
    pg.on("pageerror", lambda e: errors.append(str(e)[:300]))
    pg.on("console", lambda m: console_errs.append(fmt_cmsg(m)) if m.type == "error" else None)
    pg.on("response", lambda r: bad_resp.append(f"{r.status} {r.url}") if r.status >= 400 else None)

    # ══════════ 4.1 公共第一步 ══════════
    @step_try(1, "页面打开①区+四页签")
    def s1():
        pg.goto(f"{BASE}/?tab=imports", wait_until="networkidle")
        pg.wait_for_timeout(2500)
        h4 = pg.locator("h4").first.inner_text()
        ok(1, "h4「① 单位 / 协议 / 结算单元…」在", "单位 / 协议 / 结算单元" in h4, f"h4={h4[:80]!r}")
        tabs = pg.locator(".el-tabs__item").evaluate_all("els => els.map(e => e.textContent.trim())")
        ok(1, "四页签齐全(新签60/更新15/续签9/新增保险13)",
           sum(1 for t in tabs if any(k in t for k in ("新签导入", "更新导入", "续签导入", "新增保险导入"))) == 4,
           f"tabs={tabs}")
        retry = pane(pg, "bp").locator("button", has_text="重试")
        ok(1, "无黄重试按钮(基础数据已载入)", retry.count() == 0 or not retry.first.is_visible())
        nkeys = pane(pg, "bp").locator("button").evaluate_all("els => els.map(e => e.textContent.trim())")
        ok(1, "键区四键+灰校验/提交(无批次)",
           "下载模板" in nkeys and "选择 Excel 上传并校验" in nkeys,
           f"keys={nkeys[:8]}")
        dis = {t: btn(pg, t, "提交").is_disabled() for t in ("bp", "bp2")}
        ok(1, "无批次时「校验」「提交」置灰", all(dis.values()), f"disabled={dis}")

    # 步5 故意不选三下拉直接点上传=门拦(先测: 此刻三下拉本就为空=同义)
    @step_try(5, "①区门拦")
    def s5():
        btn(pg, "bp", "选择 Excel 上传并校验").click()
        ts = toast_text(pg)
        hit = any("单位 / 派遣协议 / 结算单元都要先选" in t for t in ts)
        ok(5, "黄 toast 门拦(正常拦✅)", hit,
           f"toast={ts!r} 期望=单位 / 派遣协议 / 结算单元都要先选(东软弹窗公共参数, 透传批次行)",
           "✅" if hit else "🚨")
        shot(pg, "g02_s5_gate")

    @step_try(2, "选单位151")
    def s2():
        pick_plain(pg, "单位", opt_has="151", filter_text="151")
        got = sel_text(pg, "单位")
        ok(2, "单位选中 151(选项=编号+单位名)", "151" in got, f"picked={got!r}",
           "" if "151" in got else "⚠️")

    @step_try(3, "选协议58332")
    def s3():
        pick_plain(pg, "派遣协议", opt_has="58332")
        got = sel_text(pg, "派遣协议")
        ok(3, "协议选中 58332", "58332" in got, f"picked={got!r}", "" if "58332" in got else "⚠️")

    @step_try(4, "选结算单元37312")
    def s4():
        pick_plain(pg, "结算单元", opt_has="37312")
        got = sel_text(pg, "结算单元")
        ok(4, "结算单元选中 37312", "37312" in got, f"picked={got!r}", "" if "37312" in got else "⚠️")

    # ══════════ 4.2 新签导入页签(60列·主战役) ══════════
    tpl_bp = {}
    @step_try(6, "新签下载模板")
    def s6():
        fname, path = dl_template(pg, "bp", "bp")
        tpl_bp.update(name=fname, path=path)
        hs = tpl_headers(path, 4) if path else []
        ncol = sum(1 for v in hs if v not in (None, ""))
        ok(6, f"模板下载(文件名=sheet 名-导入模板.xlsx·列头第4行60列)", fname.endswith("-导入模板.xlsx") and ncol == 60,
           f"fname={fname!r} 列头行4列数={ncol} sheet={openpyxl.load_workbook(path).active.title if path else '-'}!r",
           "" if ncol == 60 else "⚠️")

    @step_try(7, "造2行样本xlsx")
    def s7():
        rows = [impnew_row("测试员工甲", ID018, "测001"), impnew_row("测试员工乙", ID019, "测002")]
        p = fill_tpl(tpl_bp["path"], 4, rows, f"{XDIR}/g02_d018d019_impnew_2rows.xlsx")
        ok(7, "2 行样本已造(自造 xlsx 落 work/ddcp486/xlsx/)", os.path.exists(p), f"path={p}")

    @step_try(8, "上传自动校验(一键流)")
    def s8():
        pane(pg, "bp").locator("#file_bp").set_input_files(f"{XDIR}/g02_d018d019_impnew_2rows.xlsx")
        log = wait_log(pg, "bp", "校验完成", 60)
        echo = pane(pg, "bp").locator("span", has_text="g02_d018d019_impnew_2rows")
        ok(8, "文件名回显+选完自动上传+自动校验(一键流·不用再点别的)",
           "g02_d018d019_impnew_2rows" in (echo.first.inner_text() if echo.count() else "") and "校验完成" in log,
           f"log={log[:200]!r}", "" if "校验完成" in log else "🚨")

    @step_try(9, "日志两段")
    def s9():
        log = read_log(pg, "bp")
        m1 = re.search(r"导入成功: 批次 (\d+), 流水号 (\d+)", log)
        m2 = re.search(r"校验完成: 共 (\d+) 行, (全部可提交|拒绝 (\d+) 行)", log)
        cap["bp_ace"] = m1.group(1) if m1 else ""
        ok(9, "日志=导入成功: 批次 N, 流水号 N + 校验完成: 共 2 行…",
           bool(m1) and bool(m2), f"ace={m1.group(1) if m1 else '-'} log={log[:260]!r}",
           "" if (m1 and m2) else "🚨")

    @step_try(10, "批次明细网格")
    def s10():
        h4s = pane(pg, "bp").locator("h4").evaluate_all("els => els.map(e => e.textContent.trim())")
        hb = [h for h in h4s if "批次明细" in h]
        rows = grid_rows(pg, "bp")
        tags = pane(pg, "bp").locator(".el-tag").evaluate_all("els => els.map(e => e.textContent.trim())")
        joined = " ‖ ".join(rows)
        barenum = [t for t in tags if t not in ("成功", "拒绝", "完成")]
        ok(10, f"批次明细 h4(表名·ace100)+行含两身份证+状态 tag 文案在册",
           bool(hb) and ID018 in joined and ID019 in joined and not barenum,
           f"h4={hb} rows={len(rows)} tags={tags} 首行={rows[0][:150] if rows else '-'}",
           "" if not barenum else "⚠️")
        ok(10, "原因列实拍(空=全过)", True, f"原因片段={[r.split('成功')[-1][:60] for r in rows][:2]}")
        shot(pg, "g02_s10_bpgrid")

    bad_p = ""
    @step_try(11, "全错Excel提交门")
    def s11():
        global bad_p
        rows = [{"姓名": "测试员工甲", "身份证号码": ID018[:-1]}]  # 身份证少一位
        bad_p = fill_tpl(tpl_bp["path"], 4, rows, f"{XDIR}/g02_d018_bad_shortid.xlsx")
        pane(pg, "bp").locator("#file_bp").set_input_files(bad_p)
        log = wait_log(pg, "bp", "校验完成", 60)
        rows_t = grid_rows(pg, "bp")
        red = [r for r in rows_t if "拒绝" in r]
        btn(pg, "bp", "提交").click()
        pg.wait_for_timeout(1200)
        ts = toast_text(pg)
        t_, m_ = box_open(pg, 1500)
        hit = any("没有符合条件的数据!" in t for t in ts)
        ok(11, "全错 Excel→网格红行+原因; 提交→黄 toast 没有符合条件的数据! 且不弹确认窗",
           len(red) >= 1 and hit and t_ is None,
           f"红行={len(red)} 原因={[r.split('拒绝')[-1][:80] for r in red]} toast={ts!r} 确认窗={t_!r}",
           "✅" if (hit and t_ is None) else "🚨")
        shot(pg, "g02_s11_gate")

    @step_try(12, "正确Excel提交确认窗")
    def s12():
        pane(pg, "bp").locator("#file_bp").set_input_files(f"{XDIR}/g02_d018d019_impnew_2rows.xlsx")
        wait_log(pg, "bp", "校验完成", 60)
        pg.wait_for_timeout(800)
        btn(pg, "bp", "提交").click()
        t_, m_ = box_open(pg, 8000)
        want_t, want_m1, want_m2 = "导入提交", "提交批次", "生成 AC01/TC90 待审行, 转新签审核台"
        ok(12, f"确认弹窗「导入提交」: 提交批次…(共 2 行…) + {want_m2}",
           t_ == want_t and want_m1 in (m_ or "") and want_m2 in (m_ or ""),
           f"title={t_!r} msg={m_!r}", "" if (t_ == want_t and want_m2 in (m_ or "")) else "⚠️")
        shot(pg, "g02_s12_confirm")

    @step_try(13, "提交完成")
    def s13():
        box_confirm(pg)
        ts = toast_text(pg, 20000)
        log = read_log(pg, "bp")
        rows = grid_rows(pg, "bp")
        tags = pane(pg, "bp").locator(".el-tag").evaluate_all("els => els.map(e => e.textContent.trim())")
        hit = any("提交完成" in t for t in ts)
        gray = "完成" in tags
        ok(13, "绿 toast 提交完成+日志追加 提交完成…转【新签审核台】+状态列变灰完成",
           hit and "转【新签审核台】" in log and gray,
           f"toast={ts!r} log尾={log[-160:]!r} tags={tags}", "" if (hit and gray) else "🚨")
        shot(pg, "g02_s13_submitted")

    @step_try(14, "审核台待审行核对")
    def s14():
        pg.goto(f"{BASE}/?tab=audit", wait_until="networkidle")
        pg.wait_for_timeout(3000)
        lab_input(pg, "身份证").fill(ID018)
        pg.locator("#pane-tdbd button", has_text="查询").first.click()
        pg.wait_for_timeout(2500)
        rows = pg.locator("#pane-tdbd .el-table__row").evaluate_all(
            "els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")
        hit = [r for r in rows if ID018 in r]
        ok(14, "审核台有该员工待审行(标志=提交未审核)",
           len(hit) >= 1 and any("提交未审核" in r for r in hit),
           f"命中行={hit[:2]}", "" if hit else "🚨")
        shot(pg, "g02_s14_audit_pending")

    # 前置腿(指导书02 §3 前置 A: 审核台过审→生效合同 atb90r=3; 本组自造员工·只审自己段)
    @step_try("14b", "前置: 批量审核通过×2")
    def s14b():
        for idc in (ID018, ID019):
            lab_input(pg, "身份证").fill(idc)
            pg.locator("#pane-tdbd button", has_text="查询").first.click()
            pg.wait_for_timeout(2200)
            row = pg.locator("#pane-tdbd .el-table__row").first
            if not row.count():
                ok("14b", f"前置过审 {idc[-4:]}: 行没查到", False, "grid 空", "🚨"); continue
            row.locator(".el-checkbox").first.click()
            pg.wait_for_timeout(400)
            pg.locator("#pane-tdbd button", has_text="批量审核通过").first.click()
            t_, m_ = box_open(pg)
            ok("14b", f"前置过审 {idc[-4:]}: confirm「确认全部审核通过?」", m_ and "确认全部审核通过" in m_,
               f"title={t_!r} msg={m_!r}")
            box_confirm(pg)
            ts = toast_text(pg, 15000)
            ok("14b", f"前置过审 {idc[-4:]}: 绿 toast 审核保存成功！", any("审核保存成功" in t for t in ts),
               f"toast={ts!r}", "" if any("审核保存成功" in t for t in ts) else "🚨")
        lab_input(pg, "身份证").fill(ID018)
        pg.locator("#pane-tdbd button", has_text="查询").first.click()
        pg.wait_for_timeout(2200)
        rows = pg.locator("#pane-tdbd .el-table__row").evaluate_all(
            "els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")
        ok("14b", "过审后标志列=审核通过(库面金标准 TC90 atb90r=3+TB91 atb912=3)",
           any("审核通过" in r for r in rows), f"rows={[r[:120] for r in rows][:2]}",
           "" if any("审核通过" in r for r in rows) else "🚨")
        shot(pg, "g02_s14b_approved")

    # ══════════ 4.3 更新导入(15列·需生效合同) ══════════
    tpl_bp2 = {}
    @step_try(15, "更新页签+模板")
    def s15():
        pg.goto(f"{BASE}/?tab=imports", wait_until="networkidle")
        pg.wait_for_timeout(2500)
        pick_plain(pg, "单位", opt_has="151", filter_text="151")
        pick_plain(pg, "派遣协议", opt_has="58332")
        pick_plain(pg, "结算单元", opt_has="37312")
        tr = f"{sel_text(pg,'单位')}/{sel_text(pg,'派遣协议')}/{sel_text(pg,'结算单元')}"
        ok(15, "①区三下拉=员工合同三元组 151/58332/37312",
           all(k in tr for k in ("151", "58332", "37312")), f"triple={tr}")
        pg.locator(".el-tabs__item", has_text="更新导入").click()
        pg.wait_for_timeout(600)
        fname, path = dl_template(pg, "bp2", "bp2")
        tpl_bp2.update(name=fname, path=path)
        hs = tpl_headers(path, 4) if path else []
        ncol = sum(1 for v in hs if v not in (None, ""))
        want = ["姓名", "公民身份证号码", "联系电话", "员工号", "部门", "岗位", "是否存在职业病危害",
                "是否个人社保单位承担", "单位服务费月标准（元/人）", "个人承担服务费月标准（元/人）",
                "是否参加工会", "工会会费扣除", "证件有效期", "工资帐号", "发放银行"]
        ok(15, f"更新模板=人才派遣员工合同更新表-导入模板.xlsx·第4行15列(列头与 V9 种子一致)",
           fname == "人才派遣员工合同更新表-导入模板.xlsx" and ncol == 15 and hs[:15] == want,
           f"fname={fname!r} cols={ncol} 实头={[str(v) for v in hs[:15]]}",
           "" if (ncol == 15 and hs[:15] == want) else "⚠️")

    @step_try(16, "更新上传校验")
    def s16():
        p = fill_tpl(tpl_bp2["path"], 4, [
            {"姓名": "测试员工甲", "公民身份证号码": ID018, "联系电话": "13900000001"}],
            f"{XDIR}/g02_d018_update_phone.xlsx")
        pane(pg, "bp2").locator("#file_bp2").set_input_files(p)
        log = wait_log(pg, "bp2", "校验完成", 60)
        ok(16, "更新路一键流: 导入成功+校验完成: 共 1 行…",
           "导入成功" in log and "校验完成" in log, f"log={log[:200]!r}",
           "" if "校验完成" in log else "🚨")

    @step_try(17, "更新提交落账")
    def s17():
        btn(pg, "bp2", "提交").click()
        t_, m_ = box_open(pg)
        ok(17, "确认弹窗文案=…提交后: 直接落账合同表", m_ and "直接落账合同表" in m_,
           f"title={t_!r} msg={m_!r}")
        box_confirm(pg)
        ts = toast_text(pg, 20000)
        log = read_log(pg, "bp2")
        ok(17, "更新路提交完成(绿 toast+日志)", any("提交完成" in t for t in ts) and "提交完成" in log,
           f"toast={ts!r} log={log[-120:]!r}", "" if any("提交完成" in t for t in ts) else "🚨")

    @step_try(18, "更新生效核对(audit 弹窗回显)")
    def s18():
        pg.goto(f"{BASE}/?tab=audit", wait_until="networkidle")
        pg.wait_for_timeout(2800)
        lab_input(pg, "身份证").fill(ID018)
        pg.locator("#pane-tdbd button", has_text="查询").first.click()
        pg.wait_for_timeout(2200)
        pg.locator("#pane-tdbd .el-table__row").first.dblclick()
        pg.wait_for_timeout(3000)
        dlg = pg.locator(".el-dialog:visible").first
        vis = dlg.count() > 0
        ph = dlg_val(pg, "联系电话", r"\s*([0-9]{11})") if vis else "(无弹窗)"
        ok(18, "员工查询腿(audit 单笔回显窗=描述表·联系电话回显): 联系电话=13900000001",
           vis and ph == "13900000001", f"dlg={vis} 联系电话={ph!r}",
           "" if ph == "13900000001" else "⚠️")
        shot(pg, "g02_s18_phone_echo")
        if pg.locator(".el-dialog:visible .el-dialog__headerbtn").count():
            pg.locator(".el-dialog:visible .el-dialog__headerbtn").first.click()
            pg.wait_for_timeout(500)

    # ══════════ 4.4 续签导入(9列) ══════════
    tpl_bp3 = {}
    @step_try(19, "续签页签+模板")
    def s19():
        pg.goto(f"{BASE}/?tab=imports", wait_until="networkidle")
        pg.wait_for_timeout(2500)
        pick_plain(pg, "单位", opt_has="151", filter_text="151")
        pick_plain(pg, "派遣协议", opt_has="58332")
        pick_plain(pg, "结算单元", opt_has="37312")
        pg.locator(".el-tabs__item", has_text="续签导入").click()
        pg.wait_for_timeout(600)
        fname, path = dl_template(pg, "bp3", "bp3")
        tpl_bp3.update(name=fname, path=path)
        hs = [str(v) for v in tpl_headers(path, 4)] if path else []
        want = ["姓名", "公民身份证号码", "联系电话", "员工号", "部门", "岗位", "合同类别", "合同开始日期", "合同终止日期"]
        ok(19, f"续签模板=人才派遣员工合同续签表-导入模板.xlsx·第4行9列", fname.endswith("-导入模板.xlsx") and hs == want,
           f"fname={fname!r} cols={len([v for v in hs if v])} 实头={hs}",
           "" if hs == want else "⚠️")

    @step_try(20, "续签上传校验")
    def s20():
        p = fill_tpl(tpl_bp3["path"], 4, [{
            "姓名": "测试员工甲", "公民身份证号码": ID018, "合同类别": "1-固定期限",
            "合同开始日期": "2028-12-01", "合同终止日期": "2030-12-01"}],
            f"{XDIR}/g02_d018_renew.xlsx")
        pane(pg, "bp3").locator("#file_bp3").set_input_files(p)
        log = wait_log(pg, "bp3", "校验完成", 60)
        rows = grid_rows(pg, "bp3")
        red = [r for r in rows if "拒绝" in r]
        ok(20, "续签路一键流走完(拒绝行原因照记)",
           "校验完成" in log, f"log={log[:220]!r} 红行原因={[r.split('拒绝')[-1][:80] for r in red]}",
           "" if "校验完成" in log else "🚨")

    @step_try(21, "续签提交+核对腿")
    def s21():
        btn(pg, "bp3", "提交").click()
        pg.wait_for_timeout(1200)
        ts_pre = toast_text(pg, 1500)
        if any("没有符合条件的数据!" in t for t in ts_pre):
            ok(21, "续签提交被门拦(没有符合条件的数据!·校验全拒时=正常拦)", True,
               f"toast={ts_pre!r}", "✅"); return
        t_, m_ = box_open(pg)
        ok(21, "续签确认弹窗(直接落账合同表)", m_ and "直接落账合同表" in m_, f"msg={m_!r}")
        box_confirm(pg)
        ts = toast_text(pg, 20000)
        ok(21, "续签提交完成 toast", any("提交完成" in t for t in ts), f"toast={ts!r}",
           "" if any("提交完成" in t for t in ts) else "🚨")
        # 核对腿(经 audit 单笔回显窗: 合同终止日期/签订类型)
        pg.goto(f"{BASE}/?tab=audit", wait_until="networkidle")
        pg.wait_for_timeout(2800)
        lab_input(pg, "身份证").fill(ID018)
        pg.locator("#pane-tdbd button", has_text="查询").first.click()
        pg.wait_for_timeout(2200)
        pg.locator("#pane-tdbd .el-table__row").first.dblclick()
        pg.wait_for_timeout(3000)
        dlg = pg.locator(".el-dialog:visible").first
        end_d = dlg_val(pg, "合同终止日期", r"\s*(\d{4}-\d{2}-\d{2})") if dlg.count() else "(无弹窗)"
        sign_t = dlg_val(pg, "合同签订类型", r"\s*([^\n ]+)") if dlg.count() else "(无弹窗)"
        ok(21, "续签落账核对: 合同终止日期=2030-12-01(签订类型列照记)",
           end_d == "2030-12-01", f"终止={end_d!r} 签订类型={sign_t!r}",
           "" if end_d == "2030-12-01" else "⚠️")
        shot(pg, "g02_s21_renew_echo")
        if pg.locator(".el-dialog:visible .el-dialog__headerbtn").count():
            pg.locator(".el-dialog:visible .el-dialog__headerbtn").first.click()
            pg.wait_for_timeout(500)

    # ══════════ 4.5 新增保险导入(13列) ══════════
    tpl_bp4 = {}
    @step_try(22, "新增保险页签+模板")
    def s22():
        pg.goto(f"{BASE}/?tab=imports", wait_until="networkidle")
        pg.wait_for_timeout(2500)
        pick_plain(pg, "单位", opt_has="151", filter_text="151")
        pick_plain(pg, "派遣协议", opt_has="58332")
        pick_plain(pg, "结算单元", opt_has="37312")
        pg.locator(".el-tabs__item", has_text="新增保险导入").click()
        pg.wait_for_timeout(600)
        fname, path = dl_template(pg, "bp4", "bp4")
        tpl_bp4.update(name=fname, path=path)
        hs = [str(v) for v in tpl_headers(path, 4)] if path else []
        want = ["姓名", "公民身份证号码", "合同开始日期", "社保参保属地", "社保参保年月", "养老缴费基数",
                "医保参保属地", "医保参保年月", "医保缴费基数", "公积金参保属地", "公积金参保年月",
                "公积金比例（%）", "公积金缴费基数"]
        ok(22, f"新增保险模板=人才派遣员工新增保险表-导入模板.xlsx·第4行13列",
           fname.endswith("-导入模板.xlsx") and hs == want,
           f"fname={fname!r} 实头={hs}", "" if hs == want else "⚠️")

    @step_try(23, "新增保险上传校验")
    def s23():
        p = fill_tpl(tpl_bp4["path"], 4, [{
            "姓名": "测试员工甲", "公民身份证号码": ID018, "合同开始日期": "2026-11-01",
            "社保参保属地": "2201-长春市", "社保参保年月": "202701", "养老缴费基数": 6800,
            "医保参保属地": "2201-长春市", "医保参保年月": "202701", "医保缴费基数": 6800,
            "公积金参保属地": "2201-长春市", "公积金参保年月": "202701",
            "公积金比例（%）": "12:12-单位12%个人12%", "公积金缴费基数": 6800}],
            f"{XDIR}/g02_d018_addins.xlsx")
        pane(pg, "bp4").locator("#file_bp4").set_input_files(p)
        log = wait_log(pg, "bp4", "校验完成", 60)
        rows = grid_rows(pg, "bp4")
        red = [r for r in rows if "拒绝" in r]
        tags = pane(pg, "bp4").locator(".el-tag").evaluate_all("els => els.map(e => e.textContent.trim())")
        ok(23, "新增保险路一键流(通过→绿; 拒绝→原因照记)",
           "校验完成" in log, f"log={log[:200]!r} tags={tags} 原因={[r.split('拒绝')[-1][:100] for r in red]}",
           "" if "校验完成" in log else "🚨")
        if "校验完成" in log and all("拒绝" not in t for t in tags):
            note("用例缺陷", 22, "指导书 4.5 数据卡填法「属地 220100000000-吉林省长春市」被引擎拒"
                 "(首跑实拍拒因=【医保参保属地】格式不正确|【公积金参保属地】格式不正确·aa12 带后缀"
                 "00000000 拼 12 位区划, 12 位前缀拼成 20 位必落空=TdbpImportCases.kt:1494/1507/1520); "
                 "改 4 位前缀「2201-长春市」过(V7 种子历史真值同形). 指导书数据卡与引擎实收格式不符=用例缺陷")

    @step_try(24, "新增保险提交")
    def s24():
        btn(pg, "bp4", "提交").click()
        pg.wait_for_timeout(1200)
        ts_pre = toast_text(pg, 1500)
        if any("没有符合条件的数据!" in t for t in ts_pre):
            ok(24, "新增保险提交被门拦(校验全拒=正常拦)", True, f"toast={ts_pre!r}", "✅"); return
        t_, m_ = box_open(pg)
        ok(24, "确认弹窗(直接落账合同表)", m_ and "直接落账合同表" in m_, f"msg={m_!r}")
        box_confirm(pg)
        ts = toast_text(pg, 20000)
        log = read_log(pg, "bp4")
        ok(24, "新增保险提交完成 toast+日志", any("提交完成" in t for t in ts) and "提交完成" in log,
           f"toast={ts!r} log={log[-120:]!r}", "" if any("提交完成" in t for t in ts) else "🚨")

    # ══════════ 4.6 Console ══════════
    ok(25, "F12 Console 全程零红字", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={len(console_errs)} {console_errs[:6]} pageerror={errors[:3]}",
       "🚨" if (console_errs or errors) else "✅")
    if bad_resp:
        ok(25, "HTTP 4xx/5xx 响应记录(辅助判定)", False, f"bad_resp={bad_resp[:8]}", "🚨")

    b.close()

print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
print(f"== IDS == 甲={ID018} 乙={ID019}")
if cap:
    print("== CAPTURED ==", json.dumps(cap, ensure_ascii=False))
print("== FINDINGS ==")
for lv, st, txt in FINDINGS:
    print(f"  [{lv}] 步{st} {txt}")
if console_errs:
    print("== CONSOLE_ERRORS ==")
    for c in console_errs:
        print("  ", c)
sys.exit(0 if NF == 0 else 1)
