# -*- coding: utf-8 -*-
"""ui345.py — 345 批(波 A az 档案域批)T2 第二层 UI 级实弹·playwright 真点击
(ui339/ui337 形制延续·315/317/321/331 课形制: #pane-* 选择器/poll 行数/toast_wait/
深链接自动 load 不依赖·wb-dsf-tip 内层实按钮点击)

腿册(夹具带 900034500-900034699 UI 子段 530-549=与 probe345 501-521 及既有五带互斥·
  零序列消耗腿为主·真点击写面=删除 1×REQ-e6b5df95+jybj 弹窗保存 1×__isNew 服务端发号):
  S0  带定界重入自清+夹具: ac01[531 张UAT345C=TC90 拦目标/532 李UAT345D=UI 删目标]
      +tc90[541 aac001=531=门拦夹具]+ab01[533 夹具单位甲345 parentid 非占位=azad 面]
      +T0/audit maxid/seq snap 先拍
  U0  深链接 ?tab=query&sub=azba+内层激活态=个人基本信息(单357 起页签栏仅存此一页签)
  U1  [357 修订] tab 族门关断言: 页签 pane 数=1+教育背景/工作简历 tab 计数=0
      (346 裁③翻案·旧 page_init :30-31 无条件 removeChild=运行态不可达→默认不渲染;
      原「点教育背景→静默强回」断言随翻案休眠: azbaGate 单页签形永不触发=预期自核)
  U2  检索 张UAT345C→「命中 1 行」+表单自动载入首行(姓名 input disabled=旧 jsid setDisabled)
  U3  ★TC90 门拦腿真点击: 删除→error toast「该人员已经签订了派遣协议，不能删除基本信息！」
      (旧 azba_cont.js :61-67 verbatim)+零 POST+psql void 恒 '0'(零真域写面实证)
  U4  [357 修订] 检索 李UAT345D→表单载入(检索腿保留)+教育背景 tab 不存在(计数=0)
      +零新 GET(原「tab2 激活+ac0dStore 查询」随翻案休眠: azbaLoad0 永不可达)
  U5  [357 修订] jybj 弹窗 UI 入口不可达: tab2「新增」按钮计数=0+窗口期零 POST
      (原「弹窗保存链+__isNew 发号」随翻案休眠: 死 tab 内 tab2add=旧侧镜像;
      数据面 REQ-azba_dialog_jybj_save 通道仍在册=probe345 W1 API 层实弹维持·351 M23 形)
  U6  ★删除腿 confirm 链真点击: 删除→mbox「该操作不能回退，确定删除该人员信息？」(verbatim)
      →确定→「删除成功！」+POST=恰 1×REQ-e6b5df95+psql bae_void='1'+重检索「命中 0 行」
      +空态 div 先检索并载入员工行=EQ1 UI 级实拍
  U7  azad 深链接 ?tab=approval&sub=azad+tab 族门: 未选中点变更历史→warning
      「请先选择一条基本信息！」(旧 azad_cont.js verbatim)+强回结果列表
  U8  azad 单位查询 夹具单位甲345→1 行→点行→tab2 激活+ab06Store GET→详细→弹窗
      「单位基本信息查询--详细」(建面激活·旧死弹窗申报面)+ab01Store_detail GET→关闭
  U12 console 零 pageerror
  S9  终清(带定界+ac0d/ac0b 子行按 aac001 域)+SWEEP 全零+audit 留痕窗(段内 delta=1 POST
      ·user 值如实陈列)+seq 账平([357 修订] ac0d 0=U5 休眠零发号·audit+1=仅 U6 删除 POST)
修订史: 20261213-358 单357 T2=U1/U4/U5/S9 四断言随 azba tab 族门关翻案修订
      (修订前原版留底 work/ddcp357/ui345_pre357.py.bak·diff 随回执)
运行: python3 scripts/ddcp345/ui345.py (自仓根可复跑·stdout-only)
"""
import json, pathlib, re, subprocess, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright

OUT = pathlib.Path("/home/ubuntu/github/rainbow-rcpq/work/ddcp345")
BASE = "http://localhost:8080"
BLO, BHI = 900034500, 900034699
FX03, FX04, UN3 = 900034531, 900034532, 900034533   # ac01 拦目标/删目标+ab01 夹具单位
T90 = 900034541                                      # tc90 门拦夹具
UNIT = "夹具单位甲345"
E6 = "REQ-e6b5df9509a14ad79fb8d57e9e8092e3"
JYBJ = "REQ-azba_dialog_jybj_save"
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

# ══ S0 重入自清+夹具+基线 ══
for t, cond in [("ac0d", f"aac001 IN ({FX03},{FX04})"),
                ("ac0b", f"aac001 IN ({FX03},{FX04})"),
                ("tc90", f"atc900={T90} OR aac001 IN ({FX03},{FX04})"),
                ("ac01", f"aac001 BETWEEN {BLO} AND {BHI}"),
                ("ab01", f"aab001={UN3}")]:
    psql(f"DELETE FROM {t} WHERE {cond}")
SEQS = ["seq_ac0d_aac0d0", "seq_ac0b_aac0b0", "wb_audit_log_id_seq",
        "seq_ac01_aac001", "seq_tc90_atc900"]
SEQ0 = {s: int(psql(f"SELECT last_value FROM {s}") or 0) for s in SEQS}
MAXID0 = int(psql("SELECT coalesce(max(id),0) FROM wb_audit_log"))
T0 = {t: int(psql(f"SELECT count(*) FROM {t}")) for t in ["ac01", "ac0d", "ac0b", "tc90", "ab01"]}
pgerr = [o for o in [
    psql(f"INSERT INTO ac01 (aac001, aac003, aae00b, bae_void) VALUES ({FX03}, '张UAT345C', 'U345C', '0')"),
    psql(f"INSERT INTO ac01 (aac001, aac003, aae00b, bae_void) VALUES ({FX04}, '李UAT345D', 'U345D', '0')"),
    psql(f"INSERT INTO tc90 (atc900, aac001, aae100) VALUES ({T90}, {FX03}, '1')"),
    psql(f"INSERT INTO ab01 (aab001, aab004, parentid, bae011) VALUES ({UN3}, '{UNIT}', 'P345ROOT', '900000931')"),
] if o.startswith("PGERR")]
ok_ins = not pgerr
gate1 = all(BLO <= k <= BHI for k in [FX03, FX04, UN3, T90])
band = (psql(f"SELECT (SELECT count(*) FROM ac01 WHERE aac001 IN ({FX03},{FX04}))"
             f" || '|' || (SELECT count(*) FROM tc90 WHERE atc900={T90})"
             f" || '|' || (SELECT count(*) FROM ab01 WHERE aab001={UN3})"))
check("S0-fixtures", ok_ins and gate1 and band == "2|1|1",
      f"夹具带={band}(预期 2|1|1)·pgerrs={json.dumps(pgerr, ensure_ascii=False)}·闸1 键全落带={gate1}"
      f"·T0={json.dumps(T0)}·maxid0={MAXID0}·seq0={json.dumps(SEQ0)}")
if not (ok_ins and gate1 and band == "2|1|1"):
    print("ABORT: S0 夹具带不齐(fail-fast·不进 UI 面)"); raise SystemExit(1)

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(viewport={"width": 1600, "height": 1000})
    pg = ctx.new_page()
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:200]))
    def on_req(r):
        try:
            u = urllib.parse.unquote(r.url)
            if "/interaction/" in u:
                seg = u.split("/interaction/")[1].split("?")[0]
                if r.method == "POST":   # run5 课: POST 的 store 在 JSON body 非 URL→post_data 解析
                    try: st = (json.loads(r.post_data or "{}").get("store")) or ""
                    except Exception: st = "?"
                    CAP.setdefault("POST", []).append((seg, st))
                else:
                    qs = urllib.parse.parse_qs(u.split("?")[1]) if "?" in u else {}
                    CAP.setdefault("GET", []).append((seg, (qs.get("store") or [""])[0]))  # run3 课: request 事件参数=Request 本体(.method)
        except Exception:
            pass
    pg.on("request", on_req)
    def toast(txt):
        t = pg.locator(".el-message").filter(has_text=txt)
        t.first.wait_for(state="visible", timeout=6000)
        return t.count()
    def active_tab(scope):
        it = scope.locator(".el-tabs__item.is-active")
        return (it.first.text_content() or "").strip()

    # ══ U0 query 页+真点击顶层 azba 页签(run1 课: query.js onMountedAll 深链接只映射
    #    st.grids 键=azba form 面不在册→sub=azba 静默 no-op·真点击顶层页签=合法路径) ══
    pg.goto(f"{BASE}/?tab=query", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1200)
    pg.get_by_role("tab", name="员工档案变更(azba)").click()
    pg.wait_for_timeout(800)
    pane = pg.locator("#pane-azba")
    check("U0-deeplink", pane.is_visible() and active_tab(pane) == "个人基本信息",
          f"?tab=query→真点击顶层「员工档案变更(azba)」·#pane-azba visible={pane.is_visible()}"
          f"·内层激活页签={active_tab(pane)}(预期 个人基本信息=azba.tab 初始 '1')")

    # ══ U1 tab 族门关断言(单357 翻案: 346 裁③建面激活→门关形·旧 page_init :30-31
    #    无条件 removeChild=运行态 tab 族不可达→新侧默认不渲染·原「点教育背景→静默强回」
    #    断言随翻案休眠: azbaGate/before-leave 单页签形永不触发=预期自核·rev 20261213-358) ══
    n_tab = pane.locator(".el-tabs__item").count()
    n_edu = pane.get_by_role("tab", name="教育背景").count()
    n_gz = pane.get_by_role("tab", name="工作简历").count()
    check("U1-tabs-gate-closed", n_tab == 1 and n_edu == 0 and n_gz == 0
          and active_tab(pane) == "个人基本信息",
          f"tab 栏 pane 数={n_tab}(预期 1=仅个人基本信息·旧运行态精确一致·用户旧侧实测"
          f"「页面能开·学历/工作经历两 tab 打不开」)·教育背景 tab={n_edu}(预期 0)"
          f"·工作简历 tab={n_gz}(预期 0)·激活页签={active_tab(pane)}"
          f"(azbaGate 永不触发=单页签形自核·零代码改动)")

    # ══ U2 检索 张UAT345C→命中 1 行+表单自动载入(姓名 disabled) ══
    pane.locator("input[placeholder*='前缀']").fill("张UAT345C")
    pane.get_by_role("button", name="查询").click()
    n2 = toast("命中 1 行")
    pg.wait_for_timeout(600)
    nm = pane.locator(".el-form-item").filter(has_text=re.compile(r"^姓名$")).first.locator("input")
    check("U2-search-load", n2 >= 1 and nm.is_disabled(),
          f"命中 toast={n2}(>=1)·姓名 input disabled={nm.is_disabled()}"
          f"(预期 True=旧 jsid setDisabled 语义·aac001 非空·run2 课: filter 姓名 恰中检索"
          f"form-item(下拉现值文本)=strict violation→锚 ^姓名$ 全文等值)")

    # ══ U3 ★TC90 门拦腿(真点击·零写面实证) ══
    posts0 = list(CAP.get("POST", []))
    pane.get_by_role("button", name="删除", exact=True).first.click()
    n3 = toast("该人员已经签订了派遣协议，不能删除基本信息！")
    pg.wait_for_timeout(800)
    posts_u3 = [x for x in CAP.get("POST", []) if x not in posts0]
    v3 = psql(f"SELECT bae_void FROM ac01 WHERE aac001={FX03}")
    check("U3-tc90-gate-block", n3 >= 1 and not posts_u3 and v3 == "0",
          f"门拦 toast={n3}(>=1·旧 azba_cont.js :61-67 verbatim)·POST={posts_u3}"
          f"(预期 0=门拦即 return 零请求)·ac01[{FX03}].bae_void={v3}(恒 '0'=零真域写面)")

    # ══ U4 检索 李UAT345D+表单载入(检索腿保留)＋tab2 门关不存在断言
    #    (原「教育背景激活+ac0dStore GET+空网格」随翻案休眠: tab 不在→azbaLoad0 永不可达
    #    =零查询·rev 20261213-358) ══
    pane.locator("input[placeholder*='前缀']").fill("李UAT345D")
    pane.get_by_role("button", name="查询").click()
    toast("命中 1 行"); pg.wait_for_timeout(600)
    gets4 = list(CAP.get("GET", []))
    n_edu4 = pane.get_by_role("tab", name="教育背景").count()
    nm4 = pane.locator(".el-form-item").filter(has_text=re.compile(r"^姓名$")).first.locator("input")
    pg.wait_for_timeout(800)
    gets_u4 = [g for g in CAP.get("GET", []) if g not in gets4]
    check("U4-tab2-closed", n_edu4 == 0 and active_tab(pane) == "个人基本信息"
          and nm4.is_disabled() and not gets_u4,
          f"教育背景 tab={n_edu4}(预期 0=pane 不存在)·激活页签={active_tab(pane)}"
          f"(预期仍 个人基本信息=检索载入不换页签)·姓名 input disabled={nm4.is_disabled()}"
          f"(检索腿保留=载入成功实锚)·窗口期 GET={gets_u4}(预期空=azbaLoad0 永不可达)")

    # ══ U5 jybj 弹窗 UI 入口不可达(单357 修订: 原「新增→弹窗→保存→POST jybj+__isNew 发号」
    #    随翻案休眠: 死 tab 内 tab2add 键不可达=旧侧镜像·数据面 REQ-azba_dialog_jybj_save
    #    通道仍在册(interactions.json·probe345 W1 API 层实弹维持)=数据面活·UI 入口死
    #    =351 M23 判死形同构·rev 20261213-358) ══
    n_add5 = pane.get_by_role("button", name="新增", exact=True).count()
    posts5 = list(CAP.get("POST", []))
    pg.wait_for_timeout(600)
    posts_u5 = [x for x in CAP.get("POST", []) if x not in posts5]
    check("U5-jybj-entry-closed", n_add5 == 0 and not posts_u5,
          f"tab2「新增」按钮计数={n_add5}(预期 0=死 tab 内 tab2add 不可达=旧侧镜像)"
          f"·窗口期 POST={posts_u5}(预期 0)·数据面 REQ-azba_dialog_jybj_save 通道仍在册"
          f"(probe345 W1 API 层实弹维持)")

    # ══ U6 ★删除腿 confirm 链(真点击·唯一 UI 写 POST; 先真点击回 tab1=305 形) ══
    pane.get_by_role("tab", name="个人基本信息").click()
    pg.wait_for_timeout(600)
    posts6 = list(CAP.get("POST", []))

    # ══ U6 ★删除腿 confirm 链(真点击·唯一 UI 写 POST) ══
    posts6 = list(CAP.get("POST", []))
    pane.get_by_role("button", name="删除", exact=True).first.click()
    mb = pg.locator(".el-message-box:visible")
    mb.wait_for(state="visible", timeout=6000)
    mtx = mb.inner_text()
    ok_txt = "该操作不能回退，确定删除该人员信息？" in mtx
    mb.get_by_role("button", name="确定").click()
    n6 = toast("删除成功！")
    pg.wait_for_timeout(600)
    posts_u6 = [x for x in CAP.get("POST", []) if x not in posts6]
    v6 = psql(f"SELECT bae_void FROM ac01 WHERE aac001={FX04}")
    # 重检索=UI 级 EQ1(逻辑删后查询不见)
    pane.locator("input[placeholder*='前缀']").fill("李UAT345D")
    pane.get_by_role("button", name="查询").click()
    n6b = toast("命中 0 行")
    pg.wait_for_timeout(600)
    empty_div = pane.locator("div").filter(has_text="先检索并载入员工行").last.is_visible()
    check("U6-delete-confirm-chain", ok_txt and n6 >= 1 and posts_u6 == [(E6, "ac01Store")]
          and v6 == "1" and n6b >= 1 and empty_div,
          f"confirm 文案 verbatim={ok_txt}·「删除成功！」toast={n6}·POST={posts_u6}"
          f"(恰 1×REQ-e6b5df95 ac01Store=写面唯一入口)·psql bae_void={v6}(预期 '1'=铁律8)"
          f"·重检索「命中 0 行」={n6b}·空态 div={empty_div}(EQ1 UI 级=旧物理删等价面)")

    # ══ U7 azad 深链接+tab 族门(未选中) ══
    pg.goto(f"{BASE}/?tab=approval&sub=azad", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)
    ap = pg.locator("#pane-azad")
    ap.locator(".el-form-item").filter(has_text="单位名称").first.locator("input").fill(UNIT)
    ap.get_by_role("button", name="查询").click()
    pg.wait_for_timeout(1000)
    gets7 = list(CAP.get("GET", []))
    ap.get_by_role("tab", name="变更历史").click()
    w7 = pg.locator(".el-message").filter(has_text="请先选择一条基本信息！")
    w7.first.wait_for(state="visible", timeout=6000)
    n7 = w7.count()
    check("U7-azad-tab-gate", active_tab(ap) == "结果列表" and n7 >= 1,
          f"未选中点变更历史: warning toast={n7}(>=1·旧 azad_cont.js verbatim"
          f"「请先选择一条基本信息！」)·激活页签={active_tab(ap)}(预期 强回 结果列表)")

    # ══ U8 azad 行单选+tab2 激活+详细弹窗(建面激活) ══
    row = ap.locator(".el-table__row").filter(has_text=UNIT).first
    row.click()
    pg.wait_for_timeout(600)
    gets8 = list(CAP.get("GET", []))
    ap.get_by_role("tab", name="变更历史").click()
    pg.wait_for_timeout(1000)
    gets_u8a = [g for g in CAP.get("GET", []) if g not in gets7]
    tab2_ok = active_tab(ap) == "变更历史" and any(g[1] == "ab06Store" for g in gets_u8a)
    ap.get_by_role("tab", name="结果列表").click()
    pg.wait_for_timeout(400)
    posts8 = list(CAP.get("POST", []))
    ap.get_by_role("button", name="详细", exact=True).first.click()
    pg.wait_for_timeout(1000)
    dd = pg.locator(".el-dialog:visible").filter(has_text="单位基本信息查询--详细")
    det_ok = dd.count() >= 1
    det_unit = dd.locator(".el-descriptions__cell").filter(has_text=UNIT).count() >= 1 if det_ok else False
    gets_u8b = [g for g in CAP.get("GET", []) if g not in gets7 and g[1] == "ab01Store_detail"]
    dd.get_by_role("button", name="关闭", exact=True).click()  # 305 课: 弹窗双关闭键(header aria-label=关闭此对话框+footer=关闭)→exact 区分
    pg.wait_for_timeout(600)
    closed = dd.count() == 0 or not dd.first.is_visible()
    posts_u8 = [x for x in CAP.get("POST", []) if x not in posts8]
    check("U8-azad-detail-dialog", tab2_ok and det_ok and det_unit and len(gets_u8b) >= 1
          and closed and not posts_u8,
          f"选中后 tab2 激活+ab06Store GET={tab2_ok}·详细弹窗开={det_ok}"
          f"(title 单位基本信息查询--详细·建面激活腿)·单位名值在={det_unit}"
          f"·ab01Store_detail GET={len(gets_u8b)}·关闭={closed}"
          f"·azad 面 POST={posts_u8}(预期 0=纯读面)")

    # ══ U12 console 零 pageerror ══
    check("U12-console", not errs, f"pageerror={errs}(预期空)")

# ══ S9 终清+SWEEP+audit 留痕窗+seq 账平 ══
for t, cond in [("ac0d", f"aac001 IN ({FX03},{FX04})"),
                ("ac0b", f"aac001 IN ({FX03},{FX04})"),
                ("tc90", f"atc900={T90} OR aac001 IN ({FX03},{FX04})"),
                ("ac01", f"aac001 BETWEEN {BLO} AND {BHI}"),
                ("ab01", f"aab001={UN3}")]:
    psql(f"DELETE FROM {t} WHERE {cond}")
sweep = {t: int(psql(f"SELECT count(*) FROM {t} WHERE {c}")) for t, c in [
    ("ac01", f"aac001 BETWEEN {BLO} AND {BHI}"),
    ("ac0d", f"aac001 IN ({FX03},{FX04})"), ("ac0b", f"aac001 IN ({FX03},{FX04})"),
    ("tc90", f"atc900={T90} OR aac001 IN ({FX03},{FX04})"), ("ab01", f"aab001={UN3}")]}
SEQ1 = {s: int(psql(f"SELECT last_value FROM {s}") or 0) for s in SEQS}
deltas = {s: SEQ1[s] - SEQ0[s] for s in SEQS}
au = psql(f"SELECT action||'|'||coalesce(aae011,'␀') FROM wb_audit_log WHERE id>{MAXID0} "
          f"AND action LIKE 'interaction:%' ORDER BY id")
check("S9-sweep", all(v == 0 for v in sweep.values()),
      f"SWEEP={json.dumps(sweep)}(带定界全零·用毕即清)·UI 写面声明: 删除 1×E6(夹具 531 带"
      f"域键)·[357 修订] jybj 弹窗腿随门关翻案休眠=零发号·零真域触碰·audit 留痕不清场")
check("S9-seq-audit", deltas["seq_ac0d_aac0d0"] == 0 and deltas["wb_audit_log_id_seq"] == 1
      and deltas["seq_ac0b_aac0b0"] == 0 and deltas["seq_ac01_aac001"] == 0
      and deltas["seq_tc90_atc900"] == 0,
      f"seq 账平={json.dumps(deltas)}([357 修订] 预期 ac0d 0=U5 休眠零发号·audit+1=仅 U6"
      f"删除 1 POST(U3 门拦零+U5 入口死零)·ac0b/ac01/tc90 零消耗)·audit 留痕窗(user 如实): {au}")

fails = [k for k, v in S.items() if not v]
print(f"\n== ui345 {len(S) - len(fails)}/{len(S)} " + ("ALL PASS" if not fails else f"FAIL={fails}"))
raise SystemExit(1 if fails else 0)
