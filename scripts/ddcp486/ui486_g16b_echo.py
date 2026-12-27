#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g16b_echo.py — g16b resume R3 步20 echo 考据腿补跑(纯只读零写):
resume R3 FAIL=wb-dsf-tip 悬停气泡(el-popper)拦 dblclick 次击(g17a run2 overlay 课同族)→
改 dispatch_event("dblclick") 直派事件绕指针拦截。B=10000131 回炉后 flag=2 池双击开单笔
弹窗→抓全文→tb90Store 段(协议信息/社保信息/当前缴费比例)渲染态+单位基本信息段(AUDLG
tdad|11 ab01Store 不在 DLG2 q 链=静态恒缺预期)→「关闭」钮关窗。
用法: [BASE] [RUN]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui486_gb import *   # noqa
from ui486_gb import _root

init_args("g16b_echo")
from playwright.sync_api import sync_playwright

RESULT = {}

with sync_playwright() as pw:
    b, pg = launch(pw)
    wire(pg)
    goto(pg, "audit&sub=tdad", 3500)
    try:
        pick_plain(pg, "审核类型", opt_text="11 新签协议审核", scope=_root(pg))
        pick_plain(pg, "审核标志", opt_text="2 提交未审核", scope=_root(pg))
        pg.wait_for_timeout(300)
        toast_after(pg, lambda: btn(pg, "查询").click(), w=4000)
        pg.wait_for_timeout(1500)
        rt = rows_txt(pg)
        if not any("10000131" in t for t in rt):
            ok(20, "步20 echo 前置", False, f"B 不在回炉后 flag=2 池 rows={rt}", "⚠️")
        else:
            i = find_row(pg, "10000131")
            row = _root(pg).locator(".el-table__row").nth(i)
            mouse_park(pg)
            row.dispatch_event("dblclick")   # 绕 wb-dsf-tip popper 指针拦截(g17a run2 课同族)
            pg.wait_for_timeout(2200)
            txt = ""
            try:
                txt = pg.locator(".el-dialog:visible").first.inner_text()
            except Exception:
                pass
            sec = {k: (k in txt) for k in ("协议信息", "社保信息", "当前缴费比例", "单位基本信息", "审核信息")}
            unit = "国际交流服务中心" in txt
            form_ok = ("审核结果" in txt) and ("3 审核通过" in txt)
            ok(20, "步20 echo 考据(只读开窗): 段渲染实拍 协议信息/社保信息/比例=" + str(sec["协议信息"])
                   + "/" + str(sec["社保信息"]) + "/" + str(sec["当前缴费比例"])
                   + "·单位基本信息=" + str(sec["单位基本信息"]) + "(静态预期 False·ab01Store 不在 q 链)"
                   + "·审核信息段=" + str(sec["审核信息"]) + "·弹窗含单位名=" + str(unit)
                   + "·表单默认3=" + str(form_ok),
               sec["协议信息"] and sec["审核信息"] and form_ok and not sec["单位基本信息"],
               f"len={len(txt)} 头220={txt[:220]!r}")
            RESULT["echo"] = {"sec": sec, "unit": unit, "form": form_ok, "len": len(txt), "head": txt[:220]}
            mouse_park(pg)
            try:
                btn(pg, "关闭").click()
            except Exception:
                pg.locator(".el-dialog:visible .el-dialog__headerbtn").first.click()
            pg.wait_for_timeout(600)
    except Exception as e:
        ok(20, "步20 echo 考据腿", False, f"EXC {type(e).__name__}: {e}", "🚨")
        cleanup_overlays(pg)
    shot(pg, "g16b_echo_final")
    ok(29, "全程零红字(pageerror/console.error/4xx5xx)",
       not errors and not console_errs and not bad_resp,
       f"errs={len(errors)} cmsg={len(console_errs)} http={len(bad_resp)}")
    b.close()

with open(f"{WORK}/G16B_ECHO_RESULT.json", "w", encoding="utf-8") as f:
    json.dump(RESULT, f, ensure_ascii=False, indent=1)
summary_extra()
print("== G16B_ECHO_RESULT ==", json.dumps(RESULT, ensure_ascii=False))
exit_code()
