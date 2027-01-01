#!/bin/bash
# battery433.sh — 单433 回归电池(池=battery437 全套·日志迁 ddcp433)(battery437.sh 同形制: 逐套 timeout+tee+PIPESTATUS·日志实名 375 立制)
# = 437 全 18 套 + ui433w1(子波1 五叶) + ui433w2(子波2 资金四叶·PGMODE 显式裁定③)
#   + ui433w3(子波3 垫付两叶·I065 护栏 PRC 到 confirm 层即停) = 本地 21 套
# .70 口径: minus ui347(ui347 psql 走本地 PG)·ui391/ui388 走 _70 变体(BASE 硬编码课)=20 套
# 441 三探针并入(2026-12-17·回执 461 裁③): 垫付族 PRC/dianfu+工资提交批量/gongzi_tijiao
#   +单笔生成工资/danbi_scgz——RUN441 spec=位置传 run-tag·.70 侧 env REG_BASE+REG_SSH 双切
#   (⭐REG_SSH 只切 PG 侧 ssh·HTTP BASE 须 REG_BASE 另切——441int 废跑课: 只设 REG_SSH 时
#   POST 打 local 应用而 sql 查 .70 库=查无欠费假挂 17/20)。本地 26 套·.70 25 套(批A2 ui455a2 入册 2026-12-17·套数勘正: 前注 24/23 系承前失真 ui411w3q 未计)。
# 单492 尾入册(2026-12-18): m22_492=probe_492_4keys.py(RUN441 spec env 双切·M22 四键 API 实弹
#   46 断言)——本地 29 套·.70 28 套。
# 单505 尾入册(2026-12-18): l43_wl=probe_l43_whitelist.py(RUN441 spec env 双切·L43 列名
#   白名单 14 断言·PHASE 默认 post=电池恒修后面)——本地 30 套·.70 29 套。
# ui413_azaa 入池=本波 REVIVED 修订版(D2 16·随复活十一叶递减·432 形制)
# testbed 互斥锁(2026-12-16 裁定①②): 跑前查 rewrite-bridge/testbed.lock——存在且未过期
# (持有者 PID 存活或 age<7200s)拒跑报持有者; TESTBED_HOLDER 重入(部署重启整段一把锁·外层
# 持有者负责删锁); 无锁写入(持有者会话·套件·PID·起时)跑完(含失败)删锁·trap 保底。
# 用法: battery433.sh <local|70>   (stdout 建议 tee work/ddcp433/battery433_<tag>_summary.log=436 勘微① 两侧落盘恒行)
#   SERIES=NNN 必须预置续号(local 缺省 2·.70 缺省 1——历史 run-2.. 档仍在, 直跑=覆档事故 591 r1 三件实证)
ENV="$1"
if [ "$ENV" = "70" ]; then BASE="http://172.16.0.70:18080"; PG="ssh70"; TAG="70"; RUNPFX="run70"; SERIES=${SERIES:-1}
else BASE="http://localhost:18081"; PG="local"; TAG="local"; RUNPFX="run"; SERIES=${SERIES:-2}; fi
# 单591 件①: 本地 BASE 8080→18081(583 课死端口·守卫关罐形=18081; .70 分支不动)
cd /home/ubuntu/github/rainbow-rcpq || exit 9
LOCK=/home/ubuntu/github/rewrite-bridge/testbed.lock
LOCK_ACQ=0
lock_stale() {  # 0=stale(可接管) 1=live(拒跑)
  local pid since age
  pid=$(grep -o '^pid=[0-9]*' "$LOCK" 2>/dev/null | cut -d= -f2)
  since=$(grep -o '^since=[0-9]*' "$LOCK" 2>/dev/null | cut -d= -f2)
  if [ -n "$pid" ] && kill -0 "$pid" 2>/dev/null; then return 1; fi
  age=$(( $(date +%s) - ${since:-$(date +%s)} ))
  [ "$age" -gt 7200 ] && return 0
  # pid 死但 age 未超=残留写半截/远端持有(pid 本机查不到)——按 age 门放行远端: 无本机 pid 视为远端持有, age<7200 拒
  [ -z "$pid" ] && return 1
  return 0
}
if [ -f "$LOCK" ]; then
  if [ -n "$TESTBED_HOLDER" ] && grep -q "holder=$TESTBED_HOLDER" "$LOCK" 2>/dev/null; then
    echo "TESTBED reentrant: holder=$TESTBED_HOLDER (外层持有·跑完不删锁)"
  elif lock_stale; then
    echo "TESTBED stale lock 接管: $(cat "$LOCK")"
    printf 'holder=%s\nsuite=battery433.sh\npid=%s\nsince=%s\nstarted=%s\n' \
      "${TESTBED_HOLDER:-rainbow-rcpq-55}" "$$" "$(date +%s)" "$(date '+%F %T')" > "$LOCK"
    LOCK_ACQ=1
  else
    echo "TESTBED-REFUSE: testbed.lock 在且未过期·持有者信息:"; cat "$LOCK"; exit 5
  fi
else
  printf 'holder=%s\nsuite=battery433.sh\npid=%s\nsince=%s\nstarted=%s\n' \
    "${TESTBED_HOLDER:-rainbow-rcpq-55}" "$$" "$(date +%s)" "$(date '+%F %T')" > "$LOCK"
  LOCK_ACQ=1
fi
trap 'if [ "$LOCK_ACQ" = "1" ]; then rm -f "$LOCK"; fi' EXIT INT TERM
if [ "$ENV" = "70" ]; then
declare -a SUITES=(
  "scripts/ddcp397/ui397.py|ui397|BASE RUN"
  "scripts/ddcp402/ui402.py|ui402|BASE RUN"
  "scripts/ddcp_menu/ui391_menu_70.py|ui391|"
  "scripts/ddcp_menu/ui388_menu_70.py|ui388|"
  "scripts/ddcp413/ui413_azaa.py|ui413_azaa|BASE"
  "scripts/ddcp455/ui455a1_probe.py|ui455a1|BASE"
  "scripts/ddcp455/ui455a2_probe.py|ui455a2|BASE"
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
  "scripts/ddcp433/ui433w2.py|ui433w2|BASE RUN PG"
  "scripts/ddcp433/ui433w3.py|ui433w3|BASE RUN PG"
  "scripts/ddcp441/probe_dianfu.py|dianfu|RUN441"
  "scripts/ddcp441/probe_gongzi_tijiao.py|gongzi_tijiao|RUN441"
  "scripts/ddcp441/probe_danbi_scgz.py|danbi_scgz|RUN441"
  "scripts/ddcp441/probe_prc_shengcheng_gongzi.py|scgz_prc469|RUN441"
  "scripts/ddcp459/probe_bt_prc_leg.py|bt_prc_leg|BASE RUN PG"
  "scripts/ddcp492/probe_492_4keys.py|m22_492|RUN441"
  "scripts/ddcp505/probe_l43_whitelist.py|l43_wl|RUN441"
)
else
declare -a SUITES=(
  "scripts/ddcp397/ui397.py|ui397|BASE RUN"
  "scripts/ddcp402/ui402.py|ui402|BASE RUN"
  "scripts/ddcp_menu/ui391_menu.py|ui391|"
  "scripts/ddcp_menu/ui388_menu.py|ui388|"
  "scripts/ddcp347/ui347.py|ui347|"
  "scripts/ddcp413/ui413_azaa.py|ui413_azaa|BASE"
  "scripts/ddcp455/ui455a1_probe.py|ui455a1|BASE"
  "scripts/ddcp455/ui455a2_probe.py|ui455a2|BASE"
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
  "scripts/ddcp433/ui433w2.py|ui433w2|BASE RUN PG"
  "scripts/ddcp433/ui433w3.py|ui433w3|BASE RUN PG"
  "scripts/ddcp441/probe_dianfu.py|dianfu|RUN441"
  "scripts/ddcp441/probe_gongzi_tijiao.py|gongzi_tijiao|RUN441"
  "scripts/ddcp441/probe_danbi_scgz.py|danbi_scgz|RUN441"
  "scripts/ddcp441/probe_prc_shengcheng_gongzi.py|scgz_prc469|RUN441"
  "scripts/ddcp459/probe_bt_prc_leg.py|bt_prc_leg|BASE RUN PG"
  "scripts/ddcp492/probe_492_4keys.py|m22_492|RUN441"
  "scripts/ddcp505/probe_l43_whitelist.py|l43_wl|RUN441"
)
fi
# 单591: 逐套账号轨(照 battery575.sh ZH map 语义扩面——zhanghsh 轨=菜单/树全序类+页键缺席类,
#   缺省 jiaq 轨=业务写腿/经办人域数据套·585 双账号轨; battery433 成员∩575 ZH map=下 9 键)
declare -A ZH=(
  [ui397]=1 [ui402]=1 [ui388]=1 [ui391]=1 [ui413_azaa]=1 [ui407]=1
  [ui411w3q]=1 [ui409w3]=1 [ui409w4]=1
)
for row in "${SUITES[@]}"; do
  script="${row%%|*}"; rest="${row#*|}"; name="${rest%%|*}"; args_spec="${rest#*|}"
  run="$RUNPFX-$((SERIES++))"
  if [ -n "${ZH[$name]:-}" ]; then export BAUTH_ACCT=zhanghsh; else export BAUTH_ACCT=jiaq; fi
  log="work/ddcp433/${name}_433_${TAG}_${run}.log"
  ENV441=""
  case "$args_spec" in
    "BASE RUN")    args="$BASE $run" ;;
    "BASE RUN PG") args="$BASE $run $PG" ;;
    "BASE")        args="$BASE" ;;
    "RUN441")      args="$run"; ENV441="REG_BASE=$BASE"; [ "$TAG" = "70" ] && ENV441="$ENV441 REG_SSH=1" ;;
    *)             args="" ;;
  esac
  # 单591 件①随带: RUN441 族本地分支原不传 REG_BASE→探针内缺省 localhost:8080 死端口(583 课同病)
  #   →双态恒传 REG_BASE=$BASE(sh BASE 单源). 腿间 sleep 2(写腿串行恒形·票面复跑口径).
  env $ENV441 timeout 900 python3 -u "$script" $args 2>&1 | tee "$log" | tail -1 > /tmp/bat_last_$$
  rc=${PIPESTATUS[0]}
  last=$(cat /tmp/bat_last_$$)
  echo "BATTERY ${name} ${run} rc=${rc} :: ${last}"
  rm -f /tmp/bat_last_$$
  sleep 2
done
echo "BATTERY DONE $TAG"
