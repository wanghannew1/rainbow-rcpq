# -*- coding: utf-8 -*-
"""t4_apply363.py — 单363 T4 04-gap 短注机械施加(零池动·追加不抹·count==1 断言)
两落点: §三 I063 P3 行 cell 尾＋I048 P3 行 cell 尾·各追加单363 全族普查短注(361 先例形)。
"""
import pathlib

DOC = pathlib.Path("docs/ui-parity/04-gap-总清册.md")
txt = DOC.read_text(encoding="utf-8")

APPLIES = [
    # (锚串·唯一, 替换后·追加不抹)
    ("·L7 tc90∩tc40=18 列·白名单外 3 列如实记·回执 20261215-362））",
     "·L7 tc90∩tc40=18 列·白名单外 3 列如实记·回执 20261215-362＋单363 全族普查＝"
     "27 configId/186 件全族死链定谳〔六腿六 configId 闭环·两形分记=可编辑形 NPE verbatim"
     "＋已选锁形双锁零请求·静态 meta readonly 键无判据力双反例在册·新侧组件级缺失＋业务面"
     "多通道替换初判·普查档 docs/ui-parity/QS-族死链普查.md·回执 20261215-364〕））"),
    ("（双 configId 双腿 277 课·注入 aaa030='1' 降级实拍＝非真点击如实申报·回执 20261215-362）］］",
     "（双 configId 双腿 277 课·注入 aaa030='1' 降级实拍＝非真点击如实申报·回执 20261215-362"
     "＋单363 全族普查定谳〔六腿闭环·两形分记·普查档 docs/ui-parity/QS-族死链普查.md·"
     "回执 20261215-364〕）］］"),
]

for old, new in APPLIES:
    n = txt.count(old)
    assert n == 1, f"锚串 count={n}≠1(禁止施加): {old[:50]}…"
    txt = txt.replace(old, new)
    print(f"applied: {old[:40]}… → 短注追加")

DOC.write_text(txt, encoding="utf-8")
print("04-gap 两落点施加完成(追加不抹·四数不动=零池动)")
