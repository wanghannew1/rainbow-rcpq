#!/usr/bin/env bash
# 351 批 seq_deltas 谱系实测(317 T6② 令形制·319-349 同款): 十二序列快照包住 standing gates
# (probe351/ui351 先行跑毕(351_probe_final run2/351_ui_final run3 各自 S0/S9 seq 快照自录=段级互恰:
#  probe351 run2 段=业务 11 seq 全零[W1-W3 全 UPDATE 零 INSERT·夹具显式 9e8 键零消耗]/audit_id_seq+3[3 POST 留痕]
#  ·ui351 run3 段=业务 seq 全零[批量 proc 对 atb911='27' 静默跳过零写]/audit+1[1 POST]
#  ·三重放段各自 log 自录: probe347 rerun(抬段后)=aab001+1/child_seq+2/audit+3·probe349=tc40+1/audit+5·probe345=ac0d+1/ac0b+1/audit+6)
# 序列集=345 canonical 十二件(=frame standing-gates 承载面·与 337-349 各批 frame 跨批可比;
#  本批净发现抬段两序列 seq_ab01_child_seq/seq_ac10_id(351 段=1e7·同步族地板回落实弹)
#  不在 frame 集内, 在 probe 段自录如实注记; 抬段=只进不退正向跳变发生在 frame T0 前)
cd /home/ubuntu/github/rainbow-rcpq
export PGPASSWORD=rcpq_dev
SEQS="seq_tb91_atb910 seq_tc90_list_ikey seq_tc90_atc900 seq_tc93_atc930 seq_tb99_atb990 wb_audit_log_id_seq seq_tb96_atb960 seq_tb97_atb970 seq_tb9a_atb9a0 seq_aa04_aaa040 seq_sys_baz001 seq_sys_baz002"

snap() {
  echo "== SNAP[$1] $(date '+%F %T')"
  for s in $SEQS; do
    v=$(psql -h localhost -U rcpq -d rainbow_rcpq -tAc "SELECT last_value FROM $s")
    echo "  $s=$v"
  done
}
snap T0_frame_start

echo "== GATE smoke_fee283 $(date '+%F %T')"
python3 scripts/smoke_fee283.py 2>&1 | tee work/ddcp351/351_smoke283_frame_run.log | tail -2
snap T1_after_smoke283

echo "== GATE e2e_business $(date '+%F %T')"
python3 scripts/e2e_business.py 2>&1 | tee work/ddcp351/351_e2eB_frame_run.log | tail -2
snap T2_after_e2e_business

echo "== GATE e2e_import_sys $(date '+%F %T')"
python3 scripts/e2e_import_sys.py 2>&1 | tee work/ddcp351/351_e2eI_frame_run.log | tail -2
snap T3_after_e2e_import_sys

echo "== GATE api_coverage $(date '+%F %T')"
python3 scripts/e2e_api_coverage.py 2>&1 | tee work/ddcp351/351_coverage_frame_run.log | tail -2
snap T4_after_api_coverage

echo "== LINEAGE-DONE"
sync
python3 - << 'EOF'
import re, pathlib
txt = pathlib.Path("work/ddcp351/351_seq_lineage.log").read_text()
snaps = {}
cur = None
for ln in txt.splitlines():
    m = re.match(r"== SNAP\[(\w+)\]", ln)
    if m:
        cur = m.group(1); snaps[cur] = {}
        continue
    m = re.match(r"\s+(\w+)=(\d+)$", ln)
    if m and cur:
        snaps[cur][m.group(1)] = int(m.group(2))
order = ["T0_frame_start", "T1_after_smoke283", "T2_after_e2e_business",
         "T3_after_e2e_import_sys", "T4_after_api_coverage"]
segs = list(zip(order, order[1:]))
for s in snaps:
    assert snaps[s], f"empty snap {s}"
print("\n== 段级 deltas(谱系逐点录) ==")
for a, b in segs:
    d = {k: snaps[b][k] - snaps[a][k] for k in snaps[a]}
    nz = {k: v for k, v in d.items() if v != 0}
    print(f"[{a} -> {b}] nonzero={nz if nz else '全零'}")
tot = {k: snaps["T4_after_api_coverage"][k] - snaps["T0_frame_start"][k] for k in snaps["T0_frame_start"]}
neg = {k: v for k, v in tot.items() if v < 0}
print(f"\n== frame 总账 {tot}")
print(f"== 只进不退(负增量)={neg if neg else 'PASS 零负'}")
EOF
