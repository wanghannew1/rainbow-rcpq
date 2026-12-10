# -*- coding: utf-8 -*-
"""ui331.py — 单331 池④波11 I002 P3 tdnb 月结算情况消费面整面 UI 级实弹(playwright 真点击·
305/315/317/319/321/323 七课形制·probe331 run3 后续段=双层第二层·新形制首波: 脚本居
scripts/ddcp331/·盘档落 work/ddcp331/)。

腿册(一次编排零 reload):
  U0 深链接 ?tab=query&sub=nb→业务年月预填当月 2026-12(旧 :1 aae002_=当月+page_init :6
     setValue 同态)+9 统计字段全空
  U1 统计键 tip 悬浮 has_text tdnb_cont.js:24-43 旧源锚(305 形制)+away 收 popper
  U2 年月门: 清空业务年月(键盘主路径 Ctrl+A+Delete+空白区 blur·run2 课: clear 图标 force
     click 不清 model 险发真月写)→统计→toast「请校验必录项!」(:26 半角 verbatim)+零 proc
     POST(EP picker 结构性排除恶形输入=承载形变·W3 恶形腿由 probe331 覆盖)·未清空即
     FAIL-FAST 跳过统计键=净区月纪律硬闸
  U3 统计写腿真点击: 年月 2099-12→Enter 提交(@submit.prevent 产品随动=单文本输入 el-form
     回车隐式 GET 提交丢深链接 run2 实锚 debug331_nb3·URL 深链接保持=回归锚)→统计→
     POST /proc/PKG_统计报表.PRC_结算汇总表 body prm_aae002=209912(CAP)+REQ-353af682
     回填 GET(CAP)+9 字段值逐格对拍(1325/1/1324/1/556/1/30/1/100·atj002_1=556 整型精度
     =probe331 同课)+psql tj0z3 验真·commit 未成即 FAIL-FAST 零写面
  U4 七弹窗位逐点击(钻取总闸不搬=立档 ⑥② 有意差异→九字段全可点无门):
     tb93 结算单元列表(200 满页=全量通道活)/tb96 已结算单位列表(1 行·atb96z 欠费 转译+
     100/20 值)/tb97 到账列表(1 行·555.55+atb976 单位 转译)/tb9a 清欠列表(1 行·30+
     atb968/969 表头在列单元格恒空=旧同形)/tb96c 费用清单列表(1 行·同 REQ flag 双态)/
     tj0f1 未结算单位列表(200 满页=统计重建后 1322 行首页满)——每弹窗 title+列头+行数+
     关闭钮逐位断言
  U7 重置腿: 重置→年月回 2026-12+统计字段清空(旧 doReset :18-22 form_1/form_2 复位+回当
     月同态)
  U12 console 零 pageerror
S9 清场: 八域带内定界 DELETE(9e7 键域+209912 月界)+SWEEP 全零+守恒(T0==T1·先拍后插 323
  课)+seq 账平(audit +1=U3 一 proc POST·门腿 U2 零 POST 零留痕·夹具显式键零发号)。
选择器课承: #pane-nb(315 课)/EP 下拉选项 teleport body 从 pg 根查(305 课)/tip 内层实
  button hover(305 课)/toast has_text 子串/tip popper 挡点击=away()mouse.move+400ms(315
  课)/弹窗 overlay 挡 hover=Esc 或关闭钮先关(315 课)/月选择器 fill+Enter=EP month picker
  承载形(value-format YYYYMM 显示 YYYY-MM)/单文本输入 el-form 回车=隐式 GET 提交陷阱
  (产品 @submit.prevent 随动+UI 侧未清空未提交即 FAIL-FAST 双闸·run2 事故课)。
"""
import json, pathlib, subprocess, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright

OUT = pathlib.Path("/home/ubuntu/github/rainbow-rcpq/work/ddcp331")
BASE = "http://localhost:8080"
YM = "209912"
QCODE = "REQ-353af68215864109a067b80c718d8225"
PROC_URL = urllib.parse.quote("PKG_统计报表.PRC_结算汇总表")
U1, U2K = 900000901, 900000902
L1, L2, AAB = 900000904, 900000905, 900000909
T96, T97, T9A = 900000960, 900000971, 900000981
NM1, NM2 = "探测结算单元甲331", "探测结算单元乙331"
DW1, DW2 = "探测单位甲331", "探测单位乙331"
S, errs, CAP = {}, [], {}

def psql(sql):
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq",
                        "-t", "-A", "-F", "|", "-c", sql],
                       capture_output=True, text=True, timeout=60,
                       env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    return r.stdout.strip() + (("PGERR:" + r.stderr.strip()[:150]) if r.returncode != 0 else "")

def check(tag, ok, detail):
    print(f"[{'PASS' if ok else 'FAIL'}] {tag} :: {detail}")
    S[tag] = ok

def toast(pg, txt, tag):
    try:
        pg.wait_for_selector(f".el-message:has-text('{txt}')", timeout=6000); S[tag] = True
    except Exception:
        S[tag] = False

def away(pg):
    pg.mouse.move(3, 530)
    pg.wait_for_timeout(400)

def stat_input(pg, pane, label):
    """九统计字段输入框(label=旧 form_2 desc verbatim)"""
    return pane.locator(".el-form-item").filter(has_text=label).first.locator("input").first

def open_and_check_dlg(pg, pane, label, title, tag, min_rows=None, exact_rows=None):
    """点统计字段→弹窗 title 断言→行数断言(轮询等载·run4 课: 大视图无条件全量腿
    v_ab01_tb90_tb93 固定 1200ms 数不到行)→关闭"""
    stat_input(pg, pane, label).click()
    pg.wait_for_timeout(1200)
    dlg = pane.locator(".el-dialog:visible")
    t_ok = title in (dlg.locator(".el-dialog__title").first.text_content() or "")
    want = exact_rows if exact_rows is not None else (min_rows or 1)
    n = 0
    for _ in range(30):                      # 轮询 ≤15s: 行数达预期或满页即取
        n = dlg.locator(".el-table__row").count()
        if n >= want:
            break
        pg.wait_for_timeout(500)
    rows_ok = (n == exact_rows) if exact_rows is not None else (n >= (min_rows or 1))
    close_ok = True
    try:
        dlg.get_by_role("button", name="关闭", exact=True).click()
        pg.wait_for_timeout(800)
        close_ok = pane.locator(".el-dialog:visible").count() == 0
    except Exception:
        close_ok = False
    check(tag, t_ok and rows_ok and close_ok,
          f"title='{title}' 在={t_ok}·行={n}(预期 {'==' + str(exact_rows) if exact_rows is not None else '>=' + str(min_rows or 1)})"
          f"·关闭复位={close_ok}")

# ══ S0 重入自清+夹具+基线(八域带内定界·T0 先拍后插=323 课) ══
for sql in [
    f"DELETE FROM tb9a WHERE atb9a0={T9A}",
    f"DELETE FROM tb97 WHERE atb970={T97}",
    f"DELETE FROM tb96 WHERE atb960={T96}",
    f"DELETE FROM tb90 WHERE atb900 IN ({L1},{L2})",
    f"DELETE FROM tb93 WHERE atb930 IN ({U1},{U2K})",
    f"DELETE FROM ab01 WHERE aab001={AAB}",
    f"DELETE FROM tj0z3 WHERE aae002={YM}",
    f"DELETE FROM tj0z4 WHERE aae002={YM}",
]:
    psql(sql)
T0 = {t: psql(f"SELECT count(*) FROM {t}")
      for t in ["tb93", "tb90", "ab01", "tb96", "tb97", "tb9a", "tj0z3", "tj0z4"]}
ok_ins = all(not psql(sql).startswith("PGERR") for sql in [
    f"INSERT INTO ab01 (aab001, aab004) VALUES ({AAB}, '{DW1}')",
    f"INSERT INTO tb90 (atb900, aab001, aab004) VALUES ({L1}, {AAB}, '{DW1}')",
    f"INSERT INTO tb90 (atb900, aab001, aab004) VALUES ({L2}, {AAB}, '{DW2}')",
    f"INSERT INTO tb93 (atb930, atb931, atb900, aab001) VALUES ({U1}, '{NM1}', {L1}, {AAB})",
    f"INSERT INTO tb93 (atb930, atb931, atb900, aab001) VALUES ({U2K}, '{NM2}', {L2}, {AAB})",
    f"INSERT INTO tb96 (atb960, atb930, atb931, aab001, aab004, aae002, atb961, atb962, atb96z)"
    f" VALUES ({T96}, {U1}, '{NM1}', {AAB}, '{DW1}', {YM}, 100, 20, '1')",
    f"INSERT INTO tb97 (atb970, atb971, dstatus, aae136, atb976)"
    f" VALUES ({T97}, 555.55, '1', '2099-12-15 10:00:00', '1')",
    f"INSERT INTO tb9a (atb9a0, atb970, ukey, atb9a1, atb9a2)"
    f" VALUES ({T9A}, {T97}, {T96}, 30, '1')",
])
SEQS = ["seq_tb91_atb910", "seq_tc90_list_ikey", "seq_tc90_atc900", "seq_tc93_atc930",
        "seq_tb99_atb990", "wb_audit_log_id_seq", "seq_tb96_atb960", "seq_tb97_atb970",
        "seq_tb9a_atb9a0", "seq_aa04_aaa040", "seq_sys_baz001", "seq_sys_baz002"]
SEQ0 = {s: psql(f"SELECT last_value FROM {s}") for s in SEQS}
AU0 = int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='proc:PKG_统计报表.PRC_结算汇总表'"))
band = psql(f"SELECT (SELECT count(*) FROM ab01 WHERE aab001={AAB})"
            f" || '|' || (SELECT count(*) FROM tb93 WHERE atb930 IN ({U1},{U2K}))"
            f" || '|' || (SELECT count(*) FROM tb90 WHERE atb900 IN ({L1},{L2}))"
            f" || '|' || (SELECT count(*) FROM tb96 WHERE atb960={T96})"
            f" || '|' || (SELECT count(*) FROM tb97 WHERE atb970={T97})"
            f" || '|' || (SELECT count(*) FROM tb9a WHERE atb9a0={T9A})"
            f" || '|' || (SELECT count(*) FROM tj0z3 WHERE aae002={YM})"
            f" || '|' || (SELECT count(*) FROM tj0z4 WHERE aae002={YM})")
check("S0-base", ok_ins and band == "1|2|2|1|1|1|0|0",
      f"夹具八域带={band}(预期 1|2|2|1|1|1|0|0)·八表 T0={json.dumps(T0)}·audit_pre={AU0}")

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(viewport={"width": 1600, "height": 1000})
    pg = ctx.new_page()
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:200]))
    def on_resp(r):
        try:
            if "PKG_统计报表" in urllib.parse.unquote(r.url) and r.request.method == "POST":
                CAP.setdefault("proc", []).append(r.request.post_data or "")
            if QCODE in r.url and r.request.method == "GET":
                CAP.setdefault("q", []).append(urllib.parse.unquote(r.url))
        except Exception:
            pass
    pg.on("response", on_resp)

    pane = pg.locator("#pane-nb")
    ym_item = pane.locator(".el-form-item").filter(has_text="业务年月").first
    ym_inp = ym_item.locator("input").first
    def nproc(): return len(CAP.get("proc", []))

    # ══ U0 深链接: 年月预填当月+9 字段全空(旧 :1/:6 同态) ══
    pg.goto(f"{BASE}/?tab=query&sub=nb", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)
    ym0 = ym_inp.input_value()
    stats0 = [stat_input(pg, pane, zh).input_value() for zh in
              ["应结算单位数", "已结算单位数", "未结算单位数", "到账笔数", "到账总额",
               "清欠单数", "清欠总额", "欠费单数", "欠费总额"]]
    check("U0-deeplink-preset", ym0.startswith("2026-12") and all(v == "" for v in stats0),
          f"业务年月='{ym0}'(旧 :1 aae002_=当月+:6 setValue 同态)·九字段空={all(v == '' for v in stats0)}")

    # ══ U1 统计键 tip 悬浮(305 形制) ══
    pane.get_by_role("button", name="统计", exact=True).hover()
    pg.wait_for_timeout(900)
    tip_ok = pg.locator(".el-popper:visible").filter(has_text="tdnb_cont.js:24-43").count() > 0
    check("U1-tip-hover", tip_ok, "wb-dsf-tip 悬浮 has_text 旧源锚 tdnb_cont.js:24-43(305 形制)")
    away(pg)

    # ══ U2 年月门: 清空→统计→toast+零 POST(旧 :26 半角 verbatim) ══
    # run2 课(实弹事故课): EP clear 图标 force click 不清 model(cleared=False 门放行→统计
    # 真月写 tj0z3+1/tj0z4+978·算术证零预存损毁·发现即清)→U2 改键盘主路径+未清空即
    # FAIL-FAST 跳过统计键=净区月纪律硬闸(永不二次违越)
    ym_inp.click()                       # 开面板(文本键入均在输入框内)
    pg.wait_for_timeout(400)
    ym_inp.press("ControlOrMeta+a")
    ym_inp.press("Delete")               # 文本空=EP userInput 空
    pg.wait_for_timeout(200)
    pane.locator(".kv").first.click()    # 中性 blur 面=pane 面描述文本(无 click 句柄)
    pg.wait_for_timeout(500)
    if ym_inp.input_value() != "":
        pane.locator(".kv").first.click()  # 面板吞一击时第二击=纯 blur(兜底·run3 课: 盲坐标
                                           # (10,400) 1600x1000 视口撞侧栏换页签=pane 卸载·改 pane
                                           # 内中性面)
        pg.wait_for_timeout(500)
    clr = ym_item.locator(".el-input__clear")
    if ym_inp.input_value() != "" and clr.count() > 0:
        clr.first.click()                # 图标正规 click(playwright 自带 hover=可见性成立)
        pg.wait_for_timeout(500)
    cleared = ym_inp.input_value() == ""
    w0 = nproc()
    if cleared:
        away(pg)
        pane.get_by_role("button", name="统计", exact=True).click()
        toast(pg, "请校验必录项!", "U2")
        pg.wait_for_timeout(600)
    check("U2-validate-gate", cleared and S.get("U2", False) and nproc() == w0,
          f"清空成功={cleared}(键盘主路径 Ctrl+A+Delete+空白区 blur; 图标 force click 课在案)"
          f"·toast={S.get('U2')}(旧 :26 半角叹号 verbatim)·proc POST={nproc() - w0}(零写面)"
          f"{'' if cleared else '·未清空→FAIL-FAST 跳过统计键(净区月纪律)'}")

    # ══ U3 统计写腿真点击: 2099-12→统计→proc POST+回填 GET+九字段逐格+psql 验真 ══
    # @submit.prevent(产品随动 331): 单文本输入 el-form 回车=隐式 GET 提交丢深链接(run2 实锚
    # debug331_nb3 URL=/?)→回车提交已防·URL 稳定性显式断言=产品修复回归锚
    url0 = pg.url
    ym_inp.fill("2099-12")
    ym_inp.press("Enter")
    pg.wait_for_timeout(600)
    url_kept = "tab=query" in pg.url and "sub=nb" in pg.url
    if pg.locator(".el-picker-panel:visible").count() > 0:
        pg.keyboard.press("Escape")      # 滞留面板先关(315 课 overlay 挡键)
        pg.wait_for_timeout(300)
    away(pg)
    ym1 = ym_inp.input_value()
    committed = ym1.startswith("2099-12") and url_kept
    if committed:
        pane.get_by_role("button", name="统计", exact=True).click()
    else:
        ym1 = None                       # FAIL-FAST: 未提交到净区月绝不点统计(零写面)
    got = {}
    if committed:
        # jshzb 全量重建(tj0z4 ~1322 行 INSERT)数秒级→轮询等九字段回填
        for _ in range(90):
            pg.wait_for_timeout(500)
            got = {zh: stat_input(pg, pane, zh).input_value() for zh in
                   ["应结算单位数", "已结算单位数", "未结算单位数", "到账笔数", "到账总额",
                    "清欠单数", "清欠总额", "欠费单数", "欠费总额"]}
            if got["应结算单位数"]:
                break
        exp = {"应结算单位数": "1325", "已结算单位数": "1", "未结算单位数": "1324",
               "到账笔数": "1", "到账总额": "556", "清欠单数": "1", "清欠总额": "30",
               "欠费单数": "1", "欠费总额": "100"}
        nposts = nproc()
        qfired = len(CAP.get("q", [])) > 0
        body_hit = any("prm_aae002" in b and YM in b for b in CAP.get("proc", []))
        tj0z3_db = psql(f"SELECT atj001, atj001_1, atj001_2, atj002, atj002_1, atj003,"
                        f" atj003_1, atj004, atj004_1 FROM tj0z3 WHERE aae002={YM}")
        u3_ok = (nposts == 1 and body_hit and qfired and got == exp
                 and tj0z3_db == "1325|1|1324|1|556|1|30|1|100")
        u3_detail = (f"ym='2099-12'·URL 深链接保持={url_kept}(@submit.prevent 回归锚·run2 课)"
                     f"·proc POST={nposts} body prm_aae002={YM} 在={body_hit}"
                     f"·回填 GET={qfired}(旧 :40 成功即 doQuery 同构)·九字段逐格={got}"
                     f"·psql={tj0z3_db}(atj002_1=556 整型精度=probe331 同课)")
    else:
        u3_ok = False
        u3_detail = (f"commit 未成(ym 输入值='{ym_inp.input_value()}'·URL kept={url_kept})"
                     f"→FAIL-FAST 零写面(净区月纪律·run2 课硬闸)")
    check("U3-stats-write-leg", u3_ok, u3_detail)

    # ══ U4 七弹窗位逐点击(钻取总闸不搬=有意差异·九字段全可点) ══
    open_and_check_dlg(pg, pane, "应结算单位数", "结算单元列表", "U4a-tb93", exact_rows=200)
    open_and_check_dlg(pg, pane, "已结算单位数", "已结算单位列表", "U4b-tb96-flag0", exact_rows=1)
    dlg = pane.locator(".el-dialog:visible")
    # tb96 行内容+atb96z 转译(已关闭后重开=同参再现)
    stat_input(pg, pane, "已结算单位数").click()
    pg.wait_for_timeout(1000)
    dlg = pane.locator(".el-dialog:visible")
    row_txt = dlg.locator(".el-table__row").first.text_content() or ""
    zh_ok = "欠费" in row_txt and "100" in row_txt and "20" in row_txt
    hdr_ok = "atb931" in (dlg.text_content() or "") and "atb96z" in (dlg.text_content() or "")
    dlg.get_by_role("button", name="关闭", exact=True).click()
    pg.wait_for_timeout(800)
    check("U4b2-tb96-row-content", zh_ok and hdr_ok,
          f"行文本含 欠费/100/20={zh_ok}(atb961/962 值+atb96z blZh 转译)·列头 atb931/atb96z "
          f"物理名在={hdr_ok}(钻取转译面·旧 lemis_codelist_atb96z 同效)")
    open_and_check_dlg(pg, pane, "未结算单位数", "未结算单位列表", "U4c-tj0f1", exact_rows=200)
    open_and_check_dlg(pg, pane, "到账笔数", "到账列表", "U4d-tb97", exact_rows=1)
    stat_input(pg, pane, "到账笔数").click()
    pg.wait_for_timeout(1000)
    dlg = pane.locator(".el-dialog:visible")
    row_txt = dlg.locator(".el-table__row").first.text_content() or ""
    z97_ok = "555.55" in row_txt and "单位" in row_txt
    dlg.get_by_role("button", name="关闭", exact=True).click()
    pg.wait_for_timeout(800)
    check("U4d2-tb97-row-content", z97_ok,
          f"行文本含 555.55/单位={z97_ok}(atb971 原值+atb976 blZh 转译·当月窗 __fx 同域)")
    open_and_check_dlg(pg, pane, "清欠单数", "清欠列表", "U4e-tb9a", exact_rows=1)
    stat_input(pg, pane, "清欠单数").click()
    pg.wait_for_timeout(1000)
    dlg = pane.locator(".el-dialog:visible")
    body_txt = dlg.text_content() or ""
    a9a_ok = "30" in (dlg.locator(".el-table__row").first.text_content() or "") \
        and "atb968" in body_txt and "atb969" in body_txt
    empty_ok = "atb968" in body_txt  # 列头在列
    dlg.get_by_role("button", name="关闭", exact=True).click()
    pg.wait_for_timeout(800)
    check("U4e2-tb9a-row-content", a9a_ok and empty_ok,
          f"行含 30+表头 atb968/969 物理名在={a9a_ok}(V_TB9A aae002 条件·视图无列恒空=旧同形)")
    open_and_check_dlg(pg, pane, "欠费单数", "费用清单列表", "U4f-tb96-flag1", exact_rows=1)

    # ══ U7 重置腿(旧 doReset :18-22 同态: 复位+回当月) ══
    pane.get_by_role("button", name="重置", exact=True).click()
    pg.wait_for_timeout(600)
    ym2 = ym_inp.input_value()
    stats2 = [stat_input(pg, pane, zh).input_value() for zh in ["应结算单位数", "到账笔数"]]
    check("U7-reset-leg", ym2.startswith("2026-12") and all(v == "" for v in stats2),
          f"业务年月='{ym2}'·统计字段清空={all(v == '' for v in stats2)}(form_2 复位+回当月同态)")

    # ══ U12 console ══
    check("U12-console", not errs, f"pageerror={errs[:2]}")

# ══ S9 清场+SWEEP+守恒+seq 账平 ══
for sql in [
    f"DELETE FROM tb9a WHERE atb9a0={T9A}",
    f"DELETE FROM tb97 WHERE atb970={T97}",
    f"DELETE FROM tb96 WHERE atb960={T96}",
    f"DELETE FROM tb90 WHERE atb900 IN ({L1},{L2})",
    f"DELETE FROM tb93 WHERE atb930 IN ({U1},{U2K})",
    f"DELETE FROM ab01 WHERE aab001={AAB}",
    f"DELETE FROM tj0z3 WHERE aae002={YM}",
    f"DELETE FROM tj0z4 WHERE aae002={YM}",
]:
    psql(sql)
sweep = psql(f"SELECT (SELECT count(*) FROM ab01 WHERE aab001={AAB})"
             f" || '|' || (SELECT count(*) FROM tb93 WHERE atb930 IN ({U1},{U2K}))"
             f" || '|' || (SELECT count(*) FROM tb90 WHERE atb900 IN ({L1},{L2}))"
             f" || '|' || (SELECT count(*) FROM tb96 WHERE atb960={T96})"
             f" || '|' || (SELECT count(*) FROM tb97 WHERE atb970={T97})"
             f" || '|' || (SELECT count(*) FROM tb9a WHERE atb9a0={T9A})"
             f" || '|' || (SELECT count(*) FROM tj0z3 WHERE aae002={YM})"
             f" || '|' || (SELECT count(*) FROM tj0z4 WHERE aae002={YM})")
T1 = {t: psql(f"SELECT count(*) FROM {t}") for t in T0}
SEQ1 = {s: psql(f"SELECT last_value FROM {s}") for s in SEQS}
deltas = {}
for s in SEQS:
    try:
        a, b = int(SEQ0[s]), int(SEQ1[s])
        deltas[s] = "0" if b == a else (f"NEG {a}->{b}" if b < a else f"+{b-a}")
    except ValueError:
        deltas[s] = f"parse:{SEQ0[s]}->{SEQ1[s]}"
nposts = len(CAP.get("proc", []))
exp = {"wb_audit_log_id_seq": f"+{nposts}"}
unexpected = {k: v for k, v in deltas.items() if v != exp.get(k, "0") and not v.startswith(("NEG", "parse"))}
check("S9-seq-account", not unexpected,
      f"deltas={json.dumps(deltas)}·UI proc POST={nposts}(预期 audit+{nposts}=U3 一写腿"
      f"·门腿 U2 零 POST 零留痕·jshzb 消序列=余十一零·夹具 9e7 显式键零发号)")
cons = all(T1[t] == T0[t] for t in T0)
check("S9-sweep-conservation", sweep == "0|0|0|0|0|0|0|0" and cons,
      f"带扫残={sweep}·八表 {json.dumps(T0)}->{json.dumps(T1)}")
au_post = int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='proc:PKG_统计报表.PRC_结算汇总表'"))
check("S9-audit-delta", au_post == AU0 + nposts,
      f"audit {AU0}->{au_post}(差{au_post-AU0}=POST 数 {nposts}·留痕不清场)")

n_fail = sum(1 for v in S.values() if not v)
print(f"TOTAL {len(S)} PASS {len(S) - n_fail} FAIL {n_fail}")
raise SystemExit(1 if n_fail else 0)
