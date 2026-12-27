#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cmp542.py — 单542 CMP 归一化对拍(新侧 report-pilot 产物 vs 旧侧 8091 M22 基准四产物)。

归一化: 剥 script/style/head 注释/HTML 标签→文本 token 序(空白折叠)·数值 token 去尾零
(normVal 同形·5000.00≡5000)·全角空格折叠。逐对拍 diff 统计+前 20 差异样本。
用法: python3 cmp542.py <NEW_BASE>   # 直拍新侧四产物再对拍 work/ddcp542/m22_*.html 基准
"""
import re, sys, urllib.request

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:18080"
WORK = "/home/ubuntu/github/rainbow-rcpq/work/ddcp542"
PAIRS = [
    ("m22_ce_ydfqk.html",   f"/wb/report-pilot/static?reportId=38377d9d-ba4e-492e-be7b-629a296ae34f&aaa030=1&aae002=202604&ttype=11", "#35 垫付汇总表"),
    ("m22_bo_89d166e1.html", f"/wb/report-pilot/static?reportId=89d166e1-dca9-4b70-b56d-72079aa1d1d5&zzid=99503", "C16 解除证明书"),
    ("m22_bo_2ce3db7c.html", f"/wb/report-pilot/static?reportId=2ce3db7c-77ba-4208-abec-08a3c4d37bc3&atc900=40775", "C17 生活补助表"),
    ("m22_bo_9e445be4.html", f"/wb/report-pilot/static?reportId=9e445be4-bc87-499c-9462-e4d09541f874&atc900=40775", "C18 失业登记证明书"),
]

def tokens(html):
    s = re.sub(r"<script[\s\S]*?</script>", " ", html, flags=re.I)
    s = re.sub(r"<style[\s\S]*?</style>", " ", s, flags=re.I)
    s = re.sub(r"<head[\s\S]*?</head>", " ", s, flags=re.I)
    s = re.sub(r"<!--[\s\S]*?-->", " ", s)
    s = re.sub(r"<[^>]+>", "\n", s)  # 标签→换行(单元格边界)
    s = s.replace(" ", " ").replace("　", " ")
    toks = []
    for ln in s.split("\n"):
        for t in ln.split():
            if re.fullmatch(r"-?\d+(\.\d+)?", t):  # 数值去尾零
                f = t.rstrip("0").rstrip(".") if "." in t else t
                f = "0" if f in ("", "-") else f
                toks.append("=" + f)
            elif t:
                toks.append(t)
    return toks

def main():
    for old_name, url, name in PAIRS:
        old = open(f"{WORK}/{old_name}", encoding="utf-8", errors="replace").read()
        with urllib.request.urlopen(BASE + url, timeout=90) as r:
            new = r.read().decode("utf-8", errors="replace")
        ot, nt = tokens(old), tokens(new)
        # 多重集对拍(序=次要·541 形): 差集计数
        from collections import Counter
        oc, nc = Counter(ot), Counter(nt)
        miss = oc - nc  # 旧有新无
        extra = nc - oc  # 新有旧无
        tot = max(1, sum(oc.values()))
        same_ratio = 1 - (sum(miss.values()) + sum(extra.values())) / (sum(oc.values()) + sum(nc.values())) * 1.0
        print(f"== {name} [{old_name}] 旧tok={sum(oc.values())} 新tok={sum(nc.values())} "
              f"旧有新无={sum(miss.values())}({sum(miss.values())*100//tot}%) 新有旧无={sum(extra.values())} 相似度={same_ratio:.4f}")
        m = list(miss.items())[:20]
        e = list(extra.items())[:20]
        if m: print("   旧有新无 样本:", m)
        if e: print("   新有旧无 样本:", e)
    print("==== CMP542 DONE ====")

if __name__ == "__main__":
    main()
