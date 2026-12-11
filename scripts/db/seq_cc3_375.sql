-- 单375 T1 申报件 — CC-3 集中发号器案A(新建序列系·申报制常态通道·单369 §二.2)
-- 2026-12-11 执行会话 rainbow-rcpq-3d·基线 5ee3c65·执行前实拍证据见本文件注释与回执 376
--
-- ══ 申报1: seq_tb90_atb903 = 【既有激活形】(非新建) ══
--   何时何批创建: V6__full_schema.sql:33487 「CREATE SEQUENCE IF NOT EXISTS seq_tb90_atb903 START 57244」
--   (V9/V10 前同步期种子残留族·执行前实拍 last_value=57244 is_called=false = 新侧零消耗·368 普查 A1 全仓
--    nextval=61 序列清单无此名·零 Kotlin 引用)
--   地板推导链(实拍→setval→首发): 旧形 max(substring(atb903 from 7))::numeric=554(375 修前 P2 log 实拍)
--     → setval 554 → 首发 555 → to_char(now(),'yyyyMM')||lpad(555,4,'0')='2026120555' 与旧形逐数同形
--   为什么不用种子值 57244: 旧源 PKG_人才派遣 每月 1 日 drop/recreate 该序列(monthly restart·旧源实文
--     scripts/db/work/audit_PKG_人才派遣.sql:366-372)·57244 系 Oracle dump 装饰值·保留则首发=57245 五位
--     后缀破坏 4 位 lpad 形 → 取旧形实拍 max 554
--   迁移影响分析: ①新对象零触碰既有行(序列独立于表) ②迁移数据落点=既有后缀全≤554 在地板之下/持平
--     ③地板断言守护漂移(floor_health353 CUSTOM 段随批入册·354 裁②成规 16+2→16+2+2)
--     ④夜同步=数据面(INSERT/UPDATE 行)不含序列对象·tb90 同步行不含 atb903 生成逻辑·不受影响
--
-- ══ 申报2: seq_ab01_aab00a = 【新建形】 ══
--   执行前实拍 to_regclass=NULL(675 存量无同名)
--   地板推导链(实拍→setval→首发): 短域(coalesce(substring(aab00a,9,9),'')='') 8 位定长串序=数值序
--     max=98753169(753 行·实拍)→ setval 98753169 → 首发 98753170 与旧形 P3 修前 log 实拍取值逐数同形
--   长域边界(候裁挂账): 长域行(substring(9,9)非空)100 行·前 8 位 numeric-max=85663256<地板·且长度不同
--     不可能等值碰撞; 新值保持 8 位短域直至序列达 1e8(约 124 万次发号后)→届时 lpad 8 位出 9+ 位值=旧形
--     同样不生成·边界语义与旧形同形·有意维持·扩位决策候裁(回执 376 挂账)
--   迁移影响分析: ①新对象零触碰既有行 ②短域既有 max=地板持平 ③地板断言同上入册
--     ④夜同步 ab01 行同步不含序列·不受影响
--
-- 恒行: CREATE SEQUENCE=不动既有表结构(申报制常态通道)·setval 地板只进不退(305 课)
SELECT setval('seq_tb90_atb903', 554, true);
CREATE SEQUENCE seq_ab01_aab00a;
SELECT setval('seq_ab01_aab00a', 98753169, true);
