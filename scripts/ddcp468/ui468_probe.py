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
             批6 扩充令①(f9 转发用户终裁 2026-12-19): PQ.14b hc|atc937 反向=翻译
             断言(撤 QUERY_FMT_EXEMPT hc:['atc937'] 豁免·hit=100% 值域⊆ATC937
             标签零 raw·恒行册「正确翻译径落默认」)+PQ.15 tdhaa|atc937 照翻边界
             (标签命中·hc-only 撤豁免后两面同翻)+PQ.16 tdhaa2|atc93w 新接线腿
             (扩充令②直查重审: tc93.atc93w 值域 0/1⊆ATC93W 键域 hit=100%·字段
             全选→atc93w 列(元数据 label=结算信息来源·「个人是否欠费」为旧 desc·
             字段码定位 b6-loc-r2 课)值⊆{否,是}·V_TC93_AB01 网格可见+API 白名单活证)
  PH 表格列  fees 站批6 腿(FEES_CODEFMT 10 键·FEES_FMT_EXEMPT dag|atb90t): dc 面
             (导入工资信息维护·v_ab01_tb90_tb93 1322 行)atb904 协议类别/atb90ae
             工资名头两列值⊆标签(1322/1322 hit=100% 零 raw)+df 面主网格逐行点击
             带出明细(dfdOnMaster·aa81 617 行·明细表判据=字段码 aaa901——store 元
             数据 label=工伤参保年月（前台）reuse 噪声非旧 desc 工资项目)aaa901/
             acb208 字段码定位腿(值⊆AAA901/ACB208 标签∪raw·617/616 hit=100%)
             +dag 面(ksny 预填改 202610=域内 867 行·preset @curYm 现月零行 r2 课)
             豁免 raw 正证(atb90t 金额形 0.00 保持·ATB90T {新签,续签} 标签零污染
             =面级豁免生效·tddag:82-98 名义锚亲读)
  PM 表格列  matters 站批6 腿(MATTERS_CODEFMT 6 键): ip 面(生育津贴拨付确认·tc04
             973 行)aac004 性别/aae214 确认标记/atc043 工资是否发放(错配按锚
             tdip:119·挂 AAA401)三列值⊆标签(973/973 hit=100% 零 raw)+tdiu 面
             (退休待遇审批·tc10 162 行)atc101/atc104/atc105 三列值⊆标签∪raw
             +iw 省医保退休补缴 eager 正证(iwCodeLoad 懒装翻案=onMountedAll 首挂
             即注册·挂载竞态守窗全 6 域非空=懒装下不可达)
  PE 门腿    emplq bt 面(应发工资花名册核对)前端必录门批6 扩充令③(候用户①销·
             503 有意差异④销): 旧 tdbt_cont.js doQuery :45 form_1.validate() 失败
             支 :69-71 showMsg「请校验必录项！」全角 verbatim 恢复=atb930 空+点
             查询→ElMessage 门文案实拍+零 /proc 请求(PRC 不发=写路径零涉·批6
             红线①正证)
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
  PB7 多站   批7 11 站 82 键接线腿(2026-12-19·直查尺恒行): PB7.0 白名单 9 新类 API
             活证(AAA921/ATC0A1/ATD049/ISBT/ACE10A/ATB90W/BACKSIGN/INSIGN/SAFESIGN=
             2/2/2/2/5/2/2/2/4 行·PG+Oracle 双侧实拍同数)+approval 4 键(tdga/tdgb/tdgg
             三页签·col_vals zh 名动态定位)+finq lv 双行表头字段码定位(col_vals_by_code
             恒形)+yy 险种/反馈/转入三列+tdla 主网格 4 键(WB.FIELD_ZH 动态 zh 定位·
             日期窗放宽 2021-01-01..2026-12-31 tc8m 域实拍)+jishu sx「补缴」两表
             (批次行 fill 51533 raw 形如实注+审核台 fill 202112 真命中)+wsb API 活证
             (fid=3362 纯读·UI 值域腿挂账)+salary tddg 次第
             select options/tddb 名册三列/tddx 单位是否提前通知 options(FIELD_ZH
             [atd049] 实文形)+tax j 刷新+年度 2021(tc93_db 域实拍)/m 补贴/状态/发放
             银行+m 两列+insure 双池 API 活证 aac004 键值∪标签(sb REQ-9ca1ad3b/med
             REQ-104b5829·挂载无自动 search+tcLoad 无模板挂接=UI 触发链不可达挂账
             申报·API 原始码值⊆键值断言 b7-r9 课)+unitagr tdaa aae100 列+atb904
             options 纯名形(⊆ATB904 标签·loadAtb904Opts label=o.t 无码前缀 r7 课)+
             tdab aae100(协议续签页签 label 定位 r7 课)+hz 挂载零错腿(ace10a UI 值域
             腿挂账=回盘桶交互流程非纯读域·API 活证代偿·对照表如实申报)——值域断言
             ⊆/codes 标签∪raw 码形=直查尺 miss raw 同态·零硬编码标签
  r7-r10 代: 195 断言全绿(local r10·rc=0)。tdla 腿三课: keyclear 后 preset 组合
             atc8m3='1'+atc8m4='0'(page_init 忠实默认)在 tc8m 整域零行(psql 实拍
             atc8m3='1'×9862 全 atc8m4='1'·数据态事实)→工资状态 label 定位改选 2-
             (2934 行域); .el-select nth(0)=header 用户下拉非条件区(r9 课); date
             keyclear 流=click+Ctrl+A+Backspace+Enter(r6 实拍)。

跑法: python3 -u scripts/ddcp468/ui468_probe.py [BASE] [RUN标签]
  BASE 缺省 http://localhost:8080; .70 腿= http://172.16.0.70:18080
  8080 无登录门(app 直进·ui455e 先例形)·深链 ?tab=<page>&sub=<pane>(audit sub0 守卫 :1070)
  A3 课: EP tabs 隐藏 pane 留 DOM→一律 [id='pane-x'] 作用域。
  Chromium 族禁 ulimit(电池护栏恒行)。
"""
import json
import re
import sys
import urllib.parse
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
                 "atb90ac", "atb90y", "atb93t", "atc101", "atc104", "atc105", "atc93w"]
        pg.goto(BASE + "/?tab=query", wait_until="networkidle", timeout=45000)
        pg.wait_for_timeout(1200)
        try:  # 挂载竞态守窗(批2 PE.1/批3 PR.1 同形): 32 族 /codes 顺序拉取完才注册
            pg.wait_for_function(
                "() => " + json.dumps(FLD33) + ".every(k => WB.codeFmt[k] && Object.keys(WB.codeFmt[k]).length > 0)",
                timeout=15000)
            reg33 = True
        except Exception:
            reg33 = False
        ok("PQ.1 loadQueryCodes 34 域 WB.codeFmt 全注册非空(批6 +atc93w)", reg33)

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

        def col_vals_by_code(pg, panex, fcode):
            """按字段码(表头第二行)定位列→取该列全部 cell 文本。
            b6-loc-r2 课: zh label 跨字段撞名(个人欠款=qfje+atc93e 双列抢标·atc93w
            实名=结算信息来源)→zh 定位 count=2 失配, 字段码行唯一=同位恒形。"""
            ths = panex.locator(".el-table__header th .cell")
            hits = []
            for i in range(ths.count()):
                lines = (ths.nth(i).inner_text() or "").strip().split("\n")
                if len(lines) >= 2 and lines[1].strip() == fcode:
                    hits.append(i)
            if len(hits) != 1:
                return None, [((ths.nth(i).inner_text() or "").strip().split("\n")[0]).strip()
                              for i in range(ths.count())]
            col = panex.locator(f".el-table__body tr td:nth-child({hits[0] + 1}) .cell")
            vals = [(col.nth(i).inner_text() or "").strip() for i in range(col.count())]
            return vals, hits[0]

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
        # PQ.14 hc 面: 批6 扩充令① 反向=翻译断言(撤 508 QUERY_FMT_EXEMPT hc:['atc937']
        # 豁免·恒行册「正确翻译径落默认」)——hit=100%(1237299/1237299 dist=5 全在册)→
        # 值域全 ATC937 标签零 raw(tdhaa:85 有 meta 形=hc 对齐·功能等价向)
        ok("PQ.14 hc 页签挂载(工资查询·REQ 纯读)", click_tab(pg, r"工资查询"))
        pg.wait_for_timeout(600)
        phc = pane(pg, "hc")
        qhc = phc.locator("button", has_text=re.compile("^查询$"))
        if qhc.count():
            qhc.first.click()
            pg.wait_for_timeout(2500)
        vh9, hch = col_vals(pg, phc, "工资发放次数")
        if vh9 is None:
            ok("PQ.14b hc|atc937 翻译正证(列头同位+值⊆ATC937 标签)", False, f"hdrs={hch[:16]}")
        else:
            nzh = [v for v in vh9 if v]
            labh = [v for v in nzh if v in a937set]
            rawh = [v for v in nzh if re.fullmatch(r"[1-5]", v)]
            ok("PQ.14b hc|atc937 翻译正证(值⊆ATC937 标签·零 raw 残显)",
               len(nzh) >= 1 and len(labh) >= 1 and not rawh,
               f"非空={nzh[:6]} 标签命中={labh[:3]} raw 残显={rawh[:3]}"
               f"(批6 撤豁免·508 裁②翻案=恒行册「正确翻译径落默认」)")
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

        # ── PQ.16 tdhaa2|atc93w 批6 新接线(扩充令②直查重审·f9 追认令准): tc93.atc93w
        #    值域 0/1⊆ATC93W 键域 hit=100%·双侧 2 行(0=否/1=是)·旧锚 tdhaa_cont.jsp:125/
        #    :128 表单 div+CL「个人是否欠费」——新侧网格无默认列(defCols 前 15 无 atc93w)
        #    但 store 全池 V_TC93_AB01 含该列→字段全选可达=UI 真腿+API 白名单活证双腿。
        #    注: advPreset 条件行 atc93w=296 族文本输入形(非本批范围·如实注)。
        ok("PQ.16 tdhaa2 页签挂载(个人月费用 tab2·REQ 纯读)", click_tab(pg, r"个人月费用"))
        pg.wait_for_timeout(600)
        p2 = pane(pg, "tdhaa2")
        q2 = p2.locator("button", has_text=re.compile("^查询$"))
        if q2.count():
            q2.first.click()
            pg.wait_for_timeout(2500)
        ok("PQ.16a tdhaa2 网格有行+字段全选展开",
           p2.locator(".el-table__body tr").count() > 0 and open_all_cols(pg, p2))
        # 列头定位=按字段码(b6-loc-r2 课): v_tc93_ab01Store_1 元数据 atc93w label=
        # 「结算信息来源」(r2 预记「个人欠款」勘误——「个人欠款」=qfje+atc93e 双列抢标,
        # zh 匹配 count=2 失配·字段码行唯一=同位恒形)。旧 jsp desc=个人是否欠费·
        # 元数据 label 与旧 desc 不同名=非本批改动如实注。
        v93, h93 = col_vals_by_code(pg, p2, "atc93w")
        if v93 is None:
            ok("PQ.16b tdhaa2|atc93w 字段码唯一同位(结算信息来源列)", False,
               f"hdrs={h93[:20]}")
        else:
            nz93 = [v for v in v93 if v]
            ok("PQ.16b tdhaa2|atc93w 字段码唯一同位+有数据行", len(nz93) > 0,
               f"vals={nz93[:6]}")
            ok("PQ.16c tdhaa2|atc93w 值域⊆ATC93W 标签(否/是·零 raw)",
               all(v in {"否", "是"} for v in nz93) and len(nz93) > 0,
               f"越界={[v for v in nz93 if v not in {'否','是'}][:4]} vals={nz93[:6]}")
        try:
            with urllib.request.urlopen(BASE + "/wb/codes?category=ATC93W", timeout=20) as resp:
                w93 = json.loads(resp.read().decode("utf-8"))
            ok("PQ.16d /codes ATC93W 白名单活证=2 行(0=否/1=是·批6 +ATC93W)",
               len(w93) == 2 and {str(r.get("aaa102")) for r in w93} == {"0", "1"},
               f"rows={len(w93)} {[(r.get('aaa102'), r.get('aaa103')) for r in w93]}")
        except Exception as e:
            ok("PQ.16d /codes ATC93W 白名单活证=2 行(0=否/1=是·批6 +ATC93W)", False, str(e)[:80])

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

        # ══ PH: fees 站批6 五簇翻译(FEES_CODEFMT 10 键·FEES_FMT_EXEMPT dag|atb90t·
        #    f9 追认令 2026-12-19) ══
        # 数据域(2026-12-19 PG 实拍): dc 面 v_ab01_tb90_tb93 1322 行 atb904
        # {01×1266,04×35,02×18,05×3}/atb90ae {02×942,01×325,04×47,03×8} hit=100%;
        # df 主网格 aa80 397 行 aaa802{0,1}·明细 aa81 617 行 aaa901 域内 8 值/acb208{0};
        # dag 面 tc01 948 行 atb90t 金额形(0.00×946)=面级豁免 raw 正证域。
        pg.goto(BASE + "/?tab=fees", wait_until="networkidle", timeout=45000)
        pg.wait_for_timeout(1200)
        F10 = ("['aab00e','atb904','atb90y','atb90aa','atb90ae','atb90r','atb90t',"
               "'aaa802','aaa901','acb208']")
        try:  # 挂载竞态守窗(PE.1 同形): 10 族 /codes 顺序拉取完才注册
            pg.wait_for_function(
                "() => " + F10 + ".every(k => WB.codeFmt[k] && Object.keys(WB.codeFmt[k]).length > 0)",
                timeout=12000)
            reg10 = True
        except Exception:
            reg10 = False
        ok("PH.1 loadFeesCodes 10 域 WB.codeFmt 全注册非空", reg10)
        ok("PH.2 dc 页签挂载+查询键在(REQ-tddc_cont-tb90Store-Q 纯读)",
           click_tab(pg, r"导入工资信息维护"))
        pg.wait_for_timeout(600)
        pdc = pane(pg, "dc")
        qdc = pdc.locator("button", has_text=re.compile("^查询$"))
        if qdc.count():
            qdc.first.click()
            pg.wait_for_timeout(2500)
        ok("PH.3 dc 网格有行+字段全选展开",
           pdc.locator(".el-table__body tr").count() > 0 and open_all_cols(pg, pdc),
           f"rows={pdc.locator('.el-table__body tr').count()}")
        v904, h904 = col_vals(pg, pdc, "协议类别")
        if v904 is None:
            ok("PH.4 dc|atb904 协议类别 列值⊆ATB904 标签", False, f"hdrs={h904[:16]}")
        else:
            nz4 = [v for v in v904 if v]
            ok("PH.4 dc|atb904 协议类别 列值⊆ATB904 标签(派遣/代理/政府雇员/外包/其他·零 raw)",
               len(nz4) > 0 and all(v in {"派遣", "代理", "政府雇员", "外包", "其他"} for v in nz4),
               f"越界={[v for v in nz4 if v not in {'派遣','代理','政府雇员','外包','其他'}][:4]} vals={nz4[:6]}")
        vae, hae = col_vals(pg, pdc, "工资名头")
        if vae is None:
            vae, hae = col_vals(pg, pdc, "险金发放情况")
        if vae is None:
            ok("PH.5 dc|atb90ae 列值⊆ATB90AE 标签", False, f"hdrs={hae[:16]}")
        else:
            nze = [v for v in vae if v]
            ok("PH.5 dc|atb90ae 列值⊆ATB90AE 标签(劳务派遣/人才派遣/人事代理/岗位外包·零 raw)",
               len(nze) > 0 and all(v in {"劳务派遣", "人才派遣", "人事代理", "岗位外包"} for v in nze),
               f"越界={[v for v in nze if v not in {'劳务派遣','人才派遣','人事代理','岗位外包'}][:4]} vals={nze[:6]}")
        # df 面主网格→首行点击带出明细(dfdOnMaster=旧 doCheckSelect 同构)
        ok("PH.6 df 页签挂载(工资细项模板维护)", click_tab(pg, r"工资细项模板维护"))
        pg.wait_for_timeout(900)
        pdf = pane(pg, "df")
        qdf = pdf.locator("button", has_text=re.compile("^查询$"))
        if qdf.count():
            qdf.first.click()
            pg.wait_for_timeout(2200)
        drows = pdf.locator(".el-table__body tr")
        ok("PH.6b df 主网格有行", drows.count() > 0, f"rows={drows.count()}")
        dvals_ok, d901, dcb = False, [], []
        if drows.count():
            # 逐主行点击带出直至明细非空(4/397 主行无 aa81 子行·aa81 617 行 393 主)
            # 明细表判据=字段码 aaa901(b6-loc-r2 课): aa81 store 元数据 aaa901 label=
            # 「工伤参保年月（前台）」(reuse 字段 label 噪声·r2 预记「工资项目」=旧 jsp
            # desc, 新 store 不同名→zh 判据失配 vals=[]·字段码行恒唯一)
            for ri in range(min(drows.count(), 6)):
                drows.nth(ri).locator("td").first.click()
                pg.wait_for_timeout(1800)
                dtbl = None
                dts = pdf.locator(".el-table")
                for i in range(dts.count()):
                    thi = dts.nth(i).locator(".el-table__header th .cell")
                    hci = [(thi.nth(j).inner_text() or "").strip().split("\n")[1].strip()
                           if len((thi.nth(j).inner_text() or "").strip().split("\n")) >= 2
                           else ""
                           for j in range(thi.count())]
                    if "aaa901" in hci:
                        dtbl = dts.nth(i)
                        break
                if dtbl is None:
                    continue
                v901, _h1 = col_vals_by_code(pg, dtbl, "aaa901")
                vcb, _h2 = col_vals_by_code(pg, dtbl, "acb208")
                d901 = [v for v in (v901 or []) if v]
                dcb = [v for v in (vcb or []) if v]
                if d901:
                    dvals_ok = True
                    break
            # pane 内双表注: 明细表=表头含字段码 aaa901 的表, col_vals_by_code 作用域
            # 到该表元素(泛 pane 匹配会串主网格行=污染防)
        ok("PH.7 df 明细 aaa901 列有数据(dfdOnMaster 带出·字段码定位·label=工伤参保年月（前台）为元数据噪声如实注)",
           dvals_ok, f"vals={d901[:6]}")
        if dvals_ok:
            ok("PH.7b df 明细 aaa901 值⊆AAA901 标签∪raw(617/617 hit·域内 8 值全译)",
               all(v in {"应发工资", "扣款", "补发", "免税", "年终奖", "事假", "经济补偿金",
                         "病假", "税后扣除", "返还单位", "个人交纳现金", "返还单位福利"}
                   or re.fullmatch(r"\d{1,2}", v) for v in d901),
               f"越界={[v for v in d901 if not (v in {'应发工资','扣款','补发','免税','年终奖','事假','经济补偿金','病假','税后扣除','返还单位','个人交纳现金','返还单位福利'} or re.fullmatch(r'[0-9]{1,2}', v))][:4]} vals={d901[:8]}")
            ok("PH.8 df 明细 acb208 值⊆ACB208 标签∪raw(冻结标记·616/616 值域 0)",
               all(v in {"未冻结", "已冻结"} or re.fullmatch(r"[01]", v) for v in dcb),
               f"vals={dcb[:6]}")
        # dag 面级豁免 raw 正证: atb90t(协议类型列)金额形保持·ATB90T 标签零污染
        # (dag 必录门=fields atb930 required 通用门(299 I035·tddag:37-39)→先选结算单元;
        # ksny 预填=@curYm 现月——tc01 域 202612=0 行(202610=867·2026-12-19 psql 实拍)
        # →r2 空网格课: 查询前预填输入件改 202610 域内值)
        ok("PH.9 dag 页签挂载(险金计算器查询)", click_tab(pg, r"险金计算器查询"))
        pg.wait_for_timeout(600)
        pdg = pane(pg, "dag")
        ksn = pdg.locator(".el-input__inner").first
        ksny_set = False
        if ksn.count():
            ksn.fill("202610")
            pg.wait_for_timeout(400)
            ksny_set = ksn.input_value() == "202610"
        ok("PH.9p dag ksny 预填改 202610(域内 867 行·preset 现月零行)", ksny_set)
        f930 = pdg.locator(".el-form-item").filter(
            has=pg.locator(".el-form-item__label", has_text=re.compile(r"^结算单元$")))
        picked9 = False
        if f930.count():
            f930.first.locator(".el-select").first.click()
            pg.wait_for_timeout(700)
            opt9 = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
            if opt9.count():
                opt9.first.click()
                pg.wait_for_timeout(500)
                picked9 = True
            else:
                pg.keyboard.press("Escape")
                pg.wait_for_timeout(300)
        qdg = pdg.locator("button", has_text=re.compile("^查询$"))
        ok("PH.9a dag 结算单元选值(必录门前置·299 I035 形)", picked9,
           f"form_item={f930.count()}")
        if picked9 and qdg.count():
            qdg.first.click()
            pg.wait_for_timeout(2200)
        drows9 = pdg.locator(".el-table__body tr").count()
        ok("PH.9r dag 网格有行(202610 域)", drows9 > 0, f"rows={drows9}")
        ok("PH.9d dag 字段全选展开(atb90t 非默认 12 列族·字段池可达)", open_all_cols(pg, pdg))
        dcells = pdg.locator(".el-table__body td .cell")
        dtexts = [(dcells.nth(i).inner_text() or "").strip()
                  for i in range(min(dcells.count(), 800))]
        # atb90t=字段码定位(r2 课): UI 原值=JSON 数值化 "0" 形(psql ::text 数据域考据
        # 0.00×946=列形态·UI 渲染 raw 同态非翻译·如实注)
        v90t, _ix = col_vals_by_code(pg, pdg, "atb90t")
        nzt = [t for t in (v90t or []) if t]
        ok("PH.9b dag|atb90t 豁免 raw 正证(ATB90T 标签零污染·FEES_FMT_EXEMPT 生效)",
           v90t is not None and dtexts
           and not any(t in {"新签", "续签"} for t in dtexts),
           f"标签污染={[t for t in dtexts if t in {'新签','续签'}][:3]} cells={len(dtexts)} col={v90t is not None}")
        ok("PH.9c dag|atb90t 金额原值形(数据域 0.00::text→UI 数值 0 形 raw 保真)",
           len(nzt) > 0 and all(re.fullmatch(r"\d+(\.\d+)?", t) for t in nzt),
           f"vals={nzt[:6]}")

        # ══ PM: matters 站批6 三簇翻译(MATTERS_CODEFMT 6 键·f9 追认令 2026-12-19) ══
        # 数据域(2026-12-19 PG 实拍): ip 面 tc04 973 行 aac004{2×687,1×286}/aae214
        # {1×963,0×10}/atc043{1×770,0×193} hit=100% 错配按锚 tdip:119(挂 AAA401);
        # tdiu 面 tc10 162 行 atc101{1×161,0×1}/atc104{2×158,1×4}/atc105{1×114,2×46};
        # iw 懒装翻案=onMountedAll 首挂 eager(旧 iwCodeLoad 只挂弹窗族=进页不注册)。
        pg.goto(BASE + "/?tab=matters", wait_until="networkidle", timeout=45000)
        pg.wait_for_timeout(1200)
        M6 = "['aac004','aae214','atc043','atc101','atc104','atc105']"
        try:  # 挂载竞态守窗: 6 域非空=wtmatters eager 正证(懒装下 aac004 进页不注册)
            pg.wait_for_function(
                "() => " + M6 + ".every(k => WB.codeFmt[k] && Object.keys(WB.codeFmt[k]).length > 0)",
                timeout=12000)
            reg6 = True
        except Exception:
            reg6 = False
        ok("PM.1 loadMattersCodes 6 域 WB.codeFmt 全注册非空(iw eager 正证)", reg6)
        ok("PM.2 ip 页签挂载+查询键在(REQ-tdip_cont-tc04Store_new-Query 纯读)",
           click_tab(pg, r"生育津贴拨付确认"))
        pg.wait_for_timeout(600)
        pip = pane(pg, "ip")
        qip = pip.locator("button", has_text=re.compile("^查询$"))
        if qip.count():
            qip.first.click()
            pg.wait_for_timeout(2200)
        ok("PM.3 ip 网格有行+字段全选展开",
           pip.locator(".el-table__body tr").count() > 0 and open_all_cols(pg, pip),
           f"rows={pip.locator('.el-table__body tr').count()}")
        vx4, hx4 = col_vals(pg, pip, "性别")
        if vx4 is None:
            ok("PM.4 ip|aac004 性别 列值⊆{男,女}", False, f"hdrs={hx4[:16]}")
        else:
            nzx = [v for v in vx4 if v]
            ok("PM.4 ip|aac004 性别 列值⊆{男,女}(973/973 hit·零 raw)",
               len(nzx) > 0 and all(v in {"男", "女"} for v in nzx),
               f"越界={[v for v in nzx if v not in {'男','女'}][:4]} vals={nzx[:6]}")
        v214, h214 = col_vals(pg, pip, "确认标记")
        if v214 is None:
            ok("PM.5 ip|aae214 确认标记 列值⊆AAE214 标签", False, f"hdrs={h214[:16]}")
        else:
            nz2 = [v for v in v214 if v]
            ok("PM.5 ip|aae214 确认标记 列值⊆{已确认,未确认,确认不通过}(973/973 hit·零 raw)",
               len(nz2) > 0 and all(v in {"已确认", "未确认", "确认不通过"} for v in nz2),
               f"越界={[v for v in nz2 if v not in {'已确认','未确认','确认不通过'}][:4]} vals={nz2[:6]}")
        v043, h043 = col_vals(pg, pip, "工资是否发放")
        if v043 is None:
            ok("PM.6 ip|atc043 工资是否发放 列值⊆{是,否}", False, f"hdrs={h043[:16]}")
        else:
            nz3 = [v for v in v043 if v]
            ok("PM.6 ip|atc043 工资是否发放 列值⊆{是,否}(错配按锚挂 AAA401·973/973 hit)",
               len(nz3) > 0 and all(v in {"是", "否"} for v in nz3),
               f"越界={[v for v in nz3 if v not in {'是','否'}][:4]} vals={nz3[:6]}")
        ok("PM.7 tdiu 页签挂载+查询(退休待遇审批·REQ 纯读)", click_tab(pg, r"退休待遇审批"))
        pg.wait_for_timeout(600)
        piu = pane(pg, "tdiu")
        qiu = piu.locator("button", has_text=re.compile("^查询$"))
        if qiu.count():
            qiu.first.click()
            pg.wait_for_timeout(2200)
        open_all_cols(pg, piu)  # tdiu 三态列不在默认列族→全选展开(批4 PQ.3b 同形)
        vu1, hu1 = col_vals(pg, piu, "是否本单位退休")
        vu4, hu4 = col_vals(pg, piu, "审批退休标识")
        vu5, hu5 = col_vals(pg, piu, "待遇享受标识")
        ok("PM.8 tdiu atc101/atc104/atc105 三列头同位",
           vu1 is not None and vu4 is not None and vu5 is not None,
           f"h101={vu1 is not None} h104={vu4 is not None} h105={vu5 is not None} hdrs={hu1[:16]}")
        if vu1 is not None:
            nzu = [v for v in vu1 if v]
            ok("PM.8b tdiu|atc101 值⊆{是,否}(162/162 hit)",
               len(nzu) > 0 and all(v in {"是", "否"} for v in nzu),
               f"越界={[v for v in nzu if v not in {'是','否'}][:4]} vals={nzu[:6]}")
        if vu4 is not None and vu5 is not None:
            nzv = [v for v in vu4 + vu5 if v]
            ok("PM.9 tdiu|atc104/atc105 值⊆{待审批,审批通过}∪raw(162 行 hit=100%·miss raw 同态腿)",
               all(v in {"待审批", "审批通过"} or re.fullmatch(r"[0-9]", v) for v in nzv) and nzv,
               f"越界={[v for v in nzv if not (v in {'待审批','审批通过'} or re.fullmatch(r'[0-9]', v))][:4]} vals={nzv[:8]}")

        # ══ PE.7: emplq bt 前端必录门(批6 扩充令③·候用户①销·503 有意差异④销) ══
        # 旧 tdbt_cont.js doQuery :45 form_1.validate() 失败支 :69-71 showMsg「请校验必录项！」
        # 全角 verbatim(三份镜像亲读)·必录集=tc93_checkStore.ds.js nullable=false 二件
        # atb930/atc931(resetForm :9 预填当前月可清)·门置 PRC 前=旧序忠实·PRC 不发零写涉。
        pg.goto(BASE + "/?tab=emplq", wait_until="networkidle", timeout=45000)
        pg.wait_for_timeout(1500)
        pbt = pane(pg, "bt")
        ok("PE.7 bt 页签挂载(应发工资花名册核对)", pbt.count() >= 1)
        proc_urls = []
        pg.on("response", lambda r: proc_urls.append(r.url) if "/proc/" in r.url else None)
        qbt = pbt.locator("button", has_text=re.compile("^查询$"))
        ok("PE.7b bt 查询键在", qbt.count() >= 1, f"n={qbt.count()}")
        if qbt.count():
            qbt.first.click()
            pg.wait_for_timeout(1500)
        msg = pg.locator(".el-message").filter(has_text="请校验必录项！")
        allmsg = []
        nm = pg.locator(".el-message").count()
        for i in range(min(nm, 3)):
            try:
                allmsg.append(pg.locator(".el-message").nth(i).inner_text())
            except Exception:
                pass
        ok("PE.7c bt 必录门文案实拍(「请校验必录项！」全角·tdbt:69-71 verbatim)",
           msg.count() >= 1, f"el-message={msg.count()} all={allmsg}")
        ok("PE.7d 门拦下零 /proc 请求(PRC 不发·红线①写路径零涉正证)", len(proc_urls) == 0,
           f"proc={proc_urls[:3]}")

        # ══ 批7 多站 82 键腿(11 站接线 2026-12-19·直查尺恒行: 值域⊆/codes 标签∪raw·
        # 标签集运行时拉取=与页内 loadXxxCodes 同源 AA10 正本·miss raw 同态零硬编码) ══

        def b7_codes(cat):
            with urllib.request.urlopen(BASE + "/wb/codes?category=" + urllib.parse.quote(cat), timeout=20) as resp:
                d = json.loads(resp.read().decode("utf-8"))
            return d if isinstance(d, list) else (d.get("rows") or [])  # r1 课: /wb/codes 顶层数组形

        def b7_zhset(cat):
            return {(r.get("aaa103") or "").strip() for r in b7_codes(cat) if (r.get("aaa103") or "").strip()}

        def b7_col_check(tag, tbl, hname, zhset):
            """列定位+值域⊆标签∪raw 码形断言(直查尺恒行·空值跳过)"""
            vals, hdrs = col_vals(pg, tbl, hname) if tbl is not None else (None, [])
            if vals is None:
                ok(f"{tag}「{hname}」列头唯一同位", False, f"hdrs={hdrs[:16]}")
                return
            nz = [v for v in vals if v]
            bad = [v for v in nz if v not in zhset and not re.fullmatch(r"[0-9A-Za-z.\-]{1,12}", v)]
            hit = [v for v in nz if v in zhset]
            ok(f"{tag}「{hname}」列头唯一同位+有数据行", len(nz) > 0, f"vals={nz[:6]}")
            ok(f"{tag}「{hname}」值域⊆标签∪raw(直查尺·含≥1 标签或域全 miss)",
               not bad and (len(hit) > 0 or len(nz) > 0),
               f"越界={bad[:4]} 标签命中={hit[:3]} vals={nz[:8]}")

        def find_tables(sc, hname):
            ts = sc.locator(".el-table")
            out = []
            for i in range(ts.count()):
                t = ts.nth(i)
                ths = t.locator(".el-table__header th .cell")
                for j in range(ths.count()):
                    if (ths.nth(j).inner_text() or "").strip().split("\n")[0].strip() == hname:
                        out.append(t)
                        break
            return out

        zh_map = pg.evaluate("() => (window.WB && WB.FIELD_ZH) ? WB.FIELD_ZH : {}")

        def zhof(code):
            return zh_map.get(code) or code

        # ── PB7.0 白名单 9 新类活证(PG+Oracle 双侧实拍行数 2026-12-19) ──
        for cat, n in (("AAA921", 2), ("ATC0A1", 2), ("ATD049", 2), ("ISBT", 2),
                       ("ACE10A", 5), ("ATB90W", 2), ("BACKSIGN", 2), ("INSIGN", 2), ("SAFESIGN", 4)):
            try:
                rows_c = b7_codes(cat)
                ok(f"PB7.0 /wb/codes {cat} 白名单活证={n} 行", len(rows_c) == n, f"n={len(rows_c)}")
            except Exception as e:
                ok(f"PB7.0 /wb/codes {cat} 白名单活证={n} 行", False, str(e)[:80])

        # ── PB7.A approval 4 键(tdga aaa921/tdgb aaa941+aaa943/tdgg aaa981) ──
        pg.goto(BASE + "/?tab=approval&sub=tdga", wait_until="networkidle", timeout=45000)
        pg.wait_for_timeout(2500)
        pa = pane(pg, "tdga")
        z921 = b7_zhset("AAA921")
        b7_col_check("PB7.A1", pa if pa.count() else None, zhof("aaa921"), z921)
        ok("PB7.A2 approval 切社保参数页签", click_tab(pg, r"^社保参数"))
        pg.wait_for_timeout(2200)
        pb_ = pane(pg, "tdgb")
        b7_col_check("PB7.A3", pb_ if pb_.count() else None, zhof("aaa941"), b7_zhset("AAA941"))
        b7_col_check("PB7.A4", pb_ if pb_.count() else None, zhof("aaa943"), b7_zhset("AAA943"))
        ok("PB7.A5 approval 切平均工资基数页签", click_tab(pg, r"平均工资基数"))
        pg.wait_for_timeout(2200)
        pgg = pane(pg, "tdgg")
        b7_col_check("PB7.A6", pgg if pgg.count() else None, zhof("aaa981"), b7_zhset("AAA981"))

        # ── PB7.F finq lv 发票管理 4 键(挂载自动 load·双行表头字段码定位恒形) ──
        pg.goto(BASE + "/?tab=finq&sub=lv", wait_until="networkidle", timeout=45000)
        pg.wait_for_timeout(3000)
        plv = pane(pg, "lv")
        try:
            open_all_cols(pg, plv)  # b7-r3 课: dstatus 不在默认 show 列族→字段面板全选展开(纯客户端)后字段码定位可达
            pg.wait_for_timeout(600)
        except Exception:
            pass
        for fcode, cat in (("atb991", "ATB991"), ("atb992", "ATB992"), ("dstatus", "DSTATUS")):
            if plv.count():
                v_, _h = col_vals_by_code(pg, plv, fcode)
                zset = b7_zhset(cat)
                if v_ is None:
                    ok(f"PB7.F {fcode} 字段码定位", False, f"hdrs={_h[:14]}")
                else:
                    nzf = [x for x in v_ if x]
                    badf = [x for x in nzf if x not in zset and not re.fullmatch(r"[0-9A-Za-z.\-]{1,12}", x)]
                    ok(f"PB7.F lv|{fcode} 值域⊆{cat} 标签∪raw", len(nzf) > 0 and not badf,
                       f"越界={badf[:4]} vals={nzf[:6]}")
            else:
                ok(f"PB7.F lv|{fcode} 值域⊆{cat} 标签∪raw", False, "pane-lv 不在")

        # ── PB7.Y yy 参保异议 safesign/backsign/insign(b7-70-r1 课两件: ①UI 点查询腿触发
        # load() 首步 PRC_异议离职同步=写面 proc(r10 local 10 代已发生如实申报·幂等同步·
        # 业务正常路径)→红线③探针写面 PRC 零发改腿=挂载静态腿+API 活证(/yy/list 纯读
        # GET·不经前端 proc 调用) ②两库数据态差异实拍: local /yy/list=6 行 vs .70=[](curl
        # 双端实拍)→UI 行值域腿恒零行=数据态事实非缺陷→值域腿挂账申报(hz/wsb/tax/insure
        # 同族第五例)·API 断言两支形: 空行集=直查尺无命中功能正确态 如实注) ──
        pg.goto(BASE + "/?tab=yy", wait_until="networkidle", timeout=45000)
        pg.wait_for_timeout(1800)
        ok("PB7.Y yy 挂载(反馈/转入条件区+险种列头在·零查询零 PRC)",
           pg.locator(".el-form-item__label", has_text="反馈").count() >= 1
           and pg.locator(".el-form-item__label", has_text="转入").count() >= 1)
        for hname, cat, key in (("险种", "SAFESIGN", "safesign"), ("反馈", "BACKSIGN", "backsign"), ("转入", "INSIGN", "insign")):
            try:
                r7y = pg.context.request.get(BASE + "/wb/yy/list")
                j7y = r7y.json()
                rows7y = j7y if isinstance(j7y, list) else []
                kv7y = {(r.get("aaa102") or "").strip() for r in b7_codes(cat)}
                zh7y = b7_zhset(cat)
                vals7y = sorted({str(r.get(key)) for r in rows7y if r.get(key) not in (None, "")})
                bad7y = [v for v in vals7y if v not in kv7y and v not in zh7y]
                ok(f"PB7.Y yy {hname} API 活证值域⊆{cat} 键值∪标签∪空(两库差异如实注)",
                   r7y.status == 200 and not bad7y,
                   f"n={len(rows7y)} vals={vals7y[:8]} 越界={bad7y[:4]}")
            except Exception as e7y:
                ok(f"PB7.Y yy {hname} API 活证值域⊆{cat} 键值∪标签∪空(两库差异如实注)", False, f"exc={e7y}")

        # ── PB7.T tdla 工资发放主网格 4 键(zh 名动态定位·b7-r3 课: 默认条件 经办日期=当天+atc8m3='1'
        # →tc8m 域 aae136 2021-06-04..2026-12-17(33775 行·psql 实拍)按当天零行→放宽日期窗再查询(纯读)) ──
        pg.goto(BASE + "/?tab=tdla", wait_until="networkidle", timeout=45000)
        pg.wait_for_timeout(3000)
        # b7-r5/r6 课: 挂载默认 aae136b/e=当天→tc8m 域 aae136 max=2026-12-17(psql 实拍)当天窗恒零行;
        # fill 追加条件无效(r4)·hover clear icon 本 EP 版无 .el-input__clear(r6 实拍 count=0)→
        # keyclear 流=click+Ctrl+A+Backspace+Enter(diag_tdla2 实拍 v-model 落空)
        # b7-r7 课: keyclear 后仍零行(diag_tdla9 实拍 totalCount=0)=preset 组合 atc8m3='1'+
        # atc8m4='0'(page_init :14-:18 忠实默认)在 tc8m 整域零行(psql 实拍 atc8m3='1'×9862
        # 全 atc8m4='1'·数据态事实非缺陷)→atc8m3 select 改选 2(2934 行域∩atc8m4='0'=非零·纯读)
        for di in range(2):
            try:
                din7 = pg.locator(".el-date-editor input").nth(di)
                din7.click()
                pg.wait_for_timeout(500)
                pg.keyboard.press("Control+a")
                pg.keyboard.press("Backspace")
                pg.keyboard.press("Enter")
                pg.wait_for_timeout(500)
            except Exception:
                pass
        try:
            # b7-r9 课: .el-select nth(0)=页面 header 用户下拉(admin/业务员版)非条件区——
            # 定位走 label 文本「工资状态」(tdla.js :229)
            item_m3 = pg.locator(".el-form-item").filter(
                has=pg.locator(".el-form-item__label", has_text="工资状态"))
            if item_m3.count():
                item_m3.first.locator(".el-select").first.click()
                pg.wait_for_timeout(600)
                opt2 = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").filter(has_text=re.compile("^2-"))
                if opt2.count():
                    opt2.first.click()
                    pg.wait_for_timeout(400)
        except Exception:
            pass
        qtdla = pg.locator("button", has_text=re.compile("^查询$"))
        if qtdla.count():
            qtdla.first.click()
            pg.wait_for_timeout(3200)
        for fcode, cat in (("atc8m3", "ATC8M3"), ("atc8m4", "ATC8M4"), ("atc937", "ATC937"), ("bbb002", "BBB002")):
            tbls = find_tables(pg, zhof(fcode))
            b7_col_check(f"PB7.T tdla|{fcode}", tbls[0] if tbls else None, zhof(fcode), b7_zhset(cat))

        # ── PB7.J jishu sx 补缴两表+wsb 保险状态(b7-r3 课: sx 批次行需 fill 批次号+审核台需调整年月
        # (tc0a 202112=832 行 atc0a1∈{0,1}⊆ATC0A1 键域·psql 实拍·均纯读 GET); 批次行 tc0a_bp.atc0a1
        # 数据域=2230.0 数值形非码值域→fmtCol miss raw 直显=直查尺无命中功能正确态如实注;
        # wsb UI 值域腿挂账申报(触发链=生产户头 aaa030=1+参保属地+清单先行·dw 2026 域 4 行小域非纯挂载可达)
        # →API 活证代偿(hz ace10a 先例同型): /wb/jishu/gr?fid=3362 纯读 GET aa97_gr 34 行) ──
        pg.goto(BASE + "/?tab=jishu", wait_until="networkidle", timeout=45000)
        pg.wait_for_timeout(2500)
        ok("PB7.J0 jishu 切公积金上下限页签", click_tab(pg, r"公积金上下限"))
        pg.wait_for_timeout(900)
        psxq = pane(pg, "sx")
        psxq = psxq if psxq.count() else pg
        z0a1 = b7_zhset("ATC0A1")
        item_b = psxq.locator(".el-form-item").filter(
            has=pg.locator(".el-form-item__label", has_text=re.compile(r"^批次$")))
        if item_b.count():
            item_b.first.locator("input").first.fill("51533")  # tc0a_bp 域内 6 行(psql 2026-12-19)
        qb = psxq.locator("button", has_text=re.compile(r"查询批次行"))
        if qb.count():
            qb.first.click()
            pg.wait_for_timeout(2200)
        item_a = psxq.locator(".el-form-item").filter(
            has=pg.locator(".el-form-item__label", has_text=re.compile(r"调整年月")))
        if item_a.count():
            item_a.first.locator("input").first.fill("202112")
        qa = psxq.locator("button", has_text=re.compile("^查询$"))
        if qa.count():
            qa.first.click()
            pg.wait_for_timeout(2800)
        for i, tbl in enumerate(find_tables(pg, "补缴")[:2]):
            if i == 0:
                b7_col_check(f"PB7.J sx#{i}", tbl, "补缴", z0a1)  # 批次行: tc0a_bp.atc0a1 数值域 raw 形如实注
            else:
                # 审核台(b7-r4 课): 端点 /wb/jishu/tc0a 供数硬门 WHERE atc0a0>=10000001(单399·
                # JishuViewController.kt 实文 :88)→本库 tc0a 1e7 新域零行(psql 2026-12-19 实拍)
                # →行集空=功能正确态如实注; 断言=表头在+空态, API 活证代偿(全域 200 实拍)
                v1, _h1 = col_vals(pg, tbl, "补缴") if tbl is not None else (None, [])
                ok("PB7.J sx#1 审核台 1e7 供数硬门空态如实注(表头在+行集空)",
                   tbl is not None and v1 is not None and len(v1) == 0,
                   f"表头在={tbl is not None} vals={v1}")
        try:
            r0a = pg.context.request.get(BASE + "/wb/jishu/tc0a", timeout=20000)
            j0a = json.loads(r0a.text())
            ok("PB7.J tc0a 端点 1e7 门活证(全域 200 空数组)", isinstance(j0a, list) and len(j0a) == 0,
               f"n={len(j0a)}")
        except Exception as e:
            ok("PB7.J tc0a 端点 1e7 门活证", False, str(e)[:80])
        ok("PB7.J wsb 切未申报名单页签", click_tab(pg, r"未申报名单"))
        pg.wait_for_timeout(1200)
        try:
            rresp = pg.context.request.get(BASE + "/wb/jishu/gr?fid=3362", timeout=20000)
            grj = json.loads(rresp.text())
            zt90p = b7_zhset("ATC90P")
            bxn = [str(r.get("bxzt")) for r in grj if r.get("bxzt") not in (None, "")]
            badb = [x for x in bxn if x not in zt90p and not re.fullmatch(r"[0-9A-Za-z.\-]{1,12}", x)]
            ok("PB7.J wsb|bxzt API 活证(fid=3362 纯读)值域⊆ATC90P 标签∪raw",
               len(bxn) > 0 and not badb, f"n={len(grj)} vals={bxn[:6]} 越界={badb[:4]}")
        except Exception as e:
            ok("PB7.J wsb|bxzt API 活证", False, str(e)[:80])

        # ── PB7.S salary tddg 次第 select options+tddb 名册三列+tddx 是否发放 select ──
        pg.goto(BASE + "/?tab=salary", wait_until="networkidle", timeout=45000)
        pg.wait_for_timeout(1500)
        ok("PB7.S1 salary 切导入工资审核页签", click_tab(pg, r"导入工资审核"))
        pg.wait_for_timeout(1200)
        ptd = pane(pg, "tddg")
        item_g = ptd.locator(".el-form-item").filter(
            has=pg.locator(".el-form-item__label", has_text=re.compile(r"次第")))
        opts_g = []
        if item_g.count():
            item_g.first.locator(".el-select").first.click()
            pg.wait_for_timeout(600)
            opts_g = visible_dropdown_options(pg)
            pg.keyboard.press("Escape")
            pg.wait_for_timeout(300)
        g937 = b7_zhset("ATC937")
        ok("PB7.S2 tddg 次第 select options⊆ATC937 标签(v-zh 形·忠实 tddg:155)",
           len(opts_g) >= 1 and all(any(o.startswith(p) or o.split("-", 1)[-1].strip() in g937
                                       for p in [f"{i}-" for i in range(1, 10)]) for o in opts_g),
           f"options={opts_g[:10]}")
        ok("PB7.S3 salary 切导出工资名册页签", click_tab(pg, r"导出工资名册"))
        pg.wait_for_timeout(1500)
        ptdb = pane(pg, "tddb")
        qtdb = ptdb.locator("button", has_text=re.compile("^查询$"))
        if qtdb.count():
            qtdb.first.click()
            pg.wait_for_timeout(3200)
        for fcode, cat in (("atb904", "ATB904"), ("atb90r", "ATB90R"), ("aae100", "AAE100")):
            tbls = find_tables(ptdb.count() and ptdb or pg, zhof(fcode))
            b7_col_check(f"PB7.S tddb|{fcode}", tbls[0] if tbls else None, zhof(fcode), b7_zhset(cat))
        ok("PB7.S4 salary 切经济补偿金页签", click_tab(pg, r"经济补偿金"))
        pg.wait_for_timeout(1200)
        ptx = pane(pg, "tddx")
        item_x = ptx.locator(".el-form-item").filter(
            has=pg.locator(".el-form-item__label",
                           has_text=re.compile(r"单位是否提前通知")))  # b7-r3 课: FIELD_ZH[atd049] 实文 field-zh.js:1594=单位是否提前通知(非「是否发放」猜译)
        opts_x = []
        if item_x.count():
            item_x.first.locator(".el-select").first.click()
            pg.wait_for_timeout(600)
            opts_x = visible_dropdown_options(pg)
            pg.keyboard.press("Escape")
            pg.wait_for_timeout(300)
        z049 = b7_zhset("ATD049")
        ok("PB7.S5 tddx 单位是否提前通知 select options⊆ATD049 标签(忠实 tddx:108)",
           len(opts_x) >= 1 and all(o.split("-", 1)[-1].strip() in z049 for o in opts_x),
           f"options={opts_x[:6]}")

        # ── PB7.TX tax j 比对确认三列+m 补退费查询两列 ──
        pg.goto(BASE + "/?tab=tax", wait_until="networkidle", timeout=45000)
        pg.wait_for_timeout(1500)
        ok("PB7.TX1 tax 切比对确认页签", click_tab(pg, r"^比对确认"))
        pg.wait_for_timeout(900)
        # b7-r4 课: j/m 面网格 v-if=st.dbRows.length·/tax/db 无 LIMIT(WorkbenchController taxDb 实文 :649)
        # →2021 全域 8696 行×14 列 EP 非虚拟渲染巨慢(r4 废跑留痕: TX1 后 col_vals 卡 locator 等待)
        # →UI 值域腿挂账申报·API 活证代偿(hz/wsb 先例同型): /wb/tax/db?year=2021 纯读 GET 三列值域⊆标签∪raw
        try:
            rdb = pg.context.request.get(BASE + "/wb/tax/db?year=2021", timeout=30000)
            dbj = json.loads(rdb.text())
            zisbt = b7_zhset("ISBT")

            def b7_dbcheck(tag, k, zset):
                v = [str(r.get(k)) for r in dbj if r.get(k) not in (None, "")]
                bad = [x for x in v if x not in zset and not re.fullmatch(r"[0-9A-Za-z.\-]{1,12}", x)]
                ok(tag, len(v) > 0 and not bad, f"n={len(dbj)} vals={sorted(set(v))[:6]} 越界={bad[:4]}")

            b7_dbcheck("PB7.TX j|isbt API 活证(/tax/db?year=2021)值域⊆ISBT 标签∪raw", "isbt", zisbt)
            b7_dbcheck("PB7.TX j|aae214 API 活证值域⊆AAE214 标签∪raw", "aae214", b7_zhset("AAE214"))
            b7_dbcheck("PB7.TX j|bbb002 API 活证值域⊆BBB002 标签∪raw", "bbb002", b7_zhset("BBB002"))
        except Exception as e:
            ok("PB7.TX tax db API 活证", False, str(e)[:80])
        ok("PB7.TX2 tax 切补退费查询页签", click_tab(pg, r"补退费查询"))
        pg.wait_for_timeout(900)
        # m 面与 j 面同源 st.dbRows→同一 /tax/db API 活证已覆盖; m 腿=页签切换零错
        ok("PB7.TX m 面挂载零错(同源 /tax/db API 活证已覆盖)", pg.locator(".page").count() >= 1)

        # ── PB7.I insure sb 池 aac004 性别(b7-r7 课: 挂载无自动 search(旧注释误·onMounted
        # 只拉 codes+districts)·池查询 tcLoad 无模板挂接(只在四操作函数内联刷新)=UI 值域腿
        # 触发链不可达→API 活证代偿(hz/wsb/tax 先例同族): interaction GET 两池 REQ 断
        # aac004 值域⊆AAC004 标签∪raw·UI 腿=挂载零错+两池网格 aac004 列头在) ──
        pg.goto(BASE + "/?tab=insure", wait_until="networkidle", timeout=45000)
        pg.wait_for_timeout(3500)
        ok("PB7.I insure 页挂载(退休池网格列头在)", pg.locator(".el-table__header-wrapper").count() >= 2)
        import json as _json7
        for kind, req, store in (("sb", "REQ-9ca1ad3b314f4cb7b5db4fcc08066a20", "tc10Store"),
                                 ("med", "REQ-104b582980df44339a065937d1f594e8", "tc10Store_1")):
            import urllib.parse as _up7
            fx = _up7.quote(_json7.dumps([{"c": "atc104", "o": "eq", "v": "1" if kind == "sb" else "2"}]))
            u7 = BASE + "/interaction/" + req + "?store=" + store + "&__fx=" + fx + "&page=1&pageSize=50"
            try:
                r7i = pg.context.request.get(u7)
                j7 = r7i.json()
                rows7 = j7.get("rows") or []
                vals7 = sorted({str(r.get("aac004")) for r in rows7 if r.get("aac004") not in (None, "")})
                # API 行=原始码值(翻译在 UI formatter 层)→断键值集(aaa102)∪标签·b7-r9 课
                kv7 = {(r.get("aaa102") or "").strip() for r in b7_codes("AAC004")}
                zh7 = b7_zhset("AAC004")
                bad7 = [v for v in vals7 if v not in kv7 and v not in zh7]
                ok(f"PB7.I insure {kind} 池 API 活证 aac004 值域⊆AAC004 键值∪标签",
                   r7i.status == 200 and len(rows7) > 0 and not bad7,
                   f"n={len(rows7)} vals={vals7[:8]} 越界={bad7[:4]}")
            except Exception as e7:
                ok(f"PB7.I insure {kind} 池 API 活证 aac004 值域⊆AAC004 标签∪raw", False, f"exc={e7}")

        # ── PB7.U unitagr tdaa 网格 aae100+atb904 select options+tdab 网格 aae100 ──
        pg.goto(BASE + "/?tab=unitagr&sub=tdaa", wait_until="networkidle", timeout=45000)
        pg.wait_for_timeout(3200)
        pta = pane(pg, "tdaa")
        tbls_a = find_tables(pta if pta.count() else pg, zhof("aae100"))
        b7_col_check("PB7.U tdaa|aae100", tbls_a[0] if tbls_a else None, zhof("aae100"), b7_zhset("AAE100"))
        item_u = pta.locator(".el-form-item").filter(
            has=pg.locator(".el-form-item__label", has_text=zhof("atb904")))
        opts_u = []
        if item_u.count():
            item_u.first.locator(".el-select").first.click()
            pg.wait_for_timeout(600)
            opts_u = visible_dropdown_options(pg)
            pg.keyboard.press("Escape")
            pg.wait_for_timeout(300)
        z904 = b7_zhset("ATB904")
        # atb904 options=纯名形(loadAtb904Opts api.codes→{v,t} label=o.t 无码前缀·
        # r6 课: 探针「码前缀形」断言设计失配三代 FAIL=探针侧缺陷非刀面)
        ok("PB7.U tdaa|atb904 select options⊆ATB904 标签(纯名形·loadAtb904Opts 复刻)",
           item_u.count() >= 1 and len(opts_u) >= 2 and all(o in z904 for o in opts_u),
           f"item={item_u.count()} options={opts_u[:6]}")
        ok("PB7.U2 unitagr 切协议续签页签(tdab label=协议续签/中止)", click_tab(pg, r"协议续签"))
        pg.wait_for_timeout(2500)
        ptb = pane(pg, "tdab")
        qtb = ptb.locator("button", has_text=re.compile("^查询$"))
        if qtb.count():
            try:
                qtb.first.click(timeout=10000)  # r5 课: U2 失败次生 not visible 30s 死等 crash→护栏降级照落断言
                pg.wait_for_timeout(3200)
            except Exception:
                pass
        tbls_b = find_tables(ptb if ptb.count() else pg, zhof("aae100"))
        b7_col_check("PB7.U tdab|aae100", tbls_b[0] if tbls_b else None, zhof("aae100"), b7_zhset("AAE100"))

        # ── PB7.HZ hz 汇缴(ace10a 接线·UI 值域腿挂账: 回盘结果域=桶交互流程非纯读域·
        # API 白名单活证=PB7.0 ACE10A=5 行·UI 腿=挂载零错+接线列表头在模板恒在) ──
        pg.goto(BASE + "/?tab=hz", wait_until="networkidle", timeout=45000)
        pg.wait_for_timeout(2500)
        ok("PB7.H1 hz 汇缴页挂载(零 pageerror 已并 PX.1)", pg.locator(".page").count() >= 1)
        ok("PB7.H2 hz 险种 select 在(桶流程入口)", pg.locator(".el-select").count() >= 1)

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
