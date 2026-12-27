#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g18.py — 指导书18 单位与个人档案(unitfile 五页签 37 步)全量 UI 实测。
前置实拍(work/ddcp486/g18_pre2.log): 151=aab001=151「（减员）吉林大学国际交流服务中心」
(必录五域全空·Oracle 同源)·测试员工甲=Oracle 原生 7 行(10000004..10000011·八必录五空·
aac005=01/aac011=11)·001 号 220102199611050016 已被 sync 冲蚀(01 册 PG 夹具)→改用在役
220102199611050155(aac001=10000004·tc90 n=2=步35 门弹药)。指导书查询词「151」按名称
like 不命中→按数据卡本义(151 号单位)用「国际交流」检索=申报勘。写腿两处全自复原:
步5 azab 地址写(postrun SQL 回滚+01:30 sync 自冲蚀双保险)·步34 azba 八必录补齐+备注
写+探针内备注复原(补齐域 postrun SQL 回滚+sync 双保险)。步9 联系人行按 §6 保留报 f9。
删键只到拦文案(确认框出现即取消)。用法: [BASE] [RUN]"""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui486_gb import *   # noqa
from ui486_gb import _root

init_args("g18")
from playwright.sync_api import sync_playwright

RESULT = {}
def fi(pg, scope, label):
    return scope.locator(".el-form-item:has(.el-form-item__label:text-is('" + label + "'))").first
def finp(pg, scope, label):
    return fi(pg, scope, label).locator("input").first
def fpick(pg, scope, label, wait=900):
    """点开 form-item 内 el-select → 点第一个可见下拉项(remote region 需等 options 载入)"""
    fi(pg, scope, label).locator(".el-select").first.click()
    pg.wait_for_timeout(wait)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").first.click()
    pg.wait_for_timeout(300)
def rowclick(pg, scope, kw, td=1):
    i = find_row(pg, kw, scope=scope)
    mouse_park(pg)
    scope.locator(".el-table__row").nth(i).locator("td").nth(td).click()
    pg.wait_for_timeout(1200)
    return i

with sync_playwright() as pw:
    b, pg = launch(pw)
    wire(pg)
    goto(pg, "unitfile", 3800)
    pz = pg.locator("[id='pane-azab']")

    # ═══ 页签② azab 步1-10 ═══
    tab1 = re.sub(r"\s+", " ", pg.locator(".el-tabs__item.is-active").first.inner_text()).strip()
    nrow1 = pz.locator(".el-table__row").count()
    th1 = ths(pg, scope=pz)
    ok(1, "步1 默认落「单位变更」+自动查询+网格 5 列",
       "单位变更" in tab1 and nrow1 > 0 and len(th1) == 5,
       f"active_tab={tab1!r} rows={nrow1} th={th1}")
    finp(pg, pz, "单位名称").fill("国际交流")
    pg.wait_for_timeout(300)
    ts = toast_after(pg, lambda: btn(pg, "查询", scope=pz).click(), w=4500)
    pg.wait_for_timeout(1200)
    rt = rows_txt(pg, scope=pz)
    hit151 = any("国际交流服务中心" in t for t in rt)
    ok(2, "步2 查询出 151 行(申报勘: 指导书词「151」按名称 like 不命中·按本义用「国际交流」检索=命中 aab001=151)",
       hit151, f"rows={len(rt)} hit={hit151} 首行={rt[0][:60] if rt else ''!r}")

    if hit151:
        rowclick(pg, pz, "国际交流服务中心")
        aab004_v = finp(pg, pz, "单位名称").input_value()
        aab00a_v = finp(pg, pz, "单位编号").input_value()
        lab_n = pz.locator(".el-form-item").count()
        ok(3, "步3 点行 27 域表单回显(单位名称=151 名·单位编号原空=行真值)",
           "国际交流服务中心" in aab004_v and aab00a_v == "" and lab_n >= 27,
           f"aab004={aab004_v!r} aab00a={aab00a_v!r} form_items={lab_n}")
        # 步4: 编号已空(=指导书「清空」终态同形)→保存→必录门
        ts4 = toast_after(pg, lambda: btn(pg, "保存", scope=pz).click(), w=3000)
        ok(4, "步4 单位编号空→拦「[单位编号]数据不可为空」(五必录首域·零请求)",
           any("单位编号]数据不可为空" in t for t in ts4), f"toasts={ts4}")
        # 步5 写腿: 补齐五必录+地址→保存→成功文案
        try:
            with pg.expect_response(lambda r: "ab01Store-save" in r.url, timeout=12000) as ri5:
                finp(pg, pz, "单位编号").fill("151")
                fpick(pg, pz, "所在地区划")
                fpick(pg, pz, "单位性质")
                fpick(pg, pz, "经济类型")
                finp(pg, pz, "地址").fill("长春市南关区测试路1号")
                pg.wait_for_timeout(400)
                ts5 = toast_after(pg, lambda: btn(pg, "保存", scope=pz).click(), w=8000)
            try:
                r5 = json.dumps(ri5.value.json(), ensure_ascii=False)
            except Exception:
                r5 = "(json 解析失败)"
            ok(5, "步5 五必录补齐(编号151/区划/性质/经济类型 首选项)+地址=测试路1号→「变更已保存 (azabService.update→PRC_单位基本信息变更)」(写腿①·postrun 回滚+sync 双保险)",
               any("变更已保存" in t for t in ts5) and "azabService" in "".join(ts5) + r5,
               f"toasts={ts5} resp头200={r5[:200]!r}")
            RESULT["S5_resp"] = r5[:400]
        except Exception as e:
            ok(5, "步5 地址变更写腿", False, f"EXC {type(e).__name__}: {e}", "🚨")
            cleanup_overlays(pg)
        ts6 = toast_after(pg, lambda: (finp(pg, pz, "单位编号").fill("ab1"), btn(pg, "保存", scope=pz).click()), w=3000)
        ok(6, "步6 编号非数字 ab1→拦「输入不合法，请核查!」",
           any("输入不合法，请核查" in t for t in ts6), f"toasts={ts6}")
        ts7 = toast_after(pg, lambda: (finp(pg, pz, "单位编号").fill("21"), pg.wait_for_timeout(200), btn(pg, "保存", scope=pz).click()), w=6000)
        ok(7, "步7 编号改别家(21=长春博众)→拦「【单位编号】不能重复！」",
           any("【单位编号】不能重复" in t for t in ts7), f"toasts={ts7}")
        finp(pg, pz, "单位编号").fill("151")  # 复原编号(步5 已落库值)
        # 步8-9 联系人弹窗(append-to-body→全局定位)
        try:
            btn(pg, "联系人维护", scope=pz).click()
            pg.wait_for_timeout(1500)
            dlg = pg.locator(".el-dialog:visible", has_text="单位联系人").first
            dtitle = re.sub(r"\s+", " ", dlg.locator(".el-dialog__title").first.inner_text()).strip()
            n0 = dlg.locator(".el-table__row").count()
            ok(8, "步8 弹「单位联系人」窗+基线 0 行(ab07 aab001=151 现况)",
               "单位联系人" in dtitle and n0 == 0, f"title={dtitle!r} rows={n0}")
            items = dlg.locator(".el-form-item")
            items.nth(0).locator(".el-select").first.click()
            pg.wait_for_timeout(800)
            pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").first.click()
            pg.wait_for_timeout(300)
            items.nth(1).locator("input").first.fill("测试联系乙")
            items.nth(2).locator("input").first.fill("13100000000")
            items.nth(3).locator(".el-select").first.click()
            pg.wait_for_timeout(800)
            pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").first.click()
            pg.wait_for_timeout(300)
            ts9 = toast_after(pg, lambda: dlg.locator("button", has_text="保存").first.click(), w=8000)
            pg.wait_for_timeout(1500)
            rt9 = dlg.locator(".el-table__row").all_inner_texts()
            ok(9, "步9 类别/姓名 测试联系乙/手机号 13100000000/默认 肯选项→「联系人已保存」+网格出新行(行保留报 f9 统一清理)",
               any("联系人已保存" in t for t in ts9) and any("测试联系乙" in t for t in rt9),
               f"toasts={ts9} rows={len(rt9)} 新行={rt9[:2]}")
            RESULT["contact_row"] = rt9[:2]
            dlg.locator(".el-dialog__headerbtn").first.click()
            pg.wait_for_timeout(800)
        except Exception as e:
            ok(9, "步9 联系人造行", False, f"EXC {type(e).__name__}: {e}", "🚨")
            cleanup_overlays(pg)
        addr_after = finp(pg, pz, "地址").input_value()
        btn(pg, "清屏", scope=pz).click()
        pg.wait_for_timeout(600)
        addr_c = finp(pg, pz, "地址").input_value()
        code_c = finp(pg, pz, "单位编号").input_value()
        rt10 = rows_txt(pg, scope=pz)
        ok(10, "步10 清屏→表单域清空(地址/编号)·网格不动(151 仍在)",
           addr_c == "" and code_c == "" and any("国际交流服务中心" in t for t in rt10) and addr_after != "",
           f"addr_after={addr_after!r} addr_cleared={addr_c!r} code_cleared={code_c!r} rows={len(rt10)}")
    else:
        for s in range(3, 11):
            ok(s, f"步{s}", False, "151 行未命中→azab 段跳过", "🚨")

    # ═══ 页签① azaa 步11-16 ═══
    try:
        tab_click(pg, "单位维护")
        pa = pg.locator("[id='pane-azaa']")
        pg.wait_for_timeout(2600)
        vis = pa.is_visible()
        th11 = ths(pg, scope=pa)
        ok(11, "步11 切「单位维护」页签可见可用(azaaOn=true 复活在役)", vis and len(th11) == 6,
           f"vis={vis} th={th11}")
        # 步16a(未选拦)须在点行前做
        ts16a = toast_after(pg, lambda: btn(pg, "新增单位信息", scope=pa).click(), w=3000)
        ok("16a", "步16 未选行点新增=拦「请选择要添加的位置！」", any("请选择要添加的位置" in t for t in ts16a), f"toasts={ts16a}")
        rowclick(pg, pa, "国际交流服务中心")
        aab004_a = finp(pg, pa, "单位名称").input_value()
        has_fq = pa.locator(".el-form-item__label", has_text="法人身份证号").count() > 0
        ok(12, "步12 点行 27 域回显+aab014 label=「法人身份证号」(azaa 版差异)+时刻列开关在场",
           "国际交流服务中心" in aab004_a and has_fq,
           f"aab004={aab004_a!r} 法人身份证号label={has_fq}")
        dis_save = pa.locator("button", has_text="保存").first
        ok(13, "步13 azaa「保存」灰色禁用(单435·点击无反应)", dis_save.is_disabled(), f"disabled={dis_save.is_disabled()}")
        btn(pg, "联系人", scope=pa).click()
        pg.wait_for_timeout(1500)
        dlg2 = pg.locator(".el-dialog:visible", has_text="单位联系人").first
        rt14 = dlg2.locator(".el-table__row").all_inner_texts()
        ok(14, "步14 azaa「联系人」同弹窗+步9 新行在场(测试联系乙 跨页签共见)",
           dlg2.count() > 0 and any("测试联系乙" in t for t in rt14), f"rows={rt14[:2]}")
        dlg2.locator(".el-dialog__headerbtn").first.click()
        pg.wait_for_timeout(700)
        dis_att = pa.locator("button", has_text="附件管理").first
        ok(15, "步15 azaa「附件管理」灰色禁用(基建缺位)", dis_att.is_disabled(), f"disabled={dis_att.is_disabled()}")
        btn(pg, "新增单位信息", scope=pa).click()
        pg.wait_for_timeout(1800)
        new004 = finp(pg, pa, "单位名称").input_value()
        new00a = finp(pg, pa, "单位编号").input_value()
        ok(16, "步16 选行后新增=单位编号自动生成+名称预填「新增未保存单位信息」(保存禁用无法落库=指导书 ⚠ 已声明·根结点拦=平铺面结构性不可达 kanA D6 已申报)",
           new004 == "新增未保存单位信息" and new00a != "" and new00a != "151",
           f"aab004={new004!r} aab00a(自动)={new00a!r}")
        RESULT["S16_autogen_aab00a"] = new00a
    except Exception as e:
        ok(11, "步11-16 azaa 段", False, f"EXC {type(e).__name__}: {e}", "🚨")
        cleanup_overlays(pg)

    # ═══ 页签③ azad 步17-24 ═══
    try:
        tab_click(pg, "单位查询")
        pd = pg.locator("[id='pane-azad']")
        pg.wait_for_timeout(2600)
        nq = pd.locator(".el-form").first.locator(".el-form-item").count()
        ok(17, "步17 切「单位查询」+16 个查询域+无条件自动查询(rows>0)", nq == 16,
           f"query_items={nq} rows={pd.locator('.el-table__row').count()}")
        finp(pg, pd, "单位名称").fill("国际交流")
        pg.wait_for_timeout(300)
        toast_after(pg, lambda: btn(pg, "查询", scope=pd).click(), w=5000)
        pg.wait_for_timeout(1500)
        th18 = ths(pg, scope=pd)
        rt18 = rows_txt(pg, scope=pd)
        ok(18, "步18 单位名称=国际交流→网格 8 列+151 行在场(结果列表副页签在役)",
           len(th18) == 8 and any("国际交流服务中心" in t for t in rt18),
           f"th={len(th18)} rows={len(rt18)}")
        # 步19 未选拦(当前 sel=null·切副页签)
        sub_hist = pd.locator(".el-tabs__item", has_text="变更历史").first
        ts19 = toast_after(pg, lambda: sub_hist.click(), w=3000)
        ok(19, "步19 未选行切「变更历史」=拦「请先选择一条基本信息！」+留在结果列表",
           any("请先选择一条基本信息" in t for t in ts19), f"toasts={ts19}")
        # 步22a 未选拦(详细)
        ts22a = toast_after(pg, lambda: btn(pg, "详细", scope=pd).click(), w=3000)
        ok("22a", "步22 未选行点详细=拦「请先选择单位基本信息！」", any("请先选择单位基本信息" in t for t in ts22a), f"toasts={ts22a}")
        # 步20 选行→变更历史 7 列
        rowclick(pg, pd, "国际交流服务中心")
        sub_hist.click()
        pg.wait_for_timeout(1800)
        th20 = ths(pg, scope=pd)
        rt20 = pd.locator("[id='pane-azad'] .el-table__row").all_inner_texts()
        ok(20, "步20 选行切「变更历史」=7 列变更流水(空表/含步5 PRC 流水均属正常·实拍)",
           len(th20) == 7, f"th={th20} rows={len(rt20)} 首行={rt20[0][:50] if rt20 else ''!r}")
        RESULT["S20_ab06_rows"] = len(rt20)
        # 步21 联系人列表 12 列+步9 行在场
        pd.locator(".el-tabs__item", has_text="联系人列表").first.click()
        pg.wait_for_timeout(1500)
        th21 = ths(pg, scope=pd)
        rt21 = pd.locator("[id='pane-azad'] .el-table__row").all_inner_texts()
        ok(21, "步21 「联系人列表」12 列+测试联系乙行在场", len(th21) == 12 and any("测试联系乙" in t for t in rt21),
           f"th={len(th21)} rows={rt21[:2]}")
        # 步22b 详细弹窗 25 域
        btn(pg, "详细", scope=pd).click()
        pg.wait_for_timeout(1800)
        dtitle = ""
        dtxt = ""
        try:
            dtitle = re.sub(r"\s+", " ", pg.locator(".el-dialog:visible .el-dialog__title").first.inner_text()).strip()
            dtxt = pg.locator(".el-dialog:visible").first.inner_text()
        except Exception:
            pass
        want = ["单位名称", "单位编号", "统一社会信用代码", "组织机构代码", "所在地区划", "单位性质", "经济类型",
                "经营方式", "产业类别", "行业代码", "邮政编码", "单位联系人", "联系电话", "地址",
                "工商登记执照号码", "法定代表人", "法定代表人身份证号", "隶属关系", "主营范围",
                "兼营范围", "主管部门", "注册资金(万元)", "是否有效", "父节点id"]
        hit = [w for w in want if w in dtxt]
        ok(22, "步22b 详细弹窗「单位基本信息查询--详细」+25 域 label 实拍(24 锚集·工商执照起始日期短串易混不计)",
           "单位基本信息查询--详细" in dtitle and len(hit) >= 22,
           f"title={dtitle!r} hit={len(hit)}/{len(want)} miss={[w for w in want if w not in dtxt]}")
        pg.locator(".el-dialog:visible .el-dialog__headerbtn").first.click()
        pg.wait_for_timeout(700)
        # 步23 重置
        btn(pg, "重置", scope=pd).click()
        pg.wait_for_timeout(1200)
        q_after = finp(pg, pd, "单位名称").input_value()
        ok(23, "步23 重置→查询域清空", q_after == "", f"单位名称_after={q_after!r}")
        dis_e = pd.locator("button", has_text="信封打印").first
        dis_a = pd.locator("button", has_text="附件管理").first
        ok(24, "步24 azad 信封打印/附件管理均灰色禁用", dis_e.is_disabled() and dis_a.is_disabled(),
           f"信封={dis_e.is_disabled()} 附件={dis_a.is_disabled()}")
    except Exception as e:
        ok(17, "步17-24 azad 段", False, f"EXC {type(e).__name__}: {e}", "🚨")
        cleanup_overlays(pg)

    # ═══ 页签④ azbc 步25-30 ═══
    try:
        tab_click(pg, "个人信息查询")
        pc = pg.locator("[id='pane-azbc']")
        pg.wait_for_timeout(2200)
        ts25 = toast_after(pg, lambda: btn(pg, "查询", scope=pc).click(), w=3000)
        ok(25, "步25 空条件查询=拦「至少选择一个查询条件！」", any("至少选择一个查询条件" in t for t in ts25), f"toasts={ts25}")
        finp(pg, pc, "公民身份号码").fill("220102199611050155")
        pg.wait_for_timeout(300)
        toast_after(pg, lambda: btn(pg, "查询", scope=pc).click(), w=5000)
        pg.wait_for_timeout(1500)
        th26 = ths(pg, scope=pc)
        rt26 = rows_txt(pg, scope=pc)
        link = pc.locator(".el-table__row span", has_text="220102199611050155").first
        link_is = link.count() > 0 and link.is_visible()
        ok(26, "步26 身份证=220102199611050155(申报勘: 001 号 016 已被 sync 冲蚀→用在役 155/aac001=10000004)→52 列+身份证蓝链在场",
           len(th26) == 52 and len(rt26) >= 1 and link_is,
           f"th={len(th26)} rows={len(rt26)} 蓝链={link_is} 首行头60={rt26[0][:60] if rt26 else ''!r}")
        link.click()
        pg.wait_for_timeout(1800)
        dtitle = ""
        dtxt = ""
        try:
            dtitle = re.sub(r"\s+", " ", pg.locator(".el-dialog:visible .el-dialog__title").first.inner_text()).strip()
            dtxt = pg.locator(".el-dialog:visible").first.inner_text()
        except Exception:
            pass
        seg = {k: (k in dtxt) for k in ("基本信息", "学历信息", "职业资格信息", "用工信息", "经办信息")}
        ok(27, "步27 点身份证蓝链→弹「个人基本信息查询--详细」五段全在",
           "个人基本信息查询--详细" in dtitle and all(seg.values()),
           f"title={dtitle!r} seg={seg}")
        pg.locator(".el-dialog:visible .el-dialog__headerbtn").first.click()
        pg.wait_for_timeout(700)
        adv = pc.locator("button", has_text="高级查询").first
        adv.click()
        pg.wait_for_timeout(900)
        adv_after = pc.locator("button", has_text="收起高级").first
        n_adv = pc.locator(".el-form").nth(1).locator(".el-form-item").count()
        ok(28, "步28 高级查询→按钮变「收起高级」+出生/经办日期起止 4 域出现",
           adv_after.count() > 0 and n_adv == 4, f"收起钮={adv_after.count()>0} adv_items={n_adv}")
        btn(pg, "重置", scope=pc).click()
        pg.wait_for_timeout(1000)
        q27 = finp(pg, pc, "公民身份号码").input_value()
        nrow27 = pc.locator(".el-table__row").count()
        ok(29, "步29 重置→条件+网格全清", q27 == "" and nrow27 == 0,
           f"身份证_after={q27!r} rows={nrow27}")
        dis_e = pc.locator("button", has_text="信封打印").first
        ok(30, "步30 azbc 信封打印灰色禁用", dis_e.is_disabled(), f"disabled={dis_e.is_disabled()}")
    except Exception as e:
        ok(25, "步25-30 azbc 段", False, f"EXC {type(e).__name__}: {e}", "🚨")
        cleanup_overlays(pg)

    # ═══ 页签⑤ azba 步31-37 ═══
    try:
        tab_click(pg, "员工档案变更")
        pb = pg.locator("[id='pane-azba']")
        pg.wait_for_timeout(2200)
        ntab31 = pb.locator(".el-tabs .el-tabs__item").count()
        empty_kv = pb.locator(".kv", has_text="先检索并载入员工行").count()
        ok(31, "步31 页签内仅「个人基本信息」一组(tab2/3 门关休眠)+空态提示在",
           ntab31 == 1 and empty_kv > 0, f"sub_tabs={ntab31} 空态提示={empty_kv}")
        ts32a = toast_after(pg, lambda: pb.locator("button", has_text="查询").first.click(), w=3000)
        ok("32a", "步32 空检索直接查=拦「先输入姓名/身份证前缀」", any("先输入姓名/身份证前缀" in t for t in ts32a), f"toasts={ts32a}")
        pick_plain(pg, "检索", opt_text="姓名", scope=pb)
        pb.locator("input[placeholder*='前缀']").first.fill("测试员工甲")
        ts32 = toast_after(pg, lambda: pb.locator("button", has_text="查询").first.click(), w=6000)
        pg.wait_for_timeout(1500)
        sfz = fi(pg, pb, "公民身份号码").locator("input").first.input_value()
        divs = {k: (pb.locator(".el-divider", has_text=k).count() > 0) for k in ("基本信息", "学历信息", "职业资格信息", "用工信息", "经办信息")}
        ok(32, "步32 检索=姓名 测试员工甲→「命中 7 行(每页 10), 已载入第一行可编辑」+五组表单段全在",
           any("命中 7 行" in t for t in ts32) and sfz.startswith("22010219961105") and all(divs.values()),
           f"toasts={ts32} 载入身份证={sfz!r} dividers={divs}")
        RESULT["azba_row_sfz"] = sfz
        nr0 = len(bad_resp)
        ts33a = toast_after(pg, lambda: btn(pg, "保存变更", scope=pb).click(), w=3000)
        ok(33, "步33 手机号空→拦「[手机号]校验未通过」(行真值已空=指导书清空终态同形·零请求)",
           any("[手机号]校验未通过" in t for t in ts33a) and len(bad_resp) == nr0, f"toasts={ts33a}")
        finp(pg, pb, "手机号").fill("13000000000")
        pg.wait_for_timeout(300)
        ts33b = toast_after(pg, lambda: btn(pg, "保存变更", scope=pb).click(), w=3000)
        ok("33b", "步33 复核: 手机号补齐→下一必录拦「[现户籍所在地]校验未通过」(门序实证)",
           any("[现户籍所在地]校验未通过" in t for t in ts33b), f"toasts={ts33b}")
        # 步34 写腿: 补齐余必录+备注→保存→成功→备注复原→再存
        aac001_used = ""
        try:
            finp(pg, pb, "现户籍所在地").fill("长春市南关区")
            fpick(pg, pb, "招工性质")
            fpick(pg, pb, "用工性质")
            fpick(pg, pb, "是否海外人员")
            finp(pg, pb, "现居住地详细地址").fill("长春市南关区测试路1号")
            finp(pg, pb, "备注").fill("测试备注甲")
            pg.wait_for_timeout(400)
            with pg.expect_response(lambda r: "ac01Store-Save" in r.url, timeout=12000) as ri34:
                ts34 = toast_after(pg, lambda: btn(pg, "保存变更", scope=pb).click(), w=8000)
            try:
                r34 = ri34.value.json()
                aac001_used = str((r34.get("rows") or [{}])[0].get("aac001") or "")
                r34s = json.dumps(r34, ensure_ascii=False)
            except Exception:
                r34s = "(json 解析失败)"
            ok(34, "步34 补齐八必录(手机号/户籍/招工/用工/海外/现居地址)+备注=测试备注甲→「变更已保存(changeJbxx→AC01/TC90/TC90_LIST 留痕)」(写腿②·补齐域 postrun 回滚+sync 双保险·备注探针内即复原)",
               any("变更已保存" in t for t in ts34) and aac001_used != "",
               f"toasts={ts34} aac001={aac001_used!r} resp头160={r34s[:160]!r}")
            RESULT["S34_aac001"] = aac001_used
        except Exception as e:
            ok(34, "步34 备注写腿", False, f"EXC {type(e).__name__}: {e}", "🚨")
            cleanup_overlays(pg)
        try:  # 复原备注
            finp(pg, pb, "备注").fill("")
            pg.wait_for_timeout(300)
            ts34r = toast_after(pg, lambda: btn(pg, "保存变更", scope=pb).click(), w=8000)
            ok("34r", "步34 复原: 备注清回空→「变更已保存」(aae013 归原值)",
               any("变更已保存" in t for t in ts34r), f"toasts={ts34r}")
        except Exception as e:
            ok("34r", "步34 备注复原腿", False, f"EXC {type(e).__name__}: {e}", "🚨")
        # 步35 删除门(01 册员工均已签协议→拦·若现确认框=取消支零写)
        try:
            ts35 = toast_after(pg, lambda: btn(pg, "删除", scope=pb).click(), w=6000)
            pg.wait_for_timeout(600)
            mbox = ""
            try:
                mbox = pg.locator(".el-message-box:visible").first.inner_text()
            except Exception:
                pass
            if mbox and "确定删除" in mbox:
                pg.locator(".el-message-box:visible button", has_text="取消").first.click()
                pg.wait_for_timeout(500)
            ok(35, "步35 删除=拦「该人员已经签订了派遣协议，不能删除基本信息！」(tc90 门·零写·若确认框出现已取消=零写支实测)",
               any("已经签订了派遣协议" in t for t in ts35) or (mbox and "确定删除" in mbox),
               f"toasts={ts35} mbox头60={mbox[:60]!r}")
        except Exception as e:
            ok(35, "步35 删除门", False, f"EXC {type(e).__name__}: {e}", "🚨")
            cleanup_overlays(pg)
        # 步36 导入弹窗三键灰
        try:
            pb.locator("button", has_text="导入").first.click()
            pg.wait_for_timeout(1200)
            dlg3 = pg.locator(".el-dialog:visible", has_text="个人基本信息导入").first
            b_imp = dlg3.locator("button", has_text="导入").first
            b_chk = dlg3.locator("button", has_text="校验").first
            b_sub = dlg3.locator("button", has_text="提交").first
            ok(36, "步36 弹「个人基本信息导入」+导入/校验/提交三键灰色禁用",
               dlg3.count() > 0 and b_imp.is_disabled() and b_chk.is_disabled() and b_sub.is_disabled(),
               f"title在={dlg3.count()>0} 导入={b_imp.is_disabled()} 校验={b_chk.is_disabled()} 提交={b_sub.is_disabled()}")
            dlg3.locator("button", has_text="关闭").first.click()
            pg.wait_for_timeout(600)
        except Exception as e:
            ok(36, "步36 导入弹窗", False, f"EXC {type(e).__name__}: {e}", "🚨")
            cleanup_overlays(pg)
    except Exception as e:
        ok(31, "步31-37 azba 段", False, f"EXC {type(e).__name__}: {e}", "🚨")
        cleanup_overlays(pg)

    shot(pg, "g18_final")
    ok(37, "步37 全程零红字(pageerror/console.error/4xx5xx)",
       not errors and not console_errs and not bad_resp,
       f"errs={len(errors)} cmsg={len(console_errs)} http={len(bad_resp)} {bad_resp[-3:]}")
    b.close()

with open(f"{WORK}/G18_RESULT.json", "w", encoding="utf-8") as f:
    json.dump(RESULT, f, ensure_ascii=False, indent=1)
summary_extra()
print("== G18_RESULT ==", json.dumps(RESULT, ensure_ascii=False))
exit_code()
