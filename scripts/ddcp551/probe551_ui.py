#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe551_ui.py — 单551 T10 流程写腿六票 UI 探针(真点击·写腿腿=DB 库证+net 载荷双证)。
C15 tdca 转入(空选门半角!/查询合同 53248 条/jumper 跳尾页/行选→confirm「确认转入？」→
  保存成功 toast+DB atc90p 清+audit Δ=1+net POST 载荷 atc90p:"")/
C23 ag·C24 bo 名单分立承载(空网格六列头分面 vis——UI 写通路不可构造: wb-pager v-if=total>0
  空态死锁(548 课成例·本叶无网格查询键·gen=真域 PROC 禁跑)=查询腿 API 承载申报形 A2/A3 已证)/
C25 处理+C26 取消处理(查询门「请校验必录项!」半角/单选门「请选择一条信息！」全角/查询真通路
  abp016=2+zzz011=jiaq+aac002 过滤+abp016 参保异议码转/confirm「确认处理？」→PRC 忠实报错
  toast「查询经办用户出错」×2+DB 零写+audit Δ=2+net 载荷 id/aae011='3'/flag 分立)/
C27 基数调整转款(三门序: 户头半角!→区划→年月/window.open 拦截 URL 形=reportId e984ac68
  +atj000=2+aaa030/aae002/aaa020 五参断言)。
夹具: tc90 1+tc9w1 2+ab01 2=987654551xx 显式段自插自清残 0(零 seq·真域零碰恒行⑫)
·UI 探针禁跑 gen/emp 真域 PROC·浏览器族禁 ulimit(448 课)·confirm 必点确定(549 课)。
用法: python3 -u probe551_ui.py <BASE> <RUN> [PGMODE=local|ssh70]
"""
import json, os, re, shlex, subprocess, sys, time
from datetime import datetime
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"  # local|ssh70(库证引锚注端恒行)
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
WORK = os.path.join(REPO, "work", "ddcp551")
os.makedirs(os.path.join(WORK, "shots"), exist_ok=True)
LOG = os.path.join(WORK, f"probe551_ui_{RUN}.log")
print(f"# BASE={BASE} run={RUN} PGMODE={PGMODE} RUN_TS={datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
out = open(LOG, "w", encoding="utf-8")
def w(s=""):
    print(s); out.write(s + "\n")

NP, NF = 0, 0
def ok(step, name, cond, extra=""):
    global NP, NF
    if not isinstance(cond, bool):  # 540 param-guard 律: cond 位非 bool=假绿破绽即报
        w(f"{step} FAIL param-guard(name={type(name).__name__},cond={type(cond).__name__}) {name}")
        NP, NF = NP + 1, NF + 1
        return
    NP, NF = (NP + 1, NF) if cond else (NP, NF + 1)
    w(f"{step} {'PASS' if cond else 'FAIL'} {name}" + (f" | {extra}" if extra else ""))

def sql(q):
    if PGMODE == "ssh70":
        r = subprocess.run(["ssh", "vodserver@172.16.0.70",
            "PGPASSWORD=rcpq_dev psql -X -A -F'|' -t -h localhost -U rcpq -d rainbow_rcpq -c " + shlex.quote(q)],
            capture_output=True, text=True, timeout=60)
        return (r.stdout or "").strip()
    r = subprocess.run(["psql", "-X", "-A", "-F|", "-t", "-h", "localhost", "-U", "rcpq",
                        "-d", "rainbow_rcpq", "-c", q],
                       capture_output=True, text=True, env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    return (r.stdout or "").strip()

# ══ 夹具常量(987654551xx 显式段·与 API 探针同段异键零碰撞·UI 专用最小集) ══
T90 = 98765455101                     # TC90 atc900(atc90p='1'→C15 清空对象·真 max=209876261<<本键=尾页)
W1A, W1B = 98765455104, 98765455106   # TC9W1 甲(zzz011=jiaq 命中)/戊(ZZZZZZZ 负向·aac002 过滤隔离)
B1, B2 = 98765455105, 98765455107     # AB01 aab001(bae011 jiaq/ZZZZZZ)
AAC2_A, AAC2_B = "98765455104x", "98765455106x"  # tc9w1.aac002 唯一证件号(视图 a.aac002 实拍)
YYM = "202612"                        # yy4 查询月=真域月(abp016='2' 真域 397 行→aac002 过滤隔离)
REQ_F919 = "REQ-f9192e418a4e4b85978d45b03f3685a7"  # C15 save(name=提交到审核·xml 实锚)
REQ_YY4 = "REQ-tdhy_cont-tc9w_bp04Store-query"     # C25/26 查询(旧 :1107)
REPORT_ID = "e984ac68-21cc-4dac-b0f0-c86bfe562ee3" # C27 M22 转译(基数调整转款)
T0 = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def audit_count(pat):
    return int(sql(f"SELECT count(*) FROM wb_audit_log WHERE action LIKE '{pat}'"
                   f" AND to_char(aae036,'YYYY-MM-DD HH24:MI:SS') >= '{T0}'") or 0)

def msgs(pg):
    return " || ".join((e.inner_text() or "").strip() for e in pg.locator(".el-message").all())

def wait_msg(pg, subs, timeout_ms=6000):
    """轮询 toast 集合至 subs 全现(549 confirm 后审门序课同族: 序不定故按集合断言)"""
    deadline = time.time() + timeout_ms / 1000
    seen = ""
    while time.time() < deadline:
        seen = msgs(pg)
        if all(s in seen for s in subs):
            return seen
        pg.wait_for_timeout(250)
    return seen

def settle(pg):
    """toast 消散防污染(3s 同子串残留=早退假 FAIL·550 r3 课)"""
    pg.wait_for_timeout(3300)

def safe_click(loc, tag):
    try:
        loc.click(timeout=8000)
        return True
    except Exception as e:
        w(f"# click[{tag}] ERR: {str(e)[:140]}")
        return False

def hover_away():
    """收 wb-dsf-tip 悬浮 popper(543 课)——复点同键前必收"""
    pg.mouse.move(20, 500)
    pg.wait_for_timeout(300)

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(accept_downloads=True)
    pg = ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:160]))
    cons = []  # Vue handler 异常吞进 console 不上 pageerror(Vue 生产模式)——console 同捕
    pg.on("console", lambda m: cons.append(f"{m.type}:{m.text[:120]}") if m.type in ("error", "warning") else None)
    net = []  # 546 课 network 抓请求定谳法: interaction/proc 全捕获(载荷全存——r1 课: CJK proc 名
    def on_req(req):   # URL 端 percent-encoded 不可作文本锚·行体 ASCII 全存方断 flag 分立)
        u = req.url
        if any(k in u for k in ("/interaction/", "/proc/", "/wb/report-pilot/")):
            net.append(f"{req.method} {u.split(BASE)[-1]} {req.post_data or ''}")
    pg.on("request", on_req)

    def vbtn(name):  # 可见按钮(get_by_role 排 hidden·546 exact 课: 子串同名分立键 exact 化)
        return pg.get_by_role("button", name=name, exact=True).first

    def pane_ths():  # 可见叶全部表头文本(TC90+名单两网格合并集·码分立断列域)
        return pg.locator(".el-tabs__content .el-tab-pane:visible .el-table__header th").all_inner_texts()

    # ══ M0 夹具落库实断(先行·tc90 尾页/yy4 行现形全靠它) ══
    sql(f"DELETE FROM tc90 WHERE atc900={T90}")
    sql(f"DELETE FROM tc9w1 WHERE atc9w0 IN ({W1A},{W1B})")
    sql(f"DELETE FROM ab01 WHERE aab001 IN ({B1},{B2})")
    sql(f"INSERT INTO tc90 (atc900, aae002, atc90p, aac003, aac001)"
        f" VALUES ({T90},'209912','1','测551丙',98765455199)")
    sql(f"INSERT INTO ab01 (aab001, bae011) VALUES ({B1},'jiaq'),({B2},'ZZZZZZ')")
    sql(f"INSERT INTO tc9w1 (atc9w0, aab001, aae002, aaa030, abp016, abp017, aac003, atc9w1, aac002)"
        f" VALUES ({W1A},{B1},'{YYM}',654531,'2','0','测551甲','3','{AAC2_A}'),"
        f" ({W1B},{B2},'{YYM}',654531,'2','0','测551戊','3','{AAC2_B}')")
    fx = sql(f"SELECT (SELECT count(*)::text FROM tc90 WHERE atc900={T90})||"
             f"(SELECT count(*)::text FROM tc9w1 WHERE atc9w0 IN ({W1A},{W1B}))||"
             f"(SELECT count(*)::text FROM ab01 WHERE aab001 IN ({B1},{B2}))")
    ok("M0", "夹具落库实断(tc90=1·tc9w1=2·ab01=2)", fx == "122", f"实断={fx}(期望 122)")
    mx = sql("SELECT max(atc900)::text || '/' || count(*)::text FROM tc90")
    acw = sql("SELECT character_maximum_length::text FROM information_schema.columns"
              " WHERE table_name='tc9w1' AND column_name='aac002'")
    w(f"# M0 diag: tc90 max/count={mx} · tc9w1.aac002 宽度={acw}")

    # ══ R0 深链 /?tab=report&sub=a(511 课恒形)+C15 转入键 vis ══
    pg.goto(f"{BASE}/?tab=report&sub=a", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1200)
    vis_in = vbtn("转入").is_visible()
    vis_q = vbtn("查询合同").is_visible()
    ok("R0", "深链 a 叶零 pageerror+转入/查询合同键 vis", not errs and vis_in and vis_q,
       f"errs={errs[:2]} 转入={vis_in} 查询合同={vis_q}")

    # ══ R1 C15 空选门「请至少选择一条数据!」半角！+门拦截零 audit ══
    au0 = audit_count(f"interaction:{REQ_F919}%")
    safe_click(vbtn("转入"), "转入@R1")
    seen = wait_msg(pg, ["请至少选择一条数据!"])
    au1 = audit_count(f"interaction:{REQ_F919}%")
    ok("R1", "C15 空选门半角！toast+零 audit(门先行不落写)",
       "请至少选择一条数据!" in seen and au1 == au0, f"msgs={seen[:70]} auditΔ={au1-au0}")
    settle(pg)

    # ══ R2 查询合同→首页 10 行+总数=DB 实数(夹具入账·跨端 tc90 行数不硬码 r1_ssh70 课) ══
    safe_click(vbtn("查询合同"), "查询合同@R2")
    n1 = 0
    for _ in range(16):
        n1 = pg.locator(".el-tab-pane:visible tbody tr").count()
        if n1 >= 5: break
        pg.wait_for_timeout(500)
    tot = ""
    for _ in range(10):
        try: tot = pg.locator(".el-pagination__total").first.inner_text()
        except Exception: tot = ""
        if "条" in tot: break
        pg.wait_for_timeout(400)
    tc90n = int(sql("SELECT count(*)::text FROM tc90"))  # M0 后=真域+夹具(本端实数)
    pages = (tc90n + 9) // 10
    ok("R2", "查询合同首页加载+总数=DB 实数(含夹具)", n1 >= 5 and str(tc90n) in tot,
       f"rows={n1} total={tot!r} db={tc90n}")

    # ══ R3 jumper 跳尾页→夹具行现形(wb-pager v-if=total>0 已活·hint 尾页锚) ══
    hint = pg.locator(".wb-pager-hint").first  # 名单网格 total=0 pager 隐藏→可见 pager 唯一=TC90
    jp = hint.locator("xpath=..").locator(".el-pagination__editor input, .el-pagination__jump input").first
    ok("R3a", "TC90 pager jumper 在役", jp.is_visible(), f"vis={jp.is_visible()}")
    jp.fill(str(pages)); jp.press("Enter")
    fx_row = pg.locator(".el-tab-pane:visible tbody tr", has_text="测551丙").first
    fxs = False
    for _ in range(16):
        try: fxs = fx_row.is_visible() and "测551丙" in fx_row.inner_text()
        except Exception: fxs = False
        if fxs: break
        pg.wait_for_timeout(500)
    if not fxs:
        w("# R3 diag net: " + " || ".join(net[-3:]))
    ok("R3b", "jumper 5325→尾页夹具行现形(pk 升序真通路)", fxs, f"vis={fxs}")

    # ══ R4 C15 写腿: 行选→转入→confirm 确认转入？→保存成功+DB 清+audit Δ=1+net 载荷 ══
    safe_click(fx_row, "行选@R4"); pg.wait_for_timeout(500)
    cur = "current-row" in (fx_row.get_attribute("class") or "")
    ok("R4a", "行选注册(current-row 显断)", cur, f"class={fx_row.get_attribute('class')!r:.60}")
    au0 = audit_count(f"interaction:{REQ_F919}%")
    n0 = len(net)
    safe_click(vbtn("转入"), "转入@R4"); pg.wait_for_timeout(600)
    mb = pg.locator(".el-message-box:visible", has_text="确认转入？")
    ok("R4b", "confirm「确认转入？」全角问号弹", mb.is_visible(), f"vis={mb.is_visible()}")
    safe_click(pg.get_by_role("button", name="确定"), "确定@R4")
    seen = wait_msg(pg, ["保存成功"])
    dbv = sql(f"SELECT coalesce(nullif(atc90p,''),'<NULL>') FROM tc90 WHERE atc900={T90}")
    keep = sql(f"SELECT coalesce(aac003,'-') FROM tc90 WHERE atc900={T90}")
    au1 = audit_count(f"interaction:{REQ_F919}%")
    payloads = [x for x in net[n0:] if REQ_F919.split("REQ-")[1] in x and x.startswith("POST")]
    pl = payloads[0] if payloads else ""
    if "保存成功" not in seen:
        w("# R4 diag net: " + " || ".join(net[-4:])[:400])
    ok("R4c", "C15 写腿 toast「保存成功」(无叹号 verbatim)", "保存成功" in seen, f"msgs={seen[:70]}")
    ok("R4d", "C15 DB 库证 atc90p 清空+余列守恒", dbv == "<NULL>" and keep == "测551丙",
       f"atc90p={dbv} aac003={keep}")
    ok("R4e", "C15 audit Δ=1(腿内基线)", au1 == au0 + 1, f"Δ={au1-au0}")
    ok("R4f", "C15 net POST 载荷(REQ+atc90p 清+tc90Store+modified)",
       '"atc90p":""' in pl and '"store":"tc90Store"' in pl and '"__state":"modified"' in pl
       and "98765455101" in pl, f"payload[:160]={pl[:160]}")
    pg.screenshot(path=os.path.join(WORK, "shots", "ui551_c15_write.png"))

    # ══ R5 C23 ag 叶: TC9U 六列头分面 vis(空网格列头=K.cols UI 证据·写通路 API 承载 A2/A3) ══
    pg.goto(f"{BASE}/?tab=report&sub=ag", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1200)
    ths = " | ".join(pane_ths())
    six = [c for c in ["atc9u0", "atc9u1", "atc9u2", "atc9u8"] if c in ths]
    ok("R5a", "C23 ag 名单=TC9U 六列分面(码分立断)", len(six) == 4,
       f"命中={six} ths[:180]={ths[:180]}")
    vis_gen = vbtn("生成名单").is_visible() and vbtn("清空条件").is_visible()
    ok("R5b", "ag 既有键零回归(生成名单/清空条件 vis)", vis_gen, f"vis={vis_gen}")

    # ══ R6 C24 bo 叶: RPT_COLS 默认列(TC9W3 全合走默认·码分立断) ══
    pg.goto(f"{BASE}/?tab=report&sub=bo", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1200)
    ths = " | ".join(pane_ths())
    six = [c for c in ["atc9w1", "atc9w2", "atc9w8"] if c in ths]
    ok("R6", "C24 bo 名单=RPT_COLS 默认列(TC9W3 全合)", len(six) == 3,
       f"命中={six} ths[:180]={ths[:180]}")

    # ══ R7 social 深链+六键区载入(social=单长页无 el-tab-pane·行定位页面级) ══
    pg.goto(f"{BASE}/?tab=social", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)
    vis_j = vbtn("基数调整转款").is_visible()
    vis_do = vbtn("处理").is_visible() and vbtn("取消处理").is_visible()
    ok("R7", "social 深链零 pageerror+C27/C25/C26 键 vis", not errs and vis_j and vis_do,
       f"errs={errs[:2]} 基数调整转款={vis_j} 处理={vis_do} 取消处理={vbtn('取消处理').is_visible()}")

    # ══ R8 C25/C26 查询门+单选门+查询真通路(abp016 码转+zzz011/aac002 net) ══
    safe_click(vbtn("处理"), "处理@R8门"); pg.wait_for_timeout(700)
    seen = wait_msg(pg, ["请选择一条信息！"])
    ok("R8a", "C25 单选门「请选择一条信息！」全角！", "请选择一条信息！" in seen, f"msgs={seen[:70]}")
    settle(pg)
    form65 = pg.locator(".el-form").filter(has_text="医保年月").first  # tab6-5 条件表单(查询/重置域内)
    ym4 = form65.locator(".el-form-item", has_text="医保年月").locator("input").first
    ym4.fill(""); pg.wait_for_timeout(300)
    safe_click(form65.get_by_role("button", name="查询", exact=True), "查询@R8门")
    pg.wait_for_timeout(700)
    seen = wait_msg(pg, ["请校验必录项!"])
    ok("R8b", "C25 查询门「请校验必录项!」半角！", "请校验必录项!" in seen, f"msgs={seen[:70]}")
    settle(pg)
    ym4.fill(YYM); pg.wait_for_timeout(300)
    ac2 = form65.locator(".el-form-item", has_text="身份证号码").locator("input").first
    ac2.fill(AAC2_A); pg.wait_for_timeout(300)
    n0 = len(net)
    safe_click(form65.get_by_role("button", name="查询", exact=True), "查询@R8q")
    row = pg.locator("tbody tr", has_text="测551甲").first  # 夹具名唯一=yy4 表行(social 无 pane 域)
    r_ok = False
    for _ in range(16):
        try: r_ok = row.is_visible() and "参保异议" in row.inner_text() and "未处理" in row.inner_text()
        except Exception: r_ok = False
        if r_ok: break
        pg.wait_for_timeout(500)
    if not r_ok:
        w("# R8 diag net: " + " || ".join(net[-3:])[:400])
    ok("R8c", "C25 查询真通路=夹具甲 1 行+码转(参保异议/未处理)", r_ok, f"vis={r_ok}")
    q_url = next((x for x in net[n0:] if REQ_YY4 in x and x.startswith("GET")), "")
    ok("R8d", "C25 查询 net(abp016=2+非 leader zzz011=jiaq+aac002 隔离)",
       "abp016=2" in q_url and "zzz011=jiaq" in q_url and f"aac002={AAC2_A}" in q_url
       and "测551戊" not in (row.inner_text() if r_ok else "T"),
       f"url={q_url[:170]}")

    # ══ R9 C25 写腿: 行选→处理→confirm 确认处理？→PRC 忠实报错 toast+DB 零写+audit Δ=1 ══
    safe_click(row, "行选@R9"); pg.wait_for_timeout(400)
    cur = "current-row" in (row.get_attribute("class") or "")
    ok("R9a", "C25 行选注册(current-row)", cur, f"class={row.get_attribute('class')!r:.60}")
    au0 = audit_count("proc:%异议处理")
    n0 = len(net)
    safe_click(vbtn("处理"), "处理@R9"); pg.wait_for_timeout(600)
    mb = pg.locator(".el-message-box:visible", has_text="确认处理？")
    ok("R9b", "confirm「确认处理？」全角问号弹", mb.is_visible(), f"vis={mb.is_visible()}")
    safe_click(pg.get_by_role("button", name="确定"), "确定@R9")
    seen = wait_msg(pg, ["查询经办用户出错"])
    dbv = sql(f"SELECT coalesce(nullif(abp017,''),'<NULL>') FROM tc9w1 WHERE atc9w0={W1A}")
    au1 = audit_count("proc:%异议处理")
    pl = next((x for x in net[n0:] if x.startswith("POST /proc/")), "")  # proc 名 URL 端 CJK 编码=r1 课
    if "查询经办用户出错" not in seen:
        w("# R9 diag net: " + " || ".join(net[-3:])[:400])
    ok("R9c", "C25 忠实报错腿 toast「查询经办用户出错」(loadUser('3') 零行)",
       "查询经办用户出错" in seen, f"msgs={seen[:80]}")
    ok("R9d", "C25 DB 零写(abp017 仍'0')+audit Δ=1", dbv == "0" and au1 == au0 + 1,
       f"abp017={dbv} Δ={au1-au0}")
    ok("R9e", "C25 net PROC 载荷(id+aae011='3' 字面量+flag='1')",
       '"id":98765455104' in pl and '"aae011":"3"' in pl and '"flag":"1"' in pl,
       f"payload={pl[:150]}")
    settle(pg)

    # ══ R10 C26 取消处理(行选尚在→flag='2' 异形分立+audit 再 Δ=1) ══
    au0 = audit_count("proc:%异议处理")
    n0 = len(net)
    safe_click(vbtn("取消处理"), "取消处理@R10"); pg.wait_for_timeout(600)
    mb = pg.locator(".el-message-box:visible", has_text="确认处理？")
    safe_click(pg.get_by_role("button", name="确定"), "确定@R10")
    seen = wait_msg(pg, ["查询经办用户出错"])
    dbv = sql(f"SELECT coalesce(nullif(abp017,''),'<NULL>') FROM tc9w1 WHERE atc9w0={W1A}")
    au1 = audit_count("proc:%异议处理")
    pl = next((x for x in net[n0:] if x.startswith("POST /proc/")), "")
    ok("R10", "C26 取消处理 flag='2' 同构异形+报错 toast+DB 零写+audit Δ=1",
       "查询经办用户出错" in seen and dbv == "0" and au1 == au0 + 1
       and '"flag":"2"' in pl and '"aae011":"3"' in pl,
       f"msgs={seen[:70]} abp017={dbv} Δ={au1-au0} payload={pl[:130]}")
    settle(pg)
    pg.screenshot(path=os.path.join(WORK, "shots", "ui551_tab65.png"))

    # ══ R11 C27 三门序: 户头(半角!)→区划→年月 ══
    safe_click(vbtn("基数调整转款"), "基数调整转款@R11g3"); pg.wait_for_timeout(700)
    seen = wait_msg(pg, ["请先选择险金户头名称!"])
    ok("R11a", "C27 门三「请先选择险金户头名称!」半角！(默认户头空)", "请先选择险金户头名称!" in seen,
       f"msgs={seen[:70]}")
    settle(pg)
    zq = pg.locator(".el-form-item", has_text="区划名称").first
    zq.locator(".el-select").hover(); pg.wait_for_timeout(600)
    safe_click(zq.locator(".el-select__caret").first, "区划 clear-icon")
    pg.wait_for_timeout(500)
    cleared = "220100000000" not in zq.inner_text()  # 选中值消失=清空显断(placeholder 类名 EP 版浮·值域唯一锚)
    if not cleared:
        w(f"# R11 diag 区划未清·select 文本={zq.inner_text()[:60]!r}")
    safe_click(vbtn("基数调整转款"), "基数调整转款@R11g2"); pg.wait_for_timeout(700)
    seen = wait_msg(pg, ["请先选择区划名称"])
    ok("R11b", "C27 门二「请先选择区划名称」+clear-icon 真清", "请先选择区划名称" in seen and cleared,
       f"msgs={seen[:70]} cleared={cleared}")
    settle(pg)
    ymz = pg.locator(".el-form-item", has_text="业务年月").first
    ymz.locator(".el-date-editor").hover(); pg.wait_for_timeout(600)
    safe_click(ymz.locator(".clear-icon").first, "年月 clear-icon")
    pg.wait_for_timeout(500)
    ym_empty = ymz.locator("input").first.input_value() == ""
    safe_click(vbtn("基数调整转款"), "基数调整转款@R11g1"); pg.wait_for_timeout(700)
    seen = wait_msg(pg, ["请先录入业务年月"])
    ok("R11c", "C27 门一「请先录入业务年月」+date clear-icon 真清",
       "请先录入业务年月" in seen and ym_empty, f"msgs={seen[:70]} ym_empty={ym_empty}")
    settle(pg)

    # ══ R12 C27 成功腿: 恢复年月/区划+选真户头→window.open 拦截 URL 五参断言 ══
    ymz.locator("input").first.fill("2026-12")
    ymz.locator("input").first.press("Enter"); pg.wait_for_timeout(500)
    ym_back = ymz.locator("input").first.input_value() == "2026-12"  # 541 课: 显示形 YYYY-MM+Enter
    zq.locator(".el-select").click(); pg.wait_for_timeout(400)
    safe_click(pg.locator(".el-select-dropdown:visible .el-select-dropdown__item",
                          has_text="220100000000").first, "区划选项")
    pg.wait_for_timeout(400)
    head_sel = pg.locator(".el-form-item", has_text="险金户头名称").first.locator(".el-select")
    head_sel.click(); pg.wait_for_timeout(500)
    safe_click(pg.locator(".el-select-dropdown:visible .el-select-dropdown__item",
                          has_text="彩虹人才开发").first, "户头选项")
    pg.wait_for_timeout(400)
    pg.evaluate("window.__openUrl = null; window.open = function(u){ window.__openUrl = String(u); return null; }")
    safe_click(vbtn("基数调整转款"), "基数调整转款@R12")
    pg.wait_for_timeout(700)
    url = pg.evaluate("window.__openUrl") or ""
    ok("R12a", "C27 年月恢复(显示形 YYYY-MM+Enter→模型 YYYYMM)", ym_back,
       f"input={ymz.locator('input').first.input_value()!r}")
    ok("R12b", "C27 window.open URL 五参(reportId e984ac68+atj000=2+aae002/aaa020/aaa030)",
       f"reportId={REPORT_ID}" in url and "atj000=2" in url and "aae002=202612" in url
       and "aaa020=220100000000" in url and "aaa030=" in url,
       f"url={url[:200]}")
    pg.screenshot(path=os.path.join(WORK, "shots", "ui551_c27_url.png"))

    # ══ Z 清场+残 0 带扫+零 pageerror/console ══
    sql(f"DELETE FROM tc90 WHERE atc900={T90}")
    sql(f"DELETE FROM tc9w1 WHERE atc9w0 IN ({W1A},{W1B})")
    sql(f"DELETE FROM ab01 WHERE aab001 IN ({B1},{B2})")
    r1 = sql(f"SELECT count(*) FROM tc90 WHERE atc900 BETWEEN 98765455100 AND 98765455200")
    r2 = sql(f"SELECT count(*) FROM tc9w1 WHERE atc9w0 BETWEEN 98765455100 AND 98765455200")
    r3 = sql(f"SELECT count(*) FROM ab01 WHERE aab001 BETWEEN 98765455100 AND 98765455200")
    ok("Z1", "残 0 带扫(tc90/tc9w1/ab01 三表)", r1 == "0" and r2 == "0" and r3 == "0",
       f"tc90={r1} tc9w1={r2} ab01={r3}")
    ok("Z2", "零 pageerror+零 console error", not errs and not cons, f"errs={errs[:2]} cons={cons[:2]}")
    br.close()

w(f"\n== probe551_ui {RUN}: PASS={NP} FAIL={NF} ==")
out.close()
sys.exit(1 if NF else 0)
