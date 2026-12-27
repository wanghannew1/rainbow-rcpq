#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe485_required_marks.py — 单485 必填红星运行态探针(票文验收1: 星标在役渲染)。

腿: playwright 开各面 tab/路径 → 数 .el-form-item.is-required(EP 原生 required attr 渲染形
=is-required 类+label::before 红星)——断言计数=落标审定集(hire 13/imports 3/hz 3)。
用法: probe485_required_marks.py [BASE] [RUN]
"""
import sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
print(f"# BASE={BASE} run={RUN} fx=单485探针")

NP, NF = 0, 0
def ok(name, cond, extra=""):
    global NP, NF
    if cond: NP += 1; print(f"  PASS {name}" + (f" | {extra}" if extra else ""))
    else: NF += 1; print(f"  FAIL {name}" + (f" | {extra}" if extra else ""))

# (tab 路径, 期望 is-required 数, 域白名单抽样)
LEGS = [
    ("hire", 13, ["联系电话", "身份证有效期", "单位服务费/月"]),   # P0 三域抽样
    ("imports", 3, []),
    ("hz", 3, ["年月"]),
    ("salary", 3, ["工资所属年月", "工资发放次数", "结算单元"]),   # r2 补标: tddg.atb930+tddb.atc931/atc937
    ("tax", 2, ["险金户头", "报盘年月"]),                          # r2 补标: 报盘生成参数(旧 setRequired 双域)
]

with sync_playwright() as pw:
    b = pw.chromium.launch()
    page = b.new_page()
    page.set_default_timeout(15000)
    for tab, expect, samples in LEGS:
        page.goto(f"{BASE}/?tab={tab}", wait_until="domcontentloaded")
        page.wait_for_timeout(2500)
        reqs = page.locator(".el-form-item.is-required")
        n = reqs.count()
        ok(f"{tab} 星标计数 {n}>={expect}", n >= expect, f"got={n}")
        for s in samples:
            hit = reqs.filter(has_text=s).count() if hasattr(reqs, 'filter') else 0
            try:
                hit = page.locator(".el-form-item.is-required", has_text=s).count()
            except Exception:
                hit = 0
            ok(f"{tab} 抽样星标「{s}」在役", hit >= 1, f"hit={hit}")
    b.close()

print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
