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
import re
import sys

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

        # ══ PX 零噪声 ══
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
