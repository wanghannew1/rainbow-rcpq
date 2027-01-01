#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui478_diag.py — 单478 验收④ UI 手测腿: hire 页两新字段可见可填(零保存零写·校验链由 probe478 真存腿证)。
断言: ①「医保参保年月 AAA603」label 可见 ②「公积金参保年月 AAA503」label 可见
③「跨年缴费基数标识 ATC90R」label 可见 ④aae002 费用开始年月预填空(单478 考据: 旧模板手填无预填)
⑤aaa603 fill 202612 回显(fill 不提交) ⑥zero pageerror。
用法: ui478_diag.py [BASE] [RUN]"""
import sys, json
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
print(f"# BASE={BASE} run={RUN} script=ui478_diag.py")  # 532 恒行

NP, NF = 0, 0
def ok(name, cond, extra=""):
    global NP, NF
    if cond: NP += 1; print(f"  PASS {name}" + (f" | {extra}" if extra else ""))
    else: NF += 1; print(f"  FAIL {name}" + (f" | {extra}" if extra else ""))

errors = []
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page()
    __import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
    bauth.bpage(pg, BASE)  # 单585 改④: 登录腿(context 注 cookie·守卫开罐形)
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.goto(f"{BASE}/?tab=hire", wait_until="networkidle")
    pg.wait_for_timeout(1500)
    ok("D1 医保参保年月 AAA603 可见", pg.locator("label", has_text="医保参保年月").first.is_visible(),
       f"count={pg.locator('label', has_text='医保参保年月').count()}")
    ok("D2 公积金参保年月 AAA503 可见", pg.locator("label", has_text="公积金参保年月").first.is_visible())
    ok("D3 跨年缴费基数标识 ATC90R 可见", pg.locator("label", has_text="跨年缴费基数标识").first.is_visible())
    # aae002 费用开始年月 picker 输入值=空(单478 预填考据实拍)
    aae002_input = pg.locator("label", has_text="费用开始年月").locator("xpath=following::input[1]").first
    ok("D4 aae002 预填空", aae002_input.input_value() == "", f"value={aae002_input.input_value()!r}")
    # aaa603 fill 202612 回显(fill 不提交·零写)
    a603 = pg.locator("label", has_text="医保参保年月").locator("xpath=following::input[1]").first
    a603.fill("202612")
    pg.wait_for_timeout(300)
    ok("D5 aaa603 fill 202612 回显", a603.input_value() == "202612", f"value={a603.input_value()!r}")
    ok("D6 zero pageerror", not errors, json.dumps(errors[:3], ensure_ascii=False))
    b.close()

print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
