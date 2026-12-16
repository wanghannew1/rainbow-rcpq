#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui411w3.py — 单411 子波3 UI 探针(matters tdim 工伤等级鉴定写腿三键 17 域)。
缺口权威=新旧页面差异台账/85-tdim-工伤等级鉴定.md ②段逐域 17(aac002/aac003/aac004/aac006/aab004/
atc021/atc022/atc023/atc024/aae013/atc031/atc032/atc033/aae034/aae119/aae120/aae136)+⑤按键 3
(btn_add_c 新增/btn_save 保存/jsid_del 删除·jsp:201-203); 旧源实文=tdim_cont.js:1-159 亲读(铁律10)。
净发现三态(旧 js 159 行全文亲读定谳): ①qsSelectAac002(:16-48)=死函数(唯 connect 点在注释块 :6-7 内
·铁律10 负向断言=全文亲读)→人员带出通路旧生产从未可达→不搬(R287·新增行人员列空=旧同款·F6 实弹锚)
②doSave dup 检查块 :85-111 整段注释死(与 tdic 活门/tdil 无门=第三态·不搬) ③经办列族=aae119/aae120/
aae136(resetForm :53-57/qsSelect :76-78/doSave :112-117 三点重写)+doSave 另写 aae111/117/122。
新承载=网格选行+弹窗编辑(tl 同族): 工具栏 新增(tmAdd=resetForm :50-62 等义)/修改(tmMod=qsSelect
:65-81 等义·网格选行→atc020 载行+载行即写经办三件 :76-78)/删除(tmDel=doDel :136-158 等义), 弹窗内
保存(tmSave=doSave :82-134 等义·旧外门恒过=新增态 addRow/修改态载行预写 form_2 域→无脏门直存忠实
·:126-129 else 死支不可达不搬)。
写腿实弹: ①新增腿=忠实报错腿(净发现双死互洽: TC02.atc900 NOT NULL×旧 qsSelectAac002 死函数——
旧库 Oracle user_tab_columns 实拍 ATC900 nullable=N·旧 tdim form_1 全 readonly+带出 connect :6-7
注释死=无通路填 atc900→旧侧新增保存同样必败(ORA-01400 同族)。新侧忠实镜像: HTTP 400+「数据库约束
冲突」toast 透出(gateway 127 错误面)+落库无行+SEQ 已耗 1 号(nextval 非事务性=约束校验前发号·281 课)
·可用重建候裁=铁律 1 双轨) ②修改/删除腿=夹具行承载(SQL 夹具 atc020/atc900/aac001 探针域显式键·
三 NOT NULL 列全备) ③无编辑保存恒过腿(G·POST 恒发=旧外门恒过忠实·报错面同 F) ④删除腿=confirm
中介(409w4 课1)→物理删(TC02 无逻辑删列=铁律8 候选改造·如实申报)。
夹具形: 行锚=aae034 marker(探针前缀 production-unique·atc032=varchar(3) 窄列禁 marker=run1 22001
课); A1 网格行在=真实同步行(4 行在册)只读复用; 清场=atc020 显式键+aae034 marker 单谓词。
TC02 列型(恒行: 落库日期断言先查 information_schema·2026-12-16 实拍): atc031/aae136=timestamp
(substring 10 位·323 课族)·atc032=varchar(3) 等级码域(distinct {10,NULL})·aae034=varchar(300)·
atc033=numeric·aac002/aab004/aac003=varchar。
audit Δ == interaction POST 数(=4·321 课机械互恰); proc POST=0; seq_tc02_atc020 全程净 delta=+1。
跑法: cd /home/ubuntu/github/rainbow-rcpq && timeout 600 python3 -u scripts/ddcp411/ui411w3.py [BASE] [RUN] [PGMODE] 2>&1 | tee work/ddcp411/ui411w3_<local|70>_runN.log
  BASE 默认 http://localhost:8080 ; .70 实弹: http://172.16.0.70:18080
  PGMODE local | ssh70 (405 课: ssh 单 argv+shlex.quote)。(403 课: 护栏仅 timeout+tee+PIPESTATUS)"""
import re, shlex, subprocess, sys, time, urllib.parse
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"
DSN = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
SSH = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "vodserver@172.16.0.70"]
MARK = "探针411M"                        # marker 前缀(探针前缀 production-unique·清场禁业务值匹配)
LV = "9"                                 # atc032 级别码(varchar(3) run1 22001 实锚·distinct 实拍 {10,NULL}·'9' 域内未用)
NOTE1, NOTE2 = MARK + "说明", MARK + "改注"  # aae034 新增/修改两态(varchar(300)·行锚=aae034 marker)
FIXK, FIX9, FIX1 = "990050555", "990050556", "990050557"  # 夹具显式键(探针域·atc020/atc900/aac001)
FIXNOTE = MARK + "夹具"                  # 夹具行 aae034(marker 谓词可清)
REQ_Q = "REQ-tdim_cont-tc02Store_new-Query"
REQ_S = "REQ-tdim_cont-tc02Store-Save"
REQ_D = "REQ-tdim_cont-tc02Store_Form-Del"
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

def seq2():
    v = sql("SELECT last_value FROM seq_tc02_atc020")
    return int(v) if v and v != "NULL" else None

def resid():
    return sql(f"SELECT COUNT(1) FROM tc02 WHERE aae034 LIKE '{MARK}%'")

def fix():
    # ── FIX 门②: 我族 marker+夹具键 重入自清(崩溃残留兜底·先清后检) ──
    sql(f"DELETE FROM tc02 WHERE aae034 LIKE '{MARK}%' OR atc020={FIXK}")
    # ── 夹具行(修改/删除正腿承载·三 NOT NULL 列 atc020/atc900/aac001 全备=探针域显式键) ──
    sql(f"INSERT INTO tc02 (atc020, atc900, aac001, aac002, aac003, aab004, atc031, atc032, atc033, aae034, "
        f"aae119, aae120, aae136, aae036) VALUES ({FIXK}, {FIX9}, {FIX1}, '{MARK}证件', '{MARK}姓名', "
        f"'{MARK}单位', timestamp '2026-05-01 00:00:00', '{LV}', 100.00, '{FIXNOTE}', 'jiaq', '4101', now(), now())")
    # ── FIX 门①: 前置 FAIL-FAST 检(marker 归零+真实行在+夹具行在[A1 只读复用锚+H/K 腿承载]) ──
    gates = [
        ("tc02 我族 marker 归零", int(sql(f"SELECT COUNT(1) FROM tc02 WHERE aae034 LIKE '{MARK}%' AND atc020<>{FIXK}") or 0) == 0),
        ("tc02 真实行在(同步族·A1 复用锚)", int(sql("SELECT COUNT(1) FROM tc02") or 0) >= 1),
        ("tc02 夹具行在册", sql(f"SELECT COUNT(1) FROM tc02 WHERE atc020={FIXK}") == "1"),
    ]
    bad = [n for n, ok in gates if not ok]
    if bad:
        print(f"FIX-ABORT 前置不满足: {bad}")
        sys.exit(2)
    chk("FIX 夹具门(marker 归零+真实行在+夹具行在)", True)

def unfix(cap_list):
    # 清场=显式键(atc020 捕获值)+marker 双谓词(禁业务值匹配·只清我族)
    for c in cap_list:
        if c:
            sql(f"DELETE FROM tc02 WHERE atc020={c}")
    sql(f"DELETE FROM tc02 WHERE aae034 LIKE '{MARK}%'")
    res = resid()
    print(f"S9 ui 清场残(tc02 marker)={res} (须 0)")
    return res == "0"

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

def wait_quiet(pg, tmo=6000):
    end = time.time() + tmo / 1000
    while time.time() < end:
        if pg.locator(".el-message").count() == 0:
            pg.wait_for_timeout(300)
            if pg.locator(".el-message").count() == 0:
                return True
        pg.wait_for_timeout(300)
    return False

def poll(pg, cond, tries=30):
    for _ in range(tries):
        if cond():
            return True
        pg.wait_for_timeout(500)
    return False

def box_wait_msg(pg, want, tmo=9000):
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
    return d.locator(".el-form-item", has_text=label).first.locator("input").first.input_value()

def fill_date(pg, d, label, val):
    inp = d.locator(".el-form-item", has_text=label).first.locator("input").first
    inp.fill(val)
    pg.keyboard.press("Enter")
    pg.wait_for_timeout(300)
    return inp

def grid_filter(pg, pane, col, val):
    scope = pane.locator(".el-select").nth(0)
    scope.click()
    pg.wait_for_timeout(400)
    dd = pg.locator(".el-select-dropdown:visible")
    it = dd.locator(".el-select-dropdown__item", has_text=col)
    if not it.count():
        pg.keyboard.press("Escape")
        return False
    it.first.click()
    pg.wait_for_timeout(400)
    pane.locator(".el-form-item", has_text="值").first.locator("input").first.fill(val)
    pane.get_by_role("button", name="查询").click()
    return True

def uurl(u):
    return urllib.parse.unquote(u)

posts_all = []   # POST /interaction/* (预期恰 4=新增+无编辑再存+修改+删除)
proc_posts = []  # POST /proc/* (预期 0)
errs, badresp = [], []

try:
    seq_pre = seq2()
    fix()
    audit_pre = int(sql("SELECT COUNT(1) FROM wb_audit_log") or 0)
    caps = [FIXK]  # 清场显式键(夹具)+落库捕获

    with sync_playwright() as pw:
        br = pw.chromium.launch()
        pg = br.new_context(viewport={"width": 1600, "height": 1100}).new_page()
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

        pg.goto(f"{BASE}/?tab=matters&sub=tdim", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1200)
        pane = pg.locator("#pane-tdim")

        # ═══ A: 键位三键(tab 活+网格查询通+新增/修改/删除在) ═══
        chk("A1 tdim 页签活+网格行在", pane.locator("tbody tr").count() >= 1,
            f"rows={pane.locator('tbody tr').count()}")
        chk("A2 工具栏新增键", pane.get_by_role("button", name="新增", exact=True).count() == 1)
        chk("A3 工具栏修改键", pane.get_by_role("button", name="修改", exact=True).count() == 1)
        chk("A4 工具栏删除键", pane.get_by_role("button", name="删除", exact=True).count() == 1)

        # ═══ D: tmMod 空选门(新侧防御·同 tlMod 文案) ═══
        pane.get_by_role("button", name="修改", exact=True).click()
        chk("D1 修改空选门「请选择一条数据!」", wait_msg(pg, "请选择一条数据!"), "toast 未现")

        # ═══ B: tmAdd 新增态(17 域+经办三件默认+无检索区=死函数面) ═══
        pane.get_by_role("button", name="新增", exact=True).click()
        ok_b = dlg_open(pg)
        chk("B1 新增弹窗「工伤等级鉴定」开", ok_b and dlg(pg).locator(".el-dialog__title", has_text="工伤等级鉴定").count() >= 1)
        if ok_b:
            d = dlg(pg)
            chk("B2 新增态无检索选人区(旧 qs_aac002 死函数面如实·R287)",
                d.locator("input[placeholder='输入身份证号或姓名查询']").count() == 0)
            # 人员信息 5 域 label 逐字(jsp :42-:71 desc verbatim·全 readonly)
            for lab in ("公民身份号码(aac002)", "姓名(aac003)", "性别(aac004)", "出生日期(aac006)", "单位名称(aab004)"):
                chk(f"B3 人员信息域 {lab}", d.locator(".el-form-item", has_text=lab).count() >= 1)
            # 工伤认定信息 5 域 label 逐字(jsp :94-:129 desc verbatim·全 readonly)
            for lab in ("工伤初发日期(atc021)", "工伤认定日期(atc022)", "工伤报销日期(atc023)",
                        "工伤报销金额(atc024)", "认定说明(aae013)"):
                chk(f"B4 认定信息域 {lab}", d.locator(".el-form-item", has_text=lab).count() >= 1)
            # 工伤等级鉴定信息 可录四件 label 逐字(jsp :150-:173)
            for lab in ("劳动鉴定申报日期(atc031)", "伤残等级鉴定级别(atc032)", "一次性伤残补助金(atc033)", "鉴定说明(aae034)"):
                chk(f"B5 鉴定可录域 {lab}", d.locator(".el-form-item", has_text=lab).count() >= 1)
            # 经办三件 label 逐字(jsp :178-:193)
            for lab in ("等级鉴定经办人(aae119)", "等级鉴定经办机构(aae120)", "等级鉴定经办日期(aae136)"):
                chk(f"B6 鉴定经办域 {lab}", d.locator(".el-form-item", has_text=lab).count() >= 1)
            chk("B7 经办三件默认非空(resetForm :53-57 addRow 三件 verbatim)",
                fval(d, "等级鉴定经办人(aae119)") != "" and fval(d, "等级鉴定经办机构(aae120)") != ""
                and fval(d, "等级鉴定经办日期(aae136)") != "",
                f"119={fval(d, '等级鉴定经办人(aae119)')!r} 120={fval(d, '等级鉴定经办机构(aae120)')!r} 136={fval(d, '等级鉴定经办日期(aae136)')!r}")
            chk("B8 经办三件 readonly(disabled·jsp meta readonly:'true' verbatim)",
                d.locator(".el-form-item", has_text="等级鉴定经办人(aae119)").first.locator("input").first.is_disabled()
                and d.locator(".el-form-item", has_text="等级鉴定经办机构(aae120)").first.locator("input").first.is_disabled()
                and d.locator(".el-form-item", has_text="等级鉴定经办日期(aae136)").first.locator("input").first.is_disabled())
            chk("B9 可录四件 editable(atc031 date-editor+atc032/033/aae034 非 disabled)",
                d.locator(".el-form-item", has_text="劳动鉴定申报日期(atc031)").first.locator(".el-date-editor").count() == 1
                and not d.locator(".el-form-item", has_text="伤残等级鉴定级别(atc032)").first.locator("input").first.is_disabled()
                and not d.locator(".el-form-item", has_text="一次性伤残补助金(atc033)").first.locator("input").first.is_disabled()
                and not d.locator(".el-form-item", has_text="鉴定说明(aae034)").first.locator("input").first.is_disabled())
            chk("B10 认定区全 readonly(atc021/atc024 disabled·旧 form_3 meta readonly verbatim·与 tdil 可录差异如实)",
                d.locator(".el-form-item", has_text="工伤初发日期(atc021)").first.locator("input").first.is_disabled()
                and d.locator(".el-form-item", has_text="工伤报销金额(atc024)").first.locator("input").first.is_disabled())
            chk("B11 新增态人员区空(aac002=''=无带出通路·死函数面如实)",
                fval(d, "公民身份号码(aac002)") == "", f"got={fval(d, '公民身份号码(aac002)')!r}")
            chk("B12 保存键 label=保存(旧 btn_save verbatim·jsp:202)",
                d.get_by_role("button", name="保存", exact=True).count() == 1)

        # ═══ F: 新增腿正腿(鉴定四件提交·SEQ 发号显式预期值+落库抽查·经办六件 :112-117) ═══
        fill_date(pg, d, "劳动鉴定申报日期(atc031)", "2026-09-01")
        d.locator(".el-form-item", has_text="伤残等级鉴定级别(atc032)").first.locator("input").first.fill(LV)
        d.locator(".el-form-item", has_text="一次性伤残补助金(atc033)").first.locator("input").first.fill("777.66")
        d.locator(".el-form-item", has_text="鉴定说明(aae034)").first.locator("input").first.fill(NOTE1)
        chk("F0 可录四件回读", fval(d, "劳动鉴定申报日期(atc031)") == "2026-09-01"
            and fval(d, "伤残等级鉴定级别(atc032)") == LV and fval(d, "一次性伤残补助金(atc033)") == "777.66",
            f"031={fval(d, '劳动鉴定申报日期(atc031)')!r} 032={fval(d, '伤残等级鉴定级别(atc032)')!r} 033={fval(d, '一次性伤残补助金(atc033)')!r}")
        s_pre = seq2()
        t0 = toast_snap(pg)
        capr = {}  # 错误响应形制捕获(status)
        with pg.expect_response(lambda r: (capr.__setitem__("st", r.status),
                                           r.request.method == "POST" and REQ_S in r.url)[1], timeout=15000):
            d.get_by_role("button", name="保存", exact=True).click()
        chk("F1 新增忠实报错 toast(atc900 NOT NULL×死函数双死互洽·gateway「数据库约束冲突」透出=旧侧必败面镜像)",
            wait_msg(pg, "数据库约束冲突", t0), f"toast 现场={toast_snap(pg)}")
        s_post = seq2()
        cap1 = sql(f"SELECT atc020 FROM tc02 WHERE aae034='{NOTE1}'")
        chk("F2 SEQ 发号 delta=+1(nextval 非事务性=约束校验前发号·281 课·恒行7 断言化)", s_pre is not None and s_post == s_pre + 1,
            f"pre={s_pre} post={s_post}")
        chk("F3 落库无行(F 行不存在=忠实报错面·夹具行除外)", cap1 == "", f"cap={cap1}")
        chk("F4 错误响应形制 HTTP 400(gateway 127 错误面)", capr.get("st") == 400, f"status={capr.get('st')}")
        chk("F5 弹窗不关(旧 save 回调仅 alert·忠实)", dlg_open(pg, 3000))
        chk("F6 恰 1 POST", len(posts_all) == 1, f"posts={posts_all}")

        # ═══ G: 无编辑再点保存=仍 POST 报错(旧外门 isModifiedAndValidate([form_2]) 恒过忠实: 新增态 addRow 三件
        # :53-57 预写 form_2 域→isModified 恒真·:126-129「数据没有修改！」else 支不可达死支不搬 R287·对照表申报行;
        # F 败→isNew 未翻→仍 new 态再 INSERT=再耗一号·报错面同 F) ═══
        wait_quiet(pg)
        t1 = toast_snap(pg)
        with pg.expect_response(lambda r: r.request.method == "POST" and REQ_S in r.url, timeout=15000):
            d.get_by_role("button", name="保存", exact=True).click()
        chk("G1 无编辑再存仍 POST 报错(POST 恒发=旧外门恒过忠实·报错面)", wait_msg(pg, "数据库约束冲突", t1), f"toast 现场={toast_snap(pg)}")
        chk("G2 恰 2 POST", len(posts_all) == 2, f"posts={posts_all}")
        d.get_by_role("button", name="关闭", exact=True).click()
        pg.wait_for_timeout(400)

        # ═══ H: tmMod 修改腿(qsSelect :65-81 等义: 选行→atc020 载行+载行即写经办三件 :76-78·夹具行承载) ═══
        cap1 = FIXK  # H/K 腿承载=夹具行
        grid_filter(pg, pane, "aae034", FIXNOTE)
        chk("H1 条件过滤后夹具行唯一", poll(pg, lambda: pane.locator("tbody tr").count() == 1),
            f"rows={pane.locator('tbody tr').count()}")
        pane.locator("tbody tr").first.click()
        pg.wait_for_timeout(500)
        pane.get_by_role("button", name="修改", exact=True).click()
        ok_h = dlg_open(pg)
        if not ok_h:  # 407 课: current-change(null) 伪事件守卫·重试一次
            pane.locator("tbody tr").first.click()
            pg.wait_for_timeout(500)
            pane.get_by_role("button", name="修改", exact=True).click()
            ok_h = dlg_open(pg)
        chk("H2 修改弹窗开", ok_h)
        d = dlg(pg)
        chk("H3 修改态无检索区(isNew=false)", d.locator("input[placeholder='输入身份证号或姓名查询']").count() == 0)
        chk("H4 载行: atc032=级别码(载行忠实·qsSelect atc020 载行等义)", fval(d, "伤残等级鉴定级别(atc032)") == LV,
            fval(d, "伤残等级鉴定级别(atc032)"))
        chk("H5 载行: aac002=夹具值(行值忠实)", fval(d, "公民身份号码(aac002)") == MARK + "证件",
            repr(fval(d, "公民身份号码(aac002)")))
        chk("H6 载行即写经办三件(:76-78 verbatim·aae119 非空)",
            fval(d, "等级鉴定经办人(aae119)") != "" and fval(d, "等级鉴定经办日期(aae136)") != "",
            f"119={fval(d, '等级鉴定经办人(aae119)')!r} 136={fval(d, '等级鉴定经办日期(aae136)')!r}")
        d.locator(".el-form-item", has_text="一次性伤残补助金(atc033)").first.locator("input").first.fill("66.00")
        d.locator(".el-form-item", has_text="鉴定说明(aae034)").first.locator("input").first.fill(NOTE2)
        t2 = toast_snap(pg)
        with pg.expect_response(lambda r: r.request.method == "POST" and REQ_S in r.url, timeout=15000):
            d.get_by_role("button", name="保存", exact=True).click()
        chk("H7 修改保存成功", wait_msg(pg, "保存成功", t2), f"toast 现场={toast_snap(pg)}")
        chk("H8 落库更新 atc033=66.00+aae034=改注(夹具行·atc032=9 不变)",
            sql(f"SELECT atc033::text||'|'||aae034||'|'||atc032 FROM tc02 WHERE atc020={cap1}") == f"66.00|{NOTE2}|{LV}",
            sql(f"SELECT atc033::text||'|'||aae034||'|'||atc032 FROM tc02 WHERE atc020={cap1}"))
        chk("H9 落库 aae136 重写=今日(substring 10 位·timestamp 列型·:112-117 每次保存重写)",
            sql(f"SELECT substring(aae136::text,1,10) FROM tc02 WHERE atc020={cap1}") == sql("SELECT CURRENT_DATE::text"),
            sql(f"SELECT substring(aae136::text,1,10) FROM tc02 WHERE atc020={cap1}"))
        chk("H10 恰 3 POST(新增+再存+修改)", len(posts_all) == 3, f"posts={posts_all}")
        d.get_by_role("button", name="关闭", exact=True).click()
        pg.wait_for_timeout(400)

        # ═══ J: tmDel confirm 取消支(:153-157·无 atc104 型门=与 tdic 差异如实) ═══
        pane.get_by_role("button", name="删除", exact=True).click()
        ok_j = box_wait_msg(pg, "此操作不能回退，是否确认删除该条数据?")
        chk("J1 confirm 文案 verbatim(:156 半角问号)", ok_j)
        if ok_j:
            chk("J2 confirm title=提示信息(:157 verbatim)", box_title(pg) == "提示信息", box_title(pg))
            box_click(pg, "取消")
            pg.wait_for_timeout(1000)
            chk("J3 取消支静默: 零 POST+行仍在", len(posts_all) == 3 and resid() == "1")

        # ═══ K: tmDel confirm 正腿(物理删=铁律8 候选改造·触发响应的点击在 expect_response 内) ═══
        pane.get_by_role("button", name="删除", exact=True).click()
        box_wait_msg(pg, "此操作不能回退，是否确认删除该条数据?")
        t4 = toast_snap(pg)
        with pg.expect_response(lambda r: r.request.method == "POST" and REQ_D in r.url, timeout=15000):
            box_click(pg, "确定")
        chk("K1 删除成功！toast(:147 verbatim 全角)", wait_msg(pg, "删除成功！", t4), f"toast 现场={toast_snap(pg)}")
        chk("K2 落库物理删(TC02 无逻辑删列=改造清单候选·如实申报)", resid() == "0")
        chk("K3 删后 load 重载网格过滤域空(行已删)", poll(pg, lambda: pane.locator("tbody tr").count() == 0),
            f"rows={pane.locator('tbody tr').count()}")
        chk("K4 恰 4 POST(新增+再存+修改+删除)", len(posts_all) == 4, f"posts={posts_all}")

        # ═══ M: tmDel 空选门(load 重载清选行→NEWMODIFIED 门文案承载·旧 :138-141 全角 verbatim) ═══
        pane.get_by_role("button", name="删除", exact=True).click()
        chk("M1 删除空选门「无可操作数据！」(旧 NEWMODIFIED 门文案承载)", wait_msg(pg, "无可操作数据！"), "toast 未现")
        chk("M2 零新 POST(门拦)", len(posts_all) == 4, f"posts={posts_all}")

    # ═══ S9: 清场+发号器/audit delta 断言化 ═══
    clean = unfix(caps)
    s_end = seq2()
    audit_post = int(sql("SELECT COUNT(1) FROM wb_audit_log") or 0)
    chk("S1 seq_tc02_atc020 净 delta=+2(F/G 两新增腿各耗一号·nextval 非事务性·更新/删不耗)",
        seq_pre is not None and s_end == seq_pre + 2, f"pre={seq_pre} end={s_end}")
    chk("S2 audit Δ==interaction POST 数(321 课机械互恰·含败腿)", audit_post - audit_pre == len(posts_all) == 4,
        f"audit Δ={audit_post - audit_pre} posts={len(posts_all)}")
    chk("S3 POST 集=恰 4 且全 interaction", len(posts_all) == 4 and len(proc_posts) == 0,
        f"posts={posts_all} proc={proc_posts}")
    chk("S4 零崩词", not errs, "; ".join(errs[:3]))
    chk("S5 4xx/5xx=恰预期内 F/G 两报错腿(余零)",
        len(badresp) == 2 and all("REQ-tdim_cont-tc02Store-Save" in u for u in badresp), "; ".join(badresp[:3]))
except Exception as e:
    import traceback
    traceback.print_exc()
    print(f"PROBE-CRASH: {e}")
    _caps = [c for c in (globals().get("caps") or []) if c] + \
            ([x for x in sql(f"SELECT COALESCE(atc020::text,'') FROM tc02 WHERE aae034 LIKE '{MARK}%'").splitlines() if x])
    unfix(_caps)
    sys.exit(3)

print(f"═══ ui411w3 结果: PASS {NP - NF} / FAIL {NF} · S9={'OK' if clean else 'FAIL'} ═══")
sys.exit(0 if (NF == 0 and clean) else 1)
