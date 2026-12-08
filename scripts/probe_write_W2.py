#!/usr/bin/env python3
# probe_write_W2 — 251 单 W1 波实弹: approval.js GRIDS 余量六页(tdgb/gc/gg/gh/gi/gj)+azaa/azab 专用路由
# 框架沿 247/249 四断言: ①REQ verbatim(__reqs) ②PG 行差/字段值 ③UI 复查 ④audit 留痕+白名单外零写
# 七律(05-writekey-census.md :252): ③夹具批始重入+批尾自管 DELETE(同步 UPSERT 无删除语义=250 真发现①)
#   ⑤审计列回填避让(aae019 系 DC 覆盖不可作标记·标记列=aaa941/aaa101/aaa981/aae013/aaa992 各段甄别)
#   ⑦条件灰置键门行为双态(azaa/azab :disabled="!sel" 门闭=disabled 实证+零写·门开=真提交四断言)
# 特别记录: tdgj 新增腿照打记录实际形态(旧端无新增键=新端扩展面·无发号通路 AA03 实体无生成器+PG 无序列·候裁申报)
# azab 半成功口径: PG 行差+audit 为准不以 toast 为准(指导单 251 §二)
# 恒行③声明(263 单·262 tb91 尾差课): 本探针自产物=运行时化自管——段尾逐段 DELETE 按发号 pk
# (:121/:145/:173/:197/:218)+ab06 段位清(:321)+final 白名单对账零残留断言, 复跑自产物恒=0。
import json, subprocess, sys
from playwright.sync_api import sync_playwright

NEW = "http://localhost:8080"
W = "/home/ubuntu/github/rainbow-rcpq/work"
PGC = ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-At", "-v", "ON_ERROR_STOP=1", "-c"]

def pg1(sql):
    r = subprocess.run(PGC + [sql], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError("PG FAIL: " + r.stderr[:300])
    return r.stdout.strip()

AFTER = {}  # 263 单: 五步法③ AFTER 快照(族→全列 json)·cleanup 前 dump·harness 输入面
def dump_after(tag, table, where):
    """全列单行 json(row_to_json 自描述列名) — ORA 侧 O 链同列清单 TSV 拼接后归一比对。"""
    r = subprocess.run(PGC[:-1] + ["-c",  # PGC 尾元=裸 '-c' 占位·去后补 '-c'+语句(263 实弹⑤: 缺 '-c' 时 psql 落交互模式静默空输出)
        f"SELECT row_to_json(t)::text FROM (SELECT * FROM {table} WHERE {where} LIMIT 1) t"],
        capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError("PG FAIL: " + r.stderr[:300])
    AFTER[tag] = json.loads(r.stdout.strip()) if r.stdout.strip() else None

out = {"steps": []}
def step(name, ok, detail, soft=False):
    out["steps"].append({"step": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else ("SOFT " if soft else "FAIL ")) + name + " :: " + json.dumps(detail, ensure_ascii=False)[:420])
    if not ok and not soft:
        json.dump(out, open(W + "/probe_write_W2.json", "w"), ensure_ascii=False, indent=1)
        raise SystemExit(f"FAIL-FAST @ {name}")

def reqs_of(pg):
    return pg.evaluate("JSON.stringify((window.__reqs||[]).slice(-60))")

def req_hit(pg, frag):
    import json as j
    return [r for r in j.loads(reqs_of(pg)) if frag in r]

def audit_cnt(): return int(pg1("SELECT count(*) FROM wb_audit_log"))
def audit_last(): return pg1("SELECT action FROM wb_audit_log ORDER BY id DESC LIMIT 1")

def shot(pg, name): pg.screenshot(path=f"{W}/pW2_{name}.png")

def grid_form(pg, h4txt):
    b = pg.locator("h4", has_text=h4txt).first
    form = b.locator("xpath=following-sibling::form[1]")
    tbl = b.locator("xpath=following-sibling::div[1]")
    return form, form.locator("input:visible"), tbl

def grid_save(pg, form):
    form.locator("button:visible", has_text="保存").first.click()

def msg_last(pg): return pg.locator(".el-message").last.inner_text()

with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    ctx = b.new_context(viewport={"width": 1700, "height": 1050})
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

    # ══ baseline + 批始重入清场(七律③·标记=aa94 aaa942=0.25/aa98 aaa982=251 数值行识别·重入清历史桩) ══
    pg1("DELETE FROM aa94 WHERE aaa940>10000000")  # 只准发号域(>1e7=探针桩), 禁业务值匹配清场(aaa942=0.3 系真实业务值, 251 事故课)
    pg1("DELETE FROM aa95 WHERE aaa101='wcp251tdgc'")
    pg1("DELETE FROM aa98 WHERE aaa982=251123")
    pg1("DELETE FROM aa99 WHERE aae013='wcp251tdgh' OR (aaa991='2' AND aaa992=251123)")
    pg1("DELETE FROM aa03 WHERE aaa031='wcp251tdgjnew'")
    pg1("UPDATE aa03 SET aaa032=NULL WHERE aaa030=4 AND aaa032='wcp251tdgj'")
    pg1("UPDATE ab01 SET aab998='998备注' WHERE aab001=20991201 AND aab998 LIKE 'wcp251%'")
    base = {
        "aa94": int(pg1("SELECT count(*) FROM aa94")),
        "aa95": int(pg1("SELECT count(*) FROM aa95")),
        "aa98": int(pg1("SELECT count(*) FROM aa98")),
        "aa99": int(pg1("SELECT count(*) FROM aa99")),
        "aa03_4": pg1("SELECT coalesce(aaa032,'<NULL>') FROM aa03 WHERE aaa030=4"),
        "az998": pg1("SELECT coalesce(aab998,'<NULL>') FROM ab01 WHERE aab001=20991201"),
        "ac01_16654": pg1("SELECT coalesce(aae005,'<NULL>')||'|'||coalesce(aac010,'<NULL>')||'|'||coalesce(aac009,'<NULL>') FROM ac01 WHERE aac001=16654"),
        "seq98": pg1("SELECT coalesce(last_value::text,'NULL') FROM pg_sequences WHERE sequencename='seq_aa98_id'"),
        "audit": audit_cnt(),
    }
    step("baseline", base["az998"] == "998备注" and base["aa03_4"] not in ("", "wcp251tdgj") and base["ac01_16654"] == "13333333333|<NULL>|11", base)

    # ══ TDGB aa94 社保参数: 新增腿(Long id JPA 发号恢复面之一·@GeneratedValue 保留实体) ══
    pg.goto(NEW + "/?tab=approval&sub=tdgb", wait_until="networkidle", timeout=45000)
    pg.wait_for_selector("h4:has-text('AA94 社保参数')", timeout=20000)
    pg.wait_for_timeout(2000)
    form94, ins94, _ = grid_form(pg, "AA94 社保参数")
    step("TDGB_form_ready", ins94.count() == 8, {"inputs": ins94.count(), "cols": "aaa941,aaa100,aaa942-947"})
    a0 = audit_cnt()
    max94 = pg1("SELECT coalesce(max(aaa940),0) FROM aa94")
    form94.locator("button:visible", has_text="新增").first.click(); pg.wait_for_timeout(400)
    ins94.nth(0).fill("1")                # aaa941 varchar(3) 类别码(合法域值·表宽 3 不可长标记)
    ins94.nth(2).fill("0.251")            # aaa942 numeric=行识别标记(存量零碰撞实证)
    grid_save(pg, form94); pg.wait_for_timeout(2500)
    msg = msg_last(pg)
    hit = req_hit(pg, "interaction/REQ-tdgb_cont-aa94Store-Save")
    cnt = int(pg1("SELECT count(*) FROM aa94"))
    newrow = pg1(f"SELECT aaa940||'|'||aaa941||'|'||aaa942 FROM aa94 WHERE aaa940>{max94} AND aaa942=0.251")
    step("TDGB_insert",
         "已保存" in msg and cnt == base["aa94"] + 1 and bool(hit) and newrow != ""
         and audit_cnt() == a0 + 1 and audit_last() == "interaction:REQ-tdgb_cont-aa94Store-Save",
         {"msg": msg, "req": hit[-1] if hit else None, "cnt": cnt, "newrow": newrow, "audit": audit_last(),
          "verdict": "tdgb 新增腿: Long id @GeneratedValue JPA 发号+PG 新行(aaa940 发号>基线 max)+audit verbatim·标记课=aa94 自由 varchar 仅 aaa101(不在 GRIDS cols)→行识别=发号 pk+业务值双条件"})
    shot(pg, "TDGB_insert")
    # 修改腿: 表单在网(保存后回填)→改 aaa942→存
    pk94 = newrow.split("|")[0]
    form_val_pre = ins94.nth(2).input_value()
    ins94.nth(2).fill("0.30"); grid_save(pg, form94); pg.wait_for_timeout(2600)
    msg2 = msg_last(pg)
    v94 = pg1(f"SELECT aaa942 FROM aa94 WHERE aaa940={pk94}")
    hit2 = req_hit(pg, "interaction/REQ-tdgb_cont-aa94Store-Save")
    step("TDGB_modify_keep", abs(float(v94) - 0.30) < 1e-9 and int(pg1("SELECT count(*) FROM aa94")) == base["aa94"] + 1,
         {"v": v94, "form_pre": form_val_pre, "msg2": msg2, "req_hits": len(hit2),
          "verdict": "tdgb 修改腿不重选行(件2 机制同款 GRIDS 共用 saveG)"})
    dump_after("TDGB_new", "aa94", f"aaa940={pk94}")
    pg1(f"DELETE FROM aa94 WHERE aaa940={pk94}")  # 段尾自管清场
    step("TDGB_cleanup", int(pg1("SELECT count(*) FROM aa94")) == base["aa94"], {"cleared": pk94})

    # ══ TDGC aa95 报减异动期(新端无分段过滤=247 立档②P4 已知·本波验证写通道本身) ══
    pg.goto(NEW + "/?tab=approval&sub=tdgc", wait_until="networkidle", timeout=45000)
    pg.wait_for_selector("h4:has-text('AA95 异动期')", timeout=20000)
    pg.wait_for_timeout(2000)
    form95, ins95, _ = grid_form(pg, "AA95 异动期")
    step("TDGC_form_ready", ins95.count() == 4, {"inputs": ins95.count()})
    a1 = audit_cnt()
    form95.locator("button:visible", has_text="新增").first.click(); pg.wait_for_timeout(400)
    ins95.nth(1).fill("wcp251tdgc")       # aaa101 varchar 名称列=标记(非 DC)
    ins95.nth(2).fill("28")               # aaa951 numeric(2,0)=异动截止「日」(存量 18/5/25·Oracle NUMBER(2,0) 忠实)——20261231 系列域外填充 251 事故课
    ins95.nth(3).fill("1")                # aaa952 '1'社保段
    grid_save(pg, form95); pg.wait_for_timeout(2500)
    msg = msg_last(pg)
    hit = req_hit(pg, "interaction/REQ-tdgc_cont-aa95Store-Save")
    cnt = int(pg1("SELECT count(*) FROM aa95"))
    newrow95 = pg1("SELECT aaa950||'|'||aaa951||'|'||aaa952 FROM aa95 WHERE aaa101='wcp251tdgc'")
    step("TDGC_insert",
         "已保存" in msg and cnt == base["aa95"] + 1 and bool(hit) and newrow95 != "" and audit_cnt() == a1 + 1,
         {"msg": msg, "req": hit[-1] if hit else None, "cnt": cnt, "newrow": newrow95,
          "verdict": "tdgc 新增腿: aa95 发号+PG 新行(aaa952 段值落库)"})
    shot(pg, "TDGC_insert")
    dump_after("TDGC_new", "aa95", f"aaa950={newrow95.split('|')[0]}")
    pg1(f"DELETE FROM aa95 WHERE aaa950={newrow95.split('|')[0]}")
    step("TDGC_cleanup", int(pg1("SELECT count(*) FROM aa95")) == base["aa95"], {"cleared": newrow95.split("|")[0]})

    # ══ TDGG aa98 平均工资(Long id @GeneratedValue 本波回植面·发号恢复核心验证) ══
    pg.goto(NEW + "/?tab=approval&sub=tdgg", wait_until="networkidle", timeout=45000)
    pg.wait_for_selector("h4:has-text('AA98 基数区间')", timeout=20000)
    pg.wait_for_timeout(2000)
    form98, ins98, _ = grid_form(pg, "AA98 基数区间")
    step("TDGG_form_ready", ins98.count() == 8, {"inputs": ins98.count()})
    a2 = audit_cnt()
    seq98_pre = base["seq98"]
    max98 = pg1("SELECT coalesce(max(id),0) FROM aa98")
    form98.locator("button:visible", has_text="新增").first.click(); pg.wait_for_timeout(400)
    ins98.nth(0).fill("1")                # aaa981 varchar(3) 类别码(合法域值·同 tdgb 标记课)
    ins98.nth(1).fill("251123")           # aaa982 numeric=行识别标记(存量零碰撞实证)
    grid_save(pg, form98); pg.wait_for_timeout(2500)
    msg = msg_last(pg)
    hit = req_hit(pg, "interaction/REQ-tdgg_cont-update")
    cnt = int(pg1("SELECT count(*) FROM aa98"))
    newrow98 = pg1(f"SELECT id||'|'||aaa981||'|'||aaa982 FROM aa98 WHERE id>{max98} AND aaa982=251123")
    seq98_post = pg1("SELECT coalesce(last_value::text,'NULL') FROM pg_sequences WHERE sequencename='seq_aa98_id'")
    step("TDGG_insert",
         "已保存" in msg and cnt == base["aa98"] + 1 and bool(hit) and newrow98 != "" and seq98_post != "NULL"
         and audit_cnt() == a2 + 1,
         {"msg": msg, "req": hit[-1] if hit else None, "cnt": cnt, "newrow": newrow98,
          "seq": [seq98_pre, seq98_post], "audit": audit_last(),
          "verdict": "tdgg 新增腿: Long id 回植 @GeneratedValue 发号恢复(251 失误修复面·seq last 非 NULL)"})
    shot(pg, "TDGG_insert")
    dump_after("TDGG_new", "aa98", f"id={newrow98.split('|')[0]}")
    pg1(f"DELETE FROM aa98 WHERE id={newrow98.split('|')[0]}")
    step("TDGG_cleanup", int(pg1("SELECT count(*) FROM aa98")) == base["aa98"], {"cleared": newrow98.split("|")[0]})

    # ══ TDGH aa99 fixed aaa991='1' 最低工资(fixed 段值随行落库验证) ══
    pg.goto(NEW + "/?tab=approval&sub=tdgh", wait_until="networkidle", timeout=45000)
    pg.wait_for_selector("h4:has-text('AA99 最低工资')", timeout=20000)
    pg.wait_for_timeout(2000)
    formh, insh, _ = grid_form(pg, "AA99 最低工资")
    step("TDGH_form_ready", insh.count() == 4, {"inputs": insh.count()})
    a3 = audit_cnt()
    formh.locator("button:visible", has_text="新增").first.click(); pg.wait_for_timeout(400)
    insh.nth(0).fill("2510")              # aaa992 numeric 标准
    insh.nth(3).fill("wcp251tdgh")        # aae013 varchar 标记列(非 DC 八列·251 标记列甄别)
    grid_save(pg, formh); pg.wait_for_timeout(2500)
    msg = msg_last(pg)
    hit = req_hit(pg, "interaction/REQ-a711678dd2f04e0ead33b960a4c9a070")
    newrowh = pg1("SELECT aaa990||'|'||aaa991||'|'||aaa992 FROM aa99 WHERE aae013='wcp251tdgh'")
    cnt = int(pg1("SELECT count(*) FROM aa99"))
    step("TDGH_insert",
         "已保存" in msg and cnt == base["aa99"] + 1 and bool(hit) and newrowh != "" and newrowh.split("|")[1] == "1"
         and audit_cnt() == a3 + 1,
         {"msg": msg, "req": hit[-1] if hit else None, "cnt": cnt, "newrow": newrowh,
          "verdict": "tdgh 新增腿: fixed aaa991='1' 随行落库(段语义保持)+发号+audit"})
    shot(pg, "TDGH_insert")
    dump_after("TDGH_new", "aa99", f"aaa990={newrowh.split('|')[0]}")
    pg1(f"DELETE FROM aa99 WHERE aaa990={newrowh.split('|')[0]}")
    step("TDGH_cleanup", int(pg1("SELECT count(*) FROM aa99")) == base["aa99"], {"cleared": newrowh.split("|")[0]})

    # ══ TDGI aa99 fixed aaa991='2' 超龄退休(标记=aaa992 数值唯一) ══
    pg.goto(NEW + "/?tab=approval&sub=tdgi", wait_until="networkidle", timeout=45000)
    pg.wait_for_selector("h4:has-text('AA99 超龄设置')", timeout=20000)
    pg.wait_for_timeout(2000)
    formi, insi, _ = grid_form(pg, "AA99 超龄设置")
    step("TDGI_form_ready", insi.count() == 4, {"inputs": insi.count()})
    a4 = audit_cnt()
    formi.locator("button:visible", has_text="新增").first.click(); pg.wait_for_timeout(400)
    insi.nth(0).fill("251123")            # aaa992 numeric=标记(唯一可清)
    grid_save(pg, formi); pg.wait_for_timeout(2500)
    msg = msg_last(pg)
    hit = req_hit(pg, "interaction/REQ-0b844c5b381e4377baee5ef9aed16d97")
    newrowi = pg1("SELECT aaa990||'|'||aaa991||'|'||aaa992 FROM aa99 WHERE aaa991='2' AND aaa992=251123")
    step("TDGI_insert",
         "已保存" in msg and bool(hit) and newrowi != "" and newrowi.split("|")[1] == "2" and audit_cnt() == a4 + 1,
         {"msg": msg, "req": hit[-1] if hit else None, "newrow": newrowi,
          "verdict": "tdgi 新增腿: fixed aaa991='2' 随行落库(双段同表互不污染)"})
    shot(pg, "TDGI_insert")
    dump_after("TDGI_new", "aa99", f"aaa990={newrowi.split('|')[0]}")
    pg1(f"DELETE FROM aa99 WHERE aaa990={newrowi.split('|')[0]}")
    step("TDGI_cleanup", int(pg1("SELECT count(*) FROM aa99")) == base["aa99"], {"cleared": newrowi.split("|")[0]})

    # ══ TDGJ aa03 险金户: 修改腿+新增腿照打记录(旧端无新增键=新端扩展面·AA03 无生成器无序列) ══
    pg.goto(NEW + "/?tab=approval&sub=tdgj", wait_until="networkidle", timeout=45000)
    pg.wait_for_selector("h4:has-text('AA03 险金户')", timeout=20000)
    pg.wait_for_timeout(2000)
    formj, insj, tblj = grid_form(pg, "AA03 险金户")
    step("TDGJ_form_ready", insj.count() == 3, {"inputs": insj.count()})
    # 修改腿: 点行选中→改 aaa032→存→还原
    a5 = audit_cnt()
    tblj.locator(".el-table__row").last.click(); pg.wait_for_timeout(500)
    v032_pre = pg1("SELECT coalesce(aaa032,'<NULL>') FROM aa03 WHERE aaa030=4")
    insj.nth(1).fill("wcp251tdgj")
    grid_save(pg, formj); pg.wait_for_timeout(2500)
    msg = msg_last(pg)
    hit = req_hit(pg, "interaction/REQ-bbfe0e465bbb4b0c8b5f31b90529b2ce")
    v032 = pg1("SELECT coalesce(aaa032,'<NULL>') FROM aa03 WHERE aaa030=4")
    step("TDGJ_modify",
         v032 == "wcp251tdgj" and bool(hit) and audit_cnt() == a5 + 1,
         {"msg": msg, "pre": v032_pre, "v": v032, "req": hit[-1] if hit else None,
          "verdict": "tdgj 修改腿: REQ-bbfe0e46 update 通道 PG 行差+audit(aaa030=4 汪清户头·批尾还原)"})
    shot(pg, "TDGJ_modify")
    # 新增键摘除哨兵(253 裁定 G1 落地后形态·回执 252 候裁→253 §三.1): 旧端无新增键=按钮不在
    addbtn_j = formj.locator("button:visible", has_text="新增")
    step("TDGJ_add_absent", addbtn_j.count() == 0,
         {"add_btn_count": addbtn_j.count(),
          "verdict": "tdgj 新增键摘除哨兵(253 G1): 旧端无新增键=按钮不在(251 期扩展面 500 已随摘键消解·AA03 发号通路=改造清单候选)"},
         soft=True)
    shot(pg, "TDGJ_add_absent")
    # 修改腿还原
    dump_after("TDGJ_mod", "aa03", "aaa030=4")
    pg1("UPDATE aa03 SET aaa032=%s WHERE aaa030=4" % ("'"+v032_pre.replace("'", "''")+"'" if v032_pre != "<NULL>" else "NULL"))
    step("TDGJ_cleanup", pg1("SELECT coalesce(aaa032,'<NULL>') FROM aa03 WHERE aaa030=4") == v032_pre
         and int(pg1("SELECT count(*) FROM aa03 WHERE aaa031='wcp251tdgjnew'")) == 0,
         {"restored": v032_pre})

    # ══ AZAA 单位维护: 门行为双态(⑦)+修改腿(saveUnitTree merge+索引重建) ══
    pg.goto(NEW + "/?tab=approval&sub=azaa", wait_until="networkidle", timeout=45000)
    pg.wait_for_selector("#pane-azaa", state="visible", timeout=20000)
    pg.wait_for_timeout(2000)
    # 门闭态: 未选中→保存 disabled(azaa 页签无 h4——GRIDS 专有; 定位一律 #pane-azaa 作用域)
    savebtn_az = pg.locator("#pane-azaa button:visible", has_text="保存").first
    gate_closed = savebtn_az.is_disabled()
    step("AZAA_gate_closed", gate_closed,
         {"save_disabled_no_sel": gate_closed, "audit_now": audit_cnt(),
          "verdict": "azaa 门闭态: :disabled=\"!st.az.sel\" 未选中=保存点不动(条件灰置=活键选中门·⑦门行为验证·零写)"})
    # 门开态: 按名称前缀查隔离单位→选中→改 aab998→存
    tbl_az = pg.locator("#pane-azaa .el-table").first
    qbox_az = pg.locator("#pane-azaa form").first.locator("input:visible").first
    qbox_az.fill("2099审计")
    pg.locator("#pane-azaa button:visible", has_text="查询").first.click(); pg.wait_for_timeout(2200)
    row_az = tbl_az.locator(".el-table__row", has_text="2099审计单位")
    if row_az.count() == 0:
        row_az = tbl_az.locator(".el-table__row").last
    row_az.first.click(); pg.wait_for_timeout(600)
    formaz = pg.locator("#pane-azaa form:visible").last
    insaz = formaz.locator("input:visible")   # AZCOLS 9 inputs: aab998=第8个(idx 7)
    a6 = audit_cnt()
    insaz.nth(7).fill("wcp251azaa")
    formaz.locator("button:visible", has_text="保存").first.click(); pg.wait_for_timeout(2800)
    msg = msg_last(pg)
    hit = req_hit(pg, "interaction/REQ-azaa_cont-ab01Store-Update")
    vaz = pg1("SELECT coalesce(aab998,'<NULL>') FROM ab01 WHERE aab001=20991201")
    step("AZAA_modify",
         vaz == "wcp251azaa" and bool(hit) and audit_cnt() == a6 + 1,
         {"msg": msg, "req": hit[-1] if hit else None, "v": vaz, "audit": audit_last(),
          "verdict": "azaa 修改腿门开: saveUnitTree(merge+AB01_CHILD 索引重建)PG 行差+audit verbatim(隔离单位 20991201)"})
    shot(pg, "AZAA_modify")
    dump_after("AZAA_mod", "ab01", "aab001=20991201")
    pg1("UPDATE ab01 SET aab998='998备注' WHERE aab001=20991201")
    step("AZAA_restore", pg1("SELECT coalesce(aab998,'<NULL>') FROM ab01 WHERE aab001=20991201") == "998备注", {"restored": "998备注"})

    # ══ AZAB 单位变更: 同款门双态+PRC 通道(半成功口径=PG 行差+audit 为准) ══
    pg.goto(NEW + "/?tab=approval&sub=azab", wait_until="networkidle", timeout=45000)
    pg.wait_for_timeout(2200)
    savebtn_ab = pg.locator("#pane-azab button:visible", has_text="保存").first
    gate_ab = savebtn_ab.is_disabled()
    step("AZAB_gate_closed", gate_ab, {"save_disabled_no_sel": gate_ab,
         "verdict": "azab 门闭态同款(:disabled=\"!st.azab.sel\")"})
    tbl_ab = pg.locator("#pane-azab .el-table").first
    qbox_ab = pg.locator("#pane-azab form").first.locator("input:visible").first
    qbox_ab.fill("2099审计")
    pg.locator("#pane-azab button:visible", has_text="查询").first.click(); pg.wait_for_timeout(2200)
    row_ab = tbl_ab.locator(".el-table__row", has_text="2099审计单位")
    if row_ab.count() == 0:
        row_ab = tbl_ab.locator(".el-table__row").last
    row_ab.first.click(); pg.wait_for_timeout(600)
    formab = pg.locator("#pane-azab form:visible").last
    insab = formab.locator("input:visible")
    a7 = audit_cnt()
    insab.nth(7).fill("wcp251azab")
    formab.locator("button:visible", has_text="保存").first.click(); pg.wait_for_timeout(3000)
    msg = msg_last(pg)
    hit = req_hit(pg, "interaction/REQ-azab_cont-ab01Store-save")
    vab = pg1("SELECT coalesce(aab998,'<NULL>') FROM ab01 WHERE aab001=20991201")
    step("AZAB_modify",
         vab == "wcp251azab" and bool(hit) and audit_cnt() == a7 + 1,
         {"msg": msg, "req": hit[-1] if hit else None, "v": vab, "audit": audit_last(),
          "verdict": "azab 修改腿门开: azabService.update→PRC_单位基本信息变更(PG 行差+audit 为准·半成功口径照单§二)"})
    shot(pg, "AZAB_modify")
    dump_after("AZAB_mod", "ab01", "aab001=20991201")
    pg1("UPDATE ab01 SET aab998='998备注' WHERE aab001=20991201")
    # 还原+自管清场: ab01 还原+本批自产 AB06 审计行 DELETE(发号域>1e7·254 晨复核课:
    # azab 通道写 AB06 审计行=探针自产面, restore 只还原 ab01 不够, final 断言已加 ab06_res=0)
    pg1("UPDATE ab01 SET aab998='998备注' WHERE aab001=20991201")
    pg1("DELETE FROM ab06 WHERE id>10000000")
    step("AZAB_restore", pg1("SELECT coalesce(aab998,'<NULL>') FROM ab01 WHERE aab001=20991201") == "998备注"
         and int(pg1("SELECT count(*) FROM ab06 WHERE id>10000000")) == 0,
         {"restored": "998备注", "ab06_res": 0})
    ctx.close()

    # ══ AZBA 哨兵腿(每批照带·247 形制双向可逆) ══
    ctx2 = b.new_context(viewport={"width": 1700, "height": 1050})
    pb = ctx2.new_page()
    pb.add_init_script("""
      (() => { const R=[]; window.__reqs=R;
        const of=window.fetch;
        if(of) window.fetch=function(...a){ try{R.push(String(a[0]).slice(0,300))}catch(e){} return of.apply(this,a); };
        const oo=XMLHttpRequest.prototype.open;
        XMLHttpRequest.prototype.open=function(m,u){ try{R.push(m+' '+String(u).slice(0,300))}catch(e){} return oo.apply(this,arguments); };
      })();
    """)
    pb.goto(NEW + "/?tab=query", wait_until="networkidle", timeout=45000)
    pb.wait_for_selector("#tab-azba", timeout=20000)
    pb.locator("#tab-azba").click()
    pb.wait_for_selector("input[placeholder='前缀, 如: 张UAT']", state="visible", timeout=20000)
    pb.fill("input[placeholder='前缀, 如: 张UAT']", "测试数据")
    pb.locator("form", has=pb.locator("input[placeholder='前缀, 如: 张UAT']")).locator("button:visible", has_text="查询").first.click()
    pb.wait_for_selector("input[placeholder='aae005']", timeout=15000)
    a8 = audit_cnt()
    pb.fill("input[placeholder='aae005']", "13300002470")
    pb.locator("button:visible", has_text="保存变更").first.click(); pb.wait_for_timeout(2000)
    v1b = pg1("SELECT aae005 FROM ac01 WHERE aac001=16654")
    pb.fill("input[placeholder='aae005']", "13333333333")
    pb.locator("button:visible", has_text="保存变更").first.click(); pb.wait_for_timeout(2000)
    v2b = pg1("SELECT aae005 FROM ac01 WHERE aac001=16654")
    step("B_azba_sentinel", v1b == "13300002470" and v2b == "13333333333" and audit_cnt() == a8 + 2,
         {"changed": v1b, "restored": v2b, "verdict": "azba 哨兵腿双向可逆(改动面外零波及·每批照带)"})
    shot(pb, "B_azba_sentinel")
    ctx2.close()
    b.close()

# ══ 断言④ 白名单外零写对账+标记零残留 ══
final = {
    "aa94": int(pg1("SELECT count(*) FROM aa94")),
    "aa95": int(pg1("SELECT count(*) FROM aa95")),
    "aa98": int(pg1("SELECT count(*) FROM aa98")),
    "aa99": int(pg1("SELECT count(*) FROM aa99")),
    "mark_cnt": int(pg1("SELECT (SELECT count(*) FROM aa94 WHERE aaa941='wcp251tdgb')+(SELECT count(*) FROM aa95 WHERE aaa101='wcp251tdgc')+(SELECT count(*) FROM aa98 WHERE aaa981='wcp251tdgg')+(SELECT count(*) FROM aa99 WHERE aae013='wcp251tdgh' OR (aaa991='2' AND aaa992=251123))+(SELECT count(*) FROM aa03 WHERE aaa031='wcp251tdgjnew')")),
    "aa03_4": pg1("SELECT coalesce(aaa032,'<NULL>') FROM aa03 WHERE aaa030=4"),
    "az998": pg1("SELECT coalesce(aab998,'<NULL>') FROM ab01 WHERE aab001=20991201"),
    # ab06 残留面(254 晨复核课: run8 AZAB 审计行 id=10000001 残留曾漏查——AB06=azab 通道审计
    # 落点, 发号域>1e7 恒行口径; aa95 存量在 99e6 段, 残留阈值按表分域勿用 1e7 一刀切)
    "ab06_res": int(pg1("SELECT count(*) FROM ab06 WHERE id>10000000")),
    "ac01_final": pg1("SELECT coalesce(aae005,'<NULL>')||'|'||coalesce(aac010,'<NULL>')||'|'||coalesce(aac009,'<NULL>') FROM ac01 WHERE aac001=16654"),
    "pgerr": errs,
}
out["final"] = final
step("final_whitelist_accounting",
     final["mark_cnt"] == 0 and final["aa94"] == base["aa94"] and final["aa95"] == base["aa95"]
     and final["aa98"] == base["aa98"] and final["aa99"] == base["aa99"]
     and final["aa03_4"] == base["aa03_4"] and final["az998"] == "998备注"
     and final["ab06_res"] == 0
     and final["ac01_final"] == "13333333333|<NULL>|11" and not final["pgerr"],
     final)
out["after"] = AFTER  # 263 单五步法③: PG 侧 AFTER 快照随探针输出
import os as _os
_os.makedirs("/home/ubuntu/github/rainbow-rcpq/work/ddcp263", exist_ok=True)
json.dump(AFTER, open("/home/ubuntu/github/rainbow-rcpq/work/ddcp263/pg_after_w1.json", "w"), ensure_ascii=False, indent=1, default=str)

json.dump(out, open(W + "/probe_write_W2.json", "w"), ensure_ascii=False, indent=1)
print("VERDICT:", "PASS" if all(s["ok"] for s in out["steps"]) else "PASS* (soft 记录段含)" if all(s["ok"] or s.get("ok") is False for s in out["steps"]) else "FAIL")
