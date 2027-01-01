#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui433w2.py — 单433 子波2 资金四叶(tdls/tdld/tdlw/tdlc·funds 专页)实弹探针(20261216-442)。
════════════════════════════════════════════════════════════════════════
断言腿:
  A. 仿旧菜单四叶复活态(gen391 REVIVE_OVR 子波2 四码 state disabled→tab funds)+叶点击落
     tab=funds&sub=tdls+深链 ?tab=funds&sub=tdlw|tdlc 直落
  B. tdls 到账（个人）: 人门「请先查询个人信息！」(cont.js:46 verbatim·零 POST)→捞人弹窗
     检索夹具→pick→旧 doSelectForm1 重查形(v_tc90_tb90_tb93Store atc900=X + tb97Store 自动查
     :26 doQuery1)→新增弹窗 atb974 预填 now(resetForm :49)→保存「保存成功。」句号 verbatim
     (addmodify.js:61)→SEQ 发号 delta=+1+落库键值(atb971/atb973=parseFloat 联动+atb976='2'
     +dstatus='1')→删除腿 TB9A 守卫 GET(v_tb9a_grStore_1)+dstatus='-1' 逻辑删(:95)
  C. tdld 到账（个人转账确认）: pick 不自动查(:32 注释=零 tb97Store_1 GET)→单位池查询
     (aab004 marker like)→夹具行现→到账确认 confirm(:116 verbatim)→落库八字段+atb976='2'
     (:126-134)→刷新走 doQuery1 单位池=行离场(quirk① hoisting)→已确认查询行回归→取消确认
     落库 atc900='-1'+七字段 IS NULL+atb976='1'(:167-175·Oracle ''=NULL 同末态)→守卫腿
     (atb972>0 夹具→「…已经核销的，进行确认操作!」:123 零 POST)
  D. tdlw 单位欠费核销: tab1 双查询 GET(v_tb96Store atb96z>=1+tb97Store_grid)+g1 选行联动
     g2(aab004='<欠费行.atb931>' 名称匹配 quirk④ GET 断言)+空选门两则(「请选择一条欠费信息」
     /「请选择一条到账信息」)+一次性弹窗必录门「请校验必录项！」(view3.js:49)+费用清单忠实
     死面 alert(quirk⑥ 申报文案)+历史核销弹窗日期预填今天(quirk⑤·view1.js:41-42)+取消核销
     空选门「请选择一条核销信息」+tab2 查询 store=v_tb96Store_tab2_2 显式 pin(quirk③
     createCondition("tab1_form_1") 条件取 tab1 表单=新面条件区只读展示)
  E. tdlc 工资可发确认: tab1 查询 GET(v_tb96Store_1 atb96z in 0,2 sort atb96x desc)+
     发放年月门「请填写工资发放年月!」(cont.js:54 verbatim 零 POST)+费用清单 iframe
     reportId=bdeb761c(view1.js:24·M22 通道 5 参)+清欠/垫付弹窗 GET(ukey/tkey+atb982='10')
     +tab2 查询 GET(tc8mStore_tab2_1 isempty=0 sort atc8m0 desc)+空选门「请至少选择一条
     数据!」+工资明细 nn 腿(bbb002 IS NOT NULL=299 A45 架构件 GET 断言)+tab3 isempty>0+
     重新生成工资空选门「请选择一条数据。」+工资明细 nl 腿(bbb002 IS NULL=本波引擎 parseFx
     增补操作·GET __fx '"o":"nl"' 断言=引擎新操作实弹)
  F. 捞人共用弹窗(QS REQ-122962a54 special.js b06QpSearch 同式)
  S. 收口: seq_tb97_atb970 批始 ≥1e7(411 恒行①)+净 delta=+1(插 1 删 1 均不耗·夹具显式键
     不耗号)+audit Δ==interaction POST 数==4(tdls 增/删+tdld 确认/取消·321 课)+proc POST=0
     +零崩词+零 API≥400+S9 清场残 0|0|0|0(tc90/tb97×2/tb97 捕获键 marker 双谓词)
PRC 串联实弹(个人欠费核销/单位欠费核销/生成工资/工资提交_批量)不在本探针=候 I065 波次实锚
(工单「见 report 实锚即停勿越 I065」), 本探针止于门/弹窗/通道/引擎 nl(如实申报)。
夹具(405 课自足制): tc90 marker 人(atc900=990050554 显式键·1e7 段)+tb97 两显式键行
(990070001 单位池 atb972=0/990070002 守卫 atb972=5·atb970 numeric NOT NULL 唯一硬列显式供)
+marker 双谓词清场(禁业务值匹配·只清我族)。PGMODE 强制显式(testbed 裁定③·无参拒跑)。
跑法: cd /home/ubuntu/github/rainbow-rcpq && timeout 900 python3 -u scripts/ddcp433/ui433w2.py [BASE] [RUN] local|ssh70 2>&1 | tee work/ddcp433/ui433w2_<local|70>_runN.log
  BASE 默认 http://localhost:8080 ; .70 实弹: http://172.16.0.70:18080"""
import json, re, shlex, subprocess, sys, time, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
MAP = json.load(open("/home/ubuntu/github/rainbowpq/work/ddcp388_dir/legacy_menu_map_391_v2.json", encoding="utf-8"))["leaves"]
# ── testbed 裁定③(2026-12-16): PGMODE 强制显式——无显式环境参数拒跑 ──
if len(sys.argv) < 4 or sys.argv[3] not in ("local", "ssh70"):
    print("REFUSE: PGMODE 必须显式传参 local|ssh70 (testbed 互斥锁裁定③·2026-12-16)")
    print("用法: ui433w2.py [BASE] [RUN] local|ssh70")
    sys.exit(4)
PGMODE = sys.argv[3]
__import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单591: 登录腿补齐(585 改④ 形·battery433 sweep 残余 11 成员收口·凭据 env RCPQ575_PW fail-fast 零落盘)
bauth.burllib(BASE)  # 单591: cookie-jar 默认 opener——D1b/E3b urllib 直取真值腿守卫开罐 401 面收口
DSN = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
SSH = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "vodserver@172.16.0.70"]
MARK = "探针433w2"
ID_PREFIX = "2201011990010163"          # marker 身份证前缀(全域唯一检·与 411 的 …56 族隔离)
ID_FULL = ID_PREFIX + "44"              # 220101199001016344
TC90_KEY = 990050554                    # 夹具 tc90.atc900 显式键(1e7 段)
TB97_KEY = 990070001                    # 夹具 tb97 单位池行(确认腿对象)
TB97_KEY2 = 990070002                   # 夹具 tb97 守卫行(atb972>0)
TB96_KEY = 990090001                    # 夹具 tb96 当日行(tdlc tab1 费用清单面·E 段)
TC8M_KEY = 990080001                    # 夹具 tc8m isempty=0 行(tab2 工资明细 nn 腿)
TC8M_KEY2 = 990080002                   # 夹具 tc8m isempty=1 行(tab3 工资明细 nl 腿)
REQ_PERSON_S = "REQ-b7354c94da6043f5ab81aa7cabaeeb3f"    # tdls 人行+网格
REQ_PERSON_D = "REQ-015f91b9bd9a43aebab9994964a7fc8b"    # tdld 人行+网格
REQ_QP = "REQ-122962a54ee5478cbbbd24ec79bbafb8"          # 捞人 QS(special.js 同式)
REQ_ADD = "REQ-5018ceaa68d749ec80d86b6543afc7b8"         # tdls 弹窗保存
REQ_DEL = "REQ-fd68482b9ec04ab89badd1a7d5ec237e"         # tdls 删除(逻辑删)
REQ_CON = "REQ-dd2687414ee843e295c5958c21289861"         # tdld 确认/取消
REQ_TBA_GUARD = "REQ-25d984f52f2843e8846f6a7c600c3844"   # TB9A 守卫+qqjl
REQ_W = "REQ-1e3e719662ea473dad6d8096475c9d5f"           # tdlw 双 tab 查询族
REQ_C = "REQ-4f0534a2334842229125a65b2823a215"           # tdlc 三 tab 查询族
REQ_QQ2 = "REQ-824e12580731451dbccbd29bf5f3406f"         # tdlc 清欠记录
REQ_DF = "REQ-dd4fd7484f3440b88dd1a78ac77b898a"          # tdlc 垫付记录
REQ_DET = "REQ-7abc93f3a2354a0d87a68727425839d5"         # 工资明细(nn/nl)
REQ_W1 = "REQ-ca64e5276eb54a2aa434d95899e766ca"          # tdlw 历史核销弹窗
NP, NF = 0, 0
iurls, posts_all, proc_posts, errs, badresp, req_gets = [], [], [], [], [], []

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

def seq97():
    v = sql("SELECT last_value FROM seq_tb97_atb970")
    return int(v) if v and v != "NULL" else None

def uurl(u):
    return urllib.parse.unquote(u)

def last_get(frag):
    hits = [u for u in iurls if frag in u]
    return hits[-1] if hits else ""

def last_get_poll(frag, contains=None, tries=None):
    # 电池/跨机(.70)负载下响应落盘>固定 wait 窄窗课(run22 D1·70 run1w2 六腿)→轮询等响应落;
    # .70 V_TB96 族视图查询恒 ~24s(24 相关子查询列+JIT+坏计划·缺陷单挂账候裁)→ssh70 窗 60s
    if tries is None:
        tries, step = (120, 0.5) if PGMODE == "ssh70" else (24, 0.25)
    else:
        step = 0.25
    for _ in range(tries):
        hits = [u for u in iurls if frag in u and (not contains or contains in u)]
        if hits:
            return hits[-1]
        pg.wait_for_timeout(int(step * 1000))
    return ""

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

def wait_quiet(pg, tmo=6000):
    end = time.time() + tmo / 1000
    while time.time() < end:
        if pg.locator(".el-message").count() == 0:
            pg.wait_for_timeout(300)
            if pg.locator(".el-message").count() == 0:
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

def dlg_by_title(pg, title):
    return pg.locator(".el-dialog:visible", has_text=title)

def poll_rows(pg, scope, want, tries=30):
    for _ in range(tries):
        if scope.locator("tbody tr", has_text=want).count() >= 1:
            return True
        pg.wait_for_timeout(500)
    return False

def poll_gone(pg, scope, want, tries=12):
    # 负向轮询: 行离场(刷新异步·直接 count 有竞态)
    for _ in range(tries):
        if scope.locator("tbody tr", has_text=want).count() == 0:
            return True
        pg.wait_for_timeout(500)
    return False

PANE_JS = """() => {
    const els = [...document.querySelectorAll('.el-tabs__content > .el-tab-pane')];
    const el = els.find(e => e.offsetParent !== null && e.offsetHeight > 0);
    return el ? el.id : ''; }"""

def ffill(pg, scope, label, val):
    scope.locator(".el-form-item", has_text=label).first.locator("input").first.fill(val)

def fix():
    # ── FIX 门: 我族 marker 重入自清(先清后检=重入幂等) ──
    sql(f"DELETE FROM tb97 WHERE atb970 IN ({TB97_KEY},{TB97_KEY2})")
    sql(f"DELETE FROM tb97 WHERE aac002='{ID_FULL}' AND aae013 LIKE '{MARK}%'")
    sql(f"DELETE FROM tc90 WHERE atc900={TC90_KEY}")
    sql(f"DELETE FROM tb96 WHERE atb960={TB96_KEY} OR atb931 LIKE '{MARK}%'")
    sql(f"DELETE FROM tc8m WHERE atc8m0 IN ({TC8M_KEY},{TC8M_KEY2}) OR atb931 LIKE '{MARK}%'")
    gates = [
        ("tb97 夹具显式键空域", sql(f"SELECT COUNT(1) FROM tb97 WHERE atb970 IN ({TB97_KEY},{TB97_KEY2})") == "0"),
        ("tb97 marker 人清后归零", sql(f"SELECT COUNT(1) FROM tb97 WHERE aac002='{ID_FULL}' AND aae013 LIKE '{MARK}%'") == "0"),
        ("视图 marker 人前缀空域", sql(f"SELECT COUNT(1) FROM v_tc90_tb90_tb93 WHERE aac002 LIKE '{ID_PREFIX}%'") == "0"),
        ("tc90 夹具显式键空域", sql(f"SELECT COUNT(1) FROM tc90 WHERE atc900={TC90_KEY}") == "0"),
        ("tb96 夹具键空域", sql(f"SELECT COUNT(1) FROM tb96 WHERE atb960={TB96_KEY} OR atb931 LIKE '{MARK}%'") == "0"),
        ("tc8m 夹具键空域", sql(f"SELECT COUNT(1) FROM tc8m WHERE atc8m0 IN ({TC8M_KEY},{TC8M_KEY2}) OR atb931 LIKE '{MARK}%'") == "0"),
    ]
    bad = [n for n, ok in gates if not ok]
    if bad:
        print(f"FIX-ABORT 非我族占用/前置不满足: {bad}")
        sys.exit(2)
    # 真实父母链(只读复用·ui411w1 同式)
    par = sql("SELECT atb900||','||atb930 FROM v_tc90_tb90_tb93 WHERE atb900 IS NOT NULL AND atb930 IS NOT NULL LIMIT 1")
    aac001 = sql("SELECT aac001 FROM tc90 WHERE aac001 IS NOT NULL AND aac001<90000000 ORDER BY aac001 DESC LIMIT 1")
    if not par or not aac001:
        print("FIX-ABORT 真实父母链挑选失败")
        sys.exit(2)
    atb900, atb930 = par.split(",")
    aab001 = sql(f"SELECT aab001 FROM tb90 WHERE atb900={atb900} AND aab001 IS NOT NULL LIMIT 1")
    if not aab001:
        print("FIX-ABORT tb90 父行 aab001 空")
        sys.exit(2)
    # 单插 tc90 marker 人(atc900 显式键)→捞人+人行重查通路
    sql(f"INSERT INTO tc90 (atc900, atb900, atb930, aab001, aac001, aac002, aac003, aac004, bab305, aae005) VALUES "
        f"({TC90_KEY}, {atb900}, {atb930}, {aab001}, {aac001}, '{ID_FULL}', '{MARK}乙', '1', '{MARK}户', '13800004220')")
    # tb97 两显式键行: 单位池确认对象(atb972=0)+已核销守卫行(atb972=5)·atb970=唯一 NOT NULL 硬列显式供
    sql(f"INSERT INTO tb97 (atb970, aab004, atb971, atb972, atb973, atb974, atb976, dstatus, atb975, aae114, aac003, aae013, aae019, aae036) VALUES "
        f"({TB97_KEY}, '{MARK}户', 100, 0, 100, now(), '1', '1', '0', '1', '{MARK}丙', '{MARK}池', 'probe', now())")
    sql(f"INSERT INTO tb97 (atb970, aab004, atb971, atb972, atb973, atb974, atb976, dstatus, atb975, aae114, aac003, aae013, aae019, aae036) VALUES "
        f"({TB97_KEY2}, '{MARK}户', 50, 5, 50, now(), '1', '1', '0', '1', '{MARK}丁', '{MARK}核销行', 'probe', now())")
    ok = (sql(f"SELECT COUNT(1) FROM tc90 WHERE atc900={TC90_KEY}") == "1"
          and sql(f"SELECT COUNT(1) FROM v_tc90_tb90_tb93 WHERE aac002='{ID_FULL}' AND aac001={aac001}") == "1"
          and sql(f"SELECT COUNT(1) FROM tb97 WHERE atb970 IN ({TB97_KEY},{TB97_KEY2}) AND aab004='{MARK}户'") == "2")
    chk("FIX 夹具在(tc90 marker 人+视图可见+tb97 两显式键行)", ok)
    return {"atb900": atb900, "atb930": atb930, "aab001": aab001, "aac001": aac001}

def fix_c(oper, xval=None):
    # tdlc 三夹具行(aae019=登录操作员·旧页 resetTab* :32/:169/:283 预填同源过滤面):
    #   tb96 当日行(atb96z='0' atb96y='0' atb96x=当日 → tab1 查询 atb96z in+atb96x 当日窗+aae019 唯一命中)
    #   tc8m isempty=0/1 两行(atc8g7=当前月 → tab2/tab3 desc 排首必中·明细 nn/nl 腿对象)
    # 442 课(run8w2/9w2/10w2 .70 E4-E6 跳过三轮考据终定谳 2026-12-16)=夹具次序竞态,
    # 非传输非 TZ: 页面当日窗 ge=挂载时 _now() 预填(funds.js:633 resetTab1Form :33-34
    # 同源), 夹具在 goto 前写→墙钟必落后挂载 1-3s(.70 ssh 三往返放大·local 同秒侥幸
    # 过=run11)→被 ge 排除 total=0→零行→E4-E6 跳。修=xval=now()+5s 裕度(晚于挂载
    # 必中窗, 离 lt=次日 00:00 上界远)。曾试两误修如实留痕: ①xval="now()"=PG UTC 墙
    # 钟(旧形) ②+8h「TZ 对齐」越 lt 上界(urllib 实拍)。真 TZ 缺陷单另立挂账: .70 栈
    # 全 UTC vs 浏览器 CST 当日窗, PG now() 写的业务行错位 8h 查不到; 治本=栈对齐
    # (涉共享 PG 配置=点名授权)。夹具走显式墙钟串不经 now() 故两栈皆中窗。
    if not oper:
        print("FIX-C-ABORT 操作员名读取失败"); sys.exit(2)
    ym = sql("SELECT to_char(now(),'YYYYMM')")
    if xval is None:
        import datetime
        xval = (datetime.datetime.now() + datetime.timedelta(seconds=5)).strftime("%Y-%m-%d %H:%M:%S")
    sql(f"DELETE FROM tb96 WHERE atb960={TB96_KEY} OR atb931 LIKE '{MARK}%'")
    sql(f"DELETE FROM tc8m WHERE atc8m0 IN ({TC8M_KEY},{TC8M_KEY2}) OR atb931 LIKE '{MARK}%'")
    sql(f"INSERT INTO tb96 (atb960, atb930, atb931, aab001, atc937, aae002, atb961, atb962, atb96z, aae013, aae019, atb96y, atb96x, aae036) VALUES "
        f"({TB96_KEY}, 40159, '{MARK}单位', 2541, '2', {ym}, 100, 100, '0', '{MARK}夹具', '{oper}', '0', '{xval}', now())")
    for k, isep in ((TC8M_KEY, "0"), (TC8M_KEY2, "1")):
        sql(f"INSERT INTO tc8m (atc8m0, atb930, atb931, aab001, isempty, atc8g7, aae019, atc937, atc931, atc8m3, atc8m1, atc8m2, aae036) VALUES "
            f"({k}, 40159, '{MARK}单位', 2541, '{isep}', {ym}, '{oper}', '2', {ym}, '2', 50, 50, now())")
    ok = (sql(f"SELECT COUNT(1) FROM tb96 WHERE atb960={TB96_KEY}") == "1"
          and sql(f"SELECT COUNT(1) FROM tc8m WHERE atc8m0 IN ({TC8M_KEY},{TC8M_KEY2})") == "2")
    chk("FIX-C tdlc 夹具在(tb96 当日行+tc8m 两行·aae019=登录操作员)", ok, f"oper={oper!r}")
    return ok

def unfix(cap_keys):
    if cap_keys:
        sql(f"DELETE FROM tb97 WHERE atb970 IN ({','.join(cap_keys)})")
    sql(f"DELETE FROM tb97 WHERE aac002='{ID_FULL}' AND aae013 LIKE '{MARK}%'")
    sql(f"DELETE FROM tb97 WHERE atb970 IN ({TB97_KEY},{TB97_KEY2})")
    sql(f"DELETE FROM tc90 WHERE atc900={TC90_KEY}")
    sql(f"DELETE FROM tb96 WHERE atb960={TB96_KEY} OR atb931 LIKE '{MARK}%'")
    sql(f"DELETE FROM tc8m WHERE atc8m0 IN ({TC8M_KEY},{TC8M_KEY2}) OR atb931 LIKE '{MARK}%'")
    res = (sql(f"SELECT COUNT(1) FROM tb97 WHERE aac002='{ID_FULL}' AND aae013 LIKE '{MARK}%'") + "|" +
           sql(f"SELECT COUNT(1) FROM tb97 WHERE atb970 IN ({TB97_KEY},{TB97_KEY2})") + "|" +
           sql(f"SELECT COUNT(1) FROM tb97 WHERE atb970 IN ({','.join(cap_keys)})" if cap_keys else "0") + "|" +
           sql(f"SELECT COUNT(1) FROM tc90 WHERE atc900={TC90_KEY}") + "|" +
           sql(f"SELECT COUNT(1) FROM tb96 WHERE atb960={TB96_KEY} OR atb931 LIKE '{MARK}%'") + "|" +
           sql(f"SELECT COUNT(1) FROM tc8m WHERE atc8m0 IN ({TC8M_KEY},{TC8M_KEY2}) OR atb931 LIKE '{MARK}%'"))
    print(f"S9 ui 清场残(tb97marker|tb97夹具键|tb97捕获键|tc90|tb96|tc8m)={res} (须 0|0|0|0|0|0)")
    return res == "0|0|0|0|0|0"

def pick_person(pg, pane_kw):
    # 捞人弹窗: 检索 marker→点行(qpPick=旧 doSelectForm 重查形)
    pane_kw.get_by_role("button", name="捞人").first.click()
    ok_d = dlg_open(pg)
    if not ok_d:
        return False
    d = pg.locator(".el-dialog:visible", has_text="人员检索")
    d.locator("input").first.fill(ID_PREFIX)
    d.get_by_role("button", name="检索").click()
    ok_r = poll_rows(pg, d, ID_FULL)
    if not ok_r:
        return False
    d.locator("tbody tr", has_text=ID_FULL).first.click()
    pg.wait_for_timeout(1200)
    return True

try:
    s0 = seq97()
    chk("SEQ0 seq_tb97_atb970 批始 ≥1e7(411 恒行①)", s0 is not None and s0 >= 10000000, f"s0={s0}")
    PAR = fix()
    cap_keys = []

    with sync_playwright() as pw:
        br = pw.chromium.launch()
        pg = br.new_context(viewport={"width": 1600, "height": 1100}).new_page()
        pg.add_init_script("window.localStorage.setItem('rcpq_menu_mode','legacy');"
                           "window.addEventListener('unhandledrejection', function(e) {"
                           " console.error('UNHANDLED-REJECTION: ' + ((e.reason && e.reason.message) || e.reason)); });")
        bauth.bpage(pg, BASE)  # 单591: 登录腿(context 注 cookie·守卫开罐 302→/login.html 面收口)
        # 单591 随动: audit 基线置登录腿后——auth:login 自身留痕(585 改③)=腿基建非业务动作,
        #   窗口还原 S2 断言原语义(Δ==interaction POST 数), 断言字面零动。
        audit_pre = int(sql("SELECT COUNT(1) FROM wb_audit_log") or 0)
        pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:160]))
        pg.on("console", lambda m: errs.append("console: " + m.text[:160])
              if re.search(r"not defined|Cannot read|is not a function|(undefined|null)[^.]*properties", m.text) else None)
        pg.on("response", lambda r: badresp.append(f"{r.status} {uurl(r.url)[-90:]}")
              if r.status >= 400 and any(x in uurl(r.url) for x in ("/proc/", "/interaction/", "/wb/", "/codes", "/import/")) else None)
        pg.on("response", lambda r: iurls.append(uurl(r.url))
              if r.request.method == "GET" and "/interaction/" in uurl(r.url) else None)
        pg.on("request", lambda r: (
            (posts_all.append(uurl(r.url)), proc_posts.append(uurl(r.url))
             if "/proc/" in uurl(r.url) else None))
            if (r.method == "POST" and ("/interaction/" in uurl(r.url) or "/proc/" in uurl(r.url))) else None)
        # 442 缺陷单配套: GET request 事件捕获(发出发·非响应到达)——.70 传输层吞响应时
        # request 腿仍可断言页面接线(见 D1 注)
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

        # ═══ A. 仿旧菜单四叶复活态+落点 ═══
        pg.goto(BASE + "/", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1200)
        for code in ("tdls", "tdld", "tdlw", "tdlc"):
            lf = leaf(code)
            vis = lf.is_visible() and not lf.evaluate("el => el.classList.contains('is-disabled')")
            tip = lf.locator("span").first.get_attribute("title") or ""
            chk(f"A.{code} 叶可见+非置灰+零未迁移tip", vis and "尚未迁移" not in tip, f"vis={vis} tip={tip!r}")
        leaf("tdls").locator("span").first.click()
        pg.wait_for_timeout(1500)
        chk("A5 tdls 叶点击落 tab=funds&sub=tdls", "tab=funds" in pg.url and "sub=tdls" in pg.url, f"url={pg.url[-70:]}")
        chk("A6 活动 pane=pane-tdls", pg.evaluate(PANE_JS) == "pane-tdls", f"pane={pg.evaluate(PANE_JS)}")

        # ═══ B. tdls 人门+捞人+新增/删除腿 ═══
        pn = pg.locator("#pane-tdls")
        n_post0 = len(posts_all)
        pn.get_by_role("button", name="新增到账信息").first.click()
        pg.wait_for_timeout(600)
        chk("B1 tdls 人门「请先查询个人信息！」(cont.js:46 verbatim)", wait_msg(pg, "请先查询个人信息！"),
            f"toast={toast_snap(pg)!r}")
        chk("B2 门拦零 POST", len(posts_all) == n_post0, f"Δ={len(posts_all)-n_post0}")
        if not pick_person(pg, pn):
            chk("B3 捞人弹窗检索+pick 通路", False, "SKIP-后腿")
        else:
            gets_person = [u for u in iurls if REQ_PERSON_S in u and "store=v_tc90_tb90_tb93Store" in u]
            chk("B3 旧 doSelectForm1 重查形 GET(人行 v_tc90…Store atc900)", len(gets_person) >= 1,
                f"n={len(gets_person)}")
            gets_s = [u for u in iurls if REQ_PERSON_S in u and "store=tb97Store" in u]
            chk("B4 bind 后 doQuery1 自动查(tb97Store GET·旧 :26)", len(gets_s) >= 1, f"n={len(gets_s)}")
            chk("B5 人员带出 aac002 显示=夹具号", pn.locator(".el-form-item", has_text="公民身份号码").first.locator("input").first.input_value() == ID_FULL)
            # 新增弹窗腿
            pn.get_by_role("button", name="新增到账信息").first.click()
            ok_d = dlg_open(pg)
            chk("B6 新增弹窗「到账信息新增」开", ok_d and pg.locator(".el-dialog:visible", has_text="到账信息新增").count() >= 1)
            d = pg.locator(".el-dialog:visible", has_text="到账信息新增")
            chk("B7 atb974 到账时间预填非空(resetForm :49 now)", d.locator(".el-form-item", has_text="到账时间").first.locator("input").first.input_value() != "")
            s_pre = seq97()
            d.locator(".el-form-item", has_text="到账金额").first.locator("input").first.fill("88.88")
            d.locator(".el-form-item", has_text="备注").first.locator("input").first.fill(f"{MARK}到账")
            t0 = toast_snap(pg)
            with pg.expect_response(lambda r: r.request.method == "POST" and REQ_ADD in r.url, timeout=15000):
                d.get_by_role("button", name="保存", exact=True).click()
            chk("B8 保存「保存成功。」句号 verbatim(addmodify.js:61)", wait_msg(pg, "保存成功。", t0), f"toast={toast_snap(pg)!r}")
            s_post = seq97()
            cap = sql(f"SELECT atb970 FROM tb97 WHERE aac002='{ID_FULL}' AND aae013='{MARK}到账'")
            chk("B9 SEQ 发号 delta=+1(显式预期值·恒行①形)", s_pre is not None and s_post == s_pre + 1, f"pre={s_pre} post={s_post}")
            chk("B10 落库 atb970==SEQ 预期值", cap == str(s_post), f"cap={cap} seq={s_post}")
            if cap and cap not in ("", "None"):
                cap_keys.append(cap)
                rowv = sql(f"SELECT atb971::text||'|'||atb973::text||'|'||atb976||'|'||dstatus||'|'||atc900 FROM tb97 WHERE atb970={cap}")
                chk("B11 落库键值(atb971/atb973=88.88·atb976='2'·dstatus='1'·atc900=夹具人)",
                    rowv == f"88.88|88.88|2|1|{TC90_KEY}", f"got={rowv}")
            chk("B12 网格回查行现(aae036 desc 面上)", poll_rows(pg, pn, "88.88"), "网格无 88.88 行")
            # 删除腿(TB9A 守卫 GET+逻辑删)
            pn.locator("tbody tr", has_text="88.88").first.locator(".el-checkbox").first.click()
            pg.wait_for_timeout(400)
            pn.get_by_role("button", name="删除到账").first.click()
            ok_b = box_wait(pg)
            chk("B13 confirm「请确认是否删除此到账信息?」(cont.js:85 verbatim)", ok_b and "请确认是否删除此到账信息?" in box_msg(pg), f"box={box_msg(pg) if ok_b else 'none'}")
            t1 = toast_snap(pg)
            with pg.expect_response(lambda r: r.request.method == "POST" and REQ_DEL in r.url, timeout=15000):
                box_click(pg, "确定")
            chk("B14 删除「保存成功!」(cont.js:99 verbatim)", wait_msg(pg, "保存成功!", t1), f"toast={toast_snap(pg)!r}")
            chk("B15 落库逻辑删 dstatus='-1'(cont.js:95)", sql(f"SELECT dstatus FROM tb97 WHERE atb970={cap}") == "-1")
            chk("B16 TB9A 守卫 GET 在册(v_tb9a_grStore_1·:90-94 逐行→单 IN 同末态)", any("store=v_tb9a_grStore_1" in u for u in iurls))

        # ═══ C. tdld 确认/取消/守卫腿 ═══
        pg.goto(f"{BASE}/?tab=funds&sub=tdld", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1500)
        pn = pg.locator("#pane-tdld")
        n_post0 = len(posts_all)
        pn.get_by_role("button", name="查询已确认到账").first.click()
        pg.wait_for_timeout(500)
        chk("C1 tdld 人门「请先查询员工！」(cont.js:66 verbatim)", wait_msg(pg, "请先查询员工！"), f"toast={toast_snap(pg)!r}")
        pn.get_by_role("button", name="欠费核销").first.click()
        pg.wait_for_timeout(500)
        chk("C2 欠费核销人门(同款)", wait_msg(pg, "请先查询员工！"), f"toast={toast_snap(pg)!r}")
        chk("C3 两门零 POST", len(posts_all) == n_post0, f"Δ={len(posts_all)-n_post0}")
        if not pick_person(pg, pn):
            chk("C4 tdld 捞人通路", False, "SKIP-后腿")
        else:
            gets_d_person = [u for u in iurls if REQ_PERSON_D in u and "store=v_tc90_tb90_tb93Store" in u]
            gets_d_grid = [u for u in iurls if REQ_PERSON_D in u and "store=tb97Store_1" in u]
            chk("C4 tdld 人行重查 GET 在册", len(gets_d_person) >= 1, f"n={len(gets_d_person)}")
            chk("C5 pick 不自动查(旧 :32 doQuery1 注释·零 tb97Store_1 GET)", len(gets_d_grid) == 0, f"n={len(gets_d_grid)}")
            # 单位池查询(aab004 marker like)→夹具行
            ffill(pg, pn, "到账主体名称", f"{MARK}户")
            pn.get_by_role("button", name="查询", exact=True).first.click()
            chk("C6 单位池夹具行现(aab004 like)", poll_rows(pg, pn, f"{MARK}户"), "网格无夹具行")
            gu = last_get(REQ_PERSON_D)
            chk("C7 GET store=tb97Store_1+__fx atb976=1(第二 doQuery1 定义·quirk①)", "store=tb97Store_1" in gu and "atb976" in gu,
                f"u={gu[-150:] if gu else ''}")
            # 到账确认腿(夹具行 TB97_KEY·点行 checkbox)
            pn.locator("tbody tr", has_text=f"{MARK}丙").first.locator(".el-checkbox").first.click()
            pg.wait_for_timeout(400)
            pn.get_by_role("button", name="到账确认").first.click()
            ok_b = box_wait(pg)
            chk("C8 confirm「请确认是否确认选中到账信息?」(cont.js:116 verbatim)", ok_b and "请确认是否确认选中到账信息?" in box_msg(pg), f"box={box_msg(pg) if ok_b else 'none'}")
            t2 = toast_snap(pg)
            with pg.expect_response(lambda r: r.request.method == "POST" and REQ_CON in r.url, timeout=15000):
                box_click(pg, "确定")
            chk("C9 确认「保存成功!」", wait_msg(pg, "保存成功!", t2), f"toast={toast_snap(pg)!r}")
            rowv = sql(f"SELECT atb976||'|'||atc900||'|'||aac003||'|'||COALESCE(atb930::text,'N') FROM tb97 WHERE atb970={TB97_KEY}")
            chk("C10 落库确认八字段(atb976='2'+atc900/aac003/atb930=人行带出·:126-134)",
                rowv == f"2|{TC90_KEY}|{MARK}乙|{PAR['atb930']}", f"got={rowv}")
            pg.wait_for_timeout(800)
            chk("C11 刷新走单位池=确认行离场(quirk① hoisting 忠实)", poll_gone(pg, pg.locator("#pane-tdld"), f"{MARK}丙"),
                f"n={pg.locator('#pane-tdld tbody tr', has_text=f'{MARK}丙').count()}")
            # 已确认查询→行回归→取消确认
            pn.get_by_role("button", name="查询已确认到账").first.click()
            chk("C12 已确认查询行回归(atb976='2' 面·行 aac003 已被八字段覆盖=乙)", poll_rows(pg, pn, f"{MARK}乙"), "网格无确认行")
            pn.locator("tbody tr", has_text=f"{MARK}乙").first.locator(".el-checkbox").first.click()
            pg.wait_for_timeout(400)
            pn.get_by_role("button", name="取消确认到账").first.click()
            ok_b = box_wait(pg)
            chk("C13 confirm「请确认是否删除此到账信息?」(cont.js:157 verbatim)", ok_b and "请确认是否删除此到账信息?" in box_msg(pg), f"box={box_msg(pg) if ok_b else 'none'}")
            t3 = toast_snap(pg)
            with pg.expect_response(lambda r: r.request.method == "POST" and REQ_CON in r.url, timeout=15000):
                box_click(pg, "确定")
            chk("C14 取消「保存成功!」", wait_msg(pg, "保存成功!", t3), f"toast={toast_snap(pg)!r}")
            rowv = (sql(f"SELECT atc900||'|'||atb976||'|'||COALESCE(atb930::text,'N')||'|'||COALESCE(atb931::text,'N')||'|'||"
                        f"COALESCE(aac001::text,'N')||'|'||COALESCE(aac003::text,'N')||'|'||COALESCE(aac002::text,'N')||'|'||"
                        f"COALESCE(aaa030::text,'N')||'|'||COALESCE(aaa031::text,'N') FROM tb97 WHERE atb970={TB97_KEY}"))
            chk("C15 落库取消(atc900='-1'+七字段 IS NULL+atb976='1'·:167-175 Oracle ''=NULL 同末态)",
                rowv == f"-1|1|N|N|N|N|N|N|N", f"got={rowv}")
            # 守卫腿: 夹具核销行 atb972>0
            ffill(pg, pn, "到账主体名称", f"{MARK}户")
            pn.get_by_role("button", name="查询", exact=True).first.click()
            poll_rows(pg, pn, f"{MARK}丁")
            n_post1 = len(posts_all)
            pn.locator("tbody tr", has_text=f"{MARK}丁").first.locator(".el-checkbox").first.click()
            pg.wait_for_timeout(400)
            pn.get_by_role("button", name="到账确认").first.click()
            box_wait(pg)
            t4 = toast_snap(pg)
            box_click(pg, "确定")
            chk("C16 守卫「…已经核销的，进行确认操作!」(cont.js:123 verbatim·无「已」字)",
                wait_msg(pg, "被选中的到账信息中存在已经核销的，进行确认操作!", t4), f"toast={toast_snap(pg)!r}")
            pg.wait_for_timeout(800)
            chk("C17 守卫零 POST(:125 return 整批中止)", len(posts_all) == n_post1, f"Δ={len(posts_all)-n_post1}")

        # ═══ D. tdlw 门/死面/历史弹窗腿(无夹具·纯读+门) ═══
        pg.goto(f"{BASE}/?tab=funds&sub=tdlw", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1500)
        pn = pg.locator("#pane-tdlw")
        n_post0 = len(posts_all)
        pn.get_by_role("button", name="查询").first.click()
        gu = ""
        for _ in range(16):  # 电池负载下响应>1200ms 窄窗课(run-22 D1)→轮询等 GET 落
            gets_w1 = [u for u in iurls if REQ_W in u and "store=v_tb96Store&" in u]
            if gets_w1:
                gu = gets_w1[-1]
                break
            pg.wait_for_timeout(250)
        hits_req = [u for u in req_gets if REQ_W in u and "store=v_tb96Store&" in u]
        gu_req = hits_req[-1] if hits_req else ""
        chk("D1 tab1 欠费查询 GET store=v_tb96Store+__fx atb96z ge 1",
            ("store=v_tb96Store" in gu or "store=v_tb96Store" in gu_req)
            and ("atb96z" in (gu + gu_req)),
            f"u={gu[-150:] if gu else gu_req[-150:] if gu_req else ''}")
        # 单591 随动(月锚活数据漂移定谳 2027-01-01·540 课 M0 锚形): tab1 月滤默认当前月
        #   (重置钮 aae002=_ym() 页面初值同源)——12-19 基线月=202612 恰有欠费行而现月 202701
        #   月初零行→.70 D1b replay total=0+D3 网格空无行可点(.70 库手维护时点差: 本地 03:30
        #   sync 已收 12-31 sunshd 202701/202702 生产行而 .70 未收=双端数据状态互异实证)。
        #   D1b/D3 改锚真域有行月: /auth/session 取 oper(isleader 同源·非 leader 补 zzz011=
        #   aae011 同参=前端 zzFx funds.js:374 活过滤同形)→SQL max(aae002) 动态取最新有行月,
        #   填费用清单月(纯 el-input·481 课月显形不涉)重查询→D1b/D3 锚有行月(动态自愈非硬码)。
        _op591 = {}
        try:
            _op591 = json.loads(urllib.request.urlopen(BASE + "/auth/session", timeout=10).read().decode()).get("oper") or {}
        except Exception:
            pass
        _a11 = str(_op591.get("aae011") or "").replace("'", "")
        _w591 = "" if str(_op591.get("isleader") or "0") == "1" else " AND zzz011='" + _a11 + "'"
        _m591 = sql("SELECT COALESCE(max(aae002)::text,'') FROM v_tb96 WHERE atb96z::numeric>=1" + _w591)  # aae002=numeric(441 课同名异型门·::text 归一)
        if _m591:
            _n_vt = len([u for u in req_gets if REQ_W in u and "store=v_tb96Store&" in u])
            pn.locator(".el-form-item", has_text="费用清单月").locator("input").first.fill(_m591)
            pn.get_by_role("button", name="查询").first.click()
            for _ in range(16):
                _hits = [u for u in req_gets if REQ_W in u and "store=v_tb96Store&" in u]
                if len(_hits) > _n_vt:
                    break
                pg.wait_for_timeout(250)
            gu_req = _hits[-1] if _hits else gu_req
        if PGMODE == "ssh70" and "store=v_tb96Store" in gu_req:
            # 442 缺陷单(.70 特有·非应用缺陷): V_TB96 族查询 ~24s(视图 24 相关子查询列+JIT+
            # 计划器变形, 性能单挂账候裁) × 本机 WSL2/Windows NAT 中继对「浏览器发起+服务端
            # 静默>~28s」的流吞响应——access log 实拍 Tomcat 完成 200+9044B+24.3s、服务端
            # Send-Q=0=对端已 ACK、浏览器侧永无 response 事件、同 URL curl 27.8s 全成(不经
            # 浏览器栈)→ssh70 形响应腿改 urllib 直取同 fx 真值(引擎同通道·绕传输), request
            # 腿(上·D1)保页面接线断言; local 形不受累维持响应轮询原样
            try:
                q = gu_req[gu_req.index("/interaction"):]
                with urllib.request.urlopen(BASE + q, timeout=120) as rr:
                    jd = json.loads(rr.read().decode("utf-8"))
                chk("D1b tab1 同 fx urllib 直取真值(totalCount/rows 键齐·total>=1)",
                    "totalCount" in jd and "rows" in jd and int(jd.get("totalCount", 0)) >= 1,
                    f"total={jd.get('totalCount')} rows={len(jd.get('rows', []))}")
            except Exception as e:
                chk("D1b tab1 同 fx urllib 直取真值", False, f"{type(e).__name__}: {str(e)[:120]}")
        pn.get_by_role("button", name="欠费核销").first.click()
        pg.wait_for_timeout(500)
        chk("D2 空选门「请选择一条欠费信息」(cont.js:126-129)", wait_msg(pg, "请选择一条欠费信息"), f"toast={toast_snap(pg)!r}")
        # g1 行点击(current-change)→联动 g2(aab004 名称匹配 quirk④)
        # 442 课(run4w2-run6w2 D3 三连): .70 D1 g1 响应 ~24s 迟到, 迟到窗内点击(行未绑数据/
        # 重渲染竞态)current-change 不发 wT1Sel 腿——wT1Sel fx=atb976 eq 1+aab004 eq vs
        # D1 伴随腿=atb976 in 1,9 无 aab004(两腿可甄别)→重试点行制: 点 tr 本体(run5w2 课:
        # td 左列受 fixed 覆盖层伪事件)→轮询 aab004 腿现身(500ms×20)→未发 1s 后再点, 5 轮
        fired = False
        gu = ""
        for _attempt in range(5):
            if pn.locator(".el-table").first.locator("tbody tr").count() == 0:
                pg.wait_for_timeout(1000)
                continue
            n_g2_before = len([u for u in iurls if "tb97Store_grid" in u])
            pn.locator(".el-table").first.locator("tbody tr").first.click()
            for _ in range(20):
                if any("tb97Store_grid" in u and "aab004" in u for u in iurls[n_g2_before:]):
                    fired = True
                    break
                pg.wait_for_timeout(500)
            if fired:
                break
            pg.wait_for_timeout(1000)
        if fired:
            gu = [u for u in iurls if "tb97Store_grid" in u and "aab004" in u][-1]
        chk("D3 g1 行点击联动 g2 GET(aab004 eq=<欠费行.atb931>·quirk④)",
            fired and "aab004" in uurl(gu) and "store=tb97Store_grid" in gu,
            f"u={uurl(gu)[-170:] if gu else 'aab004腿未发(5轮)'}")
        pn.get_by_role("button", name="一次性费用核销").first.click()
        pg.wait_for_timeout(500)
        chk("D4 一次性空选门「请选择一条到账信息」(cont.js:175·0/多同文案·g2 勾选=0)", wait_msg(pg, "请选择一条到账信息"), f"toast={toast_snap(pg)!r}")
        # 勾 1 行 g2→弹窗开→必录门
        brow = pn.locator(".el-table").nth(1).locator("tbody tr")
        if brow.first.count():
            brow.first.locator(".el-checkbox").first.click()
            pg.wait_for_timeout(500)
            pn.get_by_role("button", name="一次性费用核销").first.click()
            ok_d = dlg_open(pg)
            chk("D5 一次性弹窗「欠费核销」开(view3·g2 选中==1 门过)", ok_d and pg.locator(".el-dialog:visible", has_text="欠费核销").count() >= 1)
            d = pg.locator(".el-dialog:visible", has_text="欠费核销")
            d.get_by_role("button", name="保存", exact=True).first.click()
            pg.wait_for_timeout(500)
            chk("D6 必录门「请校验必录项！」(view3.js:49 verbatim·零 PRC POST)", wait_msg(pg, "请校验必录项！"), f"toast={toast_snap(pg)!r}")
            d.locator("button", has_text="关闭").first.click()
            pg.wait_for_timeout(400)
        # 费用清单=忠实死面 alert
        pn.get_by_role("button", name="费用清单").first.click()
        pg.wait_for_timeout(700)
        ok_b = pg.locator(".el-message-box:visible").count() >= 1
        chk("D7 费用清单忠实死面 alert(quirk⑥ 申报文案·8091 404 链)", ok_b and "忠实死面" in (box_msg(pg) if ok_b else ""), f"box={box_msg(pg) if ok_b else 'none'}")
        if ok_b:
            box_click(pg, "确定")
            pg.wait_for_timeout(400)
        # 历史核销弹窗(日期预填今天 quirk⑤)
        pn.get_by_role("button", name="历史核销记录").first.click()
        ok_d = dlg_open(pg)
        d = pg.locator(".el-dialog:visible", has_text="历史核销信息")
        today = time.strftime("%Y-%m-%d")
        v1 = d.locator(".el-form-item", has_text="经办日期从").first.locator("input").first.input_value() if ok_d else ""
        chk("D8 历史核销弹窗开+日期预填今天(view1.js:41-42 quirk⑤)", ok_d and v1 == today, f"d1={v1!r} today={today}")
        gu = last_get_poll(REQ_W1, contains="store=v_tb9aStore_1")
        chk("D9 历史核销 GET store=v_tb9aStore_1+zzy 活过滤通道", "store=v_tb9aStore_1" in gu, f"u={gu[-150:] if gu else ''}")
        d.get_by_role("button", name="取消核销").first.click()
        pg.wait_for_timeout(500)
        chk("D10 取消核销空选门「请选择一条核销信息」", wait_msg(pg, "请选择一条核销信息"), f"toast={toast_snap(pg)!r}")
        d.locator("button", has_text="关闭").first.click()
        pg.wait_for_timeout(400)
        # tab2 store pin(quirk③ 条件取 tab1 表单=只读展示)
        pn.locator(".el-tabs__item", has_text="N欠费1到账").first.click()
        pg.wait_for_timeout(600)
        pn.get_by_role("button", name="查询").first.click()
        gu = last_get_poll(REQ_W, contains="store=v_tb96Store_tab2_2")
        chk("D11 tab2 欠费查询 GET store=v_tb96Store_tab2_2 显式 pin(quirk③)", "store=v_tb96Store_tab2_2" in gu,
            f"u={gu[-150:] if gu else ''}")
        pn.get_by_role("button", name="欠费核销").first.click()
        pg.wait_for_timeout(500)
        chk("D12 tab2 空选门「请选择一条欠费信息」", wait_msg(pg, "请选择一条欠费信息"), f"toast={toast_snap(pg)!r}")

        # ═══ E. tdlc 门/通道/明细 nn+nl 腿 ═══
        oper = pg.evaluate("() => (window.WB && WB.api && WB.api.store && WB.api.store.oper"
                           " && WB.api.store.oper.aae019) || ''")
        fix_c(oper)  # tdlc 三夹具行(aae019=登录操作员·atb96x=浏览器同钟墙钟串·fix_c 注)
        pg.goto(f"{BASE}/?tab=funds&sub=tdlc", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1500)
        pn = pg.locator("#pane-tdlc")
        # E0 发放年月门: 清空 f2 atc8g7→生成工资→门
        f2in = pn.locator(".el-form-item", has_text="工资发放年月").first.locator("input").first
        f2in.fill("")
        n_post0 = len(posts_all)
        pn.get_by_role("button", name="生成工资记录").first.click()
        pg.wait_for_timeout(500)
        chk("E1 发放年月门「请填写工资发放年月!」(cont.js:54 verbatim)", wait_msg(pg, "请填写工资发放年月!"), f"toast={toast_snap(pg)!r}")
        chk("E2 门拦零 POST", len(posts_all) == n_post0, f"Δ={len(posts_all)-n_post0}")
        # tab1 查询+选中→费用清单 iframe(bdeb761c)
        pn.get_by_role("button", name="查询").first.click()
        gu = last_get_poll(REQ_C, contains="store=v_tb96Store_1")
        chk("E3 tab1 查询 GET store=v_tb96Store_1+__fx atb96z in+sort atb96x desc", "store=v_tb96Store_1" in gu and "atb96z" in gu and "atb96x" in gu,
            f"u={gu[-160:] if gu else ''}")
        if PGMODE == "ssh70" and "/interaction" in gu:
            # 442 传输层吞响应课(D1b 同形): E3 URL 腿外加数据面真值——urllib 直取同 fx
            # (引擎同通道·绕浏览器传输栈), 断当日窗确 catches 夹具(total>=1); 下行等行环
            # 若因浏览器响应被吞而空转, 此腿仍证数据面/引擎无损
            try:
                q = gu[gu.index("/interaction"):]
                # fx 含 aae019=操作员中文名+[]{}" JSON 结构字符(last_get_poll 出手时已 unquote)
                # →quote 重编码; safe 仅留结构符, [] 必编码(Tomcat 拒收裸方括号=400·run11w2 实拍)
                with urllib.request.urlopen(BASE + urllib.parse.quote(q, safe="/?&=+"), timeout=120) as rr:
                    jd = json.loads(rr.read().decode("utf-8"))
                chk("E3b tab1 同 fx urllib 直取真值(total>=1=窗 catches 夹具)",
                    int(jd.get("totalCount", 0)) >= 1,
                    f"total={jd.get('totalCount')} rows={len(jd.get('rows', []))}")
            except Exception as e:
                chk("E3b tab1 同 fx urllib 直取真值", False, f"{type(e).__name__}: {str(e)[:120]}")
        fee_opened = False  # E4 iframe=M22 通道→report:pilot-static audit 留痕+1(17:52 实拍 action·S2 计入)
        # 442 课(run3w2-10w2 .70 E4-E6 跳过·2026-12-16 终定谳): 跳过主因=夹具窗排除
        # (fix_c 注·已修); 此环仍保留防次因——V_TB96 族 .70 恒 ~24s 恰在传输层吞判
        # 边界(五环证据链·D1 缺陷单), 行渲染赌单发响应存活。重掷制: 30s 等行空转→
        # 再点查询重发 GET(新响应=独立传输判定·D3 重试点行制同族), 4 轮 ~2min 预算;
        # local 首轮即过零受累。E3b(上)已证数据面真值。
        rows_in = False
        for _er in range(4):
            ew = 0
            while ew < 120 and pn.locator(".el-table:visible tbody tr").count() == 0:
                pg.wait_for_timeout(250); ew += 1
            if pn.locator(".el-table:visible tbody tr").first.count():
                rows_in = True; break
            pn.get_by_role("button", name="查询").first.click()
        if rows_in:
            pn.locator(".el-table:visible tbody tr").first.locator(".el-checkbox").first.click()
            pg.wait_for_timeout(500)
            pn.get_by_role("button", name="查看费用清单").first.click()
            ok_d = dlg_open(pg)
            src = pg.locator(".el-dialog:visible iframe").first.get_attribute("src") if ok_d else ""
            chk("E4 费用清单 iframe reportId=bdeb761c(view1.js:24·M22 通道)", ok_d and "reportId=bdeb761c-8e76-42c0-801f-53fa79b0fcac" in (src or ""),
                f"src={(src or '')[:110]!r}")
            fee_opened = ok_d
            if ok_d:
                pg.locator(".el-dialog:visible", has_text="费用清单").locator(".el-dialog__headerbtn").first.click()  # 旧 view1 即无关闭钮(纯 iframe·jsp 实文只 iframe)→按 EP 默认 X 钮
                pg.wait_for_timeout(500)
            pn.get_by_role("button", name="查看清欠信息").first.click()
            ok_d = dlg_open(pg)
            gu = last_get_poll(REQ_QQ2, contains="store=v_tb9aStore")
            chk("E5 清欠记录 GET(ukey eq atb960·view2)", ok_d and "store=v_tb9aStore" in gu and "ukey" in gu, f"u={gu[-150:] if gu else ''}")
            if ok_d:
                pg.locator(".el-dialog:visible", has_text="清欠记录").locator("button", has_text="关闭").first.click()
                pg.wait_for_timeout(400)
            pn.get_by_role("button", name="查看垫付信息").first.click()
            ok_d = dlg_open(pg)
            gu = last_get_poll(REQ_DF, contains="store=v_tb98Store")
            chk("E6 垫付记录 GET(tkey+atb982='10'·view3)", ok_d and "store=v_tb98Store" in gu and "atb982" in gu, f"u={gu[-150:] if gu else ''}")
            if ok_d:
                pg.locator(".el-dialog:visible", has_text="垫付记录").locator("button", has_text="关闭").first.click()
                pg.wait_for_timeout(400)
        else:
            # 重掷 4 轮仍零行: 不再静默跳过(442 课)——显式 FAIL 腿如实申报, E4/E5/E6 三腿
            # 未执行归因传输层吞响应+E3b 数据面真值已证(回执带账)
            chk("E4-E6 行渲染(重掷 4 轮·传输层吞响应申报腿)", False,
                "rows=0·三腿未执行·E3b 已证数据面无损(442 传输+性能两缺陷单)")
        # tab2 isempty=0+空选门+明细 nn 腿
        pn.locator(".el-tabs__item", has_text="工资生成记录").first.click()
        pg.wait_for_timeout(600)
        pn.get_by_role("button", name="查询").first.click()
        gu = last_get_poll(REQ_C, contains="store=tc8mStore_tab2_1")
        chk("E7 tab2 查询 GET store=tc8mStore_tab2_1+isempty=0+sort atc8m0 desc", "store=tc8mStore_tab2_1" in gu and "isempty" in gu and "atc8m0" in gu,
            f"u={gu[-160:] if gu else ''}")
        n_post1 = len(posts_all)
        pn.get_by_role("button", name="提交财务").first.click()
        pg.wait_for_timeout(500)
        chk("E8 提交财务空选门「请至少选择一条数据!」(cont.js:213 verbatim·零 PRC)", wait_msg(pg, "请至少选择一条数据!"), f"toast={toast_snap(pg)!r}")
        chk("E9 门拦零 POST(PRC_工资提交_批量未触=候 I065 申报)", len(posts_all) == n_post1, f"Δ={len(posts_all)-n_post1}")
        if pn.locator(".el-table:visible tbody tr").first.count():
            pn.locator(".el-table:visible tbody tr").first.locator(".el-checkbox").first.click()
            pg.wait_for_timeout(500)
            pn.get_by_role("button", name="查看工资明细").first.click()
            ok_d = dlg_open(pg)
            gu = last_get_poll(REQ_DET, contains='"o":"nn"')
            chk("E10 工资明细 nn 腿(__fx bbb002 nn=IS NOT NULL·299 A45 构件·view4.js:12)", ok_d and '"o":"nn"' in gu, f"u={gu[-180:] if gu else ''}")
            if ok_d:
                pg.locator(".el-dialog:visible", has_text="工资明细").locator("button", has_text="关闭").first.click()
                pg.wait_for_timeout(400)
        # tab3 isempty>0+重新生成门+明细 nl 腿(引擎新操作实弹)
        pn.locator(".el-tabs__item", has_text="工资有误记录").first.click()
        pg.wait_for_timeout(600)
        pn.get_by_role("button", name="查询").first.click()
        gu = last_get_poll(REQ_C, contains="store=tc8mStore_tab3_1")
        chk("E11 tab3 查询 GET store=tc8mStore_tab3_1+isempty gt 0", "store=tc8mStore_tab3_1" in gu and "isempty" in gu,
            f"u={gu[-150:] if gu else ''}")
        n_post2 = len(posts_all)
        pn.get_by_role("button", name="重新生成工资").first.click()
        pg.wait_for_timeout(500)
        chk("E12 重新生成工资空选门「请选择一条数据。」(cont.js:302-305·零 PRC)", wait_msg(pg, "请选择一条数据。"), f"toast={toast_snap(pg)!r}")
        chk("E13 门拦零 POST(PRC_单笔生成工资未触=候 I065 申报)", len(posts_all) == n_post2, f"Δ={len(posts_all)-n_post2}")
        if pn.locator(".el-table:visible tbody tr").first.count():
            pn.locator(".el-table:visible tbody tr").first.locator(".el-checkbox").first.click()
            pg.wait_for_timeout(500)
            pn.get_by_role("button", name="查看工资明细").first.click()
            ok_d = dlg_open(pg)
            gu = last_get_poll(REQ_DET, contains='"o":"nl"')
            chk("E14 工资明细 nl 腿(__fx bbb002 nl=IS NULL·433 子波2 引擎 parseFx 增补实弹·view4.js:14)", ok_d and '"o":"nl"' in gu, f"u={gu[-180:] if gu else ''}")
            chk("E15 nl 腿零 5xx(引擎接受新操作)", ok_d, f"dlg={ok_d}")
            if ok_d:
                pg.locator(".el-dialog:visible", has_text="工资明细").locator("button", has_text="关闭").first.click()
                pg.wait_for_timeout(400)

    # ═══ S. 收口 ═══
    cap_keys_present = [k for k in cap_keys if sql(f"SELECT COUNT(1) FROM tb97 WHERE atb970={k}") == "1"]
    clean = unfix(cap_keys_present)
    s_end = seq97()
    audit_post = int(sql("SELECT COUNT(1) FROM wb_audit_log") or 0)
    chk("S1 seq_tb97_atb970 净 delta=+1(插 1 删 1 均不耗·夹具显式键不耗)", s0 is not None and s_end == s0 + 1, f"s0={s0} end={s_end}")
    chk("S2 audit Δ==interaction POST 数==4(tdls 增/删+tdld 确认/取消·321 课)+E4 iframe=M22 report:pilot-static 留痕 1(17:52 实拍·铁律 8 报表族)",
        audit_post - audit_pre == len(posts_all) + (1 if fee_opened else 0) and len(posts_all) == 4,
        f"audit Δ={audit_post-audit_pre} posts={len(posts_all)} fee_opened={fee_opened}")
    chk("S3 proc POST=0(PRC 串联未触=候 I065 申报)", len(proc_posts) == 0, f"proc={proc_posts[:4]}")
    chk("S4 零崩词", not errs, "; ".join(errs[:3]))
    chk("S5 零 API≥400", not badresp, "; ".join(badresp[:3]))
except Exception as e:
    import traceback
    traceback.print_exc()
    print(f"PROBE-CRASH: {e}")
    unfix(cap_keys)
    sys.exit(3)

print(f"═══ ui433w2 结果: PASS {NP - NF} / FAIL {NF} · S9={'OK' if clean else 'FAIL'} ═══")
sys.exit(0 if (NF == 0 and clean) else 1)
