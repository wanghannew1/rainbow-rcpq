-- 全序列巡检(幂等, 只抬不降): 对每个形如 seq_<表>_<列> 且表有该列的序列,
-- setval 到 表内该列 max(若更大)。执行: psql -f scripts/db/seq_sweep.sql
-- 勘误(2026-12-17·单454 发现): 原表名提取 substring(rest from 5) 恒切出 '_...' 形
-- (seq_tc9w_atc9w0→'_atc9w0' 不存在→OTHERS 静默跳)=全量空转从未生效——probe405 报增
-- pk_tc9w 撞号(同步灌行 1400494 vs 序列 1386204)实弹定谳。修法=列名 CASE 先行定谳,
-- 表名=rest 去尾('_'||col)。
-- 排除清单(2026-12-23·单495 制度包①): ELSE/显式臂 parse 命中存在目标但语义异位/权威
-- 目标不同的序列, sweep 一律跳过(校准归 seq_offset.sql 专臂·同型普查工具=
-- scripts/db/seq_sweep_parse_census.sql, 656 序列全量 verdict 分账)。
--   seq_tb90_atb903        → atb903 年月混装域(550 行 10 位日期前缀旧值), max≠应发值;
--                            495 裁=2026 年号形(setval 2026 归 seq_offset 专用压回臂)
--   seq_tc90_id            → parse 命中 tc90.id(表列双存在!)权威目标=tc90_bp.id,
--                            新库先 sweep 后 offset 路径误灌 97904 旧段即撞 bp 行
--   seq_tb99_id/tc04_id/tc05_id/tc06_id/tc07_id/tc95_id/td04_id/tc9w_id
--                          → 同型: parse 命中主表 id 列而权威目标=*bp.id(现列不存在=
--                            静默跳; 排除防未来列/表建成后被激活)
--   seq_tc9w_bp01_atc9w0/seq_tc9w_bp02_atc9u0
--                          → parse 命中 atc9w0/atc9u0 列而权威目标=id
--   seq_sys_baz001/seq_sys_baz002
--                          → parse 命中不存在 sys 表(共享发号器真身 ac01.baz001/tc9w.baz002,
--                            seq_offset 5e7/1e8 地板臂管)
DO $$
DECLARE
  r RECORD;
  mx BIGINT;
  cur BIGINT;
  col TEXT;
  tbl TEXT;
BEGIN
  FOR r IN
    SELECT s.sequencename,substring(s.sequencename from 5) AS rest
    FROM pg_sequences s
    WHERE s.sequencename LIKE 'seq\_%'
  LOOP
    -- rest 形如 '<table>_<col>'; 列名可含下划线者由 CASE 显式定谳, 其余取末段
    BEGIN
      col := CASE WHEN r.rest IN ('tb90_atb903', 'tc90_id', 'tb99_id', 'tc04_id', 'tc05_id',
                 'tc06_id', 'tc07_id', 'tc95_id', 'td04_id', 'tc9w_id', 'tc9w_bp01_atc9w0',
                 'tc9w_bp02_atc9u0', 'sys_baz001', 'sys_baz002') THEN NULL  -- 排除清单(见头注)
             WHEN r.rest LIKE '%\_id' THEN 'id'
             WHEN r.rest LIKE '%\_atc9w0' THEN 'atc9w0'
             WHEN r.rest LIKE '%\_atc9u0' THEN 'atc9u0'
             WHEN r.rest LIKE '%\_atc090' THEN 'atc090'
             WHEN r.rest LIKE '%\_atc930' THEN 'atc930'
             WHEN r.rest LIKE '%\_tc90yyid' THEN 'tc90yyid'
             ELSE regexp_replace(r.rest, '^.*_', '')
        END;
      IF col IS NULL THEN  -- 排除清单命中: 跳过并留痕(校准归 seq_offset 专臂)
        RAISE NOTICE 'skip % (495 排除清单)', r.sequencename;
        CONTINUE;
      END IF;
      tbl := substring(r.rest from 1 for length(r.rest) - length(col) - 1);
      EXECUTE format('SELECT max(%I) FROM %I', col, tbl) INTO mx;
      EXECUTE format('SELECT last_value FROM %I', r.sequencename) INTO cur;
      IF mx IS NOT NULL AND (cur IS NULL OR cur < mx) THEN
        EXECUTE format('SELECT setval(%L, %s)', r.sequencename, mx);
        RAISE NOTICE 'setval % -> %', r.sequencename, mx;
      END IF;
    EXCEPTION WHEN OTHERS THEN
      NULL; -- 表不存在/列不存在/非数字: 跳过
    END;
  END LOOP;
END $$;

-- 已知跨表命名序列(启发式覆盖不到, 人工维护):
-- seq_tc09_id      → tc09_bp.id
-- seq_tb91_atb910  → tb91.atb910
-- 首次修正(2026-11-17):
-- SELECT setval('seq_tb91_atb910', (SELECT max(atb910) FROM tb91));
-- SELECT setval('seq_tc09_id', (SELECT max(id) FROM tc09_bp));
-- 修正语句(带 ::bigint 显式转换):
-- SELECT setval('seq_tb91_atb910', (SELECT max(atb910)::bigint FROM tb91));
-- SELECT setval('seq_tc09_id',      (SELECT max(id)::bigint      FROM tc09_bp));
