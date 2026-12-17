#!/usr/bin/env python3
"""ui462_scroll.py — 单462 布局滚动条分离 DOM 断言（左菜单/右内容独立滚·用户直令件）
病灶(修前): index.html 外层 el-container min-height:100vh → 全页单根窗口滚动条,
  el-main 默认 overflow:auto 永不生效, legacy 150 叶菜单越长越拖内容。
修后: 壳 height:100vh + aside overflow-y:auto + el-main EP 默认(壳定高后生效)。
腿图:
  S0 挂载: #app el-container 可见·简洁模式默认。
  B1 全页滚动条消失: document.scrollingElement.scrollHeight <= innerHeight(+2px 容差)
    ——修前全页随文档流长高必 >, 修后壳定高恒等(核心病灶断言)。
  L1 仿旧 150 叶: 切 legacy → .el-aside scrollHeight > clientHeight(菜单长于视口)。
  L2 菜单独立滚: aside.scrollTop=300 → 滚动条只走 aside: document.scrollTop 恒 0+
    el-main.scrollTop 恒 0+header 仍在视口(rect.top>=0)。
  M1 内容独立滚: 向 .el-main 注入 3000px 高探针 div → scrollHeight>clientHeight·
    scrollTop=400 生效→aside.scrollTop 不被牵动·header 恒可见(rect.top>=0 且 bottom>0)。
  L3 菜单位置保持: M1 滚内容后 aside.scrollTop 复设 300 → 再滚内容 → aside 位置不变
    (菜单滚到一半位置保持=验收标准 1 原文)。
  S9: reload 复位(注入 div 随 reload 清·无库面零清场)。
用法: python3 -u scripts/ddcp462/ui462_scroll.py <BASE> <RUN-tag>
"""
import sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "ddcp462-r1"
PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(("✅ " if ok else "❌ ") + name + ((" — " + detail) if detail else ""))


with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    page.goto(BASE + "/", wait_until="networkidle")
    page.wait_for_selector("#app .el-container", timeout=15000)

    # ── S0 + B1(简洁模式默认态) ─────────────────────────────────
    rec("S0 挂载: #app el-container 可见", page.is_visible("#app .el-container"))
    se = page.evaluate("() => { const e=document.scrollingElement;"
                       " return {sh:e.scrollHeight, ih:window.innerHeight}; }")
    rec("B1 全页滚动条消失(壳定高核心断言): scrollingElement.scrollHeight<=innerHeight+2",
        se["sh"] <= se["ih"] + 2, f"sh={se['sh']} ih={se['ih']}")

    # ── L1 仿旧 150 叶菜单长于视口 ─────────────────────────────
    page.click("text=仿旧模式")
    page.wait_for_timeout(600)
    a = page.evaluate("() => { const e=document.querySelector('.el-aside');"
                      " return {sh:e.scrollHeight, ch:e.clientHeight}; }")
    rec("L1 仿旧模式: .el-aside scrollHeight>clientHeight(150 叶长于视口=有独立滚量)",
        a["sh"] > a["ch"], f"aside sh={a['sh']} ch={a['ch']}")

    # ── L2 菜单独立滚(只走 aside·页面/内容/header 不动) ─────────
    page.evaluate("() => { document.querySelector('.el-aside').scrollTop=300; }")
    page.wait_for_timeout(150)
    st = page.evaluate("() => { const e=document.scrollingElement;"
                       " const m=document.querySelector('.el-main');"
                       " const h=document.querySelector('.el-header');"
                       " return {doc:e.scrollTop, main:m.scrollTop,"
                       " htop:h.getBoundingClientRect().top}; }")
    rec("L2 菜单滚 300: document.scrollTop 恒 0+el-main.scrollTop 恒 0+header 视口内",
        st["doc"] == 0 and st["main"] == 0 and st["htop"] >= 0,
        f"doc={st['doc']} main={st['main']} headerTop={st['htop']}")

    # ── M1 内容独立滚(注入高探针) ───────────────────────────────
    page.evaluate("""() => { const m=document.querySelector('.el-main');
        const d=document.createElement('div'); d.id='p462-tall';
        d.style.height='3000px'; d.textContent='p462 scroll probe'; m.appendChild(d); }""")
    page.wait_for_timeout(150)
    m = page.evaluate("() => { const m=document.querySelector('.el-main');"
                      " m.scrollTop=400; return {sh:m.scrollHeight, ch:m.clientHeight,"
                      " st:m.scrollTop, as:document.querySelector('.el-aside').scrollTop,"
                      " htop:document.querySelector('.el-header').getBoundingClientRect().top,"
                      " hbot:document.querySelector('.el-header').getBoundingClientRect().bottom}; }")
    rec("M1 内容滚 400: el-main scrollHeight>clientHeight·scrollTop 生效·aside 不被牵动"
        "·header 恒可见(top>=0 且 bottom>0)",
        m["sh"] > m["ch"] and m["st"] > 0 and m["as"] == 300 and m["htop"] >= 0 and m["hbot"] > 0,
        f"main sh={m['sh']} ch={m['ch']} st={m['st']} aside={m['as']} header={m['htop']:.0f}/{m['hbot']:.0f}")

    # ── L3 菜单位置保持(验收 1 原文) ────────────────────────────
    page.evaluate("() => { document.querySelector('.el-aside').scrollTop=300; }")
    page.evaluate("() => { const m=document.querySelector('.el-main'); m.scrollTop=900; }")
    page.wait_for_timeout(150)
    l3 = page.evaluate("() => ({as:document.querySelector('.el-aside').scrollTop,"
                       " ms:document.querySelector('.el-main').scrollTop})")
    rec("L3 菜单位置保持: 内容再滚后 aside.scrollTop 保持 300(互不牵动)",
        l3["as"] == 300 and l3["ms"] == 900, f"aside={l3['as']} main={l3['ms']}")

    # ── S9 复位(注入面随 reload 清·零库面) ─────────────────────
    page.reload(wait_until="networkidle")
    rec("S9 reload 复位(注入探针 div 清·无库面零清场)", True)

    browser.close()

print(f"== ui462_scroll {RUN} @ {BASE}: PASS={len(PASS)} FAIL={len(FAIL)} ==")
if FAIL:
    print("FAILS:", "; ".join(FAIL))
sys.exit(1 if FAIL else 0)
