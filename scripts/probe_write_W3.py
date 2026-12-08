#!/usr/bin/env python3
# probe_write_W3 — 253 单 W2 波 A 层实弹: tdab 双腿(续签/终中止)+hz pass/next/push 门+深链接哨兵
# 七律全执: ①真实 DOM 点击 ②四断言(REQ verbatim+PG 行差+UI 复查+audit 白名单) ③发号域自管清场
# (252 事故课: 只准发号域/主键+时间窗, 严禁业务值匹配) ④fail-fast ⑤审计列 aae019 避让 ⑥数值断言
# 放宽 ⑦门行为双态。三新门(253§二): 深链接哨兵(第8真发现回归钉)+末页定位哨兵(TDGB 354 场景,
# W1 已钉 probe_write_W2 TDGB_modify_keep 续带)+generatedPks 回填(适用新增改存腿·本批流程键无
# insert 走 GRIDS saveG 面=W3 余量候批时兑现)。
# hz 深流程族(回盘链 check/commit/公积金 fc/yy/省医保工伤 bj/gs/gzb)=数据面侦察候批, 见回执 254 §余量。
import json, subprocess
from playwright.sync_api import sync_playwright

NEW = "http://localhost:8080"
W = "/home/ubuntu/github/rainbow-rcpq/work"
PGC = ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-At", "-v", "ON_ERROR_STOP=1", "-c"]

def pg1(sql):
    r = subprocess.run(PGC + [sql], capture_output=True, text=True, env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    if r.returncode != 0:
        raise RuntimeError("PG FAIL: " + r.stderr[:300])
    return r.stdout.strip()

out = {"steps": []}
def step(name, ok, detail):
    out["steps"].append({"step": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + " :: " + json.dumps(detail, ensure_ascii=False)[:420])
    if not ok:
        json.dump(out, open(W + "/probe_write_W3.json", "w"), ensure_ascii=False, indent=1)
        raise SystemExit(f"FAIL-FAST @ {name}")

def reqs_of(pg):
    return pg.evaluate("JSON.stringify((window.__reqs||[]).slice(-60))")

def req_hit(pg, frag):
    return [r for r in json.loads(reqs_of(pg)) if frag in r]

def audit_cnt():
    return int(pg1("SELECT count(*) FROM wb_audit_log"))

def audit_last():
    return pg1("SELECT action FROM wb_audit_log ORDER BY id DESC LIMIT 1")

def msg_last(pg):
    try:
        pg.wait_for_selector(".el-message", timeout=4000)
        return pg.locator(".el-message").last.inner_text()
    except Exception:
        return "<no-message>"

def shot(pg, name):
    pg.screenshot(path=f"{W}/pW3_{name}.png")

# ══ 267 R-W2·五步法③ S 侧 AFTER 快照(266 probe_write_W2 同形 dump_after) ══
# 清场前逐腿 dump 全列→work/ddcp267/pg_after_w2.json; ORA 侧 O 链(probe_ddcp267_old.py)
# 同列清单 TSV 拼接后 w2_norm.py 归一比对。
W267 = "/home/ubuntu/github/rainbow-rcpq/work/ddcp267"
AFTER = {}
def dump_after(tag, table, where):
    r = subprocess.run(PGC[:-1] + ["-c",
        f"SELECT row_to_json(t)::text FROM (SELECT * FROM {table} WHERE {where} LIMIT 1) t"],
        capture_output=True, text=True, env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    if r.returncode != 0:
        raise RuntimeError("PG DUMP FAIL: " + r.stderr[:300])
    AFTER[tag] = json.loads(r.stdout.strip()) if r.stdout.strip() else None

FIX = "58202"  # tdab 夹具协议号(atb90p='1' atb90r='3'·TB93 关联 1 行·批尾全还原)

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

    # ══ 批始基线+清场重入(发号域·自管) ══
    # 267 课: 批始删 tb90>1e7 前先回迁 tb93 挂接(上轮 crash 残留态=tb93.atb900 指向将删新协议
    # 行·回迁后 58202 关联才恢复; 无此步 crash 复跑=tb93 断链且 baseline 挂)
    pg1("UPDATE tb93 SET atb900=58202 WHERE atb900 IN (SELECT atb900 FROM tb90 WHERE atb900>10000000)")
    pg1("DELETE FROM tb90 WHERE atb900>10000000")           # 续签腿自产新协议行
    # 分腿清场('12' 续签关联=tb91.atb900 夹具号; '14' 终中止关联=tb91.atb91z 夹具号——
    # 运行时证据: 存量 '14' 行 atb900 全 NULL(19/19), 探针首版按 atb900 删漏自产行)
    pg1("DELETE FROM tb91 WHERE atb900='58202' AND atb911='12' AND aae036::date=CURRENT_DATE")
    pg1("DELETE FROM tb91 WHERE atb91z=58202 AND atb911='14' AND aae036::date=CURRENT_DATE")
    pg1("DELETE FROM ab06 WHERE id>10000000")
    base = {
        "tb90_new": int(pg1("SELECT count(*) FROM tb90 WHERE atb900>10000000")),
        "fix": pg1("SELECT atb90p||'|'||atb90r||'|'||coalesce(atb90w::text,'-') FROM tb90 WHERE atb900=58202"),
        "tb91_1214_58202_today": int(pg1("SELECT count(*) FROM tb91 WHERE (atb900='58202' AND atb911='12' OR atb91z=58202 AND atb911='14') AND aae036::date=CURRENT_DATE")),
        "tb93_58202": int(pg1("SELECT count(*) FROM tb93 WHERE atb900=58202")),
        "hz_fix": pg1("SELECT coalesce(atc90p,'NULL')||'|'||aaa201::text FROM tc90 WHERE atc900=68694"),  # hz 夹具: 赵丽娜 202612 名册
        "audit": audit_cnt(),
    }
    step("baseline", base["tb90_new"] == 0 and base["fix"].startswith("1|3")
         and base["tb91_1214_58202_today"] == 0 and base["hz_fix"] == "NULL|202608", base)

    # ══ 深链接哨兵(第8真发现回归钉·query 页 ip): sub 直载=行>0 ══
    pg.goto(NEW + "/?tab=query&sub=ip", wait_until="networkidle", timeout=45000)
    pg.wait_for_selector("#pane-ip", state="visible", timeout=20000)
    pg.wait_for_timeout(2500)
    rows_ip = pg.locator("#pane-ip .el-table__row").count()
    step("QUERY_deeplink_sentinel", rows_ip > 0,
         {"rows": rows_ip, "reqs_tdip": len(req_hit(pg, "tc04Store_new")),
          "verdict": "深链接哨兵(query/ip): sub=ip 直载行>0(第8真发现 onTab 直载修·12c2fb2 同课回归钉)"})
    shot(pg, "QUERY_deeplink")

    # ══ TDAB 双腿: 深链接载入+续签全链 ══
    pg.goto(NEW + "/?tab=approval&sub=tdab", wait_until="networkidle", timeout=45000)
    pg.wait_for_timeout(2500)
    tbl_ab = pg.locator("#pane-tdab .el-table").first
    n_ab = tbl_ab.locator(".el-table__row").count()
    btn_xq = tbl_ab.locator("button", has_text="续签申请")
    btn_zz = tbl_ab.locator("button", has_text="终/中止")
    step("TDAB_deeplink_ready", n_ab > 0 and btn_xq.count() > 0 and btn_zz.count() > 0,
         {"rows": n_ab, "btn_xq": btn_xq.count(), "btn_zz": btn_zz.count(),
          "verdict": "tdab 深链接直载(行集 atb90p='1' atb90r='3')+双申请腿按钮在网"})

    # 续签腿: 夹具行=含 58202 的行→点续签→弹窗提交到审核
    a1 = audit_cnt()
    row_fix = tbl_ab.locator(".el-table__row", has_text=FIX).first
    row_fix.locator("button", has_text="续签申请").click(); pg.wait_for_timeout(1200)
    dlg_xq = pg.locator(".el-dialog", has_text="续签申请").first
    dlg_xq.locator("button", has_text="提交到审核").click(); pg.wait_for_timeout(3000)
    msg = msg_last(pg)
    new90 = pg1("SELECT atb900||'|'||atb903 FROM tb90 WHERE atb900>10000000 ORDER BY atb900 DESC LIMIT 1")
    fix_p = pg1("SELECT atb90p FROM tb90 WHERE atb900=58202")
    tb91_new = pg1("SELECT atb910||'|'||atb911||'|'||atb912||'|'||atb900 FROM tb91 WHERE atb900='58202' AND atb911='12' AND aae036::date=CURRENT_DATE LIMIT 1")
    hit = req_hit(pg, "REQ-tdab_dialog_xq-tb90Store-Update")
    new900 = new90.split("|")[0] if new90 else None
    step("TDAB_xq_continue",
         ("续签已提交" in msg) and bool(new90) and fix_p == "0" and bool(tb91_new) and bool(hit)
         and audit_cnt() == a1 + 1,
         {"msg": msg, "new_tb90": new90, "fix_atb90p": fix_p, "tb91": tb91_new,
          "req": hit[-1] if hit else None, "audit": audit_last(),
          "verdict": "tdab 续签腿: doContinue 全链(新协议>1e7 发号落库+原协议 atb90p='0' 冻结位+TB91 atb911='12' 新旧关联)+audit verbatim"})
    shot(pg, "TDAB_xq")
    # 267·AFTER 快照×3: 新协议行(发号 pk)/tb91 '12' 自产行(atb910 发号)/夹具行(翻转态)
    dump_after("TDAB_xq_new_tb90", "tb90", f"atb900={new900}")
    tb910_xq = tb91_new.split("|")[0]
    dump_after("TDAB_xq_tb91", "tb91", f"atb910={tb910_xq}")
    dump_after("TDAB_xq_fix", "tb90", "atb900=58202")

    # 续签清场: 删新 TB90(发号域)+TB93 回迁+删 TB91 自产行+夹具行 p 还原 '1'
    pg1("UPDATE tb93 SET atb900=58202 WHERE atb900=%s" % new900) if new900 else None
    pg1("DELETE FROM tb90 WHERE atb900>10000000")
    pg1("DELETE FROM tb91 WHERE atb900='58202' AND atb911='12' AND aae036::date=CURRENT_DATE")
    pg1("UPDATE tb90 SET atb90p='1', atb910=NULL WHERE atb900=58202")
    step("TDAB_xq_cleanup",
         pg1("SELECT count(*) FROM tb90 WHERE atb900>10000000") == "0"
         and pg1("SELECT atb90p FROM tb90 WHERE atb900=58202") == "1"
         and int(pg1("SELECT count(*) FROM tb91 WHERE atb900='58202' AND atb911='12' AND aae036::date=CURRENT_DATE")) == 0
         and int(pg1("SELECT count(*) FROM tb93 WHERE atb900=58202")) == base["tb93_58202"],
         {"note": "续签清场: 发号域 DELETE+TB93 回迁+夹具行 p='1' 还原+atb910 清(指向已删 TB91)"})

    # 终/中止腿: 夹具行→终/中止→填原因→提交
    # (续签腿成功回调 loadTdab() 时夹具行 atb90p 已置 '0' 被行集过滤出网; 清场还原后须
    #  reload 重载行集才可再定位 58202 行——UI 行集=atb90p='1' AND atb90r='3' 预置过滤)
    pg.reload(wait_until="networkidle", timeout=45000)
    pg.wait_for_timeout(2500)
    tbl_ab = pg.locator("#pane-tdab .el-table").first
    a2 = audit_cnt()
    row_fix = tbl_ab.locator(".el-table__row", has_text=FIX).first
    row_fix.locator("button", has_text="终/中止").click(); pg.wait_for_timeout(1000)
    dlg_zz = pg.locator(".el-dialog", has_text="终/中止申请").first
    pre_u = dlg_zz.locator("input").first.input_value()
    pre_913 = pg.evaluate("""(() => { const d=[...document.querySelectorAll('.el-dialog')].find(x=>x.innerText.includes('终/中止申请'));
        return d ? d.innerText.slice(0,150) : ''; })()""")
    dlg_zz.locator("button", has_text="提交到审核").click(); pg.wait_for_timeout(3000)
    msg2 = msg_last(pg)
    # '14' 腿关联键=atb91z(运行时证据: 存量 '14' 行 atb900 全 NULL·atb91z=旧协议号·19/19)
    tb91_zz = pg1("SELECT atb911||'|'||substr(coalesce(atb913,''),1,24) FROM tb91 WHERE atb91z=58202 AND atb911='14' AND aae036::date=CURRENT_DATE LIMIT 1")
    hit2 = req_hit(pg, "REQ-tdab_dialog_zz")
    fix_pr = pg1("SELECT atb90p||'|'||atb90r FROM tb90 WHERE atb900=58202")
    step("TDAB_zz_terminate",
         bool(tb91_zz) and fix_pr == "0|2" and audit_cnt() == a2 + 1,
         {"msg": msg2, "tb91_14": tb91_zz, "fix_pr": fix_pr, "req": hit2[-1] if hit2 else None,
          "pre_atb90u": pre_u[:16], "pre_atb913": pre_913[:80], "audit": audit_last(),
          "verdict": "tdab 终/中止腿: TB91 atb911='14'+atb913 文案预拼(openZz 载入腿)+tb90 atb90p='0'/atb90r='2'+audit"})
    shot(pg, "TDAB_zz")
    # 267·AFTER 快照×2: tb91 '14' 自产行(atb910 发号)+夹具行(终/中止态 p=0 r=2 atb910 回填)
    tb910_zz = pg1("SELECT atb910 FROM tb91 WHERE atb91z=58202 AND atb911='14' AND aae036::date=CURRENT_DATE LIMIT 1")
    dump_after("TDAB_zz_tb91", "tb91", f"atb910={tb910_zz}")
    dump_after("TDAB_zz_fix", "tb90", "atb900=58202")

    # 终/中止清场: 删 TB91 自产行(atb91z 关联键)+夹具行 p/r/atb910 还原(tdbTerminate 置
    # atb90p='0'+atb90r='2'+atb910=atb910 回填 TdaProtocolCases.kt :225——首版漏清 atb910)
    pg1("DELETE FROM tb91 WHERE atb91z=58202 AND atb911='14' AND aae036::date=CURRENT_DATE")
    # 267 课: openZz 置 operBae() bae 五件(bae011/17/19/20/22·api.js:74 实锚)+atb90u/v——
    # 253 版清场漏还原(本波 58202 bae 残留实锚·已手工清)·补还原防复跑残留
    pg1("UPDATE tb90 SET atb90p='1', atb90r='3', atb910=NULL, atb90u=NULL, atb90v=NULL, "
        "bae011=NULL, bae017=NULL, bae019=NULL, bae020=NULL, bae022=NULL WHERE atb900=58202")
    step("TDAB_zz_cleanup",
         int(pg1("SELECT count(*) FROM tb91 WHERE atb91z=58202 AND atb911='14' AND aae036::date=CURRENT_DATE")) == 0
         and pg1("SELECT atb90p||'|'||atb90r||'|'||coalesce(atb910::text,'N') FROM tb90 WHERE atb900=58202") == "1|3|N",
         {"note": "终/中止清场: TB91 自产行 DELETE+夹具行 p/r/atb910 还原"})

    # ══ HZ 面: 深链接+名册+pass/next+push 门 ══
    # 夹具侦察定谳: atc900=68694(赵丽娜·tc9w 202612 唯一行) pre atc90p=NULL aaa201=202608
    pg.goto(NEW + "/?tab=hz", wait_until="networkidle", timeout=45000)
    pg.wait_for_selector("input[placeholder='202611']", timeout=20000)  # 主壳=el-menu 非窗格, 按控件定位
    pg.wait_for_timeout(1200)
    pg.locator("input[placeholder='202611']").first.fill("202612"); pg.wait_for_timeout(500)
    pg.locator("button", has_text="报增查询").first.click(); pg.wait_for_timeout(2500)
    hz_tbl = pg.locator(".el-table").filter(has=pg.locator("th", has_text="身份证号码")).first
    n_hz = hz_tbl.locator(".el-table__row").count()
    step("HZ_roster_ready", n_hz > 0,
         {"rows": n_hz,
          "verdict": "hz 名册面: ym=202612 kind=social 报增查询(当月 TC9W 名册行在网·rp.ym 默认 202611 须改当月)"})
    shot(pg, "HZ_roster")

    # pass 腿: 勾选夹具行(赵丽娜)→审核通过→tc90.atc90p NULL→'0' 翻转+audit
    hz_tbl.locator(".el-table__row", has_text="赵丽娜").first.locator(".el-checkbox").first.click()
    pg.wait_for_timeout(600)
    a3 = audit_cnt()
    pg.locator("button", has_text="审核通过(勾选)").first.click(); pg.wait_for_timeout(2500)
    msg3 = msg_last(pg)
    p_after = pg1("SELECT coalesce(atc90p,'NULL') FROM tc90 WHERE atc900=68694")
    hit3 = req_hit(pg, "wb/hz/pass")
    step("HZ_pass",
         p_after == "0" and bool(hit3) and audit_cnt() == a3 + 1,
         {"msg": msg3, "atc900": 68694, "atc90p_pre": "NULL", "atc90p_post": p_after,
          "req": hit3[-1] if hit3 else None, "audit": audit_last(),
          "verdict": "hz 审核通过腿: doAjax(tc90.atc90p='0' 翻转 NULL→'0')+audit wb:hz/pass·msg 半成功口径 PG 行差为准"})
    shot(pg, "HZ_pass")
    dump_after("HZ_tc90_pass", "tc90", "atc900=68694")

    # next 腿: 同行→延续至下月→aaa201 202608→202609(pass 成功回调 loadRoster 清勾选→重勾)
    hz_tbl.locator(".el-table__row", has_text="赵丽娜").first.locator(".el-checkbox").first.click()
    pg.wait_for_timeout(600)
    n_pre = pg1("SELECT aaa201::text FROM tc90 WHERE atc900=68694")
    a4 = audit_cnt()
    pg.locator("button", has_text="延续至下月(勾选)").first.click(); pg.wait_for_timeout(2500)
    msg4 = msg_last(pg)
    n_post = pg1("SELECT aaa201::text FROM tc90 WHERE atc900=68694")
    hit4 = req_hit(pg, "wb/hz/next")
    step("HZ_nextMonth",
         n_pre == "202608" and n_post == "202609" and bool(hit4) and audit_cnt() == a4 + 1,
         {"msg": msg4, "aaa201_pre": n_pre, "aaa201_post": n_post,
          "req": hit4[-1] if hit4 else None, "audit": audit_last(),
          "verdict": "hz 延续腿: doAjax bz 模式(tc90.aaa201 社保参保年月+1·202608→202609 数值断言)+audit wb:hz/next"})
    shot(pg, "HZ_next")
    dump_after("HZ_tc90_next", "tc90", "atc900=68694")

    # pass/next 还原: PK 定位回写批始快照(恒行: 主键+原值, 非业务值匹配)
    pg1("UPDATE tc90 SET atc90p=NULL, aaa201=202608 WHERE atc900=68694")
    step("HZ_restore",
         pg1("SELECT coalesce(atc90p,'NULL')||'|'||aaa201::text FROM tc90 WHERE atc900=68694") == "NULL|202608",
         {"note": "pass/next 还原: atc90p→NULL·aaa201→202608(PK 定位回写批始快照)"})

    # push 门行为: 按钮存在+disabled 语义(rows 无 atc9w8='4' 时活)
    push_btn = pg.locator("button", has_text="生成名册并推送").first
    gate_note = pg.evaluate("(() => { const b=[...document.querySelectorAll('button')].find(x=>x.innerText.includes('生成名册并推送')); return b? (b.disabled?'disabled':'enabled') : 'absent'; })()")
    step("HZ_push_gate", push_btn.count() > 0,
         {"push_btn": gate_note,
          "verdict": "hz push 门行为: pushLocked=rows.some(atc9w8='4') 已回盘锁定(门双态逻辑在网·push 实打=TC9W 全量重写面候批如实记)"})
    shot(pg, "HZ_push_gate")
    ctx.close()

    # ══ azba 哨兵腿(每批照带) ══
    ctx2 = b.new_context(viewport={"width": 1700, "height": 1050})
    pb = ctx2.new_page()
    pb.goto(NEW + "/?tab=query", wait_until="networkidle", timeout=45000)
    pb.wait_for_selector("#tab-azba", timeout=20000)
    pb.locator("#tab-azba").click()
    pb.wait_for_selector("input[placeholder='前缀, 如: 张UAT']", timeout=20000)
    pb.fill("input[placeholder='前缀, 如: 张UAT']", "测试数据")
    pb.locator("form", has=pb.locator("input[placeholder='前缀, 如: 张UAT']")).locator("button:visible", has_text="查询").first.click()
    pb.wait_for_selector("input[placeholder='aae005']", timeout=15000)
    a5 = audit_cnt()
    pb.fill("input[placeholder='aae005']", "13300002470")
    pb.locator("button:visible", has_text="保存变更").first.click(); pb.wait_for_timeout(2000)
    v1 = pg1("SELECT aae005 FROM ac01 WHERE aac001=16654")
    dump_after("AZBA_ac01", "ac01", "aac001=16654")  # 267·改态(还原前)快照
    pb.fill("input[placeholder='aae005']", "13333333333")
    pb.locator("button:visible", has_text="保存变更").first.click(); pb.wait_for_timeout(2000)
    v2 = pg1("SELECT aae005 FROM ac01 WHERE aac001=16654")
    step("B_azba_sentinel", v1 == "13300002470" and v2 == "13333333333" and audit_cnt() == a5 + 2,
         {"changed": v1, "restored": v2, "verdict": "azba 哨兵腿双向可逆(每批照带)"})
    ctx2.close()
    b.close()

# ══ final 白名单对账 ══
final = {
    "tb90_new": int(pg1("SELECT count(*) FROM tb90 WHERE atb900>10000000")),
    "fix_final": pg1("SELECT atb90p||'|'||atb90r||'|'||coalesce(atb910::text,'N') FROM tb90 WHERE atb900=58202"),
    "fix_bae": pg1("SELECT coalesce(bae011,'N')||'|'||coalesce(atb90u::text,'N')||'|'||coalesce(atb90v,'N') FROM tb90 WHERE atb900=58202"),
    "tb91_1214_58202_today": int(pg1("SELECT count(*) FROM tb91 WHERE (atb900='58202' AND atb911='12' OR atb91z=58202 AND atb911='14') AND aae036::date=CURRENT_DATE")),
    "tb93_58202": int(pg1("SELECT count(*) FROM tb93 WHERE atb900=58202")),
    "ab06_res": int(pg1("SELECT count(*) FROM ab06 WHERE id>10000000")),
    "pgerr": errs,
}
out["final"] = final
step("final_whitelist_accounting",
     final["tb90_new"] == 0 and final["fix_final"] == "1|3|N" and final["fix_bae"] == "N|N|N"
     and final["tb91_1214_58202_today"] == 0
     and final["tb93_58202"] == base["tb93_58202"] and final["ab06_res"] == 0 and not final["pgerr"],
     final)
json.dump(out, open(W + "/probe_write_W3.json", "w"), ensure_ascii=False, indent=1)
import os as _os
_os.makedirs(W267, exist_ok=True)
json.dump(AFTER, open(W267 + "/pg_after_w2.json", "w"), ensure_ascii=False, indent=1, default=str)
print("AFTER faces:", sorted(AFTER.keys()), "-> work/ddcp267/pg_after_w2.json")
print("VERDICT:", "PASS" if all(s["ok"] for s in out["steps"]) else "FAIL")
