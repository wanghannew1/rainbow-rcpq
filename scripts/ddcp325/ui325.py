# -*- coding: utf-8 -*-
"""ui325.py — 单325 池④波10 I009 P4 tdbl 调转操作整面 UI 级实弹(playwright 真点击·
305/315/319/321/323 六课形制·probe325 run2 后续段=双层第二层)。

腿册(零清下拉零 reload 一次编排=门序天然可达):
  U0 深链接 ?tab=query&sub=bl→自动 load 被「请先选择原结算单元!」门拦(旧 :236 verbatim·
     toast)+左网格 0 行(旧进页不自动查效果同构=旧 doQueryTc90ForOld :235-237 必选门)
  U4new 调转后空门: 点「调转>>」(同单元门 false→new 门)→toast「请选择调转后的结算单元!」
     (:184 半角 verbatim·零 POST)
  U8a 目标单元门: 点「提交到审核」→「请选择目标结算单元!」(:116 半角·零 POST)
  U1 调转前单元下拉选源→自动 GET(CAP 捕 atb930=900000901=旧 doSelectTb93Old :227 自动查
     同构)+左网格夹具行 1+右网格 0
  U1b 五键 label+tip 悬浮(调转>>/全部调转/<<回退/全部回退/提交到审核+tip has_text
     tdbl_cont.js:64-119 旧源锚·305 形制)+away 收 popper
  U5 空选门: 调转后=目标+左未勾→「调转>>」→「请选择一条员工信息!」(:180 半角·零 POST)
  U8b cnt 门: 右空+下拉有目标→「提交到审核」→「无可提交数据!」(:112 半角·零 POST)
  U6b 全回退门: 右空→「全部回退」→「无可调转员工!」(:154 半角·零 POST)
  U2 穿梭腿: 勾左行→「调转>>」→右 1 行+左 0 行+零 POST(本地迁移=旧 addRow/getData 同构)
  U3 同单元门: 调转后改选=源单元→「调转>>」→「无法在同一结算单元内调转!」(:164 门 FIRST
     先拦·零 POST)
  U7 提交写腿真点击: 调转后改选回目标→「提交到审核」→confirm「是否确定调转？」(:75)→
     确定→alert「您当前申请的《员工调转结算单元审核》已经提交成功，请等待审核！」(:101
     全角)→psql: tb91(atb911='26'/atb912='2'/atb913=UI 拼串定串=probe 同串/atb900=
     '900000901;900000902'/aae036 当天时刻)+tc90_list 克隆行(atb90r='2'/aae100='0'/
     atb930=目标/atc90x=目标名)——atb913=aac003+于2026-12-10+从【源名】到【目标名】,请审核
     (UI 通道 sysdate=当天=probe 定串同串逐字)
  U10 resetForm2 断言: 右网格 0 行+调转后下拉空+atb913 面板回空(:321-351 活块·左网格不动
     =仍 0 行[已迁走·不自动刷新=旧同形])
  U12 console 零 pageerror
S9 清场: 四表带内定界 DELETE+SWEEP 全零+守恒(T0==T1·先拍后插 323 课)+seq 账平(audit +1=
  U7 一 POST·门腿 U0/U4/U8a/U5/U8b/U6b/U3 全零 POST 零留痕·tb91 +1+list_ikey +1=U7 发号
  ·夹具显式键零发号)。
选择器课承: #pane-bl(:name 不落 DOM 只落 id=pane-*·315 课)/EP 下拉选项 teleport body 从
  pg 根查(305 课)/tip 内层实 button hover(305 课)/toast has_text 子串/双网格 nth(0)=通用
  nth(1)=右(DOM 顺序)/行勾选=行内 .el-checkbox click(playwright checkbox 反选 319 课——
  勾前断 count=0 防已勾)。
"""
import json, pathlib, subprocess, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright

OUT = pathlib.Path("/home/ubuntu/github/rainbow-rcpq/work/ddcp325")
BASE = "http://localhost:8080"
QCODE = "REQ-3d16cfb28ee6419a821b1b43f255eb0a"
SCODE = "REQ-047bd90ca8f54b798ed71d49ba3fab1e"
U_OLD, U_NEW, TC_KEY = 900000901, 900000902, 900000903
OLD_NAME, NEW_NAME = "探测调转源单元325", "探测调转目标单元325"
AAC003 = "探测调转员325"
ATB913 = AAC003 + "于2026-12-10申请从【" + OLD_NAME + "】调转到【" + NEW_NAME + "】,请审核"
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

def toast(pg, txt, tag):
    try:
        pg.wait_for_selector(f".el-message:has-text('{txt}')", timeout=6000); S[tag] = True
    except Exception:
        S[tag] = False

def msgbox(pg, txt, tag, ok=True):
    try:
        pg.wait_for_selector(f".el-message-box:has-text('{txt}')", timeout=8000); S[tag] = True
    except Exception:
        S[tag] = False
    try:
        sel = ".el-message-box__btns .el-button--primary" if ok \
            else ".el-message-box__btns .el-button:not(.el-button--primary)"
        pg.locator(sel).click()
        pg.wait_for_timeout(1200)
    except Exception:
        pass

def away(pg):
    pg.mouse.move(3, 530)
    pg.wait_for_timeout(400)

def pick_unit(pg, label, tag):
    """调转后结算单元下拉(页内特化件·options teleport body 从 pg 根查=305 课)"""
    item = pg.locator("#pane-bl .el-form-item").filter(has_text="调转后结算单元").first
    item.locator(".el-select").click()
    pg.wait_for_timeout(600)
    pg.locator("body .el-select-dropdown:visible .el-select-dropdown__item") \
        .filter(has_text=label).first.click()
    pg.wait_for_timeout(400)
    S[tag] = True

def pick_old_unit(pg):
    """调转前结算单元下拉(fields unit 条件行件·选中即查=doSelectTb93Old 同构)"""
    item = pg.locator("#pane-bl .el-form-item").filter(has_text="调转前结算单元").first
    item.locator(".el-select").click()
    pg.wait_for_timeout(600)
    pg.locator("body .el-select-dropdown:visible .el-select-dropdown__item") \
        .filter(has_text=OLD_NAME).first.click()
    pg.wait_for_timeout(1500)

# ══ S0 重入自清+夹具+基线(六表带内定界·T0 先拍后插=323 课) ══
# 下拉域夹具链(run2 课: 非 leader 下拉=settle-units 视图基查 zzz011 收敛·夹具 tb93 行不在
# v_ab01_tb90_tb93→下拉无夹具项)——夹具挂经办名下=旧 isLeader :25-31「名下单元」语义真复刻:
# ab01(aab001=900000909, bae011='jiaq')→tb90×2(atb900=900000904/905·aab001=900000909·
# atb90r='3')→视图行 zzz011='jiaq' atb930=900000901/902→下拉可见(视图 join=ab01.aab001=
# tb90.aab001 AND tb93.atb900=tb90.atb900·pg_get_viewdef 实锚)
for sql in [
    "DELETE FROM ab01 WHERE aab001=900000909",
    "DELETE FROM tb90 WHERE aab001=900000909",
    f"DELETE FROM tc90_list WHERE atb930 IN ({U_OLD},{U_NEW}) OR atb900 IN ('{U_OLD}','{U_NEW}')",
    f"DELETE FROM tb91 WHERE atb900='{U_OLD};{U_NEW}'",
    f"DELETE FROM tc90 WHERE atc900 IN ({TC_KEY}) OR atb930 IN ({U_OLD},{U_NEW})",
    f"DELETE FROM tb93 WHERE atb930 IN ({U_OLD},{U_NEW})",
]:
    psql(sql)
T0 = {t: psql(f"SELECT count(*) FROM {t}") for t in ["tb93", "tc90", "tb91", "tc90_list", "tb90", "ab01"]}
ok_ins = all(not psql(sql).startswith("PGERR") for sql in [
    "INSERT INTO ab01 (aab001, bae011) VALUES (900000909, 'jiaq')",
    "INSERT INTO tb90 (atb900, aab001, atb90r) VALUES (900000904, 900000909, '3')",
    "INSERT INTO tb90 (atb900, aab001, atb90r) VALUES (900000905, 900000909, '3')",
    f"INSERT INTO tb93 (atb930, atb931, atb900, aab001) VALUES ({U_OLD}, '{OLD_NAME}', '900000904', 900000909)",
    f"INSERT INTO tb93 (atb930, atb931, atb900, aab001) VALUES ({U_NEW}, '{NEW_NAME}', '900000905', 900000909)",
    f"INSERT INTO tc90 (atc900, atb930, atc90x, aac003) VALUES ({TC_KEY}, {U_OLD}, '{OLD_NAME}', '{AAC003}')",
])
view_hit = psql(f"SELECT count(*) FROM v_ab01_tb90_tb93 WHERE atb90r='3' AND zzz011='jiaq' "
                f"AND atb930 IN ({U_OLD},{U_NEW})")
SEQS = ["seq_tb91_atb910", "seq_tc90_list_ikey", "seq_tc90_atc900", "seq_tc93_atc930",
        "seq_tb99_atb990", "wb_audit_log_id_seq", "seq_tb96_atb960", "seq_tb97_atb970",
        "seq_tb9a_atb9a0", "seq_aa04_aaa040", "seq_sys_baz001", "seq_sys_baz002"]
SEQ0 = {s: psql(f"SELECT last_value FROM {s}") for s in SEQS}
AU0 = int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='interaction:{SCODE}'"))
band = psql(f"SELECT (SELECT count(*) FROM tb93 WHERE atb930 IN ({U_OLD},{U_NEW}))"
            f" || '|' || (SELECT count(*) FROM tc90 WHERE atc900={TC_KEY})"
            f" || '|' || (SELECT count(*) FROM tb90 WHERE aab001=900000909)"
            f" || '|' || (SELECT count(*) FROM ab01 WHERE aab001=900000909)")
check("S0-base", ok_ins and band == "2|1|2|1" and view_hit == "2",
      f"夹具 tb93×2+tc90×1+tb90×2+ab01×1 带={band}·视图下拉域夹具可见={view_hit}"
      f"·六表 T0={json.dumps(T0)}·audit_pre={AU0}")

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(viewport={"width": 1600, "height": 1000})
    pg = ctx.new_page()
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:200]))
    def on_resp(r):
        try:
            if QCODE in r.url and r.request.method == "GET":
                CAP.setdefault("q", []).append(urllib.parse.unquote(r.url))
            if SCODE in r.url and r.request.method == "POST":
                CAP.setdefault("w", []).append(r.request.post_data or "")
        except Exception:
            pass
    pg.on("response", on_resp)

    pane = pg.locator("#pane-bl")
    gridL = pane.locator(".el-table").nth(0)
    gridR = pane.locator(".el-table").nth(1)
    def nL(): return gridL.locator(".el-table__row").count()
    def nR(): return gridR.locator(".el-table__row").count()
    def nposts(): return len(CAP.get("w", []))

    # ══ U0 深链接: 自动 load 被必选门拦(toast)+网格空 ══
    pg.goto(f"{BASE}/?tab=query&sub=bl", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)
    toast(pg, "请先选择原结算单元!", "U0-gate")
    check("U0-deeplink-gate", S.get("U0-gate", False) and nL() == 0,
          f"门 toast={S.get('U0-gate')}·左网格行={nL()}(旧 :236 必选门·进页不自动查效果同构)")

    # ══ U4new 调转后空门(同单元门 false→new 门) ══
    pane.get_by_role("button", name="调转>>", exact=True).click()
    toast(pg, "请选择调转后的结算单元!", "U4new")
    check("U4new-new-unit-gate", S.get("U4new", False),
          f"toast={S.get('U4new')}(旧 :184 半角 verbatim·零 POST)")
    pg.wait_for_timeout(400)

    # ══ U8a 目标单元门 ══
    pane.get_by_role("button", name="提交到审核", exact=True).click()
    toast(pg, "请选择目标结算单元!", "U8a")
    check("U8a-target-gate", S.get("U8a", False),
          f"toast={S.get('U8a')}(旧 :116 半角 verbatim·零 POST)")
    pg.wait_for_timeout(400)

    # ══ U1 调转前单元下拉选源→自动查(旧 :227 同构) ══
    pick_old_unit(pg)
    pg.wait_for_selector("#pane-bl .el-table >> nth=0 >> .el-table__row", timeout=15000)
    qurls = CAP.get("q", [])
    q_hit = any("atb930=" + str(U_OLD) in u for u in qurls)
    check("U1-old-unit-autoquery", nL() == 1 and q_hit,
          f"左网格行={nL()}·GET atb930={U_OLD} 在通道={q_hit}(GET={len(qurls)}·"
          f"选中即查=旧 doSelectTb93Old :218-229 同构)")

    # ══ U1b 五键 label+tip 悬浮 ══
    labels = ["调转>>", "全部调转", "<<回退", "全部回退", "提交到审核"]
    have = [name for name in labels
            if pane.get_by_role("button", name=name, exact=True).count() > 0]
    check("U1b-five-buttons", have == labels, f"五键在栏={have}")
    pane.get_by_role("button", name="提交到审核", exact=True).hover()
    pg.wait_for_timeout(900)
    tip_ok = pg.locator(".el-popper:visible").filter(has_text="tdbl_cont.js:64-119").count() > 0
    check("U1b-tip-hover", tip_ok, "wb-dsf-tip 悬浮 has_text 旧源锚 tdbl_cont.js:64-119(305 形制)")
    away(pg)

    # ══ U5 空选门(调转后=目标+左未勾) ══
    pick_unit(pg, NEW_NAME, "U5-pick")
    pane.get_by_role("button", name="调转>>", exact=True).click()
    toast(pg, "请选择一条员工信息!", "U5")
    check("U5-no-sel-gate", S.get("U5", False),
          f"toast={S.get('U5')}(旧 :180 半角 verbatim·零 POST)")
    pg.wait_for_timeout(400)

    # ══ U8b cnt 门(右空+下拉有目标) ══
    pane.get_by_role("button", name="提交到审核", exact=True).click()
    toast(pg, "无可提交数据!", "U8b")
    check("U8b-no-data-gate", S.get("U8b", False),
          f"toast={S.get('U8b')}(旧 :112 半角 verbatim·零 POST)")
    pg.wait_for_timeout(400)

    # ══ U6b 全回退门(右空) ══
    pane.get_by_role("button", name="全部回退", exact=True).click()
    toast(pg, "无可调转员工!", "U6b")
    check("U6b-no-emp-gate", S.get("U6b", False),
          f"toast={S.get('U6b')}(旧 :154 半角 verbatim·零 POST)")
    pg.wait_for_timeout(400)

    # ══ U2 穿梭腿(勾左行→调转>>→右 1 左 0·零 POST) ══
    # 行文本 filter 用 atc900 键(run3 课: 默认 12 列不含 aac003[第 13 列]·atc900=第 1 列恒显)
    w0 = nposts()
    gridL.locator(".el-table__row").filter(has_text=str(TC_KEY)).locator(".el-checkbox").click()
    pg.wait_for_timeout(500)
    pane.get_by_role("button", name="调转>>", exact=True).click()
    pg.wait_for_timeout(800)
    moved = nR() == 1 and nL() == 0 and nposts() == w0
    check("U2-transfer-leg", moved,
          f"右={nR()} 左={nL()} 零 POST={nposts() == w0}(本地迁移=旧 addRow(getData())+"
          f"deleteSelectedRows 同构·行勾选=行内 .el-checkbox 319 课)")

    # ══ U3 同单元门(调转后改选=源·门 FIRST) ══
    pick_unit(pg, OLD_NAME, "U3-pick")
    pane.get_by_role("button", name="调转>>", exact=True).click()
    toast(pg, "无法在同一结算单元内调转!", "U3")
    check("U3-same-unit-gate", S.get("U3", False) and nR() == 1,
          f"toast={S.get('U3')}·右行={nR()}(旧 :164 门 FIRST 先拦·零 POST)")
    pg.wait_for_timeout(400)

    # ══ U7 提交写腿(改选回目标→提交→confirm→alert→psql 验真) ══
    pick_unit(pg, NEW_NAME, "U7-pick")
    pane.get_by_role("button", name="提交到审核", exact=True).click()
    msgbox(pg, "是否确定调转？", "U7m", ok=True)  # 旧 :75 verbatim
    pg.wait_for_selector(".el-message-box:has-text('您当前申请的《员工调转结算单元审核》已经提交成功，请等待审核！')",
                         timeout=15000)
    pg.locator(".el-message-box__btns .el-button--primary").click()  # alert 关(旧 :101 全角)
    pg.wait_for_timeout(1500)
    tb91_db = psql(f"SELECT atb911, atb912, atb913, atb931, atb900, to_char(aae036,'YYYY-MM-DD HH24:MI:SS') "
                   f"FROM tb91 WHERE atb900='{U_OLD};{U_NEW}'")
    a36 = tb91_db.split("|")[-1] if "|" in tb91_db else ""
    ok91 = tb91_db == f"26|2|{ATB913}|{NEW_NAME}|{U_OLD};{U_NEW}|" + a36 and a36.startswith("2026-12-10 ")
    check("U7-tb91-db", ok91, f"tb91={tb91_db[:180]}(atb913=UI 拼串定串=probe 同串·atb900 分号串)")
    cl = psql(f"SELECT atc900, atb90r, aae100, atb930, atc90x FROM tc90_list "
              f"WHERE atb930={U_NEW} AND atc900={TC_KEY}")
    check("U7-clone-db", cl == f"{TC_KEY}|2|0|{U_NEW}|{NEW_NAME}",
          f"克隆行={cl}(atb90r='2'/aae100='0'/atc90x=目标名批次覆盖·atc900=源键反射复制)")
    nwp = len(CAP.get("w", []))
    check("U7-post-channel", nwp == 1,
          f"SCODE POST={nwp}(REQ-047bd90c atc900s 数组通路·body={str(CAP.get('w', [''])[:1])[:160]})")

    # ══ U10 resetForm2 断言(右清+下拉空+atb913 面板空·左网格不动) ══
    pg.wait_for_timeout(600)
    atb913_val = pane.locator(".el-form-item").filter(has_text="审核内容").first \
        .locator("input").input_value()
    after = pane.get_by_role("button", name="调转>>", exact=True).click()
    pg.wait_for_timeout(600)
    gate2 = pg.locator(".el-message:has-text('请选择调转后的结算单元!')").count() > 0
    check("U10-reset-face", nR() == 0 and atb913_val == "" and gate2,
          f"右行={nR()}·atb913 面板='{atb913_val}'·再点调转>>复现 new 门={gate2}"
          f"(右单元/右网格/tb91 重置=旧 resetForm2 :321-351 活块·左网格不动=旧同形不刷新)")
    pg.wait_for_timeout(600)

    # ══ U12 console ══
    check("U12-console", not errs, f"pageerror={errs[:2]}")

# ══ S9 清场+SWEEP+守恒+seq 账平 ══
for sql in [
    f"DELETE FROM tc90_list WHERE atb930 IN ({U_OLD},{U_NEW}) OR atb900 IN ('{U_OLD}','{U_NEW}')",
    f"DELETE FROM tb91 WHERE atb900='{U_OLD};{U_NEW}'",
    f"DELETE FROM tc90 WHERE atc900 IN ({TC_KEY}) OR atb930 IN ({U_OLD},{U_NEW})",
    f"DELETE FROM tb93 WHERE atb930 IN ({U_OLD},{U_NEW})",
    "DELETE FROM tb90 WHERE aab001=900000909",
    "DELETE FROM ab01 WHERE aab001=900000909",
]:
    psql(sql)
sweep = psql(f"SELECT (SELECT count(*) FROM tb93 WHERE atb930 IN ({U_OLD},{U_NEW}))"
             f" || '|' || (SELECT count(*) FROM tc90 WHERE atc900={TC_KEY})"
             f" || '|' || (SELECT count(*) FROM tb91 WHERE atb900='{U_OLD};{U_NEW}')"
             f" || '|' || (SELECT count(*) FROM tc90_list WHERE atb930 IN ({U_OLD},{U_NEW}))"
             f" || '|' || (SELECT count(*) FROM tb90 WHERE aab001=900000909)"
             f" || '|' || (SELECT count(*) FROM ab01 WHERE aab001=900000909)")
T1 = {t: psql(f"SELECT count(*) FROM {t}") for t in ["tb93", "tc90", "tb91", "tc90_list", "tb90", "ab01"]}
SEQ1 = {s: psql(f"SELECT last_value FROM {s}") for s in SEQS}
deltas = {}
for s in SEQS:
    try:
        a, b = int(SEQ0[s]), int(SEQ1[s])
        deltas[s] = "0" if b == a else (f"NEG {a}->{b}" if b < a else f"+{b-a}")
    except ValueError:
        deltas[s] = f"parse:{SEQ0[s]}->{SEQ1[s]}"
nposts = len(CAP.get("w", []))
exp = {"seq_tb91_atb910": "+1", "seq_tc90_list_ikey": "+1", "wb_audit_log_id_seq": f"+{nposts}"}
unexpected = {k: v for k, v in deltas.items() if v != exp.get(k, "0") and not v.startswith(("NEG", "parse"))}
check("S9-seq-account", not unexpected,
      f"deltas={json.dumps(deltas)}·UI POST={nposts}(预期 audit+{nposts}=U7 一写腿·门腿全零"
      f" POST 零留痕·tb91+1+list_ikey+1=U7 发号·夹具显式键零发号)")
cons = all(T1[t] == T0[t] for t in T0)
check("S9-sweep-conservation", sweep == "0|0|0|0|0|0" and cons,
      f"带扫残={sweep}·六表 {json.dumps(T0)}->{json.dumps(T1)}")
au_post = int(psql(f"SELECT count(*) FROM wb_audit_log WHERE action='interaction:{SCODE}'"))
check("S9-audit-delta", au_post == AU0 + nposts,
      f"audit {AU0}->{au_post}(差{au_post-AU0}=POST 数 {nposts}·留痕不清场)")

n_fail = sum(1 for v in S.values() if not v)
print(f"TOTAL {len(S)} PASS {len(S) - n_fail} FAIL {n_fail}")
raise SystemExit(1 if n_fail else 0)
