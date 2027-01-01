#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui388_menu.py — 单388 菜单重组+页面拆分+裸码普查 UI 级实弹(playwright·本地 18080 新 jar(单570 恒行随动勘形)).

断言面:
  A. 侧栏菜单快照: 组标题+菜单项全序(单585 起=页组过滤动态期望·/auth/me 实拍页组+
     index.html MENU 结构镜像; 守卫关匿名基线 GROUPS/ITEMS 常量留档作参照)
  B. 26 页逐页挂载: ?tab=<key> 直达, 零 pageerror 零 Vue 未定义属性警告 零 API ≥400
  C. 8 个重组页(approval/unitagr/unitfile/query/matters/emplq/fees/finq)全部页签逐一真点击:
     页签面渲染+零渲染错误; 网格行数如实申报(信息项不硬断, 数据面以零失败请求为准)
  D. azaa 页签复活在册(unitfile: tab count=1 + #pane-azaa=1·单413 2026-12-16 复活
     ·388 用户直令(2026-12-14 隐藏)被用户 2026-12-15「ok」直令取代·回执 432)
  E. 深链接: approval/tdga · unitagr/tdab · unitfile/azad · matters/na(naTj POST) ·
     finq/lv · emplq/bl · fees/df — 激活页签正确
  F. 零裸码: 8 重组页+audit/calc 各页签可见网格表头 cell 文本无一命中 ^[a-z][a-z0-9_]*$
     (普查批内已验证全部列码 zh 全翻译·field-zh.js 2052 项)
  G. 缺陷 toast 零容忍+unhandledrejection 转发+主档面 rows>0(单389: run7 盲区防复发)
  E2. 单389 补漏单: 旧地址 7 型 ?tab=approval&sub=az*/tda* remap 地址栏同步+非空白;
      全拆页无效 sub 落默认首签; ?tab=unitfile&sub=azaa 门关态落 azab(指导方指名)
"""
import re, sys
from playwright.sync_api import sync_playwright

BASE = "http://localhost:18080"   # 单570 责令恒行随动勘形: 本地罐=18080 双旗(2026-12-25 起)·8080 旧形废
# 单575 勘形: argv[1] 可选 BASE 覆盖(缺省 18080 行为不变)——守卫开实例下本探针会被 302 登录页
# 假红(电池575 本地分支传 18081 守卫关实例; 无参沿用=既有电池 437 形不变)
if len(sys.argv) > 1 and sys.argv[1].startswith("http"): BASE = sys.argv[1]
fails, errs, badresp = [], [], []
bare_hdr, bare_hdr_b = [], []  # F 全覆镜: C 段(8 重组页全页签)+B 段(26 页默认页签)
# G 面(单389 课·run7 盲区防复发): load 失败被页内 try/catch 转 ElMessage.error toast、
# 甩出 async 未捕获 reject——两者都不过 pageerror。run7 unitagr 三页签 rows=0 照 ALL-PASS
# 实锚。故: ①unhandledrejection 显式转发 console(命中下方 not defined 过滤) ②全程错误
# toast 零容忍快照 ③主档面 rows>0 正面断言(数据面不再只申报不断言)。
toasts_all = []      # 缺陷类 toast(run8 课: 请先选择原结算单元!/请校验必录项!=合法引导面, 须分类)
toasts_guid = []     # 「请」字头引导 toast=如实记录不判 FAIL
# 旧库数据字典实文锚(2026-12-14 user_col_comments 实查): AB07.AAB076 comments='qq'
# ——azba 员工档案 QQ 列显示名=旧同款非裸码(run6 F 假阳性勘正)
QQ_WHITELIST = {"qq"}
def bare_in(cells):
    return [h.strip() for h in cells
            if re.fullmatch(r"[a-z][a-z0-9_]*", h.strip()) and h.strip() not in QQ_WHITELIST]

GROUPS = ["单位协议管理", "单位与个人档案", "员工管理", "员工异动/补退费管理",
          "派遣费用管理", "资金管理", "参数管理", "统计查询", "事项与提醒"]
ITEMS = ["单位协议申请", "审核台", "单位与个人档案", "新签导入", "合同批量导入",
         "员工查询与调转", "续签 / 终止", "异动申请", "社保 / 医保报盘", "社保报增回盘",
         "参保变更 / 停保", "基数申报(年度)", "月转款对账", "异议处理", "税务回盘 / 报盘",
         "专项登记导入", "工资核对", "费用查询与模板", "经济补偿金清单", "险金测算",
         "到账 / 发票", "发票查询与申请", "工资发放", "参数管理", "统计查询", "事项与提醒"]
PAGES = {  # key: (menu_label, 期望默认页签名 or None)
    "unitagr": ("单位协议申请", "tdaa"), "audit": ("审核台", "tdbd"),
    "unitfile": ("单位与个人档案", "azab"), "hire": ("新签导入", None),
    "imports": ("合同批量导入", None), "emplq": ("员工查询与调转", "bt"),
    "change": ("续签 / 终止", None), "report": ("异动申请", None),
    "social": ("社保 / 医保报盘", None), "hz": ("社保报增回盘", None),
    "insure": ("参保变更 / 停保", None), "jishu": ("基数申报(年度)", None),
    "yue": ("月转款对账", None), "yy": ("异议处理", None),
    "tax": ("税务回盘 / 报盘", None), "special": ("专项登记导入", None),
    "salary": ("工资核对", None), "fees": ("费用查询与模板", "da"),
    "tddy": ("经济补偿金清单", None), "calc": ("险金测算", None),
    "money": ("到账 / 发票", None), "finq": ("发票查询与申请", "lv"),
    "tdla": ("工资发放", None), "approval": ("参数管理", "tdga"),
    "query": ("统计查询", "hb"), "matters": ("事项与提醒", "ip"),
}
REORG = ["approval", "unitagr", "unitfile", "query", "matters", "emplq", "fees", "finq"]
DEEPLINKS = [("approval", "tdga"), ("unitagr", "tdab"), ("unitfile", "azad"),
             ("matters", "na"), ("finq", "lv"), ("emplq", "bl"), ("fees", "df")]

def chk(name, cond, detail=""):
    print(("✅ " if cond else "❌ ") + name + (f"  [{detail}]" if detail and not cond else ""))
    if not cond:
        fails.append(name)

with sync_playwright() as pw:
    br = pw.chromium.launch()
    pg = br.new_page(viewport={"width": 1600, "height": 1000})
    __import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
    bauth.bpage(pg, BASE)  # 单585 改④: 登录腿(context 注 cookie·守卫开罐形)
    # 单585 改④: 菜单期望动态化(r1 电池课)——登录态菜单=页组过滤渲染(menu computed
    # index.html :272-277: 叶按 ps.has(key) 过滤+空组整组摘除)。结构镜像=组→键序(index.html
    # MENU :188-243 实文转写)·标签取 PAGES 表(键序与 ITEMS 逐位对齐)。/auth/me 实拍页组。
    _me = pg.context.request.get(BASE.rstrip("/") + "/auth/me").json()
    PAGES585 = set(_me.get("pages") or [])
    MENU585 = [
        ("单位协议管理", ["unitagr", "audit"]),
        ("单位与个人档案", ["unitfile"]),
        ("员工管理", ["hire", "imports", "emplq", "change"]),
        ("员工异动/补退费管理", ["report", "social", "hz", "insure", "jishu", "yue", "yy", "tax", "special"]),
        ("派遣费用管理", ["salary", "fees", "tddy", "calc"]),
        ("资金管理", ["money", "finq", "tdla"]),
        ("参数管理", ["approval"]),
        ("统计查询", ["query"]),
        ("事项与提醒", ["matters"]),
    ]
    EXP_GROUPS = [g for g, keys in MENU585 if any(k in PAGES585 for k in keys)]
    EXP_ITEMS = [PAGES[k][0] for g, keys in MENU585 for k in keys if k in PAGES585]
    # 套内双会话换装件: bc 网格=经办人域过滤面(jiaq 10 行/zhanghsh 0 行·r1 双拍实锚·单579
    # 落裁语义)——emplq 段切 jiaq 业务轨跑, 跑完换回主轨(=bpage 所注会话)。换装下一 goto 生效。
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
          if r.status >= 400 and any(s in r.url for s in ("/proc/", "/interaction/", "/wb/", "/codes", "/sync/")) else None)

    def errsnap():
        return len(errs), len(badresp)

    def toast_snap(tag):
        ts = pg.locator(".el-message--error").all_inner_texts()
        for t in ts:
            t = t.strip()
            (toasts_guid if t.startswith("请") else toasts_all).append(f"{tag}: {t[:60]}")

    def assert_clean(tag, e0, r0):
        newe = errs[e0:] + badresp[r0:]
        chk(f"{tag} 零渲染错误/零API失败", not newe, "; ".join(newe[:4]))

    # ══ A. 菜单快照 ══
    pg.goto(BASE + "/", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1000)
    gt = pg.locator(".el-menu-item-group__title").all_inner_texts()
    gt = [t.strip() for t in gt if t.strip()]
    chk("A1 菜单组标题全序(页组过滤形·单585)", gt == EXP_GROUPS, f"got={gt} exp={EXP_GROUPS}")
    it = [t.strip() for t in pg.locator(".el-menu-item").all_inner_texts()]
    it = [re.sub(r"\s*\(建设中\)$", "", t) for t in it]
    chk("A2 菜单项全序(页组过滤形·单585)", it == EXP_ITEMS, f"got={it} exp={EXP_ITEMS}")

    # ══ B. 26 页逐页挂载(+默认页签表头裸码并入 F 全覆镜·指导方 2026-12-14 验收总纲②) ══
    for key, (label, dtab) in PAGES.items():
        e0, r0 = errsnap()
        pg.goto(f"{BASE}/?tab={key}", wait_until="domcontentloaded", timeout=30000)
        pg.wait_for_timeout(900)
        mounted = pg.evaluate(f"!!WB.pages['{key}']")
        chk(f"B {key} 挂载+页组件在册", mounted)
        hdr_cells = pg.locator(
            ".el-tab-pane:not([style*='none']) .el-table__header .cell").all_inner_texts()
        b = bare_in(hdr_cells)
        if b:
            bare_hdr_b.append(f"{key}(默认页签): {b[:6]}")
        toast_snap(f"B {key}")
        assert_clean(f"B {key}", e0, r0)

    # ══ C. 8 重组页全页签点击 + D.azaa + F.零裸码 ══
    for key in REORG:
        if key == "emplq":  # 单585 改④: emplq 段切 jiaq 业务轨(bc 网格经办人域数据面)
            _swap585(JID_JQ)
        pg.goto(f"{BASE}/?tab={key}", wait_until="domcontentloaded", timeout=30000)
        pg.wait_for_timeout(1000)
        # 388 run5 课: [role=tab] 全采会撞隐藏页签(嵌套 el-tabs/弹窗遗留=element not
        # visible 点击超时)——只迭代可见页签; 表头采集限可见 pane(EP 面板 v-show 全在 DOM)
        tabs = pg.locator("[role=tab]:visible")
        names = tabs.all_inner_texts()
        for i in range(tabs.count()):
            nm = names[i].strip()
            if not nm:
                continue
            e0, r0 = errsnap()
            tabs.nth(i).click()
            pg.wait_for_timeout(1100)
            # 激活页签存在(EP: aria-selected)
            active = pg.locator("[role=tab][aria-selected=true]").count() >= 1
            rows = pg.locator(
                ".el-tab-pane:not([style*='none']) .el-table__row").count()
            hdr_cells = pg.locator(
                ".el-tab-pane:not([style*='none']) .el-table__header .cell").all_inner_texts()
            b = bare_in(hdr_cells)
            if b:
                bare_hdr.append(f"{key}/{nm}: {b[:6]}")
            print(f"   · {key}/{nm}: rows={rows} headers={len(hdr_cells)} bare={b[:3]}")
            toast_snap(f"C {key}→{nm}")
            assert_clean(f"C {key}→{nm}", e0, r0)
            chk(f"C {key}→{nm} 页签激活", active)
        # G 正面断言: 主档面 rows>0(单位档案 azab/员工信息变更 bc 两库同步面必有真行; run7
        # unitagr rows=0 全灭照 ALL-PASS 之课=数据面不许只申报不断言。run8 勘正: bt=查询先行
        # 面 headers=0=合法形状, 正面锚改 bc)
        for pane in ({"unitfile": ["azab"], "emplq": ["bc"]}.get(key) or []):
            n = pg.locator(f"#pane-{pane} .el-table__row").count()
            chk(f"C+ {key}#{pane} 数据面 rows>0(主档正面断言·单389)", n > 0, f"rows={n}")
        if key == "emplq":  # 单585 改④: 换回主轨(F/E2/E 段沿用主会话页组全量授权面)
            _swap585(JID_MAIN)
        # D. azaa 复活在册(unitfile·单413)
        if key == "unitfile":
            n_tab = pg.get_by_role("tab", name="单位维护").count()
            n_pane = pg.locator("#pane-azaa").count()
            chk("D azaa 页签复活在册(单413)", n_tab == 1 and n_pane == 1,
                f"tab={n_tab} pane={n_pane}(预期 1/1·单413 2026-12-16 复活·388 直令被取代)")

    # ══ F. 零裸码汇总(含 audit/calc 补扫) ══
    for key, sub in [("audit", "tdbd"), ("calc", None)]:
        pg.goto(f"{BASE}/?tab=audit&sub=tdbd" if key == "audit" else f"{BASE}/?tab=calc",
                wait_until="domcontentloaded", timeout=30000)
        pg.wait_for_timeout(1100)
        if key == "audit":
            pg.locator("#pane-tdbd").get_by_role("button", name="查询").first.click()
            pg.wait_for_timeout(1300)
        hdr_cells = pg.locator(
            ".el-tab-pane:not([style*='none']) .el-table__header .cell").all_inner_texts()
        b = bare_in(hdr_cells)
        if b:
            bare_hdr.append(f"{key}: {b[:6]}")
        toast_snap(f"F {key}")
        print(f"   · {key}: headers={len(hdr_cells)} bare={b[:3]}")
    chk("F 网格表头零裸列码(26 页默认页签+8 重组页全页签+audit/calc·中文友好名全覆镜)",
        not bare_hdr and not bare_hdr_b, "; ".join((bare_hdr + bare_hdr_b)[:6]))
    chk("G 全程零缺陷 toast(单389 课: load 失败被 try/catch 转 ElMessage·run7 rows=0 盲区防复发;"
        "引导类「请*」单列如实申报不判 FAIL)",
        not toasts_all, "; ".join(toasts_all[:5]))
    if toasts_guid:
        print(f"   · 引导类 toast(合法·如实申报): {toasts_guid[:6]}")

    # ══ E2. 单389 补漏单: 旧地址 7 型 remap 非空白+全拆页无效 sub 落默认 ══
    PANE_ID_JS = """() => {
        const els = [...document.querySelectorAll('.el-tabs__content .el-tab-pane')];
        const el = els.find(e => e.offsetParent !== null && e.offsetHeight > 0);
        return el ? el.id : ''; }"""  # run10 课: :not([style*=none]) 会命中隐藏祖先内层页签(azad/azba 内层 pane 先于外层 pane-azba=pane-1 假读)——可见性判 offsetParent
    PANE_TXT_JS = """() => {
        const els = [...document.querySelectorAll('.el-tabs__content .el-tab-pane')];
        const el = els.find(e => e.offsetParent !== null && e.offsetHeight > 0);
        return el ? el.textContent.length : 0; }"""
    OLD = [("approval", "azaa", "unitfile", "azaa"),  # 单413 复活: remap 保 sub=azaa 透传→unitfile 门开直落 pane-azaa(原门关落 azab)
           ("approval", "azab", "unitfile", "azab"),
           ("approval", "azad", "unitfile", "azad"),
           ("approval", "azba", "unitfile", "azba"),
           ("approval", "tdaa", "unitagr", "tdaa"),
           ("approval", "tdab", "unitagr", "tdab"),
           ("approval", "tdac", "unitagr", "tdac")]
    for op, osub, npg, npane in OLD:
        e0, r0 = errsnap()
        pg.goto(f"{BASE}/?tab={op}&sub={osub}", wait_until="domcontentloaded", timeout=30000)
        pg.wait_for_timeout(1400)  # location.replace 二跳+数据装载
        url, pid, txt = pg.url, pg.evaluate(PANE_ID_JS), pg.evaluate(PANE_TXT_JS)
        chk(f"E2 旧地址 ?tab={op}&sub={osub}→{npg}#{npane} 地址栏同步+非空白",
            f"tab={npg}" in url and pid == f"pane-{npane}" and txt > 80,
            f"url={url} pane={pid} txtlen={txt}")
        toast_snap(f"E2 {op}&{osub}")
        assert_clean(f"E2 {op}&{osub}", e0, r0)
    # 全拆页无效 sub 直接命中: 落各自默认首签, 不得空白(389 ③)
    for p, dpane in [("approval", "tdga"), ("unitagr", "tdaa"), ("unitfile", "azab"),
                     ("query", "hb"), ("matters", "ip"), ("emplq", "bt"),
                     ("fees", "da"), ("finq", "lv")]:
        pg.goto(f"{BASE}/?tab={p}&sub=__junk389__", wait_until="domcontentloaded", timeout=30000)
        pg.wait_for_timeout(1200)
        pid, txt = pg.evaluate(PANE_ID_JS), pg.evaluate(PANE_TXT_JS)
        chk(f"E2x {p} 无效 sub 落默认#{dpane} 非空白", pid == f"pane-{dpane}" and txt > 40,
            f"pane={pid} txtlen={txt}")
        toast_snap(f"E2x {p}")
    # 指导方指名核实: ?tab=unitfile&sub=azaa 直达(不经 approval remap)=单413 复活后直落 pane-azaa
    pg.goto(f"{BASE}/?tab=unitfile&sub=azaa", wait_until="domcontentloaded", timeout=30000)
    pg.wait_for_timeout(1300)
    pid, txt = pg.evaluate(PANE_ID_JS), pg.evaluate(PANE_TXT_JS)
    chk("E2y ?tab=unitfile&sub=azaa 直达=直落 pane-azaa(单413 复活·原门关落 azab)",
        pid == "pane-azaa" and txt > 80, f"pane={pid} txtlen={txt}")
    toast_snap("E2y unitfile&azaa")

    # ══ E. 深链接 ══
    for p, sub in DEEPLINKS:
        pg.goto(f"{BASE}/?tab={p}&sub={sub}", wait_until="domcontentloaded", timeout=30000)
        pg.wait_for_timeout(1200)
        on = pg.evaluate(f"""() => {{
            const el = document.querySelector('[role=tab][aria-selected=true]');
            return el ? el.textContent.trim() : ''; }}""")
        active_id = pg.evaluate(f"""() => {{
            const el = document.querySelector('.el-tabs__content .el-tab-pane:not([style*="none"])');
            return el ? el.id : ''; }}""")
        ok = (f"pane-{sub}" == active_id) or (sub in (on or ""))
        chk(f"E 深链接 ?tab={p}&sub={sub}", ok, f"activePane={active_id} activeTab={on!r}")

    br.close()

print("RESULT:", "ALL-PASS" if not fails else f"FAIL x{len(fails)}: {fails}")
sys.exit(0 if not fails else 1)
