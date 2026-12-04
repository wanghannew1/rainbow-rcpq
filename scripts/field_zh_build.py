#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""字段中文名典生成器: 三源合并 → static/js/field-zh.js (WB.FIELD_ZH)
源1(最高优先): 旧仓 lemis *.datastore.xml MetaDataBean columnName→label (东软生产元数据,
            旧系统网格列头即由它渲染; 同字段多标签取多数票 — tc30_bp0x 的 abp00x
            个税报送字段族实证多数票正确). 语境标签(如续签页"新合同类别")不进全局典。
源2(次之):  PG sys_import_mapping data_to→description (导入模板中文列头)
源3(补缺):  新仓 el-table-column prop→label (仅旧典+映射都没有的字段)
另: 手工覆盖 id=行号 (hbm per-table 序列行号, 非旧义"单位编码")。
输出可复跑; 覆盖率报告: 对 query.js 各 REQ 首行键实测。
"""
import re, glob, json, subprocess, collections
from pathlib import Path

LEGACY = Path("/home/ubuntu/github/rainbowpq/src/main/resources/com/neusoft/lemis/apps")
NEW_JS = Path("/home/ubuntu/github/rainbow-rcpq/rcpq-web/src/main/resources/static/js/pages")
OUT = Path("/home/ubuntu/github/rainbow-rcpq/rcpq-web/src/main/resources/static/js/field-zh.js")

FIELD_RE = re.compile(r"^[a-z][a-z0-9_]{0,29}$")

def harvest_legacy():
    """datastore.xml 里 MetaDataBean 的 columnName/label (带出现次数)"""
    votes = collections.Counter()
    files = sorted(LEGACY.rglob("*.datastore.xml"))
    bean = re.compile(
        r'<property name="columnName" value="([^"]+)"/>\s*'
        r'<property name="dataType" value="[^"]*"/>\s*'
        r'<property name="label" value="([^"]*)"/>', re.S)
    hit_files = 0
    for f in files:
        txt = f.read_text(encoding="utf-8", errors="replace")
        pairs = bean.findall(txt)
        if pairs:
            hit_files += 1
            for col, lab in pairs:
                col, lab = col.strip(), lab.strip()
                if FIELD_RE.match(col) and lab and lab != col:
                    votes[(col, lab)] += 1
    return votes, len(files), hit_files

def harvest_new():
    """新仓 el-table-column 静态 prop→label"""
    out = {}
    tag = re.compile(r"<el-table-column\b[^>]*>", re.S)
    prop = re.compile(r'prop="([a-z][a-z0-9_]*)"')
    lab = re.compile(r'label="([^"]*)"')
    for f in sorted(NEW_JS.glob("*.js")):
        for m in tag.finditer(f.read_text(encoding="utf-8", errors="replace")):
            t = m.group(0)
            pm, lm = prop.search(t), lab.search(t)
            if pm and lm and lm.group(1).strip():
                out.setdefault(pm.group(1), lm.group(1).strip())
    return out

def harvest_import():
    """sys_import_mapping data_to→description"""
    sql = ("SELECT data_to, description FROM sys_import_mapping "
           "WHERE data_to IS NOT NULL AND description IS NOT NULL "
           "GROUP BY data_to, description")
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq",
                        "-At", "-F", "\t", "-c", sql],
                       capture_output=True, text=True,
                       env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    out = {}
    for line in r.stdout.splitlines():
        parts = line.split("\t")
        if len(parts) == 2:
            col, desc = parts[0].strip(), parts[1].strip()
            if FIELD_RE.match(col) and desc and desc != col:
                # 同字段多 description 取最常见(这里只有一组计数, 取最长者含信息最多)
                if col not in out or len(desc) > len(out[col]):
                    out[col] = desc
    return out

def main():
    votes, nfiles, nhit = harvest_legacy()
    newmap = harvest_new()
    impmap = harvest_import()

    # 旧仓同字段多标签 → 多数票; 平票取出现文件面更广的(Counter 平票序不稳定, 加二次计数)
    best = {}
    byfield = collections.defaultdict(list)
    for (col, lab), n in votes.items():
        byfield[col].append((n, lab))
    for col, lst in byfield.items():
        lst.sort(key=lambda x: (-x[0], x[1]))  # 票多优先, 同票字典序(稳定可复跑)
        best[col] = lst[0][1]

    merged = dict(best)                # 旧典多数票=忠实东软通用义(含 abp00x 个税报送字段族)
    for col, lab in impmap.items():
        merged.setdefault(col, lab)    # 导入映射次之
    for col, lab in newmap.items():    # 新仓仅补缺(语境标签如"新合同类别"不盖全局义)
        if FIELD_RE.match(col):
            merged.setdefault(col, lab)
    # 手工覆盖: 语义跨表漂移且旧多数票对我们数据是错的——两项(2026-12-04 实测裁定)
    merged["id"] = "行号"        # hbm per-table 序列行号, 非旧义"单位编码"
    merged["atc900"] = "合同号"   # 全场合同语境唯一(TC90 主键), 旧多数票"流水号"太泛

    # 报告
    only_new = sum(1 for c in newmap if c not in best)
    print(f"旧仓 datastore.xml: 扫 {nfiles} 文件, {nhit} 含 columnName/label, "
          f"字段 {len(byfield)} 个 (含多标签竞争字段 {sum(1 for l in byfield.values() if len(l) > 1)} 个)")
    print(f"新仓 el-table-column: {len(newmap)} 字段 (其中 {only_new} 个旧典没有)")
    print(f"sys_import_mapping: {len(impmap)} 字段")
    print(f"合并典: {len(merged)} 字段")

    # query.js 各 REQ 首行键覆盖率
    q = re.compile(r'q:\s*"(REQ-[^"]+)"')
    qjs = (NEW_JS / "query.js").read_text(encoding="utf-8")
    reqs = q.findall(qjs)
    cov_rows, miss_all = 0, collections.defaultdict(list)
    import urllib.request, urllib.parse
    n_ok = 0
    for req in reqs:
        try:
            with urllib.request.urlopen("http://localhost:8080/interaction/" +
                                        urllib.parse.quote(req, safe="")) as resp:
                rows = json.loads(resp.read().decode("utf-8")).get("rows") or []
        except Exception as e:
            print(f"  {req}: HTTP err {e}")
            continue
        if not rows:
            continue
        n_ok += 1
        keys = list(rows[0].keys())[:12]
        cov_rows += len(keys)
        miss = [k for k in keys if k not in merged]
        for k in miss:
            miss_all[req].append(k)
    hit = cov_rows - sum(len(v) for v in miss_all.values())
    print(f"query.js 动态列实测: {len(reqs)} REQ(有数据 {n_ok}), 覆盖 {hit}/{cov_rows} 键 "
          f"({(100 * hit // cov_rows if cov_rows else 100)}%)")
    for req, miss in miss_all.items():
        print(f"  缺: {req[:40]}… {miss}")

    # 写 JS (按字段名排序, 稳定 diff)
    items = sorted(merged.items())
    body = ",\n".join(f'  {c}: "{l}"' for c, l in items)
    js = (
        "/* 字段中文名典 (生成件: scripts/field_zh_build.py 三源合并, 勿手改)\n"
        "   源优先级: 旧仓 lemis datastore.xml MetaDataBean.label (东软生产元数据, 多数票)\n"
        "   > sys_import_mapping.description > 新仓在役 el-table-column label (仅补缺);\n"
        "   手工覆盖 id=行号。用途: 动态列表头 query.js/tax.js/yue.js 的 :label (WB.zh)\n"
        "   — 缺项回退原字段名。 */\n"
        "window.WB = window.WB || {};\n"
        "WB.FIELD_ZH = {\n" + body + "\n};\n"
        "WB.zh = (c) => WB.FIELD_ZH[c] || c;\n")
    OUT.write_text(js, encoding="utf-8")
    print(f"写出 {OUT} ({len(js)} bytes, {len(items)} 项)")

if __name__ == "__main__":
    main()
