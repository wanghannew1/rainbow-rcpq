# -*- coding: utf-8 -*-
"""ui347.py — 347 批(波B azaa 树维护·I065 P3 新增腿)T2 第二层 UI 级实弹·playwright 真点击
(ui345 形制延续·315/317/321 课形制: #pane-* 选择器/真点击顶层页签/网关计数如实)

腿册([单413 修订] 页签复活在册形=纯读面形制 319 先例·零夹具零 DELETE 循环=零自产域如实申报):
  S0  纯读基线先拍: ab01/ab01_child 行数 T0+audit maxid+seq snap(零写面·零消耗)
  U0  [单413 修订] 「单位维护」页签复活在册(tab count=1+#pane-azaa count=1)
      ——用户 2026-12-15「ok」直令复活(azaaOn=false→true 一处·页签+仿旧菜单叶双层同启)
      ·388 用户直令(2026-12-14 隐藏)被取代·证据链=388 commit 61a94d8+391 回执联动行
      +105 归档「复活即可点」(I065 §⑬ 修订史留档)
  U1  [388 断言留用·413 文案] unitfile 挂载窗口零 azaa 域 GET 零 POST(惰性维持:
      页签复活但 loadAz 仅 onTab/深链接触发·挂载默认落 azab 同 388 形)
  U2  [单413 修订] 四维护键(「新增单位信息」「保存」「联系人」「附件管理」)DOM 复活在册
      计数=4+窗口期零 POST(本探针纯读不点击·写腿实弹归 probe347 API 层)
  U3  [388 零修订] 数据面通道活维持申报: /interaction/registry 在册含
      REQ-azaa_cont-ab01Store-query/REQ-azaa_cont-ab01Store-Update/
      REQ-azaa_dialog_contact-ab07Store-query/save+GET /wb/azaa-next-aab00a 通道
      (=probe347 API 层实弹维持·351 M23 判死同构: UI 入口死≠数据面死)
  U12 console 零 pageerror(复活后 Vue 面零渲染错误)
  S9  SWEEP 只读不变式(ab01/ab01_child 行数前后等=零自产域)+seq 账平全零
      +audit 段内=0(纯读面·audit 留痕不清场·319 先例)
修订史: 20261216-413 单413=U0/U2 随复活翻转修订(原 388 缺席断言失实·修订史留档);
      20261214-388 单388=U0/U1 随菜单重组+用户直令再修订(azaa 面自 approval.js 拆至
      unitfile.js+页签 v-if 整体隐藏·有意差异·用户直令取代 360 面壳可见锚·I065 §⑬ 追记);
      20261214-360 单359 T2=全腿随 azaa 树面运行态门关翻案修订(回执 358 候裁 2
      终裁=案 b 门关·用户 2026-12-12 终裁「复刻锚=旧系统运行态行为·没有特殊情况」
      +azaa_cont.js page_init :12 init_tree 第一句 throw userTrees.getDataStore is
      not a function→:15-30 八 connect 全未挂=旧运行态整页死面·死证双证:
      work/ddcp357/357_legacy_probe.log 三形谱系+work/ddcp357/357_legacy_page_probe.log
      7/7 8091 实拍)。原活件断言版留底 work/ddcp359/ui347_pre359.py.bak
      (md5=6a95477d422adf9a67a1f7988f3ff6e7)·diff 随回执。
运行: python3 scripts/ddcp347/ui347.py (自仓根可复跑·stdout-only)
"""
import json, pathlib, re, subprocess, sys, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright

BASE = "http://localhost:18080"   # 单570 责令恒行随动勘形: 本地罐=18080 双旗(2026-12-25 起)·8080 旧形废
__import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
bauth.burllib(BASE)  # 单585 改④: 混合形补 urllib opener 登录(直连受保护 API 腿带会话)
# 单575 勘形: argv[1] 可选 BASE 覆盖(缺省 18080 行为不变)——守卫开实例下本探针会被 302 登录页
# 假红(电池575 本地分支传 18081 守卫关实例; 无参沿用=既有电池 437 形不变)
if len(sys.argv) > 1 and sys.argv[1].startswith("http"): BASE = sys.argv[1]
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
    __import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
    bauth.bpage(ctx, BASE)  # 单585 改④: 登录腿(context 注 cookie·守卫开罐形)
    pg = ctx.new_page()
    __import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
    bauth.bpage(pg, BASE)  # 单585 改④: 登录腿(context 注 cookie·守卫开罐形)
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

    # ══ U0 [单413 修订] 「单位维护」页签复活在册(原 388 缺席断言随复活翻转) ══
    pg.goto(f"{BASE}/?tab=unitfile", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1200)
    posts0, gets0 = list(CAP.get("POST", [])), list(CAP.get("GET", []))   # 页加载期基线(他 pane 自动 load 与本断言无关)
    n_tab = pg.get_by_role("tab", name="单位维护").count()
    pane = pg.locator("#pane-azaa")
    check("U0-tab-element-present-revived", n_tab == 1 and pane.count() == 1,
          f"「单位维护」页签 count={n_tab}(预期 1)·#pane-azaa count={pane.count()}(预期 1)"
          f"=单413(2026-12-16)用户 2026-12-15「ok」直令复活(azaaOn=false→true 一处·页签+仿旧"
          f"菜单叶双层同启)·388 用户直令(2026-12-14 隐藏)被取代·证据链 61a94d8+391 回执+105 归档")

    # ══ U1 [388 修订→413 文案] unitfile 挂载窗口零 azaa 域 GET 零 POST(惰性维持:
    #     页签复活但 loadAz 仅 onTab/深链接触发=挂载窗口仍零 azaa 请求·默认落 azab) ══
    pg.wait_for_timeout(800)
    posts_u1 = [x for x in CAP.get("POST", []) if x not in posts0]
    gets_u1 = [x for x in CAP.get("GET", []) if x not in gets0]
    check("U1-zero-azaa-request", not posts_u1 and not gets_u1,
          f"窗口期 POST={posts_u1}(预期 0=零 proc/interaction)·GET={gets_u1}"
          f"(预期 0=azaa 惰性载入 onTab 才 loadAz·挂载默认落 azab 同 388 形)")

    # ══ U2 [单413 修订] 四维护键 DOM 复活在册+未选行置灰门形态+零 POST(原「不可达」随复活翻转;
    #     计数用 locator has_text=get_by_role 默认 exclude hidden 非活动 pane 全隐=run1 FAIL 定谳) ══
    posts2 = list(CAP.get("POST", []))
    pg.wait_for_timeout(600)
    posts_u2 = [x for x in CAP.get("POST", []) if x not in posts2]
    n2re = (pane.locator("button", has_text="新增单位信息").count()
            + pane.locator("button", has_text="保存").count()
            + pane.locator("button", has_text="联系人").count()
            + pane.locator("button", has_text="附件管理").count())
    dis_st = pane.evaluate("""() => [...document.querySelectorAll('#pane-azaa button')]
        .filter(b => ['新增单位信息','保存','联系人','附件管理'].includes(b.textContent.trim()))
        .map(b => b.textContent.trim() + ':' + b.disabled)""")
    check("U2-entries-present-revived",
          n2re == 4 and not posts_u2
          and "保存:true" in dis_st and "联系人:true" in dis_st   # 保存恒灰=单435(2026-12-16 用户直令·H12 修复前停用); 联系人未选行灰=旧活件门族
          and "新增单位信息:false" in dis_st and "附件管理:true" in dis_st,  # 新增可点·附件恒灰(未接线如实)
          f"四维护键 DOM 计数合计={n2re}(预期 4=复活后 pane 渲染键在 DOM·本探针纯读不点击"
          f"=写腿实弹归 probe347 API 层)·置灰门形态={dis_st}(保存恒灰=单435 禁灰·"
          f"联系人未选行灰=旧门·新增活·附件恒灰=未接线)·窗口期 POST={posts_u2}(预期 0)")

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
    check("U12-console", not errs, f"pageerror={errs}(预期空=复活后 Vue 面零渲染错误"
          f"·旧侧 pageerror userTrees.getDataStore is not a function 不再现于新侧)")

# ══ S9 SWEEP 只读不变式+seq 账平全零+audit 段内 0 ══
SEQ9 = {s: seqsnap(s) for s in SEQS}
T9 = {t: int(psql(f"SELECT count(*) FROM {t}")) for t in ["ab01", "ab01_child"]}
aud_n = int(psql(f"SELECT count(*) FROM wb_audit_log WHERE id>{MAXID0} AND action NOT LIKE 'auth:%'"))  # 单585 改④: 排除登录腿 auth 行(纯读面断言=业务 POST 数)
check("S9-sweep-readonly", T9 == T0,
      f"只读不变式 ab01 {T0['ab01']}→{T9['ab01']}·ab01_child {T0['ab01_child']}→{T9['ab01_child']}"
      f"(前后等=零自产域·零写面·SWEEP 无夹具域可清=纯读面 319 先例申报)")
check("S9-seq-audit", all(SEQ9[s] == SEQ0[s] for s in SEQS) and aud_n == 0,
      f"seq 账平={ {s: SEQ9[s]-SEQ0[s] for s in SEQS} }(预期全零=零发号)"
      f"·audit 段内={aud_n}(预期 0=纯读面零 POST·audit 留痕不清场)")

ALL = all(S.values())
print(f"\n== ui347 {sum(S.values())}/{len(S)} {'ALL PASS' if ALL else 'FAIL'}")
raise SystemExit(0 if ALL else 1)
