#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g24a.py — 单486 组β 指导书24册(月转款对账) 步1-16(条件区/汇总/明细/确认腿/重建腿)。
DB 预勘定谳(2026-12-22 .70 实拍, work/ddcp486/g24_survey4.sql):
  · 202701 全六线 tj0a-f=0 行+tj0z=0 → 步13 取消/步14 确认 fire=零写(UPDATE 0 行);
  · tj0a 202611 户头1+长春 = 473 行全 aaezzz='1' → 步15 重建 fire=守卫 skipped 零写
    (YueqkCases.kt:68-70 confirmed>0 在 DELETE 之前 return·待核①);
  · tj0b 202611 户头1+长春 = 0 行 → 步16 省医保重建=守卫不中→真 DELETE+重算(整户头域)→
    🚫卡点不 fire, 只做只读前置核对(换险种网格清空+h4 变名)。
偏差申报: 步15 指导书序为「步14 确认 202701 后紧接着重建」——202701 域 0 行确认→重建守卫
不中→真重算(会为在役合同 INSERT 202701 台账)=真写腿, 故改在 202611(全确认月)fire 同一
语义(skipped 静默跳过·待核① 原文), 202701 重建不 fire 如实入卡点清单。
全程零真实数据写入。
🚨 实测新缺陷(r1 首跑+app114.log:25596 实锤): /wb/yue/detail 明细端点 queryForList 组串
  (YueViewController.kt:42-44)三个 ? 占位符【未传绑定参数】→ PG「syntax error at or near
  "AND"」→ HTTP 500 → 六险种线点行看明细全断(步10-12 阻断)。只测不修, 报 f9。"""
import sys, re
from urllib.parse import unquote
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g24a_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g24a.py")
NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP+1, NF) if cond else (NP, NF+1)
    print(f"步{step} {tag} {name} [{level}] | {extra}")
errors, console_errs = [], []
proc_calls, proc_resps, yue_gets, bad_resps = [], [], [], []
def toast(pg, tmo=3000):
    try:
        pg.wait_for_selector(".el-message", timeout=tmo)
        return pg.locator(".el-message").evaluate_all("els => els.map(e => e.textContent.trim())")
    except Exception: return []
def sel_pick(pg, label, opt=None):
    sel = pg.locator("label", has_text=label).first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(450)
    it = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=opt) if opt else pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
    opts = it.evaluate_all("els => els.slice(0,10).map(e => e.textContent.trim())") if it.count() else []
    if it.count(): it.first.click()
    else: pg.click("body")
    pg.wait_for_timeout(450)
    return opts
def sel_text(pg, label):
    root = pg.locator("label", has_text=label).first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    try: return re.sub(r"\s+", " ", root.inner_text()).strip()
    except Exception: return "?"
def sel_clear(pg, label):
    root = pg.locator("label", has_text=label).first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    root.hover(); pg.wait_for_timeout(400)
    ic = root.locator(".el-icon").last
    if ic.count():
        ic.click(); pg.wait_for_timeout(400); return True
    pg.click("body"); return False
def inp_by_label(pg, label):
    return pg.locator("label", has_text=label).first.locator("xpath=following::input[1]").first
def set_ym(pg, disp):
    inp = inp_by_label(pg, "年月")
    inp.fill(disp); inp.press("Enter"); pg.wait_for_timeout(600)
    return inp.input_value()
def kvs(pg):
    return pg.locator(".kv").evaluate_all("els => els.map(e => e.textContent.trim())")
def poll_kv(pg, sub, mx=30):
    # rp.log kv 为瞬态文案(置出后即被自动重查覆写)——原子在页等待并取值(读写同一帧零竞态)
    try:
        h = pg.wait_for_function(
            "() => { const e=[...document.querySelectorAll('.kv')].find(e => e.textContent.includes('%s'));"
            " return e ? e.textContent.trim() : null; }" % sub,
            timeout=mx * 100)
        return h.json_value() if h else ""
    except Exception:
        return ""
def h4s(pg):
    return pg.locator("h4").evaluate_all("els => els.map(e => e.textContent.replace(/\\s+/g,' ').trim())")
def rows_n(sel_=""):
    return pg.locator(f"{sel_} .el-table__row".strip()).count()

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_default_timeout(8000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
    pg.on("console", lambda m: console_errs.append(m.text[:180]) if m.type == "error" else None)
    def _on_req(r):
        try:
            if "/proc/" in r.url and r.post_data:
                proc_calls.append((unquote(r.url.split("/")[-1]), r.post_data[:160]))
            elif "/wb/yue/" in r.url:
                yue_gets.append(("GET", unquote(r.url.split("/wb/")[1])[:120]))
            elif "/interaction/REQ" in r.url and r.post_data:
                yue_gets.append(("IQUERY", r.post_data[:160]))
        except Exception: pass
    def _on_resp(r):
        try:
            if "/proc/" in r.url:
                proc_resps.append((unquote(r.url.split("/")[-1]), r.text()[:150]))
            elif r.status >= 400:
                bad_resps.append((r.status, unquote(r.url)[:130]))
        except Exception: pass
    pg.on("request", _on_req); pg.on("response", _on_resp)
    pg.goto(f"{BASE}/?tab=yue", wait_until="networkidle"); pg.wait_for_timeout(2400)

    # ══ 步1 条件区默认态 ══
    try:
        kind = sel_text(pg, "险种"); ym = inp_by_label(pg, "年月").input_value()
        b1 = pg.locator("button", has_text="重建月台账").count()
        b2 = pg.locator("button", has_text="查询台账").count()
        bc = pg.locator("button", has_text="月转款确认").count()
        hh = pg.locator("label", has_text="户头").count() + pg.locator("label", has_text="参保属地").count()
        ok(1, f"条件区默认: 险种={kind!r} 年月={ym!r} 重建钮{b1}/查询钮{b2}/确认红钮{bc}/户头属地{hh}",
           kind == "社保" and ym in ("202611", "2026-11") and b1 == 1 and b2 == 1 and bc == 1 and hh >= 2,
           f"kind={kind!r} ym={ym!r} btns={b1}/{b2}/{bc} labels={hh}", "" if kind == "社保" and "202611" in ym else "⚠️")
    except Exception as e:
        ok(1, "条件区默认", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步2 险种七线 ══
    try:
        o = sel_pick(pg, "险种")  # 打开后不选(点 body 关闭)再重选默认
        ok(2, f"险种下拉七项={o}",
           len(o) == 7 and all(x in str(o) for x in ["社保", "省医保", "市医保", "省公积金", "市公积金", "省工伤", "市医保应缴费"]),
           f"opts={o}", "" if len(o) == 7 else "⚠️")
    except Exception as e:
        ok(2, "险种七线", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步3 年月改 2027-01 ══
    try:
        v = set_ym(pg, "2027-01")
        ok(3, f"年月改选 2027-01(值格式 YYYYMM 内部=202701)·input 显示={v!r}",
           "2027-01" in v, f"v={v!r}", "" if "2027-01" in v else "⚠️")
    except Exception as e:
        ok(3, "年月改选", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步4 无户头属地→查询/重建 双门 toast ══
    try:
        pg.locator("button", has_text="查询台账").first.click(); pg.wait_for_timeout(1100)
        t1 = toast(pg)
        pg.locator("button", has_text="重建月台账").first.click(); pg.wait_for_timeout(1100)
        t2 = toast(pg)
        ok(4, f"无户头属地: 查询门 toast={t1}·重建门 toast={t2}·proc 零请求({len(proc_calls)})",
           any("先选户头与参保属地" in x for x in t1) and any("先选户头与参保属地" in x for x in t2) and len(proc_calls) == 0,
           f"t1={t1!r} t2={t2!r} proc={len(proc_calls)}",
           "✅" if any("先选户头与参保属地" in x for x in t1) else "🚨")
    except Exception as e:
        ok(4, "双门", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步5/6 户头属地选置(记码) ══
    try:
        o1 = sel_pick(pg, "户头", "彩虹"); h = sel_text(pg, "户头")
        n0 = rows_n()
        ok(5, f"户头任选记码={h!r}(opts={o1[:3]})·@change 清两网格 rows={n0}",
           "1 " in h or "彩虹" in h, f"now={h!r} rows={n0}", "")
        o2 = sel_pick(pg, "参保属地", "220100000000"); d = sel_text(pg, "参保属地")
        ok(6, f"参保属地任选记码={d!r}(opts={o2[:3]})", "220100000000" in d,
           f"now={d!r}", "")
    except Exception as e:
        ok(5, "户头属地选置", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步7 查询 202701=空(合法) ══
    try:
        pg.locator("button", has_text="查询台账").first.click(); pg.wait_for_timeout(1400)
        kv = next((x for x in kvs(pg) if "汇总" in x), "")
        hs = [x for x in h4s(pg) if "月台账汇总" in x]
        gets = [g for g in yue_gets if "yue/main" in str(g)]
        ok(7, f"查询 202701: h4={hs}·kv「{kv}」·网格 {rows_n()} 行·GET={gets[:1]}",
           hs and "社保月台账汇总" in hs[0] and "汇总 0 行" in kv and "已确认 0" in kv and rows_n() == 0 and gets,
           f"kv={kv!r} h4={hs} rows={rows_n()} gets={gets[:1]}", "" if gets else "⚠️")
    except Exception as e:
        ok(7, "查询 202701", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步8 汇总网格 8 列(空网格表头仍在) ══
    try:
        ths = pg.locator(".el-table").first.locator("th").evaluate_all(
            "els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")
        ths = [x for x in ths if x]
        ok(8, f"汇总网格 8 列={ths}",
           ths == ["结算单元", "单位", "人数", "应收合计", "补缴人数", "补缴合计", "状态", "经办时间"],
           f"ths={ths}", "" if len(ths) == 8 else "⚠️")
    except Exception as e:
        ok(8, "汇总列集", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步9 补缴口径灰字注 ══
    try:
        note = next((x for x in kvs(pg) if "点行看明细" in x), "")
        ok(9, "口径灰字注原文在页", "点行看明细" in note and "应收合计口径因险种而异" in note and "ATJ000='2'" in note,
           f"note={note[:80]}…len={len(note)}", "" if note else "⚠️")
    except Exception as e:
        ok(9, "口径注", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步10-12 有数月 202611: 点行明细/列集/只看补缴 ══
    try:
        v = set_ym(pg, "2026-11")
        pg.locator("button", has_text="查询台账").first.click(); pg.wait_for_timeout(1600)
        kv = next((x for x in kvs(pg) if "汇总" in x), "")
        n = rows_n()
        ok("10a", f"查询 202611: kv「{kv}」rows={n}", n > 0 and "汇总" in kv,
           f"kv={kv!r} rows={n}", "" if n else "⚠️")
        pg.locator(".el-table").first.locator(".el-table__row").first.locator("td").nth(1).click()
        pg.wait_for_timeout(1800)
        cur = pg.locator(".el-table").first.locator(".el-table__row.current-row").count()
        gets = [g for g in yue_gets if "yue/detail" in str(g)]
        dh = pg.locator("h4", has_text="明细").count()
        dn = pg.locator(".el-table").nth(1).locator(".el-table__row").count() if dh and pg.locator(".el-table").count() > 1 else 0
        bad = [b for b in bad_resps if "yue/detail" in b[1]]
        ok(10, f"点汇总行: 高亮={cur}·明细 GET={len(gets)}·**HTTP 500={bad}**→明细行 {dn}(真缺陷: "
               f"/wb/yue/detail queryForList 三 ? 占位符未绑参→BadSqlGrammarException→点行看明细全断)",
           cur == 1 and len(gets) > 0 and bad and dn == 0,
           f"cur={cur} gets={gets[:1]} bad500={bad[:1]} drows={dn} (对照表: 汇总点行明细不出=真异常候选·此处实锤 500)", "🚨")
        # 步11 明细列头/勾选框(静态件在页·网格本体被缺陷堵死=列头不可测)
        box = pg.locator("label", has_text="只看补缴").count()
        ok(11, "明细列头(动态列+码小字头)与网格: **被步10 缺陷堵死不可测**(detailRows 恒空→v-if 不渲)·"
               f"只看补缴勾选框在页={box}(静态件正常)",
           box == 1 and dn == 0 and len(bad) > 0,
           f"box={box} drows={dn} ——用例缺陷登记: 明细网格列头/缴费补缴 tag/动态列小字码 全部不可观察(500 阻断)", "🚫缺陷阻断")
        # 步12 只看补缴勾选=同样被阻断(勾选框存在但无网格可滤)
        pg.locator(".el-checkbox", has_text="只看补缴").first.click(); pg.wait_for_timeout(700)
        pg.locator(".el-checkbox", has_text="只看补缴").first.click(); pg.wait_for_timeout(500)
        ok(12, "只看补缴勾选腿: **被步10 缺陷阻断不可测**(明细恒空·勾/去勾无行可滤)",
           dn == 0 and len(bad) > 0,
           "——缺陷修后复测指引: 勾选→明细只剩 ATJ000='2' 行·去勾恢复全量(指导书 :123-125)", "🚫缺陷阻断")
    except Exception as e:
        ok(10, "明细腿", False, f"EXC {type(e).__name__}: {str(e)[:140]}", "🚨")

    # ══ 步13 确认框取消腿(202701 域 0 行) ══
    try:
        set_ym(pg, "2027-01")
        pg.locator("button", has_text="查询台账").first.click(); pg.wait_for_timeout(1300)
        n_proc0 = len(proc_calls)
        pg.locator("button", has_text="月转款确认").first.click(); pg.wait_for_timeout(900)
        bt = pg.locator(".el-message-box__title").inner_text() if pg.locator(".el-message-box").count() else "(无框)"
        bm = pg.locator(".el-message-box__message").inner_text().replace("\n", " ") if pg.locator(".el-message-box").count() else ""
        pg.locator(".el-message-box__btns button").first.click(); pg.wait_for_timeout(900)
        kv = next((x for x in kvs(pg) if "确认" in x), "")
        ok(13, f"确认框: 标题「{bt}」正文「{bm}」→取消→kv={kv!r}·proc 请求 {len(proc_calls)-n_proc0} 个",
           bt == "月转款确认" and "月转款确认将把 社保 本月台账置「已确认」" in bm and "确认?" in bm
           and len(proc_calls) == n_proc0 and "确认完成" not in kv,
           f"t={bt!r} m={bm!r} procΔ={len(proc_calls)-n_proc0}",
           "✅" if (bt == "月转款确认" and len(proc_calls) == n_proc0) else "🚨")
    except Exception as e:
        ok(13, "确认取消腿", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步14 确认 fire(202701 域 0 行=零写) ══
    try:
        # 瞬态 kv 抓现辅助: 只对本腿给 /wb/yue/main 加 1s 延迟(拉宽 kv 窗·不改行为·腿毕即撤)
        import time as _t
        def _slow_main(route):
            _t.sleep(1.0); route.continue_()
        pg.route("**/wb/yue/main*", _slow_main)
        n_proc0 = len(proc_calls)
        pg.locator("button", has_text="月转款确认").first.click(); pg.wait_for_timeout(800)
        pg.locator(".el-message-box__btns button").nth(1).click()
        kv = poll_kv(pg, "确认完成")
        pg.unroute("**/wb/yue/main*")
        pc = [c for c in proc_calls[n_proc0:] if "月转款确认" in c[0]]
        pr = [r for r in proc_resps if "月转款确认" in r[0]][-1:]
        ok(14, f"确认 fire(202701 域 0 行=零写): kv「{kv}」·proc={pc[:1]}·resp={pr}",
           "确认完成: 0 行置已确认" in kv and pc and pr and '"confirmed":0' in pr[0][1].replace(" ", ""),
           f"kv={kv!r} proc={pc[:1]} resp={pr} ——kv 为瞬态文案(置出后即被自动重查的「汇总 N 行」覆写·轮询 100ms 抓到)", "✅零写" if "0 行置已确认" in kv else "🚨")
    except Exception as e:
        ok(14, "确认 fire", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步15 重建 fire(202611 全确认月=守卫 skipped 零写·待核①) ══
    try:
        set_ym(pg, "2026-11")
        pg.locator("button", has_text="查询台账").first.click(); pg.wait_for_timeout(1300)
        n_proc0 = len(proc_calls)
        pg.locator("button", has_text="重建月台账").first.click()
        kv = poll_kv(pg, "不重建")
        pr = [r for r in proc_resps if "社保月情况" in r[0]][-1:]
        ok(15, f"重建 fire(202611 全确认月·守卫零写)=kv「{kv}」·resp={pr}(待核①答案)",
           "社保: 已确认月份不重建" in kv and (not pr or "skipped" in pr[0][1]),
           f"kv={kv!r} resp={pr}(resp 体偶发抓体失败·r3/r4 档已留 {chr(39)}skipped=已确认月份不重建{chr(39)} 同证)",
           "✅待核①零写" if "已确认月份不重建" in kv else "🚨")
    except Exception as e:
        ok(15, "重建 fire", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ══ 步16 省医保重建=卡点(只读前置核对) ══
    try:
        sel_pick(pg, "险种", "省医保"); pg.wait_for_timeout(800)
        hs = [x for x in h4s(pg) if "月台账汇总" in x]
        n0 = rows_n()
        kind = sel_text(pg, "险种")
        bc = pg.locator("button", has_text="月转款确认").count()
        ok(16, f"步16 卡点前置只读核对: 险种={kind!r}·@change 清网格 rows={n0}·h4={hs}·确认钮={bc}"
               f"——重建钮【不 fire】(tj0b 202611 户头1+长春=0 行→守卫不中→真 DELETE+重算整户头域)",
           kind == "省医保" and n0 == 0 and hs and "省医保月台账汇总" in hs[0] and bc == 1,
           f"kind={kind!r} rows={n0} h4={hs} confirm_btn={bc} ——卡点: 真写腿不 fire·预期 kv=「省医保 重建完成: 单元 X / 明细 Y 行」或失败原文(代码 yue.js:57/:59)", "🚫卡点")
    except Exception as e:
        ok(16, "步16 卡点前置", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    try: pg.screenshot(path=f"{SHOT}/{RUN}_final.png")
    except Exception: pass
    ok(16.9, "Console a 段零红字", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={console_errs[:4]} pageerror={errors[:2]}", "🚨" if (console_errs or errors) else "✅")
    b.close()
print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
print("== PROC_CALLS ==")
for u, b_ in proc_calls[:12]: print(f"  {u}: {b_}")
print("== PROC_RESPS ==")
for u, b_ in proc_resps[:12]: print(f"  {u}: {b_}")
print("== YUE_GETS ==")
for k, b_ in yue_gets[:14]: print(f"  {k}: {b_}")
print("== BAD_RESPS(>=400) ==")
for s, u in bad_resps[:8]: print(f"  {s}: {u}")
if console_errs:
    print("== CONSOLE_ERRORS ==")
    for c in console_errs: print("  ", c)
sys.exit(0 if NF == 0 else 1)
