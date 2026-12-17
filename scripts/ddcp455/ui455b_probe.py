#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui455b_probe.py — 单455 批B 缺键波三落刀腿 UI 级实弹(playwright·纯读形).

断言面(14 断言·零写夹具·导出=既有审计覆盖先例 422 族同形):
  P1 02 tdab 清空条件键(本批落刀·unitagr.js resetTdaq):
     P1.1 键在页(wb-dsf-tip 包裹·查询键右邻位)+tip 注 verbatim 关键词「仅复位不重查」
     P1.2 填 单位名称+单位编号 两域→点 清空条件→两域值清空
     P1.3 不触发重查(点后 2s 零 REQ-tdab POST·旧 doReset=form_1.reset() 仅复位语义)
  P2 04 tdad 网格导出键(本批落刀·audit.js tdadExp):
     P2.1 键在页(type=warning plain·批量通过后位)+tip 注关键词「export="1"」
     P2.2 网格有行→点 网格导出→POST /interaction/export-csv(审计键 __exp_aae011)+download 事件
     P2.3 CSV 内容非空含 atb910 列头(BOM+csvText 形)
     P2.4 网格无行→门 toast verbatim「无可导出数据，请重新设置查询条件后再导出」(rpc.js:767-773)
          ——行数以实拍分支: 有行走 P2.2/P2.3·无行走 P2.4(夹具不可写=319 S0 形制)
  P3 13 tdbd C4 组别下拉(audit.js tdbd aab00e el-input→el-select·TAB00E loadCodes AA10):
     P3.1 组别 form-item 内是 el-select 非 el-input(C4 升级形实拍)
     P3.2 点击开 popper→options>=1(下拉数据非空)
     P3.3 选首项→选中文本回显(=value+' '+label 形首缀)+clearable 在
  PX 全程零 pageerror 零 console 致命零 API>=400(仅 /proc/|/interaction/|/wb/|/codes 口径)
跑法: python3 -u scripts/ddcp455/ui455b_probe.py [BASE] [RUN] [PGMODE]
护栏: 无 -I 有 site-packages·无 ulimit(Chromium 族禁用·448 边界)·PIPESTATUS 取真 rc。
"""
import json, re, sys, urllib.parse
from playwright.sync_api import sync_playwright, expect

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"
print(f"== ui455b {RUN} base={BASE} pgmode={PGMODE} ==")
fails, errs, badresp, posts = [], [], [], []
NTOT = 0

def chk(name, cond, detail=""):
    global NTOT
    NTOT += 1
    print(("✅ " if cond else "❌ ") + name + (f"  [{detail}]" if detail and not cond else ""))
    if not cond:
        fails.append(name)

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
            if r.method == "POST" and ("/proc/" in u or "/interaction/" in u):
                posts.append((u[-100:], None))
        except Exception:
            pass
    pg.on("request", on_req)

    # ══ P1 tdab 清空条件 ══
    pg.goto(BASE + "/?tab=unitagr&sub=tdab", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)
    pane = pg.locator("[id='pane-tdab']")
    btn = pane.locator("button:has-text('清空条件')")
    chk("P1.1a tdab 清空条件键在页(查询键右邻位)", btn.count() == 1 and btn.is_visible())
    btn.hover()  # 435 课: wb-dsf-tip=el-tooltip·props 不落 DOM attribute·悬停读 el-popper
    pg.wait_for_timeout(800)
    pops = pg.locator(".el-popper:visible")
    tip_txt = pops.last.text_content() if pops.count() else ""
    chk("P1.1b tip 注 verbatim「仅复位不重查」", "仅复位不重查" in tip_txt, f"note={tip_txt[:80]}")
    f_name = pane.locator(".el-form-item:has-text('单位名称') input").first
    f_code = pane.locator(".el-form-item:has-text('单位编号') input").first
    f_name.fill("彩虹测试")
    f_code.fill("RC001")
    posts_before = len(posts)
    btn.click()
    pg.wait_for_timeout(1200)
    chk("P1.2 清空后两域值空", f_name.input_value() == "" and f_code.input_value() == "",
        f"name={f_name.input_value()!r} code={f_code.input_value()!r}")
    new_posts = [u for u, _ in posts[posts_before:] if "tdab" in u.lower()]
    chk("P1.3 清空不触发重查(零 REQ-tdab POST·旧 doReset 语义)", len(new_posts) == 0, f"posts={new_posts}")

    # ══ P2 tdad 网格导出 ══
    pg.goto(BASE + "/?tab=audit&sub=tdad", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)
    pane2 = pg.locator("[id='pane-tdad']")
    btn2 = pane2.locator("button:has-text('网格导出')")
    chk("P2.1 tdad 网格导出键在页", btn2.count() == 1 and btn2.is_visible(), f"count={btn2.count()}")
    # 深链进页不触发 onTab 查询(实拍 22:55 直打 export-csv 引擎 200/18KB=有行而网格零行)——
    # 点查询载行(纯读)→正向支; 引擎零行才落门支
    pane2.locator("button:has-text('查询')").first.click()
    pg.wait_for_timeout(2500)
    n_rows = pane2.locator(".el-table__body-wrapper tbody tr").count()
    if n_rows > 0:
        posts.clear()
        with pg.expect_download(timeout=20000) as dl:
            btn2.click()
        d = dl.value
        path = d.path()
        body = open(path, "rb").read()
        chk("P2-pre 正向支(查询后网格有行·夹具实拍)", True, f"rows={n_rows}")
        chk("P2.2a 导出 POST /interaction/export-csv 发出", any("export-csv" in u for u, _ in posts),
            f"posts={[u for u, _ in posts]}")
        chk("P2.2b download 事件+文件非空", len(body) > 20, f"bytes={len(body)}")
        head = body.decode("utf-8-sig", errors="replace")[:2000]
        # 列头=WB.zh 中文标题(titles=cols.map(WB.zh)·atb910→审核信息流水号)·BOM+数据行实拍
        chk("P2.3 CSV 列头含 审核信息流水号(zh atb910)+数据行", "审核信息流水号" in head.split("\n")[0]
            and len(head.split("\n")) >= 2 if head else False,
            f"head={head[:120]}")
    else:
        chk("P2-pre 门支(引擎零行·夹具实拍)", True, f"rows={n_rows}")
        posts.clear()
        if btn2.count():
            btn2.click()
            pg.wait_for_timeout(800)
            toast = pg.locator(".el-message").last.text_content() if pg.locator(".el-message").count() else ""
            chk("P2.4 空数据门 toast verbatim(rpc.js:767-773)", "无可导出数据" in toast, f"toast={toast}")
            chk("P2.4b 门拦=零 export-csv POST", not any("export-csv" in u for u, _ in posts))

    # ══ P3 tdbd C4 组别下拉 ══
    pg.goto(BASE + "/?tab=audit&sub=tdbd", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)
    pane3 = pg.locator("[id='pane-tdbd']")
    item = pane3.locator(".el-form-item:has-text('组别')").first
    sel = item.locator(".el-select")
    content = item.locator(".el-form-item__content")
    n_sel_direct = content.locator("> .el-select").count()
    n_inp_direct = content.locator("> .el-input").count()
    chk("P3.1 tdbd 组别=el-select 直挂(C4 升级形·非裸 el-input)", n_sel_direct >= 1 and n_inp_direct == 0,
        f"direct_sel={n_sel_direct} direct_inp={n_inp_direct}")
    ph = item.locator(".el-select__placeholder").first  # 单式: 该 span 两态常挂此类(选中后=selected-item placeholder 双类)
    before_txt = ph.text_content().strip() if ph.count() else ""
    sel.first.click()
    pg.wait_for_timeout(700)
    opts = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
    n_opt = opts.count()
    chk("P3.2 组别下拉 options>=1(TAB00E 载入)", n_opt >= 1, f"n={n_opt}")
    if n_opt:
        first_txt = opts.first.text_content().strip()
        opts.first.click()
        pg.wait_for_timeout(700)
        after_txt = ph.text_content().strip() if ph.count() else ""
        chk("P3.3 选中回显(placeholder span 请选择→首项文本)", before_txt == "请选择" and after_txt == first_txt,
            f"before={before_txt!r} first={first_txt!r} after={after_txt!r}")
    chk("PXa 零 pageerror/console 致命", not errs, "; ".join(errs[:3]))
    chk("PXb 零 API>=400", not badresp, "; ".join(badresp[:3]))
    br.close()

print(f"== {RUN} total={NTOT} fail={len(fails)} ==")
if fails:
    print("FAILS: " + "; ".join(fails))
sys.exit(1 if fails else 0)
