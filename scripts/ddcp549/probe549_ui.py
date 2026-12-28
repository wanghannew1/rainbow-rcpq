#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe549_ui.py — 单549 T8 UI 探针(EP 面真通路·夹具自插自清·写腿=UI 删除链真域零碰)。

腿: U0 深链零 pageerror·U1 三新键可见·U2 门组(必录项!/至少选择一条!·repr 直证串)·
U3 弹窗链(基数确认名单 2 列+未生效名单 5 列·夹具 AA97 甲乙丙丁·atc90p codelist 翻译)·
U4 删除写腿 UI(取消零写守恒+确定真删 DB 库证+审核门 UI 拦截+API 清场)·U5 tip 悬停三腿
(旧锚 jsp 行号 popper 直证)·U6 残 0 双表+audit 对榫。
用法: python3 -u scripts/ddcp549/probe549_ui.py http://localhost:18080 run_local
"""
import json, os, subprocess, sys, urllib.request
from datetime import datetime
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run_local"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"  # local|ssh70(543 课·.70 库证=ssh 通道 psql)

# 户头词典实值(r3 课: /wb/aaa030s 全量聚合户头·654531 不在册→filterable 无 allow-create
# 不可造项→夹具户头必须取词典真值, 候项过滤 has_text("id ") 前缀防多字头串扰;
# r4 课: 取 units 最小户头=真域行最少·夹具行不溢 pageSize=100 窗)
with urllib.request.urlopen(BASE + "/wb/aaa030s", timeout=15) as _r:
    HEADS = json.loads(_r.read().decode())
_h0 = min(HEADS, key=lambda h: h.get("units") or 0)
AAA030 = str(_h0["aaa030"])
HEAD_TXT = AAA030 + " "
WORK = "/home/ubuntu/github/rainbow-rcpq/work/ddcp549"
os.makedirs(WORK, exist_ok=True)
LOG = f"{WORK}/probe549_ui_{RUN}.log"

print(f"# BASE={BASE} run={RUN} RUN_TS={datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
out = open(LOG, "w", encoding="utf-8")
def w(s=""):
    print(s); out.write(s + "\n")

NP, NF = 0, 0
def step(name, cond, detail=""):
    global NP, NF
    NP, NF = (NP + 1, NF) if cond else (NP, NF + 1)
    w(f"{'PASS' if cond else 'FAIL'} {name}" + (f" | {detail}" if detail else ""))

def sql(q):
    if PGMODE == "ssh70":  # 543 课分形: .70 库证=ssh 通道 psql(shlex.quote=CJK locale 无关化 532 课)
        import shlex
        r = subprocess.run(["ssh", "vodserver@172.16.0.70",
            "PGPASSWORD=rcpq_dev psql -X -A -F'|' -t -h localhost -U rcpq -d rainbow_rcpq -c " + shlex.quote(q)],
            capture_output=True, text=True, timeout=60)
        if r.returncode != 0:
            raise RuntimeError(f"ssh70 psql fail: {(r.stderr or '').strip()[:200]}")
        return (r.stdout or "").strip()
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-tAc", q],
                       capture_output=True, text=True,
                       env={**os.environ, "PGPASSWORD": "rcpq_dev"})
    if r.returncode != 0:
        raise RuntimeError(f"psql fail: {r.stderr.strip()[:200]}")
    return r.stdout.strip()

SEG = "987654549"
AAA100, AAE001 = "220100000000", "2026"
AA_FIX = [
    ("98765454901", "1", "500.00", "600.00", "9001", "测549甲"),
    ("98765454902", "3", "501.00", "601.00", "9002", "测549乙"),
    ("98765454903", "0", "502.00", "700.00", "9003", "测549丙"),
    ("98765454904", "0", "503.00", "0",      "9004", "测549丁"),
]
TC0_FIX = [("98765454901", "0", "测549删"), ("98765454902", "1", "测549门")]

# 夹具前置(防御清段先行)
sql(f"DELETE FROM aa97 WHERE aaa970 >= {SEG}00 AND aaa970 <= {SEG}99")
sql(f"DELETE FROM tc0a WHERE atc0a0 >= {SEG}00 AND atc0a0 <= {SEG}99")
for pk, w214, b301, b3011, a001, nm in AA_FIX:
    aac1 = 900000000 + int(pk[-2:])
    sql(f"INSERT INTO aa97 (aaa970, atc900, aac001, aae214_1, aaa100, aaa030, aae001, aaa001, aac002, aac003, atc90p, aaa301, aaa301_1) "
        f"VALUES ({pk}, {pk}, {aac1}, '{w214}', '{AAA100}', {AAA030}, {AAE001}, '{a001}', '220102199001010000', '{nm}', '1', {b301}, {b3011})")
for pk, w114, nm in TC0_FIX:
    sql(f"INSERT INTO tc0a (atc0a0, aae002, atc900, atb930, aac003, aac002, aaa020, atc0a1, aae114, aae011, aaa303, aaa303_1) "
        f"VALUES ({pk}, 202612, {pk}, 987654549, '{nm}', '220102199001010000', '220100000000', '0', '{w114}', 'zhanghsh', 100, 120)")
AUD0 = int(sql("SELECT count(*) FROM wb_audit_log"))
w(f"# 夹具前置 AA97×4+TC0A×2 段={SEG}xx AUD0={AUD0}")

with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:160]))

    # U0 深链(/?tab=jishu 形=546/547/548 probe 恒形·query 串非 hash)
    pg.goto(f"{BASE}/?tab=jishu", wait_until="networkidle", timeout=60000)
    pg.wait_for_timeout(2500)
    step("U0_deep_link_no_pageerror", len(errs) == 0, "; ".join(errs[:2]))

    # U1 三新键可见(hd 区两键+sx 删除键——btn .last=可见集合前提恒行③)
    for btn, tab in [("基数确认名单", None), ("未生效名单", None), ("删除", "sx")]:
        if tab and pg.get_by_role("tab", name="公积金上下限").count():
            pg.get_by_role("tab", name="公积金上下限").click(); pg.wait_for_timeout(800)
        loc = pg.get_by_role("button", name=btn).last
        step(f"U1_btn_{btn}", loc.is_visible(), f"vis={loc.is_visible()}")

    # U2 门组(hd fresh rp.aaa030=null→两名单键反弹·sx 删除空选反弹)
    pg.get_by_role("tab", name="核对 / 确认×4").click(); pg.wait_for_timeout(700)
    for btn, msg in [("基数确认名单", "请校验必录项！"), ("未生效名单", "请校验必录项！")]:
        pg.get_by_role("button", name=btn).last.click()
        pg.wait_for_timeout(700)
        em = pg.locator(".el-message").filter(has_text=msg).last
        step(f"U2_gate_{btn}", em.is_visible(), (em.inner_text()[:26] if em.is_visible() else f"no toast·期望={msg}"))
        pg.wait_for_timeout(2800)
    pg.get_by_role("tab", name="公积金上下限").click(); pg.wait_for_timeout(800)
    pg.get_by_role("button", name="删除").last.click()
    pg.wait_for_timeout(700)
    em = pg.locator(".el-message").filter(has_text="请至少选择一条数据!").last
    step("U2_gate_删除", em.is_visible(), (em.inner_text()[:26] if em.is_visible() else "no toast"))
    pg.wait_for_timeout(2800)

    # U4 删除写腿 UI(先于 U3 跑=sx 页签已在·同区链最短)
    # 查询夹具待审行
    box = pg.locator(".el-form").filter(has_text="调整年月").last
    box.locator("input").first.fill("202612")
    pg.wait_for_timeout(300)
    ael = box.locator(".el-select").first
    ael.click(); pg.wait_for_timeout(500)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").filter(has_text="0 未审").last.click()
    pg.wait_for_timeout(500)
    pg.get_by_role("button", name="查询", exact=True).last.click()
    pg.wait_for_timeout(1500)
    rows_t = pg.locator(".el-table__body-wrapper tbody tr").all_inner_texts()
    del_rows = [r for r in rows_t if "测549删" in r]
    step("U4a_audits_fixture_row", len(del_rows) >= 1, f"audits_n={len(rows_t)} 夹具行={len(del_rows)}(aae002=202612+aae114=0 过滤)")
    # 勾选夹具行 checkbox
    cb = pg.locator(".el-table__body-wrapper tbody tr").filter(has_text="测549删").first.locator(".el-checkbox")
    cb.click(); pg.wait_for_timeout(600)
    # 删除→confirm→取消(零写守恒·543 U5d 形)
    pg.get_by_role("button", name="删除").last.click()
    pg.wait_for_timeout(900)
    cbox = pg.locator(".el-message-box:visible").first
    ok_msg = ""
    if cbox.count():
        ok_msg = cbox.locator(".el-message-box__message").inner_text().strip()
    step("U4b_confirm_msg", "请确认是否删除选中信息?" in ok_msg, repr(ok_msg))
    if cbox.count():
        cbox.locator("button", has_text="取消").click()
    pg.wait_for_timeout(800)
    keep = sql(f"SELECT count(*) FROM tc0a WHERE atc0a0 = {TC0_FIX[0][0]}")
    step("U4c_cancel_zero_write", keep == "1", f"db={keep}(取消路径零写·守恒)")
    # 删除→确定→真删 DB 库证
    pg.get_by_role("button", name="删除").last.click()
    pg.wait_for_timeout(900)
    cbox = pg.locator(".el-message-box:visible").first
    if cbox.count():
        cbox.locator("button", has_text="确定").click()
    pg.wait_for_timeout(2000)
    em = pg.locator(".el-message").filter(has_text="保存成功!").last
    gone = sql(f"SELECT count(*) FROM tc0a WHERE atc0a0 = {TC0_FIX[0][0]}")
    step("U4d_del_write_db_proof", gone == "0" and em.is_visible(),
         f"db={gone} toast={em.is_visible()}(物理删 DB 库证+保存成功! toast)")
    AUD1 = int(sql("SELECT count(*) FROM wb_audit_log"))
    step("U4e_audit_delta", AUD1 - AUD0 == 1, f"Δ={AUD1 - AUD0}(恒行⑧·腿内基线)")
    # 审核门 UI 拦截腿: 查已审夹具行→勾选→删除→门反弹+行仍在
    box.locator("input").first.fill("202612")
    pg.wait_for_timeout(300)
    ael = box.locator(".el-select").first
    ael.click(); pg.wait_for_timeout(500)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").filter(has_text="1 通过").last.click()
    pg.wait_for_timeout(500)
    pg.get_by_role("button", name="查询", exact=True).last.click()
    pg.wait_for_timeout(1500)
    cb2 = pg.locator(".el-table__body-wrapper tbody tr").filter(has_text="测549门").first.locator(".el-checkbox")
    step("U4f_gate_row_query", cb2.count() >= 1, f"门行 checkbox={cb2.count()}")
    cb2.first.click(); pg.wait_for_timeout(500)
    pg.get_by_role("button", name="删除").last.click()
    pg.wait_for_timeout(900)
    cbox = pg.locator(".el-message-box:visible").first
    if cbox.count():
        cbox.locator("button", has_text="确定").click()  # 旧序=confirm 后才审门(tdcc :66→:70-77)
    pg.wait_for_timeout(1200)
    em = pg.locator(".el-message").filter(has_text="被选中的信息有的已审核通过，无法批量删除!").last
    keep2 = sql(f"SELECT count(*) FROM tc0a WHERE atc0a0 = {TC0_FIX[1][0]}")
    step("U4g_audit_gate_ui", em.is_visible() and keep2 == "1",
         f"toast={em.is_visible()} db={keep2}(审核门 UI 拦截实证·confirm 后审门=旧序·承载=行集快照 aae114 检查)")
    pg.wait_for_timeout(2800)

    # U3 弹窗链(hd 页签·AA97 夹具四行·户头=词典实值 r3 课: 654531 不在 aaa030s 册)
    pg.get_by_role("tab", name="核对 / 确认×4").click(); pg.wait_for_timeout(700)
    head_sel = pg.locator(".el-form-item").filter(has_text="户头").first.locator(".el-select")
    head_sel.click(); pg.wait_for_timeout(500)
    head_sel.locator("input").fill(AAA030)
    pg.wait_for_timeout(1200)
    opt = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").filter(has_text=HEAD_TXT)
    if opt.count() >= 1:
        opt.last.click()
    else:
        head_sel.locator("input").press("Enter")
    pg.wait_for_timeout(800)
    step("U3_head_selected", AAA030 in head_sel.inner_text(), f"户头={AAA030} span回显={head_sel.inner_text()[:34]!r}(548 课·selected-item 真证)")
    d_sel = pg.locator(".el-form-item").filter(has_text="参保属地").first.locator(".el-select")
    d_sel.click(); pg.wait_for_timeout(500)
    d_sel.locator("input").fill(AAA100)
    pg.wait_for_timeout(1200)
    opt2 = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").filter(has_text=AAA100)
    if opt2.count() >= 1:
        opt2.last.click()
    else:
        d_sel.locator("input").press("Enter")
    pg.wait_for_timeout(800)
    step("U3_district_selected", AAA100 in d_sel.inner_text(), f"属地 span回显={d_sel.inner_text()[:34]!r}")
    # 基数确认名单弹窗
    pg.get_by_role("button", name="基数确认名单").last.click()
    pg.wait_for_timeout(1800)
    dlg = pg.locator(".el-dialog:visible").filter(has_text="基数确认名单").last
    t_ok = dlg.count() >= 1
    ths = dlg.locator(".el-table th").all_inner_texts() if t_ok else []
    trs = dlg.locator(".el-table__body-wrapper tbody tr").all_inner_texts() if t_ok else []
    step("U3a_vw5_dialog_title", t_ok, f"title=基数确认名单 dlg={t_ok}")
    step("U3b_vw5_cols", any("社保调整前缴费基数" in h for h in ths) and any("社保单位申报缴费基数" in h for h in ths),
         f"th={ths[:4]}(ds.js label 权威直证)")
    step("U3c_vw5_rows", len(trs) == 2 and any("500" in r and "600" in r for r in trs)
         and any("501" in r and "601" in r for r in trs),
         f"rows={len(trs)} 甲乙基数值对定位(vw5 列域=aaa301/aaa301_1 纯数值无姓名列·rows=2=丙丁 __in 滤实证)")
    dlg.get_by_role("button", name="关闭", exact=True).click() if dlg.get_by_role("button", name="关闭", exact=True).count() else dlg.locator(".el-dialog__headerbtn").click()
    pg.wait_for_timeout(800)
    # 未生效基数名单弹窗
    pg.get_by_role("button", name="未生效名单").last.click()
    pg.wait_for_timeout(1800)
    dlg3 = pg.locator(".el-dialog:visible").filter(has_text="未生效基数名单").last
    t3 = dlg3.count() >= 1
    ths3 = dlg3.locator(".el-table th").all_inner_texts() if t3 else []
    trs3 = dlg3.locator(".el-table__body-wrapper tbody tr").all_inner_texts() if t3 else []
    atc_label = sql("SELECT aaa103 FROM aa10 WHERE aaa100='ATC90P' AND aaa102='1' LIMIT 1")  # aa10 实拍: aaa100=族/aaa102=码/aaa103=义(r4 课·列名断言必实拍)
    step("U3d_vw3_dialog_title", t3, f"title=未生效基数名单 dlg={t3}")
    step("U3e_vw3_cols", sum(1 for h in ths3 if h.strip() in
         ["公民身份号码", "社保个人编号", "社保状态", "保险征缴社保缴费基数", "单位申报社保缴费基数"]) == 5,
         f"th={ths3[:6]}(5 列 ds.js label)")
    c_row = [r for r in trs3 if "9003" in r]  # vw3 列域含 aaa001=社保个人编号·丙=9003(无姓名列·r5 课)
    step("U3f_vw3_rows", len(c_row) == 1 and len(trs3) == 1,
         f"rows={len(trs3)} 丙单命中(aaa001=9003 定位·in('0')+__fx gt·丁 b3011=0 __fx 滤)")
    step("U3g_vw3_codelist", bool(c_row) and "停保" in c_row[0] and (not atc_label or atc_label in c_row[0]),
         f"atc90p label={atc_label!r} 行={c_row[0][:44]!r}(codelist 翻译·ATC90P 1→停保)")
    dlg3.locator(".el-dialog__headerbtn").click()
    pg.wait_for_timeout(600)

    # U5 tip 悬停三腿(旧锚 popper 直证·543 课渲染形)
    for btn, anchor in [("基数确认名单", "tdcq_cont.jsp:83"), ("未生效名单", "tdcq_cont.jsp:108")]:
        b2 = pg.get_by_role("button", name=btn).last
        b2.hover(); pg.wait_for_timeout(900)
        pop = pg.locator(".el-popper:visible").filter(has_text=anchor)
        step(f"U5_tip_{btn}", pop.count() > 0, f"popper 锚 {anchor} 存在={pop.count() > 0}")
        pg.mouse.move(5, 5); pg.wait_for_timeout(400)
    pg.get_by_role("tab", name="公积金上下限").click(); pg.wait_for_timeout(800)
    b3 = pg.get_by_role("button", name="删除").last
    b3.hover(); pg.wait_for_timeout(900)
    pop = pg.locator(".el-popper:visible").filter(has_text="tdcc_cont.jsp:110")
    step("U5_tip_删除", pop.count() > 0, f"popper 锚 tdcc_cont.jsp:110 存在={pop.count() > 0}")
    pg.mouse.move(5, 5); pg.wait_for_timeout(400)

    # U6 残 0 双表+全程零 pageerror
    sql(f"DELETE FROM aa97 WHERE aaa970 >= {SEG}00 AND aaa970 <= {SEG}99")
    sql(f"DELETE FROM tc0a WHERE atc0a0 >= {SEG}00 AND atc0a0 <= {SEG}99")
    r_aa = sql(f"SELECT count(*) FROM aa97 WHERE aaa970 >= {SEG}00 AND aaa970 <= {SEG}99")
    r_tc = sql(f"SELECT count(*) FROM tc0a WHERE atc0a0 >= {SEG}00 AND atc0a0 <= {SEG}99")
    step("U6_cleanup_residue_0", r_aa == "0" and r_tc == "0", f"aa97={r_aa} tc0a={r_tc}")
    step("U6_no_pageerror_end", len(errs) == 0, "; ".join(errs[:2]))

    br.close()

out.close()
print(f"== SUMMARY {RUN}: PASS={NP} FAIL={NF} log={LOG}")
sys.exit(0 if NF == 0 else 1)
