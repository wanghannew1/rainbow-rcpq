#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui492_probe.py — 单492 M22 报表族 4 键 UI 级实弹(playwright·ui455f v3 形).

腿面:
  PA af 导出减员(键①·写面=blob 下载只读): PA.1 键在 af 面+ax 面无(不串页)·PA.2 tip verbatim
     (jsid_jy/jsp:113/doJy :293-316/无可导出数据!/市医保减员登记表.xls)·PA.3 渲染行数门点击
     (total=0)=「无可导出数据!」半角+零 /wb/ GET·PA.4 户头门(st 假置 total=3·aaa030 空)=
     「请先选择险金户头名称!」+零 /wb/ 导出 GET(装配噪声 codes/aaa030s 不计)·PA.5 夹具域实弹 blob(expect_response /wb/af-jy-export
     →xlrd Sheet1 nrows=18+row8..10 三行 彩虹甲/乙/丙单位·substr 9201../18 位 verbatim/aa10
     内联'减员'+downloadBlob 捕获文件名 verbatim)
  PB af 减员表格(键②·报表窗直开): PB.1 键在 af 面+ax 面无·PB.2 tip verbatim(jsid_jybg/jsp:115/
     doPrint :351-375/788f40a5/请校验必录项!/无 PRC 前置)·PB.3 渲染门点击(aaa030 空)=
     「请校验必录项!」半角+零 popup·PB.4 夹具域真开窗(expect_popup)→popup 788 内容(标题
     colspan=9 td=DOM 定位器(浏览器序列化引号归一·raw 属性匹配失配课)+数据行
     彩虹甲单位/9201/18 位+ds4 正腿 单位名称：彩虹492测试户头+填报日期 now 形)
  PC ax 导出新参保(键③·镜像 PA): PC.1 键在 ax 面+af 面无·PC.2 tip verbatim(jsid_export/
     jsp:124/doExport :316-336/省医保新参保报盘/col21 zynum 无头尾列=裁定⑦)·PC.3 行数门 toast+
     PC.4 户头门 toast(零 /wb/ GET)·PC.5 夹具域 blob(expect_response /wb/ax-xcb-export→xlrd
     批量导入 row1 21 列头值 verbatim+row2 492AA/戊四九二/4920.00/Z492注1+row3 己四九二
     zynum 空串+nrows=4+downloadBlob 文件名 verbatim)
  PD ax 生成工资表打印版(键④·489 裁② 解除件): PD.1 同名双键 count==2(ax 面)+af 面无·
     PD.2 双 tip icon 辨析(user 支含 doCreate1 缺 icon print·print 支含 本键 icon print+jsid_print
     +02c4dbaa)·PD.3 渲染门点击(aaa030 空)=「请校验必录项!」+零 proc POST·PD.4 api.proc
     monkeypatch 载荷四参捕获(aaa030/aae002/aae011 键在/aaa110)+window.open 捕获(reportId=
     02c4dbaa&aae002=202110&aaa030=1&aaa020&y=2021&m=10 六参全断)+成功支无 toast(裁定⑨·
     无「生成成功」)+patch 双还原·PD.5 假户头 999903 直调实弹(无 aa03 行→gzbiao 门 2
     「查询险金户头名称出错」err -1·DELETE 未达=真零副作用)=error toast+零 popup+零 window.open
     +bp07 夹具域计数零变
  PE served 源静态腿: /js/pages/report.js 含 afJyExp//wb/af-jy-export/afJybg/788f40a5…/axXcbExp/
     /wb/ax-xcb-export/gzbPrint/02c4dbaa… verbatim 八锚
  PX: 零 pageerror/console 致命·零意外 4xx(proc/interaction/wb/codes)·零原生 dialog·
     零 interaction POST·proc POST 白名单(PRC_省医保工资表 ×1=PD.5 假户头腿)
夹具: tc9w1 三行(10210001..03·499203·499901·'ZZ492ZZZZZZ1'·atc9w1='3'·abp016='1')/
  tc9w2 两行(10220001..02·499201·499902·'ZZ492ZZZZZZ2')/aa03 一行(499901·彩虹492测试户头)
  ——自插自清·1e7 外·生产域零触碰(PA/PB/PC 夹具域·PD.5 假户头 999903 无 aa03 行=门 2 err
  早退零写入)。aa030 numeric(6,0) 列宽门=6 位键(API 探针 local-r1 overflow 课)。
跑法: python3 -u scripts/ddcp492/ui492_probe.py [BASE] [RUN] [PGMODE]  (.70: BASE=
  http://172.16.0.70:18080 PGMODE=70 REG_SSH=1·夹具经 ssh 落 .70 PG)
护栏: 无 -I 有 site-packages·无 ulimit(Chromium 族禁用·448 边界)·PIPESTATUS 取真 rc。
"""
import re, shlex, subprocess, sys, urllib.request, urllib.parse
import xlrd
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"
if PGMODE not in ("local", "ssh70"):  # 单587: fail-fast 在任何腿前(540 param-guard 律族·ui409w3 同形)——原 SSH70 判 "70" 缩写漂移字面量(传 ssh70 反落 False→.70 腿静默读本地 DSN·全仓字面量普查 587 收敛)
    sys.exit(f"PGMODE 非法({PGMODE!r}): 只收 local|ssh70·否则静默回落本地 DSN=.70 腿假红")
SSH70 = PGMODE == "ssh70"  # 单587: 字面量统一 local|ssh70(多数派形·原 "70" 缩写=与 585 probe 同病)
print(f"== ui492 {RUN} base={BASE} pg={PGMODE} ==")
fails, errs, badresp, posts, wb_gets, dlgs, pops = [], [], [], [], [], [], []
NTOT = 0


def chk(name, cond, detail=""):
    global NTOT
    NTOT += 1
    print(("✅ " if cond else "❌ ") + name + (f"  [{detail}]" if detail and not cond else ""))
    if not cond:
        fails.append(name)


def sql(q):
    if SSH70:
        argv = ["ssh", "-o", "BatchMode=yes", "vodserver@172.16.0.70",
                "PGPASSWORD=rcpq_dev psql -h 127.0.0.1 -U rcpq -d rainbow_rcpq -tAc " + shlex.quote(q)]
    else:
        argv = ["psql", "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq", "-tAc", q]
    r = subprocess.run(argv, capture_output=True, text=True, timeout=90)
    if r.returncode != 0:
        print("SQL-ERR:", q[:150], (r.stderr or "").splitlines()[:1])
    return (r.stdout or "").strip()


def btn(pane, label):
    return pane.locator("button", has_text=re.compile(f"^{label}$"))  # 405/488 课: anchored 形


def tip_of(pg, b):
    b.hover()  # 435 课: wb-dsf-tip=el-tooltip·悬停读 el-popper
    pg.wait_for_timeout(800)
    ps = pg.locator(".el-popper:visible")
    return ps.last.text_content() if ps.count() else ""


def toast_of(pg, text):
    loc = pg.locator(f".el-message:has-text('{text}')")
    return loc.last.text_content() if loc.count() else ""


def goto_sub(pg, sub):
    posts.clear(); wb_gets.clear(); pops.clear()
    pg.goto(BASE + f"/?tab=report&sub={sub}", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1800)
    return pg.locator(f"[id='pane-{sub}']")


JS_SETUP = "() => { window.__t = WB.pages.report.setup(); return 'ok'; }"

# ── 夹具(=API 探针 S0 域·自插自清) ──
W1C = "atc9w0, baz001, aae002, aaa030, aaa100, atc9w1, abp016, aaa005, aac003, abp005, aac002, aaa302_1"
W1V = [
    "10210001, 10210011, 499203, 499901, 'ZZ492ZZZZZZ1', '3', '1', '彩虹甲单位', '甲四九二', 'ZZ9201AA', '220100194901014921', 49211",
    "10210002, 10210012, 499203, 499901, 'ZZ492ZZZZZZ1', '3', '1', '彩虹乙单位', '乙四九二', 'ZZ9202BB', '220100199202024922', NULL",
    "10210003, 10210013, 499203, 499901, 'ZZ492ZZZZZZ1', '3', '1', '彩虹丙单位', '丙四九二', 'ZZ9203CC', '220100198706084923', 49213",
]
W2C = "atc9w0, aae002, aaa030, aaa100, atc9w1, abp001, aac002, aac003, abp005, abp006, abp004, abp007, abp008, abp009, abp00a, abp00b, abp00c, abp00d, abp00e, abp00f, abp00g, abp00h, abp00i, abp00j, abp00k, aab004, zynum"
W2V = [
    "10220001, 499201, 499902, 'ZZ492ZZZZZZ2', '1', '492AA', '220100194901014921', '戊四九二', '920001', '长春市', '2', '19900101', '20150301', '1', '11', '10', '10', '130102199001014921', '130000', '0431-8492', '长春市XYZ路492号', '130000', '1', '20200101', '4920.00', '彩虹492单位', 'Z492注1'",
    "10220002, 499201, 499902, 'ZZ492ZZZZZZ2', '1', '492BB', '220100199202024922', '己四九二', '920002', '长春市', '1', '19920202', '20200202', '2', '12', '20', '20', '130102199202024922', '130022', '0431-8493', '吉林市XYZ路492号', '130022', '2', '20210101', '3920.00', '彩虹492单位', ''",
]


def fixture_up():
    sql("DELETE FROM aa03 WHERE aaa030=499901")
    sql("DELETE FROM tc9w2 WHERE atc9w0 IN (10220001,10220002)")
    sql("DELETE FROM tc9w1 WHERE atc9w0 IN (10210001,10210002,10210003)")
    for v in W1V:
        sql(f"INSERT INTO tc9w1 ({W1C}) VALUES ({v})")
    for v in W2V:
        sql(f"INSERT INTO tc9w2 ({W2C}) VALUES ({v})")
    sql("INSERT INTO aa03 (aaa030, aaa031) VALUES (499901, '彩虹492测试户头')")
    return (sql("SELECT count(1) FROM tc9w1 WHERE aaa030=499901"),
            sql("SELECT count(1) FROM tc9w2 WHERE aaa030=499902"),
            sql("SELECT count(1) FROM aa03 WHERE aaa030=499901"))


def fixture_dn():
    sql("DELETE FROM aa03 WHERE aaa030=499901")
    sql("DELETE FROM tc9w2 WHERE atc9w0 IN (10220001,10220002)")
    sql("DELETE FROM tc9w1 WHERE atc9w0 IN (10210001,10210002,10210003)")
    return (sql("SELECT count(1) FROM tc9w1 WHERE aaa030=499901"),
            sql("SELECT count(1) FROM tc9w2 WHERE aaa030=499902"),
            sql("SELECT count(1) FROM aa03 WHERE aaa030=499901"))


with sync_playwright() as pw:
    br = pw.chromium.launch()
    pg = br.new_page(viewport={"width": 1700, "height": 1400})
    __import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单589: 登录腿补齐(585 改④形残余面收口·658 leg9 定谳守卫开罐 302 超时之祸·凭据 env RCPQ575_PW fail-fast 零落盘)
    bauth.bpage(pg, BASE)  # 单589: 登录腿(context 注 cookie·守卫开罐形·.70 双态活证)
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:160]))
    pg.on("console", lambda m: errs.append("console: " + m.text[:160])
          if re.search(r"not defined|Cannot read|is not a function|(undefined|null)[^.]*properties", m.text) else None)
    pg.on("response", lambda r: badresp.append(f"{r.status} {r.url[-90:]}")
          if r.status >= 400 and any(s in r.url for s in ("/proc/", "/interaction/", "/wb/", "/codes")) else None)
    pg.on("dialog", lambda d: (dlgs.append(d.type), d.dismiss()))
    pg.context.on("page", lambda p: pops.append(p.url[-100:]))

    def on_req(r):
        try:
            u = urllib.parse.unquote(r.url)
            if r.method == "POST" and ("/proc/" in u or "/interaction/" in u or "/wb/" in u):
                posts.append(u[-110:])
            if r.method == "GET" and "/wb/" in u:
                wb_gets.append(u[-110:])
        except Exception:
            pass
    pg.on("request", on_req)

    fu = fixture_up()
    chk("S0 夹具三域在役(tc9w1=3/tc9w2=2/aa03=1)", fu == ("3", "2", "1"), f"{fu}")

    # ══ PA af 导出减员 ══
    pane = goto_sub(pg, "af")
    jy_b = btn(pane, "导出减员")
    chk("PA.1 导出减员键在 af 面(count>=1)+ax 面无(不串页)",
        jy_b.count() >= 1 and btn(pg.locator("[id='pane-ax']"), "导出减员").count() == 0,
        f"af={jy_b.count()}")
    chk("PA.2 tip verbatim 锚(jsid_jy/jsp:113/doJy :293-316/行数门半角/blob 文件名)",
        all(s in (tip_of(pg, jy_b.first) or "") for s in
            ("jsid_jy", "tdcaf_cont.jsp:113", "doJy :293-316", "无可导出数据!", "市医保减员登记表.xls")),
        (tip_of(pg, jy_b.first) or "")[:80])
    pg.evaluate(JS_SETUP); pg.wait_for_timeout(300)
    pg.evaluate("() => { window.__t.st.grids.af.total = 0; }")
    jy_b.first.click(); pg.wait_for_timeout(900)
    chk("PA.3 渲染行数门点击(total=0)=「无可导出数据!」半角+零 af-jy-export GET(装配噪声不计)",
        toast_of(pg, "无可导出数据!") != "" and not any("af-jy-export" in u for u in wb_gets),
        f"toast={toast_of(pg, '无可导出数据!')!r} hits={[u for u in wb_gets if 'af-jy-export' in u]}")
    n_g0 = len(wb_gets)
    pg.evaluate("""() => { const t = window.__t;
      t.st.grids.af.total = 3; t.st.aaa030 = ''; t.st.aae002 = '499203'; t.st.aaa020 = 'ZZ492ZZZZZZ1'; }""")
    jy_b.first.click(); pg.wait_for_timeout(900)
    chk("PA.4 户头门(aaa030 空)=「请先选择险金户头名称!」半角+零 /wb/ GET",
        toast_of(pg, "请先选择险金户头名称!") != "" and len(wb_gets) == n_g0,
        f"toast={toast_of(pg, '请先选择险金户头名称!')!r} wb_gets={len(wb_gets)}")
    # PA.5 夹具域实弹 blob(expect_response 先开窗后动作·downloadBlob 文件名捕获)
    with pg.expect_response(lambda r: "/wb/af-jy-export" in r.url, timeout=15000) as ri:
        blob_ret = pg.evaluate("""async () => { const t = window.__t;
          window.__dl = null; const _d = t.api.downloadBlob;
          t.api.downloadBlob = (b, n) => { window.__dl = n; };
          t.st.aaa030 = '499901';
          try { await t.afJyExp('af'); } finally { t.api.downloadBlob = _d; }
          return window.__dl; }""")
    resp = ri.value
    blob = resp.body()
    sh = xlrd.open_workbook(file_contents=blob).sheet_by_name("Sheet1")
    d8 = [sh.cell_value(8, c) for c in range(10)]
    d9 = [sh.cell_value(9, c) for c in range(10)]
    chk("PA.5 夹具域实弹 blob(/wb/af-jy-export·vnd.ms-excel·nrows=18·row8 甲·row9 乙·c5=减员)",
        "vnd.ms-excel" in resp.headers.get("content-type", "")
        and sh.nrows == 18
        and d8 == ["", "彩虹甲单位", "甲四九二", "9201", "220100194901014921", "减员", "", "", "", ""]
        and d9[1] == "彩虹乙单位" and d9[3] == "9202" and d9[5] == "减员",
        f"ct={resp.headers.get('content-type')} nrows={sh.nrows} d8={d8} blob_ret={blob_ret}")
    chk("PA.5b downloadBlob 文件名 verbatim(市医保减员登记表.xls·成功静默零 toast)",
        blob_ret == "市医保减员登记表.xls" and toast_of(pg, "减员") == "",
        f"dl={blob_ret!r}")

    # ══ PB af 减员表格 ══
    pane = goto_sub(pg, "af")
    jybg_b = btn(pane, "减员表格")
    chk("PB.1 减员表格键在 af 面(count>=1)+ax 面无",
        jybg_b.count() >= 1 and btn(pg.locator("[id='pane-ax']"), "减员表格").count() == 0,
        f"af={jybg_b.count()}")
    chk("PB.2 tip verbatim 锚(jsid_jybg/jsp:115/doPrint :351-375/788f40a5/门半角/无 PRC 前置)",
        all(s in (tip_of(pg, jybg_b.first) or "") for s in
            ("jsid_jybg", "tdcaf_cont.jsp:115", "doPrint :351-375", "788f40a5", "请校验必录项!", "无 PRC 前置")),
        (tip_of(pg, jybg_b.first) or "")[:80])
    pg.evaluate(JS_SETUP); pg.wait_for_timeout(300)
    pg.evaluate("() => { const t = window.__t; t.st.aaa030 = ''; t.st.aae002 = '499203'; }")
    jybg_b.first.click(); pg.wait_for_timeout(900)
    chk("PB.3 渲染门点击(aaa030 空)=「请校验必录项!」半角+零 popup",
        toast_of(pg, "请校验必录项!") != "" and len(pops) == 0,
        f"toast={toast_of(pg, '请校验必录项!')!r} pops={pops}")
    with pg.expect_popup(timeout=15000) as pi:
        pg.evaluate("""() => { const t = window.__t;
          t.st.aaa030 = '499901'; t.st.aae002 = '499203'; t.st.aaa020 = 'ZZ492ZZZZZZ1';
          t.afJybg(); }""")
    pop = pi.value
    pop.wait_for_load_state("networkidle", timeout=30000)
    phtml = pop.content()
    title_td = pop.locator("td[colspan='9']").first.text_content() if pop.locator("td[colspan='9']").count() else ""
    pop.close()
    chk("PB.4 夹具域真开窗 788(标题 colspan=9 td·彩虹甲单位/9201/18 位+ds4 正腿 户头名+填报日期 now 形)",
        title_td == "基本医疗保险参保登记表"
        and "彩虹甲单位" in phtml and "9201" in phtml
        and "220100194901014921" in phtml
        and "单位名称：彩虹492测试户头" in phtml
        and re.search(r"填报日期：\d{4}年\d{2}月\d{2}日", phtml) is not None,
        f"url={pop.url[-80:]} title={title_td!r}")

    # ══ PC ax 导出新参保 ══
    pane = goto_sub(pg, "ax")
    xcb_b = btn(pane, "导出新参保")
    chk("PC.1 导出新参保键在 ax 面(count>=1)+af 面无",
        xcb_b.count() >= 1 and btn(pg.locator("[id='pane-af']"), "导出新参保").count() == 0,
        f"ax={xcb_b.count()}")
    chk("PC.2 tip verbatim 锚(jsid_export/jsp:124/doExport :316-336/blob 名/裁定⑦ col21)",
        all(s in (tip_of(pg, xcb_b.first) or "") for s in
            ("jsid_export", "tdcax_cont.jsp:124", "doExport :316-336", "省医保新参保报盘", "col21 zynum 无头尾列=裁定⑦")),
        (tip_of(pg, xcb_b.first) or "")[:80])
    pg.evaluate(JS_SETUP); pg.wait_for_timeout(300)
    pg.evaluate("() => { window.__t.st.grids.ax.total = 0; }")
    xcb_b.first.click(); pg.wait_for_timeout(900)
    chk("PC.3 渲染行数门点击(total=0)=「无可导出数据!」半角+零 ax-xcb-export GET(装配噪声不计)",
        toast_of(pg, "无可导出数据!") != "" and not any("ax-xcb-export" in u for u in wb_gets),
        f"toast={toast_of(pg, '无可导出数据!')!r} hits={[u for u in wb_gets if 'ax-xcb-export' in u]}")
    n_g0 = len(wb_gets)
    pg.evaluate("() => { const t = window.__t; t.st.grids.ax.total = 2; t.st.aaa030 = ''; }")
    xcb_b.first.click(); pg.wait_for_timeout(900)
    chk("PC.4 户头门(aaa030 空)=「请先选择险金户头名称!」半角+零 /wb/ GET",
        toast_of(pg, "请先选择险金户头名称!") != "" and len(wb_gets) == n_g0,
        f"toast={toast_of(pg, '请先选择险金户头名称!')!r} wb_gets={len(wb_gets)}")
    with pg.expect_response(lambda r: "/wb/ax-xcb-export" in r.url, timeout=15000) as ri:
        dl_name = pg.evaluate("""async () => { const t = window.__t;
          window.__dl = null; const _d = t.api.downloadBlob;
          t.api.downloadBlob = (b, n) => { window.__dl = n; };
          t.st.aaa030 = '499902'; t.st.aae002 = '499201'; t.st.aaa020 = 'ZZ492ZZZZZZ2';
          try { await t.axXcbExp('ax'); } finally { t.api.downloadBlob = _d; }
          return window.__dl; }""")
    resp = ri.value
    sh = xlrd.open_workbook(file_contents=resp.body()).sheet_by_name("批量导入")
    r1v = [sh.cell_value(1, c) for c in range(21)]
    chk("PC.5 夹具域 blob(/wb/ax-xcb-export·row1 21 列头值 verbatim·row2 492AA/4920.00/Z492注1·row3 己 zynum 空·nrows=4)",
        r1v[0] == "证件类型*" and r1v[19] == "工资*(保留两位小数)" and r1v[20] == "单位名称"
        and sh.cell_value(2, 0) == "492AA" and sh.cell_value(2, 2) == "戊四九二"
        and sh.cell_value(2, 19) == "4920.00" and sh.cell_value(2, 21) == "Z492注1"
        and sh.cell_value(3, 0) == "492BB" and sh.cell_value(3, 2) == "己四九二"
        and sh.cell_value(3, 21) == "" and sh.nrows == 4,
        f"nrows={sh.nrows} r2c0={sh.cell_value(2,0)!r} r2c21={sh.cell_value(2,21)!r} dl={dl_name!r}")
    chk("PC.5b downloadBlob 文件名 verbatim(省医保新参保报盘.xls·成功静默零 toast)",
        dl_name == "省医保新参保报盘.xls" and toast_of(pg, "新参保") == "", f"dl={dl_name!r}")

    # ══ PD ax 生成工资表打印版 ══
    pane = goto_sub(pg, "ax")
    gzbs = btn(pane, "生成工资表")
    chk("PD.1 同名双键 count==2(ax 面 486 user+492 print 分立)+af 面无",
        gzbs.count() == 2 and btn(pg.locator("[id='pane-af']"), "生成工资表").count() == 0,
        f"ax={gzbs.count()}")
    tips = [(tip_of(pg, gzbs.nth(i)) or "") for i in range(2)]
    user_tip = next((t for t in tips if "doCreate1" in t), "")
    print_tip = next((t for t in tips if "本键 icon print" in t), "")
    chk("PD.2 双 tip icon 辨析(user 支 doCreate1 缺 icon print·print 支 jsid_print/本键 icon print/02c4dbaa/489 裁②)",
        user_tip != "" and "icon print" not in user_tip
        and all(s in print_tip for s in ("jsid_print", "tdcax_cont.jsp:130", "doPrint :505-529",
                                         "本键 icon print", "02c4dbaa", "489 裁②")),
        f"user={user_tip[:60]} print={print_tip[:60]}")
    pg.evaluate(JS_SETUP); pg.wait_for_timeout(300)
    pg.evaluate("() => { const t = window.__t; t.st.aaa030 = ''; t.st.aae002 = '202110'; }")
    n_post0 = len([u for u in posts if "/proc/" in u])
    gzbs.first.click(); pg.wait_for_timeout(900)
    chk("PD.3 渲染门点击(aaa030 空)=「请校验必录项!」半角+零 proc POST",
        toast_of(pg, "请校验必录项!") != "" and len([u for u in posts if "/proc/" in u]) == n_post0,
        f"toast={toast_of(pg, '请校验必录项!')!r} posts={len(posts)}")
    cap = pg.evaluate("""async () => { const t = window.__t;
      const _p = t.api.proc, _o = window.open;
      window.__proc = null; window.__opened = null;
      try {
        t.api.proc = async (n, p) => { window.__proc = {n, p}; return {appCode: 1, msg: null}; };
        window.open = (u) => { window.__opened = u; return null; };
        t.st.aaa030 = '1'; t.st.aae002 = '202110'; t.st.aaa020 = '229900000000';
        await t.gzbPrint();
        return {proc: window.__proc, opened: window.__opened};
      } finally { t.api.proc = _p; window.open = _o; } }""")
    opened = cap.get("opened") or ""
    qs = urllib.parse.parse_qs(urllib.parse.urlparse(opened).query)
    chk("PD.4 proc monkeypatch 载荷四参+window.open 六参全断(reportId=02c4dbaa/aae002/aaa030/aaa020/y=2021/m=10)+无「生成成功」toast(裁定⑨)",
        cap.get("proc", {}).get("n", "").endswith("PRC_省医保工资表")
        and cap.get("proc", {}).get("p", {}).get("aaa030") == "1"
        and cap.get("proc", {}).get("p", {}).get("aae002") == "202110"
        and cap.get("proc", {}).get("p", {}).get("aaa110") == "229900000000"
        and "aae011" in (cap.get("proc", {}).get("p") or {})
        and "reportId=02c4dbaa-d772-4c0d-9c31-2f829fdf6902" in opened
        and qs.get("aae002") == ["202110"] and qs.get("aaa030") == ["1"]
        and qs.get("aaa020") == ["229900000000"] and qs.get("y") == ["2021"] and qs.get("m") == ["10"]
        and toast_of(pg, "生成成功") == "",
        f"proc={cap.get('proc')} opened={opened[:110]}")
    bp0 = sql("SELECT count(1) FROM tc9w_bp07 WHERE aaa030=999903")
    cap5 = pg.evaluate("""async () => { const t = window.__t;
      const _o = window.open; window.__opened = null;
      try {
        window.open = (u) => { window.__opened = u; return null; };
        t.st.aaa030 = '999903'; t.st.aae002 = '499202'; t.st.aaa020 = 'ZZ492ZZZZZZ3';
        await t.gzbPrint();
        return window.__opened;
      } finally { window.open = _o; } }""")
    pg.wait_for_timeout(900)
    bp1 = sql("SELECT count(1) FROM tc9w_bp07 WHERE aaa030=999903")
    chk("PD.5 假户头 999903 直调实弹(门2 err 零副作用·DELETE 未达)=「查询险金户头名称出错」toast+零 popup+零 open+bp07 零变",
        toast_of(pg, "查询险金户头名称出错") != "" and len(pops) == 0 and cap5 is None
        and bp0 == "0" and bp1 == "0",
        f"toast={toast_of(pg, '查询险金户头名称出错')!r} pops={pops} opened={cap5!r} bp07={bp0}->{bp1}")

    # ══ PE served 静态腿 ══
    served = urllib.request.urlopen(BASE + "/js/pages/report.js", timeout=15).read().decode("utf-8")
    chk("PE served 源八锚 verbatim(afJyExp/af-jy-export/afJybg/788f40a5/axXcbExp/ax-xcb-export/gzbPrint/02c4dbaa)",
        all(s in served for s in ("afJyExp(K.key)", '"/wb/af-jy-export?"', "afJybg()",
                                  "reportId=788f40a5-a063-4085-9802-5dd1e8eba01f",
                                  "axXcbExp(K.key)", '"/wb/ax-xcb-export?"', "gzbPrint()",
                                  "reportId=02c4dbaa-d772-4c0d-9c31-2f829fdf6902")),
        str([s for s in ("afJyExp(K.key)", '"/wb/af-jy-export?"', "afJybg()", "788f40a5-a063",
                         "axXcbExp(K.key)", '"/wb/ax-xcb-export?"', "gzbPrint()", "02c4dbaa-d772")
             if s not in served]))

    # ══ PX 汇总 ══
    proc_posts = [u for u in posts if "/proc/" in u]
    chk("PX.1 零 interaction POST+proc POST 白名单(省医保工资表 ×1=PD.5 假户头腿)",
        len([u for u in posts if "/interaction/" in u]) == 0
        and len(proc_posts) == 1 and "PRC_省医保工资表" in proc_posts[0],
        f"proc={proc_posts} n_int={len([u for u in posts if '/interaction/' in u])}")
    chk("PX.2 零 pageerror/console 致命", len(errs) == 0, "; ".join(errs[:3]))
    chk("PX.3 零 API>=400(proc/interaction/wb/codes)", len(badresp) == 0, "; ".join(badresp[:3]))
    chk("PX.4 零原生 dialog", len(dlgs) == 0, f"{dlgs}")

    dn = fixture_dn()
    chk("S9 清场零残留(w1=0/w2=0/aa03=0)", dn == ("0", "0", "0"), f"{dn}")

    print(f"\n== ui492 {RUN} {PGMODE}: {NTOT - len(fails)}/{NTOT} PASS" +
          (f" · FAIL={fails}" if fails else " · ALL-PASS") + " ==")
    br.close()
sys.exit(1 if fails else 0)
