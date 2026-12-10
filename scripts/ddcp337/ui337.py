# -*- coding: utf-8 -*-
"""ui337.py — 单337 池④波14 I085 P5 tdae 四弹窗取消提交腿批·UI 级实弹(playwright 真点击·
305/315/317/319/321/323/331 九课形制·probe337 run2 后续段=双层第二层·新形制第四波:
脚本居 scripts/ddcp337/·盘档落 work/ddcp337/)。

腿册(夹具 9e8 显式键域 900033700-900033999=零序列消耗·真点击逐腿·写面=取消四键
前端同款通道×4 POST[3×/interaction Cancel+1×/proc]·旧源锚=work/ddcp337/337_kanA_p5_src.log
勘A 实录+TCAN 文案=旧 jsp confirm verbatim qxcl:348/xqcl:334/bgcl:182/zzcl:76):
  S0  五域带定界重入自清+夹具五表(ab01 900033799+tb90×5[701 新签/702 续签新/703 旧协议/
      704 变更/705 终止八字段满值]+tb92 900033721+tb93 900033731+tb91×4 900033711-914
      atb911=11/12/13/14 全 atb912='4')+T0 census 先拍后插+maxid/seq 快照
  U0  深链接 ?tab=audit&sub=tdae 保持+条件 单位名称=夹具单位甲337→查询→4 行(流水号锚)
  U1a key11 qxcl 取消=dismiss 负支: 取消新签 enabled(禁用态转活申报·335 批 disabled 反转)
      →confirm 框文案逐字→点框内「取消」→框关弹窗留+零 POST
  U1b 确定腿: 再开→确定→弹窗关+网格 reload 行消失(poll ≤15s=331 课)+psql 验真
      tb90[701].bae_void='1'+tb91[711].bae_void='1'(查询不见+物理仍在 UI 面)
  U2  key12 xqcl 取消续签: confirm 逐字→确定→psql 四步(续签新 void/tb93 回迁 703/
      旧协议 3|1|1/审核单 void)+POST=/proc/PKG_人才派遣.PRC_取消协议续签(0 命中→首移植 UI 面)
  U3  key13 bgcl 取消变更: confirm 逐字→确定→psql(tb90[704] r='3'|void='0' 恢复腿不 void+
      tb92[721] void+tb91[713] void)
  U4  key14 zzcl 取消终止: confirm 逐字→确定→psql(tb90[705] 八字段全 NULL+3|1|1+审核单 void
      =旧 zzcl :81-91 逐字)
  U5  等价面 UI 终态: 重查询→0 夹具行(网格不见=旧物理删等价 UI 面)+psql 四行物理仍在
      (COUNT 不减)+bae_void 值域('1'×5+control 概念并入 tb90[703] void='0' 恢复行)
  U12 console 零 pageerror
三闸(tdae 适配形·334 追认): 写面无月参→域键值级硬断言=夹具键全落 900033700-900033999
  带(代码级)+POST body 键∈夹具字面(CAP 复核)+audit 窗 user=900000931。
S9  终清(五域 9e8 显式键物理删=夹具自产域)+SWEEP 全零+T0 census 复等+audit 留痕窗
  (id>maxid0)==3×interaction Cancel|1+1×proc|1+seq 账平(audit+4 余十一零)。
选择器课承: #pane-tdae(315 课)/message-box 确定取消 exact(305 形制)/poll 行数(331 课)/
  toast_wait 防串扰(335 课)/busy 复位恒行(317 课·cancelDlg3 confirm 前零置位已核)。
"""
import json, pathlib, subprocess, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8080"
FX = "900000931"
AAB = 900033799
QX90, XQ90N, XQ90O, BG90, ZZ90 = 900033701, 900033702, 900033703, 900033704, 900033705
TB92, TB930 = 900033721, 900033731
TB91S = {"11": 900033711, "12": 900033712, "13": 900033713, "14": 900033714}
UNIT = "夹具单位甲337"
BLO, BHI = 900033700, 900033999
CANCEL_QX = "REQ-tdae_dialog_qxcl-tb90Store-Cancel"
CANCEL_BG = "REQ-tdae_dialog_bgcl-tb90Store-Cancel"
CANCEL_ZZ = "REQ-tdae_dialog_zzcl-tb90Store-Cancel"
PROC = "PKG_人才派遣.PRC_取消协议续签"
TCAN = {"11": "取消新签将删除新签信息，该操作不能回退，是否继续。",
        "12": "取消续签将删除续签信息，恢复续签前协议信息，该操作不能回退，是否继续。",
        "13": "取消变更将删除变更信息，协议信息不变，该操作不能回退，是否继续。",
        "14": "取消终止将恢复原协议信息有效，该操作不能回退，是否继续。"}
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
keys_all = [QX90, XQ90N, XQ90O, BG90, ZZ90, TB92, TB930, AAB] + list(TB91S.values())
gate1 = all(BLO <= k <= BHI for k in keys_all)
tb91_in = ",".join(str(v) for v in TB91S.values())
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
    f"""INSERT INTO tb90 (atb900, aab001, aab004, atb903, atb904, atb905, atb906, atb907,
        atb909, atb90ac, atb90y, atb90aa, atb90ab, atb90c, atb90ad, atb90a, atb90b,
        atb90r, aae100, atb90p) VALUES ({QX90}, {AAB}, '{UNIT}', 'HTA337', '01', '2026-01-10',
        '2026-01-01', '2027-01-01', '夹具柜337', '1', '1', '1', '5', '0', '1', '100', '20',
        '2', '1', '0')""",
    f"INSERT INTO tb90 (atb900, aab001, aab004, atb903, atb904, atb905, atb906, atb907, atb90r, aae100, atb90p) VALUES ({XQ90N}, {AAB}, '{UNIT}', 'HTB337', '01', '2026-01-10', '2026-01-01', '2028-01-01', '2', '1', '0')",
    f"INSERT INTO tb90 (atb900, aab001, aab004, atb903, atb90r, aae100, atb90p) VALUES ({XQ90O}, {AAB}, '{UNIT}', 'HT0337', '5', '0', '0')",
    f"INSERT INTO tb90 (atb900, aab001, aab004, atb903, atb90r, aae100, atb90p) VALUES ({BG90}, {AAB}, '{UNIT}', 'HTC337', '4', '1', '0')",
    f"""INSERT INTO tb90 (atb900, aab001, aab004, atb903, atb90r, aae100, atb90p, atb90u, atb90v,
        bae011, bae017, bae019, bae020, bae022, bae036) VALUES ({ZZ90}, {AAB}, '{UNIT}', 'HTD337',
        '5', '0', '0', '2026-12-31', '夹具终止原因337', '{FX}', '4101',
        '吉林省彩虹人才开发咨询服务有限公司', '410100000000', '1', now())""",
    f"INSERT INTO tb92 (atb920, atb900, atb910) VALUES ({TB92}, {BG90}, {TB91S['13']})",
    f"INSERT INTO tb93 (atb930, atb900, aab001, atb931) VALUES ({TB930}, {XQ90N}, {AAB}, '夹具结算单元337')",
]
for k in ("11", "12", "13", "14"):
    z = {"11": QX90, "12": XQ90N, "13": TB92, "14": ZZ90}[k]
    zo = {"11": XQ90O, "12": XQ90O, "13": BG90, "14": ZZ90}[k]
    ins.append(f"""INSERT INTO tb91 (atb910, atb911, atb912, atb91z, atb900, aab004, aab00e,
        aae019, aae036, bae036) VALUES ({TB91S[k]}, '{k}', '4', {z}, {zo}, '{UNIT}', '01',
        '夹具经办337', '2026-12-10 09:00:00', '2026-12-10 15:00:00')""")
pgerrs = []
for s in ins:
    o = psql(s)
    if o.startswith("PGERR"):
        pgerrs.append(o[:120])
ok_ins = not pgerrs
band = psql(f"SELECT (SELECT count(*) FROM ab01 WHERE aab001={AAB})"
            f" || '|' || (SELECT count(*) FROM tb90 WHERE atb900 BETWEEN {BLO} AND {BHI})"
            f" || '|' || (SELECT count(*) FROM tb92 WHERE atb920={TB92})"
            f" || '|' || (SELECT count(*) FROM tb93 WHERE atb930={TB930})"
            f" || '|' || (SELECT count(*) FROM tb91 WHERE atb910 IN ({tb91_in}))")
check("S0-fixtures", ok_ins and gate1 and band == "1|5|1|1|4",
      f"夹具带={band}(预期 1|5|1|1|4)·ins_ok={ok_ins}·闸1 键全落带={gate1}"
      f"·pgerrs={json.dumps(pgerrs, ensure_ascii=False)}·T0={json.dumps(T0)}·maxid0={MAXID0}")
if not (ok_ins and gate1 and band == "1|5|1|1|4"):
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
    def rows_loc():
        return pg.locator("#pane-tdae .el-table__row")

    # ══ U0 深链接+条件查询 ══
    pg.goto(f"{BASE}/?tab=audit&sub=tdae", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1200)
    pg.locator("#pane-tdae").locator(".el-form-item").filter(has_text="单位名称").first.locator("input").fill(UNIT)
    pg.locator("#pane-tdae").get_by_role("button", name="查询").click()
    pg.wait_for_timeout(900)
    rows = rows_loc()
    keys_seen = [rows.nth(i).inner_text().split("\n")[0].strip() for i in range(rows.count())]
    check("U0-deeplink-query", "sub=tdae" in pg.url and rows.count() == 4
          and set(keys_seen) == {str(v) for v in TB91S.values()},
          f"URL sub=tdae 保持={'sub=tdae' in pg.url}·行数={rows.count()}(预期 4)"
          f"·流水号集={sorted(keys_seen)}(4 行 atb912='4' 在网格=f3 默认)")

    def open_dlg(k):
        rows_loc().filter(has_text=str(TB91S[k])).locator("button").filter(has_text="处理").first.click()
        pg.wait_for_timeout(1000)

    def cancel_flow(k, lbl):
        """取消腿公共形: enabled 断言(禁用态转活)→点击→confirm 框文案逐字→返回框定位器"""
        d = dlg()
        btn = d.locator("button").filter(has_text=lbl).first
        en = not btn.is_disabled()
        btn.click()
        pg.wait_for_timeout(500)
        mb = pg.locator(".el-message-box:visible")
        txt = mb.inner_text() if mb.count() else ""
        title_ok = "提示信息" in txt
        verbatim = TCAN[k] in txt
        return en, mb, txt, title_ok, verbatim

    def row_gone(k, tries=30):
        for _ in range(tries):
            if rows_loc().filter(has_text=str(TB91S[k])).count() == 0:
                return True
            pg.wait_for_timeout(500)
        return rows_loc().filter(has_text=str(TB91S[k])).count() == 0

    # ══ U1a qxcl dismiss 负支(零写) ══
    open_dlg("11")
    en11, mb, txt, t_ok, v_ok = cancel_flow("11", "取消新签")
    mb.locator("button").filter(has_text="取消").first.click()
    pg.wait_for_timeout(500)
    dismiss_ok = (mb.count() == 0 and dlg().count() == 1
                  and not CAP.get("i") and not CAP.get("p"))
    p11 = psql(f"SELECT bae_void FROM tb91 WHERE atb910={TB91S['11']}")
    zw11 = p11 == "0"
    check("U1a-qxcl-dismiss", en11 and t_ok and v_ok and dismiss_ok and zw11,
          f"取消新签 enabled(禁用态转活·335 批 disabled 反转)={en11}·框 title 提示信息={t_ok}"
          f"·confirm 逐字(旧 qxcl:348)={v_ok}·框内取消→弹窗留={dismiss_ok}·零 POST={not CAP.get('i') and not CAP.get('p')}"
          f"·零写面(tb91 void={p11})={zw11}")

    # ══ U1b qxcl 确定腿 ══
    away_btn = dlg().locator("button").filter(has_text="取消新签").first
    away_btn.click(); pg.wait_for_timeout(500)
    mb = pg.locator(".el-message-box:visible")
    mb.locator("button").filter(has_text="确定").first.click()
    pg.wait_for_timeout(1200)
    closed = dlg().count() == 0
    gone = row_gone("11")
    d90 = psql(f"SELECT bae_void||'|'||atb90r FROM tb90 WHERE atb900={QX90}")
    d91 = psql(f"SELECT bae_void FROM tb91 WHERE atb910={TB91S['11']}")
    posts_i = CAP.get("i") or []
    check("U1b-qxcl-cancel", closed and gone and d90 == "1|2" and d91 == "1"
          and posts_i == [CANCEL_QX],
          f"弹窗关={closed}·网格行消失(poll≤15s)={gone}·psql tb90[{QX90}]=void|r={d90}"
          f"(预期 1|2=行删态等价·atb90r 不动)·tb91[{TB91S['11']}]void={d91}"
          f"·POST={posts_i}(预期 [{CANCEL_QX}])")

    # ══ U2 xqcl 取消续签(proc 通路) ══
    open_dlg("12")
    en12, mb, txt, t_ok, v_ok = cancel_flow("12", "取消续签")
    mb.locator("button").filter(has_text="确定").first.click()
    pg.wait_for_timeout(1500)
    closed = dlg().count() == 0
    gone = row_gone("12")
    n902 = psql(f"SELECT bae_void FROM tb90 WHERE atb900={XQ90N}")
    n930 = psql(f"SELECT atb900 FROM tb93 WHERE atb930={TB930}")
    n903 = psql(f"SELECT atb90r||'|'||atb90p||'|'||aae100||'|'||bae_void FROM tb90 WHERE atb900={XQ90O}")
    n912 = psql(f"SELECT bae_void FROM tb91 WHERE atb910={TB91S['12']}")
    posts_p = CAP.get("p") or []
    check("U2-xqcl-cancel-proc", en12 and t_ok and v_ok and closed and gone
          and n902 == "1" and n930 == str(XQ90O) and n903 == "3|1|1|0" and n912 == "1"
          and posts_p == [PROC],
          f"取消续签 enabled={en12}·confirm 逐字(旧 xqcl:334)={v_ok}·弹窗关={closed}·行消失={gone}"
          f"·psql 四步: 续签新[{XQ90N}]void={n902}(:974)·tb93[{TB930}]回迁={n930}(:976 预期 {XQ90O})"
          f"·旧协议[{XQ90O}]r|p|a100|void={n903}(:978-980)·tb91 void={n912}(:982)"
          f"·POST=/proc/{posts_p}(0 命中→首移植 UI 面)")

    # ══ U3 bgcl 取消变更 ══
    open_dlg("13")
    en13, mb, txt, t_ok, v_ok = cancel_flow("13", "取消变更")
    mb.locator("button").filter(has_text="确定").first.click()
    pg.wait_for_timeout(1200)
    closed = dlg().count() == 0
    gone = row_gone("13")
    b90 = psql(f"SELECT atb90r||'|'||bae_void FROM tb90 WHERE atb900={BG90}")
    b92 = psql(f"SELECT bae_void FROM tb92 WHERE atb920={TB92}")
    b91 = psql(f"SELECT bae_void FROM tb91 WHERE atb910={TB91S['13']}")
    posts_i = CAP.get("i") or []
    check("U3-bgcl-cancel", en13 and t_ok and v_ok and closed and gone
          and b90 == "3|0" and b92 == "1" and b91 == "1" and posts_i.count(CANCEL_BG) == 1,
          f"取消变更 enabled={en13}·confirm 逐字(旧 bgcl:182)={v_ok}·弹窗关={closed}·行消失={gone}"
          f"·psql tb90[{BG90}]=r|void={b90}(预期 3|0=恢复腿不 void=旧 :185)·tb92[{TB92}]void={b92}"
          f"·tb91 void={b91}·interaction POST={posts_i}")

    # ══ U4 zzcl 取消终止 ══
    open_dlg("14")
    en14, mb, txt, t_ok, v_ok = cancel_flow("14", "取消终止")
    mb.locator("button").filter(has_text="确定").first.click()
    pg.wait_for_timeout(1200)
    closed = dlg().count() == 0
    gone = row_gone("14")
    z90 = psql(f"SELECT (atb90u IS NULL)::int||'|'||(atb90v IS NULL)::int||'|'||(bae011 IS NULL)::int"
               f"||'|'||(bae017 IS NULL)::int||'|'||(bae019 IS NULL)::int||'|'||(bae020 IS NULL)::int"
               f"||'|'||(bae022 IS NULL)::int||'|'||(bae036 IS NULL)::int||'|'||atb90r||'|'||aae100"
               f"||'|'||atb90p||'|'||bae_void FROM tb90 WHERE atb900={ZZ90}")
    z91 = psql(f"SELECT bae_void FROM tb91 WHERE atb910={TB91S['14']}")
    posts_i = CAP.get("i") or []
    check("U4-zzcl-cancel", en14 and t_ok and v_ok and closed and gone
          and z90 == "1|1|1|1|1|1|1|1|3|1|1|0" and z91 == "1"
          and posts_i.count(CANCEL_ZZ) == 1,
          f"取消终止 enabled={en14}·confirm 逐字(旧 zzcl:76)={v_ok}·弹窗关={closed}·行消失={gone}"
          f"·psql tb90[{ZZ90}]八字段|三标志|void={z90}(预期 11111111|3|1|1|0=旧 :81-91 逐字)"
          f"·tb91 void={z91}·interaction POST={posts_i}")

    # ══ U5 等价面 UI 终态 ══
    pg.locator("#pane-tdae").get_by_role("button", name="查询").click()
    pg.wait_for_timeout(1200)
    n = rows_loc().count()
    eq_phys = psql(f"SELECT (SELECT count(*) FROM tb90 WHERE atb900 BETWEEN {BLO} AND {BHI})"
                   f" || '|' || (SELECT count(*) FROM tb91 WHERE atb910 IN ({tb91_in}))"
                   f" || '|' || (SELECT count(*) FROM tb92 WHERE atb920={TB92})"
                   f" || '|' || (SELECT count(*) FROM tb93 WHERE atb930={TB930})")
    eq_void = psql(f"SELECT (SELECT count(*) FROM tb90 WHERE atb900 IN ({QX90},{XQ90N}) AND bae_void='1')"
                   f" || '|' || (SELECT count(*) FROM tb91 WHERE atb910 IN ({tb91_in}) AND bae_void='1')"
                   f" || '|' || (SELECT count(*) FROM tb92 WHERE atb920={TB92} AND bae_void='1')")
    check("U5-equiv-ui-final", n == 0 and eq_phys == "5|4|1|1" and eq_void == "2|4|1",
          f"重查询夹具行={n}(预期 0=网格不见=旧物理删等价 UI 面)·物理行 COUNT={eq_phys}"
          f"(预期 5|4|1|1=不减)·void 计={eq_void}(预期 2|4|1=值域正确)")

    # ══ U12 console ══
    check("U12-console", not errs, f"console 零 pageerror={not errs}{('; ' + errs[0][:80]) if errs else ''}")

# ══ S9 终清+SWEEP+audit+seq ══
for t, cond in [("tb93", f"atb930 BETWEEN {BLO} AND {BHI}"),
                ("tb92", f"atb920 BETWEEN {BLO} AND {BHI}"),
                ("tb91", f"atb910 BETWEEN {BLO} AND {BHI}"),
                ("tb90", f"atb900 BETWEEN {BLO} AND {BHI} OR aab001={AAB}"),
                ("ab01", f"aab001={AAB}")]:
    psql(f"DELETE FROM {t} WHERE {cond}")
sweep = psql(f"SELECT (SELECT count(*) FROM ab01 WHERE aab001={AAB})"
             f" || '|' || (SELECT count(*) FROM tb90 WHERE atb900 BETWEEN {BLO} AND {BHI})"
             f" || '|' || (SELECT count(*) FROM tb92 WHERE atb920={TB92})"
             f" || '|' || (SELECT count(*) FROM tb93 WHERE atb930={TB930})"
             f" || '|' || (SELECT count(*) FROM tb91 WHERE atb910 IN ({tb91_in}))")
T1 = {t: int(psql(f"SELECT count(*) FROM {t}")) for t in ["ab01", "tb90", "tb91", "tb92", "tb93"]}
au = psql(f"SELECT action||'|'||count(*) FROM wb_audit_log WHERE id>{MAXID0} GROUP BY action ORDER BY action")
au_want = (f"interaction:{CANCEL_BG}|1\ninteraction:{CANCEL_QX}|1\n"
           f"interaction:{CANCEL_ZZ}|1\nproc:{PROC}|1")
check("S9-sweep-audit-seq", sweep == "0|0|0|0|0" and T1 == T0 and au == au_want,
      f"SWEEP 五域={sweep}(预期 0|0|0|0|0)·census T0==T1={T1 == T0}"
      f"·audit 留痕窗={au!r}(预期 3×interaction Cancel|1+1×proc|1·留痕不清场·写面=前端同款通道×4)")
SEQ1 = {s: psql(f"SELECT last_value FROM {s}") for s in SEQS}
d2 = {s: (int(SEQ1[s]) - int(SEQ0[s])) if SEQ1[s].lstrip('-').isdigit() and SEQ0[s].lstrip('-').isdigit() else SEQ1[s]
      for s in SEQS}
nz = {s: v for s, v in d2.items() if v not in (0, "0")}
check("S9-seq", nz == {"wb_audit_log_id_seq": 4},
      f"seq 账平={json.dumps(nz)}(预期 audit+4=3×interaction+1×proc·余十一零·夹具 9e8 显式键零发号)")

fails = [k for k, v in S.items() if not v]
print(f"\n== ui337 {len(S) - len(fails)}/{len(S)} " + ("ALL PASS" if not fails else f"FAIL={fails}"))
raise SystemExit(1 if fails else 0)
