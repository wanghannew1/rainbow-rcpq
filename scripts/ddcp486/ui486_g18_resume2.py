#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g18_resume2.py — g18 resume 余腿三件: ①步2 查询先行(前两轮 find_row=-1→nth(-1)
点到末行课)→步3 正行回显 ②步5 正行(151)保存=500 缺陷复现第二现(根因已锚 AzCases.applyRow
:500 LocalDate.parse('')——aab00b/aab00c 空串日期域·前端表单 NULL→'' 直传·@Transactional
回滚零写·app115.log:25659 堆栈在档)→6/7 门在正行复验+步10 ③步16 读锚 last-match 修
(azaa 单位编号 form-item 仅 1 个 nth(1) 越界课)。步34 已成功(失败=解析键 rows→实为
changeJbxx.aac001=10000004 synced:2)不再重腿·postrun 库证+ac01 五补齐域 SQL 复原。
用法: [BASE] [RUN]"""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui486_gb import *   # noqa
from ui486_gb import _root

init_args("g18_resume2")
from playwright.sync_api import sync_playwright

RESULT = {}
def fi(pg, scope, label):
    return scope.locator(".el-form-item:has(.el-form-item__label:text-is('" + label + "'))")
def finp(pg, scope, label):
    return fi(pg, scope, label).nth(0).locator("input").first
def fform_inp(pg, scope, label):
    """表单域 input=同名 form-item 的最后一个(查询区在前·27 域表单在后)"""
    items = fi(pg, scope, label)
    return items.nth(items.count() - 1).locator("input").first
def fpick(pg, scope, label, tries=3):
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

n500_0 = len(bad_resp)
with sync_playwright() as pw:
    b, pg = launch(pw)
    wire(pg)
    goto(pg, "unitfile", 3800)
    pz = pg.locator("[id='pane-azab']")
    pg.wait_for_timeout(2500)

    # ═══ 步2→3 正行 ═══
    finp(pg, pz, "单位名称").fill("国际交流")
    pg.wait_for_timeout(300)
    toast_after(pg, lambda: btn(pg, "查询", scope=pz).click(), w=5000)
    pg.wait_for_timeout(1500)
    i = find_row(pg, "国际交流服务中心", scope=pz)
    mouse_park(pg)
    pz.locator(".el-table__row").nth(i).locator("td").nth(1).click()
    pg.wait_for_timeout(1300)
    aab004_v = fform_inp(pg, pz, "单位名称").input_value()
    aab00a_v = fform_inp(pg, pz, "单位编号").input_value()
    ok(3, "步3 点行 151 27 域回显(last-match 锚·单位名称=151 名·编号原空)",
       i >= 0 and "（减员）吉林大学国际交流服务中心" in aab004_v and aab00a_v == "",
       f"row_idx={i} aab004={aab004_v!r} aab00a={aab00a_v!r}")
    # ═══ 步5 缺陷复现(151 正行·写腿=500 回滚零写已库证) ═══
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
    finp(pg, pz, "单位编号").fill("151")
    finp(pg, pz, "地址").fill("长春市南关区测试路1号")
    pg.wait_for_timeout(400)
    status = ""
    try:
        with pg.expect_response(lambda r: "ab01Store-save" in r.url, timeout=12000) as ri5:
            ts5 = toast_after(pg, lambda: btn(pg, "保存", scope=pz).click(), w=8000)
        status = str(ri5.value.status)
    except Exception as e:
        status = f"EXC {type(e).__name__}"
    ok(5, "步5 五必录齐+地址改→保存【🚨缺陷实锤·复现第二现】「保存失败: Internal Server Error」HTTP 500——根因 AzCases.applyRow(AzCases.kt:500) LocalDate.parse('') 空串炸(aab00b/aab00c 统一社会信用代码起止时间 NULL→前端表单 '' 直传·v==null 分支不接 ''·:110 auditUnitUpdate 全单位必现·@Transactional 回滚=零写·app115.log:25659 堆栈+postrun 库证零写)。指导书步5「变更已保存」不达=移植走样缺陷候选(旧 ab01Store save 空串日期=null 语义)",
       n_r > 0 and n_p > 0 and n_e > 0 and status == "500" and any("保存失败" in t for t in ts5),
       f"三下拉项={n_r}/{n_p}/{n_e} http_status={status} toasts={ts5}")
    RESULT["S5_500"] = {"status": status, "toasts": ts5}
    nr5 = len(bad_resp)
    ts6 = toast_after(pg, lambda: (fform_inp(pg, pz, "单位编号").fill("ab1"), btn(pg, "保存", scope=pz).click()), w=4000)
    ok(6, "步6 正行: 编号非数字 ab1→拦「输入不合法，请核查!」(前端门零请求)", any("输入不合法，请核查" in t for t in ts6), f"toasts={ts6}")
    fform_inp(pg, pz, "单位编号").fill("151")
    pg.wait_for_timeout(300)
    ts7 = toast_after(pg, lambda: (fform_inp(pg, pz, "单位编号").fill("21"), pg.wait_for_timeout(400), btn(pg, "保存", scope=pz).click()), w=8000)
    ok(7, "步7 正行: 编号改别家 21→拦「【单位编号】不能重复！」(dup 等值查 200)", any("【单位编号】不能重复" in t for t in ts7), f"toasts={ts7}")
    fform_inp(pg, pz, "单位编号").fill("151")
    pg.wait_for_timeout(300)
    addr_after = fform_inp(pg, pz, "地址").input_value()
    btn(pg, "清屏", scope=pz).click()
    pg.wait_for_timeout(700)
    addr_c = fform_inp(pg, pz, "地址").input_value()
    code_c = fform_inp(pg, pz, "单位编号").input_value()
    rt10 = rows_txt(pg, scope=pz)
    ok(10, "步10 清屏→表单域清空·网格不动(151 仍在)",
       addr_c == "" and code_c == "" and addr_after == "长春市南关区测试路1号" and any("国际交流服务中心" in t for t in rt10),
       f"addr_after={addr_after!r} addr清={addr_c!r} 编号清={code_c!r} rows={len(rt10)}")

    # ═══ azaa 步16 (12-15 resume run1 已绿) ═══
    try:
        tab_click(pg, "单位维护")
        pa = pg.locator("[id='pane-azaa']")
        pg.wait_for_timeout(2200)
        finp(pg, pa, "单位名称").fill("国际交流")
        pg.wait_for_timeout(300)
        toast_after(pg, lambda: btn(pg, "查询", scope=pa).click(), w=5000)
        pg.wait_for_timeout(1500)
        j = find_row(pg, "国际交流服务中心", scope=pa)
        mouse_park(pg)
        pa.locator(".el-table__row").nth(j).locator("td").nth(1).click()
        pg.wait_for_timeout(1500)
        btn(pg, "新增单位信息", scope=pa).click()
        pg.wait_for_timeout(2000)
        new004 = fform_inp(pg, pa, "单位名称").input_value()
        new00a = fform_inp(pg, pa, "单位编号").input_value()
        ok(16, "步16 选行后新增=单位编号自动生成+名称预填「新增未保存单位信息」(保存禁用无法落库=指导书 ⚠·根结点拦=平铺面不可达 kanA D6·last-match 读锚)",
           new004 == "新增未保存单位信息" and new00a != "" and new00a != "151",
           f"aab004={new004!r} aab00a自动={new00a!r}")
        RESULT["S16_autogen"] = new00a
    except Exception as e:
        ok(16, "步16 新增预填", False, f"EXC {type(e).__name__}: {e}", "🚨")
        cleanup_overlays(pg)

    shot(pg, "g18_resume2_final")
    ok(37, "步37 resume2 零红字(白名单=步5 缺陷复现腿 500·其余 pageerror/console.error/4xx5xx 零)",
       not errors and len(bad_resp) == nr5 and all("ab01Store-save" in u for u in bad_resp[nr5:]),
       f"errs={len(errors)} http新增={len(bad_resp)-nr5} 全为save500={all('ab01Store-save' in u for u in bad_resp[nr5:])}")
    b.close()

with open(f"{WORK}/G18_RESUME2_RESULT.json", "w", encoding="utf-8") as f:
    json.dump(RESULT, f, ensure_ascii=False, indent=1)
summary_extra()
print("== G18_RESUME2_RESULT ==", json.dumps(RESULT, ensure_ascii=False))
exit_code()
