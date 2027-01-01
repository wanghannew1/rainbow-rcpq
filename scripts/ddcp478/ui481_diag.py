#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui481_diag.py — 单481 UI 腿: 结算单元 7 码值域显示层翻译+参保年月开关联动+基数锁定跟随
(零保存零写·真存腿=probe478 校验链·本探针纯 UI 断言)。
腿: S0 /wb/settle-units 锚行真值(39039 multi·37192 空不译)
  D1 初态七域空 · D2 选 1785/39039 七域译值(atb935='1,2'→「增值税普通发票,增值税专用发票」
  连接形实拍·atb90ad 空=空不译) · D3 切单位 31 自动选 37192→开票类别空+险金发放=劳务派遣
  D4 参保联动 4 态(是→预填当月/否→清空/是→手改→否→清空→是→预填非手值/手选不被踩)+aaa407 同构
  D5 基数锁定(aaa301/aaa302 跟随合同工资+disabled·AAA303 手填可编辑)
  D6 aaa203 label「社保参保年月」+勘空·aae002 仍空 · D7 zero pageerror
用法: ui481_diag.py [BASE] [RUN]"""
import sys, json, re
from datetime import date
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
print(f"# BASE={BASE} run={RUN} script=ui481_diag.py")  # 532 恒行

d = date.today()
CURYM = str(d.year) + str(d.month).rjust(2, "0")   # 与 hire.js curYm 同公式
CURYM_DISP = CURYM[:4] + "-" + CURYM[4:]           # EP month picker input 显示形(YYYY-MM)

NP, NF = 0, 0
def ok(name, cond, extra=""):
    global NP, NF
    if cond: NP += 1; print(f"  PASS {name}" + (f" | {extra}" if extra else ""))
    else: NF += 1; print(f"  FAIL {name}" + (f" | {extra}" if extra else ""))

errors = []
def lab_input(pg, text, regex=None):
    # regex 锚形: 「退休三方协议类别 ATC90AJ」含「协议类别」子串错位(实拍课)——后缀锚定唯一形
    if regex is not None:
        return pg.locator("label").filter(has_text=re.compile(regex)).locator("xpath=following::input[1]").first
    return pg.locator("label", has_text=text).locator("xpath=following::input[1]").first

def pick_select(pg, label_text, filter_text=None, opt_text=None):
    lab = pg.locator("label", has_text=label_text).first
    sel = lab.locator("xpath=following::*[contains(@class,'el-select')][1]")
    sel.click(); pg.wait_for_timeout(500)
    if filter_text is not None:
        sel.locator("input").first.fill(filter_text)
        pg.wait_for_timeout(600)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=opt_text).first.click()
    pg.wait_for_timeout(500)


def lab_input_c(pg, code):
    # 单483: 带码框=span[title] 域码锚(唯一零撞·可见 label 已纯中文·码留 DOM title)
    return pg.locator(f'label:has(span[title="{code}"])').locator("xpath=following::input[1]").first

def lab_vis_c(pg, code):
    return pg.locator(f'label:has(span[title="{code}"])').first.is_visible()

def pick_select_c(pg, code, filter_text=None, opt_text=None):
    lab = pg.locator(f'label:has(span[title="{code}"])').first
    sel = lab.locator("xpath=following::*[contains(@class,'el-select')][1]")
    sel.click(); pg.wait_for_timeout(500)
    if filter_text is not None:
        sel.locator("input").first.fill(filter_text)
        pg.wait_for_timeout(600)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=opt_text).first.click()
    pg.wait_for_timeout(500)

with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page()
    __import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
    bauth.bpage(pg, BASE)  # 单585 改④: 登录腿(context 注 cookie·守卫开罐形)
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.goto(f"{BASE}/?tab=hire", wait_until="networkidle")
    pg.wait_for_timeout(1800)

    # S0 锚行真值腿(API 直拍 settle-units=服务端同源)
    try:
        rows = pg.evaluate("fetch('/wb/settle-units').then(r=>r.json())")
    except Exception as e:
        rows = []
    r39 = next((r for r in rows if str(r.get("atb930")) == "39039"), None)
    r19 = next((r for r in rows if str(r.get("atb930")) == "37192"), None)
    ok("S0 锚行真值(39039 atb935=1,2·37192 在册)", r39 is not None and r19 is not None
       and str(r39.get("atb935")) == "1,2",
       f"39039={json.dumps(r39, ensure_ascii=False)[:120]}·37192={'在' if r19 else '缺'}")

    # D1 初态七域空(atb930=null·settleInfo 全空)
    seven = [("协议类别", "ATB904"), ("是否提前开票", "ATB934"), ("开票类别", "ATB935"),
             ("结算方式", "ATB90AD"), ("代发工资", "ATB90Y"), ("代发情况", "ATB90AA"), ("险金发放情况", "ATB90AE")]
    d1vals = {c: lab_input_c(pg, c).input_value() for _, c in seven}
    ok("D1 初态七域空", all(v == "" for v in d1vals.values()), json.dumps(d1vals, ensure_ascii=False)[:160])

    # D2 选单位 1785 → 结算单元 39039 → 七域译值
    pick_select_c(pg, "ATB930", filter_text="39039", opt_text="39039")
    # 选结算单元会反填单位(watch aab001 onSettleChange 同权)——直接断言七域
    pg.wait_for_timeout(600)
    v904 = lab_input_c(pg, "ATB904").input_value()
    v934 = lab_input_c(pg, "ATB934").input_value()
    v935 = lab_input_c(pg, "ATB935").input_value()
    v9ad = lab_input_c(pg, "ATB90AD").input_value()
    v90y = lab_input_c(pg, "ATB90Y").input_value()
    v90a = lab_input_c(pg, "ATB90AA").input_value()
    v9ae = lab_input_c(pg, "ATB90AE").input_value()
    ok("D2a 协议类别 01→派遣", v904 == "派遣", f"got {v904!r}")
    ok("D2b 是否提前开票 01→是", v934 == "是", f"got {v934!r}")
    ok("D2c 开票类别 multi 1,2→连接译形", v935 == "增值税普通发票,增值税专用发票", f"got {v935!r}")
    ok("D2d 结算方式 空=空不译", v9ad == "", f"got {v9ad!r}")
    ok("D2e 是否代发工资 1→是", v90y == "是", f"got {v90y!r}")
    ok("D2f 代发情况 01→当月发当月工资", v90a == "当月发当月工资", f"got {v90a!r}")
    ok("D2g 险金发放情况 02→人才派遣", v9ae == "人才派遣", f"got {v9ae!r}")

    # D3 切单位 31(watch→atb930 失配清→唯一 37192 自动选中→7 域=37192 值)
    lab31 = pg.locator("label").filter(has_text=re.compile(r"^单位$")).first
    sel31 = lab31.locator("xpath=following::*[contains(@class,'el-select')][1]")
    sel31.click(); pg.wait_for_timeout(500)
    sel31.locator("input").first.fill("31"); pg.wait_for_timeout(600)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="长春铁路运输检察院").first.click()
    pg.wait_for_timeout(800)
    pg.wait_for_timeout(800)
    v935b = lab_input_c(pg, "ATB935").input_value()
    v9aeb = lab_input_c(pg, "ATB90AE").input_value()
    ok("D3 切换单位 37192: 开票类别空(空不译)+险金发放 01→劳务派遣",
       v935b == "" and v9aeb == "劳务派遣", f"935={v935b!r} 9ae={v9aeb!r}")

    # D4 参保开关联动 4 态(补令①)——EP month picker input 显示形=YYYY-MM(v-model 仍 YYYYMM
    # ·payload 形由 value-format 管·显示形断言不涉数据形)
    a603 = lab_input_c(pg, "AAA603")
    a503 = lab_input_c(pg, "AAA503")
    pick_select_c(pg, "AAA402", opt_text="1-是")
    pg.wait_for_timeout(400)
    ok("D4a aaa402=是→aaa603 预填当月", a603.input_value() == CURYM_DISP, f"got {a603.input_value()!r} cur={CURYM_DISP}")
    pick_select_c(pg, "AAA402", opt_text="0-否")
    pg.wait_for_timeout(400)
    ok("D4b aaa402=否→aaa603 清空", a603.input_value() == "", f"got {a603.input_value()!r}")
    pick_select_c(pg, "AAA402", opt_text="1-是")
    pg.wait_for_timeout(300)
    a603.fill("2026-01"); a603.press("Enter"); pg.wait_for_timeout(400)   # EP 手输 commit 形(format=YYYY-MM)
    ok("D4c 手改 aaa603=2026-01 回显", a603.input_value() == "2026-01", f"got {a603.input_value()!r}")
    pick_select_c(pg, "AAA402", opt_text="0-否")
    pg.wait_for_timeout(300)
    pick_select_c(pg, "AAA402", opt_text="1-是")
    pg.wait_for_timeout(400)
    ok("D4d 否清空→再是→预填当月(非手值)", a603.input_value() == CURYM_DISP,
       f"got {a603.input_value()!r} cur={CURYM_DISP}")
    a603.fill("2026-03"); a603.press("Enter"); pg.wait_for_timeout(400)   # 手选态(commit)
    pick_select_c(pg, "AAA402", opt_text="0-否")
    pg.wait_for_timeout(300)
    a603.fill("2026-03"); a603.press("Enter"); pg.wait_for_timeout(400)   # 否后手选再切是=不踩腿
    pick_select_c(pg, "AAA402", opt_text="1-是")
    pg.wait_for_timeout(400)
    ok("D4e 手选 2026-03 不被联动踩", a603.input_value() == "2026-03",
       f"got {a603.input_value()!r}")
    pick_select_c(pg, "AAA407", opt_text="1-是")
    pg.wait_for_timeout(400)
    ok("D4f aaa407=是→aaa503 预填当月(同构)", a503.input_value() == CURYM_DISP,
       f"got {a503.input_value()!r} cur={CURYM_DISP}")

    # D5 基数锁定跟随合同工资(补令③)
    a301 = lab_input_c(pg, "AAA301")
    a302 = lab_input_c(pg, "AAA302")
    a303 = lab_input_c(pg, "AAA303")
    v30x = a301.input_value() + "/" + a302.input_value()
    ok("D5a 初值跟随 atc905=6800", "6800" in v30x, f"got {v30x!r}")
    salary = lab_input(pg, "合同工资")
    salary.fill("7500"); pg.wait_for_timeout(600)
    v30x = a301.input_value() + "/" + a302.input_value()
    ok("D5b 改工资 7500→两域跟随", "7500" in v30x, f"got {v30x!r}")
    ok("D5c 两域 disabled 锁定", a301.is_disabled() and a302.is_disabled(),
       f"301 disabled={a301.is_disabled()} 302 disabled={a302.is_disabled()}")
    a303.fill("5000"); pg.wait_for_timeout(400)
    ok("D5d AAA303 公积金仍可编辑(手填真起效)", "5000" in a303.input_value(),
       f"got {a303.input_value()!r}")

    # D6 aaa203 勘误(补令②任务⑦)+aae002 仍空
    ok("D6a label 社保参保年月 可见(span title=AAA203)", lab_vis_c(pg, "AAA203"),
       f"旧锚=tc90_bpStore.ds.js :503 verbatim")
    ok("D6b aaa203 勘空", lab_input_c(pg, "AAA203").input_value() == "",
       f"got {lab_input_c(pg, 'AAA203').input_value()!r}")
    ok("D6c aae002 仍空(478 裁③维持)", lab_input(pg, "费用开始年月").input_value() == "",
       f"got {lab_input(pg, '费用开始年月').input_value()!r}")

    # S1 payload 真通路(route 拦截 abort·零写面): 页面态=单位31/协议58212(自动选)/结算单元37192
    # ·aaa603=202603(D4e 手选 commit)·aaa503=CURYM(D4f 联动)·工资7500→aaa301/302(D5b)·
    # aaa303=5000(D5d)·aaa203 勘空·aae002 空——断 v-model→payload 形真链(value-format YYYYMM)
    captured = []
    def _cap(route):
        try: captured.append(route.request.post_data_json)
        except Exception: captured.append(None)
        route.abort()
    pg.route("**/hire-batch", _cap)
    lab_input_c(pg, "AAC002").fill("110101199001150026")
    lab_input_c(pg, "AAC003").fill("单481探针")
    lab_input(pg, "联系电话").fill("13800138000")
    idf = lab_input(pg, "身份证有效期"); idf.fill("2035-12-31"); idf.press("Enter")
    lab_input(pg, "单位服务费").fill("150")
    pg.wait_for_timeout(400)
    pg.locator("button", has_text="生成批次").click()
    pg.wait_for_timeout(700)
    # 代发工资 confirm 门(37192 atb90y=1·bbb001 空·run() 弹窗)——确定=续存
    cbtn = pg.locator(".el-message-box button", has_text="确定")
    if cbtn.count() and cbtn.first.is_visible(): cbtn.first.click()
    pg.wait_for_timeout(1500)
    ok("S1a route 拦到 payload", len(captured) == 1 and captured[0],
       f"n={len(captured)} body={json.dumps(captured[0], ensure_ascii=False)[:120] if captured and captured[0] else '无'}")
    if captured and captured[0]:
        p = captured[0]
        ok("S1b aaa603=202603(v-model YYYYMM·手选 commit 真)", p.get("aaa603") == "202603",
           f"got {p.get('aaa603')!r}")
        ok("S1c aaa503=当月(联动预填)", p.get("aaa503") == CURYM, f"got {p.get('aaa503')!r} cur={CURYM}")
        ok("S1d aaa301/302=7500(锁定跟随)", str(p.get("aaa301")) == "7500" and str(p.get("aaa302")) == "7500",
           f"301={p.get('aaa301')!r} 302={p.get('aaa302')!r}")
        ok("S1e aaa303=5000(手填真起效)", str(p.get("aaa303")) == "5000", f"got {p.get('aaa303')!r}")
        ok("S1f aaa203 null(勘空)", p.get("aaa203") is None, f"got {p.get('aaa203')!r}")
        ok("S1g aae002 空串(单487 修形随动: wb data class 通道 null=400 断链病灶→'' 兜底·478 裁③勘空族=proc 通道 aaa203 等不涉·归属勘误)", p.get("aae002") == "", f"got {p.get('aae002')!r}")
        ok("S1h atb900/atb930 自动选链", str(p.get("atb930")) == "37192" and str(p.get("atb900")) == "58212",
           f"atb900={p.get('atb900')!r} atb930={p.get('atb930')!r}")
    ok("S1i zero pageerror(payload 腿后)", not errors, json.dumps(errors[:3], ensure_ascii=False))

    ok("D7 zero pageerror", not errors, json.dumps(errors[:3], ensure_ascii=False))
    b.close()

print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
