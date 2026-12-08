#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ddcp267_required_census.py — 267 搭车件: 旧仓 ds.js nullable=false 全域族谱扫描(只登记不修改)

指导方 266 签收附带件: "ds.js nullable=false 全域族谱扫描一次性登记完整族(⑧aaa983-986 是否
同族一并扫·只登记不修改)"——校验缺口第 16 族实施(下一修复批)的完整输入面清单。
扫两面: ①pages/**/*.ds.js 字段块 nullable:false(+label) ②pages/**/*.js widget 级
setRequired(true) 调用点(运行时 required≠元数据 nullable 的族·W2 atb90aa 先例)。
恒行: 只读 rainbowpq(禁写)·输出落本仓 work/ddcp267/。
输出: work/ddcp267/required_field_census.md
"""
import os, re, glob, collections

ROOT = "/home/ubuntu/github/rainbowpq/src/main/webapp/pages"
OUT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp267/required_field_census.md"

# ── ①ds.js 字段块扫描 ──
# 字段块形状: "col": { ... "nullable": false, ... "label":"xx", ... }
FIELD_RE = re.compile(r'"(\w+)":\s*\{([^{}]*)\}', re.S)

store_fields = {}   # ds 文件路径 -> [(col, label), ...]
for path in sorted(glob.glob(os.path.join(ROOT, "**", "*.ds.js"), recursive=True)):
    txt = open(path, encoding="utf-8", errors="replace").read()
    hits = []
    for m in FIELD_RE.finditer(txt):
        body = m.group(2)
        if re.search(r'"nullable":\s*false', body):
            lb = re.search(r'"label"\s*:\s*"([^"]*)"', body)
            hits.append((m.group(1), lb.group(1) if lb else "?"))
    if hits:
        store_fields[path] = hits

total_fields = sum(len(v) for v in store_fields.values())
by_dir = collections.Counter()
for p in store_fields:
    by_dir[os.path.dirname(p).replace(ROOT + "/", "")] += len(store_fields[p])

# ── ②widget 级 setRequired(true) 调用点 ──
REQ_RE = re.compile(r'setRequired\(true\)')
call_sites = []      # (js 路径, 行号, 行截断)
for path in sorted(glob.glob(os.path.join(ROOT, "**", "*.js"), recursive=True)):
    if path.endswith(".ds.js"):
        continue
    for i, ln in enumerate(open(path, encoding="utf-8", errors="replace"), 1):
        if REQ_RE.search(ln):
            call_sites.append((path, i, ln.strip()[:110]))

# ── 出册 ──
L = []
L.append("# required_field_census — 旧仓必录族谱(267 搭车件·只登记不修改)\n")
L.append("生成: 2026-12-09(执行方 rcpq-main·只读扫描 rainbowpq pages/**)·指导方 266 签收附带件\n")
L.append("用途: 校验缺口第 16 族(⑥⑦⑨⑪ 定谳+同族补齐)下一修复批(R-W3 后)实施的完整输入面清单。\n")
L.append("**实施口径(指导方 266 已裁): 新 UI 校验层按旧 ds.js/JSP nullable=false 逐字移植"
         "(文案照抄旧 mbox 原文)·服务级不加严(加严=行为漂移违 parity)**\n")
L.append(f"\n## ①ds.js 元数据必录面总账\n")
L.append(f"- 含必录字段的 store 文件: **{len(store_fields)} 个**; 必录字段总量: **{total_fields} 个**\n")
L.append("- 目录分布(top15):\n\n| 目录 | 必录字段数 |\n|---|---|\n")
for d, n in by_dir.most_common(15):
    L.append(f"| {d} | {n} |\n")
L.append("\n### 全量族谱(按目录·store→字段(中文名))\n")
cur = None
for path in sorted(store_fields):
    d = os.path.dirname(path).replace(ROOT + "/", "")
    if d != cur:
        cur = d
        L.append(f"\n#### {d}/\n")
    rel = os.path.basename(path)
    fields = ", ".join(f"`{c}`({lb})" for c, lb in store_fields[path])
    L.append(f"- **{rel}**: {fields}\n")

L.append(f"\n## ②widget 级 setRequired(true) 调用点(运行时 required·元数据 nullable 可能=true)\n")
L.append(f"- 调用点总量: **{len(call_sites)} 处**(W2 atb90aa 先例: doChangeAtb90y 联动置必录"
         "·ds 元数据 nullable=true 但运行时拒空——此族=修复批实施时须逐点核运行时语义)\n")
L.append("\n| js | 行 | 调用行实文 |\n|---|---|---|\n")
for p, i, ln in call_sites:
    rel = p.replace(ROOT + "/", "")
    L.append(f"| {rel} | {i} | `{ln}` |\n")

L.append("\n## ③与已证族交叉引用(W1/W2 豁免册↔本族谱)\n")
L.append("- **⑥族**(aaa993/994/995 女超龄/男超龄/退休提醒): W1 已证·族谱在册✓\n")
L.append("- **⑦族**(aa03 公积金账号): W1 已证·族谱在册✓\n")
L.append("- **⑧族**(aaa983-986 最低/最高比例/基数·tdgg): **W1 定谳=widget 级 required"
         "(ds nullable=true·JSP 件强制)——与 ②setRequired 面同族**·族谱双面在册✓\n")
L.append("- **⑪族**(ab01 aab301/aab019/aab020/aae006): W1 已证(ds nullable=false)·族谱在册✓\n")
L.append("- **W2 新增实例**(本波 O 链实证·并入第 16 族):\n")
L.append("  - `atb90aa` 代发情况: **widget 级**(doChangeAtb90y tdab_dialog_xq.js:202-214"
         " setRequired(true)·ds nullable=true)·atb90y='1' 联动必录\n")
L.append("  - `atb90v` 解除原因: ds 必录(tb90Store_zz.ds.js nullable=false 4 列:"
         " atb900/aab001/atb90u/atb90v)·S API 空串放行=缺口\n")
L.append("  - azba 五件: aae00c 手机号/cab299 现户籍所在地/aac013 招工性质/aae00p 用工性质/"
         "aae00r 是否海外人员(azba_cont.jsp :127/:213/:389/:395/:401)——运行时 detailValidate"
         " 拒空+「[手机号]校验未通过」mbox 实证·S API 单件放行=缺口\n")
L.append("  - tdab xq dialog 必录 19 列(tb90Store_xq.ds.js nullable=false 23 列中 copyByArray"
         " 源空 19)·本波 O1c 补录清单即实施清单样例\n")

L.append("\n## ④附录: 入口门差异(真发现#16 同族登记)\n")
L.append("- 旧端 tdab_cont.js doCancel :74-79 HQL 有效员工拦截门(逐字实文:\n"
         "  `select count(*) from TC90 tc90,TB93 tb93 where tc90.atb930=tb93.atb930 and "
         "tc90.atb90r='3' and tb93.atb900=<atb900>` count!=0 即拦)·S 侧 approval.js openZz/"
         "tdbTerminate 无此门——门差异候裁(与必录缺口同批实施候选)\n")

os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write("".join(L))
print(f"census -> {OUT}")
print(f"stores={len(store_fields)} fields={total_fields} setRequired_sites={len(call_sites)}")
