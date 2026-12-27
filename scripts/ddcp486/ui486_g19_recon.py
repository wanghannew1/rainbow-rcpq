#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g19_recon.py — 单486 组β 七面 DOM 侦察(按钮/label/h4/kv 原文), 供 g19-g25 脚本写锚。只读不写。"""
import sys, re, json
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
errs = []
def dump(pg, tag, tab, sub=None):
    url = f"{BASE}/?tab={tab}" + (f"&sub={sub}" if sub else "")
    pg.goto(url, wait_until="networkidle"); pg.wait_for_timeout(2500)
    out = {"tab": tag}
    out["tabs"] = pg.locator(".el-tabs__item").evaluate_all("els => els.map(e => [e.textContent.trim(), e.className.includes('is-active')])")
    out["h4"] = pg.locator("h4:visible").evaluate_all("els => els.map(e => e.textContent.trim())")
    out["buttons"] = pg.locator("button:visible").evaluate_all("els => [...new Set(els.map(e => e.textContent.trim()))].filter(t=>t)")
    out["labels"] = pg.locator("label:visible").evaluate_all("els => [...new Set(els.map(e => e.textContent.trim()))].filter(t=>t).slice(0,40)")
    out["kv"] = pg.locator(".kv:visible, pre:visible").evaluate_all("els => els.slice(0,6).map(e => e.textContent.trim().slice(0,180))")
    out["placeholders"] = pg.locator("input:visible").evaluate_all("els => [...new Set(els.map(e => e.placeholder).filter(p=>p))].slice(0,25)")
    print("=== " + json.dumps(out, ensure_ascii=False))

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page()
    pg.on("pageerror", lambda e: errs.append(str(e)[:200]))
    pg.on("console", lambda m: errs.append("C:"+m.text[:150]) if m.type == "error" else None)
    for tab, sub in [("report","a"), ("report","af"), ("report","ax"), ("report","yy"),
                     ("social",None), ("hz",None), ("insure",None), ("jishu",None), ("yue",None), ("yy",None)]:
        try:
            dump(pg, f"{tab}{sub or ''}", tab, sub)
        except Exception as e:
            print(f"=== DUMP_FAIL {tab}{sub or ''}: {e}")
    b.close()
print("== ERRS ==", errs[:20])
