#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui475_b1_probe.py — 单475 T3 批1 AFTER 探针·双硬门(f9 528 签收令)。
硬门①默认态: 六代表面(含边例面 tddg/yue/yy)网格表头不含「(时分秒)」=__ts 列默认隐藏。
硬门②勾选态: report/tddg/special-tc07/audit-tdae 面板勾选 __ts 候选→表头现「(时分秒)」;
  report+tddg 数据行值含空格时分形(HH:mm:ss)=第二显示槽全形成立。
覆盖边例面(f9 批①「T4 探针覆盖边例面勾选态」): tddg(aae036 原列不在池)+yy/yue(双新增候选)默认态断言。
跑法: cd /home/ubuntu/github/rainbow-rcpq && timeout 300 python3 -u work/ddcp526/ui475_b1_probe.py \
  2>&1 | tee work/ddcp526/ui475_b1_after_r1.log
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
    return " ".join((scope.locator(".el-table__header th .cell").all_inner_texts()))

def toggle_ts(pg, scope):
    """点开字段面板→勾选第一个含「(时分秒)」的 checkbox。"""
    scope.locator("button", has_text=re.compile("^字段\\(")).first.click()
    pg.wait_for_timeout(600)
    cb = pg.locator(".el-popover:visible .el-checkbox", has_text="时分秒").first
    cb.click()
    pg.wait_for_timeout(600)
    pg.keyboard.press("Escape")  # 关 popover 防遮表头
    pg.wait_for_timeout(300)

with sync_playwright() as p:
    b = p.chromium.launch()
    errors = []
    pg = b.new_page(viewport={"width": 1700, "height": 1200})
    pg.on("pageerror", lambda e: errors.append(str(e)[:160]))
    pg.on("dialog", lambda d: d.dismiss())

    # ══ 硬门① 默认态六面 ══
    pg.goto(BASE + "/?tab=report", wait_until="networkidle", timeout=45000); pg.wait_for_timeout(1200)
    pa0 = pane(pg, "a").locator(".el-table:visible")
    ok("D1 report-TC9W 默认态无 __ts", "时分秒" not in headers(pg, pa0.nth(1)))
    pg.goto(BASE + "/?tab=salary&sub=tddg", wait_until="networkidle", timeout=45000); pg.wait_for_timeout(1200)
    ok("D2 salary-tddg 默认态无 __ts(边例面)", "时分秒" not in headers(pg, pane(pg, "tddg")))
    pg.goto(BASE + "/?tab=yue", wait_until="networkidle", timeout=45000); pg.wait_for_timeout(1200)
    ok("D3 yue 默认态无 __ts(边例面)", "时分秒" not in pg.locator(".el-table__header th .cell").all_inner_texts().__str__())
    pg.goto(BASE + "/?tab=yy", wait_until="networkidle", timeout=45000); pg.wait_for_timeout(1200)
    ok("D4 yy 默认态无 __ts(边例面)", "时分秒" not in pg.locator(".el-table__header th .cell").all_inner_texts().__str__())
    pg.goto(BASE + "/?tab=special", wait_until="networkidle", timeout=45000); pg.wait_for_timeout(1000)
    click_tab(pg, r"个人补退"); pg.wait_for_timeout(900)
    ok("D5 special-tc07 默认态无 __ts", "时分秒" not in headers(pg, pane(pg, "tc07")))
    pg.goto(BASE + "/?tab=audit&sub=tdae", wait_until="networkidle", timeout=45000); pg.wait_for_timeout(1200)
    ok("D6 audit-tdae 默认态无 __ts", "时分秒" not in headers(pg, pane(pg, "tdae")))

    # ══ 硬门② 勾选态四面 ══
    pg.goto(BASE + "/?tab=report", wait_until="networkidle", timeout=45000); pg.wait_for_timeout(1200)
    pa = pane(pg, "a")
    tgl = pa.locator("button", has_text=re.compile("^字段\\(")).last
    tgl.click(); pg.wait_for_timeout(800)
    cb = pg.locator(".el-popper:visible .el-checkbox", has_text="时分秒").first
    cb.click(); pg.wait_for_timeout(600); pg.keyboard.press("Escape"); pg.wait_for_timeout(300)
    g9 = pa.locator(".el-table:visible").nth(1)
    hs = headers(pg, g9)
    ok("C1 report-TC9W 勾选态表头现(时分秒)", "时分秒" in hs, hs[:120])
    pg.goto(BASE + "/?tab=salary&sub=tddg", wait_until="networkidle", timeout=45000); pg.wait_for_timeout(1200)
    pt = pane(pg, "tddg"); toggle_ts(pg, pt)
    ok("C3 salary-tddg 勾选态表头现(时分秒·边例面)", "时分秒" in headers(pg, pt))
    # C2 查询键考据(529 令)两根因: ①tddg 面无「查询」钮(载入钮=「刷新工资行」salary.js:2044·r5 zero-match)
    # ②tddgLoad 门1 if(!tddg.atb930) return(:660)——未选结算单元不发查询=0 行(r6 根因)。
    # 查询映射 aae002→载荷 atc931(:663)·真值域(20261220 PG 实拍)=40518×202611 2911 行 aae036 非空。
    pt.locator(".el-select").first.click(); pg.wait_for_timeout(700)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="40518").first.click()
    pg.wait_for_timeout(500)
    pt.locator(".el-date-editor input").first.fill("202611"); pg.keyboard.press("Enter"); pg.wait_for_timeout(500)
    pt.locator("button", has_text="刷新工资行").first.click(); pg.wait_for_timeout(3500)
    cells = " ".join(pt.locator(".el-table__body td .cell").all_inner_texts()[:160])
    ok("C2 salary-tddg 数据行含 HH:mm:ss 形", re.search(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}", cells) is not None, cells[:160])

    pg.goto(BASE + "/?tab=special", wait_until="networkidle", timeout=45000); pg.wait_for_timeout(1000)
    click_tab(pg, r"个人补退"); pg.wait_for_timeout(900)
    p7 = pane(pg, "tc07"); toggle_ts(pg, p7)
    ok("C4 special-tc07 勾选态表头现(时分秒)", "时分秒" in headers(pg, p7))

    pg.goto(BASE + "/?tab=audit&sub=tdae", wait_until="networkidle", timeout=45000); pg.wait_for_timeout(1200)
    pe = pane(pg, "tdae"); toggle_ts(pg, pe)
    ok("C5 audit-tdae 勾选态表头现(时分秒·bae036 真二槽)", "时分秒" in headers(pg, pe))

    ok("Z1 页面零 pageerror", not errors, "; ".join(errors[:3]))
    b.close()

print(f"\n═══ ui475_b1 AFTER: PASS={NP} FAIL={NF}")
sys.exit(0 if NF == 0 else 1)
