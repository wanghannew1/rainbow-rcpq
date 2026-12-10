#!/usr/bin/env bash
# 347 批 seq_deltas 谱系实测(317 T6② 令形制·319-345 同款): 十二序列快照包住 standing gates
# (probe347/ui347 先行跑毕(347_probe_run6/347_ui_run4 各自 S0/S9 seq 快照自录=段级互恰: probe 段=seq_ab01_aab001+1/seq_ab01_child_seq+2/audit+3[proc+proc+interaction])
#  ui 段=aab001+1/child_seq+2/audit+2·三重放段各自 log 自录)·后standing gates
#  (原注: probe345/ui345/三重放已在 T4 先行跑毕, 各自 log 内 S0/S9 序列快照自录=段级互恰:
#  probe345 run3 段=seq_ac0d_aac0d0+1/seq_ac0b_aac0b0+1/audit+6[五写腿+1 control·弹窗腿
#  服务端发号 1e7 地板=净发现④活钉]/ac01+tc90 零消耗·ui345 run6 段=ac0d+1/audit+2
#  [E6+jybj 各 1 POST·aae011=␀ 如实=UI body 无 aae011]·三重放段各自 log 自录)
# 序列集=345 canonical 十二件(=frame standing-gates 承载面·本批新入册 seq_ac0d_aac0d0/
#  seq_ac0b_aac0b0 在 probe/ui 段自录如实注记)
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
python3 scripts/smoke_fee283.py 2>&1 | tee work/ddcp347/347_smoke283_frame_run.log | tail -2
snap T1_after_smoke283

echo "== GATE e2e_business $(date '+%F %T')"
python3 scripts/e2e_business.py 2>&1 | tee work/ddcp347/347_e2eB_frame_run.log | tail -2
snap T2_after_e2e_business

echo "== GATE e2e_import_sys $(date '+%F %T')"
python3 scripts/e2e_import_sys.py 2>&1 | tee work/ddcp347/347_e2eI_frame_run.log | tail -2
snap T3_after_e2e_import_sys

echo "== GATE api_coverage $(date '+%F %T')"
python3 scripts/e2e_api_coverage.py 2>&1 | tee work/ddcp347/347_coverage_frame_run.log | tail -2
snap T4_after_api_coverage

echo "== LINEAGE-DONE"
sync
python3 - << 'EOF'
import re, pathlib
txt = pathlib.Path("work/ddcp347/347_seq_lineage.log").read_text()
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
