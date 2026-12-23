#!/usr/bin/env bash
# sync_daily.sh — Oracle(备份库 .60)→PG 每晚同步(定时触发, 独立 JVM, 与业务服务隔离)
#
# 用法: scripts/sync_daily.sh [表名...]   无参=全量自动发现(有用表 ~172 张: Oracle 有数据+双方主键+非死表, 动态随库变化)
#
# 定时(生产): 30 3 * * * 上面本脚本 >> work/sync.log 2>&1
#   — 03:30 是为避开每晚 dmp 重建窗口(现网 dmp 约 01:40 起重建); 若 dmp 完成时间更晚,
#     改 crontab 时间即可, 脚本内 readiness 门也会自动等待库就绪(最多 60 分钟)。
#
# 安全设计:
#   1. flock 单实例: 同一时刻只允许一个同步进程(防手工补跑与定时撞车)
#   2. 就绪门: dmp 重建期间(.60 可能 drop/导入中)——连不上/表缺失/行数异常 → 每 5 分钟重试,
#      最多 12 次; 超时退出码 2, 不碰 PG。
#   3. 退出码: 0=全 OK / 1=有表失败 / 2=源库未就绪(超时) — crontab 可接告警邮件或
#      监控探活 wb_sync_log 最新 status。
# 并行期结束后退役: 删 crontab 行即可, 业务包零改动。

JAVA21=/usr/lib/jvm/java-21-openjdk-amd64/bin/java
JAR=/home/ubuntu/github/rainbow-rcpq/rcpq-web/build/libs/rcpq-web-sync.jar
export SYNC_PG_URL="jdbc:postgresql://localhost:5432/rainbow_rcpq?reWriteBatchedInserts=true"
export SYNC_PG_USER=rcpq
export SYNC_PG_PASS=rcpq_dev
export SYNC_ORA_URL="jdbc:oracle:thin:@172.16.0.60:1521:orcl"
export SYNC_ORA_USER=ccrcpq
export SYNC_ORA_PASS=ccrc
export TZ=Asia/Shanghai

LOCK=/home/ubuntu/github/rainbow-rcpq/work/sync_daily.lock
OJDBC=/home/ubuntu/test/rainbowpq/lib/ojdbc14.jar
exec 9>"$LOCK"
flock -n 9 || { echo "$(date '+%F %T') 已有同步在跑(flock), 本次跳过"; exit 3; }

# ---- 就绪门: dmp 重建中=连不上/表空 → 等待重试 ----
PROBE_CLS=/home/ubuntu/github/rainbow-rcpq/work/SyncProbe
if [ ! -f "$PROBE_CLS.dir/SyncProbe.class" ]; then
  mkdir -p "$PROBE_CLS.dir"
  cat > "$PROBE_CLS.dir/SyncProbe.java" << 'EOF'
import java.sql.*;
public class SyncProbe {
  public static void main(String[] a) throws Exception {
    try {
      Class.forName("oracle.jdbc.driver.OracleDriver"); // ojdbc14=JDBC3, 无自动注册
      Connection c = DriverManager.getConnection(a[0], a[1], a[2]);
      ResultSet r = c.createStatement().executeQuery("SELECT count(*) FROM tc90 WHERE atc900 IS NOT NULL");
      r.next();
      if (r.getLong(1) < 10000) { System.out.println("rows=" + r.getLong(1)); System.exit(2); }
      System.out.println("ready rows=" + r.getLong(1));
      c.close();
    } catch (Exception e) {
      System.out.println("err: " + e.getMessage());
      System.exit(2);
    }
  }
}
EOF
  javac -cp "$OJDBC" -d "$PROBE_CLS.dir" "$PROBE_CLS.dir/SyncProbe.java"
fi

for i in $(seq 1 12); do
  OUT=$(java -cp "$PROBE_CLS.dir:$OJDBC" SyncProbe "$SYNC_ORA_URL" "$SYNC_ORA_USER" "$SYNC_ORA_PASS" 2>&1)
  if echo "$OUT" | grep -q "^ready"; then
    echo "$(date '+%F %T') 源库就绪($OUT), 开始同步"
    break
  fi
  echo "$(date '+%F %T') 第${i}次探测: 源库未就绪($OUT), 5 分钟后重试"
  [ "$i" = "12" ] && { echo "$(date '+%F %T') 源库 60 分钟未就绪, 放弃(退出码2)"; exit 2; }
  sleep 300
done

"$JAVA21" -Dfile.encoding=UTF-8 -jar "$JAR" "$@"
SYNC_RC=$?

# ---- 尾接序列校准=seq_sweep + seq_offset(单460 裁②·2026-12-17 + 单495 制度包③·2026-12-23)----
# 同步灌行可能把表 max 抬过 PG 序列 last_value(454 课: sweep 勘误前全量空转从未生效,
# probe405 报增 pk_tc9w 撞号实锚), 故每次同步毕跑一遍兜底(只抬不降·幂等)。
# 495 制度包③: sweep 之后增跑 seq_offset.sql 全序列幂等不回落校准——sweep 的抬越臂对
#   同步族/语义异位序列是误灌路径(tc90_id→tc90.id 误锚·tb90_atb903 混装域·495 排除清单
#   已扫清), offset 文件末 495 同步族 1e7 地板批量段=后臂定谳统一终裁(顺序必须 sweep→offset,
#   地板最后执行); offset 含 495 归一后的幂等臂(+10 蠕涨臂已削·aa92/atb903 压回臂已加卫),
#   夜跑安全。序列撞号本身仍以人工处置为主, 本步只保证地板不落后; 校准失败以独立退出码 4
#   告警, 不掩盖同步本体退出码。
echo "$(date '+%F %T') 同步退出码=$SYNC_RC, 尾接序列校准(sweep→offset)"
SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
CAL_RC=0
PGPASSWORD="$SYNC_PG_PASS" psql -h localhost -U "$SYNC_PG_USER" -d rainbow_rcpq \
  -v ON_ERROR_STOP=1 -f "$SCRIPT_DIR/db/seq_sweep.sql"
SWEEP_RC=$?
PGPASSWORD="$SYNC_PG_PASS" psql -h localhost -U "$SYNC_PG_USER" -d rainbow_rcpq \
  -v ON_ERROR_STOP=1 -f "$SCRIPT_DIR/db/seq_offset.sql"
OFFSET_RC=$?
[ "$SWEEP_RC" -ne 0 ] && echo "$(date '+%F %T') seq_sweep 失败(退出码 $SWEEP_RC)"
[ "$OFFSET_RC" -ne 0 ] && echo "$(date '+%F %T') seq_offset 失败(退出码 $OFFSET_RC)"
[ "$SWEEP_RC" -ne 0 -o "$OFFSET_RC" -ne 0 ] && CAL_RC=4
[ "$CAL_RC" -ne 0 ] && echo "$(date '+%F %T') 序列校准阶段失败(退出码 $CAL_RC)"
[ "$SYNC_RC" -ne 0 ] && exit "$SYNC_RC"
# 退出码 4 语义(回执 463 裁⑤·2026-12-17 立制; 495 扩义): 「同步 OK 但序列校准
# (sweep/offset 任一)失败」——归一为 4/0 两值。
[ "$CAL_RC" -ne 0 ] && exit 4
exit 0
