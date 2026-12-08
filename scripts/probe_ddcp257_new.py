#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe_ddcp257_new.py — 257 两库对拍·新侧(8080)真点(五步法②新侧半)
键② tddx: 计算腿(重新计算补偿金按钮·PRC_计算补偿金)+修改腿(行选→表单 atd043 21060→21061→保存)
键① tdab: 续签腿(行内续签申请→提交到审核→doContinue 全链)
恒行: 批始重入(发号域/标记键, W3 先例)·真实 UI 点击·REQ verbatim 落盘(__caps 包裹 WB.api)
幂等: 复跑=S00 先清自产物再重做; 终态保留(AFTER 快照供对拍, 双侧清场在对拍后统一)
前提: fixtures_v2_twin 五表夹具两侧已插且自对拍 PASS(BEFORE 对在盘 work/ddcp257/fixtures-v2-r2)
输出: work/ddcp257/new_side_realpoint.json (steps+caps REQ verbatim)"""
import io, json, subprocess, sys
from playwright.sync_api import sync_playwright

NEW = "http://localhost:8080"
W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp257"
FIX90, FIX930, FIX940, FIX941, FIX050 = 90000020, 90000030, 90000040, 90000041, 90000050
PGC = ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-At",
       "-v", "ON_ERROR_STOP=1", "-c"]

def pg1(sql):
    r = subprocess.run(PGC + [sql], capture_output=True, text=True,
                       env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    if r.returncode != 0:
        raise RuntimeError("PG FAIL: " + r.stderr[:300])
    return r.stdout.strip()

out = {"steps": [], "caps": []}
def step(name, ok, detail):
    out["steps"].append({"step": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + " :: " + json.dumps(detail, ensure_ascii=False)[:420])
    json.dump(out, open(W + "/new_side_realpoint.json", "w"), ensure_ascii=False, indent=1)
    if not ok:
        raise SystemExit(f"FAIL-FAST @ {name}")

CAP_WRAP = """(() => { const C = window.__caps = window.__caps || [];
  const a = WB.api;
  if (a.__capped) return 'already';
  const wp = a.proc.bind(a), wi = a.interaction.bind(a);
  a.proc = function(name, body){ const p = wp(name, body);
    Promise.resolve(p).then(res => C.push({k:'proc', path:name, req:body, res:res}))
      .catch(e => C.push({k:'proc', path:name, req:body, err:String(e).slice(0,300)}));
    return p; };
  a.interaction = function(code, body){ const p = wi(code, body);
    Promise.resolve(p).then(res => C.push({k:'interaction', path:code, req:body, res:res}))
      .catch(e => C.push({k:'interaction', path:code, req:body, err:String(e).slice(0,300)}));
    return p; };
  a.__capped = true; return 'wrapped'; })()"""

def caps(pg):
    return json.loads(pg.evaluate("JSON.stringify(window.__caps||[])"))

def msg_last(pg):
    try:
        pg.wait_for_selector(".el-message", timeout=6000)
        return pg.locator(".el-message").last.inner_text()
    except Exception:
        return "<no-message>"

# ══ S00 批始重入(发号域/标记键·W3 先例 predicate) ══
pg1(f"DELETE FROM tb90 WHERE atb900 BETWEEN 10000001 AND 19999999")  # 续签腿自产新协议行(1e7 段·有界! 无上界版曾自吞 9e7 夹具)
pg1(f"DELETE FROM tb91 WHERE atb900='{FIX90}' AND atb911='12' AND aae036::date=CURRENT_DATE")
pg1(f"UPDATE tb93 SET atb900={FIX90} WHERE atb900_1={FIX90} AND atb900<>{FIX90}")  # TB93 回迁
pg1(f"UPDATE tb90 SET atb90p='1', atb910=NULL WHERE atb900={FIX90}")  # 夹具行冻结位还原
# 输入面拉平已退役(261 修复批收编·2026-12-08): R8 默认值 6 处已修(PG DDL 261_defaults_fix.sql
# +TB90 @DynamicInsert/@DynamicUpdate·修后重放 scripts/probe_261_fixcheck.py 7/7 实锚)——
# 新夹具 INSERT 自吃 DEFAULT atb90c='0', 拉平 UPDATE 不再需要; 原注记(R8 默认值缺失 6 处
# 在册缺陷候选的输入侧补齐, realpoint_after.json b_laep_note)随之关闭。
pg1(f"UPDATE td04 SET atd043=21060 WHERE atd040={FIX050}")            # 修改腿基值还原
base = {
    "tb90_fix": pg1(f"SELECT atb90p||'|'||atb90r||'|'||coalesce(atb903,'-') FROM tb90 WHERE atb900={FIX90}"),
    "tb93_fix": pg1(f"SELECT atb900||'|'||coalesce(atb900_1::text,'-') FROM tb93 WHERE atb930={FIX930}"),
    "tc90_fix": pg1(f"SELECT atb90r||'|'||aae002 FROM tc90 WHERE atc900={FIX940}"),
    "td04_fix": pg1(f"SELECT atd043||'|'||aae114||'|'||aae011 FROM td04 WHERE atd040={FIX050}"),
    "tb90_new": int(pg1("SELECT count(*) FROM tb90 WHERE atb900 BETWEEN 10000001 AND 19999999")),
    "seq_tb90": int(pg1("SELECT last_value FROM seq_tb90_atb900")),
}
step("S00_fixtures_reentry", base["tb90_fix"].startswith("1|3|") and base["tb90_fix"].endswith("2026129001")
     and base["tb93_fix"] == f"{FIX90}|{FIX90}" and base["tc90_fix"] == "5|202612"
     and base["td04_fix"].startswith("21060.00|") and base["tb90_new"] == 0,
     dict(base, verdict="五表夹具基态就位(9e7 段)+自产物清零"))

with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    ctx = b.new_context(viewport={"width": 1750, "height": 1100})
    pg = ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:150]))
    # 网络层 REQ verbatim(跨 pg.goto 导航存活 — wrapper 会被整页导航洗掉, 双轨补)
    net = []
    pg.on("request", lambda r: net.append({"url": r.url, "method": r.method, "post": r.post_data})
          if r.method == "POST" and ("/proc/" in r.url or "/interaction/" in r.url) else None)

    # ══ S01-S03 键② tddx: 计算腿+修改腿 ══
    pg.goto(NEW + "/?tab=salary&sub=tddx", wait_until="networkidle", timeout=45000)
    pg.wait_for_selector("#pane-tddx", state="visible", timeout=20000)
    pg.wait_for_timeout(2000)
    wrap = pg.evaluate(CAP_WRAP)
    pane = pg.locator("#pane-tddx")

    # S02 计算腿: 合同号+结算单元+atd049 → 重新计算补偿金
    pane.locator(".el-form-item", has_text="合同号").locator("input").fill(str(FIX940))
    pane.locator(".el-form-item", has_text="结算单元").locator(".el-select").click()
    pg.wait_for_selector(".el-select-dropdown:visible", timeout=8000)
    opt = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=str(FIX930)).first
    opt.click(); pg.wait_for_timeout(400)
    calc_btn = pane.locator("button", has_text="重新计算补偿金")
    pg.wait_for_function("() => { const b=[...document.querySelectorAll('#pane-tddx button')].find(b=>b.textContent.includes('重新计算补偿金')); return b && !b.disabled; }", timeout=8000)
    calc_btn.click()
    pc = []
    for _ in range(12):
        pg.wait_for_timeout(500)
        pc = [c for c in caps(pg) if c["k"] == "proc" and "计算补偿金" in c["path"]]
        if pc:
            break
    pg.wait_for_timeout(800)
    log_txt = pane.locator("pre.log").inner_text() if pane.locator("pre.log").count() else ""
    step("S02_TDDX_calc", bool(pc) and "补偿金计算完成" in log_txt and not errs,
         {"log": log_txt[:200], "proc_caps": len(pc), "req": pc[-1]["req"] if pc else None,
          "res": json.dumps(pc[-1].get("res", pc[-1].get("err")), ensure_ascii=False)[:260] if pc else None,
          "errs": errs[:2], "wrap": wrap})

    # S03 修改腿: 装载→100/页→跳页→选行→atd043 21061→保存
    pane.locator("button", has_text="查询").click()
    pg.wait_for_timeout(2000)
    total = int(pg1("SELECT count(*) FROM td04"))
    # 改每页行数 10→100 (wb-pager sizes el-select), 再跳末页(主键升序·90000050=max 在末页)
    pager = pane.locator(".el-pagination")
    pager.locator(".el-select").click(); pg.wait_for_timeout(500)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="100").first.click()
    pg.wait_for_timeout(1800)
    last_page = (total + 99) // 100
    pager.locator(".el-pagination__jump input").fill(str(last_page))
    pager.locator(".el-pagination__jump input").press("Enter")
    pg.wait_for_timeout(1800)
    row_fix = pane.locator(".el-table__row:visible", has_text="对拍甲").first
    row_fix.wait_for(state="visible", timeout=10000)
    row_fix.click(); pg.wait_for_timeout(800)
    # 表单: label=atd043 的输入框 21060→21061
    f043 = pane.locator(".el-form-item", has_text="atd043").locator("input")
    f043.fill("21061")
    pane.locator("button", has_text="保存").click()
    pg.wait_for_timeout(2500)
    msg3 = msg_last(pg)
    ic = [c for c in caps(pg) if c["k"] == "interaction" and c["path"].startswith("REQ-f779089b")]
    pg_row = pg1(f"SELECT atd043||'|'||atd041||'|'||aae011 FROM td04 WHERE atd040={FIX050}")
    step("S03_TDDX_modify", bool(ic) and "已保存" in msg3 and pg_row.startswith("21061.00|"),
         {"msg": msg3, "interaction_caps": len(ic),
          "req": json.dumps(ic[-1]["req"], ensure_ascii=False)[:300] if ic else None,
          "res": json.dumps(ic[-1].get("res", ic[-1].get("err")), ensure_ascii=False)[:200] if ic else None,
          "pg_row": pg_row, "errs": errs[:2]})

    # ══ S04 键① tdab 续签腿 ══
    # B 方案拉平(2026-12-08): 旧 dialog 23 必填列族由真实用户填写(旧侧 O01d 实测入库值),
    # 新 dialog 无这些输入件(能力差异) → route 拦截 REQ-tdab POST 并入 body.new=同输入;
    # atb906 新侧行已是 2027-11-30 无需补。值源=旧侧新行 atb903=2026129002 实测(Oracle)
    LAEP = {"atb907": "2028-11-30", "atb90aa": "01", "atb90ab": 10, "atb90c": "0",
            "atb90j": "0", "atb90d": "0", "atb90e": "0", "atb90f": "0",
            "atb90g": "0", "atb90h": "0", "atb90i": "0",
            "aab301": "220100000000", "aaa021": "吉林省长春市",
            "aab311": "220100000000", "aaa121": "吉林省长春市",
            "aab321": "220100000000", "aaa221": "吉林省长春市"}
    def _patch_tdab(route):
        rq = route.request
        if rq.method == "POST" and rq.post_data and "REQ-tdab" in rq.url:
            try:
                bd = json.loads(rq.post_data)
                if isinstance(bd, dict) and isinstance(bd.get("new"), dict):
                    bd["new"].update(LAEP)
                    route.continue_(url=rq.url, method=rq.method,
                                    headers=rq.headers,
                                    post_data=json.dumps(bd, ensure_ascii=False))
                    return
            except Exception:
                pass
        route.continue_()
    ctx.route("**/interaction/REQ-tdab_dialog_xq-tb90Store-Update", _patch_tdab)
    pg.goto(NEW + "/?tab=approval&sub=tdab", wait_until="networkidle", timeout=45000)
    pg.wait_for_selector("#pane-tdab", state="visible", timeout=20000)
    pg.wait_for_timeout(2000)
    pane_b = pg.locator("#pane-tdab")
    pager_b = pane_b.locator(".el-pagination")
    pager_b.locator(".el-select").click(); pg.wait_for_timeout(500)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text="100").first.click()
    pg.wait_for_timeout(1800)
    n_total = int(pg1("SELECT count(*) FROM tb90 WHERE atb90p='1' AND atb90r='3'"))
    last_b = (n_total + 99) // 100
    pager_b.locator(".el-pagination__jump input").fill(str(last_b))
    pager_b.locator(".el-pagination__jump input").press("Enter")
    pg.wait_for_timeout(1800)
    row_fix = pane_b.locator(".el-table__row:visible", has_text=str(FIX90)).first
    row_fix.wait_for(state="visible", timeout=10000)
    row_fix.locator("button", has_text="续签申请").click()
    pg.wait_for_timeout(1500)
    dlg = pg.locator(".el-dialog", has_text="续签申请").first
    dlg.locator("button", has_text="提交到审核").click()
    pg.wait_for_timeout(3000)
    msg4 = msg_last(pg)
    new90 = pg1("SELECT atb900||'|'||atb903||'|'||coalesce(atb90w::text,'N')||'|'||coalesce(atb910::text,'N') "
                "FROM tb90 WHERE atb900 BETWEEN 10000001 AND 19999999 ORDER BY atb900 DESC LIMIT 1")
    fix_p = pg1(f"SELECT atb90p FROM tb90 WHERE atb900={FIX90}")
    tb91_new = pg1(f"SELECT atb910||'|'||atb911||'|'||atb912||'|'||atb900 FROM tb91 "
                   f"WHERE atb900='{FIX90}' AND atb911='12' AND aae036::date=CURRENT_DATE LIMIT 1")
    tb93_mig = pg1(f"SELECT atb900||'|'||atb900_1 FROM tb93 WHERE atb930={FIX930}")
    # 续签保存 REQ verbatim(网络层): /interaction/REQ-tdab_dialog_xq-tb90Store-Update
    save_reqs = [n for n in net if n["method"] == "POST" and "REQ-tdab_dialog_xq-tb90Store-Update" in n["url"]]
    step("S04_TDAB_xq_continue", "续签已提交" in msg4 and bool(new90) and new90.split("|")[1] == "2026129002"
         and fix_p == "0" and bool(tb91_new) and tb93_mig.split("|")[0] == new90.split("|")[0]
         and tb93_mig.split("|")[1] == str(FIX90) and bool(save_reqs) and not errs,
         {"msg": msg4, "new_tb90": new90, "fix_atb90p": fix_p, "tb91_12": tb91_new,
          "tb93_migrated": tb93_mig, "b_laep": "applied:" + str(len(LAEP)) + "cols",
          "save_url": save_reqs[0]["url"] if save_reqs else None,
          "save_body": save_reqs[0]["post"][:500] if save_reqs else None,
          "errs": errs[:2]})

    out["caps"] = caps(pg)
    out["net"] = net
    json.dump(out, open(W + "/new_side_realpoint.json", "w"), ensure_ascii=False, indent=1)
    b.close()

print("NEW-SIDE REALPOINT DONE -> " + W + "/new_side_realpoint.json")
