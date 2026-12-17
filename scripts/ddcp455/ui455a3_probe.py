#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui455a3_probe.py — 单455 批A3 三面查询条件 14 域补齐 UI 级实弹(playwright·纯读形).

断言面(零 POST 零写夹具=319 S0 合法形制):
  H1 codes 三族 HTTP 非空(AAB020/ATB904/AAB00E·白名单既册零后端实证)
  S1 tdab 面(?tab=unitagr&sub=tdab): 9 新域 label 在页(旧 tdab_cont.jsp :52-:106 verbatim)
     +码表下拉实拍三枚(经济类型/协议类别/组别 option>=1)+基线 totalCount>=1
     +日期窄窗(2099) totalCount==0=__fx 通道生效实拍(通道失灵回全量>0 即伪)
     +aab998 like 不可能串 totalCount==0=__like 通道生效实拍
  S2 tdad 面(?tab=audit&sub=tdad): 3 新域 label 在页(组别/提交经办日期开始/截止·:51/:65/:71)
     +组别下拉 option>=1(AAB00E 正本拉取)+日期窄窗 totalCount==0
  S3 tdbd 面(?tab=audit&sub=tdbd): 2 新域 label 在页(提交经办日期开始/至·:67/:73)
     +日期窄窗 totalCount==0(前 kv「等值通道暂不生效」挂账补通实证)
  S4 收尾: 零 POST 零 pageerror 零 API>=400 零 error 响应(metadataValidate 拒=error json)
跑法: python3 scripts/ddcp455/ui455a3_probe.py [BASE]
护栏: 无 -I 有 site-packages·无 ulimit(Chromium 族禁用·memory 护栏边界)。
"""
import json, re, sys, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
fails, errs, badresp = [], [], []
posts_all = []
qresp = {"tdab": [], "tdad": [], "tdbd": []}  # 各 REQ 最近响应体(error/totalCount)
REQS = {"tdab": "REQ-tdab_cont-tb90Store-Q", "tdad": "REQ-tdad_cont-tb91Store-Q",
        "tdbd": "REQ-tdbd_cont-tb91Store-Q"}
NTOT = 0

def chk(name, cond, detail=""):
    global NTOT
    NTOT += 1
    print(("✅ " if cond else "❌ ") + name + (f"  [{detail}]" if detail and not cond else ""))
    if not cond:
        fails.append(name)

def form_labels(scope=".page"):
    return pg.evaluate(
        """(sel) => [...document.querySelectorAll(sel + ' .el-form-item__label')]
             .filter(e => e.offsetParent !== null).map(e => e.textContent.trim())""", scope)

# ══ H1 codes 三族 HTTP ══
bad_cats, cat_n = [], {}
for cat in ["AAB020", "ATB904", "AAB00E"]:
    try:
        rows = json.load(urllib.request.urlopen(f"{BASE}/wb/codes?category={cat}", timeout=10))
        cat_n[cat] = len(rows) if isinstance(rows, list) else -1
        if not isinstance(rows, list) or not rows:
            bad_cats.append(f"{cat}:n={cat_n[cat]}")
    except Exception as ex:
        bad_cats.append(f"{cat}:{ex}")
chk("H1 codes 三族 HTTP 非空(AAB020/ATB904/AAB00E 零后端实证)", not bad_cats,
    "; ".join(bad_cats) + f" n={cat_n}")

with sync_playwright() as pw:
    br = pw.chromium.launch()
    pg = br.new_page(viewport={"width": 1700, "height": 1400})
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:160]))
    pg.on("console", lambda m: errs.append("console: " + m.text[:160])
          if re.search(r"not defined|Cannot read|is not a function|(undefined|null)[^.]*properties", m.text) else None)
    pg.on("response", lambda r: badresp.append(f"{r.status} {r.url[-90:]}")
          if r.status >= 400 and any(s in r.url for s in ("/proc/", "/interaction/", "/wb/", "/codes")) else None)

    def on_resp(r):
        try:
            u = urllib.parse.unquote(r.url)
            for k, code in REQS.items():
                if code in u and "/interaction/" in u:
                    try:
                        j = r.json()
                        qresp[k].append({"error": j.get("error"), "total": j.get("totalCount")})
                    except Exception:
                        pass
            if r.request.method == "POST" and ("/proc/" in u or "/interaction/" in u or "/wb/" in u or "/import/" in u):
                posts_all.append(u[-90:])
        except Exception:
            pass
    pg.on("response", on_resp)

    def narrow_query(scope, sel_d1, sel_d2, btn_name, key, wait=1400):
        """填双日期(2099 窄窗)→查询→返回该 REQ 最新 totalCount(无响应=None)·
        scope=pane id(EP tabs 非激活 pane 留 DOM display:none, has_text 不滤隐藏→必须 pane 作用域)"""
        d1 = pg.locator(f"[id='{scope}'] .el-form-item", has_text=sel_d1).first.locator("input")
        d1.fill("2099-01-01"); pg.keyboard.press("Enter"); pg.wait_for_timeout(300)
        d2 = pg.locator(f"[id='{scope}'] .el-form-item", has_text=sel_d2).first.locator("input")
        d2.fill("2099-01-02"); pg.keyboard.press("Enter"); pg.wait_for_timeout(300)
        qresp[key].clear()
        pg.get_by_role("button", name=btn_name).first.click()
        pg.wait_for_timeout(wait)
        return qresp[key][-1] if qresp[key] else None

    # ══ S1 tdab 面 ══
    pg.goto(BASE + "/?tab=unitagr&sub=tdab", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1200)
    labs = form_labels()
    T9 = ["统一社会信用代码", "单位编号", "经济类型", "法定代表人", "法定代表人身份证号",
          "协议类别", "经办日期", "至", "组别"]
    miss = [x for x in T9 if x not in labs]
    chk("S1.1 tdab 9 新域 label 全在页(旧 tdab_cont.jsp :52-:106 verbatim)", not miss,
        f"missing={miss}")
    # 码表下拉实拍三枚(AAB020/ATB904/AAB00E→tdabCodeOpts·pane-tdab 作用域)
    opts = {}
    for zh, cat in [("经济类型", "AAB020"), ("协议类别", "ATB904"), ("组别", "AAB00E")]:
        sel = pg.locator("[id='pane-tdab'] .el-form-item", has_text=zh).first.locator(".el-select")
        sel.click(); pg.wait_for_timeout(600)
        opts[cat] = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").count()
        pg.keyboard.press("Escape"); pg.wait_for_timeout(300)
    chk("S1.2 码表下拉实拍三枚 option>=1(AAB020/ATB904/AAB00E)", all(v >= 1 for v in opts.values()),
        f"opts={opts}")
    qresp["tdab"].clear()
    pg.get_by_role("button", name="查询").first.click()
    pg.wait_for_timeout(1500)
    base = qresp["tdab"][-1] if qresp["tdab"] else None
    chk("S1.3 tdab 基线查询通+行>=1(无 error)", bool(base) and not base["error"]
        and (base["total"] or 0) >= 1, f"resp={base}")
    nw = narrow_query("pane-tdab", "经办日期", "至", "查询", "tdab")
    chk("S1.4 经办日期窄窗(2099) totalCount==0=__fx 通道生效实拍", bool(nw) and not nw["error"]
        and nw["total"] == 0, f"resp={nw}")
    pg.locator("[id='pane-tdab'] .el-form-item", has_text="统一社会信用代码").first.locator("input") \
        .fill("ZZNOPE2099"); pg.wait_for_timeout(200)
    qresp["tdab"].clear()
    pg.get_by_role("button", name="查询").first.click()
    pg.wait_for_timeout(1500)
    lk = qresp["tdab"][-1] if qresp["tdab"] else None
    chk("S1.5 aab998 like 不可能串 totalCount==0=__like 通道生效实拍", bool(lk) and not lk["error"]
        and lk["total"] == 0, f"resp={lk}")

    # ══ S2 tdad 面 ══
    pg.goto(BASE + "/?tab=audit&sub=tdad", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)  # loadCodes 逐族拉取(TAB00E 组别正本)
    labs = form_labels()
    T3 = ["组别", "提交经办日期开始", "提交经办日期截止"]
    miss = [x for x in T3 if x not in labs]
    chk("S2.1 tdad 3 新域 label 全在页(旧 tdad_cont.jsp :51/:65/:71 verbatim)", not miss,
        f"missing={miss}")
    sel = pg.locator("[id='pane-tdad'] .el-form-item", has_text="组别").first.locator(".el-select")
    sel.click(); pg.wait_for_timeout(600)
    n_e = pg.locator(".el-select-dropdown:visible .el-select-dropdown__item").count()
    pg.keyboard.press("Escape"); pg.wait_for_timeout(300)
    chk("S2.2 组别下拉 option>=1(AAB00E AA10 正本拉取)", n_e >= 1, f"n_opt={n_e}")
    nw = narrow_query("pane-tdad", "提交经办日期开始", "提交经办日期截止", "查询", "tdad")
    chk("S2.3 提交经办日期窄窗(2099) totalCount==0=__fx 通道生效实拍", bool(nw) and not nw["error"]
        and nw["total"] == 0, f"resp={nw}")

    # ══ S3 tdbd 面 ══
    pg.goto(BASE + "/?tab=audit&sub=tdbd", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1500)
    labs = form_labels()
    T2 = ["提交经办日期开始", "至"]
    miss = [x for x in T2 if x not in labs]
    chk("S3.1 tdbd 2 新域 label 全在页(旧 tdbd_cont.jsp :67/:73 verbatim)", not miss,
        f"missing={miss}")
    nw = narrow_query("pane-tdbd", "提交经办日期开始", "至", "查询", "tdbd")
    chk("S3.2 提交经办日期窄窗(2099) totalCount==0=__fx 通道生效实拍(旧『等值通道暂不生效』挂账闭环)",
        bool(nw) and not nw["error"] and nw["total"] == 0, f"resp={nw}")

    # ══ S4 纯读形收尾 ══
    chk("S4.1 全程零 POST(纯读形)", not posts_all, "; ".join(posts_all[:3]))
    chk("S4.2 零 pageerror/零 API>=400", not errs and not badresp,
        "; ".join((errs + badresp)[:4]))
    allerr = [x for k in qresp for x in qresp[k] if x["error"]]
    chk("S4.3 零 error 响应(metadataValidate 拒/伪域防线运行时腿)", not allerr,
        "; ".join(str(x["error"])[:80] for x in allerr[:3]))

    br.close()

print(f"\n== ui455a3_probe: {NTOT - len(fails)}/{NTOT} pass, fail={fails} ==")
sys.exit(0 if not fails else 1)
