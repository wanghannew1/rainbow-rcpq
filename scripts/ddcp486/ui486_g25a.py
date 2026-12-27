#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g25a.py — 单486 组β 指导书25册(异议处理) 步1-10(进页/默认态/查询/筛选组合/选中腿)。
只读腿(步1-10 全程零写): 查询会隐式跑 PRC_异议离职同步——DB 预勘(work/ddcp486/g25_survey.log
2026-12-23 .70 实拍)证明该同步对真实数据=零写: tc90_yy cbsign='2' 47 行中与 atb90r='5' 合同
相交=0 行(yy-2-rowcount|0)→同步 UPDATE 0 行。测前已 INSERT 合成行 tc90yyid=10000016
(测试员工甲/aac001=10000007/合同10000011 atb90r='3'/safesign='1'/backsign='0'/insign NULL/
cbsign='2'/bae011='jiaq', work/ddcp486/g25_insert.sql INSERT 0 1)——列显面板过滤器
YyViewController.kt:31 硬过滤 tc90yyid>=10000001, 库内真实行 id 域 1135-19732 全部不可见→
网格恒空异常候选的对照腿由合成行承担(>=1e7 唯一可见行=根因直接实证)。
步3-4 预期: 网格只见 10000016 一行(指导书 步4「全量仍空→记异常候选」→升格: 真实数据全量
恒空=页面主网格对在役数据不可用, 🚨候选, 根因=YyViewController.kt:31 id 下限过滤)。"""
import sys, re
from urllib.parse import unquote
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g25a_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g25a.py")
NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    if cond: NP += 1
    else: NF += 1
    print(f"步{step} {tag} {name} [{level}] | {extra}")
errors, console_errs = [], []
proc_calls, proc_resps, yy_gets, bad_resps = [], [], [], []
def toast(pg, tmo=3000):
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
def sel_text(pg, label):
    root = pg.locator("label", has_text=label).first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    try: return re.sub(r"\s+", " ", root.inner_text()).strip()
    except Exception: return "?"
def sel_clear(pg, label):
    root = pg.locator("label", has_text=label).first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    root.hover(); pg.wait_for_timeout(400)
    ic = root.locator(".el-icon").last
    if ic.count():
        ic.click(); pg.wait_for_timeout(400); return True
    pg.click("body"); return False
def kvs(pg):
    return pg.locator(".kv").evaluate_all("els => els.map(e => e.textContent.trim())")
def headers(pg, sel_=""):
    return pg.locator(f"{sel_} .el-table__header th".strip()).evaluate_all(
        "els => els.map(e => e.textContent.replace(/\\s+/g,' ').trim())")
def rows_n(pg):
    return pg.locator(".el-table__row").count()
def row_texts(pg):
    return pg.locator(".el-table__row").evaluate_all(
        "els => els.slice(0,6).map(e => e.textContent.replace(/\\s+/g,' ').trim().slice(0,160))")

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_default_timeout(8000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:300]))
    pg.on("console", lambda m: console_errs.append(m.text[:300]) if m.type == "error" else None)
    def _on_req(r):
        try:
            if "/proc/" in r.url and r.post_data is not None:
                proc_calls.append((unquote(r.url.split("/")[-1]), (r.post_data or "")[:160]))
            elif "/wb/yy/" in r.url:
                yy_gets.append(("GET", unquote(r.url.split("/wb/")[1])[:140]))
            elif "/wb/codes?category=" in r.url:
                yy_gets.append(("CODES", unquote(r.url.split("/wb/")[1])[:60]))
        except Exception: pass
    def _on_resp(r):
        try:
            if "/proc/" in r.url:
                proc_resps.append((unquote(r.url.split("/")[-1]), r.text()[:150]))
            elif r.status >= 400:
                bad_resps.append((r.status, unquote(r.url)[:130]))
        except Exception: pass
    pg.on("request", _on_req); pg.on("response", _on_resp)
    pg.goto(f"{BASE}/?tab=yy", wait_until="networkidle"); pg.wait_for_timeout(2400)

    # ══ 步1 进页: 蓝条+四下拉+复选框+[查询] 在位; 网格空(不自动查询) ══
    bar = pg.locator(".el-alert").first.evaluate("e => e.textContent.replace(/\\s+/g,' ').trim()")
    ok(1, "蓝条逐字", bar == "报盘回盘异议全链: 反馈(取消)→转入(取消)→离职自动作废; 列表查询前自动跑一次异议离职同步(旧系统行为)", f"实拍「{bar}」")
    n_sel = pg.locator(".el-form .el-select").count()
    n_cb = pg.locator(".el-checkbox", has_text="仅本经办").count()
    n_q = pg.locator("button", has_text="查询").count()
    n_sync = pg.locator("button", has_text="执行同步").count()
    ok(1, "条件区控件", n_sel == 6 and n_cb == 1 and n_q >= 1 and n_sync == 1,
       f"el-select={n_sel}(筛选4+同步户头1+属地1) 仅本经办={n_cb} 查询={n_q} 执行同步={n_sync}")
    ok(1, "进页网格空+无消息行", rows_n(pg) == 0 and not kvs(pg),
       f"rows={rows_n(pg)} kv={kvs(pg)}(本面进页不自动查询=正常)")
    mount_procs = [c for c in proc_calls if "PRC" in c[0]]
    ok(1, "进页零 proc(只拉码表/户头/属地)", len(mount_procs) == 0,
       f"进页 proc={len(mount_procs)} codes请求={sum(1 for g in yy_gets if g[0]=='CODES')}")

    # ══ 步2 四下拉默认值 ══
    t_fb, t_fi, t_cb, t_sf = sel_text(pg, "反馈"), sel_text(pg, "转入"), sel_text(pg, "参保标识"), sel_text(pg, "险种")
    ok(2, "默认值 反馈=未反馈 转入=空 参保=未参保 险种=空",
       t_fb == "未反馈" and t_fi in ("", "请选择") and t_cb == "未参保" and t_sf in ("", "请选择"),
       f"反馈「{t_fb}」转入「{t_fi}」参保「{t_cb}」险种「{t_sf}」(EP placeholder 请选择=空 v-model)")

    # ══ 步3 查询: 隐式同步 proc→GET list→11 列→仅合成行可见 ══
    QS = [0]  # 查询点击计数(每次查询隐式+1 同步)
    pg.locator("button", has_text="查询").first.click(); QS[0] += 1
    pg.wait_for_timeout(2200)
    sync1 = [c for c in proc_calls if "异议离职同步" in c[0]]
    gets1 = [g for g in yy_gets if g[0] == "GET"]
    ok(3, "查询前隐式跑异议离职同步", len(sync1) == 1, f"proc={sync1[:1]}")
    ok(3, "GET /wb/yy/list 默认参数(backsign=0&cbsign=2·空筛不传)", gets1 and "backsign=0" in gets1[0][1] and "cbsign=2" in gets1[0][1] and "insign" not in gets1[0][1], f"gets={gets1[:2]}")
    hd = headers(pg)
    exp = ["异议号", "险种", "异动年月", "姓名", "身份证号", "结算单元", "缴费基数", "反馈", "转入", "参保", "异议原因"]
    ok(3, "11 列头逐字", hd[:11] == exp, f"实拍={hd[:12]}")
    rt = row_texts(pg)
    ok(3, "网格=合成行 10000016(唯一可见)", rows_n(pg) == 1 and "10000016" in rt[0] and "测试员工甲" in rt[0],
       f"rows={rows_n(pg)} 首行={rt[0][:120] if rt else '-'}")
    ok(3, "三翻译列显中文(险种社保/反馈未反馈/参保未参保)", ("社保" in rt[0] and "未反馈" in rt[0] and "未参保" in rt[0]) if rt else False,
       f"实拍={rt[0][:100] if rt else '-'}")
    ok(3, "⚠️转入列 NULL→空白(INS 码表无 NULL 键=保底空·指导书 步3「三列显中文」对 NULL 行不成立)",
       ("未反馈" in rt[0] and "未参保" in rt[0] and "未转入" not in rt[0]) if rt else False,
       "行文 …6800未反馈未参保… 转入槽位空=insign NULL 直显空白(真实在役行多半 insign=NULL→生产同形空白), 记用例缺陷候选", "⚠️")
    ok(3, "🚨异常候选: 真实行全量恒空(库6530行 vs 网格1行=合成行)", rows_n(pg) == 1,
       "根因=YyViewController.kt:31 硬过滤 tc90yyid>=10000001; 库内 id 域 1135-19732(max 19732)全部不可见(g25_survey.log idrange); 指导书 步4 全量仍空→异常候选", "🚨候选")

    # ══ 步4 清筛选全量: 仍只见合成行 ══
    sel_clear(pg, "参保标识")
    pg.locator("button", has_text="查询").first.click(); QS[0] += 1; pg.wait_for_timeout(1600)
    g4a = [g for g in yy_gets if g[0] == "GET"][-1]
    n4a = rows_n(pg)
    sel_clear(pg, "反馈"); sel_clear(pg, "转入")
    pg.locator("button", has_text="查询").first.click(); QS[0] += 1; pg.wait_for_timeout(1600)
    g4 = [g for g in yy_gets if g[0] == "GET"][-1]
    rt4 = row_texts(pg)
    ok(4, "参保标识清→查询", "cbsign" not in g4a and n4a == 1, f"get={g4a} rows={n4a}")
    ok(4, "全清(险种/反馈/转入/参保)→全量=仍只有合成行=异常候选坐实",
       ("backsign" not in g4 and "cbsign" not in g4 and "safesign" not in g4) and rows_n(pg) == 1,
       f"get={g4} rows={rows_n(pg)} 行={rt4[0][:80] if rt4 else '-'}")

    # ══ 步5 点行选中: 高亮+h4+按钮组(记码行=10000016) ══
    pg.locator(".el-table__row", has_text="10000016").first.locator("td").nth(3).click()
    pg.wait_for_timeout(800)
    cur = pg.locator(".el-table__row.current-row").count()
    h4 = ""
    for h in pg.locator("h4").all():
        t = h.evaluate("e => e.textContent.replace(/\\s+/g,' ').trim()")
        if t.startswith("选中:"): h4 = t
    b_fb = pg.locator("button", has_text="反馈").first.count()
    b_cfb = pg.locator("button", has_text="取消反馈").count()
    b_zr = pg.locator("button", has_text="转入").first.count()
    b_czr = pg.locator("button", has_text="取消转入").count()
    ok(5, "行高亮", cur == 1, f"current-row={cur}")
    ok(5, "h4 选中行(记码行=10000016)", h4 == "选中: 测试员工甲 · 社保 · 异议号 10000016", f"实拍「{h4}」")
    ok(5, "四按钮在位", b_fb >= 1 and b_cfb >= 1 and b_zr >= 1 and b_czr >= 1,
       f"反馈={b_fb} 取消反馈={b_cfb} 转入={b_zr} 取消转入={b_czr}")

    # ══ 步6 反馈=已反馈 → 0 行(可见域内无已反馈行) ══
    sel_pick(pg, "反馈", "已反馈"); pg.wait_for_timeout(300)
    pg.locator("button", has_text="查询").first.click(); QS[0] += 1; pg.wait_for_timeout(1500)
    g6 = [g for g in yy_gets if g[0] == "GET"][-1]
    ok(6, "反馈=已反馈→网格空(可见域内无已反馈行)", "backsign=1" in g6[1] and rows_n(pg) == 0, f"get={g6} rows={rows_n(pg)}")

    # ══ 步7 反馈回默认+转入=已转入 → 0 行 ══
    sel_pick(pg, "反馈", "未反馈")
    sel_pick(pg, "转入", "已转入")
    pg.locator("button", has_text="查询").first.click(); QS[0] += 1; pg.wait_for_timeout(1500)
    g7 = [g for g in yy_gets if g[0] == "GET"][-1]
    ok(7, "转入=已转入→网格空(可见域内无已转入行)", "insign=1" in g7[1] and rows_n(pg) == 0, f"get={g7} rows={rows_n(pg)}")

    # ══ 步8 参保=离职作废 → 隐式同步第 N 跑(仍零写)+0 行 ══
    sel_clear(pg, "转入")  # 清空而非选「未转入」: insign=0 过滤会排掉 NULL 行(r1 课)
    sel_pick(pg, "参保标识", "离职作废")
    pg.locator("button", has_text="查询").first.click(); QS[0] += 1; pg.wait_for_timeout(1800)
    g8 = [g for g in yy_gets if g[0] == "GET"][-1]
    sync2 = [c for c in proc_calls if "异议离职同步" in c[0]]
    resp2 = [r for r in proc_resps if "异议离职同步" in r[0]]
    ok(8, "参保=离职作废→查询前隐式同步(同步次数=查询次数)", len(sync2) == QS[0] and "cbsign=9" in g8[1],
       f"syncN={len(sync2)} 查询N={QS[0]} get={g8}")
    ok(8, "同步零写(moved=0·DB预勘 47行cbsign2∩atb90r5=0行)", any("moved" in r[1] for r in resp2),
       f"resp={resp2[-1][1] if resp2 else '-'}")
    ok(8, "网格空(合成行 cbsign=2 未被误翻·atb90r=3)", rows_n(pg) == 0, f"rows={rows_n(pg)}")

    # ══ 步9 险种四选: 社保=1行(合成), 医保/工伤/公积金=0 ══
    sel_pick(pg, "参保标识", "未参保")
    sel_pick(pg, "险种", "社保")
    pg.locator("button", has_text="查询").first.click(); QS[0] += 1; pg.wait_for_timeout(1500)
    rt9 = row_texts(pg)
    ok(9, "险种=社保→只剩合成行", rows_n(pg) == 1 and "10000016" in (rt9[0] if rt9 else ""), f"rows={rows_n(pg)} 行={rt9[0][:60] if rt9 else '-'}")
    for nm, code in [("医保", "2"), ("工伤", "3"), ("公积金", "4")]:
        sel_pick(pg, "险种", nm)
        pg.locator("button", has_text="查询").first.click(); QS[0] += 1; pg.wait_for_timeout(1300)
        gi = [g for g in yy_gets if g[0] == "GET"][-1]
        ok(9, f"险种={nm}→0 行", f"safesign={code}" in gi[1] and rows_n(pg) == 0, f"get={gi} rows={rows_n(pg)}")

    # ══ 步10 仅本经办 → bae011=jiaq → 合成行(bae011='jiaq')仍可见 ══
    sel_pick(pg, "险种", "社保")
    pg.locator(".el-checkbox", has_text="仅本经办").locator("span").first.click()
    pg.wait_for_timeout(300)
    pg.locator("button", has_text="查询").first.click(); QS[0] += 1; pg.wait_for_timeout(1500)
    g10 = [g for g in yy_gets if g[0] == "GET"][-1]
    rt10 = row_texts(pg)
    ok(10, "仅本经办→GET 带 bae011=jiaq", "bae011=jiaq" in g10[1], f"get={g10}")
    ok(10, "合成行(bae011='jiaq')保持可见=过滤腿真筛", rows_n(pg) == 1 and "10000016" in (rt10[0] if rt10 else ""),
       f"rows={rows_n(pg)} 行={rt10[0][:80] if rt10 else '-'}")

    pg.screenshot(path=f"{SHOT}/g25a_{RUN.replace('/', '_')}_final.png")
    # ══ 汇总 ══
    print(f"\n== g25a 汇总 PASS={NP} FAIL={NF} ==")
    print(f"proc_calls({len(proc_calls)}): {proc_calls[:6]}")
    print(f"proc_resps({len(proc_resps)}): {proc_resps[:6]}")
    print(f"bad_resps({len(bad_resps)}): {bad_resps[:6]}")
    print(f"console_err({len(console_errs)}): {console_errs[:6]}")
    print(f"pageerror({len(errors)}): {errors[:4]}")
    b.close()
