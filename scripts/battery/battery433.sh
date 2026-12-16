#!/bin/bash
# battery433.sh — 单433 回归电池(池=battery437 全套·日志迁 ddcp433)(battery437.sh 同形制: 逐套 timeout+tee+PIPESTATUS·日志实名 375 立制)
# = 437 全 18 套 + ui433w1(五叶复活族·当波探针入电池=恒行增补律) = 本地 19 套
# .70 口径: minus ui347(ui347 psql 走本地 PG)·ui391/ui388 走 _70 变体(BASE 硬编码课)=18 套
# ui413_azaa 入池=本波 REVIVED 修订版(D2 27→22·随五叶复活递减·432 形制)
# 用法: battery433.sh <local|70>   (stdout 建议 tee work/ddcp433/battery433_<tag>_summary.log=436 勘微① 两侧落盘恒行)
ENV="$1"
if [ "$ENV" = "70" ]; then BASE="http://172.16.0.70:18080"; PG="ssh70"; TAG="70"; RUNPFX="run70"; SERIES=${SERIES:-1}
else BASE="http://localhost:8080"; PG="local"; TAG="local"; RUNPFX="run"; SERIES=${SERIES:-2}; fi
cd /home/ubuntu/github/rainbow-rcpq || exit 9
if [ "$ENV" = "70" ]; then
declare -a SUITES=(
  "scripts/ddcp397/ui397.py|ui397|BASE RUN"
  "scripts/ddcp402/ui402.py|ui402|BASE RUN"
  "scripts/ddcp_menu/ui391_menu_70.py|ui391|"
  "scripts/ddcp_menu/ui388_menu_70.py|ui388|"
  "scripts/ddcp413/ui413_azaa.py|ui413_azaa|BASE"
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
  "scripts/ddcp433/ui433w1.py|ui433w1|BASE RUN PG"
)
else
declare -a SUITES=(
  "scripts/ddcp397/ui397.py|ui397|BASE RUN"
  "scripts/ddcp402/ui402.py|ui402|BASE RUN"
  "scripts/ddcp_menu/ui391_menu.py|ui391|"
  "scripts/ddcp_menu/ui388_menu.py|ui388|"
  "scripts/ddcp347/ui347.py|ui347|"
  "scripts/ddcp413/ui413_azaa.py|ui413_azaa|BASE"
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
  "scripts/ddcp433/ui433w1.py|ui433w1|BASE RUN PG"
)
fi
for row in "${SUITES[@]}"; do
  script="${row%%|*}"; rest="${row#*|}"; name="${rest%%|*}"; args_spec="${rest#*|}"
  run="$RUNPFX-$((SERIES++))"
  log="work/ddcp433/${name}_433_${TAG}_${run}.log"
  case "$args_spec" in
    "BASE RUN")    args="$BASE $run" ;;
    "BASE RUN PG") args="$BASE $run $PG" ;;
    "BASE")        args="$BASE" ;;
    *)             args="" ;;
  esac
  timeout 900 python3 -u "$script" $args 2>&1 | tee "$log" | tail -1 > /tmp/bat_last_$$
  rc=${PIPESTATUS[0]}
  last=$(cat /tmp/bat_last_$$)
  echo "BATTERY ${name} ${run} rc=${rc} :: ${last}"
  rm -f /tmp/bat_last_$$
done
echo "BATTERY DONE $TAG"
