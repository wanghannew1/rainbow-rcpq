# -*- coding: utf-8 -*-
"""单367 CC-1 三阶甄别: 调用链通道判定(declare-only 零改动).
  BbfCalc 课: @Transactional 挂 fun bf(表达式体委托 bfInternal)——bfInternal 静态无注解
  但经 bf 代理通道运行时有事务. 故 B2 的 52 个「无事务写点>=2」方法判收口与否,
  判据=其调用入口链是否全带事务:
    - 全部调用方(handle/端点/上层方法)有 tx → 通道覆盖(运行态已收口)
    - 存在无 tx 调用方 → 真缺口(收口对象)
  方法=全仓建 (file,fun,start,end,has_tx) 索引, 对每候选方法 grep `\.<name>(` 调用点,
  定位调用点所在外层 fun 及其注解态, 递归一层到入口(handle/端点/已知入口).
  落 work/ddcp367/367_cc1_callchain.log
"""
import re, pathlib, collections

SRV = pathlib.Path("rcpq-service/src/main/kotlin/com/jlrc/rcpq/service")
WEB = pathlib.Path("rcpq-web/src/main/kotlin/com/jlrc/rcpq/web")
ALL = [p for d in (SRV, WEB) for p in sorted(d.rglob("*.kt"))]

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

def fun_spans(lines):
    ms = [(re.match(r'\s*(?:override\s+)?(?:suspend\s+)?fun (\w+)', ln).group(1), i)
          for i, ln in enumerate(lines)
          if re.match(r'\s*(?:override\s+)?(?:suspend\s+)?fun (\w+)', ln)]
    return [(nm, st, (ms[k+1][1] if k+1 < len(ms) else len(lines))) for k, (nm, st) in enumerate(ms)]

# ---- 全仓 fun 索引 ----
FUNS = []  # (file, name, st, en, has_tx)
for f in ALL:
    lines = read(f).splitlines()
    for nm, st, en in fun_spans(lines):
        FUNS.append((str(f), nm, st, en, ann_up(lines, st)))

# 候选集=refine2 的 B2 输出(写点>=2 ★ 与 写点=1 ○ 全列)
import subprocess
ref2 = pathlib.Path("work/ddcp367/367_cc1_refine2.log").read_text(encoding="utf-8")
cand = collections.OrderedDict()  # (file, name) -> writes
for m in re.finditer(r'[★○] (\S+\.kt):(\d+) fun (\w+)\(\)', ref2):
    fn, ln, nm = m.group(1), int(m.group(2)), m.group(3)
    for f, n, st, en, _ in FUNS:
        if f.endswith(fn) and n == nm and st+1 == ln:
            cand[(fn, nm, ln)] = None
            break

print("== CC-1 三阶甄别: 调用链通道判定(367 declare-only) ==")
print(f"候选(来自 refine2 B2 全列): {len(cand)} 方法")

results = collections.defaultdict(list)
for (fn, nm, ln) in cand:
    # 调用点: 全仓 `.nm(` 形(排除定义文件自身该行)
    callers = []
    pat = re.compile(r'\.' + nm + r'\(')
    for f, n, st, en, ok in FUNS:
        if f.endswith(fn) and n == nm: continue
        txt = "\n".join(read(f).splitlines()[st:en])
        if pat.search(txt):
            callers.append((pathlib.Path(f).name, n, st+1, ok))
    # 同类内 this 调用(nm( 无点前缀)所在 fun
    deffile = next(((f, n, st, en, ok) for f, n, st, en, ok in FUNS if f.endswith(fn) and n == nm), None)
    if deffile:
        df, dn, dst, den, dok = deffile
        lines = read(df).splitlines()
        pat2 = re.compile(r'(?<![.\w])' + nm + r'\(')
        for f2, n2, st2, en2, ok2 in FUNS:
            if f2 != df or n2 == dn: continue
            txt = "\n".join(lines[st2:en2])
            if pat2.search(txt):
                callers.append((pathlib.Path(f2).name, n2, st2+1, ok2))
    if not callers:
        results["NO-CALLER"].append((fn, nm, ln))
    else:
        ntx = [c for c in callers if not c[3]]
        tag = "COVERED" if not ntx else "GAP"
        results[tag].append((fn, nm, ln, callers))

for tag in ("GAP", "COVERED", "NO-CALLER"):
    lst = results[tag]
    print(f"\n[{tag}] {len(lst)}")
    for item in lst:
        if tag == "NO-CALLER":
            print(f"  {item[0]}:{item[2]} fun {item[1]} — 全仓零外部调用点")
        else:
            print(f"  {item[0]}:{item[2]} fun {item[1]}")
            for cf, cn, cl, ok in item[3]:
                print(f"      <- {cf}:{cl} fun {cn} {'tx✓' if ok else 'NO-TX⚠'}")

print("\n== 三阶甄别完(调用链判据·BbfCalc bf/bfInternal 先例=表达式体委托通道)")
