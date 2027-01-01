#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui409.py — 单409 子波1(F/O/P) UI 层真点击实弹(playwright·BASE 可指本地/.70·PGMODE=local|ssh70).

断言面:
  UF 件F tdcan 菜单深链真点击腿: 仿旧菜单(rCpq_menu_mode=localStorage legacy)点叶
     「参保异议查询」(legacy-menu.js tdcan 叶 :830-841)→URL /?tab=report&sub=yy
     +legacyGo(index.html :200-208)→report 深链守卫(:132 放行 yy=本单链路第二环)→
     #pane-yy 活动页签=参保异议查询(旧 tdcan 落点)
  UO1 件O 门真点击腿: matters sub=ip 无选行点「支付确认」→toast
     「请选择一条生育津贴信息！」(旧 tdip_cont.js :63 全角 verbatim)+弹窗不出现
  UO2 件O 弹窗整面真点击腿: 点夹具行(probe409甲·aae036=now desc 序页1首位)→「支付确认」→
     弹窗「生育津贴确认」(旧 DialogUtil title :50 verbatim)+只读面 11 字段(旧 jsp :39-155
     desc verbatim)+确认人=当前经办人/确认日期=今日(旧 qsSelect :22-27 预填同形)→
     改拨付单位生育补助金 777.77→「确认」→toast「保存成功」(:37 无标点 verbatim)+
     POST REQ-09cae331 载荷 aae214='1'/aae 族五件齐(随环境 oper·UI 显示==载荷)/
     aae236=今日/atc042_dw=777.77→弹窗不关(旧同款)→DB 七件落库==载荷
  UO3 件O 无修改门真点击腿: 再点「确认」→toast「数据没有修改！」(旧 dialog :41 全角
     verbatim)+零二次 POST(行面同步=旧 setItemValue 后 isModified=false 同态)
  UP1 件P 审批真点击腿: matters sub=tdiu 无选行点「审批」→toast「请选择一条审核信息！」
     (旧 tdiu_cont.js :44 全角 verbatim)→点夹具行→「审批」→弹窗 atc106 行预填(承载形变
     申报)→改 9999.99→「保存」→toast「保存成功」+POST REQ-83ee8bc9 载荷 atc105='2'/
     atc106=9999.99/aae 族五件齐/aae236=今日→弹窗关→DB 七件落库==载荷(aae236::date)
  UP2 件P 批量审批真点击腿: 表头全选 2 夹具行→「批量审批」→POST rows 长度 2→DB 两行
     atc105='2'(有意差异候认①: 旧 getRow(i) 前 N 行脱钩→新按勾选集;②旧 btn_confirm
     page_init :8 运行态隐藏→新可见)
  UP3 件P 空选门真点击腿: reload 清选→「批量审批」→toast「请至少选择一条数据!」
     (旧 :71 半角 verbatim)+零 POST
  U5 零 pageerror/崩词/业务 4xx + S9 清场(显式键+marker aae013='probe409'·残=0|0)
     +发号器 delta 分记(夹具显式键·预期零耗)+audit 留痕计数如实申报

恒行: 夹具自足(不依赖他探针残留·405 课)/FAIL-FAST 键空门(251 课)/playwright 护栏
  timeout+tee+PIPESTATUS(无 -I 无 ulimit)/aae 族五件显式映射非 operBae(321 课)/
  current-change(null) 伪事件四守卫既有(407 课·本页 onGridSel 单行槽不受弹窗重灌影响:
  弹窗开期零 load 重灌)/清理只用显式键+marker·禁业务值匹配(251 课)
用法: ui409.py [BASE] [RUN] [PGMODE=local|ssh70]
"""
import json
import re
import shlex
import subprocess
import sys
import time

from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"
SSH = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "vodserver@172.16.0.70"]

fails, errs, badresp = [], [], []
posts931, posts83e, ip_gets = [], [], []   # 两 REQ POST 载荷 / ip 网格 GET
npass = 0
audit0 = audit1 = None


def sql(q):
    if PGMODE == "ssh70":
        args = SSH + ["PGPASSWORD=rcpq_dev psql -h localhost -U rcpq -d rainbow_rcpq -tAc " + shlex.quote(q)]
    else:
        args = ["psql", "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq", "-tAc", q]
    r = subprocess.run(args, capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        print("SQL-ERR:", q[:90], (r.stderr or "").strip().splitlines()[:1])
    return (r.stdout or "").strip()


def chk(name, cond, detail=""):
    global npass
    print(("✅ " if cond else "❌ ") + name + (f"  [{detail}]" if detail and not cond else ""))
    if cond:
        npass += 1
    else:
        fails.append(name)


def msg_text(pg):
    try:
        return " | ".join(pg.locator(".el-message").all_inner_texts())
    except Exception:
        return ""


TODAY = time.strftime("%Y-%m-%d")
MARK = "probe409"
# 夹具显式键 [9.9e7,2e8) 带·tc04 单行(tc040=atc900 同值)+tc10 双行(批量审批两行)
F04 = {"atc040": 990040101, "atc900": 990040101, "aac002": "990104201990040101",
       "aac003": "probe409甲", "aac004": "1", "atb930": 990040101, "atb931": "probe409单元",
       "aae002": 209912, "atc042": 1234.56, "atc042_dw": 100.10, "atc042_gr": 50.05,
       "atc043": "1", "atc90c": "2099-01-01", "atc90d": "2099-12-31"}
F10 = [
    {"atc100": 990040201, "atc900": 990040201, "aac002": "990104201990040201",
     "aac003": "probe409乙一", "atc102": 209912, "atc105": "1", "atc106": 8888.88,
     "atb931": "probe409单元"},
    {"atc100": 990040202, "atc900": 990040202, "aac002": "990104201990040202",
     "aac003": "probe409乙二", "atc102": 209912, "atc105": "1", "atc106": 7777.77,
     "atb931": "probe409单元"},
]
SQ = ["seq_tc04_atc040", "seq_tc10_atc100", "seq_tc90_atc900", "seq_ab01_aab001"]
K04, K10 = F04["atc040"], tuple(r["atc100"] for r in F10)
ROOT = "0" * 45
# v_tc04=ab01⋈tc90⋈tc04(run1 定谳: 裸 tc04 行不进视图)→夹具全链三行同键 990040101


def fix():
    """夹具自足: 非我族占用门(FAIL-FAST·防误删他者)→我族 marker 重入自清(255 课)→
    ab01+tc90+tc04 全链一行+tc10 两行(aae036=now(+60s)→desc 序页1首位)"""
    f4 = sql(f"SELECT COUNT(1) FROM tc04 WHERE atc040={K04} AND coalesce(aae013,'')<>'{MARK}'")
    f10 = sql(f"SELECT COUNT(1) FROM tc10 WHERE atc100 IN {K10} AND coalesce(aae013,'')<>'{MARK}'")
    f90 = sql(f"SELECT COUNT(1) FROM tc90 WHERE (atc900={K04} OR aab001={K04}) AND coalesce(aae013,'')<>'{MARK}'")
    f01 = sql(f"SELECT COUNT(1) FROM ab01 WHERE aab001={K04}")
    if (f4, f10, f90, f01) != ("0", "0", "0", "0"):
        raise SystemExit(f"FIX-ABORT: 夹具键域被他者占用 tc04={f4} tc10={f10} tc90={f90} ab01={f01}")
    # 我族重入清上轮(显式键+marker; 禁业务值匹配=251 课)
    sql(f"DELETE FROM tc04 WHERE atc040={K04} OR aae013='{MARK}'")
    sql(f"DELETE FROM tc10 WHERE atc100 IN {K10} OR aae013='{MARK}'")
    sql(f"DELETE FROM tc90 WHERE atc900={K04} OR aab001={K04}")
    sql(f"DELETE FROM ab01 WHERE aab001={K04}")
    sql(f"INSERT INTO ab01 (aab001, aab004, aab00a, aab00e, parentid) VALUES "
        f"({K04}, '{F04['atb931']}', 'probe409A', '10', '{ROOT}')")
    sql(f"INSERT INTO tc90 (atc900, aab001, atb930, atb90r, aac002, aac003, aae013) VALUES "
        f"({K04}, {K04}, {K04}, '1', '{F04['aac002']}', '{F04['aac003']}', '{MARK}')")
    sql("INSERT INTO tc04 (atc040, atc900, aac002, aac003, aac004, aac006, atb930, atb931, aae002, "
        "atc90c, atc90d, atc042, atc042_dw, atc042_gr, atc043, aae214, aae036, aae013) VALUES "
        f"({F04['atc040']}, {F04['atc900']}, '{F04['aac002']}', '{F04['aac003']}', '{F04['aac004']}', "
        f"'1990-04-20', {F04['atb930']}, '{F04['atb931']}', {F04['aae002']}, '{F04['atc90c']}', "
        f"'{F04['atc90d']}', {F04['atc042']}, {F04['atc042_dw']}, {F04['atc042_gr']}, '{F04['atc043']}', "
        f"'0', now(), '{MARK}')")
    for i, r in enumerate(F10):
        # 乙一显式 +60s=desc 序严格首位(同刻 tie 序未定·防 UP0 取材歧义)
        ts = "now() + interval '60 seconds'" if i == 0 else "now()"
        sql("INSERT INTO tc10 (atc100, atc900, aac002, aac003, atc102, atc105, atc106, atb931, "
            "aae036, aae013) VALUES "
            f"({r['atc100']}, {r['atc900']}, '{r['aac002']}', '{r['aac003']}', {r['atc102']}, "
            f"'{r['atc105']}', {r['atc106']}, '{r['atb931']}', {ts}, '{MARK}')")
    return (sql(f"SELECT COUNT(1) FROM tc04 WHERE atc040={K04}"),
            sql(f"SELECT COUNT(1) FROM tc10 WHERE atc100 IN {K10}"))


def unfix():
    sql(f"DELETE FROM tc04 WHERE atc040={K04} OR aae013='{MARK}'")
    sql(f"DELETE FROM tc10 WHERE atc100 IN {K10} OR aae013='{MARK}'")
    sql(f"DELETE FROM tc90 WHERE atc900={K04} OR aab001={K04}")
    sql(f"DELETE FROM ab01 WHERE aab001={K04}")
    res = sql(f"SELECT COUNT(1) FROM tc04 WHERE atc040={K04} OR aae013='{MARK}'") + "|" + \
          sql(f"SELECT COUNT(1) FROM tc10 WHERE atc100 IN {K10} OR aae013='{MARK}'") + "|" + \
          sql(f"SELECT COUNT(1) FROM tc90 WHERE atc900={K04} OR aab001={K04}") + "|" + \
          sql(f"SELECT COUNT(1) FROM ab01 WHERE aab001={K04}")
    print(f"S9 ui 清场残(tc04|tc10|tc90|ab01)={res} (须 0|0|0|0)")
    return res == "0|0|0|0"


clean = True
pre = {s: sql(f"SELECT last_value FROM {s}") for s in SQ}
audit0 = sql("SELECT COUNT(1) FROM wb_audit_log WHERE action NOT LIKE 'auth:%'")  # 单585 改④: 排除登录腿 auth 行(登录留痕非业务写腿·Δ 互恰=业务 POST 数)
n4, n10 = fix()
chk("FIX tc04 夹具在", n4 == "1", f"n={n4}")
chk("FIX tc10 夹具两行在", n10 == "2", f"n={n10}")

try:
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        pg = br.new_page(viewport={"width": 1600, "height": 1100})
        __import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
        bauth.bpage(pg, BASE)  # 单585 改④: 登录腿(context 注 cookie·守卫开罐形)
        pg.add_init_script("window.localStorage.setItem('rcpq_menu_mode','legacy');"
                           "window.addEventListener('unhandledrejection', function(e) {"
                           " console.error('UNHANDLED-REJECTION: ' + ((e.reason && e.reason.message) || e.reason)); });")
        pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:160]))
        pg.on("console", lambda m: errs.append("console: " + m.text[:160])
              if re.search(r"not defined|Cannot read|is not a function|(undefined|null)[^.]*properties", m.text) else None)
        pg.on("response", lambda r: badresp.append(f"{r.status} {r.url[-90:]}")
              if r.status >= 400 and any(x in r.url for x in ("/proc/", "/interaction/", "/wb/", "/codes")) else None)
        pg.on("request", lambda r: posts931.append((r.url, r.post_data))
              if "REQ-09cae331c8154ee49d34302fde2f5528" in r.url and r.method == "POST" else None)
        pg.on("request", lambda r: posts83e.append((r.url, r.post_data))
              if "REQ-83ee8bc92db2468a8a1af86343f5cf8d" in r.url and r.method == "POST" else None)
        pg.on("request", lambda r: ip_gets.append(r.url)
              if "REQ-tdip_cont-tc04Store_new-Query" in r.url and r.method == "GET" else None)

        def dlg():
            return pg.locator(".el-dialog:visible")

        # ── UF: 仿旧菜单 tdcan 叶真点击 → /?tab=report&sub=yy ──
        pg.goto(BASE + "/", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(600)
        pg.locator(".el-menu span", has_text="参保异议查询").first.click()
        pg.wait_for_timeout(900)
        chk("UF URL=/ tab=report sub=yy", pg.url.endswith("/?tab=report&sub=yy"), f"url={pg.url}")
        chk("UF #pane-yy 可见", pg.locator("#pane-yy").is_visible())
        act = pg.locator(".el-tabs__item.is-active").first.inner_text().strip()
        chk("UF 活动页签=参保异议查询", "参保异议查询" in act, f"got={act!r}")

        # ── UO1/UO2/UO3: ip 生育津贴拨付确认 ──
        pg.goto(f"{BASE}/?tab=matters&sub=ip", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(700)
        pane = pg.locator("#pane-ip")
        pg.wait_for_selector("#pane-ip tbody tr", timeout=15000)
        first = pane.locator("tbody tr").first.inner_text()
        # 锚=marker 列(aae013 在默认 12 列内·姓名列不在默认显集=401 归口如实)
        chk("UO0 夹具行页1首位(aae036 desc·marker 可见)", "probe409" in first, f"first={first[:60]!r}")
        pane.get_by_role("button", name="支付确认").click()
        pg.wait_for_timeout(500)
        chk("UO1 门 toast verbatim(旧 :63 全角)", "请选择一条生育津贴信息！" in msg_text(pg),
            f"msg={msg_text(pg)[:80]!r}")
        chk("UO1 门拦弹窗不出现", dlg().count() == 0)
        pane.locator("tbody tr", has_text="probe409").first.click()
        pg.wait_for_timeout(400)
        pane.get_by_role("button", name="支付确认").click()
        pg.wait_for_timeout(700)
        chk("UO2 弹窗开·标题 verbatim(旧 :50)", dlg().count() == 1 and
            "生育津贴确认" in dlg().locator(".el-dialog__title").inner_text())
        ro_name = dlg().locator(".el-form-item:has-text('姓名') input").first.input_value()
        chk("UO2 只读面姓名=夹具", ro_name == F04["aac003"], f"got={ro_name!r}")
        ro_oper = dlg().locator(".el-form-item:has-text('确认人') input").first.input_value()
        chk("UO2 确认人预填非空(旧 qsSelect :22·随环境 oper)", bool(ro_oper.strip()), f"got={ro_oper!r}")
        ro_day = dlg().locator(".el-form-item:has-text('确认日期') input").first.input_value()
        chk("UO2 确认日期预填=今日(旧 :27)", ro_day == TODAY, f"got={ro_day!r}")
        dw = dlg().locator(".el-form-item:has-text('拨付单位生育补助金') input").first
        dw.fill("777.77")
        dlg().get_by_role("button", name="确认", exact=True).click()
        pg.wait_for_timeout(900)
        chk("UO2 保存 toast verbatim(旧 :37 无标点)", "保存成功" in msg_text(pg), f"msg={msg_text(pg)[:80]!r}")
        chk("UO2 弹窗不关(旧同款)", dlg().count() == 1)
        ok_p = len(posts931) == 1
        pl = json.loads(posts931[0][1])["rows"][0] if ok_p else {}
        chk("UO2 POST 载荷 aae214='1'", pl.get("aae214") == "1", f"pl={str(pl)[:120]}")
        chk("UO2 POST 载荷 atc042_dw=777.77", pl.get("atc042_dw") == "777.77", f"got={pl.get('atc042_dw')!r}")
        chk("UO2 POST 载荷 aae 族五件齐(非 bae·211/217/219/220/222 非空)",
            all(pl.get(k) for k in ("aae211", "aae217", "aae219", "aae220", "aae222")),
            f"got={ {k: pl.get(k) for k in ('aae211','aae217','aae219','aae220','aae222')} }")
        chk("UO2 确认人显示==载荷 aae219", ro_oper == str(pl.get("aae219")),
            f"ui={ro_oper!r} pl={pl.get('aae219')!r}")
        chk("UO2 POST 载荷 aae236=今日", str(pl.get("aae236", ""))[:10] == TODAY, f"got={pl.get('aae236')!r}")
        db4 = sql(f"SELECT aae214, atc042_dw, aae219, aae217, to_char(aae236,'YYYY-MM-DD'), aae220, aae222 "
                  f"FROM tc04 WHERE atc040={K04}")
        exp4 = "1|777.77|" + "|".join(str(pl.get(k)) for k in ("aae219", "aae217")) + "|" + TODAY + "|" + \
            "|".join(str(pl.get(k)) for k in ("aae220", "aae222"))
        chk("UO2 DB aae214+atc042_dw+确认三件+日期==载荷", db4 == exp4, f"got={db4!r} exp={exp4!r}")
        # UO3 无修改门(行面同步后 isModified=false 同态)
        n_before = len(posts931)
        dlg().get_by_role("button", name="确认", exact=True).click()
        pg.wait_for_timeout(600)
        chk("UO3 无修改 toast verbatim(旧 dialog :41 全角)", "数据没有修改！" in msg_text(pg),
            f"msg={msg_text(pg)[:80]!r}")
        chk("UO3 零二次 POST", len(posts931) == n_before)
        dlg().get_by_role("button", name="关闭", exact=True).click()
        pg.wait_for_timeout(900)
        chk("UO3 关闭触发重查(旧 onComplete :60 等义)", len(ip_gets) >= 2, f"gets={len(ip_gets)}")

        # ── UP1/UP2/UP3: tdiu 退休待遇审批 ──
        pg.goto(f"{BASE}/?tab=matters&sub=tdiu", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(700)
        pane = pg.locator("#pane-tdiu")
        pg.wait_for_selector("#pane-tdiu tbody tr", timeout=15000)
        t_first = pane.locator("tbody tr").first.inner_text()
        # 锚=atb931/aab004 单元名(probe409单元 在默认列集·姓名列不在=401 归口); 乙一(+60s)严格首位
        chk("UP0 夹具两行页1(aae036 desc·单元名可见)", "probe409单元" in t_first, f"first={t_first[:60]!r}")
        pane.get_by_role("button", name="审批", exact=True).click()
        pg.wait_for_timeout(500)
        chk("UP1 门 toast verbatim(旧 :44 全角)", "请选择一条审核信息！" in msg_text(pg),
            f"msg={msg_text(pg)[:80]!r}")
        pane.locator("tbody tr", has_text="probe409单元").first.click()
        pg.wait_for_timeout(400)
        pane.get_by_role("button", name="审批", exact=True).click()
        pg.wait_for_timeout(700)
        chk("UP1 审批弹窗开", dlg().count() == 1 and "退休待遇审批" in dlg().locator(".el-dialog__title").inner_text())
        a106 = dlg().locator(".el-form-item:has-text('审批额度') input").first
        chk("UP1 atc106 行预填(承载形变申报)", a106.input_value() == "8888.88", f"got={a106.input_value()!r}")
        a106.fill("9999.99")
        dlg().get_by_role("button", name="保存", exact=True).click()
        pg.wait_for_timeout(900)
        chk("UP1 保存 toast verbatim(旧 :42)", "保存成功" in msg_text(pg), f"msg={msg_text(pg)[:80]!r}")
        chk("UP1 弹窗关(保存后刷新)", dlg().count() == 0)
        ok_p = len(posts83e) == 1
        pl1 = json.loads(posts83e[0][1])["rows"][0] if ok_p else {}
        chk("UP1 POST 载荷 atc105='2'", pl1.get("atc105") == "2", f"got={pl1.get('atc105')!r}")
        chk("UP1 POST 载荷 atc106=9999.99", pl1.get("atc106") == "9999.99", f"got={pl1.get('atc106')!r}")
        chk("UP1 POST 载荷 aae 族五件齐", all(pl1.get(k) for k in ("aae211", "aae217", "aae219", "aae220", "aae222")))
        chk("UP1 POST 载荷 aae236=今日", str(pl1.get("aae236", ""))[:10] == TODAY, f"got={pl1.get('aae236')!r}")
        db1 = sql(f"SELECT atc105, atc106, aae211, aae217, aae219, aae220, aae222, "
                  f"to_char(aae236,'YYYY-MM-DD') FROM tc10 WHERE atc100={K10[0]}")
        exp1 = "2|9999.99|" + "|".join(str(pl1.get(k)) for k in ("aae211", "aae217", "aae219", "aae220", "aae222")) + "|" + TODAY
        chk("UP1 DB 七件+日期落库==载荷", db1 == exp1, f"got={db1!r} exp={exp1!r}")
        # UP2 批量: 逐行勾选 2 夹具行(禁表头全选——页1含真实行, run3 实伤 8 行已回源修复·恒行=全选
        # 只许在净页/夹具独占页用)→批量审批→rows=2→DB 两行 atc105='2'
        rows_fx = pane.locator("tbody tr", has_text="probe409单元")
        nfx = rows_fx.count()
        for i in range(nfx):
            rows_fx.nth(i).locator(".el-checkbox").first.click()
            pg.wait_for_timeout(350)
        chk("UP2 勾选恰两夹具行", nfx == 2, f"nfx={nfx}")
        n83 = len(posts83e)
        pane.get_by_role("button", name="批量审批").click()
        pg.wait_for_timeout(900)
        chk("UP2 保存 toast", "保存成功" in msg_text(pg), f"msg={msg_text(pg)[:80]!r}")
        ok_b = len(posts83e) == n83 + 1
        rows_b = json.loads(posts83e[-1][1])["rows"] if ok_b else []
        chk("UP2 POST rows 长度=2(按勾选集)", len(rows_b) == 2, f"n={len(rows_b)}")
        chk("UP2 POST 行 atc105='2' 全量", all(r.get("atc105") == "2" for r in rows_b))
        d2 = sql(f"SELECT atc105 FROM tc10 WHERE atc100 IN {K10} ORDER BY atc100")
        chk("UP2 DB 两行 atc105='2'", d2 == "2\n2", f"got={d2!r}")
        # UP3 空选门: reload 清选→批量审批→半角 verbatim+零 POST
        pg.reload(wait_until="networkidle")
        pg.wait_for_timeout(700)
        pane = pg.locator("#pane-tdiu")
        pg.wait_for_selector("#pane-tdiu tbody tr", timeout=15000)
        n83 = len(posts83e)
        pane.get_by_role("button", name="批量审批").click()
        pg.wait_for_timeout(500)
        chk("UP3 空选门 toast verbatim(旧 :71 半角)", "请至少选择一条数据!" in msg_text(pg),
            f"msg={msg_text(pg)[:80]!r}")
        chk("UP3 零 POST", len(posts83e) == n83)

        # ── U5 杂项 ──
        chk("U5 零 pageerror/崩词", not errs, "; ".join(errs[:3]))
        chk("U5 零业务 4xx", not badresp, "; ".join(badresp[:3]))
        br.close()
except SystemExit:
    raise
except Exception as e:
    import traceback
    traceback.print_exc()
    fails.append(f"EXC {type(e).__name__}: {str(e)[:120]}")
    clean = False

post = {s: sql(f"SELECT last_value FROM {s}") for s in SQ}
audit1 = sql("SELECT COUNT(1) FROM wb_audit_log WHERE action NOT LIKE 'auth:%'")  # 单585 改④: 排除登录腿 auth 行(登录留痕非业务写腿·Δ 互恰=业务 POST 数)
deltas = {s: (int(post[s]) - int(pre[s]) if post[s] is not None and pre[s] is not None and post[s].strip() != "" and pre[s].strip() != "" else "n/a") for s in SQ}
print(f"S9 发号器 delta 分记(如实·夹具显式键预期零耗): {deltas}")
chk("S9 发号器 delta=0(显式键零耗)", all(d == 0 for d in deltas.values()), str(deltas))
stray = sql(f"SELECT COUNT(1) FROM tc10 WHERE aae236 >= CURRENT_DATE AND atc100 NOT IN {K10}")
chk("S9 零误伤守卫(非夹具 tc10 行今日语零)", stray == "0", f"stray={stray}")
print(f"S9 audit 留痕 delta(interaction POST 留痕·不清场如实申报): {int(audit1) - int(audit0)}")
ok_clean = unfix()  # 异常腿也兜底清(255 课·显式键+marker 恒可清)
chk("S9 夹具清场全零", ok_clean)

print(f"\n== ui409 {RUN} @ {BASE}: PASS={npass} FAIL={len(fails)} ==")
for f in fails:
    print("FAIL:", f)
sys.exit(0 if not fails else 1)
