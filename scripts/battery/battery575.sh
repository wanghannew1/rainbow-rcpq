#!/bin/bash
# battery575.sh — 单575 电池(守卫关实例回归电池): 池=battery437.sh 全套(549 后 42 套)·
# 本地分支 BASE=http://localhost:18081(wb.auth.enabled=false 守卫关罐——电池舰队 29 探针
# 无登录腿, 守卫开罐 18080 由 probe575_api/ui+e2e 登录腿覆盖; 两实例分治=575 验收矩阵)。
# .70 分支保持 18080(本票 .70 电池跳过·如实申报: 换装后跑 probe575+e2e, 舰队补装登录腿候裁)。
# 逐套 timeout+tee+PIPESTATUS·日志实名 work/ddcp575/(375 立制)·532 恒行=BASE 回显首行。
# 用法: battery575.sh local|70($1 必带)
: "${1:?用法: battery575.sh local|70}"
ENV="$1"
if [ "$ENV" = "70" ]; then BASE="http://172.16.0.70:18080"; PG="ssh70"; TAG="70"; RUNPFX="run70"; SERIES=1
else BASE="http://localhost:18081"; PG="local"; TAG="local"; RUNPFX="run"; SERIES=1; fi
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
  "scripts/ddcp477/probe477_hire_batch.py|probe477|BASE RUN PG"
  "scripts/ddcp478/probe478_hire_validation.py|probe478|BASE RUN PG"
  "scripts/ddcp478/ui478_diag.py|ui478|BASE RUN"
  "scripts/ddcp478/ui481_diag.py|ui481|BASE RUN"
  "scripts/ddcp478/ui482_diag.py|ui482|BASE RUN"
  "scripts/ddcp490/ui490_diag.py|ui490|BASE RUN"
  "scripts/ddcp491/ui491_diag.py|ui491|BASE RUN PG"
  "scripts/ddcp502/ui502_diag.py|ui502|BASE RUN PG"
  "scripts/ddcp504/ui504_diag.py|ui504|BASE RUN PG"
  "scripts/ddcp507/ui507_diag.py|ui507|BASE RUN PG"
  "scripts/ddcp497/ui497_diag.py|ui497|BASE RUN PG"
  "scripts/ddcp494/ui494_diag.py|ui494|BASE RUN PG"
  "scripts/ddcp503/ui503_diag.py|ui503|BASE RUN PG"
  "scripts/ddcp508/ui508_diag.py|ui508|BASE RUN PG"
  "scripts/ddcp498/ui498_diag.py|ui498|BASE RUN PG"
  "scripts/ddcp500/ui500_diag.py|ui500|BASE RUN PG"
  "scripts/ddcp509/ui509_diag.py|ui509|BASE RUN PG"
  "scripts/ddcp510/ui510_diag.py|ui510|BASE RUN PG"
  "scripts/ddcp511/ui511_diag.py|ui511|BASE RUN"
  "scripts/ddcp512/ui512_diag.py|ui512|BASE RUN PG"
  "scripts/ddcp516/ui516_diag.py|ui516|BASE RUN PG"
  "scripts/ddcp514/ui514_diag.py|ui514|BASE RUN PG"
  "scripts/ddcp505/ui505_diag.py|ui505|BASE RUN PG"
  "scripts/ddcp520/ui520_diag.py|ui520|BASE RUN PG"
)
else
declare -a SUITES=(
  "scripts/ddcp397/ui397.py|ui397|BASE RUN"
  "scripts/ddcp402/ui402.py|ui402|BASE RUN"
  "scripts/ddcp_menu/ui391_menu.py|ui391|BASE RUN"   # 单575: 三件本地变体加 argv BASE(缺省 18080 不变)——守卫开罐 302 假红防
  "scripts/ddcp_menu/ui388_menu.py|ui388|BASE RUN"
  "scripts/ddcp347/ui347.py|ui347|BASE RUN"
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
  "scripts/ddcp477/probe477_hire_batch.py|probe477|BASE RUN PG"
  "scripts/ddcp478/probe478_hire_validation.py|probe478|BASE RUN PG"
  "scripts/ddcp478/ui478_diag.py|ui478|BASE RUN"
  "scripts/ddcp478/ui481_diag.py|ui481|BASE RUN"
  "scripts/ddcp478/ui482_diag.py|ui482|BASE RUN"
  "scripts/ddcp490/ui490_diag.py|ui490|BASE RUN"
  "scripts/ddcp491/ui491_diag.py|ui491|BASE RUN PG"
  "scripts/ddcp502/ui502_diag.py|ui502|BASE RUN PG"
  "scripts/ddcp504/ui504_diag.py|ui504|BASE RUN PG"
  "scripts/ddcp507/ui507_diag.py|ui507|BASE RUN PG"
  "scripts/ddcp497/ui497_diag.py|ui497|BASE RUN PG"
  "scripts/ddcp494/ui494_diag.py|ui494|BASE RUN PG"
  "scripts/ddcp503/ui503_diag.py|ui503|BASE RUN PG"
  "scripts/ddcp508/ui508_diag.py|ui508|BASE RUN PG"
  "scripts/ddcp498/ui498_diag.py|ui498|BASE RUN PG"
  "scripts/ddcp500/ui500_diag.py|ui500|BASE RUN PG"
  "scripts/ddcp509/ui509_diag.py|ui509|BASE RUN PG"
  "scripts/ddcp510/ui510_diag.py|ui510|BASE RUN PG"
  "scripts/ddcp511/ui511_diag.py|ui511|BASE RUN"
  "scripts/ddcp512/ui512_diag.py|ui512|BASE RUN PG"
  "scripts/ddcp516/ui516_diag.py|ui516|BASE RUN PG"
  "scripts/ddcp514/ui514_diag.py|ui514|BASE RUN PG"
  "scripts/ddcp505/ui505_diag.py|ui505|BASE RUN PG"
  "scripts/ddcp520/ui520_diag.py|ui520|BASE RUN PG"
)
fi
echo "BATTERY BASE=$BASE TAG=$TAG start=$(date '+%F %T')"
mkdir -p work/ddcp575
for row in "${SUITES[@]}"; do
  script="${row%%|*}"; rest="${row#*|}"; name="${rest%%|*}"; args_spec="${rest#*|}"
  run="$RUNPFX-$((SERIES++))"
  log="work/ddcp575/${name}_575_${TAG}_${run}.log"
  case "$args_spec" in
    "BASE RUN")    args="$BASE $run" ;;
    "BASE RUN PG") args="$BASE $run $PG" ;;
    "BASE")        args="$BASE" ;;
    *)             args="" ;;
  esac
  { echo "# BASE=$BASE run=$run script=$script"
    timeout 900 python3 -u "$script" $args; } 2>&1 | tee "$log" | tail -1 > /tmp/bat_last_$$
  rc=${PIPESTATUS[0]}
  last=$(cat /tmp/bat_last_$$)
  echo "BATTERY ${name} ${run} rc=${rc} :: ${last}"
  rm -f /tmp/bat_last_$$
done
echo "BATTERY DONE $TAG"
