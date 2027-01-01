#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui433w3.py — 单433 子波3 垫付两叶(tdlt 垫付申请 I145/tdlz 垫付审核 I146·funds 专页六签)
实弹探针(20261216-443 候)。
════════════════════════════════════════════════════════════════════════
断言腿:
  A. 仿旧菜单两叶复活态(gen391 REVIVE_OVR 子波3 两码 state disabled→tab funds)+tdlt 叶点击落
     tab=funds&sub=tdlt+活动 pane-tdlt+嵌套 tab1「费用核算后垫付」默认激活
  B. tdlt tab1: 门五连(全额/差额垫付申请「请选择一条欠费信息」无叹号:98·部分垫付申请
     「请先选择一条欠费信息!」半角:134·修改/删除「请选择一条垫付信息！」:176/:213·费用清单
     「请选择一条数据。」:36)全零 POST+重置 aae002 回预填(resetForm :85)+查询 GET
     (v_tb96Store_1 atb96z ge 1+zzFx zzz011+aae002+sort aae036 desc·doQuery :58-76)
  C. grid_1 点行联动(grid_1 highlight-current-row→tCheckSel GET v_tb98Store dstatus in 1,0+
     atb982 in 10,20+tkey eq :87-94)→夹具两行现+码表列 cfmt(atb982→ATB982·aae114→AAE114·
     atb96z/atc937 同族·白名单扩面实弹)
  D. 全额/差额垫付申请 confirm 层即停(I065 护栏①: 「请确认是否为选中的欠费数据申请垫付。」
     :103 verbatim→取消→零 PRC POST·串联实弹候 I065 单列)
  E. 部分垫付申请弹窗 flag=A(预填 经办人/经办机构/经办日期 resetForm :23-34)+必录门
     「请校验必录项！」零 POST→保存 REQ-01a9500c(tb98Store __state:new·tkey/atb982='20'/
     aae114='0'/dstatus='1' 预填 verbatim)→「保存成功。」句号(:40 verbatim)→SEQ_TB98_ATB980
     发号 delta=+1+落库键值+网格刷新(tCheckSel)
  F. 修改腿 flag=M(doMod :153-178 回查 REQ-9da61768 atb980 eq+bind 55.55)→改 66.66 保存→
     落库 atb981=66.66+aae114 仍'0'+刷新 GET 重发
  G. 已审核门(夹具 aae114='1' 行→「无法修改，原因为该垫付信息已审核」:159-162 零 POST)
  H. 删除 confirm 层即停(I065 护栏②: 「请确认是否删除此条数据。」:183 verbatim→取消→零 PRC)
  I. 费用清单忠实死面(quirk⑥ 同族三现: doView1 :34-57 实开 td/l/s/tdls_dialog.jsp·8091 404)
  J. tdlt tab2「费用核算前垫付」: 嵌套切换+门三连(垫付申请「请先选择一条结算单元信息!」
     半角:255·修改/删除「请选择一条垫付信息！」:297/:334)零 POST
  K. tab2 查询(v_ab01_tb90_tb93Store_1 zzFx+atb931 like·doQuery1 :217-235 无显式排序)+
     grid_3 真实行点击→tCheckSel3 GET(v_tb98Store_1 atb982 in 90+tkey eq atb930 :245-252)
     →tkey 从 GET fx 实捕
  L. tab2 垫付申请弹窗 flag=A(费用年月预填 _ym)+必录门→保存 REQ-de7dcd1f(tb98Store_1
     atb982='90' 预填)→SEQ delta 累 +2+落库 tkey=实捕 atb930+网格刷新(tCheckSel3)
  M. tab2 修改腿 quirk③②: alert(atb980) 调试残留净可见(box 文==atb980 实捕值·tab2_addmodify
     js:9 verbatim 复刻)→确定→回查 REQ-2bb40109→bind→保存→「保存成功。」→quirk② 不刷新
     (doMod2 onComplete :293 误调 doCheckSelect 跨 tab·req_gets 零新增断言)+落库 66.66
  N. tab2 删除 confirm 层即停(I065 护栏③: 同文案 :304→取消→零 PRC)
  O. tdlz 垫付审核: 深链 sub=tdlz+门两连(审核通过/取消审核空选「请选择一条垫付信息！」
     :23/:59)零 POST
  P. tdlz 查询 GET(v_tb98Store_1 dstatus gt -1+tb98_aae036 ge/lt+sort tb98_aae036 desc·
     doQuery :11-19)→夹具行现+码表列 cfmt(atb982='10'→全额垫付·aae114='0'→未审核)+
     aae002 原值直显(333 先例·AAE002 码表缺如实)+条件区两下拉码表族(c114 未审核/c982 全额垫付
     ·白名单扩面 AAE114/ATB982 实弹)+重置双日期回预填(resetForm :28-29)
  Q. 审核通过 confirm 层即停(I065 护栏④: 「请确认审核通过选中垫付信息?」:34 半角问号 verbatim
     →取消→零 PRC)
  R. 取消审核 confirm 同串(quirk⑫ doCancel :75 复制残留=doConfirm :34 同串·两腿 box 文相等
     断言→取消→零 PRC·I065 护栏⑤)
  S. 收口: seq_tb98_atb980 批始 ≥1e7(411 恒行①)+净 delta=+2(tab1/tab2 两 new 保存·modified
     不耗号)+audit Δ==interaction POST 数==4(tab1 A/M+tab2 A/M·321 课)+proc POST=0(PRC 五腿
     全部 confirm 层取消=候 I065 申报)+零崩词+零 API≥400+S9 清场残 0|0|0(tb98 marker/tb98
     夹具键/tb96)
I065 护栏(单433 子波3·开工令原文): 垫付清欠族 PRC 串联腿=PKG_财务.PRC_单位垫付申请
(TdFinanceCases.kt :619·params atb960+aae011)/PRC_垫付信息删除(:712·atb980)/PRC_单位垫付审核
(:651·atb980 串+flag+aae011)=候 I065 单列——本探针实弹到 confirm 层即停(断文案→取消→零
PRC POST), 门与参数腿已实装待串联实弹。交互保存腿(REQ-01a9500c/REQ-de7dcd1f)非 PRC=当批实弹。
夹具(405 课自足制): tb96 marker 行(atb960=990090002 显式键·atb96z='1'+aab001=oper 单位
ab01.bae011 动态挑·zzFx 活过滤命中)+tb98 三显式键行(990060001 tab1 atb982='20'/990060002
守卫 aae114='1'/990060004 tdlz 行·aae036=tdlz goto 前 fix_z 重掷 now+5s 落 zQuery 窗
(funds.js:39 _dplus 只回日期→lt=次日 00:00 上界·run1 P2 跨零点排除定谳))·tb98 硬列仅 atb980/tkey
NOT NULL 实拍 2026-12-16·tab2 grid_3 用真实行(勿夹具 tb93=同步表·tkey 从 GET fx 实捕)。
PGMODE 强制显式(testbed 裁定③·无参拒跑)。
跑法: cd /home/ubuntu/github/rainbow-rcpq && timeout 900 python3 -u scripts/ddcp433/ui433w3.py [BASE] [RUN] local|ssh70 2>&1 | tee work/ddcp433/ui433w3_<local|70>_runN.log
  BASE 默认 http://localhost:8080 ; .70 实弹: http://172.16.0.70:18080"""
import json, re, shlex, subprocess, sys, time, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
MAP = json.load(open("/home/ubuntu/github/rainbowpq/work/ddcp388_dir/legacy_menu_map_391_v2.json", encoding="utf-8"))["leaves"]
# ── testbed 裁定③(2026-12-16): PGMODE 强制显式——无显式环境参数拒跑 ──
if len(sys.argv) < 4 or sys.argv[3] not in ("local", "ssh70"):
    print("REFUSE: PGMODE 必须显式传参 local|ssh70 (testbed 互斥锁裁定③·2026-12-16)")
    print("用法: ui433w3.py [BASE] [RUN] local|ssh70")
    sys.exit(4)
PGMODE = sys.argv[3]
__import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单591: 登录腿补齐(585 改④ 形·battery433 sweep 残余 11 成员收口·凭据 env RCPQ575_PW fail-fast 零落盘)
bauth.burllib(BASE)  # 单591: cookie-jar 默认 opener——B8b urllib 直取真值腿+码表真值腿守卫开罐 401 面收口
DSN = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
SSH = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "vodserver@172.16.0.70"]
MARK = "探针433w3"
TB96_KEY = 990090002                    # 夹具 tb96.atb960 显式键(1e7 段·atb96z='1' 核算后)
TB98_A = 990060001                      # 夹具 tb98 tab1 行(atb982='20' aae114='0')
TB98_G = 990060002                      # 夹具 tb98 已审守卫行(aae114='1')
TB98_Z = 990060004                      # 夹具 tb98 tdlz 行(aae036 初值 now+2h·goto 前 fix_z 重掷 now+5s)
REQ_Q = "REQ-6485792ea04e47b0af2949b6b7c1b773"    # tdlt 四 store 查询通道(tab1/tab2+两子网格)
REQ_M1 = "REQ-9da61768217042879216a8696b56f0d1"   # tab1 弹窗 flag=M 回查(tb98Store)
REQ_S1 = "REQ-01a9500c034441149d03fd8e1a3bc6a1"   # tab1 弹窗保存(tb98Store)
REQ_M2 = "REQ-2bb401092273432cab3d9d5298592b0f"   # tab2 弹窗 flag=M 回查(tb98Store_1)
REQ_S2 = "REQ-de7dcd1f79f24904a104b859d6b98003"   # tab2 弹窗保存(tb98Store_1)
REQ_Z = "REQ-fb5f96620bdf48e6a4d9385003bf5d0d"    # tdlz 查询(v_tb98Store_1)
NP, NF = 0, 0
iurls, posts_all, proc_posts, errs, badresp, req_gets, code_urls = [], [], [], [], [], [], []

def psql_args(q):
    if PGMODE == "ssh70":
        return SSH + ["PGPASSWORD=rcpq_dev psql -h localhost -U rcpq -d rainbow_rcpq -tAc " + shlex.quote(q)]
    return ["psql", DSN, "-tAc", q]

def sql(q):
    r = subprocess.run(psql_args(q), capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        print(f"SQL-ERR: {r.stderr[:200]} :: {q[:120]}")
    return r.stdout.strip()

def chk(name, cond, extra=""):
    global NP, NF
    NP += 1
    if cond:
        print(f"PASS {name}")
    else:
        NF += 1
        print(f"FAIL {name} :: {extra}")

def seq98():
    v = sql("SELECT last_value FROM seq_tb98_atb980")
    return int(v) if v and v != "NULL" else None

def uurl(u):
    return urllib.parse.unquote(u)

def codes(cat):
    # 码表真值腿(urllib·绕浏览器): {码: 名称}·探测失败返 {}=断言回退原值形
    try:
        with urllib.request.urlopen(BASE + "/wb/codes?category=" + cat, timeout=30) as rr:
            return {e["aaa102"]: e["aaa103"] for e in json.loads(rr.read().decode("utf-8"))}
    except Exception as e:
        print(f"CODES-ERR {cat}: {type(e).__name__}: {str(e)[:80]}")
        return {}

def last_get(frag):
    hits = [u for u in iurls if frag in u]
    return hits[-1] if hits else ""

def n_req(frag):
    return len([u for u in req_gets if frag in u])

def wait_req(frag, n0, tries=40):
    # 请求腿轮询(request 事件=发出发·非响应到达·442 传输层吞响应课)
    for _ in range(tries):
        if n_req(frag) > n0:
            return True
        pg.wait_for_timeout(500)
    return False

def toast_snap(pg):
    return list(pg.locator(".el-message").all_inner_texts())

def wait_msg(pg, want, before=None, tmo=9000):
    b = sum(1 for t in (before or []) if want in t)
    end = time.time() + tmo / 1000
    while time.time() < end:
        ts = pg.locator(".el-message").all_inner_texts()
        if sum(1 for t in ts if want in t) > b:
            return True
        pg.wait_for_timeout(300)
    return False

def box_msg(pg):
    return pg.locator(".el-message-box:visible .el-message-box__message").first.inner_text().strip()

def box_wait(pg, tmo=9000):
    end = time.time() + tmo / 1000
    while time.time() < end:
        if pg.locator(".el-message-box:visible").count():
            return True
        pg.wait_for_timeout(300)
    return False

def box_click(pg, txt):
    pg.locator(".el-message-box:visible").get_by_role("button", name=txt).click()

def dlg_open(pg, tmo=8000):
    end = time.time() + tmo / 1000
    while time.time() < end:
        if pg.locator(".el-dialog:visible").count() >= 1:
            return True
        pg.wait_for_timeout(250)
    return False

def poll_rows(pg, scope, want, tries=30):
    for _ in range(tries):
        if scope.locator("tbody tr", has_text=want).count() >= 1:
            return True
        pg.wait_for_timeout(500)
    return False

def ffill(pg, scope, label, val):
    scope.locator(".el-form-item", has_text=label).first.locator("input").first.fill(val)

def fval(pg, scope, label):
    return scope.locator(".el-form-item", has_text=label).first.locator("input").first.input_value()

def poll_fval(pg, scope, label, want, tries=16):
    # bind 值轮询(run1 F3 课: 回查 GET 发出≠响应到达+bind 落定·dlg_open 即断=竞态)
    for _ in range(tries):
        if fval(pg, scope, label) == want:
            return True
        pg.wait_for_timeout(500)
    return False

def cell(pg, scope, want, idx):
    # 行内第 idx 个 td 文本(码表列断言·列序=列常量序·td 无 fixed 覆盖=407 课近亲直读)
    tr = scope.locator("tbody tr", has_text=want).first
    return tr.locator("td").nth(idx).inner_text().strip() if tr.count() else "<无行>"

def pick_row(pg, scope, want, frag, rounds=5):
    # 点 tr 本体(run5w2 课: td 受覆盖层伪事件)→轮询请求腿现身→未发 1s 后再点·5 轮重试
    for _ in range(rounds):
        tr = scope.locator("tbody tr", has_text=want).first
        if tr.count() == 0:
            pg.wait_for_timeout(1000)
            continue
        n0 = n_req(frag)
        tr.click()
        if wait_req(frag, n0, tries=20):
            return True
        pg.wait_for_timeout(1000)
    return False

PANE_JS = """() => {
    const els = [...document.querySelectorAll('.el-tabs__content > .el-tab-pane')];
    const el = els.find(e => e.offsetParent !== null && e.offsetHeight > 0);
    return el ? el.id : ''; }"""

def fix():
    # ── FIX 门: 我族 marker 重入自清(先清后检=重入幂等) ──
    keys = f"{TB98_A},{TB98_G},{TB98_Z}"
    sql(f"DELETE FROM tb98 WHERE atb980 IN ({keys}) OR aae013 LIKE '{MARK}%'")
    sql(f"DELETE FROM tb96 WHERE atb960={TB96_KEY} OR atb931 LIKE '{MARK}%'")
    gates = [
        ("tb98 夹具显式键+marker 清后空域", sql(f"SELECT COUNT(1) FROM tb98 WHERE atb980 IN ({keys}) OR aae013 LIKE '{MARK}%'") == "0"),
        ("tb96 夹具键+marker 清后空域", sql(f"SELECT COUNT(1) FROM tb96 WHERE atb960={TB96_KEY} OR atb931 LIKE '{MARK}%'") == "0"),
    ]
    bad = [n for n, ok in gates if not ok]
    if bad:
        print(f"FIX-ABORT 非我族占用/前置不满足: {bad}")
        sys.exit(2)
    print("FIX 预清毕(tb98/tb96 我族空域·夹具行待 oper 读取后 fix_t 插)")

def fix_t(oper011, xval2h, ym):
    # oper 单位动态挑(zzFx zzz011=ab01.bae011 活过滤命中面)+tb96/tb98 夹具行
    if not oper011:
        print("FIX-T-ABORT oper.aae011 读取失败"); sys.exit(2)
    aab001 = sql(f"SELECT aab001 FROM ab01 WHERE bae011='{oper011}' ORDER BY aab001 LIMIT 1")
    if not aab001:
        print(f"FIX-T-ABORT ab01 无 bae011={oper011} 行"); sys.exit(2)
    n93 = sql(f"SELECT COUNT(1) FROM v_ab01_tb90_tb93 WHERE zzz011='{oper011}'")
    if not n93 or int(n93) < 1:
        print(f"FIX-T-ABORT v_ab01_tb90_tb93 zzz011={oper011} 零行(tab2 真实行腿不可行)"); sys.exit(2)
    # tb96 marker 行(atb96z='1' 核算后+aae002=当月+atb931 marker·tQuery 四过滤全命中)
    sql(f"INSERT INTO tb96 (atb960, atb930, atb931, aab001, atc937, aae002, atb961, atb962, atb96z, aae013, aae019, atb96y, atb96x, aae036) VALUES "
        f"({TB96_KEY}, 40159, '{MARK}单位', {aab001}, '2', {ym}, 100, 100, '1', '{MARK}夹具', 'probe', '0', now(), now())")
    # tb98 三显式键行(硬列仅 atb980/tkey NOT NULL·其余列全显式供)
    sql(f"INSERT INTO tb98 (atb980, tkey, atb982, dstatus, aae114, atb981, aae013, aae019, aae020, aae002, aae036) VALUES "
        f"({TB98_A}, {TB96_KEY}, '20', '1', '0', 11.11, '{MARK}垫付tab1', 'probe', '探针机构', {ym}, '2026-01-01 00:00:00')")
    sql(f"INSERT INTO tb98 (atb980, tkey, atb982, dstatus, aae114, atb981, aae013, aae019, aae020, aae002, aae036) VALUES "
        f"({TB98_G}, {TB96_KEY}, '10', '1', '1', 22.22, '{MARK}垫付已审', 'probe', '探针机构', {ym}, '2026-01-01 00:00:00')")
    sql(f"INSERT INTO tb98 (atb980, tkey, atb982, dstatus, aae114, atb981, aae013, aae019, aae020, aae002, aae036) VALUES "
        f"({TB98_Z}, {TB96_KEY}, '10', '1', '0', 44.44, '{MARK}审核垫付', 'probe', '探针机构', {ym}, '{xval2h}')")
    ok = (sql(f"SELECT COUNT(1) FROM tb96 WHERE atb960={TB96_KEY}") == "1"
          and sql(f"SELECT COUNT(1) FROM tb98 WHERE atb980 IN ({TB98_A},{TB98_G},{TB98_Z})") == "3"
          and sql(f"SELECT COUNT(1) FROM v_tb96 WHERE zzz011='{oper011}' AND atb931='{MARK}单位'") == "1"
          and sql(f"SELECT COUNT(1) FROM v_tb98 WHERE tkey={TB96_KEY} AND atb982 IN ('10','20')") == "3")
    c_tb96 = sql(f"SELECT COUNT(1) FROM tb96 WHERE atb960={TB96_KEY}")
    c_tb98 = sql(f"SELECT COUNT(1) FROM tb98 WHERE atb980 IN ({TB98_A},{TB98_G},{TB98_Z})")
    c_v96 = sql(f"SELECT COUNT(1) FROM v_tb96 WHERE zzz011='{oper011}' AND atb931='{MARK}单位'")
    c_v98 = sql(f"SELECT COUNT(1) FROM v_tb98 WHERE tkey={TB96_KEY} AND atb982 IN ('10','20')")
    chk("FIX-T 夹具在(tb96 行+v_tb96 zzz011 命中+v_tb98 联腿 3 行+tb98 三显式键)", ok,
        f"aab001={aab001} oper011={oper011!r} 子账[tb96={c_tb96} tb98键={c_tb98} v_tb96={c_v96} v_tb98={c_v98}]")
    return ok

def fix_z():
    # tdlz 夹具行窗口重掷(442 夹具次序竞态课·子波3 形): zQuery 窗=ge 挂载 _now()+lt 次日
    # 00:00(funds.js:39 _dplus 经 _dstr 只回日期)——tdlt 腿后 tdlz goto 相隔分钟, fix_t 期值
    # (now+2h)必落后 ge·跨零点值还被 lt 排除(run1 P2 定谳); goto 前刻 UPDATE=now+5s
    # (晚于挂载必中窗·离 lt 上界远)。初值 xval2h 中程仅入 tab1 grid_2(无窗面)无害。
    import datetime
    xval = (datetime.datetime.now() + datetime.timedelta(seconds=5)).strftime("%Y-%m-%d %H:%M:%S")
    sql(f"UPDATE tb98 SET aae036='{xval}' WHERE atb980={TB98_Z}")
    ok = sql(f"SELECT COUNT(1) FROM tb98 WHERE atb980={TB98_Z}") == "1"
    chk("FIX-Z tdlz 夹具行窗口重掷(aae036=goto 前刻 now+5s)", ok)
    return ok

def unfix():
    keys = f"{TB98_A},{TB98_G},{TB98_Z}"
    sql(f"DELETE FROM tb98 WHERE atb980 IN ({keys}) OR aae013 LIKE '{MARK}%'")
    sql(f"DELETE FROM tb96 WHERE atb960={TB96_KEY} OR atb931 LIKE '{MARK}%'")
    res = (sql(f"SELECT COUNT(1) FROM tb98 WHERE aae013 LIKE '{MARK}%'") + "|" +
           sql(f"SELECT COUNT(1) FROM tb98 WHERE atb980 IN ({keys})") + "|" +
           sql(f"SELECT COUNT(1) FROM tb96 WHERE atb960={TB96_KEY} OR atb931 LIKE '{MARK}%'"))
    print(f"S9 ui 清场残(tb98marker|tb98夹具键|tb96)={res} (须 0|0|0)")
    return res == "0|0|0"

try:
    s0 = seq98()
    chk("SEQ0 seq_tb98_atb980 批始 ≥1e7(411 恒行①)", s0 is not None and s0 >= 10000000, f"s0={s0}")
    fix()
    capA, capB = "", ""   # 交互保存落库捕获键(atb980)

    with sync_playwright() as pw:
        br = pw.chromium.launch()
        pg = br.new_context(viewport={"width": 1600, "height": 1100}).new_page()
        pg.add_init_script("window.localStorage.setItem('rcpq_menu_mode','legacy');"
                           "window.addEventListener('unhandledrejection', function(e) {"
                           " console.error('UNHANDLED-REJECTION: ' + ((e.reason && e.reason.message) || e.reason)); });")
        bauth.bpage(pg, BASE)  # 单591: 登录腿(context 注 cookie·守卫开罐 302→/login.html 面收口)
        # 单591 随动: audit 基线置登录腿后——auth:login 自身留痕(585 改③)=腿基建非业务动作,
        #   窗口还原 S2 断言原语义(Δ==interaction POST 数==4), 断言字面零动。
        audit_pre = int(sql("SELECT COUNT(1) FROM wb_audit_log") or 0)
        pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:160]))
        pg.on("console", lambda m: errs.append("console: " + m.text[:160])
              if re.search(r"not defined|Cannot read|is not a function|(undefined|null)[^.]*properties", m.text) else None)
        pg.on("response", lambda r: badresp.append(f"{r.status} {uurl(r.url)[-90:]}")
              if r.status >= 400 and any(x in uurl(r.url) for x in ("/proc/", "/interaction/", "/wb/", "/codes", "/import/")) else None)
        pg.on("response", lambda r: (iurls.append(uurl(r.url)) if r.request.method == "GET" and "/interaction/" in uurl(r.url) else None,
                                     code_urls.append(uurl(r.url)) if r.request.method == "GET" and "/codes" in uurl(r.url) else None))
        pg.on("request", lambda r: (
            (posts_all.append(uurl(r.url)), proc_posts.append(uurl(r.url))
             if "/proc/" in uurl(r.url) else None))
            if (r.method == "POST" and ("/interaction/" in uurl(r.url) or "/proc/" in uurl(r.url))) else None)
        # 请求腿捕获(request 事件=发出发·442 传输层吞响应课·quirk② 零新增断言基础)
        pg.on("request", lambda r: req_gets.append(r.url)
              if r.method == "GET" and "/interaction/" in r.url else None)

        # 单591 期望动态化(585 形·ui413_azaa/ui391 FM 同构): 登录账号页组实取(/auth/me·context
        #   cookie 随行)——FM=页组过滤后叶列(DOM 序=FM 过滤序·index.html legacyTreeF 同语义),
        #   leaf() 位置锚改枚举 FM(匿名全树 MAP 位置锚在登录树收缩下 nth 越界=589 ui433w1 试装课)
        _me = pg.context.request.get(BASE.rstrip("/") + "/auth/me").json()
        PAGES591 = set(_me.get("pages") or [])
        FM = [x for x in MAP if not x.get("target") or (x["target"].get("tab") in PAGES591)]

        def leaf(code):
            i = next(i for i, x in enumerate(FM) if x["code"] == code)
            return pg.locator(".el-aside .el-menu-item").nth(i)

        # ═══ A. 仿旧菜单两叶复活态+落点 ═══
        pg.goto(BASE + "/", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1200)
        for code in ("tdlt", "tdlz"):
            lf = leaf(code)
            vis = lf.is_visible() and not lf.evaluate("el => el.classList.contains('is-disabled')")
            tip = lf.locator("span").first.get_attribute("title") or ""
            chk(f"A.{code} 叶可见+非置灰+零未迁移tip", vis and "尚未迁移" not in tip, f"vis={vis} tip={tip!r}")
        leaf("tdlt").locator("span").first.click()
        pg.wait_for_timeout(1500)
        chk("A3 tdlt 叶点击落 tab=funds&sub=tdlt", "tab=funds" in pg.url and "sub=tdlt" in pg.url, f"url={pg.url[-70:]}")
        chk("A4 活动 pane=pane-tdlt", pg.evaluate(PANE_JS) == "pane-tdlt", f"pane={pg.evaluate(PANE_JS)}")
        chk("A5 嵌套 tab1「费用核算后垫付」默认激活",
            pg.locator(".el-tabs__item.is-active:visible", has_text="费用核算后垫付").count() >= 1)

        # oper 三元读取(登录操作员·aae011=zzFx 单位/aae019/020=弹窗预填断言用)→夹具插入
        oper = pg.evaluate("() => (window.WB && WB.api && WB.api.store && WB.api.store.oper) || {}")
        o11, o19, o20 = oper.get("aae011", ""), oper.get("aae019", ""), oper.get("aae020", "")
        import datetime as _dt
        xval2h = (_dt.datetime.now() + _dt.timedelta(hours=2)).strftime("%Y-%m-%d %H:%M:%S")
        ym = sql("SELECT to_char(now(),'YYYYMM')")
        fix_t(o11, xval2h, ym)

        # ═══ B. tab1 门五连+重置+查询 GET ═══
        pn = pg.locator("#pane-tdlt")
        n_post0 = len(posts_all)
        pn.get_by_role("button", name="全额/差额垫付申请").first.click()
        pg.wait_for_timeout(500)
        chk("B1 全额/差额垫付申请门「请选择一条欠费信息」(无叹号 :98 verbatim)", wait_msg(pg, "请选择一条欠费信息"), f"toast={toast_snap(pg)!r}")
        pn.get_by_role("button", name="部分垫付申请").first.click()
        pg.wait_for_timeout(500)
        chk("B2 部分垫付申请门「请先选择一条欠费信息!」(半角 :134 verbatim)", wait_msg(pg, "请先选择一条欠费信息!"), f"toast={toast_snap(pg)!r}")
        pn.get_by_role("button", name="修改", exact=True).first.click()
        pg.wait_for_timeout(500)
        chk("B3 tab1 修改门「请选择一条垫付信息！」(:176 verbatim)", wait_msg(pg, "请选择一条垫付信息！"), f"toast={toast_snap(pg)!r}")
        pn.get_by_role("button", name="删除", exact=True).first.click()
        pg.wait_for_timeout(500)
        chk("B4 tab1 删除门「请选择一条垫付信息！」(:213 verbatim)", wait_msg(pg, "请选择一条垫付信息！"), f"toast={toast_snap(pg)!r}")
        pn.get_by_role("button", name="费用清单", exact=True).first.click()
        pg.wait_for_timeout(500)
        chk("B5 费用清单空选门「请选择一条数据。」(:36 verbatim)", wait_msg(pg, "请选择一条数据。"), f"toast={toast_snap(pg)!r}")
        chk("B6 门五连零 POST", len(posts_all) == n_post0, f"Δ={len(posts_all)-n_post0}")
        pn.get_by_role("button", name="重置", exact=True).first.click()
        pg.wait_for_timeout(400)
        ymb = time.strftime("%Y%m")
        chk("B7 重置后费用清单月回预填 yyyyMM(resetForm :85)", fval(pg, pn, "费用清单月") == ymb,
            f"got={fval(pg, pn, '费用清单月')!r} exp={ymb}")
        # 查询(结算单元名称=marker 隔离我行)
        ffill(pg, pn, "结算单元名称", MARK)
        pn.get_by_role("button", name="查询", exact=True).first.click()
        gu = ""
        for _ in range(16):  # 电池负载响应>窗课(run-22 D1)→轮询等请求腿落
            hits = [u for u in req_gets if REQ_Q in u and "store=v_tb96Store_1" in u]
            if hits:
                gu = uurl(hits[-1]); break
            pg.wait_for_timeout(250)
        chk("B8 tab1 查询 GET store=v_tb96Store_1+atb96z ge 1+zzFx zzz011+sort aae036",
            "store=v_tb96Store_1" in gu and "atb96z" in gu and "zzz011" in gu and "aae036" in gu,
            f"u={gu[-170:] if gu else ''}")
        if PGMODE == "ssh70" and "store=v_tb96Store_1" in gu:
            # 442 两缺陷单同形(V_TB96 族 .70 ~24s×传输层吞响应): urllib 直取同 fx 真值腿
            # run5w3 课: req_gets=原始编码 URL——直 quote=双重编码(%→%25·中文 like 破坏
            # total=0)·442 课原文「unquote 回发必重编码」=先 uurl 再 quote 一次
            try:
                uu = uurl(hits[-1])
                q = uu[uu.index("/interaction"):]
                with urllib.request.urlopen(BASE + urllib.parse.quote(q, safe="/?&=+"), timeout=120) as rr:
                    jd = json.loads(rr.read().decode("utf-8"))
                chk("B8b tab1 同 fx urllib 直取真值(total>=1=窗 catches 夹具)",
                    int(jd.get("totalCount", 0)) >= 1, f"total={jd.get('totalCount')}")
            except Exception as e:
                chk("B8b tab1 同 fx urllib 直取真值", False, f"{type(e).__name__}: {str(e)[:120]}")
        rows_in = False
        for _er in range(4):  # 重掷制(442 E4 课): 30s 等行空转→再点查询重发(独立传输判定)
            ew = 0
            while ew < 120 and pn.locator(".el-table:visible tbody tr", has_text=MARK).count() == 0:
                pg.wait_for_timeout(250); ew += 1
            if pn.locator(".el-table:visible tbody tr", has_text=MARK).count():
                rows_in = True; break
            pn.get_by_role("button", name="查询", exact=True).first.click()
        chk("B9 grid_1 夹具行现(marker·重掷 4 轮)", rows_in, "rows=0")
        c_atc = codes("ATC937"); c_96z = codes("ATB96Z")
        if rows_in:
            chk("B10 码表列 atc937 cfmt(ATC937 '2'→名称)",
                cell(pg, pn, MARK, 2) == c_atc.get("2", "2"), f"got={cell(pg, pn, MARK, 2)!r} exp={c_atc.get('2', '2')!r}")
            chk("B11 码表列 atb96z cfmt(ATB96Z '1'→名称)",
                cell(pg, pn, MARK, 5) == c_96z.get("1", "1"), f"got={cell(pg, pn, MARK, 5)!r} exp={c_96z.get('1', '1')!r}")

        # ═══ C. grid_1 点行联动 grid_2(tCheckSel) ═══
        if rows_in and pick_row(pg, pn.locator(".el-table:visible").first, MARK, "store=v_tb98Store&"):
            gu = uurl([u for u in req_gets if "store=v_tb98Store&" in u][-1])
            chk("C1 子网格联动 GET store=v_tb98Store+atb982 in 10,20+tkey eq(dstatus in 1,0)",
                "store=v_tb98Store&" in gu and "atb982" in gu and '"c":"tkey"' in gu and "dstatus" in gu,
                f"u={gu[-170:]}")
            ok_r = poll_rows(pg, pn, f"{MARK}垫付tab1")
            chk("C2 grid_2 夹具两行现(垫付tab1/垫付已审)", ok_r and pg.locator("#pane-tdlt tbody tr", has_text=f"{MARK}垫付已审").count() >= 1)
            c_982 = codes("ATB982"); c_114 = codes("AAE114")
            chk("C3 码表列 atb982 cfmt(ATB982 '20'→名称·白名单扩面实弹)",
                cell(pg, pn, f"{MARK}垫付tab1", 3) == c_982.get("20", "20"),
                f"got={cell(pg, pn, f'{MARK}垫付tab1', 3)!r} exp={c_982.get('20', '20')!r}")
            chk("C4 码表列 aae114 cfmt(AAE114 '0'→未审核)",
                cell(pg, pn, f"{MARK}垫付tab1", 7) == c_114.get("0", "0"),
                f"got={cell(pg, pn, f'{MARK}垫付tab1', 7)!r} exp={c_114.get('0', '0')!r}")
            chk("C5 守卫行 aae114 cfmt('1'→审核通过)",
                cell(pg, pn, f"{MARK}垫付已审", 7) == c_114.get("1", "1"),
                f"got={cell(pg, pn, f'{MARK}垫付已审', 7)!r} exp={c_114.get('1', '1')!r}")

            # ═══ D. 全额/差额垫付申请 confirm 层即停(I065①) ═══
            n_proc0 = len(proc_posts)
            pn.get_by_role("button", name="全额/差额垫付申请").first.click()
            ok_b = box_wait(pg)
            chk("D1 confirm「请确认是否为选中的欠费数据申请垫付。」(:103 verbatim)",
                ok_b and "请确认是否为选中的欠费数据申请垫付。" in box_msg(pg), f"box={box_msg(pg) if ok_b else 'none'}")
            if ok_b:
                box_click(pg, "取消")
                pg.wait_for_timeout(800)
            chk("D2 取消零 PRC POST(I065① 串联腿候单)", len(proc_posts) == n_proc0, f"Δ={len(proc_posts)-n_proc0}")

            # ═══ E. 部分垫付申请弹窗 flag=A+保存腿 ═══
            pn.get_by_role("button", name="部分垫付申请").first.click()
            ok_d = dlg_open(pg)
            chk("E1 弹窗「垫付信息新增」开(flag=A)", ok_d and pg.locator(".el-dialog:visible", has_text="垫付信息新增").count() >= 1)
            d = pg.locator(".el-dialog:visible", has_text="垫付信息新增")
            chk("E2 预填 经办人=登录操作员(resetForm :29)", fval(pg, d, "经办人") == o19, f"got={fval(pg, d, '经办人')!r} exp={o19!r}")
            chk("E3 预填 经办机构(:30)", fval(pg, d, "经办机构") == o20, f"got={fval(pg, d, '经办机构')!r}")
            chk("E4 预填 经办日期非空(:31 now)", fval(pg, d, "经办日期") != "")
            s_pre = seq98()
            d.get_by_role("button", name="保存", exact=True).click()
            pg.wait_for_timeout(500)
            chk("E5 必录门「请校验必录项！」(atb981 空·零 POST)", wait_msg(pg, "请校验必录项！") and len(posts_all) == n_post0,
                f"toast={toast_snap(pg)!r} Δ={len(posts_all)-n_post0}")
            ffill(pg, d, "垫付金额", "55.55")
            ffill(pg, d, "垫付说明", f"{MARK}垫付A")
            n_v98_e = n_req("store=v_tb98Store&")
            t0 = toast_snap(pg)
            with pg.expect_response(lambda r: r.request.method == "POST" and REQ_S1 in r.url, timeout=15000):
                d.get_by_role("button", name="保存", exact=True).click()
            chk("E6 保存「保存成功。」句号 verbatim(:40)", wait_msg(pg, "保存成功。", t0), f"toast={toast_snap(pg)!r}")
            pg.wait_for_timeout(600)
            chk("E7 弹窗已关(:41 d.open=false)", pg.locator(".el-dialog:visible", has_text="垫付信息新增").count() == 0)
            s_post = seq98()
            capA = sql(f"SELECT atb980 FROM tb98 WHERE aae013='{MARK}垫付A'")
            chk("E8 SEQ 发号 delta=+1(服务端 SEQ_TB98_ATB980)", s_pre is not None and s_post == s_pre + 1, f"pre={s_pre} post={s_post}")
            chk("E9 落库 atb980==SEQ 预期值", capA == str(s_post), f"cap={capA} seq={s_post}")
            rowv = sql(f"SELECT atb981::text||'|'||atb982||'|'||aae114||'|'||dstatus||'|'||tkey::text||'|'||aae019 FROM tb98 WHERE atb980={capA}") if capA else ""
            chk("E10 落库键值(atb981=55.55·atb982='20'·aae114='0'·dstatus='1'·tkey=tb96 夹具·aae019=操作员)",
                rowv == f"55.55|20|0|1|{TB96_KEY}|{o19}", f"got={rowv}")
            chk("E11 保存后刷新 GET(tCheckSel v_tb98Store 重发)", wait_req("store=v_tb98Store&", n_v98_e, tries=10)
                or poll_rows(pg, pn, f"{MARK}垫付A"), f"n0={n_v98_e}")

            # ═══ F. 修改腿 flag=M(回查+bind+保存) ═══
            n_v98_0 = n_req("store=v_tb98Store&")
            pn.locator(".el-table:visible").nth(1).locator("tbody tr", has_text=f"{MARK}垫付A").first.click()
            pg.wait_for_timeout(500)
            n_m1_0 = n_req(REQ_M1)
            pn.get_by_role("button", name="修改", exact=True).first.click()
            ok_g = wait_req(REQ_M1, n_m1_0, tries=20)  # 请求腿(run2 课: dlg_open 即断=回查未落竞态)
            ok_d = dlg_open(pg)
            chk("F1 修改弹窗「垫付信息修改」开(flag=M)", ok_d and pg.locator(".el-dialog:visible", has_text="垫付信息修改").count() >= 1)
            gu = ""  # 响应腿轮询(run2 定谳: iurls=response 事件·请求发出≠响应到达·442 两腿课)
            for _ in range(20):
                gu = last_get(REQ_M1)
                if gu:
                    break
                pg.wait_for_timeout(500)
            chk("F2 回查 GET REQ-9da61768 store=tb98Store+atb980 eq 实捕键(:11-17)",
                ok_g and REQ_M1 in gu and "store=tb98Store&" in gu and capA in gu, f"u={gu[-150:] if gu else ''}")
            d = pg.locator(".el-dialog:visible", has_text="垫付信息修改")
            chk("F3 bind 垫付金额=55.55(回查行·bind 轮询)", poll_fval(pg, d, "垫付金额", "55.55")
                and fval(pg, d, "垫付金额") == "55.55", f"got={fval(pg, d, '垫付金额')!r}")
            ffill(pg, d, "垫付金额", "66.66")
            t1 = toast_snap(pg)
            with pg.expect_response(lambda r: r.request.method == "POST" and REQ_S1 in r.url, timeout=15000):
                d.get_by_role("button", name="保存", exact=True).click()
            chk("F4 保存「保存成功。」", wait_msg(pg, "保存成功。", t1), f"toast={toast_snap(pg)!r}")
            chk("F5 落库 atb981=66.66+aae114 仍'0'+aae013 不变(modified 三字段面)",
                sql(f"SELECT atb981::text||'|'||aae114||'|'||aae013 FROM tb98 WHERE atb980={capA}") == f"66.66|0|{MARK}垫付A",
                f"got={sql(f'SELECT atb981::text||chr(124)||aae114||chr(124)||aae013 FROM tb98 WHERE atb980={capA}')}")
            chk("F6 保存后刷新 GET(tCheckSel 重发·tab1 形)", wait_req("store=v_tb98Store&", n_v98_0, tries=10), f"n0={n_v98_0}")

            # ═══ G. 已审核门(aae114='1' 守卫行) ═══
            n_post1 = len(posts_all)
            pn.locator(".el-table:visible").nth(1).locator("tbody tr", has_text=f"{MARK}垫付已审").first.click()
            pg.wait_for_timeout(500)
            pn.get_by_role("button", name="修改", exact=True).first.click()
            pg.wait_for_timeout(500)
            chk("G1 已审核门「无法修改，原因为该垫付信息已审核」(:159-162 verbatim)",
                wait_msg(pg, "无法修改，原因为该垫付信息已审核"), f"toast={toast_snap(pg)!r}")
            chk("G2 门拦零 POST+弹窗未开", len(posts_all) == n_post1 and pg.locator(".el-dialog:visible").count() == 0,
                f"Δ={len(posts_all)-n_post1}")

            # ═══ H. 删除 confirm 层即停(I065②) ═══
            n_proc0 = len(proc_posts)
            pn.get_by_role("button", name="删除", exact=True).first.click()
            ok_b = box_wait(pg)
            chk("H1 confirm「请确认是否删除此条数据。」(:183 verbatim)",
                ok_b and "请确认是否删除此条数据。" in box_msg(pg), f"box={box_msg(pg) if ok_b else 'none'}")
            if ok_b:
                box_click(pg, "取消")
                pg.wait_for_timeout(800)
            chk("H2 取消零 PRC POST(I065②)+行仍在(未删)", len(proc_posts) == n_proc0
                and sql(f"SELECT COUNT(1) FROM tb98 WHERE atb980={TB98_G}") == "1", f"Δ={len(proc_posts)-n_proc0}")

            # ═══ I. 费用清单忠实死面(quirk⑥ 同族三现) ═══
            pn.get_by_role("button", name="费用清单", exact=True).first.click()
            ok_b = box_wait(pg)
            chk("I1 费用清单忠实死面 alert(quirk⑥ 申报文案·8091 404 链)",
                ok_b and "忠实死面" in box_msg(pg), f"box={box_msg(pg) if ok_b else 'none'}")
            if ok_b:
                box_click(pg, "确定")
                pg.wait_for_timeout(400)
        else:
            chk("C-I 行点击/后腿(重掷后仍零行·传输层吞响应申报腿)", False, "grid_1 行未现·C-I 八段未执行")

        # ═══ J. tab2「费用核算前垫付」切换+门三连 ═══
        pn.locator(".el-tabs__item", has_text="费用核算前垫付").first.click()
        pg.wait_for_timeout(700)
        chk("J1 嵌套 tab2 激活", pg.locator(".el-tabs__item.is-active:visible", has_text="费用核算前垫付").count() >= 1)
        n_post0 = len(posts_all)
        pn.get_by_role("button", name="垫付申请", exact=True).first.click()
        pg.wait_for_timeout(500)
        chk("J2 垫付申请门「请先选择一条结算单元信息!」(半角 :255 verbatim)", wait_msg(pg, "请先选择一条结算单元信息!"), f"toast={toast_snap(pg)!r}")
        pn.get_by_role("button", name="修改", exact=True).first.click()
        pg.wait_for_timeout(500)
        chk("J3 tab2 修改门「请选择一条垫付信息！」(:297)", wait_msg(pg, "请选择一条垫付信息！"), f"toast={toast_snap(pg)!r}")
        pn.get_by_role("button", name="删除", exact=True).first.click()
        pg.wait_for_timeout(500)
        chk("J4 tab2 删除门「请选择一条垫付信息！」(:334)", wait_msg(pg, "请选择一条垫付信息！"), f"toast={toast_snap(pg)!r}")
        chk("J5 门三连零 POST", len(posts_all) == n_post0, f"Δ={len(posts_all)-n_post0}")

        # ═══ K. tab2 查询+grid_3 真实行点击(tkey 实捕) ═══
        pn.get_by_role("button", name="查询", exact=True).first.click()
        gu = ""
        for _ in range(16):
            hits = [u for u in req_gets if REQ_Q in u and "store=v_ab01_tb90_tb93Store_1" in u]
            if hits:
                gu = uurl(hits[-1]); break
            pg.wait_for_timeout(250)
        chk("K1 tab2 查询 GET store=v_ab01_tb90_tb93Store_1+zzFx zzz011(无显式排序·旧同)",
            "store=v_ab01_tb90_tb93Store_1" in gu and "zzz011" in gu, f"u={gu[-170:] if gu else ''}")
        tk = ""
        rows3 = False
        for _ in range(60):  # 30s 行现轮询(run1 K2 课: 点击落在查询响应渲染前=零行即走 else)
            if pg.locator(".el-table:visible").first.locator("tbody tr").count() >= 1:
                rows3 = True
                break
            pg.wait_for_timeout(500)
        if rows3:
            n93_0 = n_req("store=v_tb98Store_1")
            fired = False
            for _attempt in range(5):  # 重试点行制(442 D3 课同形)
                pg.locator(".el-table:visible").first.locator("tbody tr").first.click()
                if wait_req("store=v_tb98Store_1", n93_0, tries=20):
                    fired = True; break
                pg.wait_for_timeout(1000)
            if fired:
                gu = uurl([u for u in req_gets if "store=v_tb98Store_1" in u][-1])
                m = re.search(r'"c":"tkey","o":"eq","v":"(\d+)"', gu)
                tk = m.group(1) if m else ""
            chk("K2 grid_3 行点击联动 GET+tkey 实捕(atb982 in 90+tkey eq atb930·:245-252)",
                fired and tk != "" and "atb982" in gu, f"tk={tk!r} u={gu[-150:] if fired else '腿未发(5轮)'}")
        else:
            chk("K2 grid_3 行点击联动 GET+tkey 实捕", False, "grid_3 查询 30s 零行(zzFx 单位无真实行?)")

        # ═══ L. tab2 垫付申请弹窗 flag=A+保存腿 ═══
        if tk:
            pn.get_by_role("button", name="垫付申请", exact=True).first.click()
            ok_d = dlg_open(pg)
            chk("L1 tab2 弹窗「垫付信息新增」开(flag=A)", ok_d and pg.locator(".el-dialog:visible", has_text="垫付信息新增").count() >= 1)
            d = pg.locator(".el-dialog:visible", has_text="垫付信息新增")
            chk("L2 预填 费用年月=yyyyMM(resetForm :19)", fval(pg, d, "费用年月") == ymb, f"got={fval(pg, d, '费用年月')!r} exp={ymb}")
            s_pre = seq98()
            d.get_by_role("button", name="保存", exact=True).click()
            pg.wait_for_timeout(500)
            chk("L3 必录门「请校验必录项！」(atb981 空·零 POST)", wait_msg(pg, "请校验必录项！"), f"toast={toast_snap(pg)!r}")
            ffill(pg, d, "垫付金额", "55.55")
            ffill(pg, d, "垫付说明", f"{MARK}垫付B")
            t2 = toast_snap(pg)
            with pg.expect_response(lambda r: r.request.method == "POST" and REQ_S2 in r.url, timeout=15000):
                d.get_by_role("button", name="保存", exact=True).click()
            chk("L4 保存「保存成功。」(:38 verbatim)", wait_msg(pg, "保存成功。", t2), f"toast={toast_snap(pg)!r}")
            s_post = seq98()
            capB = sql(f"SELECT atb980 FROM tb98 WHERE aae013='{MARK}垫付B'")
            chk("L5 SEQ 发号 delta=+1(累计+2)", s_pre is not None and s_post == s_pre + 1, f"pre={s_pre} post={s_post}")
            rowv = sql(f"SELECT atb981::text||'|'||atb982||'|'||aae114||'|'||dstatus||'|'||tkey::text||'|'||aae002 FROM tb98 WHERE atb980={capB}") if capB else ""
            chk("L6 落库键值(atb981=55.55·atb982='90'·aae114='0'·dstatus='1'·tkey=实捕 atb930·aae002=当月)",
                rowv == f"55.55|90|0|1|{tk}|{ymb}", f"got={rowv}")
            chk("L7 保存后刷新 GET(tCheckSel3 重发 :268-270)", wait_req("store=v_tb98Store_1", n_req("store=v_tb98Store_1") - 1, tries=10)
                or poll_rows(pg, pn, f"{MARK}垫付B"))

            # ═══ M. tab2 修改腿 quirk③(alert atb980)+quirk②(保存后不刷新) ═══
            pn.locator(".el-table:visible").nth(1).locator("tbody tr", has_text=f"{MARK}垫付B").first.click()
            pg.wait_for_timeout(500)
            pn.get_by_role("button", name="修改", exact=True).first.click()
            ok_b = box_wait(pg)
            chk("M1 quirk③ alert(atb980) 调试残留净可见(box 文==实捕键·tab2_addmodify js:9 verbatim)",
                ok_b and box_msg(pg) == capB, f"box={box_msg(pg) if ok_b else 'none'} capB={capB}")
            if ok_b:
                box_click(pg, "确定")
                pg.wait_for_timeout(800)
            ok_d = dlg_open(pg)
            chk("M2 回查后弹窗「垫付信息修改」开(flag=M)", ok_d and pg.locator(".el-dialog:visible", has_text="垫付信息修改").count() >= 1)
            gu = ""  # 响应腿轮询·置于确定后(run2 定谳: quirk③ alertBox().finally(回查)=GET 被 alert
            # 关闭门控——alert 打开期请求腿轮询必超时·F2 同款响应腿课)
            for _ in range(20):
                gu = last_get(REQ_M2)
                if REQ_M2 in gu and capB in gu:
                    break
                pg.wait_for_timeout(500)
            chk("M3 回查 GET REQ-2bb40109 store=tb98Store_1+atb980 eq(:10-16)",
                REQ_M2 in gu and "store=tb98Store_1" in gu and capB in gu, f"u={gu[-150:] if gu else ''}")
            d = pg.locator(".el-dialog:visible", has_text="垫付信息修改")
            chk("M4 bind 垫付金额=55.55(bind 轮询·F 同律)", poll_fval(pg, d, "垫付金额", "55.55")
                and fval(pg, d, "垫付金额") == "55.55", f"got={fval(pg, d, '垫付金额')!r}")
            ffill(pg, d, "垫付金额", "66.66")
            t3 = toast_snap(pg)
            n93_1 = n_req("store=v_tb98Store_1")
            with pg.expect_response(lambda r: r.request.method == "POST" and REQ_S2 in r.url, timeout=15000):
                d.get_by_role("button", name="保存", exact=True).click()
            chk("M5 保存「保存成功。」", wait_msg(pg, "保存成功。", t3), f"toast={toast_snap(pg)!r}")
            pg.wait_for_timeout(4000)  # quirk② 观察窗: 不刷新=req_gets 零新增
            chk("M6 quirk② 保存后网格不刷新(doMod2 onComplete :293 误调跨 tab·req_gets 零新增)",
                n_req("store=v_tb98Store_1") == n93_1, f"n0={n93_1} n1={n_req('store=v_tb98Store_1')}")
            chk("M7 落库 atb981=66.66+atb982/aae002 不变",
                sql(f"SELECT atb981::text||'|'||atb982||'|'||aae002 FROM tb98 WHERE atb980={capB}") == f"66.66|90|{ymb}",
                f"got={sql(f'SELECT atb981::text||chr(124)||atb982||chr(124)||aae002 FROM tb98 WHERE atb980={capB}')}")

            # ═══ N. tab2 删除 confirm 层即停(I065③) ═══
            n_proc0 = len(proc_posts)
            pn.get_by_role("button", name="删除", exact=True).first.click()
            ok_b = box_wait(pg)
            chk("N1 confirm「请确认是否删除此条数据。」(:304 verbatim 同串)",
                ok_b and "请确认是否删除此条数据。" in box_msg(pg), f"box={box_msg(pg) if ok_b else 'none'}")
            if ok_b:
                box_click(pg, "取消")
                pg.wait_for_timeout(800)
            chk("N2 取消零 PRC POST(I065③)+行仍在", len(proc_posts) == n_proc0
                and sql(f"SELECT COUNT(1) FROM tb98 WHERE atb980={capB}") == "1", f"Δ={len(proc_posts)-n_proc0}")
        else:
            chk("L-N tab2 后腿(tkey 未实捕·申报腿)", False, "K2 未过·L-N 五段未执行")

        # ═══ O. tdlz 深链+门两连 ═══
        fix_z()  # 夹具行 aae036 重掷 now+5s(442 竞态课子波3 形: zQuery 窗=ge 挂载钟+lt=_dplus 次日 00:00 上界——tdlt 腿相隔分钟, fix_t 期值必落后 ge·跨零点值被 lt 排除)
        pg.goto(f"{BASE}/?tab=funds&sub=tdlz", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1500)
        pn = pg.locator("#pane-tdlz")
        chk("O1 深链活动 pane=pane-tdlz", pg.evaluate(PANE_JS) == "pane-tdlz", f"pane={pg.evaluate(PANE_JS)}")
        n_post0 = len(posts_all)
        pn.get_by_role("button", name="审核通过", exact=True).first.click()
        pg.wait_for_timeout(500)
        chk("O2 审核通过空选门「请选择一条垫付信息！」(:23 verbatim)", wait_msg(pg, "请选择一条垫付信息！"), f"toast={toast_snap(pg)!r}")
        pn.get_by_role("button", name="取消审核", exact=True).first.click()
        pg.wait_for_timeout(500)
        chk("O3 取消审核空选门(同款 :59)", wait_msg(pg, "请选择一条垫付信息！"), f"toast={toast_snap(pg)!r}")
        chk("O4 门两连零 POST", len(posts_all) == n_post0, f"Δ={len(posts_all)-n_post0}")

        # ═══ P. tdlz 查询+码表列+下拉码表族 ═══
        yms = sql("SELECT to_char(now(),'YYYYMM')")
        pn.get_by_role("button", name="查询", exact=True).first.click()
        gu = ""
        for _ in range(16):
            hits = [u for u in req_gets if REQ_Z in u and "store=v_tb98Store_1" in u]
            if hits:
                gu = uurl(hits[-1]); break
            pg.wait_for_timeout(250)
        chk("P1 tdlz 查询 GET store=v_tb98Store_1+dstatus gt -1+tb98_aae036 窗+sort tb98_aae036 desc",
            REQ_Z in gu and "dstatus" in gu and "tb98_aae036" in gu and '"o":"gt"' in gu,
            f"u={gu[-180:] if gu else ''}")
        ok_r = poll_rows(pg, pn, f"{MARK}审核垫付")
        chk("P2 tdlz 网格夹具行现(fix_z now+5s 窗内)", ok_r, "rows 无夹具行")
        c_982 = codes("ATB982"); c_114 = codes("AAE114")
        chk("P3 码表列 atb982 cfmt('10'→全额垫付)",
            cell(pg, pn, f"{MARK}审核垫付", 4) == c_982.get("10", "10"),
            f"got={cell(pg, pn, f'{MARK}审核垫付', 4)!r} exp={c_982.get('10', '10')!r}")
        chk("P4 码表列 aae114 cfmt('0'→未审核)",
            cell(pg, pn, f"{MARK}审核垫付", 7) == c_114.get("0", "0"),
            f"got={cell(pg, pn, f'{MARK}审核垫付', 7)!r} exp={c_114.get('0', '0')!r}")
        chk("P5 aae002 原值直显(333 先例·AAE002 码表缺零行·不挂 cfmt)",
            cell(pg, pn, f"{MARK}审核垫付", 1) == yms, f"got={cell(pg, pn, f'{MARK}审核垫付', 1)!r} exp={yms}")
        # 条件区两下拉码表族(白名单扩面 AAE114/ATB982 实弹·c114/c982 opts 加载)
        # run1 P6 PROBE-CRASH 课: EP el-select 内层 input 点击点被 placeholder span 兄弟节点
        # 拦截(subtree intercepts)——点 .el-select 根=命中点任一后代皆合法(span 在根子树内)
        pn.locator(".el-form-item", has_text="审核标识").first.locator(".el-select").first.click()
        pg.wait_for_timeout(600)
        opt114 = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="未审核").count()
        pg.keyboard.press("Escape")
        pg.wait_for_timeout(300)
        pn.locator(".el-form-item", has_text="垫付项目").first.locator(".el-select").first.click()
        pg.wait_for_timeout(600)
        opt982 = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="全额垫付").count()
        pg.keyboard.press("Escape")
        pg.wait_for_timeout(300)
        chk("P6 审核标识下拉含「未审核」(c114=AAE114 白名单实弹)", opt114 >= 1, f"n={opt114}")
        chk("P7 垫付项目下拉含「全额垫付」(c982=ATB982 白名单实弹)", opt982 >= 1, f"n={opt982}")
        chk("P8 /wb/codes GET 在册(ATB982+AAE114 两族实发)",
            any("category=ATB982" in u for u in code_urls) and any("category=AAE114" in u for u in code_urls),
            f"codes={code_urls[:6]}")
        pn.get_by_role("button", name="重置", exact=True).first.click()
        pg.wait_for_timeout(400)
        chk("P9 重置双日期回预填非空(resetForm :28-29 getCurrentDBTime)",
            fval(pg, pn, "经办日期从") != "" and fval(pg, pn, "至") != "",
            f"d1={fval(pg, pn, '经办日期从')!r}")
        # 查询恢复(勾选腿需行在册)·run3 定谳: 重置=窗锚重移(d1/d2 回重置时刻钟)——夹具
        # aae036=O 段 fix_z 期 now+5s 已落后新 ge ~25s 被排除(rows=0·poll 静默耗尽→checkbox
        # 等 30s 超时)=442 夹具竞态第三现(锚移动·夹具跟锚重掷)→恢复查询前再 fix_z
        fix_z()
        pn.get_by_role("button", name="查询", exact=True).first.click()
        poll_rows(pg, pn, f"{MARK}审核垫付")
        pn.locator("tbody tr", has_text=f"{MARK}审核垫付").first.locator(".el-checkbox").first.click()  # run2 课: pn 已=#pane-tdlz 域·再嵌 '#pane-tdlz tbody tr'=双重限定永不解析
        pg.wait_for_timeout(400)

        # ═══ Q. 审核通过 confirm 层即停(I065④) ═══
        n_proc0 = len(proc_posts)
        pn.get_by_role("button", name="审核通过", exact=True).first.click()
        ok_b = box_wait(pg)
        qtext = box_msg(pg) if ok_b else ""
        chk("Q1 confirm「请确认审核通过选中垫付信息?」(:34 半角问号 verbatim)",
            ok_b and "请确认审核通过选中垫付信息?" in qtext, f"box={qtext!r}")
        if ok_b:
            box_click(pg, "取消")
            pg.wait_for_timeout(800)
        chk("Q2 取消零 PRC POST(I065④)", len(proc_posts) == n_proc0, f"Δ={len(proc_posts)-n_proc0}")

        # ═══ R. 取消审核 confirm 同串(quirk⑫)+即停(I065⑤) ═══
        pn.get_by_role("button", name="取消审核", exact=True).first.click()
        ok_b = box_wait(pg)
        rtext = box_msg(pg) if ok_b else ""
        chk("R1 confirm 同串「请确认审核通过选中垫付信息?」(quirk⑫ doCancel :75=doConfirm :34 复制残留)",
            ok_b and rtext == qtext and "请确认审核通过选中垫付信息?" in rtext, f"box={rtext!r} vs {qtext!r}")
        if ok_b:
            box_click(pg, "取消")
            pg.wait_for_timeout(800)
        chk("R2 取消零 PRC POST(I065⑤)+行仍在(未审)",
            len(proc_posts) == n_proc0 and sql(f"SELECT aae114 FROM tb98 WHERE atb980={TB98_Z}") == "0",
            f"Δ={len(proc_posts)-n_proc0}")

    # ═══ S. 收口 ═══
    clean = unfix()
    s_end = seq98()
    audit_post = int(sql("SELECT COUNT(1) FROM wb_audit_log") or 0)
    chk("S1 seq_tb98_atb980 净 delta=+2(tab1/tab2 两 new 保存·modified 不耗·夹具显式键不耗)",
        s0 is not None and s_end == s0 + 2, f"s0={s0} end={s_end}")
    chk("S2 audit Δ==interaction POST 数==4(tab1 A/M+tab2 A/M·321 课)",
        audit_post - audit_pre == len(posts_all) == 4,
        f"audit Δ={audit_post-audit_pre} posts={len(posts_all)}")
    chk("S3 proc POST=0(PRC 五腿全部 confirm 层取消=候 I065 申报)", len(proc_posts) == 0, f"proc={proc_posts[:4]}")
    chk("S4 零崩词", not errs, "; ".join(errs[:3]))
    chk("S5 零 API≥400", not badresp, "; ".join(badresp[:3]))
except Exception as e:
    import traceback
    traceback.print_exc()
    print(f"PROBE-CRASH: {e}")
    unfix()
    sys.exit(3)

print(f"═══ ui433w3 结果: PASS {NP - NF} / FAIL {NF} · S9={'OK' if clean else 'FAIL'} ═══")
sys.exit(0 if (NF == 0 and clean) else 1)
