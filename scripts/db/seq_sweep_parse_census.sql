-- seq_sweep_parse_census.sql — seq_sweep ELSE 臂同型普查工具(单495 制度包①·2026-12-23)
-- 穷举 pg_sequences 全量(656+), 按 seq_sweep.sql 实文同款 parse 算法逐点体检:
--   p_tbl/p_col = sweep 实际会用的校准目标; tbl_ok/col_ok = 目标表/列是否存在;
--   mx = 目标存在时的列 max(sweep 会抬到的地板); cur = 序列现值;
--   verdict: ACTIVE(表列双存在=sweep 会实校准, 须人工核目标正确性)/
--            INERT-MISSING-TBL(sweep 例外吞掉跳过)/ INERT-MISSING-COL(同前)。
-- 风险判读: ACTIVE 行=校准目标必须与权威一致(参 map.tsv/seq_offset); 已知异位点见
--   seq_sweep.sql 头排除清单(tc90_id/tb90_atb903 等 495 普查收编)。
-- 用法: psql -f scripts/db/seq_sweep.sql 前后各跑一遍(双拍); WSL/.70 各跑留档 work/。
DO $$
DECLARE
  r RECORD;
  col TEXT;
  tbl TEXT;
  tbl_ok BOOLEAN;
  col_ok BOOLEAN;
  mx BIGINT;
BEGIN
  CREATE TEMP TABLE sweep_census(
    seq text, p_tbl text, p_col text, tbl_ok boolean, col_ok boolean,
    cur bigint, mx text, verdict text);  -- 会话级 temp(psql 自动提交下 ON COMMIT DROP 随 DO 即掉·首跑实证)
  FOR r IN
    SELECT s.sequencename, substring(s.sequencename from 5) AS rest
    FROM pg_sequences s
    WHERE s.sequencename LIKE 'seq\_%'
  LOOP
    col := CASE WHEN r.rest LIKE '%\_id' THEN 'id'
           WHEN r.rest LIKE '%\_atc9w0' THEN 'atc9w0'
           WHEN r.rest LIKE '%\_atc9u0' THEN 'atc9u0'
           WHEN r.rest LIKE '%\_atc090' THEN 'atc090'
           WHEN r.rest LIKE '%\_atc930' THEN 'atc930'
           WHEN r.rest LIKE '%\_tc90yyid' THEN 'tc90yyid'
           ELSE regexp_replace(r.rest, '^.*_', '')
      END;
    IF length(r.rest) > length(col) + 1 THEN
      tbl := substring(r.rest from 1 for length(r.rest) - length(col) - 1);
    ELSE
      tbl := '';  -- 短名(如 seq_id): sweep 同式 substring 负长抛错→OTHERS 吞=跳过, 清单如实记
    END IF;
    tbl_ok := tbl <> '' AND to_regclass(tbl) IS NOT NULL;
    SELECT EXISTS(SELECT 1 FROM information_schema.columns
      WHERE table_name = tbl AND column_name = col) INTO col_ok;
    mx := NULL;
    IF tbl_ok AND col_ok THEN
      BEGIN
        EXECUTE format('SELECT max(%I)::bigint FROM %I', col, tbl) INTO mx;
      EXCEPTION WHEN OTHERS THEN mx := NULL;
      END;
    END IF;
    INSERT INTO sweep_census VALUES (r.sequencename, tbl, col, tbl_ok, col_ok,
      pg_sequence_last_value(r.sequencename::regclass),
      mx::text,
      CASE WHEN r.rest IN ('tb90_atb903', 'tc90_id', 'tb99_id', 'tc04_id', 'tc05_id',
                 'tc06_id', 'tc07_id', 'tc95_id', 'td04_id', 'tc9w_id', 'tc9w_bp01_atc9w0',
                 'tc9w_bp02_atc9u0', 'sys_baz001', 'sys_baz002')
             THEN 'EXCLUDED'  -- 495 sweep 排除清单成员(mx/verdict 判据不适用·见 seq_sweep.sql 头注)
           WHEN tbl_ok AND col_ok THEN 'ACTIVE'
           WHEN tbl_ok THEN 'INERT-MISSING-COL'
           WHEN tbl = '' THEN 'INERT-SHORTNAME'
           ELSE 'INERT-MISSING-TBL' END);
  END LOOP;
END $$;
SELECT * FROM sweep_census ORDER BY seq, verdict;
