#!/bin/bash
# reg_batch2.sh — 单445 批2 回归套件 runner（单439 恒行: 套件入库·run log 禁覆盖 tee 新文件）
# 用: reg_batch2.sh <RUN_TAG> [local|70]
#   local: BASE=http://localhost:8080 直连 psql rainbow_rcpq
#   70:    BASE=http://172.16.0.70:18080 ssh vodserver@172.16.0.70 psql(405 课单 argv+shlex.quote)
# 前置: 调用方持 testbed 锁; 目标 app 已部署批2 jar(本地 0cf17787+)。
# 五件: m64(变更参保地 pCol 三值)·m67(费用结算 A5/A6 三值)·m70(补退换合同门两向)·
#       m49(费用结算 aae013 Parse 死)·m31(FZ 新结算判零分叉·set/null 双 MODE·null 兼 M49 站点1)。
set -u
TAG="${1:-ddcp445-r1}"
SIDE="${2:-local}"
DIR="$(cd "$(dirname "$0")" && pwd)"
LOGDIR="$(git -C "$DIR/../.." rev-parse --show-toplevel 2>/dev/null)/work/ddcp445"
mkdir -p "$LOGDIR"

if [ "$SIDE" = "70" ]; then
  export REG_BASE="http://172.16.0.70:18080"
  export REG_SSH=1
else
  unset REG_SSH
fi

LOG="$LOGDIR/reg_batch2_${SIDE}_${TAG}.log"
rc_total=0
for p in m64 m67 m70 m49; do
  echo "──────── reg_m53x=$p side=$SIDE tag=$TAG ────────" | tee -a "$LOG"
  python3 "$DIR/reg_${p}.py" "$TAG-$SIDE" 2>&1 | tee -a "$LOG"
  rc=${PIPESTATUS[0]}
  echo "REG[${p}] rc=$rc" | tee -a "$LOG"
  rc_total=$((rc_total + rc))
done
# m31 双 MODE: set(M31 纯面) + null(兼 M49 站点1 修复面)
for mode in set null; do
  echo "──────── reg_m53x=m31 mode=$mode side=$SIDE tag=$TAG ────────" | tee -a "$LOG"
  python3 "$DIR/reg_m31.py" "$TAG-$SIDE" "$mode" 2>&1 | tee -a "$LOG"
  rc=${PIPESTATUS[0]}
  echo "REG[m31-$mode] rc=$rc" | tee -a "$LOG"
  rc_total=$((rc_total + rc))
done
echo "══ reg_batch2 $TAG $SIDE: rc_sum=$rc_total (0=全绿·六跑) ══" | tee -a "$LOG"
exit $rc_total
