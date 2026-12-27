#!/usr/bin/env python3
# 诊断B: 点击后不走 expect_download, 直接拍 response/message/DOM
import sys
from playwright.sync_api import sync_playwright
BASE = "http://127.0.0.1:18080"
with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(accept_downloads=True)
    pg = ctx.new_page()
    reqs = []
    pg.on("response", lambda r: reqs.append((r.status, r.url[-80:]) if "/wb/hz/bp-" in r.url else None))
    pg.on("pageerror", lambda e: print("PAGEERR:", str(e)[:200]))
    pg.goto(f"{BASE}/?tab=hz", wait_until="networkidle", timeout=30000); pg.wait_for_timeout(1200)
    pg.locator(".el-form-item", has_text="险种").locator(".el-select").first.click(); pg.wait_for_timeout(400)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="公积金").first.click(); pg.wait_for_timeout(900)
    pg.locator("button", has_text="刷新户头").first.click(); pg.wait_for_timeout(900)
    pg.locator(".el-form-item", has_text="户头").locator(".el-select").first.click(); pg.wait_for_timeout(400)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="吉林省彩虹人才开发资源服务有限公司").first.click(); pg.wait_for_timeout(500)
    pg.locator(".el-form-item", has_text="参保属地").locator(".el-select").first.click(); pg.wait_for_timeout(400)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="229900000000").first.click(); pg.wait_for_timeout(600)
    pg.locator("button", has_text="导出省补缴信息").first.click()
    pg.wait_for_timeout(5000)
    print("REQS:", [r for r in reqs if r])
    print("MSG:", [e.inner_text()[:80] for e in pg.locator(".el-message").all()])
    print("url:", pg.url)
    br.close()
