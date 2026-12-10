-- 337 批(池④波14·I085 P5 tdae 四弹窗取消提交腿)铁律8 逻辑删列改造首批 DDL
-- 列改造清单=回执 338 申报: bae_void varchar(3) NOT NULL DEFAULT '0'
--   值域: '0'=有效(默认) '1'=作废(取消提交腿置1·物理行保留=等价面 查询不见+COUNT不减)
-- 既有行回填策略: DEFAULT '0' 即全域有效(PG11+ 快速默认零重写·tb90/tb91/tb92 既有行零 UPDATE)
-- 边界铁线: 仅 rainbow_rcpq 新库 schema; RCPQ_TEST/旧库/部署树零 DDL(单337)
-- 同步面: Oracle 无此列→UPSERT 列清单不含 bae_void→同步行标记不被复位(OracleSyncJob.kt:432-435 实锚)
-- 重建库复原: 本 DDL + scripts/db/column_comments.sql(注释段已随批追加)
ALTER TABLE tb90 ADD COLUMN IF NOT EXISTS bae_void varchar(3) NOT NULL DEFAULT '0';
ALTER TABLE tb91 ADD COLUMN IF NOT EXISTS bae_void varchar(3) NOT NULL DEFAULT '0';
ALTER TABLE tb92 ADD COLUMN IF NOT EXISTS bae_void varchar(3) NOT NULL DEFAULT '0';
COMMENT ON COLUMN tb90.bae_void IS '逻辑删作废标记(337批铁律8列改造首批,2026-12-10): 0=有效(默认) 1=作废; 写面唯一入口=TdaeCancelCases 取消提交腿(qxcl void 协议行+xqcl proc PRC_取消协议续签 void 续签新行; bgcl/zzcl 恢复腿不 void 协议行只恢复 atb90r); 物理行保留=旧物理删等价面(查询不见+COUNT不减); 出处=单337/回执338 列改造清单';
COMMENT ON COLUMN tb91.bae_void IS '逻辑删作废标记(337批铁律8列改造首批,2026-12-10): 0=有效(默认) 1=作废; 取消提交腿四腿均 void 审核单行(atb910 键); 物理行保留=旧物理删等价面; 出处=单337/回执338 列改造清单';
COMMENT ON COLUMN tb92.bae_void IS '逻辑删作废标记(337批铁律8列改造首批,2026-12-10): 0=有效(默认) 1=作废; bgcl 取消变更 void 变更行(atb920 键=tb91.atb91z); 物理行保留=旧物理删等价面; 出处=单337/回执338 列改造清单';
