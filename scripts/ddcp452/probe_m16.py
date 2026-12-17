#!/usr/bin/env python3
"""probe_m16.py — M16 前端查询竞态窄化判别（单452 第二段·开工条件①③④）
靶=finq lx 历史开票弹窗 lxvLoad（finq.js:249 REQ-231acdbdf4c34d78b2554aacc2a6e226·v2 申报件 A 类链#11）。
机理: 修前裸 then 回填无令牌→慢响应(A)后到覆写快响应(B)=网格行集与条件栏失配；
修后 seqTag/isStale 序号令牌 stale 丢弃→B 保持。
route 形(挂起式): pg.route 拦该 REQ·armed 窗内命中=route.fetch() 预取真响应后挂起(不 continue
  不 fulfill)·主线程 release() 控放行序(B 先放·A 后放=真"A 后到")。课: sync handler 内
  time.sleep 阻塞 click 调用栈·delay 前移到发出侧(r1 首跑 FAIL 实证·log 留档)——挂起形才
  冻结响应侧。
判别翻向:
  pre(修前·病灶实拍): 网格=A 行(FX-A) 且 B 行被覆写·条件栏仍=B 窗 → 失配=病灶存在
  post(修后·判别翻绿): 网格=B 行(FX-B) 保持·A 被丢弃·busy=false → stale 丢弃生效
R3 单发不变式(两模式对称): 无并发单发换窗两发·行集逐次正确=令牌不误伤(翻页腿=夹具单行单页
  不可达·如实注记以三发单查代替)。
课二(r1-r2 跑实证): 查询键 :loading=busy→loading 态 disabled=busy 对查询键=入口门——重触发
  路径=抬头框回车(:772 @keyup.enter·恒触发)+pager 翻页·探针两发均走回车形绕 disabled。
夹具: tb99 自造两行(atb990=17000001/2·发号域>1e7·atb99z='2' dstatus='0'·FX-A/FX-B 可区分抬头·
  aae011=探针运行时读 oper 真值自适应)·try/finally 自产面自清·零存量触碰。
跑法: python3 scripts/ddcp452/probe_m16.py [BASE] [RUN] [pre|post]
  （playwright 恒行: 无 -I·无 ulimit·BASE 在前 argv·.70 BASE 自动 ssh 远端 psql 形）"""
import os
import subprocess
import sys
import time

from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "m16-r1"
MODE = sys.argv[3] if len(sys.argv) > 3 else "pre"  # pre=病灶实拍(修前) post=丢弃判别(修后)
REMOTE = "172.16.0.70" in BASE

REQ_URL = "**/interaction/REQ-231acdbdf4c34d78b2554aacc2a6e226*"
A_D, B_D = "2026-12-16", "2026-11-15"
FX = [17000001, 17000002]
FX_A, FX_B = f"FX-A-{FX[0]}-M16", f"FX-B-{FX[1]}-M16"

PASS, FAIL = [], []


def chk(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(("✅ " if ok else "❌ ") + name + (" — " + detail if detail else ""))


def db(sql):
    if REMOTE:
        r = subprocess.run(
            ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "vodserver@172.16.0.70",
             f"PGPASSWORD=rcpq_dev psql -h localhost -U rcpq -d rainbow_rcpq -Atc \"{sql}\""],
            capture_output=True, text=True, timeout=30)
    else:
        env = dict(os.environ, PGPASSWORD="rcpq_dev")
        r = subprocess.run(
            ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-Atc", sql],
            capture_output=True, text=True, timeout=30, env=env)
    return r.stdout.strip(), r.stderr.strip()


with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page()
    try:
        # S0 夹具（先清后插·幂等）
        db(f"DELETE FROM tb99 WHERE atb990 IN ({FX[0]},{FX[1]})")
        pg.goto(f"{BASE}/?tab=finq&sub=lx", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1500)
        oper = ""
        try:
            oper = pg.evaluate("WB.api.store.oper.aae011 || ''")
        except Exception:
            pass
        oe = f"'{oper}'" if oper else "NULL"
        ins = ("INSERT INTO tb99 (atb990, atb99y, atb99z, dstatus, aae036, aae011, aae013) VALUES "
               f"({FX[0]}, '{FX_A}', '2', '0', '{A_D}', {oe}, 'M16夹具A'), "
               f"({FX[1]}, '{FX_B}', '2', '0', '{B_D}', {oe}, 'M16夹具B')")
        out, err = db(ins)
        chk("S0 夹具两行插入(17000001 A窗/17000002 B窗)", "INSERT" in out and "0 2" in out.replace("\n", " "),
            f"oper={oper or '∅'} {out} {err}"[:100])

        # route·armed 窗内命中=route.fetch() 预取真响应后【挂起】(不 continue 不 fulfill·
        # 响应侧冻结)·主线程控放行序——sync handler 内 sleep 会阻塞 click 调用栈使 delay
        # 前移到发出侧(r1 首跑实证课)·挂起形才是真"A 后到"
        arm = {"on": False}
        hold = []

        def handle(route):
            if arm["on"]:
                try:
                    resp = route.fetch()
                    hold.append((route, resp))
                    return
                except Exception:
                    pass
            route.continue_()

        pg.route(REQ_URL, handle)

        def release(i):
            r_, resp_ = hold[i]
            hold[i] = None
            r_.fulfill(response=resp_)

        def open_dlg():
            pg.get_by_role("button", name="历史开票记录").first.click()
            pg.wait_for_timeout(1600)  # 开窗自动查询(今日窗·夹具不在今日=空)直通
            return pg.locator(".el-dialog", has_text="历史开票记录").first

        def set_dates(dlg, d1, d2):
            ins_ = dlg.locator(".el-date-editor input")
            ins_.nth(0).fill(d1)
            pg.keyboard.press("Enter")
            pg.wait_for_timeout(250)
            ins_.nth(1).fill(d2)
            pg.keyboard.press("Enter")
            pg.wait_for_timeout(250)

        def qbtn(dlg):
            return dlg.locator("button", has_text="查询").first

        def fire_query(dlg):
            # 抬头框回车=@keyup.enter lxvLoad(1)(:772)——查询键 :loading=busy→loading 态
            # disabled(r1-r2 跑实证: busy 对查询键=入口门·回车/翻页不拦=重触发路径仍在)
            box = dlg.locator(".el-form-item:has(label:has-text('发票抬头名称')) input").first
            box.click()
            pg.keyboard.press("Enter")

        def grid_text(dlg):
            return dlg.locator("tbody").first.inner_text()

        def not_loading(dlg):
            return "is-loading" not in (qbtn(dlg).get_attribute("class") or "")

        dlg = open_dlg()

        # 腿1 R0 预检(armed off·单发): A 窗查询可见=夹具可见性+查询链通畅
        set_dates(dlg, A_D, A_D)
        fire_query(dlg)
        pg.wait_for_timeout(1200)
        t0 = grid_text(dlg)
        chk("R0 夹具可见性(A窗单发查询见 FX-A)", FX_A in t0, f"oper={oper or '∅'} 总行文本头40={t0[:40]}")

        # ── R1/R2 竞态序列(armed·A 挂起→B 直通快回→A 后放=真后到) ──
        arm["on"] = True
        set_dates(dlg, A_D, A_D)
        fire_query(dlg)            # armed 命中·fetch 预取后挂起(A 冻结·busy=true)
        pg.wait_for_timeout(800)
        set_dates(dlg, B_D, B_D)   # 改窗 B（A 悬挂无响应=在途·查询键已 disabled）
        fire_query(dlg)            # 回车重触发·挂起(B 亦冻结·顺序可控)=裸链重触发病灶形
        pg.wait_for_timeout(800)
        release(1)                 # 先放 B
        pg.wait_for_timeout(1200)
        t1 = grid_text(dlg)
        chk("S1 B 先放先渲染(挂起序 B 领先)", FX_B in t1, f"条件=B窗 网格头40={t1[:40]}")
        time.sleep(0.3)
        release(0)                 # 再放 A=A 后到（慢响应后到覆写窗口）
        pg.wait_for_timeout(1500)
        t2 = grid_text(dlg)
        cond = dlg.locator(".el-date-editor input").first.input_value()
        if MODE == "pre":
            chk("R1 病灶实拍: A 后到覆写(网格=A行)", FX_A in t2 and FX_B not in t2,
                f"条件栏={cond} 网格头40={t2[:40]}")
            chk("R1-注 失配旁证: 条件栏=B 窗而网格=A 行", cond == B_D, f"cond={cond}")
        else:
            chk("R2 stale 丢弃: B 保持(A 被弃)", FX_B in t2 and FX_A not in t2,
                f"条件栏={cond} 网格头40={t2[:40]}")
        chk("R2-补 busy 已复位(查询键非 loading)", not_loading(dlg))
        arm["on"] = False
        for i, h in enumerate(hold):  # 防御: 未放行的挂起残留=放行兜底(防悬挂拖死后续腿)
            if h is not None:
                try:
                    release(i)
                except Exception:
                    pass

        # ── R3 单发不变式(armed off·两模式对称·令牌不误伤) ──
        set_dates(dlg, A_D, A_D)
        fire_query(dlg)
        pg.wait_for_timeout(1000)
        r3a = FX_A in grid_text(dlg)
        set_dates(dlg, B_D, B_D)
        fire_query(dlg)
        pg.wait_for_timeout(1000)
        t3 = grid_text(dlg)
        chk("R3 单发换窗两发逐次正确(令牌不误伤)", r3a and FX_B in t3 and FX_A not in t3,
            f"A窗见FX-A={r3a} B窗头40={t3[:40]}")

    finally:
        out, err = db(f"DELETE FROM tb99 WHERE atb990 IN ({FX[0]},{FX[1]})")
        print("🧹 清场自产两行: " + (out or err)[:60])
        br.close()

print(f"\n== {RUN} [{MODE}] summary: PASS={len(PASS)} FAIL={len(FAIL)}")
for f in FAIL:
    print("   FAIL: " + f)
sys.exit(1 if FAIL else 0)
