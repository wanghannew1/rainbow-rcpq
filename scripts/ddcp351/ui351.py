# -*- coding: utf-8 -*-
"""ui351.py — 351 批(波D tdbd 弹窗级批·M24/M25 已实施候验摘池验证形)T3 第二层 UI 级实弹·playwright 真点击
(ui349 形制延续·345 课四门: 真点击顶层页签/CAP=Request 本体 r.method+post_data JSON/
深链接 sub 静默 no-op 不依赖; 305 课 toast 断言; 315 课 #pane-* 选择器)

腿册(夹具=tc90+tb91 显式 9e8 带 [900035550,900035599]·唯一写面=1 POST PRC_员工终止审核_批量
  →atb911='27' 行被过程 WHERE atb911='23' 静默跳过=零库写(旧同形 quirk·TdrcAuditCases 定谳段【12】
  源 L84·181 批源码权威注释在案)→audit+1/seq 全零):
  S0  带域重入自清+T0/audit id/seq snap 先拍(323 课: 基线在写面前)
  U0  ?tab=audit 真点击顶层「审核台」→#pane-audit visible+主面自载(321 课: audit=自动 load 面)
  U1  姓名条件=夹具名→点查询→夹具行现→点「单笔审核」→当月门放行(atc90i=2026-11-15 过去月→gate='1')
      →'27' 弹窗开(title=员工清单后减少审核 (zhongzhi_sh))
  U2  ★保存链: 点保存键(无审核标志下拉='27' 模板形 v-if 仅 21/X)→POST 恰 1×PRC_员工终止审核_批量
      →「已保存」toast→弹窗关→psql tb91.atb912 IS NULL(静默跳过零写=旧同形忠实断言)
  U3  ★mxjs 不达断言: title=员工基数调整补退明细 弹窗不存在(到达链=PRC_CHANGE_BASE B6-2 no-op
      para 恒 NULL→静默 return=旧运行态同形·定谳段【11】)
  U12 console 零 pageerror
  S9  终清(带域三表)+SWEEP+audit 段内 delta=1(aae011=jiaq UI 登录态)+seq 账平全零(零 INSERT)
运行: python3 scripts/ddcp351/ui351.py (自仓根可复跑·stdout-only)
"""
import json, re, subprocess, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8080"
OPR = "jiaq"
S, errs, CAP = {}, [], []

FXC90 = 900035551     # tc90.atc900
FXB91 = 900035552     # tb91.atb910
FXNAME = "乌UAT351A"
UBLO, UHI = 900035550, 900035599
PROC_NAME = "PKG_人才派遣.PRC_员工终止审核_批量"

def psql(sql):
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq",
                        "-t", "-A", "-F", "|", "-c", sql],
                       capture_output=True, text=True, timeout=60,
                       env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    return r.stdout.strip() + (("PGERR:" + r.stderr.strip()[:150]) if r.returncode != 0 else "")

def check(tag, ok, detail):
    print(f"[{'PASS' if ok else 'FAIL'}] {tag} :: {detail}")
    S[tag] = bool(ok)

def seqsnap(s):
    v = (psql(f"SELECT last_value, is_called FROM {s}") or "0|f").split("|")
    return int(v[0]) + (1 if len(v) > 1 and v[1] == "t" else 0)

# ══ S0 带域重入自清+基线(先拍后清后插=323 课) ══
SEQS = ["seq_tb91_atb910", "seq_tc90_atc900", "wb_audit_log_id_seq"]
psql(f"DELETE FROM tb91 WHERE atb910 >= {UBLO} AND atb910 <= {UHI}")
psql(f"DELETE FROM tc90 WHERE atc900 >= {UBLO} AND atc900 <= {UHI}")
SEQ0 = {s: seqsnap(s) for s in SEQS}
MAXID0 = int(psql("SELECT coalesce(max(id),0) FROM wb_audit_log"))
T0 = {"tb91": int(psql("SELECT count(*) FROM tb91")),
      "tc90": int(psql("SELECT count(*) FROM tc90")),
      "band": int(psql(f"SELECT count(*) FROM tb91 WHERE atb910 BETWEEN {UBLO} AND {UHI}")) + \
              int(psql(f"SELECT count(*) FROM tc90 WHERE atc900 BETWEEN {UBLO} AND {UHI}"))}
check("S0-base", T0["band"] == 0,
      f"生产 tb91={T0['tb91']}·tc90={T0['tc90']}·带内={T0['band']}(预期 0)·seq0={json.dumps(SEQ0)}·maxid0={MAXID0}")
if T0["band"] != 0:
    print("ABORT: S0 带不净(fail-fast)"); raise SystemExit(1)

# ══ FX 夹具落位(显式 9e8 键·零序列消耗) ══
r1 = psql(f"INSERT INTO tc90 (atc900, aac003, atb90r, atc90i, aae100) "
          f"VALUES ({FXC90}, '{FXNAME}', '2', '2026-11-15', '1')")
r2 = psql(f"INSERT INTO tb91 (atb910, atb91z, atb911, bae_void) "
          f"VALUES ({FXB91}, {FXC90}, '27', '0')")
ok_fx = (not r1.startswith("PGERR")) and (not r2.startswith("PGERR"))
check("S0-FX", ok_fx, f"夹具 2 行落位(tc90 {FXC90}+tb91 {FXB91}·atb911='27'·atc90i=2026-11-15 过去月)"
                      f"·零序列消耗(显式键) :: {r1[:40]} | {r2[:40]}")
if not ok_fx:
    print("ABORT: FX 落位失败"); raise SystemExit(1)

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(viewport={"width": 1600, "height": 1000})
    pg = ctx.new_page()
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:200]))
    def on_req(r):
        try:
            u = r.url
            if r.method == "POST" and ("/interaction/" in u or "/proc/" in u):
                try: body = json.loads(r.post_data or "{}")
                except Exception: body = {}
                if "/interaction/" in u:
                    seg = urllib.parse.unquote(u).split("/interaction/")[1].split("?")[0]
                else:
                    seg = "proc:" + urllib.parse.unquote(u).split("/proc/")[1].split("?")[0]
                CAP.append((seg, body))
        except Exception:
            pass
    pg.on("request", on_req)
    def toast(txt):
        t = pg.locator(".el-message").filter(has_text=txt)
        t.first.wait_for(state="visible", timeout=6000)
        return t.first.inner_text().strip()

    # ══ U0 真点击顶层「审核台」→子页签「员工信息审核」(tdbd)·345 课真点击形/run1 课:
    #    audit 顶层是菜单组非 role=tab·?tab=audit 落子页签组 tdbd/tdad/tdae·宿主=tdbd ══
    pg.goto(f"{BASE}/?tab=audit", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1200)
    pg.get_by_role("tab", name="员工信息审核").click()
    pg.wait_for_timeout(2000)
    pane = pg.locator("#pane-tdbd")
    check("U0-tab-activate", pane.is_visible(),
          f"#pane-tdbd visible={pane.is_visible()}(真点击子页签·audit.js onMountedAll 自动 load 主面)")

    # ══ U1 查询夹具行→单笔审核→当月门放行→'27' 弹窗开 ══
    name_input = pane.locator(".el-form-item").filter(has_text=re.compile(r"^姓名$")).first.locator("input")
    name_input.fill(FXNAME)  # 345 课: form-item 锚入法·^姓名$ 全文等值防子串误锚
    pane.get_by_role("button", name="查询", exact=True).click()
    pg.wait_for_timeout(1200)
    rows = pane.locator(".el-table__row")
    n1 = rows.count()
    target_btn = rows.first.get_by_role("button", name="单笔审核")
    ok_row = n1 == 1
    if ok_row:
        target_btn.click()
    pg.wait_for_timeout(1500)
    dlg = pg.locator(".el-dialog").filter(has_text="员工清单后减少审核")
    dlg_visible = False
    try:
        dlg.first.wait_for(state="visible", timeout=6000)
        dlg_visible = dlg.first.is_visible()
    except Exception:
        pass
    # '27' 模板无审核标志下拉(v-if 仅 21/X)→b912 恒空→saveDlg 恒走 else proc() 直落批量
    sel_cnt = dlg.first.get_by_role("combobox").count() if dlg_visible else -1
    # 当月门反证: 拦截文案「当月减少的合同不能当月进行审核!」不应出现(过去月放行)
    gate_msg = pg.locator(".el-message").filter(has_text="当月减少的合同不能当月进行审核")
    gate_cnt = gate_msg.count()
    check("U1-open-dlg", ok_row and dlg_visible and gate_cnt == 0 and sel_cnt == 0,
          f"姓名过滤行数={n1}(预期 1)·'27' 弹窗 visible={dlg_visible}"
          f"(title=员工清单后减少审核·DLGS['27'].t)·当月门拦截文案={gate_cnt}(预期 0=atc90i 过去月放行)"
          f"·combobox={sel_cnt}(预期 0='27' 模板 v-if 仅 21/X 无审核标志下拉)")

    # ══ U2 保存链: 保存键→POST 1×批量过程→「已保存」→弹窗关→零库写忠实断言 ══
    ncap0 = len(CAP)
    save_btn = dlg.first.get_by_role("button", name="保存(员工清单后减少审核)")
    save_btn.click()
    t2 = ""
    try:
        t2 = toast("已保存")
    except Exception as e:
        t2 = f"(toast 异常: {e})"
    pg.wait_for_timeout(1200)
    dlg_closed = not dlg.first.is_visible()
    n_post = len(CAP) - ncap0
    proc_posts = [(seg, b) for seg, b in CAP[ncap0:] if seg.startswith("proc:")]
    b91_state = psql(f"SELECT coalesce(atb912,'␀')||'|'||coalesce(bae011,'␀') FROM tb91 WHERE atb910={FXB91}")
    cap_body = proc_posts[0][1] if proc_posts else {}
    check("U2-save-chain", t2 == "已保存" and n_post == 1 and len(proc_posts) == 1
          and proc_posts[0][0] == f"proc:{PROC_NAME}" and cap_body.get("atb910") == str(FXB91)
          and cap_body.get("aae011") == OPR and dlg_closed and b91_state == "␀|␀",
          f"toast='{t2}'·POST delta={n_post}(预期 1·proc:{PROC_NAME})"
          f"·载荷 atb910={cap_body.get('atb910')}/aae011={cap_body.get('aae011')}"
          f"(saveDlg '27' else proc() 直落·audit.js :383/:366-373 实文锚)"
          f"·弹窗关={dlg_closed}·tb91 atb912|bae011='{b91_state}'"
          f"(预期 ␀|␀=atb911='27' 被过程 WHERE atb911='23' 静默跳过零写=旧同形忠实·定谳段【12】)")

    # ══ U3 mxjs 不达断言(到达链恒死=旧运行态同形) ══
    mx = pg.locator(".el-dialog").filter(has_text="员工基数调整补退明细")
    mx_cnt = mx.count()
    mx_visible = 0
    for i in range(mx_cnt):
        if mx.nth(i).is_visible():
            mx_visible += 1
    check("U3-mxjs-unreachable", mx_visible == 0,
          f"mxjs 弹窗(title=员工基数调整补退明细)可见数={mx_visible}(预期 0="
          f"doZhongzhi b912 空→else proc() 直落·'3' 分支守卫链+CHANGE_BASE para 门不经由"
          f"·到达链常态恒死=旧运行态同形)")

    # ══ U12 console 零 pageerror ══
    check("U12-no-pageerror", len(errs) == 0, f"pageerror 计数={len(errs)}{('; '.join(errs[:3])) if errs else ''}")

# ══ S9 终清+SWEEP+audit/seq 账平 ══
d1 = psql(f"DELETE FROM tb91 WHERE atb910 >= {UBLO} AND atb910 <= {UHI}")
d2 = psql(f"DELETE FROM tc90 WHERE atc900 >= {UBLO} AND atc900 <= {UHI}")
SEQ1 = {s: seqsnap(s) for s in SEQS}
deltas = {s: SEQ1[s] - SEQ0[s] for s in SEQS}
au_rows = psql(f"SELECT aae011||'|'||action FROM wb_audit_log WHERE id > {MAXID0} AND action LIKE 'proc:{PROC_NAME}'")
sweep = {
    "tb91 带域": int(psql(f"SELECT count(*) FROM tb91 WHERE atb910 BETWEEN {UBLO} AND {UHI}")),
    "tc90 带域": int(psql(f"SELECT count(*) FROM tc90 WHERE atc900 BETWEEN {UBLO} AND {UHI}")),
}
biz_ok = all(deltas[s] == 0 for s in deltas if s != "wb_audit_log_id_seq")
au_delta = int(psql(f"SELECT count(*) FROM wb_audit_log WHERE id > {MAXID0} AND action LIKE 'proc:{PROC_NAME}'"))
check("S9-sweep", all(v == 0 for v in sweep.values()) and biz_ok and au_delta == 1
      and au_rows.startswith("jiaq|"),
      f"SWEEP {sweep}(带域零残留)·业务 seq 全零 delta={ {s: d for s, d in deltas.items() if s != 'wb_audit_log_id_seq'} }"
      f"(零 INSERT·静默跳过零写互恰)·audit_delta={au_delta}(预期 1)·audit 行='{au_rows[:40]}'(aae011=jiaq UI 登录态)\n"
      f"  S9 清场: tb91={d1.splitlines()} tc90={d2.splitlines()}")

ok = sum(1 for v in S.values() if v)
print(f"\n== ui351 {ok}/{len(S)} {'ALL PASS' if ok == len(S) else 'FAIL'}")
raise SystemExit(0 if ok == len(S) else 1)
