#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""095 死活指认单: 判死 56+死缓 34 = 90 行业务可读清单 (68号 §二A 定谳 #1~#9 对照).
列头=序号/功能名/旧系统入口/我方判断/一句话理由/业务勾选/业务备注(过程英文名)."""
import openpyxl
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.styles import Font, PatternFill

def fam(prefix, names, label, entry, verdict, reason):
    return [[label, entry, verdict, reason, f"{prefix}.{n}"] for n in names]

F15 = ["F_CHECK_VALUE", "F_CLEAR_BLANK", "F_GET_AAA020", "F_GET_AAB301", "F_GET_AAC021",
       "F_GET_AAE019", "F_GET_AAE020", "F_GET_ACA132", "F_GET_CE28", "F_GET_COMMENTS",
       "F_GET_COUNT", "F_GET_VALUE", "F_SPLIT_STRING", "F_SPLIT_STRS", "P_INSERT_COLUMN"]
M19 = ["公积金差异说明", "公积金月垫付情况", "医保差异说明", "医保月垫付情况", "工伤月垫付情况",
       "工伤转款情况", "工伤转款情况1", "市公积金基数补缴情况", "市公积金转款情况", "市医保转款情况",
       "市工伤应缴费情况", "市工伤转款情况", "省公积金基数补缴情况", "省公积金转款情况",
       "省医保转款情况", "省医保转款情况1", "社保差异说明", "社保月垫付情况", "社保转款情况"]
WY11 = ["CHECK_ISLOWER", "CS_ZJ", "DELETE_XQ", "DEL_TC8V", "GET_AC10_CNT", "INS_TC8I_LIST",
        "INS_TC8I_LIST2", "INS_TC8Y_LIST", "RETURNS_NORMAL", "SH_TC8ILIST", "工资名册_不代发"]
HM11 = ["FN_SPLIT", "CHECK_LZ_SALARY", "COMMIT_LZ_SALARY", "CPT_RATIO", "FINANCE_SH", "GJJ_SX",
        "IST_GS", "SET_DK", "SET_DW_ZF", "SET_DW_ZF_GS", "SET_KF"]
C15 = ["FOUND_TABLE_COLUMNNAME", "F_FILL_ZERO", "F_GET_AAA005", "F_GET_FIRST_LETTER", "F_GET_GBK",
       "F_GET_IP", "F_ID2BIR", "F_ID2SEX", "F_ID_CHECK", "F_JUDGE_LEVEL", "F_NUM2YUAN", "F_QJ2BJ",
       "GET_PARAM", "PRM_CREAT_ORDERNUMBER", "P_GET_AA01"]
JS7 = ["PRC_COMPUTE_TC93", "PRC_MEASUREMENT_TOOLS_1", "PRC_MEASUREMENT_TOOLS_2",
       "PRC_MEASUREMENT_TOOLS_3", "PRC_MEASUREMENT_TOOLS_4", "PRC_MEASUREMENT_TOOLS_5",
       "PRC_MEASUREMENT_TOOLS_6"]
CK5 = ["CHECK_GJJ", "CHECK_SB", "CREATE_INNER", "CREATE_INNERA", "IMPORT_OUTTER"]
SZ4 = ["PRC_工资发放2", "PRC_批量调整公积金比例", "PRC_新增合同基数", "PRC_重新计算个税"]
PY2 = ["GetHzFullPY", "GetHzPYCAP"]

rows = []
rows += fam("F", F15, "字典/编码取值后台工具", "无独立菜单（后台工具）", "判死",
            "新系统已用码表直接显示替代，旧工具无人调用")
for m in M19:
    rows.append([f"旧版月报：{m}", "五险一金·月转款/月垫付类报表（旧版）", "判死",
                 "现用页面已由新过程承载，这批是被替代的旧版本", f"PKG_派遣保险月情况.PRC_{m}"])
rows += fam("PKG_RCPQ_WY", WY11, "代发名册/台账后台写入工具", "代发工资·名册相关旧页面（已废弃空壳）", "判死",
            "所属旧页面已废弃成空壳，整组无人调用")
rows += fam("PKG_RCPQ_HM", HM11, "劳务工资/公积金设置后台件", "劳务工资相关旧页面（已废弃）", "判死",
            "所属旧页面已废弃（数据错位死因），整组无人调用")
assert len(rows) == 56, len(rows)
rows += fam("PKG_COMMON", C15, "格式转换/身份证校验等工具函数", "无独立菜单（后台工具）", "死缓",
            "新系统已有等效实现，留作对照备查")
rows += fam("PKG_RCPQ_FZ", JS7, "险金费用计算器（旧算法）", "费用结算·计算器相关旧功能", "死缓",
            "费用结算已用新算法重算，这批留作同数据对照")
rows += fam("PKG_CHECK", CK5, "旧导入线的导入校验", "合同/人员导入相关旧功能", "死缓",
            "导入已由新引擎替代，旧校验无人调用")
rows += fam("PKG_数据转换", SZ4, "工资发放/公积金比例/个税重算（旧）", "工资·公积金相关旧功能", "死缓",
            "与已上线的工资功能重叠，留作对照")
rows += fam("PKG_GETHZPY", PY2, "姓名拼音检索（索引）", "人员查询·按拼音检索相关旧功能", "死缓",
            "需要时用新方法实现，暂不移植")
rows.append(["整批工资提交（财务包）", "工资·整批提交相关旧功能", "死缓",
             "逐笔提交已够用，整批入口无人调用", "PKG_财务.PRC_工资提交_批量"])
assert len(rows) == 90, len(rows)

wb = openpyxl.Workbook()
ws = wb.active
ws.title = "死活指认单"
ws.append(["序号", "功能名（业务词）", "旧系统入口（菜单路径）", "我方判断", "一句话理由",
           "业务勾选（还在用/确认死/不确定）", "业务备注"])
for i, r in enumerate(rows, 1):
    ws.append([i] + r)
dv = DataValidation(type="list", formula1='"还在用,确认死,不确定"', allow_blank=True,
                    prompt="勾选：还在用 / 确认死 / 不确定", promptTitle="业务勾选")
ws.add_data_validation(dv)
dv.add(f"F2:F{ws.max_row}")
for c in "ABCDEFG":
    ws.column_dimensions[c].width = {"A": 6, "B": 30, "C": 26, "D": 8, "E": 34, "F": 16, "G": 30}[c]
for cell in ws[1]:
    cell.font = Font(bold=True)
    cell.fill = PatternFill("solid", fgColor="D9D9D9")
wb.save("docs/uat/死活指认单.xlsx")
wb2 = openpyxl.load_workbook("docs/uat/死活指认单.xlsx")
ws2 = wb2.active
print("rows:", ws2.max_row - 1, "| headers:", [c.value for c in ws2[1]])
print("判死:", sum(1 for r in ws2.iter_rows(min_row=2) if r[3].value == "判死"),
      "死缓:", sum(1 for r in ws2.iter_rows(min_row=2) if r[3].value == "死缓"))
