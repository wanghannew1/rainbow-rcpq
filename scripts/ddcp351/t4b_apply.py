# -*- coding: utf-8 -*-
"""351 批 T4b: §三(a) 行内分池活头补钉(349 批「分池头两活头(外层活头补钉)」先例形):
  池③活头 5→3、池④活头 42→41(351 bracket 前置)、铁律8 活头 2＝56→2＝53(一步到位形)。
  v3 第六断言第七波依赖: (a) 行内「界面件池 N〔」==池④节头、「铁律8 节 2＝N〔」==headline。
"""
import pathlib

g = pathlib.Path("docs/ui-parity/04-gap-总清册.md")
t = g.read_text(encoding="utf-8")

def rep(old, new, tag):
    global t
    n = t.count(old)
    assert n == 1, f"{tag}: anchor count={n} (expected 1)"
    t = t.replace(old, new, 1)
    print(f"[OK] {tag}")

# B1 池③活头 5→3(351 bracket 前置)
rep("后端过程池 5〔214 验收裁准",
    "后端过程池 3〔**351 批 -2＝I007 M24/M25 已实施候验摘池＝5→3（PRC_PASS_JS 勘正＝已移植 TdFzCases.kt :385·id_pass_no 同过程定谳·回执 352）**〔214 验收裁准",
    "B1 池③活头")

# B2 池④活头 42→41(351 bracket 前置)
rep("｜界面件池 42〔**349 批 -1 实施摘池＝43→42",
    "｜界面件池 41〔**351 批 -1 判死结案摘池＝42→41＝波 D 一行强件＝I007 M23（承 181 甄别判死·probe351 W4 数据面通道活＝REQ-6fba876a registry 活查询·回执 352）**〔**349 批 -1 实施摘池＝43→42",
    "B2 池④活头")

# B3 铁律8 活头 2＝56→2＝53(一步到位形·349 一步到位先例形)
rep("铁律8 节 2＝56〔五段和=报表引擎池 6＋查询面池 1＋后端过程池 5＋界面件池 42＋铁律8 节 2＝56＝pending（**349 批",
    "铁律8 节 2＝53〔**351 批 -1 一步到位＝56→53·界面件池 42→41·池③ 5→3＝波 D「tdbd 弹窗级批」＝M23 判死结案＋M24/M25 已实施候验摘池·probe351 12/12＋ui351 8/8·回执 352**〕〔五段和=报表引擎池 6＋查询面池 1＋后端过程池 3＋界面件池 41＋铁律8 节 2＝53＝pending（**349 批",
    "B3 铁律8 活头一步到位")

g.write_text(t, encoding="utf-8")
print("== t4b_apply done: (a) 行内三活头补钉")
