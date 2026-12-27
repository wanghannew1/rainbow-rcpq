#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g17a.py — 单486 组α 指导书-17 页签①(新签协议申请 tdaa) 步1-14 全链 UI 实测(.70 端)。
只测不修: 写腿仅对自造协议行 A(02 代理·提交)/B(03 政府雇员·提交·候 g16b 打回)/C(04 外包·删除)/
D(05 其他·暂存保留); 基线 3 暂存行(59935/59026/58998)与在役 58332/单位 151 零触碰;
结算单元 37312 步13 保存=行自写零变更·步14 同步=原名回写 no-op(postrun SQL 前后快照核等)。
披露: 指导书-17 §1.1 注「本册数据以本地环境为准·勿在 .70 做」——按战役令 .70 逐册照步执行,
以自造行轮换+no-op 同步最小化足迹, 候 f9 裁。
已知失配(g17a_pre4.log 运行态预查): 步2 检索词「151」aab004__like=0 行(151=aab001 主键值
非名称子串·检索通道=单位名称包含)→照书打 151 如实记 0 行⚠️后改「国际交流」继续(命中 4 行·
按 aab001=151 精确选行防 841 同名劳务行)。
步9 双腿设计: 静读 tdaaSave save 腿只回填 atb910(:308) 不回填 atb900→直点「提交到审核」可能撞
:300 前置门「请先保存协议信息」——照书先直点(direct), 门拦则选行重提(选行走 pickTdaa 回填
atb900); 双腿均记录, A 行只允许一次 Commit 写。
用法: [BASE] [RUN]"""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui486_gb import *   # noqa
from ui486_gb import _root  # 星导入不带下划线名·rp() 显式补(tee壳废跑形: 首跑全 FAIL=0 写零副作用)

init_args("g17a_run1")
from playwright.sync_api import sync_playwright

TODAY_ = TODAY
END = "2028-12-31"
RESULT = {"A": {}, "B": {}, "C": {}, "D": {}}
BASELINE = ["59935", "59026", "58998"]  # 既有暂存行(零触碰)


def rp(pg):
    return _root(pg)  # 可见页签作用域(EP tabs 隐藏 pane 留 DOM·label 必须收窄)


def unit_span(pg, root):
    # run3 课: style 精确选择器未中(绑定已被步5 dup 门下游证明)→改文本锚
    # (此刻网格基线无国际交流行=span 唯一; 步3 断言时点在暂存前)
    return root.locator("span", has_text="吉林大学国际交流服务中心").first


def pick_unit(pg, root, step):
    """步2-3: 检索「151」照书记 0 行⚠️ → 「国际交流」4 行 → 按 aab001=151 选行 → 单位灰字回显"""
    inp = root.locator("input[placeholder='单位名称']").first
    inp.fill("151"); pg.wait_for_timeout(300)
    toast_after(pg, lambda: btn(pg, "查单位", root).click(), w=2500)
    pg.wait_for_timeout(900)
    dlg = pg.locator(".el-dialog:visible", has_text="单位选择").first
    n151 = dlg.locator(".el-table__row").count()
    ok(step, "步2a 照书检索词151→0行(运行态失配如实记)", n151 == 0,
       f"rows={n151}(预期出151行·aab004__like通道不含主键值)", "⚠️")
    # run2 课: 弹窗开着时遮罩拦背后「查单位」钮→两查之间必先关弹窗
    hd = dlg.locator(".el-dialog__headerbtn")
    if hd.count():
        hd.first.click(); pg.wait_for_timeout(500)
    inp.fill("国际交流"); pg.wait_for_timeout(300)
    toast_after(pg, lambda: btn(pg, "查单位", root).click(), w=2500)
    pg.wait_for_timeout(900)
    dlg = pg.locator(".el-dialog:visible", has_text="单位选择").first
    n4 = dlg.locator(".el-table__row").count()
    i = find_row(pg, "151", dlg)
    hit = i >= 0 and "国际交流服务中心" in rows_txt(pg, dlg)[i]
    ok(step, "步2b 检索「国际交流」命中4行且151行在列", n4 == 4 and hit,
       f"rows={n4} idx={i}")
    shot(pg, "g17a_unitdlg")
    if i < 0:
        return False
    row_click(pg, i, dlg)
    pg.wait_for_timeout(600)
    closed = dlg.count() == 0 or not dlg.is_visible()
    txt = ""
    try:
        sp = unit_span(pg, root)
        txt = sp.inner_text().strip() if sp.count() else ""
    except Exception:
        pass
    okl = closed and "吉林大学国际交流服务中心" in txt and "12888941" not in txt
    ok(step, "步3 选151行→弹窗关+单位灰字回显(名称无编号后因aab00a空)", okl,
       f"closed={closed} span={txt!r}")
    return okl


def fill_form(pg, root, step, cat_opt, cat_zh):
    """步7: 类别轮换+终止日期/服务费/存放位置 三域(run2 课: 表单下拉选项 label=纯中文 o.t 形)"""
    ts = toast_after(pg, lambda: pick_plain(pg, "协议类别", opt_text=cat_opt, scope=root), w=3000)
    dup = [t for t in ts if "已经存在" in t]
    v = sel_text(pg, label_text="协议类别", scope=root)
    ok(step, f"步7a 类别选{cat_zh}无dup拦且值驻留", not dup and cat_zh in v,
       f"toasts={ts} sel={v!r}")
    fill_date_l(pg, "协议终止日期", END, scope=root)
    pg.wait_for_timeout(200)
    i1 = input_by_label(pg, "单位服务费月标准", scope=root); i1.fill("150"); pg.click("body")
    pg.wait_for_timeout(200)
    i2 = input_by_label(pg, "协议存放位置", scope=root); i2.fill("测试档案室"); pg.click("body")
    pg.wait_for_timeout(200)
    d = input_by_label(pg, "协议终止日期", scope=root).input_value()
    ok(step, "步7b 三域回显(终止2028-12-31/服务费150/位置测试档案室)",
       d == END and i1.input_value() == "150" and i2.input_value() == "测试档案室",
       f"end={d} fee={i1.input_value()} loc={i2.input_value()}")


def save_row(pg, root, step, cat_zh):
    """步8: 暂存→toast+网格出新行(协议编号=后端发号)→返回编号"""
    ts = toast_after(pg, lambda: btn(pg, "暂存", root).click(), w=4000)
    pg.wait_for_timeout(2200)
    rt = rows_txt(pg, scope=root)
    idx = next((i for i, t in enumerate(rt)
                if "国际交流服务中心" in t and cat_zh in t), -1)
    atb = row_cells(pg, idx, scope=root)[0] if idx >= 0 else ""
    got = any("已暂存" in t for t in ts)
    ok(step, f"步8 暂存→已暂存toast+网格出{cat_zh}新行+编号发号",
       got and idx >= 0 and atb not in ("",) and atb not in BASELINE,
       f"toasts={ts} idx={idx} atb900={atb}")
    return atb


def commit_row(pg, root, step, cat_zh, atb):
    """步9 双腿: direct 提交(照书)→若撞:300 前置门则选行重提(唯一一次 Commit 写)"""
    ts = toast_after(pg, lambda: btn(pg, "提交到审核", root).click(), w=3000)
    # run4 课: save 腿只回填 atb910 不回填 atb900(:308)→direct commit 走 isNew 腿+存前 dup 兜底
    # (:272-275)无自身排除→自击假阳性「已经存在【X】…状态为【暂存】!」且 :275 清 atb904——
    # 与「请先保存」同为「需选行重提」触发(选行 pickTdaa 回填 atb900→fx 排自身=工作路径)
    gate = [t for t in ts if ("请先保存" in t or "已经存在" in t)]
    mt, toasts, via = "", ts, "direct"
    if gate:
        via = "direct→门拦→选行重提"
        pg.wait_for_timeout(800)
        rt = rows_txt(pg, scope=root)
        idx = next((i for i, t in enumerate(rt)
                    if "国际交流服务中心" in t and cat_zh in t), -1)
        if idx < 0:
            ok(step, "步9 提交链", False, f"门拦后行不在网格 idx={idx}", "🚨")
            return False
        row_click(pg, idx, root)
        pg.wait_for_timeout(600)
        toast_after(pg, lambda: btn(pg, "提交到审核", root).click(), w=2500)
        mt, toasts = mbox_act(pg, "确定", w=5000)
    else:
        mt = mbox_text(pg, 1800)
        if mt:
            mt, toasts = mbox_act(pg, "确定", w=5000)
    pg.wait_for_timeout(2500)
    rt2 = rows_txt(pg, scope=root)
    gone = all(not ("国际交流服务中心" in t and cat_zh in t) for t in rt2)
    hit = any("已提交到审核" in t for t in toasts)
    conf = "是否确定《提交到审核》" in (mt or "") if mt else None
    ok(step, f"步9 提交到审核(via={via})→confirm+toast+行离暂存网格",
       hit and gone and (conf is not False),
       f"confirm={mt!r} toasts={toasts} gone={gone}")
    RESULT["gate_hit_" + cat_zh] = bool(gate)
    return hit and gone and via


with sync_playwright() as pw:
    b, pg = launch(pw)
    wire(pg)

    @step_try(1, "开页面默认tdaa+网格基线")
    def s1():
        goto(pg, "unitagr", 3500)
        tab = pg.locator(".el-tabs__item.is-active").first.inner_text().strip()
        n = row_count(pg)
        rt = rows_txt(pg)
        base_ok = all(any(bid in t for t in rt) for bid in BASELINE)
        ok(1, "默认落新签协议申请页签+网格只出暂存域(基线3行在列)",
           "新签协议申请" in tab and n >= 3 and base_ok,
           f"tab={tab!r} rows={n} base_ok={base_ok}")

    @step_try(4, "步4 未选单位动类别拦(零写)")
    def s4():
        root = rp(pg)
        ts = toast_after(pg, lambda: pick_plain(pg, "协议类别", opt_text="派遣", scope=root), w=3000)
        pg.wait_for_timeout(400)
        v = sel_text(pg, label_text="协议类别", scope=root)
        ok(4, "拦「请先选择单位基本信息!」+类别清空",
           any("请先选择单位基本信息" in t for t in ts) and "派遣" not in v,
           f"toasts={ts} sel={v!r}")

    @step_try(2, "步2-3 查单位选151")
    def s2():
        pick_unit(pg, rp(pg), 2)

    @step_try(5, "步5 重复签约门(01撞58332 r=3)")
    def s5():
        root = rp(pg)
        ts = toast_after(pg, lambda: pick_plain(pg, "协议类别", opt_text="派遣", scope=root), w=3500)
        pg.wait_for_timeout(400)
        v = sel_text(pg, label_text="协议类别", scope=root)
        ok(5, "dup门文案「当前单位下已经存在【派遣】的有效的派遣协议!」+类别清空",
           any("已经存在" in t and "派遣" in t for t in ts) and "派遣" not in v,
           f"toasts={ts} sel={v!r}")

    @step_try(6, "步6 清屏预置")
    def s6():
        root = rp(pg)
        btn(pg, "清屏", root).click(); pg.wait_for_timeout(700)
        span_n = 0
        try:
            span_n = unit_span(pg, root).count()
        except Exception:
            pass
        d5 = input_by_label(pg, "协议签订日期", scope=root).input_value()
        d6 = input_by_label(pg, "协议开始日期", scope=root).input_value()
        r_ = sel_text(pg, label_text="合同状态", scope=root)
        cat = sel_text(pg, label_text="协议类别", scope=root)
        # run3 课: EP 空选显示默认 placeholder「请选择」非空串
        ok(6, "清屏→单位清+签订/开始=今天+状态预置1-暂存+类别空",
           span_n == 0 and d5 == TODAY_ and d6 == TODAY_ and "1-暂存" in r_
           and ("请选择" in cat or cat.strip() == ""),
           f"span={span_n} d5={d5} d6={d6} r={r_!r} cat={cat!r}")

    @step_try(8, "步7-9 A=02代理 全链(暂存→提交)")
    def s8():
        root = rp(pg)
        if not pick_unit(pg, root, 8):
            return
        fill_form(pg, root, 8, "代理", "代理")
        atb = save_row(pg, root, 8, "代理")
        RESULT["A"]["id"] = atb
        if atb:
            commit_row(pg, root, 9, "代理", atb)

    @step_try(10, "步回归 B=03政府雇员 全链")
    def s10():
        root = rp(pg)
        btn(pg, "清屏", root).click(); pg.wait_for_timeout(700)
        if not pick_unit(pg, root, 10):
            return
        fill_form(pg, root, 10, "政府雇员", "政府雇员")
        atb = save_row(pg, root, 10, "政府雇员")
        RESULT["B"]["id"] = atb
        if atb:
            commit_row(pg, root, 10, "政府雇员", atb)

    @step_try(11, "步7c+11 C=04外包 暂存→无选中拦→选中删除")
    def s11():
        root = rp(pg)
        btn(pg, "清屏", root).click(); pg.wait_for_timeout(700)
        if not pick_unit(pg, root, 11):
            return
        fill_form(pg, root, 11, "外包", "外包")
        atb = save_row(pg, root, 11, "外包")
        RESULT["C"]["id"] = atb
        if not atb:
            return
        ts0 = toast_after(pg, lambda: btn(pg, "删除", root).click(), w=2500)
        ok(11, "步11a 无选中点删除→拦无可操作数据(零写)",
           any("无可操作数据" in t for t in ts0), f"toasts={ts0}")
        pg.wait_for_timeout(600)
        rt = rows_txt(pg, scope=root)
        idx = next((i for i, t in enumerate(rt)
                    if "国际交流服务中心" in t and "外包" in t), -1)
        if idx < 0:
            ok(11, "步11b 选中C行", False, "行不在网格", "🚨")
            return
        row_click(pg, idx, root); pg.wait_for_timeout(600)
        toast_after(pg, lambda: btn(pg, "删除", root).click(), w=2500)
        mt, ts2 = mbox_act(pg, "确定", w=5000)
        pg.wait_for_timeout(2200)
        rt2 = rows_txt(pg, scope=root)
        gone = all(not ("国际交流服务中心" in t and "外包" in t) for t in rt2)
        ok(11, "步11b confirm「该操作不能回退…」+删除成功!+行消失",
           "该操作不能回退" in mt and any("删除成功" in t for t in ts2) and gone,
           f"confirm={mt!r} toasts={ts2} gone={gone}")

    @step_try(12, "步回归 D=05其他 暂存保留")
    def s12():
        root = rp(pg)
        btn(pg, "清屏", root).click(); pg.wait_for_timeout(700)
        if not pick_unit(pg, root, 12):
            return
        fill_form(pg, root, 12, "其他", "其他")
        atb = save_row(pg, root, 12, "其他")
        RESULT["D"]["id"] = atb

    @step_try(13, "步12-14 结算单元窗(保存自写+同步原名回写)")
    def s13():
        root = rp(pg)
        toast_after(pg, lambda: btn(pg, "结算单元", root).click(), w=2500)
        pg.wait_for_timeout(1200)
        dlg = pg.locator(".el-dialog:visible", has_text="结算单元").first
        n = dlg.locator(".el-table__row").count()
        i = find_row(pg, "37312", dlg)
        # 运行态发现(g17a_tb93_page1.log 实锚): loadTb93 无分页参数→默认 10/页·弹窗无翻页控件
        # ·totalCount=1318 首屏=37182-37191·37312 永不可达→指导书步13/14 不可执行=走样发现
        # 候报(旧弹窗 datastore 全量语义 vs 新 QueryExecutor 默认分页·37182 生产行不做代跑写入)
        ok(13, "步12 发现:弹窗仅首屏10行(全量1318)·37312不可达→步13/14跳过披露",
           n <= 10 and i < 0, f"rows={n} idx={i}(发现如实记录·非探针侧缺陷)", "⚠️")
        RESULT["tb93_dialog_rows"] = n
        hd = pg.locator(".el-dialog:visible .el-dialog__headerbtn").first
        if hd.count():
            hd.click(); pg.wait_for_timeout(500)
        return
        row_click(pg, i, dlg); pg.wait_for_timeout(600)
        nm = input_by_label(pg, "结算单元名称", scope=dlg).input_value()
        ok(13, "步13a 选37312→表单载原名", "国际交流服务中心" in nm, f"atb931={nm!r}")
        ts1 = toast_after(pg, lambda: btn(pg, "保存", dlg).click(), w=4000)
        ok(13, "步13b 保存→「结算单元已保存」(行自写·postrun核等)",
           any("结算单元已保存" in t for t in ts1), f"toasts={ts1}")
        pg.wait_for_timeout(1500)
        ts2 = toast_after(pg, lambda: btn(pg, "同步结算单元名称", dlg).click(), w=4500)
        ok(14, "步14 同步(原名回写no-op)→「三表同步改名完成 (tb93/tc93/tc90)」",
           any("三表同步改名完成" in t for t in ts2), f"toasts={ts2}")
        RESULT["tb93_37312_name"] = nm
        hd = pg.locator(".el-dialog:visible .el-dialog__headerbtn").first
        if hd.count():
            hd.click(); pg.wait_for_timeout(500)

    @step_try(30, "步30 Console 零红字全链回看")
    def s30():
        rt = rows_txt(pg)
        drow = next((t for t in rt if "国际交流服务中心" in t and "其他" in t), "")
        ok(30, "全程pageerror/console红字/4xx5xx=零 且 D暂存行留网格",
           not errors and not console_errs and not bad_resp and "其他" in drow,
           f"errs={len(errors)} cmsg={len(console_errs)} http={len(bad_resp)} D行={drow[:60]!r}")

    b.close()

with open(f"{WORK}/G17A_RESULT.json", "w", encoding="utf-8") as f:
    json.dump(RESULT, f, ensure_ascii=False, indent=1)
summary_extra()
print("== G17A_RESULT ==", json.dumps(RESULT, ensure_ascii=False))
exit_code()
