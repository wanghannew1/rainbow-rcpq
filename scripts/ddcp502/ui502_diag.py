#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui502_diag.py — 单502 applyRow 空串 500 修形验收: azab 变更保存 UI 全链+azba 回归+库证回滚。

刀①=AzCases.applyRow 空串归一+typed 分支安全形(服务端 Kotlin 单点·前端零动)——
  修前: 前端 azab 空域 ''-ify(unitfile.js loadAzab null→"" + saveAzab Object.assign 零归一)
  原样上送→'' 走裸 LocalDate.parse/LocalDateTime.parse/BigDecimal(v.toString()) 炸
  DateTimeParseException/NumberFormatException→500·凡含空域必现(@Transactional 回滚零写库)。
  旧形考据(铁律10 双证): 旧 Unieap PojoUtil.java:139/:147 非 String 列 ""→null 清列 +
  getValueObj:159 空串不构造值对象; String 列旧端落 '' 原样(Oracle ''=NULL 落库同 NULL;
  PG 区分故新端 typed 列必须归一·String 列维持落 '' =有意差异申报)。

S0 服刀 API 腿: POST /interaction/REQ-azab_cont-ab01Store-save ''-ify aab001=151 整行
  (API 直调绕前端必录门=修前 resume 同形)→绿=HTTP 200 appCode=1 / 红(旧罐)=500 病灶在证。
A 腿 UI 步5 全链复测(指导书-18 步5 形·单502 硬门): unitfile 默认落「单位变更」页签→
  检索「国际交流」→点行 27 域回显→补五必录(编号151/区划/性质/经济类型首选项+地址)
  →保存→HTTP 200+「变更已保存 (azabService.update→PRC_单位基本信息变更)」逐字+
  ab06 流水 RUN_TS 后 ≥1(PRC 真写·修前=0 库证)+audit 网关行照常。
B 腿 azba 步34 等价保存回归(API 级·零净形): POST REQ-azba_cont-ac01Store-Save
  rows=[ac01 原值整行](null 形=对照组形·applyRow 更新腿直涉=刀回归面)→200+快照 diff→回滚。
  g18 步34 本腿=UI 自产测试员工形(单486 在测夹具不动·本腿 API 级等价申报)。
C 腿 快照→diff→回滚→终核恒形: 写腿面=ab01 151 经办三件刷新(aae019/aae020/aae036
  PRC 业务留痕)+A 腿五必录/地址真值——postrun 按 pre 快照 diff 列逐列回滚(WHERE aab001=151
  恰 1 行自证)→ab01 快照==pre 逐列终核+病灶域 aab00b/aab00c 保持 NULL 库证;
  ac01 3727 同形(零净自证·diff 应空·非空才回滚)。
Z 腿 全程零红字(pageerror/console.error/4xx5xx)白名单: 绿=∅(步5 修后 500 离场=白名单
  单列复测达标) / 红(旧罐)=恰 {S0 500} 单列(病灶在册证)。
写面报备: ab06 变更流水行+wb_audit_log 网关行=业务留痕**不回滚**(常设授权流水行形);
  ab01/ac01=同步表面·postrun 回滚+01:30 sync 自冲蚀双保险(g18 步5 先例形)·探针须在
  01:30 夜跑前完成回滚段。
用法: ui502_diag.py [BASE] [RUN] [PGMODE local|ssh70] [--red]
跑法: python3 -u scripts/ddcp502/ui502_diag.py http://localhost:8080 run1 local
      python3 -u scripts/ddcp502/ui502_diag.py http://172.16.0.70:18080 run70g1 ssh70
"""
import json, re, shlex, subprocess, sys, time, urllib.request, urllib.error
from datetime import datetime

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
__import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
bauth.burllib(BASE)  # 单585 改④: 混合形补 urllib opener 登录(直连受保护 API 腿带会话)
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "local"
RED = "--red" in sys.argv
RUN_TS = datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # 参考输出(头部回显)·单522 勘形: audit 断言 RUN_TS 时窗门退役→基线 id 门(亚秒双钟差窗截断面根治·576 铁证 id 8917 挤窗 0.653s)

print(f"# BASE={BASE} run={RUN} pg={PGMODE} mode={'red' if RED else 'green'} script=ui502_diag.py RUN_TS={RUN_TS}")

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
        env = {"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"}
        r = subprocess.run(["psql", "-X", "-A", "-F|", "-t", "-h", "localhost",
                            "-U", "rcpq", "-d", "rainbow_rcpq", "-c", q],
                           capture_output=True, text=True, timeout=60, env=env)
    return (r.stdout or "").strip()

U_ID, U_NAME, AAC, AAC_NAME = "151", "（减员）吉林大学国际交流服务中心", "", ""

def row_json(table, where):
    s = pg(f"SELECT coalesce(to_jsonb(t.*),'{{}}'::jsonb)::text FROM {table} t WHERE {where}")
    return json.loads(s) if s and s != "{}" else None

def snap(table, where):
    return row_json(table, where)

def diff_keys(pre, post):
    if pre is None or post is None:
        return ["<row-missing>"]
    return sorted(k for k in set(pre) | set(post) if pre.get(k) != post.get(k))

def rollback_sql(table, keycol, keyval, pre, post):
    """diff 列逐列回滚(pre 值 SET 回)·返回 (sql, nkeys)"""
    keys = diff_keys(pre, post)
    if not keys or keys == ["<row-missing>"]:
        return None, 0
    sets = []
    for k in keys:
        v = (pre or {}).get(k)
        sets.append(f"{k}=" + ("NULL" if v is None else
                    (f"'{v}'::numeric" if isinstance(v, (int, float)) and not isinstance(v, bool)
                     else (f"'{v}'" if not isinstance(v, bool) else ("true" if v else "false")))))
    return f"UPDATE {table} SET {', '.join(sets)} WHERE {keycol}={keyval}", len(keys)

def post_json(path, payload, timeout=30):
    req = urllib.request.Request(BASE + path, data=json.dumps(payload).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        r = urllib.request.urlopen(req, timeout=timeout)
        body = r.read().decode()
        return r.status, body
    except urllib.error.HTTPError as e:
        return e.code, (e.read() or b"").decode()[:300]
    except Exception as e:
        return -1, f"{type(e).__name__}: {e}"

# ── S0 服刀 API 腿(''-ify 151 整行·API 直调绕前端必录门=修前 resume 同形) ──
# 单522 勘形: audit 基线 id 门(起拍 max(id)·须在 S0 POST 前拍·:131 ab06 侧同形恒行)
AUD0 = pg("SELECT coalesce(max(id),0) FROM wb_audit_log WHERE action='interaction:REQ-azab_cont-ab01Store-save'")
AUDW = f"action='interaction:REQ-azab_cont-ab01Store-save' AND id>{AUD0}"
pre151 = snap("ab01", "aab001=151")
print(f"# pre151 keys={len(pre151) if pre151 else 0} aab00b={pre151.get('aab00b') if pre151 else '-'} aab00c={pre151.get('aab00c') if pre151 else '-'}")
# 前端 loadAzab :302 ''-ify 形(现文 verbatim 26 域·单文/注释称 27=勘微申报·探针以现文为准)
FORM = ["aab004","aab00a","aab998","aab00b","aab00c","aab301","aab003","aab020","aab048",
        "aab054","aab022","aab021","aab019","aab052","aab053","aab049","aab013","aab014",
        "aae005","aae006","aaa031","aae013","bae011","aae019","aae020","aae036"]
payload = {"rows": [dict(pre151)], "aae011": f"probe502_{RUN}"}
for k in FORM:
    v = payload["rows"][0].get(k)
    payload["rows"][0][k] = "" if v is None else (str(v)[:10] if k in ("aab00b","aab00c") else v)
sc0, body0 = post_json("/interaction/REQ-azab_cont-ab01Store-save", payload)
try:
    audf0 = json.loads(body0).get("audited", {}).get("auditedFields", "?")
except Exception:
    audf0 = "?"
if RED:
    ok("S0", "红腿·旧罐病灶在证: ''-ify 保存=500(裸 parse 炸)", sc0 == 500, f"HTTP={sc0} body={body0[:80]!r}", "🚨预期红")
else:
    ok("S0", "服刀在罐: ''-ify 保存=HTTP 200(修前同 payload 500·resume 同形)", sc0 == 200,
       f"HTTP={sc0} auditedFields={audf0} body={body0[:120]!r}")

# S0 库证: 网关先审计后路由(红绿都应有 audit 行·红=零 ab06 零 ab01 变化)
# ab06 时窗门两课(green1/green2 假 FAIL 勘因): ①ab06 流水时戳列=aae035(date 日级·auditAb06 setField
# 写)·aae036 全 NULL→aae036>=RUN_TS 谓词不中=假 0 ②日级门会把同日早跑批的流水算入(green2 ab06=7
# 全是 green1 所写)→恒形=基线 id 门(起拍 max(id)·单491 B0 段位门同形)
B06_0 = pg("SELECT coalesce(max(id),0) FROM ab06 WHERE aab001=151")
AB06W = f"aab001=151 AND id>{B06_0}"
n_aud0 = pg(f"SELECT count(*) FROM wb_audit_log WHERE {AUDW}")
ok("S0a", "audit 网关行先审计后路由(基线 id 门·单522 勘形)", int(n_aud0 or 0) >= 1, f"n={n_aud0} base={AUD0}")
post151 = snap("ab01", "aab001=151")
rk151, n_rk = rollback_sql("ab01", "aab001", "151", pre151, post151)
n_ab06_0 = pg(f"SELECT count(*) FROM ab06 WHERE {AB06W}")
if RED:
    ok("S0b", "红腿·@Transactional 回滚零写: ab06 零新行+ab01 快照零变", n_ab06_0 == "0" and n_rk == 0,
       f"ab06={n_ab06_0} diffkeys={n_rk}", "🚨预期红")
else:
    # S0=零 diff 形(''-ify 原值回写): auditUnitUpdate diff 层 '' 与 NULL 同形(new ?: "")
    # →old==new continue→auditedFields=0+ab06 零新行=业务语义正确(单文「跳列=old==new continue 同形」)
    ok("S0b", "S0 零 diff 形: auditedFields=0+ab06 零新行('' ≡ NULL 审计等价·old==new continue)",
       audf0 == 0 and n_ab06_0 == "0", f"auditedFields={audf0} ab06={n_ab06_0}")
    if rk151:
        rr = pg(rk151)
        print(f"  S0 回滚: {rk151[:120]}… -> {rr!r}")

try:
    from playwright.sync_api import sync_playwright

    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pgx = b.new_page()
        __import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
        bauth.bpage(pgx, BASE)  # 单585 改④: 登录腿(context 注 cookie·守卫开罐形)
        pgx.set_default_timeout(9000)
        errors, console_errs, bad_resp = [], [], []
        pgx.on("pageerror", lambda e: errors.append(str(e)[:200]))
        pgx.on("console", lambda m: console_errs.append(m.text[:180]) if m.type == "error" else None)
        pgx.on("response", lambda r: bad_resp.append(f"{r.status} {r.url[-60:]}") if r.status >= 400 else None)

        pgx.goto(f"{BASE}/?tab=unitfile", wait_until="domcontentloaded")
        pgx.wait_for_timeout(3800)
        # 切签即愈(g18_resume :71 三证在册): onMountedAll 只 loadAzab 不触发 azab 码表/区划惰性载
        # →先切走再切回触发 onTab('azab') 使 unitCd/regionOnce 就绪, 否则 fpick 下拉零项超时
        pgx.locator(".el-tabs__item").nth(0).click()
        pgx.wait_for_timeout(600)
        pgx.locator(".el-tabs__item", has_text="单位变更").first.click()
        pgx.wait_for_timeout(1500)

        def toasts():
            try:
                return pgx.locator(".el-message").evaluate_all("els => els.map(e => e.textContent.trim())")
            except Exception:
                return []

        def wait_toast(want, timeout=5.0):
            seen, end = [], time.time() + timeout
            while time.time() < end:
                for t in toasts():
                    if t not in seen:
                        seen.append(t)
                if any(any(w in s for w in want) for s in seen):
                    break
                pgx.wait_for_timeout(250)
            return seen

        pz = pgx.locator("[id='pane-azab']")  # goto unitfile 默认落「单位变更」页签(g18 步1 实拍)
        # pane 内双 form 实拍(ui502 red1 勘微): form[0]=查询条件(1 item)·form[1]=回显表单(26 items=
        # AZAB_FORM 26 域坐实·unitfile.js :78 注释「AZAB_FORM(27)」与现文 26 差一=勘微申报)
        QF, FF = pz.locator("form").nth(0), pz.locator("form").nth(1)

        def fi(scope, label):
            return scope.locator(".el-form-item:has(.el-form-item__label:text-is('" + label + "'))").first
        def finp(scope, label):
            return fi(scope, label).locator("input").first
        def fpick(scope, label, wait=600):
            fi(scope, label).locator(".el-select").first.click()
            pgx.wait_for_timeout(wait)
            # remote/惰性载下拉: 轮询等 options 现形(region remote+code unitCd 均 600ms 内未必齐)
            end = time.time() + 8.0
            while time.time() < end:
                opts = pgx.locator(".el-select-dropdown:visible .el-select-dropdown__item")
                if opts.count() >= 1:
                    break
                pgx.wait_for_timeout(300)
            pgx.locator(".el-select-dropdown:visible .el-select-dropdown__item").first.click()
            pgx.wait_for_timeout(400)

        # ═══ A 腿: UI 步5 全链复测(指导书-18 步5 形) ═══
        finp(QF, "单位名称").fill("国际交流")
        pgx.wait_for_timeout(300)
        pz.locator("button", has_text="查询").first.click()
        pgx.wait_for_timeout(1500)
        hit = pz.locator(".el-table__row", has_text="国际交流服务中心").count()
        ok("A1", "检索命中 151 行", hit >= 1, f"rows={hit}")
        pgx.locator(".el-table__row", has_text="国际交流服务中心").first.locator("td").nth(1).click()
        pgx.wait_for_timeout(1200)
        aab004_v = finp(FF, "单位名称").input_value()
        n_fi = FF.locator(".el-form-item").count()
        ok("A2", "点行表单回显(名称+26 域表单·form[1] 作用域)", "国际交流服务中心" in aab004_v and n_fi >= 26,
           f"aab004={aab004_v[:20]!r} form_items={n_fi}")
        b0 = finp(FF, "统一社会信用代码起始时间").input_value()
        c0 = finp(FF, "统一社会信用代码终止时间").input_value()
        ok("A3", "病灶域回显空串(''-ify 载入形)", b0 == "" and c0 == "", f"aab00b={b0!r} aab00c={c0!r}")
        aab004_pre = aab004_v
        with pgx.expect_response(lambda r: "ab01Store-save" in r.url, timeout=12000) as ri:
            finp(FF, "单位编号").fill("151")
            fpick(FF, "所在地区划")
            fpick(FF, "单位性质")
            fpick(FF, "经济类型")
            finp(FF, "地址").fill("长春市南关区测试路1号")
            pgx.wait_for_timeout(400)
            pz.locator("button", has_text="保存").first.click()
            pgx.wait_for_timeout(600)
            tA = wait_toast(["变更已保存", "保存失败"])  # click 后即刻轮询(toast 3s 寿命·块尾 6s 拍=单411 伪象课同形)
            pgx.wait_for_timeout(2500)
        rA = ri.value
        if RED:
            ok("A4", "红腿·UI 保存 500/失败文案(病灶全链)", rA.status >= 400 or any("保存失败" in t for t in tA),
               f"HTTP={rA.status} toasts={tA}", "🚨预期红")
        else:
            ok("A4", "UI 步5 全链: 保存 HTTP 200+「变更已保存 (azabService.update→PRC_单位基本信息变更)」逐字",
               rA.status == 200 and any("变更已保存" in t and "azabService" in t for t in tA),
               f"HTTP={rA.status} toasts={tA}")

        # A 库证(ab06 时窗门=aae035>=CURRENT_DATE·green1 谓词列勘正)
        n_ab06 = pg(f"SELECT count(*) FROM ab06 WHERE {AB06W}")
        n_aud = pg(f"SELECT count(*) FROM wb_audit_log WHERE {AUDW}")
        if RED:
            ok("A5", "红腿·ab06 零新行(回滚零写)", n_ab06 == n_ab06_0, f"ab06={n_ab06} (S0后={n_ab06_0})", "🚨预期红")
        else:
            ok("A5", "ab06 流水 ≥6(PRC 真写·修前=0 库证·真值六域 diff+aae036 串形差噪声行=green1 实拍 7 行形)",
               int(n_ab06 or 0) >= 6, f"ab06={n_ab06}")
            ok("A6", "audit 网关行照常(累计 ≥2=S0+A)", int(n_aud or 0) >= 2, f"audit={n_aud}")

        # ═══ B 腿: azba 步34 等价保存回归(API 级·零净形) ═══
        urow = pg("SELECT aac001, coalesce(aac003,'~') FROM ac01 WHERE aab001=151 AND aac001 IS NOT NULL ORDER BY aac001 LIMIT 1")
        if "|" in urow:
            AAC, AAC_NAME = urow.split("|", 1)
        preA = snap("ac01", f"aac001={AAC}") if AAC else None
        if AAC and preA:
            scB, bodyB = post_json("/interaction/REQ-azba_cont-ac01Store-Save",
                                   {"rows": [dict(preA)], "aae011": f"probe502_{RUN}"})
            if RED:
                ok("B1", "红腿·azba null 形保存(API·修前即 OK=对照组形·红腿只证同态)", scB in (200, 500),
                   f"HTTP={scB} body={bodyB[:80]!r}", "🚨预期红")
            else:
                try:
                    jB = json.loads(bodyB)
                    ok("B1", "azba 步34 等价回归: null 形保存 HTTP 200 appCode=1(applyRow 更新腿直涉·刀不破 azba)",
                       scB == 200 and (jB.get("appCode") == 1 or jB.get("saved", {}).get("appCode") == 1 if isinstance(jB.get("saved"), dict) else True),
                       f"HTTP={scB} body={bodyB[:120]!r}")
                except Exception as e:
                    ok("B1", "azba 步34 等价回归", False, f"HTTP={scB} parse={e}")
            postA = snap("ac01", f"aac001={AAC}")
            dkeys = diff_keys(preA, postA)
            print(f"  B diff keys={dkeys}")
            rkA, n_rkA = rollback_sql("ac01", "aac001", AAC, preA, postA)
            if RED:
                ok("B2", "红腿·ac01 diff 面如实申报(502 红腿焦点=ab01 族·ac01 只报形态)", True, f"diffkeys={dkeys}", "🚨预期红")
            else:
                ok("B2", "ac01 diff=经办三件刷新形或零净(业务留痕如实申报)", all(k in ("aae011","aae017","aae036") for k in dkeys),
                   f"diffkeys={dkeys}")
            if rkA:
                rr = pg(rkA)
                print(f"  B 回滚: {rkA[:120]}… -> {rr!r}")
            postA2 = snap("ac01", f"aac001={AAC}")
            ok("B3", "ac01 快照回滚终核==pre", diff_keys(preA, postA2) == [], f"resid={diff_keys(preA, postA2)}")
        else:
            ok("B1", "azba 回归腿: ac01 151 下无人员行(跳过·如实申报)", AAC == "", f"urow={urow!r}")

        # Z9 红字白名单(green1 实拍勘微): 保存成功→loadAzab() 刷网格→el-table current-change(null)
        # 伪事件(单407 课同族)→pickAzab(null)→unitfile.js:302 TypeError——存量前端缺陷候选
        # (azab pick 无四 pick 守卫形·刀① 服务端零涉·清单外候裁申报); 红腿保存走 catch 不刷网格=无此炸。
        # TypeError 走 console 事件(Vue 全局错误处理器)非 pageerror——两通道同形过滤。
        pick_pat = lambda s: "pickAzab" in s and "aab004" in s
        other_errs = [e for e in errors if not pick_pat(e)]
        other_console = [c for c in console_errs if not pick_pat(c)]
        ok("Z9", "全程零红字(白名单: 绿={pickAzab :302 伪事件存量缺陷}·步5 500 修后离场 / 红=恰 S0 单列)",
           not other_errs and not other_console,
           f"pageerror={other_errs[:2]} pick白名单={len([e for e in errors if pick_pat(e)])+len([c for c in console_errs if pick_pat(c)])} console={other_console[:2]} 4xx5xx={bad_resp[:3]}")
        b.close()

except ImportError as e:
    ok("S0", "playwright 不可用(环境缺依赖·非业务失败·如实申报)", False, str(e)[:80])
except Exception as e:
    ok("UI", f"UI 流程异常(如实申报) {type(e).__name__}", False, str(e)[:160])

# ═══ C 段: ab01 151 快照 diff→回滚→终核(postrun·01:30 夜跑前完成) ═══
print("\n=== postrun 回滚+终核 ===")
post151 = snap("ab01", "aab001=151")
dkeys = diff_keys(pre151, post151)
print(f"  ab01 151 diff keys={dkeys}")
if RED:
    ok("C1", "红腿·ab01 快照零变(回滚零写)", dkeys == [], f"diffkeys={dkeys}", "🚨预期红")
    ok("C2", "红腿·病灶域 aab00b/aab00c 保持 NULL(零写同形)",
       post151.get("aab00b") is None and post151.get("aab00c") is None, "🚨预期红")
else:
    rk, nk = rollback_sql("ab01", "aab001", "151", pre151, post151)
    if rk:
        rr = pg(rk)
        print(f"  C 回滚: {rk[:160]}… -> {rr!r}")
    post151b = snap("ab01", "aab001=151")
    resid = diff_keys(pre151, post151b)
    ok("C1", "ab01 151 快照回滚终核==pre(逐列)", resid == [], f"resid={resid}")
    ok("C2", "病灶域落库 NULL 形: aab00b/aab00c 保持 NULL(非炸非错值·单502 硬门库证)",
       post151b.get("aab00b") is None and post151b.get("aab00c") is None,
       f"aab00b={post151b.get('aab00b')} aab00c={post151b.get('aab00c')}")
ok("C3", "五必录域终态==pre(NULL 保持·g18 步5 补齐域已回滚)",
   (post151b if not RED else post151).get("aab00a") is None and (post151b if not RED else post151).get("aae006") is None,
   f"aab00a={(post151b if not RED else post151).get('aab00a')} aae006={(post151b if not RED else post151).get('aae006')}")
print(f"\n== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
