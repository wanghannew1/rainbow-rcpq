#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""transform484.py — 单484 五面带码 label → 甲形 span title 机械变换(不入库·单483 甲形照搬)。

变换三形:
  A 尾码形   label="中文(code)"      → <template #label><span title="code">中文</span></template>
  B 后缀变体 label="中文(code·后缀)" → title=code·可见=中文+·后缀(码降 DOM·中文说明留可见)
  C DAB v-for :label="zh(c) + '(' + c + ')'" → <template #label><span :title="c">{{ zh(c) }}</span></template>

逐面硬门(票面 f9 亲数): matters 静态 73+DAB1 / fees 15+1 / finq 15+1 / emplq 15+1 / query 15+1。
不动清单恒守自证: hire.js span title 恒 53·五面 :label 拼接形(el-option v-for+网格列头)计数不变
·IPD_RO v-for(:1461 域外)零触碰· taxes 等杂少面零触碰。
用法: python3 scripts/ddcp486/transform484.py          # 应用
      python3 scripts/ddcp486/transform484.py --check  # 只检不改(干跑)
"""
import re, sys

CHECK = "--check" in sys.argv
BASE = "rcpq-web/src/main/resources/static/js/pages/"
FACES = {"matters": 73, "fees": 15, "finq": 15, "emplq": 15, "query": 15}
DAB_ATTR = ' :label="zh(c) + \'(\' + c + \')\'"'
DAB_TMPL = '<template #label><span :title="c">{{ zh(c) }}</span></template>'

STATIC_VAL = re.compile(r'^([^()]+?)\(([A-Za-z][A-Za-z0-9_]*)(·[^()]*?)?\)$')
LABEL_ATTR = re.compile(r'label="([^"]+)"')

fails = []
def ok(name, cond, extra=""):
    print(("  PASS " if cond else "  FAIL ") + name + (f" | {extra}" if extra else ""))
    if not cond: fails.append(name)

total_static, total_dab = 0, 0
for face, expect in FACES.items():
    path = BASE + face + ".js"
    with open(path, encoding="utf-8") as f:
        lines = f.readlines()
    n_static, n_dab = 0, 0
    for i, line in enumerate(lines):
        # C 形: DAB v-for 动态(每面恰 1·限 el-form-item v-for="c in DAB_FIELDS" 行——
        # 裸 DAB_ATTR 同串撞 el-option 筛选下拉对=不动④零触碰)
        if DAB_ATTR in line and 'v-for="c in DAB_FIELDS"' in line:
            n_dab += 1
            if not CHECK:
                line2 = line.replace(DAB_ATTR, "", 1)
                gt = line2.index(">", line2.index("<el-form-item"))
                lines[i] = line2[:gt + 1] + DAB_TMPL + line2[gt + 1:]
            continue
        # A/B 形: el-form-item 静态 label 带码
        if "<el-form-item" in line:
            m = LABEL_ATTR.search(line)
            if m and STATIC_VAL.match(m.group(1)):
                zh, code, suffix = STATIC_VAL.match(m.group(1)).groups()
                n_static += 1
                if not CHECK:
                    line2 = line.replace(f'label="{m.group(1)}"', "", 1)
                    gt = line2.index(">", line2.index("<el-form-item"))
                    tmpl = f'<template #label><span title="{code}">{zh}{suffix or ""}</span></template>'
                    lines[i] = line2[:gt + 1] + tmpl + line2[gt + 1:]
    total_static += n_static; total_dab += n_dab
    ok(f"{face}: 静态 {n_static}=={expect}", n_static == expect)
    ok(f"{face}: DAB {n_dab}==1", n_dab == 1)
    if not CHECK:
        with open(path, "w", encoding="utf-8") as f:
            f.writelines(lines)

print(f"== 静态合计 {total_static} (期望 {sum(FACES.values())}) · DAB 合计 {total_dab} (期望 5) ==")
if not CHECK:
    # 残留门: 五面静态带码 label 残留=0(\slabel= 空格前缀限定静态——:label= 动态绑定
    # (DAB 已转·FP_DETAIL/IPD_RO/rw v-for 族=不动⑥域外)排除·zh(fd[0]) 的 (fd 假信号课)
    for face in FACES:
        src = open(BASE + face + ".js", encoding="utf-8").read()
        hits = [l for l in src.splitlines()
                if re.search(r'<el-form-item[^>]*\slabel="[^"]*\([A-Za-z][A-Za-z0-9_]*[^"]*"', l)]
        ok(f"{face}: 静态带码label残留=0", len(hits) == 0, f"n={len(hits)}" + (f" 首行={hits[0].strip()[:80]}" if hits else ""))
    # 不动清单恒守: hire 53 span title·五面 :label 拼接形计数·IPD_RO 域外行
    hire = open(BASE + "hire.js", encoding="utf-8").read()
    ok("hire: span title 恒 53(483 成果保值)", hire.count("<span title=") == 53, f"got={hire.count('<span title=')}")
    for face in FACES:
        src = open(BASE + face + ".js", encoding="utf-8").read()
        n_opt = src.count("zh(c) + '(' + c + ')'")     # 变换前 3(DAB1+option2)→变换后 2(唯 option 对=不动④)
        n_h019 = src.count("+ '(aae019)'"); n_h020 = src.count("+ '(aae020)'")   # 网格列头拼接形(不动④·恒 1+1)
        ok(f"{face}: el-option 拼接对恒 2(DAB 已转)", n_opt == 2, f"got={n_opt}")
        ok(f"{face}: 网格列头 aae019/020 拼接恒 1+1(不动④)", n_h019 == 1 and n_h020 == 1,
           f"019={n_h019} 020={n_h020}")
    mt = open(BASE + "matters.js", encoding="utf-8").read()
    ok("matters: IPD_RO v-for 域外行零触碰", 'v-for="c in IPD_RO" :key="c" :label="IPD_ZH' in mt)

print(f"== SUMMARY FAIL={len(fails)} ==")
sys.exit(1 if fails else 0)
