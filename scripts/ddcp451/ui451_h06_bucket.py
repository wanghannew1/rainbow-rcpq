#!/usr/bin/env python3
"""ui451_h06_bucket.py — H06 回盘桶参数实发+响应面判别（单451 验收③·471 增补后合流形）
病灶(debug H06·高·确定): hz.js loadBp 修前 `isHf() ? "&bucket="+rp.bucket : ""`——桶参数
只对公积金生效, 省医保(sm)/省工伤(gs)桶切换整体失效。修(档 §7.1 五点): hasBucket()=hf|sm|gs
放宽桶门+loadBp(bucketArg) 固化触发时刻桶+桶日志随宽+gzb() 显式 loadBp("gz")+commit 门注释
勘正(门口径变化=有意差异, 回执对照表申报)。
后端伴生(471 增补·debug H21·高·确定): HzController smedical bj 分支原三实参(ym.toLong()
冗余=hx/gz 形 copy 残留)对两占位符→400 -30003 七态惟 bj 独炸——修=删冗余实参对齐
sgongshang bj 两占两参形(471 裁定主案)。
断言腿:
  S0 hz 页挂载
  九桶态参数+响应双面(每腿断言 /wb/hz/bp 请求串 kind&bucket + HTTP 200 + 行数留痕):
    sm hx(默认回归)/sm bj(病灶修+E3 行集≠hx 判别)/sm gz(gzb 目标桶参形)
    gs hx/gs bj/gs jm · hf hx(默认)/hf fc/hf yy(原三桶语义零变)
  B-负控 social: 回盘桶 form-item 不可见(v-if 关)+请求串无 bucket= 段
  B3 桶日志随宽: bpLog kv 含 "桶gz"
  B8 served 静态: /js/pages/hz.js 含 hasBucket 定义+loadBp("gz")+commit 门注释标记
  S9: 零库写零夹具（heads/bp/units 全 GET·UI 交互面）——无清场。
跑法: python3 scripts/ddcp451/ui451_h06_bucket.py [BASE] [RUN]
  （playwright 恒行: 无 -I·无 ulimit·BASE 在前 argv）"""
import json, re, sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "ui451-r1"
PASS, FAIL = [], []
COUNTS = {}


def chk(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(("✅ " if ok else "❌ ") + name + (" — " + detail if detail else ""))


MONTHS = ["202611", "202610", "202612", "202609"]
bp_urls, bp_resp = [], []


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


def query_bp(pg, tag, want_kind, want_bucket, count_key=None):
    """点查询批次→断言请求串(kind&bucket)+响应 200+行数留痕(响应面判别·471 E3 形)
    响应用 expect_response 权威捕获(409 课: click 必在 with 块内)·行数取 bpLog kv 文本
    (页面渲染 共 X 行·避开 sync 事件回调内取响应体死锁险)"""
    st, fresh_url = None, None
    try:
        with pg.expect_response(lambda r: "/wb/hz/bp" in r.url, timeout=10000) as ri:
            pg.locator("button", has_text="查询批次").first.click()
        resp = ri.value
        st, fresh_url = resp.status, resp.url
        bp_urls.append(fresh_url)
        pg.wait_for_timeout(500)
    except Exception as e:
        chk(tag, False, f"expect_response 异常: {type(e).__name__}")
        return
    url_ok = (f"kind={want_kind}" in fresh_url
              and (f"bucket={want_bucket}" in fresh_url if want_bucket else "bucket=" not in fresh_url))
    rows = None
    for _ in range(3):  # DOM 重渲染瞬态防(单451 r4 课: B6 单发 inner_text 瞬失→stale 值必含 共X行 故 None=瞬失)
        try:
            kv = pg.locator(".kv", has_text="回盘批次").first.inner_text(timeout=2000)
            m = re.search(r"共 (\d+) 行", kv)
            if m:
                rows = int(m.group(1))
                break
        except Exception:
            pass
        pg.wait_for_timeout(400)
    if count_key:
        COUNTS[count_key] = rows
    chk(tag, url_ok and st == 200 and rows is not None,
        f"串={fresh_url.split('?')[-1]} HTTP={st} 行数={rows}")


with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page()
    pg.on("request", lambda r: bp_urls.append(r.url))
    pg.on("response", lambda r: bp_resp.append((r.url, r.status))
          if "/wb/hz/bp" in r.url else None)
    ctx = pg.context

    # ── S0 ─────────────────────────────────────────
    pg.goto(f"{BASE}/?tab=hz", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(800)
    chk("S0 hz 页挂载", pg.locator("h4", has_text="回盘台账").first.is_visible())

    # ── 省医保三桶态（hx 默认回归+bj 病灶修+gz）───────
    ym1 = set_kind_month(pg, ctx, "smedical", "省医保")
    query_bp(pg, "B1a 省医保异动桶默认: kind=smedical 无显式 bucket?hx+HTTP200", "smedical", "hx", "sm_hx")
    pick(pg, "回盘桶", "补差(TC9W_BP06)")
    query_bp(pg, "B1 省医保补差桶: bucket=bj+HTTP200(H06 分发+H21 响应双修判别·471 E3)", "smedical", "bj", "sm_bj")
    pick(pg, "回盘桶", "工资表(TC9W_BP07)")
    query_bp(pg, "B2 工资表桶: bucket=gz+HTTP200(gzb 目标桶参形·不点 gzb 本体零库写)", "smedical", "gz", "sm_gz")
    kv = pg.locator(".kv", has_text="回盘批次").first.inner_text(timeout=5000)
    chk("B3 桶日志随宽: bpLog 含 桶gz", "桶gz" in kv, kv[:80])
    bj_n, hx_n = COUNTS.get("sm_bj"), COUNTS.get("sm_hx")
    chk("B1-E3 行集判别: sm bj 行集≠hx 行集(bp06 vs bp01 双面数)",
        bj_n is not None and hx_n is not None and bj_n != hx_n,
        f"bj={bj_n} hx={hx_n}")

    # ── 省工伤三桶态 ────────────────────────────────
    ym2 = set_kind_month(pg, ctx, "sgongshang", "省工伤")
    query_bp(pg, "B4a 省工伤异动桶默认: bucket=hx+HTTP200", "sgongshang", "hx", "gs_hx")
    pick(pg, "回盘桶", "补差(TC9W_BP08)")
    query_bp(pg, "B4 省工伤补差桶: bucket=bj+HTTP200", "sgongshang", "bj", "gs_bj")
    pick(pg, "回盘桶", "减免(TC09_BP)")
    query_bp(pg, "B5 省工伤减免桶: bucket=jm+HTTP200", "sgongshang", "jm", "gs_jm")

    # ── 公积金三桶原语义回归 ────────────────────────
    ym3 = set_kind_month(pg, ctx, "housingfund", "公积金")
    query_bp(pg, "B6 公积金异动桶默认: bucket=hx+HTTP200", "housingfund", "hx", "hf_hx")
    pick(pg, "回盘桶", "封存(TC9U_BP02)")
    query_bp(pg, "B6-2 公积金封存桶: bucket=fc+HTTP200", "housingfund", "fc", "hf_fc")
    pick(pg, "回盘桶", "异议(TC9U_BP03)")
    query_bp(pg, "B6-3 公积金异议桶: bucket=yy+HTTP200", "housingfund", "yy", "hf_yy")

    # ── 社保负控（无桶门）────────────────────────────
    ym4 = set_kind_month(pg, ctx, "social", "社保")
    vis = pg.locator(".el-form-item:has(label:has-text('回盘桶'))").first.is_visible()
    chk("B7-1 社保回盘桶 form-item 不可见(v-if 门)", vis is False)
    query_bp(pg, "B7-2 社保请求串无 bucket= 段+HTTP200(负控)", "social", None, "social")

    # ── B8 served 静态（gzb 显式 loadBp("gz") 面替代断言）──
    r = ctx.request.get(f"{BASE}/js/pages/hz.js", timeout=15000)
    src = r.text() if r.ok else ""
    chk("B8 served hz.js 静态: hasBucket 定义+loadBp(\"gz\")+commit 门注释标记",
        "const hasBucket = () => isHf() || isSm() || isGs()" in src
        and 'loadBp("gz")' in src
        and "桶随当前所选(点击时刻固化 bk)" in src,
        f"len={len(src)}")
    br.close()

print("\n九桶态行数留痕: " + json.dumps(COUNTS, ensure_ascii=False))
print(f"\n══ {RUN} 总结: {len(PASS)} 过 / {len(FAIL)} 挂 ══")
if FAIL:
    print("挂:", "; ".join(FAIL))
sys.exit(1 if FAIL else 0)
