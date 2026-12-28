#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe550_ui.py — 单550 T9 tdck 2c 五票 UI 探针(真点击·写腿腿=DB 库证实断)。
C10 确认可报盘(空选门/暂存门/写腿双 toast 并发+DB 库证)/C11 过月撤销(空选门/PROC 报错 toast/
零写面)/C14 knbj 弹窗 9 列头+真下载 export.csv+空数据门/C13 关闭钮/C12 异议提交键承载翻案
(静态锚+vis 双证·票面令不点=不跑写腿)。
夹具 987654550xx 显式段自插自清残 0(零 seq·真域零碰恒行⑫)·浏览器族禁 ulimit(448 课)。
用法: python3 -u probe550_ui.py <BASE> <RUN> [PGMODE=local|ssh70]
"""
import json, os, shlex, subprocess, sys, time
from datetime import datetime
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"  # local|ssh70(库证引锚注端恒行)
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
WORK = os.path.join(REPO, "work", "ddcp550")
os.makedirs(os.path.join(WORK, "shots"), exist_ok=True)
LOG = os.path.join(WORK, f"probe550_ui_{RUN}.log")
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

YM = "209912"
A1, A2, A3 = 98765455001, 98765455002, 98765455005   # TC9U: 甲乙 atc9u8='1' 暂存·丙3='3' 已审(触发暂存门)
T1, T2 = 98765455003, 98765455004                    # TC08 atc900(atc080=A1/A2·真主键 r1 课)
AAA030, AAA020 = 1, "229900000000"
T0 = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def audit_count(pat):
    return int(sql(f"SELECT count(*) FROM wb_audit_log WHERE action LIKE '{pat}'"
                   f" AND to_char(aae036,'YYYY-MM-DD HH24:MI:SS') >= '{T0}'") or 0)

def msgs(pg):
    return " || ".join((e.inner_text() or "").strip() for e in pg.locator(".el-message").all())

def wait_msg(pg, subs, timeout_ms=6000):
    """轮询 toast 集合至 subs 全现(双 toast 并发序不定·549 confirm 后审门序课同族: 序不定故按集合断言)"""
    deadline = time.time() + timeout_ms / 1000
    seen = ""
    while time.time() < deadline:
        seen = msgs(pg)
        if all(s in seen for s in subs):
            return seen
        pg.wait_for_timeout(250)
    return seen

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(accept_downloads=True)
    pg = ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:160]))
    cons = []  # Vue handler 异常吞进 console 不上 pageerror(Vue 生产模式)——console 同捕
    pg.on("console", lambda m: cons.append(f"{m.type}:{m.text[:120]}") if m.type in ("error", "warning") else None)
    net = []  # 546 课 network 抓请求定谳法: hz/interaction/proc 全捕获(参数疑云显影)
    def on_req(req):
        u = req.url
        if any(k in u for k in ("/wb/hz/", "/interaction/", "/proc/")):
            net.append(f"{req.method} {u.split(BASE)[-1]} {(req.post_data or '')[:220]}")
    pg.on("request", on_req)

    def hover_away():
        """收 wb-dsf-tip 悬浮 popper(543 课: popper 收=mouse.move 离开形)——复点同键前必收"""
        pg.mouse.move(20, 500)
        pg.wait_for_timeout(300)

    def dom_diag(tag):
        """死点显影: 按钮中心 elementFromPoint+可见 popper 数+toast 数"""
        d = pg.evaluate("""() => {
          const b = [...document.querySelectorAll('button')].find(x => x.textContent.trim() === '确认可报盘');
          if (!b) return {found: false};
          const r = b.getBoundingClientRect();
          const el = document.elementFromPoint(r.x + r.width/2, r.y + r.height/2);
          return {found: true,
                  hit: el ? el.tagName + '|' + String(el.className).slice(0, 40) + '|' + (el.textContent || '').trim().slice(0, 14) : 'null',
                  msgs: document.querySelectorAll('.el-message').length,
                  poppers: [...document.querySelectorAll('.el-popper')]
                    .filter(p => p.getAttribute('aria-hidden') !== 'true' && p.style.display !== 'none').length};
        }""")
        w(f"# {tag} dom-diag: {json.dumps(d, ensure_ascii=False)[:220]}")

    def safe_click(loc, tag):
        try:
            loc.click(timeout=8000)
            return True
        except Exception as e:
            w(f"# click[{tag}] ERR: {str(e)[:140]}")
            return False

    def cb_click(nm):
        """勾选+注册显断(EP 勾选静默失败=假绿病灶显影)"""
        row = pg.locator(".el-table__body-wrapper tbody tr").filter(has_text=nm).first
        if not safe_click(row.locator(".el-checkbox"), f"cb:{nm}"):
            return False
        pg.wait_for_timeout(400)
        return row.locator(".el-checkbox.is-checked").count() == 1

    # ══ M0 夹具落库实断(先行·heads=tc9u 自推故夹具先于一切页面交互) ══
    sql(f"DELETE FROM tc9u WHERE atc9u0 IN ({A1},{A2},{A3})")
    sql(f"DELETE FROM tc08 WHERE atc080 IN ({A1},{A2})")
    sql(f"INSERT INTO tc9u (atc9u0, aae002, atc900, atc9u1, atc9u8, aac001, aac003, aaa030,"
        f" aaa100, aaa101, aab001, aab004) VALUES"
        f" ({A1},{YM},98765455003,'1','1','987654550011','测550甲',{AAA030},'{AAA020}','省本级',98765455011,'测550单位'),"
        f" ({A2},{YM},98765455004,'1','1','987654550012','测550乙',{AAA030},'{AAA020}','省本级',98765455011,'测550单位'),"
        f" ({A3},{YM},98765455003,'1','3','987654550013','测550丙3',{AAA030},'{AAA020}','省本级',98765455011,'测550单位')")
    sql(f"INSERT INTO tc08 (atc080, atc900, aaa000, aaa030, aaa020, aae002, aac003, aac002,"
        f" aae000, ksny, jsny, aaa300, atb931, aaa031, aaa021) VALUES"
        f" ({A1},{T1},'3',{AAA030},'{AAA020}',{YM},'测550丙','9876545500131',2026,202601,202612,300,'结算单元550','户头550','省本级'),"
        f" ({A2},{T2},'3',{AAA030},'{AAA020}',{YM},'测550丁','9876545500141',2027,202701,202712,400,'结算单元550','户头550','省本级')")
    fx = sql(f"SELECT count(*) FROM tc9u WHERE atc9u0 IN ({A1},{A2},{A3})")
    fx2 = sql(f"SELECT count(*) FROM tc08 WHERE atc080 IN ({A1},{A2})")
    ok("M0", "夹具落库实断(tc9u=3·tc08=2)", fx == "3" and fx2 == "2", f"tc9u={fx} tc08={fx2}")

    # ══ R0 深链 /?tab=hz(511 课恒形)+险种切公积金 ══
    pg.goto(f"{BASE}/?tab=hz", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1200)
    pg.locator(".el-form-item", has_text="险种").locator(".el-select").first.click()
    pg.wait_for_timeout(400)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="公积金").first.click()
    pg.wait_for_timeout(900)
    vis = lambda t: pg.locator("button", has_text=t).first.is_visible()
    ok("R0", "深链零 pageerror+五键在役(vis)", not errs and all(vis(x) for x in
       ["确认可报盘", "过月撤销", "异议提交", "跨年补缴名单"]),
       f"errs={errs[:2]} | " + " ".join(f"{x}={vis(x)}" for x in ["确认可报盘", "过月撤销", "异议提交", "跨年补缴名单"]))

    # ══ R1 年月→夹具月·刷新户头(heads=tc9u 自推→夹具户头 1 现形)·选户头/属地 ══
    pg.locator(".el-form-item", has_text="年月").locator("input").first.fill("2099-12")
    pg.locator(".el-form-item", has_text="年月").locator("input").first.press("Enter")
    pg.wait_for_timeout(500)
    pg.locator("button", has_text="刷新户头").first.click()
    pg.wait_for_timeout(900)
    pg.locator(".el-form-item", has_text="户头").locator(".el-select").first.click()
    pg.wait_for_timeout(400)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="彩虹人才开发").first.click()
    pg.wait_for_timeout(400)
    pg.locator(".el-form-item", has_text="参保属地").locator(".el-select").first.click()
    pg.wait_for_timeout(400)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="229900000000").first.click()
    pg.wait_for_timeout(400)
    safe_click(pg.locator("button", has_text="报增查询").first, "报增查询")
    n_rows = 0
    for _ in range(16):  # 行就绪轮询(r1 R1 count=0 vs R3c rows=3 时序疑云→显影)
        n_rows = pg.locator("tbody tr").filter(has_text="测550").count()
        if n_rows == 3: break
        pg.wait_for_timeout(500)
    if n_rows != 3:
        w(f"# R1 diag grid={pg.locator('.el-table').first.inner_text()[:150]!r}")
        w("# R1 diag net: " + " || ".join(net[-4:]))
    ok("R1", "报增查询=夹具 3 行(甲/乙/丙3)", n_rows == 3, f"rows={n_rows}")

    # ══ R2a C10 空选门(全角！) ══
    au0 = audit_count("interaction:REQ-tdcae_cont-tc9uStore-Commit%")
    pg.locator("button", has_text="确认可报盘").first.click()
    seen = wait_msg(pg, ["无可操作数据！"])
    au1 = audit_count("interaction:REQ-tdcae_cont-tc9uStore-Commit%")
    ok("R2a", "C10 空选门「无可操作数据！」全角！+零 audit", "无可操作数据！" in seen and au1 == au0,
       f"msgs={seen[:80]} auditΔ={au1-au0}")

    # ══ R2b C10 暂存门(勾丙3='3'→半角逗号+半角！) +门拦截零写 ══
    sel3 = cb_click("测550丙3")
    ok("R2b0", "丙3 勾选注册(is-checked)", sel3)
    hover_away()
    safe_click(pg.locator("button", has_text="确认可报盘").first, "确认可报盘@R2b")
    seen = wait_msg(pg, ["只有【暂存】状态下的数据可以进行提交,请核查!"])
    st = sql(f"SELECT string_agg(atc9u8,',') FROM tc9u WHERE atc9u0 IN ({A1},{A2})")
    if "只有【暂存】" not in seen:
        dom_diag("R2b")
        w("# R2b diag net: " + " || ".join(net[-4:]))
    ok("R2b", "C10 暂存门 toast+DB 零写(甲乙仍'1')",
       "只有【暂存】状态下的数据可以进行提交,请核查!" in seen and st == "1,1",
       f"msgs={seen[:80]} atc9u8={st}")

    # ══ R3 C10 写腿: 重置清选→勾甲乙('1'·'1')→双 toast(PROC err+提交审核成功！并发序不定=集合断言)
    #     +DB '1'→'3' 库证+audit Δ=1+名册自动重查 ══
    hover_away()
    safe_click(pg.locator("button", has_text="重置").first, "重置@R3"); pg.wait_for_timeout(500)  # ckReset
    s1 = cb_click("测550甲"); s2 = cb_click("测550乙")
    ok("R3pre", "甲乙勾选注册(is-checked)", s1 and s2, f"甲={s1} 乙={s2}")
    au0 = audit_count("interaction:REQ-tdcae_cont-tc9uStore-Commit%")
    hover_away()
    safe_click(pg.locator("button", has_text="确认可报盘").first, "确认可报盘@R3")
    seen = wait_msg(pg, ["PLS-00302", "提交审核成功！"])
    st = sql(f"SELECT string_agg(atc9u8,',') FROM tc9u WHERE atc9u0 IN ({A1},{A2})")
    au1 = audit_count("interaction:REQ-tdcae_cont-tc9uStore-Commit%")
    pg.wait_for_timeout(900)  # loadRoster 重查回填
    n_after = pg.locator("tbody tr").filter(has_text="测550").count()
    if "提交审核成功" not in seen:
        dom_diag("R3")
        w("# R3 diag net: " + " || ".join(net[-6:]))
    ok("R3a", "C10 写腿双 toast(PROC err+成功)·集合断言",
       "PLS-00302" in seen and "提交审核成功！" in seen, f"msgs={seen[:120]}")
    ok("R3b", "C10 save 腿 DB 库证(甲乙 '1'→'3')+audit Δ=1", st == "3,3" and au1 == au0 + 1,
       f"atc9u8={st} auditΔ={au1-au0}")
    ok("R3c", "C10 名册自动重查(doQuery 忠实·仍 3 行)", n_after == 3, f"rows={n_after}")
    pg.screenshot(path=os.path.join(WORK, "shots", "ui550_c10_write.png"))

    # ══ R4a C11 空选门(半角！·写腿重查后勾选已清=自然空选) ══
    au0p = audit_count("proc:%公积金过月撤销")
    hover_away()
    safe_click(pg.locator("button", has_text="过月撤销").first, "过月撤销@R4a")
    seen = wait_msg(pg, ["请选择一条数据!"])
    ok("R4a", "C11 空选门「请选择一条数据!」半角！", "请选择一条数据!" in seen, f"msgs={seen[:80]}")

    # ══ R4b C11 PROC 报错腿(勾甲→err toast PLS-00302+DB 零写+audit proc Δ=1) ══
    cb_click("测550甲")
    hover_away()
    safe_click(pg.locator("button", has_text="过月撤销").first, "过月撤销@R4b")
    seen = wait_msg(pg, ["PRC_公积金过月撤销"])  # subs 唯一性: PLS-00302 会被残留 C10 toast 提前满足(早退假象·r3 课)
    st = sql(f"SELECT atc9u8 FROM tc9u WHERE atc9u0={A1}")
    au1p = audit_count("proc:%公积金过月撤销")
    if "PLS-00302" not in seen:
        dom_diag("R4b")
        w("# R4b diag net: " + " || ".join(net[-4:]))
    ok("R4b", "C11 PROC 报错腿(errMsg 实文直出 toast)+DB 零写+audit Δ=1",
       "PLS-00302" in seen and "PRC_公积金过月撤销" in seen and st == "3" and au1p == au0p + 1,
       f"msgs={seen[:100]} atc9u8={st} auditΔ={au1p-au0p}")

    # ══ R5 C14 knbj 弹窗: 开窗即查 2 行+9 列头 verbatim(540 U3e1 同源) ══
    pg.locator("button", has_text="跨年补缴名单").first.click()
    pg.wait_for_timeout(1200)
    dlg = pg.locator(".el-dialog:visible", has_text="跨年补缴名单").first
    dlg_v = dlg.is_visible()
    cols = [c for c in ([c.inner_text().strip() for c in dlg.locator(".el-table__header th").all()] if dlg_v else []) if c]
    d_rows = dlg.locator(".el-table__body tr").count() if dlg_v else -1
    ok("R5a", "C14 弹窗开窗即查=夹具 2 行", dlg_v and d_rows == 2, f"vis={dlg_v} rows={d_rows}")
    ok("R5b", "C14 九列头 verbatim(jsp grid_1 :64-74)",
       cols == ["姓名", "公民身份号码", "补缴年份", "补缴开始年月", "补缴结束年月", "补缴基数", "结算单元名称", "险金户头名称", "区划名称"], str(cols))

    # ══ R6 C14 真下载腿(export.csv·BOM+表头九列+夹具双命中) ══
    with pg.expect_download(timeout=20000) as dl:
        dlg.locator("button", has_text="导出").first.click()
    d = dl.value
    path = d.path()
    txt = open(path, "rb").read().decode("utf-8-sig", "replace") if path else ""
    lines = [l for l in txt.splitlines() if l.strip()]
    w("# R6 net: " + " || ".join(x for x in net if "export-csv" in x)[-260:])
    ok("R6", "C14 真下载 export.csv(表头九列+夹具双命中)",
       (d.suggested_filename or "") == "export.csv" and len(lines) == 3
       and "姓名" in lines[0] and "区划名称" in lines[0]
       and "测550丙" in txt and "测550丁" in txt,
       f"file={d.suggested_filename} lines={len(lines)} head={lines[0][:60] if lines else '-'}")

    # ══ R7 C14 空数据门(弹窗重置清行→导出→全角逗号文案·零下载) ══
    dlg.locator("button", has_text="重置").first.click(); pg.wait_for_timeout(400)
    n_reset = dlg.locator(".el-table__body tr").count()
    dlg.locator("button", has_text="导出").first.click()
    seen = wait_msg(pg, ["无可导出数据，请重新设置查询条件后再导出"])
    ok("R7", "C14 空数据门(rpc.js:770 全角逗号逐字)",
       n_reset == 0 and "无可导出数据，请重新设置查询条件后再导出" in seen,
       f"rows_after_reset={n_reset} msgs={seen[:80]}")

    # ══ R8 C14 查询回填+姓名过滤 1 行 ══
    dlg.locator("button", has_text="查询").first.click(); pg.wait_for_timeout(900)
    n_q = dlg.locator(".el-table__body tr").count()
    ok("R8a", "C14 查询回填=2 行", n_q == 2, f"rows={n_q}")
    dlg.locator(".el-form-item", has_text="姓名").locator("input").first.fill("测550丙")
    dlg.locator("button", has_text="查询").first.click(); pg.wait_for_timeout(900)
    n_f = dlg.locator(".el-table__body tr").count()
    body_txt = dlg.locator(".el-table__body").inner_text()
    ok("R8b", "C14 姓名过滤=1 行(丙在丁不在)",
       n_f == 1 and "测550丙" in body_txt and "测550丁" not in body_txt,
       f"rows={n_f} body={body_txt[:60].replace(chr(10), '/')}")

    # ══ R9 C13 关闭钮(弹窗隐·EP dialog 关闭键同名 exact=弹窗域内唯一「关闭」) ══
    dlg.locator("button", has_text="关闭").first.click(); pg.wait_for_timeout(500)
    gone = pg.locator(".el-dialog:visible", has_text="跨年补缴名单").count() == 0
    ok("R9", "C13 关闭钮=弹窗隐(doClose 纯前端·位置差 toolbar→footer 承载形变)", gone)
    pg.screenshot(path=os.path.join(WORK, "shots", "ui550_knbj_closed.png"))

    # ══ R10 C12 翻案双证(静态锚+按钮 vis·票面令不点=不跑写腿) ══
    try:
        src = open(os.path.join(REPO, "rcpq-web/src/main/resources/static/js/pages/hz.js"), encoding="utf-8").read()
        static_ok = 'procPair("异议提交", "异议回盘提交"' in src
    except Exception as e:
        static_ok = False
        w(f"# R10 static read err: {e}")
    ok("R10", "C12 翻案双证(yyCommit 已承载静态锚+异议提交键 vis·不点)",
       static_ok and vis("异议提交"), f"static={static_ok} btn={vis('异议提交')}")

    # ══ Z 清场+C1 残 0(带扫) ══
    sql(f"DELETE FROM tc9u WHERE atc9u0 IN ({A1},{A2},{A3})")
    sql(f"DELETE FROM tc08 WHERE atc080 IN ({A1},{A2}) OR atc900 IN ({T1},{T2})")
    r1 = sql("SELECT count(*) FROM tc9u WHERE atc9u0 BETWEEN 98765455000 AND 98765456000")
    r2 = sql("SELECT count(*) FROM tc08 WHERE atc080 BETWEEN 98765455000 AND 98765456000"
             " OR atc900 BETWEEN 98765455000 AND 98765456000")
    ok("Z1", "残 0 带扫(tc9u/tc08 双列)", r1 == "0" and r2 == "0", f"tc9u={r1} tc08={r2}")
    ok("Z2", "零 pageerror+零 console error", not errs and not cons, f"errs={errs[:2]} cons={cons[:2]}")
    br.close()

w(f"\n== probe550_ui {RUN}: PASS={NP} FAIL={NF} ==")
out.close()
sys.exit(1 if NF else 0)
