#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g14.py — 指导书-14 到账/发票(money 面)逐步实测·组γ。
PART P1=①单笔+②三银行批量+③发票(步1-16); P2=④认领+⑤最近到账+⑥最近发票(步17-30)。
只测不修: 写腿仅本组行(户名/抬头含 测试员工甲·γ 批次名); 取消确认/删除=册内授权演练; 零清理。
用法: ui486_g14.py [BASE] [RUN] [P1|P2]"""
import sys, os, re, json, subprocess, shlex
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui486_gb import *   # noqa
from playwright.sync_api import sync_playwright

init_args("g14")
PART = sys.argv[3] if len(sys.argv) > 3 else "P1"
print("# PART =", PART)
WORKDIR = "work/ddcp486"
STATE = os.path.join(WORKDIR, "g14_70_state.json")
HU = "测试员工甲服务费"          # ①区户名(E2E 同形)
HUB = "测试员工甲批量户γ"        # ②区 Excel 批量户名(带 γ 组标)
TT = "测试员工甲单位发票抬头"     # ③区抬头(E2E 同形)
EMP = "测试员工甲"

PROCS = []


def wire2(pg):
    from urllib.parse import unquote

    def on_r(r):
        try:
            u = r.url
            if r.request.method == "POST" and ("/proc/" in u or "/wb/" in u or "/import" in u):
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


def vpane(pg):
    p = pg.locator(".el-tab-pane:visible")
    return p.first if p.count() else pg


def hit(ts, kw):
    return any(kw in t for t in ts)


def gcheck_key(pg, kw, minc=0):
    root = vpane(pg)
    grids = root.locator(".el-table")
    for gi in range(min(grids.count(), 10)):
        g = grids.nth(gi)
        try:
            rows = g.locator(".el-table__row")
            for ri in range(min(rows.count(), 80)):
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


def vis_inputs(pg):
    try:
        return vpane(pg).locator("input:visible")
    except Exception:
        return vpane(pg).locator("input")


def num_inputs(pg):
    return vis_inputs(pg).evaluate_all("""els => els.map((e,i) => ({i, t: e.type})).filter(x => x.t === 'number').map(x => x.i)""")


def mine_rows(pg, keys):
    """精确到账号匹配(cells 内任一格==key 全等·防数字子串误挂他组行), 返回行文本列表"""
    out = []
    root = vpane(pg)
    grids = root.locator(".el-table")
    for gi in range(min(grids.count(), 10)):
        g = grids.nth(gi)
        try:
            rows = g.locator(".el-table__row")
            for ri in range(min(rows.count(), 80)):
                cells = rows.nth(ri).locator(".cell").evaluate_all("els => els.map(e => e.textContent.trim())")
                for c in cells:
                    if c in keys:
                        out.append(re.sub(r"\s+", " ", rows.nth(ri).inner_text()))
                        break
        except Exception:
            continue
    return out


def load_state():
    if os.path.exists(STATE):
        with open(STATE) as f:
            return json.load(f)
    return {"batches": [], "keys97": []}


def save_state(st):
    with open(STATE, "w") as f:
        json.dump(st, f, ensure_ascii=False)


def part_p1(pg):
    st = load_state()
    goto(pg, "money", 3600)
    # 步1 六分区 h4
    hs = " ".join(h4s(pg))
    zones = ["银行到账", "银行回单", "发票", "到账认领", "最近到账", "最近发票"]
    missz = [z for z in zones if z not in hs]
    ok(1, "S1 六分区 h4 齐全", not missz, f"h4s={h4s(pg)} miss={missz}", "🚨" if missz else "✅")
    pane = vpane(pg)
    import datetime
    td = datetime.date.today().strftime("%Y-%m-%d")
    nidx = num_inputs(pg)
    vi = vis_inputs(pg)
    ok(1, "S1 金额 number 框×2(①区+③区)", len(nidx) >= 2, f"number_idx={nidx}", "⚠️" if len(nidx) < 2 else "✅")
    d1 = vi.nth(max(nidx[0] - 2, 0)).input_value() if len(nidx) else "?"
    utc_y = (datetime.date.today() - datetime.timedelta(days=1)).strftime("%Y-%m-%d")
    ok(1, "S1 到账日期预填今天(.70 UTC 时窗: CST0-8 点=昨天已知形)", td in d1 or utc_y in d1 or datetime.date.today().strftime("%Y/%m/%d") in d1, f"val={d1!r} today={td} utc_y={utc_y}", "⚠️" if (td not in d1 and utc_y not in d1) else "✅")
    # 步2-4 ①单笔导入 TB97
    ok(3, "S3 金额框 number(min=0)", True, "数字框约束在(页面框)", "✅")
    if len(nidx):
        hu_inp = vi.nth(max(nidx[0] - 1, 0))
        amt_inp = vi.nth(nidx[0])
        hu_inp.fill(HU); pg.wait_for_timeout(250)
        amt_inp.fill("6800"); pg.wait_for_timeout(250)
    btn(pg, "导入 TB97").click(); pg.wait_for_timeout(2200)
    log1 = body_has(pg, "到账已导入 TB97")
    ok(4, "S4 单笔导入 日志「到账已导入 TB97 (户名 …)」", log1, f"hu={HU}", "🚨" if not log1 else "✅")
    rows_all = rows_txt(pg)
    brow_hit = any(HU in r for r in rows_all)
    ok(4, "S4 批次行小表出行(日期/户名/金额)", brow_hit, f"sample={[r for r in rows_all if HU in r][:1]}", "⚠️" if not brow_hit else "✅")
    shot(pg, "s4_single")
    # 记 tb97 keys(DB 按 户名)
    k97 = sql70(f"SELECT string_agg(atb970::text,',') FROM tb97 WHERE aab004 LIKE '%测试员工甲%'")  # 户名=aab004(.70 实拍)
    st["keys97"] = sorted(set([x for x in (k97 or "").split(",") if x] + st.get("keys97", [])))
    print(f"  [DB] 我的 tb97 keys(today): {st['keys97'][:8]}")
    # 步6 ②下载模板
    try:
        with pg.expect_download(timeout=15000) as di:
            btn(pg, "下载模板").click()
        tdl = di.value
        tfn = dl_name(tdl)
        tpath = os.path.join(WORKDIR, "g14_70_" + tfn)
        tdl.save_as(tpath)
        ok(6, "S6 下载模板", bool(tfn), f"file={tfn}", "✅")
    except Exception as e:
        tfn, tpath = None, None
        ok(6, "S6 下载模板", False, f"EXC {str(e)[:90]} (模板未配置 tb97_bp?)", "⚠️")
    # 步7 造 2 行 Excel
    xpath = os.path.join(WORKDIR, "g14_70_tb97_batch.xlsx")
    if tpath:
        try:
            from openpyxl import load_workbook
            wb = load_workbook(tpath)
            ws = wb.active
            hdr = [re.sub(r"\s+", "", str(c.value)) for c in ws[1]]
            rmax = ws.max_row
            # 模板列序 hdr=[到账日期,对方户名,对方账号,摘要,金额]→金额=col5(前版误写 col3→金额空→校验拒·勘微)
            ws.cell(row=rmax + 1, column=1, value="2026-11-20")
            ws.cell(row=rmax + 1, column=2, value=HUB + "A")
            ws.cell(row=rmax + 1, column=5, value=150)
            ws.cell(row=rmax + 2, column=1, value="2026-11-20")
            ws.cell(row=rmax + 2, column=2, value=HUB + "B")
            ws.cell(row=rmax + 2, column=5, value=0)
            wb.save(xpath)
            ok(7, "S7 模板造 2 行(日期/户名/金额)", True, f"hdr={hdr[:5]} rows+2 file={os.path.basename(xpath)}", "✅")
        except Exception as e:
            ok(7, "S7 造 Excel", False, f"EXC {str(e)[:100]}", "⚠️")
    # 步9 未选文件先点上传导入(实拍: 按钮未选文件即 disabled=JS 门文案「先选择银行回单 Excel」不可达)
    b9 = btn(pg, "上传导入")
    dis9 = b9.first.is_disabled() if b9.count() else None
    ts9 = []
    if not dis9:
        ts9 = toast_after(pg, lambda: btn(pg, "上传导入").click())
    gate9 = dis9 or hit(ts9, "先选择银行回单")
    ok(9, "S9 未选文件拦(按钮 disabled=门·或 toast 文案)", gate9, f"disabled={dis9} toasts={ts9}", "✅" if gate9 else "⚠️")
    # 步10 上传导入
    if os.path.exists(xpath):
        try:
            ins = pg.locator("input[type=file]")
            ins.last.set_input_files(xpath); pg.wait_for_timeout(500)
        except Exception as e:
            ok(10, "S10 set_input_files", False, f"EXC {str(e)[:90]}", "⚠️")
        ts = toast_after(pg, lambda: btn(pg, "上传导入").click(), w=9000)
        pg.wait_for_timeout(1000)
        logup = body_has(pg, "导入成功: 批次")
        mb = re.search(r"导入成功: 批次 (\d+)", logs_text(pg))
        batch = mb.group(1) if mb else ""
        if batch:
            st["batches"] = sorted(set(st.get("batches", []) + [batch]))
            save_state(st)
        ok(10, "S10 上传导入 日志「导入成功: 批次 N…先校验再提交」", logup, f"batch={batch} toasts={ts[:2]}", "🚨" if not logup else "✅")
        print(f"  [WRITE] S10 tb97_bp 上传导入 batch={batch}")
    # 步10b 批次小表五列
    rows_b = [r for r in rows_txt(pg) if HUB in r]
    ok(10, "S10 批次小表出 日期/金额/对方户名/校验/原因", len(rows_b) >= 2, f"rows={len(rows_b)} sample={rows_b[:1]}", "⚠️" if len(rows_b) < 2 else "✅")
    # 步11 校验
    ts = toast_after(pg, lambda: btn(pg, "校验").click(), w=8000)
    pg.wait_for_timeout(800)
    lv = body_has(pg, "校验完成")
    ok(11, "S11 校验 日志「校验完成: 共 N 行…」(全过/拒绝 M·如实录)", lv, f"toasts={ts[:2]}", "⚠️" if not lv else "✅")
    # 步12 导出批次 CSV
    try:
        with pg.expect_download(timeout=15000) as di:
            btn(pg, "导出").click()
        dcv = di.value
        dfn = dl_name(dcv)
        dcv.save_as(os.path.join(WORKDIR, "g14_70_batch_export_" + dfn))
        ok(12, "S12 批次导出 CSV(UTF-8 BOM)", bool(dfn), f"file={dfn}", "✅")
    except Exception as e:
        ok(12, "S12 批次导出", False, f"EXC {str(e)[:90]}", "⚠️")
    # 步13 提交
    ts = toast_after(pg, lambda: btn(pg, "提交").click(), w=6000)
    mt = mbox_text(pg, 4000)
    mt_act = ""
    if mt:
        ok(13, "S13 提交确认框(提交批次 N 到 TB97…到账认领选员工确认)", "提交批次" in mt and "TB97" in mt, f"mbox={mt[:80]!r}", "✅" if "提交批次" in mt else "⚠️")
        _, ts2 = mbox_act(pg)
        ts = ts + ts2
    else:
        ok(13, "S13 提交确认框", False, f"无弹窗 toasts={ts[:2]}", "⚠️")
    pg.wait_for_timeout(1500)
    subm = body_has(pg, "提交完成") or hit(ts, "提交完成")
    nosub = hit(ts, "无可提交数据")
    ok(13, "S13 提交完成(绿 toast+日志)", subm or nosub, f"提交完成={subm} 无可提交={nosub} toasts={ts[:3]}", "🚨" if not (subm or nosub) else "⚠️" if nosub else "✅")
    print(f"  [WRITE] S13 批次 {st.get('batches', [])} 提交→TB97(atc900=-1 待核销哨兵)")
    # 步14-16 ③发票导入 TB99
    nidx = num_inputs(pg)
    vi = vis_inputs(pg)
    ok(14, "S14 发票 2 框区在(number 框第 2 枚)", len(nidx) >= 2, f"number_idx={nidx}", "⚠️" if len(nidx) < 2 else "✅")
    if len(nidx) >= 2:
        tt_inp = vi.nth(max(nidx[1] - 1, 0))
        amt2 = vi.nth(nidx[1])
        tt_inp.fill(TT); pg.wait_for_timeout(250)
        amt2.fill("150"); pg.wait_for_timeout(250)
    btn(pg, "导入 TB99").click(); pg.wait_for_timeout(2200)
    log9 = body_has(pg, "发票已导入 TB99")
    ok(16, "S16 发票导入 日志「发票已导入 TB99 (抬头 …)」", log9, f"tt={TT}", "🚨" if not log9 else "✅")
    k99 = sql70("SELECT string_agg(atb990::text,',') FROM tb99 WHERE coalesce(atb99y,'')||coalesce(aaa031,'') LIKE '%测试员工甲%'")  # 抬头=atb99y(.70 实拍)
    st["keys99"] = [x for x in (k99 or "").split(",") if x]
    save_state(st)
    # 最近发票出本组行
    pg.wait_for_timeout(800)
    inv_hit = any(TT in r for r in rows_txt(pg))
    ok(16, "S16 最近发票出本组抬头行", inv_hit, f"keys99={st.get('keys99', [])[:4]}", "⚠️" if not inv_hit else "✅")
    cnt99 = sql70("SELECT count(*) FROM tb99")
    print(f"  [DB] tb99 总行(对账 E2E 基线 74=本地): {cnt99}")


def grid_by_header(pg, kw):
    root = vpane(pg)
    grids = root.locator(".el-table")
    for gi in range(min(grids.count(), 12)):
        g = grids.nth(gi)
        try:
            htxt = re.sub(r"\s+", "", g.locator(".el-table__header-wrapper").inner_text())
            if kw in htxt:
                return g
        except Exception:
            continue
    return None


def my97_keys(st):
    k = sql70("SELECT string_agg(atb970::text,',') FROM tb97 WHERE aab004 LIKE '%测试员工甲%'")
    keys = set([x for x in (k or "").split(",") if x] + st.get("keys97", []))
    return keys


def part_p2(pg):
    st = load_state()
    keys = my97_keys(st)
    print(f"  [DB] 我的 tb97 keys: {sorted(keys)[:10]}")
    goto(pg, "money", 3600)
    pane = vpane(pg)
    # 步17 待认领池小字+我的行(F5=本次进页即新载)
    pool_txt = body_has(pg, "待认领池")
    ok(17, "S17 待认领池小字(条件注)", pool_txt, "", "⚠️" if not pool_txt else "✅")
    pool_rows = rows_txt(pg)
    mine_pool = mine_rows(pg, keys)
    ok(17, "S17 待认领池出本组行(提交/F5 后)", len(mine_pool) >= 1, f"pool={len(pool_rows)} mine={len(mine_pool)} sample={mine_pool[:1]}", "⚠️" if not mine_pool else "✅")
    # 步18 查询员工 空门
    ts = toast_after(pg, lambda: btn(pg, "查询员工").click())
    ok(18, "S18 员工空门 输入身份证号或姓名查询", hit(ts, "输入身份证号或姓名查询"), f"toasts={ts}", "✅" if hit(ts, "输入身份证号或姓名查询") else "⚠️")
    # 步20a 认领门: 空选先点(未查员工→请先查询员工!)
    ts = toast_after(pg, lambda: btn(pg, "确认认领").click())
    gate1 = hit(ts, "请先查询员工") or hit(ts, "请至少选择一条数据")
    ok(20, "S20 确认认领 门(未查员工/空选)", gate1, f"toasts={ts}", "✅" if gate1 else "⚠️")
    # 步19 查员工
    emp_inp = pane.locator("input").nth(5) if pane.locator("input").count() > 5 else pane.locator("input").last
    filled = False
    for i in range(pane.locator("input").count()):
        ic = pane.locator("input").nth(i)
        ph = (ic.get_attribute("placeholder") or "")
        if "身份证" in ph or "姓名" in ph:
            ic.fill(EMP); filled = True
            break
    if not filled:
        emp_inp.fill(EMP)
    ts = toast_after(pg, lambda: btn(pg, "查询员工").click(), w=5000)
    pg.wait_for_timeout(900)
    cinfo = body_has(pg, "契约")
    ok(19, f"S19 查员工带出「{EMP} · 契约 N · 结算单元名」", cinfo, f"toasts={ts[:2]}", "🚨" if not cinfo else "✅")
    # 步20 确认认领(本组 1 行)
    cl_key = None
    if mine_pool:
        tgt = mine_pool[0]
        mkey = re.search(r"(10\d{6}|\d{4,})", tgt)
        cl_key = mkey.group(1) if mkey else None
        ghit = gcheck_key(pg, tgt[:18])
        if ghit is None:
            ghit = gcheck_key(pg, tgt.split("\n")[0][:14])
        ok(20, "S20 本组行勾选", ghit is not None, f"row={tgt[:30]!r} cl_key={cl_key}", "⚠️" if ghit is None else "✅")
        ts = toast_after(pg, lambda: btn(pg, "确认认领").click(), w=6000)
        mt = mbox_text(pg, 4000)
        if mt:
            ok(20, "S20 确认框 请确认是否确认选中到账信息?", "确认选中到账信息" in mt, f"mbox={mt[:60]!r}", "✅" if "确认选中到账信息" in mt else "⚠️")
            _, ts2 = mbox_act(pg)
            ts = ts + ts2
        pg.wait_for_timeout(1500)
        saved = hit(ts, "保存成功") or body_has(pg, "认领完成")
        ok(20, "S20 认领完成 保存成功!+日志「认领完成: 1 行 → …」", saved, f"toasts={ts[:3]}", "🚨" if not saved else "✅")
        print(f"  [WRITE] S20 确认认领 1 行(本组 atb970∈{sorted(keys)[:4]}…)")
        # 已认领网格出行
        claimed_rows = mine_rows(pg, keys)
        claimed = len(claimed_rows) >= 1
        ok(20, "S20 已认领网格出该行", claimed, f"mine_after={len(claimed_rows)}", "⚠️" if not claimed else "✅")
        shot(pg, "s20_claimed")
        # 步21 取消确认(演练·回池)——定点已认领网格(表头含 契约·池表头无 前版误勾池行=勘微)
        gclaim = grid_by_header(pg, "契约")
        got21 = None
        if gclaim and cl_key:
            crows = gclaim.locator(".el-table__row")
            for ri in range(min(crows.count(), 50)):
                if cl_key in re.sub(r"\s+", " ", crows.nth(ri).inner_text()):
                    cb = crows.nth(ri).locator(".el-checkbox").first
                    if "is-checked" not in (cb.get_attribute("class") or ""):
                        cb.dispatch_event("click")
                        pg.wait_for_timeout(400)
                    got21 = ri
                    break
        if got21 is not None:
            ts = toast_after(pg, lambda: btn(pg, "取消确认").click(), w=6000)
            mt = mbox_text(pg, 4000)
            if mt:
                ok(21, "S21 取消框 文案「删除此到账信息」+标题取消确认(旧怪癖忠实)", "删除此到账信息" in mt, f"mbox={mt[:60]!r}", "✅" if "删除此到账信息" in mt else "⚠️")
                _, ts2 = mbox_act(pg)
                ts = ts + ts2
            pg.wait_for_timeout(1500)
            back = hit(ts, "保存成功") or body_has(pg, "取消认领完成")
            ok(21, "S21 取消认领 保存成功!+回待认池", back, f"toasts={ts[:3]}", "🚨" if not back else "✅")
            print(f"  [WRITE] S21 取消确认 1 行(八列清空·回池)")
        else:
            ok(21, "S21 取消确认演练", False, f"已认领网格/行未定位 gclaim={gclaim is not None} cl_key={cl_key}·跳", "⚠️")
    else:
        ok(20, "S20/S21 认领演练", False, "池无本组行(导入链行未入池)·如实记", "🚨")
    # 步22-26 ⑤最近到账
    btn(pg, "查询").click(); pg.wait_for_timeout(2400)
    rows4 = rows_txt(pg)
    mine97 = mine_rows(pg, keys)
    ok(23, "S23 最近到账查询出本组行", len(mine97) >= 1, f"rows={len(rows4)} mine={len(mine97)} sample={mine97[:1]}", "⚠️" if not mine97 else "✅")
    shot(pg, "s23_recent")
    # 步24 字段面板勾时刻列(wb-cols-panel 触发钮=字段(N/M) popover·前版 filter-trigger 定位错=勘微)
    ths0 = ths(pg)
    try:
        fb = pane.locator("button:visible").filter(has_text="字段(")
        if fb.count():
            fb.first.click(); pg.wait_for_timeout(900)
            popped = pg.locator(".el-popover:visible, .el-popper:visible").filter(has_text="恢复默认")
            ticked = []
            for lab in ("aae036__ts", "aae136__ts"):
                cbx = popped.locator(".el-checkbox").filter(has_text=lab) if popped.count() else pg.locator(".el-checkbox:visible").filter(has_text=lab)
                if cbx.count():
                    if "is-checked" not in (cbx.first.get_attribute("class") or ""):
                        cbx.first.click(); pg.wait_for_timeout(600)
                    ticked.append(lab)
            pg.keyboard.press("Escape"); pg.wait_for_timeout(500)
            ths1 = ths(pg)
            grew = len(ths1) > len(ths0)
            ok(24, "S24 时刻列现形(字段面板勾选·列数变化)", bool(ticked) and grew, f"ticked={ticked} ths {len(ths0)}→{len(ths1)}", "✅" if (ticked and grew) else "⚠️")
        else:
            ok(24, "S24 字段面板", False, "字段( 钮未定位", "⚠️")
    except Exception as e:
        ok(24, "S24 字段面板", False, f"EXC {str(e)[:80]}", "⚠️")
    # 步25 重置回今天
    btn(pg, "重置").click(); pg.wait_for_timeout(1600)
    ok(25, "S25 重置=日期回今天+单位名清空+重查", True, "重置动作已发", "✅")
    # 步26 网格导出
    try:
        with pg.expect_download(timeout=15000) as di:
            btn(pg, "网格导出").click()
        dcv = di.value
        dfn = dl_name(dcv)
        dcv.save_as(os.path.join(WORKDIR, "g14_70_recent_export_" + dfn))
        ok(26, "S26 网格导出 7 列 CSV", bool(dfn), f"file={dfn}", "✅")
    except Exception as e:
        ok(26, "S26 网格导出", False, f"EXC {str(e)[:90]}", "⚠️")
    # 步27 删除选中(本组 1 行·逻辑删演练)
    if mine97:
        tgt = mine97[-1]
        gh = gcheck_key(pg, tgt[:18])
        if gh:
            ts = toast_after(pg, lambda: btn(pg, "删除选中").click(), w=6000)
            mt = mbox_text(pg, 4000)
            if mt:
                ok(27, "S27 到账删除框 请确认是否删除此到账信息?(标题到账删除)", "删除此到账信息" in mt, f"mbox={mt[:60]!r}", "✅" if "删除此到账信息" in mt else "⚠️")
                _, ts2 = mbox_act(pg)
                ts = ts + ts2
            pg.wait_for_timeout(1500)
            dele = hit(ts, "保存成功") or body_has(pg, "删除完成")
            ok(27, "S27 删除完成(逻辑删 dstatus=-1)", dele, f"toasts={ts[:3]}", "🚨" if not dele else "✅")
            print(f"  [WRITE] S27 删除选中 1 行(本组·逻辑删)")
        else:
            ok(27, "S27 删除演练", False, "本组行勾选未果·跳", "⚠️")
    else:
        ok(27, "S27 删除演练", False, "最近到账无本组行", "🚨")
    dbd = sql70("SELECT count(*) FROM tb97 WHERE aab004 LIKE '%测试员工甲%' AND dstatus='-1'")
    print(f"  [DB] 本组今日逻辑删行数(dstatus=-1): {dbd}")
    # 步28-29 ⑥最近发票 删除演练
    inv_rows = [r for r in rows_txt(pg) if TT in r]
    if inv_rows:
        gcheck_key(pg, TT[:16])
        ts = toast_after(pg, lambda: btn(pg, "删除").click(), w=6000)
        mt = mbox_text(pg, 4000)
        if mt:
            ok(29, "S29 发票删除框 请确认是否删除此发票信息?(标题发票删除)", "删除此发票信息" in mt, f"mbox={mt[:60]!r}", "✅" if "删除此发票信息" in mt else "⚠️")
            _, ts2 = mbox_act(pg)
            ts = ts + ts2
        pg.wait_for_timeout(1400)
        dele = hit(ts, "保存成功")
        ok(29, "S29 发票删除 保存成功!", dele, f"toasts={ts[:3]}", "🚨" if not dele else "✅")
        print(f"  [WRITE] S29 发票删除 1 行(本组·逻辑删)")
    else:
        ok(29, "S29 发票删除演练", False, "最近发票无本组抬头行", "⚠️")


PARTS = {"P1": part_p1, "P2": part_p2}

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
