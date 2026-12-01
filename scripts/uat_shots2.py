#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""091 截图重拍 v2: 每镜独立 try, 一镜败不拖全队. 重拍 1.1/1.3/1.4/2.2/3.2/4.1."""
import sys
import traceback
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8080"
IMG = Path("docs/uat/img")


def shot(pg, name):
    pg.mouse.move(5, 500)
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(IMG / f"{name}.png"))
    print("📸", name)


def js_click(pg, text):
    pg.evaluate("""(t) => { const els=[...document.querySelectorAll('.el-tabs__item, button')];
        const e=els.find(x=>x.textContent.trim().includes(t)); if(e) e.click(); return !!e; }""", text)


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else ""
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1600, "height": 900})
        pg.set_default_timeout(12000)

        def sec(name):
            def deco(fn):
                if only and only not in name:
                    return
                try:
                    fn()
                except Exception as e:
                    print(f"✗ {name} FAIL:", str(e)[:90])
            return deco

        @sec("1.1")
        def s11():
            pg.goto(BASE + "/?tab=audit"); pg.wait_for_timeout(1500)
            js_click(pg, "查询"); pg.wait_for_timeout(1500)
            shot(pg, "1.1_审核台协议信息审核")

        @sec("1.3")
        def s13():
            pg.goto(BASE + "/?tab=report"); pg.wait_for_timeout(1500)
            item = pg.locator(".el-form-item", has_text="险金户头").first
            item.locator(".el-select").first.click(); pg.wait_for_timeout(700)
            pg.locator(".el-select-dropdown__item", has_text="吉林省彩虹").last.click()
            pg.wait_for_timeout(500)
            ym = pg.locator(".el-date-editor input").first
            ym.click(); ym.fill("2099-12"); pg.keyboard.press("Enter"); pg.wait_for_timeout(600)
            js_click(pg, "生成名单"); pg.wait_for_timeout(2200)
            shot(pg, "1.3_社保报增生成名单")

        @sec("1.4")
        def s14():
            pg.goto(BASE + "/?tab=report"); pg.wait_for_timeout(1500)
            item = pg.locator(".el-form-item", has_text="险金户头").first
            item.locator(".el-select").first.click(); pg.wait_for_timeout(700)
            pg.locator(".el-select-dropdown__item", has_text="吉林省彩虹").last.click()
            ym = pg.locator(".el-date-editor input").first
            ym.click(); ym.fill("2099-12"); pg.keyboard.press("Enter"); pg.wait_for_timeout(400)
            js_click(pg, "查询合同"); pg.wait_for_timeout(1800)
            pg.locator(".el-table__row").first.click(); pg.wait_for_timeout(400)
            js_click(pg, "报增员工"); pg.wait_for_timeout(900)
            pg.screenshot(path=str(IMG / "1.4_报增员工.png"))
            print("📸 1.4_报增员工(toast)")

        @sec("2.2")
        def s22():
            pg.goto(BASE + "/?tab=tax"); pg.wait_for_timeout(1500)
            js_click(pg, "新个税回盘"); pg.wait_for_timeout(1200)
            pg.locator("input[type=file]").first.set_input_files("docs/uat/excel/tc30_bp04.xlsx")
            pg.wait_for_timeout(500)
            js_click(pg, "上传导入"); pg.wait_for_timeout(2800)
            shot(pg, "2.2_上传回显批次")

        @sec("3.2")
        def s32():
            pg.goto(BASE + "/?tab=salary"); pg.wait_for_timeout(1500)
            ym = pg.locator(".el-date-editor input").first
            ym.click(); ym.fill("2099-12"); pg.keyboard.press("Enter"); pg.wait_for_timeout(500)
            ci = pg.locator("input[placeholder*='身份证']").first
            ci.click(); ci.fill("张UAT一"); pg.wait_for_timeout(300)
            js_click(pg, "搜索")
            pg.wait_for_timeout(1800)
            pg.locator(".el-table__row", has_text="张UAT一").first.click()
            pg.wait_for_timeout(800)
            js_click(pg, "一键: 编制"); pg.wait_for_timeout(7000)
            shot(pg, "3.2_一键三步日志")

        @sec("4.1")
        def s41():
            pg.goto(BASE + "/?tab=audit"); pg.wait_for_timeout(1200)
            js_click(pg, "员工信息审核"); pg.wait_for_timeout(900)
            item = pg.locator(".el-form-item:visible", has_text="审核类型").first
            item.locator(".el-select").first.click(); pg.wait_for_timeout(700)
            pg.locator(".el-select-dropdown__item", has_text="员工变更审核").last.click()
            pg.wait_for_timeout(400)
            js_click(pg, "查询"); pg.wait_for_timeout(1600)
            shot(pg, "4.1_待审变更行列表")

        b.close()
    print("done")
    sys.exit(0)


if __name__ == "__main__":
    main()
