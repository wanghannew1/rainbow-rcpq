# -*- coding: utf-8 -*-
"""单367 CC-1 终版裁定 v9(declare-only 零改动): 写点方法全集上溯入口.
  语义同 v6/v8: GAP(E)=非tx且零调用方(入口); GAP(W)=∨(非tx调用方 c·GAP(c)) —
  多源 BFS 反向可达闭包(tx 键吸收不传播·环不触入口不入 GAP), 零递归零拼接零 memo.
  ── v9 根修(2026-12-11·指导方源级抽查定谳·16-GAP 冻结令下重derive·三改全落):
  (i) IS_ENTRY 消费(指导方裁定落定): 入口 = 非tx ∧ (HTTP 映射注解 ∨ 名=handle ∨ 零调用方)。
      口径扩面如实申报: v7.2/v8 之 IS_ENTRY 仅 WorkbenchController @PostMapping+handle 名
      且从未被消费(死代码); v9 按裁定理由「Spring HTTP 处理器无论内部有无调用方皆入口」
      扩至全 web+service 树 @Get/Post/Put/Delete/Patch/RequestMapping 处理器——GAP 计数随之变动。
  (ii) TOPFUN 捕获扩展函数真名(接收者+名两组): String 伪候选(TdbdStateMachineCases.kt:93
      `private fun String.toBigDecimalOrNull()`)根除; v8 因伪名吞并的真函数体归位, 写点随迁
      (丢真写点=假 SAFE 恒防)。无类文件(grep 定谳: TdSupplementGs.kt 全文件零 class 行)之
      4 缩进 fun = 嵌套局部函数 → 并入宿主 0 缩进 fun 跨度(局部函数=宿主执行时内联代码,
      写点/调用点归宿主——CC-1 所问正是执行时刻); 有类文件 4 缩进 = 类成员(独立节点);
      8 缩进恒并入宿主。0 缩进 '}' 容器闭合跟踪(清洗后行, 串内 '}' 已置空不误触),
      类成员归属=声明时刻「类容器开启中」判定(修 v8 最近先导 class 不回看闭合之弊)。
  (iii) 调用边按类作用域解析(v8 纯名匹配假边根修——template→body 类名撞名假边 ≥2/16 GAP
      定谳在案): 注释/字符串(含三引号 SQL)状态机清洗(逐字符置空格·保行列·${} 插值保留)
      后方作调用点/写点扫描。裸名 name( 只连 ①同类成员 ∪②同目录扩展(本类接收者)∪
      ③(①②空时回退)同目录顶层函数; 接收者 recv.name( 按 recv 类型解析(优先级=形参/
      显式类型局部变量→构造注入字段——参数遮蔽字段), 仅当该类型含同名成员(全仓 CLS_DEF)
      或同目录扩展; this./super. 归同类; `?.` 安全调用剥壳; 链式 )后.name( 与不可解析
      接收者丢弃并计数如实申报(扩展函数依赖按形参传入——只按字段解析会断补充链每一跳
      →反向假 GAP, 故形参/显式类型局部纳入, 系裁定 (b) 之自然延伸·扩面如实申报)。
      边带调用点行号(同键多点取最小), GAP/AMBIG 证人链逐跳 cf:line 回源可走(验收抽查面)。
  运行形(护栏恒行): ulimit -v 2000000; timeout 500 /usr/bin/time -v python3 -u -I 本脚本 \
    2>&1 | tee work/ddcp367/<批>_cc1_verdict2_v9_guarded.log; rc=${PIPESTATUS[0]}
"""
import re, pathlib, collections

SRV = pathlib.Path("rcpq-service/src/main/kotlin/com/jlrc/rcpq/service")
WEB = pathlib.Path("rcpq-web/src/main/kotlin/com/jlrc/rcpq/web")
ALL = [p for d in (SRV, WEB) for p in sorted(d.rglob("*.kt"))]
WRITE_RE = re.compile(r'jdbc\.(update|batchUpdate)|em\.(persist|merge|remove)|\.insertRow\(|\.updateRow\(')
HTTP_ANN = re.compile(r'@(?:Get|Post|Put|Delete|Patch|Request)Mapping')
KEYWORDS = {'if', 'else', 'when', 'while', 'for', 'try', 'catch', 'finally',
            'return', 'throw', 'val', 'var', 'fun', 'class', 'object', 'interface',
            'super', 'this', 'null', 'true', 'false', 'in', 'is', 'as', 'out',
            'do', 'import', 'package', 'lateinit', 'const', 'companion', 'init'}

MODS = r'(?:(?:override|suspend|inline|open|abstract|private|internal|protected|public|operator|expect|actual)\s+)*'
TOPFUN = re.compile(r'^((?:    )?)' + MODS + r'fun\s*(?:<[^>]*>\s*)?(?:((?:\w+\.)*\w+)\s*\.)?(\w+)\s*\(')
FUN_LIKE = re.compile(r'^(?:    )?' + MODS + r'fun\s+\w')
CLS_RE = re.compile(r'^(?:@\w+(?:\([^)]*\))?\s+)*(?:(?:internal|private)\s+)?(?:class|interface)\s+(\w+)')
VAL_RE = re.compile(r'^\s*(?:(?:private|internal|protected|public|override|lateinit)\s+)*val\s+(\w+)\s*:\s*([\w.?]+)')
SIGTYPE_RE = re.compile(r'(\w+)\s*:\s*([\w.?]+)')   # 签名行内 名:型 对(返回类型无前导名·不误中)
LOCALVAL_RE = re.compile(r'^\s*val\s+(\w+)\s*:\s*([\w.?]+)')
CALLRE = re.compile(r'(?:(\w+)\s*\.\s*)?(\w+)\s*\(')

def read(p): return pathlib.Path(p).read_text(encoding="utf-8")

def clean_lines(lines):
    """Kotlin 噪声清洗: 注释与字符串字面量逐字符→空格(保行列), ${} 插值内容与代码全保留.
    栈态: n=代码 l=行注释 b=块注释 s=串 r=三引号串 c=字符 I=插值表达式(fb=花括号配额)."""
    out, stack, fb = [], ['n'], []
    for ln in lines:
        buf, i, N = [], 0, len(ln)
        while i < N:
            top, ch = stack[-1], ln[i]
            if top in ('n', 'I'):
                if top == 'I' and ch == '{':
                    fb[-1] += 1; buf.append(ch); i += 1; continue
                if top == 'I' and ch == '}':
                    fb[-1] -= 1
                    if fb[-1] == 0:
                        fb.pop(); stack.pop()          # 插值结束→回串态
                    buf.append(' '); i += 1; continue
                if ln.startswith('//', i): stack.append('l'); buf += [' ', ' ']; i += 2; continue
                if ln.startswith('/*', i): stack.append('b'); buf += [' ', ' ']; i += 2; continue
                if ln.startswith('"""', i): stack.append('r'); buf += [' ', ' ', ' ']; i += 3; continue
                if ch == '"': stack.append('s'); buf.append(' '); i += 1; continue
                if ch == "'": stack.append('c'); buf.append(' '); i += 1; continue
                buf.append(ch); i += 1
            elif top in ('s', 'r'):
                if ch == '\\' and i + 1 < N: buf += [' ', ' ']; i += 2; continue
                endt = '"""' if top == 'r' else '"'
                if ln.startswith(endt, i):
                    stack.pop(); buf += [' '] * len(endt); i += len(endt); continue
                if ch == '$' and i + 1 < N and ln[i + 1] == '{':
                    buf += [' ', ' ']; i += 2; stack.append('I'); fb.append(1); continue
                buf.append(' '); i += 1
            elif top == 'c':
                if ch == '\\' and i + 1 < N: buf += [' ', ' ']; i += 2; continue
                buf.append(' ')
                if ch == "'": stack.pop()
                i += 1
            elif top == 'l':
                buf.append(' '); i += 1
            elif top == 'b':
                if ln.startswith('*/', i): stack.pop(); buf += [' ', ' ']; i += 2; continue
                buf.append(' '); i += 1
        if stack and stack[-1] == 'l': stack.pop()
        out.append("".join(buf))
    return out

def ann_flags(lines, fi0):
    """fun 声明行向上找注解(清洗后行): 返回 (带@Transactional, 带HTTP映射注解)."""
    tx = http = False
    j = fi0 - 1
    for _ in range(15):
        if j < 0: break
        s = lines[j].strip()
        if not s or s.startswith(("*", "/*", "//")): j -= 1; continue
        if s.startswith("@"):
            if "Transactional" in s: tx = True
            if HTTP_ANN.search(s): http = True
            j -= 1; continue
        break
    return tx, http

def sig_end(cln, st):
    """自声明行起括号配平走签名终点行(含), 上限 15 行."""
    bal, seen = 0, False
    for j in range(st, min(st + 15, len(cln))):
        for ch in cln[j]:
            if ch == '(': bal += 1; seen = True
            elif ch == ')': bal -= 1
        if seen and bal <= 0: return j
    return min(st + 15, len(cln)) - 1

FUNS = []      # (fbase, fdir, cls, nm, recv, st, en, tx, http, wr)  st/en 0基, wr 1基
CLN = {}       # 全路径 -> 清洗后行(保行列)
FIELDS = collections.defaultdict(dict)   # (fbase, cls) -> {ctor field: Type}
CLS_DEF = collections.defaultdict(set)   # clsname -> {fbase}
LOCAL_MERGED, ORPHAN, UNMATCHED = [], 0, 0

for f in ALL:
    fbase, fdir = f.name, str(f.parent)
    cln = clean_lines(read(f).splitlines())
    CLN[str(f)] = cln
    decls, cur, cur_cls = [], None, None    # cur: 'class'|'fun'|None; decls=(行,kind,match,cls名)
    for i, l in enumerate(cln):
        if l.rstrip() == '}':
            cur, cur_cls = None, None; continue
        cm = CLS_RE.match(l)
        if cm:
            decls.append((i, 'class', cm, cm.group(1)))
            cur, cur_cls = 'class', cm.group(1); continue
        fm = TOPFUN.match(l)
        if fm:
            ind4 = bool(fm.group(1))
            if (not ind4) or (cur == 'class'):
                decls.append((i, 'fun', fm, cur_cls if cur == 'class' else "(top)"))
                if cur == 'fun': ORPHAN += 1            # 0缩进fun嵌在fun体内=防御面计数
            else:
                LOCAL_MERGED.append(f"{fbase}:{i+1} {fm.group(3)}(局部→并入宿主)")
        elif FUN_LIKE.match(l):
            at_node = (not l.startswith('    ')) or (cur == 'class')
            if at_node: UNMATCHED += 1                  # 哨: 节点缩进 fun 形未被 TOPFUN 吃到(应0)

    nodes = decls
    for k2, (st, kind, m, cinfo) in enumerate(nodes):
        en = nodes[k2 + 1][0] if k2 + 1 < len(nodes) else len(cln)
        if kind != 'fun': continue
        tx, http = ann_flags(cln, st)
        wr = [j + 1 for j in range(st, en) if WRITE_RE.search(cln[j])]
        FUNS.append((fbase, fdir, cinfo, m.group(3), m.group(2), st, en, tx, http, wr))
    for st, kind, m, cinfo in nodes:
        if kind != 'class': continue
        cname = m.group(1); CLS_DEF[cname].add(fbase)
        bal, seen = 0, False
        for j in range(st, sig_end(cln, st) + 1):
            l = cln[j]
            for ch in l:
                if ch == '(': bal += 1; seen = True
                elif ch == ')': bal -= 1
            vm = VAL_RE.match(l)
            if vm and seen: FIELDS[(fbase, cname)][vm.group(1)] = vm.group(2)
            if j == st:   # 单行类头中缀构造参数兜底(class BbfErr(val m: String) 形)
                for pm in SIGTYPE_RE.finditer(l.strip()):
                    if pm.group(1) != cname:   # supertype `Foo : Bar` 误中防护
                        FIELDS[(fbase, cname)][pm.group(1)] = pm.group(2)

print("== CC-1 v9 终版裁定(declare-only·类作用域解析) ==")
print(f"全仓 fun 节点: {len(FUNS)}·含写点候选: {sum(1 for t in FUNS if t[9])}"
      f"·自带 tx: {sum(1 for t in FUNS if t[9] and t[7])}")
print(f"解析器哨: 局部函数并入 {len(LOCAL_MERGED)}·fun体内0缩进节点 {ORPHAN}·未匹配fun形 {UNMATCHED}")
for s in LOCAL_MERGED: print(f"  [局部并入] {s}")

# 键级归并(同名多定义归一键·v6/v8 同口径)
CANDS = [t for t in FUNS if t[9]]
TX, HTTPK = {}, {}
for f, fd, cls, nm, rv, st, en, tx, http, wr in FUNS:
    k = (f, nm)
    TX[k] = TX.get(k, False) or tx
    HTTPK[k] = HTTPK.get(k, False) or http

# ── 调用边·类作用域解析 ─────────────────────────────────────────────
MEM_IX = collections.defaultdict(list)   # (fbase, cls, nm) -> [fun idx]
EXT_IX = collections.defaultdict(list)   # (recvType, nm) -> [fun idx]
TOP_IX = collections.defaultdict(list)   # nm -> [fun idx]  仅非扩展顶层(0缩进·recv=None)
for idx, t in enumerate(FUNS):
    f, fd, cls, nm, rv = t[0], t[1], t[2], t[3], t[4]
    if rv: EXT_IX[(rv, nm)].append(idx)
    elif cls == "(top)": TOP_IX[nm].append(idx)
    else: MEM_IX[(f, cls, nm)].append(idx)

def members_of(tname, nm):
    out = []
    for fb in CLS_DEF.get(tname, ()): out += MEM_IX.get((fb, tname, nm), [])
    return out

def exts_of(tname, nm, fdir):
    return [i for i in EXT_IX.get((tname, nm), ()) if FUNS[i][1] == fdir]

def same_pkg_top(nm, fdir):
    return [i for i in TOP_IX.get(nm, ()) if FUNS[i][1] == fdir]

RAW_EDGE = {}    # (calleeK, callerK) -> min 调用点行号(1基)
E_SAME = E_EXT = E_TOP = E_FIELD = E_VAR = E_LAM = 0
DROP_CHAIN = DROP_RECV = NOMATCH_RECV = 0
RECV_DROP_N = collections.Counter()

# 按文件全文逐 fun 扫边(清洗行按全路径取; fbase 撞名=键域继承 v8 口径·撞名如实申报)
BASE_DUP = collections.Counter(t[0] for t in FUNS)
DUPS = {b: c for b, c in BASE_DUP.items() if c > 1}
FULL2BASE = collections.defaultdict(list)
CLN_FULL = {}
for f in ALL:
    CLN_FULL[str(f)] = CLN[str(f)]
    FULL2BASE[f.name].append(str(f))

for f in ALL:
    fkey = str(f)
    cln = CLN_FULL[fkey]
    fbase, fdir = f.name, str(f.parent)
    fidxs = [i for i, t in enumerate(FUNS) if t[0] == fbase and (t[1] == fdir)]
    # 形参/显式类型局部变量表(每 fun 独立·参数遮蔽字段)
    for idx in fidxs:
        t = FUNS[idx]
        f2, fd2, cls, nm, rv, st, en = t[0], t[1], t[2], t[3], t[4], t[5], t[6]
        ck = (f2, nm)
        lt = dict(FIELDS.get((f2, cls), {}))
        for j in range(st, sig_end(cln, st) + 1):
            for pm in SIGTYPE_RE.finditer(cln[j].strip()):
                lt[pm.group(1)] = pm.group(2)
        for j in range(sig_end(cln, st) + 1, en):
            lm = LOCALVAL_RE.match(cln[j])
            if lm: lt[lm.group(1)] = lm.group(2)
        LSTACK, DEPTH = [], 0   # lambda 接收者作用域栈(fun 体独立)
        for j in range(st, en):
            l = cln[j]
            # lambda 接收者作用域(c.run{...}/with(x){...}/apply{...}: 裸名经 lambda 接收者类型解析)
            for lm3 in re.finditer(r'(\w+)\s*\.\s*(?:run|with|apply)\s*\{', l):
                LSTACK.append((lm3.group(1), DEPTH))
            DEPTH += l.count('{') - l.count('}')
            while LSTACK and DEPTH <= LSTACK[-1][1]: LSTACK.pop()
            for m2 in CALLRE.finditer(l):
                nm2 = m2.group(2)
                if nm2 in KEYWORDS: continue
                p0 = m2.start(); prev = l[p0 - 1] if p0 else ' '
                recv, branch = m2.group(1), None
                if prev == '.':
                    DROP_CHAIN += 1; continue          # )后.name( 链式·表达式类型未知
                if prev == '?':                         # 安全调用 s?.name( → 剥 ? 同接收者路
                    sm = re.match(r'(\w+)\?\.$', l[:p0])
                    if not sm: DROP_CHAIN += 1; continue
                    recv = sm.group(1)
                tg = []
                if recv is not None:
                    if recv in ('this', 'super'):
                        tg = [i for i in members_of(cls, nm2) if (FUNS[i][0], FUNS[i][3]) != ck] \
                             + exts_of(cls, nm2, fdir)
                        branch = 'same'
                    elif recv in lt and (members_of(lt[recv], nm2) or exts_of(lt[recv], nm2, fdir)):
                        T = lt[recv]
                        tg = members_of(T, nm2) + exts_of(T, nm2, fdir)
                        branch = 'var' if recv not in FIELDS.get((f2, cls), {}) else 'field'
                    elif recv in lt:
                        NOMATCH_RECV += 1; continue     # 类型已知但无同名成员/扩展(外部库属性链等)
                    else:
                        DROP_RECV += 1; RECV_DROP_N[recv] += 1; continue
                else:                                   # 裸名: 同类成员∪扩展隐式接收者∪lambda接收者∪同目录扩展→回退同包顶层
                    if cls != "(top)":
                        tg = members_of(cls, nm2) + exts_of(cls, nm2, fdir)
                    elif rv:                            # 扩展函数隐式接收者: 裸名=隐式 this 的成员/扩展
                        tg = members_of(rv, nm2) + exts_of(rv, nm2, fdir)
                    if not tg:
                        for rn, _ in LSTACK:            # c.run{} 内裸名→lambda 接收者类型成员
                            if rn in lt:
                                tg += members_of(lt[rn], nm2) + exts_of(lt[rn], nm2, fdir)
                    if not tg:
                        tg = same_pkg_top(nm2, fdir)
                        branch = 'top' if tg else None
                    else:
                        branch = 'same' if not LSTACK else 'lam'
                if not tg: continue
                if branch == 'same': E_SAME += 1
                elif branch == 'top': E_TOP += 1
                elif branch == 'field': E_FIELD += 1
                elif branch == 'var': E_VAR += 1
                elif branch == 'lam': E_LAM += 1
                for ti in tg:
                    tk = (FUNS[ti][0], FUNS[ti][3])
                    if tk == ck: continue
                    kk = (tk, ck); ln = j + 1
                    if kk not in RAW_EDGE or ln < RAW_EDGE[kk]: RAW_EDGE[kk] = ln

CALLERS = collections.defaultdict(set)
CALLEES = collections.defaultdict(set)
for (tk, ck), ln in RAW_EDGE.items():
    CALLERS[tk].add(ck); CALLEES[ck].add(tk)

print(f"边解析统计(支路计调用点): 裸名同类/this {E_SAME}·裸名同包顶层回退 {E_TOP}"
      f"·接收者ctor字段 {E_FIELD}·接收者形参/显式类型局部 {E_VAR}·lambda接收者(run/with/apply) {E_LAM}")
print(f"丢弃/空命中: 链式 {DROP_CHAIN}·未知接收者 {DROP_RECV}(top5={RECV_DROP_N.most_common(5)})"
      f"·类型已知无同名 {NOMATCH_RECV}·fbase 撞名 {len(DUPS)}处{list(DUPS)[:5]}")

# fbase 撞名键的 tx 混杂诊断(键域继承 v8 口径——混杂=同名异文件 tx 状态被 OR 吞, 直接影响判定)
MIX_TX = []
DEFS_TX = collections.defaultdict(list)
DEFS_DIR = collections.defaultdict(set)
for t in FUNS:
    DEFS_TX[(t[0], t[3])].append(t[7])
    DEFS_DIR[(t[0], t[3])].add(t[1])
MIX_TX = [k for k, vs in DEFS_TX.items() if len(vs) > 1 and len(set(vs)) > 1]
MIX_DIR = [k for k in DEFS_TX if len(DEFS_DIR[k]) > 1]
print(f"撞名键 tx 混杂(判定影响面): {len(MIX_TX)} 键{MIX_TX[:8]}·跨目录同名键 {len(MIX_DIR)}")

# ── 入口(裁定消费): 非tx ∧(HTTP映射 ∨ 名=handle ∨ 零调用方) ──────────
ENTS, E_ZC, E_HTTP, E_HND = [], 0, 0, 0
for k in TX:
    if TX[k]: continue
    zc = not CALLERS.get(k)
    if zc: E_ZC += 1
    elif HTTPK.get(k): E_HTTP += 1
    elif k[1] == 'handle': E_HND += 1
    else: continue
    ENTS.append(k)
print(f"入口构成(扩面申报): 零调用方 {E_ZC} + HTTP映射新增 {E_HTTP} + handle名新增 {E_HND} = {len(ENTS)}")

# ── GAP = 零tx入口反向可达性(v8 b案照用) ────────────────────────────
GAP, PAR = set(), {}
dq = collections.deque()
for k in ENTS:
    GAP.add(k); dq.append(k)
while dq:
    c = dq.popleft()
    for w in sorted(CALLEES.get(c, ())):   # sorted=钉死 BFS 首达者(PYTHONHASHSEED 随机之课·确定性)
        if w in GAP or TX.get(w, False): continue
        GAP.add(w); PAR[w] = c; dq.append(w)
print(f"GAP 反向可达闭包(含非候选中间层): {len(GAP)}")

NAME_CNT = collections.Counter(t[3] for t in FUNS)

def chain(k):
    out, guard = [], set()
    while k in PAR and k not in guard:
        guard.add(k); out.append(k); k = PAR[k]
    out.append(k)
    return out

gap, cov_self, cov_path, amb = [], [], [], []
for t in sorted(CANDS, key=lambda x: (x[0], x[5])):
    key = (t[0], t[3])
    if t[7]: cov_self.append(t); continue
    if key not in GAP: cov_path.append(t); continue
    (amb if NAME_CNT[t[3]] > 1 else gap).append((t, key))

print(f"\n[COVERED 自身边界] {len(cov_self)}")
print(f"[COVERED 通道覆盖] {len(cov_path)}")
for t in cov_path:
    print(f"  ✓ {t[0]}:{t[5]+1} {t[2]}.{t[3]} 写点={len(t[9])} 全上溯链遇tx边界")
print(f"\n[GAP 真缺口候选·零tx祖先闭包触达零tx入口] {len(gap)}")
for t, key in gap:
    ch = chain(key)
    print(f"  ★ {t[0]}:{t[5]+1} {t[2]}.{t[3]} 写点={len(t[9])} 链深={len(ch)}")
    for a in ch:
        pa = PAR.get(a)
        hop = f"{RAW_EDGE.get((a, pa), 0)}" if pa else "零tx入口"
        print(f"      ↑ {a[1]}@{a[0]}:{hop}")
print(f"\n[AMBIGUOUS 同名歧义·人工裁] {len(amb)}")
for t, key in amb:
    ch = chain(key)
    print(f"  ? {t[0]}:{t[5]+1} {t[2]}.{t[3]} 写点={len(t[9])} 定义{NAME_CNT[t[3]]}处 链深={len(ch)}")
    for a in ch:
        pa = PAR.get(a)
        hop = f"{RAW_EDGE.get((a, pa), 0)}" if pa else "零tx入口"
        print(f"      ↑ {a[1]}@{a[0]}:{hop}")
print("\n== v9 终版裁定完(三改: IS_ENTRY消费/扩展真名+局部并入/类作用域解析·边带行号·支路统计全申报)")
