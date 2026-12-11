# -*- coding: utf-8 -*-
"""单367 CC-1 终版裁定 v6(declare-only 零改动): 写点方法全集上溯入口.
  正确语义=写语句执行时刻必须在事务内 → 从「含写点的顶层 fun」全集出发上溯调用链:
    自身有 @Transactional → COVERED(自身边界)
    否则 BFS 调用方到入口(handle/@PostMapping/零调用方):
      入口全带 tx → COVERED(通道覆盖); 任一入口无 tx → GAP(真缺口·列链)
  v5 verdict 课: 从入口向下找「任意 tx」系存在性判定非覆盖性(旁支 tx 假阳)——废弃;
  顶层 fun 两形态=4 缩进类成员+0 缩进文件顶层函数(qrCall/wsbCall 形).
  同名歧义(salaryCompute 双定义课)如实列报标注人工裁. 落 work/ddcp367/367_cc1_verdict2.log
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
print(f"== CC-1 v6 终版裁定(declare-only) ==")
print(f"全仓顶层 fun: {len(FUNS)}·含写点候选: {len(CANDS)}·其中自带 tx: {sum(1 for t in CANDS if t[5])}")  # v6.1 勘正: t[4]系en·ok=t[5]

# 调用图
CALLERS = collections.defaultdict(set)
for f, cls, nm, st, en, ok, wr in FUNS:
    body = "\n".join(read(f).splitlines()[st:en])
    cross = set(re.findall(r'\.(\w+)\(', body))
    same = set(re.findall(r'(?<![.\w])(\w+)\(', body)) - cross
    for callee in cross | same:
        for cf, ccls, cn, cst, cen, cok, cwr in FUNS:
            if cf == f and cn == nm: continue
            if cn != callee: continue
            if callee in cross and pathlib.Path(cf).name == pathlib.Path(f).name and cf != f:
                pass
            CALLERS[(pathlib.Path(cf).name, cn)].add((pathlib.Path(f).name, nm, ok, st+1))

IS_ENTRY = {}
for f, cls, nm, st, en, ok, wr in FUNS:
    if nm == "handle":
        IS_ENTRY[(pathlib.Path(f).name, nm, st)] = True
wbfile = next(str(f) for f in ALL if f.name == "WorkbenchController.kt")
wbtxt = read(wbfile)
for m in re.finditer(r'@PostMapping\([^)]*\)\s*\n(?:\s*@\w+(?:\([^)]*\))?\s*\n)*\s*fun (\w+)', wbtxt):
    IS_ENTRY[("WorkbenchController.kt", m.group(1), -1)] = True

_MEMO = {}
def safe_check(k, seen):
    """零 tx 祖先闭包触达判定(v7): 写方法 W 无边界当且仅当其无 tx 祖先闭包触达零 tx 入口.
      v7.1: 记忆化(v7 裸递归指数爆炸 120s 超时课)·环视作 SAFE 剪枝."""
    if k in _MEMO: return _MEMO[k]
    _MEMO[k] = (True, [])  # 环路预置(回环再入视为 SAFE 剪枝·v7.2)
    matches = [t for t in FUNS if pathlib.Path(t[0]).name == k[0] and t[2] == k[1]]
    if any(t[5] for t in matches):
        _MEMO[k] = (True, []); return _MEMO[k]
    ups = CALLERS.get(k, set())
    if not ups:
        _MEMO[k] = (False, [(k[0], k[1])]); return _MEMO[k]
    entries, trace = [], []
    safe_all = True
    for (cf, cn, ok, cl) in sorted(ups):
        if (cf, cn) in seen or (cf, cn) == k: continue
        if ok:
            trace.append(f"  边界 {cn}@{cf}:{cl}"); continue
        sub_safe, ent = safe_check((cf, cn), seen | {(cf, cn)})
        entries += ent
        safe_all = safe_all and sub_safe
    _MEMO[k] = (safe_all, entries)  # v7.2 防 OOM: trace 不入 memo
    return _MEMO[k]

gap, cov_self, cov_path, amb = [], [], [], []
for t in sorted(CANDS, key=lambda x: (x[0], x[3])):
    f, cls, nm, st, en, ok, wr = t
    key = (pathlib.Path(f).name, nm)
    ndef = sum(1 for u in FUNS if u[2] == nm)
    if ok:
        cov_self.append(t); continue
    safe, ent = safe_check(key, set())  # v7.2: 2 元(防 OOM trace 剔除)
    rec = (t, ent, ent)
    if safe:
        cov_path.append(rec)
    elif ndef > 1:
        amb.append(rec)
    else:
        gap.append(rec)

print(f"\n[COVERED 自身边界] {len(cov_self)}")
print(f"[COVERED 通道覆盖] {len(cov_path)}")
for t, acc, _ in cov_path:
    print(f"  ✓ {pathlib.Path(t[0]).name}:{t[3]+1} {t[1]}.{t[2]} 写点={len(t[6])} ← 入口 {','.join(e[1]+'@'+e[0].replace('.kt','') for e in acc[:3])}")
print(f"\n[GAP 真缺口候选·零tx祖先闭包触达零tx入口] {len(gap)}")
for t, ent, trace in gap:
    print(f"  ★ {pathlib.Path(t[0]).name}:{t[3]+1} {t[1]}.{t[2]} 写点={len(t[6])}")
    for e in ent[:6]:
        print(f"      零边界入口 {e[1]}@{e[0]}")
print(f"\n[AMBIGUOUS 同名歧义·人工裁] {len(amb)}")
for t, ent, trace in amb:
    print(f"  ? {pathlib.Path(t[0]).name}:{t[3]+1} {t[1]}.{t[2]} 写点={len(t[6])} 定义{sum(1 for u in FUNS if u[2]==t[2])}处 零边界入口={[(e[1],e[0]) for e in ent[:4]]}")
print("\n== v6 终版裁定完")
