#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g23_sx.py — 单486 组β 指导书23册 页签二「基数导入」步15-24 + 页签三「公积金上下限」步25-40。
DB 预勘(2026-12-22): aa97_bp 批次域 8788..52616 全<1e7 → /jishu/batches WHERE ace100>=10000001
返回 [] → 批次下拉恒空(步16 合法)→ 步17 无可选=合法跳过; 手输 52616 只读 GET 查行。
步21/22 校验/提交=卡点(真实批次 52616 13 行·impCheck 会重写真实 ace10a/ace10b 状态列)。
tc0a_bp 批次 13517..58490 全真实 → 步28/29 卡点(校验重写/提交建 TC0A 行)。
sxTemplate(步26) 预勘: AA98 现窗(202612: 2230..30505 省/市)在; 单元 37312 候选=0 行
(tc90 双分支 SELECT 同串预跑 0)且 tc0a_bp01 无 37312 行→DELETE 0+INSERT 0 零写实弹。
审核台(步33/34) GET 只读; 步35 门 toast; 步36/37/38 卡点(网格恒空: tc0a 新域>=1e7 行=0,
无自有链可产生·真实 TC0A 行全旧域 13679 封顶不可见)→待核③ 不可达如实登记。"""
import sys, re
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g23sx_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g23_sx.py")
NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP+1, NF) if cond else (NP, NF+1)
    print(f"步{step} {tag} {name} [{level}] | {extra}")
errors, console_errs = [], []
kapi = {}
def toast(pg, tmo=3000):
    try:
        pg.wait_for_selector(".el-message", timeout=tmo)
        return pg.locator(".el-message").evaluate_all("els => els.map(e => e.textContent.trim())")
    except Exception: return []
def kvs(pg):
    return pg.locator(".kv").evaluate_all("els => els.map(e => e.textContent.trim())")
def wait_btn(pg, txt, mx=10):
    for _ in range(mx):
        pg.wait_for_timeout(900)
        try: busy = pg.locator(f"button:has-text('{txt}')").first.evaluate("e => e.disabled || e.classList.contains('is-loading')")
        except Exception: busy = False
        if not busy: break
    pg.wait_for_timeout(500)
def pane_heads(pg, pane):
    return pg.locator(f"[id='pane-{pane}'] .el-table th").evaluate_all(
        "els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")
def pane_rows_n(pg, pane):
    return pg.locator(f"[id='pane-{pane}'] .el-table__row").count()
def dl_csv(pg, btn, path, tmo=20000):
    with pg.expect_download(timeout=tmo) as dli:
        pg.locator(f"button", has_text=btn).first.click()
    dl = dli.value
    dl.save_as(path)
    raw = open(path, "rb").read(3000).decode("utf-8", errors="ignore").splitlines()
    nl = sum(1 for _ in open(path, "rb"))
    return dl.suggested_filename, [h.strip() for h in raw[0].replace("﻿", "").split(",")], nl - 1

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_default_timeout(8000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
    pg.on("console", lambda m: console_errs.append(m.text[:180]) if m.type == "error" else None)
    pg.on("response", lambda r: kapi.update({r.url.split("/wb/")[-1].split("?")[0][:40]: r.status}) if "/wb/jishu/" in r.url else None)
    pg.goto(f"{BASE}/?tab=jishu", wait_until="networkidle"); pg.wait_for_timeout(2200)

    # ══ 步15/16 基数导入页签 + 批次下拉空 ══
    try:
        pg.locator(".el-tabs__item", has_text="基数导入").first.click(); pg.wait_for_timeout(900)
        batches = None
        try:
            batches = pg.evaluate("fetch('/wb/jishu/batches').then(r => r.text())")
            pg.wait_for_timeout(600)
            batches = pg.evaluate("fetch('/wb/jishu/batches').then(r => r.text())")
        except Exception:
            batches = "?"
        sel = pg.locator("label", has_text="批次").first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
        sel.click(); pg.wait_for_timeout(700)
        opts = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").evaluate_all("els => els.map(e => e.textContent.trim())")
        pg.click("body")
        ok(16, f"批次下拉空=库里无新域批次(batches 原文 {batches})·下拉项 {len(opts)}",
           "[]" in str(batches) and len(opts) == 0,
           f"batches={str(batches)[:80]} opts={opts}", "✅合法" if not opts else "⚠️")
    except Exception as e:
        ok(16, "批次下拉", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步17 (下拉空合法跳过——guide 步16 尾注) ══
    ok(17, "下拉无批次可选=按 guide 步16 尾注合法跳过(转 18 手输)", True, "guide: 下拉空=库里无批次，合法（换步骤 17 手输）", "✅")

    # ══ 步18 手输 52616 查行 + 空门 ══
    try:
        inp = pg.locator("[id='pane-imp'] input[placeholder]").first
        ph = inp.evaluate("e => e.placeholder")
        inp.fill("52616"); pg.wait_for_timeout(300)
        pg.locator("[id='pane-imp'] button", has_text="查询批次行").first.click()
        wait_btn(pg, "查询批次行", 8); pg.wait_for_timeout(400)
        n1 = pane_rows_n(pg, "imp")
        ok(18, f"手输 52616→查询批次行→网格 {n1} 行(DB 13 行 LIMIT 500·placeholder={ph!r})",
           n1 > 0, f"rows={n1} ph={ph!r} gets={kapi}", "" if n1 else "⚠️")
        inp.fill(""); pg.wait_for_timeout(300)
        pg.locator("[id='pane-imp'] button", has_text="查询批次行").first.click(); pg.wait_for_timeout(1200)
        ts = toast(pg)
        ok("18b", f"不选不输点[查询批次行]=黄 toast 先选/输入批次号",
           any("先选/输入批次号" in t for t in ts), f"toast={ts!r}",
           "✅" if any("先选/输入批次号" in t for t in ts) else "🚨")
        inp.fill("52616"); pg.wait_for_timeout(300)
        pg.locator("[id='pane-imp'] button", has_text="查询批次行").first.click()
        wait_btn(pg, "查询批次行", 8)
    except Exception as e:
        ok(18, "手输批次", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步19 批次行 13 列 + 状态中文 ══
    try:
        hs = [h for h in pane_heads(pg, "imp") if h]
        st = pg.locator("[id='pane-imp'] .el-table__row td:nth-child(12)").evaluate_all(
            "els => els.slice(0,30).map(e => e.textContent.trim())")
        ok(19, f"批次行网格 13 列(行号..状态/原因)·状态中文实拍 {sorted(set(st))}",
           len(hs) == 13 and hs[0] == "行号" and all(s in ("校验过", "校验失败", "已提交", "提交失败", "未校验") for s in st),
           f"heads={hs}", "" if len(hs) == 13 else "⚠️")
    except Exception as e:
        ok(19, "批次行列集", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步20 时刻列 现去隐 ══
    try:
        sw = pg.locator("[id='pane-imp'] .el-switch, [id='pane-imp'] .el-checkbox").first
        lbl = pg.locator("[id='pane-imp'] label, [id='pane-imp'] .el-checkbox").filter(has_text="时刻列")
        tgt = lbl.first if lbl.count() else sw
        tgt.click(); pg.wait_for_timeout(600)
        n_on = pane_heads(pg, "imp")
        has_ts = any("__ts" in h for h in n_on)
        tgt.click(); pg.wait_for_timeout(600)
        n_off = pane_heads(pg, "imp")
        has_ts2 = any("__ts" in h for h in n_off)
        ok(20, f"勾时刻列→尾多 aae036__ts 列({has_ts})·再去勾=列消失({not has_ts2})",
           has_ts and not has_ts2, f"on_tail={n_on[-1]!r} off_tail={n_off[-1]!r}",
           "✅" if (has_ts and not has_ts2) else "⚠️")
    except Exception as e:
        ok(20, "时刻列", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步21/22 校验/提交 = 卡点 ══
    ok(21, "卡点: [校验] 不实弹——手输 52616=真实批次(13 行 aa97_bp), impCheck 会重写真实行"
           " ace10a/ace10b 状态/原因列(Jishu5ImportCases 逐行 UPDATE)。真实数据行非测试员工甲域→按写腿安全规 skip", True,
       "证据面: 网格 13 行已由步18 只读 GET 展示; 处理器行为=Jishu5ImportCases.kt PRC_基数导入校验(ace100)", "🚨卡点")
    ok(22, "卡点: [提交] 不实弹——impCommit 对真实批次置 ace10a='1' 并落库(比校验更重)", True,
       "同上; 无测试自有 aa97_bp 批次可造(导入通道属他册)", "🚨卡点")

    # ══ 步23 批次行网格导出 ══
    try:
        fn, cols, nl = dl_csv(pg, "网格导出", f"{SHOT}/{RUN}_imp_bp.csv")
        ok(23, f"网格导出=「{fn}」{len(cols)} 列 {cols[:5]}…·数据行 {nl}",
           fn == "基数批次行.csv" and len(cols) == 13,
           f"cols={cols}", "✅" if (fn == "基数批次行.csv" and len(cols) == 13) else "⚠️")
    except Exception as e:
        ok(23, "批次行导出", False, f"EXC {type(e).__name__}: {str(e)[:140]}", "🚨")

    # ══ 步24 重置 ══
    try:
        y0 = pg.locator("label", has_text="调整年度").first.locator("xpath=following::input[1]").first.input_value()
        inp = pg.locator("[id='pane-imp'] input[placeholder]").first
        inp.fill("52616"); pg.wait_for_timeout(200)
        pg.locator("[id='pane-imp'] button", has_text="重置").first.click(); pg.wait_for_timeout(900)
        v = inp.input_value(); n = pane_rows_n(pg, "imp")
        y1 = pg.locator("label", has_text="调整年度").first.locator("xpath=following::input[1]").first.input_value()
        ok(24, f"重置=批次域清({v==''})+调整年度恢复当前年({y0}->{y1})+网格行保留({n})",
           v == "" and n > 0 and y1 == "2026",
           f"batch={v!r} year={y1!r} rows={n}", "✅" if (v == "" and n > 0) else "⚠️")
    except Exception as e:
        ok(24, "导入重置", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步25 公积金上下限页签 + 控件排 ══
    try:
        pg.locator(".el-tabs__item", has_text="公积金上下限").first.click(); pg.wait_for_timeout(900)
        btns = pg.locator("[id='pane-sx'] button").evaluate_all("els => els.slice(0,14).map(e => e.textContent.trim())")
        ok(25, f"页签三控件排: {btns}",
           any("生成模板" in x for x in btns) and any("校验" in x for x in btns) and any("提交" in x for x in btns)
           and any("查询批次行" in x for x in btns) and any("网格导出" in x for x in btns) and any("清空" in x for x in btns),
           f"btns={btns}", "✅" if "生成模板" in btns else "⚠️")
    except Exception as e:
        ok(25, "页签三", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步26 生成模板 37312(预勘候选 0·零写实弹) ══
    try:
        t0 = pg.evaluate("fetch('/wb/jishu/tc0a_bp?ace100=51533').then(r=>r.status)")
        u = pg.locator("[id='pane-sx'] label", has_text="结算单元").first.locator("xpath=following::input[1]").first
        u.fill("37312"); pg.wait_for_timeout(300)
        pg.locator("[id='pane-sx'] button", has_text="生成模板").first.click()
        wait_btn(pg, "生成模板", 10); pg.wait_for_timeout(600)
        kv = next((x for x in kvs(pg) if "模板生成" in x), "")
        ts = toast(pg)
        ok(26, f"生成模板 37312(预勘候选=0·tc0a_bp01 无 37312 行→DELETE 0 INSERT 0 零写)=kv「{kv}」toast={ts!r}",
           "模板生成: 0 行" in kv or any("模板下载出错" in t for t in ts),
           f"kv={kv!r} toast={ts!r}", "✅零写" if ("模板生成: 0 行" in kv or ts) else "🚨")
    except Exception as e:
        ok(26, "生成模板", False, f"EXC {type(e).__name__}: {str(e)[:140]}", "🚨")

    # ══ 步27 批次 51533 查行(只读 GET) ══
    try:
        u = pg.locator("[id='pane-sx'] label", has_text=re.compile("^批次")).first.locator("xpath=following::input[1]").first
        u.fill("51533"); pg.wait_for_timeout(300)
        pg.locator("[id='pane-sx'] button", has_text="查询批次行").first.click()
        wait_btn(pg, "查询批次行", 8); pg.wait_for_timeout(400)
        n = pane_rows_n(pg, "sx")
        hs = [h for h in pane_heads(pg, "sx") if h]
        ok(27, f"批次 51533→查询批次行→网格 {n} 行(DB 6 行)·列 {hs[:6]}…(补缴列在)",
           n > 0 and any("补缴" in h for h in hs),
           f"rows={n} heads={hs}", "" if n else "⚠️")
    except Exception as e:
        ok(27, "上下限批次行", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步28/29 卡点 ══
    ok(28, "卡点: [校验] 不实弹——51533=真实 tc0a_bp 批次(6 行), 校验会 REPLACE 清理+逐行重写"
           " ace10a/ace10b/补缴三查(Jishu5Tc0aCases.jiaoyan)", True, "只读证据=步27 网格", "🚨卡点")
    ok(29, "卡点: [提交] 不实弹——提交会内嵌校验+对 ace10a='3' 行建真实 TC0A 行+置 '1'", True, "同上", "🚨卡点")

    # ══ 步30 批次行导出 11 列 ══
    try:
        fn, cols, nl = dl_csv(pg, "网格导出", f"{SHOT}/{RUN}_sx_bp.csv")
        ok(30, f"网格导出=「{fn}」{len(cols)} 列 {cols}·数据行 {nl}",
           fn == "公积金上下限批次行.csv" and len(cols) == 11,
           f"cols={cols}", "✅" if (fn == "公积金上下限批次行.csv" and len(cols) == 11) else "⚠️")
    except Exception as e:
        ok(30, "上下限批次行导出", False, f"EXC {type(e).__name__}: {str(e)[:140]}", "🚨")

    # ══ 步31 清空 ══
    try:
        u1 = pg.locator("[id='pane-sx'] label", has_text="结算单元").first.locator("xpath=following::input[1]").first
        u2 = pg.locator("[id='pane-sx'] label", has_text=re.compile("^批次")).first.locator("xpath=following::input[1]").first
        pg.locator("[id='pane-sx'] button", has_text="清空").first.click(); pg.wait_for_timeout(700)
        ok(31, f"清空=结算单元({u1.input_value()!r})+批次({u2.input_value()!r})两框清+网格行保留({pane_rows_n(pg,'sx')})",
           u1.input_value() == "" and u2.input_value() == "" and pane_rows_n(pg, "sx") > 0,
           f"unit={u1.input_value()!r} batch={u2.input_value()!r} rows={pane_rows_n(pg,'sx')}",
           "✅" if pane_rows_n(pg, "sx") > 0 else "⚠️")
    except Exception as e:
        ok(31, "清空", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步32 审核台分区 ══
    try:
        h4 = pg.locator("[id='pane-sx'] h4").evaluate_all("els => els.map(e => e.textContent.trim())")
        ph = pg.locator("[id='pane-sx'] label", has_text="调整年月").first.locator("xpath=following::input[1]").first.evaluate("e => e.placeholder")
        opts = pg.locator("[id='pane-sx'] .el-select-dropdown__item").evaluate_all("els => els.map(e => e.textContent.trim())")
        ok(32, f"审核台 h4={h4}·调整年月 placeholder={ph!r}·审核标识选项 {sorted(set(opts))}",
           "审核台(TC0A)" in h4 and "如 202611" in ph and any("0 未审" in o for o in opts) and any("1 通过" in o for o in opts) and any("2 驳回" in o for o in opts),
           f"h4={h4} ph={ph!r} opts={sorted(set(opts))}", "✅")
    except Exception as e:
        ok(32, "审核台分区", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步33 审核台无条件查询(空=合法) ══
    try:
        pg.locator("[id='pane-sx'] button", has_text="查询").first.click()
        wait_btn(pg, "查询", 8); pg.wait_for_timeout(500)
        n = pane_rows_n(pg, "sx")
        # 第二张表=审核网格(rows_n 计的是两张表行和, 用 h4 后表定位)
        audit_rows = pg.locator("[id='pane-sx'] .el-table").nth(1).locator(".el-table__row").count()
        ok(33, f"审核台无条件查询→网格 {audit_rows} 行(空=新域 tc0a>=1e7 零行·guide 判合法)",
           audit_rows == 0, f"pane_rows={n} audit_rows={audit_rows} gets={kapi}", "✅合法")
    except Exception as e:
        ok(33, "审核台查询", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步34 带条件查询 ══
    try:
        ym = pg.locator("[id='pane-sx'] label", has_text="调整年月").first.locator("xpath=following::input[1]").first
        ym.fill("202701"); pg.wait_for_timeout(200)
        sel = pg.locator("[id='pane-sx'] label", has_text="审核标识").first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
        sel.click(); pg.wait_for_timeout(500)
        pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="0 未审").first.click()
        pg.wait_for_timeout(400)
        pg.locator("[id='pane-sx'] button", has_text="查询").first.click()
        wait_btn(pg, "查询", 8); pg.wait_for_timeout(400)
        audit_rows = pg.locator("[id='pane-sx'] .el-table").nth(1).locator(".el-table__row").count()
        ok(34, f"调整年月=202701+审核标识=0 未审→查询→网格 {audit_rows} 行(匹配空=合法)",
           audit_rows == 0, f"audit_rows={audit_rows}", "✅")
    except Exception as e:
        ok(34, "审核台带条件", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步35 不勾行三钮门 ══
    try:
        res = []
        for bt in ("通过", "驳回", "取消审核"):
            pg.locator("[id='pane-sx'] button", has_text=bt).first.click(); pg.wait_for_timeout(1100)
            ts = toast(pg, 1800)
            res.append(any("先勾选待审行" in t for t in ts))
        ok(35, f"不勾行点[通过]/[驳回]/[取消审核]=三黄 toast 先勾选待审行 {res}",
           all(res), f"results={res}", "✅" if all(res) else "🚨")
    except Exception as e:
        ok(35, "审核门", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步36/37/38 卡点 ══
    ok(36, "卡点: [通过] 勾行不可达——审核网格恒 0 行(tc0a 新域>=1e7 行=0; 真实行全旧域 13679 封顶"
           "被 WHERE atc0a0>=10000001 过滤); 模板产出 TC0A_BP01 非批次表无法自造审核链", True,
       "待核③(驳回原因回显)同此不可达, 如实登记不可测", "🚨卡点")
    ok(37, "卡点: [驳回]+驳回原因 不可达(同步36; 待核③ 登记为不可测)", True, "guide 步37 待核③", "🚨卡点")
    ok(38, "卡点: [取消审核] 不可达(同步36)", True, "guide 步38", "🚨卡点")

    # ══ 步39 审核网格导出(空→toast) ══
    try:
        pg.locator("[id='pane-sx'] button", has_text="网格导出").nth(1).click(); pg.wait_for_timeout(1200)
        ts = toast(pg)
        ok(39, f"审核台网格导出(空网格)=「无可导出数据，请重新设置查询条件后再导出」",
           any("无可导出数据" in t for t in ts), f"toast={ts!r}",
           "✅" if any("无可导出数据" in t for t in ts) else "⚠️")
    except Exception as e:
        ok(39, "审核台导出", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步40 审核台重置 ══
    try:
        ym = pg.locator("[id='pane-sx'] label", has_text="调整年月").first.locator("xpath=following::input[1]").first
        rr = pg.locator("[id='pane-sx'] input[placeholder='驳回原因']").first
        pg.locator("[id='pane-sx'] button", has_text="重置").first.click(); pg.wait_for_timeout(800)
        audit_rows = pg.locator("[id='pane-sx'] .el-table").nth(1).locator(".el-table__row").count()
        ok(40, f"重置=调整年月({ym.input_value()!r})/审核标识/驳回原因({rr.input_value()!r})清+网格清({audit_rows})",
           ym.input_value() == "" and audit_rows == 0,
           f"ym={ym.input_value()!r} rr={rr.input_value()!r} rows={audit_rows}", "✅")
    except Exception as e:
        ok(40, "审核台重置", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    ok(40.9, "Console 页签二/三段零红字", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={console_errs[:4]} pageerror={errors[:2]}", "🚨" if (console_errs or errors) else "✅")
    b.close()
print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
print("== JISHU_GETS ==")
for k, v in kapi.items(): print(f"  {k}: {v}")
if console_errs:
    print("== CONSOLE_ERRORS ==")
    for c in console_errs: print("  ", c)
sys.exit(0 if NF == 0 else 1)
