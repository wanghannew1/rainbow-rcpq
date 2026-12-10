# -*- coding: utf-8 -*-
"""t4_apply361.py — 单361 T4 台账注记机械施加(355/357 先例形·每替换 count==1 断言·追加不抹零池动)
落点: 04-gap §三 I063 P3 行 cell＋I048 P3 行 cell 各追加单361 活面抽查短注。
"""
import pathlib

doc = pathlib.Path("docs/ui-parity/04-gap-总清册.md")
s = doc.read_text(encoding="utf-8")

A1 = "＋铁律8 TC40 bae_void 列改造随批＝337/345 先例形·发号抬段 seq_tc40_atc400 1e7＝净发现·probe349 12/12＋ui349 13/13·回执 350）"
B1 = ("＋铁律8 TC40 bae_void 列改造随批＝337/345 先例形·发号抬段 seq_tc40_atc400 1e7＝净发现·probe349 12/12＋ui349 13/13·回执 350"
      "＋单361 活面抽查＝iwFp 预填三件运行态双实拍：旧唯 aae036 date-only 有值·aae019/aae020 恒空（jiaq＋zhanghsh 双用户·getUserInfo 键面运行态缺·hac src aae011=undefined 第三证）vs 新三件有值 datetime 形＝差异申报候裁勿径改；QS 选人链运行态死链实锚＝「QuickSearch[tc90_2]错误: null」NPE@QuickSearchService.java:44（2201+Enter 真键盘路径 verbatim·copyFrom 带出面不可达·新检索选人＝可用重建 347 判例形·L7 tc90∩tc40=18 列·白名单外 3 列如实记·回执 20261215-362））")

A2 = "·probe353 9/9＋ui353 10/10 纯读面·回执 354**〕］"
B2 = ("·probe353 9/9＋ui353 10/10 纯读面·回执 354**〕"
      "＋单361 活面抽查＝hac report 运行态双实拍：旧 iframe src verbatim（Report-ResultAction.do?reportId=4a530736…&aae011=undefined〔getUserInfo 键面运行态缺〕）＋旧端真实报表渲染在册（「2026年2月末劳务派遣单位经营情况统计表」HTML inner_text 实拍）vs 新端 400 诚实＝通道替换面申报维持＋池① R 系候维持「旧活新缺」定谳；险金户 QS qs_aa03 同 NPE 死链（双 configId 双腿 277 课·注入 aaa030='1' 降级实拍＝非真点击如实申报·回执 20261215-362）］］")

assert s.count(A1) == 1, f"A1 count={s.count(A1)}"
s = s.replace(A1, B1)
assert s.count(A2) == 1, f"A2 count={s.count(A2)}"
s = s.replace(A2, B2)
doc.write_text(s, encoding="utf-8")
print("t4_apply361: 2 replacements applied·追加不抹零池动")
