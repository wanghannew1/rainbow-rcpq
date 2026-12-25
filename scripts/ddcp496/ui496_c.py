#!/usr/bin/env python3
"""ui496_c.py — 单496(c) tdck/hz [重置] 键 EP selection 失同步归真探针(红绿双模式·全程零写面)。

病灶: hz.js ckReset 修前只清 selRows(Vue 自账)不清 EP 网格内部勾选态 →
  (α) 视觉勾残留(登记语义=名册勾选清空未达) + (β) 下次任意行勾选触发
  selection-change 时 EP 用内部态重建 selRows=陈旧行隐形回流群写域
  (sel() 消费面=审核通过(勾选)/延续至下月(勾选)/公积金报增员工(勾选))。
刀面: hz.js ckGrid ref + ckReset 内 clearSelection()(单文件 8+/3-)。
旧锚: tdck_cont.js doReset :213-217(RowSet reset+grid setDataStore(null) 连带选择态死)
      tdcae_cont.js resetForm1 :525-529(store reset+addRow 连带动) — 旧端无失同步形态。

用法: ui496_c.py [BASE] [RUN] [--red]
  BASE 默认 http://localhost:18080; RUN 标记写日志文件名; --red=断言修前(病灶)形态。
数据面: 名册=/wb/hz/roster 只读 SELECT(tc9w aae002=202612 atc9w1='1' atc9w8<>'9'
  本地实拍 250 行·16 行态'1'+234 行态'4'·sync 生产域非 486 在测域);
  勾选/重置=纯客户端 EP 网格态, 零 POST/proc/DDL(全程只 GET)。
断言腿(9):
  A1 静态 js 面: 在役罐 /js/pages/hz.js 含 clearSelection(ref="ckGrid") — 红要求 0 现/绿≥1 现
  A2 锚: 重置/报增查询/清空条件三键在+名册网格(type=selection)在
  A3 名册加载: 年月 2026-12 报增查询 → 行数>=2(期望 250)
  A4 勾两行: row0 勾→勾数=1·row1 勾→勾数=2
  A5 主判: 点重置 → 红勾数=2(视觉残留)/绿勾数=0
  A6 回流硬门(内部态实拍): 点 row2 勾 → 红勾数=3(陈旧行回流)/绿勾数=1(仅本行)
  A7 二次重置幂等: 再点重置 → 红勾数=3/绿勾数=0
  A8 页面级 console error=0
  A9 roster 只读性守卫: 本探针全程发出的非静态请求数==基线(无 POST/proc)
"""
import re, sys, os
from datetime import datetime
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "r1"
RED = "--red" in sys.argv
TAG = "red" if RED else "green"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp496/shots"
os.makedirs(SHOT, exist_ok=True)
LOG = f"/home/ubuntu/github/rainbow-rcpq/work/ddcp496/ui496_c_{TAG}_{RUN}.log"
logf = open(LOG, "w", encoding="utf-8")

def emit(s):
    print(s); logf.write(s + "\n"); logf.flush()

errors, console_errs, nonstatic = [], [], []
pass_cnt = fail_cnt = 0
emit(f"# ui496_c.py BASE={BASE} run={RUN} mode={TAG} ts={datetime.now():%H:%M:%S}")

def ok(step, name, cond, extra="", mark="✅"):
    global pass_cnt, fail_cnt
    level = mark if cond else "❌"
    if cond: pass_cnt += 1
    else: fail_cnt += 1
    emit(f"A{step} {name} [{level}] | {extra}")

def vis_checked(t):
    return t.locator(".el-table__row .el-checkbox__input.is-checked").count()

def fill_ym(pg, val):
    inp = pg.locator("label", has_text="年月").first.locator("xpath=following::input[1]").first
    inp.fill(val); inp.press("Enter"); pg.click("body"); pg.wait_for_timeout(300)

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_default_timeout(9000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
    pg.on("console", lambda m: console_errs.append(m.text[:180]) if m.type == "error" else None)
    pg.on("request", lambda r: nonstatic.append(r.method + " " + r.url) if ("/wb/" in r.url or "/proc/" in r.url) else None)

    # A1 静态 js 面(在役罐载证)
    import urllib.request
    js = urllib.request.urlopen(BASE + "/js/pages/hz.js").read().decode("utf-8")
    n_cs = js.count("clearSelection")
    n_ref = js.count('ref="ckGrid"')
    if RED:
        ok(1, "静态面 clearSelection 在役罐 0 现(修前)", n_cs == 0 and n_ref == 0, f"clearSelection={n_cs} ref={n_ref}")
    else:
        ok(1, "静态面 clearSelection 入罐(修复载证)", n_cs >= 1 and n_ref == 1, f"clearSelection={n_cs} ref={n_ref}")

    pg.goto(f"{BASE}/?tab=hz", wait_until="networkidle"); pg.wait_for_timeout(2200)

    # A2 三键锚+名册网格
    btn_reset = pg.locator("button", has_text="重置").first
    btn_q = pg.locator("button", has_text="报增查询").first
    btn_ck = pg.locator("button", has_text="清空条件").first
    sel_col = pg.locator(".el-table .el-table__header .el-checkbox").count()
    ok(2, "三键锚+名册 selection 列表头",
       btn_reset.count() and btn_q.count() and btn_ck.count() and sel_col >= 1,
       f"reset={btn_reset.count()} query={btn_q.count()} clear={btn_ck.count()} header_ck={sel_col}")

    # A3 名册加载(只读)
    t = pg.locator(".el-table").first
    fill_ym(pg, "2026-12")
    btn_q.click(); pg.wait_for_timeout(2500)
    n_rows = t.locator(".el-table__row").count()
    ok(3, "名册加载(202612 只读)", n_rows >= 2, f"rows={n_rows} (期望 250·sync 生产域)")

    # A4 勾两行
    t.locator(".el-table__row").nth(0).locator(".el-checkbox").click(); pg.wait_for_timeout(600)
    v1 = vis_checked(t)
    ok(4, "row0 勾选→勾数=1", v1 == 1, f"v1={v1}")
    t.locator(".el-table__row").nth(1).locator(".el-checkbox").click(); pg.wait_for_timeout(600)
    v2 = vis_checked(t)
    ok(4, "row1 勾选→勾数=2", v2 == 2, f"v2={v2}")

    # A5 主判: 重置→视觉态
    btn_reset.click(); pg.wait_for_timeout(900)
    v3 = vis_checked(t)
    if RED:
        ok(5, "重置后视觉勾残留=2(病灶·登记语义未达)", v3 == 2, f"v3={v3}")
    else:
        ok(5, "重置后视觉勾=0(修复)", v3 == 0, f"v3={v3}")
    try: pg.screenshot(path=f"{SHOT}/{RUN}_after_reset.png")
    except Exception: pass

    # A6 回流硬门(内部态实拍): 点 row2 勾→勾数判陈旧回流
    t.locator(".el-table__row").nth(2).locator(".el-checkbox").click(); pg.wait_for_timeout(900)
    v4 = vis_checked(t)
    if RED:
        ok(6, "陈旧行回流(内部态残留实拍·群写域隐形扩大)", v4 == 3, f"v4={v4}")
    else:
        ok(6, "无陈旧回流(仅 row2 勾=1)", v4 == 1, f"v4={v4}")
    try: pg.screenshot(path=f"{SHOT}/{RUN}_after_reflow.png")
    except Exception: pass

    # A7 二次重置幂等
    btn_reset.click(); pg.wait_for_timeout(900)
    v5 = vis_checked(t)
    if RED:
        ok(7, "二次重置仍残留=3(病灶不变)", v5 == 3, f"v5={v5}")
    else:
        ok(7, "二次重置勾=0(幂等)", v5 == 0, f"v5={v5}")

    # A8 console error=0
    ok(8, "页面级 console error=0", len(console_errs) == 0 and len(errors) == 0,
       f"console={console_errs[:3]} pageerror={errors[:3]}")

    # A9 只读性守卫: 全程 /wb/ /proc/ 请求均为 GET
    bad = [r for r in nonstatic if not r.startswith("GET")]
    ok(9, "零写面守卫(非 GET 业务请求=0)", len(bad) == 0,
       f"reqs={len(nonstatic)} bad={bad[:3]}")

    b.close()

emit(f"SUMMARY ui496_c {TAG} run={RUN}: {pass_cnt}/{pass_cnt+fail_cnt} PASS RC={0 if fail_cnt==0 else 1}")
logf.close()
sys.exit(0 if fail_cnt == 0 else 1)
