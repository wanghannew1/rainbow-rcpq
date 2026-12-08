#!/usr/bin/env python3
# census_247 — 组5 写键普查清单初稿生成器
# 扫 static/js/pages/*.js 全部 el-button：@click 函数 / disabled 灰置 / wb-dsf-tip btn 名
# 分类: 增|改|删|审|导|提交|取消|导入|其他写 —— 活键/灰置两态
# 输出: work/writekey_census_247.md (初稿·指导方审)
import re, glob, json

PAGES = sorted(glob.glob("rcpq-web/src/main/resources/static/js/pages/*.js"))
WRITE_TXT = {"新增": "增", "保存": "改", "保存变更": "改", "删除": "删", "审核": "审", "审核通过": "审",
             "审核驳回": "审", "导出": "导", "导出列表": "导", "提交": "提交", "提交审核": "提交",
             "取消": "取消", "作废": "取消", "导入": "导入", "确认": "其他写", "结算确认": "其他写",
             "暂存": "改", "停用": "取消", "启用": "其他写"}
BTN_RE = re.compile(r'<el-button([^>]*)>([^<]{0,40})</el-button>')
TIP_RE = re.compile(r'btn="([^"]{1,20})"')
REQ_RE = re.compile(r'REQ-[A-Za-z0-9_-]{4,60}')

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
        fm = re.search(r'@click="([A-Za-z_][\w]*)\(', attrs)
        if fm:
            fn = fm.group(1)
        disabled = "disabled" in attrs
        if typ is None and fn and re.match(r'(load|query|search|pick|clear|reset|cond|adv|saveCols|onTab)', fn):
            continue  # 读/过滤/视图键跳过
        if typ is None and fn is None:
            continue  # 纯展示/页签切换类跳过
        typ = typ or ("写?" if fn else "—")
        # 通道: 函数体内的第一个 REQ(简查: 函数名往后 800 字内)
        req = None
        if fn:
            fm2 = re.search(r'async function ' + fn + r'\([^)]*\)\s*\{(.{0,900}?)\n  \}', src, re.S)
            if fm2:
                rm = REQ_RE.search(fm2.group(1))
                if rm:
                    req = rm.group(0)
        rows.append({"page": name, "key": txt, "fn": fn or "—", "type": typ,
                     "state": "灰置" if disabled else "活", "req": req or "—"})
    # GRIDS 族 save 通道(对象字面量 save: "REQ-...")
    for gm in re.finditer(r'save: "(REQ-[^"]+)"', src):
        rows.append({"page": name, "key": "(GRIDS save 通道)", "fn": "saveG", "type": "改",
                     "state": "活", "req": gm.group(1)})

# 汇总 markdown
md = ["# 写键普查清单初稿(247 单组5·指导方审)", "",
      "扫描面: static/js/pages/*.js 全部 el-button 写类键＋GRIDS save 通道码", "",
      "| 页面文件 | 键名 | 函数 | 类型 | 状态 | 通道 REQ(函数体首现·线索级) |",
      "|---|---|---|---|---|---|"]
for r in rows:
    md.append(f"| {r['page']} | {r['key']} | {r['fn']} | {r['type']} | {r['state']} | {r['req']} |")
md += ["", f"合计键行 {len(rows)}（活 {sum(1 for r in rows if r['state']=='活')}·灰置 {sum(1 for r in rows if r['state']=='灰置')}）",
       "", "注: ①函数体 REQ 系正则首现=线索级·终稿须逐键核(三证合一铁规适用)",
       "②64 档位↔页面文件映射终稿待补(00-总表/00b 现有映射手工对齐)",
       "③disabled 键=未接线申报面(approval 删除族/导出族/导入族)"]
open("work/writekey_census_247.md", "w").write("\n".join(md))
print(f"rows={len(rows)} live={sum(1 for r in rows if r['state']=='活')} disabled={sum(1 for r in rows if r['state']=='灰置')}")
for r in rows[:5]:
    print(r)
