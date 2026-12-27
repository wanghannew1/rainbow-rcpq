#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g06_cleanup.py — f9 处置令①: 审核台 UI 驳回两件待审变更(勿直删表·逻辑处置)
50000273=run1 步31 误写(张艳艳 13063319851214432X·合同 69750·tc92 10000003)
50000270=并行代理 tc90_bp2 导入件(测试员工甲·atb900=10000009·atb91z=10000002)
路径=audit 页过滤(审核类型=员工变更审核+提交经办日期=当日)→选行→审核不通过原因
→批量审核不通过→confirm「确认全部审核不通过？」→PRC_员工批量审核不通过→ATB912='4'。
用法: [BASE] [RUN]"""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui486_gb import *   # noqa

init_args("g06_cleanup")
from playwright.sync_api import sync_playwright

TARGETS = ["50000273", "50000270"]
REASON = "单486探针误操作驳回(f9处置令①)"
STAT = {}

def lab_rg(root, txt):
    return root.locator("label.el-form-item__label").filter(
        has_text=re.compile("^" + re.escape(txt) + "$")).first

def lab_inp(root, txt):
    return lab_rg(root, txt).locator("xpath=following::input[1]").first

def lab_sel(root, txt):
    return lab_rg(root, txt).locator("xpath=following::*[contains(@class,'el-select')][1]").first

def pick_opt(pg, sel, contains=None):
    """开下拉→按 contains 选→返回(选中文本, 前12项); 无匹配关下拉返 None"""
    sel.click(); pg.wait_for_timeout(600)
    items = opts_vis(pg)
    texts = items.evaluate_all("els => els.map(e => e.textContent.trim())")
    choose = None
    for i, t in enumerate(texts):
        if contains and contains not in t:
            continue
        choose = i
        break
    if choose is None:
        pg.click("body"); pg.wait_for_timeout(300)
        return None, texts[:12]
    items.nth(choose).click(); pg.wait_for_timeout(500)
    return texts[choose], texts[:12]

with sync_playwright() as pw:
    b, pg = launch(pw)
    wire(pg)

    def reject_one(atb, step):
        i = find_row(pg, atb)
        if i < 0:
            ok(step, f"{atb} 不在过滤后列表", False, "i=-1·如实记", "⚠️")
            STAT[atb] = "not_found"
            return
        row_check(pg, i); pg.wait_for_timeout(400)
        filled = ""
        for mk in [
            lambda: lab_inp(pg, "审核不通过原因"),
            lambda: pg.locator("input[placeholder*='审核不通过']").first,
            lambda: pg.locator("textarea[placeholder*='审核不通过']").first,
        ]:
            try:
                inp = mk()
                if inp.count():
                    inp.fill(REASON); pg.wait_for_timeout(300)
                    filled = inp.input_value()[:20]; break
            except Exception:
                continue
        btn(pg, "批量审核不通过").click(); pg.wait_for_timeout(900)
        mt = mbox_text(pg, 3500)
        confirm_ok = "确认全部审核不通过" in mt
        ts = toast_after(pg, lambda: mbox_act(pg, "确定"), w=4500)
        pg.wait_for_timeout(3000)
        hit = any("审核不通过保存成功" in t for t in ts)
        gone = find_row(pg, atb) < 0
        allok = confirm_ok and hit and gone
        ok(step, f"驳回 {atb}(原因已填={bool(filled)})", allok,
           f"confirm={mt!r} toasts={ts} gone={gone} reason={filled!r}",
           "✅" if allok else "🚨")
        STAT[atb] = "rejected" if allok else ("confirm_fail" if not confirm_ok else
                                              ("toast_miss" if not hit else "row_still"))

    @step_try(1, "审核台开+过滤(员工变更审核+当日)")
    def s1():
        goto(pg, "audit", 3500)
        r = pick_opt(pg, lab_sel(pg, "审核类型"), contains="员工变更")
        pg.wait_for_timeout(500)
        di = lab_inp(pg, "提交经办日期开始")
        di.fill("2026-12-22"); di.press("Enter"); pg.click("body"); pg.wait_for_timeout(500)
        toast_after(pg, lambda: btn(pg, "查询").click(), w=4000)
        pg.wait_for_timeout(1500)
        rt = rows_txt(pg, n=40)
        ok(1, "过滤后列表出当日变更行(两目标在列)",
           any("50000273" in x for x in rt) and any("50000270" in x for x in rt),
           f"chosen={r!r} rows={len(rt)} r0={rt[:2]}")

    @step_try(2, "驳回 50000273(张艳艳误写件)")
    def s2():
        reject_one("50000273", 2)

    @step_try(3, "驳回 50000270(并行导入件)")
    def s3():
        reject_one("50000270", 3)

    b.close()

with open(f"{WORK}/g06_cleanup_result.json", "w", encoding="utf-8") as f:
    json.dump({"targets": TARGETS, "stat": STAT, "reason": REASON}, f, ensure_ascii=False, indent=1)
summary_extra()
print("== CLEANUP_RESULT ==", json.dumps(STAT, ensure_ascii=False))
exit_code()
