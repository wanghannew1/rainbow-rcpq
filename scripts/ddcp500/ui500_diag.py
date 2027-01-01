#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui500_diag.py — 单500+501 tdab 续签弹窗双缺陷红绿对照探针(UI 真通路·夹具自足自清)。

刀面(单文两件=tdab 续签弹窗联动·unitagr.js 两刀):
  单500: openXq 预置集 nw 只落 base(:455 修前)——弹窗 8 域 v-model 全绑 form(:780-820
      修前形)=开窗全空(g17b 实拍); tdbContinue Object.assign(base,form) 合并仅进提交
      载荷。旧形 doQuery :340 form_1.getBinding().bind(getRow(...))=预置直入可见表单。
      修后 form 同步拷贝(openZz :514 既有案同形)·payload 零扰动——U3/U4/U5 显示腿。
  单501: atb906 预置 +1 天算术(修前 :448-450 new Date(atb907).getTime()+86400000
      →toISOString()=UTC 往返·atb907 wire=timestamp ISO-T 带+08 偏移(2026-12-24 本地
      在役罐实拍 "2099-12-21T00:00:00.000+08:00"))→本地解析再 UTC 回读恒吞一天
      (2028-12-31→落 2028-12-31·应 2029-01-01=单445 H9 TZ 族二现)。修后 slice(0,10)
      构本地 Date setDate(+1) 零 UTC 往返——U6 载荷腿+U7 库证腿。
红(--red·修前基=在役罐 a24a528a(单498 终罐=本单修前态·红腿赶 rebuild 前恒行③))=
  弹窗开窗全空(atb906/905/90a 三 input 空·atb90y 无「否」)+载荷/库 atb906=2028-12-31
  (吞一天在证); 绿=预置进显示(2029-01-01/当天/123/否)+载荷 atb906=2029-01-01+库证同值。
夹具: ab01 拷根行 21 改号(ui494 模板)+tb90 直插(atb900=1000055001·atb907='2028-12-31
  00:00:00' timestamp 真形·atb90p='1'/atb90r='3'=列表硬过滤·atb90a=123·atb90y='0')·
  自清恰行数残 0(发号域 1e7 自产行)。UI 腿 pane 作用域恒行(单494 全局 label 子串课)。
用法: ui500_diag.py [BASE] [RUN] [PGMODE local|ssh70] [--red]
"""
import json, os, shlex, subprocess, sys, time, urllib.parse, urllib.request
from datetime import datetime

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
__import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
bauth.burllib(BASE)  # 单585 改④: 混合形补 urllib opener 登录(直连受保护 API 腿带会话)
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "local"
RED = "--red" in sys.argv
MODE = "red" if RED else "green"
TS = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
TODAY = datetime.now().strftime("%Y-%m-%d")

print(f"# BASE={BASE} run={RUN} pg={PGMODE} mode={MODE} script=ui500_diag.py TS={TS} today={TODAY}")

NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP + 1, NF) if cond else (NP, NF + 1)
    print(f"{step} {tag} {name}" + (f" [{level}]" if level else "") + (f" | {extra}" if extra else ""))

def pg(q):
    if PGMODE == "ssh70":
        r = subprocess.run(["ssh", "vodserver@172.16.0.70",
            "PGPASSWORD=rcpq_dev psql -X -A -F'|' -t -h localhost -U rcpq -d rainbow_rcpq -c " + shlex.quote(q)],
            capture_output=True, text=True, timeout=60)
    else:
        r = subprocess.run(["psql", "-X", "-A", "-F|", "-t", "-h", "localhost",
                            "-U", "rcpq", "-d", "rainbow_rcpq", "-c", q],
                           capture_output=True, text=True, timeout=60,
                           env={**os.environ, "PGPASSWORD": "rcpq_dev"})
    return (r.stdout or "").strip()

def get_json(path, timeout=60):
    try:
        with urllib.request.urlopen(BASE + path, timeout=timeout) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        try: body = json.loads(e.read().decode("utf-8"))
        except Exception: body = None
        return e.code, body

UNIT = 19050001
NAME = "E500单甲协议夹具单位"
ATB900 = 1000055001
DOM = f"aab001={UNIT}"
UPDATE_REQ = "REQ-tdab_dialog_xq-tb90Store-Update"

# ═══ C0 护栏前置: 夹具域零残留(夹具自足·防上轮残行搅局) ═══
print("\n=== C0 护栏前置 ===")
def cleanup():
    pg(f"DELETE FROM tb93 WHERE {DOM}")
    pg(f"DELETE FROM tb91 WHERE atb91z IN (SELECT atb900 FROM tb90 WHERE {DOM})")
    pg(f"DELETE FROM tb90 WHERE {DOM} OR atb900={ATB900}")
    pg(f"DELETE FROM ab01 WHERE {DOM}")
    return pg(f"SELECT (SELECT count(*) FROM tb93 WHERE {DOM})||'/'||"
              f"(SELECT count(*) FROM tb91 WHERE atb91z IN (SELECT atb900 FROM tb90 WHERE {DOM}))||'/'||"
              f"(SELECT count(*) FROM tb90 WHERE {DOM} OR atb900={ATB900})||'/'||"
              f"(SELECT count(*) FROM ab01 WHERE {DOM})")
r0 = cleanup()
ok("C0", "夹具域清场残 0(tb93/tb91/tb90/ab01·恰行数守门)", r0 == "0/0/0/0", f"resid={r0}")

# ═══ S 段: 夹具自插+列表可见预核 ═══
print("\n=== S 段 夹具自插 ===")
pg(f"INSERT INTO ab01 SELECT (jsonb_populate_record(NULL::ab01, to_jsonb(t)||jsonb_build_object("
   f"'aab001', {UNIT}::numeric, 'aab004', '{NAME}', 'aab00a', '', 'parentid', '21'))).* "
   f"FROM ab01 t WHERE aab001=21 RETURNING aab001")
pg(f"INSERT INTO tb90 (atb900, aab001, aab004, atb90p, atb90r, atb904, atb90t, atb907, atb905, "
   f"atb90a, atb90y, aae036) VALUES ({ATB900}, {UNIT}, '{NAME}', '1', '3', '01', '1', "
   f"'2028-12-31 00:00:00'::timestamp, now(), 123, '0', now())")
fx = pg(f"SELECT atb900, to_char(atb907,'YYYY-MM-DD'), atb90p, atb90r, atb90a::int, atb90y FROM tb90 WHERE atb900={ATB900}")
ok("S0", f"夹具自插在证(tb90 atb900={ATB900}·atb907=2028-12-31 timestamp 真形·p=1/r=3/a=123/y=0)",
   fx == f"{ATB900}|2028-12-31|1|3|123|0", f"row={fx}")

Q = "/interaction/REQ-tdab_cont-tb90Store-Q?" + urllib.parse.urlencode(
    {"store": "v_ab01_tb90Store_1", "page": "1", "pageSize": "10", "atb90p": "1", "atb90r": "3",
     "aab004__like": NAME})
st, r = get_json(Q)
rows = (r or {}).get("rows") or []
ok("S1", f"列表可见预核(硬过滤 atb90p='1'+atb90r='3' 通道·aab004__like 隔离): 夹具行在列",
   st == 200 and any(x.get("atb900") == ATB900 for x in rows),
   f"st={st} n={len(rows)} atb900s={[x.get('atb900') for x in rows]}")

# ═══ U 腿·UI 真通路: 深链 tdab→查夹具→续签弹窗→提交到审核(route 拦截载荷+响应) ═══
print("\n=== U 腿 UI 真通路 ===")
upd_resps, errors, body = [], [], None
try:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pgx = b.new_page(viewport={"width": 1440, "height": 900})
        __import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
        bauth.bpage(pgx, BASE)  # 单585 改④: 登录腿(context 注 cookie·守卫开罐形)
        pgx.set_default_timeout(9000)
        pgx.on("pageerror", lambda e: errors.append(str(e)[:200]))
        def on_resp(rq):
            if UPDATE_REQ in rq.url and rq.status == 200:
                try: upd_resps.append(rq.json())
                except Exception as e: upd_resps.append({"_err": str(e)[:120]})
        pgx.on("response", on_resp)

        pgx.goto(f"{BASE}/?tab=unitagr&sub=tdab", wait_until="domcontentloaded")
        pgx.wait_for_timeout(3800)

        # U1 tdab 页夹具行可见(pane 作用域: 单位名称 label→visible input·全局子串课践行)
        qbox = pgx.locator(".el-form-item", has_text="单位名称").locator("input:visible").first
        qbox.fill(NAME)
        pgx.locator("button", has_text="查询").locator("visible=true").first.click()
        end = time.time() + 8.0
        while time.time() < end and pgx.locator(".el-table__row", has_text=NAME).count() < 1:
            pgx.wait_for_timeout(300)
        ok("U1", f"tdab 列表夹具行可见(aab004__like={NAME[:12]}…)",
           pgx.locator(".el-table__row", has_text=NAME).count() >= 1,
           f"row_n={pgx.locator('.el-table__row', has_text=NAME).count()}")

        # U2 开续签弹窗(行内按钮·横向溢出列 scroll+evaluate 兜底=r1 自伤修形)
        btn90 = pgx.locator(".el-table__row", has_text=NAME).first.locator("button", has_text="续签申请").first
        btn90.scroll_into_view_if_needed()
        pgx.wait_for_timeout(400)
        try:
            btn90.click(timeout=4000)
        except Exception:
            btn90.evaluate("el => el.click()")  # Vue @click 真处理器仍触发(操作列溢出形兜底)
        end = time.time() + 8.0
        while time.time() < end and pgx.locator(".el-dialog", has_text="续签申请 (xq)").count() < 1:
            pgx.wait_for_timeout(300)
        dlg = pgx.locator(".el-dialog", has_text="续签申请 (xq)").first
        dlg.wait_for(state="visible")
        pgx.wait_for_timeout(1200)  # openXq 两腿 iquery 异步 settle
        def din(label):
            return dlg.locator(".el-form-item", has_text=label).locator("input").first
        v906 = din("协议开始日期").input_value()
        v905 = din("协议签订日期").input_value()
        v90a = din("单位服务费月标准").input_value()
        sel_y = dlg.locator(".el-form-item", has_text="是否代发工资").locator(".el-select").first.inner_text()
        if RED:
            ok("U3", "红腿·单500: 弹窗开窗全空(atb906 预置不进显示——nw 只落 base·form 绑定恒空)",
               v906 == "", f"atb906={v906!r}", "🚨预期红")
            ok("U4", "红腿·单500: atb90a(XQ_COPY 拷贝域)同不进显示", v90a == "", f"atb90a={v90a!r}", "🚨预期红")
            ok("U5", "红腿·单500: atb905(当天)/atb90y(否)均不进显示",
               v905 == "" and "否" not in sel_y, f"atb905={v905!r} atb90y_sel={sel_y!r}", "🚨预期红")
        else:
            ok("U3", "硬门①(单500): 弹窗开即见 开始日期=终止+1天 预置(2028-12-31→2029-01-01·零吞天)",
               v906 == "2029-01-01", f"atb906={v906!r}")
            ok("U4", "硬门①(单500): atb90a 预置进显示(XQ_COPY 拷贝域·夹具 123)",
               v90a == "123", f"atb90a={v90a!r}")
            ok("U5", f"硬门①(单500): 签订日期=当天({TODAY}·nowLocal)+atb90y 显示「否」(form 预置 '0')",
               v905.startswith(TODAY) and "否" in sel_y, f"atb905={v905!r} atb90y_sel={sel_y!r}")
            # 硬门截图(单500 单文: 步17 复测预置可见截图·绿腿存档)
            try:
                os.makedirs("work/ddcp500", exist_ok=True)
                dlg.screenshot(path=f"work/ddcp500/ui500_dialog_{MODE}_{RUN}.png")
                print(f"# 截图存档 work/ddcp500/ui500_dialog_{MODE}_{RUN}.png")
            except Exception as e:
                print(f"# 截图跳过: {type(e).__name__} {e}")

        # U6 提交到审核(route 拦截载荷·防显示刀扰动载荷=红绿对照硬门)
        with pgx.expect_request(lambda rq: UPDATE_REQ in rq.url and rq.method == "POST",
                                timeout=12000) as reqi:
            dlg.locator("button", has_text="提交到审核").first.click()
            pgx.wait_for_timeout(800)
        body = json.loads(reqi.value.post_data or "{}")
        end = time.time() + 6.0
        while time.time() < end and not upd_resps:
            pgx.wait_for_timeout(300)
        pgx.wait_for_timeout(500)
        new_pay = body.get("new") or {}
        tmp_pay = body.get("tmp") or {}
        t91 = body.get("tb91") or {}
        pay_atb906 = str(new_pay.get("atb906") or "")
        ok("U6", f"硬门②(单501): 提交载荷 new.atb906 {'=2028-12-31 吞一天在证' if RED else '=2029-01-01 本地日期域+1 零吞天'}",
           pay_atb906 == ("2028-12-31" if RED else "2029-01-01"), f"atb906={pay_atb906!r} keys={sorted(body.keys())} tmp.atb900={tmp_pay.get('atb900')}")
        ok("U6b", "载荷形状 9 预置字段+tb91 审核行(atb911='12'/atb912='2'·两模式同断=形状零扰动证)",
           str(new_pay.get("atb90p")) == "1" and str(new_pay.get("aae100")) == "0"
           and str(new_pay.get("atb90t")) == "2" and str(new_pay.get("atb90r")) == "1"
           and str(t91.get("atb911")) == "12" and str(t91.get("atb912")) == "2",
           f"atb90p={new_pay.get('atb90p')} aae100={new_pay.get('aae100')} atb90t={new_pay.get('atb90t')} atb90r={new_pay.get('atb90r')} tb911={t91.get('atb911')} tb912={t91.get('atb912')}")
        ok("U6c", "单500 payload 零扰动旁证: new=base+form 合并后与预置集同域(夹具 aab001/atb90a 随载荷)",
           int(tmp_pay.get("atb900") or 0) == ATB900 and new_pay.get("aab001") == UNIT
           and int(new_pay.get("atb90a") or 0) == 123,
           f"aab001={new_pay.get('aab001')} atb90a={new_pay.get('atb90a')} tmp.atb900={tmp_pay.get('atb900')}")

        cont = (upd_resps[0] if upd_resps else {}).get("continued") or {}
        new_atb900 = cont.get("newAtb900")
        atb910 = cont.get("atb910")
        ok("U8", "业务态应答 continued{newAtb900,oldAtb900,atb910}(提交真通路)",
           bool(new_atb900) and bool(atb910) and cont.get("oldAtb900") == ATB900,
           f"continued={json.dumps(cont, ensure_ascii=False)[:160]} resp_n={len(upd_resps)}")

        # U7 库证: 落库行 atb906 同载荷值(硬门③)+旧行置 '0'+tb91 审核行+tb93 迁移零行
        db_new = pg(f"SELECT to_char(atb906,'YYYY-MM-DD'), atb90p, aab001 FROM tb90 WHERE atb900={new_atb900}")
        db_old = pg(f"SELECT atb90p FROM tb90 WHERE atb900={ATB900}")
        db_91 = pg(f"SELECT atb910, atb911, atb912, atb91z FROM tb91 WHERE atb910={atb910}")
        n93 = pg(f"SELECT count(*) FROM tb93 WHERE {DOM}")
        ok("U7", f"硬门③(单501): 落库新行 atb906 {'=2028-12-31(吞一天入库在证)' if RED else '=2029-01-01(库证同值·零吞天)'}",
           db_new.startswith("2028-12-31" if RED else "2029-01-01"), f"db_new={db_new}")
        ok("U7b", "续签写面全谱: 旧行 atb90p→'0'+tb91 行(atb91z=新 atb900)+tb93 迁移零行(夹具无 tb93)",
           db_old == "0" and db_91.endswith(str(new_atb900)) and n93 == "0",
           f"old_p={db_old} tb91={db_91} tb93={n93}")

        pgx.wait_for_timeout(400)
        b.close()
except Exception as e:
    ok("U0", "UI 腿异常(非刀缺陷即探针缺陷·如实报)", False, f"{type(e).__name__}: {str(e)[:200]}")

# 载荷对照 dump(回执 diff 用·两模式各一份)
try:
    os.makedirs("work", exist_ok=True)
    with open(f"work/ddcp500_payload_{MODE}_{RUN}.json", "w", encoding="utf-8") as f:
        json.dump({"mode": MODE, "run": RUN, "base": BASE, "ts": TS,
                   "payload": body, "response": upd_resps[0] if upd_resps else None},
                  f, ensure_ascii=False, indent=2)
except Exception as e:
    print(f"# payload dump 跳过: {type(e).__name__} {e}")

# ═══ C 段: 清场+恰行数残 0 ═══
print("\n=== C 段 清场 ===")
r1 = cleanup()
ok("C1", "清场残 0(tb93/tb91/tb90/ab01·含续签自产新行·恰行数守门)", r1 == "0/0/0/0", f"resid={r1}")
ok("C2", "页面零 pageerror(刀面 js 语法/运行健康)", len(errors) == 0, f"errors={errors[:3]}")

print(f"═══ ui500 结果: PASS {NP} / FAIL {NF} · MODE={MODE} ═══")
sys.exit(0 if NF == 0 else 1)
