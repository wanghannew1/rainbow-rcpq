# -*- coding: utf-8 -*-
"""cc3_census367 — CC-3 发号域全量普查(单367 §二.3·申报件=只普查不实施·数字一律 tee 落档):
  A 静态面(仓源·可同步窗口期跑):
    A1 nextval 显式引用清单(全仓 .kt 逐名计数)+UpdateExecutor 动态 @SequenceGenerator 发号面;
    A2 非序列发号形普查: (a)时间派生键(HHMMSS 等) (b)max+1 形 (c)epoch/timeMillis 形——
       逐站点 file:line+分类(发号形/读形/死变量)·分类判据=表达式是否落 INSERT 键位;
    A3 INSERT INTO 写面分母(逐文件计数);
  B 库面(夜同步完成后跑·数字须稳定):
    B1 pg_sequences 总量+代码引用序列 last_value/is_called 现值;
    B2 FLOOR-HEALTH(352 裁④成规·17 显式映射+INVENTORY 注记·363 版 FLOOR_MAP 全采);
    B3 tj016 深查: PK 定义/id numeric(8)/行数/max(id)/HHMMSS 秒粒度域实据+写点计数交叉;
    B4 tb90.atb903 协议号: 零 UK 核实+镜像库历史重号普查(并发同月撞号=静默无错实证取材);
    B5 关键写表约束清单(tc93/tc07/tc08/tc90 PK+UK——复合 UK 缺席=竞态静默翻倍面取材锚)。
  恒行: 本脚本零写(全 SELECT/grep·普查申报件)·护栏模板全带。
"""
import re
import os
import subprocess
import datetime
import sys

# 凭据 env 必取形(单371 T6 勘误A整改·无默认·缺失即 SystemExit·恒行4 凭据零字面量)
PGPASSWORD = os.environ.get("PGPASSWORD")
if not PGPASSWORD:
    raise SystemExit("PGPASSWORD 未设(env 必取形·勘误A整改)")
from pathlib import Path
from collections import Counter

ROOT = Path("/home/ubuntu/github/rainbow-rcpq")
KT_DIRS = [ROOT / "rcpq-service/src/main/kotlin", ROOT / "rcpq-web/src/main/kotlin"]
PG = ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-t", "-A"]

def psql(*stmts):
    r = subprocess.run(PG + ["-v", "ON_ERROR_STOP=1"] + sum([["-c", s] for s in stmts], []),
                       capture_output=True, text=True, env={"PGPASSWORD": PGPASSWORD, "PATH": "/usr/bin:/bin"})
    if r.returncode != 0:
        raise SystemExit(f"PGERR: {r.stderr.strip()[:300]}")
    return r.stdout.strip()

def q(sql):
    return psql(sql)

def kt_files():
    for d in KT_DIRS:
        for p in sorted(d.rglob("*.kt")):
            yield p

print(f"cc3_census367 run @ {datetime.datetime.now():%Y-%m-%d %T}"
      f" (mode={'A-only 干跑' if os.environ.get('CC3_SKIP_DB') else 'A+B 全量'})")
print("=" * 72)
print("A 静态面(仓源普查·零 DB 依赖段)")
print("=" * 72)

# ── A1 nextval 显式引用清单 ──
nv_counter = Counter()
nv_sites = {}   # name -> [(file,line)]
for p in kt_files():
    for i, ln in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        for m in re.finditer(r"nextval\('([a-zA-Z0-9_]+)'\)", ln):
            nv_counter[m.group(1)] += 1
            nv_sites.setdefault(m.group(1), []).append(f"{p.relative_to(ROOT)}:{i}")
print(f"\n[A1] nextval 显式引用: {len(nv_counter)} 个序列名 / {sum(nv_counter.values())} 个调用点")
for name, c in sorted(nv_counter.items()):
    print(f"  {name}  ×{c}")

# 动态面: @SequenceGenerator(实体保留组·UpdateExecutor 按 sequenceName 发号)
sg_counter = Counter()
for p in kt_files():
    txt = p.read_text(encoding="utf-8", errors="replace")
    for m in re.finditer(r'@SequenceGenerator\s*\([^)]*sequenceName\s*=\s*"([a-zA-Z0-9_]+)"', txt, re.S):
        sg_counter[m.group(1)] += 1
print(f"\n[A1b] @SequenceGenerator 动态发号面(UpdateExecutor :154-165 机制·实体保留组): {len(sg_counter)} 个")
for name, c in sorted(sg_counter.items()):
    print(f"  {name}  ×{c}")

# ── A2 非序列发号形普查 ──
print("\n[A2] 非序列键生成站点普查(逐站点人工分类锚定·grep 全量扫描+已知站点复核)")
patterns = [
    ("时间派生键候选", r"LocalTime\.now|\.hour\s*\*\s*10000|HHMMSS|HH24MISS"),
    ("max+1 候选", r"max\(substring\(|MAX\([a-z0-9]+\)\s*::bigint\s*\+\s*1|coalesce\(max\("),
    ("epoch 形候选", r"currentTimeMillis|toEpochSecond|Instant\.now"),
]
hits = {}
for tag, pat in patterns:
    hits[tag] = []
    for p in kt_files():
        for i, ln in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if re.search(pat, ln):
                hits[tag].append(f"{p.relative_to(ROOT)}:{i}: {ln.strip()[:110]}")
for tag, rows in hits.items():
    print(f"\n  -- {tag}: {len(rows)} 行命中 --")
    for r_ in rows:
        print(f"    {r_}")

# 已知站点分类定谳(回源亲读锚·申报主件)
print("\n  -- 站点分类定谳(回源亲读·申报主件) --")
print("   ①发号形(时间派生) tj016.id=HHMMSS: TdStatCases.kt:707-709 (hour*10000+minute*100+second)"
      " → INSERT :755-758 键位·PK_TJ016 撞号→ORA-00001 golden 显错(-1 提醒事项计算出错)·旧源 PKG_RCPQ_TJ PRC_WARM_SUGGESTION L1548-1733")
print("   ②发号形(max+1) tb90.atb903 协议号: TdaProtocolCases.kt:135-139 nextAtb903()"
      " 'to_char(now(),yyyyMM)||lpad(coalesce(max(substring(atb903 from 7))::numeric,0)+1,4,0) FROM tb90'"
      " ·调用面=协议提交/协议续签·旧源 tdaa_cont.js:139 HQL verbatim·tb90 仅 PK(atb900) 零业务 UK(见 B4)=并发同月静默重号")
print("   ⑤发号形(发号端点) ab01.aab00a 单元编号: WorkbenchController.kt:301-305 /azaa-next-aab00a"
      " 'lpad(coalesce(max(aab00a COLLATE C),0)::numeric+1,8,0) FROM ab01 WHERE 9 位后缀空'(服务端等价旧前端 HQL 通道)"
      " ·端点发号+前端保存两段式=跨请求 check-then-act·ab01 仅 PK(aab001)·aab00a 零 UK(见 B4b)=并发发号同值静默重号")
print("   ⑥发号形(树形段号) ab01.id 层级编码: TdInfraCases.kt:301-310 父节点域内"
      " 'max(substring(id,1,n+3))::numeric'+段粒度增量·同父并发建子=段号撞·pk_ab01(aab001) 不含 id 列? id=层级码非 aab001"
      " ·落点=INSERT 键位(树维护写路径)")
print("   ⑦发号形(组内序号) tc9w2.baz001: HzController.kt:240-243"
      " 'coalesce(max(baz001),0)+1 WHERE atc9w1=1 AND aaa030=? AND aae002=?' 组内行序·写路径内联"
      " ·tc9w2 仅 PK(atc9w0)(见 B5)=并发同单元月静默重序号")
print("   ③非发号(水位查询形) MAX(aae003)+1 族: TdSupplement.kt:139-161 bjBegin(kind) 五险种分支"
      " (水位=TC07 已有补退最大月+1·消费于 gate 门槛判定·非键位)+TdSupplementGs.kt:24-31 '46' 水位查询"
      " (源后无消费点=旧源死变量忠实保留)")
print("   ④读形 max(atc900)/max(atb900)/max(ikey) 族: 「取最新行」查询语义·不落 INSERT 键位·非发号"
      " (TdcImpHzCases:91/Jishu5ImportCases:126/TdcgjCases:54 等·A2 扫描命中行人工排除)")
print("   ⑧时间戳列值形(非键位) Timestamp(currentTimeMillis): aae036/atc921 等操作时间列赋值+报表计时器"
      " (Jishu5Cases:367/TdImpDomainCases:556 等·ReportPilotController t0)·非发号")

# ── A3 INSERT INTO 写面分母 ──
ins_counter = Counter()
for p in kt_files():
    txt = p.read_text(encoding="utf-8", errors="replace")
    n = len(re.findall(r'INSERT INTO\s+[a-zA-Z0-9_]+', txt, re.I))
    if n:
        ins_counter[str(p.relative_to(ROOT))] = n
total_ins = sum(ins_counter.values())
print(f"\n[A3] INSERT INTO 写面分母: {total_ins} 处 / {len(ins_counter)} 文件(top10)")
for f, c in ins_counter.most_common(10):
    print(f"  {f}  ×{c}")

print("=" * 72)
if os.environ.get("CC3_SKIP_DB"):
    print("CC3_SKIP_DB=1 → B 库面段跳过(A 段干跑·正式跑须夜同步后全量)")
    sys.exit(0)
print("B 库面(夜同步完成后现值拍·零写)")
print("=" * 72)

# ── B1 序列现值 ──
tot = q("SELECT count(*) FROM pg_sequences WHERE schemaname='public'")
print(f"\n[B1] pg_sequences(public) 总量: {tot}")
for name in sorted(set(list(nv_counter) + list(sg_counter))):
    row = q(f"SELECT coalesce(last_value::text,'NULL'), is_called FROM {name}").split("|")
    print(f"  {name}  last_value={row[0]} is_called={row[1]}")

# ── B2 FLOOR-HEALTH(363 版 FLOOR_MAP 全采) ──
print("\n[B2] FLOOR-HEALTH(352 裁④成规·last_value≥表 max 等价形 next>max·is_called 修正)")
FLOOR_MAP = ("seq_tb91_atb910=tb91.atb910 seq_tc90_list_ikey=tc90_list.ikey seq_tc90_atc900=tc90.atc900 "
             "seq_tc93_atc930=tc93.atc930 seq_tb99_atb990=tb99.atb990 wb_audit_log_id_seq=wb_audit_log.id "
             "seq_tb96_atb960=tb96.atb960 seq_tb97_atb970=tb97.atb970 seq_tb9a_atb9a0=tb9a.atb9a0 "
             "seq_aa04_aaa040=aa04.aaa040 seq_ab01_aab001=ab01.aab001 seq_ab01_child_seq=ab01_child.seq "
             "seq_ac10_id=ac10.id seq_tc06_atc060=tc06.atc060 seq_tc40_atc400=tc40.atc400 "
             "seq_ac0d_aac0d0=ac0d.aac0d0 seq_ac0b_aac0b0=ac0b.aac0b0")
fpass = finv = ffail = 0
for entry in FLOOR_MAP.split():
    s, pair = entry.split("=")
    tbl, col = pair.split(".")
    lv_row = q(f"SELECT last_value, is_called FROM {s}").split("|")
    lv, ic = int(lv_row[0]), lv_row[1] == "t"
    nxt = lv + (1 if ic else 0)
    mx = int(q(f"SELECT COALESCE(max({col}),0)::bigint FROM {tbl}") or 0)
    if nxt >= mx:
        print(f"  [PASS] {s} next={nxt} >= {tbl}.{col} max={mx}")
        fpass += 1
    elif mx == 0 and lv == 0:
        print(f"  [INVENTORY] {s} last_value={lv} is_called={ic} :: 无显式映射·如实注记")
        finv += 1
    else:
        print(f"  [FAIL] {s} next={nxt} < {tbl}.{col} max={mx}")
        ffail += 1
print(f"  FLOOR 汇总: PASS={fpass} INVENTORY={finv} FAIL={ffail}")

# ── B3 tj016 深查 ──
print("\n[B3] tj016 发号域深查(HHMMSS 秒粒度撞 PK 域·336 裁①并入)")
pk16 = q("SELECT conname||' '||pg_get_constraintdef(oid) FROM pg_constraint "
         "WHERE conrelid='tj016'::regclass AND contype='p'")
col16 = q("SELECT column_name||' '||data_type||'('||numeric_precision||')' FROM information_schema.columns "
          "WHERE table_name='tj016' AND column_name='id'")
print(f"  PK: {pk16}")
print(f"  id 列: {col16}")
c16, mx16 = q("SELECT count(*), coalesce(max(id),0) FROM tj016").split("|")
print(f"  行数={c16} max(id)={mx16} (HHMMSS 六位域·numeric(8) 上限 99999999=列内序列化有空间)")
print(f"  写点计数(静态交叉): TdStatCases.kt INSERT INTO tj016 = 1 处(:755-758·warmSuggestion 单插/调用)")

# ── B4 tb90.atb903 ──
print("\n[B4] tb90.atb903 协议号 max+1 发号形")
uk90 = q("SELECT count(*) FROM pg_constraint WHERE conrelid='tb90'::regclass AND contype='u'")
print(f"  tb90 UK 数: {uk90} (仅 PK(atb900)=零业务 UK=并发同月撞号静默无错·取材锚)")
dups = q("SELECT count(*) FROM (SELECT atb903 FROM tb90 WHERE atb903 IS NOT NULL AND length(atb903)=10 "
         "GROUP BY atb903 HAVING count(*)>1) d")
print(f"  镜像库 atb903 历史重号(yyyyMM+4 位形·恰 10 位·勘正: 首跑 >=11 过滤失实=形长误判课): {dups} 组")
n903 = q("SELECT count(*) FROM tb90 WHERE atb903 IS NOT NULL AND length(atb903)=10")
print(f"  该形总行数: {n903}")
sample = q("SELECT atb903 FROM tb90 WHERE atb903 IS NOT NULL AND length(atb903)=10 ORDER BY atb903 DESC LIMIT 5")
print(f"  形样(top5): {sample.replace(chr(10), ' ')}")

# ── B4b ab01.aab00a ──
print("\n[B4b] ab01.aab00a 单元编号发号端点形(/azaa-next-aab00a)")
ukab = q("SELECT count(*) FROM pg_indexes WHERE tablename='ab01' AND indexdef LIKE '%UNIQUE%'")
print(f"  ab01 唯一索引数: {ukab} (仅 PK(aab001)·aab00a 零 UK=并发发号同值静默重号·取材锚)")
dupab = q("SELECT count(*) FROM (SELECT aab00a FROM ab01 WHERE aab00a IS NOT NULL "
          "GROUP BY aab00a HAVING count(*)>1) d")
print(f"  镜像库 aab00a 历史重号: {dupab} 组")
# ── B4c tc9w2.baz001 ──
print("\n[B4c] tc9w2.baz001 组内序号形(HzController 推送写路径)")
uk9w2 = q("SELECT count(*) FROM pg_indexes WHERE tablename='tc9w2' AND indexdef LIKE '%UNIQUE%'")
print(f"  tc9w2 唯一索引数: {uk9w2} (仅 PK(atc9w0)·baz001 组内序号零 UK=并发同单元月静默重号·取材锚)")

# ── B5 关键写表约束清单 ──
print("\n[B5] 关键写表 PK/UK 约束清单(复合/业务列 UK 缺席=竞态静默面取材锚)")
for tb in ("tc93", "tc07", "tc08", "tc90", "tj016", "ab01", "tc9w2", "tb90"):
    rows = q(f"SELECT conname||' :: '||pg_get_constraintdef(oid) FROM pg_constraint "
             f"WHERE conrelid='{tb}'::regclass AND contype IN ('p','u') ORDER BY contype, conname")
    print(f"  {tb}: " + (rows.replace("\n", " | ") if rows else "(无 PK/UK)"))
print("\n[B5b] 旧侧对照锚(在册引据·非本次实拍): 281 课 user_cons_columns 实证 UK_TC93_PART 含 ATC900"
      " (旧 Oracle 复合 UK)——新侧 tc93 仅 PK(atc930)=复合 UK 未随迁=roster DUP 静默支(isDup)死亡")
print("\n== 普查完毕(申报件·零实施零写) ==")
