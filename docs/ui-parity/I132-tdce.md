# I132-tdce 保险月垫付情况 — 全键级册（B1 第 19 份）

> 页身份：人才派遣管理→员工异动/补退费管理→保险月垫付情况｜旧页 `td/c/e/tdce_cont.jsp`（js 159 行）
> 判定：**已接**（yue.js 月垫付块 W4d-3〔宿主＝index.html:93「月转款对账」页签〕：生成腿 PRC_月垫付情况 三参同款直调＋TJ0Z 读侧 /wb/yue/df 通路替换；11册链 A8「一致(通路替换)」＋12册 :228 在册）×**真缺口＝垫付汇总表打印窗（reportId 报表引擎·发现7）**
> worklist 顺位第 15 位｜n=3：R246/R260/R261（核销见 §七：三行亲验保留）

## 一、三证合一

| 证 | 实文 |
|---|---|
| ①旧菜单树/角色清单 | 一期《00-总览.md》:63（#53 保险月垫付情况｜td/c/e/tdce_cont.jsp｜08-异议与其他组）；一期《08-异议与其他组.md》:67-75 §10（**含文档误记**：「垫付汇总表｜PKG_财务.PRC_工资提交_批量✅（批量提交工资）」——实为 doPrint 报表窗 reportId，误记来源＝死代码 doCom/doCancel 同 proc 混挂；11册表行10「文档误记勘正=发现2」在案）；11册链 A 表行8（A8）＋12册 :228（TJ0Z 读侧＋tdhcc 线索否证 05卷:95） |
| ②DS rowSetName | tj0zStore.ds.js/tj0zStore_1.ds.js→`baseDB.T.TJ0Z`（TJ0Z 基表直查） |
| ③cont.js 实挂 | tdce_cont.js:36 `REQ-0267492a072a44b7becda306981ff0ab`（registry IN） |

双副本：`pages/td/c/e/` 4 文件 vs `lemis/pages/td/c/e/` 4 文件 **全 IDENTICAL**（cont 159/159、jsp、两 ds）。

## 二、键级（主面 4 键）

| 键 | 旧行为（旧源实文） | 新行为（新源） | 判定 |
|---|---|---|---|
| 生成垫付情况 btn_create（:5 connect，JSP label「生成垫付情况」） | doCreate :55-80：form_1.validate()（:56「请校验必录项!」:57）→**PKG_派遣保险月情况.PRC_月垫付情况 三参 [aae002,aaa030,aae011]**（:62-65）→失败 errMsg 弹窗/成功「生成成功！」＋doQuery 刷新（:74-77） | yue.js :120-129 dfCreate：`api.proc("PKG_派遣保险月情况.PRC_月垫付情况",{aae002:rp.ym,aaa030:rp.aaa030,aae011})` **三参同款直调**（:124-125）→dfLog「垫付台账生成完成: N 行(硬序 社保→医保→工伤→公积金 清欠级联)」（:126）＋dfLoad 刷新（:127）；前置「先选户头」warning（:121，工作台化文案差异）；:232-233 wb-dsf-tip 编排器硬序＋V_TB96 三分支忠实注 | 一致（①直映；Yueqk6Cases.kt :133 编排器/:379 procName 注册；11册表行7「同 proc, 编排硬序/V_TB96 三分支｜一致」＝R260） |
| 查询 btn_query（:6） | doQuery :31-44：validate→tj0zStore_1 条件＋`setOrder("xh asc")` **无界**（:35）＋REQ-0267492a（:36） | yue.js :131-137 dfLoad：`/wb/yue/df?ym&aaa030`→dfLog 行数＋垫付 dfsign='1' 计数（:135） | 一致（①通路替换；**排序有意差异已登记**：旧 xh asc 无界↔新 ORDER BY ttype,xh NULLS LAST LIMIT 500＝11册表行8/发现6＝09册 R260 域） |
| 重置 btn_reset（:7） | resetForm :45-54：form reset＋store reset＋**addRow({}) bind 首行怪癖**（:48-49）＋aae002 回置当月（:51） | rp 状态重置（工作台化） | 一致（①语义同款；bind 怪癖不搬如实注记） |
| 垫付汇总表 btn_print（:8，JSP label「垫付汇总表」） | doPrint :143-159：validate（「请校验必录项!」:145）＋**ttype 必选「请选择月转款类别!」**（:148-151）→**reportId=38377d9d-ba4e-492e-be7b-629a296ae34f 报表窗** window.open（:155-158，para aaa030/aae002/ttype） | **无打印键**（yue.js 全文零 reportId/打印） | **缺口（④ P4）**＝11册表行9「垫付汇总表打印→无打印键｜有意差异(发现7)」＝R246 判语 |

条件 3 件：aae002 月（**预置当月** page_init :10 `jsid_aae002.setValue(aae002)`）/aaa030_bz 险金户头（onSelect/onClear 联动 :11-12＋doSelectAa03Bz :19-26）/jsid_ttype 月转款类别（setRequired(false) :15·仅打印腿消费）→新侧 rp.ym＋rp.aaa030 两域同源（ttype 域随 P4 缺）。TTYPE_LABEL 七险种映射（yue.js :118-119「11 社保/21 省医保/22 市医保/31 省工伤/32 市工伤/41 省公积金/42 市公积金」＝编排硬序同域）。网格 TJ0Z（renderType 24 列区；12册 :228 读侧在册锚）。

⑥死缺陷组（静态三证申报，不占 P 行）：**doCom :81-111/doCancel :112-142 死代码**（无按钮 connect·引 `PKG_财务.PRC_工资提交_批量` lb='1'/'2'（:88-92/:119-123）＋「请至少选择一条数据!」）——**不搬忠实**（11册表行10「无按钮接线…不搬（死码不移植）｜一致(忠实; 文档误记勘正=发现2)」＝R261）；一期文档「垫付汇总表→PRC_工资提交_批量」误记即此二函数混挂所致（§一①已录）。

## 三、通道/REQ 表

| REQ | 旧挂载 | 新库 |
|---|---|---|
| REQ-0267492a072a44b7becda306981ff0ab | 主面查询 :36 | IN（/wb/yue/df 读侧通路替换·YueViewController） |

proc 面：`PKG_派遣保险月情况.PRC_月垫付情况`（doCreate :62·dump 编排器 L4882-4944＝Yueqk6Cases.kt :15 头注锚）——**已移植**（Yueqk6Cases.kt :133/:379；11册 A8「一致(通路替换)」＋12册 :228「PRC_月垫付情况（Yueqk6Cases.kt:113/:156/:185/:222…）」）。打印窗 reportId＝报表引擎域（池①）。

## 四、③.9 六类闭合（机械对点：计数行＝表行）

| # | 类 | 件 |
|---|---|---|
| P1 | ① | 生成腿三参同款直调（PRC_月垫付情况 aae002/aaa030/aae011；Yueqk6Cases 编排器硬序＋V_TB96 三分支忠实；成功/失败提示工作台化差异） |
| P2 | ① | TJ0Z 查询读侧（REQ 同域通路替换 /wb/yue/df；排序 xh asc 无界↔ttype,xh NULLS LAST LIMIT 500＝有意差异发现6 已登记；网格列域工作台化＋dfsign 垫付标记计数） |
| P3 | ② | 户头选择域（aaa030_bz 联动↔rp.aaa030 选择器；TTYPE 七险种同域映射） |
| P4 | ④ | 垫付汇总表打印窗（doPrint reportId=38377d9d＋ttype 必选校验「请选择月转款类别!」＋para 三件→新侧无打印键；发现7＝R246 判语） |

计数行：①2＋②1＋③0＋④1＋⑤0＋⑥0＝**4 行**（4=4 ✓）。

## 五、隔离月候选

1. 打印窗报表引擎替代实弹（P4 补面：同参三件 aae002/aaa030/ttype 旧 Report-ResultAction 产物 vs 新引擎行集 diff·池① R1 样例批候选）。
2. PRC_月垫付情况 行级对拍（硬序四连调清欠级联：同月+户头双跑 TJ0Z 逐行 diff·Yueqk6Cases 已在册）。
3. TJ0Z 读侧排序差异行集对拍（xh asc 全量 vs ttype,xh LIMIT 500 行数边界）。

## 六、运行时一证（8091 只读探针 verdict=true）

probe201_live.json（写键全未点）：旧侧 8091 `/pages/td/c/e/tdce_cont.jsp`——**4 键 label 实拍全中**（生成垫付情况 btn_create/查询 btn_query/重置 btn_reset/垫付汇总表 btn_print 全 visible）；条件 label 3 项全读（aae002 业务年月/aaa030 险金户头/ttype 月转款类别＝§2 条件 3 件实证）；jsid_aae002 DOM 读值''（unieap 控件值读取环境性；预置当月＝:10 旧源实文锚）；**typeof 六函数**（doQuery/doCreate/doPrint 全 function＋**doCom/doCancel 双 function＝⑥死代码运行时佐证**〔函数体在·无按钮接线＝静态三证申报〕＋resetForm 实名非 doReset）；btn_query 只读点击后 pageerrors_after=[]（REQ 通道健康零异常）；grid 空渲染（tj0zStore 重放 REQ 环境性，同 tdlx 族口径；列域以 renderType 24 区＋12册 :228 在册锚）。新侧 8080 工作台装载 ✓（首页 body 含「月转款对账」分组文本＝yue 宿主页签可见性一证；页签未点击＝只读纪律）。pageerrors 全程 0 条。

## 七、R 核销与归属裁决

| R | 盘点表锚（〔203 勘正·自勘＝202 验收 F1 同族〕原标「00-总表 R 列」系册列误标——真盘点表＝docs/flow-spec/一致行复核盘点表.md，本列行号已改其现锚；R 归属实质不动） | 锚实文亲读 | 判 |
|---|---|---|---|
| R246 | 盘点表 :257（册列 11 :44）〔203 勘正：原标「:186／201 单载 :257＝他段行漂」系锚列误标——:257 即盘点表 R246 真锚非漂移〕 | 11册 :44＝链 A 表行8「A8 月垫付块（生成/查询）｜td/c/e/tdce_cont.jsp｜TJ0Z｜tdce_cont.js:36 REQ-0267492a…/:55-80 生成→PRC_月垫付情况:62｜一致(通路替换)；打印缺=有意差异(发现7)」 | **亲验保留** ✓（真身 tdce 吻合；打印缺=P4） |
| R260 | 盘点表 :271（册列 11 :385）〔203 勘正：原标 :186 系锚列误标〕 | 11册 :385＝§对照表行7「月垫付生成｜tdce doCreate→PRC_月垫付情况 三参｜同 proc, 编排硬序/V_TB96 三分支 yue.js:124+Yueqk6Cases｜一致」 | **亲验保留** ✓（＝本册 P1） |
| R261 | 盘点表 :272（册列 11 :388）〔203 勘正：原标 :186 系锚列误标〕 | 11册 :388＝§对照表行10「旧 doCom/doCancel 死代码｜无按钮接线, 引 PRC_工资提交_批量（tdce_cont.js:81-142 :88/:119）｜不搬（死码不移植）｜一致(忠实; 文档误记勘正=发现2)」 | **亲验保留** ✓（＝本册 ⑥死组；一期文档误记勘正在案） |

## 八、复测指引与探针产物

- 探针脚本 work/probe201_live.py（tdce+tdcbi 双页＋新侧 yue/special）；产物 probe201_live.json＋截图，work/ 归属本批新名无覆写。
- 11册 A8/表行7-10＋12册 :228＋e2e 在册锚引用不重跑。
