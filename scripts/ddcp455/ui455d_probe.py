#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui455d_probe.py — 单455 批C 乙一波(report.js af/ax/be 模板同形 10 键)UI 级实弹(playwright·纯读形).

探针形申报(v3·dev-loop 定谳): 名单(TC9W)网格无查询钮=既有设计(数据唯 gen 写过程/pager 两入口,
  gen=/proc 写=探针禁); 且本仓 Vue=prod 包(index.html mount 后 _instance=null·__vueParentComponent
  全无=dev 句柄剥离, run-local-2 实拍 notfound)→setupState 直调不可达。v3 承载=**WB.pages.report
  .setup() 直调**(组件 options.setup 原函数·渲染实例同源同闭包):
  · PD/行实拍/清空/导出四腿=真生产函数真请求真数据(loadGrid→GET /interaction/REQ-*·expMd→POST
    export-csv+真下载·clrCond→真清)——非旁路;
  · 差异申报: ①setup 独立调用时 onMounted(onMountedAll) 无活跃实例=no-op(prod)→fresh st.aae002="",
    expMd aae002 空串=引擎跳过(vs 渲染实例带当前月)——列头/POST/下载断言不受影响·行集或含跨月行,
    如实记; ②fresh st 与渲染实例不同源→渲染网格 DOM 行数不断言, 行实拍拍 fresh st 生产态;
  · 渲染面(按钮/悬停 tip/清空点击)全部真 UI 操作不变——清空键点击即渲染实例真 clrCond
    (含 be bare alert() 剔除的 dialog 零计数验证)。

断言面:
  PA tdcaf: PA.1 清空条件/重置/导出/网格导出四键在页·PA.2 四 tip verbatim(af 清空锚
     tdcaf_cont.js:335-350·af 重置锚 tdcaf_cont.js:114-118·af 导出 6 列 title verbatim「医保个人编号,
     证件号码,姓名,所属单位,变更原因,变更时间」·af 网格导出锚 tdcaf_cont.jsp:107)
     PA.3 清空=零写 POST(渲染点击)+生产 st 网格清实拍(setup 直调)
  PB tdcax: PB.1 三键在页+PB.2 三 tip(省直 229900000000·tdcax_cont.js:129-133·tdcax_cont.jsp:188)
     PB.3 同 PA.3  PB.4 ax 无「导出」键
  PC tdcbe: PC.1 三键在页+PC.2 三 tip(be 清空锚「alert() 调试残留…裁④剔除」·tdcbe_cont.js:113-118
     ·be 导出 6 列 verbatim「医保个人编号,姓名,公民身份号码,变更原因,变更时间,单位名称」)
     PC.3 同 PA.3  PC.4 be 无「网格导出」键
  PD loadGrid 分面 REQ 实拍(名单表分立承载=批C 乙一波现役缺陷修): PD.1 af→REQ-tdcaf_cont-tc9w1Store-Q
     PD.2 ax→REQ-tdcax_cont-tc9w2Store-Q·PD.3 be 同左·PD.4 a→REQ-tdca_cont-tc9wStore-Q(回归)
  PE 导出真下载腿: PE.1 af→download+export-csv POST+6 列头 verbatim·PE.2 be 同(be 列序)
     (tc9w1 27375/tc9w2 5000 行·空条件=全量已 curl 实拍)
  PF 回归: PF.1 a 面 三键仍在·PF.2 bo 清空/重置·PF.3 ag 清空/重置·PF.4 ay 网格导出
  PX: 零 pageerror/console 致命·零 API>=400·零 dialog(be 清空条件=旧 doReset bare alert() 残留
     剔除=三面渲染点击全程 dialog 计 0)
跑法: python3 -u scripts/ddcp455/ui455d_probe.py [BASE] [RUN] [PGMODE]
护栏: 无 -I 有 site-packages·无 ulimit(Chromium 族禁用·448 边界)·PIPESTATUS 取真 rc。
"""
import re, sys, urllib.parse
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"
print(f"== ui455d {RUN} base={BASE} pgmode={PGMODE} ==")
fails, errs, badresp, posts, gets, dlgs = [], [], [], [], [], []
NTOT = 0

def chk(name, cond, detail=""):
    global NTOT
    NTOT += 1
    print(("✅ " if cond else "❌ ") + name + (f"  [{detail}]" if detail and not cond else ""))
    if not cond:
        fails.append(name)

def tip_of(pg, scope, btn):
    btn.hover()  # 435 课: wb-dsf-tip=el-tooltip·悬停读 el-popper
    pg.wait_for_timeout(800)
    pops = pg.locator(".el-popper:visible")
    return pops.last.text_content() if pops.count() else ""

def write_posts(seq):
    return [u for u, _ in seq if "/proc/" in u or "/interaction/" in u or "/wb/" in u]

def goto_sub(pg, sub):
    posts.clear(); gets.clear()
    pg.goto(BASE + f"/?tab=report&sub={sub}", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1800)
    return pg.locator(f"[id='pane-{sub}']")

JS_FIRE = """(sub) => { window.__t = WB.pages.report.setup(); window.__t.loadGrid(sub, 1); return 'fired'; }"""
JS_CLEAR = """(sub) => { window.__t.clrCond(sub); return 'cleared'; }"""
JS_SNAP = """(sub) => { const g = window.__t.st.grids[sub]; return { n: g.rows.length, total: g.total }; }"""

def fire_rows(pg, sub, tag):
    # v3: setup 直调真生产 loadGrid(头注申报)——GET 真发+行实拍拍 fresh st 生产态
    r = pg.evaluate(JS_FIRE, sub)
    pg.wait_for_timeout(1700)
    snap = pg.evaluate(JS_SNAP, sub)
    chk(f"{tag}-pre {sub} 名单有行(生产 st·setup 直调)", r == "fired" and snap["n"] > 0,
        f"r={r} snap={snap}")
    return snap["n"]

with sync_playwright() as pw:
    br = pw.chromium.launch()
    pg = br.new_page(viewport={"width": 1700, "height": 1400})
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:160]))
    pg.on("console", lambda m: errs.append("console: " + m.text[:160])
          if re.search(r"not defined|Cannot read|is not a function|(undefined|null)[^.]*properties", m.text) else None)
    pg.on("response", lambda r: badresp.append(f"{r.status} {r.url[-90:]}")
          if r.status >= 400 and any(s in r.url for s in ("/proc/", "/interaction/", "/wb/", "/codes")) else None)
    pg.on("dialog", lambda d: (dlgs.append(d.type), d.dismiss()))
    def on_req(r):
        try:
            u = urllib.parse.unquote(r.url)
            if r.method == "POST" and ("/proc/" in u or "/interaction/" in u or "/wb/" in u):
                posts.append((u[-110:], None))
            if r.method == "GET" and "/interaction/REQ-" in u:
                gets.append((u[-130:], None))
        except Exception:
            pass
    pg.on("request", on_req)

    # ══ PD.4 先拍 a 面回归 REQ ══
    pane = goto_sub(pg, "a")
    gets.clear()
    pg.evaluate(JS_FIRE, "a"); pg.wait_for_timeout(1400)
    chk("PD.4 a 面名单 GET 含 REQ-tdca_cont-tc9wStore-Q(回归)",
        any("REQ-tdca_cont-tc9wStore-Q" in u for u, _ in gets), f"gets={[u for u,_ in gets][:2]}")

    # ══ PA tdcaf ══
    pane = goto_sub(pg, "af")
    gets.clear()
    pg.evaluate(JS_FIRE, "af"); pg.wait_for_timeout(1400)
    chk("PD.1 af 名单 GET 含 REQ-tdcaf_cont-tc9w1Store-Q(分面承载)",
        any("REQ-tdcaf_cont-tc9w1Store-Q" in u for u, _ in gets), f"gets={[u for u,_ in gets][:2]}")
    clr_b = pane.locator("button:has-text('清空条件')").first
    rst_b = pane.locator("button:has-text('重置')", has_not_text="清空").first
    mgd_b = pane.get_by_role("button", name="导出", exact=True)
    grid_b = pane.locator("button:has-text('网格导出')").first
    chk("PA.1 af 清空条件/重置/导出/网格导出四键在页",
        all(b.count() >= 1 and b.is_visible() for b in (clr_b, rst_b, mgd_b, grid_b)),
        f"clr={clr_b.count()} rst={rst_b.count()} mgd={mgd_b.count()} grid={grid_b.count()}")
    t = tip_of(pg, pane, clr_b)
    chk("PA.2a af 清空 tip 锚 tdcaf_cont.js:335-350", "tdcaf_cont.js:335-350" in t, f"tip={t[:90]}")
    t = tip_of(pg, pane, rst_b)
    chk("PA.2b af 重置 tip 锚 tdcaf_cont.js:114-118", "tdcaf_cont.js:114-118" in t, f"tip={t[:90]}")
    t = tip_of(pg, pane, mgd_b)
    chk("PA.2c af 导出 tip 6 列 title verbatim", "医保个人编号,证件号码,姓名,所属单位,变更原因,变更时间" in t, f"tip={t[:120]}")
    t = tip_of(pg, pane, grid_b)
    chk("PA.2d af 网格导出 tip 锚 tdcaf_cont.jsp:107", "tdcaf_cont.jsp:107" in t, f"tip={t[:90]}")
    n0 = fire_rows(pg, "af", "PA")
    posts.clear(); clr_b.click(); pg.wait_for_timeout(1100)  # 渲染实例真 clrCond
    chk("PA.3a af 清空=零写 POST(渲染点击)", len(write_posts(posts)) == 0, f"posts={write_posts(posts)[:3]}")
    pg.evaluate(JS_FIRE, "af"); pg.wait_for_timeout(1700)  # fresh st 复载
    pg.evaluate(JS_CLEAR, "af"); pg.wait_for_timeout(400)
    n1 = pg.evaluate(JS_SNAP, "af")
    chk("PA.3b af 清空=生产 st 网格清实拍", n0 > 0 and n1["n"] == 0, f"n0={n0} after={n1}")

    # ══ PE.1 af 导出真下载腿 ══
    pane = goto_sub(pg, "af")
    pg.evaluate(JS_FIRE, "af"); pg.wait_for_timeout(1700)
    tot = pg.evaluate(JS_SNAP, "af")
    chk("PE1-pre af 生产 st 有数据(g.total>0 过行数门)", tot["total"] > 0, f"snap={tot}")
    posts.clear()
    with pg.expect_download(timeout=20000) as dl:
        pg.evaluate("() => window.__t.expMd('af')")
    body = open(dl.value.path(), "rb").read()
    head = body[:200].decode("utf-8-sig", errors="replace")
    chk("PE.1 af 导出=download+export-csv POST+6 列头 verbatim",
        any("export-csv" in u for u, _ in posts) and len(body) > 20
        and head.startswith("医保个人编号,证件号码,姓名,所属单位,变更原因,变更时间"),
        f"posts={[u for u,_ in posts][:2]} bytes={len(body)} head={head[:80]}")

    # ══ PB tdcax ══
    pane = goto_sub(pg, "ax")
    gets.clear()
    pg.evaluate(JS_FIRE, "ax"); pg.wait_for_timeout(1400)
    chk("PD.2 ax 名单 GET 含 REQ-tdcax_cont-tc9w2Store-Q(分面承载)",
        any("REQ-tdcax_cont-tc9w2Store-Q" in u for u, _ in gets), f"gets={[u for u,_ in gets][:2]}")
    clr_b = pane.locator("button:has-text('清空条件')").first
    rst_b = pane.locator("button:has-text('重置')", has_not_text="清空").first
    grid_b = pane.locator("button:has-text('网格导出')").first
    mgd_b = pane.get_by_role("button", name="导出", exact=True)
    chk("PB.1 ax 清空条件/重置/网格导出三键在页",
        all(b.count() >= 1 and b.is_visible() for b in (clr_b, rst_b, grid_b)),
        f"clr={clr_b.count()} rst={rst_b.count()} grid={grid_b.count()}")
    chk("PB.4 ax 无「导出」键(be/af 专属·精确门)", mgd_b.count() == 0, f"n={mgd_b.count()}")
    t = tip_of(pg, pane, clr_b)
    chk("PB.2a ax 清空 tip 锚含省直默认 229900000000 回填", "229900000000" in t, f"tip={t[:110]}")
    t = tip_of(pg, pane, rst_b)
    chk("PB.2b ax 重置 tip 锚 tdcax_cont.js:129-133", "tdcax_cont.js:129-133" in t, f"tip={t[:90]}")
    t = tip_of(pg, pane, grid_b)
    chk("PB.2c ax 网格导出 tip 锚 tdcax_cont.jsp:188", "tdcax_cont.jsp:188" in t, f"tip={t[:90]}")
    n0 = fire_rows(pg, "ax", "PB")
    posts.clear(); clr_b.click(); pg.wait_for_timeout(1100)
    chk("PB.3a ax 清空=零写 POST(渲染点击)", len(write_posts(posts)) == 0, f"posts={write_posts(posts)[:3]}")
    pg.evaluate(JS_FIRE, "ax"); pg.wait_for_timeout(1700)
    pg.evaluate(JS_CLEAR, "ax"); pg.wait_for_timeout(400)
    n1 = pg.evaluate(JS_SNAP, "ax")
    chk("PB.3b ax 清空=生产 st 网格清实拍", n0 > 0 and n1["n"] == 0, f"n0={n0} after={n1}")

    # ══ PC tdcbe ══
    pane = goto_sub(pg, "be")
    gets.clear()
    pg.evaluate(JS_FIRE, "be"); pg.wait_for_timeout(1400)
    chk("PD.3 be 名单 GET 含 REQ-tdcax_cont-tc9w2Store-Q(同 tc9w2 复用)",
        any("REQ-tdcax_cont-tc9w2Store-Q" in u for u, _ in gets), f"gets={[u for u,_ in gets][:2]}")
    clr_b = pane.locator("button:has-text('清空条件')").first
    rst_b = pane.locator("button:has-text('重置')", has_not_text="清空").first
    mgd_b = pane.get_by_role("button", name="导出", exact=True)
    grid_b = pane.locator("button:has-text('网格导出')").first
    chk("PC.1 be 清空条件/重置/导出三键在页",
        all(b.count() >= 1 and b.is_visible() for b in (clr_b, rst_b, mgd_b)),
        f"clr={clr_b.count()} rst={rst_b.count()} mgd={mgd_b.count()}")
    chk("PC.4 be 无「网格导出」键(gridexp 专属)", grid_b.count() == 0, f"n={grid_b.count()}")
    t = tip_of(pg, pane, clr_b)
    chk("PC.2a be 清空 tip 锚含 alert() 调试残留剔除申报", "alert() 调试残留" in t and "裁④剔除" in t, f"tip={t[:110]}")
    t = tip_of(pg, pane, rst_b)
    chk("PC.2b be 重置 tip 锚 tdcbe_cont.js:113-118", "tdcbe_cont.js:113-118" in t, f"tip={t[:90]}")
    t = tip_of(pg, pane, mgd_b)
    chk("PC.2c be 导出 tip 6 列 title verbatim", "医保个人编号,姓名,公民身份号码,变更原因,变更时间,单位名称" in t, f"tip={t[:120]}")
    n0 = fire_rows(pg, "be", "PC")
    posts.clear(); clr_b.click(); pg.wait_for_timeout(1100)
    chk("PC.3a be 清空=零写 POST(渲染点击)", len(write_posts(posts)) == 0, f"posts={write_posts(posts)[:3]}")
    pg.evaluate(JS_FIRE, "be"); pg.wait_for_timeout(1700)
    pg.evaluate(JS_CLEAR, "be"); pg.wait_for_timeout(400)
    n1 = pg.evaluate(JS_SNAP, "be")
    chk("PC.3b be 清空=生产 st 网格清实拍", n0 > 0 and n1["n"] == 0, f"n0={n0} after={n1}")

    # ══ PE.2 be 导出真下载腿 ══
    pane = goto_sub(pg, "be")
    pg.evaluate(JS_FIRE, "be"); pg.wait_for_timeout(1700)
    tot = pg.evaluate(JS_SNAP, "be")
    chk("PE2-pre be 生产 st 有数据(g.total>0 过行数门)", tot["total"] > 0, f"snap={tot}")
    posts.clear()
    with pg.expect_download(timeout=20000) as dl:
        pg.evaluate("() => window.__t.expMd('be')")
    body = open(dl.value.path(), "rb").read()
    head = body[:200].decode("utf-8-sig", errors="replace")
    chk("PE.2 be 导出=download+export-csv POST+6 列头 verbatim(be 列序)",
        any("export-csv" in u for u, _ in posts) and len(body) > 20
        and head.startswith("医保个人编号,姓名,公民身份号码,变更原因,变更时间,单位名称"),
        f"posts={[u for u,_ in posts][:2]} bytes={len(body)} head={head[:80]}")

    # ══ PF 回归腿 ══
    pane = goto_sub(pg, "a")
    pg.wait_for_timeout(1200)
    chk("PF.1 a 面 清空条件/重置/网格导出三键仍在(甲腿不丢)",
        pane.locator("button:has-text('清空条件')").first.is_visible()
        and pane.locator("button:has-text('重置')", has_not_text="清空").first.is_visible()
        and pane.locator("button:has-text('网格导出')").first.is_visible())
    pane = goto_sub(pg, "bo")
    pg.wait_for_timeout(1200)
    chk("PF.2 bo 面 清空条件/重置仍在",
        pane.locator("button:has-text('清空条件')").first.is_visible()
        and pane.locator("button:has-text('重置')", has_not_text="清空").first.is_visible())
    pane = goto_sub(pg, "ag")
    pg.wait_for_timeout(1200)
    chk("PF.3 ag 面 清空条件/重置仍在",
        pane.locator("button:has-text('清空条件')").first.is_visible()
        and pane.locator("button:has-text('重置')", has_not_text="清空").first.is_visible())
    pane = goto_sub(pg, "ay")
    pg.wait_for_timeout(1200)
    chk("PF.4 ay 面 网格导出仍在",
        pane.locator("button:has-text('网格导出')").first.is_visible())

    # ══ PX ══
    chk("PX.1 零 pageerror/console 致命", len(errs) == 0, f"errs={errs[:3]}")
    chk("PX.2 零 API>=400", len(badresp) == 0, f"bad={badresp[:3]}")
    chk("PX.3 零 dialog(be 清空条件=旧 doReset bare alert() 残留剔除=全程三面渲染点击 dialog 计 0)",
        len(dlgs) == 0, f"dialogs={dlgs[:3]}")

    br.close()

print(f"═══ ui455d 结果: PASS {NTOT - len(fails)} / FAIL {len(fails)} ═══")
if fails:
    print("FAILS: " + "; ".join(fails))
    sys.exit(1)
print("ALL-PASS")
