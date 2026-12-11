# -*- coding: utf-8 -*-
"""structure_freeze371 — 单371 批结构冻结后态快照+对 367 基线 diff(单369 §三.2 结构冻结门):
  同形四段(表列/constraints(pk/unique)/sequences/views)重拍, 与 work/ddcp367/367_structure_freeze_post.log
  逐段 diff=零 DDL 对拍; 本批后态快照落档 work/ddcp371/371_structure_freeze_post.log 作后批基线。
  勘误B 口径标注: 523=information_schema.table_constraints PK/UNIQUE(public schema 视角);
  全类型=1907(PK 523+CHECK 1384·同视角); pg_constraint 原生全库=635(p585/u48/c2·含非 public schema)。
  恒行: 纯读 catalog 零写零 DDL。
"""
import os
import subprocess
import sys
import datetime

BASE = "work/ddcp367/367_structure_freeze_post.log"
OUT = "work/ddcp371/371_structure_freeze_post.log"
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

print(f"== 371 批结构冻结后态快照+367 基线 diff @ {datetime.datetime.now():%F %T}")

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

# 勘误B 口径标注行(全类型)
tc = psql("SELECT constraint_type, count(*) FROM information_schema.table_constraints "
          "WHERE constraint_schema='public' GROUP BY 1 ORDER BY 2 DESC")
print("== 勘误B 口径标注(table_constraints public 全类型) ==")
for ln in tc.splitlines():
    print("  " + ln.replace("|", "="))
nat = psql("SELECT contype, count(*) FROM pg_constraint GROUP BY 1 ORDER BY 2 DESC")
print("== pg_constraint 原生全库(含非 public schema·对照面) ==")
for ln in nat.splitlines():
    print("  " + ln.replace("|", "="))

# 对 367 基线逐段 diff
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

print(f"367 基线行数 = {base_counts}·本批行数 = "
      f"{counts['columns']}/{counts['constraints']}/{counts['sequences']}/{counts['views']}")
chk("SUM 四数与 367 基线全等(零 DDL)", base_counts == f"{counts['columns']}/{counts['constraints']}/{counts['sequences']}/{counts['views']}")

for k in secs:
    a, b = base_secs[k].splitlines(), cur[k].splitlines()
    if a == b:
        print(f"[PASS] 段 {k} 逐行全等({len(a)} 行)")
    else:
        diff = [(i, x, y) for i, (x, y) in enumerate(zip(a, b)) if x != y]
        extra = (len(a), len(b))
        print(f"[FAIL] 段 {k} 有差({extra[0]}→{extra[1]} 行·前 5 差: {diff[:5]})")
        FAILS.append(f"段{k}有差")

# 后态快照落档(下批 diff 基线)
with open(OUT, "w", encoding="utf-8") as f:
    f.write(f"== 371 批结构冻结后态快照 @ {datetime.datetime.now():%F %T} ==\n")
    f.write("-- 本批零 DDL 申报: 全批 DB 语句谱系=探针夹具 INSERT/DELETE+纯读(盘档 log 可查)·零 CREATE/ALTER/DROP/setval --\n")
    f.write("== tables/columns ==\n" + cur["columns"] + "\n")
    f.write("== constraints(pk/unique) ==\n" + cur["constraints"] + "\n")
    f.write("== sequences(def) ==\n" + cur["sequences"] + "\n")
    f.write("== views ==\n" + cur["views"] + "\n")
    f.write("== snapshot 行数: 表列/约束/序列/视图 ==\n")
    f.write(f"{counts['columns']}/{counts['constraints']}/{counts['sequences']}/{counts['views']}\n")
print(f"== 后态快照落档 {OUT}(下批 diff 基线)")

print(f"\n══ STRUCTURE-FREEZE-371: {'PASS' if not FAILS else 'FAIL=' + str(FAILS)} ══")
sys.exit(1 if FAILS else 0)
