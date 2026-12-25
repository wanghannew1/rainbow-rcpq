#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui492_diag.py — 单492 结算单元弹窗 loadTb93 无分页参数 红绿对照探针(UI 真通路+库证+零净变快照门)。

病灶(todo/20261223-492·f9 g17a run4 六发现之②·源证亲读):
  unitagr.js loadTb93 修前零 page/pageSize→QueryExecutor DEFAULT_PAGE_SIZE=10(:203)·
  弹窗 1300+ 行只可达首 10 行·37312(rank129·atb930 升序)永不可达。
旧端载行形(单492 补考据腿·源证四件亲读·考据翻转「旧端全量 1318」前提):
  ①弹窗带 atb900 过滤(tdaa_dialog_tb93.js :3 dialogData 收当前协议号·:428-431
  initPage setCondition("atb900="+atb900)+query 零分页参数=过滤后行集全载非全表);
  ②Grid 无分页管理器(tdaa_dialog_tb93.jsp :27 views 仅 rowNumber/orderType:'client'/
  selection/binding/height·tb93Store_list.ds.js pageNumber:1/pageSize:10 系 POJODS
  模板初值非生效分页); ③setGridPagingSelectOne(unieap/ria3.3/lemis/util/Util.js)
  =onStoreChanged/onAfterPaging→setSelect(0) 自动选中·不建翻页器→旧端=本协议行
  全载一屏渲染无翻页控件; ④新增复制源=本协议最早单元(doAdd :442 getValueByHql
  min(atb930) where atb900=本协议·:451-453)非跨协议任选→新端全表任选=新设计语义
  (指导书-17 步12「任选在役行」系新工作流步骤非旧端复刻)。
刀面(unitagr.js loadTb93 一行·令文域):
  补 page:"1"+pageSize:"5000"(String 形=openZz :512/approval :210 先例)=全量语义忠实形;
  交互面 MAX_PAGE_SIZE=200 cap 在案(QueryExecutor :206·网关 :149 注释「交互面恒不变」)
  →当前实载 200 行·cap 放大候裁另议(回执三选项判语)。服务端零刀零 DDL。
硬门(令文验收): 弹窗 rows=cap 实载+37312 可见可选(rank129<200·双端同)+步13 保存/
  步14 同步原名回写两腿(PRC_变更结算单元名称 三表=TdInfraCases.changeCellName :490-493
  UPDATE tb93.atb931/tc93.(atb931,aab004)/tc90.(aab004,atc90x)·原名回写=同值 UPDATE)。
零净变门(B0): 37312 四列(tb93.atb931/tc93.aab004/tc90.aab004/tc90.atc90x)双端预核零漂移
  (全='（减员）吉林大学国际交流服务中心')→原名回写零净变; 探针内 B0 复核·漂移现形则写腿
  SKIP 申报勿写。写腿=生产行 37312 同值 UPDATE(指导书-17 勘注 v2 明令「单492 修后补
  37312 路径」+12-23 常设授权 UI 提交腿形)·前置/后置快照对照=零净变铁证。
腿: B0 基线+漂移门/S0 服执源字节(红=零分页参数病灶在证·绿=5000 在证+openZz :512 健康
  形零触碰)/A 腿=API 直调复刻两态真实载荷(红=不带参 rows=10·绿=带参 rows=200 cap 实载
  +37312 在 rows+totalCount=cnt 动态)/B 腿=playwright UI 真通路(进页→点「结算单元」→
  弹窗行数分态·绿=37312 行点击 pickTb93 form 五域回填断言)/C 腿=步13 保存(绿·UI 真点
  保存键+REQ 实发 200+toast「结算单元已保存」+tb93 行全列快照零净变)/D 腿=步14 同步
  (绿·UI 真点同步键+PRC 实发 200+toast「三表同步改名完成」+三表五列快照零净变)。
写面报备: 写腿=生产行 37312 同值 UPDATE(tb93 一行+tc93 1891 行+tc90 190 行同值·前置/后置
  快照对照零净变)+wb_audit_log 留痕不回滚(12-23 常设授权形); 零 DDL·零夹具·零自产行。
用法: ui492_diag.py [BASE] [RUN] [PGMODE local|ssh70] [--red]
"""
import json, os, shlex, subprocess, sys, time
import urllib.parse, urllib.request
from datetime import datetime

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "local"
RED = "--red" in sys.argv
MODE = "red" if RED else "green"
TS = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
KEY = "37312"

print(f"# BASE={BASE} run={RUN} pg={PGMODE} mode={MODE} script=ui492_diag.py TS={TS}")

NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP+1, NF) if cond else (NP, NF+1)
    print(f"{step} {tag} {name}" + (f" [{level}]" if level else "") + (f" | {extra}" if extra else ""))

def pg(q):
    if PGMODE == "ssh70":
        r = subprocess.run(["ssh", "vodserver@172.16.0.70",
            "PGPASSWORD=rcpq_dev psql -X -A -F'|' -t -h localhost -U rcpq -d rainbow_rcpq -c " + shlex.quote(q)],
            capture_output=True, text=True, timeout=60)
    else:
        r = subprocess.run(["psql", "-X", "-A", "-F|", "-t", "-h", "localhost",
                            "-U", "rcpq", "-d", "rainbow_rcpq", "-c", q],
                           capture_output=True, text=True, timeout=60,
                           env={**os.environ, "PGPASSWORD": "rcpq_dev"})
    return (r.stdout or "").strip()

CNT = pg("SELECT count(*) FROM tb93")
ok("B0a", "tb93 计数基线", CNT.isdigit() and int(CNT) > 1000, f"cnt={CNT}")
# 37312 rank(atb930 升序)——<200 则 cap 内可达
RK = pg(f"SELECT rn FROM (SELECT atb930, row_number() OVER (ORDER BY atb930) AS rn FROM tb93) t WHERE atb930={KEY}")
ok("B0b", f"37312 rank 实拍(rank={RK}·<200=cap 内可达)", RK.isdigit(), f"rank={RK}")

# 零净变漂移门: 四列 distinct 各=1 且同值(双端预核 2026-12-25 全同值)
D4 = pg(f"SELECT (SELECT atb931 FROM tb93 WHERE atb930={KEY}) = "
        f"(SELECT DISTINCT aab004 FROM tc93 WHERE atb930={KEY}) AND "
        f"(SELECT array_length(ARRAY(SELECT DISTINCT aab004 FROM tc93 WHERE atb930={KEY}),1))=1 AND "
        f"(SELECT array_length(ARRAY(SELECT DISTINCT aab004 FROM tc90 WHERE atb930={KEY}),1))=1 AND "
        f"(SELECT array_length(ARRAY(SELECT DISTINCT atc90x FROM tc90 WHERE atb930={KEY}),1))=1 AND "
        f"(SELECT DISTINCT aab004 FROM tc93 WHERE atb930={KEY}) = "
        f"(SELECT DISTINCT aab004 FROM tc90 WHERE atb930={KEY})")
CLEAN = (D4 == "t")
ok("B0c", "零净变漂移门(四列同值单值·原名回写前置条件)", CLEAN, f"d4={D4}")

# 前置快照(写腿零净变对照基线)
def snap():
    return pg(f"SELECT coalesce(atb931,'<NULL>') FROM tb93 WHERE atb930={KEY}")
def snap_wide():
    return (pg(f"SELECT coalesce(atb931,'<NULL>')||'|'||coalesce(aab004,'<NULL>') FROM tb93 WHERE atb930={KEY}") + "\n" +
            pg(f"SELECT coalesce(atb931,'<NULL>')||'|'||coalesce(aab004,'<NULL>')||'|'||count(*) FROM tc93 WHERE atb930={KEY} GROUP BY atb931,aab004") + "\n" +
            pg(f"SELECT coalesce(aab004,'<NULL>')||'|'||coalesce(atc90x,'<NULL>')||'|'||count(*) FROM tc90 WHERE atb930={KEY} GROUP BY aab004,atc90x"))
PRE = snap_wide() if CLEAN else ""
ok("B0d", "前置三表快照落定", (not CLEAN) or len(PRE) > 20, f"len={len(PRE)}")

# ── S0 服执源字节腿 ──
src = ""
try:
    with urllib.request.urlopen(BASE + "/js/pages/unitagr.js", timeout=15) as r:
        src = r.read().decode("utf-8", "replace")
except Exception as e:
    src = ""
ok("S0", "服执源可取", len(src) > 10000, f"len={len(src)}")
if RED:
    ok("S1", "红腿·loadTb93 零 page/pageSize 病灶字节在证",
       'iquery("REQ-tdaa_dialog_tb93-tb93Store-query", { store: "tb93Store" })' in src,
       "病灶载荷 verbatim 在证", "🚨预期红")
else:
    ok("S1", "绿腿·loadTb93 补 page/pageSize=5000 字节在证",
       '{ store: "tb93Store", page: "1", pageSize: "5000" }' in src,
       "刀面载荷在证")
    ok("S2", "openZz :512 健康形零触碰(pageSize=500 原样·回归守卫)",
       'atb900: String(row.atb900), page: "1", pageSize: "500"' in src,
       "同 REQ 另一调用点原样在证")

# ── A 腿·API 直调复刻两态真实载荷 ──
def iquery(params):
    q = urllib.parse.urlencode(params)
    try:
        with urllib.request.urlopen(BASE + "/interaction/REQ-tdaa_dialog_tb93-tb93Store-query?" + q,
                                    timeout=30) as r:
            return json.loads(r.read().decode("utf-8", "replace"))
    except Exception as e:
        return {"__err": str(e)}

if RED:
    j = iquery({"store": "tb93Store"})   # 复刻修前载荷(零分页参数)
    rows = j.get("rows") or []
    ok("A1", "红腿·无参直调 rows=10 病灶在证(DEFAULT_PAGE_SIZE=10)",
       len(rows) == 10, f"rows={len(rows)} totalCount={j.get('totalCount')}", "🚨预期红")
    hit = any(str(r.get("atb930")) == KEY for r in rows)
    ok("A2", f"红腿·37312 不在 rows(rank={RK}>10 不可达病灶)",
       not hit, f"hit={hit}", "🚨预期红")
else:
    j = iquery({"store": "tb93Store", "page": "1", "pageSize": "5000"})  # 复刻修后载荷
    rows = j.get("rows") or []
    ok("A1", f"绿腿·带参直调 rows=200 cap 实载(MAX_PAGE_SIZE=200·cnt={CNT})",
       len(rows) == 200, f"rows={len(rows)} totalCount={j.get('totalCount')}")
    hit = any(str(r.get("atb930")) == KEY for r in rows)
    ok("A2", f"绿腿·37312 在 rows 内(rank={RK}≤200 可达硬门)", hit, f"hit={hit}")
    ok("A3", f"totalCount=cnt 全量元数据在证({CNT})", str(j.get("totalCount")) == CNT,
       f"totalCount={j.get('totalCount')} cnt={CNT}")

# ── B 腿·playwright UI 真通路 ──
ui_ok = False
btn_ok = False
form_atb900 = form_atb931 = ""
try:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pgp = b.new_page()
        pgp.set_default_timeout(12000)
        pgp.goto(f"{BASE}/?tab=unitagr", wait_until="domcontentloaded")
        pgp.wait_for_timeout(3500)
        dlg_btn = pgp.locator("button:visible", has_text="结算单元").first
        dlg_btn.click()
        pgp.wait_for_timeout(2500)
        dlg = pgp.locator(".el-dialog:visible", has_text="结算单元").first
        nrows = dlg.locator(".el-table__row").count()
        if RED:
            ok("B1", "红腿·弹窗网格行数=10 病灶在证(无翻页控件·深行号不可达)",
               nrows == 10, f"rows={nrows}", "🚨预期红")
        else:
            ok("B1", f"绿腿·弹窗网格行数=200 cap 实载(cnt={CNT}·rows=totalCount 候裁项)",
               nrows == 200, f"rows={nrows}")
            tgt = dlg.locator(".el-table__row", has_text=KEY).first
            tgt.scroll_into_view_if_needed()
            tgt.click()
            pgp.wait_for_timeout(1200)
            # pickTb93 form 回填: 弹窗内 el-input 值断言(atb931/atb900/…五域 v-model)
            inputs = dlg.locator(".el-form .el-input__inner")
            vals = inputs.evaluate_all("els => els.map(e => e.value)")
            form_atb931 = vals[0] if len(vals) > 0 else ""
            form_atb900 = vals[1] if len(vals) > 1 else ""
            ok("B2", "绿腿·37312 选中+pickTb93 form 回填(atb931=原名/atb900=58332)",
               form_atb931 == "（减员）吉林大学国际交流服务中心" and form_atb900 == "58332",
               f"atb931={form_atb931!r} atb900={form_atb900!r} vals={vals}")
            # ── C 腿·步13 保存(UI 真点保存键·仅绿+漂移门过) ──
            if CLEAN:
                PRE1 = snap()
                cap2 = []
                pgp.on("response", lambda r: cap2.append(r.status)
                       if "REQ-tdaa_dialog_tb93-tb93Store-save" in r.url else None)
                dlg.locator("button:visible", has_text="保存").first.click()
                pgp.wait_for_timeout(3000)
                toasts = pgp.locator(".el-message").all_inner_texts()
                ok("C1", "步13·UI 保存键 REQ 实发 200", 200 in cap2, f"cap={cap2}")
                ok("C2", "步13·toast「结算单元已保存」", any("结算单元已保存" in t for t in toasts),
                   f"toasts={toasts}")
                POST = snap()
                ok("C3", "步13·tb93 行后置快照==前置(同值 UPDATE 零净变铁证)",
                   POST == PRE1, f"pre={PRE1!r} post={POST!r}")
            # ── D 腿·步14 同步原名回写(UI 真点同步键·仅绿+漂移门过) ──
            if CLEAN and form_atb931 == "（减员）吉林大学国际交流服务中心":
                cap3 = []
                pgp.on("response", lambda r: cap3.append(("PRC", r.status))
                       if "PKG_SYNCHR_UPDATE" in r.url else None)
                dlg.locator("button:visible", has_text="同步结算单元名称").first.click()
                pgp.wait_for_timeout(3500)
                toasts = pgp.locator(".el-message").all_inner_texts()
                prc = [x for x in cap3 if isinstance(x, tuple)]
                ok("D1", "步14·UI 同步键 PRC 实发 200", any(s == 200 for _, s in prc), f"cap={prc}")
                ok("D2", "步14·toast「三表同步改名完成 (tb93/tc93/tc90)」",
                   any("三表同步改名完成" in t for t in toasts), f"toasts={toasts}")
                POSTW = snap_wide()
                ok("D3", "步14·三表五列后置快照==前置(原名回写零净变铁证)", POSTW == PRE,
                   f"pre_len={len(PRE)} post_len={len(POSTW)}")
        ui_ok = True
        b.close()
except Exception as e:
    ok("B1", f"UI 腿异常({type(e).__name__}: {str(e)[:100]})", False, "EXC")

# ── E 腿·收束 ──
ok("E0", "UI 腿完成", ui_ok, "")
print(f"\nSUMMARY {MODE}: PASS={NP} FAIL={NF} RC={1 if NF else 0}")
sys.exit(1 if NF else 0)
