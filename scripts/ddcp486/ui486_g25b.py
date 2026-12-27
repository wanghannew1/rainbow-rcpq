#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g25b.py — 单486 组β 指导书25册(异议处理) 步11-21(按钮族写库/医保同步/列显面板/控制台)。
r1 勘课(脚本侧+行为侧各一):
  · el-table current-change(null) 伪事件(单407 同族三现): 每次成功 deal→load() 数据重灌→
    EP 把 current-row 重置→show(null)→rp.detail=null→h4+四按钮整块 v-if 收起(yy.js show 无
    null 守卫)→下一步按钮必 timeout。恒行=每 deal 后 reselect(行可见且 h4 在才跳过)。
  · 步11 指导书「列表自动重查，该行反馈列变已反馈」实况不成立: 默认筛 反馈=未反馈(backsign=0)
    把刚反馈的行(backsign=1)滤掉→网格空+详情收起, 行从默认视图消失; 需清筛/切已反馈才可见。
    →断言改: deal 后清 反馈/转入 筛选重查, 在全量视图核对列值, 指导书该句记用例偏差。
写库域=合成行 tc90yyid=10000016 唯一(测试员工甲/合同10000011/safesign='1'→只写 tc90_yy 自身
+tc90.atc90p, 不触 TC9W1); 步13/步15 红拦按指导书原文记录; 步18 医保同步 ym=202701(DB 预勘
tc9w1 202701∧户头1∧长春∧atc9w1<>'3'=0 行→扫描0=零写; 对照 202611 同条件=109 行真写不 fire);
步19 年月 'abc' 触 ORA-01722 守卫(守卫先于查询=零写)。结束序=取消转入+取消反馈还原
(backsign='0'/insign='0'; INSERT 原值 NULL+合同 atc90p='2' 差异见 f9 清单)。"""
import sys, re
from urllib.parse import unquote
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g25b_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g25b.py")
NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    if cond: NP += 1
    else: NF += 1
    print(f"步{step} {tag} {name} [{level}] | {extra}")
errors, console_errs = [], []
proc_calls, proc_resps, yy_gets, bad_resps = [], [], [], []
def toast(pg, tmo=3500):
    try:
        pg.wait_for_selector(".el-message", timeout=tmo)
        return pg.locator(".el-message").evaluate_all(
            "els => els.map(e => (e.className.includes('error')?'[err] ':'') + e.textContent.trim())")
    except Exception: return []
def sel_pick(pg, label, opt=None):
    sel = pg.locator("label", has_text=label).first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(450)
    it = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=opt) if opt else pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
    opts = it.evaluate_all("els => els.slice(0,12).map(e => e.textContent.trim())") if it.count() else []
    if it.count(): it.first.click()
    else: pg.click("body")
    pg.wait_for_timeout(450)
    return opts
def sel_clear(pg, label):
    root = pg.locator("label", has_text=label).first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    root.hover(); pg.wait_for_timeout(350)
    ic = root.locator(".el-icon").last
    if ic.count():
        ic.click(); pg.wait_for_timeout(400); return True
    pg.click("body"); return False
def sel_text(pg, label):
    root = pg.locator("label", has_text=label).first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    try: return re.sub(r"\s+", " ", root.inner_text()).strip()
    except Exception: return "?"
def inp_by_label(pg, label):
    return pg.locator("label", has_text=label).first.locator("xpath=following::input[1]").first
def headers(pg):
    return pg.locator(".el-table__header th").evaluate_all(
        "els => els.map(e => e.textContent.replace(/\\s+/g,' ').trim())")
def rows_n(pg):
    return pg.locator(".el-table__row").count()
def row_text(pg, key="10000016"):
    loc = pg.locator(".el-table__row", has_text=key)
    return loc.first.evaluate("e => e.textContent.replace(/\\s+/g,' ').trim()") if loc.count() else ""

def drain_toast(pg):
    """移除残留 ElMessage(r2 课: 上一腿红拦 toast 存活 ~3s, 下一腿 toast() 会捕到旧文案)"""
    try: pg.locator(".el-message").evaluate_all("els => els.forEach(e => e.remove())")
    except Exception: pass

def reselect(pg):
    """deal→load() 数据重灌后 detail 块被 current-change(null) 收起(r1 课)——行可见且 h4 在才跳过"""
    if row_text(pg) and pg.locator("h4", has_text="选中:").count():
        return
    sel_clear(pg, "反馈"); sel_clear(pg, "转入")
    pg.locator("button", has_text="查询").first.click(); pg.wait_for_timeout(1800)
    if row_text(pg):
        pg.locator(".el-table__row", has_text="10000016").first.locator("td").nth(3).click()
        pg.wait_for_timeout(600)

def deal(pg, btn, step, exp, tag=""):
    drain_toast(pg)
    n0 = len(proc_calls)
    pg.locator("button", has_text=btn).first.click()
    tt = toast(pg)
    pg.wait_for_timeout(1200)
    reselect(pg)
    rt = row_text(pg)
    ok(step, f"{btn}{tag} toast", any(exp in t for t in tt), f"toast={tt} 行尾={rt[-70:] if rt else '-'}")
    return tt, rt, n0

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_default_timeout(8000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:300]))
    pg.on("console", lambda m: console_errs.append(m.text[:300]) if m.type == "error" else None)
    def _on_req(r):
        try:
            if "/proc/" in r.url and r.post_data is not None:
                proc_calls.append((unquote(r.url.split("/")[-1]), (r.post_data or "")[:200]))
            elif "/wb/yy/" in r.url:
                yy_gets.append(("GET", unquote(r.url.split("/wb/")[1])[:140]))
        except Exception: pass
    def _on_resp(r):
        try:
            if "/proc/" in r.url:
                proc_resps.append((unquote(r.url.split("/")[-1]), r.text()[:200]))
            elif r.status >= 400:
                bad_resps.append((r.status, unquote(r.url)[:130]))
        except Exception: pass
    pg.on("request", _on_req); pg.on("response", _on_resp)
    pg.goto(f"{BASE}/?tab=yy", wait_until="networkidle"); pg.wait_for_timeout(2400)

    # ══ 起点: 查询出合成行并选中(记码行=10000016; r1 中断残留 bs=1 时自愈还原) ══
    pg.locator("button", has_text="查询").first.click()
    pg.wait_for_timeout(2000)
    rt0 = row_text(pg)
    rec = ""
    if "10000016" not in rt0:
        sel_clear(pg, "反馈"); sel_clear(pg, "转入")
        pg.locator("button", has_text="查询").first.click(); pg.wait_for_timeout(1800)
        rt0 = row_text(pg)
        if "已反馈" in rt0:
            rec = "(r1 中断残留 backsign=1→取消反馈自愈还原)"
            pg.locator(".el-table__row", has_text="10000016").first.locator("td").nth(3).click()
            pg.wait_for_timeout(600)
            pg.locator("button", has_text="取消反馈").first.click()
            print(f"起点自愈 toast={toast(pg)}")
            pg.wait_for_timeout(1600)
            pg.locator("button", has_text="查询").first.click(); pg.wait_for_timeout(1800)
            rt0 = row_text(pg)
    ok(0, f"起点态(合成行 未反馈/未参保){rec}", "10000016" in rt0 and "未反馈" in rt0, f"行={rt0[:110]} {rec}")
    pg.locator(".el-table__row", has_text="10000016").first.locator("td").nth(3).click()
    pg.wait_for_timeout(700)
    h4 = pg.locator("h4", has_text="选中:").first.evaluate("e => e.textContent.replace(/\\s+/g,' ').trim()")
    ok(0, "选中 h4", h4 == "选中: 测试员工甲 · 社保 · 异议号 10000016", f"「{h4}」")

    # ══ 步11 反馈(BACKSIGN 0→1) ══
    tt, rt, n0 = deal(pg, "反馈", 11, "反馈完成")
    fb = [c for c in proc_calls[n0:] if "PRC_异议处理" in c[0]]
    ok(11, "proc 体 id/aae011/flag=1", fb and '"flag":"1"' in fb[-1][1] and "10000016" in fb[-1][1] and '"aae011":"jiaq"' in fb[-1][1], f"body={fb[-1][1] if fb else '-'}")
    ok(11, "resp appCode=1", any('"appCode":1' in r[1] for r in proc_resps[n0:] if "异议处理" in r[0]), f"resp={[r[1] for r in proc_resps[n0:] if '异议处理' in r[0]][:1]}")
    ok(11, "⚠️指导书「重查后该行反馈列变已反馈」实况=行从默认筛(未反馈)视图消失, 清筛后可见已反馈",
       ("已反馈" in rt) if rt else False,
       f"清筛重查后行={rt[:110] if rt else '-'}(默认筛视图 r1 实拍=网格空+详情收起, 指导书 步11 该句记用例偏差)", "⚠️")

    # ══ 步12 取消反馈(还原①) ══
    tt, rt, _ = deal(pg, "取消反馈", 12, "取消反馈完成")
    ok(12, "行反馈列→未反馈=已还原", "未反馈" in rt, f"行={rt[:110]}")

    # ══ 步13 转入(前置=已反馈; 此刻 bs=0 → 预期红拦, 指导书§6「预期拦=正常」) ══
    drain_toast(pg)
    pg.locator("button", has_text="转入").first.click()
    tt = toast(pg); pg.wait_for_timeout(1200)
    ok(13, "转入被红拦(尚未反馈)", any("[err]" in t and "尚未反馈" in t for t in tt), f"toast={tt}", "预期拦")
    print(f"步13 红拦文案原文: 「{next((t.replace('[err] ', '') for t in tt if '尚未反馈' in t), '')}」")

    # ══ 步13b 前置补腿: 再反馈→转入(步13 语义真跑通) ══
    deal(pg, "反馈", "13b", "反馈完成", "(前置补腿)")
    tt, rt, _ = deal(pg, "转入", 13, "转入完成", "(bs=1 后真腿)")
    ok(13, "行转入列→已转入", "已转入" in rt, f"行={rt[:110]}")

    # ══ 步14 取消转入(INSIGN→0; 同时写 tc90.atc90p='2' — 该列不在网格, DB postcheck 记录) ══
    tt, rt, _ = deal(pg, "取消转入", 14, "取消转入完成")
    ok(14, "行转入列→未转入=已还原(参保列 cbsign 不变)", "未转入" in rt and "未参保" in rt, f"行={rt[:110]}(tc90.atc90p NULL→'2' 无 UI 列, postcheck 记录)")

    # ══ 步15 已转入拒取消反馈(前置腿: 再转入→insign=1) ══
    deal(pg, "转入", "15a", "转入完成", "(步15 前置腿)")
    drain_toast(pg)
    pg.locator("button", has_text="取消反馈").first.click()
    tt = toast(pg); pg.wait_for_timeout(1200)
    ok(15, "已转入点取消反馈被红拦", any("[err]" in t and "取消反馈" in t for t in tt), f"toast={tt}", "预期拦")
    print(f"步15 红拦文案原文: 「{next((t.replace('[err] ', '') for t in tt if '取消反馈' in t), '')}」")

    # ══ 收尾还原(申报腿): 取消转入→取消反馈 → 行回 bs=0/ins=0 ══
    deal(pg, "取消转入", "15z", "取消转入完成", "(还原腿)")
    tt, rt, _ = deal(pg, "取消反馈", "15z", "取消反馈完成", "(还原腿)")
    ok("15z", "行还原=未反馈+未转入", "未反馈" in rt and "未转入" in rt, f"行={rt[:110]}")

    # ══ 步16 户头留空点执行同步 → 黄拦 零 proc ══
    n_proc0 = len(proc_calls)
    pg.locator("button", has_text="执行同步").first.click()
    tt = toast(pg); pg.wait_for_timeout(900)
    ok(16, "黄拦 先输户头 AAA030", any("先输户头 AAA030" in t for t in tt), f"toast={tt}")
    ok(16, "拦截=零 proc", len(proc_calls) == n_proc0, f"procΔ={len(proc_calls)-n_proc0}")

    # ══ 步17 年月=202701 + 户头=1(记码) + 属地默认 ══
    yin = inp_by_label(pg, "年月")
    yin.fill("202701"); pg.wait_for_timeout(500)
    opts = sel_pick(pg, "户头", "吉林省彩虹人才开发咨询服务有限公司")
    ok(17, "户头选项=户头码+户头名(记户头码=1)", any(o.startswith("1 ") and "吉林省彩虹" in o for o in opts), f"opts[:4]={opts[:4]}")
    dt = sel_text(pg, "属地")
    ok(17, "属地默认 吉林省长春市 220100000000", "长春市" in dt and "220100000000" in dt, f"「{dt}」")

    # ══ 步18 执行同步(202701 户头1) → 扫描 0 行=零写(DB 预勘 w1-2701=0) ══
    pg.locator("button", has_text="执行同步").first.click()
    pg.wait_for_timeout(2000)
    kvs_ = pg.locator(".kv").evaluate_all("els => els.map(e => e.textContent.trim())")
    ok(18, "消息行 kv 逐字(扫描 N 行)", any(k == "医保异议同步完成: 扫描 0 行(TC9W1 ABP016 0→转入/2→重录异议)" for k in kvs_), f"kv={kvs_}")
    sresp = [r[1] for r in proc_resps if "医保异议同步" in r[0]]
    ok(18, "resp scanned=0", sresp and '"scanned":0' in sresp[-1], f"resp={sresp[-1] if sresp else '-'}(DB 预勘 tc9w1 202701/户头1/长春/atc9w1<>3=0行→零写; 对照 202611=109 行真写不 fire)")

    # ══ 步19 年月非数值 → ORA-01722 红拦(守卫在查询前=零写) ══
    yin.fill("abc"); pg.wait_for_timeout(400)
    pg.locator("button", has_text="执行同步").first.click()
    tt = toast(pg); pg.wait_for_timeout(1200)
    ok(19, "红拦 ORA-01722 errMsg 透出", any("[err]" in t and "ORA-01722" in t for t in tt), f"toast={tt}")
    print(f"步19 红拦文案原文: 「{next((t.replace('[err] ','') for t in tt if 'ORA' in t), '')}」")
    sresp2 = [r[1] for r in proc_resps if "医保异议同步" in r[0]]
    ok(19, "resp appCode=-1(零写·守卫先于查询)", sresp2 and '"appCode":-1' in sresp2[-1], f"resp={sresp2[-1] if sresp2 else '-'}")
    yin.fill("202701"); pg.wait_for_timeout(400)

    # ══ 步20 [字段] 勾 aae036__ts/aae136__ts → 两时刻列 ══
    n_th0 = len(headers(pg))
    pg.locator("button", has_text="字段").first.click(); pg.wait_for_timeout(900)
    for code in ["aae036__ts", "aae136__ts"]:
        cb = pg.locator(".el-popover:visible .el-checkbox", has_text=code).first
        if cb.count(): cb.click(); pg.wait_for_timeout(450)
        else: ok(20, f"勾 {code}", False, "popover 内未见该复选框", "🚨候选")
    pg.click("body"); pg.wait_for_timeout(700)
    hd = headers(pg)
    ok(20, "网格 11→13 列(尾两列=两时刻列)", n_th0 == 11 and len(hd) == 13, f"th {n_th0}→{len(hd)} hd={hd}")
    ok(20, "时刻列头为中文译名(列码勾选=现状)", "时分秒" in hd[-2] and "时分秒" in hd[-1], f"尾两列={hd[-2:]}")
    rt20 = row_text(pg)
    ok(20, "时刻列有值(反/转写入的 now() 戳)", re.search(r"2026-\d\d-\d\d \d\d:\d\d:\d\d", rt20) is not None, f"行={rt20[:150]}")
    cells = pg.locator(".el-table__row", has_text="10000016").first.locator("td").evaluate_all(
        "els => els.map(e => e.textContent.replace(/\\s+/g,' ').trim())")
    a36, a136 = cells[-2] if len(cells) >= 2 else ("?", "?"), cells[-1] if cells else "?"
    ok(20, "⚠️审核日期(时分秒)列恒空=死列(wire SELECT 漏 aae136)", a136 == "" and a36 != "",
       f"经办日期列值「{a36}」 审核日期列值「{a136}」(库内 aae136 已被取消转入盖 now() 非空→/wb/yy/list SELECT 缺 aae136=YyViewController.kt:27-31, 缺陷候选)", "⚠️")

    pg.screenshot(path=f"{SHOT}/g25b_{RUN.replace('/', '_')}_final.png")
    # ══ 步21 控制台 ══
    print(f"\n== 步21 控制台: console_err={len(console_errs)} pageerror={len(errors)} bad_resps={len(bad_resps)} ==")
    for e in console_errs[:8]: print(f"  CONSOLE-ERR: {e}")
    for e in errors[:6]: print(f"  PAGEERROR: {e}")
    for e in bad_resps[:8]: print(f"  HTTP>=400: {e}")
    ok(21, "全程 Console 零红字+零 pageerror+零 HTTP>=400", not console_errs and not errors and not bad_resps,
       f"console={len(console_errs)} pageerror={len(errors)} bad={len(bad_resps)}")

    print(f"\n== g25b 汇总 PASS={NP} FAIL={NF} ==")
    print(f"proc_calls({len(proc_calls)}):")
    for c in proc_calls: print(f"  {c[0]} {c[1]}")
    print(f"proc_resps({len(proc_resps)}):")
    for r in proc_resps: print(f"  {r[0]} {r[1]}")
    b.close()
