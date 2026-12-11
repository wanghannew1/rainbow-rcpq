#!/usr/bin/env python3
"""cmp70_380.py — .70 新旧两系统同数据源对比实测(380 波·只读面)
旧: http://172.16.0.70:8080/rcpq (东软 Tomcat·Oracle .60) 经 replay2.py 通道
新: http://172.16.0.70:18080    (彩虹 app·PG .70 同步镜像)
用法: cmp70_380.py discover   — 每件各打一炮, 打印双方原始回包(形状考据)
      cmp70_380.py battery    — 全电池+归一化对照
恒行: 只读 proc(GET_ATC90D 纯日期算术/PRC_计算险金=黄金先例/FUN_统计纯查询);
      旧侧零写(zero data mutation); 凭据不入库(登录已在 CLI 完成, 本脚本只读 cookie)。
"""
import json, os, sys, urllib.request, urllib.parse

os.environ.setdefault("PAGE_ROOT", "http://172.16.0.70:8080/rcpq")
os.environ.setdefault("COOKIE", "/home/ubuntu/github/rainbow-rcpq/work/cj_legacy_70.txt")
sys.path.insert(0, "/home/ubuntu/github/rainbow-rcpq/scripts/replay")
import replay2  # noqa: E402

NEW = "http://172.16.0.70:18080"

def old_proc(pro, para_in):
    st, txt = replay2.proc(pro, para_in)
    try:
        return st, json.loads(txt)
    except Exception:
        return st, txt[:800]

def new_proc(pro, body):
    req = urllib.request.Request(NEW + "/proc/" + urllib.parse.quote(pro),
        data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.status, json.loads(r.read().decode())

CASES = [
    # (proc, 旧 paraIn 位置数组, 新具名 body)
    ("PKG_RCPQ_HM.PRC_GET_ATC90D", ["2026-01-15"], {"prm_atc90c": "2026-01-15"}),
    ("PKG_人才派遣公共.PRC_计算险金", ["69880", "202611"], {"atc900": "69880", "aae002": "202611"}),
    ("PKG_RCPQ_TJ.FUN_工资表", ["38973", "202611"], {"prm_atb930": "38973", "prm_aae002": "202611"}),
    ("PKG_RCPQ_TJ.FUN_管理费分项明细汇总", ["202611"], {"prm_aae002": "202611"}),
]

def discover():
    for pro, pi, nb in CASES:
        print("=" * 20, pro)
        so, ro = old_proc(pro, pi)
        print("--- OLD", so, json.dumps(ro, ensure_ascii=False)[:1200] if not isinstance(ro, str) else ro)
        sn, rn = new_proc(pro, nb)
        print("--- NEW", sn, json.dumps(rn, ensure_ascii=False)[:1200])

if __name__ == "__main__":
    (discover if sys.argv[1:] and sys.argv[1] == "discover" else discover)()
