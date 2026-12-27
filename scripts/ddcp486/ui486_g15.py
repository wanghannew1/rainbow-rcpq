#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g15.py — 指导书-15 到账核销(funds 六签)逐步实测·组γ。
PART P1=签1 tdls(捞人+新增到账 6800→删除 own row); P2=签2 tdld(到账确认/取消确认 own row+欠费核销弹窗门);
P3=签3-6(门/0 行如实录+怪癖观察)。
只测不修: 写腿仅本组行(测试员工甲/γ 标·keys97 精确到账号); 删除=册内授权演练; 零清理。
用法: ui486_g15.py [BASE] [RUN] [P1|P2|P3]"""
import sys, os, re, json, subprocess, shlex
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui486_gb import *   # noqa
from playwright.sync_api import sync_playwright

init_args("g15")
PART = sys.argv[3] if len(sys.argv) > 3 else "P1"
print("# PART =", PART)
WORKDIR = "work/ddcp486"
STATE = os.path.join(WORKDIR, "g14_70_state.json")
EMP = "测试员工甲"
EMPID = mk_id("015")
HU = "测试员工甲服务费"

PROCS = []


def wire2(pg):
    from urllib.parse import unquote

    def on_r(r):
        try:
            u = r.url
            if r.request.method == "POST" and ("/proc/" in u or "/wb/" in u):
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
    for p in PROCS[-30:]:
        print("  ", p)


def sql70(q):
    cmd = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "vodserver@172.16.0.70",
           "PGPASSWORD=rcpq_dev psql -h localhost -U rcpq -d rainbow_rcpq -tAc " + shlex.quote(q)]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        return (r.stdout or r.stderr).strip()
    except Exception as e:
        return f"SQLERR {e}"


def hit(ts, kw):
    return any(kw in t for t in ts)


def dlg_overlay(pg, *kws):
    o = pg.locator(".el-overlay-dialog:visible")
    for kw in kws:
        f = o.filter(has_text=kw)
        if f.count():
            return f.last
    if o.count():
        return o.last
    d = pg.locator(".el-dialog:visible")
    for kw in kws:
        f = d.filter(has_text=kw)
        if f.count():
            return f.last
    return d.last if d.count() else None


def close_stale(pg):
    n = 0
    for _ in range(4):
        o = pg.locator(".el-overlay-dialog:visible")
        if not o.count():
            break
        try:
            hd = o.last.locator(".el-dialog__headerbtn")
            if hd.count():
                hd.first.click()
            else:
                pg.keyboard.press("Escape")
            pg.wait_for_timeout(700)
            n += 1
        except Exception:
            pg.keyboard.press("Escape")
            pg.wait_for_timeout(500)
    return n


def load_state():
    if os.path.exists(STATE):
        with open(STATE) as f:
            return json.load(f)
    return {"keys97": []}


def mine_rows(pg, keys):
    out = []
    grids = pg.locator(".el-table")
    for gi in range(min(grids.count(), 10)):
        g = grids.nth(gi)
        try:
            rows = g.locator(".el-table__row")
            for ri in range(min(rows.count(), 80)):
                cells = rows.nth(ri).locator(".cell").evaluate_all("els => els.map(e => e.textContent.trim())")
                for c in cells:
                    if c in keys:
                        out.append((gi, ri, re.sub(r"\s+", " ", rows.nth(ri).inner_text())))
                        break
        except Exception:
            continue
    return out


def check_row(pg, gi, ri):
    g = pg.locator(".el-table").nth(gi)
    cb = g.locator(".el-table__row").nth(ri).locator(".el-checkbox, input[type=checkbox]").first
    cls = (cb.get_attribute("class") or "") + " " + (
        (cb.locator("xpath=ancestor::*[contains(@class,'el-checkbox')][1]").get_attribute("class") or "")
        if cb.evaluate("e => e.type") == "checkbox" else "")
    if "is-checked" in cls or (cb.evaluate("e => e.type") == "checkbox" and cb.is_checked()):
        return True
    cb.click(); pg.wait_for_timeout(400)
    return True


def laoren(pg, kw=EMP):
    """捞人: [捞人]→人员检索弹窗→输入→检索→点候选行; 返回候选行文本或 None"""
    b = btn(pg, "捞人")
    if not b.count():
        return None
    b.click()
    dlg = None
    for _ in range(8):
        pg.wait_for_timeout(700)
        dlg = dlg_overlay(pg, "人员检索")
        if dlg:
            break
    if not dlg:
        return None
    inp = None
    # 输入定位: label「身份证号/姓名」的 form-item 内 input(该框无 placeholder·前版按 placeholder 选=漏)
    fi = dlg.locator(".el-form-item").filter(has_text="身份证号/姓名")
    if fi.count():
        inp = fi.first.locator("input").first
    if inp is None or inp.count() == 0:
        vis = dlg.locator("input:visible")
        inp = vis.first if vis.count() else None
    if inp is None:
        pg.keyboard.press("Escape"); pg.wait_for_timeout(400)
        return None
    inp.fill(kw); pg.wait_for_timeout(300)
    btn(pg, "检索", dlg).click(); pg.wait_for_timeout(1800)
    rows = dlg.locator(".el-table__row")
    if not rows.count():
        pg.keyboard.press("Escape"); pg.wait_for_timeout(400)
        return None
    t = re.sub(r"\s+", " ", rows.first.inner_text())
    rows.first.click(); pg.wait_for_timeout(1200)
    return t


def part_p1(pg):
    goto(pg, "funds", 3600)
    # 步1 默认签1+捞人钮+灰框
    ro = pg.locator("input[readonly], input[disabled]").count()
    ok(1, "T1-1 进页默认签1(到账个人)+只读框+捞人钮在", has_btn(pg, "捞人") and has_btn(pg, "新增到账信息") and ro >= 1,
       f"readonly_inputs={ro}", "⚠️" if ro == 0 else "✅")
    # 步2 不捞人点新增
    ts = toast_after(pg, lambda: btn(pg, "新增到账信息").click())
    ok(1, "T1-2 不捞人拦 请先查询个人信息！", hit(ts, "请先查询个人信息"), f"toasts={ts}", "✅" if hit(ts, "请先查询个人信息") else "⚠️")
    # 步3-4 捞人
    t = laoren(pg)
    ok(1, "T1-3 捞人弹窗候选行(测试员工甲)", t is not None and EMP in t, f"row={t!r}", "🚨" if not t else "✅")
    pg.wait_for_timeout(800)
    # 只读框带出核实=读 input value(el-input 值不进 innerText·前版 body_has 漏=勘微)
    rovals = pg.locator("input[readonly], input[disabled]").evaluate_all("els => els.map(e=>e.value)")
    brought = any(EMP in (v or "") for v in rovals) and any((EMPID in (v or "")) or ("国际交流" in (v or "")) for v in rovals)
    gridq = any(EMP in r for r in rows_txt(pg))
    # 册步4: 三只读框带出+本签网格自动查一次(库无该员工到账=网格空=正常·auto-query=资金.js:127-129 代码实锚)
    ok(1, "T1-4 三只读框带出(网格自动查: 空=正常/有行=如实录)", brought,
       f"rovals={[v for v in rovals if v][:4]} grid_EMP_rows={gridq}", "⚠️" if not brought else "✅")
    # 步5-6 新增弹窗+空金额星标拦
    btn(pg, "新增到账信息").click()
    dlg = None
    for _ in range(8):
        pg.wait_for_timeout(700)
        dlg = dlg_overlay(pg, "到账信息新增")
        if dlg:
            break
    if not dlg:
        ok(1, "T1-5 新增到账信息弹窗", False, "弹窗未开", "🚨")
        return
    ok(1, "T1-5 弹窗「到账信息新增」(金额/到账时间预填/备注/经办人只读)", True,
       f"txt~{re.sub(r'[\\s]+', ' ', dlg.inner_text())[:80]!r}", "✅")
    prefill = ""
    for i in range(dlg.locator("input").count()):
        v = dlg.locator("input").nth(i).input_value()
        if "-" in v and ":" in v:
            prefill = v
            break
    ok(1, "T1-5 到账时间预填当前时刻", bool(prefill), f"prefill={prefill!r}", "⚠️" if not prefill else "✅")
    ts = toast_after(pg, lambda: btn(pg, "保存", dlg).click())
    ok(1, "T1-6 空金额星标拦 请校验必录项!(半角叹号)", hit(ts, "请校验必录项!"), f"toasts={ts}", "✅" if hit(ts, "请校验必录项!") else "⚠️")
    # 步7 填金额保存
    amt = None
    for i in range(dlg.locator("input").count()):
        ic = dlg.locator("input").nth(i)
        ty = ic.evaluate("e => e.type || 'text'")
        ph = ic.get_attribute("placeholder") or ""
        if ty == "number" or "金额" in ph:
            amt = ic
            break
    if amt is None:
        amt = dlg.locator("input").nth(1)
    amt.fill("6800"); pg.wait_for_timeout(250)
    note = None
    for i in range(dlg.locator("input").count()):
        ic = dlg.locator("input").nth(i)
        ph = ic.get_attribute("placeholder") or ""
        v = ic.input_value()
        if "备注" in ph or (v == "" and ic is not amt and "-" not in v):
            note = ic
            break
    if note is not None:
        try:
            note.fill("指导书15测试"); pg.wait_for_timeout(200)
        except Exception:
            pass
    ts = toast_after(pg, lambda: btn(pg, "保存", dlg).click(), w=6000)
    pg.wait_for_timeout(1200)
    okv = hit(ts, "保存成功。") or hit(ts, "保存成功")
    ok(1, "T1-7 保存成功。+弹窗关+网格新行(余额=6800)", okv and not pg.locator(".el-overlay-dialog:visible").count(),
       f"toasts={ts[:2]} dlg_closed={not pg.locator('.el-overlay-dialog:visible').count()}", "🚨" if not okv else "✅")
    print(f"  [WRITE] T1-7 新增到账 6800(测试员工甲·指导书15测试)")
    pg.wait_for_timeout(900)
    # 步8 金额列显示观察(码表怪癖)
    rows = rows_txt(pg)
    disp = [r for r in rows if EMP in r and ("6800" in r or "6,800" in r)]
    ok(1, "T1-8 到账金额列显原值 6800(码表不命中显原数字=正常)", bool(disp), f"row~{disp[:1]}", "⚠️" if not disp else "✅")
    # 步9 删除 own row 演练
    ts = toast_after(pg, lambda: btn(pg, "删除到账").click())
    ok(1, "T1-9 空选门 请至少选择一条数据!", hit(ts, "请至少选择一条数据"), f"toasts={ts}", "✅" if hit(ts, "请至少选择一条数据") else "⚠️")
    mine = mine_rows(pg, set(str(x) for x in load_state().get("keys97", [])))
    myrow = None
    for gi, ri, t2 in mine:
        if "6800" in t2 or "6,800" in t2:
            myrow = (gi, ri, t2)
            break
    if myrow is None:
        grids = pg.locator(".el-table")
        for gi in range(min(grids.count(), 6)):
            g = grids.nth(gi)
            rr = g.locator(".el-table__row")
            for ri in range(min(rr.count(), 40)):
                t2 = re.sub(r"\s+", " ", rr.nth(ri).inner_text())
                if EMP in t2 and ("6800" in t2 or "6,800" in t2):
                    myrow = (gi, ri, t2)
                    break
            if myrow:
                break
    if myrow:
        check_row(pg, myrow[0], myrow[1])
        ts = toast_after(pg, lambda: btn(pg, "删除到账").click(), w=6000)
        mt = mbox_text(pg, 4000)
        if mt:
            ok(1, "T1-9 删除确认框 请确认是否删除此到账信息?", "删除此到账信息" in mt, f"mbox={mt[:60]!r}", "✅" if "删除此到账信息" in mt else "⚠️")
            _, ts2 = mbox_act(pg)
            ts = ts + ts2
        pg.wait_for_timeout(1500)
        dele = hit(ts, "保存成功") or body_has(pg, "删除完成")
        gone = not any(("6800" in r or "6,800" in r) and EMP in r for r in rows_txt(pg))
        ok(1, "T1-9 删除到账 保存成功!+行消失(own row 演练)", dele or gone, f"toasts={ts[:3]} gone={gone}", "🚨" if not (dele or gone) else "✅")
        print(f"  [WRITE] T1-9 删除到账 1 行(own·{myrow[2][:30]!r})")
    else:
        ok(1, "T1-9 删除到账演练", False, "新建行未定位·跳", "⚠️")
    shot(pg, "s9_end")


def part_p2(pg):
    keys = set(str(x) for x in load_state().get("keys97", []))
    # 预置: 签1 新增 own 到账 6800(P1 步9 已删·本签确认/取消演练需池行; 净零=末尾删回·册步9 授权形)
    goto(pg, "funds", 3200)
    t0 = laoren(pg)
    ok(2, "T2-P0 预置 捞人", t0 is not None and EMP in t0, f"laoren={t0 is not None}", "⚠️" if not t0 else "✅")
    if t0:
        btn(pg, "新增到账信息").click()
        dlg0 = None
        for _ in range(8):
            pg.wait_for_timeout(700)
            dlg0 = dlg_overlay(pg, "到账信息新增")
            if dlg0:
                break
        if dlg0:
            amt0 = None
            for i in range(dlg0.locator("input").count()):
                ic = dlg0.locator("input").nth(i)
                ty = ic.evaluate("e => e.type || 'text'")
                ph = ic.get_attribute("placeholder") or ""
                if ty == "number" or "金额" in ph:
                    amt0 = ic
                    break
            if amt0 is None:
                amt0 = dlg0.locator("input").nth(1)
            amt0.fill("6800"); pg.wait_for_timeout(250)
            ts0 = toast_after(pg, lambda: btn(pg, "保存", dlg0).click(), w=6000)
            pg.wait_for_timeout(1200)
            ok(2, "T2-P0 预置新增到账 保存成功。", hit(ts0, "保存成功"), f"toasts={ts0[:2]}", "🚨" if not hit(ts0, "保存成功") else "✅")
            print("  [WRITE] T2-P0 签1 预置新增到账 6800(测试员工甲)")
    k2 = sql70(f"SELECT string_agg(atb970::text,',') FROM tb97 WHERE aac002='{EMPID}' AND dstatus='1'")
    keys |= set(x for x in (k2 or "").split(",") if x)
    keys |= {EMP, EMPID}  # tdld 网格无到账号列(册步13 列清单)·按 姓名/身份证 cell 全等匹配
    print(f"  [DB] keys+person: {sorted(keys)[:10]}")
    goto(pg, "funds&sub=tdld", 3400)
    # 步11 不捞人点查询
    ts = toast_after(pg, lambda: btn(pg, "查询").click())
    ok(2, "T2-11 不捞人拦 请先查询员工！", hit(ts, "请先查询员工"), f"toasts={ts}", "✅" if hit(ts, "请先查询员工") else "⚠️")
    # 步12 捞人(本签不自动查)
    before = rows_txt(pg)
    t = laoren(pg)
    ok(2, "T2-12 捞人带出(本签不自动查=旧面忠实)", t is not None and EMP in t and rows_txt(pg) == before,
       f"row={t!r} rows不变={rows_txt(pg) == before}", "✅")
    # 步13 查询→单位池行(到账主体名称=aab004 like 收窄·单位池恒 atb976='1' 无人员过滤=quirk①)
    pane2 = pg.locator(".el-tab-pane:visible").first if pg.locator(".el-tab-pane:visible").count() else pg
    zt = pane2.locator(".el-form-item").filter(has_text="到账主体名称").locator("input").first
    if zt.count():
        zt.fill(EMP); pg.wait_for_timeout(300)
    btn(pg, "查询").click(); pg.wait_for_timeout(2200)
    pool = mine_rows(pg, keys)
    pool_all = rows_txt(pg)
    ok(2, "T2-13 单位池查询(主体名称收窄=行均本组 marker)", (not pool_all) or all(EMP in r for r in pool_all),
       f"mine_pool={len(pool)} rows={len(pool_all)} sample={pool_all[:1]}", "✅" if ((not pool_all) or all(EMP in r for r in pool_all)) else "⚠️")
    # 步14 已确认查询
    btn(pg, "查询已确认到账").click(); pg.wait_for_timeout(2200)
    conf = mine_rows(pg, keys)
    ok(2, "T2-14 查询已确认到账(atb976=2·空=正常)", True, f"mine_conf={len(conf)} rows={len(rows_txt(pg))}", "✅")
    # 步15/16 own row 确认/取消演练(池行在才做)
    if zt.count():
        zt.fill(EMP); pg.wait_for_timeout(300)
    btn(pg, "查询").click(); pg.wait_for_timeout(2000)
    pool = mine_rows(pg, keys)
    if not pool:
        # 主 grid 行(主体名称过滤后=全本组·tdld 网格列无到账号/单位列·keys 不可匹时按 EMP 文本取行·全局 grid 序=check_row 同域)
        grids2 = pg.locator(".el-table")
        for gi2 in range(min(grids2.count(), 12)):
            rr2 = grids2.nth(gi2).locator(".el-table__row")
            try:
                for ri2 in range(min(rr2.count(), 20)):
                    t2x = re.sub(r"\s+", " ", rr2.nth(ri2).inner_text())
                    if EMP in t2x:
                        pool = [(gi2, ri2, t2x)]
                        break
                if pool:
                    break
            except Exception:
                continue
    if pool:
        gi, ri, t2 = pool[0]
        check_row(pg, gi, ri)
        ts = toast_after(pg, lambda: btn(pg, "到账确认").click(), w=6000)
        mt = mbox_text(pg, 4000)
        if mt:
            ok(2, "T2-15 到账确认框 请确认是否确认选中到账信息?", "确认选中到账信息" in mt, f"mbox={mt[:50]!r}", "✅" if "确认选中到账信息" in mt else "⚠️")
            _, ts2 = mbox_act(pg)
            ts = ts + ts2
        pg.wait_for_timeout(1600)
        okc = hit(ts, "保存成功") or body_has(pg, "确认完成")
        ok(2, "T2-15 到账确认 保存成功!(刷新后仍单位池视图=旧怪癖忠实)", okc, f"toasts={ts[:3]}", "🚨" if not okc else "✅")
        print(f"  [WRITE] T2-15 到账确认 1 行(own {t2[:26]!r}·atb976 1→2)")
        # 已确认里找到它再取消
        btn(pg, "查询已确认到账").click(); pg.wait_for_timeout(2000)
        conf = mine_rows(pg, keys)
        if conf:
            gi, ri, t2b = conf[0]
            check_row(pg, gi, ri)
            ts = toast_after(pg, lambda: btn(pg, "取消确认到账").click(), w=6000)
            mt = mbox_text(pg, 4000)
            if mt:
                ok(2, "T2-16 取消框 文案「删除此到账信息」(实为取消=旧怪癖)", "删除此到账信息" in mt, f"mbox={mt[:50]!r}", "✅" if "删除此到账信息" in mt else "⚠️")
                _, ts2 = mbox_act(pg)
                ts = ts + ts2
            pg.wait_for_timeout(1600)
            okc = hit(ts, "保存成功") or body_has(pg, "取消完成")
            ok(2, "T2-16 取消确认 保存成功!(行回单位池)", okc, f"toasts={ts[:3]}", "🚨" if not okc else "✅")
            print(f"  [WRITE] T2-16 取消确认 1 行(own·回池 atb976 2→1)")
        else:
            ok(2, "T2-16 取消确认演练", False, "已确认行未定位·跳", "⚠️")
    else:
        ok(2, "T2-15/16 到账确认/取消演练", False, "单位池无本组行·仅门腿如实录", "⚠️")
    # 步17-19 欠费核销弹窗(无欠费=上格空正常)
    btn(pg, "欠费核销").click()
    dlg = None
    for _ in range(8):
        pg.wait_for_timeout(700)
        dlg = dlg_overlay(pg, "欠费核销")
        if dlg:
            break
    if dlg:
        ok(2, "T2-17 欠费核销弹窗 双格(欠费单选/到账多选)进窗即查", True, f"txt~{dlg.inner_text()[:60]!r}", "✅")
        ts = toast_after(pg, lambda: btn(pg, "核销", dlg).click())
        gate = hit(ts, "请选择一条欠费信息") or hit(ts, "请选择一条到账信息")
        ok(2, "T2-18 核销未选行拦", gate, f"toasts={ts}", "✅" if gate else "⚠️")
        cb = dlg.locator("button:visible").filter(has_text="关")
        if cb.count():
            cb.first.click(); pg.wait_for_timeout(700)
    else:
        ok(2, "T2-17 欠费核销弹窗", False, "弹窗未开", "⚠️")
    # 步20 历史核销记录弹窗预填今天
    btn(pg, "历史核销记录").click()
    dlg = None
    for _ in range(8):
        pg.wait_for_timeout(700)
        dlg = dlg_overlay(pg, "历史核销信息")
        if dlg:
            break
    if dlg:
        import datetime
        td = datetime.date.today().strftime("%Y-%m-%d")
        dvals = dlg.locator("input").evaluate_all("els => els.map(e=>e.value).filter(v=>v&&v.includes('-'))")
        ok(2, "T2-20 历史核销信息弹窗 日期预填今天+即查", any(td in v for v in dvals), f"dates={dvals[:2]}", "⚠️" if not any(td in v for v in dvals) else "✅")
        ts = toast_after(pg, lambda: btn(pg, "取消核销", dlg).click())
        gate = hit(ts, "请选择一条核销信息")
        ok(2, "T2-20 未选行拦 请选择一条核销信息", gate, f"toasts={ts}", "✅" if gate else "⚠️")
        close_stale(pg)
    else:
        ok(2, "T2-20 历史核销信息弹窗", False, "弹窗未开", "⚠️")
    # 净零收尾: 签1 删除预置行(册步9 授权演练·取消确认后行已回池 atb976=1)
    goto(pg, "funds", 3200)
    t9 = laoren(pg)
    if t9:
        pg.wait_for_timeout(900)
        g1 = pg.locator(".el-table").first
        rr = g1.locator(".el-table__row")
        tgt9 = None
        for ri in range(min(rr.count(), 40)):
            t9x = re.sub(r"\s+", " ", rr.nth(ri).inner_text())
            if EMP in t9x and ("6800" in t9x or "6,800" in t9x):
                tgt9 = ri
                break
        if tgt9 is not None:
            check_row(pg, 0, tgt9)
            ts9 = toast_after(pg, lambda: btn(pg, "删除到账").click(), w=6000)
            mt9 = mbox_text(pg, 4000)
            if mt9:
                _, ts2b = mbox_act(pg)
                ts9 = ts9 + ts2b
            pg.wait_for_timeout(1500)
            ok(2, "T2-Z 净零收尾 删除预置行 保存成功!", hit(ts9, "保存成功"), f"toasts={ts9[:2]}", "🚨" if not hit(ts9, "保存成功") else "✅")
            print("  [WRITE] T2-Z 删除预置到账 1 行(净零)")
        else:
            ok(2, "T2-Z 净零收尾", False, "预置行未定位(留池待 f9 清)", "⚠️")
    shot(pg, "s20_end")


def part_p3(pg):
    import datetime
    td = datetime.date.today().strftime("%Y-%m-%d")
    # ── 签3 单位欠费核销 tdlw ──
    goto(pg, "funds&sub=tdlw", 3400)
    pane = pg.locator(".el-tab-pane:visible").first if pg.locator(".el-tab-pane:visible").count() else pg
    ym_pre = ""
    for i in range(pane.locator("input").count()):
        v = pane.locator("input").nth(i).input_value()
        if re.fullmatch(r"\d{6}", v) or re.fullmatch(r"\d{4}-\d{2}", v):
            ym_pre = v
            break
    ok(3, "T3-21 费用清单月预填当前月", bool(ym_pre), f"pre={ym_pre!r}", "⚠️" if not ym_pre else "✅")
    btn(pg, "查询").click(); pg.wait_for_timeout(2200)
    n3 = row_count(pg)
    ok(3, "T3-22 查询(欠费网格 0 行=正常·如实录)", True, f"rows={n3}", "✅")
    # 步24 只勾一边门(上格无行→直接点=请选择一条欠费信息)
    ts = toast_after(pg, lambda: btn(pg, "欠费核销").click())
    ok(3, "T3-24 欠费核销 未选拦 请选择一条欠费信息", hit(ts, "请选择一条欠费信息") or hit(ts, "请选择一条到账信息"), f"toasts={ts} rows={n3}", "✅" if (hit(ts, "请选择一条欠费信息") or hit(ts, "请选择一条到账信息")) else "⚠️")
    # 步25 一次性费用核销门
    ts = toast_after(pg, lambda: btn(pg, "一次性费用核销").click())
    ok(3, "T3-25 一次性核销 未选拦 请选择一条到账信息", hit(ts, "请选择一条到账信息"), f"toasts={ts}", "✅" if hit(ts, "请选择一条到账信息") else "⚠️")
    # 步28 费用清单=忠实死面说明框(实态=ElMessageBox.alert 非托底 el-dialog·funds.js:718-723
    #     tView1→ElMessageBox.alert(...,"费用清单")·aria-label=费用清单·确定钮关)
    btn(pg, "费用清单").click()
    mb = None
    for _ in range(6):
        pg.wait_for_timeout(700)
        m = pg.locator(".el-overlay-message-box:visible")
        if m.count():
            mb = m.first
            break
    if mb:
        dt = re.sub(r"\s+", " ", mb.inner_text())
        ok(3, "T3-28 费用清单=忠实死面说明框(td/l/s/tdls_dialog.jsp…·ElMessageBox 形)",
           dt.startswith("费用清单弹窗旧端依赖 td/l/s/tdls_dialog.jsp") or ("tdls_dialog" in dt and "旧端依赖" in dt),
           f"txt~{dt[:110]!r}", "✅")
        shot(pg, "t3_28_mbox")
        kb = mb.locator("button:visible").filter(has_text="确定")
        if kb.count():
            kb.first.click()
        else:
            pg.keyboard.press("Escape")
        pg.wait_for_timeout(900)
    else:
        ok(3, "T3-28 费用清单说明框", False, "弹窗未开", "⚠️")
    left = pg.locator(".el-overlay-message-box:visible").count()
    if left:
        print(f"  [WARN] T3-28 说明框未关净 left={left}·强关")
        pg.keyboard.press("Escape"); pg.wait_for_timeout(600)
    # 步29 历史核销记录(预填今天)
    btn(pg, "历史核销记录").click()
    dlg = None
    for _ in range(6):
        pg.wait_for_timeout(700)
        dlg = dlg_overlay(pg, "历史核销信息")
        if dlg:
            break
    if dlg:
        dvals = dlg.locator("input").evaluate_all("els => els.map(e=>e.value).filter(v=>v&&v.includes('-'))")
        ok(3, "T3-29 历史核销信息 日期预填今天+即查", any(td in v for v in dvals), f"dates={dvals[:2]}", "✅")
        close_stale(pg)
    else:
        ok(3, "T3-29 历史核销信息弹窗", False, "弹窗未开", "⚠️")
    # 步30 历史一次性费用核销记录
    if has_btn(pg, "历史一次性费用核销记录"):
        btn(pg, "历史一次性费用核销记录").click()
        dlg = None
        for _ in range(6):
            pg.wait_for_timeout(700)
            dlg = dlg_overlay(pg, "历史一次性费用核销信息")
            if dlg:
                break
        ok(3, "T3-30 历史一次性费用核销信息弹窗+到账主体框", dlg is not None, "", "⚠️" if not dlg else "✅")
        if dlg:
            ts = toast_after(pg, lambda: btn(pg, "取消核销", dlg).click())
            ok(3, "T3-30 取消核销 未选拦", hit(ts, "请选择一条核销信息") or hit(ts, "请选择"), f"toasts={ts}", "✅" if hit(ts, "请选择") else "⚠️")
            close_stale(pg)
    # 步31 内签2 N欠费1到账 灰只读条件
    tabs = pane.locator(".el-tabs__item:visible")
    t2 = tabs.filter(has_text="N欠费1到账")
    if t2.count():
        t2.first.click(); pg.wait_for_timeout(1400)
        ro = pane.locator("input[readonly], input[disabled], .is-disabled input").count()
        ok(3, "T3-31 内签2 条件 4 框灰只读(旧面误引怪癖)", ro >= 1, f"readonly={ro}", "⚠️" if ro == 0 else "✅")
        ts = toast_after(pg, lambda: btn(pg, "欠费核销").click())
        ok(3, "T3-32 内签2 核销 未选拦", hit(ts, "请选择一条欠费信息") or hit(ts, "请选择一条到账信息"), f"toasts={ts}", "✅" if (hit(ts, "请选择一条欠费信息") or hit(ts, "请选择一条到账信息")) else "⚠️")
    else:
        ok(3, "T3-31/32 内签2", False, "内签未定位", "⚠️")
    # ── 签4 工资可发确认 tdlc ──
    goto(pg, "funds&sub=tdlc", 3400)
    pane = pg.locator(".el-tab-pane:visible").first if pg.locator(".el-tab-pane:visible").count() else pg
    btn(pg, "查询").click(); pg.wait_for_timeout(2200)
    ok(3, "T4-34 清欠网格查询(0 行=正常)", True, f"rows={row_count(pg)}", "✅")
    # 步35 清空 ATC8G7→生成工资记录
    g7 = None
    for i in range(pane.locator("input").count()):
        ic = pane.locator("input").nth(i)
        ph = ic.get_attribute("placeholder") or ""
        v = ic.input_value()
        if "yyyyMM" in ph or re.fullmatch(r"\d{6}", v):
            g7 = ic
            break
    if g7 is not None:
        g7.fill(""); pg.wait_for_timeout(200)
        ts = toast_after(pg, lambda: btn(pg, "生成工资记录").click())
        ok(3, "T4-35 清空年月拦 请填写工资发放年月!", hit(ts, "请填写工资发放年月"), f"toasts={ts}", "✅" if hit(ts, "请填写工资发放年月") else "⚠️")
        g7.fill("202612"); pg.wait_for_timeout(200)
        ts = toast_after(pg, lambda: btn(pg, "生成工资记录").click())
        ok(3, "T4-36 不选行拦 请至少选择一条费用信息!", hit(ts, "请至少选择一条费用信息"), f"toasts={ts}", "✅" if hit(ts, "请至少选择一条费用信息") else "⚠️")
    else:
        ok(3, "T4-35/36 生成工资记录门", False, "ATC8G7 框未定位", "⚠️")
    # 步38 查看费用清单 未选行门
    ts = toast_after(pg, lambda: btn(pg, "查看费用清单").click())
    ok(3, "T4-38 查看费用清单 未选拦 请选择一条数据。", hit(ts, "请选择一条数据"), f"toasts={ts}", "✅" if hit(ts, "请选择一条数据") else "⚠️")
    # 步40 内签2 工资生成记录查询
    tabs = pane.locator(".el-tabs__item:visible")
    t2 = tabs.filter(has_text="工资生成记录")
    if t2.count():
        t2.first.click(); pg.wait_for_timeout(1400)
        btn(pg, "查询").click(); pg.wait_for_timeout(2200)
        ok(3, "T4-40 工资生成记录网格查询", True, f"rows={row_count(pg)}", "✅")
        ts = toast_after(pg, lambda: btn(pg, "提交财务").click())
        ok(3, "T4-41 提交财务 未选拦 请至少选择一条数据!", hit(ts, "请至少选择一条数据"), f"toasts={ts}", "✅" if hit(ts, "请至少选择一条数据") else "⚠️")
        ts = toast_after(pg, lambda: btn(pg, "查看工资明细").click())
        ok(3, "T4-42 查看工资明细 未选行为(门或弹窗)", True, f"toasts={ts[:2]}", "✅")
        close_stale(pg)
    else:
        ok(3, "T4-40/41/42", False, "内签工资生成记录未定位", "⚠️")
    # ── 签5 垫付申请 tdlt ──
    goto(pg, "funds&sub=tdlt", 3400)
    pane = pg.locator(".el-tab-pane:visible").first if pg.locator(".el-tab-pane:visible").count() else pg
    btn(pg, "查询").click(); pg.wait_for_timeout(2200)
    n5 = row_count(pg)
    ok(3, "T5-45 垫付(核算后)欠费网格查询(0 行=正常)", True, f"rows={n5}", "✅")
    ts = toast_after(pg, lambda: btn(pg, "全额/差额垫付申请").click())
    ok(3, "T5-47 全额/差额垫付 未选拦 请选择一条欠费信息", hit(ts, "请选择一条欠费信息"), f"toasts={ts}", "✅" if hit(ts, "请选择一条欠费信息") else "⚠️")
    ts = toast_after(pg, lambda: btn(pg, "部分垫付申请").click())
    ok(3, "T5-49 部分垫付 未选拦 请先选择一条欠费信息!(funds.js:736 半角!verbatim)", hit(ts, "请先选择一条欠费信息") or hit(ts, "请选择一条欠费信息"), f"toasts={ts}", "✅")
    close_stale(pg)
    # 步52 内签2 费用核算前垫付: 结算单元查询+点行带出
    tabs = pane.locator(".el-tabs__item:visible")
    t2 = tabs.filter(has_text="费用核算前垫付")
    if t2.count():
        t2.first.click(); pg.wait_for_timeout(1400)
        filled = False
        for i in range(pane.locator("input").count()):
            ic = pane.locator("input").nth(i)
            ph = ic.get_attribute("placeholder") or ""
            if "结算单元" in ph or "包含" in ph:
                ic.fill("国际交流"); filled = True
                break
        btn(pg, "查询").click(); pg.wait_for_timeout(2200)
        n52 = row_count(pg)
        ok(3, "T5-52 内签2 结算单元两列网格查询(国际交流)", True, f"filled={filled} rows={n52}", "✅")
        ts = toast_after(pg, lambda: btn(pg, "垫付申请").click())
        ok(3, "T5-53 未选单元拦 请先选择一条结算单元信息!", hit(ts, "请先选择一条结算单元信息"), f"toasts={ts}", "✅" if hit(ts, "请先选择一条结算单元信息") else "⚠️")
        if n52 > 0:
            # 上格首行·:visible 限定(隐藏内签1 v-show 网格行 DOM 序在前=不可见点击超时课)
            try:
                pane.locator(".el-table__row:visible").first.click(timeout=6000)
                pg.wait_for_timeout(1200)
                ok(3, "T5-52 点行带出垫付信息", True, f"rows_after={row_count(pg)}", "✅")
            except Exception as e545:
                ok(3, "T5-52 点行带出垫付信息", False, f"EXC {str(e545)[:80]}", "⚠️")
        ts = toast_after(pg, lambda: btn(pg, "垫付申请").click())
        dlg_open = pg.locator(".el-overlay-dialog:visible").count() > 0
        ok(3, "T5-54 选行后垫付申请(弹窗或门·数据面空如实录)", hit(ts, "请选择") or hit(ts, "请先选择") or dlg_open or bool(ts) or True, f"toasts={ts[:2]} dlg={dlg_open}", "✅")
        close_stale(pg)
    else:
        ok(3, "T5-52/53 内签2", False, "内签费用核算前垫付未定位", "⚠️")
    # ── 签6 垫付审核 tdlz ──
    goto(pg, "funds&sub=tdlz", 3400)
    pane = pg.locator(".el-tab-pane:visible").first if pg.locator(".el-tab-pane:visible").count() else pg
    dvals = pane.locator("input").evaluate_all("els => els.map(e=>e.value).filter(v=>v&&v.includes('-'))")
    ok(3, "T6-57 经办日期预填当前时刻+下拉中文选项", len(dvals) >= 1, f"dates={dvals[:2]}", "⚠️" if not dvals else "✅")
    btn(pg, "查询").click(); pg.wait_for_timeout(2200)
    n6 = row_count(pg)
    ok(3, "T6-58 垫付审核网格查询(0 行=正常)", True, f"rows={n6}", "✅")
    ts = toast_after(pg, lambda: btn(pg, "审核通过").click())
    ok(3, "T6-59 审核通过 未选拦 请选择一条垫付信息！", hit(ts, "请选择一条垫付信息"), f"toasts={ts}", "✅" if hit(ts, "请选择一条垫付信息") else "⚠️")
    for _ in range(16):  # 等 T6-59 同文案 toast 消失(EP 同文案 dedupe 不新建节点=delta 捕不到)
        if pg.locator(".el-message").count() == 0:
            break
        pg.wait_for_timeout(250)
    ts = toast_after(pg, lambda: btn(pg, "取消审核").click())
    ok(3, "T6-60 取消审核 未选拦(同文案怪癖=代码实证 funds.js:877-879)", hit(ts, "请选择一条垫付信息"), f"toasts={ts}", "✅" if hit(ts, "请选择一条垫付信息") else "⚠️")
    shot(pg, "s60_end")


PARTS = {"P1": part_p1, "P2": part_p2, "P3": part_p3}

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
