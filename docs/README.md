# rainbow-rcpq 文档索引图谱（2026-12-01 · 桥单 20261201-098 自梳理）

> 生成口径：docs/** 逐文件一行（取首标题）；e2e 29 套一表到底（用途/断言数/桥单）。
> 必读五件（仓库 CLAUDE.md 所列）：docs/business-process.md、docs/operations-manual.md、docs/import-channel.md、docs/legacy-analysis/module-inventory.md、scripts/e2e_business.py。

## 一、顶层文档（业务与操作面）

| 文件 | 用途 |
|---|---|
| docs/api-reference.md | API 参考（自动生成） |
| docs/audit-backfill.md | DC save 框架审计回填 考据与移植对照（桥单 20261127-036-dc-audit-backfill，202 |
| docs/business-process.md | 彩虹人才管理系统 — 业务流程与数据全景 |
| docs/five-insurance-migration.md | 五险一金模块迁移方案（以现网东软为准） |
| docs/import-channel.md | 通用导入通道业务逻辑文档（/import/sys + 合同批量导入） |
| docs/operations-manual.md | 派遣业务操作指导书（新人版 · API 端口操作） |
| docs/parity-ledger.md | 新旧对照总账（自动生成） |
| docs/parity-roles.md | 角色业务链对照 — 东软 29 角色全景 ↔ 新系统工作台 |
| docs/parity-tdb.md | 员工管理域前后端功能对照 — 东软 td/b ↔ 新系统工作台 |
| docs/parity-tdd.md | td/d 工资域对照 — 东软 社保/工资 ↔ 新系统 salary·calc·导入通道 |
| docs/parity-tdp.md | td/p 导入域对照 — 东软导入弹窗族·SY_IMPORT 引擎 ↔ 新系统统一导入通道 |
| docs/parity-ui.md | 界面对照 — 东软页面 ↔ 新系统工作台（逐页并排） |
| docs/parity-xaaz.md | xa/az 域对照 — 东软 字典·单位·人员·问题平台 ↔ 新系统泛型通道 |
| docs/sync-table-inventory.md | 同步表清单 — 表名 / 内容 / 所在业务 / 判定依据（182 张，2026-11-21） |
| docs/sync-table-survey.md | 同步表族调查与每晚同步体系（2026-11-21 定稿） |
| docs/ui-reference.md | 用户界面参考（自动生成 · 渲染态实测） |

## 二、legacy 史料区（旧系统考据，只读参照）

| 目录 | 内容 |
|---|---|
| docs/legacy/ | 12 份 |
| docs/legacy/PLSQL包档案/ | 6 份 |
| docs/legacy/change-logs/ | 5 份 |
| docs/legacy/写入重放战役/ | 64 份 |
| docs/legacy/员工管理菜单按键分析/ | 6 份 |
| docs/legacy/接口文档/ | 2 份 |
| docs/legacy/用户操作手册/ | 4 份 |
| docs/legacy/菜单按键分析/ | 9 份 |
| docs/legacy/菜单按键分析二期/ | 7 份 |
| docs/legacy/角色界面清单/ | 30 份 |
| docs/legacy/重写功能规格/ | 15 份 |

## 三、rewrite-spec 重写功能规格

| 文件 | 用途 |
|---|---|
| docs/rewrite-spec/00-全局形状律与防御规则.md | 重写功能规格 00 — 全局形状律与防御规则 |
| docs/rewrite-spec/01-员工生命周期状态机.md | 重写功能规格 01 — 员工生命周期状态机 |
| docs/rewrite-spec/02-通信协议与数据校验.md | 重写功能规格 02 — 通信协议与数据校验规则 |
| docs/rewrite-spec/03-遗产缺陷清单与防护规则.md | 重写功能规格 03 — 遗产缺陷清单与防护规则 |
| docs/rewrite-spec/04-参保异动流程规格.md | 重写功能规格 04 — 参保异动流程(社保/市医保/省医保) |
| docs/rewrite-spec/05-工资计算规格.md | 重写功能规格 05 — 工资计算与花名册 |
| docs/rewrite-spec/06-字典与主数据维护规格.md | 重写功能规格 06 — 字典与主数据维护 |
| docs/rewrite-spec/07-导入通道规格.md | 重写功能规格 07 — 导入通道 |
| docs/rewrite-spec/08-测试覆盖度与建议.md | 重写功能规格 08 — 测试覆盖度总览与建议 |
| docs/rewrite-spec/10-系统探测路线图.md | 重写前系统探测路线图——需要了解的全部真相 |
| docs/rewrite-spec/11-系统角色全景.md | 系统角色全景 — 全部角色×用户×功能映射 |
| docs/rewrite-spec/12-系统波动下全周期复验.md | 重写功能规格 12 — 系统波动下全周期复验(2026-11-23, jiaq) |
| docs/rewrite-spec/13-序列同步与AA93修复.md | 重写功能规格 13 — 序列同步与 AA93 修复(2026-11-23, jiaq) |
| docs/rewrite-spec/14-azbb与覆盖度更新.md | 重写功能规格 14 — azbb 页面测试 + 覆盖度终版(2026-11-24, jiaq) |
| docs/rewrite-spec/15-战役终版报告.md | 重写功能规格 15 — 战役终版报告(2026-11-24) |
| docs/rewrite-spec/README.md | 重写功能规格（转入台账） |

## 四、uat UAT 交付包

| 文件 | 用途 |
|---|---|
| docs/uat/FAQ.md | UAT 常见问题 FAQ（2026-12-01） |
| docs/uat/UAT手册.md | UAT 手册——业务员试办指引（v2 · 桥单 20261201-085） |
| docs/uat/UAT环境说明.md | UAT 环境说明（桥单 20261201-083 · 2026-12-01 实测） |
| docs/uat/excel |  |
| docs/uat/img |  |
| docs/uat/反馈台账.xlsx | (Excel 台账) |
| docs/uat/数据状态表.md | UAT 预置数据状态表（桥单 20261201-085 · 2026-12-01 实测） |
| docs/uat/术语表.md | UAT 术语对照表（业务词 / 界面词 / 关键字段） |
| docs/uat/死活指认单.xlsx | (Excel 台账) |
| docs/uat/速览卡.md | UAT 一页速览卡（打印贴工位 · 2026-12-01） |

## 五、audit 对账报告

| 文件 | 用途 |
|---|---|
| docs/audit/权限矩阵对照报告.md | 旧 29 角色×页面 ↔ 新单工作台（412 行采数, 135 页码四类定性: 已对齐103/收敛1/死链23/待补8） |
| docs/audit/性能基线.md | 12 链 26 对操作新旧计时(中位×7 次), 标红 12 条挂账不阻塞 UAT(BC-03 视图 count 90s+/BC-05 UNION 28.9×/BC-08 缺索引 8.6×) |

## 六、e2e 回归套件（29 套一表）

| 套件 | 用途 | 断言数 | 基线桥单 |
|---|---|---|---|
| e2e_business.py | 派遣员工全链(签约→审核→险金→工资→到账→发票→续签→终止) | 21 | 桥前鼻祖套件 |
| e2e_import_sys.py | /import/sys 导入通道全四路+专项+三银行+tc9w_bp04 | 81 | 桥前鼻祖(卷61 增市医保回盘) |
| e2e_api_coverage.py | 22 个无回归用例过程/端点覆盖 | 31 | 202611-077 缺口总账 |
| e2e_bc06_jdqr.py | BC-06 基数确认族 | 28 | BC-06 波 |
| e2e_bc08_tax_huipan.py | BC-08 个税回盘族(薪金/新个税/实际纳税) | 14 | BC-08 波(049/051) |
| e2e_bc09_settle.py | BC-09 结算链 | 12 | BC-09 波 |
| e2e_bc10_acct.py | BC-10 工资账号维护 | 5 | BC-10 波 |
| e2e_bc11_wage_dict.py | BC-11 工资维护族 | 9 | BC-11 波 |
| e2e_bc41_supplement.py | 保险补退明细探针 | 11 | BC-41 波 |
| e2e_bc42_taxcfg.py | 税务配置对比+引擎探针 | 11 | BC-42 波 |
| e2e_bc45_roster.py | 花名册探针 | 4 | BC-45 波 |
| e2e_bc47_suplast.py | 上月补退+单位补收基数新旧同判 | 14 | BC-47 波 |
| e2e_bc50_tax_baopan.py | 税务报盘+导入比对 | 12 | BC-50 波 |
| e2e_bc57_audit_core.py | 审核中枢 17 支 | 41 | B6-1(057) |
| e2e_bc62_settle.py | 结算域 | 36 | BC-62 期 |
| e2e_bc62_wage.py | 工资域 | 22 | BC-62 期 |
| e2e_bc63_insstaff.py | 五险种人员增减 | 47 | B6-3(062/063) |
| e2e_bc64_finwrioff.py | 财务核销族+F_GET | 81 | B6-4(064) |
| e2e_bc65_impdomain.py | 导入补全族 | 60 | B6-5(065) |
| e2e_bc67_stat.py | 统计报表族(队尾专口) | 54 | B6-6(067) |
| e2e_bc69_infra.py | 基建收官+死码结案 | 44 | B6-7(069) |
| e2e_bc71_audit_frontend.py | 审核台前端 | 27 | B7-1(071) |
| e2e_bc72_approval_pages.py | 审批 14 叶页 | 16 | B7-2(073) |
| e2e_bc73_wage_front.py | 工资域前端五件 | 12 | B7-3(075) |
| e2e_bc74_report_front.py | td/c 差集 8 标签 | 12 | B7-4(077) |
| e2e_bc75_tdh_tdi.py | td/h+td/i 九标签 | 6 | B7-5(079) |
| e2e_bc76_final5.py | 收官五段甄别 | 5 | B7-6(081) |
| e2e_import_tc9w_bp04.py | 市医保回盘全链 | 9 | 卷61(20261126) |
| e2e_bc87_uat_rework.py | UAT 打回三根修+数据集持久 | 17 | 087(回执 088) |

运行方式统一：`python3 scripts/<套件>.py`（前置=8080 在跑+PG rainbow_rcpq；bc67 队尾专口 1300s）。
