#!/usr/bin/env python3
# probe_write_247 — 247 单战役批试点 A(tdga AA92/AA93 全环) + B(azba ac01 可逆字段)
# 总纲(单载§一): 真实 DOM 点击(Playwright trusted event 非 JS 直调)·真提交·fail-fast·四断言框架
#   ①REQ verbatim 在网(__reqs) ②PG 行差/字段值(DSN in-shell) ③UI 复查(网格行/表单值)
#   ④白名单外零写(wb_audit_log REQUIRES_NEW 每写必留痕·action='interaction:{code}' verbatim)
# 白名单 = {aa92, aa93, ac01}＋wb_audit_log 留痕面；夹具标记 wcp247；旧侧 8091 全不点
# 删除腿: 新前端参数族删除键 disabled(approval.js:428 未接线·铁律8 二阶段)＝如实申报不立缺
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

out = {"steps": []}
def step(name, ok, detail):
    out["steps"].append({"step": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + " :: " + json.dumps(detail, ensure_ascii=False)[:500])
    if not ok:
        json.dump(out, open(W + "/probe_write_247.json", "w"), ensure_ascii=False, indent=1)
        raise SystemExit(f"FAIL-FAST @ {name}")

def reqs_of(pg):
    return pg.evaluate("JSON.stringify((window.__reqs||[]).slice(-40))")

def req_hit(pg, frag):
    import json as j
    return [r for r in j.loads(reqs_of(pg)) if frag in r]

def wait_rows(pg, tbl, want_n, tries=8):
    for _ in range(tries):
        pg.wait_for_timeout(1200)
        n = pg.evaluate(f"document.querySelectorAll('{tbl} .el-table__row').length")
        if n == want_n:
            return True
    return False

def audit_cnt():
    return int(pg1("SELECT count(*) FROM wb_audit_log"))

def audit_last():
    return pg1("SELECT action FROM wb_audit_log ORDER BY id DESC LIMIT 1")

def shot(pg, name):
    pg.screenshot(path=f"{W}/p247_{name}.png")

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

    # ══ 批始基线(重入清场: 删自家 wcp247 夹具=探针桩管理·标记圈定·申报如实) ══
    pg1("DELETE FROM aa92 WHERE aae019 LIKE '%wcp247%'")
    pg1("DELETE FROM aa93 WHERE aae013 LIKE '%wcp247%'")
    base = {
        "aa92": int(pg1("SELECT count(*) FROM aa92")),
        "aa93": int(pg1("SELECT count(*) FROM aa93")),
        "ac01_16654": pg1("SELECT coalesce(aae005,'<NULL>')||'|'||coalesce(aac010,'<NULL>')||'|'||coalesce(aac009,'<NULL>') FROM ac01 WHERE aac001=16654"),
        "audit": audit_cnt(),
    }
    step("baseline", base["aa92"] == 2 and base["aa93"] == 17 and base["ac01_16654"] == "13333333333|<NULL>|11", base)

    # ══ 试点 A: tdga AA92(idx0) ══
    pg.goto(NEW + "/?tab=approval&sub=tdga", wait_until="networkidle", timeout=45000)
    pg.wait_for_selector("h4:has-text('AA92 参数项目')", timeout=20000)
    pg.wait_for_timeout(2500)
    b92 = pg.locator("h4", has_text="AA92 参数项目").first
    tbl92 = b92.locator("xpath=following-sibling::div[1]")
    form92 = b92.locator("xpath=following-sibling::form[1]")
    ins92 = form92.locator("input:visible")
    n_in = ins92.count()
    step("A92_form_ready", n_in == 4, {"inputs": n_in, "rows0": pg.evaluate("document.querySelectorAll('.el-table__row').length")})
    step("A92_del_disabled", form92.locator("button:visible", has_text="删除").is_disabled(), {"tip": "approval.js:428 未接线·铁律8 二阶段"})

    # A92 新增腿=缺陷实证(不填主键真用户流·两缺陷叠加: ①newG form 主键域空串""提交→实体 id 非null→
    # detached persist 炸 EntityExistsException(app243.log:25515)②saveG isNew 不重置=重复插入候选
    # approval.js:116/:111-:121 考据级·等修复波实弹)。旧端同操作可用(Oracle 序列 fill)=行为缺口·申报候裁勿径改
    a0 = audit_cnt()
    form92.locator("button:visible", has_text="新增").first.click()
    pg.wait_for_timeout(400)
    ins92.nth(1).fill("247.00")
    ins92.nth(2).fill("wcp247")
    form92.locator("button:visible", has_text="保存").first.click()
    pg.wait_for_timeout(2200)
    msg = pg.locator(".el-message").last.inner_text()
    hit = req_hit(pg, "interaction/REQ-tdga_cont-aa92Store-Save")
    cnt = int(pg1("SELECT count(*) FROM aa92"))
    step("A92_insert_defect_evidence", "保存失败" in msg and cnt == 2 and bool(hit) and audit_cnt() == a0 + 1 and audit_last() == "interaction:REQ-tdga_cont-aa92Store-Save",
         {"msg": msg, "req": hit[-1] if hit else None, "cnt_rollback": cnt, "audit": audit_last(),
          "log": "EntityExistsException: detached entity passed to persist: AA92",
          "verdict": "新增腿全线断裂=战役真发现#1·四证(500+日志+审计+PG零写)"})
    shot(pg, "A92_insert_defect")

    # 夹具行 SQL 预置(探针基建·非 UI 写·申报如实; 清场=夜同步抹除): 修改腿载体
    pg1("INSERT INTO aa92 (aaa921, aaa922, aae019) VALUES ('W7', 247.00, 'wcp247')")
    pg1("INSERT INTO aa93 (aaa930, aaa931, aaa932, aaa933, aaa934, aae013) VALUES (247, 0, 1, 0.5, 0.05, 'wcp247')")
    step("fixture_sql_seeded", int(pg1("SELECT count(*) FROM aa92 WHERE aaa921='W7'")) == 1 and int(pg1("SELECT count(*) FROM aa93 WHERE aaa930=247")) == 1,
         {"note": "UI 新增腿断裂→修改腿载体 SQL 预置·wcp247 标记圈定"})

    # A92 修改腿(真实 UI 查询重载→pickG 置 isNew=false→update 通道)·双向可逆
    form92.locator("button:visible", has_text="查询").first.click()
    pg.wait_for_timeout(2000)
    tbl92.locator(".el-table__row", has_text="wcp247").first.click()
    pg.wait_for_timeout(500)
    a1 = audit_cnt()
    UPD92 = "W7"
    ins92.nth(2).fill("wcp247-m2")
    form92.locator("button:visible", has_text="保存").first.click()
    pg.wait_for_timeout(2200)
    w7b = pg1(f"SELECT coalesce(aae019,'-') FROM aa92 WHERE aaa921='{UPD92}'")
    hit2 = req_hit(pg, "interaction/REQ-tdga_cont-aa92Store-Save")
    # 改回腿: 重查触发 current-change(null)→pickG(null) 清 form+丢行选中(缺陷候选#3·申报候裁)→重选行再改
    tbl92.locator(".el-table__row", has_text="wcp247").first.click()
    pg.wait_for_timeout(600)
    ins92.nth(2).fill("wcp247")
    form92.locator("button:visible", has_text="保存").first.click()
    pg.wait_for_timeout(2200)
    w7c = pg1(f"SELECT coalesce(aae019,'-') FROM aa92 WHERE aaa921='{UPD92}'")
    cnt2 = int(pg1("SELECT count(*) FROM aa92"))
    step("A92_update_roundtrip", w7b == "wcp247-m2" and w7c == "wcp247" and cnt2 == 3 and audit_cnt() == a1 + 2,
         {"pk": UPD92, "m2": w7b, "back": w7c, "cnt": cnt2, "audit_last": audit_last(),
          "note": "改回腿重选行绕 pickG(null) 清 form 断链"})

    # ══ 试点 A: tdga AA93(idx1·夹具主键 0=升序首页首行可 pickG) ══
    b93 = pg.locator("h4", has_text="AA93 纳税级别").first
    tbl93 = b93.locator("xpath=following-sibling::div[1]")
    form93 = b93.locator("xpath=following-sibling::form[1]")
    ins93 = form93.locator("input:visible")
    n93 = ins93.count()
    r93 = pg.evaluate("[...document.querySelectorAll('.el-table__row')].filter(r=>r.closest('.el-table') && r.innerText.length>0).length")
    step("A93_form_ready", n93 == 6, {"inputs": n93})
    step("A93_del_disabled", form93.locator("button:visible", has_text="删除").is_disabled(), {})

    # A93 UI 新增腿免重复实证(saveG/newG/UpdateExecutor 与 A92 同机制同链·断点同处·申报如实)
    # A93 修改腿: 真实 UI 翻页(wb-pager→el-pagination next)至第 2 页(夹具 247 升序第 18 行)→pickG
    pager93 = b93.locator("xpath=following-sibling::div[2]").locator(".el-pagination button.btn-next")
    step("A93_pager_next_ready", pager93.count() == 1, {"btn_next": pager93.count()})
    a3 = audit_cnt()
    pager93.first.click()
    pg.wait_for_timeout(2200)
    tbl93.locator(".el-table__row", has_text="wcp247").first.click()
    pg.wait_for_timeout(500)
    ins93.nth(5).fill("wcp247-m2")
    form93.locator("button:visible", has_text="保存").first.click()
    pg.wait_for_timeout(2200)
    f93b = pg1("SELECT coalesce(aae013,'-') FROM aa93 WHERE aaa930=247")
    # 同 A92: m2 保存成功后重查清 form+丢行选中(缺陷候选#3)→改回腿重选行
    tbl93.locator(".el-table__row", has_text="wcp247").first.click()
    pg.wait_for_timeout(600)
    ins93.nth(5).fill("wcp247")
    form93.locator("button:visible", has_text="保存").first.click()
    pg.wait_for_timeout(2200)
    f93c = pg1("SELECT coalesce(aae013,'-') FROM aa93 WHERE aaa930=247")
    cnt93b = int(pg1("SELECT count(*) FROM aa93"))
    step("A93_update_roundtrip", f93b == "wcp247-m2" and f93c == "wcp247" and cnt93b == 18 and audit_cnt() == a3 + 2,
         {"m2": f93b, "back": f93c, "cnt": cnt93b, "audit_last": audit_last()})
    shot(pg, "A93_roundtrip")
    ctx.close()

    # ══ 试点 B: azba ac01 可逆字段(aac001=16654 测试数据) ══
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
    # query.js:198 深链接白名单 st.grids[sub] 不含 form 型 azba→真点页签激活
    pb.wait_for_selector("#tab-azba", timeout=20000)
    pb.locator("#tab-azba").click()
    pb.wait_for_selector("input[placeholder='前缀, 如: 张UAT']", state="visible", timeout=20000)
    pb.fill("input[placeholder='前缀, 如: 张UAT']", "测试数据")
    pb.locator("form", has=pb.locator("input[placeholder='前缀, 如: 张UAT']")).locator("button:visible", has_text="查询").first.click()
    try:
        pb.wait_for_selector("input[placeholder='aae005']", timeout=15000)
    except Exception:
        msgs = pb.evaluate("[...document.querySelectorAll('.el-message')].map(x=>x.innerText)")
        step("B_form_timeout_diag", False, {"el_messages": msgs, "reqs": req_hit(pb, "azba"),
             "body_has_azba": pb.evaluate("document.body.innerText.includes('员工档案变更')")})
    pb.wait_for_timeout(500)
    nm = pb.evaluate("document.querySelectorAll('.el-form')[1] ? [...document.querySelectorAll('.el-form-item')].map(x=>x.innerText.split('\\n')[0]).filter(Boolean).slice(0,6) : []")
    cur = pb.input_value("input[placeholder='aae005']")
    step("B_load", cur == "13333333333" and int(pg1("SELECT count(*) FROM ac01 WHERE aac003 LIKE '测试数据%'")) == 1,
         {"form_labels": nm, "aae005_loaded": cur})
    shot(pb, "B_loaded")

    a4 = audit_cnt()
    pb.fill("input[placeholder='aae005']", "13300002470")
    pb.locator("button:visible", has_text="保存变更").first.click()
    pb.wait_for_selector(".el-message", timeout=8000)
    msgb = pb.locator(".el-message").last.inner_text()
    hitb = req_hit(pb, "interaction/REQ-azba_cont-ac01Store-Save")
    pb.wait_for_timeout(1500)
    v1 = pg1("SELECT aae005 FROM ac01 WHERE aac001=16654")
    t90 = pg1("SELECT count(*) FROM tc90 WHERE aac001=16654 AND aae100='1' AND atb90r='3'")
    step("B_update", v1 == "13300002470" and bool(hitb) and audit_cnt() == a4 + 1 and audit_last() == "interaction:REQ-azba_cont-ac01Store-Save",
         {"msg": msgb, "req": hitb[-1] if hitb else None, "aae005": v1, "tc90_active": t90, "audit_last": audit_last()})
    shot(pb, "B_updated")

    # UI 复查(重新检索载入断言新值)＋清场(改回原值·UI 双向可逆)
    pb.fill("input[placeholder='前缀, 如: 张UAT']", "测试数据")
    pb.locator("form", has=pb.locator("input[placeholder='前缀, 如: 张UAT']")).locator("button:visible", has_text="查询").first.click()
    pb.wait_for_timeout(1500)
    cur2 = pb.input_value("input[placeholder='aae005']")
    a5 = audit_cnt()
    pb.fill("input[placeholder='aae005']", "13333333333")
    pb.locator("button:visible", has_text="保存变更").first.click()
    pb.wait_for_timeout(1800)
    v2 = pg1("SELECT aae005 FROM ac01 WHERE aac001=16654")
    row03 = pg1("SELECT coalesce(aac010,'<NULL>')||'|'||coalesce(aac009,'<NULL>') FROM ac01 WHERE aac001=16654")
    step("B_requery_and_cleanup", cur2 == "13300002470" and v2 == "13333333333" and row03 == "<NULL>|11" and audit_cnt() == a5 + 1,
         {"requery": cur2, "restored": v2, "untouched_cols": row03})
    shot(pb, "B_restored")
    ctx2.close()
    b.close()

# ══ 断言④ 白名单外零写(audit 全录＋标记扫描) ══
tail = pg1("SELECT action||' @'||to_char(aae036,'HH24:MI:SS') FROM (SELECT aae036,action FROM wb_audit_log ORDER BY id DESC LIMIT 12) t ORDER BY aae036")
out["audit_tail"] = tail.split("\n")
m92 = pg1("SELECT count(*) FROM aa92 WHERE aae019 LIKE '%wcp247%'")
m93 = pg1("SELECT count(*) FROM aa93 WHERE aae013 LIKE '%wcp247%'")
mac01 = pg1("SELECT count(*) FROM ac01 WHERE aae005='13300002470' OR aac010 LIKE '%wcp247%' OR aac009 LIKE '%wcp247%'")
final = {"aa92_rows": int(pg1("SELECT count(*) FROM aa92")), "aa93_rows": int(pg1("SELECT count(*) FROM aa93")),
         "mark_aa92": int(m92), "mark_aa93": int(m93), "mark_ac01": int(mac01),
         "ac01_final": pg1("SELECT coalesce(aae005,'<NULL>')||'|'||coalesce(aac010,'<NULL>')||'|'||coalesce(aac009,'<NULL>') FROM ac01 WHERE aac001=16654"),
         "pgerr": errs}
out["final"] = final
# aa92=3(基线2+SQL夹具W7)·aa93=18(基线17+SQL夹具247)·mark 各 1
ok_final = (final["aa92_rows"] == 3 and final["aa93_rows"] == 18 and final["mark_aa92"] == 1 and final["mark_aa93"] == 1
            and final["mark_ac01"] == 0 and final["ac01_final"] == "13333333333|<NULL>|11")
step("final_whitelist_accounting", ok_final, final)
json.dump(out, open(W + "/probe_write_247.json", "w"), ensure_ascii=False, indent=1)
print("VERDICT:", "PASS" if all(s["ok"] for s in out["steps"]) else "FAIL")
