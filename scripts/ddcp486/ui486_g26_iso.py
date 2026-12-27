# 单486 组ε 隔离诊断: tdgb 字段面板勾 __ts 后网格列数是否即时变/查询后才变(g26 r2 步6 8→8 复现最小化)
import sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g26_iso"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"

def ths(pg):
    sc = pg.locator("[id='pane-tdgb']").locator("h4", has_text="AA94 社保参数").first.locator("xpath=..")
    return sc.locator(".el-table__header th").evaluate_all(
        "els => els.filter(e => !e.classList.contains('gutter')).map(e => e.textContent.trim())")

with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_context().new_page()
    pg.set_default_timeout(15000)
    pg.goto(f"{BASE}/?tab=approval&sub=tdgb", wait_until="networkidle"); pg.wait_for_timeout(2500)
    print(f"[A] th={ths(pg)}", flush=True)
    sc = pg.locator("[id='pane-tdgb']").locator("h4", has_text="AA94 社保参数").first.locator("xpath=..")
    sc.get_by_role("button", name="字段(").first.click(); pg.wait_for_timeout(900)
    pop = pg.locator(".el-popover:visible").first
    print(f"[B] pop open={pop.count()} items={pop.locator('.el-checkbox').count()}", flush=True)
    cb = pop.locator(".el-checkbox", has_text="__ts").first
    print(f"[C] cb={cb.count()} checked={cb.locator('input').evaluate('e => e.checked')}", flush=True)
    cb.click(); pg.wait_for_timeout(1200)
    print(f"[D] after_check th={ths(pg)} checked={cb.locator('input').evaluate('e => e.checked')}", flush=True)
    print(f"[E] ls={pg.evaluate('localStorage.getItem(\"wb.qcols.approval|tdgb#0\")')}", flush=True)
    sc.get_by_role("button", name="查询", exact=True).first.click()
    pg.wait_for_timeout(2500)
    print(f"[F] after_query th={ths(pg)}", flush=True)
    pg.screenshot(path=f"{SHOT}/{RUN}_ts.png")
    # 还原: 恢复默认(清 localStorage 键)+再查询
    sc.get_by_role("button", name="字段(").first.click(); pg.wait_for_timeout(800)
    pg.locator(".el-popover:visible").first.get_by_role("button", name="恢复默认").click()
    pg.wait_for_timeout(500)
    print(f"[G] reset ls={pg.evaluate('localStorage.getItem(\"wb.qcols.approval|tdgb#0\")')}", flush=True)
    b.close()
print("END", flush=True)
