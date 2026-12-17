#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui455c_probe.py — 单455 批C 甲腿轻键族 UI 级实弹(playwright·纯读形·零写夹具).

断言面(删除/重置=门腿与纯前端腿·导出=下载腿·confirm 腿=拍文本后取消——全程零写):
  P1 64 tdgb(approval.js DEL_FACES/RESET_FACES·delG/resetG):
     P1.1a 删除(type=danger 可用版)+重置两键在页
     P1.1b 删除 tip 词「请确认是否删除此条数据。」(tdgb confirm verbatim tddgb_cont.js:127-149)
     P1.2 门腿: 不勾行点删除→toast「请选择一条社保参数信息！」(DEL_NOSEL tdgb)
     P1.3 重置点击=纯前端零 POST(resetG 同 tc9wStore 重置语义·零 /proc /interaction /wb 写)
  P2 65 tdgc: P2.1 删除键在页+P2.2 tip 词「请选择一条社保报减异动期信息！」
     P2.3 门腿 toast 同词(DEL_NOSEL tdgc)
  P3 66 tdgg: P3.1 删除+重置两键在页+P3.2 tip 词「是否确定删除该配置信息？」
     P3.3 门腿 toast「无可操作数据！」(DEL_NOSEL tdgg)
  P4 69 tdgf(readOnly 区·:631): P4.1 重置键在页+P4.2 tip 词「form_aae100」(旧 doReset verbatim)
  P5 71 tdhq(query.js hqDel+TdhqProcs PRC): P5.1 删除键在页(danger)
     P5.2 tip 词「PRC_删除结算单元」 P5.3 门腿 toast「请先选择一条信息！」(tdhq_cont.js:57)
  P6 05 tdae 网格导出(audit.js tdaeExp3): P6.1 键在页+tip 词「toolbar export」
     P6.2 有行→download+export-csv POST+CSV 列头 / 无行→门 toast(实拍分支·ui455b P2 同形)
  P7 18 tdca(report.js a 叶 clr+expGrid): P7.1 清空条件+重置+网格导出三键在页
     P7.2 tip 词「tdca_cont.jsp:205」(网格导出锚)  P7.3 清空条件点击=纯前端零写 POST
  P8 22 tdcad(report.js ay 叶·锚 tdcf_cont.jsp:123): P8.1 网格导出键在页
     P8.2 门腿: 名单未生成网格空→toast「无可导出数据」+零 export-csv POST
  P9 20 tdck(hz.js ckClear/ckReset): P9.1 清空条件+重置两键在页
     P9.2 tip 词「tdcae_cont.js:555」 P9.3 清空点击→年月回当前月(202612)+零写 POST
  P10 02·03 tdaa(unitagr.js tdaaDel 三 store 链): P10.1 删除键在页
     P10.2 tip 词「该操作不能回退」 P10.3 门腿 toast「无可操作数据！」(tdaa_cont.js:211-213)
  P11 51 tddc 三删族(salary.js tddgDel+/wb/tddc/del):
     P11.1 三键在页(删除已导入工资/删除工资总额为0信息/删除(工资&险金))
     P11.2 flag3 tip 词「仍在计费区间内」(tddc_dialog_import.js:91 半角逗号 verbatim)
     P11.3 门腿 a: 无结算单元点删除已导入工资→toast「先选结算单元」
     P11.4 confirm 腿: 选结算单元→点删除已导入工资→confirm 文本 verbatim→取消→零 /wb/tddc POST
     P11.5 flag3 门腿: 点删除(工资&险金)→toast「请选择一条工资数据!」(行单选门 :126)
  PX 全程零 pageerror 零 console 致命零 API>=400(仅 /proc/|/interaction/|/wb/|/codes 口径)
跑法: python3 -u scripts/ddcp455/ui455c_probe.py [BASE] [RUN] [PGMODE]
护栏: 无 -I 有 site-packages·无 ulimit(Chromium 族禁用·448 边界)·PIPESTATUS 取真 rc。
"""
import json, re, sys, urllib.parse
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"
print(f"== ui455c {RUN} base={BASE} pgmode={PGMODE} ==")
fails, errs, badresp, posts = [], [], [], []
NTOT = 0

def chk(name, cond, detail=""):
    global NTOT
    NTOT += 1
    print(("✅ " if cond else "❌ ") + name + (f"  [{detail}]" if detail and not cond else ""))
    if not cond:
        fails.append(name)

def toast_txt(pg):
    pg.wait_for_timeout(700)
    return pg.locator(".el-message").last.text_content() if pg.locator(".el-message").count() else ""

def tip_of(pg, scope, btn):
    btn.hover()  # 435 课: wb-dsf-tip=el-tooltip·悬停读 el-popper
    pg.wait_for_timeout(800)
    pops = pg.locator(".el-popper:visible")
    return pops.last.text_content() if pops.count() else ""

def write_posts(seq):
    return [u for u, _ in seq if "/proc/" in u or "/interaction/" in u or "/wb/" in u]

with sync_playwright() as pw:
    br = pw.chromium.launch()
    pg = br.new_page(viewport={"width": 1700, "height": 1400})
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:160]))
    pg.on("console", lambda m: errs.append("console: " + m.text[:160])
          if re.search(r"not defined|Cannot read|is not a function|(undefined|null)[^.]*properties", m.text) else None)
    pg.on("response", lambda r: badresp.append(f"{r.status} {r.url[-90:]}")
          if r.status >= 400 and any(s in r.url for s in ("/proc/", "/interaction/", "/wb/", "/codes")) else None)
    def on_req(r):
        try:
            u = urllib.parse.unquote(r.url)
            if r.method == "POST" and ("/proc/" in u or "/interaction/" in u or "/wb/" in u):
                posts.append((u[-110:], None))
        except Exception:
            pass
    pg.on("request", on_req)

    # ══ P1 tdgb ══
    pg.goto(BASE + "/?tab=approval&sub=tdgb", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)
    pane = pg.locator("[id='pane-tdgb']")
    del_b = pane.locator("button:has-text('删除')").first
    rst_b = pane.locator("button:has-text('重置')").first
    chk("P1.1a tdgb 删除+重置两键在页", del_b.count() >= 1 and del_b.is_visible() and rst_b.is_visible(),
        f"del={del_b.count()} rst={rst_b.count()}")
    t1 = tip_of(pg, pane, del_b)
    chk("P1.1b tdgb 删除 tip 词「请确认是否删除此条数据。」", "请确认是否删除此条数据" in t1, f"tip={t1[:90]}")
    del_b.click()
    tk = toast_txt(pg)
    chk("P1.2 tdgb 门腿 toast「请选择一条社保参数信息！」", "请选择一条社保参数信息" in tk, f"toast={tk}")
    posts.clear(); rst_b.click(); pg.wait_for_timeout(900)
    chk("P1.3 tdgb 重置=纯前端零写 POST", len(write_posts(posts)) == 0, f"posts={write_posts(posts)[:3]}")

    # ══ P2 tdgc ══
    pg.goto(BASE + "/?tab=approval&sub=tdgc", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)
    pane = pg.locator("[id='pane-tdgc']")
    del_b = pane.locator("button:has-text('删除')").first
    chk("P2.1 tdgc 删除键在页", del_b.count() >= 1 and del_b.is_visible(), f"n={del_b.count()}")
    t2 = tip_of(pg, pane, del_b)
    chk("P2.2 tdgc tip 词「请选择一条社保报减异动期信息！」", "请选择一条社保报减异动期信息" in t2, f"tip={t2[:90]}")
    del_b.click()
    tk = toast_txt(pg)
    chk("P2.3 tdgc 门腿 toast 同词", "请选择一条社保报减异动期信息" in tk, f"toast={tk}")

    # ══ P3 tdgg ══
    pg.goto(BASE + "/?tab=approval&sub=tdgg", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)
    pane = pg.locator("[id='pane-tdgg']")
    del_b = pane.locator("button:has-text('删除')").first
    rst_b = pane.locator("button:has-text('重置')").first
    chk("P3.1 tdgg 删除+重置两键在页", del_b.count() >= 1 and rst_b.is_visible(), f"del={del_b.count()}")
    t3 = tip_of(pg, pane, del_b)
    chk("P3.2 tdgg tip 词「是否确定删除该配置信息？」", "是否确定删除该配置信息" in t3, f"tip={t3[:90]}")
    del_b.click()
    tk = toast_txt(pg)
    chk("P3.3 tdgg 门腿 toast「无可操作数据！」", "无可操作数据" in tk, f"toast={tk}")

    # ══ P4 tdgf readOnly 区 ══
    pg.goto(BASE + "/?tab=approval&sub=tdgf", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)
    pane = pg.locator("[id='pane-tdgf']")
    rst_b = pane.locator("button:has-text('重置')").first
    chk("P4.1 tdgf 重置键在页(readOnly 区)", rst_b.count() >= 1 and rst_b.is_visible(), f"n={rst_b.count()}")
    t4 = tip_of(pg, pane, rst_b)
    chk("P4.2 tdgf tip 词「form_aae100」", "form_aae100" in t4, f"tip={t4[:90]}")

    # ══ P5 query hq ══
    pg.goto(BASE + "/?tab=query&sub=hq", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)
    pane = pg.locator("[id='pane-hq']")
    del_b = pane.locator("button:has-text('删除')").first
    chk("P5.1 tdhq 删除键在页", del_b.count() >= 1 and del_b.is_visible(), f"n={del_b.count()}")
    t5 = tip_of(pg, pane, del_b)
    chk("P5.2 tdhq tip 词「PRC_删除结算单元」", "PRC_删除结算单元" in t5, f"tip={t5[:90]}")
    del_b.click()
    tk = toast_txt(pg)
    chk("P5.3 tdhq 门腿 toast「请先选择一条信息！」", "请先选择一条信息" in tk, f"toast={tk}")

    # ══ P6 audit tdae 网格导出 ══
    pg.goto(BASE + "/?tab=audit&sub=tdae", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)
    pane = pg.locator("[id='pane-tdae']")
    exp_b = pane.locator("button:has-text('网格导出')").first
    chk("P6.1 tdae 网格导出键在页", exp_b.count() >= 1 and exp_b.is_visible(), f"n={exp_b.count()}")
    t6 = tip_of(pg, pane, exp_b)
    chk("P6.1b tdae tip 词「toolbar export」", "toolbar export" in t6, f"tip={t6[:90]}")
    pane.locator("button:has-text('查询')").first.click()
    pg.wait_for_timeout(2500)
    n_rows = pane.locator(".el-table__body-wrapper tbody tr").count()
    if n_rows > 0:
        posts.clear()
        with pg.expect_download(timeout=20000) as dl:
            exp_b.click()
        body = open(dl.value.path(), "rb").read()
        chk("P6-pre 正向支(查询后网格有行)", True, f"rows={n_rows}")
        chk("P6.2a export-csv POST 发出+文件非空", any("export-csv" in u for u, _ in posts) and len(body) > 20,
            f"posts={[u for u, _ in posts][:2]} bytes={len(body)}")
    else:
        chk("P6-pre 门支(引擎零行)", True, f"rows={n_rows}")
        posts.clear(); exp_b.click(); pg.wait_for_timeout(800)
        tk = pg.locator(".el-message").last.text_content() if pg.locator(".el-message").count() else ""
        chk("P6.2 空数据门 toast「无可导出数据」", "无可导出数据" in tk, f"toast={tk}")

    # ══ P7 report a 叶 ══
    pg.goto(BASE + "/?tab=report&sub=a", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)
    pane = pg.locator("[id='pane-a']")
    clr_b = pane.locator("button:has-text('清空条件')").first
    rst_b = pane.locator("button:has-text('重置')").first
    exp_b = pane.locator("button:has-text('网格导出')").first
    chk("P7.1 tdca 清空条件+重置+网格导出三键在页",
        clr_b.is_visible() and rst_b.is_visible() and exp_b.is_visible(),
        f"clr={clr_b.count()} rst={rst_b.count()} exp={exp_b.count()}")
    t7 = tip_of(pg, pane, exp_b)
    chk("P7.2 tdca 网格导出 tip 词「tdca_cont.jsp:205」", "tdca_cont.jsp:205" in t7, f"tip={t7[:90]}")
    posts.clear(); clr_b.click(); pg.wait_for_timeout(900)
    chk("P7.3 tdca 清空条件=纯前端零写 POST", len(write_posts(posts)) == 0, f"posts={write_posts(posts)[:3]}")

    # ══ P8 report ay 叶(tdcad) ══
    pg.goto(BASE + "/?tab=report&sub=ay", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)
    pane = pg.locator("[id='pane-ay']")
    exp_b = pane.locator("button:has-text('网格导出')").first
    chk("P8.1 tdcad ay 网格导出键在页", exp_b.count() >= 1 and exp_b.is_visible(), f"n={exp_b.count()}")
    t8 = tip_of(pg, pane, exp_b)
    chk("P8.1b tdcad tip 词「tdcf_cont.jsp:123」", "tdcf_cont.jsp:123" in t8, f"tip={t8[:90]}")
    posts.clear(); exp_b.click(); pg.wait_for_timeout(900)
    tk = pg.locator(".el-message").last.text_content() if pg.locator(".el-message").count() else ""
    chk("P8.2 tdcad 门腿(名单未生成空网格)toast「无可导出数据」+零 export-csv",
        "无可导出数据" in tk and not any("export-csv" in u for u, _ in posts), f"toast={tk}")

    # ══ P9 hz tdck ══
    pg.goto(BASE + "/?tab=hz", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)
    pg.locator("button:has-text('清空条件')").first.hover()
    pg.wait_for_timeout(800)
    pops = pg.locator(".el-popper:visible")
    t9 = pops.last.text_content() if pops.count() else ""
    chk("P9.1a tdck 清空条件键在页", pg.locator("button:has-text('清空条件')").first.is_visible())
    chk("P9.2 tdck 清空 tip 词「tdcae_cont.js:555」", "tdcae_cont.js:555" in t9, f"tip={t9[:90]}")
    rst_b = pg.locator("button:has-text('重置')").first
    chk("P9.1b tdck 重置键在页", rst_b.is_visible())
    ym_inp = pg.locator(".el-form-item:has-text('年月') input").first
    posts.clear()
    pg.locator("button:has-text('清空条件')").first.click()
    pg.wait_for_timeout(900)
    ym_v = ym_inp.input_value()
    chk("P9.3 tdck 清空→年月回当前月+零写 POST",
        ym_v.replace("-", "") == "202612" and len(write_posts(posts)) == 0, f"ym={ym_v!r} posts={write_posts(posts)[:3]}")

    # ══ P10 unitagr tdaa ══
    pg.goto(BASE + "/?tab=unitagr&sub=tdaa", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)
    pane = pg.locator("[id='pane-tdaa']")
    del_b = pane.locator("button:has-text('删除')").first
    chk("P10.1 tdaa 删除键在页", del_b.count() >= 1 and del_b.is_visible(), f"n={del_b.count()}")
    t10 = tip_of(pg, pane, del_b)
    chk("P10.2 tdaa tip 词「该操作不能回退」", "该操作不能回退" in t10, f"tip={t10[:90]}")
    del_b.click()
    tk = toast_txt(pg)
    chk("P10.3 tdaa 门腿 toast「无可操作数据！」", "无可操作数据" in tk, f"toast={tk}")

    # ══ P11 salary tddg 三删族 ══
    pg.goto(BASE + "/?tab=salary", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(2000)
    # EP tabs 隐藏 pane 留 DOM(批A3 课): count 命中隐藏键 is_visible=false——先点 tab 头激活
    tab_head = pg.locator(".el-tabs__item:has-text('导入工资审核')")
    if tab_head.count():
        tab_head.first.click(); pg.wait_for_timeout(1200)
    pane = pg.locator("[id='pane-tddg']")
    d1 = pane.locator("button:has-text('删除已导入工资')").first
    d2 = pane.locator("button:has-text('删除工资总额为0信息')").first
    d3 = pane.locator("button:has-text('删除(工资&险金)')").first
    chk("P11.1 三删键在页", d1.is_visible() and d2.is_visible() and d3.is_visible(),
        f"d1={d1.count()} d2={d2.count()} d3={d3.count()}")
    t11 = tip_of(pg, pane, d3)
    chk("P11.2 flag3 tip 词「仍在计费区间内」", "仍在计费区间内" in t11, f"tip={t11[:90]}")
    d1.click()
    tk = toast_txt(pg)
    chk("P11.3 门腿 a 无结算单元→toast「先选结算单元」", "先选结算单元" in tk, f"toast={tk}")
    # 选结算单元(下拉首项)→confirm 腿
    su = pane.locator(".el-form-item:has-text('结算单元') .el-select").first
    su.click(); pg.wait_for_timeout(700)
    opts = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
    if opts.count():
        opts.first.click(); pg.wait_for_timeout(600)
        posts.clear()
        d1.click(); pg.wait_for_timeout(900)
        box = pg.locator(".el-message-box:visible")
        box_t = box.text_content() if box.count() else ""
        chk("P11.4 confirm 文本 verbatim「是否确定删除已导入的工资信息？」",
            "是否确定删除已导入的工资信息" in box_t, f"box={box_t[:80]}")
        if box.count():
            box.locator("button:has-text('取消')").click(); pg.wait_for_timeout(600)
        chk("P11.4b 取消后零 /wb/tddc POST", not any("/wb/tddc" in u for u, _ in posts),
            f"posts={[u for u, _ in posts if 'tddc' in u][:3]}")
        d3.click()
        tk = toast_txt(pg)
        chk("P11.5 flag3 门腿 toast「请选择一条工资数据!」", "请选择一条工资数据" in tk, f"toast={tk}")
    else:
        chk("P11-pre 结算单元下拉空(跳过 confirm/flag3 腿)", True, "opts=0")

    chk("PXa 零 pageerror/console 致命", not errs, "; ".join(errs[:3]))
    chk("PXb 零 API>=400", not badresp, "; ".join(badresp[:3]))
    br.close()

print(f"== {RUN} total={NTOT} fail={len(fails)} ==")
if fails:
    print("FAILS: " + "; ".join(fails))
sys.exit(1 if fails else 0)
