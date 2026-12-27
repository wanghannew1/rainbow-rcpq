#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_gpre.py — 组γ前置: 造 1 名在役员工(身份证 015 段)·hire 提交→审核台批量审核通过→记合同号。
产物: work/ddcp486/g_pre_result.json (id/name/contract/ace100) — 供 10/13/15 册前置。
写产物留给监督方统一清理(勿自删)。用法: ui486_gpre.py [BASE] [RUN]"""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui486_gb import *   # noqa

init_args("gpre_70")
from playwright.sync_api import sync_playwright

SEQ = "015"
ID = mk_id(SEQ)          # 22010219961105015 + 校验码
NAME = "测试员工甲"
result = {"id": ID, "name": NAME, "ace100": None, "contract": None, "audit": None}

with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page()
    wire(pg)

    # ── hire 面(照 α g01 填集 + 补医保/公积金属地与比例——α run3 拒绝行四因补齐) ──
    @step_try(1, "hire 造员工提交")
    def s1():
        goto(pg, "hire", 3000)
        pick_plain(pg, "单位", filter_text="151")
        opts = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="151")
        if opts.count():
            opts.first.click(); pg.wait_for_timeout(600)
        texts = pick_c(pg, "ATB900", snap=True)
        opts = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="58332")
        if opts.count():
            opts.first.click(); pg.wait_for_timeout(600)
        elif opts_vis(pg).count():
            opts_vis(pg).first.click(); pg.wait_for_timeout(600)
        texts = pick_c(pg, "ATB930", snap=True)
        opts = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="37312")
        if opts.count():
            opts.first.click(); pg.wait_for_timeout(900)
        elif opts_vis(pg).count():
            opts_vis(pg).first.click(); pg.wait_for_timeout(900)
        ok(1, "三元组选中", "37312" in sel_text(pg, code="ATB930") or "37312" in pg.evaluate("() => document.body.innerText"),
           f"atb930={sel_text(pg, code='ATB930')!r}")
        lab_input_c(pg, "AAC002").fill(ID)
        lab_input_c(pg, "AAC003").fill(NAME)
        for code, opt in [("AAC005", "汉族"), ("AAC009", "城镇"), ("AAC011", "研究生"),
                          ("AAC012", "其他"), ("AAC013", "城镇新增"), ("ATC909", "全职"),
                          ("ATC907", "标准工时")]:
            r = pick_c(pg, code, opt_text=opt)
            if r and r[0] == "__NOMATCH__":
                r2 = pick_c(pg, code, snap=True)
                it = opts_vis(pg)
                if it.count():
                    it.first.click(); pg.wait_for_timeout(300)
                ok(1, f"{code} NOMATCH 改选首项", True, f"opts={r2[:5]}", "⚠️")
        pick_plain(pg, "合同类别", opt_text="固定期限")
        pick_plain(pg, "用工性质", snap=True)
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
        lab_input_c(pg, "AAE00B").fill("T015")
        lab_input_c(pg, "AAE00A").fill("测015")
        lab_input_c(pg, "ATC902").fill("长春市南关区测试路1号")
        lab_input_c(pg, "AAE013").fill("单486 组γ前置")
        # 养老簇
        pick_c(pg, "AAA401", opt_text="是")
        tr = pick_c(pg, "AAA100", snap=True)
        o = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="220100")
        if o.count():
            o.first.click(); pg.wait_for_timeout(500)
        else:
            it = opts_vis(pg)
            if it.count():
                it.first.click(); pg.wait_for_timeout(400)
        fill_date(pg, "AAA203", "2027-01")
        # 医保簇(含属地 AAA110——α 拒绝因①)
        pick_c(pg, "AAA402", opt_text="是")
        pg.wait_for_timeout(600)
        r = pick_c(pg, "AAA110", snap=True)
        o = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="220100")
        if o.count():
            o.first.click(); pg.wait_for_timeout(500)
        elif r and r[0] == "__NOMATCH__":
            ok(1, "AAA110 医保参保属地无 220100 项", False, f"opts={r[:6]}", "⚠️")
        # 公积金簇(属地 AAA120+比例 ATB90S——α 拒绝因②③)
        pick_c(pg, "AAA407", opt_text="是")
        pg.wait_for_timeout(600)
        r = pick_c(pg, "AAA120", snap=True)
        o = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="220100")
        if o.count():
            o.first.click(); pg.wait_for_timeout(500)
        elif r and r[0] == "__NOMATCH__":
            ok(1, "AAA120 公积金参保属地无 220100 项", False, f"opts={r[:6]}", "⚠️")
        r = pick_c(pg, "ATB90S", snap=True)
        it = opts_vis(pg)
        if it.count():
            it.first.click(); pg.wait_for_timeout(400)
        elif r and r[0] == "__NOMATCH__":
            ok(1, "ATB90S 公积金比例无选项", False, f"opts={r[:6]}", "⚠️")
        # AAA303 公积金缴费基数=手填真起效(单481 课·非跟随锁定)——α 拒绝因「公积金缴费基数不能为空」
        b303 = lab_input_c(pg, "AAA303")
        b303.fill("6800"); pg.wait_for_timeout(400)
        ok(1, "AAA303 公积金基数手填 6800", num(b303.input_value()) == "6800",
           f"303={b303.input_value()!r}", "" if num(b303.input_value()) == "6800" else "⚠️")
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
                    cap["body"] = r.text()[:200]
                except Exception:
                    pass
        pg.on("response", on_resp)
        btn(pg, "③ 生成批次").click()
        wait_not_busy(pg, "③ 生成批次", 45)
        pg.wait_for_timeout(1500)
        rows = row_count(pg)
        ts = pg.locator(".el-message").evaluate_all("els => els.map(e => e.textContent.trim())")
        red = [t for t in rows_txt(pg) if "拒绝" in t]
        ok(1, "批次行出+拒绝行零(四属地/比例补齐生效)", rows >= 1 and not red,
           f"rows={rows} cap={cap} toasts={ts[:3]} red={red[:1]}",
           "" if (rows >= 1 and not red) else "🚨")
        if cap.get("body"):
            m = re.search(r'"ace100":\s*(\d+)', cap["body"])
            if m:
                result["ace100"] = int(m.group(1))
        shot(pg, "s1_hire_batch")
        rej = rows_txt(pg)
        print("  batch_rows:", rej[:3])

    # ── 审核台批量审核通过 ──
    @step_try(2, "audit 审核通过")
    def s2():
        goto(pg, "audit", 3200)
        ok(2, "审核台开+自动查+无角色门白屏", row_count(pg) >= 0 and pg.locator(".el-form-item").count() > 3,
           f"rows={row_count(pg)}")
        # 姓名/身份证过滤(条件域有无码标都试)
        try:
            inp = pg.locator("label", has_text="姓名").first.locator("xpath=following::input[1]").first
            inp.fill(NAME); pg.wait_for_timeout(200)
        except Exception:
            pass
        try:
            inp = pg.locator("label", has_text="身份").first.locator("xpath=following::input[1]").first
            inp.fill(ID); pg.wait_for_timeout(200)
        except Exception:
            pass
        ts = toast_after(pg, lambda: btn(pg, "查询").click(), w=4000)
        pg.wait_for_timeout(1200)
        i = find_row(pg, ID)
        if i < 0:
            i = find_row(pg, "测试员工甲")
        ok(2, "待审行在(审核标志=提交未审核)", i >= 0,
           f"rows={rows_txt(pg)[:3]}", "" if i >= 0 else "🚨")
        if i < 0:
            shot(pg, "s2_audit_norow")
            return
        cells = row_cells(pg, i)
        contract = ""
        th = ths(pg)
        for j, h in enumerate(th):
            if "合同号" in h and j < len(cells):
                contract = cells[j]
        result["contract"] = contract
        row_check(pg, i)
        ts = toast_after(pg, lambda: btn(pg, "批量审核通过").click(), w=5000)
        bx = mbox_text(pg)
        if bx:
            ts2 = toast_after(pg, lambda: pg.locator(".el-message-box:visible button", has_text="确定").first.click(), w=5000)
            pg.wait_for_timeout(1200)
        else:
            ts2 = []
        pg.wait_for_timeout(1500)
        flag = ""
        i2 = find_row(pg, ID)
        if i2 >= 0:
            c2 = row_cells(pg, i2)
            for j, h in enumerate(ths(pg)):
                if "审核标志" in h and j < len(c2):
                    flag = c2[j]
        ok(2, "审核标志→审核通过+合同号已记", "通过" in flag and bool(contract),
           f"flag={flag!r} contract={contract!r} toasts={ts + ts2}",
           "" if ("通过" in flag and contract) else "🚨")
        if not contract:
            for j, h in enumerate(ths(pg)):
                if "合同号" in h:
                    c2 = row_cells(pg, find_row(pg, ID))
                    if c2 and j < len(c2):
                        contract = c2[j]
                    result["contract"] = contract or result["contract"]
        result["audit"] = flag
        shot(pg, "s2_audit_done")

    b.close()

with open(f"{WORK}/g_pre_result.json", "w", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=1)
summary_extra()
print("== PRE_RESULT ==", json.dumps(result, ensure_ascii=False))
exit_code()
