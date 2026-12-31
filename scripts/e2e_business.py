#!/usr/bin/env python3
"""端到端业务验证: 一个派遣员工从签约→审核→险金→工资→核对→到账→发票→续签→终止全链。

前置: app 于 localhost:18080; PG rainbow_rcpq; jiaq 经办人。
每一节点走新系统 API(/proc 过程网关 + /interactions 交互网关), 断言跨环节数据传播。
步骤 11b=UI 层提交腿(单490 恒行首例·2026-12-23): API 直调测不出前端断链——emplq bl 调转
真提交恰一次(playwright 驱动·需 Chromium), tb91 26 型行按 atb910>B0 段位自清。
基线: 桥前鼻祖套件(2026-11-21 前后端缺口总账波); 断言 24+UI 腿 5; 运行: python3 scripts/e2e_business.py
用法: python3 scripts/e2e_business.py
"""
import json
import os
import http.cookiejar
import urllib.request
import urllib.parse
import subprocess
import datetime

BASE = "http://localhost:18080"   # 单570 责令勘形随动: 本地罐恒行=SERVER_PORT=18080 TZ 双旗(2026-12-25 单492 班次起)·8080 旧形废(battery437.sh :11 同形先例)
OPER = {"aae011": "jiaq", "aae017": "4101", "aae019": "贾悫",
        "aae020": "吉林省彩虹人才开发咨询服务有限公司", "aae022": "410100000000"}

# 单575 登录会话: RCPQ575_PW 设了才登录(守卫开实例必需); 守卫关实例不设 env=行为零变化。
# /auth/login 控制器双态常驻(ConditionalOnProperty 只挂守卫 Filter 不挂 Controller), 故 env+守卫关亦可登录。
_OPENER = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
_PW575 = os.environ.get("RCPQ575_PW") or ""
if _PW575:
    _lr = _OPENER.open(urllib.request.Request(
        BASE + "/auth/login", data=json.dumps({"username": "jiaq", "password": _PW575}).encode(),
        headers={"Content-Type": "application/json"}), timeout=20)
    _lb = json.load(_lr)
    assert _lb.get("account") == "jiaq", f"e2e 登录失败: {_lb}"
import datetime
_ym = datetime.date.today().strftime("%Y%m")
_y = int(_ym[:4]); _m = int(_ym[4:])
_ny = f"{_y + (_m == 12)}{( _m % 12) + 1:02d}"   # 下月
YM = _ym          # 办理月(险金计算/工资/到账等当月步骤)
NY = _ny          # 费用开始年月: 每月 a951(=5)号后当月不可新办(AA95 时限守卫), 恒用下月
P = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-tAc"],
                   capture_output=True, text=True)


def sql(q: str):
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-tAc", q],
                       capture_output=True, text=True, env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    return (r.stdout or "").strip()


def post(path: str, body: dict) -> dict:
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode(),
                                headers={"Content-Type": "application/json"})
    return json.load(_OPENER.open(req, timeout=120))


def proc(name: str, body: dict) -> dict:
    return post("/proc/" + urllib.parse.quote(name), body)


def step(n, title):
    print(f"\n=== 步骤 {n}: {title} ===")


results = []


def check(label, cond, detail=""):
    print(("  PASS " if cond else "  FAIL ") + label + (f"  [{detail}]" if detail else ""))
    results.append((label, bool(cond)))


# 合法身份证生成
W = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2, 1]
CK = "10X98765432"

# 成年固定生日 + 顺序号防重(3 位, 已存在则递增)
def gen_id(seq):
    b = "22010219961105" + f"{seq:03d}"
    s = sum(int(b[i]) * W[i] for i in range(17))
    return b + CK[s % 11]

_seq = 1
ID18 = gen_id(_seq)
while (sql(f"SELECT COUNT(*) FROM ac01 WHERE aac002='{ID18}'") not in ("0", "")
       or sql(f"SELECT COUNT(*) FROM tc90 WHERE aac002='{ID18}'") not in ("0", "")):
    _seq += 1
    ID18 = gen_id(_seq)
NAME = "端到端验证员"

# 263 单恒行③运行时化(262 验收移交·tb91 尾差 8 行=历跑自产物堆积课): 批始基线快照,
# 步骤 12 按 本批实体键(ID18/ace 族/atc900)+段位谓词(atb970/atb990>批始 max·有界)自收
# 全部自产物→「本波自产物=0」批尾硬断言。
B0 = {
    "tb97": sql("SELECT coalesce(max(atb970),0) FROM tb97"),
    "tb99": sql("SELECT coalesce(max(atb990),0) FROM tb99"),
    "tb91": sql("SELECT coalesce(max(atb910),0) FROM tb91"),   # 单490 UI 腿(11b): 26 型行 atb91z/atb900 双空=实体键谓词收不着→段位有界收
    "aa95": sql("SELECT count(*) FROM aa95"),
    "aa96": sql("SELECT count(*) FROM aa96"),
    "ab06": sql("SELECT coalesce(max(id),0) FROM ab06"),
    "ts": sql("SELECT to_char(now(),'YYYY-MM-DD HH24:MI:SS')"),
}

step(0, "准备: 合法测试身份证 + 批次号")
print("  身份证:", ID18, " (按当天日期生成, 重跑不冲突)")
ace = sql("SELECT nextval('seq_ce10_ace100')")
print("  批次:", ace)

step(1, "业务员·新签合同批量导入(员工导入校验)")
sql(f"""INSERT INTO tc90_bp (id, ace100, aac002, aac003, aac005, aac011, aac012, aae00p, aae005, atc902,
  atc90ax, aac009, aac013, atc909, atc90b, atc90a, atc90c, atc90d, atc905, atc907, atc908, atc90ah,
  aae002, atb90c, atb90a, atb90b, atc90zb, aaa401, aaa100, aaa203, aaa301, atc90p,
  aab004_1, aae00a, atb930, atb900, aab001, aab004)
VALUES (nextval('seq_tc90_id'), {ace}, '{ID18}', '{NAME}', '01-汉族', '11-研究生', '91-其他人员',
  '1-派遣', '13000000000', '长春市南关区测试路1号', '2035-12-31', '10-城镇失业', '1-城镇新增', '1-全职',
  '2026-11-01', '1-固定期限', '2026-11-01', '2028-11-01', '6800', '1-标准工时', '端到端测试岗', '0-否',
  '{NY}', '0-否', '150', '0', '1-是', '1-是', '220100000000-吉林省长春市', '{NY}', '6800', '0-未参保',
  '端到端部', 'E2E001', 37312, 58332, 151, '（减员）吉林大学国际交流服务中心')""")
r = proc("PKG_派遣批量导入.PRC_员工导入校验", {"ace100": ace, "aae011": "jiaq"})
check("校验 appCode=1", r.get("appCode") == 1, str(r.get("errMsg"))[:50])

step(2, "业务员·新签合同提交(生成 AC01/TC90/TB91/TC90_LIST)")
r = proc("PKG_派遣批量导入.PRC_员工导入提交", {"ace100": ace, "aae011": "jiaq"})
check("提交 appCode=1", r.get("appCode") == 1, str(r.get("errMsg"))[:50])
st = sql(f"""SELECT 'ac01='||COALESCE((SELECT COUNT(*)::text FROM ac01 WHERE aac002='{ID18}'),'0')
  ||' tc90='||COALESCE((SELECT atc900::text FROM tc90 WHERE aac002='{ID18}' LIMIT 1),'-')
  ||' atb90r='||COALESCE((SELECT atb90r FROM tc90 WHERE aac002='{ID18}' LIMIT 1),'-')
  ||' tb91='||COALESCE((SELECT atb911||'/'||atb912 FROM tb91 WHERE atb91z=(SELECT MAX(atc900) FROM tc90 WHERE aac002='{ID18}')),'-')""")
print("  ", st)
atc900 = sql(f"SELECT max(atc900) FROM tc90 WHERE aac002='{ID18}'")
check("AC01 已生成", "ac01=1" in st)
check("TC90 待审(atb90r=2)", "atb90r=2" in st)
check("TB91 审核流水(20/2)", "20/2" in st)

step(3, "审核岗·新签审核通过(交互网关 doXinqCommit)")
# UniEAP 行编辑保存模型: 审核岗在页面把状态改好(atb90r=3 / atb912=3)后整行提交
AUD = "吉林省彩虹人才开发咨询服务有限公司"
tc90row = sql("SELECT json_build_object('atc900', atc900, 'aac001', aac001, 'atb90r', '3', "
  f"'bae011', 'jiaq', 'bae017', '4101', 'bae019', '贾悫', 'bae020', '{AUD}', 'bae022', '410100000000') "
  f"FROM tc90 WHERE atc900={atc900}")
tb91row = sql("SELECT json_build_object('atb910', atb910, 'atb91z', atb91z, 'atb911', atb911, 'atb912', '3', "
  f"'bae011', 'jiaq', 'bae017', '4101', 'bae019', '贾悫', 'bae020', '{AUD}', 'bae022', '410100000000', "
  "'bae036', to_char(now(), 'YYYY-MM-DD\"T\"HH24:MI:SS')) "
  f"FROM tb91 WHERE atb91z={atc900} AND atb911='20' ORDER BY atb910 DESC LIMIT 1")
r = post("/interaction/" + urllib.parse.quote("REQ-tdbf__dialog_xinqcl-commit"),
         {"tc90": json.loads(tc90row), "tb91": json.loads(tb91row)})
st = sql(f"SELECT atb90r FROM tc90 WHERE atc900={atc900}")
tb = sql(f"SELECT atb912 FROM tb91 WHERE atb91z={atc900} AND atb911='20' ORDER BY atb910 DESC LIMIT 1")
check("审核通过 atb90r=3(生效)", st == "3", "atb90r=" + st)
check("TB91 已审(3)", tb == "3", "atb912=" + tb)

step(4, "险金计算(当月)")
r = proc("PKG_人才派遣公共.PRC_计算险金", {"atc900": atc900, "aae002": YM})
check("计算险金 appCode=1", r.get("appCode") == 1, f"atc9eh={r.get('atc9eh')}")

step(5, "工资岗·当月工资行生成(TC93 编制)")
tc90r = sql(f"SELECT json_build_object('atb900', atb900, 'atb930', atb930, 'aab001', aab001, 'atc900', atc900) FROM tc90 WHERE atc900={atc900}")
tc90j = json.loads(tc90r)
sql(f"""INSERT INTO tc93 (atc900, atc930, baz001, baz002, atb900, aab001, aab004, atb930, atb931, aac001, aac002, aac003,
  atc931, atc932, atc937, aae001, atc93aa, atc93x, atc93p, aae011)
SELECT {atc900}, nextval('seq_tc93_atc930'), nextval('seq_sys_baz001'), nextval('seq_sys_baz002'),
  {tc90j['atb900']}, {tc90j['aab001']}, a.aab004, a.atb930, a.atc90x, a.aac001, a.aac002, a.aac003,
  {YM}, {YM}, '1', {YM}, 6800, 6800, '1', 'jiaq' FROM tc90 a WHERE a.atc900={atc900}""")
t930 = sql(f"SELECT atc930 FROM tc93 WHERE aac002='{ID18}' AND atc931={YM} LIMIT 1")
check("TC93 当月工资行生成", bool(t930), "atc930=" + str(t930))

step("5b", "工资岗·行编辑保存(tddd.doSaveTc93 — 忠实坏功能: SALARYCOMPUTESINGLE 不存在)")
try:
    r = post("/interaction/" + urllib.parse.quote("REQ-tddd_dialog_mod_doSave"),
             {"tc93": {"atc930": t930, "atc93x": "6800", "atc93p": "1"}})
    saved = str(r.get("doSaveTc93", ""))
except Exception as e:
    body = e.read().decode() if hasattr(e, "read") else str(e)
    saved = body
# 网关对未捕获异常统一 500, 错误详情落服务端日志(已人工核对含 SALARYCOMPUTESINGLE)
check("忠实坏功能触发(HTTP500)", "500" in saved or "Internal Server Error" in saved, saved[-70:] if saved else "")

step(6, "工资核对导入(业务员拿工资表对账)")
sql(f"""INSERT INTO tc93_bp1 (id, ace100, aac002, aac003, atc93aa, atc93k, atc93m)
VALUES (COALESCE((SELECT MAX(id)+1 FROM tc93_bp1),1), {ace}, '{ID18}', '{NAME}', '6800', '0', '0')""")
r = proc("PKG_IMP.PRC_CHECK_TC93",
         {"ace100": ace, "atb930": "37312", "atc931": YM, "atc932": YM, "atc937": "1"})
check("核对 appCode=1", r.get("appCode") == 1)
bpstate = sql(f"SELECT ace10a FROM tc93_bp1 WHERE ace100={ace} AND aac002='{ID18}' AND atc93aa='6800'")
check("核对通过(ace10a=3)", bpstate == "3", "ace10a=" + str(bpstate))

step(7, "工资核对提交(最低工资 80% 门槛 + atc93p='0' 确认)")
r = proc("PKG_IMP.PRC_COMMIT_TC93",
         {"ace100": ace, "atc932": YM, "atc931": YM, **OPER})
p93 = sql(f"SELECT atc93p FROM tc93 WHERE atc930={t930}")
bp1 = sql(f"SELECT ace10a FROM tc93_bp1 WHERE ace100={ace} AND aac002='{ID18}' AND atc93aa='6800'")
check("工资确认 atc93p=0", p93 == "0", "atc93p=" + str(p93))
check("核对行完成(ace10a=1)", bp1 == "1", "ace10a=" + str(bp1))

step(8, "出纳·银行到账导入(工行)")
ace97 = sql("SELECT nextval('seq_ce10_ace100')")
sql(f"INSERT INTO tb97_bp (id, ace100, abp001, abp002, abp005) VALUES (nextval('seq_tb97_bp_id'), {ace97}, '2026-11-20', '{NAME}服务费', '5000')")
r = proc("PKG_派遣批量导入.PRC_工行到账导入校验", {"ace100": ace97})
r = proc("PKG_派遣批量导入.PRC_工行到账导入提交", {"ace100": ace97, "aae011": "jiaq"})
tb97n = sql(f"SELECT COUNT(*) FROM tb97 WHERE aab004 LIKE '端到端验证员%'")
check("到账落库 TB97", int(tb97n) >= 1, f"rows={tb97n}")

step(9, "开票岗·发票导入")
ace99 = sql("SELECT nextval('seq_ce10_ace100')")
sql(f"""INSERT INTO tb99_bp (id, ace100, aaa030, aaa031, abp001, abp002, abp003, abp004)
VALUES (nextval('seq_tb99_id'), {ace99}, 1, '端到端户头', '{NAME}单位发票抬头', '1-借发票', '1-普票', '3000')""")
r = proc("PKG_派遣批量导入.PRC_发票导入校验", {"ace100": ace99})
r = proc("PKG_派遣批量导入.PRC_发票导入提交", {"ace100": ace99, "aae011": "jiaq"})
tb99n = sql("SELECT COUNT(*) FROM tb99 WHERE atb99y LIKE '端到端验证员%'")
check("发票落库 TB99", int(tb99n) >= 1, f"rows={tb99n}")

step(10, "业务员·合同续签导入")
sql(f"""INSERT INTO tc90_bp3 (id, ace100, aac002, aac003, atb930, aab001, aab004, aab004_1, aae00b, atc908, atc90a, atc90c, atc90d)
VALUES (nextval('seq_tc90_bp3_id'), nextval('seq_ce10_ace100'), '{ID18}', '{NAME}', 37312, 151,
  '（减员）吉林大学国际交流服务中心', '端到端续签部', 'E2E002', '续签岗', '1-固定期限', '2028-12-01', '2030-12-01')""")
ace3 = sql("SELECT ace100 FROM tc90_bp3 WHERE aac003='端到端验证员' ORDER BY ace100 DESC LIMIT 1")
r = proc("PKG_派遣批量导入.PRC_员工续签校验", {"ace100": ace3, "aae011": "jiaq"})
r = proc("PKG_派遣批量导入.PRC_员工续签提交", {"ace100": ace3, "aae011": "jiaq"})
f2 = sql(f"SELECT atc90f FROM tc90 WHERE atc900={atc900}")
qd = sql(f"SELECT COUNT(*) FROM tc90_qdls WHERE atc900={atc900}")
check("续签 atc90f=2", f2 == "2", "atc90f=" + str(f2))
check("签订历史 QDLS", int(qd) >= 1, f"rows={qd}")

step(11, "业务员·合同终止导入")
sql(f"""INSERT INTO tc90_bp1 (id, ace100, aac002, aac003, atb930, aab001, aab004, atc90i, aae003, atc90k, atc90l, atc90n, atc90av)
VALUES (COALESCE((SELECT MAX(id)+1 FROM tc90_bp1),1), nextval('seq_ce10_ace100'), '{ID18}', '{NAME}', 37312, 151,
  '（减员）吉林大学国际交流服务中心', '2028-12-31', '202812', '09-职工个人原因', '0-否', '0-否', '202812')""")
ace1 = sql(f"SELECT ace100 FROM tc90_bp1 WHERE aac002='{ID18}' AND aac003='{NAME}' ORDER BY ace100 DESC LIMIT 1")
r = proc("PKG_派遣批量导入.PRC_员工终止导入校验", {"ace100": ace1, "aae011": "jiaq"})
r = proc("PKG_派遣批量导入.PRC_员工终止导入提交", {"ace100": ace1, "aae011": "jiaq"})
term = sql(f"SELECT atb90r||'/'||coalesce(atc90i::text,'-')||'/'||coalesce(jynum,'-') FROM tc90 WHERE atc900={atc900}")
tb9123 = sql(f"SELECT atb911||'/'||coalesce(atb912,'-') FROM tb91 WHERE atb91z={atc900} AND atb911='23' LIMIT 1")
check("终止生效(atb90r=2+终止日期)", term.startswith("2/2028-12-31"), term)
# 桥单 025 加固: jynum 仅在终止提交 atb90r='3' 门内赋值——非空即终止实弹指纹(防出生值虚绿, 回执 024)
check("终止实弹指纹(jynum 非空)", "NULL" not in term and term.count("/") >= 2 and term.split("/")[2] not in ("-", ""), term)
check("终止审核流水(23)", tb9123.startswith("23"), tb9123)

step("11b", "UI 层提交腿(单490 恒行首例·API 直调盲区课): emplq bl 调转真提交")
# e2e API 直调测不出前端断链(单490: lxNow 本页缺定义=blConfirm 首句 ReferenceError 被
# 外层 catch 吞=零请求零提示零 pageerror 四无线索)——主流程提交键至少一条 UI 层断言,
# 后续各面照此恒行(f9 ticket 20261222-490 任务⑤)。真提交恰一次→tb91 26 型待审一行
# (步骤 12 按 atb910>B0 段位自清·atb91z/atb900 双空故实体键谓词收不着)。
# 需 playwright(Chromium)·走 localhost:18080 在役罐; UI 失败不中断后续清理。
_ts11b = sql("SELECT to_char(now(),'YYYY-MM-DD HH24:MI:SS')")
try:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page()
        pg.set_default_timeout(9000)
        cap = []
        pg.on("response", lambda r: cap.append(r.status) if "REQ-047bd90c" in r.url else None)
        pg.goto(f"{BASE}/?tab=emplq", wait_until="domcontentloaded")
        pg.wait_for_timeout(3500)
        if _PW575 and "login.html" in pg.url:   # 单575 守卫开实例: 浏览器会话补登录(守卫关=零变化)
            pg.fill("[data-testid=login-account]", "jiaq")
            pg.fill("[data-testid=login-password]", _PW575)
            pg.click("[data-testid=login-submit]")
            pg.wait_for_url("**tab=emplq*", timeout=15000)
            pg.wait_for_timeout(3500)
        src = pg.evaluate("async () => await (await fetch('/js/pages/emplq.js')).text()")
        check("UI 腿·服执源含 lxNow 定义(修刀载罐证)", "function lxNow()" in src, f"len={len(src)}")
        pbl = pg.locator("div[id='pane-bl']")
        pg.locator(".el-tabs__item:visible", has_text="变更结算单元调转").first.click()
        pg.wait_for_timeout(1200)

        def sel_of(label):
            return pbl.locator("label", has_text=label).first.locator(
                "xpath=following::*[contains(@class,'el-select')][1]").first

        def opts_now():
            return pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").evaluate_all(
                "els => els.map(e => e.textContent.trim())")

        chosen = None
        for cand in ["(39612)", "(37225)", "(37226)"]:   # 单486 g06 t33 候选序(37312 对 jiaq 不可见)
            sel = sel_of("调转前结算单元")
            sel.click(); pg.wait_for_timeout(600)
            items = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
            texts = opts_now()
            hit = next((i for i, t in enumerate(texts) if cand in (t or "")), None)
            if hit is None:
                pg.click("body"); pg.wait_for_timeout(300)
                continue
            items.nth(hit).click(); pg.wait_for_timeout(2800)
            if pbl.locator(".el-table").nth(0).locator(".el-table__row").count() >= 1:
                chosen = texts[hit]
                break
        check("UI 腿·调转前单元出行", bool(chosen), f"unit={chosen!r}")
        sel2 = sel_of("调转后结算单元")
        sel2.click(); pg.wait_for_timeout(600)
        items = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
        texts = opts_now()
        tgt = None
        for i, t in enumerate(texts):          # 目标须异单元(旧守卫: 同单元拦)
            if t and t != chosen:
                items.nth(i).click(); tgt = t; break
        pg.wait_for_timeout(500)
        row = pbl.locator(".el-table").nth(0).locator(".el-table__row").first
        row.locator(".el-checkbox").first.click(); pg.wait_for_timeout(400)
        pbl.locator("button:visible", has_text="调转>>").first.click()
        pg.wait_for_timeout(1000)
        rr = pbl.locator(".el-table").nth(1).locator(".el-table__row").count()
        check("UI 腿·行迁入待调转清单", rr == 1, f"right={rr} target={tgt!r}")
        pbl.locator("button", has_text="提交到审核").first.click()
        pg.wait_for_timeout(1000)
        ctext = atext = ""
        try:
            mb = pg.locator(".el-message-box:visible").first
            ctext = mb.inner_text() if mb.count() else ""
            mb.locator("button", has_text="确定").first.click()
            pg.wait_for_timeout(2500)
            mb2 = pg.locator(".el-message-box:visible").first
            atext = mb2.inner_text() if mb2.count() else ""   # 成功 alert 异步二段读(g06 t31 形)
            if atext:
                mb2.locator("button", has_text="确定").first.click()
        except Exception as e:
            atext = f"EXC {type(e).__name__}: {str(e)[:80]}"
        check("UI 腿·提交成功 alert+REQ-047bd90c 实发(修前=零请求静默死)",
              "已经提交成功" in atext and len(cap) >= 1,
              f"confirm={ctext[:16]!r} alert={atext[:44]!r} reqs={cap}")
        pg.wait_for_timeout(1500)
        b.close()
except ImportError as e:
    check("UI 腿·playwright 不可用(环境缺依赖·非业务失败·如实申报)", False, str(e)[:80])
except Exception as e:
    check("UI 腿·UI 流程异常(如实申报·不影响后续清理)", False, f"{type(e).__name__}: {str(e)[:120]}")
n26 = sql(f"SELECT count(*) FROM tb91 WHERE atb911 LIKE '26%' AND aae036 >= '{_ts11b}'::timestamp")
check("UI 腿·tb91 26 型落库(恰+1·同 12-23 .70 库证 50000283 形)", n26 == "1", f"new26={n26}")

step(12, "自清场(263 单恒行③运行时化·262 tb91 尾差 8 行课)")
# 删面=本批自产物, 谓词三类: ①本批实体键(aac002=ID18/atc900/ace100 IN 本批 ace 族——ID18
# 每跑新生成不可能撞存量=主键甄别非业务值匹配) ②段位有界(atb970/atb990>批始 max=
# 本批 nextval 发号) ③audit 按 action 族+时窗。先子后父; aa95/aa96/ab06 断言零增量。
A0 = B0["ts"].replace(" ", "T")  # audit 时窗下界
del_aces = ",".join({str(x) for x in (ace, ace97, ace99, ace3, ace1) if x})
# 课(263 实弹·tb91@50000802 残留定谳): 续签提交(步骤 10)就地更新主链不插新行不写
# tb91(TdbpImportCases.commitRenewImport 实锚)——但 tb91.atb91z 语义随写侧漂移:
# bp4 变更族挂 atc920 变更单号, 属主键=tb91.atb900 列——双键域 atb900+atb91z 才齐;
# 删 tc90 前先收 ID18 名下全键集(tc90 删后子查询空集→NOT IN 恒真课反向应用);
# 空集兜底 '0' 占位。
_t90s = sql(f"SELECT COALESCE(string_agg(atc900::text,','),'0') FROM tc90 WHERE aac002='{ID18}'")
# tb91.atb900=varchar(bp4 写 str(atc900))——引号包裹防 varchar=integer 无操作符(263 实弹④)
_t90q = ",".join(f"'{k}'" for k in _t90s.split(","))
for q in (
    f"DELETE FROM tc93_bp1 WHERE ace100 IN ({del_aces}) OR aac002='{ID18}'",
    f"DELETE FROM tc93 WHERE atc900 IN ({_t90s})",
    f"DELETE FROM tb91 WHERE atb900 IN ({_t90q}) OR atb91z IN ({_t90s})",
    f"DELETE FROM tb91 WHERE atb910>{B0['tb91']}",          # 段位: 11b UI 腿 26 型行(atb91z/atb900 双空·并发窗内他侧行同 tb97/99 课)
    f"DELETE FROM tc90_list WHERE atb910>{B0['tb91']} AND aae100='0' AND atb90r='2'",  # 单519: 11b 归档行段位三界收(566 申报原形·历史残留 20 行实证谓词有效)
    f"DELETE FROM tc90_qdls WHERE atc900 IN ({_t90s})",
    f"DELETE FROM tc90 WHERE aac002='{ID18}'",
    f"DELETE FROM ac01 WHERE aac002='{ID18}'",
    f"DELETE FROM tb97 WHERE atb970>{B0['tb97']}",          # 段位: 本批到账发号
    f"DELETE FROM tb99 WHERE atb990>{B0['tb99']}",          # 段位: 本批发票发号
    f"DELETE FROM tb97_bp WHERE ace100 IN ({del_aces})",
    f"DELETE FROM tb99_bp WHERE ace100 IN ({del_aces})",
    f"DELETE FROM tc90_bp WHERE aac002='{ID18}' OR ace100 IN ({del_aces})",
    f"DELETE FROM tc90_bp1 WHERE aac002='{ID18}' OR ace100 IN ({del_aces})",
    f"DELETE FROM tc90_bp3 WHERE aac002='{ID18}' OR ace100 IN ({del_aces})",
    f"""DELETE FROM wb_audit_log WHERE aae036 >= '{B0["ts"]}'::timestamp AND (
        action LIKE 'interaction:REQ-tdbf%' OR action LIKE 'interaction:REQ-tddd%'
        OR action LIKE 'proc:PKG_派遣批量导入%' OR action LIKE 'proc:PKG_人才派遣公共%')""",
):
    sql(q)
zz = sql(f"""SELECT (SELECT COUNT(*) FROM ac01 WHERE aac002='{ID18}')
  ||'/'||(SELECT COUNT(*) FROM tc90 WHERE aac002='{ID18}')
  ||'/'||(SELECT COUNT(*) FROM tb91 WHERE atb900 IN ({_t90q}) OR atb91z IN ({_t90s}) OR atb910>{B0['tb91']})
  ||'/'||(SELECT COUNT(*) FROM tc90_list WHERE atb910>{B0['tb91']} AND aae100='0' AND atb90r='2')
  ||'/'||(SELECT COUNT(*) FROM tc93 WHERE atc900 IN ({_t90s}))
  ||'/'||(SELECT COUNT(*) FROM tb97 WHERE atb970>{B0['tb97']})
  ||'/'||(SELECT COUNT(*) FROM tb99 WHERE atb990>{B0['tb99']})
  ||'/'||(SELECT COUNT(*) FROM wb_audit_log WHERE aae036 >= '{B0["ts"]}'::timestamp
          AND action LIKE 'proc:PKG_派遣批量导入%')""")
check("自清场零残留(八表·单519 增 tc90_list)", zz == "0/0/0/0/0/0/0/0", zz)
_a95, _a96 = sql("SELECT count(*) FROM aa95"), sql("SELECT count(*) FROM aa96")
check("aa95/aa96 零增量", _a95 == B0["aa95"] and _a96 == B0["aa96"],
      f"aa95 {B0['aa95']}->{_a95} aa96 {B0['aa96']}->{_a96}")
check("ab06 零增量", sql(f"SELECT count(*) FROM ab06 WHERE id>{B0['ab06']}") == "0")

print("\n" + "=" * 60)
fails = [r for r in results if not r[1]]
print(f"端到端结果: {len(results) - len(fails)}/{len(results)} 通过" + (f"，失败 {len(fails)}" if fails else "，全链 PASS"))
for lbl, ok in results:
    if not ok:
        print("  FAIL:", lbl)
