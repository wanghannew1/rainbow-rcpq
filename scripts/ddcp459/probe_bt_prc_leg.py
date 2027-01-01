#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe_bt_prc_leg.py — 单459 bt 花名册 PRC 过程腿挂接实弹（两段式第二段·前端接线）。
════════════════════════════════════════════════════════════════════════
申报=census.md §四四要素（458 全格采认·开工门=441 签收 read/461 :67）·后端零改动恒行：
  T1 PRC 实发断言: bt 页签点查询→POST /proc/PKG_工资发放.PRC_工资花名册前台 实发·
     载荷三参裸键名形（huamingceQiantai TdWageCases.kt :435-437 params 直取·旧
     tdbt_cont.js doQuery :49-53 paraIn [atb930,atc931,aae011] 位置参→具名等义）
     aae011=登录态 store.oper·atb930=单元下拉 fv·atc931=年月框（快捷条件 f 预填 curYm
     用户可清=旧 jsid_atc931 同）→appCode==1 才 REQ-1a2f06e2 刷网格（emplq.js load bt
     特判=旧 :54 回调内续行两段串行形等义）
  T2 重建断言: tc93_check 同键域行集随查询刷新（同键 DELETE+INSERT 全量重建·census
     :448/:449-459 游标 atb90r='3' 臂）——预置假行(marker atc937='X9')被 DELETE·
     新行 checkid=重建新耗号(相对 CK0,CK1 域·census「已抬段 1e7」断言曾与实态不符=
     B6-2 抬越式 166618 未设 1e7 地板·459 净发现已补册自愈: seq_offset.sql 补 1e7 地板
     两库已执行 166689/166620→10000001)+atc937='1' 恒形+行数=夹具 '3' 行数+
     seq_tc93_check_checkid Δ=行数+网格 DOM 行数=重建行数
  T3 失败形断言: 夹具单元预置 tc90 atb90r='2'（待审核门 :444-447 COUNT>0）→PRC
     appCode=-1·文案「该结算单元存在待审核员工信息，不符合核对条件」透出（ElMessage）
     +网格不刷新（行数维持·旧数据维持=要素3·旧 :55-59 MessageBox.alert+return 等价）
     +REQ 零跟发
  S9: 探针域清场（ab01/tb90/tb93/tc90×3/tc93_check marker 谓词）+seq Δ 对账申报+
     audit 留痕申报（/proc 成败均记·AuditLog bean）
夹具(405 课自足制·103 段显式键 1e7 域外): ab01(aab001=10300011·bae011='jiaq' 对齐
  非 leader 下拉收敛 /settle-units?zzz011)→tb90(atb900=10300012·bae_void='0')→
  tb93(atb930=10300013·atb931 marker 名)→tc90 两行 atb90r='3'(10300021/22·臂1 flag
  纯月无关)+假行 tc93_check×3(atc931=curYm 同载荷月=DELETE 才命中·atc937='X9' marker
  可辨)→U4 前插 atb90r='2' 行(10300023)待审门腿。
TZ 注(445 课): 假行 atc931=python curYm 同式 %Y%m 与 UI 预填同机同 TZ·月界当日跑探针
  有秒差跨月假挂风险(如实注·月界日勿跑)。
跑法: cd /home/ubuntu/github/rainbow-rcpq && timeout 900 python3 -u scripts/ddcp459/probe_bt_prc_leg.py [BASE] [RUN] local|ssh70 2>&1 | tee work/ddcp459/probe_bt_prc_leg_<tag>_<run>.log
  BASE 默认 http://localhost:8080 ; .70 实弹: http://172.16.0.70:18080"""
import json, re, shlex, subprocess, sys, time, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
if len(sys.argv) < 4 or sys.argv[3] not in ("local", "ssh70"):
    print("REFUSE: PGMODE 必须显式传参 local|ssh70 (testbed 互斥锁裁定③·2026-12-16)")
    print("用法: probe_bt_prc_leg.py [BASE] [RUN] local|ssh70")
    sys.exit(4)
PGMODE = sys.argv[3]
DSN = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
SSH = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "vodserver@172.16.0.70"]
MARK = "探针459bt"
PROC = "PKG_工资发放.PRC_工资花名册前台"
AAB001, ATB900, ATB930 = 10300011, 10300012, 10300013
U31, U32, U33 = 10300021, 10300022, 10300023   # tc90 '3'×2 + '2'×1
CK31, CK32, CK33 = 10300031, 10300032, 10300033  # tc93_check 假行
YM = time.strftime("%Y%m")                      # 载荷月=UI 预填 curYm 同式同机
REQ_BT = "REQ-1a2f06e2d2ee47e1a17556dac89dc466"
NP, NF = 0, 0
iurls, posts_all, proc_posts, errs, badresp = [], [], [], [], []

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

def sq(seq):
    v = sql(f"SELECT last_value FROM {seq}")
    return int(v) if v and v != "NULL" else 0

def copy_row(table, src_where, overrides):
    cols = sql(f"SELECT column_name FROM information_schema.columns "
               f"WHERE table_schema='public' AND table_name='{table}' ORDER BY ordinal_position").splitlines()
    serial = set(sql(f"SELECT column_name FROM information_schema.columns WHERE table_schema='public' "
                     f"AND table_name='{table}' AND column_default LIKE '%nextval%'").splitlines())
    ins = [c for c in cols if c not in serial]
    sel = [overrides.get(c, c) for c in ins]
    sql(f"INSERT INTO {table} ({','.join(ins)}) SELECT {','.join(sel)} FROM {table} WHERE {src_where}")

def cleanup():
    sql(f"DELETE FROM tc93_check WHERE atb930={ATB930}")  # 整域清(r5 课: 重建行 atc937='1'+seq 键非 marker 谓词可命中)
    sql(f"DELETE FROM tc90 WHERE atc900 IN ({U31},{U32},{U33}) OR atb930={ATB930}")
    sql(f"DELETE FROM tb93 WHERE atb930={ATB930}")
    sql(f"DELETE FROM tb90 WHERE atb900={ATB900}")
    sql(f"DELETE FROM ab01 WHERE aab001={AAB001}")

def audit_cnt():
    return int(sql(f"SELECT count(1) FROM wb_audit_log WHERE action='proc:{PROC}' AND id>{A0}"))

# ── S0 前提 ────────────────────────────────────────
cleanup()
A0 = int(sql("SELECT coalesce(max(id),0) FROM wb_audit_log"))
pre = sql(f"SELECT (SELECT count(1) FROM sys_org_user_unit WHERE aae011='jiaq')"
          f"||'/'||(SELECT count(1) FROM ab01)"
          f"||'/'||(SELECT count(1) FROM tb90)"
          f"||'/'||(SELECT count(1) FROM tb93)"
          f"||'/'||(SELECT count(1) FROM tc90)"
          f"||'/'||(SELECT count(1) FROM ab01 WHERE aab001={AAB001})"
          f"||'/'||(SELECT count(1) FROM tb90 WHERE atb900={ATB900})"
          f"||'/'||(SELECT count(1) FROM tb93 WHERE atb930={ATB930})"
          f"||'/'||(SELECT count(1) FROM tc90 WHERE atc900 IN ({U31},{U32},{U33}))"
          f"||'/'||(SELECT count(1) FROM tc93_check WHERE atb930={ATB930})")
p = pre.split("/")
rec_ok = (p[0] == "1" and int(p[1]) >= 1 and int(p[2]) >= 1 and int(p[3]) >= 1 and int(p[4]) >= 1
          and p[5] == "0" and p[6] == "0" and p[7] == "0" and p[8] == "0" and p[9] == "0")
chk("S0 前提: jiaq=1·ab01/tb90/tb93/tc90 源行≥1·103 段零占用", rec_ok, f"前置={pre}")
CK0 = sq("seq_tc93_check_checkid")
CK1 = CK0  # 异常路径兜底(U3 未达时 S9 打印不 NameError)

# ── 夹具自插 ────────────────────────────────────────
copy_row("ab01", "aab001=(SELECT min(aab001) FROM ab01)",
         {"aab001": str(AAB001), "bae011": "'jiaq'", "aab004": f"'{MARK}'"})
copy_row("tb90", "atb900=(SELECT min(atb900) FROM tb90)",
         {"atb900": str(ATB900), "aab001": str(AAB001), "bae_void": "'0'"})
copy_row("tb93", "atb930=(SELECT min(atb930) FROM tb93)",
         {"atb930": str(ATB930), "atb900": str(ATB900), "atb931": f"'{MARK}单元'"})
for u in (U31, U32):
    copy_row("tc90", "atc900=(SELECT min(atc900) FROM tc90)",
             {"atc900": str(u), "atb930": str(ATB930), "atb90r": "'3'",
              "aae002": "202511"})  # 游标全局 AND aae002<=月(TdWageCases :453)·aae002=yyyymm 真形(r4 课: 240101=2401 年形>202612 数值——现库域 200503..212105·用 202511=2025.11 恒中)
for c in (CK31, CK32, CK33):
    copy_row("tc93_check", "checkid=(SELECT min(checkid) FROM tc93_check)",
             {"checkid": str(c), "atb930": str(ATB930), "atc931": f"'{YM}'::numeric",
              "atc937": "'X9'", "atb90r": "'X'"})
fx = sql(f"SELECT (SELECT count(1) FROM v_ab01_tb90_tb93 WHERE atb930={ATB930})"
         f"||'/'||(SELECT count(1) FROM tc90 WHERE atb930={ATB930} AND atb90r='3')"
         f"||'/'||(SELECT count(1) FROM tc93_check WHERE atb930={ATB930})")
chk("F1 夹具: 视图单元门 1·tc90 '3' 行=2·假行=3", fx == "1/2/3", f"fx={fx}")

try:
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--no-sandbox"])
        pg = browser.new_page()
        __import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单591: 登录腿补齐(585 改④ bpage 形·battery433 sweep 残余 11 成员收口·凭据 env RCPQ575_PW fail-fast 零落盘)
        bauth.bpage(pg, BASE)  # 单591: 登录腿(context 注 cookie·守卫开罐形)
        pg.on("request", lambda r: (iurls.append(r.url) if r.method == "GET" else None,
                                    posts_all.append(r.url) if r.method == "POST" else None,
                                    proc_posts.append((r.url, r.post_data)) if
                                    "/proc/" + urllib.parse.quote(PROC) in r.url else None))
        pg.on("response", lambda r: (errs.append(f"{r.status} {r.url}") if r.status >= 400 else None,
                                     proc_posts.append((r.url, "RESP:" + str(r.status)))))
        # ── U1 深链挂载 ────────────────────────────────
        pg.goto(BASE + "/?tab=emplq&sub=bt", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(2500)
        chk("U1 bt 页签挂载: 网格容器+查询按钮在",
            pg.locator("button", has_text="查询").count() >= 1
            and pg.locator(".el-table").count() >= 1)
        # 单元下拉选夹具单元（EP select：结算单元 form-item 作用域——.el-select first=header 经办人切换器 r1 课）
        unit_sel = pg.locator(".el-form-item", has_text="结算单元").locator(".el-select").first
        unit_sel.click()
        pg.wait_for_timeout(1500)  # loadUnits 异步装载(settle-units 视图基查)
        opt = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item",
                         has_text=f"{MARK}单元")
        chk("U2a 下拉收敛: 夹具单元选项现(zzz011=jiaq 视图基查)", opt.count() == 1,
            f"cnt={opt.count()}")
        opt.first.click()
        pg.wait_for_timeout(500)
        # ── U2/T1 PRC 实发+REQ 跟发 ────────────────────
        proc_posts.clear()
        pg.locator("button", has_text="查询").first.click()
        deadline = time.time() + 60
        while time.time() < deadline:
            body = next((d for u, d in proc_posts if d and d != "RESP" and not str(d).startswith("RESP")
                         and d.strip().startswith("{")), None)
            resp_ok = any(str(d).startswith("RESP:2") for _, d in proc_posts)
            if body and resp_ok:
                break
            pg.wait_for_timeout(500)
        chk("T1a PRC 实发: POST /proc/PKG_工资发放.PRC_工资花名册前台 1 次",
            sum(1 for u, d in proc_posts if d and not str(d).startswith("RESP")
                and d.strip().startswith("{")) == 1,
            f"posts={proc_posts[:4]}")
        try:
            b = json.loads(body or "{}")
        except Exception:
            b = {}
        chk("T1b 载荷三参裸键名: aae011 非空+atb930=10300013+atc931=curYm",
            str(b.get("aae011") or "") != "" and str(b.get("atb930")) == str(ATB930)
            and str(b.get("atc931")) == YM, f"body={body}")
        chk("T1c REQ-1a2f06e2 跟发(appCode==1 才刷网格)",
            any(REQ_BT in u for u in iurls), "iurls 无 REQ_BT")
        # ── U3/T2 重建断言 ────────────────────────────
        pg.wait_for_timeout(2000)
        rows = sql(f"SELECT count(1)||'/'||coalesce(min(checkid),0)||'/'||coalesce(string_agg(DISTINCT atc937, '|'),'-')"
                   f"||'/'||coalesce(max(atc931),0) FROM tc93_check WHERE atb930={ATB930}")
        rn, mn, k37, m31 = (rows.split("/") + ["0", "0", "-", "0"])[:4]
        CK1 = sq("seq_tc93_check_checkid")
        dom_rows = pg.locator(".el-table__body-wrapper .el-table__row").count()
        # checkid 断言=实态相对形(r6 课: census §四要素4「已抬段 1e7」与实态不符——B6-2 抬越式
        # 166618 未设 1e7 地板·459 净发现已补册自愈 seq_offset.sql 补 1e7 地板两库执行;
        # 断言保持相对形 checkid∈(CK0,CK1]=重建新耗号·与段位无关抬段前后恒真)
        chk("T2a 重建: 假行 DELETE+新行=2(checkid=重建新耗号·atc937='1' 恒形·atc931=载荷月)",
            rn == "2" and CK0 < int(mn) <= CK1 and k37 == "1" and m31 == YM,
            f"rows={rows} CK0={CK0} CK1={CK1}")
        chk("T2b seq Δ=+2(重建 INSERT 2 行耗号)", CK1 - CK0 == 2, f"Δ={CK1-CK0}")
        chk("T2c 网格 DOM 行数=重建行数", dom_rows == 2, f"dom={dom_rows}")
        chk("T2d audit 留痕 +1(/proc 成败均记)", audit_cnt() == 1, f"audit={audit_cnt()}")
        # ── U4/T3 失败形(待审核门) ────────────────────
        copy_row("tc90", f"atc900={U31}",
                 {"atc900": str(U33), "atb90r": "'2'", "aac031": f"'{MARK}待审'"})
        grid_before = dom_rows
        req_before = sum(1 for u in iurls if REQ_BT in u)  # 深链挂载即自动 load(bt) r2 课=计数用相对形
        proc_posts.clear()
        pg.locator("button", has_text="查询").first.click()
        deadline = time.time() + 60
        msg_txt = ""
        while time.time() < deadline:
            resp_ok = any(str(d).startswith("RESP:2") for _, d in proc_posts)
            if resp_ok:
                break
            pg.wait_for_timeout(500)
        pg.wait_for_timeout(1500)
        try:
            msg_txt = pg.locator(".el-message").first.inner_text(timeout=3000)
        except Exception:
            msg_txt = ""
        n_req = sum(1 for u in iurls if REQ_BT in u) - req_before
        chk("T3a PRC -1: 待审核门文案透出 verbatim",
            "该结算单元存在待审核员工信息，不符合核对条件" in msg_txt, f"msg={msg_txt[:60]}")
        chk("T3b 网格不刷新: 行数维持旧数据(REQ 零跟发·相对计数)",
            pg.locator(".el-table__body-wrapper .el-table__row").count() == grid_before
            and n_req == 0, f"dom={pg.locator('.el-table__body-wrapper .el-table__row').count()} dreq={n_req}")
        chk("T3c audit 留痕 +1(-1 亦记)", audit_cnt() == 2, f"audit={audit_cnt()}")
        pg.screenshot(path=f"work/ddcp459/bt_prc_{RUN.replace('/', '_')}.png", full_page=True)
        browser.close()
except Exception as e:
    chk("E1 探针体零异常", False, f"{type(e).__name__}: {str(e)[:200]}")

# ── S9 六形清场+对账申报 ────────────────────────────
cleanup()
post = sql(f"SELECT (SELECT count(1) FROM ab01 WHERE aab001={AAB001})"
           f"||'/'||(SELECT count(1) FROM tb90 WHERE atb900={ATB900})"
           f"||'/'||(SELECT count(1) FROM tb93 WHERE atb930={ATB930})"
           f"||'/'||(SELECT count(1) FROM tc90 WHERE atc900 IN ({U31},{U32},{U33}))"
           f"||'/'||(SELECT count(1) FROM tc93_check WHERE atb930={ATB930})")
chk("S9 清场: ab01/tb90/tb93/tc90/tc93_check 探针域=0", post == "0/0/0/0/0", f"post={post}")
chk("S9 audit 留痕不删+计数申报(2 proc 调用)", audit_cnt() == 2, f"audit={audit_cnt()}")
print(f"seq_tc93_check_checkid: {CK0} → {CK1} (Δ={CK1-CK0}·重建耗号不回滚如实申报)")
print(f"== probe_bt_prc_leg {RUN} == PASS {NP} / FAIL {NF} ==")
sys.exit(0 if NF == 0 else 1)
