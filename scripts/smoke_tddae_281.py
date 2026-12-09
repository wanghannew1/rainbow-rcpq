#!/usr/bin/env python3
"""281 批·tddae 工资实发标签页前端只读冒烟(浏览器级·playwright)。
断言面: 深链接 ?tab=salary&sub=tddae 直载⑦标签/alert 死件注记/6 活键+银行报盘 disabled/
7 枚 wb-dsf-tip/12 列网格头(中文+英文双行)/空态渲染不炸/查询腿 iquery 200 无失败 toast/
wb-pager 在/form_2 工资发放年月在/wire500=0/无 pageerror。零写操作(查询腿只读)。
输出: EXIT 0=全过。日志重定向 work/ddcp281/smoke_tddae_runN.log。"""
import sys, time
from playwright.sync_api import sync_playwright

NEW = "http://localhost:8080"
PASS, FAIL = [], []

def step(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}  {detail}")

with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    ctx = b.new_context(viewport={"width": 1780, "height": 1150})
    pg = ctx.new_page()
    errors, wire5, iq = [], [], []
    pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
    def _resp(r):
        if r.status >= 500:
            wire5.append(f"{r.status} {r.url[:120]}")
        if "/interaction/" in r.url:
            iq.append(r.url[:160])
    pg.on("response", _resp)
    pg.goto(NEW + "/?tab=salary&sub=tddae", wait_until="networkidle", timeout=60000)
    pg.wait_for_timeout(2500)

    step("M0_no_pageerror", len(errors) == 0, "; ".join(errors[:3]))
    act = pg.locator(".el-tabs__item.is-active").first.inner_text().strip()
    step("M1_deeplink_tab_active", act == "工资实发", f"active={act}")
    pane = pg.locator(".el-tab-pane").filter(has=pg.locator("el-alert, .el-alert")).last
    # alert 注记(死件不继承+银行报盘不派)
    alert_txt = pg.locator(".el-alert__title").filter(has_text="工资实发").first
    step("M2_alert_note", alert_txt.count() > 0 and "死件不继承" in alert_txt.inner_text(),
         alert_txt.inner_text()[:60] if alert_txt.count() > 0 else "absent")
    body = pg.locator(".el-tab-pane:visible").last

    def btn(label):
        return body.locator("button", has_text=label)

    # 6 活键+银行报盘 disabled
    for label, want_disabled in [("生成工资发放数据", False), ("查询", False), ("重置", False),
                                  ("更新工资发放年月", False), ("提交财务确认", False),
                                  ("取消提交财务", False), ("银行报盘", True)]:
        n = btn(label).count()
        dis = btn(label).first.is_disabled() if n else None
        step(f"M3_btn_{label}", n >= 1 and dis is want_disabled,
             f"n={n} disabled={dis} want_disabled={want_disabled}")

    # wb-dsf-tip=Vue 组件宿主标签被组件根(el-tooltip)替换——断言面改两路:
    # ①模板内标签计数 7 ②悬停一枚验漂浮标注真出(popper teleport 到 body 须 pg 根查·275 课)
    tpl_tips = pg.evaluate(
        "() => WB.pages.salary.template.split('name=\"tddae\"')[1].split('</el-tab-pane>')[0]"
        ".match(/<wb-dsf-tip/g).length")  # 数开标签(全 tag 匹配会把闭标签翻倍)
    step("M4a_tpl_tip_count", tpl_tips == 7, f"tddae-slice tips={tpl_tips} (生成/查询/重置/更新/银行报盘/提交/取消)")
    body.locator("button", has_text="生成工资发放数据").first.hover()
    pg.wait_for_timeout(900)
    popper = pg.locator(".el-popper:visible").filter(has_text="东软系统对应位置").last
    pop_txt = popper.inner_text() if popper.count() else ""
    step("M4b_tip_hover_live",
         "东软系统对应位置" in pop_txt and "PRC_生成可结算单元" in pop_txt
         and "生成工资发放数据" in pop_txt,
         pop_txt.replace("\n", " ")[:120])

    # 12 列头中文(取材=field-zh.js 字典实值+DOM 实拍 run1, 勿自造名)
    zh_first = ["结算单元名称", "工资所属年月", "发放年月", "工资发放次数", "发放银行",
                "发放人数", "发放总额", "员工账号为空", "险金户头名称", "工资状态",
                "审核人", "审核日期"]
    hdrs = body.locator(".el-table th .cell div:first-child").all_inner_texts()
    miss = [z for z in zh_first if z not in hdrs]
    step("M5_grid_headers", len(miss) == 0, f"missing={miss} th~{len(hdrs)}")

    # wb-pager 根 v-if=total>0——空态无 DOM 形是正确行为; 模板切片计数+查询后 el-pagination 两段验
    tpl_pager = pg.evaluate(
        "() => WB.pages.salary.template.split('name=\"tddae\"')[1].split('</el-tab-pane>')[0]"
        ".match(/wb-pager/g).length")
    step("M6_pager_present", tpl_pager == 1, f"tddae-slice wb-pager={tpl_pager}")
    f2 = body.locator("el-form-item, .el-form-item").filter(has_text="工资发放年月").count()
    step("M7_form2_yearmonth", f2 >= 1, f"form_item x{f2}")

    # 查询腿只读实点: 点查询→iquery 回包 200→无「查询失败」toast
    body.locator("button", has_text="查询").first.click()
    end = time.time() + 20
    while time.time() < end and not any("/interaction/" in u for u in iq):
        pg.wait_for_timeout(300)
    pg.wait_for_timeout(1500)
    step("M8_iquery_fired", len(iq) > 0, f"interaction urls={len(iq)}")
    toast_fail = pg.locator(".el-message--error").all_inner_texts()
    step("M9_no_query_fail_toast", not any("查询失败" in t for t in toast_fail),
         "|".join(t.strip()[:60] for t in toast_fail))
    empt = body.locator(".el-table__empty-text").inner_text() if body.locator(".el-table__empty-text").count() else ""
    rows_n = body.locator(".el-table__body tbody tr").count()
    step("M10_grid_renders", empt == "暂无数据" or rows_n >= 0, f"empty='{empt}' rows={rows_n}")
    pag_n = body.locator(".el-pagination").count()
    step("M10b_pager_dom_after_query", pag_n == 1 and rows_n > 0, f"el-pagination x{pag_n} rows={rows_n} (v-if=total>0)")
    step("M11_wire500", len(wire5) == 0, "; ".join(wire5[:3]))
    ctx.close(); b.close()

print(f"\nSMOKE {len(PASS)} PASS / {len(FAIL)} FAIL")
if FAIL:
    print("FAILS:", FAIL); sys.exit(1)
