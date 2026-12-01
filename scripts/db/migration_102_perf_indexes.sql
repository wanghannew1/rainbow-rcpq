-- 桥单 20261201-102 性能收口: BC-08/BC-05 标红面索引补建(行为面零变异, 纯 DDL)
-- 依据: docs/audit/性能基线.md §三 性能优化台账
--   BC-08: tc93(121万行) atc931 无索引全表扫 8.6×(1558ms vs 182ms) → 目标 <2×
--   BC-05: V_TC90_TB91 分段 UNION 装载 28.9×(3357ms vs 116ms) — 每段
--          WHERE tb91.atb911=ANY(...) AND tb91.atb91z=tc90.atc900, tb91 仅 PK(atb910)
--          → 段过滤+join 复合索引
-- 重建库后须重跑本脚本(与 column_comments.sql 同列表径)。

-- BC-08: 工资核对月键
CREATE INDEX IF NOT EXISTS idx_tc93_atc931 ON tc93 (atc931);

-- BC-05: 审核台分段视图的驱动列(过滤+join)
CREATE INDEX IF NOT EXISTS idx_tb91_atb911_atb91z ON tb91 (atb911, atb91z);

-- 分段视图 join 侧(tc90.atc900 若 PK 已覆盖则本条为 no-op 留档)
CREATE INDEX IF NOT EXISTS idx_tc90_atc900 ON tc90 (atc900);

-- 桥单 20261201-104 BC-03 改写配套: 三张回盘子表复合索引(LATERAL 探针支撑)
CREATE INDEX IF NOT EXISTS idx_tc9w_bp_probe ON tc9w_bp (aac002, aac003, aae002);
CREATE INDEX IF NOT EXISTS idx_tc9w_bp01_probe ON tc9w_bp01 (aac002, aac003, aae002);
CREATE INDEX IF NOT EXISTS idx_tc9w1_probe ON tc9w1 (aac002, aac003, aae002);

-- 桥单 20261201-104 BC-03 改写配套(补): bp04/bp09/bp02/tc9u_bp03 探针索引
CREATE INDEX IF NOT EXISTS idx_tc9w_bp04_probe ON tc9w_bp04 (aac002, aac003, aae002);
CREATE INDEX IF NOT EXISTS idx_tc9w_bp09_probe ON tc9w_bp09 (aac002, aac003, aae002);
CREATE INDEX IF NOT EXISTS idx_tc9w_bp02_probe ON tc9w_bp02 (aac002, aac003, aae002);
CREATE INDEX IF NOT EXISTS idx_tc9u_bp03_probe ON tc9u_bp03 (abp002, aac003, aae002);
