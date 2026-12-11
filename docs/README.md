# rainbow-rcpq 文档索引图谱（2026-12-02 · 桥单 098 建立 / 104 后增量修订）

> 必读五件（仓库 CLAUDE.md 所列）：docs/business-process.md、docs/operations-manual.md、docs/import-channel.md、docs/legacy-analysis/module-inventory.md、scripts/e2e_business.py。
> 覆盖口径：docs/** 全量——顶层逐文件、子目录逐目录一行（份数）；e2e 29 套一表到底。

## 一、顶层文档

| 文件 | 用途 |
|---|---|
| docs/README.md | rainbow-rcpq 文档索引图谱（2026-12-01 · 桥单 20261201-098 自梳理） |
| docs/api-reference.md | API 参考（自动生成） |
| docs/audit-backfill.md | DC save 框架审计回填 考据与移植对照（桥单 20261127-036-dc-audit-backfill，202 |
| docs/business-process.md | 彩虹人才管理系统 — 业务流程与数据全景 |
| docs/deployment.md | 部署手册——从零到可用（一键工具 scripts/deploy_oneclick.sh：建库/迁移 V1-V21/补丁册/编译/启动/旧库同步/验证清单，回执 20261211-379） |
| docs/five-insurance-migration.md | 五险一金模块迁移方案（以现网东软为准） |
| docs/import-channel.md | 通用导入通道业务逻辑文档（/import/sys + 合同批量导入） |
| docs/operations-manual.md | 派遣业务操作指导书（新人版 · 正文=页面按键主路 / 附录一=开发人员接口对照 / 附录二=修订记录） |
| docs/parity-ledger.md | 新旧对照总账（自动生成） |
| docs/parity-roles.md | 角色业务链对照 — 东软 29 角色全景 ↔ 新系统工作台 |
| docs/parity-tdb.md | 员工管理域前后端功能对照 — 东软 td/b ↔ 新系统工作台 |
| docs/parity-tdd.md | td/d 工资域对照 — 东软 社保/工资 ↔ 新系统 salary·calc·导入通道 |
| docs/parity-tdp.md | td/p 导入域对照 — 东软导入弹窗族·SY_IMPORT 引擎 ↔ 新系统统一导入通道 |
| docs/parity-ui.md | 界面对照 — 东软页面 ↔ 新系统工作台（逐页并排） |
| docs/parity-xaaz.md | xa/az 域对照 — 东软 字典·单位·人员·问题平台 ↔ 新系统泛型通道 |
| docs/runbook-import-audit-baozeng.md | 新签合同→审核→报增 全流程跑通手册（八步分步叙述+页面确认+张三111 实操卡；数据库核对 SQL 在附录 A"需开发人员协助"，2026-12-04） |
| docs/flow-spec/README.md | **流程对照规格系列总账** — 执行方业务链文档(按键→端点→后端→表字段+新旧对照表), 回执送指导方逐册核对(协议 §六, 12 册排期) |
| docs/flow-spec/01-新签报增链.md | 流程对照规格 01 — 导入→审核→名册→报盘→回盘→可查(双侧 file:line+对照表 14 行, 回执 113) |
| docs/sync-table-inventory.md | 同步表清单 — 表名 / 内容 / 所在业务 / 判定依据（182 张，2026-11-21） |
| docs/sync-table-survey.md | 同步表族调查与每晚同步体系（2026-11-21 定稿） |
| docs/ui-reference.md | 用户界面参考（自动生成 · 渲染态实测） |

## 二、uat UAT 交付包

| 文件 | 用途 |
|---|---|
| docs/uat/FAQ.md | UAT 常见问题 FAQ（2026-12-01） |
| docs/uat/UAT手册.md | UAT 手册——业务员试办指引（v2，2026-12-04 行文规范改版） |
| docs/uat/UAT环境说明.md | UAT 环境说明（桥单 20261201-083 · 2026-12-01 实测） |
| docs/uat/数据状态表.md | UAT 预置数据状态表（桥单 20261201-085 · 2026-12-01 实测） |
| docs/uat/术语表.md | UAT 术语对照表（业务词 / 界面词 / 关键字段） |
| docs/uat/速览卡.md | UAT 一页速览卡（打印贴工位 · 2026-12-01） |
| docs/uat/反馈台账.xlsx | (台账 Excel) |
| docs/uat/死活指认单.xlsx | (模板 Excel) |
| docs/uat/excel/ | 6 份导入模板（tc07/tc30_bp04/tc30_bp/tb97_bp01/bp02/tc95_bp，逐份实测全绿） |
| docs/uat/img/ | 11 张截图锚点（文件名=步骤号，真门实拍） |

## 三、audit 对账报告

| 文件 | 用途 |
|---|---|
| docs/audit/BC-03视图甄别报告.md | BC-03 视图甄别报告 — V_TC90_AB01_TB93 慢查询根因与方案对比（桥单 20261201-102 · |
| docs/audit/性能基线.md | 性能基线 — 12 链关键操作新旧同数据响应时间对照 |
| docs/audit/权限矩阵对照报告.md | 权限矩阵对照报告 — 旧 29 角色×页面 ↔ 新单工作台（菜单 7 组 18 项） |

## 四、legacy-analysis 旧系统分析（活跃参照）

| 文件 | 用途 |
|---|---|
| docs/legacy-analysis/LemisBusinessMgr-contract.md | LemisBusinessMgr 基类契约（31 个 Service 重写依赖） |
| docs/legacy-analysis/README.md | 旧系统分析文档（legacy-analysis） |
| docs/legacy-analysis/class-hierarchy.md | rainbowpq 类继承关系树 |
| docs/legacy-analysis/cost-estimate.md | 重写工作量与积分成本估算 |
| docs/legacy-analysis/database-migration-inventory.md | Oracle → MySQL/PostgreSQL 迁移盘点 |
| docs/legacy-analysis/entity-table-map.md | 实体 → 表映射清单 |
| docs/legacy-analysis/module-inventory.md | 业务模块全量盘点与重写顺序（v2） |
| docs/legacy-analysis/neusoft-copyright-inventory.md | 东软版权资产盘点（重写必改清单） |
| docs/legacy-analysis/rewrite-decisions.md | 彩虹人才管理系统 · 重写决策记录（ADR） |
| docs/legacy-analysis/url-entry-points.md | 对外接口盘点（URL 入口清单） |
| docs/legacy-analysis/wxyj-frontend-parity.md | 五险一金前端功能对照 — 东软现网 vs 新系统工作台 |
| docs/legacy-analysis/xa-module-spec.md | xa 模块规格书（重写第一站） |

## 五、legacy 史料区（旧系统考据/战役账本，只读参照）

| 目录 | 份数 | 内容 |
|---|---|---|
| docs/legacy/PLSQL包档案/ | 6 | PL/SQL 包档案(按包逐个档案) |
| docs/legacy/change-logs/ | 5 | 旧系统变更日志(001~004) |
| docs/legacy/写入重放战役/ | 65 | 写入重放战役逐卷账本(00~64, 含 67 链条总账/68 对账/69 页面/70 勘误/README 图谱) |
| docs/legacy/员工管理菜单按键分析/ | 6 | 员工管理链按键分析(五份) |
| docs/legacy/接口文档/ | 2 | 旧系统接口文档(总览+存储过程接口) |
| docs/legacy/用户操作手册/ | 4 | 旧系统用户操作手册(四份) |
| docs/legacy/菜单按键分析/ | 9 | 一期菜单按键分析(八组) |
| docs/legacy/菜单按键分析二期/ | 7 | 二期菜单按键分析(六组) |
| docs/legacy/角色界面清单/ | 30 | 卷44 角色×页面清单(29 角色) |
| docs/legacy/重写功能规格/ | 15 | 重写功能规格 00~15(含勘误节, 已转 docs/rewrite-spec 吸收台账) |
| docs/legacy/（散件） | 12 | JAR依赖说明.md；README.md；UniEAP平台数据库结构.md；员工社保报增申请页面按键与数据修改分析.md；数据库状态字段与关联关系梳理.md；数据库结构.md；社保异动回盘月批隔离与防污染机制.md；许可证绕过说明.md；配置文件生效位置分析.md；重写边界-补列修复包标注.md；非菜单入口盘点.md；项目架构与运行原理.md |

## 六、rewrite-spec 重写功能规格（活跃）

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

## 七、e2e 回归套件（29 套一表）

| 套件 | 用途 | 断言数 | 基线桥单 |
|---|---|---|---|
| e2e_business.py | 派遣员工全链(签约→审核→险金→工资→到账→发票→续签→终止) | 21 | 桥前鼻祖套件 |
| e2e_import_sys.py | /import/sys 导入通道全四路+专项+三银行+tc9w_bp04 | 81 | 桥前鼻祖(卷61 增市医保回盘) |
| e2e_api_coverage.py | 22 个无回归用例过程/端点覆盖 | 31 | 202611-077 缺口总账 |
| e2e_bc06_jdqr.py | BC-06 基数确认族 | 28 | BC-06 波 |
| e2e_bc08_tax_huipan.py | BC-08 个税回盘族 | 14 | BC-08 波(049/051) |
| e2e_bc09_settle.py | BC-09 结算链 | 12 | BC-09 波 |
| e2e_bc10_acct.py | BC-10 工资账号维护 | 5 | BC-10 波 |
| e2e_bc11_wage_dict.py | BC-11 工资维护族 | 9 | BC-11 波 |
| e2e_bc41_supplement.py | 保险补退明细探针 | 11 | BC-41 波 |
| e2e_bc42_taxcfg.py | 税务配置对比+引擎探针 | 11 | BC-42 波 |
| e2e_bc45_roster.py | 花名册探针 | 4 | BC-45 波 |
| e2e_bc47_suplast.py | 上月补退+单位补收基数 | 14 | BC-47 波 |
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

## 八、用户文档行文规范（硬条款，2026-12-04 桥单 108 立制）

> 适用：写给业务员/新人读的用户文档（operations-manual、runbook、business-process §一二三、
> uat/* 等）。开发人员内部文档（flow-spec、legacy-analysis、audit 报告）不受此约束。
> 起因：指导方验收指出"这种语言都不符合语法，我读不懂……不能太随意，自己动了，别人读不懂"。

1. **代码首现三件套**：字段/表/状态代码（如 TC90、atb911、aae002）首次出现必须同时给出
   中文名 + 是什么 + 值从哪来，三件齐备才算合格。
2. **操作句与解释句分家**：段首加【操作】/【说明】标记；【操作】段只写"打开什么页面、
   点什么键、填什么值"，不得混入 SQL/UPDATE/接口路径等技术细节。
3. **禁止无谓语名词串**：不用只有名词堆叠、没有动词的句子；每句话要有主语和动作。
4. **代号零裸奔**：tdb/p、M1、BP01、卷53、桥单号、.60、8080、汪清 这类代号/简称首次出现
   必须给全称和用途；与读者无关的代号直接删除。
5. **勘误与战役史出正文**：正文不得出现删除线、"勘误"、"推翻"、"已修"、"坏功能"
   等历史考据痕迹（正文只保留现行正确说法）；历史过程统一放文末"修订记录"附录。
6. **指代不跨段**：不用读者需要翻页才能理解的指代；引用编号（铁律 X、FB-XXX、桥单号）
   必须就地附一句内容提要，或移入附录。
7. **验证方法分读者层**：业务员读的正文只写页面上能看到的结果；SQL/psql/curl 一律移到
   文末附录，并标注"需开发人员协助"。
