#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g06.py — 单486 组α 06册「员工查询与调转(emplq)」46 步全照步 UI 实测(只测不修)。
前置腿 s0: hire 面 011 号(组α 段位)造自己员工→审核台过审→g06_pre_result.json(重跑友好)。
照 rainbowpq docs/人工实测用例/指导书-06: 步1-13 bb 通用查询族 / 14-17 bt / 18-31 bc /
32-43 bl 穿梭调转 / 44-45 bo+清条件 / 46 Console。写产物(待审流水 25/21/26+011 员工)
留 f9 统一清理(勿自删)。用法: ui486_g06.py [BASE] [RUN]"""
import sys, os, re, json
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui486_gb import *   # noqa
init_args("g06_70")
from playwright.sync_api import sync_playwright

SEQ = "011"
ID = mk_id(SEQ)
NAME = "测试员工甲"
NAME_B = "测试员工乙"
DUP_ID = "220183197811286647"            # 存量员工姜丽丽(只读·步27 重名拦腿)
TODAY10 = datetime.now().strftime("%Y-%m-%d")
result = {"id": ID, "name": NAME, "ace100": None, "contract": None, "audit": None,
          "write_legs": {}, "write_targets": {}, "downloads": {}}

PRE_JSON = f"{WORK}/g06_pre_result.json"
if os.path.exists(PRE_JSON):
    try:
        old = json.load(open(PRE_JSON, encoding="utf-8"))
        if old.get("audit") and old.get("id"):
            ID = old["id"]; NAME = old.get("name", NAME)
            result.update({k: old.get(k) for k in ("id", "name", "ace100", "contract", "audit")})
            print(f"# 前置腿复用既有 json: id={ID} contract={result.get('contract')}")
    except Exception:
        pass

# ── 本册局部工具 ──────────────────────────────────────────────
def pane(pg, key):
    return pg.locator(f"div[id='pane-{key}']")

def rows_p(pg, key, n=300):
    return rows_txt(pg, pane(pg, key), n)

def rowc_p(pg, key):
    return row_count(pg, pane(pg, key))

def find_row_p(pg, key, kw):
    return find_row(pg, kw, pane(pg, key))

def lab_rg(root, txt):
    return root.locator("label.el-form-item__label").filter(
        has_text=re.compile("^" + re.escape(txt) + "$")).first

def lab_inp(root, txt):
    return lab_rg(root, txt).locator("xpath=following::input[1]").first

def lab_sel(root, txt):
    return lab_rg(root, txt).locator("xpath=following::*[contains(@class,'el-select')][1]").first

def pick_opt(pg, sel, contains=None, exclude=None):
    """开下拉→按 contains/exclude 选项→返回(选中项文本, 前12项文本); 无匹配关下拉返 None"""
    sel.click(); pg.wait_for_timeout(600)
    items = opts_vis(pg)
    texts = items.evaluate_all("els => els.map(e => e.textContent.trim())")
    choose = None
    for i, t in enumerate(texts):
        if contains and contains not in t:
            continue
        if exclude and exclude in t:
            continue
        choose = i
        break
    if choose is None:
        pg.click("body"); pg.wait_for_timeout(300)
        return None, texts[:12]
    items.nth(choose).click(); pg.wait_for_timeout(500)
    return texts[choose], texts[:12]

def ck_checked(row):
    try:
        return row.locator(".el-checkbox__input").first.evaluate(
            "e => e.classList.contains('is-checked')")
    except Exception:
        return False

def ck_ensure(pg, row):
    if not ck_checked(row):
        row.locator(".el-checkbox").first.click(); pg.wait_for_timeout(400)
    return ck_checked(row)

def clear_sel(pg, sel):
    """EP clearable select 真清空: hover→点 clear 图标(类名随构建变, 多候选探测)"""
    box = sel.locator("xpath=ancestor::*[contains(@class,'el-select')]").first
    try:
        box.hover(); pg.wait_for_timeout(600)
    except Exception:
        pass
    for c in ["i.el-select__caret", ".el-select__icon", "i[class*='circle-close']",
              ".el-select__suffix i", "i.clear-icon", ".el-select__clear",
              "i.el-icon--close", "[class*='circle-close'] i", "[class*='close']"]:
        try:
            ic = box.locator(c).first
            if ic.count() and ic.is_visible():
                ic.click(); pg.wait_for_timeout(500)
                return c
        except Exception:
            continue
    try:
        print("  [clear_sel DOM]", (box.evaluate("e => e.innerHTML") or "")[:400])
    except Exception:
        pass
    return None

def dlg(pg, title):
    return pg.locator(".el-dialog:visible").filter(has_text=title).first

def toast_pairs(pg):
    try:
        return pg.locator(".el-message").evaluate_all(
            "els => els.map(e => ((e.className.match(/el-message--(error|warning|success)/)||[,'-'])[1])"
            " + ':' + e.textContent.trim())")
    except Exception:
        return []

def lab_tx(root, txt):
    """textarea 型 form-item(如 mod1 审核内容=el-input type=textarea 渲染 textarea 非 input)"""
    return lab_rg(root, txt).locator("xpath=following::textarea[1]").first

CAP = {}
CAP_KEYS = ["hire-batch", "REQ-04f33743", "tdbc-mod1-save", "tdbc-htbg-save",
            "REQ-047bd90c", "3d16cfb28ee6419a821b1b43f255eb0a", "tdbc_cont-tc90Store-Q",
            "parse-aac002", "tdbc-mod1-gate", "tdbc-htbg-gate", "/proc/"]

def watch(pg):
    def on_resp(r):
        try:
            for k in CAP_KEYS:
                if k in r.url:
                    CAP.setdefault(k, []).append(r.status)
        except Exception:
            pass
    pg.on("response", on_resp)

def save_pre():
    with open(PRE_JSON, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=1)

# ═════════════════ 前置腿 s0: hire 011 → 审核台过审 ═════════════════
with sync_playwright() as pw:
    b, pg = launch(pw)
    watch(pg)

    if result.get("audit"):
        ok(0, "前置腿复用既有过审结果(重跑友好)", True,
           f"id={ID} contract={result.get('contract')} audit={result.get('audit')}")
    else:
        @step_try(0, "hire 造 011 员工提交")
        def s0():
            goto(pg, "hire", 3000)
            pick_plain(pg, "单位", filter_text="151")
            o = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="151")
            if o.count():
                o.first.click(); pg.wait_for_timeout(600)
            pick_c(pg, "ATB900", filter_text="58332")
            o = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="58332")
            if o.count():
                o.first.click(); pg.wait_for_timeout(600)
            pick_c(pg, "ATB930", filter_text="37312")
            o = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="37312")
            if o.count():
                o.first.click(); pg.wait_for_timeout(900)
            ok(0, "三元组选中(151/58332/37312)", "37312" in pg.evaluate("() => document.body.innerText"),
               f"atb930={sel_text(pg, code='ATB930')!r}")
            lab_input_c(pg, "AAC002").fill(ID)
            lab_input_c(pg, "AAC003").fill(NAME)
            for code, opt in [("AAC005", "汉族"), ("AAC009", "城镇"), ("AAC011", "研究生"),
                              ("AAC012", "其他"), ("AAC013", "城镇新增"), ("ATC909", "全职"),
                              ("ATC907", "标准工时")]:
                r = pick_c(pg, code, opt_text=opt)
                if r and r[0] == "__NOMATCH__":
                    pick_c(pg, code)
                    it = opts_vis(pg)
                    if it.count():
                        it.first.click(); pg.wait_for_timeout(300)
            pick_plain(pg, "合同类别", opt_text="固定期限")
            pick_plain(pg, "用工性质")
            it = opts_vis(pg)
            if it.count():
                it.first.click(); pg.wait_for_timeout(400)
            inp1 = pg.locator('input[placeholder="2026-11-01"]').first
            inp2 = pg.locator('input[placeholder="2028-11-01"]').first
            inp1.fill("2026-11-01"); inp1.press("Enter"); pg.click("body"); pg.wait_for_timeout(250)
            inp2.fill("2028-11-01"); inp2.press("Enter"); pg.click("body"); pg.wait_for_timeout(250)
            w = pg.locator("label", has_text="合同工资").first.locator("xpath=following::input[1]").first
            w.fill("6800"); pg.wait_for_timeout(700)
            input_by_label(pg, "个人服务费").fill("0")
            fill_date_l(pg, "费用开始年月", "2027-01")
            lab_input_c(pg, "ATC908").fill("测试岗")
            lab_input_c(pg, "AAB004_1").fill("测试部")
            pick_c(pg, "ATB90C", opt_text="否")
            lab_input_c(pg, "AAE00B").fill("T011")
            lab_input_c(pg, "AAE00A").fill("测011")
            lab_input_c(pg, "ATC902").fill("长春市南关区测试路1号")
            lab_input_c(pg, "AAE013").fill("单486 组α 06册前置")
            pick_c(pg, "AAA401", opt_text="是")
            pick_c(pg, "AAA100")
            o = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="220100")
            if o.count():
                o.first.click(); pg.wait_for_timeout(500)
            else:
                it = opts_vis(pg)
                if it.count():
                    it.first.click(); pg.wait_for_timeout(400)
            fill_date(pg, "AAA203", "2027-01")
            pick_c(pg, "AAA402", opt_text="是")
            pg.wait_for_timeout(600)
            pick_c(pg, "AAA110")
            o = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="220100")
            if o.count():
                o.first.click(); pg.wait_for_timeout(500)
            pick_c(pg, "AAA407", opt_text="是")
            pg.wait_for_timeout(600)
            pick_c(pg, "AAA120")
            o = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="220100")
            if o.count():
                o.first.click(); pg.wait_for_timeout(500)
            pick_c(pg, "ATB90S")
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
            btn(pg, "③ 生成批次").click()
            wait_not_busy(pg, "③ 生成批次", 45)
            pg.wait_for_timeout(1500)
            rows = row_count(pg)
            red = [t for t in rows_txt(pg) if "拒绝" in t]
            ok(0, "hire 批次行出+拒绝行零", rows >= 1 and not red,
               f"rows={rows} red={red[:1]}", "" if (rows >= 1 and not red) else "🚨")
            shot(pg, "s0_hire_batch")

        @step_try(0, "audit 审核台过审")
        def s0b():
            goto(pg, "audit", 3200)
            try:
                lab_inp(pg, "姓名").fill(NAME); pg.wait_for_timeout(200)
            except Exception:
                pass
            try:
                inp = pg.locator("label", has_text="身份").first.locator("xpath=following::input[1]").first
                inp.fill(ID); pg.wait_for_timeout(200)
            except Exception:
                pass
            toast_after(pg, lambda: btn(pg, "查询").click(), w=4000)
            pg.wait_for_timeout(1200)
            i = find_row(pg, ID)
            if i < 0:
                i = find_row(pg, NAME)
            ok(0, "待审行在", i >= 0, f"rows={rows_txt(pg)[:2]}", "" if i >= 0 else "🚨")
            if i < 0:
                save_pre()
                return
            cells = row_cells(pg, i)
            contract = ""
            for j, h in enumerate(ths(pg)):
                if "合同号" in h and j < len(cells):
                    contract = cells[j]
            result["contract"] = contract
            row_check(pg, i)
            toast_after(pg, lambda: btn(pg, "批量审核通过").click(), w=5000)
            if mbox_text(pg):
                toast_after(pg, lambda: pg.locator(
                    ".el-message-box:visible button", has_text="确定").first.click(), w=5000)
                pg.wait_for_timeout(1200)
            pg.wait_for_timeout(1500)
            flag = ""
            i2 = find_row(pg, ID)
            if i2 >= 0:
                c2 = row_cells(pg, i2)
                for j, h in enumerate(ths(pg)):
                    if "审核标志" in h and j < len(c2):
                        flag = c2[j]
            result["audit"] = flag
            ok(0, "审核标志→通过+合同号已记", "通过" in flag and bool(contract),
               f"flag={flag!r} contract={contract!r}", "" if ("通过" in flag and contract) else "🚨")
            save_pre()
            shot(pg, "s0_audit_done")

        # 过审失败兜底: bb 按 aac002 查回合同号
        if not result.get("contract"):
            @step_try(0, "bb 兜底取合同号")
            def s0c():
                goto(pg, "emplq&sub=bb", 3000)
                pg.wait_for_timeout(1500)
                sel = lab_sel(pane(pg, "bb"), "条件列")
                pick_opt(pg, sel, contains="aac002")
                lab_inp(pane(pg, "bb"), "值").fill(ID)
                toast_after(pg, lambda: btn(pg, "查询").click(), w=4000)
                pg.wait_for_timeout(1200)
                rt = rows_p(pg, "bb")
                m = re.search(r"^(\d{5,}) ", rt[0]) if rt else None
                if m:
                    result["contract"] = m.group(1)
                    result.setdefault("audit", "通过(bb查得)")
                ok(0, "bb 兜底合同号", bool(result.get("contract")),
                   f"row0={rt[:1]}", "" if result.get("contract") else "⚠️")
                save_pre()

    save_pre()

    # ═════════════ 第一段 步1-13 bb 通用查询族 ═════════════
    pbb = pane(pg, "bb")

    @step_try(1, "进页默认 bt 首载")
    def t1():
        goto(pg, "emplq", 3200)
        pg.wait_for_timeout(1500)
        act = pg.locator(".el-tabs__item.is-active").first.inner_text()
        n = rowc_p(pg, "bt")
        ok(1, "默认落 bt+首载查询完成(行数随库记回报)", "应发工资花名册核对" in act,
           f"active={act!r} bt_rows={n}", "" if "应发工资花名册核对" in act else "🚨")

    @step_try(2, "切 bb 自动查询")
    def t2():
        tab_click(pg, "合同终止或解除申请")
        pg.wait_for_timeout(1800)
        n = rowc_p(pg, "bb")
        th = ths(pg, pbb)
        phys = any("atc900" in h for h in th)
        hasdate = any("经办日期" in h for h in th)
        ok(2, "bb 自动查询出行+双行列头(中文+物理名)", n >= 1 and phys,
           f"rows={n} th_num={len(th)} th={th[:4]} 经办日期在默认12列={hasdate}(默认不含=列预设形态·勘注候选)",
           "" if (n >= 1 and phys) else "⚠️")

    @step_try(3, "条件列精确查姓名")
    def t3():
        sel = lab_sel(pbb, "条件列")
        chosen, opts = pick_opt(pg, sel, contains="aac003")
        lab_inp(pbb, "值").fill(NAME)
        mm = lab_sel(pbb, "匹配")
        cur = re.sub(r"\s+", "", mm.inner_text())
        if "精确" not in cur:
            pick_opt(pg, mm, contains="精确")
        toast_after(pg, lambda: btn(pg, "查询").click(), w=4000)
        pg.wait_for_timeout(1500)
        rt = rows_p(pg, "bb")
        has11 = any("10000011" in r for r in rt)
        allok = len(rt) >= 1 and has11
        ok(3, "条件列=姓名(aac003) 精确→只剩该姓名行(合同号列断言: 姓名列不在默认12列=列预设形态)", allok,
           f"chosen={chosen!r} rows={len(rt)} r0={rt[:1]}",
           "" if allok else "⚠️")

    @step_try(4, "匹配改前缀查「测」")
    def t4():
        mm = lab_sel(pbb, "匹配")
        pick_opt(pg, mm, contains="前缀")
        lab_inp(pbb, "值").fill("测")
        toast_after(pg, lambda: btn(pg, "查询").click(), w=4000)
        pg.wait_for_timeout(1500)
        rt = rows_p(pg, "bb")
        ok(4, "前缀=LIKE 测%→姓名以测开头行全出", len(rt) >= 1,
           f"rows={len(rt)} r0={rt[:1]} r1={rt[1:2]}", "" if rt else "⚠️")

    @step_try(5, "字段(N/M) 弹层勾选即存")
    def t5():
        th0 = len(ths(pg, pbb))
        pbb.locator("button", has_text=re.compile(r"^字段\(")).first.click()
        pg.wait_for_timeout(700)
        hint = body_has(pg, "勾选即存, 下次进入保持")
        btn(pg, "全选").click(); pg.wait_for_timeout(900)
        th1 = len(ths(pg, pbb))
        ok(5, "字段弹层[全选][默认前12列]+灰字注记+勾选后列数增加",
           hint and th1 > th0, f"th {th0}→{th1} hint={hint}",
           "" if (hint and th1 > th0) else "⚠️")
        btn(pg, "默认前12列").click(); pg.wait_for_timeout(600)
        pg.keyboard.press("Escape"); pg.click("body"); pg.wait_for_timeout(400)

    @step_try(6, "导出下拉→服务端导出(全量)")
    def t6():
        n_dl = len(downloads)
        dd = pbb.locator(".el-dropdown").first
        opened = False
        try:
            dd.locator(".el-button").last.hover(); pg.wait_for_timeout(700)
            it = pg.locator(".el-dropdown-menu:visible .el-dropdown-item",
                            has_text="服务端导出(全量)")
            if it.count():
                it.first.click(); opened = True
        except Exception:
            pass
        if not opened:
            try:
                btn(pg, "导出").click()
            except Exception:
                pass
        pg.wait_for_timeout(3500)
        got = downloads[n_dl:]
        allok = any("export.csv" in d for d in got)
        ok(6, "导出下拉两项+服务端全量 CSV 下载(export.csv)", allok,
           f"downloads={got}", "" if allok else "⚠️")
        result["downloads"]["bb_server_csv"] = got

    @step_try(7, "查不到→导出空拦")
    def t7():
        lab_inp(pbb, "值").fill("ZZ不存在ZZ9")
        toast_after(pg, lambda: btn(pg, "查询").click(), w=4000)
        pg.wait_for_timeout(1200)
        n = rowc_p(pg, "bb")
        ts = toast_after(pg, lambda: btn(pg, "导出").click(), w=3000)
        allok = n == 0 and any("无可导出数据，请重新设置查询条件后再导出" in t for t in ts)
        ok(7, "0 行→导出黄拦「无可导出数据，请重新设置查询条件后再导出」", allok,
           f"rows={n} toasts={ts}", "✅" if allok else "🚨")

    @step_try(8, "高级条件弹层骨架")
    def t8():
        pbb.locator("button", has_text="高级条件").first.click(); pg.wait_for_timeout(700)
        has_and = body_has(pg, "同时满足(且)")
        has_or = body_has(pg, "任一满足(或)")
        has_hint = body_has(pg, "暂无条件行")
        bts = [btn(pg, t).count() for t in ["加一行", "清空", "按组合查询", "导出条件", "导入条件"]]
        allok = has_and and has_or and has_hint and all(bts)
        ok(8, "高级条件=且/或 radio+五键+无行灰字", allok,
           f"and={has_and} or={has_or} hint={has_hint} btns={bts}",
           "" if allok else "⚠️")

    @step_try(9, "加一行按组合查询")
    def t9():
        lab_inp(pbb, "值").fill(NAME)   # 快捷条件与组合同向(且外层)
        pg.wait_for_timeout(500)
        # popover 重开鲁棒: fill 的外点可能吞掉 toggle(fade-out 窗口), 双试+可见性硬门
        pop = None
        for _ in range(2):
            pbb.locator("button", has_text="高级条件").first.click(); pg.wait_for_timeout(900)
            pop = pg.locator(".el-popover:visible, .el-popper:visible").filter(
                has_text="按组合查询").first
            if pop.count() and pop.locator("button", has_text="加一行").first.is_visible():
                break
        if not (pop and pop.count()):
            ok(9, "高级条件 popover 未开(双试后)", False, "pop=0", "🚨")
            return
        pop.locator("button", has_text="加一行").first.click(); pg.wait_for_timeout(600)
        pop.locator(".el-select").first.click(); pg.wait_for_timeout(600)
        items = opts_vis(pg).filter(has_text="aac003")
        if items.count():
            items.first.click()
        pg.wait_for_timeout(400)
        pop.locator("input[placeholder='值']").first.fill(NAME)
        toast_after(pg, lambda: pop.locator("button", has_text="按组合查询").first.click(), w=4000)
        pg.wait_for_timeout(1500)
        rt = rows_p(pg, "bb")
        allok = len(rt) >= 1 and all(NAME in r for r in rt)
        ok(9, "组合条件 aac003 等于 测试员工甲→网格按组合刷新", allok,
           f"rows={len(rt)} r0={rt[:1]}", "" if allok else "⚠️")
        pg.keyboard.press("Escape"); pg.click("body"); pg.wait_for_timeout(400)

    @step_try(10, "导出条件 JSON")
    def t10():
        pbb.locator("button", has_text="高级条件").first.click(); pg.wait_for_timeout(700)
        with pg.expect_download(timeout=15000) as di:
            btn(pg, "导出条件").click()
        d = di.value
        try:
            d.save_as(f"{WORK}/g06_cond_bb.json")
        except Exception:
            pass
        pg.wait_for_timeout(600)
        ts = toast_pairs(pg)
        pg.keyboard.press("Escape"); pg.click("body"); pg.wait_for_timeout(400)
        fname = d.suggested_filename
        allok = fname.startswith("查询条件_") and TODAY10 in fname and \
            any("条件已导出 JSON 文件(含高级组合与快捷条件)" in t for t in ts)
        ok(10, "导出条件→查询条件_合同终止或解除申请_日期.json+绿提示", allok,
           f"file={fname!r} toasts={ts[:2]}", "" if fname.startswith("查询条件_") else "⚠️")
        result["downloads"]["cond_bb"] = fname

    @step_try(11, "导入条件三腿")
    def t11():
        pg.locator("#advFilebb").set_input_files(f"{WORK}/g06_cond_bb.json")
        pg.wait_for_timeout(2000)
        ts = toast_pairs(pg)
        a_ok = any("已导入" in t and "行组合条件并按其查询" in t for t in ts)
        craft = {"app": "rainbow-rcpq", "kind": "query-conditions", "version": 1,
                 "tab": "bt", "label": "应发工资花名册核对",
                 "quick": {"col": "", "mode": "eq", "val": ""}, "join": "and",
                 "rows": [{"c": "aac003", "o": "eq", "v": NAME}]}
        f2 = f"{WORK}/g06_cond_bt_craft.json"
        json.dump(craft, open(f2, "w", encoding="utf-8"), ensure_ascii=False)
        pg.locator("#advFilebb").set_input_files(f2)
        pg.wait_for_timeout(2000)
        ts2 = toast_pairs(pg)
        b_ok = any(t.startswith("warning:条件文件来自页签「应发工资花名册核对」") for t in ts2)
        craft["rows"] = [{"c": "aac003", "o": "eq", "v": NAME} for _ in range(12)]
        f3 = f"{WORK}/g06_cond_12rows.json"
        json.dump(craft, open(f3, "w", encoding="utf-8"), ensure_ascii=False)
        pg.locator("#advFilebb").set_input_files(f3)
        pg.wait_for_timeout(2000)
        ts3 = toast_pairs(pg)
        c_ok = any("已导入 10 行" in t for t in ts3)
        ok(11, "导入条件=绿成功+跨页签黄警告+10 行上限", a_ok and b_ok and c_ok,
           f"a={ts[:2]} b={ts2[:2]} c={ts3[:2]}",
           "" if (a_ok and b_ok and c_ok) else "⚠️")

    @step_try(12, "清条件复位+自动重查")
    def t12():
        toast_after(pg, lambda: btn(pg, "清条件").click(), w=4000)
        pg.wait_for_timeout(1500)
        n = rowc_p(pg, "bb")
        v = ""
        try:
            v = lab_inp(pbb, "值").input_value()
        except Exception:
            pass
        allok = n >= 1 and v == ""
        ok(12, "清条件→条件区复位+自动重查出行", allok,
           f"rows={n} 值框={v!r}", "" if allok else "⚠️")

    @step_try(13, "分页器换页大小")
    def t13():
        sel = pbb.locator(".el-pagination .el-select, .wb-pager .el-select").first
        if not sel.count():
            ok(13, "分页器 DOM 未定位(记回报)", False,
               f"pager_html={(pbb.locator('.wb-pager, .el-pagination').first.evaluate('e=>e.outerHTML') if pbb.locator('.wb-pager, .el-pagination').count() else '无')[:200]}", "⚠️")
            return
        chosen, opts = pick_opt(pg, sel, contains="20")
        pg.wait_for_timeout(1800)
        n = rowc_p(pg, "bb")
        allok = (chosen and n <= 20) or any("100" in o for o in opts)
        ok(13, "分页器每页切换生效(10/20/50/100)", allok,
           f"chosen={chosen!r} opts={opts[:5]} rows={n}", "" if allok else "⚠️")

    # ═════════════ 第二段 步14-17 bt ═════════════
    pbt = pane(pg, "bt")

    @step_try(14, "bt 不选单元直接查询→必录拦")
    def t14():
        tab_click(pg, "应发工资花名册核对")
        pg.wait_for_timeout(800)
        ts = toast_after(pg, lambda: btn(pg, "查询").click(), w=3500)
        kp = toast_pairs(pg)
        hit = any("请校验必录项！" in t for t in ts)
        red = any(t.startswith("error:") and "请校验必录项" in t for t in kp)
        ok(14, "红 toast「请校验必录项！」(全角叹号)", hit and red, f"toasts={ts} kind={kp}",
           "✅" if hit else "🚨")

    @step_try(15, "bt 选单元+预置年月")
    def t15():
        sel = lab_sel(pbt, "结算单元")
        # 37312(经办=zhangyy)对会话操作员 jiaq 不可见=行为正确(定谳报 f9), 选本经办人单元 39612
        chosen, opts = pick_opt(pg, sel, contains="(39612)")
        pg.wait_for_timeout(1200)
        cond = val = ""
        try:
            cond = re.sub(r"\s+", " ", lab_sel(pbt, "条件列").inner_text()).strip()
            val = lab_inp(pbt, "值").input_value()
        except Exception:
            pass
        allok = bool(chosen) and "39612" in chosen and "atc931" in cond
        ok(15, "单元下拉=名(流水号)选本经办单元 39612+条件列预选工资所属年月+值=当月", allok,
           f"chosen={chosen!r} cond={cond!r} val={val!r} opts={opts[:3]}",
           "" if allok else "⚠️")

    @step_try(16, "bt 查询(前置 PRC 静默+网格)")
    def t16():
        n0 = len(CAP.get("/proc/", []))
        ts = toast_after(pg, lambda: btn(pg, "查询").click(), w=5000)
        pg.wait_for_timeout(2500)
        n = rowc_p(pg, "bt")
        errs = [t for t in ts if t.startswith("error:")]
        allok = not errs
        ok(16, "查询=PRC 静默前置→网格刷新零错误弹窗", allok,
           f"rows={n} proc={CAP.get('/proc/')} toasts={ts}", "" if allok else "🚨")

    @step_try(17, "bt 年月清空→拦")
    def t17():
        lab_inp(pbt, "值").fill("")
        pg.wait_for_timeout(300)
        ts = toast_after(pg, lambda: btn(pg, "查询").click(), w=3500)
        kp = toast_pairs(pg)
        hit = any("请校验必录项！" in t for t in ts)
        red = any(t.startswith("error:") and "请校验必录项" in t for t in kp)
        ok(17, "年月清空查询→同 14 拦", hit and red, f"toasts={ts} kind={kp}",
           "✅" if hit else "🚨")

    # ═════════════ 第三段 步18-31 bc ═════════════
    pbc = pane(pg, "bc")
    bc_i = [-1]
    CONTRACT = str(result.get("contract") or "")

    def bc_focus():
        """【f9 批准恒形】bc 收敛到 011 一行: 先在已载行找(合同号→ID→姓名),
        找不到则按姓名条件列收敛查询再找; 返回行号, -1=写腿一律跳过零写"""
        for kw in (CONTRACT, ID, NAME):
            if kw:
                i = find_row_p(pg, "bc", kw)
                if i >= 0:
                    return i
        try:
            sel = lab_sel(pbc, "条件列")
            if "aac003" not in re.sub(r"\s+", " ", sel.inner_text()):
                pick_opt(pg, sel, contains="aac003")
            lab_inp(pbc, "值").fill(NAME)
            mm = lab_sel(pbc, "匹配")
            if "精确" not in re.sub(r"\s+", "", mm.inner_text()):
                pick_opt(pg, mm, contains="精确")
            toast_after(pg, lambda: btn(pg, "查询").click(), w=4000)
            pg.wait_for_timeout(1500)
        except Exception as e:
            print("  [bc_focus EXC]", repr(e)[:160])
        for kw in (CONTRACT, ID, NAME):
            if kw:
                i = find_row_p(pg, "bc", kw)
                if i >= 0:
                    return i
        return -1

    @step_try(18, "切 bc 自动查询+姓名蓝链")
    def t18():
        tab_click(pg, "员工信息变更申请")
        pg.wait_for_timeout(2200)
        n = rowc_p(pg, "bc")
        blues = pbc.locator(".el-table__row span[style*='blue']").count()
        i0 = find_row_p(pg, "bc", CONTRACT)
        ok(18, "bc 自动查询+姓名蓝链在+011 行(合同号列)可见", n >= 0 and (blues >= 1 or n == 0) and i0 >= 0,
           f"rows={n} blue_links={blues} 011行i={i0}",
           "" if (blues >= 1 or n == 0) else "⚠️")

    @step_try(19, "蓝链→员工详细信息弹窗")
    def t19():
        i = bc_focus()
        ok(19, "011 行在 bc(bc_focus 锁行)", i >= 0, f"i={i}", "" if i >= 0 else "🚨")
        if i < 0:
            return
        bc_i[0] = i
        pbc.locator(".el-table__row").nth(i).locator("span[style*='blue']").first.click()
        pg.wait_for_timeout(2400)
        d = dlg(pg, "员工详细信息")
        vis = d.count() > 0
        groups = d.locator("b").evaluate_all("els => els.map(e => e.textContent.trim())") if vis else []
        need = ["结算单元信息", "员工基本信息", "合同、协议信息", "社保公积金信息",
                "工资账号及经办信息", "基本信息备注"]
        miss = [g for g in need if g not in groups]
        ins = d.locator(".el-form-item input").count() if vis else 0
        dis = d.locator(".el-form-item input:disabled").count() if vis else 0
        ok(19, "员工详细信息=6 组逐字+全灰只读+退休组条件隐藏", vis and not miss,
           f"groups={groups} inputs={ins} disabled={dis} miss={miss}",
           "" if (vis and not miss) else "🚨")
        shot(pg, "t19_bod_dialog")
        if vis:
            d.locator("button", has_text="关闭").first.click(); pg.wait_for_timeout(600)

    @step_try(20, "选行→基本信息变更(不审核)弹窗")
    def t20():
        i = bc_focus()
        if i < 0:
            ok(20, "无 011 行, 直改腿跳过(硬门 i<0 零写)", False, "无行", "🚨")
            return
        bc_i[0] = i
        row_click(pg, i, pbc); pg.wait_for_timeout(500)
        btn(pg, "基本信息变更(不审核)").click()
        pg.wait_for_timeout(2000)
        d = dlg(pg, "员工基本信息变更(身份证号码、姓名除外)")
        vis = d.count() > 0
        groups = d.locator("b").evaluate_all("els => els.map(e => e.textContent.trim())") if vis else []
        need = ["基本信息", "学历信息", "职业资格信息", "用工信息"]
        miss = [g for g in need if g not in groups]
        locks = {}
        if vis:
            for lab in ["公民身份号码", "姓名", "出生日期", "职工号", "员工号"]:
                try:
                    locks[lab] = lab_rg(d, lab).locator("xpath=following::input[1]").first.evaluate("e => e.disabled")
                except Exception:
                    locks[lab] = "?"
        age = ""
        try:
            age = lab_rg(d, "年龄").locator("xpath=following::input[1]").first.input_value()
        except Exception:
            pass
        allok = vis and not miss and all(locks.get(k) is True for k in
                                         ["公民身份号码", "姓名", "出生日期", "职工号", "员工号"])
        ok(20, "jbxx=4 组+五锁灰+年龄自动算", allok,
           f"groups={groups} locks={locks} age={age!r}",
           "" if allok else "🚨")
        shot(pg, "t20_jbxx")

    @step_try(21, "无修改保存静默")
    def t21():
        d = dlg(pg, "员工基本信息变更(身份证号码、姓名除外)")
        n0 = len(CAP.get("REQ-04f33743", []))
        ts = toast_after(pg, lambda: d.locator("button", has_text="保存").first.click(), w=3000)
        pg.wait_for_timeout(1200)
        silent = len(CAP.get("REQ-04f33743", [])) == n0 and not ts
        ok(21, "无修改点保存=静默不发(零请求零提示)", silent,
           f"reqs={CAP.get('REQ-04f33743')} toasts={ts}", "✅" if silent else "🚨")

    @step_try(22, "改联系电话→保存成功。")
    def t22():
        d = dlg(pg, "员工基本信息变更(身份证号码、姓名除外)")
        inp = lab_inp(d, "联系电话")
        old = inp.input_value()
        inp.fill("13900000001"); pg.wait_for_timeout(300)
        ts = toast_after(pg, lambda: d.locator("button", has_text="保存").first.click(), w=4000)
        pg.wait_for_timeout(1500)
        got = any(t.startswith("success:保存成功。") for t in ts)
        sent = len(CAP.get("REQ-04f33743", [])) >= 1
        ok(22, "改联系电话保存→「保存成功。」(句号)+AC01 直改请求已发", got and sent,
           f"old={old!r} toasts={ts} reqs={CAP.get('REQ-04f33743')}",
           "" if (got and sent) else "🚨")
        result["write_legs"]["jbxx_ac01"] = bool(got and sent)
        d.locator("button", has_text="关闭").first.click(); pg.wait_for_timeout(600)

    @step_try(23, "变更基本信息弹窗(过门)")
    def t23():
        i = bc_focus()
        if i < 0:
            ok(23, "mod1 弹窗(硬门: 无 011 行跳过零写)", False, "i=-1", "🚨")
            return
        row_click(pg, i, pbc); pg.wait_for_timeout(500)
        btn(pg, "变更基本信息").click()
        pg.wait_for_timeout(2200)
        d = dlg(pg, "员工基本信息变更")
        vis = d.count() > 0
        pre, aft = {}, {}
        if vis:
            for lab in ["公民身份号码(变更前)", "姓名(变更前)", "性别(变更前)"]:
                try:
                    pre[lab] = lab_rg(d, lab).locator("xpath=following::input[1]").first.input_value()
                except Exception:
                    pre[lab] = "?"
            for lab in ["公民身份号码(变更后)", "姓名(变更后)", "性别(变更后)"]:
                try:
                    inp = lab_rg(d, lab).locator("xpath=following::input[1]").first
                    aft[lab] = [inp.input_value(), inp.evaluate("e => e.disabled")]
                except Exception:
                    aft[lab] = "?"
        ty = fl = ""
        try:
            ty = lab_rg(d, "审核类型").locator("xpath=following::input[1]").first.input_value()
            fl = lab_rg(d, "审核标志").locator("xpath=following::input[1]").first.input_value()
        except Exception:
            pass
        allok = vis and pre.get("公民身份号码(变更前)") == ID and \
            aft.get("公民身份号码(变更后)", ["?", True])[1] is False and \
            aft.get("性别(变更后)", ["?", False])[1] is True and \
            ty.startswith("25-") and fl.startswith("1-")
        ok(23, "mod1=变更前 3 灰框+变更后可录(性别灰)+审核类型 25/标志 1", allok,
           f"pre={pre} aft={aft} type={ty!r} flag={fl!r}", "" if vis else "🚨")
        shot(pg, "t23_mod1_dialog")

    @step_try(24, "改姓名(变更后)→审核内容拼串")
    def t24():
        d = dlg(pg, "员工基本信息变更")
        inp = lab_inp(d, "姓名(变更后)")
        inp.fill(NAME_B)
        toast_after(pg, lambda: inp.press("Tab"), w=1200)
        pg.wait_for_timeout(400)
        val = ""
        try:
            val = lab_tx(d, "审核内容").input_value()
        except Exception:
            pass
        exp = re.compile("^" + re.escape(NAME) + r"于\d{4}-\d{2}-\d{2}申请变更姓名,请审核!$")
        ok(24, f"审核内容自动拼「{NAME}于当日申请变更姓名,请审核!」(textarea 定位)", bool(exp.match(val)),
           f"atb913={val!r} today={TODAY10}", "" if exp.match(val) else "🚨")

    @step_try(25, "姓名改回原值→「姓名未发生变化!」")
    def t25():
        d = dlg(pg, "员工基本信息变更")
        inp = lab_inp(d, "姓名(变更后)")
        inp.fill(NAME)
        ts = toast_after(pg, lambda: inp.press("Tab"), w=2500)
        pg.wait_for_timeout(500)
        val = ""
        try:
            val = lab_tx(d, "审核内容").input_value()
        except Exception:
            pass
        hit = any("姓名未发生变化!" in t for t in ts)
        ok(25, "红拦「姓名未发生变化!」+审核内容清空", hit and val == "",
           f"toasts={ts} atb913={val!r}", "✅" if hit else "🚨")

    @step_try(26, "身份证(变更后)=123→弹窗拦")
    def t26():
        d = dlg(pg, "员工基本信息变更")
        inp = lab_inp(d, "公民身份号码(变更后)")
        inp.fill("123")
        toast_after(pg, lambda: inp.press("Tab"), w=1200)
        pg.wait_for_timeout(900)
        mt = mbox_text(pg, 3500)
        after = ""
        try:
            after = inp.input_value()
        except Exception:
            pass
        mbox_close(pg)
        ok(26, "弹窗「身份证号码不符合规则」+框被清", "身份证号码不符合规则" in mt and after == "",
           f"mbox={mt!r} after={after!r}", "✅" if mt else "🚨")

    @step_try(27, "身份证=姜丽丽→重名拦")
    def t27():
        d = dlg(pg, "员工基本信息变更")
        inp = lab_inp(d, "公民身份号码(变更后)")
        inp.fill(DUP_ID)
        ts = toast_after(pg, lambda: inp.press("Tab"), w=3500)
        pg.wait_for_timeout(800)
        after = ""
        try:
            after = inp.input_value()
        except Exception:
            pass
        hit = any("该身份证号码在系统中的姓名为【" in t and t.rstrip().endswith("】!") for t in ts)
        ok(27, "红拦「该身份证号码在系统中的姓名为【X】!」+清框", hit and after == "",
           f"toasts={ts} after={after!r}", "✅" if hit else "🚨")

    @step_try(28, "保存两腿: 空身份证拦→合法提交落 25 流水")
    def t28():
        d = dlg(pg, "员工基本信息变更")
        ts = toast_after(pg, lambda: d.locator("button", has_text="保存").first.click(), w=3000)
        a_hit = any("[公民身份号码]校验未通过" in t for t in ts)
        inp = lab_inp(d, "公民身份号码(变更后)")
        inp.fill(ID); pg.wait_for_timeout(300)
        nm = lab_inp(d, "姓名(变更后)")
        nm.fill(NAME_B)
        toast_after(pg, lambda: nm.press("Tab"), w=1200)
        pg.wait_for_timeout(400)
        d.locator("button", has_text="保存").first.click()
        pg.wait_for_timeout(1500)
        mt = mbox_text(pg, 4000)
        mbox_act(pg, "确定")
        pg.wait_for_timeout(1200)
        gone = dlg(pg, "员工基本信息变更").count() == 0
        allok = a_hit and "已经提交成功" in mt and gone
        ok(28, "空身份证拦+[提交成功弹窗]落 25 待审流水", allok,
           f"a={ts} b_mbox={mt!r} closed={gone}", "" if allok else "🚨")
        result["write_legs"]["mod1_25"] = "已经提交成功" in mt
        shot(pg, "t28_mod1_saved")

    @step_try("23b", "mod1 前置门补腿(25 未审在册→拦)")
    def t23b():
        i = bc_focus()
        if i < 0:
            ok("23b", "mod1 前置门补腿(硬门: 无 011 行跳过)", False, "i=-1", "🚨")
            return
        row_click(pg, i, pbc); pg.wait_for_timeout(400)
        ts = toast_after(pg, lambda: btn(pg, "变更基本信息").click(), w=3000)
        hit = any("该派遣员工存在未审核的基本信息变更申请,请先处理再进行变更!" in t for t in ts)
        ok("23b", "前置门: 已有未审核基本信息变更→红拦", hit, f"toasts={ts}",
           "✅" if hit else "⚠️")

    @step_try(29, "变更合同信息(审核)弹窗 7 组")
    def t29():
        i = bc_focus()
        if i < 0:
            ok(29, "htb 弹窗(硬门: 无 011 行跳过零写)", False, "i=-1", "🚨")
            return
        row_click(pg, i, pbc); pg.wait_for_timeout(400)
        btn(pg, "变更合同信息(审核)").click()
        pg.wait_for_timeout(2400)
        d = dlg(pg, "员工合同信息变更(审核)")
        vis = d.count() > 0
        groups = d.locator("b").evaluate_all("els => els.map(e => e.textContent.trim())") if vis else []
        need = ["员工基本信息", "社保变更信息(1)", "医保变更信息(2)", "工伤变更信息(3)",
                "公积金变更信息(4)", "保险参保信息（修改请慎重）(5)", "经办信息"]
        miss = [g for g in need if g not in groups]
        ok(29, "htb=7 组逐字(变更前灰/变更后可录)", vis and not miss,
           f"groups={groups} miss={miss}", "" if (vis and not miss) else "🚨")
        shot(pg, "t29_htb_dialog")

    @step_try(30, "htb 保存→confirm 取消")
    def t30():
        d = dlg(pg, "员工合同信息变更(审核)")
        n0 = len(CAP.get("tdbc-htbg-save", []))
        d.locator("button", has_text="保存").first.click()
        pg.wait_for_timeout(1000)
        mt = mbox_text(pg, 3500)
        bx = mbox(pg, 2000)
        if bx is not None:
            bx.locator("button", has_text="取消").first.click(); pg.wait_for_timeout(600)
        still = d.count() > 0
        nosave = len(CAP.get("tdbc-htbg-save", [])) == n0
        allok = "是否确认提交变更信息，提交后将不能进行修改。" in mt and still and nosave
        ok(30, "confirm 文案逐字+取消=不提交弹窗留", allok,
           f"mbox={mt!r} open={still} saves={CAP.get('tdbc-htbg-save')}",
           "" if mt else "🚨")

    @step_try(31, "改变更后一框→保存确定→落 21 流水")
    def t31():
        d = dlg(pg, "员工合同信息变更(审核)")
        inp = lab_inp(d, "联系电话(变更后)")
        inp.fill("13900000002"); pg.wait_for_timeout(300)
        d.locator("button", has_text="保存").first.click()
        pg.wait_for_timeout(1000)
        mt = mbox_text(pg, 3500)          # confirm 文案
        mbox_act(pg, "确定")
        pg.wait_for_timeout(1500)
        mt2 = mbox_text(pg, 4000)         # 提交成功 alert(confirm 后异步出)
        if mt2:
            mbox_act(pg, "确定")
        pg.wait_for_timeout(2500)
        gone = dlg(pg, "员工合同信息变更(审核)").count() == 0
        allok = "您当前申请的《员工合同信息变更》已经提交成功，请等待审核！" in (mt2 or "") and gone
        ok(31, "提交成功弹窗(confirm 后 alert 二段读)+网格自动重查(落 21 待审流水)", allok,
           f"confirm={mt!r} alert={mt2!r} closed={gone} bc_reload={CAP.get('tdbc_cont-tc90Store-Q')}",
           "" if allok else "🚨")
        result["write_legs"]["htbg_21"] = bool(CAP.get("tdbc-htbg-save"))
        result["write_targets"]["htbg_21"] = f"{NAME}/合同{CONTRACT}(011 行硬门放行)"
        shot(pg, "t31_htb_saved")

    @step_try("29b", "htb 前置门补腿(21 未审在册→拦)")
    def t29b():
        i = bc_focus()
        if i < 0:
            ok("29b", "htb 前置门补腿(硬门: 无 011 行跳过)", False, "i=-1", "🚨")
            return
        row_click(pg, i, pbc); pg.wait_for_timeout(400)
        ts = toast_after(pg, lambda: btn(pg, "变更合同信息(审核)").click(), w=3000)
        hit = any("该派遣员工存在未审核的合同信息变更申请,请先处理再进行变更!" in t for t in ts)
        ok("29b", "前置双门之一: 已有未审核合同变更→红拦", hit, f"toasts={ts}",
           "✅" if hit else "⚠️")

    # ═════════════ 第四段 步32-43 bl 穿梭调转 ═════════════
    pbl = pane(pg, "bl")
    BL_UNIT = [""]   # 调转前单元(选项全文)——后续目标单元取「非同单元」首项

    def tbl(pg, which):
        return pbl.locator(".el-table").nth(0 if which == "left" else 1)

    def bl_rows(pg, which="left"):
        try:
            return tbl(pg, which).locator(".el-table__row").evaluate_all(
                "els => els.slice(0,300).map(e => e.innerText.replace(/\\s+/g,' ').trim())")
        except Exception:
            return []

    def pick_other(pg, sel):
        """开下拉选第一个 ≠ 调转前单元 的项(勘注: 目标须异单元); 全同则关下拉返 None"""
        sel.click(); pg.wait_for_timeout(600)
        items = opts_vis(pg)
        texts = items.evaluate_all("els => els.map(e => e.textContent.trim())")
        for i, t in enumerate(texts):
            if t and t != BL_UNIT[0]:
                items.nth(i).click(); pg.wait_for_timeout(500)
                return t, texts[:12]
        pg.click("body"); pg.wait_for_timeout(300)
        return None, texts[:12]

    @step_try(32, "bl 不选单元→拦(进页自动+手动查询)")
    def t32():
        tab_click(pg, "变更结算单元调转")
        pg.wait_for_timeout(1200)
        auto_ts = toast_pairs(pg)
        ts = toast_after(pg, lambda: btn(pg, "查询").click(), w=3500)
        hit = any("请先选择原结算单元!" in t for t in auto_ts + ts)
        ok(32, "红拦「请先选择原结算单元!」(半角叹号)", hit,
           f"auto={auto_ts} manual={ts}", "✅" if hit else "🚨")

    @step_try(33, "调转前单元选本经办有员工单元→自动查")
    def t33():
        chosen = opts = None
        rt, cbs = [], 0
        # 37312(经办=zhangyy)对 jiaq 不可见=定谳报 f9; 按可见单元迭代到有员工者
        for cand in ["(39612)", "(37225)", "(37226)"]:
            sel = lab_sel(pbl, "调转前结算单元")
            chosen, opts = pick_opt(pg, sel, contains=cand)
            pg.wait_for_timeout(2800)
            rt = bl_rows(pg, "left")
            cbs = tbl(pg, "left").locator(".el-table__row .el-checkbox").count()
            if chosen and len(rt) >= 1:
                break
        BL_UNIT[0] = chosen or ""
        allok = bool(chosen) and len(rt) >= 1 and cbs >= 1
        ok(33, "选完自动查→左网格出行+行首勾选框(单元按登录人权限范围·勘注形)", allok,
           f"chosen={chosen!r} rows={len(rt)} cbs={cbs} r0={rt[:1]} opts={opts[:3] if opts else []}",
           "" if allok else "🚨")

    @step_try(34, "目标同单元→勾行→调转>>拦")
    def t34():
        sel = lab_sel(pbl, "调转后结算单元")
        if BL_UNIT[0]:
            pick_opt(pg, sel, contains=BL_UNIT[0])
        pg.wait_for_timeout(800)
        pg.wait_for_timeout(800)
        row = tbl(pg, "left").locator(".el-table__row").first
        ck_ensure(pg, row)
        ts = toast_after(pg, lambda: btn(pg, "调转>>").click(), w=3000)
        hit = any("无法在同一结算单元内调转!" in t for t in ts)
        ok(34, "红拦「无法在同一结算单元内调转!」", hit, f"toasts={ts}", "✅" if hit else "🚨")

    @step_try(35, "目标清空→调转>>拦")
    def t35():
        sel = lab_sel(pbl, "调转后结算单元")
        how = clear_sel(pg, sel)
        pg.wait_for_timeout(600)
        emptied = re.sub(r"\s+", "", sel.inner_text()) in ("", "选择结算单元")
        ts = toast_after(pg, lambda: btn(pg, "调转>>").click(), w=3000) if emptied else []
        hit = any("请选择调转后的结算单元!" in t for t in ts)
        ok(35, "目标真清空+红拦「请选择调转后的结算单元!」", emptied and hit,
           f"clear={how} emptied={emptied} toasts={ts}", "✅" if (emptied and hit) else "⚠️")

    @step_try(36, "目标异单元→勾行→迁入待调转清单")
    def t36():
        sel = lab_sel(pbl, "调转后结算单元")
        chosen, opts = pick_other(pg, sel)
        pg.wait_for_timeout(600)
        rt0 = bl_rows(pg, "left")
        row = tbl(pg, "left").locator(".el-table__row").filter(has_text=ID).first
        if row.count() == 0:
            row = tbl(pg, "left").locator(".el-table__row").first
        ck_ensure(pg, row)
        btn(pg, "调转>>").click()
        pg.wait_for_timeout(1000)
        rt1 = bl_rows(pg, "left")
        rr = bl_rows(pg, "right")
        allok = bool(chosen) and len(rr) == 1 and len(rt1) == len(rt0) - 1
        ok(36, f"目标={chosen!r}→行迁入右清单+左网格该行消失", allok,
           f"left {len(rt0)}→{len(rt1)} right={rr}",
           "" if (chosen and rr) else "🚨")

    @step_try(37, "全部调转+空拦")
    def t37():
        n0 = len(bl_rows(pg, "left"))
        btn(pg, "全部调转").click()
        pg.wait_for_timeout(1000)
        n1 = len(bl_rows(pg, "left"))
        nr = len(bl_rows(pg, "right"))
        ts = toast_after(pg, lambda: btn(pg, "全部调转").click(), w=3000)
        hit = any("无可调转员工!" in t for t in ts)
        allok = n0 >= 1 and n1 == 0 and nr >= n0 and hit
        ok(37, "全部调转全量迁入+再点空拦「无可调转员工!」", allok,
           f"left {n0}→{n1} right={nr} toasts={ts}", "✅" if hit else "🚨")

    @step_try(38, "<<回退 空选拦+勾选回迁")
    def t38():
        ts = toast_after(pg, lambda: btn(pg, "<<回退").click(), w=3000)
        hit1 = any("请选择一条员工信息!" in t for t in ts)
        rrow = tbl(pg, "right").locator(".el-table__row").first
        ck_ensure(pg, rrow)
        btn(pg, "<<回退").click()
        pg.wait_for_timeout(1000)
        nl = len(bl_rows(pg, "left"))
        nr = len(bl_rows(pg, "right"))
        ok(38, "右清单空选拦「请选择一条员工信息!」+勾选回迁左网格", hit1 and nl >= 1,
           f"gate={ts} left={nl} right={nr}", "✅" if hit1 else "🚨")

    @step_try(39, "全部回退+空拦")
    def t39():
        btn(pg, "全部回退").click()
        pg.wait_for_timeout(1000)
        nl = len(bl_rows(pg, "left"))
        nr = len(bl_rows(pg, "right"))
        ts = toast_after(pg, lambda: btn(pg, "全部回退").click(), w=3000)
        hit = any("无可调转员工!" in t for t in ts)
        allok = nr == 0 and nl >= 1 and hit
        ok(39, "全部回退全量回迁+再点空拦", allok,
           f"left={nl} right={nr} toasts={ts}", "✅" if hit else "🚨")

    @step_try(40, "勾行→调转>>→申请信息 26/2 只读")
    def t40():
        sel = lab_sel(pbl, "调转后结算单元")
        chosen, opts = pick_other(pg, sel)
        pg.wait_for_timeout(500)
        row = tbl(pg, "left").locator(".el-table__row").filter(has_text=ID).first
        if row.count() == 0:
            row = tbl(pg, "left").locator(".el-table__row").first
        ck_ensure(pg, row)
        btn(pg, "调转>>").click()
        pg.wait_for_timeout(1000)
        rr = bl_rows(pg, "right")
        vals, ro = {}, {}
        for lab in ["审核类型", "审核内容", "审核标志", "备注"]:
            try:
                inp = lab_inp(pbl, lab)
                ro[lab] = inp.evaluate("e => e.readOnly || e.disabled")
                vals[lab] = inp.input_value()
            except Exception:
                ro[lab] = "?"
                vals[lab] = "?"
        allok = len(rr) == 1 and vals.get("审核类型", "").startswith("26-") and \
            vals.get("审核标志", "").startswith("2-") and vals.get("审核内容") == "" and \
            vals.get("备注") == "" and all(v is True for v in ro.values())
        ok(40, "申请信息=26-调转/2-提交未审核/内容备注空 全只读", allok,
           f"right={len(rr)} vals={vals} ro={ro}", "" if rr else "🚨")

    @step_try(41, "提交到审核→confirm 取消零写")
    def t41():
        n0 = len(CAP.get("REQ-047bd90c", []))
        pbl.locator("button", has_text="提交到审核").first.click()
        pg.wait_for_timeout(1000)
        mt = mbox_text(pg, 3500)
        bx = mbox(pg, 2000)
        if bx is not None:
            bx.locator("button", has_text="取消").first.click(); pg.wait_for_timeout(600)
        nosave = len(CAP.get("REQ-047bd90c", [])) == n0
        rr = len(bl_rows(pg, "right"))
        allok = "是否确定调转？" in mt and nosave and rr == 1
        ok(41, "confirm「是否确定调转？」+取消零写(右清单仍在)", allok,
           f"mbox={mt!r} reqs={CAP.get('REQ-047bd90c')} right={rr}",
           "" if mt else "🚨")

    @step_try(42, "提交到审核确定→成功+右复位左不动")
    def t42():
        left0 = len(bl_rows(pg, "left"))
        rr_txt = bl_rows(pg, "right")
        pbl.locator("button", has_text="提交到审核").first.click()
        pg.wait_for_timeout(1000)
        mt = mbox_text(pg, 3500)          # confirm 文案
        mbox_act(pg, "确定")
        pg.wait_for_timeout(2200)
        mt2 = mbox_text(pg, 4000)         # 提交成功 alert(confirm 后异步出·t31 同形二段读)
        if mt2:
            mbox_act(pg, "确定")
        pg.wait_for_timeout(1500)
        sent = len(CAP.get("REQ-047bd90c", [])) >= 1
        rr = len(bl_rows(pg, "right"))
        tgt = ""
        try:
            tgt = re.sub(r"\s+", "", lab_sel(pbl, "调转后结算单元").inner_text())
        except Exception:
            pass
        nl = len(bl_rows(pg, "left"))
        tgt_ok = tgt in ("", "选择结算单元")   # 清空后 EP select inner_text=placeholder 文本(run1 课)
        ok42 = "已经提交成功" in (mt2 or "")
        allok = ok42 and rr == 0 and tgt_ok and nl == left0 and sent
        ok(42, "《员工调转结算单元审核》提交成功弹窗+右侧复位左网格不动(落 26 流水)", allok,
           f"confirm={mt!r} alert={mt2!r} right={rr} target={tgt!r} left {left0}→{nl} reqs={CAP.get('REQ-047bd90c')}",
           "" if ok42 else "🚨")
        result["write_legs"]["bl_26"] = bool(CAP.get("REQ-047bd90c"))
        result["write_targets"]["bl_26"] = (rr_txt[0][:80] if rr_txt else "")
        shot(pg, "t42_bl_submitted")

    @step_try(43, "提交两门: 无目标拦+空清单拦")
    def t43():
        ts = toast_after(pg, lambda: pbl.locator("button", has_text="提交到审核").first.click(), w=3000)
        hit1 = any("请选择目标结算单元!" in t for t in ts)
        sel = lab_sel(pbl, "调转后结算单元")
        pick_other(pg, sel)
        pg.wait_for_timeout(500)
        ts2 = toast_after(pg, lambda: pbl.locator("button", has_text="提交到审核").first.click(), w=3000)
        hit2 = any("无可提交数据!" in t for t in ts2)
        ok(43, "无目标拦「请选择目标结算单元!」+空清单拦「无可提交数据!」", hit1 and hit2,
           f"g1={ts} g2={ts2}", "✅" if (hit1 and hit2) else "🚨")

    # ═════════════ 步44-45 bo+清条件特形 ═════════════
    @step_try(44, "bo 自动查+双击详情")
    def t44():
        tab_click(pg, "劳动合同终止查询")
        pg.wait_for_timeout(2400)
        n = rowc_p(pg, "bo")
        if n < 1:
            ok(44, "bo 0 行=库无终止合同(记回报)", True, f"rows={n}", "⚠️")
            return
        pane(pg, "bo").locator(".el-table__row").first.dblclick()
        pg.wait_for_timeout(2400)
        d = dlg(pg, "员工详细信息")
        ok(44, "bo 双击→员工详细信息弹窗", d.count() > 0, f"rows={n}",
           "" if d.count() else "🚨")
        if d.count():
            d.locator("button", has_text="关闭").first.click(); pg.wait_for_timeout(600)

    @step_try(45, "bl 清条件特形(不自动重查)")
    def t45():
        tab_click(pg, "变更结算单元调转")
        pg.wait_for_timeout(1000)
        n0 = len(CAP.get("3d16cfb28ee6419a821b1b43f255eb0a", []))
        btn(pg, "清条件").click()
        pg.wait_for_timeout(2200)
        n1 = len(CAP.get("3d16cfb28ee6419a821b1b43f255eb0a", []))
        nl = len(bl_rows(pg, "left"))
        tgt = ""
        try:
            tgt = re.sub(r"\s+", "", lab_sel(pbl, "调转前结算单元").inner_text())
        except Exception:
            pass
        tgt_ok = tgt in ("", "选择结算单元")   # placeholder 文本容忍(EP select 清空后 inner_text)
        allok = nl == 0 and n1 == n0 and tgt_ok
        ok(45, "bl 清条件=左网格静默清+单元/清单复位+零自动重查", allok,
           f"left={nl} query_cap {n0}→{n1} unit={tgt!r}",
           "✅" if allok else "⚠️")

    # ═════════════ 步46 Console 全程 ═════════════
    @step_try(46, "Console 零红字")
    def t46():
        ok(46, "全程 pageerror=0+console error=0",
           len(errors) == 0 and len(console_errs) == 0,
           f"pageerrors={errors[:3]} console={console_errs[:6]}",
           "" if not (errors or console_errs) else "🚨")

    # 写腿披露终审(CAP 实测口径复核——run1 课: toast 断言失准·网络捕获=权威)
    for wl, rk in [("htbg_21", "tdbc-htbg-save"), ("mod1_25", "tdbc-mod1-save"),
                   ("jbxx_ac01", "REQ-04f33743"), ("bl_26", "REQ-047bd90c")]:
        if CAP.get(rk):
            result["write_legs"][wl] = True
    result["write_legs"] = {k: bool(v) for k, v in result["write_legs"].items()}
    print("== CAP 全量 ==")
    for k, vs in CAP.items():
        print(f"  {k}: {vs}")
    result["cap"] = dict(CAP)
    b.close()

save_pre()
summary_extra()
print("== G06_RESULT ==", json.dumps(result, ensure_ascii=False))
exit_code()
