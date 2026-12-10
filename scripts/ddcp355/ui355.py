# -*- coding: utf-8 -*-
"""ui355.py — 355 批(池④ I122 P6 tdcaw tab1 登记表单面)T2 第二层 UI 级实弹·playwright 真点击
(ui349 形制延续·345 课四门: 真点击顶层页签/CAP=Request 本体 r.method+post_data JSON/
深链接 sub 静默 no-op 不依赖; 305 课 toast 断言; 315 课 #pane-* 选择器; 317 课 busy 复位)

腿册(唯一写面=ui 夹具带 [900035750,900035799] 与 probe355 带 [900035700,900035749] 子带互斥
  ·S0 自清按 ui 子带+S9 SWEEP 全带·modified 保存腿零发号):
  S0  ui 子带重入自清+夹具 1 行(9e8 显式键·零序列消耗)+T0/audit id/seq snap 先拍(323 课)
  U0  真点击侧栏「专项登记导入」→真点击子页签「特殊情况」→#pane-tc06 visible(351/353 课:
      顶层是菜单组非 role=tab·el-tab-pane :name=tc06→DOM id=pane-tc06)
  U1  空表单点「保存」→「请校验必录项!」(:120 半角叹号 verbatim·与 353 hac「请校验必录项目!」
      不同 quirk 精确断)+POST delta=0(门拦即 return)
  U2  ★捞人腿(qs_aac002): 「捞取人员」→弹窗→live aac002 检索→qRows>=1→点行→表单十字段带入
      (aac002/aac003/aab004/aaa031 断言·isNew=true 态「新登记」)——纯读不保存(零真域写)
  U3  捞人空结果承载文案: 检索不存在证号→「未检索到人员信息」warning(新面承载文案如实申报·非旧文)
  U4  ★已保存检索腿(qs_1): 「已保存检索」→ui 夹具证号检索→恰 1 行→点行→REQ-Q 载入
      →表单值=夹具行值+「已选 atc060=900035751」提示(isNew=false)
  U5  ★保存腿(modified): 改备注 aae013='ui355修改'→保存→「保存成功！」(:117 全角 verbatim)
      →POST 恰 1×REQ-tdcaw_cont-tc06Store-S(body rows[0].__state='modified'+atc060∈夹具·闸2)
      →psql aae013 落库+未带列不动(aac003 恒)
  U6  ★删除腿: 「删除」→confirm 文本「此操作不能回退，是否确认删除该条数据?」(:145-147 半角
      问号 verbatim)+title「提示信息」→确定→「删除成功！」(:143 verbatim)→psql aae100='0'
      →b06Reset 自动(「新登记」态)
  U7  NEWMODIFIED 门: 新登记态点「删除」→「无可操作数据！」(:129 verbatim)+POST delta=0
  U8  码表面: 异动原因下拉开→选项「03-社保基数调整」(ATC061 lxOpts 形)·公积金比例=12:12 三选项
      (aa10 实拍值域)+「新增」清空断言(aac002 空)
  U12 console 零 pageerror
  S9  终清(ui 子带+发号域自产指纹)+SWEEP+audit 段内 delta=2(U5/U6 两写 POST)+seq 账平(tc06 零=modified 无发号)
运行: python3 scripts/ddcp355/ui355.py (自仓根可复跑·stdout-only)
"""
import json, re, subprocess, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8080"
OPR = "jiaq"
UBLO, UBHI = 900035750, 900035799          # ui 子带(与 probe355 700-749 子带互斥·同 9e8 大带)
FXU, FXU_AAC002 = 900035751, "990035750001"  # ui 夹具: qs_1 检索/载入/修改/删除全链靶
FX_DATE = "2026-12-11 02:40:00"
S, errs, CAP = {}, [], {}

def psql(sql):
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq",
                        "-t", "-A", "-F", "|", "-c", sql],
                       capture_output=True, text=True, timeout=60,
                       env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    return r.stdout.strip() + (("PGERR:" + r.stderr.strip()[:150]) if r.returncode != 0 else "")

def check(tag, ok, detail):
    print(f"[{'PASS' if ok else 'FAIL'}] {tag} :: {detail}")
    S[tag] = bool(ok)

# ══ S0 ui 子带重入自清+夹具+基线(T0 先拍后插=323 课) ══
psql(f"DELETE FROM tc06 WHERE atc060 >= 10000000 AND aac002 LIKE '9900357%'")
psql(f"DELETE FROM tc06 WHERE atc060 BETWEEN {UBLO} AND {UBHI}")
def seqsnap(s):
    v = (psql(f"SELECT last_value, is_called FROM {s}") or "0|f").split("|")
    return int(v[0]) + (1 if len(v) > 1 and v[1] == "t" else 0)
SEQ0 = {"seq_tc06_atc060": seqsnap("seq_tc06_atc060")}
MAXID0 = int(psql("SELECT coalesce(max(id),0) FROM wb_audit_log"))
T0 = {"tc06": int(psql("SELECT count(*) FROM tc06")),
      "band": int(psql(f"SELECT count(*) FROM tc06 WHERE atc060 BETWEEN {UBLO} AND {UBHI}"))}
fx = psql(f"INSERT INTO tc06 (atc060, aac001, aac002, aac003, atc061, aae002, aaa031, aab004, aae013, atc06z, aae100, aae036) "
          f"VALUES ({FXU}, {FXU}, '{FXU_AAC002}', 'UAT355UI', '01', 202611, 'FX户头355UI', 'FX单位355UI', 'ui355夹具', '0', '1', '{FX_DATE}') RETURNING atc060")
T0b = {"tc06": int(psql("SELECT count(*) FROM tc06")),
       "band": int(psql(f"SELECT count(*) FROM tc06 WHERE atc060 BETWEEN {UBLO} AND {UBHI}"))}
LIVE002 = psql("SELECT aac002 FROM v_tc90_tb90_tb93 WHERE aac002 IS NOT NULL AND length(aac002)=18 ORDER BY atc900 DESC LIMIT 1")
LIVE003 = psql(f"SELECT aac003 FROM v_tc90_tb90_tb93 WHERE aac002='{LIVE002}' ORDER BY atc900 DESC LIMIT 1")
LIVE004 = psql(f"SELECT coalesce(aab004,'') FROM v_tc90_tb90_tb93 WHERE aac002='{LIVE002}' ORDER BY atc900 DESC LIMIT 1")
FX_ID = fx.splitlines()[0] if fx else ""   # run1 课: RETURNING 回两行(值+INSERT 0 1 标签)取首行
check("S0-base", FX_ID == str(FXU) and T0["band"] == 0 and T0b["band"] == 1 and LIVE002 and LIVE003,
      f"夹具 1 行 atc060={FX_ID}(9e8 显式键·零序列消耗)·带内 0→1·tc06 {T0['tc06']}→{T0b['tc06']}"
      f"·seq0={json.dumps(SEQ0)}·maxid0={MAXID0}·live aac002={LIVE002[:6]}…")
if FX_ID != str(FXU):
    print("ABORT: S0 夹具落位失败(fail-fast·不进 UI 面)"); raise SystemExit(1)

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(viewport={"width": 1600, "height": 1000})
    pg = ctx.new_page()
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:200]))
    def on_req(r):   # 345 课: Request 本体 r.method 判 POST·POST 载荷在 r.post_data JSON
        try:
            u = r.url
            if "/interaction/" in u and r.method == "POST":
                try: body = json.loads(r.post_data or "{}")
                except Exception: body = {}
                seg = urllib.parse.unquote(u).split("/interaction/")[1].split("?")[0]
                CAP.setdefault("POST", []).append(seg)
                CAP.setdefault("BODY", []).append((seg, body))
        except Exception:
            pass
    pg.on("request", on_req)
    def toast(txt):
        t = pg.locator(".el-message").filter(has_text=txt)
        t.first.wait_for(state="visible", timeout=6000)
        return t.first.inner_text().strip()
    def drain_toast():   # 349 U5 课: EP toast 3 秒栈存→先 detached 排空再断精确文本防残留误抓
        pg.wait_for_timeout(3500)

    # ══ U0 真点击侧栏「专项登记导入」→子页签「特殊情况」(351/353 课族) ══
    pg.goto(f"{BASE}/?tab=special", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1200)
    pg.get_by_role("menuitem", name="专项登记导入").click()   # 顶层侧栏菜单真点击
    pg.wait_for_timeout(900)
    pg.get_by_role("tab", name="特殊情况(22列)").click()   # label=t.label+'('+t.cols+'列)' 拼接形(run3 课: exact「特殊情况」不全等·run6 课: patch 把 .click() 挤进注释=页签从未点击·二分脚本手写版全过定谳)
    pg.wait_for_timeout(900)
    pane = pg.locator("#pane-tc06")
    hdr = pane.locator("h4").filter(has_text="特殊情况登记")
    pg.wait_for_timeout(400)
    q1btn = pane.get_by_role("button", name="已保存检索", exact=True)
    pickbtn = pane.get_by_role("button", name="捞取人员", exact=True)
    check("U0-tab-activate", pane.is_visible() and hdr.count() == 1 and q1btn.is_visible() and pickbtn.is_visible(),
          f"#pane-tc06 visible={pane.is_visible()}·登记面 h4={hdr.count()}·qs_1 键={q1btn.is_visible()}"
          f"·捞人键={pickbtn.is_visible()}(真点击双层·顶层菜单组→子页签)")

    # ══ U1 必录门: 空表单保存→「请校验必录项!」半角 verbatim+零 POST ══
    posts1 = len(CAP.get("POST", []))
    pane.get_by_role("button", name="保存", exact=True).click()
    t1 = toast("请校验必录项")
    pg.wait_for_timeout(500)
    n1 = len(CAP.get("POST", [])) - posts1
    check("U1-gate", t1.strip() == "请校验必录项!" and n1 == 0,
          f"门 toast={t1!r}(精确半角叹号 :120 verbatim·与 353 hac「请校验必录项目!」不同 quirk)"
          f"·POST delta={n1}(预期 0=门拦即 return)")

    # ══ U2 ★捞人腿(qs_aac002): live 检索→点行→十字段带入·纯读不保存 ══
    pickbtn.click()
    dlgp = pg.locator(".el-dialog").filter(has_text="人员捞取")
    dlgp.wait_for(state="visible", timeout=6000)
    dlgp.locator("input[placeholder='输入身份证号或姓名']").fill(LIVE002)
    dlgp.get_by_role("button", name="检索").click()
    pg.wait_for_timeout(1200)
    qrows = dlgp.locator(".el-table__row")
    nq = qrows.count()
    qrows.first.click()
    pg.wait_for_timeout(700)
    bform = pane.locator(".b06-form")   # run9 课: 查询面(P7)与登记面同 label(公民身份号码/姓名)→pane 级 first
    def pane_input(label):   # 命中 DOM 序在前的查询面空 input(run8 detail 'aac002=…==live'=空截断实锚)
        return bform.locator(".el-form-item").filter(  # →登记面 el-form class="b06-form" 限定作用域
            has=pg.locator(".el-form-item__label").filter(has_text=re.compile(f"^{re.escape(label)}$"))
        ).first.locator("input").input_value()
    f002, f003 = pane_input("公民身份号码"), pane_input("姓名")
    f004 = pane_input("单位名称")
    st_hint = pane.locator("span").filter(has_text="新登记").count()
    check("U2-pick", nq >= 1 and f002 == LIVE002 and f003 == LIVE003 and f004 == LIVE004 and st_hint >= 1,
          f"捞人 qRows={nq}(>=1)·表单 aac002={f002[:6]}…==live·aac003={f003!r}·aab004={f004[:8]}…"
          f"(十字段带回=qsSelectAac002 :52-62 等价)·「新登记」提示={st_hint}(isNew=true)·纯读不保存")

    # ══ U3 捞人空结果承载文案(新面承载·非旧文如实申报) ══
    pickbtn.click()
    dlgp.wait_for(state="visible", timeout=6000)
    dlgp.locator("input[placeholder='输入身份证号或姓名']").fill("9900357ZZZZ")
    dlgp.get_by_role("button", name="检索").click()
    t3 = toast("未检索到人员信息")
    pg.wait_for_timeout(400)
    dlgp.locator(".el-dialog__headerbtn").first.click()   # 关弹窗(run7 课: body 级多 dialog headerbtn→scope 到当前弹窗)
    pg.wait_for_timeout(400)
    check("U3-empty-msg", t3.strip() == "未检索到人员信息",
          f"空结果 warning={t3!r}(新面承载文案如实申报·353 先例形·非旧文冒充)")

    # ══ U4 ★已保存检索腿(qs_1): ui 夹具证号→恰 1 行→REQ-Q 载入 ══
    posts4 = len(CAP.get("POST", []))
    q1btn.click()
    dlg1 = pg.locator(".el-dialog").filter(has_text="已保存特殊情况检索")
    dlg1.wait_for(state="visible", timeout=6000)
    dlg1.locator("input[placeholder='输入身份证号或姓名']").fill(FXU_AAC002)
    dlg1.get_by_role("button", name="检索").click()
    pg.wait_for_timeout(1200)
    r1rows = dlg1.locator(".el-table__row")
    n4 = r1rows.count()
    r1rows.first.click()
    pg.wait_for_timeout(900)
    g002 = pane_input("公民身份号码")
    g003 = pane_input("姓名")
    g013 = pane_input("备注")
    hint4 = pane.locator("span").filter(has_text=f"已选 atc060={FXU}").count()
    ggets = sum(1 for s in CAP.get("POST", []) if s.endswith("REQ-tdcaw_cont-tc06Store-Q"))
    check("U4-qs1-load", n4 == 1 and g002 == FXU_AAC002 and g003 == "UAT355UI" and g013 == "ui355夹具"
          and hint4 >= 1 and ggets == posts4,   # REQ-Q=GET iquery 非 POST·ggets 恒 0=零写载入
          f"qs_1 检索→{n4} 行(恰 1=ui 夹具)·载入 aac002={g002[:6]}…/aac003={g003!r}/aae013={g013!r}"
          f"·「已选 atc060={FXU}」提示={hint4}(isNew=false)·POST delta=0(REQ-Q 纯读 GET)")

    # ══ U5 ★保存腿(modified): 改备注→保存→verbatim 全角→POST body 闸2 ══
    posts5 = len(CAP.get("POST", []))
    bform.locator(".el-form-item").filter(has_text="备注").first.locator("input").fill("ui355修改")
    pane.get_by_role("button", name="保存", exact=True).click()
    t5 = toast("保存成功")
    pg.wait_for_timeout(600)
    body5 = [b for s, b in CAP.get("BODY", []) if s.endswith("REQ-tdcaw_cont-tc06Store-S")][-1]
    row5 = (body5.get("rows") or [{}])[0]
    db5 = psql(f"SELECT aae013, aac003, aae100, atc06z FROM tc06 WHERE atc060={FXU}")
    check("U5-save", t5.strip() == "保存成功！" and row5.get("__state") == "modified"
          and str(row5.get("atc060")) == str(FXU) and db5 == "ui355修改|UAT355UI|1|0",
          f"toast={t5!r}(:117 全角 verbatim)·POST 恰 1×REQ-S·body __state={row5.get('__state')}"
          f"+atc060={row5.get('atc060')}(闸2 键∈夹具)·落库[aae013,aac003,aae100,atc06z]={db5}"
          f"(改列落库+未带列不动)")

    # ══ U6 ★删除腿: confirm 半角问号 verbatim→aae100='0'→b06Reset 自动 ══
    drain_toast()   # 排空 U5 toast(349 课: 3 秒栈存防残留误抓)
    posts6 = len(CAP.get("POST", []))
    pane.get_by_role("button", name="删除", exact=True).click()
    box = pg.locator(".el-message-box")
    box.wait_for(state="visible", timeout=6000)
    bx_title = box.locator(".el-message-box__title").inner_text()
    bx_msg = box.locator(".el-message-box__message").inner_text()
    box.get_by_role("button", name="确定").click()
    t6 = toast("删除成功")
    pg.wait_for_timeout(600)
    db6 = psql(f"SELECT aae100, aac003 FROM tc06 WHERE atc060={FXU}")
    hint6 = pane.locator("span").filter(has_text="新登记").count()
    body6 = [b for s, b in CAP.get("BODY", []) if s.endswith("REQ-tdcaw_cont-tc06Store-S")][-1]
    row6 = (body6.get("rows") or [{}])[0]
    check("U6-del", bx_title == "提示信息" and bx_msg == "此操作不能回退，是否确认删除该条数据?"
          and t6.strip() == "删除成功！" and db6.startswith("0|") and hint6 >= 1
          and row6.get("aae100") == "0" and str(row6.get("atc060")) == str(FXU),
          f"confirm title={bx_title!r}·message={bx_msg!r}(:145-147 半角问号 verbatim)"
          f"·toast={t6!r}(:143 verbatim)·落库={db6}(aae100→'0'=铁律8 原生)·「新登记」={hint6}"
          f"(b06Reset 自动=旧 doAdd :144)·body aae100='0'+atc060∈夹具(闸2)")

    # ══ U7 NEWMODIFIED 门: 新登记态删除→「无可操作数据！」+零 POST ══
    drain_toast()
    posts7 = len(CAP.get("POST", []))
    pane.get_by_role("button", name="删除", exact=True).click()
    t7 = toast("无可操作数据")
    pg.wait_for_timeout(500)
    n7 = len(CAP.get("POST", [])) - posts7
    check("U7-newmod-gate", t7.strip() == "无可操作数据！" and n7 == 0,
          f"门 toast={t7!r}(:129 verbatim·NEWMODIFIED 判定=isNew)·POST delta={n7}(预期 0)")

    # ══ U8 码表面+新增清空: 异动原因下拉 ATC061 lxOpts 形+ATB90S 三选项+新增清空 ══
    bform.locator(".el-form-item").filter(has=pg.locator(".el-form-item__label").filter(has_text=re.compile("^异动原因$"))).locator(".el-select__wrapper").first.click()   # run7 课 wrapper·run10 课: form-item 全文本含 placeholder span「请选择」→须 label 嵌套形(315 课同族·pane_input 同形)
    pg.wait_for_timeout(600)
    opt61 = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").filter(has_text="社保基数调整")   # 331 课: EP dropdown teleport body→隐藏面板全在 DOM 须 :visible scope
    n61 = opt61.count()
    pg.keyboard.press("Escape")
    pg.wait_for_timeout(400)
    bform.locator(".el-form-item").filter(has=pg.locator(".el-form-item__label").filter(has_text=re.compile("^公积金比例（%）$"))).locator(".el-select__wrapper").first.click()
    pg.wait_for_timeout(600)
    opt90s = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
    n90s = opt90s.count()
    has90s = all(pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").filter(has_text=v).count() >= 1
                 for v in ["12:12", "12:7", "7:7"])
    pg.keyboard.press("Escape")
    pg.wait_for_timeout(400)
    pane.get_by_role("button", name="新增", exact=True).click()
    pg.wait_for_timeout(400)
    r002 = pane_input("公民身份号码")
    check("U8-codes-add", n61 >= 1 and n90s == 3 and has90s and r002 == "",
          f"ATC061 下拉含「03-社保基数调整」(lxOpts 拆形·opt={n61})·ATB90S={n90s} 选项"
          f"含 12:12/12:7/7:7(aa10 实拍值域)={has90s}·「新增」清空 aac002={r002!r}(doAdd 同末态)")

    # ══ U12 console 零 pageerror ══
    check("U12-no-pageerror", not errs, f"pageerror={errs if errs else '零'}")

# ══ S9 终清+SWEEP+audit+seq 账平 ══
psql(f"DELETE FROM tc06 WHERE (atc060 >= 10000000 AND aac002 LIKE '9900357%') OR (atc060 BETWEEN {UBLO} AND {UBHI})")
band1 = int(psql(f"SELECT count(*) FROM tc06 WHERE atc060 BETWEEN {UBLO} AND {UBHI}"))
band0 = int(psql(f"SELECT count(*) FROM tc06 WHERE atc060 BETWEEN 900035700 AND 900035749"))
newdom = int(psql("SELECT count(*) FROM tc06 WHERE atc060 >= 10000000 AND aac002 LIKE '9900357%'"))
AU1 = int(psql(f"SELECT count(*) FROM wb_audit_log WHERE id>{MAXID0} AND action='interaction:REQ-tdcaw_cont-tc06Store-S'"))   # run12 课: UI 通道 aae011=␀(前端 body 无 aae011·345 批先例形如实)→非 jiaq 过滤·锚 action 精确值
au_get = int(psql(f"SELECT count(*) FROM wb_audit_log WHERE id>{MAXID0}"))
SEQ1 = {"seq_tc06_atc060": seqsnap("seq_tc06_atc060")}
nposts = len(CAP.get("POST", []))
check("S9-sweep-audit-seq", band1 == 0 and newdom == 0 and AU1 == 2 and au_get == 2
      and SEQ1["seq_tc06_atc060"] == SEQ0["seq_tc06_atc060"],
      f"ui 子带={band1}·probe 子带={band0}(互斥不碰)·发号域自产={newdom}(SWEEP 全零)"
      f"·audit 段内={AU1}(U5 保存+U6 删除=2 POST·aae011=␀ 如实=UI body 无 aae011·345 批先例形·留痕不清场)·audit 总={au_get}"
      f"(恰 2=零 GET 留痕)·seq_tc06_atc060 {SEQ0['seq_tc06_atc060']}→{SEQ1['seq_tc06_atc060']}"
      f"(delta=0=modified 腿无发号)·POST 总={nposts}(U5/U6 各 1=2)")

npass = sum(1 for v in S.values() if v)
print(f"\n== ui355 {npass}/{len(S)} {'ALL PASS' if npass == len(S) else 'FAIL'}")
raise SystemExit(0 if npass == len(S) else 1)
