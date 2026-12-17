#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui455e_probe.py — 单455 批C 乙二波(report.js af 撤销过月+ax 生成工资表 2 过程键)UI 级实弹(playwright).

探针形(v3 沿 ui455d): 名单网格无查询钮=既有设计+prod 包 dev 句柄剥离→行数据腿=WB.pages.report
  .setup() 直调(真生产函数真请求); 渲染面(按钮/门 toast/悬停 tip)真 UI 操作。

断言面:
  PA tdcaf 撤销过月: PA.1 键在页+enabled+af 外无(gzb 不串页)·PA.2 tip verbatim 锚三件
     (tdcaf_cont.jsp:112/tdcaf_cont.js:86-113/请选择一条数据! 半角+PLS-00302+七律#8 申报)
     ·PA.3 门渲染点击=「请选择一条数据!」半角叹号 toast·PA.4 行选 v3 直调 gycx→POST
     /proc/PKG_保险人员增减.PRC_医保过月撤销→appCode=-1+errMsg PLS-00302 实文断言(零副作用:
     handler 静态 map·DbProcCall 实文同源)+error toast 实文回放
     ·PA.5 af 合并占位改牌「过月/导入」disabled(旧自隐两键 jsp :180/:110 照录)
  PB tdcax 生成工资表: PB.1 键在页+ax 外无(revoke 不串页)·PB.2 tip verbatim 锚
     (tdcax_cont.jsp:89/tdcax_cont.js:402-428/请校验必录项! 半角/生成成功/TdcahGzbProc)
     ·PB.3 门渲染点击(无户头)=「请校验必录项!」toast·PB.4 假户头 v3 直调 gzbGzt→POST
     四参 body(aaa030/aae002/aae011/aaa110·键集全等断言)→appCode=-1「查询险金户头名称出错」
     (零副作用: aa03 查空即 err 在 DELETE TC9W_BP07 之前·TdcahCases.kt:369 先于 :380)
  PC 回归(wave-1 零破): PC.1 af 导出/网格导出/清空条件/重置仍在·PC.2 ax 生成名单/网格导出/
     清空条件仍在·PC.3 be 合并占位维持「过月撤销/批量修改/导入」disabled·PC.4 a 面
     撤销过月/生成工资表两键均无(新键不外溢)
  PX: 零 pageerror/console 致命·零 API>=400·零 dialog
跑法: python3 -u scripts/ddcp455/ui455e_probe.py [BASE] [RUN] [PGMODE]
护栏: 无 -I 有 site-packages·无 ulimit(Chromium 族禁用·448 边界)·PIPESTATUS 取真 rc。
"""
import json, re, sys, urllib.parse
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"
print(f"== ui455e {RUN} base={BASE} pgmode={PGMODE} ==")
fails, errs, badresp, posts, gets, dlgs, reqbodies = [], [], [], [], [], [], []
NTOT = 0

def chk(name, cond, detail=""):
    global NTOT
    NTOT += 1
    print(("✅ " if cond else "❌ ") + name + (f"  [{detail}]" if detail and not cond else ""))
    if not cond:
        fails.append(name)

def tip_of(pg, btn):
    btn.hover()  # 435 课: wb-dsf-tip=el-tooltip·悬停读 el-popper
    pg.wait_for_timeout(800)
    pops = pg.locator(".el-popper:visible")
    return pops.last.text_content() if pops.count() else ""

def toast_of(pg, text):
    loc = pg.locator(f".el-message:has-text('{text}')")
    return loc.last.text_content() if loc.count() else ""

def goto_sub(pg, sub):
    posts.clear(); gets.clear()
    pg.goto(BASE + f"/?tab=report&sub={sub}", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1800)
    return pg.locator(f"[id='pane-{sub}']")

JS_SETUP = "() => { window.__t = WB.pages.report.setup(); return 'ok'; }"
JS_FIRE = """(sub) => { window.__t.loadGrid(sub, 1); return 'fired'; }"""
JS_SEL0 = """(sub) => { const g = window.__t.st.grids[sub];
  g.sel = g.rows[0] || null; return g.sel ? String(g.sel.atc9w0) : null; }"""
JS_GZB = """() => { const t = window.__t;
  t.st.aaa030 = '999999999999'; t.st.aae002 = '202612';
  return { aaa110: t.st.aaa020, aae011: t.api.store.oper.aae011 }; }"""

def urlmatch(r, frag):
    try: return frag in urllib.parse.unquote(r.url)
    except Exception: return False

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
                posts.append(u[-110:]); reqbodies.append((u, r.post_data))
            if r.method == "GET" and "/interaction/REQ-" in u:
                gets.append(u[-130:])
        except Exception:
            pass
    pg.on("request", on_req)

    # ══ PA tdcaf 撤销过月 ══
    pane = goto_sub(pg, "af")
    rev_b = pane.locator("button:has-text('撤销过月')").first
    gzb_b = pane.locator("button:has-text('生成工资表')")
    mgd_b = pane.locator("button:has-text('过月/导入')").first
    chk("PA.1 af 撤销过月键在页+enabled+生成工资表不串页",
        rev_b.count() >= 1 and rev_b.is_visible() and rev_b.is_enabled() and gzb_b.count() == 0,
        f"rev={rev_b.count()} en={rev_b.is_enabled() if rev_b.count() else '-'} gzb={gzb_b.count()}")
    t = tip_of(pg, rev_b)
    chk("PA.2 af 撤销过月 tip verbatim(锚 jsp:112+js:86-113+门半角+PLS-00302 实文腿申报)",
        "tdcaf_cont.jsp:112" in t and "tdcaf_cont.js:86-113" in t and "请选择一条数据!" in t
        and "PLS-00302" in t and "七律#8" in t, f"tip={t[:140]}")
    posts.clear(); rev_b.click(); pg.wait_for_timeout(900)
    chk("PA.3 af 门渲染点击=「请选择一条数据!」(半角叹号 verbatim)且零写 POST",
        toast_of(pg, "请选择一条数据!") != "" and len(posts) == 0,
        f"toast={toast_of(pg, '请选择一条数据!')[:60]} posts={posts[:2]}")
    pg.evaluate(JS_SETUP, None); pg.wait_for_timeout(300)
    pg.evaluate(JS_FIRE, "af"); pg.wait_for_timeout(1700)
    w0 = pg.evaluate(JS_SEL0, "af")
    chk("PA4-pre af 生产 st 名单有行+行选写 sel(v3·atc9w0 实值)", w0 not in (None, "", "null"),
        f"sel={w0}")
    posts.clear()
    with pg.expect_response(lambda r: urlmatch(r, "/proc/PKG_保险人员增减.PRC_医保过月撤销"),
                            timeout=15000) as ri:
        pg.evaluate("() => window.__t.gycx('af')")
    body = ri.value.json()
    em = body.get("errMsg") or ""
    chk("PA.4a af 撤销过月 POST=appCode -1+PLS-00302 实文(忠实报错腿·零副作用)",
        body.get("appCode") == -1 and "PLS-00302" in em and "PRC_医保过月撤销" in em
        and "ORA-06550" in em, f"body={json.dumps(body, ensure_ascii=False)[:180]}")
    chk("PA.4b errMsg=DbProcCall 实文逐字(第 1 行, 第 24 列+第 1 行, 第 7 列)",
        "第 1 行, 第 24 列" in em and "第 1 行, 第 7 列" in em
        and "必须声明 'PRC_医保过月撤销' 组件" in em and "PL/SQL: Statement ignored" in em,
        f"em={em[:160]}")
    pg.wait_for_timeout(700)
    chk("PA.4c error toast=errMsg 实文回放(api.proc 信封处理实拍)", toast_of(pg, "PLS-00302") != "",
        f"toast={toast_of(pg, 'PLS-00302')[:80]}")
    chk("PA.5 af 合并占位改牌「过月/导入」disabled(旧自隐两键照录·撤销过月已拆真键)",
        mgd_b.count() >= 1 and mgd_b.is_visible() and not mgd_b.is_enabled(),
        f"mgd={mgd_b.count()} en={mgd_b.is_enabled() if mgd_b.count() else '-'}")

    # ══ PB tdcax 生成工资表 ══
    pane = goto_sub(pg, "ax")
    gzb_b = pane.locator("button:has-text('生成工资表')").first
    rev_b = pane.locator("button:has-text('撤销过月')")
    chk("PB.1 ax 生成工资表键在页+enabled+撤销过月不串页",
        gzb_b.count() >= 1 and gzb_b.is_visible() and gzb_b.is_enabled() and rev_b.count() == 0,
        f"gzb={gzb_b.count()} en={gzb_b.is_enabled() if gzb_b.count() else '-'} rev={rev_b.count()}")
    t = tip_of(pg, gzb_b)
    chk("PB.2 生成工资表 tip verbatim(锚 jsp:89+js:402-428+门半角+生成成功+TdcahGzbProc)",
        "tdcax_cont.jsp:89" in t and "tdcax_cont.js:402-428" in t and "请校验必录项!" in t
        and "生成成功" in t and "TdcahGzbProc" in t, f"tip={t[:140]}")
    posts.clear(); gzb_b.click(); pg.wait_for_timeout(900)
    chk("PB.3 ax 门渲染点击(无户头)=「请校验必录项!」且零写 POST",
        toast_of(pg, "请校验必录项!") != "" and len(posts) == 0,
        f"toast={toast_of(pg, '请校验必录项!')[:60]} posts={posts[:2]}")
    pg.evaluate(JS_SETUP, None); pg.wait_for_timeout(300)  # goto_sub 翻页清 __t·PB 直调腿前重挂
    info = pg.evaluate(JS_GZB, None); pg.wait_for_timeout(300)
    posts.clear()
    with pg.expect_response(lambda r: urlmatch(r, "/proc/PKG_保险人员增减.PRC_省医保工资表"),
                            timeout=15000) as ri:
        with pg.expect_request(lambda r: urlmatch(r, "/proc/PKG_保险人员增减.PRC_省医保工资表"),
                               timeout=15000) as rq:
            pg.evaluate("() => window.__t.gzbGzt('ax')")
    pdata = json.loads(rq.value.post_data or "{}")
    body = ri.value.json()
    chk("PB.4a 生成工资表 POST body 四参形(键集全等 aaa030/aae002/aae011/aaa110)",
        set(pdata.keys()) == {"aaa030", "aae002", "aae011", "aaa110"}
        and pdata["aaa030"] == "999999999999" and re.fullmatch(r"\d{6}", str(pdata["aae002"]))
        and pdata["aaa110"] == info["aaa110"] and len(str(pdata["aaa110"])) == 12,
        f"body={json.dumps(pdata, ensure_ascii=False)[:160]} info={info}")
    chk("PB.4b 假户头响应=appCode -1「查询险金户头名称出错」(gzbiao :369 err 在 DELETE :380 前=零副作用)",
        body.get("appCode") == -1 and body.get("errMsg") == "查询险金户头名称出错",
        f"body={json.dumps(body, ensure_ascii=False)[:140]}")

    # ══ PC 回归(wave-1 零破) ══
    pane = goto_sub(pg, "af")
    ok1 = all(pane.locator(f"button:has-text('{n}')").first.count() >= 1
              for n in ("清空条件", "重置", "网格导出"))
    ok1 = ok1 and pane.get_by_role("button", name="导出", exact=True).count() >= 1
    chk("PC.1 af 导出/网格导出/清空条件/重置四键仍在(乙一波不丢)", ok1)
    pane = goto_sub(pg, "ax")
    chk("PC.2 ax 生成名单/网格导出/清空条件三键仍在",
        all(pane.locator(f"button:has-text('{n}')").first.count() >= 1
            for n in ("生成名单", "网格导出", "清空条件")))
    pane = goto_sub(pg, "be")
    mgd_be = pane.locator("button:has-text('过月撤销/批量修改/导入')").first
    chk("PC.3 be 合并占位维持「过月撤销/批量修改/导入」disabled(非 af 不改牌)",
        mgd_be.count() >= 1 and mgd_be.is_visible() and not mgd_be.is_enabled(),
        f"mgd={mgd_be.count()} en={mgd_be.is_enabled() if mgd_be.count() else '-'}")
    pane = goto_sub(pg, "a")
    chk("PC.4 a 面撤销过月/生成工资表两键均无(新键不外溢)",
        pane.locator("button:has-text('撤销过月')").count() == 0
        and pane.locator("button:has-text('生成工资表')").count() == 0)

    # ══ PX ══
    chk("PX.1 零 pageerror/console 致命", len(errs) == 0, f"errs={errs[:3]}")
    chk("PX.2 零 API>=400", len(badresp) == 0, f"bad={badresp[:3]}")
    chk("PX.3 零 dialog", len(dlgs) == 0, f"dialogs={dlgs[:3]}")

    br.close()

print(f"═══ ui455e 结果: PASS {NTOT - len(fails)} / FAIL {len(fails)} ═══")
if fails:
    print("FAILS: " + "; ".join(fails))
    sys.exit(1)
print("ALL-PASS")
