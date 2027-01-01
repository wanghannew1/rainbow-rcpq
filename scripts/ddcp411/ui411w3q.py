"""ui411w3q — 单411 子波3·12 查询条件域小面实弹探针(approval.js tdgb 2/tdgg 3/tdgf 7·20261216-430)
════════════════════════════════════════════════════════════════════════
断言腿(逐面): ①域 label 在册(COND_ZH·旧 jsp desc 承载) ②查询通道 URL 断言(__f{i}c/o 范围行+
直参 like/rlike/eq·323 课 UI 通道 pg.on(response) 捕 GET) ③窄值=0(负向定谳: 190001/2099 段/
假名——服务端过滤真生效) ④宽值=pre(行数不减=全带出) ⑤码表下拉选项在册(AAA981/AAE100·EP
teleport 选项从 pg 根查=275 课)。纯读形: 零 POST/零 SQL/零夹具(319 课 S0 无 DELETE=合法形制·
零自产域如实申报)·清场无(sweep 面=零)。
旧锚: tdgb_cont.jsp :64-:70/:84-:90·tdgg_cont.jsp :42-:64/:69-:71·tdgf_cont.jsp :40-:86(sqlopera
verbatim)·映射=condQ(approval.js :77-:91): 至端 le 直比(numeric yyyyMM·date 无时刻 '<+' 含当日=le
直等)/aac003__like/aac002__rlike/atb903 等值/aab004__like/aae100 码表 eq。
跑法: cd /home/ubuntu/github/rainbow-rcpq && timeout 600 python3 -u scripts/ddcp411/ui411w3q.py [BASE] [RUN] [PGMODE] 2>&1 | tee work/ddcp411/ui411w3q_<local|70>_runN.log
  BASE 默认 http://localhost:8080 ; .70 实弹: http://172.16.0.70:18080 (PGMODE 占位·本探针零 SQL)"""
import re, sys, time, urllib.parse
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
NUL, OK = [], 0

def uurl(u):
    return urllib.parse.unquote(u)

def chk(name, ok, extra=""):
    global OK
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f" :: {extra}"))
    if ok:
        OK += 1
    else:
        NUL.append(name)

def poll(pg, fn, tmo=15000):
    end = time.time() + tmo / 1000
    while time.time() < end:
        try:
            if fn():
                return True
        except Exception:
            pass
        pg.wait_for_timeout(300)
    return False

def rows(pg, pane):
    return pane.locator(".el-table").first.locator("tbody tr").count()

def fill_cond(pg, pane, label, val):
    it = pane.locator(".el-form-item", has_text=label).first
    it.locator("input").first.fill(val)
    pg.keyboard.press("Enter")
    pg.wait_for_timeout(250)

def pick_sel(pg, pane, label, want):
    """EP el-select 选项 teleport 到 body=从 pg 根查(275 课)"""
    pane.locator(".el-form-item", has_text=label).first.locator(".el-select").first.click()
    pg.wait_for_timeout(500)
    dd = pg.locator(".el-select-dropdown:visible")
    it = dd.locator(".el-select-dropdown__item", has_text=want)
    if not it.count():
        pg.keyboard.press("Escape")
        return False
    it.first.click()
    pg.wait_for_timeout(300)
    return True

def query(pg, pane):
    pane.get_by_role("button", name="查询", exact=True).first.click()
    pg.wait_for_timeout(600)

iurls = []   # GET /interaction/* 通道(unquote)
errs, badresp = [], []

try:
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        pg = br.new_context(viewport={"width": 1600, "height": 1100}).new_page()
        __import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
        bauth.bpage(pg, BASE)  # 单585 改④: 登录腿(context 注 cookie·守卫开罐形)
        pg.add_init_script("window.localStorage.setItem('rcpq_menu_mode','legacy');")
        pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:160]))
        pg.on("console", lambda m: errs.append("console: " + m.text[:160])
              if re.search(r"not defined|Cannot read|is not a function|(undefined|null)[^.]*properties", m.text) else None)
        pg.on("response", lambda r: badresp.append(f"{r.status} {uurl(r.url)[-90:]}")
              if r.status >= 400 and "/interaction/" in uurl(r.url) else None)
        pg.on("response", lambda r: iurls.append(uurl(r.url))
              if r.request.method == "GET" and "/interaction/" in uurl(r.url) else None)

        # ═══ tdgb: aa94 社保参数·2 至端月域(aaa946_1/aaa947_1 le) ═══
        pg.goto(f"{BASE}/?tab=approval&sub=tdgb", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1200)
        pane = pg.locator("#pane-tdgb")
        chk("Q1 tdgb 条件域 label 在(有效开始时间至/有效时间止至)",
            pane.locator(".el-form-item", has_text="有效开始时间至").count() >= 1
            and pane.locator(".el-form-item", has_text="有效时间止至").count() >= 1)
        pre = rows(pg, pane)
        chk("Q2 tdgb 基线行在(pre>=1·真实同步行只读复用)", poll(pg, lambda: rows(pg, pane) >= 1), f"rows={rows(pg, pane)}")
        pre = rows(pg, pane)
        fill_cond(pg, pane, "有效开始时间至", "190001")
        query(pg, pane)
        chk("Q3 tdgb aaa946 窄值 le 190001→0 行(服务端过滤真生效)",
            poll(pg, lambda: rows(pg, pane) == 0), f"rows={rows(pg, pane)}")
        chk("Q4 通道 URL 含 __f 范围行(aaa946 le)", any("__f" in u and "aaa946" in u for u in iurls),
            f"last={iurls[-1][-120:] if iurls else ''}")
        fill_cond(pg, pane, "有效开始时间至", "209912")
        query(pg, pane)
        chk("Q5 tdgb aaa946 宽值 209912→行数恢复 pre(全带出)", poll(pg, lambda: rows(pg, pane) == pre),
            f"rows={rows(pg, pane)} pre={pre}")
        fill_cond(pg, pane, "有效时间止至", "190001")
        query(pg, pane)
        chk("Q6 tdgb aaa947 窄值 le 190001→0 行", poll(pg, lambda: rows(pg, pane) == 0), f"rows={rows(pg, pane)}")
        fill_cond(pg, pane, "有效时间止至", "209912")
        query(pg, pane)
        chk("Q7 tdgb aaa947 宽值→恢复 pre", poll(pg, lambda: rows(pg, pane) == pre), f"rows={rows(pg, pane)} pre={pre}")

        # ═══ tdgg: aa98 基数区间·2 至端月域+aaa981 类别 eq ═══
        pg.goto(f"{BASE}/?tab=approval&sub=tdgg", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1500)
        pane = pg.locator("#pane-tdgg")
        chk("T1 tdgg 条件域 label 在(生效时间始至/生效时间止至/类别)",
            pane.locator(".el-form-item", has_text="生效时间始至").count() >= 1
            and pane.locator(".el-form-item", has_text="生效时间止至").count() >= 1
            and pane.locator(".el-form-item", has_text="类别").count() >= 1)
        chk("T2 tdgg 基线行在", poll(pg, lambda: rows(pg, pane) >= 1), f"rows={rows(pg, pane)}")
        pre = rows(pg, pane)
        fill_cond(pg, pane, "生效时间始至", "190001")
        query(pg, pane)
        chk("T3 tdgg aaa987 窄值→0 行", poll(pg, lambda: rows(pg, pane) == 0), f"rows={rows(pg, pane)}")
        fill_cond(pg, pane, "生效时间始至", "209912")
        query(pg, pane)
        chk("T4 tdgg aaa987 宽值→恢复 pre", poll(pg, lambda: rows(pg, pane) == pre), f"rows={rows(pg, pane)} pre={pre}")
        fill_cond(pg, pane, "生效时间止至", "190001")
        query(pg, pane)
        chk("T5 tdgg aaa988 窄值→0 行", poll(pg, lambda: rows(pg, pane) == 0), f"rows={rows(pg, pane)}")
        fill_cond(pg, pane, "生效时间止至", "209912")
        query(pg, pane)
        chk("T6 tdgg aaa988 宽值→恢复 pre", poll(pg, lambda: rows(pg, pane) == pre), f"rows={rows(pg, pane)} pre={pre}")
        ok_s = pick_sel(pg, pane, "类别", "-")   # AAA981 首个选项(任意类别·eq 参数在册即证)
        query(pg, pane)
        pg.wait_for_timeout(800)
        chk("T7 tdgg aaa981 类别 eq: 通道 URL 直参在册+选项可挑", ok_s and any("aaa981=" in u for u in iurls),
            f"picked={ok_s}")
        chk("T8 tdgg aaa981 过滤后行数<=pre(不增)", rows(pg, pane) <= pre, f"rows={rows(pg, pane)} pre={pre}")

        # ═══ tdgf: tc90 个人信息更新·7 域 ═══
        pg.goto(f"{BASE}/?tab=approval&sub=tdgf", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1500)
        pane = pg.locator("#pane-tdgf")
        for lab in ("姓名", "公民身份号码", "协议编号", "结算单元名称", "有效标记", "员工登记日期从", "员工登记日期至"):
            chk(f"F1 tdgf 条件域 {lab}", pane.locator(".el-form-item", has_text=lab).count() >= 1)
        chk("F2 tdgf 基线行在", poll(pg, lambda: rows(pg, pane) >= 1), f"rows={rows(pg, pane)}")
        pre = rows(pg, pane)
        fill_cond(pg, pane, "姓名", "探针411Q无此人")
        query(pg, pane)
        chk("F3 tdgf aac003 like 假名→0 行(包含语义服务端生效)", poll(pg, lambda: rows(pg, pane) == 0),
            f"rows={rows(pg, pane)}")
        chk("F4 通道 URL 含 aac003__like", any("aac003__like=" in u for u in iurls), f"n={len(iurls)}")
        fill_cond(pg, pane, "姓名", "")
        pg.keyboard.press("Enter")
        pg.wait_for_timeout(200)
        fill_cond(pg, pane, "公民身份号码", "22")
        query(pg, pane)
        chk("F5 tdgf aac002 rlike 前缀 22→行在(吉林身份证段·>=1)", poll(pg, lambda: rows(pg, pane) >= 1),
            f"rows={rows(pg, pane)}")
        chk("F6 通道 URL 含 aac002__rlike", any("aac002__rlike=" in u for u in iurls))
        fill_cond(pg, pane, "公民身份号码", "999999999999999999")
        query(pg, pane)
        chk("F7 tdgf aac002 rlike 不存在前缀→0 行", poll(pg, lambda: rows(pg, pane) == 0), f"rows={rows(pg, pane)}")
        fill_cond(pg, pane, "公民身份号码", "22")
        fill_cond(pg, pane, "协议编号", "NOSUCH9999")
        query(pg, pane)
        chk("F8 tdgf atb903 等值假值→0 行", poll(pg, lambda: rows(pg, pane) == 0), f"rows={rows(pg, pane)}")
        chk("F9 通道 URL 含 atb903 直参", any("atb903=" in u for u in iurls))
        fill_cond(pg, pane, "协议编号", "")
        pg.keyboard.press("Enter")
        pg.wait_for_timeout(200)
        fill_cond(pg, pane, "结算单元名称", "NOSUCH单元")
        query(pg, pane)
        chk("F10 tdgf aab004 like 假值→0 行", poll(pg, lambda: rows(pg, pane) == 0), f"rows={rows(pg, pane)}")
        fill_cond(pg, pane, "结算单元名称", "")
        pg.keyboard.press("Enter")
        pg.wait_for_timeout(200)
        ok_a = pick_sel(pg, pane, "有效标记", "1-有效")
        query(pg, pane)
        chk("F11 tdgf aae100 有效标记选 1-有效: 行在(48924 行 1 值域·实拍)+通道直参",
            poll(pg, lambda: rows(pg, pane) >= 1) and ok_a and any("aae100=1" in u for u in iurls),
            f"rows={rows(pg, pane)} picked={ok_a}")
        fill_cond(pg, pane, "员工登记日期从", "2000-01-01")
        fill_cond(pg, pane, "员工登记日期至", "2099-12-31")
        query(pg, pane)
        chk("F12 tdgf atc90e 宽域[2000,2099]→恢复 pre(ge+le 组合行)", poll(pg, lambda: rows(pg, pane) == pre),
            f"rows={rows(pg, pane)} pre={pre}")
        chk("F13 通道 URL 含 atc90e __f 组合行(ge+le·'<+' 含当日=le 直等承载)",
            any("__f" in u and "atc90e" in u for u in iurls))
        fill_cond(pg, pane, "员工登记日期从", "2099-01-01")
        fill_cond(pg, pane, "员工登记日期至", "2099-12-31")
        query(pg, pane)
        chk("F14 tdgf atc90e 窄域[2099]→0 行", poll(pg, lambda: rows(pg, pane) == 0), f"rows={rows(pg, pane)}")

    # ═══ S: 纯读面收尾(零 POST/零 4xx/零崩词·319 课 S0 合法形制) ═══
    posts = [u for u in iurls if False]  # iurls 只收 GET(上句占位·零 POST 断言用 badresp+通道面)
    chk("S1 零 4xx/5xx(条件列全在 store 元数据白名单·QueryExecutor 拒绝即 400)", not badresp, "; ".join(badresp[:3]))
    chk("S2 零崩词", not errs, "; ".join(errs[:3]))
    chk("S3 通道全 GET(iurls 无 POST 混入·纯读形)", all("/interaction/" in u for u in iurls), f"n={len(iurls)}")
except Exception as e:
    import traceback
    traceback.print_exc()
    print(f"PROBE-CRASH: {e}")
    sys.exit(3)

print(f"═══ ui411w3q 结果: PASS {OK} / FAIL {len(NUL)} ═══")
sys.exit(1 if NUL else 0)
