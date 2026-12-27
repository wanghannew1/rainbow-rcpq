#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe542_ui.py — 单542 T3 杂项读腿七票 UI 探针(真点击·真通路·零夹具写腿)。

Y #35/#36 yue(df 打印门链两门半角!+popup 38377d9d para 序+导出台账 download 文件名+dfLoad)
I #37 insure(tc08 网格九列+查询明细+导出下拉 download+证号条件)
S #38 salary(tdix 门1 半角!+门2 行选全角!+工资明细弹窗九列+打开即查+关闭)
B C16-C18 emplq bo(C16 行选门+atc909 门二态+C17 恒首行三态+C18 零门 popup+zzid 空格 quirk)
+tip 悬停抽 2。浏览器族: 禁 ulimit(448 课)·btn 同名键恒裸 .last(恒行③)。
用法: python3 -u probe542_ui.py <BASE> <RUN> [local|ssh70]
"""
import json, os, re, subprocess, sys, time
from datetime import datetime
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"
WORK = "/home/ubuntu/github/rainbow-rcpq/work/ddcp542"
os.makedirs(f"{WORK}/shots", exist_ok=True)
LOG = f"{WORK}/probe542_ui_{RUN}.log"
print(f"# BASE={BASE} run={RUN} PGMODE={PGMODE} RUN_TS={datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
out = open(LOG, "w", encoding="utf-8")
def w(s=""):
    print(s); out.write(s + "\n")

NP, NF = 0, 0
def ok(step, name, cond, extra=""):
    global NP, NF
    if isinstance(name, bool):  # param-guard 律(540 r5 恒行): 三参错位=cond 位串恒 truthy 假绿
        step, rest = (step.split(" ", 1) + [""])[:2]
        step, name, cond, extra = step, rest, name, cond
    if not isinstance(cond, bool):
        w(f"{step} FAIL param-guard(name={type(name).__name__},cond={type(cond).__name__}) {name}")
        NP, NF = NP + 1, NF + 1
        return
    NP, NF = (NP + 1, NF) if cond else (NP, NF + 1)
    w(f"{step} {'PASS' if cond else 'FAIL'} {name}" + ((" | " + str(extra)[:200]) if extra else ""))

def msg_text(pg):
    return " || ".join((e.inner_text() or "").strip() for e in pg.locator(".el-message").all())

def pick_select(pg, label, nth=0):
    """EP select 五形定谳(本单 mini2-30 现场课链): focus 开下拉(placeholder span 拦 pointer·
    wrapper click 非 filterable 不 toggle·Enter 对 filterable 空 query 不接·item 直点两形通吃)→
    AD×(1+nth) 高亮→hover item 直点选中。nth=键盘步进锚选特定项(fill 筛选形废=mini24)。"""
    fi = pg.locator(".el-form-item:visible", has_text=label)
    (fi.locator("input").first if fi.count()
     else pg.locator(f".el-select input[placeholder='{label}']").first).focus()
    pg.wait_for_timeout(200)
    for _ in range(2 + max(0, nth)):  # 首按=开下拉·次按=高亮首项(mini19 正形·r14 课 AD×1 只开不高亮)·+nth=步进
        pg.keyboard.press("ArrowDown"); pg.wait_for_timeout(150)
    pg.wait_for_timeout(400)
    item = pg.locator(".el-select-dropdown__item.is-hovering:visible").first  # :visible=teleport 残留 DOM 课(r15: 旧 popper is-selected 残留恒在 DOM)
    if item.count():
        item.click(); pg.wait_for_timeout(400)

def sql_anchor(q, pgmode):
    """动态锚自探(475 课): local=psql 直查·ssh70=ssh 通道 psql(512 课 PGMODE 词表)"""
    if pgmode == "ssh70":
        import shlex
        r = subprocess.run(["ssh", "vodserver@172.16.0.70",
            "PGPASSWORD=rcpq_dev psql -X -A -t -h localhost -U rcpq -d rainbow_rcpq -c " + shlex.quote(q)],
            capture_output=True, text=True, timeout=60)
        if r.returncode != 0: raise RuntimeError("ssh70 psql: " + r.stderr[:200])
        return r.stdout.strip()
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-A", "-t", "-c", q],
        capture_output=True, text=True, env=dict(os.environ, PGPASSWORD="rcpq_dev"))
    if r.returncode != 0: raise RuntimeError("psql: " + r.stderr[:200])
    return r.stdout.strip()

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(accept_downloads=True)
    pg = ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:120]))

    # ═══════ Y 段 #35/#36 yue ═══════
    pg.goto(f"{BASE}/?tab=yue", wait_until="networkidle", timeout=45000)
    pg.wait_for_timeout(1500)
    btn = lambda t: pg.locator("button:visible", has_text=t).last  # 恒行③: 跨区同名恒裸 .last(前提=可见集合·r7 S3 课: 隐藏 pane 同名键在 DOM 尾时裸 .last 撞不可见)
    ok("Y1 #35/#36 三键+ttype 域在役",
       all(btn(t).is_visible() for t in ["打印汇总表", "导出台账", "查询垫付台账"])
       and pg.locator(".el-form-item", has_text="月转款类别").count() >= 1,
       f"打印={btn('打印汇总表').is_visible()} 导出={btn('导出台账').is_visible()} 查询={btn('查询垫付台账').is_visible()}")
    # Y2 #35 门1(ym 预填 202611·aaa030 null→「请校验必录项!」半角)
    btn("打印汇总表").click(); pg.wait_for_timeout(500)
    mt = msg_text(pg)
    ok("Y2 #35 门1 请校验必录项!(半角)", "请校验必录项!" in mt and "请校验必录项！" not in mt, mt)
    # Y3 选户头→门2 dft 空「请选择月转款类别!」半角
    pick_select(pg, "户头")
    btn("打印汇总表").click(); pg.wait_for_timeout(500)
    mt = msg_text(pg)
    ok("Y3 #35 门2 请选择月转款类别!(半角)", "请选择月转款类别!" in mt and "月转款类别！" not in mt, mt)
    # Y4 ttype 选(AD×2 首项=11 社保·mini11 证 popup)→popup 38377d9d+para 序 verbatim
    pick_select(pg, "月转款类别")
    try:
        with pg.expect_popup(timeout=8000) as pop:
            btn("打印汇总表").click()
        u = pop.value.url
        ok("Y4 #35 popup 38377d9d+para 序(aaa030&aae002&ttype)",
           "reportId=38377d9d-ba4e-492e-be7b-629a296ae34f" in u and "aaa030=" in u and "aae002=" in u and "ttype=" in u, u)
    except Exception as e:
        ok("Y4 #35 popup 38377d9d+para 序(aaa030&aae002&ttype)", False, f"ERR:{str(e)[:120]}")
    # Y5 #36 导出台账→download 文件名
    try:
        with pg.expect_download(timeout=8000) as dl:
            btn("导出台账").click()
        ok("Y5 #36 导出台账 download 文件名(月垫付台账.csv)", dl.value.suggested_filename == "月垫付台账.csv", dl.value.suggested_filename)
    except Exception as e:
        ok("Y5 #36 导出台账 download 文件名(月垫付台账.csv)", False, f"ERR:{str(e)[:120]}")
    # Y6 dfLoad 真查询(户头已选→行集 log)
    btn("查询垫付台账").click(); pg.wait_for_timeout(2500)
    kv = " || ".join((e.inner_text() or "") for e in pg.locator(".kv").all())
    ok("Y6 dfLoad 真查询行集 log", "垫付台账" in kv and "行" in kv, kv[:150])
    pg.screenshot(path=f"{WORK}/shots/ui542_yue_{RUN}.png")

    # ═══════ I 段 #37 insure ═══════
    pg.goto(f"{BASE}/?tab=insure", wait_until="networkidle", timeout=45000)
    pg.wait_for_timeout(1500)
    ok("I1 #37 查询明细键+导出下拉+九列表头锚在役",
       btn("查询明细").is_visible() and btn("导出").last.is_visible()
       and pg.locator("th", has_text="公民身份号码").count() > 0
       and pg.locator("th", has_text="补缴基数").count() > 0,
       f"查询={btn('查询明细').is_visible()} 导出={btn('导出').last.is_visible()}")
    btn("查询明细").click(); pg.wait_for_timeout(2500)
    kv = " || ".join((e.inner_text() or "") for e in pg.locator(".kv").all())
    ok("I2 #37 查询明细行集 log", "补收基数明细" in kv, kv[:150])
    try:
        with pg.expect_download(timeout=8000) as dl:
            pg.locator(".el-dropdown", has_text="导出").last.locator("button").first.click()
        ok("I3 #37 服务端导出 download(export.csv)", dl.value.suggested_filename.endswith(".csv"), dl.value.suggested_filename)
    except Exception as e:
        ok("I3 #37 服务端导出 download(export.csv)", False, f"ERR:{str(e)[:120]}")
    pg.locator(".el-form-item", has_text="公民身份号码").locator("input").first.fill("999999999999999999")
    btn("查询明细").click(); pg.wait_for_timeout(2000)
    kv = " || ".join((e.inner_text() or "") for e in pg.locator(".kv").all())
    ok("I4 #37 证号条件 0 行(等值 filter)", "0 行" in kv, kv[:150])
    pg.screenshot(path=f"{WORK}/shots/ui542_insure_{RUN}.png")

    # ═══════ S 段 #38 salary tdix ═══════
    pg.goto(f"{BASE}/?tab=salary&sub=tdix", wait_until="networkidle", timeout=45000)
    pg.wait_for_timeout(1500)
    ok("S1 #38 工资明细键在役", btn("工资明细").is_visible(), f"vis={btn('工资明细').is_visible()}")
    # S2 门1(atb930/dbegin/dend 全空→「请校验必录项!」半角)
    btn("工资明细").click(); pg.wait_for_timeout(500)
    mt = msg_text(pg)
    ok("S2 #38 门1 请校验必录项!(半角)", "请校验必录项!" in mt and "请校验必录项！" not in mt, mt)
    # S3 锚自探(tc93_pjgz 存量行·读腿批零 PRC 写腿=查询条件锚到已有结果行)→
    # UI 选第 n 项→域内 placeholder 提真选中单元号→反查有行月(nth 循环·r16/17 课:
    # /wb/settle-units 无 ORDER BY 两次请求序漂=fetch idx 锚错位选无行单元→0 行)
    have = {int(x) for x in sql_anchor("SELECT DISTINCT atb930 FROM tc93_pjgz WHERE atb930 IS NOT NULL", PGMODE).splitlines() if x.strip()}
    ok("S3a #38 锚 tc93_pjgz 有行单元集(" + PGMODE + ")", bool(have), f"{len(have)}单元")
    a930 = a_dbeg = a_dend = ""
    for attempt in range(8):
        pick_select(pg, "结算单元", nth=attempt)
        ph = pg.evaluate("""() => { const fis = Array.from(document.querySelectorAll('.el-form-item'))
            .filter(e => e.innerText.includes('结算单元') && e.offsetParent !== null);
          const p = fis.length ? fis[0].querySelector('.el-select__placeholder') : null;
          return p && !p.className.includes('is-transparent') ? p.innerText.trim() : ''; }""")
        m = re.match(r"(\d+)", ph)
        if m and int(m.group(1)) in have:
            a930 = m.group(1)
            break
    ok("S3b #38 UI 选中单元锚∩有行集", bool(a930), f"attempt={attempt} atb930={a930}")
    arow = sql_anchor(f"SELECT dbegin, dend FROM tc93_pjgz WHERE atb930={a930} ORDER BY dbegin DESC LIMIT 1", PGMODE)
    a_dbeg, a_dend = (arow.split("|") + ["", ""])[:2]
    from datetime import datetime as _dt
    for lb, ymv in [("计费开始月", f"{a_dbeg[:4]}-{a_dbeg[4:]}"), ("计费结束月", f"{a_dend[:4]}-{a_dend[4:]}")]:
        wrap = pg.locator(".el-form-item:visible", has_text=lb).locator("input").first
        wrap.fill(ymv); pg.wait_for_timeout(200)
        wrap.press("Enter"); pg.wait_for_timeout(600)  # 恒行④: EP month 手输=fill 显示形+Enter(mini13 证·600ms=commit 竞态窗 mini31 课)
    btn("查询").last.click()
    for _ in range(16):  # 行数轮询(433 课响应腿轮询制·月 commit 竞态 0 行间歇 mini25/31 双证)
        pg.wait_for_timeout(500)
        if pg.locator(".el-table__row:visible").count() > 0:
            break
    pg.wait_for_timeout(800)
    btn("工资明细").click(); pg.wait_for_timeout(500)
    mt = msg_text(pg)
    ok("S3 #38 门2 请选择一条人员信息！(全角)", "请选择一条人员信息！" in mt and "请选择一条人员信息!" not in mt, mt)
    # S4 行选→弹窗开(工资明细九列+打开即查·行选 :visible 限定=多 pane 同名网格课同 S3·wait 600=晚点发 current-change)
    row = pg.locator(".el-table__row:visible").first
    if row.count():
        row.click(); pg.wait_for_timeout(600)
    btn("工资明细").click(); pg.wait_for_timeout(2500)
    mt = msg_text(pg)  # 弹窗门反弹诊断(S4 vis=False 分诊: 门1/门2 vs 真开)
    dlg = pg.locator(".el-dialog", has_text="工资明细").last
    dlg_vis = dlg.is_visible()
    heads = [dlg.locator("th", has_text=t).count() for t in ["工资年月", "应发工资", "实发工资", "公积金个人缴存", "工资来源"]]
    ok("S4 #38 弹窗开+九列锚(打开即查)", dlg_vis and all(h > 0 for h in heads),
       f"vis={dlg_vis} th={heads} rows={dlg.locator('.el-table__row').count()} msg={mt[:60]}")
    # S5 弹窗关闭键
    dlg.locator("button", has_text="关闭").last.click(); pg.wait_for_timeout(600)
    ok("S5 #38 弹窗关闭", not dlg.is_visible(), "")
    pg.screenshot(path=f"{WORK}/shots/ui542_salary_{RUN}.png")

    # ═══════ B 段 C16-C18 emplq bo ═══════
    pg.goto(f"{BASE}/?tab=emplq&sub=bo", wait_until="networkidle", timeout=45000)
    pg.wait_for_timeout(2000)
    btnb = lambda t: pg.locator("button", has_text=t).last
    ok("B1 C16-C18 三打印键在役",
       all(btnb(t).is_visible() for t in ["打印解除证明书", "打印生活补助表", "打印失业登记证明书"]),
       " | ".join(f"{t}={btnb(t).is_visible()}" for t in ["打印解除证明书", "打印生活补助表", "打印失业登记证明书"]))
    # B2 C16 门1(行未选)
    btnb("打印解除证明书").click(); pg.wait_for_timeout(500)
    mt = msg_text(pg)
    ok("B2 C16 门1 请选择一条员工信息!(半角)", "请选择一条员工信息!" in mt and "员工信息！" not in mt, mt)
    # B3 bo 查询→行选首行→C16 二态(atc909∈{01,02}→popup zzid 空格 quirk / else 门2 半角逗号·行选 :visible)
    pg.locator("button:visible", has_text="查询").last.click(); pg.wait_for_timeout(3500)
    row = pg.locator(".el-table__row:visible").first
    if row.count():
        row.click(); pg.wait_for_timeout(400)
    c16_state = "none"
    try:
        with pg.expect_popup(timeout=2500) as pop:
            btnb("打印解除证明书").click()
        u = pop.value.url
        c16_state = f"popup {u}"
        pop.value.close(); pg.wait_for_timeout(400)  # 关窗释放命名窗 "a"(B4/B5 复用同窗=无新 popup 事件 r18 课)
    except Exception:
        mt = msg_text(pg)
        c16_state = f"msg {mt[:80]}"
    ok("B3 C16 行选二态(popup 89d166e1+zzid 空格 quirk / 门2 半角逗号)",
       ("89d166e1" in c16_state and ("zzid=%20" in c16_state or "zzid= " in c16_state))
       or ("合同终止尚未审核通过,不能进行打印!" in c16_state), c16_state)
    # B4 C17 恒首行三态(一级门/二级门/popup 2ce3db7c)
    c17_state = "none"
    try:
        with pg.expect_popup(timeout=2500) as pop:
            btnb("打印生活补助表").click()
        c17_state = f"popup {pop.value.url[:120]}"
        pop.value.close(); pg.wait_for_timeout(400)
    except Exception:
        mt = msg_text(pg)
        c17_state = f"msg {mt[:100]}"
    ok("B4 C17 恒首行三态(非农村户籍! / 不享受失业金! / popup 2ce3db7c)",
       ("非农村户籍无法打印!" in c17_state) or ("不享受失业金无法打印!" in c17_state) or ("2ce3db7c" in c17_state), c17_state)
    # B5 C18 零门恒首行 popup
    try:
        with pg.expect_popup(timeout=2500) as pop:
            btnb("打印失业登记证明书").click()
        u = pop.value.url
        pop.value.close(); pg.wait_for_timeout(300)
        ok("B5 C18 零门 popup 9e445be4+atc900(恒首行)", "9e445be4" in u and "atc900=" in u, u)
    except Exception as e:
        ok("B5 C18 零门 popup 9e445be4+atc900(恒首行)", False, f"ERR:{str(e)[:120]}")
    pg.screenshot(path=f"{WORK}/shots/ui542_bo_{RUN}.png")

    # ═══════ T 段 tip 悬停抽 2(541 先例形: hover 按钮读 .el-popper:visible·非 tip 容器) ═══════
    pg.goto(f"{BASE}/?tab=yue", wait_until="networkidle", timeout=45000)
    pg.wait_for_timeout(1200)
    for tag, host, needle in [("T1 #35 tip", pg.locator("button", has_text="打印汇总表").last, "tdce_cont.js doPrint"),
                              ("T2 #36 tip", pg.locator("button", has_text="导出台账").last, "toolbar export=1")]:
        try:
            host.hover(); pg.wait_for_timeout(900)
            pop_t = pg.locator(".el-popper:not([style*='display: none'])").last.inner_text()
            ok(tag + " 悬停 note 锚", needle in pop_t, pop_t[:100])
        except Exception as e:
            ok(tag + " 悬停 note 锚", False, f"ERR:{str(e)[:100]}")

    ok("Z 页面 JS 错误计数=0", len(errs) == 0, " || ".join(errs[:4]))
    w("")
    w(f"==== probe542_ui {RUN} PASS={NP} FAIL={NF} RUN_TS={datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ====")
    out.close(); br.close()
    sys.exit(1 if NF else 0)
