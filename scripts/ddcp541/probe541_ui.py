#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe541_ui.py — 单541 T2 social 八票 UI 探针(真通路·零夹具写腿·真域跑)。
六键门链真点击(四门文案逐字·半角叹号 cat -A 实证形)+popup URL 形(para 序 verbatim·
atj 分态)+#33 查询/行选/费用清单弹窗(iframe src=bdeb761c+行值+aab004_1)+feeReset
清条件不重查+#34 空行集门(全角逗号框架文案)+download 文件名+tip 悬停抽 2+audit。
数据内容腿归 API 层(20/20×2×2)·UI 层=键在役+门文案逐字+承载结构。
浏览器族: 禁 ulimit(448 课)。
用法: python3 -u probe541_ui.py <BASE> <RUN> [local|ssh70]
"""
import json, os, re, subprocess, sys, time
from datetime import datetime
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"  # 库证引锚注端恒行
WORK = "/home/ubuntu/github/rainbow-rcpq/work/ddcp541"
os.makedirs(f"{WORK}/shots", exist_ok=True)
LOG = f"{WORK}/probe541_ui_{RUN}.log"
print(f"# BASE={BASE} run={RUN} RUN_TS={datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
out = open(LOG, "w", encoding="utf-8")
def w(s=""):
    print(s); out.write(s + "\n")

NP, NF = 0, 0
def ok(step, name, cond, extra=""):
    global NP, NF
    if isinstance(name, bool):  # param-guard 律(540 r5 恒行): 三参错位=cond 位串恒 truthy 假绿
        step, rest = (step.split(" ", 1) + [""])[:2]
        step, name, cond, extra = step, rest, name, cond
    if not isinstance(cond, bool):
        w(f"{step} FAIL param-guard(name={type(name).__name__},cond={type(cond).__name__}) {name}")
        NP, NF = NP + 1, NF + 1
        return
    NP, NF = (NP + 1, NF) if cond else (NP, NF + 1)
    w(f"{step} {'PASS' if cond else 'FAIL'} {name}" + (f" | {extra}" if extra else ""))

def sql(q):
    if PGMODE == "ssh70":
        import shlex
        r = subprocess.run(["ssh", "vodserver@172.16.0.70",
            "PGPASSWORD=rcpq_dev psql -X -A -t -h localhost -U rcpq -d rainbow_rcpq -c " + shlex.quote(q)],
            capture_output=True, text=True, timeout=60)
        return r.stdout.strip()
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-A", "-t", "-c", q],
                       capture_output=True, text=True, env=dict(os.environ, PGPASSWORD="rcpq_dev"))
    return r.stdout.strip()

def msg_text(pg):
    return " || ".join((e.inner_text() or "").strip() for e in pg.locator(".el-message").all())

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(accept_downloads=True)
    pg = ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:120]))
    pg.goto(f"{BASE}/?tab=social", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)

    btn = lambda t: pg.locator("button", has_text=t).first

    # U1 八键在役(六转款+查询/重置/费用清单/导出)
    zk_labels = ["社保转款汇总表", "省医保转款汇总表", "市医保转款汇总表",
                 "省公积金转款汇总表", "市公积金转款汇总表", "省工伤转款汇总表"]
    vis = [btn(t).is_visible() for t in zk_labels]
    ok("U1a 六转款键在役(险种三证勘正标签)", all(vis), " | ".join(f"{t}={v}" for t, v in zip(zk_labels, vis)))
    ok("U1b 费用区四键在役", all(btn(t).is_visible() for t in ["重置", "费用清单"])
       and btn("查询").first.is_visible() and btn("导出").first.is_visible(),
       " | ".join(f"{t}={btn(t).is_visible()}" for t in ["重置", "费用清单", "查询", "导出"]))

    # U2 门腿(真点击·文案逐字·半角叹号)·初始态借道形: zp 预填年月(当前月)+区划
    # (220100000000)+户头 null+atj null → 前两腿免 clear 交互。
    # a) 户头门(半角!): 年月预填过年月门·区划预填过区划门→户头 null 反弹第三门
    btn("省医保转款汇总表").click(); pg.wait_for_timeout(500)
    mt = msg_text(pg)
    ok("U2a 户头门(半角!·cat -A 实证形)", "请先选择险金户头名称!" in mt and "户头名称！" not in mt, mt)
    # b) 数据来源门(半角!·仅四门键): 户头选 first(两端 aa03 首项·aaa030=1)→反弹第四门
    hq = pg.locator(".el-form-item", has_text="险金户头名称").locator(".el-select").first
    hq.click(); pg.wait_for_timeout(500)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").first.click()
    pg.wait_for_timeout(400)
    btn("省医保转款汇总表").click(); pg.wait_for_timeout(500)
    mt = msg_text(pg)
    ok("U2b 数据来源门(半角!·仅四门键)", "请先选数据来源!" in mt and "来源！" not in mt, mt)
    # c) 数据来源选「当月转款」→市医保 popup(atj000=1 入 URL·para 序)
    pg.locator(".el-form-item", has_text="数据来源").locator(".el-select").first.click()
    pg.wait_for_timeout(400)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="当月转款").first.click()
    pg.wait_for_timeout(300)
    with pg.expect_popup(timeout=8000) as pop2:
        btn("市医保转款汇总表").click()
    u2 = pop2.value.url
    ok("U2c 市医保四门齐+atj000=1 入 URL(para 序)",
       "reportId=a96e2fdd-0dd0-4665-a47f-d1f437e8122e" in u2 and "atj000=1" in u2, u2)
    # d) 社保键(三门·无数据来源门)→直通 popup
    with pg.expect_popup(timeout=8000) as pop:
        btn("社保转款汇总表").click()
    u = pop.value.url
    ok("U2d 社保三门直通(atj 分态·无数据来源门)",
       "reportId=6a11ded6-4677-44db-a2a7-3921a426352b" in u and "atj000" not in u
       and "aaa030=1" in u and "aaa020=220100000000" in u, u)
    # e) 工伤键(三门)→无 atj000
    with pg.expect_popup(timeout=8000) as pop3:
        btn("省工伤转款汇总表").click()
    u3 = pop3.value.url
    ok("U2e 工伤三门+reportId=cfc84eb3(空骨架键)",
       "reportId=cfc84eb3-5289-4495-a815-13117441ff74" in u3 and "atj000" not in u3, u3)
    pg.screenshot(path=f"{WORK}/shots/ui541_gates.png")
    # f) 年月门: 清 ym(date-picker hover 出 el-input__clear)→点社保(第一门反弹)
    ym_wrap = pg.locator(".el-form-item", has_text="业务年月").locator(".el-input, .el-date-editor").first
    ym_wrap.hover(); pg.wait_for_timeout(400)
    ym_wrap.locator(".clear-icon").click()
    pg.wait_for_timeout(400)
    btn("社保转款汇总表").click(); pg.wait_for_timeout(500)
    ok("U2f 年月门(逐字)", "请先录入业务年月" in msg_text(pg), msg_text(pg))
    # g) 区划门(换形申报): 本 EP 版 select clearable 恒不渲染 clear icon(hover/focus/
    #    filterable 输入三路实拍 v-if 未激活)→区划空态 UI 不可构造→文案腿改=罐内源码
    #    静态序断言(zkmxPrint 函数体四门文案序 verbatim)+UI 真点击已证三门(U2a 户头/
    #    U2b 数据来源/U2f 年月)反弹序互洽(区划门居年月后户头前·预填值过门无反弹)。
    ym_in = ym_wrap.locator("input").first
    ym_in.click(); pg.keyboard.press("Control+a"); ym_in.fill("2022-01"); pg.keyboard.press("Enter")
    pg.wait_for_timeout(500)
    import urllib.request as _ur
    srv = _ur.urlopen(BASE + "/js/pages/social.js", timeout=15).read().decode("utf-8")
    body = srv[srv.find("function zkmxPrint"):srv.find("function zkmxPrint") + 900]
    i_ym = body.find("请先录入业务年月"); i_pq = body.find("请先选择区划名称")
    i_hq = body.find("请先选择险金户头名称!"); i_atj = body.find("请先选数据来源!")
    ok("U2g 区划门(源码序·换形申报)", 0 < i_ym < i_pq < i_hq < i_atj,
       f"idx ym={i_ym} 区划={i_pq} 户头={i_hq} 来源={i_atj}")
    # h) 复原走通 popup(年月回填 2022-01→aae002=202201·区划预填仍在)
    with pg.expect_popup(timeout=8000) as pop4:
        btn("社保转款汇总表").click()
    u4 = pop4.value.url
    ok("U2h 复原走通(年月显示形 2022-01→aae002=202201·区划预填)",
       "reportId=6a11ded6-4677-44db-a2a7-3921a426352b" in u4 and "aae002=202201" in u4
       and "aaa020=220100000000" in u4, u4)

    # U3 #33 查询腿: 姓名=王志强→查询→网格+log(行数不硬断·两端库差异)
    pg.locator(".el-form-item", has_text="姓名").locator("input").last.fill("王志强")
    w("  [diag] 查询钮=" + str(pg.locator("button", has_text="查询").all_inner_texts()))
    w("  [diag] 姓名域值=" + pg.locator(".el-form-item", has_text="姓名").locator("input").last.input_value())
    pg.locator("button", has_text="查询").last.click()
    pg.wait_for_timeout(1500)
    grid = pg.locator(".el-table").last
    n_log = pg.locator(".kv", has_text="查询结果").last.inner_text() if pg.locator(".kv", has_text="查询结果").count() else "(无log)"
    if "查询结果" not in n_log:
        w("  [diag] 全部kv=" + " || ".join(pg.locator(".kv").all_inner_texts())[:200])
        w("  [diag] msg=" + msg_text(pg)[:150])
    ok("U3a 查询腿(网格渲染+log 形)", "查询结果" in n_log and grid.locator(".el-table__row").count() > 0, n_log)
    heads = [c.inner_text().strip() for c in grid.locator(".el-table__header th").all()]
    ok("U3b 40 列表头(首=姓名 尾=本次实发金额(合计)·含双头)",
       len(heads) == 40 and heads[0] == "姓名" and heads[-1] == "本次实发金额(合计)"
       and heads.count("扣款-单位工会经费") == 2, f"n={len(heads)} 首={heads[0]} 尾={heads[-1]}")
    pg.screenshot(path=f"{WORK}/shots/ui541_feelist.png")

    # U4 行选→费用清单→门→弹窗(iframe src=bdeb761c+行值+aab004_1)
    grid.locator(".el-table__row").first.click()
    pg.wait_for_timeout(500)
    btn("费用清单").click()
    pg.wait_for_timeout(1500)
    dlg = pg.locator(".el-dialog", has_text="费用清单").last
    ok("U4a", "弹窗挂载(title=费用清单)", dlg.is_visible())
    frame = dlg.locator("iframe").first
    fs = frame.get_attribute("src") if frame.count() else ""
    ok("U4b iframe src(bdeb761c+行值+aab004_1=(1,2))",
       "bdeb761c-8e76-42c0-801f-53fa79b0fcac" in fs and "aab004_1=(1,2)" in fs
       and "atb930=" in fs and "atc931=" in fs and "atc937=" in fs, fs[:140])
    pg.screenshot(path=f"{WORK}/shots/ui541_fee_dialog.png")
    dlg.locator("button", has_text="关 闭").click(); pg.wait_for_timeout(400)

    # U5 feeReset 清条件不重查(resetForm7 verbatim)
    pre_log = n_log
    pg.locator(".el-form-item", has_text="姓名").locator("input").last.fill("")
    pg.locator(".el-form-item", has_text="派遣单位名称").locator("input").fill("某单位")
    btn("重置").click(); pg.wait_for_timeout(600)
    aab004_v = pg.locator(".el-form-item", has_text="派遣单位名称").locator("input").input_value()
    post_log = pg.locator(".kv", has_text="查询结果").last.inner_text() if pg.locator(".kv", has_text="查询结果").count() else "(无)"
    ok("U5 feeReset 清四域+不重查(log 不变)", aab004_v == "" and post_log == pre_log,
       f"清后={aab004_v!r} log前={pre_log} log后={post_log}")

    # U6 #34 导出腿: 先查询有行→导出→download 文件名; 空行集门(全角逗号框架文案)
    pg.locator(".el-form-item", has_text="姓名").locator("input").last.fill("王志强")
    pg.locator("button", has_text="查询").last.click(); pg.wait_for_timeout(1000)
    with pg.expect_download(timeout=10000) as dl:
        pg.locator("button", has_text="导出").last.click()
    fn = dl.value.suggested_filename
    ok("U6a 导出 download(费用清单查询.xlsx)", fn == "费用清单查询.xlsx", fn)
    # 空行集门: 查无命中→导出→框架文案 verbatim(全角逗号)
    pg.locator(".el-form-item", has_text="姓名").locator("input").last.fill("张三丰541无")
    pg.locator("button", has_text="查询").last.click(); pg.wait_for_timeout(900)
    pg.locator("button", has_text="导出").last.click(); pg.wait_for_timeout(600)
    mt = msg_text(pg)
    ok("U6b 空行集门(框架文案全角逗号逐字)",
       "无可导出数据，请重新设置查询条件后再导出" in mt, mt)
    pg.screenshot(path=f"{WORK}/shots/ui541_export_gate.png")

    # U7 tip 悬停抽 2(wb-dsf-tip=el-tooltip 悬停读 el-popper)
    def tip_text(host_btn):
        host_btn.hover(); pg.wait_for_timeout(900)
        pops = pg.locator(".el-popper:visible")
        return " ".join((x.inner_text() or "") for x in pops.all()) if pops.count() else ""
    tt = tip_text(btn("省医保转款汇总表"))
    ok("U7a 省医保 tip(doTab5Print 锚)", "doTab5Print" in tt and ":677" in tt, tt[:200])
    tt2 = tip_text(pg.locator("button", has_text="导出").last)
    ok("U7b 导出 tip(export 锚)", "export" in tt2 or "导出" in tt2, tt2[:200])

    # U8 audit(导出留痕·库名注端)
    n = sql("SELECT count(*) FROM wb_audit_log WHERE action='export:feelist' AND aae011 IS NOT NULL AND aae011<>''")
    ok(f"U8 audit export:feelist 留痕({PGMODE}库)", int(n or 0) >= 1, f"n={n}")

    ok("U9 页零 pageerror", not errs, " | ".join(errs[:3]))

    br.close()
w(f"\n== probe541_ui {RUN} PASS={NP} FAIL={NF} ==")
open(LOG, "a").write(f"== PASS={NP} FAIL={NF} ==\n")
sys.exit(0 if NF == 0 else 1)
