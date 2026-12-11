# -*- coding: utf-8 -*-
"""cc5_lockorder371 — CC-5 锁序普查(单371 T5·申报件零实施·rc=0 产出 work/ddcp371 普查账):
  普查面=①全仓 FOR UPDATE 库存(四标位=唯二文件四处·其余零) ②四链根行序事件链
  (fun span 内 LOCK/DELETE/UPDATE/INSERT 按行序=锁获取序近似·文件内行序近似跨文件
  委托不入序=申报口径) ③链对共享表反转检测 ④shouUnit 门基数实证(tb93 PK(atb930)
  单行门=无序扫描反转面证伪·净发现) ⑤全仓 @Transactional 多表写链候选清点。
  证据纪律: 全部断言锚回源实文 grep 行号·基数面 psql 只读实证·恒行零写零 DDL。
"""
import os
import re
import subprocess
import sys
import datetime

SVC = "rcpq-service/src/main/kotlin/com/jlrc/rcpq/service"
FAILS = []

def chk(tag, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {tag}" + (f" :: {detail}" if detail else ""))
    if not ok:
        FAILS.append(tag)

def psql1(sql):
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-t", "-A", "-c", sql],
                       capture_output=True, text=True,
                       env={"PGPASSWORD": os.environ["PGPASSWORD"], "PATH": "/usr/bin:/bin"})
    if r.returncode != 0:
        raise SystemExit(f"PGERR: {r.stderr.strip()[:200]}")
    return r.stdout.strip()

print(f"cc5_lockorder371 @ {datetime.datetime.now():%Y-%m-%d %T} (申报件·零实施)")

# ---- A1 全仓 FOR UPDATE 库存(应恰 4 处·两文件) ----
fu = []
for root, _, files in os.walk(SVC):
    for fn in files:
        if not fn.endswith(".kt"):
            continue
        p = os.path.join(root, fn)
        for i, line in enumerate(open(p, encoding="utf-8"), 1):
            if "FOR UPDATE" in line and not line.strip().startswith(("//", "*", "/*")):
                m = re.search(r"FROM\s+(\w+)", line)
                fu.append((p.replace(SVC + "/", ""), i, m.group(1) if m else "?",
                           line.strip()[:90]))
print(f"\nA1 全仓 FOR UPDATE 库存 = {len(fu)} 处")
for rel, ln, tbl, txt in fu:
    print(f"  {rel}:{ln} 表={tbl}  {txt}")
chk("A1 FOR UPDATE 恰 4 处", len(fu) == 4, str([(r, l) for r, l, _, _ in fu]))
chk("A1 全部锚基表(tb93/tc90 无视图)", all(t in ("tb93", "tc90") for _, _, t, _ in fu),
    str(sorted({t for _, _, t, _ in fu})))

# ---- A2 四链根行序事件链 ----
RE_LOCK = re.compile(r"FOR UPDATE")
RE_INS = re.compile(r'INSERT INTO (\w+)|insertRow\w*\("(\w+)"')
RE_UPD = re.compile(r"UPDATE (\w+) SET", re.I)
RE_DEL = re.compile(r"DELETE FROM (\w+)", re.I)

CHAINS = [("roster", "td/TdRosterCases.kt", "roster"),
          ("detail", "td/TdSupplement.kt", "detail"),
          ("shouUnit", "td/TdSupplementWave2.kt", "shouUnit"),
          ("lastDetail", "td/TdSupplementWave2.kt", "lastDetail")]

def fun_span(path, fname):
    lines = open(path, encoding="utf-8").readlines()
    starts = [(i, m.group(1)) for i, l in enumerate(lines) if (m := re.match(r"    fun (\w+)\(", l))]
    for idx, (i, nm) in enumerate(starts):
        if nm == fname:
            end = starts[idx + 1][0] if idx + 1 < len(starts) else len(lines)
            return lines[i:end], i + 1
    raise SystemExit(f"fun {fname} 未找到于 {path}")

chain_events = {}
print("\nA2 四链根行序事件链(LOCK/写面按文件行序=锁获取序近似)")
for cname, rel, fname in CHAINS:
    span, base = fun_span(os.path.join(SVC, rel), fname)
    ev = []
    for j, l in enumerate(span):
        ln = base + j
        if l.strip().startswith(("//", "*", "/*")):
            continue
        if RE_LOCK.search(l):
            t = re.search(r"FROM\s+(\w+)", l)
            ev.append((ln, "LOCK", t.group(1) if t else "?"))
            continue
        if (m := RE_INS.search(l)):
            ev.append((ln, "INS", m.group(1) or m.group(2)))
        elif (m := RE_UPD.search(l)):
            ev.append((ln, "UPD", m.group(1)))
        elif (m := RE_DEL.search(l)):
            ev.append((ln, "DEL", m.group(1)))
    ev.sort()
    chain_events[cname] = ev
    seq = " → ".join(f"{op.lower()}:{t}" for _, op, t in ev)
    print(f"  {cname:11s} ({rel}:{base}起): {seq}")
    lk = [t for _, op, t in ev if op == "LOCK"]
    chk(f"A2 {cname} 链首即 LOCK(读前排队形)", bool(lk) and ev[0][1] == "LOCK",
        f"首事件={ev[0][1] if ev else '无'}·锁表={lk}")

# ---- A3 链对共享表反转检测 ----
print("\nA3 链对反转检测(共享表 X 先 A 后 B vs Y 先 B 后 A=理论死锁候选)")
inv = []
names = list(chain_events)
for xi in range(len(names)):
    for yi in range(xi + 1, len(names)):
        x, y = names[xi], names[yi]
        tx = [t for _, _, t in chain_events[x]]
        ty = [t for _, _, t in chain_events[y]]
        shared = set(tx) & set(ty)
        for a in shared:
            for b in shared:
                if a >= b:
                    continue
                xa, xb = tx.index(a), tx.index(b)
                ya, yb = ty.index(a), ty.index(b)
                if (xa < xb) != (ya < yb):
                    inv.append((x, y, f"{a}/{b}: {x}序 {a}@{xa}<{b}@{xb} vs {y}序 {a}@{ya}>{b}@{yb}" if xa > xb or ya > yb else ""))
                    inv[-1] = (x, y, f"{x}={tx} {y}={ty}")
print(f"  反转候选 = {len(inv)} 对" + ("".join(f"\n  ⚠ {i}" for i in inv)))
chk("A3 四链间零反转(同表链均同门先行)", not inv, str(inv))

# ---- A4 shouUnit 门基数实证(无序扫描反转面证伪·净发现) ----
print("\nA4 shouUnit 门基数实证(tb93 约束+行形·psql 只读)")
cons = psql1("SELECT string_agg(conname||':'||pg_get_constraintdef(oid),' | ') "
             "FROM pg_constraint WHERE conrelid='tb93'::regclass AND contype IN ('p','u')")
tot, dist = psql1("SELECT count(*)||'/'||count(DISTINCT atb930) FROM tb93").split("/")
dup = psql1("SELECT count(*) FROM (SELECT atb930 FROM tb93 GROUP BY atb930 HAVING count(*)>1 LIMIT 5) t")
print(f"  tb93 唯一约束: {cons}")
print(f"  行形: 总行/去重 atb930 = {tot}/{dist}·多行单元数 = {dup}")
chk("A4 tb93 PK=atb930 单行门(门谓词恒单行=无序多行锁面证伪)", "PRIMARY KEY (atb930)" in cons and dup == "0")

# ---- A5 全仓 @Transactional 多表写链候选清点(申报面) ----
print("\nA5 全仓 @Transactional fun 多表写链候选(文件 span 行序近似·申报面)")
cand = []
for root, _, files in os.walk(SVC):
    for fn in files:
        if not fn.endswith(".kt"):
            continue
        p = os.path.join(root, fn)
        lines = open(p, encoding="utf-8").readlines()
        starts = [(i, m.group(1)) for i, l in enumerate(lines) if (m := re.match(r"    fun (\w+)\(", l))]
        for idx, (i, nm) in enumerate(starts):
            span = lines[i:(starts[idx + 1][0] if idx + 1 < len(starts) else len(lines))]
            # 注解在 fun 行前 1-3 行(KDoc 之后), 回看窗口取注解行
            head = "".join(lines[max(0, i - 3):i])
            if "@Transactional" not in head:
                continue
            tables = set()
            for l in span:
                if (m := RE_INS.search(l)):
                    tables.add(m.group(1) or m.group(2))
                if (m := RE_UPD.search(l)):
                    tables.add(m.group(1).lower())
                if (m := RE_DEL.search(l)):
                    tables.add(m.group(1).lower())
            if len(tables) >= 2:
                cand.append((p.replace(SVC + "/", ""), nm, len(tables), ",".join(sorted(tables))))
cand.sort()
print(f"  候选 = {len(cand)} 个 fun(直接写面≥2 表·锁注解四标位四处已含)")
for rel, nm, n, ts in cand:
    print(f"  {rel}:{nm} ({n}表) {ts}")

print(f"\n══ CC5-LOCKORDER: {'PASS' if not FAILS else 'FAIL=' + str(FAILS)}·普查申报件零实施 ══")
sys.exit(1 if FAILS else 0)
