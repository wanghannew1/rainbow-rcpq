#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui391_menu.py — 单391 左侧菜单双模式 UI 级实弹(playwright·本地 18080(单570 恒行随动勘形)).

断言面:
  A. 默认态: localStorage 空=简洁模式(simple 菜单在·legacy 不在)·现行 26 项 9 组零变化
  B. 切换: 仿旧↔简洁·偏好持久(F5)·当前页不丢(切模式时主区组件不动)
  C. 仿旧树快照 vs map 全等(根/组/叶名+序 150)·置灰 17 账(disabled 14+dead 2+hidden 1·账面随复活递减=C2/C3 现行断言·28=单433 前基数)
  D. 可点 122 逐项真点击落点: 62 tab=激活 pane-<sub>·60 page=页挂载+主区非空白(122=pristine 口径·复活叶 MAP 态仍 disabled=D 段跳过恒 122·复活叶真点击归 ui433w*); 全程零缺陷
     toast(「请」字头引导类单列申报)+零 pageerror/rejection/≥400
  E. azaa 联动: WB.azaaState.azaaOn=true→「单位维护」叶可点→点击落 unitfile&sub=azaa pane-azaa
  F. 守卫段(389 同病收口): report/salary/audit 无效 sub→默认首签非空白
G/H 面归 ui388_menu(简洁模式零变化全量回归·本探针只做 391 新增面)。
"""
import json, re, sys
from playwright.sync_api import sync_playwright

BASE = "http://localhost:18080"   # 单570 责令恒行随动勘形: 本地罐=18080 双旗(2026-12-25 起)·8080 旧形废
# 单575 勘形: argv[1] 可选 BASE 覆盖(缺省 18080 行为不变)——守卫开实例下本探针会被 302 登录页
# 假红(电池575 本地分支传 18081 守卫关实例; 无参沿用=既有电池 437 形不变)
if len(sys.argv) > 1 and sys.argv[1].startswith("http"): BASE = sys.argv[1]
MAP = json.load(open("/home/ubuntu/github/rainbowpq/work/ddcp388_dir/legacy_menu_map_391_v2.json", encoding="utf-8"))["leaves"]  # 单393: v1→v2(组序=gseq asc·首组错位缺陷修正)
fails, errs, badresp, toasts_bad, toasts_guid = [], [], [], [], []

def chk(name, cond, detail=""):
    print(("✅ " if cond else "❌ ") + name + (f"  [{detail}]" if detail and not cond else ""))
    if not cond:
        fails.append(name)

def toast_cls(tag):
    # ElMessage error toast 分类: 「请」字头=引导面(如实申报不判 FAIL)·其余=缺陷
    for t in pg.locator(".el-message--error").all_inner_texts():
        t = t.strip()
        (toasts_guid if t.startswith("请") else toasts_bad).append(f"{tag}: {t[:60]}")

PANE_ID_JS = """() => {
    const els = [...document.querySelectorAll('.el-tabs__content .el-tab-pane')];
    const el = els.find(e => e.offsetParent !== null && e.offsetHeight > 0);
    return el ? el.id : ''; }"""  # run10 课: 可见 pane 判 offsetParent(隐藏祖先内层页签假读防)
TXT_JS = """() => document.querySelector('.el-main').textContent.trim().length"""

with sync_playwright() as pw:
    br = pw.chromium.launch()
    pg = br.new_page(viewport={"width": 1600, "height": 1100})
    __import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
    bauth.bpage(pg, BASE)  # 单585 改④: 登录腿(context 注 cookie·守卫开罐形)
    pg.add_init_script("window.addEventListener('unhandledrejection', function(e) {"
                       " console.error('UNHANDLED-REJECTION: ' + ((e.reason && e.reason.message) || e.reason)); });")
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:160]))
    pg.on("console", lambda m: errs.append("console: " + m.text[:160])
          if re.search(r"not defined|Cannot read|is not a function|(undefined|null)[^.]*properties", m.text) else None)
    pg.on("response", lambda r: badresp.append(f"{r.status} {r.url[-90:]}")
          if r.status >= 400 and any(s in r.url for s in ("/proc/", "/interaction/", "/wb/", "/codes", "/sync/")) else None)

    RB = lambda name: pg.locator(".el-radio-button__inner", has_text=name)  # EP radio-button: 可点面=__inner span(隐藏 input 拦 pointer·run1 实锚)

    # 单585 改④: 登录账号页组实取(/auth/me·context cookie 随行)——期望树按页组自适过滤
    # (与 index.html legacyTreeF 同一语义: 叶保留=无落点(!lf.target)或 target.tab∈页组;
    #  空组标题仍渲染=map() 不滤组·根滤 some(g=>leaves.length) 实文 :266-270)。
    # 匿名时代 26 项/150 叶硬基线随登录态修形=期望随会话自适(任意账号双态可跑)。
    _me = pg.context.request.get(BASE.rstrip("/") + "/auth/me").json()
    PAGES585 = set(_me.get("pages") or [])
    FM = [lf for lf in MAP if not lf.get("target") or (lf["target"].get("tab") in PAGES585)]

    def errsnap():
        return len(errs), len(badresp)

    def assert_clean(tag, e0, r0):
        newe = errs[e0:] + badresp[r0:]
        chk(f"{tag} 零渲染错误/零API失败", not newe, "; ".join(newe[:4]))

    # ══ A. 默认态=simple ══
    pg.goto(BASE + "/", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(900)
    simple_items = [re.sub(r"\s*\(建设中\)$", "", t.strip())
                    for t in pg.locator(".el-menu-item").all_inner_texts()]
    # 单585 改④: 菜单项数随页组自适(index.html menu computed :275 ps.has(it.key) 同语义
    # ·匿名 26 硬断修形——zhanghsh 26 页组缺 tddy=25 项)
    _exp_simple = 26 - (0 if "tddy" in PAGES585 else 1)
    chk("A1 默认简洁模式: 现行菜单项=页组过滤期望", len(simple_items) == _exp_simple,
        f"got={len(simple_items)} exp={_exp_simple} pages={len(PAGES585)}")
    chk("A2 默认简洁模式: legacy 树不渲染", pg.locator(".el-aside .el-menu").count() == 1,
        f"menu blocks={pg.locator('.el-aside .el-menu').count()}")
    chk("A3 localStorage 默认 simple", pg.evaluate("localStorage.getItem('rcpq_menu_mode')") is None)

    # ══ B. 切换+持久+当前页不丢 ══
    pg.goto(f"{BASE}/?tab=salary&sub=tddg", wait_until="domcontentloaded", timeout=30000)
    pg.wait_for_timeout(1100)
    before_txt = pg.evaluate(TXT_JS)
    RB("仿旧模式").click()
    pg.wait_for_timeout(400)
    chk("B1 切仿旧: 当前页不丢(salary pane-tddg 仍活)",
        pg.evaluate(PANE_ID_JS) == "pane-tddg" and pg.evaluate(TXT_JS) == before_txt,
        f"pane={pg.evaluate(PANE_ID_JS)} txt={pg.evaluate(TXT_JS)}≠{before_txt}")
    chk("B2 偏好落 localStorage", pg.evaluate("localStorage.getItem('rcpq_menu_mode')") == "legacy")
    pg.reload(wait_until="domcontentloaded", timeout=30000)
    pg.wait_for_timeout(900)
    chk("B3 F5 保持仿旧(simple 菜单不在)", pg.evaluate("localStorage.getItem('rcpq_menu_mode')") == "legacy"
        and pg.locator(".el-aside .el-menu").count() == 1
        and pg.get_by_role("radio", name="仿旧模式").is_checked())
    RB("简洁模式").click()
    pg.wait_for_timeout(300)
    chk("B4 切回简洁: salary 页不丢", pg.evaluate(PANE_ID_JS) == "pane-tddg")
    RB("仿旧模式").click()  # 后续段留在仿旧态
    pg.wait_for_timeout(300)

    # ══ C. 仿旧树快照 vs map 全等 ══
    flat = pg.evaluate("""() => {
      const out = [];
      const aside = document.querySelector('.el-aside');
      for (const el of aside.querySelectorAll('.el-menu-item-group__title, .el-menu-item > span')) {
        if (el.classList.contains('el-menu-item-group__title'))
          out.push({ t: el.textContent.trim().replace(/^\\u3000+/, ''), kind: 'g' });
        else if (el.previousElementSibling === null)  // 首子 span=叶名(角标 span 非首子=跳过)
          out.push({ t: el.textContent.trim(), kind: 'l' });
      }
      return out; }""")
    # 期望快照自 MAP 重建(tree() 保序=map 序: 根题→组题→叶名交织)——单585 改④ 页组自适:
    # 无保留叶的根整枝剔除(legacyTreeF 尾 .filter some 实文)·空组标题仍渲染(map() 不滤组)
    # ·叶按页组保留(无落点叶恒留=置灰族)
    roots_kept = set(lf["root"] for lf in FM)
    exp = []
    cur_r = cur_g = None
    for lf in MAP:
        if lf["root"] not in roots_kept:
            continue
        if lf["root"] != cur_r:
            cur_r = lf["root"]; exp.append(("g", cur_r)); cur_g = None
        if (cur_r, lf["group"]) != cur_g:
            cur_g = (cur_r, lf["group"]); exp.append(("g", lf["group"]))
        if not lf.get("target") or lf["target"].get("tab") in PAGES585:
            exp.append(("l", lf["title"]))
    got = [(x["kind"], x["t"]) for x in flat]
    chk("C1 仿旧树快照 vs map 全等(根/组/叶 150+题序)", got == exp,
        f"len={len(got)}≠{len(exp)} 首异={[i for i,(a,b) in enumerate(zip(got,exp)) if a!=b][:3]}")
    # ── 单393 组序正面断言(v1 首组错位缺陷回归钉·map/DOM 双面各自独立成立) ──
    blocks393 = []
    for lf in MAP:
        g = (lf["root"], lf["group"])
        if not blocks393 or (blocks393[-1][0], blocks393[-1][1]) != g:
            blocks393.append([g[0], g[1], lf["gseq"], 1])
        else:
            blocks393[-1][3] += 1
    chk("C1a map 组序: 首组=单位协议管理·组首叶=新签单位协议申请",
        (blocks393[0][0], blocks393[0][1]) == ("人才派遣管理", "单位协议管理") and MAP[0]["title"] == "新签单位协议申请",
        f"first={blocks393[0][:2]} leaf0={MAP[0]['title']}")
    chk("C1b map 综合子组序=系统参数信息管理→在线问题管理平台",
        [b[1] for b in blocks393 if b[0] == "综合信息管理"] == ["系统参数信息管理", "在线问题管理平台"],
        f"got={[b[1] for b in blocks393 if b[0] == '综合信息管理']}")
    chk("C1c DOM 组序: 首组=人才派遣管理|单位协议管理·首叶=新签单位协议申请",
        got[0] == ("g", "人才派遣管理") and got[1] == ("g", "单位协议管理") and got[2] == ("l", "新签单位协议申请"),
        f"got[:3]={got[:3]}")
    zroot = got.index(("g", "综合信息管理"))
    chk("C1d DOM 综合子组序=系统参数信息管理→在线问题管理平台",
        [t for k, t in got[zroot:] if k == "g"] == ["综合信息管理", "系统参数信息管理", "在线问题管理平台"],
        f"子组={[t for k, t in got[zroot:] if k == 'g']}")
    dis = pg.evaluate("""() => [...document.querySelectorAll('.el-aside .el-menu-item.is-disabled > span')]
        .filter(s => s.previousElementSibling === null)
        .map(s => s.textContent.trim())""")  # run2 课: 只取首子 span(角标 span 第二子·got=56=28×2 假账)
    REVIVED433 = {"azbc", "tdha", "tdhbb", "tdhee", "tdir", "tdls", "tdld", "tdlw", "tdlc", "tdlt", "tdlz"}  # 单433 复活叶(子波1 五叶+子波2 资金四叶+子波3 垫付两叶)(MAP=pristine JSON 只读故探针侧过滤=ui413_azaa D2 同律·随叶复活递减)
    exp_dis = [lf["title"] for lf in MAP if (lf["state"] in ("disabled", "dead")
               and lf["code"] not in REVIVED433)
               or (lf["state"] == "hidden" and lf["code"] != "azaa")]
    chk("C2 置灰 16 账(14 未迁移+2 旧侧停用·azaa 移出=单413·复活十一叶递减=单433 子波1五+子波2四+子波3二)",
        len(dis) == 16 and dis == exp_dis,
        f"got={len(dis)} exp={len(exp_dis)} diff={set(dis) ^ set(exp_dis)}")
    badges = pg.evaluate("""() => [...document.querySelectorAll('.el-aside .el-menu-item')]
        .filter(li => li.classList.contains('is-disabled')).map(li => li.textContent.trim())""")
    chk("C3 置灰角标齐(未迁移/旧侧停用·「维护页签已隐藏」随复活归零=单413·未迁移 25→14=单433 十一叶递减)",
        sum(1 for b in badges if "未迁移" in b) == 14 and sum(1 for b in badges if "旧侧停用" in b) == 2
        and sum(1 for b in badges if "维护页签已隐藏" in b) == 0, "; ".join(badges[:6]))

    # ══ D. 可点 122 逐项真点击落点 ══
    lis = pg.locator(".el-aside .el-menu-item")
    chk("D0 仿旧叶 li 总数=150", lis.count() == len(FM), f"got={lis.count()} exp={len(FM)}")
    ok = 0
    for i, lf in enumerate(FM):  # 单585 改④: 渲染列=FM(页组过滤后)·nth 位序随 FM 自适
        st_, t = lf["state"], lf["target"]
        if st_ in ("disabled", "dead", "hidden"):
            continue
        e0, r0 = errsnap()
        # 位置锚(run2 课: EP el-menu-item 不落 index 属性=属性锚恒 0)——DOM 序=map 序(C1 全等已证),
        # nth(i)+标题自检=双保险
        item = lis.nth(i)
        got_t = item.locator("span").first.inner_text()
        if got_t != lf["title"]:
            chk(f"D 锚自检 {lf['code']}-{lf['seq']}", False, f"nth({i}) title={got_t!r}≠{lf['title']!r}")
            continue
        item.locator("span").first.click()
        pg.wait_for_timeout(1250)
        url_ok = f"tab={t['tab']}" in pg.url and (not t.get("sub") or f"sub={t['sub']}" in pg.url)
        pane = pg.evaluate(PANE_ID_JS)
        if st_ == "tab":
            land = pane == f"pane-{t['sub']}"
            detail = f"pane={pane} url={pg.url[-60:]}"
        else:  # page
            # 门槛=2×空白壳(388 空白壳=41 字符实锚): 稀疏查询先行面(如 tddy 挂载=85)合法过,
            # 壳态(41)/空白(pane=空+组件未挂)必不过; 组件在册+零错零缺陷 toast 由 assert_clean 兜底
            land = pg.evaluate(f"!!WB.pages['{t['tab']}']") and pg.evaluate(TXT_JS) > 70
            detail = f"pane={pane} txtlen={pg.evaluate(TXT_JS)}"
        chk(f"D {lf['root'][:2]}|{lf['title']}→{st_}:{t['tab']}" + (f"/{t['sub']}" if t.get('sub') else ""),
            url_ok and land, detail)
        toast_cls(f"D {lf['title']}")
        assert_clean(f"D {lf['title']}", e0, r0)
        ok += 1
    exp_click = sum(1 for lf in FM if lf["state"] in ("tab", "page"))  # 单585 改④: 可点账随页组过滤 FM 自适(122=匿名全树)
    chk(f"D 总账: 可点逐项真点击 {ok}/{exp_click}", ok == exp_click)

    # ══ E. azaa 联动 ══
    pg.goto(BASE + "/", wait_until="domcontentloaded", timeout=30000)
    pg.wait_for_timeout(700)
    RB("仿旧模式").click()
    pg.wait_for_timeout(300)
    az_i = next(i for i, x in enumerate(FM) if x["code"] == "azaa")  # 单585 改④: FM 过滤序(zhanghsh 形下 MAP 序恰同=侥幸, 不作依凭)
    az = pg.locator(".el-aside .el-menu-item").nth(az_i)  # 位置锚(run2 课同源: EP 不落 index 属性)
    assert az.locator("span").first.inner_text() == "单位基本信息维护", "azaa 位置锚漂移(叶名=旧树叶名 非页签名)"
    # 单413 复活后 E 段重写(原 E1 门关置灰/E2 瞬态翻转已随 azaaOn=true 常态化失效):
    chk("E1 azaa 复活默认态: 叶可点(非置灰·azaaOn=true 常态·单413)",
        not az.evaluate("el => el.classList.contains('is-disabled')"))
    chk("E2 复活角标在册: (已复活可点)", "已复活可点" in az.inner_text(),
        f"leaf_text={az.inner_text()!r}")
    e0, r0 = errsnap()
    az.locator("span").first.click()
    pg.wait_for_timeout(1300)
    chk("E3 点击落 unitfile&sub=azaa→pane-azaa",
        "tab=unitfile&sub=azaa" in pg.url and pg.evaluate(PANE_ID_JS) == "pane-azaa",
        f"url={pg.url} pane={pg.evaluate(PANE_ID_JS)}")
    assert_clean("E azaa 联动", e0, r0)

    # ══ F. 守卫段(389 同病收口) ══
    for p, dpane in [("report", "pane-a"), ("salary", "pane-check"), ("audit", "pane-tdbd")]:
        pg.goto(f"{BASE}/?tab={p}&sub=__zzz391__", wait_until="domcontentloaded", timeout=30000)
        pg.wait_for_timeout(1200)
        pane, txt = pg.evaluate(PANE_ID_JS), pg.evaluate(TXT_JS)
        chk(f"F {p} 无效 sub 落默认 {dpane} 非空白", pane == dpane and txt > 80, f"pane={pane} txtlen={txt}")
        toast_cls(f"F {p}")

    pg.close(); br.close()

if toasts_guid:
    print("   · 引导类 toast(合法·如实申报):", toasts_guid[:8], f"(共{len(toasts_guid)})")
chk("G 全程零缺陷 toast", not toasts_bad, "; ".join(toasts_bad[:5]))
print("RESULT:", "ALL-PASS" if not fails else f"FAIL x{len(fails)}: {fails[:8]}")
sys.exit(0 if not fails else 1)
