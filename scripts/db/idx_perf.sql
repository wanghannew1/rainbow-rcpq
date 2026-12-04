-- idx_perf.sql — 结算/工资域性能索引(桥单146 T2, 回执149)
-- 背景: feeSettle 大单元(37312) 4m54s 定谳=无索引全表扫(tc93 121万行/tc30 62万行/tc05 1.7万行),
-- pg_stat_activity 采样+EXPLAIN ANALYZE 双证。落地 3 索引后探针单元单员工 9.9s→2.21s(-78%)。
-- 同步引擎(OracleSyncJob)=upsert+定点 DELETE, 不落表/索引 → 索引持久;
-- ⚠重建库(重建表)后须重跑本脚本(同 seq_offset.sql/column_comments.sql 惯例)。
-- 行为零回归证据: bc09 五腿全列 diff 180 列零差异+bc62 36/0+e2e_import_sys 106/106 双跑。
CREATE INDEX IF NOT EXISTS idx_tc93_atc900_atc931 ON tc93 (atc900, atc931);
-- ↑ feeSettle 主循环历史聚合: WHERE atc931<? AND atc930<>? AND atc900=?(TdSettleCalc.kt agg 241ms→0.14ms)
--   + 同月同员工统计(TdSettleCalc.kt:363 atc93e)
CREATE INDEX IF NOT EXISTS idx_tc30_aac001_aae001 ON tc30 (aac001, aae001);
-- ↑ 累计专项附加(TC30 同区划): WHERE a.aae001=? AND a.aac001=?(TdSettleCalc.kt:426 63ms→0.09ms)
CREATE INDEX IF NOT EXISTS idx_tc93_aac001_aae002 ON tc93 (aac001, aae002);
-- ↑ 补缴已缴年月三连 max(atc931)(BbfCalc.kt:177/182/186 ~1s×3→<0.1ms)+年累计 SUM(TdSettleCalc.kt:405
--   含 aac001=? 员工域过滤 0.12ms)+COUNT(DISTINCT aae002)(TdSettleCalc.kt:151)
-- 候选未建(候裁): tc05(aae002,atc900) 17k 行 seq≈5ms 级收益小; 语句级合并(聊天面百次/员工)挂二阶段。
