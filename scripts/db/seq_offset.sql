-- seq_offset.sql — 并行运行期 PG 序列抬段(防两库独立发号撞主键)
-- 2026-11-12: 同步机制配套。两库序列各自发号, 同 PK 互覆是并行运行最大的覆盖风险。
-- 方案: PG 发号段抬到 10,000,000 以上(当前业务主键最大 ~10 万段, 1e7 段余量充足)。
-- 注意: 抬段后 PG 新建业务键从 1e7 起, 跳段是刻意的、可解释的(见 five-insurance-migration.md)。
-- 若 Oracle 侧业务键未来逼近 1e7(当前 5 万级, 数十年内不会), 再抬窗口。
-- 已核对这些序列名=对应实体 @SequenceGenerator / pg_sequences(2026-11-12):
--   TC90=SEQ_TC90_ATC900, AC01=SEQ_AC01_AAC001, TB90=SEQ_TB90_ATB900, TB91=SEQ_TB91_ATB910,
--   TB93=SEQ_TB93_ATB930, TC93=SEQ_TC93_ATC930, TB97=SEQ_TB97_ATB970, TB99=SEQ_TB99_ATB990,
--   AB01=SEQ_AB01_AAB001, TC06=SEQ_TC06_ATC060, TC92=SEQ_TC92_ATC920, CE10=SEQ_CE10_ACE100,
--   TC90_YY=SEQ_TC90_YY_TC90YYID, TC90_LIST IKEY 见表核对(如为 identity 则无需抬)
-- 用法(每序列一条, ORACLE 侧同步不加表则无需改动 Oracle):
--   SELECT setval('seq_tc90_atc900', GREATEST((SELECT COALESCE(max(atc900),0)+1 FROM tc90), 10000001));
--   ... 逐序列套用, 执行前先跑右侧 SELECT max 核对当前值
-- 2026-11-12 开发库执行记录: 见 git 提交说明(逐条已跑)
-- 20261210 单305批勘A(倒退事故归因): 本块旧形 GREATEST(max+1, 地板) 缺 last_value 保险——
-- 序列现值超表内 max(克隆夹具清场删行+PRC 自耗段)时整文件重跑=序列倒退。实证: 20261210
-- 05:xx 重跑本文件, seq_tc90_atc900 209876124→209876119 倒退, 两轮 e2e_import_sys 同耗
-- 209876123/124, aa97_bg 同键双行=§11 台账断言假红。全文件统一改 :76 不回落教义形
-- (GREATEST(last_value, max+1, 地板), 幂等重跑不倒退)。
SELECT setval('seq_tc90_atc900',   GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc90_atc900),
    (SELECT COALESCE(max(atc900),0)::bigint+1 FROM tc90), 10000001), true);
SELECT setval('seq_ac01_aac001',   GREATEST((SELECT COALESCE(last_value,0) FROM seq_ac01_aac001),
    (SELECT COALESCE(max(aac001),0)::bigint+1 FROM ac01), 10000001), true);
SELECT setval('seq_tb90_atb900',   GREATEST((SELECT COALESCE(last_value,0) FROM seq_tb90_atb900),
    (SELECT COALESCE(max(atb900),0)::bigint+1 FROM tb90), 10000001), true);
SELECT setval('seq_tb91_atb910',   GREATEST((SELECT COALESCE(last_value,0) FROM seq_tb91_atb910),
    (SELECT COALESCE(max(atb910),0)::bigint+1 FROM tb91), 10000001), true);
SELECT setval('seq_tb93_atb930',   GREATEST((SELECT COALESCE(last_value,0) FROM seq_tb93_atb930),
    (SELECT COALESCE(max(atb930),0)::bigint+1 FROM tb93), 10000001), true);
SELECT setval('seq_tc93_atc930',   GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc93_atc930),
    (SELECT COALESCE(max(atc930),0)::bigint+1 FROM tc93), 10000001), true);
SELECT setval('seq_tb97_atb970',   GREATEST((SELECT COALESCE(last_value,0) FROM seq_tb97_atb970),
    (SELECT COALESCE(max(atb970),0)::bigint+1 FROM tb97), 10000001), true);
SELECT setval('seq_tb99_atb990',   GREATEST((SELECT COALESCE(last_value,0) FROM seq_tb99_atb990),
    (SELECT COALESCE(max(atb990),0)::bigint+1 FROM tb99), 10000001), true);
SELECT setval('seq_ab01_aab001',   GREATEST((SELECT COALESCE(last_value,0) FROM seq_ab01_aab001),
    (SELECT COALESCE(max(aab001),0)::bigint+1 FROM ab01), 10000001), true);
SELECT setval('seq_tc06_atc060',   GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc06_atc060),
    (SELECT COALESCE(max(atc060),0)::bigint+1 FROM tc06), 10000001), true);
SELECT setval('seq_tc92_atc920',   GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc92_atc920),
    (SELECT COALESCE(max(atc920),0)::bigint+1 FROM tc92), 10000001), true);
SELECT setval('seq_ce10_ace100',   GREATEST((SELECT COALESCE(last_value,0) FROM seq_ce10_ace100),
    (SELECT COALESCE(max(ace100),0)::bigint+1 FROM ce10), 10000001), true);
SELECT setval('seq_tc90_yy_tc90yyid', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc90_yy_tc90yyid),
    (SELECT COALESCE(max(tc90yyid),0)::bigint+1 FROM tc90_yy), 10000001), true);
-- 2026-11-18 W5b: seq_aa97_aaa970 首次启用(基数导入提交发号), 由 V16__aa97_uk_w5b.sql 自动抬段
--   (aa97 不在同步集合无覆盖风险, 抬段仅为键空间可解释; aa97_bp.id 由导入面显式指定不走序列)
-- 2026-11-21 W7: 通用导入通道(/import/sys)接入时发现 bp 族批次表序列漏抬——
-- 六序列全停在迁移数据段内(seq_tc90_id=174407 撞 tc90_bp 迁移行, bp2 序列 51119 < 表内 max 51222),
-- 首次 Excel 上传即主键冲突。bp 批次表 id 为 varchar, 需 ::bigint 转。逐条已跑(2026-11-21):
SELECT setval('seq_tc90_id',     GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc90_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tc90_bp), 10000001), true);
SELECT setval('seq_tc90_bp1_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc90_bp1_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tc90_bp1), 10000001), true);
SELECT setval('seq_tc90_bp2_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc90_bp2_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tc90_bp2), 10000001), true);
SELECT setval('seq_tc90_bp3_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc90_bp3_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tc90_bp3), 10000001), true);
SELECT setval('seq_tc90_bp4_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc90_bp4_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tc90_bp4), 10000001), true);
SELECT setval('seq_ac01_gx_id',  GREATEST((SELECT COALESCE(last_value,0) FROM seq_ac01_gx_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM ac01_gx), 10000001), true);
-- 同坑未接: tc90_imp 模板(→TC90_IMP 表)无 ID 序列配置, 导入报"未配置目标表ID序列"(见 import-channel.md)
-- 2026-11-21 W7 重大修正: seq_tb91_atb910 抬段窗口失效——tb91 在每日同步集合, Oracle 侧键
-- 已发到 27,152,330(远超 2026-11-12 设想的"5 万级"), PG 从 1e7 发号直接撞同步行
-- (2026-11-21 06:22 同步行 27152330 > PG seq 27151966, /proc 员工导入提交 500 实证)。
-- 修正: PG 键段抬到 5e7(Oracle 27M 之上的不相交段, Oracle ~1.5 万/日, 余量数年)。
-- 其余 11 序列复核(2026-11-21): 表内 max 全部 ≤1e7+82(PG 自发号), 无同病。
-- 教训: 凡在同步集合的表, 抬段前必查 Oracle 侧实际键域(备份库 max), 不能按 1e7 一刀切。
SELECT setval('seq_tb91_atb910', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tb91_atb910),
    (SELECT COALESCE(max(atb910),0)::bigint+1 FROM tb91), 50000001), true); -- 305批勘A: 绝对 setval→不回落(下方 :119 同序列后段再抬一次, 尾段为准)
-- 2026-11-21 W7 续: seq_tc90_qdls_id 同病(续签提交写 TC90_QDLS 主键撞迁移行, appCode=-1
-- "记录合同签订历史出错" 实证), 抬段同规则。逐条已跑(2026-11-21):
SELECT setval('seq_tc90_qdls_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc90_qdls_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tc90_qdls), 10000001), true);
-- 2026-11-21 W7 专项五套批次表序列接入(/import/sys tc04/05/06/07/td04_bp, hbm 权威=SEQ_TC0x_ID):
-- seq_tc05_id(34317<max34360 落后)/seq_tc06_id(从未调用, next=1 撞 max102)/seq_tc07_id(65663<max70638)
-- 三例同病, 统一抬段(逐条已跑):
SELECT setval('seq_tc04_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc04_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tc04_bp), 10000001), true);
SELECT setval('seq_tc05_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc05_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tc05_bp), 10000001), true);
SELECT setval('seq_tc06_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc06_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tc06_bp), 10000001), true);
SELECT setval('seq_tc07_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc07_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tc07_bp), 10000001), true);
SELECT setval('seq_td04_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_td04_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM td04_bp), 10000001), true);
-- 2026-11-21 W7 三银行到账批次表接入(/import/sys tb97_bp/bp01/bp02, hbm 权威=SEQ_TB97_BP*_ID):
-- bp 4824<max4843 / bp01 33142<max33429 均落后(撞迁移行), bp02 恰好齐平。统一抬段(已跑):
SELECT setval('seq_tb97_bp_id',   GREATEST((SELECT COALESCE(last_value,0) FROM seq_tb97_bp_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tb97_bp), 10000001), true);
SELECT setval('seq_tb97_bp01_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tb97_bp01_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tb97_bp01), 10000001), true);
SELECT setval('seq_tb97_bp02_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tb97_bp02_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tb97_bp02), 10000001), true);
-- 2026-11-26 §5.1 tc9w_bp04 市医保回盘线接入(/import/sys tc9w_bp04 统一引擎 + /wb/hz/import-bp
-- 定制通道, 两通道共用同一对序列, 都是 nextval)。两序列停在 Oracle 同步行段内:
--   seq_tc9w_bp04_id=965239 < 表内 max(id) 971840, seq_sys_baz002=9761839 < tc9w 族 baz002
--   全局 max 9824802(tc9w; tc9w_bp04 自身 9818010/tc9w_bp 9815785/tc9u 9815215/tc9w2 9804766),
--   首传即主键/批次键冲突(2026-11-26 e2e 实证 duplicate key pk_tc9w_bp04)。
-- 同步归属勘正(2026-11-26, work/sync.log 实证 TC9W_BP04 read=523368 upsert=523368): 每晚同步
-- 为全量自动发现 ~172 表(sync_daily.sh 无参模式), 含全部 bp 批次表族——OracleSyncJob 头注释
-- "TC9W_BP 系列不在同步集合"过时, GET /sync/tables 的 21 表仅是静态 specs 子集。TC9W_BP04
-- 202611 域的 6605 行即 Oracle 生产中月状态(ace10a='3')经同步进来, 零消耗 PG 序列——
-- 同步表抬段铁律(先查 Oracle 键域)适用:
--   id 序列: Oracle 本表键域 ~97 万, 月增 ~7 千(月度回盘批量) → 1e7 地板余量百月级, 沿用 1e7;
--   baz002 序列: 多表共享发号器, Oracle SYS_BAZ002 现 ~985 万且距 1e7 仅 ~18 万(月增数万,
--   数月即到) → 按 tb91 先例(Oracle 27M→5e7)抬 5e7 不相交段。
-- 形态=不回落式抬段(GREATEST 含序列现值, 幂等重跑不倒退)。
SELECT setval('seq_tc9w_bp04_id', GREATEST((SELECT last_value FROM seq_tc9w_bp04_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tc9w_bp04), 10000001));
SELECT setval('seq_sys_baz002', GREATEST((SELECT last_value FROM seq_sys_baz002),
    (SELECT COALESCE(max(baz002),0)::bigint+1 FROM tc9w), 50000001));

-- 2026-11-27 BC-11(桥单 033, e2e_bc11_wage_dict WZ-04 实证): seq_aa99_aaa990 停在 1,
-- 表内 max(aaa990)=2(同步行零耗序列), 首发 INSERT 即 pk_aa99 撞号(旧侧卷49 "首次批内
-- 重复配号怪癖"同族)。字典族按 Oracle 键域极小(个位~十位), 1e7 地板即可(无共享发号器)。
SELECT setval('seq_aa99_aaa990', GREATEST((SELECT last_value FROM seq_aa99_aaa990),
    (SELECT COALESCE(max(aaa990),0)::bigint+1 FROM aa99), 10000001));

-- 2026-11-27 BC-09(桥单 034, e2e_bc09_settle 实证): 结算族三序列落后表 max 同族病
-- (tb96 42784<43293 / tb9a 40401<40926 / tc07 5140475<5292056, 同步行零耗序列),
-- 生成费用清单 TB96 自插头首插即撞 pk。Oracle 键域: tb96~4.3万/tb9a~4.1万/tc07~530万
-- → 统一 1e7 地板(余量足够, tc07 月增~万级)。形态=不回落式抬段(幂等)。
SELECT setval('seq_tb96_atb960', GREATEST((SELECT last_value FROM seq_tb96_atb960),
    (SELECT COALESCE(max(atb960),0)::bigint+1 FROM tb96), 10000001));
SELECT setval('seq_tb9a_atb9a0', GREATEST((SELECT last_value FROM seq_tb9a_atb9a0),
    (SELECT COALESCE(max(atb9a0),0)::bigint+1 FROM tb9a), 10000001));
SELECT setval('seq_tc07_atc070', GREATEST((SELECT last_value FROM seq_tc07_atc070),
    (SELECT COALESCE(max(atc070),0)::bigint+1 FROM tc07), 10000001));

-- 2026-11-30 BC-08(桥单 20261130-049, e2e_bc08_tax_huipan 首跑 pk_tc30 撞号 500 实证):
-- 税务回盘族三序列落后/贴线同族病(tc30_atc300 960282<max 961242 首插即撞 / tc31_atc310
-- 27561 仅高于 max 17 / tc32_atc320 461 仅高 4, 同步行零耗序列)。Oracle 键域(=PG 同步 max
-- 证据): tc30~96万/tc31~2.8万/tc32~460 → 1e7 地板余量充足。不回落式抬段(幂等)。
SELECT setval('seq_tc30_atc300', GREATEST((SELECT last_value FROM seq_tc30_atc300),
    (SELECT COALESCE(max(atc300),0)::bigint+1 FROM tc30), 10000001));
SELECT setval('seq_tc31_atc310', GREATEST((SELECT last_value FROM seq_tc31_atc310),
    (SELECT COALESCE(max(atc310::numeric),0)::bigint+1 FROM tc31), 10000001));
SELECT setval('seq_tc32_atc320', GREATEST((SELECT last_value FROM seq_tc32_atc320),
    (SELECT COALESCE(max(atc320),0)::bigint+1 FROM tc32), 10000001));
-- 同批 seq_sys_baz001(员工导入造新人三配号之一): 13331249 < ac01.baz001 max 13407806。
-- 共享发号器键域考据(铁律: 抬段前扫全库该列 max): baz001 列全库 max=65470980(aa73;
-- sys_err_log/ce10 同族 6510 万)——Oracle SYS_BAZ001 实发域已过 6500 万, 5e7 段必撞
-- (比 tb91 27M→5e7 先例更高的域)。抬 1e8 不相交段(65.5M→1e8 余量 34.5M, 发号低频)。
SELECT setval('seq_sys_baz001', GREATEST((SELECT last_value FROM seq_sys_baz001),
    (SELECT COALESCE(max(baz001),0)::bigint+1 FROM ac01), 100000001));

-- 2026-11-30 BC-08 回归面(同日第二例): seq_tb91_atb910 50000004 < tb91 max 50000195——
-- 各波 e2e 夹具以显式 5e7 段键写 tb91(bc41/bc47 族), 挤到发号器前面; 业务 e2e 员工导入
-- 提交(insert tb91)首插即撞 pk_tb91(500 实证)。不回落式抬段(幂等), 段位不变(Oracle 27M 外)。
SELECT setval('seq_tb91_atb910', GREATEST((SELECT last_value FROM seq_tb91_atb910),
    (SELECT COALESCE(max(atb910),0)::bigint+1 FROM tb91), 50000001));

-- ══ ④ CREATE 段×setval 段互斥声明(2026-12-23 单495 制度包④·注释形) ══
-- 本文件两族语句职责互斥, 不可互替:
--   CREATE 段(BC-12/056 等.CREATE SEQUENCE IF NOT EXISTS ... START 1e7) = 缺则建——
--     已存在时 IF NOT EXISTS 静默跳过, 不校准现值;
--   setval 段(其余全部 GREATEST 臂) = 在则抬——序列必须已存在, 只抬不降幂等。
-- 互斥后果: 只留 CREATE→存量库现值永不校准(495 实锚: START 1e7 被 277 抬越式臂压回旧段
--   tc30_bp01/tc30_bp02/tc30_bp03/tc93_db/tc93_ss 五例); 只留 setval→新库缺序列首臂即报错。
-- 多臂并存定谳规则 = 文件 TOP→BOTTOM 顺序执行·后臂定谳: BC-12/056 建段后若上方 277 抬越式
--   臂(无地板)再跑, 会把新建序列压回旧段——故文件末设 495 同步族 1e7 地板批量段统一终裁
--   (夜跑顺序 sync_daily.sh=sweep→本文件, 本文件末臂最后执行)。
-- 普查工具: scripts/db/seq_sweep_parse_census.sql(656 序列 verdict 分账, 每序列目标表/列
--   存在性+现值; 排除清单分账见 seq_sweep.sql 头注)。

-- 20261130 BC-12(桥单 050): seq_tc93_db_id/seq_tc30_bp01/02/03_id 四序列缺失(旧侧用共享
-- SEQ_ID 发 bp 批次 id, 新侧 hbm 权威=per-table 序列名, /import/sys idSeq 同口径)——
-- 全部新建 1e7 地板(表内 max: bp01 298647/bp02 157540/bp03 0/tc93_db 17392, 全在旧段)。
CREATE SEQUENCE IF NOT EXISTS seq_tc93_db_id START 10000001;
CREATE SEQUENCE IF NOT EXISTS seq_tc30_bp01_id START 10000001;
CREATE SEQUENCE IF NOT EXISTS seq_tc30_bp02_id START 10000001;
CREATE SEQUENCE IF NOT EXISTS seq_tc30_bp03_id START 10000001;

-- 20261130 桥单 056(税务工作台): 税务回盘五件接入 /import/sys 引擎, idSeq 接线时发现
-- 五序列全缺(同 BC-12 四序列族, 旧 SEQ_ID 共享发号器→新 hbm per-table 权威):
-- seq_tc30_id/seq_tc30_bp04_id/seq_tc31_id/seq_tc32_id/seq_tc93_ssbp_id。
-- 表内 max: 1490950/182284/27847/0/40332 全在旧段 → 1e7 地板。
CREATE SEQUENCE IF NOT EXISTS seq_tc30_id START 10000001;
CREATE SEQUENCE IF NOT EXISTS seq_tc30_bp04_id START 10000001;
CREATE SEQUENCE IF NOT EXISTS seq_tc31_id START 10000001;
CREATE SEQUENCE IF NOT EXISTS seq_tc32_id START 10000001;
CREATE SEQUENCE IF NOT EXISTS seq_tc93_ssbp_id START 10000001;

-- 20261130 桥单 056 续(批次探测误中实证): seq_ce10_ace100 落后于"批次表家族"的 ace100
-- 全家 max(旧 e2e 残行 tb97_bp@10000765 恰撞今日新发号)——家族 20 表 ace100 max=10000768
-- > 序列 10000765。教训: ce10 大扫描漏了消费面, ace100 的 max 要跨全部 bp 批次表族取。
-- 不回落式抬段(幂等), 家族 20 表全联取 max。
-- 380勘: 原形两缺陷净链实弹——①last_value 无 COALESCE(RESTART 后 NULL, 281 课) ②内层
-- GREATEST 出 numeric 撞不上 setval(regclass,bigint)=function setval(unknown,numeric) does not exist;
-- 照 :42 工作形修(COALESCE+::bigint+1)。净链逐条实弹再逮 4 条同病(MAX(x) 无 ::bigint 毒化
-- GREATEST 型→setval(unknown,numeric) 不存在: seq_tc93_check_checkid/seq_tc93_pjgz_id/
-- seq_tc8m_atc8m0/seq_sys_baz002@tc8m), 一并 ::bigint 修。
SELECT setval('seq_ce10_ace100', GREATEST((SELECT COALESCE(last_value,0) FROM seq_ce10_ace100),
    (SELECT GREATEST(
      (SELECT COALESCE(max(ace100),0) FROM tc90_bp),(SELECT COALESCE(max(ace100),0) FROM tc90_bp1),
      (SELECT COALESCE(max(ace100),0) FROM tc90_bp2),(SELECT COALESCE(max(ace100),0) FROM tc90_bp3),
      (SELECT COALESCE(max(ace100),0) FROM tc90_bp4),(SELECT COALESCE(max(ace100),0) FROM tc93_bp1),
      (SELECT COALESCE(max(ace100),0) FROM tb97_bp),(SELECT COALESCE(max(ace100),0) FROM tb97_bp01),
      (SELECT COALESCE(max(ace100),0) FROM tb97_bp02),(SELECT COALESCE(max(ace100),0) FROM tb99_bp),
      (SELECT COALESCE(max(ace100),0) FROM tc04_bp),(SELECT COALESCE(max(ace100),0) FROM tc05_bp),
      (SELECT COALESCE(max(ace100),0) FROM tc06_bp),(SELECT COALESCE(max(ace100),0) FROM tc07_bp),
      (SELECT COALESCE(max(ace100),0) FROM td04_bp),(SELECT COALESCE(max(ace100),0) FROM tc30_bp),
      (SELECT COALESCE(max(ace100),0) FROM tc30_bp04),(SELECT COALESCE(max(ace100),0) FROM tc31_bp),
      (SELECT COALESCE(max(ace100),0) FROM tc32_bp),(SELECT COALESCE(max(ace100),0) FROM tc93_ssbp)
    )::bigint+1), 10000001), true);

-- ===== 桥单 20261130-060 B6-2 工资域: 序列抬段(表 max 实扫, e2e 撞号修复) =====
-- 495 制度包③勘形(2026-12-23): 本段四臂原形 GREATEST(...)+10 每执行一次净 +10(夜跑化后
-- =+10/晚蠕涨非幂等), 统一归一为纯 GREATEST 教义形(+10 起步余量语义由 459/281/288 臂的
-- 1e7/5e7 地板取代·文件后臂定谳见文件末 495 批量段)。
SELECT setval('seq_tc93_check_checkid', GREATEST(
  (SELECT COALESCE(last_value,0) FROM seq_tc93_check_checkid),
  (SELECT COALESCE(MAX(checkid),0)::bigint FROM tc93_check), 166608::bigint));
SELECT setval('seq_tc93_pjgz_id', GREATEST(
  (SELECT COALESCE(last_value,0) FROM seq_tc93_pjgz_id),
  (SELECT COALESCE(MAX(id),0)::bigint FROM tc93_pjgz), 1));
SELECT setval('seq_tc8m_atc8m0', GREATEST(
  (SELECT last_value FROM seq_tc8m_atc8m0),
  (SELECT COALESCE(MAX(atc8m0),0)::bigint FROM tc8m), 36732::bigint));
SELECT setval('seq_sys_baz002', GREATEST(
  (SELECT last_value FROM seq_sys_baz002),
  (SELECT COALESCE(MAX(baz002),0)::bigint FROM tc8m)));

-- 2026-12-01 B6-4(桥单 064): seq_tb98_atb980 落后(3439<Oracle max 3495, 同步行零耗序列病同族)
-- → 统一 1e7 地板(seq_tb9a 已在册同款, 幂等不回落)
SELECT setval('seq_tb98_atb980', GREATEST((SELECT last_value FROM seq_tb98_atb980),
    (SELECT COALESCE(max(atb980),0)::bigint+1 FROM tb98), 10000001));

-- 2026-12-04 桥单141(回执 140 验收纠错指令): tb99_bp 发票导入通道接入(/import/sys 引擎 idSeq
-- 补缺=seq_tb99_id, 回执 140 §二-1), 该序列停在同步域(last=1098, tb99_bp id 域 1..1092 与
-- Oracle 活跃发号域重叠)——违 W7 "同步集合序列必须硬抬"条款, 对齐上方 seq_tb97_bp_id 先例
-- 抬 1e7 段(2026-12-04 已跑: setval 1098→10000001, 纯前向修正无迁移):
SELECT setval('seq_tb99_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tb99_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tb99_bp), 10000001), true); -- 305批勘A: max+1 形→不回落

-- 2026-12-08 251 波(W1 GRIDS 族实弹·第 5 真发现): GRIDS 参数表族六序列未抬段——249 件1
-- 修复「发号通路」后立即暴露「发号起点」缺口: 序列 last_value=NULL/低位, 存量 pk=同步真实域
-- (aa94 max=755/aa95 max=99000001/aa98 max=524), 首发 INSERT 即 pk 撞号(探针 TDGB duplicate
-- pk_aa94 Key(aaa940)=(755) 实证; BC-11 seq_aa99 同病先例见上段)。抬段=新业务键 1e7 段起
-- (全库先例); aa95 存量在 99e6 段 GREATEST 取 99000002。发号通路(249 件1)+发号起点(本段)
-- 两半齐才成立; 249 复验 aaa921=9 侥幸越过存量 '1'/'2' 系障碍期消耗推动, 非设计保证。
SELECT setval('seq_aa94_aaa940', GREATEST((SELECT COALESCE(last_value,0) FROM seq_aa94_aaa940),
    (SELECT COALESCE(max(aaa940),0)::bigint+1 FROM aa94), 10000000::bigint));
SELECT setval('seq_aa95_aaa950', GREATEST((SELECT COALESCE(last_value,0) FROM seq_aa95_aaa950),
    (SELECT COALESCE(max(aaa950),0)::bigint+1 FROM aa95), 10000000::bigint));
SELECT setval('seq_aa98_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_aa98_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM aa98), 10000000::bigint));
SELECT setval('seq_aa99_aaa990', GREATEST((SELECT COALESCE(last_value,0) FROM seq_aa99_aaa990),
    (SELECT COALESCE(max(aaa990),0)::bigint+1 FROM aa99), 10000001::bigint));
-- aa92 特例(2026-12-08 251 波同日勘误): aaa921=varchar(3)=旧 Oracle NUMBER(3,0) 列域忠实
-- (存量 '1'/'2'; 1e7 段发号 '10000001' 8 字超列域 value too long varchar(3) 实证)——
-- 只抬越存量 max, 不设 1e7 地板; 发号域上限 999 系旧列域固有, 忠实保留。
-- 重置口径(可重复执行): 直接 setval 3+is_called=false——先前误抬 1e7 的 last_value 须显式
-- 压回(GREATEST 口径会被污染 last 顶住), 重置后 nextval=3 越存量 '1'/'2'。
-- G2 备案结案(253 §三.2·回执 252 候裁): varchar(3) 列域忠实保持现状, 扩域=改造清单候选
-- 待用户裁决(I022-tdgj.md §⑬ 同日补记)。
-- 495 制度包③勘形(2026-12-23): 原裸 setval(3,false) 夜跑化后会把合法续发(3,4..999)每晚压回
-- 3=撞已发行, 加污染态卫(仅 last_value 越列域 1..999 时压回=251 课原语义, 稳态 no-op)。
DO $$ BEGIN
  IF COALESCE((SELECT last_value FROM seq_aa92_aaa921), 0) NOT BETWEEN 1 AND 999 THEN
    PERFORM setval('seq_aa92_aaa921', 3, false);
  END IF;
END $$;
-- ab06 发号地板(2026-12-08 251 波同日补): azab 修改腿 auditAb06 改 JPA @GeneratedValue 发号
-- (手工 nextSeq 预置 id→Hibernate6 判 detached persist 炸, 已根除)后, PG seq_ab06_id 落后
-- max(id) 一步(11-26 旧行 4470/4471 系 nextSeq 助手发号未推序列)→nextval=4471 撞存量行
-- (duplicate pk_ab06 Key(id)=(4471) 实证)。AB06 系 Oracle 同步表(旧 PRC 在旧库续写)→
-- PG 侧新键 1e7 段起防两库撞号(全库惯例)。
SELECT setval('seq_ab06_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_ab06_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM ab06), 10000000::bigint));

-- tc95_bp 批次发号地板(2026-12-08 255 波真发现第11·probe_write_W4 S11 实弹复现):
-- seq_tc95_id=1595355 落后 max(id)=1605710 达 10355 号 → 工资 Excel 上传通道
-- (POST /import/sys/tc95_bp → 引擎 INSERT tc95_bp id=nextval)必撞 pk_tc95_bp
-- "Key (id)=(1595355) already exists" 实证。bc62 直插显式键(20990931-32)绕开发号器
 -- 故未暴露 = 生产即坏面。按 seq_td04_id 同款抬 1e7 段(批次表族惯例·防两库撞号)。
SELECT setval('seq_tc95_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc95_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tc95_bp), 10000001::bigint));

-- ══ 277 批补册(2026-12-09·指导方裁=seq_offset 九序列缺口顺手件补册·不需呈用户) ══
-- 探针 preflight 自愈形制成文(W7 波 probe_write_W7.py seq_floor_heal 清单全量 34 序列):
-- 形制=GREATEST(last_value, max(列)) 抬越式(非 1e7 跳段——主表序列忠实续写旧域,
-- 每晚同步覆盖主表数据但序列是 PG 侧独立对象·dmp 重置只影响 .60 侧);
-- 与上段 1e7 段形制的分工: 批次表族(id 列·同部发号器)=1e7 跳段; 主表业务键列
-- (atc040/atc300 族)=抬越式(新端 proc 忠实走同序列, 落后即撞 pk[255 课实弹],
-- preflight/本册任一先跑即愈)。可重复执行幂等。
-- 清单=tax 域 8+专项 5+hz 名册六表+回盘桶九表+tc90_yy/tc08/tc09/aa97_bg/ac01(34 全录)。
SELECT setval('seq_tc05_atc050', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc05_atc050),
    (SELECT COALESCE(max(atc050),0)::bigint FROM tc05)), true);
SELECT setval('seq_tc06_atc060', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc06_atc060),
    (SELECT COALESCE(max(atc060),0)::bigint FROM tc06)), true);
SELECT setval('seq_tc07_atc070', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc07_atc070),
    (SELECT COALESCE(max(atc070),0)::bigint FROM tc07)), true);
SELECT setval('seq_td04_atd040', GREATEST((SELECT COALESCE(last_value,0) FROM seq_td04_atd040),
    (SELECT COALESCE(max(atd040),0)::bigint FROM td04)), true);
SELECT setval('seq_tc30_atc300', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc30_atc300),
    (SELECT COALESCE(max(atc300),0)::bigint FROM tc30)), true);
SELECT setval('seq_tc31_atc310', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc31_atc310),
    (SELECT COALESCE(max(atc310::bigint),0)::bigint FROM tc31)), true);
SELECT setval('seq_tc30_bp01_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc30_bp01_id),
    (SELECT COALESCE(max(id),0)::bigint FROM tc30_bp01)), true);
SELECT setval('seq_tc30_bp02_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc30_bp02_id),
    (SELECT COALESCE(max(id),0)::bigint FROM tc30_bp02)), true);
SELECT setval('seq_tc30_bp03_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc30_bp03_id),
    (SELECT COALESCE(max(id),0)::bigint FROM tc30_bp03)), true);
SELECT setval('seq_tc93_ss_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc93_ss_id),
    (SELECT COALESCE(max(id),0)::bigint FROM tc93_ss)), true);
SELECT setval('seq_tc93_db_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc93_db_id),
    (SELECT COALESCE(max(id),0)::bigint FROM tc93_db)), true);
SELECT setval('seq_tc32_atc320', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc32_atc320),
    (SELECT COALESCE(max(atc320),0)::bigint FROM tc32)), true);
SELECT setval('seq_ac01_aac001', GREATEST((SELECT COALESCE(last_value,0) FROM seq_ac01_aac001),
    (SELECT COALESCE(max(aac001),0)::bigint FROM ac01)), true);
SELECT setval('seq_tc9w_atc9w0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9w_atc9w0),
    (SELECT COALESCE(max(atc9w0),0)::bigint FROM tc9w)), true);
SELECT setval('seq_tc9w1_atc9w0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9w1_atc9w0),
    (SELECT COALESCE(max(atc9w0),0)::bigint FROM tc9w1)), true);
SELECT setval('seq_tc9w2_atc9w0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9w2_atc9w0),
    (SELECT COALESCE(max(atc9w0),0)::bigint FROM tc9w2)), true);
SELECT setval('seq_tc9w3_atc9w0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9w3_atc9w0),
    (SELECT COALESCE(max(atc9w0),0)::bigint FROM tc9w3)), true);
SELECT setval('seq_tc9w4_atc9w0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9w4_atc9w0),
    (SELECT COALESCE(max(atc9w0),0)::bigint FROM tc9w4)), true);
SELECT setval('seq_tc9u_atc9u0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9u_atc9u0),
    (SELECT COALESCE(max(atc9u0),0)::bigint FROM tc9u)), true);
SELECT setval('seq_tc9w_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9w_id),
    (SELECT COALESCE(max(id),0)::bigint FROM tc9w_bp)), true);
SELECT setval('seq_tc9w_bp01_atc9w0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9w_bp01_atc9w0),
    (SELECT COALESCE(max(id),0)::bigint FROM tc9w_bp01)), true);
SELECT setval('seq_tc9w_bp02_atc9u0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9w_bp02_atc9u0),
    (SELECT COALESCE(max(id),0)::bigint FROM tc9w_bp02)), true);
SELECT setval('seq_tc9w_bp04_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9w_bp04_id),
    (SELECT COALESCE(max(id),0)::bigint FROM tc9w_bp04)), true);
SELECT setval('seq_tc9w_bp06_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9w_bp06_id),
    (SELECT COALESCE(max(id),0)::bigint FROM tc9w_bp06)), true);
SELECT setval('seq_tc9w_bp07_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9w_bp07_id),
    (SELECT COALESCE(max(id),0)::bigint FROM tc9w_bp07)), true);
SELECT setval('seq_tc9w_bp08_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9w_bp08_id),
    (SELECT COALESCE(max(id),0)::bigint FROM tc9w_bp08)), true);
SELECT setval('seq_tc9w_bp09_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9w_bp09_id),
    (SELECT COALESCE(max(id),0)::bigint FROM tc9w_bp09)), true);
SELECT setval('seq_tc9w_bp10_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9w_bp10_id),
    (SELECT COALESCE(max(id),0)::bigint FROM tc9w_bp10)), true);
SELECT setval('seq_tc9u_bp01_atc9u0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9u_bp01_atc9u0),
    (SELECT COALESCE(max(atc9u0),0)::bigint FROM tc9u_bp01)), true);
SELECT setval('seq_tc9u_bp02_atc9u0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9u_bp02_atc9u0),
    (SELECT COALESCE(max(atc9u0),0)::bigint FROM tc9u_bp02)), true);
SELECT setval('seq_tc9u_bp03_atc9u0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9u_bp03_atc9u0),
    (SELECT COALESCE(max(atc9u0),0)::bigint FROM tc9u_bp03)), true);
SELECT setval('seq_tc90_yy_tc90yyid', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc90_yy_tc90yyid),
    (SELECT COALESCE(max(tc90yyid),0)::bigint FROM tc90_yy)), true);
SELECT setval('seq_tc08_atc080', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc08_atc080),
    (SELECT COALESCE(max(atc080),0)::bigint FROM tc08)), true);
SELECT setval('seq_tc09_atc090', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc09_atc090),
    (SELECT COALESCE(max(atc090),0)::bigint FROM tc09)), true);

-- 20261209 281批(P1 生成可结算单元实弹·probe_ddcp281_p14 SP0a preflight): seq_tc8m_atc8m0
-- 原值 37705(旧段) 未抬·TC8M 同步 max 37690——P1 生成行落旧段不可清场, 抬 1e7 保留域
-- (255 preflight 自愈范式·探针已实测执行 RESTART, 此处补册=重建库后重跑脚本同效)。
SELECT setval('seq_tc8m_atc8m0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc8m_atc8m0),
    (SELECT COALESCE(max(atc8m0),0)::bigint FROM tc8m), 10000001), true);

-- 20261210 单301批(T3 结算窗族 bz 键实弹前自勘两连中之一): seq_tc93_bz_id=3424 落后表内
-- max(id)=3480(Oracle TC93_BZ count=491 max_id=3480·序列 SEQ_TC93_BZ_ID last_number=3484,
-- work/ddcp301/ora_tc93bz_id301.log 实拍)——工资社保结算窗「备注说明」新增键(REQ-87d607c7
-- →TC93_BZ INSERT)首插即撞 pk。TC93_BZ 键域 ~3500 极小 → 1e7 地板(全库惯例·防两库撞号)。
-- 不回落式抬段(幂等)。
SELECT setval('seq_tc93_bz_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc93_bz_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tc93_bz), 10000001), true);

-- 20261210 单305批(T1 I023 P3 df 明细域+弹窗 4 写键实弹前自勘): seq_aa80_aaa800=1081/
-- seq_aa81_aaa810=1441 落旧段未抬(Oracle 侧 49 册 2026-11-25 实配号 1054·PG 侧迁移种子
-- 后两库并行各自耗段=撞号风险)——AA80 模板/AA81 细项新增键(REQ-tddf_dialog_addAa80-U/
-- REQ-tddf_cont-U SERVICE INSERT)首插即入旧段不可清场, 抬 1e7 保留域(255 preflight
-- 自愈范式·301 seq_tc93_bz_id 同款)。不回落式抬段(幂等)。
SELECT setval('seq_aa80_aaa800', GREATEST((SELECT COALESCE(last_value,0) FROM seq_aa80_aaa800),
    (SELECT COALESCE(max(aaa800),0)::bigint FROM aa80), 10000001), true);
SELECT setval('seq_aa81_aaa810', GREATEST((SELECT COALESCE(last_value,0) FROM seq_aa81_aaa810),
    (SELECT COALESCE(max(aaa810),0)::bigint FROM aa81), 10000001), true);

-- 20261210 单345批(波A az 档案域批)净发现④补漏: ac0d/ac0b 发号器未抬段——本批 jybj/gzjl
-- 弹窗新增腿首开 ac0d/ac0b 插入通路, 实弹暴露 seq_ac0d_aac0d0 发号=1(同步键域 258 内=撞键
-- 风险实锚·255 seq_tc95 课族); ac0b 全空同形补抬。不回落教义形(305 勘A·幂等重跑不倒退)。
SELECT setval('seq_ac0d_aac0d0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_ac0d_aac0d0),
    (SELECT COALESCE(max(aac0d0),0)::bigint+1 FROM ac0d), 10000001), true);
SELECT setval('seq_ac0b_aac0b0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_ac0b_aac0b0),
    (SELECT COALESCE(max(aac0b0),0)::bigint+1 FROM ac0b), 10000001), true);

-- 20261210 单349批(波C tdiw 补缴写腿批)净发现: seq_tc40_atc400 零消耗(last_value=NULL
-- =从未 nextval·pg_sequences 直读)而 Oracle tc40 域=1,2,3(实拍 3 行同步键)——本批新增腿
-- 首开 TC40 插入通路(REQ-0b280d12 JPA persist 自动发号·TC40.kt @GeneratedValue SEQUENCE),
-- 发号=1 落同步键域撞键(345 净④ ac0d/ac0b 同形·255 seq_tc95 课族), 抬 1e7 段。
-- 不回落式抬段(幂等·305 勘A 倒退实证教义)。
SELECT setval('seq_tc40_atc400', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc40_atc400),
    (SELECT COALESCE(max(atc400),0)::bigint FROM tc40), 10000001), true);

-- 20261211 单351批(波D tdbd 弹窗级批)净发现: 同步族序列地板回落实弹双雷——AB01_CHILD/AC10
-- 均属全量自动发现同步族(OracleSyncJob.kt :99-103 Oracle∩PG 双方带主键共有表全量纳入;
-- wb_sync_log 夜间 FULL 到港史 12-01..12-10 AB01_CHILD 615→620/AC10 21936→21949 实拍),
-- 行带 Oracle 原生 seq/id(3519/246274), PG 地板不动被爬升的 nextval 写面追上:
-- (a) seq_ab01_child_seq=3458 < 表 max(seq)=3519——probe347 重放 13/21 FAIL 实爆(W2 rebuild
--     INSERT..SELECT nextval issued 3457+3458·3458 撞 12-10 到港同步行「吉林长白山森工白河
--     林业有限公司」→pk_ab01_child 冲突·事务回滚烧号如实账), 生产单音位维护(AzCases :286
--     rebuild·真用户 zhanghsh/weihx 活跃面)同路径即地雷; (b) seq_ac10_id=245966 < 表 max(id)
--     =246274(245967..246274 已占 63 行)——BbfCalc.kt :100 nextval('seq_ac10_id') 保险盘
--     首插即撞(255 seq_tc95 课族再现)。两序列抬 1e7 段(Oracle 键域 3.5e3/2.5e5 外推安全余量
--     极大·探针夹具 9e8 显式键域不相交)。不回落式抬段(幂等·305 勘A 教义)。
SELECT setval('seq_ab01_child_seq', GREATEST((SELECT COALESCE(last_value,0) FROM seq_ab01_child_seq),
    (SELECT COALESCE(max(seq),0)::bigint+1 FROM ab01_child), 10000001), true);
SELECT setval('seq_ac10_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_ac10_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM ac10), 10000001), true);

-- 20261211 单353批(tdhac 消费面批·地板健康断言首验·352 裁④ 成规首兑现即命中)净发现:
-- seq_tc90_list_ikey 地板落后同步族实拍(353_seq_lineage.log FLOOR-HEALTH [FAIL] 行=next
-- 141671 < tc90_list.ikey max 9866134)。写面两处活链: TdInfraCases.kt :437 nextval(单合同
-- 复制)＋TdbpImportCases.kt :975 INSERT..SELECT nextval(tdbp 导入批量)。键域考据三证
-- (work/ddcp353/353_oracle_tc90list_probe.log·备份库 172.16.0.60 只读探针):
--   ① 旧 Hibernate generator=SEQ_TC90_LIST_IKEY 独立序列(TC90_LIST.hbm.xml :13-14 实文
--     <generator class="sequence"><param name="sequence">SEQ_TC90_LIST_IKEY</param>·非
--     SEQ_SYS_BAZ002 共享域); Oracle last_number=84373(cache=20)——PG seq 爬行段 141670
--     已越过 Oracle 发号器现值=双向夹缝带(Oracle 侧 [80000,200000] 区间已占 7159 行·
--     未来爬行带与 PG 写面带在 141671+ 段重叠);
--   ② 高段 1..9870994=历史混发域(ikey==TC90.atc900 同值 3605 行=复制键证据·每百万段
--     1.4k~18k 行全域连续·存量全集已同步=PG 56896 行恰合·增量不再进);
--   ③ max(IKEY)=9870994 与 SEQ_SYS_BAZ002=9871707 贴合系历史分布巧合非因果(差点误判
--     baz002 域——hbm generator 实文定谳推翻); TC90_LIST 无触发器无列默认=应用显式发号。
-- 抬 1e7 段定谳: 避开爬行带(月数百级·爬到 1e7 需百年量级)＋避开封顶混发域(9870994)＋
-- 与 baz002 PG 段(5e7)不相交。不回落式抬段(幂等·305 勘A 教义)。
SELECT setval('seq_tc90_list_ikey', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc90_list_ikey),
    (SELECT COALESCE(max(ikey),0)::bigint FROM tc90_list), 10000001), true);

-- 20261216 单411子波1(退休申报 tdic 写腿·TC10 首开插入通路)净发现: seq_tc10_atc100 地板
-- 1820 被同步爬升追上(tc10 max(atc100)=1842>1820 实拍·同步族 tc10 键域 102-1842)→tdic
-- 新增腿 JPA SEQ 发号=1821 撞 pk_tc10(duplicate key 实弹·255 课 seq 地板两半齐再现: 静态
-- "零消耗"表不实, 通路一开即耗)。同 349 形不回落式抬段(GREATEST 三支幂等·305 勘A 教义):
SELECT setval('seq_tc10_atc100', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc10_atc100),
    (SELECT COALESCE(max(atc100),0)::bigint FROM tc10), 10000001), true);

-- 20261216 单411子波2(工伤认定 tdil 写腿·TC02 首开插入通路·恒行①批始检命中): seq_tc02_atc020
-- 从未消耗(last_value=NULL 直读序列关系·pg_sequences 面空)而 tc02 已有 4 行同步族(max(atc020)=101,
-- 253/255 课 seq 地板两半齐同族: 静态"零消耗"≠通路安全)→tdil 新增腿 JPA SEQ 发号必撞。同 349 形
-- 不回落式抬段(GREATEST 三支幂等·305 勘A 教义·is_called=true 收口):
SELECT setval('seq_tc02_atc020', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc02_atc020),
    (SELECT COALESCE(max(atc020),0)::bigint FROM tc02), 10000001), true);

-- 20261218 单459(bt 花名册 PRC 过程腿挂接·探针 T2a 断言实拍净发现): seq_tc93_check_checkid
-- B6-2(20261130 桥单 060 上段)抬越式 166608+10=166618——当时只修「落后撞存量」未设 1e7 地板;
-- 而 TC93_CHECK 在全量自动发现同步族(work/sync.log "TC93_CHECK: OK read=93010 upsert=93010"
-- 每夜在册), Oracle 生产发号器同域(备份库实拍 max(checkid)=166597·DbQ 20261218)且日涨
-- (生产每核对一单元=DELETE+INSERT 耗数十~数百号·dmp 快照隔日到港)→PG 续号 166689 仅领先
-- 92 号, 生产一两个单元核对即追平→夜同步 upsert 按 pk 覆盖 PG 核对结果行(353 批
-- seq_tc90_list_ikey 爬行带重叠同族判据)。457 census §四要素4「已抬段 1e7 域」预期与
-- B6-2 抬越式实态不一致=欠账落空。抬 1e7 地板(全库同步表先例 tb91 27M→5e7/tc90_list
-- 987万→1e7/tc10 1842→1e7 族·Oracle 键域 16 万级月涨数千→1e7 余量百年级)。
-- 不回落教义形(305 勘A·幂等重跑不倒退)。
SELECT setval('seq_tc93_check_checkid', GREATEST(
  (SELECT COALESCE(last_value,0) FROM seq_tc93_check_checkid),
  (SELECT COALESCE(MAX(checkid),0)::bigint FROM tc93_check), 10000001::bigint), true);

-- ══ 2026-12-23 单495 制度包②: 同步族 1e7 地板批量段(收编贴线残部·文件末臂定谳) ══
-- 构成: (a)495 案B 22 臂 verbatim 收编(work/ddcp495/calibrate_caseb.sql·.70 已实拍
--       census2_after.log) + (b)本日 sweep 普查新发现 LAG 25 臂(sweep_census_full 普查
--       cur<mx 且表列双存在·26 表 .60 侧 IN-ORACLE 全员实证=work/ddcp495/DbSyncCheck.log,
--       aa92 varchar(3) 列域特例除外仍走上方专用重置臂)
--       + (c)第二波 10 臂(.70 census 复拍新暴露——.70 无夜 sweep 故原态可见: WSL 侧同款
--       已被旧 sweep 抬进旧域=治标态, 本段统一归真 1e7; 10 表 .60 IN-ORACLE 实证=
--       work/ddcp495/DbSyncCheck_wave2_20261223.log, 列型全 numeric)。
-- 根因链: 277 抬越式臂无地板+BC-12/056 CREATE START 1e7 被压回(双脚本互踩)→夜同步推表
--       数据+发号器静止→结构性追平(459 seq_tc93_check_checkid 成规同判据)。
-- 形制: GREATEST(last, max+1, 1e7) 幂等不回落; varchar 列 max 带 ::bigint/::numeric。
-- ── (a-1) TC9W/TC9U 族 14 ──
SELECT setval('seq_tc9w1_atc9w0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9w1_atc9w0),
    (SELECT COALESCE(max(atc9w0),0)::bigint+1 FROM tc9w1), 10000001::bigint), true);
SELECT setval('seq_tc9w2_atc9w0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9w2_atc9w0),
    (SELECT COALESCE(max(atc9w0),0)::bigint+1 FROM tc9w2), 10000001::bigint), true);
SELECT setval('seq_tc9w3_atc9w0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9w3_atc9w0),
    (SELECT COALESCE(max(atc9w0),0)::bigint+1 FROM tc9w3), 10000001::bigint), true);
SELECT setval('seq_tc9w4_atc9w0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9w4_atc9w0),
    (SELECT COALESCE(max(atc9w0),0)::bigint+1 FROM tc9w4), 10000001::bigint), true);
SELECT setval('seq_tc9w_bp01_atc9w0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9w_bp01_atc9w0),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tc9w_bp01), 10000001::bigint), true);
SELECT setval('seq_tc9w_bp06_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9w_bp06_id),
    (SELECT COALESCE(max(id::bigint),0)+1 FROM tc9w_bp06), 10000001::bigint), true);
SELECT setval('seq_tc9w_bp07_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9w_bp07_id),
    (SELECT COALESCE(max(id::bigint),0)+1 FROM tc9w_bp07), 10000001::bigint), true);
SELECT setval('seq_tc9w_bp08_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9w_bp08_id),
    (SELECT COALESCE(max(id::bigint),0)+1 FROM tc9w_bp08), 10000001::bigint), true);
SELECT setval('seq_tc9w_bp09_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9w_bp09_id),
    (SELECT COALESCE(max(id::bigint),0)+1 FROM tc9w_bp09), 10000001::bigint), true);
SELECT setval('seq_tc9w_bp10_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9w_bp10_id),
    (SELECT COALESCE(max(id::bigint),0)+1 FROM tc9w_bp10), 10000001::bigint), true);
SELECT setval('seq_tc9u_atc9u0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9u_atc9u0),
    (SELECT COALESCE(max(atc9u0),0)::bigint+1 FROM tc9u), 10000001::bigint), true);
SELECT setval('seq_tc9u_bp01_atc9u0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9u_bp01_atc9u0),
    (SELECT COALESCE(max(atc9u0),0)::bigint+1 FROM tc9u_bp01), 10000001::bigint), true);
SELECT setval('seq_tc9u_bp02_atc9u0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9u_bp02_atc9u0),
    (SELECT COALESCE(max(atc9u0),0)::bigint+1 FROM tc9u_bp02), 10000001::bigint), true);
SELECT setval('seq_tc9u_bp03_atc9u0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9u_bp03_atc9u0),
    (SELECT COALESCE(max(atc9u0),0)::bigint+1 FROM tc9u_bp03), 10000001::bigint), true);
-- ── (a-2) 主表 3 ──
SELECT setval('seq_tc05_atc050', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc05_atc050),
    (SELECT COALESCE(max(atc050),0)::bigint+1 FROM tc05), 10000001::bigint), true);
SELECT setval('seq_tc09_atc090', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc09_atc090),
    (SELECT COALESCE(max(atc090),0)::bigint+1 FROM tc09), 10000001::bigint), true);
SELECT setval('seq_td04_atd040', GREATEST((SELECT COALESCE(last_value,0) FROM seq_td04_atd040),
    (SELECT COALESCE(max(atd040),0)::bigint+1 FROM td04), 10000001::bigint), true);
-- ── (a-3) BC 压回 5(BC-12/056 CREATE START 1e7 被 277 臂压回旧段·495 实锚) ──
SELECT setval('seq_tc30_bp01_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc30_bp01_id),
    (SELECT COALESCE(max(id::bigint),0)+1 FROM tc30_bp01), 10000001::bigint), true);
SELECT setval('seq_tc30_bp02_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc30_bp02_id),
    (SELECT COALESCE(max(id::bigint),0)+1 FROM tc30_bp02), 10000001::bigint), true);
SELECT setval('seq_tc30_bp03_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc30_bp03_id),
    (SELECT COALESCE(max(id::bigint),0)+1 FROM tc30_bp03), 10000001::bigint), true);
SELECT setval('seq_tc93_db_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc93_db_id),
    (SELECT COALESCE(max(id::bigint),0)+1 FROM tc93_db), 10000001::bigint), true);
SELECT setval('seq_tc93_ss_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc93_ss_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tc93_ss), 10000001::bigint), true);
-- ── (b) 普查新发现 LAG 25(全同步族·.60 IN-ORACLE 实证; ca11.aca110 varchar=::numeric 形 tc31 :140 先例) ──
SELECT setval('seq_aa01_aaa010', GREATEST((SELECT COALESCE(last_value,0) FROM seq_aa01_aaa010),
    (SELECT COALESCE(max(aaa010),0)::bigint+1 FROM aa01), 10000001::bigint), true);
SELECT setval('seq_aa74_aaa740', GREATEST((SELECT COALESCE(last_value,0) FROM seq_aa74_aaa740),
    (SELECT COALESCE(max(aaa740),0)::bigint+1 FROM aa74), 10000001::bigint), true);
SELECT setval('seq_aa96_aaa960', GREATEST((SELECT COALESCE(last_value,0) FROM seq_aa96_aaa960),
    (SELECT COALESCE(max(aaa960),0)::bigint+1 FROM aa96), 10000001::bigint), true);
SELECT setval('seq_ab07_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_ab07_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM ab07), 10000001::bigint), true);
SELECT setval('seq_at70_aat700', GREATEST((SELECT COALESCE(last_value,0) FROM seq_at70_aat700),
    (SELECT COALESCE(max(aat700),0)::bigint+1 FROM at70), 10000001::bigint), true);
SELECT setval('seq_at71_aat710', GREATEST((SELECT COALESCE(last_value,0) FROM seq_at71_aat710),
    (SELECT COALESCE(max(aat710),0)::bigint+1 FROM at71), 10000001::bigint), true);
SELECT setval('seq_ca05_aca050', GREATEST((SELECT COALESCE(last_value,0) FROM seq_ca05_aca050),
    (SELECT COALESCE(max(aca050),0)::bigint+1 FROM ca05), 10000001::bigint), true);
SELECT setval('seq_ca111_aca1110', GREATEST((SELECT COALESCE(last_value,0) FROM seq_ca111_aca1110),
    (SELECT COALESCE(max(aca1110),0)::bigint+1 FROM ca111), 10000001::bigint), true);
SELECT setval('seq_ca112_aca1120', GREATEST((SELECT COALESCE(last_value,0) FROM seq_ca112_aca1120),
    (SELECT COALESCE(max(aca1120),0)::bigint+1 FROM ca112), 10000001::bigint), true);
SELECT setval('seq_ca11_aca110', GREATEST((SELECT COALESCE(last_value,0) FROM seq_ca11_aca110),
    (SELECT COALESCE(max(aca110::numeric),0)::bigint+1 FROM ca11), 10000001::bigint), true);
SELECT setval('seq_ca16_aca160', GREATEST((SELECT COALESCE(last_value,0) FROM seq_ca16_aca160),
    (SELECT COALESCE(max(aca160),0)::bigint+1 FROM ca16), 10000001::bigint), true);
SELECT setval('seq_ca21_aca210', GREATEST((SELECT COALESCE(last_value,0) FROM seq_ca21_aca210),
    (SELECT COALESCE(max(aca210),0)::bigint+1 FROM ca21), 10000001::bigint), true);
SELECT setval('seq_cc78_acc780', GREATEST((SELECT COALESCE(last_value,0) FROM seq_cc78_acc780),
    (SELECT COALESCE(max(acc780),0)::bigint+1 FROM cc78), 10000001::bigint), true);
SELECT setval('seq_client_pad_clientpad', GREATEST((SELECT COALESCE(last_value,0) FROM seq_client_pad_clientpad),
    (SELECT COALESCE(max(clientpad),0)::bigint+1 FROM client_pad), 10000001::bigint), true);
SELECT setval('seq_sys_file_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_sys_file_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM sys_file), 10000001::bigint), true);
SELECT setval('seq_sys_question_qseq', GREATEST((SELECT COALESCE(last_value,0) FROM seq_sys_question_qseq),
    (SELECT COALESCE(max(qseq),0)::bigint+1 FROM sys_question), 10000001::bigint), true);
SELECT setval('seq_tb95_atb950', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tb95_atb950),
    (SELECT COALESCE(max(atb950),0)::bigint+1 FROM tb95), 10000001::bigint), true);
SELECT setval('seq_tb9b_atb9b0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tb9b_atb9b0),
    (SELECT COALESCE(max(atb9b0),0)::bigint+1 FROM tb9b), 10000001::bigint), true);
SELECT setval('seq_tc03_atc030', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc03_atc030),
    (SELECT COALESCE(max(atc030),0)::bigint+1 FROM tc03), 10000001::bigint), true);
SELECT setval('seq_tc07_list_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc07_list_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tc07_list), 10000001::bigint), true);
SELECT setval('seq_tc8f_atc8f0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc8f_atc8f0),
    (SELECT COALESCE(max(atc8f0),0)::bigint+1 FROM tc8f), 10000001::bigint), true);
SELECT setval('seq_tc8q_atc8q0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc8q_atc8q0),
    (SELECT COALESCE(max(atc8q0),0)::bigint+1 FROM tc8q), 10000001::bigint), true);
SELECT setval('seq_tc90_zz_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc90_zz_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tc90_zz), 10000001::bigint), true);
SELECT setval('seq_tc95_atc950', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc95_atc950),
    (SELECT COALESCE(max(atc950),0)::bigint+1 FROM tc95), 10000001::bigint), true);
SELECT setval('seq_tc9aa_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc9aa_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tc9aa), 10000001::bigint), true);
-- ── (c) 第二波 10(.70 census 复拍 2026-12-23·全 IN-ORACLE·列型全 numeric·含 tc01/tc06_bp
--    旧段 cur 落后于 1e7 域夹具行实锚: tc01 cur=69119 mx=10000010·tc06_bp cur=21 mx=10000003) ──
SELECT setval('seq_aa04_aaa040', GREATEST((SELECT COALESCE(last_value,0) FROM seq_aa04_aaa040),
    (SELECT COALESCE(max(aaa040),0)::bigint+1 FROM aa04), 10000001::bigint), true);
SELECT setval('seq_ac05_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_ac05_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM ac05), 10000001::bigint), true);
SELECT setval('seq_cc0p_acc0p0', GREATEST((SELECT COALESCE(last_value,0) FROM seq_cc0p_acc0p0),
    (SELECT COALESCE(max(acc0p0),0)::bigint+1 FROM cc0p), 10000001::bigint), true);
SELECT setval('seq_tb92_atb920', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tb92_atb920),
    (SELECT COALESCE(max(atb920),0)::bigint+1 FROM tb92), 10000001::bigint), true);
SELECT setval('seq_tc01_atc900', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc01_atc900),
    (SELECT COALESCE(max(atc900),0)::bigint+1 FROM tc01), 10000001::bigint), true);
SELECT setval('seq_tc06_bp_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc06_bp_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tc06_bp), 10000001::bigint), true);
SELECT setval('seq_tc30_bp04_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc30_bp04_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tc30_bp04), 10000001::bigint), true);
SELECT setval('seq_tc90_imp_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc90_imp_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tc90_imp), 10000001::bigint), true);
SELECT setval('seq_tc93_bp1_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc93_bp1_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tc93_bp1), 10000001::bigint), true);
SELECT setval('seq_tc93_ssbp_id', GREATEST((SELECT COALESCE(last_value,0) FROM seq_tc93_ssbp_id),
    (SELECT COALESCE(max(id),0)::bigint+1 FROM tc93_ssbp), 10000001::bigint), true);
-- ── ⑤ seq_tb90_atb903 污染压回(495 案⑤裁=setval 2026 年号形·375 制 554→555 同形) ──
-- guard 形(制度包③夜跑安全化): 仅污染态(last 越合法序号域 1..9999)压回, 稳态 no-op——
-- .70 已 2026 本臂空转; WSL 现值 2026120620 首跑压回。压回目标=GREATEST(tb90 内 4 位内
-- 合法行 max, 2026)(动态: 合法域将来涨过卫阈值时压回值随动, 非恒 2026); atb903 已入
-- sweep 排除清单, 零回灌路径。与补丁册件4 seq_cc3_375.sql(新库锚 554)兼容: 554 在卫内。
DO $$ BEGIN
  IF COALESCE((SELECT last_value FROM seq_tb90_atb903), 0) > 9999 THEN
    PERFORM setval('seq_tb90_atb903', GREATEST(
      (SELECT COALESCE(max(atb903::numeric),0) FROM tb90 WHERE length(atb903) <= 4), 2026)::bigint, true);
  END IF;
END $$;
