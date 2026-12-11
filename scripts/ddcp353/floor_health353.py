# -*- coding: utf-8 -*-
"""floor_health353.py — 353 批地板健康断言复拍(352 裁④ 成规·抬段后复绿档)
(首拍 353_seq_lineage.log FLOOR-HEALTH 段 FAIL 实锚=seq_tc90_list_ikey 净发现;
 本件=抬段后复拍·独立 log=复绿档·首拍 FAIL 史行保留勿删)
用法: python3 scripts/ddcp353/floor_health353.py [out.log]
"""
import subprocess, sys, datetime
from decimal import Decimal

def num(v):
    # numeric 列尾零归一(255 课 num() 族: '3519.0000000000'→3519)
    d = Decimal(v)
    return int(d) if d == d.to_integral_value() else d

MAP = {
    "seq_tb91_atb910": "tb91.atb910", "seq_tc90_list_ikey": "tc90_list.ikey",
    "seq_tc90_atc900": "tc90.atc900", "seq_tc93_atc930": "tc93.atc930",
    "seq_tb99_atb990": "tb99.atb990", "wb_audit_log_id_seq": "wb_audit_log.id",
    "seq_tb96_atb960": "tb96.atb960", "seq_tb97_atb970": "tb97.atb970",
    "seq_tb9a_atb9a0": "tb9a.atb9a0", "seq_aa04_aaa040": "aa04.aaa040",
    "seq_ab01_aab001": "ab01.aab001", "seq_ab01_child_seq": "ab01_child.seq",
    "seq_ac10_id": "ac10.id", "seq_tc40_atc400": "tc40.atc400",
    "seq_ac0d_aac0d0": "ac0d.aac0d0", "seq_ac0b_aac0b0": "ac0b.aac0b0",
}
SHARED = {  # 共享发号器(多表无单一挂靠)·对照=seq_offset.sql 考据点名主表
    "seq_sys_baz001": ["ac01.baz001", "aa73.baz001"],
    "seq_sys_baz002": ["tc9w.baz002"],
}
CUSTOM = {  # 375 批新两件(裁1案A·354 裁④ FLOOR_MAP 16+2→16+2+2·单372 候裁兑现):
    # 挂靠列=复合形(月段前缀+尾段/定长串)·地板=尾段数值域 max·单列挂靠 max(col) 形装不下
    # →自定义地板查询(判据同: 发号器 next 必须 > 既有业务值地板=只进不退)
    "seq_tb90_atb903": ("tb90.atb903 尾4段(月段前缀 yyyyMM)",
        "SELECT coalesce(max(substring(atb903 from 7)::numeric),0) FROM tb90 WHERE substring(atb903 from 7) ~ '^[0-9]+$'"),
    "seq_ab01_aab00a": ("ab01.aab00a 8位纯数域",
        "SELECT coalesce(max(aab00a::numeric),0) FROM ab01 WHERE aab00a ~ '^[0-9]{8}$'"),
}

def psql(sql):
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq",
                        "-t", "-A", "-c", sql], capture_output=True, text=True,
                       env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    if r.returncode != 0:
        raise RuntimeError(f"psql fail: {r.stderr.strip()[:200]}")
    return r.stdout.strip()

out = [f"== FLOOR-HEALTH 复拍(抬段后·净发现处置复绿档·拍于 {datetime.datetime.now():%F %T})"]
npass = nfail = 0
for s in list(MAP) + list(SHARED) + list(CUSTOM):
    lv = num(psql(f"SELECT last_value FROM {s}"))
    ic = psql(f"SELECT is_called FROM {s}")
    nxt = lv + (1 if ic == "t" else 0)
    if s in CUSTOM:
        tag, fsql = CUSTOM[s]
        mxs = [(tag, num(psql(fsql)))]
    else:
        refs = [MAP[s]] if s in MAP else SHARED[s]
        mxs = []
        for ref in refs:
            tbl, col = ref.split(".")
            mxs.append((ref, num(psql(f"SELECT coalesce(max({col}),0) FROM {tbl}"))))
    mx = max(v for _, v in mxs)
    detail = "/".join(f"{r}={v}" for r, v in mxs)
    tag = "CUSTOM复合挂靠(375裁1案A)" if s in CUSTOM else ("共享发号器多表面" if s in SHARED else "单列挂靠")
    if nxt > mx:
        npass += 1
        out.append(f"  [PASS] {s} last_value={lv} next={nxt} :: [{tag}] {detail}")
    else:
        nfail += 1
        out.append(f"  [FAIL] {s} last_value={lv} next={nxt} :: [{tag}] {detail}")
out.append(f"== FLOOR-RERUN-DONE PASS={npass} FAIL={nfail}")
text = "\n".join(out)
print(text)
path = sys.argv[1] if len(sys.argv) > 1 else "work/ddcp353/353_floor_health_rerun.log"
open(path, "w", encoding="utf-8").write(text + "\n")
sys.exit(1 if nfail else 0)
