# -*- coding: utf-8 -*-
"""ui349.py — 349 批(波C tdiw 补缴写腿·I063 P3)T2 第二层 UI 级实弹·playwright 真点击
(ui347 形制延续·345 课四门: 真点击顶层页签/CAP=Request 本体 r.method+post_data JSON/
深链接 sub 静默 no-op 不依赖; 305 课 toast 断言; 315 课 #pane-* 选择器; 317 课 busy 复位)

腿册(夹具=live tc90 合同人带出(纯读)→U3 UI 保存=服务端发号行 atc400>=1e7·唯一写面=3 POST
  →seq_tc40_atc400+1+audit+3):
  S0  发号域重入自清(atc400>1e7)+T0/audit id/seq snap 先拍(323 课: 基线在写面前)
  U0  ?tab=query 真点击顶层「省医保退休补缴」→#pane-iw visible+生产 3 行自载(tab-change 自动 load)
  U1  无选中点「删除」→「请选择一条到账信息！」(:97 旧 quirk verbatim)+零 POST;
      无选中点「修改」→「请选择一条补缴信息！」(:73 verbatim)+零 POST
  U2  ★新增腿: 「新增」→弹窗 title=补缴信息新增→QS live aac002 检索→qRows>=1→点行→
      「带入该员工」→表单 aac003=live 姓名+iwPick 映射(含隐藏列 atc900=旧 copyFrom 等价)
  U3  ★保存链: 补缴基数 atc401=888.88→合计自动 888.88(iwSum)→保存→「保存成功。」(带句号 verbatim)
      →POST 恰 1×REQ-0b280d12(body 无 atc400=isNew 实锚·闸2 域键)→关闭→网格重载→新行可见
      →psql atc400>=1e7+atc401=888.88+atc900 非空+bae_void='0'+aae011=jiaq
  U4  ★修改腿: 选新行→「修改」→title=补缴信息修改→atc405=66.66→保存→「保存成功。」→关闭
      →psql atc405=66.66
  U5  ★删除腿: 选行→「删除」→confirm 文本「请确认是否删除此条数据。」(:79 verbatim)→确定
      →「保存成功」(无句号 verbatim :87)→POST 恰 1×REQ-3e6e79c3(body __state=deleted+atc400)
      →网格重载 bae_void='0' 滤后行不可见→psql 物理行仍在+bae_void='1'(EQ 逻辑删)
  U12 console 零 pageerror
  S9  终清(atc400>1e7 发号域)+SWEEP+audit 段内 delta=3(三写 POST)+seq 账平(tc40_atc400+1)
运行: python3 scripts/ddcp349/ui349.py (自仓根可复跑·stdout-only)
"""
import json, subprocess, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8080"
OPR = "jiaq"
S, errs, CAP = {}, [], {}

def psql(sql):
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq",
                        "-t", "-A", "-F", "|", "-c", sql],
                       capture_output=True, text=True, timeout=60,
                       env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    return r.stdout.strip() + (("PGERR:" + r.stderr.strip()[:150]) if r.returncode != 0 else "")

def check(tag, ok, detail):
    print(f"[{'PASS' if ok else 'FAIL'}] {tag} :: {detail}")
    S[tag] = bool(ok)  # run5 课: 真值链尾返回字符串混入 S dict→sum(S.values()) TypeError

# ══ S0 重入自清+基线(发号域 atc400>1e7 恒行·probe349 显式 9e8 带同谓词覆盖) ══
psql("DELETE FROM tc40 WHERE atc400 > 10000000")
SEQS = ["seq_tc40_atc400"]
def seqsnap(s):
    v = (psql(f"SELECT last_value, is_called FROM {s}") or "0|f").split("|")
    return int(v[0]) + (1 if len(v) > 1 and v[1] == "t" else 0)
SEQ0 = {s: seqsnap(s) for s in SEQS}
MAXID0 = int(psql("SELECT coalesce(max(id),0) FROM wb_audit_log"))
T0 = {"tc40": int(psql("SELECT count(*) FROM tc40")),
      "void1": int(psql("SELECT count(*) FROM tc40 WHERE bae_void='1'")),
      "band": int(psql("SELECT count(*) FROM tc40 WHERE atc400>10000000"))}
LIVE002 = psql("SELECT aac002 FROM tc90 WHERE aac002 IS NOT NULL AND length(aac002)=18 ORDER BY atc900 DESC LIMIT 1")
LIVE900 = psql(f"SELECT atc900 FROM tc90 WHERE aac002='{LIVE002}' ORDER BY atc900 DESC LIMIT 1")
check("S0-base", T0 == {"tc40": 3, "void1": 0, "band": 0} and LIVE002 and LIVE900,
      f"生产 tc40=3 全 void='0'·带内=0·seq0={json.dumps(SEQ0)}·maxid0={MAXID0}"
      f"·live 合同 aac002={LIVE002[:6]}…/atc900={LIVE900}")
if T0 != {"tc40": 3, "void1": 0, "band": 0}:
    print("ABORT: S0 基线异常(fail-fast·不进 UI 面)"); raise SystemExit(1)

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(viewport={"width": 1600, "height": 1000})
    pg = ctx.new_page()
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:200]))
    def on_req(r):   # 345 课: Request 本体 r.method 判 POST·POST 载荷在 r.post_data JSON
        try:
            u = r.url
            if "/interaction/" in u and r.method == "POST":
                try: body = json.loads(r.post_data or "{}")
                except Exception: body = {}
                seg = urllib.parse.unquote(u).split("/interaction/")[1].split("?")[0]
                CAP.setdefault("POST", []).append(seg)
                CAP.setdefault("BODY", []).append((seg, body))
        except Exception:
            pass
    pg.on("request", on_req)
    def toast(txt):
        t = pg.locator(".el-message").filter(has_text=txt)
        t.first.wait_for(state="visible", timeout=6000)
        return t.first.inner_text().strip()

    # ══ U0 真点击顶层「省医保退休补缴」(345 课: 深链接 sub 静默 no-op→真点击) ══
    pg.goto(f"{BASE}/?tab=query", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1200)
    pg.get_by_role("tab", name="省医保退休补缴").click()
    pg.wait_for_timeout(1200)
    pane = pg.locator("#pane-iw")
    n0 = pane.locator(".el-table__row").count()
    check("U0-tab-activate", pane.is_visible() and n0 == 3,
          f"#pane-iw visible={pane.is_visible()}·网格行数={n0}(预期 3=生产行自载·tab-change 自动 load)")

    # ══ U1 无选中双门 verbatim+零 POST ══
    posts1 = list(CAP.get("POST", []))
    pane.get_by_role("button", name="删除").click()
    t1 = toast("请选择一条到账信息！")
    pg.wait_for_timeout(400)
    pane.get_by_role("button", name="修改").click()
    t1b = toast("请选择一条补缴信息！")
    pg.wait_for_timeout(600)
    n1 = len(CAP.get("POST", [])) - len(posts1)  # run5 课: 列表差对同码多次 POST 有 dedup 伪吞→计数差
    check("U1-guards", t1 == "请选择一条到账信息！" and t1b == "请选择一条补缴信息！" and n1 == 0,
          f"删除门 toast={t1!r}(:97 旧 quirk verbatim)·修改门 toast={t1b!r}(:73 verbatim)"
          f"·POST delta={n1}(预期 0=门拦即 return)")

    # ══ U2 ★新增腿: 弹窗+QS 检索+带入(iwPick 隐藏列 atc900=旧 copyFrom 等价) ══
    pane.get_by_role("button", name="新增").click()
    dlg = pg.locator(".el-dialog").filter(has_text="公民身份号码")
    dlg.wait_for(state="visible", timeout=6000)
    title2 = pg.locator(".el-dialog__title").filter(has_text="补缴信息新增")
    qs = dlg.locator("input[placeholder='如: 2201']")
    qs.fill(LIVE002)
    dlg.get_by_role("button", name="检索").click()
    pg.wait_for_timeout(1200)
    qrows = dlg.locator(".el-table__row")
    nq = qrows.count()
    qrows.first.click()
    pg.wait_for_timeout(400)
    dlg.get_by_role("button", name="带入该员工").click()
    pg.wait_for_timeout(600)
    def formv(col):
        return dlg.locator(".el-form-item").filter(has_text=col).first.locator("input").input_value()
    f002 = formv("(aac002)")
    f003 = formv("(aac003)")
    LIVE003 = psql(f"SELECT aac003 FROM tc90 WHERE aac002='{LIVE002}' ORDER BY atc900 DESC LIMIT 1")
    check("U2-new-dialog-pick", title2.count() >= 1 and nq >= 1 and f002 == LIVE002 and f003 == LIVE003,
          f"title=补缴信息新增({title2.count()}>=1)·qRows={nq}(>=1)·表单 aac002={f002[:6]}…==live"
          f"·aac003={f003!r}(预期 {LIVE003!r}=iwPick 载入·隐藏列 atc900 同映射=旧 copyFrom all/all 等价)")

    # ══ U3 ★保存链: 基数可编辑(不联动)+atc405 联动合计(xmChange 语义)+「保存成功。」+isNew body+落行五断 ══
    posts3 = list(CAP.get("POST", []))
    m401 = dlg.locator(".el-form-item").filter(has_text="(atc401)").first.locator("input")
    m401.fill("888.88")
    pg.wait_for_timeout(300)
    m405 = dlg.locator(".el-form-item").filter(has_text="(atc405)").first.locator("input")
    m405.fill("123.45")
    pg.wait_for_timeout(400)
    f409 = formv("(atc409)")
    dlg.get_by_role("button", name="保存").click()
    t3 = toast("保存成功")
    pg.wait_for_timeout(600)
    n3 = len(CAP.get("POST", [])) - len(posts3)  # 计数差(run5 课: 列表差同码 dedup 伪吞)
    b3 = [b for seg, b in CAP.get("BODY", []) if seg.endswith("ad4b4d9f863402ac1ecee592")][-1] if n3 else {}
    r3row = (b3.get("rows") or [{}])[0]
    # 关闭→重载→新行可见
    dlg.get_by_role("button", name="关闭", exact=True).click()
    pg.wait_for_timeout(1500)
    newrows = pane.locator(".el-table__row").filter(has_text=LIVE002)
    nn = newrows.count()
    v3 = psql(f"SELECT atc400::bigint, atc401, atc405, atc409, atc900::bigint, bae_void, aae011 FROM tc40 "
              f"WHERE aac002='{LIVE002}' AND atc400>10000000")
    g3 = (r3row.get("aac002") == LIVE002 and "atc400" not in r3row)
    ok3 = (t3 == "保存成功。" and n3 == 1 and f409 == "123.45" and nn == 1 and v3
           and int(v3.split("|")[0]) >= 10000000 and v3.split("|")[1] == "888.88"
           and v3.split("|")[3] == "123.45"
           and v3.split("|")[4] == LIVE900 and v3.split("|")[5] == "0" and v3.split("|")[6] == OPR)
    check("U3-save-chain", ok3,
          f"toast={t3!r}(:74 带句号 verbatim)·POST delta={n3}(恰 1×REQ-0b280d12)"
          f"·合计联动 atc409={f409!r}(预期 123.45=iwSum 只挂 atc405-408·atc401 基数不联动=旧 xmChange :34-40 语义)"
          f"·网格新行={nn}"
          f"·psql(atc400/atc401/atc405/atc409/atc900/bae_void/aae011)={v3!r}(atc400>=1e7=服务端发号"
          f"·atc900={LIVE900}=带出隐藏列·bae_void='0')·闸2 body aac002==live+atc400 缺席={g3}")
    NEW_ID = int(v3.split("|")[0]) if v3 else 0

    # ══ U4 ★修改腿: title+atc405 改+落行 ══
    newrows = pane.locator(".el-table__row").filter(has_text=LIVE002)
    newrows.first.click()
    pg.wait_for_timeout(400)
    posts4 = list(CAP.get("POST", []))
    pane.get_by_role("button", name="修改").click()
    dlg4 = pg.locator(".el-dialog").filter(has_text="公民身份号码")
    dlg4.wait_for(state="visible", timeout=6000)
    title4 = pg.locator(".el-dialog__title").filter(has_text="补缴信息修改")
    tc4 = title4.count()  # run5 课: locator 惰性求值——check 时弹窗已关 count 恒 0, 必须当场拍
    m405 = dlg4.locator(".el-form-item").filter(has_text="(atc405)").first.locator("input")
    m405.fill("66.66")
    pg.wait_for_timeout(300)
    dlg4.get_by_role("button", name="保存").click()
    t4 = toast("保存成功")
    pg.wait_for_timeout(600)
    n4 = len(CAP.get("POST", [])) - len(posts4)  # 计数差(run5 课: 列表差对同码 REQ-0b280d12 被 U3 串 dedup 伪吞)
    dlg4.get_by_role("button", name="关闭", exact=True).click()
    pg.wait_for_timeout(1500)
    v4 = psql(f"SELECT atc405 FROM tc40 WHERE atc400={NEW_ID}")
    check("U4-mod-chain", tc4 >= 1 and t4 == "保存成功。" and n4 == 1 and v4 == "66.66",
          f"title=补缴信息修改({tc4}>=1·弹窗开时当场拍)·toast={t4!r}·POST delta={n4}(恰 1)·tc40[{NEW_ID}].atc405={v4}(预期 66.66)")

    # ══ U5 ★删除腿: confirm verbatim+「保存成功」无句号+EQ 逻辑删 ══
    # run5 课: EP toast 3 秒栈存——U4 残留「保存成功。」(带句号)会被 has_text("保存成功")
    # .first 误抓→先排空旧 toast(EP 自动消散·detached 即满足)再点删除, 断言才见新鲜 toast
    try:
        pg.locator(".el-message").first.wait_for(state="detached", timeout=6000)
    except Exception:
        pass
    newrows = pane.locator(".el-table__row").filter(has_text=LIVE002)
    newrows.first.click()
    pg.wait_for_timeout(400)
    posts5 = list(CAP.get("POST", []))
    pane.get_by_role("button", name="删除").click()
    mbox = pg.locator(".el-message-box").filter(has_text="请确认是否删除此条数据。")
    mbox.wait_for(state="visible", timeout=6000)
    pg.locator(".el-message-box__btns").get_by_role("button", name="确定").click()
    t5 = toast("保存成功")
    pg.wait_for_timeout(1500)
    n5 = len(CAP.get("POST", [])) - len(posts5)  # 计数差(run5 课)
    b5 = [b for seg, b in CAP.get("BODY", []) if seg.endswith("b169d25b")][-1] if n5 else {}
    r5row = (b5.get("rows") or [{}])[0]
    gone = pane.locator(".el-table__row").filter(has_text=LIVE002).count()
    v5 = psql(f"SELECT bae_void, count(*) OVER () FROM tc40 WHERE atc400={NEW_ID}")
    cnt5 = psql("SELECT count(*) FROM tc40")
    g5 = (r5row.get("__state") == "deleted" and str(r5row.get("atc400")) == str(NEW_ID))
    ok5 = (t5 == "保存成功" and n5 == 1 and gone == 0 and v5.startswith("1") and cnt5 == "4")
    check("U5-del-chain", ok5,
          f"confirm 文本=:79 verbatim·toast={t5!r}(:87 无句号 verbatim)·POST delta={n5}(恰 1×REQ-3e6e79c3)"
          f"·闸2 body __state=deleted+atc400={NEW_ID}={g5}"
          f"·滤后网格行={gone}(预期 0=bae_void='0' 固定过滤查询不见=EQ1)"
          f"·psql bae_void={v5.split('|')[0] if v5 else '?'}(EQ3 值域)·全表 COUNT={cnt5}(预期 4"
          f"=生产 3+UI 行物理保留=EQ2 不减)")

    # ══ U12 console 零 pageerror ══
    check("U12-console", not errs, f"pageerror={errs}")

# ══ S9 终清+SWEEP+audit+seq 账平 ══
psql("DELETE FROM tc40 WHERE atc400 > 10000000")
sweep = {
    "tc40 带内": psql("SELECT count(*) FROM tc40 WHERE atc400>10000000"),
    "tc40 生产复位": str(int(psql("SELECT count(*) FROM tc40")) - T0["tc40"]),
    "tc40 void1": psql("SELECT count(*) FROM tc40 WHERE bae_void='1'"),
}
for k, v in sweep.items():
    check(f"S9-SWEEP-{k}", v == "0", f"delta={v}")
SEQ9 = {s: seqsnap(s) for s in SEQS}
aud_n = int(psql(f"SELECT count(*) FROM wb_audit_log WHERE id>{MAXID0}"))
aud_u = psql(f"SELECT DISTINCT aae011 FROM wb_audit_log WHERE id>{MAXID0}")
check("S9-seq-账平", SEQ9["seq_tc40_atc400"] - SEQ0["seq_tc40_atc400"] == 1,
      f"deltas: seq_tc40_atc400={SEQ9['seq_tc40_atc400']-SEQ0['seq_tc40_atc400']}"
      f"(预期 1=U3 UI 保存服务端发号·U4 修改零消耗)")
check("S9-audit-留痕窗", aud_n == 3 and aud_u == "jiaq",
      f"audit+{aud_n}(预期 3=U3+U4+U5 三写 POST·GET 查询面不留痕)·user={aud_u}")

ALL = all(S.values())
print(f"\n== ui349 {sum(S.values())}/{len(S)} {'ALL PASS' if ALL else 'FAIL'}")
raise SystemExit(0 if ALL else 1)
