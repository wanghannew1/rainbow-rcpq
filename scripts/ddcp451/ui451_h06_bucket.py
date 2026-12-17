#!/usr/bin/env python3
"""ui451_h06_bucket.py — H06 回盘桶参数实发断言（单451 验收③·网络捕获形）
病灶(debug H06·高·确定): hz.js loadBp 修前 `isHf() ? "&bucket="+rp.bucket : ""`——桶参数
只对公积金生效, 省医保(sm)/省工伤(gs)桶切换整体失效(选补差/工资表/减免仍查异动桶 hx)。
修(档 §7.1 五点): hasBucket()=hf|sm|gs 放宽桶门+loadBp(bucketArg) 固化触发时刻桶+桶日志
随宽+gzb() 显式 loadBp("gz")+commit 门注释勘正(门口径变化=有意差异, 回执对照表申报)。
断言腿:
  B1 sm+补差(bj): 网络捕获 /wb/hz/bp 请求串含 kind=smedical&bucket=bj（修前=无 bucket 段)
  B2 sm+工资表(gz): bucket=gz&kind=smedical（gzb 目标桶同参形·不点 gzb 本体=零库写）
  B3 桶日志随宽: bpLog kv 含 "桶gz"（修前 sm 无桶日志段）
  B4 gs+补差(bj): bucket=bj&kind=sgongshang
  B5 gs+减免(jm): bucket=jm
  B6 hf 回归: 异动(hx)→封存(fc) 双桶原语义零变 bucket=hx|fc&kind=housingfund
  B7 social 负控: 回盘桶 form-item 不可见(v-if 关)+请求串无 bucket= 段
  B8 served 静态: GET /js/pages/hz.js 含 hasBucket 定义+loadBp("gz")+commit 门注释标记
  S9: 零库写零夹具（heads/bp/units 全 GET·UI 交互面）——无清场。
跑法: python3 scripts/ddcp451/ui451_h06_bucket.py [BASE] [RUN]
  （playwright 恒行: 无 -I·无 ulimit·BASE 在前 argv）"""
import json, sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "ui451-r1"
PASS, FAIL = [], []


def chk(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(("✅ " if ok else "❌ ") + name + (" — " + detail if detail else ""))


MONTHS = ["202611", "202610", "202612", "202609"]
bp_urls = []


def heads_count(ctx, kind, ym):
    try:
        r = ctx.request.get(f"{BASE}/wb/hz/heads?ym={ym}&kind={kind}", timeout=15000)
        return len(json.loads(r.text() or "[]") or []) if r.ok else 0
    except Exception:
        return 0


def pick(pg, label, opt_text):
    pg.locator(f".el-form-item:has(label:has-text('{label}'))").first.locator(".el-select").click()
    pg.wait_for_timeout(300)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").filter(
        has_text=opt_text).first.click()
    pg.wait_for_timeout(250)


def pick_first(pg, label):
    pg.locator(f".el-form-item:has(label:has-text('{label}'))").first.locator(".el-select").click()
    pg.wait_for_timeout(300)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").first.click()
    pg.wait_for_timeout(250)


def set_kind_month(pg, ctx, kind, kind_label):
    """切险种→选有户头的月→刷新户头→选户头+属地(loadBp 门两前提)·返回所选 ym"""
    pick(pg, "险种", kind_label)
    ym = next((m for m in MONTHS if heads_count(ctx, kind, m) > 0), None)
    if not ym:
        return None
    inp = pg.locator(".el-form").first.locator(".el-date-editor input").first
    inp.click(); pg.wait_for_timeout(200)
    inp.fill(f"{ym[:4]}-{ym[4:]}"); pg.wait_for_timeout(200)
    pg.keyboard.press("Enter"); pg.wait_for_timeout(300)
    pg.locator("button", has_text="刷新户头").first.click()
    pg.wait_for_timeout(700)
    pick_first(pg, "户头")
    pick_first(pg, "参保属地")
    return ym


def query_bp(pg, n_before, tag, want_kind, want_bucket):
    pg.locator("button", has_text="查询批次").first.click()
    pg.wait_for_timeout(700)
    fresh = [u for u in bp_urls if "/wb/hz/bp" in u]
    ok = (len(fresh) > n_before and f"kind={want_kind}" in fresh[-1]
          and (f"bucket={want_bucket}" in fresh[-1] if want_bucket else "bucket=" not in fresh[-1]))
    chk(tag, ok, fresh[-1].split("?")[-1] if fresh else "无请求")


with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page()
    pg.on("request", lambda r: bp_urls.append(r.url))
    ctx = pg.context

    # ── S0 ─────────────────────────────────────────
    pg.goto(f"{BASE}/?tab=hz", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(800)
    chk("S0 hz 页挂载", pg.locator("h4", has_text="回盘台账").first.is_visible())

    # ── B1/B2/B3 省医保三桶 ─────────────────────────
    ym1 = set_kind_month(pg, ctx, "smedical", "省医保")
    n0 = len([u for u in bp_urls if "/wb/hz/bp" in u])
    pick(pg, "回盘桶", "补差(TC9W_BP06)")
    query_bp(pg, n0, "B1 省医保桶参数实发: kind=smedical&bucket=bj（H06 核心病灶修）",
             "smedical", "bj")
    n1 = len([u for u in bp_urls if "/wb/hz/bp" in u])
    pick(pg, "回盘桶", "工资表(TC9W_BP07)")
    query_bp(pg, n1, "B2 工资表桶参数实发: bucket=gz（gzb 目标桶同参形·不点 gzb 本体零库写）",
             "smedical", "gz")
    kv = pg.locator(".kv", has_text="回盘批次").first.inner_text(timeout=5000)
    chk("B3 桶日志随宽: bpLog 含 桶gz", "桶gz" in kv, kv[:80])

    # ── B4/B5 省工伤两桶 ────────────────────────────
    ym2 = set_kind_month(pg, ctx, "sgongshang", "省工伤")
    n2 = len([u for u in bp_urls if "/wb/hz/bp" in u])
    pick(pg, "回盘桶", "补差(TC9W_BP08)")
    query_bp(pg, n2, "B4 省工伤补差桶: kind=sgongshang&bucket=bj", "sgongshang", "bj")
    n3 = len([u for u in bp_urls if "/wb/hz/bp" in u])
    pick(pg, "回盘桶", "减免(TC09_BP)")
    query_bp(pg, n3, "B5 省工伤减免桶: bucket=jm", "sgongshang", "jm")

    # ── B6 公积金原语义回归 ─────────────────────────
    ym3 = set_kind_month(pg, ctx, "housingfund", "公积金")
    n4 = len([u for u in bp_urls if "/wb/hz/bp" in u])
    query_bp(pg, n4, "B6 公积金异动桶默认回归: bucket=hx&kind=housingfund", "housingfund", "hx")
    n5 = len([u for u in bp_urls if "/wb/hz/bp" in u])
    pick(pg, "回盘桶", "封存(TC9U_BP02)")
    query_bp(pg, n5, "B6-2 公积金封存桶原语义: bucket=fc", "housingfund", "fc")

    # ── B7 社保负控（无桶门）────────────────────────
    ym4 = set_kind_month(pg, ctx, "social", "社保")
    vis = pg.locator(".el-form-item:has(label:has-text('回盘桶'))").first.is_visible()
    chk("B7-1 社保回盘桶 form-item 不可见(v-if 门)", vis is False)
    n6 = len([u for u in bp_urls if "/wb/hz/bp" in u])
    query_bp(pg, n6, "B7-2 社保请求串无 bucket= 段(负控)", "social", None)

    # ── B8 served 静态（gzb 显式 loadBp("gz") 面替代断言）──
    r = ctx.request.get(f"{BASE}/js/pages/hz.js", timeout=15000)
    src = r.text() if r.ok else ""
    chk("B8 served hz.js 静态: hasBucket 定义+loadBp(\"gz\")+commit 门注释标记",
        "const hasBucket = () => isHf() || isSm() || isGs()" in src
        and 'loadBp("gz")' in src
        and "桶随当前所选(点击时刻固化 bk)" in src,
        f"len={len(src)}")
    br.close()

print(f"\n══ {RUN} 总结: {len(PASS)} 过 / {len(FAIL)} 挂 ══")
if FAIL:
    print("挂:", "; ".join(FAIL))
sys.exit(1 if FAIL else 0)
