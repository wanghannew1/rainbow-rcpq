# -*- coding: utf-8 -*-
"""ui335.py — 单335 池④波13 I085 P6 tdae 四弹窗族·UI 级实弹(playwright 真点击·
305/315/317/319/321/323/331 九课形制·probe335 run3 后续段=双层第二层·新形制第三波:
脚本居 scripts/ddcp335/·盘档落 work/ddcp335/)。

腿册(夹具 9e7 显式键域=零序列消耗·真点击逐腿·写面仅 U7 再次提交键=前端同款
/interaction 通道×2 POST·旧源锚=work/ddcp335/335_kanA_tdae_src.log 勘A 实录):
  S0  五域带定界重入自清(tb91/tb90/tb92/ab01 9e7 显式键)+夹具五表
      (ab01 900000911+tb90 900000921/900000923+tb92 900000941+tb91×4 900000931-934
       atb911=11/12/13/14 全 atb912='4')+T0 census 先拍后插+seq/maxid 快照
  U0  深链接 ?tab=audit&sub=tdae 保持+条件 单位名称=夹具单位甲335→查询→4 行(流水号锚)
  U1  key11 qxcl 弹窗: title=新签协议审核处理(tdae_cont.js:82)+回显逐字段(协议编号/
      类别 select '01'/签订 2026-01-10/开始 2026-01-01/终止 2027-01-01/代发工资 '1'/
      代发情况 '1'/协议状态=审核通过（生效）)+审核内容空(qxcl resetForm 尾无
      doChangeAtb913=不即时拼串旧同形)+取消新签 disabled+tip note P5 挂账
  U2  四态校验 hit 腿(qxcl js:217-255): atb904 select '02'→ERR toast「…【代理】的
      派遣协议,状态为【提交审核】!」(T904['02']=代理·atb90r='2' 支·atb900__ne 排自身)
      +选值清空(jsid_atb904.setValue(null) 同形); no-hit 腿: '03'→零 toast+值保留
  U3  日期序校验(qxcl js:258-286): 开始>终止→warning「协议开始日期应小于协议终止日期」
      +清 atb906; 拼串 onChange(qxcl js:11/:293): 签订改 2026-03-15→审核内容=
      夹具单位甲335于2026-03-15签订派遣协议，请审核
  U4  doChangeAtb90y 双态(qxcl js:21/:40-47): y→'0' aa disabled+清·y→'1' aa enabled
      +aaReq 臂闸→aa 空→再次提交→「必录项未录入：代发情况」+零写面(tb91 仍 '4')
  U5  key12 xqcl 弹窗: 回显即时拼串(xqcl js:290)=审核内容=夹具单位甲335于2026-01-10
      续签派遣协议，请审核+协议类别 ro(readonly·xqcl jsp:169)+取消续签 disabled
  U6  key13 bgcl 弹窗: 8 组对比标红=载入定格(bgcl js:49-76 旧 != 宽松等)→红 5(y/ab/
      905/907/90a)黑 3(aa/906/90b)逐对 computed color 断+变更前 ro 回显+取消变更 disabled
  U7  key14 zzcl 弹窗: 协议信息 ro+终止解除信息 is-required×2(zzcl js:16-17 setRequired)
      →空值再次提交→「必录项未录入：终/中止解除日期、终/中止解除原因」+零写面→填
      90u=2026-12-20/90v→拼串(:24 verbatim)→再次提交→confirm「是否确认再次提交终止
      信息进行审核。」(:57)→确定→「处理完成！」(:91)→psql 验真 tb90.atb90r='2'/
      tb91.atb912='2'+aae013=于…再次提交(121 契约·编辑字段值不回写=有意差异申报面)
  U8  取消X disabled+tip P5 挂账=折叠入 U1/U5/U6/U7 逐窗断(cancel_state 四窗各取)
  U12 console 零 pageerror
三闸: ui335 写面全=interaction(tdae 弹窗无 PRC 过程调用)→净区月三闸不适用面如实申报
  (proc POST 数=0 CAP 自证)。
S9  终清(五域 9e7 显式键物理删=夹具自产域·净区有界)+SWEEP 全零+T0 census 复等
  +audit 留痕窗(id>maxid0)==interaction:REQ-tdae_dialog_zzcl-tb90Store-Save×2
  +seq 账平(audit+2 余十一零)。
选择器课承: #pane-tdae(315 课)/EP select 选项 teleport→pg 根查(319/331 课)/tip 内层
  实元素 hover(305 课)/busy 复位恒行(317 课)/深链接 #pane-* id 形(315 课)。
"""
import json, pathlib, subprocess, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright

OUT = pathlib.Path("/home/ubuntu/github/rainbow-rcpq/work/ddcp335")
BASE = "http://localhost:8080"
AAB = 900000911            # ab01 夹具单位
TB90_A, TB90_B = 900000921, 900000923   # tb90 协议两行(A=四弹窗主行/B=四态校验 hit 行)
TB92 = 900000941           # tb92 变更行(bgcl)
TB91S = {"11": 900000931, "12": 900000932, "13": 900000933, "14": 900000934}
UNIT = "夹具单位甲335"
SAVE_CODE = "REQ-tdae_dialog_zzcl-tb90Store-Save"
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

# ══ S0 夹具(五域带定界重入自清·9e7 显式键=零序列消耗) ══
tb91_in = ",".join(str(v) for v in TB91S.values())
for sql in [
    f"DELETE FROM tb91 WHERE atb910 IN ({tb91_in})",
    f"DELETE FROM tb92 WHERE atb920={TB92}",
    f"DELETE FROM tb90 WHERE atb900 IN ({TB90_A},{TB90_B}) OR aab001={AAB}",
    f"DELETE FROM ab01 WHERE aab001={AAB}",
]:
    psql(sql)
T0 = {t: int(psql(f"SELECT count(*) FROM {t}")) for t in ["ab01", "tb90", "tb91", "tb92"]}
MAXID0 = int(psql("SELECT coalesce(max(id),0) FROM wb_audit_log"))
SEQS = ["seq_tb91_atb910", "seq_tc90_list_ikey", "seq_tc90_atc900", "seq_tc93_atc930",
        "seq_tb99_atb990", "wb_audit_log_id_seq", "seq_tb96_atb960", "seq_tb97_atb970",
        "seq_tb9a_atb9a0", "seq_aa04_aaa040", "seq_sys_baz001", "seq_sys_baz002"]
SEQ0 = {s: psql(f"SELECT last_value FROM {s}") for s in SEQS}
ins = [
    f"""INSERT INTO ab01 (aab001, aab004, aab019, aab00a, aaa021, aae006, aab998, aab00b, aab00c)
        VALUES ({AAB}, '{UNIT}', '1', 'A335', '长春市', '夹具地址335号', '9135000M335', '2025-01-01', '2030-01-01')""",
    f"""INSERT INTO tb90 (atb900, aab001, aab004, atb903, atb904, atb905, atb906, atb907,
        atb909, atb90ac, atb90y, atb90aa, atb90ab, atb90c, atb90ad, atb90a, atb90b,
        atb90r, aae100, aae013, aae019, aae020, aae036)
        VALUES ({TB90_A}, {AAB}, '{UNIT}', 'HTA335', '01', '2026-01-10', '2026-01-01', '2027-01-01',
        '夹具柜335', '1', '1', '1', '5', '0', '1', '100', '20',
        '3', '1', '协议备注335', '夹具经办335', '吉林省彩虹人才开发咨询服务有限公司', '2026-12-01 10:00:00')""",
    f"""INSERT INTO tb90 (atb900, aab001, aab004, atb903, atb904, atb906, atb907, atb90r, aae100)
        VALUES ({TB90_B}, {AAB}, '{UNIT}', 'HTB335', '02', '2026-01-01', '2027-06-01', '2', '1')""",
    f"""INSERT INTO tb92 (atb920, atb900, atb910, atb90y, atb90y_, atb90aa, atb90aa_,
        atb90ab, atb90ab_, atb905, atb905_, atb906, atb906_, atb907, atb907_,
        atb90a, atb90a_, atb90b, atb90b_, aae019, aae020, aae036)
        VALUES ({TB92}, {TB90_A}, {TB91S['13']}, '1', '0', '1', '1',
        '5', '10', '2026-01-10', '2026-02-10', '2026-01-01', '2026-01-01',
        '2027-01-01', '2028-01-01', '100', '120', '20', '20',
        '夹具经办335', '吉林省彩虹人才开发咨询服务有限公司', '2026-12-10 10:00:00')""",
]
for k in ("11", "12", "13", "14"):
    ins.append(f"""INSERT INTO tb91 (atb910, atb911, atb912, atb91z, aab004, aab00e,
        aae013, aae019, aae020, aae036, bae019, bae036)
        VALUES ({TB91S[k]}, '{k}', '4', '{TB92 if k == "13" else TB90_A}', '{UNIT}', '01',
        '夹具备注335', '夹具经办335', '吉林省彩虹人才开发咨询服务有限公司', '2026-12-09 09:00:00',
        '夹具审核335', '2026-12-09 15:00:00')""")
# run1 课: all(生成器) 短路——tb92 失败即停, 后续 tb91 INSERT 未执行=带缺假象; 显式循环全执行
pgerrs = []
for s in ins:
    o = psql(s)
    if o.startswith("PGERR"):
        pgerrs.append(o[:120])
ok_ins = not pgerrs
band = psql(f"SELECT (SELECT count(*) FROM ab01 WHERE aab001={AAB})"
            f" || '|' || (SELECT count(*) FROM tb90 WHERE atb900 IN ({TB90_A},{TB90_B}))"
            f" || '|' || (SELECT count(*) FROM tb92 WHERE atb920={TB92})"
            f" || '|' || (SELECT count(*) FROM tb91 WHERE atb910 IN ({tb91_in}))")
check("S0-fixtures", ok_ins and band == "1|2|1|4",
      f"夹具五域带={band}(预期 1|2|1|4)·ins_ok={ok_ins}·pgerrs={json.dumps(pgerrs, ensure_ascii=False)}"
      f"·T0={json.dumps(T0)}·maxid0={MAXID0}"
      f"·9e7 显式键=零序列消耗·红 5(y/ab/905/907/90a)黑 3 设计")
if not (ok_ins and band == "1|2|1|4"):
    print("ABORT: S0 夹具带不齐(fail-fast·不进 UI 面)"); raise SystemExit(1)

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(viewport={"width": 1600, "height": 1000})
    pg = ctx.new_page()
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:200]))
    def on_resp(r):
        try:
            u = urllib.parse.unquote(r.url)
            if "/interaction/" in u and r.request.method == "POST":
                CAP.setdefault("i", []).append((u.split("/interaction/")[1], r.request.post_data or ""))
        except Exception:
            pass
    pg.on("response", on_resp)

    def dlg():
        return pg.locator(".el-dialog:visible")
    def fitem(label, scope=None):
        return (scope or dlg()).locator(".el-form-item").filter(has_text=label).first
    def dinput(label, scope=None):
        return fitem(label, scope).locator("input").first
    def pick(fm_label, label):
        # EP 新 select: input readonly+值 span 拦 pointer(run6 课)→点击目标=.el-select__wrapper
        it = fitem(fm_label)
        w = it.locator(".el-select__wrapper")
        (w.first if w.count() else dinput(fm_label)).click()
        pg.wait_for_timeout(350)
        pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").filter(has_text=label).first.click()
        pg.wait_for_timeout(350)
    def sel_text(fm_label, scope=None):
        # 选值文本在新 select 的 .el-select__selected-item span(非 input); run7 实锚: 该类 span
        # 有两个, 首者=el-select__input-wrapper is-hidden 空串→排除 is-hidden 再取
        it = fitem(fm_label, scope)
        sp = it.locator(".el-select__selected-item:not(.is-hidden)").first
        if sp.count():
            return sp.inner_text().strip()
        return dinput(fm_label, scope).input_value()
    def sel_disabled(fm_label):
        return fitem(fm_label).locator(".el-select__wrapper.is-disabled").count() > 0
    def toasts():
        return pg.locator(".el-message:visible").all_inner_texts()
    def away():
        pg.mouse.move(5, 530); pg.wait_for_timeout(400)
    def toast_wait():
        try: pg.locator(".el-message").first.wait_for(state="hidden", timeout=4500)
        except Exception: pass
        pg.wait_for_timeout(200)
    def color_of(label):
        # 读组件根(inline style 落根必红); inner input 走 --el-input-text-color var 双保险
        return fitem(label).evaluate(
            "el => { const t = el.querySelector('.el-input,.el-select,.el-date-editor');"
            " return t ? getComputedStyle(t).color : ''; }")

    # ══ U0 深链接+条件查询 ══
    pg.goto(f"{BASE}/?tab=audit&sub=tdae", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1200)
    pg.locator("#pane-tdae").locator(".el-form-item").filter(has_text="单位名称").first.locator("input").fill(UNIT)
    pg.locator("#pane-tdae").get_by_role("button", name="查询").click()
    pg.wait_for_timeout(900)
    rows = pg.locator("#pane-tdae .el-table__row")
    keys_seen = [rows.nth(i).inner_text().split("\n")[0].strip() for i in range(rows.count())]
    check("U0-deeplink-query", "sub=tdae" in pg.url and rows.count() == 4
          and set(keys_seen) == {str(v) for v in TB91S.values()},
          f"URL sub=tdae 保持={'sub=tdae' in pg.url}·行数={rows.count()}(预期 4)"
          f"·流水号集={sorted(keys_seen)}")

    def open_dlg(k):
        rows.filter(has_text=str(TB91S[k])).locator("button").filter(has_text="处理").first.click()
        pg.wait_for_timeout(1000)  # openDlg3 链式 iquery 2-3 发+bind

    def cancel_state(k, lbl):
        d = dlg()
        btn = d.locator("button").filter(has_text=lbl).first
        dis = btn.is_disabled()
        # 305 形制(实锚 run4/run5 双崩): wb-dsf-tip 不留 DOM 标签(el-tooltip 只渲染 trigger)
        # →note 断言=hover 内层实按钮→.el-popper:visible 读文
        btn.hover()
        pg.wait_for_timeout(600)
        pt = " ".join(pg.locator(".el-popper:visible").all_inner_texts())
        away()
        return dis, "P5 取消提交腿未移植挂账" in pt

    # ══ U1 key11 qxcl 回显 ══
    open_dlg("11")
    d = dlg()
    t_ok = d.locator(".el-dialog__title").inner_text() == "新签协议审核处理"
    ech = {
        "协议编号": dinput("协议编号").input_value(),
        "协议存放位置": dinput("协议存放位置").input_value(),
        "协议签订日期": dinput("协议签订日期").input_value(),
        "协议开始日期": dinput("协议开始日期").input_value(),
        "协议终止日期": dinput("协议终止日期").input_value(),
        "工资发放日": dinput("工资发放日").input_value(),
        "单位服务费月标准（元/人）": dinput("单位服务费月标准（元/人）").input_value(),
    }
    ech_ok = (ech["协议编号"] == "HTA335" and ech["协议存放位置"] == "夹具柜335"
              and ech["协议签订日期"] == "2026-01-10" and ech["协议开始日期"] == "2026-01-01"
              and ech["协议终止日期"] == "2027-01-01" and ech["工资发放日"] == "5"
              and ech["单位服务费月标准（元/人）"] == "100")
    unit_ok = UNIT in d.inner_text()
    # 审核内容/备注在 descriptions 内(非 form-item): 首个 descriptions=审核信息(唯一 input=atb913)
    a913 = d.locator(".el-descriptions").first.locator("input").first.input_value()
    st_ok = "审核通过（生效）" in d.inner_text()
    aeb = d.locator(".el-descriptions").last.locator("input").first.input_value()
    cd_ok, cn_ok = cancel_state("11", "取消新签")
    check("U1-qxcl-echo", t_ok and ech_ok and unit_ok and a913 == "" and st_ok and aeb == "协议备注335" and cd_ok and cn_ok,
          f"title={t_ok}·回显 8 字段={json.dumps(ech, ensure_ascii=False)} ok={ech_ok}"
          f"·单位名称回显={unit_ok}·审核内容(不即时拼串)='{a913}'·协议状态文案={st_ok}"
          f"·tb90 备注 aae013b 回显='{aeb}'·取消新签 disabled={cd_ok}·tip P5 挂账={cn_ok}")

    # ══ U2 四态校验 hit/no-hit ══
    away()
    pick("协议类别", "02 代理")
    pg.wait_for_timeout(600)
    t2 = " ".join(toasts())
    v2 = sel_text("协议类别")  # 选值在新 select 值 span; 清空后=placeholder 文本(非码表文案)
    hit_ok = ("【代理】的派遣协议" in t2 and "【提交审核】" in t2
              and "代理" not in v2 and "02" not in v2)
    toast_wait()  # hit toast 熄灭后再 no-hit 腿(防 3s toast 串扰假 FAIL)
    pick("协议类别", "03 政府雇员")
    pg.wait_for_timeout(600)
    t3 = " ".join(toasts())
    v3 = sel_text("协议类别")
    nohit_ok = ("派遣协议" not in t3) and ("政府雇员" in v3)
    check("U2-checkAtb904-dual", hit_ok and nohit_ok,
          f"hit: toast='{t2[:70]}' 选值清空='{v2}'={hit_ok}·no-hit('03'): 零四态 toast={('派遣协议' not in t3)}"
          f"·值保留='{v3}'={nohit_ok}·(atb90r='2' 支【提交审核】·atb900__ne 排自身·nin '5')")

    # ══ U3 日期序校验+拼串 onChange ══
    away()
    di6 = dinput("协议开始日期")
    di6.click(); di6.fill("2027-06-01"); di6.press("Enter"); pg.wait_for_timeout(600)
    t4 = " ".join(toasts())
    v6 = dinput("协议开始日期").input_value()
    d3_ok = ("协议开始日期应小于协议终止日期" in t4) and v6 == ""
    di5 = dinput("协议签订日期")
    di5.click(); di5.fill("2026-03-15"); di5.press("Enter"); pg.wait_for_timeout(600)
    a913b = d.locator(".el-descriptions").first.locator("input").first.input_value()
    echo_ok = a913b == f"{UNIT}于2026-03-15签订派遣协议，请审核"
    check("U3-chick906-echo913", d3_ok and echo_ok,
          f"开始>终止→toast='{t4[:50]}'+清='{v6}'={d3_ok}·拼串(qxcl js:293 verbatim)='{a913b}'={echo_ok}")

    # ══ U4 doChangeAtb90y 双态+aaReq 臂闸必录门 ══
    toast_wait()  # U3 日期序 toast 熄灭后再进(防串扰)
    away()
    pick("是否代发工资", "0 否")
    pg.wait_for_timeout(400)
    aa_disabled_0 = sel_disabled("代发情况")
    pick("是否代发工资", "1 是")
    pg.wait_for_timeout(400)
    aa_enabled = not sel_disabled("代发情况")
    aa_val = sel_text("代发情况")  # 清值后=placeholder 文本; 门真值由 gate toast 佐证(model null)
    d.get_by_role("button", name="再次提交").click()
    pg.wait_for_timeout(600)
    t5 = " ".join(toasts())
    gate_ok = "必录项未录入：代发情况" in t5
    after = psql(f"SELECT atb912 FROM tb91 WHERE atb910={TB91S['11']}")
    zw_ok = after == "4"
    check("U4-changeAtb90y-gate", aa_disabled_0 and aa_enabled and gate_ok and zw_ok,
          f"y='0'→aa disabled={aa_disabled_0}·y='1'→aa enabled('{aa_val}')={aa_enabled}"
          f"·aaReq 臂闸门 toast='{t5[:40]}'={gate_ok}·零写面(tb91 仍 {after})={zw_ok}"
          f"·setRequired 只在 onChange 臂闸=旧同形申报")
    d.get_by_role("button", name="关闭", exact=True).click(); pg.wait_for_timeout(400)

    # ══ U5 key12 xqcl 即时拼串+类别 ro ══
    open_dlg("12")
    d = dlg()
    t12 = d.locator(".el-dialog__title").inner_text() == "续签协议审核处理"
    a913c = d.locator(".el-descriptions").first.locator("input").first.input_value()
    echo12 = a913c == f"{UNIT}于2026-01-10续签派遣协议，请审核"
    ro = dinput("协议类别").evaluate("el => el.readOnly || el.disabled || el.closest('.el-input,.el-select')?.className.includes('is-disabled') || false")
    cd12, cn12 = cancel_state("12", "取消续签")
    check("U5-xqcl-echo", t12 and echo12 and ro and cd12 and cn12,
          f"title={t12}·回显即时拼串(xqcl js:290)='{a913c}'={echo12}·协议类别 ro={ro}"
          f"·取消续签 disabled={cd12}·tip P5={cn12}")
    d.get_by_role("button", name="关闭", exact=True).click(); pg.wait_for_timeout(400)

    # ══ U6 key13 bgcl 8 组标红 ══
    open_dlg("13")
    d = dlg()
    t13 = d.locator(".el-dialog__title").inner_text() == "变更协议审核处理"
    red_expect = {"是否代发工资(变更后)": True, "代发情况(变更后)": False,
                  "工资发放日(变更后)": True, "协议签订日期(变更后)": True,
                  "协议开始日期(变更后)": False, "协议终止日期(变更后)": True,
                  "单位服务费月标准(元/人)(变更后)": True, "个人承担服务费月标准(元/人)(变更后)": False}
    reds = {}
    for lbl, want in red_expect.items():
        c = color_of(lbl)
        reds[lbl] = (c == "rgb(255, 0, 0)")
    red_ok = all(reds[lbl] == want for lbl, want in red_expect.items())
    before_vals = dinput("工资发放日(变更前)").input_value() == "5"
    cd13, cn13 = cancel_state("13", "取消变更")
    check("U6-bgcl-bgred", t13 and red_ok and before_vals and cd13 and cn13,
          f"title={t13}·8 组标红逐对={json.dumps({k: ('红' if reds[k] else '黑') for k in reds}, ensure_ascii=False)}"
          f" ok={red_ok}(红5黑3=载入定格 bgRed·旧 != 宽松等)·变更前 ro 回显={before_vals}"
          f"·取消变更 disabled={cd13}·tip P5={cn13}")
    d.get_by_role("button", name="关闭", exact=True).click(); pg.wait_for_timeout(400)

    # ══ U7 key14 zzcl 必录门+写面 ══
    open_dlg("14")
    d = dlg()
    t14 = d.locator(".el-dialog__title").inner_text() == "终止协议审核处理"
    req_n = d.locator(".el-form-item.is-required").count()
    req_ok = req_n >= 2
    d.get_by_role("button", name="再次提交").click()
    pg.wait_for_timeout(600)
    t6 = " ".join(toasts())
    gate14 = "必录项未录入：终/中止解除日期、终/中止解除原因" in t6
    zw14 = psql(f"SELECT atb912||'|'||(SELECT atb90r FROM tb90 WHERE atb900={TB90_A})"
                f" FROM tb91 WHERE atb910={TB91S['14']}") == "4|3"
    cd14, cn14 = cancel_state("14", "取消终止")  # 保存前取(保存成功即 st.dlg=null 弹窗关)
    diu = dinput("终/中止解除日期")
    diu.click(); diu.fill("2026-12-20"); diu.press("Enter"); pg.wait_for_timeout(400)
    div = dinput("终/中止解除原因"); div.click(); div.fill("夹具终止原因335"); pg.wait_for_timeout(200)
    a913d = d.locator(".el-descriptions").first.locator("input").first.input_value()
    echo14 = a913d == f"{UNIT}于2026-12-20终止派遣协议，请审核"
    away()
    d.get_by_role("button", name="再次提交").click()
    pg.wait_for_timeout(700)
    mb = pg.locator(".el-message-box:visible")
    mb_text = mb.inner_text() if mb.count() else ""
    confirm_ok = "是否确认再次提交终止信息进行审核。" in mb_text
    mb.locator("button").filter(has_text="确定").first.click()
    pg.wait_for_timeout(1200)
    done = " ".join(toasts())
    save_ok = "处理完成！" in done
    dbv = psql(f"SELECT atb90r FROM tb90 WHERE atb900={TB90_A}")
    dbj = psql(f"SELECT atb912||'|'||aae013 FROM tb91 WHERE atb910={TB91S['14']}")
    db_ok = dbv == "2" and dbj.startswith("2|于")
    posts = CAP.get("i", [])
    posts_ok = len(posts) == 2 and all(c == SAVE_CODE for c, _ in posts)
    check("U7-zzcl-gate-save", t14 and req_ok and gate14 and zw14 and echo14 and confirm_ok
          and save_ok and db_ok and posts_ok and cd14,
          f"title={t14}·is-required×2={req_n}·空值门='{t6[:45]}'={gate14}·零写面(4|3)={zw14}"
          f"·拼串(zzcl js:24 verbatim)='{a913d}'={echo14}·confirm='{mb_text[:35]}'={confirm_ok}"
          f"·完成 toast='{done[:20]}'={save_ok}·psql tb90.atb90r={dbv}/tb91={dbj[:30]} ok={db_ok}"
          f"·interaction POST×2 全 {SAVE_CODE}={posts_ok}·取消终止 disabled={cd14}·tip P5={cn14}")

    # ══ U12 console ══
    check("U12-console", not errs, f"console 零 pageerror={not errs}{('; ' + errs[0][:80]) if errs else ''}")

# ══ S9 终清+SWEEP+audit+seq ══
for sql in [
    f"DELETE FROM tb91 WHERE atb910 IN ({tb91_in})",
    f"DELETE FROM tb92 WHERE atb920={TB92}",
    f"DELETE FROM tb90 WHERE atb900 IN ({TB90_A},{TB90_B})",
    f"DELETE FROM ab01 WHERE aab001={AAB}",
]:
    psql(sql)
sweep = psql(f"SELECT (SELECT count(*) FROM ab01 WHERE aab001={AAB})"
             f" || '|' || (SELECT count(*) FROM tb90 WHERE atb900 IN ({TB90_A},{TB90_B}))"
             f" || '|' || (SELECT count(*) FROM tb92 WHERE atb920={TB92})"
             f" || '|' || (SELECT count(*) FROM tb91 WHERE atb910 IN ({tb91_in}))")
T1 = {t: int(psql(f"SELECT count(*) FROM {t}")) for t in ["ab01", "tb90", "tb91", "tb92"]}
au = psql(f"SELECT action||'|'||count(*) FROM wb_audit_log WHERE id>{MAXID0} GROUP BY action")
check("S9-sweep-audit-seq", sweep == "0|0|0|0" and T1 == T0 and au == f"interaction:{SAVE_CODE}|2",
      f"SWEEP 五域={sweep}(预期 0|0|0|0)·census T0==T1={T1 == T0}"
      f"·audit 留痕窗={au}(预期 interaction:{SAVE_CODE}|2·留痕不清场·三闸不适用面=proc POST=0 CAP 自证)")
SEQ1 = {s: psql(f"SELECT last_value FROM {s}") for s in SEQS}
d2 = {s: (int(SEQ1[s]) - int(SEQ0[s])) if SEQ1[s].lstrip('-').isdigit() and SEQ0[s].lstrip('-').isdigit() else SEQ1[s]
      for s in SEQS}
nz = {s: v for s, v in d2.items() if v not in (0, "0")}
check("S9-seq", nz in ({"wb_audit_log_id_seq": 2}, {}),
      f"seq 账平={json.dumps(nz)}(预期 audit+2 余十一零·夹具显式键零发号·last_value NULL 形如实)")

fails = [k for k, v in S.items() if not v]
print(f"\n== ui335 {len(S) - len(fails)}/{len(S)} " + ("ALL PASS" if not fails else f"FAIL={fails}"))
raise SystemExit(1 if fails else 0)
