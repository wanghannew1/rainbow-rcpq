#!/usr/bin/env bash
# 363 批(单363 活面静态基线抽查批·纯考据 declare-only·零新激活序列) seq_deltas 谱系实测(317 T6② 令形制·319-355 同款):
#  probe345/ui345/probe347 三重放先期跑毕(各自 S0/S9 seq 快照自录=段级互恰·355 先例形
#  段级自录如实注记: ac0d/ac0b=probe345 弹窗腿+1/ab01=probe347 树维护+1/+2·audit 分记) 十二序列快照包住 standing gates
# (probe345/ui345/probe347 先行跑毕·段级自录互恰)
# 序列集=345 canonical 十二件(=frame standing-gates 承载面·与 337-353 各批 frame 跨批可比;
#  本批写面新序列 seq_tc06_atc060=343 批已入 seq_offset 抬 1e7 段·不在 frame canonical 集=
#  345/349 先例形段级自录·地板健康段随批)
#
# ⭐地板健康断言(352 裁④ 成规随批·353 起执行·本批=361):
#   同步族序列地板健康 last_value≥表 max·覆盖=写面序列族(canonical 12)+抬段族六件
#   (seq_ab01_aab001[347]/seq_ab01_child_seq+seq_ac10_id[351]/seq_tc40_atc400[349]/
#    seq_ac0d_aac0d0+seq_ac0b_aac0b0[345]+seq_tc06_atc060[355])+本批涉序列(audit·gate 段级自耗与 345-353 frame 同形非本批面)·逐件实拍落 log。
#   判据=待发号 next>表 max(is_called 修正形·called=t 时等价 last_value≥max·352 裁④原形;
#   called=f 时 next=last_value 更严)——FAIL=同步族地板回落实弹雷(351 净发现同形)·如实申报。
#   列定位=显式映射表(seq_offset.sql 各段 setval 判据点名表列·run0 实证 pg_attrdef 自动解析
#   失配=业务序列均非列 DEFAULT 挂靠系应用代码显式 nextval 发号·唯 audit 是 serial 形——
#   run0 取材课如实记); 共享发号器两件(baz001/baz002)=多表共享无单一挂靠·对照面=
#   seq_offset.sql 考据点名主表(ac01.baz001+aa73.baz001/tc9w.baz002·全库面考据锚在该册)·
#   INVENTORY 注记非完备面。
# ⚠谱系段归因洁净=三重放(b46tr2wcf)跑毕后才可起本脚本(277 课 O·S 段归因互斥)
cd /home/ubuntu/github/rainbow-rcpq
# ⭐单365 参数化勘正(回执 20261215-366): FLOOR 行批次字样「361 随批」系 361 版模板 sed 派生残留(史实件辨析=363 版运行时以 BATCH_TAG 默认值 363 渲染·363 log 之「361 随批」为史实不动)——
#   本版起 tee 路径/分析段 log/FLOOR 批次字样全部走 BATCH_TAG, 下批复制后 export BATCH_TAG=<批号> 即自动跟随防再犯;
#   默认 BATCH_TAG=363 → frame run log 落 work/ddcp363/363_*_frame_run.log·分析段读 work/ddcp363/363_seq_lineage.log(363 版史实件)
BATCH_TAG="${BATCH_TAG:-363}"
export PGPASSWORD=rcpq_dev
SEQS="seq_tb91_atb910 seq_tc90_list_ikey seq_tc90_atc900 seq_tc93_atc930 seq_tb99_atb990 wb_audit_log_id_seq seq_tb96_atb960 seq_tb97_atb970 seq_tb9a_atb9a0 seq_aa04_aaa040 seq_sys_baz001 seq_sys_baz002"
FLOOR_SEQS="$SEQS seq_tc06_atc060 seq_ab01_aab001 seq_ab01_child_seq seq_ac10_id seq_tc40_atc400 seq_ac0d_aac0d0 seq_ac0b_aac0b0"

snap() {
  echo "== SNAP[$1] $(date '+%F %T')"
  for s in $SEQS; do
    v=$(psql -h localhost -U rcpq -d rainbow_rcpq -tAc "SELECT last_value FROM $s")
    echo "  $s=$v"
  done
}
snap T0_frame_start

echo "== GATE smoke_fee283 $(date '+%F %T')"
python3 scripts/smoke_fee283.py 2>&1 | tee work/ddcp${BATCH_TAG}/${BATCH_TAG}_smoke283_frame_run.log | tail -2
snap T1_after_smoke283

echo "== GATE e2e_business $(date '+%F %T')"
python3 scripts/e2e_business.py 2>&1 | tee work/ddcp${BATCH_TAG}/${BATCH_TAG}_e2eB_frame_run.log | tail -2
snap T2_after_e2e_business

echo "== GATE e2e_import_sys $(date '+%F %T')"
python3 scripts/e2e_import_sys.py 2>&1 | tee work/ddcp${BATCH_TAG}/${BATCH_TAG}_e2eI_frame_run.log | tail -2
snap T3_after_e2e_import_sys

echo "== GATE api_coverage $(date '+%F %T')"
python3 scripts/e2e_api_coverage.py 2>&1 | tee work/ddcp${BATCH_TAG}/${BATCH_TAG}_coverage_frame_run.log | tail -2
snap T4_after_api_coverage

echo "== LINEAGE-DONE"
sync

# ── ⭐地板健康断言首验(352 裁④)·逐件实拍·显式映射(seq_offset.sql setval 判据点名面) ──
echo ""
echo "== FLOOR-HEALTH(352 裁④ 成规首验·last_value≥表 max 等价形 next>max·is_called 修正) $(date '+%F %T')"
FLOOR_MAP="seq_tb91_atb910=tb91.atb910 seq_tc90_list_ikey=tc90_list.ikey seq_tc90_atc900=tc90.atc900 seq_tc93_atc930=tc93.atc930 seq_tb99_atb990=tb99.atb990 wb_audit_log_id_seq=wb_audit_log.id seq_tb96_atb960=tb96.atb960 seq_tb97_atb970=tb97.atb970 seq_tb9a_atb9a0=tb9a.atb9a0 seq_aa04_aaa040=aa04.aaa040 seq_ab01_aab001=ab01.aab001 seq_ab01_child_seq=ab01_child.seq seq_ac10_id=ac10.id seq_tc06_atc060=tc06.atc060 seq_tc40_atc400=tc40.atc400 seq_ac0d_aac0d0=ac0d.aac0d0 seq_ac0b_aac0b0=ac0b.aac0b0"
for s in $FLOOR_SEQS; do
  lv=$(psql -h localhost -U rcpq -d rainbow_rcpq -tAc "SELECT last_value FROM $s")
  ic=$(psql -h localhost -U rcpq -d rainbow_rcpq -tAc "SELECT is_called FROM $s")
  nxt=$(python3 -c "print($lv + (1 if '$ic'=='t' else 0))")
  case " $FLOOR_MAP " in
    *" $s="*)
      pair=$(echo " $FLOOR_MAP " | tr ' ' '\n' | grep "^$s=" | cut -d= -f2)
      tbl="${pair%%.*}"; col="${pair##*.}"
      mx=$(psql -h localhost -U rcpq -d rainbow_rcpq -tAc "SELECT coalesce(max($col),0) FROM $tbl")
      verdict=$(python3 -c "print('PASS' if $nxt > $mx else 'FAIL')")
      echo "  [$verdict] $s last_value=$lv is_called=$ic next=$nxt :: $pair max=$mx"
      ;;
    seq_sys_baz001)
      mx1=$(psql -h localhost -U rcpq -d rainbow_rcpq -tAc "SELECT coalesce(max(baz001),0) FROM ac01")
      mx2=$(psql -h localhost -U rcpq -d rainbow_rcpq -tAc "SELECT coalesce(max(baz001),0) FROM aa73")
      mx=$(python3 -c "print(max($mx1,$mx2))")
      verdict=$(python3 -c "print('PASS' if $nxt > $mx else 'FAIL')")
      echo "  [$verdict] $s last_value=$lv is_called=$ic next=$nxt :: [共享发号器多表面·对照=seq_offset 考据点名主表 ac01.baz001=$mx1/aa73.baz001=$mx2(全库考据锚=该册 65470980(aa73)·非完备面如实注记)] max=$mx"
      ;;
    seq_sys_baz002)
      mx=$(psql -h localhost -U rcpq -d rainbow_rcpq -tAc "SELECT coalesce(max(baz002),0) FROM tc9w")
      verdict=$(python3 -c "print('PASS' if $nxt > $mx else 'FAIL')")
      echo "  [$verdict] $s last_value=$lv is_called=$ic next=$nxt :: [共享发号器多表面·对照=seq_offset 考据点名主表 tc9w.baz002(全库考据锚=该册 9824802(tc9w)·非完备面如实注记)] max=$mx"
      ;;
    *)
      echo "  [INVENTORY] $s last_value=$lv is_called=$ic :: 无显式映射·如实注记"
      ;;
  esac
done
echo "== FLOOR-HEALTH-DONE"
sync

python3 - << 'EOF'
import re, pathlib, os
TAG = os.environ.get("BATCH_TAG", "363")
txt = pathlib.Path(f"work/ddcp{TAG}/{TAG}_seq_lineage.log").read_text()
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
print("\n== 段级 deltas(谱系逐点录·本批纯读面预期 gate 自耗与 345-357 frame 同形·probe347 写面自录互恰 ab01+1/+2·〔361 勘正〕357 版 :93 错读 ddcp355 log=分析段系对 355 再分析·本版读自身 log) ==")
for a, b in segs:
    d = {k: snaps[b][k] - snaps[a][k] for k in snaps[a]}
    nz = {k: v for k, v in d.items() if v != 0}
    print(f"[{a} -> {b}] nonzero={nz if nz else '全零'}")
tot = {k: snaps["T4_after_api_coverage"][k] - snaps["T0_frame_start"][k] for k in snaps["T0_frame_start"]}
neg = {k: v for k, v in tot.items() if v < 0}
print(f"\n== frame 总账 {tot}")
print(f"== 只进不退(负增量)={neg if neg else 'PASS 零负'}")
# 地板健康断言复核(与 shell 段互证·读自身 log=357 版路径错勘正)
fl = [ln for ln in txt.splitlines() if ln.startswith("  [")]
fpass = sum(1 for ln in fl if "[PASS]" in ln)
finv = sum(1 for ln in fl if "[INVENTORY]" in ln)
ffail = [ln for ln in fl if "[FAIL]" in ln]
print(f"\n== 地板健康断言(352 裁④成规·{TAG} 随批): PASS={fpass} INVENTORY={finv} FAIL={len(ffail)}"
      + ("".join("\n  !! "+ln for ln in ffail)))
assert not ffail, "地板健康 FAIL=同步族地板回落实弹雷·如实申报勿静默"
print("== FLOOR-HEALTH 全过(352 裁④ 成规随批兑现)")
EOF
