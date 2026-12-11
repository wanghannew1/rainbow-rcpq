# -*- coding: utf-8 -*-
"""单367 CC-1 终版裁定(declare-only 零改动): 全仓写路径事务边界机械判定.
  判据(Spring 代理语义)=每条写路径自入口(handle/端点)向下的调用树中存在至少一个
  @Transactional 边界即收口(REQUIRED 传播·边界内全内联有事务); 一个边界都没有=真缺口.
  入口域=①全仓 ProcHandler 实现类 handle ②WorkbenchController @PostMapping 端点.
  方法注解态=15 行窗容 KDoc 隔断(BbfCalc 课); 委托链追=方法名全仓唯一性假定+同类优先,
  多命中如实列报人工裁. 落 work/ddcp367/367_cc1_verdict.log
"""
import re, pathlib, collections

SRV = pathlib.Path("rcpq-service/src/main/kotlin/com/jlrc/rcpq/service")
WEB = pathlib.Path("rcpq-web/src/main/kotlin/com/jlrc/rcpq/web")
ALL = [p for d in (SRV, WEB) for p in sorted(d.rglob("*.kt"))]
WRITE_RE = re.compile(r'jdbc\.(update|batchUpdate)|em\.(persist|merge|remove)|\.insertRow\(|\.updateRow\(')
PROC_RE = re.compile(r'@Component\s*\nclass (\w+)\(([^)]*)\)\s*:\s*ProcHandler\s*\{')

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

# 全仓方法索引: name -> [(file, cls, st, en, has_tx, writes)]
METHODS = collections.defaultdict(list)
for f in ALL:
    lines = read(f).splitlines()
    cls_at = {}
    for i, ln in enumerate(lines):
        cm = re.match(r'^\s{0,4}(?:@\w+(?:\([^)]*\))?\s+)*(?:class|internal class) (\w+)', ln)
        if cm: cls_at[i] = cm.group(1)
    for nm, st, en in topfun_spans(lines):
        cls = "?"
        for ci, cn in sorted(cls_at.items()):
            if ci <= st: cls = cn
        ok = ann_up(lines, st)
        wr = [i+1 for i in range(st, en) if WRITE_RE.search(lines[i])]
        METHODS[nm].append((str(f), cls, st, en, ok, wr))

def resolve(name, prefer_file=None, prefer_cls=None):
    lst = METHODS.get(name, [])
    if not lst: return []
    if prefer_file:
        pf = [t for t in lst if pathlib.Path(t[0]).name == prefer_file]
        if pf: return pf
    if prefer_cls:
        pc = [t for t in lst if t[1] == prefer_cls]
        if pc: return pc
    return lst

def chain_has_tx(name, seen, depth=0, prefer_file=None):
    """委托链上是否存在事务边界(含自身); 返回 (found, path 描述)"""
    if depth > 6: return (None, f"...{name}(深度截断)")
    hits = resolve(name, prefer_file=prefer_file)
    if not hits: return (None, f"{name}(零解析)")
    out = []
    found_any = None
    for f, cls, st, en, ok, wr in hits:
        tag = f"{pathlib.Path(f).name}:{st+1} {cls}.{name} tx={'Y' if ok else 'N'} 写点={len(wr)}"
        out.append(tag)
        if ok:
            found_any = True
            continue
        # 体内外调(无点=同文件, 有点=跨文件)
        lines = read(f).splitlines()[st:en]
        body = "\n".join(lines)
        callees = set(re.findall(r'(?<![.\w])(\w+)\(', body)) | set(re.findall(r'\.(\w+)\(', body))
        callees -= {name, "if", "for", "while", "when", "return", "try", "catch", "run", "let", "also", "apply", "map", "forEach", "first", "firstOrNull", "singleOrNull", "toBigDecimal", "toBigDecimalOrNull", "toLong", "toLongOrNull", "toString", "toInt", "toIntOrNull", "isBlank", "isNotEmpty", "isNullOrBlank", "trim", "contains", "startsWith", "endsWith", "replace", "split", "substring", "take", "takeIf", "requireNotNull", "checkNotNull", "getValue", "getOrDefault"}
        for c in sorted(callees):
            sub, sp = chain_has_tx(c, seen | {name}, depth+1, prefer_file=pathlib.Path(f).name)
            out.append("  " * (depth+1) + f"-> {sp}")
            if sub is True: found_any = True
    if found_any is True: return (True, "\n".join(out))
    return (found_any, "\n".join(out))

print("== CC-1 终版裁定: 写路径事务边界(declare-only) ==")
gap_rows, cov_rows = [], []

# ① ProcHandler 入口
for f in sorted(SRV.rglob("*.kt")):
    txt = read(f); lines = txt.splitlines()
    for m in PROC_RE.finditer(txt):
        cls, args = m.group(1), m.group(2)
        st0 = txt[:m.start()].count("\n")
        seg_lines = lines[st0:]
        try:
            hend = next(i for i in range(len(seg_lines)) if re.match(r'^\}', "\n".join([seg_lines[i]]))) if False else None
        except Exception: pass
        # class 块=从 class 行到下一顶层 class/@Component(跳过本类行·v2 勘正: 原 st0+1 起扫把自身行当边界=块截 1 行零输出)
        cend = len(seg_lines)
        for i in range(st0+2, len(lines)):
            if re.match(r'^(?:@Component|@[\w]+|class |internal class )', lines[i]) and i > st0+1:
                cend = i - st0; break
        # handle 位置
        for i in range(cend):
            if re.match(r'\s*override fun handle', seg_lines[i]):
                ok = ann_up(seg_lines, i)
                pn = re.search(r'procName\(\)\s*=\s*"([^"]+)"', "\n".join(seg_lines[:i+20]))
                pname = pn.group(1) if pn else "?"
                hend2 = next((j for j in range(i+1, cend) if TOPFUN.match(seg_lines[j])), cend)
                body = "\n".join(seg_lines[i:hend2])
                dpath = f"{f.name} {cls} [{pname}]"
                if ok:
                    cov_rows.append((dpath, "handle 自带边界"))
                    break
                direct = bool(re.search(WRITE_RE, body))
                # 委托目标: = x.yyy(params) / val r = s.yyy( 形
                calls = set(re.findall(r'(?<![.\w])(\w+)\(', body)) | set(re.findall(r'\.(\w+)\(', body))
                calls -= {"handle", "if", "return", "mapOf", "requireNotNull", "toString", "toLong", "toLongOrNull", "toInt", "toIntOrNull", "toBigDecimal", "run", "let"}
                found = True if direct else None
                trace = [f"{dpath} handle 直写={direct} 委托={sorted(calls)}"]
                for c in sorted(calls):
                    sub, sp = chain_has_tx(c, set(), 0, prefer_file=f.name)
                    trace.append("  " + sp.replace("\n", "\n  "))
                    if sub is True: found = True
                if found is True and not direct:
                    cov_rows.append((dpath, "通道边界(见 trace)"))
                elif direct:
                    gap_rows.append((dpath, "handle 直写零边界", "\n".join(trace)))
                else:
                    gap_rows.append((dpath, "全链零边界", "\n".join(trace)))
                break

# ② WorkbenchController 端点
wb = read(WEB / "WorkbenchController.kt"); wl = wb.splitlines()
for i, ln in enumerate(wl):
    pm = re.match(r'\s*@PostMapping\("?([^")]*)"?', ln)
    if not pm: continue
    fst = next((j for j in range(i, min(i+8, len(wl))) if re.match(r'\s*(?:override\s+)?fun (\w+)', wl[j])), None)
    if fst is None: continue
    nm = TOPFUN.match(wl[fst]).group(1)
    hend = next((j for j in range(fst+1, len(wl)) if TOPFUN.match(wl[j])), len(wl))
    body = "\n".join(wl[fst:hend])
    ok = ann_up(wl, fst)
    dpath = f"WorkbenchController POST {pm.group(1)} {nm}"
    if ok:
        cov_rows.append((dpath, "端点自带边界")); continue
    direct = bool(re.search(WRITE_RE, body))
    calls = set(re.findall(r'(?<![.\w])(\w+)\(', body)) | set(re.findall(r'\.(\w+)\(', body))
    calls -= {"if", "return", "mapOf", "toString", "run", "let", "requireNotNull"}
    found = True if direct else None
    trace = [f"{dpath} 直写={direct} 委托={sorted(calls)}"]
    for c in sorted(calls):
        sub, sp = chain_has_tx(c, set(), 0)
        trace.append("  " + sp.replace("\n", "\n  "))
        if sub is True: found = True
    if found is True and not direct:
        cov_rows.append((dpath, "通道边界(见 trace)"))
    elif direct:
        gap_rows.append((dpath, "端点直写零边界", "\n".join(trace)))
    else:
        gap_rows.append((dpath, "全链零边界", "\n".join(trace)))

print(f"\n[COVERED] {len(cov_rows)}")
for d, w in cov_rows: print(f"  ✓ {d} — {w}")
print(f"\n[GAP=真缺口候选] {len(gap_rows)}")
for d, w, t in gap_rows:
    print(f"  ★ {d} — {w}")
    print(t)
print("\n== 终版裁定完(收口清单=GAP 行·逐条附证据链)")
