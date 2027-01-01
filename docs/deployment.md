# rainbow-rcpq 部署手册（从零到可用 · 2026-12-11 · 回执 20261211-379）

配套一键工具：**`scripts/deploy_oneclick.sh`**（本文所有手工步骤即其逐阶段拆解，两者可互校）。
业务使用面（三类 API 入口、页面操作）另见 `docs/operations-manual.md` 与 `docs/uat/UAT环境说明.md`。

## §0 适用范围与拓扑

```
旧东软 Oracle 备份库(172.16.0.60:1521/orcl, ccrcpq/ccrc)
        │  scripts/sync_daily.sh（外挂进程·与业务 JVM 隔离·每晚 03:30）
        ▼
PostgreSQL 16  rainbow_rcpq（用户 rcpq）          业务应用 Spring Boot 3 :8080
  — 表=旧库原始镜像, 两次同步之间 PG 侧只读          rcpq-web/build/libs/rcpq-web.jar
  — 新业务键用 >1e7 发号域（scripts/db/seq_offset.sql 抬段防两库撞号）   ▲
        └──────────────────────────────────────────┘
浏览器 → 静态页(Vue3/ElementPlus 已内嵌 jar 的 resources/static, 无 CDN 依赖)
```

- 并行运行期形态：旧系统照常用，新系统经**夜间同步**镜像旧数据；同步表在两次同步之间**只读不改造**（会被覆盖）。
- 本手册假设 PG 与应用同机（localhost）。分机部署用 §1 的 env 变量替换连接目标即可，步骤不变。

## §1 前置条件

| 件 | 要求 | 说明 |
|---|---|---|
| OS | Ubuntu 22.04（其他 Linux 同理） | |
| JDK 21 | `apt install openjdk-21-jdk` | **PATH 的 java 是 1.8 也没关系，编译/启动必须显式用 21**（见 §8 坑1） |
| PostgreSQL 16 | 服务端 + 客户端 | Ubuntu 22.04 需先加 PGDG 源 |
| psql/curl/python3/flock/fuser/psmisc | 常规工具 | 工具脚本会逐项自检 |
| 网络 | 能连 Oracle 备份库 172.16.0.60:1521 | 仅同步阶段需要；离线同步见 §6 |
| ojdbc14.jar | 一个文件即可 | 就绪门探针用；同步引擎本体已内嵌 ojdbc11，不依赖它 |
| 构建网络 | gradle-8.14.2（腾讯镜像）+ 依赖（阿里镜像） | 已配在 gradle wrapper 与 build 脚本；内网无外网 → 用 §4.2 构建机分离模式 |

## §2 快速路径（一键）

```bash
cd <repo 根目录>
# ① 业务库口令（必需；其余变量有默认）
export PGPASSWORD=rcpq_dev
# ② 要连旧库同步时再加（§6 细节）：
# export OJDBC14=/path/to/ojdbc14.jar
# export SYNC_ORA_URL='jdbc:oracle:thin:@172.16.0.60:1521:orcl'
# export SYNC_ORA_USER=ccrcpq SYNC_ORA_PASS=ccrc

scripts/deploy_oneclick.sh --with-sync          # 全程: 建库→迁移→补丁→编译→启动→首次同步→验证
# 或分步: scripts/deploy_oneclick.sh            # 不带 --with-sync: 先把应用跑起来, 同步后补
# 重入安全: 每阶段幂等, 重复执行已做过的步骤自动跳过; run log 落 work/deploy/ 不覆盖旧文件
```

建角色/建库一步默认走 `sudo -u postgres psql`；现场没有 postgres sudo 通道时改
`export PGSU_CMD="psql -h <dbhost> -U postgres"`（会提示输 postgres 口令）。

## §3 数据库建立（手动拆解 = 工具阶段1）

### 3.1 角色/库

```bash
sudo -u postgres psql -c "CREATE ROLE rcpq LOGIN PASSWORD 'rcpq_dev'"
sudo -u postgres psql -c "CREATE DATABASE rainbow_rcpq OWNER rcpq"
```

### 3.2 迁移 V1→V21（**手工 psql，无 Flyway**）

迁移在 `rcpq-web/src/main/resources/db/`（**不是** db/migration/），按版本序逐件应用，
失败即停（`ON_ERROR_STOP=1`）：

```bash
for f in $(ls rcpq-web/src/main/resources/db/V*.sql | sort -V); do
  echo "== $f"; PGPASSWORD=rcpq_dev psql -h localhost -U rcpq -d rainbow_rcpq \
       -v ON_ERROR_STOP=1 -f "$f" || break
done
```

- 共 23 件，**V19 有两件**（`V19__sys_import_tc9w_bp04.sql` + `V19__tc08_tc90yy_uk_w6.sql`，相互独立、先后无所谓）。
- JPA `ddl-auto: none`——**表结构全靠这批脚本**，缺件应用启动后各端点陆续报错。
- 参考终态结构：列 24582 / PK-UK 约束 523 / 序列 676 / 视图 80（§7 有复核 SQL）。

### 3.3 迁移后补丁册（按序；新库必做，一键工具自动带守卫执行）

| 序 | 文件（scripts/db/） | 内容 | 幂等 | 时机 |
|---|---|---|---|---|
| 1 | wb_audit_log.sql | 审计表+索引 | IF NOT EXISTS | **必须在应用启动前**——audit 写失败会断请求 |
| 2 | 261_defaults_fix.sql | 6 列 DEFAULT（旧库真值实锚） | SET DEFAULT 可重跑 | 与 TB90 实体 @DynamicInsert/@DynamicUpdate 配套，缺一不可 |
| 3 | 337/345/349 三组 bae_void | tb90/tb91/tb92/ac01/tc40 加逻辑删标记列 | ADD COLUMN IF NOT EXISTS | 迁移后即可 |
| 4 | seq_cc3_375.sql | 激活 seq_tb90_atb903(重锚 554) + CREATE seq_ab01_aab00a(重锚 98753169) | **非幂等** | 仅新库跑一次；重跑会把地板拉回 554/98753169（序列只进不退铁律，305 课） |
| 5 | seq_offset.sql | 全序列地板抬段（GREATEST(last_value, max+1, floor)，只进不退） | 幂等 | 首次同步**后**再跑一遍收益最大（覆盖同步进来的真实 max）；空库跑也安全 |
| 6 | column_comments.sql | 状态/代码字段值含义 COMMENT（铁律8，出处已考据） | 可重跑 | 同步后跑（注释须与真实值域对齐） |
| 7 | seq_sweep.sql | 通用序列地板兜底只抬不降 | 幂等 | 同步后 |
| 8 | migration_102_perf_indexes.sql | 性能索引 10 枚（桥单 102/104·BC-08 工资核对月键/BC-05 审核台分段/BC-03 探针面） | IF NOT EXISTS | 迁移后即可；**重建库后须重跑**（454 课：.70 漏跑=v_tb96 24s 主因·13 索引 531→544） |
| 9 | idx_perf.sql | 结算/工资域性能索引 3 枚（桥单 146·feeSettle 大单元 -78%） | IF NOT EXISTS | 同上；同步引擎不落索引故同步后仍持久 |
| 10 | 575_auth_tables.sql | 权限面四表 wb_auth_user/role/user_role/role_page（单575 登录+角色分权限） | IF NOT EXISTS | 迁移后即可 |
| 11 | 575_auth_seed.sql | 29 角色页组映射+43 账号+223 绑定 seed（口令=PBKDF2 哈希列，**无明文**） | ON CONFLICT 可重跑 | 同上；重跑会以哈希覆盖 password_hash（账号名键） |

```bash
for f in wb_audit_log 261_defaults_fix seq_offset column_comments seq_sweep migration_102_perf_indexes idx_perf; do
  PGPASSWORD=rcpq_dev psql -h localhost -U rcpq -d rainbow_rcpq -v ON_ERROR_STOP=1 \
    -f scripts/db/$f.sql || break
done
# bae_void 五表:
for t in tb90 tb91 tb92 ac01 tc40; do
  PGPASSWORD=rcpq_dev psql -h localhost -U rcpq -d rainbow_rcpq \
    -c "ALTER TABLE $t ADD COLUMN IF NOT EXISTS bae_void varchar(3) NOT NULL DEFAULT '0'"
done
# seq_cc3_375 仅当 seq_ab01_aab00a 不存在时:
PGPASSWORD=rcpq_dev psql -h localhost -U rcpq -d rainbow_rcpq -tAc \
  "SELECT to_regclass('public.seq_ab01_aab00a')" | grep -q seq || \
  PGPASSWORD=rcpq_dev psql -h localhost -U rcpq -d rainbow_rcpq -f scripts/db/seq_cc3_375.sql
```

> **重建库欠账注记（单460 裁③·2026-12-17）**：`nvl(anycompatible,anycompatible)`（V6b__views_fix.sql:2）——
> 单441 实弹定谳 local 在役库曾缺此函数（建库期早于 V6b 现形），当日已手工幂等补录；全仓 Kotlin
> 运行时 NVL SQL 面均依赖。重建库按 §3.2 全序 V1→V21 自然在册，无需单独步骤；**从旧快照翻建的库**
> 须补验：`SELECT oid::regprocedure FROM pg_proc WHERE proname='nvl'` 应含 anycompatible 形。

## §4 编译（= 工具阶段2）

```bash
JAVA_HOME=/usr/lib/jvm/java-21-openjdk-amd64 ./gradlew --no-daemon :rcpq-web:bootJar :rcpq-web:syncJar
```

- 产出两件：`rcpq-web/build/libs/rcpq-web.jar`（业务，:8080）、`rcpq-web-sync.jar`（同步引擎，命令行独立跑，见 §6）。
- **jar 重建后必须重启进程**——嵌套 jar 按需加载，热替换必 `NoClassDefFoundError`（铁律级老坑）。

### 4.2 内网无外网：构建机分离

在有网的机器上跑上面一行，把两个 jar 拷到目标服务器同一相对路径
`rcpq-web/build/libs/`，然后 `scripts/deploy_oneclick.sh --skip-build ...`。目标机仍需 JDK21（仅运行时）。

## §5 启动（= 工具阶段3）

```bash
fuser -k 8080/tcp            # 停旧进程(有才杀)
nohup /usr/lib/jvm/java-21-openjdk-amd64/bin/java \
  -jar rcpq-web/build/libs/rcpq-web.jar > work/appNN.log 2>&1 &
```

- 连接参数在 `rcpq-web/src/main/resources/application.yml`（默认 localhost:5432/rainbow_rcpq，rcpq/rcpq_dev；Oracle 备份库地址用于在库内手动补跑 `/sync/run`）。
- 不改 yml 的覆盖方式（env，Spring 标准形）：
  `SPRING_DATASOURCE_URL=jdbc:postgresql://<dbhost>:5432/rainbow_rcpq SPRING_DATASOURCE_USERNAME=... SPRING_DATASOURCE_PASSWORD=... SERVER_PORT=8081`。
- 同步功能在应用内默认关（`sync.enabled=false`）；定时同步走 §6 的**外挂进程**，退役时业务包零改动。

### 5.1 登录守卫（单575 建制；单585 改② **secure-by-default：缺省=守卫开**）

- **守卫开（缺省，配置缺席即生效）**：生效面：
  - API 五族 `/proc /interaction /import /sync /wb` 未登录 401 JSON `{"error":"未登录或会话已过期","code":-401}`；
  - 页面 `/`、`/index.html` 未登录 302 `/login.html?next=<原URL>`；已登录但 tab 不在角色页组 302 `/index.html?denied=<tab>`（前端拒绝卡）；
  - `/auth` 端点族与 `/login.html`、静态资源放行。
  - 登录=POST `/auth/login` `{username,password}`；43 账号来自 sys_org_user_unit 宇宙（t_* 测试号不入册）；角色页组映射=wb_auth_role/wb_auth_role_page seed（scripts/db/575_auth_seed.sql，推导=scripts/ddcp575/derive_role_pages.py·.60 菜单树×legacy-menu.js 双证）。
  - **验证阶段**：守卫开（缺省）时一键工具需 `WB_AUTH_USER`/`WB_AUTH_PW`（登录取 cookie 后跑 /proc 两项）；未供则 API 两项跳过（结构四数照跑，如实申报）。
- **守卫关（显式 opt-out）**：启动带 `--wb.auth.enabled=false` 或 env `WB_AUTH_ENABLED=false`（一键工具同语义）——零守卫形态，API 匿名可用，启动日志打 WARN 行（含实例端口·AuthDisabledWarn）便于识别。**本地 18081/电池实例一律显式 false**（585 后守卫关不再靠缺省）；前端 `/auth/me` 401 自动退回无守卫行为不变。
- 初始口令不经仓库传递（凭据纪律）：seed 只含 PBKDF2 哈希（`pbkdf2$120000$<saltB64>$<hashB64>`·120000 轮/16B 盐/32B 键），口令明文仅交付通道。

## §6 旧系统数据库导入（Oracle→PG 同步，= 工具阶段4）

引擎 = `rcpq-web-sync.jar`（`SyncMainKt`），外壳 = `scripts/sync_daily.sh`。
**首次导入即首次全量同步**（无参 = 自动发现全部有用表 ~172 张，约 15 分钟）。

### 6.1 现场适配（脚本头部 4 行硬编码 + 凭据）

`sync_daily.sh` 头部按本开发机写死了路径；新服务器把下面四行改成现场值（或直接用
`deploy_oneclick.sh --with-sync`，它会生成替换好的现场副本到 `work/deploy/`）：

```bash
JAVA21=/usr/lib/jvm/java-21-openjdk-amd64/bin/java          # java21 路径
JAR=/home/ubuntu/github/rainbow-rcpq/rcpq-web/build/libs/rcpq-web-sync.jar   # 改为现场仓库路径
LOCK=<现场仓库路径>/work/sync_daily.lock
OJDBC=/path/to/ojdbc14.jar                                  # 就绪门探针用
```

凭据在脚本内 `export SYNC_PG_*` / `SYNC_ORA_*` 六行，按现场改（PG 侧=rcpq/rcpq_dev，Oracle 侧=ccrcpq/ccrc）。

### 6.2 首次导入与定时

```bash
bash scripts/sync_daily.sh            # 首次全量(前台跑, 观察输出)
# 生产定时（crontab -e）——03:30 避开每晚 dmp 重建窗口(~01:40 起):
30 3 * * * /path/to/repo/scripts/sync_daily.sh >> /path/to/repo/work/sync.log 2>&1
```

- 退出码：`0`=全 OK / `1`=有表失败 / `2`=源库未就绪（dmp 重建中，就绪门每 5 分钟重试×12）/ `3`=已有同步在跑（flock 单实例）/ `4`=同步 OK 但尾接序列校准失败（seq_sweep/seq_offset 任一，单495 制度包③ 2026-12-23 起 tail=校准两连跑：sweep 通用兜底→seq_offset 全序列幂等不回落校准，地板批量段后臂定谳）。crontab 可接告警。
- **seq_sweep 已尾接进 sync_daily.sh**（单460 裁②·2026-12-17）：同步毕自动跑一遍序列地板兜底（只抬不降·幂等；454 课勘误前 sweep 全量空转从未生效、probe405 报增撞号实锚，故不再依赖人工重跑）。补丁册 5/6 之 seq_offset/column_comments 仍按 §3.3 时机人工跑（首次同步后一遍即稳，非每晚必需）。
- 库内手动补跑（人工，仅应急）：`POST /sync/run`、`GET /sync/status|tables`。

### 6.3 退役（旧系统下线时）

摘 crontab 行即可；业务包零改动。

## §7 验证清单（= 工具阶段5）

| 项 | 命令 | 通过标准 |
|---|---|---|
| 应用存活 | `curl -s http://localhost:8080/proc` | HTTP 200 |
| 过程网关清单 | 上条返回 JSON 项数 | ≥200（UAT 实测 211） |
| 交互网关清单 | `curl -s http://localhost:8080/interaction/registry` | 项数 >0 |
| 结构冻结 | 见下 SQL 四数 | 24582/523/676/80 |
| 端到端业务 | `python3 scripts/e2e_business.py` | 21 断言全过（**需已同步旧库数据，jiaq 经办人在册**） |
| 导入通道 e2e | `python3 scripts/e2e_import_sys.py` | 全过 |

结构四数复核（工具自动跑，手工版）：

```bash
psql -h localhost -U rcpq -d rainbow_rcpq -tAc "
 SELECT (SELECT count(*) FROM information_schema.columns WHERE table_schema='public')||'/'||
        (SELECT count(*) FROM information_schema.table_constraints WHERE table_schema='public'
          AND constraint_type IN ('PRIMARY KEY','UNIQUE'))||'/'||
        (SELECT count(*) FROM pg_sequences WHERE schemaname='public')||'/'||
        (SELECT count(*) FROM pg_views WHERE schemaname='public')"
```

四数不符时按 3.3 补丁册逐件核对：列数少 → bae_void 五件/261 缺；序列少 1 → seq_cc3_375 未跑；视图少 → 迁移 V6b/V8/V11 漏件。

## §8 常见坑速查（前辈踩过的，违反=浪费窗口）

1. **java 1.8 ≠ 21**：PATH 默认 java 是 1.8，编译/启动一律显式 JDK21 路径。
2. **热替换必炸**：jar 重建后必须 `fuser -k 8080/tcp` 重启进程。
3. **V19 双件**：别按"一个版本一个文件"的习惯漏掉第二件。
4. **seq_cc3_375 非幂等**：重跑=序列地板拉回旧值，后续发号与已同步数据撞号——已在册就跳过（工具自动守卫）。
5. **同步窗口**：03:30 前源库可能正被 dmp 重建，就绪门会等待；手动补跑撞上 exit 2 属预期，等窗口过再跑。
6. **同步表只读**：两次同步之间直接改 PG 同步表会被覆盖；新侧自有数据（审计、导入批次、发号）用 >1e7 键域且不在同步面。
7. **PG 事务毒化**：任一语句失败整个事务报废（不能照搬 Oracle"先试错再建"模式）。
8. **BigDecimal 比较**一律 `compareTo`（`equals` 含 scale）。
9. **逻辑删 + 审计**：删除一律 bae_void/作废标记禁物理 DELETE；写操作走 wb_audit_log 留痕（工具已建表）。

## §9 日常运维

| 事项 | 操作 |
|---|---|
| 看应用日志 | `tail -f work/appNN.log`（一键部署在 `work/deploy/app_<ts>.log`） |
| 看同步结果 | `tail work/sync.log`；查 `wb_sync_log` 最新 status；退出码接告警 |
| 更新版本 | 重建 jar → `fuser -k 8080/tcp` → 重新 nohup（§5） |
| 手动补同步 | `bash scripts/sync_daily.sh [表名…]`（flock 保证与定时互斥） |
| 应急库内同步 | `POST /sync/run`（需临时开 `sync.enabled`，用完关回） |
| 数据库重建 | drop database → §3 全流程重来（补丁册 5/6/7 放到首次同步后） |
