#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe539_head.py — 单539 任务② HEAD 现文实拍（报数单零刀·只读 grep）。
对池 105 逐票（2b 40+2c 41 票）以键名/承载串在 rcpq-web static/js 全树 grep·命中带区段归属。
判定形态: 命中=B 类候选(需交付史锚定谳) / 零命中=A 维持缺。任务③运行态抽验另腿。
用法: probe539_head.py ｜ 输出 tee work/ddcp539/probe539_head.log"""
import os, re, sys, json, glob

ROOT = "/home/ubuntu/github/rainbow-rcpq/rcpq-web/src/main/resources/static"
OUT = "/home/ubuntu/github/rainbow-rcpq/work/ddcp539/probe539_head.log"

# (票号, 面, 键, [grep 串...], host 提示文件或 None)
T = [
 # ---- 2b 40 ----
 ("1","18 tdca","导出新参保",["导出新参保"],"report.js"),
 ("2","18 tdca","导出续保",["导出续保"],"report.js"),
 ("3","18 tdca","增员申报表",["增员申报表"],"report.js"),
 ("4","18 tdca","新系统增员报盘",["新系统增员报盘"],"report.js"),
 ("5","18 tdca","已申报",["已申报"],"report.js"),
 ("6","18 tdca","未申报",["未申报"],"report.js"),
 ("7","18 tdca","跨年补缴名单",["跨年补缴名单"],"report.js"),
 ("8","20 tdck","导出省补缴",["导出省补缴"],"hz.js"),
 ("9","20 tdck","导出市补缴",["导出市补缴"],"hz.js"),
 ("10","20 tdck","情况说明",["情况说明"],"hz.js"),
 ("11","20 tdck","跨年补缴名单",["跨年补缴名单"],"hz.js"),
 ("12","20 tdck","查看启封名单",["查看启封名单"],"hz.js"),
 ("13","20 tdck","导出基数申报",["导出基数申报"],"hz.js"),
 ("14","24 tdcax","导出新参保(jsid_print·乙四部分补全池票开)",["导出新参保"],"report.js"),
 ("15","24 tdcax","批量修改〔自隐S1〕",["批量修改"],"report.js"),
 ("16","25 tdcbe","撤销过月〔自隐S2〕",["撤销过月"],"report.js"),
 ("17","43/44 tax","导出非居民薪金所得",["非居民薪金"],"tax.js"),
 ("18","43/44 tax","导出劳务报酬所得",["劳务报酬"],"tax.js"),
 ("19","28 imp","导入失败数据查询",["导入失败"],"jishu.js"),
 ("20","28 imp","本年度基数维护",["本年度基数维护"],"jishu.js"),
 ("21","28 imp","按社保单位导出基数调整名册",["按社保单位导出","基数调整名册"],"jishu.js"),
 ("22","28 imp","社保缴费基数",["社保缴费基数"],"jishu.js"),
 ("23","28 imp","医保缴费基数",["医保缴费基数"],"jishu.js"),
 ("24","27 hd","查看基数确认名单",["查看基数确认名单","基数确认名单"],"jishu.js"),
 ("25","27 hd","查看超出上下限名单",["查看超出上下限名单","超出上下限"],"jishu.js"),
 ("26","27 hd","查看未申报基数名单",["查看未申报基数名单","未申报基数"],"jishu.js"),
 ("27","27 hd","查看未生效名单",["查看未生效名单","未生效名单"],"jishu.js"),
 ("28","73 social","转款汇总表(tab4)",["转款汇总表"],"social.js"),
 ("29","73 social","转款汇总表(tab5)",["转款汇总表"],"social.js"),
 ("30","73 social","转款汇总表(tab6)",["转款汇总表"],"social.js"),
 ("31","73 social","转款汇总表(tab7)",["转款汇总表"],"social.js"),
 ("32","73 social","转款汇总表(tab8)",["转款汇总表"],"social.js"),
 ("33","73 social","转款汇总表(tab11)",["转款汇总表"],"social.js"),
 ("34","73 social","费用清单",["费用清单"],"social.js"),
 ("35","73 social","网格导出",["exportXls","exportCsv","网格导出","导出明细"],"social.js"),
 ("36","21 tdcaz","垫付汇总表",["垫付汇总表"],"yue.js"),
 ("37","21 tdcaz","网格导出",["exportXls","exportCsv","网格导出","导出明细"],"yue.js"),
 ("38","16 tdbr","网格导出",["exportXls","exportCsv","网格导出","导出明细"],"insure.js"),
 ("39","91 tdix","工资明细",["工资明细"],"salary.js"),
 ("40","29 sx","删除(sx区·pool_order漏列K1补入)",["删除"],"jishu.js"),
 # ---- 2c 41 票 ----
 ("C1","19 tdcb","清空条件",["清空条件"],"report.js"),
 ("C2","19 tdcb","导出(社保报减人员名册xls)",["社保报减人员名册"],"report.js"),
 ("C3","19 tdcb","减员申报表",["减员申报表"],"report.js"),
 ("C4","19 tdcb","新系统减员报盘",["新系统减员报盘"],"report.js"),
 ("C5","19 tdcb","已申报(jsid_do)",["已申报"],"report.js"),
 ("C6","19 tdcb","未申报(jsid_undo)",["未申报"],"report.js"),
 ("C7","19 tdcb","重置",["重置"],"report.js"),
 ("C8","20 tdck","修改(观察票)",["观察票"],"hz.js"),
 ("C9","20 tdck","批量修改",["批量修改"],"hz.js"),
 ("C10","20 tdck","确认可报盘",["确认可报盘"],"hz.js"),
 ("C11","20 tdck","过月撤销",["过月撤销"],"hz.js"),
 ("C12","20 tdck","确认提交",["确认提交"],"hz.js"),
 ("C13","20 tdck","knbj关闭",["jsid_close","knbj"],"hz.js"),
 ("C14","20 tdck","knbj网格导出〔弹窗通路票〕",["knbj"],"hz.js"),
 ("C15","18 tdca","转入",["转入"],"report.js"),
 ("C16","15 tdbo","打印解除证明书",["解除证明书"],"emplq.js"),
 ("C17","15 tdbo","打印生活补助表",["生活补助表"],"emplq.js"),
 ("C18","15 tdbo","打印失业登记证明书",["失业登记证明书"],"emplq.js"),
 ("C19","15 tdbo","转出户口",["转出户口"],"emplq.js"),
 ("C20","15 tdbo","转出档案",["转出档案"],"emplq.js"),
 ("C21","16 tdbr","修改弹窗",["修改"],"insure.js"),
 ("C22","02/03 tdaa","附件管理",["附件管理"],"unitagr.js"),
 ("C23","26 tdcag","生成报减名单(页签内键)",["生成报减名单"],"report.js"),
 ("C24","31 tdcbo","生成报减名单(页签内键)",["生成报减名单"],"report.js"),
 ("C25","73 social","处理",["btn_do","处理"],"social.js"),
 ("C26","73 social","取消处理",["取消处理"],"social.js"),
 ("C27","73 social","基数调整转款",["基数调整转款"],"social.js"),
 ("C28","72 tdhm","终止记录查看",["终止记录"],"query.js"),
 ("C29","72 tdhm","应届生档案人员查询",["应届生"],"query.js"),
 ("C30","72 tdhm","委托档案人员查询",["委托档案"],"query.js"),
 ("C31","72 tdhm","历史合同信息",["历史合同"],"query.js"),
 ("C32","72 tdhm","合同签订记录",["合同签订"],"query.js"),
 ("C33","72 tdhm","历史险金查询",["历史险金"],"query.js"),
 ("C34","72 tdhm","结算单元信息",["结算单元信息"],"query.js"),
 ("C35","72 tdhm","折子信息",["折子"],"query.js"),
 ("C36","72 tdhm","档案信息",["档案信息"],"query.js"),
 ("C37","72 tdhm","户口信息",["户口信息"],"query.js"),
 ("C38","72 tdhm","费用结算信息",["费用结算"],"query.js"),
 ("C39","72 tdhm","大学生就业协议信息",["就业协议"],"query.js"),
 ("C40","72 tdhm","用工备案增员报盘",["用工备案增员"],"query.js"),
 ("C41","72 tdhm","用工备案减员报盘",["用工备案减员"],"query.js"),
]

# 载入全部 js（pages + 顶层）
files = {}
for p in sorted(glob.glob(ROOT + "/js/**/*.js", recursive=True)):
    rel = os.path.relpath(p, ROOT)
    try:
        files[rel] = open(p, encoding="utf-8", errors="replace").read().splitlines()
    except Exception as e:
        print(f"!! 读失败 {rel}: {e}")

# 区段标记: 注释行含 ===== 或 【 或「区/段/页签」
SEC = re.compile(r'^\s*//.*?(={3,}|【|—{3,}|区|段|页签|==== )')
sections = {}
for rel, lines in files.items():
    marks = []
    for i, ln in enumerate(lines, 1):
        if SEC.match(ln):
            marks.append((i, ln.strip()[:60]))
    sections[rel] = marks

def sec_of(rel, lineno):
    cur = "(文件头)"
    for i, txt in sections.get(rel, []):
        if i <= lineno:
            cur = txt
        else:
            break
    return cur

nhit = nmiss = 0
rows = []
out = open(OUT, "w", encoding="utf-8")
def w(s=""):
    print(s); out.write(s + "\n")

w(f"== probe539_head 单539 任务② HEAD 现文实拍 @ {':'} ==")
w(f"-- js 文件数={len(files)} 总行数={sum(len(v) for v in files.values())}")
for tid, face, key, pats, host in T:
    hits = []
    for rel, lines in files.items():
        for pat in pats:
            for i, ln in enumerate(lines, 1):
                if pat in ln:
                    hits.append((rel, i, sec_of(rel, i), ln.strip()[:90]))
    # 去重(同行多 pattern)
    seen = set(); ded = []
    for h in hits:
        k = (h[0], h[1])
        if k not in seen:
            seen.add(k); ded.append(h)
    hosthits = [h for h in ded if h[0] == f"js/pages/{host}"] if host else []
    verdict = "B候选(命中)" if ded else "A维持缺(零命中)"
    if ded: nhit += 1
    else: nmiss += 1
    w(f"\n[{tid}] {face} ｜ {key} ｜ → {verdict} (host={host} host命中={len(hosthits)}/{len(ded)})")
    for rel, i, sec, snip in ded[:12]:
        w(f"    {rel}:{i}  §{sec}  ｜ {snip}")
    if len(ded) > 12:
        w(f"    …共 {len(ded)} 行命中(余截断)")
    rows.append(dict(id=tid, face=face, key=key, verdict=verdict,
                     hits=[dict(f=r, line=i, sec=s) for r, i, s, _ in ded]))

w(f"\n== SUMMARY 票数={len(T)} 命中(B候选)={nhit} 零命中(A维持缺)={nmiss} ==")
json.dump(rows, open("/home/ubuntu/github/rainbow-rcpq/work/ddcp539/probe539_head.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
out.close()
print(f"-- log: {OUT}")
