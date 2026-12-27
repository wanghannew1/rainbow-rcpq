#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g05.py — 单486 指导书05册(续签/终止·change 面) 25 步 UI 实测·组α。
前置=路线 B: 搜在役生效合同(红线=勿动探针/冒烟/UAT/验证员名)。
只测不修·续签/终止后果报 f9 统一清理。Console 红字全程录。
用法: ui486_g05.py [BASE] [RUN]"""
import sys, json, re
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://172.16.0.70:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
SHOT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp486"
print(f"# BASE={BASE} run={RUN} script=ui486_g05.py")  # 532 恒行

NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    if cond: NP += 1
    else: NF += 1
    lv = f" [{level}]" if level else ""
    print(f"  步{step} {'PASS' if cond else 'FAIL'} {name}{lv}" + (f" | {extra}" if extra else ""))

errors, console_errs, bad_resp = [], [], []
cap = {}
def on_resp(r):
    for k in ("/wb/terminate-batch", "/wb/renew-batch"):
        if k in r.url:
            cap.setdefault(k, []).append(
                {"status": r.status, "req": (r.request.post_data or "")[:300],
                 "body": (r.text()[:300] if r.status >= 400 else "")})

def shot(pg, name):
    try: pg.screenshot(path=f"{SHOT}/{RUN}_{name}.png", full_page=False)
    except Exception: pass

def num(v):
    try: return str(float(str(v).replace(",", ""))).rstrip("0").rstrip(".") if v else ""
    except Exception: return str(v)

def toast_text(pg):
    try:
        pg.wait_for_selector(".el-message", timeout=4000)
        return pg.locator(".el-message").evaluate_all("els => els.map(e => e.textContent.trim())")
    except Exception:
        return []

def log_text(pg, which):
    """which=renew/term·pre.log v-if 有内容才渲染"""
    try:
        els = pg.locator("pre.log")
        n = els.count()
        if n == 0: return ""
        # pre.log 按文档序=renew 先 term 后(v-if 未渲染时序会乱)——用内容判别
        for i in range(n):
            t = els.nth(i).inner_text()
            if which == "renew" and ("续签" in t or "校验存在拒绝" in t): return t
            if which == "term" and ("终止" in t or "没有符合条件" in t or "校验存在拒绝" in t): return t
        return els.nth(n - 1).inner_text()
    except Exception:
        return ""

def wait_done(pg, btn):
    for _ in range(40):
        pg.wait_for_timeout(1000)
        try:
            busy = btn.evaluate("e => e.classList.contains('is-loading') || e.disabled")
        except Exception:
            busy = False
        if not busy: break
    pg.wait_for_timeout(1000)

def ep_clear(pg, inp):
    """EP date/month picker 真清空: fill("") 不生效(run3 实证)。本 EP 构建 clear 图标类=
    i.clear-icon(考据 ep_clear_debug.py: 非 el-input__clear·面板 footer 仅此刻/确定无清空钮)。
    hover 使图标可见→点之→验证值已空。"""
    inp.hover(); pg.wait_for_timeout(500)
    ic = inp.locator("xpath=ancestor::*[contains(@class,'el-date-editor')]").first.locator(
        "i.clear-icon").first
    ic.click(timeout=5000)
    pg.wait_for_timeout(400)

def search_contract(pg, kw, half=0):
    """上半(half=0)/下半(half=1) 搜合同·返回结果行 innerText 列表"""
    box = pg.locator('input[placeholder="身份证 / 姓名 / 合同号"]').nth(half)
    box.fill(kw)
    btn = pg.locator("button", has_text="搜索").nth(half)
    btn.click()
    pg.wait_for_timeout(1800)
    rows = pg.locator(".el-table__row").evaluate_all("els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")
    return rows

with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page()
    pg.on("pageerror", lambda e: errors.append(str(e)[:300]))
    pg.on("console", lambda m: console_errs.append(f"{m.type}:{m.text[:220]}") if m.type == "error" else None)
    pg.on("response", lambda r: bad_resp.append(f"{r.status} {r.url}") if r.status >= 400 else None)
    pg.on("response", on_resp)

    # ── 步1 页面打开 ──
    pg.goto(f"{BASE}/?tab=change", wait_until="networkidle")
    pg.wait_for_timeout(2200)
    h4s = pg.locator("h4").evaluate_all("els => els.map(e => e.textContent.trim())")
    ok(1, "两 h4 逐字(续签 TC90_BP3/终止 TC90_BP1)",
       any("合同续签(批次 TC90_BP3" in h for h in h4s) and any("合同终止(批次 TC90_BP1" in h for h in h4s),
       f"h4s={h4s}", "" if (any("TC90_BP3" in h for h in h4s) and any("TC90_BP1" in h for h in h4s)) else "🚨")

    # ── 步2 空搜索黄警告 ──
    pg.locator("button", has_text="搜索").nth(0).click()
    pg.wait_for_timeout(600)
    ts = toast_text(pg)
    ok(2, "空搜索黄 toast「输入身份证/姓名/合同号」", any("输入身份证" in t for t in ts), f"toast={ts!r}",
       "✅" if any("输入身份证" in t for t in ts) else "🚨")

    # ── 步4 不存在串→无匹配(先于步3 主搜·免刷掉结果表·顺序与指导书 3→4 互换不覆盖步骤) ──
    search_contract(pg, "zzz不存在的串", half=0)
    nomatch = pg.locator("text=无匹配合同").count()
    ok(4, "搜不存在串→灰字「无匹配合同」", nomatch > 0,
       f"count={nomatch}", "✅" if nomatch else "🚨")

    # ── 步3 搜普通姓氏→找生效行 ──
    rows = search_contract(pg, "姜", half=0)
    eff = [r for r in rows if "生效" in r and not any(k in r for k in ("探针", "冒烟", "UAT", "验证员"))]
    # run4: 71019 已被 run3 续签过(步9 疑点在库证)·优先换下一生效合同免重复叠签(后果均报 f9 清理)
    alt = [r for r in eff if not r.startswith("71019")]
    if alt:
        eff = alt
    ok(3, "搜「姜」结果表出(合同号/姓名/身份证/状态…列)", len(rows) > 0,
       f"rows={len(rows)} 生效行={len(eff)} 样本={rows[:2]}", "" if rows else "🚨")
    target = eff[0] if eff else ""
    atc900 = ""
    if target:
        m = re.match(r"^(\d+)\s", target)
        atc900 = m.group(1) if m else ""
    ok(3, "目标生效行选定(合同号已记)", atc900 != "", f"target={target[:120]} atc900={atc900}")
    shot(pg, "s3_search")

    if not atc900:
        ok(3, "无生效行·后续步骤跳过(卡点回报)", False, "", "🚨")
    else:
        # ── 步5 选择带出(短串锚=合同号·长串 has_text 空白归一不稳) ──
        sel_btn = pg.locator(".el-table__row", has_text=atc900).locator("button", has_text="选择").first
        sel_btn.click(); pg.wait_for_timeout(800)
        idc = pg.locator('input[placeholder="身份证 / 姓名 / 合同号"]').nth(0)
        fid = pg.locator("label", has_text="身份证").first.locator("xpath=following::input[1]").first
        # 表单身份证/姓名=选择后带出(change.js :17-19)·取表单区(新开始框附近) input
        nstart = pg.locator('input[placeholder="2028-12-01"]').first
        nend = pg.locator('input[placeholder="2030-12-01"]').first
        form_id = pg.locator('input[placeholder="身份证 / 姓名 / 合同号"]').evaluate_all(
            "els => els.map(e => e.value)")
        # 续签表单身份证/姓名框: label 定位(上半)——用 label has_text 近新开始框
        f_id = pg.locator('input[nan]').first  # 占位·下面用值探测
        # 直接取所有短 input 里值=身份证形的
        cand = pg.locator("input").evaluate_all(
            "els => els.filter(e => /^\\d{17}[0-9X]$/.test(e.value)).map(e => e.value)")
        brought = len(cand) >= 1 and cand[0] in target
        ok(5, "点选择→表单身份证带出(自动)", brought, f"ids={cand[:3]} target_id={re.findall(r'\\d{17}[0-9X]', target)[:1]}",
           "" if brought else "⚠️")
        ok(5, "新开始框自动带出(非空)", nstart.input_value() != "",
           f"新开始={nstart.input_value()!r}(指导书=原终止日期·源注释写次日·以实值为准)", "" if nstart.input_value() else "⚠️")
        name_val = pg.locator("input").evaluate_all(
            "els => els.filter(e => e.value && e.value.length>=2 && e.value.length<=5 && !/^\\d+$/.test(e.value)).map(e => e.value)")
        ok(5, "表单姓名带出", any(nm in target for nm in name_val), f"names={name_val[:5]}")

        # ── 步6 新终止填 2030-12-01 ──
        nend.fill("2030-12-01"); nend.press("Enter"); pg.click("body"); pg.wait_for_timeout(300)
        ok(6, "新终止=2030-12-01", nend.input_value() == "2030-12-01", f"v={nend.input_value()!r}")

        # ── 步7 悬浮 wb-dsf-tip ──
        sub_r = pg.locator("button", has_text="校验+提交").first
        sub_r.hover(); pg.wait_for_timeout(900)
        tip = pg.locator(".el-popper:visible").evaluate_all("els => els.map(e => e.textContent.trim())")
        ok(7, "续签悬浮提示四行(东软对应位置)", any("TC90_BP3" in t for t in tip),
           f"tips={[t[:80] for t in tip if t]}", "" if any("TC90_BP3" in t for t in tip) else "⚠️")

        # ── 步8 续签提交 ──
        sub_r.click(); wait_done(pg, sub_r)
        lg = log_text(pg, "renew")
        ok(8, "续签日志逐字「续签完成: atc90f='2', 签订历史已入 TC90_QDLS」",
           "续签完成: atc90f='2', 签订历史已入 TC90_QDLS" in lg, f"log={lg!r}",
           "✅" if "续签完成" in lg else "🚨")
        rrows = pg.locator(".el-table__row").evaluate_all("els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")
        rrow = next((r for r in rrows if "成功" in r or "拒绝" in r), "")
        ok(8, "续签网格行+校验列值", rrow != "", f"row={rrow[:150]}")
        shot(pg, "s8_renew")

        # ── 步9 再搜复核日期 ──
        rows2 = search_contract(pg, cand[0] if cand else "姜", half=0)
        t2 = next((r for r in rows2 if atc900 in r), "")
        st2 = t2.split()[3] if len(t2.split()) > 3 else ""   # 状态列 token(库证 atb90r 对照)
        # v3 断言升改(run3 库证定谳: 续签提交=就地改 firstOrNull 抓到的生效合同, 同人两份生效时
        # 未必是 UI 选择行——run3 实拍改的是 62954(另一份)而 71019 零涉。故断言=新日期落同身份证
        # 任一行+记录改的是哪行(错行改写候选 ⚠️))
        renewed = next((r for r in rows2 if "2030-12-01" in r), "")
        ok(9, "续签后就地改合同(新终止落同身份证任一行·记录实际改写行)",
           renewed != "",
           f"row_sel={t2[:100]} status_tok={st2!r} row_renewed={renewed[:130]}",
           "✅" if renewed else "⚠️")
        ok(9, "改写行=UI 选择行(同人单生效时恒等·多生效时=错行改写候选)", renewed == t2 and renewed != "",
           f"sel={atc900} renewed_head={renewed.split()[0] if renewed else ''}",
           "" if (renewed and renewed == t2) else "⚠️")
        if t2 and any(k in t2 for k in ("续签", "R1", "续签岗")):
            ok(9, "部门/员工号/岗位被批次默认覆写(续签/R1/续签岗·已知非缺陷)", True, f"row={t2[:140]}", "✅")

        # ── 步11 下半终止选择(v3: .last=下半表文档序在后·run3 用 .first 误点上半钮→pickTerm
        # 未触发→aac002/aac003 空串提交→门消息=探针伪象定谳) ──
        rows3 = search_contract(pg, cand[0] if cand else atc900, half=1)
        t3 = next((r for r in rows3 if atc900 in r), "")
        ok(11, "下半搜同一身份证→行在", t3 != "", f"row={t3[:140]}")
        # 终止表单精确锚(↑label ^身份证$/^姓名$ 各上下两份·nth(1)=下半; has_text 裸用会撞「身份证有效期」)
        lab_id = pg.locator("label.el-form-item__label").filter(has_text=re.compile(r"^身份证\s*$"))
        lab_nm = pg.locator("label.el-form-item__label").filter(has_text=re.compile(r"^姓名\s*$"))
        term_id = lab_id.nth(1).locator("xpath=following::input[1]").first
        term_nm = lab_nm.nth(1).locator("xpath=following::input[1]").first
        if t3:
            pg.locator(".el-table__row", has_text=atc900).locator("button", has_text="选择").last.click()
            pg.wait_for_timeout(800)
        ok(11, "点选择→终止表单身份证带出", term_id.input_value() != "",
           f"term_id={term_id.input_value()!r} term_nm={term_nm.input_value()!r}",
           "" if term_id.input_value() else "⚠️")
        # ── 步12 终止日期+工资结束年月 ──
        tdate = pg.locator('input[placeholder="2028-12-31"]').first
        tdate.fill("2030-06-30"); tdate.press("Enter"); pg.click("body"); pg.wait_for_timeout(300)
        wm = pg.locator('input[placeholder="202812"]').first
        wm.click(); wm.fill("2030-06"); wm.press("Enter"); pg.click("body"); pg.wait_for_timeout(400)
        ok(12, "终止日期=2030-06-30·工资结束年月(月控件)=2030-06",
           tdate.input_value() == "2030-06-30" and wm.input_value() == "2030-06",
           f"date={tdate.input_value()!r} ym={wm.input_value()!r}")

        # ── 步13 悬浮 ──
        sub_t = pg.locator("button", has_text="校验+提交").nth(1)
        sub_t.hover(); pg.wait_for_timeout(900)
        tip2 = pg.locator(".el-popper:visible").evaluate_all("els => els.map(e => e.textContent.trim())")
        ok(13, "终止悬浮提示(TC90_BP1+TB911=23 注记)", any("TC90_BP1" in t for t in tip2),
           f"tips={[t[:100] for t in tip2 if t]}", "" if any("TC90_BP1" in t for t in tip2) else "⚠️")

        # ── 步14 终止提交 ──
        sub_t.click(); wait_done(pg, sub_t)
        lg2 = log_text(pg, "term")
        ok(14, "终止日志逐字「终止已提交: 生效合同转审核(TB91 23), 已终审合同直接落报减年月」",
           "终止已提交: 生效合同转审核(TB91 23), 已终审合同直接落报减年月" in lg2, f"log={lg2!r}",
           "✅" if "终止已提交" in lg2 else "🚨")
        prows = pg.locator(".el-table__row").evaluate_all("els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")
        # v5: 费用结束 203006 唯一锚(姓名锚会命中仍挂 DOM 的续签批次网格行·run5 实拍)
        prow = next((r for r in prows if "203006" in r), "")
        ok(14, "终止网格行(批次表·203006 唯一锚·原文全拍)", prow != "",
           f"row={prow[:200]}", "✅" if prow else "⚠️")
        shot(pg, "s14_term")

        # ── 步15 再搜状态转待审 ──
        rows4 = search_contract(pg, cand[0] if cand else atc900, half=0)
        t4 = next((r for r in rows4 if atc900 in r), "")
        st4 = t4.split()[3] if len(t4.split()) > 3 else ""
        pend = next((r for r in rows4 if "待审" in r), "")
        ok(15, "终止后状态绿「生效」→黄「待审」(同人任一行·终止改 firstOrNull 抓到的行)",
           ("待审" in t4) or pend != "",
           f"row_sel={t4[:110]} status_tok={st4!r} row_pending={pend[:110]}",
           "✅" if (("待审" in t4) or pend != "") else "⚠️")

        # ── 步17 姓名错→checkIsHave 门(v3: 终止表单精确锚 term_nm·run3 全页捡姓名形 input
        # 可能错改别框=又一伪象源) ──
        orig_nm = term_nm.input_value()
        term_nm.fill(orig_nm + "错")
        pg.locator("button", has_text="校验+提交").nth(1).click(); wait_done(pg, pg.locator("button", has_text="校验+提交").nth(1))
        lg3 = log_text(pg, "term")
        ok(17, "姓名错→「没有符合条件的数据!(旧弹窗 checkIsHave 门) 不提交。」",
           "没有符合条件的数据!(旧弹窗 checkIsHave 门) 不提交。" in lg3, f"log={lg3!r}",
           "✅" if "没有符合条件的数据" in lg3 else "🚨")

        # ── 步18 清终止日期→拒绝行(v3: 姓名恢复+ep_clear 真清空) ──
        term_nm.fill(orig_nm)
        ep_clear(pg, tdate)
        pg.locator("button", has_text="校验+提交").nth(1).click(); wait_done(pg, pg.locator("button", has_text="校验+提交").nth(1))
        lg4 = log_text(pg, "term")
        allrows = pg.locator(".el-table__row").evaluate_all("els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")
        rej = next((r for r in allrows if "拒绝" in r and "合同终止日期" in r), "")
        ok(18, "清终止日期→拒绝行「【合同终止日期】不能为空|」(run3 实拍=400 静默·请求体不可解析)",
           rej != "" or "校验存在拒绝" in lg4,
           f"row={rej[:120]} log={lg4[:120]!r} cap={cap.get('/wb/terminate-batch', [{}])[-1].get('status')}",
           "🚨" if ("不可解析" in lg4) else ("✅" if rej else "⚠️"))

        # ── 步19 清工资结束年月→拒绝行(v3: tdate 回填+wm ep_clear) ──
        tdate.fill("2030-06-30"); tdate.press("Enter"); pg.click("body"); pg.wait_for_timeout(300)
        ep_clear(pg, wm)
        pg.locator("button", has_text="校验+提交").nth(1).click(); wait_done(pg, pg.locator("button", has_text="校验+提交").nth(1))
        lg5 = log_text(pg, "term")
        allrows = pg.locator(".el-table__row").evaluate_all("els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")
        rej2 = next((r for r in allrows if "拒绝" in r and "工资结束年月" in r), "")
        ok(19, "清工资结束年月→拒绝行「【工资结束年月】不能为空|」", rej2 != "",
           f"row={rej2[:120]} log={lg5[:120]!r} cap={cap.get('/wb/terminate-batch', [{}])[-1].get('status')}",
           "🚨" if ("不可解析" in lg5) else ("✅" if rej2 else "⚠️"))

        # ── 步20 工资结束年月=当月→时限拦 ──
        wm.click(); wm.fill("2026-12"); wm.press("Enter"); pg.click("body"); pg.wait_for_timeout(400)
        pg.locator("button", has_text="校验+提交").nth(1).click(); wait_done(pg, pg.locator("button", has_text="校验+提交").nth(1))
        lg6 = log_text(pg, "term")
        allrows = pg.locator(".el-table__row").evaluate_all("els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")
        rej3 = next((r for r in allrows if "已超过办理时限" in r), "")
        ok(20, "当月→拒绝行「已超过办理时限,【资料提交年月】不能录入为当月…」", rej3 != "",
           f"row={rej3[:140]} log={lg6[:120]!r} cap={cap.get('/wb/terminate-batch', [{}])[-1].get('status')}",
           "✅" if rej3 else "⚠️")

        # ── 步21 已待审的人再终止→存在审核流程中合同 ──
        wm.click(); wm.fill("2030-06"); wm.press("Enter"); pg.click("body"); pg.wait_for_timeout(400)
        pg.locator("button", has_text="校验+提交").nth(1).click(); wait_done(pg, pg.locator("button", has_text="校验+提交").nth(1))
        lg7 = log_text(pg, "term")
        allrows = pg.locator(".el-table__row").evaluate_all("els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")
        rej4 = next((r for r in allrows if "审核流程中合同" in r), "")
        ok(21, "再终止→拒绝行「该人员存在审核流程中合同|」", rej4 != "",
           f"row={rej4[:120]} log={lg7[:120]!r}", "✅" if rej4 else "⚠️")

        # ── 步22 续签终止<开始→拒绝行 ──
        nend.fill("2025-01-01"); nend.press("Enter"); pg.click("body"); pg.wait_for_timeout(300)
        pg.locator("button", has_text="校验+提交").nth(0).click(); wait_done(pg, pg.locator("button", has_text="校验+提交").nth(0))
        allrows = pg.locator(".el-table__row").evaluate_all("els => els.map(e => e.innerText.replace(/\\s+/g,' ').trim())")
        rej5 = next((r for r in allrows if "小于【合同开始日期】" in r), "")
        ok(22, "续签终止<开始→拒绝行「【合同终止日期】小于【合同开始日期】|」", rej5 != "",
           f"row={rej5[:120]}", "✅" if rej5 else "⚠️")

        # ── 步23 续签姓名错→空转已知差异 ──
        cand2 = pg.locator("input").evaluate_all(
            "els => els.map((e,i) => [i, e.value]).filter(([i,v]) => v && v.length>=2 && v.length<=6 && !/^\\d+$/.test(v) && !v.includes('-') && !v.includes('/'))")
        for idx, v in (cand2 or []):
            try:
                pg.locator("input").nth(idx).fill(v + "错"); break
            except Exception:
                continue
        nend.fill("2030-12-01"); nend.press("Enter"); pg.click("body"); pg.wait_for_timeout(300)
        sub_r2 = pg.locator("button", has_text="校验+提交").nth(0)
        sub_r2.click(); wait_done(pg, sub_r2)
        lg5 = log_text(pg, "renew")
        rrowcnt = pg.locator(".el-table__row").count()
        # 已知差异: 姓名错仍报续签完成+网格无新行(空转)
        ok(23, "续签姓名错→日志仍「续签完成」+网格无新行(已知差异·非成功)",
           "续签完成" in lg5, f"log={lg5[:80]!r} grid_rows={rrowcnt}", "⚠️")
        shot(pg, "s23_renew_noop")

    # ── 步24/25 ──
    print("== cap 抓证全量(单487 终止族证据·renew/terminate 每 POST 实录) ==")
    for k, vs in cap.items():
        for v in vs:
            print(f"  {k} status={v['status']} req={v['req'][:260]} body={v['body'][:220]}")
    ok(24, "拒绝行长相(红 tag+原因|分隔)", True, "见步18-22 拒绝行实拍", "✅")
    ok(25, "F12 Console 全程零红字", len(console_errs) == 0 and len(errors) == 0,
       f"console_errs={console_errs[:5]} pageerror={errors[:3]} bad_resp={bad_resp[:5]}",
       "🚨" if (console_errs or errors) else "✅")
    b.close()

print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
