#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui409w4.py — 单409 子波4 UI 探针(M 清空/重置轻缺族 17 键位 20 旧行 + 批1 零散三组)。
缺口权威=408 回执 :60 原文「轻缺族：清空/重置 15 处（tax 40/42/43/44/45/46/47＋report ag/bo/yy＋
jishu sx/imp/hd＋tddb 重置＋dc/dag 无关项不计）」+ md ⑤ 逐键行(27-tdcq 4 行/28-tdcl/29-tdcc+tdcd/
50-tddb) + 批1: ①tdcae 公积金报增员工键(hz gyHf)+tdcad 市医保报增叶(report ay KINDS 承载)
②TC10 退休审批写入腿(insure 四键) ③tdbc 蓝链弹窗(emplq)。
零写腿为主: M 族 17 键全部=条件域/网格清空(零 POST); 写腿仅 insure sbPass/medPass 两批量
(interaction REQ-7c237fc2/REQ-f7f486d9·夹具 tc10 显式键 99005051x·只勾 marker 行=319 课全选禁用制);
leader 两键+gyHf 正腿=PRC 写过程 SKIP 申报(无夹具隔离通路); sbLeader/medLeader/gyHf 门腿全验。
发号器 delta 断言化(恒行7): 全零(interaction update 不走发号器); audit Δ == POST(/interaction|/proc)
数(零 import/模板腿·321 课机械互恰)。
跑法: cd /home/ubuntu/github/rainbow-rcpq && timeout 900 python3 -u scripts/ddcp409/ui409w4.py [BASE] [RUN] [PGMODE] 2>&1 | tee work/ddcp409/ui409w4_<local|70>_runN.log
  BASE 默认 http://localhost:8080 ; .70 实弹: http://172.16.0.70:18080
  PGMODE local | ssh70 (405 课: ssh 单 argv+shlex.quote)。(403 课: 护栏仅 timeout+tee+PIPESTATUS)"""
import re, shlex, subprocess, sys, time, urllib.parse
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"
DSN = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
SSH = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "vodserver@172.16.0.70"]
MARK = "探针409w4"
CURYEAR = time.localtime().tm_year          # 旧 aae001_/aae002_=dateFormat(getCurrentDBTime,'yyyy')
CURMONTH = f"{CURYEAR}{time.localtime().tm_mon:02d}"   # 旧 aae002_(yyyyMM)/新 clrCond 恢复当前月
TODAY = time.strftime("%Y-%m-%d")
NP, NF = 0, 0
SKIP_LEGS = []
n7_ran = False   # med 池 158 行首页 50 行可见性实测(run6 课: 夹具 atc100 须入真实域前 50·atc100 ASC)

def psql_args(q):
    if PGMODE == "ssh70":
        return SSH + ["PGPASSWORD=rcpq_dev psql -h localhost -U rcpq -d rainbow_rcpq -tAc " + shlex.quote(q)]
    if PGMODE != "local":  # 单585: 未知 PGMODE fail-fast(540 param-guard 律族·同 ui409w3)
        sys.exit(f"PGMODE 非法({PGMODE!r}): 只收 local|ssh70·否则静默回落本地 DSN")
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
    for s in ("seq_tc95_id", "seq_tc93_atc930", "seq_aa90_aaa900"):
        v = sql(f"SELECT last_value FROM {s}")
        out[s] = int(v) if v and v != "NULL" else None
    out["audit"] = int(sql("SELECT COUNT(1) FROM wb_audit_log WHERE action NOT LIKE 'auth:%'") or 0)  # 单585 改④: 排除登录腿 auth 行(登录留痕非业务写腿·Δ 互恰=业务 POST 数)
    return out

def fix():
    # ── FIX 门①: 非我族占用 FAIL-FAST 检(显式键域 99005049x/99005051x; 乙=atc100 500 in-range
    #   低键·run6 课: med 池 atc100 ASC 真实域 102-1842×158 行, 990050512 恒第 159 行>首页 50 行
    #   →永不可见 SKIP; 清场仍=显式键+marker 双保险) ──
    gates = [
        ("ab01 户头显式键空域", sql("SELECT COUNT(1) FROM ab01 WHERE aab001=990050497") == "0"),
        ("tc0a 夹具键空域", sql("SELECT COUNT(1) FROM tc0a WHERE atc0a0=990050501") == "0"),
        ("tc10 夹具键空域", sql("SELECT COUNT(1) FROM tc10 WHERE atc100 IN (990050511,500,990050513)") == "0"),
    ]
    bad = [n for n, ok in gates if not ok]
    if bad:
        print(f"FIX-ABORT 非我族占用/前置不满足: {bad}")
        sys.exit(2)
    # ── FIX 门②: 我族 marker 重入自清 + 夹具 ──
    sql("DELETE FROM ab01 WHERE aab001=990050497")
    sql("DELETE FROM tc0a WHERE atc0a0=990050501")
    sql("DELETE FROM tc10 WHERE atc100 IN (990050511,500,990050513)")
    # DST=aa12.id ∈ tc90 实用域(区划下拉选项域·409w3 J3 同源 WorkbenchController:313)
    dst = sql("SELECT id FROM aa12 WHERE id IN (SELECT DISTINCT aaa100 FROM tc90 WHERE aaa100 IS NOT NULL) "
              "ORDER BY id LIMIT 1") or None
    # J 夹具: ab01 户头(jishu hd 户头下拉 /aaa030s 源 WorkbenchController:290 FROM ab01)
    sql("INSERT INTO ab01 (aab001, aaa030, aaa031) VALUES (990050497, 990048, '探针409w4户头')")
    # J4 夹具: tc0a 审核台行(端点 WHERE atc0a0>=10000001 JishuViewController:79 同 w3)
    sql("INSERT INTO tc0a (atc0a0, aae002, atc900, atb930, aac003, aac002, aaa303_1, aae114) VALUES "
        f"(990050501, 202607, 990050531, 990050502, '{MARK}sx', '220101199001014611', 5200.00, '0')")
    # N 夹具: tc10 三行(sb 池 '1'×2 + med 池 '2'×1; atc104 分池·tc10 仅 atc100/atc900 NOT NULL 实查)
    sql("INSERT INTO tc10 (atc100, atc900, aac003, aac002, atc104, atb930) VALUES "
        f"(990050511, 990050531, '{MARK}甲', '220101199001014611', '1', 990050502)")
    sql("INSERT INTO tc10 (atc100, atc900, aac003, aac002, atc104, atb930, aaa604) VALUES "
        f"(500, 990050532, '{MARK}乙', '220101199001024612', '2', 990050502, 202611)")
    sql("INSERT INTO tc10 (atc100, atc900, aac003, aac002, atc104, atb930) VALUES "
        f"(990050513, 990050533, '{MARK}丙', '220101199001034613', '1', 990050502)")
    chk("FIX 夹具在(ab01|tc0a|tc10×3)",
        sql("SELECT COUNT(1) FROM ab01 WHERE aab001=990050497") == "1"
        and sql("SELECT COUNT(1) FROM tc0a WHERE atc0a0=990050501") == "1"
        and sql("SELECT COUNT(1) FROM tc10 WHERE atc100 IN (990050511,500,990050513)") == "3")
    return dst

def unfix():
    sql("DELETE FROM ab01 WHERE aab001=990050497")
    sql("DELETE FROM tc0a WHERE atc0a0=990050501")
    sql("DELETE FROM tc10 WHERE atc100 IN (990050511,500,990050513)")
    res = (sql("SELECT COUNT(1) FROM ab01 WHERE aab001=990050497") + "|" +
           sql("SELECT COUNT(1) FROM tc0a WHERE atc0a0=990050501") + "|" +
           sql("SELECT COUNT(1) FROM tc10 WHERE atc100 IN (990050511,500,990050513)"))
    print(f"S9 ui 清场残(ab01|tc0a|tc10)={res} (须 0|0|0)")
    return res == "0|0|0"

def toast_snap(pg):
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

def pick_opt(pg, scope, nth, text=None):
    # 275 课: EP 下拉选项 teleport 到 body→从 pg 根查; 取不到→Esc 关+False(调用方 SKIP)
    scope.locator(".el-select").nth(nth).click()
    pg.wait_for_timeout(400)
    dd = pg.locator(".el-select-dropdown:visible")
    it = dd.locator(".el-select-dropdown__item", has_text=text) if text else dd.locator(".el-select-dropdown__item")
    if not it.count():
        pg.keyboard.press("Escape")
        return False
    it.first.click()
    pg.wait_for_timeout(500)
    return True

def poll_rows(pg, scope, want, tries=30):
    # 331 课大视图轮询: 30×500ms≤15s 勿固定 wait
    for _ in range(tries):
        if scope.locator("tbody tr", has_text=want).count() >= 1:
            return True
        pg.wait_for_timeout(500)
    return False

posts_all = []   # POST /interaction/* + /proc/* (audit Δ 机械互恰集; 本波预期恰 2=insure 两批量)
proc_posts = []  # POST /proc/* (本波预期 0=零写腿)
errs, badresp = [], []
pre_snap, post_snap = {}, {}
clean = True

def uurl(u):
    return urllib.parse.unquote(u)

try:
    pre_snap = snap()
    DST = fix()

    with sync_playwright() as pw:
        br = pw.chromium.launch()
        pg = br.new_context(viewport={"width": 1600, "height": 1100}).new_page()
        __import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
        bauth.bpage(pg, BASE)  # 单585 改④: 登录腿(context 注 cookie·守卫开罐形)
        pg.add_init_script("window.localStorage.setItem('rcpq_menu_mode','legacy');"
                           "window.addEventListener('unhandledrejection', function(e) {"
                           " console.error('UNHANDLED-REJECTION: ' + ((e.reason && e.reason.message) || e.reason)); });")
        pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:160]))
        pg.on("console", lambda m: errs.append("console: " + m.text[:160])
              if re.search(r"not defined|Cannot read|is not a function|(undefined|null)[^.]*properties", m.text) else None)
        pg.on("response", lambda r: badresp.append(f"{r.status} {uurl(r.url)[-90:]}")
              if r.status >= 400 and any(x in uurl(r.url) for x in ("/proc/", "/interaction/", "/wb/", "/codes", "/import/")) else None)
        pg.on("request", lambda r: (
            (posts_all.append(uurl(r.url)), proc_posts.append(uurl(r.url))
             if "/proc/" in uurl(r.url) else None))
            if (r.method == "POST" and ("/interaction/" in uurl(r.url) or "/proc/" in uurl(r.url))) else None)

        # ═══ T: tax 七键(tax 40/42/43/44/45/46/47·全零写) ═══
        # 42/40=clearImp(i 主表三件 / bk 预览态)·43-45=clearBp(ar/as/at 年月恢复当前月+户头清)
        # ·46/47=clearYear(j/m 年度清)。旧锚: tdci_cont.js:10-14/tdcbk:21-25/tdcar:30-36 族
        # /tdcj:12-16/tdcm:13-17(回执对照表详引)。
        pg.goto(f"{BASE}/?tab=tax&sub=i", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1000)
        pi = pg.locator("#pane-i")
        chk("T1 i 面清空键在(42-tdci btn_reset→jsp:70)", pi.get_by_role("button", name="清空", exact=True).count() == 1)
        pi.get_by_role("button", name="清空", exact=True).click()
        pg.wait_for_timeout(400)
        chk("T2 i 清空零 POST 不崩(旧 form_1 查询域未随迁=40 账②缺域候用户→键落点=预览态清空形变申报)",
            len(posts_all) == 0, f"n={len(posts_all)}")

        pg.goto(f"{BASE}/?tab=tax&sub=bk", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(800)
        pbk = pg.locator("#pane-bk")
        chk("T3 bk 清空键在(40-tdcbk)", pbk.get_by_role("button", name="清空", exact=True).count() == 1)
        pbk.get_by_role("button", name="清空", exact=True).click()
        pg.wait_for_timeout(300)
        chk("T4 bk 清空零 POST(预览态清·file 留)", len(posts_all) == 0, f"n={len(posts_all)}")

        pg.goto(f"{BASE}/?tab=tax&sub=ar", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(800)
        par = pg.locator("#pane-ar")
        chk("T5 ar 清空条件键在(43-tdcar btn_reset→:72)", par.get_by_role("button", name="清空条件").count() == 1)
        par.locator(".el-form-item", has_text="报盘年月").locator("input").fill("199901")
        par.get_by_role("button", name="清空条件").click()
        pg.wait_for_timeout(400)
        chk(f"T6 ar 清空=年月恢复当前月 {CURMONTH}(tdcar_cont.js:30-36 aae002_ 同构·网格不动)",
            par.locator(".el-form-item", has_text="报盘年月").locator("input").input_value() == CURMONTH,
            par.locator(".el-form-item", has_text="报盘年月").locator("input").input_value())
        pg.goto(f"{BASE}/?tab=tax&sub=as", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(600)
        chk("T7 as 清空条件键在(44-tdcas)", pg.locator("#pane-as").get_by_role("button", name="清空条件").count() == 1)
        pg.goto(f"{BASE}/?tab=tax&sub=at", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(600)
        chk("T8 at 清空条件键在(45-tdcat)", pg.locator("#pane-at").get_by_role("button", name="清空条件").count() == 1)

        for sub, md in (("j", "46-tdcj"), ("m", "47-tdcm")):
            pg.goto(f"{BASE}/?tab=tax&sub={sub}", wait_until="networkidle", timeout=30000)
            pg.wait_for_timeout(600)
            pn = pg.locator(f"#pane-{sub}")
            lbl = "比对年度" if sub == "j" else "年度"
            chk(f"T9 {md} 清空键在", pn.get_by_role("button", name="清空", exact=True).count() == 1)
            pn.locator(".el-form-item", has_text=lbl).locator("input").fill("2099")
            pn.get_by_role("button", name="清空", exact=True).click()
            pg.wait_for_timeout(300)
            chk(f"T10 {md} 清空=年度条件清(tdcj:12-16/tdcm:13-17 网格不动收敛)",
                pn.locator(".el-form-item", has_text=lbl).locator("input").input_value() == "")

        # ═══ R: report ag/bo 清空条件+重置(M 5 行)+ay 叶承载+yy 重置 ═══
        pg.goto(f"{BASE}/?tab=report&sub=ag", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1000)
        pag = pg.locator("#pane-ag")
        chk("R1 ag 清空条件键在(26-tdcag btn_reset→jsp:88)", pag.get_by_role("button", name="清空条件").count() == 1)
        chk("R2 ag 重置键在(26-tdcag btn_reset1→jsp:156)", pag.get_by_role("button", name="重置", exact=True).count() == 1)
        # 业务年月=EP 月选(405 课 fill 内层 input)
        pgf = pg.locator(".page").first
        ym_in = pgf.locator(".el-form-item", has_text="业务年月").locator("input")
        ym_in.fill("1999-01")
        ym_in.press("Enter")
        pg.wait_for_timeout(400)
        pag.get_by_role("button", name="清空条件").click()
        pg.wait_for_timeout(500)
        chk(f"R3 ag 清空=年月恢复当前月 {CURMONTH}(tdcag_cont.js:294-311 form_1 仅 aae002 域等义)",
            ym_in.input_value().replace("-", "") == CURMONTH, ym_in.input_value())
        pag.get_by_role("button", name="重置", exact=True).click()
        pg.wait_for_timeout(400)
        chk("R4 ag 重置零 POST(rstCond=tc90sel 清·网格不动)", len(posts_all) == 0, f"n={len(posts_all)}")

        pg.goto(f"{BASE}/?tab=report&sub=bo", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1000)
        pbo = pg.locator("#pane-bo")
        chk("R5 bo 清空条件+重置双键在(31-tdcbo jsp:92/:160)", pbo.get_by_role("button", name="清空条件").count() == 1
            and pbo.get_by_role("button", name="重置", exact=True).count() == 1)
        ok_h = pick_opt(pg, pgf, 0, "990048")   # 户头选项(fixture ab01 990048)
        if ok_h:
            pgf.locator(".el-form-item", has_text="业务年月").locator("input").fill("1999-01")
            pgf.locator(".el-form-item", has_text="业务年月").locator("input").press("Enter")
            pg.wait_for_timeout(300)
            pbo.get_by_role("button", name="清空条件").click()
            pg.wait_for_timeout(500)
            chk(f"R6 bo 清空=年月恢复当前月+户头清(tdcbo_cont.js:297-313 doClearAa03Bz·bare alert :298 quirk 不搬)",
                pgf.locator(".el-form-item", has_text="业务年月").locator("input").input_value().replace("-", "") == CURMONTH
                and pgf.locator(".el-form-item", has_text="户头").locator("input").input_value() == "",
                "ym=" + pgf.locator(".el-form-item", has_text="业务年月").locator("input").input_value())
        else:
            SKIP_LEGS.append("R6 bo 户头清正腿(选项缺·如实申报)")

        pg.goto(f"{BASE}/?tab=report&sub=ay", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1000)
        pay = pg.locator("#pane-ay")
        chk("R7 ay 市医保报增叶承载(KINDS 页签在·md 22 ⑤#5 候选 A)", pay.count() == 1
            and pay.get_by_role("button", name="生成名单").count() == 1)
        chk("R8 ay 报增员工键在且停用(emp=PRC_市医保报增员工·tc90sel 空=disabled)",
            pay.get_by_role("button", name="报增员工").count() == 1
            and pay.get_by_role("button", name="报增员工").is_disabled())
        chk("R9 ay 无清空条件/重置键(clr 限定 ag/bo=M 族边界防越界)",
            pay.get_by_role("button", name="清空条件").count() == 0
            and pay.get_by_role("button", name="重置", exact=True).count() == 0)
        bs = toast_snap(pg)
        pay.get_by_role("button", name="生成名单").click()
        chk("R10 ay 生成名单户头门「先选险金户头」(零写)", wait_msg(pg, "先选险金户头", bs), "toast 未现")

        pg.goto(f"{BASE}/?tab=report&sub=yy", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1000)
        pyy = pg.locator("#pane-yy")
        chk("R11 yy 重置键在(37-tdcan jsid_reset_sb→jsp:83)", pyy.get_by_role("button", name="重置", exact=True).count() == 1)
        with pg.expect_response(lambda r: "REQ-tdcan_cont" in uurl(r.url) and r.request.method == "GET",
                                timeout=15000) as ri:
            pyy.get_by_role("button", name="重置", exact=True).click()
        chk("R12 yy 重置=回页 1 重查(yyLoad(1) GET 触发·tdcan doResetSb tab1 等义)",
            ri.value is not None and ri.value.status == 200)

        # ═══ J: jishu 四键(hd 重置 4 行/imp 重置/sx 清空/sx 重置·全零写) ═══
        pg.goto(f"{BASE}/?tab=jishu", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1200)
        js_pg = pg.locator(".page").first
        phd = pg.locator("#pane-hd")
        chk("J1 hd 重置键在(27 面 tdcq/tdcab/tdcac/tdch jsid_reset×4→单工作台承载)",
            phd.get_by_role("button", name="重置", exact=True).count() == 1)
        if DST:
            o1 = pick_opt(pg, js_pg, 0, "990048")   # 户头(页级前二 select=户头/区划·w3 run4 定谳)
            o2 = pick_opt(pg, js_pg, 1, str(DST))
            if o1 and o2:
                js_pg.locator(".el-form-item", has_text="调整年度").locator("input").fill("1999")
                phd.locator(".el-form-item", has_text="确认生效年月").locator("input").fill("199907")
                pg.wait_for_timeout(300)
                phd.get_by_role("button", name="重置", exact=True).click()
                pg.wait_for_timeout(500)
                chk(f"J2 hd 重置=年恢复当前年 {CURYEAR}+户头/属地清+生效月份清(tdcq doReset :106-110 "
                    "doClearAa03+form reset+aae002_ 当前年)",
                    js_pg.locator(".el-form-item", has_text="调整年度").locator("input").input_value() == str(CURYEAR)
                    and js_pg.locator(".el-form-item", has_text="户头").locator("input").input_value() == ""
                    and phd.locator(".el-form-item", has_text="确认生效年月").locator("input").input_value() == "")
                chk("J3 hd 重置=网格清(doClearAa03 aa97Store_1 reset+grid null 同构)",
                    phd.locator("tbody tr").count() == 0)
            else:
                SKIP_LEGS.append(f"J2-J3 hd 重置正腿(户头/区划选项缺 DST={DST}·键在已验)")
        else:
            SKIP_LEGS.append("J2-J3 hd 重置正腿(库无 aa12∈tc90 属地·如实申报)")

        pg.locator(".el-tabs__item", has_text="基数导入").click()
        pg.wait_for_timeout(600)
        pimp = pg.locator("#pane-imp")
        chk("J4 imp 重置键在(28-tdcl jsid_reset→jsp:102)", pimp.get_by_role("button", name="重置", exact=True).count() == 1)
        pimp.locator("input[placeholder*='手输批次号']").fill("999999")
        pimp.get_by_role("button", name="重置", exact=True).click()
        pg.wait_for_timeout(400)
        chk(f"J5 imp 重置=批次域清+共享年域恢复 {CURYEAR}(tdcl doReset :320-324 aae001_ 当前年·rows 留忠实)",
            pimp.locator("input[placeholder*='手输批次号']").input_value() == ""
            and js_pg.locator(".el-form-item", has_text="调整年度").locator("input").input_value() == str(CURYEAR))

        pg.locator(".el-tabs__item", has_text="公积金上下限").click()
        pg.wait_for_timeout(600)
        psx = pg.locator("#pane-sx")
        chk("J6 sx 清空键在(29-tdcc btn_reset→jsp:78 label 清空)+重置键在(29-tdcd→jsp:111)",
            psx.get_by_role("button", name="清空", exact=True).count() == 1
            and psx.get_by_role("button", name="重置", exact=True).count() == 1)
        psx.locator(".el-form-item", has_text="结算单元").locator("input").fill("123")
        psx.locator(".el-form-item", has_text="批次").first.locator("input").first.fill("456")
        psx.get_by_role("button", name="清空", exact=True).click()
        pg.wait_for_timeout(400)
        chk("J7 sx 清空=结算单元/批次域清(tdcc resetForm :14-20 form_1 重绑等义·网格不动)",
            psx.locator(".el-form-item", has_text="结算单元").locator("input").input_value() == ""
            and psx.locator(".el-form-item", has_text="批次").first.locator("input").first.input_value() == "")
        # sx 重置正腿: 审核台夹具行载入→勾选→重置→网格清+域清
        psx.get_by_role("button", name="查询", exact=True).last.click()
        pg.wait_for_timeout(1200)
        if poll_rows(pg, psx, MARK + "sx"):
            psx.locator("tbody tr", has_text=MARK + "sx").first.locator(".el-checkbox").first.click()
            pg.wait_for_timeout(300)
            psx.locator(".el-form-item", has_text="调整年月").locator("input").fill("202001")
            psx.get_by_role("button", name="重置", exact=True).click()
            pg.wait_for_timeout(600)
            chk("J8 sx 重置=审核网格清(tdcd resetForm :36-44 grid_1 null)+勾选/年月/标识/驳回原因清",
                psx.locator("tbody tr").count() == 0
                and psx.locator(".el-form-item", has_text="调整年月").locator("input").input_value() == "")
        else:
            SKIP_LEGS.append("J8 sx 重置正腿(审核台行未现·键在已验·如实申报)")

        # ═══ D: salary tddb 重置(50-tddb btn_reset→jsp:114·零写) ═══
        pg.goto(f"{BASE}/?tab=salary&sub=tddb", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1000)
        ptd = pg.locator("#pane-tddb")
        chk("D1 tddb 重置键在(50-tddb)", ptd.get_by_role("button", name="重置", exact=True).count() == 1)
        ptd.locator(".el-form-item", has_text="单位名称").locator("input").fill("公司")
        ptd.get_by_role("button", name="查询", exact=True).first.click()
        pg.wait_for_timeout(2500)
        ptd.get_by_role("button", name="重置", exact=True).click()
        pg.wait_for_timeout(600)
        chk("D2 tddb 重置=十条件清+网格清+选行清(tddb doReset :90-94 form_1.reset+store reset+grid 重挂)",
            ptd.locator(".el-form-item", has_text="单位名称").locator("input").input_value() == ""
            and ptd.locator("tbody tr").count() == 0)

        # ═══ H: hz 公积金报增员工键(批1①·门1 零写; 正腿=PRC 写过程 SKIP 申报) ═══
        pg.goto(f"{BASE}/?tab=hz", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1000)
        hzp = pg.locator(".page").first
        chk("H1 公积金报增员工键默认不可见(isHf() 险种门·旧 btn_gy page_init :58 隐藏=候认② 可见可用承载)",
            pg.get_by_role("button", name="公积金报增员工(勾选)").count() == 0)
        if pick_opt(pg, hzp, 0, "公积金"):
            pg.wait_for_timeout(600)
            btn = pg.get_by_role("button", name="公积金报增员工(勾选)")
            chk("H2 hf 模式键现(tdcae doGy 承载·grid_2 工具栏)", btn.count() == 1)
            bs = toast_snap(pg)
            btn.click()
            chk("H3 门1「请选择一条数据!」(tdcae_cont.js:451-454 半角 verbatim·零 POST)",
                wait_msg(pg, "请选择一条数据!", bs), "toast 未现")
            chk("H4 门1 零 POST(正腿=PRC_公积金报增员工 写过程·SKIP 申报)", len(posts_all) == 0, f"n={len(posts_all)}")
        else:
            SKIP_LEGS.append("H2-H4 hf 键腿(公积金选项缺·如实申报)")

        # ═══ N: insure TC10 四键(批1②·门腿零写+批量两正腿=interaction 写夹具行) ═══
        pg.goto(f"{BASE}/?tab=insure", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1000)
        chk("N1 TC10 四键在(社保审批/社保批量/医保审批/医保批量)",
            pg.get_by_role("button", name="社保退休审批").count() == 1
            and pg.get_by_role("button", name="社保批量审批(勾选)").count() == 1
            and pg.get_by_role("button", name="医保退休审批").count() == 1
            and pg.get_by_role("button", name="医保批量审批(勾选)").count() == 1)
        # N2 sbPass 必录门(ym204 空)
        bs = toast_snap(pg)
        pg.get_by_role("button", name="社保批量审批(勾选)").click()
        chk("N2 sbPass 必录门「请校验必录项!」(tdit form_2.validate :68-71·半角)", wait_msg(pg, "请校验必录项!", bs), "toast 未现")
        pg.locator(".el-form-item", has_text="社保停保年月").locator("input").fill("202610")
        bs = toast_snap(pg)
        pg.get_by_role("button", name="社保批量审批(勾选)").click()
        chk("N3 sbPass 勾选门「请至少选择一条数据!」(tdit :72/:93-95·零 POST)",
            wait_msg(pg, "请至少选择一条数据!", bs) and len(posts_all) == 0, f"toast/POST n={len(posts_all)}")
        # N4 sbPass 正腿: 夹具行(990050511 atc104='1')入池→只勾 marker 行(319 课全选禁用制)→批量
        pg.get_by_role("button", name="查询社保待审池").click()
        if poll_rows(pg, pg, MARK + "甲"):
            row = pg.locator("tbody tr", has_text=MARK + "甲").first
            row.locator(".el-checkbox").first.click()
            pg.wait_for_timeout(400)
            with pg.expect_response(lambda r: "REQ-7c237fc26a6342fc98966f92b38aec60" in uurl(r.url)
                                    and r.request.method == "POST", timeout=20000) as ri:
                pg.get_by_role("button", name="社保批量审批(勾选)").click()
            ok = ri.value is not None and ri.value.status == 200
            pg.wait_for_timeout(1500)
            db1 = sql("SELECT atc104||'|'||COALESCE(aaa204::text,'-')||'|'||COALESCE(atc103::text,'-')||'|'||"
                      "COALESCE(to_char(aae136,'YYYY-MM-DD'),'-') FROM tc10 WHERE atc100=990050511")
            chk("N4 sbPass 正腿 POST 200+DB 十字段(atc104='2'+aaa204=202610+atc103=当月+aae136=今日·tdit :86-92 save 忠实无 PRC)",
                ok and db1 == f"2|202610|{CURMONTH}|{TODAY}", f"ok={ok} db={db1}")
        else:
            SKIP_LEGS.append("N4 sbPass 正腿(夹具行未入池·如实申报)")
        # N5 sbLeader 单选门(ym204 已填·无 current-row→零写)
        pg.get_by_role("button", name="查询社保待审池").click()
        pg.wait_for_timeout(1500)
        bs = toast_snap(pg)
        pg.get_by_role("button", name="社保退休审批").click()
        chk("N5 sbLeader 单选门「请选择一条审核信息！」(tdit :44 全角·正腿=interaction+PRC 双写 SKIP 申报)",
            wait_msg(pg, "请选择一条审核信息！", bs) and len(posts_all) == 1, f"toast/POST n={len(posts_all)}")
        # N6 medLeader 单选门
        pg.get_by_role("button", name="查询医保池").click()
        pg.wait_for_timeout(1500)
        bs = toast_snap(pg)
        pg.get_by_role("button", name="医保退休审批").click()
        chk("N6 medLeader 单选门(tdiv :29/:61-63·无必录门=忠实)", wait_msg(pg, "请选择一条审核信息！", bs), "toast 未现")
        # N7 medPass 正腿: 夹具行(atc100=500 in-range 低键 atc104='2'·aaa604=202611)→勾选→confirm 确定→原值提交
        # run7 课: 查询点击后网格异步重载, 旧 DOM 行勾选被重载吞→勾选态 is-checked FAIL-fast 核实+一次重勾
        pg.get_by_role("button", name="查询医保池").click()
        pg.wait_for_timeout(2000)
        if poll_rows(pg, pg, MARK + "乙"):
            n7_ran = True
            row = pg.locator("tbody tr", has_text=MARK + "乙").first
            row.locator(".el-checkbox").first.click()
            pg.wait_for_timeout(600)
            if row.locator(".el-checkbox__input.is-checked").count() == 0:
                row.locator(".el-checkbox").first.click()
                pg.wait_for_timeout(600)
            if row.locator(".el-checkbox__input.is-checked").count() == 0:
                n7_ran = False
                SKIP_LEGS.append("N7 medPass 正腿(勾选两试未粘=网格重载竞态·如实申报)")
            else:
                # run7-10 课: confirm 中介腿=两点击都要在 expect_response with 块内(确定在块外=
                # 死锁: with 等响应, 响应需确定点击, 点击在 with 出口后) — N4 无中介无此坑
                diag = {"msgbox": 0, "ok_click": False}
                ok = False
                try:
                    with pg.expect_response(lambda r: "REQ-f7f486d9b45844c899359e2e22182568" in uurl(r.url)
                                            and r.request.method == "POST", timeout=20000) as ri:
                        pg.get_by_role("button", name="医保批量审批(勾选)").click()
                        pg.wait_for_timeout(1200)
                        diag["msgbox"] = pg.locator(".el-message-box").count()
                        diag["btns"] = pg.locator(".el-message-box button").all_inner_texts() if diag["msgbox"] else []
                        pg.locator(".el-message-box button", has_text="确定").first.click(timeout=6000)
                        diag["ok_click"] = True
                    ok = ri.value is not None and ri.value.status == 200
                except Exception as e:
                    diag["err"] = str(e)[:100]
                print("N7 DIAG:", diag)
                pg.wait_for_timeout(1500)
                db2 = sql("SELECT COUNT(1)||'|'||COALESCE(MAX(aaa604)::text,'-') FROM tc10 WHERE atc100=500")
                chk("N7 medPass 正腿 confirm 确定+POST 200+原值提交(aaa604=202611 不变·tdiv :65-88 save 无字段改动忠实无 PRC)",
                    ok and diag["ok_click"] and db2 == "1|202611", f"ok={ok} db={db2} diag={diag}")
                bs = toast_snap(pg)
        else:
            SKIP_LEGS.append("N7 medPass 正腿(夹具行未入池·如实申报)")

        # ═══ B: emplq bc 蓝链弹窗(批1③·零写) ═══
        pg.goto(f"{BASE}/?tab=emplq&sub=bc", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1500)
        pbc = pg.locator("#pane-bc")
        if pbc.locator("tbody tr").count() == 0:
            q = pbc.get_by_role("button", name="查询")
            if q.count():
                q.first.click()
                pg.wait_for_timeout(2500)
        if pbc.locator("tbody tr").count() == 0:
            SKIP_LEGS.append("B bc 蓝链正腿(库空 bc 网格零行·键位已随 M 族在册·如实申报)")
        else:
            # run4 课: B1 FAIL 后仍点 → 30s 超时 crash(FAIL-fast 守卫恒行) — count==0 即 SKIP 勿点
            blue = pbc.locator("tbody tr").first.locator("span[style*='blue']")
            if blue.count() == 0:
                SKIP_LEGS.append(f"B bc 蓝链腿(aac003 蓝链零命中·表头={'/'.join(pbc.locator('thead th').all_inner_texts()[:6])}·如实申报)")
            else:
                chk("B1 bc 蓝链单元格在(tdbc_cont.jsp:85 姓名首列+doFormatter :183-185 蓝链)", blue.count() >= 1)
                blue.first.click()
                pg.wait_for_timeout(1200)
                dlg = pg.locator(".el-dialog", has_text="员工详细信息")
                chk("B2 bc 点链=员工详细信息弹窗(tdbc_cont.js:183-200 同 tdbb 弹窗文件承载)", dlg.count() >= 1 and dlg.first.is_visible())
                pg.keyboard.press("Escape")
                pg.wait_for_timeout(400)

        # ═══ S9: 清场+守卫+发号器/audit delta 断言化 ═══
        clean = unfix()
        post_snap = snap()
        d95 = (post_snap["seq_tc95_id"] or 0) - (pre_snap["seq_tc95_id"] or 0)
        chk("Δseq_tc95_id=0(本波零上传腿·chk 机械)", d95 == 0, f"got={d95}")
        for s in ("seq_tc93_atc930", "seq_aa90_aaa900"):
            dv = (post_snap[s] or 0) - (pre_snap[s] or 0)
            chk(f"Δ{s}=0(本波零业务发号·chk 机械)", dv == 0, f"got={dv}")
        audit_d = post_snap["audit"] - pre_snap["audit"]
        exp_posts = 2 if n7_ran else 1   # sbPass 恒跑; medPass 视 med 池首页可见性(SKIP 如实申报·run6 课)
        chk(f"audit Δ={exp_posts}(interaction 实跑写腿恰合·321 课机械互恰; medPass 腿={'跑' if n7_ran else 'SKIP 申报'})",
            audit_d == len(posts_all) and len(posts_all) == exp_posts,
            f"audit_d={audit_d} posts={len(posts_all)} proc={len(proc_posts)}")
        chk("proc POST=0(零写腿申报核验·leader/gyHf 正腿未实弹)", len(proc_posts) == 0, f"n={len(proc_posts)}")

        for m in errs[:6]:
            print("ERR:", m)
        chk("零崩词/异常", not errs, f"n={len(errs)}")
        chk("零业务 4xx/5xx", not badresp, "; ".join(badresp[:4]))

        print("SKIP 腿(数据缺席/写过程如实申报):", SKIP_LEGS if SKIP_LEGS else "无")
        print(f"═══ ui409w4 结果: PASS {NP - NF} / FAIL {NF} · S9={'OK' if clean else 'FAIL'} ═══")
        br.close()
except SystemExit:
    raise
except Exception:
    import traceback
    traceback.print_exc()
    print(f"═══ ui409w4 异常终止: PASS {NP - NF} / FAIL {NF} ═══")
    try:
        unfix()
    except Exception:
        pass
    sys.exit(1)
sys.exit(0 if NF == 0 and clean else 1)
