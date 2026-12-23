#!/usr/bin/env python3
"""gen_sweep_parse_census.py — seq_sweep ELSE 臂同型普查清单生成器(单495 制度包①·2026-12-23).
按 seq_sweep.sql 的 parse 算法(CASE 显式臂+ELSE regexp_replace 末段)穷举 map.tsv 全量序列,
逐序列产出: parse 结果(tbl,col)/表存在/列存在/现值/列max/与权威目标的偏差标记。
风险两型: A=parse 出的列不存在(sweep 静默跳·无害但清单留痕) B=列存在但权威目标不同
(sweep 按错误表校准=误灌点·须排除或修 parse)。用法: python3 gen_sweep_parse_census.py > census.sql
然后 psql -f census.sql(WSL/.70 各跑一轮)。map.tsv 权威映射源=work/ddcp495/map.tsv"""
import os, shutil

BASE = os.path.dirname(os.path.abspath(__file__))
MAP = os.path.join(BASE, "map.tsv")
if not os.path.exists(MAP):
    alt = os.path.join(BASE, "../../work/ddcp495/map.tsv")
    if os.path.exists(alt):
        shutil.copy(alt, MAP)

# seq_sweep.sql 的显式 CASE 臂(后缀→列名), 与 sweep 实文逐字同源
CASE_ARMS = [("_id", "id"), ("_atc9w0", "atc9w0"), ("_atc9u0", "atc9u0"),
             ("_atc090", "atc090"), ("_atc930", "atc930"), ("_tc90yyid", "tc90yyid")]

targets = {}
for line in open(MAP):
    p = line.rstrip("\n").split("\t")
    if len(p) == 4:
        targets[p[0]] = (p[1], p[2])

rows = ["\\pset pager off",
        "-- sweep_parse_census: 全序列按 seq_sweep parse 算法逐点体检(495 制度包①)"]
for seq in sorted(targets):
    tgt_tbl, tgt_col = targets[seq]
    rest = seq[4:]  # sweep: substring(s from 5)=SQL 1 起步=去 'seq_' 4 字节(python 0 起步 [4:])
    col = None
    for suf, c in CASE_ARMS:
        if rest.endswith(suf):
            col = c
            break
    if col is None:
        col = rest.rsplit("_", 1)[-1]  # ELSE regexp_replace '^.*_'
    tbl = rest[: len(rest) - len(col) - 1]
    flag = "MISMATCH" if (tgt_tbl != "?" and (tgt_tbl, tgt_col) != (tbl, col)) else ""
    # 注: 不含目标表 max() 值列——不存在表在 plan 期即死整条语句(CASE 护不住关系解析),
    # 值面归 census2_mapped 管, 本普查只做 parse 分类(表/列存在性+权威目标偏差)。
    rows.append(
        f"SELECT '{seq}' seq, '{tbl}' p_tbl, '{col}' p_col,"
        f" to_regclass('{tbl}') IS NOT NULL tbl_ok,"
        f" EXISTS(SELECT 1 FROM information_schema.columns WHERE table_name='{tbl}' AND column_name='{col}') col_ok,"
        f" pg_sequence_last_value('{seq}'::regclass)::text cur,"
        f" COALESCE(NULLIF('{tgt_tbl}','?')||'.', '')||'{tgt_col}' map_tgt,"
        f" '{flag}' flag")
    rows.append("UNION ALL")
rows[-1] = rows[-1].replace("UNION ALL", "")
rows.append("ORDER BY seq;")
print("\n".join(rows))
