#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui409w2.py — 单409 子波2 UI 探针(H tc94 细项双弹窗 / I 全部通过 / J 险金计算器+导出应发花名册 / L 工资细项调整 UI)。
缺口权威=406/408 签收三账; 旧锚回源实文 file:line (tddg_cont :300-360 / tddg_dialog_salarydetail :158,169-231 /
tddc_dialog_import :285-400 / tddc_dialog_salarydetail :224 / tdda_cont :28-135 / tdda_dialog_mod / tdda_dialog_salaryset /
tddag_cont :24-47 / tddd_cont :292-328)。
夹具域: tc93 显式键 990050401-990050404 / tc94 990050411-990050413 · 单元 37182(长春博众)·月 202001·次第 1
(AA99 窗口 201701-202001·基线 round(2010*0.8,2)=1608·(37182,ae001=202001) 零实行批始 FAIL-FAST 实证)。
J-d/险金计算器正腿单元 37427(汪清满台城·tc90/tc93/tc94/tc01 全零=零副作用面)。
L 腿单元 37522(腾达体育 atb900=58542·aa90 零占用·save 34 行→改 1→解绑自清全链)。
零误伤守卫: aa90 37182==14 不动 / (37182,202001) 清后零残 / 37427 全表零痕 / marker probe409w2 零残 /
  tc94 209912 零痕(远期锚·单515 勘形·旧锚 202612 当期被 sync 每晨重灌退役)。
单517 勘形: 丁夹具三期列(atc931/atc932/aae001)=动态现年+12(YEAR12·2026 取值=202612 与旧字面
  逐值等价·2027 起门仍火=拆现年时炸弹·时限 2026-12-31·salary.js 三站零触碰)。
  ⚠跨年临界备案(非阻塞): 12-31 23:5x 起跑跨 00:00 时夹具年(INSERT 求值)与门年(api.YMD
  运行时)可差一→跑批勿跨年临界起跑。
跑法: cd /home/ubuntu/github/rainbow-rcpq && timeout 900 python3 -u scripts/ddcp409/ui409w2.py [BASE] [RUN] [PGMODE] 2>&1 | tee work/ddcp409/ui409w2_local_runN.log
  BASE   默认 http://localhost:8080 ; .70 实弹: http://172.16.0.70:18080
  PGMODE local | ssh70   (DB 断言通道: 本地 psql 直连 / ssh vodserver@172.16.0.70 psql)
(403 课: playwright 探针护栏仅 timeout+tee+PIPESTATUS·勿 -I 勿 ulimit)。"""
import json, re, shlex, subprocess, sys, time, urllib.parse
from datetime import datetime
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"
DSN = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
SSH = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "vodserver@172.16.0.70"]
MARK = "probe409w2"
K93A, K93B, K93C, K93D = 990050402, 990050403, 990050401, 990050404
K94YF, K94KK, K94SH = 990050411, 990050412, 990050413
UNIT, UNIT_JD, UNIT_L = 37182, 37427, 37522
MON, MON_J = "202001", "202611"
# 单517(桥 todo 20261225-517·f9 回执563 立案·时限 2026-12-31): 丁夹具期动态现年+12(E 腿
# 现年时炸弹拆弹)——salary.js :737/:770/:821 查重门 year=api.YMD.slice(0,4) 现年运行时锚
# 零触碰=正确业务行为; 夹具 202612 硬编码 2027-01-01 起 year≠2026 门不火 E1 FAIL+confirm
# 级联废跑。2026 年内取值=202612 与旧字面逐值等价(本跑即等价性铁证)。
YEAR12 = int(f"{datetime.now().year}12")
NP, NF = 0, 0

def psql_args(q):
    if PGMODE == "ssh70":
        # 远端整命令须单 argv + shlex.quote——ssh 空格拼接多 argv 会把 SQL 拆词 (405 run70-1 废跑课)
        return SSH + ["PGPASSWORD=rcpq_dev psql -h localhost -U rcpq -d rainbow_rcpq -tAc " + shlex.quote(q)]
    return ["psql", DSN, "-tAc", q]

def sql(q):
    r = subprocess.run(psql_args(q), capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        print(f"SQL-ERR: {r.stderr[:200]} :: {q[:120]}")
    return r.stdout.strip()

def chk(name, cond, extra=""):
    global NP, NF
    NP += 1
    if cond:
        print(f"PASS {name}")
    else:
        NF += 1
        print(f"FAIL {name} :: {extra}")

def snap():
    out = {}
    for s in ("seq_tc93_atc930", "seq_tc94_atc940", "seq_aa90_aaa900"):
        v = sql(f"SELECT last_value FROM {s}")
        out[s] = v if v else "NULL"
    out["audit"] = sql("SELECT COUNT(1) FROM wb_audit_log WHERE action NOT LIKE 'auth:%'")  # 单585 改④: 排除登录腿 auth 行(登录留痕非业务写腿·Δ 互恰=业务 POST 数)
    return out

def fix():
    # ── FIX 门两段序①: 非我族占用 FAIL-FAST 检(409 子波1 恒行) ──
    gates = [
        ("tc93 显式键空域", sql(f"SELECT COUNT(1) FROM tc93 WHERE atc930 IN ({K93A},{K93B},{K93C},{K93D})") == "0"),
        ("tc94 显式键空域", sql(f"SELECT COUNT(1) FROM tc94 WHERE atc940 IN ({K94YF},{K94KK},{K94SH})") == "0"),
        ("(37182,ae001=202001) 零实行", sql(f"SELECT COUNT(1) FROM tc93 WHERE atb930={UNIT} AND aae001={MON}") == "0"),
        ("tc94 (37182,202001) 零残", sql(f"SELECT COUNT(1) FROM tc94 WHERE atb930={UNIT} AND atc931={MON}") == "0"),
        ("aa90 37522 零占用", sql(f"SELECT COUNT(1) FROM aa90 WHERE atb930={UNIT_L}") == "0"),
        ("aa90 37182 基线=14", sql(f"SELECT COUNT(1) FROM aa90 WHERE atb930={UNIT}") == "14"),
        ("37427 tc90 零人", sql(f"SELECT COUNT(1) FROM tc90 WHERE atb930={UNIT_JD}") == "0"),
        ("37427 tc93/tc94/tc01 零痕",
         sql(f"SELECT COUNT(1) FROM tc93 WHERE atb930={UNIT_JD}") +
         sql(f"SELECT COUNT(1) FROM tc94 WHERE atb930={UNIT_JD}") +
         sql(f"SELECT COUNT(1) FROM tc01 WHERE atb930={UNIT_JD}") == "000"),
        ("37182 202611 确认行在(J-c 门)", int(sql(
            f"SELECT COUNT(1) FROM tc93 WHERE atb930={UNIT} AND aae214='1' AND atc931={MON_J} AND atc937='1'")) > 0),
        ("AA99 窗口行在(aaa992=2010)", sql("SELECT COUNT(1) FROM aa99 WHERE aaa991='1' AND aaa996<=202001 AND aaa997>=202001") == "1"),
        ("70606 韩东双在册(37182)", sql("SELECT COUNT(1) FROM tc90 WHERE atc900=70606 AND atb930=37182") == "1"),
        ("70606 当年年终奖零行(查重前置)", sql("SELECT COUNT(1) FROM tc93 WHERE atc900=70606 AND atc93k>0 AND aae001::text LIKE '2026%'") == "0"),
        ("marker 零残", sql(f"SELECT COUNT(1) FROM tc93 WHERE aac003 LIKE '{MARK}%'") == "0"),
    ]
    bad = [n for n, ok in gates if not ok]
    if bad:
        print(f"FIX-ABORT 非我族占用/前置不满足: {bad}")
        sys.exit(2)
    # ── FIX 门②: 我族 marker 重入自清(废跑兜底) ──
    sql(f"DELETE FROM tc94 WHERE atc940 IN ({K94YF},{K94KK},{K94SH}) OR atc930 IN ({K93A},{K93B},{K93C},{K93D})")
    sql(f"DELETE FROM tc93 WHERE atc930 IN ({K93A},{K93B},{K93C},{K93D}) OR aac003 LIKE '{MARK}%'")
    sql(f"DELETE FROM aa90 WHERE atb930={UNIT_L} AND aae011 IN (SELECT aae011 FROM aa90 WHERE atb930={UNIT_L})")
    # ── 夹具: tc93 A(过审面 99999)/B(低 100·atc93l NULL)/C(H 宿主) · tc94 岗位工资500/养老200/税后项50 ──
    for k, nm, aa in ((K93A, "甲", "99999"), (K93B, "乙", "100"), (K93C, "丙", "NULL")):
        sql(f"INSERT INTO tc93 (atc930, atb900, atc900, atb930, aac003, atc931, atc932, aae001, atc937, "
            f"atc93aa, atc93p, aae013) VALUES ({k}, 58202, 70606, {UNIT}, '{MARK}{nm}', {MON}, {MON}, {MON}, "
            f"'1', {aa}, '1', '{MARK}')")
    sql(f"INSERT INTO tc94 (atc940, atc930, aaa901, aaa902, atc941, atc931, atc932, atc937, atb930) VALUES "
        f"({K94YF}, {K93C}, '1', '岗位工资', 500, {MON}, {MON}, '1', {UNIT})")
    sql(f"INSERT INTO tc94 (atc940, atc930, aaa901, aaa902, atc941, atc931, atc932, atc937, atb930) VALUES "
        f"({K94KK}, {K93C}, '2', '养老保险', 200, {MON}, {MON}, '1', {UNIT})")
    sql(f"INSERT INTO tc94 (atc940, atc930, aaa901, aaa902, atc941, atc931, atc932, atc937, atb930) VALUES "
        f"({K94SH}, {K93C}, '9', '税后项', 50, {MON}, {MON}, '1', {UNIT})")
    n93 = sql(f"SELECT COUNT(1) FROM tc93 WHERE atc930 IN ({K93A},{K93B},{K93C})")
    n94 = sql(f"SELECT COUNT(1) FROM tc94 WHERE atc940 IN ({K94YF},{K94KK},{K94SH})")
    chk("FIX tc93 三行/tc94 三行在", n93 == "3" and n94 == "3", f"n93={n93} n94={n94}")

def unfix():
    sql(f"DELETE FROM tc94 WHERE atc940 IN ({K94YF},{K94KK},{K94SH}) OR atc930 IN ({K93A},{K93B},{K93C},{K93D})")
    sql(f"DELETE FROM tc93 WHERE atc930 IN ({K93A},{K93B},{K93C},{K93D}) OR aac003 LIKE '{MARK}%'")
    res = sql(f"SELECT COUNT(1) FROM tc93 WHERE atc930 IN ({K93A},{K93B},{K93C},{K93D}) OR aac003 LIKE '{MARK}%'") + "|" + \
          sql(f"SELECT COUNT(1) FROM tc94 WHERE atc940 IN ({K94YF},{K94KK},{K94SH}) OR atc930 IN ({K93A},{K93B},{K93C},{K93D})")
    print(f"S9 ui 清场残(tc93|tc94)={res} (须 0|0)")
    return res == "0|0"

def guards():
    g = [
        ("G1 (37182,202001) 零残", sql(f"SELECT COUNT(1) FROM tc93 WHERE atb930={UNIT} AND aae001={MON}")),
        ("G2 aa90 37182 仍=14", sql(f"SELECT COUNT(1) FROM aa90 WHERE atb930={UNIT}")),
        ("G3 37427 tc93/tc94/tc01 零痕",
         sql(f"SELECT COUNT(1) FROM tc93 WHERE atb930={UNIT_JD}") + sql(f"SELECT COUNT(1) FROM tc94 WHERE atb930={UNIT_JD}") + sql(f"SELECT COUNT(1) FROM tc01 WHERE atb930={UNIT_JD}")),
        ("G4 marker 零残", sql(f"SELECT COUNT(1) FROM tc93 WHERE aac003 LIKE '{MARK}%'")),
        # 单515 勘形(桥 todo 20261225-515·f9 裁定=期锚改远期案·marker 收窄不采): 旧锚 202612=
        # 探针 authored 时当期·本地 crontab sync 每晨全表重灌 tc94 真实台账(实拍 11746 行
        # @37182·TC94 read=2324372)破零痕语义(回执 558-562 G5 族四证)→期锚改远期 209912
        # (sync 永不灌·双端零基线实拍)=零痕守恒语义复活。丁夹具期单517 勘形=动态现年+12
        # (YEAR12·守卫宜远期与夹具须现年解耦且反向约束·查重门 salary.js 现年锚零触碰)。
        ("G5 tc94 209912 零痕(远期锚·单515)", sql(f"SELECT COUNT(1) FROM tc94 WHERE atc931=209912 AND atb930={UNIT}")),
    ]
    ok = True
    for n, v in g:
        want = "14" if n == "G2 aa90 37182 仍=14" else ("000" if n == "G3 37427 tc93/tc94/tc01 零痕" else "0")
        if v != want:
            ok = False
            print(f"GUARD-FAIL {n} = {v} (须 {want})")
        else:
            print(f"GUARD-OK {n} = {v}")
    return ok

def toast_snap(pg):
    # run2 课: before 快照必须在触发动作之前拍(click 返回与首拍之间 toast 已渲染=旧态误吞)
    # run8 课: 返回 list 计数形——页面加载门 toast(dag 必录门 load 即弹)与点击 toast 同文案时,
    # set 排除制把新 toast 永久误吞; 改计数比较(新 toast 数>before 同文数=新)
    return list(pg.locator(".el-message").all_inner_texts())

def wait_msg(pg, want, before=None, tmo=9000):
    b = sum(1 for t in (before or []) if want in t)
    end = time.time() + tmo / 1000
    while time.time() < end:
        ts = pg.locator(".el-message").all_inner_texts()
        if sum(1 for t in ts if want in t) > b:
            return True
        pg.wait_for_timeout(300)
    return False

def box_wait(pg, tmo=9000):
    end = time.time() + tmo / 1000
    while time.time() < end:
        if pg.locator(".el-message-box:visible").count() >= 1:
            return True
        pg.wait_for_timeout(250)
    return False

def box_wait_msg(pg, want, tmo=9000):
    # run8 课(J17): confirm 仍在场的过渡期 box_wait 即真→读到旧框文本; 改等指定文本
    end = time.time() + tmo / 1000
    while time.time() < end:
        if pg.locator(".el-message-box:visible").count():
            try:
                if want in box_msg(pg):
                    return True
            except Exception:
                pass
        pg.wait_for_timeout(300)
    return False

def box_msg(pg):
    return pg.locator(".el-message-box:visible .el-message-box__message").first.inner_text().strip()

def box_title(pg):
    return pg.locator(".el-message-box:visible .el-message-box__title").first.inner_text().strip()

def box_click(pg, txt):
    pg.locator(".el-message-box:visible").get_by_role("button", name=txt).click()

def dlg(pg):
    return pg.locator(".el-dialog:visible")

def dlg_open(pg, tmo=8000):
    end = time.time() + tmo / 1000
    while time.time() < end:
        if pg.locator(".el-dialog:visible").count() >= 1:
            return True
        pg.wait_for_timeout(250)
    return False

def pick_unit(pg, scope, text):
    scope.locator(".el-select").first.click()
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=text).first.click()
    pg.wait_for_timeout(300)

def pick_month(pg, scope, label, val):
    # 405 run2 课: 内层 input fill 覆写(dashed 显示形 YYYY-MM)+Enter 提交, 勿 click+type 撞现值解析漂移
    inp = scope.locator(f".el-form-item:has-text('{label}')").locator("input").first
    inp.click()
    pg.wait_for_timeout(200)
    inp.fill(val[:4] + "-" + val[4:])
    pg.wait_for_timeout(200)
    pg.keyboard.press("Enter")
    pg.wait_for_timeout(300)

def click_row_checkbox(pg, pane, marker, want=None):
    row = pane.locator("tbody tr", has_text=marker).first
    cb = row.locator(".el-checkbox").first
    # .70 run70-1 课: reload 响应未落地时旧 DOM 勾选仍在→盲点=反选→sel 空撞门;
    # run70-2 课: 无状态幂等会把「反选复位」也跳过(乙残留选中→C1 开弹窗而非撞门);
    # 终形=显式目标态: want=None 翻转勾上, 反选复位显式 want=False
    checked = "is-checked" in (cb.get_attribute("class") or "")
    if want is None:
        want = True
    if checked != want:
        cb.click()
    pg.wait_for_timeout(400)

def tddg_reload(pg, pane):
    # .70 run70-1 课: 旧 DOM 也满足 ≥3 MARK 行=reload 未落地即返回→后续选行点在陈旧网格上;
    # 改 expect_response 等 REQ-tddd_dialog_compute-tc93Store-Q(GET) 落地再等行渲染
    with pg.expect_response(
            lambda r: "REQ-tddd_dialog_compute-tc93Store-Q" in urllib.parse.unquote(r.url)
            and r.request.method == "GET", timeout=15000):
        pane.get_by_role("button", name="刷新工资行").click()
    end = time.time() + 10
    while time.time() < end:
        if pane.locator("tbody tr", has_text=MARK).count() >= 3:
            pg.wait_for_timeout(300)
            return True
        pg.wait_for_timeout(300)
    return False

posts_pass, posts_calc, posts_exp = [], [], []
posts_xm, posts_xmw, posts_xmd = [], [], []
posts_daset, posts_damod, posts_unbind = [], [], []
errs, badresp = [], []

def uurl(u):
    return urllib.parse.unquote(u)

pre_snap = {}
clean = True

try:
    pre_snap = snap()
    audit0 = int(pre_snap["audit"])
    fix()

    with sync_playwright() as pw:
        br = pw.chromium.launch()
        pg = br.new_context(accept_downloads=True, viewport={"width": 1600, "height": 1100}).new_page()
        __import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
        bauth.bpage(pg, BASE)  # 单585 改④: 登录腿(context 注 cookie·守卫开罐形)
        # 单591 套内换装件(585 ui397 K 段 canonical 形·主轨=jiaq A-H 数据锚=经办域 jiaq 行):
        #   I/J 段切 zhanghsh 轨——fees 页∈领导页组(/auth/me 双拍 2027-01-01: jiaq 19 页无
        #   fees·zhanghsh 26 页含 fees), 575 越权 tab 拒卡后 jiaq 深链 ?tab=fees&sub=dag 不渲染
        #   →w2 I/J 25 断言哑死(585 落地后电池双端 54/0 clean=False 实拍·12-28 匿名时代 79/0
        #   =存量随动非 591 引入)。J 段毕换回主轨, 换装下一 goto 生效。凭据 env RCPQ575_PW 零落盘。
        JID_MAIN = next(c["value"] for c in pg.context.cookies(BASE) if c["name"] == "JSESSIONID")
        JID_ZH = bauth.login_cookie(BASE, "zhanghsh")
        def _swap591(jid):
            pg.context.add_cookies([{"name": "JSESSIONID", "value": jid, "url": BASE}])
        pg.add_init_script("window.localStorage.setItem('rcpq_menu_mode','legacy');"
                           "window.addEventListener('unhandledrejection', function(e) {"
                           " console.error('UNHANDLED-REJECTION: ' + ((e.reason && e.reason.message) || e.reason)); });")
        pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:160]))
        pg.on("console", lambda m: errs.append("console: " + m.text[:160])
              if re.search(r"not defined|Cannot read|is not a function|(undefined|null)[^.]*properties", m.text) else None)
        pg.on("response", lambda r: badresp.append(f"{r.status} {uurl(r.url)[-90:]}")
              if r.status >= 400 and any(x in uurl(r.url) for x in ("/proc/", "/interaction/", "/wb/", "/codes")) else None)

        def cap_proc(key, lst):
            pg.on("request", lambda r, k=key, l=lst: l.append((uurl(r.url), r.post_data))
                  if r.method == "POST" and k in uurl(r.url) else None)
        cap_proc("TC93_PASS", posts_pass)
        cap_proc("险金计算器", posts_calc)
        cap_proc("工资名册导出保存", posts_exp)
        cap_proc("REQ-c2b5c56e", posts_xm)
        cap_proc("REQ-tddg_cont-U", posts_xmw)
        cap_proc("REQ-tddc_dialog_import-tc94Store-Save", posts_xmd)
        cap_proc("REQ-tdda_dialog_salsryset-aa90Store-Update", posts_daset)
        cap_proc("REQ-491c60023d8c4d39bb23633b9c15786a", posts_damod)
        pg.on("request", lambda r: posts_unbind.append((uurl(r.url), r.post_data))
              if r.method == "POST" and uurl(r.url).split("?")[0].endswith("REQ-tdda_dialog_mod-aa90Store-U") else None)

        # ═══ A: tddg 页签装载(3 夹具行) ═══
        pg.goto(f"{BASE}/?tab=salary&sub=tddg", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(800)
        pane = pg.locator("#pane-tddg")
        pick_unit(pg, pane, "37182")
        pick_month(pg, pane, "费用年月", MON)
        chk("A1 刷新后三夹具行在", tddg_reload(pg, pane))
        for key, nm in (("A2a 全部通过", "全部通过"), ("A2b 细项调整", "细项调整"), ("A2c 细项工资维护", "细项工资维护")):
            chk(key + " 键在", pane.get_by_role("button", name=nm).count() >= 1)

        # ═══ B: tddgPass 80% 硬门(随修: 旧 :263-266 verbatim) ═══
        click_row_checkbox(pg, pane, "乙")
        bs = toast_snap(pg)
        pane.get_by_role("button", name="审核通过", exact=True).click()
        chk("B1 80% 门 toast verbatim", wait_msg(pg, "工资总额不能小于最低工资的80%!", bs),
            f"msg={pg.locator('.el-message').all_inner_texts()}")
        chk("B2 门拦零 POST", len(posts_pass) == 0, f"n={len(posts_pass)}")
        click_row_checkbox(pg, pane, "乙", want=False)  # 反选复位(显式目标态)

        # ═══ C: H① 细项调整(tddg 8 组·写回 tddg_cont :300-360) ═══
        bs = toast_snap(pg)
        pane.get_by_role("button", name="细项调整").click()
        chk("C1 空选门 verbatim(旧 :300/:331)", wait_msg(pg, "请选择一条工资名册信息！", bs)
            and dlg(pg).count() == 0)
        click_row_checkbox(pg, pane, "丙")
        pane.get_by_role("button", name="细项调整").click()
        chk("C2 弹窗开·标题 verbatim(旧 :309)", dlg_open(pg) and
            "细项工资维护" in dlg(pg).locator(".el-dialog__title").first.inner_text())
        tabs = dlg(pg).locator(".el-tabs__item").all_inner_texts()
        chk("C3 8 页签序 verbatim(旧 jsp 页签序)", [t.strip() for t in tabs] ==
            ["应发工资", "扣款", "补发", "免税", "年终奖", "事假", "病假", "经济补偿金"], f"tabs={tabs}")
        yf_row = dlg(pg).locator("tbody tr", has_text="岗位工资").first
        chk("C4 yf 行预填=500(夹具)", yf_row.locator("input").first.input_value() == "500",
            f"got={yf_row.locator('input').first.input_value()!r}")
        yf_row.locator("input").first.click()
        pg.keyboard.press("Control+a")
        pg.keyboard.type("777")
        pg.keyboard.press("Enter")
        pg.wait_for_timeout(400)
        dlg(pg).get_by_role("button", name="保存").click()
        chk("C5 保存弹窗「保存成功」无叹号(旧 :355)", box_wait(pg) and box_msg(pg) == "保存成功",
            f"got={box_msg(pg) if pg.locator('.el-message-box:visible').count() else 'NOBOX'!r}")
        chk("C6 弹窗不关(旧同款·不关)", dlg(pg).count() == 1)
        chk("C7 tc94 POST 恰 1·载荷 777", len(posts_xm) == 1 and
            json.loads(posts_xm[0][1])["rows"][0].get("atc941") == 777, f"n={len(posts_xm)}")
        ok_w = len(posts_xmw) == 1
        wpl = json.loads(posts_xmw[0][1])["rows"][0] if ok_w else {}
        chk("C8 写回载荷 sums/strs(旧 :329-340 RAW+str)",
            str(wpl.get("atc930")) == str(K93C) and wpl.get("atc933") == 777 and wpl.get("atc934") == 200
            and wpl.get("atc938") == "岗位工资：777" and wpl.get("atc939") == "养老保险：200",
            f"pl={str(wpl)[:220]}")
        db = sql(f"SELECT atc941 FROM tc94 WHERE atc940={K94YF}")
        chk("C9 DB tc94=777.00(12,2)", db == "777.00", f"got={db}")
        db = sql(f"SELECT atc933, atc934, atc938, atc939, COALESCE(atc93a,'') FROM tc93 WHERE atc930={K93C}")
        chk("C10 DB 写回面", db == "777.00|200.00|岗位工资：777|养老保险：200|", f"got={db!r}")
        box_click(pg, "确定")  # C5 的 alert 须先确认——message-box 遮罩拦截后续点击(run3 课)
        pg.wait_for_timeout(400)
        dlg(pg).get_by_role("button", name="关闭", exact=True).click()
        pg.wait_for_timeout(500)
        chk("C11 存后关闭直关(dirty 已复位)", dlg(pg).count() == 0)
        chk("C12 重查刷新(网格 reload)", tddg_reload(pg, pane))

        # ═══ D: H② 细项工资维护(dc 链 12 组·公式 :358-373) ═══
        bs = toast_snap(pg)
        pane.get_by_role("button", name="细项工资维护").click()
        chk("D1 空选门 verbatim(旧 :294/:389)", wait_msg(pg, "请选择一条工资名册信息！", bs) and dlg(pg).count() == 0)
        click_row_checkbox(pg, pane, "丙")
        pane.get_by_role("button", name="细项工资维护").click()
        chk("D2 弹窗开 12 页签(jbgz 首)", dlg_open(pg) and
            [t.strip() for t in dlg(pg).locator(".el-tabs__item").all_inner_texts()] ==
            ["基本工资", "应发工资", "扣款", "补发", "免税", "年终奖", "事假", "病假", "经济补偿金",
             "税后扣除费用", "返还单位", "个人交纳"],
            f"tabs={dlg(pg).locator('.el-tabs__item').all_inner_texts()}")
        jbx = dlg(pg).locator(".el-form-item", has_text="基本工资").locator("input").first
        chk("D3 jbgz 预填空(C.atc93x NULL)", jbx.input_value() == "", f"got={jbx.input_value()!r}")
        dlg(pg).locator(".el-tabs__item", has_text="税后扣除费用").click()
        pg.wait_for_timeout(400)
        sh_row = dlg(pg).locator("tbody tr", has_text="税后项").first
        chk("D4 sh 组行预填=50(夹具)", sh_row.locator("input").first.input_value() == "50",
            f"got={sh_row.locator('input').first.input_value()!r}")
        dlg(pg).locator(".el-tabs__item", has_text="基本工资").click()
        pg.wait_for_timeout(400)
        jbx.click()
        pg.keyboard.press("Control+a")
        pg.keyboard.type("3000")
        pg.keyboard.press("Enter")
        pg.wait_for_timeout(400)
        dlg(pg).get_by_role("button", name="关闭", exact=True).click()
        pg.wait_for_timeout(500)
        chk("D5 dirty 确认框 verbatim(旧 doClose)", box_wait(pg) and
            box_msg(pg) == "页面数据有更改，是否确认关闭页面。", f"got={box_msg(pg)!r}")
        box_click(pg, "取消")
        pg.wait_for_timeout(400)
        chk("D6 取消支弹窗仍在", dlg(pg).count() == 1)
        dlg(pg).get_by_role("button", name="保存").click()
        chk("D7 保存弹窗「保存成功」", box_wait(pg) and box_msg(pg) == "保存成功", f"got={box_msg(pg)!r}")
        box_click(pg, "确定")
        ok_x = len(posts_xmd) == 1
        xpl = json.loads(posts_xmd[0][1]) if ok_x else {}
        xrow = (xpl.get("rows") or [{}])[0]
        chk("D8 写回载荷 atc93p='1'+store tmp(旧 :331/:374)",
            xpl.get("store") == "tc93Store_tmp" and xrow.get("atc93p") == "1", f"pl={str(xpl)[:160]}")
        chk("D9 载荷 atc93x=3000+atc93aa=3627.00(公式 :358-373)",
            xrow.get("atc93x") == 3000 and xrow.get("atc93aa") == "3627.00"
            and xrow.get("atc93z3") == 50 and xrow.get("atc93z4") == "税后项：50",
            f"pl={ {k: xrow.get(k) for k in ('atc93x','atc93aa','atc93z3','atc93z4')} }")
        db = sql(f"SELECT atc93x, atc93aa, atc93z3, atc93z4, atc93p FROM tc93 WHERE atc930={K93C}")
        chk("D10 DB 公式落库 3000.00|3627.00|50.00|税后项：50|1", db == "3000.00|3627.00|50.00|税后项：50|1", f"got={db!r}")
        pg.wait_for_timeout(400)
        dlg(pg).get_by_role("button", name="关闭", exact=True).click()
        pg.wait_for_timeout(500)
        chk("D11 存后关闭直关", dlg(pg).count() == 0)
        chk("D12 重查刷新", tddg_reload(pg, pane))

        # ═══ E: tddgPass 年终奖查重门(旧 :36-40 同族) ═══
        sql(f"UPDATE tc93 SET atc93k=500 WHERE atc930={K93A}")
        # 单517: 三期列=动态现年+12(YEAR12·修前硬编码 202612 三处——现年时炸弹·2027 起门不火)
        sql(f"INSERT INTO tc93 (atc930, atb900, atc900, atb930, aac003, atc931, atc932, aae001, atc937, "
            f"atc93aa, atc93k, atc93p, aae013) VALUES ({K93D}, 58202, 70606, {UNIT}, '{MARK}丁', {YEAR12}, "
            f"{YEAR12}, {YEAR12}, '1', 1, 100, '1', '{MARK}')")
        tddg_reload(pg, pane)
        click_row_checkbox(pg, pane, "甲")
        bs = toast_snap(pg)
        pane.get_by_role("button", name="审核通过", exact=True).click()
        chk("E1 查重门 toast verbatim", wait_msg(pg, "年终奖一年度只能发放一次!", bs),
            f"msg={pg.locator('.el-message').all_inner_texts()}")
        chk("E2 门拦零 POST", len(posts_pass) == 0, f"n={len(posts_pass)}")
        sql(f"DELETE FROM tc93 WHERE atc930={K93D}")
        sql(f"UPDATE tc93 SET atc93k=NULL WHERE atc930={K93A}")
        tddg_reload(pg, pane)

        # ═══ F: I 全部通过(doAllPass :91-175·跳过谓词 tddgAjax :59-86) ═══
        pane.get_by_role("button", name="全部通过").click()
        chk("F1 confirm 文案 verbatim(旧 :110-135)", box_wait(pg) and
            box_msg(pg) == "工资总额小于最低工资标准80%的人员将被跳过，确认审核通过？" and
            box_title(pg) == "提示信息", f"got={box_msg(pg)!r}/{box_title(pg)!r}")
        box_click(pg, "取消")
        pg.wait_for_timeout(500)
        chk("F2 取消支零 POST(旧 :110-135 静默)", len(posts_pass) == 0, f"n={len(posts_pass)}")
        pane.get_by_role("button", name="全部通过").click()
        box_wait(pg)
        bs = toast_snap(pg)
        box_click(pg, "确定")
        chk("F3 toast verbatim(旧 :131/:159)", wait_msg(pg, "审核通过保存成功!", bs))
        ok_p = len(posts_pass) == 1
        ppl = json.loads(posts_pass[0][1]) if ok_p else {}
        chk("F4 POST atc930=跳过乙{甲,丙}(tddgAjax :59-86 同构)",
            sorted(str(ppl.get("atc930", "")).split(",")) == sorted([str(K93A), str(K93C)]),
            f"got={ppl.get('atc930')!r}")
        chk("F5 POST atc932=202001+aae011 经办印记(operAae)",
            ppl.get("atc932") == MON and bool(ppl.get("aae011")), f"pl={str(ppl)[:160]}")
        db = sql(f"SELECT atc93p FROM tc93 WHERE atc930 IN ({K93A},{K93B},{K93C}) ORDER BY atc930")
        chk("F6 DB 三行翻'0'(salaryComputeSh WHERE aae001+atb930 整月面=忠实)", db.replace("\n", "|") == "0|0|0", f"got={db!r}")
        db = sql(f"SELECT COUNT(1) FROM tc93 WHERE atc930 IN ({K93A},{K93B},{K93C}) "
                 "AND aae211 IS NOT NULL AND aae217 IS NOT NULL AND aae219 IS NOT NULL "
                 "AND aae220 IS NOT NULL AND aae222 IS NOT NULL AND aae236 IS NOT NULL")
        chk("F7 经办五件+aae236 三行全印记", db == "3", f"got={db}")
        bs = toast_snap(pg)
        pane.get_by_role("button", name="全部通过").click()
        chk("F8 复点空门「无可操作数据!」(旧 :169-171)", wait_msg(pg, "无可操作数据!", bs))

        # ═══ G: tddgPass 正腿(随修全链) ═══
        click_row_checkbox(pg, pane, "甲")
        pane.get_by_role("button", name="审核通过", exact=True).click()
        chk("G1 confirm 文案(随修窗)", box_wait(pg) and "审核通过 1 行" in box_msg(pg), f"got={box_msg(pg)!r}")
        bs = toast_snap(pg)
        box_click(pg, "确定")
        chk("G2 toast 审核通过完成", wait_msg(pg, "审核通过完成", bs))
        chk("G3 POST 恰第 2 笔·atc930=甲", len(posts_pass) == 2 and
            str(json.loads(posts_pass[1][1]).get("atc930")) == str(K93A),
            f"n={len(posts_pass)}")
        db = sql(f"SELECT atc93p, aae236 IS NOT NULL FROM tc93 WHERE atc930={K93A}")
        chk("G4 DB 甲 atc93p='0'+印记", db == "0|t", f"got={db!r}")

        # ═══ H: J② 导出应发花名册(tddd_cont :292-328) ═══
        pg.goto(f"{BASE}/?tab=salary&sub=check", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(800)
        ck = pg.locator("#pane-check")
        bs = toast_snap(pg)
        ck.get_by_role("button", name="导出应发花名册").click()
        chk("H1 空单元门「没有可操作的数据」(旧 :293-295 无叹号)", wait_msg(pg, "没有可操作的数据", bs))
        pick_unit(pg, ck, "37182")
        mth = ck.locator(".el-form-item", has_text="费用年月").locator("input").first
        mth.click()
        pg.wait_for_timeout(200)
        mth.fill("")
        ck.locator(".el-form-item").first.locator("label").click()  # blur 解析空(check 页签内无嵌套 el-tabs·run5 课)
        pg.wait_for_timeout(500)
        bs = toast_snap(pg)
        ck.get_by_role("button", name="导出应发花名册").click()
        chk("H2 月形门 verbatim(:43-:130 文案族)", wait_msg(pg, "请正确输入工资所属年月信息，例如201101！", bs))
        pick_month(pg, ck, "费用年月", MON_J)
        ck.get_by_role("button", name="导出应发花名册").click()
        chk("H3 已确认门 alert verbatim(proc :852-874)", box_wait(pg) and
            box_msg(pg) == "当月工资表已经确认，无法重新导出工资", f"got={box_msg(pg) if pg.locator('.el-message-box:visible').count() else 'NOBOX'!r}")
        box_click(pg, "确定")
        chk("H4 门支 POST 载荷 isall='0'", len(posts_exp) == 1 and
            json.loads(posts_exp[0][1]).get("isall") == "0" and
            json.loads(posts_exp[0][1]).get("atc931") == MON_J, f"n={len(posts_exp)}")
        db = sql(f"SELECT COUNT(1) FROM tc93 WHERE atb930={UNIT} AND aae214='1' AND atc931={MON_J}")
        chk("H5 门支零副作用(确认行仍在)", int(db) >= 847, f"got={db}")
        pick_unit(pg, ck, "37427")
        with pg.expect_download(timeout=30000) as dl_info:
            ck.get_by_role("button", name="导出应发花名册").click()
        dl = dl_info.value
        fname = dl.suggested_filename  # 本版 playwright=属性非方法(run7 课)
        body = open(dl.path(), "rb").read().decode("utf-8-sig")
        chk("H6 文件名 atb931+月+名册(旧 :316)", fname == f"吉林省汪清县汪清满台城综合开发有限公司{MON_J}名册.csv",
            f"got={fname!r}")
        chk("H7 空名册 CSV=表头行(6 列 verbatim·零人单元零插入)",
            body == "姓名,身份证号,职工号,工资年月,累计计税年月,所属用人单位\r\n", f"got={body[:120]!r}")
        chk("H8 正支 POST atb930=37427+isall='0'", len(posts_exp) == 2 and
            json.loads(posts_exp[1][1]).get("atb930") == str(UNIT_JD), f"n={len(posts_exp)}")
        db = sql(f"SELECT COUNT(1) FROM tc93 WHERE atb930={UNIT_JD}") + sql(f"SELECT COUNT(1) FROM tc94 WHERE atb930={UNIT_JD}")
        chk("H9 37427 过程后零行(空游标零插)", db == "00", f"got={db!r}")

        _swap591(JID_ZH)  # 单591: I/J 段换 zhanghsh 轨(fees 页∈领导页组·详 :268 注)
        # ═══ I: J① 险金计算器(tddag_cont doCreate :24-47) ═══
        pg.goto(f"{BASE}/?tab=fees&sub=dag", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(800)
        dg = pg.locator("#pane-dag")
        bs = toast_snap(pg)
        dg.get_by_role("button", name="计算").click()
        chk("I1 必录门「请校验必录项!」(旧 :37-39 半角)", wait_msg(pg, "请校验必录项!", bs))
        pick_unit(pg, dg, "37427")
        dg.get_by_role("button", name="计算").click()
        chk("I2 ok 弹窗「数据提交完毕！」全角(旧 :44-46)", box_wait(pg) and box_msg(pg) == "数据提交完毕！",
            f"got={box_msg(pg) if pg.locator('.el-message-box:visible').count() else 'NOBOX'!r}")
        box_click(pg, "确定")
        chk("I3 POST 2 参 atb930/aae002(新参名 Kotlin :510)", len(posts_calc) == 1 and
            json.loads(posts_calc[0][1]).get("atb930") == str(UNIT_JD), f"n={len(posts_calc)}")
        db = sql(f"SELECT COUNT(1) FROM tc01 WHERE atb930={UNIT_JD}")
        chk("I4 tc01 37427 零行(空游标重建=零痕)", db == "0", f"got={db}")

        # ═══ J: L 工资细项调整 UI(tdda_cont :28-135 全链) ═══
        pg.goto(f"{BASE}/?tab=fees&sub=da", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(800)
        da = pg.locator("#pane-da")
        bs = toast_snap(pg)
        da.get_by_role("button", name="工资细项调整").click()
        chk("J1 空选门 verbatim(旧 :71)", wait_msg(pg, "请至少选择一条结算单元信息！", bs))
        da.locator(".el-select", has_text="选字段").first.click()
        pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="aab004").first.click()
        da.locator("input[placeholder='等值或前缀']").first.fill("吉林腾达体育")
        da.locator(".el-select").nth(1).click()
        pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="前缀").first.click()
        da.get_by_role("button", name="查询").click()
        end = time.time() + 12
        hit = False
        while time.time() < end:
            if da.locator("tbody tr", has_text="腾达体育").count() >= 1:
                hit = True
                break
            pg.wait_for_timeout(300)
        chk("J2 快捷条件过滤出 37522 行", hit)
        da.locator("tbody tr", has_text="腾达体育").first.click()
        pg.wait_for_timeout(400)
        da.get_by_role("button", name="工资细项调整").click()
        if not dlg_open(pg, 3000):  # 407 课: current-change(null) 伪事件守卫·重试一次
            da.locator("tbody tr", has_text="腾达体育").first.click()
            pg.wait_for_timeout(400)
            da.get_by_role("button", name="工资细项调整").click()
        chk("J3 弹窗「工资细项设置」34 行(aa81 模板全量)", dlg_open(pg) and
            "工资细项设置" in dlg(pg).locator(".el-dialog__title").first.inner_text() and
            dlg(pg).locator("tbody tr").count() == 34,
            f"n={dlg(pg).locator('tbody tr').count()}")
        r0 = dlg(pg).locator("tbody tr").nth(0).locator("input").first
        r1v = dlg(pg).locator("tbody tr").nth(1).locator("input").first.input_value()
        r0v = r0.input_value()
        r0.click()
        pg.keyboard.press("Control+a")
        pg.keyboard.type(r1v)
        pg.keyboard.press("Enter")
        pg.wait_for_timeout(300)
        bs = toast_snap(pg)
        dlg(pg).get_by_role("button", name="保存").click()
        chk("J4 重名门 verbatim(旧 salaryset :60-68)", wait_msg(pg, "该细项名称已经存在，不允许重复。", bs))
        chk("J5 门拦零 POST", len(posts_daset) == 0, f"n={len(posts_daset)}")
        r0 = dlg(pg).locator("tbody tr").nth(0).locator("input").first
        r0.click()
        pg.keyboard.press("Control+a")
        pg.keyboard.type(r0v)
        pg.keyboard.press("Enter")
        pg.wait_for_timeout(300)
        dlg(pg).get_by_role("button", name="保存").click()
        chk("J6 保存弹窗「保存成功！」(旧 :172-176)", box_wait(pg) and box_msg(pg) == "保存成功！",
            f"got={box_msg(pg) if pg.locator('.el-message-box:visible').count() else 'NOBOX'!r}")
        box_click(pg, "确定")
        pg.wait_for_timeout(500)
        chk("J7 存后关窗(旧 onComplete doClose)", dlg(pg).count() == 0)
        chk("J8 Update POST 载荷 atb900/atb930 串(旧 :153-170)", len(posts_daset) == 1 and
            json.loads(posts_daset[0][1]).get("atb900") == "58542" and
            json.loads(posts_daset[0][1]).get("atb930") == str(UNIT_L) and
            len(json.loads(posts_daset[0][1]).get("rows") or []) == 34,
            f"n={len(posts_daset)}")
        oper = json.loads(posts_daset[0][1])["rows"][0].get("aae011") if posts_daset else ""
        db = sql(f"SELECT COUNT(1), COUNT(1) FILTER (WHERE aae011='{oper}'), COUNT(1) FILTER (WHERE atb900=58542), "
                 f"COUNT(1) FILTER (WHERE atb930={UNIT_L}) FROM aa90 WHERE atb930={UNIT_L}")
        chk("J9 DB 34 行·经办印记·atb900/atb930 落真值", db == "34|34|34|34", f"got={db!r}")
        # L② 维护: 复制改删 + 解绑
        da.locator("tbody tr", has_text="腾达体育").first.click()
        pg.wait_for_timeout(400)
        da.get_by_role("button", name="工资细项维护").click()
        if not dlg_open(pg, 3000):
            da.locator("tbody tr", has_text="腾达体育").first.click()
            pg.wait_for_timeout(400)
            da.get_by_role("button", name="工资细项维护").click()
        chk("J10 弹窗「工资细项维护」34 行", dlg_open(pg) and
            "工资细项维护" in dlg(pg).locator(".el-dialog__title").first.inner_text() and
            dlg(pg).locator("tbody tr").count() == 34,
            f"n={dlg(pg).locator('tbody tr').count()}")
        m0 = dlg(pg).locator("tbody tr").nth(0).locator("input").first
        m0v = m0.input_value()
        m0.click()
        pg.keyboard.press("Control+a")
        pg.keyboard.type(m0v + "改")
        pg.keyboard.press("Enter")
        pg.wait_for_timeout(300)
        bs = toast_snap(pg)
        dlg(pg).get_by_role("button", name="保存").click()
        chk("J11 保存 toast「保存成功!」半角(旧 :71)", wait_msg(pg, "保存成功!", bs))
        chk("J12 copyUpdateAa90 POST 恰 1 行", len(posts_damod) == 1 and
            len(json.loads(posts_damod[0][1]).get("rows") or []) == 1, f"n={len(posts_damod)}")
        chk("J13 弹窗不关重查(旧 :72-78)", dlg(pg).count() == 1)
        db = sql(f"SELECT COUNT(1) FROM aa90 WHERE atb930={UNIT_L}") + "|" + \
             sql(f"SELECT COUNT(1) FROM aa90 WHERE atb930={UNIT_L} AND aaa902='{m0v}'") + "|" + \
             sql(f"SELECT COUNT(1) FROM aa90 WHERE atb930={UNIT_L} AND aaa902='{m0v}改'")
        chk("J14 DB 复制改删: 总 34|旧名 0|新名 1", db == "34|0|1", f"got={db!r}")
        dlg(pg).get_by_role("button", name="与模板解绑").click()
        chk("J15 解绑 confirm verbatim(旧 :18)", box_wait(pg) and
            box_msg(pg) == "解绑后将无法进行费用结算，确认解绑？", f"got={box_msg(pg)!r}")
        box_click(pg, "取消")
        pg.wait_for_timeout(400)
        chk("J16 取消支零 POST", len(posts_unbind) == 0 and dlg(pg).count() == 1, f"n={len(posts_unbind)}")
        dlg(pg).get_by_role("button", name="与模板解绑").click()
        box_wait(pg)
        box_click(pg, "确定")
        chk("J17 alert「解绑成功!」半角(旧 :26-29)", box_wait_msg(pg, "解绑成功!"),
            f"got={box_msg(pg) if pg.locator('.el-message-box:visible').count() else 'NOBOX'!r}")
        box_click(pg, "确定")
        pg.wait_for_timeout(600)
        chk("J18 解绑后关窗", dlg(pg).count() == 0)
        chk("J19 M-channel POST 34 deleted 行", len(posts_unbind) == 1 and
            len(json.loads(posts_unbind[0][1]).get("rows") or []) == 34 and
            all(r.get("__state") == "deleted" for r in json.loads(posts_unbind[0][1])["rows"]),
            f"n={len(posts_unbind)}")
        db = sql(f"SELECT COUNT(1) FROM aa90 WHERE atb930={UNIT_L}")
        chk("J20 DB 自清 37522=0", db == "0", f"got={db}")
        da.locator("input[placeholder='等值或前缀']").first.fill("长春博众")
        da.get_by_role("button", name="查询").click()
        pg.wait_for_timeout(900)
        da.locator("tbody tr", has_text="长春博众").first.click()
        pg.wait_for_timeout(400)
        bs = toast_snap(pg)
        da.get_by_role("button", name="工资细项调整").click()
        chk("J21 已维护拦 verbatim 半角(旧 :75)", wait_msg(pg, "该结算单元已经维护了工资细项信息,请单独进行操作!", bs)
            and dlg(pg).count() == 0)
        _swap591(JID_MAIN)  # 单591: J 段毕换回主轨(jiaq·585 canonical 形)

except Exception as ex:
    import traceback
    clean = False
    print(f"PROBE-EXCEPTION: {ex}")
    traceback.print_exc()
finally:
    print("── S9 清场+守卫 ──")
    ok9 = unfix()
    okg = guards()
    post_snap = snap()
    audit1 = int(post_snap["audit"])
    n_posts = len(posts_pass) + len(posts_calc) + len(posts_exp) + len(posts_xm) + len(posts_xmw) + \
        len(posts_xmd) + len(posts_daset) + len(posts_damod) + len(posts_unbind)
    print(f"发号器 delta: " + " ".join(
        f"{s}={pre_snap[s]}→{post_snap[s]}" for s in ("seq_tc93_atc930", "seq_tc94_atc940", "seq_aa90_aaa900")))
    print(f"audit delta: {audit0}→{audit1} (Δ{audit1 - audit0}) vs 捕获写 POST {n_posts} 笔(如实分记)")
    if errs:
        print(f"崩词/异常 ({len(errs)}):")
        for e in errs[:12]:
            print(f"  {e}")
    else:
        print("崩词/异常: 零")
    if badresp:
        print(f"业务 4xx/5xx ({len(badresp)}):")
        for e in badresp[:12]:
            print(f"  {e}")
    else:
        print("业务 4xx/5xx: 零")
    print(f"═══ ui409w2 结果: PASS {NP} / FAIL {NF} · S9={'OK' if ok9 and okg else 'NG'} · clean={clean} ═══")
    sys.exit(0 if (NF == 0 and ok9 and okg and not errs and not badresp) else 1)
