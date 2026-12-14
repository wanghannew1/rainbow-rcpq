# 副产物分类存储规范（立制批 329·2026-12-10 立恒行）

> 依据：指导单 20261210-329（回执=330）·用户零删除铁律续用（一切整理以挪动/归类为手段，
> rm 禁）·本规范自**下一新批（池④波11）起默认适用**；在办批 325 已交付并自归位（§5）。

## 一、七类目

| # | 类目 | 位置 | 内容与恒行 |
|---|------|------|-----------|
| 1 | **批盘档类** | `work/ddcp<N>/` | 每批运行产物：probe/ui run log、勘A 实录、census、快照、trajectory、ledger log、final_count_check 一律入批目录，**禁散落 work/ 顶层**（已有恒行续用）。批盘档 gitignore 不入 git。 |
| 2 | **批脚本类** | `scripts/ddcp<N>/` | 每批一次性脚本（probe<N>/ui<N>/debug<N>/seq_lineage<N>/norm 批专属等）新批起**直接落批目录**（开单即新形制＝无断链问题）；历史批遗留脚本归位走挪动制＋映射随回执（325 先例 §5）。此目录入 git 跟踪。 |
| 3 | **现役工具类** | `scripts/` 顶层**白名单制** | 六绿 6 件＋`scripts/replay/`＋`scripts/db/`＋328 §六.1 留位清单（gen_*/scan_*/uat_* 现役件/sync_daily.sh 等，详见附录 A）。**新现役件入顶层须回执申报归类理由**；白名单件挪动/退役亦须回执申报。 |
| 4 | **现役句柄类** | `work/` 顶层 | 活句柄**禁挪**：app23.log/app24.log（业务 JVM）、sync.log/sync_daily.lock（同步外挂进程）、b1_worklist.json（T4 禁动件）。 |
| 5 | **数据资产类** | `work/`（候专批归 `work/seed/`） | 种子迁移数据族：chunks/、chunks_all.sql、seed_tj0*.sql、*.dump、reader_corpus.txt、v6/v7 迁移族。**候选专批归位（引用审计随批），非本批动作**（单 329 明文）；归位前原地不动。 |
| 6 | **历史快照类** | `work/backup_tidy_*/` | **只进不出、不再重排**（回执 328 裁⑥：映射表 `work/ddcp327/327_move_plan.tsv`＋docs 内联注记为索引，历史回执/盘档对旧路径的引用不回改）。 |
| 7 | **大件阈值** | — | >50MB 数据件不入 `scripts/`（scripts/ 入 git），归数据资产类（类 5）。 |

## 二、回执「自产物清单」节扩围（本规范起新恒行）

自本规范起，每批回执的恒行申报段中自产物**逐件注类别**（批盘档/批脚本/现役工具/数据资产/历史
快照五选一注记），＝产物实存课扩围；时点直取恒行照旧。首例执行＝回执 330。

## 三、新批形制速查（池④波11 起照抄）

- 开单建 `work/ddcp<N>/`（盘档）＋`scripts/ddcp<N>/`（脚本）双目录；
- probe<N>.py/ui<N>.py 内 log/截图输出路径**指向 work/ddcp<N>/**（批盘档类），脚本本体居
  scripts/ddcp<N>/（批脚本类）——325 两脚本已示范（绝对路径 OUT，挪动安全）；
- seq_lineage<N>.sh 的 gate log tee 至 work/ddcp<N>/；
- 回执申报：脚本路径写 `scripts/ddcp<N>/`、运行产物路径写 `work/ddcp<N>/`，映射面=空
  （新形制无归位步）。

## 四、分类判据两问（防误判）

1. **这文件是"某批的证据/产物"还是"跨批复用的工具"？** 前者→类 1/类 2（带批号）；后者→
   类 3（顶层白名单）或类 5（数据）。
2. **这文件是否被活进程/crontab/在册工作流引用？** 是→类 4（句柄禁挪）或类 3（现役）；拿
   不准→留原位＋回执申报候裁，**勿预裁**。

## 五、325 批自归位实录（T3·挪动制·2026-12-10）

| 旧路径 | 新路径 | 类别 |
|--------|--------|------|
| work/ddcp325/probe325.py | scripts/ddcp325/probe325.py | 批脚本类 |
| work/ddcp325/ui325.py | scripts/ddcp325/ui325.py | 批脚本类 |
| work/ddcp325/seq_lineage325.sh | scripts/ddcp325/seq_lineage325.sh | 批脚本类 |
| work/ddcp325/__pycache__/（ui325 pyc 派生缓存） | scripts/ddcp325/__pycache__/ | 批脚本类（gitignore 覆盖） |

挪动安全性核验：probe325.py 纯 stdout（无文件路径依赖）；ui325.py 输出走绝对路径
`OUT=…/work/ddcp325`（盘档留 work 侧·类 1）；seq_lineage325.sh `cd` 绝对仓根。三脚本挪后
可复跑，映射面=上表 4 行（随回执 330 申报）。work/ddcp325/ 余 21 件 log/盘档留原位（类 1）。

## 附录 A：scripts/ 顶层白名单清单（T2·2026-12-10 实拍·24 文件＋4 目录）

**六绿现役 4 件（scripts 侧）**：`e2e_business.py`·`e2e_import_sys.py`·`e2e_api_coverage.py`·
`smoke_fee283.py`。（六绿另 2 件 probe305.py/ui305.py 在 `work/ddcp305/` 留原位＝327 批禁动
豁免目录〔ddcp305/ddcp323 留原位不挪〕，候选下批随主批归位候裁。）

**328 §六.1 存疑现役留原位 20 件**（逐件在册·回执 328 亲验）：
gen_all_entities.py / gen_az_ddl.py / gen_entities.py / gen_full_ddl.py / gen_views_fix.py /
gen_views_v11.py（gen 族 6）· scan_az.py / scan_modules.py / scan_td_detail.py（scan 族 3）·
field_zh_build.py / decode_to_case.py / patch_interaction_stores.py / audit_interactions.py /
accept_module.py / compare_golden.py / wb_flow_smoke.py / serena_headless_check.py（散件 8·
其中 gen_views_v11↔decode_to_case import 互引＝双双留位自洽）· sync_daily.sh（cron 01:30
现役）· uat_make_datasets.py / uat_polish_idem_test.py（回迁现役）。

**目录 3**：`replay/`（重放通道现役）· `db/`（DB 考据/DDL 工具：column_comments.sql、
DbColsUserUnit.java、DumpSeed/Cred 等·含 .class 编译产物 gitignore 不覆盖已在库）·
`ddcp325/`（本批自归位·类 2 首例）。〔勘误：初版此节曾误书第 4 目录「scripts/ddcp329/」＝
本立制批盘档挂靠——实况批盘档在 `work/ddcp329/`（类 1·scripts/ 侧无 329 目录，mkdir 手误
空目录已 rmdir 即清·回执 330 申报）。〕

合计 24 文件＝4＋20 逐件有名，无未注类件；329 批自产物盘档在 `work/ddcp329/`（类 1）。

## 附录 B：work/ 顶层分类现状（2026-12-10 实拍）

- **现役句柄（类 4·禁挪）**：app23.log、app24.log、sync.log、sync_daily.lock、b1_worklist.json
- **批盘档（类 1）**：ddcp263_auto/、ddcp305/、ddcp323/、ddcp325/、ddcp327/
- **数据资产（类 5·候专批归 work/seed/）**：chunks/、chunks_all.sql、seed_tj0a1~f1.sql（6）、
  rainbow_rcpq_snap_247.dump、rainbow_rcpq_snap249_pre.dump、rainbow_rcpq_snap249_post.dump
  （3 dump）、reader_corpus.txt、v6_drop.sql、v6v2_apply.log、v7_apply.log、v7_apply2.log、
  v7_dump.log、v7_final2.log、v7_final_apply.log、v7_remainder.sql、v7_remainder_apply.log、
  v7_rerun.log（v6/v7 迁移族 10）、tc90_list_fix.sql
- **历史快照（类 6·只进不出）**：backup_tidy_20261210/

> **勘①（2026-12-14·用户直令两批·回执 20261214-386）**：上列类 5 全部 **31 件 20.5G**
> （chunks_all.sql＋chunks/ 9＋seed_tj0a1~f1 6＋v6_drop＋v6v2_apply.log＋v6/v7 迁移族 10＋
> tc90_list_fix.sql＝第一批 27 件 18.4G；rainbow_rcpq_snap_247/snap249_pre/snap249_post
> 3 dump＋reader_corpus.txt＝第二批 4 件 2.1G）已按用户指令归档至 D 盘快照
> `/mnt/d/gtx4060ti16g/SQL中间产物_20261214`（＝work/ 2026-11-10 15:50 时点全量快照，
> 2026-12-14 归位更名）后从本仓 work/ 删除——**类 5 顶层现零在册**，"候专批归
> work/seed/"事项随之消账（D 盘快照即归位终点）。第一批依据＝与快照同名+同大小+
> 同 mtime+md5 双侧 27/27 一致（快照原生即含）；第二批系 12-08 新产物、快照原生没有，
> 走 cp -p 复制补齐→md5 双侧核验 4/4→删除。本批删除为 329 零删除铁律之**用户明令
> 例外**（rm 禁的立制者本人下令＋先归档后删＋三证留痕），非挪动制通道。证据链：
> `work/删除档案_20261214_27件D盘同源.txt`、`work/删除档案_20261214_4件快照与语料.txt`
> （含双侧 md5 四元组）、`work/arch4_20261214_run1.log`（脚本 `work/arch4_20261214.sh`）、
> D 盘 `文档_20261214/README_存档说明.md`（快照说明+复原路径）。迁移正身不受影响：
> git 内 `rcpq-web/src/main/resources/db/` V1–V21 与部署活件 V5/V7 原封未动。
> 类 6 与句柄/盘档两类本两批零触碰。勘后 work/ 顶层实存：句柄（appNN.log 现役代、
> b1_worklist.json）、批盘档 ddcp*（较 12-10 实拍已增多）、类 6 backup_tidy_20261210/、
> 本勘两份删除档案＋arch4 脚本与 run log＋存档说明副本＋cj_legacy_70/local.txt（未注类
> 小件，候下批实拍注类）。〔附录 B 上半部类 4/类 1 行仍为 2026-12-10 实拍原文，未随勘①
> 重写；句柄名单（app23/app24/sync.log/sync_daily.lock）系时点值，现势以现场为准。〕

## 附录 C：立制后首例自产物注类示范（回执 330 面）

- docs/artifact-classification.md — 现役工具类（规范文本·git）
- scripts/ddcp325/{probe325,ui325,seq_lineage325}+__pycache__ — 批脚本类（挪动制·§5 映射）
- work/ddcp329/ — 批盘档类（本批白名单核验盘档）
- （数据资产/历史快照两类本批零产出；句柄类零触碰）
