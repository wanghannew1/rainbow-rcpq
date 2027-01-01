"""ui433w1 — 单433 子波1·A 级 5 叶查询族复活实弹探针(azbc/tdha/tdhbb/tdhee/tdir·20261216-438)
════════════════════════════════════════════════════════════════════════
断言腿(逐叶):
  A. 仿旧菜单五叶复活态: 可见+非置灰+零「尚未迁移」tip(gen391 REVIVE_OVR: state disabled→tab)
  B. tdha 单位派遣协议查询(query 宿主): 叶点击落 URL+数据面 rows>0(jiaq 非 leader aaz011='jiaq'
     46 行·__fx 通道断言)+详细键门「请选择一条单位派遣协议信息！」verbatim(tdha_cont.js:39-41)
     +选行→详细弹窗 4 FieldSet(基本信息/协议信息/社保信息/终止解除信息·旧 jsp title)+关闭
  C. tdhbb 到账信息查询: rows>0(tb97 dstatus='1' 33575·无 leader 门=旧同款)+URL sort=atb970
     order=asc 通道断言(旧 setOrder("atb970 asc") cont.js:15·323 课 pg.on 捕 GET)
  D. tdhee 三页签(V_TB9A/V_TB9A_GR/V_TB9A_YCX 拆三=tdhaa 先例形): 三 URL __fx zzz011(非 leader
     固定过滤旧 :28-32/:47-51/:66-70)+三数据面 rows>0(jiaq: 2338/253/3)+tdhee3 无 dstatus 预填
     (旧 init 复制残留 cont.js:24 如实照搬=GET 无 dstatus 参)
  E. tdir 工亡信息查询(matters 宿主): pane-tdir+rows=1(TC03 数据面恰 1 行·王东)+store=tc03Store_grid
     显式 pin 通道断言+12 列表头在册
  F. azbc 个人信息查询(unitfile 宿主): pane-azbc+空条件门「至少选择一个查询条件！」(azbc_cont.js:215
     showMsg verbatim)+高级查询键收展(旧 doAdvanced hideTableRows([3,4,5]) init 收起同态)+姓名
     like 查询 rows>=1(朱翔)+tab2 变更记录空选门「请先选择一条基本信息！」(cont.js:89 verbatim
     +before-leave 强回 tab1·门测先行=run1 课: 链接点击即选中·门测须在前)+首列 aac002 链接→详细
     弹窗 5 FieldSet(基本信息/学历信息/职业资格信息/用工信息/经办信息·旧 azbc_dialog.jsp
     :26/:236/:278/:328/:412 verbatim·显式传行=旧 showDetail(num) 同义)+选行→tab2 ac06 数据面
     rows>=1(aac001=45076 恰 3 行)+信封打印 disabled(LODOP 缺位 azad 先例形)+tip 在册
  G. 深链接: ?tab=unitfile&sub=azbc 直落 pane(不自动查询=门拦空查询旧同态)+tdhee2/tdhee3 深链
  H. 收口: 全程零 POST(纯读形)/零 pageerror/零 API≥400
纯读形: 零 SQL/零夹具/零写腿(319 课 S0 合法形制·清场面=零)。
旧锚(铁律 10 回源实文): tdha_cont.js :13-17(isLeader aaz011)/:39-41(详细门)·tdhbb_cont.js :15(setOrder)
·tdhee_cont.js :28-32/:47-51/:66-70(leader 三门)/:24(dstatus 残留)·azbc_cont.js :83-:105(tabButtonEvent)
/:136-:141(doAdvanced)/:193-:226(doQuery)/:215(空条件门)/:250(showDetail)/:280-:305(doPrint)·
azbc_cont.jsp :171/:237(tab 标题)·azbc_dialog.jsp 五 FieldSet·tdir_cont.jsp :121-:136(12 列)。
跑法: cd /home/ubuntu/github/rainbow-rcpq && timeout 600 python3 -u scripts/ddcp433/ui433w1.py [BASE] [RUN] [PGMODE] 2>&1 | tee work/ddcp433/ui433w1_<local|70>_runN.log
  BASE 默认 http://localhost:8080 ; .70 实弹: http://172.16.0.70:18080 (PGMODE 占位·本探针零 SQL)"""
import json, re, sys, time, urllib.parse
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
MAP = json.load(open("/home/ubuntu/github/rainbowpq/work/ddcp388_dir/legacy_menu_map_391_v2.json", encoding="utf-8"))["leaves"]
NUL, OK = [], 0
iurls, posts, errs, badresp = [], [], [], []

def uurl(u):
    return urllib.parse.unquote(u)

def chk(name, ok, extra=""):
    global OK
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f" :: {extra}"))
    if ok:
        OK += 1
    else:
        NUL.append(name)

def poll(pg, fn, tmo=15000):
    end = time.time() + tmo / 1000
    while time.time() < end:
        try:
            if fn():
                return True
        except Exception:
            pass
        pg.wait_for_timeout(300)
    return False

def rows_in(scope):
    return scope.locator(".el-table").first.locator("tbody tr").count()

def pane_of(pg, pid):
    return pg.locator(f"#pane-{pid}")

def last_get(iurls, frag):
    hits = [u for u in iurls if frag in u]
    return hits[-1] if hits else ""

def toast(pg):
    return " ".join(pg.locator(".el-message").all_inner_texts()).strip()

PANE_JS = """() => {
    const els = [...document.querySelectorAll('.el-tabs__content .el-tab-pane')];
    const el = els.find(e => e.offsetParent !== null && e.offsetHeight > 0);
    return el ? el.id : ''; }"""

with sync_playwright() as pw:
    br = pw.chromium.launch()
    pg = br.new_context(viewport={"width": 1600, "height": 1100}).new_page()
    pg.add_init_script("window.localStorage.setItem('rcpq_menu_mode','legacy');")
    __import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单591: 登录腿补齐+改造(589 试装定谳匿名复合锚不可单腿服务→期望动态化+套内换装·ui413_azaa 585 形·凭据 env RCPQ575_PW fail-fast 零落盘)
    bauth.bpage(pg, BASE)  # 单591: 登录腿(context 注 cookie·择轨=jiaq 业务轨——五叶宿主 tab∈jiaq 页组+D3/D5 经办域数据锚=非 leader 固定过滤 jiaq 面存活·zhanghsh 轨 589 试装六 FAIL 证不可服务)
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:160]))
    pg.on("console", lambda m: errs.append("console: " + m.text[:160])
          if re.search(r"not defined|Cannot read|is not a function|(undefined|null)[^.]*properties", m.text) else None)
    pg.on("response", lambda r: badresp.append(f"{r.status} {uurl(r.url)[-90:]}")
          if r.status >= 400 and "/interaction/" in uurl(r.url) else None)
    pg.on("response", lambda r: iurls.append(uurl(r.url))
          if r.request.method == "GET" and "/interaction/" in uurl(r.url) else None)
    pg.on("request", lambda r: posts.append(uurl(r.url)[-70:])
          if r.method == "POST" and ("/proc/" in r.url or "/interaction/" in r.url) else None)

    # 单591 期望动态化(585 形·ui413_azaa/ui391 FM 同构): 登录账号页组实取(/auth/me·context
    #   cookie 随行)——FM=页组过滤后叶列(DOM 序=FM 过滤序·index.html legacyTreeF 同语义),
    #   五叶位置锚改枚举 FM(匿名全树 MAP 位置锚在登录树收缩下 nth 越界=589 试装 jiaq 轨 rc=1 病灶)。
    #   五叶复活落点宿主 unitfile/query/matters ∈ jiaq 页组(双端 /auth/me 实拍)→FM 中恒保留。
    _me = pg.context.request.get(BASE.rstrip("/") + "/auth/me").json()
    PAGES591 = set(_me.get("pages") or [])
    FM = [x for x in MAP if not x.get("target") or (x["target"].get("tab") in PAGES591)]

    def leaf(code):
        i = next(i for i, x in enumerate(FM) if x["code"] == code)
        return pg.locator(".el-aside .el-menu-item").nth(i)

    def click_leaf(code, expect_url, tag):
        lf = leaf(code)
        title = next(x["title"] for x in FM if x["code"] == code)
        if lf.locator("span").first.inner_text().split("(")[0].strip() != title:
            chk(f"{tag} 叶位置锚(title={title})", False, f"got={lf.locator('span').first.inner_text()!r}")
            return False
        lf.locator("span").first.click()
        pg.wait_for_timeout(1500)
        chk(f"{tag} 叶点击落点 URL={expect_url}", expect_url in pg.url, f"url={pg.url[-80:]}")
        return True

    # ═══ A. 仿旧菜单五叶复活态 ═══
    pg.goto(BASE + "/", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1200)
    for code in ("azbc", "tdha", "tdhbb", "tdhee", "tdir"):
        lf = leaf(code)
        vis = lf.is_visible() and not lf.evaluate("el => el.classList.contains('is-disabled')")
        tip = lf.locator("span").first.get_attribute("title") or ""
        chk(f"A.{code} 叶可见+非置灰+零未迁移tip", vis and "尚未迁移" not in tip,
            f"vis={vis} tip={tip!r}")

    # ═══ B. tdha 单位派遣协议查询(query 宿主) ═══
    if click_leaf("tdha", "tab=query&sub=tdha", "B0"):
        pg.wait_for_timeout(1500)
        pn = pane_of(pg, "tdha")
        n = rows_in(pn)
        chk("B1 tdha 数据面 rows>0(jiaq aaz011 过滤 46 行面)", poll(pg, lambda: rows_in(pn) > 0), f"rows={rows_in(pn)}")
        gu = last_get(iurls, "REQ-tdha_cont-tb90Store-Q")
        chk("B2 tdha GET 通道 __fx aaz011(非 leader 固定过滤·旧 :13-17)",
            "__fx" in gu and "aaz011" in gu, f"u={gu[-140:] if gu else ''}")
        chk("B2+ tdha GET store=v_dw_tb90Store_1 显式 pin", "v_dw_tb90Store_1" in gu,
            f"u={gu[-140:] if gu else ''}")
        # 详细键门: 未选行点详细→门文案 verbatim
        det = pn.locator("button", has_text="详细").first
        det.click()
        pg.wait_for_timeout(600)
        chk("B3 tdha 未选门「请选择一条单位派遣协议信息！」", "请选择一条单位派遣协议信息" in toast(pg),
            f"toast={toast(pg)!r}")
        # 选行→详细弹窗
        pn.locator(".el-table__row").first.click()
        pg.wait_for_timeout(400)
        det.click()
        ok = poll(pg, lambda: pg.locator(".el-dialog:visible", has_text="单位派遣协议详细").count() >= 1)
        dlg = pg.locator(".el-dialog:visible", has_text="单位派遣协议详细")
        titles = " ".join(dlg.locator(".el-descriptions__title").all_inner_texts()) if ok else ""
        chk("B4 tdha 详细弹窗开+四 FieldSet(基本信息/协议信息/社保信息/终止解除信息)",
            ok and all(t in titles for t in ("基本信息", "协议信息", "社保信息", "终止解除信息")),
            f"ok={ok} titles={titles!r}")
        first_lab = dlg.locator(".el-descriptions__label").first.inner_text() if ok else ""
        chk("B5 tdha 弹窗域 label=单位名称(基本信息组首·旧 jsp desc)", first_lab == "单位名称",
            f"label={first_lab!r}")
        dlg.locator("button", has_text="关闭").first.click()
        pg.wait_for_timeout(400)
        chk("B6 tdha 弹窗关闭", pg.locator(".el-dialog:visible", has_text="单位派遣协议详细").count() == 0)

    # ═══ C. tdhbb 到账信息查询 ═══
    if click_leaf("tdhbb", "tab=query&sub=tdhbb", "C0"):
        pg.wait_for_timeout(1500)
        pn = pane_of(pg, "tdhbb")
        chk("C1 tdhbb 数据面 rows>0(tb97 dstatus='1')", poll(pg, lambda: rows_in(pn) > 0), f"rows={rows_in(pn)}")
        gu = last_get(iurls, "REQ-c7c3de42")
        chk("C2 tdhbb GET sort=atb970&order=asc(旧 setOrder cont.js:15)",
            "sort=atb970" in gu and "order=asc" in gu, f"u={gu[-160:] if gu else ''}")
        chk("C3 tdhbb GET dstatus=1 预填(旧 init cont.js:7-10)", "dstatus=1" in gu,
            f"u={gu[-160:] if gu else ''}")

    # ═══ D. tdhee 三页签(拆三承载) ═══
    if click_leaf("tdhee", "tab=query&sub=tdhee", "D0"):
        pg.wait_for_timeout(1500)
        pn = pane_of(pg, "tdhee")
        chk("D1 tdhee 数据面 rows>0(v_tb9a jiaq 2338)", poll(pg, lambda: rows_in(pn) > 0), f"rows={rows_in(pn)}")
        gu = last_get(iurls, "REQ-f5aa55e9")
        chk("D2 tdhee GET __fx zzz011+store=v_tb9aStore_1",
            "__fx" in gu and "zzz011" in gu and "v_tb9aStore_1" in gu, f"u={gu[-150:] if gu else ''}")
    pg.goto(f"{BASE}/?tab=query&sub=tdhee2", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)
    pn = pane_of(pg, "tdhee2")
    chk("D3 tdhee2 深链 rows>0(v_tb9a_gr jiaq 253)", poll(pg, lambda: rows_in(pn) > 0), f"rows={rows_in(pn)}")
    gu = last_get(iurls, "REQ-cbf25929")
    chk("D4 tdhee2 GET __fx zzz011+store=v_tb9a_grStore_1",
        "__fx" in gu and "zzz011" in gu and "v_tb9a_grStore_1" in gu, f"u={gu[-150:] if gu else ''}")
    pg.goto(f"{BASE}/?tab=query&sub=tdhee3", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)
    pn = pane_of(pg, "tdhee3")
    chk("D5 tdhee3 深链 rows>0(v_tb9a_ycx jiaq 3)", poll(pg, lambda: rows_in(pn) > 0), f"rows={rows_in(pn)}")
    gu = last_get(iurls, "REQ-0d2efdc5")
    chk("D6 tdhee3 GET __fx zzz011+store=v_tb9a_ycxStore_1",
        "__fx" in gu and "zzz011" in gu and "v_tb9a_ycxStore_1" in gu, f"u={gu[-150:] if gu else ''}")
    qs = urllib.parse.parse_qs(urllib.parse.urlparse(gu).query) if gu else {}
    chk("D7 tdhee3 无 dstatus 预填(旧 init 复制残留 cont.js:24 如实照搬)", "dstatus" not in qs,
        f"qs_keys={sorted(qs.keys())[:12]}")

    # ═══ E. tdir 工亡信息查询(matters 宿主) ═══
    if click_leaf("tdir", "tab=matters&sub=tdir", "E0"):
        pg.wait_for_timeout(1500)
        chk("E1 tdir 活动 pane=pane-tdir", pg.evaluate(PANE_JS) == "pane-tdir",
            f"pane={pg.evaluate(PANE_JS)}")
        pn = pane_of(pg, "tdir")
        chk("E2 tdir 数据面 rows=1(TC03 数据面恰 1 行)", poll(pg, lambda: rows_in(pn) == 1), f"rows={rows_in(pn)}")
        gu = last_get(iurls, "REQ-tdir_cont-tc03Store-Q")
        chk("E3 tdir GET store=tc03Store_grid 显式 pin", "store=tc03Store_grid" in gu,
            f"u={gu[-150:] if gu else ''}")
        hdr = " ".join(pn.locator(".el-table__header-wrapper th").all_inner_texts()) if rows_in(pn) else ""
        chk("E4 tdir 12 列表头锚(身份证/姓名/单位名称/工亡日期族)",
            all(t in hdr for t in ("公民身份号码", "姓名", "单位名称")), f"hdr={hdr[:120]!r}")
        body = pn.locator(".el-table__row").first.inner_text() if rows_in(pn) else ""
        chk("E5 tdir 行值=王东(TC03 唯一行 aac003)", "王东" in body, f"row={body[:80]!r}")

    # ═══ F. azbc 个人信息查询(unitfile 宿主) ═══
    if click_leaf("azbc", "tab=unitfile&sub=azbc", "F0"):
        pg.wait_for_timeout(1200)
        chk("F1 azbc 活动 pane=pane-azbc", pg.evaluate(PANE_JS) == "pane-azbc",
            f"pane={pg.evaluate(PANE_JS)}")
        pn = pane_of(pg, "azbc")
        pn.locator("button", has_text="查询").first.click()
        pg.wait_for_timeout(600)
        chk("F2 azbc 空条件门「至少选择一个查询条件！」(旧 :215 verbatim)", "至少选择一个查询条件" in toast(pg),
            f"toast={toast(pg)!r}")
        chk("F3 azbc 高级行默认收起(旧 doAdvanced init 自调用同态)",
            pn.locator(".el-form-item", has_text="出生日期").count() == 0)
        pn.locator("button", has_text="高级查询").first.click()
        pg.wait_for_timeout(400)
        chk("F4 azbc 高级查询键展开区间行(出生日期/经办日期)",
            pn.locator(".el-form-item", has_text="出生日期").count() >= 1
            and pn.locator(".el-form-item", has_text="经办日期").count() >= 1)
        pn.locator("button", has_text="收起高级").first.click()
        pg.wait_for_timeout(300)
        # 姓名 like 查询→朱翔 1 行
        it = pn.locator(".el-form-item", has_text="姓名").first
        it.locator("input").first.fill("朱翔")
        pn.locator("button", has_text="查询").first.click()
        chk("F5 azbc 姓名 like 查询 rows>=1(朱翔)", poll(pg, lambda: rows_in(pn) >= 1), f"rows={rows_in(pn)}")
        gu = last_get(iurls, "REQ-azbc_cont-ac01Store-Query")
        chk("F6 azbc GET store=ac01Store_QueryList+aac003__like",
            "ac01Store_QueryList" in gu and "aac003__like" in gu, f"u={gu[-150:] if gu else ''}")
        # 信封打印 disabled+tip
        prt = pn.locator("button", has_text="信封打印").first
        chk("F7 azbc 信封打印 disabled(LODOP 缺位·azad 先例形)", prt.count() >= 1 and prt.is_disabled(),
            f"count={prt.count()}")
        prt.hover()
        pg.wait_for_timeout(700)
        tipz = " ".join(pg.locator(".el-popper:visible").all_inner_texts())
        chk("F8 azbc 信封打印 tip 注记在册(LODOP/挂账)", "LODOP" in tipz or "挂账" in tipz, f"tip={tipz[:120]!r}")
        pg.mouse.move(10, 400)
        pg.wait_for_timeout(300)
        # tab2 变更记录: 空选门+before-leave 强回 tab1(此时零选行=sel null·run1 课: 门测先行)
        pn.locator(".el-tabs__item", has_text="变更记录").first.click()
        pg.wait_for_timeout(600)
        chk("F9 azbc tab2 空选门「请先选择一条基本信息！」(旧 :89 verbatim)", "请先选择一条基本信息" in toast(pg),
            f"toast={toast(pg)!r}")
        chk("F10 azbc 门后强回 tab1(before-leave return false)",
            pn.locator(".el-tabs__item", has_text="结果列表").first.evaluate("el => el.classList.contains('is-active')"))
        # 首列 aac002 链接→详细弹窗 5 FieldSet(显式传行=旧 showDetail(num) 同义·run1 课)
        lnk = pn.locator(".el-table__row").first.locator("span", has_text="220105199306071215")
        if lnk.count() == 0:
            lnk = pn.locator(".el-table__row").first.locator("td").first.locator("span")
        lnk.first.click()
        ok = poll(pg, lambda: pg.locator(".el-dialog:visible", has_text="个人基本信息查询--详细").count() >= 1)
        dlg = pg.locator(".el-dialog:visible", has_text="个人基本信息查询--详细")
        titles = " ".join(dlg.locator(".el-descriptions__title").all_inner_texts()) if ok else ""
        chk("F11 azbc 详细弹窗开+五 FieldSet(基本信息/学历/职业资格/用工/经办)",
            ok and all(t in titles for t in ("基本信息", "学历信息", "职业资格信息", "用工信息", "经办信息")),
            f"ok={ok} titles={titles!r}")
        chk("F12 azbc 弹窗值面=朱翔行带出(姓名 label 后值)", ok and "朱翔" in dlg.inner_text(),
            f"ok={ok}")
        if ok:
            dlg.locator("button", has_text="关闭").first.click()
            pg.wait_for_timeout(400)
        # 选行→tab2 ac06 数据面(改锚=run70-18 课: 朱翔 ac06 行系本地前波探针残留·.70 同步谱系
        # 零行=405 夹具自足课正中——改交集锚姜海艳 aac001=43302: 两端 ac01 同名在册+ac06 各恰 1 行,
        # 零 SQL 双端同断言)
        it2 = pn.locator(".el-form-item", has_text="姓名").first
        it2.locator("input").first.fill("姜海艳")
        pn.locator("button", has_text="查询").first.click()
        poll(pg, lambda: rows_in(pn) >= 1)
        pn.locator(".el-table__row").first.click()
        pg.wait_for_timeout(400)
        pn.locator(".el-tabs__item", has_text="变更记录").first.click()
        chk("F13 azbc tab2 ac06 数据面 rows==1(交集锚姜海艳 aac001=43302 两端 ac06 各恰 1 行)",
            poll(pg, lambda: pn.locator(".el-table").nth(1).locator("tbody tr").count() == 1),
            f"rows={pn.locator('.el-table').nth(1).locator('tbody tr').count()}")
        gu = last_get(iurls, "REQ-azbc_cont-ac01Store-Query")
        chk("F14 azbc tab2 GET store=ac06Store(同码 REQ 多 store 甄别)", "store=ac06Store&" in gu or gu.endswith("store=ac06Store") or "store=ac06Store" in gu,
            f"u={gu[-150:] if gu else ''}")

    # ═══ G. 深链接直落(azbc 不自动查询=门拦旧同态) ═══
    pg.goto(f"{BASE}/?tab=unitfile&sub=azbc", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)
    chk("G1 深链 ?tab=unitfile&sub=azbc 直落 pane-azbc", pg.evaluate(PANE_JS) == "pane-azbc",
        f"pane={pg.evaluate(PANE_JS)}")
    az_gets = [u for u in iurls if "REQ-azbc_cont-ac01Store-Query" in u]
    pg.wait_for_timeout(600)
    chk("G2 azbc 深链零自动查询(网格空=查询门拦旧同态)", len([u for u in iurls if "REQ-azbc_cont-ac01Store-Query" in u]) == len(az_gets),
        f"Δ={len([u for u in iurls if 'REQ-azbc_cont-ac01Store-Query' in u]) - len(az_gets)}")

    # ═══ H. 收口 ═══
    chk("H1 全程零 POST(纯读形)", not posts, f"posts={posts[:4]}")
    chk("H2 全程零 pageerror/console 崩词", not errs, "; ".join(errs[:3]))
    chk("H3 全程零 API ≥400", not badresp, "; ".join(badresp[:3]))

    pg.close(); br.close()

print(f"═══ ui433w1 结果: PASS {OK} / FAIL {len(NUL)} (共 {OK + len(NUL)}) ═══")
print("RESULT:", "ALL-PASS" if not NUL else f"FAIL x{len(NUL)}: {NUL[:8]}")
sys.exit(0 if not NUL else 1)
