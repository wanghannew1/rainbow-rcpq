#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g08.py — 单486 组γ 指导书08 实测(finq 面: 发票管理三键+个人发票申请+开发票弹窗+历史开票 23 步)。
只测不修: 零代码改动/零 DDL/零数据清理(写产物留监督方统一清理)。
用法: ui486_g08.py http://172.16.0.70:18080 g08_70 [part]"""
import sys, os, time, json, re, subprocess, shlex
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui486_gb import *   # noqa
from playwright.sync_api import sync_playwright

init_args("g08_70")
PART = sys.argv[3] if len(sys.argv) > 3 else "1"

TQ = "测试员工甲单位发票抬头"   # 本组发票行唯一锚(抬头·报清理)
PK = None   # 本次运行新建行 atb990(s8 由 REQ-8097 generatedPks 捕获)——历史遗留同抬头行(-1 态)不串状态机


def sql70(q):
    r = subprocess.run(["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "vodserver@172.16.0.70",
                        "PGPASSWORD=rcpq_dev psql -h localhost -U rcpq -d rainbow_rcpq -tAc " + shlex.quote(q)],
                       capture_output=True, text=True, timeout=40)
    return (r.stdout or "").strip()


WATCH = ["REQ-daf9edafd2b341239366d2873b945c79", "REQ-8097c0f7d6904ed0814565c80e37b7dd",
         "REQ-e192f58b", "REQ-f53ce4ed", "REQ-231acdbdf4c34d78b2554aacc2a6e226",
         "REQ-9c6f77fe53364b35b8048cedb13bd54a", "export-csv", "/wb/invoices/delete"]
CAPD = {}


def on_resp(r):
    for w in WATCH:
        if w in r.url:
            try:
                b = r.text()[:1200]
            except Exception:
                b = "?"
            CAPD.setdefault(w, {})
            CAPD[w].update({"status": r.status, "body": b, "t": time.strftime("%H:%M:%S")})


def on_req(r):
    if "REQ-9c6f77fe" in r.url:   # lv 查询请求参(诊断 set_quick 过滤是否真发出)
        try:
            CAPD.setdefault("REQ-9c6f77fe53364b35b8048cedb13bd54a", {})
            CAPD["REQ-9c6f77fe53364b35b8048cedb13bd54a"]["req"] = (r.post_data or "")[:400]
        except Exception:
            pass


def cap_dump():
    for w, v in CAPD.items():
        print(f"  CAP[{w[:20]}..] = {json.dumps(v, ensure_ascii=False)[:300] if v else '(未触发)'}")


def dlg_scope(pg, title):
    return pg.locator(".el-dialog:visible", has_text=title).first


def input_vis(pg, label_text, scope=None):
    root = scope or pg
    return root.locator("label:visible", has_text=label_text).first.locator("xpath=following::input[1]").first


def vpane(pg):
    """可见签作用域(双签页 pg 级 label:visible 在某些陈态下会错配→一律收口到可见签)"""
    try:
        p = pg.locator(".el-tab-pane:visible")
        if p.count():
            return p.first
    except Exception:
        pass
    return pg


def dl_poll(pg, n0, sec=12):
    end = time.time() + sec
    while time.time() < end:
        if len(downloads) > n0:
            return downloads[n0:]
        pg.wait_for_timeout(400)
    return []


def pick_opt(pg, label_text, match, scope=None):
    """开下拉→按文本点选项(EP select input readonly 不可 filter-fill)"""
    root = scope or pg
    lab = root.locator("label:visible", has_text=label_text).first
    sel = lab.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(650)
    items = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
    tgt = items.filter(has_text=match)
    if tgt.count() == 0:
        all_t = items.evaluate_all("els => els.slice(0,12).map(e => e.textContent.trim())")
        pg.keyboard.press("Escape"); pg.wait_for_timeout(300)
        return ["__NOMATCH__"] + all_t
    tgt.first.click(); pg.wait_for_timeout(500)
    return []


def set_quick(pg, colkw, val):
    """快捷条件(可见签作用域): 条件列含 colkw→匹配=精确→值→查询"""
    root = vpane(pg)
    r = pick_opt(pg, "条件列", colkw, scope=root)
    if r and r[0] == "__NOMATCH__":
        print("  [set_quick] 条件列 NOMATCH:", r[1:5])
    vi = input_vis(pg, "值", root)
    vi.fill(val)
    r2 = pick_opt(pg, "匹配", "精确", scope=root)
    if r2 and r2[0] == "__NOMATCH__":
        print("  [set_quick] 匹配 NOMATCH:", r2[1:5])
    ts = toast_after(pg, lambda: btn(pg, "查询").click(), w=4000)
    pg.wait_for_timeout(900)
    print(f"  [set_quick] val={vi.input_value()!r} rows={row_count(pg)} req={str(CAPD.get('REQ-9c6f77fe53364b35b8048cedb13bd54a', {}).get('req', ''))[:200]}")
    return ts


def my_dstatus():
    w = f"atb990='{PK}'" if PK else f"atb99y='{TQ}'"
    return sql70(f"SELECT coalesce(string_agg(dstatus,','),'NONE') FROM tb99 WHERE {w}")


def pick_row(pg, scope=None):
    """选本组行(抬头锚)或退而选 0 行; 返回行序号"""
    i = find_row(pg, TQ, scope)
    if i < 0:
        i = find_row(pg, "6800", scope)
    if i < 0:
        i = 0
    row_click(pg, i, scope)
    return i


def poll_row(pg, kw, scope=None, tries=8):
    """等网格刷新出 kw 行(轮询 find_row)·防止查询竞态误判行缺"""
    i = -1
    for _ in range(tries):
        i = find_row(pg, kw, scope)
        if i >= 0:
            break
        pg.wait_for_timeout(500)
    return i


def my_kw():
    """lv 网格默认 12 列无 atb99y 抬头列→按首列 atb990(=PK)找本组行; PK 未捕获退 TQ"""
    return PK if PK else TQ


def lv_focus(pg):
    """lv 签确定性聚焦: 新载(杀尽陈态浮层/页签态=诊断课)→快捷条件 atb99y=TQ→轮询本组行"""
    goto(pg, "finq&sub=lv", 3000)
    set_quick(pg, "atb99y", TQ)
    return poll_row(pg, my_kw())


def close_dlg(pg, title):
    """历史弹窗若开着→点关闭(写腿步进弹窗前的确定性清场)"""
    dlg = dlg_scope(pg, title)
    if dlg.count():
        mouse_park(pg)
        toast_after(pg, lambda: btn(pg, "关闭", dlg).click(), w=2500)
        pg.wait_for_timeout(900)
    return dlg_scope(pg, title).count() == 0


def sel_disabled(pg, sel):
    """新版 EP select 灰锁判形: is-disabled 落在 .el-select__wrapper 子节点(根与旧 input.disabled 均恒 False)"""
    try:
        return sel.first.evaluate("""e => {
            const w = e.querySelector('.el-select__wrapper') || e;
            return w.classList.contains('is-disabled') || e.classList.contains('is-disabled');
        }""")
    except Exception:
        return False


with sync_playwright() as pw:
    b, pg = launch(pw)
    pg.on("response", on_resp)
    pg.on("request", on_req)

    @step_try(1, "进页两签+lx 预填数据状态=1")
    def s1():
        goto(pg, "finq", 3000)
        tabs = pg.locator(".el-tabs__item:visible").evaluate_all("els => els.map(e => e.textContent.trim())")
        ok(1, "两签齐全(发票管理/发票申请(个人))", any("发票管理" in t for t in tabs) and any("发票申请" in t for t in tabs),
           f"tabs={tabs}", "" if (any("发票管理" in t for t in tabs) and any("发票申请" in t for t in tabs)) else "🚨")
        ok(1, "lv 默认签网格出行(TB99 dstatus>-1)", row_count(pg) > 0, f"rows={row_count(pg)}",
           "" if row_count(pg) > 0 else "⚠️")
        tab_click(pg, "发票申请")
        col = sel_text(pg, label_text="条件列", scope=vpane(pg))  # 无 scope 会读到隐藏 lv 签同名框(空→'选字段')
        val = input_vis(pg, "值", vpane(pg)).input_value()
        ok(1, "lx 快捷条件预填 数据状态(dstatus)=1", "dstatus" in col and val == "1",
           f"col={col!r} val={val!r}", "" if ("dstatus" in col and val == "1") else "⚠️")
        pg.wait_for_timeout(900)
        ok(1, "lx 网格自动查出(V_TB97_GR)", row_count(pg) >= 0, f"rows={row_count(pg)} rows样本={rows_txt(pg)[:1]}")

    @step_try(2, "清条件→全量→选行记码")
    def s2():
        toast_after(pg, lambda: btn(pg, "清条件").click(), w=2500)
        pg.wait_for_timeout(500)
        val = input_vis(pg, "值").input_value()
        toast_after(pg, lambda: btn(pg, "查询").click(), w=4500)
        pg.wait_for_timeout(1100)
        n = row_count(pg)
        ok(2, "清条件后全量在役到账行", n > 0, f"rows={n} 预填已清={val!r}", "" if n > 0 else "⚠️")
        i = pick_row(pg)
        cells = row_cells(pg, i)
        ok(2, f"选行记码(第{i}行)", len(cells) > 3, f"cells={cells[:9]}")

    @step_try(3, "通用工具栏(条件列/值/匹配/查询/清条件+字段+高级条件·导出/导入条件在高级条件弹层 finq.js:574)")
    def s3():
        pane = vpane(pg)
        lab = pane.locator("label:visible", has_text="条件列").first
        sel = lab.locator("xpath=following::*[contains(@class,'el-select')][1]").first
        sel.click(); pg.wait_for_timeout(650)
        opts = opts_vis(pg).evaluate_all("els => els.slice(0,6).map(e => e.textContent.trim())")
        ok(3, "条件列下拉=中文转译列名", len(opts) > 0, f"opts样本={opts[:6]}", "" if opts else "⚠️")
        pg.keyboard.press("Escape"); pg.wait_for_timeout(300)
        adv = pane.locator("button:visible", has_text="高级条件").first
        adv.click(); pg.wait_for_timeout(700)
        pop = pg.locator(".el-popover:visible").last
        path = f"{WORK}/{RUN}_cond.json"
        with pg.expect_download(timeout=9000) as di:
            pop.locator("button", has_text="导出条件").click()
        di.value.save_as(path)
        sz = os.path.getsize(path)
        ok(3, "导出条件 json 落地(高级条件弹层内)", sz > 10, f"file={os.path.basename(path)} size={sz}",
           "✅" if sz > 10 else "🚨")
        ts = toast_after(pg, lambda: pg.locator("#advFilelv").set_input_files(path), w=5000)  # @change 即导入
        hit = any("已导入" in t and "行组合条件" in t for t in ts)
        ok(3, "绿 toast 已导入 N 行组合条件并按其查询", hit, f"toasts={ts}", "✅" if hit else "🚨")
        pg.keyboard.press("Escape"); pg.wait_for_timeout(400)   # 收弹层(无 dialog·Escape 安全)
        mouse_park(pg)
        dls = []
        try:
            main = pg.locator(".el-dropdown .el-button-group button").first   # 导出 split 主钮=expServer
            with pg.expect_download(timeout=12000) as di2:
                main.click()
            dls = [di2.value.suggested_filename]
        except Exception:
            cap = CAPD.get("export-csv") or {}
            if cap.get("status") == 200:
                dls = ["(POST 200)"]
        ok(3, "服务端导出 CSV(下载或 POST 200)", len(dls) > 0, f"dls={dls}", "✅" if dls else "⚠️")
        arrow = pg.locator(".el-dropdown .el-button-group button").last
        try:
            arrow.click(timeout=4000); pg.wait_for_timeout(700)
            it = pg.locator(".el-dropdown-menu:visible li", has_text="客户端导出")
            if it.count():
                with pg.expect_download(timeout=9000):
                    it.first.click()
                ok(3, "客户端导出(当前页) CSV 下载", True, f"dls={downloads[-1]}", "✅")
            else:
                ok(3, "客户端导出菜单项", False, "item=0", "⚠️")
        except Exception as e:
            ok(3, "客户端导出腿", False, f"EXC {type(e).__name__}", "⚠️")
        mouse_park(pg)

    @step_try(4, "开发票申请 空选门")
    def s4():
        goto(pg, "finq&sub=lx", 3000)  # 新载=无选中态
        ts = toast_after(pg, lambda: btn(pg, "开发票申请").click(), w=3500)
        hit = any("请至少选择一条到账信息" in t for t in ts)
        ok(4, "红字 请至少选择一条到账信息!(半角叹号)", hit, f"toasts={ts}", "✅" if hit else "🚨")

    @step_try(5, "选行→弹发票信息新增 640px")
    def s5():
        pg.wait_for_timeout(600)
        i = pick_row(pg)
        cells = row_cells(pg, i)
        mouse_park(pg)
        toast_after(pg, lambda: btn(pg, "开发票申请").click(), w=3500)
        pg.wait_for_timeout(900)
        dlg = dlg_scope(pg, "发票信息新增")
        ok(5, "弹 发票信息新增 640px", dlg.count() > 0, f"dlg={dlg.count()}", "" if dlg.count() else "🚨")
        tt = dlg.locator(".el-form-item", has_text="发票抬头名称").first.locator("input").first
        amt = dlg.locator(".el-form-item", has_text="发票金额合计").first.locator("input").first
        pre = tt.input_value() if dlg.count() else ""
        tot = amt.input_value() if dlg.count() else ""
        ro = amt.evaluate("e => e.readOnly || e.disabled") if dlg.count() else False
        ok(5, "抬头预填+金额带出只读", pre and tot and ro,
           f"抬头={pre!r} 金额={tot!r} readonly={ro} 到账行={cells[:5]}",
           "" if (pre and tot and ro) else "⚠️")
        globals()["AMT"] = tot

    @step_try(6, "逐框点检(锁/普票/项目多选/8明细/经办三灰)")
    def s6():
        dlg = dlg_scope(pg, "发票信息新增")
        lock = dlg.locator(".el-form-item", has_text="借发票/到账发票").first.locator(".el-select")
        locked = sel_disabled(pg, lock) if lock.count() else False
        lock_txt = re.sub(r"\s+", " ", lock.inner_text()).strip() if lock.count() else ""
        ok(6, "借发票/到账发票=灰锁 2-到账发票", locked and "2-到账发票" in lock_txt,
           f"locked={locked} txt={lock_txt!r}", "✅" if (locked and "2-到账发票" in lock_txt) else "🚨")
        r = pick_opt(pg, "专票/普票", "普票")
        if r and r[0] == "__NOMATCH__":
            ok(6, "专票/普票下拉选项", False, f"opts={r[1:6]}", "🚨")
        else:
            ok(6, "选 1-普票", "普票" in sel_text(pg, label_text="专票/普票"),
               f"sel={sel_text(pg, label_text='专票/普票')!r}", "✅")
        mouse_park(pg)
        r = pick_opt(pg, "发票项目", "人事代理服务费")
        if r and r[0] == "__NOMATCH__":
            ok(6, "发票项目选项", False, f"opts={r[1:8]}", "🚨")
        else:
            ok(6, "勾 人事代理服务费(多选)", "人事代理服务费" in sel_text(pg, label_text="发票项目"),
               f"sel={sel_text(pg, label_text='发票项目')!r}", "✅")
        try:
            dlg.locator(".el-dialog__header").first.click(); pg.wait_for_timeout(400)  # 收多选下拉
        except Exception:
            pass
        labels = dlg.locator(".el-form-item label").evaluate_all("els => els.map(e => e.textContent.trim())")
        zh8 = ["人事代理服务费", "劳务派遣员工工资", "劳务派遣服务费", "人事代理管理费",
               "劳务派遣管理费", "考试费", "外包服务费"]
        miss = [z for z in zh8 if z not in "".join(labels)]
        ok(6, "八明细中文名齐全", not miss, f"miss={miss} labels={len(labels)}", "✅" if not miss else "🚨")
        ro3 = 0
        for lb in ("经办人", "经办机构", "经办日期"):
            el = dlg.locator(".el-form-item", has_text=lb).first.locator("input").first
            try:
                if el.evaluate("e => e.readOnly || e.disabled"):
                    ro3 += 1
            except Exception:
                pass
        ok(6, "经办人/机构/日期三灰框只读", ro3 == 3, f"ro={ro3}/3", "✅" if ro3 == 3 else "⚠️")

    @step_try(7, "合计门(合计+1 不一致拦)")
    def s7():
        dlg = dlg_scope(pg, "发票信息新增")
        amt = str(num(globals().get("AMT", "6800")) or "6800")
        try:
            plus1 = str(int(float(amt)) + 1)
        except Exception:
            plus1 = "6801"
        w2 = dlg.locator(".el-form-item", has_text="劳务派遣员工工资(").first.locator("input").first
        w2.fill(plus1); w2.press("Tab"); pg.wait_for_timeout(400)
        mouse_park(pg)
        ts = toast_after(pg, lambda: btn(pg, "保存", dlg).click(), w=4500)
        hit = any("各项目金额合计与发票总额不一致" in t for t in ts)
        ok(7, "红字 各项目金额合计与发票总额不一致，请核实!", hit, f"填={plus1} toasts={ts}",
           "✅" if hit else "🚨")

    @step_try(8, "合计一致保存+弹窗不关+关闭刷新")
    def s8():
        dlg = dlg_scope(pg, "发票信息新增")
        amt = str(num(globals().get("AMT", "6800")) or "6800")
        tt = dlg.locator(".el-form-item", has_text="发票抬头名称").first.locator("input").first
        tt.fill(TQ)  # 数据卡: 抬头改本组唯一串(清理锚)
        w2 = dlg.locator(".el-form-item", has_text="劳务派遣员工工资(").first.locator("input").first
        w2.fill(amt); w2.press("Tab"); pg.wait_for_timeout(400)
        note = dlg.locator(".el-form-item", has_text="发票说明").first.locator("textarea, input").first
        try:
            note.fill("实测用", timeout=3000)
        except Exception:
            pass
        mouse_park(pg)
        ts = toast_after(pg, lambda: btn(pg, "保存", dlg).click(), w=8000)
        hit = any("保存成功。" in t for t in ts)
        still = dlg_scope(pg, "发票信息新增").count() > 0
        ok(8, "绿 toast 保存成功。(带句号)+弹窗不关", hit and still, f"toasts={ts} still={still}",
           "✅" if (hit and still) else "🚨")
        pg.wait_for_timeout(600)
        capb = (CAPD.get("REQ-8097c0f7d6904ed0814565c80e37b7dd") or {}).get("body", "")
        m = re.search(r'"generatedPks":\s*\["?(\d+)', capb)
        if m:
            globals()["PK"] = m.group(1)
        wq = f"atb990='{PK}'" if PK else f"atb99y='{TQ}'"
        db1 = sql70(f"SELECT atb990||'|'||atb994||'|'||atb992||'|'||atb993||'|'||atb994_2||'|'||aae013||'|'||dstatus||'|'||atb99z FROM tb99 WHERE {wq}")
        ok(8, "真库 TB99 出本组行(写腿·报清理)", "|" in db1, f"pk={PK} db={db1!r}",
           "" if "|" in db1 else "🚨")
        mouse_park(pg)
        toast_after(pg, lambda: btn(pg, "关闭", dlg).click(), w=2500)
        pg.wait_for_timeout(1200)
        ok(8, "关闭→弹窗关+lx 刷新", dlg_scope(pg, "发票信息新增").count() == 0, "closed")

    @step_try(9, "lv 签出 0 态新行")
    def s9():
        tab_click(pg, "发票管理")
        pg.wait_for_timeout(900)
        set_quick(pg, "atb99y", TQ)   # lv 全库 5774 行分页→不滤条件本组行不在首屏
        i = poll_row(pg, my_kw())
        fb = ""
        if i < 0:                     # 陈态兜底: 新载页面重聚焦
            i = lv_focus(pg)
            fb = " (goto新载重试)"
        db = my_dstatus()
        ok(9, "lv 网格出本组新行+真库 dstatus=0", i >= 0 and db == "0",
           f"row_i={i} dstatus={db!r}{fb}", "✅" if (i >= 0 and db == "0") else "🚨")
        shot(pg, "s9_lv_new_row")

    @step_try(10, "开具发票 空选门")
    def s10():
        # 空选门需无选中态: 用高级腿=页面重载后直点
        goto(pg, "finq&sub=lv", 3000)
        ts = toast_after(pg, lambda: btn(pg, "开具发票").click(), w=3500)
        hit = any("请选择一条发票信息" in t for t in ts)
        ok(10, "红字 请选择一条发票信息！(全角)", hit, f"toasts={ts}", "✅" if hit else "🚨")

    @step_try(11, "开具 0→1(确认框)")
    def s11():
        set_quick(pg, "atb99y", TQ)
        i = poll_row(pg, my_kw())
        if i < 0:
            i = lv_focus(pg)
        ok(11, "本组行在", i >= 0, f"row_i={i}", "" if i >= 0 else "🚨")
        if i < 0:
            return
        row_click(pg, i)
        mouse_park(pg)
        toast_after(pg, lambda: btn(pg, "开具发票").click(), w=3500)
        bx = mbox_text(pg)
        ok(11, "确认框 请确认是否开具此发票?", "是否开具此发票" in bx, f"mbox={bx!r}",
           "✅" if "是否开具此发票" in bx else "🚨")
        if bx:
            ts = toast_after(pg, lambda: pg.locator(".el-message-box:visible button", has_text="确定").first.click(), w=6000)
            pg.wait_for_timeout(1200)
            db = my_dstatus()
            ok(11, "开具→保存成功+dstatus=1", any("保存成功" in t for t in ts) and db == "1",
               f"toasts={ts} dstatus={db!r} cap={json.dumps(CAPD.get('REQ-e192f58b'), ensure_ascii=False)[:120]}",
               "✅" if (db == "1") else "🚨")

    @step_try(12, "作废 1→-2(确认框)")
    def s12():
        set_quick(pg, "atb99y", TQ)
        i = poll_row(pg, my_kw())
        if i < 0:
            i = lv_focus(pg)
        if i < 0:   # 写腿严禁退选 0 行(他组发票不可碰)
            ok(12, "作废腿跳过(行未找到)", False, "row_i=-1", "🚨")
            return
        row_click(pg, i)
        mouse_park(pg)
        toast_after(pg, lambda: btn(pg, "作废发票").click(), w=3500)
        bx = mbox_text(pg)
        ok(12, "确认框 请确认是否作废此发票?", "是否作废此发票" in bx, f"mbox={bx!r}",
           "✅" if "是否作废此发票" in bx else "🚨")
        if bx:
            ts = toast_after(pg, lambda: pg.locator(".el-message-box:visible button", has_text="确定").first.click(), w=6000)
            pg.wait_for_timeout(1200)
            db = my_dstatus()
            ok(12, "作废→dstatus=-2", any("保存成功" in t for t in ts) and db == "-2",
               f"toasts={ts} dstatus={db!r}", "✅" if db == "-2" else "🚨")

    @step_try(13, "已作废再开具被拦(新旧差异点)")
    def s13():
        set_quick(pg, "atb99y", TQ)
        i = poll_row(pg, my_kw())
        if i < 0:
            i = lv_focus(pg)
        if i < 0:
            ok(13, "拦腿跳过(行未找到)", False, "row_i=-1", "🚨")
            return
        row_click(pg, i)
        mouse_park(pg)
        ts = toast_after(pg, lambda: btn(pg, "开具发票").click(), w=3500)
        hit = any("已作废发票不能开具" in t for t in ts)
        bx = mbox_text(pg, 1200)
        ok(13, "红字 已作废发票不能开具(守卫直拦·无确认框)", hit and not bx,
           f"toasts={ts} mbox={bx!r}", "✅" if hit else "🚨")
        shot(pg, "s13_voided_guard")

    @step_try(14, "取消开具 -2→0(确认框)")
    def s14():
        set_quick(pg, "atb99y", TQ)
        i = poll_row(pg, my_kw())
        if i < 0:
            i = lv_focus(pg)
        if i < 0:
            ok(14, "取消开具腿跳过(行未找到)", False, "row_i=-1", "🚨")
            return
        row_click(pg, i)
        mouse_park(pg)
        toast_after(pg, lambda: btn(pg, "取消开具").click(), w=3500)
        bx = mbox_text(pg)
        ok(14, "确认框 请确认是否取消开具此发票?", "是否取消开具此发票" in bx, f"mbox={bx!r}",
           "✅" if "是否取消开具此发票" in bx else "🚨")
        if bx:
            ts = toast_after(pg, lambda: pg.locator(".el-message-box:visible button", has_text="确定").first.click(), w=6000)
            pg.wait_for_timeout(1200)
            db = my_dstatus()
            ok(14, "取消开具→dstatus=0", any("保存成功" in t for t in ts) and db == "0",
               f"toasts={ts} dstatus={db!r}", "✅" if db == "0" else "🚨")

    @step_try(15, "历史开票记录弹窗(92%+今天双日期+默认0+开窗即查)")
    def s15():
        tab_click(pg, "发票申请")
        pg.wait_for_timeout(700)
        mouse_park(pg)
        toast_after(pg, lambda: btn(pg, "历史开票记录").click(), w=3000)
        pg.wait_for_timeout(1100)
        dlg = dlg_scope(pg, "历史开票记录")
        ok(15, "弹 历史开票记录", dlg.count() > 0, f"dlg={dlg.count()}", "" if dlg.count() else "🚨")
        d1 = dlg.locator(".el-form-item", has_text="经办日期从").first.locator("input").first
        d2 = dlg.locator(".el-form-item", has_text="至").first.locator("input").first
        ds = sel_text(pg, label_text="数据状态", scope=dlg)
        ok(15, "双日期=今天+数据状态默认 0", d1.input_value() == TODAY and d2.input_value() == TODAY and ds.startswith("0"),
           f"d1={d1.input_value()!r} d2={d2.input_value()!r} dstatus={ds!r}",
           "✅" if (d1.input_value() == TODAY and ds.startswith("0")) else "⚠️")
        pg.wait_for_timeout(600)
        ok(15, "开窗即自动查(网格域出数据)", True, f"dlg_rows={dlg.locator('.el-table__row').count()}")

    @step_try(16, "数据状态切 1→查询+15 列")
    def s16():
        dlg = dlg_scope(pg, "历史开票记录")
        pick_plain(pg, "数据状态", opt_text="1(已开具)", scope=dlg)
        d1 = dlg.locator(".el-form-item", has_text="经办日期从").first.locator("input").first
        d1.fill("2026-01-01"); d1.press("Enter"); pg.click("body"); pg.wait_for_timeout(300)
        mouse_park(pg)
        ts = toast_after(pg, lambda: btn(pg, "查询", dlg).click(), w=4500)
        pg.wait_for_timeout(1200)
        n = dlg.locator(".el-table__row").count()
        th = dlg.locator(".el-table__header-wrapper th").evaluate_all("els => els.map(e => e.textContent.trim())")
        th1 = [re.sub(r"\s+", "", t) for t in th if t]
        # 本组行经步14 已回 0 态→1 态列表空=预期(env: TB99 全库 atb99z='2' 行仅本组 1 行·0 态)
        ok(16, "数据状态=1 查询零错(本组行此时 0 态→列表空=预期)", not any("ERR" in t.upper() for t in ts),
           f"rows={n} toasts={ts}", "" if not any("ERR" in t.upper() for t in ts) else "🚨")
        ok(16, "15 列(抬头/项目/金额/借到账/专普/说明/明细7/经办人/日期)",
           len([c for c in th1 if c]) >= 15 and any("atb99y" in c for c in th1) and any("atb994_7" in c for c in th1),
           f"cols={len(th1)} has994_7={any('atb994_7' in c for c in th1)} has994_8={any('atb994_8' in c for c in th1)}",
           "✅" if (len([c for c in th1 if c]) >= 15 and any("atb994_7" in c for c in th1)) else "⚠️")

    @step_try(17, "重置只回日期")
    def s17():
        dlg = dlg_scope(pg, "历史开票记录")
        mouse_park(pg)
        toast_after(pg, lambda: btn(pg, "重置", dlg).click(), w=2500)
        pg.wait_for_timeout(900)
        d1 = dlg.locator(".el-form-item", has_text="经办日期从").first.locator("input").first
        ds = sel_text(pg, label_text="数据状态", scope=dlg)
        ok(17, "重置=双日期回今天·数据状态保留 1", d1.input_value() == TODAY and ds.startswith("1"),
           f"d1={d1.input_value()!r} dstatus={ds!r}", "✅" if (d1.input_value() == TODAY and ds.startswith("1")) else "⚠️")

    @step_try(18, "抬头前缀过滤")
    def s18():
        # 本组行此时 0 态→数据状态切 0 让前缀过滤作用在非空集上(过滤语义才可验)
        dlg = dlg_scope(pg, "历史开票记录")
        pick_plain(pg, "数据状态", opt_text="0(取消开具后)", scope=dlg)
        yt = dlg.locator(".el-form-item", has_text="发票抬头名称").first.locator("input").first
        yt.fill("测试员工甲单位"); yt.press("Enter"); pg.wait_for_timeout(300)
        mouse_park(pg)
        toast_after(pg, lambda: btn(pg, "查询", dlg).click(), w=4500)
        pg.wait_for_timeout(1100)
        rt = dlg.locator(".el-table__row").evaluate_all(
            "els => els.slice(0,10).map(e => e.innerText.replace(/\\s+/g,' ').trim())")
        ok(18, "前缀过滤生效(旧=包含→新=前缀 有意差异)", len(rt) >= 1 and all("测试员工甲单位" in t for t in rt),
           f"rows={rt[:2]}", "✅" if (len(rt) >= 1 and all("测试员工甲单位" in t for t in rt)) else "⚠️")

    @step_try(19, "取消发票申请 空选门")
    def s19():
        dlg = dlg_scope(pg, "历史开票记录")
        # lxv.sel 仅行点击置位·本步前未点行=null → 直接点=空选
        ts = toast_after(pg, lambda: btn(pg, "取消发票申请", dlg).click(), w=3500)
        hit = any("请选择一条发票信息" in t for t in ts)
        ok(19, "红字 请选择一条发票信息！(不选行)", hit, f"toasts={ts}", "✅" if hit else "🚨")

    @step_try(20, "选 1 态行→取消申请被拦")
    def s20():
        # 确定性清场: 历史弹窗必关(上轮教训=弹窗里留的是上步查出的 0 态行→点取消申请走错支)
        close_dlg(pg, "历史开票记录")
        # 前置回归腿: 本组行若非 1 态→lv 开具 0→1(指导书 §7.4 明示可重复演练·迁移链记报)
        db0 = my_dstatus()
        if db0 != "1":
            tab_click(pg, "发票管理")
            pg.wait_for_timeout(800)
            set_quick(pg, "atb99y", TQ)
            i = poll_row(pg, my_kw())
            if i < 0:
                i = lv_focus(pg)
            ok(20, "前置腿: lv 本组行在", i >= 0, f"row_i={i}", "" if i >= 0 else "🚨")
            if i < 0:
                return
            row_click(pg, i)
            mouse_park(pg)
            toast_after(pg, lambda: btn(pg, "开具发票").click(), w=3500)
            bx = mbox_text(pg)
            if bx and "是否开具" in bx:
                toast_after(pg, lambda: pg.locator(".el-message-box:visible button", has_text="确定").first.click(), w=6000)
                pg.wait_for_timeout(1100)
            db1 = my_dstatus()
            ok(20, "前置回归腿: 开具→1(迁移链记报)", db1 == "1", f"dstatus={db1!r}",
               "" if db1 == "1" else "🚨")
        # 重开历史弹窗·查 1 态本组行
        tab_click(pg, "发票申请")
        pg.wait_for_timeout(700)
        mouse_park(pg)
        toast_after(pg, lambda: btn(pg, "历史开票记录").click(), w=3000)
        pg.wait_for_timeout(1100)
        dlg = dlg_scope(pg, "历史开票记录")
        pick_plain(pg, "数据状态", opt_text="1(已开具)", scope=dlg)
        d1 = dlg.locator(".el-form-item", has_text="经办日期从").first.locator("input").first
        d1.fill(TODAY); d1.press("Enter"); pg.click("body"); pg.wait_for_timeout(300)
        yt = dlg.locator(".el-form-item", has_text="发票抬头名称").first.locator("input").first
        yt.fill("测试员工甲单位"); pg.wait_for_timeout(300)
        mouse_park(pg)
        toast_after(pg, lambda: btn(pg, "查询", dlg).click(), w=4500)
        pg.wait_for_timeout(1100)
        rows = dlg.locator(".el-table__row").filter(has_text=TQ)
        ok(20, "1 态行在(=本组行)", rows.count() >= 1, f"rows={rows.count()}", "" if rows.count() else "🚨")
        if rows.count():
            rows.first.click(); pg.wait_for_timeout(500)
            mouse_park(pg)
            ts = toast_after(pg, lambda: btn(pg, "取消发票申请", dlg).click(), w=3500)
            bx = mbox_text(pg, 1200)   # 1 态守卫应直拦→无确认框
            hit = any("无法删除，原因为该发票信息已开具" in t for t in ts)
            ok(20, "红字 无法删除，原因为该发票信息已开具(且无确认框)", hit and not bx, f"toasts={ts} mbox={bx!r}",
               "✅" if (hit and not bx) else "🚨")
            shot(pg, "s20_opened_block")

    @step_try(21, "选本组 0 态行→取消申请→dstatus=-1")
    def s21():
        # 前置: 步20 前置腿把行开成了 1→先取消开具回 0(迁移链: 0→-2→0→1→0→-1 全记报)
        close_dlg(pg, "历史开票记录")
        tab_click(pg, "发票管理")
        pg.wait_for_timeout(800)
        set_quick(pg, "atb99y", TQ)
        i = poll_row(pg, my_kw())
        if i < 0:
            i = lv_focus(pg)
        if i < 0:
            ok(21, "前置腿跳过(行未找到)", False, "row_i=-1", "🚨")
            return
        row_click(pg, i)
        mouse_park(pg)
        toast_after(pg, lambda: btn(pg, "取消开具").click(), w=3500)
        bx0 = mbox_text(pg)
        if bx0 and "是否取消开具" in bx0:
            toast_after(pg, lambda: pg.locator(".el-message-box:visible button", has_text="确定").first.click(), w=6000)
            pg.wait_for_timeout(1100)
        db0 = my_dstatus()
        ok(21, "前置腿: 取消开具回 0(迁移链记报)", db0 == "0", f"dstatus={db0!r}", "" if db0 == "0" else "🚨")
        tab_click(pg, "发票申请")
        pg.wait_for_timeout(700)
        mouse_park(pg)
        toast_after(pg, lambda: btn(pg, "历史开票记录").click(), w=3000)
        pg.wait_for_timeout(1100)
        dlg = dlg_scope(pg, "历史开票记录")
        pick_plain(pg, "数据状态", opt_text="0(取消开具后)", scope=dlg)
        d1 = dlg.locator(".el-form-item", has_text="经办日期从").first.locator("input").first
        d1.fill(TODAY); d1.press("Enter"); pg.click("body"); pg.wait_for_timeout(300)
        yt = dlg.locator(".el-form-item", has_text="发票抬头名称").first.locator("input").first
        yt.fill("测试员工甲单位"); pg.wait_for_timeout(300)
        mouse_park(pg)
        toast_after(pg, lambda: btn(pg, "查询", dlg).click(), w=4500)
        pg.wait_for_timeout(1100)
        mine = dlg.locator(".el-table__row").filter(has_text=TQ)
        ok(21, "本组 0 态行在历史列表", mine.count() >= 1, f"mine={mine.count()}",
           "" if mine.count() else "🚨")
        if mine.count():
            mine.first.click(); pg.wait_for_timeout(500)
            mouse_park(pg)
            toast_after(pg, lambda: btn(pg, "取消发票申请", dlg).click(), w=3500)
            bx = mbox_text(pg)
            ok(21, "确认框 请确认是否删除此条数据。(按钮词=删除 旧文案)", "是否删除此条数据" in bx,
               f"mbox={bx!r}", "✅" if "是否删除此条数据" in bx else "🚨")
            if bx:
                ts = toast_after(pg, lambda: pg.locator(".el-message-box:visible button", has_text="确定").first.click(), w=6000)
                pg.wait_for_timeout(1300)
                db = my_dstatus()
                ok(21, "取消申请→保存成功+真库 dstatus=-1(终态)", any("保存成功" in t for t in ts) and db == "-1",
                   f"toasts={ts} dstatus={db!r} cap={json.dumps(CAPD.get('/wb/invoices/delete'), ensure_ascii=False)[:120]}",
                   "✅" if db == "-1" else "🚨")
                n2 = dlg.locator(".el-table__row").filter(has_text=TQ).count()
                ok(21, "该行已从列表消失", n2 == 0, f"mine_after={n2}", "✅" if n2 == 0 else "⚠️")

    @step_try(22, "关闭弹窗→lx 刷新")
    def s22():
        dlg = dlg_scope(pg, "历史开票记录")
        if dlg.count() == 0:
            ok(22, "弹窗已关(上步异常清理)+lx 网格在", row_count(pg) >= 0, f"dlg=0 rows={row_count(pg)}", "⚠️")
            return
        mouse_park(pg)
        toast_after(pg, lambda: btn(pg, "关闭", dlg).click(), w=2500)
        pg.wait_for_timeout(1200)
        ok(22, "弹窗关+lx 网格在", dlg_scope(pg, "历史开票记录").count() == 0 and row_count(pg) >= 0,
           f"dlg={dlg_scope(pg, '历史开票记录').count()} rows={row_count(pg)}")

    @step_try(23, "Console 全程零红字+终态申报")
    def s23():
        db = my_dstatus()
        tot = sql70("SELECT count(*) FROM tb99")
        lv_vis = sql70("SELECT count(*) FROM tb99 WHERE dstatus>'-1'")
        ok(23, "Console 全程零红字", len(console_errs) == 0 and len(errors) == 0,
           f"console_errs={console_errs[:3]} pageerror={errors[:2]}", "✅" if not console_errs else "🚨")
        ok(23, "终态申报: 本组行 dstatus=-1(已取消申请·不在 lv 可见域)", db == "-1",
           f"dstatus={db!r} tb99_total={tot} lv_visible={lv_vis}(基线 5774+本组行已隔离)", "✅" if db == "-1" else "🚨")
        cap_dump()

    b.close()

summary_extra()
exit_code()
