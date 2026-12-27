#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_gb.py — 单486 组γ(费用资金链)共用骨架(照抄 ui486_g01.py + 扩 MsgBox/下载/行勾选/日志区)。
只测不修: 零代码改动/零 DDL/零数据清理(写产物留监督方统一清理)。
被 ui486_g07..g15 各册脚本 import: from ui486_gb import *"""
import sys, re, io, os, time, json, traceback
from datetime import date, datetime
from playwright.sync_api import sync_playwright

BASE = "http://172.16.0.70:18080"
RUN = "run1"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
WORK = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"

NP, NF = 0, 0
REC = []
errors = []          # pageerror
console_errs = []    # console type=error 红字
bad_resp = []        # 4xx/5xx
PG = [None]          # 当前页引用(异常清理用)
downloads = []       # 全程下载捕获


def dl_name(d):
    try:
        return d.suggested_filename
    except Exception:
        return "?"


def init_args(default_run):
    global BASE, RUN
    BASE = sys.argv[1] if len(sys.argv) > 1 else BASE
    RUN = sys.argv[2] if len(sys.argv) > 2 else default_run
    print(f"# BASE={BASE} run={RUN} script={os.path.basename(sys.argv[0])} pid={os.getpid()}")


def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    if cond:
        NP += 1
    else:
        NF += 1
    lv = f" [{level}]" if level else ""
    line = f"步{step} {tag} {name}{lv}" + (f" | {extra}" if extra else "")
    print(f"  {line}")
    REC.append(line)
    return cond


def step_try(step, name):
    def deco(fn):
        try:
            fn()
        except Exception as e:
            ok(step, name, False, f"EXC {type(e).__name__}: {str(e)[:200]}", "🚨")
            traceback.print_exc()
            try:
                if PG[0] is not None:
                    cleanup_overlays(PG[0])
            except Exception:
                pass
    return deco


def shot(pg, name):
    try:
        pg.screenshot(path=f"{SHOT}/{RUN}_{name}.png", full_page=False)
    except Exception:
        pass


def fmt_cmsg(m):
    loc = m.location or {}
    return f"{m.type}:{m.text[:220]} @{loc.get('url','')}:{loc.get('lineNumber','')}"


def wire(pg):
    pg.on("pageerror", lambda e: errors.append(str(e)[:300]))
    pg.on("console", lambda m: console_errs.append(fmt_cmsg(m)) if m.type == "error" else None)
    pg.on("response", lambda r: bad_resp.append(f"{r.status} {r.url[:120]}") if r.status >= 400 else None)
    pg.on("download", lambda d: downloads.append(dl_name(d)))


def goto(pg, tab, wait=2800):
    pg.goto(f"{BASE}/?tab={tab}", wait_until="domcontentloaded")
    pg.wait_for_timeout(wait)


def summary_extra():
    if console_errs:
        print("== CONSOLE_ERRORS ==")
        for c in console_errs:
            print("  ", c)
    if errors:
        print("== PAGEERRORS ==")
        for c in errors:
            print("  ", c)
    if bad_resp:
        print("== HTTP_4XX5XX ==")
        for c in bad_resp[:15]:
            print("  ", c)
    print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
    print("== CURYM ==", CURYM)


def exit_code():
    sys.exit(0 if NF == 0 else 1)


# ── 基础取值/填写 ────────────────────────────────────────────
d = date.today()
CURYM = str(d.year) + str(d.month).rjust(2, "0")
CURYM_DISP = CURYM[:4] + "-" + CURYM[4:]
TODAY = d.isoformat()
THISMONTH = CURYM_DISP


def num(v):
    try:
        return str(float(str(v).replace(",", ""))).rstrip("0").rstrip(".") if str(v).strip() else ""
    except Exception:
        return str(v)


def lab_c(pg, code):
    return pg.locator(f'label:has(span[title="{code}"])').first


def lab_input_c(pg, code):
    return lab_c(pg, code).locator("xpath=following::input[1]").first


def lab_vis_c(pg, code):
    return lab_c(pg, code).is_visible()


def opts_vis(pg):
    return pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")


def _nomatch(pg):
    all_t = opts_vis(pg).evaluate_all("els => els.slice(0, 12).map(e => e.textContent.trim())")
    pg.click("body")
    pg.wait_for_timeout(300)
    return ["__NOMATCH__"] + all_t


def pick_c(pg, code, opt_text=None, filter_text=None, snap=False):
    sel = lab_c(pg, code).locator("xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(500)
    texts = opts_vis(pg).evaluate_all("els => els.slice(0, 8).map(e => e.textContent.trim())") if snap else []
    if filter_text is not None:
        sel.locator("input").first.fill(filter_text)
        pg.wait_for_timeout(700)
    if opt_text is not None:
        items = opts_vis(pg).filter(has_text=opt_text)
        if items.count() == 0:
            return _nomatch(pg)
        items.first.click()
    pg.wait_for_timeout(400)
    return texts


def pick_plain(pg, label_text, opt_text=None, filter_text=None, snap=False, scope=None):
    root = scope or pg
    sel = root.locator("label", has_text=label_text).first.locator(
        "xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(500)
    texts = opts_vis(pg).evaluate_all("els => els.slice(0, 8).map(e => e.textContent.trim())") if snap else []
    if filter_text is not None:
        sel.locator("input").first.fill(filter_text)
        pg.wait_for_timeout(700)
    if opt_text is not None:
        items = opts_vis(pg).filter(has_text=opt_text)
        if items.count() == 0:
            return _nomatch(pg)
        items.first.click()
    pg.wait_for_timeout(400)
    return texts


def pick_first(pg, label_text, scope=None):
    """无码 label select: 开下拉点首项(用于可选可不选的框)"""
    root = scope or pg
    sel = root.locator("label", has_text=label_text).first.locator(
        "xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(500)
    items = opts_vis(pg)
    t = items.first.inner_text().strip() if items.count() else ""
    if items.count():
        items.first.click(); pg.wait_for_timeout(400)
    return t


def sel_text(pg, code=None, label_text=None, scope=None):
    root = scope or pg
    if code:
        r = lab_c(pg, code).locator("xpath=following::*[contains(@class,'el-select')][1]").first
    else:
        r = root.locator("label", has_text=label_text).first.locator(
            "xpath=following::*[contains(@class,'el-select')][1]").first
    try:
        return re.sub(r"\s+", " ", r.inner_text()).strip()
    except Exception:
        return "(取值失败)"


def fill_date(pg, code, val):
    inp = lab_input_c(pg, code)
    inp.fill(val); inp.press("Enter"); pg.click("body"); pg.wait_for_timeout(300)
    return inp.input_value()


def fill_date_l(pg, label_text, val, scope=None):
    root = scope or pg
    inp = root.locator("label", has_text=label_text).first.locator("xpath=following::input[1]").first
    inp.fill(val); inp.press("Enter"); pg.click("body"); pg.wait_for_timeout(300)
    return inp.input_value()


def input_by_label(pg, label_text, scope=None):
    root = scope or pg
    return root.locator("label", has_text=label_text).first.locator("xpath=following::input[1]").first


# ── 按钮/确认框/toast/下载 ────────────────────────────────────
def btn(pg, txt, scope=None):
    """可见按钮按去空格全文匹配; 退化为子串 has_text"""
    root = scope or pg
    norm = re.sub(r"\s+", "", txt)
    locs = root.locator("button:visible")
    n = min(locs.count(), 120)
    for i in range(n):
        b = locs.nth(i)
        try:
            if re.sub(r"\s+", "", b.inner_text()) == norm:
                return b
        except Exception:
            continue
    return root.locator("button:visible", has_text=txt).first


def has_btn(pg, txt, scope=None):
    try:
        b = btn(pg, txt, scope)
        return b.count() > 0 and b.is_visible()
    except Exception:
        return False


def toast_after(pg, fn, w=3200):
    """执行 fn 期间收集新出现的 .el-message 文本(旧 toast 不计)"""
    def snap():
        try:
            return pg.locator(".el-message").evaluate_all("els => els.map(e => e.textContent.trim())")
        except Exception:
            return []
    before = set(snap())
    fn()
    seen, end = [], time.time() + w / 1000.0
    while time.time() < end:
        for t in snap():
            if t not in before and t not in seen:
                seen.append(t)
        if seen and pg.locator(".el-message").count() == 0:
            break
        pg.wait_for_timeout(250)
    return seen


def mbox(pg, timeout=2600):
    try:
        pg.wait_for_selector(".el-message-box:visible", timeout=timeout)
        return pg.locator(".el-message-box:visible").first
    except Exception:
        return None


def mbox_text(pg, timeout=2600):
    bx = mbox(pg, timeout)
    if bx is None:
        return ""
    return re.sub(r"\s+", " ", bx.inner_text()).strip()


def mbox_act(pg, word="确定", w=4000):
    """读确认框全文→点 word 按钮→收 toast→返回(全文, toasts)"""
    bx = mbox(pg)
    if bx is None:
        return "", []
    txt = re.sub(r"\s+", " ", bx.inner_text()).strip()
    ts = toast_after(pg, lambda: bx.locator("button", has_text=word).first.click(), w=w)
    pg.wait_for_timeout(500)
    return txt, ts


def mbox_close(pg):
    bx = mbox(pg)
    if bx is not None:
        try:
            bx.locator("button").last.click()
            pg.wait_for_timeout(400)
        except Exception:
            pass


def dl(pg, trigger, w=20000):
    with pg.expect_download(timeout=w) as di:
        trigger()
    return di.value


def tab_click(pg, txt):
    t = pg.locator(".el-tabs__item:visible", has_text=txt).first
    t.click()
    pg.wait_for_timeout(900)
    return t.inner_text()


# ── 网格/日志区 ──────────────────────────────────────────────
def _root(pg, scope=None):
    """缺省作用域=可见签(多页签页隐藏 pane 的表行会被 evaluate_all 误收→点行超时)"""
    if scope is not None:
        return scope
    try:
        p = pg.locator(".el-tab-pane:visible")
        if p.count():
            return p.first
    except Exception:
        pass
    return pg


def rows_txt(pg, scope=None, n=300):
    root = _root(pg, scope)
    try:
        return root.locator(".el-table__row").evaluate_all(
            "els => els.slice(0,%d).map(e => e.innerText.replace(/\\s+/g,' ').trim())" % n)
    except Exception:
        return []


def row_count(pg, scope=None):
    root = _root(pg, scope)
    try:
        return root.locator(".el-table__row").count()
    except Exception:
        return -1


def row_cells(pg, i=0, scope=None):
    root = _root(pg, scope)
    try:
        return root.locator(".el-table__row").nth(i).locator(".cell").evaluate_all(
            "els => els.map(e => e.textContent.trim())")
    except Exception:
        return []


def ths(pg, scope=None):
    root = _root(pg, scope)
    try:
        return root.locator(".el-table__header-wrapper th").evaluate_all(
            "els => els.map(e => e.textContent.trim())")
    except Exception:
        return []


def row_check(pg, i=0, scope=None):
    """勾第 i 行的复选框(el-table selection 列)"""
    root = _root(pg, scope)
    row = root.locator(".el-table__row").nth(i)
    cb = row.locator(".el-checkbox").first
    cb.click()
    pg.wait_for_timeout(350)
    return row


def find_row(pg, keyword, scope=None):
    """返回含 keyword 的行序号(可见签作用域), 没有返回 -1"""
    rt = rows_txt(pg, scope)
    for i, t in enumerate(rt):
        if keyword in t:
            return i
    return -1


def check_row_by(pg, keyword, scope=None):
    i = find_row(pg, keyword, scope)
    if i >= 0:
        row_check(pg, i, scope)
    return i


def logs_text(pg):
    """抓页面内执行日志区(pre.code/log pre 等)文本"""
    try:
        return pg.evaluate("""() => {
            const out = [];
            document.querySelectorAll('pre, .log, [class*="log"]').forEach(e => {
                const t = (e.innerText || '').trim();
                if (t && t.length < 3000) out.push(t);
            });
            return out.join('\\n──\\n').slice(0, 2600);
        }""")
    except Exception:
        return ""


def h4s(pg):
    try:
        return pg.locator("h4").evaluate_all("els => els.map(e => e.textContent.trim())")
    except Exception:
        return []


def body_has(pg, kw):
    try:
        return kw in pg.evaluate("() => document.body.innerText")
    except Exception:
        return False


def wait_not_busy(pg, btxt, limit=45):
    """点完长链按钮后等 is-loading/disabled 结束"""
    for _ in range(limit):
        pg.wait_for_timeout(1000)
        try:
            b = btn(pg, btxt)
            busy = b.evaluate("e => e.classList.contains('is-loading') || e.disabled")
        except Exception:
            busy = False
        if not busy:
            break


def mk_id(seq3):
    """前 17 位=22010219961105+序号3位 → GB11643 校验码自算"""
    s = "22010219961105" + seq3
    w = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2]
    m = "10X98765432"
    c = sum(int(a) * b for a, b in zip(s, w)) % 11
    return s + m[c]


def file_upload(pg, trigger_btn_txt, path, scope=None, sel=None):
    """对指定(或最后一个) input[type=file] set_input_files 后点按钮"""
    if sel:
        pg.locator(sel).last.set_input_files(path)
    else:
        ins = pg.locator("input[type=file]")
        ins.nth(ins.count() - 1).set_input_files(path)
    pg.wait_for_timeout(400)
    ts = toast_after(pg, lambda: btn(pg, trigger_btn_txt, scope).click(), w=6000)
    pg.wait_for_timeout(800)
    return ts


def launch(pw, t=9000):
    """浏览器+页面+全程监听+短默认超时(防单点 30s 拖爆 280s 预算)"""
    b = pw.chromium.launch()
    pg = b.new_page()
    pg.set_default_timeout(t)
    wire(pg)
    PG[0] = pg
    return b, pg


def mouse_park(pg):
    """鼠标挪到左上角: 点击后指针停在键上→wb-dsf-tip 悬停气泡浮在弹窗控件上拦截点击(el-popper subtree intercepts)"""
    try:
        pg.mouse.move(3, 3)
        pg.wait_for_timeout(350)
    except Exception:
        pass


def cleanup_overlays(pg):
    """异常后清残留浮层: MessageBox 点尾钮关→Dialog 头钮关(最多 4 轮)"""
    n = 0
    try:
        for _ in range(4):
            bx = pg.locator(".el-message-box:visible")
            if bx.count():
                bx.first.locator("button").last.click()
                pg.wait_for_timeout(250)
                n += 1
                continue
            hd = pg.locator(".el-dialog:visible .el-dialog__headerbtn")
            if hd.count():
                hd.first.click()
                pg.wait_for_timeout(300)
                n += 1
                continue
            break
    except Exception:
        pass
    return n


def row_click(pg, i=0, scope=None):
    """current-row 高亮选择型网格(fees/finq 等查询工作台无 selection 列)·可见签作用域"""
    root = _root(pg, scope)
    row = root.locator(".el-table__row").nth(i)
    row.click()
    pg.wait_for_timeout(350)
    return row
