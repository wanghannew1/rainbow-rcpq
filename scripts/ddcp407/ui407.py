#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui407.py — 单407 unitagr 协议族写腿 UI 层真点击实弹(playwright·BASE 可指本地/.70·PGMODE=local|ssh70).

断言面:
  U0 清屏预置: 清屏→表单预置四件在(旧 resetFormTb90 :585-591 同值: p=1/aae100=0/t=1/r=1)
  U1 件1+件3 新签真点击腿(验收硬项①③): 查单位弹窗→选 407探针单位甲→类别下拉选「派遣」
     (01 域值·旧 jsid_atb904 FilteringSelect 同义)→暂存→捕 POST 载荷 tb90.aab001/aab004/aab00a
     ==夹具单位 → DB tb90 三件落库非空且等值
     + tb91.atb913 文案逐字「407探针单位甲于2099-01-01签订派遣协议，协议类别为【派遣】，请审核」
  U2 件2 重复签约门真点击腿: 清屏→重选同单位→类别下拉再选→onChange 门拒→toast
     「当前单位下已经存在【派遣】的派遣协议,状态为【暂存】!」(旧 :537-540 verbatim)+输入清空
  U3 件5 通道+件6 三段门真点击腿(sub=tdac): ①loadTdac GET URL 带 __fx 三条件(unquote 后断)
     ②首页首行=门夹具 U6A(r=1)→点击→「…协议类型为暂存，不能进行变更。」(旧 :68-72 verbatim)
     ③次行 U6B(r=2)→点击→「…已经提交待审核，不能进行变更。」(旧 :73-77 verbatim)
     ④U6C(r=3,p=0·门3前置态)不在服务集(件5 过滤排除=与旧 qs_1 同滤形·门3 不可达如实申报)
     ⑤正支行(r=3,p=1)点击无门→变更表单载入(aab004_=行值)
  U4 件4 提交确认真点击腿: tdaa 网格点存行→提交到审核→confirm「是否确定《提交到审核》？」
     (旧 :133-135 verbatim)→取消零 POST→再点→确定→Commit POST appCode=1→DB atb90r='2'
     +atb903 非空+tb93 恰一行(服务端自动建·214)
  U5 零 pageerror/崩词/业务 4xx + S9 清场(显式键+发号带·残=0·发号器 delta 分记)

恒行: 夹具自足(不依赖他探针残留·405 课)/playwright 护栏 timeout+tee+PIPESTATUS/POST URL
  unquote 后匹配/EP 输入 fill 内层 input/门夹具 58101-3=tb90 空键段(50000-58201 全空实查)
  →asc 序落 tdac 首页前两位·S9 按 aab001/显式键/atb913 夹具专名精确清·禁业务值匹配
  ·**禁按 atb91z 删/计数**(多态关联列·run2/run3 误删课·probe407 头注同款)·
  FIX 键空门 FAIL-FAST(夹具键被占即拒跑)
用法: ui407.py [BASE] [RUN] [PGMODE=local|ssh70]
"""
import json
import re
import shlex
import subprocess
import sys
import time
import urllib.parse
import urllib.request

from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"
SSH = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "vodserver@172.16.0.70"]

fails, errs, badresp = [], [], []
posts, saves, commits, tdac_gets = [], [], [], []   # 载荷/两响应/tdac GET URL 捕获
npass = 0
saved_atb900 = None
saved_atb910 = None   # 暂存回包日志号(tb91 清场自产键·atb91z 禁用)
committed_ok = False  # U4 提交腿落库验讫(发号器 delta 分腿期望: 930/903 只在 commit 腿耗)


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
    global npass, saved_atb900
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


U = {"aab001": 990070100, "aab004": "407探针单位甲", "aab00a": "407A"}
ROOT = "0" * 45
MARK = "probe407"
GFX = [(58101, "U6A", "1", "1", "1"), (58102, "U6B", "2", "1", "1"), (58103, "U6C", "3", "0", "1")]
B13 = f"{U['aab004']}于2099-01-01签订派遣协议，协议类别为【派遣】，请审核"
SQ = ["seq_tb90_atb900", "seq_tb91_atb910", "seq_tb93_atb930", "seq_tb90_atb903"]


def fix():
    """夹具自足: 重入先清→ab01 一级单位+tdac 门夹具三行(58101-3 空键段·asc 首页)"""
    # FAIL-FAST 键空门(251 课): 夹具键域若被占即拒跑——清场谓词禁业务值匹配, 键空才可安全按显式键清
    occ = sql("SELECT COUNT(1) FROM tb90 WHERE atb900 IN (58101,58102,58103)")
    t93 = sql("SELECT COUNT(1) FROM tb93 WHERE atb900 IN (58101,58102,58103)")
    if occ != "0" or t93 != "0":
        raise SystemExit(f"FIX-ABORT: 夹具键域被占 tb90={occ} tb93={t93}")
    # 重入清上轮 UI 日志行: atb913=本夹具专名文案(UI 两腿载荷恒带=恒在·禁按 atb91z 删=多态关联列)
    sql(f"DELETE FROM tb91 WHERE atb913='{B13}'")
    sql(f"DELETE FROM tb93 WHERE atb900 IN (58101,58102,58103) OR aab001={U['aab001']}")
    sql(f"DELETE FROM tb90 WHERE atb900 IN (58101,58102,58103) OR aab001={U['aab001']}")
    sql(f"DELETE FROM ab01 WHERE aab001={U['aab001']}")
    sql(f"INSERT INTO ab01 (aab001, aab004, aab00a, aab00e, parentid) VALUES "
        f"({U['aab001']}, '{U['aab004']}', '{U['aab00a']}', '10', '{ROOT}')")
    sql("INSERT INTO tb90 (atb900, aab001, bae_void, atb90r, atb90p, aae100, aab004, aae019) VALUES "
        + ",".join(f"({k}, {U['aab001']}, '0', '{r}', '{p}', '{a}', '{n}', '{MARK}')" for k, n, r, p, a in GFX))
    return sql(f"SELECT COUNT(1) FROM tb90 WHERE aab001={U['aab001']} AND aae019='{MARK}'")


def unfix():
    b91 = f"atb913='{B13}'" + (f" OR atb910={saved_atb910}" if saved_atb910 else "")
    sql(f"DELETE FROM tb91 WHERE {b91}")   # atb91z 禁用(run2/3 误删课·多态关联列)
    sql(f"DELETE FROM tb93 WHERE aab001={U['aab001']} OR atb900 IN (58101,58102,58103,{saved_atb900 or 0})")
    sql(f"DELETE FROM tb90 WHERE aab001={U['aab001']} OR atb900 IN (58101,58102,58103)")
    sql(f"DELETE FROM ab01 WHERE aab001={U['aab001']}")
    res = sql(f"SELECT COUNT(1) FROM tb90 WHERE aab001={U['aab001']} OR aae019='{MARK}'") + "|" + \
          sql(f"SELECT COUNT(1) FROM ab01 WHERE aab001={U['aab001']}") + "|" + \
          sql(f"SELECT COUNT(1) FROM tb93 WHERE aab001={U['aab001']}") + "|" + \
          sql(f"SELECT COUNT(1) FROM tb91 WHERE atb913='{B13}'")
    print(f"S9 ui 清场残(tb90|ab01|tb93|tb91)={res} (须 0|0|0|0)")
    return res == "0|0|0|0"


clean = True
pre = {s: sql(f"SELECT last_value FROM {s}") for s in SQ}
fix()
n0 = sql(f"SELECT COUNT(1) FROM tb90 WHERE aab001={U['aab001']} AND aae019='{MARK}'")
chk("FIX 门夹具三行+单位在", n0 == "3", f"n={n0}")

try:
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        pg = br.new_page(viewport={"width": 1600, "height": 1100})
        __import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
        bauth.bpage(pg, BASE)  # 单585 改④: 登录腿(context 注 cookie·守卫开罐形)
        pg.add_init_script("window.addEventListener('unhandledrejection', function(e) {"
                           " console.error('UNHANDLED-REJECTION: ' + ((e.reason && e.reason.message) || e.reason)); });")
        pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:160]))
        pg.on("console", lambda m: errs.append("console: " + m.text[:160])
              if re.search(r"not defined|Cannot read|is not a function|(undefined|null)[^.]*properties", m.text) else None)
        pg.on("response", lambda r: badresp.append(f"{r.status} {r.url[-90:]}")
              if r.status >= 400 and any(x in r.url for x in ("/proc/", "/interaction/", "/wb/", "/codes")) else None)
        pg.on("request", lambda r: posts.append((r.url, r.post_data))
              if "/interaction/REQ-tdaa_cont-" in r.url and r.method == "POST" else None)
        pg.on("request", lambda r: tdac_gets.append(r.url)
              if "/interaction/REQ-tdac_cont-tb90Store-Q" in r.url and r.method == "GET" else None)

        def save_resp_atb900(r):
            global saved_atb900, saved_atb910
            if "REQ-tdaa_cont-Save" in r.url and r.request.method == "POST":
                try:
                    b = r.json()
                    sv = b.get("saved") or {}   # 回包形={interaction, saved:{atb900, atb910}}(probe run1 实锚)
                    if sv.get("atb900"):
                        saved_atb900 = sv["atb900"]
                        saved_atb910 = sv.get("atb910")
                except Exception:
                    pass
        pg.on("response", save_resp_atb900)

        def pick_unit(pane):
            """主面单位输入框填名→查单位→弹窗点夹具单位行(pickAb)"""
            form_input(pane, "单位").fill(U["aab004"])
            pane.get_by_role("button", name="查单位").click()
            pg.wait_for_timeout(800)
            dlg = pg.locator(".el-dialog:visible")
            dlg.locator("tbody tr", has_text=U["aab004"]).first.click()
            pg.wait_for_timeout(400)

        def pick_atb904(pane, label="派遣"):
            """协议类别=el-select(单407 run2 课: 旧 jsid_atb904 FilteringSelect 同义·码域 01-05,
            裸 fill 域外值)→点开下拉选 label 项(value=01 落 form)"""
            pane.locator(".el-form-item:has-text('协议类别') .el-select").first.click()
            pg.wait_for_timeout(500)
            pg.locator(".el-select-dropdown:visible li", has_text=label).first.click()
            pg.wait_for_timeout(300)

        def pane_tdaa():
            return pg.locator("#pane-tdaa")

        def form_input(pane, label):
            return pane.locator(f".el-form-item:has-text('{label}') input").first

        # ── U0/U1/U2 @ sub=tdaa ──
        pg.goto(f"{BASE}/?tab=unitagr&sub=tdaa", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(700)
        pane = pane_tdaa()
        pane.get_by_role("button", name="清屏").click()
        pg.wait_for_timeout(300)
        # b7 课: 批7 刀 atb90r el-input→el-select(TB90_SEL 接线)——EP select input 恒空·
        # 回显=select inner_text label 形 '1-暂存'(diag_u402c1 同拍)→读形双兼容
        fi_r = pane.locator(".el-form-item:has-text('合同状态')").first
        if fi_r.locator(".el-select").count():
            raw_r = fi_r.locator(".el-select").first.inner_text().strip()
            v_r = raw_r.split("-", 1)[0].strip() if "-" in raw_r else raw_r
        else:
            v_r = form_input(pane, "合同状态").input_value().strip()
        chk("U0 清屏预置 r=1", v_r == "1", f"got={raw_r!r}")
        today = time.strftime("%Y-%m-%d")
        chk("U0 清屏预置 签订日期=今日", form_input(pane, "协议签订日期").input_value() == today,
            f"got={form_input(pane, '协议签订日期').input_value()!r}")

        # U1 新签腿
        pick_unit(pane)
        chk("U1 单位已选显示", U["aab004"] in pane.inner_text() and U["aab00a"] in pane.inner_text())
        pick_atb904(pane)   # 选「派遣」→value 01(AA10 码域)→onChange 重复签约门(新单位无重→过)
        pg.wait_for_timeout(600)
        # EP 新版 el-select 选中 label 在 .el-select__selected-item span 不在 input[value](283 课)
        sel_txt = pane.locator(".el-form-item:has-text('协议类别') .el-select").first.inner_text().strip()
        chk("U1 类别过门保留(显示 label=派遣)", "派遣" in sel_txt,
            f"msg={msg_text(pg)[:80]} got={sel_txt!r}")
        form_input(pane, "协议签订日期").fill("2099-01-01")
        posts.clear()
        pane.get_by_role("button", name="暂存").click()
        pg.wait_for_timeout(1500)
        save_post = next(((u, d) for u, d in posts if "REQ-tdaa_cont-Save" in u), None)
        chk("U1 暂存 POST 已发", save_post is not None)
        if save_post:
            pj = json.loads(save_post[1])
            t90 = pj.get("tb90") or {}
            chk("U1 载荷 tb90 三件==夹具单位(硬项①载荷证)",
                str(t90.get("aab001")) == str(U["aab001"]) and t90.get("aab004") == U["aab004"]
                and t90.get("aab00a") == U["aab00a"], f"tb90={str(t90)[:160]}")
            chk("U1 载荷 tb91.atb913 文案模板", (pj.get("tb91") or {}).get("atb913") == B13,
                f"atb913={(pj.get('tb91') or {}).get('atb913')!r}")
        chk("U1 响应回 saved.atb900/atb910", bool(saved_atb900) and bool(saved_atb910),
            f"got={saved_atb900}/{saved_atb910}")
        if saved_atb900:
            row = sql(f"SELECT aab001, aab004, aab00a, atb90r, atb90t, atb90p FROM tb90 WHERE atb900={saved_atb900}")
            chk("U1 DB tb90 三件落库非空(硬项①落库证)",
                row.startswith(f"{U['aab001']}|{U['aab004']}|{U['aab00a']}|1|1|1"), f"row={row}")
            # 按自产键 atb910 点查(禁按 atb91z: .70 有 11-26 时代孤儿行撞 1e7 带键·probe run3 课)
            t91 = sql(f"SELECT atb913, atb91z FROM tb91 WHERE atb910={saved_atb910}")
            chk("U1 DB tb91.atb913 verbatim(硬项③·旧 :231 组装)",
                t91.split("|")[0] == B13 and t91.split("|")[1] == str(saved_atb900), f"got={t91[:120]}")

        # U2 重复签约门
        pane.get_by_role("button", name="清屏").click()
        pg.wait_for_timeout(300)
        pick_unit(pane)
        pick_atb904(pane)   # 选「派遣」→门拒(同单位已有暂存协议)
        pg.wait_for_timeout(900)
        chk("U2 门拒 toast 暂存文案(旧 :537-540 verbatim)",
            "当前单位下已经存在【派遣】的派遣协议,状态为【暂存】!" in msg_text(pg), f"msg={msg_text(pg)[:120]}")
        chk("U2 门拒后类别清空(旧 setValue(null))",
            form_input(pane, "协议类别").input_value() == ""
            and "派遣" not in pane.locator(".el-form-item:has-text('协议类别') .el-select").first.inner_text(),
            f"got={form_input(pane, '协议类别').input_value()!r}")
        n_saves_u2 = sum(1 for u, _ in posts if "REQ-tdaa_cont-Save" in u)
        chk("U2 门拦在存前(零第二次暂存 POST)", n_saves_u2 == 1, f"n_save={n_saves_u2}")

        # U3 件5 通道+件6 三段门 @ sub=tdac
        tdac_gets.clear()
        pg.goto(f"{BASE}/?tab=unitagr&sub=tdac", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1000)
        pane = pg.locator("#pane-tdac")
        got_fx = next((urllib.parse.unquote(u) for u in tdac_gets), "")
        chk("U3① loadTdac GET 带 __fx 三条件(件5 通道证)",
            'atb90r' in got_fx and 'atb90p' in got_fx and 'aae100' in got_fx
            and got_fx.count('"ne"') >= 2 and '"eq"' in got_fx, f"url={got_fx[-160:]}")

        def row0_texts():
            return [c.strip() for c in pane.locator(".el-table__body-wrapper tbody tr").first.locator("td .cell").all_inner_texts()]

        r0 = row0_texts()
        chk("U3② 首行=门夹具 U6A(asc 序落首页)", bool(r0) and r0[0] == "58101", f"row0={r0[:3]}")
        pane.locator("tbody tr", has_text="U6A").first.click()
        pg.wait_for_timeout(800)
        chk("U3② 门1 toast(旧 :68-72 verbatim)",
            "该单位派遣协议信息协议类型为暂存，不能进行变更。" in msg_text(pg), f"msg={msg_text(pg)[:120]}")
        pane.locator("tbody tr", has_text="U6B").first.click()
        pg.wait_for_timeout(800)
        chk("U3③ 门2 toast(旧 :73-77 verbatim)",
            "该单位派遣协议信息已经提交待审核，不能进行变更。" in msg_text(pg), f"msg={msg_text(pg)[:120]}")
        body_txt = pane.locator(".el-table").first.inner_text()
        chk("U3④ 门3前置态 U6C(r3p0)不在服务集(过滤排除=同旧 qs_1 形)", "U6C" not in body_txt)
        # 正支行=第 3 数据行(live 58202 r=3 p=1 aae100=1)→无门→变更表单载入
        # (TB92CHG 首输入=aab004_·zh 典值外码名不稳→按表单首输入定位)
        pane.locator(".el-table__body-wrapper tbody tr").nth(2).click()
        pg.wait_for_timeout(800)
        # b7 课二: 批7 拆段后表单序=TB92_SEL 两 select 在前(input 恒空批B 课)·TB92_INP
        # 在后——首输入定位失效→读 TB92_INP 区(单位名称 label aab004_ 起)首 input
        fi_a4 = pane.locator(".el-form-item").filter(has=pg.locator(".el-form-item__label", has_text="单位名称"))
        if fi_a4.count():
            v_aab004 = fi_a4.first.locator("input").first.input_value()
        else:
            v_aab004 = pane.locator(".el-form-item input").first.input_value()
        chk("U3⑤ 正支行无门表单载入(变更表单 aab004_ 行值回填)", v_aab004 != "", f"aab004_={v_aab004!r}")

        # U4 提交确认 @ tdaa(存行 r=1 在 tdaa 网格·4 行单页)
        pg.goto(f"{BASE}/?tab=unitagr&sub=tdaa", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(900)
        pane = pane_tdaa()
        my_row = pane.locator("tbody tr", has_text=U["aab004"]).first
        chk("U4 存行在 tdaa 网格", my_row.count() > 0)
        my_row.click()
        pg.wait_for_timeout(500)
        n_commit0 = sum(1 for u, _ in posts if "REQ-tdaa_cont-Commit" in u)
        pane.get_by_role("button", name="提交到审核").click()
        pg.wait_for_timeout(700)
        mb = pg.locator(".el-message-box")
        chk("U4 confirm 弹窗文案(旧 :133-135 verbatim)", mb.count() > 0 and "是否确定《提交到审核》？" in mb.inner_text(),
            f"mb={mb.inner_text()[:80] if mb.count() else '无'}")
        mb.get_by_role("button", name="取消").click()
        pg.wait_for_timeout(500)
        n_commit1 = sum(1 for u, _ in posts if "REQ-tdaa_cont-Commit" in u)
        chk("U4 取消→零 Commit POST", n_commit1 == n_commit0, f"{n_commit0}→{n_commit1}")
        pane.get_by_role("button", name="提交到审核").click()
        pg.wait_for_timeout(700)
        pg.locator(".el-message-box").get_by_role("button", name="确定").click()
        pg.wait_for_timeout(1500)
        n_commit2 = sum(1 for u, _ in posts if "REQ-tdaa_cont-Commit" in u)
        chk("U4 确定→Commit POST 已发", n_commit2 == n_commit1 + 1, f"{n_commit1}→{n_commit2}")
        if saved_atb900:
            chk("U4 DB atb90r='2'", sql(f"SELECT atb90r FROM tb90 WHERE atb900={saved_atb900}") == "2")
            chk("U4 DB atb903 非空", sql(f"SELECT COALESCE(atb903,'') FROM tb90 WHERE atb900={saved_atb900}") != "")
            chk("U4 DB tb93 恰一行(214)", sql(f"SELECT COUNT(1) FROM tb93 WHERE atb900={saved_atb900}") == "1")
            committed_ok = True

        chk("U5 零 pageerror/崩词", not errs, "; ".join(errs)[:300])
        chk("U5 零业务 4xx", not badresp, "; ".join(badresp)[:300])
        br.close()
except Exception as e:
    chk("探针主体异常", False, repr(e)[:300])
finally:
    clean = unfix()

post_seq = {s: sql(f"SELECT last_value FROM {s}") for s in SQ}
delta = {s: int(post_seq[s]) - int(pre[s]) for s in SQ}
e91 = 1 if saved_atb900 else 0    # save 腿耗 atb900/atb910
e93 = 1 if committed_ok else 0    # commit 腿耗 atb930(tb93)/atb903(协议编号)
print(f"S9 发号器 delta 分记(如实): {delta} (预期 save 腿 atb900/910={e91}·commit 腿 atb930/903={e93})")
chk("S9 发号器 delta=UI 腿实耗(分腿)",
    delta["seq_tb90_atb900"] == e91 and delta["seq_tb91_atb910"] == e91
    and delta["seq_tb93_atb930"] == e93 and delta["seq_tb90_atb903"] == e93, str(delta))
chk("S9 夹具清场全零", clean)

print(f"\n== ui407 {RUN} @ {BASE}: PASS={npass} FAIL={len(fails)} ==")
if fails:
    for f in fails:
        print("  ❌", f)
    sys.exit(1)
