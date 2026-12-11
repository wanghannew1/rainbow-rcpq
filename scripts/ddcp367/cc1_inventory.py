# -*- coding: utf-8 -*-
"""单367 CC-1 事务边界盘点脚本(declare-only 零改动):
  三层扫描——
  A. /proc 通道: 全 ProcHandler 实现类 handle 方法 @Transactional 覆盖清单
  B. /interaction 通道: UpdateExecutor(已收口·127 根修)+service 层 Cases 多语句写方法注解差集
  C. /wb 通道: WorkbenchController 写端点(@PostMapping)注解覆盖
  D. 有意设计面(不收口): AuditLog REQUIRES_NEW 独立留痕·同步引擎(迁移链零触碰)
  输出落 work/ddcp367/367_cc1_inventory.log
"""
import re, pathlib, collections

ROOT = pathlib.Path(".")
SRV = ROOT / "rcpq-service/src/main/kotlin/com/jlrc/rcpq/service"
WEB = ROOT / "rcpq-web/src/main/kotlin/com/jlrc/rcpq/web"

def read(p): return pathlib.Path(p).read_text(encoding="utf-8")

print("== CC-1 事务边界盘点(367 批·declare-only 零改动) ==")

# ---------- A. /proc 通道: ProcHandler 实现类 ----------
print("\n[A] /proc 通道 ProcHandler 实现类 handle 事务覆盖")
proc_files = sorted(pathlib.Path(SRV).rglob("*.kt"))
missing, covered = [], []
for f in proc_files:
    txt = read(f)
    # 找 class X ... : ProcHandler 块内的 override fun handle
    for m in re.finditer(r'@Component\s*\nclass (\w+)\(([^)]*)\)\s*:\s*ProcHandler\s*\{(.*?)\n\}', txt, re.S):
        cname, _, body = m.group(1), m.group(2), m.group(3)
        # handle 方法前的注解
        hm = re.search(r'((?:@\w+(?:\([^)]*\))?\s*\n)*)\s*override fun handle', body)
        ann = hm.group(1).strip() if hm else ""
        has_tx = "Transactional" in ann
        pn = re.search(r'procName\(\)\s*=\s*"([^"]+)"', body)
        pname = pn.group(1) if pn else "?"
        (covered if has_tx else missing).append((cname, pname, f.name))
    # 多类共文件形态: class X : ProcHandler 前置注解(非 @Component 紧邻形)
    for m in re.finditer(r'@Component\n(?:@\w+(?:\([^)]*\))?\n)*class (\w+)[^:]*:\s*ProcHandler', txt):
        cname = m.group(1)
        seg = txt[m.start():m.start()+800]
        hm = re.search(r'((?:@\w+(?:\([^)]*\))?\s*\n)*)\s*override fun handle', seg)
        has_tx = hm and "Transactional" in hm.group(1)
        pn = re.search(r'procName\(\)\s*=\s*"([^"]+)"', seg)
        pname = pn.group(1) if pn else "?"
        entry = (cname, pname, f.name)
        if entry not in covered and entry not in missing:
            (covered if has_tx else missing).append(entry)
print(f"  ProcHandler 实现类总数(可解析): {len(covered)+len(missing)}")
print(f"  handle 有 @Transactional: {len(covered)}")
print(f"  handle 无 @Transactional(候选收口): {len(missing)}")
for c, p, f in missing:
    print(f"    ⚠ {c} [{p}] ({f})")

# ---------- B. Cases 层多语句写方法 ----------
print("\n[B] service 层无 @Transactional 但含写语句的方法(候选·需人工复核编排入口)")
for f in sorted(pathlib.Path(SRV).rglob("*.kt")):
    txt = read(f)
    lines = txt.splitlines()
    cur_fun, cur_ann, writes, fun_start = None, "", [], 0
    for i, ln in enumerate(lines):
        fm = re.match(r'\s*(?:override\s+)?fun (\w+)', ln)
        if fm:
            # 处理上一方法
            if cur_fun and writes:
                print(f"    ⚠ {f.name}:{fun_start} fun {cur_fun}() 写点={len(writes)} 注解={cur_ann.strip() or '无'}")
            cur_fun, fun_start, writes = fm.group(1), i+1, []
            # 回溯注解(上方连续注解/注释行)
            j = i-1; anns = []
            while j >= 0 and (lines[j].strip().startswith("@") ):
                anns.insert(0, lines[j].strip()); j -= 1
            cur_ann = " ".join(anns)
        if cur_fun and re.search(r'jdbc\.(update|batchUpdate)|em\.(persist|merge|remove)', ln):
            writes.append(i+1)
    if cur_fun and writes:
        print(f"    ⚠ {f.name}:{fun_start} fun {cur_fun}() 写点={len(writes)} 注解={cur_ann.strip() or '无'}")

# ---------- C. WorkbenchController 写端点 ----------
print("\n[C] /wb WorkbenchController 写端点注解覆盖")
wb = read(WEB / "WorkbenchController.kt")
lines = wb.splitlines()
for i, ln in enumerate(lines):
    pm = re.match(r'\s*@PostMapping\("?([^")]*)"?', ln)
    if pm:
        seg = "\n".join(lines[i:i+8])
        fm = re.search(r'fun (\w+)', seg)
        has_tx = "Transactional" in seg
        # 是否写端点: 函数体内有写语句(粗查 200 行窗)
        end = min(len(lines), i+200)
        body = "\n".join(lines[i:end])
        has_write = bool(re.search(r'jdbc\.(update|batchUpdate)|\.save\(|insertTc|em\.(persist|merge)', body))
        flag = "✓tx" if has_tx else ("⚠无tx(写)" if has_write else "○只读/委托")
        print(f"    {flag} POST {pm.group(1)} fun {fm.group(1) if fm else '?'} :{i+1}")

print("\n== 盘点完(declare-only·零改动)")
