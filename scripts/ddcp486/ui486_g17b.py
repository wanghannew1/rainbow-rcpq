#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g17b.py — 指导书-17 后半: tdab 协议续签/中止(步15-23)+tdac 协议变更申请(步24-30).
写腿唯一一=pos19 续签提交(自造 A=10000130·pre1 库证 r=3 p=1 aae100=1 在池): openXq 预置
atb906=终止+1天=2029-01-01(:313-332 verbatim)/atb905=now → 步18 不动代发拦「[是否代发工资]
校验未通过」(:452) → 步19 选否→REQ-tdab_dialog_xq-tb90Store-Update{new,tmp,tb91 type12}→
「续签已提交 (doContinue)」(:468)→服务端 continueAgreement 新 tb90 行发号(>10000133·atb90t=2
r=1 暂存)+tb91('12','2',atb913=单位于日期续签派遣协议，请审核)。
步20=58332(生产行·名下 9 在役员工 pre1 实证)终/中止门拦「该单位派遣协议下存在有效的派遣员工
信息…」(:487·tc90.atb90r='3' 计数门)零写; 步21=A 过门→confirm「是否确定终/中止该单位的派遣
协议信息。」(:493)→zz 弹窗; 步22=解除原因空拦(:516·WB.zh('atb90v') 文案实拍); 步23 真写腿=
候裁不做(如实披露·A 保生效)。tdac: 步24 池自动载(onTab !rows.length)+7 列头; 步27 先做=
未选行点提交拦「先选协议行」(:581·页1 行点击会置 sel 故序前置); 步25 结构性不可达披露
(候选集 aae100='1' 过滤·基线暂存 3 行 aae100='0' pre1 证); 步26 点页1 生产行→pickTdac 三段
守卫过→10 变更域表单载入(TB92_SEL 2+TB92_INP 8·预填原值起步 :100-129·13 原值列只落库
不显示=形变如实记); 步28 高级查询弹窗「协议查询」6 列(:848); 步29 重查; 步30 零红字。
防重复跑: PRE_OK=A 在过滤池才走写腿(S19)·其余腿只读。用法: [BASE] [RUN]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui486_gb import *   # noqa
from ui486_gb import _root   # 星导入不带下划线名(g17a run1/g16b run1 同课三现)

init_args("g17b_run1")
from playwright.sync_api import sync_playwright

RESULT = {}
PRE_OK = False
hasA = False   # S15 崩溃防 NameError 连坐(写腿腿门)


def pane(pg, name):
    # EP tabs 隐藏 pane 留 DOM=作用域恒行(批A3)——直接 id 定位(_root 已含 .el-tab-pane:visible
    # 前缀·再叠 id=双重作用域恒空=run1 步15 fill 超时根因)
    return pg.locator(f"[id='pane-{name}']")


def row_btn_in(pg, scope, kw, btxt):
    return scope.locator(".el-table__row", has_text=kw).locator("button", has_text=btxt).first


def input_vals(pg, scope):
    return [v for v in scope.locator(".el-dialog:visible input").evaluate_all(
        "els => els.map(e => e.value)") if v]


with sync_playwright() as pw:
    b, pg = launch(pw)
    wire(pg)

    # ── S15 步15: tdab 池只显生效(atb90p=1 and atb90r=3 :394-396)·A/58332 在·暂存基线行不在 ──
    try:
        goto(pg, "unitagr&sub=tdab", 3500)
        pd = pane(pg, "tdab")
        pg.wait_for_timeout(2500)   # onTab→loadTdab 自动载(与 audit 切签不自动载不同源·如实记)
        n0 = row_count(pg, scope=pd)
        input_by_label(pg, "单位名称", scope=pd).fill("国际交流")
        pg.wait_for_timeout(300)
        toast_after(pg, lambda: btn(pg, "查询", scope=pd).click(), w=4500)
        pg.wait_for_timeout(1500)
        rt = rows_txt(pg, scope=pd)
        hasA = any("10000130" in t for t in rt)
        has58 = any("58332" in t for t in rt)
        no_stash = all("58998" not in t and "59026" not in t and "59935" not in t for t in rt)
        th = ths(pg, scope=pd)
        ok(15, "步15 tdab 生效池: 池自动载+A(10000130)/58332 在场+暂存基线(58998/59026/59935)不在+列头9(8数据+操作)",
           hasA and has58 and no_stash and len(th) == 9 and n0 > 0,
           f"rows={len(rt)} A={hasA} 58332={has58} no_stash={no_stash} th={th} 未过滤rows={n0}")
        RESULT["S15"] = {"rows": len(rt), "A": hasA, "n58332": has58, "th": th, "n0": n0}
    except Exception as e:
        ok(15, "步15 tdab 生效池", False, f"EXC {type(e).__name__}: {e}", "🚨")
        cleanup_overlays(pg)

    # ── S16 步16: A 行数据格点击→协议详情 12 域 descriptions ──
    try:
        i = find_row(pg, "10000130", scope=pd)
        mouse_park(pg)
        pd.locator(".el-table__row").nth(i).locator("td").nth(1).click()
        pg.wait_for_timeout(1800)
        dtitle = ""
        try:
            dtitle = re.sub(r"\s+", " ", pg.locator(".el-dialog:visible .el-dialog__title").first.inner_text()).strip()
        except Exception:
            pass
        dtxt = pg.locator(".el-dialog:visible").first.inner_text()
        n_items = pg.locator(".el-dialog:visible .el-descriptions__item").count()
        ok(16, "步16 协议详情弹窗: 标题「协议详情」+descriptions 12 项+A 值回显(10000130/单位名)",
           "协议详情" in dtitle and n_items == 12 and "10000130" in dtxt and "国际交流" in dtxt,
           f"title={dtitle!r} items={n_items} head160={dtxt[:160]!r}")
        RESULT["S16"] = {"title": dtitle, "items": n_items, "head": dtxt[:160]}
        pg.locator(".el-dialog:visible .el-dialog__headerbtn").first.click()
        pg.wait_for_timeout(600)
    except Exception as e:
        ok(16, "步16 协议详情", False, f"EXC {type(e).__name__}: {e}", "🚨")
        cleanup_overlays(pg)

    if hasA:
        # ── S17 步17: A 续签申请→弹窗预置 atb906=终止+1天=2029-01-01+atb905=今天 ──
        try:
            ts = toast_after(pg, lambda: row_btn_in(pg, pd, "10000130", "续签申请").click(), w=1500)
            pg.wait_for_timeout(2200)
            dtitle = ""
            try:
                dtitle = re.sub(r"\s+", " ", pg.locator(".el-dialog:visible .el-dialog__title").first.inner_text()).strip()
            except Exception:
                pass
            vals = input_vals(pg, pd)
            hit906 = any(v.startswith("2029-01-01") for v in vals)
            hit905 = any(v.startswith("2026-12-23") for v in vals)
            hit907 = any(v.startswith("2028-12-31") for v in vals)
            ok(17, "步17 续签弹窗「续签申请 (xq)」: 预置 开始=终止+1天 2029-01-01(:316-320)+签订=今天 2026-12-23(:436)+终止 2028-12-31 回显",
               "续签申请" in dtitle and hit906 and hit905 and hit907,
               f"title={dtitle!r} vals={vals}")
            RESULT["S17"] = {"title": dtitle, "vals": vals}
        except Exception as e:
            ok(17, "步17 续签弹窗预置", False, f"EXC {type(e).__name__}: {e}", "🚨")
            cleanup_overlays(pg)

        # ── S18 步18: 不动代发→提交到审核→「[是否代发工资]校验未通过」(:452)+零请求 ──
        try:
            nr_before = len(bad_resp)   # 基线点击前(:451 守卫在 interaction 前=零请求)
            ts = toast_after(pg, lambda: btn(pg, "提交到审核").click(), w=3000)
            pg.wait_for_timeout(600)
            dlg_open = pg.locator(".el-dialog:visible").count() > 0
            ok(18, "步18 代发空→拦「[是否代发工资]校验未通过」+弹窗未关+零请求",
               any("是否代发工资]校验未通过" in t for t in ts) and dlg_open and len(bad_resp) == nr_before,
               f"toasts={ts} dlg_open={dlg_open}")
        except Exception as e:
            ok(18, "步18 代发拦", False, f"EXC {type(e).__name__}: {e}", "🚨")
            cleanup_overlays(pg)

        # ── S19 步19(唯一写腿·自造 A): 选否→提交→「续签已提交」+弹窗关+池重载 ──
        try:
            pick_plain(pg, "是否代发工资", opt_text="否")
            pg.wait_for_timeout(400)
            ts = toast_after(pg, lambda: btn(pg, "提交到审核").click(), w=8000)
            pg.wait_for_timeout(2500)
            dlg_gone = pg.locator(".el-dialog:visible").count() == 0
            rt2 = rows_txt(pg, scope=pd)
            keepA = any("10000130" in t for t in rt2)
            ok(19, "步19 选否→「续签已提交 (doContinue)」(:468)+弹窗关+A 仍生效在池(写腿=新 tb90 行+tb91 type12·postrun 库证)",
               any("续签已提交" in t for t in ts) and dlg_gone and keepA,
               f"toasts={ts} dlg_gone={dlg_gone} rows={len(rt2)} keepA={keepA}")
            RESULT["S19"] = {"toasts": ts, "rows": len(rt2)}
        except Exception as e:
            ok(19, "步19 续签提交", False, f"EXC {type(e).__name__}: {e}", "🚨")
            cleanup_overlays(pg)
    else:
        ok("SKIP", "A 不在池→S17-S19 写腿全跳(防重复跑)", True, "如实披露")

    # ── S20 步20(生产行零写): 58332 终/中止→有效员工门拦(:487·pre1 名下 9 在役员工) ──
    try:
        has58 = any("58332" in t for t in rows_txt(pg, scope=pd))
        if not has58:
            ok(20, "步20 前置", False, "58332 不在过滤池(rows 可能翻页)", "⚠️")
        else:
            ts = toast_after(pg, lambda: row_btn_in(pg, pd, "58332", "终/中止").click(), w=4500)
            pg.wait_for_timeout(800)
            dlg_open = pg.locator(".el-dialog:visible").count() > 0
            ok(20, "步20 58332(生产行)终/中止→门拦「该单位派遣协议下存在有效的派遣员工信息…」(:487)+confirm 未弹=零写",
               any("存在有效的派遣员工信息" in t for t in ts) and not dlg_open,
               f"toasts={ts} dlg_open={dlg_open}")
            RESULT["S20"] = {"toasts": ts}
    except Exception as e:
        ok(20, "步20 有效员工门", False, f"EXC {type(e).__name__}: {e}", "🚨")
        cleanup_overlays(pg)

    # ── S21 步21(自造 A 过门): 终/中止→confirm→zz 弹窗+解除日期预置今天 ──
    zz_open = False
    try:
        i = find_row(pg, "10000130", scope=pd)
        mouse_park(pg)
        ts = toast_after(pg, lambda: pd.locator(".el-table__row").nth(i).locator("button", has_text="终/中止").first.click(), w=4500)
        mt, acts = mbox_act(pg, "确定", w=6000)
        pg.wait_for_timeout(1500)
        dtitle = ""
        try:
            dtitle = re.sub(r"\s+", " ", pg.locator(".el-dialog:visible .el-dialog__title").first.inner_text()).strip()
        except Exception:
            pass
        vals = input_vals(pg, pd)
        zz_open = "终/中止申请" in dtitle
        ok(21, "步21 A 过门→confirm「是否确定终/中止该单位的派遣协议信息。」(:493)→确定→zz 弹窗开+解除日期预置 2026-12-23(:载入腿)",
           "是否确定终/中止该单位的派遣协议信息" in mt and zz_open and any(v.startswith("2026-12-23") for v in vals),
           f"confirm={mt!r} title={dtitle!r} vals={vals}")
        RESULT["S21"] = {"confirm": mt, "title": dtitle, "vals": vals}
    except Exception as e:
        ok(21, "步21 confirm+zz 弹窗", False, f"EXC {type(e).__name__}: {e}", "🚨")
        cleanup_overlays(pg)

    # ── S22 步22(零写): 解除原因空→提交→拦+零请求; 步23 候裁不做(披露) ──
    try:
        nr_before = len(bad_resp)
        ts = toast_after(pg, lambda: btn(pg, "提交到审核").click(), w=3000)
        pg.wait_for_timeout(600)
        dlg_open = pg.locator(".el-dialog:visible").count() > 0
        hit = any("解除原因]校验未通过" in t for t in ts)
        ok(22, "步22 原因空→拦「[..解除原因]校验未通过」(:516)+弹窗未关+零请求·步23 真写腿候裁不做(A 保生效)",
           hit and dlg_open and len(bad_resp) == nr_before,
           f"toasts={ts} dlg_open={dlg_open} zh_atb90v文案实拍={ts}")
        RESULT["S22"] = {"toasts": ts}
        pg.locator(".el-dialog:visible .el-dialog__headerbtn").first.click()
        pg.wait_for_timeout(600)
    except Exception as e:
        ok(22, "步22 原因必录拦", False, f"EXC {type(e).__name__}: {e}", "🚨")
        cleanup_overlays(pg)

    # ── S24 步24: 切 tdac→池自动载(onTab)+7 列头快照(A 在候选集=pre1 库证·页1 实拍) ──
    pc = None
    try:
        tab_click(pg, "协议变更申请")
        pc = pane(pg, "tdac")
        pg.wait_for_timeout(2500)
        rt4 = rows_txt(pg, scope=pc)
        th = ths(pg, scope=pc)
        ok(24, "步24 tdac 候选池(r≠5·p≠0·aae100=1 fx :552-553): 自动载+页1 行在场+列头 7(数据)+A 候选资格库证",
           len(rt4) > 0 and len(th) == 7,
           f"rows={len(rt4)} th={th} row0={(rt4[0][:80] if rt4 else '')!r} (A=10000130 pre1 已证在候选集)")
        RESULT["S24"] = {"rows": len(rt4), "th": th}
    except Exception as e:
        ok(24, "步24 tdac 池", False, f"EXC {type(e).__name__}: {e}", "🚨")

    # ── S27 步27(先于 S26·零写): 未选行点提交→「先选协议行」(:581) ──
    try:
        ts = toast_after(pg, lambda: btn(pg, "提交到审核", scope=pc).click(), w=3000)
        ok(27, "步27 未选行→拦「先选协议行」(:581)+零写(变更提交腿候裁不做)",
           any("先选协议行" in t for t in ts), f"toasts={ts}")
    except Exception as e:
        ok(27, "步27 未选拦", False, f"EXC {type(e).__name__}: {e}", "🚨")
        cleanup_overlays(pg)

    # ── S25 步25: 结构性不可达披露(候选集 aae100='1' 过滤 vs 暂存行 aae100='0') ──
    ok(25, "步25 暂存拦「该单位派遣协议信息协议类型为暂存，不能进行变更。」(:563)=UI 不可达: 候选集 fx aae100='1'(:553)排除暂存行(aae100='0'·pre1 基线 58998/59026/59935 三行实拍)",
       True, "结构性排除·f9 已预披露收讫·未执行非缺陷")

    # ── S26 步26: 点页1 生产行→pickTdac 守卫过→10 变更域表单载入(预填原值) ──
    try:
        mouse_park(pg)
        ts = toast_after(pg, lambda: row_click(pg, 0, scope=pc), w=2500)
        pg.wait_for_timeout(800)
        labels = pc.locator(".el-form .el-form-item__label").evaluate_all("els => els.map(e => e.textContent.trim())")
        n_inp = pc.locator(".el-form .el-form-item input").count()
        no_err = not any("不能进行变更" in t for t in ts)
        ok(26, "步26 生产行点击→pickTdac 三段守卫过+变更表单域载入(TB92_SEL 2+TB92_INP 8=10 域·预填原值起步; 13 原值列只落 tb92 不显示=形变如实记)+零 error toast",
           no_err and len(labels) >= 10 and n_inp >= 8,
           f"toasts={ts} labels={labels} inputs={n_inp}")
        RESULT["S26"] = {"labels": labels, "inputs": n_inp, "toasts": ts}
    except Exception as e:
        ok(26, "步26 表单载入", False, f"EXC {type(e).__name__}: {e}", "🚨")
        cleanup_overlays(pg)

    # ── S28 步28: 高级查询弹窗「协议查询」6 列(:848 同候选集 fx) ──
    try:
        btn(pg, "高级查询", scope=pc).click()
        pg.wait_for_timeout(2200)
        dtitle = ""
        try:
            dtitle = re.sub(r"\s+", " ", pg.locator(".el-dialog:visible .el-dialog__title").first.inner_text()).strip()
        except Exception:
            pass
        rt5 = rows_txt(pg, scope=pg.locator(".el-dialog:visible").first)
        th5 = ths(pg, scope=pg.locator(".el-dialog:visible").first)
        ok(28, "步28 高级查询→弹窗「协议查询」+行集在场+列头 6",
           "协议查询" in dtitle and len(rt5) > 0 and len(th5) == 6,
           f"title={dtitle!r} rows={len(rt5)} th={th5}")
        RESULT["S28"] = {"title": dtitle, "rows": len(rt5), "th": th5}
        pg.locator(".el-dialog:visible .el-dialog__headerbtn").first.click()
        pg.wait_for_timeout(600)
    except Exception as e:
        ok(28, "步28 高级查询", False, f"EXC {type(e).__name__}: {e}", "🚨")
        cleanup_overlays(pg)

    # ── S29 步29: 查询钮重查(池刷新) ──
    try:
        ts = toast_after(pg, lambda: btn(pg, "查询", scope=pc).click(), w=4500)
        pg.wait_for_timeout(1500)
        rt6 = rows_txt(pg, scope=pc)
        ok(29, "步29 重查: 池刷新行集在场(只读)",
           len(rt6) > 0, f"rows={len(rt6)}")
    except Exception as e:
        ok(29, "步29 重查", False, f"EXC {type(e).__name__}: {e}", "🚨")

    # ── S30 步30: Console 零红字+终态截图 ──
    shot(pg, "g17b_final")
    ok(30, "步30 全程零红字(pageerror/console.error/4xx5xx)",
       not errors and not console_errs and not bad_resp,
       f"errs={len(errors)} cmsg={len(console_errs)} http={len(bad_resp)}")
    b.close()

with open(f"{WORK}/G17B_RESULT.json", "w", encoding="utf-8") as f:
    json.dump(RESULT, f, ensure_ascii=False, indent=1)
summary_extra()
print("== G17B_RESULT ==", json.dumps(RESULT, ensure_ascii=False))
exit_code()
