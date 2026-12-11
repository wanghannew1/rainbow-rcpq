# -*- coding: utf-8 -*-
"""单367 CC-1 二阶甄别 v2(declare-only 零改动):
  修正 v1 两取材缺陷——
  ①注解回溯隔断课(BbfCalc bfInternal :120 @Transactional→:121-122 KDoc→:123 fun·v1 回溯遇注释即停=误报无注解)
    →v2 注解窗=向上扫 15 行, 跳过注释/KDoc/空行, 命中 @Transactional 即有事务;
  ②方法边界课(v1 200 行窗跨方法)→v2 按 fun 起止行截断(下一 fun 匹配行即边界)。
  输出=A 段复核(118 覆盖抽验)/B 段精化(真无事务多语句写方法·写点>=2 编排入口)/C 段精化(端点→委托链事务判定)。
  落 work/ddcp367/367_cc1_refine2.log
"""
import re, pathlib

SRV = pathlib.Path("rcpq-service/src/main/kotlin/com/jlrc/rcpq/service")
WB = pathlib.Path("rcpq-web/src/main/kotlin/com/jlrc/rcpq/web")

def read(p): return pathlib.Path(p).read_text(encoding="utf-8")

ANN_RE = re.compile(r'@(Transactional|Transactional\([^)]*\))\s*$')

def ann_up(lines, fi0):
    """fun 声明行 fi0(0-based) 上方窗 15 行内找 @Transactional, 容忍注释/KDoc/空行隔断"""
    j = fi0 - 1
    depth = 0  # KDoc 深度
    for _ in range(15):
        if j < 0: break
        s = lines[j].strip()
        if not s or s.startswith("*") or s.startswith("/*") or s.startswith("//"):
            j -= 1; continue
        if ANN_RE.search(s) or s.startswith("@Transactional"):
            return True, s
        if s.startswith("@"):  # 其它注解继续向上
            j -= 1; continue
        break
    return False, ""

def fun_spans(lines):
    """全文件 fun 起止: [(name, start0, end0_exclusive)] end=下一顶层 fun/类界定前"""
    spans = []
    for i, ln in enumerate(lines):
        fm = re.match(r'\s*(?:override\s+)?(?:suspend\s+)?fun (\w+)', ln)
        if fm: spans.append((fm.group(1), i))
    out = []
    for k, (nm, st) in enumerate(spans):
        en = spans[k+1][1] if k+1 < len(spans) else len(lines)
        out.append((nm, st, en))
    return out

WRITE_RE = re.compile(r'jdbc\.(update|batchUpdate)|em\.(persist|merge|remove)')  # v2.1 勘正: queryForList/queryForObject 系读语句非写点(第一版误含→toNum/dec/has 族纯函数误报)

print("== CC-1 二阶甄别 v2(367 批·declare-only) ==")

# ---------- B 段精化: 全 service 层 fun·写点与真实注解态 ----------
print("\n[B2] service 层方法级精化(写点>=1 全列·注解=15 行窗容注释隔断)")
no_tx_multi, no_tx_single, has_tx = [], [], 0
for f in sorted(SRV.rglob("*.kt")):
    lines = read(f).splitlines()
    for nm, st, en in fun_spans(lines):
        body = "\n".join(lines[st:en])
        writes = [st+1+k for k, ln in enumerate(lines[st:en]) if WRITE_RE.search(ln)]
        if not writes: continue
        ok, _ = ann_up(lines, st)
        if ok:
            has_tx += 1
            continue
        rec = (f.name, st+1, nm, len(writes))
        (no_tx_multi if len(writes) >= 2 else no_tx_single).append(rec)
print(f"  写方法(含写点>=1)总数: {has_tx + len(no_tx_multi) + len(no_tx_single)}")
print(f"  有 @Transactional(窗15容注释隔断): {has_tx}")
print(f"  无事务·写点>=2(编排入口候选·收口对象域): {len(no_tx_multi)}")
for fn, ln, nm, w in sorted(no_tx_multi, key=lambda x: (-x[3], x[0])):
    print(f"    ★ {fn}:{ln} fun {nm}() 写点={w}")
print(f"  无事务·写点=1(单语句天然原子·非收口对象·如实列报): {len(no_tx_single)}")
for fn, ln, nm, w in sorted(no_tx_single):
    print(f"    ○ {fn}:{ln} fun {nm}()")

# ---------- C 段精化: WorkbenchController 端点→委托方法事务判定 ----------
print("\n[C2] /wb 端点委托链事务判定(端点体调用 Cases 方法→其注解)")
wb = read(WB / "WorkbenchController.kt")
wlines = wb.splitlines()
wspans = fun_spans(wlines)
# 全 service 层 fun 注解索引: (file, name) -> has_tx
svc_idx = {}
for f in sorted(SRV.rglob("*.kt")):
    lines = read(f).splitlines()
    for nm, st, en in fun_spans(lines):
        ok, _ = ann_up(lines, st)
        svc_idx.setdefault(nm, []).append((f.name, st+1, ok))
for nm, st, en in wspans:
    pm = None
    for k in range(max(0, st-6), st):
        m2 = re.match(r'\s*@PostMapping\("?([^")]*)"?', wlines[k])
        if m2: pm = m2.group(1)
    if pm is None: continue
    body = "\n".join(wlines[st:en])
    calls = set(re.findall(r'(\w+)\.\w+\(|(\w+)\(', body))
    callee_names = set()
    for m3 in re.finditer(r'\b(\w+)\.(?:\w+)\(', body):
        pass
    # 直接: 端点体内出现的 service 调用名(Cases bean 字段.方法)
    cand = set(re.findall(r'\b(\w{4,})\(', body)) - {"fun"}
    verdicts = []
    is_write = bool(re.search(WRITE_RE, body)) or any(svc_idx.get(n) and any(not ok for _, _, ok in svc_idx[n]) for n in cand)
    for n in sorted(cand):
        if n in svc_idx:
            for fn, ln, ok in svc_idx[n]:
                verdicts.append(f"{n}({fn}:{ln},{'tx' if ok else 'NO-TX'})")
    wflag = "WRITE" if re.search(WRITE_RE, body) else "read/delegate"
    print(f"  POST /{pm} fun {nm} :{st+1} [{wflag}] 委托: {'; '.join(sorted(set(verdicts))) or '(controller 内联/其余)'}")

print("\n== v2 精化完(declare-only·零改动)")
