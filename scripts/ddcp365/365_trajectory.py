# -*- coding: utf-8 -*-
"""365 trajectory 四数锚双实拍(363 形·零池动 mini 勘注批): PRE=git show dd5e725(363 批已提交态·开工 HEAD)
POST=working tree·本批纯文档勘注(QS-族死链普查.md 勘B 勘注+seq_lineage363.sh 参数化)零触碰 04-gap
=PRE==POST 四数恒(判例形预书 158/51/107/39强2)+04-gap md5 双等。
附 ledger 链: pre=md5(HEAD=dd5e725 版) 期望==363 批 .post=55b5faf9(链不断)·post(working)=md5(现).
用法: python3 scripts/ddcp365/365_trajectory.py [committed POST 提交后复跑=双等复核]
"""
import re, subprocess, sys, hashlib, pathlib, datetime

def doc_at(ref):
    r = subprocess.run(["git", "show", f"{ref}:docs/ui-parity/04-gap-总清册.md"],
                       capture_output=True, text=True, check=True)
    return r.stdout

def four(doc):
    headline = re.search(r"## 四 分池排波（a 类 (\d+) pending 行）", doc).group(1)
    pools = dict()
    on = False
    for l in doc.splitlines():
        if re.match(r"^## 四 ", l): on = True; continue
        if on and re.match(r"^## 五 ", l): break
        if on:
            m = re.match(r"^### (池[①-④][^（]*)（(?:A45 批扩围，)?(\d+) 行", l)
            if m: pools[m.group(1).split()[0]] = int(m.group(2))
    m = re.search(r"强 (\d+)＋弱 (\d+)＋未标 (\d+)＝(\d+) 行", doc)
    arow = next(l for l in doc.splitlines() if l.startswith("| (a) 待补"))
    mig = re.search(r"＝pending (\d+→\d+)·已实施 (\d+→\d+)", arow)
    return (int(re.search(r"\| \(a\) 待补 \| \*\*(\d+)\*\*", arow).group(1)), headline,
            pools.get("池③"), pools.get("池④"), m.group(1), mig.group(1), mig.group(2))

now = f"{datetime.datetime.now():%F %T}"
pre_doc = doc_at("dd5e725")
post_doc = pathlib.Path("docs/ui-parity/04-gap-总清册.md").read_text(encoding="utf-8")
fa, fb = four(pre_doc), four(post_doc)
print(f"== 365 trajectory 四数锚双实拍 {now}")
print(f"== PRE(HEAD=dd5e725·363 批已提交态)\n[PRE] (a)={fa[0]} headline_pending={fa[1]} 池③={fa[2]} 池④={fa[3]} 强={fa[4]} arow迁移串=pending {fa[5]}·已实施 {fa[6]}")
print(f"== POST(working·365 批勘注后·零池动不动 04-gap)\n[POST] (a)={fb[0]} headline_pending={fb[1]} 池③={fb[2]} 池④={fb[3]} 强={fb[4]} arow迁移串=pending {fb[5]}·已实施 {fb[6]}")
assert fa == (158, "51", 3, 39, "2", "52→51", "106→107"), f"PRE 锚不符 363 落地判例形: {fa}"
assert fb == fa, f"POST 零池动违恒(判例形预书 PRE==POST): {fb}"
md5_pre = hashlib.md5(pre_doc.encode()).hexdigest()
md5_post = hashlib.md5(post_doc.encode()).hexdigest()
head_sha = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
mode = sys.argv[1] if len(sys.argv) > 1 else "pre"
print(f"\n== ledger 链")
print(f"pre(git show dd5e725 md5)={md5_pre} 期望==363 批 .post=55b5faf9578e1f20ee1fd589e6e67f0c(链不断·{'双等 PASS' if md5_pre == '55b5faf9578e1f20ee1fd589e6e67f0c' else '断链 FAIL'})")
assert md5_pre == "55b5faf9578e1f20ee1fd589e6e67f0c", "ledger 链断!"
print(f"post(working)={md5_post}")
print(f"HEAD(开工实拍)={head_sha}")
if mode == "committed":
    post_head = hashlib.md5(doc_at("HEAD").encode()).hexdigest()
    ok = post_head == md5_post
    print(f".post(committed HEAD={head_sha[:7]})={post_head} 双等复核 {'PASS' if ok else 'FAIL'} {now}")
    assert ok, "committed 后 .post 双等复核 FAIL"
print("== trajectory 四数锚双实拍 PASS")
