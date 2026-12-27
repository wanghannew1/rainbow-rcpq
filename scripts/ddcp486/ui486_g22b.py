#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g22b.py — 单486 组β 指导书22册 复测(首跑 5 FAIL 勘定+步11 写腿事故后续证):
①步7/9 列头计数勘定: 选择列头='' 空→非空数=19/9 才对; 双行头以 inner_text 含换行为准;
②步11 门2 复证(本跑全新页面·先决: 不点任何池行→tc.sbSel=null→门2 必拦);
③步24 单选钮作用域勘定(.el-radio-button 全页含壳层 简洁模式/新版→只认 变更线 组三钮);
④步25 下拉换选(纯页面态·零服务端效果; 点击改用 has_text 定位+Enter 兜底);
⑤变更后状态证: 测试人合同族含新合同 10000012(生效)+旧 10000008(终止)。
事故备注: 首跑 步11 因 步8 行点选已设 tc.sbSel→门未拦→PRC_社保退休停保 实弹于真实合同
10044(申桂芬)——已 DB+Oracle 双端定谳并列入 f9 清理清单(见回执)。"""
import sys, re
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "g22b_70"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g22b.py")
NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP+1, NF) if cond else (NP, NF+1)
    print(f"步{step} {tag} {name} [{level}] | {extra}")
errors, console_errs = [], []
def toast(pg, tmo=3500):
    try:
        pg.wait_for_selector(".el-message", timeout=tmo)
        return pg.locator(".el-message").evaluate_all("els => els.map(e => e.textContent.trim())")
    except Exception: return []
def inp_by_label(pg, label):
    return pg.locator("label", has_text=label).first.locator("xpath=following::input[1]").first
def grid_heads_raw(pg, idx):
    return pg.locator(".el-table").nth(idx).locator("th").evaluate_all("els => els.map(e => e.innerText.trim())")
def grid_texts(pg, idx):
    return pg.locator(".el-table").nth(idx).locator(".el-table__row").evaluate_all("els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_default_timeout(8000)
    pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
    pg.on("console", lambda m: console_errs.append(m.text[:180]) if m.type == "error" else None)
    pg.goto(f"{BASE}/?tab=insure", wait_until="networkidle"); pg.wait_for_timeout(2000)

    # ① 步7/9 列头勘定
    try:
        pg.locator("button", has_text="查询社保待审池").first.click()
        for _ in range(10):
            pg.wait_for_timeout(900)
            try: busy = pg.locator("button:has-text('查询社保待审池')").first.evaluate("e => e.disabled || e.classList.contains('is-loading')")
            except Exception: busy = False
            if not busy: break
        pg.wait_for_timeout(400)
        heads = grid_heads_raw(pg, 1)
        rows = grid_texts(pg, 1)
        nonempty = [h for h in heads if h]
        two_line = [h for h in nonempty if "\n" in h]
        ok(7, f"社保池 19 数据列(+1 空选择列头)=中文名+小字代码双行(双行 {len(two_line)}/19)·行数 {len(rows)}≤50",
           len(nonempty) == 19 and len(two_line) >= 15 and len(rows) <= 50,
           f"nonempty={len(nonempty)} sample={nonempty[:3]!r} rows={len(rows)}", "" if len(nonempty) == 19 else "⚠️")
        pg.locator("button", has_text="查询医保池").first.click()
        for _ in range(10):
            pg.wait_for_timeout(900)
            try: busy = pg.locator("button:has-text('查询医保池')").first.evaluate("e => e.disabled || e.classList.contains('is-loading')")
            except Exception: busy = False
            if not busy: break
        pg.wait_for_timeout(400)
        mheads = grid_heads_raw(pg, 2)
        mrows = grid_texts(pg, 2)
        mnonempty = [h for h in mheads if h]
        ok(9, f"医保池 9 数据列(+1 空选择列头)·aaa604 列在·行数 {len(mrows)}≤50",
           len(mnonempty) == 9 and any("aaa604" in h for h in mnonempty) and len(mrows) <= 50,
           f"nonempty={mnonempty} rows={len(mrows)}", "" if len(mnonempty) == 9 else "⚠️")
    except Exception as e:
        ok(7, "列头勘定", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ② 步11 门2 复证(无任何池行点选)
    try:
        inp_by_label(pg, "aaa204").fill("202701"); pg.click("body"); pg.wait_for_timeout(300)
        pg.locator("button", has_text="社保退休审批").first.click(); pg.wait_for_timeout(1000)
        ts = toast(pg)
        ok(11, "门2 复证(全新页·tc.sbSel=null): 黄 toast 请选择一条审核信息！(全角叹号)",
           any("请选择一条审核信息！" in t for t in ts) and not any("保存成功" in t for t in ts),
           f"toast={ts!r}", "✅" if any("请选择一条审核信息！" in t for t in ts) else "🚨")
    except Exception as e:
        ok(11, "门2 复证", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ③④ 步24/25
    try:
        # 变更线组: 定位 label=变更线 后的 radio-group
        grp = pg.locator("label", has_text="变更线").first.locator("xpath=following::*[contains(@class,'el-radio-group')][1]").first
        radios = grp.locator(".el-radio-button").evaluate_all("els => els.map(e => [e.textContent.trim(), e.className])")
        checked = [t for t, c in radios if "is-active" in c]
        sel = pg.locator("label", has_text="新参保地").first.locator("xpath=following::*[contains(@class,'el-select')][1]").first
        ok(24, "变更线组默认亮 公积金+新参保地默认 229900000000(作用域=变更线组三钮)",
           checked == ["公积金"] and "229900000000" in sel.inner_text(),
           f"radios={radios} checked={checked} 新参保地={sel.inner_text()!r}",
           "" if checked == ["公积金"] else "⚠️")
        sel.click(); pg.wait_for_timeout(500)
        inp = sel.locator("input").first
        inp.fill("长春"); pg.wait_for_timeout(1000)
        it = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="长春")
        opts = it.evaluate_all("els => els.slice(0,8).map(e => e.textContent.trim())")
        fmt_ok = bool(opts) and all(re.match(r"^.+ \d{12}$", o) for o in opts)
        tgt = next((o for o in opts if not o.rstrip().endswith("220100000000")), "")
        picked = ""
        if tgt:
            try:
                it2 = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=tgt)
                it2.first.click(); pg.wait_for_timeout(600)
            except Exception:
                inp.press("Enter"); pg.wait_for_timeout(600)
            picked = sel.inner_text()
        ok(25, f"选项文字=地区名+空格+代码(filter 长春 {len(opts)} 项·fmt={fmt_ok})·换选非原属地={picked!r}(页面态零服务端)",
           bool(opts) and fmt_ok and picked and "220100000000" not in picked,
           f"opts={opts[:5]} picked={picked!r}", "" if (opts and fmt_ok and picked) else "⚠️")
    except Exception as e:
        ok(24, "变更线/新参保地", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "🚨")

    # ⑤ 变更后状态证(只读)
    try:
        inp_by_label(pg, "员工(姓名/身份证/合同号)").fill("220102199611050155")
        pg.locator("button", has_text="搜索合同").first.click(); pg.wait_for_timeout(1500)
        rows = grid_texts(pg, 0)
        new_hit = next((x for x in rows if "10000012" in x), "")
        old_hit = next((x for x in rows if "10000008" in x), "")
        ok(5, f"变更后合同族实拍: 新 10000012 在场({'生效' in new_hit and '在场' or '?'})+旧 10000008 已置 终止({'终止' in old_hit})",
           "10000012" in new_hit and "生效" in new_hit and "终止" in old_hit,
           f"new={new_hit!r} old={old_hit!r}", "⚠️变更后状态(首跑步26 实弹产物)")
        try: pg.screenshot(path=f"{SHOT}/{RUN}_contracts.png")
        except Exception: pass
    except Exception as e:
        ok(5, "变更后状态证", False, f"EXC {type(e).__name__}: {str(e)[:120]}", "⚠️")

    ok(27, "Console 零红字(复测段)", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={console_errs[:4]} pageerror={errors[:2]}", "🚨" if (console_errs or errors) else "✅")
    b.close()
print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
if console_errs:
    print("== CONSOLE_ERRORS ==")
    for c in console_errs: print("  ", c)
sys.exit(0 if NF == 0 else 1)
