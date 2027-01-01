#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui507_diag.py — 单507 pickAzab null 守卫验收: 保存→重载伪事件全链红绿+连保存两连发+库证回滚。

刀①=unitfile.js pickAzab null 守卫(if (!row) return·最小形 sel/form 全保·funds.js 三处恒行同形)——
  修前病灶链: saveAzab 成功→loadAzab() 重载网格→el-table current-change(null) 伪事件(单407 课
  同族)→修前 sel=row(null)+form={} 一行双清+row[f[0]] TypeError(console 通道)→连保存第二发被
  abRequiredCheck「[单位编号]数据不可为空」误拦。绿腿=零 console error+form 保持+连保存两连发
  第二发 HTTP 200(单文验收「sel 保持可选·连保存两连发通路」)。
刀②=AZAB_FORM 注释勘数 27→26(三处同族·AZAA_FORM 派生 26+aae007=27 node 实算正确保留)。
注: 本探针纯前端刀——保存腿本身红绿均健康(修前保存也 200), 病灶在保存成功之后的伪事件窗。

A 腿 UI 全链: 检索国际交流→点行 26 域回显→补五必录+地址→保存 HTTP 200+逐字 toast→
  重载伪事件窗(2.5s)→[红]=pickAzab TypeError console 在证+form 清空(单位名称空)+再保存
  被必录门误拦(零新请求+「数据不可为空」toast) / [绿]=零 console error+form 保持+两连发
  第二发 200。
库证: ab06 流水真写(两模式≥1·保存腿健康形)+audit 网关行; ab01 151 快照 diff→回滚→终核==pre
  (ab06/audit=业务留痕不回滚·常设授权流水行形·01:30 夜跑前完成回滚段)。
Z 腿红字白名单: 红=恰 pickAzab TypeError 单列 / 绿=全零。
用法: ui507_diag.py [BASE] [RUN] [PGMODE local|ssh70] [--red]
跑法: python3 -u scripts/ddcp507/ui507_diag.py http://localhost:8080 run1 local
      python3 -u scripts/ddcp507/ui507_diag.py http://172.16.0.70:18080 run70g1 ssh70
"""
import json, shlex, subprocess, sys, time, urllib.request, urllib.error
from datetime import datetime

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "local"
RED = "--red" in sys.argv
RUN_TS = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
AUD = f"aae036>='{RUN_TS}'"  # 时窗门恒行(单491 课)

print(f"# BASE={BASE} run={RUN} pg={PGMODE} mode={'red' if RED else 'green'} script=ui507_diag.py RUN_TS={RUN_TS}")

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

# ── 起拍: ab01 151 快照+ab06 段位基线(单491 B0 段位门形) ──
pre151 = snap("ab01", "aab001=151")
print(f"# pre151 keys={len(pre151) if pre151 else 0}")
B06_0 = pg("SELECT coalesce(max(id),0) FROM ab06 WHERE aab001=151")
AB06W = f"aab001=151 AND id>{B06_0}"

n_ab06 = n_aud = "?"  # C 段留痕申报兜底(UI 异常早退时不 NameError)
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
        save_reqs, save_resp = [], []
        pgx.on("request", lambda r: save_reqs.append(r.url[-60:]) if "ab01Store-save" in r.url else None)
        pgx.on("response", lambda r: save_resp.append(r.status) if "ab01Store-save" in r.url else None)

        pgx.goto(f"{BASE}/?tab=unitfile", wait_until="domcontentloaded")
        pgx.wait_for_timeout(3800)
        # 切签即愈(ui502 同形): onTab('azab') 触发码表/区划惰性载, 否则 fpick 下拉零项超时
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

        pz = pgx.locator("[id='pane-azab']")
        QF, FF = pz.locator("form").nth(0), pz.locator("form").nth(1)  # form[0]=查询/form[1]=回显 26 域(ui502 实拍)

        def fi(scope, label):
            return scope.locator(".el-form-item:has(.el-form-item__label:text-is('" + label + "'))").first
        def finp(scope, label):
            return fi(scope, label).locator("input").first
        def fpick(scope, label, wait=600):
            fi(scope, label).locator(".el-select").first.click()
            pgx.wait_for_timeout(wait)
            end = time.time() + 8.0
            while time.time() < end:
                opts = pgx.locator(".el-select-dropdown:visible .el-select-dropdown__item")
                if opts.count() >= 1:
                    break
                pgx.wait_for_timeout(300)
            pgx.locator(".el-select-dropdown:visible .el-select-dropdown__item").first.click()
            pgx.wait_for_timeout(400)

        # ═══ A 腿: UI 全链(检索→回显→保存→伪事件窗→态断言→连保存) ═══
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
        ok("A2", "点行表单回显(名称+26 域表单)", "国际交流服务中心" in aab004_v and n_fi >= 26,
           f"aab004={aab004_v[:20]!r} form_items={n_fi}")
        with pgx.expect_response(lambda r: "ab01Store-save" in r.url, timeout=12000) as ri:
            finp(FF, "单位编号").fill("151")
            fpick(FF, "所在地区划")
            fpick(FF, "单位性质")
            fpick(FF, "经济类型")
            finp(FF, "地址").fill("长春市南关区测试路1号")
            pgx.wait_for_timeout(400)
            pz.locator("button", has_text="保存").first.click()
            pgx.wait_for_timeout(600)
            tA = wait_toast(["变更已保存", "保存失败"])  # click 后即刻轮询(单411 伪象课恒形)
            pgx.wait_for_timeout(2500)  # 伪事件窗: loadAzab 重载+current-change(null) 派发
        rA = ri.value
        ok("A3", "首保存 HTTP 200+「变更已保存 (azabService.update→PRC_单位基本信息变更)」逐字(保存腿红绿均健康·病灶在后)",
           rA.status == 200 and any("变更已保存" in t and "azabService" in t for t in tA),
           f"HTTP={rA.status} toasts={tA}")

        pick_pat = lambda s: "pickAzab" in s and "aab004" in s
        pick_errs = [e for e in errors if pick_pat(e)] + [c for c in console_errs if pick_pat(c)]
        if RED:
            ok("A4", "红腿·伪事件窗 TypeError 在证(pickAzab row[f[0]] console 通道)", len(pick_errs) >= 1,
               f"pickErrs={pick_errs[:2]}", "🚨预期红")
        else:
            ok("A4", "绿腿·伪事件窗零 TypeError(守卫早退)", len(pick_errs) == 0,
               f"pickErrs={pick_errs[:2]} pageerror={errors[:2]}")

        aab004_post = finp(FF, "单位名称").input_value()
        if RED:
            ok("A5", "红腿·form 被清空(单位名称 input 空=修前 form={} 一行双清)", aab004_post == "",
               f"aab004={aab004_post!r}", "🚨预期红")
        else:
            ok("A5", "绿腿·form 保持(单位名称仍含值=sel/form 全保)", "国际交流服务中心" in aab004_post,
               f"aab004={aab004_post[:20]!r}")

        # A6 连保存: 红腿=保存键 :disabled="!st.azab.sel" 禁用在证(sel=null 一行双清下游·禁用门
        # 在必录门上游=单文「必录门误拦」实路勘微申报·red1 实拍 click 超时勘因)+零新请求;
        # 绿腿=两连发第二发 200(请求计数硬证+toast 佐证)。
        n1, r1 = len(save_reqs), len(save_resp)
        btn = pz.locator("button", has_text="保存").first
        if RED:
            btn_dis = btn.is_disabled()
            pgx.wait_for_timeout(1200)
            n2 = len(save_reqs)
            ok("A6", "红腿·连保存第二发被拦: 保存键 :disabled=\"!st.azab.sel\" 禁用在证(sel=null)+零新 save 请求",
               btn_dis and n2 == n1, f"btn_disabled={btn_dis} save_reqs={n1}->{n2}", "🚨预期红")
        else:
            btn.click()
            pgx.wait_for_timeout(600)
            tB = wait_toast(["变更已保存", "数据不可为空"])
            pgx.wait_for_timeout(2500)
            n2 = len(save_reqs)
            last = save_resp[-1] if save_resp else None
            ok("A6", "绿腿·连保存两连发通路(第二发新 save 请求+HTTP 200+变更已保存)",
               n2 > n1 and len(save_resp) > r1 and last == 200 and any("变更已保存" in t for t in tB),
               f"save_reqs={n1}->{n2} save_resp={r1}->{len(save_resp)} last={last} toasts={tB}")

        n_ab06 = pg(f"SELECT count(*) FROM ab06 WHERE {AB06W}")
        n_aud = pg(f"SELECT count(*) FROM wb_audit_log WHERE action='interaction:REQ-azab_cont-ab01Store-save' AND {AUD}")
        if RED:
            ok("A7", "红腿·首保存真写: ab06 ≥1+audit ≥1(保存腿健康形·病灶纯前端)", int(n_ab06 or 0) >= 1 and int(n_aud or 0) >= 1,
               f"ab06={n_ab06} audit={n_aud}", "🚨预期红")
        else:
            # 单510 随动勘数(普查任务②实锤): 修前 ≥2 靠第二发同值 aae036 噪声行凑数(串形差
            # 串比不等=噪声); 修后 sameDatetime 归一→第二发同值零新行→ab06=首保存真值行
            # (地址 1 列=1 行)。audit ≥2 不随动(网关行每请求都写=首+第二发两行)。
            ok("A7", "绿腿·首保存真写: ab06 ≥1+audit ≥2(第二发同值零新行=单510 噪声归一后形)",
               int(n_ab06 or 0) >= 1 and int(n_aud or 0) >= 2,
               f"ab06={n_ab06} audit={n_aud}")

        # Z 腿红字白名单: 红=恰 pickAzab TypeError 单列 / 绿=全零
        other_errs = [e for e in errors if not pick_pat(e)]
        other_console = [c for c in console_errs if not pick_pat(c)]
        if RED:
            ok("Z", "红腿·白名单: pageerror/console=恰 pickAzab 单列+零 4xx5xx",
               not other_errs and not other_console and not bad_resp,
               f"pick白名单={len(pick_errs)} pageerror={other_errs[:2]} console={other_console[:2]} 4xx5xx={bad_resp[:3]}", "🚨预期红")
        else:
            ok("Z", "绿腿·全程零红字(pageerror/console/4xx5xx 全零)",
               not errors and not console_errs and not bad_resp,
               f"pageerror={errors[:2]} console={console_errs[:2]} 4xx5xx={bad_resp[:3]}")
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
rk, nk = rollback_sql("ab01", "aab001", "151", pre151, post151)
if rk:
    rr = pg(rk)
    print(f"  C 回滚: {rk[:160]}… -> {rr!r}")
post151b = snap("ab01", "aab001=151")
resid = diff_keys(pre151, post151b)
ok("C1", "ab01 151 快照回滚终核==pre(逐列·两模式同形=保存真写后回滚)", resid == [], f"resid={resid}")
print(f"# 留痕申报: ab06 流水 {n_ab06} 行+audit {n_aud} 行=业务留痕不回滚(常设授权流水行形)")
print(f"\n== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
