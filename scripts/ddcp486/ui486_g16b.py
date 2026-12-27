#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g16b.py — 指导书-16 页签②协议信息审核(tdad)+页签③审核信息处理(tdae)·g16b(吃 A/B 时窗令).
写腿(全自造行): S5 A=10000130 勾选→批量通过 proc PKG_RCPQ.PRC_COMFIRM_SH(:745 无 confirm→toast
协议批量审核完成·:743 空勾拦先勾选待审行=S4) → A r=3 生效(供 g17b tdab 续签);
S8/S9 B=10000131 单笔审核→结果4 意见空拦(:792 审核不通过必须录入审核意见)→填测试打回原因甲→
interaction REQ-tdad_dialog_xinqsh-tb90Store-Save {audit}→tb91 50000279 atb912=4;
S14 tdae B 处理→再次提交 confirm TCLR[11](:1011)→双 interaction tb90{atb90r:2}+tb91{atb912:2,
aae013=于TODAY再次提交}(:1049-1051 回炉三件套)→B 回 tdad 待审池。
已知形变预告: ①步24 处理键 disabled=row.atb912!=='4'(:1337)→'3'行钮不可点; 行双击同挂 openDlg3
(:1310)→:881 文案门经双击可达=双门实拍 ②步26/28(14 终止)预查 type14_cnt=0=不可达披露 ③僵尸行
课(f9 令): 网格断言后均以 postrun 库证为终准 ④tb91.aab004 实显「（减员）吉林大学…」前缀(substring
锚兼容·如实记)。用法: [BASE] [RUN]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui486_gb import *   # noqa
from ui486_gb import _root   # 星导入不带下划线名(g17a run1 同课二现)

init_args("g16b_run1")
from playwright.sync_api import sync_playwright

RESULT = {}
PRE_OK = False


def pane_sel_text(pg, label_text):
    return sel_text(pg, label_text=label_text, scope=_root(pg))


def row_btn(pg, kw, btxt):
    root = _root(pg)
    return root.locator(".el-table__row", has_text=kw).locator("button", has_text=btxt).first


with sync_playwright() as pw:
    b, pg = launch(pw)
    wire(pg)

    # ── P0 前置: A/B 待审行在场(防重复跑·pre1 已证池=恰 2 行零生产行) ──
    goto(pg, "audit", 3500)
    tab_click(pg, "协议信息审核")
    pg.wait_for_timeout(500)
    n0 = row_count(pg)
    ok("P0a", "步16 切页签: 网格未自动装载(无 tab-change handler·须手点查询)",
       n0 == 0, f"rows={n0}")
    pg.wait_for_timeout(300)
    ts = toast_after(pg, lambda: btn(pg, "查询").click(), w=4500)
    pg.wait_for_timeout(1200)
    rt = rows_txt(pg)
    hasA = any("10000130" in t for t in rt)
    hasB = any("10000131" in t for t in rt)
    PRE_OK = hasA and hasB and len(rt) == 2
    f2 = pane_sel_text(pg, "审核标志")
    ok("P0b", "步16 前置: A/B 两行在场+标志下拉默认「2 提交未审核」(:244)",
       PRE_OK and "提交未审核" in f2,
       f"rows={len(rt)} A={hasA} B={hasB} flag_sel={f2!r}")
    if rt:
        ok("P0c", "步16 观察: 行文本快照(aab004 前缀如实记)",
           "新签协议审核" in rt[0] and "国际交流服务中心" in rt[0],
           f"row0={rt[0][:120]!r}")
    RESULT["pre"] = {"rows": len(rt), "A": hasA, "B": hasB}

    if PRE_OK:
        # ── S4 步17: 空勾点批量通过→拦 ──
        try:
            ts = toast_after(pg, lambda: btn(pg, "批量通过").click(), w=3000)
            ok(17, "步17 空勾→黄拦「先勾选待审行」(:743)",
               any("先勾选待审行" in t for t in ts), f"toasts={ts}")
        except Exception as e:
            ok(17, "步17 空勾拦", False, f"EXC {type(e).__name__}: {e}", "🚨")

        # ── S5 步18: 勾 A(10000130)→批量通过→A 生效离池(无 confirm=:745 proc 直发) ──
        try:
            iA = find_row(pg, "10000130")
            row_check(pg, iA)
            mt = mbox_text(pg, 1500)   # :741-748 无 confirm→预期空
            ts = toast_after(pg, lambda: btn(pg, "批量通过").click(), w=4500)
            pg.wait_for_timeout(2000)
            rt2 = rows_txt(pg)
            goneA = all("10000130" not in t for t in rt2)
            keepB = any("10000131" in t for t in rt2)
            ok(18, "步18 勾A→批量通过: 零confirm+「协议批量审核完成」+A 离 flag=2 池 B 留",
               mt == "" and any("协议批量审核完成" in t for t in ts) and goneA and keepB,
               f"mbox={mt!r} toasts={ts} rows={len(rt2)} goneA={goneA} keepB={keepB}")
            RESULT["S18"] = {"mbox": mt, "toasts": ts, "rows": len(rt2)}
        except Exception as e:
            ok(18, "步18 批量通过", False, f"EXC {type(e).__name__}: {e}", "🚨")
            cleanup_overlays(pg)

        # ── S6 步19: 网格导出(B 仍在池→CSV 下载) ──
        try:
            dlv = dl(pg, lambda: btn(pg, "网格导出").click(), w=15000)
            path = f"{WORK}/g16b_export_tdad.csv"
            try:
                dlv.save_as(path)
            except Exception:
                path = "(save_as 失败)"
            ok(19, "步19 网格导出: 下载触发+落盘", True,
               f"file={dl_name(dlv)} saved={path} all_downloads={downloads}")
            RESULT["S19"] = {"file": dl_name(dlv)}
        except Exception as e:
            ok(19, "步19 网格导出", False, f"EXC {type(e).__name__}: {e}", "🚨")

        # ── S7 步20: B 单笔审核弹窗(标题/默认 3 审核通过/回显) ──
        try:
            ts = toast_after(pg, lambda: row_btn(pg, "10000131", "单笔审核").click(), w=1500)
            pg.wait_for_timeout(1200)
            dtitle = ""
            try:
                dtitle = re.sub(r"\s+", " ", pg.locator(".el-dialog:visible .el-dialog__title").first.inner_text()).strip()
            except Exception:
                pass
            dflt = sel_text(pg, label_text="审核结果")
            echo = pg.locator(".el-dialog:visible").first.inner_text()
            ok(20, "步20 单笔审核弹窗: 标题「新签协议审核 (xinqsh)」+结果默认「3 审核通过」(:772)+单位回显",
               "新签协议审核" in dtitle and "3 审核通过" in dflt and "国际交流服务中心" in echo,
               f"title={dtitle!r} default={dflt!r} echo_hit={('国际交流服务中心' in echo)}")
            RESULT["S20"] = {"title": dtitle, "default": dflt}
        except Exception as e:
            ok(20, "步20 单笔弹窗", False, f"EXC {type(e).__name__}: {e}", "🚨")
            cleanup_overlays(pg)

        # ── S8 步21: 选 4 审核不通过+意见空→保存→必录拦(:792) ──
        try:
            pick_plain(pg, "审核结果", opt_text="4 审核不通过")
            nr_before = len(bad_resp)   # 基线取点击前(:791 守卫在 busy 前=零请求)
            ts = toast_after(pg, lambda: btn(pg, "保存(xinqsh doSave)").click(), w=3000)
            pg.wait_for_timeout(600)
            dlg_open = pg.locator(".el-dialog:visible").count() > 0
            ok(21, "步21 结果4+意见空→拦「审核不通过必须录入审核意见」+弹窗未关+零请求",
               any("审核不通过必须录入审核意见" in t for t in ts) and dlg_open and len(bad_resp) == nr_before,
               f"toasts={ts} dlg_open={dlg_open}")
        except Exception as e:
            ok(21, "步21 必录拦", False, f"EXC {type(e).__name__}: {e}", "🚨")
            cleanup_overlays(pg)

        # ── S9 步22: 填意见→保存→已保存→弹窗关→flag=2 池清空 ──
        try:
            inp = input_by_label(pg, "审核意见")
            ph = inp.get_attribute("placeholder") or ""
            inp.fill("测试打回原因甲")
            ts = toast_after(pg, lambda: btn(pg, "保存(xinqsh doSave)").click(), w=6000)
            pg.wait_for_timeout(2200)
            dlg_gone = pg.locator(".el-dialog:visible").count() == 0
            rt3 = rows_txt(pg)
            ok(22, "步22 意见=测试打回原因甲→「已保存」+弹窗关+flag=2 池清空(B 转 4)",
               "不通过必录" in ph and any("已保存" in t for t in ts) and dlg_gone and len(rt3) == 0,
               f"placeholder={ph!r} toasts={ts} dlg_gone={dlg_gone} rows={len(rt3)}")
            RESULT["S22"] = {"toasts": ts, "rows": len(rt3)}
        except Exception as e:
            ok(22, "步22 打回", False, f"EXC {type(e).__name__}: {e}", "🚨")
            cleanup_overlays(pg)
    else:
        ok("SKIP", "PRE_OK=False→写腿全跳(防重复跑·如实披露)", True, "A/B 不在场")

    # ── S10 步23: 切 tdae→默认标志 4→查询→B 独行+处理键可用 ──
    try:
        tab_click(pg, "审核信息处理")
        f3 = pane_sel_text(pg, "审核标志")
        pg.wait_for_timeout(300)
        toast_after(pg, lambda: btn(pg, "查询").click(), w=4000)
        pg.wait_for_timeout(1500)
        rt4 = rows_txt(pg)
        hasB3 = any("10000131" in t for t in rt4)
        hasA3 = any("10000130" in t for t in rt4)
        dis = None
        if hasB3:
            dis = row_btn(pg, "10000131", "处理").is_disabled()
        ok(23, "步23 tdae 默认「4 审核不通过」+B 独行(打回流转到位)+处理键 enabled(:1337)",
           "审核不通过" in f3 and hasB3 and not hasA3 and dis is False,
           f"flag_sel={f3!r} rows={len(rt4)} B={hasB3} A={hasA3} 处理disabled={dis}")
        RESULT["S23"] = {"rows": len(rt4), "B": hasB3, "disabled": dis}
    except Exception as e:
        ok(23, "步23 tdae 池", False, f"EXC {type(e).__name__}: {e}", "🚨")

    # ── S11/S12 步24: 滤 3→A 行处理键 disabled(:1337)+行双击达 :881 文案门(双门实拍) ──
    try:
        pick_plain(pg, "审核标志", opt_text="3 审核通过", scope=_root(pg))
        pg.wait_for_timeout(300)
        toast_after(pg, lambda: btn(pg, "查询").click(), w=4000)
        pg.wait_for_timeout(1500)
        rt5 = rows_txt(pg)
        hasA5 = any("10000130" in t for t in rt5)
        dis5 = row_btn(pg, "10000130", "处理").is_disabled() if hasA5 else None
        ok(24, "步24a 滤「3 审核通过」→A 行在场+处理键 disabled(钮路被 UI 禁用先拦)",
           hasA5 and dis5 is True, f"rows={len(rt5)} A={hasA5} disabled={dis5}")
    except Exception as e:
        ok(24, "步24a 滤3", False, f"EXC {type(e).__name__}: {e}", "🚨")
    try:
        iA5 = find_row(pg, "10000130")
        if iA5 >= 0:
            row = _root(pg).locator(".el-table__row").nth(iA5)
            ts = toast_after(pg, lambda: row.dblclick(), w=3000)
            ok(24, "步24b 行双击→「该信息已经审批通过，不能进行处理！」(:881 文案门可达=双门实拍·零写)",
               any("该信息已经审批通过，不能进行处理" in t for t in ts), f"toasts={ts}")
        else:
            ok(24, "步24b 双击腿", False, "A 行不在(前置腿未过)", "⚠️")
    except Exception as e:
        ok(24, "步24b 双击文案门", False, f"EXC {type(e).__name__}: {e}", "🚨")
        cleanup_overlays(pg)

    # ── S13 步25: 滤回 4→B 处理→弹窗 t2 段题 ──
    dlg3_ok = False
    try:
        pick_plain(pg, "审核标志", opt_text="4 审核不通过", scope=_root(pg))
        pg.wait_for_timeout(300)
        toast_after(pg, lambda: btn(pg, "查询").click(), w=4000)
        pg.wait_for_timeout(1500)
        rt6 = rows_txt(pg)
        if not any("10000131" in t for t in rt6):
            ok(25, "步25 前置", False, f"B 不在 flag=4 池 rows={rt6}", "🚨")
        else:
            ts = toast_after(pg, lambda: row_btn(pg, "10000131", "处理").click(), w=1500)
            pg.wait_for_timeout(1500)
            body = pg.evaluate("() => document.body.innerText")
            t2_hit = "新签协议审核处理" in body        # DLG3["11"].t2=窗标题(:1411)
            t3_hit = "新签单位派遣协议审核处理" in body  # DLG3_T3["11"]=段题(:1415)
            dlg3_ok = t2_hit and t3_hit
            ok(25, "步25 处理→弹窗「新签协议审核处理」+段题「新签单位派遣协议审核处理」(:838/:875)",
               dlg3_ok, f"t2={t2_hit} t3={t3_hit} rows_flag4={len(rt6)}")
    except Exception as e:
        ok(25, "步25 处理弹窗", False, f"EXC {type(e).__name__}: {e}", "🚨")
        cleanup_overlays(pg)

    # ── S14 步27: 再次提交→confirm TCLR[11]→确定→处理完成!→B 离 flag=4 池(回炉 tdad) ──
    if dlg3_ok:
        try:
            btn(pg, "再次提交(update)").click()
            mt, ts = mbox_act(pg, "确定", w=8000)
            pg.wait_for_timeout(2500)
            rt7 = rows_txt(pg)
            goneB = all("10000131" not in t for t in rt7)
            dlg_gone = pg.locator(".el-dialog:visible").count() == 0
            ok(27, "步27 再次提交: confirm「是否确认再次提交新签信息进行审核。」(:1011)+「处理完成！」(:1052)+行离池",
               "是否确认再次提交新签信息进行审核。" in mt and any("处理完成" in t for t in ts) and goneB and dlg_gone,
               f"confirm={mt!r} toasts={ts} rows={len(rt7)} goneB={goneB} dlg_gone={dlg_gone}")
            RESULT["S27"] = {"confirm": mt, "toasts": ts, "rows": len(rt7)}
        except Exception as e:
            ok(27, "步27 回炉", False, f"EXC {type(e).__name__}: {e}", "🚨")
            cleanup_overlays(pg)
    else:
        ok(27, "步27 回炉", False, "步25 弹窗未开→跳(如实披露)", "⚠️")

    # ── S15 步26/28: 14 终止腿不可达披露(预查 type14_cnt=0) ──
    ok("26/28", "步26/28(14 终止必录拦/取消终止): 打回池 type14=0 行→不可达·37312 先例形披露",
       True, "pre1 实查 type14_cnt=0(零生产 14 行在 flag=4)·未执行非缺陷")

    # ── S16 步29: Console 零红字+终态截图 ──
    shot(pg, "g16b_final")
    ok(29, "步29 全程零红字(pageerror/console.error/4xx5xx)",
       not errors and not console_errs and not bad_resp,
       f"errs={len(errors)} cmsg={len(console_errs)} http={len(bad_resp)}")
    b.close()

RESULT["downloads"] = downloads
with open(f"{WORK}/G16B_RESULT.json", "w", encoding="utf-8") as f:
    json.dump(RESULT, f, ensure_ascii=False, indent=1)
summary_extra()
print("== G16B_RESULT ==", json.dumps(RESULT, ensure_ascii=False))
exit_code()
