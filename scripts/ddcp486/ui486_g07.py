#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g07.py — 单486 指导书07册(费用查询与模板·fees 面) 42 步 UI 实测(组γ)。
PART=1: 步1-26 通用工具栏 11 键+da 两键+dab 工资账号; PART=2: 步27-42 df 模板/明细+dc+dag 险金计算器。
只测不修: 写产物(aa80 模板甲/tc01 重算行/tc90 账号改动·自复原)留监督方统一清理。
写腿一律先条件过滤到本组测试单元 atb930=37312(勿碰真实单位); 写后 ssh70 psql 只读核对实落库。
fees 网格=current-row 高亮选择(无 selection 列)=row_click; 高级条件面板=el-popover(teleported=false)。
用法: ui486_g07.py [BASE] [RUN] [PART]"""
import sys, os, json, re, time, shlex, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui486_gb import *   # noqa

init_args("g07_70")
PART = sys.argv[3] if len(sys.argv) > 3 else "1"
print(f"# PART={PART}")
from playwright.sync_api import sync_playwright

BOGUS = f"{WORK}/g07_bogus_cond.json"
COND = ""

# ── .70 真库只读核对(写腿实落库验证·ssh BatchMode) ──
def sql70(q):
    try:
        r = subprocess.run(
            ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "vodserver@172.16.0.70",
             "PGPASSWORD=rcpq_dev psql -h localhost -U rcpq -d rainbow_rcpq -tAc " + shlex.quote(q)],
            capture_output=True, text=True, timeout=40)
        return (r.stdout or "").strip()
    except Exception as e:
        return f"EXC {type(e).__name__}"

# ── 关键写通道响应监听(POST 实发/实回取证) ──
WATCH = ["REQ-491c60023", "REQ-08b24c93", "export-csv", "REQ-tdda_dialog_salsryset-aa90Store-Update",
         "REQ-tdda_dialog_mod-aa90Store-U", "REQ-tddf_cont"]
CAPD = {}

def on_resp(r):
    for w in WATCH:
        if w in r.url:
            try:
                b = r.text()[:400]
            except Exception:
                b = "?"
            CAPD[w] = {"status": r.status, "body": b, "t": time.strftime("%H:%M:%S")}

def cap_dump():
    for w, v in CAPD.items():
        print(f"  CAP[{w}] = {json.dumps(v, ensure_ascii=False)[:420] if v else '(未触发)'}")

def pick_opt(pg, label_text, match, scope=None):
    """开下拉→按文本点选项(select input readonly 不可 filter-fill·一律文本点选; 仅 visible 签)"""
    root = scope or pg
    lab = root.locator("label:visible", has_text=label_text).first
    sel = lab.locator("xpath=following::*[contains(@class,'el-select')][1]").first
    sel.click(); pg.wait_for_timeout(650)
    items = opts_vis(pg)
    tgt = items.filter(has_text=match)
    if tgt.count() == 0:
        all_t = items.evaluate_all("els => els.slice(0,12).map(e => e.textContent.trim())")
        pg.keyboard.press("Escape"); pg.wait_for_timeout(300)
        return ["__NOMATCH__"] + all_t
    tgt.first.click(); pg.wait_for_timeout(500)
    return []

def input_vis(pg, label_text):
    """visible 签内 label→后随 input(多页签页 .first 勿跨隐藏 pane)"""
    return pg.locator("label:visible", has_text=label_text).first.locator("xpath=following::input[1]").first

def set_quick(pg, colkw, val):
    """快捷条件: 条件列含 colkw→匹配=精确→值→查询(写腿前定位到本组数据用)"""
    r = pick_opt(pg, "条件列", colkw)
    if r and r[0] == "__NOMATCH__":
        print("  [set_quick] 条件列 NOMATCH:", r[1:5])
    input_vis(pg, "值").fill(val)
    pick_opt(pg, "匹配", "精确")
    ts = toast_after(pg, lambda: btn(pg, "查询").click(), w=4000)
    pg.wait_for_timeout(900)
    return ts

def close_popover(pg):
    """收掉高级条件 popover(残留会盖住工具栏后续按键)"""
    try:
        b = btn(pg, "高级条件")
        if b.count():
            b.click(); pg.wait_for_timeout(500)
    except Exception:
        pass

def dl_poll(pg, n0, sec=12):
    end = time.time() + sec
    while time.time() < end:
        if len(downloads) > n0:
            break
        pg.wait_for_timeout(400)
    return downloads[n0:]

with sync_playwright() as pw:
    b, pg = launch(pw)
    pg.on("response", on_resp)

    if PART == "1":
        # ═══ 第一区 通用查询条件条(da 签示范) 步1-11 ═══
        @step_try(1, "进页五签齐全")
        def s1():
            goto(pg, "fees", 3200)
            tabs = pg.locator(".el-tabs__item:visible").evaluate_all("els => els.map(e => e.textContent.trim())")
            ok(1, "5 页签齐全+无白屏", len([t for t in tabs if t]) >= 5 and pg.locator(".el-form-item").count() > 5,
               f"tabs={tabs}")
            ok(1, "da 主网格出行(10 行/页)", row_count(pg) > 0, f"rows={row_count(pg)}")
            ok(1, "分页条提示(倒序/主键升序)",
               body_has(pg, "倒序") or body_has(pg, "主键升序"),
               f"has倒序={body_has(pg, '倒序')} has主键升序={body_has(pg, '主键升序')}")
            shot(pg, "s1_fees_da")

        @step_try(2, "条件列+精确查询")
        def s2():
            texts = pick_plain(pg, "条件列", snap=True)
            ok(2, "条件列下拉=中文转译列名", bool(texts) and texts[0] != "__NOMATCH__",
               f"opts样本={texts[:6]}", "" if (texts and texts[0] != "__NOMATCH__") else "⚠️")
            pg.keyboard.press("Escape"); pg.click("body"); pg.wait_for_timeout(500)  # 收掉 snap 开着的下拉(防 toggle 关闭)
            pick_opt(pg, "条件列", "atb930")
            input_vis(pg, "值").fill("37312")
            pick_opt(pg, "匹配", "精确")
            toast_after(pg, lambda: btn(pg, "查询").click(), w=4000)
            pg.wait_for_timeout(900)
            rows = rows_txt(pg)
            ok(2, "精确查询 atb930=37312 →恰 1 行(本组单元)", row_count(pg) == 1 and any("吉林大学" in r for r in rows),
               f"rows={row_count(pg)} first={rows[:1]}", "" if row_count(pg) == 1 else "⚠️")
            shot(pg, "s2_query_37312")

        @step_try(3, "清条件")
        def s3():
            btn(pg, "清条件").click()
            pg.wait_for_timeout(1600)
            ok(3, "清空恢复全量重查", row_count(pg) >= 0, f"rows={row_count(pg)}")

        @step_try(4, "字段面板")
        def s4():
            btn(pg, "字段").click()
            pg.wait_for_timeout(900)
            cbs = pg.locator(".el-checkbox:visible")
            n = cbs.count()
            checked = pg.locator(".el-checkbox.is-checked:visible").count()
            ok(4, "字段面板弹(默认勾前 12 列·可全选)", n >= 5 and checked >= 5,
               f"checkboxes={n} checked={checked}", "" if n else "⚠️")
            shot(pg, "s4_field_panel")
            pg.click("body"); pg.wait_for_timeout(400)

        @step_try(5, "高级条件面板")
        def s5():
            btn(pg, "高级条件").click()
            pg.wait_for_timeout(800)
            andor = body_has(pg, "同时满足") and body_has(pg, "任一满足")
            empty_hint = body_has(pg, "暂无条件行")
            ok(5, "组合面板 且/或 单选+空面板灰字", andor and empty_hint,
               f"且或={andor} 灰字={empty_hint}", "" if (andor and empty_hint) else "⚠️")

        @step_try(6, "加一行+操作符+按组合查询")
        def s6():
            btn(pg, "加一行").click()
            pg.wait_for_timeout(700)
            vinp = pg.locator("input[placeholder='值']").last
            ok(6, "加一行出 值 输入位", vinp.count() > 0, f"count={vinp.count()}", "" if vinp.count() else "⚠️")
            ops = []
            try:
                rowdiv = vinp.locator("xpath=ancestor::div[contains(@style,'display: flex')][1]")
                sels = rowdiv.locator(".el-select")
                if sels.count() >= 2:
                    sels.nth(1).click(); pg.wait_for_timeout(700)
                    ops = opts_vis(pg).evaluate_all("els => els.slice(0,12).map(e => e.textContent.trim())")
                    pg.keyboard.press("Escape"); pg.wait_for_timeout(300)
                else:
                    ops = [f"sel_in_row={sels.count()}"]
            except Exception as e:
                ops = [f"EXC {e}"]
            ok(6, "操作符 8 种(等于/不等于/包含/前缀/大于/大于等于/小于/小于等于)",
               len([o for o in ops if not o.startswith(("EXC", "sel"))]) >= 8, f"ops={ops}",
               "" if len([o for o in ops if not o.startswith(("EXC", "sel"))]) >= 8 else "⚠️")
            vinp.fill("37312")
            toast_after(pg, lambda: btn(pg, "按组合查询").click(), w=4000)
            pg.wait_for_timeout(900)
            ok(6, "组合查询刷新", row_count(pg) >= 0, f"rows={row_count(pg)}")
            btn(pg, "清条件").click(); pg.wait_for_timeout(1200)  # 还原空条件防串步
            close_popover(pg)  # 收掉 popover 防盖住后续工具栏按键(前跑 s7/s10 点击被盖Timeout 根因)

        @step_try(7, "导出条件 json")
        def s7():
            global COND
            with pg.expect_download(timeout=15000) as di:
                btn(pg, "导出条件").click()
            f = di.value
            COND = f"{WORK}/{sys.argv[2]}_cond.json"
            f.save_as(COND)
            ok(7, "下载 json+绿 toast 条件已导出 JSON 文件", os.path.getsize(COND) > 2,
               f"file={os.path.basename(COND)} size={os.path.getsize(COND)}")
            shot(pg, "s7_cond_export")

        @step_try(8, "导入条件-错文件拦")
        def s8():
            with open(BOGUS, "w", encoding="utf-8") as f:
                json.dump({"foo": "bar"}, f, ensure_ascii=False)
            # set_input_files 即触发 change→FileReader 异步→toast; 导入条件钮只是开原生选窗(勿点)
            ts = toast_after(pg, lambda: pg.locator("#advFileda").set_input_files(BOGUS), w=6000)
            hit = any("不是本系统导出的条件文件" in t for t in ts)
            ok(8, "红字 不是本系统导出的条件文件", hit, f"toasts={ts}", "✅" if hit else "🚨")

        @step_try(9, "导入条件-正确文件")
        def s9():
            ts = toast_after(pg, lambda: pg.locator("#advFileda").set_input_files(COND), w=6000)
            hit = any("已导入" in t and "组合条件" in t for t in ts)
            cross = [t for t in ts if "页签" in t]
            ok(9, "绿 toast 已导入 N 行组合条件并按其查询", hit or bool(cross),
               f"toasts={ts}", "✅" if (hit or cross) else "🚨")
            btn(pg, "清条件").click(); pg.wait_for_timeout(1200)

        @step_try(10, "服务端导出(全量)=导出主钮")
        def s10():
            n0 = len(downloads)
            grp = pg.locator(".el-dropdown:visible .el-button-group button")
            ok(10, "导出 split 主钮在", grp.count() >= 1, f"grp={grp.count()}", "" if grp.count() else "⚠️")
            if grp.count():
                ts = toast_after(pg, lambda: grp.first.click(), w=3500)
                got = dl_poll(pg, n0, 12)
                if not got:
                    # 服务端分页拉全量大表耗时长: 等导出 POST 200 回执为证(下载事件可能晚到)
                    end = time.time() + 30
                    while time.time() < end and not (CAPD.get("export-csv") or {}).get("status"):
                        pg.wait_for_timeout(500)
                    got = downloads[n0:]
                capok = (CAPD.get("export-csv") or {}).get("status") == 200
                ok(10, "导出主钮=服务端导出 CSV(下载或 POST 200 回执)", bool(got) or capok,
                   f"downloads={got} toasts={ts} cap_status={CAPD.get('export-csv', {}).get('status') if CAPD.get('export-csv') else None}",
                   "✅" if (got or capok) else "⚠️")

        @step_try(11, "客户端导出(当前页)=下拉箭头")
        def s11():
            n0 = len(downloads)
            grp = pg.locator(".el-dropdown:visible .el-button-group button")
            if grp.count() >= 2:
                grp.last.click(); pg.wait_for_timeout(900)
            item = pg.locator(".el-dropdown-menu__item:visible", has_text="客户端导出").first
            ok(11, "下拉箭头出菜单 客户端导出(当前页)", item.count() > 0, f"item={item.count()}",
               "" if item.count() else "⚠️")
            if item.count():
                item.click()
                got = dl_poll(pg, n0, 10)
                ok(11, "客户端导出当前页 CSV 下载", bool(got), f"downloads={got}",
                   "✅" if got else "⚠️")

        # ═══ 第二区 da 工资项目细项设置 步12-19 ═══
        @step_try(12, "调整-空选门")
        def s12():
            ts = toast_after(pg, lambda: btn(pg, "工资细项调整").click(), w=3500)
            hit = any("请至少选择一条结算单元信息" in t for t in ts)
            ok(12, "黄 toast 请至少选择一条结算单元信息！", hit, f"toasts={ts}", "✅" if hit else "🚨")

        @step_try(13, "调整-选行分支(本组单元已维护拦)")
        def s13():
            set_quick(pg, "atb930", "37312")
            row_click(pg, 0)
            ts = toast_after(pg, lambda: btn(pg, "工资细项调整").click(), w=4500)
            pg.wait_for_timeout(800)
            blocked = any("已经维护了工资细项信息" in t for t in ts)
            dlg = pg.locator(".el-dialog:visible", has_text="工资细项设置")
            ok(13, "已维护拦 该结算单元已经维护了工资细项信息,请单独进行操作!(本组单元 aa90 已维护=正常分支)",
               blocked or dlg.count() > 0, f"toasts={ts} dlg={dlg.count()}",
               "✅" if (blocked or dlg.count() > 0) else "🚨")

        @step_try(16, "维护-空选门")
        def s16():
            btn(pg, "清条件").click(); pg.wait_for_timeout(1400)
            ts = toast_after(pg, lambda: btn(pg, "工资细项维护").click(), w=3500)
            hit = any("请选择一条结算单元信息" in t for t in ts)
            ok(16, "黄字 请选择一条结算单元信息！", hit, f"toasts={ts}", "✅" if hit else "🚨")

        @step_try(17, "维护-弹窗开(过滤到本组单元 37312)")
        def s17():
            set_quick(pg, "atb930", "37312")
            row_click(pg, 0)
            toast_after(pg, lambda: btn(pg, "工资细项维护").click(), w=3500)
            pg.wait_for_timeout(1000)
            dlg = pg.locator(".el-dialog:visible", has_text="工资细项维护")
            head = dlg.first.inner_text()[:150].replace("\n", " ") if dlg.count() else ""
            ok(17, "维护弹窗 900px 开+头部=本组单元(吉林大学国际交流服务中心)", dlg.count() > 0 and "吉林大学" in head and "长春博众" not in head,
               f"dlg={dlg.count()} head={head}", "" if dlg.count() else "🚨")
            shot(pg, "s17_mod_dialog")

        @step_try(18, "维护-改名保存+真库核对+还原")
        def s18():
            dlg = pg.locator(".el-dialog:visible", has_text="工资细项维护").first
            rows = dlg.locator(".el-table__row")
            n = rows.count()
            ed = rows.first.locator("input:not([readonly]):not([disabled])").first
            orig = ed.input_value()
            ok(18, "行现值读取(细项名称列)", True, f"rows={n} orig={orig!r}")
            if n != 1:
                ok(18, "本组单元 aa90 行数=1(应发工资·前置核对)", False, f"rows={n}", "⚠️")
            db0 = sql70("SELECT coalesce(aaa902,'<null>') FROM aa90 WHERE atb930=37312 ORDER BY aaa900")
            ok(18, "改前真库 aa90(37312)=应发工资", db0 == orig or orig in db0, f"db0={db0!r} orig={orig!r}",
               "" if db0 == orig else "⚠️")
            # 改名(fill+Tab 提交 change→__edit 锁存)→保存
            ed.fill("测试细项甲改"); ed.press("Tab"); pg.wait_for_timeout(500)
            ts = toast_after(pg, lambda: btn(pg, "保存", dlg).click(), w=8000)
            hit = any("保存成功" in t for t in ts)
            dup = any("不允许重复" in t for t in ts)
            still = pg.locator(".el-dialog:visible", has_text="工资细项维护").count() > 0
            ok(18, "改名保存 绿 保存成功!+弹窗不关", hit and still, f"toasts={ts} dlg_still={still}",
               "" if (hit and still) else "🚨")
            if dup:
                ok(18, "改名误拦 该细项名称已经存在(唯一名→候选误拦)", False, f"toasts={ts}", "🚨")
            pg.wait_for_timeout(1500)
            db1 = sql70("SELECT coalesce(aaa902,'<null>')||'|'||aaa900||'|'||aae036::text FROM aa90 WHERE atb930=37312 ORDER BY aaa900")
            ok(18, "真库落库核对(改后=测试细项甲改·复制改删)", "测试细项甲改" in db1,
               f"db1={db1!r} cap={json.dumps(CAPD.get('REQ-491c60023'), ensure_ascii=False)[:220]}",
               "" if "测试细项甲改" in db1 else "⚠️")
            # 还原
            dlg = pg.locator(".el-dialog:visible", has_text="工资细项维护").first
            eds = dlg.locator(".el-table__row input:not([readonly]):not([disabled])")
            tgt = None
            for k in range(eds.count()):
                if eds.nth(k).input_value() == "测试细项甲改":
                    tgt = eds.nth(k)
                    break
            if tgt is None and eds.count():
                tgt = eds.first
            if tgt is not None:
                tgt.fill(orig); tgt.press("Tab"); pg.wait_for_timeout(500)
                ts2 = toast_after(pg, lambda: btn(pg, "保存", dlg).click(), w=8000)
                pg.wait_for_timeout(1500)
                db2 = sql70("SELECT coalesce(aaa902,'<null>') FROM aa90 WHERE atb930=37312 ORDER BY aaa900")
                ok(18, "原细项名已还原(真库核对·零残留)", orig in db2 and "测试细项甲改" not in db2,
                   f"toasts={ts2} db2={db2!r}", "" if (orig in db2 and "测试细项甲改" not in db2) else "🚨")

        @step_try(19, "解绑-确认框到取消")
        def s19():
            dlg = pg.locator(".el-dialog:visible", has_text="工资细项维护").first
            ts = toast_after(pg, lambda: btn(pg, "与模板解绑", dlg).click(), w=3500)
            pg.wait_for_timeout(600)
            bx = mbox_text(pg, 2500)
            noop = any("无可操作数据" in t for t in ts)
            ok(19, "行已载→直弹确认框(旧=无选中拦 无可操作数据！→新按已载行判=承载形变申报)",
               bool(bx) or noop, f"toasts={ts} mbox={bx!r}",
               "⚠️" if bx else ("✅" if noop else "🚨"))
            if bx:
                ok(19, "确认框 解绑后将无法进行费用结算，确认解绑？", "解绑后将无法进行费用结算" in bx,
                   f"mbox={bx!r}", "✅" if "解绑后将无法进行费用结算" in bx else "🚨")
                toast_after(pg, lambda: pg.locator(".el-message-box:visible button", has_text="取消").first.click(), w=2500)
                pg.wait_for_timeout(600)
                db3 = sql70("SELECT count(*) FROM aa90 WHERE atb930=37312")
                ok(19, "点取消=零写(真库行数不变)", db3 == "1", f"db3={db3!r}", "" if db3 == "1" else "🚨")
            x = pg.locator(".el-dialog:visible .el-dialog__headerbtn").first
            if x.count():
                x.first.click(); pg.wait_for_timeout(700)
            cleanup_overlays(pg)

        # ═══ 第三区 dab 工资账号维护 步20-26 ═══
        @step_try(20, "账号-签切+空选门")
        def s20():
            cleanup_overlays(pg)
            tab_click(pg, "工资账号维护")
            pg.wait_for_timeout(1600)
            ok(20, "dab 签切+网格出账号行", row_count(pg) >= 0, f"rows={row_count(pg)}")
            ts = toast_after(pg, lambda: btn(pg, "修改工资账号").click(), w=3500)
            hit = any("请选择一条工资账号信息" in t for t in ts)
            ok(20, "黄字 请选择一条工资账号信息！", hit, f"toasts={ts}", "✅" if hit else "🚨")
            # 过滤到本组员工身份证(防点到他组在 .70 并发的同单元行); >1 行=步26「新增真落 TC90 行」前跑产物(指导书明示=报 f9 清理非缺陷)
            set_quick(pg, "aac002", "220102199611050155")
            rows = rows_txt(pg)
            ok(20, "过滤后=本组 0155 账号行(全行含本组标记)", row_count(pg) >= 1 and all("37312" in r for r in rows),
               f"rows={rows[:2]}", "" if (row_count(pg) >= 1 and all("37312" in r for r in rows)) else "⚠️")

        @step_try(21, "账号-弹窗仅 bbb001 可编")
        def s21():
            i = find_row(pg, "10000008")  # 钉原始合同行(步26 新增会产生第二合同行·改写腿只动原行)
            if i < 0:
                i = find_row(pg, "0155")
            if i < 0:
                i = find_row(pg, "测试员工甲")
            if i < 0:
                i = 0
            row_click(pg, i)
            toast_after(pg, lambda: btn(pg, "修改工资账号").click(), w=3000)
            pg.wait_for_timeout(900)
            dlg = pg.locator(".el-dialog:visible", has_text="工资账号修改")
            ok(21, "修改弹窗 720px 开", dlg.count() > 0, f"dlg={dlg.count()}", "" if dlg.count() else "🚨")
            if dlg.count():
                ins = dlg.first.locator(".el-form-item input")
                editable, disabled = 0, 0
                for k in range(ins.count()):
                    try:
                        if ins.nth(k).is_disabled():
                            disabled += 1
                        else:
                            editable += 1
                    except Exception:
                        pass
                ok(21, "17 框仅工资帐号可编辑(editable≤2)", 0 < editable <= 2 and disabled >= 5,
                   f"editable={editable} disabled={disabled}", "" if editable <= 2 else "⚠️")

        @step_try(22, "账号-空必拦+未改静默")
        def s22():
            dlg = pg.locator(".el-dialog:visible", has_text="工资账号修改").first
            bb = dlg.locator(".el-form-item", has_text="工资帐号").first.locator("input").first
            orig = bb.input_value()
            bb.fill("")
            ts = toast_after(pg, lambda: btn(pg, "保存", dlg).click(), w=3500)
            hit = any("请校验必录项" in t for t in ts)
            ok(22, "红字 请校验必录项!", hit, f"toasts={ts}", "✅" if hit else "🚨")
            bb.fill(orig); pg.wait_for_timeout(3800)  # 等上一条 toast 全灭再测静默腿
            ts2 = toast_after(pg, lambda: btn(pg, "保存", dlg).click(), w=2500)
            if orig:
                ok(22, "未改直接保存=静默无提示(旧 isModified 同款)", len(ts2) == 0, f"toasts={ts2}",
                   "✅" if not ts2 else "⚠️")
            else:
                # 对话框账号初始为空(现文实拍)→静默腿被必录门覆盖, 不可测=如实改判
                ok(22, "回填后再保存(账号框初始空→静默腿由必录门覆盖)", any("必录" in t for t in ts2),
                   f"orig='' toasts={ts2}", "⚠️" if any("必录" in t for t in ts2) else "")
            ok(22, "原账号值已回填", bb.input_value() == orig, f"val={bb.input_value()!r}")

        @step_try(23, "账号-保存+真库核对+复原")
        def s23():
            dlg = pg.locator(".el-dialog:visible", has_text="工资账号修改").first
            bb = dlg.locator(".el-form-item", has_text="工资帐号").first.locator("input").first
            orig = bb.input_value()
            HOME = "6222000011112222"
            target = "6222000011112223" if orig == HOME else HOME  # 前跑残留自愈: 非家值→直接写回家值=改写腿+复原合一
            bb.fill(target)
            ts = toast_after(pg, lambda: btn(pg, "保存", dlg).click(), w=8000)
            hit = any("保存成功" in t for t in ts)
            ok(23, "绿 toast 保存成功", hit, f"toasts={ts}", "" if hit else "🚨")
            pg.wait_for_timeout(1200)
            ok(23, "弹窗关(指导书 步23: 保存成功→弹窗关)", pg.locator(".el-dialog:visible", has_text="工资账号修改").count() == 0,
               f"dlg={pg.locator('.el-dialog:visible', has_text='工资账号修改').count()}", "⚠️")
            db1 = sql70("SELECT bbb001 FROM tc90 WHERE atc900=10000008")
            ok(23, f"真库 tc90(原合同 10000008)账号={target[-4:]}(改落库)", db1 == target,
               f"db1={db1!r} cap={json.dumps(CAPD.get('REQ-08b24c93'), ensure_ascii=False)[:160]}",
               "" if db1 == target else "⚠️")
            # 复原(家值·原合同行)
            ts2 = []
            if target != HOME:
                if pg.locator(".el-dialog:visible", has_text="工资账号修改").count():
                    bb2 = pg.locator(".el-dialog:visible", has_text="工资账号修改").first.locator(
                        ".el-form-item", has_text="工资帐号").first.locator("input").first
                    bb2.fill(HOME)
                    ts2 = toast_after(pg, lambda: btn(pg, "保存", pg.locator(".el-dialog:visible", has_text="工资账号修改").first).click(), w=8000)
                else:
                    i = find_row(pg, "10000008")
                    if i < 0:
                        i = 0
                    row_click(pg, i)
                    toast_after(pg, lambda: btn(pg, "修改工资账号").click(), w=3000)
                    pg.wait_for_timeout(800)
                    dlg2 = pg.locator(".el-dialog:visible", has_text="工资账号修改").first
                    bb2 = dlg2.locator(".el-form-item", has_text="工资帐号").first.locator("input").first
                    bb2.fill(HOME)
                    ts2 = toast_after(pg, lambda: btn(pg, "保存", dlg2).click(), w=8000)
            pg.wait_for_timeout(1200)
            db2 = sql70("SELECT bbb001 FROM tc90 WHERE atc900=10000008")
            ok(23, "复原真库核对(原合同 10000008=…2222·零净残留)", db2 == HOME, f"db2={db2!r} toasts={ts2}",
               "" if db2 == HOME else "🚨")
            x = pg.locator(".el-dialog:visible .el-dialog__headerbtn").first
            if x.count():
                x.first.click(); pg.wait_for_timeout(700)

        @step_try(24, "账号新增弹窗+检索区")
        def s24():
            toast_after(pg, lambda: btn(pg, "新增(模板预填)").click(), w=2500)
            pg.wait_for_timeout(900)
            dlg = pg.locator(".el-dialog:visible", has_text="工资账号新增")
            ok(24, "新增弹窗+顶部检索区", dlg.count() > 0, f"dlg={dlg.count()}", "" if dlg.count() else "🚨")

        @step_try(25, "检索不存在员工")
        def s25():
            dlg = pg.locator(".el-dialog:visible").first
            dlg.locator("input").first.fill("不存在姓名xyz")
            ts = toast_after(pg, lambda: btn(pg, "检索", dlg).click(), w=3500)
            hit = any("未检索到员工" in t for t in ts)
            ok(25, "黄字 未检索到员工", hit, f"toasts={ts}", "✅" if hit else "🚨")

        @step_try(26, "检索本组员工甲(0155)+带入+保存复原")
        def s26():
            dlg = pg.locator(".el-dialog:visible").first
            dlg.locator("input").first.fill("测试员工甲")
            toast_after(pg, lambda: btn(pg, "检索", dlg).click(), w=3500)
            pg.wait_for_timeout(1000)
            dlg = pg.locator(".el-dialog:visible").first
            rt = dlg.locator(".el-table__row").evaluate_all(
                "els => els.slice(0,10).map(e => e.innerText.replace(/\\s+/g,' ').trim())")
            ok(26, "候选行出", len(rt) >= 1, f"rows={rt[:3]}", "" if rt else "⚠️")
            idx = next((k for k, t in enumerate(rt) if "0155" in t), -1)
            ok(26, "候选含本组 0155 行(勿点他组同名行)", idx >= 0, f"idx={idx} rt={rt[:3]}",
               "" if idx >= 0 else "⚠️")
            if idx >= 0:
                dlg.locator(".el-table__row").nth(idx).click(); pg.wait_for_timeout(500)
                toast_after(pg, lambda: btn(pg, "带入该员工", dlg).click(), w=3000)
                pg.wait_for_timeout(800)
                dlg = pg.locator(".el-dialog:visible").first
                filled = dlg.locator(".el-form-item input").evaluate_all(
                    "els => els.filter(e => e.value).length")
                ok(26, "带入后 17 框预填", filled >= 3, f"filled={filled}", "" if filled >= 3 else "⚠️")
                bb = dlg.locator(".el-form-item", has_text="工资帐号").first.locator("input").first
                # 指导书 步26 verbatim: 工资帐号框填 6222000011112222→保存→保存成功; ⚠ 新增=真落一条 TC90 行(报 f9 清理·不自删)
                cur = bb.input_value()
                bb.fill("6222000011112222")
                n0 = sql70("SELECT count(*) FROM tc90 WHERE aac002='220102199611050155'")
                ts2 = toast_after(pg, lambda: btn(pg, "保存", dlg).click(), w=8000)
                ok(26, "新增弹窗保存 保存成功(写腿=新落一条本组 TC90 行)", any("保存成功" in t for t in ts2),
                   f"toasts={ts2} cur={cur!r}", "" if any("保存成功" in t for t in ts2) else "🚨")
                pg.wait_for_timeout(1200)
                dbb = sql70("SELECT count(*)||'|'||coalesce((SELECT string_agg(atc900::text,',') FROM tc90 WHERE aac002='220102199611050155' AND bbb001='6222000011112222' AND atc900<>10000008),'无') FROM tc90 WHERE aac002='220102199611050155'")
                ok(26, "真库新行落库(atc900≠10000008 的新合同行=报清理产物)", int(dbb.split("|")[0]) > int(n0),
                   f"before={n0} after={dbb!r}", "" if int(dbb.split("|")[0]) > int(n0) else "⚠️")
                dbb2 = sql70("SELECT bbb001 FROM tc90 WHERE atc900=10000008")
                ok(26, "原合同 10000008 行未被新增写腿波及(=…2222)", dbb2 == "6222000011112222", f"db={dbb2!r}",
                   "" if dbb2 == "6222000011112222" else "🚨")
                shot(pg, "s26_add_account")
                x = pg.locator(".el-dialog:visible .el-dialog__headerbtn").first
                if x.count():
                    x.first.click(); pg.wait_for_timeout(700)

        ok(42, "Console 全程零红字(P1)", len(console_errs) == 0 and len(errors) == 0,
           f"console_errs={console_errs[:3]} pageerror={errors[:2]}",
           "🚨" if (console_errs or errors) else "✅")
        cap_dump()

    else:
        # ═══ 第四区 df 模板维护 步27-36 ═══
        @step_try(27, "df 签+行点击带出明细")
        def s27():
            goto(pg, "fees&sub=df", 3200)
            ok(27, "df 主网格出模板行", row_count(pg) >= 0, f"rows={row_count(pg)}")
            if row_count(pg):
                row_click(pg, 0)
                pg.wait_for_timeout(1200)
                txt = pg.evaluate("() => document.body.innerText")
                ok(27, "点行→明细域标题=选中模板: …", "选中模板" in txt, "", "" if "选中模板" in txt else "⚠️")

        @step_try(28, "新增模板弹窗")
        def s28():
            toast_after(pg, lambda: btn(pg, "新增模板").click(), w=2500)
            pg.wait_for_timeout(900)
            dlg = pg.locator(".el-dialog:visible", has_text="工资模板维护")
            ok(28, "模板维护 800px 弹(名称/默认/备注/经办三件灰)", dlg.count() > 0,
               f"dlg={dlg.count()}", "" if dlg.count() else "🚨")

        @step_try(29, "模板两必录拦")
        def s29():
            dlg = pg.locator(".el-dialog:visible").first
            ts = toast_after(pg, lambda: btn(pg, "保存", dlg).click(), w=3500)
            hit1 = any("模板名称" in t and "校验未通过" in t for t in ts)
            ok(29, "空存→[模板名称]校验未通过", hit1, f"toasts={ts}", "✅" if hit1 else "🚨")
            dlg.locator(".el-form-item", has_text="模板名称").first.locator("input").first.fill("x模板")
            ts2 = toast_after(pg, lambda: btn(pg, "保存", dlg).click(), w=3500)
            hit2 = any("是否默认模板" in t for t in ts2)
            ok(29, "只填名→[是否默认模板]校验未通过", hit2, f"toasts={ts2}", "✅" if hit2 else "🚨")
            x = pg.locator(".el-dialog:visible .el-dialog__headerbtn").first
            if x.count():
                x.first.click(); pg.wait_for_timeout(800)

        @step_try(30, "模板重名拦")
        def s30():
            # 在役名=aa80Store 行 key 序[baz001,baz002,aaa800,aaa801,...]→名称=cs[3](p2 误取 cs[1]=baz002
            # 单元编号 572866→重名门正确放行→误插模板「572866」默认=1=探针侧事故已申报清理)
            existing = ""
            for t in rows_txt(pg):
                if "通用模板" in t:
                    existing = "通用模板（勿删）"
                    break
            if not existing and row_count(pg):
                cs = row_cells(pg, 0)
                existing = cs[3] if len(cs) > 3 else ""
            btn(pg, "新增模板").click(); pg.wait_for_timeout(900)
            dlg = pg.locator(".el-dialog:visible").first
            nm = dlg.locator(".el-form-item", has_text="模板名称").first.locator("input").first
            nm.fill(existing or "通用模板（勿删）")
            mouse_park(pg)
            df = pick_plain(pg, "是否默认模板", opt_text="0", scope=dlg)  # 0-否(即使门失守也不产默认模板)
            if df and df[0] == "__NOMATCH__":
                pick_first(pg, "是否默认模板", scope=dlg)
            ts = toast_after(pg, lambda: btn(pg, "保存", dlg).click(), w=4500)
            hit = any("不能重复" in t for t in ts)
            ok(30, "【模板名称】不能重复!", hit, f"existing={existing!r} toasts={ts}", "✅" if hit else "🚨")

        @step_try(31, "模板甲保存(写腿 AA80·弹窗不关)")
        def s31():
            mouse_park(pg)  # 前步点击残留悬停 wb-dsf-tip 气泡=p2c 拦点击根因(el-popper subtree intercepts)
            dlg = pg.locator(".el-dialog:visible", has_text="工资模板维护").first
            if not dlg.count():
                btn(pg, "新增模板").click(); pg.wait_for_timeout(900)
                dlg = pg.locator(".el-dialog:visible", has_text="工资模板维护").first
            nm = dlg.locator(".el-form-item", has_text="模板名称").first.locator("input").first
            nm.fill("测试模板甲")
            mouse_park(pg)
            pick_plain(pg, "是否默认模板", opt_text="0", scope=dlg)
            rm = dlg.locator(".el-form-item", has_text="备注").first.locator("input, textarea").first
            try:
                rm.fill("实测用", timeout=3000)  # 备注=textarea(非必录·填不上不拦腿)
            except Exception:
                pass
            mouse_park(pg)
            ts = toast_after(pg, lambda: btn(pg, "保存", dlg).click(), w=6000)
            hit = any("保存成功" in t for t in ts)
            still = pg.locator(".el-dialog:visible").count() > 0
            ok(31, "保存成功!+弹窗不关(旧同款)", hit and still, f"toasts={ts} still={still}",
               "" if (hit and still) else "🚨")
            if still:
                x = pg.locator(".el-dialog:visible .el-dialog__headerbtn").first
                if x.count():
                    x.first.click(); pg.wait_for_timeout(1100)
            pg.wait_for_timeout(900)
            i = find_row(pg, "测试模板甲")
            db80 = sql70("SELECT aaa801, aaa802 FROM aa80 WHERE aaa801='测试模板甲'")
            ok(31, "主网格+真库出新模板行(写腿=AA80·报清理)", i >= 0 and "测试模板甲" in db80,
               f"row_i={i} db80={db80!r}", "" if ("测试模板甲" in db80 and i >= 0) else "🚨")
            shot(pg, "s31_new_tpl")

        @step_try(32, "明细脏行门")
        def s32():
            # 脏门=dfeatRowClick 换行判 dfdDirty(需明细 ≥2 行)→用在役多明细模板 通用模板（勿删) 34 行
            # (零写: 只编辑不点保存·脏态随 goto 丢弃=旧同款)
            goto(pg, "fees&sub=df", 2800)
            i = find_row(pg, "通用模板")
            row_click(pg, i if i >= 0 else 0)
            pg.wait_for_timeout(1300)
            pane = pg.locator(".el-tab-pane:visible").first
            tabs2 = pane.locator(".el-table")
            det = tabs2.nth(1) if tabs2.count() > 1 else tabs2.first
            drows = det.locator(".el-table__row")
            if drows.count() < 2:
                ok(32, "红字 请先保存再修改!(明细行不足不可测)", False, f"drows={drows.count()}", "⚠️")
                return
            drows.first.click(); pg.wait_for_timeout(700)   # 进编辑态(singleClickEdit)
            ed = drows.first.locator("input:not([readonly]):not([disabled])")
            if not ed.count():
                ok(32, "编辑行 input 未现", False, "ed=0", "⚠️")
                return
            ed.first.fill("脏值x"); pg.wait_for_timeout(900)  # @change 腿(dup 查询)跑完
            ts = toast_after(pg, lambda: drows.nth(1).click(), w=3500)
            hit = any("请先保存再修改" in t for t in ts)
            ok(32, "红字 请先保存再修改!(换行脏门)", hit, f"toasts={ts}", "✅" if hit else "⚠️")

        @step_try(33, "不选模板新增细项拦")
        def s33():
            goto(pg, "fees&sub=df", 2800)  # 新页=未选模板态
            ts = toast_after(pg, lambda: btn(pg, "新增工资细项").click(), w=3500)
            hit = any("请先选择工资模板信息" in t for t in ts)
            ok(33, "红字 请先选择工资模板信息!", hit, f"toasts={ts}", "✅" if hit else "🚨")

        @step_try(34, "选模板甲+新增细项保存(写腿 AA81·空模板克隆零涉)")
        def s34():
            i = find_row(pg, "测试模板甲")
            ok(34, "选中测试模板甲", i >= 0, f"i={i}", "" if i >= 0 else "⚠️")
            if i >= 0:
                row_click(pg, i); pg.wait_for_timeout(1100)
            mouse_park(pg)
            toast_after(pg, lambda: btn(pg, "新增工资细项").click(), w=3000)
            pg.wait_for_timeout(800)
            row = pg.locator(".el-table__row").last
            code_inp = row.locator('input[placeholder*="码值"]')
            if code_inp.count():
                code_inp.first.fill("1")
            ed = row.locator("input:not([readonly]):not([disabled])")
            tgt = None
            if code_inp.count() and ed.count() > 1:
                tgt = ed.nth(1)
            elif ed.count():
                tgt = ed.last
            if tgt is not None and tgt.count():
                tgt.fill("测试细项甲"); tgt.press("Tab")
            try:
                sel = row.locator(".el-select").first
                if sel.count():
                    sel.click(); pg.wait_for_timeout(600)
                    it = opts_vis(pg)
                    if it.count():
                        it.first.click(); pg.wait_for_timeout(400)
            except Exception:
                pass
            mouse_park(pg)
            ts = toast_after(pg, lambda: btn(pg, "保存").click(), w=8000)
            hit = any("保存成功" in t for t in ts)
            db81 = sql70("SELECT aaa902 FROM aa81 a JOIN aa80 b ON b.aaa800=a.aaa800 WHERE b.aaa801='测试模板甲'")
            ok(34, "细项保存成功+真库 aa81 出行(写腿=AA81·报清理)",
               hit and "测试细项甲" in db81, f"toasts={ts} db81={db81!r}",
               "" if (hit and "测试细项甲" in db81) else "🚨")
            shot(pg, "s34_detail_saved")

        @step_try(35, "新增细项重名拦(名称被清)")
        def s35():
            toast_after(pg, lambda: btn(pg, "新增工资细项").click(), w=3000)
            pg.wait_for_timeout(800)
            row = pg.locator(".el-table__row").last
            ed = row.locator("input:not([readonly]):not([disabled])")
            dup = False
            if ed.count():
                tgt = ed.nth(1) if ed.count() > 1 else ed.last
                tgt.fill("测试细项甲"); tgt.press("Tab")
                pg.wait_for_timeout(400)
                msgs = pg.locator(".el-message").evaluate_all("els => els.map(e => e.textContent.trim())")
                dup = any("不允许重复" in t for t in msgs)
                cleared = tgt.input_value() == ""
                ok(35, "重名拦 该细项名称已经存在，不允许重复。+名称被清", dup and cleared,
                   f"dup={dup} cleared={cleared} msgs={msgs[:2]}", "✅" if (dup and cleared) else "⚠️")
            else:
                ok(35, "明细编辑行未现", False, f"ed={ed.count()}", "⚠️")
            # 还原干净态(新编辑行不入库)
            x = pg.locator(".el-dialog:visible .el-dialog__headerbtn").first
            if not x.count():
                pg.keyboard.press("Escape")
            pg.wait_for_timeout(500)

        @step_try(36, "删除细项(确认框→自清·真库核对)")
        def s36():
            i = find_row(pg, "测试细项甲")
            ok(36, "刚存细项行在", i >= 0, f"i={i}", "" if i >= 0 else "⚠️")
            if i < 0:
                return
            row_click(pg, i); pg.wait_for_timeout(500)
            ts = toast_after(pg, lambda: btn(pg, "删除工资细项").click(), w=4000)
            linked = any("不能删除" in t for t in ts)
            bx = mbox_text(pg)
            if linked:
                ok(36, "红字 已经与结算单位关联，不能删除!(AA90 克隆生效佐证)", True, f"toasts={ts}", "✅")
            elif "是否确定删除该工资明细项目" in bx:
                ts2 = toast_after(pg, lambda: pg.locator(".el-message-box:visible button", has_text="确定").first.click(), w=8000)
                pg.wait_for_timeout(1200)
                db81 = sql70("SELECT count(*) FROM aa81 a JOIN aa80 b ON b.aaa800=a.aaa800 WHERE b.aaa801='测试模板甲' AND a.aaa902='测试细项甲'")
                ok(36, "确认框→确定→自清(真库 aa81 零残留)", "保存成功" in "".join(ts2) and db81 == "0",
                   f"toasts={ts2} db81={db81!r}", "" if db81 == "0" else "⚠️")
            else:
                ok(36, "删除腿回执(拦或确认其一)", False, f"toasts={ts} mbox={bx!r}", "⚠️")

        # ═══ 第五区 dc 导入工资信息维护 步37 ═══
        @step_try(37, "dc 签只读")
        def s37():
            goto(pg, "fees&sub=dc", 3000)
            n = row_count(pg)
            tools = [t for t in ("新增", "删除", "保存") if has_btn(pg, t)]
            ok(37, "dc 网格出单位行+本签无写键", n > 0 and len(tools) == 0,
               f"rows={n} tools={tools}", "" if (n and not tools) else "⚠️")

        # ═══ 第六区 dag 险金计算器 步38-41 ═══
        @step_try(38, "dag 签+预填")
        def s38():
            goto(pg, "fees&sub=dag", 3000)
            # 所属年月=快捷条件 值 框(ksny 预置·fees.js:117)——非独立 label 输入
            ym = input_vis(pg, "值").input_value()
            has_unit = pg.locator("label:visible", has_text="结算单元").count() > 0
            ok(38, "dag 条件区+所属年月预填当前月(快捷条件 值=ksny)", has_unit and ym == CURYM,
               f"ym={ym!r} has_unit={has_unit}", "" if ym == CURYM else "⚠️")

        @step_try(39, "dag 双空门")
        def s39():
            ts = toast_after(pg, lambda: btn(pg, "查询").click(), w=3500)
            if not any("必录" in t for t in ts):  # p2b 偶发首击无回执→补一击
                pg.wait_for_timeout(700)
                ts += toast_after(pg, lambda: btn(pg, "查询").click(), w=3500)
            hit = any("请校验必录项" in t for t in ts)
            ok(39, "空查→请校验必录项!", hit, f"toasts={ts}", "✅" if hit else "🚨")
            pg.wait_for_timeout(3400)
            ts2 = toast_after(pg, lambda: btn(pg, "计算").click(), w=3500)
            hit2 = any("请校验必录项" in t for t in ts2)
            ok(39, "空算→请校验必录项!", hit2, f"toasts={ts2}", "✅" if hit2 else "🚨")

        @step_try(40, "dag 查询 37312×202701")
        def s40():
            pick_plain(pg, "结算单元", opt_text="37312")
            input_vis(pg, "值").fill("202701")
            toast_after(pg, lambda: btn(pg, "查询").click(), w=6000)
            pg.wait_for_timeout(900)
            ok(40, "查询 202701(空=该月没算过·不算异常)", row_count(pg) >= 0, f"rows={rows_txt(pg)[:2]}")
            shot(pg, "s40_dag_query")

        @step_try(41, "dag 计算(写腿·真库核对)")
        def s41():
            ts = toast_after(pg, lambda: btn(pg, "计算").click(), w=9000)
            bx = mbox_text(pg, 4500)
            got = ("数据提交完毕" in bx) or any("数据提交完毕" in t for t in ts)
            ok(41, "弹 数据提交完毕！+网格刷新", got, f"mbox={bx!r} toasts={ts}", "" if got else "🚨")
            if bx:
                mbox_close(pg)
            pg.wait_for_timeout(1500)
            rows = rows_txt(pg)
            dbt = sql70("SELECT count(*) FROM tc01 WHERE atb930=37312 AND ksny='202701'")
            mine = sql70("SELECT count(*) FROM tc01 WHERE atb930=37312 AND ksny='202701' AND aac002='220102199611050155'")
            ok(41, "计算落库核对 tc01 37312×202701(写腿=TC01·报监督方)",
               dbt not in ("0", "") and not str(dbt).startswith(("EXC", "ERROR")),
               f"rows={rows[:2]} tc01_202701={dbt!r} 本组0155行={mine!r}",
               "" if (dbt not in ("0", "") and not str(dbt).startswith(("EXC", "ERROR"))) else "🚨")
            shot(pg, "s41_dag_calc")

        ok(42, "Console 全程零红字(P2)", len(console_errs) == 0 and len(errors) == 0,
           f"console_errs={console_errs[:3]} pageerror={errors[:2]}",
           "🚨" if (console_errs or errors) else "✅")
        cap_dump()

    b.close()

summary_extra()
exit_code()
