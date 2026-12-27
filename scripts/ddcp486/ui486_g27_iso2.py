# g27 隔离诊断: tdis 导出分裂钮 dropdown 触发形 + 网格性别列读取
import sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"

with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_context(accept_downloads=True).new_page()
    pg.set_default_timeout(12000)
    pg.goto(f"{BASE}/?tab=matters&sub=tdis", wait_until="networkidle"); pg.wait_for_timeout(2500)
    pn = pg.locator("[id='pane-tdis']")
    dd = pn.locator(".el-dropdown").first
    btns = dd.locator(".el-button")
    print(f"[A] dropdown buttons={btns.count()} texts={btns.evaluate_all('els => els.map(e => e.textContent.trim() + \"|\" + e.className.slice(0,60))')}", flush=True)
    # hover 整个 dropdown
    dd.hover(); pg.wait_for_timeout(800)
    print(f"[B] hover dd: menus={pg.locator('.el-dropdown-menu').count()} visible={pg.locator('.el-dropdown-menu:visible').count()}", flush=True)
    pg.mouse.move(2, 2); pg.wait_for_timeout(600)
    # hover caret
    caret = dd.locator(".el-dropdown__caret-button")
    print(f"[C] caret count={caret.count()}", flush=True)
    if caret.count():
        caret.hover(); pg.wait_for_timeout(800)
        print(f"[D] hover caret: visible={pg.locator('.el-dropdown-menu:visible').count()} items={pg.locator('.el-dropdown-menu:visible .el-dropdown-item').evaluate_all('els => els.map(e => e.textContent.trim())')}", flush=True)
        pg.mouse.move(2, 2); pg.wait_for_timeout(600)
        caret.click(); pg.wait_for_timeout(800)
        print(f"[E] click caret: visible={pg.locator('.el-dropdown-menu:visible').count()} items={pg.locator('.el-dropdown-menu:visible .el-dropdown-item').evaluate_all('els => els.map(e => e.textContent.trim())')}", flush=True)
        pg.mouse.move(2, 2); pg.wait_for_timeout(500)
    # 网格性别列读取
    hd = pn.locator(".el-table__header th").evaluate_all(
        "els => els.filter(e => !e.classList.contains('gutter')).map(e => e.textContent.trim())")
    print(f"[F] headers={hd}", flush=True)
    r0 = pn.locator(".el-table__body tr.el-table__row").first
    tds = r0.locator("td").evaluate_all("els => els.map(e => e.textContent.trim())")
    print(f"[G] row0 cells={tds}", flush=True)
    b.close()
