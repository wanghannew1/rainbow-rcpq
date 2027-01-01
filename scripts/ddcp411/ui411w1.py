#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui411w1.py — 单411 子波1 UI 探针(matters tdic 退休申报写腿三键 17 域)。
缺口权威=新旧页面差异台账/83-tdic-退休申报.md ②段逐域 17 缺(aac002/aac003/aac004/bab305/aab004/
aae005/atb931/aac007/aaa031/atc101/atc102/atc104/atc107/aae013/aae036/aae019/aae020)+④按键 3
(btn_add 新增/btn_save 审批/btn_del 删除·jsp:184-186); 旧源实文=tdic_cont.js:1-97 亲读(铁律10)。
新承载=网格选行+弹窗编辑(dab/I071 先例·承载形变申报): 工具栏 新增(icAdd=resetForm :34-47 等义)/
修改(icMod=qsSelect :10-22 等义·网格选行→aac001 载行)/删除(icDel=doDel :70-97 等义), 弹窗内
审批(icSave=doSave :48-69 等义·旧 btn_save label verbatim)+检索选人区(icQSearch=jsid_aac002 QS
configId=v_tc90_tb90_tb93_1 等义·iwQSearch 先例同构)。
写腿实弹: ①新增腿=完整提交→落库行键值抽查(TC10.atc100=SEQ 显式预期值断言·恒行7 发号器 delta
断言化) ②删除腿=confirm 中介(409w4 课1: 触发响应的点击在 expect_response 内)→物理删(TC10 无
逻辑删列=铁律8 候选改造清单·如实申报) ③dup 门腿(修改态恒被拦=旧 :50-54 无自我排除直译·候认①)。
夹具: 单插 tc90 marker 行(atc900=990050553 显式键)+真实父母链(tb90/tb93/ab01 只读复用)=视图
行源全链(409w1 课); tc10 申报行=SEQ 发号值捕获+marker 双谓词清场(aae013 marker 谓词·不动他人行)。
门腿: 未选人/空选/未申报人/atc104='2'/dup/取消支 全验。
audit Δ == interaction POST 数(=2·321 课机械互恰); proc POST=0; seq_tc10_atc100 全程净 delta=+1。
跑法: cd /home/ubuntu/github/rainbow-rcpq && timeout 600 python3 -u scripts/ddcp411/ui411w1.py [BASE] [RUN] [PGMODE] 2>&1 | tee work/ddcp411/ui411w1_<local|70>_runN.log
  BASE 默认 http://localhost:8080 ; .70 实弹: http://172.16.0.70:18080
  PGMODE local | ssh70 (405 课: ssh 单 argv+shlex.quote)。(403 课: 护栏仅 timeout+tee+PIPESTATUS)"""
import re, shlex, subprocess, sys, time, urllib.parse
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"
DSN = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
SSH = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "vodserver@172.16.0.70"]
MARK = "探针411"
ID_PREFIX = "2201011990010156"          # marker 身份证前缀(检索用·FIX 门① 全域唯一检)
ID_FULL = ID_PREFIX + "21"              # 220101199001015621
TC90_KEY = 990050553                    # 夹具 tc90.atc900 显式键(1e7 段)
REQ_Q = "REQ-a7e07973764549e49c7ff812819e380d"
REQ_S = "REQ-1f5d7e326a8b45b6bc97c7b94dfa85d3"
NP, NF = 0, 0

def psql_args(q):
    if PGMODE == "ssh70":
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

def seq10():
    v = sql("SELECT last_value FROM seq_tc10_atc100")
    return int(v) if v and v != "NULL" else None

def tc10_resid():
    return sql(f"SELECT COUNT(1) FROM tc10 WHERE aac002='{ID_FULL}'")

def fix():
    # ── FIX 门②: 我族 marker 重入自清(崩溃残留兜底·先清后检=重入幂等) ──
    sql(f"DELETE FROM tc90 WHERE atc900={TC90_KEY}")
    sql(f"DELETE FROM tc10 WHERE aac002='{ID_FULL}' AND aae013 LIKE '{MARK}%'")
    # ── FIX 门①: 非我族占用 FAIL-FAST 检(marker 前缀视图域唯一[真实域必空]+我族清后归零) ──
    gates = [
        ("视图 marker 前缀空域(真实域)", sql(f"SELECT COUNT(1) FROM v_tc90_tb90_tb93 WHERE aac002 LIKE '{ID_PREFIX}%'") == "0"),
        ("tc10 marker 人清后归零", tc10_resid() == "0"),
        ("tc90 夹具显式键空域", sql(f"SELECT COUNT(1) FROM tc90 WHERE atc900={TC90_KEY}") == "0"),
    ]
    bad = [n for n, ok in gates if not ok]
    if bad:
        print(f"FIX-ABORT 非我族占用/前置不满足: {bad}")
        sys.exit(2)
    # 真实父母链挑选(只读复用·不插): tb90(atb900 bae_void='0')×tb93(atb930 同 atb900)×ab01(任意真实行)
    par = sql("SELECT atb900||','||atb930 FROM v_tc90_tb90_tb93 WHERE atb900 IS NOT NULL AND atb930 IS NOT NULL LIMIT 1")
    aac001 = sql("SELECT aac001 FROM tc90 WHERE aac001 IS NOT NULL AND aac001<90000000 ORDER BY aac001 DESC LIMIT 1")
    if not par or not aac001:
        print("FIX-ABORT 真实父母链挑选失败(空视图/空 aac001)")
        sys.exit(2)
    atb900, atb930 = par.split(",")
    # aab001 锚勘正(run3 课·viewdef 实文定谳): 视图暴露的 aab001 源=tb90.aab001(viewdef :65)非 tc90.aab001
    # (tc90.aab001 只作 join 满足件·viewdef :191 join 条件)——run2/3 F6 之祸: 夹具 tc90.aab001 取 ab01
    # 首行(243)而视图行暴露 tb90 侧(146)→断言锚 243 vs 落库 146 假 FAIL。夹具 aab001 改取 tb90 父行实值
    # =join 件+视图暴露值+icPick 复制源三方一致
    aab001 = sql(f"SELECT aab001 FROM tb90 WHERE atb900={atb900} AND aab001 IS NOT NULL LIMIT 1")
    if not aab001:
        print("FIX-ABORT tb90 父行 aab001 空")
        sys.exit(2)
    # 单插 tc90 marker 行(atc900 显式键·aac007 略=display 面可空)→视图行源全链=tb90⋈tb93⋈tc90⋈ab01
    # aac001 必带(run1 课②: 漏列→视图行 aac001=null→IC_COPY null→tc10 落 aac001 null→icMod 载行通路断)
    sql(f"INSERT INTO tc90 (atc900, atb900, atb930, aab001, aac001, aac002, aac003, aac004, bab305, aae005) VALUES "
        f"({TC90_KEY}, {atb900}, {atb930}, {aab001}, {aac001}, '{ID_FULL}', '{MARK}甲', '1', '{MARK}户', '13800004110')")
    chk("FIX 夹具在(tc90 marker 行+视图可见+aac001/aab001 两锚=视图实值)",
        sql(f"SELECT COUNT(1) FROM tc90 WHERE atc900={TC90_KEY}") == "1"
        and sql(f"SELECT COUNT(1) FROM v_tc90_tb90_tb93 WHERE aac002='{ID_FULL}' AND aac001={aac001} AND aab001={aab001}") == "1")
    return {"atb900": atb900, "atb930": atb930, "aab001": aab001, "aac001": aac001}

def unfix(atc100_cap):
    # 清场=显式键(atc100 捕获值/atc900 显式键)+marker 双谓词(禁业务值匹配·只清我族)
    if atc100_cap:
        sql(f"DELETE FROM tc10 WHERE atc100={atc100_cap}")
    sql(f"DELETE FROM tc10 WHERE aac002='{ID_FULL}' AND aae013 LIKE '{MARK}%'")
    sql(f"DELETE FROM tc90 WHERE atc900={TC90_KEY}")
    res = (tc10_resid() + "|" + sql(f"SELECT COUNT(1) FROM tc90 WHERE atc900={TC90_KEY}"))
    print(f"S9 ui 清场残(tc10|tc90)={res} (须 0|0)")
    return res == "0|0"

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

def wait_quiet(pg, tmo=6000):
    # EP toast 3s 自消衰减: 精确对拍前等全场静(+300ms 二次确认)防上一腿残留 toast 假阳
    end = time.time() + tmo / 1000
    while time.time() < end:
        if pg.locator(".el-message").count() == 0:
            pg.wait_for_timeout(300)
            if pg.locator(".el-message").count() == 0:
                return True
        pg.wait_for_timeout(300)
    return False

def poll_rows(pg, scope, want, tries=30):
    # 331 课大视图轮询: 30×500ms≤15s 勿固定 wait
    for _ in range(tries):
        if scope.locator("tbody tr", has_text=want).count() >= 1:
            return True
        pg.wait_for_timeout(500)
    return False

def box_wait_msg(pg, want, tmo=9000):
    # run8 课(J17): confirm 过渡期 box_wait 即真→读旧框; 改等指定文本
    end = time.time() + tmo / 1000
    while time.time() < end:
        if pg.locator(".el-message-box:visible").count():
            try:
                if want in pg.locator(".el-message-box:visible .el-message-box__message").first.inner_text():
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

def fval(d, label):
    # 弹窗 form-item label 精确定位→input 值
    return d.locator(".el-form-item", has_text=label).first.locator("input").first.input_value()

def grid_filter(pg, pane, col, val):
    # 快捷条件行: 条件列 select(nth0)→值 input→匹配默认 eq→查询
    pick_opt(pg, pane, 0, col)
    pane.locator(".el-form-item", has_text="值").first.locator("input").first.fill(val)
    pane.get_by_role("button", name="查询").click()

def uurl(u):
    return urllib.parse.unquote(u)

posts_all = []   # POST /interaction/* (audit Δ 机械互恰集·预期恰 2=新增+删除)
proc_posts = []  # POST /proc/* (预期 0)
errs, badresp = [], []

try:
    seq_pre = seq10()
    PAR = fix()
    audit_pre = int(sql("SELECT COUNT(1) FROM wb_audit_log WHERE action NOT LIKE 'auth:%'") or 0)  # 单585 改④: 排除登录腿 auth 行(登录留痕非业务写腿·Δ 互恰=业务 POST 数)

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

        pg.goto(f"{BASE}/?tab=matters&sub=tdic", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1200)
        pane = pg.locator("#pane-tdic")

        # ═══ A: 键位三键(tab 活+网格查询通+新增/修改/删除在) ═══
        chk("A1 tdic 页签活+网格行在", pane.locator("tbody tr").count() >= 1,
            f"rows={pane.locator('tbody tr').count()}")
        chk("A2 工具栏新增键", pane.get_by_role("button", name="新增", exact=True).count() == 1)
        chk("A3 工具栏修改键", pane.get_by_role("button", name="修改", exact=True).count() == 1)
        chk("A4 工具栏删除键", pane.get_by_role("button", name="删除", exact=True).count() == 1)

        # ═══ D: icMod 空选门(新侧防御·文案=通用门族) ═══
        pane.get_by_role("button", name="修改", exact=True).click()
        chk("D1 修改空选门「请选择一条数据!」", wait_msg(pg, "请选择一条数据!"), "toast 未现")

        # ═══ B: icAdd 新增态(17 域+经办四件默认+检索区) ═══
        pane.get_by_role("button", name="新增", exact=True).click()
        ok_b = dlg_open(pg)
        chk("B1 新增弹窗「退休申报」开", ok_b and dlg(pg).locator(".el-dialog__title", has_text="退休申报").count() >= 1)
        if ok_b:
            d = dlg(pg)
            chk("B2 检索区 placeholder=旧 defaultText verbatim",
                d.locator("input[placeholder='输入公民身份号码或姓名查询已审批的信息']").count() == 1)
            # 人员信息 9 域 label 逐字(jsp :46-:105 desc verbatim)
            for lab in ("公民身份号码", "姓名", "性别", "户口所在地",
                        "单位名称", "联系电话", "结算单元名称",
                        "参加工作时间", "险金户头名称"):
                chk(f"B3 人员信息域 {lab}", d.locator(".el-form-item", has_text=lab).count() >= 1)
            # 退休信息 8 域 label 逐字(jsp :107-:176·atc101/107=旧 _customlabel 文本 verbatim)
            for lab in ("是否社保本单位退休", "申请退休年月", "审批退休标识",
                        "是否医保本单位退休", "备注", "经办日期",
                        "经办人", "经办机构"):
                chk(f"B4 退休信息域 {lab}", d.locator(".el-form-item", has_text=lab).count() >= 1)
            chk("B5 人员信息带出域 readonly(disabled)",
                d.locator(".el-form-item", has_text="单位名称").first.locator("input").first.is_disabled())
            chk("B6 经办四件默认: aae019 非空+aae036 非空(resetForm :36-41)",
                fval(d, "经办人") != "" and fval(d, "经办日期") != "",
                f"019={fval(d, '经办人')!r} 036={fval(d, '经办日期')!r}")
            # B7 行为级判定(run1 课: is-disabled 类名不稳定→点击后零可见下拉=disabled 实证)
            sel104 = d.locator(".el-form-item", has_text="审批退休标识").first.locator(".el-select").first
            sel104.click()
            pg.wait_for_timeout(400)
            dd104 = pg.locator(".el-select-dropdown:visible").count()
            if dd104:
                pg.keyboard.press("Escape")
                pg.wait_for_timeout(300)
            chk("B7 审批退休标识 disabled(点击零下拉=行为级·旧 meta readonly='true')", dd104 == 0,
                f"dropdown 可见数={dd104}")

        # ═══ C: icSave 未选人门(旧空人行直批=孤儿 TC10 quirk 不搬→防御门·R287 申报) ═══
        dlg(pg).get_by_role("button", name="审批", exact=True).click()
        chk("C1 新增未选人门「请先检索并选择员工!」", wait_msg(pg, "请先检索并选择员工!"), "toast 未现")
        chk("C2 零 POST(门拦)", len(posts_all) == 0, f"posts={posts_all}")

        # ═══ E: icQSearch 检索选人区(旧 jsid_aac002 QS 等义)→icPick 带出 ═══
        d = dlg(pg)
        d.locator("input[placeholder='输入公民身份号码或姓名查询已审批的信息']").fill(ID_PREFIX)
        d.get_by_role("button", name="检索").click()
        chk("E1 检索出夹具行(身份证号列)", poll_rows(pg, d, ID_FULL), "qRows 无 marker 行")
        d.locator("tbody tr", has_text=ID_FULL).first.click()
        pg.wait_for_timeout(400)
        d.get_by_role("button", name="带入该员工").click()
        pg.wait_for_timeout(500)
        chk("E2 带出: aac002 全号", fval(d, "公民身份号码") == ID_FULL, fval(d, "公民身份号码"))
        chk("E3 带出: 姓名=夹具名", fval(d, "姓名") == f"{MARK}甲", fval(d, "姓名"))
        chk("E4 带出: 性别码译(1→男·旧 codelist lemis_codelist_aac004 等价)", fval(d, "性别") == "男", fval(d, "性别"))
        chk("E5 带出: 户口所在地=夹具值", fval(d, "户口所在地") == f"{MARK}户", fval(d, "户口所在地"))
        chk("E6 带出: 联系电话=夹具值", fval(d, "联系电话") == "13800004110", fval(d, "联系电话"))
        chk("E7 带出: 单位名称=真实父母链值(非空)", fval(d, "单位名称") != "", fval(d, "单位名称"))

        # ═══ F: 新增腿正腿(SEQ 发号显式预期值+落库行键值抽查) ═══
        s_pre = seq10()
        if not pick_opt(pg, d, 0):  # atc101=弹窗 el-select nth0(检索区无 select·atc104 disabled·atc107 nth2)
            chk("F0 atc101 下拉可开", False, "SKIP 防崩")
        f102 = d.locator(".el-form-item", has_text="申请退休年月").first.locator("input").first
        f102.fill("202612")
        f013 = d.locator(".el-form-item", has_text="备注").first.locator("input").first
        f013.fill(f"{MARK}申报")
        t0 = toast_snap(pg)
        with pg.expect_response(lambda r: r.request.method == "POST" and REQ_S in r.url, timeout=15000):
            d.get_by_role("button", name="审批", exact=True).click()
        chk("F1 保存成功 toast(:63-65 verbatim)", wait_msg(pg, "保存成功", t0), f"toast 未现 现场={toast_snap(pg)}")
        s_post = seq10()
        cap = sql(f"SELECT atc100 FROM tc10 WHERE aac002='{ID_FULL}'")
        chk("F2 SEQ 发号 delta=+1(显式预期值断言·恒行7)", s_pre is not None and s_post == s_pre + 1,
            f"pre={s_pre} post={s_post}")
        chk("F3 落库 atc100==SEQ 预期值", cap == str(s_post), f"cap={cap} seq={s_post}")
        chk("F4 落库行键值(atc104='1'+atc102=202612+aae013 marker)",
            sql(f"SELECT atc104||'|'||atc102::text||'|'||aae013 FROM tc10 WHERE atc100={cap}")
            == f"1|202612|{MARK}申报")
        chk("F5 落库经办件(aae019 非空+aae036 非空)",
            sql(f"SELECT COUNT(1) FROM tc10 WHERE atc100={cap} AND aae019 IS NOT NULL AND aae036 IS NOT NULL") == "1")
        f6cnt = sql(f"SELECT COUNT(1) FROM tc10 WHERE atc100={cap} AND aab001={PAR['aab001']} "
                    f"AND atb900={PAR['atb900']} AND atb930={PAR['atb930']} AND aac001={PAR['aac001']}")
        f6row = sql(f"SELECT COALESCE(aab001::text,'N')||'/'||COALESCE(atb900::text,'N')||'/'||"
                    f"COALESCE(atb930::text,'N')||'/'||COALESCE(aac001::text,'N') FROM tc10 WHERE atc100={cap}")
        chk("F6 落库带出件(aab001/atb900/atb930/aac001=父母链·IC_COPY 12 列)", f6cnt == "1",
            f"cnt={f6cnt} 落库={f6row} PAR={PAR['aab001']}/{PAR['atb900']}/{PAR['atb930']}/{PAR['aac001']}")
        chk("F7 弹窗不关(旧 save 回调仅 alert·忠实)", dlg_open(pg, 3000))
        chk("F8 恰 1 POST", len(posts_all) == 1, f"posts={posts_all}")

        # ═══ G: 保存后再点审批=无修改静默(旧 :49 外门 false=静默·snap 同态) ═══
        wait_quiet(pg)  # F toast 衰减后再断言(精确对拍防残留假阳)
        d.get_by_role("button", name="审批", exact=True).click()
        pg.wait_for_timeout(1200)
        chk("G1 无修改静默: 零 toast+零新 POST",
            pg.locator(".el-message").count() == 0 and len(posts_all) == 1,
            f"toasts={toast_snap(pg)} posts={len(posts_all)}")

        # ═══ H: dup 门(同员再申报→「该人已申报过退休，无法再次申报！」:50-54 verbatim) ═══
        d.get_by_role("button", name="关闭", exact=True).click()
        pg.wait_for_timeout(400)
        pane.get_by_role("button", name="新增", exact=True).click()
        dlg_open(pg)
        d = dlg(pg)
        d.locator("input[placeholder='输入公民身份号码或姓名查询已审批的信息']").fill(ID_PREFIX)
        d.get_by_role("button", name="检索").click()
        poll_rows(pg, d, ID_FULL)
        d.locator("tbody tr", has_text=ID_FULL).first.click()
        pg.wait_for_timeout(400)
        d.get_by_role("button", name="带入该员工").click()
        pg.wait_for_timeout(400)
        f102 = d.locator(".el-form-item", has_text="申请退休年月").first.locator("input").first
        f102.fill("202611")
        t2 = toast_snap(pg)
        d.get_by_role("button", name="审批", exact=True).click()
        chk("H1 dup 门文案 verbatim", wait_msg(pg, "该人已申报过退休，无法再次申报！", t2), "toast 未现")
        pg.wait_for_timeout(800)
        chk("H2 零新 POST(dup 拦)", len(posts_all) == 1, f"posts={posts_all}")
        d.get_by_role("button", name="关闭", exact=True).click()
        pg.wait_for_timeout(400)

        # ═══ I: icMod 正腿载行(qsSelect :10-22 等义)+修改态保存恒被 dup 门拦(候认①·旧同款) ═══
        grid_filter(pg, pane, "aac002", ID_FULL)
        chk("I1 条件过滤后夹具行在", poll_rows(pg, pane, ID_FULL), "网格无 marker 行")
        pane.locator("tbody tr", has_text=ID_FULL).first.click()
        pg.wait_for_timeout(500)
        pane.get_by_role("button", name="修改", exact=True).click()
        ok_i = dlg_open(pg)
        if not ok_i:  # 407 课: current-change(null) 伪事件守卫·重试一次
            pane.locator("tbody tr", has_text=ID_FULL).first.click()
            pg.wait_for_timeout(500)
            pane.get_by_role("button", name="修改", exact=True).click()
            ok_i = dlg_open(pg)
        chk("I2 修改弹窗开(未申报人防御门未触发)", ok_i)
        d = dlg(pg)
        chk("I3 修改态检索区隐藏(isNew=false)", d.locator("input[placeholder='输入公民身份号码或姓名查询已审批的信息']").count() == 0)
        chk("I4 载行: atc102=202612(qsSelect aac001 载行等义)", fval(d, "申请退休年月") == "202612",
            fval(d, "申请退休年月"))
        chk("I5 载行: aac002=夹具号", fval(d, "公民身份号码") == ID_FULL, fval(d, "公民身份号码"))
        f013 = d.locator(".el-form-item", has_text="备注").first.locator("input").first
        f013.fill(f"{MARK}修改")
        t3 = toast_snap(pg)
        d.get_by_role("button", name="审批", exact=True).click()
        chk("I6 修改态保存恒被 dup 门拦(旧 :50-54 无自我排除直译·候认①)",
            wait_msg(pg, "该人已申报过退休，无法再次申报！", t3), "toast 未现")
        pg.wait_for_timeout(800)
        chk("I7 零新 POST(候认①死路径)", len(posts_all) == 1, f"posts={posts_all}")
        d.get_by_role("button", name="关闭", exact=True).click()
        pg.wait_for_timeout(400)

        # ═══ J: atc104='2' 删除门(:75-80 verbatim) ═══
        sql(f"UPDATE tc10 SET atc104='2' WHERE aac002='{ID_FULL}'")
        t4 = toast_snap(pg)
        pane.get_by_role("button", name="删除", exact=True).click()
        chk("J1 删除门「该信息审批通过，无法删除！」", wait_msg(pg, "该信息审批通过，无法删除！", t4), "toast 未现")
        pg.wait_for_timeout(800)
        chk("J2 零 POST+行仍在", len(posts_all) == 1 and tc10_resid() == "1")
        sql(f"UPDATE tc10 SET atc104='1' WHERE aac002='{ID_FULL}'")

        # ═══ K: icDel confirm 取消支(:90 静默) ═══
        pane.get_by_role("button", name="删除", exact=True).click()
        ok_k = box_wait_msg(pg, "此操作不能回退，是否确认删除该条数据?")
        chk("K1 confirm 文案 verbatim(:92-96 半角问号)", ok_k)
        if ok_k:
            chk("K2 confirm title=提示信息(:94 verbatim)", box_title(pg) == "提示信息", box_title(pg))
            box_click(pg, "取消")
            pg.wait_for_timeout(1000)
            chk("K3 取消支静默: 零 POST+行仍在", len(posts_all) == 1 and tc10_resid() == "1")

        # ═══ L: icDel confirm 正腿(物理删·铁律8 候选改造·触发响应的点击在 expect_response 内=409w4 课1) ═══
        pane.get_by_role("button", name="删除", exact=True).click()
        box_wait_msg(pg, "此操作不能回退，是否确认删除该条数据?")
        t5 = toast_snap(pg)
        with pg.expect_response(lambda r: r.request.method == "POST" and REQ_S in r.url, timeout=15000):
            box_click(pg, "确定")
        chk("L1 删除成功！toast(:86 verbatim)", wait_msg(pg, "删除成功！", t5), "toast 未现")
        chk("L2 落库物理删(TC10 无逻辑删列=改造清单候选·如实申报)", tc10_resid() == "0")
        # L3 反转定谳(run2 课): tdic 主网格=v_tc90 候选行视图(旧同款·TABS note 三证在案)——删 TC10 申报行
        # ≠删视图候选行, 行仍在=忠实(旧 doDel 后旧网格 v_tc90 行集同款不消失); 原期望「行消失」=取材错
        still = False
        for _ in range(20):
            if pane.locator("tbody tr", has_text=ID_FULL).count() >= 1:
                still = True
                break
            pg.wait_for_timeout(500)
        chk("L3 删申报行后视图候选行仍在(网格=v_tc90 候选行·旧同款忠实)", still)
        chk("L4 恰 2 POST(新增+删除)", len(posts_all) == 2, f"posts={posts_all}")

        # ═══ M: icMod 未申报人防御门(删除后同员·run2 课: icDel 收尾 load 重载清选行→须重选行再点修改) ═══
        pane.locator("tbody tr", has_text=ID_FULL).first.click()
        pg.wait_for_timeout(600)
        t6 = toast_snap(pg)
        pane.get_by_role("button", name="修改", exact=True).click()
        chk("M1 未申报人门「该人暂无退休申报记录」", wait_msg(pg, "该人暂无退休申报记录", t6), f"toast 未现 现场={toast_snap(pg)}")
        pg.wait_for_timeout(500)
        chk("M2 防御门 return 弹窗未开", not dlg_open(pg, 1500))

    # ═══ S9: 清场+发号器/audit delta 断言化 ═══
    cap = tc10_cap = sql(f"SELECT atc100 FROM tc10 WHERE aac002='{ID_FULL}'")
    clean = unfix(tc10_cap)
    s_end = seq10()
    audit_post = int(sql("SELECT COUNT(1) FROM wb_audit_log WHERE action NOT LIKE 'auth:%'") or 0)  # 单585 改④: 排除登录腿 auth 行(登录留痕非业务写腿·Δ 互恰=业务 POST 数)
    chk("S1 seq_tc10_atc100 净 delta=+1(插 1 删不耗)",
        seq_pre is not None and s_end == seq_pre + 1, f"pre={seq_pre} end={s_end}")
    chk("S2 audit Δ==interaction POST 数(321 课机械互恰)", audit_post - audit_pre == len(posts_all) == 2,
        f"audit Δ={audit_post - audit_pre} posts={len(posts_all)}")
    chk("S3 POST 集=恰 2 且全 interaction", len(posts_all) == 2 and len(proc_posts) == 0,
        f"posts={posts_all} proc={proc_posts}")
    chk("S4 零崩词", not errs, "; ".join(errs[:3]))
    chk("S5 零 4xx/5xx", not badresp, "; ".join(badresp[:3]))
except Exception as e:
    import traceback
    traceback.print_exc()
    print(f"PROBE-CRASH: {e}")
    unfix(sql(f"SELECT atc100 FROM tc10 WHERE aac002='{ID_FULL}'"))
    sys.exit(3)

print(f"═══ ui411w1 结果: PASS {NP - NF} / FAIL {NF} · S9={'OK' if clean else 'FAIL'} ═══")
sys.exit(0 if (NF == 0 and clean) else 1)
