#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui455f_probe.py — 单455 批C 乙三波 488(report.js 三键: tdcaf 保存/tdcax 跨年补缴名单弹窗/tdcax 转入)UI 级实弹(playwright).

探针形(沿 ui455e v3): prod 包 dev 句柄剥离→数据腿=WB.pages.report.setup() 直调(真生产函数
  真请求); 渲染面(按钮/门 toast/悬停 tip)真 UI 操作。
  ⭐写腿禁实弹恒行: saveAf/doInTc 真写腿(UPDATE TC9W1/TC90)不实弹——只测门支 toast+渲染
  +tip+confirm 取消支(445 课纯读形); knbj 查询=GET 纯读可实弹(假户头零副作用·487 课形)。
  定位器恒行(本窗实拍课): button:text-is()/button:text() CSS 伪类此版全失配(实测 0)——
  唯 locator("button", has_text=anchored regex) 灵(405 课形); 真键无断言同用 anchored
  (substring has_text 会吞占位长 label)。

断言面:
  PA tdcaf 保存(写腿禁实弹·门关渲染): PA.1 保存键在 af 面+ax 面无(不串页)·PA.2 tip verbatim
     锚(tdcaf_cont.jsp:114/doSave :278-289/REQ-tdcaf_cont-tc9w1Store-Commit/保存成功！全角)
     ·PA.3 渲染门点击(行未选)=「无可操作数据！」(全角 :288)+本段零 interaction POST
     ·PA.4 v3 直调 saveAf('af')(fresh st·sel undefined)早退+零请求
  PB tdcax 跨年补缴名单(GET 纯读实弹): PB.1 键在 ax 面+af 面无·PB.2 tip verbatim
     (tdcax_cont.jsp:131/doKnbj :484-504/REQ-51f80b91/请校验必录项! 半角)·PB.3 渲染门点击
     (无户头)=「请校验必录项!」(半角)+弹窗不开+零 GET·PB.4 v3 直调 knbj('ax')假户头
     999999999999→弹窗开 st.knbj.visible=true+GET REQ-51f80b9111db48e1b4a5a59e749be517
     (参数 store=tc08Store/aaa000=2/sort=atc900/order=desc 断言)→rows=[](假户头零副作用)
     ·PB.5 v3 直调 knbjReset 域+行集清空
  PC tdcax 转入(写腿禁实弹·取消支纯读形): PC.1 键在 ax 面+af 面无·PC.2 tip verbatim
     (tdcax_cont.jsp:195/doIn :447-479/确认转入？/atc90pa)·PC.3 渲染门点击(tc90sel 空)=
     「请至少选择一条数据!」(半角)+零 POST+无 confirm 弹·PC.4 v3 直调 doInTc(假 sel atc900=0)
     →confirm「确认转入？」弹→点取消→零请求(取消支先于任何 GET/POST·445 形)
  PD 回归零破: PD.1 af 撤销过月占位维持 487 形(真键无 anchored+占位 disabled)·PD.2 ax
     生成工资表仍在(乙二波不破)·PD.3 名单表单选承载=served 源静态腿(highlight-current-row
     +current-change 归 af 双绑定 verbatim)+af 面网格结构在(UI 行选腿因 rows=0 不触发·
     v3 课 loadGrid 初始不自动——绑定正确性由静态腿+探针无异常合成)
  PX: 零 pageerror/console 致命·零 API>=400·零 dialog·全程零写 POST(interaction Commit
     均不计入实弹)
跑法: python3 -u scripts/ddcp455/ui455f_probe.py [BASE] [RUN] [PGMODE]
护栏: 无 -I 有 site-packages·无 ulimit(Chromium 族禁用·448 边界)·PIPESTATUS 取真 rc。
"""
import re, sys, urllib.request, urllib.parse
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"
print(f"== ui455f {RUN} base={BASE} pgmode={PGMODE} ==")
fails, errs, badresp, posts, gets, dlgs = [], [], [], [], [], []
NTOT = 0

def chk(name, cond, detail=""):
    global NTOT
    NTOT += 1
    print(("✅ " if cond else "❌ ") + name + (f"  [{detail}]" if detail and not cond else ""))
    if not cond:
        fails.append(name)

def btn(pane, label):
    return pane.locator("button", has_text=re.compile(f"^{label}$"))  # 本窗课: text-is 伪类失配

def tip_of(pg, b):
    b.hover()  # 435 课: wb-dsf-tip=el-tooltip·悬停读 el-popper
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
                posts.append(u[-110:])
            if r.method == "GET" and "/interaction/REQ-" in u:
                gets.append(u[-150:])
        except Exception:
            pass
    pg.on("request", on_req)

    # ══ PA tdcaf 保存(写腿禁实弹·门关渲染) ══
    pane = goto_sub(pg, "af")
    save_b = btn(pane, "保存")
    ax_save_n = btn(pg.locator("[id='pane-ax']"), "保存").count()
    chk("PA.1 af 保存键在页(count>=1)+ax 面无(不串页)",
        save_b.count() >= 1 and ax_save_n == 0,
        f"af={save_b.count()} ax={ax_save_n}")
    chk("PA.2 tip verbatim 锚(jsp:114/doSave/Commit REQ/成功文案全角)",
        all(s in (tip_of(pg, save_b.first) or "") for s in
            ("tdcaf_cont.jsp:114", "doSave :278-289", "REQ-tdcaf_cont-tc9w1Store-Commit", "保存成功！")),
        (tip_of(pg, save_b.first) or "")[:80])
    n_post0 = len([u for u in posts if "/interaction/" in u])
    save_b.first.click(); pg.wait_for_timeout(900)
    chk("PA.3 渲染门点击(行未选)=「无可操作数据！」全角+零 interaction POST",
        toast_of(pg, "无可操作数据！") != "" and
        len([u for u in posts if "/interaction/" in u]) == n_post0,
        f"toast={toast_of(pg, '无可操作数据！')!r} posts={posts}")
    # PA.4 v3 直调 fresh st·sel undefined 早退
    pg.evaluate(JS_SETUP); pg.wait_for_timeout(300)
    n_post_pre = len([u for u in posts if "/interaction/" in u])
    gate = pg.evaluate("async () => { await window.__t.saveAf('af'); return 'returned'; }")
    pg.wait_for_timeout(600)
    chk("PA.4 直调 saveAf('af')(sel undefined)早退+零请求",
        gate == "returned" and len([u for u in posts if "/interaction/" in u]) == n_post_pre,
        f"gate={gate} posts={len(posts)}")

    # ══ PB tdcax 跨年补缴名单(GET 纯读实弹) ══
    pane = goto_sub(pg, "ax")
    knbj_b = btn(pane, "跨年补缴名单")
    chk("PB.1 跨年补缴名单键在 ax 面(count>=1)+af 面无",
        knbj_b.count() >= 1 and btn(pg.locator("[id='pane-af']"), "跨年补缴名单").count() == 0,
        f"ax={knbj_b.count()}")
    chk("PB.2 tip verbatim 锚(jsp:131/doKnbj/REQ-51f80b91/门文案半角)",
        all(s in (tip_of(pg, knbj_b.first) or "") for s in
            ("tdcax_cont.jsp:131", "doKnbj :484-504", "REQ-51f80b9111db48e1b4a5a59e749be517", "请校验必录项!")),
        (tip_of(pg, knbj_b.first) or "")[:80])
    dlg_vis = lambda: pg.locator(".el-dialog:visible").filter(has_text="跨年补缴名单").count()
    knbj_b.first.click(); pg.wait_for_timeout(900)
    chk("PB.3 渲染门点击(无户头)=「请校验必录项!」半角+弹窗不开+零 GET",
        toast_of(pg, "请校验必录项!") != "" and dlg_vis() == 0 and len(gets) == 0,
        f"toast={toast_of(pg, '请校验必录项!')!r} dlg={dlg_vis()} gets={gets}")
    # PB.4 v3 直调 knbj 假户头 GET 纯读实弹(零副作用)
    pg.evaluate(JS_SETUP); pg.wait_for_timeout(300)
    knbj_open = pg.evaluate("""async () => { const t = window.__t;
      t.st.aaa030 = '999999999999'; t.st.aae002 = '202612'; t.st.aaa020 = '229900000000';
      await t.knbj('ax');
      return { visible: t.st.knbj.visible, rowsIsArray: Array.isArray(t.st.knbj.rows),
               n: t.st.knbj.rows.length }; }""")
    pg.wait_for_timeout(600)
    knbj_get = next((u for u in gets if "REQ-51f80b9111db48e1b4a5a59e749be517" in u), "")
    chk("PB.4 直调 knbj('ax')假户头→弹窗开+GET REQ-51f80b91 实弹(参 store=tc08Store/aaa000=2/sort/order)",
        knbj_open.get("visible") is True and knbj_get != "" and
        "store=tc08Store" in knbj_get and "aaa000=2" in knbj_get and
        "sort=atc900" in knbj_get and "order=desc" in knbj_get,
        f"open={knbj_open} get={knbj_get}")
    chk("PB.4b 假户头零副作用=rows 空数组(纯读)",
        knbj_open.get("rowsIsArray") is True and knbj_open.get("n") == 0, f"rows={knbj_open}")
    reset_st = pg.evaluate("""() => { const t = window.__t;
      t.st.knbj.aac003 = 'x'; t.st.knbj.aac002 = 'y'; t.st.knbj.rows = [{}];
      t.knbjReset();
      return { a3: t.st.knbj.aac003, a2: t.st.knbj.aac002, n: t.st.knbj.rows.length }; }""")
    chk("PB.5 直调 knbjReset=两条件域+行集清空(旧 form reset+RS reset 等义)",
        reset_st == {"a3": "", "a2": "", "n": 0}, f"st={reset_st}")

    # ══ PC tdcax 转入(写腿禁实弹·取消支纯读形) ══
    pane = goto_sub(pg, "ax")
    in_b = btn(pane, "转入")
    chk("PC.1 转入键在 ax 面(count>=1)+af 面无",
        in_b.count() >= 1 and btn(pg.locator("[id='pane-af']"), "转入").count() == 0,
        f"ax={in_b.count()}")
    chk("PC.2 tip verbatim 锚(jsp:195/doIn/确认转入？全角/atc90pa)",
        all(s in (tip_of(pg, in_b.first) or "") for s in
            ("tdcax_cont.jsp:195", "doIn :447-479", "确认转入？", "atc90pa")),
        (tip_of(pg, in_b.first) or "")[:80])
    n_post_pre = len([u for u in posts if "/interaction/" in u])
    in_b.first.click(); pg.wait_for_timeout(900)
    chk("PC.3 渲染门点击(tc90sel 空)=「请至少选择一条数据!」半角+零 interaction POST+无 confirm 弹",
        toast_of(pg, "请至少选择一条数据!") != "" and
        len([u for u in posts if "/interaction/" in u]) == n_post_pre and
        pg.locator(".el-message-box:visible").count() == 0,
        f"toast={toast_of(pg, '请至少选择一条数据!')!r} posts={len(posts)}")
    # PC.4 v3 直调 confirm 取消支(纯读形: 取消先于任何请求)
    pg.evaluate(JS_SETUP); pg.wait_for_timeout(300)
    pg.evaluate("""() => { const t = window.__t;
      t.st.tc90sel = { atc900: 0, aac003: '探针假行' }; t.doInTc(); }""")
    pg.wait_for_timeout(1100)
    box = pg.locator(".el-message-box:visible")
    box_txt = box.text_content() if box.count() else ""
    cancel_ok = False
    if box.count():
        cb = box.locator("button:has-text('取消')")
        if cb.count():
            cb.first.click(); pg.wait_for_timeout(700)
            cancel_ok = True
    pg.wait_for_timeout(400)
    chk("PC.4 直调 doInTc(假 sel)→confirm「确认转入？」弹→点取消→零请求(取消支纯读形)",
        "确认转入？" in (box_txt or "") and cancel_ok and
        len([u for u in posts if "/interaction/" in u]) == n_post_pre and len(gets) == 0,
        f"box={box_txt!r} cancel={cancel_ok} posts={len(posts)} gets={len(gets)}")

    # ══ PD 回归零破 ══
    pane = goto_sub(pg, "af")
    chk("PD.1 af 撤销过月占位维持 487 形(真键无 anchored+占位 disabled)",
        btn(pane, "撤销过月").count() == 0 and
        pane.locator("button:has-text('过月撤销/批量修改/导入')").first.is_disabled(),
        "占位缺失或未置灰")
    chk("PD.2 ax 生成工资表仍在(乙二波不破)",
        btn(pg.locator("[id='pane-ax']"), "生成工资表").count() >= 1, "")
    served = urllib.request.urlopen(BASE + "/js/pages/report.js", timeout=15).read().decode("utf-8")
    bind_hl = ':highlight-current-row="K.key === \'af\'"' in served
    bind_cc = 'if (K.key === \'af\') st.grids[K.key].sel = r' in served
    chk("PD.3 名单表单选承载=served 静态腿(highlight+current-change 归 af 双绑定 verbatim)+af 网格结构在",
        bind_hl and bind_cc and pane.locator(".el-table").count() >= 1,
        f"hl={bind_hl} cc={bind_cc} tables={pane.locator('.el-table').count()}")

    # ══ PX 汇总 ══
    write_posts = [u for u in posts if "/interaction/" in u and ("Commit" in u or "tdcaf" in u or "tc9w2" in u)]
    chk("PX.1 全程零写 POST(interaction 写腿禁实弹恒行)", len(write_posts) == 0, f"{write_posts}")
    chk("PX.2 零 pageerror/console 致命", len(errs) == 0, "; ".join(errs[:3]))
    chk("PX.3 零 API>=400(proc/interaction/wb/codes)", len(badresp) == 0, "; ".join(badresp[:3]))
    chk("PX.4 零原生 dialog", len(dlgs) == 0, f"{dlgs}")

    print(f"\n== ui455f {RUN} {PGMODE}: {NTOT - len(fails)}/{NTOT} PASS" +
          (f" · FAIL={fails}" if fails else " · ALL-PASS") + " ==")
    br.close()
sys.exit(1 if fails else 0)
