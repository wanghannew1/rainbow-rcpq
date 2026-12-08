#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe_write_W6.py — 273 W5 S 链·jishu.js 基数域 12 键 + yue.js 市医保 4 键(16 键真点)

键册: work/ddcp273/w5_keymap.md(16 键三证·工作台聚合 proc 直调形制)。键序(依赖链):
  s1 核对×4 线(hd 键·PRC_{社保,医保,公积金,工伤}缴费基数核对)→aa97.aae214_1..4='3'
  s2 确认×4 线(qr 键·…确认)→aae214_k='1'+aae002_k=202607+tc90 写回 4 面
     (sb=atc905/aaa301/aaa304←301_1 同人 MAX·yb=aaa302/aaa306←302_1 自身·
      gjj=aaa303←303_1 同人 MAX·gs=aaa305←305_1 自身 — Jishu5Cases.kt:285-352 实文)
  s3 impCheck(PRC_基数导入校验·AA95 aaa952='2' 门+合同三键查+富化)→aa97_bp.ace10a='3'
  s4 impCommit(PRC_基数导入提交·UK 探测 INSERT·aae214_1..4='0')→aa97 新行(P_I)
     INSERT 列=Jishu5ImportCases.kt:345-372(baz001/002 三序列发号+atc900+aaa301_1)
  s5 sxTemplate(PRC_公积金基数上下限模板·AA98 双窗×TC90 候选出窗→TC0A_BP01 先删后建)
     →2 行(P_W 省分支 aaa120 substr='01'<>99 + P_T 市分支 substr='99';P_H 因 s2 确认
     atc905=3200 已入窗出局;P_I atc90w='1' 出局)
  s6 sxCheck(PRC_…调整校验·比例段+只查省限出窗+补缴三查)→tc0a_bp.ace10a='3'
  s7 sxCommit(PRC_…调整提交·v_tc90 查+UK 探测 INSERT aae114='0' — :317-336 实文)→tc0a 行
  s8 audit 三态一轮(flag 1过/3取消/2驳·同一行·Jishu5Tc0aCases.shenhe:379-440 实文):
     过→aae114='1'+tc90.aaa303←303_1+aa97.aaa303_1 同步(aae002 取前4位静默)+aa97_bg 台账
        (tname='TC0A'/tkey=atc0a0/aa97type='4')
     取消→aae114='0'+wasAudited 回滚+aa97_bg 物理删(忠实·铁律8 改造清单在册)
     驳→aae114='2'+aae113=aae013 前端驳回原因
  s9 wsbGen×4 线(PRC_{…}未申报×4·Jishu5WsbCases.weishenbao:67-152 实文·xz=sb1/yb2/gjj3/gs4)
     →aa97_dw 4 行(psum=1)+aa97_gr 4 行(P_W 全线合格·P_H 被已申报排除)
  s10 wsbLoad 读键(/wb/jishu/dw)
  s11 yue rebuild tj06 线(PRC_市医保应缴费情况·DELETE TJ0C2+引擎重建·幂等复跑=生成键幂等面)
  s12 yue rebuild social(社保月情况)/medical(市医保月情况·减员守卫+排退休)→TJ0A/TJ0C
  s13 yue confirm TJ0A+TJ0C(PRC_月转款确认·TABNAME 白名单→AAEZZZ='1'+明细 AAE013='1')
     +已确认月重建静默跳过守卫
  s14 dfCreate(PRC_月垫付情况·编排器硬序 社保11→医保21/22→工伤31/32→公积金41/42
     — Yueqk6Cases.kt:156/222 DELETE 实文·V_TB96 无结算记录→全额垫付 dfsign='1')
     →tj0z ttype='11'+'22' 行
  s15 dfLoad 读键(/wb/yue/df)
  s16 批尾: audit delta 申报+清场先清后断 15 面全零

夹具(UNIT=20991447/TB95=20991448·探针发号域显式 2099 键):
  户头 AA03H=209914('273探针户头')·⚠ab01.aaa030=numeric(6,0) 上限 999999, 2099 键域
  在此表装不下——生产 aa03 全表仅 4 行(max=4), 209914 远出业务域且非业务值匹配面
  ·4 人=P_H20990987/P_W20990986/P_T20990985/P_I20990984
  tc90=20990995(H)/20990996(W)/20990997(T)/20990998(I)·jsonb 抄真行改键(引擎费率列随真行)
  aa97 单行=20991500(P_H·UK=(aae001,aac001) 一人年一行·四线列同宽行·申报基数 3200×4·比例 12/8)
  aa97_bp id=20991510 ace100=20991530(P_I 社保基数 3200)·tc0a_bp id=20991520 ace100=20991531
  (P_T 原 5500→调 5000·否·比例 12/8)
  AA98 kind2/4 现窗 202601-202712=2230/30505(生产只读)·AA95 aaa952='2' 单行(生产只读)

恒行: 哨兵自备 16654 五件幂等 UPDATE(probe_write_W4 形制)·清场=显式 2099 键+户头 20991449
  域谓词·禁业务值匹配·先清后断·wire 500 旁响全程计数申报·凭据零字面量。
UI 形制(两页实文校准 2026-12-09): jishu 页 el-select 序=户头[0]/属地[1](filterable);
  yue 页 el-select 序=险种[0]/户头[1]/属地[2](均非 filterable→开格直点选项, "市医保"须
  ^市医保$ 精确防子串误选"市医保应缴费"); 成功路径写 .kv(rp.msg/rp.log/rp.dfLog)非
  ElMessage; rp.busy 共享→button.is-loading 消失=idle 信号; 月转款确认有 ElMessageBox
  须点确定。
输出: work/ddcp273/side_w5_realpoint.json
"""
import json, re, subprocess, time
from playwright.sync_api import sync_playwright

NEW = "http://localhost:8080"
W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp273"

UNIT, TB95 = 20991447, 20991448
AA03H = 209914
P_H, P_W, P_T, P_I = 20990987, 20990986, 20990985, 20990984
TC_H, TC_W, TC_T, TC_I = 20990995, 20990996, 20990997, 20990998
A97 = 20991500   # aa97 单行(UK=(aae001,aac001) 一人年一行·四线同宽行)
BP_ID, BP_BATCH = 20991510, 20991530
TBP_ID, TBP_BATCH = 20991520, 20991531
D = "220100000000"      # 吉林省长春市(aa12 在册·AA98 省窗消费)
DS = "229900000000"     # 省直(P_T 市分支)
YM = "202612"; Y = "2026"
PGARGS = ["psql","-h","localhost","-U","rcpq","-d","rainbow_rcpq","-tAc"]  # s15b dump 用
AFTER = {}   # per-family AFTER 快照(w5_norm 对照面)
PERSONS = [(TC_H, P_H, "273探针甲", "2201832099090101"),
           (TC_W, P_W, "273探针乙", "2201832099090102"),
           (TC_T, P_T, "273探针丙", "2201832099090103"),
           (TC_I, P_I, "273探针丁", "2201832099090104")]

def pg1(sql):
    r = subprocess.run(["psql","-h","localhost","-U","rcpq","-d","rainbow_rcpq","-tAc",sql],
        capture_output=True,text=True,env={"PGPASSWORD":"rcpq_dev","PATH":"/usr/bin:/bin"})
    if r.returncode != 0:
        raise RuntimeError(f"SQL FAIL: {r.stderr.strip()[:160]} :: {sql[:120]}")
    return (r.stdout or "").strip()

def q1(sql):
    """多段值以 '/' 拼接查询(与调用点一致), 此处切分"""
    return pg1(sql).split("/")

out = {"steps": [], "wire500": 0, "audit0": 0}
def step(name, ok, detail):
    out["steps"].append({"step": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + " :: " + json.dumps(detail, ensure_ascii=False)[:420], flush=True)
    json.dump(out, open(W + "/side_w5_realpoint.json", "w"), ensure_ascii=False, indent=1)
    if not ok:
        cleanup()
        raise SystemExit(f"FAIL-FAST @ {name}")

# ---------- 哨兵自备(恒行·probe_write_W4 形制) ----------
def sentinel():
    for col, v in (("aae00c","13333333333"),("cab299","220100000000"),("aac013","2"),
                   ("aae00p","1"),("aae00r","0")):
        pg1(f"UPDATE ac01 SET {col}=coalesce(nullif({col},''),'{v}') WHERE aac001=16654")

# ---------- 夹具 ----------
def fixtures():
    sentinel()
    pg1(f"INSERT INTO tb93 (atb900, atb930, aab001, atb931, atb90y) VALUES ({TB95}, {UNIT}, {UNIT}, '273探针单元', '1')")
    pg1(f"""INSERT INTO ab01 SELECT (jsonb_populate_record(NULL::ab01, to_jsonb(t)||'{{"aab001":{UNIT},"aab004":"273探针单元",
      "aab00a":"20991999","aab301":"{D}","aab019":"10","aab020":"11","aae006":"273探针地址"}}'::jsonb)).*
      FROM (SELECT * FROM ab01 WHERE aab001<10000000 AND aab004 IS NOT NULL ORDER BY aab001 DESC LIMIT 1) t""")
    pg1(f"UPDATE ab01 SET aaa030={AA03H}, aaa031='273探针户头' WHERE aab001={UNIT}")
    pg1(f"INSERT INTO aa03 (aaa030, aaa031) VALUES ({AA03H}, '273探针户头')")
    # tc90×4: jsonb 抄真行(引擎费率列 atb90l/n/o/q 等随真行)+身份键覆写+NULL 置空
    for tc, p, nm_, idc in PERSONS:
        keys = {"atc900": tc, "aac001": p, "aac003": nm_, "aac002": idc,
                "aab001": UNIT, "atb900": TB95, "atb930": UNIT, "atb931": "273探针单元",
                "aab004": "273探针单元", "atb90r": "3", "aae00p": "1", "atc90g": "1",
                "aac008": "01", "aae002": 202512,
                "aaa202": None, "aaa602": None, "aaa502": None, "aaa902": None,
                "aaa401": None, "aaa402": None, "aaa407": None, "aaa404": None,
                "aaa603": 202601, "aaa100": D, "aaa110": D, "aaa120": D, "aaa130": D,
                "atc905": 3200, "aaa301": 3200, "aaa302": 3200, "aaa305": 3200,
                "aaa303": 5000, "aaa300": 3000,
                "atc90p": "0", "atc90pa": "0", "atc90w": "0", "atc90pb": "0"}
        j = json.dumps(keys, ensure_ascii=False).replace("'", "''")
        pg1(f"""INSERT INTO tc90 SELECT (jsonb_populate_record(NULL::tc90, to_jsonb(t)||'{j}'::jsonb)).*
          FROM (SELECT * FROM tc90 WHERE atb90r='3' AND atc905 IS NOT NULL AND aaa303 IS NOT NULL
                AND coalesce(aac008,'')<>'' AND aab001<10000000 ORDER BY atc900 DESC LIMIT 1) t""")
        sets = {}
        if tc == TC_H:
            # yue/月情况族 emps 谓词要 aaa402='1'(Yueqk4Cases:44)/社保族 aaa401='1'
            # — wsb col40 支无害(P_H pCol 非 NULL 首支即中)
            sets = {"aaa401": "1", "aaa402": "1"}
        if tc == TC_W:
            sets = {"atc905": 80000, "aaa303": 6000}
        if tc == TC_T:
            sets = {"atc905": 70000, "aaa303": 5500, "aaa120": DS, "atc90p": "1",
                    "atc90pa": "1", "atc90pb": "1", "aaa502": 202601, "aaa602": 202601,
                    "aaa902": 202601}
        if tc == TC_I:
            sets = {"atc90pa": "1", "atc90w": "1", "atc90pb": "1"}
        if sets:
            setcols = ", ".join(sets.keys())
            setvals = ", ".join("NULL" if v is None else str(v) for v in sets.values())
            pg1(f"UPDATE tc90 SET ({setcols}) = ({setvals}) WHERE atc900={tc}")
    # aa97 单行(P_H·UK=(aae001,aac001) 一人年一行·四线列同宽行·jishu.js:198 渲染即此)
    pg1(f"""INSERT INTO aa97 (aaa970, atc900, aac001, aaa030, aaa100, aaa110, aaa120, aaa130,
          aae001, aaa301_1, aaa302_1, aaa303_1, aaa305_1, aac003, aac002, atb90s_dw, atb90s_gr)
          VALUES ({A97}, {TC_H}, {P_H}, {AA03H}, '{D}', '{D}', '{D}', '{D}',
          {Y}, 3200, 3200, 3200, 3200, '273探针甲', '2201832099090101', '12', '8')""")
    # aa97_bp(P_I·社保基数 3200)
    pg1(f"""INSERT INTO aa97_bp (id, ace100, aac002, aac003, atb930, aaa030, aae001,
          aaa301_1, atb90s_dw, atb90s_gr)
          VALUES ({BP_ID}, {BP_BATCH}, '2201832099090104', '273探针丁', {UNIT}, {AA03H},
          {Y}, '3200', '12', '8')""")
    # tc0a_bp(P_T·原 5500→调 5000·否·比例 12/8)
    pg1(f"""INSERT INTO tc0a_bp (id, ace100, aac002, aac003, atb930, aaa303_1, aaa303_2,
          atc0a1, aae002, atb90s_dw, atb90s_gr)
          VALUES ({TBP_ID}, {TBP_BATCH}, '2201832099090103', '273探针丙', {UNIT},
          5500, 5000, '否', {YM}, '12', '8')""")
    # preflight 序列地板申报(269 课)
    floors = {}
    for s, tbl, col in (("seq_aa97_aaa970","aa97","aaa970"),("seq_tc0a_atc0a0","tc0a","atc0a0"),
                        ("seq_aa97_dw_fid","aa97_dw","fid"),("seq_aa97_gr_cid","aa97_gr","cid")):
        lv = int(pg1(f"SELECT last_value FROM {s}"))
        mx = int(pg1(f"SELECT coalesce(max({col}),0) FROM {tbl}"))
        floors[s] = {"last": lv, "max": mx, "ok": lv >= mx}
    out["seq_floors"] = floors
    out["aa98_window"] = pg1(f"SELECT string_agg(aaa981||':'||aaa985||'-'||aaa986,',') FROM aa98 "
                             f"WHERE aaa981 IN ('2','4') AND aaa987<={YM} AND aaa988>={YM}")
    out["aa95_cnt"] = pg1("SELECT count(*) FROM aa95 WHERE aaa952='2'")
    out["audit0"] = int(pg1("SELECT count(*) FROM wb_audit_log"))

def cleanup():
    dom = AA03H
    tcs = f"({TC_H},{TC_W},{TC_T},{TC_I})"
    for sql in [
        f"DELETE FROM aa97 WHERE aaa970={A97} OR (aae001={Y} AND (aaa030={dom} OR aac001 IN {tcs}))",
        f"DELETE FROM aa97_bp WHERE ace100={BP_BATCH} OR id={BP_ID}",
        f"DELETE FROM aa97_dw WHERE aaa030={dom}",
        f"DELETE FROM aa97_gr WHERE aaa030={dom}",
        f"DELETE FROM tc0a_bp01 WHERE atb930={UNIT}",
        f"DELETE FROM tc0a_bp WHERE ace100={TBP_BATCH} OR id={TBP_ID}",
        f"DELETE FROM tc0a WHERE atb930={UNIT} OR atc900 IN {tcs}",
        f"DELETE FROM aa97_bg WHERE tname='TC0A' AND atc900 IN {tcs}",
        f"DELETE FROM tj0c2 WHERE aaa030={dom} OR atb930={UNIT}",
        f"DELETE FROM tj0c1 WHERE aaa030={dom} OR atb930={UNIT}",
        f"DELETE FROM tj0c WHERE aaa030={dom} OR atb930={UNIT}",
        f"DELETE FROM tj0a1 WHERE aaa030={dom} OR atb930={UNIT}",
        f"DELETE FROM tj0a WHERE aaa030={dom} OR atb930={UNIT}",
        f"DELETE FROM tj0z WHERE aaa030={dom} OR atb930={UNIT}",
        f"DELETE FROM aa03 WHERE aaa030={dom}",
        f"DELETE FROM tc90 WHERE atc900 IN {tcs}",
        f"DELETE FROM ab01 WHERE aab001={UNIT}",
        f"DELETE FROM tb93 WHERE atb930={UNIT}",
    ]:
        try:
            pg1(sql)
        except Exception as e:
            print("cleanup:", str(e)[:100])

# ---------- UI helpers(271 终形+两页实文校准) ----------
def wait_idle(pg, cap=25):
    """rp.busy 共享→页面任一 button.is-loading 消失=操作完成信号"""
    end = time.time() + cap
    while time.time() < end:
        if pg.locator("button.is-loading").count() == 0:
            pg.wait_for_timeout(300)
            if pg.locator("button.is-loading").count() == 0:
                return True
        pg.wait_for_timeout(200)
    return False

def kv_text(pg, nth=0):
    try:
        return pg.locator(".page .kv").nth(nth).inner_text()
    except Exception:
        return ""

def pick_select(pg, scope, idx, text, exact=False, fill=True):
    """el-select 第 idx 个; filterable 页 fill 过滤, 非 filterable 直接点选项"""
    sel = scope.locator(".el-select").nth(idx)
    sel.click(); pg.wait_for_timeout(500)
    if fill:
        sel.locator("input").first.fill(text, force=True); pg.wait_for_timeout(700)
    pat = re.compile(f"^{re.escape(text)}$") if exact else None
    opts = (pg.locator(".el-select-dropdown:visible .el-select-dropdown__item")
            .filter(has_text=pat) if pat else
            pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").filter(has_text=text))
    opts.last.click(); pg.wait_for_timeout(400)

def run():
    fixtures()
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        pg = b.new_context(viewport={"width": 1780, "height": 1150}).new_page()
        def on_resp(r):
            if r.status >= 500:
                out["wire500"] += 1
        pg.on("response", on_resp)

        # ── per-family AFTER 快照原语(w5_norm 对照面·全列 row_to_json) ──
        def _pgq(sql):
            r = subprocess.run(PGARGS + [sql], capture_output=True, text=True,
                               env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
            if r.returncode != 0:
                raise RuntimeError("PG FAIL: " + r.stderr[:300])
            return (r.stdout or "").strip()
        def dump_after(tag, table, where, order=None):
            q = f"SELECT * FROM {table} WHERE {where}" + (f" ORDER BY {order}" if order else "") + " LIMIT 1"
            s = _pgq(f"SELECT row_to_json(t)::text FROM ({q}) t")
            AFTER[tag] = json.loads(s) if s else None
        def dump_after_many(tag, table, where, order="id"):
            s = _pgq(f"SELECT coalesce(json_agg(t)::text,'[]') FROM (SELECT * FROM {table} WHERE {where} ORDER BY {order}) t")
            AFTER[tag] = json.loads(s) if s else []

        # ===== s0 健康面: jishu 页 init =====
        pg.goto(NEW + "/?tab=jishu", wait_until="networkidle", timeout=60000)
        pg.wait_for_timeout(2500)
        step("s0.jishu_init", pg.locator("#tab-hd").count() > 0, {"page": "jishu"})

        jishu = pg.locator(".page").first
        pick_select(pg, jishu, 0, "273探针户头")           # filterable 户头
        pick_select(pg, jishu, 1, D)                        # filterable 属地
        hd_tab = pg.locator("#pane-hd")

        # ===== s1 核对×4 线(hd 键) =====
        for ln, label, k in (("sb","社保",1),("yb","医保",2),("gjj","公积金",3),("gs","工伤",4)):
            hd_tab.locator(".el-radio-button", has_text=label).first.click()
            pg.wait_for_timeout(400)
            hd_tab.locator("button", has_text="核对").first.click()
            wait_idle(pg); pg.wait_for_timeout(400)
            v = pg1(f"SELECT coalesce(aae214_{k},'-') FROM aa97 WHERE aaa970={A97}")
            step(f"s1.hd_{ln}", v == "3", {"kv": kv_text(pg)[:50], "aae214": v})

        # ===== s2 确认×4 线(qr 键·tc90 写回面=Jishu5Cases.kt:285-352 实文) =====
        for ln, label, k, tc90set in (
                ("sb","社保",1,"atc905=3200 AND aaa301=3200 AND aaa304=3200"),
                ("yb","医保",2,"aaa302=3200 AND aaa306=3200"),
                ("gjj","公积金",3,"aaa303=3200"),
                ("gs","工伤",4,"aaa305=3200")):
            hd_tab.locator(".el-radio-button", has_text=label).first.click()
            pg.wait_for_timeout(300)
            hd_tab.locator("button", has_text="确认").first.click()
            wait_idle(pg); pg.wait_for_timeout(500)
            v214 = pg1(f"SELECT coalesce(aae214_{k},'-')||'/'||coalesce(aae002_{k}::text,'-') FROM aa97 WHERE aaa970={A97}")
            v90 = pg1(f"SELECT ({tc90set}) FROM tc90 WHERE atc900={TC_H}")
            step(f"s2.qr_{ln}", v214 == "1/202607" and v90 == "t",
                 {"kv": kv_text(pg)[:50], "aa97": v214, "tc90": tc90set})
        # 核对 guard 复验: 已确认年度不重新核对(heduiGuard 静默跳过·行不被改写)
        hd_tab.locator(".el-radio-button", has_text="社保").first.click(); pg.wait_for_timeout(300)
        hd_tab.locator("button", has_text="核对").first.click()
        wait_idle(pg)
        v = pg1(f"SELECT coalesce(aae214_1,'-') FROM aa97 WHERE aaa970={A97}")
        step("s2b.hd_guard_skip", v == "1", {"aae214_1_stays": v, "kv": kv_text(pg)[:60]})

        # ===== s3/s4 导入校验/提交 =====
        pg.locator("#tab-imp").click(); pg.wait_for_timeout(900)
        imp = pg.locator("#pane-imp")
        imp.locator("input[placeholder*='手输批次号']").fill(str(BP_BATCH)); pg.wait_for_timeout(300)
        imp.locator("button", has_text="校验").first.click()
        wait_idle(pg); pg.wait_for_timeout(400)
        v = pg1(f"SELECT coalesce(ace10a,'-')||'/'||coalesce(ace10b,'-') FROM aa97_bp WHERE id={BP_ID}")
        step("s3.imp_check", v.startswith("3"), {"kv": kv_text(pg)[:60], "ace10a/b": v})
        imp.locator("button", has_text="提交").first.click()
        wait_idle(pg); pg.wait_for_timeout(500)
        v1 = pg1(f"SELECT coalesce(ace10a,'-') FROM aa97_bp WHERE id={BP_ID}")
        new970 = pg1(f"SELECT coalesce(max(aaa970),0) FROM aa97 WHERE aac001={P_I} AND aae001={Y}")
        v2 = (pg1(f"SELECT coalesce(aaa301_1::text,'-')||'/'||coalesce(atc900::text,'-')||'/'||coalesce(atb930::text,'-')||'/'||aae214_1 FROM aa97 WHERE aaa970={new970}")
              if new970 != "0" else "-/-/-/-")
        seg = v2.split("/")
        step("s4.imp_commit", v1 == "1" and len(seg) == 4 and seg[0].startswith("3200")
             and seg[1] == str(TC_I) and seg[2] == str(UNIT) and seg[3] == "0",
             {"kv": kv_text(pg)[:60], "ace10a": v1, "new_aaa970": new970, "row": v2})

        # ===== s5 上下限模板 =====
        pg.locator("#tab-sx").click(); pg.wait_for_timeout(900)
        sx = pg.locator("#pane-sx")
        sx.locator("input").first.fill(str(UNIT)); pg.wait_for_timeout(300)
        sx.locator("button", has_text="生成模板").first.click()
        wait_idle(pg); pg.wait_for_timeout(500)
        cnt = int(pg1(f"SELECT count(*) FROM tc0a_bp01 WHERE atb930={UNIT}"))
        ids = pg1(f"SELECT string_agg(aac002,',') FROM tc0a_bp01 WHERE atb930={UNIT}")
        step("s5.sx_template", cnt == 2 and "2099090102" in ids and "2099090103" in ids,
             {"kv": kv_text(pg)[:60], "rows": cnt, "aac002s": ids})

        # ===== s6 上下限校验 =====
        sx.locator("input").nth(1).fill(str(TBP_BATCH)); pg.wait_for_timeout(300)
        sx.locator("button", has_text="校验").first.click()
        wait_idle(pg); pg.wait_for_timeout(400)
        v = pg1(f"SELECT coalesce(ace10a,'-')||'/'||coalesce(ace10b,'-') FROM tc0a_bp WHERE id={TBP_ID}")
        step("s6.sx_check", v.startswith("3"), {"kv": kv_text(pg)[:80], "ace10a/b": v})

        # ===== s7 上下限提交(先填调整年月→提交内置 loadAudit 带过滤防全表渲染) =====
        sx.locator("input[placeholder='如 202611']").fill(YM); pg.wait_for_timeout(300)
        sx.locator("button", has_text="提交").first.click()
        wait_idle(pg); pg.wait_for_timeout(600)
        bp_after = pg1(f"SELECT coalesce(ace10a,'-')||'/'||coalesce(ace10b,'-') FROM tc0a_bp WHERE id={TBP_ID}")
        row = q1(f"SELECT coalesce(atc0a0::text,'-')||'/'||coalesce(aae114,'-')||'/'||coalesce(aaa303_1::text,'-')||'/'||coalesce(aae002::text,'-') FROM tc0a WHERE atc900={TC_T}") if int(pg1(f"SELECT count(*) FROM tc0a WHERE atc900={TC_T}")) else ["-","-","-","-"]
        step("s7.sx_commit", row[1] == "0" and row[2].startswith("5000") and row[3] == YM,
             {"kv": kv_text(pg)[:80], "bp_after(ace10a/b)": bp_after,
              "tc0a(atc0a0/114/303_1/aae002)": row})
        ATC0A0 = row[0]

        # ===== s8 审核三态一轮 =====
        sx.locator("button").filter(has_text=re.compile(r"^查询$")).first.click()
        pg.wait_for_timeout(1200)
        audit_tbl = sx.locator(".el-table").last
        def audit_row():
            return audit_tbl.locator(".el-table__row", has_text="273探针丙").first
        # flag=1 通过
        audit_row().locator(".el-checkbox").first.click(); pg.wait_for_timeout(400)
        sx.locator("button", has_text="通过").first.click()
        wait_idle(pg); pg.wait_for_timeout(500)
        v = q1(f"SELECT coalesce(aae114,'-')||'/'||coalesce(aaa303::text,'-') FROM tc0a WHERE atc0a0={ATC0A0}")
        v90 = pg1(f"SELECT aaa303::text FROM tc90 WHERE atc900={TC_T}")
        v97 = pg1(f"SELECT coalesce(aaa303_1::text,'-') FROM aa97 WHERE aae001={Y} AND atc900={TC_T}")
        bg = pg1(f"SELECT count(*) FROM aa97_bg WHERE tname='TC0A' AND tkey={ATC0A0}")
        step("s8a.audit_pass", v[0] == "1" and v90.startswith("5000") and bg == "1" and v97 == "",
             {"kv": kv_text(pg)[:60], "tc0a": v[0], "tc90_aaa303": v90,
              "aa97_sync(空=无行静默;msg 尾串为固定拼接 :453)": v97, "bg": bg})
        # bg 行即时拍(s8b 取消物理删前·与 O 侧 O6a 腿后 dump 同时刻语义·w5_norm 对拍面)
        dump_after("O6a_aa97_bg", "aa97_bg",
                   f"tname='TC0A' AND tkey={ATC0A0}", order="id desc")
        # flag=3 取消(wasAudited 回滚+台账物理删)
        audit_row().locator(".el-checkbox").first.click(); pg.wait_for_timeout(400)
        sx.locator("button", has_text="取消审核").first.click()
        wait_idle(pg); pg.wait_for_timeout(500)
        v = q1(f"SELECT coalesce(aae114,'-')||'/'||coalesce(aaa303::text,'-') FROM tc0a WHERE atc0a0={ATC0A0}")
        v90 = pg1(f"SELECT aaa303::text FROM tc90 WHERE atc900={TC_T}")
        bg = pg1(f"SELECT count(*) FROM aa97_bg WHERE tname='TC0A' AND tkey={ATC0A0}")
        step("s8b.audit_cancel", v[0] == "0" and v90.startswith("5500") and bg == "0",
             {"kv": kv_text(pg)[:50], "tc0a": v[0], "tc90_aaa303_rollback": v90, "bg": bg})
        # flag=2 驳回
        audit_row().locator(".el-checkbox").first.click(); pg.wait_for_timeout(400)
        sx.locator("input[placeholder='驳回原因']").fill("273探针驳回")
        sx.locator("button", has_text="驳回").first.click()
        wait_idle(pg); pg.wait_for_timeout(500)
        v = q1(f"SELECT coalesce(aae114,'-')||'/'||coalesce(aae113,'-') FROM tc0a WHERE atc0a0={ATC0A0}")
        step("s8c.audit_reject", v[0] == "2" and v[1] == "273探针驳回",
             {"kv": kv_text(pg)[:50], "aae114/113": v})

        # ===== s9 未申报×4(wsbGen 无 kv 成功消息→busy-idle+DB 断言) =====
        pg.locator("#tab-wsb").click(); pg.wait_for_timeout(900)
        wsb = pg.locator("#pane-wsb")
        for ln, label in (("sb","社保"),("yb","医保"),("gjj","公积金"),("gs","工伤")):
            wsb.locator(".el-radio-button", has_text=label).first.click()
            pg.wait_for_timeout(300)
            wsb.locator("button", has_text="生成清单").first.click()
            wait_idle(pg); pg.wait_for_timeout(400)
        dw = pg1(f"SELECT string_agg(xz||':'||psum,',' ORDER BY xz) FROM aa97_dw WHERE aaa030={AA03H}")
        gr = int(pg1(f"SELECT count(*) FROM aa97_gr WHERE aaa030={AA03H}"))
        grw = pg1(f"SELECT count(*) FROM aa97_gr WHERE aaa030={AA03H} AND aac001={P_W}")
        step("s9.wsb_gen_x4", dw == "1:1,2:1,3:1,4:1" and gr == 4 and int(grw) == 4,
             {"dw(xz:psum)": dw, "gr_rows": gr, "gr_P_W": grw})

        # ===== s10 未申报读面 =====
        wsb.locator("button", has_text="查询清单").first.click(); pg.wait_for_timeout(1200)
        nrows = wsb.locator(".el-table").first.locator(".el-table__row").count()
        step("s10.wsb_load", nrows >= 1, {"dw_rows_ui": nrows})

        # ===== s11 yue rebuild tj06(生成键幂等面) =====
        pg.goto(NEW + "/?tab=yue", wait_until="networkidle", timeout=60000)
        pg.wait_for_timeout(2500)
        yue = pg.locator(".page").first
        pick_select(pg, yue, 1, "273探针户头", fill=False)   # 非 filterable→直点
        pick_select(pg, yue, 2, D, fill=False)               # 属地直点
        fm = yue.locator(".el-form-item", has_text="年月")
        fm.locator("input").fill("2026-12"); pg.keyboard.press("Enter"); pg.wait_for_timeout(400)
        pick_select(pg, yue, 0, "市医保应缴费", fill=False)  # 险种精确唯一
        yue.locator("button", has_text="重建月台账").first.click()
        wait_idle(pg); pg.wait_for_timeout(800)
        c1 = int(pg1(f"SELECT count(*) FROM tj0c2 WHERE aaa030={AA03H} AND aae002={YM}"))
        kv1 = kv_text(pg)
        yue.locator("button", has_text="重建月台账").first.click()   # 幂等复跑
        wait_idle(pg); pg.wait_for_timeout(800)
        c2 = int(pg1(f"SELECT count(*) FROM tj0c2 WHERE aaa030={AA03H} AND aae002={YM}"))
        step("s11.tj06_rebuild_idem", c1 >= 1 and c1 == c2,
             {"kv1": kv1[:50], "rows1": c1, "rows2": c2})

        # ===== s12 yue rebuild social/medical =====
        pick_select(pg, yue, 0, "社保", exact=True, fill=False)
        yue.locator("button", has_text="重建月台账").first.click()
        wait_idle(pg, cap=40); pg.wait_for_timeout(800)
        ca = int(pg1(f"SELECT count(*) FROM tj0a WHERE aaa030={AA03H} AND aae002={YM}"))
        step("s12a.rebuild_social", ca >= 1, {"kv": kv_text(pg)[:60], "tj0a_rows": ca})
        pick_select(pg, yue, 0, "市医保", exact=True, fill=False)
        yue.locator("button", has_text="重建月台账").first.click()
        wait_idle(pg, cap=40); pg.wait_for_timeout(800)
        cc = int(pg1(f"SELECT count(*) FROM tj0c WHERE aaa030={AA03H} AND aae002={YM}"))
        cc1 = int(pg1(f"SELECT count(*) FROM tj0c1 WHERE aaa030={AA03H} AND aae002={YM}"))
        step("s12b.rebuild_medical", cc >= 1 and cc1 >= 1,
             {"kv": kv_text(pg)[:60], "tj0c_rows": cc, "tj0c1_rows": cc1})

        # ===== s13 月转款确认 TJ0A+TJ0C(ElMessageBox 须点确定) =====
        pick_select(pg, yue, 0, "社保", exact=True, fill=False)
        yue.locator("button", has_text="月转款确认").first.click()
        pg.wait_for_timeout(800)
        pg.locator(".el-message-box__btns .el-button--primary").click()
        wait_idle(pg); pg.wait_for_timeout(800)
        va = pg1(f"SELECT string_agg(coalesce(aaezzz,'-'),',') FROM tj0a WHERE aaa030={AA03H} AND aae002={YM}")
        step("s13a.confirm_tj0a", set(va.split(",")) == {"1"}, {"kv": kv_text(pg)[:50], "aaezzz": va})
        pick_select(pg, yue, 0, "市医保", exact=True, fill=False)
        yue.locator("button", has_text="月转款确认").first.click()
        pg.wait_for_timeout(800)
        pg.locator(".el-message-box__btns .el-button--primary").click()
        wait_idle(pg); pg.wait_for_timeout(800)
        vc = pg1(f"SELECT string_agg(coalesce(aaezzz,'-'),',') FROM tj0c WHERE aaa030={AA03H} AND aae002={YM}")
        vdet = pg1(f"SELECT count(*) FROM tj0c1 WHERE aaa030={AA03H} AND aae002={YM} AND coalesce(aae013,'-')='1'")
        step("s13b.confirm_tj0c", set(vc.split(",")) == {"1"} and int(vdet) >= 1,
             {"kv": kv_text(pg)[:50], "aaezzz": vc, "detail_013": vdet})
        # 已确认月重建静默跳过守卫
        yue.locator("button", has_text="重建月台账").first.click()
        wait_idle(pg); pg.wait_for_timeout(600)
        vc2 = pg1(f"SELECT count(*) FROM tj0c WHERE aaa030={AA03H} AND aae002={YM}")
        step("s13c.rebuild_confirmed_skip", int(vc2) == cc,
             {"kv": kv_text(pg)[:60], "tj0c_still": vc2})

        # ===== s14 月垫付(编排器硬序·dfLog=第 2 个 kv) =====
        yue.locator("button", has_text="生成垫付台账").first.click()
        wait_idle(pg, cap=40); pg.wait_for_timeout(800)
        z = pg1(f"SELECT string_agg(ttype||':'||coalesce(dfsign,'-')||':'||coalesce(dfmoney::text,'-'),',' ORDER BY ttype) FROM tj0z WHERE aaa030={AA03H} AND aae002={YM}")
        step("s14.df_create", "11:1:" in z and "22:1:" in z,
             {"dfLog": kv_text(pg, 1)[:60], "tj0z(ttype:dfsign:money)": z})

        # ===== s15 垫付读面 =====
        yue.locator("button", has_text="查询垫付台账").first.click(); pg.wait_for_timeout(1200)
        zrows = yue.locator(".el-table").last.locator(".el-table__row").count()
        step("s15.df_load", zrows >= 2, {"ui_rows": zrows})

        # ===== s15b per-family AFTER 全列快照(w5_norm 对照面·清场前·与 ora_after_w5 key 族对齐
        #      ·dump 原语定义在 run() 顶部——O6a_aa97_bg 须在 s8a 后即时拍=取消物理删前) =====
        dump_after("O2_aa97_A97", "aa97", f"aaa970={A97}")
        dump_after("O2_tc90_TCH", "tc90", f"atc900={TC_H}")
        dump_after("O4b_aa97_bp", "aa97_bp", f"ace100={BP_BATCH}", order="id desc")
        dump_after("O5_tc0a", "tc0a", f"atb930={UNIT}", order="atc0a0 desc")
        # O6a_aa97_bg 不在此拍——s8a 后即时拍(s8b 取消物理删前·见 s8a 段)
        dump_after("O6d_tc0a", "tc0a", f"atc0a0=(SELECT max(atc0a0) FROM tc0a WHERE atb930={UNIT})")
        dump_after_many("O7_aa97_dw", "aa97_dw", f"aaa030={AA03H} AND aae001='{Y}'", order="xz")
        dump_after_many("O8_tj0c2", "tj0c2", f"aaa030={AA03H} AND aae002={YM}", order="atb930")
        dump_after("O9a_tj0a", "tj0a", f"aaa030={AA03H} AND aae002={YM}", order="atb930")
        dump_after("O9b_tj0a", "tj0a", f"aaa030={AA03H} AND aae002={YM}", order="atb930")
        dump_after("O9b_tj0c_S", "tj0c", f"aaa030={AA03H} AND aae002={YM}", order="atb930")
        dump_after_many("O10_tj0z", "tj0z", f"aaa030={AA03H} AND aae002={YM}", order="ttype")
        step("s15b.pg_after_dump", len(AFTER) >= 12, {"families": len(AFTER)})

        b.close()
    # ===== s16 批尾: audit delta + 先清后断 =====
    audit1 = int(pg1("SELECT count(*) FROM wb_audit_log"))
    cleanup()
    zero = {}
    for t, col, val in (("aa97","aaa030",AA03H),("aa97_bp","ace100",BP_BATCH),
                        ("aa97_dw","aaa030",AA03H),("aa97_gr","aaa030",AA03H),
                        ("tc0a_bp01","atb930",UNIT),("tc0a_bp","ace100",TBP_BATCH),
                        ("tc0a","atb930",UNIT),("tj0c2","aaa030",AA03H),
                        ("tj0c","aaa030",AA03H),("tj0a","aaa030",AA03H),
                        ("tj0z","aaa030",AA03H),("aa03","aaa030",AA03H),
                        ("tc90","atb930",UNIT),("ab01","aab001",UNIT),("tb93","atb930",UNIT)):
        zero[t] = int(pg1(f"SELECT count(*) FROM {t} WHERE {col}={val}"))
    bad = {k: v for k, v in zero.items() if v != 0}
    out["audit_delta"] = audit1 - out["audit0"]
    step("s16.cleanup_zero", not bad, {"residue": bad or "zero",
                                        "audit_delta": out["audit_delta"],
                                        "wire500": out["wire500"]})
    json.dump(out, open(W + "/side_w5_realpoint.json", "w"), ensure_ascii=False, indent=1)
    json.dump(AFTER, open(W + "/pg_after_w5.json", "w"), ensure_ascii=False, indent=1)  # w5_norm S 侧对照面
    n_pass = sum(1 for s in out["steps"] if s["ok"])
    print(f"VERDICT {'PASS' if all(s['ok'] for s in out['steps']) else 'FAIL'} {n_pass}/{len(out['steps'])}")

if __name__ == "__main__":
    try:
        run()
    except SystemExit:
        raise
    except Exception as e:
        cleanup()
        raise
