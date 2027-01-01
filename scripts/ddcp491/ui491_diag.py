#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui491_diag.py — 单491 UI 层提交腿(硬门 a/b): tdaa 暂存回填缺口(直提假阳性判重门+误清类别)与删除后网格僵尸行。
刀①=tdaaSave 存后回执回填 sel(r.saved.atb900/atb910 落 st.tdaa.sel·服务端 TdaProtocolCases:65 两号)——
  修前 isNew 恒真→存前判重自身排除读 null=自击假阳性「当前单位下已经存在…状态为【暂存】！」
  +误清 form.atb904+「请先保存」门(:300)短路=直提不可达。
刀②=tdaaDel 成功支 newTdaa() 后补 loadTdaa()——修前删除后网格僵尸行留至重进页。
刀③=onMountedAll 补 newTdaa() 进页预置(执行中发现的同族帮手丢失·旧 page_init tdaa_cont.js:51
  resetForm()→resetFormTb90 :586-591 载入即预置 verbatim 亲读; 修前进页直存=载荷缺预置
  atb90r=NULL 行不进暂存网格=硬门 a「行离暂存网格」不可达·ui491 g1 实弹残行)。
红腿(--red·旧罐)=病灶复拍: A 清屏预置→暂存→不点行直提→判重假阳性 toast 且 confirm 不出现
  +类别被误清(清屏路径=旧罐可复拍判重正症; 旧罐无刀③进页直存会偏「请先保存」症状);
  B 点行删除→「删除成功!」但网格僵尸行留(库面三表已清=僵尸纯属前端)。
绿腿=修后(硬门 a): 进页直填(兼证刀③)暂存→网格出行→不点行直提→confirm「是否确定《提交到
  审核》？」逐字+成功 toast+行离暂存网格+tb90 无第二行+tb91 同行翻转 atb912='2';
  (硬门 b): 点行删除→confirm 逐字+「删除成功!」+网格行即消(零重进零手动刷新)+tb90/tb91/tb93 三表清。
夹具自足自清: 服执源提取 AB01_ROOT→选零协议一级单位(ab01 parentid=根·aab001 不在 tb90)·
  段位谓词 atb900>B0·tb93/tb91/tb90 三表链清(自产行物理删=测试写腿·用户 12-23 常设授权在案)。
用法: ui491_diag.py [BASE] [RUN] [PGMODE local|ssh70] [--red]
跑法: python3 -u scripts/ddcp491/ui491_diag.py http://localhost:8080 run1 local
      python3 -u scripts/ddcp491/ui491_diag.py http://172.16.0.70:18080 run70r1 ssh70 --red
"""
import re, shlex, subprocess, sys, time
from datetime import datetime

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "local"
RED = "--red" in sys.argv
# 单491 勘微②(本电池 run25 3 FAIL 勘因): tb91.atb91z=八族审计共用引用列(atb911='11' 新签=协议号;
# '20' 工资 5.6 万行/'23' 三万五等他类型=各自域 id)——裸 atb91z=协议号谓词必撞他族行
# (本地 battery run25: atb911='20' 老行 atb91z=10000166/10000165 三行撞= A13/B7/C2 三 FAIL·刀零涉)。
# 恒行硬化=atb91z 谓词必带 atb911='11' AND aae036>=RUN_TS(时窗门)双卫·c91 DELETE 同门(防 .70 共享库误删他族)。
RUN_TS = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
T91 = f"atb911='11' AND aae036>='{RUN_TS}'"

print(f"# BASE={BASE} run={RUN} pg={PGMODE} mode={'red' if RED else 'green'} script=ui491_diag.py")  # 532 恒行

NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP + 1, NF) if cond else (NP, NF + 1)
    print(f"{step} {tag} {name}" + (f" [{level}]" if level else "") + (f" | {extra}" if extra else ""))

def pg(q):
    if PGMODE == "ssh70":
        r = subprocess.run(["ssh", "vodserver@172.16.0.70",
            "PGPASSWORD=rcpq_dev psql -X -A -F'|' -t -h localhost -U rcpq -d rainbow_rcpq -c " + shlex.quote(q)],
            capture_output=True, text=True, timeout=60)
    else:
        env = {"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"}
        r = subprocess.run(["psql", "-X", "-A", "-F|", "-t", "-h", "localhost",
                            "-U", "rcpq", "-d", "rainbow_rcpq", "-c", q],
                           capture_output=True, text=True, timeout=60, env=env)
    return (r.stdout or "").strip()

A900, B900 = "", ""
U_ID, U_NAME, B0, ts0 = "", "", "0", ""

try:
    from playwright.sync_api import sync_playwright

    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pgx = b.new_page()
        __import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
        bauth.bpage(pgx, BASE)  # 单585 改④: 登录腿(context 注 cookie·守卫开罐形)
        pgx.set_default_timeout(9000)
        errors, console_errs = [], []
        pgx.on("pageerror", lambda e: errors.append(str(e)[:200]))
        pgx.on("console", lambda m: console_errs.append(m.text[:180]) if m.type == "error" else None)

        # ── S0 服执源腿(修刀载罐恒守·红腿=旧罐病灶在证) ──
        pgx.goto(f"{BASE}/?tab=unitagr&sub=tdaa", wait_until="domcontentloaded")
        pgx.wait_for_timeout(3500)
        src = pgx.evaluate("async () => await (await fetch('/js/pages/unitagr.js')).text()")
        mroot = re.search(r'AB01_ROOT = "([0-9a-f]+)"', src)
        if RED:
            ok("S0a", "红腿·旧罐服执源无刀①回填块(病灶在罐证)", "单491 刀①" not in src, f"len={len(src)}", "🚨预期红")
            ok("S0b", "红腿·旧罐服执源无刀②刷新", re.search(r"newTdaa\(\);\s*loadTdaa\(\);\s*// 单491 刀②", src) is None, "", "🚨预期红")
            ok("S0d", "红腿·旧罐服执源无刀③进页预置", "单491 刀③" not in src, "", "🚨预期红")
        else:
            ok("S0a", "服执源含刀①回填块(修刀载罐恒守)", "单491 刀①" in src and "r.saved.atb900" in src
               and "st.tdaa.sel = Object.assign" in src, f"len={len(src)}")
            ok("S0b", "服执源含刀②刷新(tdaaDel 成功支 newTdaa 后 loadTdaa)",
               re.search(r"newTdaa\(\);\s*loadTdaa\(\);\s*// 单491 刀②", src) is not None)
            ok("S0d", "服执源含刀③进页预置(onMountedAll 调 newTdaa)", "单491 刀③" in src
               and re.search(r"newTdaa\(\); // 单491 刀③", src) is not None)
        ok("S0c", "AB01_ROOT 可提取(选单位夹具根)", bool(mroot), f"root={(mroot.group(1)[:10] + '…') if mroot else '-'}")
        ROOT = mroot.group(1) if mroot else ""

        # ── S1 夹具: 零协议一级单位+段位基线 ──
        B0 = pg("SELECT coalesce(max(atb900),0) FROM tb90")
        ts0 = pg("SELECT to_char(now(),'YYYY-MM-DD HH24:MI:SS')")
        urow = pg(f"SELECT aab001, aab004 FROM ab01 WHERE parentid='{ROOT}' AND aab004 IS NOT NULL AND aab004 <> '' "
                  f"AND aab001::text NOT IN (SELECT DISTINCT aab001::text FROM tb90 WHERE aab001 IS NOT NULL) "
                  f"ORDER BY aab001 LIMIT 1")
        ok("S1", "零协议一级单位夹具(判重全程零真撞)", "|" in urow, f"u={urow[:50]!r}")
        if "|" in urow:
            U_ID, U_NAME = urow.split("|", 1)

        ptd = pgx.locator("[id='pane-tdaa']")  # 单455 批A3 恒形: pane id 作用域(隐藏 pane 同 ID 无)

        def toasts():
            try:
                return pgx.locator(".el-message").evaluate_all("els => els.map(e => e.textContent.trim())")
            except Exception:
                return []

        def wait_toast(want, timeout=5.0):
            seen, end = [], time.time() + timeout
            while time.time() < end:
                for t in toasts():
                    if t not in seen:
                        seen.append(t)
                if any(any(w in s for w in want) for s in seen):
                    break
                pgx.wait_for_timeout(250)
            return seen

        def grid_tbl():
            return ptd.locator(".el-table:visible").first

        def row_count(atb900):
            if not atb900:
                return -1
            try:
                return grid_tbl().locator(".el-table__row", has_text=str(atb900)).count()
            except Exception:
                return -1

        def wait_row(atb900, timeout=6.0):
            if not atb900:
                return False  # 空 id 早退(has_text="" 恒真匹配=全行计数假象)
            end = time.time() + timeout
            while time.time() < end:
                if row_count(atb900) >= 1:
                    return True
                pgx.wait_for_timeout(300)
            return row_count(atb900) >= 1

        def wait_row_gone(atb900, timeout=6.0):
            if not atb900:
                return True
            end = time.time() + timeout
            while time.time() < end:
                if row_count(atb900) == 0:
                    return True
                pgx.wait_for_timeout(300)
            return row_count(atb900) == 0

        def pick_unit():
            # 查单位→弹窗按 aab001 点行(pickAb→ab.sel 绑定·弹窗自关)
            pgx.locator("[placeholder='单位名称']").first.fill(U_NAME)
            ptd.locator("button", has_text="查单位").first.click()
            dlg = pgx.locator(".el-dialog:visible", has_text="单位选择").first
            dlg.wait_for(state="visible", timeout=6000)
            dlg.locator(".el-table__row", has_text=str(U_ID)).first.click()
            pgx.wait_for_timeout(800)

        def sel_cat_disp():
            return ptd.locator("form").nth(1).locator(".el-select").first.inner_text().strip()

        def pick_cat(idx):
            # form nth(1)=协议信息 form(TB90_SEL v-for 首=atb904 el-select)
            ptd.locator("form").nth(1).locator(".el-select").first.click()
            pgx.wait_for_timeout(600)
            items = pgx.locator(".el-select-dropdown:visible .el-select-dropdown__item")
            n = items.count()
            txt = items.nth(idx).inner_text().strip() if n > idx else "?"
            if n > idx:
                items.nth(idx).click()
            pgx.wait_for_timeout(800)
            return txt

        def wait_commit_gate(timeout=6.0):
            # 返回 (期间 toast 集, confirm 框是否出现)——判重假阳性/请先保存=错误 toast·门过=confirm
            seen, end = [], time.time() + timeout
            while time.time() < end:
                for t in toasts():
                    if t not in seen:
                        seen.append(t)
                if pgx.locator(".el-message-box:visible").count() > 0:
                    return seen, True
                if any(("已经存在" in s or "请先保存" in s) for s in seen):
                    return seen, False
                pgx.wait_for_timeout(250)
            return seen, pgx.locator(".el-message-box:visible").count() > 0

        # ═══ A 腿: 暂存→不点行直提(刀① 硬门 a) ═══
        if RED:
            # 红腿走清屏预置路径拍判重假阳性正症(旧罐 newTdaa 预置→暂存行 r='1' 入网格=
            # 判重查询可见·自身排除读 null 自击; 旧罐无刀③进页直存=载荷缺预置 r=NULL 行
            # 躲过判重过滤, 症状会偏「请先保存」——ui491 g1 实弹)。绿腿不点清屏=进页直存,
            # 兼证刀③预置(暂存行 r='1' 入网格为绿腿 A5 硬断)。
            ptd.locator("button", has_text="清屏").first.click()
            pgx.wait_for_timeout(600)
        pick_unit()
        ok("A1", "单位绑定(弹窗按 aab001 行选·弹窗自关)", pgx.locator(".el-dialog:visible").count() == 0, f"unit={U_NAME[:16]!r}")
        cat1 = pick_cat(0)
        disp_before = sel_cat_disp()
        ok("A2", "协议类别选择+回显(下拉候选)", cat1 not in ("?", "") and cat1 in disp_before, f"cat1={cat1!r} disp={disp_before[:20]!r}")
        ptd.locator("button", has_text="暂存").first.click()
        t_save = wait_toast(["已暂存"])
        ok("A3", "暂存成功 toast「已暂存 (doSave)」", any("已暂存" in t for t in t_save), f"toasts={t_save}")
        r1 = pg(f"SELECT atb900, atb904, atb90r FROM tb90 WHERE aab001={U_ID}::numeric AND atb900>{B0} AND atb90r='1'")
        ok("A4", "tb90 暂存行落库(r='1')", "|" in r1, f"r={r1!r}")
        if "|" in r1:
            A900 = r1.split("|")[0]
        else:
            diag = pg(f"SELECT atb900, coalesce(atb90r,'NULL'), atb904 FROM tb90 WHERE aab001={U_ID}::numeric AND atb900>{B0}")
            ok("A4d", "暂存行预置诊断(有行而 r=NULL=预置缺失刀③域·绿腿应零行)", diag == "", f"diag={diag!r}")
        ok("A5", "网格出行(暂存后 loadTdaa·绿腿兼证刀③预置)", wait_row(A900), f"atb900={A900}")

        ptd.locator("button", has_text="提交到审核").first.click()  # 不点行直提(硬门 a 本体·g1 课: click 勿漏)
        tc, gate = wait_commit_gate()
        mb = pgx.locator(".el-message-box:visible")
        ctext = mb.first.inner_text() if gate else ""
        if RED:
            ok("A6", "红腿·直提被拦(判重假阳性/请先保存 toast)", any(("已经存在" in s or "请先保存" in s) for s in tc),
               f"toasts={tc}", "🚨预期红")
            ok("A7", "红腿·confirm 不出现(「请先保存」门短路)", not gate, f"box={ctext[:30]!r}", "🚨预期红")
        else:
            ok("A6", "直提零假阳性零请先保存(刀①回填达意)", not any(("已经存在" in s or "请先保存" in s) for s in tc), f"toasts={tc}")
            ok("A7", "confirm「是否确定《提交到审核》？」逐字", "是否确定《提交到审核》？" in ctext, f"box={ctext[:40]!r}")
        if gate:
            mb.first.locator("button", has_text="确定").first.click()
        t_ok = wait_toast(["已提交到审核"])
        if RED:
            ok("A8", "红腿·提交 toast 不出现(提交未发生)", not any("已提交到审核" in t for t in t_ok), f"toasts={t_ok}", "🚨预期红")
            disp_after = sel_cat_disp()
            ok("A9", "红腿·误清类别(form.atb904 被判重兜底清空)", cat1 not in disp_after, f"disp={disp_after[:20]!r}", "🚨预期红")
            ok("A10", "红腿·行仍在暂存网格(未提交)", row_count(A900) >= 1, f"atb900={A900}", "🚨预期红")
        else:
            ok("A8", "提交成功 toast「已提交到审核 (doCommit)」", any("已提交到审核" in t for t in t_ok), f"toasts={t_ok}")
            gone = wait_row_gone(A900, 6.0)
            ok("A9", "行离暂存网格(r='2' 出暂存过滤)", gone, f"atb900={A900}")
            disp_after = sel_cat_disp()
            ok("A10", "提交后类别保持(误清不复发)", cat1 in disp_after, f"disp={disp_after[:20]!r}")
            r2 = pg(f"SELECT atb90r FROM tb90 WHERE atb900={A900}")
            ok("A11", "tb90 同行翻转 atb90r='2'", r2 == "2", f"r={r2!r}")
            n2 = pg(f"SELECT count(*) FROM tb90 WHERE aab001={U_ID}::numeric AND atb90r!='5'")
            ok("A12", "tb90 无第二行(直提未重签·恰 1 行)", n2 == "1", f"n={n2}")
            g91 = pg(f"SELECT count(*), coalesce(max(atb912),'-') FROM tb91 WHERE atb91z={A900} AND {T91}")
            ok("A13", "tb91 同行翻转 atb912='2'(单日志行=atb910 复用无双日志形变)", g91 == "1|2", f"g={g91!r}")
            n93 = pg(f"SELECT count(*) FROM tb93 WHERE atb900={A900}")
            ok("A14", "tb93 提交自动建批恰 1(214 采认)", n93 == "1", f"n={n93}")

        # ═══ B 腿: 点行删除(刀② 硬门 b) ═══
        ptd.locator("button", has_text="清屏").first.click()
        pgx.wait_for_timeout(600)
        pick_unit()
        cat2 = pick_cat(1)
        ok("B1", "第二协议异类别选择(防真判重)", cat2 not in ("?", "") and cat2 != cat1, f"cat2={cat2!r}")
        ptd.locator("button", has_text="暂存").first.click()
        wait_toast(["已暂存"])
        r2b = pg(f"SELECT atb900 FROM tb90 WHERE aab001={U_ID}::numeric AND atb900>{B0} AND atb90r='1' ORDER BY atb900 DESC LIMIT 1")
        if r2b.isdigit():
            B900 = r2b
        ok("B2", "第二暂存行落库", bool(B900), f"atb900={B900!r}")
        ok("B3", "第二行网格出行", wait_row(B900), f"atb900={B900}")
        grid_tbl().locator(".el-table__row", has_text=str(B900)).first.click()  # 点行=选行(与 A 直提链对照)
        pgx.wait_for_timeout(600)
        ptd.locator("button", has_text="删除").first.click()
        mb2 = pgx.locator(".el-message-box:visible")
        dtext = mb2.first.inner_text() if mb2.count() else ""
        ok("B4", "confirm「该操作不能回退，确定删除该派遣协议信息？」逐字",
           "该操作不能回退，确定删除该派遣协议信息？" in dtext, f"box={dtext[:40]!r}")
        if mb2.count():
            mb2.first.locator("button", has_text="确定").first.click()
        t_d = wait_toast(["删除成功"])
        ok("B5", "「删除成功!」toast", any("删除成功" in t for t in t_d), f"toasts={t_d}")
        if RED:
            pgx.wait_for_timeout(2500)  # 静置观察: 零手动刷新下僵尸行是否还在
            zomb = row_count(B900)
            ok("B6", "红腿·网格僵尸行留(刀②病灶: 库面已清网格仍显)", zomb >= 1, f"zombie={zomb}", "🚨预期红")
        else:
            gone2 = wait_row_gone(B900, 6.0)
            ok("B6", "删除后网格行即消(刀②·零重进零手动刷新)", gone2, f"atb900={B900}")
        n90 = pg(f"SELECT count(*) FROM tb90 WHERE atb900={B900}")
        n91 = pg(f"SELECT count(*) FROM tb91 WHERE atb91z={B900} AND {T91}")
        n93 = pg(f"SELECT count(*) FROM tb93 WHERE atb900={B900}")
        ok("B7", "库面 tb90/tb91/tb93 三表清", n90 == "0" and n91 == "0" and n93 == "0", f"90={n90} 91={n91} 93={n93}")

        ok("Z9", "pageerror 白名单", not errors, f"pageerror={errors[:2]} console={console_errs[:3]}")
        b.close()

except ImportError as e:
    ok("S0", "playwright 不可用(环境缺依赖·非业务失败·如实申报)", False, str(e)[:80])
except Exception as e:
    ok("UI", f"UI 流程异常(如实申报) {type(e).__name__}", False, str(e)[:120])

# ═══ C 清场: 自产行三表链删(段位+单位双谓词·恰行数留档; 测试写腿自清=12-23 常设授权) ═══
print("\n=== 清场 ===")
ids = ",".join(x for x in (A900, B900) if x)
if U_ID:
    c93 = pg(f"DELETE FROM tb93 WHERE atb900 IN (SELECT atb900 FROM tb90 WHERE aab001={U_ID}::numeric AND atb900>{B0})")
    c91 = pg(f"DELETE FROM tb91 WHERE atb91z IN (SELECT atb900 FROM tb90 WHERE aab001={U_ID}::numeric AND atb900>{B0}) AND {T91}")
    c90 = pg(f"DELETE FROM tb90 WHERE aab001={U_ID}::numeric AND atb900>{B0}")
    print(f"  DELETE tb93={c93!r} tb91={c91!r} tb90={c90!r} (ids={ids or '∅'})")
    r90 = pg(f"SELECT count(*) FROM tb90 WHERE aab001={U_ID}::numeric")
    r91 = pg(f"SELECT count(*) FROM tb91 WHERE atb91z IN ({ids or '0'}) AND {T91}")
    r93 = pg(f"SELECT count(*) FROM tb93 WHERE atb900 IN ({ids or '0'})")
    ok("C1", "清场残 0(单位回到零协议原态)", r90 == "0", f"resid90={r90}")
    ok("C2", "清场残 0(捕获 id 链 tb91/tb93)", r91 == "0" and r93 == "0", f"resid91={r91} resid93={r93}")
else:
    print("  夹具未取得·跳过清场(无自产行)")

print(f"\n== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
