-- 345 批(波 A「az 档案域批」·I068 P3-1 azba 删除腿整腿)铁律8 逻辑删列改造 DDL
-- 列改造清单=回执 346 申报(先申报后实施·337 先例形): ac01 bae_void varchar(3) NOT NULL DEFAULT '0'
--   值域: '0'=有效(默认) '1'=作废(删除腿置1·物理行保留=等价面 查询不见+COUNT不减)
-- 既有行回填策略: DEFAULT '0' 即全域有效(PG11+ 快速默认零重写·ac01 既有 43574 行零 UPDATE·基线实拍见 345_ddl_apply.log)
-- 旧行为出处(铁律10): azba_cont.js doDelAc01 :56-97 deleteRow(0)+REQ-e6b5df95=基类通用 POJO
--   物理删(work/ddcp345/345_kanA_waveA.log【1】亲读实录); cp33 框架基类未反编译不可回源,
--   运行态行为面(删除成功+重查不见)=佐证(345_kanA 取材申报段)
-- 边界铁线: 仅 rainbow_rcpq 新库 schema; RCPQ_TEST/旧库/部署树零 DDL(单345)
-- 同步面: AC01 在静态同步 specs(OracleSyncJob.kt:49); Oracle 无此列→UPSERT 列清单
--   cols=oraCols∩pgCols 不含 bae_void(OracleSyncJob.kt:505 实锚)→同步行标记不被复位(337 同口径)
-- 写面唯一入口: InteractionGatewayController REQ-e6b5df95+ac01Store deleted 行拦截
--   →AzCases.deleteAc01Logical(jdbc UPDATE bae_void='1'·337 TdaeCancelCases 先例形)
-- ac0d/ac0b 不列改造: 旧 tab2del/tab3del 同码删除=基类通用物理删忠实(通用执行器 em.remove 等价),
--   列改造候选记清单后续波次(回执 346 申报)
-- 重建库复原: 本 DDL + scripts/db/column_comments.sql(注释段已随批追加)
ALTER TABLE ac01 ADD COLUMN IF NOT EXISTS bae_void varchar(3) NOT NULL DEFAULT '0';
COMMENT ON COLUMN ac01.bae_void IS '逻辑删作废标记(345批铁律8列改造,2026-12-10): 0=有效(默认) 1=作废; 写面唯一入口=REQ-e6b5df95+ac01Store deleted 行拦截→AzCases.deleteAc01Logical(azba 删除腿, 旧 doDelAc01 azba_cont.js :56-97 物理删改造); 物理行保留=旧物理删等价面(查询不见+COUNT不减); 出处=单345/回执346 列改造清单';
