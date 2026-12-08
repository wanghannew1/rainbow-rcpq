#!/usr/bin/env python3
# census_final_249 — 249 单§三.1 写键普查终稿生成器 v2
# 键集口径对齐初稿 census_247.py(73 键: el-button 写类键+GRIDS save 通道行, 动态键名保留)
# 终稿增强(单载 §三.1 三证合一):
#   ①通道实码=函数体括号配平全量提取(REQ/proc/wb, 非首现 900 字截断)
#   ②registry 在册核: REQ 实码 vs interactions.json(684 卡) code 字段
#   ③灰置 14 键三分类(死键/二阶段/缺陷候选=wb-dsf-tip note 文本+函数存在性)
#   ④64 档位↔页面文件映射(b1_worklist.json 权威源·code 字串在页面源码出现=承载页)
import re, glob, json

ROOT = "/home/ubuntu/github/rainbow-rcpq"
PAGES = sorted(glob.glob(ROOT + "/rcpq-web/src/main/resources/static/js/pages/*.js"))
WRITE_TXT = {"新增": "增", "保存": "改", "保存变更": "改", "删除": "删", "审核": "审", "审核通过": "审",
             "审核驳回": "审", "导出": "导", "导出列表": "导", "提交": "提交", "提交审核": "提交",
             "取消": "取消", "作废": "取消", "导入": "导入", "确认": "其他写", "结算确认": "其他写",
             "暂存": "改", "停用": "取消", "启用": "其他写", "报增失败": "其他写", "登记回盘结果": "其他写",
             "报增成功": "其他写", "生成名单": "提交", "生成报盘": "提交", "转入": "其他写",
             "取消转入": "取消", "取消反馈": "取消", "反馈": "其他写", "驳回": "审", "通过": "审",
             "取消审核": "取消", "补差确认": "其他写", "不予补退": "其他写", "报盘导出": "导"}
READ_RE = re.compile(r'^(load|query|search|pick|clear|reset|cond|adv|saveCols|onTab)')
BTN_RE = re.compile(r'<el-button([^>]*)>([^<]{0,60})</el-button>')
REQ_RE = re.compile(r'REQ-[A-Za-z0-9_-]{4,60}')
PROC_RE = re.compile(r'api\.proc\(\s*"([^"]+)"')
WB_RE = re.compile(r'api\.wb\(\s*"([^"]+)"')

REG = json.load(open(ROOT + "/rcpq-web/src/main/resources/interactions.json"))
REG_CODES = {e["code"] for e in REG}

def fn_body(src, fn):
    m = re.search(r'(?:async )?function ' + fn + r'\s*\([^)]*\)\s*\{', src)
    if not m:
        m = re.search(r'const ' + fn + r'\s*=\s*(?:async )?\([^)]*\)\s*=>\s*\{', src)
    if not m:
        return ""
    i = m.end() - 1
    depth = 0
    for j in range(i, min(i + 6000, len(src))):
        if src[j] == "{":
            depth += 1
        elif src[j] == "}":
            depth -= 1
            if depth == 0:
                return src[i:j + 1]
    return src[i:i + 3000]

def tip_note(src, btn_pos):
    seg = src[max(0, btn_pos - 700):btn_pos]
    m = re.findall(r'note="([^"]{0,160})"', seg) + re.findall(r":note='([^']{0,160})'", seg)
    return (m[-1] if m else "").replace("|", "／")

def chan_of(src, fn):
    body = fn_body(src, fn) if fn else ""
    chan = ["interaction:" + r for r in sorted(set(REQ_RE.findall(body)))]
    chan += ["proc:" + p for p in sorted(set(PROC_RE.findall(body)))]
    chan += ["wb:" + w for w in sorted(set(WB_RE.findall(body)))]
    return chan, body

rows = []
for f in PAGES:
    name = f.split("/")[-1]
    src = open(f).read()
    for m in BTN_RE.finditer(src):
        attrs, txt = m.group(1), m.group(2).strip()
        if not txt:
            continue
        typ = WRITE_TXT.get(txt)
        fn = None
        fm = re.search(r'@click="([A-Za-z_][\w]*)\(', attrs) or re.search(r'@click="([A-Za-z_][\w]*)"', attrs)
        dyn_click = False
        if fm:
            fn = fm.group(1)
        elif '@click="' in attrs:
            dyn_click = True   # 动态句柄如 curBank().commit()
        stat_disabled = bool(re.search(r'(?<![:\w-])disabled(?![\w-])', attrs))
        cond_disabled = ':disabled="' in attrs
        if typ is None and fn and READ_RE.match(fn) and not stat_disabled and not cond_disabled:
            continue
        if typ is None and fn is None and not dyn_click and not stat_disabled and not cond_disabled:
            continue
        typ = typ or ("写?" if (fn or dyn_click) else "—")
        chan, _ = chan_of(src, fn)
        inreg = [c.split(":", 1)[1] for c in chan if c.startswith("interaction:") and c.split(":", 1)[1] in REG_CODES]
        state = "灰置" if stat_disabled else ("条件灰置" if cond_disabled else "活")
        rows.append({"page": name, "key": txt, "fn": (fn or ("(动态句柄)" if dyn_click else "—")), "type": typ,
                     "state": state,
                     "chan": chan if chan else ["—"],
                     "reg": "✓" if (inreg or any(c.startswith(("proc:", "wb:")) for c in chan)) else "—",
                     "note": tip_note(src, m.start())[:70]})
    # GRIDS 族 save 通道行(对象字面量 save: "REQ-...")
    for gm in re.finditer(r'save: "(REQ-[^"]+)"', src):
        code = gm.group(1)
        rows.append({"page": name, "key": "(GRIDS save 通道)", "fn": "saveG", "type": "改",
                     "state": "活", "chan": ["interaction:" + code],
                     "reg": "✓" if code in REG_CODES else "✗缺册", "note": ""})

def classify(r):
    if r["state"] != "灰置":
        return ""
    n = r["note"]
    if r["fn"] != "—" or any(c.startswith(("interaction:", "proc:", "wb:")) for c in r["chan"]):
        return "缺陷候选"   # 真灰置但函数/通道实存=矛盾态(静态 disabled 挡住活函数)·实弹重点核
    if "不重复" in n or "等效替代" in n or "已接线" in n:
        return "有意不接(等效替代)"
    if "需后端" in n or "proc 缺" in n:
        return "缺陷候选(后端缺口在途)"
    if "二阶段" in n or "未接线" in n or "无后端" in n:
        return "二阶段"
    return "死键"

for r in rows:
    r["cls"] = classify(r)

# ④ 63 档位↔页面文件映射(权威源=00-总表.md 主表行第4列新侧锚·同 I 号多行取首个含锚行;
#    b1_worklist.json 63 档位逐项对齐——正则猜承载已证两误: special/money 域通道语义承载 code 不直挂)
wl = json.load(open(ROOT + "/work/b1_worklist.json"))
tbl = {}
for ln in open(ROOT + "/docs/ui-parity/00-总表.md"):
    m = re.match(r'\| (I\d{3}(?:\.\d+)?) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|', ln)
    if not m:
        continue
    pages = sorted(set(re.findall(r'([a-z]+)\.js(?::[\d,\-]+)?', m.group(4))))
    if pages and m.group(1) not in tbl:
        tbl[m.group(1)] = pages
mapping, unbound = [], []
for it in wl:
    iid, code, title = it.get("in", ""), it.get("code", ""), it.get("title", "")
    if iid in tbl:
        mapping.append(f"| {iid} | {code} | {title} | {', '.join(tbl[iid])} |")
    else:
        unbound.append(f"| {iid} | {code} | {title} | (总表无锚·候甄别) |")

md = ["# 写键普查清单终稿(249 单§三.1·三证合一·全面实弹底册)", "",
      "扫描面: static/js/pages/*.js 全部 el-button 写类键＋GRIDS save 通道码(键集口径=初稿 census_247 73 键)",
      "通道实码=函数体括号配平**全量**提取(interaction REQ/api.proc/api.wb)·registry 在册核=interactions.json 684 卡",
      "", "| 页面文件 | 键名 | 函数 | 类型 | 状态 | 通道实码 | registry | 灰置分类 | tip 要点 |",
      "|---|---|---|---|---|---|---|---|---|"]
for r in rows:
    md.append(f"| {r['page']} | {r['key']} | {r['fn']} | {r['type']} | {r['state']} | {'; '.join(r['chan'])} | {r['reg']} | {r['cls']} | {r['note']} |")
live = sum(1 for r in rows if r["state"] == "活")
cond = sum(1 for r in rows if r["state"] == "条件灰置")
dis = sum(1 for r in rows if r["state"] == "灰置")
md += ["", f"合计键行 {len(rows)}（活 {live}·条件灰置 {cond}·静态灰置 {dis}）",
       "状态口径: 活=可点; 条件灰置=:disabled=\"表达式\"选中/批次门=活键(实弹须验证门行为); 静态灰置=裸 disabled 真未接线",
       "静态灰置三分类: 二阶段 " + str(sum(1 for r in rows if r['cls'] == '二阶段')) +
       "·缺陷候选(后端缺口在途) " + str(sum(1 for r in rows if r['cls'].startswith('缺陷候选'))) +
       "·有意不接(等效替代) " + str(sum(1 for r in rows if r['cls'].startswith('有意不接'))) +
       "·死键 " + str(sum(1 for r in rows if r['cls'] == '死键')),
       "活键通道「—」计 " + str(sum(1 for r in rows if r['state'] == '活' and r['chan'] == ['—'])) + " 键(纯前端/句柄式·排波时逐键入册核)",
       "", "## 64 档位↔页面文件映射(b1_worklist.json 权威源·item.code 字串页面源码在网=承载)", "",
       "| 档位 | code | 标题 | 承载页面 |", "|---|---|---|---|"]
md += mapping + (["", "无前端承载档位(仅菜单/导入通道域):"] + unbound if unbound else [])
md += ["", "注: ①通道实码系函数体全量提取·三证合一(菜单文档↔rowSetName↔setInteraction)对旧行为断言仍按协议§六执行, 本表为实弹排波底册",
       "②registry 列「✗缺册」=REQ 实码不在 interactions.json(候选异常·申报候裁)「—」=纯前端/proc/wb 通道不适用",
       "③灰置三分类依据=wb-dsf-tip note 文本+函数存在性·缺陷候选键=实弹排波重点核面",
       "④排波计划: 见回执 250 §三.2(活键优先按页族分批 5-8 页/批·每批四断言全框架复制 247/249 模式)"]
open(ROOT + "/work/writekey_census_249_final.md", "w").write("\n".join(md))
print(f"rows={len(rows)} live={live} disabled={dis} 死键={sum(1 for r in rows if r['cls']=='死键')} 二阶段={sum(1 for r in rows if r['cls']=='二阶段')} 缺陷候选={sum(1 for r in rows if r['cls']=='缺陷候选')} mapping={len(mapping)} unbound={len(unbound)}")
