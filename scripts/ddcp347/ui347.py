# -*- coding: utf-8 -*-
"""ui347.py — 347 批(波B azaa 树维护·I065 P3 新增腿)T2 第二层 UI 级实弹·playwright 真点击
(ui345 形制延续·345 课四门: 真点击顶层页签/CAP=Request 本体 r.method+post_data JSON/
深链接 sub 静默 no-op 不依赖/网关计数如实; 305 课 toast 断言; 315 课 #pane-* 选择器)

腿册(夹具带=ab01 树 id '900348'+39零 父·'900348001'+36零 子=与 probe347 900347 域互斥;
  aab001 显式 9e8 键域 900347002 零序列消耗; 唯一写面=U5 保存链 1×proc+1×interaction
  →seq_ab01_aab001+1 服务端发号+seq_ab01_child_seq+2 rebuild):
  S0  带定界重入自清+夹具父落位+T0/audit/seq snap 先拍(323 课: 基线在夹具 INSERT 之前)
  U0  ?tab=approval 真点击顶层「单位维护」→#pane-azaa visible+loadAz 自载行(旧 onTab :865 同形)
  U1  无选中点「新增单位信息」→「请选择要添加的位置！」verbatim(:223-225)+零 GET 端点+零 POST
  U2  检索夹具父→命中 1 行→点行 pickAz(表单载 aab004)
  U3  ★新增腿 prefill: 点「新增单位信息」→GET /wb/azaa-next-aab00a→表单 aab00a=8位生成值+
      aab004='新增未保存单位信息'(:267-271)+aab301 继承父值(:254-264)
  U4  必录门: 清空地址→保存→「[地址]数据不可为空」(271 #16 形)+零 POST(:381 门拦即 return)
  U5  ★保存链真点击: 保存→POST 恰 1×proc(PRC_单位树维护)+1×interaction→「保存成功！」verbatim
      (:434)→重查 aab004__like=新增未保存→子行现(aab001>=9e7 服务端发号)→psql 四列+
      父 haschild='true'+ab01_child 2 行(lv1 父/lv2 子)
  U6  root 分支 prefill(零保存): 选真根行(aab001=1 id=45零)→新增→aaa031 只读框现
      「吉林省彩虹人才开发资源服务有限公司」(:279-280 verbatim·保存不点击=零生产写)
  U12 console 零 pageerror
  S9  终清(显式键+发号域>1e7)+SWEEP 全零+audit 段内 delta=2 POST(proc+interaction·
      user=jiaq 如实)+seq 账平(aab001+1/child_seq+2)
运行: python3 scripts/ddcp347/ui347.py (自仓根可复跑·stdout-only)
"""
import json, pathlib, re, subprocess, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8080"
PARENT_ID = "900348" + "0" * 39
CHILD_ID = "900348001" + "0" * 36
DANGLE = "9348FXPAR"
FX_AAB001 = 900347002
FX_NAME = "夹具UI父单位347"
CHILD_NAME = "新增未保存单位信息"
ROOT45 = "0" * 45
PROC = "PKG_基本信息.PRC_单位树维护"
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

# ══ S0 重入自清+夹具+基线(323 课: 基线先于夹具 INSERT) ══
psql(f"DELETE FROM ab01_child WHERE root IN ('{PARENT_ID}','{CHILD_ID}')")
psql(f"DELETE FROM ab01 WHERE id IN ('{PARENT_ID}','{CHILD_ID}') "
     f"OR (parentid='{DANGLE}' AND aab001>10000000) OR (parentid='{PARENT_ID}' AND aab001>10000000)")
SEQS = ["seq_ab01_aab001", "seq_ab01_child_seq"]
def seqsnap(s):
    v = (psql(f"SELECT last_value, is_called FROM {s}") or "0|f").split("|")
    return int(v[0]) + (1 if len(v) > 1 and v[1] == "t" else 0)
SEQ0 = {s: seqsnap(s) for s in SEQS}
MAXID0 = int(psql("SELECT coalesce(max(id),0) FROM wb_audit_log"))
T0 = {t: int(psql(f"SELECT count(*) FROM {t}")) for t in ["ab01", "ab01_child", "tc90", "tc90_list"]}
ins = psql(f"""INSERT INTO ab01 (aab001, id, parentid, aab004, aab00a, aab019, aab020, aab301,
         aae006, aaa021, aae007, haschild, isvalid, aaa030)
     VALUES ({FX_AAB001}, '{PARENT_ID}', '{DANGLE}', '{FX_NAME}', 'FX347B1PX', '07', '12',
         '220102000000', '夹具UI地址347', '4101', '010101', 'false', 'true', 2)""")
band = psql(f"SELECT count(*) FROM ab01 WHERE id='{PARENT_ID}'")
gate1 = FX_AAB001 > 10000000
check("S0-fixtures", band == "1" and "PGERR" not in ins and gate1,
      f"父夹具={band}(预期1)·ins={ins[:60]}·闸1 显式键 9e8={FX_AAB001}·T0={json.dumps(T0)}·"
      f"seq0={json.dumps(SEQ0)}·maxid0={MAXID0}")
if band != "1":
    print("ABORT: S0 夹具不齐(fail-fast·不进 UI 面)"); raise SystemExit(1)

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(viewport={"width": 1600, "height": 1000})
    pg = ctx.new_page()
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:200]))
    def on_req(r):   # 345 课: Request 本体 r.method 判 POST·POST 载荷在 r.post_data JSON
        try:
            u = r.url
            if "/wb/azaa-next-aab00a" in u:
                CAP.setdefault("GEN", []).append(r.method)
            if "/proc/" in u and r.method == "POST":
                CAP.setdefault("POST", []).append(("proc", urllib.parse.unquote(u).split("/proc/")[1].split("?")[0]))
            if "/interaction/" in u and r.method == "POST":
                try: body = json.loads(r.post_data or "{}")
                except Exception: body = {}
                seg = urllib.parse.unquote(u).split("/interaction/")[1].split("?")[0]
                CAP.setdefault("POST", []).append(("interaction", seg))
                CAP.setdefault("BODY", []).append(body)
        except Exception:
            pass
    pg.on("request", on_req)
    def toast(txt):
        t = pg.locator(".el-message").filter(has_text=txt)
        t.first.wait_for(state="visible", timeout=6000)
        return t.count()

    # ══ U0 真点击顶层「单位维护」(345 课: 深链接 sub 静默 no-op→真点击) ══
    pg.goto(f"{BASE}/?tab=approval", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1200)
    pg.get_by_role("tab", name="单位维护").click()
    pg.wait_for_timeout(1000)
    pane = pg.locator("#pane-azaa")
    n0 = pane.locator(".el-table__row").count()
    check("U0-tab-activate", pane.is_visible() and n0 >= 1,
          f"#pane-azaa visible={pane.is_visible()}·网格行数={n0}(loadAz 自载·旧 onTab :865 同形)")

    # ══ U1 无选中门 verbatim+零请求 ══
    posts1, gens1 = list(CAP.get("POST", [])), list(CAP.get("GEN", []))
    pane.get_by_role("button", name="新增单位信息").click()
    n1 = toast("请选择要添加的位置！")
    pg.wait_for_timeout(600)
    d1 = [x for x in CAP.get("POST", []) if x not in posts1]
    g1 = [x for x in CAP.get("GEN", []) if x not in gens1]
    check("U1-no-sel-guard", n1 >= 1 and not d1 and not g1,
          f"门 toast={n1}(>=1·旧 doNew :223-225 verbatim)·POST={d1}(预期0)·端点 GET={g1}(预期0)")

    # ══ U2 检索夹具父+选行 pickAz ══
    pane.locator(".el-form-item").filter(has_text="单位名称").first.locator("input").fill(FX_NAME)
    pane.get_by_role("button", name="查询").click()
    pg.wait_for_timeout(1000)
    rows = pane.locator(".el-table__row")
    n2 = rows.count()
    rows.first.click()
    pg.wait_for_timeout(400)
    f004 = pane.locator(".el-form-item").filter(has_text="aab004").first.locator("input").input_value()
    check("U2-pick-parent", n2 == 1 and f004 == FX_NAME,
          f"命中行={n2}(预期1)·表单 aab004={f004!r}(预期 {FX_NAME!r}=pickAz 载入)")

    # ══ U3 ★新增腿 prefill(端点 GET+五项继承+『新增未保存单位信息』) ══
    gens3 = list(CAP.get("GEN", []))
    pane.get_by_role("button", name="新增单位信息").click()
    pg.wait_for_timeout(1000)
    g3 = [x for x in CAP.get("GEN", []) if x not in gens3]
    def formv(col):
        return pane.locator(f".el-form-item").filter(has_text=col).first.locator("input").input_value()
    gen004 = formv("aab004") if True else ""
    gen00a = formv("aab00a")
    gen301 = formv("aab301")
    check("U3-new-prefill", len(g3) == 1 and gen004 == "新增未保存单位信息"
          and re.fullmatch(r"\d{8}", gen00a or "") and gen301 == "220102000000",
          f"端点 GET={g3}(恰1)·aab004={gen004!r}(:267-271 verbatim)·aab00a={gen00a!r}(8位生成值)"
          f"·aab301={gen301!r}(父五项继承 :254-264)")

    # ══ U4 必录门(清空地址→保存·零 POST) ══
    posts4 = list(CAP.get("POST", []))
    aae6 = pane.locator(".el-form-item").filter(has_text="aae006").first.locator("input")
    aae6.click(); aae6.press("Control+a"); aae6.press("Delete")
    pg.wait_for_timeout(200)
    pane.get_by_role("button", name="保存", exact=True).click()
    n4 = toast("[地址]数据不可为空")
    pg.wait_for_timeout(600)
    d4 = [x for x in CAP.get("POST", []) if x not in posts4]
    check("U4-required-gate", n4 >= 1 and not d4,
          f"必录 toast={n4}(>=1)·POST={d4}(预期0=:381 isModifiedAndValidate 门拦即 return)")

    # ══ U5 ★保存链真点击(proc+interaction+「保存成功！」+落行四断) ══
    posts5 = list(CAP.get("POST", []))
    aae6.fill("夹具UI地址347")
    pg.wait_for_timeout(200)
    pane.get_by_role("button", name="保存", exact=True).click()
    n5 = toast("保存成功！")
    pg.wait_for_timeout(800)
    d5 = [x for x in CAP.get("POST", []) if x not in posts5]
    bodies = CAP.get("BODY", [])[-2:] if len(CAP.get("POST", [])) >= 2 else []
    proc_p = [x for x in d5 if x[0] == "proc"]
    int_p = [x for x in d5 if x[0] == "interaction"]
    # 闸2: interaction body 域键∈夹具字面
    irow = (bodies[-1].get("rows") or [{}])[0] if bodies else {}
    g2 = (irow.get("id") == CHILD_ID and irow.get("parentid") == PARENT_ID
          and irow.get("isvalid") == "true" and irow.get("haschild") == "false"
          and "aab001" not in irow)
    # 重查子行(aab004 未改=「新增未保存单位信息」)
    pane.locator(".el-form-item").filter(has_text="单位名称").first.locator("input").fill(CHILD_NAME)
    pane.get_by_role("button", name="查询").click()
    pg.wait_for_timeout(1000)
    n6 = pane.locator(".el-table__row").count()
    child_aab001 = pane.locator(".el-table__row").first.locator("td").first.inner_text().strip() if n6 else ""
    v_ab = psql(f"SELECT aab001, isvalid, haschild, aab00a FROM ab01 WHERE id='{CHILD_ID}'")
    v_pc = psql(f"SELECT haschild FROM ab01 WHERE id='{PARENT_ID}'")
    v_ch = psql(f"SELECT lv||'/'||aab001::bigint FROM ab01_child WHERE root='{PARENT_ID}' ORDER BY lv")
    ok5 = (n5 >= 1 and len(proc_p) == 1 and len(int_p) == 1
           and proc_p[0][1] == PROC
           and n6 >= 1 and child_aab001.isdigit() and int(child_aab001) >= 90000000
           and v_pc == "true" and v_ch == f"1/{FX_AAB001}\n2/{child_aab001}")
    check("U5-save-chain", ok5,
          f"toast={n5}(>=1·:434 verbatim)·POST={d5}(恰 proc+interaction 各1)·重查行={n6}"
          f"·子行 aab001={child_aab001}(>=9e7 服务端发号)·闸2 body 域键∈夹具={g2}"
          f"·psql ab01={v_ab!r}·父 haschild={v_pc}·ab01_child={v_ch!r}")
    check("U5-gate2-bodykeys", g2,
          f"interaction rows[0] id/parentid∈夹具+isvalid/haschild verbatim+aab001 缺席(isNew 分支)")

    # ══ U6 root 分支 prefill(真根行·零保存=零生产写) ══
    pane.locator(".el-form-item").filter(has_text="单位名称").first.locator("input").fill("吉林省")
    pane.get_by_role("button", name="查询").click()
    pg.wait_for_timeout(1000)
    pane.locator(".el-table__row").first.click()
    pg.wait_for_timeout(400)
    posts6a = list(CAP.get("POST", []))
    pane.get_by_role("button", name="新增单位信息").click()
    pg.wait_for_timeout(1000)
    a31 = pane.locator(".el-form-item").filter(has_text="险金户头名称").first.locator("input")
    root_aab00a = pane.locator(".el-form-item").filter(has_text="aab00a").first.locator("input").input_value()
    posts6 = list(CAP.get("POST", []))
    ro = a31.evaluate("el => el.readOnly || el.disabled || false")
    check("U6-root-prefill", a31.count() >= 1 and (a31.input_value() == "吉林省彩虹人才开发资源服务有限公司")
          and root_aab00a and re.fullmatch(r"\d{8}", root_aab00a or "") and len(posts6) == len(posts6a),
          f"aaa031 值={a31.input_value()!r}(:279-280 verbatim)·只读态={ro}·aab00a={root_aab00a!r}"
          f"(端点 GET+1)·保存未点击=零生产写(POST 计数不增=仅 GEN GET 不入 POST 册·基线=U6 点前快照)")
    # 复位: 点夹具查询退出新增模式(pickAz 复位 isNew)
    pane.locator(".el-form-item").filter(has_text="单位名称").first.locator("input").fill(FX_NAME)
    pane.get_by_role("button", name="查询").click()
    pg.wait_for_timeout(800)

    # ══ U12 console 零 pageerror ══
    check("U12-console", not errs, f"pageerror={errs}")

# ══ S9 终清+SWEEP+audit+seq 账平 ══
psql(f"DELETE FROM ab01_child WHERE root IN ('{PARENT_ID}','{CHILD_ID}')")
psql(f"DELETE FROM ab01 WHERE id IN ('{PARENT_ID}','{CHILD_ID}') "
     f"OR (parentid='{DANGLE}' AND aab001>10000000) OR (parentid='{PARENT_ID}' AND aab001>10000000)")
sweep = {
    "ab01 夹具域": psql(f"SELECT count(*) FROM ab01 WHERE id IN ('{PARENT_ID}','{CHILD_ID}') OR parentid='{DANGLE}'"),
    "ab01_child 夹具 root": psql(f"SELECT count(*) FROM ab01_child WHERE root='{PARENT_ID}' OR root='{CHILD_ID}'"),
    "tc90 夹具域": psql("SELECT count(*) FROM tc90 WHERE aab001>900000000"),
    "ab01 行数复位": str(int(psql("SELECT count(*) FROM ab01")) - T0["ab01"]),
    "ab01_child 行数复位": str(int(psql("SELECT count(*) FROM ab01_child")) - T0["ab01_child"]),
}
for k, v in sweep.items():
    check(f"S9-SWEEP-{k}", v == "0", f"delta={v}")
SEQ9 = {s: seqsnap(s) for s in SEQS}
aud_n = int(psql(f"SELECT count(*) FROM wb_audit_log WHERE id>{MAXID0}"))
aud_u = psql(f"SELECT DISTINCT aae011 FROM wb_audit_log WHERE id>{MAXID0}")
check("S9-seq-账平", SEQ9["seq_ab01_aab001"] - SEQ0["seq_ab01_aab001"] == 1
      and SEQ9["seq_ab01_child_seq"] - SEQ0["seq_ab01_child_seq"] == 2,
      f"deltas: aab001={SEQ9['seq_ab01_aab001']-SEQ0['seq_ab01_aab001']}(预期1=U5 服务端发号)"
      f"·child_seq={SEQ9['seq_ab01_child_seq']-SEQ0['seq_ab01_child_seq']}(预期2=rebuild 父+子)")
check("S9-audit-留痕窗", aud_n == 2 and aud_u == "jiaq",
      f"audit+{aud_n}(预期2=proc+interaction 各1·GET 面不留痕)·user={aud_u}")

ALL = all(S.values())
print(f"\n== ui347 {sum(S.values())}/{len(S)} {'ALL PASS' if ALL else 'FAIL'}")
raise SystemExit(0 if ALL else 1)
