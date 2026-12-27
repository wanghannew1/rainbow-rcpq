#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe540_ui.py — 单540 T1 六票读腿 UI 探针(真通路·零夹具写腿·真域跑)。
六键真点击: #8 省门/省导出 download / #9 市门/市导出 download / #10 popup 68bcefbd
/ #11 knbj 弹窗 9 列头 verbatim+重置清行 / #12 三件齐门+qf 弹窗 11 列头 / #13 download。
数据内容腿归 API 层(24/24)·UI 层=键在役+门文案逐字+承载结构+下载文件名+audit 留痕。
浏览器族: 禁 ulimit(448 课)。
用法: python3 -u probe540_ui.py <BASE> <RUN>
"""
import json, os, re, subprocess, sys, time
from datetime import datetime
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"  # local|ssh70(库证引锚注端恒行)
WORK = "/home/ubuntu/github/rainbow-rcpq/work/ddcp540"
os.makedirs(f"{WORK}/shots", exist_ok=True)
LOG = f"{WORK}/probe540_ui_{RUN}.log"
print(f"# BASE={BASE} run={RUN} RUN_TS={datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
out = open(LOG, "w", encoding="utf-8")
def w(s=""):
    print(s); out.write(s + "\n")

NP, NF = 0, 0
def ok(step, name, cond, extra=""):
    global NP, NF
    if isinstance(name, bool):
        # 三参错位自愈(540 r5 全探针显形): 调用形 ok("U3a 文案", cond, detail) 落四参签名
        # → cond 位收 detail 串恒 truthy=整探针假绿(U3e2 行"PASS False"=name 位 bool 破绽)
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
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-Atc", q],
                       capture_output=True, text=True, env=dict(os.environ, PGPASSWORD="rcpq_dev"))
    return r.stdout.strip()

T0 = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def msg_text(pg):
    return " || ".join((e.inner_text() or "").strip() for e in pg.locator(".el-message").all())

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(accept_downloads=True)
    pg = ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:120]))
    pg.goto(f"{BASE}/?tab=hz", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1200)

    # 险种切公积金(isHf 态=六键承载位显形)
    pg.locator(".el-form-item", has_text="险种").locator(".el-select").first.click()
    pg.wait_for_timeout(400)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="公积金").first.click()
    pg.wait_for_timeout(900)

    btn = lambda t: pg.locator("button", has_text=t).first
    vis = lambda t: btn(t).is_visible() and (btn(t).get_attribute("style") or "").find("display: none") < 0
    ok("U1", "六键在役(isHf 显形)", all(vis(x) for x in
       ["导出省补缴信息", "导出市补缴信息", "情况说明", "跨年补缴名单", "查看启封名单", "导出基数申报"]),
       " | ".join(f"{x}={vis(x)}" for x in ["导出省补缴信息","导出市补缴信息","情况说明","跨年补缴名单","查看启封名单","导出基数申报"]))

    btn("刷新户头").click(); pg.wait_for_timeout(900)  # 切险种 @change 清 heads 不重查=页面真实交互须刷新户头

    # U2 门腿(未选户头/属地真点击·文案逐字)
    btn("导出省补缴信息").click(); pg.wait_for_timeout(500)
    ok("U2a #8 户头门", "请先选择险金户头名称!" in msg_text(pg), msg_text(pg))
    btn("查看启封名单").click(); pg.wait_for_timeout(500)
    ok("U2b #12 三件齐门(全角!)", "请先选择险金户头和所属地！" in msg_text(pg), msg_text(pg))
    pg.screenshot(path=f"{WORK}/shots/ui540_gates.png")

    # U3 真通路: 选户头 1+省级属地(229900000000)
    pg.locator(".el-form-item", has_text="户头").locator(".el-select").first.click()
    pg.wait_for_timeout(400)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="彩虹人才开发").first.click()  # 两端共因子(.70库名无"资源服务"·r9 定谳)
    pg.wait_for_timeout(500)
    pg.locator(".el-form-item", has_text="参保属地").locator(".el-select").first.click()
    pg.wait_for_timeout(400)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="229900000000").first.click()
    pg.wait_for_timeout(600)

    sel_txt = pg.locator(".el-form-item", has_text="参保属地").locator(".el-select").first.inner_text()
    head_txt = pg.locator(".el-form-item", has_text="户头").locator(".el-select").first.inner_text()
    ok("U3pre 选中态", "229900000000" in sel_txt and "1" in head_txt, f"head={head_txt!r} sheng={sel_txt!r}")

    with pg.expect_download(timeout=20000) as dl:
        btn("导出省补缴信息").click()
    d = dl.value
    ok("U3a #8 省导出 download", "省公积补缴记录.xls" in (d.suggested_filename or ""), d.suggested_filename)

    btn("导出市补缴信息").click(); pg.wait_for_timeout(500)
    ok("U3b #9 市级反向门", "请选择参保属地为市级!" in msg_text(pg), msg_text(pg))

    with pg.expect_download(timeout=20000) as dl:
        btn("导出基数申报").click()
    ok("U3c #13 省级支 download", "公积金基数申报表.xls" in (dl.value.suggested_filename or ""), dl.value.suggested_filename)
    pg.screenshot(path=f"{WORK}/shots/ui540_sheng.png")

    # U3d #12 弹窗(省级属地 fc 域)
    btn("查看启封名单").click()
    pg.wait_for_timeout(900)
    dlg_v = pg.locator(".el-dialog", has_text="查看启封名单").first.is_visible()
    cols = [c.inner_text().strip() for c in pg.locator(".el-dialog:visible .el-table__header th").all()]
    cols = [c for c in cols if c]
    ok("U3d #12 qf 弹窗+11列头verbatim", dlg_v and cols == ["本地账户状态","保险个人编号","姓名","身份证号码","账户状态","个人缴存基数","单位缴存比例","个人缴存比例","经办人","经办机构","经办日期"], str(cols))
    pg.screenshot(path=f"{WORK}/shots/ui540_qf_dlg.png")
    pg.locator(".el-dialog:visible button", has_text="关闭").first.click()
    pg.wait_for_timeout(400)

    # U3e #11 弹窗(开窗即查·9列头·重置清行)——移至 U3f 后并先设真域有行月:
    # 真域 tc08 (aaa030=1+省级+aaa000='3') 仅 aae002=202201 有 4 行(psql 实拍)·
    # rp.ym 默认月(202611)该组合 0 行=U3e2 假绿揭穿后改判真域有行月
    pg.locator(".el-form-item", has_text="年月").locator("input").first.fill("2022-01")
    pg.locator(".el-form-item", has_text="年月").locator("input").first.press("Enter")
    pg.wait_for_timeout(600)
    btn("跨年补缴名单").click()
    pg.wait_for_timeout(1200)
    dlg_v = pg.locator(".el-dialog", has_text="跨年补缴名单").first.is_visible()
    cols = [c for c in ([c.inner_text().strip() for c in pg.locator(".el-dialog:visible .el-table__header th").all()] if dlg_v else []) if c]
    ok("U3e1 #11 knbj 弹窗+9列头verbatim", dlg_v and cols == ["姓名","公民身份号码","补缴年份","补缴开始年月","补缴结束年月","补缴基数","结算单元名称","险金户头名称","区划名称"], str(cols))
    rows_before = pg.locator(".el-dialog:visible .el-table__body tr").count()
    ok("U3e2 #11 开窗即查行数=真域实况>0", rows_before > 0, f"rows={rows_before}")
    pg.locator(".el-dialog:visible button", has_text="重置").first.click()
    pg.wait_for_timeout(500)
    rows_after = pg.locator(".el-dialog:visible .el-table__body tr").count()
    ok("U3e3 #11 重置=清表单清行零重查(doReset忠实)", rows_after == 0, f"after={rows_after}")
    # 弹窗内姓名过滤腿(真域 202611 姓名不可控→只断查询往返不炸: 输入后行数≤before)
    pg.locator(".el-dialog:visible .el-input__inner").first.fill("测试不存在姓名")
    pg.locator(".el-dialog:visible button", has_text="查询").first.click()
    pg.wait_for_timeout(900)
    rows_f = pg.locator(".el-dialog:visible .el-table__body tr").count()
    ok("U3e4 #11 过滤腿零命中", rows_f == 0, f"rows={rows_f}")
    pg.screenshot(path=f"{WORK}/shots/ui540_knbj_dlg.png")
    pg.locator(".el-dialog:visible button", has_text="关闭").first.click()
    pg.wait_for_timeout(400)
    # 恢复 rp.ym 默认月(r6 实拍=202611·与 U3f1 断言同源, 默认值变则两处同改)
    pg.locator(".el-form-item", has_text="年月").locator("input").first.fill("2026-11")
    pg.locator(".el-form-item", has_text="年月").locator("input").first.press("Enter")
    pg.wait_for_timeout(600)

    # U3f #10 popup(URL 形+渲染)
    with ctx.expect_page(timeout=20000) as pp:
        btn("情况说明").click()
    p2 = pp.value
    p2.wait_for_load_state("domcontentloaded", timeout=15000)
    url = p2.url
    body = p2.locator("body").inner_text()[:600]
    ok("U3f1 #10 popup URL(reportId+三参+y/m/d)",
       "reportId=68bcefbd-cd26-4e71-ae65-095904877ed1" in url and "aaa030=1" in url
       and "aaa100=229900000000" in url and "aae002=202611" in url
       and re.search(r"y=\d{4}&m=\d{1,2}&d=\d{1,2}", url) is not None, url[-120:])
    ok("U3f2 #10 渲染(标题+抬头)", "情况说明" in body and "长春市住房公积金管理中心朝阳分中心" in body, body[:80].replace("\n", "/"))
    p2.screenshot(path=f"{WORK}/shots/ui540_bjsm.png")
    p2.close()

    # U4 属地切市级→#9 download
    pg.locator(".el-form-item", has_text="参保属地").locator(".el-select").first.click()
    pg.wait_for_timeout(400)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="220100000000").first.click()
    pg.wait_for_timeout(600)
    with pg.expect_download(timeout=20000) as dl:
        btn("导出市补缴信息").click()
    ok("U4 #9 市导出 download", "市公积补缴记录.xls" in (dl.value.suggested_filename or ""), dl.value.suggested_filename)
    btn("导出省补缴信息").click(); pg.wait_for_timeout(500)
    ok("U4b #8 省级门(市级属地反向)", "请选择参保属地为省级!" in msg_text(pg), msg_text(pg))

    # U5 audit 留痕(时戳后 export 族新增≥3)
    n = sql(f"SELECT count(*) FROM wb_audit_log WHERE action LIKE 'export:hz/%' AND target LIKE '%987654%'")
    # UI 腿 target=真户头 1 → 按 action+时戳查
    n2 = sql(f"SELECT count(*) FROM wb_audit_log WHERE action LIKE 'export:hz/%' AND to_char(aae036, 'YYYY-MM-DD HH24:MI:SS') >= '{T0}'")
    ok("U5 audit 留痕(UI腿 export 新增≥3)", int(n2 or 0) >= 3, f"since T0 n={n2} (legacy987654 n={n})")

    ok("Z1 零 pageerror", not errs, str(errs[:2]))
    br.close()

w(f"\n== probe540_ui {RUN}: PASS={NP} FAIL={NF} ==")
out.close()
sys.exit(1 if NF else 0)
