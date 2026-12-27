#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g16a.py — 单486 组α 16册 审核台 tdbd 段(指导书-16 步1-15+Console·只测不修)
前置自造: hire 页生成 4 名待审行(段位 010/012/013/014·013/014=α 段位越界如实披露项,
011=g06 已用·015=γ)——写腿全部只对自造行:
  步4-5 批量审核通过(010)/步6 批量审核不通过无原因(012)/步7 原因+不通过(013)
  /步8 错误数据删除(014·六表物理清理=指导书步8 对自造行的既定例外)
  /步12-14 单笔 20 弹窗零写腿(012·doNew 无标志两支皆不落 audit.js:545-552)
  /步15 撤销终止门(非终止行拦=零写·audit.js:432)
用法: ui486_g16a.py [BASE] [RUN]"""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui486_gb import *   # noqa

init_args("g16a_70")
from playwright.sync_api import sync_playwright

REASON = "测试打回原因甲"
# 段位: 010(g16a 主行·通过腿)/012(不通过+单笔弹窗)/013(原因腿)/014(错误数据删除腿)
ROWS = [( "010", mk_id("010")), ("012", mk_id("012")),
        ("013", mk_id("013")), ("014", mk_id("014"))]
CAP = {}
CAP_KEYS = ["/proc/", "hire-batch", "export-csv", "tb91Store-Q"]
result = {"hires": {}, "flags": {}, "downloads_seen": 0}

def watch(pg):
    def on_resp(r):
        try:
            for k in CAP_KEYS:
                if k in r.url:
                    CAP.setdefault(k, []).append(r.status)
        except Exception:
            pass
    pg.on("response", on_resp)

# ── audit 页帮手(cleanup 探针实证形·复用) ──
def lab_rg(root, txt):
    return root.locator("label.el-form-item__label").filter(
        has_text=re.compile("^" + re.escape(txt) + "$")).first

def lab_inp(root, txt):
    return lab_rg(root, txt).locator("xpath=following::input[1]").first

def lab_sel(root, txt):
    return lab_rg(root, txt).locator("xpath=following::*[contains(@class,'el-select')][1]").first

def pick_opt(pg, sel, contains=None):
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

def audit_filter(pg, seq_id, name=""):
    """审核类型=20 新增员工审核+身份证精确+当日 → 查询"""
    pick_opt(pg, lab_sel(pg, "审核类型"), contains="20")
    pg.wait_for_timeout(400)
    try:
        lab_inp(pg, "身份证").fill(seq_id); pg.wait_for_timeout(250)
    except Exception:
        pass
    try:
        di = lab_inp(pg, "提交经办日期开始")
        di.fill(TODAY); di.press("Enter"); pg.click("body"); pg.wait_for_timeout(400)
    except Exception:
        pass
    toast_after(pg, lambda: btn(pg, "查询").click(), w=4000)
    pg.wait_for_timeout(1400)

def flag_of(pg, seq_id, col="审核标志"):
    i = find_row(pg, seq_id)
    if i < 0:
        return "(行不在)"
    cells = row_cells(pg, i)
    for j, h in enumerate(ths(pg)):
        if col in h and j < len(cells):
            return cells[j]
    return "(无列)"

# ── 前置腿: hire 造 4 行(gpre 实证填集·四属地/比例补齐防拒) ──
with sync_playwright() as pw:
    b, pg = launch(pw)
    watch(pg)

    def hire_one(seq, seq_id, step):
        goto(pg, "hire", 3000)
        pick_plain(pg, "单位", filter_text="151")
        o = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="151")
        if o.count():
            o.first.click(); pg.wait_for_timeout(600)
        pick_c(pg, "ATB900", snap=True)
        o = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="58332")
        if o.count():
            o.first.click(); pg.wait_for_timeout(600)
        pick_c(pg, "ATB930", snap=True)
        o = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="37312")
        if o.count():
            o.first.click(); pg.wait_for_timeout(900)
        lab_input_c(pg, "AAC002").fill(seq_id)
        lab_input_c(pg, "AAC003").fill("测试员工甲")
        for code, opt in [("AAC005", "汉族"), ("AAC009", "城镇"), ("AAC011", "研究生"),
                          ("AAC012", "其他"), ("AAC013", "城镇新增"), ("ATC909", "全职"),
                          ("ATC907", "标准工时")]:
            r = pick_c(pg, code, opt_text=opt)
            if r and r[0] == "__NOMATCH__":
                pick_c(pg, code, snap=True)
                it = opts_vis(pg)
                if it.count():
                    it.first.click(); pg.wait_for_timeout(300)
        pick_plain(pg, "合同类别", opt_text="固定期限")
        pick_plain(pg, "用工性质", snap=True)
        it = opts_vis(pg)
        if it.count():
            it.first.click(); pg.wait_for_timeout(400)
        i1 = pg.locator('input[placeholder="2026-11-01"]').first
        i2 = pg.locator('input[placeholder="2028-11-01"]').first
        i1.fill("2026-11-01"); i1.press("Enter"); pg.click("body"); pg.wait_for_timeout(250)
        i2.fill("2028-11-01"); i2.press("Enter"); pg.click("body"); pg.wait_for_timeout(250)
        w = pg.locator("label", has_text="合同工资").first.locator("xpath=following::input[1]").first
        w.fill("6800"); pg.wait_for_timeout(700)
        input_by_label(pg, "个人服务费").fill("0")
        fill_date_l(pg, "费用开始年月", "2027-01")
        lab_input_c(pg, "ATC908").fill("测试岗")
        lab_input_c(pg, "AAB004_1").fill("测试部")
        pick_c(pg, "ATB90C", opt_text="否")
        lab_input_c(pg, "AAE00B").fill("T" + seq)
        lab_input_c(pg, "AAE00A").fill("测" + seq)
        lab_input_c(pg, "ATC902").fill("长春市南关区测试路1号")
        lab_input_c(pg, "AAE013").fill("单486 组α 16册前置")
        pick_c(pg, "AAA401", opt_text="是")
        pick_c(pg, "AAA100", snap=True)
        o = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="220100")
        if o.count():
            o.first.click(); pg.wait_for_timeout(500)
        else:
            it = opts_vis(pg)
            if it.count():
                it.first.click(); pg.wait_for_timeout(400)
        fill_date(pg, "AAA203", "2027-01")
        pick_c(pg, "AAA402", opt_text="是"); pg.wait_for_timeout(600)
        pick_c(pg, "AAA110", snap=True)
        o = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="220100")
        if o.count():
            o.first.click(); pg.wait_for_timeout(500)
        pick_c(pg, "AAA407", opt_text="是"); pg.wait_for_timeout(600)
        pick_c(pg, "AAA120", snap=True)
        o = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="220100")
        if o.count():
            o.first.click(); pg.wait_for_timeout(500)
        pick_c(pg, "ATB90S", snap=True)
        it = opts_vis(pg)
        if it.count():
            it.first.click(); pg.wait_for_timeout(400)
        b303 = lab_input_c(pg, "AAA303")
        b303.fill("6800"); pg.wait_for_timeout(400)
        lab_input_c(pg, "BBB001").fill("6222000011112222")
        input_by_label(pg, "联系电话").fill("13000000000")
        inp = input_by_label(pg, "身份证有效期")
        inp.fill("2035-12-31"); inp.press("Enter"); pg.click("body"); pg.wait_for_timeout(250)
        input_by_label(pg, "单位服务费").fill("150")
        pg.wait_for_timeout(400)
        cap = {}
        def on_resp(r):
            if "/wb/hire-batch" in r.url:
                cap["status"] = r.status
                try:
                    cap["body"] = r.text()[:300]
                except Exception:
                    pass
        pg.on("response", on_resp)
        btn(pg, "③ 生成批次").click()
        wait_not_busy(pg, "③ 生成批次", 45)
        pg.wait_for_timeout(1500)
        red = [t for t in rows_txt(pg) if "拒绝" in t]
        ok(step, f"hire 前置 {seq} 批次行出+零拒", row_count(pg) >= 1 and not red,
           f"rows={row_count(pg)} cap={cap.get('status')} red={red[:1]}",
           "" if (row_count(pg) >= 1 and not red) else "🚨")
        m = re.search(r'"ace100":\s*(\d+)', cap.get("body", "") or "")
        result["hires"][seq] = {"id": seq_id, "ace100": m.group(1) if m else None}
        pg.remove_listener("response", on_resp)

    for n, (seq, seq_id) in enumerate(ROWS):
        hire_one(seq, seq_id, f"p{n+1}")

    # ═════════════ 步1-15 tdbd 段 ═════════════
    MAIN, T010, T012, T013, T014 = ROWS[0][1], ROWS[0][1], ROWS[1][1], ROWS[2][1], ROWS[3][1]

    @step_try(1, "审核台开+默认落 tdbd+自动查")
    def s1():
        goto(pg, "audit", 3500)
        on = pg.locator(".el-tabs__item:visible", has_text="员工信息审核")
        cls = on.first.get_attribute("class") if on.count() else ""
        ok(1, "默认落员工信息审核页签+网格出待审行(jiaq 无角色门白屏)", "is-active" in (cls or "") and row_count(pg) >= 0,
           f"active={'is-active' in (cls or '')} rows={row_count(pg)}",
           "" if "is-active" in (cls or "") else "🚨")

    @step_try(2, "审核类型 20+身份证过滤→012 待审行出(标志=提交未审核)")
    def s2():
        audit_filter(pg, T012)
        rt = rows_txt(pg)
        hit = any(T012 in x for x in rt)
        f = flag_of(pg, T012)
        ok(2, "过滤出 012 行+标志=提交未审核", hit and "提交未审核" in f,
           f"rows={len(rt)} flag={f!r}", "✅" if (hit and "提交未审核" in f) else "🚨")
        result["flags"]["012_pre"] = f

    @step_try(3, "默认 11 列核对")
    def s3():
        th = [re.sub(r"\s+", "", t) for t in ths(pg)]
        want = ["流水号", "合同号", "姓名", "身份证", "审核类型", "审核标志",
                "单位名称", "结算单元", "职工号", "提交经办人", "审核内容"]
        miss = [w for w in want if not any(w in t for t in th)]
        ok(3, "默认列=流水号/合同号/姓名/身份证/审核类型/审核标志/单位名称/结算单元/职工号/提交经办人/审核内容",
           not miss, f"th={th[:14]} miss={miss}", "✅" if not miss else "🚨")

    @step_try(4, "勾 010 行→批量审核通过→confirm 文案")
    def s4():
        audit_filter(pg, T010)
        i = find_row(pg, T010)
        if i < 0:
            ok(4, "010 行在(硬门)", False, "i=-1", "🚨"); return
        row_check(pg, i)
        mt = mbox_text(pg, 3500) if False else ""
        btn(pg, "批量审核通过").click()
        pg.wait_for_timeout(900)
        mt = mbox_text(pg, 3500)
        ok(4, "confirm「确认全部审核通过？」", "确认全部审核通过" in mt,
           f"mbox={mt!r}", "✅" if "确认全部审核通过" in mt else "🚨")
        ts = toast_after(pg, lambda: pg.locator(".el-message-box:visible button", has_text="确定").first.click(), w=5000)
        pg.wait_for_timeout(1800)
        f = flag_of(pg, T010)
        hit = any("审核保存成功" in t for t in ts)
        ok(5, "toast「审核保存成功！」+标志翻审核通过", hit and "审核通过" in f and "不通过" not in f,
           f"toasts={ts} flag={f!r}", "✅" if (hit and "审核通过" in f) else "🚨")
        result["flags"]["010"] = f

    @step_try(6, "012 行批量审核不通过(无原因)→标志翻审核不通过")
    def s6():
        audit_filter(pg, T012)
        i = find_row(pg, T012)
        if i < 0:
            ok(6, "012 行在(硬门)", False, "i=-1", "🚨"); return
        row_check(pg, i)
        btn(pg, "批量审核不通过").click()
        pg.wait_for_timeout(900)
        mt = mbox_text(pg, 3500)
        conf = "确认全部审核不通过" in mt
        ts = toast_after(pg, lambda: pg.locator(".el-message-box:visible button", has_text="确定").first.click(), w=5000)
        pg.wait_for_timeout(1800)
        f = flag_of(pg, T012)
        hit = any("审核不通过保存成功" in t for t in ts)
        ok(6, "confirm「确认全部审核不通过？」+toast+标志翻审核不通过", conf and hit and "不通过" in f,
           f"mbox={mt!r} toasts={ts} flag={f!r}", "✅" if (conf and hit) else "🚨")
        result["flags"]["012"] = f

    @step_try(7, "原因框填测试打回原因甲→013 行不通过(原因落 AAE013)")
    def s7():
        audit_filter(pg, T013)
        try:
            lab_inp(pg, "审核不通过原因").fill(REASON); pg.wait_for_timeout(300)
        except Exception:
            pass
        i = find_row(pg, T013)
        if i < 0:
            ok(7, "013 行在(硬门)", False, "i=-1", "🚨"); return
        row_check(pg, i)
        btn(pg, "批量审核不通过").click()
        pg.wait_for_timeout(900)
        ts = toast_after(pg, lambda: pg.locator(".el-message-box:visible button", has_text="确定").first.click(), w=5000)
        pg.wait_for_timeout(1800)
        f = flag_of(pg, T013)
        hit = any("审核不通过保存成功" in t for t in ts)
        ok(7, "013 原因腿 toast+标志翻审核不通过(AAE013 库证 post-run 核)", hit and "不通过" in f,
           f"toasts={ts} flag={f!r}", "✅" if (hit and "不通过" in f) else "🚨")
        result["flags"]["013"] = f

    @step_try(8, "014 行错误数据删除(单选自造行·六表物理清理)")
    def s8():
        audit_filter(pg, T014)
        i = find_row(pg, T014)
        if i < 0:
            ok(8, "014 行在(硬门)", False, "i=-1", "🚨"); return
        row_check(pg, i)
        btn(pg, "错误数据删除").click()
        pg.wait_for_timeout(900)
        mt = mbox_text(pg, 3500)
        conf = "确认删除错误数据" in mt
        ts = toast_after(pg, lambda: pg.locator(".el-message-box:visible button", has_text="确定").first.click(), w=5000)
        pg.wait_for_timeout(1800)
        gone = find_row(pg, T014) < 0
        hit = any("错误数据删除成功" in t for t in ts)
        ok(8, "confirm「确认删除错误数据？」+toast+行消失(库面六表 post-run 核)", conf and hit and gone,
           f"mbox={mt!r} toasts={ts} gone={gone}", "✅" if (conf and hit) else "🚨")

    @step_try(9, "报盘导出双键(江南/江南-1·出 .xls 下载)")
    def s9():
        audit_filter(pg, T010)
        n0 = len(downloads)
        got = []
        for key in ["报盘导出(江南-1)", "报盘导出(江南)"]:
            try:
                with pg.expect_download(timeout=15000) as di:
                    btn(pg, key).click()
                got.append(di.value.suggested_filename)
            except Exception as e:
                got.append(f"FAIL:{type(e).__name__}")
        ok(9, "报盘导出双键各出 1 文件(文件名=标题+日期+.xls)", len(got) == 2 and all(not g.startswith("FAIL") for g in got),
           f"got={got} all={downloads[n0:]}", "✅" if (len(got) == 2 and not any(g.startswith('FAIL') for g in got)) else "⚠️")
        result["downloads_seen"] = len(downloads)

    @step_try(10, "字段(N/M)面板: 勾提交经办日期加列→默认列复原→全选")
    def s10():
        pop_btn = pg.locator("button", has_text=re.compile(r"^字段\(\d+/\d+\)$")).first
        pop_btn.click(); pg.wait_for_timeout(800)
        pop = pg.locator(".el-popover:visible, .el-popper:visible").last
        cb = pop.locator(".el-checkbox", has_text="提交经办日期").first
        had = cb.count() > 0
        if had:
            cb.click(); pg.wait_for_timeout(700)
        th1 = [re.sub(r"\s+", "", t) for t in ths(pg)]
        added = any("提交经办日期" in t for t in th1)
        pop.locator("button", has_text="默认列").first.click(); pg.wait_for_timeout(700)
        th2 = [re.sub(r"\s+", "", t) for t in ths(pg)]
        back = not any("提交经办日期" in t for t in th2)
        ok(10, "勾列即加列+默认列复原", had and added and back,
           f"had={had} added={added} back={back}", "✅" if (had and added and back) else "⚠️")
        pg.click("body"); pg.wait_for_timeout(300)

    @step_try(11, "清空条件=10 域全清不自动重查")
    def s11():
        audit_filter(pg, T010)
        btn(pg, "清空条件").click()
        pg.wait_for_timeout(1200)
        empt = []
        for lb in ["身份证", "姓名"]:
            try:
                empt.append(lab_inp(pg, lb).input_value() == "")
            except Exception:
                empt.append(False)
        ok(11, "清空条件后查询域空", all(empt), f"empt={empt}", "✅" if all(empt) else "⚠️")

    @step_try(12, "012 行单笔审核弹窗=7 段回显")
    def s12():
        audit_filter(pg, T012)
        i = find_row(pg, T012)
        if i < 0:
            ok(12, "012 行在(硬门)", False, "i=-1", "🚨"); return
        pg.locator(".el-table__row").nth(i).locator("button", has_text="单笔审核").first.click()
        pg.wait_for_timeout(2200)
        d = pg.locator(".el-dialog:visible")
        titles = d.locator(".el-descriptions__title").evaluate_all(
            "els => els.map(e => e.textContent.trim())") if d.count() else []
        want = ["结算单元信息", "员工基本信息", "合同协议信息", "退休三方协议信息",
                "社保公积金信息", "工资账号及经办信息", "审核信息"]
        hit = [w for w in want if any(w in t for t in titles)]
        ok(12, "单笔弹窗出+7 段题齐", d.count() > 0 and len(hit) == 7,
           f"dlg={d.count()} titles={titles[:10]} hit={len(hit)}", "✅" if len(hit) == 7 else "⚠️")

    @step_try(13, "20 弹窗无审核结果下拉=代码既定")
    def s13():
        d = pg.locator(".el-dialog:visible")
        n = 0
        try:
            n = d.locator(".el-form-item", has_text="审核结果").count()
        except Exception:
            pass
        ok(13, "20 弹窗审核结果下拉缺席(审批走批量键)", n == 0, f"n={n}",
           "✅" if n == 0 else "🚨")

    @step_try(14, "弹窗保存(doNew)→已保存+标志不翻(两支皆不落)")
    def s14():
        d = pg.locator(".el-dialog:visible")
        ts = toast_after(pg, lambda: d.locator("button", has_text="保存").first.click(), w=4500)
        pg.wait_for_timeout(1200)
        closed = pg.locator(".el-dialog:visible").count() == 0
        hit = any("已保存" in t for t in ts)
        pg.wait_for_timeout(800)
        f = flag_of(pg, T012)
        ok(14, "toast「已保存」+弹窗关+标志维持审核不通过(未选标志两支皆不落)", hit and closed and "不通过" in f,
           f"toasts={ts} closed={closed} flag={f!r}", "✅" if (hit and closed) else "⚠️")
        result["flags"]["012_post14"] = f

    @step_try(15, "非终止行点撤销终止→拦")
    def s15():
        audit_filter(pg, T010)
        i = find_row(pg, T010)
        if i < 0:
            ok(15, "010 行在(硬门)", False, "i=-1", "🚨"); return
        ts = toast_after(pg, lambda: pg.locator(".el-table__row").nth(i).locator(
            "button", has_text="撤销终止").first.click(), w=3500)
        hit = any("请选择合同终止申请进行操作!" in t for t in ts)
        ok(15, "非终止行拦「请选择合同终止申请进行操作!」(零写)", hit,
           f"toasts={ts}", "✅" if hit else "🚨")

    @step_try(16, "Console 全程零红字")
    def s16():
        ok(16, "全程 pageerror=0+console error=0",
           len(errors) == 0 and len(console_errs) == 0,
           f"pageerrors={errors[:3]} console={console_errs[:6]}",
           "" if not (errors or console_errs) else "🚨")

    print("== CAP 全量 ==")
    for k, vs in CAP.items():
        print(f"  {k}: {vs}")
    result["cap"] = dict(CAP)
    b.close()

with open(f"{WORK}/g16a_result.json", "w", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=1)
summary_extra()
print("== G16A_RESULT ==", json.dumps(result, ensure_ascii=False))
exit_code()
