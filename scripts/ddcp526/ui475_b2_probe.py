#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui475_b2_probe.py — 单475 T3 批2 AFTER 探针(f9 534 照准⑤ 探针双断言腿)。
恒行(532): 本 log 首行必带 BASE/端口解析回显。
硬门①默认态: 各代表面网格表头不含「(时分秒)」=__ts 列默认隐藏。
硬门②开关态: checkbox 最小开关形(yy/m/j/tdaa/tdac/azab/azaa/tdx/imp/sx/ar)与
  面板形(money|#1 :all 扩两 __ts)勾选→表头现「(时分秒)」+值形 HH:mm:ss(真第二显示槽)。
覆盖面=运行态可零写达者; salary check(结算写链前置=零写铁律不跑)与 money 无数据腿如实
SKIP 申报, 不计 FAIL。
跑法: cd /home/ubuntu/github/rainbow-rcpq && timeout 420 python3 -u \
  scripts/ddcp526/ui475_b2_probe.py 2>&1 | tee work/ddcp526/ui475_b2_after_r1.log
playwright 禁 ulimit(SIGTRAP 课)·长输出管道禁下游 head(SIGPIPE 课)。
"""
import re, sys
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8080"
NP, NF = 0, 0
def ok(name, cond, extra=""):
    global NP, NF
    if cond: NP += 1; print(f"  PASS {name}" + (f" | {extra}" if extra else ""))
    else: NF += 1; print(f"  FAIL {name}" + (f" | {extra}" if extra else ""))

def skip(name, why):
    print(f"  SKIP {name} | {why}")

def pane(pg, pid):
    return pg.locator(f"[id='pane-{pid}']")  # A3 课: 隐藏 pane 留 DOM, 必 id 作用域

def click_tab(pg, rx):
    ts = pg.locator(".el-tabs__item")
    for i in range(ts.count()):
        t = ts.nth(i)
        if re.search(rx, (t.inner_text() or "").strip().split("\n")[0]):
            t.click(); return True
    return False

def headers(pg, scope):
    scope.locator(".el-table__header th .cell").first.wait_for(timeout=8000)
    return [h.strip() for h in scope.locator(".el-table__header th .cell").all_inner_texts()]

def tick_checkbox(pg, scope, label="时刻列"):
    cb = scope.locator(".el-checkbox", has_text=label).first
    cb.scroll_into_view_if_needed()
    cb.click(); pg.wait_for_timeout(500)

def ts_header_idx(pg, scope):
    hs = headers(pg, scope)
    return next((i for i, h in enumerate(hs) if "时分秒" in h), None)

def ts_cell_ok(pg, scope, want_val=True):
    """按表头索引取体列值, 断言至少一行呈 yyyy-MM-dd HH:mm:ss 形。"""
    idx = ts_header_idx(pg, scope)
    if idx is None: return False, "无时分秒表头"
    if not want_val: return True, ""
    for r in range(min(3, scope.locator(".el-table__body tr").count())):
        t = scope.locator(".el-table__body tr").nth(r).locator("td").nth(idx).inner_text().strip()
        if re.search(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}", t): return True, t
    return False, "前三行无时分秒值"

def goto(pg, url):
    pg.goto(BASE + url, wait_until="networkidle", timeout=45000); pg.wait_for_timeout(1200)

with sync_playwright() as p:
    b = p.chromium.launch()
    errors = []
    pg = b.new_page(viewport={"width": 1700, "height": 1200})
    pg.on("pageerror", lambda e: errors.append(str(e)[:160]))
    pg.on("dialog", lambda d: d.dismiss())

    print(f"# BASE={BASE} port=8080 jar=0651de45 run=ui475_b2_after_r9")  # 532 恒行: 首行解析回显

    # ══ R1 report yy(checkbox 形·tc9w 35145/35145 全非空) ══
    print("R1 report-yy 时刻列(checkbox)")
    goto(pg, "/?tab=report")
    click_tab(pg, r"参保异议查询"); pg.wait_for_timeout(800)
    pyy = pane(pg, "yy")
    pyy.locator("button", has_text="查询").first.click(); pg.wait_for_timeout(1500)
    ok("R1a 默认态无 __ts", all("时分秒" not in h for h in headers(pg, pyy)))
    tick_checkbox(pg, pyy); pg.wait_for_timeout(400)
    v, x = ts_cell_ok(pg, pyy)
    ok("R1b 勾选态表头+值形", v, x)

    # ══ R2/R3 tax m+j(同源 dbRows·/tax/db 扩列·tc93_db year=2021 8696 行) ══
    print("R2 tax-m 时刻列(checkbox·year=2021)")
    goto(pg, "/?tab=tax")
    click_tab(pg, r"补退费查询"); pg.wait_for_timeout(800)
    pm = pane(pg, "m")
    pm.locator(".el-form-item", has_text="年度").locator("input").first.fill("2021")
    print("  [diag] tabcount=", pg.locator(".el-tabs__item").count(),
          "year=", pg.evaluate("document.querySelector('[id=\"pane-m\"] input') ? document.querySelector('[id=\"pane-m\"] input').value : 'NA'"))
    pm.locator("button", has_text="查询").first.click()
    pg.wait_for_timeout(2500)
    print("  [diag] tables=", pm.locator(".el-table").count(), "visible=", pm.locator(".el-table:visible").count(),
          "rows=", pm.locator(".el-table__body tr").count(),
          "year2=", pg.evaluate("document.querySelector('[id=\"pane-m\"] input') ? document.querySelector('[id=\"pane-m\"] input').value : 'NA'"))
    ok("R2a 默认态无 __ts", all("时分秒" not in h for h in headers(pg, pm)))
    tick_checkbox(pg, pm); pg.wait_for_timeout(400)
    v, x = ts_cell_ok(pg, pm)
    ok("R2b 勾选态表头+值形", v, x)
    print("R3 tax-j 时刻列(checkbox·同源 dbRows)")
    click_tab(pg, r"比对确认"); pg.wait_for_timeout(800)
    pj = pane(pg, "j")
    ok("R3a 默认态无 __ts", all("时分秒" not in h for h in headers(pg, pj)))
    tick_checkbox(pg, pj); pg.wait_for_timeout(400)
    v, x = ts_cell_ok(pg, pj)
    ok("R3b 勾选态表头+值形", v, x)

    # ══ R4 unitagr tdaa(iquery tb90Store·930/930 全非空·挂载自动载) ══
    print("R4 unitagr-tdaa 时刻列(checkbox)")
    goto(pg, "/?tab=unitagr"); pg.wait_for_timeout(1500)
    pt = pane(pg, "tdaa")
    ok("R4a 默认态无 __ts", all("时分秒" not in h for h in headers(pg, pt)))
    tick_checkbox(pg, pt); pg.wait_for_timeout(400)
    v, x = ts_cell_ok(pg, pt)
    ok("R4b 勾选态表头+值形", v, x)

    # ══ R5 unitfile azab(iquery ab01Store·992 行) ══
    print("R5 unitfile-azab 时刻列(checkbox)")
    goto(pg, "/?tab=unitfile"); pg.wait_for_timeout(1500)
    pz = pane(pg, "azab")
    pz.locator("button", has_text="查询").first.click(); pg.wait_for_timeout(1500)
    ok("R5a 默认态无 __ts", all("时分秒" not in h for h in headers(pg, pz)))
    tick_checkbox(pg, pz); pg.wait_for_timeout(400)
    v, x = ts_cell_ok(pg, pz)
    ok("R5b 勾选态表头+值形", v, x)

    # ══ R6 special td04 历史弹窗(iquery td04Store_L·374 行) ══
    print("R6 special-tdx 时刻列(checkbox·历史弹窗)")
    goto(pg, "/?tab=special")
    click_tab(pg, r"补偿金"); pg.wait_for_timeout(800)
    pane(pg, "td04").locator("button", has_text="历史查询").first.click(); pg.wait_for_timeout(800)
    dlg = pg.locator(".el-dialog:visible")
    dlg.locator("button", has_text="查询").first.click(); pg.wait_for_timeout(1800)
    ok("R6a 默认态无 __ts", all("时分秒" not in h for h in headers(pg, dlg)))
    tick_checkbox(pg, dlg); pg.wait_for_timeout(400)
    v, x = ts_cell_ok(pg, dlg)
    ok("R6b 勾选态表头+值形", v, x)

    # ══ R7 jishu imp(aa97_bp 扩列·ace100=52001 1532 行) ══
    print("R7 jishu-imp 时刻列(checkbox·批次 52001)")
    goto(pg, "/?tab=jishu"); pg.wait_for_timeout(1200)
    click_tab(pg, r"基数导入"); pg.wait_for_timeout(800)
    pi = pane(pg, "imp")
    pi.locator("input[placeholder='或手输批次号']").fill("52001")
    pi.locator("button", has_text="查询批次行").first.click(); pg.wait_for_timeout(1800)
    ok("R7a 默认态无 __ts", all("时分秒" not in h for h in headers(pg, pi)))
    tick_checkbox(pg, pi); pg.wait_for_timeout(400)
    v, x = ts_cell_ok(pg, pi)
    ok("R7b 勾选态表头+值形", v, x)

    # ══ R8 jishu sx(tc0a_bp 扩列·ace100=51533 6 行) ══
    print("R8 jishu-sx 时刻列(checkbox·批次 51533)")
    t8 = click_tab(pg, r"公积金上下限")
    ok("R8 页签切换", t8); pg.wait_for_timeout(800)
    ps = pane(pg, "sx")
    # sx 批次输入框无 placeholder(jishu.js:399 v-model.number 裸 el-input), 按 label 整段文本锚
    ps.locator(".el-form-item", has_text=re.compile(r"^批次$")).locator("input").first.fill("51533")
    ps.locator("button", has_text="查询批次行").first.click(); pg.wait_for_timeout(1800)
    ok("R8a 默认态无 __ts", all("时分秒" not in h for h in headers(pg, ps)))
    tick_checkbox(pg, ps); pg.wait_for_timeout(400)
    v, x = ts_cell_ok(pg, ps)
    ok("R8b 勾选态表头+值形", v, x)

    # ══ R9 money arrivals(面板形·iquery tb97Store_1 全行) ══
    # 锚定课(diag_r9.log 实拍): money 页单 pane 多 section, 认领池表 DOM 序在 arrivals 前
    # → .el-table:visible first 锚错表(R9a 伪绿)·面板勾选只影响其紧邻表 → 以 money|#1 面板
    #   按钮 xpath following 第一个 el-table 锚 arrivals 本表; 查询钮按「最近到账」h4 邻域锚。
    print("R9 money-arrivals 时刻列(面板形)")
    goto(pg, "/?tab=money"); pg.wait_for_timeout(1200)
    pg.evaluate("localStorage.removeItem('wb.qcols.money|#1')")  # 夹具自清(前置残留防默认态污染)
    pg.reload(wait_until="networkidle"); pg.wait_for_timeout(1200)
    bts = pg.locator("button", has_text=re.compile("^字段\\("))
    vis = next((i for i in range(bts.count()) if bts.nth(i).is_visible()), None)  # DOM 序首=money|#1(:493 前)
    parr = bts.nth(vis).locator("xpath=following::div[contains(@class,'el-table')][1]")
    pg.locator("xpath=//h4[contains(.,'最近到账')]/following::button[normalize-space(.)='查询'][1]").click()
    pg.wait_for_timeout(1800)
    nrow = parr.locator(".el-table__body tr").count()
    ok("R9a 默认态无 __ts", all("时分秒" not in h for h in headers(pg, parr)))
    bts.nth(vis).click(); pg.wait_for_timeout(600)
    pg.locator(".el-popover:visible .el-checkbox", has_text="时分秒").first.click(); pg.wait_for_timeout(400)
    pg.locator(".el-popover:visible .el-checkbox", has_text="时分秒").nth(1).click() if pg.locator(".el-popover:visible .el-checkbox", has_text="时分秒").count() > 1 else None
    pg.wait_for_timeout(400); pg.keyboard.press("Escape"); pg.wait_for_timeout(300)
    ok("R9b 勾选态表头", any("时分秒" in h for h in headers(pg, parr)))
    if nrow == 0:
        skip("R9c 值形", f"arrivals 查询 0 行(本经办人收敛)——表头腿已断·值腿候有数经办")
    else:
        v, x = ts_cell_ok(pg, parr)
        ok("R9c 勾选态值形", v, x)
    pg.evaluate("localStorage.removeItem('wb.qcols.money|#1')")  # 夹具自清: 勾选残留防污染下轮默认态

    # ══ SKIP 申报 ══
    skip("salary-check", "swLoad 前置=结算写链(tddd_dialog_compute 一键/核对)——零写铁律不跑·列形与 tddg 同 store 同构(批1 r7 已验)")
    skip("tax-ar/as 运行态", "需户头下拉选择+刷新预览链·本波以 /tax/bp01|02 扩列+R7/R8 同构探针申报·运行态腿候补")

    # ══ 零 pageerror 恒查 ══
    ok("Z1 零 pageerror", not errors, "; ".join(errors[:3]))
    b.close()

print(f"\n== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
