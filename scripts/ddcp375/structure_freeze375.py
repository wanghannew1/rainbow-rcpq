# -*- coding: utf-8 -*-
"""structure_freeze375 — 单375 批结构冻结后态快照+对 371 基线 diff(单369 §三.2 结构冻结门承袭):
  同形四段(表列/constraints(pk/unique)/sequences/views)重拍, 与 work/ddcp371/371_structure_freeze_post.log
  对拍。本批 DDL 申报=T1 申报制两件(回执 376 必附项①): seq_tb90_atb903=既有序列激活(setval 重锚
  ·零 catalog 变化) + seq_ab01_aab00a=CREATE 新建(唯一新增 catalog 行)。
  → sequences 段预期=恰 +1 行「seq_ab01_aab00a|bigint」其余逐行全等; columns/constraints/views
  三段预期=逐行全等(24582/523/80)。
  本批后态快照落档 work/ddcp375/375_structure_freeze_post.log 作后批基线。
  恒行: 本 py 纯读 catalog 零写零 DDL·PGPASSWORD env 必取形(勘A)。
"""
import os
import subprocess
import sys
import datetime

BASE = "work/ddcp371/371_structure_freeze_post.log"
OUT = "work/ddcp375/375_structure_freeze_post.log"
NEW_SEQ_LINE = "seq_ab01_aab00a|bigint"  # T1 申报唯一新增(裁1案A CREATE·已实弹在案)
FAILS = []

def chk(tag, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {tag}" + (f" :: {detail}" if detail else ""))
    if not ok:
        FAILS.append(tag)

def psql(sql):
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq",
                        "-t", "-A", "-F", "|", "-v", "ON_ERROR_STOP=1", "-c", sql],
                       capture_output=True, text=True,
                       env={"PGPASSWORD": os.environ["PGPASSWORD"], "PATH": "/usr/bin:/bin"})
    if r.returncode != 0:
        raise SystemExit(f"PGERR: {r.stderr.strip()[:200]}")
    return r.stdout.rstrip("\n")

print(f"== 375 批结构冻结后态快照+371 基线 diff @ {datetime.datetime.now():%F %T}")

secs = {
    "columns": "SELECT table_name, ordinal_position, column_name, data_type, "
               "coalesce(character_maximum_length::text,''), is_nullable, coalesce(column_default,'') "
               "FROM information_schema.columns WHERE table_schema='public' ORDER BY table_name, ordinal_position",
    "constraints": "SELECT table_name, constraint_name, constraint_type FROM information_schema.table_constraints "
                   "WHERE constraint_schema='public' AND constraint_type IN ('PRIMARY KEY','UNIQUE') ORDER BY 1,2",
    "sequences": "SELECT sequencename, data_type FROM pg_sequences WHERE schemaname='public' ORDER BY 1",
    "views": "SELECT viewname FROM pg_views WHERE schemaname='public' ORDER BY 1",
}
cur = {k: psql(v) for k, v in secs.items()}
counts = {k: len(v.splitlines()) for k, v in cur.items()}
print(f"== snapshot 行数: 表列/约束/序列/视图 ==\n{counts['columns']}/{counts['constraints']}/{counts['sequences']}/{counts['views']}")

# 勘误B 口径标注行(全类型·371 批口径延续)
tc = psql("SELECT constraint_type, count(*) FROM information_schema.table_constraints "
          "WHERE constraint_schema='public' GROUP BY 1 ORDER BY 2 DESC")
print("== 勘误B 口径标注(table_constraints public 全类型) ==")
for ln in tc.splitlines():
    print("  " + ln.replace("|", "="))
nat = psql("SELECT contype, count(*) FROM pg_constraint GROUP BY 1 ORDER BY 2 DESC")
print("== pg_constraint 原生全库(含非 public schema·对照面) ==")
for ln in nat.splitlines():
    print("  " + ln.replace("|", "="))

# 对 371 基线逐段对拍
base_txt = open(BASE, encoding="utf-8").read()
marks = ["== tables/columns ==", "== constraints(pk/unique) ==", "== sequences(def) ==", "== views ==",
         "== snapshot 行数: 表列/约束/序列/视图 =="]
pos = [base_txt.index(m) for m in marks]
base_secs = {
    "columns": base_txt[pos[0] + len(marks[0]):pos[1]].strip(),
    "constraints": base_txt[pos[1] + len(marks[1]):pos[2]].strip(),
    "sequences": base_txt[pos[2] + len(marks[2]):pos[3]].strip(),
    "views": base_txt[pos[3] + len(marks[3]):pos[4]].strip(),
}
base_counts = base_txt[pos[4] + len(marks[4]):].strip().splitlines()[0]

print(f"371 基线行数 = {base_counts}·本批行数 = "
      f"{counts['columns']}/{counts['constraints']}/{counts['sequences']}/{counts['views']}")
# 本批申报差=仅 sequences 675→676(+1 CREATE)·余三数全等(与 T1 必附项①逐件写明同源)
b_c, b_k, b_s, b_v = base_counts.split("/")
chk("SUM 四数=基线+申报差(列/约束/视图全等+序列 675→676)",
    base_counts == f"{counts['columns']}/{counts['constraints']}/{counts['sequences']}/{counts['views']}"
    if False else
    (b_c == str(counts['columns']) and b_k == str(counts['constraints'])
     and b_v == str(counts['views']) and int(b_s) + 1 == counts['sequences']),
    f"基线={base_counts} 本批={counts['columns']}/{counts['constraints']}/{counts['sequences']}/{counts['views']}")

for k in ("columns", "constraints", "views"):
    a, b = base_secs[k].splitlines(), cur[k].splitlines()
    if a == b:
        print(f"[PASS] 段 {k} 逐行全等({len(a)} 行)")
    else:
        diff = [(i, x, y) for i, (x, y) in enumerate(zip(a, b)) if x != y]
        print(f"[FAIL] 段 {k} 有差({len(a)}→{len(b)} 行·前 5 差: {diff[:5]})")
        FAILS.append(f"段{k}有差")

# sequences 段: 申报差=恰 NEW_SEQ_LINE 一行·双向差集(新增恰 1/移除恰 0·名键唯一=行级完备)
bs = set(base_secs["sequences"].splitlines())
cs = set(cur["sequences"].splitlines())
added, removed = cs - bs, bs - cs
chk("段 sequences 新增=恰申报一行(T1 申报清单逐条对)", added == {NEW_SEQ_LINE}, f"added={sorted(added)}")
chk("段 sequences 移除=零(既有全在册含 atb903 激活零 catalog 面)", removed == set(), f"removed={sorted(removed)}")

# 后态快照落档(下批 diff 基线)
with open(OUT, "w", encoding="utf-8") as f:
    f.write(f"== 375 批结构冻结后态快照 @ {datetime.datetime.now():%F %T} ==\n")
    f.write("-- 本批 DDL 申报(回执 376 T1 必附项①): seq_tb90_atb903 既有激活(setval 554 重锚·零 catalog)"
            "+ seq_ab01_aab00a CREATE(唯一新增行)·其余零 DDL --\n")
    f.write("== tables/columns ==\n" + cur["columns"] + "\n")
    f.write("== constraints(pk/unique) ==\n" + cur["constraints"] + "\n")
    f.write("== sequences(def) ==\n" + cur["sequences"] + "\n")
    f.write("== views ==\n" + cur["views"] + "\n")
    f.write("== snapshot 行数: 表列/约束/序列/视图 ==\n")
    f.write(f"{counts['columns']}/{counts['constraints']}/{counts['sequences']}/{counts['views']}\n")
print(f"== 后态快照落档 {OUT}(下批 diff 基线)")

print(f"\n══ STRUCTURE-FREEZE-375: {'PASS' if not FAILS else 'FAIL=' + str(FAILS)} ══")
sys.exit(1 if FAILS else 0)
