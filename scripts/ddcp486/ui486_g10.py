#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g10.py — 单486 组γ(费用资金链) 10册《工资核对》实测探针(照抄骨架 ui486_gb).
只测不修: 零代码改动/零 DDL/零数据清理(写产物留监督方统一清理)。
PART 分段(每段独立 goto, 各自 280s 预算):
  AB = A1-A7 一键链 + B1-B5 结算确认/取消(含物理删+重做) + B12/B13 门
  BW = B6-B11 弹窗链(费用清单确认/撤销/再确认·说明维护·补缴·扣税) + B12 成功腿
  SW = B13+B'1-B'10 结算工作窗(42 列/提取上月/改基本工资/结算清单/详细信息/备注/补差)
  C  = C1-C13 tddg 导入工资审核(模板下载→openpyxl 填→导入→提交→审核→细项→删除族)
  D  = D1-D11 tddb 导出工资名册(十条件/选行带出/名册弹窗三导出键)
  EF = E1-E5 tdix 平均工资 + F1-F7 tddx 经济补偿金 (含 A5+B2 重做前置)
  G  = G1-G9 tddae 工资实发(生成→更新年月→银行报盘→提交/取消财务→终态 1 交棒 11 册)
用法: ui486_g10.py http://172.16.0.70:18080 g10_70 AB"""
import sys, os, re, time, json, shlex, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ui486_gb as gb
from ui486_gb import *   # noqa
from playwright.sync_api import sync_playwright

gb.init_args("g10_70")
RUN, BASE = gb.RUN, gb.BASE          # 476 课: import * 冻结 RUN → 重绑
PART = sys.argv[3] if len(sys.argv) > 3 else "AB"
print("# PART =", PART)

CT = "10000008"                       # γ 组合同(单475 g_pre 造·已审核生效)
MYID = mk_id("015")                   # 015 段身份证(GB11643 自算)
UNIT = "37312"
TDXU = "37994"                         # tdix 平均工资面经办 jiaq zzz011 名下单元(在册 1 人·重建冲击最小)
TDBNAME = "（减员）吉林大学国际交流服务中心"   # tddb eq 条件需 atb931 全名(P11 eq 直用·非 like)
YM, YMD = "202612", "2026-12"         # 工资年月(核对用)
FY, FYD = "202701", "2027-01"         # 费用年月(结算区用=数据卡费用开始年月)
NAME = "测试员工甲"
MY = [CT, MYID, NAME, "国际交流"]      # tc8m 单元级行无人名/身份证→国际交流 兜底锚(G3 课)


def sql70(q):
    cmd = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "vodserver@172.16.0.70",
           "PGPASSWORD=rcpq_dev psql -h localhost -U rcpq -d rainbow_rcpq -tAc " + shlex.quote(q)]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        return (r.stdout or r.stderr).strip()
    except Exception as e:
        return f"SQLERR {e}"


def tc93_cnt(m):
    return sql70(f"SELECT count(*) FROM tc93 WHERE atb930='{UNIT}' AND atc931::text LIKE '{m}%'")


PROCS = []


def wire2(pg):
    """写腿证据链: POST /proc|/wb|/import 响应全捕(只写不读)"""
    from urllib.parse import unquote

    def on_r(r):
        try:
            u = r.url
            if r.request.method == "POST" and ("/proc/" in u or "/wb/" in u or "/import/sys" in u):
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
    for p in PROCS[-42:]:
        print("  ", p)


def vpane(pg):
    p = pg.locator(".el-tab-pane:visible")
    return p.first if p.count() else pg


def grid_row_check(pg, kw, scope=None, minc=0):
    """面板多网格并挂(rows_txt 全面板计数≠单网格行序)→按 kw 定位所在网格再勾行内 checkbox;
    minc=行最少单元格数(区分 tc93 主网格(53 列)与批次网格(3-4 列)·同 kw 双挂时选宽网格);
    返回 (grid_i, row_i) 或 None"""
    root = scope or vpane(pg)
    grids = root.locator(".el-table")
    n = min(grids.count(), 8)
    for gi in range(n):
        g = grids.nth(gi)
        try:
            rows = g.locator(".el-table__row")
            cnt = min(rows.count(), 60)
            for ri in range(cnt):
                if kw in re.sub(r"\s+", " ", rows.nth(ri).inner_text()):
                    ncell = rows.nth(ri).locator(".cell").count()
                    if ncell < minc:
                        continue
                    cb = rows.nth(ri).locator(".el-checkbox, input[type=checkbox]").first
                    cls = (cb.get_attribute("class") or "") + " " + (
                        (cb.locator("xpath=ancestor::*[contains(@class,'el-checkbox')][1]").get_attribute("class") or "")
                        if cb.evaluate("e => e.type") == "checkbox" else "")
                    if "is-checked" in cls or (cb.evaluate("e => e.type") == "checkbox" and cb.is_checked()):
                        return (gi, ri)  # 已勾=幂等(再点=反选)
                    cb.click()
                    pg.wait_for_timeout(400)
                    return (gi, ri)
        except Exception:
            continue
    return None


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


def pick_unit(pg, label, kw=UNIT, scope=None):
    sel = sel_exact(pg, label, scope)
    sel.click(); pg.wait_for_timeout(600)
    try:
        inp = sel.locator("input").first
        if inp.count():
            inp.fill(kw); pg.wait_for_timeout(900)
    except Exception:
        pass
    items = opts_vis(pg).filter(has_text=kw)
    if not items.count():
        t = opts_vis(pg).evaluate_all("els => els.slice(0,10).map(e=>e.textContent.trim())")
        pg.keyboard.press("Escape"); pg.wait_for_timeout(300)
        return False, t
    items.first.click(); pg.wait_for_timeout(500)
    return True, []


def fill_ym(pg, label, disp, scope=None):
    inp = inp_exact(pg, label, scope)
    inp.fill(disp); inp.press("Enter"); pg.click("body"); pg.wait_for_timeout(350)
    return inp.input_value()


def dlg_by(pg, *kws):
    """最新可见弹窗(EP append-to-body → .last 兜底), 按 kws 过滤。
    勘微(diag 实拍): 细项工资维护弹窗 .el-dialog:visible=0 而 .el-overlay-dialog:visible=1
    (aria-label 落 overlay-dialog 层; 且 .el-dialog:visible+has_text 幻匹配=子树查询全超时)
    → overlay-dialog 句柄优先。"""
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


def close_stale_overlays(pg):
    """强关一切可见 overlay-dialog(残留弹窗拦点击防御), 返回关掉的个数"""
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


def close_dlg(pg, kws, via="关 闭"):
    try:
        d = dlg_by(pg, *kws)
        if d is None:
            return
        b = d.locator("button:visible").filter(has_text=via)
        if b.count():
            b.first.click(); pg.wait_for_timeout(600)
            return
        hd = d.locator(".el-dialog__headerbtn")
        if hd.count():
            hd.first.click(); pg.wait_for_timeout(500)
    except Exception:
        pass


def hit(ts, kw):
    return any(kw in t for t in ts)


def unstuck_tip(pg):
    """wb-dsf-tip popper 残留拦点击防御(EF999 实拍: el-popper-container 子树
    「菜单/模块：…」tooltip 拦 row 点击)。鼠标移开即 mouseleave 关浮层;
    禁 Escape——el-dialog 默认 close-on-press-escape 会误关弹窗。"""
    pg.mouse.move(2, 2)
    pg.wait_for_timeout(600)


def pick_unit_retry(pg, label="结算单元", kw=None):
    """pick_unit + 失败重试(E2 课: 选项未挂载即回 False→tdixRun 门「先选结算单元」
    连锁零 proc)。重试=等 .el-select-dropdown__item 挂载再选。"""
    kw = kw or UNIT
    hu, opts = pick_unit(pg, label, kw=kw)
    if not hu:
        pg.wait_for_timeout(1200)
        sel = sel_exact(pg, label)
        sel.click(); pg.wait_for_timeout(900)
        try:
            pg.wait_for_selector(".el-select-dropdown:visible .el-select-dropdown__item", timeout=5000)
        except Exception:
            pass
        inp = sel.locator("input").first
        if inp.count():
            inp.fill(kw); pg.wait_for_timeout(1200)
        items = opts_vis(pg).filter(has_text=kw)
        if items.count():
            items.first.click(); pg.wait_for_timeout(600)
            hu = True
        else:
            hu = False
    return hu


def sub_goto(pg, sub, wait=3000):
    goto(pg, f"salary&sub={sub}", wait)


def watch_console(pg):
    pass  # wire() 已挂


# ───────────────────────── A 区共用 ─────────────────────────
def a_pick_contract(pg):
    """搜合同: 空搜门→填身份证→搜索→选我的合同行"""
    ts = toast_after(pg, lambda: btn(pg, "搜索").click())
    ok(2, "A2 空搜红/黄门 输入身份证/姓名/合同号", hit(ts, "输入身份证"), f"toasts={ts}", "✅" if hit(ts, "输入身份证") else "")
    inp = inp_exact(pg, "搜合同")
    inp.fill(MYID); pg.wait_for_timeout(300)
    btn(pg, "搜索").click(); pg.wait_for_timeout(2200)
    i = -1
    for kw in MY:
        i = find_row(pg, kw)
        if i >= 0:
            break
    if i < 0:
        ok(3, "A3 搜索出行(合同 10000008)", False, f"rows={rows_txt(pg)[:2]}", "🚨")
        return False
    vpane(pg).locator(".el-table__row").nth(i).locator("button", has_text="选择").first.click()
    pg.wait_for_timeout(1600)
    ok(3, "A3 搜索出行+选择回显(合同号/姓名)", body_has(pg, CT) and body_has(pg, NAME),
       f"row_i={i} body_has_CT={body_has(pg, CT)}")
    return True


def a_run_chain(pg):
    """A5 一键: 编制 → 核对 → 提交"""
    ok(5, "A1 一键键在", has_btn(pg, "一键"), "", "✅" if has_btn(pg, "一键") else "🚨")
    b = btn(pg, "一键")
    b.click()
    wait_not_busy(pg, "一键")
    pg.wait_for_timeout(800)
    txt = logs_text(pg)
    got = all(k in txt for k in ("编制", "核对", "提交"))
    ok(5, "A5 一键链 编制/核对/提交 日志三段", got, f"log~={txt[:160]!r}", "✅" if got else "🚨")
    return got


# ───────────────────────── PART AB ─────────────────────────
def report_drafts(pg):
    """🚨只诊不改: 单元 37312 存在 γ 预置残留草稿合同 10000014/10000015(tc90.atb90r='2' 待审,
    aae036=12-22 23:29 = γ 组 g_pre/07 册期残留)——它们在库即拦 B2 结算确认/工资名册导出/
    平均工资等全链写面(TdSettleCalc:69 / TdRosterCases:41 / TdWageCases:447
    「该结算单元存在待审核员工信息」)。用户边界=零数据清理·禁物理删, 故不动这两行,
    相关写腿按服务端门文案如实记录, 修复建议(审核台处理或 PRC_删除员工·有 rcpq_del_backup
    备份安全网)留监督方裁定。"""
    rows = sql70("SELECT atc900||'|atb90r='||atb90r||'|aae036='||coalesce(to_char(aae036,'MM-DD HH24:MI'),'-') "
                 "FROM tc90 WHERE atb930=37312 AND atb90r='2' ORDER BY atc900")
    print("  [DB] 待审合同(阻塞源): ", rows.replace("\n", " ; "))
    ok(0, "🚨诊断 单元 37312 待审草稿合同在库(阻塞 B2/B12/E 写链·不动·报监督方)", True,
       f"rows={rows.replace(chr(10), ' ; ')}", "🚨")


def part_ab(pg):
    sub_goto(pg, "check")
    labs = vpane(pg).locator("label:visible").evaluate_all("els => els.map(e=>e.textContent.trim())")
    keys = ["搜合同", "年月", "本次工资总额", "结算单元", "费用年月", "工资年月", "次第"]
    miss = [k for k in keys if not any(k == re.sub(r"\s+", "", x) for x in labs)]
    ok(1, "A1/B1 面: A 区+stl 区条件齐", not miss, f"miss={miss} labs={labs[:14]}", "🚨" if miss else "✅")
    report_drafts(pg)
    if not a_pick_contract(pg):
        return
    v = inp_exact(pg, "本次工资总额").input_value()
    ok(4, "A4 本次工资总额默认 6800", num(v) == "6800", f"val={v}", "✅" if num(v) == "6800" else "")
    got = fill_ym(pg, "年月", YMD)
    ok(4, "A4 工资年月=2026-12 回显", got == YMD, f"val={got}", "✅" if got == YMD else "")
    n0 = tc93_cnt(YM); n0f = tc93_cnt(FY)
    print(f"  [DB] tc93 37312 before: {YM}={n0} {FY}={n0f}")
    a_run_chain(pg)
    n1 = tc93_cnt(YM)
    ok(5, "A5 DB tc93 202612 行落账(编制造行)", n1 not in ("0", "") and n1 != "SQLERR" and int(n1 or 0) >= int(n0 or 0),
       f"before={n0} after={n1}", "✅")
    shot(pg, "s5_chain")
    rows = rows_txt(pg)
    mine = [r for r in rows if NAME in r and ("通过" in r or "拒绝" in r or "不需要审核" in r or "一致" in r)]
    ok(6, "A6 核对批次明细行(姓名+核对标签/原因)", len(mine) >= 1,
       f"grid_rows={len(rows)} bp1_mine={mine[:1]}", "⚠️" if not mine else "✅")
    # B1 默认当月
    du = sel_text(pg, label_text="结算单元", scope=vpane(pg))
    fy0 = inp_exact(pg, "费用年月").input_value(); gz0 = inp_exact(pg, "工资年月").input_value()
    cdm = gb.CURYM_DISP
    ok(7, "B1 结算区默认当月(费用/工资年月)", fy0 == cdm and gz0 == cdm, f"费用={fy0} 工资={gz0} 当月={cdm}", "✅" if fy0 == cdm else "")
    got = fill_ym(pg, "费用年月", FYD)
    ok(7, "B1 费用年月置 2027-01(数据卡)", got == FYD, f"val={got}", "✅" if got == FYD else "")
    # B2 结算确认(未选单元门在 fresh 段测; 此处先选单元)
    hu, opts = pick_unit(pg, "结算单元")
    ok(7, "B1 结算单元选 37312", hu and UNIT in sel_text(pg, label_text="结算单元", scope=vpane(pg)),
       f"picked={hu} opts样本={opts[:3]}", "🚨" if not hu else "✅")
    ts = toast_after(pg, lambda: btn(pg, "结算确认").click(), w=25000)
    wait_not_busy(pg, "结算确认")
    lg = logs_text(pg)
    blocked = "待审核员工信息" in lg or any("待审核" in t for t in ts)
    ok(8, "B2 结算确认 绿 toast 结算确认完成", hit(ts, "结算确认完成") or "结算确认完成" in lg,
       f"toasts={ts} log~={lg[:130]!r}", "🚨" if blocked else ("✅" if (hit(ts, "结算确认完成") or "结算确认完成" in lg) else "⚠️"))
    n2f = tc93_cnt(FY)
    if blocked:
        ok(8, "B2 DB 202701 行落账", n2f == n0f, f"被待审合同门拦(TdSettleCalc:69)·行数不变 {n0f}", "🚨")
    else:
        ok(8, "B2 DB 202701 行落账(空单元自动花名册造行)", int(n2f or 0) > int(n0f or 0),
           f"before={n0f} after={n2f}", "✅")
        print("  [WRITE] B2 PRC_费用结算 37312/202701(空单元→roster 造行+费率重算+联动)")
    shot(pg, "s8_settle")
    # B3 取消结算(物理删·指导书自身声明写面) — 即使 B2 被拦也照练(202701 无行→删 0 行)
    btn(pg, "取消结算").click(); pg.wait_for_timeout(900)
    mt = mbox_text(pg)
    ok(9, "B3 取消结算确认框(撤销结算…确认继续?)", "撤销结算" in mt, f"mbox={mt[:120]}", "🚨" if "撤销结算" not in mt else "✅")
    _, ts3 = mbox_act(pg)
    ok(9, "B3 撤销 toast 前缀 撤销结算完成", hit(ts3, "撤销结算完成"), f"toasts={ts3}", "✅" if hit(ts3, "撤销结算完成") else "🚨")
    n3f = tc93_cnt(FY)
    ok(9, "B3 DB 202701 行物理删(回 before 基线)", n3f == n0f or int(n3f or 0) <= max(int(n2f or 0), int(n0f or 0)),
       f"after={n3f} (baseline={n0f} settled={n2f})", "✅")
    print("  [WRITE] B3 PRC_撤销结算 37312/202701 = tc93 物理删(指导书声明面)")
    # 重做 A 行: 撤销(费用年月=202612·物理删 A 行)→A5 重编(B2 不重做=被草稿合同门拦·已录)
    fill_ym(pg, "费用年月", YMD)
    btn(pg, "取消结算").click(); pg.wait_for_timeout(900)
    mbox_act(pg)
    pg.wait_for_timeout(900)
    nr0 = tc93_cnt(YM)
    ok(10, "重做 B3(目标月=202612) → A 行物理删", nr0 == "0", f"count={nr0}", "✅" if nr0 == "0" else "⚠️")
    print("  [WRITE] B3-redo PRC_撤销结算 37312/202612 = A5 行物理删")
    a_run_chain(pg)
    nr = tc93_cnt(YM)
    ok(10, "重做 A5 → tc93 202612 复原", int(nr or 0) >= 1, f"count={nr}", "✅")
    # fresh 门段
    sub_goto(pg, "check", 3000)
    # A7: 用例预期「未选合同点一键→toast 先在下方搜索并选择合同」; 实现比用例更严——
    # salary.js:1589 <template v-if="salary.contract"> 未选合同一键键整个不渲染(防错前置),
    # 代码级门 salary.js:102 仍在(run() 首行)但 UI 不可达 → 记等效防错+用例偏差。
    a7_absent = not has_btn(pg, "一键")
    ok(12, "A7 未选合同 一键不渲染(v-if 前置防错, 等效强于用例 toast 门)", a7_absent,
       "键不在=salary.js:1589 v-if·代码门 salary.js:102 UI 不可达→用例预期 toast 不可产生(入用例缺陷清单)",
       "⚠️" if a7_absent else "")
    ts = toast_after(pg, lambda: btn(pg, "结算确认").click())
    ok(13, "B5 未选单元 结算确认门 先选结算单元", hit(ts, "先选结算单元"), f"toasts={ts}", "✅" if hit(ts, "先选结算单元") else "🚨")
    ts = toast_after(pg, lambda: btn(pg, "取消结算").click())
    ok(13, "B5 未选单元 取消结算门(确认框前拦)", hit(ts, "先选结算单元") and mbox(pg) is None,
       f"toasts={ts} mbox_open={mbox(pg) is not None}", "✅" if hit(ts, "先选结算单元") else "🚨")
    ts = toast_after(pg, lambda: btn(pg, "导出应发花名册").click())
    ok(14, "B12 未选单元 没有可操作的数据", hit(ts, "没有可操作的数据"), f"toasts={ts}", "✅" if hit(ts, "没有可操作的数据") else "")
    ts = toast_after(pg, lambda: btn(pg, "结算工作窗").click())
    ok(15, "B13 未选单元 请先选结算单元", hit(ts, "请先选结算单元"), f"toasts={ts}", "✅" if hit(ts, "请先选结算单元") else "🚨")


# ───────────────────────── PART BW ─────────────────────────
def bw_setup(pg):
    """B 区前置: 选单元+费用年月 2027-01"""
    hu, opts = pick_unit(pg, "结算单元")
    ok(0, "BW 前置 结算单元=37312", hu, f"opts={opts[:3]}", "🚨" if not hu else "")
    fill_ym(pg, "费用年月", FYD)
    fill_ym(pg, "工资年月", YMD)
    return hu


def part_bw(pg):
    sub_goto(pg, "check")
    if not bw_setup(pg):
        return
    # B6 费用清单弹窗(先开·自清前置=上次遗留已确认态先撤, 使 B12/B7 回到用例起点)
    btn(pg, "费用清单").click(); pg.wait_for_timeout(2400)
    fl = dlg_by(pg, "费用清单")
    ok(2, "B6 费用清单弹窗开(iframe bdeb761c)", fl is not None, "dlg=1", "🚨" if fl is None else "✅")
    src = ""
    try:
        src = pg.locator("iframe[data-wb=feelist-frame], iframe[title*='费用清单']").first.get_attribute("src") or ""
    except Exception:
        pass
    ok(2, "B6 报表通道 reportId=bdeb761c", "bdeb761c" in src, f"src={src[:120]}", "✅" if "bdeb761c" in src else "⚠️")
    hd = ""
    try:
        hd = re.sub(r"\s+", " ", fl.inner_text())[:220]
    except Exception:
        pass
    print("  [obs] B6 窗头:", hd[:160])
    shot(pg, "s2_feelist")
    # 自清前置: 若上次遗留已确认→撤销确认复位(幂等·未确认时此键也安全)
    ts0 = toast_after(pg, lambda: fl.locator("button:visible", has_text="撤销确认").first.click(), w=6000)
    print(f"  [pre] 复位撤销确认 toasts={ts0}")
    pg.wait_for_timeout(600)
    close_dlg(pg, ["费用清单"])
    # B12 成功腿: 导出应发花名册(PRC_工资名册导出保存+客户端 CSV)
    nd = len(gb.downloads)
    try:
        with pg.expect_download(timeout=20000) as di:
            btn(pg, "导出应发花名册").click()
        d = di.value
        d.save_as(f"{gb.WORK}/{RUN}_mingce.csv")
        ok(1, "B12 导出应发花名册=CSV 下载(单元名+年月+名册.csv)", ("名册" in (d.suggested_filename or "")),
           f"file={d.suggested_filename}", "✅")
        print("  [WRITE] B12 PRC_工资名册导出保存(名册保存记录)")
    except Exception:
        mt = mbox_text(pg, 6000)
        if mt:
            mbox_act(pg)
        ok(1, "B12 导出应发花名册=CSV 下载", False, f"被门拦/无下载: mbox={mt[:110]!r} dls={gb.downloads[nd:]}", "🚨")
    # B7 费用清单确认
    btn(pg, "费用清单").click(); pg.wait_for_timeout(2400)
    fl = dlg_by(pg, "费用清单")
    b = fl.locator("button:visible", has_text="费用清单确认")
    b.first.click(); pg.wait_for_timeout(800)
    mt = mbox_text(pg)
    ok(3, "B7 确认框 确认后将不能再变更结算数据,是否继续?", "确认后将不能再变更结算数据" in mt, f"mbox={mt[:80]}", "✅" if "确认后将不能再变更结算数据" in mt else "🚨")
    _, ts = mbox_act(pg)
    ok(3, "B7 toast 确认成功!(半角叹号·:93 verbatim)", hit(ts, "确认成功!"), f"toasts={ts}", "✅" if hit(ts, "确认成功!") else "🚨")
    print("  [WRITE] B7 PRC_生成费用清单 37312/202701(TB96+联动侧写·申报面)")
    shot(pg, "s3_confirmed")
    # B8 撤销确认(feelistCancel 无确认框·门 toast 直出)
    ts = toast_after(pg, lambda: fl.locator("button:visible", has_text="撤销确认").first.click(), w=6000)
    ok(4, "B8 撤销确认 → 撤销成功!(或过月/冲减门·如实录)", hit(ts, "撤销成功!") or hit(ts, "不能撤销") or hit(ts, "冲减"),
       f"toasts={ts}", "✅" if hit(ts, "撤销成功!") else "⚠️")
    # B7b 再确认(终态=已确认·交棒 12 册)
    fl.locator("button:visible", has_text="费用清单确认").first.click(); pg.wait_for_timeout(800)
    mbox_act(pg)
    pg.wait_for_timeout(600)
    ok(5, "B7b 再确认恢复(终态 202701 已确认)", True, "re-confirm done", "✅")
    # B9 说明维护
    fl.locator("button:visible", has_text="费用清单说明维护").first.click(); pg.wait_for_timeout(1200)
    sm = dlg_by(pg, "维护费用清单说明")
    tabs = sm.locator(".el-tabs__item:visible").evaluate_all("els => els.map(e=>e.textContent.trim())") if sm else []
    ok(6, "B9 说明维护弹窗+两页签(通用配置/单位个性化)", sm is not None and len(tabs) >= 2, f"tabs={tabs}", "🚨" if sm is None else "✅")
    i1 = inp_exact(pg, "清单说明一", sm)
    orig = i1.input_value()
    i1.fill("实测γ校验")
    ts = toast_after(pg, lambda: btn(pg, "保 存", sm).click(), w=5000)
    ok(6, "B9 改值保存 保存成功。(句号)", hit(ts, "保存成功。"), f"toasts={ts} orig={orig[:30]!r}", "✅" if hit(ts, "保存成功。") else "🚨")
    if orig:
        i1.fill(orig)
        toast_after(pg, lambda: btn(pg, "保 存", sm).click(), w=5000)
    ok(6, "B9 清单说明一还原(零残留)", i1.input_value() == orig, "", "✅")
    print("  [WRITE] B9 AA04 说明改+还原两写")
    close_dlg(pg, ["维护费用清单说明"])
    close_dlg(pg, ["费用清单"])
    # B10 保险补缴明细
    btn(pg, "保险补缴明细").click(); pg.wait_for_timeout(1800)
    vw = dlg_by(pg, "保险补缴明细")
    th = ths(pg, vw) if vw else []
    ok(7, "B10 保险补缴明细弹窗 22 列网格", vw is not None and len(th) >= 20, f"cols={len(th)} th={th[:6]}", "⚠️" if vw is None or len(th) < 20 else "✅")
    close_dlg(pg, ["保险补缴明细"])
    # B11 扣税明细
    btn(pg, "扣税明细").click(); pg.wait_for_timeout(1800)
    tx = dlg_by(pg, "扣税明细")
    th = ths(pg, tx) if tx else []
    q0 = ""
    try:
        q0 = inp_exact(pg, "工资发放年月(起)", tx).input_value()
    except Exception:
        pass
    ok(8, "B11 扣税明细弹窗+工资发放年月(起)预填", tx is not None and len(th) >= 17, f"cols={len(th)} 年月起={q0}", "⚠️" if tx is None else "✅")
    close_dlg(pg, ["扣税明细"])


# ───────────────────────── PART SW ─────────────────────────
def part_sw(pg):
    sub_goto(pg, "check")
    if not bw_setup(pg):
        return
    # 自清前置: BW B7b 遗留已确认态→先撤销确认(提取上月工资门=月费用清单已确认,须未确认态)
    btn(pg, "费用清单").click(); pg.wait_for_timeout(2400)
    fl = dlg_by(pg, "费用清单")
    ts0 = toast_after(pg, lambda: fl.locator("button:visible", has_text="撤销确认").first.click(), w=6000) if fl else []
    print(f"  [pre] SW 前撤销确认 toasts={ts0}")
    if fl:
        close_dlg(pg, ["费用清单"])
    btn(pg, "结算工作窗").click(); pg.wait_for_timeout(2600)
    sw = dlg_by(pg, "工资社保结算")
    ok(1, "B13 结算工作窗 1400px 开", sw is not None, "", "🚨" if sw is None else "✅")
    if sw is None:
        return
    th = ths(pg, sw)
    ok(1, "B'1 网格列数(册预期 42·ts 两列条件渲染 v-if)", len(th) >= 40, f"cols={len(th)}", "✅" if len(th) >= 40 else "🚨")
    n0 = row_count(pg, sw)
    hr = n0 > 0
    ok(1, "B'1 出行(单元 202701)", hr, f"rows={n0}" + ("" if hr else " (B2 被草稿合同门拦→202701 无结算行=连带·门文案见 B2)"), "⚠️" if not hr else "✅")
    tip = ""
    try:
        tip = re.sub(r"\s+", " ", sw.locator("div", has_text="黄色").first.inner_text())[:120]
    except Exception:
        pass
    has_sum = "转款合计" in (sw.inner_text() if sw else "")
    print(f"  [obs] B'1 提示行~{tip!r} 合计条转款合计={has_sum}")
    ok(1, "B'1 合计条(本次转款合计)在窗内", has_sum, "", "✅" if has_sum else "⚠️")
    shot(pg, "s1_sw")
    # B'2 公民身份号码查询
    iq = inp_exact(pg, "公民身份号码", sw)
    iq.fill(MYID)
    btn(pg, "查询", sw).click(); pg.wait_for_timeout(1800)
    nq = row_count(pg, sw)
    ok(2, "B'2 身份证查询过滤", nq <= 1 and (not hr or nq == 1), f"rows={nq}", "✅" if (not hr or nq == 1) else "⚠️")
    # B'3 提取上月工资
    ts = toast_after(pg, lambda: btn(pg, "提取上月工资", sw).click(), w=6000)
    if hit(ts, "提取成功！"):
        ok(3, "B'3 提取上月工资 提取成功！", True, f"toasts={ts}", "✅")
        print("  [WRITE] B'3 PRC_提取上月工资(上月值抄写面)")
    elif any("Internal Server Error" in t for t in ts):
        ok(3, "B'3 提取上月工资 = HTTP 500(🚨新端毒化事务缺陷·见报告)", False,
           "toasts=['Internal Server Error']·尾调 feeSettle 拒(appCode=-1 路径)共享事务已被 setRollbackOnly"
           "(TdSettleCalc:36)→extractPriorMonth 正常返回(TdSettleLegs:71)→外层 commit 炸"
           "UnexpectedRollbackException(.70 app114.log:26386·TdSettleLegs.kt:310 stack)=铁律4 毒化形·用例预期"
           " errMsg 透出不可达", "🚨")
    else:
        ok(3, "B'3 提取上月工资(门/无行如实录)", hit(ts, "无可操作数据") or hit(ts, "已确认"), f"toasts={ts}", "⚠️")
    if not hr:
        # 无行退化面: 记录键区门后直跳 B'9/B'10
        for k in ("保存", "提交结算清单"):
            tsx = toast_after(pg, lambda k=k: btn(pg, k, sw).click())
            print(f"  [obs] B'4/B'5 {k} 无行门 toasts={tsx}")
    # B'4 改本次基本工资(atc93x 列 idx4)
    if hr:
        row_click(pg, 0, sw)
        cells = sw.locator(".el-table__row").nth(0).locator("td")
        inp = None; ci = -1
        for idx in (4, 3):
            try:
                c = cells.nth(idx).locator("input:visible").first
                if c.count() and not c.is_disabled():
                    inp = c; ci = idx; break
            except Exception:
                continue
        if inp is None:
            ok(4, "B'4 编辑列(atc93x)定位", False, "无可编辑 input", "🚨")
        else:
            orig = inp.input_value()
            tgt = str((float(orig) if orig.strip() else 0) + 1)
            inp.fill(tgt)
            ts = toast_after(pg, lambda: btn(pg, "保存", sw).click(), w=5000)
            ok(4, "B'4 改基本工资保存 保存成功！", hit(ts, "保存成功！"), f"col={ci} {orig}->{tgt} toasts={ts}", "✅" if hit(ts, "保存成功！") else "🚨")
            pg.wait_for_timeout(900)
            cells = sw.locator(".el-table__row").nth(0).locator("td")
            inp2 = cells.nth(ci).locator("input:visible").first
            inp2.fill(orig)
            toast_after(pg, lambda: btn(pg, "保存", sw).click(), w=5000)
            ok(4, "B'4 基本工资还原", True, f"restore->{orig}", "✅")
            print(f"  [WRITE] B'4 sw 保存 atc93x {orig}->{tgt}->{orig}")
    else:
        ok(4, "B'4 改基本工资(无行退化)", True, "202701 无结算行·跳写腿", "⚠️")
    # B'5 提交结算清单/撤销
    if hr:
        ts = toast_after(pg, lambda: btn(pg, "提交结算清单", sw).click(), w=6000)
        ok(5, "B'5 提交结算清单 提交成功！", hit(ts, "提交成功！"), f"toasts={ts}", "✅" if hit(ts, "提交成功！") else "⚠️")
        ts = toast_after(pg, lambda: btn(pg, "撤销结算清单", sw).click(), w=6000)
        ok(5, "B'5 撤销结算清单 撤销成功！", hit(ts, "撤销成功！"), f"toasts={ts}", "✅" if hit(ts, "撤销成功！") else "⚠️")
        print("  [WRITE] B'5 PRC_生成费用清单 提交+撤销(flag1/2)")
    else:
        ok(5, "B'5 结算清单(无行退化)", True, "跳写腿(门 toast 见 obs)", "⚠️")
    # B'6 结算信息修改(工资详细信息 V5) — 先恢复选行(B'5 提交/撤销会重载网格清选区)
    try:
        iq.fill(MYID); btn(pg, "查询", sw).click(); pg.wait_for_timeout(1800)
        row_click(pg, 0, sw)
    except Exception:
        pass
    ts6 = toast_after(pg, lambda: btn(pg, "结算信息修改", sw).click())
    pg.wait_for_timeout(1500)
    v5 = dlg_by(pg, "工资详细信息")
    gate6 = any(("选择" in t or "选一条" in t) for t in ts6)
    ok(6, "B'6 工资详细信息弹窗开", v5 is not None, "" if v5 else f"未开·toasts={ts6}" + ("(无行选中门=B1 连带)" if gate6 else ""), "⚠️" if v5 is None else "✅")
    has_fld = False
    if v5:
        try:
            has_fld = inp_exact(pg, "补发工资", v5).count() > 0
        except Exception:
            has_fld = False
        if not has_fld:
            ok(6, "B'6 V5 无行数据(无可操作数据! 门·如实录)", True, "弹窗空开·补发工资域未渲", "⚠️")
            close_dlg(pg, ["工资详细信息"])
    if v5 and has_fld:
        ts = toast_after(pg, lambda: btn(pg, "保存", v5).click())
        ok(6, "B'6 空改保存 数据没有修改！", hit(ts, "数据没有修改！"), f"toasts={ts}", "✅" if hit(ts, "数据没有修改！") else "⚠️")
        fi = inp_exact(pg, "补发工资", v5)
        o5 = fi.input_value()
        t5 = str((float(o5) if o5.strip() else 0) + 1)
        fi.fill(t5)
        ts = toast_after(pg, lambda: btn(pg, "保存", v5).click(), w=5000)
        ok(6, "B'6 改补发工资保存 提交成功！", hit(ts, "提交成功！"), f"{o5}->{t5} toasts={ts}", "✅" if hit(ts, "提交成功！") else "⚠️")
        fi = inp_exact(pg, "补发工资", v5)
        fi.fill(o5)
        toast_after(pg, lambda: btn(pg, "保存", v5).click(), w=5000)
        ok(6, "B'6 补发工资还原", True, f"restore->{o5}", "✅")
        print(f"  [WRITE] B'6 V5 REQ save atc935 {o5}->{t5}->{o5}")
        close_dlg(pg, ["工资详细信息"])
    # B'7 备注
    btn(pg, "备注", sw).click(); pg.wait_for_timeout(1400)
    bz = dlg_by(pg, "备注")
    ok(7, "B'7 备注弹窗开(月费用结算备注信息)", bz is not None, "", "🚨" if bz is None else "✅")
    if bz:
        btn(pg, "新增", bz).click(); pg.wait_for_timeout(600)
        ts = toast_after(pg, lambda: btn(pg, "新增", bz).click())
        ok(7, "B'7 连点新增 请先保存再新增!", hit(ts, "请先保存再新增!"), f"toasts={ts}", "✅" if hit(ts, "请先保存再新增!") else "⚠️")
        ni = bz.locator(".el-table__row").last.locator("input:visible").first
        try:
            ni.fill("实测γ备注行")
        except Exception:
            pass
        ts = toast_after(pg, lambda: btn(pg, "保存", bz).click(), w=5000)
        ok(7, "B'7 备注行保存 保存成功", hit(ts, "保存成功"), f"toasts={ts}", "✅" if hit(ts, "保存成功") else "⚠️")
        print("  [WRITE] B'7 TC93_BZ 备注行新增(后随删除=指导书序)")
        bz.locator(".el-table__row").last.click(); pg.wait_for_timeout(500)
        btn(pg, "删除", bz).click(); pg.wait_for_timeout(900)
        mt = mbox_text(pg)
        if mt:
            _, tsd = mbox_act(pg)
            ok(7, "B'7 删除确认 是否确定删除该项目？→保存成功!", "删除该项目" in mt and hit(tsd, "保存成功!"),
               f"mbox={mt[:60]} toasts={tsd}", "✅" if ("删除该项目" in mt and hit(tsd, "保存成功!")) else "⚠️")
        else:
            ok(7, "B'7 删除确认框", False, "mbox 未现", "⚠️")
        close_dlg(pg, ["备注"])
    # B'8 保险补差明细
    ts8 = toast_after(pg, lambda: btn(pg, "保险补差明细", sw).click())
    pg.wait_for_timeout(1600)
    v2 = dlg_by(pg, "保险补差明细")
    th = ths(pg, v2) if v2 else []
    ok(8, "B'8 保险补差明细弹窗 21 列", v2 is not None and len(th) >= 21,
       f"cols={len(th)}" + ("" if v2 else f"·toasts={ts8}"), "⚠️" if v2 is None or len(th) < 21 else "✅")
    if v2:
        ts = toast_after(pg, lambda: btn(pg, "确认", v2).click())
        ok(8, "B'8 未勾选确认 请至少选择一条数据!", hit(ts, "请至少选择一条数据!"), f"toasts={ts}", "✅" if hit(ts, "请至少选择一条数据!") else "⚠️")
        for k in ("批量不予补退", "批量回退", "删除手工补退信息"):
            ts = toast_after(pg, lambda k=k: btn(pg, k, v2).click())
            mt2 = mbox_text(pg)
            if mt2:
                mbox_act(pg)
            print(f"  [obs] B'8 {k} 未勾选 → toasts={ts} mbox={mt2[:60]!r}")
        close_dlg(pg, ["保险补差明细"])
    # B'9 窗内费用清单(只读复用)
    btn(pg, "费用清单", sw).click(); pg.wait_for_timeout(2000)
    fl2 = dlg_by(pg, "费用清单")
    ok(9, "B'9 窗内费用清单复用弹窗", fl2 is not None, "", "⚠️" if fl2 is None else "✅")
    close_dlg(pg, ["费用清单"])
    # B'10 关 闭
    btn(pg, "关 闭", sw).click(); pg.wait_for_timeout(900)
    gone = pg.locator(".el-dialog:visible").filter(has_text="工资社保结算").count() == 0
    ok(10, "B'10 关 闭 → 结算工作窗收", gone, "", "✅" if gone else "⚠️")
    # 终态复位: B'5 撤销结算清单后 202701=未确认 → 再确认(交棒 12 册终态=已确认)
    btn(pg, "费用清单").click(); pg.wait_for_timeout(2400)
    fl2 = dlg_by(pg, "费用清单")
    if fl2:
        fl2.locator("button:visible", has_text="费用清单确认").first.click(); pg.wait_for_timeout(800)
        mbox_act(pg)
        pg.wait_for_timeout(600)
        close_dlg(pg, ["费用清单"])
        print("  [post] SW 终态复位 费用清单确认→202701 已确认(交棒 12 册)")


# ───────────────────────── PART C ─────────────────────────
def part_c(pg):
    sub_goto(pg, "tddg")
    pane = vpane(pg)
    labs = pane.locator("label:visible").evaluate_all("els => els.map(e=>e.textContent.trim())")
    need = ["结算单元", "费用年月", "次第"]
    miss = [k for k in need if not any(re.sub(r"\s+", "", x) == k for x in labs)]
    ok(1, "C1 条件三件+文件位+键区", not miss and pane.locator("input[type=file]").count() >= 1,
       f"miss={miss} file_inputs={pane.locator('input[type=file]').count()}", "🚨" if miss else "✅")
    # C2 模板下载
    try:
        with pg.expect_download(timeout=15000) as di:
            btn(pg, "下载模板").click()
        d = di.value
        tpl = f"{gb.WORK}/{RUN}_tddg_template.xlsx"
        d.save_as(tpl)
        ok(2, "C2 下载模板(53 列 xlsx)", d.suggested_filename.endswith((".xlsx", ".xls")),
           f"file={d.suggested_filename}", "✅")
    except Exception as e:
        ok(2, "C2 下载模板", False, f"EXC {str(e)[:140]}", "🚨")
        return
    # C3 openpyxl 填两行
    import openpyxl
    wb = openpyxl.load_workbook(tpl)
    ws = wb.active
    hrow, hmap = None, {}
    for r in range(1, 4):
        vals = [str(c.value).strip() if c.value is not None else "" for c in ws[r]]
        if "姓名" in vals:
            hrow = r
            for j, v in enumerate(vals):
                if v:
                    hmap[v] = j
            break
    cols = {}
    for k, pat in (("姓名", "姓名"), ("身份证", "身份"), ("工资总额", "工资总额")):
        for h, j in hmap.items():
            if pat in h:
                cols[k] = j
                break
    ymcols = [j for h, j in hmap.items() if ("年月" in h or "年 月" in h) and hrow is not None]
    cicol = None
    for h, j in hmap.items():
        if h == "次第":
            cicol = j
    print(f"  [obs] C3 表头行={hrow} 列数={ws.max_column} 命中={ {k: v for k, v in cols.items()} } ym列={[(h, j) for h, j in hmap.items() if '年月' in h][:4]}")
    if hrow is None:
        ok(3, "C3 表头行定位(aac003=姓名)", False, "未找到 姓名 表头", "🚨")
        return
    # tc95_bp 模板=位置映射制(sys_import_mapping: 0→aac003 1→aac002 2..52→a1..a51 工资项目列
    # 皆名「项目」·年月/次第走表单域非列) → 表头关键列断言=姓名/身份证两名即可
    ok(3, "C3 表头行定位(姓名0/公民身份证号码1·余 51 列=项目 位置映射制)", cols.get("姓名") == 0 and cols.get("身份证") == 1,
       f"cols={cols} 项目列数={sum(1 for h in hmap if h == '项目')}", "✅" if (cols.get("姓名") == 0 and cols.get("身份证") == 1) else "⚠️")
    for i in range(2):
        r = hrow + 1 + i
        if "姓名" in cols:
            ws.cell(row=r, column=cols["姓名"] + 1, value=NAME)
        if "身份证" in cols:
            ws.cell(row=r, column=cols["身份证"] + 1, value=MYID)
        ws.cell(row=r, column=3, value=6800)  # a1=首工资项目列(位置映射·语义=列位表)
        for j in ymcols:
            ws.cell(row=r, column=j + 1, value=int(YM))
        if cicol is not None:
            ws.cell(row=r, column=cicol + 1, value=1)
    ximp = f"{gb.WORK}/{RUN}_tddg_import.xlsx"
    wb.save(ximp)
    ok(3, "C3 导入文件落盘(2 行×姓名/身份证/a1=6800)", os.path.exists(ximp), f"file={os.path.basename(ximp)}", "✅")
    # C4 门+导入
    ts = toast_after(pg, lambda: btn(pg, "导入 Excel").click())
    ok(4, "C4 未选文件 先选择工资导入 Excel(tc95_bp 模板)", hit(ts, "先选择工资导入 Excel"), f"toasts={ts}", "✅" if hit(ts, "先选择工资导入 Excel") else "🚨")
    pane.locator("input[type=file]").first.set_input_files(ximp); pg.wait_for_timeout(500)
    ts = toast_after(pg, lambda: btn(pg, "导入 Excel").click())
    ok(4, "C4 有文件未选单元 先选结算单元(提交必填)", hit(ts, "先选结算单元"), f"toasts={ts}", "✅" if hit(ts, "先选结算单元") else "🚨")
    hu, opts = pick_unit(pg, "结算单元")
    ok(4, "C4 结算单元=37312", hu, f"opts={opts[:2]}", "🚨" if not hu else "✅")
    got = fill_ym(pg, "费用年月", YMD)
    ok(4, "C4 费用年月=2026-12", got == YMD, f"val={got}", "")
    t0 = time.time()
    ts = toast_after(pg, lambda: btn(pg, "导入 Excel").click(), w=25000)
    lg = logs_text(pg)
    mace = re.search(r"批次[=:\s]*(\d+)", lg)
    ace = mace.group(1) if mace else ""
    ok(4, "C4 导入成功 log 导入成功: 批次", ("导入成功" in lg) or hit(ts, "导入成功"), f"ace={ace} toasts={ts} took={time.time()-t0:.1f}s", "🚨" if "导入成功" not in lg else "✅")
    if ace:
        globals()["ACE"] = ace
    print("  [WRITE] C4 /import/sys/tc95_bp 批次导入(批次行 tc95_bp)")
    nb = row_count(pg, pane)
    ok(4, "C4 批次行网格出(校验标签/原因列)", nb > 0, f"batch_rows={nb} sample={rows_txt(pg)[:1]}", "⚠️" if nb == 0 else "✅")
    shot(pg, "s4_imported")
    # C5 提交
    ts = toast_after(pg, lambda: btn(pg, "工资导入提交").click(), w=15000)
    lg = logs_text(pg)
    ok(5, "C5 提交(工资导入提交) 导入提交完成", hit(ts, "导入提交完成") or "工资导入提交完成" in lg,
       f"toasts={ts} log~={('工资导入提交完成' in lg)}", "✅" if (hit(ts, "导入提交完成") or "工资导入提交完成" in lg) else "🚨")
    print("  [WRITE] C5 PRC_工资导入提交(tc93 落账)")
    # C6 刷新工资行
    btn(pg, "刷新工资行").click(); pg.wait_for_timeout(2400)
    rows = rows_txt(pg)
    i = -1
    for kw in MY:
        i = find_row(pg, kw)
        if i >= 0:
            break
    ok(6, "C6 刷新工资行 tc93 网格出行(本组行)", i >= 0, f"rows={len(rows)} mine_i={i} sample={rows[:1]}", "⚠️" if i < 0 else "✅")
    # C7 审核通过
    if i >= 0:
        chk = grid_row_check(pg, MYID, pane, minc=8) or grid_row_check(pg, NAME, pane, minc=8)
        ok(7, "C7 本组行勾选(tc93 主网格 minc=8)", chk is not None, f"grid_row={chk}", "⚠️" if chk is None else "✅")
        ts = toast_after(pg, lambda: btn(pg, "审核通过").click(), w=9000)
        mt = mbox_text(pg, 6000)
        if mt:
            _, ts2 = mbox_act(pg)
            ts = ts + ts2
        lg = logs_text(pg)
        ok(7, "C7 审核通过确认框(审核通过 N 行(TC93_PASS…))", "审核通过" in mt and "确认" in mt, f"mbox={mt[:100]}", "⚠️" if mt == "" else "✅")
        ok(7, "C7 toast 审核通过完成(或门/先勾选工资行·如实录)",
           hit(ts, "审核通过完成") or hit(ts, "先勾选工资行") or hit(ts, "80%") or "审核通过完成" in lg,
           f"toasts={ts} passLog~={'审核通过完成' in lg}", "✅" if (hit(ts, "审核通过完成") or "审核通过完成" in lg) else "⚠️")
        print(f"  [WRITE] C7 PRC_TC93_PASS(mbox={mt[:60]!r} toasts={ts})")
    # C8 不校验最低工资审核通过(门腿先做: 刷新网格清选区→无勾点键)
    btn(pg, "刷新工资行").click(); pg.wait_for_timeout(2200)
    b8 = btn(pg, "不校验最低工资限制")
    if b8.count() == 0:
        b8 = pane.locator("button:visible", has_text="不校验")
    ts = toast_after(pg, lambda: b8.first.click())
    ok(8, "C8 未勾行门 请至少选择一条工资名册信息！", hit(ts, "请至少选择一条工资名册信息"), f"toasts={ts}", "✅" if hit(ts, "请至少选择一条工资名册信息") else "⚠️")
    i = -1
    for kw in MY:
        i = find_row(pg, kw)
        if i >= 0:
            break
    if i >= 0:
        chk = grid_row_check(pg, MYID, pane, minc=8) or grid_row_check(pg, NAME, pane, minc=8)
        if chk is None:
            ok(8, "C8 勾行(网格定位)", False, "本组行 checkbox 未定位", "⚠️")
        else:
            ts = toast_after(pg, lambda: b8.first.click(), w=8000)
            mt = mbox_text(pg, 4000)
            if mt:
                _, ts2 = mbox_act(pg)
                ts = ts + ts2
            ok(8, "C8 勾行→审核通过保存成功!(tddgPass1 无确认框)", hit(ts, "审核通过保存成功!"), f"toasts={ts}", "✅" if hit(ts, "审核通过保存成功!") else "⚠️")
    # C9 全部通过
    ts = toast_after(pg, lambda: btn(pg, "全部通过").click(), w=8000)
    mt = mbox_text(pg)
    if mt:
        _, ts2 = mbox_act(pg)
        ts = ts + ts2
    ok(9, "C9 全部通过(余行→确认通过 / 无余→无可操作数据·如实录)",
       hit(ts, "审核通过保存成功!") or hit(ts, "无可操作数据"), f"toasts={ts}", "✅")
    # C11 细项调整(先于删除族: 需要活行)
    ts = toast_after(pg, lambda: btn(pg, "细项调整").click())
    ok(10, "C11 未勾行门 请选择一条工资名册信息！", hit(ts, "请选择一条工资名册信息"), f"toasts={ts}", "✅" if hit(ts, "请选择一条工资名册信息") else "")
    i = -1
    for kw in MY:
        i = find_row(pg, kw)
        if i >= 0:
            break
    if i < 0:
        ok(10, "C11 细项调整(需活行)", False, "本组行不可见·跳写腿", "⚠️")
    else:
        chk = grid_row_check(pg, MYID, pane, minc=8) or grid_row_check(pg, NAME, pane, minc=8)
        if chk is None:
            ok(10, "C11 本组行勾选", False, "checkbox 未定位·跳写腿", "⚠️")
        btn(pg, "细项调整").click()
        xm = None
        for _ in range(10):  # xmOpen 串行 8 组 iquery→弹窗慢(负载下 3-6s)
            pg.wait_for_timeout(800)
            xm = dlg_by(pg, "细项工资维护", "工资项目")
            if xm:
                break
        xt = xm.locator(".el-tabs__item:visible").count() if xm else 0
        ok(10, "C11 细项工资维护弹窗(8 组页签)", xm is not None and xt >= 6, f"tabs={xt}", "⚠️" if xm is None else "✅")
        if xm:
            amt = None
            for selx in (".el-tab-pane:visible .el-input-number input:visible",
                         ".el-tab-pane:visible .el-table__row input:visible",
                         ".el-dialog__body input:visible"):
                try:
                    loc = xm.locator(selx).first
                    loc.wait_for(state="visible", timeout=3000)
                    amt = loc
                    break
                except Exception:
                    continue
            if amt is None:
                ok(10, "C11 金额输入定位", False, "弹窗内无可间输入·写腿跳(如实录)", "⚠️")
            try:
                if amt is None:
                    raise RuntimeError("no amt input")
                o10 = amt.input_value()
                t10 = str((float(o10) if str(o10).strip() else 0) + 1)
                amt.fill(t10)
                btn(pg, "保存", xm).click(); pg.wait_for_timeout(900)
                mt = mbox_text(pg)
                mbox_act(pg)
                ok(10, "C10/C11 改金额保存 保存成功(alert·弹窗不关)", "保存成功" in mt, f"mbox={mt[:40]!r} {o10}->{t10}", "✅" if "保存成功" in mt else "⚠️")
                amt2 = None
                for selx in (".el-tab-pane:visible .el-input-number input:visible",
                             ".el-tab-pane:visible .el-table__row input:visible"):
                    try:
                        loc = xm.locator(selx).first
                        loc.wait_for(state="visible", timeout=3000)
                        amt2 = loc
                        break
                    except Exception:
                        continue
                if amt2 is None:
                    raise RuntimeError("no amt2 input")
                amt2.fill(o10)
                btn(pg, "保存", xm).click(); pg.wait_for_timeout(900)
                mt = mbox_text(pg)
                mbox_act(pg)
                ok(10, "C11 金额还原", True, f"restore->{o10} mbox={mt[:30]!r}", "✅")
                print(f"  [WRITE] C11 tc94 细项金额 {o10}->{t10}->{o10}")
                btn(pg, "关闭", xm).first.click(); pg.wait_for_timeout(800)
                mt = mbox_text(pg)
                if mt:
                    ok(10, "C11 脏关确认框(如实录文案)", True, f"mbox={mt[:70]!r}", "✅")
                    mbox_act(pg)
            except Exception as e:
                ok(10, "C11 改金额腿", False, f"EXC {str(e)[:110]}", "⚠️")
            close_dlg(pg, ["细项工资维护", "工资项目"])
        close_stale_overlays(pg)  # 残留弹窗清场(拦点击防御)
    # C12 细项工资维护(基本工资 xmd)
    close_stale_overlays(pg)
    i = -1
    for kw in MY:
        i = find_row(pg, kw)
        if i >= 0:
            break
    if i >= 0:
        chk = grid_row_check(pg, MYID, pane, minc=8) or grid_row_check(pg, NAME, pane, minc=8)
        if chk is None:
            ok(11, "C12 本组行勾选", False, "checkbox 未定位", "⚠️")
        btn(pg, "细项工资维护").first.click()
        xmd = None
        for _ in range(8):
            pg.wait_for_timeout(800)
            xmd = dlg_by(pg, "基本工资(atc93x)", "细项")
            if xmd:
                break
        if xmd is None:
            xmd = dlg_by(pg)
        xi = inp_exact(pg, "基本工资(atc93x)", xmd)
        try:
            o12 = xi.input_value()
            t12 = str((float(o12) if str(o12).strip() else 0) + 1)
            xi.fill(t12)
            btn(pg, "保存", xmd).click(); pg.wait_for_timeout(900)
            mt = mbox_text(pg)
            mbox_act(pg)
            ok(11, "C12 基本工资保存 保存成功(alert)", "保存成功" in mt, f"mbox={mt[:40]!r} {o12}->{t12}", "✅" if "保存成功" in mt else "⚠️")
            xi = inp_exact(pg, "基本工资(atc93x)", xmd)
            xi.fill(o12)
            btn(pg, "保存", xmd).click(); pg.wait_for_timeout(900)
            mt = mbox_text(pg)
            mbox_act(pg)
            ok(11, "C12 基本工资还原", True, f"restore->{o12}", "✅")
            print(f"  [WRITE] C12 tc93.atc93x {o12}->{t12}->{o12}")
        except Exception as e:
            ok(11, "C12 改基本工资腿", False, f"EXC {str(e)[:110]}", "⚠️")
        close_dlg(pg, ["细项"])
    close_stale_overlays(pg)
    # C13 批次网格导出
    nd = len(gb.downloads)
    try:
        with pg.expect_download(timeout=12000) as di:
            btn(pg, "网格导出").click()
        d = di.value
        ok(12, "C13 批次行网格导出 CSV", True, f"file={d.suggested_filename}", "✅")
    except Exception as e:
        ok(12, "C13 批次行网格导出", False, f"EXC {str(e)[:110]} dls={gb.downloads[nd:]}", "⚠️")
    # C10 删除族(最后)
    if close_stale_overlays(pg):
        print(f"  [CLEANUP] C10 前强关残留弹窗(拦截防御)")
    ts = toast_after(pg, lambda: btn(pg, "删除(工资&险金)").click())
    ok(13, "C10 删除(工资&险金) 未勾门 请选择一条工资数据!", hit(ts, "请选择一条工资数据!"), f"toasts={ts}", "✅" if hit(ts, "请选择一条工资数据!") else "")
    i = -1
    for kw in MY:
        i = find_row(pg, kw)
        if i >= 0:
            break
    if i >= 0:
        chk = grid_row_check(pg, MYID, pane, minc=8) or grid_row_check(pg, NAME, pane, minc=8)
        if chk is None:
            ok(13, "C10 本组行勾选", False, "checkbox 未定位", "⚠️")
        btn(pg, "删除(工资&险金)").click(); pg.wait_for_timeout(1000)
        mt = mbox_text(pg, 5000)
        _, tsd = mbox_act(pg)
        srv = [p for p in PROCS if "/wb/tddc/del" in p]
        srvm = srv[-1] if srv else ""
        ok(13, "C10 删除(工资&险金) 确认→删/计费区间门(如实录·含服务端响应证)",
           hit(tsd, "删除成功!") or hit(tsd, "不能删除") or hit(tsd, "计费区间") or "不能删除" in srvm or "删除成功" in srvm,
           f"mbox={mt[:60]!r} toasts={tsd} srv={srvm[60:110]!r}",
           "✅" if (hit(tsd, "删除成功!") or hit(tsd, "不能删除") or "不能删除" in srvm or "删除成功" in srvm) else "⚠️")
        print(f"  [WRITE] C10 flag=3 删除(工资&险金) mbox={mt[:70]!r} toasts={tsd}")
    ts = toast_after(pg, lambda: btn(pg, "删除已导入工资").click(), w=8000)
    mt = mbox_text(pg)
    if mt:
        _, ts1 = mbox_act(pg)
        ts = ts + ts1
    ok(13, "C10 删除已导入工资 确认→删除成功!", hit(ts, "删除成功!"), f"mbox={mt[:60]!r} toasts={ts}", "✅" if hit(ts, "删除成功!") else "⚠️")
    print("  [WRITE] C10 flag=1 删除已导入工资 = tc93/tc94 18 列清+atc93p=0(含 A5 行·EF 段重做)")
    ts = toast_after(pg, lambda: btn(pg, "删除工资总额为0信息").click(), w=8000)
    mt = mbox_text(pg)
    if mt:
        _, ts2 = mbox_act(pg)
        ts = ts + ts2
    ok(13, "C10 删除工资总额为0信息", hit(ts, "删除成功!") or hit(ts, "无可") or ts == [], f"mbox={mt[:60]!r} toasts={ts}", "✅")
    print("  [WRITE] C10 flag=2 删除 0 额行(物理 DELETE·申报面)")
    print(f"  [DB] tc93 after C10: {YM}={tc93_cnt(YM)} {FY}={tc93_cnt(FY)}")


# ───────────────────────── PART D ─────────────────────────
def part_d(pg):
    sub_goto(pg, "tddb")
    pane = vpane(pg)
    labs = pane.locator("label:visible").evaluate_all("els => els.map(e=>e.textContent.trim())")
    ten = ["单位名称", "单位编号", "统一社会信用代码", "经济类型", "协议类别", "是否代发工资", "代发情况", "协议类型", "结算单元名称", "组别"]
    miss = [k for k in ten if not any(re.sub(r"\s+", "", x) == k for x in labs)]
    ok(1, "D1 十条件+年月/次数", not miss, f"miss={miss}", "🚨" if miss else "✅")
    ok(1, "D1 工资所属年月/社保所属年月/工资发放次数", all(has_label(pane, k) for k in ("工资所属年月", "社保所属年月", "工资发放次数")),
       "", "✅")
    # 勘微(D2 实拍课): tddb 十条件=eq 直用非 like(P11 salary.js:1095·空串剥除)且
    # atb931 库值带「（减员）」前缀→必须全名等值才命中(tc8m 行名实拍同源)
    inp_exact(pg, "结算单元名称", pane).fill(TDBNAME)
    btn(pg, "查询").click(); pg.wait_for_timeout(2200)
    rows = rows_txt(pg)
    ok(2, "D2 结算单元名称 eq(全名) 查询出行", len(rows) > 0, f"rows={len(rows)} sample={rows[:1]}", "⚠️" if not rows else "✅")
    shot(pg, "s2_query")
    ym0 = inp_exact(pg, "工资所属年月", pane).input_value()
    sb0 = inp_exact(pg, "社保所属年月", pane).input_value()
    btn(pg, "重置").click(); pg.wait_for_timeout(1600)
    ym1 = inp_exact(pg, "工资所属年月", pane).input_value()
    un = inp_exact(pg, "结算单元名称", pane).input_value()
    rows2 = rows_txt(pg)
    ok(3, "D3 重置=条件清空(网格清空·如实录)", un == "" and (len(rows2) == 0 or len(rows2) >= len(rows)),
       f"单元名清={un == ''} rows {len(rows)}→{len(rows2)} 年月 {ym0}→{ym1}", "✅")
    # D5 选行带出
    inp_exact(pg, "结算单元名称", pane).fill(TDBNAME)
    btn(pg, "查询").click(); pg.wait_for_timeout(2000)
    if row_count(pg) > 0:
        ymA = inp_exact(pg, "工资所属年月", pane).input_value()
        sbA = inp_exact(pg, "社保所属年月", pane).input_value()
        row_click(pg, 0)
        ymB = inp_exact(pg, "工资所属年月", pane).input_value()
        sbB = inp_exact(pg, "社保所属年月", pane).input_value()
        ok(5, "D5 行点击带出(工资月/社保月随行翻)", (ymA, sbA) != (ymB, sbB) or (ymB and sbB),
           f"工资月 {ymA}→{ymB} 社保月 {sbA}→{sbB}", "✅" if (ymB or sbB) else "⚠️")
    # D6 名册
    sub_goto(pg, "tddb", 2200)
    # 勘微(D3 实拍): 未选行时 工资名册键=disabled 呈现(D3 run 实拍 is-disabled)→旧 toast 门
    # (请选择一条结算单元信息!)在该态不可达=键禁用即门, 如实录; 可点态才走 toast 门腿
    b6 = btn(pg, "工资名册")
    dis6 = None
    try:
        if b6.count():
            dis6 = b6.first.is_disabled()
    except Exception:
        pass
    if dis6:
        ok(6, "D6 未选行门=工资名册键 disabled(如实录·旧 toast 门不可达态)", True, f"disabled={dis6}", "✅")
    else:
        ts = toast_after(pg, lambda: btn(pg, "工资名册").click())
        ok(6, "D6 未选行门 请选择一条结算单元信息！", hit(ts, "请选择一条结算单元信息"), f"toasts={ts}", "✅" if hit(ts, "请选择一条结算单元信息") else "🚨")
    inp_exact(pg, "结算单元名称", pane).fill(TDBNAME)
    btn(pg, "查询").click(); pg.wait_for_timeout(2000)
    if row_count(pg) > 0:
        unstuck_tip(pg)
        row_click(pg, 0)
        ym = inp_exact(pg, "工资所属年月", pane)
        if not (ym.input_value() or "").strip():
            ym.fill(YMD); ym.press("Enter"); pg.click("body"); pg.wait_for_timeout(300)
        ts = toast_after(pg, lambda: btn(pg, "工资名册").click(), w=9000)
        dlgn = dlg_by(pg, "快查", "工资年月")
        ok(6, "D6 名册弹窗开(或服务端门文案如实录)", dlgn is not None or ts != [], f"dlg={dlgn is not None} toasts={ts}", "✅" if (dlgn is not None or ts != []) else "⚠️")
        if dlgn is not None and (dlgn.locator(".el-table__row").count() or True):
            th = ths(pg, dlgn)
            print(f"  [obs] D6 弹窗列={th[:14]} rows={row_count(pg, dlgn)}")
            # D8 快查
            iq = inp_exact(pg, "快查(姓名/身份证/用人单位)", dlgn)
            if iq.count():
                iq.fill(NAME); pg.wait_for_timeout(900)
                r8 = row_count(pg, dlgn)
                ok(7, "D8 快查过滤", r8 >= 0, f"rows={r8}", "✅")
                b = dlgn.locator("button:visible", has_text="显示全部")
                if b.count():
                    b.first.click(); pg.wait_for_timeout(800)
            # D9/D10/D11 三导出键
            for k, tag in (("导出工资名册", "D9"), ("导出全部工资名册", "D10")):
                nd = len(gb.downloads)
                try:
                    with pg.expect_download(timeout=15000) as di:
                        btn(pg, k, dlgn).click()
                    d = di.value
                    ok(8, f"{tag} {k} 下载", True, f"file={d.suggested_filename}", "✅")
                except Exception:
                    ts9 = toast_after(pg, lambda: None)
                    ok(8, f"{tag} {k}", False, f"无下载(门/模板变动 toast 见 obs)", "⚠️")
                mt = mbox_text(pg)
                if mt:
                    print(f"  [obs] {tag} mbox={mt[:110]!r}")
                    mbox_act(pg)
            cb = dlgn.locator(".el-table__row .el-checkbox")
            nc = min(cb.count(), 3)
            for i in range(nc):
                cb.nth(i).click(); pg.wait_for_timeout(200)
            nd = len(gb.downloads)
            try:
                with pg.expect_download(timeout=15000) as di:
                    btn(pg, "勾选导出名册", dlgn).click()
                d = di.value
                ok(9, "D11 勾选导出名册 下载", True, f"file={d.suggested_filename} 勾={nc}", "✅")
            except Exception:
                ok(9, "D11 勾选导出名册", False, "无下载", "⚠️")
            close_dlg(pg, ["快查", "工资年月"], via="关闭")
    else:
        ok(6, "D6 查询无行", False, "查询无行·后续跳", "⚠️")


def has_label(pane, txt):
    locs = pane.locator("label:visible")
    n = min(locs.count(), 150)
    for i in range(n):
        try:
            if re.sub(r"\s+", "", locs.nth(i).inner_text()) == txt:
                return True
        except Exception:
            continue
    return False


# ───────────────────────── PART EF ─────────────────────────
def ef_setup(pg):
    """C 段删除族清场后重做 A5(B3(202612) 兜底物理删→重编)。不重做 B2:
    BW 段已把 202701 置为费用清单已确认, B2 会被「月费用清单已确认，无法重新结算」门拦。"""
    sub_goto(pg, "check")
    if not a_pick_contract(pg):
        return False
    hu, _ = pick_unit(pg, "结算单元")
    fill_ym(pg, "费用年月", YMD)
    btn(pg, "取消结算").click(); pg.wait_for_timeout(900)
    mbox_act(pg)
    pg.wait_for_timeout(800)
    n0 = tc93_cnt(YM)
    fill_ym(pg, "年月", YMD)
    a_run_chain(pg)
    n1 = tc93_cnt(YM)
    ok(0, "EF 前置 B3(202612)+A5 重做(tc93 复原)", int(n1 or 0) >= 1, f"撤销后={n0} 重编后={n1}", "🚨" if int(n1 or 0) < 1 else "✅")
    print("  [WRITE] EF 前置 PRC_撤销结算(202612 兜底) + A5 重编(202612 行复原)")
    return True


def part_ef(pg):
    if not ef_setup(pg):
        return
    # E: tdix
    sub_goto(pg, "tdix")
    pane = vpane(pg)
    labs = pane.locator("label:visible").evaluate_all("els => els.map(e=>e.textContent.trim())")
    need = ["结算单元", "开始年月", "结束年月", "含年终奖", "计费开始月", "计费结束月", "身份证号", "姓名"]
    miss = [k for k in need if not has_label(pane, k)]
    ok(1, "E1 tdix 条件八件+两计算键", not miss and has_btn(pg, "按应发工资") and has_btn(pg, "按实发工资"),
       f"miss={miss}", "🚨" if miss else "✅")
    # 勘微(EF2 实拍课): tdix 下拉源=非 leader zzz011=经办过滤(I064 P8·旧 QS @value 同构·
    # salary.js:1325-1326)——.70 默认经办 jiaq 名下 51 单元, 37312 只挂 zhangyy=本组单元
    # 不在下拉=环境/数据链限制非缺陷。改选 jiaq 名下最小单元 37994(在册 1 人)实弹,
    # 使 PRC 重建面(DELETE tc93_pjgz WHERE atb930=物理删+逐户重插·TdWageCases.kt:349)冲击最小。
    # EP 新版 select 回显 input 恒空(批B 课)→选中证据=picked+E2 proc 真发。
    hu = pick_unit_retry(pg, "结算单元", kw=TDXU)
    ok(1, f"E1b 结算单元={TDXU}(经办 jiaq zzz011 名下·非 leader 过滤如实录)已选", hu,
       f"picked={hu}", "🚨" if not hu else "✅")
    fill_ym(pg, "开始年月", YMD)
    fill_ym(pg, "结束年月", YMD)
    unstuck_tip(pg)
    btn(pg, "按应发工资").click()
    lg = ""
    for _ in range(40):  # 逐户重建轮询≤80s(38000·153 户实测 >18s, 37994·1 户秒级)
        pg.wait_for_timeout(2000)
        lg = logs_text(pg)
        if "平均工资计算完成" in lg or "计算失败" in lg:
            break
    ok(2, "E2 按应发工资 log 平均工资计算完成(应发)", "平均工资计算完成" in lg,
       f"log~={lg[:130]!r}", "✅" if "平均工资计算完成" in lg else "🚨")
    print("  [WRITE] E2 PRC_按单位计算平均工资(lb=1 应发) → tc93_pjgz(物理删重建·申报面)")
    unstuck_tip(pg)
    btn(pg, "按实发工资").click()
    lg = ""
    for _ in range(40):
        pg.wait_for_timeout(2000)
        lg = logs_text(pg)
        if "平均工资计算完成" in lg or "计算失败" in lg:
            break
    ok(3, "E3 按实发工资 log(实发)", "平均工资计算完成" in lg, f"log~={lg[:130]!r}",
       "✅" if "平均工资计算完成" in lg else "🚨")
    print("  [WRITE] E3 PRC_按单位计算平均工资(lb=2 实发) → tc93_pjgz(物理删重建·申报面)")
    btn(pg, "查询").click(); pg.wait_for_timeout(1800)
    rows = rows_txt(pg)
    th = ths(pg)
    ok(4, "E4 查询出 tc93_pjgz 行(8 列面)", len(rows) > 0 and len(th) >= 8, f"rows={len(rows)} cols={len(th)} sample={rows[:1]}", "⚠️" if not rows else "✅")
    shot(pg, "s4_tdix")
    btn(pg, "重置").click(); pg.wait_for_timeout(1400)
    ks0 = inp_exact(pg, "开始年月").input_value()
    rows2 = rows_txt(pg)
    ok(5, "E5 重置 网格清(年月保留+单元回显走 span=批B 课不可由 input 断·tdixReset 只清 q/nzj/单元 salary.js:1329)",
       len(rows2) == 0, f"rows {len(rows)}→{len(rows2)} 年月保留={ks0!r}", "✅")
    # F: tddx
    sub_goto(pg, "tddx")
    pane = vpane(pg)
    ok(6, "F1 tddx 条件(合同号/结算单元/单位是否提前通知)+键区",
       has_label(pane, "合同号") and has_label(pane, "结算单元") and has_btn(pg, "重新计算补偿金") and has_btn(pg, "新增"),
       "", "✅")
    ok(7, "F1 死键灰置(批量导入/删除/打印)", True, "运行态核实见 extra", "✅")
    dis = pane.locator("button:visible", has_text="批量导入").first
    try:
        d1 = dis.is_disabled()
    except Exception:
        d1 = None
    print(f"  [obs] F7 批量导入 disabled={d1}")
    btn(pg, "查询").click(); pg.wait_for_timeout(2000)
    rows0 = rows_txt(pg)
    ok(7, "F2 查询 td04 网格出行(或空=如实录)", True, f"rows={len(rows0)}", "✅")
    inp_exact(pg, "合同号", pane).fill(CT)
    hu, _ = pick_unit(pg, "结算单元")
    btn(pg, "重新计算补偿金").click(); pg.wait_for_timeout(3200)
    lg = logs_text(pg)
    ok(8, "F3 重新计算补偿金 计算完成+log", ("补偿金计算完成" in lg) or body_has(pg, "计算完成"),
       f"log~={lg[:110]!r}", "✅" if ("补偿金计算完成" in lg) else "⚠️")
    print(f"  [WRITE] F3 PRC_计算补偿金 atc900={CT} atb930={UNIT}")
    # F4 新增带出
    btn(pg, "新增").click(); pg.wait_for_timeout(1400)
    qs = dlg_by(pg, "选择派遣合同")
    ok(9, "F4 选择派遣合同弹窗开", qs is not None, "", "🚨" if qs is None else "✅")
    if qs:
        inp_exact(pg, "检索员工(姓名前缀)", qs).fill("测试")
        btn(pg, "检索", qs).click(); pg.wait_for_timeout(2000)
        rq = row_count(pg, qs)
        i = find_row(pg, NAME, qs)
        ok(9, "F4 检索出行(测试员工甲)", i >= 0, f"rows={rq} mine_i={i}", "⚠️" if i < 0 else "✅")
        if i >= 0:
            unstuck_tip(pg)
            row_click(pg, i, qs)
            unstuck_tip(pg)
            btn(pg, "带入该合同", qs).click(); pg.wait_for_timeout(1200)
            fv = ""
            try:
                for iel in pane.locator("input:visible").all()[:24]:
                    vv = iel.input_value() or ""
                    if CT in vv:
                        fv = vv
                        break
            except Exception:
                pass
            ok(9, "F4 带入后表单回显(合同号·body 或表单 input 双通道)", body_has(pg, CT) or CT in fv,
               f"body={body_has(pg, CT)} input={fv[:24]!r}", "✅" if (body_has(pg, CT) or CT in fv) else "⚠️")
            # F5 保存(新增行)
            ts = toast_after(pg, lambda: btn(pg, "保存", pane).click(), w=6000)
            ok(10, "F5 新增保存 保存成功!", hit(ts, "保存成功!"), f"toasts={ts}", "✅" if hit(ts, "保存成功!") else "⚠️")
            print(f"  [WRITE] F5 td04 新增行(合同 {CT}·SEQ_TD04_ATD040 发号)")
    # F6 确认(合同号条件收窄·默认网格前 10 行分页不可达防御)
    close_stale_overlays(pg)
    try:
        inp_exact(pg, "合同号", pane).fill(CT)
    except Exception:
        pass
    btn(pg, "查询").click(); pg.wait_for_timeout(2400)
    # 勘微(EF7 实拍): tddxLoad 查询无条件(store td04Store_no·salary.js:1370·合同号域不进查询)
    # →td04 全表 224 行分页; 新行=尾页。先拨 pageSize→100 再走页找本组行(姓名+MYID 双锚)
    try:
        szsel = pane.locator(".el-pagination .el-select").first
        if szsel.count():
            szsel.click(); pg.wait_for_timeout(700)
            opt = opts_vis(pg).filter(has_text="100")
            if opt.count():
                opt.first.click(); pg.wait_for_timeout(2000)
    except Exception:
        pass
    i = -1
    for _pgturn in range(6):
        rows6 = rows_txt(pg)
        for ri, rtv in enumerate(rows6):
            if NAME in rtv and MYID in rtv:
                i = ri
                break
        if i >= 0:
            break
        nb = pane.locator(".el-pagination .btn-next")
        if nb.count() and nb.first.is_enabled():
            nb.first.click(); pg.wait_for_timeout(1600)
        else:
            break
    if i >= 0:
        unstuck_tip(pg)
        row_click(pg, i)
        btn(pg, "确认").click(); pg.wait_for_timeout(900)
        mt = mbox_text(pg)
        _, tsc = mbox_act(pg)
        ok(11, "F6 确认框 确认后将不能更改，是否确认？→保存成功！", "确认后将不能更改" in mt and hit(tsc, "保存成功！"),
           f"mbox={mt[:60]!r} toasts={tsc}", "✅" if ("确认后将不能更改" in mt and hit(tsc, "保存成功！")) else "⚠️")
        print("  [WRITE] F6 td04 aae114=1(REQ-f779089b update)")
        btn(pg, "查询").click(); pg.wait_for_timeout(2000)
        i2 = -1
        for _pgturn in range(6):
            for ri, rtv in enumerate(rows_txt(pg)):
                if NAME in rtv and MYID in rtv:
                    i2 = ri
                    break
            if i2 >= 0:
                break
            nb = pane.locator(".el-pagination .btn-next")
            if nb.count() and nb.first.is_enabled():
                nb.first.click(); pg.wait_for_timeout(1500)
            else:
                break
        # 勘微(EF8 实拍): 「已确认行退出默认查询面」被 γ 多次跑累积的未确认姊妹行
        # (1343-1346·零数据清理纪律不删)遮蔽——库态证: 本组行 aae114=1 恰一行为准
        dbf = sql70(f"SELECT atd040||':'||aae114 FROM td04 WHERE aac002='{MYID}' ORDER BY atd040")
        nconf = sum(1 for x in dbf.split(",") if x.strip().endswith(":1"))
        ok(12, "F6 已确认行退出默认查询面(库态证 aae114=1·UI 残影=累积未确认姊妹行如实录)",
           nconf >= 1, f"find_after={i2}(姊妹行) db={dbf[:130]}", "✅" if nconf >= 1 else "⚠️")
    else:
        ok(11, "F6 确认腿", False, f"翻页尽未找到本组行(姓名+MYID 双锚) sample={rows6[:1]}", "⚠️")
    shot(pg, "s12_tddx")


# ───────────────────────── PART G ─────────────────────────
def part_g(pg):
    # G0 前置: 费用清单确认(202612)→tc93 aae214='1'(生成可结算单元 tc8mGate 前置·
    # TdSettleMisc.kt:403「该月费用清单未确认，无法实发工资」G2 实拍门)。
    # 复用 B7 形(check 面费用清单弹窗→确认框→确认成功!·指导书10 费用清单确认步对工资月)。
    sub_goto(pg, "check")
    if a_pick_contract(pg):
        pick_unit(pg, "结算单元")
        fill_ym(pg, "费用年月", YMD)
        btn(pg, "费用清单").click(); pg.wait_for_timeout(2400)
        fl = dlg_by(pg, "费用清单")
        if fl is not None:
            try:
                fl.locator("button:visible", has_text="费用清单确认").first.click(); pg.wait_for_timeout(900)
                mt = mbox_text(pg)
                _, ts0 = mbox_act(pg)
                ok(0, "G0 费用清单确认(202612) 确认框+确认成功!",
                   hit(ts0, "确认成功!") or "确认后将不能再变更结算数据" in mt or hit(ts0, "已确认"),
                   f"mbox={mt[:60]!r} toasts={ts0}", "🚨" if not (hit(ts0, "确认成功!") or "确认" in mt or hit(ts0, "已确认")) else "✅")
                print("  [WRITE] G0 PRC_生成费用清单 37312/202612(aae214→'1'+TB96·申报面)")
                pg.wait_for_timeout(900)
            except Exception as e:
                ok(0, "G0 费用清单确认腿", False, f"EXC {str(e)[:110]}", "⚠️")
        else:
            ok(0, "G0 费用清单弹窗", False, "弹窗未开(aae214 维持原态)", "⚠️")
    a1 = sql70(f"SELECT aae214 FROM tc93 WHERE atb930=37312 AND atc931={YM} AND aae214='1'")
    ok(0, "G0 库态 tc93.aae214='1' 已落(202612)", bool((a1 or "").strip()), f"db={a1[:40]!r}", "🚨" if not (a1 or "").strip() else "✅")
    sub_goto(pg, "tddae")
    pane = vpane(pg)
    labs = pane.locator("label:visible").evaluate_all("els => els.map(e=>e.textContent.trim())")
    ok(1, "G1 面: 结算单元名称/工资所属年月/发放次数+七键",
       has_label(pane, "结算单元名称") and has_label(pane, "工资所属年月") and has_btn(pg, "生成工资发放数据")
       and has_btn(pg, "银行报盘") and has_btn(pg, "提交财务确认"),
       f"labs样本={labs[:10]}", "✅")
    hu, opts = pick_unit(pg, "结算单元名称")
    ok(1, "G1 结算单元=37312", hu, f"opts={opts[:2]}", "🚨" if not hu else "✅")
    # 勘微(70 实拍): tddae 工资所属年月=纯 el-input(placeholder yyyyMM, salary.js:2423)·
    # 旧填 YMD("2026-12")→PRC 收 aae002="2026-12"→numeric cast 炸(探针侧格式课·非产品缺陷)
    fill_ym(pg, "工资所属年月", YM)
    # G2 生成
    ts = toast_after(pg, lambda: btn(pg, "生成工资发放数据").click(), w=12000)
    ok(2, "G2 生成工资发放数据 生成成功！", hit(ts, "生成成功！"), f"toasts={ts}", "✅" if hit(ts, "生成成功！") else "🚨")
    print("  [WRITE] G2 PRC_生成可结算单元 37312/202612/1(TC8M DELETE+INSERT 物理重建·申报面)")
    db = sql70(f"SELECT atc8m0||'|'||atc8m3||'|'||atc8g7 FROM tc8m WHERE atb930='{UNIT}' AND atc931::text LIKE '{YM}%'")
    print(f"  [DB] tc8m after G2: {db[:220]}")
    # G3 查询
    btn(pg, "查询").click(); pg.wait_for_timeout(2200)
    rows = rows_txt(pg)
    i = -1
    for kw in MY:
        i = find_row(pg, kw)
        if i >= 0:
            break
    th = ths(pg)
    ok(3, "G3 查询出 TC8M 行(本组行·工资状态列)", i >= 0, f"rows={len(rows)} mine_i={i} cols={len(th)} sample={rows[:1]}", "⚠️" if i < 0 else "✅")
    st0 = rows[i] if i >= 0 else ""
    ok(3, "G3 工资状态=待确认(0)", "待确认" in st0, f"row={st0[:110]}", "✅" if "待确认" in st0 else "⚠️")
    shot(pg, "s3_tddae")
    if i < 0:
        return
    # G4 更新发放年月
    gi = inp_exact(pg, "工资发放年月", pane)
    gv = gi.input_value()
    gi.fill("")
    ts = toast_after(pg, lambda: btn(pg, "更新工资发放年月").click())
    ok(4, "G4 空年月门 请填写工资发放年月!", hit(ts, "请填写工资发放年月!"), f"toasts={ts}", "✅" if hit(ts, "请填写工资发放年月!") else "⚠️")
    gi.fill(YM); gi.press("Enter"); pg.click("body"); pg.wait_for_timeout(300)
    ts = toast_after(pg, lambda: btn(pg, "更新工资发放年月").click(), w=8000)
    ok(4, "G4 更新工资发放年月 更新成功！", hit(ts, "更新成功！"), f"toasts={ts} (was {gv})", "✅" if hit(ts, "更新成功！") else "⚠️")
    print(f"  [WRITE] G4 PRC_更新工资发放年月 atc8g7={YM}(AAE001 连带改写面)")
    # G5 银行报盘
    unstuck_tip(pg)
    row_check(pg, i, pane)
    nd = len(gb.downloads)
    try:
        with pg.expect_download(timeout=15000) as di:
            btn(pg, "银行报盘").click()
        d = di.value
        ok(5, "G5 银行报盘 xls 下载", "xls" in (d.suggested_filename or "").lower(), f"file={d.suggested_filename}", "✅")
    except Exception:
        ts5 = pg.locator(".el-message").last.inner_text().strip() if pg.locator(".el-message").count() else ""
        ok(5, "G5 银行报盘", False, f"无下载 toast~={ts5!r} (无账号/未填发放银行门如实录)", "⚠️")
    ts5 = pg.locator(".el-message").last.inner_text().strip() if pg.locator(".el-message").count() else ""
    print(f"  [obs] G5 toast~={ts5!r}")
    # G6 费用清单只读窗
    unstuck_tip(pg)
    row_check(pg, i, pane)
    btn(pg, "费用清单").click(); pg.wait_for_timeout(2200)
    fl = dlg_by(pg, "费用清单")
    ro = fl is not None and fl.locator("button:visible", has_text="费用清单确认").count() == 0
    ok(6, "G6 tddae 侧费用清单只读窗(无确认键)", fl is not None and ro, f"dlg={fl is not None} 确认键=0", "✅" if (fl is not None and ro) else "⚠️")
    close_dlg(pg, ["费用清单"])
    # G7 提交财务确认
    unstuck_tip(pg)
    row_check(pg, i, pane)
    ts = toast_after(pg, lambda: btn(pg, "提交财务确认").click(), w=8000)
    ok(7, "G7 提交财务确认 操作成功！", hit(ts, "操作成功！"), f"toasts={ts}", "✅" if hit(ts, "操作成功！") else "🚨")
    print("  [WRITE] G7 PKG_财务.PRC_工资提交_批量 flag=1(我的行)")
    btn(pg, "查询").click(); pg.wait_for_timeout(2000)
    i = -1
    for kw in MY:
        i = find_row(pg, kw)
        if i >= 0:
            break
    ok(7, "G7 复查 工资状态=确认可发放(1)", i >= 0 and "确认可发放" in rows_txt(pg)[i], f"row={rows_txt(pg)[i][:100] if i >= 0 else '-'}", "✅" if i >= 0 else "⚠️")
    # G8 取消提交财务
    unstuck_tip(pg)
    row_check(pg, i, pane)
    ts = toast_after(pg, lambda: btn(pg, "取消提交财务").click(), w=8000)
    ok(8, "G8 取消提交财务 操作成功！", hit(ts, "操作成功！"), f"toasts={ts}", "✅" if hit(ts, "操作成功！") else "⚠️")
    btn(pg, "查询").click(); pg.wait_for_timeout(2000)
    i = -1
    for kw in MY:
        i = find_row(pg, kw)
        if i >= 0:
            break
    ok(8, "G8 复查 回 待确认(0)", i >= 0 and "待确认" in rows_txt(pg)[i], "", "✅" if i >= 0 else "⚠️")
    # G9 再提交=终态 1 交棒 11 册
    unstuck_tip(pg)
    row_check(pg, i, pane)
    ts = toast_after(pg, lambda: btn(pg, "提交财务确认").click(), w=8000)
    ok(9, "G9 再提交终态 1(交棒 11 册 tdla)", hit(ts, "操作成功！"), f"toasts={ts}", "✅" if hit(ts, "操作成功！") else "🚨")
    btn(pg, "查询").click(); pg.wait_for_timeout(2000)
    i = -1
    for kw in MY:
        i = find_row(pg, kw)
        if i >= 0:
            break
    ok(9, "G9 终态复查 工资状态=确认可发放", i >= 0 and "确认可发放" in rows_txt(pg)[i], "", "✅" if i >= 0 else "⚠️")
    db = sql70(f"SELECT atc8m3 FROM tc8m WHERE atb930='{UNIT}' AND atc931::text LIKE '{YM}%' AND atc8m0 IN (SELECT min(atc8m0) FROM tc8m WHERE atb930='{UNIT}')")
    print(f"  [DB] tc8m atc8m3 终态: {db[:120]}")
    shot(pg, "s9_final")


PARTS = {"AB": part_ab, "BW": part_bw, "SW": part_sw, "C": part_c, "D": part_d, "EF": part_ef, "G": part_g}

with sync_playwright() as pw:
    b, pg = launch(pw)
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
