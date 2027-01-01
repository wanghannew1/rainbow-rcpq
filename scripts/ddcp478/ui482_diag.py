#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui482_diag.py — 单482 UI 腿: ②c 险金参保四簇重排+养老三域归组+AAA100 勘正+②d 折叠(补令①)
(零保存零写·481 全腿回归=布局刀零涉证)。
腿: L1 ②c 16 框四簇序逐框实拍(养老4/医保4/公积金5/组尾2+atc90za 勘微域维持=16 非单文15)
  L2 ② 18 框(三域不在②·AAA100 显示名=社保参保属地 AAA100·裸「参保属地」精确 label 零)
  R1 ②d 四态(补令②外层收起形: 默认整组收起▸/点开开关显五框隐/选是现形/是→否清空+隐藏)
  R1e 往返保值(收起→展开已录值不丢·v-show 非 v-if)
  L3 单483: 53 框码转悬浮(title 属性)——label 文本零码残留+53 码集唯一落 title+零动面(列头/折叠控件)
  S0 /wb/settle-units 锚行 · D1-D3 481 七域译值回归 · D4 联动 4 态 · D5 基数锁定 · D6 勘误三断
  S1 payload route 拦截(481 八断+新增 S1j atc90a* 五键 null=补令①payload 佐证) · D7 zero pageerror
label 锚恒形: 「参保属地」子串撞「医保参保属地」(f9 预警·探针课①前科)——本探针全用全串/后缀锚。
用法: ui482_diag.py [BASE] [RUN]"""
import sys, json, re
from datetime import date
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
print(f"# BASE={BASE} run={RUN} script=ui482_diag.py")

d = date.today()
CURYM = str(d.year) + str(d.month).rjust(2, "0")
CURYM_DISP = CURYM[:4] + "-" + CURYM[4:]

NP, NF = 0, 0
def ok(name, cond, extra=""):
    global NP, NF
    if cond: NP += 1; print(f"  PASS {name}" + (f" | {extra}" if extra else ""))
    else: NF += 1; print(f"  FAIL {name}" + (f" | {extra}" if extra else ""))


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

errors = []
def lab_input(pg, text, regex=None):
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

def page_labels(pg):
    # 单483: 每 label 拍「文本|码」复合串(码=label 内 span[title]·无码=纯文本)
    return pg.locator("label").evaluate_all(
        "els => els.map(e => { const s = e.querySelector('span[title]');"
        " return e.textContent.trim() + (s ? '|' + s.getAttribute('title') : ''); })")

# 单482 四簇契约序(含 atc90za 勘微域·16 框)
SEC2C = [
    "是否参加养老保险|AAA401", "社保参保属地|AAA100", "社保参保年月|AAA203", "养老基数|AAA301",
    "是否参加医疗保险|AAA402", "医保参保属地|AAA110", "医保参保年月|AAA603", "医保缴费基数|AAA302",
    "是否缴纳公积金|AAA407", "公积金参保属地|AAA120", "公积金参保年月|AAA503",
    "公积金缴费基数|AAA303", "默认公积金比例(%)|ATB90S",
    # 单538 随动勘正(512 恒行形·断言清单随刀面扩面过时非行为回归·2026-12-27):
    # 挂账12域 三行组 9 框插在公积金簇后组尾通用行前(hire.js ②c 组尾插·顺序=开关3→基数3→状态3)
    "是否参加失业保险|AAA403", "是否参加工伤保险|AAA404", "是否参加生育保险|AAA405",
    "失业缴费基数|AAA304", "工伤缴费基数|AAA305", "生育缴费基数|AAA306",
    "社保状态|ATC90P", "医保状态|ATC90PA", "公积金状态|ATC90W",
    "跨年缴费基数标识|ATC90R", "是否参加工会|ATC90ZB", "工会会费扣除|ATC90ZA",
]
SEC2_HEAD, SEC2_TAIL = "身份证|AAC002", "是否个人社保单位承担|ATB90C"
D5_HIDE = ["ATC90AJ", "ATC90AK", "ATC90AL", "ATC90AM", "ATC90AN"]

def slice_between(labels, head, tail):
    """[head..tail] 闭区间切片(head/tail 缺席=None)"""
    try:
        i, j = labels.index(head), labels.index(tail)
        return labels[i:j + 1] if j >= i else None
    except ValueError:
        return None

with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page()
    __import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
    bauth.bpage(pg, BASE)  # 单585 改④: 登录腿(context 注 cookie·守卫开罐形)
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.goto(f"{BASE}/?tab=hire", wait_until="networkidle")
    pg.wait_for_timeout(1800)

    # L1 ②c 四簇序(初始态实拍·DOM 序=视觉序)
    labels0 = page_labels(pg)
    s2c = slice_between(labels0, SEC2C[0], SEC2C[-1])
    ok("L1a ②c 簇序逐框(25 框·单538 扩 9=16+挂账12域三行组)", s2c == SEC2C,
       f"got={json.dumps(s2c, ensure_ascii=False)[:300]}")
    ok("L1b 养老簇 4 序(开关→属地→年月→基数·三域归组)", s2c is not None and s2c[:4] == SEC2C[:4],
       f"got={json.dumps(s2c[:4] if s2c else None, ensure_ascii=False)}")
    ok("L1c 医保簇 4 序", s2c is not None and s2c[4:8] == SEC2C[4:8],
       f"got={json.dumps(s2c[4:8] if s2c else None, ensure_ascii=False)}")
    ok("L1d 公积金簇 5 序", s2c is not None and s2c[8:13] == SEC2C[8:13],
       f"got={json.dumps(s2c[8:13] if s2c else None, ensure_ascii=False)}")
    ok("L1e 单538 扩 9+组尾 3(ATC90R→ATC90ZB→atc90za 维持·新 9 框组尾前)", s2c is not None and s2c[13:] == SEC2C[13:],
       f"got={json.dumps(s2c[13:] if s2c else None, ensure_ascii=False)}")

    # L2 ② 18 框+三域不在②+AAA100 显示名
    s2 = slice_between(labels0, SEC2_HEAD, SEC2_TAIL)
    gone = [k for k in ("AAA100", "AAA203", "AAA301") if s2 and any(t.endswith("|" + k) for t in s2)]
    ok("L2a ② 18 框+AAA100/203/301 不在②", s2 is not None and len(s2) == 18 and not gone,
       f"n={len(s2) if s2 else None} 残留={gone}")
    ok("L2b AAA100 显示名=社保参保属地+码在 title", "社保参保属地|AAA100" in labels0
       and not any(t.split("|")[0] == "参保属地" for t in labels0),
       f"裸「参保属地」存={any(t.split('|')[0] == '参保属地' for t in labels0)}")

    # L3 单483: 53 框码转悬浮——可见 label 纯中文(零码残留)+码全数落 DOM title 属性+零动面
    resid = [t.split("|")[0] for t in labels0 if re.search(r'\s[A-Za-z][A-Za-z0-9_]{2,}$', t.split("|")[0])]
    ok("L3a 全页 label 文本域码残留=0", not resid, f"残留={resid[:5]}")
    titles = pg.locator("label span[title]").evaluate_all("els => els.map(e => e.getAttribute('title'))")
    ok("L3b 带码 label 恰 65·码集唯一全落 title(单538 扩 12=53+新三行组9+②b2+②e1)", len(titles) == 65 and len(set(titles)) == 65,
       f"n={len(titles)} unique={len(set(titles))}")
    th_t = pg.locator(".el-table th span[title]").count()
    btn_in = pg.locator("button", has_text="退休三方协议").count()
    ok("L3c 零动面(列头零带码+折叠控件在)", th_t == 0 and btn_in == 1, f"th_titles={th_t} btn={btn_in}")

    # R1 ②d 四态(补令②外层收起形+补令①内层折叠·旧锚=doChangeAtc90ah tdba_cont.js :2337-2378)
    vis = lambda: [c for c in D5_HIDE if lab_vis_c(pg, c)]
    ah_vis = lambda: lab_vis_c(pg, "ATC90AH")
    rbtn = lambda: pg.locator("button", has_text="退休三方协议").first
    ok("R1a 默认整组收起(按钮▸+开关/五框全隐)", rbtn().inner_text().strip().startswith("▸")
       and not ah_vis() and not vis(), f"btn={rbtn().inner_text().strip()!r} ah={ah_vis()} 五框={vis()}")
    rbtn().click(); pg.wait_for_timeout(400)
    ok("R1b 点开→开关显+五框隐藏(开关空态)", rbtn().inner_text().strip().startswith("▾")
       and ah_vis() and not vis(), f"btn={rbtn().inner_text().strip()!r} ah={ah_vis()} 五框={vis()}")
    pick_select_c(pg, "ATC90AH", opt_text="1-是")
    pg.wait_for_timeout(400)
    ok("R1c 开关选是→五框现形", len(vis()) == 5, f"可见数={len(vis())}")
    aak = lab_input_c(pg, "ATC90AK"); aal = lab_input_c(pg, "ATC90AL")
    aan = lab_input_c(pg, "ATC90AN")
    aak.fill("2035-06-30"); aak.press("Enter"); pg.wait_for_timeout(300)
    aal.fill("2035-06-01"); aal.press("Enter"); pg.wait_for_timeout(300)
    aan.fill("300"); pg.wait_for_timeout(300)
    pick_select_c(pg, "ATC90AH", opt_text="0-否")
    pg.wait_for_timeout(400)
    ok("R1d 是→否→五框隐藏+ak/al/an 清空",
       not vis() and aak.input_value() == "" and aal.input_value() == "" and aan.input_value() == "",
       f"可见={vis()} ak={aak.input_value()!r} al={aal.input_value()!r} an={aan.input_value()!r}")

    # S0 锚行真值腿(481 回归)
    try:
        rows = pg.evaluate("fetch('/wb/settle-units').then(r=>r.json())")
    except Exception:
        rows = []
    r39 = next((r for r in rows if str(r.get("atb930")) == "39039"), None)
    r19 = next((r for r in rows if str(r.get("atb930")) == "37192"), None)
    ok("S0 锚行真值(39039 atb935=1,2·37192 在册)", r39 is not None and r19 is not None
       and str(r39.get("atb935")) == "1,2",
       f"39039={json.dumps(r39, ensure_ascii=False)[:120]}·37192={'在' if r19 else '缺'}")

    # D1 初态七域空
    seven = [("协议类别", "ATB904"), ("是否提前开票", "ATB934"), ("开票类别", "ATB935"),
             ("结算方式", "ATB90AD"), ("代发工资", "ATB90Y"), ("代发情况", "ATB90AA"), ("险金发放情况", "ATB90AE")]
    d1vals = {c: lab_input_c(pg, c).input_value() for _, c in seven}
    ok("D1 初态七域空", all(v == "" for v in d1vals.values()), json.dumps(d1vals, ensure_ascii=False)[:160])

    # D2 选结算单元 39039 → 七域译值
    pick_select_c(pg, "ATB930", filter_text="39039", opt_text="39039")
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

    # D3 切单位 31→37192 自动选
    lab31 = pg.locator("label").filter(has_text=re.compile(r"^单位$")).first
    sel31 = lab31.locator("xpath=following::*[contains(@class,'el-select')][1]")
    sel31.click(); pg.wait_for_timeout(500)
    sel31.locator("input").first.fill("31"); pg.wait_for_timeout(600)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="长春铁路运输检察院").first.click()
    pg.wait_for_timeout(800)
    v935b = lab_input_c(pg, "ATB935").input_value()
    v9aeb = lab_input_c(pg, "ATB90AE").input_value()
    ok("D3 切换单位 37192: 开票类别空(空不译)+险金发放 01→劳务派遣",
       v935b == "" and v9aeb == "劳务派遣", f"935={v935b!r} 9ae={v9aeb!r}")

    # D4 参保开关联动 4 态(481 回归=watch 与框位置无关性实证)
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
    a603.fill("2026-01"); a603.press("Enter"); pg.wait_for_timeout(400)
    ok("D4c 手改 aaa603=2026-01 回显", a603.input_value() == "2026-01", f"got {a603.input_value()!r}")
    pick_select_c(pg, "AAA402", opt_text="0-否")
    pg.wait_for_timeout(300)
    pick_select_c(pg, "AAA402", opt_text="1-是")
    pg.wait_for_timeout(400)
    ok("D4d 否清空→再是→预填当月(非手值)", a603.input_value() == CURYM_DISP,
       f"got {a603.input_value()!r} cur={CURYM_DISP}")
    a603.fill("2026-03"); a603.press("Enter"); pg.wait_for_timeout(400)
    pick_select_c(pg, "AAA402", opt_text="0-否")
    pg.wait_for_timeout(300)
    a603.fill("2026-03"); a603.press("Enter"); pg.wait_for_timeout(400)
    pick_select_c(pg, "AAA402", opt_text="1-是")
    pg.wait_for_timeout(400)
    ok("D4e 手选 2026-03 不被联动踩", a603.input_value() == "2026-03", f"got {a603.input_value()!r}")
    pick_select_c(pg, "AAA407", opt_text="1-是")
    pg.wait_for_timeout(400)
    ok("D4f aaa407=是→aaa503 预填当月(同构)", a503.input_value() == CURYM_DISP,
       f"got {a503.input_value()!r} cur={CURYM_DISP}")

    # D5 基数锁定跟随(481 回归)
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

    # D6 aaa203 勘误+aae002 仍空(481 回归·AAA203 已归组②c=label 主体不变)
    ok("D6a label 社保参保年月 可见(span title=AAA203)", lab_vis_c(pg, "AAA203"),
       f"旧锚=tc90_bpStore.ds.js :503 verbatim")
    ok("D6b aaa203 勘空", lab_input_c(pg, "AAA203").input_value() == "",
       f"got {lab_input_c(pg, 'AAA203').input_value()!r}")
    ok("D6c aae002 仍空(478 裁③维持)", lab_input(pg, "费用开始年月").input_value() == "",
       f"got {lab_input(pg, '费用开始年月').input_value()!r}")

    # S1 payload 真通路(route 拦截 abort·零写面)——态: atc90ah=否(R1c)·五键 null=S1j
    captured = []
    def _cap(route):
        try: captured.append(route.request.post_data_json)
        except Exception: captured.append(None)
        route.abort()
    pg.route("**/hire-batch", _cap)
    lab_input_c(pg, "AAC002").fill("110101199001150026")
    lab_input_c(pg, "AAC003").fill("单482探针")
    lab_input(pg, "联系电话").fill("13800138000")
    idf = lab_input(pg, "身份证有效期"); idf.fill("2035-12-31"); idf.press("Enter")
    lab_input(pg, "单位服务费").fill("150")
    pg.wait_for_timeout(400)
    pg.locator("button", has_text="生成批次").click()
    pg.wait_for_timeout(700)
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
        five = ("atc90aj", "atc90ak", "atc90al", "atc90am", "atc90an")
        ok("S1j atc90a* 五键 null(补令①清空+初始空双态 payload 佐证)",
           all(p.get(k) is None for k in five),
           f"got={json.dumps({k: p.get(k) for k in five}, ensure_ascii=False)}")
    ok("S1i zero pageerror(payload 腿后)", not errors, json.dumps(errors[:3], ensure_ascii=False))

    ok("D7 zero pageerror", not errors, json.dumps(errors[:3], ensure_ascii=False))

    # R1e 往返保值(S1 后跑·payload 已拦零影响): v-show 非 v-if=收起展开已录值不丢
    pick_select_c(pg, "ATC90AH", opt_text="1-是")
    pg.wait_for_timeout(300)
    aak.fill("2036-01-15"); aak.press("Enter"); pg.wait_for_timeout(300)
    rbtn().click(); pg.wait_for_timeout(400)   # 收起
    ok("R1e-1 收起态(六框全隐+按钮▸)", rbtn().inner_text().strip().startswith("▸")
       and not ah_vis() and not vis(), f"btn={rbtn().inner_text().strip()!r} ah={ah_vis()} 五框={vis()}")
    rbtn().click(); pg.wait_for_timeout(400)   # 再展开
    ok("R1e-2 往返保值(开关=是仍选+五框现形+ak=2036-01-15 不丢)",
       ah_vis() and len(vis()) == 5 and aak.input_value() == "2036-01-15",
       f"ah={ah_vis()} 可见数={len(vis())} ak={aak.input_value()!r}")
    pick_select_c(pg, "ATC90AH", opt_text="0-否")   # 净态收尾
    pg.wait_for_timeout(300)
    ok("R1f zero pageerror(R 腿后)", not errors, json.dumps(errors[:3], ensure_ascii=False))
    b.close()

print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
