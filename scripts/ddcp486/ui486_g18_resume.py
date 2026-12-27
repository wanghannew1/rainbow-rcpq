#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g18_resume.py — g18 run1 四根因修复重跑(run1 23/13·零🚨零红字):
①码表惰性载缺口=默认落点 azab 的 onTab 不触发(onMountedAll :815 只 loadAzab 不调 onTab
→unitCd 空→单位性质/经济类型下拉开而零项·diag 实拍+aa10 AAB019=6/AAB020=34 在册+
白名单在册三证=真缺陷候选⚠️)→步5 前先取证再切签变通 ②azaa 默认页 10 行不含 151
(run1 find_row=-1→nth(-1)点到末行→步14 查错单位=空)→先单位名称查询再点行 ③finp 撞
查询区同名 label→表单读一律 nth(1) ④ths/rows 跨隐藏副页签泄漏(27=8+7+12·59=52+7)
→副页签一律 .el-tab-pane:visible 作用域 ⑤azba 面无 <label> 元素(diag 实拍 labels=[])
→pick_plain 换 fi() 类锚。写腿两处全复原同 run1 方案。用法: [BASE] [RUN]"""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui486_gb import *   # noqa
from ui486_gb import _root

init_args("g18_resume")
from playwright.sync_api import sync_playwright

RESULT = {}
def fi(pg, scope, label):
    return scope.locator(".el-form-item:has(.el-form-item__label:text-is('" + label + "'))")
def finp(pg, scope, label, n=0):
    return fi(pg, scope, label).nth(n).locator("input").first
def fpick(pg, scope, label, tries=3):
    """点开 form-item 内 el-select → 循环等可见项 → 点第一项"""
    fi(pg, scope, label).nth(0).locator(".el-select").first.click()
    for _ in range(tries):
        pg.wait_for_timeout(900)
        n = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").count()
        if n:
            pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").first.click()
            pg.wait_for_timeout(300)
            return n
    pg.keyboard.press("Escape")
    return 0
def vis_pane(pg, pane):
    return pane.locator(".el-tab-pane:visible").first
def loop_rows(pg, loc, tries=(1800, 1800, 2500)):
    n = 0
    for w in tries:
        pg.wait_for_timeout(w)
        n = loc.count()
        if n:
            break
    return n

with sync_playwright() as pw:
    b, pg = launch(pw)
    wire(pg)
    goto(pg, "unitfile", 3800)
    pz = pg.locator("[id='pane-azab']")
    pg.wait_for_timeout(2500)

    # ═══ azab 步3r/5r(缺陷取证+变通)/6r/7r/10r ═══
    i = find_row(pg, "国际交流服务中心", scope=pz)
    ok(2, "步2 复用: 151 行在(国际交流 检索 run1 已验)", i >= 0, f"row_idx={i} rows={pz.locator('.el-table__row').count()}")
    mouse_park(pg)
    pz.locator(".el-table__row").nth(i).locator("td").nth(1).click()
    pg.wait_for_timeout(1200)
    aab004_v = finp(pg, pz, "单位名称", 1).input_value()
    aab00a_v = finp(pg, pz, "单位编号").input_value()
    ok(3, "步3r 点行 27 域表单回显(nth(1)=表单框·单位名称=151 名·编号原空)",
       "国际交流服务中心" in aab004_v and aab00a_v == "",
       f"aab004={aab004_v!r} aab00a={aab00a_v!r} form_items={pz.locator('.el-form-item').count()}")
    # 步5-前置: 缺陷取证——新会话默认落点直接开 单位性质 下拉=零项
    pz.locator(".el-form-item:has(.el-form-item__label:text-is('单位性质'))").nth(0).locator(".el-select").first.click()
    pg.wait_for_timeout(1200)
    n_def = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").count()
    pg.keyboard.press("Escape")
    pg.wait_for_timeout(400)
    ok("5p", "步5-前置【缺陷候选⚠️取证】默认落点 azab 码表下拉开而零项(单位性质·diag 同形二现): onMountedAll :815 只 loadAzab 不调 onTab('azab')→unitCd 惰性载不触发→UI 无法填必录·aa10 AAB019=6 行+白名单在册+切签即愈三证=缺陷非数据缺",
       n_def == 0, f"单位性质_可见项={n_def} (切签变通后应>0 见步5)")
    # 变通: 切出再切回→onTab('azab')→unitLoadCodes
    tab_click(pg, "单位维护")
    pg.wait_for_timeout(1500)
    tab_click(pg, "单位变更")
    pg.wait_for_timeout(2000)
    i2 = find_row(pg, "国际交流服务中心", scope=pz)
    mouse_park(pg)
    pz.locator(".el-table__row").nth(i2).locator("td").nth(1).click()
    pg.wait_for_timeout(1200)
    n_r = fpick(pg, pz, "所在地区划")
    n_p = fpick(pg, pz, "单位性质")
    n_e = fpick(pg, pz, "经济类型")
    ok(5, "步5 变通后(切签重入)三下拉全部出项并选中→编号151+地址=测试路1号→保存(写腿①·postrun 回滚+sync 双保险)",
       n_r > 0 and n_p > 0 and n_e > 0,
       f"区划项={n_r} 性质项={n_p} 经济项={n_e} (零项即=缺陷确认)")
    try:
        finp(pg, pz, "单位编号").fill("151")
        finp(pg, pz, "地址").fill("长春市南关区测试路1号")
        pg.wait_for_timeout(400)
        with pg.expect_response(lambda r: "ab01Store-save" in r.url, timeout=12000) as ri5:
            ts5 = toast_after(pg, lambda: btn(pg, "保存", scope=pz).click(), w=8000)
        try:
            r5 = json.dumps(ri5.value.json(), ensure_ascii=False)
        except Exception:
            r5 = "(json 解析失败)"
        ok("5s", "步5s 「变更已保存 (azabService.update→PRC_单位基本信息变更)」(五必录齐+请求真发)",
           any("变更已保存" in t for t in ts5), f"toasts={ts5} resp头200={r5[:200]!r}")
        RESULT["S5_resp"] = r5[:400]
    except Exception as e:
        ok("5s", "步5s 保存写腿", False, f"EXC {type(e).__name__}: {e}", "🚨")
        cleanup_overlays(pg)
    ts6 = toast_after(pg, lambda: (finp(pg, pz, "单位编号").fill("ab1"), btn(pg, "保存", scope=pz).click()), w=4000)
    ok(6, "步6 编号非数字 ab1→拦「输入不合法，请核查!」", any("输入不合法，请核查" in t for t in ts6), f"toasts={ts6}")
    finp(pg, pz, "单位编号").fill("151")
    pg.wait_for_timeout(300)
    ts7 = toast_after(pg, lambda: (finp(pg, pz, "单位编号").fill("21"), pg.wait_for_timeout(400), btn(pg, "保存", scope=pz).click()), w=8000)
    ok(7, "步7 编号改别家(21=长春博众 aab00a)→拦「【单位编号】不能重复！」", any("【单位编号】不能重复" in t for t in ts7), f"toasts={ts7}")
    finp(pg, pz, "单位编号").fill("151")
    pg.wait_for_timeout(300)
    addr_after = finp(pg, pz, "地址").input_value()
    btn(pg, "清屏", scope=pz).click()
    pg.wait_for_timeout(700)
    addr_c = finp(pg, pz, "地址").input_value()
    code_c = finp(pg, pz, "单位编号").input_value()
    rt10 = rows_txt(pg, scope=pz)
    ok(10, "步10 清屏→表单域清空(地址/编号)·网格不动(151 仍在)",
       addr_c == "" and code_c == "" and addr_after != "" and any("国际交流服务中心" in t for t in rt10),
       f"addr_after={addr_after!r} addr清={addr_c!r} 编号清={code_c!r} rows={len(rt10)}")

    # ═══ azaa 步12r/14r/16r ═══
    try:
        tab_click(pg, "单位维护")
        pa = pg.locator("[id='pane-azaa']")
        pg.wait_for_timeout(2200)
        finp(pg, pa, "单位名称", 0).fill("国际交流")
        pg.wait_for_timeout(300)
        toast_after(pg, lambda: btn(pg, "查询", scope=pa).click(), w=5000)
        pg.wait_for_timeout(1500)
        rt12 = rows_txt(pg, scope=pa)
        ok("12q", "步12 前置: azaa 单位名称查询→151 行入页(默认页 10 行不含·run1 点末行教训)",
           any("国际交流服务中心" in t for t in rt12), f"rows={len(rt12)}")
        j = find_row(pg, "国际交流服务中心", scope=pa)
        mouse_park(pg)
        pa.locator(".el-table__row").nth(j).locator("td").nth(1).click()
        pg.wait_for_timeout(1500)
        aab004_a = finp(pg, pa, "单位名称", 1).input_value()
        has_fq = pa.locator(".el-form-item__label", has_text="法人身份证号").count() > 0
        ok(12, "步12 点行 27 域回显+aab014 label=「法人身份证号」(azaa 版差异)",
           "国际交流服务中心" in aab004_a and has_fq, f"aab004={aab004_a!r} 法人身份证号={has_fq}")
        dis_save = pa.locator("button", has_text="保存").first
        ok(13, "步13 azaa「保存」灰色禁用(单435)", dis_save.is_disabled(), f"disabled={dis_save.is_disabled()}")
        btn(pg, "联系人", scope=pa).click()
        drows = loop_rows(pg, pg.locator(".el-dialog:visible", has_text="单位联系人").first.locator(".el-table__row"))
        dlg2 = pg.locator(".el-dialog:visible", has_text="单位联系人").first
        rt14 = dlg2.locator(".el-table__row").all_inner_texts() if drows else []
        ok(14, "步14 azaa「联系人」同弹窗+步9 新行在场(测试联系乙·循环读)",
           drows > 0 and any("测试联系乙" in t for t in rt14), f"rows={drows} 内容={rt14[:1]}")
        dlg2.locator(".el-dialog__headerbtn").first.click()
        pg.wait_for_timeout(700)
        dis_att = pa.locator("button", has_text="附件管理").first
        ok(15, "步15 azaa「附件管理」灰色禁用", dis_att.is_disabled(), f"disabled={dis_att.is_disabled()}")
        btn(pg, "新增单位信息", scope=pa).click()
        pg.wait_for_timeout(2000)
        new004 = finp(pg, pa, "单位名称", 1).input_value()
        new00a = finp(pg, pa, "单位编号", 1).input_value()
        ok(16, "步16 选行后新增=单位编号自动生成+名称预填「新增未保存单位信息」(保存禁用无法落库=指导书 ⚠·根结点拦=平铺面不可达 kanA D6)",
           new004 == "新增未保存单位信息" and new00a != "" and new00a != "151",
           f"aab004={new004!r} aab00a自动={new00a!r}")
        RESULT["S16_autogen"] = new00a
    except Exception as e:
        ok(12, "步12-16 azaa 段", False, f"EXC {type(e).__name__}: {e}", "🚨")
        cleanup_overlays(pg)

    # ═══ azad 步18r/19/22a/20r/21r/22b/23/24 ═══
    try:
        tab_click(pg, "单位查询")
        pd = pg.locator("[id='pane-azad']")
        pg.wait_for_timeout(2600)
        finp(pg, pd, "单位名称").fill("国际交流")
        pg.wait_for_timeout(300)
        toast_after(pg, lambda: btn(pg, "查询", scope=pd).click(), w=5000)
        pg.wait_for_timeout(1500)
        v18 = vis_pane(pg, pd)
        th18 = v18.locator(".el-table__header-wrapper th").evaluate_all("els => els.map(e => e.textContent.trim())")
        rt18 = rows_txt(pg, scope=pd)
        ok(18, "步18 单位名称=国际交流→结果列表 8 列(副页签可见域作用域)+151 行在场",
           len(th18) == 8 and any("国际交流服务中心" in t for t in rt18), f"th={len(th18)} rows={len(rt18)}")
        ts19 = toast_after(pg, lambda: pd.locator(".el-tabs__item", has_text="变更历史").first.click(), w=3000)
        ok(19, "步19 未选行切「变更历史」=拦「请先选择一条基本信息！」", any("请先选择一条基本信息" in t for t in ts19), f"toasts={ts19}")
        ts22a = toast_after(pg, lambda: btn(pg, "详细", scope=pd).click(), w=3000)
        ok("22a", "步22 未选行点详细=拦「请先选择单位基本信息！」", any("请先选择单位基本信息" in t for t in ts22a), f"toasts={ts22a}")
        k = find_row(pg, "国际交流服务中心", scope=pd)
        mouse_park(pg)
        pd.locator(".el-table__row").nth(k).locator("td").nth(1).click()
        pg.wait_for_timeout(1200)
        pd.locator(".el-tabs__item", has_text="变更历史").first.click()
        v20 = vis_pane(pg, pd)
        th20 = v20.locator(".el-table__header-wrapper th").evaluate_all("els => els.map(e => e.textContent.trim())")
        r20 = loop_rows(pg, v20.locator(".el-table__row"))
        ok(20, "步20 选行切「变更历史」=7 列(ab06 流水·步5 PRC 流水在场与否如实拍)",
           len(th20) == 7, f"th={th20} rows={r20}")
        RESULT["S20_ab06"] = {"th": th20, "rows": r20}
        pd.locator(".el-tabs__item", has_text="联系人列表").first.click()
        v21 = vis_pane(pg, pd)
        th21 = v21.locator(".el-table__header-wrapper th").evaluate_all("els => els.map(e => e.textContent.trim())")
        r21 = loop_rows(pg, v21.locator(".el-table__row"))
        rt21 = v21.locator(".el-table__row").all_inner_texts() if r21 else []
        ok(21, "步21 「联系人列表」12 列+测试联系乙行在场(步9 行跨面共见)",
           len(th21) == 12 and any("测试联系乙" in t for t in rt21), f"th={len(th21)} rows={r21} 内容={rt21[:1]}")
        btn(pg, "详细", scope=pd).click()
        pg.wait_for_timeout(1800)
        dtitle = re.sub(r"\s+", " ", pg.locator(".el-dialog:visible .el-dialog__title").first.inner_text()).strip()
        dtxt = pg.locator(".el-dialog:visible").first.inner_text()
        want = ["单位名称", "单位编号", "统一社会信用代码", "组织机构代码", "所在地区划", "单位性质", "经济类型",
                "经营方式", "产业类别", "行业代码", "邮政编码", "单位联系人", "联系电话", "地址",
                "工商登记执照号码", "工商执照起始日期", "法定代表人", "法定代表人身份证号", "隶属关系",
                "主营范围", "兼营范围", "主管部门", "注册资金(万元)", "是否有效", "父节点id"]
        hit = [w for w in want if w in dtxt]
        ok(22, "步22b 详细弹窗+25 域 label 全锚命中", "单位基本信息查询--详细" in dtitle and len(hit) == 25,
           f"title={dtitle!r} hit={len(hit)}/25 miss={[w for w in want if w not in dtxt]}")
        pg.locator(".el-dialog:visible .el-dialog__headerbtn").first.click()
        pg.wait_for_timeout(700)
        btn(pg, "重置", scope=pd).click()
        pg.wait_for_timeout(1200)
        q_after = finp(pg, pd, "单位名称").input_value()
        ok(23, "步23 重置→查询域清空", q_after == "", f"单位名称_after={q_after!r}")
        dis_e = pd.locator("button", has_text="信封打印").first
        dis_a = pd.locator("button", has_text="附件管理").first
        ok(24, "步24 azad 信封打印/附件管理均灰", dis_e.is_disabled() and dis_a.is_disabled(),
           f"信封={dis_e.is_disabled()} 附件={dis_a.is_disabled()}")
    except Exception as e:
        ok(18, "步18-24 azad 段", False, f"EXC {type(e).__name__}: {e}", "🚨")
        cleanup_overlays(pg)

    # ═══ azbc 步26r(52 列作用域复验) ═══
    try:
        tab_click(pg, "个人信息查询")
        pc = pg.locator("[id='pane-azbc']")
        pg.wait_for_timeout(2200)
        finp(pg, pc, "公民身份号码").fill("220102199611050155")
        pg.wait_for_timeout(300)
        toast_after(pg, lambda: btn(pg, "查询", scope=pc).click(), w=5000)
        pg.wait_for_timeout(1500)
        v26 = vis_pane(pg, pc)
        th26 = v26.locator(".el-table__header-wrapper th").evaluate_all("els => els.map(e => e.textContent.trim())")
        link = pc.locator(".el-table__row span", has_text="220102199611050155").first
        ok(26, "步26 52 列(可见副页签作用域复验·run1 59=跨签泄漏)+蓝链在场",
           len(th26) == 52 and link.count() > 0, f"th={len(th26)} 蓝链={link.count()>0}")
    except Exception as e:
        ok(26, "步26 azbc 复验", False, f"EXC {type(e).__name__}: {e}", "🚨")
        cleanup_overlays(pg)

    # ═══ azba 步31-36(fi 类锚全段重跑·run1 死于 pick_plain label 缺) ═══
    try:
        tab_click(pg, "员工档案变更")
        pb = pg.locator("[id='pane-azba']")
        pg.wait_for_timeout(2200)
        ntab31 = pb.locator(".el-tabs .el-tabs__item").count()
        empty_kv = pb.locator(".kv", has_text="先检索并载入员工行").count()
        ok(31, "步31 页签内仅「个人基本信息」(tab2/3 门关休眠)+空态提示", ntab31 == 1 and empty_kv > 0,
           f"sub_tabs={ntab31} 空态={empty_kv}")
        ts32a = toast_after(pg, lambda: pb.locator("button", has_text="查询").first.click(), w=3000)
        ok("32a", "步32 空检索拦「先输入姓名/身份证前缀」", any("先输入姓名/身份证前缀" in t for t in ts32a), f"toasts={ts32a}")
        qsel = fi(pg, pb, "检索").nth(0)
        qsel_txt = qsel.inner_text()
        n_opt = fpick(pg, pb, "检索")
        ok("32s", "步32 检索方式=姓名(fi 类锚·run1 pick_plain label 缺位课·默认 aac003 即姓名)",
           n_opt > 0 and "姓名" in qsel_txt, f"下拉项={n_opt} 默认态含姓名={'姓名' in qsel_txt}")
        pb.locator("input[placeholder*='前缀']").first.fill("测试员工甲")
        ts32 = toast_after(pg, lambda: pb.locator("button", has_text="查询").first.click(), w=6000)
        pg.wait_for_timeout(1500)
        sfz = finp(pg, pb, "公民身份号码").input_value()
        divs = {kk: (pb.locator(".el-divider", has_text=kk).count() > 0) for kk in ("基本信息", "学历信息", "职业资格信息", "用工信息", "经办信息")}
        ok(32, "步32 姓名 测试员工甲→「命中 7 行(每页 10), 已载入第一行可编辑」+五组表单段全在",
           any("命中 7 行" in t for t in ts32) and sfz.startswith("22010219961105") and all(divs.values()),
           f"toasts={ts32} 载入身份证={sfz!r} dividers={divs}")
        RESULT["azba_sfz"] = sfz
        nr0 = len(bad_resp)
        ts33a = toast_after(pg, lambda: btn(pg, "保存变更", scope=pb).click(), w=3000)
        ok(33, "步33 手机号空→拦「[手机号]校验未通过」(零请求)", any("[手机号]校验未通过" in t for t in ts33a) and len(bad_resp) == nr0, f"toasts={ts33a}")
        finp(pg, pb, "手机号").fill("13000000000")
        pg.wait_for_timeout(300)
        ts33b = toast_after(pg, lambda: btn(pg, "保存变更", scope=pb).click(), w=3000)
        ok("33b", "步33 复核: 下一必录拦「[现户籍所在地]校验未通过」(门序实证)",
           any("[现户籍所在地]校验未通过" in t for t in ts33b), f"toasts={ts33b}")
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
            ok(34, "步34 补齐八必录+备注=测试备注甲→「变更已保存(changeJbxx→AC01/TC90/TC90_LIST 留痕)」(写腿②·补齐域 postrun 回滚+sync 双保险·备注探针内复原)",
               any("变更已保存" in t for t in ts34) and aac001_used != "",
               f"toasts={ts34} aac001={aac001_used!r} resp头160={r34s[:160]!r}")
            RESULT["S34_aac001"] = aac001_used
        except Exception as e:
            ok(34, "步34 备注写腿", False, f"EXC {type(e).__name__}: {e}", "🚨")
            cleanup_overlays(pg)
        try:
            finp(pg, pb, "备注").fill("")
            pg.wait_for_timeout(300)
            ts34r = toast_after(pg, lambda: btn(pg, "保存变更", scope=pb).click(), w=8000)
            ok("34r", "步34 复原: 备注清回空→「变更已保存」", any("变更已保存" in t for t in ts34r), f"toasts={ts34r}")
        except Exception as e:
            ok("34r", "步34 复原腿", False, f"EXC {type(e).__name__}: {e}", "🚨")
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
            ok(35, "步35 删除=拦「该人员已经签订了派遣协议，不能删除基本信息！」(tc90 门·零写)",
               any("已经签订了派遣协议" in t for t in ts35) or (mbox and "确定删除" in mbox),
               f"toasts={ts35} mbox头60={mbox[:60]!r}")
        except Exception as e:
            ok(35, "步35 删除门", False, f"EXC {type(e).__name__}: {e}", "🚨")
            cleanup_overlays(pg)
        try:
            pb.locator("button", has_text="导入").first.click()
            pg.wait_for_timeout(1200)
            dlg3 = pg.locator(".el-dialog:visible", has_text="个人基本信息导入").first
            b_imp = dlg3.locator("button", has_text="导入").first
            b_chk = dlg3.locator("button", has_text="校验").first
            b_sub = dlg3.locator("button", has_text="提交").first
            ok(36, "步36 弹「个人基本信息导入」+导入/校验/提交三键灰",
               dlg3.count() > 0 and b_imp.is_disabled() and b_chk.is_disabled() and b_sub.is_disabled(),
               f"导入={b_imp.is_disabled()} 校验={b_chk.is_disabled()} 提交={b_sub.is_disabled()}")
            dlg3.locator("button", has_text="关闭").first.click()
            pg.wait_for_timeout(600)
        except Exception as e:
            ok(36, "步36 导入弹窗", False, f"EXC {type(e).__name__}: {e}", "🚨")
            cleanup_overlays(pg)
    except Exception as e:
        ok(31, "步31-36 azba 段", False, f"EXC {type(e).__name__}: {e}", "🚨")
        cleanup_overlays(pg)

    shot(pg, "g18_resume_final")
    ok(37, "步37 resume 段零红字(pageerror/console.error/4xx5xx)",
       not errors and not console_errs and not bad_resp,
       f"errs={len(errors)} cmsg={len(console_errs)} http={len(bad_resp)} {bad_resp[-3:]}")
    b.close()

with open(f"{WORK}/G18_RESUME_RESULT.json", "w", encoding="utf-8") as f:
    json.dump(RESULT, f, ensure_ascii=False, indent=1)
summary_extra()
print("== G18_RESUME_RESULT ==", json.dumps(RESULT, ensure_ascii=False))
exit_code()
