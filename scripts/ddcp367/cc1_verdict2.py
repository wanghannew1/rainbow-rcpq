# -*- coding: utf-8 -*-
"""单367 CC-1 终版裁定 v8(declare-only 零改动): 写点方法全集上溯入口.
  正确语义=写语句执行时刻必须在事务内 → 从「含写点的顶层 fun」全集出发上溯调用链:
    自身有 @Transactional → COVERED(自身边界)
    否则 BFS 调用方到入口(handle/@PostMapping/零调用方):
      入口全带 tx → COVERED(通道覆盖); 任一入口无 tx → GAP(真缺口·列链)
  v5 verdict 课: 从入口向下找「任意 tx」系存在性判定非覆盖性(旁支 tx 假阳)——废弃;
  顶层 fun 两形态=4 缩进类成员+0 缩进文件顶层函数(qrCall/wsbCall 形).
  同名歧义(salaryCompute 双定义课)如实列报标注人工裁.
  ── v8 根治(2026-12-11·b案·指导方对话件): 三次 OOM 定谳=safe_check _MEMO 把 entries 调用链
  列表一并缓存(:103)+entries+=ent 无去重拼接(:101)→稠密名匹配图(1476 fun/854 名/218×handle·
  procName hub)指数累积(裸跑 RSS 13.6-14.3GB 三杀·护栏实测 ulimit2GB/6.5s MemoryError@:101·
  peak RSS 1782128KB·work/ddcp367/367_cc1_verdict2_guarded.log)。根治=按 v6 原义把 GAP 落为
  「零tx入口反向可达性」: GAP(E)=非tx且零调用方(入口); GAP(W)=∨(非tx调用方 c·GAP(c))——
  单调存在性判定 ⇔ 多源 BFS(CALLEES 方向传播·tx 吸收不传播·环自然安全): 零递归/零拼接/
  零 memo, 内存=集合+parent 指针 O(V+E)。显示面变化如实申报: GAP/AMBIG 每项列一条 PAR
  指针证人链(链尾=零tx入口)替代 v7.2 之「全量入口清单 top6」; COVERED 通道覆盖面不再逐条
  列入口(每项注记全上溯链遇 tx 边界)。CALLERS 建图加 NAME_IX 索引(输出同形·消 O(N²) 全表
  扫描)。IS_ENTRY 表(handle/@PostMapping)自 v7.2 起即死代码未被 safe_check 消费——v8 保留
  构建且同样不消费(口径不变), 「入口定义是否应并入 IS_ENTRY」候指导方裁(影响 GAP 计数)。
  运行形(护栏恒行): ulimit -v 2000000; timeout 500 /usr/bin/time -v python3 -u -I 本脚本 \
    2>&1 | tee work/ddcp367/<批>_cc1_verdict2_v8_guarded.log
"""
import re, pathlib, collections

SRV = pathlib.Path("rcpq-service/src/main/kotlin/com/jlrc/rcpq/service")
WEB = pathlib.Path("rcpq-web/src/main/kotlin/com/jlrc/rcpq/web")
ALL = [p for d in (SRV, WEB) for p in sorted(d.rglob("*.kt"))]
WRITE_RE = re.compile(r'jdbc\.(update|batchUpdate)|em\.(persist|merge|remove)|\.insertRow\(|\.updateRow\(')
READSAFE = re.compile(r'jdbc\.query|jdbc\.queryFor|SELECT|select ')

def read(p): return pathlib.Path(p).read_text(encoding="utf-8")

def ann_up(lines, fi0):
    j = fi0 - 1
    for _ in range(15):
        if j < 0: break
        s = lines[j].strip()
        if not s or s.startswith("*") or s.startswith("/*") or s.startswith("//"):
            j -= 1; continue
        if s.startswith("@Transactional"): return True
        if s.startswith("@"): j -= 1; continue
        break
    return False

TOPFUN = re.compile(r'^(?:    (?:override\s+)?(?:suspend\s+)?(?:private\s+|internal\s+|protected\s+)?fun|fun) (\w+)')

def topfun_spans(lines):
    ms = [(TOPFUN.match(ln).group(1), i) for i, ln in enumerate(lines) if TOPFUN.match(ln)]
    return [(nm, st, (ms[k+1][1] if k+1 < len(ms) else len(lines))) for k, (nm, st) in enumerate(ms)]

FUNS = []
for f in ALL:
    lines = read(f).splitlines()
    cls_at = {}
    for i, ln in enumerate(lines):
        cm = re.match(r'^(?:@\w+(?:\([^)]*\))?\s+)*(?:class|internal class) (\w+)', ln)
        if cm: cls_at[i] = cm.group(1)
    for nm, st, en in topfun_spans(lines):
        cls = "(top)"
        for ci, cn in sorted(cls_at.items()):
            if ci <= st: cls = cn
        ok = ann_up(lines, st)
        wr = [i+1 for i in range(st, en) if WRITE_RE.search(lines[i])]
        FUNS.append((str(f), cls, nm, st, en, ok, wr))

# 写点方法候选
CANDS = [t for t in FUNS if t[6]]
print(f"== CC-1 v8 终版裁定(declare-only·b案迭代BFS) ==")
print(f"全仓顶层 fun: {len(FUNS)}·含写点候选: {len(CANDS)}·其中自带 tx: {sum(1 for t in CANDS if t[5])}")

# 调用图(v8: NAME_IX 索引消 O(N²) 全表扫描·输出与 v7.2 同形)
NAME_IX = collections.defaultdict(list)
for i, t in enumerate(FUNS):
    NAME_IX[t[2]].append(i)
CALLERS = collections.defaultdict(set)
for f, cls, nm, st, en, ok, wr in FUNS:
    body = "\n".join(read(f).splitlines()[st:en])
    cross = set(re.findall(r'\.(\w+)\(', body))
    same = set(re.findall(r'(?<![.\w])(\w+)\(', body)) - cross
    callers_file = pathlib.Path(f).name
    for callee in cross | same:
        for ci in NAME_IX.get(callee, ()):
            cf, ccls, cn, cst, cen, cok, cwr = FUNS[ci]
            if cf == f and cn == nm: continue
            CALLERS[(pathlib.Path(cf).name, cn)].add((callers_file, nm, ok, st+1))

IS_ENTRY = {}   # v7.2 起未被消费的死代码表——v8 保留构建同不消费(口径不变), 并入口候指导方裁
for f, cls, nm, st, en, ok, wr in FUNS:
    if nm == "handle":
        IS_ENTRY[(pathlib.Path(f).name, nm, st)] = True
wbfile = next(str(f) for f in ALL if f.name == "WorkbenchController.kt")
wbtxt = read(wbfile)
for m in re.finditer(r'@PostMapping\([^)]*\)\s*\n(?:\s*@\w+(?:\([^)]*\))?\s*\n)*\s*fun (\w+)', wbtxt):
    IS_ENTRY[("WorkbenchController.kt", m.group(1), -1)] = True

# ── v8 根治段(b案): GAP = 零tx入口反向可达性 ─────────────────────────────
# TX[k]=该 (file,name) 任一定义带 @Transactional → 整键为 tx 吸收点(v7.2 matches-any 语义同形)
TX = {}
for f, cls, nm, st, en, ok, wr in FUNS:
    k = (pathlib.Path(f).name, nm)
    TX[k] = TX.get(k, False) or ok
# CALLEES[c]=c 所调用(命中名匹配)的被叫键集 = CALLERS 转置
CALLEES = collections.defaultdict(set)
for w, cs in CALLERS.items():
    for c in cs:
        CALLEES[(c[0], c[1])].add(w)
# 基例: 非tx且零调用方 = 零tx入口(v7.2 `if not ups` 同口径); 传播: GAP 沿 调用方→被叫,
# tx 键吸收不传播; 环不触入口即不入 GAP(与 v6 原义「触达零tx入口」等价)
ENTS = [k for k in TX if not TX[k] and not CALLERS.get(k)]
GAP, PAR = set(), {}
dq = collections.deque()
for k in ENTS:
    GAP.add(k); dq.append(k)
while dq:
    c = dq.popleft()
    for w in CALLEES.get(c, ()):
        if w in GAP or TX.get(w, False): continue
        GAP.add(w); PAR[w] = c; dq.append(w)
print(f"零tx入口: {len(ENTS)}·GAP 反向可达闭包(含非候选中间层): {len(GAP)}")

NAME_CNT = collections.Counter(t[2] for t in FUNS)

def chain(k):
    """PAR 指针证人链: 写方法 → …逐级调用方… → 链尾=零tx入口. PAR 系 BFS 森林无环, guard 防御."""
    out, guard = [], set()
    while k in PAR and k not in guard:
        guard.add(k); out.append(k); k = PAR[k]
    out.append(k)
    return out

gap, cov_self, cov_path, amb = [], [], [], []
for t in sorted(CANDS, key=lambda x: (x[0], x[3])):
    f, cls, nm, st, en, ok, wr = t
    key = (pathlib.Path(f).name, nm)
    if ok:
        cov_self.append(t); continue
    if key not in GAP:
        cov_path.append((t, None)); continue
    rec = (t, key)
    (amb if NAME_CNT[nm] > 1 else gap).append(rec)

print(f"\n[COVERED 自身边界] {len(cov_self)}")
print(f"[COVERED 通道覆盖] {len(cov_path)}")
for t, _ in cov_path:
    print(f"  ✓ {pathlib.Path(t[0]).name}:{t[3]+1} {t[1]}.{t[2]} 写点={len(t[6])} 全上溯链遇tx边界(v8 不逐条列入口·v7.2 形制变更已申报)")
print(f"\n[GAP 真缺口候选·零tx祖先闭包触达零tx入口] {len(gap)}")
for t, key in gap:
    ch = chain(key)
    print(f"  ★ {pathlib.Path(t[0]).name}:{t[3]+1} {t[1]}.{t[2]} 写点={len(t[6])} 链深={len(ch)}")
    for cf, cn in ch:
        print(f"      ↑ {cn}@{cf}")
print(f"\n[AMBIGUOUS 同名歧义·人工裁] {len(amb)}")
for t, key in amb:
    ch = chain(key)
    print(f"  ? {pathlib.Path(t[0]).name}:{t[3]+1} {t[1]}.{t[2]} 写点={len(t[6])} 定义{NAME_CNT[t[2]]}处 链深={len(ch)} 链尾入口={ch[-1][1]}@{ch[-1][0]}")
print("\n== v8 终版裁定完(b案: GAP=∃零tx入口可达·与 v6 docstring 原义逐字等价·零递归零拼接)")
