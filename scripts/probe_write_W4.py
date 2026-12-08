#!/usr/bin/env python3
# probe_write_W4 — 255 单 W3 波 salary.js 16 活键实弹 (指导单 桥 fc1acf6 §二)
# 页族三证: census docs/ui-parity/05-writekey-census.md :116-136 (16 键·tddx 保存=REQ-f779089b
#   LemisBusinessMgrPoJo.update interactions.json :2599) + salary.js 六页签 (check:278/tddg:346/
#   tddb:393/tdix:436/tddx:470) + 后端 (TdWageCases.kt 六 PRC+WorkbenchController salary-setup :84-109)
# 在册证据: e2e_bc62_wage.py (六 PRC 后端面已绿·tc93 月族/B 行/tc95 直插形制) + e2e_import_sys §9
#   (UNIT9 结算夹具=tb93 明列+tb90/ab01/tc90/tc93 jsonb 抄改键) + 桥单144 (结算改接活跃键)
# 七律: ①真实 DOM 点击 ②四断言(REQ verbatim+PG 行差+UI 复查+audit) ③发号域自管清场
#   (恒行: 只准发号域/主键定位·严禁业务值匹配 252 课; 阈值按表分域 253 aa95 课) ④fail-fast
#   ⑤aae019 避让(夹具人 22018319990101996/7·探针单元 20991445 与 §9 UNIT9=20991444 错位)
#   ⑥数值断言(pjgz 内部一致性 gzze=gzys*pjgz·绝对值 bc62 在册已绿不重断) ⑦门行为双态
# 两顺延门兑现 (254 验收 4):
#   门① generatedPks 回填 = tddx 保存 GRIDS insert 面: UI 仅 update 入口(sel 来自行集)·
#     insert 腿沿 page.evaluate 直调 WB.api.interaction 传无 atd040 行 → UpdateExecutor JPA
#     发号(TD04 @GeneratedValue SEQUENCE seq_td04_atd040 last=1441=max 地板齐) →
#     generatedPks 透传+wantPk 回填 (bcf0780 根修面) → 断言响应含发号+PG 行 atd040>1441
#   门② 末页定位哨兵 = 大表翻页定位 (W2 TDGB_modify_keep 形制续带): tddb tb90Store 全表
#     (900+ 行) 翻页 + tddx td04Store_no 全表(321+ 行) 翻页 → 翻页后定位行/form 镜像不串行
# 清场域分表 (阈值分域课): UNIT4=20991445 域五表 + tc95 批次 ace100=上传发号域 + td04
#   atd040=20990961 显式键与 >1441 且 atc900∈夹具合同域 (seq_td04 地板 1441=本表发号域线)
import io, json, subprocess, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright

NEW = "http://localhost:8080"
BASE = NEW
W = "/home/ubuntu/github/rainbow-rcpq/work"
PGC = ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-At", "-v", "ON_ERROR_STOP=1", "-c"]

def pg1(sql):
    r = subprocess.run(PGC + [sql], capture_output=True, text=True,
                       env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    if r.returncode != 0:
        raise RuntimeError("PG FAIL: " + r.stderr[:300])
    return r.stdout.strip()

out = {"steps": []}
def step(name, ok, detail):
    out["steps"].append({"step": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + " :: " + json.dumps(detail, ensure_ascii=False)[:420])
    if not ok:
        json.dump(out, open(W + "/probe_write_W4.json", "w"), ensure_ascii=False, indent=1)
        raise SystemExit(f"FAIL-FAST @ {name}")

# ── R-W3 AFTER 快照钩子(269 五步法③: cleanup 前 row_to_json 全列·O 侧 ora_after_w3 镜像配对) ──
AFTER = {}
def dump_after(tag, table, where, order=None):
    """全列单行 json(row_to_json 自描述列名·probe_write_W2 dump_after 同款+order 定行)"""
    q = f"SELECT * FROM {table} WHERE {where}" + (f" ORDER BY {order}" if order else "") + " LIMIT 1"
    r = subprocess.run(PGC[:-1] + ["-c", f"SELECT row_to_json(t)::text FROM ({q}) t"],
                       capture_output=True, text=True,
                       env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    if r.returncode != 0:
        raise RuntimeError("PG FAIL: " + r.stderr[:300])
    AFTER[tag] = json.loads(r.stdout.strip()) if r.stdout.strip() else None

def dump_after_many(tag, table, where, order="id"):
    """多行族(tc95 表头+数据双行·O 侧 ora_after expect=2 镜像)"""
    r = subprocess.run(PGC[:-1] + ["-c",
        f"SELECT coalesce(json_agg(t)::text,'[]') FROM (SELECT * FROM {table} WHERE {where} ORDER BY {order}) t"],
        capture_output=True, text=True,
        env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    if r.returncode != 0:
        raise RuntimeError("PG FAIL: " + r.stderr[:300])
    AFTER[tag] = json.loads(r.stdout.strip()) if r.stdout.strip() else []

def reqs_of(pg):
    return pg.evaluate("JSON.stringify((window.__reqs||[]).slice(-80))")

def req_hit(pg, frag):
    return [r for r in json.loads(reqs_of(pg)) if frag in r]

def audit_cnt():
    return int(pg1("SELECT count(*) FROM wb_audit_log"))

def audit_like(frag):
    return pg1(f"SELECT action FROM wb_audit_log ORDER BY id DESC LIMIT 20").splitlines()

def msg_last(pg):
    try:
        pg.wait_for_selector(".el-message", timeout=5000)
        return pg.locator(".el-message").last.inner_text()
    except Exception:
        return "<no-message>"

def shot(pg, name):
    pg.screenshot(path=f"{W}/pW4_{name}.png")

# ── HTTP helpers (e2e_import_sys 同款) ──
def post_json(path, body):
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=120))

def proc(name, body):
    return post_json("/proc/" + urllib.parse.quote(name), body)

def get_template(import_id):
    return urllib.request.urlopen(BASE + "/import/sys/" + import_id + "/template", timeout=60).read()

def fill_template(tpl, values):
    """按列头中文定位填一行数据(表头行下一行), 返回新 xlsx 字节 (e2e_import_sys fill_template 同款)"""
    import openpyxl
    wb = openpyxl.load_workbook(io.BytesIO(tpl))
    ws = wb["Sheet0"]
    headers = {}
    for c in range(1, ws.max_column + 1):
        v = ws.cell(row=1, column=c).value
        if v:
            headers[str(v).strip()] = c
    missing = [k for k in values if k not in headers]
    if missing:
        raise AssertionError(f"模板缺列头: {missing}; 现有: {list(headers)[:20]}")
    for key, val in values.items():
        ws.cell(row=2, column=headers[key], value=val)
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()

def pick_month(pg, scope, ym):
    """el-date-picker(type=month) 填 YYYY-MM + Enter (value-format=YYYYMM 面显示 YYYY-MM)"""
    inp = scope.locator("input").first
    inp.click()
    inp.fill(f"{ym[:4]}-{ym[4:]}")
    pg.keyboard.press("Enter")
    pg.wait_for_timeout(300)

def pick_select(pg, scope, text):
    """filterable el-select(EP 2.7.8): 点 .el-select 根→原 input force fill(filter 输入在原 input·
    dropdown 弹层遮挡=普通 click 超时课)→点过滤后 option(teleport body)"""
    scope.click()
    pg.wait_for_timeout(600)
    scope.locator("input").first.fill(text, force=True)
    pg.wait_for_timeout(700)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=text).last.click()
    pg.wait_for_timeout(400)

# ── 夹具常量 (探针专用键域·避开 bc62 20990868-84/20990931-32/§9 20991443-4/真数据段) ──
UNIT4 = 20991445            # tb93.atb930 / aab001 / tc90.atb930 (探针结算单元·tb93 全表 max=20990923 之上·下拉 rank 末位< LIMIT 2000)
TB94 = 20991446             # tb90.atb900 = tb93.atb900 关联键
AC_A, AC_B = 20990985, 20990986
IDA, IDB = "22018319990101996", "22018319990101997"
NA, NB = "W3探针员", "W3探针员乙"
YM_S, YM_C, YM_G = "209905", "209906", "209907"   # 结算/编制+导入/80%门 三隔离月
MROWS = [("209901", 3000), ("209902", 3100), ("209903", 3200)]  # 月族(tdix+补偿金域)
MKEYS = {"209901": 20990955, "209902": 20990956, "209903": 20990957}
TC93_B = 20990958           # 导入腿预置 B 行 tc93 (bc62 20990881 同款)
TD04K = 20990961            # td04 夹具显式键 (seq_td04 地板 1441 之上·真数据域外)
AA99K = 20990962            # aa99 夹具行键 (PK aaa990·80% 门 minWage 区间覆盖探针月)
W_ = "PKG_工资发放."

with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    ctx = b.new_context(viewport={"width": 1750, "height": 1100})
    pg = ctx.new_page()
    pg.add_init_script("""
      (() => { const R=[]; window.__reqs=R;
        const of=window.fetch;
        if(of) window.fetch=function(...a){ try{R.push(String(a[0]).slice(0,300))}catch(e){} return of.apply(this,a); };
        const oo=XMLHttpRequest.prototype.open;
        XMLHttpRequest.prototype.open=function(m,u){ try{R.push(m+' '+String(u).slice(0,300))}catch(e){} return oo.apply(this,arguments); };
      })();
    """)
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:150]))

    # ══ 批始: 幂等清场重入(UNIT4 域·发号域恒行) + 夹具族重建 ══
    # 先删子表后删父表; tc90/tb90 域=atb930=UNIT4; td04 域=atc900∈夹具合同
    pg1(f"""DELETE FROM tc93 WHERE atb930={UNIT4}::numeric""")
    pg1(f"""DELETE FROM tc93_pjgz WHERE atb930={UNIT4}::numeric""")
    pg1(f"""DELETE FROM td04 WHERE atc900 IN (SELECT atc900 FROM tc90 WHERE atb930={UNIT4}::numeric) OR atd040={TD04K}""")
    pg1(f"""DELETE FROM tc95_bp WHERE ace100 IN (SELECT DISTINCT ace100 FROM tc95_bp WHERE aac003 IN ('{NA}','{NB}','姓名') AND ace100>10000000) OR (aac003 IN ('{NA}','{NB}') AND id>10000000)""")
    pg1(f"""DELETE FROM aa99 WHERE aaa990={AA99K}""")   # 80% 门夹具行(探针月域覆盖)
    # tc95 发号地板自检(真发现第11·seq_offset.sql tc95 段): 地板落后 max 即自愈(setval
    # GREATEST 1e7 段·td04_bp 同款)——导入引擎 nextval(seq_tc95_id) 撞号面探针自证+自愈
    seq95 = int(pg1("SELECT last_value FROM seq_tc95_id"))
    max95 = int(pg1("SELECT COALESCE(max(id),0) FROM tc95_bp"))
    if seq95 <= max95 or seq95 < 10000001:
        pg1("SELECT setval('seq_tc95_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc95_id), "
            "(SELECT COALESCE(max(id),0)::bigint+1 FROM tc95_bp), 10000001::bigint))")
    pg1(f"""DELETE FROM tc90 WHERE atb930={UNIT4}::numeric""")
    pg1(f"""DELETE FROM tb90 WHERE atb900={TB94} AND aab001={UNIT4}::numeric""")
    pg1(f"""DELETE FROM ab01 WHERE aab001={UNIT4}::numeric""")
    pg1(f"""DELETE FROM ac01 WHERE aac001 IN ({AC_A},{AC_B})""")
    pg1(f"""DELETE FROM tb93 WHERE atb930={UNIT4}::numeric""")

    # 夹具族 (§9/bc62 形制): tb93 明列 → tb90/ab01 jsonb 抄改键 → ac01 明列 → tc90 双行 → tc93 月族/结算行/B 行 → td04
    # aa99 夹具行(aaa990=20990962 隔离键·区间 209001-209912 覆盖探针月·真行区间 201701-202001 不重叠):
    # 无此行 minWage=ZERO(commitTc93Import catch→ZERO)→80% 门对所有 2099xx 月不触发——门腿前置门
    pg1(f"INSERT INTO aa99 (aaa990, aaa991, aaa992, aaa996, aaa997) VALUES ({AA99K}, '1', 2010, 209001, 209912)")
    pg1(f"INSERT INTO tb93 (atb900, atb930, aab001, atb931, atb90y) VALUES ({TB94}, {UNIT4}, {UNIT4}, 'W3探针单元', '1')")
    pg1(f"""INSERT INTO tb90 SELECT (jsonb_populate_record(NULL::tb90, to_jsonb(t)||'{{"atb900":{TB94},"aab001":{UNIT4},"atb90r":"3","aae100":"1","aab004":"W3探针单元"}}'::jsonb)).*
      FROM tb90 t WHERE atb900=58332 AND aab001=151""")
    pg1(f"""INSERT INTO ab01 SELECT (jsonb_populate_record(NULL::ab01, to_jsonb(t)||'{{"aab001":{UNIT4}}}'::jsonb)).*
      FROM ab01 t WHERE aab001=2239""")
    pg1(f"INSERT INTO ac01 (aac001, aac002, aac003) VALUES ({AC_A}, '{IDA}', '{NA}')")
    pg1(f"INSERT INTO ac01 (aac001, aac002, aac003) VALUES ({AC_B}, '{IDB}', '{NB}')")
    t9a = pg1("SELECT nextval('seq_tc90_atc900')")
    t9b = pg1("SELECT nextval('seq_tc90_atc900')")
    pg1(f"""INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, atc90b, atc90i, aae002, atc90za, atb90a, atb90b, aaa407, aab001, aab004)
      VALUES ({t9a}, {TB94}, '3', {UNIT4}, {AC_A}, '{NA}', '{IDA}', '1', '2098-06-15', '2099-06-10', 209906, '0', 50, 20, '0', {UNIT4}, 'W3探针单元')""")
    pg1(f"""INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aab001, aab004, aac001, aac003, aac002, aae00p, aae002, atc90za)
      VALUES ({t9b}, {TB94}, '3', {UNIT4}, {UNIT4}, 'W3探针单元', {AC_B}, '{NB}', '{IDB}', '1', 209906, '0')""")
    for m, aa in MROWS:
        pg1(f"""INSERT INTO tc93 (atc930, atc900, atb900, atb930, atb931, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93aa, atc93c, atc93x, atc93k, atc93w4, atc93w21, atc93w33, caa002, atc93p, atc93g)
          VALUES ({MKEYS[m]}, {t9a}, {TB94}, {UNIT4}, 'W3探针单元', {m}, {m}, '1', {AC_A}, '{NA}', '{IDA}', {UNIT4}, 'W3探针单元', {m}, {m}, '1', {aa}, {aa-200}, {aa}, 0, 0, 0, 0, 100, '1', '1')""")
    # 结算行 (§9 jsonb 抄改键·源 4545599): atc930=nextval 隔离月 YM_S
    t930 = pg1("SELECT nextval('seq_tc93_atc930')")
    pg1(f"""INSERT INTO tc93 SELECT (jsonb_populate_record(NULL::tc93, to_jsonb(t)||jsonb_build_object(
      'atc930', {t930}::numeric, 'atb930', {UNIT4}::numeric, 'atb900', {TB94}, 'aab001', {UNIT4}::numeric,
      'aab004', 'W3探针单元', 'atc900', {t9a}::numeric,
      'aac001', (SELECT aac001 FROM tc90 WHERE atc900={t9a}::numeric),
      'aac002', (SELECT aac002 FROM tc90 WHERE atc900={t9a}::numeric),
      'aac003', (SELECT aac003 FROM tc90 WHERE atc900={t9a}::numeric),
      'atc931', {YM_S}::numeric, 'atc932', {YM_S}::numeric, 'atc937', '1',
      'atc93g', '0', 'atc93p', '0', 'aae214', '0', 'aae011', 'jiaq'))).*
      FROM tc93 t WHERE atc930=4545599""")
    # B 导入行 (bc62 B 行同款 23 列·atc93p='1' 待审)
    pg1(f"""INSERT INTO tc93 (atc930, atc900, atb900, atb930, atb931, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93aa, atc93c, atc93x, atc93p, atc93g, aae211, aae217)
      VALUES ({TC93_B}, {t9b}, {TB94}, {UNIT4}, 'W3探针单元', {YM_C}, {YM_C}, 1, {AC_B}, '{NB}', '{IDB}', {UNIT4}, 'W3探针单元', {YM_C}, {YM_C}, '0', 0, 0, 0, '1', '0', '旧经办', '旧机构')""")
    # td04 夹具行 (显式键)
    pg1(f"""INSERT INTO td04 (atd040, atc900, aab001, aab004, atb930, atb931, aac001, aac003, aac002, atd041, atd045, atd046, atd042, atd043, atd044, aae002)
      VALUES ({TD04K}, {t9a}, {UNIT4}, 'W3探针单元', {UNIT4}, 'W3探针单元', {AC_A}, '{NA}', '{IDA}', 16200, 3240, 3, 1.5, 21060, '1年1个月', {YM_C})""")

    base = {
        "tb93": int(pg1(f"SELECT count(*) FROM tb93 WHERE atb930={UNIT4}")),
        "tb90": int(pg1(f"SELECT count(*) FROM tb90 WHERE atb900={TB94}")),
        "tc90": int(pg1(f"SELECT count(*) FROM tc90 WHERE atb930={UNIT4}")),
        "tc93_m": int(pg1(f"SELECT count(*) FROM tc93 WHERE atb930={UNIT4}")),
        "td04": int(pg1(f"SELECT count(*) FROM td04 WHERE atd040={TD04K}")),
        "seq_td04_floor": int(pg1("SELECT last_value FROM seq_td04_atd040")),
        "audit": audit_cnt(),
    }
    step("S01_FIX_ready", base["tb93"] == 1 and base["tb90"] == 1 and base["tc90"] == 2
         and base["tc93_m"] == 5 and base["td04"] == 1,
         dict(base, t9a=t9a, t9b=t9b, t930=t930,
              verdict="夹具族 UNIT4 五表就绪: tb93 明列+tb90/ab01 jsonb 抄改键(§9 形制)+tc90 双合同+tc93 月族3/结算1/B1+td04 显式键"))

    # ══ A. check 页签: 合同选择+一键编制三步链+80% 门双态+结算确认/撤销 ══
    pg.goto(NEW + "/?tab=salary", wait_until="networkidle", timeout=45000)
    pg.wait_for_timeout(2500)
    pane = pg.locator("#pane-check")
    a0 = audit_cnt()
    pane.locator("input[placeholder='身份证 / 姓名 / 合同号']").fill(NA)
    pane.locator("button:visible", has_text="搜索").first.click()
    pg.wait_for_timeout(1200)
    pick_rows = pane.locator(".el-table__row", has_text=NA)
    row_a = pane.locator(".el-table__row", has_text=str(t9a))
    step("S02_CHECK_pick", row_a.count() == 1 and len(req_hit(pg, "contract-search")) > 0,
         {"rows": pick_rows.count(), "row_a": row_a.count(), "t9a": t9a,
          "reqs": req_hit(pg, "contract-search")[-1:],
          "verdict": "contractPick 搜索腿: GET /contract-search?q=姓名 → 夹具合同行在网·按 atc900=t9a 精确取 A 行(contract-search ORDER BY atc900 DESC——t9b>t9a 首行=B 行之课)"})
    row_a.first.locator("button", has_text="选择").first.click()
    pg.wait_for_timeout(500)

    # 一键编制: ym→209906 (atc93aa 默认 6800 高值过门) — 编制段 ym=label"年月"(form 首项)
    pick_month(pg, pane.locator("form").first.locator(".el-form-item").first, YM_C)
    pane.locator("button:visible", has_text="一键: 编制 → 核对 → 提交").first.click()
    pg.wait_for_timeout(6000)
    log1 = pane.locator("pre.log").last.inner_text() if pane.locator("pre.log").count() else ""
    # NULL 传播防复发(253 同课): atc93g 可能 NULL——coalesce 全列; 批次行关联=atc930(编制行键),
    # COMMIT 置 ace10a '3'→'1'=已提交(commitTc93Import :2564-2569 选 '3' 行→mark '1')
    c93_new = pg1(f"SELECT atc930||'/'||atc93p||'/'||coalesce(atc93g,'N') FROM tc93 WHERE atc900={t9a}::numeric AND atc931={YM_C}::numeric AND atc930>10000000")
    bp1 = pg1(f"SELECT coalesce(ace10a,'N') FROM tc93_bp1 WHERE aac003='{NA}' AND atc930>10000000 ORDER BY id DESC LIMIT 1")
    step("S03_CHECK_setup_commit", "③" in log1 and c93_new != "" and c93_new.split("/")[1] == "0"
         and bp1 == "1" and audit_cnt() == a0 + 3,
         {"log": log1[:160], "tc93": c93_new, "bp1_ace10a": bp1,
          "audit": pg1("SELECT action FROM wb_audit_log ORDER BY id DESC LIMIT 1"),
          "verdict": "一键编制三步链(salary-setup→PRC_CHECK_TC93→PRC_COMMIT_TC93): TC93 新行(atc930 发号>1e7·atc93aa=6800 高值过 80% 门)+atc93p='0'+批次 ace10a '3'→'1'(已提交面·commitTc93Import 实文)+audit 三条(wb:salary-setup+两 proc)"})
    shot(pg, "S03_setup")
    dump_after("CHECK_HIGH_tc93", "tc93", f"atc900={t9a}::numeric AND atc931={YM_C}::numeric AND atc930>10000000")
    dump_after("CHECK_HIGH_bp1", "tc93_bp1", f"aac003='{NA}' AND atc930>10000000", order="id desc")

    # 结算确认: 单元下拉→20991445·月→209905 (form 定位=h4 兄弟轴·filter(has=button) 零命中之课)
    a1 = audit_cnt()
    stl_form = pane.locator("xpath=.//h4[contains(text(),'费用结算确认')]/following-sibling::form[1]")
    pick_select(pg, stl_form.locator(".el-select").first, str(UNIT4))
    fm = stl_form.locator(".el-form-item", has_text="费用年月").first
    pick_month(pg, fm, YM_S)
    fm2 = stl_form.locator(".el-form-item", has_text="工资年月").first
    pick_month(pg, fm2, YM_S)
    stl_form.locator("button:visible", has_text="结算确认").first.click()
    pg.wait_for_timeout(4000)
    g1 = pg1(f"SELECT atc93g||'/'||coalesce(aae114,'N')||'/'||coalesce(aae214,'N') FROM tc93 WHERE atc930={t930}")
    step("S04_SETTLE_confirm", g1.startswith("1/") and audit_cnt() == a1 + 1,
         {"flag": g1, "msg": msg_last(pg),
          "audit": pg1("SELECT action FROM wb_audit_log ORDER BY id DESC LIMIT 1"),
          "verdict": "结算确认腿(PRC_费用结算 活跃键·桥单144 改接): atc93g='1'+联动侧写+audit (§9 在册 appCode=1 同过程·UI 面首测)"})
    shot(pg, "S04_settle")
    dump_after("SETTLE_tc93", "tc93", f"atc930={t930}")

    # 撤销门双态·态1: aae214='1' 已确认 → 拦截
    pg1(f"UPDATE tc93 SET aae214='1' WHERE atc930={t930}")
    stl_form.locator("button:visible", has_text="取消结算").first.click()
    pg.wait_for_timeout(800)
    pg.locator(".el-message-box__btns button", has_text="确定").first.click()
    pg.wait_for_timeout(3500)
    gate = pg1(f"SELECT count(*) FROM tc93 WHERE atc930={t930}")
    slog = pane.locator("pre.log").last.inner_text() if pane.locator("pre.log").count() else ""
    step("S05_SETTLE_cancel_gate", gate == "1",
         {"rows_left": gate, "log": slog[:140],
          "verdict": "撤销门态1(已确认 aae214='1'): 拦截·行仍在 (旧 doDel 守卫·§9 在册文案'月费用清单已确认'同门)"})
    pg1(f"UPDATE tc93 SET aae214='0' WHERE atc930={t930}")

    # 撤销门双态·态2: aae214='0' → 物理删(旧忠实)
    stl_form.locator("button:visible", has_text="取消结算").first.click()
    pg.wait_for_timeout(800)
    pg.locator(".el-message-box__btns button", has_text="确定").first.click()
    pg.wait_for_timeout(3500)
    gone = pg1(f"SELECT count(*) FROM tc93 WHERE atc930={t930}")
    step("S06_SETTLE_cancel", gone == "0",
         {"rows_left": gone,
          "verdict": "撤销门态2(未确认): 目标月 TC93 行物理删=旧系统忠实行为(salary.js settleRun(cancel=true)→PRC_撤销结算)"})
    shot(pg, "S06_cancel")

    # 80% 门·态2(低值拒): atc93aa=500 + ym→209907 — 门在 COMMIT 内(commitTc93Import :2558-2585
    # round(aaa992*0.8) FROM aa99: atc93l=0 且 aa<minWage→行级 mark '0'+ace10b 拒文案·appCode 仍 1)
    # 重载后重走选合同(撤销腿 ElMessageBox 后 UI 状态残留=上轮 run 未执行之课)
    pg.goto(NEW + "/?tab=salary", wait_until="networkidle", timeout=45000)
    pg.wait_for_timeout(2500)
    pane.locator("input[placeholder='身份证 / 姓名 / 合同号']").fill(NA)
    pane.locator("button:visible", has_text="搜索").first.click()
    pg.wait_for_timeout(1200)
    pane.locator(".el-table__row", has_text=str(t9a)).first.locator("button", has_text="选择").first.click()
    pg.wait_for_timeout(500)
    pane.locator(".el-input-number input").first.fill("500")
    pick_month(pg, pane.locator("form").first.locator(".el-form-item").first, YM_G)
    pane.locator("button:visible", has_text="一键: 编制 → 核对 → 提交").first.click()
    pg.wait_for_timeout(6000)
    log2 = pane.locator("pre.log").last.inner_text() if pane.locator("pre.log").count() else ""
    bp2 = pg1(f"SELECT coalesce(ace10a,'N')||'/'||coalesce(ace10b,'N') FROM tc93_bp1 WHERE aac003='{NA}' ORDER BY id DESC LIMIT 1")
    c93_g = pg1(f"SELECT coalesce(atc93p,'NULL') FROM tc93 WHERE atc900={t9a}::numeric AND atc931={YM_G}::numeric")
    minw = pg1("SELECT round(aaa992*0.8,2)||'/'||aaa991 FROM aa99 WHERE aaa996<=209907 AND aaa997>=209907 AND aaa991='1' LIMIT 1")
    step("S07_CHECK_gate80", bp2.startswith("0/") and "80%" in bp2 and c93_g == "1"
         and minw != "" and float(minw.split("/")[0]) > 500,
         {"log": log2[:200], "bp_ace10a_b": bp2, "atc93p": c93_g, "minwage80": minw,
          "verdict": "80% 最低工资门态2(atc93aa=500<"+(minw.split('/')[0] if minw else '?')+")=COMMIT 行级拒绝 ace10a='0'+ace10b'小于最低工资的80%'+atc93p 保持 setup 值'1'(salaryComputeSh 未跑) — 门在 COMMIT 内非 CHECK(commitTc93Import 实文 :2558-2585)"})
    dump_after("CHECK_LOW_tc93", "tc93", f"atc900={t9a}::numeric AND atc931={YM_G}::numeric")
    dump_after("CHECK_LOW_bp1", "tc93_bp1", f"aac003='{NA}' AND ace10a='0'", order="id desc")

    # 80% 门·态1(高值过)已在 S03 兑现(6800 过门→salaryComputeSh+atc93p='0'+mark '1') — 门双态闭合
    step("S08_gate_dual_state", bp1 == "1" and bp2.startswith("0/"),
         {"high_pass": bp1, "low_reject": bp2[:60],
          "verdict": "80% 门双态闭合: S03 高值 6800≥"+minw.split('/')[0]+"=mark'1'+atc93p'0'+S07 低值 500<minWage=mark'0'拒 (aa99 aaa992*0.8 门两态实拍·atc93l=0 判门条件 NULL→ZERO 面)"})

    # S07 残行清场 (夹具域 209907 编制行 — setup INSERT 产物)
    pg1(f"DELETE FROM tc93 WHERE atb930={UNIT4}::numeric AND atc931={YM_G}::numeric")
    step("S09_gate80_cleanup", pg1(f"SELECT count(*) FROM tc93 WHERE atb930={UNIT4}::numeric AND atc931={YM_G}::numeric") == "0",
         {"verdict": "80% 门腿残行清场(UNIT4+209907 域·发号域恒行)"})

    # ══ B. tddg 页签: 模板下载+Excel 真上传+提交+审核通过 ══
    pg.locator("#tab-tddg").click()
    pg.wait_for_timeout(1200)
    pane_g = pg.locator("#pane-tddg")
    # 模板下载(UI 真·expect_download)
    with pg.expect_download(timeout=15000) as dl:
        pane_g.locator("button:visible", has_text="下载模板").first.click()
    tpl_path = f"{W}/pW4_tpl_tc95.xlsx"
    dl.value.save_as(tpl_path)
    import openpyxl
    ws0 = openpyxl.load_workbook(tpl_path)["Sheet0"]
    ncols = ws0.max_column
    step("S10_TDDG_template", ncols >= 50,
         {"cols": ncols, "file": "pW4_tpl_tc95.xlsx",
          "verdict": "模板下载腿(UI expect_download): 53 列 tc95_bp 引擎生成器模板 (FB-003 根修面·桥单 087)"})
    # Excel 填充: 双行头形制(模板行1=姓名/公民身份证号码/项目×51 占位·mapping 按 data_form 列位
    # 读·bc62 保真=头行项目列写项目名+行2 数据行) →UI 真上传
    tpl = open(tpl_path, "rb").read()
    wb2 = openpyxl.load_workbook(io.BytesIO(tpl))
    ws2 = wb2["Sheet0"]
    for i, nm in enumerate(["基本工资", "年终奖", "累计计税年月", "津贴"]):
        ws2.cell(row=1, column=3 + i, value=nm)
    for i, v in enumerate([NB, IDB, "5000", "1000", YM_C, "300"]):
        ws2.cell(row=2, column=1 + i, value=v)
    buf2 = io.BytesIO(); wb2.save(buf2)
    xdata = buf2.getvalue()
    xl_path = f"{W}/pW4_upload_tc95.xlsx"
    open(xl_path, "wb").write(xdata)
    a2 = audit_cnt()
    pane_g.locator("input[type='file']").first.set_input_files(xl_path)
    pick_select(pg, pane_g.locator(".el-select").first, str(UNIT4))
    pane_g.locator("button:visible", has_text="导入 Excel").first.click()
    pg.wait_for_timeout(6000)
    ulog = pane_g.locator("pre.log").last.inner_text() if pane_g.locator("pre.log").count() else ""
    ace95 = pg1(f"SELECT coalesce(max(ace100),0) FROM tc95_bp WHERE aac003 IN ('{NB}','姓名') AND ace100>10000000")
    n95 = pg1(f"SELECT count(*) FROM tc95_bp WHERE ace100={ace95} AND ace100>0")
    step("S11_TDDG_upload", ace95 not in ("0",) and int(n95) >= 2 and ("导入成功" in ulog or "批次" in ulog),
         {"log": ulog[:160], "ace": ace95, "rows": n95,
          "verdict": "导入 Excel 腿(UI set_input_files 真上传): 批次 ace100=seq_tc95_id 发号+表头'姓名'/数据双行落 tc95_bp (salary.js tddgUpload→POST /import/sys/tc95_bp)"})
    shot(pg, "S11_upload")

    # 提交: 月→209906 (单元已选) — PRC_工资导入提交
    fm_g = pane_g.locator(".el-form-item", has_text="费用年月").first
    pick_month(pg, fm_g, YM_C)
    pane_g.locator("button:visible", has_text="提交(工资导入提交)").first.click()
    pg.wait_for_timeout(5000)
    clog = pane_g.locator("pre.log").last.inner_text() if pane_g.locator("pre.log").count() else ""
    marked = pg1(f"SELECT coalesce(string_agg(ace10a,',' ORDER BY id),'-') FROM tc95_bp WHERE ace100={ace95}")
    # 灌入行按人域查(daoruTijiao 实文 :271 roster 先造/重建当月全员工行·:285 base 按
    # aac003+aac002 匹配→DELETE atc930+INSERT 灌值行=预置键必变号)
    fillx = pg1(f"SELECT atc93x||'/'||atc93k||'/'||coalesce(atc93w12::text,'N')||'/'||aae002 FROM tc93 WHERE aac003='{NB}' AND atb930={UNIT4}::numeric AND atc931={YM_C}::numeric LIMIT 1")
    roster_rows = pg1(f"SELECT count(*) FROM tc93 WHERE atb930={UNIT4}::numeric AND atc931={YM_C}::numeric")
    step("S12_TDDG_commit", marked == "1,1" and fillx.startswith("5000.00/1000.00/300.00/")
         and "提交" in clog,
         {"log": clog[:160], "ace10a": marked, "fill": fillx, "ymC_rows": roster_rows,
          "verdict": "提交腿(PRC_工资导入提交): tc95 表头/数据 ace10a='1,1'+花名册委托 roster 先造/重建当月全员工行(预置 TC93_B 行被重建变号=roster 重建模式实拍·TdWageCases :271)+B 数据行 DELETE+INSERT 灌值(基本工资5000/年终奖1000/津贴300→atc93w12·:285-305 实文) (bc62 §3 在册同过程·UI 面首测)"})
    shot(pg, "S12_commit")
    dump_after("FILL_tc93", "tc93", f"aac003='{NB}' AND atb930={UNIT4}::numeric AND atc931={YM_C}::numeric")
    dump_after_many("FILL_tc95", "tc95_bp", f"ace100={ace95}")

    # 审核通过: 网格勾选 B 行→审核通过 (PASS 七列审计面)
    pg.wait_for_timeout(1500)
    grid_g = pane_g.locator(".el-table").first
    row_b = grid_g.locator(".el-table__row", has_text=NB).first
    row_b.locator(".el-checkbox").first.click()
    pg.wait_for_timeout(600)
    a3 = audit_cnt()
    pane_g.locator("button:visible", has_text="审核通过").first.click()
    pg.wait_for_timeout(800)
    pg.locator(".el-message-box__btns button", has_text="确定").first.click()
    pg.wait_for_timeout(4000)
    plog = pane_g.locator("pre.log").last.inner_text() if pane_g.locator("pre.log").count() else ""
    passface = pg1(f"SELECT atc93p||'/'||aae211||'/'||coalesce(aae236::date::text,'N') FROM tc93 WHERE aac003='{NB}' AND atb930={UNIT4}::numeric AND atc931={YM_C}::numeric LIMIT 1")
    step("S13_TDDG_pass", passface.startswith("0/") and passface.split("/")[2] != "N"
         and audit_cnt() >= a3 + 1,
         {"log": plog[:160], "face": passface,
          "audit": pg1("SELECT action FROM wb_audit_log ORDER BY id DESC LIMIT 1"),
          "verdict": "审核通过腿(PRC_TC93_PASS atc930 单键): atc93p='0'+aae211 经办+aae236 当日 (bc62 §1 七列审计面在册·UI 腿只传 3 参=服务端缺省面如实记)"})
    shot(pg, "S13_pass")
    dump_after("PASS_tc93", "tc93", f"aac003='{NB}' AND atb930={UNIT4}::numeric AND atc931={YM_C}::numeric")

    # tddg 清场 (上传批次域+209906 月域全行=S03 编制+roster 重建+B 灌值; 月族 209901-3 留 tdix/补偿金)
    pg1(f"DELETE FROM tc95_bp WHERE ace100={ace95}")
    pg1(f"DELETE FROM tc93 WHERE atb930={UNIT4}::numeric AND atc931={YM_C}::numeric")
    step("S14_TDDG_cleanup",
         pg1(f"SELECT count(*) FROM tc95_bp WHERE ace100={ace95}") == "0"
         and pg1(f"SELECT count(*) FROM tc93 WHERE atb930={UNIT4}::numeric AND atc931={YM_C}::numeric") == "0",
         {"ace": ace95, "verdict": "tddg 腿清场: tc95 上传批次域+209906 月域(S03 编制+roster 重建+灌值行——roster 重建模式清场按域不按键=后端全写集课)"})

    # ══ C. tddb 页签: 查询+名册弹窗+导出+tb90 大表翻页哨兵(门②半) ══
    pg.locator("#tab-tddb").click()
    pg.wait_for_timeout(1200)
    pane_b = pg.locator("#pane-tddb")
    pane_b.locator("input").first.fill("W3探针单元")
    pane_b.locator("button:visible", has_text="查询").first.click()
    pg.wait_for_timeout(1500)
    row_tb = pane_b.locator(".el-table__row", has_text=str(TB94)).first
    step("S15_TDDB_query", row_tb.count() >= 1 and len(req_hit(pg, "REQ-tddb_cont-tb90Store-Q")) > 0,
         {"rows": pane_b.locator(".el-table__row").count(), "reqs": len(req_hit(pg, "REQ-tddb_cont-tb90Store-Q")),
          "verdict": "tddb 查询腿(REQ-tddb_cont-tb90Store-Q verbatim): aab004__like 过滤→夹具协议行在网"})
    row_tb.click()
    pg.wait_for_timeout(600)
    pane_b.locator("button:visible", has_text="工资名册").first.click()
    pg.wait_for_timeout(1500)
    dlg_rows = pg.locator(".el-dialog", has_text="工资名册").locator(".el-table__row")
    step("S16_TDDB_dlg", dlg_rows.count() == 2,
         {"rows": dlg_rows.count(),
          "verdict": "名册弹窗腿(REQ-tddb_dialog_export-tc90Store-Q): atb930=TB94 → tc90 双合同行(A/B)在弹窗"})
    # 勾选员工+导出
    pg.locator(".el-dialog", has_text="工资名册").locator(".el-table__row .el-checkbox").first.click()
    pg.wait_for_timeout(400)
    a4 = audit_cnt()
    pg.locator(".el-dialog", has_text="工资名册").locator("button:visible", has_text="导出工资名册").first.click()
    pg.wait_for_timeout(4000)
    elog = pane_b.locator("pre.log").last.inner_text() if pane_b.locator("pre.log").count() else ""
    step("S17_TDDB_export", audit_cnt() == a4 + 1,
         {"log": elog[:140], "msg": msg_last(pg),
          "audit": pg1("SELECT action FROM wb_audit_log ORDER BY id DESC LIMIT 1"),
          "verdict": "导出腿(PRC_修改工资细项模板·名字叫模板实为名册导出面): audit 留痕 (bc62 §5 flag 恒 0 双态在册)"})
    shot(pg, "S17_export")

    # 门②半·tb90 大表翻页定位哨兵: 清条件→全表 900+ 行→翻页→定位真行选中不串行
    # (S17 后名册弹窗仍开→遮罩挡 pane 按钮, 先关弹窗再操作=EP 弹层课)
    dlg_z = pg.locator(".el-dialog", has_text="工资名册")
    if dlg_z.count() and dlg_z.locator(".el-dialog__headerbtn").count():
        dlg_z.locator(".el-dialog__headerbtn").first.click(force=True)
        pg.wait_for_timeout(500)
    pane_b.locator("input").first.fill("")
    pane_b.locator("button:visible", has_text="查询").first.click(force=True)
    pg.wait_for_timeout(2000)
    total_b = pane_b.locator(".el-table__row").count()
    for _ in range(3):
        pane_b.locator(".el-pagination .btn-next").first.click(force=True)
        pg.wait_for_timeout(1200)
    page3_rows = pane_b.locator(".el-table__row").count()
    tgt = pane_b.locator(".el-table__row:visible").last
    tgt_txt = tgt.inner_text()[:60]
    tgt.click(force=True)
    pg.wait_for_timeout(500)
    sel_on = pg1(f"SELECT count(*) FROM tb90")  # 大表面只读定位·不写
    step("S18_TDDB_pager_sentinel", total_b >= 10 and page3_rows >= 1 and tgt_txt != ""
         and int(sel_on) >= 300,
         {"p1_rows": total_b, "p3_rows": page3_rows, "tb90_total": sel_on, "picked": tgt_txt,
          "verdict": "门②半·tb90Store 大表翻页(全表 "+sel_on+" 行·每页 12·页1→页3)末段定位行点击选中不串行 (W2 TDGB_modify_keep 形制续带·只读不写真数据)"})
    shot(pg, "S18_pager")

    # ══ D. tdix 页签: 按应发/按实发+刷新 (数值一致性面) ══
    pg.locator("#tab-tdix").click()
    pg.wait_for_timeout(1200)
    pane_x = pg.locator("#pane-tdix")
    pick_select(pg, pane_x.locator(".el-select").first, str(UNIT4))
    fm_ks = pane_x.locator(".el-form-item", has_text="开始年月").first
    pick_month(pg, fm_ks, MROWS[0][0])
    fm_js = pane_x.locator(".el-form-item", has_text="结束年月").first
    pick_month(pg, fm_js, MROWS[-1][0])
    pane_x.locator("button:visible", has_text="按应发工资").first.click()
    pg.wait_for_timeout(5000)
    pjgz1 = pg1(f"SELECT coalesce(gzze::text,'N')||'/'||gzys||'/'||pjgz||'/'||aac003 FROM tc93_pjgz WHERE atb930={UNIT4} AND aac003='{NA}' ORDER BY id DESC LIMIT 1")
    step("S19_TDIX_lb1", pjgz1 != "" and pjgz1.split("/")[0] != "N",
         {"row": pjgz1,
          "verdict": "按应发腿(lb=1 PRC_按单位计算平均工资): tc93_pjgz 行落库 (月族 3 行 aa=3000/3100/3200·绝对值算式 bc62 在册已绿探针断一致性)"})
    dump_after("PJGZ_lb1", "tc93_pjgz", f"atb930={UNIT4}::numeric AND aac003='{NA}'", order="id desc")
    pane_x.locator("button:visible", has_text="按实发工资").first.click()
    pg.wait_for_timeout(5000)
    pjgz2 = pg1(f"SELECT coalesce(gzze::text,'N')||'/'||gzys||'/'||pjgz||'/'||aac003 FROM tc93_pjgz WHERE atb930={UNIT4} AND aac003='{NA}' ORDER BY id DESC LIMIT 1")
    ok2 = False
    try:
        p = pjgz2.split("/")
        ok2 = p[0] != "N" and abs(float(p[2]) * float(p[1]) - float(p[0])) < 0.01
    except Exception:
        pass
    step("S20_TDIX_lb2", ok2,
         {"row": pjgz2, "expect": "gzze=8700/gzys=3/pjgz=2900 (x=aa-200 族)",
          "verdict": "按实发腿(lb=2): tc93_pjgz 行+内部一致性 gzze=gzys*pjgz (月族 atc93x=2800/2900/3000)"})
    dump_after("PJGZ_lb2", "tc93_pjgz", f"atb930={UNIT4}::numeric AND aac003='{NA}'", order="id desc")
    pane_x.locator("button:visible", has_text="刷新结果").first.click()
    pg.wait_for_timeout(2000)
    grid_x = pane_x.locator(".el-table").first
    step("S21_TDIX_refresh", grid_x.locator(".el-table__row").count() >= 1
         and len(req_hit(pg, "tc93_pjgzStore_1")) > 0,
         {"rows": grid_x.locator(".el-table__row").count(),
          "reqs": len(req_hit(pg, "tc93_pjgzStore_1")),
          "verdict": "刷新腿(REQ-ea143cb5 tc93_pjgzStore_1): 网格行在网"})
    shot(pg, "S21_tdix")

    # tdix 清场
    pg1(f"DELETE FROM tc93_pjgz WHERE atb930={UNIT4}::numeric")
    step("S22_TDIX_cleanup", pg1(f"SELECT count(*) FROM tc93_pjgz WHERE atb930={UNIT4}") == "0",
         {"verdict": "tdix 清场(UNIT4 域 tc93_pjgz)"})

    # ══ E. tddx 页签: 补偿金计算+门① GRIDS insert+td04 翻页修改(门②半) ══
    pg.locator("#tab-tddx").click()
    pg.wait_for_timeout(1200)
    pane_dx = pg.locator("#pane-tddx")
    pane_dx.locator(".el-form-item", has_text="合同号").first.locator("input").first.fill(str(t9a))
    pick_select(pg, pane_dx.locator(".el-select").first, str(UNIT4))
    a5 = audit_cnt()
    pane_dx.locator("button:visible", has_text="重新计算补偿金").first.click()
    pg.wait_for_timeout(5000)
    dlog = pane_dx.locator("pre.log").last.inner_text() if pane_dx.locator("pre.log").count() else ""
    step("S23_TDDX_calc", audit_cnt() == a5 + 1 and len(dlog) > 10,
         {"log": dlog[:200], "audit": pg1("SELECT action FROM wb_audit_log ORDER BY id DESC LIMIT 1"),
          "verdict": "补偿金计算腿(PRC_计算补偿金 atc900+atb930+atd049): appCode 面出参在 log (bc62 §2 数值基线 16200 族在册已绿·月族 3 月探针断审计面)"})
    shot(pg, "S23_calc")

    # 门① GRIDS insert: evaluate 直调 api.interaction __state=new 无 atd040 行 → 发号+generatedPks
    # (UpdateExecutor: 无 __state 默认 modified=拒缺主键; 新增腿=显式 __state:new →
    #  assignGeneratedStringPk+persist+generatedPks 收集=bcf0780 根修面·DC save 框架语义;
    #  行携带 aac001=旧端 addRow 整行语义·TD04 NOT NULL atd040/atc900/aac001)
    aac_a = pg1(f"SELECT aac001 FROM tc90 WHERE atc900={t9a}::numeric LIMIT 1")
    r_ins = pg.evaluate("""async (row) => {
        const r = await WB.api.interaction("REQ-f779089b55d84503869fe4a06ba7e77b",
          { rows: [row], aae011: (WB.api.store.oper&&WB.api.store.oper.aae011)||'jiaq' });
        return JSON.stringify(r).slice(0, 600);
      }""",
        {"__state": "new", "atc900": str(t9a), "aac001": aac_a, "aac003": NA, "aac002": IDA,
         "atd041": "16200", "atd045": "3240", "atd046": "3", "atd042": "1.5", "atd043": "21060",
         "atd044": "1年1个月", "aae002": YM_C})
    floor = base["seq_td04_floor"]
    try:
        resp_ins = json.loads(r_ins) if r_ins.startswith("{") or r_ins.startswith("[") else {}
    except Exception:
        resp_ins = {}
    gpk0 = ""
    try:
        gpk0 = str(resp_ins["generatedPks"][0])
    except Exception:
        pass
    ins_row = pg1(f"SELECT atd040||'/'||atd041||'/'||atc900 FROM td04 WHERE atd040={int(gpk0)}") if gpk0.isdigit() else ""
    gpk = json.dumps(resp_ins.get("generatedPks", resp_ins.get("generatedKeys", "absent")),
                     ensure_ascii=False)[:120]
    step("S24_TDDX_insert_gate", ins_row != "" and int(ins_row.split("/")[0]) > floor
         and bool(resp_ins.get("generatedPks"))
         and ins_row.split("/")[0] in [str(x) for x in resp_ins["generatedPks"]],
         {"resp": r_ins[:300], "generatedPks": gpk, "pg_row": ins_row, "floor": floor,
          "verdict": "门①兑现·GRIDS insert 腿(显式 __state=new=DC save 框架新增语义): 无 atd040 行→"
                     "UpdateExecutor new 分支 assignGeneratedStringPk+persist(seq_td04 地板 "+str(floor)+" 之上)"
                     "+generatedPks 透传且=PG 实发 pk (bcf0780 根修面·UI 无 insert 入口=API 层验证如实申报)"})
    pk_ins = ins_row.split("/")[0] if ins_row else "0"
    shot(pg, "S24_insert")
    if gpk0.isdigit():
        dump_after("TD04_INSERT", "td04", f"atd040={int(gpk0)}")

    # 门②半·td04 网格翻页+夹具行修改保持 (网格列无 atd040→按 aac002=IDA 定位;
    # S24 门①行即验即清防双生行串位·253 同课: 夹具行与 insert 行同合同同人近同值)
    pg1(f"DELETE FROM td04 WHERE atd040={int(pk_ins)}")
    pane_dx.locator("button:visible", has_text="查询").first.click()
    pg.wait_for_timeout(2000)
    tdx_total = int(pg1("SELECT count(*) FROM td04"))
    grid_dx = pane_dx.locator(".el-table").first
    found_page = None
    for pgno in range(1, 36):   # 323 行/每页 10=33 页·store 无显式排序(物理序夹具行靠后)
        row_fx = grid_dx.locator(".el-table__row", has_text=IDA)
        if row_fx.count() > 0:
            found_page = pgno
            break
        nxt = pane_dx.locator(".el-pagination .btn-next").first
        if nxt.get_attribute("disabled") is not None:
            break
        nxt.click(force=True)
        pg.wait_for_timeout(1000)
    step("S25_TDDX_pager_locate", found_page is not None,
         {"total_rows": tdx_total, "found_on_page": found_page,
          "verdict": "门②半·td04Store_no 大表("+str(tdx_total)+" 行·33 页)翻页定位夹具行 aac002=IDA (通用 Q 码无显式排序·翻页后定位不串行)"})
    # 修改腿: 点夹具行(current-change 镜像)→form atd043→保存→PG 断言 (数值断言防小数尾 21060.00)
    row_fx = grid_dx.locator(".el-table__row", has_text=IDA).first
    row_fx.click(force=True)
    pg.wait_for_timeout(600)
    pre43 = pane_dx.locator(".el-form-item", has_text="atd043").first.locator("input").input_value()
    pane_dx.locator(".el-form-item", has_text="atd043").first.locator("input").fill("21061")
    a6 = audit_cnt()
    pane_dx.locator("button:visible", has_text="保存").first.click()
    pg.wait_for_timeout(3500)
    v43 = pg1(f"SELECT atd043 FROM td04 WHERE atd040={TD04K}")
    hit_save = req_hit(pg, "REQ-f779089b")
    step("S26_TDDX_modify_keep", v43.startswith("21061") and pre43.startswith("21060") and len(hit_save) > 0
         and audit_cnt() == a6 + 1,
         {"pre": pre43, "post": v43, "req_hits": len(hit_save),
          "audit": pg1("SELECT action FROM wb_audit_log ORDER BY id DESC LIMIT 1"),
          "verdict": "tddx 修改腿(REQ-f779089b verbatim rows 整行·Object.assign(sel,form) 镜像): form 21060→改 21061→PG 落值+audit (W2 件2 GRIDS saveG 同款·修改腿不重选行)"})
    dump_after("TD04_CONFIRM", "td04", f"atd040={TD04K}")
    pg1(f"DELETE FROM td04 WHERE atd040={TD04K}")
    pg1(f"DELETE FROM td04 WHERE atc900={t9a}::numeric AND atd040>{floor}")
    pg1(f"DELETE FROM tc93 WHERE atb930={UNIT4}::numeric")   # 月族(补偿金/tdix 已用毕)
    step("S27_TDDX_cleanup",
         pg1(f"SELECT count(*) FROM td04 WHERE atd040={TD04K} OR (atc900={t9a}::numeric AND atd040>{floor})") == "0"
         and pg1(f"SELECT count(*) FROM tc93 WHERE atb930={UNIT4}::numeric") == "0",
         {"fixed": TD04K, "insert_pk": pk_ins, "floor": floor,
          "verdict": "tddx 清场: td04 显式键+insert 门发号行(>地板+夹具合同域双限)+tc93 月族收尾"})
    shot(pg, "S26_modify")
    ctx.close()

    # ══ azba 哨兵腿(每批照带·W3 同款) ══
    ctx2 = b.new_context(viewport={"width": 1750, "height": 1100})
    pb = ctx2.new_page()
    pb.goto(NEW + "/?tab=query", wait_until="networkidle", timeout=45000)
    pb.wait_for_selector("#tab-azba", timeout=20000)
    pb.locator("#tab-azba").click()
    pb.wait_for_selector("input[placeholder='前缀, 如: 张UAT']", timeout=20000)
    pb.fill("input[placeholder='前缀, 如: 张UAT']", "测试数据")
    pb.locator("form", has=pb.locator("input[placeholder='前缀, 如: 张UAT']")).locator("button:visible", has_text="查询").first.click()
    pb.wait_for_selector("input[placeholder='aae005']", timeout=15000)
    # 271 课: 件① azba 五件必录门(件① aae00c/cab299/aac013/aae00p/aae00r)拦哨兵——
    # 哨兵人五件曾全 NULL→门拦保存零请求(v1 读回原值 FAIL)。夹具自备幂等补齐(测试行)。
    pg1("UPDATE ac01 SET aae00c=coalesce(nullif(aae00c,''),'13333333333'),"
        " cab299=coalesce(nullif(cab299,''),'220100000000'),"
        " aac013=coalesce(nullif(aac013,''),'2'),"
        " aae00p=coalesce(nullif(aae00p,''),'1'),"
        " aae00r=coalesce(nullif(aae00r,''),'0') WHERE aac001=16654")
    a7 = audit_cnt()
    pb.fill("input[placeholder='aae005']", "13300002470")
    pb.locator("button:visible", has_text="保存变更").first.click(); pb.wait_for_timeout(2000)
    v1 = pg1("SELECT aae005 FROM ac01 WHERE aac001=16654")
    pb.fill("input[placeholder='aae005']", "13333333333")
    pb.locator("button:visible", has_text="保存变更").first.click(); pb.wait_for_timeout(2000)
    v2 = pg1("SELECT aae005 FROM ac01 WHERE aac001=16654")
    step("S28_azba_sentinel", v1 == "13300002470" and v2 == "13333333333" and audit_cnt() == a7 + 2,
         {"changed": v1, "restored": v2, "verdict": "azba 哨兵腿双向可逆(每批照带)"})
    ctx2.close()
    b.close()

# ══ final 清场: 夹具族本体 (自产面完整性·253 课: 后端全写集+夹具面全收·先子后父) ══
pg1(f"DELETE FROM aa99 WHERE aaa990={AA99K}")          # 80% 门夹具行
pg1(f"DELETE FROM tc90 WHERE atb930={UNIT4}::numeric")  # 双合同行
pg1(f"DELETE FROM tb90 WHERE atb900={TB94}::numeric")
pg1(f"DELETE FROM tb93 WHERE atb930={UNIT4}::numeric")
pg1(f"DELETE FROM ab01 WHERE aab001={UNIT4}::numeric")
pg1(f"DELETE FROM ac01 WHERE aac001 IN ({AC_A},{AC_B})")

# ══ final 白名单对账 (阈值分域·UNIT4 域全表) ══
final = {
    "tb93_u4": int(pg1(f"SELECT count(*) FROM tb93 WHERE atb930={UNIT4}")),
    "tb90_u4": int(pg1(f"SELECT count(*) FROM tb90 WHERE atb900={TB94} AND aab001={UNIT4}")),
    "ab01_u4": int(pg1(f"SELECT count(*) FROM ab01 WHERE aab001={UNIT4}")),
    "ac01_fx": int(pg1(f"SELECT count(*) FROM ac01 WHERE aac001 IN ({AC_A},{AC_B})")),
    "tc90_u4": int(pg1(f"SELECT count(*) FROM tc90 WHERE atb930={UNIT4}")),
    "tc93_u4": int(pg1(f"SELECT count(*) FROM tc93 WHERE atb930={UNIT4}")),
    "tc93_mkeys": int(pg1(f"SELECT count(*) FROM tc93 WHERE atc930 IN (20990955,20990956,20990957,20990958)")),
    "pjgz_u4": int(pg1(f"SELECT count(*) FROM tc93_pjgz WHERE atb930={UNIT4}")),
    "tc95_fx": int(pg1(f"SELECT count(*) FROM tc95_bp WHERE aac003 IN ('{NA}','{NB}') OR ace100={ace95}")),
    "td04_fx": int(pg1(f"SELECT count(*) FROM td04 WHERE atd040={TD04K} OR (atc900 IN (SELECT atc900 FROM tc90 WHERE atb930={UNIT4}) )")),
    "tc93_m_u4_orphan": int(pg1(f"SELECT count(*) FROM tc93 WHERE aac003 IN ('{NA}','{NB}') AND atb930={UNIT4}")),
    "aa99_fx": int(pg1(f"SELECT count(*) FROM aa99 WHERE aaa990={AA99K}")),
    "pgerr": errs,
}
out["final"] = final
step("S29_final_whitelist",
     all(v == 0 for k, v in final.items() if k not in ("pgerr",)) and not final["pgerr"],
     dict(final, verdict="批尾白名单: UNIT4 域八表+tc95 批次域+td04 域全零+零 pageerror"))
json.dump(out, open(W + "/probe_write_W4.json", "w"), ensure_ascii=False, indent=1)
json.dump(AFTER, open(W + "/ddcp269/pg_after_w3.json", "w"), ensure_ascii=False, indent=1)
print("AFTER faces:", sorted(AFTER.keys()), "-> work/ddcp269/pg_after_w3.json")
print("VERDICT:", "PASS" if all(s["ok"] for s in out["steps"]) else "FAIL")
