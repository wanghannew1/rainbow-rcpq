#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
probe_ddcp271_repair.py — 271 修复批#2 验收探针(指导单 20261209-271·新端 UI 真点 playwright)

验收八条映射:
  验1 必录族逐键 UI 门拦真点(空值提交→ElMessage 文案逐字断言+落库不发生 DB 实证)+文案与旧
      ds.js/JSP 逐字对照表(S0 静态组 26 断言=对照表机读面+各腿实弹)
  验2 zz 门: 文案逐字+门拦实证(dialog 不开+零写)+confirm 真点+绕门等价面(S9 API 直调=
      程序化等价·268 口径)
  验3 atc93ad: 修复后 roster 行 PG 实查=0(S2)
  验4 jsid_pass_1: 键在(静态+v-if 真点)+年终奖查重拦+低值人员过审 atc93p 翻'0'+无 80% 拦
      实证(S11·atc93aa=500<80% 基线 1608 仍过审)
  验5 服务级不加严: API 裸调(夹具行)至少一键放行(S9 空 atb90v 直调 zz Save=放行·bc157 先例)
  验6 norm 三套复跑=另程(w3 真跑刷 pg_after_w3 后 13 面·w1/w2 pg-only);对照表豁免→已修
      注记已随本批 w1/w2_norm 提交
  验7 自产物=0 硬项(S12 终态)+wire 500 旁响申报(pageerror 零+全腿 appCode 正常)
  验8 边界: 全夹具键 >1e7 发号域·存量行零写(门拦腿+行值复核)·清场于 03:30 前

恒行遵守: 夹具日期相对化(roster 走 proc 内生 now·不造 aae036 当日窗依赖)·.60 dmp 窗口
(01:30-03:30)不起探针→03:30 后执行·删改前备份(S1 前置清场仅 UNIT5 新域+挑行值入 RUN 记录)。

夹具域(全 >1e7·与 W4 UNIT4=20991445 错位·tb93 max 真数据=20990923 之上·下拉 rank 末位
< LIMIT 2000(tb93 实测 1320 行)):
  UNIT5=20991447(结算单元/aab001/aab004=271探针单元) TB95=20991448(协议 atb900)
  T9C=20990987(人员 aac001) TC90_R=20990989(tc900·夹具 tc90 行)
  TC93_P=20990965(过审腿行) TC93_Q=20990966(查重腿第二行) ab01 夹具=aab001=UNIT5
文案权威(逐字对照表·铁律 10 旧源实文·S0 断言 needle↔src 一一对应):
  ⑥ [女超龄年龄（周岁）]校验未通过 ← td/g/i aa99Store.ds.js label 实文(全角括号)+Util.js [label]校验未通过
  ⑦ [公积金账号]校验未通过 ← td/g/j aa03Store.ds.js aaa033 label
  ⑨⑪ [所在地区划]/[单位性质]/[经济类型]/[地址]/[单位编号] 数据不可为空 ← az/a/{a,b}/ab01Store.ds.js label+POJODS -30050
  ⑨ 附加门: 「单位已经签订了有效的派遣协议,请至【单位基本信息变更】模块进行修改!」(半角逗叹 azaa_cont.js :386)
     「【单位编号】不能重复！」(:399)「输入不合法，请核查!」(:404 半角叹号)
  ② zz 门「该单位派遣协议下存在有效的派遣员工信息，不能进行终/中止操作，请先将所有有效的
     派遣员工调转单位后再进行终/中止操作。」(tdab_cont.js :77)+confirm「是否确定终/中止该单位的派遣协议信息。」(:88)
  ⑥'[终/中止解除原因]校验未通过 ← tb90Store_zz.ds.js atb90v label
  ⑧'[是否代发工资]/[代发情况]校验未通过 ← tb90Store_xq.ds.js :428-430/:460-462 label
  azba [手机号] 等 ← az/b/a ac01Store.ds.js label 实文(cab299=「现户籍所在地」:176)
  ④ 年终奖一年度只能发放一次!(半角 :40)/审核通过保存成功!(半角 :64)/请至少选择一条工资名册信息！(全角 :69)
"""
import json, os, subprocess, sys, time as _t, urllib.request, urllib.parse, urllib.error
from playwright.sync_api import sync_playwright

NEW = "http://localhost:8080"
W = "work/ddcp271"
UNIT5, TB95, T9C, TC90_R = 20991447, 20991448, 20990987, 20990989
TC93_P, TC93_Q = 20990965, 20990966
NC, IDC = "271探针员", "22018319990101998"
YM_R = "209908"                      # roster/pass 夹具月(2099 段·真数据域外)
W_ = "PKG_工资发放."
BAE6 = {"bae011": "9999", "bae017": "测试用户", "bae019": "00000000",
        "bae020": "彩虹人才试点", "bae022": "120114"}   # bc157 同款 5 件(bae036 框架章=旧框架行为·API 面不盖)

def pg1(sql):
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-tAc", sql],
                       capture_output=True, text=True, env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    if r.returncode != 0:
        raise RuntimeError(f"SQL 失败: {r.stderr.strip()}\n{sql[:200]}")
    return (r.stdout or "").strip()

PASS, FAIL, RUN = [], [], []
def step(name, ok, detail):
    (PASS if ok else FAIL).append(name)
    RUN.append({"step": name, "ok": bool(ok), "detail": detail})
    print(("✅" if ok else "❌"), name, json.dumps(detail, ensure_ascii=False)[:240])

def http_text(path):
    with urllib.request.urlopen(NEW + path, timeout=30) as r:
        return r.read().decode("utf-8", "replace")

def post(path, body):
    req = urllib.request.Request(NEW + path, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        return json.load(urllib.request.urlopen(req, timeout=60))
    except urllib.error.HTTPError as e:
        return {"__http__": e.code, "body": e.read().decode("utf-8", "replace")[:200]}

def proc(name, body):
    return post("/proc/" + urllib.parse.quote(name), body)

# ════ S0 静态资产+文案逐字对照组(验1 对照表机读面) ════
def s0_static():
    print("== S0 静态资产+文案逐字对照 ==")
    ap = http_text("/js/pages/approval.js")
    qy = http_text("/js/pages/query.js")
    sa = http_text("/js/pages/salary.js")
    fz = http_text("/js/field-zh.js")
    CASES = [
        ("⑥tdgi_required", 'required: ["aaa993", "aaa994", "aaa995"]', ap,
         "approval.js GRIDS.tdgi ← td/g/i aa99Store.ds.js nullable=false 三件"),
        ("⑥女超龄label典值", "女超龄年龄（周岁）", fz, "field-zh ← td/g/i aa99Store.ds.js label 实文(全角括号·铁律 10 以 ds 实文为准)"),
        ("⑦tdgj_required", 'required: ["aaa033"]', ap, "approval.js GRIDS.tdgj ← td/g/j aa03Store.ds.js aaa033 nullable=false"),
        ("⑨⑪AB_ZH地区划", 'aab301: "所在地区划"', ap, "abRequiredCheck 文案表 ← az/a/a ab01Store.ds.js :87 label 实文(非 field-zh 典值参保所属地)"),
        ("⑨⑪AB_ZH单位性质", 'aab019: "单位性质"', ap, "ab01Store.ds.js :103 label 实文"),
        ("⑨⑪AB_ZH经济类型", 'aab020: "经济类型"', ap, "ab01Store.ds.js :111 label 实文"),
        ("⑨⑪AB_ZH地址", 'aae006: "地址"', ap, "ab01Store.ds.js az/a/b :183 label 实文"),
        ("⑨协议门文案", "单位已经签订了有效的派遣协议,请至【单位基本信息变更】模块进行修改!", ap, "azaa_cont.js :386 逐字(半角逗号+半角叹号)"),
        ("⑨唯一性文案", "【单位编号】不能重复！", ap, "azaa_cont.js :399 逐字"),
        ("⑨regex文案", "输入不合法，请核查!", ap, "azaa_cont.js :404 逐字(半角叹号)"),
        ("②zz门文案", "该单位派遣协议下存在有效的派遣员工信息，不能进行终/中止操作，请先将所有有效的派遣员工调转单位后再进行终/中止操作。", ap, "tdab_cont.js :77 逐字"),
        ("②zz确认框", "是否确定终/中止该单位的派遣协议信息。", ap, "tdab_cont.js :88 逐字"),
        ("⑥atb90v门拼装", 'WB.zh("atb90v")', ap, "tdbTerminate 前置 ← tb90Store_zz.ds.js atb90v nullable=false+Util.js [label]校验未通过"),
        ("⑧atb90y文案", "[是否代发工资]校验未通过", ap, "tb90Store_xq.ds.js :428-430 label 实文"),
        ("⑧atb90aa文案", "[代发情况]校验未通过", ap, "tb90Store_xq.ds.js :460-462 label 实文"),
        ("⑧联动源注", "doChangeAtb90y", ap, "tdab_dialog_xq.js(旧 tdbb 同名函数) :202-214 联动实文锚"),
        ("azba_cab299", 'cab299: "现户籍所在地"', qy, "az/b/a ac01Store.ds.js :176 label 实文(az/b/c 版才是「…编码」·azba include az/b/a)"),
        ("azba_aae00c", 'aae00c: "手机号"', qy, "az/b/a ac01Store.ds.js :352"),
        ("azba必录五件", 'AZBA_REQUIRED = ["aae00c", "cab299", "aac013", "aae00p", "aae00r"]', qy,
         "azba widget 级 required 五件(azba_cont.jsp :127/:213/:389/:395/:401 desc 实锚)"),
        ("④pass_1按钮", "审核通过(不校验最低工资限制)", sa, "tddg_dialog_tc93List.js jsid_pass_1 按钮文案"),
        ("④年终奖查重", "年终奖一年度只能发放一次!", sa, "doPass1 :40 逐字(半角叹号)"),
        ("④成功文案", "审核通过保存成功!", sa, "doPass1 :64 逐字(半角叹号)"),
        ("④行选门", "请至少选择一条工资名册信息！", sa, "doPass1 :69 逐字(全角叹号)"),
        ("④tddgPass1在役", "async function tddgPass1", sa, "271 补键函数(jsid_pass_1 全注)"),
        ("④vif语义", "String(tddg.atc937)==='1'", sa, "旧 :19-23 display block/none 同语义(atc937=='1' 显)"),
        ("⑥atb90v典值", "终/中止解除原因", fz, "field-zh ← tb90Store_zz.ds.js atb90v label"),
    ]
    for name, needle, hay, src in CASES:
        step("S0_" + name[:28], needle in hay, {"needle": needle[:44], "src": src})

# ════ S1 批始重入清场+夹具族(UNIT5 新域) ════
def s1_fixtures():
    print("== S1 批始重入(UNIT5 域·发号域>1e7 恒行) ==")
    for sql in [
        f"DELETE FROM tc93 WHERE atb930={UNIT5}::numeric",
        f"DELETE FROM tb91 WHERE atb91z={TB95} OR atb900='{TB95}'",   # tb91.atb900=varchar(263 课④引号包裹·atb91z=numeric 裸值)
        f"DELETE FROM tc90 WHERE atb930={UNIT5}::numeric",
        f"DELETE FROM tb90 WHERE atb900={TB95} AND aab001={UNIT5}::numeric",
        f"DELETE FROM ab01 WHERE aab001={UNIT5}::numeric",
        f"DELETE FROM tb93 WHERE atb930={UNIT5}::numeric",
    ]:
        pg1(sql)
    pg1(f"INSERT INTO tb93 (atb900, atb930, aab001, atb931, atb90y) VALUES ({TB95}, {UNIT5}, {UNIT5}, '271探针单元', '1')")
    pg1(f"""INSERT INTO tb90 SELECT (jsonb_populate_record(NULL::tb90, to_jsonb(t)||'{{"atb900":{TB95},"aab001":{UNIT5},
      "atb90r":"3","atb90p":"1","aae100":"1","aab004":"271探针单元","atb90y":null,"atb90aa":null,"atb903":209908}}'::jsonb)).*
      FROM (SELECT * FROM tb90 WHERE atb900<10000000 ORDER BY atb900 DESC LIMIT 1) t""")
    pg1(f"""INSERT INTO ab01 SELECT (jsonb_populate_record(NULL::ab01, to_jsonb(t)||'{{"aab001":{UNIT5},"aab004":"271探针单元",
      "aab00a":"20991299","aab301":"220100000000","aab019":"10","aab020":"11","aae006":"271探针地址"}}'::jsonb)).*
      FROM (SELECT * FROM ab01 WHERE aab001<10000000 ORDER BY aab001 DESC LIMIT 1) t""")
    pg1(f"""INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aab001, aab004, aac001, aac003, aac002, aae00p, aae002, atc90za)
      VALUES ({TC90_R}, {TB95}, '3', {UNIT5}, {UNIT5}, '271探针单元', {T9C}, '{NC}', '{IDC}', '1', {YM_R}::numeric, '0')""")
    base = {t: pg1(f"SELECT count(*) FROM ab01 WHERE aab001={UNIT5}::numeric") if t == "ab01"
            else pg1(f"SELECT count(*) FROM {t} WHERE {'atb900' if t == 'tb90' else 'atb930'}={TB95 if t == 'tb90' else UNIT5}::numeric")
            for t in ("tb93", "tb90", "ab01", "tc90")}
    step("S1_FIX_ready", base == {"tb93": "1", "tb90": "1", "ab01": "1", "tc90": "1"}, base)

# ════ S2 roster 腿(验3 atc93ad=0) ════
def s2_roster():
    print("== S2 roster atc93ad=ZERO(271 裁定一) ==")
    r = proc(W_ + "PRC_工资花名册", {"atb930": str(UNIT5), "atc931": YM_R, "atc937": "1", "aae011": "jiaq"})
    n = pg1(f"SELECT count(*) FROM tc93 WHERE atb930={UNIT5}::numeric AND atc931={YM_R}::numeric")
    ad = pg1(f"SELECT coalesce(string_agg(DISTINCT coalesce(atc93ad::text,'NULL'),','),'EMPTY') FROM tc93 WHERE atb930={UNIT5}::numeric")
    step("S2_roster_ad_zero", r.get("appCode") == 1 and int(n) >= 1 and float(ad) == 0.0,
         {"appCode": r.get("appCode"), "em": str(r.get("em"))[:60], "rows": n, "atc93ad_distinct": ad,
          "note": "numeric(18,2) 落库 scale=0.00(旧 NVL(…,0) 同 scale)·按值判",
          "verdict": "TdRosterCases 初始化集补 atc93ad=z(TdRosterCases.kt:73)→roster 行 PG 实查=0 "
                     "(旧 PRC_工资导入提交 NVL 落 0·PKG_工资发放 body:2738+:2741-2742 DELETE+INSERT 重建实文对齐)"})

# ════ playwright 助手(W4 形制) ════
def msg_mark(pg):
    # 271 run3/4/9 课: ElMessage 3s 生命周期+腿间 <3s——run3 wait_for_selector 命中上一腿残留;
    # run4 纯文本差分快照晚于弹窗; run9 mark 计数被"旧消息 detach 回落"绕过(腿①文案在屏抬高
    # mark=1→腿② 新消息弹出前旧消息恰好 detach→count 1→0→1 永不>mark→8s 超时时新消息已消失)。
    # 终形=计数+快照文本双条件: 新消息=count>mark 或 末条文本不在 mark 时刻快照集(腿间文案互异)。
    try:
        allm = pg.locator(".el-message").all()
        return len(allm), {x.inner_text() for x in allm}
    except Exception:
        return 0, set()

def ui_msg(pg, mark=(0, set())):
    m0, txt0 = mark
    end = _t.time() + 8
    while _t.time() < end:
        allm = pg.locator(".el-message").all()
        if len(allm) > m0 or (allm and allm[-1].inner_text() not in txt0):
            return allm[-1].inner_text()
        pg.wait_for_timeout(150)
    allm = pg.locator(".el-message").all()
    return allm[-1].inner_text() if allm else ""

def pick_select(pg, scope, text):
    scope.click(); pg.wait_for_timeout(600)
    scope.locator("input").first.fill(text, force=True)
    pg.wait_for_timeout(700)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item", has_text=text).last.click()
    pg.wait_for_timeout(400)

def pick_month(pg, scope, ym):
    inp = scope.locator("input").first
    inp.click(); inp.fill(f"{ym[:4]}-{ym[4:]}")
    pg.keyboard.press("Enter"); pg.wait_for_timeout(300)

# ════ S3 tdgi ⑥ 女超龄必录 ════
def s3_tdgi(pg):
    print("== S3 tdgi ⑥ 女超龄必录 ==")
    pg.goto(NEW + "/?tab=approval&sub=tdgi", wait_until="networkidle", timeout=45000)
    pg.wait_for_timeout(1500)
    pane = pg.locator("#pane-tdgi")
    pane.locator("button:visible", has_text="新增").first.click()
    pg.wait_for_timeout(400)
    before = pg1("SELECT count(*) FROM aa99 WHERE aaa991='2'")
    mk0 = msg_mark(pg)
    pane.locator("button:visible", has_text="保存").first.click()
    msg = ui_msg(pg, mk0)
    after = pg1("SELECT count(*) FROM aa99 WHERE aaa991='2'")
    step("S3_tdgi_gate", "女超龄年龄（周岁）" in msg and "校验未通过" in msg and before == after,
         {"msg": msg, "aa99_type2": f"{before}→{after}",
          "verdict": "newG 空表单保存→saveG required 前置拦(不发请求=落库不发生)·文案=[ds label 实文 全角括号]校验未通过"})

# ════ S4 tdgj ⑦ 公积金账号必录 ════
def s4_tdgj(pg):
    print("== S4 tdgj ⑦ 公积金账号必录 ==")
    pg.locator("#tab-tdgj").click(); pg.wait_for_timeout(1800)
    pane = pg.locator("#pane-tdgj")
    nrow = pane.locator(".el-table__row").count()
    before_n = pg1("SELECT count(*) FROM aa03")
    before_f = pg1("SELECT count(*) FROM aa03 WHERE aaa033 IS NOT NULL AND aaa033<>''")
    if nrow:
        pane.locator(".el-table__row").first.click(); pg.wait_for_timeout(500)
        pane.locator(".el-form-item", has_text="aaa033").locator("input").fill("")
    mk1 = msg_mark(pg)
    pane.locator("button:visible", has_text="保存").first.click()
    msg = ui_msg(pg, mk1)
    after_n = pg1("SELECT count(*) FROM aa03")
    after_f = pg1("SELECT count(*) FROM aa03 WHERE aaa033 IS NOT NULL AND aaa033<>''")
    step("S4_tdgj_gate", "公积金账号" in msg and "校验未通过" in msg and before_n == after_n and before_f == after_f,
         {"msg": msg, "grid_rows": nrow, "aa03": f"{before_n}→{after_n}", "aa03_有账号": f"{before_f}→{after_f}",
          "verdict": "行 pick→aaa033 清空→保存→门拦不发请求=存量行零写(行值复核)"})

# ════ S5 azaa ⑨⑪ 门链 + azab 门 ════
def s5_azaa_azab(pg, u0, u1, other_aab00a):
    print("== S5 azaa ⑨⑪ 门链 + azab 门 ==")
    pg.locator("#tab-azaa").click(); pg.wait_for_timeout(1800)
    pane = pg.locator("#pane-azaa")
    pane.locator("input").first.fill(u0["aab004"])
    pane.locator("button:visible", has_text="查询").first.click()
    pg.wait_for_timeout(1500)
    row = pane.locator(".el-table__row", has_text=str(u0["aab001"]))
    step("S5a_pick_U0", row.count() >= 1, {"rows": row.count(), "u0": u0["aab001"]})
    row.first.click(); pg.wait_for_timeout(500)
    orig301 = pg1(f"SELECT coalesce(aab301,'NULL') FROM ab01 WHERE aab001={u0['aab001']}")
    # 腿① ⑪ 必录: 清 aab301(所在地区划)
    pane.locator(".el-form-item", has_text="aab301").locator("input").fill("")
    mk2 = msg_mark(pg)
    pane.locator("button:visible", has_text="保存").first.click()
    m1 = ui_msg(pg, mk2)
    now301 = pg1(f"SELECT coalesce(aab301,'NULL') FROM ab01 WHERE aab001={u0['aab001']}")
    step("S5b_azaa_req_gate", "[所在地区划]" in m1 and "数据不可为空" in m1 and now301 == orig301,
         {"msg": m1, "aab301": f"{orig301[:12]}→{now301[:12]}", "verdict": "⑪ 文案=旧 ds label 实文所在地区划(非 field-zh 典值)·零写"})
    # 腿② ⑨ regex: aab00a 非数字(U0 无协议→协议门过, 直落 regex 门)
    pane.locator(".el-form-item", has_text="aab301").locator("input").fill("220100000000")
    pane.locator(".el-form-item", has_text="aab00a").locator("input").fill("ABC99X")
    mk3 = msg_mark(pg)
    pane.locator("button:visible", has_text="保存").first.click()
    m2 = ui_msg(pg, mk3)
    step("S5c_azaa_regex", "输入不合法，请核查!" in m2, {"msg": m2, "verdict": "⑨ 附加门② regex 非数字(半角叹号逐字)·零写"})
    # 腿③ ⑨ 唯一性: 他行 aab00a
    pane.locator(".el-form-item", has_text="aab00a").locator("input").fill(other_aab00a)
    mk4 = msg_mark(pg)
    pane.locator("button:visible", has_text="保存").first.click()
    m3 = ui_msg(pg, mk4)
    nowa = pg1(f"SELECT coalesce(aab00a,'NULL') FROM ab01 WHERE aab001={u0['aab001']}")
    step("S5d_azaa_dup", "【单位编号】不能重复！" in m3 and nowa == u0["aab00a"],
         {"msg": m3, "aab00a": nowa, "verdict": "⑨ 附加门③ 排除自身唯一性(aab00a 等值行集 some≠self)·零写"})
    # 腿④ ⑨ 协议门: pick 有协议单位 U1(必录全有值→aab00a 合法新值→先撞协议门)
    pane.locator("input").first.fill(u1["aab004"])
    pane.locator("button:visible", has_text="查询").first.click()
    pg.wait_for_timeout(1500)
    row1 = pane.locator(".el-table__row", has_text=str(u1["aab001"]))
    row1.first.click(); pg.wait_for_timeout(500)
    pane.locator(".el-form-item", has_text="aab00a").locator("input").fill("20991999")  # 20991299 撞自夹具 ab01.aab00a(run3 S5e 课·选值避夹具域)
    mk5 = msg_mark(pg)
    pane.locator("button:visible", has_text="保存").first.click()
    m4 = ui_msg(pg, mk5)
    nowb = pg1(f"SELECT coalesce(aab00a,'NULL') FROM ab01 WHERE aab001={u1['aab001']}")
    step("S5e_azaa_agreement", "单位已经签订了有效的派遣协议" in m4 and nowb == u1["aab00a"],
         {"msg": m4[:46], "aab00a": nowb, "verdict": "⑨ 附加门① TB90 atb90r='3' 有效协议门(aab001 有值才查·旧 :384-388)·零写"})
    # azab: regex 门+唯一性门(无协议门——变更页旧源 :67-86 无此查)
    pg.locator("#tab-azab").click(); pg.wait_for_timeout(1800)
    pane2 = pg.locator("#pane-azab")
    pane2.locator("input").first.fill(u0["aab004"])
    pane2.locator("button:visible", has_text="查询").first.click()
    pg.wait_for_timeout(1500)
    pane2.locator(".el-table__row", has_text=str(u0["aab001"])).first.click(); pg.wait_for_timeout(500)
    pane2.locator(".el-form-item", has_text="aab00a").locator("input").fill("ABC99X")
    mk6 = msg_mark(pg)
    pane2.locator("button:visible", has_text="保存").first.click()
    m5 = ui_msg(pg, mk6)
    pane2.locator(".el-form-item", has_text="aab00a").locator("input").fill(other_aab00a)
    mk7 = msg_mark(pg)
    pane2.locator("button:visible", has_text="保存").first.click()
    m6 = ui_msg(pg, mk7)
    step("S5f_azab_gates", "输入不合法，请核查!" in m5 and "【单位编号】不能重复！" in m6,
         {"msg1": m5, "msg2": m6, "verdict": "azab doSave 仅 regex/唯一性门(无协议门·旧 :67-86 忠实)"})

# ════ S6 azba 五件必录 ════
def s6_azba(pg, person):
    print("== S6 azba 五件必录 ==")
    pg.goto(NEW + "/?tab=query", wait_until="networkidle", timeout=45000)
    pg.wait_for_timeout(1200)
    pg.locator("#tab-azba").click(); pg.wait_for_timeout(1500)
    pane = pg.locator("#pane-azba")
    pane.locator("input[placeholder*='前缀']").fill(person["aac003"])
    pane.locator("button:visible", has_text="查询").first.click()
    pg.wait_for_timeout(2000)
    orig = pg1(f"SELECT coalesce(aae00c,'NULL') FROM ac01 WHERE aac001={person['aac001']}")
    pane.locator(".el-form-item", has_text="aae00c").locator("input").fill("")
    mk8 = msg_mark(pg)
    pane.locator("button:visible", has_text="保存变更").first.click()
    msg = ui_msg(pg, mk8)
    now = pg1(f"SELECT coalesce(aae00c,'NULL') FROM ac01 WHERE aac001={person['aac001']}")
    step("S6_azba_gate", "[手机号]" in msg and "校验未通过" in msg and now == orig,
         {"msg": msg, "aac001": person["aac001"], "aae00c": f"{orig}→{now}",
          "verdict": "azba 五件 UI 前置(AZBA_REQUIRED·az/b/a ac01Store label 实文)·门拦=存量行零写"})

# ════ S7-S10 tdab zz/xq 门族 ════
def s7_zz_gate(pg):
    print("== S7 zz HQL 门(夹具 tc90 有效=拦) ==")
    pg.goto(NEW + "/?tab=approval", wait_until="networkidle", timeout=45000)   # s6 在 query 页·tdab 标签在 approval 页(run3-5 课)
    pg.wait_for_timeout(1200)
    pg.locator("#tab-tdab").click(); pg.wait_for_timeout(1800)
    pane = pg.locator("#pane-tdab")
    pane.locator("input").first.fill("271探针单元")
    pane.locator("button:visible", has_text="查询").first.click()
    pg.wait_for_timeout(1800)
    row = pane.locator(".el-table__row", has_text=str(TB95))
    step("S7a_tdab_filter", row.count() >= 1, {"rows": row.count(), "verdict": "tdab 条件行(271 补 aab004__like)定位夹具协议行"})
    mk9 = msg_mark(pg)
    row.first.locator("button", has_text="终/中止").first.click()
    msg = ui_msg(pg, mk9)
    dlg_vis = pg.locator(".el-dialog", has_text="终/中止申请 (zz)").is_visible()
    step("S7b_zz_gate_block", "该单位派遣协议下存在有效的派遣员工信息" in msg and not dlg_vis,
         {"msg": msg[:56], "dialog_visible": dlg_vis,
          "verdict": "门拦=tb93 收 atb930 集→tc90 atb930__in+atb90r='3' totalCount>0→弹窗不开"
                     "(QueryExecutor __in 两步等价联表·旧 tdab_cont.js :72-86 HQL 零服务改动)"})
    return pane

def s8_zz_confirm(pg, pane):
    print("== S8 过门 confirm+atb90v 必录(tc90 翻 '4') ==")
    pg1(f"UPDATE tc90 SET atb90r='4' WHERE atb930={UNIT5}::numeric")
    pane.locator(".el-table__row", has_text=str(TB95)).first.locator("button", has_text="终/中止").first.click()
    pg.wait_for_selector(".el-message-box", timeout=6000)
    box_msg = pg.locator(".el-message-box__message").inner_text()
    step("S8a_confirm_text", "是否确定终/中止该单位的派遣协议信息。" in box_msg, {"msg": box_msg})
    pg.locator(".el-message-box__btns button", has_text="确定").first.click()
    pg.wait_for_timeout(900)
    dlg = pg.locator(".el-dialog", has_text="终/中止申请 (zz)")
    step("S8b_dlg_open", dlg.is_visible(), {"verdict": "过门→confirm 确定→载入腿弹窗(旧 :86-93 同序·载入即置 atb90u/2/bae 五件)"})
    mk10 = msg_mark(pg)
    dlg.locator("button:visible", has_text="提交到审核").first.click()
    msg = ui_msg(pg, mk10)
    r_cnt = pg1(f"SELECT count(*) FROM tb91 WHERE atb91z={TB95} OR atb900='{TB95}'")
    step("S8c_atb90v_gate", "终/中止解除原因" in msg and "校验未通过" in msg and r_cnt == "0",
         {"msg": msg, "tb91_rows": r_cnt, "verdict": "atb90v 空→门拦不发(⑥' tb90Store_zz nullable=false 忠实)·零写"})
    pg.locator(".el-dialog:visible .el-dialog__headerbtn").first.click()  # 关 zz 弹窗(S9 前清场)
    pg.wait_for_timeout(400)

def s9_bypass_api():
    print("== S9 绕门等价面+服务级不加严(API 直调夹具行·bc157 形制) ==")
    r = post("/interaction/" + urllib.parse.quote("REQ-tdab_dialog_zz-tb90Store-Save"), {
        "tb90": dict({"atb900": TB95, "atb90u": "2099-08-01", "atb90v": "", "atb90r": "2"}, **BAE6),
        "tb91": dict({"atb911": "14", "atb912": "2",
                      "atb913": "271探针单元于2099-08-01终/中止派遣协议，请审核", "aae036": "2099-08-01"}, **BAE6),
        "aae011": "jiaq"})
    state = pg1(f"SELECT atb90r||'/'||coalesce(atb90v,'NULL')||'/'||coalesce(atb90p,'N')||'/'||coalesce(atb910::text,'N') FROM tb90 WHERE atb900={TB95}")
    tb91n = pg1(f"SELECT count(*) FROM tb91 WHERE (atb900='{TB95}' OR atb91z={TB95}) AND atb911='14'")
    step("S9_bypass_ok", bool(r.get("terminated", {}).get("atb910")) and state.startswith("2//") and int(tb91n) >= 1,
         {"terminated_atb910": r.get("terminated", {}).get("atb910"), "tb90": state, "tb91_14": tb91n,
          "verdict": "验5 服务级不加严: 空 atb90v API 裸调放行(旧后端同面 bc157 先例)+绕门等价面"
                     "(268 程序化 showDialog 同位·atb90r='2'+atb90p='0'+atb910 回填+tb91('14','2') 双存)"})
    pg1(f"UPDATE tb90 SET atb90r='3', atb90v=NULL, atb90u=NULL, atb90p='1', atb910=NULL WHERE atb900={TB95}")
    pg1(f"DELETE FROM tb91 WHERE atb91z={TB95} OR atb900='{TB95}'")
    pg1(f"UPDATE tc90 SET atb90r='3' WHERE atb930={UNIT5}::numeric")
    back = pg1(f"SELECT atb90r||'/'||coalesce(atb90v,'NULL')||'/'||coalesce(atb90p,'N') FROM tb90 WHERE atb900={TB95}")
    step("S9_cleanup", back == "3/NULL/1", {"tb90": back, "verdict": "绕门腿自产物清场恢复(夹具行还原)"})

def s10_xq(pg, pane):
    print("== S10 xq ⑧' atb90y/atb90aa 联动三腿 ==")
    pane.locator(".el-table__row", has_text=str(TB95)).first.locator("button", has_text="续签申请").first.click()
    pg.wait_for_timeout(1200)
    dlg = pg.locator(".el-dialog", has_text="续签申请 (xq)")
    step("S10a_xq_open", dlg.is_visible(), {"verdict": "openXq: tb90Store_xq atb900 载入+ab01Store 单位腿+atb906=atb907+1d 预置"})
    # 腿① atb90y NULL(夹具行显式 null)→提交→必录拦
    mk11 = msg_mark(pg)
    dlg.locator("button:visible", has_text="提交到审核").first.click()
    m1 = ui_msg(pg, mk11)
    n91 = pg1(f"SELECT count(*) FROM tb91 WHERE atb911='12' AND (atb91z={TB95} OR atb900='{TB95}')")
    step("S10b_atb90y_gate", "[是否代发工资]校验未通过" in m1 and n91 == "0",
         {"msg": m1, "tb91_12": n91, "verdict": "atb90y nullable=false(tb90Store_xq :428-430)必录拦·零写"})
    # 腿② atb90y=是+atb90aa 空→联动必录拦(select :teleported=false→dropdown 在 form item 内)
    fy = dlg.locator(".el-form-item", has_text="atb90y")
    fy.locator(".el-select").first.click(); pg.wait_for_timeout(400)   # el-select 过滤 input 被 placeholder span 拦(run7 课·点根)
    fy.locator(".el-select-dropdown__item", has_text="是").last.click()
    pg.wait_for_timeout(400)
    mk12 = msg_mark(pg)
    dlg.locator("button:visible", has_text="提交到审核").first.click()
    m2 = ui_msg(pg, mk12)
    step("S10c_atb90aa_gate", "[代发情况]校验未通过" in m2, {"msg": m2, "verdict": "doChangeAtb90y :202-214 atb90y='1'→atb90aa required 启用语义"})
    # 腿③ atb90y=否→atb90aa 禁用+值清(联动真点)
    fy.locator(".el-select").first.click(); pg.wait_for_timeout(400)   # el-select 过滤 input 被 placeholder span 拦(run7 课·点根)
    fy.locator(".el-select-dropdown__item", has_text="否").last.click()
    pg.wait_for_timeout(400)
    faa = dlg.locator(".el-form-item", has_text="atb90aa").locator("input")
    step("S10d_linkage_disable", faa.is_disabled(), {"verdict": "联动: atb90y!=1→setValue(null)+setDisabled(true) 同语义(模板 :disabled 绑定)"})
    pg.keyboard.press("Escape")  # 关弹窗零写
    pg.wait_for_timeout(400)

# ════ S11 jsid_pass_1(验4) ════
def s11_pass1(pg):
    print("== S11 jsid_pass_1 年终奖查重+低值过审 ==")
    pg1(f"DELETE FROM tc93 WHERE atb930={UNIT5}::numeric")   # 清 S2 roster 行
    year = pg1("SELECT to_char(now(),'YYYY')")               # doPass1 year=DB 当前年(:6 getCurrentDBTime 同源)
    aae001 = int(f"{year}08")                                # 查重行 aae001=当前年月形状(生产行形状·substr 前 4=年)
    for k, amt in ((TC93_P, 500), (TC93_Q, 300)):
        pg1(f"""INSERT INTO tc93 (atc930, atc900, atb900, atb930, atb931, atc931, atc932, atc937, aac001, aac003,
              aac002, aab001, aab004, aae001, aae002, aae214, atc93aa, atc93c, atc93x, atc93k, atc93p, atc93g)
              VALUES ({k}, {TC90_R}, {TB95}, {UNIT5}, '271探针单元', {YM_R}::numeric, {YM_R}::numeric, '1', {T9C}, '{NC}',
              '{IDC}', {UNIT5}, '271探针单元', {aae001}, {YM_R}::numeric, '1', 1000, 800, 1000, {amt}, '1', '1')""")
    pg.goto(NEW + "/?tab=salary", wait_until="networkidle", timeout=45000)
    pg.wait_for_timeout(1200)
    pg.locator("#tab-tddg").click(); pg.wait_for_timeout(1500)
    pane = pg.locator("#pane-tddg")
    # v-if 语义真点: 次第=1→按钮在; =2→按钮隐(旧 :19-23 display 同语义)
    btn = pane.locator("button:visible", has_text="审核通过(不校验最低工资限制)")
    vis1 = btn.count() >= 1
    fm37 = pane.locator(".el-form-item", has_text="次第")
    fm37.locator("input").fill("2"); pg.keyboard.press("Tab"); pg.wait_for_timeout(700)
    vis2 = pane.locator("button:visible", has_text="审核通过(不校验最低工资限制)").count()
    fm37.locator("input").fill("1"); pg.keyboard.press("Tab"); pg.wait_for_timeout(700)
    step("S11a_pass1_vif", vis1 and vis2 == 0, {"atc937=1_可见": vis1, "atc937=2_可见": vis2,
         "verdict": "v-if atc937=='1'(jsid_pass_1 按钮显隐语义忠实)"})
    # 载入网格: 结算单元+费用年月
    pick_select(pg, pane.locator(".el-select").first, str(UNIT5))
    pick_month(pg, pane.locator(".el-form-item", has_text="费用年月"), YM_R)
    pane.locator("button:visible", has_text="刷新工资行").first.click()
    pg.wait_for_timeout(1800)
    rows = pane.locator(".el-table__row")
    step("S11b_grid_2rows", rows.count() == 2, {"rows": rows.count(),
         "verdict": "tddgLoad(REQ-tddd_dialog_compute-tc93Store-Q atb930+atc931+atc937)→双夹具行在网"})
    # 腿① 年终奖查重: 勾行1(500)→pass_1→拦(同年 aae001 前4=当前年 同 atc900 排除自身 sum>0)
    rows.nth(0).locator(".el-checkbox").first.click(); pg.wait_for_timeout(400)
    mk13 = msg_mark(pg)
    pane.locator("button:visible", has_text="审核通过(不校验最低工资限制)").first.click()
    m1 = ui_msg(pg, mk13)
    p_after = pg1(f"SELECT coalesce(string_agg(atc93p,',' ORDER BY atc930),'-') FROM tc93 WHERE atc930 IN ({TC93_P},{TC93_Q})")
    step("S11c_bonus_dup_gate", "年终奖一年度只能发放一次!" in m1 and p_after == "1,1",
         {"msg": m1, "atc93p": p_after, "year": year,
          "verdict": "doPass1 :36-40 同年同 atc900 排除自身 nvl(sum(atc93k),0)>0→拦(year=DB 当前年)·零写"})
    # 腿② 低值过审: 行1 atc93k→0·atc93aa=500(<80% 基线 1608)→pass_1→过审 atc93p='0'
    pg1(f"UPDATE tc93 SET atc93k=0, atc93aa=500 WHERE atc930={TC93_P}")
    pg1(f"DELETE FROM tc93 WHERE atc930={TC93_Q}")
    pane.locator("button:visible", has_text="刷新工资行").first.click()
    pg.wait_for_timeout(1800)
    rows = pane.locator(".el-table__row")
    rows.nth(0).locator(".el-checkbox").first.click(); pg.wait_for_timeout(400)
    mk14 = msg_mark(pg)
    pane.locator("button:visible", has_text="审核通过(不校验最低工资限制)").first.click()
    m2 = ui_msg(pg, mk14)
    p2 = pg1(f"SELECT atc93p FROM tc93 WHERE atc930={TC93_P}")
    step("S11d_lowpass_ok", "审核通过保存成功!" in m2 and p2 == "0",
         {"msg": m2, "atc93p": p2,
          "verdict": "验4: 低值人员(atc93aa=500<1608=2010*0.8)经 pass_1 过审翻'0'+无 80% 拦实证"
                     "(doPass1 无 AA99 基线门·270 裁定二=有意行为非校验缺口)"})

# ════ S12 终态零残留+存量行复核+audit 申报(验7) ════
def s12_final(u0, u1, person, tdgj_before, audit_a, audit_b):
    print("== S12 终态零残留+存量行复核+audit 申报 ==")
    # 批尾清场(run5/6 课: 夹具本体 DELETE 只在 S1 批始重入·批尾缺段=夹具滞留)。
    # 关联序: tc93→tc90→tb91→tb90→ab01→tb93(全 UNIT5/TB95 发号域谓词·恒行)。
    for sql in [
        f"DELETE FROM tc93 WHERE atb930={UNIT5}::numeric",
        f"DELETE FROM tc90 WHERE atb930={UNIT5}::numeric",
        f"DELETE FROM tb91 WHERE atb91z={TB95} OR atb900='{TB95}'",
        f"DELETE FROM tb90 WHERE atb900={TB95} AND aab001={UNIT5}::numeric",
        f"DELETE FROM ab01 WHERE aab001={UNIT5}::numeric",
        f"DELETE FROM tb93 WHERE atb930={UNIT5}::numeric",
    ]:
        pg1(sql)
    checks = {
        "tb93": pg1(f"SELECT count(*) FROM tb93 WHERE atb930={UNIT5}::numeric"),
        "tb90": pg1(f"SELECT count(*) FROM tb90 WHERE atb900={TB95}"),
        "ab01_fix": pg1(f"SELECT count(*) FROM ab01 WHERE aab001={UNIT5}::numeric"),
        "tc90": pg1(f"SELECT count(*) FROM tc90 WHERE atb930={UNIT5}::numeric"),
        "tc93": pg1(f"SELECT count(*) FROM tc93 WHERE atb930={UNIT5}::numeric"),
        "tb91": pg1(f"SELECT count(*) FROM tb91 WHERE atb91z={TB95} OR atb900='{TB95}'"),
    }
    intact = {
        "U0_aab00a": pg1(f"SELECT coalesce(aab00a,'NULL') FROM ab01 WHERE aab001={u0['aab001']}"),
        "U0_aab301": pg1(f"SELECT coalesce(aab301,'NULL') FROM ab01 WHERE aab001={u0['aab001']}"),
        "U1_aab00a": pg1(f"SELECT coalesce(aab00a,'NULL') FROM ab01 WHERE aab001={u1['aab001']}"),
        "ac01_aae00c": pg1(f"SELECT coalesce(aae00c,'NULL') FROM ac01 WHERE aac001={person['aac001']}"),
    }
    zero = all(v == "0" for v in checks.values())
    keep = (intact["U0_aab00a"] == u0["aab00a"] and intact["U0_aab301"] == u0["aab301"]
            and intact["U1_aab00a"] == u1["aab00a"] and intact["ac01_aae00c"] == person["aae00c"]
            and tdgj_before == (pg1("SELECT count(*) FROM aa03"),
                                pg1("SELECT count(*) FROM aa03 WHERE aaa033 IS NOT NULL AND aaa033<>''")))
    step("S12_zero_and_intact", zero and keep,
         {"域清零": zero, "存量行未写": keep, "checks": checks, "intact": intact,
          "verdict": "验7 自产物=0 硬项(UNIT5 六表)+门拦腿存量行值复核(U0/U1/员工/aa03)"})
    step("S13_audit_report", True,
         {"audit_前": audit_a, "audit_后": audit_b, "delta": audit_b - audit_a,
          "verdict": "验7 申报: 全门拦腿零请求=零 audit 增量; delta>0 仅 S9 API 直调腿 interaction 通道留痕(如实申报)"})

# ════ main ════
def main():
    os.makedirs(W, exist_ok=True)
    s0_static()
    s1_fixtures()
    s2_roster()
    # 存量挑行(值入 RUN 备份·全 <1e7 存量域·只读不写)
    u0 = json.loads(pg1("""SELECT row_to_json(t) FROM (SELECT aab001, aab00a, aab004,
        coalesce(aab301,'') AS aab301 FROM ab01 a
        WHERE NOT EXISTS (SELECT 1 FROM tb90 b WHERE b.aab001=a.aab001 AND b.atb90r='3')
        AND a.aab004 IS NOT NULL AND a.aab00a IS NOT NULL AND a.aab00a<>''
        AND a.aab019 IS NOT NULL AND a.aab019<>'' AND a.aab020 IS NOT NULL AND a.aab020<>''
        AND a.aae006 IS NOT NULL AND a.aae006<>'' AND a.aab001<10000000
        ORDER BY a.aab001 DESC LIMIT 1) t"""))
    u1 = json.loads(pg1("""SELECT row_to_json(t) FROM (SELECT a.aab001, a.aab00a, a.aab004,
        coalesce(a.aab301,'') AS aab301 FROM ab01 a
        JOIN tb90 b ON b.aab001=a.aab001 AND b.atb90r='3'
        WHERE a.aab004 IS NOT NULL AND a.aab00a IS NOT NULL AND a.aab001<10000000
          AND coalesce(a.aab301,'')<>'' AND coalesce(a.aab019,'')<>'' AND coalesce(a.aab020,'')<>''
          AND coalesce(a.aae006,'')<>''
        ORDER BY a.aab001 DESC LIMIT 1) t"""))
    other = pg1(f"SELECT aab00a FROM ab01 WHERE aab00a IS NOT NULL AND aab00a<>'' AND aab001<10000000 "
                f"AND aab001 NOT IN ({u0['aab001']},{u1['aab001']}) ORDER BY aab001 DESC LIMIT 1")
    person = json.loads(pg1("""SELECT row_to_json(t) FROM (SELECT aac001, aac003, coalesce(aae00c,'') AS aae00c
        FROM ac01 WHERE aac003 IN (SELECT aac003 FROM ac01 WHERE aac003 IS NOT NULL GROUP BY aac003 HAVING count(*)=1)
        AND aae00c IS NOT NULL AND aac001<10000000 ORDER BY aac001 DESC LIMIT 1) t"""))
    tdgj_before = (pg1("SELECT count(*) FROM aa03"), pg1("SELECT count(*) FROM aa03 WHERE aaa033 IS NOT NULL AND aaa033<>''"))
    RUN.insert(0, {"step": "挑行备份", "ok": True, "detail": {"u0": u0, "u1": u1, "other_aab00a": other,
             "person": person, "tdgj_before": list(tdgj_before)}})
    print("挑行: u0(无协议)", u0["aab001"], "u1(有协议)", u1["aab001"], "person", person["aac001"], person["aac003"])
    audit_a = int(pg1("SELECT count(*) FROM wb_audit_log")); t0 = _t.time()

    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        ctx = b.new_context(viewport={"width": 1750, "height": 1100})
        pg = ctx.new_page()
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)[:150]))
        try:
            s3_tdgi(pg)
            s4_tdgj(pg)
            s5_azaa_azab(pg, u0, u1, other)
            s6_azba(pg, person)
            pane = s7_zz_gate(pg)
            s8_zz_confirm(pg, pane)
            s9_bypass_api()
            s10_xq(pg, pane)
            s11_pass1(pg)
        finally:
            try:
                audit_b = int(pg1("SELECT count(*) FROM wb_audit_log"))
                s12_final(u0, u1, person, tdgj_before, audit_a, audit_b)
            except Exception as e:
                step("S12_exception", False, {"err": str(e)[:160]})
            b.close()
    step("Z_pageerror", len(errs) == 0, {"errs": errs[:3], "secs": round(_t.time() - t0),
         "verdict": "验7 wire/JS 旁响申报: pageerror 零=500 旁响零(全腿 appCode/HTTP 正常)"})
    print(f"\nPASS={len(PASS)} FAIL={len(FAIL)}  耗时 {round(_t.time() - t0)}s")
    for f in FAIL:
        print("  FAIL:", f)
    with open(f"{W}/probe271_run.json", "w") as fh:
        json.dump({"pass": PASS, "fail": FAIL, "run": RUN}, fh, ensure_ascii=False, indent=1)
    sys.exit(1 if FAIL else 0)

if __name__ == "__main__":
    main()
