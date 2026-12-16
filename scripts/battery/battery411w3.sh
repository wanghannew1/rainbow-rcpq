#!/bin/bash
# battery411w3.sh — 单411子波3 回归电池(battery411w2.sh 同形制: 逐套 timeout+tee+PIPESTATUS·日志实名 375 立制)
# 增 ui411w3(tdim 写腿)+ui411w3q(12 查询条件域)=本波两直接回归面(恒行收编: 当波探针必入本波电池)
# 用法: battery411w3.sh <local|70>
ENV="$1"
if [ "$ENV" = "70" ]; then BASE="http://172.16.0.70:18080"; PG="ssh70"; TAG="70"; RUNPFX="run70"; SERIES=1
else BASE="http://localhost:8080"; PG="local"; TAG="local"; RUNPFX="run"; SERIES=1; fi
cd /home/ubuntu/github/rainbow-rcpq || exit 9
if [ "$ENV" = "70" ]; then
# .70 电池=409w4b 同口径 minus ui347; ui391/ui388 走 _70.py 变体(BASE 硬编码 localhost 课)
declare -a SUITES=(
  "scripts/ddcp397/ui397.py|ui397|BASE RUN"
  "scripts/ddcp402/ui402.py|ui402|BASE RUN"
  "scripts/ddcp_menu/ui391_menu_70.py|ui391|"
  "scripts/ddcp_menu/ui388_menu_70.py|ui388|"
  "scripts/ddcp405/probe405.py|probe405|BASE RUN PG"
  "scripts/ddcp405/ui405.py|ui405|BASE RUN PG"
  "scripts/ddcp407/probe407.py|probe407|BASE RUN PG"
  "scripts/ddcp407/ui407.py|ui407|BASE RUN PG"
  "scripts/ddcp409/ui409.py|ui409|BASE RUN PG"
  "scripts/ddcp409/ui409w2.py|ui409w2|BASE RUN PG"
  "scripts/ddcp409/ui409w3.py|ui409w3|BASE RUN PG"
  "scripts/ddcp409/ui409w4.py|ui409w4|BASE RUN PG"
  "scripts/ddcp411/ui411w1.py|ui411w1|BASE RUN PG"
  "scripts/ddcp411/ui411w2.py|ui411w2|BASE RUN PG"
  "scripts/ddcp411/ui411w3.py|ui411w3|BASE RUN PG"
  "scripts/ddcp411/ui411w3q.py|ui411w3q|BASE RUN PG"
)
else
declare -a SUITES=(
  "scripts/ddcp397/ui397.py|ui397|BASE RUN"
  "scripts/ddcp402/ui402.py|ui402|BASE RUN"
  "scripts/ddcp_menu/ui391_menu.py|ui391|"
  "scripts/ddcp_menu/ui388_menu.py|ui388|"
  "scripts/ddcp347/ui347.py|ui347|"
  "scripts/ddcp405/probe405.py|probe405|BASE RUN PG"
  "scripts/ddcp405/ui405.py|ui405|BASE RUN PG"
  "scripts/ddcp407/probe407.py|probe407|BASE RUN PG"
  "scripts/ddcp407/ui407.py|ui407|BASE RUN PG"
  "scripts/ddcp409/ui409.py|ui409|BASE RUN PG"
  "scripts/ddcp409/ui409w2.py|ui409w2|BASE RUN PG"
  "scripts/ddcp409/ui409w3.py|ui409w3|BASE RUN PG"
  "scripts/ddcp409/ui409w4.py|ui409w4|BASE RUN PG"
  "scripts/ddcp411/ui411w1.py|ui411w1|BASE RUN PG"
  "scripts/ddcp411/ui411w2.py|ui411w2|BASE RUN PG"
  "scripts/ddcp411/ui411w3.py|ui411w3|BASE RUN PG"
  "scripts/ddcp411/ui411w3q.py|ui411w3q|BASE RUN PG"
)
fi
for row in "${SUITES[@]}"; do
  script="${row%%|*}"; rest="${row#*|}"; name="${rest%%|*}"; args_spec="${rest#*|}"
  run="$RUNPFX-$((SERIES++))"
  log="work/ddcp411/${name}_411w3_${TAG}_${run}.log"
  case "$args_spec" in
    "BASE RUN")    args="$BASE $run" ;;
    "BASE RUN PG") args="$BASE $run $PG" ;;
    *)             args="" ;;
  esac
  timeout 900 python3 -u "$script" $args 2>&1 | tee "$log" | tail -1 > /tmp/bat_last_$$
  rc=${PIPESTATUS[0]}
  last=$(cat /tmp/bat_last_$$)
  echo "BATTERY ${name} ${run} rc=${rc} :: ${last}"
  rm -f /tmp/bat_last_$$
done
echo "BATTERY DONE $TAG"
