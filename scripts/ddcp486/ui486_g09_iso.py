# 单486 组ε 隔离诊断: s6 导出条件下载/pop_close 哪支杀页面(run3/r4 页面死亡复现最小化)
import sys, re
from pathlib import Path
from datetime import date
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g09_iso"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"

def state(pg, tag):
    tabs = pg.locator(".el-tabs__item").count()
    pane = pg.locator("[id='pane-hc']").count()
    btn = pg.locator("[id='pane-hc']").get_by_role("button", name="高级条件").count()
    url = pg.url[:90]
    print(f"[{tag}] tabs={tabs} pane_hc={pane} adv_btn={btn} url={url}", flush=True)
    try: pg.screenshot(path=f"{SHOT}/{RUN}_{tag}.png")
    except Exception as e: print(f"[{tag}] shot EXC {e}", flush=True)

with sync_playwright() as pw:
    b = pw.chromium.launch()
    ctx = b.new_context(accept_downloads=True)
    pg = ctx.new_page()
    pg.set_default_timeout(12000)
    pg.on("pageerror", lambda e: print(f"[PAGEERROR] {str(e)[:200]}", flush=True))
    pg.on("crash", lambda: print("[PAGE CRASHED]", flush=True))
    pg.on("close", lambda: print("[PAGE CLOSED]", flush=True))

    pg.goto(f"{BASE}/?tab=query", wait_until="networkidle"); pg.wait_for_timeout(2500)
    state(pg, "A_loaded")
    pg.locator("#tab-hc").click(); pg.wait_for_timeout(1800)
    state(pg, "B_hc")
    # 开高级条件 popover
    pg.locator("[id='pane-hc']").get_by_role("button", name="高级条件", exact=True).first.click()
    pg.wait_for_timeout(900)
    pop = pg.locator(".el-popover:visible").filter(has=pg.locator("#advFilehc"))
    print(f"[C_pop] visible={pop.count()}", flush=True)
    state(pg, "C_pop")
    # 导出条件下载
    with pg.expect_download(timeout=15000) as di:
        pop.first.get_by_role("button", name="导出条件", exact=True).first.click()
    dl = di.value
    p = f"{SHOT}/{RUN}_cond.json"
    dl.save_as(p)
    print(f"[D_dl] saved={Path(p).name} suggested={dl.suggested_filename!r}", flush=True)
    state(pg, "D_after_dl")
    # 只 Escape
    pg.keyboard.press("Escape"); pg.wait_for_timeout(600)
    state(pg, "E_esc")
    # mouse click 左缘
    pg.mouse.click(30, 500); pg.wait_for_timeout(600)
    state(pg, "F_mouse30_500")
    # 再点一次高级条件(reopen 测试)
    try:
        pg.locator("[id='pane-hc']").get_by_role("button", name="高级条件", exact=True).first.click(timeout=4000)
        pg.wait_for_timeout(800)
        print(f"[G_reopen] pop={pg.locator('.el-popover:visible').filter(has=pg.locator('#advFilehc')).count()}", flush=True)
    except Exception as e:
        print(f"[G_reopen] EXC {type(e).__name__}: {str(e)[:120]}", flush=True)
    state(pg, "G_reopen")
    print("[END] alive", flush=True)
    b.close()
