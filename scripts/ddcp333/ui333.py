# -*- coding: utf-8 -*-
"""ui333.py — 单333 池④波12 I001 P3 tdna 提醒事项管理整面 UI 级实弹(playwright 真点击·
305/315/317/319/321/323/331 八课形制·probe333 run3 后续段=双层第二层·新形制第二波:
脚本居 scripts/ddcp333/·盘档落 work/ddcp333/)。

腿册(一次编排零 reload·ui 段零夹具=纯真域读面+1 真写键·319 课「纯读面批 S0 无 DELETE
循环=合法形制差异」先例形·钻取行数锚=数据驱动/tdna-drill 同参 HTTP parity·probe333
Q1-Q9 已证端点==psql 复算, 本段证 UI 面==端点同参):
  U0 深链接 ?tab=query&sub=na→进页自动「开始计算」(旧 page_init :21 doTj 自执行照搬)
     =auto POST /proc/PKG_RCPQ_TJ.PRC_WARM_SUGGESTION(CAP)+REQ-02c91bcc 回填 GET(CAP
     含 aae011=jiaq=R287 过滤面 UI 通道断言·323 课)→8 计数字段逐格==psql tj016 jiaq 行
     (post-write 读=数据驱动锚·jiaq 真域行)
  三闸(332 裁③ 净区月值级硬断言首波·tdna 适配=写面无月参→写面体 prm_aae011=="jiaq"
     字面值级硬断言否则 ABORT·probe 段==夹具人 900000931/ui 段=="jiaq" 字面)
  U1 开始计算 tip 悬浮 has_text tdna_cont.js:288-303(305 形制)+away→真点击重算=第二
     POST(CAP·三闸再断)+8 字段重回填==psql 再读; 一统计字段 tip 悬浮(tb90 锚
     tdna_cont.js:29-44)
  U3 八钻取弹窗轮巡: 逐字段点击→el-dialog title verbatim(旧 cont js
     :35/:51/:115/:131/:147/:163/:179/:195)+行数==/wb/tdna-drill 同参 HTTP 端点行数
     (tc901/902 2600+ 行=轮询 ≤30s·331 run4 大视图课)+首行身份列==端点首行(tb90/901
     aab004·tc90x aac003·tb93 atb931)+关闭复位; 空值门'0'真值可弹空窗面 jiaq 八计数
     无零值=N/A 如实申报(门语义=query.js naOpenDlg :726 注释在册)
  U12 console 零 pageerror
S9 清场: 零 DELETE 循环=ui 段零夹具零自产域申报+SWEEP(tj016 jiaq 域==1=写面 upsert
  同行·六表 T0==T1 守恒=ui 全腿零业务写)+audit 留痕窗(id>MAXID0)action 全=proc:
  PKG_RCPQ_TJ.PRC_WARM_SUGGESTION 且总数==POST 数(留痕不清场·tdna-drill GET 读端点
  零留痕自证)+seq 账平(audit+POST 数 余十一零)。
选择器课承: #pane-na(315 课)/tip 内层实元素 hover(305 课)/tip popper 挡点击=
  away()mouse.move+400ms(315 课)/大行数弹窗行数断言=轮询(331 run4 课)/readonly
  input click=钻取锚/深链接自动写腿=进页即发(旧 :21 自执行同态·CAP 通道断言)。
"""
import json, pathlib, subprocess, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright

OUT = pathlib.Path("/home/ubuntu/github/rainbow-rcpq/work/ddcp333")
BASE = "http://localhost:8080"
QCODE = "REQ-02c91bccee684125a20e2b4370dc17a6"
PROC = "PKG_RCPQ_TJ.PRC_WARM_SUGGESTION"
USER = "jiaq"  # 三闸字面(sys_org_user_unit aae011='jiaq' isleader='0'·S0 preflight 钉)
STATS = [  # 与 query.js NA_STATS 同序(zh=旧 jsp 页面标签 verbatim·dlg=八窗 kind·title=旧 cont js verbatim)
    ("atj016a", "当月协议到期", "tb90", "单位派遣协议查看", "aab004", "tdna_cont.js:29-44"),
    ("atj016b", "下月协议到期", "tb901", "单位派遣协议查看", "aab004", "tdna_cont.js:45-60"),
    ("atj0161", "当月合同到期", "tc901", "当月合同到期查看", "aac003", "tdna_cont.js:109-124"),
    ("atj016c", "下月合同到期", "tc902", "下月合同到期查看", "aac003", "tdna_cont.js:125-140"),
    ("atj0164", "欠费清单", "tb93", "欠费账期查看", "atb931", "tdna_cont.js:189-204"),
    ("atj0162", "当月达龄", "tc903", "当月达龄查看", "aac003", "tdna_cont.js:141-156"),
    ("atj016d", "三个月内达龄", "tc904", "三个月内达龄查看", "aac003", "tdna_cont.js:157-172"),
    ("atj016f", "半年内达龄", "tc905", "半年内达龄查看", "aac003", "tdna_cont.js:173-188"),
]
S, errs, CAP = {}, [], {}

def psql(sql):
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq",
                        "-t", "-A", "-F", "|", "-c", sql],
                       capture_output=True, text=True, timeout=60,
                       env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    return r.stdout.strip() + (("PGERR:" + r.stderr.strip()[:150]) if r.returncode != 0 else "")

def check(tag, ok, detail):
    print(f"[{'PASS' if ok else 'FAIL'}] {tag} :: {detail}")
    S[tag] = ok

def get_json(url):
    with urllib.request.urlopen(url, timeout=60) as r:
        return json.loads(r.read().decode())

def away(pg):
    pg.mouse.move(3, 530)
    pg.wait_for_timeout(400)

def stat_input(pg, pane, label):
    """八计数字段输入框(label=旧 jsp 页面标签 verbatim)"""
    return pane.locator(".el-form-item").filter(has_text=label).first.locator("input").first

# ══ S0 前置(pure-read 形制: 零 DELETE 零 INSERT·前置态实拍) ══
pf = psql(f"SELECT aae011||'|'||isleader FROM sys_org_user_unit WHERE aae011='{USER}'")
if pf != "jiaq|0":
    print(f"ABORT: 三闸字面 preflight 失败 sys_org_user_unit jiaq 行={pf}(期望 jiaq|0)·不进写面")
    raise SystemExit(1)
T0 = {t: int(psql(f"SELECT count(*) FROM {t}"))
      for t in ["ab01", "tb90", "tb93", "tb96", "tc90", "tj016"]}
JQ0 = psql(f"SELECT count(*) FROM tj016 WHERE aae011='{USER}'")
SW0 = psql("SELECT (SELECT count(*) FROM sys_org_user_unit WHERE aae011 LIKE '9%')"
           " || '|' || (SELECT count(*) FROM tj016 WHERE aae011 LIKE '9%')")
AU0 = int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='proc:{PROC}'"))
MAXID0 = int(psql("SELECT coalesce(max(id),0) FROM wb_audit_log"))
SEQS = ["seq_tb91_atb910", "seq_tc90_list_ikey", "seq_tc90_atc900", "seq_tc93_atc930",
        "seq_tb99_atb990", "wb_audit_log_id_seq", "seq_tb96_atb960", "seq_tb97_atb970",
        "seq_tb9a_atb9a0", "seq_aa04_aaa040", "seq_sys_baz001", "seq_sys_baz002"]
SEQ0 = {s: psql(f"SELECT last_value FROM {s}") for s in SEQS}
check("S0-preflight", True,
      f"jiaq 行={pf}·零夹具形制申报(319 课: 纯读面+真写键=零 DELETE 零 INSERT·零自产域)"
      f"·六表 T0={json.dumps(T0)}·tj016 jiaq 域 pre={JQ0}·9e7 域扫 pre={SW0}"
      f"·audit_pre={AU0}·maxid0={MAXID0}")

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(viewport={"width": 1600, "height": 1000})
    pg = ctx.new_page()
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:200]))
    def on_resp(r):
        try:
            if PROC in urllib.parse.unquote(r.url) and r.request.method == "POST":
                CAP.setdefault("proc", []).append(r.request.post_data or "")
            if QCODE in r.url and r.request.method == "GET":
                CAP.setdefault("q", []).append(urllib.parse.unquote(r.url))
            if "/wb/tdna-drill" in r.url and r.request.method == "GET":
                CAP.setdefault("drill", []).append(urllib.parse.unquote(r.url))
        except Exception:
            pass
    pg.on("response", on_resp)

    pane = pg.locator("#pane-na")
    def nproc(): return len(CAP.get("proc", []))
    def stat_vals():
        return {c: stat_input(pg, pane, zh).input_value() for c, zh, *_ in STATS}

    # ══ U0 深链接: 进页自动开始计算(旧 :21 doTj 自执行照搬)+三闸+回填逐格 ══
    pg.goto(f"{BASE}/?tab=query&sub=na", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)
    for _ in range(60):                       # 轮询 ≤30s 等 8 字段回填(Tj 全量重算+GET 链)
        vals0 = stat_vals()
        if vals0["atj016a"]:
            break
        pg.wait_for_timeout(500)
    url_kept = "tab=query" in pg.url and "sub=na" in pg.url
    bodies = CAP.get("proc", [])
    # 三闸(332 裁③·tdna 适配): 写面体 prm_aae011 值级硬断言=="jiaq" 字面否则 ABORT
    gate_bodies = []
    gate_bad = []
    for b in bodies:
        try:
            v = json.loads(b).get("prm_aae011")
        except Exception:
            v = "<unparseable:" + b[:60] + ">"
        (gate_bodies if v == USER else gate_bad).append(v)
    if gate_bad or not gate_bodies:
        print(f"ABORT: 三闸违越 body prm_aae011={gate_bad or '零 POST'}(期望全=='{USER}' 字面)"
              f"·净区值级硬断言(332 裁③ tdna 适配)·不进后续腿")
        raise SystemExit(1)
    q_hit = any(f"aae011={USER}" in u for u in CAP.get("q", []))
    jq1 = psql(f"SELECT atj016a, atj016b, atj0161, atj016c, atj0164, atj0162, atj016d,"
               f" atj016f FROM tj016 WHERE aae011='{USER}'")
    exp0 = dict(zip([s[0] for s in STATS], jq1.split("|"))) if "|" in jq1 else {}
    stats_ok = bool(exp0) and all(vals0[c] == exp0[c] for c in exp0)
    check("U0-deeplink-auto-tj",
          url_kept and q_hit and stats_ok and len(CAP.get("drill", [])) == 0,
          f"URL 深链接保持={url_kept}·auto POST={len(bodies)}(全 prm_aae011=='{USER}'=三闸过"
          f"·旧 :21 doTj 自执行照搬)·回填 GET aae011={USER} 在={q_hit}(R287 过滤面通道·323 课)"
          f"·8 字段逐格==psql jiaq 行={stats_ok}({json.dumps(vals0)} vs {jq1})"
          f"·drill GET={len(CAP.get('drill', []))}(进页零钻取)")

    # ══ U1 开始计算 tip 悬浮+真点击重算(第二写腿·三闸再断) ══
    pane.get_by_role("button", name="开 始 计 算", exact=True).hover()
    pg.wait_for_timeout(900)
    tip_ok = pg.locator(".el-popper:visible").filter(has_text="tdna_cont.js:288-303").count() > 0
    away(pg)
    w0 = nproc()
    pane.get_by_role("button", name="开 始 计 算", exact=True).click()
    for _ in range(60):                       # 轮询 ≤30s: 新 POST+8 字段重回填
        pg.wait_for_timeout(500)
        if nproc() > w0 and stat_vals()["atj016a"]:
            break
    pg.wait_for_timeout(800)
    bodies1 = CAP.get("proc", [])[w0:]
    bad1 = []
    for b in bodies1:
        try:
            if json.loads(b).get("prm_aae011") != USER:
                bad1.append(b[:60])
        except Exception:
            bad1.append(b[:60])
    jq2 = psql(f"SELECT atj016a, atj016b, atj0161, atj016c, atj0164, atj0162, atj016d,"
               f" atj016f FROM tj016 WHERE aae011='{USER}'")
    exp1 = dict(zip([s[0] for s in STATS], jq2.split("|"))) if "|" in jq2 else {}
    vals1 = stat_vals()
    re_ok = bool(exp1) and all(vals1[c] == exp1[c] for c in exp1)
    check("U1-tip-and-recompute",
          tip_ok and len(bodies1) >= 1 and not bad1 and re_ok,
          f"tip 悬浮 has_text tdna_cont.js:288-303={tip_ok}(305 形制·旧 :288-303 doTj 锚)"
          f"·点击 POST={len(bodies1)} 三闸违越={bad1 or '零'}(值级硬断言再断)"
          f"·8 字段重回填==psql 再读={re_ok}({json.dumps(vals1)} vs {jq2})")
    stat_input(pg, pane, "当月协议到期").hover()
    pg.wait_for_timeout(900)
    tip2_ok = pg.locator(".el-popper:visible").filter(has_text="tdna_cont.js:29-44").count() > 0
    away(pg)
    check("U1b-stat-tip", tip2_ok, f"统计字段 tip 悬浮 has_text tdna_cont.js:29-44={tip2_ok}(tb90 锚·八字段逐一形制抽一)")

    # ══ U3 八钻取弹窗轮巡(端点同参 parity+title verbatim+首行身份+关闭) ══
    for c, zh, kind, title, idcol, _anchor in STATS:
        ep = get_json(f"{BASE}/wb/tdna-drill?kind={kind}&aae011={USER}&isleader=0")
        ep_n = len(ep)
        ep_first = str(ep[0].get(idcol, "")) if ep_n else ""
        stat_input(pg, pane, zh).click()
        dlg = pane.locator(".el-dialog:visible")
        t_ok = title in (dlg.locator(".el-dialog__title").first.text_content() or "")
        n = -1
        for _ in range(60):                   # 轮询 ≤30s(tc901/902 2600+ 行渲染·331 run4 课)
            n = dlg.locator(".el-table__row").count()
            if n == ep_n:
                break
            pg.wait_for_timeout(500)
        first_ok = True
        if ep_n:
            first_ok = ep_first in (dlg.locator(".el-table__row").first.text_content() or "")
        close_ok = True
        try:
            dlg.get_by_role("button", name="关闭", exact=True).click()
            pg.wait_for_timeout(800)
            close_ok = pane.locator(".el-dialog:visible").count() == 0
        except Exception:
            close_ok = False
        away(pg)
        check(f"U3-{kind}", t_ok and n == ep_n and first_ok and close_ok,
              f"{zh}→title='{title}' 在={t_ok}(旧 cont js verbatim)·行={n}==端点同参 {ep_n}"
              f"(tdna-drill parity)·首行 {idcol}='{ep_first}' 身份在={first_ok}·关闭复位={close_ok}")

    # ══ U12 console ══
    check("U12-console", not errs, f"pageerror={errs[:2]}")

# ══ S9 SWEEP+守恒+audit 窗+seq 账平(零 DELETE 形制: 无夹具域清扫=如实申报) ══
jq_post = psql(f"SELECT count(*) FROM tj016 WHERE aae011='{USER}'")
sweep = psql("SELECT (SELECT count(*) FROM sys_org_user_unit WHERE aae011 LIKE '9%')"
             " || '|' || (SELECT count(*) FROM tj016 WHERE aae011 LIKE '9%')")
T1 = {t: int(psql(f"SELECT count(*) FROM {t}")) for t in T0}
cons = all(T1[t] == T0[t] for t in T0)
check("S9-sweep-conservation",
      jq_post == "1" and cons and sweep == SW0,
      f"tj016 jiaq 域 post={jq_post}(==1=写面 upsert 同行)·六表 T0==T1 守恒={cons}"
      f"(ui 全腿零业务写)·9e7 域扫 user_unit|tj016={sweep}(pre={SW0} 等值=零夹具零自产)")
AU1 = int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='proc:{PROC}'"))
win = psql(f"SELECT action, count(*) FROM wb_audit_log WHERE id > {MAXID0} GROUP BY action "
           f"ORDER BY action")
nposts = len(CAP.get("proc", []))
win_ok = all(ln.startswith(f"proc:{PROC}|") for ln in win.splitlines()) and \
    sum(int(ln.split("|")[1]) for ln in win.splitlines()) == nposts
check("S9-audit-window", win_ok and AU1 - AU0 == nposts,
      f"audit 窗(id>{MAXID0})={win!r}(全=proc:{PROC}·总数==POST {nposts}"
      f"·tdna-drill GET 读端点零留痕自证)·action 计数 {AU0}->{AU1}(留痕不清场)")
SEQ1 = {s: psql(f"SELECT last_value FROM {s}") for s in SEQS}
deltas = {}
for s in SEQS:
    try:
        a, b = int(SEQ0[s]), int(SEQ1[s])
        deltas[s] = "0" if b == a else (f"NEG {a}->{b}" if b < a else f"+{b-a}")
    except ValueError:
        deltas[s] = f"parse:{SEQ0[s]}->{SEQ1[s]}"
exp = {"wb_audit_log_id_seq": f"+{nposts}"}  # 非审计序列期望 "0"(ui331 同形·run1 课: 漏 exp 字典=全零被误收 unexpected)
unexpected = {k: v for k, v in deltas.items()
              if v != exp.get(k, "0") and not v.startswith(("NEG", "parse"))}
is_audit = deltas.get("wb_audit_log_id_seq") == f"+{nposts}"
check("S9-seq-account", not unexpected and is_audit,
      f"deltas={json.dumps(deltas)}·UI proc POST={nposts}(预期 audit+{nposts}=进页 auto+"
      f"U1 点击两写腿·tdna-drill/interaction GET 零发号·夹具 9e7 显式键零发号=ui 段零夹具)")

n_fail = sum(1 for v in S.values() if not v)
print(f"TOTAL {len(S)} PASS {len(S) - n_fail} FAIL {n_fail}")
raise SystemExit(1 if n_fail else 0)
