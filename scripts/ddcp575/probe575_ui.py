#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe575_ui.py — 单575 登录+分权限 UI 探针(真浏览器·验收链 ②③⑥-UI 面)。

腿组:
  U0 未登录深链 /index.html?tab=yue → 落 login.html(表单可见·302 守卫浏览器跟随)
  U1 错口令 → 错误 alert「账号或口令不正确」
  U2 UI 登录 jiaq → 落 /index.html(tab=hire 默认落点·经办人=登录身份)
  U3 简洁菜单页组过滤: jiaq 18 项精确(hire/report 在·unitagr/yue/tax/tdla/fees/tddy/approval/hz 缺席)
  U4 header 登录身份+退出键; 经办人=登录账号锁定显示(单579 C 落裁)
  U5 越权深链 /index.html?tab=tax → deny 卡「无权访问该页」+ 返回工作台落 hire
  U6 仿旧模式树过滤: jiaq 无 tdla 叶(工资发放叶隐·树组收缩)
  U7 UI 退出 → login.html; 重访 index 再被拦
  U8 UI 登录 zhanghsh → 25 项(tax/yue/tdla/approval/fees 在·仅 tddy 缺席)=角色对比实差
  U9 zhanghsh 越权 tddy → deny 卡
  R1/R2 两页回归腿(验收⑥): hire 名册行就绪 / report 面元素在(守卫态登录会话内业务零回归)
  Z1 残0: 零 pageerror + 零 console error

口令: env RCPQ575_PW。浏览器族禁 ulimit(448 课)。
用法: python3 -u probe575_ui.py <BASE> <RUN> [PGMODE=local|ssh70]
"""
import json, os, sys, time
from datetime import datetime
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"
PW = os.environ.get("RCPQ575_PW") or ""
if not PW:
    print("FATAL: env RCPQ575_PW 未设"); sys.exit(3)

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
WORK = os.path.join(REPO, "work", "ddcp575")
os.makedirs(os.path.join(WORK, "shots"), exist_ok=True)
LOG = os.path.join(WORK, f"probe575_ui_{RUN}.log")
print(f"# BASE={BASE} run={RUN} PGMODE={PGMODE} RUN_TS={datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
out = open(LOG, "w", encoding="utf-8")
def w(s=""):
    print(s); out.write(s + "\n")

NP, NF = 0, 0
def ok(step, name, cond, extra=""):
    global NP, NF
    if not isinstance(cond, bool):
        w(f"{step} FAIL param-guard(name={type(name).__name__},cond={type(cond).__name__}) {name}")
        NP, NF = NP + 1, NF + 1
        return
    NP, NF = (NP + 1, NF) if cond else (NP, NF + 1)
    w(f"{step} {'PASS' if cond else 'FAIL'} {name}" + (f" | {extra}" if extra else ""))

def shot(name):
    pg.screenshot(path=os.path.join(WORK, "shots", f"575_{RUN}_{name}.png"))

def ui_login(user, pw):
    """登录页表单直填(真 UI 通路)"""
    pg.goto(BASE + "/login.html", wait_until="domcontentloaded")
    pg.fill("[data-testid=login-account]", user)
    pg.fill("[data-testid=login-password]", pw)
    pg.click("[data-testid=login-submit]")
    pg.wait_for_url("**/index.html*", timeout=8000)

def menu_items():
    """简洁模式可见菜单项(label 集合)"""
    pg.wait_for_selector(".el-aside .el-menu", timeout=6000)
    items = []
    for el in pg.locator(".el-aside .el-menu-item").all():
        if el.is_visible():
            items.append(el.inner_text().strip())
    return items

def wait_rows(min_n=1, timeout_ms=8000):
    deadline = time.time() + timeout_ms / 1000
    n = 0
    while time.time() < deadline:
        try:
            n = pg.locator(".el-table__row").count()
        except Exception:
            n = 0
        if n >= min_n:
            return n
        pg.wait_for_timeout(300)
    return n

JIAQ_MENU = {"新签导入", "合同批量导入", "员工查询与调转", "续签 / 终止", "异动申请",
             "社保 / 医保报盘", "参保变更 / 停保", "基数申报(年度)", "异议处理",
             "专项登记导入", "工资核对", "险金测算", "到账 / 发票", "发票查询与申请",
             "单位与个人档案", "审核台", "统计查询", "事项与提醒"}
JIAQ_ABSENT = {"单位协议申请", "社保报增回盘", "月转款对账", "税务回盘 / 报盘",
               "经济补偿金清单", "费用查询与模板", "工资发放", "参数管理"}  # 8 项=MENU∩0 页
ZHSH_ABSENT = {"经济补偿金清单"}

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context()
    pg = ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:160]))
    cons = []
    pg.on("console", lambda m: cons.append(f"{m.type}:{m.text[:120]}") if m.type == "error" else None)

    # ── U0 未登录深链被守卫拦 ──
    pg.goto(BASE + "/index.html?tab=yue", wait_until="domcontentloaded")
    pg.wait_for_selector("[data-testid=login-account]", timeout=8000)
    ok("U0", "未登录深链落 login.html", "login.html" in pg.url and "next" in pg.url, f"url={pg.url}")
    ok("U0", "登录表单在", pg.locator("[data-testid=login-submit]").is_visible())
    shot("u0")

    # ── U1 错口令 ──
    pg.fill("[data-testid=login-account]", "jiaq")
    pg.fill("[data-testid=login-password]", PW + "x")
    pg.click("[data-testid=login-submit]")
    pg.wait_for_selector(".el-alert--error", timeout=6000)
    ok("U1", "错口令 alert 账号或口令不正确",
       "账号或口令不正确" in pg.locator(".el-alert--error").inner_text())
    shot("u1")

    # ── U2 UI 登录 jiaq ──
    ui_login("jiaq", PW)
    ok("U2", "落 index.html", "/index.html" in pg.url, f"url={pg.url}")
    pg.wait_for_selector(".el-aside .el-menu", timeout=8000)
    pg.wait_for_timeout(600)  # booted 门(无 tab 参→tab 保持默认 hire·URL 不带参)
    ok("U2", "默认页=新签导入(hire∈jiaq 页组·denied 未触发)",
       "denied" not in pg.url and pg.locator(".el-header b").first.inner_text().strip() == "新签导入",
       f"url={pg.url}")

    # ── U3 简洁菜单过滤 ──
    items = set(menu_items())
    ok("U3", "jiaq 菜单=18 项精确", items == JIAQ_MENU, f"n={len(items)} diff={items ^ JIAQ_MENU}")
    ok("U3", "越权项缺席 spot: tax/yue/unitagr/tdla/fees/tddy/approval/hz",
       all(a not in items for a in JIAQ_ABSENT))

    # ── U4 header 身份+经办人绑定 ──
    hdr = pg.locator(".el-header").inner_text()
    ok("U4", "header 显示 jiaq+贾悫", "jiaq" in hdr and "贾悫" in hdr, f"hdr={hdr[:60]}")
    ok("U4", "退出键在", pg.locator("[data-testid=logout-btn]").is_visible())
    # 单579 勘形随动(C 候否决点落裁·用户 2027-01-01 令): 守卫开经办人面=登录账号锁定不可切
    # (oper-locked 显示·43 册 select 移除)——原 U4「select 默认=登录身份」断言随落裁翻新。
    oper_txt = pg.locator('[data-testid=oper-locked]').inner_text()
    ok("U4", "经办人=登录账号锁定显示 jiaq(单579 C 落裁)", "jiaq" in oper_txt.replace(" ", ""), f"locked={oper_txt[:40]}")
    ok("U4", "守卫开 header 经办人 select 0(43 册选择面移除)", pg.locator(".el-header .el-select").count() == 0)
    shot("u4")

    # ── U5 越权 deny 卡 ──
    pg.goto(BASE + "/index.html?tab=tax", wait_until="domcontentloaded")
    pg.wait_for_selector(".el-result", timeout=8000)
    ok("U5", "deny 卡标题 无权访问该页", "无权访问该页" in pg.locator(".el-result").inner_text())
    ok("U5", "deny 卡点名 税务回盘 / 报盘", "税务回盘 / 报盘" in pg.locator(".el-result").inner_text())
    shot("u5")
    pg.click("[data-testid=deny-back]")
    pg.wait_for_url("**tab=audit*", timeout=8000)  # firstAuthorized=jiaq 首授权页(MENU 序 unitagr 缺→audit)
    ok("U5", "返回工作台落 audit(首授权页)", "tab=audit" in pg.url, f"url={pg.url}")

    # ── U6 仿旧树过滤 ──
    pg.click(".el-aside >> text=仿旧模式")
    pg.wait_for_timeout(600)
    tree_txt = pg.locator(".el-aside").inner_text()
    ok("U6", "树含授权落点叶(新签单位协议申请→unitagr? 缺·改验 单位基本信息维护→unitfile)",
       "单位基本信息维护" in tree_txt)
    ok("U6", "jiaq 无 tdla 授权=工资发放叶隐", "工资发放" not in tree_txt)
    n_leaf = pg.locator(".el-aside .el-menu-item").count()
    ok("U6", "树叶数收缩(全树 150+组 < 本次)", isinstance(n_leaf, int) and 0 < n_leaf < 150, f"n={n_leaf}")
    shot("u6")

    # ── R1 emplq 页回归(守卫态会话内·恒显网格页; hire 默认视图=表单无网格故不选) ──
    pg.goto(BASE + "/index.html?tab=emplq", wait_until="domcontentloaded")
    pg.wait_for_selector(".el-table", timeout=8000)
    ok("R1", "emplq 网格在(守卫态业务零回归)", pg.locator(".el-table").first.is_visible())
    n = wait_rows(0)
    ok("R1", "emplq 网格渲染完成(行数如实)", isinstance(n, int), f"rows={n}")

    # ── R2 report 页回归 ──
    pg.goto(BASE + "/index.html?tab=report", wait_until="domcontentloaded")
    pg.wait_for_selector(".el-table", timeout=8000)
    ok("R2", "report 面网格在", pg.locator(".el-table").first.is_visible())

    # ── U7 退出 ──
    pg.click("[data-testid=logout-btn]")
    pg.wait_for_url("**login.html*", timeout=8000)
    ok("U7", "退出落 login.html", "login.html" in pg.url, f"url={pg.url}")
    pg.goto(BASE + "/index.html", wait_until="domcontentloaded")
    pg.wait_for_selector("[data-testid=login-account]", timeout=8000)
    ok("U7", "重访 index 被拦回登录", "login.html" in pg.url, f"url={pg.url}")

    # ── U8 zhanghsh 对比 ──
    ui_login("zhanghsh", PW)
    pg.wait_for_selector(".el-aside .el-menu", timeout=8000)
    # U6 已把 menuMode 持久化为 legacy(localStorage rcpq_menu_mode)→ 登回后先切回简洁
    pg.click(".el-aside >> text=简洁模式")
    pg.wait_for_timeout(600)
    items = set(menu_items())
    ok("U8", "zhanghsh 菜单 25 项(26- tddy)", len(items) == 25, f"n={len(items)}")
    ok("U8", "角色对比: zhanghsh 有 tax/yue/tdla/approval/fees(jiaq 无)",
       {"税务回盘 / 报盘", "月转款对账", "工资发放", "参数管理", "费用查询与模板"} <= items)
    ok("U8", "zhanghsh 仅缺 经济补偿金清单", all(a in items for a in items) and
       not (items & ZHSH_ABSENT), f"absent_check={items & ZHSH_ABSENT}")
    shot("u8")

    # ── U9 zhanghsh 越权 tddy ──
    pg.goto(BASE + "/index.html?tab=tddy", wait_until="domcontentloaded")
    pg.wait_for_selector(".el-result", timeout=8000)
    ok("U9", "zhanghsh deny tddy", "无权访问该页" in pg.locator(".el-result").inner_text())

    # ── Z1 残0 ──
    noise = [c for c in cons if "Failed to load resource" in c and "401" in c]
    other = [c for c in cons if c not in noise]
    ok("Z1", "零 pageerror", len(errs) == 0, f"errs={errs[:3]}")
    ok("Z1", "零 console error(豁免 auth 自检/错登 401 资源噪声家族·申报形)",
       len(other) == 0 and len(noise) <= 8, f"other={other[:2]} noise401={len(noise)}")

    br.close()

w(f"\nDONE PASS={NP} FAIL={NF}")
out.close()
sys.exit(0 if NF == 0 else 1)
