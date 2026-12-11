# 380 批考据证据归档（2026-12-12）

单380（.70 远程部署=迁移链净库实弹清洗）的回源实文证据件，从 work/ddcp380/ 归档入仓
（work/ 为 gitignore 不持久区；回执 20261212-380 §八铁律10 引据「在档」的实体即本目录）。

## 内容

- **380_def_*.sql（15 件）** — dev 库 `pg_get_viewdef` 真身提取：V_TC90_DFGZ/V_TC9A/
  V_TC90_TB90_TB93/V_TC93_ZCXJ/V_AC10/V_AC10_ZCXJ/V_TB93_TC93/V_TB93_TC93_ZCXJ/
  V_AB01_TB90_TB93（含 bae_void='0' 逻辑删过滤=对拍门真差补账依据）/V_TC90_XZGJJ±1/
  V_TC90_XZGS/V_TC90_XZSB/V_TC90_XZYB±1±2/V_TC90_AB01_TB93。
  迁移文件中对应段（V6b/V11·带 380勘 注释）即按这些实文逐字恢复。
- **380_fn_*.sql（4 件）** — dev 库 `pg_get_functiondef` 真身提取：to_char(numeric)/
  to_number(text)/fun_缴费基数(text×4)/fun_缴费基数(…numeric 重载委托形)。
  V6b 头部辅助函数前置块与 pkg_common 桥的补账依据。
- **380_nine_tables_dump.sql** — 九张同步周边外空表（aa75/aa77/aa78/ab01_lb/tb8a/
  yth_dwcb/yth_dwjf/yth_grcb/yth_grjf）的 dev `pg_dump --schema-only` 原始转储；
  scripts/db/380_nine_tables.sql（幂等化补丁件）的生成源。
- **mig_order.txt** — 本地净库干跑床（rcpq_dryrun380·run1-21 迭代）的 23 文件执行序
  （deploy_oneclick.sh 的 sort -V + awk V6b 后插位同形）。

## 性质

只读归档，不参与部署执行（部署走 rcpq-web/src/main/resources/db/ 迁移链 +
scripts/db/ 补丁册）；用途=回执引据回源+后续对拍基准。regenerate 关系：
mig_order.txt 可由 deploy_oneclick.sh 排序逻辑重建，其余为 dev 服役态快照
（dev 侧再手修后需重新提取才有新基线）。
