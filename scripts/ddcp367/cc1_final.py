# -*- coding: utf-8 -*-
"""单367 CC-1 四阶终判(declare-only 零改动): 顶层 fun 归并+调用链 BFS 到入口.
  三阶课: ①局部 fun(缩进>4)系外层方法体内定义·其写点与事务态归属外层顶层 fun
  (TdcbpCases has/dec·TdInsuranceStaffCases dispatch 误报族) ②GAP 需 BFS 到入口
  终判(中间层 NO-TX 但入口有 tx=运行态已收口).
  入口形态=ProcHandler.handle / WorkbenchController @PostMapping / 无调用方顶层 fun.
  终判: 入口全部带 tx → COVERED(通道覆盖)·任一入口无 tx → GAP(收口对象·列链).
  落 work/ddcp367/367_cc1_final.log
"""
import re, pathlib, collections

SRV = pathlib.Path("rcpq-service/src/main/kotlin/com/jlrc/rcpq/service")
WEB = pathlib.Path("rcpq-web/src/main/kotlin/com/jlrc/rcpq/web")
ALL = [p for d in (SRV, WEB) for p in sorted(d.rglob("*.kt"))]
WRITE_RE = re.compile(r'jdbc\.(update|batchUpdate)|em\.(persist|merge|remove)')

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

TOPFUN = re.compile(r'^    (?:override\s+)?(?:suspend\s+)?(?:private\s+|internal\s+|protected\s+)?fun (\w+)')

def topfun_spans(lines):
    ms = [(TOPFUN.match(ln).group(1), i) for i, ln in enumerate(lines) if TOPFUN.match(ln)]
    return [(nm, st, (ms[k+1][1] if k+1 < len(ms) else len(lines))) for k, (nm, st) in enumerate(ms)]

FUNS = []  # (file, cls, name, st, en, has_tx, writes)
for f in ALL:
    lines = read(f).splitlines()
    spans = topfun_spans(lines)
    cur_cls = "?"
    for i, ln in enumerate(lines):
        cm = re.match(r'^(?:@\w+(?:\([^)]*\))?\s*\n)*class (\w+)', ln) or re.match(r'^class (\w+)', ln)
    # 类归属: 顶层 class 声明行
    cls_at = {}
    for i, ln in enumerate(lines):
        cm = re.match(r'^\s{0,4}(?:@\w+(?:\([^)]*\))?\s+)class (\w+)', ln)
        if cm: cls_at[i] = cm.group(1)
    for nm, st, en in spans:
        cls = "?"
        for ci, cn in sorted(cls_at.items()):
            if ci <= st: cls = cn
        ok = ann_up(lines, st)
        wr = [i+1 for i in range(st, en) if WRITE_RE.search(lines[i])]
        FUNS.append((str(f), cls, nm, st, en, ok, wr))

BY_KEY = collections.defaultdict(list)
for t in FUNS: BY_KEY[(pathlib.Path(t[0]).name, t[2])].append(t)

# 调用图: caller key -> set(callee key)
CALLERS = collections.defaultdict(set)  # callee -> callers
for f, cls, nm, st, en, ok, wr in FUNS:
    lines = read(f).splitlines()[st:en]
    body = "\n".join(lines)
    for m in re.finditer(r'\.(\w+)\(', body):
        callee = m.group(1)
        for cf, ccls, cn, *_ in FUNS:
            if pathlib.Path(cf).name == pathlib.Path(f).name and cn == nm: continue
            if cn == callee:
                CALLERS[(pathlib.Path(cf).name, cn)].add((pathlib.Path(f).name, nm, ok, st+1))
    for m in re.finditer(r'(?<![.\w])' + r'(\w+)\(', body):
        callee = m.group(1)
        for cf, ccls, cn, *_ in FUNS:
            if cf == f and cn == nm: continue
            if cn == callee:
                CALLERS[(pathlib.Path(cf).name, cn)].add((pathlib.Path(f).name, nm, ok, st+1))

IS_ENTRY = {}
for f, cls, nm, st, en, ok, wr in FUNS:
    if nm == "handle" or cls.endswith("Procs") or cls.endswith("Proc"):
        lines = read(f).splitlines()
        seg = "\n".join(lines[max(0, st-6):st])
        IS_ENTRY[(pathlib.Path(f).name, nm)] = True  # handle=入口
# PostMapping 端点
wbfile = next(str(f) for f in ALL if f.name == "WorkbenchController.kt")
wbtxt = read(wbfile)
for m in re.finditer(r'@PostMapping\([^)]*\)\s*\n\s*(?:@\w+[^)]*\)\s*\n\s*)*fun (\w+)', wbtxt):
    IS_ENTRY[("WorkbenchController.kt", m.group(1))] = True

def entry_chain(key, seen=None):
    """BFS 上溯: 返回 (入口 key 列表·循环保护)"""
    if seen is None: seen = set()
    if key in seen: return []
    seen.add(key)
    ups = CALLERS.get(key, set())
    if not ups or IS_ENTRY.get(key):
        return [key] if not ups else [key] + [c for u in ups for c in []]
    out = []
    for (cf, cn, ok, cl) in ups:
        out += entry_chain((cf, cn), seen)
    return out

print("== CC-1 四阶终判(顶层 fun 归并+入口 BFS·declare-only) ==")
# 候选=refine2 B2 的 52★+17○ 方法名(按文件名匹配顶层 fun 重算)
ref2 = pathlib.Path("work/ddcp367/367_cc1_refine2.log").read_text(encoding="utf-8")
cands = []
for m in re.finditer(r'[★○] (\S+\.kt):(\d+) fun (\w+)\(\)', ref2):
    fn, ln, nm = m.group(1), int(m.group(2)), m.group(3)
    for t in FUNS:
        if pathlib.Path(t[0]).name == fn and t[2] == nm:
            cands.append(t); break
print(f"候选归并顶层 fun: {len(cands)}")

gap, cov = [], []
seen_t = set()
cands_d = []
for t in cands:
    k = (t[0], t[2], t[3])
    if k in seen_t: continue
    seen_t.add(k); cands_d.append(t)
for t in sorted(cands_d, key=lambda x: (x[0], x[3])):
    f, cls, nm, st, en, ok, wr = t
    key = (pathlib.Path(f).name, nm)
    chains = entry_chain(key)
    entries = []
    seen_keys = set()
    # 收集全入口: 对每个上游调用方也求入口
    def all_entries(k, acc, seen):
        if k in seen: return
        seen.add(k)
        ups = CALLERS.get(k, set())
        if not ups:
            acc.append(k); return
        for (cf, cn, okk, cl) in ups:
            if IS_ENTRY.get((cf, cn)) or cn == "handle":
                acc.append((cf, cn, okk))
            else:
                all_entries((cf, cn), acc, seen)
    acc = []
    if IS_ENTRY.get(key) or nm == "handle":
        acc.append((key[0], key[1], ok))
    all_entries(key, acc, set())
    no_tx = [e for e in set(acc) if len(e) == 3 and not e[2]]
    (gap if no_tx else cov).append((t, sorted(set(acc)), no_tx))

print(f"\n[终判 GAP=存在无事务入口链] {len(gap)}")
for t, acc, no_tx in gap:
    f, cls, nm, st, en, ok, wr = t
    print(f"  ★ {pathlib.Path(f).name}:{st+1} {cls}.{nm}() 写点={len(wr)}")
    for e in no_tx:
        print(f"      入口 {e[0]}:{e[1]} NO-TX⚠")
print(f"\n[终判 COVERED=入口链全带事务] {len(cov)}")
for t, acc, no_tx in cov:
    f, cls, nm, st, en, ok, wr = t
    print(f"  ○ {pathlib.Path(f).name}:{st+1} {cls}.{nm}() 写点={len(wr)} 入口={','.join(e[1] for e in acc[:4])}")
print("\n== 四阶终判完")
