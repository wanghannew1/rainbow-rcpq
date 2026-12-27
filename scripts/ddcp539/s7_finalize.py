#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""s7_finalize.py — 单539 底稿收口: ③列逐键回填+C8/C9 判定升格+五/六/七段追加(零刀·只动 work/ 底稿)."""
WL = "/home/ubuntu/github/rainbow-rcpq/work/ddcp539/pool105_worklist.md"

R3 = "｜新侧 R 腿宿主面全缺(probe539_ui 双端 14/14×2)｜A 实锤"

FILL_2B = {
 "1": f"旧8091 O1 7/7 id 在证(tdca_cont.jsp:138-148){R3}",
 "2": f"旧8091 O1 同上(:139){R3}",
 "3": f"旧8091 O1 同上(:143){R3}",
 "4": f"旧8091 O1 同上(:144){R3}",
 "5": f"旧8091 O1 同上 jsid_do(:146){R3}",
 "6": f"旧8091 O1 同上 jsid_undo(:147){R3}",
 "7": f"旧8091 O1 同上 jsid_knbj(:148){R3}",
 "8": "旧8091 O2 在DOM·vis=False=tab3 补缴信息页签折叠伪影非自隐(cont.js 零隐行+connect :30 活线·JSP :258 无 display:none)｜新侧 R5 全缺｜A 实锤",
 "9": "旧8091 O2 同上(:259·connect :31)｜新侧 R5 全缺｜A 实锤",
 "10": "旧8091 O2 同上(:260 jsid_print1·connect :45)｜新侧 R5 全缺｜A 实锤",
 "11": "旧8091 O2 同上(:261 jsid_knbj·connect :22)｜新侧 R5 全缺｜A 实锤",
 "12": "旧8091 O2 同上=tab4 封存信息页签折叠(:289·connect :64)｜新侧 R5 全缺｜A 实锤",
 "13": "旧8091 O2 同上=tab6 基数上下限调整页签折叠(:362·connect :32)｜新侧 R5 全缺｜A 实锤",
 "14": "8091 O6 vis=False(自隐)+新侧 report.js :573-577 disabled 占位在役｜C(占位形·候裁)维持",
 "15": "8091 O7 vis=False(自隐)+report.js :577 占位在役｜C(占位形·候裁)维持",
 "16": f"旧8091 O14 label 在证(jsid_export1 导出非居民薪金所得 tdcas:95){R3.replace('R 腿宿主面','R9 tax 面')}",
 "17": f"旧8091 O14 label 在证(jsid_export2 导出劳务报酬所得 tdcas:96)｜新侧 R9 tax 全缺｜A 实锤",
 "18": f"旧8091 O13 5/5(id_sb tdccl:100)｜新侧 R8 jishu 全缺｜A 实锤",
 "19": f"旧8091 O13(jsid_modify_current :145)｜新侧 R8 全缺｜A 实锤",
 "20": f"旧8091 O13(id_export :146)｜新侧 R8 全缺｜A 实锤",
 "21": f"旧8091 O13(jsid_export2 :147)｜新侧 R8 全缺｜A 实锤",
 "22": f"旧8091 O13(jsid_export4 :148)｜新侧 R8 全缺｜A 实锤",
 "23": f"旧8091 O12 4/4(jsid_vhd tdcq:83)｜新侧 R8 全缺｜A 实锤",
 "24": f"旧8091 O12(jsid_view :106)｜新侧 R8 全缺｜A 实锤",
 "25": f"旧8091 O12(jsid_view1 :107)｜新侧 R8 全缺｜A 实锤",
 "26": f"旧8091 O12(jsid_view2 :108)｜新侧 R8 全缺｜A 实锤",
 "27": f"旧8091 O5 tdhy 六转款汇总键 6/6(btn_tab4_print :516)｜新侧 R7 social 全缺｜A 实锤",
 "28": f"旧8091 O5(btn_tab5_print :921)｜新侧 R7 全缺｜A 实锤",
 "29": f"旧8091 O5(btn_tab6_print :1315)｜新侧 R7 全缺｜A 实锤",
 "30": f"旧8091 O5(btn_tab7_print :1802)｜新侧 R7 全缺｜A 实锤",
 "31": f"旧8091 O5(btn_tab8_print :2170)｜新侧 R7 全缺｜A 实锤",
 "32": f"旧8091 O5(btn_tab11_print :2644)｜新侧 R7 全缺｜A 实锤",
 "33": f"旧8091 O5 btn_view1 tab 懒加载 DOM 不可及(源 tdhy :2585 静态锚·如实申报)｜新侧 R7 全缺｜A 实锤",
 "34": f"旧8091 tdhy toolbar export(:2581)｜新侧 R7 social「报盘导出」异键 LIVE(:37/:78/:94)＝防虚增判维持·网格导出本键零命中｜A 实锤",
 "35": f"旧8091 O18 jsid_export label 转款汇总(tcaz:90)在页｜新侧 R9 yue 全缺｜A 实锤",
 "36": f"旧8091 O18 在页·tbar=False(export 属性形差异 export=\"{{defaultType:'client'}}\" :88·id 断言替代)｜新侧 R9 全缺｜A 实锤",
 "37": f"旧8091 O17 grid_1 在页·tbar=False(toolbar export 未检得·16 册 :79 ①锚维持·信息项如实申报)｜新侧 R9 insure 全缺｜A 实锤",
 "38": f"旧8091 O15 jsid_gzmx(tdix:103)｜新侧 R9 salary 全缺｜A 实锤",
 "39": f"旧8091 O11 tdcc btn_del label 删除(tdcc:110)+tdcd 无删除钮｜新侧 R8 jishu 删除精确文本活钮=[]｜A 实锤",
}

FILL_2C = {
 "C1": "旧8091 O20/O21 七键 7/7+label 7/7·btn_reset vis=True(tccb:100 活键)｜新侧 R4 b 叶全缺｜A 实锤",
 "C2": "旧8091 O20 jsid_export vis=True(:119 活键)｜新侧 R4 全缺｜A 实锤",
 "C3": "旧8091 O20 jsid_export1 vis=True(:122)｜新侧 R4 全缺｜A 实锤",
 "C4": "旧8091 O20 jsid_export2 vis=True(:123)｜新侧 R4 全缺｜A 实锤",
 "C5": "旧8091 O20 jsid_do 已申报 vis=True(:125·atc9w2 '1' REQ-49dcd4f7)｜新侧 R4 全缺｜A 实锤",
 "C6": "旧8091 O20 jsid_undo vis=True(:126)｜新侧 R4 全缺｜A 实锤",
 "C7": "旧8091 O20 btn_reset1 在DOM vis=False=tab2 历史异议信息页签折叠(:171∈tab2 :132起·tdcb_cont.js :42-45 隐表不含)｜新侧 R4 全缺｜A 实锤",
 "C8": "旧8091 O2 vis=False+tdcae_cont.js :26 jsid_modify domNode.style.display=none＝自隐双证齐(升格)｜新侧 R5 全缺｜C(自隐双证·候裁)",
 "C9": "旧8091 O2 vis=False+tdcae_cont.js :25 jsid_import display:none＝自隐双证齐(升格)｜新侧 R5 全缺｜C(自隐双证·候裁)",
 "C10": "旧8091 O2 jsid_commit vis=True 旧活键(:129)｜新侧 R5 全缺(report 页同名 disabled 占位=异面挂账键 :568-570)｜A 实锤",
 "C11": "旧8091 O2 btn_gycx vis=True 旧活键(:130)｜新侧 R5 全缺｜A 实锤",
 "C12": "旧8091 O2 jsid_commit1 在DOM vis=False=tab5 异议信息页签折叠(:315∈tab5 :294起·cont.js 零隐行+connect :38 活线)｜新侧 R5 全缺｜A 实锤",
 "C13": "旧8091 O3 jsid_close 在DOM(knbj 弹窗)｜新侧 hz.js 零活键｜A 实锤",
 "C14": "8091 弹窗 toolbar export 属性 dojo 解析后不可及(信息项)·484 裁④ tdcae_dialog_knbj.jsp:76 静态锚｜新侧零活键｜A 实锤",
 "C15": "旧8091 inv jsid_in 转入(tdca:212) 在DOM vis=False=页签折叠(tdca_cont.js :46-50 隐表不含·connect 活线在 cont.js)｜新侧 R3 a 叶全缺｜A 实锤",
 "C16": "旧8091 O16 5 形 label 在DOM(解除证明书)｜新侧 R9 emplq 全缺｜A 实锤",
 "C17": "旧8091 O16(生活补助)｜新侧 R9 全缺｜A 实锤",
 "C18": "旧8091 O16(失业登记)｜新侧 R9 全缺｜A 实锤",
 "C19": "旧8091 O16(转出户口)｜新侧 R9 全缺｜A 实锤",
 "C20": "旧8091 O16(转出档案)｜新侧 R9 全缺｜A 实锤",
 "C21": "旧8091 O17 jsid_modify widget 在页(widgets样在证)｜新侧 R9 insure 全缺｜A 实锤",
 "C22": "旧8091 O19 附件管理形在DOM(tdaa)｜新侧 R9 unitagr 全缺｜A 实锤",
 "C23": "旧8091 inv jsid_create 生成报减名单(tdcag:86) vis=True 旧活键｜新侧 report/ag 叶盘点零命中(②全树零命中+活钮清单 log)｜A 实锤",
 "C24": "旧8091 inv jsid_create(tdcbo:90) vis=True 旧活键｜新侧 report/bo 叶同上｜A 实锤",
 "C25": "旧8091 inv btn_do 处理(tdhy:1737) 在DOM vis=False=页签折叠(tdhy_cont.js 零显隐行)｜新侧 R7 全缺｜A 实锤",
 "C26": "旧8091 inv btn_undo 取消处理(:1738) 同上｜新侧 R7 全缺｜A 实锤",
 "C27": "旧8091 inv btn_tab11_print1 基数调整转款(:2645) 同上｜新侧 R7 全缺｜A 实锤",
 "C28": "旧8091 O4 tdhm 14/14 id 在证(:226-317·逐键 id 见①列)｜新侧 R6 query 全缺｜A 实锤",
}
for k in [f"C{i}" for i in range(29, 42)]:
    FILL_2C.setdefault(k, "旧8091 O4 tdhm 14/14 id 在证(:226-317·逐键 id 见①列)｜新侧 R6 query 全缺｜A 实锤")

FILL_S = {
 "S3": "8091 O8 btn_gycx DOM在+vis=False 复验在证(486 族)",
 "S4": "8091 O9 同上复验在证",
 "S5": "8091 O10 jsid_print DOM在+vis=False 复验在证",
}

lines = open(WL, encoding="utf-8").read().splitlines()
out = []
sec = ""
for ln in lines:
    if ln.startswith("## "):
        sec = ln
    s = ln.strip()
    if s.startswith("|") and not s.startswith("|--") and not s.startswith("| #") and "---" not in s:
        cells = [c.strip() for c in s.split("|")[1:-1]]
        rid = cells[0] if cells else ""
        if sec.startswith("## 一、") and rid in FILL_2B and len(cells) == 7 and cells[5] == "":
            cells[5] = FILL_2B[rid]
            ln = "| " + " | ".join(cells) + " |"
        elif sec.startswith("## 二、") and rid in FILL_2C and len(cells) == 7 and cells[5] == "":
            cells[5] = FILL_2C[rid]
            if rid in ("C8", "C9"):
                cells[6] = "C（自隐双证·候裁）"
            ln = "| " + " | ".join(cells) + " |"
        elif sec.startswith("## 三、") and rid in FILL_S and len(cells) == 6 and cells[4] == "":
            cells[4] = FILL_S[rid]
            ln = "| " + " | ".join(cells) + " |"
    out.append(ln)

APPEND = """
## 五、③运行态抽验总账（三腿+补拍腿·罐 0c7ced7c 双端·8091 老侧）

- 腿清单: ①新侧 N 腿 probe539_ui.py 双端 14/14×2（local 18080+.70 18080·罐 0c7ced7c·R1-R9 断言+3 截图 shots/539_run_{local,70}_{a,ax,be}.png）②老侧 O 腿 8091 20 页 20/20（L 登录 357 形+O1-O19）③补拍腿 probe539_ui2.py tdcb 3/3（O20/O21·20 页清单漏 tdcb 之闭账）④零成本核证=probe539_ui_run_8091.json inv 已含 tdcag/tdcbo/tdca/tdhy 全量 widget 表（C15/C23/C24/C25/C26/C27 六键取数·未重跑浏览器）。
- **辨析定谳（勿硬判纪律·静态源亲读）**: O 腿所见 vis=False 三组成因分谳——
  - **页签折叠伪影组（旧端活键·非自隐非流程态）**: tdck #8-#11(tab3 补缴信息)/#12(tab4 封存)/#13(tab6 基数)/C12(tab5 异议信息)＝tdcae_cont.jsp :37-338 tab1-6 结构·六键挂非默认页签·tdcae_cont.js 唯 :25 jsid_import+:26 jsid_modify 两键 display:none（+:58 btn_gy+:65 jsid_check 票外）·六键零显隐逻辑且 dojo.connect 活线 :22/:30/:31/:32/:38/:45/:64 全在；C15 转入＝tdca_cont.js :46-50 隐表不含；C25/C26/C27＝tdhy_cont.js 零显隐行；C7 重置＝tdcb btn_reset1 :171∈tab2 历史异议信息(:132 起)·tdcb_cont.js :42-45 隐表不含。→ **tdck 面 2b 六票+C12 维持 A 类真缺·旧端活键实锤加强**（①JSP 锚+③connect 活线+运行态 DOM 在）。
  - **自隐双证组（静态 display:none+运行态 vis=False）**: C8 修改＝tdcae_cont.js :26＋O2 vis=False；C9 批量修改＝:25＋O2——**两票升格 C 类候选**（自隐观察族·484 裁②③ tdck 观察票先例形·候 f9 判后动账）。
  - **vis=True 活键组**: C1-C6（tdcb 补拍 O20）+C10 确认可报盘+C11 过月撤销（tdcae）+C23/C24（tdcag/tdcbo jsid_create 生成报减名单）+O1 tdca 7+O4 tdhm 14+O5 tdhy 6+O12 tdcq 4+O13 tdcl 5+O14 tdcas 2+O15 tdix+O16 tdbo 5+O19 tdaa。
  - **信息项**: 自隐族跨面普遍（tdca :46-50 五键·tdcb :42-45 四键·tdcae :24-26/:58/:65——均非池票）＝旧端成建 display:none 工程习惯·佐证自隐观察族判定形；池票内自隐唯 C8/C9 两枚。
- 探针三课（8091 恒行候收编）: ①Unieap cont 页 frameset＝全 pg.frames 扫（486 恒行再证）②dojo 解析后 jsid 存活于 widgetid 属性＝主采集·原生 button 无 widgetid 须 wids∪btns 并集③toolbar 自定义标签解析后属性不可及（export 属性断言降级 id 断言+静态锚）。

## 六、④三分态分类+使用度分层终表（追加令 2026-12-27 兑现）

- **追加令依据**: 用户 2026-12-27 裁定「旧系统是改造来的，不是所有功能都给人力公司用」——「旧系统有≠必须补」升后续所有实施批立单原则（00 册 f9 落笔）。核心链=派遣员工五险一金/工资/合同/费用结算四域；边缘=源系统残留推断（注明推断依据·**不判缺陷·挂起候用户逐件确认**）。
- **分类总账: census 80 票＝A 核心 65＋A 边缘存疑 11＋C 候裁 4；B=0**（出池勘误经 K2 定谳全入闭账·本单零 B 候判）。
- 菜单组证据锚（legacy-menu.js 新工作台菜单·根=人才派遣管理）: tdca/tdcb/tdck/tdcaz=员工异动/补退费管理(:384-417)·tdaa=单位协议管理(:13-16)·tdbo/tdbr=员工管理(:311-314/:354-357)·tdhm=统计查询(:1704-1710)·tdix=事项管理(:2094-2097)·tax 族=员工异动/补退费管理(:968-1016)。

| 票号 | 键 | 归属域 | 使用度 | 推断依据 |
|---|---|---|---|---|
| #1-#7(7键) | tdca 导出新参保/导出续保/增员申报表/新系统增员报盘/已申报/未申报/跨年补缴名单 | 五险一金·报增 | 核心 | 菜单组员工异动/补退费管理(:384-387)+月度节拍报增链(e2e_business 申报链覆盖) |
| #8-#13(6键) | tdck 导出省/市补缴·情况说明·跨年补缴名单·查看启封名单·导出基数申报 | 五险一金·回盘 | 核心 | 同上(:414-417)+报盘回盘月度链 |
| #14 S1 | tdcax 批量修改 | 省医保报增 | C 候裁 | 域核心但旧端自隐(485 裁③)无使用史·不排批 |
| #15 S2 | tdcbe 撤销过月 | 省医保报减 | C 候裁 | 同上·不排批 |
| C8 | tdck 修改 | 社保异动回盘 | C 候裁 | 域核心但自隐双证齐(tdcae_cont.js :26)无使用史·本单新证·不排批 |
| C9 | tdck 批量修改 | 同上 | C 候裁 | :25 自隐双证·本单新证·不排批 |
| #16 | 导出非居民薪金所得 | 税务报盘 | 边缘(存疑) | 税目适用非居民(外籍)员工·派遣月度节拍无此环节·菜单组税务族(:968-1016)＝源系统残留推断 |
| #17 | 导出劳务报酬所得 | 税务报盘 | 边缘(存疑) | 劳务报酬税目适用劳务用工(非派遣)＝残留推断 |
| #18-#23(6键) | imp 导入失败查询/本年度基数维护/按社保单位导出基数调整名册/社保缴费基数/医保缴费基数+hd 四查看名单族见 #24-#26 | 工资·五险一金基数 | 核心 | 菜单组(:1133-1136 导入族)+基数月度链 |
| #24-#26 | hd 查看基数确认/超出上下限/未申报基数名单 | 五险一金基数确认 | 核心 | 基数确认节拍 |
| #27 | 查看未生效名单(hd 第4键) | 同上 | 核心 | 同上 |
| #28-#33(6键) | social 转款汇总表 tab4/5/6/7/8/11 | 费用结算·转款 | 核心 | 转款月度链 |
| #34 | social 网格导出 | 同上 | 核心 | 同上 |
| #35-#36 | tdcaz 垫付汇总表/网格导出 | 费用结算·月转款 | 核心 | 员工异动/补退费管理(:429-432) |
| #37 | tdbr 网格导出 | 五险一金·跨年补收基数 | 核心 | 员工管理(:354-357) |
| #38 | tdix 工资明细 | 工资 | 核心 | 事项管理(:2094-2097) |
| #39 | sx 删除(公积金基数上下限审核) | 五险一金基数 | 核心 | 29 册⑤表 :49 |
| C1-C7(7键) | tdcb 清空条件/导出/减员申报表/新系统减员报盘/已申报/未申报/重置 | 五险一金·报减 | 核心 | 员工异动/补退费管理(:399-402)+报减月度链 |
| C10-C12(3键) | tdck 确认可报盘/过月撤销/确认提交 | 五险一金·回盘状态机 | 核心 | 报盘确认链 |
| C13-C14(2键) | tdck knbj 关闭/网格导出(弹窗通路) | 同上 | 核心 | 弹窗通路票(C14 非官方 14 内) |
| C15 | tdca 转入 | 五险一金·报增流程 | 核心 | 转入流程键 |
| C16-C18(3键) | tdbo 打印解除证明书/生活补助表/失业登记证明书 | 合同·终止 | 核心 | 合同终止流程产出·员工管理(:311-314) |
| C19 | tdbo 转出户口 | 合同终止配套 | 边缘(存疑) | 户口迁移属人才中心存档业务＝残留推断·勿硬判 |
| C20 | tdbo 转出档案 | 同上 | 边缘(存疑) | 档案转出同上 |
| C21 | tdbr 修改弹窗 | 五险一金 | 核心 | 员工管理 |
| C22 | tdaa 附件管理 | 合同·单位协议 | 核心 | 单位协议管理(:13-16) |
| C23-C24(2键) | tdcag/tdcbo 生成报减名单 | 五险一金·报减 | 核心 | 公积金/省工伤报减链 |
| C25-C27(3键) | social 处理/取消处理/基数调整转款 | 费用结算 | 核心 | 转款处理链 |
| C28 | tdhm 终止记录查看 | 合同·终止 | 核心 | 统计查询(:1704-1710) |
| C29 | tdhm 应届生档案人员查询 | 档案 | 边缘(存疑) | 应届生接收/存档属就业服务＝残留推断 |
| C30 | tdhm 委托档案人员查询 | 档案 | 边缘(存疑) | 委托存档业务同上 |
| C31-C32(2键) | tdhm 历史合同信息/合同签订记录 | 合同 | 核心 | 合同查询链 |
| C33 | tdhm 历史险金查询 | 五险一金 | 核心 | 险金查询链 |
| C34 | tdhm 结算单元信息 | 费用结算 | 核心 | 结算单元=费用结算组织单元 |
| C35 | tdhm 折子信息 | 工资·发放账号 | 核心 | 工资发放银行折 |
| C36 | tdhm 档案信息 | 档案 | 边缘(存疑) | 档案域＝残留推断 |
| C37 | tdhm 户口信息 | 户口 | 边缘(存疑) | 户口域同 C19 |
| C38 | tdhm 费用结算信息 | 费用结算 | 核心 | 结算查询链 |
| C39 | tdhm 大学生就业协议信息 | 就业服务 | 边缘(存疑) | 大学生就业协议属就业服务＝残留推断 |
| C40 | tdhm 用工备案增员报盘 | 用工备案 | 边缘(存疑) | 政府劳动部门备案·独立备案链非四域月度节拍·但派遣合规或需要·勿硬判 |
| C41 | tdhm 用工备案减员报盘 | 用工备案 | 边缘(存疑) | 同上 |

## 七、⑤分批实施建议（核心优先·边缘挂起·每键涉写腿级·罐换装最省排向）

**排批原则（追加令兑现）**: 核心链优先；边缘 11 键**不判缺陷不排批**＝挂起段候用户逐件确认后另行立批；C 候裁 4 键自隐/占位观察族不排批；全读腿 tranche 先行（罐换装最省·风险最低）·写腿 tranche 靠后。

| 批 | 票号(逐票) | 键数 | 涉写腿级 |
|---|---|---|---|
| T1 tdck 2b | #8 #9 #10 #11 #12 #13 | 6 | 全读 |
| T2 social 转款汇总 | #28 #29 #30 #31 #32 #33 #34 | 7 | 全读 |
| T3 杂项读腿 | #35 #36 #37 #38 C16 C17 C18 | 7 | 全读 |
| T4 杂项读腿二 | C21 C22 | 2 | 全读 |
| T5 tdhm 核心查询 | C28 C31 C32 C33 C34 C35 C38 | 7 | 全读 |
| T6 tdca 报增 | #1 #2 #3 #4 #5 #6 #7 | 7 | 5读+2状态写(#5/#6) |
| T7 tdcb 报减 | C1 C2 C3 C4 C5 C6 C7 | 7 | 5读+2状态写(C5/C6) |
| T8 jishu 基数域 | #18 #19 #20 #21 #22 #23 #24 #25 #26 #27 #39 | 11 | 9读+基数维护写(#19)+删除写(#39) |
| T9 tdck 2c 状态机 | C10 C11 C12 C13 C14 | 5 | 3写+1前端(C13)+1读(C14) |
| T10 流程写腿 | C15 C23 C24 C25 C26 C27 | 6 | 全写 |
| 挂起·边缘 | #16 #17 C19 C20 C29 C30 C36 C37 C39 C40 C41 | 11 | 候用户逐件确认 |
| 挂起·C 候裁 | #14 #15 C8 C9 | 4 | 候 f9 判后动账 |

- 终核: 6+7+7+2+7+7+7+11+5+6=**65 核心键**＋边缘 11＋C 候裁 4＝**80 ✓**（每票恰归一段·零重复零遗漏）。
- 每键涉写腿级总账: 全读 44·状态写 4(#5/#6/C5/C6)·行编辑写 1(#19)·删除写 1(#39)·状态机写 3(C10/C11/C12)·流程写 6(C15/C23/C24/C25/C26/C27)·前端零写 1(C13)·待实施批考据细粒度=导出模板对齐类（读腿内）。
"""

out.append(APPEND)
open(WL, "w", encoding="utf-8").write("\n".join(out) + "\n")
print("-- ③列回填+五六七段追加毕")
