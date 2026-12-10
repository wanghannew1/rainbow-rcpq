# -*- coding: utf-8 -*-
"""ui347.py — 347 批(波B azaa 树维护·I065 P3 新增腿)T2 第二层 UI 级实弹·playwright 真点击
(ui345 形制延续·315/317/321 课形制: #pane-* 选择器/真点击顶层页签/网关计数如实)

腿册([359 修订] 门关形=纯读面形制 319 先例·零夹具零 DELETE 循环=零自产域如实申报):
  S0  纯读基线先拍: ab01/ab01_child 行数 T0+audit maxid+seq snap(零写面·零消耗)
  U0  [359 修订] 真点击顶层「单位维护」→#pane-azaa 面壳存在+面内活件全零
      (检索输入/查询键/网格行/四键/联系人计数全 0=azaaOn v-if 门关·旧 8091 实拍
      =页开 body 216 空壳+保存键 DOM 在而点击零响应——面壳可见态精确一致:
      旧侧=页开整页死·新侧=页签开面壳空)
  U1  [359 修订] 进页签零 GET 零 POST(approval.js onTab 短路 azaaOn=false→零 loadAz
      ·旧运行态八 dojo.connect 全未挂=零业务请求一致·widget parse 自动 getRootTree
      空取系旧侧 E4 200 空 body 复现源=expected 分记)
  U2  [359 修订] 维护入口不可达: 「新增单位信息」「保存」「联系人」「附件管理」「查询」
      按钮计数全 0+窗口期零 POST(原 U1-U6 活件断言随门关休眠: 无选中门/检索选行/
      新增腿 prefill/必录门/保存链/root 分支全不可达=旧侧镜像)
  U3  [359 修订] 数据面通道活维持申报: /interaction/registry 在册含
      REQ-azaa_cont-ab01Store-query/REQ-azaa_cont-ab01Store-Update/
      REQ-azaa_dialog_contact-ab07Store-query/save+GET /wb/azaa-next-aab00a 通道
      (=probe347 API 层实弹维持·351 M23 判死同构: UI 入口死≠数据面死)
  U12 console 零 pageerror(门关后 Vue 面零渲染错误)
  S9  SWEEP 只读不变式(ab01/ab01_child 行数前后等=零自产域)+seq 账平全零
      +audit 段内=0(纯读面·audit 留痕不清场·319 先例)
修订史: 20261214-360 单359 T2=全腿随 azaa 树面运行态门关翻案修订(回执 358 候裁 2
      终裁=案 b 门关·用户 2026-12-12 终裁「复刻锚=旧系统运行态行为·没有特殊情况」
      +azaa_cont.js page_init :12 init_tree 第一句 throw userTrees.getDataStore is
      not a function→:15-30 八 connect 全未挂=旧运行态整页死面·死证双证:
      work/ddcp357/357_legacy_probe.log 三形谱系+work/ddcp357/357_legacy_page_probe.log
      7/7 8091 实拍)。原活件断言版留底 work/ddcp359/ui347_pre359.py.bak
      (md5=6a95477d422adf9a67a1f7988f3ff6e7)·diff 随回执。
运行: python3 scripts/ddcp347/ui347.py (自仓根可复跑·stdout-only)
"""
import json, pathlib, re, subprocess, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8080"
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

# ══ S0 纯读基线(319 先例形: 无 DELETE 循环=零自产域如实申报·基线先拍) ══
SEQS = ["seq_ab01_aab001", "seq_ab01_child_seq"]
def seqsnap(s):
    v = (psql(f"SELECT last_value, is_called FROM {s}") or "0|f").split("|")
    return int(v[0]) + (1 if len(v) > 1 and v[1] == "t" else 0)
SEQ0 = {s: seqsnap(s) for s in SEQS}
MAXID0 = int(psql("SELECT coalesce(max(id),0) FROM wb_audit_log"))
T0 = {t: int(psql(f"SELECT count(*) FROM {t}")) for t in ["ab01", "ab01_child"]}
check("S0-read-baseline", "PGERR" not in json.dumps(T0),
      f"纯读基线先拍([359 修订] 零夹具零 DELETE 循环=零自产域·319 纯读面先例)"
      f"·T0={json.dumps(T0)}·seq0={json.dumps(SEQ0)}·maxid0={MAXID0}")

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(viewport={"width": 1600, "height": 1000})
    pg = ctx.new_page()
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:200]))
    def on_req(r):   # 345 课: Request 本体 r.method 判 POST
        try:
            u = r.url
            if r.method == "POST" and ("/proc/" in u or "/interaction/" in u):
                CAP.setdefault("POST", []).append(f"{r.method} {urllib.parse.unquote(u)[-80:]}")
            elif r.method == "GET" and ("/interaction/" in u or "/wb/azaa" in u):
                CAP.setdefault("GET", []).append(f"GET {urllib.parse.unquote(u)[-80:]}")
        except Exception:
            pass
    pg.on("request", on_req)

    # ══ U0 真点击顶层「单位维护」→面壳存在+面内活件全零(门关形) ══
    pg.goto(f"{BASE}/?tab=approval", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1200)
    posts0, gets0 = list(CAP.get("POST", [])), list(CAP.get("GET", []))   # 页加载期基线(他 pane 自动 load 与本断言无关)
    pg.get_by_role("tab", name="单位维护").click()
    pg.wait_for_timeout(1000)
    pane = pg.locator("#pane-azaa")
    n_grid = pane.locator(".el-table__row").count()
    n_search = pane.get_by_role("button", name="查询").count()
    n_add = pane.get_by_role("button", name="新增单位信息").count()
    n_save = pane.get_by_role("button", name="保存", exact=True).count()
    n_contact = pane.get_by_role("button", name="联系人").count()
    n_file = pane.get_by_role("button", name="附件管理").count()
    check("U0-pane-shell-gate-closed", pane.count() >= 1 and n_grid == 0 and n_search == 0
          and n_add == 0 and n_save == 0 and n_contact == 0 and n_file == 0,
          f"#pane-azaa 面壳 count={pane.count()}>=1(页签开=旧 8091 实拍页开一致)"
          f"·网格行={n_grid}(预期 0=零 loadAz 载行)·查询键={n_search}·新增单位信息={n_add}"
          f"·保存={n_save}·联系人={n_contact}·附件管理={n_file}(全预期 0=azaaOn v-if 门关"
          f"·旧侧运行态整页死面八 connect 全未挂=活件零·work/ddcp357/357_legacy_page_probe.log)")

    # ══ U1 进页签零 GET 零 POST(onTab 短路·旧运行态零业务请求一致) ══
    pg.wait_for_timeout(800)
    posts_u1 = [x for x in CAP.get("POST", []) if x not in posts0]
    gets_u1 = [x for x in CAP.get("GET", []) if x not in gets0]
    check("U1-tab-zero-request", not posts_u1 and not gets_u1,
          f"窗口期 POST={posts_u1}(预期 0=零 proc/interaction)·GET={gets_u1}"
          f"(预期 0=onTab :931 azaaOn=false 短路零 loadAz·旧运行态八 connect 全未挂"
          f"零请求一致·widget parse 自动 getRootTree 空取系旧侧 E4 复现源=新侧无此域)")

    # ══ U2 维护入口不可达(原活件断言随门关休眠) ══
    posts2 = list(CAP.get("POST", []))
    pg.wait_for_timeout(600)
    posts_u2 = [x for x in CAP.get("POST", []) if x not in posts2]
    n2re = (pane.get_by_role("button", name="新增单位信息").count()
            + pane.get_by_role("button", name="保存", exact=True).count()
            + pane.get_by_role("button", name="联系人").count()
            + pane.get_by_role("button", name="附件管理").count())
    check("U2-entries-unreachable", n2re == 0 and not posts_u2,
          f"四维护键 DOM 计数合计={n2re}(预期 0=入口不可达·原 U1-U6 活件断言随门关休眠"
          f"=旧侧镜像: 旧保存键 DOM 在而 connect 未挂点击零响应·新侧键不在 DOM=v-if 同旨)"
          f"·窗口期 POST={posts_u2}(预期 0)")

    # ══ U3 数据面通道活维持申报(registry 在册=probe347 API 层实弹维持) ══
    reg = urllib.request.urlopen(f"{BASE}/interaction/registry", timeout=30).read()
    reg_txt = reg.decode("utf-8")
    need = ["REQ-azaa_cont-ab01Store-query", "REQ-azaa_cont-ab01Store-Update",
            "REQ-azaa_dialog_contact-ab07Store-query", "REQ-azaa_dialog_contact-ab07Store-save"]
    got = [k for k in need if k in reg_txt]
    r_next = urllib.request.urlopen(f"{BASE}/wb/azaa-next-aab00a", timeout=30)
    check("U3-dataplane-alive", len(got) == len(need) and r_next.status == 200,
          f"registry 四 REQ 在册={got}({len(got)}/{len(need)})·/wb/azaa-next-aab00a GET"
          f" http={r_next.status}(通道活)=[359 修订] 数据面通道活维持(351 M23 判死同构:"
          f" UI 入口死≠数据面死·probe347 API 层实弹维持 21/21 照跑)")

    # ══ U12 console 零 pageerror ══
    check("U12-console", not errs, f"pageerror={errs}(预期空=门关后 Vue 面零渲染错误"
          f"·旧侧 pageerror userTrees.getDataStore is not a function 不再现于新侧)")

# ══ S9 SWEEP 只读不变式+seq 账平全零+audit 段内 0 ══
SEQ9 = {s: seqsnap(s) for s in SEQS}
T9 = {t: int(psql(f"SELECT count(*) FROM {t}")) for t in ["ab01", "ab01_child"]}
aud_n = int(psql(f"SELECT count(*) FROM wb_audit_log WHERE id>{MAXID0}"))
check("S9-sweep-readonly", T9 == T0,
      f"只读不变式 ab01 {T0['ab01']}→{T9['ab01']}·ab01_child {T0['ab01_child']}→{T9['ab01_child']}"
      f"(前后等=零自产域·零写面·SWEEP 无夹具域可清=纯读面 319 先例申报)")
check("S9-seq-audit", all(SEQ9[s] == SEQ0[s] for s in SEQS) and aud_n == 0,
      f"seq 账平={ {s: SEQ9[s]-SEQ0[s] for s in SEQS} }(预期全零=零发号)"
      f"·audit 段内={aud_n}(预期 0=纯读面零 POST·audit 留痕不清场)")

ALL = all(S.values())
print(f"\n== ui347 {sum(S.values())}/{len(S)} {'ALL PASS' if ALL else 'FAIL'}")
raise SystemExit(0 if ALL else 1)
