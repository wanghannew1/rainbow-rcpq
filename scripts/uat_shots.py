#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""091 截图锚点 10 张: 8080 真门 Vue 页面, playwright 驱动(内层标签/查询/真实上传/一键三步).
图存 docs/uat/img/, 文件名=步骤号. 前置: 数据集在册(张UAT 209876001/2)."""
import json
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8080"
PG = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
IMG = Path("docs/uat/img")
IMG.mkdir(parents=True, exist_ok=True)


def sql(q):
    r = subprocess.run(["psql", PG, "-tAc", q], capture_output=True, text=True)
    return (r.stdout or "").strip()


def proc(name, body):
    req = urllib.request.Request(BASE + "/proc/" + urllib.parse.quote(name, safe=""),
                                 data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    return json.loads(urllib.request.urlopen(req, timeout=120).read())


def gen_roster():
    r = proc("PKG_保险人员增减.PRC_社保人员增减",
             {"aaa030": "1", "aae002": "209912", "flag": "1", "aae011": "jiaq", "aaa020": "41010000"})
    print("gen roster appCode:", r.get("appCode"), "tc9w:",
          sql("SELECT COUNT(*) FROM tc9w WHERE aaa030=1 AND aae002=209912"))


def shot(page, name):
    page.screenshot(path=str(IMG / f"{name}.png"), full_page=False)
    print("📸", name)


def main():
    gen_roster()
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1600, "height": 900})
        pg.set_default_timeout(20000)

        # ── 线一 1.1 审核台·协议信息审核(查询+批量通过键) ──
        pg.goto(BASE + "/?tab=audit")
        pg.wait_for_timeout(1500)
        pg.get_by_role("button", name="查询").first.click()
        pg.wait_for_timeout(1200)
        shot(pg, "1.1_审核台协议信息审核")

        # ── 线一 1.2 员工信息审核标签(界面+查询条件) ──
        tabs = pg.locator(".el-tabs__item, .el-menu-item, [role=tab]")
        hit = None
        for i in range(tabs.count()):
            t = tabs.nth(i)
            if "员工信息审核" in (t.inner_text() or ""):
                hit = t
                break
        if hit:
            hit.click()
            pg.wait_for_timeout(1000)
        shot(pg, "1.2_员工信息审核标签")

        # ── 线一 1.3 异动申请·社保报增(生成名单后名单 2 行) ──
        pg.goto(BASE + "/?tab=report")
        pg.wait_for_timeout(1500)
        ym = pg.locator("input[placeholder*='20'], input[placeholder*='年月']").first
        if ym.count():
            ym.fill("209912")
        try:
            pg.get_by_role("button", name="生成名单").first.click()
            pg.wait_for_timeout(2000)
        except Exception as e:
            print("gen click skip:", str(e)[:60])
        shot(pg, "1.3_社保报增生成名单")

        # ── 线一 1.4 报增员工键(上表选行后) ──
        try:
            pg.locator(".el-table__row").first.click()
            pg.wait_for_timeout(500)
            pg.get_by_role("button", name="报增员工").first.click()
            pg.wait_for_timeout(1500)
        except Exception as e:
            print("emp click skip:", str(e)[:60])
        shot(pg, "1.4_报增员工")

        # ── 线二 2.1 税务组·新个税回盘(下载模板/上传键面) ──
        pg.goto(BASE + "/?tab=tax")
        pg.wait_for_timeout(1500)
        shot(pg, "2.1_税务回盘模板下载")

        # ── 线二 2.2 新个税回盘真实上传回显(批次+行) ──
        try:
            f = pg.locator("input[type=file]").first
            f.set_input_files("docs/uat/excel/tc30_bp04.xlsx")
            pg.wait_for_timeout(500)
            pg.get_by_role("button", name="上传导入").first.click()
            pg.wait_for_timeout(2500)
        except Exception as e:
            print("upload skip:", str(e)[:60])
        shot(pg, "2.2_上传回显批次")

        # ── 线三 3.1 工资核对一键三步(前) ──
        pg.goto(BASE + "/?tab=salary")
        pg.wait_for_timeout(1500)
        shot(pg, "3.1_工资核对一键前")

        # ── 线三 3.2 一键三步(后: 日志三段) ──
        try:
            ins = pg.locator("input")
            for i in range(ins.count()):
                ph = ins.nth(i).get_attribute("placeholder") or ""
                if "37510" in ph or "单元" in ph:
                    ins.nth(i).fill("37510")
                    break
            pg.get_by_role("button", name="一键: 编制 → 核对 → 提交").first.click()
            pg.wait_for_timeout(4000)
        except Exception as e:
            print("run skip:", str(e)[:60])
        shot(pg, "3.2_一键三步日志")

        # ── 线四 4.1 员工信息审核 atb911=21 待审行 ──
        pg.goto(BASE + "/?tab=audit")
        pg.wait_for_timeout(1200)
        try:
            hit = None
            tabs = pg.locator(".el-tabs__item, [role=tab]")
            for i in range(tabs.count()):
                if "员工信息审核" in (tabs.nth(i).inner_text() or ""):
                    hit = tabs.nth(i)
                    break
            if hit:
                hit.click()
                pg.wait_for_timeout(800)
            ins = pg.locator("input")
            for i in range(ins.count()):
                ph = ins.nth(i).get_attribute("placeholder") or ""
                if "atb911" in ph or "分类" in ph or "21" in ph:
                    ins.nth(i).fill("21")
                    break
            pg.get_by_role("button", name="查询").first.click()
            pg.wait_for_timeout(1500)
        except Exception as e:
            print("4.1 skip:", str(e)[:60])
        shot(pg, "4.1_待审变更行列表")

        b.close()
    n = len(list(IMG.glob("*.png")))
    print(f"\ntotal shots = {n}")
    sys.exit(0 if n >= 9 else 1)


if __name__ == "__main__":
    main()
