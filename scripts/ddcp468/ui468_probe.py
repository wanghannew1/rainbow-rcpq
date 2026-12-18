#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui468_probe.py — 单468 缺翻译修复波首批 UAT 探针(三承载面+仿旧兜底)。

验收面(468 令文 §3: 表格列/弹窗/表单三承载面各≥一件实拍·语义与旧系统同位一致):
  PG 表格列  special tc06 导入查询面(q06Load→REQ-tdcaw_cont-tc06Store-query)网格 atc061
             列(表头「异动原因」列位同位断言: 值域⊆ATC061 七标签·零裸码)——SPECIAL_CODEFMT
             注册表+网格 :formatter="fmtCol"(special.js :556 前置形)
  PD 弹窗    audit tdbd(审核类型=20 过滤·tb91 atb911='20' 行充足)单笔审核→DLGS['tdbd|20']
             el-descriptions「合同类别」经 dlgVal+CL.ATC90A 显示码表名(AUDLG 元组 118 波件
             +AAE100/ATC9T4 随批回归零破)
  PF 表单    audit tdae 组别查询域 aab00e el-select(AAB00E A组..F组 六选项·census 缺翻译行
             修复落地·audit.js el-input→el-select)
  PE 表格列  emplq bc 面(员工信息变更申请·V_TC90_TC90LIST 53,083 行)27 列预设 fmtCol
             批2 翻译: 深链 sub=bc 挂载→loadEmplqCodes 19 域 WB.codeFmt 全注册非空→
             查询(纯读 REQ·勿触 bt 面查询键=前置 PRC 写过程)→性别 aac004/合同状态
             atb90r/用工方式 atc909/合同类别 atc90a/合同签订类型 atc90f 五列值域⊆
             AA10 标签+零裸码(PG aa10 实拍 2026-12-19·atb904 全空列不取)
  PR 表格列  report yy 面(参保异议查询·REQ-tdcan_cont-tc9wStore-Q GET 纯读)atc9w1/2/8
             三列 fmtCol 批3 翻译: loadReportCodes 3 域注册→值域⊆AA10 标签∪表外原值
             (tc9w 数据域实拍: atc9w2 '2' 2171/空 498·atc9w8 '9' 424=旧 codelist miss
             同形忠实腿)+翻译发生正证两支: 首页样本含标签, 或首页全表外列(yy REQ 序头块
             1400 行全'2'·REQ 排序≠atc900·aaa001 3.0e9 起)→API 同端点粗(200/页)细
             (10/页)两段寻页+UI jumper 跳页 DOM 重读断标签(端到端·零硬编码页码)
  PQ 表格列  query 统计查询站(hb 公积金基数上下限 TC0A+hm 员工信息查询 V_TC90_DZH2)
             33 字段 QUERY_CODEFMT 批4 翻译: loadQueryCodes 33 域注册→hb aae114(审核
             标记⊆{未审核,审核通过,审核不通过})+atc0a1(是否补缴列头·值⊆DSTATUS 名
             {正常,等待…}+零 ATC0A1 本义标签{补缴,不补缴}=错配按锚正证腿 f9 裁①
             tdhb:113)+hm bbb002(发放银行⊆/codes BBB002 运行时拉取标签∪raw 码形·
             78% 命中=miss raw 同态裁③)+aac005(民族⊆56 标签∪raw 码形)+aaa901(撤
             注册正证: 非空值∩AAA901 工资项目标签=∅=年月串 raw 保持·数据域复核
             翻案 2026-12-19); 字段全选形=字段 popover 全选钮(默认列族不含目标列面)
             批4 补正腿(f9 508 裁②豁免判): PQ.14 hc|atc937 豁免 raw 保持(旧
             tdhc:102 裸 cell 无 codelist meta=raw 契约→QUERY_FMT_EXEMPT one-face
             豁免·值∈{1..5} 零 ATC937 标签污染)+PQ.15 tdhaa|atc937 照翻边界(旧
             tdhaa:85 有 meta=缺翻→已翻一致复归·标签命中=hc-only 不外溢)
  PU 表格列  unitfile 站批5 五簇翻译(UNITFILE_CODEFMT 9 字段 25 键·f9 六裁 2026-12-19):
             azad(单位查询 REQ-azad_cont-ab01Store-Query 纯读)网格 aab019 单位性质
             (改尺3 colShow :formatter 载体·853/853 hit=100% 硬腿)+det 弹窗 detVal
             (改尺2 载体·azad_dialog_detail:199 readonly div)+azaa(单位维护·433 五叶
             复活活面)网格 aab019 一致向收益腿+联系人弹窗表单 aab071/aab078 select 化
             (UCOPTS 实拍 options⊆五/二标签·label 形 v-zh)+azba(员工档案变更·搜索
             载入=旧同态·姜海艳 433 数据锚)表单四 select 使能+aac009 options⊆八标签
             (fcodes 同源形); ab07 全库 1 行 aab001=2 悬挂(ab01 无单位行)→PU.9f API
             同 REQ 直拍 aab071='1'/aab078='1' 真值腿; aab023 全空列不取如实注;
             休眠面 azba tab2/3 aac014=代码级 26th move 连带如实注(357 既判勿复活)
  PL 仿旧    rcpq_layout_mode=legacy 下 wb-legacy-table cell() 注册表兜底: audit|tdae aab00e
             列(审核标志选'3'支开默认'4'门→atb911=11/13·aab00e='A' 三行真数据在域·零夹具
             写入)+special|tc06 atc061 列翻译(WB.layoutState.mode='legacy' 形核验)
  PX 零噪声  零 pageerror/零非预期 4xx/零原生 dialog

跑法: python3 -u scripts/ddcp468/ui468_probe.py [BASE] [RUN标签]
  BASE 缺省 http://localhost:8080; .70 腿= http://172.16.0.70:18080
  8080 无登录门(app 直进·ui455e 先例形)·深链 ?tab=<page>&sub=<pane>(audit sub0 守卫 :1070)
  A3 课: EP tabs 隐藏 pane 留 DOM→一律 [id='pane-x'] 作用域。
  Chromium 族禁 ulimit(电池护栏恒行)。
"""
import json
import re
import sys
import urllib.request

from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "loc493"

A061 = {"变更单位", "享受生育津贴", "社保基数调整", "入职即离职",
        "调整公积金比例", "保险异动", "社保个人原因增减"}  # ATC061 七标签(PG aa10 实拍 2026-12-18)
A00E = re.compile(r"^[A-F]组$")           # AAB00E 值域(A=A组..F=F组)
A00E_OPT = re.compile(r"^[A-F] [A-F]组$")  # 下拉 label 形 k+' '+v → "A A组".."F F组"(loc run2 课: 字面 A? 只中 A 行)

PASS, FAIL = [], []


def ok(name, cond, detail=""):
    (PASS if cond else FAIL).append(f"{name} :: {detail}")
    print(("PASS " if cond else "FAIL ") + name + (" :: " + detail if detail else ""))


def pane(pg, pid):
    return pg.locator(f"[id='pane-{pid}']")  # A3 课: 隐藏 pane 留 DOM, 必 id 作用域


def click_tab(pg, label_re):
    ts = pg.locator(".el-tabs__item")
    for i in range(ts.count()):
        t = ts.nth(i)
        if re.search(label_re, t.inner_text() or ""):
            t.click()
            return True
    return False


def visible_dropdown_options(pg, n=12):
    opts = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
    return [re.sub(r"\s+", " ", opts.nth(i).inner_text().strip()) for i in range(min(opts.count(), n))]


def pick_option(pg, scope, label_re, label_txt):
    """开 scope 内首个 el-select→点中 label_re 选项(448/488 anchored 形+空白归一)"""
    scope.locator(".el-select").first.click()
    pg.wait_for_timeout(600)
    opts = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
    hit = False
    for i in range(opts.count()):
        if re.match(label_re, re.sub(r"\s+", " ", opts.nth(i).inner_text().strip())):
            opts.nth(i).click()
            hit = True
            break
    pg.wait_for_timeout(500)
    if not hit:
        pg.keyboard.press("Escape")
        pg.wait_for_timeout(300)
    return hit


def close_dialog(pg):
    d = pg.locator(".el-dialog:visible")
    if d.count():
        hb = d.first.locator(".el-dialog__headerbtn")
        if hb.count():
            hb.first.click()
        else:
            pg.keyboard.press("Escape")
        pg.wait_for_timeout(500)


def main():
    with sync_playwright() as p:
        b = p.chromium.launch()
        errors, bad4xx, boxes = [], [], []
        pg = b.new_page(viewport={"width": 1700, "height": 1200})
        pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
        pg.on("response", lambda r: bad4xx.append(f"{r.status} {r.url[:120]}") if r.status >= 400 else None)
        pg.on("dialog", lambda d: (boxes.append(d.message[:120]), d.dismiss()))

        # ══ PG 表格列: special tc06 查询面 atc061 ══
        pg.goto(BASE + "/?tab=special", wait_until="networkidle", timeout=45000)
        pg.wait_for_timeout(1500)
        ok("PG.1 special 页挂载+特殊情况页签在", click_tab(pg, r"特殊情况"))
        pg.wait_for_timeout(900)
        p06 = pane(pg, "tc06")
        q = p06.locator("button", has_text=re.compile("^查询$"))
        ok("PG.1b tc06 查询面查询键在", q.count() >= 1, f"n={q.count()}")
        q.first.click()
        pg.wait_for_timeout(2200)
        ths = p06.locator(".el-table__header th .cell")
        idx061 = -1
        for i in range(ths.count()):
            if "异动原因" in (ths.nth(i).inner_text() or ""):
                idx061 = i
                break
        ok("PG.2 表头「异动原因」列定位(atc061 同位)", idx061 >= 0, f"th_idx={idx061}")
        if idx061 >= 0:
            col = p06.locator(f".el-table__body tr td:nth-child({idx061 + 1}) .cell")
            vals = [col.nth(i).inner_text().strip() for i in range(col.count())]
            vals_nz = [v for v in vals if v]
            ok("PG.3 atc061 列有数据行", len(vals_nz) > 0, f"rows={len(vals_nz)} vals={vals_nz[:6]}")
            ok("PG.4 atc061 列值域⊆ATC061 七标签(码表名直显)",
               all(v in A061 for v in vals_nz),
               f"越界={[v for v in vals_nz if v not in A061][:4]}")
            ok("PG.5 atc061 列零裸码(01..07)残显",
               not any(re.fullmatch(r"0[1-7]", v) for v in vals_nz))

        # ══ PF 表单: audit tdae 组别 el-select ══
        pg.goto(BASE + "/?tab=audit&sub=tdae", wait_until="networkidle", timeout=45000)
        pg.wait_for_timeout(1500)
        pae = pane(pg, "tdae")
        qae = pae.locator("button", has_text=re.compile("^查询$"))
        if qae.count():
            qae.first.click()
            pg.wait_for_timeout(1800)
        item = pae.locator(".el-form-item").filter(
            has=pg.locator(".el-form-item__label", has_text=re.compile(r"^组别$")))
        ok("PF.1 tdae 组别表单域在", item.count() == 1, f"n={item.count()}")
        groups = []
        if item.count():
            item.first.locator(".el-select").first.click()
            pg.wait_for_timeout(600)
            groups = visible_dropdown_options(pg)
            pg.keyboard.press("Escape")
            pg.wait_for_timeout(300)
        ok("PF.2 组别下拉 AAB00E 六组实拍", sum(1 for o in groups if A00E_OPT.match(o)) >= 6,
           f"options={groups}")

        # ══ PD 弹窗: audit tdbd 单笔审核 descriptions atc90a ══
        pg.goto(BASE + "/?tab=audit&sub=tdbd", wait_until="networkidle", timeout=45000)
        pg.wait_for_timeout(1800)
        pdb = pane(pg, "tdbd")
        # 审核类型过滤=20(tb91 atb911='20' 5.6 万行·DLGS['tdbd|20'] 模板含 atc90a 元组)
        f911 = pdb.locator(".el-form-item").filter(
            has=pg.locator(".el-form-item__label", has_text=re.compile(r"^审核类型$")))
        if f911.count():
            ok("PD.0b 审核类型选 20", pick_option(pg, f911.first, r"^20 ", "20"))
            qdb = pdb.locator("button", has_text=re.compile("^查询$"))
            if qdb.count():
                qdb.first.click()
                pg.wait_for_timeout(2200)
        rows = pdb.locator(".el-table__body tr")
        ok("PD.1 tdbd 清单有行(过滤 20)", rows.count() > 0, f"rows={rows.count()}")
        opened, hit90a, raw90a, items_all = 0, 0, 0, 0
        for ri in range(min(rows.count(), 8)):
            btn = rows.nth(ri).locator("button", has_text=re.compile("单笔审核"))
            if not btn.count():
                continue
            btn.first.click()
            pg.wait_for_timeout(1600)
            dlg = pg.locator(".el-dialog:visible")
            if not dlg.count():
                continue
            # EP el-descriptions DOM=th.el-descriptions__label+td.el-descriptions__content
            # (无 __item 元素·loc493 run1 课)——文本面整框 inner_text 断言, 计数用 __label
            labels = dlg.first.locator(".el-descriptions__label")
            items_all = max(items_all, labels.count())
            full = re.sub(r"\s+", " ", dlg.first.inner_text())
            if re.search(r"合同类别\s*(固定期限|无固定期限|以完成一定工作任务为期限)", full):
                hit90a += 1
            if re.search(r"合同类别\s*0*[123]\s", full):
                raw90a += 1
            opened += 1
            close_dialog(pg)
            if hit90a:
                break
        ok("PD.2 弹窗开+descriptions 渲染", opened > 0 and items_all > 0,
           f"opened={opened} items={items_all}")
        ok("PD.3 弹窗「合同类别」码表名实拍(dlgVal+CL.ATC90A)", hit90a > 0,
           f"命中 {hit90a} 项(扫 {opened} 弹窗)")
        ok("PD.4 弹窗合同类别零裸码残显", raw90a == 0)

        # ══ PL 仿旧兜底: legacy 模式 wb-legacy-table cell() 注册表 ══
        pg.evaluate("localStorage.setItem('rcpq_layout_mode','legacy')")
        pg.goto(BASE + "/?tab=audit&sub=tdae", wait_until="networkidle", timeout=45000)
        pg.wait_for_timeout(1500)
        mode = pg.evaluate("WB.layoutState.mode")
        ok("PL.0 layoutState.mode=legacy 形核验", mode == "legacy", f"mode={mode}")
        pae = pane(pg, "tdae")
        # 默认过滤 atb912='4' 域内零行(79 行 912='4' 全在 atb911 20/21/23/26 族); 审核标志选
        # '3'支开默认门→atb911=11/13·atb912='3'·bae_void=0·aab00e='A' 三行真数据在域(零夹具)
        f912 = pae.locator(".el-form-item").filter(
            has=pg.locator(".el-form-item__label", has_text=re.compile(r"^审核标志$")))
        ok("PL.1a tdae 审核标志选 3", f912.count() == 1 and pick_option(pg, f912.first, r"^3 ", "3"))
        qae = pae.locator("button", has_text=re.compile("^查询$"))
        if qae.count():
            qae.first.click()
            pg.wait_for_timeout(2200)
        cells = pae.locator(".el-table__body td .cell")
        ctexts = [cells.nth(i).inner_text().strip() for i in range(min(cells.count(), 600))]
        lg_ab = [t for t in ctexts if A00E.match(t)]
        ok("PL.1 仿旧 audit|tdae aab00e 列 cell() 注册表翻译(「A组」形)", len(lg_ab) > 0,
           f"A组 格 {len(lg_ab)}: {lg_ab[:4]}")
        pg.goto(BASE + "/?tab=special", wait_until="networkidle", timeout=45000)
        pg.wait_for_timeout(1500)
        click_tab(pg, r"特殊情况")
        pg.wait_for_timeout(900)
        p06 = pane(pg, "tc06")
        q = p06.locator("button", has_text=re.compile("^查询$"))
        q.first.click()
        pg.wait_for_timeout(2200)
        cells = p06.locator(".el-table__body td .cell")
        ctexts = [cells.nth(i).inner_text().strip() for i in range(min(cells.count(), 900))]
        lg_061 = [t for t in ctexts if t in A061]
        ok("PL.2 仿旧 special|tc06 atc061 列 cell() 翻译", len(lg_061) > 0,
           f"标签格 {len(lg_061)}: {lg_061[:4]}")
        pg.evaluate("localStorage.setItem('rcpq_layout_mode','new')")

        # ══ PE 表格列: emplq bc 面 fmtCol 批2 翻译(单468 批2·EMPLQ_CODEFMT 19 类) ══
        # bc=员工信息变更申请(V_TC90_TC90LIST 待审合同镜像·REQ 纯读·27 列预设=409 B1 冻结
        # 旧列序=fresh profile 无 savedShow 即默认 show·defCols t.cols 全量返回 :194)·深链
        # sub=bc 挂载 auto 首载(:700)。勿触 bt 面「查询」键(:175 前置 PRC_工资花名册前台
        # 写过程=非纯读)·bl 面「查询」有 atb930 必选门(非纯读形态)均不点。
        pg.goto(BASE + "/?tab=emplq&sub=bc", wait_until="networkidle", timeout=45000)
        pg.wait_for_timeout(1200)
        EQ19 = ("['aaa401','aaa402','aaa403','aaa404','aaa405','aaa406','aaa407','aac004',"
                "'atb904','atb90r','atc909','atc90a','atc90f','atc90g','atc90h','atc90k',"
                "'atc97a','atc937','aab00e']")
        try:  # 挂载竞态守窗: 19 族 /codes 顺序拉取完才有全部注册(race 行先渲染后注册=再查询翻向)
            pg.wait_for_function(
                "() => " + EQ19 + ".every(k => WB.codeFmt[k] && Object.keys(WB.codeFmt[k]).length > 0)",
                timeout=12000)
            reg19 = True
        except Exception:
            reg19 = False
        ok("PE.1 loadEmplqCodes 19 域 WB.codeFmt 全注册非空", reg19)
        pbc = pane(pg, "bc")
        qbc = pbc.locator("button", has_text=re.compile("^查询$"))
        ok("PE.2 bc 查询键在(REQ 纯读)", qbc.count() >= 1, f"n={qbc.count()}")
        if qbc.count():
            qbc.first.click()
            pg.wait_for_timeout(2500)
        rows_bc = pbc.locator(".el-table__body tr")
        ok("PE.3 bc 网格有行", rows_bc.count() > 0, f"rows={rows_bc.count()}")
        ths_b = pbc.locator(".el-table__header th .cell")
        # emplq 表头 cell=zh\n字段码 双行形(loc-b2-r1 课: inner_text 含码行·取首行归一)
        hdrs = [(ths_b.nth(i).inner_text() or "").strip().split("\n")[0].strip()
                for i in range(ths_b.count())]
        EQ_SETS = {
            "性别": {"男", "女"},
            "合同状态": {"暂存", "提交审核", "审核通过（生效）", "审核不通过（打回）", "审核通过（终止）"},
            "用工方式": {"临时性岗位", "辅助性岗位", "替代性岗位"},
            "合同类别": {"固定期限", "无固定期限", "以完成一定工作任务为期限"},
            "合同签订类型": {"新订", "续订", "补订"},
        }  # PG aa10 实拍 2026-12-19(AAC004/ATB90R/ATC909/ATC90A/ATC90F·atb904 视图全空列不取)
        for hname, hset in EQ_SETS.items():
            if hdrs.count(hname) != 1:
                ok(f"PE.4「{hname}」列头唯一同位", False, f"n={hdrs.count(hname)} hdrs={hdrs[:16]}")
                continue
            idx = hdrs.index(hname)
            col = pbc.locator(f".el-table__body tr td:nth-child({idx + 1}) .cell")
            vals = [(col.nth(i).inner_text() or "").strip() for i in range(col.count())]
            vals_nz = [v for v in vals if v]
            ok(f"PE.4「{hname}」列有数据行", len(vals_nz) > 0, f"vals={vals_nz[:5]}")
            ok(f"PE.5「{hname}」列值域⊆AA10 标签+零裸码残显", all(v in hset for v in vals_nz),
               f"越界={[v for v in vals_nz if v not in hset][:4]}")

        # ══ PR report 站 fmtCol 批3 翻译(单468 批3·REPORT_CODEFMT 3 类) ══
        # yy=参保异议查询(REQ-tdcan_cont-tc9wStore-Q GET 纯读·wb-dsf-tip note 只读双证)
        # +挂载 auto loadReportCodes(onMountedAll 首行)。gen/emp/gzb 键=PRC 写全程不触。
        # 数据域 2026-12-19 实拍: tc9w 35145 行 atc9w1∈{1,3}('2'零行)/atc9w2∈{0,1,'2'(2171
        # 表外),''(498)}/atc9w8∈{1,4,'9'(424 表外),''}——表外值=旧 codelist miss 同形·fmtCell
        # 未命中原值直显=忠实腿(「未命中=原值直显」运行态实证)·断言形=值域⊆(标签∪表外原值)
        # +含≥1 标签(翻译发生正证·两支形见 PR_SETS 后注)+零可译裸码。yy REQ 序头块全'2'
        # (粗扫 pageSize=200 1..7 页=1400 行实拍 2026-12-19·REQ 排序≠atc900 升序·aaa001
        # 3.0e9 起)=首页样本无 atc9w2 在册码为数据序事实非缺陷。
        pg.goto(BASE + "/?tab=report", wait_until="networkidle", timeout=45000)
        pg.wait_for_timeout(1200)
        RC3 = "['atc9w1','atc9w2','atc9w8']"
        try:  # 挂载竞态守窗(批2 PE.1 同形): 3 族 /codes 顺序拉取完才注册
            pg.wait_for_function(
                "() => " + RC3 + ".every(k => WB.codeFmt[k] && Object.keys(WB.codeFmt[k]).length > 0)",
                timeout=12000)
            reg3 = True
        except Exception:
            reg3 = False
        ok("PR.1 loadReportCodes 3 域 WB.codeFmt 全注册非空", reg3)
        click_tab(pg, r"参保异议查询")
        pg.wait_for_timeout(600)
        pyy = pane(pg, "yy")
        qyy = pyy.locator("button", has_text=re.compile("^查询$"))
        ok("PR.2 yy 查询键在(REQ 纯读)", qyy.count() >= 1, f"n={qyy.count()}")
        if qyy.count():
            qyy.first.click()
            pg.wait_for_timeout(2500)
        rows_yy = pyy.locator(".el-table__body tr")
        ok("PR.3 yy 网格有行", rows_yy.count() > 0, f"rows={rows_yy.count()}")
        ths_y = pyy.locator(".el-table__header th .cell")
        # yy 列头=zh\n字段码 双行形(批2 表头双行形课恒行·首行归一)
        hdrs_y = [(ths_y.nth(i).inner_text() or "").strip().split("\n")[0].strip()
                  for i in range(ths_y.count())]
        # 4 元组=(标签集, 表外原值白集, 在册码集, 行字段名)·标签=PG aa10 2026-12-19·
        # zh=field-zh.js :1557-1559·表外=tc9w 数据域实拍 2026-12-19。
        PR_SETS = {
            "异动类型": ({"新参保", "续保", "停保"}, set(), {"1", "2", "3"}, "atc9w1"),   # 域全在册(码 2 零行不现)
            "业务状态": ({"未申报", "已申报"}, {"2", ""}, {"0", "1"}, "atc9w2"),          # 表外 '2'(2171)+空(498)=miss 保原形如实注
            "审核状态": ({"暂存", "提交审核", "审核通过（生效）", "结果提交前台"}, {"9", ""}, {"1", "2", "3", "4"}, "atc9w8"),  # 表外 '9'(424)
        }
        PRVals = {}
        for hname, (hset, rawok, _codes, _fld) in PR_SETS.items():
            if hdrs_y.count(hname) != 1:
                ok(f"PR.4「{hname}」列头唯一同位", False, f"n={hdrs_y.count(hname)} hdrs={hdrs_y[:10]}")
                continue
            idx = hdrs_y.index(hname)
            col = pyy.locator(f".el-table__body tr td:nth-child({idx + 1}) .cell")
            vals = [(col.nth(i).inner_text() or "").strip() for i in range(col.count())]
            vals_nz = [v for v in vals if v]
            PRVals[hname] = vals_nz
            ok(f"PR.4「{hname}」列有数据行", len(vals_nz) > 0, f"vals={vals_nz[:5]}")
            over = [v for v in vals_nz if v not in hset and v not in rawok]
            ok(f"PR.5「{hname}」列值域⊆标签∪表外原值+零可译裸码", not over,
               f"越界={over[:4]} vals={vals_nz[:6]}")
        # PR.6 翻译发生正证两支: ①首页样本列含≥1 标签(异动类型/审核状态挂载即命中)
        # ②首页全表外列(yy atc9w2=数据序事实非缺陷·块首注)→API 同端点两段寻页(粗
        # pageSize=200→细 10/页·粗页内 span 细页全扫·同端点同序零硬编码页码对同步漂移
        # 稳健)→UI jumper 跳页→DOM 同列重读断≥1 标签(端到端翻译发生正证)。
        for hname, (hset, rawok, codes, fld) in PR_SETS.items():
            vals_nz = PRVals.get(hname)
            if vals_nz is None:
                continue  # PR.4 列头 FAIL 已记
            hit = [v for v in vals_nz if v in hset]
            if hit:
                ok(f"PR.6「{hname}」列含≥1 码表标签(翻译发生·首页样本)", True, f"命中={hit[:3]}")
                continue
            ok6, note = False, ""
            try:
                coarse = per = None
                for cp in range(1, 61):  # 粗扫 60×200=12000 行(头块 1400 行约 10 倍余量)
                    u = (BASE + "/interaction/REQ-tdcan_cont-tc9wStore-Q"
                         + "?store=tc9wStore_grid&page=%d&pageSize=200" % cp)
                    with urllib.request.urlopen(u, timeout=20) as resp:
                        rows = json.loads(resp.read().decode("utf-8")).get("rows") or []
                    if not rows:
                        break
                    if per is None:
                        per = len(rows)  # 服务端实准每页行数(500 请求被夹 200=实拍 2026-12-19)
                    if any((r.get(fld) or "") in codes for r in rows):
                        coarse = cp
                        break
                fine = None
                if coarse is not None and per and per >= 10:
                    span = per // 10
                    for fp in range((coarse - 1) * span + 1, coarse * span + 1):
                        u = (BASE + "/interaction/REQ-tdcan_cont-tc9wStore-Q"
                             + "?store=tc9wStore_grid&page=%d&pageSize=10" % fp)
                        with urllib.request.urlopen(u, timeout=20) as resp:
                            rows = json.loads(resp.read().decode("utf-8")).get("rows") or []
                        if any((r.get(fld) or "") in codes for r in rows):
                            fine = fp
                            break
                if fine is not None:
                    jmp = pyy.locator(".el-pagination__jump input")
                    if jmp.count() >= 1:
                        jmp.first.fill(str(fine))
                        jmp.first.press("Enter")
                        pg.wait_for_timeout(2500)
                        idx2 = hdrs_y.index(hname)
                        col2 = pyy.locator(f".el-table__body tr td:nth-child({idx2 + 1}) .cell")
                        v2 = [(col2.nth(i).inner_text() or "").strip() for i in range(col2.count())]
                        v2nz = [v for v in v2 if v]
                        hit2 = [v for v in v2nz if v in hset]
                        ok6 = bool(hit2)
                        note = f"寻页粗={coarse} 细={fine} 跳页后 命中={hit2[:3]} vals={v2nz[:6]}"
                    else:
                        note = "yy 面无 jumper 输入框"
                else:
                    note = f"粗扫无在册码页(coarse={coarse})"
            except Exception as e:
                note = f"寻页腿异常 {e!r}"[:90]
            ok(f"PR.6「{hname}」列含≥1 码表标签(翻译发生)", ok6, note)

        # ══ PQ 表格列: query 站 hb+hm 两面(单468 批4·QUERY_CODEFMT 33 字段) ══
        # hb=公积金基数上下限(TC0A·REQ-1c36fc32… 纯读)+hm=员工信息查询(V_TC90_DZH2·
        # REQ-tdhm_cont-Q 纯读)。字段全选形: 默认列族(前 12)不含目标列→字段 popover
        # 全选钮(纯客户端·零服务端写)。数据域 2026-12-19 实拍: tc0a.aae114={0:834,1:8}
        # ⊆AAE114 全在册·tc0a.atc0a1={1:832,0:10}∈DSTATUS 键域(错配按锚 f9 批4 裁①·
        # 旧 tdhb_cont.jsp:113 codelist=lemis_codelist_dstatus 亲读)·v_tc90_dzh2.bbb002
        # 78% 命中(miss=raw 同态裁③)/aac005 94.6%·aaa901=年月串恒 miss 撤注册(翻译=
        # 虚翻 506 裁② 同律·本腿=撤注册 raw 保持正证)。
        FLD33 = ["aae114", "atc0a1", "atb96z", "atb982", "atc937", "dstatus", "atb991",
                 "atb992", "atb993", "atb99z", "aac009", "aac012", "atb911", "atb912",
                 "atc90l", "aac004", "aac005", "aac008", "aac011", "aae00p", "atb90r",
                 "atc90f", "atc90p", "atc90pa", "atc90pb", "atc90w", "bbb002",
                 "atb90ac", "atb90y", "atb93t", "atc101", "atc104", "atc105"]
        pg.goto(BASE + "/?tab=query", wait_until="networkidle", timeout=45000)
        pg.wait_for_timeout(1200)
        try:  # 挂载竞态守窗(批2 PE.1/批3 PR.1 同形): 32 族 /codes 顺序拉取完才注册
            pg.wait_for_function(
                "() => " + json.dumps(FLD33) + ".every(k => WB.codeFmt[k] && Object.keys(WB.codeFmt[k]).length > 0)",
                timeout=15000)
            reg33 = True
        except Exception:
            reg33 = False
        ok("PQ.1 loadQueryCodes 33 域 WB.codeFmt 全注册非空", reg33)

        def open_all_cols(pg, panex):
            """字段 popover→全选(纯客户端改列显·零服务端写)
            b4-loc-r1 课: 全选钮必 :visible 作用域——各隐藏 pane 的 popover 残留 DOM,
            裸 .first 打中 DOM 序首位隐藏钮(Timeout not visible 30s crash)"""
            fbtn = panex.locator("button", has_text=re.compile("^字段"))
            if not fbtn.count():
                return False
            fbtn.first.click()
            pg.wait_for_timeout(700)
            allb = pg.locator(".el-popover:visible button", has_text=re.compile("^全选$"))
            if not allb.count():
                return False
            allb.first.click()
            pg.wait_for_timeout(900)
            pg.keyboard.press("Escape")
            pg.wait_for_timeout(500)
            return True

        def col_vals(pg, panex, hname):
            """表头双行形首行归一定位列→取该列全部 cell 文本(批2 表头课恒形)"""
            ths = panex.locator(".el-table__header th .cell")
            hdrs = [(ths.nth(i).inner_text() or "").strip().split("\n")[0].strip()
                    for i in range(ths.count())]
            if hdrs.count(hname) != 1:
                return None, hdrs
            idx = hdrs.index(hname)
            col = panex.locator(f".el-table__body tr td:nth-child({idx + 1}) .cell")
            vals = [(col.nth(i).inner_text() or "").strip() for i in range(col.count())]
            return vals, hdrs

        # ── hb 公积金基数上下限 ──
        ok("PQ.2 hb 页签挂载+查询键在(REQ 纯读)", click_tab(pg, r"公积金基数上下限"))
        pg.wait_for_timeout(600)
        phb = pane(pg, "hb")
        qhb = phb.locator("button", has_text=re.compile("^查询$"))
        ok("PQ.2b hb 查询键在", qhb.count() >= 1, f"n={qhb.count()}")
        if qhb.count():
            qhb.first.click()
            pg.wait_for_timeout(2500)
        ok("PQ.3 hb 网格有行", phb.locator(".el-table__body tr").count() > 0,
           f"rows={phb.locator('.el-table__body tr').count()}")
        ok("PQ.3b hb 字段全选展开", open_all_cols(pg, phb))
        # aae114=审核标记: 数据域 {0:834,1:8} 全在册→全标签零 raw
        v114, hbh = col_vals(pg, phb, "审核标记")
        if v114 is None:
            ok("PQ.4「审核标记」列头唯一同位+有数据行", False, f"hdrs={hbh[:16]}")
        else:
            nz = [v for v in v114 if v]
            ok("PQ.4「审核标记」列头唯一同位+有数据行", len(nz) > 0, f"vals={nz[:5]}")
            ok("PQ.5「审核标记」值域⊆AAE114 标签+含≥1 标签(零 raw)",
               all(v in {"未审核", "审核通过", "审核不通过"} for v in nz) and len(nz) > 0,
               f"越界={[v for v in nz if v not in {'未审核', '审核通过', '审核不通过'}][:4]} vals={nz[:6]}")
        # atc0a1=「是否补缴」列头(本义 zh·字段元数据不动=与旧同位)·值=DSTATUS 名
        va1, _ = col_vals(pg, phb, "是否补缴")
        if va1 is None:
            ok("PQ.6「是否补缴」列头唯一同位+值⊆DSTATUS 名", False, f"hdrs={hbh[:16]}")
        else:
            nz1 = [v for v in va1 if v]
            DS = {"等待", "删除", "正常", "作废"}
            ok("PQ.6「是否补缴」列头唯一同位+值域⊆DSTATUS 标签∪表外",
               all(v in DS for v in nz1) and len(nz1) > 0,
               f"越界={[v for v in nz1 if v not in DS][:4]} vals={nz1[:6]}")
            # 错配按锚正证腿(f9 批4 裁①必配): 显示 DSTATUS 名(正常/等待)≠ATC0A1 本义名(补缴/不补缴)
            hit1 = [v for v in nz1 if v in {"正常", "等待"}]
            bad1 = [v for v in nz1 if v in {"补缴", "不补缴"}]
            ok("PQ.7 atc0a1 错配按锚正证(显示 正常/等待 ∪非补缴族)", len(hit1) >= 1 and not bad1,
               f"DSTATUS 名命中={hit1[:3]} 补缴族污染={bad1[:3]}")
        # ── hm 员工信息查询 ──
        ok("PQ.8 hm 页签挂载+查询键在(REQ 纯读)", click_tab(pg, r"员工信息查询"))
        pg.wait_for_timeout(600)
        phm = pane(pg, "hm")
        qhm = phm.locator("button", has_text=re.compile("^查询$"))
        ok("PQ.8b hm 查询键在", qhm.count() >= 1, f"n={qhm.count()}")
        if qhm.count():
            qhm.first.click()
            pg.wait_for_timeout(3500)
        ok("PQ.9 hm 网格有行", phm.locator(".el-table__body tr").count() > 0,
           f"rows={phm.locator('.el-table__body tr').count()}")
        ok("PQ.9b hm 字段全选展开", open_all_cols(pg, phm))
        # bbb002=发放银行: 714 标签运行时拉取(同端点 /wb/codes·701 行中 78% 命中)
        bset = set()
        try:
            with urllib.request.urlopen(BASE + "/wb/codes?category=BBB002", timeout=20) as resp:
                for r in json.loads(resp.read().decode("utf-8")):
                    bset.add(str(r.get("aaa103") or ""))
        except Exception:
            pass
        vb2, hmh = col_vals(pg, phm, "发放银行")
        codeform = re.compile(r"^[A-Za-z0-9\-]+$")
        if vb2 is None:
            ok("PQ.10「发放银行」列头唯一同位+有数据行", False, f"hdrs={hmh[:16]}")
        else:
            nz2 = [v for v in vb2 if v]
            ok("PQ.10「发放银行」列头唯一同位+有数据行", len(nz2) > 0, f"vals={nz2[:5]}")
            lab2 = [v for v in nz2 if v in bset]
            raw2 = [v for v in nz2 if v not in bset and not codeform.match(v)]
            ok("PQ.11「发放银行」值域⊆BBB002 标签∪raw 码形(78% 命中 miss raw 同态)",
               not raw2 and len(lab2) >= 1,
               f"标签命中={lab2[:2]} 非码形越界={raw2[:3]} vals={nz2[:6]}")
        # aac005=民族: 56 标签·94.6% 命中(miss=raw 码形)
        vas = None
        try:
            with urllib.request.urlopen(BASE + "/wb/codes?category=AAC005", timeout=20) as resp:
                sset = {str(r.get("aaa103") or "") for r in json.loads(resp.read().decode("utf-8"))}
            vas, _ = col_vals(pg, phm, "民族")
        except Exception:
            sset = set()
        if vas is None or not sset:
            ok("PQ.12「民族」值域⊆AAC005 标签∪raw 码形", False, "列头/标签拉取失")
        else:
            nzs = [v for v in vas if v]
            labs = [v for v in nzs if v in sset]
            raws = [v for v in nzs if v not in sset and not codeform.match(v)]
            ok("PQ.12「民族」值域⊆AAC005 标签∪raw 码形(94.6% 命中)",
               not raws and len(labs) >= 1,
               f"标签命中={labs[:2]} 非码形越界={raws[:3]} vals={nzs[:6]}")
        # aaa901=撤注册正证腿(数据域复核翻案): 非空值∩AAA901 工资项目标签=∅=年月串 raw 保持
        a901, _ = col_vals(pg, phm, "工伤参保年月（前台）")
        try:
            with urllib.request.urlopen(BASE + "/wb/codes?category=AAA901", timeout=20) as resp:
                pset = {str(r.get("aaa103") or "") for r in json.loads(resp.read().decode("utf-8"))}
        except Exception:
            pset = set()
        if a901 is None:
            ok("PQ.13 aaa901 撤注册正证(非空值∩工资项目标签=∅)", False, "「工伤参保年月（前台）」列头失")
        else:
            nzp = [v for v in a901 if v]
            cont = [v for v in nzp if v in pset]
            ok("PQ.13 aaa901 撤注册正证(非空值∩AAA901 标签=∅·年月串 raw 保持)",
               len(nzp) >= 1 and not cont,
               f"非空={nzp[:3]} 项目名污染={cont[:3]}(AAA901 白名单撤下=不虚翻 506 裁② 同律)")
        # ── hc|atc937 豁免正证 + tdhaa|atc937 照翻边界(f9 508 裁②豁免判补正腿) ──
        # 法理: 旧 tdhc_cont.jsp:102 裸 cell 无 codelist meta=旧运行态 raw 契约→hc 面
        # QUERY_FMT_EXEMPT 豁免=raw 直显(:class-name=t.key 载体); tdhaa_cont.jsp:85 有
        # meta=旧已翻→照翻(边界=hc-only 抑制)。ATC937 标签={第一次..第五次}·tc93 域
        # {1:969826,2:160019,3:52183,4:33320,5:21951} 零空·v_tb96 当月 202612 486 行全在。
        a937set = set()
        try:
            with urllib.request.urlopen(BASE + "/wb/codes?category=ATC937", timeout=20) as resp:
                a937set = {str(r.get("aaa103") or "") for r in json.loads(resp.read().decode("utf-8"))}
        except Exception:
            pass
        # PQ.14 hc 面: 豁免=raw 码 {1..5} 直显·标签零污染(正证=豁免生效)
        ok("PQ.14 hc 页签挂载(工资查询·REQ 纯读)", click_tab(pg, r"工资查询"))
        pg.wait_for_timeout(600)
        phc = pane(pg, "hc")
        qhc = phc.locator("button", has_text=re.compile("^查询$"))
        if qhc.count():
            qhc.first.click()
            pg.wait_for_timeout(2500)
        vh9, hch = col_vals(pg, phc, "工资发放次数")
        if vh9 is None:
            ok("PQ.14b hc|atc937 豁免 raw 保持(列头同位+值∈{1..5})", False, f"hdrs={hch[:16]}")
        else:
            nzh = [v for v in vh9 if v]
            labh = [v for v in nzh if v in a937set]
            ok("PQ.14b hc|atc937 豁免 raw 保持(值∈{1..5} 零标签污染)",
               len(nzh) >= 1 and all(v in {"1", "2", "3", "4", "5"} for v in nzh) and not labh,
               f"非空={nzh[:6]} 越界={[v for v in nzh if v not in {'1','2','3','4','5'}][:3]} "
               f"标签污染={labh[:3]}(tdhc:102 裸 cell 契约=复刻锚铁律 f9 508 裁②)")
        # PQ.15 tdhaa 面: 旧有 codelist meta(缺翻→已翻=一致复归)→照翻=标签命中(边界锁)
        ok("PQ.15 tdhaa 页签挂载(工资发放查询·REQ 纯读·@curYm 预置)", click_tab(pg, r"工资发放查询"))
        pg.wait_for_timeout(600)
        ptda = pane(pg, "tdhaa")
        qtda = ptda.locator("button", has_text=re.compile("^查询$"))
        if qtda.count():
            qtda.first.click()
            pg.wait_for_timeout(2500)
        vta, tdah = col_vals(pg, ptda, "工资发放次数")
        if vta is None:
            ok("PQ.15b tdhaa|atc937 照翻边界(列头同位)", False, f"hdrs={tdah[:16]}")
        else:
            nzt = [v for v in vta if v]
            labt = [v for v in nzt if v in a937set]
            ok("PQ.15b tdhaa|atc937 照翻边界(hc-only 豁免不外溢·标签命中)",
               len(nzt) >= 1 and len(labt) >= 1,
               f"非空={nzt[:6]} 标签命中={labt[:3]}(tdhaa:85 有 meta=旧已翻·一致复归)")

        # ══ PU: unitfile 站批5 五簇翻译(25 键·申报件 work/ddcp468/申报件_单468批5_
        #    unitfile站范围.md·f9 六裁①-⑥批准 2026-12-19) ══
        # 休眠面(azba tab2/3 网格 aac014 azbaFmt+弹窗 aac014 select 化连带 26th move)=
        # tabsOn=false 代码级如实注(357 既判勿复活)无 UI 腿。ab07 全库 1 行且 aab001=2
        # 悬挂(ab01 无该单位行·双端 psql 实拍同=同步态)→联系人行值 UI 腿不可达→API 同
        # REQ 直拍+UI select options 实拍双证(如实注)。
        pg.goto(BASE + "/?tab=unitfile&sub=azad", wait_until="networkidle", timeout=45000)
        pg.wait_for_timeout(1200)
        UF9 = ("['aab019','aab020','aab048','aab054','aab021','aab022','aab023',"
               "'aab071','aab078']")
        try:  # 挂载竞态守窗(PE.1 同形): 9 族 /codes 顺序拉取完才有全部注册
            pg.wait_for_function(
                "() => " + UF9 + ".every(k => WB.codeFmt[k] && Object.keys(WB.codeFmt[k]).length > 0)",
                timeout=12000)
            reg9 = True
        except Exception:
            reg9 = False
        ok("PU.1 loadUnitfileCodes 9 域 WB.codeFmt 全注册非空", reg9)
        pazd = pane(pg, "azad")
        qzd = pazd.locator("button", has_text=re.compile("^查询$"))
        ok("PU.2 azad 挂载+查询键在(REQ-azad_cont-ab01Store-Query 纯读)", qzd.count() >= 1,
           f"n={qzd.count()}")
        if qzd.count():
            qzd.first.click()
            pg.wait_for_timeout(2500)
        ok("PU.3 azad 网格有行", pazd.locator(".el-table__body tr").count() > 0,
           f"rows={pazd.locator('.el-table__body tr').count()}")
        a019 = set()
        try:
            with urllib.request.urlopen(BASE + "/wb/codes?category=AAB019", timeout=20) as resp:
                a019 = {str(r.get("aaa103") or "") for r in json.loads(resp.read().decode("utf-8"))}
        except Exception:
            pass
        # azad/i0(tab1 结果列表 colShow 网格)=改尺3 colShow 载体: ab01.aab019 853/853
        # hit=100%→非空值全 AAB019 标签零裸码
        v19z, zd0h = col_vals(pg, pazd, "单位性质")
        if v19z is None:
            ok("PU.4 azad/i0|aab019 翻译正证(列头同位)", False, f"hdrs={zd0h[:14]}")
        else:
            nzz = [v for v in v19z if v]
            rawz = [v for v in nzz if v not in a019]
            ok("PU.4 azad/i0|aab019 列值⊆AAB019 标签+零裸码(853/853 hit=100%)",
               len(nzz) >= 1 and not rawz,
               f"非空={nzz[:6]} 裸码={rawz[:3]}(colShow :formatter=改尺3 载体 AAB019 6 标签)")
        # det 弹窗: 选首行→详细→「单位性质」槽 detVal 翻译(aab019 硬腿)·主管部门 aab023=
        # 全空列如实注不断值(批1 atb904 先例)
        pazd.locator(".el-table__body tr").first.click()
        pg.wait_for_timeout(600)
        detbtn = pazd.locator("button", has_text=re.compile("^详细$"))
        ok("PU.5 详细键在(azadDetOpen·REQ-azad_dialog_detail 纯读)", detbtn.count() >= 1)
        if detbtn.count():
            detbtn.first.click()
            pg.wait_for_timeout(2000)
            dd = pg.locator(".el-dialog:visible")
            ok("PU.5b det 弹窗开", dd.count() >= 1)
            if dd.count():
                # r1 课: EP descriptions 单行两 label 挤一 tr(inner_text 全取=邻格噪声)→
                # cell 数组法: tr 内 cell 序找「单位性质」label 取其后一格
                item = dd.locator(".el-descriptions__table tr", has_text="单位性质").first
                dv = ""
                if item.count():
                    cells = [(item.locator(".el-descriptions__cell").nth(i).inner_text() or "").strip()
                             for i in range(item.locator(".el-descriptions__cell").count())]
                    for i, t in enumerate(cells):
                        if t == "单位性质" and i + 1 < len(cells):
                            dv = cells[i + 1]
                            break
                ok("PU.5c det|单位性质 值⊆AAB019 标签(detVal 改尺2 载体腿)",
                   dv in a019, f"val={dv!r}(azad_dialog_detail:199 readonly div+CL 复归)")
                close_dialog(pg)
        # azad/i2 联系人列表 tab3: 列头腿(ab07 唯一行悬挂=选中单位无联系人=0 行·行值腿
        # 不可达如实注)
        i2tab = pazd.locator(".el-tabs__item", has_text=re.compile("联系人列表"))
        ok("PU.6 联系人列表子页签在", i2tab.count() >= 1)
        if i2tab.count():
            i2tab.first.click()
            pg.wait_for_timeout(1200)
            ths_i2 = pazd.locator(".el-table__header th .cell")
            hdrs_i2 = [(ths_i2.nth(i).inner_text() or "").strip().split("\n")[0].strip()
                       for i in range(ths_i2.count())]
            ok("PU.6b azad/i2 列头 联系人类别+是否默认联系人 在(fmtCol 注册列)",
               "联系人类别" in hdrs_i2 and "是否默认联系人" in hdrs_i2, f"hdrs={hdrs_i2[:12]}")
        # azaa 面(azaaOn=true 活面·单433 五叶复活): 网格 aab019 一致向收益腿
        ok("PU.7 azaa 页签挂载(单位维护)", click_tab(pg, r"单位维护"))
        pg.wait_for_timeout(1200)
        paz = pane(pg, "azaa")
        qaz = paz.locator("button", has_text=re.compile("^查询$"))
        ok("PU.7b azaa 查询键在(REQ-azaa_cont-ab01Store-query 纯读)", qaz.count() >= 1)
        if qaz.count() and paz.locator(".el-table__body tr").count() == 0:
            qaz.first.click()
            pg.wait_for_timeout(2500)
        v19a, zah = col_vals(pg, paz, "单位性质")
        if v19a is None:
            ok("PU.8 azaa|aab019 网格列翻译(列头同位)", False, f"hdrs={zah[:12]}")
        else:
            nza = [v for v in v19a if v]
            rawa = [v for v in nza if v not in a019]
            ok("PU.8 azaa|aab019 网格列值⊆AAB019 标签(一致向收益·旧无网格列批2 bb 先例形)",
               len(nza) >= 1 and not rawa, f"非空={nza[:6]} 裸码={rawa[:3]}")
        # 联系人弹窗: 选行→联系人→表格列头+表单 aab071/aab078 select options(UCOPTS 实拍)
        paz.locator(".el-table__body tr").first.click()
        pg.wait_for_timeout(600)
        cbtn = paz.locator("button", has_text=re.compile("^联系人$"))
        ok("PU.9 联系人键在(REQ-azaa_dialog_contact-ab07Store-query 纯读)", cbtn.count() >= 1)
        if cbtn.count():
            cbtn.first.click()
            pg.wait_for_timeout(2000)
            cd = pg.locator(".el-dialog:visible")
            ok("PU.9b 联系人弹窗开", cd.count() >= 1)
            if cd.count():
                ths_c = cd.locator(".el-table__header th .cell")
                hdrs_c = [(ths_c.nth(i).inner_text() or "").strip().split("\n")[0].strip()
                          for i in range(ths_c.count())]
                ok("PU.9c 弹窗表格列头 联系人类别/是否默认联系人 在(fmtCol 注册列)",
                   "联系人类别" in hdrs_c and "是否默认联系人" in hdrs_c, f"hdrs={hdrs_c[:10]}")
                nsel = cd.locator(".el-form .el-select").count()
                ok("PU.9d 联系人表单 select 化(aab071/aab078 两槽)", nsel >= 2, f"selects={nsel}")
                if nsel >= 1:
                    cd.locator(".el-form .el-select").first.click()
                    pg.wait_for_timeout(800)
                    opts = visible_dropdown_options(pg, 10)
                    a071 = {"财务联系人", "人事联系人", "办公室", "领导", "其他"}
                    strip = [re.sub(r"^[^\\-]*-", "", o) for o in opts]
                    ok("PU.9e aab071 options⊆AAB071 五标签(UCOPTS 实拍)",
                       len(opts) >= 1 and all(s in a071 for s in strip),
                       f"opts={opts[:6]}(label 形 v-zh·contact:68 div+CL 复归)")
                    pg.keyboard.press("Escape")
                    pg.wait_for_timeout(300)
                close_dialog(pg)
        # ab07 悬挂行 API 直拍(翻译数据源在=真值腿·双端 psql 锚 2|1|1 实拍)
        try:
            with urllib.request.urlopen(BASE + "/interaction/REQ-azaa_dialog_contact-ab07Store-query"
                                        "?store=ab07Store&aab001=2", timeout=20) as resp:
                ab07r = json.loads(resp.read().decode("utf-8")).get("rows") or []
            r0 = ab07r[0] if ab07r else {}
            ok("PU.9f ab07 锚行 API 直拍(aab071='1'/aab078='1'=标签域)",
               str(r0.get("aab071")) == "1" and str(r0.get("aab078")) == "1",
               f"rows={len(ab07r)} aab071={r0.get('aab071')} aab078={r0.get('aab078')}"
               f"(悬挂行 aab001=2 双端实拍同)")
        except Exception as e:
            ok("PU.9f ab07 锚行 API 直拍", False, str(e)[:90])
        # azba 面: 搜索载入(姜海艳=433 双端数据锚)→azba.row 自动载首行→表单四 select 使能
        # +aac009 options(99.97% 部分命中族=白名单 8 标签全实拍)
        ok("PU.10 azba 页签挂载(员工档案变更·搜索载入=旧同态)", click_tab(pg, r"员工档案变更"))
        pg.wait_for_timeout(800)
        pazb = pane(pg, "azba")
        qinp = pazb.locator(".el-input input[placeholder*='前缀']")
        ok("PU.10b azba 搜索框在", qinp.count() >= 1)
        if qinp.count():
            qinp.first.fill("姜海艳")
            pazb.locator("button", has_text=re.compile("^查询$")).first.click()
            pg.wait_for_timeout(2500)
        ok("PU.11 azba 表单四 select 使能(户口性质/招工性质/用工性质/是否海外人员)",
           pazb.locator(".el-form-item", has_text="户口性质").locator(".el-select").count() >= 1
           and pazb.locator(".el-form-item", has_text="招工性质").locator(".el-select").count() >= 1
           and pazb.locator(".el-form-item", has_text="用工性质").locator(".el-select").count() >= 1
           and pazb.locator(".el-form-item", has_text="是否海外人员").locator(".el-select").count() >= 1,
           f"azba.row 渲染={pazb.locator('.el-form .el-select').count()} selects(azba_cont:90/:392/:398/:404 div+CL 复归)")
        hh = pazb.locator(".el-form-item", has_text="户口性质")
        if hh.locator(".el-select").count():
            hh.locator(".el-select").first.click()
            pg.wait_for_timeout(800)
            opts9 = visible_dropdown_options(pg, 12)
            a009 = {"城镇户口", "本市城镇户口", "非本市城镇户口", "农业户口（农村）",
                    "本市农村户口", "非本市农村户口", "台港澳人员", "外籍人士"}
            strip9 = [re.sub(r"^[^\\-]*-", "", o) for o in opts9]
            ok("PU.12 aac009 options⊆AAC009 八标签(fcodes 同源形·99.97% 部分命中族)",
               len(opts9) >= 1 and all(s in a009 for s in strip9),
               f"opts={opts9[:8]}(AAC009 已在册直用·白名单零扩)")
            pg.keyboard.press("Escape")
            pg.wait_for_timeout(300)

        ok("PX.1 零 pageerror", len(errors) == 0, str(errors[:3]))
        soft = [x for x in bad4xx if "favicon" not in x]
        ok("PX.2 零 4xx/5xx", len(soft) == 0, str(soft[:3]))
        ok("PX.3 零非预期原生 dialog", len(boxes) == 0, str(boxes[:3]))

        b.close()

    print(f"\n== ui468 [{RUN}] {BASE} == PASS {len(PASS)} / FAIL {len(FAIL)}")
    if FAIL:
        for f in FAIL:
            print("FAIL:", f)
    sys.exit(0 if not FAIL else 1)


if __name__ == "__main__":
    main()
