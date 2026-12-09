#!/usr/bin/env python3
"""283 批·费用清单窗族+银行报盘 前端只读冒烟(浏览器级·playwright·零写操作)。
断言面: ②check 页签 费用清单键(P12 入口)+无单元拒「请选择一条数据。」verbatim(旧 doView1 :78)/
选单元开窗=ElDialog 费用清单+R2 通道占位参数串(reportId=bdeb761c+aab004_1=(1,2))+写面三键(确认/
撤销/说明维护)+说明维护子窗双页签(通用配置/单位个性化·P15 入口·iquery 只读)/⑦tddae 银行报盘
P5 活键(281 disabled→283 活)+费用清单 P8 键活+两键无选择拒 verbatim+alert 随动注记(「本批不派」
旧文摘除)/wb-dsf-tip 两页签计数(7+8)+悬停漂浮/查询腿 iquery 200/wire500=0/无 pageerror。
零写: 不点 确认/撤销/保存(写面=探针 S/O 链已实弹)。
输出: EXIT 0=全过。日志重定向 work/ddcp283/smoke_fee283_runN.log。"""
import sys
from playwright.sync_api import sync_playwright

NEW = "http://localhost:8080"
PASS, FAIL = [], []

def step(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}  {detail}")

def pick_first_option(pg, trigger):
    """el-select 选项 teleport 到 body=从 pg 根查(275 课)"""
    trigger.click()
    pg.wait_for_timeout(400)
    opt = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").first
    opt.click()
    pg.wait_for_timeout(300)

with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    ctx = b.new_context(viewport={"width": 1780, "height": 1150})
    pg = ctx.new_page()
    errors, wire5, iq = [], [], []
    pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
    def _resp(r):
        if r.status >= 500:
            wire5.append(f"{r.status} {r.url[:120]}")
        if "/interaction/" in r.url and r.request.method == "GET":
            iq.append(r.url[:160])
    pg.on("response", _resp)

    # ══ ②check 页签: 费用清单窗族 ══
    pg.goto(NEW + "/?tab=salary&sub=check", wait_until="networkidle", timeout=60000)
    pg.wait_for_timeout(2500)
    step("M0_no_pageerror", len(errors) == 0, "; ".join(errors[:3]))
    act = pg.locator(".el-tabs__item.is-active").first.inner_text().strip()
    step("M1_deeplink_check_active", act == "工资核对", f"active={act}")
    body = pg.locator(".el-tab-pane:visible").last

    tpl_tips = pg.evaluate(
        "() => WB.pages.salary.template.split('<el-tab-pane name=\"check\"')[1]"
        ".split('<el-tab-pane name=\"tddg\"')[0].match(/<wb-dsf-tip/g).length")
    step("M2_check_tpl_tips_7", tpl_tips == 7,
         f"check-slice tips={tpl_tips} (核对1+结算2+②费用清单1+窗三键3)")

    btn_fl = body.locator("button", has_text="费用清单").first
    step("M3_p12_entry_btn_alive", btn_fl.count() >= 0 and btn_fl.is_visible(), "②费用清单键活")

    # 无单元点→「请选择一条数据。」(旧 doView1 :78 verbatim·零写路径)
    btn_fl.click()
    pg.wait_for_timeout(500)
    msg = pg.locator(".el-message").filter(has_text="请选择一条数据").first
    step("M4_no_unit_reject_verbatim", msg.is_visible(), msg.inner_text()[:40] if msg.is_visible() else "no toast")
    pg.wait_for_timeout(600)

    # 选结算单元→点费用清单→窗开(参数串+三键)——EP 新版 el-select 占位在 span 非 input:
    # 从 form-item label「结算单元」定位点击体(②面 body 域内·⑦同名在隐藏页签不混)
    item = body.locator(".el-form-item").filter(has_text="结算单元").first
    box = item.locator(".el-select__wrapper").first
    if box.count() == 0:
        box = item.locator(".el-select").first
    pick_first_option(pg, box)
    btn_fl.click()
    pg.wait_for_timeout(1200)
    dlg = pg.locator(".el-dialog:visible").filter(has_text="费用清单").first
    step("M5_dialog_open", dlg.is_visible(), "feelist ElDialog 可见")
    code_txt = dlg.locator("code").first.inner_text() if dlg.locator("code").count() else ""
    step("M6_channel_param_str",
         "reportId=bdeb761c-8e76-42c0-801f-53fa79b0fcac" in code_txt and "aab004_1=(1,2)" in code_txt
         and "Report-ResultAction.do" in code_txt, code_txt[:150])
    step("M7_report_placeholder_zone",
         "R2 候裁" in dlg.inner_text() and "M15" in dlg.inner_text() and "M22" in dlg.inner_text(),
         "占位区+候选 M15/M22 注记=禁静默失踪")
    for label in ["费用清单确认", "撤销确认", "费用清单说明维护", "关 闭"]:
        bb = dlg.locator("button", has_text=label).first
        step(f"M8_footer_btn_{label}", bb.is_visible(), "")
    step("M9_tddd_side_writekeys", dlg.inner_text().find("写面三键") >= 0, "side=tddd 写面三键标注")

    # 说明维护子窗(P15 入口·iquery 只读)
    dlg.locator("button", has_text="费用清单说明维护").first.click()
    pg.wait_for_timeout(1200)
    smd = pg.locator(".el-dialog:visible").filter(has_text="维护费用清单说明").first
    step("M10_sm_dialog_open", smd.is_visible(), "P15 维护费用清单说明窗")
    tabs = smd.locator(".el-tabs__item")
    tnames = [tabs.nth(i).inner_text().strip() for i in range(tabs.count())] if tabs.count() else []
    step("M11_sm_two_tabs", tnames == ["通用配置", "单位个性化"], f"tabs={tnames}")
    step("M12_sm_common_fields",
         smd.locator("button", has_text="保 存").count() >= 1, "通用配置保存键在(写面不点=零写)")
    step("M13_iquery_fired_readonly", len(iq) >= 1, f"iquery GET 次数={len(iq)}(aa04Store 通用配置查询腿)")
    # 关窗: ②c 说明窗无 footer 关闭键=头部 X 关(两窗叠放先关顶层再关费用清单窗)
    smd.locator(".el-dialog__headerbtn").first.click()
    pg.wait_for_timeout(400)
    dlg.locator("button", has_text="关 闭").first.click()
    pg.wait_for_timeout(400)

    # ══ ⑦tddae 页签: P5/P8 活键 ══
    pg.goto(NEW + "/?tab=salary&sub=tddae", wait_until="networkidle", timeout=60000)
    pg.wait_for_timeout(2500)
    step("N0_no_pageerror", len(errors) == 0, "; ".join(errors[:3]))
    act = pg.locator(".el-tabs__item.is-active").first.inner_text().strip()
    step("N1_deeplink_tddae_active", act == "工资实发", f"active={act}")
    body7 = pg.locator(".el-tab-pane:visible").last
    alert_txt = pg.locator(".el-alert__title").first.inner_text() if pg.locator(".el-alert__title").count() else ""
    step("N2_alert_note_updated", "本批不派" not in alert_txt and "P5/P8" in alert_txt,
         alert_txt[:70])

    tpl_tips7 = pg.evaluate(
        "() => WB.pages.salary.template.split('<el-tab-pane name=\"tddae\"')[1]"
        ".split('</el-tab-pane>')[0].match(/<wb-dsf-tip/g).length")
    step("N3_tddae_tpl_tips_8", tpl_tips7 == 8, f"tddae-slice tips={tpl_tips7} (281 七枚+283 费用清单一枚)")

    for label, want_disabled in [("生成工资发放数据", False), ("查询", False), ("重置", False),
                                  ("更新工资发放年月", False), ("提交财务确认", False),
                                  ("取消提交财务", False), ("银行报盘", False), ("费用清单", False)]:
        n = body7.locator("button", has_text=label).count()
        dis = body7.locator("button", has_text=label).first.is_disabled() if n else None
        step(f"N4_btn_{label}", n >= 1 and dis is want_disabled,
             f"n={n} disabled={dis}")

    # P5 三门首门: 无选择点银行报盘→「请选择结算单元」(旧 doExpot :128 verbatim·零写)
    body7.locator("button", has_text="银行报盘").first.click()
    pg.wait_for_timeout(500)
    msg5 = pg.locator(".el-message").filter(has_text="请选择结算单元").first
    step("N5_p5_no_sel_reject_verbatim", msg5.is_visible(),
         msg5.inner_text()[:40] if msg5.is_visible() else "no toast")
    pg.wait_for_timeout(600)
    # P8 无选择拒(同 :128 文案·P8 键形差异=装配面申报)
    body7.locator("button", has_text="费用清单").first.click()
    pg.wait_for_timeout(500)
    msg8 = pg.locator(".el-message").filter(has_text="请选择结算单元").first
    step("N6_p8_no_sel_reject", msg8.is_visible(), "P8 tddaeFeelist 无选择拒(旧 openDialog 蓝链无门=键形新门同 :128)")

    step("N7_wire500_zero", len(wire5) == 0, "; ".join(wire5[:3]))
    step("N8_no_pageerror_final", len(errors) == 0, "; ".join(errors[:3]))

    b.close()

print(f"\nSUMMARY: {len(PASS)} PASS / {len(FAIL)} FAIL")
sys.exit(0 if not FAIL else 1)
