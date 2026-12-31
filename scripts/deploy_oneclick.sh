#!/usr/bin/env bash
# deploy_oneclick.sh — 一键部署工具(回执 20261211-379·docs/deployment.md 配套执行件)
#
# 一条命令从零到可用: 建库→迁移 V1-V21→补丁册→编译→启动→(可选)旧库首次同步→验证。
# 每阶段幂等可重入: 已初始化的库跳过迁移; 补丁带 IF NOT EXISTS/守卫;
# run log 禁覆盖(work/deploy/deploy_<ts>.log, 每次新文件)。
#
# 用法:
#   scripts/deploy_oneclick.sh [选项]
# 选项:
#   --with-sync      连做旧库首次全量同步(需 Oracle 备份库可达+ojdbc14.jar)
#   --skip-db        跳过数据库阶段(建库/迁移/补丁)
#   --skip-build     跳过编译(离线部署模式: 已有 jar 拷入 rcpq-web/build/libs/)
#   --skip-app       跳过启动阶段(不杀不停 8080 现有进程)
#   --skip-verify    跳过验证阶段
#   --apply-patches  已初始化库上重放补丁册(幂等; 默认仅新库自动应用)
#   --e2e            验证阶段追加 e2e_business.py(需已同步旧库数据, jiaq 经办人在册)
#
# 凭据一律 env 取形(勘A 家族纪律, 脚本无字面量默认):
#   必需:  PGPASSWORD            业务库口令(应用用户 $PGUSER 的密码)
#   可选:  PGHOST/PGPORT/PGDB/PGUSER   默认 localhost/5432/rainbow_rcpq/rcpq
#          PGSU_CMD               超级用户执行形, 默认 "sudo -u postgres psql"
#          APP_PORT               默认 8080
#          APP_OPTS               透传给 java -jar 的附加参数(如 "-Dserver.port=8081")
#          WB_AUTH_ENABLED        true=启动带 --wb.auth.enabled=true(单575 登录守卫·缺省 false 守卫关)
#          WB_AUTH_USER/WB_AUTH_PW 守卫开时验证阶段登录凭据(一并作 e2e 登录口令·单575)
#   --with-sync 另需:
#          OJDBC14                ojdbc14.jar 绝对路径(就绪门探针用)
#          SYNC_ORA_URL/SYNC_ORA_USER/SYNC_ORA_PASS   备份库连接(172.16.0.60:1521:orcl ccrcpq/ccrc)
#          SYNC_PG_URL/SYNC_PG_USER/SYNC_PG_PASS      默认取 PG* 同值
#
# 拓扑假设见 docs/deployment.md §0; 本脚本不写 rainbowpq 仓、不触碰 8090/8091。
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_DIR"
mkdir -p work/deploy
TS="$(date +%Y%m%d_%H%M%S)"
LOG="work/deploy/deploy_${TS}.log"
exec > >(tee -a "$LOG") 2>&1

PGHOST="${PGHOST:-localhost}"; PGPORT="${PGPORT:-5432}"
PGDB="${PGDB:-rainbow_rcpq}"; PGUSER="${PGUSER:-rcpq}"
PGSU_CMD="${PGSU_CMD:-sudo -u postgres psql}"
APP_PORT="${APP_PORT:-8080}"
APP_JAR="rcpq-web/build/libs/rcpq-web.jar"
SYNC_JAR="rcpq-web/build/libs/rcpq-web-sync.jar"
DB_MIG_DIR="rcpq-web/src/main/resources/db"
JAVA21_HOME=""

STAGE_DB=1; STAGE_BUILD=1; STAGE_APP=1; STAGE_VERIFY=1
WITH_SYNC=0; APPLY_PATCHES=0; WITH_E2E=0
for a in "$@"; do case "$a" in
  --with-sync) WITH_SYNC=1;; --skip-db) STAGE_DB=0;; --skip-build) STAGE_BUILD=0;;
  --skip-app) STAGE_APP=0;; --skip-verify) STAGE_VERIFY=0;;
  --apply-patches) APPLY_PATCHES=1;; --e2e) WITH_E2E=1;;
  *) echo "未知选项: $a"; exit 64;;
esac; done

banner() { echo; echo "════════ $* ════════"; }
need_env() { # 勘A 形: 缺 env 即报错并给出 export 模板, 不猜默认
  local miss=0
  for v in "$@"; do
    if [ -z "${!v:-}" ]; then echo "✗ 缺环境变量 $v"; miss=1; fi
  done
  if [ "$miss" = 1 ]; then
    cat <<EOF
  请先 export(模板, 值按现场填):
    export PGPASSWORD=<业务库口令>
  (--with-sync 另需)
    export OJDBC14=<ojdbc14.jar 绝对路径>
    export SYNC_ORA_URL='jdbc:oracle:thin:@172.16.0.60:1521:orcl'
    export SYNC_ORA_USER=ccrcpq SYNC_ORA_PASS=<口令>
  完整变量表见 docs/deployment.md §1。
EOF
    exit 65
  fi
}

psql_app() { PGPASSWORD="${PGPASSWORD:?}" psql -h "$PGHOST" -p "$PGPORT" -U "$PGUSER" -d "$PGDB" "$@"; }

trap 'echo "✗ 部署在第 $LINENO 行附近失败(见 $LOG)"; exit 1' ERR

# ───────────────────────── 前置检查 ─────────────────────────
banner "阶段0 前置检查"
command -v psql   >/dev/null || { echo "✗ 缺 psql (apt install postgresql-client)"; exit 66; }
command -v python3 >/dev/null || { echo "✗ 缺 python3"; exit 66; }
command -v curl   >/dev/null || { echo "✗ 缺 curl"; exit 66; }
need_env PGPASSWORD
if [ "$STAGE_BUILD" = 1 ]; then
  for d in /usr/lib/jvm/java-21-openjdk-amd64 /usr/lib/jvm/*21*; do
    [ -d "$d" ] && JAVA21_HOME="$d" && break
  done
  [ -n "$JAVA21_HOME" ] || { echo "✗ 未找到 JDK21(apt install openjdk-21-jdk 后重试)"; exit 66; }
  echo "  JDK21: $JAVA21_HOME"
fi
if [ "$WITH_SYNC" = 1 ]; then
  need_env OJDBC14 SYNC_ORA_URL SYNC_ORA_USER SYNC_ORA_PASS
  [ -f "$OJDBC14" ] || { echo "✗ OJDBC14 不存在: $OJDBC14(旧仓 rainbowpq/lib/ 或现场自带)"; exit 66; }
  command -v java  >/dev/null || { echo "✗ 同步就绪门探针需 PATH 有 java(JDK8+)"; exit 66; }
  command -v javac >/dev/null || { echo "✗ 同步就绪门探针需 PATH 有 javac(JDK8+)"; exit 66; }
  command -v flock >/dev/null || { echo "✗ 缺 flock(util-linux)"; exit 66; }
fi
echo "  前置 OK(日志: $LOG)"

# ───────────────────────── 阶段1 数据库 ─────────────────────────
if [ "$STAGE_DB" = 1 ]; then
banner "阶段1 数据库: 建库→迁移 V1-V21→补丁册"

# 1a. 角色/库(存在性检查走业务用户·pg_roles/pg_database 公共可读; 仅 CREATE 需超级用户通道)
# PGSU_CMD 是含空格的命令串, 有意分词展开(勿加引号整体引用)
PGSU=(${PGSU_CMD})
psql_pg() { PGPASSWORD="${PGPASSWORD:?}" psql -h "$PGHOST" -p "$PGPORT" -U "$PGUSER" -d postgres "$@"; }
ROLE_CHK=$(psql_pg -tAc "SELECT 1 FROM pg_roles WHERE rolname='$PGUSER'" 2>&1) || ROLE_CHK=""
if [ "$ROLE_CHK" != "1" ]; then
  echo "  建角色 $PGUSER(经超级用户通道)…"
  "${PGSU[@]}" -v ON_ERROR_STOP=1 -c "CREATE ROLE $PGUSER LOGIN PASSWORD '$PGPASSWORD'"
else
  echo "  角色 $PGUSER 已在册"
fi
DB_CHK=$(psql_pg -tAc "SELECT 1 FROM pg_database WHERE datname='$PGDB'" 2>&1) || DB_CHK=""
if [ "$DB_CHK" != "1" ]; then
  echo "  建库 $PGDB(owner=$PGUSER)…"
  "${PGSU[@]}" -v ON_ERROR_STOP=1 -c "CREATE DATABASE $PGDB OWNER $PGUSER"
else
  echo "  库 $PGDB 已在册"
fi

# 1b. 初始化探测: tb90 在册=库已初始化(V6 建表) → 跳过迁移
DB_FRESH=0
if [ "$(psql_app -tAc "SELECT to_regclass('public.tb90') IS NOT NULL")" = "t" ]; then
  echo "  库已初始化(tb90 在册)→跳过 V1-V21 迁移"
else
  DB_FRESH=1
  echo "  新库→按版本序应用迁移(共 $(ls "$DB_MIG_DIR"/V*.sql | wc -l) 个文件·V19 双件相互独立)…"
  # 380勘: sort -V 把 V6b__views_fix 排到 V6__full_schema 之前(V6b:5 SYS_CODELIST 引用
  # V6:20171 建的 WTS_CODE=依赖倒置, .70 实弹炸 relation "wts_code" does not exist)。
  # 修=V6b 摘出、V6__full_schema 之后立即补插, 其余维持 sort -V 数字序(V2<V10 正确)。
  for f in $(ls "$DB_MIG_DIR"/V*.sql | sort -V | awk '
    /V6b__views_fix/ { hold=$0; next }
    { print }
    /V6__full_schema/ { if (hold != "") { print hold; hold="" } }
    END { if (hold != "") print hold }
  '); do
    echo    "    ▶ $f"
    case "$f" in
      *seed_data*|*full_seed*)
        # 大种子导出件(.70 首部署实锚: V5 内 IKEY=71762 三行异值同键=导出噪声):
        # 文件内同键重复行历史构建即容错跳过(先到先得过渡态·同步面首全量同步即被
        # Oracle 真值覆写=重复序语义自愈)。容错面只许 duplicate key 一类错误,
        # 其余 ERROR 仍硬失败(分类门)。
        ERRLOG="work/deploy/mig_$(basename "$f" .sql).err.log"
        # 380勘: 容错支必须 autocommit(PG 事务毒化不能包事务跳错行), 逐行 fsync 慢
        # (.70 V5 实测 ~30 分钟)→ 会话级 synchronous_commit=off(仅种子会话·OS 崩溃
        # 丢尾事务=同步首全量覆盖自愈, 可接受), .70 实测压至分钟级。
        psql_app -q -c "SET synchronous_commit TO off" -f "$f" > /dev/null 2> "$ERRLOG" || true
        BAD=$(grep -c "^psql.*ERROR" "$ERRLOG" || true)
        DUP=$(grep -c "duplicate key value violates unique constraint" "$ERRLOG" || true)
        echo "      种子件: 跳过重复行 ${DUP}·其余错误 ${BAD}"
        if [ "$BAD" != "$DUP" ]; then
          echo "✗ 种子件含非重复类错误(见 $ERRLOG):"
          grep "^psql.*ERROR" "$ERRLOG" | grep -v "duplicate key" | head -5
          exit 70
        fi
        ;;
      *)
        psql_app -v ON_ERROR_STOP=1 -q -f "$f" || { echo "✗ 迁移失败: $f(库处半程态, 排查后 drop database 重建再跑)"; exit 70; }
        ;;
    esac
  done
  echo "  迁移完成"
fi

# 1c. 补丁册(新库自动; 既有库需 --apply-patches; 全部幂等·seq_cc3_375 有序列守卫)
if [ "$DB_FRESH" = 1 ] || [ "$APPLY_PATCHES" = 1 ]; then
  echo "  应用补丁册…"
  psql_app -v ON_ERROR_STOP=1 -q -f scripts/db/wb_audit_log.sql        # CREATE TABLE/INDEX IF NOT EXISTS — app 启动前必须在册(audit 写失败断请求)
  psql_app -v ON_ERROR_STOP=1 -q -f scripts/db/261_defaults_fix.sql    # 列 DEFAULT 6 处 SET DEFAULT 幂等(配套 TB90 @DynamicInsert)
  for t in tb90 tb91 tb92; do
    psql_app -q -c "ALTER TABLE $t ADD COLUMN IF NOT EXISTS bae_void varchar(3) NOT NULL DEFAULT '0'"   # 337
  done
  psql_app -q -c "ALTER TABLE ac01 ADD COLUMN IF NOT EXISTS bae_void varchar(3) NOT NULL DEFAULT '0'"   # 345
  psql_app -q -c "ALTER TABLE tc40 ADD COLUMN IF NOT EXISTS bae_void varchar(3) NOT NULL DEFAULT '0'"   # 349
  psql_app -v ON_ERROR_STOP=1 -q -f scripts/db/380_column_widening.sql  # 380勘: tc90_list.atc9wc 10→60 + ab01_child.root 48→100(V4 转写窄列·守卫只放不收)
  psql_app -v ON_ERROR_STOP=1 -q -f scripts/db/380_nine_tables.sql     # 380勘: 九张同步周边外空表(aa75/aa77/aa78/ab01_lb/tb8a/yth_dwcb/dwjf/grcb/grjf·Oracle 空表→发现面天然排除·结构收敛 121 列+9 PK·IF NOT EXISTS 幂等)
  if [ "$(psql_app -tAc "SELECT to_regclass('public.seq_ab01_aab00a') IS NULL")" = "t" ]; then
    echo "    ▶ seq_cc3_375.sql(非幂等·仅此一次: CREATE seq_ab01_aab00a+两 setval 重锚)"
    psql_app -v ON_ERROR_STOP=1 -q -f scripts/db/seq_cc3_375.sql       # 375 裁1 案A; 序列已在册则整件跳过=防地板回退(305 课)
  else
    echo "    ▶ seq_cc3_375 跳过(seq_ab01_aab00a 已在册·防 setval 回退)"
  fi
  psql_app -v ON_ERROR_STOP=1 -q -f scripts/db/seq_offset.sql          # GREATEST(last_value, max+1, floor) 只进不退(305 课形)
  psql_app -v ON_ERROR_STOP=1 -q -f scripts/db/column_comments.sql     # 铁律8: 值含义 COMMENT, 重建库后重跑
  psql_app -v ON_ERROR_STOP=1 -q -f scripts/db/seq_sweep.sql           # 通用序列地板只抬不降
  psql_app -v ON_ERROR_STOP=1 -q -f scripts/db/migration_102_perf_indexes.sql  # 单454: 性能索引 10 枚(桥单102/104·IF NOT EXISTS 幂等·册头「重建库后须重跑」——454 课: .70 漏跑=v_tb96 24s 主因)
  psql_app -v ON_ERROR_STOP=1 -q -f scripts/db/idx_perf.sql                    # 单454: 结算/工资域性能索引 3 枚(桥单146·feeSettle -78%·同步引擎不落索引故持久)
  psql_app -v ON_ERROR_STOP=1 -q -f scripts/db/575_auth_tables.sql     # 单575: 权限面四表 wb_auth_*(IF NOT EXISTS 幂等)
  psql_app -v ON_ERROR_STOP=1 -q -f scripts/db/575_auth_seed.sql       # 单575: 29 角色页组+43 账号 seed(ON CONFLICT 幂等·口令=pbkdf2 哈希列非明文)
  echo "  补丁册完成"
else
  echo "  补丁册跳过(库已初始化; 重放加 --apply-patches)"
fi
else
  banner "阶段1 数据库: 跳过(--skip-db)"
fi

# ───────────────────────── 阶段2 编译 ─────────────────────────
if [ "$STAGE_BUILD" = 1 ]; then
banner "阶段2 编译: bootJar(业务) + syncJar(同步引擎)"
export JAVA_HOME="$JAVA21_HOME"   # PATH 的 java 是 1.8, 必须显式 21(CLAUDE.md 老坑)
./gradlew --no-daemon :rcpq-web:bootJar :rcpq-web:syncJar
[ -f "$APP_JAR" ]  || { echo "✗ 未产出 $APP_JAR"; exit 71; }
[ -f "$SYNC_JAR" ] || { echo "✗ 未产出 $SYNC_JAR"; exit 71; }
echo "  $APP_JAR"
echo "  $SYNC_JAR"
else
  banner "阶段2 编译: 跳过(--skip-build·离线模式请确认两 jar 已在 rcpq-web/build/libs/)"
  [ -f "$APP_JAR" ] || { echo "✗ 离线模式缺 $APP_JAR"; exit 71; }
  # --skip-build 也必须有 JDK21(启动/同步探针要用)——379 缺陷③: 跳过编译时 JAVA21_HOME 空=启动找 /bin/java
  for d in /usr/lib/jvm/java-21-openjdk-amd64 /usr/lib/jvm/*21*; do
    [ -d "$d" ] && JAVA21_HOME="$d" && break
  done
  [ -n "$JAVA21_HOME" ] || { echo "✗ --skip-build 仍需 JDK21(apt install openjdk-21-jdk)"; exit 66; }
  echo "  JDK21: $JAVA21_HOME"
fi

# ───────────────────────── 阶段3 启动 ─────────────────────────
if [ "$STAGE_APP" = 1 ]; then
banner "阶段3 启动: 8080(nothing 热替——jar 重建必须重启进程)"
command -v fuser >/dev/null || { echo "✗ 缺 fuser(psmisc)"; exit 66; }
fuser -k "${APP_PORT}/tcp" 2>/dev/null || true
sleep 2
APP_OUT="work/deploy/app_${TS}.log"
# 单575: WB_AUTH_ENABLED=true 时带 --wb.auth.enabled=true 程序参(守卫 Filter 挂载);
# 缺省 false=守卫关(代码默认·电池舰队/既有探针兼容形态)。
AUTH_ARGS=""
if [ "${WB_AUTH_ENABLED:-false}" = "true" ]; then AUTH_ARGS="--wb.auth.enabled=true"; fi
nohup "$JAVA21_HOME/bin/java" ${APP_OPTS:-} -jar "$APP_JAR" ${AUTH_ARGS} > "$APP_OUT" 2>&1 &
APP_PID=$!
echo "  PID=$APP_PID·日志 $APP_OUT·auth=${WB_AUTH_ENABLED:-false}"
echo -n "  等待 HTTP 就绪"
for i in $(seq 1 60); do
  # /login.html 双态恒 200(守卫开时 /proc 401 不可作就绪门——单575 改形)
  if curl -sf -o /dev/null "http://localhost:${APP_PORT}/login.html"; then
    echo " OK(${i}×2s)"; break
  fi
  echo -n "."; sleep 2
  if [ "$i" = 60 ]; then echo; echo "✗ 120s 未就绪, 查 $APP_OUT 尾部:"; tail -30 "$APP_OUT"; exit 72; fi
done
else
  banner "阶段3 启动: 跳过(--skip-app)"
fi

# ───────────────────────── 阶段4 旧库首次同步(可选) ─────────────────────────
if [ "$WITH_SYNC" = 1 ]; then
banner "阶段4 旧库首次全量同步(~172 表·约 15 分钟·与业务 JVM 隔离)"
SERVER_SYNC="work/deploy/sync_daily_${TS}.sh"
sed -e "s|^JAVA21=.*|JAVA21=${JAVA21_HOME:-/usr/lib/jvm/java-21-openjdk-amd64}/bin/java|" \
    -e "s|^JAR=.*|JAR=${REPO_DIR}/${SYNC_JAR}|" \
    -e "s|^LOCK=.*|LOCK=${REPO_DIR}/work/deploy/sync_daily_${TS}.lock|" \
    -e "s|^OJDBC=.*|OJDBC=${OJDBC14}|" \
    -e "s|^export SYNC_PG_URL=.*|export SYNC_PG_URL=\"${SYNC_PG_URL:-jdbc:postgresql://${PGHOST}:${PGPORT}/${PGDB}?reWriteBatchedInserts=true}\"|" \
    -e "s|^export SYNC_PG_USER=.*|export SYNC_PG_USER=${SYNC_PG_USER:-${PGUSER}}|" \
    -e "s|^export SYNC_PG_PASS=.*|export SYNC_PG_PASS=${SYNC_PG_PASS:-${PGPASSWORD}}|" \
    -e "s|^export SYNC_ORA_URL=.*|export SYNC_ORA_URL=\"${SYNC_ORA_URL}\"|" \
    -e "s|^export SYNC_ORA_USER=.*|export SYNC_ORA_USER=${SYNC_ORA_USER}|" \
    -e "s|^export SYNC_ORA_PASS=.*|export SYNC_ORA_PASS=${SYNC_ORA_PASS}|" \
    scripts/sync_daily.sh > "$SERVER_SYNC"
chmod +x "$SERVER_SYNC"
echo "  现场适配副本: $SERVER_SYNC(硬编码四行+凭据已按 env 替换)"
SYNC_RC=0; bash "$SERVER_SYNC" || SYNC_RC=$?
echo "  同步退出码 SYNC_RC=$SYNC_RC(0=全 OK/1=有表失败/2=源库未就绪/3=单实例跳过)"
if [ "$SYNC_RC" != 0 ]; then echo "✗ 首次同步未全 OK——先排查再手动补跑(同库序列地板勿盲重放)"; exit 73; fi
echo "  同步后重放序列地板与值含义注释(幂等·只进不退)…"
psql_app -v ON_ERROR_STOP=1 -q -f scripts/db/seq_offset.sql
psql_app -v ON_ERROR_STOP=1 -q -f scripts/db/seq_sweep.sql
psql_app -v ON_ERROR_STOP=1 -q -f scripts/db/column_comments.sql
echo "  同步后置完成"
fi

# ───────────────────────── 阶段5 验证 ─────────────────────────
if [ "$STAGE_VERIFY" = 1 ]; then
banner "阶段5 验证"
VRC=0
# 单575: 守卫开时 API 验证需会话——WB_AUTH_USER/WB_AUTH_PW 供凭据则登录取 cookie;
# 未供则 API 两项跳过(如实申报, VRC 不置 1——验证主体=结构四数)。
VERIFY_CURL=(curl -sf)
if [ "${WB_AUTH_ENABLED:-false}" = "true" ]; then
  if [ -n "${WB_AUTH_USER:-}" ] && [ -n "${WB_AUTH_PW:-}" ]; then
    curl -sf -c "work/deploy/auth_cookie_${TS}.txt" -H "Content-Type: application/json" \
      -d "{\"username\":\"${WB_AUTH_USER}\",\"password\":\"${WB_AUTH_PW}\"}" \
      "http://localhost:${APP_PORT}/auth/login" > /dev/null \
      || { echo "  ⚠ 验证登录失败(账号/口令)"; VRC=1; }
    VERIFY_CURL=(curl -sf -b "work/deploy/auth_cookie_${TS}.txt")
    echo "  验证会话: ${WB_AUTH_USER}(守卫开·cookie 借用)"
  else
    echo "  ⚠ 守卫开启且未供 WB_AUTH_USER/WB_AUTH_PW——API 两项跳过(结构四数照跑)"
    VERIFY_CURL=()
  fi
fi
if [ ${#VERIFY_CURL[@]} -eq 3 ]; then
N_PROC=$("${VERIFY_CURL[@]}" "http://localhost:${APP_PORT}/proc" | python3 -c "import json,sys; print(json.load(sys.stdin)['count'])")
echo "  /proc 清单端点: ${N_PROC} 项(参考 ≥200·UAT 期 211→现役 217 随波次增长)"
N_INT=$("${VERIFY_CURL[@]}" "http://localhost:${APP_PORT}/interaction/registry" | python3 -c "import json,sys; print(json.load(sys.stdin)['count'])")
echo "  /interaction/registry: ${N_INT} 项(参考 >0·现役 687)"
[ "$N_PROC" -ge 200 ] || { echo "  ⚠ /proc 项数异常"; VRC=1; }
[ "$N_INT" -gt 0 ] || { echo "  ⚠ /interaction 清单空"; VRC=1; }
fi
echo "  /proc 清单端点: ${N_PROC} 项(参考 ≥200·UAT 期 211→现役 217 随波次增长)"
N_INT=$(curl -sf "http://localhost:${APP_PORT}/interaction/registry" | python3 -c "import json,sys; print(json.load(sys.stdin)['count'])")
echo "  /interaction/registry: ${N_INT} 项(参考 >0·现役 687)"
SNAP=$(psql_app -tAc "
  SELECT (SELECT count(*) FROM information_schema.columns WHERE table_schema='public')||'/'||
         (SELECT count(*) FROM information_schema.table_constraints WHERE table_schema='public' AND constraint_type IN ('PRIMARY KEY','UNIQUE'))||'/'||
         (SELECT count(*) FROM pg_sequences WHERE schemaname='public')||'/'||
         (SELECT count(*) FROM pg_views WHERE schemaname='public')")
echo "  结构冻结参考(列/PK-UK/序列/视图)=24582/523/676/80 · 实测=${SNAP}"
[ "$SNAP" = "24582/523/676/80" ] || { echo "  ⚠ 结构四数与参考不符——对照 docs/deployment.md §7 差异表逐段核"; VRC=1; }
if [ "$WITH_E2E" = 1 ]; then
  echo "  e2e_business.py(21 断言·需 jiaq 经办人在册)…"
  RCPQ575_PW="${WB_AUTH_PW:-}" python3 scripts/e2e_business.py || { echo "✗ e2e_business FAIL"; VRC=1; }
fi
[ "$VRC" = 0 ] && echo "  验证 PASS" || { echo "✗ 验证存在告警项(见上)"; exit 74; }
else
  banner "阶段5 验证: 跳过(--skip-verify)"
fi

banner "部署完成 ✅ (run log: $LOG)"
echo "  业务服务: http://localhost:${APP_PORT}  (同步退役=摘 crontab, 见 docs/deployment.md §9)"
echo "  定时同步(生产): crontab 加 '30 3 * * * <现场适配副本路径> >> <repo>/work/sync.log 2>&1'"
exit 0
