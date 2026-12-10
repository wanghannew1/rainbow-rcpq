# -*- coding: utf-8 -*-
"""ui353.py — 353 批(I048 P3 tdhac 消费面+写键整域批)T5 第二层 UI 级实弹·playwright 真点击
(ui351 形制延续·345 课真点击形/321 课 #pane-* 选择器/349 课 EP toast 3 秒栈存+locator 惰性求值/
331 课轮询断言/319 课 frame_locator 直取形)

腿册(纯读面形制·零夹具零写面=红线裁量继承卷41):
  S0  基线先拍(323 课): tj0z1 census+aa03 count+audit max(id)+SEQS snap·零自产域=无 DELETE 循环
      (319 纯读面合法形制差异如实申报)
  U0  ?tab=query 真点击顶层「查询与事项」→真点击子页签「经营情况统计表(按单位)」→#pane-hac visible
  U1  进页断言: 业务年月预填当月 yyyyMM(旧 page_init :11 unieap.dateFormat 同态)
  U2  ★统计键空表单门拦截真点击: aaa030 初态空→点统计→toast「请校验必录项目!」精确文本(半角叹号
      ·旧 :55-57 verbatim)+CAP 零 POST(/proc 零调用=红线零库写实锚)
  U3  QS 弹窗: 点险金户主键输入→「险金户头选择」弹窗开→输「吉林」→检索→表格行>=1→点首行→
      弹窗关+输入值=aaa031(旧 doSelectAa03Bz :13-19 setText 同态·REQ-b073b826 纯读 GET)
  U4  ★查询键真点击(条件齐备态·纯读消费链): 点查询→CAP 捕 GET /wb/report-pilot/static?
      reportId=4a530736…&aae002=…&aaa030=…&aae011=…(URL 参数四件全)+iframe[data-wb=hac-frame]
      src 同串+iframe body 400 呈现(unknown reportId=O04b 通道替换面声明)
  U5  清空键真点击: 点清空→业务年月回当月+险金户输入空+iframe 区回初态占位(旧 resetForm :26-32
      +iframe 初态空同态)
  U6  红线不点腿: 统计键条件齐备态存在且 enabled·不点击(⚠卷41 红线裁量继承·如实记=零实弹)
  U12 console 零 pageerror 全程
  S9  终局: tj0z1 census 前后等(零写不变式)+aa03 前后等+audit delta=0+seq deltas 全零+
      SWEEP(零自产域如实申报=无清场循环)
运行: python3 scripts/ddcp353/ui353.py (自仓根可复跑·stdout-only)
"""
import json, re, subprocess, urllib.parse
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8080"
S, errs, CAP, STAT = {}, [], [], []
RID = "4a530736-cf27-4b14-abe2-dbb6290372a2"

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

def curym():
    import datetime
    d = datetime.date.today()
    return f"{d.year}{d.month:02d}"

# ══ S0 基线先拍(323 课·纯读面零自产域) ══
SEQS = ["wb_audit_log_id_seq"]
TJ0 = psql("SELECT count(*)||'/'||coalesce(max(aae002)::text,'N') FROM tj0z1 WHERE iflock='0' AND dtype='1'")
AA0 = psql("SELECT count(*) FROM aa03")
MAXID0 = int(psql("SELECT coalesce(max(id),0) FROM wb_audit_log"))
SEQ0 = {s: seqsnap(s) for s in SEQS}
check("S0-base", True, f"tj0z1={TJ0}·aa03={AA0}·maxid0={MAXID0}·seq0={json.dumps(SEQ0)}·零自产域(纯读面·无 DELETE 循环=319 形制)")

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(viewport={"width": 1600, "height": 1000})
    pg = ctx.new_page()
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:200]))
    def on_req(r):
        try:
            u = r.url
            if r.method == "POST" and ("/interaction/" in u or "/proc/" in u):
                CAP.append((("interaction:" if "/interaction/" in u else "proc:")
                            + urllib.parse.unquote(u).split("/interaction/")[1].split("?")[0]
                            if "/interaction/" in u else
                            "proc:" + urllib.parse.unquote(u).split("/proc/")[1].split("?")[0],
                            r.post_data or ""))
            if "/wb/report-pilot/static" in u:
                STAT.append((r.method, u))
        except Exception:
            pass
    pg.on("request", on_req)
    def toast(txt):
        t = pg.locator(".el-message").filter(has_text=txt)
        t.first.wait_for(state="visible", timeout=6000)
        return t.first.inner_text().strip()

    # ══ U0 深链接落「查询与事项」页→真点击子页签「经营情况统计表(按单位)」(345 课真点击形·
    #    351 run1 课: 顶层系菜单组非 role=tab·?tab=query 直落页·hac 系硬编码 pane 非 TABS grids 键
    #    =sub=hac 深链接不适用→子页签真点击激活) ══
    pg.goto(f"{BASE}/?tab=query", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1200)
    pg.get_by_role("tab", name="经营情况统计表(按单位)").click()
    pg.wait_for_timeout(1200)
    pane = pg.locator("#pane-hac")
    check("U0-tab-activate", pane.is_visible(),
          f"#pane-hac visible={pane.is_visible()}(真点击子页签·azba 硬编码 pane 同区)")

    # ══ U1 aae002 预填当月(page_init :11 同态)·EP date-picker display 形=YYYY-MM(run2 课:
    #    value-format=YYYYMM 系模型面·显示面=EP 默认 YYYY-MM=nb 同形承载·六位真值面由 U4
    #    GET URL aae002=202612 实证) ══
    ym_in = pane.locator(".el-form-item").filter(has_text=re.compile(r"^业务年月$")).first.locator("input")
    ym_val = ym_in.input_value()
    cur = curym()
    ep_disp = f"{cur[:4]}-{cur[4:]}"
    check("U1-ym-prefill", ym_val == ep_disp,
          f"业务年月 display={ym_val!r}(预期 EP 形 {ep_disp}·模型面 YYYYMM 由 U4 URL 实证·旧 page_init :11 当月预填同态)")

    # ══ U2 统计键空表单门拦截(aaa030 初态空→拦截·零 POST=红线零库写实锚) ══
    cap_n0 = len([c for c in CAP if c[0].startswith("proc:")])
    pane.get_by_role("button", name="统计", exact=True).click()
    pg.wait_for_timeout(800)
    t2 = toast("请校验必录项目")
    cap_n1 = len([c for c in CAP if c[0].startswith("proc:")])
    check("U2-tj-gate", t2 == "请校验必录项目!" and cap_n1 == cap_n0,
          f"toast={t2!r}(半角叹号 verbatim·旧 :55-57)·POST /proc delta={cap_n1-cap_n0}(预期 0=零库写红线)")

    # ══ U3 QS 弹窗选险金户(doSelectAa03Bz setText 同态·REQ-b073b826 纯读) ══
    a_in = pane.locator(".el-form-item").filter(has_text=re.compile(r"^险金户主键$")).first.locator("input")
    a_in.click()
    dlg = pg.locator(".el-dialog").filter(has_text="险金户头选择")
    dlg.first.wait_for(state="visible", timeout=6000)
    kw = dlg.first.locator("input")
    kw.first.fill("吉林")
    dlg.first.get_by_role("button", name="检索").click()
    pg.wait_for_timeout(1200)
    qrows = dlg.first.locator(".el-table__row")
    n3 = qrows.count()
    first_aaa031 = qrows.first.locator("td").first.inner_text() if n3 else ""
    if n3:
        qrows.first.click()
    pg.wait_for_timeout(800)
    dlg_closed = dlg.first.is_visible() is False
    a_val = a_in.input_value()
    check("U3-qs-pick", n3 >= 1 and dlg_closed and a_val == first_aaa031 and a_val != "",
          f"行数={n3}·首行 aaa031={first_aaa031!r}·弹窗关={dlg_closed}·输入值={a_val!r}"
          f"(value=aaa030+显示=aaa031 同态·旧 :13-19)")

    # ══ U4 查询键真点击(条件齐备态·纯读消费链·CAP 捕 GET static) ══
    stat_n0 = len(STAT)
    pane.get_by_role("button", name="查询", exact=True).click()
    pg.wait_for_timeout(2000)
    stat_new = STAT[stat_n0:]
    u4_url = next((u for m, u in stat_new if m == "GET"), "")
    want = f"/wb/report-pilot/static?reportId={RID}"
    u4_params = ("aae002=" + curym()) in u4_url and "aaa030=" in u4_url and "aae011=" in u4_url
    frame = pg.locator("iframe[data-wb=hac-frame]")
    src_attr = frame.get_attribute("src") or ""
    # iframe body 400 呈现(331 课轮询·Spring error JSON/status 两形兼容)
    fl = pg.frame_locator("iframe[data-wb=hac-frame]")
    body400 = ""
    for _ in range(30):
        try:
            t = fl.locator("body").inner_text(timeout=500)
            if ("unknown reportId" in t) or ('"status":400' in t) or ("400" in t and "Bad Request" in t):
                body400 = t[:120]; break
        except Exception:
            pass
        pg.wait_for_timeout(500)
    check("U4-query-consume", u4_url.startswith("http") and want in u4_url and u4_params
          and src_attr.endswith(want + u4_url.split(want, 1)[1]) and body400 != "",
          f"GET static={u4_url[:110]}…·src 同串={src_attr.endswith(u4_url.split(want,1)[1]) if want in u4_url else False}"
          f"·iframe body 400 呈现={body400!r}(unknown reportId=O04b 通道替换面声明)")

    # ══ U5 清空键真点击(resetForm :26-32 同态)·run2 课: 占位断言取 v-else 独有子串
    #    「查询/统计成功后加载报表」(kv 头含「旧 iframe 初态空」同子串=二义 count=2 之祸) ══
    pane.get_by_role("button", name="清空", exact=True).click()
    pg.wait_for_timeout(800)
    ym_after = ym_in.input_value()
    a_after = a_in.input_value()
    placeholder = pane.locator("text=查询/统计成功后加载报表").count()
    check("U5-reset", ym_after == ep_disp and a_after == "" and placeholder == 1,
          f"年月回当月={ym_after!r}(EP 形)·险金户清={a_after!r}·iframe 区回初态占位 count={placeholder}(恰 1=唯一 v-else)")

    # ══ U6 红线不点腿(条件齐备态统计键·不点击) ══
    tj_btn = pane.get_by_role("button", name="统计", exact=True)
    check("U6-redline-notfired", tj_btn.count() == 1 and tj_btn.is_enabled(),
          "统计键存在且 enabled·⚠条件齐备态不点击=红线裁量继承(卷41·tj0z1 DELETE+INSERT 重灌无键域隔离)·如实记零实弹")

    # ══ U12 console 零 pageerror ══
    check("U12-zero-pageerror", len(errs) == 0, f"errors={errs[:3]}")

# ══ S9 终局 ══
TJ1 = psql("SELECT count(*)||'/'||coalesce(max(aae002)::text,'N') FROM tj0z1 WHERE iflock='0' AND dtype='1'")
AA1 = psql("SELECT count(*) FROM aa03")
MAXID1 = int(psql("SELECT coalesce(max(id),0) FROM wb_audit_log"))
SEQ1 = {s: seqsnap(s) for s in SEQS}
deltas = {s: SEQ1[s] - SEQ0[s] for s in SEQS}
check("S9-ledger", TJ1 == TJ0 and AA1 == AA0 and MAXID1 == MAXID0 and all(v == 0 for v in deltas.values()),
      f"tj0z1 {TJ0}->{TJ1}·aa03 {AA0}->{AA1}·audit delta={MAXID1-MAXID0}(预期 0=全 GET 纯读)"
      f"·seq deltas={deltas}(全零)·SWEEP=零自产域如实申报(无清场循环)")

ok = sum(1 for v in S.values() if v)
print(f"\n== ui353 {ok}/{len(S)} {'ALL PASS' if ok == len(S) else 'FAIL'}")
raise SystemExit(0 if ok == len(S) else 1)
