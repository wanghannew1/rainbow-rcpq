#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui411w2.py — 单411 子波2 UI 探针(matters tdil 工伤认定写腿三键 13 域)。
缺口权威=新旧页面差异台账/84-tdil-工伤认定.md ②段逐域 13 缺(aac002/aac003/aac004/aac006/aab004/
aae013/atc021/atc022/atc023/atc024/aae019/aae020/aae036·aae013 面上二现)+⑤按键 3(btn_add_c 新增/
btn_save 保存/jsid_del 删除·jsp:169-171); 旧源实文=tdil_cont.js:1-157 亲读(铁律10)。
新承载=网格选行+弹窗编辑(ic 同族·承载形变申报): 工具栏 新增(tlAdd=resetForm :66-77 等义)/修改
(tlMod=qsSelect :80-92 等义·网格选行→atc020 载行)/删除(tlDel=doDel :134-156 等义), 弹窗内 保存
(tlSave=doSave :93-132 等义·旧 btn_save label verbatim)+检索选人区(tlQSearch=qs_aac002 QS
configId=tdil_tc90 等义·tlPick=qsSelectAac002 :48-63 带出 8 列 verbatim)。
写腿实弹: ①新增腿=完整提交→落库行键值抽查(TC02.atc020=SEQ 显式预期值断言·恒行7 发号器 delta
断言化·SEQ_TC02_ATC020 批始抬段=恒行①: last_value=NULL 从未消耗而 max=101 同步行在册) ②无 dup
门负断言(同人双存成功=旧 doSave :93-132 全文无 dup 检索·与 tdic :50-54 差异如实) ③修改腿
(atc024 更新) ④删除腿=confirm 中介(409w4 课1)→物理删(TC02 无逻辑删列=铁律8 候选改造·如实申报)。
夹具: 单插 tc90 marker 行(atc900=990050554 显式键·aac006 显式)+真实父母链(只读复用)=视图行源全链;
带出断言锚一律取插后视图行实值(viewdef 列源铁门恒行); tc02 行=SEQ 捕获+marker 双谓词清场。
门腿: 未选人/空选/confirm 取消支 全验; 经办六件重写(:112-117 verbatim)/无修改静默(:94 外门)/
内门死支不搬(R287)/二现同值断言。
audit Δ == interaction POST 数(=5·321 课机械互恰); proc POST=0; seq_tc02_atc020 全程净 delta=+2。
[单437 修订(2026-12-16·用户直令 TC02 四日期列显示层纯日期化·修订单437 §二恒行⑦)]: +IB 载行
纯日期腿 6 断(K 后 row1 承载·atc021/022/023+aac006 显示纯·无尾巴负断言·零新 POST)·产品面=
matters.js boDate 截 10 位(弹窗 aac006 禁灰 input)+mmFmt(主网格日期列)·tdil 三件 picker BEFORE
实拍已纯(value-format 宽解析)=绑定零触碰·wire T 串原样回传零改(LocalDateTolerant 容忍=127 桥单
契约)。修订史: 20261216-437=本修订(71→77 断)。
跑法: cd /home/ubuntu/github/rainbow-rcpq && timeout 600 python3 -u scripts/ddcp411/ui411w2.py [BASE] [RUN] [PGMODE] 2>&1 | tee work/ddcp411/ui411w2_<local|70>_runN.log
  BASE 默认 http://localhost:8080 ; .70 实弹: http://172.16.0.70:18080
  PGMODE local | ssh70 (405 课: ssh 单 argv+shlex.quote)。(403 课: 护栏仅 timeout+tee+PIPESTATUS)"""
import re, shlex, subprocess, sys, time, urllib.parse
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"
DSN = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
SSH = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "vodserver@172.16.0.70"]
MARK = "探针411L"
ID_PREFIX = "2201021990020253"          # marker 身份证前缀(检索用·全域唯一·避开 tdic 族 2201011990010156)
ID_FULL = ID_PREFIX + "22"              # 220102199002025322
TC90_KEY = 990050554                    # 夹具 tc90.atc900 显式键(1e7 段·避开 tdic 990050553)
REQ_V = "REQ-a7e07973764549e49c7ff812819e380d"   # 视图检索码(同 tdic icQSearch)
REQ_Q = "REQ-tdil_cont-tc02Store_new-Q"
REQ_S = "REQ-tdil_cont-tc02Store-Save"
REQ_D = "REQ-tdil_cont-tc02Store_Form-Del"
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

def tc02_resid():
    return sql(f"SELECT COUNT(1) FROM tc02 WHERE aac002='{ID_FULL}'")

def fix():
    # ── FIX 门②: 我族 marker 重入自清(崩溃残留兜底·先清后检=重入幂等) ──
    sql(f"DELETE FROM tc90 WHERE atc900={TC90_KEY}")
    sql(f"DELETE FROM tc02 WHERE aac002='{ID_FULL}' AND aae013 LIKE '{MARK}%'")
    # ── FIX 门①: 非我族占用 FAIL-FAST 检(marker 前缀视图域唯一[真实域必空]+我族清后归零) ──
    gates = [
        ("视图 marker 前缀空域(真实域)", sql(f"SELECT COUNT(1) FROM v_tc90_tb90_tb93 WHERE aac002 LIKE '{ID_PREFIX}%'") == "0"),
        ("tc02 marker 人清后归零", tc02_resid() == "0"),
        ("tc90 夹具显式键空域", sql(f"SELECT COUNT(1) FROM tc90 WHERE atc900={TC90_KEY}") == "0"),
    ]
    bad = [n for n, ok in gates if not ok]
    if bad:
        print(f"FIX-ABORT 非我族占用/前置不满足: {bad}")
        sys.exit(2)
    # 真实父母链挑选(只读复用·不插·w1 同形)
    par = sql("SELECT atb900||','||atb930 FROM v_tc90_tb90_tb93 WHERE atb900 IS NOT NULL AND atb930 IS NOT NULL LIMIT 1")
    aac001 = sql("SELECT aac001 FROM tc90 WHERE aac001 IS NOT NULL AND aac001<90000000 ORDER BY aac001 DESC LIMIT 1")
    if not par or not aac001:
        print("FIX-ABORT 真实父母链挑选失败(空视图/空 aac001)")
        sys.exit(2)
    atb900, atb930 = par.split(",")
    aab001 = sql(f"SELECT aab001 FROM tb90 WHERE atb900={atb900} AND aab001 IS NOT NULL LIMIT 1")
    if not aab001:
        print("FIX-ABORT tb90 父行 aab001 空")
        sys.exit(2)
    # 单插 tc90 marker 行(atc900 显式键·aac006 显式=TL_COPY 带出 8 列面)→视图行源全链
    sql(f"INSERT INTO tc90 (atc900, atb900, atb930, aab001, aac001, aac002, aac003, aac004, aac006, bab305, aae005) VALUES "
        f"({TC90_KEY}, {atb900}, {atb930}, {aab001}, {aac001}, '{ID_FULL}', '{MARK}甲', '1', '1990-02-02', '{MARK}户', '13800004120')")
    chk("FIX 夹具在(tc90 marker 行+视图可见)", sql(f"SELECT COUNT(1) FROM tc90 WHERE atc900={TC90_KEY}") == "1"
        and sql(f"SELECT COUNT(1) FROM v_tc90_tb90_tb93 WHERE aac002='{ID_FULL}'") == "1")
    # 带出断言锚=插后视图行实值(恒行: 夹具锚取视图行实值·viewdef 列源铁门·勿以 INSERT 字面为锚)
    aac006_v = sql(f"SELECT COALESCE(aac006::text,'') FROM v_tc90_tb90_tb93 WHERE aac002='{ID_FULL}' LIMIT 1")
    return {"atb900": atb900, "atb930": atb930, "aab001": aab001, "aac001": aac001, "aac006_v": aac006_v}

def unfix(cap_list):
    # 清场=显式键(atc020 捕获值/atc900 显式键)+marker 双谓词(禁业务值匹配·只清我族)
    for c in cap_list:
        if c:
            sql(f"DELETE FROM tc02 WHERE atc020={c}")
    sql(f"DELETE FROM tc02 WHERE aac002='{ID_FULL}' AND aae013 LIKE '{MARK}%'")
    sql(f"DELETE FROM tc90 WHERE atc900={TC90_KEY}")
    res = (tc02_resid() + "|" + sql(f"SELECT COUNT(1) FROM tc90 WHERE atc900={TC90_KEY}"))
    print(f"S9 ui 清场残(tc02|tc90)={res} (须 0|0)")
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

def fill_date(pg, d, label, val):
    inp = d.locator(".el-form-item", has_text=label).first.locator("input").first
    inp.fill(val)
    pg.keyboard.press("Enter")
    pg.wait_for_timeout(300)
    return inp

def grid_filter(pg, pane, col, val):
    # 快捷条件行: 条件列 select(nth0)→值 input→匹配默认 eq→查询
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

def search_pick(pg, d):
    # 检索选人区公共腿: 前缀检索→选夹具行→带入该员工
    d.locator("input[placeholder='输入身份证号或姓名查询']").fill(ID_PREFIX)
    d.get_by_role("button", name="检索").click()
    ok = poll_rows(pg, d, ID_FULL)
    if not ok:
        return False
    d.locator("tbody tr", has_text=ID_FULL).first.click()
    pg.wait_for_timeout(400)
    d.get_by_role("button", name="带入该员工").click()
    pg.wait_for_timeout(500)
    return True

def uurl(u):
    return urllib.parse.unquote(u)

posts_all = []   # POST /interaction/* (audit Δ 机械互恰集·预期恰 5=新增×2+修改+删除×2)
proc_posts = []  # POST /proc/* (预期 0)
errs, badresp = [], []

try:
    seq_pre = seq2()
    PAR = fix()
    audit_pre = int(sql("SELECT COUNT(1) FROM wb_audit_log") or 0)
    caps = []  # 落库 atc020 捕获(清场显式键)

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

        pg.goto(f"{BASE}/?tab=matters&sub=tdil", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1200)
        pane = pg.locator("#pane-tdil")

        # ═══ A: 键位三键(tab 活+网格查询通+新增/修改/删除在) ═══
        chk("A1 tdil 页签活+网格行在", pane.locator("tbody tr").count() >= 1,
            f"rows={pane.locator('tbody tr').count()}")
        chk("A2 工具栏新增键", pane.get_by_role("button", name="新增", exact=True).count() == 1)
        chk("A3 工具栏修改键", pane.get_by_role("button", name="修改", exact=True).count() == 1)
        chk("A4 工具栏删除键", pane.get_by_role("button", name="删除", exact=True).count() == 1)

        # ═══ D: tlMod 空选门(新侧防御·文案=通用门族) ═══
        pane.get_by_role("button", name="修改", exact=True).click()
        chk("D1 修改空选门「请选择一条数据!」", wait_msg(pg, "请选择一条数据!"), "toast 未现")

        # ═══ B: tlAdd 新增态(13 域+经办三件默认+检索区) ═══
        pane.get_by_role("button", name="新增", exact=True).click()
        ok_b = dlg_open(pg)
        chk("B1 新增弹窗「工伤认定」开", ok_b and dlg(pg).locator(".el-dialog__title", has_text="工伤认定").count() >= 1)
        if ok_b:
            d = dlg(pg)
            chk("B2 检索区在(placeholder)", d.locator("input[placeholder='输入身份证号或姓名查询']").count() == 1)
            # 人员信息 6 域 label 逐字(jsp :42-:77 desc verbatim)
            for lab in ("公民身份号码(aac002)", "姓名(aac003)", "性别(aac004)", "出生日期(aac006)",
                        "单位名称(aab004)", "认定说明(aae013)"):
                chk(f"B3 人员信息域 {lab}", d.locator(".el-form-item", has_text=lab).count() >= 1)
            # 工伤认定项目信息 8 域 label 逐字(jsp :106-:161·aae013 二现标签带·项目区二现 辨识后缀)
            for lab in ("工伤初发日期(atc021)", "工伤认定日期(atc022)", "工伤报销日期(atc023)",
                        "工伤报销金额(atc024)", "认定说明(aae013·项目区二现)", "经办日期(aae036)",
                        "经办人(aae019)", "经办机构(aae020)"):
                chk(f"B4 项目信息域 {lab}", d.locator(".el-form-item", has_text=lab).count() >= 1)
            chk("B5 人员带出域 readonly(disabled): aac002/aac003/aab004",
                d.locator(".el-form-item", has_text="公民身份号码(aac002)").first.locator("input").first.is_disabled()
                and d.locator(".el-form-item", has_text="姓名(aac003)").first.locator("input").first.is_disabled()
                and d.locator(".el-form-item", has_text="单位名称(aab004)").first.locator("input").first.is_disabled())
            chk("B6 经办三件默认非空(resetForm :69-73 addRow 三件)",
                fval(d, "经办人(aae019)") != "" and fval(d, "经办机构(aae020)") != ""
                and fval(d, "经办日期(aae036)") != "",
                f"019={fval(d, '经办人(aae019)')!r} 020={fval(d, '经办机构(aae020)')!r} 036={fval(d, '经办日期(aae036)')!r}")
            chk("B7 日期三件=el-date-picker(atc021/022/023·TC02 LocalDate 列)",
                d.locator(".el-form-item", has_text="工伤初发日期(atc021)").first.locator(".el-date-editor").count() == 1
                and d.locator(".el-form-item", has_text="工伤认定日期(atc022)").first.locator(".el-date-editor").count() == 1
                and d.locator(".el-form-item", has_text="工伤报销日期(atc023)").first.locator(".el-date-editor").count() == 1)
            chk("B8 保存键 label=保存(旧 btn_save verbatim·jsp:170)",
                d.get_by_role("button", name="保存", exact=True).count() == 1)

        # ═══ C: tlSave 未选人门(旧空人可存=孤儿 TC02 quirk 不搬→防御门·R287 申报·ic 同族先例) ═══
        dlg(pg).get_by_role("button", name="保存", exact=True).click()
        chk("C1 新增未选人门「请先检索并选择员工!」", wait_msg(pg, "请先检索并选择员工!"), "toast 未现")
        chk("C2 零 POST(门拦)", len(posts_all) == 0, f"posts={posts_all}")

        # ═══ E: tlQSearch 检索选人区(qs_aac002 QS 等义)→tlPick 带出 8 列 ═══
        d = dlg(pg)
        ok_e = search_pick(pg, d)
        chk("E1 检索出夹具行", ok_e, "qRows 无 marker 行")
        if ok_e:
            chk("E2 带出: aac002 全号", fval(d, "公民身份号码(aac002)") == ID_FULL, fval(d, "公民身份号码(aac002)"))
            chk("E3 带出: 姓名=夹具名", fval(d, "姓名(aac003)") == f"{MARK}甲", fval(d, "姓名(aac003)"))
            chk("E4 带出: 性别码译(1→男·旧 codelist 等价)", fval(d, "性别(aac004)") == "男", fval(d, "性别(aac004)"))
            chk("E5 带出: 出生日期=视图行实值(viewdef 铁门恒行·勿以 INSERT 字面为锚)",
                fval(d, "出生日期(aac006)") == PAR["aac006_v"],
                f"ui={fval(d, '出生日期(aac006)')!r} 视图={PAR['aac006_v']!r}")
            chk("E6 带出: 单位名称=真实父母链值(非空)", fval(d, "单位名称(aab004)") != "", fval(d, "单位名称(aab004)"))
            # 二现镜像: 人员区 aae013 填值→项目区二现 live 同值(v-model 同列双绑)
            d.locator(".el-form-item", has_text="认定说明(aae013)").first.locator("input").first.fill(f"{MARK}初认")
            pg.wait_for_timeout(400)
            chk("E7 二现镜像: 人员区填值→项目区同值(v-model 同列双绑)",
                fval(d, "认定说明(aae013·项目区二现)") == f"{MARK}初认",
                fval(d, "认定说明(aae013·项目区二现)"))

        # ═══ F: 新增腿正腿(SEQ 发号显式预期值+落库行键值抽查·经办六件 :112-117) ═══
        fill_date(pg, d, "工伤初发日期(atc021)", "2026-06-01")
        fill_date(pg, d, "工伤认定日期(atc022)", "2026-07-01")
        fill_date(pg, d, "工伤报销日期(atc023)", "2026-08-01")
        d.locator(".el-form-item", has_text="工伤报销金额(atc024)").first.locator("input").first.fill("123.45")
        chk("F0 可录四件回读", fval(d, "工伤初发日期(atc021)") == "2026-06-01"
            and fval(d, "工伤报销金额(atc024)") == "123.45",
            f"021={fval(d, '工伤初发日期(atc021)')!r} 024={fval(d, '工伤报销金额(atc024)')!r}")
        s_pre = seq2()
        t0 = toast_snap(pg)
        with pg.expect_response(lambda r: r.request.method == "POST" and REQ_S in r.url, timeout=15000):
            d.get_by_role("button", name="保存", exact=True).click()
        chk("F1 保存成功 toast(:121-123 verbatim)", wait_msg(pg, "保存成功", t0), f"toast 未现 现场={toast_snap(pg)}")
        s_post = seq2()
        cap1 = sql(f"SELECT atc020 FROM tc02 WHERE aac002='{ID_FULL}' AND aae013='{MARK}初认'")
        chk("F2 SEQ 发号 delta=+1(显式预期值断言·恒行7)", s_pre is not None and s_post == s_pre + 1,
            f"pre={s_pre} post={s_post}")
        chk("F3 落库 atc020==SEQ 预期值", cap1 and cap1 == str(s_post), f"cap={cap1} seq={s_post}")
        if cap1:
            caps.append(cap1)
        chk("F4 落库可录四件(atc021/022/023=timestamp midnight 形 substring 10 位·323 课 TC02 列型 timestamp+实体 LocalDate; atc024 numeric)",
            sql(f"SELECT substring(atc021::text,1,10)||'|'||substring(atc022::text,1,10)||'|'||substring(atc023::text,1,10)||'|'||atc024::text FROM tc02 WHERE atc020={cap1}")
            == "2026-06-01|2026-07-01|2026-08-01|123.45",
            sql(f"SELECT substring(atc021::text,1,10)||'|'||substring(atc022::text,1,10)||'|'||substring(atc023::text,1,10)||'|'||atc024::text FROM tc02 WHERE atc020={cap1}"))
        chk("F5 落库经办六件(aae011/017/019/020/022 非空+aae036 非空=每次保存重写 :112-117)",
            sql(f"SELECT COUNT(1) FROM tc02 WHERE atc020={cap1} AND aae011 IS NOT NULL AND aae017 IS NOT NULL "
                f"AND aae019 IS NOT NULL AND aae020 IS NOT NULL AND aae022 IS NOT NULL AND aae036 IS NOT NULL") == "1")
        f6row = sql(f"SELECT COALESCE(atc900::text,'N')||'/'||COALESCE(aab001::text,'N')||'/'||"
                    f"COALESCE(aac001::text,'N')||'/'||COALESCE(substring(aac006::text,1,10),'N') "
                    f"FROM tc02 WHERE atc020={cap1}")
        chk("F6 落库带出件(atc900=夹具键+aab001/aac001/aac006=父母链实值=TL_COPY 带出列·TC02 无 atb900/atb930[run1 SQL-ERR 42703 实锚]=w1 IC_COPY 形勿混)",
            f6row == f"{TC90_KEY}/{PAR['aab001']}/{PAR['aac001']}/{PAR['aac006_v']}",
            f"落库={f6row} 期望={TC90_KEY}/{PAR['aab001']}/{PAR['aac001']}/{PAR['aac006_v']}")
        chk("F7 弹窗不关(旧 save 回调仅 alert·忠实)", dlg_open(pg, 3000))
        chk("F8 恰 1 POST", len(posts_all) == 1, f"posts={posts_all}")

        # ═══ G: 保存后再点保存=无修改静默(旧 :94 外门 false=静默·snap 同态) ═══
        wait_quiet(pg)
        d.get_by_role("button", name="保存", exact=True).click()
        pg.wait_for_timeout(1200)
        chk("G1 无修改静默: 零 toast+零新 POST",
            pg.locator(".el-message").count() == 0 and len(posts_all) == 1,
            f"toasts={toast_snap(pg)} posts={len(posts_all)}")
        d.get_by_role("button", name="关闭", exact=True).click()
        pg.wait_for_timeout(400)

        # ═══ H: 无 dup 门负断言(同人再存成功=旧 doSave :93-132 全文无 dup 检索·与 tdic :50-54 差异如实) ═══
        pane.get_by_role("button", name="新增", exact=True).click()
        dlg_open(pg)
        d = dlg(pg)
        ok_h = search_pick(pg, d)
        chk("H1 二次检索带出同员", ok_h and fval(d, "公民身份号码(aac002)") == ID_FULL, fval(d, "公民身份号码(aac002)"))
        d.locator(".el-form-item", has_text="认定说明(aae013)").first.locator("input").first.fill(f"{MARK}再认")
        t2 = toast_snap(pg)
        with pg.expect_response(lambda r: r.request.method == "POST" and REQ_S in r.url, timeout=15000):
            d.get_by_role("button", name="保存", exact=True).click()
        chk("H2 无 dup 门: 同人第二条保存成功(负向断言正腿实证)", wait_msg(pg, "保存成功", t2), f"toast 现场={toast_snap(pg)}")
        cap2 = sql(f"SELECT atc020 FROM tc02 WHERE aac002='{ID_FULL}' AND aae013='{MARK}再认'")
        chk("H3 同人双存落库(count=2)", cap2 and tc02_resid() == "2", f"cap2={cap2} cnt={tc02_resid()}")
        if cap2:
            caps.append(cap2)
        d.get_by_role("button", name="关闭", exact=True).click()
        pg.wait_for_timeout(400)

        # ═══ I: tlMod 正腿载行(qsSelect :80-92 等义)+修改腿 atc024 更新 ═══
        # ⭐网格行序取材恒行(buildQ 时间倒序默认·323 课族): TABS.tdil sort=aae036→倒序=最新行在前→
        # .first=row2(再认·H 腿后存·aae036 更晚)非 row1(run1 I5/I6/I8/K2 四连假 FAIL 定谳=执行方取材错)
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
        chk("I2 修改弹窗开", ok_i)
        d = dlg(pg)
        chk("I3 修改态检索区隐藏(isNew=false)",
            d.locator("input[placeholder='输入身份证号或姓名查询']").count() == 0)
        chk("I4 载行: aac002=夹具号(qsSelect atc020 载行等义)", fval(d, "公民身份号码(aac002)") == ID_FULL,
            fval(d, "公民身份号码(aac002)"))
        chk("I5 载行: aae013=再认 marker(倒序首行=row2)", fval(d, "认定说明(aae013)") == f"{MARK}再认",
            fval(d, "认定说明(aae013)"))
        chk("I6 载行: atc021 空(H 腿未填日期=行值忠实)", fval(d, "工伤初发日期(atc021)") == "",
            repr(fval(d, "工伤初发日期(atc021)")))
        d.locator(".el-form-item", has_text="工伤报销金额(atc024)").first.locator("input").first.fill("88.00")
        t3 = toast_snap(pg)
        with pg.expect_response(lambda r: r.request.method == "POST" and REQ_S in r.url, timeout=15000):
            d.get_by_role("button", name="保存", exact=True).click()
        chk("I7 修改保存成功", wait_msg(pg, "保存成功", t3), f"toast 现场={toast_snap(pg)}")
        chk("I8 落库更新 row2 atc024=88.00(aae013 再认 marker 不变)",
            sql(f"SELECT atc024::text||'|'||aae013 FROM tc02 WHERE atc020={cap2}") == f"88.00|{MARK}再认",
            sql(f"SELECT atc024::text||'|'||aae013 FROM tc02 WHERE atc020={cap2}"))
        chk("I9 恰 3 POST(新增×2+修改)", len(posts_all) == 3, f"posts={posts_all}")
        d.get_by_role("button", name="关闭", exact=True).click()
        pg.wait_for_timeout(400)

        # ═══ J: tlDel confirm 取消支(:149 静默·无 atc104 型门=与 tdic 差异如实) ═══
        pane.get_by_role("button", name="删除", exact=True).click()
        ok_j = box_wait_msg(pg, "此操作不能回退，是否确认删除该条数据?")
        chk("J1 confirm 文案 verbatim(:151-155 半角问号)", ok_j)
        if ok_j:
            chk("J2 confirm title=提示信息(:153 verbatim)", box_title(pg) == "提示信息", box_title(pg))
            box_click(pg, "取消")
            pg.wait_for_timeout(1000)
            chk("J3 取消支静默: 零 POST+行仍在", len(posts_all) == 3 and tc02_resid() == "2")

        # ═══ K: tlDel confirm 正腿(删选行=row2·物理删=铁律8 候选改造·触发响应的点击在 expect_response 内) ═══
        pane.get_by_role("button", name="删除", exact=True).click()
        box_wait_msg(pg, "此操作不能回退，是否确认删除该条数据?")
        t5 = toast_snap(pg)
        with pg.expect_response(lambda r: r.request.method == "POST" and REQ_D in r.url, timeout=15000):
            box_click(pg, "确定")
        chk("K1 删除成功！toast(:145 verbatim)", wait_msg(pg, "删除成功！", t5), f"toast 现场={toast_snap(pg)}")
        chk("K2 落库物理删选行 row2(TC02 无逻辑删列=改造清单候选·如实申报)",
            sql(f"SELECT COUNT(1) FROM tc02 WHERE atc020={cap2}") == "0" and tc02_resid() == "1")
        # K3: tlDel 收尾 load 重载(选行清零假定恒行·407 课)→网格剩 row1
        still = False
        for _ in range(20):
            if pane.locator("tbody tr", has_text=ID_FULL).count() >= 1:
                still = True
                break
            pg.wait_for_timeout(500)
        chk("K3 删后 load 重载网格剩 row1", still)
        chk("K4 恰 4 POST(新增×2+修改+删除)", len(posts_all) == 4, f"posts={posts_all}")

        # ═══ IB: tlMod 载行纯日期腿(单437·2026-12-16 用户直令「把前台界面改成纯日期型」·恒行⑦随产品态勘正) ═══
        # 承载=row1(K 后唯一行·F 腿存 atc021/022/023=2026-06-01/07-01/08-01+TL_COPY aac006)。wire 形=T 串
        # yyyy-MM-ddTHH:mm:ss.000+08:00(127 桥单毒源链·debug437 BEFORE 实拍)→显示层 boDate 截 10 位;
        # tdil 三件 picker=value-format YYYY-MM-DD 宽解析(BEFORE 已纯实拍=工单「若现显示空/tail」条件不成立
        # →绑定零触碰)·本腿断言取真实载行(修改键重载·非 UI 保存后回显)。纯显示腿零 POST。
        pane.locator("tbody tr", has_text=ID_FULL).first.click()
        pg.wait_for_timeout(500)
        pane.get_by_role("button", name="修改", exact=True).click()
        ok_ib = dlg_open(pg)
        if not ok_ib:  # 407 课: current-change(null) 伪事件守卫·重试一次
            pane.locator("tbody tr", has_text=ID_FULL).first.click()
            pg.wait_for_timeout(500)
            pane.get_by_role("button", name="修改", exact=True).click()
            ok_ib = dlg_open(pg)
        chk("IB2 修改弹窗开(row1 承载)", ok_ib)
        d = dlg(pg)
        chk("IB3 载行: atc021 显示纯日期(F 腿存值·boDate 截 10 位·单437)",
            fval(d, "工伤初发日期(atc021)") == "2026-06-01", repr(fval(d, "工伤初发日期(atc021)")))
        chk("IB4 载行: atc022/023 显示纯日期",
            fval(d, "工伤认定日期(atc022)") == "2026-07-01" and fval(d, "工伤报销日期(atc023)") == "2026-08-01",
            fval(d, "工伤认定日期(atc022)") + "/" + fval(d, "工伤报销日期(atc023)"))
        chk("IB5 载行: aac006 显示纯日期==视图行实值(夹具锚恒行·boDate 截 10 位)",
            fval(d, "出生日期(aac006)") == PAR["aac006_v"], repr(fval(d, "出生日期(aac006)")))
        _ib4 = [fval(d, l) for l in ("出生日期(aac006)", "工伤初发日期(atc021)",
                                      "工伤认定日期(atc022)", "工伤报销日期(atc023)")]
        chk("IB6 无尾巴负断言: 四值零秒尾零 T 串(+08 亦无·单437)",
            all("00:00:00" not in v and "T0" not in v and "+08" not in v for v in _ib4), repr(_ib4))
        chk("IB7 零新 POST(纯显示腿)", len(posts_all) == 4, f"posts={len(posts_all)}")
        d.get_by_role("button", name="关闭", exact=True).click()
        pg.wait_for_timeout(400)

        # ═══ M: 删 row1 收尾(load 重载清选行→重选再删=恒行·M1 形) ═══
        pane.locator("tbody tr", has_text=ID_FULL).first.click()
        pg.wait_for_timeout(600)
        pane.get_by_role("button", name="删除", exact=True).click()
        box_wait_msg(pg, "此操作不能回退，是否确认删除该条数据?")
        t6 = toast_snap(pg)
        with pg.expect_response(lambda r: r.request.method == "POST" and REQ_D in r.url, timeout=15000):
            box_click(pg, "确定")
        chk("M1 row1 删除成功", wait_msg(pg, "删除成功！", t6), f"toast 现场={toast_snap(pg)}")
        chk("M2 同人双存全清(tc02 count=0)", tc02_resid() == "0")

    # ═══ S9: 清场+发号器/audit delta 断言化 ═══
    clean = unfix(caps)
    s_end = seq2()
    audit_post = int(sql("SELECT COUNT(1) FROM wb_audit_log") or 0)
    chk("S1 seq_tc02_atc020 净 delta=+2(插 2 删不耗)", seq_pre is not None and s_end == seq_pre + 2,
        f"pre={seq_pre} end={s_end}")
    chk("S2 audit Δ==interaction POST 数(321 课机械互恰)", audit_post - audit_pre == len(posts_all) == 5,
        f"audit Δ={audit_post - audit_pre} posts={len(posts_all)}")
    chk("S3 POST 集=恰 5 且全 interaction", len(posts_all) == 5 and len(proc_posts) == 0,
        f"posts={posts_all} proc={proc_posts}")
    chk("S4 零崩词", not errs, "; ".join(errs[:3]))
    chk("S5 零 4xx/5xx", not badresp, "; ".join(badresp[:3]))
except Exception as e:
    import traceback
    traceback.print_exc()
    print(f"PROBE-CRASH: {e}")
    _caps = [c for c in (globals().get("caps") or []) if c] + \
            ([x for x in sql(f"SELECT COALESCE(atc020::text,'') FROM tc02 WHERE aac002='{ID_FULL}' AND aae013 LIKE '{MARK}%'").splitlines() if x])
    unfix(_caps)
    sys.exit(3)

print(f"═══ ui411w2 结果: PASS {NP - NF} / FAIL {NF} · S9={'OK' if clean else 'FAIL'} ═══")
sys.exit(0 if (NF == 0 and clean) else 1)
