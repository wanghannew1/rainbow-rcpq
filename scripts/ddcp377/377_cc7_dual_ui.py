# -*- coding: utf-8 -*-
"""377_cc7_dual_ui — 单377·CC-7 五域双浏览器竞态探针(T1 判定域申报照准件·桥 62f394c):
  双进程 playwright 形: multiprocessing spawn 每子进程独立 sync_playwright()+独立 context
  (sync API 非线程安全→进程隔离=确定性); mp.Barrier(2) 对齐真点击; CAP=request 事件只录
  url/method/post_data/ts(响应体不读=同步 API handler 死锁面规避), 服务端真值断言走 DB。
  发射间隔=CAP 本地时戳+audit aae036 服务端时戳双证回传聚合(如实记录不虚称同秒)。

  D1 tj016 案R: 双会话 query/na·各 1 auto-fire(jiaq·:1683 深链接自执行=如实分记)+Barrier
    各点「开 始 计 算」→双成 tj016 互异(T0 相对·375 勘课⑦); golden ORA-00001 零外泄。
  D2 atb903 案A: 双会话 approval/tdaa·网格扫描点夹具行(pickTdaa)→填 au 三输入→Barrier
    「提交到审核」→双成·atb903 T0 连发互异; tb91 persist 新行(atb910 序列)+tb93 各建一批
    (门拦调形预授权=UI 载荷无 atb910 走 persist 支·如实申报); 提交后网格行消失(atb90r='2'
    过滤面·UI 可见证据)。
  D3 aab00a(门关净发现调形): approval/azaa 页签 azaaOn=false 门关(单359 终裁复刻旧运行态)→
    「新增单位信息」DOM ABSENT(T1 申报件该行勘正如实段报)→降级面=浏览器上下文 page.evaluate
    fetch 并发双 GET(非按键点击·如实标注)→互异 T0 连发+取号不落存(ab01 零写入)+audit 零行。
  D4 baz001 裁4: 双会话 hz 页·险种=省医保(kind=smedical·375 P4 同形)·年月=209912(隔离月)·
    单位=夹具 1073770010 预377单元(下拉=/units tb90 GROUP BY·夹具 tb90 行带 aab004 故入下拉)
    →Barrier「生成名册并推送」→双成·组内 baz001=1/2 连续(锁串行化)+baz002 对照互异。
  D5 CC-4 双击: 同会话真实 dblclick(D5a·EP :loading 客户端忙守卫若先吞第二击=如实记)+
    D5b 跨会话同操作员同载荷 Barrier 双击(补强腿·键含操作员同值=判定域同键证·拒面 toast
    verbatim 可达经 naTj catch 真链路)+D5c 顺序双发双过(C2 UI 版)。
    拒面报文常量=DedupGatewayFilter.kt:55 MSG「操作正在处理中，请勿重复提交」(:92 proc 形
    appCode=-1+code=-30051·UI 层断言取 toast verbatim·服务端 code=-30051 引 375 C1 脚本级)。

  恒行: 夹具显式键域 1073770000-1073770999(发号域>1e7)·操作员 900375002/900375003(9e7 域·
  /wb/opers=sys_org_user_unit 同源故天然入下拉)·隔离月 209912·S0 重入自清+S9 九域 SWEEP
  (tb90/tb93 夹具行覆盖明示=指导方附裁④·tb91 sweep 谓词带 atb91z 夹具子句=UI persist 支
  新行 atb910 出带覆盖)·audit 留痕不清场·凭据 env 必取形(缺 PGPASSWORD 即 SystemExit)·
  发号器消耗如实分记(D2 额外耗 atb910/atb930 各 2=UI persist 支新增面·375 API 形无此两耗)·
  run log 禁覆盖(调用方以新文件名落 log·本脚本不写文件只出 stdout)。

  勘课(本批实锚): spawn 重导入=主流程必须 __main__ 守卫(run1 废跑=子进程重跑主程自递归
  300s 超时杀·废跑 log 保留 377_cc7_D1_run1.log 作课证)。
"""
import json
import os
import subprocess
import datetime
import time
import sys
import multiprocessing as mp

if "PGPASSWORD" not in os.environ:
    raise SystemExit("PGPASSWORD env 缺失(凭据 env 必取形·勘A)")
if len(sys.argv) < 2 or sys.argv[1] not in ("D1", "D2", "D3", "D4", "D5"):
    raise SystemExit("用法: 377_cc7_dual_ui.py D1|D2|D3|D4|D5")

BASE = "http://localhost:8080"
PG = ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-t", "-A"]
LO, HI = 1073770000, 1073770999
OPA, OPB = "900375002", "900375003"
JIAQ = "jiaq"                       # DEFAULT_OPER aae011(api.js:10·auto-fire 载荷如实分记)
U_UNIT = 1073770010
G_AAA030 = 999999
T90A, T90B = 1073770020, 1073770021
T90_PUSH = 1073770011
YM = "209912"
YM_D = "2099-12-01"
MSG = "操作正在处理中，请勿重复提交"      # DedupGatewayFilter.kt:55 verbatim
DOMAIN = sys.argv[1]
ROLES = ("A", "B")
OPER_OF = {"D1": {"A": OPA, "B": OPB}, "D2": {"A": OPA, "B": OPB},
           "D3": {"A": None, "B": None}, "D4": {"A": OPA, "B": OPB},
           "D5": {"A": OPA, "B": OPA}}[DOMAIN]
SEQS = ["seq_tb91_atb910", "seq_tc90_atc900", "seq_tc93_atc930", "seq_tb93_atb930",
        "seq_tb90_atb903", "seq_ab01_aab00a", "seq_sys_baz001", "seq_sys_baz002",
        "seq_tc9w2_atc9w0", "seq_tc9w_atc9w0"]
EXP_DELTA = {"D1": {"seq_tb90_atb903": 0},
             "D2": {"seq_tb90_atb903": 2, "seq_tb91_atb910": 2, "seq_tb93_atb930": 2},
             "D3": {"seq_ab01_aab00a": 2},
             "D4": {"seq_sys_baz002": 2, "seq_tc9w2_atc9w0": 2},
             "D5": {}}[DOMAIN]
ROUNDS = 3          # D5b 重试轮数(同 375 C1 形)
FAILS = []
N = [0]

def psql(*stmts):
    r = subprocess.run(PG + ["-v", "ON_ERROR_STOP=1"] + sum([["-c", s] for s in stmts], []),
                       capture_output=True, text=True,
                       env={"PGPASSWORD": os.environ["PGPASSWORD"], "PATH": "/usr/bin:/bin"})
    if r.returncode != 0:
        raise SystemExit(f"PGERR(基础设施错·fail-fast): {r.stderr.strip()[:300]}")
    return r.stdout.strip()

def q(sql):
    return psql(sql)

def chk(tag, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {tag}" + (f" :: {detail}" if detail else ""))
    if not ok:
        FAILS.append(tag)

def sec(t):
    N[0] += 1
    print(f"\n──── {N[0]:02d} {t} ────")

# ───────────────────────── 子进程(每域每角色一个·独立 playwright) ─────────────────────────
def child(role, barrier, mq):
    out = {"role": role, "cap": [], "err": None, "dom": {}}
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            br = p.chromium.launch()
            ctx = br.new_context(viewport={"width": 1600, "height": 1000})
            pg = ctx.new_page()
            t_setup = time.time()

            def on_req(r):
                u = r.url
                if u.startswith(BASE) and any(k in u for k in ("/proc/", "/interaction/", "/wb/")):
                    try: body = r.post_data
                    except Exception: body = None
                    out["cap"].append({"url": u[len(BASE):], "method": r.method,
                                       "body": body, "ts": time.time()})
            pg.on("request", on_req)

            def toast_has(txt, timeout_ms=6000):
                try:
                    pg.locator(".el-message", has_text=txt).first.wait_for(
                        state="visible", timeout=timeout_ms)
                    return True
                except Exception:
                    return False

            def snap_msgs():
                try:
                    return pg.locator(".el-message").all_inner_texts()
                except Exception:
                    return []

            def switch_oper(oper):
                pg.locator(".el-header .el-select").click()
                pg.locator(".el-select-dropdown:visible .el-select-dropdown__item",
                           has_text=oper).first.click()
                pg.wait_for_timeout(300)

            def wait_btn_idle(pg_, btn, timeout_s=40):
                t0 = time.time()
                while time.time() - t0 < timeout_s:
                    if "is-loading" not in (btn.get_attribute("class") or ""):
                        return True
                    pg_.wait_for_timeout(200)
                return False

            dom = out["dom"]
            if DOMAIN in ("D1", "D5"):
                pg.goto(f"{BASE}/?tab=query&sub=na", wait_until="networkidle", timeout=30000)
                pg.wait_for_timeout(500)
                dom["auto_cap"] = [c for c in out["cap"]
                                   if "PRC_WARM_SUGGESTION" in c["url"] and c["method"] == "POST"]
                btn = pg.locator("#pane-na button", has_text="开 始 计 算").first
                if OPER_OF[role]:
                    switch_oper(OPER_OF[role])
            elif DOMAIN == "D2":
                pg.goto(f"{BASE}/?tab=approval&sub=tdaa", wait_until="networkidle", timeout=30000)
                switch_oper(OPER_OF[role])
                # 网格扫描点夹具行(先拉大页量加速·wb-pager sizes=10/20/50/100·选择器域=pane 内)
                try:
                    pg.locator("#pane-tdaa .el-pagination .el-select").first.click()
                    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item",
                               has_text="100").first.click()
                    pg.wait_for_timeout(600)
                except Exception:
                    pass
                target = str(T90A if role == "A" else T90B)
                picked = None
                for page_i in range(1, 31):
                    row = pg.locator("#pane-tdaa .el-table__row", has_text=target)
                    if row.count() >= 1:
                        row.first.click()
                        pg.wait_for_timeout(300)
                        picked = page_i
                        break
                    nxt = pg.locator("#pane-tdaa .el-pagination .btn-next")
                    if nxt.count() == 0 or nxt.get_attribute("disabled") is not None:
                        break
                    with pg.expect_response(lambda r: "tb90Store-Q" in r.url, timeout=15000):
                        nxt.click()
                    pg.wait_for_timeout(300)
                dom["picked_page"] = picked
                # 取材勘正(D2 run1 课): TB90COLS 表单九项无 atb900(其只在网格列)——pick 回填锚=atb903
                dom["form_atb903"] = pg.locator(
                    "#pane-tdaa .el-form-item", has_text="atb903").locator("input").input_value()
                # au 三输入(自由文本·:1168-1170)
                pg.locator("#pane-tdaa .el-form-item", has_text="审核类型").locator("input").fill("01")
                pg.locator("#pane-tdaa .el-form-item", has_text="审核标志").locator("input").fill("1")
                pg.locator("#pane-tdaa .el-form-item", has_text="审核内容").locator("input").fill(f"377-D2-{role}")
            elif DOMAIN == "D3":
                # 净发现(T2 勘正 T1): 页签名=azaa(approval.js:1033 el-tab-pane name="azaa")·
                # T1 申报件写「az 页签」系简称不精确=随段报勘正
                pg.goto(f"{BASE}/?tab=approval&sub=azaa", wait_until="networkidle", timeout=30000)
                dom["azaa_btn_count"] = pg.locator(
                    "#pane-azaa button", has_text="新增单位信息").count()
                try:
                    dom["pane_text"] = pg.locator("#pane-azaa").inner_text()[:150]
                except Exception:
                    dom["pane_text"] = "(pane 不可读)"
            elif DOMAIN == "D4":
                pg.goto(f"{BASE}/?tab=hz", wait_until="networkidle", timeout=30000)
                switch_oper(OPER_OF[role])
                # 险种→省医保(@change 清 rows=pushLocked 解锁·仅本域写键)
                pg.locator(".el-form-item", has_text="险种").locator(".el-select").click()
                pg.locator(".el-select-dropdown:visible .el-select-dropdown__item",
                           has_text="省医保").first.click()
                pg.wait_for_timeout(300)
                # 年月 209912(date-picker value-format=YYYYMM·D4 run1 课: 显示层 format=YYYY-MM
                # 须按显示形输入才解析(value-format 仅落模型·313 课「先查输入形制层」再现)
                ym_in = pg.locator(".el-form-item", has_text="年月").locator("input").first
                ym_in.click(); ym_in.fill("2099-12"); pg.keyboard.press("Enter")
                pg.wait_for_timeout(400)
                # 单位→夹具 1073770010 预377单元(filterable 下拉·选项 teleport=pg 根·327 课)
                pg.locator(".el-form-item", has_text="单位(可空)").locator(".el-select").click()
                pg.keyboard.type("预377单元")
                pg.locator(".el-select-dropdown:visible .el-select-dropdown__item",
                           has_text="预377单元").first.click()
                pg.wait_for_timeout(300)

            mq.put({"role": role, "phase": "ready", "dom": dom})

            if DOMAIN == "D1":
                barrier.wait()
                t_click = time.time()
                btn.click()
                ok_idle = wait_btn_idle(pg, btn)
                pg.wait_for_timeout(400)
                dom.update({"click_ts": t_click, "idle": ok_idle,
                            "msgs_after": snap_msgs()})
            elif DOMAIN == "D2":
                barrier.wait()
                t_click = time.time()
                pg.locator("#pane-tdaa button", has_text="提交到审核").first.click()
                ok_toast = toast_has("已提交到审核 (doCommit)", timeout_ms=15000)
                gone = False
                t0 = time.time()
                while time.time() - t0 < 6:   # loadTdaa 刷新在途轮询(行消失=atb90r='2' 过滤面)
                    if pg.locator("#pane-tdaa .el-table__row",
                                  has_text=str(T90A if role == "A" else T90B)).count() == 0:
                        gone = True
                        break
                    pg.wait_for_timeout(400)
                dom.update({"click_ts": t_click, "ok_toast": ok_toast,
                            "row_gone_after_refresh": gone,
                            "msgs_after": snap_msgs()})
            elif DOMAIN == "D3":
                barrier.wait()
                t_click = time.time()
                r = pg.evaluate(
                    "async () => { const t0 = performance.now();"
                    " const r = await fetch('/wb/azaa-next-aab00a');"
                    " return { status: r.status, body: await r.json(),"
                    " ms: Math.round(performance.now() - t0) }; }")
                pg.wait_for_timeout(300)
                dom.update({"click_ts": t_click, "fetch": r,
                            "msgs_after": snap_msgs()})
            elif DOMAIN == "D4":
                barrier.wait()
                t_click = time.time()
                pg.locator("button", has_text="生成名册并推送").first.click()
                # 取材勘正(D4 run2 课): 服务端 msg=「推送 N 人」verbatim(HzController :126/:156)·
                # 「已推送 N 人」仅 r.msg 缺席时前端 fallback(api 侧永远有 msg=不可达支)——
                # rp.log 渲染点=hz.js:376 <div class="kv">{{ rp.log }}>·run3 课: 静态说明 .kv
                # 亦含「推送」须 verbatim「推送 1 人」防 sloppy 锚(夹具恰 1 人)
                got_log = False
                log_txt = ""
                t0 = time.time()
                while time.time() - t0 < 25:
                    try:
                        lt = pg.locator(".page .kv", has_text="推送 1 人").first.inner_text()
                        if "推送 1 人" in lt:
                            got_log = True
                            log_txt = lt
                            break
                    except Exception:
                        pass
                    pg.wait_for_timeout(300)
                dom.update({"click_ts": t_click, "pushed_log": got_log,
                            "log_text": log_txt,
                            "page_text_tail": pg.locator(".page").first.inner_text()[-260:],
                            "msgs_after": snap_msgs()})
            elif DOMAIN == "D5":
                # 勘课(D5 run1 RC=124 死锁实锚): 首版齐步 wait 落在 if A 块内→A 独等#1
                # (B 永不加入)·B 独等#2(A 永不过#1)=双互锁 300s 击杀——Barrier 两角色
                # 到达数必须逐点对称, 条件支内放 wait=经典非对称死锁形
                barrier.wait()   # 齐步门(D5a 仅 A 实击·B 观望)
                if role == "A":   # D5a 同会话真实 dblclick(EP :loading 忙守卫竞争面)
                    t_dbl = time.time()
                    n_before = len([c for c in out["cap"] if "PRC_WARM_SUGGESTION" in c["url"]])
                    btn.dblclick()
                    pg.wait_for_timeout(1500)
                    n_after = len([c for c in out["cap"] if "PRC_WARM_SUGGESTION" in c["url"]])
                    dom["d5a"] = {"dbl_ts": t_dbl, "posts": n_after - n_before,
                                  "reject_toast": toast_has(MSG, timeout_ms=4000),
                                  "msgs": snap_msgs()}
                barrier.wait()
                # D5b 跨会话同操作员同载荷 Barrier 双击×ROUNDS 轮(键含操作员同值=CC-4 判定域同键)
                dom["d5b"] = []
                for rnd in range(1, ROUNDS + 1):
                    barrier.wait()
                    if not wait_btn_idle(pg, btn):
                        dom["d5b"].append({"rnd": rnd, "err": "busy 40s 未复位"})
                        barrier.wait()
                        continue
                    n_before = len([c for c in out["cap"] if "PRC_WARM_SUGGESTION" in c["url"]])
                    t_click = time.time()
                    btn.click()
                    pg.wait_for_timeout(1200)
                    n_after = len([c for c in out["cap"] if "PRC_WARM_SUGGESTION" in c["url"]])
                    rec = {"rnd": rnd, "click_ts": t_click, "posts": n_after - n_before,
                           "reject_toast": toast_has(MSG, timeout_ms=4000),
                           "msgs": snap_msgs()}
                    dom["d5b"].append(rec)
                    barrier.wait()
                barrier.wait()
                if role == "A":   # D5c 顺序双发双过(C2 UI 版·等第一完成再点第二)
                    dom["d5c"] = []
                    for i in (1, 2):
                        if not wait_btn_idle(pg, btn):
                            dom["d5c"].append({"i": i, "err": "busy 40s 未复位"})
                            continue
                        n_before = len([c for c in out["cap"] if "PRC_WARM_SUGGESTION" in c["url"]])
                        t_click = time.time()
                        btn.click()
                        wait_btn_idle(pg, btn)
                        pg.wait_for_timeout(400)
                        n_after = len([c for c in out["cap"] if "PRC_WARM_SUGGESTION" in c["url"]])
                        dom["d5c"].append({"i": i, "click_ts": t_click,
                                           "posts": n_after - n_before,
                                           "reject_toast": toast_has(MSG, timeout_ms=1500),
                                           "msgs": snap_msgs()})
            mq.put({"role": role, "phase": "done", "cap": out["cap"], "dom": dom,
                    "setup_ts": t_setup})
            br.close()
    except Exception as e:
        import traceback
        out["err"] = f"{e.__class__.__name__}: {e}\n{traceback.format_exc()[-600:]}"
        try:
            mq.put({"role": role, "phase": "error", "err": out["err"]})
        except Exception:
            pass

# ───────────────────────────────── 主程(__main__ 守卫=spawn 重导入不重跑·run1 课) ─────────────────────────────────
def main():
    global FAILS
    import urllib.request
    print(f"377_cc7_dual_ui {DOMAIN} run @ {datetime.datetime.now():%Y-%m-%d %T} "
          f"(app=8080·375 构建 app59 PID 57487)")
    with urllib.request.urlopen(BASE + "/proc", timeout=10) as _r:
        chk("preflight /proc registry 200(app 活性)", _r.status == 200, str(_r.status))

    AU0 = int(q("SELECT COALESCE(max(id),0) FROM wb_audit_log"))
    SEQ0 = {s: int(q(f"SELECT last_value FROM {s}")) for s in SEQS}
    print(f"S0 seq 基线(十序列·375 九+tb93): {json.dumps(SEQ0)}")

    sec("S0 重入自清 + 夹具(显式键域 107377xxxx·隔离月 209912)")
    psql(
        f"DELETE FROM tj016 WHERE aae011 IN ('{OPA}','{OPB}')",
        f"DELETE FROM sys_org_user_unit WHERE aae011 IN ('{OPA}','{OPB}')",
        f"DELETE FROM tb93 WHERE atb900 BETWEEN {LO} AND {HI}",
        f"DELETE FROM tc93 WHERE atb900 BETWEEN {LO} AND {HI}",
        f"DELETE FROM tb91 WHERE atb910 BETWEEN {LO} AND {HI} OR atb91z IN ({T90A},{T90B})",
        f"DELETE FROM tb90 WHERE atb900 BETWEEN {LO} AND {HI} OR aab001 BETWEEN {LO} AND {HI}",
        f"DELETE FROM tc9w2 WHERE aab001 BETWEEN {LO} AND {HI} OR aae002={YM}",
        f"DELETE FROM tc90 WHERE atc900 BETWEEN {LO} AND {HI} OR aab001 BETWEEN {LO} AND {HI}",
        f"DELETE FROM ab01 WHERE aab001 BETWEEN {LO} AND {HI}",
        f"INSERT INTO sys_org_user_unit (aae011, aae017) VALUES ('{OPA}','夹具377竞态探针甲')",
        f"INSERT INTO sys_org_user_unit (aae011, aae017) VALUES ('{OPB}','夹具377竞态探针乙')",
        f"INSERT INTO ab01 (aab001, aab004, aab00e, aaa030, aaa031) VALUES ({U_UNIT},'预377单元','预35',{G_AAA030},NULL)",
        f"INSERT INTO tc90 (atc900, atb930, aab001, aab004, aac001, atb900, aac003, aac002, aae011, atb90r, aae002, atc90c,"
        f" aaa402, aaa110, aaa100, aaa101, aaa111, aac004, aac005, aac006, aae00p, aae005, atc905)"
        f" VALUES ({T90_PUSH},1073770400,{U_UNIT},'预377单元',1073770411,1073770420,'预377探针','23671900100100104','{OPA}','3',{YM},'{YM_D}',"
        f" '1','2299','01','01','220102','1','01','1990-01-01','1','0431-8700000',100)",
        f"INSERT INTO tb90 (atb900, aab001, aab004, atb90r, atb90t, atb90p) VALUES"
        f" ({T90A},{U_UNIT},'预377单元','1','1','1'),({T90B},{U_UNIT},'预377单元','1','1','1')")
    print("S0: 夹具落库(ab01×1/tc90×1/tb90×2/用户×2)·重入自清先行·tb90 行带 aab004 故入 /units 下拉"
          "+atb90t='1'/atb90p='1' 故入 tdaa 网格过滤域")

    ctx = mp.get_context("spawn")
    barrier = ctx.Barrier(2)
    mq = ctx.Queue()
    procs, dones, err_seen = {}, {}, set()

    def start(role):
        p = ctx.Process(target=child, args=(role, barrier, mq))
        p.start()
        procs[role] = p

    def wait_msg(want, timeout_s=120):
        import queue as _q
        t0 = time.time()
        while time.time() - t0 < timeout_s:
            try:
                msg = mq.get(timeout=min(15, timeout_s))
            except _q.Empty:
                continue
            if msg.get("phase") == "error":
                err_seen.add(msg.get("role"))
                chk(f"子进程 {msg.get('role')} 异常(如实申报)", False, msg["err"][:400])
                return None
            if msg.get("phase") == want:
                return msg
            if msg.get("phase") == "ready":
                dones[msg["role"]] = msg   # 暂存(ready 早于 want 时)
        return None

    sec(f"{DOMAIN} 双会话(A 先就绪→B 起·auto-fire 串行避 CC-4 同键误撞)")
    start("A")
    m = wait_msg("ready")
    if m:
        dones["A"] = m
        start("B")
        m = wait_msg("ready")
        if m: dones["B"] = m
    # 只对已 ready 会话收 done(D2 run1 课: setup 炸的会话无 done·不再 300s 空等)
    n_ready = sum(1 for r in ROLES if r in dones and dones[r].get("phase") == "ready")
    for _ in range(n_ready):
        m = wait_msg("done", timeout_s=300)
        if m:
            dones[m["role"]] = m
    for role in ROLES:
        if role not in procs:
            continue
        procs[role].join(timeout=30)
        if procs[role].is_alive():
            procs[role].terminate()
            chk(f"{role} 进程退出(30s 超时强杀·如实申报)", False)

    dA, dB = dones.get("A", {}), dones.get("B", {})
    capA, capB = dA.get("cap", []), dB.get("cap", [])
    domA, domB = dA.get("dom", {}), dB.get("dom", {})

    def warm_posts(cap):
        return [c for c in cap if "PRC_WARM_SUGGESTION" in c["url"] and c["method"] == "POST"]

    # ── 域断言 ──
    if DOMAIN == "D1":
        sec("D1 四发谱系(2 auto jiaq + 2 Barrier 夹具·T0 相对)")
        for role, cap, dom in (("A", capA, domA), ("B", capB, domB)):
            wp = warm_posts(cap)
            autos = [c for c in wp if JIAQ in (c["body"] or "")]
            bar = [c for c in wp if OPER_OF[role] in (c["body"] or "")]
            chk(f"D1-{role} CAP 谱系=1 auto(jiaq)+1 Barrier(夹具) 如实分记",
                len(autos) == 1 and len(bar) == 1,
                f"auto={len(autos)} barrier={len(bar)} 全={len(wp)}")
            chk(f"D1-{role} Barrier 点击真实发射(CAP ts 在场)", len(bar) == 1 and bar[0]["ts"] > 0,
                f"ts={bar[0]['ts']:.3f}" if bar else "-")
        ids = q(f"SELECT aae011||'='||id FROM tj016 WHERE aae011 IN ('{OPA}','{OPB}') ORDER BY id").splitlines()
        chk("D1 tj016 双操作员各行 1 条且 id 互异(案R 面·T0 相对)", len(ids) == 2 and
            len(set(x.split("=")[1] for x in ids)) == 2, str(ids))
        golden = list(domA.get("msgs_after") or []) + list(domB.get("msgs_after") or [])
        chk("D1 golden 零外泄(两会话无 ORA-00001/失败 toast)",
            not any(("ORA-00001" in x or "失败" in x) for x in golden), str(golden[:4]))
        iv = None
        bA = [c["ts"] for c in warm_posts(capA) if OPER_OF["A"] in (c["body"] or "")]
        bB = [c["ts"] for c in warm_posts(capB) if OPER_OF["B"] in (c["body"] or "")]
        if bA and bB:
            iv = abs(bA[0] - bB[0])
        print(f"D1 发射间隔(CAP 本地)={iv if iv is None else f'{iv:.3f}s'}")

    elif DOMAIN == "D2":
        sec("D2 双提交 atb903 T0 连发(案A·UI 真点击)")
        for role, dom in (("A", domA), ("B", domB)):
            chk(f"D2-{role} 网格扫描点中夹具行(picked_page 在册)", dom.get("picked_page") is not None,
                f"page={dom.get('picked_page')} form.atb903={dom.get('form_atb903')!r}")
            chk(f"D2-{role} 提交成功 toast verbatim「已提交到审核 (doCommit)」",
                dom.get("ok_toast") is True, str(dom.get("msgs_after", [])[:3]))
            chk(f"D2-{role} 提交后网格行消失(atb90r='2' 过滤面·UI 证据)", dom.get("row_gone_after_refresh") is True)
        bodyA = [c for c in capA if "REQ-tdaa_cont-Commit" in c["url"] and c["method"] == "POST"]
        bodyB = [c for c in capB if "REQ-tdaa_cont-Commit" in c["url"] and c["method"] == "POST"]
        chk("D2 双会话各 1 发 Commit 且载荷互异(CC-4 键不撞面·atb900+aae036 异)",
            len(bodyA) == 1 and len(bodyB) == 1 and bodyA[0]["body"] != bodyB[0]["body"],
            f"A={len(bodyA)} B={len(bodyB)}")
        for role, op, cap in (("A", OPA, capA), ("B", OPB, capB)):
            b = [c for c in cap if "REQ-tdaa_cont-Commit" in c["url"] and c["method"] == "POST"]
            chk(f"D2-{role} 载荷操作员={op}(体含 aae011)", bool(b) and f'"{op}"' in (b[0]["body"] or ""))
        sfx = sorted(q(f"SELECT substring(atb903 from 7) FROM tb90 WHERE atb900 IN ({T90A},{T90B})"
                       f" AND atb903 IS NOT NULL").splitlines())
        e903 = sorted([f"{SEQ0['seq_tb90_atb903']+1:04d}", f"{SEQ0['seq_tb90_atb903']+2:04d}"])
        chk("D2 库态两行 atb903 后缀互异=T0 连发(+1/+2)", sfx == e903, f"{sfx} exp={e903}")
        chk("D2 tb90 提交态 atb90r='2' ×2(服务端强制面)", q(
            f"SELECT count(*) FROM tb90 WHERE atb900 IN ({T90A},{T90B}) AND atb90r='2'") == "2")
        tb91n = q(f"SELECT count(*) FROM tb91 WHERE atb91z IN ({T90A},{T90B}) AND atb912='2'")
        chk("D2 tb91 persist 新行 ×2(atb912='2'·UI 载荷无 atb910 走 persist 支)", tb91n == "2", tb91n)
        tb93n = q(f"SELECT count(*) FROM tb93 WHERE atb900 IN ({T90A},{T90B}) AND atb900_1=atb900 AND atb934='02'")
        chk("D2 tb93 各建一批 ×2(atb900_1=atb900·atb934='02' 忠实面)", tb93n == "2", tb93n)
        if bodyA and bodyB:
            print(f"D2 发射间隔(CAP 本地)={abs(bodyA[0]['ts'] - bodyB[0]['ts']):.3f}s")

    elif DOMAIN == "D3":
        sec("D3 门关净发现 + 浏览器上下文并发双 GET(调形如实标注)")
        for role, dom in (("A", domA), ("B", domB)):
            chk(f"D3-{role} 门关实锚:「新增单位信息」DOM 计数=0(azaaOn=false·单359 终裁)",
                dom.get("azaa_btn_count") == 0, f"count={dom.get('azaa_btn_count')} pane={dom.get('pane_text','')[:60]!r}")
        fA, fB = domA.get("fetch", {}), domB.get("fetch", {})
        v = [fA.get("body", {}).get("aab00a"), fB.get("body", {}).get("aab00a")]
        chk("D3 双 GET 均 200 且码非空", fA.get("status") == 200 and fB.get("status") == 200
            and v[0] and v[1], str(v))
        ea0 = sorted([str(SEQ0["seq_ab01_aab00a"] + 1), str(SEQ0["seq_ab01_aab00a"] + 2)])
        chk("D3 两码互异=T0 连发(+1/+2)", v[0] != v[1] and sorted(v) == ea0, f"{v} exp={ea0}")
        chk("D3 取号不落存(ab01 零写入·containment 照准面)", q(
            f"SELECT count(*) FROM ab01 WHERE aab00a IN ('{v[0]}','{v[1]}')") == "0")
        print(f"D3 fetch 耗时 A={fA.get('ms')}ms B={fB.get('ms')}ms(浏览器上下文·非按键点击=调形标注)")

    elif DOMAIN == "D4":
        sec("D4 双推送 baz001 锁串行化(裁4·UI 真点击)")
        for role, dom in (("A", domA), ("B", domB)):
            chk(f"D4-{role} 推送成功 rp.log「推送 1 人」verbatim", dom.get("pushed_log") is True,
                f"log={dom.get('log_text')!r} tail={(dom.get('page_text_tail') or '')[-80:]}".replace("\n", " "))
        for role, op, cap in (("A", OPA, capA), ("B", OPB, capB)):
            b = [c for c in cap if c["url"].endswith("/wb/hz/push") and c["method"] == "POST"]
            ok = False
            if b:
                try:
                    j = json.loads(b[0]["body"])
                    ok = (j.get("ym") == YM and j.get("kind") == "smedical"
                          and j.get("aab001") == U_UNIT and j.get("aae011") == op)
                except Exception:
                    ok = False
            chk(f"D4-{role} CAP 载荷 ym={YM}/kind=smedical/aab001={U_UNIT}/aae011={op}", ok,
                (b[0]["body"][:120] if b else "零 POST"))
        bzs = sorted(q(f"SELECT baz001 FROM tc9w2 WHERE aab001={U_UNIT} AND aae002={YM} "
                       f"AND atc9w1='1'").splitlines())
        chk("D4 组内两行 baz001=1/2 连续(锁串行化·修前同值面反转)", bzs == ["1", "2"], str(bzs))
        bx = sorted(q(f"SELECT baz002 FROM tc9w2 WHERE aab001={U_UNIT} AND aae002={YM}").splitlines())
        chk("D4 baz002 对照=序列互异保持", len(bx) == 2 and bx[0] != bx[1], str(bx))
        tA = [c["ts"] for c in capA if c["url"].endswith("/wb/hz/push") and c["method"] == "POST"]
        tB = [c["ts"] for c in capB if c["url"].endswith("/wb/hz/push") and c["method"] == "POST"]
        if tA and tB:
            print(f"D4 发射间隔(CAP 本地)={abs(tA[0] - tB[0]):.3f}s")

    elif DOMAIN == "D5":
        sec("D5 CC-4 三腿(a 同会话 dblclick/b 同操作员 Barrier×轮/c 顺序双发)")
        a = domA.get("d5a", {})
        print(f"D5a dblclick: posts={a.get('posts')} reject_toast={a.get('reject_toast')} msgs={a.get('msgs', [])[:3]}")
        if a.get("posts") == 2:
            chk("D5a 双击两发均在途窗→一放一拒(toast verbatim)", a.get("reject_toast") is True,
                str(a.get("msgs", [])[:3]))
        else:
            print("  D5a 单发(EP :loading 客户端忙守卫先吞第二击)=客户端防线实锚·如实记不硬凑"
                  "(拒面 toast 引 D5b 真链路+服务端 code=-30051 引 375 C1)")
        rej_toasts = 0
        for role, dom in (("A", domA), ("B", domB)):
            for rec in dom.get("d5b", []):
                if rec.get("reject_toast"):
                    rej_toasts += 1
                if rec.get("err"):
                    chk(f"D5b-{role} 轮{rec['rnd']} busy 复位", False, rec["err"])
        b_rounds = domA.get("d5b") or []
        chk("D5b 至少一轮一放一拒(toast verbatim 经 naTj catch 真链路可达)", rej_toasts >= 1,
            f"reject 轮次={rej_toasts}·A 轮记录={[(r.get('rnd'), r.get('posts'), r.get('reject_toast')) for r in b_rounds]}"
            f"·B 轮记录={[(r.get('rnd'), r.get('posts'), r.get('reject_toast')) for r in (domB.get('d5b') or [])]}")
        c = domA.get("d5c", [])
        c_posts = sum(r.get("posts", 0) for r in c if isinstance(r.get("posts"), int))
        c_rej = any(r.get("reject_toast") for r in c)
        chk("D5c 顺序双发双过(C2 UI 版·2 发零拒)", c_posts == 2 and not c_rej,
            f"posts={c_posts} reject={c_rej} recs={c}")
        tjn = q(f"SELECT count(*) FROM tj016 WHERE aae011='{OPA}'")
        chk("D5 胜者重建 tj016 在场(计算终态面)", int(tjn) >= 1, tjn)

    # ── S9 SWEEP + seq deltas + audit 对账(全域共用) ──
    sec("S9 SWEEP 九域全零(tb90/tb93 夹具行覆盖明示·指导方附裁④)+发号器/audit 分记")
    psql(
        f"DELETE FROM tj016 WHERE aae011 IN ('{OPA}','{OPB}')",
        f"DELETE FROM sys_org_user_unit WHERE aae011 IN ('{OPA}','{OPB}')",
        f"DELETE FROM tb93 WHERE atb900 BETWEEN {LO} AND {HI}",
        f"DELETE FROM tc93 WHERE atb900 BETWEEN {LO} AND {HI}",
        f"DELETE FROM tb91 WHERE atb910 BETWEEN {LO} AND {HI} OR atb91z IN ({T90A},{T90B})",
        f"DELETE FROM tb90 WHERE atb900 BETWEEN {LO} AND {HI} OR aab001 BETWEEN {LO} AND {HI}",
        f"DELETE FROM tc9w2 WHERE aab001 BETWEEN {LO} AND {HI} OR aae002={YM}",
        f"DELETE FROM tc90 WHERE atc900 BETWEEN {LO} AND {HI} OR aab001 BETWEEN {LO} AND {HI}",
        f"DELETE FROM ab01 WHERE aab001 BETWEEN {LO} AND {HI}")
    sweep = q(f"SELECT "
              f"(SELECT count(*) FROM tj016 WHERE aae011 IN ('{OPA}','{OPB}'))||'|'||"
              f"(SELECT count(*) FROM sys_org_user_unit WHERE aae011 IN ('{OPA}','{OPB}'))||'|'||"
              f"(SELECT count(*) FROM tb93 WHERE atb900 BETWEEN {LO} AND {HI})||'|'||"
              f"(SELECT count(*) FROM tc93 WHERE atb900 BETWEEN {LO} AND {HI})||'|'||"
              f"(SELECT count(*) FROM tb91 WHERE atb910 BETWEEN {LO} AND {HI} OR atb91z IN ({T90A},{T90B}))||'|'||"
              f"(SELECT count(*) FROM tb90 WHERE atb900 BETWEEN {LO} AND {HI})||'|'||"
              f"(SELECT count(*) FROM tc9w2 WHERE aab001 BETWEEN {LO} AND {HI} OR aae002={YM})||'|'||"
              f"(SELECT count(*) FROM tc90 WHERE atc900 BETWEEN {LO} AND {HI})||'|'||"
              f"(SELECT count(*) FROM ab01 WHERE aab001 BETWEEN {LO} AND {HI})")
    chk("S9-sweep 带扫九域全零(tb91 谓词含 atb91z 夹具子句=UI persist 新行覆盖·tb93 按 atb900 夹具键)", sweep == "0|0|0|0|0|0|0|0|0", sweep)
    SEQ1 = {s: int(q(f"SELECT last_value FROM {s}")) for s in SEQS}
    delta = {s: SEQ1[s] - SEQ0[s] for s in SEQS}
    print(f"S9-seq deltas: {json.dumps(delta)}(预期自耗面: {json.dumps(EXP_DELTA)}·其余零)")
    bad = {s: (delta[s], EXP_DELTA.get(s, 0)) for s in SEQS if delta[s] != EXP_DELTA.get(s, 0)}
    chk("S9-seq deltas 与预期自耗面恰等(如实分记·D2 额外耗 atb910/atb930=UI persist 支新增面)", not bad, str(bad))
    AU1 = int(q("SELECT COALESCE(max(id),0) FROM wb_audit_log"))
    # 375 D1 run2 课: /proc 写面 audit 行 aae011=NULL(AuditLog 不落操作员列·375 窗口查询从未引
    # aae011=本探针首版取材假设错已勘)——逐行打印 COALESCE NULL 安全(277 课族)
    rows = q(f"SELECT id||'|'||COALESCE(aae011,'-')||'|'||COALESCE(action,'-')||'|'||"
             f"COALESCE(aae036::text,'-') FROM wb_audit_log WHERE id>{AU0} ORDER BY id").splitlines()
    DR = q(f"SELECT count(*) FROM wb_audit_log WHERE id>{AU0} AND action='dedup:reject'")
    print(f"S9-audit: 留痕 +{AU1 - AU0}(逐行)·dedup:reject={DR}(留痕不清场恒行)")
    for r in rows:
        print(f"  audit: {r}")
    EXP_AUDIT = {"D1": 4, "D2": 2, "D3": 0, "D4": 2, "D5": None}[DOMAIN]
    if EXP_AUDIT is not None:
        chk(f"S9-audit 窗口={EXP_AUDIT} 行(逐行陈列在上)", AU1 - AU0 == EXP_AUDIT, f"{AU1 - AU0}")
    if DOMAIN == "D5":
        a = domA.get("d5a", {})
        c = domA.get("d5c", [])
        c_rej = any(r.get("reject_toast") for r in c)
        rej_toasts = sum(1 for dom in (domA, domB) for rec in dom.get("d5b", [])
                         if rec.get("reject_toast"))
        obs_rej = (1 if a.get("reject_toast") else 0) + rej_toasts + (1 if c_rej else 0)
        chk("S9-audit dedup:reject 与 UI 观测拒数恰等(C4 留痕对账)", int(DR) == obs_rej, f"DR={DR} obs={obs_rej}")
    else:
        chk("S9-audit dedup:reject=0(非 D5 域零拒)", DR == "0", DR)
    if DOMAIN == "D1" and len(rows) == 4:
        # 服务端发射间隔证(aae036·T1 申报件申报面): 窗口序=autoA→autoB→barA→barB——
        # 前 2 行(auto·串行 setup)间隔>1s, 后 2 行(Barrier 对)间隔<1s=同秒对齐实锚
        def _ts(r):
            from datetime import datetime as _dt
            s = r.split("|")[3]
            return _dt.fromisoformat(s).timestamp() if s != "-" else 0.0
        t0, t1, t2, t3 = (_ts(r) for r in rows)
        chk("S9-audit 服务端时戳谱系: auto 对串行(>1s)+Barrier 对同秒(<1s)",
            (t1 - t0) > 1.0 and (t3 - t2) < 1.0,
            f"auto 间隔={t1 - t0:.3f}s barrier 间隔={t3 - t2:.3f}s")

    print(f"\n══ CC7-{DOMAIN}: {'PASS' if not FAILS else 'FAIL=' + str(FAILS)} ══")
    sys.exit(1 if FAILS else 0)

if __name__ == "__main__":
    main()
