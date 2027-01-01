#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui413_azaa.py — 单413 azAA 菜单叶+页签双层复活 UI 级实弹(playwright·纯读形).

背景(证据链·回执 20261216-432):
  388 用户直令(2026-12-14)=azaa 页签整体隐藏(azaaOn=false·I065 §⑬·有意差异)——复活开关
  预建(「复活=azaaOn 改 true 一处」·388 commit 61a94d8·391 回执联动行「复活则本叶同步可点」
  ·105 归档 remark「复活即可点」)。单413 用户 2026-12-15「ok」直令复活——本波 unitfile.js
  azaaOn false→true 一处·页签+仿旧菜单叶双层同启(391 WB.azaaState 镜像·index.html computed
  azaaLive 联动·零 index.html diff)。

断言面(纯读形: 零 POST 零 SQL 零夹具=319 S0 合法形制):
  A. 仿旧模式 azaa 叶复活态: 可见+非置灰+角标「已复活可点」+悬停 tip
  B. 叶点击落点: URL tab=unitfile&sub=azaa+活动 pane-azaa+loadAz GET 通道+网格数据面 rows>0
     +B7/B8 保存键禁灰面(单435 2026-12-16 用户直令·H12 修复前停用·435 修订史)
  C. 深链接双路: ?tab=unitfile&sub=azaa 直落·?tab=approval&sub=azaa remap 保 sub 透传直落
  D. 简洁模式零变化: 26 项无 azaa 叶(仿旧独有)+置灰 22 账(20+2·azaa 移出=单413·五叶复活递减=单433)
  E. 挂载惰性: unitfile 默认载 azab·azaa 仅点击/深链才 loadAz(挂载窗口零 azaa GET)
  F. 全程零 POST 零 pageerror 零缺陷 toast 零 API ≥400
"""
import json, re, sys, urllib.parse
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"  # 405 课三参跑法族: [BASE]
MAP = json.load(open("/home/ubuntu/github/rainbowpq/work/ddcp388_dir/legacy_menu_map_391_v2.json", encoding="utf-8"))["leaves"]
fails, errs, badresp, toasts_bad, toasts_guid, gets_azaa, posts_all = [], [], [], [], [], [], []
NTOT = 0

def chk(name, cond, detail=""):
    global NTOT
    NTOT += 1
    print(("✅ " if cond else "❌ ") + name + (f"  [{detail}]" if detail and not cond else ""))
    if not cond:
        fails.append(name)

PANE_ID_JS = """() => {
    const els = [...document.querySelectorAll('.el-tabs__content .el-tab-pane')];
    const el = els.find(e => e.offsetParent !== null && e.offsetHeight > 0);
    return el ? el.id : ''; }"""  # 391 run10 课: 可见 pane 判 offsetParent(隐藏祖先内层页签假读防)
TXT_JS = """() => document.querySelector('.el-main').textContent.trim().length"""

with sync_playwright() as pw:
    br = pw.chromium.launch()
    pg = br.new_page(viewport={"width": 1600, "height": 1100})
    __import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
    bauth.bpage(pg, BASE)  # 单585 改④: 登录腿(context 注 cookie·守卫开罐形)
    # 单585 改④: 仿旧树页组过滤形(ui391 FM 同构)——legacyTreeF(index.html :262-267)=叶按
    # ps.has(target.tab) 过滤·位置锚/置灰账期望同步走过滤后 FM(/auth/me 实拍页组)。
    _me = pg.context.request.get(BASE.rstrip("/") + "/auth/me").json()
    PAGES585 = set(_me.get("pages") or [])
    FM = [lf for lf in MAP if not lf.get("target") or (lf["target"].get("tab") in PAGES585)]
    pg.add_init_script("window.addEventListener('unhandledrejection', function(e) {"
                       " console.error('UNHANDLED-REJECTION: ' + ((e.reason && e.reason.message) || e.reason)); });")
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:160]))
    pg.on("console", lambda m: errs.append("console: " + m.text[:160])
          if re.search(r"not defined|Cannot read|is not a function|(undefined|null)[^.]*properties", m.text) else None)
    pg.on("response", lambda r: badresp.append(f"{r.status} {r.url[-90:]}")
          if r.status >= 400 and any(s in r.url for s in ("/proc/", "/interaction/", "/wb/", "/codes", "/sync/")) else None)

    def on_req(r):
        try:
            u = r.url
            if r.method == "POST" and ("/proc/" in u or "/interaction/" in u):
                posts_all.append(urllib.parse.unquote(u)[-80:])
            elif r.method == "GET" and "azaa_cont-ab01store" in u.lower():
                gets_azaa.append(urllib.parse.unquote(u)[-90:])
        except Exception:
            pass
    pg.on("request", on_req)

    RB = lambda name: pg.locator(".el-radio-button__inner", has_text=name)  # EP radio-button 可点面=__inner(391 run1 实锚)

    def errsnap():
        return len(errs), len(badresp)

    def assert_clean(tag, e0, r0):
        newe = errs[e0:] + badresp[r0:]
        chk(f"{tag} 零渲染错误/零API失败", not newe, "; ".join(newe[:4]))

    # ══ D0 前置: 简洁模式基线(先断简洁再切仿旧) ══
    pg.goto(BASE + "/", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(900)
    simple_items = [re.sub(r"\s*\(建设中\)$", "", t.strip())
                    for t in pg.locator(".el-menu-item").all_inner_texts()]
    # 单585 改④: 简洁菜单=页组过滤形(menu computed :272-277)·期望项数=/auth/me 页组∩MENU 26 键
    KEYS26 = ["unitagr", "audit", "unitfile", "hire", "imports", "emplq", "change", "report",
              "social", "hz", "insure", "jishu", "yue", "yy", "tax", "special", "salary",
              "fees", "tddy", "calc", "money", "finq", "tdla", "approval", "query", "matters"]
    exp_simple = len([k for k in KEYS26 if k in PAGES585])
    chk("D1 简洁模式页组过滤形(无 azaa 叶=仿旧独有·单585)", len(simple_items) == exp_simple
        and not any("单位基本信息维护" in t for t in simple_items),
        f"got={len(simple_items)} exp={exp_simple} azaa_in_simple={any('单位基本信息维护' in t for t in simple_items)}")

    # ══ A. 仿旧模式 azaa 叶复活态 ══
    RB("仿旧模式").click()
    pg.wait_for_timeout(400)
    az_i = next(i for i, x in enumerate(FM) if x["code"] == "azaa")
    az = pg.locator(".el-aside .el-menu-item").nth(az_i)  # 位置锚(DOM 序=FM 过滤序·单585 页组过滤形)
    assert az.locator("span").first.inner_text() == "单位基本信息维护", "azaa 位置锚漂移"
    chk("A1 复活叶可见+非置灰(azaaOn=true 常态)", az.is_visible()
        and not az.evaluate("el => el.classList.contains('is-disabled')"))
    chk("A2 复活角标在册「(已复活可点)」", "已复活可点" in az.inner_text(),
        f"leaf_text={az.inner_text()!r}")
    tip = az.locator("span").first.get_attribute("title") or ""
    chk("A3 悬停 tip=已复活文案(单413)", "已复活可点" in tip and "已隐藏" not in tip,
        f"tip={tip!r}")

    # ══ D2 仿旧树置灰 16 账(azaa 移出=单413·复活递减=单433 子波1 azbc/tdha/tdhbb/tdhee/tdir
    #    +子波2 tdls/tdld/tdlw/tdlc+子波3 tdlt/tdlz·state disabled→tab·gen391 REVIVE_OVR 持久源·
    #    map 产源禁写故探针侧同步过滤) ══
    REVIVED = {"azbc", "tdha", "tdhbb", "tdhee", "tdir", "tdls", "tdld", "tdlw", "tdlc", "tdlt", "tdlz"}
    dis = pg.evaluate("""() => [...document.querySelectorAll('.el-aside .el-menu-item.is-disabled > span')]
        .filter(s => s.previousElementSibling === null)
        .map(s => s.textContent.trim())""")
    exp_dis = [lf["title"] for lf in FM if (lf["state"] in ("disabled", "dead") and lf["code"] not in REVIVED)
               or (lf["state"] == "hidden" and lf["code"] != "azaa")]  # 单585 改④: FM 过滤形(页组缺席叶不渲染不置灰)
    chk("D2 仿旧置灰账序(页组过滤形·单585·14 未迁移+2 旧侧停用-页组缺席叶)",
        dis == exp_dis, f"got={len(dis)} exp={len(exp_dis)} diff={set(dis) ^ set(exp_dis)}")

    # ══ B. 叶点击落点+loadAz 通道+数据面 ══
    e0, r0 = errsnap()
    g0, p0 = len(gets_azaa), len(posts_all)
    az.locator("span").first.click()
    pg.wait_for_timeout(1600)
    chk("B1 叶点击 URL=tab=unitfile&sub=azaa", "tab=unitfile&sub=azaa" in pg.url, f"url={pg.url}")
    chk("B2 活动 pane=pane-azaa(双层同启·页签层在)", pg.evaluate(PANE_ID_JS) == "pane-azaa",
        f"pane={pg.evaluate(PANE_ID_JS)}")
    n_tab = pg.get_by_role("tab", name="单位维护").count()
    chk("B3 unitfile el-tabs「单位维护」页签在册 count=1", n_tab == 1, f"n_tab={n_tab}")
    chk("B4 loadAz GET 通道命中≥1(REQ-azaa_cont-ab01Store-query)", len(gets_azaa) - g0 >= 1,
        f"gets={gets_azaa[g0:]}")
    rows = pg.locator("#pane-azaa .el-table__row").count()
    chk("B5 azaa 网格数据面 rows>0(ab01 主档正面断言·389 课形)", rows > 0, f"rows={rows}")
    toast_cls = [t.strip() for t in pg.locator(".el-message--error").all_inner_texts()]
    chk("B6 点击腿零缺陷 toast", not toast_cls, "; ".join(toast_cls[:4]))
    # B7/B8 单435(2026-12-16 用户直令「暂时不用，把保存按键改成灰色不可点击」): 保存键禁灰面断言
    # (H12 修复前停用·AzCases rebuildUnitChildIndex 根语义相反→AB01_CHILD 桶陈旧·432 排期表 §四-6)
    az_save = pg.locator("#pane-azaa button", has_text="保存").first  # DOM 计数用 locator(432 get_by_role hidden 课·活 pane 内)
    chk("B7 azaa 保存键禁灰(单435 用户直令·H12 修复前停用)", az_save.count() >= 1 and az_save.is_disabled(),
        f"count={az_save.count()} disabled={az_save.is_disabled() if az_save.count() else 'N/A'}")
    az_save.hover()  # 注记断言=305 形制: WbDsfTip=el-tooltip 无痕渲染(标签不留 DOM)→悬停断 .el-popper 文本
    pg.wait_for_timeout(700)
    az_tip = " ".join(pg.locator(".el-popper:visible").all_inner_texts())
    chk("B8 保存键注记在(悬浮 tip 含单435+禁灰缘由·305 popper 形制)", "单435" in az_tip and "禁灰" in az_tip, f"tip={az_tip[:200]!r}")
    pg.mouse.move(10, 400)  # away 关 tip(331 课)
    pg.wait_for_timeout(300)
    assert_clean("B azaa 复活链", e0, r0)

    # ══ E. 挂载惰性: 全程至今零 POST(纯读)+azaa 惰性 only-after-click ══
    chk("E1 全程零 POST(纯读形·写腿归 probe347 API 层)", not posts_all,
        f"posts={posts_all[:6]}")

    # ══ C1. 深链接直落 ══
    g1 = len(gets_azaa)
    pg.goto(f"{BASE}/?tab=unitfile&sub=azaa", wait_until="domcontentloaded", timeout=30000)
    pg.wait_for_timeout(1600)
    chk("C1 ?tab=unitfile&sub=azaa 直落 pane-azaa+非空白",
        pg.evaluate(PANE_ID_JS) == "pane-azaa" and pg.evaluate(TXT_JS) > 80,
        f"pane={pg.evaluate(PANE_ID_JS)} txtlen={pg.evaluate(TXT_JS)}")
    chk("C1+ 直落触发 loadAz≥1(惰性恰在深链时点亮)", len(gets_azaa) - g1 >= 1,
        f"Δgets={len(gets_azaa) - g1}")

    # ══ C2. approval 旧地址 remap 保 sub 透传 ══
    pg.goto(f"{BASE}/?tab=approval&sub=azaa", wait_until="domcontentloaded", timeout=30000)
    pg.wait_for_timeout(1600)
    chk("C2 ?tab=approval&sub=azaa remap→unitfile#pane-azaa(复活后原落 azab 形终止)",
        "tab=unitfile&sub=azaa" in pg.url and pg.evaluate(PANE_ID_JS) == "pane-azaa",
        f"url={pg.url} pane={pg.evaluate(PANE_ID_JS)}")

    # ══ E2. unitfile 默认落 azab(azaa 惰性不占默认·388 形维持) ══
    pg.goto(f"{BASE}/?tab=unitfile", wait_until="domcontentloaded", timeout=30000)
    pg.wait_for_timeout(1400)
    chk("E2 ?tab=unitfile 默认落 azab(azaa 惰性·仅显式点名才载)",
        pg.evaluate(PANE_ID_JS) == "pane-azab", f"pane={pg.evaluate(PANE_ID_JS)}")

    # ══ F. 全程收口 ══
    chk("F1 全程零 pageerror/console 崩词", not errs, "; ".join(errs[:4]))
    chk("F2 全程零 API ≥400", not badresp, "; ".join(badresp[:4]))
    toast_all = [t.strip() for t in pg.locator(".el-message--error").all_inner_texts()]
    chk("F3 全程零缺陷 toast(「请」字头引导类如实申报)",
        not [t for t in toast_all if not t.startswith("请")], "; ".join(toast_all[:4]))

    pg.close(); br.close()

print(f"═══ ui413_azaa 结果: PASS {NTOT - len(fails)} / FAIL {len(fails)} (共 {NTOT})")
if toasts_guid:
    print("   · 引导类 toast(合法·如实申报):", toasts_guid[:6])
print("RESULT:", "ALL-PASS" if not fails else f"FAIL x{len(fails)}: {fails[:8]}")
sys.exit(0 if not fails else 1)
