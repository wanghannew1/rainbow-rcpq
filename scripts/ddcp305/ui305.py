# -*- coding: utf-8 -*-
"""ui305.py — 单305 df 整腿 UI 级复验(playwright·勘B 数字当场 tee)。
链路: ?tab=query&sub=df → 门A(无选中新增细项)→ 主行点击带出明细 → 勘A修复实证(行点击=编辑态激活)
     → 新增细项(重名门 UI 弹+清值)→ UI 保存持久化#1(aa81>1e7) → 弹窗重名门 UI 弹 → UI 保存持久化#2(aa80>1e7)
     → 关弹窗主面重查 → wb-dsf-tip 悬浮 → S 清场(1e7 键域)+SWEEP+守恒。console 零 pageerror 全程断言。
"""
import json, os, pathlib, subprocess
from playwright.sync_api import sync_playwright

OUT = pathlib.Path("/home/ubuntu/github/rainbow-rcpq/work/ddcp305")
S, errs = {}, []

def psql(sql):
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "rainbow_rcpq",
                        "-t", "-A", "-c", sql], capture_output=True, text=True, timeout=60,
                       env={**os.environ, "PGPASSWORD": "rcpq_dev"})
    return r.stdout.strip() + (("\nERR:" + r.stderr.strip()[:200]) if r.stderr.strip() else "")

def toast(pg, txt, tag, ok=True):
    try:
        pg.wait_for_selector(f".el-message:has-text('{txt}')", timeout=6000)
        S[tag] = True
    except Exception:
        S[tag] = False

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(viewport={"width": 1600, "height": 950})
    pg = ctx.new_page()
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:200]))
    # S0 重入兜底(1e7 键域·aa81 双域=API 夹具挂 aaa800/UI 夹具挂真主行仅 pk 入 1e7 域)
    print("[S0]", psql("DELETE FROM aa81 WHERE aaa800>10000000 OR aaa810>10000000"),
          psql("DELETE FROM aa80 WHERE aaa800>10000000"), sep=" | ")
    BASE = {"aa80": psql("SELECT count(*) FROM aa80"), "aa81": psql("SELECT count(*) FROM aa81")}

    pg.goto("http://localhost:8080/?tab=query&sub=df", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(2500)
    S["loaded"] = True
    S["tips_on_df"] = pg.locator("wb-dsf-tip").count()  # 工具栏 4(弹窗 1 待开窗后挂载)
    # 主面首行=通用模板（勿删）(sort aaa802 desc UI 级实证)
    master_rows = pg.locator(".el-table:has(th:has-text('aaa801')) .el-table__row")
    S["master_rows"] = master_rows.count()
    S["first_is_def"] = "通用模板（勿删）" in (master_rows.first.inner_text() or "")
    # 门A: 无选中点新增工资细项
    pg.get_by_role("button", name="新增工资细项").click()
    toast(pg, "请先选择工资模板信息!", "gate_no_sel")
    pg.wait_for_timeout(300)
    # 主行点击带出明细(旧 doCheckSelect :187-:194)
    master_rows.first.click()
    pg.wait_for_timeout(1500)
    S["kv_sel"] = "aaa800=1034" in (pg.locator("div.kv").filter(has_text="工资细项信息").first.inner_text() or "")
    det_rows = pg.locator(".el-table:has(th:has-text('aaa902')) .el-table__row")
    S["det_rows"] = det_rows.count()          # 通用模板明细 34 行·每页 10
    S["det_total_kv"] = pg.locator(".wb-pager-hint").filter(has_text="aaa901").count() > 0
    # 勘A 修复实证: 行点击=编辑态激活(input 渲染)
    det_rows.first.click()
    pg.wait_for_timeout(600)
    S["edit_activated"] = det_rows.first.locator("input").count() > 0
    # 新增工资细项(有选中·尾行追加编辑态)
    pg.get_by_role("button", name="新增工资细项").click()
    pg.wait_for_timeout(500)
    last = det_rows.last
    S["new_row_inputs"] = last.locator("input[placeholder='码值(1-12)']").count() > 0 \
        and last.locator("input[placeholder='细项名称']").count() > 0
    # aaa902 重名门 UI 弹+清值(取存量真名炮制)
    dup = psql("SELECT aaa902 FROM aa81 WHERE aaa800=1034 ORDER BY aaa901 LIMIT 1").splitlines()[0]
    last.locator("input[placeholder='细项名称']").fill(dup)
    last.locator("input[placeholder='细项名称']").press("Tab")
    toast(pg, "该细项名称已经存在，不允许重复。", "gate_dup_aaa902")
    pg.wait_for_timeout(400)
    S["dup_cleared"] = last.locator("input[placeholder='细项名称']").input_value() == ""
    # 回填合法值+码值+冻结标记→UI 保存(持久化#1)
    last.locator("input[placeholder='细项名称']").fill("UAT_305UI细项")
    last.locator("input[placeholder='码值(1-12)']").fill("13")
    last.locator(".el-select").click()
    pg.wait_for_timeout(400)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").filter(has_text="0").first.click()
    pg.wait_for_timeout(300)
    pg.get_by_role("button", name="保存").click()
    toast(pg, "保存成功!", "ui_save_detail")
    pg.wait_for_timeout(1200)
    k81 = psql("SELECT max(aaa810) FROM aa81 WHERE aaa800=1034 AND aaa810>10000000")  # run4 课: 谓词 aaa800>1e7 系自相矛盾笔误(UI 明细挂真主行·pk 才是发号域)
    S["persist_detail"] = k81 and int(k81 or 0) > 10000000 and \
        psql(f"SELECT aaa901||'|'||acb208||'|'||aaa902 FROM aa81 WHERE aaa810={k81}") == "13|0|UAT_305UI细项"
    S["detail_k"] = k81
    # 弹窗链: 新增模板→重名门→合法保存(持久化#2)
    pg.get_by_role("button", name="新增模板").click()
    pg.wait_for_timeout(800)
    dlg = pg.locator(".el-dialog").filter(has_text="工资模板维护").first
    S["dialog_open"] = dlg.is_visible()
    S["tips_with_dlg"] = pg.locator("wb-dsf-tip").count()  # el-tooltip 不留标签=0 形制如实记
    dlg.locator("input[placeholder='模板名称']").fill("通用模板（勿删）")
    dlg.get_by_role("button", name="保存").click()
    toast(pg, "[是否默认模板]校验未通过", "gate_req_aaa802")  # run4 课: 必录门先于重名门(aaa802 未填)
    pg.wait_for_timeout(300)
    dlg.locator(".el-select").click()
    pg.wait_for_timeout(400)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").filter(has_text="0").first.click()
    pg.wait_for_timeout(300)
    dlg.get_by_role("button", name="保存").click()
    toast(pg, "【模板名称】不能重复!", "gate_dup_aaa801")
    pg.wait_for_timeout(300)
    dlg.locator("input[placeholder='模板名称']").fill("UAT_305UI模板")
    dlg.get_by_role("button", name="保存").click()
    toast(pg, "保存成功!", "ui_save_dlg")
    pg.wait_for_timeout(1000)
    k80 = psql("SELECT max(aaa800) FROM aa80 WHERE aaa801='UAT_305UI模板' AND aaa800>10000000")
    S["persist_dlg"] = k80 and int(k80 or 0) > 10000000 and \
        psql(f"SELECT aaa802||'|'||aae019 FROM aa80 WHERE aaa800={k80}").startswith("0|")
    S["dlg_k"] = k80
    dlg.get_by_role("button", name="关闭", exact=True).click()  # run1 课: 头部 X aria-label 同名 strict 爆体
    pg.wait_for_timeout(1500)  # @closed→dfDlgClosed 主面重查
    S["after_close_master"] = pg.locator(".el-table:has(th:has-text('aaa801')) .el-table__row").count()
    # wb-dsf-tip 悬浮实证(run3 课: el-tooltip 只渲染 trigger·wb-dsf-tip 不留 DOM 标签→hover 按钮本体)
    pg.get_by_role("button", name="新增模板").hover()
    pg.wait_for_timeout(700)
    S["tip_float"] = pg.locator(".el-popper:visible").filter(has_text="东软系统对应位置").count() > 0
    S["console_errors"] = errs
    pg.screenshot(path=str(OUT / "ui305_df.png"), full_page=False)
    br.close()

# S9 终清+SWEEP+守恒(1e7 键域·aa81 双域同 S0)
CL = {"aa81": psql("DELETE FROM aa81 WHERE aaa800>10000000 OR aaa810>10000000"),
      "aa80": psql("DELETE FROM aa80 WHERE aaa800>10000000")}
S["cleanup"] = CL
S["sweep"] = {"aa80": psql("SELECT count(*) FROM aa80 WHERE aaa800>10000000"),
              "aa81": psql("SELECT count(*) FROM aa81 WHERE aaa800>10000000 OR aaa810>10000000")}
S["conserved"] = {"aa80": BASE["aa80"] + "->" + psql("SELECT count(*) FROM aa80"),
                  "aa81": BASE["aa81"] + "->" + psql("SELECT count(*) FROM aa81"),
                  "def_row": psql("SELECT aaa801||'|'||aaa802 FROM aa80 WHERE aaa800=1034")}

print(json.dumps(S, ensure_ascii=False, indent=1))
assertions = ["gate_no_sel", "edit_activated", "new_row_inputs", "gate_dup_aaa902", "dup_cleared",
              "ui_save_detail", "persist_detail", "dialog_open", "gate_req_aaa802", "gate_dup_aaa801",
              "ui_save_dlg", "persist_dlg", "tip_float", "kv_sel", "first_is_def"]
fails = [k for k in assertions if not S.get(k)]
fails += ["console"] if errs else []
print("=== ui305 汇总: %d/%d PASS ===" % (len(assertions) + (0 if errs else 1) - len(fails),
      len(assertions) + (0 if errs else 1)))
if fails:
    print("FAIL:", ", ".join(fails))
    raise SystemExit(1)
