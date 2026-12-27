#!/usr/bin/env python3
from playwright.sync_api import sync_playwright
BASE = "http://127.0.0.1:18080"
with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(accept_downloads=True)
    pg = ctx.new_page()
    pg.goto(f"{BASE}/?tab=hz", wait_until="networkidle", timeout=30000); pg.wait_for_timeout(1200)
    def click_probe(tag):
        out = pg.evaluate("""() => {
          window.__msgs = [];
          const btn = Array.from(document.querySelectorAll('button')).find(b => (b.innerText||'').trim() === '导出省补缴信息');
          if (!btn) return {err: 'no button', disabled: null};
          const d = btn.disabled;
          btn.click();
          return new Promise(res => setTimeout(() => res({
            disabled: d,
            msgs: Array.from(document.querySelectorAll('.el-message')).map(e => e.innerText.trim().slice(0,50)),
            btnNow: !!Array.from(document.querySelectorAll('button')).find(b => (b.innerText||'').trim() === '导出省补缴信息')
          }), 1200));
        }""")
        print(tag, out)
    click_probe("P0 初始(应户头门)")
    pg.locator(".el-form-item", has_text="险种").locator(".el-select").first.click(); pg.wait_for_timeout(400)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="公积金").first.click(); pg.wait_for_timeout(900)
    click_probe("P1 切公积金+刷新前")
    pg.locator("button", has_text="刷新户头").first.click(); pg.wait_for_timeout(900)
    click_probe("P2 刷新户头后")
    pg.locator(".el-form-item", has_text="户头").locator(".el-select").first.click(); pg.wait_for_timeout(400)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="吉林省彩虹人才开发资源服务有限公司").first.click(); pg.wait_for_timeout(500)
    click_probe("P3 选户头后")
    pg.locator(".el-form-item", has_text="参保属地").locator(".el-select").first.click(); pg.wait_for_timeout(400)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="229900000000").first.click(); pg.wait_for_timeout(600)
    click_probe("P4 选属地后")
    br.close()
