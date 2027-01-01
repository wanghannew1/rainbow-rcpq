#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui402.py — 单402 tdaa 网格补内容 UI 实弹(playwright·BASE 可指本地/.70·全程零写键).

断言面:
  A. 深链接 ?tab=unitagr&sub=tdaa → tdaa 面表头 14 列新序 verbatim
     (atb900,aab004,atb903,atb904,atb905,atb906,atb907,atb90a,atb90b,atb90r,aae100,aae013,aae019,aae036
      → 派遣协议流水号/单位名称/协议编号/协议类别/协议签订日期/协议开始日期/协议终止日期/
        单位服务费月标准（元/人）/个人承担服务费月标准（元/人）/合同状态/有效标记/备注/经办人/经办日期)
  B. 首行「单位名称」单元格有真实单位名(非空·非字段码)
  C. 点首行 → pickTdaa 表单回填仍工作(TB90COLS atb903 输入=行值)
  D. wb-pager 在(totalCount>0)
  E. 零 pageerror/console 崩词/业务端点 ≥400
"""
import re, sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
fails, errs, badresp = [], [], []

def chk(name, cond, detail=""):
    print(("✅ " if cond else "❌ ") + name + (f"  [{detail}]" if detail and not cond else ""))
    if not cond:
        fails.append(name)

WANT = ["派遣协议流水号", "单位名称", "协议编号", "协议类别", "协议签订日期", "协议开始日期",
        "协议终止日期", "单位服务费月标准（元/人）", "个人承担服务费月标准（元/人）",
        "合同状态", "有效标记", "备注", "经办人", "经办日期"]

with sync_playwright() as pw:
    br = pw.chromium.launch()
    pg = br.new_page(viewport={"width": 1600, "height": 1100})
    __import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
    bauth.bpage(pg, BASE)  # 单585 改④: 登录腿(context 注 cookie·守卫开罐形)
    pg.add_init_script("window.addEventListener('unhandledrejection', function(e) {"
                       " console.error('UNHANDLED-REJECTION: ' + ((e.reason && e.reason.message) || e.reason)); });")
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:160]))
    pg.on("console", lambda m: errs.append("console: " + m.text[:160])
          if re.search(r"not defined|Cannot read|is not a function|(undefined|null)[^.]*properties", m.text) else None)
    pg.on("response", lambda r: badresp.append(f"{r.status} {r.url[-90:]}")
          if r.status >= 400 and any(x in r.url for x in ("/proc/", "/interaction/", "/wb/", "/codes")) else None)

    pg.goto(f"{BASE}/?tab=unitagr&sub=tdaa", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(600)

    pane = pg.locator("#pane-tdaa")
    # A. 表头 14 列新序(轮询 16×500ms · ddcp397 竞态课)
    hdr = []
    for _ in range(16):
        tbl = pane.locator(".el-table").first
        hdr = tbl.locator("thead th .cell").all_inner_texts()
        hdr = [h.strip() for h in hdr]
        hdr = [h for h in hdr if h != ""]  # 无 selection 列, 空头容错照旧
        if hdr[:len(WANT)] == WANT:
            break
        pg.wait_for_timeout(500)
    chk("A1 tdaa 表头 14 列新序", hdr[:len(WANT)] == WANT, f"got={hdr}")
    chk("A2 恰 14 列无多余", len(hdr) == 14, f"n={len(hdr)}")

    # B. 首行单位名称有真实值(行体第 2 数据列=「单位名称」)
    body_rows = pane.locator(".el-table__body-wrapper tbody tr")
    cells = body_rows.first.locator("td .cell").all_inner_texts()
    got_name = (cells[1].strip() if len(cells) > 1 else "")
    chk("B1 首行单位名称非空", bool(got_name) and got_name != "aab004", f"got={got_name!r}")
    chk("B2 首行 14 单元格", len(cells) == 14, f"n={len(cells)}")

    # C. 点行 → 表单回填(pickTdaa → TB90COLS 表单)
    # run2 课: atb903 仅 550/930 非空且首页(主键升序最旧行)全空=p假失败;
    # 改锚 atb90r 合同状态(930/930 全非空)·表单输入按 label 定位(位置序脆弱)
    row_90r = cells[9].strip() if len(cells) > 9 else ""
    chk("C0 首行合同状态非空", bool(row_90r))
    body_rows.first.click()
    pg.wait_for_timeout(500)
    # b7 课: 批7 刀 atb90r el-input→el-select(TB90_SEL 接线·承载形变申报)——EP select
    # 回显=input 恒空(批B 课)·判形双读: select 形读 .el-select__selected-item 文本
    fi90r = pane.locator(".el-form-item:has-text('合同状态')").first
    if fi90r.locator(".el-select").count():
        # EP 新版回显=select inner_text 全文本·label=o.v+'-'+o.zh 形(diag_u402c1 实拍
        # '1-暂存')→去 v- 前缀对网格 formatter 形('暂存')
        raw90r = fi90r.locator(".el-select").first.inner_text().strip()
        v90r = raw90r.split("-", 1)[1].strip() if "-" in raw90r else raw90r
    else:
        v90r = fi90r.locator("input").first.input_value().strip()
    chk("C1 点行表单回填 合同状态=行值", v90r == row_90r,
        f"form={v90r!r} row={row_90r!r}")

    # D. 分页器在且总数>0(wb-pager 根=裸 div·总数文本在 .el-pagination__total)
    pt = pane.locator(".el-pagination__total").first.inner_text() \
        if pane.locator(".el-pagination__total").count() else ""
    m = re.search(r"共\s*([\d,]+)\s*条", pt)
    chk("D1 wb-pager 总数>0", bool(m and int(m.group(1).replace(",", "")) > 0), f"pager={pt!r}")

    # E. 零崩词/零业务 4xx/5xx
    chk("E1 零 pageerror/console 崩词", not errs, "; ".join(errs[:4]))
    chk("E2 业务端点零 ≥400", not badresp, "; ".join(badresp[:4]))

    br.close()

print(f"\n== ui402 {RUN} @ {BASE}: {'ALL-PASS' if not fails else 'FAIL ' + str(fails)} ==")
sys.exit(1 if fails else 0)
