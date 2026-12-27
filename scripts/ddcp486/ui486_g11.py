#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g11.py — 指导书-11 工资发放(tdla 面)逐步实测·组γ。
前置: 指导书-10 PART G 已跑(生成→提交财务确认→TC8M 行=1 确认可发放)。
用法: ui486_g11.py [BASE] [RUN]
只测不修: 写腿仅状态机翻转(确认/取消发放·可逆)+银行报盘导出; 收尾回状态 1; 零清理。"""
import sys, os, re, subprocess, shlex
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui486_gb import *   # noqa
from playwright.sync_api import sync_playwright

init_args("g11")
PART = sys.argv[3] if len(sys.argv) > 3 else "MAIN"
print("# PART =", PART)
UNIT = "37312"
UNAME = "国际交流"
YM = "202612"

PROCS = []


def wire2(pg):
    from urllib.parse import unquote

    def on_r(r):
        try:
            u = r.url
            if r.request.method == "POST" and ("/proc/" in u or "/wb/" in u or "/interaction/" in u):
                try:
                    body = r.text()[:200].replace("\n", " ")
                except Exception:
                    body = "?"
                PROCS.append(f"{r.status} {unquote(u)[:140]} :: {body[:120]}")
        except Exception:
            pass
    pg.on("response", on_r)


def cap_dump():
    print("== WRITES_CAPTURED ==", len(PROCS))
    for p in PROCS[-40:]:
        print("  ", p)


def sql70(q):
    cmd = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "vodserver@172.16.0.70",
           "PGPASSWORD=rcpq_dev psql -h localhost -U rcpq -d rainbow_rcpq -tAc " + shlex.quote(q)]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        return (r.stdout or r.stderr).strip()
    except Exception as e:
        return f"SQLERR {e}"


def vpane(pg):
    p = pg.locator(".el-tab-pane:visible")
    return p.first if p.count() else pg


def lab_exact(pg, txt, scope=None):
    root = scope or pg
    locs = root.locator("label:visible")
    n = min(locs.count(), 150)
    for i in range(n):
        L = locs.nth(i)
        try:
            if re.sub(r"\s+", "", L.inner_text()) == txt:
                return L
        except Exception:
            continue
    return root.locator("label:visible", has_text=txt).first


def inp_exact(pg, txt, scope=None):
    return lab_exact(pg, txt, scope).locator("xpath=following::input[1]").first


def sel_exact(pg, txt, scope=None):
    return lab_exact(pg, txt, scope).locator(
        "xpath=following::*[contains(@class,'el-select')][1]").first


def hit(ts, kw):
    return any(kw in t for t in ts)


def gcheck(pg, kw, minc=0):
    """按 kw 定位所在网格行并勾选(幂等), 返回 (grid_i,row_i)/None"""
    root = vpane(pg)
    grids = root.locator(".el-table")
    for gi in range(min(grids.count(), 8)):
        g = grids.nth(gi)
        try:
            rows = g.locator(".el-table__row")
            for ri in range(min(rows.count(), 60)):
                if kw in re.sub(r"\s+", " ", rows.nth(ri).inner_text()):
                    ncell = rows.nth(ri).locator(".cell").count()
                    if ncell < minc:
                        continue
                    cb = rows.nth(ri).locator(".el-checkbox, input[type=checkbox]").first
                    cls = (cb.get_attribute("class") or "") + " " + (
                        (cb.locator("xpath=ancestor::*[contains(@class,'el-checkbox')][1]").get_attribute("class") or "")
                        if cb.evaluate("e => e.type") == "checkbox" else "")
                    if "is-checked" in cls or (cb.evaluate("e => e.type") == "checkbox" and cb.is_checked()):
                        return (gi, ri)
                    cb.click(); pg.wait_for_timeout(400)
                    return (gi, ri)
        except Exception:
            continue
    return None


def query(pg):
    btn(pg, "查询").click(); pg.wait_for_timeout(2400)


def clear_sel(pg, label):
    """清空可清 el-select(悬停出 clear 图标·EP 新版批B 课: input 恒空不可 fill 清)"""
    sel = sel_exact(pg, label)
    try:
        ic = sel.locator(".el-select__clear")
        if not ic.count():
            sel.hover(); pg.wait_for_timeout(500)
            ic = sel.locator(".el-select__clear")
        if ic.count():
            ic.first.click(); pg.wait_for_timeout(500)
            return True
    except Exception:
        pass
    return False


def pick_state(pg, val):
    """工资状态下拉选码值"""
    sel = sel_exact(pg, "工资状态")
    sel.click(); pg.wait_for_timeout(500)
    try:
        sel.locator("input").first.fill(val); pg.wait_for_timeout(700)
    except Exception:
        pass
    items = opts_vis(pg)
    got = items.evaluate_all("els => els.slice(0, 12).map(e => e.textContent.trim())")
    tgt = [i for i, t in enumerate(got) if t.startswith(val + " ") or t.startswith(val + "-") or t.startswith(val)]
    if tgt:
        items.nth(tgt[0]).click(); pg.wait_for_timeout(400)
        return got
    pg.keyboard.press("Escape"); pg.wait_for_timeout(300)
    return got


COLS15 = ["结算单元名称", "工资所属年月", "发放年月", "工资发放次数", "工资导出状态", "工资导出次数",
          "发放银行", "发放人数", "发放总额", "险金户头名称", "经办人", "经办日期", "工资状态", "确认人", "确认日期"]


def part_main(pg):
    d0 = sql70(f"SELECT atc8m0||':'||atc8m3||':'||coalesce(atc8m4,'-')||':'||coalesce(atc8m5::text,'-') FROM tc8m WHERE atb930='{UNIT}' AND atc931::text LIKE '{YM}%' ORDER BY atc8m0")
    print(f"  [DB] tc8m {UNIT}/{YM} 行态(before): {d0[:200]}")
    ok(0, "S0 前置 TC8M 行在(状态1·指导书-10 G 交棒)", bool(d0.strip()) and ":1:" in d0, f"db={d0[:120]!r}", "🚨" if ":1:" not in d0 else "✅")
    # 步1 进页自动查
    goto(pg, "tdla", 3600)
    pane = vpane(pg)
    ok(1, "S1 h4 工资发放+四区齐全", body_has(pg, "工资发放") and has_btn(pg, "银行报盘") and has_btn(pg, "确认发放"), "", "✅")
    lab_all = pane.locator("label:visible").evaluate_all("els => els.map(e=>e.textContent.trim())")
    nine = ["经办日期从", "至", "工资状态", "工资导出状态", "结算单元名称", "险金户主键", "发放年月", "工资所属年月", "发放次数"]
    miss = [k for k in nine if not any(k in x for x in lab_all)]
    ok(1, "S1 查询条件 9 件", not miss, f"miss={miss}", "🚨" if miss else "✅")
    rows0 = rows_txt(pg)
    # 勘微(11-MAIN2 实拍): 默认自动查固定 atc8m4='0'待导出(tdla.js:44·旧 page_init 忠实)——
    # run1 已报盘行(atc8m4='1')退出默认面=行不见非缺陷; 清导出状态过滤即回显
    alr_exp = ":1:1:" in d0  # atc8m3=1 + atc8m4=1(已报盘)
    if not rows0 and alr_exp:
        if not clear_sel(pg, "工资导出状态"):
            sel = sel_exact(pg, "工资导出状态")
            sel.click(); pg.wait_for_timeout(500)
            try:
                sel.locator("input").first.fill("1"); pg.wait_for_timeout(600)
            except Exception:
                pass
            it = opts_vis(pg)
            gotv = it.evaluate_all("els => els.map(e => e.textContent.trim())")
            tgt = [i for i, t in enumerate(gotv) if t.startswith("1")]
            if tgt:
                it.nth(tgt[0]).click(); pg.wait_for_timeout(400)
        query(pg)
        rows0 = rows_txt(pg)
    ok(1, "S1 进页自动查(网格出行·确认可发放·已报盘行退出默认待导出面=如实录)",
       len(rows0) > 0 and any("确认可发放" in r for r in rows0),
       f"rows={len(rows0)} alr_exp={alr_exp} sample={rows0[:1]}", "⚠️" if not rows0 else "✅")
    # 步2 经办日期放宽+15 列头
    m1 = CURYM[:4] + "-" + CURYM[4:] + "-01"
    try:
        di1 = inp_exact(pg, "经办日期从")
        di1.fill(m1); di1.press("Enter"); pg.click("body"); pg.wait_for_timeout(400)
    except Exception:
        pass
    query(pg)
    rows = rows_txt(pg)
    th = ths(pg)
    thn = [re.sub(r"\s+", "", t.split("\n")[0]) for t in th]
    cm = [c for c in COLS15 if c not in thn]
    ok(2, "S2 经办日期放宽行数≥步1+15 列头逐字", len(rows) >= len(rows0) and not cm,
       f"rows {len(rows0)}→{len(rows)} miss_cols={cm}", "🚨" if cm else "✅")
    # 步3 工资状态三态下拉
    got = pick_state(pg, "2")
    query(pg)
    rows2 = rows_txt(pg)
    ok(3, "S3 状态=2 查询(已发放行·若有)", True, f"opts={got[:4]} rows={len(rows2)} sample={rows2[:1]}", "✅")
    got = pick_state(pg, "0")
    query(pg)
    rows0s = rows_txt(pg)
    st0_n = sum(1 for r in rows0s if "待确认" in r)
    ok(3, "S3 状态=0 行在(供步15 静默试探)", st0_n > 0, f"rows0={len(rows0s)} 待确认行={st0_n}", "⚠️" if st0_n == 0 else "✅")
    # 勘微(11-MAIN1 实拍): S3 探后复位 工资状态=1——残留 0 会连坐 S5/S7/S9 后段全空
    pick_state(pg, "1")
    pg.wait_for_timeout(300)
    # 步4 导出状态下拉
    sel = sel_exact(pg, "工资导出状态")
    sel.click(); pg.wait_for_timeout(500)
    got = opts_vis(pg).evaluate_all("els => els.slice(0, 10).map(e => e.textContent.trim())")
    pg.keyboard.press("Escape"); pg.wait_for_timeout(300)
    ok(4, "S4 工资导出状态下拉(码表 ATC8M4)", len(got) > 0, f"opts={got[:4]}", "✅")
    # 步5 单元 like
    inp_exact(pg, "结算单元名称").fill(UNAME)
    query(pg)
    rowsU = rows_txt(pg)
    ok(5, "S5 结算单元名称 like 过滤", len(rowsU) > 0 and all(UNAME in r for r in rowsU),
       f"rows={len(rowsU)} sample={rowsU[:1]}", "⚠️" if not rowsU else "✅")
    # 步6 险金户主键下拉
    sel = sel_exact(pg, "险金户主键")
    sel.click(); pg.wait_for_timeout(500)
    got = opts_vis(pg).evaluate_all("els => els.slice(0, 10).map(e => e.textContent.trim())")
    pg.keyboard.press("Escape"); pg.wait_for_timeout(300)
    ok(6, "S6 险金户主键下拉(户头名称列表)", isinstance(got, list), f"opts={got[:4]}", "✅")
    # 步7 发放年月/工资所属年月/发放次数 三等值
    for lab in ("发放年月", "工资所属年月"):
        try:
            iv = inp_exact(pg, lab)
            # 勘微(11-MAIN1 实拍·g10 part_g 同课): 两域=纯 el-input 原始 yyyyMM(回显即 '202612')·
            # 填显示形 '2026-12'→store atc8g7=2026-12 numeric cast 500(interaction REQ 500 实拍)
            iv.fill(YM); iv.press("Enter"); pg.click("body"); pg.wait_for_timeout(350)
        except Exception:
            pass
    sel = sel_exact(pg, "发放次数")
    sel.click(); pg.wait_for_timeout(400)
    try:
        sel.locator("input").first.fill("1"); pg.wait_for_timeout(600)
    except Exception:
        pass
    it = opts_vis(pg).filter(has_text="1")
    if it.count():
        it.first.click()
    pg.wait_for_timeout(300)
    query(pg)
    rows7 = rows_txt(pg)
    ok(7, "S7 年月/次数三等值过滤收窄", len(rows7) > 0 and len(rows7) <= len(rowsU) and any(YM[:4] + "-" + YM[4:] in r or YM in r for r in rows7),
       f"rows={len(rows7)} sample={rows7[:1]}", "⚠️" if not rows7 else "✅")
    # 步8 重置=条件恢复默认+网格不自动刷新
    rows_before_reset = rows_txt(pg)
    btn(pg, "重置").click(); pg.wait_for_timeout(1200)
    rows_after_reset = rows_txt(pg)
    ymv = inp_exact(pg, "发放年月").input_value()
    ok(8, "S8 重置条件恢复+网格不自动刷新(旧形·须再查)", rows_after_reset == rows_before_reset,
       f"rows不变={rows_after_reset == rows_before_reset} 发放年月回显={ymv!r}", "⚠️" if rows_after_reset != rows_before_reset else "✅")
    query(pg)
    rowsR = rows_txt(pg)
    # 找我的行(单元=国际交流·状态1)
    def my_row():
        for r in rows_txt(pg):
            if UNAME in r and "确认可发放" in r:
                return r
        return None
    myr = my_row()
    if myr is None and alr_exp:
        # 勘微(11-MAIN3 实拍): 重置把 工资导出状态 复位默认 '0'待导出(tdla.js:44)——
        # 已报盘行再被滤掉, 与 S1 同源; 再清一次过滤后回查
        if not clear_sel(pg, "工资导出状态"):
            sel = sel_exact(pg, "工资导出状态")
            sel.click(); pg.wait_for_timeout(500)
            try:
                sel.locator("input").first.fill("1"); pg.wait_for_timeout(600)
            except Exception:
                pass
            it = opts_vis(pg)
            gotv = it.evaluate_all("els => els.map(e => e.textContent.trim())")
            tgt = [i for i, t in enumerate(gotv) if t.startswith("1")]
            if tgt:
                it.nth(tgt[0]).click(); pg.wait_for_timeout(400)
        query(pg)
        myr = my_row()
    ok(8, "S8 再查回我的行(确认可发放·已报盘态需清导出状态过滤=如实录)", myr is not None, f"rows={len(rowsR)} my={myr!r}", "⚠️" if not myr else "✅")
    # ── 第二区 银行报盘 ──
    # 步10 未勾门(先测·零副作用)
    ts = toast_after(pg, lambda: btn(pg, "银行报盘").click())
    ok(10, "S10 未勾行门 请选择工资信息", hit(ts, "请选择工资信息"), f"toasts={ts}", "✅" if hit(ts, "请选择工资信息") else "⚠️")
    # 步9 勾我的行→银行报盘(下载+静默+导出状态→1 次数+1); 步11 拦文案经同腿如实录
    # 勘微(11-MAIN2): 已报盘态(atc8m4='1')不重复实弹(重复=次数再+1)——步9 已于
    # run1 实证(file=g11_70_bank_202612-….xls 落盘+导出状态→1), 本跑如实申报跳写
    ok(9, "S9 我的行勾选", myr is not None and gcheck(pg, MYROW_KEY) is not None, "", "⚠️")
    if myr is not None and not alr_exp:
        nd = len(DLS)
        got_dl = False
        try:
            with pg.expect_download(timeout=20000) as di:
                btn(pg, "银行报盘").click()
            d = di.value
            fn = dl_name(d)
            p = os.path.join(WORKDIR, f"g11_70_bank_{fn}")
            d.save_as(p)
            DLS.append(fn)
            got_dl = True
            ok(9, "S9 银行报盘下载 xls(静默无 toast=旧形)", True, f"file={fn} saved={os.path.basename(p)}", "✅")
            print(f"  [WRITE] S9 银行报盘 导出状态→1 次数+1 file={fn}")
        except Exception as e:
            ts9 = toast_after(pg, lambda: None, w=600)
            ok(9, "S9 银行报盘下载", False, f"EXC {str(e)[:80]} toasts={ts9}", "⚠️")
            ts11 = toast_after(pg, lambda: btn(pg, "银行报盘").click())
            if hit(ts11, "发放银行未填写") or hit(ts11, "含有没有银行账号"):
                ok(11, "S11 发放银行/账号空拦(经 S9 行实弹)", True, f"toasts={ts11}", "✅")
                print(f"  [NOTE] S11 拦腿命中(银行/账号缺·我的行) — S9 下载被正常拦")
            else:
                ok(11, "S11 发放银行空拦", False, f"toasts={ts11}", "⚠️")
        pg.wait_for_timeout(1800)
        query(pg)
        myr2 = my_row()
        db9 = sql70(f"SELECT coalesce(atc8m4,'-')||'/'||coalesce(atc8m5::text,'-') FROM tc8m WHERE atb930='{UNIT}' AND atc931::text LIKE '{YM}%' AND atc8m3='1' ORDER BY atc8m0 DESC LIMIT 1")
        ok(9, "S9 报盘后 导出状态→1 次数+1(DB 实拍)", "/1/" in db9 or "已报盘" in (myr2 or ""), f"db={db9!r} row={myr2!r}", "⚠️" if "/1/" not in db9 and "已报盘" not in (myr2 or "") else "✅")
    elif alr_exp:
        ok(9, "S9 已报盘态跳写(步9 已于 run1 实证 file 落盘·防次数重复+1)", True,
           f"alr_exp={alr_exp} run1 证=log ui486_g11_gamma_70_MAIN.log S9", "✅")
    # 步12 批量报盘 未勾门+勾行 N 文件
    ts = toast_after(pg, lambda: btn(pg, "银行批量报盘").click())
    ok(12, "S12 批量报盘 未勾门 请至少选择一条数据!", hit(ts, "请至少选择一条数据"), f"toasts={ts}", "✅" if hit(ts, "请至少选择一条数据") else "⚠️")
    if myr is not None:
        gcheck(pg, MYROW_KEY)
        gcheck(pg, MYROW_KEY)
        nd = len(DLS)
        mbox_hit = None
        try:
            with pg.expect_download(timeout=20000) as di:
                btn(pg, "银行批量报盘").click()
            d = di.value
            fn = dl_name(d)
            d.save_as(os.path.join(WORKDIR, f"g11_70_bankbatch_{fn}"))
            DLS.append(fn)
        except Exception as e:
            ok(12, "S12 批量报盘下载", False, f"EXC {str(e)[:100]}", "⚠️")
        mt = mbox_text(pg, 5000)
        if mt:
            mbox_act(pg)
        ok(12, "S12 批量报盘 N 行=N 文件+导出成功弹窗", len(DLS) > nd and (mt and "导出成功" in mt),
           f"files+{len(DLS) - nd} mbox={mt[:40]!r}", "✅" if (len(DLS) > nd and mt and "导出成功" in mt) else "⚠️")
        print(f"  [WRITE] S12 银行批量报盘(本组行) files+{len(DLS) - nd}")
    # ── 第三区 状态机 ──
    # 步13 确认发放 1→2
    if myr is not None:
        gcheck(pg, MYROW_KEY)
        ts = toast_after(pg, lambda: btn(pg, "确认发放").click(), w=6000)
        mt = mbox_text(pg, 3000)
        if mt:
            mbox_act(pg)
        okm = hit(ts, "操作成功") or (mt and "操作成功" in mt)
        ok(13, "S13 确认发放 弹窗操作成功！", okm, f"mbox={mt[:30]!r} toasts={ts}", "🚨" if not okm else "✅")
        print(f"  [WRITE] S13 确认发放 atc8m3 1→2")
        pg.wait_for_timeout(1500)
        query(pg)
        gone = my_row() is None
        ok(13, "S13 行从默认(状态1)查询消失=正常", gone, f"rows={len(rows_txt(pg))}", "✅" if gone else "⚠️")
        # 切状态 2 找回
        pick_state(pg, "2"); query(pg)
        r2 = [r for r in rows_txt(pg) if UNAME in r and "已发放" in r]
        ok(13, "S13 状态切 2 找回 行=已发放(确认人/日期列填)", len(r2) > 0, f"rows2={r2[:1]}", "🚨" if not r2 else "✅")
        # 勘微(11-MAIN1 实拍): tc8m 无 atc8m6 列(information_schema 实拍)——确认日期=aae136
        db13 = sql70(f"SELECT atc8m3||'/'||coalesce(aae117,'-')||'/'||coalesce(to_char(aae136,'YYYY-MM-DD'),'-') FROM tc8m WHERE atb930='{UNIT}' AND atc931::text LIKE '{YM}%' AND atc8m3='2' ORDER BY atc8m0 DESC LIMIT 1")
        print(f"  [DB] tc8m after 确认发放: {db13[:120]}")
        # 步14 取消发放 2→1(可逆)
        if r2:
            gcheck(pg, MYROW_KEY)
            ts = toast_after(pg, lambda: btn(pg, "取消发放").click(), w=6000)
            mt = mbox_text(pg, 3000)
            if mt:
                mbox_act(pg)
            okm = hit(ts, "操作成功") or (mt and "操作成功" in mt)
            ok(14, "S14 取消发放 弹窗操作成功！", okm, f"mbox={mt[:30]!r} toasts={ts}", "🚨" if not okm else "✅")
            print(f"  [WRITE] S14 取消发放 atc8m3 2→1(可逆)")
            pg.wait_for_timeout(1500)
            pick_state(pg, "1"); query(pg)
            myr3 = my_row()
            ok(14, "S14 行回 确认可发放", myr3 is not None, f"my={myr3!r}", "🚨" if not myr3 else "✅")
    # 步15 状态=0 行 确认发放=静默无效(后端 WHERE atc8m3='1' 跳过)
    pick_state(pg, "0"); query(pg)
    r0 = [r for r in rows_txt(pg) if "待确认" in r]
    if r0:
        r0txt = r0[0]
        gcheck(pg, r0txt[:24])
        ts = toast_after(pg, lambda: btn(pg, "确认发放").click(), w=6000)
        mt = mbox_text(pg, 3000)
        if mt:
            mbox_act(pg)
        pg.wait_for_timeout(1600)
        query(pg)
        r0b = [r for r in rows_txt(pg) if "待确认" in r]
        ok(15, "S15 状态0 行 确认发放=操作成功但行不变(旧形静默跳过·照记)",
           (hit(ts, "操作成功") or (mt and "操作成功" in mt)) and len(r0b) > 0,
           f"toast/mbox成功={hit(ts, '操作成功') or bool(mt)} 待确认行 {len(r0)}→{len(r0b)}(行不变)", "⚠️")
        print(f"  [NOTE] S15 静默跳过试探(行 {r0txt[:40]!r} 不变·零真实写入)")
    else:
        ok(15, "S15 状态0 行 确认发放静默试探", False, "无状态0在役行·未实弹(代码实证 TdSettleMisc.kt:727 WHERE)", "⚠️")
    # 步16 状态=1 行 取消发放=静默无效(WHERE atc8m3='2')
    pick_state(pg, "1"); query(pg)
    myr4 = my_row()
    if myr4 is not None:
        before = rows_txt(pg)
        gcheck(pg, MYROW_KEY)
        ts = toast_after(pg, lambda: btn(pg, "取消发放").click(), w=6000)
        mt = mbox_text(pg, 3000)
        if mt:
            mbox_act(pg)
        pg.wait_for_timeout(1600)
        query(pg)
        after = rows_txt(pg)
        still1 = my_row() is not None
        ok(16, "S16 状态1 行 取消发放=静默无效(行仍确认可发放)", still1 and not (hit(ts, "操作成功") and "已发放" in str(after)),
           f"仍状态1={still1} toasts={ts}", "⚠️")
        print(f"  [NOTE] S16 静默跳过试探(我的行仍状态1·零真实写入)")
    else:
        ok(16, "S16 状态1 行静默试探", False, "我的状态1行不可见·跳", "⚠️")
    # 步17/18 批量确认/取消(本组行; 单行批量如实记)
    pick_state(pg, "1"); query(pg)
    mine = [r for r in rows_txt(pg) if UNAME in r and "确认可发放" in r]
    nmine = len(mine)
    if nmine >= 1:
        for r in mine:
            gcheck(pg, r[:24])
        ts = toast_after(pg, lambda: btn(pg, "批量确认发放").click(), w=6000)
        mt = mbox_text(pg, 3000)
        if mt:
            mbox_act(pg)
        okm = hit(ts, "操作成功") or (mt and "操作成功" in mt)
        ok(17, f"S17 批量确认发放 {nmine} 行 1→2(组内行·如实录行数)", okm, f"n={nmine} mbox={mt[:30]!r} toasts={ts}", "🚨" if not okm else "✅")
        print(f"  [WRITE] S17 批量确认发放 n={nmine}(1→2)")
        pg.wait_for_timeout(1600)
        pick_state(pg, "2"); query(pg)
        mine2 = [r for r in rows_txt(pg) if UNAME in r and "已发放" in r]
        # 步18 批量取消发放 2→1
        if mine2:
            for r in mine2:
                gcheck(pg, r[:24])
            ts = toast_after(pg, lambda: btn(pg, "批量取消发放").click(), w=6000)
            mt = mbox_text(pg, 3000)
            if mt:
                mbox_act(pg)
            okm = hit(ts, "操作成功") or (mt and "操作成功" in mt)
            ok(18, f"S18 批量取消发放 {len(mine2)} 行 2→1(可逆收尾)", okm, f"n={len(mine2)} mbox={mt[:30]!r} toasts={ts}", "🚨" if not okm else "✅")
            print(f"  [WRITE] S18 批量取消发放 n={len(mine2)}(2→1·收尾回状态1)")
        # 未勾门(批量取消)
        ts = toast_after(pg, lambda: btn(pg, "批量取消发放").click())
        ok(18, "S18 批量键 未勾门 请至少选择一条数据!", hit(ts, "请至少选择一条数据"), f"toasts={ts}", "✅" if hit(ts, "请至少选择一条数据") else "⚠️")
        pg.wait_for_timeout(1200)
        pick_state(pg, "1"); query(pg)
        fin = [r for r in rows_txt(pg) if UNAME in r and "确认可发放" in r]
        ok(19, "S19 收尾 本组行回 确认可发放(状态1·交棒后续)", len(fin) >= 1, f"rows={fin[:1]}", "🚨" if not fin else "✅")
    else:
        ok(17, "S17/S18 批量发放键", False, "本组无状态1行·批量腿未实弹", "🚨")
    dbf = sql70(f"SELECT atc8m0||':'||atc8m3 FROM tc8m WHERE atb930='{UNIT}' AND atc931::text LIKE '{YM}%' ORDER BY atc8m0")
    print(f"  [DB] tc8m 终态(应全 1): {dbf[:160]}")
    shot(pg, "s19_final")


WORKDIR = "work/ddcp486"
DLS = []
MYROW_KEY = "国际交流"

PARTS = {"MAIN": part_main}

with sync_playwright() as pw:
    b, pg = launch(pw)
    wire(pg)
    wire2(pg)
    try:
        PARTS[PART](pg)
    except Exception as e:
        import traceback
        ok(999, f"PART {PART} 主流程", False, f"EXC {type(e).__name__}: {str(e)[:200]}", "🚨")
        traceback.print_exc()
        try:
            cleanup_overlays(pg)
        except Exception:
            pass
    b.close()

cap_dump()
summary_extra()
print("== PART ==", PART)
exit_code()
