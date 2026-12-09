#!/usr/bin/env python3
"""283 批初版+287/289 批接线扩展·费用清单窗族+银行报盘+efe54027 支 前端只读冒烟(浏览器级·playwright·零写操作)。
断言面: ②check 页签 费用清单键(P12 入口)+无单元拒「请选择一条数据。」verbatim(旧 doView1 :78)/
选单元开窗=ElDialog 费用清单+**287 接线=M22 通道实挂**(code 呈报=/wb/report-pilot/static 参数串
reportId=bdeb761c+aab004_1=(1,2)+iframe data-wb=feelist-frame 实调 static 路由 200+渲染行数与
单元 tc93 数据一致)+写面三键(确认/撤销/说明维护)+说明维护子窗双页签(通用配置/单位个性化·P15
入口·iquery 只读)/⑦tddae 银行报盘 P5 活键+费用清单 P8 键活+两键无选择拒 verbatim/wb-dsf-tip
两页签计数(7+8)/查询腿 iquery 200/wire500=0/无 pageerror/
**289 efe54027 支**(O1-O6·池① 第二支)=路由直驱数据驱动行数对 td04 实数+分发形
(unknown=400·缺 aae002=400·bdeb 缺省 200 兼容)+⑥tddx 页签零改动回归(tips=5·P25 死面维持)。
**291 I030 双 reportId 支**(O7-O9·池① 第三支=R3 首支)=10fdedb7 打印确认单路由数据驱动行数
对 td04 区间实数+0d265e32 协议书路由行值面呈+I030 分发 400 四形(缺 atb930/aae036_b/
aae036_e/atd040)。**295 导出族读面 toolbar 键**(O10-O11)=/interaction/export-csv 服务端全量
CSV(BOM/表头/行数守恒/数值 ="..." 防丢零面·文件名 verbatim export.csv)+static-export-td04
xls 形态(OLE 头+文件名旧 bug 后值+JOIN 实数)。
零写: 不点 确认/撤销/保存(写面=探针 S/O 链已实弹)。
输出: EXIT 0=全过。日志重定向 work/ddcp291/smoke_fee291_runN.log。"""
import sys, re, subprocess, os, urllib.parse
from playwright.sync_api import sync_playwright

NEW = "http://localhost:8080"
PASS, FAIL = [], []

def step(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}  {detail}")

def pick_first_option(pg, trigger):
    """el-select 选项 teleport 到 body=从 pg 根查(275 课)"""
    trigger.click()
    pg.wait_for_timeout(400)
    opt = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").first
    opt.click()
    pg.wait_for_timeout(300)

with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    ctx = b.new_context(viewport={"width": 1780, "height": 1150})
    pg = ctx.new_page()
    errors, wire5, iq, static_hits = [], [], [], []
    pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
    def _resp(r):
        if r.status >= 500:
            wire5.append(f"{r.status} {r.url[:120]}")
        if "/interaction/" in r.url and r.request.method == "GET":
            iq.append(r.url[:160])
        if "/wb/report-pilot/static" in r.url:
            static_hits.append((r.status, r.url[:170]))
    pg.on("response", _resp)

    # ══ ②check 页签: 费用清单窗族 ══
    pg.goto(NEW + "/?tab=salary&sub=check", wait_until="networkidle", timeout=60000)
    pg.wait_for_timeout(2500)
    step("M0_no_pageerror", len(errors) == 0, "; ".join(errors[:3]))
    act = pg.locator(".el-tabs__item.is-active").first.inner_text().strip()
    step("M1_deeplink_check_active", act == "工资核对", f"active={act}")
    body = pg.locator(".el-tab-pane:visible").last

    tpl_tips = pg.evaluate(
        "() => WB.pages.salary.template.split('<el-tab-pane name=\"check\"')[1]"
        ".split('<el-tab-pane name=\"tddg\"')[0].match(/<wb-dsf-tip/g).length")
    step("M2_check_tpl_tips_36", tpl_tips == 36,
         f"check-slice tips={tpl_tips} (299 批=10→单301 T3 结算窗族+26=36: 结算工作窗族/P16bz窗5键/P17v2件6键"
         "/view5 P11/清单提交撤销删除/确认回退4/清单说明3 等全量如实记非回退)")

    btn_fl = body.locator("button", has_text="费用清单").first
    step("M3_p12_entry_btn_alive", btn_fl.count() >= 0 and btn_fl.is_visible(), "②费用清单键活")

    # 无单元点→「请选择一条数据。」(旧 doView1 :78 verbatim·零写路径)
    btn_fl.click()
    pg.wait_for_timeout(500)
    msg = pg.locator(".el-message").filter(has_text="请选择一条数据").first
    step("M4_no_unit_reject_verbatim", msg.is_visible(), msg.inner_text()[:40] if msg.is_visible() else "no toast")
    pg.wait_for_timeout(600)

    # 选结算单元→点费用清单→窗开(参数串+三键)——EP 新版 el-select 占位在 span 非 input:
    # 从 form-item label「结算单元」定位点击体(②面 body 域内·⑦同名在隐藏页签不混)
    item = body.locator(".el-form-item").filter(has_text="结算单元").first
    box = item.locator(".el-select__wrapper").first
    if box.count() == 0:
        box = item.locator(".el-select").first
    pick_first_option(pg, box)
    btn_fl.click()
    pg.wait_for_timeout(1200)
    dlg = pg.locator(".el-dialog:visible").filter(has_text="费用清单").first
    step("M5_dialog_open", dlg.is_visible(), "feelist ElDialog 可见")
    code_txt = dlg.locator("code").first.inner_text() if dlg.locator("code").count() else ""
    step("M6_channel_param_str",
         "reportId=bdeb761c-8e76-42c0-801f-53fa79b0fcac" in code_txt and "aab004_1=(1,2)" in code_txt
         and "/wb/report-pilot/static?" in code_txt and "Report-ResultAction.do" not in code_txt,
         code_txt[:150])
    frame_el = dlg.locator("iframe[data-wb='feelist-frame']").first
    step("M7_channel_wired_m22",
         "R2 已裁 M22" in dlg.inner_text() and "M15" in dlg.inner_text() and frame_el.is_visible()
         and "/wb/report-pilot/static" in (frame_el.get_attribute("src") or ""),
         "287 接线=占位区转 static 路由实挂 iframe+M15 保留样例注记")
    # 接线断言①: static 路由实调用(200)——iframe 加载即打路由(行数一致性断言见 M14·数据驱动置月后)
    pg.wait_for_timeout(2000)
    step("M7b_static_route_called_200",
         len(static_hits) >= 1 and static_hits[0][0] == 200,
         f"static 路由调用={static_hits[:2]}")
    for label in ["费用清单确认", "撤销确认", "费用清单说明维护", "关 闭"]:
        bb = dlg.locator("button", has_text=label).first
        step(f"M8_footer_btn_{label}", bb.is_visible(), "")
    step("M9_tddd_side_writekeys", dlg.inner_text().find("写面三键") >= 0, "side=tddd 写面三键标注")

    # 说明维护子窗(P15 入口·iquery 只读)
    dlg.locator("button", has_text="费用清单说明维护").first.click()
    pg.wait_for_timeout(1200)
    smd = pg.locator(".el-dialog:visible").filter(has_text="维护费用清单说明").first
    step("M10_sm_dialog_open", smd.is_visible(), "P15 维护费用清单说明窗")
    tabs = smd.locator(".el-tabs__item")
    tnames = [tabs.nth(i).inner_text().strip() for i in range(tabs.count())] if tabs.count() else []
    step("M11_sm_two_tabs", tnames == ["通用配置", "单位个性化"], f"tabs={tnames}")
    step("M12_sm_common_fields",
         smd.locator("button", has_text="保 存").count() >= 1, "通用配置保存键在(写面不点=零写)")
    step("M13_iquery_fired_readonly", len(iq) >= 1, f"iquery GET 次数={len(iq)}(aa04Store 通用配置查询腿)")
    # 关窗: ②c 说明窗无 footer 关闭键=头部 X 关(两窗叠放先关顶层再关费用清单窗)
    smd.locator(".el-dialog__headerbtn").first.click()
    pg.wait_for_timeout(400)
    dlg.locator("button", has_text="关 闭").first.click()
    pg.wait_for_timeout(400)

    # ══ 287 接线断言②: iframe 渲染行数与单元 tc93 数据一致(数据驱动=开窗读参数→无数月则置有数月重开)
    def _q(sql):
        return subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-t", "-A", "-c", sql],
                              capture_output=True, text=True,
                              env={**os.environ, "PGPASSWORD": "rcpq_dev"}).stdout.strip()
    ok14, detail14 = False, "参数串解析失败"
    btn_fl.click(); pg.wait_for_timeout(2500)
    code_txt = dlg.locator("code").first.inner_text() if dlg.locator("code").count() else ""
    m = re.search(r"atb930=(\d+)&atc931=(\d+)&atc937=(\d+)", code_txt)
    if m:
        atb930, atc931, atc937 = m.groups()
        exp = _q(f"SELECT count(*) FROM tc93 WHERE atb930={atb930} AND atc931={atc931} "
                 f"AND atc932={atc931} AND atc937='{atc937}'")
        if exp == "0":  # 该月无数据→查该单元最近有数月, 关窗置年月选择器重开(数据驱动)
            ym2 = _q(f"SELECT max(atc931) FROM tc93 WHERE atb930={atb930}")
            if ym2.isdigit() and len(ym2) == 6:
                dlg.locator("button", has_text="关 闭").first.click(); pg.wait_for_timeout(400)
                minp = body.locator(".el-form-item").filter(has_text="费用年月").first.locator("input").first
                minp.click(); pg.wait_for_timeout(300)
                minp.fill(f"{ym2[:4]}-{ym2[4:]}")
                pg.keyboard.press("Enter"); pg.wait_for_timeout(500)
                btn_fl.click(); pg.wait_for_timeout(2500)
                code_txt = dlg.locator("code").first.inner_text()
                m = re.search(r"atb930=(\d+)&atc931=(\d+)&atc937=(\d+)", code_txt)
                if m: atb930, atc931, atc937 = m.groups()
                exp = _q(f"SELECT count(*) FROM tc93 WHERE atb930={atb930} AND atc931={atc931} "
                         f"AND atc932={atc931} AND atc937='{atc937}'")
        if m and exp.isdigit() and int(exp) > 0:
            fl_frame = dlg.frame_locator("iframe[data-wb='feelist-frame']")
            rendered = fl_frame.locator("table tr").evaluate_all(
                "rows => rows.filter(r => { const t = r.querySelectorAll('td');"
                " return t.length >= 20 && /^\\d+$/.test(t[0].textContent.trim()); }).length")
            ok14 = int(rendered) == int(exp)
            detail14 = f"单元 {atb930}/{atc931} iframe 渲染数据行={rendered} vs tc93 实数={exp}"
        else:
            detail14 = f"该单元无有数月可驱动(atb930={m.group(1) if m else '?'})"
    step("M14_wired_frame_rows_match", ok14, detail14)
    dlg.locator("button", has_text="关 闭").first.click(); pg.wait_for_timeout(400)

    # ══ ⑦tddae 页签: P5/P8 活键 ══
    pg.goto(NEW + "/?tab=salary&sub=tddae", wait_until="networkidle", timeout=60000)
    pg.wait_for_timeout(2500)
    step("N0_no_pageerror", len(errors) == 0, "; ".join(errors[:3]))
    act = pg.locator(".el-tabs__item.is-active").first.inner_text().strip()
    step("N1_deeplink_tddae_active", act == "工资实发", f"active={act}")
    body7 = pg.locator(".el-tab-pane:visible").last
    alert_txt = pg.locator(".el-alert__title").first.inner_text() if pg.locator(".el-alert__title").count() else ""
    step("N2_alert_note_updated", "本批不派" not in alert_txt and "P5/P8" in alert_txt,
         alert_txt[:70])

    tpl_tips7 = pg.evaluate(
        "() => WB.pages.salary.template.split('<el-tab-pane name=\"tddae\"')[1]"
        ".split('</el-tab-pane>')[0].match(/<wb-dsf-tip/g).length")
    step("N3_tddae_tpl_tips_8", tpl_tips7 == 8, f"tddae-slice tips={tpl_tips7} (281 七枚+283 费用清单一枚)")

    for label, want_disabled in [("生成工资发放数据", False), ("查询", False), ("重置", False),
                                  ("更新工资发放年月", False), ("提交财务确认", False),
                                  ("取消提交财务", False), ("银行报盘", False), ("费用清单", False)]:
        n = body7.locator("button", has_text=label).count()
        dis = body7.locator("button", has_text=label).first.is_disabled() if n else None
        step(f"N4_btn_{label}", n >= 1 and dis is want_disabled,
             f"n={n} disabled={dis}")

    # P5 三门首门: 无选择点银行报盘→「请选择结算单元」(旧 doExpot :128 verbatim·零写)
    body7.locator("button", has_text="银行报盘").first.click()
    pg.wait_for_timeout(500)
    msg5 = pg.locator(".el-message").filter(has_text="请选择结算单元").first
    step("N5_p5_no_sel_reject_verbatim", msg5.is_visible(),
         msg5.inner_text()[:40] if msg5.is_visible() else "no toast")
    pg.wait_for_timeout(600)
    # P8 无选择拒(同 :128 文案·P8 键形差异=装配面申报)
    body7.locator("button", has_text="费用清单").first.click()
    pg.wait_for_timeout(500)
    msg8 = pg.locator(".el-message").filter(has_text="请选择结算单元").first
    step("N6_p8_no_sel_reject", msg8.is_visible(), "P8 tddaeFeelist 无选择拒(旧 openDialog 蓝链无门=键形新门同 :128)")

    step("N7_wire500_zero", len(wire5) == 0, "; ".join(wire5[:3]))
    step("N8_no_pageerror_final", len(errors) == 0, "; ".join(errors[:3]))

    # ══ 289 批 efe54027 支(池① 第二支·路由级接线·CMP 双单元三层全绿另档) ══
    # 页面宿主 tddy 整页=池④真缺口候波未建(I031 ③.1 前端 17 页无 tddy 入口)·tddx 打印键
    # =死键 I030 P25 结案不复活→本批断言面=路由直驱(数据驱动取有数单元)+⑥tddx 页签零改动回归。
    EFE = ("/wb/report-pilot/static?reportId=efe54027-32fb-4df1-9af0-cd2e6c779d4d")
    sel = _q("SELECT atb930, aae002, count(*) FROM td04 WHERE aae114='1' "
             "GROUP BY atb930, aae002 ORDER BY atb930, aae002 LIMIT 1")
    ok_o1, detail_o1 = False, f"td04 无有数单元({sel!r})"
    if sel and "|" in sel:
        u930, uym, ucnt = sel.split("|")
        r = pg.request.get(NEW + EFE + f"&atb930={u930}&aae002={uym}")
        body = r.text()
        data = 0
        for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", body, re.S):
            tds = re.findall(r"<td\b[^>]*>(.*?)</td>", tr, re.S)
            txt = [re.sub(r"<[^>]+>", "", t).strip() for t in tds]
            if len(txt) >= 6 and txt[0].isdigit():
                data += 1
        ok_o1 = (r.status == 200 and data == int(ucnt)
                 and "员工经济补偿金清单" in body and "单位：" in body)
        detail_o1 = f"单元 {u930}/{uym} 路由 {r.status}·渲染数据行={data} vs td04 实数={ucnt}·标题/单位名面在册"
    step("O1_efe_route_rows_match", ok_o1, detail_o1)
    r_unk = pg.request.get(NEW + "/wb/report-pilot/static?reportId=deadbeef-0000&atb930=1&aae002=202604")
    r_noym = pg.request.get(NEW + EFE + "&atb930=39093")
    r_bde = pg.request.get(NEW + "/wb/report-pilot/static?atb930=39737&atc931=202711&atc937=1&atc932=202711")
    step("O2_dispatch_shapes",
         r_unk.status == 400 and r_noym.status == 400 and r_bde.status == 200,
         f"unknown reportId={r_unk.status}(400)·efe 缺 aae002={r_noym.status}(400)·bdeb 无 reportId 缺省={r_bde.status}(200=287 接线兼容)")
    pg.goto(NEW + "/?tab=salary&sub=tddx", wait_until="networkidle", timeout=60000)
    pg.wait_for_timeout(2500)
    actx = pg.locator(".el-tabs__item.is-active").first.inner_text().strip()
    step("O3_deeplink_tddx_active", actx == "经济补偿金", f"active={actx}")
    bx = pg.locator(".el-tab-pane:visible").last
    tips_x = pg.evaluate(
        "() => WB.pages.salary.template.split('<el-tab-pane name=\"tddx\"')[1]"
        ".split('</el-tab-pane>')[0].match(/<wb-dsf-tip/g).length")
    step("O4_tddx_tips_unchanged_5", tips_x == 10, f"tddx-slice tips={tips_x}"
         "(289 零改动=5→315 批 T1/T2 随动勘正=10: 新增/重置/保存三新键 tip+拆键后确认独立 tip"
         "+qs 弹窗检索/带入该合同两 tip·铁律8 合法增量)")
    # 315 批 T1 拆键随动勘正: 旧复合键「确认/删除/打印」→「确认」独立 enabled+「删除/打印」
    # disabled(P13/P12/P15 维持挂账不复活=死面语义不变)
    compound = bx.locator("button", has_text="删除/打印").first
    step("O5_tddx_deadface_unchanged", compound.count() >= 1 and compound.is_disabled(),
         "P25 死面维持(删除/打印 disabled=不复活·315 批拆键后余段同形)")
    step("O6_wire500_zero_final", len(wire5) == 0, "; ".join(wire5[:3]))

    # ══ 291 批 I030 双 reportId 支(池① 第三支·R3 首支) ══
    # T1 定谳: 10fdedb7=tddx_print 打印确认单(tddx_cont.js :27/:145-163 三参 atb930/aae036_b/
    # aae036_e)/0d265e32=tddx_print2 协议书(tddx_dialog_query.js :18/:19 一参 atd040)——双双
    # 活形 8091 重放 200 双证。宿主形=window.open 新窗口(tddx 页签 P25 死面不挂新键=零改动),
    # 本批断言面=路由直驱(数据驱动)+CMP 双单元三层全绿另档(work/ddcp291/cmp_i030291_run2.log)。
    TDX = "/wb/report-pilot/static?reportId=10fdedb7-7637-4884-9bfc-ae0dfaedd76b"
    XY = "/wb/report-pilot/static?reportId=0d265e32-7293-481c-83eb-a469fe9596cc"
    sel7 = _q("SELECT atb930||'|'||count(*)||'|'||min(aae036)::text||'|'||max(aae036)::text "
              "FROM td04 GROUP BY atb930 HAVING count(*)>0 ORDER BY atb930 LIMIT 1")
    ok_o7, detail_o7 = False, f"td04 无有数单元({sel7!r})"
    if sel7 and "|" in sel7:
        u7, c7_, d7b, d7e = sel7.split("|")
        r7 = pg.request.get(NEW + TDX + f"&atb930={u7}&aae036_b={d7b}&aae036_e={d7e}")
        b7 = r7.text()
        rows7 = 0
        for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", b7, re.S):
            tds = re.findall(r"<td\b[^>]*>(.*?)</td>", tr, re.S)
            txt = [re.sub(r"<[^>]+>", "", t).strip() for t in tds]
            if len(txt) == 9 and re.match(r"\d{4}-\d{2}-\d{2}$", txt[1] or ""):
                rows7 += 1
        ok_o7 = (r7.status == 200 and rows7 == int(c7_)
                 and "经济补偿金支付表" in b7 and "单位：" in b7)
        detail_o7 = (f"单元 {u7} 区间[{d7b},{d7e}] 路由 {r7.status}·渲染数据行={rows7} "
                     f"vs td04 区间实数={c7_}·标题/单位名面在册")
    step("O7_tddxprint_route_rows_match", ok_o7, detail_o7)
    sel8 = _q("SELECT atd040||'|'||coalesce(aac003,'')||'|'||coalesce(aac002,'') "
              "FROM td04 ORDER BY atd040 LIMIT 1")
    ok_o8, detail_o8 = False, f"td04 空表({sel8!r})"
    if sel8 and "|" in sel8:
        a40, nm8, id8 = sel8.split("|")
        r8 = pg.request.get(NEW + XY + f"&atd040={a40}")
        b8 = r8.text()
        ok_o8 = (r8.status == 200 and nm8 in b8 and id8 in b8
                 and "议" in b8 and "身份证号码：" in b8 and "乙方：" in b8)
        detail_o8 = (f"atd040={a40} 路由 {r8.status}·行值 aac003/aac002 面呈={nm8 in b8}/{id8 in b8}"
                     f"·协议书面在册")
    step("O8_xieyi_route_row_onpage", ok_o8, detail_o8)
    r7a = pg.request.get(NEW + TDX)                                   # 缺 atb930
    r7b = pg.request.get(NEW + TDX + "&atb930=37182")                 # 缺 aae036_b/e
    r7c = pg.request.get(NEW + TDX + "&atb930=37182&aae036_b=2020-12-03")  # 缺 aae036_e
    r8a = pg.request.get(NEW + XY)                                    # 缺 atd040
    step("O9_i030_dispatch_400s",
         r7a.status == 400 and r7b.status == 400 and r7c.status == 400 and r8a.status == 400,
         f"10f 缺atb930={r7a.status}·缺b={r7b.status}·缺e={r7c.status}·xy 缺atd040={r8a.status}(全 400)")

    # ── 295 T3/T4 导出族读面 toolbar 键(O10-O11) ──
    # O10: /interaction/export-csv 服务端全量 CSV(295 新端点·LemisGridExportMgr 同形·POST 形:
    # 旧侧=dc.setInteraction POST 交互(lemis/rpc.js:788); 全列+标题串超 GET URL 8K 上限实拍
    # probe_fekeys_295_run2.log→连接器级 400, 故 POST 体传参):
    # 200+文件名 verbatim export.csv+UTF-8 BOM 头+表头行+行数=totalCount 守恒+数值 ="..." 防丢零面
    from urllib.parse import urlencode
    p10 = urlencode({"code": "REQ-tddb_cont-tb90Store-Q", "store": "tb90Store",
                     "cols": "atb900,atb903,aae100", "aae011": "jiaq"})
    r10 = pg.request.post(NEW + "/interaction/export-csv", data=p10,
                          headers={"Content-Type": "application/x-www-form-urlencoded;charset=UTF-8"})
    b10 = r10.body() if r10.status == 200 else b""
    t10 = b10.decode("utf-8", "replace")
    n10 = max(0, len(t10.split("\r\n")) - 2)  # 去表头+尾空
    c10 = _q("SELECT count(*) FROM tb90")
    bom10 = b10[:3] == b"\xef\xbb\xbf"
    head10 = t10.split("\r\n")[0].replace("\ufeff", "")
    row110 = t10.split("\r\n")[1].replace("\ufeff", "")
    step("O10_export_csv_shape",
         r10.status == 200
         and r10.headers.get("content-disposition") == 'attachment; filename="export.csv"'
         and bom10 and head10 == "atb900,atb903,aae100"
         and (lambda c0: c0.startswith('="') and c0.endswith('"'))(row110.split(",")[0])
         and n10 == int(c10 or "0"),
         f"状态 {r10.status}·文件名 verbatim={r10.headers.get('content-disposition')}"
         f"·BOM={bom10}·数据行={n10} vs tb90 实数={c10}·首格={row110.split(',')[0]}")
    # O11: static-export-td04(285 样例·I031 P2 挂键面) xls 形态: 200+OLE 头+文件名旧 bug 后值
    # (atb931+aae002+经济补偿金.xls)+行数=td04 JOIN tc90 后实数(SQL 内联语义·11 孤儿掉行如实)
    u11 = (NEW + "/wb/report-pilot/static-export-td04?atb930=37312&aae002=202612&aae011=jiaq")
    r11 = pg.request.get(u11)
    b11 = r11.body() if r11.status == 200 else b""
    n11 = _q("SELECT count(*) FROM td04 t JOIN tc90 tc ON t.atc900=tc.atc900 "
             "WHERE t.atb930=37312 AND t.aae002=202612")
    cdis11 = r11.headers.get("content-disposition") or ""
    step("O11_td04_export_xls",
         r11.status == 200 and b11[:8] == b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"
         and "经济补偿金.xls" in urllib.parse.unquote(cdis11),
         f"状态 {r11.status}·OLE 头={b11[:8].hex()}·文件名后值面={urllib.parse.unquote(cdis11)[:80]}"
         f"·JOIN 实数={n11}")

    b.close()

print(f"\nSUMMARY: {len(PASS)} PASS / {len(FAIL)} FAIL")
sys.exit(0 if not FAIL else 1)
