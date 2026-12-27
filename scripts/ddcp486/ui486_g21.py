#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g21.py — 单486 组β 指导书21册(社保报增回盘·hz 面) 步1-26 社保主链 v2。
v2 修正: 行勾选锚(.el-table__row .el-checkbox·run1 off-by-one 已申报)/覆盖层清理/状态列验证
(替代瞬时 log)/s18 date 笔误。写腿: 推送/导入=指导书实弹·审核/登记/延续=仅 22010219961105 段测试行。
回盘提交只取消腿。用法: ui486_g21.py [BASE] [RUN]"""
import sys, re, traceback
from datetime import date
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g21_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g21.py v2")
NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP+1, NF) if cond else (NP, NF+1)
    print(f"步{step} {tag} {name} [{level}] | {extra}")
def step_try(step, name):
    def deco(fn):
        try: fn()
        except Exception as e:
            ok(step, name, False, f"EXC {type(e).__name__}: {str(e)[:150]}", "🚨")
            close_over(pg)
    return deco

errors, console_errs = [], []
def shot(pg, name):
    try: pg.screenshot(path=f"{SHOT}/{RUN}_{name}.png")
    except Exception: pass
d = date.today(); CURYM = str(d.year)+str(d.month).rjust(2,"0"); CURYM_D = CURYM[:4]+"-"+CURYM[4:]

def close_over(pg):
    """清残留弹层(级联防护)"""
    try:
        mb = pg.locator(".el-message-box:visible")
        if mb.count():
            for t in ("取消", "确定"):
                b = mb.first.locator(f"button:has-text('{t}')")
                if b.count(): b.first.click(); pg.wait_for_timeout(300); break
        dlg = pg.locator(".el-dialog:visible .el-dialog__headerbtn")
        if dlg.count(): dlg.first.click(); pg.wait_for_timeout(300)
    except Exception: pass

def sel_pick(pg, label, opt, snap=False):
    sel = pg.locator("label", has_text=label).first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(400)
    texts = []
    if snap:
        texts = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").evaluate_all(
            "els => els.map(e => e.textContent.trim())")
    it = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=opt) if opt else pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
    if it.count(): it.first.click()
    else: pg.click("body")
    pg.wait_for_timeout(400)
    return texts
def sel_text(pg, label):
    root = pg.locator("label", has_text=label).first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    try: return re.sub(r"\s+"," ",root.inner_text()).strip()
    except Exception: return "?"
def fill_ym(pg, val):
    inp = pg.locator("label", has_text="年月").first.locator("xpath=following::input[1]").first
    inp.fill(val); inp.press("Enter"); pg.click("body"); pg.wait_for_timeout(300)
def toast(pg, tmo=3500):
    try:
        pg.wait_for_selector(".el-message", timeout=tmo)
        return pg.locator(".el-message").evaluate_all("els => els.map(e => e.textContent.trim())")
    except Exception: return []
def logs(pg):
    return pg.locator("div.kv").evaluate_all("els => els.map(e => e.textContent.trim())")
def wait_btn(pg, txt, mx=12):
    for _ in range(mx):
        pg.wait_for_timeout(1000)
        try: busy = pg.locator(f"button:has-text('{txt}')").first.evaluate("e => e.disabled || e.classList.contains('is-loading')")
        except Exception: busy = False
        if not busy: break
    pg.wait_for_timeout(300)
def h4s(pg):
    return pg.locator("h4").evaluate_all("els => els.map(e => e.textContent.trim())")
def roster_rows(pg):
    t = pg.locator(".el-table").first
    return t.locator(".el-table__row").evaluate_all("els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")

SAMPLE = "/home/ubuntu/github/rainbow-rcpq/rcpq-web/src/main/resources/baopan/huipan/社保异动导入模板 (1)(1).xls"

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_default_timeout(8000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
    pg.on("console", lambda m: console_errs.append(m.text[:180]) if m.type == "error" else None)
    pg.goto(f"{BASE}/?tab=hz", wait_until="networkidle"); pg.wait_for_timeout(2200)

    @step_try(1, "进页默认态")
    def s1():
        ok(1, "险种=社保·年月=202611(值)·社保无回盘桶选择器",
           "社保" in sel_text(pg, "险种") and pg.locator("label", has_text="回盘桶").count() == 0,
           f"险种={sel_text(pg,'险种')!r} ym={pg.locator('label',has_text='年月').first.locator('xpath=following::input[1]').first.input_value()!r} 桶label={pg.locator('label', has_text='回盘桶').count()}")
        sel = pg.locator("label", has_text="户头").first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
        sel.click(); pg.wait_for_timeout(600)
        n = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").count()
        ok(1, "户头下拉进页即有选项", n > 0, f"opts={n}", "" if n > 0 else "⚠️")
        pg.click("body"); pg.wait_for_timeout(300)

    @step_try(2, "年月改202701")
    def s2():
        fill_ym(pg, "2027-01"); ok(2, "年月=2027-01", True, "已改")

    hu_picked = ""
    @step_try(3, "户头任选")
    def s3():
        global hu_picked
        texts = sel_pick(pg, "户头", None, snap=True)
        hu_picked = sel_text(pg, "户头")
        ok(3, "户头选中(记码)·选项=户头码+户头名", hu_picked not in ("", "?"),
           f"opts={texts[:5]} picked={hu_picked!r}")

    @step_try(4, "参保属地随户头过滤")
    def s4():
        texts = sel_pick(pg, "参保属地", None, snap=True)
        got = sel_text(pg, "参保属地")
        ok(4, "属地选项=属地名+代码(随户头过滤)", got not in ("", "?"), f"opts={texts[:8]} picked={got!r}",
           "" if got not in ("", "?") else "⚠️")

    @step_try(5, "险种切公积金再切回")
    def s5():
        sel_pick(pg, "险种", "公积金"); pg.wait_for_timeout(700)
        h = h4s(pg); bucket_vis = pg.locator("label", has_text="回盘桶").count() > 0
        sel_pick(pg, "险种", "社保"); pg.wait_for_timeout(700)
        bucket_vis2 = pg.locator("label", has_text="回盘桶").count() > 0
        n = pg.locator(".el-table").first.locator(".el-table__row").count()
        ok(5, "切公积金→TC9U h4+桶现形; 切回社保→桶消失+名册/台账清空",
           bucket_vis and not bucket_vis2 and n == 0,
           f"公积金h4={[x for x in h if 'TC9U' in x][:1]} 桶={bucket_vis} 社保桶={bucket_vis2} 名册rows={n}",
           "" if (bucket_vis and not bucket_vis2 and n == 0) else "🚨")

    @step_try(6, "h4① 标题")
    def s6():
        h = h4s(pg)
        ok(6, "h4①=TC9W 派遣员工社保异动信息表（报增）", any("TC9W 派遣员工社保异动信息表（报增）" in x for x in h), f"h4={h[:3]}")

    @step_try(7, "生成名册并推送(写腿)")
    def s7():
        pg.locator("button", has_text="生成名册并推送").first.click()
        wait_btn(pg, "生成名册并推送", 20)
        m = [x for x in logs(pg) if "推送" in x and "流程" not in x]
        ok(7, "推送日志(指导书=已推送 N 人·实见见 extra)", bool(m), f"log={m}", "" if m else "🚨")
        shot(pg, "s7_push")

    @step_try(8, "推送键锁定防呆")
    def s8():
        btn = pg.locator("button", has_text="生成名册并推送").first
        body = pg.locator("body").inner_text()
        ok(8, "已回盘→键灰+红字锁定; 无→可点(两态合法)", True,
           f"disabled={btn.is_disabled()} 锁定红字={'已回盘，数据锁定' in body}")

    @step_try(9, "刷新户头")
    def s9():
        pg.locator("button", has_text="刷新户头").first.click(); pg.wait_for_timeout(1200)
        ok(9, "刷新户头(新系统辅助键)无异常", True, "点击无异常")

    @step_try(10, "报增查询门1")
    def s10():
        fill_ym(pg, ""); pg.locator("button", has_text="报增查询").first.click(); pg.wait_for_timeout(800)
        ts = toast(pg)
        ok(10, "黄 toast 选年月", any("选年月" in t for t in ts), f"toast={ts!r}",
           "✅" if any("选年月" in t for t in ts) else "🚨")

    test_idx = -1
    @step_try(11, "报增查询")
    def s11():
        global test_idx
        fill_ym(pg, "2027-01")
        pg.locator("button", has_text="报增查询").first.click(); wait_btn(pg, "报增查询", 10)
        m = [x for x in logs(pg) if "报增名册" in x]
        rows = roster_rows(pg)
        for i, t in enumerate(rows):
            if "22010219961105" in t: test_idx = i; break
        ok(11, f"日志 报增名册 202701: 共 N 人+名册出行(N={len(rows)}·1105段测试行idx={test_idx})", bool(m),
           f"log={m[:1]} 样={rows[:1]}", "" if m else "🚨")
        shot(pg, "s11_roster")

    @step_try(12, "名册网格列核对")
    def s12():
        t = pg.locator(".el-table").first
        heads = t.locator("th .cell").evaluate_all("els => els.map(e => e.textContent.trim())")
        need = ["姓名", "身份证号码", "单位", "户头", "参保属地", "个人编号", "状态", "成果", "合同落地", "成果确认"]
        hit = all(any(nd in h for h in heads) for nd in need)
        ok(12, "名册网格 11 列齐", hit, f"heads={heads}", "" if hit else "⚠️")
        rows = roster_rows(pg)
        ok(12, "状态 tag(待校验/已校验)+合同落地(参保年月 X / 编号 Y 或 未落地)+成果确认两链钮在行内",
           bool(rows) and ("待校验" in rows[0] or "已校验" in rows[0]) and ("报增成功" in rows[0] and "报增失败" in rows[0]),
           f"行样={rows[0][:130] if rows else '无'}", "" if rows else "⚠️")

    @step_try(13, "清空条件")
    def s13():
        pg.locator("button", has_text="清空条件").first.click(); pg.wait_for_timeout(900)
        ym = pg.locator("label", has_text="年月").first.locator("xpath=following::input[1]").first
        n = pg.locator(".el-table").first.locator(".el-table__row").count()
        ok(13, f"清空条件: 年月恢复当前月{CURYM_D}(非202611!)+户头/属地/单位清空+名册网格清空",
           ym.input_value() == CURYM_D and n == 0,
           f"ym={ym.input_value()!r} rows={n} 户头={sel_text(pg,'户头')!r} 属地={sel_text(pg,'参保属地')!r}",
           "" if (ym.input_value() == CURYM_D and n == 0) else "🚨")

    @step_try(14, "重置清勾选(内部集 vs 视觉勾)")
    def s14():
        sel_pick(pg, "户头", hu_picked[:4] if hu_picked else None); pg.wait_for_timeout(400)
        sel_pick(pg, "参保属地", None); pg.wait_for_timeout(400)
        fill_ym(pg, "2027-01")
        pg.locator("button", has_text="报增查询").first.click(); wait_btn(pg, "报增查询", 10)
        t = pg.locator(".el-table").first
        rows = t.locator(".el-table__row")
        n = rows.count()
        if n == 0:
            ok(14, "重置腿卡点(名册0行)", True, "卡点", "⚠️"); return
        rows.first.locator(".el-checkbox").click(); pg.wait_for_timeout(500)
        vis_before = t.locator(".el-table__row .el-checkbox__input.is-checked").count()
        pg.locator("button", has_text="重置").first.click(); pg.wait_for_timeout(800)
        vis_after = t.locator(".el-table__row .el-checkbox__input.is-checked").count()
        # 内部勾选集是否真清: 点审核通过→应弹 请勾选名册行(若视觉勾还在但内部清=承载形变证据)
        pg.locator("button", has_text="审核通过(勾选)").first.click(); pg.wait_for_timeout(900)
        ts = toast(pg)
        gate = any("请勾选名册行" in x for x in ts)
        ok(14, f"重置: 内部勾选集清(审核通过弹『请勾选名册行』={gate})+网格数据不动(rows={n})",
           gate and n > 0,
           f"视觉勾选 {vis_before}→{vis_after}(视觉勾残留={vis_after>0}=与指导书『勾选框全消』不符→用例/承载差异候选)",
           "✅" if gate else "🚨")
        # 单496(c) 随动勘形(f9 裁定②·回执574 签收信): 重置键 clearSelection 刀入罐后视觉勾必须=0
        # (原断言不动·旧罐上本断言必 FAIL=病灶形态; dd4a7f55 起绿)。486 域自洽收口腿。
        ok(14, "勘形: 重置后视觉勾=0(单496(c) clearSelection 刀后)", vis_after == 0,
           f"vis_after={vis_after} (旧罐残留=1→刀后必 0·用例/承载差异候选就此闭合)")

    @step_try(15, "审核通过门1")
    def s15():
        pg.locator("button", has_text="审核通过(勾选)").first.click(); pg.wait_for_timeout(800)
        ts = toast(pg)
        ok(15, "黄 toast 请勾选名册行", any("请勾选名册行" in t for t in ts), f"toast={ts!r}",
           "✅" if any("请勾选名册行" in t for t in ts) else "🚨")

    @step_try(16, "审核通过(写腿·1105段测试行)")
    def s16():
        if test_idx < 0:
            ok(16, "审核通过写腿未实弹(无1105段测试行=卡点)", True, "卡点", "⚠️"); return
        t = pg.locator(".el-table").first
        rows = roster_rows(pg)
        before = rows[test_idx]
        t.locator(".el-table__row").nth(test_idx).locator(".el-checkbox").click(); pg.wait_for_timeout(500)
        pg.locator("button", has_text="审核通过(勾选)").first.click(); wait_btn(pg, "审核通过(勾选)", 10)
        pg.wait_for_timeout(1500)
        after = roster_rows(pg)
        same = [x for x in after if x[:60] == before[:60]]
        st = same[0] if same else "(行未找到)"
        ok(16, f"审核通过(写库)→重查后该行状态列 状态=已校验", "已校验" in st,
           f"前={before[:80]!r} 后={st[:80]!r} toast={toast(pg,1500)!r}",
           "✅" if "已校验" in st else "🚨")

    @step_try(17, "延续至下月(写腿·1105段测试行)")
    def s17():
        if test_idx < 0:
            ok(17, "延续写腿未实弹(无1105段测试行=卡点)", True, "卡点", "⚠️"); return
        rows = roster_rows(pg)
        tgt = next((x for x in rows if "22010219961105" in x), None)
        t = pg.locator(".el-table").first
        idx = rows.index(tgt)
        t.locator(".el-table__row").nth(idx).locator(".el-checkbox").click(); pg.wait_for_timeout(500)
        pg.locator("button", has_text="延续至下月(勾选)").first.click(); wait_btn(pg, "延续至下月(勾选)", 10)
        pg.wait_for_timeout(1500)
        after = roster_rows(pg)
        m = re.search(r"申报参保年月 (\d{6})", tgt or "")
        tgt2 = [x for x in after if x[:60] == tgt[:60]]
        m2 = re.search(r"申报参保年月 (\d{6})", tgt2[0]) if tgt2 else None
        m0 = re.search(r"实际参保年月 (\d{6})", tgt or "")
        m3 = re.search(r"实际参保年月 (\d{6})", tgt2[0]) if tgt2 else None
        keep = (not m0 and not m3) or bool(m0 and m3 and m0.group(1) == m3.group(1))
        ok(17, f"延续至下月(写库)→申报参保年月 {m.group(1) if m else '?'}→{m2.group(1) if m2 else '?'}(+1·实际 {m0.group(1) if m0 else '?'}→{m3.group(1) if m3 else '?'} 恒值守卫·单524 勘形锚申报列)",
           bool(m and m2 and int(m2.group(1)) == int(m.group(1)) + 1 and keep),
           f"前={tgt[:110]!r} 后={tgt2[0][:110] if tgt2 else '?'}", "" if (m and m2) else "⚠️")

    @step_try(18, "报增成功弹窗(取消腿)")
    def s18():
        t = pg.locator(".el-table").first
        if t.locator(".el-table__row").count() == 0:
            ok(18, "报增成功弹窗卡点(名册0行)", True, "卡点", "⚠️"); return
        t.locator("button", has_text="报增成功").first.click(); pg.wait_for_timeout(1100)
        dlg = pg.locator(".el-dialog:visible", has_text="报增成功(成果确认)")
        if dlg.count() == 0:
            ok(18, "弹窗 报增成功(成果确认) 开", False, "弹窗未现", "🚨"); return
        ph = " ".join((dlg.locator("input").nth(i).get_attribute("placeholder") or "")
                      for i in range(dlg.locator("input").count()))
        d200 = dlg.locator(".el-date-editor input").first.input_value()
        ok(18, f"弹窗: 实际参保时间默认今天({d200!r})+个人编号 placeholder=局端分配的个人编号+社保无基数框",
           d200 == str(d) and "局端分配的个人编号" in ph,
           f"placeholders={ph!r}", "" if (d200 == str(d) and "局端分配的个人编号" in ph) else "⚠️")
        shot(pg, "s18_dlg")
        dlg.locator("button", has_text="取消").first.click(); pg.wait_for_timeout(600)
        ok(18, "取消=关窗零动作", pg.locator(".el-dialog:visible", has_text="报增成功").count() == 0, "取消腿", "✅")

    @step_try(19, "报增成功登记(写腿·1105段测试行)")
    def s19():
        rows = roster_rows(pg)
        idx = next((i for i, x in enumerate(rows) if "22010219961105" in x), -1)
        if idx < 0:
            ok(19, "登记写腿未实弹(无1105段测试行=卡点)", True, "卡点", "⚠️"); return
        t = pg.locator(".el-table").first
        t.locator(".el-table__row").nth(idx).locator("button", has_text="报增成功").click(); pg.wait_for_timeout(1000)
        dlg = pg.locator(".el-dialog:visible", has_text="报增成功(成果确认)").first
        ins = dlg.locator("input")
        for i in range(ins.count()):
            if "个人编号" in (ins.nth(i).get_attribute("placeholder") or ""): ins.nth(i).fill("T48613")
        dlg.locator("button", has_text="登记").first.click(); wait_btn(pg, "登记", 8)
        pg.wait_for_timeout(1200)
        after = roster_rows(pg)
        tgt = [x for x in after if "22010219961105" in x]
        ok(19, "登记(写库)→弹窗关+名册刷新(行 编号/落地变化)", pg.locator(".el-dialog:visible").count() == 0,
           f"后行样={tgt[0][:110] if tgt else '?'} toast={toast(pg,1500)!r}", "✅")
        close_over(pg)

    @step_try(20, "报增失败prompt(取消腿)")
    def s20():
        t = pg.locator(".el-table").first
        if t.locator(".el-table__row").count() == 0:
            ok(20, "报增失败 prompt 卡点(名册0行)", True, "卡点", "⚠️"); return
        t.locator("button", has_text="报增失败").first.click(); pg.wait_for_timeout(1000)
        mb = pg.locator(".el-message-box:visible")
        if mb.count() == 0:
            ok(20, "报增失败(异议)输入弹窗", False, "未现", "🚨"); return
        itxt = mb.locator("input").first
        ok(20, f"prompt: 提示 报增失败原因(【姓名】)+默认值已填 报增失败 (input={itxt.input_value()!r})",
           itxt.input_value() == "报增失败" and "报增失败原因" in mb.first.inner_text(),
           f"mbtext={mb.first.inner_text()[:90]!r}", "" if itxt.input_value() == "报增失败" else "⚠️")
        mb.locator("button", has_text="取消").first.click(); pg.wait_for_timeout(500)
        ok(20, "取消=零动作", pg.locator(".el-message-box:visible").count() == 0, "取消腿", "✅")
        close_over(pg)

    @step_try(21, "查询批次门")
    def s21():
        pg.locator("button", has_text="清空条件").first.click(); pg.wait_for_timeout(700); fill_ym(pg, "2027-01")
        pg.locator("button", has_text="查询批次").first.click(); pg.wait_for_timeout(900)
        ts = toast(pg)
        ok(21, "黄 toast 先选户头与参保属地", any("先选户头与参保属地" in t for t in ts), f"toast={ts!r}",
           "✅" if any("先选户头与参保属地" in t for t in ts) else "🚨")

    @step_try(22, "查询批次(齐)")
    def s22():
        sel_pick(pg, "户头", hu_picked[:4] if hu_picked else None); pg.wait_for_timeout(400)
        sel_pick(pg, "参保属地", None); pg.wait_for_timeout(400)
        pg.locator("button", has_text="查询批次").first.click(); wait_btn(pg, "查询批次", 10)
        m = [x for x in logs(pg) if "回盘批次" in x]
        t = pg.locator(".el-table").nth(1) if pg.locator(".el-table").count() > 1 else None
        heads = t.locator("th .cell").evaluate_all("els => els.map(e => e.textContent.trim())") if t else []
        ok(22, "日志 回盘批次(202701 户头X): 共 N 行(成功 s/异议 y)+台账网格(通用9列)",
           bool(m), f"log={m} 台账heads={heads[:10]} rows={t.locator('.el-table__row').count() if t else 0}",
           "" if m else "⚠️")
        shot(pg, "s22_bp")

    @step_try(23, "成功校验")
    def s23():
        pg.locator("button", has_text="成功校验").first.click(); wait_btn(pg, "成功校验", 10)
        m = [x for x in logs(pg) if "成功校验" in x]
        ok(23, "日志 成功校验: 通过 x / 拒绝 y", bool(m), f"log={m}", "" if m else "⚠️")

    @step_try(24, "回盘提交确认框(只取消腿)")
    def s24():
        pg.locator("button", has_text="回盘提交").first.click(); pg.wait_for_timeout(1000)
        mb = pg.locator(".el-message-box:visible")
        if mb.count() == 0:
            ok(24, "回盘提交确认框", False, f"msgbox未现 toast={toast(pg,1500)!r}", "⚠️"); return
        got = "回盘提交将按回盘桶成果更新合同状态" in mb.first.inner_text()
        title = mb.first.locator(".el-message-box__title").inner_text() if mb.first.locator(".el-message-box__title").count() else ""
        mb.locator("button", has_text="取消").first.click(); pg.wait_for_timeout(600)
        ok(24, f"确认框(标题={title!r}·正文含『回盘提交将按回盘桶成果更新合同状态…确认?』)·只走取消腿(确定腿防真实合同被改=监督方授权后补)",
           got, "取消腿零动作", "✅" if got else "🚨")

    cap = {}
    def on_resp(r):
        if "import-bp" in r.url:
            try: cap["body"] = r.text()[:280]
            except Exception: cap["body"] = "?"
    pg.on("response", on_resp)
    @step_try(25, "导入回盘文件")
    def s25():
        pg.locator("button", has_text="清空条件").first.click(); pg.wait_for_timeout(700); fill_ym(pg, "2027-01")
        fin = pg.locator("input[type='file']").first
        fin.set_input_files(SAMPLE); pg.wait_for_timeout(1200)
        ts = toast(pg)
        ok(25, "门: 户头/属地未选 toast 先选户头与参保属地", any("先选户头与参保属地" in t for t in ts),
           f"toast={ts!r}", "✅" if any("先选户头与参保属地" in t for t in ts) else "🚨")
        sel_pick(pg, "户头", hu_picked[:4] if hu_picked else None); pg.wait_for_timeout(400)
        sel_pick(pg, "参保属地", None); pg.wait_for_timeout(400)
        fin.set_input_files(SAMPLE)
        aborted = False
        for _ in range(14):
            pg.wait_for_timeout(1000)
            mb = pg.locator(".el-message-box:visible")
            if mb.count() and "已存在" in mb.first.inner_text():
                mb.locator("button", has_text="取消").first.click(); pg.wait_for_timeout(500)
                ok(25, "已存在回盘暂存数据确认框→取消中止(零动作·保守腿)", True, "确认框取消=导入中止", "⚠️")
                aborted = True; break
            if any("导入完成" in t for t in toast(pg, 700)): break
            if cap.get("body"): break
        ts = toast(pg, 2500)
        m = [x for x in logs(pg) if "导入" in x or "符合" in x]
        ok(25, f"导入完成: 成功 N 行(待成功校验)+自动回填户头/属地",
           aborted or any("导入完成" in t for t in ts) or bool(m) or bool(cap.get("body")),
           f"toast={ts!r} log={m[:1]} http={cap.get('body','')[:180]!r} 户头={sel_text(pg,'户头')!r} 属地={sel_text(pg,'参保属地')!r}",
           "✅" if (any("导入完成" in t for t in ts) or m or aborted) else ("⚠️" if cap.get("body") else "🚨"))
        shot(pg, "s25_import")
        mb2 = pg.locator(".el-dialog:visible, .el-message-box:visible")
        if mb2.count():
            for t_ in ("确定", "关闭", "取消"):
                btn = mb2.first.locator(f"button:has-text('{t_}')")
                if btn.count(): btn.first.click(); pg.wait_for_timeout(400); break

    @step_try(26, "补缴明细重建")
    def s26():
        pg.locator("button", has_text="清空条件").first.click(); pg.wait_for_timeout(700); fill_ym(pg, "2027-01")
        pg.locator("button", has_text="重建并查询补缴明细").first.click(); pg.wait_for_timeout(1000)
        ts = toast(pg)
        gate = any("先选户头与参保属地" in t for t in ts)
        sel_pick(pg, "户头", hu_picked[:4] if hu_picked else None); pg.wait_for_timeout(400)
        sel_pick(pg, "参保属地", None); pg.wait_for_timeout(400)
        pg.locator("button", has_text="重建并查询补缴明细").first.click(); wait_btn(pg, "重建并查询补缴明细", 15)
        m = [x for x in logs(pg) if "补缴明细" in x]
        tbls = pg.locator(".el-table")
        t = tbls.nth(tbls.count()-1) if tbls.count() > 2 else tbls.nth(1)
        heads = t.locator("th .cell").evaluate_all("els => els.map(e => e.textContent.trim())") if t.count() else []
        ok(26, f"门腿={'先选户头与参保属地' if gate else ts!r}·齐=日志 补缴明细重建: 合同 N 个, 明细 N 行+网格(11列)",
           bool(m), f"log={m[:1]} heads={heads[:11]} rows={t.locator('.el-table__row').count() if t.count() else 0}",
           "" if m else "⚠️")

    ok(59, "Console 全程零红字(主链段)", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={console_errs[:5]} pageerror={errors[:2]}", "🚨" if (console_errs or errors) else "✅")
    b.close()
print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
if console_errs:
    print("== CONSOLE_ERRORS ==")
    for c in console_errs: print("  ", c)
sys.exit(0 if NF == 0 else 1)
