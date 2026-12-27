# 单486 组ε 只读实测 探针——指导书27 事项与提醒(matters 面·11 页签)
# 端: .70 http://172.16.0.70:18080  零写链纪律: 写腿键零点击(新增/保存/删除确认/审批保存/批量审批/
# nb统计(有效年月)/na开始计算(手动再点) 全不点); 只测: 门拦(空选/必录/无修改到 toast 即止·门在写前=安全)/
# 弹窗开+看+关/检索带入回显/钻取弹窗/导出/页签切换/显示。
# 特别申报: na 页签切换自动「开始计算」(PRC_WARM_SUGGESTION 重算 TJ016 计数行=重算型不产脏数据·
# 手册 §7.1 明示不算脏数据)随进页被动触发·手动键零点击; nb「统计」写键零点击(仅空年月门拦腿)。
# STAGE=A 通用腿+ip/iw/tdil/tdim; STAGE=B 五~九段+Console。骨架=ui486_g26 同款。
import sys, os, re, traceback
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g27_70"
STAGE = os.environ.get("STAGE", "A")
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
Path(SHOT).mkdir(parents=True, exist_ok=True)
BOGUS_JSON = f"{SHOT}/_bogus_cond.json"
Path(BOGUS_JSON).write_text('{"hello":"world"}', encoding="utf-8")

print(f"# BASE={BASE} run={RUN} stage={STAGE} script=ui486_g27.py", flush=True)

NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    if cond: NP += 1
    else: NF += 1
    lv = f" [{level}]" if level else ""
    print(f"  步{step} {tag} {name}{lv}" + (f" | {extra}" if extra else ""), flush=True)
    return cond

def step_try(step, name):
    def deco(fn):
        try:
            fn()
        except Exception as e:
            ok(step, name, False, f"EXC {type(e).__name__}: {str(e)[:220]}", "🚨")
            traceback.print_exc()
    return deco

errors, console_errs, bad_resp = [], [], []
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
def grid_rows(pg, k):
    try: return pane(pg, k).locator(".el-table__body tr.el-table__row").count()
    except Exception: return -1
def qwait(pg, k, timeout=20):
    try:
        b = pane(pg, k).get_by_role("button", name="查询", exact=True).first
        for _ in range(timeout * 4):
            if not b.evaluate("e => e.classList.contains('is-loading')"): return True
            pg.wait_for_timeout(250)
    except Exception: pass
    return False
def body_click(pg):
    pg.locator(".el-tabs__content").first.click(position={"x": 2, "y": 2}); pg.wait_for_timeout(300)
def mbox_cancel(pg):
    try:
        bx = pg.locator(".el-message-box:visible")
        if bx.count():
            txt = bx.first.inner_text()[:80]
            bx.first.get_by_role("button", name="取消").click(); pg.wait_for_timeout(500)
            print(f"    [mbox_cancel] {txt!r}", flush=True)
            return True
    except Exception: pass
    return False
def dlg(pg): return pg.locator(".el-dialog:visible").first
def save_download(pg, act, name, timeout=30000):
    with pg.expect_download(timeout=timeout) as di:
        act()
    f = di.value
    p = f"{SHOT}/{RUN}_{name}"
    f.save_as(p)
    return p, f.suggested_filename
def goto_sub(pg, k):
    pg.goto(f"{BASE}/?tab=matters&sub={k}", wait_until="networkidle"); pg.wait_for_timeout(2200)
    qwait(pg, k)
def pick_cond(pg, k, label):
    """快捷条件区 条件列下拉: 点开→按选项全文本(中文(码))点选"""
    sc = pane(pg, k).locator(".el-form").first
    sc.locator(".el-form-item", has_text="条件列").locator(".el-select").first.click()
    pg.wait_for_timeout(600)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=label).first.click()
    pg.wait_for_timeout(400)
def cond_input(pg, k, label):
    sc = pane(pg, k).locator(".el-form").first
    return sc.locator(f".el-form-item:has(label:text-is('{label}'))").locator("input").first
def open_adv(pg, k):
    pop = pg.locator(".el-popover:visible").filter(has=pg.locator(f"#advFile{k}"))
    if pop.count():  # 已开=不重点(重点=触发 toggle 关闭)
        return pop.first
    pane(pg, k).get_by_role("button", name="高级条件", exact=True).first.click()
    pg.wait_for_timeout(800)
    return pg.locator(".el-popover:visible").filter(has=pg.locator(f"#advFile{k}")).first
def adv_ensure(pg, k, retries=3):
    """带重试的开层: toggle 竞态兜底(关闭过渡期 :visible 假阳→复核 400ms 后仍见才算开·否则再点钮)"""
    for _ in range(retries):
        pop = pg.locator(".el-popover:visible").filter(has=pg.locator(f"#advFile{k}"))
        if pop.count():
            pg.wait_for_timeout(400)  # fade-out 过渡期 count 假阳兜底(步7 超时根因=s6 body_click 关层过渡未落定)
            if pop.count() and pop.first.is_visible():
                return pop.first
        pane(pg, k).get_by_role("button", name="高级条件", exact=True).first.click()
        pg.wait_for_timeout(900)
    return pg.locator(".el-popover:visible").filter(has=pg.locator(f"#advFile{k}")).first
def adv_row(pg, pop, i=0):
    """高级条件行 div=值 input 的 div 祖先三级(input→.el-input__wrapper→.el-input→行 div)"""
    return pop.locator("input[placeholder='值']").nth(i).locator("xpath=ancestor::div[3]")
def stat_val(pg, k, zh):
    """nb/na 统计值只读框(label=zh 的 form-item 内 input)"""
    return pane(pg, k).locator(f".el-form-item:has(label:text-is('{zh}'))").locator("input").first

with sync_playwright() as pw:
    b = pw.chromium.launch()
    ctx = b.new_context(accept_downloads=True)
    pg = ctx.new_page()
    pg.set_default_timeout(15000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:300]))
    pg.on("console", lambda m: console_errs.append(fmt_cmsg(m)) if m.type == "error" else None)
    pg.on("response", lambda r: bad_resp.append(f"{r.status} {r.url[:140]}") if r.status >= 400 else None)
    pg.on("response", lambda r: print(f"    [export-csv] {r.status}", flush=True) if "/export-csv" in r.url else None)

    if STAGE == "A":
        # ═══ 第一段 通用腿 ═══
        @step_try(1, "进页")
        def s1():
            pg.goto(f"{BASE}/?tab=matters", wait_until="networkidle"); pg.wait_for_timeout(2500)
            act = pg.locator(".el-tabs__item.is-active").first.inner_text().strip()
            ok(1, f"默认落在「生育津贴拨付确认」(实拍={act})", act == "生育津贴拨付确认", f"active={act}")
            qwait(pg, "ip")
            n = grid_rows(pg, "ip")
            ok(1, "ip 网格自动查询(记行数)", n >= 0, f"rows={n}")
            kv = pane(pg, "ip").locator(".kv").first.inner_text()[:60]
            ok(1, "页首灰字技术注记在位", len(kv) > 5, f"kv={kv!r}…")
            tabs = pg.locator(".el-tabs__item").evaluate_all("els => els.map(e => e.textContent.trim())")
            want = ["生育津贴拨付确认", "省医保退休补缴", "工伤认定", "工伤等级鉴定", "工伤信息查询",
                    "工亡信息查询", "生育津贴查询", "退休申报", "退休待遇审批", "月结算汇总", "提醒事项管理"]
            ok(1, f"11 页签名与 §3 一致(实拍={len(tabs)} 签)", tabs == want, f"tabs={tabs}",
               "" if tabs == want else "🚨")

        @step_try(2, "快捷条件区")
        def s2():
            sc = pane(pg, "ip").locator(".el-form").first
            ph = cond_input(pg, "ip", "值").get_attribute("placeholder")
            ok(2, f"值框 placeholder=「等值或前缀」(实拍={ph!r})", ph == "等值或前缀", f"ph={ph!r}",
               "" if ph == "等值或前缀" else "🚨")
            sc.locator(".el-form-item", has_text="条件列").locator(".el-select").first.click()
            pg.wait_for_timeout(700)
            its = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").evaluate_all(
                "els => els.slice(0, 12).map(e => e.textContent.trim())")
            ok(2, f"条件列选项=中文+(码) 现状增注(前几={its[:4]})", len(its) > 0 and all("(" in x for x in its),
               f"opts={its[:8]}")
            pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="姓名").first.click()
            pg.wait_for_timeout(400)
            sc.locator(".el-form-item", has_text="匹配").locator(".el-select").first.click()
            pg.wait_for_timeout(600)
            ms = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").evaluate_all(
                "els => els.map(e => e.textContent.trim())")
            ok(2, f"匹配下拉=精确/前缀(实拍={ms})", ms == ["精确", "前缀"], f"modes={ms}",
               "" if ms == ["精确", "前缀"] else "🚨")
            pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="精确").first.click()

        @step_try(3, "条件查询与清条件")
        def s3():
            cond_input(pg, "ip", "值").fill("测试员工甲")
            pane(pg, "ip").get_by_role("button", name="查询", exact=True).first.click(); qwait(pg, "ip")
            n1 = grid_rows(pg, "ip")
            ok(3, "姓名=测试员工甲+精确→查询生效(记行数·0=库内无此人)", n1 >= 0, f"rows={n1}")
            pane(pg, "ip").get_by_role("button", name="清条件", exact=True).first.click()
            pg.wait_for_timeout(1500); qwait(pg, "ip")
            v = cond_input(pg, "ip", "值").input_value()
            c0 = pane(pg, "ip").locator(".el-form").first.locator(
                ".el-form-item", has_text="条件列").locator(".el-select").first.inner_text()
            ok(4, f"清条件→值清空({v!r})+条件列回 placeholder(实拍={c0!r})+自动重查", v == "",
               f"val={v!r} col={c0!r} rows={grid_rows(pg, 'ip')}")

        @step_try(5, "高级条件弹层")
        def s5():
            pop = open_adv(pg, "ip")
            txt = pop.inner_text() if pop.count() else ""
            ok(5, "弹层开", pop.count() > 0, f"visible={pop.count()}")
            for lbl in ("同时满足(且)", "任一满足(或)"):  # el-radio-button=非 button role·按文本域断
                ok(5, f"条件间关系钮「{lbl}」在位", pop.locator(".el-radio-button", has_text=lbl).count() > 0, lbl)
            for lbl in ("加一行", "清空", "按组合查询", "导出条件", "导入条件"):
                ok(5, f"「{lbl}」在位", pop.get_by_role("button", name=lbl, exact=True).count() > 0, lbl)
            ok(5, "空态灰字「暂无条件行」", "暂无条件行" in txt, f"hint={'暂无条件行' in txt}")
            pop.get_by_role("button", name="加一行", exact=True).first.click(); pg.wait_for_timeout(500)
            row = adv_row(pg, pop)
            nsel = row.locator(".el-select").count()
            ok(5, f"加一行→行结构 选字段+操作符+值+删(实拍 行内 select 数={nsel}·值框在={row.locator('input[placeholder=' + chr(39) + '值' + chr(39) + ']').count()})",
               nsel == 2, f"nsel={nsel}")
            row.locator(".el-select").nth(1).click(); pg.wait_for_timeout(500)
            ops = pop.locator(".el-select-dropdown:visible .el-select-dropdown__item").evaluate_all(
                "els => els.map(e => e.textContent.trim())")
            want_ops = ["等于", "不等于", "包含", "前缀", "大于", "大于等于", "小于", "小于等于"]
            ok(5, f"操作符 8 项逐字(实拍={ops})", ops == want_ops, f"ops={ops}",
               "" if ops == want_ops else "🚨")

        @step_try(6, "组合查询")
        def s6():
            pop = open_adv(pg, "ip")
            row = adv_row(pg, pop)
            row.locator(".el-select").first.click(); pg.wait_for_timeout(500)
            pop.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="姓名").first.click()
            pg.wait_for_timeout(400)
            row.locator(".el-select").nth(1).click(); pg.wait_for_timeout(500)
            pop.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="等于").first.click()
            pg.wait_for_timeout(400)
            row.locator("input").last.fill("测试员工甲")
            pop.get_by_role("button", name="按组合查询", exact=True).first.click()
            pg.wait_for_timeout(1800); qwait(pg, "ip")
            ok(6, "组合条件查询生效(网格刷新·记行数)", grid_rows(pg, "ip") >= 0, f"rows={grid_rows(pg, 'ip')}")
            body_click(pg)

        @step_try(7, "导出/导入条件")
        def s7():
            pop = adv_ensure(pg, "ip")
            p, sfn = save_download(pg, lambda: adv_ensure(pg, "ip").get_by_role("button", name="导出条件", exact=True).first.click(),
                                   "cond_ip.json")
            ok(7, f"导出条件→JSON 下载({sfn})", sfn.endswith(".json") and "查询条件" in sfn, f"file={Path(p).name}")
            ts = toast(pg)
            ok(7, f"绿 toast「条件已导出 JSON 文件(含高级组合与快捷条件)」", any("条件已导出 JSON 文件" in t for t in ts),
               f"toast={ts}", "✅" if any("条件已导出 JSON 文件" in t for t in ts) else "🚨")
            # (c) 乱文件→红 导入失败
            pg.locator(f"#advFileip").first.set_input_files(BOGUS_JSON); pg.wait_for_timeout(1200)
            ts = toast(pg)
            ok(8, "乱文件→红「导入失败: 不是本系统导出的条件文件」", any("导入失败" in t and "不是本系统导出的条件文件" in t for t in ts),
               f"toast={ts}", "✅" if any("导入失败" in t for t in ts) else "🚨")
            # (b) 本页签文件→已导入 N 行
            pg.locator("#advFileip").first.set_input_files(p); pg.wait_for_timeout(1800); qwait(pg, "ip")
            ts = toast(pg)
            ok(8, "本页签条件文件→绿「已导入 N 行组合条件并按其查询」", any("已导入" in t and "行组合条件" in t for t in ts),
               f"toast={ts}", "✅" if any("已导入" in t for t in ts) else "🚨")
            # (c) 跨页签文件: 先去 tdis 导出它的条件, 再回 ip 导入
            pg.locator("#tab-tdis").click(); pg.wait_for_timeout(1800); qwait(pg, "tdis")
            adv_ensure(pg, "tdis")
            p2, _ = save_download(pg, lambda: adv_ensure(pg, "tdis").get_by_role("button", name="导出条件", exact=True).first.click(),
                                  "cond_tdis.json")
            pg.locator("#tab-ip").click(); pg.wait_for_timeout(1800); qwait(pg, "ip")
            adv_ensure(pg, "ip")
            pg.locator("#advFileip").first.set_input_files(p2); pg.wait_for_timeout(1800)
            ts = toast(pg)
            hit_warn = any("条件文件来自页签" in t for t in ts)
            ok(8, f"跨页签文件→多一条黄「条件文件来自页签『生育津贴查询』…」(记实际页签名)", hit_warn,
               f"toast={ts}", "✅" if hit_warn else "🚨")
            body_click(pg)

        @step_try(9, "字段面板")
        def s9():
            sc = pane(pg, "ip")
            fb = sc.get_by_role("button", name=re.compile(r"^字段\(")).first
            fb.click(); pg.wait_for_timeout(800)
            pop = pg.locator(".el-popover:visible").first
            txt = pop.inner_text() if pop.count() else ""
            ok(9, f"面板=全选/默认前12列/「勾选即存, 下次进入保持」灰字",
               pop.get_by_role("button", name="全选").count() > 0 and pop.get_by_role("button", name="默认前12列").count() > 0
               and "勾选即存" in txt and "下次进入保持" in txt, f"txt[:60]={txt[:60]!r}")
            th0 = sc.locator(".el-table__header th").evaluate_all(
                "els => els.filter(e => !e.classList.contains('gutter')).length")
            cbs = pop.locator(".el-checkbox")
            cbs.first.click(); pg.wait_for_timeout(900)
            th1 = sc.locator(".el-table__header th").evaluate_all(
                "els => els.filter(e => !e.classList.contains('gutter')).length")
            ok(9, f"取消勾选→网格列即时减(列 {th0}→{th1})", th1 == th0 - 1, f"{th0}→{th1}",
               "✅" if th1 == th0 - 1 else "🚨")
            cbs.first.click(); pg.wait_for_timeout(900)
            th2 = sc.locator(".el-table__header th").evaluate_all(
                "els => els.filter(e => !e.classList.contains('gutter')).length")
            ok(9, f"再勾选→列还原({th1}→{th2})", th2 == th0, f"{th1}→{th2}", "✅" if th2 == th0 else "🚨")
            body_click(pg)
            pg.evaluate("localStorage.removeItem('wb.gridcols.matters.ip')"); pg.wait_for_timeout(200)

        @step_try(10, "导出三腿(tdis 小表承载)")
        def s10():
            pg.locator("#tab-tdis").click(); pg.wait_for_timeout(2000); qwait(pg, "tdis")
            pn = pane(pg, "tdis")
            dd = pn.locator(".el-dropdown").first
            # EP 下拉件类名=el-dropdown-menu__item(g27_iso2 定谳)·caret hover 出菜单(trigger=hover)
            dd.locator(".el-button").nth(1).hover(); pg.wait_for_timeout(700)
            its = pg.locator(".el-dropdown-menu:visible .el-dropdown-menu__item").evaluate_all(
                "els => els.map(e => e.textContent.trim())")
            ok(10, f"导出分裂钮下拉两件(hover 出·实拍={its})", its == ["服务端导出(全量)", "客户端导出(当前页)"], f"items={its}",
               "" if its == ["服务端导出(全量)", "客户端导出(当前页)"] else "🚨")
            body_click(pg)
            # 网格侧性别列翻译对照(fmtCol=批6 接线·导出通路是否随翻=本腿焦点)
            grid_sex = "(无行)"
            try:
                r0 = pn.locator(".el-table__body tr.el-table__row").first
                hd0 = pn.locator(".el-table__header th").evaluate_all(
                    "els => els.filter(e => !e.classList.contains('gutter')).map(e => e.textContent.trim().split('\\n')[0])")
                if "性别" in hd0 and r0.count():
                    grid_sex = r0.locator("td").nth(hd0.index("性别")).inner_text().strip()
            except Exception:
                pass
            p, sfn = save_download(pg, lambda: pn.locator(".el-dropdown .el-button").first.click(),
                                   "dl_tdis_server.csv", timeout=60000)
            ok(10, f"主钮=服务端导出全量 CSV({sfn})", sfn.endswith(".csv"), f"file={Path(p).name}")
            txt = Path(p).read_text(encoding="utf-8-sig", errors="replace")
            lines = txt.splitlines()
            ok(10, f"服务端 CSV 出数(数据行={max(0, len(lines) - 1)})", len(lines) > 1, f"lines={len(lines)}")
            def csvcell(s):
                s = s.strip()
                m = re.match(r'^="(.*)"$', s)  # 导出器 Excel 防转换包形 ="x"
                return m.group(1) if m else s
            hd = lines[0].split(",") if lines else []
            ix = next((i for i, h in enumerate(hd) if h.startswith("性别")), None)
            if ix is not None:
                vals = sorted({csvcell(ln.split(",")[ix]) for ln in lines[1:] if len(ln.split(",")) > ix})
                translated = bool(vals) and set(vals) <= {"男", "女", ""}
                # 手册 q4 预期「性别列显中文(码表翻译)」: 网格 fmtCol 批6 接线有翻译, 导出通路原样出裸码
                # (g27_iso2 实锚: 默认 12 列不含性别列=网格侧对照不可见; CSV 值域裸码 1/2 包 ="x" 形)
                ok(10, f"导出 CSV 性别列显中文(实拍值域={vals[:6]}·{len([v for v in vals if v])} 值)",
                   translated, f"csv_vals={vals[:6]}", "✅" if translated else "⚠️")
            else:
                ok(10, "CSV 头含「性别」列", False, f"head={hd[:10]}", "⚠️")
            # 客户端导出(当前页·hover 出菜单再点)
            dd.locator(".el-button").nth(1).hover(); pg.wait_for_timeout(700)
            p2, sfn2 = save_download(pg, lambda: pg.locator(
                ".el-dropdown-menu:visible .el-dropdown-menu__item", has_text="客户端导出(当前页)").first.click(),
                "dl_tdis_client.csv", timeout=30000)
            t2 = Path(p2).read_text(encoding="utf-8-sig", errors="replace")
            ok(10, f"客户端导出=当前页 CSV({sfn2}·数据行={max(0, len(t2.splitlines()) - 1)})",
               len(t2.splitlines()) > 1, f"lines={len(t2.splitlines())}")
            # 空数据黄门
            pick_cond(pg, "tdis", "姓名")
            cond_input(pg, "tdis", "值").fill("zzzz无此人")
            pn.get_by_role("button", name="查询", exact=True).first.click(); qwait(pg, "tdis")
            ok(10, f"过滤后 0 行(实拍={grid_rows(pg, 'tdis')})", grid_rows(pg, "tdis") == 0, f"rows={grid_rows(pg, 'tdis')}")
            pn.locator(".el-dropdown .el-button").first.click(); pg.wait_for_timeout(600)
            ts = toast(pg)
            hit = any("无可导出数据，请重新设置查询条件后再导出" in t for t in ts)
            ok(10, "网格空点导出→黄「无可导出数据，请重新设置查询条件后再导出」", hit, f"toast={ts}",
               "✅" if hit else "🚨")
            pn.get_by_role("button", name="清条件", exact=True).first.click(); pg.wait_for_timeout(1200); qwait(pg, "tdis")

        @step_try(11, "翻页灰字两形")
        def s11():
            pg.locator("#tab-ip").click(); pg.wait_for_timeout(1800); qwait(pg, "ip")  # 显式切到 ip(r3 隐藏 pane 读灰字抖动)
            h_ip = pane(pg, "ip").locator(".wb-pager, [class*=pager]").first
            t_ip = pane(pg, "ip").locator("text=倒序, 最新在前").first
            ok(11, "ip 灰字=「按…倒序, 最新在前 — 用条件定位最快」形", t_ip.count() > 0,
               t_ip.inner_text()[:50] if t_ip.count() else "(未命中)")
            pg.locator("#tab-tdir").click(); pg.wait_for_timeout(2000); qwait(pg, "tdir")
            t_dir = pane(pg, "tdir").locator("text=主键升序同旧系统").first
            ok(11, f"tdir 灰字=「主键升序同旧系统, 新提交行在尾页…」形(实拍={t_dir.inner_text()[:40] if t_dir.count() else '?'})",
               t_dir.count() > 0, "tdir_hint")
            ok(11, f"tdir 出数(记行数={grid_rows(pg, 'tdir')}·手册注 TC03 数据面 1 行如实)", grid_rows(pg, "tdir") >= 0,
               f"rows={grid_rows(pg, 'tdir')}")

        # ═══ 第二段 ip(步12 高亮并入 ip2 行点击) ═══
        @step_try(12, "ip 空选门")
        def s12():
            pg.locator("#tab-ip").click(); pg.wait_for_timeout(1800); qwait(pg, "ip")
            pane(pg, "ip").get_by_role("button", name="支付确认", exact=True).first.click()
            pg.wait_for_timeout(600)
            ts = toast(pg)
            hit = any("请选择一条生育津贴信息！" in t for t in ts)
            ok(12, "不选行点支付确认→红「请选择一条生育津贴信息！」", hit, f"toast={ts}",
               "✅" if hit else "🚨")

        @step_try(13, "ip 弹窗(确认弹窗视图)")
        def s13():
            mbox_cancel(pg)
            pn = pane(pg, "ip")
            if grid_rows(pg, "ip") == 0:  # 步6/8 组合条件残留(姓名=测试员工甲 库内 0 行)→清条件还原全量再选行
                pn.get_by_role("button", name="清条件", exact=True).first.click()
                pg.wait_for_timeout(1500); qwait(pg, "ip")
            r0 = pn.locator(".el-table__body tr.el-table__row").first
            r0.click(); pg.wait_for_timeout(700)
            ok(12, "行点击高亮(current-row·步12 并腿)", r0.evaluate("e => e.classList.contains('current-row')"),
               "row0")
            pn.get_by_role("button", name="支付确认", exact=True).first.click(); pg.wait_for_timeout(1500)
            d = dlg(pg)
            t = d.locator(".el-dialog__title").inner_text()
            ok(13, f"弹窗「生育津贴确认」(实拍={t})", t == "生育津贴确认", f"title={t}",
               "" if t == "生育津贴确认" else "🚨")
            ro_lab = d.locator(".el-form-item label").evaluate_all("els => els.map(e => e.textContent.trim())")
            want_ro = ["公民身份号码", "姓名", "性别", "出生日期", "结算单元名称",
                       "日期", "生育补助金", "费款所属期", "确认人", "确认日期", "确认机构"]
            edit_lab = [x for x in ro_lab if x in ("合同开始日期", "合同终止日期", "工资是否发放",
                                                   "拨付单位生育补助金(atc042_dw)", "拨付个人生育补助金(atc042_gr)")]
            ok(13, f"上半 11 只读框 label 逐字(实拍={ro_lab[:11]})", all(w in ro_lab for w in want_ro),
               f"labels={ro_lab}", "" if all(w in ro_lab for w in want_ro) else "🚨")
            ok(13, f"下半可录 5 框在位(实拍={edit_lab})", edit_lab == ["合同开始日期", "合同终止日期",
               "工资是否发放", "拨付单位生育补助金(atc042_dw)", "拨付个人生育补助金(atc042_gr)"], f"edit={edit_lab}",
               "" if len(edit_lab) == 5 else "🚨")
            dis_cnt = d.locator("input[disabled], .el-input.is-disabled input").count()
            v219 = d.locator(".el-form-item:has(label:text-is('确认人')) input").first.input_value()
            v236 = d.locator(".el-form-item:has(label:text-is('确认日期')) input").first.input_value()
            ok(13, f"确认人=当前经办人(实拍={v219!r})·确认日期=当日(实拍={v236!r})",
               "贾" in v219 and v236.startswith("2026-12-23"), f"219={v219!r} 236={v236!r}",
               "" if ("贾" in v219) else "⚠️")
            ok(13, f"只读框 disabled(实拍 disabled 数={dis_cnt}≥11)", dis_cnt >= 11, f"dis={dis_cnt}")
            # ip4 无修改门(门在写前 matters.js:704=安全·零写)
            d.get_by_role("button", name="确认", exact=True).first.click(); pg.wait_for_timeout(600)
            ts = toast(pg)
            hit = any("数据没有修改！" in t for t in ts)
            ok(14, "什么都不改点「确认」→黄「数据没有修改！」(零写·门先于保存)", hit, f"toast={ts}",
               "✅" if hit else "🚨")
            pr = d.get_by_role("button", name="打印拨付单", exact=True).first
            pr_dis = pr.evaluate("e => e.disabled")
            pr_ttl = pr.get_attribute("title") or ""
            ok(15, f"「打印拨付单」灰+悬浮注记(实拍 disabled={pr_dis}·title={pr_ttl[:30]!r})",
               pr_dis is True and "打印族挂账" in pr_ttl, f"dis={pr_dis} title={pr_ttl[:40]!r}", "✅" if pr_dis else "🚨")
            d.get_by_role("button", name="关闭", exact=True).click(); pg.wait_for_timeout(1500); qwait(pg, "ip")
            ok(16, "「关闭」→弹窗关+网格自动刷新", pg.locator(".el-dialog:visible").count() == 0,
               f"rows={grid_rows(pg, 'ip')}")
            shot(pg, "s13_ipdlg")

        # ═══ 第三段 iw ═══
        @step_try(17, "iw 空选双门")
        def s17():
            goto_sub(pg, "iw")
            pn = pane(pg, "iw")
            n = grid_rows(pg, "iw")
            ok(17, f"iw 网格出数(记行数={n})", n >= 0, f"rows={n}")
            pn.get_by_role("button", name="修改", exact=True).first.click(); pg.wait_for_timeout(600)
            ts = toast(pg)
            ok(18, "不选行点「修改」→黄「请选择一条补缴信息！」", any("请选择一条补缴信息！" in t for t in ts),
               f"toast={ts}", "✅" if any("请选择一条补缴信息！" in t for t in ts) else "🚨")
            pn.get_by_role("button", name="删除", exact=True).first.click(); pg.wait_for_timeout(600)
            ts = toast(pg)
            hit = any("请选择一条到账信息！" in t for t in ts)
            ok(19, "不选行点「删除」→黄「请选择一条到账信息！」(旧文案 quirk=补缴页签说到账·如实)", hit, f"toast={ts}",
               "✅" if hit else "🚨")

        @step_try(20, "iw 新增弹窗+检索带入")
        def s20():
            pn = pane(pg, "iw")
            pn.get_by_role("button", name="新增", exact=True).first.click(); pg.wait_for_timeout(1500)
            d = dlg(pg)
            t = d.locator(".el-dialog__title").inner_text()
            ok(20, f"弹窗「补缴信息新增」(实拍={t})", t == "补缴信息新增", f"title={t}",
               "" if t == "补缴信息新增" else "🚨")
            w = d.evaluate("e => e.style.width || getComputedStyle(e).width")
            vw = pg.evaluate("window.innerWidth")
            ok(20, f"宽 85%(实拍={w!r}·视口 {vw}px→0.85≈{int(vw * 0.85)}px)",
               "%" in w or abs(int(re.sub(r"\D", "", w) or 0) - vw * 0.85) < 60, f"w={w!r} vw={vw}")
            ph = d.locator(".el-form-item:has(label:text-is('检索员工(身份证前缀)')) input").first.get_attribute("placeholder")
            ok(20, f"检索框 placeholder「如: 2201」(实拍={ph!r})", ph == "如: 2201", f"ph={ph!r}",
               "" if ph == "如: 2201" else "🚨")
            bring = d.get_by_role("button", name="带入该员工", exact=True).first
            ok(20, f"「带入该员工」未选行时灰(实拍 disabled={bring.evaluate('e => e.disabled')})",
               bring.evaluate("e => e.disabled") is True, "bring_disabled")
            # 查无此人→黄 未检索到员工
            d.locator(".el-form-item:has(label:text-is('检索员工(身份证前缀)')) input").first.fill("999999999999")
            d.get_by_role("button", name="检索", exact=True).first.click(); pg.wait_for_timeout(1500)
            ts = toast(pg)
            ok(21, "查无此人→黄「未检索到员工」", any("未检索到员工" in t2 for t2 in ts), f"toast={ts}",
               "✅" if any("未检索到员工" in t2 for t2 in ts) else "🚨")
            # 真检索→三列表
            d.locator(".el-form-item:has(label:text-is('检索员工(身份证前缀)')) input").first.fill("22010219961105")
            d.get_by_role("button", name="检索", exact=True).first.click(); pg.wait_for_timeout(1800)
            qt = d.locator(".el-table").first
            hd = qt.locator(".el-table__header th").evaluate_all(
                "els => els.filter(e => !e.classList.contains('gutter')).map(e => e.textContent.trim())")
            qr = qt.locator(".el-table__body tr.el-table__row").count()
            ok(21, f"检索出三列表 身份证号/姓名/单位名称(实拍={hd}·{qr} 行)", hd == ["身份证号", "姓名", "单位名称"] and qr > 0,
               f"hd={hd} rows={qr}", "" if qr > 0 else "⚠️")
            if qr > 0:
                qt.locator(".el-table__body tr.el-table__row").first.click(); pg.wait_for_timeout(500)
                bring.click(); pg.wait_for_timeout(1200)
                v002 = d.locator(".el-form-item:has(label:text-is('公民身份号码')) input").first.input_value()
                v004 = d.locator(".el-form-item:has(label:text-is('单位名称')) input").first.input_value()
                v019 = d.locator(".el-form-item:has(label:text-is('经办人')) input").first.input_value()
                ok(22, f"带入回填: 身份证={v002[:14]}…·单位={v004[:16]}…·经办人预填={v019!r}",
                   v002.startswith("22010219961105") and v004 != "" and v019 != "",
                   f"002={v002!r} 004={v004[:20]!r} 019={v019!r}", "" if v002 else "🚨")
                lab = [x for x in d.locator(".el-form-item label").evaluate_all(
                    "els => els.map(e => e.textContent.trim())") if x != "检索员工(身份证前缀)"]
                want = ["公民身份号码", "姓名", "性别", "单位名称", "补缴基数",
                        "视同缴费月数", "实际缴费月数（含转入）(atc403)", "补缴月数", "个人补缴",
                        "单位补缴", "公务员补缴", "大额补缴", "合计", "备注",
                        "经办人", "经办日期", "经办机构"]
                ok(23, f"弹窗 17 框逐字(实拍={len(lab)} 框·检索区单列另计)", lab == want, f"labels={lab}",
                   "" if lab == want else "🚨")
                # iw5 合计联动(不保存)
                d.locator(".el-form-item:has(label:text-is('个人补缴')) input").first.fill("150")
                d.locator(".el-form-item:has(label:text-is('单位补缴')) input").first.fill("0")
                d.locator(".el-form-item:has(label:text-is('公务员补缴')) input").first.fill("0")
                d.locator(".el-form-item:has(label:text-is('大额补缴')) input").first.fill("0")
                pg.wait_for_timeout(700)
                v409 = d.locator(".el-form-item:has(label:text-is('合计')) input").first.input_value()
                ok(24, f"四金额联动→合计自动=150.00(实拍={v409!r}·只显不存=零写)", v409 == "150.00",
                   f"409={v409!r}", "✅" if v409 == "150.00" else "🚨")
            d.get_by_role("button", name="关闭", exact=True).click(); pg.wait_for_timeout(1500); qwait(pg, "iw")
            ok(20, "弹窗关闭(零写·保存未点)+网格刷新", pg.locator(".el-dialog:visible").count() == 0,
               f"rows={grid_rows(pg, 'iw')}")
            shot(pg, "s20_iwdlg")

        # ═══ 第四段 tdil/tdim ═══
        @step_try(25, "tdil 空选门")
        def s25():
            goto_sub(pg, "tdil")
            pn = pane(pg, "tdil")
            n = grid_rows(pg, "tdil")
            ok(25, f"tdil 网格出数(记行数={n})", n >= 0, f"rows={n}")
            pn.get_by_role("button", name="修改", exact=True).first.click(); pg.wait_for_timeout(600)
            ts = toast(pg)
            ok(25, "不选行「修改」→黄「请选择一条数据!」", any("请选择一条数据!" in t for t in ts), f"toast={ts}",
               "✅" if any("请选择一条数据!" in t for t in ts) else "🚨")
            pn.get_by_role("button", name="删除", exact=True).first.click(); pg.wait_for_timeout(600)
            ts = toast(pg)
            ok(25, "不选行「删除」→黄「无可操作数据！」", any("无可操作数据！" in t for t in ts), f"toast={ts}",
               "✅" if any("无可操作数据！" in t for t in ts) else "🚨")

        @step_try(26, "tdil 新增弹窗")
        def s26():
            pn = pane(pg, "tdil")
            pn.get_by_role("button", name="新增", exact=True).first.click(); pg.wait_for_timeout(1500)
            d = dlg(pg)
            t = d.locator(".el-dialog__title").inner_text()
            ok(26, f"弹窗「工伤认定」(实拍={t})", t == "工伤认定", f"title={t}", "" if t == "工伤认定" else "🚨")
            ph = d.locator(".el-form-item:has(label:text-is('检索员工(身份证前缀)')) input").first.get_attribute("placeholder")
            ok(26, f"检索框 placeholder「输入身份证号或姓名查询」(实拍={ph!r})", ph == "输入身份证号或姓名查询", f"ph={ph!r}",
               "" if ph == "输入身份证号或姓名查询" else "🚨")
            # tl4 不带人保存门(门在写前=安全零写)
            d.get_by_role("button", name="保存", exact=True).first.click(); pg.wait_for_timeout(600)
            ts = toast(pg)
            ok(27, "不带人直接「保存」→黄「请先检索并选择员工!」(零写)", any("请先检索并选择员工" in t2 for t2 in ts),
               f"toast={ts}", "✅" if any("请先检索并选择员工" in t2 for t2 in ts) else "🚨")
            # tl2 检索带入
            d.locator(".el-form-item:has(label:text-is('检索员工(身份证前缀)')) input").first.fill("22010219961105")
            d.get_by_role("button", name="检索", exact=True).first.click(); pg.wait_for_timeout(1800)
            qt = d.locator(".el-table").first
            qr = qt.locator(".el-table__body tr.el-table__row").count()
            ok(27, f"检索出人员列表(实拍={qr} 行)", qr > 0, f"rows={qr}", "⚠️" if qr == 0 else "")
            if qr > 0:
                qt.locator(".el-table__body tr.el-table__row").first.click(); pg.wait_for_timeout(500)
                d.get_by_role("button", name="带入该员工", exact=True).first.click(); pg.wait_for_timeout(1200)
                v002 = d.locator(".el-form-item:has(label:text-is('公民身份号码')) input").first.input_value()
                ok(28, f"带入回填身份证(实拍={v002[:14]}…)", v002.startswith("22010219961105"), f"002={v002!r}",
                   "" if v002 else "🚨")
            lab = d.locator(".el-form-item label").evaluate_all("els => els.map(e => e.textContent.trim())")
            want_proj = ["工伤初发日期", "工伤认定日期", "工伤报销日期", "工伤报销金额",
                         "认定说明·项目区二现", "经办日期", "经办人", "经办机构"]
            ok(29, f"项目信息区 8 件含「认定说明·项目区二现」(实拍={lab})", all(w in lab for w in want_proj),
               f"labels={lab}", "" if all(w in lab for w in want_proj) else "🚨")
            n_sm = sum(1 for x in lab if x.startswith("认定说明"))
            ok(29, f"认定说明两区二现(实拍 {n_sm} 处=人员信息区+项目信息区)", n_sm == 2, f"count={n_sm}",
               "✅" if n_sm == 2 else "🚨")
            d.get_by_role("button", name="关闭", exact=True).click(); pg.wait_for_timeout(1200)
            ok(26, "弹窗关闭(零写·保存未点)", pg.locator(".el-dialog:visible").count() == 0, "closed")

        @step_try(30, "tdim 新增灰+修改弹窗")
        def s30():
            goto_sub(pg, "tdim")
            pn = pane(pg, "tdim")
            n = grid_rows(pg, "tdim")
            ok(30, f"tdim 网格出数(记行数={n})", n >= 0, f"rows={n}")
            add = pn.get_by_role("button", name="新增", exact=True).first
            ok(31, f"「新增」灰=现状(单435 遮蔽·实拍 disabled={add.evaluate('e => e.disabled')})",
               add.evaluate("e => e.disabled") is True, "add_disabled", "✅" if add.evaluate("e => e.disabled") else "🚨")
            pn.get_by_role("button", name="删除", exact=True).first.click(); pg.wait_for_timeout(600)
            ts = toast(pg)
            ok(31, "不选行「删除」→黄「无可操作数据！」(tm4 空选腿)", any("无可操作数据！" in t for t in ts),
               f"toast={ts}", "✅" if any("无可操作数据！" in t for t in ts) else "🚨")
            pn.locator(".el-table__body tr.el-table__row").first.click(); pg.wait_for_timeout(600)
            pn.get_by_role("button", name="修改", exact=True).first.click(); pg.wait_for_timeout(1500)
            d = dlg(pg)
            t = d.locator(".el-dialog__title").inner_text()
            ok(32, f"选行「修改」→弹窗「工伤等级鉴定」(实拍={t})", t == "工伤等级鉴定", f"title={t}",
               "" if t == "工伤等级鉴定" else "🚨")
            nq = d.locator(".el-form-item", has_text="检索员工").count()
            ok(32, f"无检索选人区=现状(实拍 检索区 form-item 数={nq})", nq == 0, f"nq={nq}", "✅" if nq == 0 else "🚨")
            lab = d.locator(".el-form-item label").evaluate_all("els => els.map(e => e.textContent.trim())")
            g1 = ["公民身份号码", "姓名", "性别", "出生日期", "单位名称"]
            g2 = ["工伤初发日期", "工伤认定日期", "工伤报销日期", "工伤报销金额", "认定说明"]
            g3 = ["劳动鉴定申报日期", "伤残等级鉴定级别", "一次性伤残补助金", "鉴定说明",
                  "等级鉴定经办人", "等级鉴定经办机构", "等级鉴定经办日期"]
            ok(32, "三区 label 齐(人员 5/工伤认定 5/等级鉴定 7)", all(w in lab for w in g1 + g2 + g3),
               f"labels={lab}", "" if all(w in lab for w in g1 + g2 + g3) else "🚨")
            v119 = d.locator(".el-form-item:has(label:text-is('等级鉴定经办人')) input").first.input_value()
            dis3 = d.locator(".el-form-item:has(label:text-is('等级鉴定经办人')) input").first.evaluate("e => e.disabled")
            ok(32, f"等级鉴定经办三件只读(实拍 119={v119!r} disabled={dis3})", dis3 is True, f"119={v119!r}")
            d.get_by_role("button", name="关闭", exact=True).click(); pg.wait_for_timeout(1200)
            ok(32, "弹窗关闭(零写·保存未点)", pg.locator(".el-dialog:visible").count() == 0, "closed")
            shot(pg, "s30_tdimdlg")

    else:
        pg.goto(f"{BASE}/?tab=matters", wait_until="networkidle"); pg.wait_for_timeout(2500)  # B 段独跑=自行进页(首跑教训: goto 只在 A 段 s1)
        # ═══ 第五段 tdiq/tdir/tdis 纯查询 ═══
        @step_try(33, "tdiq/tdis 纯查询")
        def s33():
            for k in ("tdiq", "tdis"):
                pg.locator(f"#tab-{k}").click(); pg.wait_for_timeout(2000); qwait(pg, k)
                pn = pane(pg, k)
                n = grid_rows(pg, k)
                ok(33, f"{k} 出数(记行数={n})", n >= 0, f"rows={n}")
                nw = sum(pn.get_by_role("button", name=b, exact=True).count() for b in
                         ("新增", "修改", "删除", "支付确认", "审批", "批量审批", "统计"))
                ok(33, f"{k} 无页签专属写键(实拍 写键数={nw})", nw == 0, f"write_btns={nw}",
                   "✅" if nw == 0 else "🚨")

        @step_try(34, "tdir 预置 8 行高级条件")
        def s34():
            pg.locator("#tab-tdir").click(); pg.wait_for_timeout(2000); qwait(pg, "tdir")
            pop = open_adv(pg, "tdir")
            n = pop.locator("input[placeholder='值']").count()
            ok(34, f"预置 8 行条件(实拍 值框数={n})", n == 8, f"n={n}", "" if n == 8 else "🚨")
            fields, ops = [], []
            for i in range(min(n, 8)):
                row = adv_row(pg, pop, i)
                fields.append(row.locator(".el-select").nth(0).inner_text().strip())
                ops.append(row.locator(".el-select").nth(1).inner_text().strip())
            ok(34, f"8 行字段已选好(实拍={fields})", all(f and f != "选字段" for f in fields), f"fields={fields}")
            ok(34, f"操作符已选(实拍={ops})", all(o in ("等于", "大于等于", "小于等于") for o in ops), f"ops={ops}",
               "" if all(o in ("等于", "大于等于", "小于等于") for o in ops) else "🚨")
            empties = [pop.locator("input[placeholder='值']").nth(i).input_value() for i in range(min(n, 8))]
            ok(34, f"值全空(实拍={empties})", all(v == "" for v in empties), f"vals={empties}")
            body_click(pg)

        @step_try(35, "三查询签导出")
        def s35():
            for k, tm in (("tdiq", 30000), ("tdir", 30000), ("tdis", 60000)):
                pg.locator(f"#tab-{k}").click(); pg.wait_for_timeout(1800); qwait(pg, k)
                p, sfn = save_download(pg, lambda k=k: pane(pg, k).locator(".el-dropdown .el-button").first.click(),
                                       f"dl_{k}.csv", timeout=tm)
                txt = Path(p).read_text(encoding="utf-8-sig", errors="replace")
                ok(35, f"{k} 导出 CSV(数据行={max(0, len(txt.splitlines()) - 1)})", len(txt.splitlines()) > 1,
                   f"file={Path(p).name} lines={len(txt.splitlines())}")

        # ═══ 第六段 tdic ═══
        @step_try(36, "tdic 空选门")
        def s36():
            goto_sub(pg, "tdic")
            pn = pane(pg, "tdic")
            n = grid_rows(pg, "tdic")
            ok(36, f"tdic 网格出数(记行数={n}·宽视图行多=分页 10/页)", n >= 0, f"rows={n}")
            pn.get_by_role("button", name="修改", exact=True).first.click(); pg.wait_for_timeout(600)
            ts = toast(pg)
            ok(36, "不选行「修改」→黄「请选择一条数据!」", any("请选择一条数据!" in t for t in ts), f"toast={ts}",
               "✅" if any("请选择一条数据!" in t for t in ts) else "🚨")
            pn.get_by_role("button", name="删除", exact=True).first.click(); pg.wait_for_timeout(600)
            ts = toast(pg)
            ok(36, "不选行「删除」→黄「无可操作数据！」(ic9 空选腿)", any("无可操作数据！" in t for t in ts),
               f"toast={ts}", "✅" if any("无可操作数据！" in t for t in ts) else "🚨")

        @step_try(37, "tdic 新增弹窗")
        def s37():
            pn = pane(pg, "tdic")
            pn.get_by_role("button", name="新增", exact=True).first.click(); pg.wait_for_timeout(1500)
            d = dlg(pg)
            t = d.locator(".el-dialog__title").inner_text()
            ok(37, f"弹窗「退休申报」(实拍={t})", t == "退休申报", f"title={t}", "" if t == "退休申报" else "🚨")
            ph = d.locator(".el-form-item:has(label:text-is('检索员工(身份证前缀)')) input").first.get_attribute("placeholder")
            ok(37, f"检索框 placeholder「输入公民身份号码或姓名查询已审批的信息」(实拍={ph!r})",
               ph == "输入公民身份号码或姓名查询已审批的信息", f"ph={ph!r}", "" if ph == "输入公民身份号码或姓名查询已审批的信息" else "🚨")
            # ic4 不带人点「审批」门(零写)
            d.get_by_role("button", name="审批", exact=True).first.click(); pg.wait_for_timeout(600)
            ts = toast(pg)
            ok(38, "不带人点弹窗内「审批」→黄「请先检索并选择员工!」(零写)", any("请先检索并选择员工" in t2 for t2 in ts),
               f"toast={ts}", "✅" if any("请先检索并选择员工" in t2 for t2 in ts) else "🚨")
            # ic2 检索带入
            d.locator(".el-form-item:has(label:text-is('检索员工(身份证前缀)')) input").first.fill("22010219961105")
            d.get_by_role("button", name="检索", exact=True).first.click(); pg.wait_for_timeout(1800)
            qt = d.locator(".el-table").first
            qr = qt.locator(".el-table__body tr.el-table__row").count()
            ok(38, f"检索三列表出数(实拍={qr} 行)", qr > 0, f"rows={qr}", "⚠️" if qr == 0 else "")
            if qr > 0:
                qt.locator(".el-table__body tr.el-table__row").first.click(); pg.wait_for_timeout(500)
                d.get_by_role("button", name="带入该员工", exact=True).first.click(); pg.wait_for_timeout(1200)
                lab = d.locator(".el-form-item label").evaluate_all("els => els.map(e => e.textContent.trim())")
                want9 = ["公民身份号码", "姓名", "性别", "户口所在地", "单位名称",
                         "联系电话", "结算单元名称", "参加工作时间", "险金户头名称"]
                ok(39, f"人员信息区 9 框逐字(实拍含={sum(1 for w in want9 if w in lab)}/9)", all(w in lab for w in want9),
                   f"labels={lab[:14]}", "" if all(w in lab for w in want9) else "🚨")
                v002 = d.locator(".el-form-item:has(label:text-is('公民身份号码')) input").first.input_value()
                dis9 = d.locator(".el-form-item:has(label:text-is('姓名')) input").first.evaluate("e => e.disabled")
                ok(39, f"9 框只读回填(实拍 002={v002[:14]}…·姓名框 disabled={dis9})",
                   v002.startswith("22010219961105") and dis9 is True, f"002={v002!r}", "" if v002 else "🚨")
                ph102 = d.locator(".el-form-item:has(label:text-is('申请退休年月')) input").first.get_attribute("placeholder")
                sel104 = d.locator(".el-form-item:has(label:text-is('审批退休标识'))").locator(".el-select").first
                w104 = sel104.locator(".el-select__wrapper").first
                dis104 = "is-disabled" in (sel104.get_attribute("class") or "") or \
                         (w104.count() > 0 and "is-disabled" in (w104.get_attribute("class") or ""))  # EP select disabled 类在 wrapper(B_r2 实锚: 根类无 is-disabled)
                ok(40, f"退休信息区: atc102 placeholder=yyyyMM(实拍={ph102!r})·atc104 灰只读(实拍={dis104})",
                   ph102 == "yyyyMM" and dis104, f"ph={ph102!r} 104dis={dis104}",
                   "" if (ph102 == "yyyyMM" and dis104) else "🚨")
            d.get_by_role("button", name="关闭", exact=True).click(); pg.wait_for_timeout(1200)
            ok(37, "弹窗关闭(零写·审批未点)", pg.locator(".el-dialog:visible").count() == 0, "closed")
            shot(pg, "s37_tdicdlg")

        # ═══ 第七段 tdiu ═══
        @step_try(41, "tdiu 审批门族")
        def s41():
            goto_sub(pg, "tdiu")
            pn = pane(pg, "tdiu")
            n = grid_rows(pg, "tdiu")
            ok(41, f"tdiu 网格出数(记行数={n})", n >= 0, f"rows={n}")
            hcb = pn.locator(".el-table__header .el-checkbox").count()
            bcb = pn.locator(".el-table__body .el-checkbox").count()
            ok(42, f"第一列勾选框(表头 1+行内 {bcb}·实拍 表头={hcb})", hcb >= 1 and bcb > 0, f"head={hcb} body={bcb}",
               "✅" if (hcb and bcb) else "🚨")
            pn.get_by_role("button", name="审批", exact=True).first.click(); pg.wait_for_timeout(600)
            ts = toast(pg)
            ok(42, "不选行点「审批」→红「请选择一条审核信息！」", any("请选择一条审核信息！" in t for t in ts),
               f"toast={ts}", "✅" if any("请选择一条审核信息！" in t for t in ts) else "🚨")
            pn.get_by_role("button", name="批量审批", exact=True).first.click(); pg.wait_for_timeout(600)
            ts = toast(pg)
            hit = any("请至少选择一条数据!" in t for t in ts)
            ok(43, "不勾任何行点「批量审批」→红「请至少选择一条数据!」(半角叹号逐字)", hit, f"toast={ts}",
               "✅" if hit else "🚨")

        @step_try(44, "tdiu 审批弹窗视图")
        def s44():
            mbox_cancel(pg)
            pn = pane(pg, "tdiu")
            pn.locator(".el-table__body tr.el-table__row").first.click(); pg.wait_for_timeout(600)
            pn.get_by_role("button", name="审批", exact=True).first.click(); pg.wait_for_timeout(1500)
            d = dlg(pg)
            t = d.locator(".el-dialog__title").inner_text()
            ok(44, f"弹窗「退休待遇审批」(实拍={t})", t == "退休待遇审批", f"title={t}", "" if t == "退休待遇审批" else "🚨")
            lab = d.locator(".el-form-item label").evaluate_all("els => els.map(e => e.textContent.trim())")
            ok(44, f"框域(实拍={lab})", lab == ["姓名", "公民身份号码", "申请退休年月",
               "审批标志", "审批额度"], f"labels={lab}", "" if len(lab) == 5 else "🚨")
            v105 = d.locator(".el-form-item:has(label:text-is('审批标志')) input").first.input_value()
            ok(44, f"审批标志固定显「1(未审核) → 2(审批)」(实拍={v105!r})", v105 == "1(未审核) → 2(审批)", f"105={v105!r}",
               "✅" if v105 == "1(未审核) → 2(审批)" else "🚨")
            v106 = d.locator(".el-form-item:has(label:text-is('审批额度')) input").first.input_value()
            dis = d.locator(".el-form-item:has(label:text-is('姓名')) input").first.evaluate("e => e.disabled")
            ok(44, f"审批额度按行预填(实拍={v106!r})+前三框只读(姓名 disabled={dis})", dis is True,
               f"106={v106!r}")
            d.get_by_role("button", name="关闭", exact=True).click(); pg.wait_for_timeout(1000)
            ok(44, "弹窗关闭(零写·保存未点)", pg.locator(".el-dialog:visible").count() == 0, "closed")

        # ═══ 第八段 nb(统计写键零点击·仅门拦腿+空钻取腿) ═══
        @step_try(45, "nb 月结算汇总")
        def s45():
            pg.locator("#tab-nb").click(); pg.wait_for_timeout(1800)
            pn = pane(pg, "nb")
            # nb pane 通用条件区在前(pane 首 .el-form=条件列/值/匹配·首跑实锚), nb 专属统计 form=业务年月 form-item 的祖先 form
            nbform = pn.locator(".el-form-item:has(label:text-is('业务年月'))").first.locator("xpath=ancestor::form[1]")
            lab = nbform.locator(".el-form-item label").evaluate_all("els => els.map(e => e.textContent.trim())")
            ok(45, f"条件区=「业务年月」+统计+重置(实拍 label={lab})", lab == ["业务年月"], f"labels={lab}")
            nb_tj = pn.get_by_role("button", name="统计", exact=True).first
            nb_rs = pn.get_by_role("button", name="重置", exact=True).first
            ok(45, f"「统计」「重置」两键在位(统计={nb_tj.count()}·重置={nb_rs.count()})", nb_tj.count() and nb_rs.count(), "btns")
            inp = nbform.locator(".el-form-item input").first
            v0 = inp.input_value()
            ok(45, f"年月默认当月(实拍={v0!r}·今天=2026-12·month 型输入框显 2026-12 形=v-model 202612 的显示形)",
               v0 == "2026-12", f"ym={v0!r}", "" if v0 == "2026-12" else "⚠️")
            # nb2 清空年月→统计→红门(门在写前 matters.js:509=零写)
            inp.click(); inp.fill(""); pg.keyboard.press("Enter"); body_click(pg); pg.wait_for_timeout(500)
            vc = inp.input_value()
            nb_tj.click(); pg.wait_for_timeout(700)
            ts = toast(pg)
            ok(46, f"年月清空({vc!r})点「统计」→红「请校验必录项!」(半角·零写)", vc == "" and any("请校验必录项!" in t for t in ts),
               f"toast={ts}", "✅" if any("请校验必录项!" in t for t in ts) else "🚨")
            # nb6 重置→年月回当月+9 值清空
            nb_rs.click(); pg.wait_for_timeout(900)
            vr = inp.input_value()
            vals = [stat_val(pg, "nb", f["zh"]).input_value() for f in
                    [{"zh": z} for z in ("应结算单位数", "已结算单位数", "未结算单位数", "到账笔数", "到账总额",
                                          "清欠单数", "清欠总额", "欠费单数", "欠费总额")]]
            ok(47, f"「重置」→年月回当月({vr!r}·显示形)+9 值清空(实拍={vals})", vr == "2026-12" and all(v == "" for v in vals),
               f"ym={vr!r} vals={vals}", "✅" if (vr == "2026-12" and all(v == "" for v in vals)) else "🚨")
            # nb5 没点过统计点统计值框→弹窗照开(有意差异立档·钻取=GET 只读)
            stat_val(pg, "nb", "应结算单位数").click(); pg.wait_for_timeout(1800)
            d = dlg(pg)
            t = d.locator(".el-dialog__title").inner_text() if d.count() else "(无弹窗)"
            ok(48, f"未统计点值框→弹窗照样打开(有意差异立档·实拍标题={t})", d.count() > 0, f"title={t}",
               "✅" if d.count() else "🚨")
            if d.count():
                d.get_by_role("button", name="关闭", exact=True).click(); pg.wait_for_timeout(800)
            ok(48, "钻取弹窗关闭", pg.locator(".el-dialog:visible").count() == 0, "closed")

        # ═══ 第九段 na(自动计算随进页触发=申报·手动键零点击) ═══
        @step_try(49, "na 提醒事项管理")
        def s49():
            pg.locator("#tab-na").click(); pg.wait_for_timeout(1200)
            pn = pane(pg, "na")
            btn = pn.get_by_role("button", name="开 始 计 算", exact=True).first
            ok(49, f"主色钮「开 始 计 算」字间空格逐字(实拍 count={btn.count()})", btn.count() == 1, "btn_verbatim",
               "✅" if btn.count() else "🚨")
            note = pn.locator("text=（计算需要时间，请您耐心等待）").first
            ok(49, "旁灰注「（计算需要时间，请您耐心等待）」", note.count() > 0, "note")
            # 自动计算已随切签触发(申报): 等 busy 完(至多 70s)
            for _ in range(140):
                if not btn.evaluate("e => e.classList.contains('is-loading')"): break
                pg.wait_for_timeout(500)
            ok(49, "进页自动「开始计算」完成(loading 解除·重算型零脏数据=手册 §7.1 申报)",
               not btn.evaluate("e => e.classList.contains('is-loading')"), "auto_calc_done")
            labs = ["当月协议到期", "下月协议到期", "当月合同到期", "下月合同到期", "欠费清单",
                    "当月达龄", "三个月内达龄", "半年内达龄"]
            vals = {}
            for z in labs:
                try: vals[z] = stat_val(pg, "na", z).input_value()
                except Exception: vals[z] = "(无框)"
            ok(50, f"8 只读计数值 label 逐字+回填(实拍={vals})", all(v != "(无框)" for v in vals.values()),
               f"vals={vals}", "" if all(v != "(无框)" for v in vals.values()) else "🚨")
            filled = [z for z in labs if vals[z] not in ("",)]
            empties = [z for z in labs if vals[z] == ""]
            # na3 有值框钻取(只读 GET); na4 空值框静默
            if filled:
                stat_val(pg, "na", filled[0]).click(); pg.wait_for_timeout(1800)
                d = dlg(pg)
                t = d.locator(".el-dialog__title").inner_text() if d.count() else "(无弹窗)"
                ok(51, f"点有值框({filled[0]}={vals[filled[0]]})→钻取弹窗(实拍标题={t}·NA_DLGS 逐字族)",
                   d.count() > 0, f"title={t}", "✅" if d.count() else "🚨")
                if d.count():
                    d.get_by_role("button", name="关闭", exact=True).click(); pg.wait_for_timeout(800)
            else:
                ok(51, "8 值全空→na3 有值钻取腿不可达(数据面现状记回报)", True, "all_empty", "⚠️")
            if empties:
                stat_val(pg, "na", empties[0]).click(); pg.wait_for_timeout(1000)
                nd = pg.locator(".el-dialog:visible").count()
                ok(52, f"点空值框({empties[0]})→静默无弹窗(旧空值门照搬·实拍弹窗数={nd})", nd == 0, f"dialogs={nd}",
                   "✅" if nd == 0 else "🚨")
            else:
                ok(52, "无空值框→na4 静默腿不可达(全有值=记现状)", True, f"vals={vals}", "⚠️")
            shot(pg, "s49_na")

        # ═══ 第十段 Console 全程 ═══
        ok(53, "F12 Console 全程零红字", len(console_errs) == 0 and len(errors) == 0,
           f"console_errs={len(console_errs)} {console_errs[:6]} pageerror={errors[:3]}",
           "🚨" if (console_errs or errors) else "✅")
        real_bad = [r for r in bad_resp if "/export-csv" not in r]
        if real_bad:
            ok(53, "HTTP 4xx/5xx 响应记录", False, f"bad_resp={real_bad[:8]}", "🚨")

    b.close()

print(f"== STAGE {STAGE} SUMMARY PASS={NP} FAIL={NF} ==", flush=True)
if console_errs:
    print("== CONSOLE_ERRORS ==")
    for c in console_errs: print("  ", c)
if errors:
    print("== PAGEERRORS ==")
    for c in errors: print("  ", c)
sys.exit(0 if NF == 0 else 1)
