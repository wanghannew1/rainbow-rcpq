#!/usr/bin/env python3
# 单581 验收③甲法: 登录→31 分钟零请求静置→/auth/session 仍 auth:true
# (旧 30min 形必已过期=正断; 单位写错 60s 者此腿 1 分钟即红)。
# 用法: RCPQ575_PW=... python3 leg31_581.py [BASE] [RUN]
import sys, time, json, requests
from datetime import datetime

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "r1"
PW = __import__("os").environ.get("RCPQ575_PW") or ""
if not PW:
    print("FATAL: env RCPQ575_PW 未设"); sys.exit(3)

t0 = datetime.now()
s = requests.Session()
r = s.post(BASE + "/auth/login", json={"username": "jiaq", "password": PW}, timeout=20)
# 勘形: /auth/login 成功响应={account,aae019,loginAt,roles,pages} 无 auth 键(auth 仅 /auth/session 形)
acct = (r.json() or {}).get("account") if r.status_code == 200 else None
print(f"T0={t0:%H:%M:%S} login http={r.status_code} account={acct}")
if r.status_code != 200 or acct != "jiaq":
    print("FATAL: T0 登录失败"); sys.exit(2)

IDLE_SEC = 31 * 60 + 30   # 31.5 min > 旧 30min 形(必红) 且 < 60m(必绿)
time.sleep(IDLE_SEC)

t1 = datetime.now()
r1 = s.get(BASE + "/auth/session", timeout=20)
b1 = r1.json()
r2 = s.get(BASE + "/auth/me", timeout=20)
ok = r1.status_code == 200 and b1.get("auth") is True and r2.status_code == 200
print(f"T1={t1:%H:%M:%S} idle={IDLE_SEC}s session http={r1.status_code} auth={b1.get('auth')} me={r2.status_code}")
print("LEG31 " + ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
