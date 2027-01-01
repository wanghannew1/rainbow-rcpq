#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui511_diag.py — 单511 api.js YMD UTC 时窗病 红绿对照探针(单501 普查批裁立案·单文令)。

刀面: api.js WB.api 对象字面量修前 `YMD: new Date().toISOString().slice(0,10)`=模块载入
  一次性求值 UTC 日期——两病: ①CST 00:00-08:00 时窗=昨天(toISOString 恒 UTC·单445 H9 族
  三现) ②SPA 壳一次载入长期驻留=跨夜陈旧。修后=getter 每取值现算本地日期域(nowLocal
  api.js :115 TZ 补偿同门·单501 刀① IIFE 同门)——调用形 api.YMD 不变=六调用方零改动·两病同治。
六调用方(任务②考据申报·引点=单500 普查):
  hz.js :122 dlg.abp001 默认(拨付弹窗·表单默认域=0-8 窗日常显形)
  hire.js :11 atc90c 合同开始默认(表单默认域=同上)
  money.js :9 abp001 默认(表单默认域=同上)
  salary.js :737/:770/:821 取年 slice(0,4)(年界 0-8 窗=去年·年界显形; 非年界 UTC 年=CST
    年=同值零扰动·一致性面=改形后取年恒本地年)
腿设计:
  J 腿(字节主证·恒分态·static verbatim 入罐=BOOT-INF/classes 直属单层): api.js 含 UTC 形
    字面量 vs get YMD getter 形——红=UTC 形在/getter 不在; 绿=反向。
  S 腿(wire 源文本·恒分态): GET /js/api.js 服务端实发文本同 J 分态。
  S2 腿(六调用方零改动证): 六文件 wire 文本 api.YMD 引用行在位(刀只动定义处)。
  B 腿(行为分态·CST 0-8 窗独证): playwright 壳页 evaluate WB.api.YMD vs python 本地日期域
    实值——窗内红=昨天(病灶在证)/绿=今天; 非窗内红绿同=今天(非分态·J/S 腿兜底·W 腿申报窗标志)。
  R 腿(salary 取年一致性·恒过回归证): evaluate slice(0,4)==python 本地年(12-25 非年界红绿
    同值=零回归)。
零写面零夹具(纯读+evaluate·常设授权 UI 读腿)。浏览器族=无 ulimit 护栏(单455 课)。
用法: ui511_diag.py [BASE] [RUN] [PGMODE local|ssh70] [--red]   # PGMODE 本探针不查库=占位形
"""
import json, os, subprocess, sys, time, zipfile, urllib.request
from datetime import datetime, timedelta

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
__import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
bauth.burllib(BASE)  # 单585 改④: 混合形补 urllib opener 登录(直连受保护 API 腿带会话)
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "local"
RED = "--red" in sys.argv
MODE = "red" if RED else "green"
TS = datetime.now()
NOW_CST_H = TS.hour
IN_WINDOW = NOW_CST_H < 8
LOCAL_DATE = TS.strftime("%Y-%m-%d")
YESTERDAY = (TS - timedelta(days=1)).strftime("%Y-%m-%d")

print(f"# BASE={BASE} run={RUN} mode={MODE} script=ui511_diag.py TS={TS} "
      f"local_date={LOCAL_DATE} in_window={IN_WINDOW} (CST 0-8 行为分态窗)")

NP, NF = 0, 0
def ok(step, name, cond, extra="", level=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP + 1, NF) if cond else (NP, NF + 1)
    print(f"{step} {tag} {name}" + (f" [{level}]" if level else "") + (f" | {extra}" if extra else ""))

def fetch_text(path):
    with urllib.request.urlopen(BASE + path, timeout=30) as r:
        return r.read().decode()

UTC_LIT = "YMD: new Date().toISOString().slice(0, 10)"
GETTER = "get YMD()"
TZ_COMP = "getTimezoneOffset()"

# ═══ S 腿·wire 源文本(服务端实发·恒分态·不依赖罐路径) ═══
print("\n=== S 腿 wire 源文本(/js/api.js) ===")
src = fetch_text("/js/api.js")
if RED:
    ok("S1", "红腿·wire 实发 UTC 形字面量在证(修前病灶)", UTC_LIT in src and GETTER not in src,
       f"utc_lit={UTC_LIT in src} getter={GETTER in src} len={len(src)}", "🚨预期红")
else:
    ok("S1", "绿腿·wire 实发 getter 本地域形+TZ 补偿(UTC 形绝迹)", GETTER in src and TZ_COMP in src and UTC_LIT not in src,
       f"getter={GETTER in src} tz={TZ_COMP in src} utc_lit={UTC_LIT in src} len={len(src)}")

# S2 六调用方零改动证
CALLERS = {  # 文件: 期望引用行锚(单500 普查引点)
    "js/pages/hz.js": "dlg.abp001 = api.YMD",
    "js/pages/hire.js": "atc90c: api.YMD",
    "js/pages/money.js": "abp001: api.YMD",
}
hits = {}
for p, anchor in CALLERS.items():
    hits[p] = anchor in fetch_text("/" + p)
sal = fetch_text("/js/pages/salary.js")
sal_hits = sal.count("api.YMD.slice(0, 4)")
ok("S2", "六调用方零改动: hz/hire/money 三锚+salary 取年三处全在位(刀只动定义处·调用形不变)",
   all(hits.values()) and sal_hits == 3, f"hits={hits} salary_slice3={sal_hits}")

# ═══ J 腿·罐字节主证(static verbatim 入罐=BOOT-INF/classes 直属单层) ═══
print("\n=== J 腿 jar 字节(static/api.js) ===")
JAR = os.environ.get("JAR511") or ("work/ddcp511/red_5077df32_standalone.jar" if RED
                                   else "rcpq-web/build/libs/rcpq-web.jar")
try:
    with zipfile.ZipFile(JAR) as z:
        aj = z.read("BOOT-INF/classes/static/js/api.js").decode()
    if RED:
        ok("J1", "红腿·罐内 api.js UTC 形字面量在证(static verbatim 入罐)",
           UTC_LIT in aj and GETTER not in aj, f"jar={JAR} utc={UTC_LIT in aj}", "🚨预期红")
    else:
        ok("J1", "绿腿·刀在罐: getter 形 verbatim 入罐(UTC 形绝迹)",
           GETTER in aj and TZ_COMP in aj and UTC_LIT not in aj, f"jar={JAR} getter={GETTER in aj}")
except Exception as e:
    ok("J1", "J 腿执行异常(如实报 FAIL)", False, f"{type(e).__name__}: {e}")

# ═══ B 腿·行为分态(playwright 壳页 evaluate·CST 0-8 窗独证) ═══
print("\n=== B 腿 行为(WB.api.YMD 实取) ===")
ymd_val = "?"
try:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page()
        __import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
        bauth.bpage(pg, BASE)  # 单585 改④: 登录腿(context 注 cookie·守卫开罐形)
        # Spring 静态映射 classpath:/static/ 挂根=URL /index.html(/static/index.html=404·r1 自伤课)
        pg.goto(BASE + "/index.html", wait_until="load", timeout=30000)
        pg.wait_for_timeout(2500)
        ymd_val = pg.evaluate("WB.api.YMD")
        year_val = pg.evaluate("WB.api.YMD.slice(0, 4)")
        b.close()
except Exception as e:
    print(f"playwright 异常: {type(e).__name__}: {e}")

if ymd_val != "?":
    if RED:
        if IN_WINDOW:
            ok("B1", "红腿·窗内行为分态在证: api.YMD=昨天(CST 0-8 窗 UTC 病显形)",
               ymd_val == YESTERDAY and ymd_val != LOCAL_DATE,
               f"YMD={ymd_val} 本地={LOCAL_DATE} 昨天={YESTERDAY}", "🚨预期红")
        else:
            ok("B1", "红腿·窗外行为同值(非窗内 UTC=本地·非分态·J/S 腿兜底主证)",
               ymd_val == LOCAL_DATE, f"YMD={ymd_val} 本地={LOCAL_DATE} 窗外恒同(申报)")
    else:
        ok("B1", "绿腿·行为正常: api.YMD=本地日期域实值(窗内外恒过·两病同治)",
           ymd_val == LOCAL_DATE, f"YMD={ymd_val} 本地={LOCAL_DATE}")
    ok("R1", "salary 取年一致性: slice(0,4)==本地年(回归证·红绿同断)",
       year_val == TS.strftime("%Y"), f"year={year_val} 期待={TS.strftime('%Y')}")
else:
    ok("B1", "B 腿 playwright 不可用(如实报 FAIL·J/S 腿主证兜底)", False, "ymd=?(环境项·如实)")

# 跨夜陈旧病申报: getter 现算=每取值新求值(SPA 驻留跨夜不再陈旧)——行为级需跨夜时窗=代码级
# getter 形在证(S1/J1)即两病同治的静态证明(申报非断言)。

print(f"\n═══ ui511 结果: PASS {NP} / FAIL {NF} · mode={MODE} ═══")
sys.exit(1 if NF else 0)
