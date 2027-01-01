#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe477_hire_batch.py — 单477 真存腿探针(任务②): POST /wb/hire-batch 净区夹具真存一单。
恒行: log 首行 BASE 回显; 净区键域(ace100=seq_ce10_ace100 发号·1e7 段); cleanup 物理删夹具行断残 0。
断言: 200+ace100 回+tc90_bp 行落+aae036 非空+值形正则 ^\\d{4}-\\d{2}-\\d{2} \\d{2}:\\d{2}:\\d{2}\\.\\d{3}$(单477 裁② 旧形机证腿)。
--red 模式=病灶态取证(修前腿红): 断 400+appCode -30004·INSERT 未执行零行落。
用法: probe477_hire_batch.py [BASE] [RUN] [PGMODE local|ssh70] [--red]
  PGMODE local|ssh70 = PG 断言通道(本地 psql 直连 / ssh vodserver@172.16.0.70 psql)
跑法(shell 侧勿加 timeout 包裹·477 恒行): python3 -u scripts/ddcp477/probe477_hire_batch.py
  http://localhost:8080 run1 local 2>&1 | tee work/ddcp477/probe477_local_r1.log"""
import re, json, shlex, subprocess, sys
import requests

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
__import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
requests.post = bauth.brequests(BASE).post  # 单585 改④: 模块级重绑已登录 Session(调用形零变)
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "local"
RED = "--red" in sys.argv
FX_NAME = "单477探针夹具"

print(f"# BASE={BASE} run={RUN} pg={PGMODE} mode={'red' if RED else 'green'} fx={FX_NAME}")  # 532 恒行: 首行解析回显

NP, NF = 0, 0
def ok(name, cond, extra=""):
    global NP, NF
    if cond: NP += 1; print(f"  PASS {name}" + (f" | {extra}" if extra else ""))
    else: NF += 1; print(f"  FAIL {name}" + (f" | {extra}" if extra else ""))

def pg(q):
    """PG 断言通道: local 直连 / ssh70 远端单 argv+shlex.quote(455 课恒形)。"""
    if PGMODE == "ssh70":
        r = subprocess.run(["ssh", "vodserver@172.16.0.70",
            "PGPASSWORD=rcpq_dev psql -X -A -F'|' -t -h localhost -U rcpq -d rainbow_rcpq -c " + shlex.quote(q)],
            capture_output=True, text=True, timeout=60)
    else:
        env = {"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"}
        r = subprocess.run(["psql", "-X", "-A", "-F|", "-t", "-h", "localhost",
                            "-U", "rcpq", "-d", "rainbow_rcpq", "-c", q],
                           capture_output=True, text=True, timeout=60, env=env)
    return r.stdout.strip()

# 最小夹具: 只含 HireRow 14 非可空字段(其余可空 null·值形过 ?::numeric 绑定臂·列宽全 varchar(100))
body = {"aac002": "110101199001010011", "aac003": FX_NAME, "aae00p": "1",
        "atb930": 0, "atb900": 0, "aab001": 0,
        "atc90a": "1", "atc90c": "1", "atc905": "1", "aae002": "202612",
        "aae005": "1", "atc90ax": "1", "atc90b": "1", "atb90a": "0"}
try:
    resp = requests.post(BASE + "/wb/hire-batch", json=body, timeout=120)
except Exception as e:
    print(f"  FAIL 请求异常 | {e}"); print(f"== SUMMARY PASS={NP} FAIL={NF + 1} =="); sys.exit(1)

if RED:
    ok("R1 修前红腿 HTTP 400", resp.status_code == 400, f"got {resp.status_code}")
    try:
        j = resp.json()
        # 网关信封: {"error":"数据库数据失配: 栏位索引...56,栏位数:55","code":-30004}(code 顶层·477 red2 实拍)
        code = j.get("code")
        msg = str(j.get("error", ""))
        ok("R2 病灶信封 -30004", str(code) == "-30004", json.dumps(j, ensure_ascii=False)[:160])
        ok("R2b 绑定越界话术 56/55", "56" in msg and "55" in msg, msg[:80])
    except Exception as e:
        ok("R2 病灶信封 -30004", False, f"json 解析失败 {e}")
    n = pg(f"SELECT count(*) FROM tc90_bp WHERE aac003='{FX_NAME}'")
    ok("R3 修前零行落(INSERT 未执行)", n == "0", f"rows={n}")
else:
    ok("G1 绿腿 HTTP 200", resp.status_code == 200, f"got {resp.status_code}")
    ace = None
    try:
        j = resp.json()
        ace = j.get("ace100")
        ok("G2 ace100 回", ace is not None, json.dumps(j, ensure_ascii=False)[:120])
    except Exception as e:
        ok("G2 ace100 回", False, f"json 解析失败 {e}")
    if ace is not None:
        row = pg(f"SELECT aac003, aae036, aae036 IS NOT NULL FROM tc90_bp WHERE ace100={ace}")
        ok("G3 tc90_bp 行落", bool(row), f"row={row!r}")
        if row:
            parts = row.split("|")
            ok("G4 aae036 非空", parts[1] not in ("", "f"), f"aae036={parts[1]!r}")
            ok("G5 aae036 值形=旧 Java 格式(裁②机证腿)",
               bool(re.fullmatch(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\.\d{3}", parts[1])), f"aae036={parts[1]!r}")
        d = pg(f"DELETE FROM tc90_bp WHERE ace100={ace}")
        n = pg(f"SELECT count(*) FROM tc90_bp WHERE ace100={ace}")
        ok("G6 cleanup 残 0", n == "0", f"deleted={d!r} residual={n}")

print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
