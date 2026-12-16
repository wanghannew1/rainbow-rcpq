#!/bin/bash
# reg_batch1.sh — 单445 批1 回归套件 runner（单439 恒行: 套件入库·run log 禁覆盖 tee 新文件）
# 用: reg_batch1.sh <RUN_TAG> [local|70]
#   local: BASE=http://localhost:8080 直连 psql rainbow_rcpq
#   70:    BASE=http://172.16.0.70:18080 ssh vodserver@172.16.0.70 psql(405 课单 argv+shlex.quote)
# 前置: 调用方持 testbed 锁; 目标 app 已部署批1 jar(本地 625df851+)。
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

PROBES="h02 m11 m12 m29 m34 m43 m53 m53c"
rc_total=0
for p in $PROBES; do
  echo "──────── reg_m53x=$p side=$SIDE tag=$TAG ────────" | tee -a "$LOGDIR/reg_batch1_${SIDE}_${TAG}.log"
  python3 "$DIR/reg_${p}.py" "$TAG-$SIDE" 2>&1 | tee -a "$LOGDIR/reg_batch1_${SIDE}_${TAG}.log"
  rc=${PIPESTATUS[0]}
  echo "REG[${p}] rc=$rc" | tee -a "$LOGDIR/reg_batch1_${SIDE}_${TAG}.log"
  rc_total=$((rc_total + rc))
done
echo "══ reg_batch1 $TAG $SIDE: rc_sum=$rc_total (0=全绿) ══" | tee -a "$LOGDIR/reg_batch1_${SIDE}_${TAG}.log"
exit $rc_total
