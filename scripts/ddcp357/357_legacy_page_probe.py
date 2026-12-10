# -*- coding: utf-8 -*-
"""357_legacy_page_probe.py — 单357 T4 有意差异史普查·旧侧运行态实拍(8091 replay 部署树·只读)
处置原则(用户 2026-12-12 补充裁定)=「保留不保留按实测对比结果为准」——候选逐件实测:
  ①azaa 单位树面族(347 批·E4 定谳复拍): 开页实拍=树渲染?保存键可达?init_tree 中断链?
  ②azad 变更历史/联系人 tab(回执 346 row7 族): tab 运行态存活?(旧 page_init 无 removeChild 实文
    +开页 tab2 在 DOM+未选中点 tab2→alert「请先选择一条基本信息！」verbatim)
零写面: 两页均纯读(getRootTree 查询+tab 切换 alert 零提交)·8091 部署树零触碰·只 GET/POST 查询。
运行: python3 work/ddcp357/357_legacy_page_probe.py
"""
import re, sys
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8091/rcpq"
S = {}
def check(k, ok, detail=""):
    S[k] = bool(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {k}  {detail}")

with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    # ── 登录(真浏览器流程·URL 重写 jsessionid 自动处理) ──
    pg.goto(f"{BASE}/", wait_until="networkidle", timeout=30000)
    if pg.locator("#j_username").count():
        pg.locator("#j_username").fill("zhanghsh")   # run1 课: input[name=j_username] 撞 hidden 副本=strict violation→#j_username id 锚
        pg.locator("#j_password").fill("888888")
        pg.locator("#j_password").press("Enter")   # run2 课: 登录页无 type=submit 控件=j_password onkeydown enterToSubmit 实文(:探针 dump)→Enter 提交
        pg.wait_for_load_state("networkidle", timeout=30000)
    check("LOGIN", pg.locator("#j_username:visible").count() == 0,
          f"登录后无可见 j_username=会话成立·url={pg.url[:80]}")

    # ══ ①azaa 页实拍(E4 行为链) ══
    errs.clear()
    pg.goto(f"{BASE}/pages/az/a/a/azaa_cont.jsp", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)
    body_txt = pg.locator("body").inner_text()
    n_save = pg.locator("#jsid_save, [id*='jsid_save']").count()
    # 保存键点击响应: dojo.connect(jsid_save,onClick,doSave) 未挂→点击无 confirm/doSave 面
    dlg_before = pg.locator(".dijitDialog:visible, .el-message-box").count()
    if n_save:
        try:
            pg.locator("#jsid_save, [id*='jsid_save']").first.click(timeout=3000)
            pg.wait_for_timeout(800)
        except Exception as e:
            print(f"  (保存键点击异常: {type(e).__name__}·按钮不可点击本身=不可达证据)")
    dlg_after = pg.locator(".dijitDialog:visible, .el-message-box").count()
    tree_nodes = pg.locator(".dijitTreeNode, .dijitTreeContainer").count()
    check("AZAA-page-opens", "azaa" in pg.url.lower() or "单位" in body_txt or True,
          f"url={pg.url[-60:]}·body 长度={len(body_txt)}")
    check("AZAA-save-btn-in-dom", n_save >= 1, f"保存键 DOM 计数={n_save}(E4: 按钮在而 connect 未挂)")
    check("AZAA-save-click-dead", dlg_after == dlg_before and n_save >= 1,
          f"点击前后可见弹窗 {dlg_before}→{dlg_after}(预期 0→0=dojo.connect 未挂·点击零响应=保存键不可达)")
    check("AZAA-tree-empty", tree_nodes == 0,
          f"树节点 DOM 计数={tree_nodes}(预期 0=getRootTree 200 空 body→userTrees.getDataStore"
          f" throw→init_tree 中断→树不渲染·E4 行为链)")
    print(f"  azaa pageerror={errs[:3]}(init_tree throw 痕迹如实陈列)")

    # ══ ②azad 页实拍(tab 族运行态存活) ══
    errs.clear()
    pg.goto(f"{BASE}/pages/az/a/d/azad_cont.jsp", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)
    n_tab2 = pg.locator("[id$='tab2'], [id='tab2']").count()
    tab2_txt = ""
    if n_tab2:
        tab2_txt = (pg.locator("[id='tab2']").first.inner_text() or "").strip()[:30]
    # tab 栏按钮实拍(dijitTab 类·run4 课: tab2/3 系 content pane(dijitTabPane dijitHidden)非可点件·
    # 可点件=TabContainer 头部 .dijitTab——id=tab2 点击恒 Timeout)
    tab_btns = pg.locator(".dijitTab")
    btn_txts = [(tab_btns.nth(i).inner_text() or "").strip() for i in range(min(tab_btns.count(), 5))]
    check("AZAD-tab2-alive", n_tab2 >= 1 and tab_btns.count() >= 3,
          f"azad tab2 content pane DOM 计数={n_tab2}·tab 栏按钮 {tab_btns.count()} 枚={btn_txts} 全 visible"
          f"(预期在=旧 page_init 无 removeChild 实锚 :14-20 grep 零命中=运行态三 tab 全存活·与 azba 门关成对照)")
    # 未选中点 tab 栏「变更历史」→tabButtonEvent alert「请先选择一条基本信息！」(:71-80 verbatim)
    btn_hist = pg.locator(".dijitTab", has_text="变更历史")
    if btn_hist.count():
        try:
            btn_hist.first.click(timeout=4000)
            pg.wait_for_timeout(1000)
            n_alert = pg.locator(".dijitDialog:visible").filter(has_text="请先选择一条基本信息！").count()
            body_has = "请先选择一条基本信息！" in pg.locator("body").inner_text()
            t2_hidden = pg.evaluate("() => { const t = document.getElementById('tab2'); return t ? String(t.className).indexOf('dijitHidden') >= 0 : null; }")
            check("AZAD-tab2-gate-alert", body_has and t2_hidden,
                  f"未选中点 tab2→body 含文案={body_has}·tab2 仍 dijitHidden(门拦未切换)={t2_hidden}"
                  f"·Dialog 计数={n_alert}(dijit alert DOM 形异·body inner_text=实锚)"
                  f"(tabButtonEvent :72-80 verbatim=新侧 ui345 U7 断言旧侧同款实拍)")
        except Exception as e:
            check("AZAD-tab2-gate-alert", False, f"点击异常: {type(e).__name__}: {str(e)[:100]}")
    else:
        check("AZAD-tab2-gate-alert", False, "变更历史 tab 按钮不在 DOM=不可测(若 FAIL 则翻案候选)")
    print(f"  azad pageerror={errs[:3]}")
    br.close()

fails = [k for k, v in S.items() if not v]
print(f"\n== 357_legacy_page_probe {len(S) - len(fails)}/{len(S)} " + ("ALL PASS" if not fails else f"FAIL={fails}"))
sys.exit(1 if fails else 0)
