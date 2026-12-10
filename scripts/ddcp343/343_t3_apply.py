# -*- coding: utf-8 -*-
"""343 批 T3 册面随动(单 343: 池④强件剩余选单甄别批·静态考据·不占池行·四数恒):
  04-gap-总清册.md ×1: §四「建议批次」行尾 append 343 甄别结论 bracket(0 动·勿删史·指针=work/ddcp343 建档)
严格 count==1 断言·任一失配即 ABORT 不落盘。
"""
import pathlib, sys

GAP = pathlib.Path("docs/ui-parity/04-gap-总清册.md")

OLD = "〔**321 批勘正随记＝M20 已摘池**（179 修正波全链已在码·勘正摘池·回执 322·余 tdbd 批＝M23 与池③ M24/M25 维持·史文「M20/M23」勿删史）〕"
N343 = "〔**343 批甄别随记＝池④强 10 剩余五栏建档完**（静态考据批·不占池行·四数恒·产品面零改动·回执 344）＝**可即开四波**＝波 A「az 档案域批」I068 P3-1/P3-2＋I067 P3〔铁律8 ac01 列改造随批＝337 先例形·信封打印 LODOP 子腿拆挂〕→波 B I065 P3〔PRC_单位树维护 已在册〕→波 C I063 P3〔铁律8 TC40 列改造候查〕→波 D I007 M23〔＋池③ M24/M25 同窗族·**PRC_PASS_JS 已移植勘正**＝单面背景陈旧面·TdFzCases.kt :385 实锚〕；**候联动两件**＝I048 P3〔池① R2 报表模板批·proc 已注册＋report-pilot 已备＝12册 陈旧面翻案〕＋I122 P6〔TC06 宿主面批前置·净③=旧侧删除已逻辑删＝铁律8 需求无〕；**候挂账两件**＝I065 P4〔SYS_FILE 文件基建前置〕＋I037 P3〔PRC_删除结算单元 网关未注册＝过程移植二阶段·铁律1 前置〕——建档表+亲读实录+建议序全文＝work/ddcp343/343_strong10_screening.md（343_kanA_strong10.log 亲读实录·registry/live /proc/sync 实测三证）〕"

txt = GAP.read_text(encoding="utf-8")
n = txt.count(OLD)
if n != 1:
    print(f"ABORT: old count={n} (预期 1)")
    sys.exit(1)
txt = txt.replace(OLD, OLD + N343)
GAP.write_text(txt, encoding="utf-8")
print("OK 04-gap 建议批次行 343 甄别 bracket append")
print("== 343_t3_apply DONE (1 edit)")
