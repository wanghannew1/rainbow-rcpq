#!/usr/bin/env python3
# probe_write_249 — 249 单修复波复验: 件1(#1 GRIDS 新增腿根修) + 件2(#2 保存后断流根修) + B 段回归
# 复验门(指导单 249 §二):
#   件1: UI 真点新增→填值(主键留空真用户流)→保存→200+PG 新行(序列发号 last_value 非 NULL)+UI 复查+audit 留痕
#        +防重复 insert 断言(保存后再保存=不插新行)
#   件2: UI 连续改存两轮不再重选行(改→存→再改→存 全通)
#   B: azba 修改腿回归(改动不波及 query.js azbaSave 通道·复用 247 形制可逆零残留)
# 四断言框架沿 247: ①REQ verbatim(__reqs) ②PG 行差/字段值(DSN in-shell) ③UI 复查 ④audit 留痕+白名单外零写
# 清场自管(249 真发现·同步 UPSERT 无删除语义 PG 独有行不被夜抹): wcp249 夹具批始重入清场+批尾 DELETE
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
        json.dump(out, open(W + "/probe_write_249.json", "w"), ensure_ascii=False, indent=1)
        raise SystemExit(f"FAIL-FAST @ {name}")

def reqs_of(pg):
    return pg.evaluate("JSON.stringify((window.__reqs||[]).slice(-40))")

def req_hit(pg, frag):
    import json as j
    return [r for r in j.loads(reqs_of(pg)) if frag in r]

def audit_cnt():
    return int(pg1("SELECT count(*) FROM wb_audit_log"))

def audit_last():
    return pg1("SELECT action FROM wb_audit_log ORDER BY id DESC LIMIT 1")

def shot(pg, name):
    pg.screenshot(path=f"{W}/p249_{name}.png")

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

    # ══ 批始基线(清场自管: DELETE wcp249 桩=aaa922=249.00 标记列·同步不抹 PG 独有行=249 真发现;
    #    新增行审计列 aae019 系 DC 回填覆盖(登录人姓名)=不可作标记, 249 探针课) ══
    pg1("DELETE FROM aa92 WHERE aaa922=249.00")
    base = {
        "aa92": int(pg1("SELECT count(*) FROM aa92")),
        "seq92_last": pg1("SELECT coalesce(last_value::text,'NULL') FROM pg_sequences WHERE sequencename='seq_aa92_aaa921'"),
        "ac01_16654": pg1("SELECT coalesce(aae005,'<NULL>')||'|'||coalesce(aac010,'<NULL>')||'|'||coalesce(aac009,'<NULL>') FROM ac01 WHERE aac001=16654"),
        "audit": audit_cnt(),
    }
    # seq92_last 仅记录(首轮复验发号已消耗·NULL 断言只适用于修复前状态)
    step("baseline", base["aa92"] == 2 and base["ac01_16654"] == "13333333333|<NULL>|11", base)

    # ══ 件1 复验: tdga AA92 新增腿(修复后正向) ══
    pg.goto(NEW + "/?tab=approval&sub=tdga", wait_until="networkidle", timeout=45000)
    pg.wait_for_selector("h4:has-text('AA92 参数项目')", timeout=20000)
    pg.wait_for_timeout(2500)
    b92 = pg.locator("h4", has_text="AA92 参数项目").first
    tbl92 = b92.locator("xpath=following-sibling::div[1]")
    form92 = b92.locator("xpath=following-sibling::form[1]")
    ins92 = form92.locator("input:visible")
    step("A92_form_ready", ins92.count() == 4, {"inputs": ins92.count()})

    # 新增: 主键留空(真用户流)→填 aaa922/aae019→保存→序列发号
    a0 = audit_cnt()
    form92.locator("button:visible", has_text="新增").first.click()
    pg.wait_for_timeout(400)
    ins92.nth(1).fill("249.00")
    ins92.nth(2).fill("wcp249")
    form92.locator("button:visible", has_text="保存").first.click()
    pg.wait_for_timeout(2500)
    msg = pg.locator(".el-message").last.inner_text()
    hit = req_hit(pg, "interaction/REQ-tdga_cont-aa92Store-Save")
    cnt = int(pg1("SELECT count(*) FROM aa92"))
    newrow = pg1("SELECT aaa921||'|'||aaa922||'|'||coalesce(aae019,'-') FROM aa92 WHERE aaa922=249.00")
    seq_last = pg1("SELECT coalesce(last_value::text,'NULL') FROM pg_sequences WHERE sequencename='seq_aa92_aaa921'")
    # form 回填复查(UI·251 勘误): saveG 差集找回后 form=新发号真行回填(pk=序列号·各列镜像 PG 行值;
    # 249 期断言「form_pk 留空+memo 留用户所填」系旧中间形态语义已勘误)。PG 侧 aae019 系 DC 审计
    # 回填覆盖=登录人姓名, 故 form_memo 断言=PG 行值镜像而非用户输入(249 探针课如实记)
    form_pk = ins92.nth(0).input_value()
    form_memo = ins92.nth(2).input_value()
    pg.wait_for_timeout(800)
    grid_has = pg.evaluate("document.querySelectorAll('.el-table__row').length>0 && [...document.querySelectorAll('.el-table__row')].some(r=>r.innerText.includes('249'))")
    new_pk = newrow.split("|")[0]
    pg_memo = newrow.split("|")[2]
    step("A92_insert_fixed",
         "已保存" in msg and "保存失败" not in msg and cnt == 3 and bool(hit) and newrow != "" and seq_last != "NULL"
         and form_pk == new_pk and form_memo == pg_memo and grid_has
         and audit_cnt() == a0 + 1 and audit_last() == "interaction:REQ-tdga_cont-aa92Store-Save",
         {"msg": msg, "req": hit[-1] if hit else None, "cnt": cnt, "newrow": newrow,
          "seq_last": seq_last, "form_pk": form_pk, "form_memo": form_memo, "grid_has_249": grid_has,
          "audit": audit_last(),
          "verdict": "件1 复验: 新增腿 200+PG 新行(aaa921 序列发号)+last 非 NULL+saveG 按后端发号 pk 回填真行值(251 第7真发现根修)+audit verbatim"})
    shot(pg, "A92_insert_fixed")

    # 防重复 insert 断言(251 勘误: 语义升级)——新增态保存后 saveG 差集找回新行回填 sel/form
    # (含真 pk)→再保存=modified 带 pk=幂等 update 同行(改 1 增 0)不插新行; 249 期断言
    # 「保存失败:修改行缺少主键」系新增态 form.pk=null 中间形态, 251 saveG 补找回后不再出现
    a1 = audit_cnt()
    form92.locator("button:visible", has_text="保存").first.click()
    pg.wait_for_timeout(2500)
    msg2 = pg.locator(".el-message").last.inner_text()
    cnt2 = int(pg1("SELECT count(*) FROM aa92"))
    step("A92_reinsert_guard",
         cnt2 == 3 and "已保存" in msg2 and "增 0" in msg2 and audit_cnt() == a1 + 1,
         {"msg": msg2, "cnt_still": cnt2,
          "verdict": "保存后再保存=幂等 update 同行不插新行(251 saveG 发号 pk 回填语义·防重复 insert 恒真)"})
    shot(pg, "A92_reinsert_guard")

    # ══ 件2 复验: 连续改存两轮不再重选行 ══
    a2 = audit_cnt()
    tbl92.locator(".el-table__row", has_text="249").first.click()
    pg.wait_for_timeout(500)
    ins92.nth(2).fill("wcp249-m1")
    form92.locator("button:visible", has_text="保存").first.click()
    pg.wait_for_timeout(2500)
    v1 = pg1("SELECT aae019 FROM aa92 WHERE aaa921=%s" % ("'"+newrow.split("|")[0]+"'"))
    # 核心断言: 不重选行(修后 saveG 回填 form+sel)——直接二次改
    ins92.nth(2).fill("wcp249-m2")
    form92.locator("button:visible", has_text="保存").first.click()
    pg.wait_for_timeout(2500)
    v2 = pg1("SELECT aae019 FROM aa92 WHERE aaa921=%s" % ("'"+newrow.split("|")[0]+"'"))
    cnt3 = int(pg1("SELECT count(*) FROM aa92"))
    form_memo2 = ins92.nth(2).input_value()
    step("A92_consecutive_edits",
         v1 == "wcp249-m1" and v2 == "wcp249-m2" and cnt3 == 3 and audit_cnt() == a2 + 2 and form_memo2 == "wcp249-m2",
         {"m1": v1, "m2": v2, "cnt": cnt3, "form_after_2nd": form_memo2, "audit_last": audit_last(),
          "verdict": "件2 复验: 改→存→再改→存 两轮全通未重选行(保存后断流根修)"})
    shot(pg, "A92_consecutive_edits")

    # 清场自管(批尾): DELETE wcp249 桩行(aaa922=249.00 标记)回基线
    pg1("DELETE FROM aa92 WHERE aaa922=249.00")
    cend = int(pg1("SELECT count(*) FROM aa92"))
    step("A92_cleanup", cend == 2, {"cnt": cend, "note": "同步不抹 PG 独有行=探针桩自管 DELETE(249 真发现)"})
    ctx.close()

    # ══ B 段回归: azba ac01 修改腿(247 形制·改动面外回归) ══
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
    a3 = audit_cnt()
    pb.fill("input[placeholder='aae005']", "13300002470")
    pb.locator("button:visible", has_text="保存变更").first.click()
    pb.wait_for_timeout(2000)
    v1b = pg1("SELECT aae005 FROM ac01 WHERE aac001=16654")
    hitb = req_hit(pb, "interaction/REQ-azba_cont-ac01Store-Save")
    pb.fill("input[placeholder='aae005']", "13333333333")
    pb.locator("button:visible", has_text="保存变更").first.click()
    pb.wait_for_timeout(2000)
    v2b = pg1("SELECT aae005 FROM ac01 WHERE aac001=16654")
    step("B_azba_regression",
         v1b == "13300002470" and v2b == "13333333333" and bool(hitb) and audit_cnt() == a3 + 2,
         {"changed": v1b, "restored": v2b, "audit_last": audit_last(),
          "verdict": "azba 修改腿回归双向可逆(改动面外零波及)"})
    shot(pb, "B_azba_regression")
    ctx2.close()
    b.close()

# ══ 断言④ 白名单外零写对账 ══
tail = pg1("SELECT action||' @'||to_char(aae036,'HH24:MI:SS') FROM (SELECT aae036,action FROM wb_audit_log ORDER BY id DESC LIMIT 10) t ORDER BY aae036")
out["audit_tail"] = tail.split("\n")
final = {"aa92_rows": int(pg1("SELECT count(*) FROM aa92")),
         "mark_aa92": int(pg1("SELECT count(*) FROM aa92 WHERE aaa922=249.00")),
         "ac01_final": pg1("SELECT coalesce(aae005,'<NULL>')||'|'||coalesce(aac010,'<NULL>')||'|'||coalesce(aac009,'<NULL>') FROM ac01 WHERE aac001=16654"),
         "pgerr": errs}
out["final"] = final
step("final_whitelist_accounting",
     final["aa92_rows"] == 2 and final["mark_aa92"] == 0 and final["ac01_final"] == "13333333333|<NULL>|11",
     final)
json.dump(out, open(W + "/probe_write_249.json", "w"), ensure_ascii=False, indent=1)
print("VERDICT:", "PASS" if all(s["ok"] for s in out["steps"]) else "FAIL")
