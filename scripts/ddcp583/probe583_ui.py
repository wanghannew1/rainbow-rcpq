#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe583_ui.py — 单583 权限管理页 UI 探针(真浏览器·纯读零写腿: 写腿全链由 probe583_api
W 组承载, 本探针只验页面可达/渲染/防自锁禁用形/越权拒·不动任何数据)。

腿组:
  V0 adminzh UI 登录 → 落 index.html 默认页=权限管理(firstAuthorized=唯一授权页)
  V1 简洁菜单: 恰 1 项「权限管理」+ 组头「系统管理」(系统管理角色仅 authadmin 页)
  V2 权限管理页渲染: 生效语义 alert + 账号表 43 行 + 角色表 30 行(pane 域内计数)
  V3 防自锁① UI 形: adminzh 行停用钮=「当前账号」且 disabled
  V4 防自锁② UI 形: 绑定角色弹窗 self 最后角色 checkbox 禁用·他角色可选·25 活角色
  V5 重置口令弹窗形: 随机生成 radio 默认选·仅开不存(零写)
  V6 角色页组: 系统管理行页组列=权限管理(本页) 标签
  V7 防自锁③ UI 形: 页组授权弹窗(系统管理) authadmin checkbox 禁用·28 键全集
  V8 jiaq 深链 ?tab=authadmin → deny 卡「无权访问该页」+点名「权限管理」
  V9 jiaq 菜单 18 项=575 基线且无权限管理(菜单过滤回归 witness)
  Z1 残0: 零 pageerror + 零 console error(豁免 401/403 资源噪声家族·申报形)

口令: env RCPQ575_PW。浏览器族禁 ulimit(448 课)。
用法: python3 -u probe583_ui.py <BASE> <RUN> [PGMODE=local|ssh70]
"""
import os
import sys
import time
from datetime import datetime

from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"
PW = os.environ.get("RCPQ575_PW") or ""
if not PW:
    print("FATAL: env RCPQ575_PW 未设"); sys.exit(3)

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
WORK = os.path.join(REPO, "work", "ddcp583")
os.makedirs(os.path.join(WORK, "shots"), exist_ok=True)
LOG = os.path.join(WORK, f"probe583_ui_{RUN}.log")
print(f"# BASE={BASE} run={RUN} PGMODE={PGMODE} RUN_TS={datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
out = open(LOG, "w", encoding="utf-8")
def w(s=""):
    print(s); out.write(s + "\n")

NP, NF = 0, 0
def ok(step, name, cond, extra=""):
    global NP, NF
    if not isinstance(cond, bool):
        w(f"{step} FAIL param-guard(name={type(name).__name__},cond={type(cond).__name__}) {name}")
        NP, NF = NP + 1, NF + 1
        return
    NP, NF = (NP + 1, NF) if cond else (NP, NF + 1)
    w(f"{step} {'PASS' if cond else 'FAIL'} {name}" + (f" | {extra}" if extra else ""))

def shot(name):
    pg.screenshot(path=os.path.join(WORK, "shots", f"583_{RUN}_{name}.png"))

def ui_login(user, pw):
    """登录页表单直填(真 UI 通路)"""
    pg.goto(BASE + "/login.html", wait_until="domcontentloaded")
    pg.fill("[data-testid=login-account]", user)
    pg.fill("[data-testid=login-password]", pw)
    pg.click("[data-testid=login-submit]")
    pg.wait_for_url("**/index.html*", timeout=8000)

def menu_items():
    """简洁模式可见菜单项(label 集合)"""
    pg.wait_for_selector(".el-aside .el-menu", timeout=6000)
    items = []
    for el in pg.locator(".el-aside .el-menu-item").all():
        if el.is_visible():
            items.append(el.inner_text().strip())
    return items

def vis_dialog(title):
    """当前可见且含指定标题的 el-dialog"""
    for d in pg.locator(".el-dialog").all():
        try:
            if d.is_visible() and title in d.inner_text():
                return d
        except Exception:
            pass
    return None

def wait_pane_rows(pane, min_n, timeout_ms=12000):
    deadline = time.time() + timeout_ms / 1000
    n = 0
    while time.time() < deadline:
        try:
            n = pg.locator(f"#{pane} .el-table__row").count()
        except Exception:
            n = 0
        if n >= min_n:
            return n
        pg.wait_for_timeout(300)
    return n

def wait_dialog_closed(title, timeout_ms=3000):
    """轮询弹窗消失(EP 关闭动画 ~300ms·固定 sleep 撞淡出尾=r4/r5 修形课)"""
    deadline = time.time() + timeout_ms / 1000
    while time.time() < deadline:
        if vis_dialog(title) is None:
            return True
        pg.wait_for_timeout(250)
    return vis_dialog(title) is None

JIAQ_MENU = {"新签导入", "合同批量导入", "员工查询与调转", "续签 / 终止", "异动申请",
             "社保 / 医保报盘", "参保变更 / 停保", "基数申报(年度)", "异议处理",
             "专项登记导入", "工资核对", "险金测算", "到账 / 发票", "发票查询与申请",
             "单位与个人档案", "审核台", "统计查询", "事项与提醒"}

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context()
    pg = ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:160]))
    cons = []
    pg.on("console", lambda m: cons.append(f"{m.type}:{m.text[:120]}") if m.type == "error" else None)

    # ── V0 adminzh UI 登录(授权活体①) ──
    ui_login("adminzh", PW)
    ok("V0", "落 index.html", "/index.html" in pg.url, f"url={pg.url}")
    pg.wait_for_selector(".el-aside .el-menu", timeout=8000)
    pg.wait_for_timeout(800)  # 首授权页解析+authadmin 页数据装载门
    ok("V0", "默认页=权限管理(firstAuthorized=唯一授权页)",
       "denied" not in pg.url and pg.locator(".el-header b").first.inner_text().strip() == "权限管理",
       f"url={pg.url}")
    ok("V0", "header 显示 adminzh", "adminzh" in pg.locator(".el-header").inner_text())

    # ── V1 菜单形 ──
    items = set(menu_items())
    ok("V1", "菜单恰 1 项=权限管理(系统管理角色仅授权本页)", items == {"权限管理"}, f"items={items}")
    ok("V1", "组头 系统管理 在", "系统管理" in pg.locator(".el-aside .el-menu-item-group__title").all_inner_texts().__str__(),
       f"groups={pg.locator('.el-aside .el-menu-item-group__title').all_inner_texts()}")

    # ── V2 页渲染(43/30 双表) ──
    ok("V2", "生效语义 alert 在(下次登录提示)",
       "下次登录" in pg.locator(".el-alert__title").first.inner_text())
    nu = wait_pane_rows("pane-users", 43)
    ok("V2", "账号表 43 行", nu == 43, f"rows={nu}")
    pg.click(".el-tabs__item:has-text('角色与页组')")
    pg.wait_for_timeout(400)
    nr = wait_pane_rows("pane-roles", 30)
    ok("V2", "角色表 30 行(含系统管理)", nr == 30, f"rows={nr}")
    shot("v2")

    # ── V3 防自锁① UI 形 ──
    pg.click(".el-tabs__item:has-text('账号与角色')")
    pg.wait_for_timeout(400)
    row = pg.locator("#pane-users .el-table__row", has_text="adminzh").first
    btn = row.locator("button", has_text="当前账号")
    ok("V3", "adminzh 行停用钮文案=当前账号", btn.count() == 1, f"n={btn.count()}")
    ok("V3", "该钮 disabled(防自锁①前端门)", btn.first.is_disabled())
    shot("v3")

    # ── V4 防自锁② UI 形(绑定弹窗) ──
    row.locator("button", has_text="绑定角色").first.click()
    dlg = vis_dialog("绑定角色")
    ok("V4", "绑定弹窗开", dlg is not None)
    if dlg is not None:
        n_chk = dlg.locator(".el-checkbox").count()
        ok("V4", "活角色勾选项=25(30-5 死角色)", n_chk == 25, f"n={n_chk}")
        sys_cb = dlg.locator(".el-checkbox", has_text="系统管理")
        ok("V4", "系统管理 checkbox 禁用(self 最后角色)", sys_cb.first.get_attribute("class").find("is-disabled") >= 0,
           f"class={sys_cb.first.get_attribute('class')}")
        other_cb = dlg.locator(".el-checkbox", has_text="派遣前台")
        ok("V4", "他角色 checkbox 可选", other_cb.first.get_attribute("class").find("is-disabled") < 0,
           f"class={other_cb.first.get_attribute('class')}")
        dlg.locator("button", has_text="取消").first.click()
        ok("V4", "弹窗已关(取消·零写)", wait_dialog_closed("绑定角色"))
    shot("v4")

    # ── V5 重置口令弹窗形(仅开不存·零写) ──
    row.locator("button", has_text="重置口令").first.click()
    dlg = vis_dialog("重置口令")
    ok("V5", "口令弹窗开", dlg is not None)
    if dlg is not None:
        ok("V5", "随机生成 radio 默认选", dlg.locator(".el-radio.is-checked", has_text="随机生成").count() == 1,
           f"checked={dlg.locator('.el-radio.is-checked').all_inner_texts()}")
        ok("V5", "确认重置钮在", dlg.locator("button", has_text="确认重置").count() == 1)
        dlg.locator("button", has_text="关闭").first.click()
        ok("V5", "弹窗已关(零写)", wait_dialog_closed("重置口令"))
    shot("v5")

    # ── V6 角色页组列(表格列=裸页键 join·修形: 标签形仅弹窗 checkbox 渲染) ──
    pg.click(".el-tabs__item:has-text('角色与页组')")
    pg.wait_for_timeout(400)
    rrow = pg.locator("#pane-roles .el-table__row", has_text="系统管理").first
    ok("V6", "系统管理行页组列含 authadmin(裸键 join 形)", "authadmin" in rrow.inner_text(),
       f"row={rrow.inner_text()[:80]}")

    # ── V7 防自锁③ UI 形(页组授权弹窗) ──
    rrow.locator("button", has_text="页组授权").first.click()
    dlg = vis_dialog("页组授权")
    ok("V7", "页组授权弹窗开", dlg is not None)
    if dlg is not None:
        ok("V7", "页键勾选项=28 域全集", dlg.locator(".el-checkbox").count() == 28,
           f"n={dlg.locator('.el-checkbox').count()}")
        aa_cb = dlg.locator(".el-checkbox", has_text="权限管理(本页)")
        ok("V7", "authadmin checkbox 禁用(系统管理行·防自锁③前端门)",
           aa_cb.first.get_attribute("class").find("is-disabled") >= 0,
           f"class={aa_cb.first.get_attribute('class')}")
        dlg.locator("button", has_text="取消").first.click()
        ok("V7", "弹窗已关(零写)", wait_dialog_closed("页组授权"))
    shot("v7")

    # ── V8 jiaq 越权深链拒 ──
    pg.click("[data-testid=logout-btn]")
    pg.wait_for_url("**login.html*", timeout=8000)
    ui_login("jiaq", PW)
    pg.wait_for_selector(".el-aside .el-menu", timeout=8000)
    pg.goto(BASE + "/index.html?tab=authadmin", wait_until="domcontentloaded")
    pg.wait_for_selector(".el-result", timeout=8000)
    ok("V8", "jiaq deny 卡 无权访问该页", "无权访问该页" in pg.locator(".el-result").inner_text())
    ok("V8", "deny 点名 权限管理(MENU 查表)", "权限管理" in pg.locator(".el-result").inner_text(),
       f"txt={pg.locator('.el-result').inner_text()[:80]}")
    shot("v8")

    # ── V9 jiaq 菜单回归 witness ──
    pg.click("[data-testid=deny-back]")
    pg.wait_for_timeout(500)
    items = set(menu_items())
    ok("V9", "jiaq 菜单=18 项(575 基线)", items == JIAQ_MENU, f"diff={items ^ JIAQ_MENU}")
    ok("V9", "jiaq 无权限管理项", "权限管理" not in items)

    # ── Z1 残0 ──
    noise = [c for c in cons if "Failed to load resource" in c and ("401" in c or "403" in c)]
    other = [c for c in cons if c not in noise]
    ok("Z1", "零 pageerror", len(errs) == 0, f"errs={errs[:3]}")
    ok("Z1", "零 console error(豁免 401/403 资源噪声家族·申报形)",
       len(other) == 0 and len(noise) <= 8, f"other={other[:2]} noise={len(noise)}")

    br.close()

w(f"\nDONE PASS={NP} FAIL={NF}")
out.close()
sys.exit(0 if NF == 0 else 1)
