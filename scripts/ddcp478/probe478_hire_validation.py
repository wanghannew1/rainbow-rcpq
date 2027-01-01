#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe478_hire_validation.py — 单478 真存+校验语义探针(任务④): hire-batch 落行→PRC_员工导入校验。
红腿(--red)=病灶复拍: aaa402/407=是·两参保年月缺·aae002=当月 → 断三文案逐字(费用时限+医保空+公积金空)
  →cleanup 删行断残 0(校验拦不回滚 INSERT·清场面比 477 多一层·f9 提请注意)。
绿腿=修复态: 两参保年月=当月·aae002=下月(atc90r 不触·当月不跨年) → 校验 appCode=1+errMsg null
  →tc90_bp ace10a='3' 回读+aaa603/aaa503 落库值回读(验收⑤)→cleanup 残 0。提交 proc 零触(写正式表·净区铁律)。
用法: probe478_hire_validation.py [BASE] [RUN] [PGMODE local|ssh70] [--red]
跑法: python3 -u scripts/ddcp478/probe478_hire_validation.py http://localhost:8080 run1 local --red"""
import re, json, shlex, subprocess, sys
from datetime import date, timedelta
import requests

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
__import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
requests.post = bauth.brequests(BASE).post  # 单585 改④: 模块级重绑已登录 Session(调用形零变)
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "local"
RED = "--red" in sys.argv
FX_NAME = "单478探针夹具"
AAC002 = "110101199001150026"  # 18 位 GB11643 复核合法(6 地址+8 生日+3 顺序+1 校验·445 恒行)
AAE011 = "001"                # sys_org_user_unit 真行(校验 user 查询命中)

# 证号自验腿(探针自检·防夹具先炸)
_ws = [7,9,10,5,8,4,2,1,6,3,7,9,10,5,8,4,2]
assert '10X98765432'[sum(int(a)*w for a, w in zip(AAC002[:17], _ws)) % 11] == AAC002[17], "夹具证号校验位非法"

print(f"# BASE={BASE} run={RUN} pg={PGMODE} mode={'red' if RED else 'green'} fx={FX_NAME}")  # 532 恒行

today = date.today()
curYm = today.strftime("%Y%m")
nextYm = (date(today.year + (today.month == 12), today.month % 12 + 1, 1)).strftime("%Y%m")
fx = {
    "aac002": AAC002, "aac003": FX_NAME, "aae00p": "1-派遣",
    "atb930": 0, "atb900": 0, "aab001": 0,
    "atc90a": "1-固定期限", "atc90c": "2026-12-01", "atc90d": "2027-12-01",
    "atc905": "3000", "aae005": "13800138000",
    "atc90ax": "2030-12-31", "atc90b": "2026-12-01",
    "atb90a": "0", "atb90b": "0",
    "aaa402": "1", "aaa407": "1", "aaa110": "220100000000", "aaa120": "220100000000",
    "aaa302": "3000", "aaa303": "3000", "atb90s": "12:12",  # ATB90S aaa102=「单位:个人」比例对形
    "aae002": curYm if RED else nextYm,          # 红=当月(时限拦)·绿=下月(过)
    "aaa603": None if RED else curYm,            # 红=缺(病灶)·绿=当月
    "aaa503": None if RED else curYm,            # 红=缺(病灶)·绿=当月
    "aae011": AAE011,
}

NP, NF = 0, 0
def ok(name, cond, extra=""):
    global NP, NF
    if cond: NP += 1; print(f"  PASS {name}" + (f" | {extra}" if extra else ""))
    else: NF += 1; print(f"  FAIL {name}" + (f" | {extra}" if extra else ""))

def pg(q):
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

# 0. 夹具自清(残留防·上轮败跑残行): 清同证号历史探针行
pre = pg(f"SELECT count(*) FROM tc90_bp WHERE aac002='{AAC002}'")
if pre != "0":
    pg(f"DELETE FROM tc90_bp WHERE aac002='{AAC002}'")

# 1. 落行(红绿同链: 先落 tc90_bp 再跑校验)
try:
    resp = requests.post(BASE + "/wb/hire-batch", json=fx, timeout=120)
except Exception as e:
    print(f"  FAIL 落行异常 | {e}"); print(f"== SUMMARY PASS={NP} FAIL={NF + 1} =="); sys.exit(1)
ok("S1 落行 HTTP 200", resp.status_code == 200, f"got {resp.status_code} {resp.text[:80]}")
ace = None
try:
    ace = resp.json().get("ace100")
except Exception:
    pass
ok("S2 ace100 回", ace is not None)

if ace is None:
    print(f"== SUMMARY PASS={NP} FAIL={NF + 1} =="); sys.exit(1)

# 2. 校验 proc
try:
    v = requests.post(BASE + "/proc/PKG_%E6%B4%BE%E9%81%A3%E6%89%B9%E9%87%8F%E5%AF%BC%E5%85%A5.PRC_%E5%91%98%E5%B7%A5%E5%AF%BC%E5%85%A5%E6%A0%A1%E9%AA%8C",
                      json={"ace100": str(ace), "aae011": AAE011}, timeout=120).json()
except Exception as e:
    v = {"appCode": -999, "errMsg": f"请求异常 {e}"}
msg = str(v.get("errMsg") or "")
# 拒因在 tc90_bp.ace10b(校验 mark 列·errMsg 顶层=汇总串·hire.js 走 /wb/batch rows 同源)
msg += "|" + pg(f"SELECT coalesce(ace10b,'') FROM tc90_bp WHERE ace100={ace}")

if RED:
    # R1 硬断言(单480 勘微: 479 修后 aa95 定点 220100→17·两端收敛·记录态转正):
    # 断文案 hit=True·extra=服务端实际取值回显(探针 PG 直查与服务端查式同串定点行)
    r1hit = "已超过办理时限，【费用开始年月】不能录入为当月，可以设置为下月" in msg
    a951_live = pg("SELECT aaa951 FROM aa95 WHERE aaa952='1' AND aaa100='220100000000'")
    ok("R1 费用时限文案(硬断言·单480)", r1hit, f"day={today.day} vs a951(服务端定点直拍)={a951_live!r}")
    ok("R2 医保参保年月不能为空", "【医保参保年月】不能为空" in msg, msg[:300])
    ok("R3 公积金参保年月不能为空", "【公积金参保年月】不能为空" in msg, msg[:300])
else:
    ok("G1 校验 appCode=1", str(v.get("appCode")) == "1", json.dumps(v, ensure_ascii=False)[:160])
    ok("G2 零拒 errMsg(0 条不符合+无「不能为空」)", "0】条数据不符合要求" in msg and "不能为空" not in msg, msg[:200])
    row = pg(f"SELECT ace10a, aaa603, aaa503, aae002 FROM tc90_bp WHERE ace100={ace}")
    ok("G3 行在+ace10a=3(通过态回写)", row.startswith("3|"), f"row={row!r}")
    if row:
        parts = row.split("|")
        ok("G4 aaa603 落库值=当月", parts[1] == curYm, f"aaa603={parts[1]!r}")
        ok("G5 aaa503 落库值=当月", parts[2] == curYm, f"aaa503={parts[2]!r}")

# 3. cleanup(f9 提请注意层: 校验拒行也在·WHERE ace100 精准删+残 0)
d = pg(f"DELETE FROM tc90_bp WHERE ace100={ace}")
n = pg(f"SELECT count(*) FROM tc90_bp WHERE ace100={ace}")
ok("Z1 cleanup 残 0", n == "0", f"deleted={d!r} residual={n}")

print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
