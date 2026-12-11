#!/usr/bin/env bash
# 377 批 seq_deltas 谱系实测(345/367/371/375 形制·CC-Ⅳ 终波): 十六序列快照包住 standing gates
# (smoke283/e2eB/e2eI/coverage 四 gate 串行·段级 deltas 逐点录·只进不退·FLOOR-HEALTH 352 裁④成规)
# 371 十二序列 + 375 批新增四件(seq_tb90_atb903/seq_ab01_aab00a/seq_tc9w2_atc9w0/seq_tc9w_atc9w0
#   =CC-3 发号域收口两序列+hz 域两对照序列)。
# 本批写面=CC-7 五域双会话探针(已先行单跑·各自 S0 基线+S9 deltas 在各域 log 内自录)·
#   本 shell 段纯 gate 自耗面·与五域 log 谱系互恰(316 签收②口径)。
cd /home/ubuntu/github/rainbow-rcpq
export PGPASSWORD=rcpq_dev
SEQS="seq_tb91_atb910 seq_tc90_list_ikey seq_tc90_atc900 seq_tc93_atc930 seq_tb99_atb990 wb_audit_log_id_seq seq_tb96_atb960 seq_tb97_atb970 seq_tb9a_atb9a0 seq_aa04_aaa040 seq_sys_baz001 seq_sys_baz002 seq_tb90_atb903 seq_ab01_aab00a seq_tc9w2_atc9w0 seq_tc9w_atc9w0"
OUT=work/ddcp377/377_seq_lineage.log

snap() {
  echo "== SNAP[$1] $(date '+%F %T')" | tee -a "$OUT"
  for s in $SEQS; do
    v=$(psql -h localhost -U rcpq -d rainbow_rcpq -tAc "SELECT last_value FROM $s")
    echo "  $s=$v" | tee -a "$OUT"
  done
}

test -e "$OUT" && { echo "EXISTS-ABORT: $OUT 已存在(run log 禁覆盖)"; exit 1; }
snap T0_frame_start

echo "== GATE smoke_fee283 $(date '+%F %T')" | tee -a "$OUT"
python3 scripts/smoke_fee283.py 2>&1 | tee work/ddcp377/377_smoke283_frame_run.log | tail -2
echo "SMOKE_RC=${PIPESTATUS[0]}" | tee -a "$OUT"
snap T1_after_smoke283

echo "== GATE e2e_business $(date '+%F %T')" | tee -a "$OUT"
python3 scripts/e2e_business.py 2>&1 | tee work/ddcp377/377_e2eB_frame_run.log | tail -2
echo "E2EB_RC=${PIPESTATUS[0]}" | tee -a "$OUT"
snap T2_after_e2e_business

echo "== GATE e2e_import_sys $(date '+%F %T')" | tee -a "$OUT"
python3 scripts/e2e_import_sys.py 2>&1 | tee work/ddcp377/377_e2eI_frame_run.log | tail -2
echo "E2EI_RC=${PIPESTATUS[0]}" | tee -a "$OUT"
snap T3_after_e2e_import_sys

echo "== GATE api_coverage $(date '+%F %T')" | tee -a "$OUT"
python3 scripts/e2e_api_coverage.py 2>&1 | tee work/ddcp377/377_coverage_frame_run.log | tail -2
echo "COV_RC=${PIPESTATUS[0]}" | tee -a "$OUT"
snap T4_after_api_coverage

echo "== FLOOR-HEALTH(352 裁④ 成规随批)" | tee -a "$OUT"
python3 scripts/ddcp353/floor_health353.py work/ddcp377/377_floor_health.log 2>&1 | tee -a "$OUT" | tail -3
grep -c "\[PASS\]" work/ddcp377/377_floor_health.log | awk '{print "FLOOR PASS="$1}' | tee -a "$OUT"

echo "== LINEAGE-DONE" | tee -a "$OUT"
python3 - << 'EOF'
import re, pathlib
txt = pathlib.Path("work/ddcp377/377_seq_lineage.log").read_text()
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
print("\n== 段级 deltas(谱系逐点录·377 批=gate 自耗面·CC-7 五域已在各域 log 自录互恰)")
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
