-- 261_defaults_fix.sql — 261 修复批(默认值 6 处·裁1) PG DDL
-- 旧库 DEFAULT 真值实锚: work/ddcp257/defaults_fix_evidence.md(user_tab_columns LONG 列
-- 专用 JDBC 读·ATB90AD '1'=900 行铁证)——新侧建库缺 DEFAULT, 非动态 INSERT 全列含 NULL
-- 令缺省列落 NULL=对旧源差异(R8 在册)。修复路径: 列级 DEFAULT+实体 @DynamicInsert/
-- @DynamicUpdate(TB90.kt 注解与本文配套, 缺一不可: 无 DynamicInsert 则 NULL 进 INSERT
-- 盖 DEFAULT; 无 DynamicUpdate 则 atb910 回写 merge 全列 UPDATE 用内存 NULL 盖回 DEFAULT
-- ——probe_261_fixcheck.py 两轮实弹链全录)。
-- 重建库后必须重跑本脚本(同 column_comments.sql 恒行)。
-- 执行: psql -h localhost -U rcpq -d rainbow_rcpq -f scripts/db/261_defaults_fix.sql

-- TB90 四列(旧 ORA DDL: ATB90A NUMBER DEFAULT 0 / ATB90B NUMBER DEFAULT 0 /
--          ATB90C VARCHAR2 DEFAULT '0' / ATB90AD VARCHAR2 DEFAULT '1')
ALTER TABLE tb90 ALTER COLUMN atb90a  SET DEFAULT 0;
ALTER TABLE tb90 ALTER COLUMN atb90b  SET DEFAULT 0;
ALTER TABLE tb90 ALTER COLUMN atb90c  SET DEFAULT '0';
ALTER TABLE tb90 ALTER COLUMN atb90ad SET DEFAULT '1';

-- AA93.AAA931(旧 DEFAULT 0·零 INSERT 纯读面)
ALTER TABLE aa93 ALTER COLUMN aaa931 SET DEFAULT 0;

-- TJ1A.FKEY(263 单〇.2 方案 A 定稿: 旧 sys_guid()=32 位大写 hex 无连字符——
-- upper(replace(gen_random_uuid()::text,'-',''))逐字同形; 36 位连字符旧形为格式差异,
-- 方案 A 一句 ALTER 拉平+work/ddcp263/fkey_263.json 验证在册)
ALTER TABLE tj1a ALTER COLUMN fkey SET DEFAULT upper(replace(gen_random_uuid()::text, '-', ''));
