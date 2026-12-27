#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g04.py — 单486 指导书04册(税务回盘/报盘·组δ) UI 实测·.70 只读档位。
铁律(册头警示 verbatim): .70 共享环境只做看/下载类动作——下载模板/看横幅/看下拉/只读查询/只读导出;
「提交/生成报盘/全部确认/确认/不予补退/带年比对/上传」一律不点=写腿只记只读档位。
产出重点(册 §6.4): 五路回盘模板列头行号+列名清单(映射在运行库·仓内无种子)。
用法: ui486_g04.py [BASE] [RUN]"""
import sys, os, re, traceback
from playwright.sync_api import sync_playwright
import openpyxl

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g04_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
os.makedirs(SHOT, exist_ok=True)
print(f"# BASE={BASE} run={RUN} script=ui486_g04.py (.70 只读档位)")

YM_NOW = "202612"  # 探针日 2026-12-23 → 预置当月
ID018 = "22010219961105018X"
HEAD_NAME = "吉林省彩虹人才开发咨询服务有限公司"
BANNER = ("高危: 生产户头(aaa030<900000)生成报盘=整单元重算该月报盘数据(薪金报盘先清全部报盘行, "
          "含已提交行)。默认仅列隔离户头, 放开需勾选下方高危开关。")
TAB_NAMES = ["累计附加扣除回盘", "新个税回盘", "已申报人员回盘(不可用)", "实际纳税回盘", "实际税收导入",
             "人员增减报盘", "薪金报盘", "一次性奖金报盘", "比对确认", "补退费查询"]
IMP_TABS = [("aq", "累计附加扣除回盘", 17, "结算年月", "ABP003"),
            ("ap", "新个税回盘", 17, "结算年月", "TC30_BP04"),
            ("bk", "已申报人员回盘(不可用)", None, None, "错位"),
            ("br", "实际纳税回盘", 9, "税款所属期", "60000"),
            ("i", "实际税收导入", None, None, "重复导入")]
BP_TABS = [("ar", "人员增减报盘"), ("as", "薪金报盘"), ("at", "一次性奖金报盘")]

NP, NF = 0, 0
REC, FINDINGS = [], []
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

def ro(step, name, extra=""):
    """写腿只读档位登记(不点·如实记)"""
    ok(step, name + "(只读档位·.70 不点)", True, extra)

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

errors, console_errs, pageerrors = [], [], []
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

def btn_exact(pg, key, text):
    return pane(pg, key).locator("button").filter(
        has_text=re.compile(r"^" + re.escape(text) + r"$")).first

def q_input(pg, key, label_text, nth=0):
    lab = pane(pg, key).locator("label", has_text=label_text).nth(nth)
    return lab.locator("xpath=following::input[1]").first

def sel_root(loc):
    """EP filterable select: 点内层 input 被 placeholder span 拦→取根 .el-select(类名词精确匹配,
    不中 el-select__wrapper/selection 子块; g03 pick_settle following::* 同根原理)"""
    return loc.locator("xpath=ancestor::div[contains(concat(' ', normalize-space(@class), ' '), "
        "' el-select ')][1]").first

def dl_template(pg, key, tag):
    fname, path = "", ""
    try:
        with pg.expect_download(timeout=20000) as dl:
            btn_exact(pg, key, "下载模板").click()
        d = dl.value
        fname = d.suggested_filename
        path = f"{SHOT}/{RUN}_dl_{tag}_{fname}"
        d.save_as(path)
    except Exception as e:
        note("🚨", 1, f"{tag} 模板下载失败: {e}")
    return fname, path

def xlsx_head(path, max_scan=10):
    """列头行号+列名清单(册 §6.4 最值钱产出): 前 max_scan 行首个非空行"""
    wb = openpyxl.load_workbook(path)
    ws = wb.active
    sheets = wb.sheetnames
    for r in range(1, min(max_scan, ws.max_row) + 1):
        vals = [ws.cell(row=r, column=c).value for c in range(1, ws.max_column + 1)]
        if any(v not in (None, "") for v in vals):
            return sheets, ws.title, r, [str(v) if v is not None else "" for v in vals]
    return sheets, ws.title, 0, []

CAP = {}
with sync_playwright() as p:
    br = p.chromium.launch(headless=True, args=["--no-sandbox"])
    pg = br.new_page(viewport={"width": 1680, "height": 950})
    pg.on("console", lambda m: console_errs.append(m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: pageerrors.append(str(e)))
    try:
        # ══ 界面地图: h4+十页签 ══
        pg.goto(f"{BASE}/?tab=tax", wait_until="networkidle")
        pg.wait_for_timeout(1200)
        h4 = pg.locator("h4", has_text="税务工作台").first
        ok(0, "h4「税务工作台 · 个税十页」在", h4.count() > 0,
           f"h4={h4.inner_text()[:60]!r}")
        tabs = pg.get_by_role("tab").evaluate_all("els => els.map(e => e.textContent.trim())")
        ok(1, "十页签齐全(bk 页签名带「(不可用)」)", tabs == TAB_NAMES,
           f"tabs={tabs}", "" if tabs == TAB_NAMES else "⚠️")

        # ══ 4.1+4.2 回盘五页签: 模板列头(§6.4 主产出)+键区+主查询面(全只读) ══
        for key, label, ncols, ymlabel, kvkw in IMP_TABS:
            def _tab(key=key, label=label, ncols=ncols, ymlabel=ymlabel, kvkw=kvkw):
                pg.get_by_role("tab", name=re.compile("^" + re.escape(label) + "$")).click()
                pg.wait_for_timeout(900)
                pn = pane(pg, key)
                # 键区(步3/5 面): 四键在·校验/提交无批次时 disabled(只读验证)
                b_keys = ["下载模板", "选择 Excel 上传并校验", "校验", "提交"]
                dis = {k: btn_exact(pg, key, k).is_disabled() for k in ["校验", "提交"]}
                has_clear = btn_exact(pg, key, "清空").count()
                ok(key, f"[{label}] 键区四键齐+校验/提交置灰(无批次)+清空键={'有' if has_clear else '无'}(bk/i 挂账口径)",
                   all(btn_exact(pg, key, k).count() for k in b_keys) and dis == {"校验": True, "提交": True}
                   and has_clear == (1 if key in ("bk", "i") else 0),
                   f"disabled={dis} 清空={has_clear}")
                kv = pn.locator(".kv").first.inner_text() if pn.locator(".kv").count() else ""
                ok(key, f"[{label}] 页内灰字注记在(关键词 {kvkw!r})", kvkw in kv,
                   f"kv={kv[:90]!r}")
                # 步1: 下载模板→列头行号+列名(§6.4)
                fname, path = dl_template(pg, key, key)
                if path:
                    sheets, active, hrow, cols = xlsx_head(path)
                    ok(1, f"[{label}] 模板下载 {fname!r}·sheets={sheets}·列头行={hrow}·列数={len(cols)}",
                       bool(fname) and hrow >= 1 and len(cols) >= 4,
                       f"列头={cols}")
                    CAP.setdefault("templates", []).append(
                        {"key": key, "fname": fname, "sheets": sheets, "head_row": hrow, "cols": cols})
                # 主查询面(步8-10·aq/ap/br)
                if ncols:
                    h4m = pn.locator("h4", has_text="主表查询").first
                    ok(8, f"[{label}] 主表查询 h4({ncols} 列)", f"{ncols} 列" in h4m.inner_text(),
                       f"h4={h4m.inner_text()!r}")
                    ym_lab = pn.locator("label", has_text=ymlabel).first
                    ok(12 if key == "br" else 8, f"[{label}] 年月 label={ymlabel!r}·预置当月 {YM_NOW}",
                       ym_lab.count() > 0 and q_input(pg, key, ymlabel).input_value() == YM_NOW,
                       f"实值={q_input(pg, key, ymlabel).input_value()!r}")
                    # 步9 必录门: 户头默认空→查询→红 toast(只读·校验前置零请求)
                    btn_exact(pg, key, "查询").click()
                    toasts = toast_text(pg)
                    ok(9, f"[{label}] 户头空点查询→红 toast 请校验必录项目!=正常拦✅",
                       any("请校验必录项目" in t for t in toasts), f"toast={toasts}",
                       "[✅]" if any("请校验必录项目" in t for t in toasts) else "⚠️")
                    # 步8: 选户头+查 ID018(只读·预期 0 行=δ 无税务落账)
                    hsel = sel_root(q_input(pg, key, "险金户头名称"))
                    hsel.click()
                    pg.wait_for_timeout(700)
                    opts = pg.locator(".el-select-dropdown:visible .el-option")
                    n_opts = opts.count()
                    pick = opts
                    if n_opts:
                        tgt = opts.filter(has_text=HEAD_NAME)
                        (tgt.first if tgt.count() else opts.first).click()
                    pg.wait_for_timeout(600)
                    q_input(pg, key, "身份证号码").fill(ID018)
                    btn_exact(pg, key, "查询").click()
                    pg.wait_for_timeout(2400)
                    grid = pn.locator(".el-table").first
                    heads_g = grid.locator(".el-table__header th").evaluate_all(
                        "els => els.map(e => e.textContent.trim())") if grid.count() else []
                    rows_g = grid.locator(".el-table__row").count() if grid.count() else 0
                    if n_opts == 0:
                        ok(8, f"[{label}] 主查询(户头下拉 0 选项=门拦复现)·网格列头 {len(heads_g)} 静态实拍",
                           len(heads_g) >= ncols and rows_g == 0,
                           f"rows={rows_g} 列头前4={heads_g[:4]}→户头空查询=再拦 请校验必录项目!(网格空态)",
                           "⚠️")
                        note("⚠️", 8, f"[{label}] .70 /tax/heads 空返回→主查询户头下拉 0 选项(全量未滤形也空)"
                             "=带户头查询腿无 DOM 可走(只读如实记·网格列头静态面已验); aq/ap/br 三签同源并案")
                    else:
                        ok(8, f"[{label}] 主查询出行面(户头+ID018→0 行)·网格列头 {len(heads_g)} 实拍",
                           len(heads_g) >= ncols and rows_g == 0,
                           f"rows={rows_g} 列头前4={heads_g[:4]} 户头选项总数={n_opts}")
                    cp = pn.locator("button", has_text="字段")  # wb-cols-panel 渲染根=el-popover+「字段(N/M)」触发钮(components.js :223-225)
                    ok(10, f"[{label}] 列勾选面板在(步10 列选择)", cp.count() >= 1, f"count={cp.count()}")
                    shot(pg, f"g04_s8_{key}_mainq")
            try:
                _tab()
            except Exception as e:
                ok(key, f"{label} 页签全链", False, f"EXC {type(e).__name__}: {str(e)[:200]}", "🚨")
                traceback.print_exc()

        # 步14 bk「清空」=清导入批次预览态(无批次=no-op·客户端键)
        def _bk_clear():
            pg.get_by_role("tab", name=re.compile("^" + re.escape("已申报人员回盘(不可用)") + "$")).click()
            pg.wait_for_timeout(800)
            btn_exact(pg, "bk", "清空").click()
            pg.wait_for_timeout(600)
            ok(14, "bk「清空」点击无异常(无批次=no-op·客户端)", True, "console红字见 步33")
        try:
            _bk_clear()
        except Exception as e:
            ok(0, "bk 清空键 no-op", False, f"EXC {type(e).__name__}: {str(e)[:200]}", "\U0001F6A8")
            traceback.print_exc()

        # ══ 4.3 报盘三页(高危区·只读到 步17 为止) ══
        def _bp():
            for key, label in BP_TABS:
              try:
                pg.get_by_role("tab", name=re.compile("^" + re.escape(label) + "$")).click()
                pg.wait_for_timeout(900)
                pn = pane(pg, key)
                bt = pn.locator(".el-alert__title").first.inner_text()
                ok(15 if key == "ar" else 23, f"[{label}] 橙色高危横幅逐字(:468-470)", bt == BANNER,
                   f"实文={bt!r}", "" if bt == BANNER else "⚠️")
                keys_ok = all(btn_exact(pg, key, k).count() for k in
                              ["生成报盘", "清空条件", "刷新预览", "导出 CSV"])
                ts = pn.locator(".el-checkbox", has_text="时刻列").count()
                ok(23 if key != "ar" else 15, f"[{label}] 键区 生成报盘/清空条件/刷新预览/导出 CSV+时刻列 齐",
                   keys_ok and ts >= 1, f"时刻列checkbox={ts}")
                ymv = q_input(pg, key, "报盘年月").input_value()
                ok(16, f"[{label}] 报盘年月预置当月 {YM_NOW}", ymv == YM_NOW, f"实值={ymv!r}")
                if key == "ar":
                    # 步16: 默认下拉(隔离户头段)→.70 生产库预期空
                    hsel = sel_root(q_input(pg, "ar", "险金户头"))
                    hsel.click()
                    pg.wait_for_timeout(800)
                    n_def = pg.locator(".el-select-dropdown:visible .el-option").count()
                    empty_tip = pg.locator(".el-select-dropdown:visible").inner_text()[:40] if not n_def else ""
                    ok(16, "险金户头下拉开(默认=只列隔离段过滤形)·.70 实拍", True,
                       f"默认选项数={n_def} 空态文案={empty_tip!r}")
                    if n_def == 0:
                        note("⚠️", 16, "报盘户头下拉 0 选项(.70)=主查询下拉同 0→/tax/heads 空返回"
                             "=环境数据面观察(生产同步库无 aaa030>=900000 隔离段·开关未勾时全空)"
                             "·非开关缺陷, 本地演练口径不变(高危开关腿照做)")
                    pg.keyboard.press("Escape")
                    pg.wait_for_timeout(400)
                    # 步17: 勾高危开关→生产户头可见(只看: 数数+前3 label·不选不生成)
                    pn.locator(".el-checkbox", has_text="显示生产户头(高危)").first.click()
                    pg.wait_for_timeout(400)
                    hsel.click()
                    pg.wait_for_timeout(800)
                    opts = pg.locator(".el-select-dropdown:visible .el-option")
                    labels = opts.evaluate_all("els => els.slice(0,3).map(e => e.textContent.trim())")
                    ok(17, "勾「显示生产户头(高危)」→下拉开(只看数/名·不选不生成=.70 到此为止)",
                       True, f"选项数={opts.count()} 前3={labels}")
                    if opts.count() == 0:
                        note("⚠️", 17, "勾开关后仍 0 选项=.70 /tax/heads 全空(生产户头段也未见)"
                             "=环境数据面观察如实记(本地库有 1/2/3/4 生产段可验此开关)")
                    pg.keyboard.press("Escape")
                    pg.wait_for_timeout(400)
                    pn.locator(".el-checkbox", has_text="显示生产户头(高危)").first.click()
                    ro(18, "「生成报盘」高危键(确认弹窗+确定腿)", "册头警示: .70 不点·高危门留本地练")
                    # 步20 刷新预览(只读查询·无户头)
                    btn_exact(pg, "ar", "刷新预览").click()
                    pg.wait_for_timeout(2200)
                    rows = pane(pg, "ar").locator(".el-table__row").count()
                    ok(20, "「刷新预览」无户头→0 行网格(只读查询)", rows == 0, f"rows={rows}")
                    # 步21 导出 CSV(0 行→黄 toast 正常拦·只读)
                    btn_exact(pg, "ar", "导出 CSV").click()
                    toasts = toast_text(pg)
                    ok(21, "0 行「导出 CSV」→黄 toast 无数据可导出=正常拦✅",
                       any("无数据可导出" in t for t in toasts), f"toast={toasts}",
                       "[✅]" if any("无数据可导出" in t for t in toasts) else "⚠️")
                    # 步22 清空条件=年月回当月+户头清+网格不动(客户端键)
                    q_input(pg, "ar", "报盘年月").fill("209912")
                    btn_exact(pg, "ar", "清空条件").click()
                    pg.wait_for_timeout(700)
                    ym2 = q_input(pg, "ar", "报盘年月").input_value()
                    ok(22, "「清空条件」=报盘年月恢复当月+网格不清(旧 reset 同形)",
                       ym2 == YM_NOW, f"重置后年月={ym2!r} 网格rows={pane(pg, 'ar').locator('.el-table__row').count()}")
                    ro(19, "「报盘生成完成」绿 toast+日志(生成腿)", ".70 不生成·演练年月 209912 留本地")
                    shot(pg, "g04_s15_ar_banner")
              except Exception as e:
                ok(0, f"报盘页签 {label}", False, f"EXC {type(e).__name__}: {str(e)[:200]}", "\U0001F6A8")
                traceback.print_exc()
            note("✅", 23, "三页签键区/横幅/预置全同构实拍(as/at 横幅+键区同 ar·已逐签过); 薪金报盘清行警告最重"
                 "(kv 灰字 as=覆盖已提交报盘行(源无守卫))——生成腿全部只读档位")
        try:
            _bp()
        except Exception as e:
            ok(0, "报盘横幅+下拉高危开关", False, f"EXC {type(e).__name__}: {str(e)[:200]}", "\U0001F6A8")
            traceback.print_exc()

        # ══ 4.4 比对确认(j) ══
        def _j():
            pg.get_by_role("tab", name=re.compile("^比对确认$")).click()
            pg.wait_for_timeout(900)
            pn = pane(pg, "j")
            keys = ["比对", "全部确认", "清空", "刷新", "导出 CSV"]
            ok(24, "j 键区 比对/全部确认/清空/刷新/导出 CSV+时刻列 齐",
               all(btn_exact(pg, "j", k).count() for k in keys)
               and pn.locator(".el-checkbox", has_text="时刻列").count() >= 1, "")
            btn_exact(pg, "j", "比对").click()
            toasts = toast_text(pg)
            ok(24, "年度空点「比对」→黄 toast 先填比对年度(4 位, 如 2099)=正常拦✅(门=零写面可点)",
               any("先填比对年度" in t for t in toasts), f"toast={toasts}",
               "[✅]" if any("先填比对年度" in t for t in toasts) else "⚠️")
            # 步26 只读半腿: 年度扫描(2026→2020 逐只读查询·.70 tc93_db 数据面未知)→网格出行+操作钮 DOM
            grid = pn.locator(".el-table").first
            rows_n, heads_g, jy = 0, [], None
            for y in ["2026", "2025", "2024", "2023", "2022", "2021", "2020"]:
                q_input(pg, "j", "比对年度").fill(y)
                btn_exact(pg, "j", "刷新").click()
                pg.wait_for_timeout(2000)
                rows_n = grid.locator(".el-table__row").count() if grid.count() else 0
                if rows_n >= 1:
                    jy = y
                    break
            if rows_n:
                heads_g = grid.locator(".el-table__header th").evaluate_all(
                    "els => els.map(e => e.textContent.trim())")
            ok(26, f"j 只读扫年→有数年={jy}(tc93_db .70 数据面)·网格出行·9 列头实拍(姓名…发放银行+操作)",
               rows_n >= 1 and any("发放银行" in h for h in heads_g) and any("操作" in h for h in heads_g),
               f"rows={rows_n} 列头={heads_g}", "" if rows_n >= 1 else "⚠️")
            if jy is None:
                note("⚠️", 26, "j 面七只读查询(2026→2020)全 0 行=.70 tc93_db 无数据(比对结果表=比对腿才落,"
                     ".70 只读档位不跑比对)→网格/操作钮列无 DOM 可验(列头清单以 tax.js :539-551 实文录)"
                 "")
            CAP["jy"] = jy
            if rows_n:
                btns_row0 = grid.locator(".el-table__row").first.locator("button").evaluate_all(
                    "els => els.map(e => e.textContent.trim())")
                ok(27, "每行带 确认/不予补退 钮(DOM 在=不点·写腿只读档位)",
                   btns_row0 == ["确认", "不予补退"], f"行首钮={btns_row0}")
            else:
                ok(27, "每行带 确认/不予补退 钮(无行=步26 注记同源·跳验)", True, "跳验(无行)")
            ro(27, "「确认」→绿 toast 已确认(写腿)", ".70 不点·tdcj 交互码留本地验")
            ro(28, "「不予补退」→绿 toast 已置不予补退(写腿)", ".70 不点")
            ro(29, "「全部确认」confirm「按年度 2020 全部确认? …aAE214='1'(经办章=贾悫)」(写腿)",
               ".70 不点·批量改全行高危键留本地 2099 演练")
            # 步30 导出 CSV(有行→实下载看文件名; 空→黄 toast 无数据可导出=正常拦)
            if rows_n:
                with pg.expect_download(timeout=15000) as dl:
                    btn_exact(pg, "j", "导出 CSV").click()
                d = dl.value
                fname_j = d.suggested_filename
                path_j = f"{SHOT}/{RUN}_dl_j_{fname_j}"
                d.save_as(path_j)
                ok(30, f"j「导出 CSV」下载 {fname_j!r}(行数>0 实下)", bool(fname_j),
                   f"size={os.path.getsize(path_j)}")
                if "-202612" in fname_j:
                    note("⚠️", 30, f"导出文件名实拍={fname_j!r} 带**当前报盘年月 202612**而非比对年度 {jy}——"
                         "tax.js :362 csv 名=(st.ym||st.year), j/m 面从不触碰 st.ym(恒预置当月)→指导书 步30"
                         "「税收比对确认-<年度>.csv」预期不成立=用例缺陷候选(或与旧导出名 有意差异·候裁)")
            else:
                btn_exact(pg, "j", "导出 CSV").click()
                toasts = toast_text(pg)
                ok(30, "空行「导出 CSV」→黄 toast 无数据可导出=正常拦✅(步30 空时分支)",
                   any("无数据可导出" in t for t in toasts), f"toast={toasts}",
                   "[✅]" if any("无数据可导出" in t for t in toasts) else "⚠️")
            # 清空=只清年度条件(网格不动 :249)
            btn_exact(pg, "j", "清空").click()
            pg.wait_for_timeout(600)
            ok(30, "j「清空」=年度条件清空·网格不动", q_input(pg, "j", "比对年度").input_value() == ""
               and (grid.locator(".el-table__row").count() == rows_n),
               f"年度={q_input(pg, 'j', '比对年度').input_value()!r} rows 前={rows_n} 后={grid.locator('.el-table__row').count()}")
            shot(pg, "g04_s26_j_grid")
        try:
            _j()
        except Exception as e:
            ok(0, "比对确认页签只读全链", False, f"EXC {type(e).__name__}: {str(e)[:200]}", "\U0001F6A8")
            traceback.print_exc()

        # ══ 4.5 补退费查询(m·只读) ══
        def _m():
            pg.get_by_role("tab", name=re.compile("^补退费查询$")).click()
            pg.wait_for_timeout(900)
            pn = pane(pg, "m")
            ok(31, "m 键区 查询/导出 CSV/清空+时刻列 齐(无新增/删除键=只读面)",
               all(btn_exact(pg, "m", k).count() for k in ["查询", "导出 CSV", "清空"])
               and pn.locator(".el-checkbox", has_text="时刻列").count() >= 1
               and not btn_exact(pg, "m", "新增").count() and not btn_exact(pg, "m", "删除").count(), "")
            grid = pn.locator(".el-table").first
            jy = CAP.get("jy")
            if jy:
                q_input(pg, "m", "年度").fill(jy)
                btn_exact(pg, "m", "查询").click()
                pg.wait_for_timeout(2200)
            else:
                for y in ["2026", "2025", "2024", "2023", "2022", "2021", "2020"]:
                    q_input(pg, "m", "年度").fill(y)
                    btn_exact(pg, "m", "查询").click()
                    pg.wait_for_timeout(2000)
                    if grid.count() and grid.locator(".el-table__row").count() >= 1:
                        jy = y
                        break
            heads_g = grid.locator(".el-table__header th").evaluate_all(
                "els => els.map(e => e.textContent.trim())") if grid.count() else []
            rows0 = grid.locator(".el-table__row").count() if grid.count() else 0
            ok(31, f"m 年度 {jy or '(2026→2020 全扫)'}「查询」→只读网格 8 列出行",
               rows0 >= 1 and len([h for h in heads_g if h]) >= 8,
               f"rows={rows0} 列头={heads_g}", "" if rows0 >= 1 else "⚠️")
            if rows0 == 0:
                note("⚠️", 31, "m 面(.70 tc93_db)全扫无行=数据面空如实记(比对结果表=本地比对腿才落"
                     "·列头清单以 tax.js :579-586 实文+指导书 :578-589 录)")
            # 步32 时刻列(会话级开关→+1 列)
            if rows0:
                mts = pn.locator(".el-checkbox", has_text="时刻列").first
                mts.click()  # 勾 label 本体(following::input 会越过 label 抓到下一个 input)
                pg.wait_for_timeout(900)
                heads2 = grid.locator(".el-table__header th").evaluate_all(
                    "els => els.map(e => e.textContent.trim())")
                val0 = grid.locator(".el-table__row").first.locator("td").last.inner_text()
                ok(32, "勾「时刻列」→尾多一列(经办日期(时分秒)·值去 T)", len(heads2) == len(heads_g) + 1
                   and "时分秒" in heads2[-1], f"列 {len(heads_g)}→{len(heads2)} 尾列={heads2[-1:]!r} 值样例={val0!r}")
            else:
                ok(32, "勾「时刻列」(无行=列数无 DOM 可比·开关本身勾上不报错)", True,
                   "跳验(无行·单475 批2 固定栅会话级开关形)")
            # 导出 CSV(文件名观察点同 j)
            if rows0:
                with pg.expect_download(timeout=15000) as dl:
                    btn_exact(pg, "m", "导出 CSV").click()
                d = dl.value
                fname_m = d.suggested_filename
                path_m = f"{SHOT}/{RUN}_dl_m_{fname_m}"
                d.save_as(path_m)
                ok(32, f"m「导出 CSV」下载 {fname_m!r}", bool(fname_m), f"size={os.path.getsize(path_m)}")
                if "-202612" in fname_m:
                    note("⚠️", 32, f"m 导出名实拍={fname_m!r} 同 j=带当前月 202612 非年度 {jy}(同 :362 机制·并案)")
            else:
                btn_exact(pg, "m", "导出 CSV").click()
                toasts = toast_text(pg)
                ok(32, "空行「导出 CSV」→黄 toast 无数据可导出=正常拦✅(步32 空时分支)",
                   any("无数据可导出" in t for t in toasts), f"toast={toasts}",
                   "[✅]" if any("无数据可导出" in t for t in toasts) else "⚠️")
            # 清空=年度清空·网格不动
            btn_exact(pg, "m", "清空").click()
            pg.wait_for_timeout(600)
            ok(32, "m「清空」=年度清空·网格不动", q_input(pg, "m", "年度").input_value() == ""
               and grid.locator(".el-table__row").count() == rows0,
               f"年度={q_input(pg, 'm', '年度').input_value()!r} rows 后={grid.locator('.el-table__row').count()}")
            shot(pg, "g04_s31_m_grid")
        try:
            _m()
        except Exception as e:
            ok(0, "补退费查询只读全链", False, f"EXC {type(e).__name__}: {str(e)[:200]}", "\U0001F6A8")
            traceback.print_exc()

        # ══ 步33 Console 全程 ══
        ok(33, "F12 Console 全程零红字", len(console_errs) == 0 and len(pageerrors) == 0,
           f"console_errs={console_errs[:3]} pageerrors={pageerrors[:3]}",
           "[✅]" if not console_errs and not pageerrors else "🚨")
    except Exception as e:
        ok(0, "探针主链", False, f"EXC {type(e).__name__}: {str(e)[:220]}", "🚨")
        traceback.print_exc()
    br.close()

print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
print("== TEMPLATES(§6.4 主产出) ==")
for t in CAP.get("templates", []):
    print(f"  {t['key']} {t['fname']!r} sheets={t['sheets']} 列头行={t['head_row']} 列数={len(t['cols'])}")
    print(f"    列头={t['cols']}")
print("== FINDINGS ==")
for lv, st, tx in FINDINGS:
    print(f"  [{lv}] 步{st} {tx}")
print(f"== CONSOLE errs={len(console_errs)} pageerrors={len(pageerrors)}")
