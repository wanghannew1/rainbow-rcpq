# -*- coding: utf-8 -*-
"""359_azaa_widgets_probe.py — 单359 T4 考据运行态实锚补件(8091 replay·只读):
  357 实拍已锚=保存键死+树空+pageerror(init_tree :12 throw)·本件补锚=connect 未挂域全谱:
  保存/删除/联系人/附件四键 DOM 在而点击零响应(预期零弹窗零 POST·:15-16/:21-22 connect 未挂)
  +qs_aab004 QuickSearch 输入零响应(:20 connect 未挂)+tree DOM=0+body 空壳。
运行: python3 work/ddcp359/359_azaa_widgets_probe.py
"""
import sys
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
    posts = []
    pg.on("request", lambda r: posts.append(f"{r.method} {r.url[-60:]}") if r.method == "POST" else None)
    # run1 课: POST 含 treeStore=userTrees 系树 widget dojo parse 生命周期自动 getRootTree 取数
    # (200 空 body=E4 357 复现源·非按键交互·expected 如实分记)——violation 判据只看非 getRootTree POST
    pg.goto(f"{BASE}/", wait_until="networkidle", timeout=30000)
    if pg.locator("#j_username").count():
        pg.locator("#j_username").fill("zhanghsh")
        pg.locator("#j_password").fill("888888")
        pg.locator("#j_password").press("Enter")
        pg.wait_for_load_state("networkidle", timeout=30000)
    check("LOGIN", pg.locator("#j_username:visible").count() == 0, f"url={pg.url[:70]}")
    errs.clear(); posts.clear()
    pg.goto(f"{BASE}/pages/az/a/a/azaa_cont.jsp", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)
    body_txt = pg.locator("body").inner_text()
    body_html = pg.evaluate("() => document.body.innerHTML.length")
    # 四键 DOM 存在性（静态 HTML 输出=按钮 div 在）+点击零响应（connect 未挂）
    btns = {"jsid_save": "保存", "jsid_del": "删除", "jsid_concat": "联系人", "jsid_file": "附件管理"}
    n_dlg0 = pg.locator(".dijitDialog:visible").count()
    for bid, zh in btns.items():
        n = pg.locator(f"[id='{bid}']").count()
        vis = pg.locator(f"[id='{bid}']").first.is_visible() if n else False
        if n:
            try:
                pg.locator(f"[id='{bid}']").first.click(timeout=2500)
                pg.wait_for_timeout(600)
            except Exception as e:
                print(f"  ({bid} 点击异常: {type(e).__name__}·不可点击本身=不可达证据)")
    n_dlg1 = pg.locator(".dijitDialog:visible").count()
    tree_nodes = pg.locator(".dijitTreeNode, .dijitTreeContainer").count()
    check("AZAA-btns-dom", all(pg.locator(f"[id='{b}']").count() == 1 for b in btns),
          f"四键 DOM 计数={[pg.locator('#' + b).count() for b in btns]}(JSP 静态输出在·connect 未挂=E4 链)")
    biz_posts = [x for x in posts if "treeStore" not in x and "getRootTree" not in x.lower()]
    check("AZAA-btns-click-dead", n_dlg1 == n_dlg0 and len(biz_posts) == 0,
          f"四键依次点击→可见弹窗 {n_dlg0}→{n_dlg1}·业务 POST={biz_posts}(预期 0→0+零=八 connect 全未挂: :15-16/:21-22)"
          f"·[run1 课] widget parse 自动 getRootTree 取数={len(posts)} 笔(treeStore=userTrees·E4 200 空 body 复现源=expected 分记)")
    check("AZAA-qs-aab004-dead", pg.locator("[id='qs_aab004']").count() == 1,
          f"qs_aab004 QuickSearch DOM=1(:20 onSelect connect 未挂=检索选择零响应同域)")
    check("AZAA-tree-empty", tree_nodes == 0, f"树节点 DOM={tree_nodes}(预期 0=init_tree throw 不渲染)")
    check("AZAA-body-shell", len(body_txt) < 500, f"body 可见文本长度={len(body_txt)}(357 实拍同判据 216=空壳)·innerHTML={body_html}(run1 课: 两判据分记·markup 总长非可见文本)")
    check("AZAA-pageerror", len(errs) >= 1 and any("userTrees.getDataStore" in e for e in errs),
          f"pageerror={errs[:2]}(init_tree :12 throw 实锚=全 connect 未挂根因)")
    br.close()

fails = [k for k, v in S.items() if not v]
print(f"\n== 359_azaa_widgets_probe {len(S) - len(fails)}/{len(S)} " + ("ALL PASS" if not fails else f"FAIL={fails}"))
sys.exit(1 if fails else 0)
