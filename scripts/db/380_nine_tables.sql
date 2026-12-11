-- ====================================================================
-- 380勘: 九张「同步周边外」空表结构收敛件 (2026-12-12)
-- 背景: 结构四数 .70(24461|514) vs dev 参考(24582|523) 差 -121 列/-9 PK,
--   恰=九表列数(18+14+13+21+16+6+8+9+16=121)+九表 pk_*。
-- 定谳(回执 20261212-380 §五勘误): 九表在 Oracle 侧为空表, 同步引擎
--   discoverSpecs 的 useful 过滤(Oracle 空表不同步, OracleSyncJob.kt)天然
--   将其排除在发现面外 → 首同步不自愈(380 回执原预判「首同步自愈」勘误);
--   dev 侧九表为早期手工建件(迁移链无此九表), 0 行空表, 夜同步日志零命中
--   (不在 153 表清单, dev/.70 两侧行为零差)。
-- 本件=dev 真身 pg_dump --schema-only 提取(work/ddcp380/380_nine_tables_dump.sql)
--   +幂等守卫(CREATE TABLE IF NOT EXISTS + PK duplicate_object 豁免)。
-- 数据面: 双侧恒 0 行, 无需数据回填; 若将来 Oracle 侧起用, 需另行评估同步
--   通路(discoverSpecs 要求 Oracle∩PG 双主键, 到时九表已有 PK 可入发现面)。
-- ====================================================================

CREATE TABLE IF NOT EXISTS public.aa75 (
    aaa750 numeric(16,0) NOT NULL,
    baz001 numeric(16,0),
    baz002 numeric(16,0),
    aaa730 numeric(16,0),
    aae011 character varying(20),
    aae017 character varying(20),
    aae036 timestamp without time zone,
    aae019 character varying(32),
    aae020 character varying(100),
    aae022 character varying(12),
    aaa731 character varying(20),
    acc700 numeric(16,0),
    aac002 character varying(18),
    aac003 character varying(20),
    aac004 character varying(3),
    acc740 character varying(20),
    acc704 character varying(3),
    acc70a character varying(3)
);

CREATE TABLE IF NOT EXISTS public.aa77 (
    aaa770 numeric(16,0) NOT NULL,
    baz001 numeric(16,0),
    baz002 numeric(16,0),
    aaa771 numeric(6,0),
    aaa772 numeric(6,0),
    aaa773 character varying(3),
    aaa774 numeric(38,2),
    aae013 character varying(100),
    aae011 character varying(20),
    aae017 character varying(20),
    aae036 timestamp without time zone,
    aae019 character varying(32),
    aae020 character varying(100),
    aae022 character varying(12)
);

CREATE TABLE IF NOT EXISTS public.aa78 (
    aaa780 numeric(16,0) NOT NULL,
    baz001 numeric(16,0),
    baz002 numeric(16,0),
    aaa781 date,
    aaa782 date,
    aaa783 character varying(3),
    aae013 character varying(100),
    aae011 character varying(20),
    aae017 character varying(20),
    aae036 timestamp without time zone,
    aae019 character varying(32),
    aae020 character varying(100),
    aae022 character varying(12)
);

CREATE TABLE IF NOT EXISTS public.ab01_lb (
    aab001 character varying(14) NOT NULL,
    aab004 character varying(100),
    aab019 character varying(3),
    aab003 character varying(15),
    aab020 character varying(3),
    aab002 character varying(20),
    aab036 timestamp without time zone,
    aab021 character varying(3),
    aab022 character varying(6),
    aab013 character varying(20),
    aab014 character varying(18),
    aab015 character varying(20),
    aae006 character varying(80),
    aae007 character varying(6),
    aab006 character varying(3),
    aab007 character varying(50),
    aab008 timestamp without time zone,
    aab009 numeric(3,0),
    aab051 character varying(3),
    aae119 character varying(3),
    aab000 numeric(16,0)
);

CREATE TABLE IF NOT EXISTS public.tb8a (
    atb8a0 numeric(16,0) NOT NULL,
    atb8a1 character varying(20),
    atb8a4 character varying(100),
    atb8a6 character varying(40),
    atb8a7 character varying(100),
    atb8a8 date,
    atb8a9 character varying(3),
    aae013 character varying(100),
    aae011 character varying(20),
    aae017 character varying(20),
    aae036 timestamp without time zone,
    aae019 character varying(32),
    aae020 character varying(100),
    aae022 character varying(12),
    baz001 numeric(16,0),
    baz002 numeric(16,0)
);

CREATE TABLE IF NOT EXISTS public.yth_dwcb (
    aab001 character varying(14) NOT NULL,
    aab004 character varying(100),
    aab003 character varying(15),
    aab002 character varying(20),
    aae141 character varying(3),
    aab050 timestamp without time zone
);

CREATE TABLE IF NOT EXISTS public.yth_dwjf (
    aab001 character varying(14) NOT NULL,
    aab004 character varying(100),
    aab003 character varying(15),
    aab002 character varying(20),
    aae003 character varying(6),
    aae141 character varying(3),
    aab201 numeric(38,2),
    aab191 timestamp without time zone
);

CREATE TABLE IF NOT EXISTS public.yth_grcb (
    aac001 character varying(14) NOT NULL,
    aac002 character varying(18),
    aac003 character varying(20),
    aac004 character varying(3),
    aac006 timestamp without time zone,
    aab001 character varying(14),
    aae141 character varying(3),
    aae041 character varying(6),
    aae042 character varying(6)
);

CREATE TABLE IF NOT EXISTS public.yth_grjf (
    aac001 character varying(14) NOT NULL,
    aac002 character varying(18),
    aac003 character varying(20),
    aac004 character varying(3),
    aac006 timestamp without time zone,
    aab001 character varying(14),
    aab004 character varying(100),
    aab019 character varying(3),
    aae003 character varying(6),
    aae141 character varying(3),
    aae143 character varying(3),
    aac150 numeric(38,2),
    aac123 numeric(38,2),
    aac130 numeric(38,2),
    aae114 character varying(3),
    aae210 character varying(15)
);

-- 主键(幂等: 已在册即豁免)
DO $$ BEGIN ALTER TABLE ONLY public.aa75    ADD CONSTRAINT pk_aa75    PRIMARY KEY (aaa750); EXCEPTION WHEN duplicate_object THEN NULL; END $$;
DO $$ BEGIN ALTER TABLE ONLY public.aa77    ADD CONSTRAINT pk_aa77    PRIMARY KEY (aaa770); EXCEPTION WHEN duplicate_object THEN NULL; END $$;
DO $$ BEGIN ALTER TABLE ONLY public.aa78    ADD CONSTRAINT pk_aa78    PRIMARY KEY (aaa780); EXCEPTION WHEN duplicate_object THEN NULL; END $$;
DO $$ BEGIN ALTER TABLE ONLY public.ab01_lb ADD CONSTRAINT pk_ab01_lb PRIMARY KEY (aab001); EXCEPTION WHEN duplicate_object THEN NULL; END $$;
DO $$ BEGIN ALTER TABLE ONLY public.tb8a    ADD CONSTRAINT pk_tb8a    PRIMARY KEY (atb8a0); EXCEPTION WHEN duplicate_object THEN NULL; END $$;
DO $$ BEGIN ALTER TABLE ONLY public.yth_dwcb ADD CONSTRAINT pk_yth_dwcb PRIMARY KEY (aab001); EXCEPTION WHEN duplicate_object THEN NULL; END $$;
DO $$ BEGIN ALTER TABLE ONLY public.yth_dwjf ADD CONSTRAINT pk_yth_dwjf PRIMARY KEY (aab001); EXCEPTION WHEN duplicate_object THEN NULL; END $$;
DO $$ BEGIN ALTER TABLE ONLY public.yth_grcb ADD CONSTRAINT pk_yth_grcb PRIMARY KEY (aac001); EXCEPTION WHEN duplicate_object THEN NULL; END $$;
DO $$ BEGIN ALTER TABLE ONLY public.yth_grjf ADD CONSTRAINT pk_yth_grjf PRIMARY KEY (aac001); EXCEPTION WHEN duplicate_object THEN NULL; END $$;
