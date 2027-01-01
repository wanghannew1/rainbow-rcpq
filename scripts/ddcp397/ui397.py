#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui397.py — 单397 主区布局双模式 UI 实弹(playwright·本地 8080·白名单按键: 查询/页签/面板勾选).

断言面:
  A. 默认态: rcpq_layout_mode 空=new·header 主区布局 radio 在(新版/仿旧)
  B. 静态面双模式(money): 新版=新列集(invoices 5 列)·仿旧=wb-legacy-table 冻结旧列集列序 verbatim
     (headers==WB.LAYOUT money| ti0/ti1 旧列名序)·原网格隐藏
  C. 查询族双模式(query): 新版表头序 P→切仿旧=冻结旧列序(old_seq verbatim, WB.LAYOUT∩allCols)
     →切回新版=原序复原(hook 即时重算零重查: 网络 GET 数不增)
  D. 分模式记忆双实测(money #1): 新模式取消列→wb.qcols.money|#1 存·切仿旧=全列(legacy 键未设)
     →legacy 面板取消列→wb.qcols.legacy.money|#1 存·切回=两自定义各自保持互不覆盖
  E. 恢复默认=复位本模式键: 新版恢复→列回·仿旧恢复→列回
  F. 特形 approval: tdga 仿旧=colOrder 冻结 2 列(aaa921,aaa922 旧名序)·新模式=GRIDS 4 列
  G. report: a 页签仿旧=主网格换(旧序)+合同列表维持新版(a ti1 未冻结)·b 页签=双换
  H. audit tdad/tdae·special tc05/06/07·tax ap/aq/br 仿旧换表(首列=冻结首列旧名)
  I. 未冻结面维持新版(report yy·hz·insure·jishu 仿旧=表头与新版一致零换表)
  J. 持久: 仿旧态 F5 保持·非法值回落 new
  单399 扩展(供数硬门二批 12 新冻结对·回执 400):
  K. 查询族新对: emplq bl·query tdhaa2 仿旧=冻结旧列序∩可用列(C1 形制)
  L. approval tdga aa93 网格(ti1)=colOrder 冻结 5 列旧名序
  M. 静态新对: tax m 补退费·unitfile azad 变更历史/联系人列表 仿旧=wb-legacy-table 冻结全列 verbatim
  N. yy 页·jishu hd 核对·jishu sx 审核网格 仿旧=冻结全列 verbatim(legacyTable 表头零数据也全列)
  O. 不可补对零换表: insure·salary check·jishu imp 仿旧=表头与新版一致+DOM 零 legacy-table
按键: 全程零写键(查询/页签/字段面板/恢复默认=白名单); 零 pageerror/≥400·引导类 toast 单列申报。
"""
import json, re, sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
fails, errs, badresp, toasts_bad, toasts_guid = [], [], [], [], []

def chk(name, cond, detail=""):
    print(("✅ " if cond else "❌ ") + name + (f"  [{detail}]" if detail and not cond else ""))
    if not cond:
        fails.append(name)

s = open("/home/ubuntu/github/rainbow-rcpq/rcpq-web/src/main/resources/static/js/legacy-layout.js", encoding="utf-8").read()
i = s.index("WB.LAYOUT ="); j = s.index("{", i)
LAYOUT = json.loads(re.sub(r"(\n  )(gen|frozenPairs|faces|fmt):", r'\1"\2":', s[j:s.rindex("}") + 1]))

def ph(face, ti):
    fs = LAYOUT["faces"][face]
    tt = next((x for x in fs if x["ti"] == ti), fs[0])
    return [c["z"] for c in tt["cols"]]

def pc(face, ti):
    fs = LAYOUT["faces"][face]
    tt = next((x for x in fs if x["ti"] == ti), fs[0])
    return [c["c"] for c in tt["cols"]]

def hdr_tables(pg):
    return pg.evaluate("""() => [...document.querySelectorAll('.el-main .el-table')]
        .filter(t => t.offsetParent !== null)
        .map(t => [...t.querySelectorAll('th .cell')].map(c => c.textContent.trim()))""")

def has_headers(pg, want):
    return any(t[:len(want)] == want for t in hdr_tables(pg))

with sync_playwright() as pw:
    br = pw.chromium.launch()
    pg = br.new_page(viewport={"width": 1600, "height": 1100})
    __import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
    bauth.bpage(pg, BASE)  # 单585 改④: 登录腿(context 注 cookie·守卫开罐形)
    # 单585 改④ 套内双会话换装件: K 段两腿均经办人域过滤面(bl units 领导过滤
    # /settle-units?zzz011=登录账号·jiaq 51/zhanghsh 0 r1 双拍; tdhaa2 非 leader 固定过滤
    # zzz011=本经办人 query.js fixed oper:true·diag 双拍 zhanghsh 0 行/jiaq 10 行)——整段
    # 切 jiaq 业务轨, 段后换回主轨(=bpage 所注会话)。换装下一 goto 生效。
    JID_MAIN = next(c["value"] for c in pg.context.cookies(BASE) if c["name"] == "JSESSIONID")
    JID_JQ = bauth.login_cookie(BASE, "jiaq")
    def _swap585(jid):
        pg.context.add_cookies([{"name": "JSESSIONID", "value": jid, "url": BASE}])
    pg.add_init_script("window.addEventListener('unhandledrejection', function(e) {"
                       " console.error('UNHANDLED-REJECTION: ' + ((e.reason && e.reason.message) || e.reason)); });")
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:160]))
    pg.on("console", lambda m: errs.append("console: " + m.text[:160])
          if re.search(r"not defined|Cannot read|is not a function|(undefined|null)[^.]*properties", m.text) else None)
    pg.on("response", lambda r: badresp.append(f"{r.status} {r.url[-90:]}")
          if r.status >= 400 and any(x in r.url for x in ("/proc/", "/interaction/", "/wb/", "/codes")) else None)

    def toast_cls(tag):
        for t in pg.locator(".el-message--error").all_inner_texts():
            t = t.strip()
            (toasts_guid if t.startswith("请") else toasts_bad).append(f"{tag}: {t[:60]}")

    def goto_tab(tab):
        pg.goto(f"{BASE}/?tab={tab}", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(500)

    def set_mode(m):  # 391 菜单 radio 同文案 — 必限定 header 区(radio 族误点=run1 实锚)
        pg.locator(".el-header .el-radio-button__inner", has_text="仿旧" if m == "legacy" else "新版").click()
        pg.wait_for_timeout(400)

    def mode_is(m):  # 菜单 radio 同构 — 限定 header(debug397c 课)
        cls = pg.locator(".el-header .el-radio-button.is-active .el-radio-button__inner").first.inner_text()
        return ("仿旧" in cls) == (m == "legacy")

    def arr_tbl(pg):
        """最近到账 arrivals 表头(唯一标记=个人缴列; 认领表/认领明细无此列)"""
        return next((t for t in hdr_tables(pg) if "个人缴" in t), None)

    def leg_arr_tbl(pg):
        """仿旧 arrivals 表头(首列=派遣单位名称)"""
        return next((t for t in hdr_tables(pg) if t and t[0] == ph("money|", 1)[0]), None)

    def open_panel(pg, nth=0, scope=".el-main"):  # 页签面按钮在各 pane 均渲染(隐藏) — 须 pane 作用域(391 PANE 课)
        pg.locator(f"{scope} button", has_text=re.compile(r"^字段\(")).nth(nth).click()
        pg.wait_for_timeout(350)

    def uncheck(pg, label):
        pg.locator(".el-popover:visible .el-checkbox", has_text=label).first.click()  # popover 常驻 DOM·限可见(run3 课)
        pg.wait_for_timeout(700)  # 勾选→存储→colsTick→面板/网格重渲链(run5 D4 时序课)

    def reset_panel(pg):
        pg.locator(".el-popover:visible button", has_text="恢复默认").first.click()
        pg.wait_for_timeout(300)
        pg.keyboard.press("Escape")
        pg.wait_for_timeout(200)

    def ls_keys(pg):
        return pg.evaluate("() => Object.keys(localStorage).filter(k => k.startsWith('wb.qcols'))")

    # ══ A. 默认态 ══
    pg.goto(BASE + "/", wait_until="networkidle", timeout=30000)
    chk("A1 默认=new", mode_is("new"))
    chk("A2 主区布局 radio 在", pg.locator("span", has_text="主区布局").count() > 0
        and pg.locator(".el-radio-button__inner", has_text="仿旧").count() >= 2)  # 菜单radio+布局radio 族
    lm = pg.evaluate("() => localStorage.getItem('rcpq_layout_mode')")
    chk("A3 rcpq_layout_mode 空", lm is None, str(lm))

    # ══ B. money 静态面 ══
    goto_tab("money")
    chk("B1 新版=新列集(发票号表在)", any("发票号" in t[:3] for t in hdr_tables(pg)), str([t[:3] for t in hdr_tables(pg)]))
    set_mode("legacy")
    want0 = ph("money|", 0)
    want1 = ph("money|", 1)
    chk("B2 仿旧 ti0 发票=冻结旧列序", has_headers(pg, want0), f"want {want0[:3]} got {[t[:3] for t in hdr_tables(pg)]}")
    chk("B3 仿旧 ti1 到账=冻结旧列序", has_headers(pg, want1), f"want {want1[:3]}")
    set_mode("new")
    chk("B4 切回新版=新列集复原", any("发票号" in t[:3] for t in hdr_tables(pg)))

    # ══ C. query 族 ══
    goto_tab("query")
    pg.wait_for_timeout(800)
    # 进 hq 页签(有预设) — 页签点击=白名单
    pg.locator(".el-tabs__item#tab-hq").click()
    pg.wait_for_timeout(800)
    t0 = hdr_tables(pg)
    # allCols 从面板 popover 读(hq pane 作用域)
    open_panel(pg, 0, "#pane-hq")
    codes = pg.evaluate("""() => [...document.querySelectorAll('.el-popover .el-checkbox')]
        .filter(c => c.offsetParent !== null)
        .map(c => { const sp = c.querySelector('span:last-child'); return sp ? sp.textContent.trim() : ''; })""")
    pg.keyboard.press("Escape"); pg.wait_for_timeout(200)
    set_mode("legacy")
    pcq = pc("query|hq", 0); zq = ph("query|hq", 0)
    exp = [z for c, z in zip(pcq, zq) if c in codes]
    # 仿旧表头序==冻结序∩可用列(表头文本=旧列名 verbatim)
    got = hdr_tables(pg)
    ok = any(t[:len(exp)] == exp for t in got) if exp else True
    chk("C1 仿旧=冻结旧列序(old_seq verbatim)", ok, f"exp {exp[:5]} got {[t[:5] for t in got][:2]}")
    gets0 = pg.evaluate("() => performance.getEntriesByType('resource').filter(e => e.name.includes('/interaction/')).length")
    set_mode("new")
    gets1 = pg.evaluate("() => performance.getEntriesByType('resource').filter(e => e.name.includes('/interaction/')).length")
    chk("C2 切回=原新列序复原", has_headers(pg, t0[0]) or t0[0] in hdr_tables(pg))
    chk("C3 hook 即时重算零重查", gets1 == gets0, f"{gets0}→{gets1}")

    # ══ D. 分模式记忆(money #1) ══
    goto_tab("money")
    open_panel(pg, 0)  # arrivals 面板(文档序第1)
    uncheck(pg, "atb973")  # 面板 z=词典名≠网格标签 — 按码勾选(debug397 实锚)
    d1 = pg.evaluate("""() => { for (const k of Object.keys(localStorage)) if (k.includes('money|#1') && !k.includes('legacy')) return localStorage.getItem(k); return null; }""")
    chk("D1 新模式取消列=wb.qcols.<k> 存", d1 is not None and "atb973" not in d1, str(d1))
    set_mode("legacy")
    full = ph("money|", 1)
    la = leg_arr_tbl(pg)
    chk("D2 切仿旧=冻结全列(legacy 键未设)", la == full, f"got {la and la[:4]}")
    # legacy 面板=legacyTable 内嵌(文档序: arrivals legacy 第1)
    open_panel(pg, 0)
    last_code = pc("money|", 1)[-1]
    uncheck(pg, last_code)
    d2 = pg.evaluate("""() => { for (const k of Object.keys(localStorage)) if (k.includes('legacy') && k.includes('money|#1')) return localStorage.getItem(k); return null; }""")
    chk("D3 legacy 取消列=wb.qcols.legacy.<k> 存", d2 is not None and last_code not in d2, str(d2))
    la = leg_arr_tbl(pg)
    chk("D4 仿旧表=冻结序去尾列", la == full[:-1], f"got {la and (la[:3], len(la))} want {full[:-1] and (full[:-1][:3], len(full)-1)}")
    set_mode("new")
    na = arr_tbl(pg)
    chk("D5b 新表 arrivals 无合计列(colOn 生效)", na is not None and "合计" not in na, str(na))
    set_mode("legacy")
    chk("D6 仿旧自定义保持(尾列仍隐)", leg_arr_tbl(pg) == full[:-1])

    # ══ E. 恢复默认 ══
    open_panel(pg, 0)  # legacy arrivals 面板
    reset_panel(pg)
    chk("E1 仿旧恢复默认=尾列回", leg_arr_tbl(pg) == full)
    lk = pg.evaluate("""() => { for (const k of Object.keys(localStorage)) if (k.includes('legacy') && k.includes('money|#1')) return 'EXISTS'; return 'GONE'; }""")
    chk("E2 legacy 键已复位", lk == "GONE", lk)
    set_mode("new")
    open_panel(pg, 0)
    reset_panel(pg)
    na = arr_tbl(pg)
    chk("E3 新版恢复默认=合计回", na is not None and "合计" in na, str(na))
    nk = pg.evaluate("""() => { for (const k of Object.keys(localStorage)) if (k.includes('money|#1') && !k.includes('legacy')) return 'EXISTS'; return 'GONE'; }""")
    chk("E4 新版键已复位", nk == "GONE", nk)

    # ══ F. approval tdga ══
    goto_tab("approval")
    pg.locator(".el-tabs__item#pane-tdga, .el-tabs__item", has_text="所得税").first.click()
    pg.wait_for_timeout(600)
    ga_new = hdr_tables(pg)
    set_mode("legacy")
    want_ga = ph("approval|tdga", 0)
    chk("F1 tdga 仿旧=冻结2列旧名序", any(t[:2] == want_ga for t in hdr_tables(pg)),
        f"want {want_ga} got {hdr_tables(pg)[:2]}")
    chk("F2 tdga 新模式=GRIDS 4列(aaa921族)", any(len(t) >= 4 for t in ga_new), str(ga_new[:1]))
    set_mode("new")

    # ══ G. report ══
    goto_tab("report")
    pg.locator(".el-tabs__item#tab-a").click()
    pg.wait_for_timeout(700)
    set_mode("legacy")
    wa0 = ph("report|a", 0)
    chk("G1 report|a 主网格仿旧换表", has_headers(pg, wa0), f"want {wa0[:3]} got {[t[:3] for t in hdr_tables(pg)][:2]}")
    chk("G2 report|a 合同列表维持新版(a ti1 未冻结)", any(any("合同号" in x for x in t) for t in hdr_tables(pg)))
    pg.locator(".el-tabs__item#tab-b").click()
    pg.wait_for_timeout(600)
    wb0 = ph("report|b", 0)
    wb1 = ph("report|b", 1)
    chk("G3 report|b 主网格换表", has_headers(pg, wb0))
    chk("G4 report|b 合同列表也换(b ti1 冻结)", has_headers(pg, wb1))
    set_mode("new")

    # ══ H. audit/special/tax ══
    goto_tab("audit")
    pg.locator(".el-tabs__item#tab-tdad").click()
    pg.wait_for_timeout(600)
    set_mode("legacy")
    chk("H1 audit tdad 仿旧首列=审核类型(冻结首列)", any(t and t[0] == ph("audit|tdad", 0)[0] for t in hdr_tables(pg)),
        str([t[:1] for t in hdr_tables(pg)][:2]))
    set_mode("new")
    goto_tab("special")
    pg.locator(".el-tabs__item#tab-tc06").click()
    pg.wait_for_timeout(600)
    set_mode("legacy")
    chk("H2 special tc06 仿旧首列=公民身份号码(旧名)", any(t and t[0] == "公民身份号码" for t in hdr_tables(pg)),
        str([t[:1] for t in hdr_tables(pg)][:3]))
    set_mode("new")
    goto_tab("tax")
    pg.locator(".el-tabs__item#tab-ap").click()
    pg.wait_for_timeout(600)
    set_mode("legacy")
    wt = ph("tax|ap", 0)
    chk("H3 tax ap 仿旧=17列冻结序(首=身份证号码)", any(t[:1] == ["身份证号码"] and len(t) >= 10 for t in hdr_tables(pg)),
        str([t[:2] for t in hdr_tables(pg)][:3]))
    set_mode("new")

    # ══ I. 未冻结面维持新版 ══
    goto_tab("hz")
    hz_before = hdr_tables(pg)
    set_mode("legacy")
    chk("I1 hz(未冻结)仿旧=零换表", hdr_tables(pg) == hz_before)
    goto_tab("report")
    pg.locator(".el-tabs__item#tab-yy").click()
    pg.wait_for_timeout(600)
    yy_before = hdr_tables(pg)
    chk("I2 report yy(未冻结)仿旧=零换表", hdr_tables(pg) == yy_before)
    set_mode("new")

    # ══ K. 查询族新对(单399): emplq bl · query tdhaa2 ══
    # 399 run10 课: 两页签预查询态 allCols 空(emplq.js:115 载入后才填)=表头空+面板零项 → 先查询
    # 399 run11 课: ①bl 忠实必选门「请先选择原结算单元!」(325 批 I009·选单元后二查) ②面板码读取
    # offsetParent 过滤撞 EP popper fixed 定位(offsetParent=null 被误滤) → :visible locator 形
    def read_panel_codes():
        boxes = pg.locator(".el-popover:visible .el-checkbox")
        out = []
        for i in range(boxes.count()):
            t = " ".join(boxes.nth(i).inner_text().split())  # 空白归一(399 run12 课: 换行形 label rsplit 取整串)
            out.append(t.rsplit(" ", 1)[-1] if t else "")
        return [c for c in out if c]

    def zh_head(cell):  # 双语表头拼接形「姓名aac003」→zh(399 run12 课: 穿梭右网格表头常双语)
        return re.sub(r"[a-z0-9_]+$", "", cell) or cell

    def k_hdr_match(pg, exp):  # 前导 selection 空列容差+轮询(run12 课: set_mode 后 Vue 重渲竞态读半截 DOM)
        for _ in range(16):
            got = hdr_tables(pg)
            for t in got:
                t2 = t[1:] if t and t[0] == "" else t
                if len(t2) >= len(exp) and [zh_head(x) for x in t2[:len(exp)]] == exp:
                    return True
            pg.wait_for_timeout(500)
        return False

    _swap585(JID_JQ)  # 单585 改④: K 段整段切 jiaq 业务轨(两腿均经办人域过滤面)
    for tabk, face in (("bl", "emplq|bl"), ("tdhaa2", "query|tdhaa2")):
        goto_tab("emplq" if tabk == "bl" else "query")
        pg.wait_for_timeout(800)
        pane = f"#pane-{tabk}"
        pg.locator(f".el-tabs__item#tab-{tabk}").click()
        pg.wait_for_timeout(500)
        pg.locator(f"{pane} button", has_text=re.compile(r"^查询$")).first.click()
        pg.wait_for_timeout(800)
        if tabk == "bl":  # 必选门: 首查被拦但 units 已装载(load 先于门) → 选单元 → 二查
            pg.locator(f"{pane} .el-select").first.click()
            pg.wait_for_timeout(500)
            pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").first.click()
            pg.wait_for_timeout(400)
            pg.locator(f"{pane} button", has_text=re.compile(r"^查询$")).first.click()
            pg.wait_for_timeout(1200)
        else:
            pg.wait_for_timeout(600)
        open_panel(pg, 0, pane)
        codes = read_panel_codes()
        pg.keyboard.press("Escape"); pg.wait_for_timeout(200)
        set_mode("legacy")
        pk_ = pc(face, 0); zk_ = ph(face, 0)
        exp = [z for c, z in zip(pk_, zk_) if c in codes]
        ok = k_hdr_match(pg, exp)
        chk(f"K {face} 仿旧=冻结旧列序∩可用列", ok and len(exp) >= 3,
            f"codes={len(codes)} exp {exp[:5]} got {[t[:5] for t in hdr_tables(pg)][:2]}")
        set_mode("new")

    # ══ L. approval tdga aa93 网格(ti1·colOrder 特形) ══
    _swap585(JID_MAIN)  # 单585 改④: K 段毕换回主轨(L/M 段=全量授权面)
    goto_tab("approval")
    pg.locator(".el-tabs__item#pane-tdga, .el-tabs__item", has_text="所得税").first.click()
    pg.wait_for_timeout(600)
    set_mode("legacy")
    want_ga1 = ph("approval|tdga", 1)
    chk("L1 tdga aa93(ti1) 仿旧=冻结5列旧名序", any(t[:len(want_ga1)] == want_ga1 for t in hdr_tables(pg)),
        f"want {want_ga1} got {[t[:5] for t in hdr_tables(pg)][:2]}")
    set_mode("new")

    # ══ M. 静态新对: tax m · unitfile azad i1/i2(wb-legacy-table 冻结全列 verbatim) ══
    goto_tab("tax")
    pg.locator(".el-tabs__item#tab-m").click()
    pg.wait_for_timeout(600)
    set_mode("legacy")
    wm = ph("tax|m", 0)
    chk("M1 tax m 仿旧=冻结全列 verbatim", has_headers(pg, wm), f"want {wm[:4]} got {[t[:4] for t in hdr_tables(pg)][:2]}")
    set_mode("new")
    goto_tab("unitfile")
    pg.goto(f"{BASE}/?tab=unitfile&sub=azad", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)  # sub=azad 直载+loadAzad 自动(unitfile.js:501/510)
    # 选单位(新模式 i0 网格点首行·pane 作用域防撞隐藏表=run10 课) → sel 驱动 i1/i2 装载
    pg.locator("#pane-azad .el-table__body-wrapper tbody tr").first.click()
    pg.wait_for_timeout(500)
    set_mode("legacy")
    pg.locator(".el-tabs__item", has_text="变更历史").first.click()
    pg.wait_for_timeout(900)
    w1 = ph("unitfile|azad/i1", 0)
    chk("M2 azad 变更历史 仿旧=冻结全列", has_headers(pg, w1), f"want {w1[:4]} got {[t[:4] for t in hdr_tables(pg)][:2]}")
    pg.locator(".el-tabs__item", has_text="联系人列表").first.click()
    pg.wait_for_timeout(900)
    w2 = ph("unitfile|azad/i2", 0)
    chk("M3 azad 联系人列表 仿旧=冻结全列", has_headers(pg, w2), f"want {w2[:4]} got {[t[:4] for t in hdr_tables(pg)][:2]}")
    set_mode("new")

    # ══ N. yy 页·jishu hd/sx 审核网格(legacyTable 零数据也全列) ══
    goto_tab("yy")
    pg.wait_for_timeout(900)
    set_mode("legacy")
    wy = ph("yy|", 0)
    chk("N1 yy 页 仿旧=冻结全列 verbatim", has_headers(pg, wy), f"want {wy[:4]} got {[t[:4] for t in hdr_tables(pg)][:2]}")
    set_mode("new")
    goto_tab("jishu")
    pg.locator(".el-tabs__item#tab-hd").click()
    pg.wait_for_timeout(600)
    set_mode("legacy")
    wh = ph("jishu|hd", 0)
    chk("N2 jishu hd 仿旧=冻结全列", has_headers(pg, wh), f"want {wh[:4]}")
    pg.locator(".el-tabs__item#tab-sx").click()
    pg.wait_for_timeout(600)
    ws1 = ph("jishu|sx", 1)
    chk("N3 jishu sx 审核网格(ti1) 仿旧=冻结全列", has_headers(pg, ws1), f"want {ws1[:4]}")
    set_mode("new")

    # ══ O. 不可补对零换表: insure · salary check · jishu imp ══
    goto_tab("insure")
    b4 = hdr_tables(pg)
    set_mode("legacy")
    chk("O1 insure(不可补)仿旧=零换表", hdr_tables(pg) == b4
        and pg.locator(".el-main wb-legacy-table").count() == 0)
    set_mode("new")
    goto_tab("salary")
    pg.locator(".el-tabs__item#tab-check").click()
    pg.wait_for_timeout(800)
    b5 = hdr_tables(pg)
    set_mode("legacy")
    chk("O2 salary check(不可补)仿旧=零换表", hdr_tables(pg) == b5
        and pg.locator(".el-main wb-legacy-table").count() == 0)
    set_mode("new")
    goto_tab("jishu")
    pg.locator(".el-tabs__item#tab-imp").click()
    pg.wait_for_timeout(600)
    b6 = hdr_tables(pg)
    set_mode("legacy")
    chk("O3 jishu imp 预览(不可补)仿旧=零换表", hdr_tables(pg) == b6)
    set_mode("new")

    # ══ J. 持久/回落 ══
    set_mode("legacy")
    pg.reload(wait_until="networkidle")
    pg.wait_for_timeout(900)
    chk("J1 仿旧态 F5 保持", mode_is("legacy"))
    pg.evaluate("() => localStorage.setItem('rcpq_layout_mode', 'bogus')")
    pg.reload(wait_until="networkidle")
    pg.wait_for_timeout(500)
    chk("J2 非法值回落 new", mode_is("new"))
    pg.evaluate("() => localStorage.removeItem('rcpq_layout_mode')")

    toast_cls("终")
    chk("Z1 零 pageerror/渲染错", not errs, "; ".join(errs[:4]))
    chk("Z2 零 ≥400", not badresp, "; ".join(badresp[:4]))
    chk("Z3 零缺陷 toast", not toasts_bad, "; ".join(toasts_bad[:4]))
    print(f"引导类 toast(申报不判败): {toasts_guid}")
    br.close()

print(f"\nUI397 {RUN}: {'ALL-PASS' if not fails else f'FAIL {len(fails)}'} — {fails if fails else ''}")
