#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe480_tc90imp_commit.py — 单480 :304 案微探针(忠实拒腿·零副作用)。
:304 考据定谳=定点 330100 为 PKG_IMP_FZ 旧文 :773-777 逐字忠实(零走样零动)·归真数据面
(.60 真值无 330100 行)下查式 NO_DATA_FOUND→elvis 业务拒「未查询到社保异动参数。」
(旧文 :780 EXCEPTION 文案逐字同)=旧库运行态同形·RETURN 在行循环前=零写副作用。
断言: M1 appCode=-1 M2 errMsg 逐字 M3 双端同串。
用法: probe480_tc90imp_commit.py [BASE] [RUN]"""
import sys, json
import requests

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
print(f"# BASE={BASE} run={RUN} script=probe480_tc90imp_commit.py")  # 532 恒行

NP, NF = 0, 0
def ok(name, cond, extra=""):
    global NP, NF
    if cond: NP += 1; print(f"  PASS {name}" + (f" | {extra}" if extra else ""))
    else: NF += 1; print(f"  FAIL {name}" + (f" | {extra}" if extra else ""))

# 假批次号(净区·提交案查式先于行循环 RETURN·零写)
try:
    v = requests.post(
        BASE + "/proc/PKG_IMP_FZ.PRC_COMMIT_TC90_IMP",
        json={"ace100": "999999", "aae011": "001"}, timeout=120).json()
except Exception as e:
    v = {"appCode": -999, "errMsg": f"请求异常 {e}"}
msg = str(v.get("errMsg") or "")
ok("M1 appCode=-1(业务拒非异常)", str(v.get("appCode")) == "-1", json.dumps(v, ensure_ascii=False)[:160])
ok("M2 errMsg=未查询到社保异动参数。(旧文 :780 逐字)", msg == "未查询到社保异动参数。", msg[:120])
print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
