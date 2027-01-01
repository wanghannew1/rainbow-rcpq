#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui503_diag.py — 单503 azab 默认落点码表零项(onMountedAll 点火缺口)红绿双模式探针。

病灶(修前·红): onMountedAll 尾裸 loadAzab()(修前 :823)不触发 unitLoadCodes→unitCd 六类空
  →azab 六 code 下拉零项; 切签再切回即愈(@tab-change onTab→unitLoadCodes)。
  ⭐机理精化(红腿 mini_codes_seq.log 实拍): codes REQ 层 loadUnitfileCodes(:407 单468 翻译
  注册表·onMountedAll :816 恒调·绕 codeCache 直调 wb)T1 窗已发同 category 九类(0.89s 批)但
  填的是 UCMAPS/UCOPTS 翻译管道≠unitCd——REQ 已发≠下拉有项; 且 /?tab=unitfile SPA 壳并发
  初始化全部页面组件(salary/fees/query 等 0.48s 批 ATC937 族·unitfile.js 零命中)→network
  按 category 计数跨页不可归属→本探针断言以 UI 展开主锚+azab 独有 query REQ
  (REQ-azab_cont-ab01Store-query 零跨页噪声)保留 network 断言。
修后(绿): 尾改 else onTab("azab")(:823)——默认落点点火 unitLoadCodes(自带 !unitCd 幂等守卫
  :137-140)+loadAzab(rows 守卫 :810·首挂载 rows 空=载行为与修前等价); 深链命中支已有
  onTab=else 分离勿双载(修前深链 sub=azab: onTab 载+尾裸 loadAzab 再查=双 REQ·本刀顺带
  消除=有意差异申报)。

硬门(单文): 直开 ?tab=unitfile(无 sub) azab 三下拉项数=30/6/34(截图+选项计数)。
  三下拉映射考据: 30=所在地区划(GET /wb/region-options?kw= LIMIT 30·loadRegionOnce @focus
  触发=修前也活·对照腿非刀域)·6=单位性质 AAB019·34=经济类型 AAB020(码表点火硬锚)。
  六码表全谱展开断言(psql aa10 实拍 2026-12-24+红腿罐应答互证):
  AAB019 单位性质 6/AAB020 经济类型 34/AAB021 隶属关系 8/AAB022 行业代码 16/
  AAB048 经营方式 14/AAB054 产业类别 4(WorkbenchController :444/:484 在册注释同谱)。
深链回归(单文): ?tab=unitfile&sub=azaa 直落 pane-azaa 不空白(ui388 E2y 同形简化)。
深链 sub=azab 双查: 修前 onTab 载+尾裸 loadAzab=行查询 REQ 2 发(修前该腿六下拉本健康=
  unitLoadCodes 已点火·强对照: 同罐同码表同 UI 通路唯默认落点点火差); 绿=1(消除申报)。

零写面: 全程 GET(codes/region-options/ab01Store-query)零数据写→无库证无夹具。
Z 腿: pageerror/console error/HTTP>=400 全零(红绿均——本刀病灶=零项非异常)。

用法(池形制·单502/504/507 同形): ui503_diag.py [BASE] [RUN] [PGMODE local|ssh70] [--red]
  PGMODE 形位保留本单纯前端零库访问不消费。
跑法: python3 -u scripts/ddcp503/ui503_diag.py http://localhost:8080 run1 local [--red]
      python3 -u scripts/ddcp503/ui503_diag.py http://172.16.0.70:18080 run70g1 ssh70
"""
import sys
from datetime import datetime

BASE = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "local"
RED = "--red" in sys.argv
MODE = "red" if RED else "green"

# 六 code 下拉: label→(category, aa10 实拍行数谱)·AZAB_FORM :120-122 code 六行 label 亲读
EXP = [("单位性质", "AAB019", 6), ("经济类型", "AAB020", 34), ("隶属关系", "AAB021", 8),
       ("行业代码", "AAB022", 16), ("经营方式", "AAB048", 14), ("产业类别", "AAB054", 4)]
QUERY_REQ = "REQ-azab_cont-ab01Store-query"

RUN_TS = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
print(f"# BASE={BASE} run={RUN} pg={PGMODE} mode={MODE} script=ui503_diag.py RUN_TS={RUN_TS}")

NP, NF = 0, 0
def ok(step, name, cond, extra=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP + 1, NF) if cond else (NP, NF + 1)
    print(f"{step} {tag} {name}" + (f" | {extra}" if extra else ""))

SHOTS = f"work/ddcp503/{RUN}"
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
        # azab 独有 query REQ(零跨页噪声)+codes 谱录(参考不断言·跨页不可归属)
        query_reqs, codes_seen = [], []
        pgx.on("request", lambda r: query_reqs.append(r.url[-80:]) if QUERY_REQ in r.url else None)
        def on_codes(r):
            if "/wb/codes?category=" in r.url:
                try: codes_seen.append(r.url.split("category=")[1].split("&")[0])
                except Exception: pass
        pgx.on("response", on_codes)

        def expand_count(label):
            """展开 azab 回显 form 指定 label 下拉→数可见 dropdown item→Escape 收起。
            EP dropdown teleport 到 body; visible popper 恰展开的一个。"""
            fi = pgx.locator("[id='pane-azab'] .el-form-item:has(.el-form-item__label:text-is('" + label + "'))").first
            fi.locator(".el-select").first.click()
            pgx.wait_for_timeout(500)
            items = pgx.locator(".el-select-dropdown:visible .el-select-dropdown__item")
            n = 0
            for i in range(items.count()):
                if items.nth(i).is_visible(): n += 1
            pgx.keyboard.press("Escape")
            pgx.wait_for_timeout(300)
            return n

        def six_dropdowns(expect_zero):
            """六 code 下拉全展开计数: expect_zero=True 断全 0(红·病灶在证), False 断全谱(绿)。"""
            for label, cat, exp in EXP:
                n = expand_count(label)
                want = 0 if expect_zero else exp
                tag = "全零(病灶在证·unitCd 空)" if expect_zero else f"{exp}(AAB 谱·unitCd 回填)"
                ok(f"DD.{cat}", f"{label}下拉={tag}", n == want, f"n={n}")

        # ── T1 默认落点(无 sub) ──
        pgx.goto(f"{BASE}/?tab=unitfile", wait_until="domcontentloaded")
        pgx.wait_for_timeout(3800)
        pz = pgx.locator("[id='pane-azab']")
        ok("T1.1", "默认落点 pane-azab 可见且非空白",
           pz.is_visible() and len(pz.inner_text().strip()) > 20, f"txt={len(pz.inner_text().strip())}")
        ok("T1.2", "T1 azab 行查询 REQ=1(rows 守卫单发·azab 独有 URL)",
           len(query_reqs) == 1, f"n={len(query_reqs)}")
        six_dropdowns(expect_zero=RED)
        n_reg = expand_count("所在地区划")
        ok("T1.3", "区划下拉=30(LIMIT 30·@focus 恒活对照腿·红绿同·非刀域)", n_reg == 30, f"n={n_reg}")
        pgx.screenshot(path=f"{SHOTS}_t1_default.png")
        print(f"  [谱] codes REQ 目击(跨页混流·参考): {','.join(codes_seen) or '(无)'}")

        # ── T4 切签再切回(红=切签即愈病灶坐实; 绿=幂等项数稳定+rows 守卫零增量) ──
        q_t4 = len(query_reqs)
        pgx.locator(".el-tabs__item", has_text="单位查询").first.click()
        pgx.wait_for_timeout(900)
        pgx.locator(".el-tabs__item", has_text="单位变更").first.click()
        pgx.wait_for_timeout(1600)
        if RED:
            six_dropdowns(expect_zero=False)   # 切签即愈: 六下拉全谱出现=点火缺口唯在默认落点
        else:
            six_dropdowns(expect_zero=False)   # 绿: 切签往返项数仍全谱(cache 幂等稳定)
        ok("T4.2", "切回 azab 行查询零增量(rows 守卫·红绿同)", len(query_reqs) - q_t4 == 0,
           f"delta={len(query_reqs) - q_t4}")
        pgx.screenshot(path=f"{SHOTS}_t4_after_tab_cycle.png")

        # ── T2 深链回归 sub=azaa(独立 page·388 E2y 同形简化·红绿同绿) ──
        errs_b = len(errors)
        pgx.goto(f"{BASE}/?tab=unitfile&sub=azaa", wait_until="domcontentloaded")
        pgx.wait_for_timeout(3800)
        pa = pgx.locator("[id='pane-azaa']")
        ok("T2.1", "深链 sub=azaa 直落 pane-azaa 非空白(回归门)",
           pa.count() > 0 and pa.is_visible() and len(pa.inner_text().strip()) > 20,
           f"txt={len(pa.inner_text().strip()) if pa.count() else 'NO_PANE'}")
        ok("T2.2", "深链 azaa 腿零 pageerror", len(errors) == errs_b, f"errors={errors[errs_b:]}")

        # ── T3 深链 sub=azab(红=query 双查 2 发+六下拉本健康对照; 绿=query=1+全谱) ──
        query_reqs.clear()
        pgx.goto(f"{BASE}/?tab=unitfile&sub=azab", wait_until="domcontentloaded")
        pgx.wait_for_timeout(4200)
        pz3 = pgx.locator("[id='pane-azab']")
        ok("T3.1", "深链 sub=azab 直落 pane-azab 可见", pz3.count() > 0 and pz3.is_visible())
        nrow = pz3.locator(".el-table__row").count()
        ok("T3.2", "深链 sub=azab 网格行>0", nrow > 0, f"rows={nrow}")
        # 修前深链腿六下拉本健康(onTab 已点火 unitLoadCodes)=病灶唯默认落点的强对照
        six_dropdowns(expect_zero=False)
        want_q = 2 if RED else 1
        tag_q = "2(红·修前双查坐实)" if RED else "1(绿·双查消除申报)"
        ok("T3.4", f"深链 sub=azab 行查询 REQ={tag_q}", len(query_reqs) == want_q, f"n={len(query_reqs)}")
        pgx.screenshot(path=f"{SHOTS}_t3_deep_azab.png")

        # ── Z 腿零红字(红绿均——病灶=零项非异常) ──
        ok("Z.1", "全程零 pageerror", len(errors) == 0, f"{errors[:2]}")
        ok("Z.2", "全程零 console error", len(console_errs) == 0, f"{console_errs[:2]}")
        ok("Z.3", "全程零 HTTP>=400", len(bad_resp) == 0, f"{bad_resp[:2]}")
        b.close()
except Exception as e:
    NF += 1
    print(f"FATAL {type(e).__name__}: {e}")
    raise
finally:
    total = NP + NF
    print(f"SUMMARY mode={MODE} ok={NP} fail={NF} total={total} rc={0 if NF == 0 else 1}")
    sys.exit(0 if NF == 0 else 1)
