# -*- coding: utf-8 -*-
"""单367 CC-1 二阶甄别: A 段 133 候选(handle 无注解)逐个追委托链——
  handle 体内调用的 case 方法若带 @Transactional=已覆盖(事务下放 Cases 层);
  无注解∧handle/被调方法体内有写语句=真缺口。
  另补 B 段(Cases 层无注解写方法·轻量)/C 段(WorkbenchController 写端点)。
  输出落 work/ddcp367/367_cc1_refine.log
"""
import re, pathlib

SRV = pathlib.Path("rcpq-service/src/main/kotlin/com/jlrc/rcpq/service")
WEB = pathlib.Path("rcpq-web/src/main/kotlin/com/jlrc/rcpq/web")
CACHE = {}
def read(p):
    if p not in CACHE:
        CACHE[p] = pathlib.Path(p).read_text(encoding="utf-8")
    return CACHE[p]

WRITE_PAT = re.compile(r'jdbc\.(update|batchUpdate)|em\.(persist|merge|remove)')

def method_has_tx(txt, fname):
    """在类文本中找 'fun fname(' 前的连续注解块是否含 @Transactional"""
    for m in re.finditer(r'((?:@[A-Za-z]+(?:\([^)]*\))?\s*\n)*)\s*(?:override\s+)?fun ' + re.escape(fname) + r'\b', txt):
        if "Transactional" in (m.group(1) or ""):
            return True
    return False

def method_writes(txt, fname):
    """fun fname 的方法体(到下一个 fun 或类尾)内写语句计数(粗窗 120 行)"""
    m = re.search(r'(?:override\s+)?fun ' + re.escape(fname) + r'\b', txt)
    if not m: return 0
    body = txt[m.start():m.start()+6000]
    end = re.search(r'\n    (?:override\s+)?fun |\n\s*// =+', body[10:])
    seg = body[:10+end.start()] if end else body
    return len(WRITE_PAT.findall(seg))

print("== CC-1 二阶甄别(367·declare-only) ==")
# ---------- A 段名单复用 ----------
log = pathlib.Path("work/ddcp367/367_cc1_inventory.log").read_text(encoding="utf-8")
cands = re.findall(r'⚠ (\w+) \[([^\]]+)\] \(([^)]+)\)', log)
print(f"A 段候选(handle 无注解): {len(cands)}")

covered, gaps, unknown = [], [], []
for cname, pname, fname in cands:
    fpath = SRV / "td" / fname
    if not fpath.exists():
        fpath = SRV / fname
    txt = read(fpath)
    # handle 体内被调方法: c.xxx( / cases.xxx( / 直接写
    hm = re.search(r'override fun handle\([^)]*\)[^{]*\{(.*?)\n\s*\}\n', txt, re.S)
    body = hm.group(1) if hm else ""
    calls = re.findall(r'\b\w+\.(\w+)\(', body)
    calls = [c for c in calls if c not in ("handle", "procName", "toLongOrNull", "toString", "mapOf", "return")]
    direct_writes = len(WRITE_PAT.findall(body))
    tx_any = any(method_has_tx(txt, c) for c in calls)
    callee_writes = sum(method_writes(txt, c) for c in calls)
    if tx_any:
        covered.append((cname, pname, "事务下放 Cases 方法(" + ",".join(calls[:3]) + ")"))
    elif direct_writes > 0 or callee_writes > 0:
        gaps.append((cname, pname, fname, f"直写={direct_writes} 被调写={callee_writes} 调用={calls[:4]}"))
    else:
        unknown.append((cname, pname, "只读/返回面"))

print(f"已覆盖(事务下放 Cases·非缺口): {len(covered)}")
print(f"真缺口候选(委托链全无事务且有写): {len(gaps)}")
for c, p, f, why in gaps:
    print(f"  ★ {c} [{p}] ({f}) {why}")
print(f"只读/无写面(非 CC-1 对象): {len(unknown)}")

# ---------- B 段: Cases 层无注解写方法(轻量·每文件独立 try) ----------
print("\n[B] service 层无 @Transactional 写方法(轻量扫·写点计数窗=方法段)")
for d in [SRV/"td", SRV, SRV/"calc"]:
    for f in sorted(d.glob("*.kt")):
        try:
            txt = read(f)
        except Exception:
            continue
        lines = txt.splitlines()
        for m in re.finditer(r'(?:override\s+)?fun (\w+)', txt):
            fname = m.group(1)
            seg = txt[m.start():m.start()+6000]
            endm = re.search(r'\n    (?:override\s+)?fun |\n\s*// ==+', seg[10:])
            body = seg[:10+endm.start()] if endm else seg
            w = len(WRITE_PAT.findall(body))
            if w and not method_has_tx(txt, fname):
                ln = txt[:m.start()].count("\n")+1
                print(f"    ★ {f.name}:{ln} fun {fname} 写点={w}")
print("(B 段完)")

# ---------- C 段: WorkbenchController ----------
print("\n[C] WorkbenchController POST 端点")
wbtxt = read(WEB/"WorkbenchController.kt")
lines = wbtxt.splitlines()
for i, ln in enumerate(lines):
    pm = re.match(r'\s*@PostMapping\("([^"]*)"\)', ln)
    if pm:
        seg = "\n".join(lines[i:i+10])
        fm = re.search(r'fun (\w+)', seg)
        fname = fm.group(1) if fm else "?"
        has_tx = method_has_tx(wbtxt, fname)
        print(f"    {'✓tx' if has_tx else '○无tx'} POST {pm.group(1)} fun {fname} :{i+1}")
print("\n== 二阶甄别完")
