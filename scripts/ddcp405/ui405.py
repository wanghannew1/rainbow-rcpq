#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui405.py — 单405 UI 层实弹 (playwright·BASE 可指本地/.70·写面=1 次生成名单 POST·209902 独立月).

断言面:
  U1 served /js/pages/report.js 静态: b/af/ag/be/bo 五行 flag: "3" verbatim + a/ax flag: "1"
     (ax 及报增不动=单405 验收 1 的 served 侧证)
  U2 七页签 kv 行展示: 报减五页签含 flag=3·报增两页签含 flag=1 (深链接 ?tab=report&sub=<key>)
  U3 真点击腿(sub=b·社保报减): 自建 aa03 户头夹具 999063(自足制: 不依赖 probe405 残留·run1 之课)
     → 选户头(allow-create)+业务年月 2099-02 → 点「生成名单」→ 捕获 POST 载荷 flag=="3"
     (修复的直接 UI 证据) + pre.log 含 生成名单完成+"appCode":1
     (月 209902 与 probe405 的 209901 独立, DELETE 互不波及; 无 tc90 夹具=过程零行 appCode=1 即达)
  U4 零 pageerror/零崩词/零业务 4xx
恒行: playwright 护栏=timeout+tee+PIPESTATUS(无 -I·无 ulimit·403 课); 夹具显式键 999063 用毕自清(finally);
  POST URL 百分号编码→unquote 后匹配(run1 取材课); 用法: ui405.py [BASE] [RUN] [PGMODE=local|ssh70]。
"""
import json
import re
import shlex
import subprocess
import sys
import urllib.request
from urllib.parse import quote, unquote

from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"
SSH = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "vodserver@172.16.0.70"]
fails, errs, badresp = [], [], []


def sql(q):
    if PGMODE == "ssh70":
        # 远端整命令须单 argv + shlex.quote——ssh 空格拼接多 argv 会把 SQL 拆词 (run70-1 废跑课)
        args = SSH + ["PGPASSWORD=rcpq_dev psql -h localhost -U rcpq -d rainbow_rcpq -tAc " + shlex.quote(q)]
    else:
        args = ["psql", "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq", "-tAc", q]
    r = subprocess.run(args, capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        print("SQL-ERR:", q[:90], (r.stderr or "").strip().splitlines()[:1])
    return (r.stdout or "").strip()


def fix():
    """U3 户头夹具(自足制): aa03 999063 — 重入先清, 探针月独立 209902"""
    sql("DELETE FROM tc9w WHERE aaa030=999063 AND aae002=209902")
    sql("DELETE FROM aa03 WHERE aaa030=999063")
    sql("INSERT INTO aa03 (aaa030, aaa031) VALUES (999063, '增减探针户头')")


def unfix():
    sql("DELETE FROM tc9w WHERE aaa030=999063 AND aae002=209902")
    sql("DELETE FROM aa03 WHERE aaa030=999063")
    left = sql("SELECT COUNT(1) FROM aa03 WHERE aaa030=999063")
    print(f"S9 ui 夹具清场 — aa03(999063) 残={left} (须 0)")
    return left == "0"
posts = []

RED = [k for k in ("b", "af", "ag", "be", "bo")]
GRN = [k for k in ("a", "ax")]


def chk(name, cond, detail=""):
    global npass
    print(("✅ " if cond else "❌ ") + name + (f"  [{detail}]" if detail and not cond else ""))
    if cond:
        npass += 1
    else:
        fails.append(name)


npass = 0


# ---- U1 served 静态 verbatim ----
txt = urllib.request.urlopen(f"{BASE}/js/pages/report.js", timeout=20).read().decode("utf-8")
for k in RED:
    m = re.search(r'\{ key: "%s", label: "([^"]+)", page: "([^"]+)", flag: "([^"]+)"' % k, txt)
    chk(f"U1.{k} served KINDS flag==3", bool(m) and m.group(3) == "3",
        f"got={m.group(0)[:80] if m else '无匹配'}")
for k in GRN:
    m = re.search(r'\{ key: "%s", label: "([^"]+)", page: "([^"]+)", flag: "([^"]+)"' % k, txt)
    chk(f"U1.{k} served KINDS flag==1(不动)", bool(m) and m.group(3) == "1",
        f"got={m.group(0)[:80] if m else '无匹配'}")
chk("U1 全段零 flag: \"2\" 残留", 'flag: "2"' not in txt)

with sync_playwright() as pw:
    br = pw.chromium.launch()
    pg = br.new_page(viewport={"width": 1600, "height": 1100})
    __import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
    bauth.bpage(pg, BASE)  # 单585 改④: 登录腿(context 注 cookie·守卫开罐形)
    pg.add_init_script("window.addEventListener('unhandledrejection', function(e) {"
                       " console.error('UNHANDLED-REJECTION: ' + ((e.reason && e.reason.message) || e.reason)); });")
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:160]))
    pg.on("console", lambda m: errs.append("console: " + m.text[:160])
          if re.search(r"not defined|Cannot read|is not a function|(undefined|null)[^.]*properties", m.text) else None)
    pg.on("response", lambda r: badresp.append(f"{r.status} {r.url[-90:]}")
          if r.status >= 400 and any(x in r.url for x in ("/proc/", "/interaction/", "/wb/", "/codes")) else None)
    pg.on("request", lambda r: posts.append((r.url, r.post_data))
          if "/proc/PKG_" in r.url and r.method == "POST" else None)

    # ---- U2 七页签 kv 行 ----
    for k in RED + GRN:
        want = "flag=3" if k in RED else "flag=1"
        pg.goto(f"{BASE}/?tab=report&sub={k}", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(400)
        pane = pg.locator(f"#pane-{k}")
        kv = pane.locator(".kv").first.inner_text(timeout=8000)
        chk(f"U2.{k} kv 展示 {want}", want in kv, f"kv={kv[:100]}")

    # ---- U3 真点击腿 (sub=b) — 自足夹具 try/finally 用毕即清 ----
    fix()
    clean = True
    try:
        pg.goto(f"{BASE}/?tab=report&sub=b", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(500)
        pane = pg.locator("#pane-b")
        # 户头: el-select allow-create → 键入 999063 + Enter
        head_sel = pg.locator(".el-form").first.locator(".el-select").first
        head_sel.click()
        pg.wait_for_timeout(300)
        pg.keyboard.type("999063")
        pg.wait_for_timeout(300)
        pg.keyboard.press("Enter")
        pg.wait_for_timeout(300)
        # 业务年月: month picker 内层 input fill 覆写 + Enter 提交 (run2 课: 包裹层 click+type 撞现值 202612 解析漂移)
        inp = pg.locator(".el-form").first.locator(".el-date-editor input").first
        inp.click()
        pg.wait_for_timeout(200)
        inp.fill("2099-02")
        pg.wait_for_timeout(200)
        pg.keyboard.press("Enter")
        pg.wait_for_timeout(300)
        # 生成名单 (报减页无报增员工键, 生成名单=primary 键)
        posts.clear()
        pane.get_by_role("button", name="生成名单").click()
        pg.wait_for_timeout(1500)
        body = None
        for u, d in posts:
            if "PRC_社保人员增减" in unquote(u):  # URL 百分号编码→解码后匹配 (run1 取材课)
                body = d
        chk("U3 POST PRC_社保人员增减 已发", body is not None,
            f"posts={[unquote(u)[-60:] for u, _ in posts]}")
        if body:
            pj = json.loads(body)
            chk("U3 载荷 flag=='3'(修复直接证据)", pj.get("flag") == "3", f"body={body[:160]}")
            chk("U3 载荷 aaa030=999063/aae002=209902/带 aaa020+aae011",
                str(pj.get("aaa030")) == "999063" and str(pj.get("aae002")) == "209902"
                and bool(pj.get("aaa020")) and bool(pj.get("aae011")), f"body={body[:160]}")
        log = pane.locator("pre.log")
        if log.count() > 0:
            lt = log.first.inner_text()
            chk("U3 log 生成名单完成+appCode:1", "生成名单完成" in lt and '"appCode":1' in lt, f"log={lt[:160]}")
        else:
            chk("U3 log 生成名单完成+appCode:1", False, "pre.log 不存在")
    finally:
        clean = unfix()

    chk("U4 零 pageerror/崩词", not errs, "; ".join(errs)[:300])
    chk("U4 零业务 4xx", not badresp, "; ".join(badresp)[:300])
    chk("S9 夹具清场全零", clean)
    br.close()

print(f"\n== ui405 {RUN} @ {BASE}: PASS={npass} FAIL={len(fails)} ==")
if fails:
    for f in fails:
        print("  ❌", f)
    sys.exit(1)
