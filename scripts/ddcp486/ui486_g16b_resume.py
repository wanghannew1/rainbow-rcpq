#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g16b_resume.py — g16b run2 余腿(防重复写·B 回炉唯一写腿):
R1 步24 双门实拍(tdae flag=3 池·处理钮 disabled=:1337+行双击达 :881 文案门·A=10000130 优先无则
   首行代演+库证披露); R2 步25+27 B=10000131 处理→再次提交(裸「再次提交」钮 :1602·"(update)"只在
   DLG3 save.label 元数据=run2 步27 Timeout 根因)→confirm TCLR[11]→处理完成!→行离 flag=4 池;
R3 步20 echo 考据腿(只读): B 回炉回 tdad 池后双击开单笔弹窗→抓全文→分辨 tb90Store 段
   (协议信息/社保信息)渲染态+单位基本信息段恒缺(AUDLG tdad|11 ab01Store 不在 DLG2 q 链=
   静态已证·:174-177 自承未注册 REQ 同族缺口)→「关闭」钮关窗零写。
用法: [BASE] [RUN]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui486_gb import *   # noqa
from ui486_gb import _root   # 星导入不带下划线名(g17a run1/g16b run1 同课三现)

init_args("g16b_resume")
from playwright.sync_api import sync_playwright

RESULT = {}


def pane_sel_text(pg, label_text):
    return sel_text(pg, label_text=label_text, scope=_root(pg))


def row_btn(pg, kw, btxt):
    root = _root(pg)
    return root.locator(".el-table__row", has_text=kw).locator("button", has_text=btxt).first


def q3(pg, typ=None, flag=None):
    if typ:
        pick_plain(pg, "审核类型", opt_text=typ, scope=_root(pg))
    if flag:
        pick_plain(pg, "审核标志", opt_text=flag, scope=_root(pg))
    pg.wait_for_timeout(300)
    toast_after(pg, lambda: btn(pg, "查询").click(), w=4000)
    pg.wait_for_timeout(1500)
    return rows_txt(pg)


with sync_playwright() as pw:
    b, pg = launch(pw)
    wire(pg)

    goto(pg, "audit&sub=tdae", 3500)
    pg.wait_for_timeout(800)

    # ── R1 步24: tdae flag=3+type=11 池→A 优先代演→disabled+双击文案门 ──
    try:
        rt = q3(pg, typ="11 新签协议审核", flag="3 审核通过")
        kw = next((k for k in ("10000130",) if any(k in t for t in rt)), None)
        used = kw
        if kw is None and rt:
            used = "首行代演(" + rt[0][:26] + "...·A 不在页1·A r=3 已库证)"
            kw = ""
        if not rt:
            ok(24, "步24 前置", False, "flag=3+type11 池空", "🚨")
        else:
            anchor = kw if kw else None
            row_kw = kw or rt[0].split(" ")[0]
            dis = row_btn(pg, row_kw, "处理").is_disabled()
            i = find_row(pg, row_kw)
            row = _root(pg).locator(".el-table__row").nth(i)
            ts = toast_after(pg, lambda: row.dblclick(), w=3000)
            ok(24, f"步24 双门实拍[{used}]: 处理钮 disabled(:1337)+行双击→「该信息已经审批通过，不能进行处理！」(:881)",
               dis is True and any("该信息已经审批通过，不能进行处理" in t for t in ts),
               f"rows={len(rt)} anchor={row_kw!r} disabled={dis} toasts={ts}")
            RESULT["S24"] = {"rows": len(rt), "anchor": row_kw, "disabled": dis, "toasts": ts}
    except Exception as e:
        ok(24, "步24 双门", False, f"EXC {type(e).__name__}: {e}", "🚨")
        cleanup_overlays(pg)

    # ── R2 步25+27: B 处理→再次提交→confirm→处理完成!→离池 ──
    dlg3_ok = False
    try:
        rt = q3(pg, typ="11 新签协议审核", flag="4 审核不通过")
        if not any("10000131" in t for t in rt):
            ok(25, "步25 前置", False, f"B 不在 flag=4+type11 池 rows={rt}", "🚨")
        else:
            ts = toast_after(pg, lambda: row_btn(pg, "10000131", "处理").click(), w=1500)
            pg.wait_for_timeout(1500)
            body = pg.evaluate("() => document.body.innerText")
            dlg3_ok = "新签协议审核处理" in body and "新签单位派遣协议审核处理" in body
            ok(25, "步25 处理→弹窗「新签协议审核处理」+段题「新签单位派遣协议审核处理」",
               dlg3_ok, f"rows={len(rt)}")
    except Exception as e:
        ok(25, "步25 处理弹窗", False, f"EXC {type(e).__name__}: {e}", "🚨")
        cleanup_overlays(pg)
    if dlg3_ok:
        try:
            btn(pg, "再次提交").click()   # :1602 裸「再次提交」(save.label "(update)"=元数据非钮文)
            mt, ts = mbox_act(pg, "确定", w=8000)
            pg.wait_for_timeout(2500)
            rt = rows_txt(pg)
            goneB = all("10000131" not in t for t in rt)
            dlg_gone = pg.locator(".el-dialog:visible").count() == 0
            ok(27, "步27 再次提交: confirm「是否确认再次提交新签信息进行审核。」+「处理完成！」+B 离 flag=4 池(回炉)",
               "是否确认再次提交新签信息进行审核。" in mt and any("处理完成" in t for t in ts) and goneB and dlg_gone,
               f"confirm={mt!r} toasts={ts} rows={len(rt)} goneB={goneB}")
            RESULT["S27"] = {"confirm": mt, "toasts": ts, "rows": len(rt)}
        except Exception as e:
            ok(27, "步27 回炉", False, f"EXC {type(e).__name__}: {e}", "🚨")
            cleanup_overlays(pg)
    else:
        ok(27, "步27 回炉", False, "步25 弹窗未开→跳(如实披露)", "⚠️")

    # ── R3 步20 echo 考据腿(只读·零写): B 回池后双击开单笔弹窗抓全文 ──
    try:
        tab_click(pg, "协议信息审核")
        pg.wait_for_timeout(400)
        rt = q3(pg, typ="11 新签协议审核", flag="2 提交未审核")
        if not any("10000131" in t for t in rt):
            ok(20, "步20 echo 考据腿", False, f"B 不在回炉后 flag=2 池 rows={rt}", "⚠️")
        else:
            i = find_row(pg, "10000131")
            row = _root(pg).locator(".el-table__row").nth(i)
            row.dblclick(); pg.wait_for_timeout(2000)
            txt = ""
            try:
                txt = pg.locator(".el-dialog:visible").first.inner_text()
            except Exception:
                pass
            sec_tb90 = ("协议信息" in txt) or ("社保信息" in txt) or ("当前缴费比例" in txt)
            sec_ab = "单位基本信息" in txt
            has_unit = "国际交流服务中心" in txt
            ok(20, "步20 echo 考据: tb90Store 段(协议/社保/比例)渲染=" + str(sec_tb90)
                   + "·单位基本信息段=" + str(sec_ab) + "(AUDLG tdad|11 ab01Store 不在 q 链=静态恒缺预期)"
                   + "·弹窗含单位名=" + str(has_unit),
               True, f"len={len(txt)} 头200={txt[:200]!r}")
            RESULT["S20echo"] = {"sec_tb90": sec_tb90, "sec_ab": sec_ab, "unit": has_unit, "len": len(txt)}
            btn(pg, "关闭").click(); pg.wait_for_timeout(600)
    except Exception as e:
        ok(20, "步20 echo 考据腿", False, f"EXC {type(e).__name__}: {e}", "🚨")
        cleanup_overlays(pg)

    # ── R4 步29 终态 ──
    shot(pg, "g16b_resume_final")
    ok(29, "步29 全程零红字(pageerror/console.error/4xx5xx)",
       not errors and not console_errs and not bad_resp,
       f"errs={len(errors)} cmsg={len(console_errs)} http={len(bad_resp)}")
    b.close()

with open(f"{WORK}/G16B_RESUME_RESULT.json", "w", encoding="utf-8") as f:
    json.dump(RESULT, f, ensure_ascii=False, indent=1)
summary_extra()
print("== G16B_RESUME_RESULT ==", json.dumps(RESULT, ensure_ascii=False))
exit_code()
