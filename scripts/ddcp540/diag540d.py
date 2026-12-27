#!/usr/bin/env python3
from playwright.sync_api import sync_playwright
BASE = "http://127.0.0.1:18080"
with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(accept_downloads=True)
    pg = ctx.new_page()
    logs = []
    pg.on("console", lambda m: logs.append(f"{m.type}:{m.text[:160]}"))
    pg.goto(f"{BASE}/?tab=hz", wait_until="networkidle", timeout=30000); pg.wait_for_timeout(1200)
    pg.locator(".el-form-item", has_text="险种").locator(".el-select").first.click(); pg.wait_for_timeout(400)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="公积金").first.click(); pg.wait_for_timeout(900)
    pg.locator("button", has_text="刷新户头").first.click(); pg.wait_for_timeout(900)
    pg.locator(".el-form-item", has_text="户头").locator(".el-select").first.click(); pg.wait_for_timeout(400)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="吉林省彩虹人才开发资源服务有限公司").first.click(); pg.wait_for_timeout(500)
    pg.locator(".el-form-item", has_text="参保属地").locator(".el-select").first.click(); pg.wait_for_timeout(400)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="229900000000").first.click(); pg.wait_for_timeout(600)
    out = pg.evaluate("""() => {
      window.__fetched = [];
      const of = window.fetch;
      window.fetch = (...a) => { window.__fetched.push(String(a[0])); return of(...a); };
      const errs = [];
      const oc = console.error; console.error = (...a) => { errs.push(a.map(String).join(' ').slice(0,200)); oc(...a); };
      const btn = Array.from(document.querySelectorAll('button')).find(b => (b.innerText||'').trim() === '导出省补缴信息');
      if (!btn) return {err: 'no button'};
      btn.click();
      return new Promise(res => setTimeout(() => res({fetched: window.__fetched, errs}), 3000));
    }""")
    print("OUT:", out)
    br.close()
