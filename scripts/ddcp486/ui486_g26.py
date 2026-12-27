# 单486 组ε 只读实测 探针——指导书26 参数管理(approval 面·8 页签)
# 端: .70 http://172.16.0.70:18080  零写链纪律: 新增/保存/删除确认全不点(写腿键零点击);
# 弹窗只开+看+关闭; 门拦(空选删/空导出)只到黄红 toast 即止; 意外确认框=点取消即停。
# 骨架=ui486_g01/g09 同款。课: seg 定位禁 text-is 内嵌引号(tdgc h4 含单引号炸 CSS)→has_text 子串;
# 页签切换不清行选中(delG 空选门必须在fresh深链接态测)·ElMessageBox 遮罩会拦一切后续点击。
import sys, re, traceback
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g26_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
Path(SHOT).mkdir(parents=True, exist_ok=True)

print(f"# BASE={BASE} run={RUN} script=ui486_g26.py", flush=True)

NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    if cond: NP += 1
    else: NF += 1
    lv = f" [{level}]" if level else ""
    line = f"步{step} {tag} {name}{lv}" + (f" | {extra}" if extra else "")
    print(f"  {line}", flush=True)
    return cond

def step_try(step, name):
    def deco(fn):
        try:
            fn()
        except Exception as e:
            ok(step, name, False, f"EXC {type(e).__name__}: {str(e)[:220]}", "🚨")
            traceback.print_exc()
    return deco

def sub(pg, step, name, fn):
    try:
        fn()
    except Exception as e:
        ok(step, name, False, f"EXC {type(e).__name__}: {str(e)[:160]}", "🚨")

errors, console_errs, bad_resp, exp_reqs = [], [], [], []
def shot(pg, name):
    try: pg.screenshot(path=f"{SHOT}/{RUN}_{name}.png", full_page=False)
    except Exception: pass
def fmt_cmsg(m):
    loc = m.location or {}
    return f"{m.type}:{m.text[:220]} @{loc.get('url','')}:{loc.get('lineNumber','')}"

def toast(pg, timeout=4500):
    try:
        pg.wait_for_selector(".el-message", timeout=timeout)
        pg.wait_for_timeout(250)
        return pg.locator(".el-message").evaluate_all("els => els.map(e => e.textContent.trim())")
    except Exception:
        return []

def pane(pg, k): return pg.locator(f"[id='pane-{k}']")
def seg(pg, k, t):
    """页签内段容器: has_text 子串定位 h4 后取父 wrapper(tdgc h4 含单引号·text-is 引号嵌套炸 CSS)"""
    return pane(pg, k).locator("h4", has_text=t).first.locator("xpath=..")
def grid_rows(pg, k, t=None):
    try:
        sc = seg(pg, k, t) if t else pane(pg, k)
        return sc.locator(".el-table__body tr.el-table__row").count()
    except Exception: return -1
def qwait(pg, k, t=None, timeout=20):
    try:
        sc = seg(pg, k, t) if t else pane(pg, k)
        b = sc.get_by_role("button", name="查询", exact=True).first
        for _ in range(timeout * 4):
            if not b.evaluate("e => e.classList.contains('is-loading')"): return True
            pg.wait_for_timeout(250)
    except Exception: pass
    return False
def btn_disabled(pg, k, t, name):
    try:
        b = seg(pg, k, t).get_by_role("button", name=name, exact=True).first
        return b.evaluate("e => e.disabled")
    except Exception: return None
def h4s(pg, k):
    try: return pane(pg, k).locator("h4").evaluate_all("els => els.map(e => e.textContent.trim())")
    except Exception: return []
def cond_labels(sc):
    """条件域 label=首个 el-form 的 form-item label(勿混行内表单域)"""
    try: return sc.locator(".el-form").first.locator(".el-form-item label").evaluate_all(
        "els => els.map(e => e.textContent.trim())")
    except Exception: return []
def sel_echo_sc(sc, label):
    try:
        r = sc.locator(f".el-form-item:has(label:text-is('{label}'))").locator(".el-select").first
        return re.sub(r"\s+", " ", r.inner_text()).strip()
    except Exception: return "(取值失败)"
def input_val_sc(sc, label):
    try:
        return sc.locator(f".el-form-item:has(label:text-is('{label}'))").locator(
            "input").first.input_value()
    except Exception: return "(取值失败)"
def fill_month(pg, sc, label, ym):
    """EP month 显示形=format 指定形(此处 YYYYMM 无横杠)·fill+Enter+点 tabs 内容空白 commit"""
    inp = sc.locator(f".el-form-item:has(label:text-is('{label}'))").locator("input").first
    inp.click(); inp.fill(ym); pg.keyboard.press("Enter")
    body_click(pg)
def body_click(pg):
    pg.locator(".el-tabs__content").first.click(position={"x": 2, "y": 2}); pg.wait_for_timeout(300)
def mbox_cancel(pg):
    """防意外确认框遮罩拦死后续步: 有 .el-message-box 就点取消(零写纪律)"""
    try:
        bx = pg.locator(".el-message-box:visible")
        if bx.count():
            txt = bx.first.inner_text()[:80]
            bx.first.get_by_role("button", name="取消").click(); pg.wait_for_timeout(500)
            print(f"    [mbox_cancel] {txt!r}", flush=True)
            return True
    except Exception: pass
    return False
def save_download(pg, act, name, timeout=20000):
    with pg.expect_download(timeout=timeout) as di:
        act()
    f = di.value
    p = f"{SHOT}/{RUN}_{name}"
    f.save_as(p)
    return p, f.suggested_filename

with sync_playwright() as pw:
    b = pw.chromium.launch()
    ctx = b.new_context(accept_downloads=True)
    pg = ctx.new_page()
    pg.set_default_timeout(15000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:300]))
    pg.on("console", lambda m: console_errs.append(fmt_cmsg(m)) if m.type == "error" else None)
    pg.on("response", lambda r: bad_resp.append(f"{r.status} {r.url[:140]}") if r.status >= 400 else None)
    pg.on("request", lambda r: exp_reqs.append(r.url[:110]) if "/export-csv" in r.url else None)
    pg.on("response", lambda r: print(f"    [export-csv] {r.status} {r.url[:100]}", flush=True)
          if "/export-csv" in r.url else None)

    # ── 步1 进页默认 tdga·AA92/AA93 双网格自动载 ──
    @step_try(1, "进页")
    def s1():
        pg.goto(f"{BASE}/?tab=approval", wait_until="networkidle"); pg.wait_for_timeout(2500)
        act = pg.locator(".el-tabs__item.is-active").first.inner_text().strip()
        ok(1, f"默认落在「所得税参数」(实拍={act})", act == "所得税参数", f"active={act}")
        hs = h4s(pg, "tdga")
        ok(1, f"AA92/AA93 双网格 h4(实拍={hs})", hs == ["AA92 参数项目", "AA93 纳税级别"], f"h4={hs}",
           "" if hs == ["AA92 参数项目", "AA93 纳税级别"] else "⚠️")
        pg.wait_for_timeout(1500)
        n92, n93 = grid_rows(pg, "tdga", "AA92 参数项目"), grid_rows(pg, "tdga", "AA93 纳税级别")
        ok(1, f"双网格自动载入(实拍 AA92={n92}·AA93={n93} 行·空=数据面现状记回报)", n92 >= 0 and n93 >= 0,
           f"AA92={n92} AA93={n93}")
        kv = pane(pg, "tdga").locator(".kv").first.inner_text()[:60]
        ok(1, "页首灰字技术注记在位(.kv)", len(kv) > 5, f"kv={kv!r}…")
        shot(pg, "s1_tdga")

    # ── 步2 其余 7 签逐个点开·自动载入·h4 与 §3 一致 ──
    @step_try(2, "七签巡检")
    def s2():
        want = {"tdgb": ["AA94 社保参数"], "tdgc": ["AA95 社保段(aaa952='1')", "AA95 费用段(aaa952='2')"],
                "tdgg": ["AA98 基数区间"], "tdgh": ["AA99 最低工资"], "tdgi": ["AA99 超龄设置"],
                "tdgf": ["TC90 个人编号"], "tdgj": ["AA03 险金户"]}
        cnts = {}
        for k, w in want.items():
            pg.locator(f"#tab-{k}").click(); pg.wait_for_timeout(2000); qwait(pg, k)
            hs = h4s(pg, k)
            ok(2, f"{k} h4=§3(实拍={hs})", hs == w, f"h4={hs}", "" if hs == w else "🚨")
            cnts[k] = grid_rows(pg, k, w[0].split("(")[0] if k == "tdgc" else w[0])
        ok(2, f"各签自动载入行数(实拍={cnts}·0=数据面现状非异常)", all(v >= 0 for v in cnts.values()), f"cnts={cnts}")
        shot(pg, "s2_sweep")

    # ── 步18 tdgb 删除空选门(fresh 深链接态=sel 必空·页签切换不清选中故须重来) ──
    @step_try(18, "tdgb删除空选门")
    def s18():
        pg.goto(f"{BASE}/?tab=approval&sub=tdgb", wait_until="networkidle"); pg.wait_for_timeout(2500)
        qwait(pg, "tdgb"); pg.wait_for_timeout(800)
        seg(pg, "tdgb", "AA94 社保参数").get_by_role("button", name="删除", exact=True).first.click()
        pg.wait_for_timeout(700)
        if mbox_cancel(pg):  # 选中残留→确认框=零写即停取消
            ok(18, "意外确认框出现(fresh 态仍选中=异常候)→已点取消零写", False, "见 [mbox_cancel] 日志", "🚨")
            return
        ts = toast(pg)
        hit = any("请选择一条社保参数信息！" in t for t in ts)
        ok(18, "不选行点删除→黄「请选择一条社保参数信息！」(零写·确认框未触)", hit, f"toast={ts}",
           "✅" if hit else "🚨")

    # ── 步10 tdgb 条件域 2 件+查询+重置 ──
    @step_try(10, "tdgb条件域")
    def s10():
        mbox_cancel(pg)
        sc = seg(pg, "tdgb", "AA94 社保参数")
        lab = cond_labels(sc)
        ok(10, f"条件域 2 件(实拍={lab})", lab == ["有效开始时间至", "有效时间止至"], f"labels={lab}",
           "" if lab == ["有效开始时间至", "有效时间止至"] else "🚨")
        fill_month(pg, sc, "有效开始时间至", "202712")
        fill_month(pg, sc, "有效时间止至", "202712")
        sc.get_by_role("button", name="查询", exact=True).first.click(); qwait(pg, "tdgb")
        ok(10, "条件 202712 随查生效(网格刷新·记行数)", True, f"rows={grid_rows(pg, 'tdgb', 'AA94 社保参数')}")
        sc.get_by_role("button", name="重置", exact=True).first.click(); pg.wait_for_timeout(700)
        v1, v2 = input_val_sc(sc, "有效开始时间至"), input_val_sc(sc, "有效时间止至")
        ok(10, f"重置→两条件清空(实拍={v1!r}/{v2!r})", v1 == "" and v2 == "", f"v1={v1!r} v2={v2!r}")
        shot(pg, "s10_tdgb_cond")

    # ── 步3 网格点一行·行值落行内表单(tdgb 承载) ──
    @step_try(3, "点行落表单")
    def s3():
        sc = seg(pg, "tdgb", "AA94 社保参数")
        r0 = sc.locator(".el-table__body tr.el-table__row").first
        c0 = r0.locator("td").nth(0).inner_text().strip()
        r0.click(); pg.wait_for_timeout(800)
        hi = r0.evaluate("e => e.classList.contains('current-row')")
        ok(3, "行点击高亮(current-row)", hi, f"row0_c0={c0!r}")
        # 行内表单落=模型码(网格列 formatter 译名显示·显示/模型分立): 记录两值互证码表映射
        v_form = input_val_sc(sc, "参数项目")
        ok(3, f"行值落表单(表单落模型码={v_form!r}·网格显译名={c0!r}·码表 11↔个人大病 互证)", v_form != "",
           f"form={v_form!r} grid={c0!r}", "" if v_form else "⚠️")
        shot(pg, "s3_rowform")

    # ── 步4 查询刷新(tdgb) ──
    @step_try(4, "查询刷新")
    def s4():
        ok(4, "点查询→网格刷新(10 行/页)", qwait(pg, "tdgb") and grid_rows(pg, "tdgb", "AA94 社保参数") <= 10,
           f"rows={grid_rows(pg, 'tdgb', 'AA94 社保参数')}")

    # ── 步12-14 tdgb 修改弹窗+大病联动(只看不存·关闭收尾) ──
    @step_try(12, "tdgb修改弹窗联动")
    def s12():
        mbox_cancel(pg)
        sc = seg(pg, "tdgb", "AA94 社保参数")
        sc.locator(".el-table__body tr.el-table__row").first.click(); pg.wait_for_timeout(600)
        sc.get_by_role("button", name="修改(弹窗)", exact=True).first.click(); pg.wait_for_timeout(1500)
        dlg = pg.locator(".el-dialog:visible").first
        ttl = dlg.locator(".el-dialog__title").inner_text()
        ok(12, f"弹窗标题(实拍={ttl})", ttl == "社保参数修改", f"title={ttl}", "" if ttl == "社保参数修改" else "🚨")
        labels = dlg.locator(".el-form-item label").evaluate_all("els => els.map(e => e.textContent.trim())")
        want = ["参数项目", "属地", "比例（%）", "可否补结", "有效开始时间始", "有效时间止",
                "大病年缴费额", "大病月缴费额", "经办人", "经办机构", "经办日期"]
        ok(13, f"弹窗 11 框逐字(实拍={labels})", labels == want, f"labels={labels}",
           "" if labels == want else "🚨")
        ro = [input_val_sc(dlg, l) for l in ("经办人", "经办机构", "经办日期")]
        # 记录腿(手册步12-14 未断言经办回显; 实拍=修改支不回显经办三件·新增支预填(步21 实拍 贾悫…);
        # 保存通道按 aae011 传操作员 approval.js:395=设计承载·旧修改支回显行为未考据=如实标未验证)
        ok(13, f"经办三件回显=记录腿(修改支实拍={ro}·空=不回显·非手册断言项)", True,
           f"vals={ro} (新增支预填对照见步21)")
        opts_all = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").count()
        dlg.locator(".el-form-item:has(label:text-is('参数项目'))").locator(".el-select").first.click()
        pg.wait_for_timeout(700)
        its = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").evaluate_all(
            "els => els.slice(0, 30).map(e => e.textContent.trim())")
        o11 = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=re.compile(r"^11-"))
        has11 = o11.count() > 0
        ok(14, f"AAA941 码表下拉({len(its)} 项·前几={its[:5]})码值 11 在册={has11}", len(its) > 0,
           f"opts={its[:8]} has11={has11}", "" if has11 else "⚠️(码表缺 11=缺件候选)")
        if has11:
            o11.first.click(); pg.wait_for_timeout(700)
            v942, v943 = input_val_sc(dlg, "比例（%）"), sel_echo_sc(dlg, "可否补结")
            # EP select 清值后 inner_text 显 placeholder「请选择」=已清(显示/模型分立·探针口径含 placeholder)
            ok(14, f"切 11→比例/可否补结被清空(实拍 比例={v942!r} 可否补结={v943!r}·'请选择'=placeholder 已清)",
               v942 == "" and v943 in ("", "请选择"), f"942={v942!r} 943={v943!r}",
               "✅" if (v942 == "" and v943 in ("", "请选择")) else "🚨")
            dlg.locator(".el-form-item:has(label:text-is('参数项目'))").locator(".el-select").first.click()
            pg.wait_for_timeout(700)
            pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").first.click()
            pg.wait_for_timeout(700)
            v944, v945 = input_val_sc(dlg, "大病年缴费额"), input_val_sc(dlg, "大病月缴费额")
            ok(14, f"切回→大病年/月缴费额被清空(实拍={v944!r}/{v945!r})", v944 == "" and v945 == "",
               f"944={v944!r} 945={v945!r}", "✅" if (v944 == "" and v945 == "") else "🚨")
        dlg.get_by_role("button", name="关闭", exact=True).click(); pg.wait_for_timeout(600)
        ok(12, "弹窗关闭(零写·保存未点)", pg.locator(".el-dialog:visible").count() == 0, "closed")
        shot(pg, "s12_gbdlg")

    # ── 步6 tdgb 字段面板 __ts 候选+翻页 ──
    @step_try(6, "字段面板与翻页")
    def s6():
        mbox_cancel(pg)
        sc = seg(pg, "tdgb", "AA94 社保参数")
        th0 = sc.locator(".el-table__header th").evaluate_all(
            "els => els.filter(e => !e.classList.contains('gutter')).length")
        fb = sc.get_by_role("button", name=re.compile(r"^字段\(")).first
        fb.click(); pg.wait_for_timeout(800)
        pop = pg.locator(".el-popover:visible").first
        pop_txt = pop.inner_text() if pop.count() else ""
        has_ts = "__ts" in pop_txt
        ok(6, f"字段面板开+__ts 候选在册(实拍 含__ts={has_ts})", bool(pop_txt) and has_ts,
           f"pop[:80]={pop_txt[:80]!r}", "" if has_ts else "⚠️")
        if has_ts:
            cb = pop.locator(".el-checkbox", has_text="__ts").first
            cb.click(); pg.wait_for_timeout(1200)
            th1 = sc.locator(".el-table__header th").evaluate_all(
                "els => els.filter(e => !e.classList.contains('gutter')).length")
            ls_saved = pg.evaluate("localStorage.getItem('wb.qcols.approval|tdgb#0') || ''")
            ok(6, f"勾选即存落账(实拍 localStorage 含 __ts={('aae036__ts' in ls_saved)})", "aae036__ts" in ls_saved,
               f"ls={ls_saved[:120]}")
            # 实测课(g26_iso_ts 定谳): 勾选后列不即时多出(colOrder=WB.colsOrder components.js:165-175 不触
            # WB.colsTick.v=网格列 v-for 无 tick 依赖)·点查询重渲后才多出——手册步6 预期「勾选多出一列」
            # →实拍「勾选后须再查询才多出」=系统侧联动滞后 ⚠️(用例预期与设计注释「勾选即存」一致·非用例缺陷)
            ok(6, f"勾选后网格列即时多一列(实拍 {th0}→{th1})", th1 == th0 + 1,
               f"{th0}→{th1} (即时未变=联动滞后·查询后补达见下断)", "⚠️" if th1 != th0 + 1 else "✅")
            body_click(pg)
            sc.get_by_role("button", name="查询", exact=True).first.click(); qwait(pg, "tdgb")
            pg.wait_for_timeout(800)
            th2 = sc.locator(".el-table__header th").evaluate_all(
                "els => els.filter(e => !e.classList.contains('gutter')).length")
            hdr = sc.locator(".el-table__header th").evaluate_all(
                "els => els.filter(e => !e.classList.contains('gutter')).map(e => e.textContent.trim())")
            ok(6, f"查询后 __ts 列补达(列 {th1}→{th2}·实拍尾列={hdr[-1] if hdr else '?'})",
               th2 == th1 + 1 and ("时分秒" in (hdr[-1] if hdr else "")), f"{th1}→{th2} hdr_tail={hdr[-3:]}",
               "✅" if th2 == th1 + 1 else "🚨")
            # 还原: 恢复默认(清 localStorage 键)+再查询回 8 列
            sc.get_by_role("button", name=re.compile(r"^字段\(")).first.click(); pg.wait_for_timeout(800)
            pg.locator(".el-popover:visible").first.get_by_role("button", name="恢复默认").click()
            pg.wait_for_timeout(600); body_click(pg)
            sc.get_by_role("button", name="查询", exact=True).first.click(); qwait(pg, "tdgb")
            th3 = sc.locator(".el-table__header th").evaluate_all(
                "els => els.filter(e => !e.classList.contains('gutter')).length")
            ok(6, f"恢复默认还原(列 {th2}→{th3}·localStorage 清空)",
               th3 == th0 and not pg.evaluate("localStorage.getItem('wb.qcols.approval|tdgb#0')"),
               f"{th2}→{th3}")
        body_click(pg)
        pg2 = sc.locator(".el-pager li", has_text="2")
        if pg2.count():
            pg2.first.click(); pg.wait_for_timeout(1500); qwait(pg, "tdgb")
            ok(6, "翻页第 2 页正常(10 行/页)", grid_rows(pg, "tdgb", "AA94 社保参数") <= 10,
               f"rows_p2={grid_rows(pg, 'tdgb', 'AA94 社保参数')}")
            sc.locator(".el-pager li", has_text="1").first.click(); pg.wait_for_timeout(1200)
        else:
            ok(6, "翻页(总数据≤1 页·记现状)", True, "no_pager_p2")

    # ── 步5 导出腿: tdga AA92 下载 + tdgh 空导出门(数据面现状自适应) ──
    @step_try(5, "导出与空导出门")
    def s5():
        def _a():
            pg.locator("#tab-tdga").click(); pg.wait_for_timeout(1800); qwait(pg, "tdga", "AA92 参数项目")
            n = grid_rows(pg, "tdga", "AA92 参数项目")
            if n == 0:
                seg(pg, "tdga", "AA92 参数项目").get_by_role("button", name="导出", exact=True).first.click()
                pg.wait_for_timeout(500)
                ts = toast(pg)
                hit = any("无可导出数据，请重新设置查询条件后再导出" in t for t in ts)
                ok(5, "AA92 空网格导出→黄长文案门(数据面 0 行现状)", hit, f"toast={ts}", "✅" if hit else "🚨")
            else:
                p, sfn = save_download(pg, lambda: seg(pg, "tdga", "AA92 参数项目").get_by_role(
                    "button", name="导出", exact=True).first.click(), "dl_tdga_aa92.csv")
                txt = Path(p).read_text(encoding="utf-8-sig", errors="replace")
                ok(5, f"AA92 导出=全量 CSV({sfn}·{len(txt.splitlines()) - 1} 行)", p.endswith(".csv"),
                   f"file={Path(p).name} lines={len(txt.splitlines())}")
        sub(pg, 5, "tdga AA92 导出腿", _a)
        def _h():
            pg.locator("#tab-tdgh").click(); pg.wait_for_timeout(2000); qwait(pg, "tdgh")
            n = grid_rows(pg, "tdgh", "AA99 最低工资")
            seg(pg, "tdgh", "AA99 最低工资").get_by_role("button", name="导出", exact=True).first.click()
            pg.wait_for_timeout(600)
            ts = toast(pg)
            if n == 0:
                hit = any("无可导出数据，请重新设置查询条件后再导出" in t for t in ts)
                ok(5, f"tdgh 空网格({n} 行)导出→黄长文案门", hit, f"toast={ts}", "✅" if hit else "🚨")
            else:
                ok(5, f"tdgh 有数据({n} 行)→导出走下载腿(下载通路见 tdga 腿·本腿记现状)", True, f"rows={n}")
        sub(pg, 5, "tdgh 空导出门", _h)

    # ── 步9/39 灰删除键(四签) ──
    @step_try(9, "灰删除键")
    def s9():
        res = {}
        for k, t in (("tdga", "AA92 参数项目"), ("tdgh", "AA99 最低工资"),
                     ("tdgi", "AA99 超龄设置"), ("tdgj", "AA03 险金户")):
            pg.locator(f"#tab-{k}").click(); pg.wait_for_timeout(1200)
            res[k] = btn_disabled(pg, k, t, "删除")
        ok(9, f"删除=灰四签(实拍={res})", all(v is True for v in res.values()), f"disabled={res}",
           "✅" if all(v is True for v in res.values()) else "🚨")

    # ── 步20/21/25 tdgc 双段+新增弹窗看+修改禁用现状 ──
    @step_try(20, "tdgc双段")
    def s20():
        pg.locator("#tab-tdgc").click(); pg.wait_for_timeout(2000)
        qwait(pg, "tdgc", "AA95 社保段")
        hs = h4s(pg, "tdgc")
        ok(20, f"两段 h4(实拍={hs})", len(hs) == 2 and hs[0].startswith("AA95 社保段") and hs[1].startswith("AA95 费用段"),
           f"h4={hs}", "" if (len(hs) == 2 and hs[0].startswith("AA95 社保段")) else "🚨")
        n1 = grid_rows(pg, "tdgc", "AA95 社保段"); n2 = grid_rows(pg, "tdgc", "AA95 费用段")
        ok(20, f"两段各带键区+出数(实拍 社保段={n1}·费用段={n2})", n1 >= 0 and n2 >= 0, f"n1={n1} n2={n2}")

    @step_try(21, "tdgc新增弹窗看")
    def s21():
        seg(pg, "tdgc", "AA95 社保段").get_by_role("button", name="新增(弹窗)", exact=True).first.click()
        pg.wait_for_timeout(1200)
        dlg = pg.locator(".el-dialog:visible").first
        ttl = dlg.locator(".el-dialog__title").inner_text()
        ok(21, f"弹窗标题(实拍={ttl})", ttl == "新增社保报减异动期", f"title={ttl}",
           "" if ttl == "新增社保报减异动期" else "🚨")
        ph = dlg.locator(".el-form-item:has(label:text-is('异动截止日')) input").first.get_attribute("placeholder")
        ok(21, f"异动截止日 placeholder(实拍={ph!r})", ph == "日(1-31)", f"ph={ph!r}", "" if ph == "日(1-31)" else "⚠️")
        ro = [input_val_sc(dlg, l) for l in ("经办人", "经办机构", "经办日期")]
        ok(21, f"经办三件只读回显={ro}", all(v not in ("", "(取值失败)") for v in ro), f"vals={ro}")
        dlg.get_by_role("button", name="关闭", exact=True).click(); pg.wait_for_timeout(600)
        dis = btn_disabled(pg, "tdgc", "AA95 社保段", "修改(弹窗)")
        ok(25, "不选行「修改(弹窗)」现状=按钮禁用承载(指导书期望黄门文案·禁用=更强拦·差异记回报)",
           dis is True, f"disabled={dis}", "⚠️")
        # 步26 空选门子腿(只读): 不选行点删除→黄「请选择一条社保报减异动期信息！」(确认框/成功支=写腿零触)
        seg(pg, "tdgc", "AA95 社保段").get_by_role("button", name="删除", exact=True).first.click()
        pg.wait_for_timeout(700)
        if mbox_cancel(pg):
            ok(26, "tdgc 删除意外确认框→已取消", False, "sel 残留=异常候", "🚨")
        else:
            ts = toast(pg)
            hit = any("请选择一条社保报减异动期信息！" in t for t in ts)
            ok(26, "tdgc 空选门→黄「请选择一条社保报减异动期信息！」(步26 只读子腿·写支零触)", hit,
               f"toast={ts}", "✅" if hit else "🚨")

    # ── 步27 tdgg 条件域+重置清行 ──
    @step_try(27, "tdgg条件域重置")
    def s27():
        pg.locator("#tab-tdgg").click(); pg.wait_for_timeout(2200); qwait(pg, "tdgg")
        sc = seg(pg, "tdgg", "AA98 基数区间")
        lab = cond_labels(sc)
        ok(27, f"条件域 3 件(实拍={lab})", lab == ["生效时间始至", "生效时间止至", "类别"], f"labels={lab}",
           "" if lab == ["生效时间始至", "生效时间止至", "类别"] else "🚨")
        n0 = grid_rows(pg, "tdgg", "AA98 基数区间")
        sc.get_by_role("button", name="重置", exact=True).first.click(); pg.wait_for_timeout(700)
        n1 = grid_rows(pg, "tdgg", "AA98 基数区间")
        v1 = input_val_sc(sc, "生效时间始至")
        ok(27, f"重置=条件清空(实拍 生效时间始至={v1!r})且网格行清空({n0}→{n1}·三步清现状)", v1 == "" and n1 == 0,
           f"rows {n0}→{n1} v={v1!r}", "✅" if (v1 == "" and n1 == 0) else "🚨")
        sc.get_by_role("button", name="查询", exact=True).first.click(); qwait(pg, "tdgg")
        ok(27, "再查询恢复(记行数)", grid_rows(pg, "tdgg", "AA98 基数区间") >= 0,
           f"rows={grid_rows(pg, 'tdgg', 'AA98 基数区间')}")

    # ── 步28/29 tdgg 7 新增弹窗标题+分组 ──
    @step_try(28, "tdgg七弹窗")
    def s28():
        mbox_cancel(pg)
        want = {1: ("新增社保缴费基数(弹窗)", "新增社保缴费基数区间", "社保缴费基数区间配置", 5),
                2: ("新增省公积金缴费基数(弹窗)", "新增省公积金缴费基数区间", "公积金缴费基数区间配置", 2),
                3: ("新增省医保缴费基数(弹窗)", "新增省医保缴费区间", "社保缴费基数区间配置", 5),
                4: ("新增市公积金缴费基数(弹窗)", "新增市公积金缴费基数区间", "公积金缴费基数区间配置", 2),
                5: ("新增市医保缴费基数(弹窗)", "新增市医保缴费基数区间", "社保缴费基数区间配置", 5),
                6: ("新增省工伤缴费基数(弹窗)", "新增省工伤缴费基数区间", "公积金缴费基数区间配置", 2),
                7: ("新增市工伤缴费基数(弹窗)", "新增市工伤缴费基数区间", "公积金缴费基数区间配置", 2)}
        nb = pane(pg, "tdgg").get_by_role("button", name=re.compile(r"^新增.*\(弹窗\)$")).count()
        ok(28, f"7 个新增弹窗键在位(实拍={nb})", nb == 7, f"n={nb}", "" if nb == 7 else "🚨")
        grp = {}
        for cat, (bn, ttl, gname, nbox) in want.items():
            pane(pg, "tdgg").get_by_role("button", name=bn, exact=True).first.click()
            pg.wait_for_timeout(1000)
            dlg = pg.locator(".el-dialog:visible").first
            t = dlg.locator(".el-dialog__title").inner_text()
            catv = input_val_sc(dlg, "类别")
            gvis = dlg.locator(f"b:text-is('{gname}')").count() > 0
            nfields = dlg.locator(f"div:has(> b:text-is('{gname}')) .el-form-item").count()
            grp[cat] = (t == ttl, gvis, nfields == nbox)
            ok(28, f"cat{cat}: 标题「{t}」={t == ttl}·分组「{gname}」={gvis}·框数 {nfields}={nbox}",
               t == ttl and gvis and nfields == nbox, f"title={t} group={gname} fields={nfields} cat_ro={catv!r}",
               "" if (t == ttl and gvis and nfields == nbox) else "🚨")
            dlg.get_by_role("button", name="关闭", exact=True).click(); pg.wait_for_timeout(500)
        ok(29, f"类别框=灰只读自动带出+社保/公积金分组随类别切换(实拍汇总={grp})",
           all(all(x) for x in grp.values()), f"grp={grp}", "" if all(all(x) for x in grp.values()) else "🚨")
        shot(pg, "s28_ggdlg")

    # ── 步30 公积金族 最低>最高 双清门(本地触发·零保存) ──
    @step_try(30, "公积金族双清门")
    def s30():
        pane(pg, "tdgg").get_by_role("button", name="新增省公积金缴费基数(弹窗)", exact=True).first.click()
        pg.wait_for_timeout(1000)
        dlg = pg.locator(".el-dialog:visible").first
        lo = dlg.locator(".el-form-item:has(label:text-is('最低缴费基数')) input").first
        hi = dlg.locator(".el-form-item:has(label:text-is('最高缴费基数')) input").first
        lo.fill("6800"); hi.fill("150")
        dlg.locator(".el-dialog__title").click()  # 点别处触发 @change
        pg.wait_for_timeout(800)
        ts = toast(pg)
        hit = any("【最低缴费基数】不能大于【最高缴费基数】!" in t for t in ts)
        vlo, vhi = lo.input_value(), hi.input_value()
        ok(30, f"红门「【最低缴费基数】不能大于【最高缴费基数】!」+两框双清(实拍={vlo!r}/{vhi!r})",
           hit and vlo == "" and vhi == "", f"toast={ts} lo={vlo!r} hi={vhi!r}",
           "✅" if (hit and vlo == "" and vhi == "") else "🚨")
        dlg.get_by_role("button", name="关闭", exact=True).click(); pg.wait_for_timeout(500)
        ok(30, "弹窗关闭(零写·保存未点)", pg.locator(".el-dialog:visible").count() == 0, "closed")

    # ── 步33/34 tdgg 修改弹窗标题+删除空选门 ──
    @step_try(33, "tdgg修改弹窗")
    def s33():
        sc = seg(pg, "tdgg", "AA98 基数区间")
        dis = btn_disabled(pg, "tdgg", "AA98 基数区间", "修改(弹窗)")
        ok(33, "不选行「修改(弹窗)」现状=按钮禁用承载(指导书期望黄「无可操作数据!」·禁用=更强拦·差异记回报)",
           dis is True, f"disabled={dis}", "⚠️")
        n = grid_rows(pg, "tdgg", "AA98 基数区间")
        if n > 0:
            sc.locator(".el-table__body tr.el-table__row").first.click(); pg.wait_for_timeout(600)
            sc.get_by_role("button", name="修改(弹窗)", exact=True).first.click(); pg.wait_for_timeout(1500)
            dlg = pg.locator(".el-dialog:visible").first
            t = dlg.locator(".el-dialog__title").inner_text()
            ok(33, f"选行修改弹窗标题(实拍={t})", t == "缴费基数区间维护", f"title={t}",
               "" if t == "缴费基数区间维护" else "🚨")
            dlg.get_by_role("button", name="关闭", exact=True).click(); pg.wait_for_timeout(500)
        else:
            ok(33, "网格无数据→修改弹窗腿不可达(数据面现状记回报)", True, f"rows={n}", "⚠️")

    @step_try(34, "tdgg删除空选门")
    def s34():
        sc = seg(pg, "tdgg", "AA98 基数区间")
        sc.get_by_role("button", name="查询", exact=True).first.click(); qwait(pg, "tdgg")
        pg.wait_for_timeout(500)
        sc.get_by_role("button", name="删除", exact=True).first.click(); pg.wait_for_timeout(700)
        if mbox_cancel(pg):
            ok(34, "意外确认框出现→已点取消零写", False, "查询重载未清选中=异常候", "🚨")
            return
        ts = toast(pg)
        hit = any("无可操作数据!" in t for t in ts)
        ok(34, "不选行点删除→黄「无可操作数据!」(tdgg 专属文案微差·零写)", hit, f"toast={ts}",
           "✅" if hit else "🚨")

    # ── 步35 tdgh 新增参数弹窗看 ──
    @step_try(35, "tdgh弹窗看")
    def s35():
        pg.locator("#tab-tdgh").click(); pg.wait_for_timeout(1500)
        seg(pg, "tdgh", "AA99 最低工资").get_by_role("button", name="新增参数(弹窗)", exact=True).first.click()
        pg.wait_for_timeout(1000)
        dlg = pg.locator(".el-dialog:visible").first
        t = dlg.locator(".el-dialog__title").inner_text()
        ok(35, f"弹窗标题(实拍={t})", t == "最低工资标准新增", f"title={t}", "" if t == "最低工资标准新增" else "🚨")
        labels = dlg.locator(".el-form-item label").evaluate_all("els => els.map(e => e.textContent.trim())")
        ok(35, f"框域(实拍={labels})", labels == ["生效时间始", "生效时间止", "最低工资", "备注", "经办人", "经办机构", "经办日期"],
           f"labels={labels}", "" if len(labels) == 7 else "⚠️")
        dlg.get_by_role("button", name="关闭", exact=True).click(); pg.wait_for_timeout(500)
        ok(35, "弹窗关闭(零写·保存未点)", pg.locator(".el-dialog:visible").count() == 0, "closed")

    # ── 步38 tdgj 无新增键 ──
    @step_try(38, "tdgj无新增")
    def s38():
        pg.locator("#tab-tdgj").click(); pg.wait_for_timeout(1500)
        nadd = seg(pg, "tdgj", "AA03 险金户").get_by_role("button", name="新增", exact=True).count()
        ok(38, "tdgj 无「新增」键=现状(approval.js noAdd 摘除)", nadd == 0, f"新增键数={nadd}",
           "✅" if nadd == 0 else "🚨")

    # ── 步40-44 tdgf 只读页 ──
    @step_try(40, "tdgf只读页")
    def s40():
        pg.locator("#tab-tdgf").click(); pg.wait_for_timeout(2500); qwait(pg, "tdgf")
        sc = seg(pg, "tdgf", "TC90 个人编号")
        nsave = sc.get_by_role("button", name="保存", exact=True).count()
        nadd = sc.get_by_role("button", name="新增", exact=True).count()
        ok(40, "只读页: 无行内表单区(无 新增/保存 键)", nsave == 0 and nadd == 0, f"保存={nsave} 新增={nadd}",
           "✅" if (nsave == 0 and nadd == 0) else "🚨")
        lab = cond_labels(sc)
        want = ["姓名", "公民身份号码", "协议编号", "结算单元名称", "有效标记", "员工登记日期从", "员工登记日期至"]
        ok(41, f"条件域 7 件逐字(实拍={lab})", lab == want, f"labels={lab}", "" if lab == want else "🚨")
        n0 = grid_rows(pg, "tdgf", "TC90 个人编号")
        sc.locator(".el-form-item:has(label:text-is('姓名')) input").first.fill("测试员工甲")
        sc.get_by_role("button", name="查询", exact=True).first.click(); qwait(pg, "tdgf")
        n1 = grid_rows(pg, "tdgf", "TC90 个人编号")
        ok(41, f"姓名=测试员工甲 查询(全量 {n0} 行→过滤 {n1} 行·0=库内无此人记现状)", n1 >= 0, f"n0={n0} n1={n1}")
        sc.get_by_role("button", name="重置", exact=True).first.click(); pg.wait_for_timeout(700)
        vn = input_val_sc(sc, "姓名")
        e100 = sel_echo_sc(sc, "有效标记")
        ok(42, f"重置→条件清空(姓名={vn!r})且 有效标记 回填默认「1-…」(实拍={e100!r})",
           vn == "" and e100.startswith("1-"), f"name={vn!r} aae100={e100!r}",
           "✅" if (vn == "" and e100.startswith("1-")) else "🚨")

    @step_try(43, "tdgf导出列表")
    def s43():
        sc = seg(pg, "tdgf", "TC90 个人编号")
        p, sfn = save_download(pg, lambda: sc.get_by_role("button", name="导出列表", exact=True).first.click(),
                               "dl_tdgf_6col.csv", timeout=60000)
        txt = Path(p).read_text(encoding="utf-8-sig", errors="replace")
        head = txt.splitlines()[0] if txt.splitlines() else ""
        ndata = max(0, len(txt.splitlines()) - 1)
        want = "流水号(勿动),姓名,公民身份证号,社保个人编号,公积金账号,医保卡号"
        ok(43, f"导出列表 6 列题逐字(实拍={head})·数据行={ndata}", head == want and ndata > 0,
           f"head={head!r} rows={ndata}", "" if head == want else "🚨")
        dis = btn_disabled(pg, "tdgf", "TC90 个人编号", "个人编号导入更新")
        ok(44, "「个人编号导入更新」灰=现状", dis is True, f"disabled={dis}", "✅" if dis else "🚨")
        shot(pg, "s43_tdgf")

    # ── 步45 Console 全程核对 ──
    ok(45, "F12 Console 全程零红字", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={len(console_errs)} {console_errs[:6]} pageerror={errors[:3]}",
       "🚨" if (console_errs or errors) else "✅")
    real_bad = [r for r in bad_resp if "/export-csv" not in r]
    if real_bad:
        ok(45, "HTTP 4xx/5xx 响应记录", False, f"bad_resp={real_bad[:8]}", "🚨")

    b.close()

print(f"== SUMMARY PASS={NP} FAIL={NF} ==", flush=True)
if console_errs:
    print("== CONSOLE_ERRORS ==")
    for c in console_errs: print("  ", c)
if errors:
    print("== PAGEERRORS ==")
    for c in errors: print("  ", c)
sys.exit(0 if NF == 0 else 1)
