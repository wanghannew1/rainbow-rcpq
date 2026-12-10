# -*- coding: utf-8 -*-
"""ui339.py — 单339 TB90 ghost 直连面收尾批·T2 第二层(UI 级实弹·playwright 真点击)
(337 形制延续·九课形制: #pane-* 选择器 315 课/poll 行数 331 课/toast_wait 317 课/
 strict 关闭 exact 305 课/深链接自动 load 321 课·新形制第四波: 脚本居 scripts/ddcp339/
 盘档落 work/ddcp339/)。

腿册(夹具 9e8 显式键域 900034200-900034299=与 probe339 带 4100-4199/probe337 带
  700-999 三带互斥·零序列消耗·真点击写面=取消一键前端同款通道 1×POST):
  S0  五域带定界重入自清+夹具: ab01[4298]+tb90×2[201 取消目标 r='2'/202 活对照 r='3']
      +tb91×2[211 取消目标 911='11' 912='4'/212 tdad 活对照 911='11' 912='4']
      +T0 census 先拍后插+maxid/seq 快照
      三闸(334 追认形): 闸1 夹具键全落带(代码级)+闸2 唯一写 POST 键=取消腿由夹具行键
      装载(CAP 复核=恰 1×Cancel REQ)≈域键∈夹具字面+闸3 audit 留痕窗 user=900000931
  U0  深链接 ?tab=audit&sub=tdae 保持+单位名称=UNIT2→查询→2 行(流水号锚 211)
  U2pre 取消前对照腿(tdac 末页 93·分页课: 无 sort 默认 PK 升序=9e8 夹具在全表尾·
      wb-pager jumper 跳页): ghost 201 行=1+活对照 202 行=1(取消前面正常可见=承重对照)
  U1  tdae qxcl 取消腿(真点击): 处理→取消新签(confirm 文案 旧 qxcl:348 verbatim)→确定
      →弹窗关+行消失(poll≤15s=331 课)+psql 验真 tb90[201]/tb91[211] bae_void='1'
      +POST 捕获=恰 1×REQ-tdae_dialog_qxcl-tb90Store-Cancel
  U2  ★协议管理族行不可见实拍(本批主断言·取消后同页对拍): tdac 末页 jumper 93→
      atb900=201 行=0(ghost 不可见=旧物理删等价 UI 面·338 裁①挂账清偿实拍·U2pre 1→0
      对拍承重)+202 行=1(活对照在=面功能未坏)+末页行数=9(929 可见行收缩如实)
      〔高级查询弹窗面=probe339 F2 API 级已承·UI 弹窗全表分页首页不含夹具=不承重如实申报〕
  U3  tdad 协议信息审核实拍(本批 FIX 面): 深链接 ?tab=audit&sub=tdad→审核标志选
      「4 审核不通过」(域收敛 912='4'=双夹具同域)→查询→212 行=1(活)+211 行=0(取消腿
      所 void ghost 不可见=过滤承重 UI 面)
  U4  tdae 回归钉: 重查询→恰 1 行=212(活对照仍在·run1 期望 0 系漏计=取材课如实记)
  U12 console 零 pageerror
  S9  终清(五域 9e8 显式键物理删=夹具自产域)+SWEEP 全零+T0 census 复等+audit 留痕窗
      (id>maxid0)==1×interaction Cancel|user=jiaq(UI 会话=真域经办 319 形制·run1 期望
      900000931 系 probe/UI 两层形制混书=取材课如实记)+seq 账平(audit+1 余十一零)
运行: python3 scripts/ddcp339/ui339.py (自仓根可复跑·stdout-only, 盘档另录)
"""
import json, pathlib, re, subprocess, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8080"
FX = "900000931"
AAB = 900034298
QX90, CT90 = 900034201, 900034202
QX91, L91 = 900034211, 900034212
BLO, BHI = 900034200, 900034299
UNIT = "夹具单位甲339"
CANCEL_QX = "REQ-tdae_dialog_qxcl-tb90Store-Cancel"
TCAN_QX = "取消新签将删除新签信息，该操作不能回退，是否继续。"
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

# ══ S0 夹具(带定界重入自清·9e8 显式键=零序列消耗·键全落带=闸1) ══
keys_all = [AAB, QX90, CT90, QX91, L91]
gate1 = all(BLO <= k <= BHI for k in keys_all)
for t, cond in [("tb93", f"atb930 BETWEEN {BLO} AND {BHI}"),
                ("tb92", f"atb920 BETWEEN {BLO} AND {BHI}"),
                ("tb91", f"atb910 BETWEEN {BLO} AND {BHI}"),
                ("tb90", f"atb900 BETWEEN {BLO} AND {BHI} OR aab001={AAB}"),
                ("ab01", f"aab001={AAB}")]:
    psql(f"DELETE FROM {t} WHERE {cond}")
T0 = {t: int(psql(f"SELECT count(*) FROM {t}")) for t in ["ab01", "tb90", "tb91", "tb92", "tb93"]}
MAXID0 = int(psql("SELECT coalesce(max(id),0) FROM wb_audit_log"))
SEQS = ["seq_tb91_atb910", "seq_tc90_list_ikey", "seq_tc90_atc900", "seq_tc93_atc930",
        "seq_tb99_atb990", "wb_audit_log_id_seq", "seq_tb96_atb960", "seq_tb97_atb970",
        "seq_tb9a_atb9a0", "seq_aa04_aaa040", "seq_sys_baz001", "seq_sys_baz002"]
SEQ0 = {s: psql(f"SELECT last_value FROM {s}") for s in SEQS}
ins = [
    f"INSERT INTO ab01 (aab001, aab004, bae011) VALUES ({AAB}, '{UNIT}', '{FX}')",
    f"INSERT INTO tb90 (atb900, aab001, aab004, atb903, atb904, atb90r, aae100, atb90p) "
    f"VALUES ({QX90}, {AAB}, '{UNIT}', 'HTU339A', '01', '2', '1', '0')",
    f"INSERT INTO tb90 (atb900, aab001, aab004, atb903, atb904, atb90r, aae100, atb90p) "
    f"VALUES ({CT90}, {AAB}, '{UNIT}', 'HTU339B', '01', '3', '1', '1')",
    f"INSERT INTO tb91 (atb910, atb911, atb912, atb91z, atb900, aab004, aab00e, aae019, aae036, bae036) "
    f"VALUES ({QX91}, '11', '4', {QX90}, {QX90}, '{UNIT}', '01', '夹具经办339', '2026-12-10 09:00:00', '2026-12-10 15:00:00')",
    f"INSERT INTO tb91 (atb910, atb911, atb912, atb91z, atb900, aab004, aab00e, aae019, aae036, bae036) "
    f"VALUES ({L91}, '11', '4', {CT90}, {CT90}, '{UNIT}', '01', '夹具经办339', '2026-12-10 09:00:00', '2026-12-10 15:00:00')",
]
pgerrs = []
for s in ins:
    o = psql(s)
    if o.startswith("PGERR"):
        pgerrs.append(o[:120])
ok_ins = not pgerrs
band = (psql(f"SELECT (SELECT count(*) FROM ab01 WHERE aab001={AAB})"
             f" || '|' || (SELECT count(*) FROM tb90 WHERE atb900 BETWEEN {BLO} AND {BHI})"
             f" || '|' || (SELECT count(*) FROM tb91 WHERE atb910 BETWEEN {BLO} AND {BHI})"))
check("S0-fixtures", ok_ins and gate1 and band == "1|2|2",
      f"夹具带={band}(预期 1|2|2)·ins_ok={ok_ins}·闸1 键全落带={gate1}"
      f"·pgerrs={json.dumps(pgerrs, ensure_ascii=False)}·T0={json.dumps(T0)}·maxid0={MAXID0}")
if not (ok_ins and gate1 and band == "1|2|2"):
    print("ABORT: S0 夹具带不齐(fail-fast·不进 UI 面)"); raise SystemExit(1)

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(viewport={"width": 1600, "height": 1000})
    pg = ctx.new_page()
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:200]))
    def on_resp(r):
        try:
            u = urllib.parse.unquote(r.url)
            if "/interaction/" in u and r.request.method == "POST":
                CAP.setdefault("i", []).append(u.split("/interaction/")[1])
            if "/proc/" in u and r.request.method == "POST":
                CAP.setdefault("p", []).append(u.split("/proc/")[1])
        except Exception:
            pass
    pg.on("response", on_resp)
    def dlg():
        return pg.locator(".el-dialog:visible")

    # ══ U0 深链接+条件查询(tdae 双行) ══
    pg.goto(f"{BASE}/?tab=audit&sub=tdae", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1200)
    pg.locator("#pane-tdae").locator(".el-form-item").filter(has_text="单位名称").first.locator("input").fill(UNIT)
    pg.locator("#pane-tdae").get_by_role("button", name="查询").click()
    pg.wait_for_timeout(900)
    rows = pg.locator("#pane-tdae .el-table__row")
    keys_seen = [rows.nth(i).inner_text().split("\n")[0].strip() for i in range(rows.count())]
    check("U0-deeplink-query", "sub=tdae" in pg.url and rows.count() == 2
          and set(keys_seen) == {str(QX91), str(L91)},
          f"URL sub=tdae 保持={'sub=tdae' in pg.url}·行数={rows.count()}(预期 2)"
          f"·流水号集={sorted(keys_seen)}(预期 211 取消目标+212 活对照)")

    # ══ U2pre 取消前对照腿(tdac 末页·分页课二段: QueryExecutor 无 sort 默认 PK 升序→
    #    9e8 夹具键在全表尾=末页·wb-pager jumper 跳页·末页号动态算=夹具自增总数随批变
    #    [run2 课: 静态 93 页在 932 行时=倒数第 2 页夹具不在·ceil(共N条/页大小)实算]) ══
    def tdac_last_page():
        pg.goto(f"{BASE}/?tab=approval&sub=tdac", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1200)
        tot = pg.locator("#pane-tdac .el-pagination__total").first.text_content() or ""
        n = int(re.search(r"\d+", tot).group())          # 「共 N 条」
        per = pg.locator("#pane-tdac .el-table__row").count() or 10  # 页大小=首页行数实读
        last = (n + per - 1) // per
        pjp = pg.locator("#pane-tdac .el-pagination__editor input")
        pjp.fill(str(last))
        pjp.press("Enter")
        pg.wait_for_timeout(1200)
        return pg.locator("#pane-tdac .el-table__row"), n, per, last
    r_pre, n_pre, per_pre, last_pre = tdac_last_page()
    pre_ghost = r_pre.filter(has_text=str(QX90)).count()
    pre_live = r_pre.filter(has_text=str(CT90)).count()
    check("U2pre-tdac-before", pre_ghost == 1 and pre_live == 1,
          f"取消前 tdac 末页(共{n_pre}条·动态末页·jumper 跳页): ghost {QX90} 行={pre_ghost}"
          f"(预期 1=取消前面正常可见=承重对照)·活对照 {CT90} 行={pre_live}(预期 1)")

    # ══ U1 tdae qxcl 取消腿(真点击·唯一写面) ══
    # U2pre 的 goto 已离开 tdae 页(DOM 销毁=stale locator)→回航重查重建网格上下文
    pg.goto(f"{BASE}/?tab=audit&sub=tdae", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1200)
    pg.locator("#pane-tdae").locator(".el-form-item").filter(has_text="单位名称").first.locator("input").fill(UNIT)
    pg.locator("#pane-tdae").get_by_role("button", name="查询").click()
    pg.wait_for_timeout(900)
    rows = pg.locator("#pane-tdae .el-table__row")
    rows.filter(has_text=str(QX91)).locator("button").filter(has_text="处理").first.click()
    pg.wait_for_timeout(1000)
    d = dlg()
    btn = d.locator("button").filter(has_text="取消新签").first
    en = not btn.is_disabled()
    btn.click()
    pg.wait_for_timeout(500)
    mb = pg.locator(".el-message-box:visible")
    txt = mb.inner_text() if mb.count() else ""
    mb.locator("button").filter(has_text="确定").first.click()
    pg.wait_for_timeout(1200)
    closed = dlg().count() == 0
    gone = False
    for _ in range(30):
        if pg.locator("#pane-tdae .el-table__row").filter(has_text=str(QX91)).count() == 0:
            gone = True; break
        pg.wait_for_timeout(500)
    d90 = psql(f"SELECT bae_void||'|'||atb90r FROM tb90 WHERE atb900={QX90}")
    d91 = psql(f"SELECT bae_void FROM tb91 WHERE atb910={QX91}")
    posts_i = CAP.get("i") or []
    posts_p = CAP.get("p") or []
    check("U1-tdae-qxcl-cancel", en and TCAN_QX in txt and closed and gone
          and d90 == "1|2" and d91 == "1" and posts_i == [CANCEL_QX] and not posts_p,
          f"取消新签 enabled={en}·confirm 逐字(旧 qxcl:348)={TCAN_QX in txt}·弹窗关={closed}"
          f"·行消失(poll≤15s)={gone}·psql tb90[{QX90}]=void|r={d90}(预期 1|2=atb90r 不动)"
          f"·tb91[{QX91}]void={d91}·POST={posts_i}(闸2=唯一写 POST 键由夹具行 211 装载"
          f"·proc 零={not posts_p})")

    # ══ U2 ★协议管理族行不可见实拍(approval tdac 末页·取消后同页对拍) ══
    r_post, n_post, per_post, last_post = tdac_last_page()
    post_ghost = r_post.filter(has_text=str(QX90)).count()
    post_live = r_post.filter(has_text=str(CT90)).count()
    post_n = r_post.count()
    tail_expect = n_post - (last_post - 1) * per_post   # 末页=余数行
    check("U2-tdac-ghost-invisible", post_ghost == 0 and post_live == 1
          and n_post == n_pre - 1 and post_n == tail_expect,
          f"取消后 tdac 末页对拍: ghost {QX90} 行={post_ghost}(预期 0=取消腿 void 后协议管理族"
          f"刷新行不可见=旧物理删等价 UI 面·338 裁①挂账清偿实拍·U2pre 1→U2 0 对拍承重)"
          f"·活对照 {CT90} 行={post_live}(预期 1=面功能未坏·非空表假阴性防)"
          f"·可见总数 {n_pre}→{n_post}(预期 -1=恰收缩 ghost 一行)·末页行数={post_n}"
          f"(预期 {tail_expect}=余数页·行集随逻辑删收缩如实)")
    # 高级查询弹窗本面断言=probe339 F2 API 级已承(UI 弹窗=同 REQ 同 store 全表分页·
    # 首页升序 Production 键=夹具不在页 1·UI 弹窗腿不承重如实申报不设断言)

    # ══ U3 tdad 协议信息审核实拍(本批 FIX 面·审核标志选 4=双夹具同域) ══
    pg.goto(f"{BASE}/?tab=audit&sub=tdad", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1200)
    p2 = pg.locator("#pane-tdad")
    p2.locator(".el-form-item").filter(has_text="审核标志").first.locator(".el-select").first.click()
    pg.wait_for_timeout(600)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").filter(has_text="4 审核不通过").first.click()
    pg.wait_for_timeout(400)
    p2.get_by_role("button", name="查询").click()
    pg.wait_for_timeout(900)
    live2, ghost2 = False, False
    for _ in range(30):
        live2 = p2.locator(".el-table__row").filter(has_text=str(L91)).count() == 1
        ghost2 = p2.locator(".el-table__row").filter(has_text=str(QX91)).count() == 0
        if live2 and ghost2: break
        pg.wait_for_timeout(500)
    check("U3-tdad-ghost-invisible", live2 and ghost2,
          f"tdad 审核标志='4 审核不通过'(双夹具同域收敛)·活对照 {L91} 行=1(面功能)"
          f"·取消腿所 void ghost {QX91} 行=0(本批 FIX 面过滤承重 UI 面=旧 tdad_cont.js:66-72 "
          f"物理删期域内行恒活行等价)")

    # ══ U4 tdae 回归钉(DONE337 面) ══
    pg.goto(f"{BASE}/?tab=audit&sub=tdae", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1200)
    pg.locator("#pane-tdae").locator(".el-form-item").filter(has_text="单位名称").first.locator("input").fill(UNIT)
    pg.locator("#pane-tdae").get_by_role("button", name="查询").click()
    pg.wait_for_timeout(900)
    r4 = pg.locator("#pane-tdae .el-table__row")
    n4 = r4.count()
    keys4 = [r4.nth(i).inner_text().split("\n")[0].strip() for i in range(n4)]
    check("U4-tdae-regression", n4 == 1 and keys4 == [str(L91)],
          f"tdae 重查询→{n4} 行={keys4}(预期恰 [212]=活对照仍在·211 已 void 不见"
          f"·337 load3 固定参 UI spot 回归钉·run1 期望 0 系漏计 212 活对照=取材课如实记)")

    check("U12-console", not errs, f"console 零 pageerror={not errs}" + (f" errs={errs}" if errs else ""))

# ══ S9 终清+SWEEP+留痕窗+seq 账平 ══
for t, cond in [("tb93", f"atb930 BETWEEN {BLO} AND {BHI}"),
                ("tb92", f"atb920 BETWEEN {BLO} AND {BHI}"),
                ("tb91", f"atb910 BETWEEN {BLO} AND {BHI}"),
                ("tb90", f"atb900 BETWEEN {BLO} AND {BHI} OR aab001={AAB}"),
                ("ab01", f"aab001={AAB}")]:
    psql(f"DELETE FROM {t} WHERE {cond}")
sweep = {"ab01": int(psql(f"SELECT count(*) FROM ab01 WHERE aab001={AAB}")),
         "tb90": int(psql(f"SELECT count(*) FROM tb90 WHERE atb900 BETWEEN {BLO} AND {BHI}")),
         "tb91": int(psql(f"SELECT count(*) FROM tb91 WHERE atb910 BETWEEN {BLO} AND {BHI}")),
         "tb92": int(psql(f"SELECT count(*) FROM tb92 WHERE atb920 BETWEEN {BLO} AND {BHI}")),
         "tb93": int(psql(f"SELECT count(*) FROM tb93 WHERE atb930 BETWEEN {BLO} AND {BHI}"))}
T1 = {t: int(psql(f"SELECT count(*) FROM {t}")) for t in ["ab01", "tb90", "tb91", "tb92", "tb93"]}
au_win = psql(f"SELECT action||'|'||coalesce(aae011,'') FROM wb_audit_log WHERE id>{MAXID0}")
SEQ1 = {s: psql(f"SELECT last_value FROM {s}") for s in SEQS}
deltas = {}
for s in SEQS:
    try: deltas[s] = int(SEQ1[s] or 0) - int(SEQ0[s] or 0)
    except ValueError: deltas[s] = "NA"
nz = {k: v for k, v in deltas.items() if v != 0}
check("S9-sweep", all(v == 0 for v in sweep.values()) and T0 == T1,
      f"SWEEP={json.dumps(sweep)}(带定界全零·用毕即清)·T0 census 复等={T0 == T1}"
      f"·零真域写面声明: 唯一写面=夹具带 [{BLO},{BHI}] 显式键域经前端同款 Cancel 通道"
      f"·jiaq/生产域零触碰")
check("S9-audit-window", au_win == f"interaction:{CANCEL_QX}|jiaq",
      f"audit 留痕窗(id>{MAXID0})={au_win!r}(预期恰 1 行=interaction:{CANCEL_QX}|user=jiaq"
      f"·UI 会话=真域经办人 jiaq 登录态(319 真域形制)·闸3 UI 形=会话经办如实"
      f"·body 域键∈夹具字面=闸2 CAP·probe 侧 900000931 形=probe337 同款·run1 期望 FX 系"
      f"probe/UI 两层形制混书=取材课如实记·行留痕不清场=恒行)")
check("S9-seq", nz == {"wb_audit_log_id_seq": 1},
      f"seq 账平={json.dumps(nz)}(预期 audit+1=1×Cancel interaction POST·余十一零"
      f"·夹具 9e8 显式键零发号)")

fails = [k for k, v in S.items() if not v]
print(f"\n== ui339 {len(S) - len(fails)}/{len(S)} " + ("ALL PASS" if not fails else f"FAIL={fails}"))
raise SystemExit(1 if fails else 0)
