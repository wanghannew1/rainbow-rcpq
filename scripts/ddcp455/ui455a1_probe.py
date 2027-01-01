#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui455a1_probe.py — 单455 批A1 unitfile 四面缺域补齐 UI 级实弹(playwright·纯读形).

断言面(零 POST 零 SQL 零写夹具=319 S0 合法形制):
  S1 azaa: AZAA_FORM 27 域 label 在页(旧 azaa_cont.jsp :59-:312 域序·aab014=法人身份证号 azaa 版
     +aae005 保留 append)+码表代表 select option 非空实拍+region select 在册+保存键禁灰维持(435)
  S2 azab: AZAB_FORM 26 域 label(aab014=法定代表人身份证号 azab 版·无 aae007)+交叉缺键 2:
     联系人维护(选行 enabled→弹窗「单位联系人」开+ab07Store GET; 未选行 disabled=门前置承载申报)
     +清屏(改值→清空)
  S3 azad: 16 条件域 label(旧 azad_cont.jsp :42-:145 域序)+码表代表 option 实拍+重置键(清条件+
     tab 强回结果列表=doReset :116-126)+查询参数实拍(like 直传+__f{i}c/o/v 区间组+__join=and
     与 __fx(parentid ne) 并存=QueryExecutor 并存语义运行时证据)
  S4 azba: 54 域五组 label(旧 azba_cont.jsp :34-:472 verbatim·张UAT 自产账载入=不碰真实域行)
     +码表代表 option 实拍+region ba301 prefix=22 首项实拍+ro×7 readonly
  S5 全程零 POST 零 pageerror 零 API≥400

三证形: ①本探针 label/绑定/参数运行时实拍 ②旧源锚=jsp_fields_*.md(提取件行号锚) ③通道考据
=plan_batchA1.md §二(零伪域六条)。跑法: python3 scripts/ddcp455/ui455a1_probe.py [BASE]
护栏: 无 -I 有 site-packages·无 ulimit(Chromium 族禁用·memory 护栏边界)·PIPESTATUS 取真 rc。
"""
import json, re, sys, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
__import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单591: 登录腿补齐(585 改④ 形·battery433 sweep 残余 11 成员收口·凭据 env RCPQ575_PW fail-fast 零落盘)
bauth.burllib(BASE)  # 单591: cookie-jar 默认 opener——/wb/codes 直取腿守卫开罐 401 面收口
fails, errs, badresp, posts_all, reqs_azad_q = [], [], [], [], []
NTOT = 0

def chk(name, cond, detail=""):
    global NTOT
    NTOT += 1
    print(("✅ " if cond else "❌ ") + name + (f"  [{detail}]" if detail and not cond else ""))
    if not cond:
        fails.append(name)

# ── 域 label 清单(对照源=work/ddcp455/jsp_fields_*.md 提取件·探针侧独立硬编码防与实现串证) ──
AZAA_LABELS = ["单位名称", "单位编号", "统一社会信用代码", "统一社会信用代码起始时间", "统一社会信用代码终止时间",
               "所在地区划", "组织机构代码", "经济类型", "经营方式", "产业类别", "行业代码", "隶属关系",
               "单位性质", "主营范围", "兼营范围", "注册资金(万元)", "法定代表人", "法人身份证号",
               "联系电话", "地址", "邮政编码", "险金户头名称", "备注", "关联经办人", "经办人", "经办机构", "经办日期"]
AZAB_LABELS = [l if l != "法人身份证号" else "法定代表人身份证号" for l in AZAA_LABELS if l != "邮政编码"]
AZAD_LABELS = ["单位名称", "单位编号", "统一社会信用代码", "所在地区划", "组织机构代码", "经济类型",
               "经营方式", "产业类别", "行业代码", "隶属关系", "组别", "经办日期", "至", "险金户主键",
               "单位性质", "关联经办人"]
AZBA_GROUPS = {
    "基本信息": ["公民身份号码", "姓名", "年龄", "性别", "民族", "出生日期", "户口性质", "政治面貌", "健康状况",
               "婚姻状况", "联系电话", "参加工作时间", "手机号", "邮箱", "传真", "qq号码", "微信号", "邮编",
               "是否困难户", "是否有残疾证", "残疾证号码", "就业创业证号", "原就业援助证号", "原户籍所在地",
               "籍贯", "现户籍所在地", "居住所在地区划", "居住地址", "现居住地详细地址", "家庭详细地址"],
    "学历信息": ["文化程度", "毕业时间", "所学专业", "毕业学校"],
    "职业资格信息": ["国家职业资格等级", "取得职业资格日期", "职业（工种）资格", "取得专技资格日期", "专业技术职务"],
    "用工信息": ["职工号", "员工号", "项目负责人", "项目负责人手机号", "紧急联系人", "紧急联系人手机号",
               "招工性质", "用工性质", "是否海外人员", "档案号", "档案所在地", "银行账户"],
    "经办信息": ["备注", "经办人", "经办机构", "经办日期"],
}

def form_labels(scope):
    return pg.evaluate(
        """(sel) => [...document.querySelectorAll(sel + ' .el-form-item__label')]
             .filter(e => e.offsetParent !== null).map(e => e.textContent.trim())""", scope)

def labels_present(got, want, tag):
    miss = [w for w in want if w not in got]
    chk(f"{tag} 域 label 全在页({len(want)} 域)", not miss, f"missing={miss} got_n={len(got)}")

with sync_playwright() as pw:
    br = pw.chromium.launch()
    pg = br.new_page(viewport={"width": 1700, "height": 1200})
    bauth.bpage(pg, BASE)  # 单591: 登录腿(context 注 cookie·守卫开罐 302→/login.html 面收口)
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:160]))
    pg.on("console", lambda m: errs.append("console: " + m.text[:160])
          if re.search(r"not defined|Cannot read|is not a function|(undefined|null)[^.]*properties", m.text) else None)
    pg.on("response", lambda r: badresp.append(f"{r.status} {r.url[-90:]}")
          if r.status >= 400 and any(s in r.url for s in ("/proc/", "/interaction/", "/wb/", "/codes")) else None)

    def on_req(r):
        try:
            u = urllib.parse.unquote(r.url)
            if r.method == "POST" and ("/proc/" in u or "/interaction/" in u or "/import/" in u):
                posts_all.append(u[-90:])
            elif r.method == "GET" and "REQ-azad_cont-ab01Store-Query" in u and "ab01Store_QueryList" in u:
                reqs_azad_q.append(u)
        except Exception:
            pass
    pg.on("request", on_req)

    def errsnap():
        return len(errs), len(badresp), len(posts_all)

    def assert_clean(tag, e0, r0, p0):
        newe = errs[e0:] + badresp[r0:]
        newp = posts_all[p0:]
        chk(f"{tag} 零渲染错误/零API失败/零POST(纯读形)", not newe and not newp,
            "; ".join((newe + newp)[:4]))

    # HTTP 层全类码表断言(15 类=azaa/azab 6 共享+azad 7+azba 独立 9·其中 AAC004/005/011/024/033/017/ATC90R/AAB019/AAB020 白名单现册)
    http_cats = {"AAB020": 7, "AAB048": 14, "AAB054": 4, "AAB022": 16, "AAB021": 8, "AAB019": None,
                 "AAB00E": None, "AAC004": None, "AAC005": None, "AAC011": None, "AAC024": None,
                 "AAC033": None, "AAC017": None, "ATC90R": None, "ACC029": None, "AAC015": None}
    bad_cats = []
    for cat in http_cats:
        try:
            rows = json.load(urllib.request.urlopen(f"{BASE}/wb/codes?category={cat}", timeout=10))
            if not isinstance(rows, list) or not rows:
                bad_cats.append(f"{cat}:n={len(rows) if isinstance(rows, list) else 'nonlist'}")
        except Exception as ex:
            bad_cats.append(f"{cat}:{ex}")
    chk("H1 码表 16 类 HTTP 全通非空(6 新+10 现册)", not bad_cats, "; ".join(bad_cats))

    # ══ S1 azaa ══
    e0, r0, p0 = errsnap()
    pg.goto(BASE + "/?tab=unitfile&sub=azaa", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1200)
    chk("S1.0 活动 pane=pane-azaa(深链直落)", pg.evaluate(
        "() => { const els = [...document.querySelectorAll('.el-tabs__content .el-tab-pane')];"
        " const el = els.find(e => e.offsetParent !== null && e.offsetHeight > 0); return el ? el.id : ''; }") == "pane-azaa")
    labels_present(form_labels("#pane-azaa"), AZAA_LABELS, "S1.1 azaa")
    chk("S1.2 aab014 label=法人身份证号(azaa 版文案)", form_labels("#pane-azaa").count("法人身份证号") == 1
        and form_labels("#pane-azaa").count("法定代表人身份证号") == 0)
    # 码表代表实拍: 点开「经济类型」select→popper option>0
    sel = pg.locator("#pane-azaa .el-form-item", has_text="经济类型").first.locator(".el-select")
    sel.click(); pg.wait_for_timeout(600)
    n_opt = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").count()
    chk("S1.3 azaa 经济类型 select option 非空实拍(unitCd 惰性载)", n_opt >= 7, f"n_opt={n_opt}")
    pg.keyboard.press("Escape"); pg.wait_for_timeout(200)
    ro_n = pg.evaluate("""() => [...document.querySelectorAll('#pane-azaa .el-form-item')]
      .filter(it => { const lb = it.querySelector('.el-form-item__label'); const inp = it.querySelector('input');
        return lb && inp && inp.readOnly; }).length""")
    chk("S1.4 ro 三件(经办人/经办机构/经办日期) readonly 回显≥3", ro_n >= 3, f"ro_n={ro_n}")
    chk("S1.5 保存键禁灰维持(435·H12 挂账)", pg.locator("#pane-azaa").get_by_role("button", name="保存").is_disabled())
    chk("S1.6 region 所在地区划 select 在册(aab301 承载)", pg.locator(
        "#pane-azaa .el-form-item", has_text="所在地区划").first.locator(".el-select").count() == 1)
    assert_clean("S1 azaa", e0, r0, p0)

    # ══ S2 azab ══
    e0, r0, p0 = errsnap()
    pg.goto(BASE + "/?tab=unitfile&sub=azab", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1200)
    labels_present(form_labels("#pane-azab"), AZAB_LABELS, "S2.1 azab")
    chk("S2.2 aab014 label=法定代表人身份证号(azab 版文案·无法人身份证号)",
        form_labels("#pane-azab").count("法定代表人身份证号") == 1
        and form_labels("#pane-azab").count("法人身份证号") == 0)
    chk("S2.3 azab 无邮政编码域(azaa 独有)", form_labels("#pane-azab").count("邮政编码") == 0)
    btn_lxr = pg.get_by_role("button", name="联系人维护")
    btn_cls = pg.get_by_role("button", name="清屏")
    chk("S2.4 联系人维护键在册+未选行 disabled(门前置承载申报)", btn_lxr.count() == 1 and btn_lxr.is_disabled())
    chk("S2.5 清屏键在册", btn_cls.count() == 1)
    # 行为: 查询→选行→键 enabled→弹窗开+ab07 GET; 清屏清 form
    pg.locator("#pane-azab").get_by_role("button", name="查询").click()
    pg.wait_for_timeout(1500)
    row1 = pg.locator("#pane-azab .el-table__row").first
    chk("S2.6 azab 查询命中行≥1", pg.locator("#pane-azab .el-table__row").count() >= 1,
        f"n={pg.locator('#pane-azab .el-table__row').count()}")
    row1.click(); pg.wait_for_timeout(600)
    chk("S2.7 选行后联系人维护键 enabled", not btn_lxr.is_disabled())
    g_az07 = []
    pg.on("request", lambda r: g_az07.append(1) if r.method == "GET" and "ab07Store" in urllib.parse.unquote(r.url) else None)
    btn_lxr.click(); pg.wait_for_timeout(1200)
    chk("S2.8 联系人弹窗「单位联系人」开(ab07Store GET≥1)", pg.locator(".el-dialog:visible", has_text="单位联系人").count() == 1
        and len(g_az07) >= 1, f"dlg={pg.locator('.el-dialog:visible').count()} g={len(g_az07)}")
    pg.keyboard.press("Escape"); pg.wait_for_timeout(400)
    chk("S2.8b 弹窗 ESC 可关", pg.locator(".el-dialog:visible", has_text="单位联系人").count() == 0)
    # 清屏行为: 先改 form 域值→点清屏→值空
    inp = pg.locator("#pane-azab .el-form-item", has_text="主营范围").first.locator("input")
    inp.fill("清屏测试值"); pg.wait_for_timeout(200)
    btn_cls.click(); pg.wait_for_timeout(400)
    chk("S2.9 清屏清 form(主营范围值回空)", (inp.input_value() or "") == "", f"v={inp.input_value()!r}")
    assert_clean("S2 azab", e0, r0, p0)

    # ══ S3 azad ══
    e0, r0, p0 = errsnap()
    pg.goto(BASE + "/?tab=unitfile&sub=azad", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1200)
    labels_present(form_labels("#pane-azad"), AZAD_LABELS, "S3.1 azad")
    sel = pg.locator("#pane-azad .el-form-item", has_text="隶属关系").first.locator(".el-select")
    sel.click(); pg.wait_for_timeout(600)
    n_opt = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").count()
    chk("S3.2 azad 隶属关系 select option 非空实拍(azadCd 惰性载 8 行)", n_opt >= 8, f"n_opt={n_opt}")
    pg.keyboard.press("Escape"); pg.wait_for_timeout(200)
    # 查询参数实拍: like 直传+区间 __f 组+__join=and 与 __fx 并存
    pg.locator("#pane-azad .el-form-item", has_text="单位编号").first.locator("input").fill("01")
    dp = pg.locator("#pane-azad .el-form-item", has_text="经办日期").first.locator("input")
    dp.fill("2026-01-01"); pg.wait_for_timeout(200)
    dp2 = pg.locator("#pane-azad .el-form-item", has_text="至").first.locator("input")
    dp2.fill("2026-12-31"); pg.wait_for_timeout(200)
    n_q0 = len(reqs_azad_q)
    pg.locator("#pane-azad").get_by_role("button", name="查询").click()
    pg.wait_for_timeout(1800)
    u = reqs_azad_q[n_q0] if len(reqs_azad_q) > n_q0 else ""
    chk("S3.3 查询 GET 命中(QueryList)", bool(u), f"n={len(reqs_azad_q)}")
    chk("S3.4 参数实拍: like 直传 aab00a__like=01", "aab00a__like=01" in u)
    chk("S3.5 参数实拍: 区间 __f0c=aae036&__f0o=ge&__f0v=2026-01-01", "__f0c=aae036" in u and "__f0o=ge" in u and "__f0v=2026-01-01" in u)
    chk("S3.6 参数实拍: 区间 __f1o=le 含当日直等", "__f1c=aae036" in u and "__f1o=le" in u and "__f1v=2026-12-31" in u)
    chk("S3.7 参数实拍: __join=and 与 __fx(parentid ne) 并存", "__join=and" in u and "parentid" in u and "ne" in u)
    # 重置行为: 切变更历史页签→点重置→条件清+tab 回结果列表
    pg.locator("#pane-azad .el-tabs__item", has_text="变更历史").click(); pg.wait_for_timeout(400)
    pg.get_by_role("button", name="重置").click(); pg.wait_for_timeout(500)
    act = pg.evaluate("""() => { const items = [...document.querySelectorAll('#pane-azad .el-tabs__item')];
      const a = items.find(i => i.classList.contains('is-active')); return a ? a.textContent.trim() : ''; }""")
    cond_v = pg.locator("#pane-azad .el-form-item", has_text="单位编号").first.locator("input").input_value()
    chk("S3.8 重置清条件(单位编号回空)", cond_v == "", f"v={cond_v!r}")
    chk("S3.9 重置强回结果列表页签(doReset selectChild(tab1))", act == "结果列表", f"act={act!r}")
    assert_clean("S3 azad", e0, r0, p0)

    # ══ S4 azba(「张」前缀 ac01 真行·纯读不写=数据行放行形制; 张UAT 自产账在 tc90 而
    #    azba 走 AC01 实体=ac01 表——帐面考证 2026-12-17 API 实拍 ac01 无 UAT 行) ══
    e0, r0, p0 = errsnap()
    pg.goto(BASE + "/?tab=unitfile&sub=azba", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1200)
    pg.locator("#pane-azba .el-select").first.click(); pg.wait_for_timeout(300)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="姓名").click()
    pg.locator("#pane-azba input[placeholder*='张UAT']").fill("张")
    pg.locator("#pane-azba").get_by_role("button", name="查询").click()
    pg.wait_for_timeout(1800)
    chk("S4.0 「张」检索载入(表单出现=azba.row 第一行)", pg.locator("#pane-azba form .el-divider").count() >= 1,
        f"divs={pg.locator('#pane-azba form .el-divider').count()}")
    got = form_labels("#pane-azba")
    for grp, want in AZBA_GROUPS.items():
        miss = [w for w in want if w not in got]
        chk(f"S4.1 azba {grp} label 全在页({len(want)})", not miss, f"missing={miss}")
    total = sum(len(v) for v in AZBA_GROUPS.values())
    chk(f"S4.2 azba 54 域合账", len([l for l in got if l in sum(AZBA_GROUPS.values(), [])]) >= 54,
        f"got_n={len(got)} exp={total}")
    n_div = pg.evaluate("""() => [...document.querySelectorAll('#pane-azba .el-divider__text')]
      .filter(e => e.offsetParent !== null).map(e => e.textContent.trim())""")
    chk("S4.3 五组 divider 题在册(基本信息/学历/职业资格/用工/经办)", n_div == list(AZBA_GROUPS.keys()), f"divs={n_div}")
    sel = pg.locator("#pane-azba .el-form-item", has_text="民族").first.locator(".el-select")
    sel.click(); pg.wait_for_timeout(600)
    n_opt = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").count()
    chk("S4.4 azba 民族 select option 非空实拍(fcodes 惰性载)", n_opt >= 10, f"n_opt={n_opt}")
    pg.keyboard.press("Escape"); pg.wait_for_timeout(300)
    # region ba301 prefix=22: 点开居住所在地区划→首 option id 22 开头
    sel = pg.locator("#pane-azba .el-form-item", has_text="居住所在地区划").first.locator(".el-select")
    sel.click(); pg.wait_for_timeout(900)
    first_txt = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").first.inner_text()
    chk("S4.5 region ba301 prefix=22 首项 22 开头(region_22 承载)", first_txt.strip().startswith("22"), f"first={first_txt!r}")
    pg.keyboard.press("Escape"); pg.wait_for_timeout(200)
    ro_n = pg.evaluate("""() => [...document.querySelectorAll('#pane-azba form .el-form-item')]
      .filter(it => { const inp = it.querySelector('input'); const lb = it.querySelector('.el-form-item__label');
        if (!lb || !inp) return false;
        if (inp.readOnly || inp.disabled) return true;
        const dp = it.querySelector('.el-date-editor');
        return dp && dp.classList.contains('is-readonly') !== false && inp.getAttribute('readonly') !== null; }).length""")
    chk("S4.6 azba ro×7(性别 select disabled+age/aac006/aae00b/aae019/aae020/aae036 readonly) ≥7", ro_n >= 7, f"ro_n={ro_n}")
    assert_clean("S4 azba", e0, r0, p0)

    # ══ S5 全程 ══
    chk("S5.1 全程零 pageerror/渲染错", not errs, "; ".join(errs[:3]))
    chk("S5.2 全程零 API≥400", not badresp, "; ".join(badresp[:3]))
    chk("S5.3 全程零 POST(纯读形)", not posts_all, "; ".join(posts_all[:3]))

    br.close()

print(f"\n=== ui455a1: {NTOT - len(fails)}/{NTOT} pass ===")
if fails:
    print("FAILS: " + "; ".join(fails))
sys.exit(1 if fails else 0)
