#!/usr/bin/env bash
# 375 批 seq_deltas 谱系实测(371 形制承袭·波 CC-Ⅲ): 十四序列快照包住 standing gates
# (smoke283/e2eB/e2eI/coverage 四 gate 串行·段级 deltas 逐点录·只进不退·FLOOR-HEALTH 352 裁④成规)
# 本批 SEQS=371 十二 + 375 新两件(裁1案A: seq_tb90_atb903 激活/seq_ab01_aab00a 新建·回执 376 T1 必附项①)。
# 本批产品面自耗已先行单跑自录(cc3_post_race375 run2: atb903+2/aab00a+4/baz002+2/tc9w2+2·
# 375_cc3_post_race_run2.log 在案)·本 shell 段=纯 gate 自耗面(与 371 同形)。
# 新两件地板断言已随 FLOOR-HEALTH CUSTOM 扩册(375_floor_health.log 20/20 在案)。
# log 禁覆盖恒行(375 立制): 本件=375_seq_lineage.log 首拍·复拍须带 run 后缀新文件。
cd /home/ubuntu/github/rainbow-rcpq
: "${PGPASSWORD:?PGPASSWORD env 必取形(勘A·缺失即拒)}"
SEQS="seq_tb91_atb910 seq_tc90_list_ikey seq_tc90_atc900 seq_tc93_atc930 seq_tb99_atb990 wb_audit_log_id_seq seq_tb96_atb960 seq_tb97_atb970 seq_tb9a_atb9a0 seq_aa04_aaa040 seq_sys_baz001 seq_sys_baz002 seq_tb90_atb903 seq_ab01_aab00a"
OUT=work/ddcp375/375_seq_lineage.log

snap() {
  echo "== SNAP[$1] $(date '+%F %T')" | tee -a "$OUT"
  for s in $SEQS; do
    v=$(psql -h localhost -U rcpq -d rainbow_rcpq -tAc "SELECT last_value FROM $s")
    echo "  $s=$v" | tee -a "$OUT"
  done
}

: > "$OUT"
snap T0_frame_start

echo "== GATE smoke_fee283 $(date '+%F %T')" | tee -a "$OUT"
python3 scripts/smoke_fee283.py 2>&1 | tee work/ddcp375/375_smoke283_frame_run.log | tail -2
echo "SMOKE_RC=${PIPESTATUS[0]}" | tee -a "$OUT"
snap T1_after_smoke283

echo "== GATE e2e_business $(date '+%F %T')" | tee -a "$OUT"
python3 scripts/e2e_business.py 2>&1 | tee work/ddcp375/375_e2eB_frame_run.log | tail -2
echo "E2EB_RC=${PIPESTATUS[0]}" | tee -a "$OUT"
snap T2_after_e2e_business

echo "== GATE e2e_import_sys $(date '+%F %T')" | tee -a "$OUT"
python3 scripts/e2e_import_sys.py 2>&1 | tee work/ddcp375/375_e2eI_frame_run.log | tail -2
echo "E2EI_RC=${PIPESTATUS[0]}" | tee -a "$OUT"
snap T3_after_e2e_import_sys

echo "== GATE api_coverage $(date '+%F %T')" | tee -a "$OUT"
python3 scripts/e2e_api_coverage.py 2>&1 | tee work/ddcp375/375_coverage_frame_run.log | tail -2
echo "COV_RC=${PIPESTATUS[0]}" | tee -a "$OUT"
snap T4_after_api_coverage

echo "== FLOOR-HEALTH(352 裁④ 成规随批·CUSTOM 16+2+2 已扩册)" | tee -a "$OUT"
python3 scripts/ddcp353/floor_health353.py work/ddcp375/375_floor_health_lineage.log 2>&1 | tee -a "$OUT" | tail -3
grep -c "\[PASS\]" work/ddcp375/375_floor_health_lineage.log | awk '{print "FLOOR PASS="$1}' | tee -a "$OUT"

echo "== LINEAGE-DONE" | tee -a "$OUT"
python3 - << 'EOF'
import re, pathlib
txt = pathlib.Path("work/ddcp375/375_seq_lineage.log").read_text()
snaps, cur = {}, None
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
for s in order:
    assert snaps.get(s), f"empty snap {s}"
print("\n== 段级 deltas(谱系逐点录·375 批=gate 自耗面·产品面自耗已先行单跑自录 post_race_run2·与 371 同形)")
for a, b in zip(order, order[1:]):
    d = {k: snaps[b][k] - snaps[a][k] for k in snaps[a]}
    nz = {k: v for k, v in d.items() if v != 0}
    print(f"[{a} -> {b}] nonzero={nz if nz else '全零'}")
tot = {k: snaps[order[-1]][k] - snaps[order[0]][k] for k in snaps[order[0]]}
neg = {k: v for k, v in tot.items() if v < 0}
print(f"\n== frame 总账 {tot}")
print(f"== 只进不退(负增量)={'FAIL ' + str(neg) if neg else 'PASS 零负'}")
EOF
sync
