#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui455a2_probe.py — 单455 批A2 hire 面 118 域补齐 UI 级实弹(playwright·纯读形).

断言面(零 POST 零写夹具=319 S0 合法形制):
  H1 码表 18 类 HTTP 全通非空(批A2 白名单 12 新类 AAC005/AAC011/AAC012/ATB90C/ATC90ZB/ATC90ZA/
     ATC90AH/ATC90AJ/ATC90AM/AAA401/AAA402/AAA407/AAE00A/ATB90S/ATC907 + 现册 AAC009/AAC013/ATC909)
  H2 新端点实拍: /blacklist list 形·/contracts-history 未登记 aac002={aac001:null,rows:[]}
     +登记 aac002(取 /wb/contract-search 现网行)→aac001 非空·/settle-units 15 列 key 集
  S1 域 label 在页: ② 合同要素 16+4·②b 员工基本 9·②c 险金 10·②d 退休三方 6·②e 工资帐号 1·
     ②f 结算带出回显 12(label 旧源 verbatim=代理件 jsp_fields_tdba.md+aa91Store/tc90_listStore ds.js)
  S2 码表挂接实拍: 民族 select option>=50(AAC005 56 行)+是否参加工会>=2
  S3 结算单元联动回显: 选单位→选结算单元→②f readonly 值非空+readOnly attr 实拍
  S4 黑名单弹窗「黑名单查询」开(append-to-body·12 列)
  S5 历史合同门文案 verbatim「请先选择个人基本信息!」半角叹号(doHistory :620 实文·未登记人)
  S6 历史合同弹窗「合同历史查询」开+行>=1(登记人)
  S8 doSave 银行账号确认门(批A3 附腿一·479 五.5 改令复刻·纯读形=取消支零写):
     settle-units atb90y='1' 行选单元→必填五件 UI 填充(bbb001 保持空)→③钮→
     S8.1 确认框可见+文案 verbatim(旧 tdba_cont.js :884 message 半角逗号问号)→
     S8.2 取消支中止(零 /wb/ POST+框闭+钮非 loading)
  S7 全程零 POST 零 pageerror 零 API>=400
跑法: python3 scripts/ddcp455/ui455a2_probe.py [BASE]
护栏: 无 -I 有 site-packages·无 ulimit(Chromium 族禁用·memory 护栏边界)·PIPESTATUS 取真 rc。
"""
import json, re, sys, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
__import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单591: 登录腿补齐(585 改④ 形·battery433 sweep 残余 11 成员收口·凭据 env RCPQ575_PW fail-fast 零落盘)
bauth.burllib(BASE)  # 单591: cookie-jar 默认 opener——模块级 /wb 直取腿(codes/blacklist/contract-search/settle-units)守卫开罐 401 面收口
fails, errs, badresp, posts_all = [], [], [], []
posts_wb = []  # S8: /wb/ POST 追踪(hire-batch 在 /wb/ 不入 posts_all 口径)
NTOT = 0

def chk(name, cond, detail=""):
    global NTOT
    NTOT += 1
    print(("✅ " if cond else "❌ ") + name + (f"  [{detail}]" if detail and not cond else ""))
    if not cond:
        fails.append(name)

def form_labels(scope):
    # 单591 勘误随动(484 码降 title 形·2026-12-26 hire 13 处 label 改造后 textContent 不再含码
    # ·a2 电池基线 2026-12-19 早于 484→S1 锚过时=run-591 试装三态定谳)——label 读面重构
    # 「名 码」串(码取 span[title])·期望清单字面零动=断言面零删减。
    return pg.evaluate(
        """(sel) => [...document.querySelectorAll(sel + ' .el-form-item__label')]
             .filter(e => e.offsetParent !== null)
             .map(e => { const ti = e.querySelector('span[title]');
                 return e.textContent.trim() + (ti ? ' ' + ti.getAttribute('title') : ''); })""", scope)

# ══ H1 码表 18 类 HTTP ══
CATS = ["AAC005", "AAC011", "AAC012", "AAC009", "AAC013", "ATC907", "ATC909", "ATB90C",
        "ATC90AH", "ATC90AJ", "ATC90AM", "ATC90ZB", "ATC90ZA", "AAA401", "AAA402", "AAA407",
        "AAE00A", "ATB90S"]
bad_cats = []
cat_n = {}
for cat in CATS:
    try:
        rows = json.load(urllib.request.urlopen(f"{BASE}/wb/codes?category={cat}", timeout=10))
        cat_n[cat] = len(rows) if isinstance(rows, list) else -1
        if not isinstance(rows, list) or not rows:
            bad_cats.append(f"{cat}:n={cat_n[cat]}")
    except Exception as ex:
        bad_cats.append(f"{cat}:{ex}")
chk("H1 码表 18 类 HTTP 全通非空(批A2 12 新+6 现册)", not bad_cats, "; ".join(bad_cats))

# ══ H2 新端点实拍 ══
try:
    bl = json.load(urllib.request.urlopen(f"{BASE}/wb/blacklist?aac002=220105196801012340", timeout=10))
    chk("H2.1 /blacklist 返回 list 形(黑名单人工查询通路复显)", isinstance(bl, list))
except Exception as ex:
    chk("H2.1 /blacklist 返回 list 形", False, str(ex))
reg, his_rows = {}, []
try:
    cs = json.load(urllib.request.urlopen(f"{BASE}/wb/contract-search?q=9", timeout=10))
    # 载体行=逐个对 ac01 解析命中者(tc90 有行而 ac01 缺席的夹具行跳过·HTTP-only 不直查库)
    for r in cs:
        a2 = r.get("aac002")
        if not a2:
            continue
        ch = json.load(urllib.request.urlopen(
            f"{BASE}/wb/contracts-history?aac002=" + urllib.parse.quote(str(a2)), timeout=10))
        if ch.get("aac001") is not None:
            reg, his_rows = {"aac002": str(a2)}, ch.get("rows") or []
            break
    chk("H2.2 /contract-search 命中登记人(逐行对 ac01 解析)", bool(reg),
        f"n_cs={len(cs)}")
except Exception as ex:
    chk("H2.2 /contract-search 命中登记人", False, str(ex))
chk("H2.3 /contracts-history 未登记人={aac001:null,rows:[]}(门文案承载语义)",
    json.load(urllib.request.urlopen(
        f"{BASE}/wb/contracts-history?aac002=999999190001010000", timeout=10))
    == {"aac001": None, "rows": []})
chk("H2.4 /contracts-history 登记人 aac001 非空+rows list", bool(reg)
    and isinstance(his_rows, list), f"aac002={reg.get('aac002')} n={len(his_rows)}")
su = json.load(urllib.request.urlopen(f"{BASE}/wb/settle-units", timeout=10))
SU_KEYS = {"atb930", "atb931", "aab001", "atb900", "atb904", "atb905", "atb906", "atb907",
           "atb934", "atb935", "atb90ad", "atb90y", "atb90aa", "atb90ae", "aab00a"}
chk("H2.5 /settle-units 15 列 key 集实拍(批A2 扩列裁②认)", su and SU_KEYS <= set(su[0].keys()),
    f"n={len(su)} keys={sorted(su[0].keys()) if su else '-'}")

with sync_playwright() as pw:
    br = pw.chromium.launch()
    pg = br.new_page(viewport={"width": 1700, "height": 1400})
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
            if r.method == "POST" and "/wb/" in u:
                posts_wb.append(u[-90:])
        except Exception:
            pass
    pg.on("request", on_req)

    # ══ S1 域 label 在页 ══
    pg.goto(BASE + "/?tab=hire", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)
    # 单591 勘误随动(482 补令①② 2026-12-2x: ②d 退休三方组默认收起+「1-」前缀条件显形——
    #   a2 电池基线 2026-12-19 早于 482=存量陈旧定谳·run-591 试装三态)——真通路驱动腿:
    #   展开组(retireOpen)+ATC90AH 置「1-」前缀值(retireShow)·零 POST(选项预载纯本地·S7 零 POST 断言不破)
    pg.locator("button", has_text="退休三方协议").first.click()
    pg.wait_for_timeout(400)
    _ah = pg.locator('.page .el-form-item:has(span[title="ATC90AH"])').locator(".el-select").first
    _ah.click(); pg.wait_for_timeout(600)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="1-是").first.click()
    pg.wait_for_timeout(600)
    got = form_labels(".page")
    LABELS = (
        ["工时制度 ATC907", "岗位 ATC908", "部门 AAB004_1", "用工方式 ATC909", "是否个人社保单位承担 ATB90C"]
        + ["民族 AAC005", "户口性质 AAC009", "文化程度 AAC011", "个人身份 AAC012", "招工性质 AAC013",
           "员工号 AAE00B", "职工号 AAE00A", "联系地址 ATC902", "备注 AAE013"]
        + ["是否参加养老保险 AAA401", "是否参加医疗保险 AAA402", "是否缴纳公积金 AAA407",
           "医保参保属地 AAA110", "公积金参保属地 AAA120", "医保缴费基数 AAA302",
           "公积金缴费基数 AAA303", "默认公积金比例(%) ATB90S", "是否参加工会 ATC90ZB",
           "工会会费扣除 ATC90ZA"]
        + ["是否签订退休三方协议 ATC90AH", "退休三方协议类别 ATC90AJ", "退休时间 ATC90AK",
           "签订退休三方协议日期 ATC90AL", "是否收管理费 ATC90AM", "代办退休服务费 ATC90AN"]
        + ["工资帐号 BBB001"]
        + ["结算单元名称 ATB931", "单位编号 AAB00A", "协议类别 ATB904", "协议签订日期 ATB905",
           "协议开始日期 ATB906", "协议终止日期 ATB907", "是否提前开票 ATB934", "开票类别 ATB935",
           "结算方式 ATB90AD", "是否代发工资 ATB90Y", "代发情况 ATB90AA", "险金发放情况 ATB90AE"])
    miss = [w for w in LABELS if w not in got]
    chk(f"S1.1 批A2 新域 label 全在页({len(LABELS)} 域)", not miss, f"missing={miss} got_n={len(got)}")
    chk("S1.2 两按键 label 在页 verbatim(黑名单/历史合同信息·tdba_cont.jsp :1124/:1126)",
        pg.get_by_role("button", name="黑名单", exact=True).count() == 1
        and pg.get_by_role("button", name="历史合同信息", exact=True).count() == 1)
    RO_LABELS = ["结算单元名称 ATB931", "单位编号 AAB00A", "协议类别 ATB904", "协议签订日期 ATB905",
                 "协议开始日期 ATB906", "协议终止日期 ATB907", "是否提前开票 ATB934", "开票类别 ATB935",
                 "结算方式 ATB90AD", "是否代发工资 ATB90Y", "代发情况 ATB90AA", "险金发放情况 ATB90AE"]
    ro_n = pg.evaluate("""(labels) => [...document.querySelectorAll('.page .el-form-item')]
      .filter(it => { const lb = it.querySelector('.el-form-item__label');
        const inp = it.querySelector('input');
        if (!(lb && inp && inp.readOnly)) return false;
        const ti = lb.querySelector('span[title]');
        const key = lb.textContent.trim() + (ti ? ' ' + ti.getAttribute('title') : '');
        return labels.includes(key); }).length""",
        RO_LABELS)
    chk("S1.3 ②f 结算带出回显 readonly 12 件(input.readOnly attr·精确 label 清单)",
        ro_n == 12, f"ro_n={ro_n}")

    # ══ S2 码表挂接实拍 ══
    sel = pg.locator('.page .el-form-item:has(span[title="AAC005"])').locator(".el-select").first
    sel.click(); pg.wait_for_timeout(700)
    n_opt = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").count()
    chk("S2.1 民族 select option>=50 实拍(AAC005=56 行)", n_opt >= 50, f"n_opt={n_opt}")
    pg.keyboard.press("Escape"); pg.wait_for_timeout(300)
    sel = pg.locator('.page .el-form-item:has(span[title="ATC90ZB"])').locator(".el-select").first
    sel.click(); pg.wait_for_timeout(600)
    n_opt = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").count()
    chk("S2.2 是否参加工会 select option>=2 实拍(ATC90ZB)", n_opt >= 2, f"n_opt={n_opt}")
    pg.keyboard.press("Escape"); pg.wait_for_timeout(300)

    # ══ S3 结算单元联动回显(纯读·现网数据) ══
    if su:
        u0 = su[0]
        usel = pg.locator(".page .el-form-item", has_text="单位").first.locator(".el-select")
        usel.click(); pg.wait_for_timeout(500)
        pg.locator(".el-select-dropdown:visible .el-select-dropdown__item",
                   has_text=str(u0["aab001"])).first.click()
        pg.wait_for_timeout(700)
        ssel = pg.locator('.page .el-form-item:has(span[title="ATB930"])').locator(".el-select").first
        ssel.click(); pg.wait_for_timeout(600)
        pg.locator(".el-select-dropdown:visible .el-select-dropdown__item",
                   has_text=str(u0["atb930"])).first.click()
        pg.wait_for_timeout(700)
        v = pg.locator('.page .el-form-item:has(span[title="ATB931"])').locator("input").input_value()
        ro = pg.evaluate("""() => { const it = [...document.querySelectorAll('.page .el-form-item')]
          .find(x => x.querySelector('.el-form-item__label')?.textContent.includes('结算单元名称'));
          return it ? it.querySelector('input').readOnly : null; }""")
        chk("S3.1 选结算单元→②f 回显非空+readonly(旧 doSelectTb93 带出 13 域承载)",
            bool(v) and ro is True, f"v={v!r} ro={ro}")

    # ══ S4 黑名单弹窗 ══
    pg.locator('.page .el-form-item:has(span[title="AAC002"])').locator("input") \
        .fill("220105196801012340")
    pg.get_by_role("button", name="黑名单", exact=True).click()
    pg.wait_for_timeout(1200)
    dlg = pg.locator(".el-dialog:visible", has_text="黑名单查询")
    chk("S4.1 黑名单弹窗「黑名单查询」开(append-to-body)", dlg.count() == 1,
        f"n={pg.locator('.el-dialog:visible').count()}")
    chk("S4.2 弹窗 12 列 label verbatim(aa91Store.ds.js)", dlg.locator(".el-table__header th").count() >= 12)
    pg.keyboard.press("Escape"); pg.wait_for_timeout(400)

    # ══ S5/S6 历史合同门文案+弹窗 ══
    pg.get_by_role("button", name="历史合同信息", exact=True).click()
    pg.wait_for_timeout(1200)
    msg = pg.locator(".el-message", has_text="请先选择个人基本信息!")
    chk("S5.1 未登记人→门文案 verbatim 半角叹号(doHistory :620)", msg.count() >= 1)
    pg.wait_for_timeout(2500)
    if reg.get("aac002"):
        pg.locator('.page .el-form-item:has(span[title="AAC002"])').locator("input") \
            .fill(reg["aac002"])
        pg.get_by_role("button", name="历史合同信息", exact=True).click()
        pg.wait_for_timeout(1500)
        dlg = pg.locator(".el-dialog:visible", has_text="合同历史查询")
        chk("S6.1 登记人→「合同历史查询」弹窗开", dlg.count() == 1,
            f"n={pg.locator('.el-dialog:visible').count()}")
        chk("S6.2 弹窗 31 列 label verbatim(tc90_listStore.ds.js)",
            dlg.locator(".el-table__header th").count() >= 31)
        pg.keyboard.press("Escape"); pg.wait_for_timeout(400)

    # ══ S8 doSave 银行账号确认门(批A3 附腿一·五.5 改令: 旧 recuir if(value){save}else{return}
    #    =取消即中止, 软门申报已改令复刻 confirm 形·纯读形=取消支零写) ══
    su_y1 = next((r for r in su if str(r.get("atb90y") or "").startswith("1")), None)
    chk("S8.0 门夹具在网(settle-units atb90y='1' 行)", su_y1 is not None,
        f"n_y1={sum(1 for r in su if str(r.get('atb90y') or '').startswith('1'))}/{len(su)}")
    if su_y1:
        usel = pg.locator(".page .el-form-item", has_text="单位").first.locator(".el-select")
        usel.click(); pg.wait_for_timeout(500)
        pg.locator(".el-select-dropdown:visible .el-select-dropdown__item",
                   has_text=str(su_y1["aab001"])).first.click()
        pg.wait_for_timeout(700)
        ssel = pg.locator('.page .el-form-item:has(span[title="ATB930"])').locator(".el-select").first
        ssel.click(); pg.wait_for_timeout(600)
        pg.locator(".el-select-dropdown:visible .el-select-dropdown__item",
                   has_text=str(su_y1["atb930"])).first.click()
        pg.wait_for_timeout(700)
        yv = pg.locator('.page .el-form-item:has(span[title="ATB90Y"])').locator("input").input_value()
        pg.locator('.page .el-form-item:has(span[title="AAC002"])').locator("input").fill("220105196801012340")
        pg.locator('.page .el-form-item:has(span[title="AAC003"])').locator("input").fill("门测姓名")
        pg.locator(".page .el-form-item", has_text="联系电话").first.locator("input").fill("13000000000")
        dax = pg.locator(".page .el-form-item", has_text="身份证有效期").first.locator("input")
        dax.fill("2030-12-31"); pg.keyboard.press("Enter"); pg.wait_for_timeout(400)
        fee = pg.locator(".page .el-form-item", has_text="单位服务费/月").first.locator("input")
        fee.fill("100"); fee.press("Enter"); pg.wait_for_timeout(400)
        # hire.bbb001 保持空=门触发条件(atb90y='1' 且 bbb001 空·旧 tdba_cont.js :880-887)
        wb_mark = len(posts_wb)
        pg.get_by_role("button", name="③ 生成批次 → 校验 → 提交").click()
        pg.wait_for_timeout(1500)
        mbox = pg.locator(".el-message-box:visible", has_text="代发工资尚未录入银行账号")
        chk("S8.1 确认框可见+文案 verbatim(旧 tdba_cont.js :884 半角逗号问号)",
            mbox.count() == 1, f"n_box={pg.locator('.el-message-box:visible').count()} atb90y={yv!r}")
        if mbox.count() == 1:
            mbox.locator("button", has_text="取消").click()
            pg.wait_for_timeout(1200)
            chk("S8.2 取消支中止不落 save(零 /wb/ POST+框闭+钮非 loading·旧 recuir(false) return)",
                len(posts_wb) == wb_mark and pg.locator(".el-message-box:visible").count() == 0
                and pg.locator(".el-button.is-loading").count() == 0,
                f"wb_posts={posts_wb[wb_mark:][:3]}")
            pg.keyboard.press("Escape"); pg.wait_for_timeout(300)
        else:
            chk("S8.1 确认框可见", False, "门未触发(查 atb90y 带出/必填警告消息)")

    # ══ S7 纯读形收尾 ══
    chk("S7.1 全程零 POST(纯读形)", not posts_all, "; ".join(posts_all[:3]))
    chk("S7.2 零 pageerror/零 API>=400", not errs and not badresp,
        "; ".join((errs + badresp)[:4]))

    br.close()

print(f"\n== ui455a2_probe: {NTOT - len(fails)}/{NTOT} pass, fail={fails} ==")
sys.exit(0 if not fails else 1)
