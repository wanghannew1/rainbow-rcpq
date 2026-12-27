#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g01_repro400.py — 单486 400 补证腿(f9 复核请求): hire-batch 400 真因定谳。
假设: aae002(费用开始年月)未填→payload null→HireRow.aae002 非可空 String→Jackson 400。
腿A: aae002 留空→点③→抓 payload 全文+status+body(期望 400)
腿B: 补填 aae002→点③→200 对照。身份证 010 号(上跑 400 在绑定层零落库=干净)。
用法: ui486_g01_repro400.py [BASE] [RUN]"""
import sys, json
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "repro1"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g01_repro400.py")

IDC = "220102199611050104"  # 010 号

cap = {}
def on_resp(r):
    if "/wb/hire-batch" in r.url:
        cap["status"] = r.status
        cap["req"] = r.request.post_data or ""
        try: cap["body"] = r.text()[:500]
        except Exception: cap["body"] = "(no body)"

def lab_c(pg, code):
    return pg.locator(f'label:has(span[title="{code}"])').first

def lab_input_c(pg, code):
    return lab_c(pg, code).locator("xpath=following::input[1]").first

def pick_c(pg, code, opt_text):
    sel = lab_c(pg, code).locator("xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(500)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=opt_text).first.click()
    pg.wait_for_timeout(400)

def pick_plain(pg, label_text, opt_text, filt=None):
    sel = pg.locator("label", has_text=label_text).first.locator(
        "xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(500)
    if filt:
        sel.locator("input").first.fill(filt); pg.wait_for_timeout(700)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=opt_text).first.click()
    pg.wait_for_timeout(400)

def fill_plain(pg, label_text, val):
    inp = pg.locator("label", has_text=label_text).first.locator("xpath=following::input[1]").first
    inp.fill(val); inp.press("Enter"); pg.click("body"); pg.wait_for_timeout(300)

def run_submit(pg):
    btn = pg.locator("button", has_text="③ 生成批次").first
    btn.click()
    for _ in range(40):
        pg.wait_for_timeout(1000)
        try:
            busy = btn.evaluate("e => e.classList.contains('is-loading') || e.disabled")
        except Exception:
            busy = False
        if not busy: break
    pg.wait_for_timeout(1200)

with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page()
    pg.on("response", on_resp)
    pg.goto(f"{BASE}/?tab=hire", wait_until="networkidle")
    pg.wait_for_timeout(2500)

    # ① 三元组
    pick_plain(pg, "单位", "吉林大学国际交流服务中心", filt="151")
    pick_c(pg, "ATB900", "58332")
    pick_c(pg, "ATB930", "37312")
    # ② 基本域
    lab_input_c(pg, "AAC002").fill(IDC)
    lab_input_c(pg, "AAC003").fill("测试员工甲")
    pick_c(pg, "AAC005", "汉族")
    pick_plain(pg, "合同类别", "固定期限")
    fill_plain(pg, "合同终止", "2028-11-01")   # 合同开始默认今日(api.YMD)
    w = pg.locator("label", has_text="合同工资").first.locator("xpath=following::input[1]").first
    w.fill("6800"); pg.wait_for_timeout(500)
    fill_plain(pg, "联系电话", "13000000000")
    fill_plain(pg, "身份证有效期", "2035-12-31")
    fill_plain(pg, "单位服务费", "150")
    fill_plain(pg, "个人服务费", "0")
    fill_plain(pg, "岗位", "测试岗"); fill_plain(pg, "部门", "测试部")
    pick_c(pg, "ATB90C", "否")
    lab_input_c(pg, "AAE00B").fill("T0001")
    lab_input_c(pg, "BBB001").fill("6222000011112222")
    # aae00p 默认「1-派遣」不动(f9 勘: 默认键在表·无 clearable)
    # 步: aae002 费用开始年月 = 故意留空

    # ── 腿A: aae002 缺失→提交 ──
    run_submit(pg)
    print(f"== 腿A(aae002 缺) status={cap.get('status')} ==")
    print("  body:", (cap.get("body") or "")[:400])
    req = cap.get("req") or ""
    aae002_in_req = '"aae002":null' in req or '"aae002": ""' in req
    print("  aae002 in payload null/empty:", aae002_in_req)
    ok_a = cap.get("status") == 400
    print(f"  {'PASS' if ok_a else 'FAIL'} 腿A: aae002 缺→400 | status={cap.get('status')}")
    # 保存 payload 原文(f9 补证请求)
    with open(f"{SHOT}/{RUN}_payload_400.json", "w") as f:
        f.write(req)
    try: pg.screenshot(path=f"{SHOT}/{RUN}_400.png")
    except Exception: pass

    # ── 腿B: 补填 aae002→提交 ──
    inp = pg.locator("label", has_text="费用开始年月").first.locator("xpath=following::input[1]").first
    inp.fill("2027-01"); inp.press("Enter"); pg.click("body"); pg.wait_for_timeout(400)
    run_submit(pg)
    print(f"== 腿B(aae002=202701) status={cap.get('status')} ==")
    print("  body:", (cap.get("body") or "")[:200])
    log = pg.evaluate("() => { const m = document.body.innerText.match(/批次 \\d+/); return m ? m[0] : ''; }")
    print(f"  {'PASS' if cap.get('status') == 200 else 'FAIL'} 腿B: 补填→200 | log={log!r}")
    b.close()

print("== DONE ==")
