-- 380 列宽兜底件(幂等·带守卫): 对任何用旧版 V4(varchar 偏窄)建过的库, 把两处
-- 转写窄列抬到 Oracle 真身宽度。只放不收(守卫=当前宽度<目标才 ALTER, 防缩窄)。
-- 证据: dev 同步镜像(按 Oracle 元数据建) information_schema 实测
--   tc90_list.atc9wc   = varchar(60)   旧 V4 = varchar(10)  V5 种子三行 '10,21,24,23'(len 11) 实弹触雷 22001
--   ab01_child.root    = varchar(100)  旧 V4 = varchar(48)  当前数据 max 45 未触雷, 同步扩面防患
-- 同库重跑无操作; 与 V4 根修(380勘·同 commit)配套。

DO $$
BEGIN
  IF (SELECT character_maximum_length FROM information_schema.columns
      WHERE table_schema = 'public' AND table_name = 'tc90_list' AND column_name = 'atc9wc') < 60 THEN
    ALTER TABLE tc90_list ALTER COLUMN atc9wc TYPE varchar(60);
    RAISE NOTICE 'tc90_list.atc9wc -> varchar(60)';
  END IF;

  IF (SELECT character_maximum_length FROM information_schema.columns
      WHERE table_schema = 'public' AND table_name = 'ab01_child' AND column_name = 'root') < 100 THEN
    ALTER TABLE ab01_child ALTER COLUMN root TYPE varchar(100);
    RAISE NOTICE 'ab01_child.root -> varchar(100)';
  END IF;
END $$;
