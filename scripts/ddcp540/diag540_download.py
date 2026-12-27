#!/usr/bin/env python3
import re, sys, time
from playwright.sync_api import sync_playwright
BASE = "http://127.0.0.1:18080"
with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(accept_downloads=True)
    pg = ctx.new_page()
    reqs = []
    pg.on("response", lambda r: reqs.append((r.status, r.url[-90:]) if "/wb/hz/bp" in r.url else None))
    msgs = []
    pg.on("console", lambda m: msgs.append(m.text[:100]) if m.type == "error" else None)
    pg.goto(f"{BASE}/?tab=hz", wait_until="networkidle", timeout=30000); pg.wait_for_timeout(1200)
    pg.locator(".el-form-item", has_text="险种").locator(".el-select").first.click(); pg.wait_for_timeout(400)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="公积金").first.click(); pg.wait_for_timeout(900)
    pg.locator("button", has_text="刷新户头").first.click(); pg.wait_for_timeout(900)
    pg.locator(".el-form-item", has_text="户头").locator(".el-select").first.click(); pg.wait_for_timeout(400)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="吉林省彩虹人才开发资源服务有限公司").first.click(); pg.wait_for_timeout(500)
    pg.locator(".el-form-item", has_text="参保属地").locator(".el-select").first.click(); pg.wait_for_timeout(400)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="229900000000").first.click(); pg.wait_for_timeout(600)
    with pg.expect_download(timeout=15000) as dl:
        pg.locator("button", has_text="导出省补缴信息").first.click()
    print("DOWNLOAD:", dl.value.suggested_filename)
    print("REQS:", [r for r in reqs if r])
    print("PAGEERR:", msgs[:5])
    br.close()
