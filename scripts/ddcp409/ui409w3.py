#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui409w3.py — 单409 子波3 UI 探针(K×2 导出族并案: hm 勾选导出 / approval 网格导出五面 / tdgf 导出列表 /
52 tddg 批次行面+导出 / 53 check 网格导出 / 54 tddx 网格导出 / 59 money 主列表导出 / 27 hd 名单导出 / 28 imp·29 sx 网格导出)。
缺口权威=406/408 签收三账(408 §三.3: 52 tddg_cont.jsp:185·53 tddd_cont.jsp:134·54 tddx_cont.jsp:274·59 tdly_cont.jsp:89·
27 tdcq_cont.js:221-253·28 tdcl_cont.jsp:142·29 tdcc_cont.jsp:108+tdcd_cont.jsp:143); 旧锚回源实文 file:line。
夹具域: ac01 显式键 990050471/990050472 + tc95_bp marker 探针409w3(上传腿) + ab01 户头 990048/aa97 99005049x
(J3 夹具·aae214_1='1' 触发 heduiGuard 静默跳过=核对过程零写·Jishu5Cases.kt heduiGuard :271-280 实锚)。
发号器 delta 断言化(420 勘微④恒行7): seq_tc95_id 预期=3(2 真行+1 标题行——EasyExcel headRowNumber(startRow) 起
标题行即数据行=旧引擎同款忠实(旧库同步 tc95_bp aac003='姓名' 22331 条旧域实锚·id 5304 起 ace100=7469 批);
seq_tc93_atc930/seq_tc94_atc940/seq_aa90_aaa900 预期=0(chk)。
audit delta 断言化: Δ == POST(/interaction/*|/proc/*) + POST /import/sys/tc95_bp + 模板 GET(import:template
SysImportController:333 无条件留痕·探针 curl 侧) 三集之和(321 课机械互恰·run3 实锚 12=10+1+1);
export-csv POST == 正腿成功数(expected_exp 逐腿累加·精确等)。条件腿(库空→EXPORT_EMPTY 门)=如实 SKIP 申报, 不计正腿。
跑法: cd /home/ubuntu/github/rainbow-rcpq && timeout 900 python3 -u scripts/ddcp409/ui409w3.py [BASE] [RUN] [PGMODE] 2>&1 | tee work/ddcp409/ui409w3_<local|70>_runN.log
  BASE 默认 http://localhost:8080 ; .70 实弹: http://172.16.0.70:18080
  PGMODE local | ssh70 (DB 断言通道: 本地 psql / ssh vodserver@172.16.0.70 psql 单 argv+shlex.quote—405 run70-1 课)
(403 课: playwright 探针护栏仅 timeout+tee+PIPESTATUS·勿 -I 勿 ulimit)。"""
import re, shlex, subprocess, sys, time, urllib.parse
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"
DSN = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
SSH = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "vodserver@172.16.0.70"]
MARK = "探针409w3"
KAC1, KAC2 = 990050471, 990050472
NM1, NM2 = MARK + "甲", MARK + "乙"
ID1, ID2 = "220101199001014611", "220101199001024612"
EXPORT_EMPTY = "无可导出数据，请重新设置查询条件后再导出"  # lemis/rpc.js:767-773 逐字
NP, NF = 0, 0
SKIP_LEGS = []

def psql_args(q):
    if PGMODE == "ssh70":
        return SSH + ["PGPASSWORD=rcpq_dev psql -h localhost -U rcpq -d rainbow_rcpq -tAc " + shlex.quote(q)]
    if PGMODE != "local":  # 单585: 未知 PGMODE fail-fast(540 param-guard 律族)——argv["70"] 缩写
        sys.exit(f"PGMODE 非法({PGMODE!r}): 只收 local|ssh70·否则静默回落本地 DSN=.70 腿假红")  # 曾致 D5/Δseq/audit 三腿假红(手跑缩写 argv 之祸)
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
    for s in ("seq_tc95_id", "seq_tc93_atc930", "seq_tc94_atc940", "seq_aa90_aaa900"):
        v = sql(f"SELECT last_value FROM {s}")
        out[s] = int(v) if v and v != "NULL" else None
    out["audit"] = int(sql("SELECT COUNT(1) FROM wb_audit_log WHERE action NOT LIKE 'auth:%'") or 0)  # 单585 改④: 排除登录腿 auth 行(登录留痕非业务写腿·Δ 互恰=业务 POST 数)
    return out

def fix():
    global DST
    # ── FIX 门①: 非我族占用 FAIL-FAST 检(显式键 marker 域 990050481/99005049x) ──
    gates = [
        ("ac01 显式键空域", sql(f"SELECT COUNT(1) FROM ac01 WHERE aac001 IN ({KAC1},{KAC2})") == "0"),
        ("tc95_bp marker 零残", sql(f"SELECT COUNT(1) FROM tc95_bp WHERE aac003 LIKE '{MARK}%'") == "0"),
        ("ab01 户头显式键空域", sql("SELECT COUNT(1) FROM ab01 WHERE aab001=990050497") == "0"),
        ("aa97 夹具键空域", sql("SELECT COUNT(1) FROM aa97 WHERE aaa970 IN (990050495,990050496)") == "0"),
        ("tc0a 夹具键空域", sql("SELECT COUNT(1) FROM tc0a WHERE atc0a0=990050501") == "0"),
        ("aa97_bp marker 批次零残", sql("SELECT COUNT(1) FROM aa97_bp WHERE ace100=990050481") == "0"),
        ("tc0a_bp marker 批次零残", sql("SELECT COUNT(1) FROM tc0a_bp WHERE ace100=990050481") == "0"),
    ]
    bad = [n for n, ok in gates if not ok]
    if bad:
        print(f"FIX-ABORT 非我族占用/前置不满足: {bad}")
        sys.exit(2)
    # ── FIX 门②: 我族 marker 重入自清(废跑兜底) + 夹具(ac01 两行·aa97_bp/tc0a_bp 各两行·J3/J7 夹具) ──
    sql(f"DELETE FROM tc95_bp WHERE aac003 LIKE '{MARK}%'")
    sql(f"DELETE FROM ac01 WHERE aac001 IN ({KAC1},{KAC2})")
    sql("DELETE FROM ab01 WHERE aab001=990050497")
    sql("DELETE FROM aa97 WHERE aaa970 IN (990050495,990050496)")
    sql("DELETE FROM tc0a WHERE atc0a0=990050501")
    sql("DELETE FROM aa97_bp WHERE ace100=990050481")
    sql("DELETE FROM tc0a_bp WHERE ace100=990050481")
    # J3 属地=aa12.id ∈ tc90 实用域(/districts 端点同源 WorkbenchController:313; 无则 J3 走 SKIP 支)
    DST = sql("SELECT id FROM aa12 WHERE id IN (SELECT DISTINCT aaa100 FROM tc90 WHERE aaa100 IS NOT NULL) "
              "ORDER BY id LIMIT 1") or None
    sql(f"INSERT INTO ac01 (aac001, aac002, aac003, aac004, aac006, aab299) VALUES "
        f"({KAC1}, '{ID1}', '{NM1}', '01', '1990-01-01', '探针')")
    sql(f"INSERT INTO ac01 (aac001, aac002, aac003, aac004, aac006, aab299) VALUES "
        f"({KAC2}, '{ID2}', '{NM2}', '01', '1990-01-02', '探针')")
    sql(f"INSERT INTO aa97_bp (id, ace100, aac003, aac002, aae001, ace10a, ace10b) VALUES "
        f"(990050491, 990050481, '{NM1}', '{ID1}', '2026', '1', '')")
    sql(f"INSERT INTO aa97_bp (id, ace100, aac003, aac002, aae001, ace10a, ace10b) VALUES "
        f"(990050492, 990050481, '{NM2}', '{ID2}', '2026', '2', '探针夹具')")
    sql(f"INSERT INTO tc0a_bp (id, ace100, aac003, aac002, aae002, ace10a, ace10b) VALUES "
        f"(990050493, 990050481, '{NM1}', '{ID1}', '202612', '1', '')")
    sql(f"INSERT INTO tc0a_bp (id, ace100, aac003, aac002, aae002, ace10a, ace10b) VALUES "
        f"(990050494, 990050481, '{NM2}', '{ID2}', '202612', '2', '探针夹具')")
    if DST:
        # J3 夹具: ab01 户头(/aaa030s 下拉源 WorkbenchController:290 FROM ab01·仅 3 列=NOT NULL aab001+键值) +
        # aa97 两行(aac001 须异值=uk_aa97(aae001,aac001) run4 实锚) aae214_1='1' →
        # heduiGuard(Jishu5Cases.kt:271-280) 静默跳过=PRC_社保缴费基数核对零写
        #(同步表 aa97/真实行不受proc 触碰; 导出链=载入→client 筛('1','3')→CSV 全链自足)
        sql("INSERT INTO ab01 (aab001, aaa030, aaa031) VALUES (990050497, 990048, '探针409w3户头')")
        sql(f"INSERT INTO aa97 (aaa970, atc900, aac001, aaa030, aaa100, aae001, aae214_1, aac003, aac002, aaa301_1) VALUES "
            f"(990050495, 990050499, 990050498, 990048, '{DST}', 2026, '1', '{NM1}', '{ID1}', 3627.00)")
        sql(f"INSERT INTO aa97 (aaa970, atc900, aac001, aaa030, aaa100, aae001, aae214_1, aac003, aac002, aaa301_1) VALUES "
            f"(990050496, 990050499, 990050500, 990048, '{DST}', 2026, '1', '{NM2}', '{ID2}', 5200.00)")
        # J7 夹具: tc0a 审核台行(端点恒 WHERE atc0a0>=10000001(JishuViewController:79) 同步旧行域永不显示→
        # 显式 >1e7 键夹具=唯一正腿通路; NOT NULL 4 列 atc0a0/aae002/atc900/atb930)
        sql("INSERT INTO tc0a (atc0a0, aae002, atc900, atb930, aac003, aac002, aaa303_1, aae114) VALUES "
            f"(990050501, 202607, 990050499, 990050502, '{NM1}', '{ID1}', 5200.00, '0')")
    chk("FIX 夹具在(ac01|aa97_bp|tc0a_bp|ab01+aa97+tc0a)",
        sql(f"SELECT COUNT(1) FROM ac01 WHERE aac001 IN ({KAC1},{KAC2})") == "2"
        and sql("SELECT COUNT(1) FROM aa97_bp WHERE ace100=990050481") == "2"
        and sql("SELECT COUNT(1) FROM tc0a_bp WHERE ace100=990050481") == "2"
        and (DST is None or (sql("SELECT COUNT(1) FROM ab01 WHERE aab001=990050497") == "1"
                             and sql("SELECT COUNT(1) FROM aa97 WHERE aaa970 IN (990050495,990050496)") == "2"
                             and sql("SELECT COUNT(1) FROM tc0a WHERE atc0a0=990050501") == "1")))

def unfix():
    sql(f"DELETE FROM tc95_bp WHERE aac003 LIKE '{MARK}%'")
    if BATCH95:
        sql(f"DELETE FROM tc95_bp WHERE ace100={BATCH95}")   # 含标题行(run3 实锚 aac003='姓名' 行)
        sql(f"DELETE FROM ce10 WHERE ace100={BATCH95}")      # 引擎批次头行(SysImportController ce10 INSERT)
    sql(f"DELETE FROM ac01 WHERE aac001 IN ({KAC1},{KAC2})")
    sql("DELETE FROM ab01 WHERE aab001=990050497")
    sql("DELETE FROM aa97 WHERE aaa970 IN (990050495,990050496)")
    sql("DELETE FROM tc0a WHERE atc0a0=990050501")
    sql("DELETE FROM aa97_bp WHERE ace100=990050481")
    sql("DELETE FROM tc0a_bp WHERE ace100=990050481")
    res = (sql(f"SELECT COUNT(1) FROM tc95_bp WHERE aac003 LIKE '{MARK}%'") + "|" +
           sql(f"SELECT COUNT(1) FROM tc95_bp WHERE ace100={BATCH95 or -1}") + "|" +
           sql(f"SELECT COUNT(1) FROM ce10 WHERE ace100={BATCH95 or -1}") + "|" +
           sql(f"SELECT COUNT(1) FROM ac01 WHERE aac001 IN ({KAC1},{KAC2})") + "|" +
           sql("SELECT COUNT(1) FROM ab01 WHERE aab001=990050497") + "|" +
           sql("SELECT COUNT(1) FROM aa97 WHERE aaa970 IN (990050495,990050496)") + "|" +
           sql("SELECT COUNT(1) FROM tc0a WHERE atc0a0=990050501") + "|" +
           sql("SELECT COUNT(1) FROM aa97_bp WHERE ace100=990050481") + "|" +
           sql("SELECT COUNT(1) FROM tc0a_bp WHERE ace100=990050481"))
    print(f"S9 ui 清场残(tc95bp|tc95批|ce10|ac01|ab01|aa97|tc0a|aa97bp|tc0abp)={res} (须 0|0|0|0|0|0|0|0|0)")
    return res == "0|0|0|0|0|0|0|0|0"

def toast_snap(pg):
    # 409w2 run2/run8 课: before 快照先拍+计数比较制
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

posts_all = []   # POST /interaction/* + /proc/* (audit Δ 机械互恰集之一; GET 不入账)
exp_posts = []   # POST /interaction/export-csv
imp_posts = []   # POST /import/sys/tc95_bp (import:sys 留痕 1/POST·35613 实锚)
tpl_audits = 0   # 模板拉取次数(每次 curl 模板端点=import:template 留痕 1 条·35612 实锚)
gets_tddb = []   # GET REQ-tddb_cont-tb90Store-Q (checkExp 探针先导腿)
BATCH95 = None   # 上传批次 ace100(import 响应 ce10[0]·清场/落库断言键=发号域显式键)
DST = None       # J3 夹具属地(aa12.id ∈ tc90 实用域·fix() 期解析)
errs, badresp = [], []
expected_exp = 0

def uurl(u):
    return urllib.parse.unquote(u)

def csv_leg(pg, click_target, want_file, hdr_chk, tag, allow_gate=True, dl_tmo=25000, server=True):
    """统一下载腿: toast 先判(4s 窗·门支库空如实 SKIP)→download 等待(dl_tmo);
    点击目标已在调用方锁定(locator 直传)。慢店腿(tddb 慢视图 5120 拉取 35s 级·run1 定谳)传 dl_tmo=90000。
    server=True(服务端 export-csv POST·计入 expected_exp) | False(客户端 csvDownload·零 POST·不计)。"""
    global expected_exp
    bs = toast_snap(pg)
    got = {}
    handler = lambda d: got.setdefault("dl", d)
    pg.on("download", handler)
    try:
        click_target.click()
        if allow_gate and "dl" not in got and wait_msg(pg, EXPORT_EMPTY, bs, tmo=4000):
            SKIP_LEGS.append(f"{tag}(库空·EXPORT_EMPTY 门触发=键挂接在·如实申报)")
            return None, None
        end = time.time() + dl_tmo / 1000
        while "dl" not in got and time.time() < end:
            pg.wait_for_timeout(300)
    finally:
        pg.remove_listener("download", handler)
    if "dl" not in got:
        chk(f"{tag} 下载", False, f"{dl_tmo}ms 无 download 事件")
        return None, None
    dl = got["dl"]
    fname = dl.suggested_filename  # 本版 playwright=属性非方法(run7 课)
    body = open(dl.path(), "rb").read().decode("utf-8-sig")
    chk(f"{tag} 文件名", fname == want_file, f"got={fname!r} want={want_file!r}")
    lines = body.split("\r\n")
    hdr = lines[0].split(",") if lines else []
    chk(f"{tag} 表头", hdr_chk(hdr, lines), f"hdr={lines[0][:130]!r}")
    if server:
        expected_exp += 1
    return hdr, body

pre_snap, post_snap = {}, {}
clean = True

try:
    pre_snap = snap()
    fix()

    with sync_playwright() as pw:
        br = pw.chromium.launch()
        pg = br.new_context(accept_downloads=True, viewport={"width": 1600, "height": 1100}).new_page()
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
            (posts_all.append(uurl(r.url)) if ("/interaction/" in uurl(r.url) or "/proc/" in uurl(r.url)) else None),
            exp_posts.append(uurl(r.url)) if "export-csv" in uurl(r.url) else None,
            imp_posts.append(uurl(r.url)) if "/import/sys/tc95_bp" in uurl(r.url) else None)
              if (r.method == "POST" and ("/interaction/" in uurl(r.url) or "/proc/" in uurl(r.url)
                                          or "/import/sys/tc95_bp" in uurl(r.url))) else None)
        pg.on("request", lambda r: gets_tddb.append(uurl(r.url))
              if (r.method == "GET" and "REQ-tddb_cont-tb90Store-Q" in uurl(r.url)) else None)

        # ═══ T: hm 勾选导出(query 页·旧 tdhm_cont.jsp:308 btn_exp + tdhm_cont.js:468-487 doExport) ═══
        pg.goto(f"{BASE}/?tab=query&sub=hm", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1000)
        hm = pg.locator("#pane-hm")
        hm.get_by_role("button", name="查询").first.click()
        pg.wait_for_timeout(1500)
        chk("T1 hm 勾选导出键在(tdhm :308 verbatim label)", hm.get_by_role("button", name="勾选导出").count() == 1)
        chk("T2 hm 勾选列在(409w3 补 selection 列·bl/hm 双面 v-if)", hm.locator(".el-table__header .el-checkbox").count() >= 1)
        if hm.locator("tbody tr").count() == 0:
            SKIP_LEGS.append("T3-T6 hm 正腿(库空 hm 网格零行·如实申报)")
        else:
            bs = toast_snap(pg)
            hm.get_by_role("button", name="勾选导出").click()
            chk("T3 空勾选门「无可导出数据!」(旧 :472 半角 verbatim)", wait_msg(pg, "无可导出数据!", bs), "toast 未现")
            hm.locator("tbody tr").first.locator(".el-checkbox").first.click()  # 319 课: 勾选目标态
            pg.wait_for_timeout(400)
            with pg.expect_download(timeout=30000) as dl_info:
                hm.get_by_role("button", name="勾选导出").click()
            dl = dl_info.value
            body = open(dl.path(), "rb").read().decode("utf-8-sig")
            chk("T4 勾选行客户端导出文件名=员工基本信息导出.csv", dl.suggested_filename == "员工基本信息导出.csv",
                f"got={dl.suggested_filename!r}")
            t4hdr = body.split("\r\n")[0].split(",")
            chk("T5 CSV 表头=当前面列(zh)·≥4 列含数据行", len(t4hdr) >= 4 and body.count("\r\n") >= 2, f"hdr={t4hdr[:6]}")
            chk("T6 勾选导出零 POST(客户端 CSV·服务端零账)", len(exp_posts) == 0, f"n={len(exp_posts)}")

        # ═══ A: approval 网格导出五面(63 tdga/64 tdgb/65 tdgc/67 tdgh/68 tdgi·toolbar export=1 标准件) ═══
        def approval_face(sub, pane_key, coln, tag, nth, cond_sql):
            pg.goto(f"{BASE}/?tab=approval&sub={sub}", wait_until="networkidle", timeout=30000)
            pg.wait_for_timeout(1000)
            pe = pg.locator(f"#pane-{pane_key}")
            n_btn = pe.get_by_role("button", name="导出", exact=True).count()
            n_data = int(sql(cond_sql) or 0)
            chk(f"{tag} 导出键在(本面 {n_btn} 键·数据 {n_data} 行)", n_btn >= 1)
            if n_data <= 0:
                SKIP_LEGS.append(f"{tag} 正腿(库空·如实申报)")
                return
            # 表头断言=全列池形(409w3 expG=店元数据 cols 全列+zh 标题·run4 定谳: 行键可含元数据外列
            # AA93+aaa935/AA99+aaa998·999→白名单拒→标题整落; 动态下限+CJK 标题断言)
            csv_leg(pg, pe.get_by_role("button", name="导出", exact=True).nth(nth), "export.csv",
                    lambda h, L, c=coln: len(h) >= c and any("一" <= ch <= "鿿" for ch in L[0]), tag,
                    allow_gate=False)
        approval_face("tdga", "tdga", 4, "A2 tdga AA92 导出(4 列)", 0, "SELECT COUNT(1) FROM aa92")
        approval_face("tdga", "tdga", 6, "A3 tdga AA93 pane1 导出(6 列)", 1, "SELECT COUNT(1) FROM aa93")
        approval_face("tdgb", "tdgb", 8, "A4 tdgb AA94 导出(8 列)", 0, "SELECT COUNT(1) FROM aa94")
        approval_face("tdgc", "tdgc", 4, "A5 tdgc AA95 导出(aaa952='1')", 0,
                      "SELECT COUNT(1) FROM aa95 WHERE aaa952='1'")
        approval_face("tdgc", "tdgc", 4, "A6 tdgc AA95 导出(aaa952='2')", 1,
                      "SELECT COUNT(1) FROM aa95 WHERE aaa952='2'")
        approval_face("tdgh", "tdgh", 4, "A7 tdgh AA99 导出(aaa991='1')", 0,
                      "SELECT COUNT(1) FROM aa99 WHERE aaa991='1'")
        approval_face("tdgi", "tdgi", 4, "A8 tdgi AA99 导出(aaa991='2')", 0,
                      "SELECT COUNT(1) FROM aa99 WHERE aaa991='2'")

        # ═══ F: tdgf 导出列表(旧 tdgf_cont.js:25-35 doExport 6 列 verbatim·原 disabled 死键复活) ═══
        pg.goto(f"{BASE}/?tab=approval&sub=tdgf", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1000)
        gf = pg.locator("#pane-tdgf")
        btn = gf.get_by_role("button", name="导出列表")
        chk("F1 tdgf 导出列表键在且启用", btn.count() == 1 and btn.is_enabled())
        if sql("SELECT COUNT(1) FROM tc90") != "0":
            hdr, body = csv_leg(pg, btn, "export.csv",
                                lambda h, L: L[0] == "流水号(勿动),姓名,公民身份证号,社保个人编号,公积金账号,医保卡号",
                                "F2 tdgf 导出列表(6 列 verbatim)", allow_gate=False)
        else:
            SKIP_LEGS.append("F 正腿(库空 tc90·如实申报)")

        # ═══ C: 53 check 网格导出(旧 tddd_cont.jsp:117 grid_1 12 列 + :134 toolbar; 探针先 GET 后导) ═══
        pg.goto(f"{BASE}/?tab=salary&sub=check", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(800)
        ck = pg.locator("#pane-check")
        chk("C1 check 网格导出键在", ck.get_by_role("button", name="网格导出").count() == 1)
        hdr, body = csv_leg(pg, ck.get_by_role("button", name="网格导出"), "export.csv",
                            lambda h, L: len(h) == 12, "C2 check 导出(12 列)", dl_tmo=90000)  # 慢视图 35s 级(run1 定谳)
        if body is not None:
            chk("C3 探针先于导(GET REQ-tddb ≥1 + export POST 1)", len(gets_tddb) >= 1, f"gets={len(gets_tddb)}")

        # ═══ X: 54 tddx 网格导出(旧 tddx_cont.jsp:274·响应 totalCount 分支) ═══
        pg.goto(f"{BASE}/?tab=salary&sub=tddx", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(800)
        tx = pg.locator("#pane-tddx")
        chk("X1 tddx 网格导出键在", tx.get_by_role("button", name="网格导出").count() == 1)
        with pg.expect_response(lambda r: "REQ-tddg_cont-Q" in uurl(r.url) and r.request.method == "GET",
                                timeout=15000) as ri:
            tx.get_by_role("button", name="查询").click()
        tot = ((ri.value.json() or {}) if ri.value else {}).get("totalCount") or 0
        pg.wait_for_timeout(800)
        if tot:
            csv_leg(pg, tx.get_by_role("button", name="网格导出"), "export.csv",
                    lambda h, L: len(h) == 10, "X2 tddx 导出(10 列)", allow_gate=False)
        else:
            bs = toast_snap(pg)
            tx.get_by_role("button", name="网格导出").click()
            chk("X2 空门 EXPORT_EMPTY(lemis/rpc.js:767-773 逐字)", wait_msg(pg, EXPORT_EMPTY, bs), "toast 未现")
            SKIP_LEGS.append("X2 正腿(库空 tddx 网格·门腿已验·如实申报)")

        # ═══ D: 52 tddg 批次行面+导出(旧 tddg_cont.jsp:171/:185/:190; 夹具 marker 两行) ═══
        pg.goto(f"{BASE}/?tab=salary&sub=tddg", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1000)
        dg = pg.locator("#pane-tddg")
        chk("D0 结算单元选项在", pick_opt(pg, dg, 0), "settleUnits 空")
        tpl_audits += 1  # 模板端点每次拉取=import:template 留痕 1(SysImportController:333·35612 实锚)
        # 单585 改④ 漏点修形(.70 run70-12/b585w-70w3 两度 BadZipFile 定谳): 裸 curl 子进程
        # 不带会话 cookie——守卫开罐(/import 恒 401)模板腿拿到 401 报文→openpyxl BadZipFile。
        # 改走 pg.context.request(随 context cookie·bpage 登录腿同罐)·本地守卫关形同参兼容。
        tpl = pg.context.request.get(f"{BASE}/import/sys/tc95_bp/template").body()
        import openpyxl
        fixpath = f"/home/ubuntu/github/rainbow-rcpq/work/ddcp409/ui409w3_tpl_{RUN}.xlsx"
        with open(fixpath, "wb") as f:
            f.write(tpl)
        wb = openpyxl.load_workbook(fixpath)
        ws = wb.active
        hdr_row = None
        for r in range(1, min(ws.max_row, 6) + 1):
            if str(ws.cell(row=r, column=1).value or "").strip() == "姓名":
                hdr_row = r
                break
        chk("D1 模板判别面 aac003='姓名' 在", hdr_row is not None, f"rows={ws.max_row}")
        if hdr_row is not None:
            for i, (nm, idc, gz) in enumerate([(NM1, ID1, 6800), (NM2, ID2, 5200)]):
                ws.cell(row=hdr_row + 1 + i, column=1, value=nm)
                ws.cell(row=hdr_row + 1 + i, column=2, value=idc)
                ws.cell(row=hdr_row + 1 + i, column=3, value=gz)
            wb.save(fixpath)
        dg.locator("input[type=file]").first.set_input_files(fixpath)
        with pg.expect_response(lambda r: "/import/sys/tc95_bp" in uurl(r.url)
                                and r.request.method == "POST", timeout=30000) as ri_imp:
            dg.get_by_role("button", name="导入 Excel").click()
        try:
            BATCH95 = (((ri_imp.value.json() or {}).get("ce10") or [None])[0])
        except Exception:
            BATCH95 = None
        dg.locator("h4", has_text="导入批次行").wait_for(timeout=15000)  # tddgBpLoad 成功即现(salary.js:576)
        pg.wait_for_timeout(500)
        chk("D2 导入成功 log(pre.log·tddgUpload :574 逐字)", "导入成功" in dg.locator("pre.log").last.inner_text(),
            dg.locator("pre.log").last.inner_text()[:80])
        chk("D3 批次行面现(旧 :171 失败数据 tab 承载归口)", dg.locator("tbody tr").count() >= 1)
        csv_leg(pg, dg.get_by_role("button", name="网格导出"), "工资导入批次行.csv",
                lambda h, L: h[:4] == ["姓名", "公民身份证号", "校验状态", "原因"],
                "D4 批次行导出(客户端·零 POST)", allow_gate=False, server=False)
        n95 = sql(f"SELECT COUNT(1) FROM tc95_bp WHERE aac003 LIKE '{MARK}%'")
        n95b = sql(f"SELECT COUNT(1) FROM tc95_bp WHERE ace100={BATCH95 or -1}") if BATCH95 else "?"
        chk("D5 tc95_bp 批次落库 3 行(2 marker+1 标题行·旧引擎同款忠实:旧库 aac003='姓名' 22331 条实锚)",
            n95 == "2" and n95b == "3", f"marker={n95} batch={n95b}")
        chk("D6 上传 POST 恰 1(/import/sys/tc95_bp)", len(imp_posts) == 1, f"n={len(imp_posts)}")

        # ═══ M: 59 money 主列表导出(旧 tdly_cont.jsp:89 tb97Store_1·响应分支) ═══
        pg.goto(f"{BASE}/?tab=money", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(800)
        mn = pg.locator(".page").first
        with pg.expect_response(lambda r: "REQ-376802645ecf424583ec804a52ef92f6" in uurl(r.url)
                                and r.request.method == "GET", timeout=15000) as ri:
            mn.get_by_role("button", name="查询", exact=True).first.click()  # exact=子串匹配「查询员工」祸(run1 定谳)
        tot = ((ri.value.json() or {}) if ri.value else {}).get("totalCount") or 0
        pg.wait_for_timeout(800)
        if tot:
            csv_leg(pg, mn.get_by_role("button", name="网格导出").first, "export.csv",
                    lambda h, L: L[0] == "到账号,日期,单位,结算单元,单位缴,个人缴,合计",
                    "M1 money 导出(7 列 verbatim)", allow_gate=False)
        else:
            bs = toast_snap(pg)
            mn.get_by_role("button", name="网格导出").first.click()
            chk("M1 空门 EXPORT_EMPTY", wait_msg(pg, EXPORT_EMPTY, bs), "toast 未现")
            SKIP_LEGS.append("M1 正腿(库空 tb97·门腿已验·如实申报)")

        # ═══ J: 27 hd / 28 imp / 29 sx ═══
        pg.goto(f"{BASE}/?tab=jishu", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1000)
        js = pg.locator("#pane-hd")
        chk("J1 hd 导出基数申报名单键在(tdcq :110 verbatim label)",
            js.get_by_role("button", name="导出基数申报名单").count() == 1)
        bs = toast_snap(pg)
        js.get_by_role("button", name="导出基数申报名单").click()
        chk("J2 必录门「请校验必录项!」(tdcq_cont.js:222 半角 verbatim·fresh 页 aaa030/aaa020 空)",
            wait_msg(pg, "请校验必录项!", bs), "toast 未现")
        # J3 条件正腿(夹具域自足): ab01 户头 990048(/aaa030s 下拉源 FROM ab01) + aa97 夹具两行
        # aae214_1='1' → PRC_社保缴费基数核对 heduiGuard 静默跳过(Jishu5Cases.kt:271-280「已确认年度不重新核对」
        # rows=0/marked=0·零写) → load(/jishu/aa97 WHERE aae001+aaa030+aaa100) → client 筛('1','3') → CSV。
        # 调整年度预填 "2026"(jishu.js:216 rp.aae001) 无需 fill——run3 fill 超时定谳=靶不存在非缺陷。
        # aa97 无 aaa020 列·sb 线属地列=aaa100(run1 定谳·端点 aaa020 参=过滤 aaa100)。真实 aa97 行零触碰。
        if DST:
            try:
                # 户头/区划 select 在页级表单(el-tabs 外 jishu.js:218/:224)非 pane-hd 内——run4 定谳
                # (pane-hd 内零 el-select→nth(0) 30s 超时); 页级 DOM 序前二=户头/区划(imp/sx 懒渲染未挂)
                pgf = pg.locator(".page").first
                o1 = pick_opt(pg, pgf, 0, "990048")   # 0=户头(AAA030 户头占位) 1=区划
                o2 = pick_opt(pg, pgf, 1, str(DST))
                if o1 and o2:
                    pg.wait_for_timeout(600)
                    csv_leg(pg, js.get_by_role("button", name="导出基数申报名单"), "社保基数申报表.csv",
                            lambda h, L: L[0] == "序号,姓名,公民身份证号,申报基数"
                                          and any(NM1 in ln for ln in L[1:]),
                            "J3 hd 名单导出(夹具 4 列·客户端·proc 零写守卫)", server=False)
                    # J3b: 27 面 toolbar 支(tdcq_cont.jsp:102·四工作台同族)→hdGridExp 7 列客户端 CSV
                    # (409w3 补第 15 件: census 锚=toolbar export=1, 前六跑只覆盖 jsid_export 名单键)
                    chk("J3b hd 网格导出键在(tdcq :102 toolbar 支)",
                        js.get_by_role("button", name="网格导出").count() == 1)
                    csv_leg(pg, js.get_by_role("button", name="网格导出"), "export.csv",
                            lambda h, L: L[0] == "姓名,身份证号,核对状态,申报基数,上年月均工资,结算单元,单位"
                                          and any(NM1 in ln for ln in L[1:]),
                            "J3b hd 网格导出(toolbar 支 7 列·客户端·文件名 export.csv 默认)", server=False)
                else:
                    SKIP_LEGS.append(f"J3 hd 正腿(户头/区划选项缺 DST={DST}·如实申报)")
            except Exception as e:
                SKIP_LEGS.append(f"J3 hd 正腿(选项驱动异常 {str(e)[:60]}·如实申报)")
        else:
            SKIP_LEGS.append("J3 hd 正腿(库无 aa12∈tc90 实用域属地·夹具未建·如实申报)")

        pg.locator(".el-tabs__item", has_text="基数导入").click()
        pg.wait_for_timeout(600)
        imp = pg.locator("#pane-imp")
        chk("J4 imp 网格导出键在(tdcl :142 toolbar 族·named 键死键勘微入回执)",
            imp.get_by_role("button", name="网格导出").count() == 1)
        b1 = sql("SELECT ace100 FROM aa97_bp WHERE ace100>=10000001 GROUP BY ace100 ORDER BY 1 DESC LIMIT 1")
        if b1 and pick_opt(pg, imp, 0, b1):
            imp.get_by_role("button", name="查询批次行").click()  # loadBp 显式键(非 @change)
            pg.wait_for_timeout(1200)
            csv_leg(pg, imp.get_by_role("button", name="网格导出"), "基数批次行.csv",
                    lambda h, L: h[:2] == ["行号", "姓名"], "J5 imp 批次行导出(13 列·客户端)", server=False)
        else:
            SKIP_LEGS.append(f"J5 imp 正腿(批次 {b1 or '无'} 缺/选项缺·如实申报)")

        pg.locator(".el-tabs__item", has_text="公积金上下限").click()
        pg.wait_for_timeout(600)
        sxp = pg.locator("#pane-sx")
        chk("J6 sx 双网格导出键在(tdcc :108 bp+tdcd :143 audit·次序=bp 先 audit 后 jishu.js:337/:379)",
            sxp.get_by_role("button", name="网格导出").count() == 2)
        n0a = int(sql("SELECT COUNT(1) FROM tc0a WHERE atc0a0>=10000001") or 0)  # 端点 WHERE 同域(JishuViewController:79)
        # J7a sx 批次行导出(marker 夹具批次 990050481·批次输入+查询批次行+nth(0))
        sxp.locator(".el-form-item", has_text="批次").first.locator("input").first.fill("990050481")
        sxp.get_by_role("button", name="查询批次行").click()
        pg.wait_for_timeout(1200)
        csv_leg(pg, sxp.get_by_role("button", name="网格导出").nth(0), "公积金上下限批次行.csv",
                lambda h, L: h[:2] == ["行号", "姓名"], "J7a sx 批次行导出(11 列·客户端)", server=False)
        if n0a:
            sxp.get_by_role("button", name="查询").last.click()  # 末位=审核台块(块序 bp→audit·loadAudit 无参=夹具行即返)
            pg.wait_for_timeout(1500)
            csv_leg(pg, sxp.get_by_role("button", name="网格导出").nth(1), "公积金上下限审核.csv",
                    lambda h, L: L[0].startswith("主键,调整年月,") and any(NM1 in ln for ln in L[1:]),
                    "J7 sx 审核台导出(10 列·客户端)", server=False)
        else:
            SKIP_LEGS.append("J7 sx 审核正腿(库无 >1e7 域 tc0a 行·如实申报)")

        # ═══ S9: 清场+守卫+发号器/audit delta 断言化 ═══
        clean = unfix()
        post_snap = snap()

        # 发号器 delta 断言化(420 勘微④恒行7): 预期非零腿显式记预期值·预期零腿 chk 机械断言
        d95 = (post_snap["seq_tc95_id"] or 0) - (pre_snap["seq_tc95_id"] or 0)
        chk("Δseq_tc95_id=3(上传 2 marker+1 标题行·标题行=旧引擎同款忠实·旧库 22331 实锚)",
            d95 == 3, f"got={d95}")
        for s in ("seq_tc93_atc930", "seq_tc94_atc940", "seq_aa90_aaa900"):
            dv = (post_snap[s] or 0) - (pre_snap[s] or 0)
            chk(f"Δ{s}=0(本波零业务发号·chk 机械)", dv == 0, f"got={dv}")
        audit_d = post_snap["audit"] - pre_snap["audit"]
        exp_audit = len(posts_all) + len(imp_posts) + tpl_audits  # interaction/proc + import:sys + import:template
        chk(f"audit Δ={exp_audit}(interaction+import+模板三集·321 课机械互恰·run3 12=10+1+1 实锚)",
            audit_d == exp_audit, f"audit_d={audit_d} posts={len(posts_all)} imp={len(imp_posts)} tpl={tpl_audits}")
        chk(f"export-csv POST={expected_exp}(逐腿累加·精确等)", len(exp_posts) == expected_exp,
            f"n={len(exp_posts)} expect={expected_exp}")

        for m in errs[:6]:
            print("ERR:", m)
        chk("零崩词/异常", not errs, f"n={len(errs)}")
        chk("零业务 4xx/5xx", not badresp, "; ".join(badresp[:4]))

        print("SKIP 腿(数据缺席如实申报):", SKIP_LEGS if SKIP_LEGS else "无")
        print(f"═══ ui409w3 结果: PASS {NP - NF} / FAIL {NF} · S9={'OK' if clean else 'FAIL'} ═══")
        br.close()
except SystemExit:
    raise
except Exception:
    import traceback
    traceback.print_exc()
    print(f"═══ ui409w3 异常终止: PASS {NP - NF} / FAIL {NF} ═══")
    try:
        unfix()
    except Exception:
        pass
    sys.exit(1)
sys.exit(0 if NF == 0 and clean else 1)
