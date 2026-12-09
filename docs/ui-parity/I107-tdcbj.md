# I107-tdcbj 市医保应缴花名册 — 全键级册（B1 第 21 份）

> 页身份：人才派遣管理→员工异动/补退费管理→市医保应缴花名册｜旧页 `td/c/bj/tdcbj_cont.jsp`（js 74 行）
> 判定：**已接（翻案）**——00-总表原判「未接（无证据·候甄别）」经本批回源翻案：yue.js **第七线 tj06 页签「市医保应缴费」**〔:21-23·tab key TJ06·proc PRC_市医保应缴费情况·page 注 td/c/bj 市医保应缴费情况(26)·**tj06:true 独有语义**「生成后查明细, 无月转款确认」〕：生成腿 rebuild 四参直调（〔205 勘误 h：实锚＝rebuild fn :48 起/api.proc :53-54；原标 :45-48 行号漂〕）＋读腿专用端点 /yue/tj0c2（YueViewController.kt :57-68）；11册 A7「一致(通路替换)」＋对照表行5/6＋一期 02-市医保组 :54-57 **实测 appCode=1·TJ0C2 落 6601 行**在册〔299 批回执 300：②P3 行级过滤域已实施摘池＝/tj0c2 扩参+面两条件·七态探针〕
> worklist 顺位第 17 位｜n=3：R245/R258/R259（核销见 §七：三行回源亲验全保留）

## 一、三证合一

| 证 | 实文 |
|---|---|
| ①旧菜单树/角色清单 | 一期《00-总览.md》:19（#9 市医保应缴花名册｜td/c/bj/tdcbj_cont.jsp｜02-市医保组）；一期《02-市医保组.md》:54-57 §5（**实测批证据在册**：生成明细 appCode=1·TJ0C2 落 6601 行已清理＋✅可用按键三键全录「生成明细 PRC_市医保应缴费情况✅→写 TJ0C2；查询已生成明细🔍；清空条件🖥」）；11册 :43＝A7 行＋:383/:384 对照表行5/6 |
| ②DS rowSetName | tj0c2Store.ds.js/tj0c2Store_1.ds.js→`TJ0C2`（应缴花名册明细实体·TJ06 历史表不用＝11册 :384 口径） |
| ③cont.js 实挂 | tdcbj_cont.js:16 `REQ-1758dc2da86449659e56d948ecaecacb`（registry IN·type Q·stores [tj0c2Store, tj0c2Store_1]） |

双副本：`pages/td/c/bj/` 4 文件（cont js/jsp＋两 ds）vs `lemis/pages/td/c/bj/` **全 IDENTICAL**。

## 二、键级（主面 3 键）

| 键 | 旧行为（旧源实文） | 新行为（新源） | 判定 |
|---|---|---|---|
| 生成明细 jsid_create（:6 connect，JSP label「生成明细」） | doCreate :33-61：validate「请校验必录项!」→**PKG_派遣保险月情况.PRC_市医保应缴费情况 四参 [aae002, aaa020, aaa030_bz, aae011]**（:40-44·aae011=当前经办人）→「明细生成成功！」＋doQuery（:55-57） | yue.js rebuild :44-53：`api.proc("PKG_派遣保险月情况."+L.proc, {aae002: rp.ym, aaa020: rp.aaa020, aaa030: rp.aaa030, aae011: api.store.oper.aae011})` **四参同款直调**→「重建完成: 单元 N/明细 N 行」＋load | 一致（①直映；Yueqk4Cases.kt :26 yingjiaofei 四参同型/:104 procName 注册；**「重建」文案差异如实注**：Yueqk4 :38 DELETE tj0c2 先清后建＝旧过程 L1552-1700 同为重建式（规格重写头注 :11），语义一致文案工作台化；11册 :383「三态候选/单元排除/DELETE-INSERT 忠实:1-8/:104」＝R258） |
| 查询已生成明细 btn_query（:4 connect） | doQuery :12-24：form_1.validate→tj0c2Store setCondition(createCondition form_1)＋REQ-1758dc2d（:16）＋useTableAlias(false)（:15） | yue.js load tj06 支 :64-73：`/yue/tj0c2?ym&aaa030&aaa020`（YueViewController.kt :57-68 专用读端点·TJ0C2 表）＋「应缴费明细 N 行(生成走【重建】)」 | 一致（①通路替换＝R259；**行级过滤域收敛差异**见 P3） |
| 清空条件 btn_reset（:5） | resetForm :25-32：store_1 reset＋addRow({}) bind 首行怪癖（:27-28）＋**aae002 回置当月**（:31）＋grid 置 null | rp 状态重置（工作台化） | 一致（②通路·bind 怪癖不搬如实注记） |

条件域 4 件：aae002「业务年月」（**预置当月** :31）/aac003「姓名」/aac002「公民身份号码」（JSP renderType 三 label）＋**jsid_aaa030_bz 险金户头 QuickSearch**（cont.js :7-8 onSelect/onClear connect＋doSelectAa03Bz :62-68 置 aaa030_bz 变量/doClearAa03Bz :69-73 清 store·**proc 第三参消费**）＋aaa020 参保属地（tj0c2Store_1 行字段·proc 第二参）。网格 TJ0C2 23 列（JSP cell 计数）。**新侧无月转款确认线**＝tdcbj 独有语义保留（yue.js :21 tj06:true 注；11册 A7「TJ06→读 TJ0C2」）。

⑥死缺陷组：无死键（tdcbj 全键活·page_init 三 connect＋户头两事件全实挂）；resetForm addRow({}) bind 首行怪癖＝移植不搬注记（同 tdce 形，不占 P 行）。

## 三、通道/REQ 表

| REQ | 旧挂载 | 新库 |
|---|---|---|
| REQ-1758dc2da86449659e56d948ecaecacb | 主面查询 :16 | IN registry（type Q·LemisBusinessMgrPoJo）；读侧通路替换 /yue/tj0c2 |

proc 面：`PKG_派遣保险月情况.PRC_市医保应缴费情况`（doCreate :40·旧源 PACKAGE L1552-1700＝Yueqk4Cases.kt :11 头注锚）——**已移植**（:26 yingjiaofei/:104 procName；规格重写注记：三态候选过滤〔参保中 ATC90PA 0/3 且 AAE002≤当月 且 AAA602 未到期 OR 新参保 ATJ0AA='1' 并查 TC9W1.ABP016 ('1','2') 跳过〕＋单元排除 37664 忠实＋DELETE-INSERT :38；11册 :383 一致＝R258；一期 02-市医保组 :95 实测汇总「TJ0C2 6601 行（已清理）」）。

## 四、③.9 六类闭合（机械对点：计数行＝表行）

| # | 类 | 件 |
|---|---|---|
| P1 | ① | 生成腿四参直调（PRC_市医保应缴费情况 aae002/aaa020/aaa030_bz/aae011·Yueqk4Cases :26/:104·三态候选/单元排除 37664/DELETE-INSERT 忠实·11册 :383＋一期实测 6601 行） |
| P2 | ① | 读腿通路替换（REQ-1758dc2d Q→/yue/tj0c2 专用端点·TJ0C2 表·TJ06 历史表不用·无月转款确认线独有语义保留·11册 :384/:43） |
| P3 | ② | 行级过滤域（aac003/aac002 条件新侧读端点未传＝读面收敛差异·A45 条件件批候选）→**已实施候验**（299 批摘池·清册 P3 行随动＝YueViewController /tj0c2 扩参 aac002/aac003 绑参＋yue.js tj06 面两条件件·七态探针 run3） |

计数行：①2＋②1＋③0＋④0＋⑤0＋⑥0＝**3 行**（3=3 ✓）。

## 五、隔离月候选

1. PRC_市医保应缴费情况 行级对拍（同月+户头+属地双跑 TJ0C2 逐行 diff·三态候选/单元排除边界行点名）。
2. /yue/tj0c2 读端点与旧 Q 通道行集对拍（aac003/aac002 过滤件如裁决补 A45）。
3. yue tj06 页签装载＋重建只读实弹（一期 6601 行已清理环境复核）。

## 六、运行时一证（8091 只读探针 verdict=true·实拍）

probe203_live.json（写键全未点）：旧侧 8091 `/pages/td/c/bj/tdcbj_cont.jsp`——**3 键 label 全中**（jsid_create「生成明细」/btn_query「查询已生成明细」/btn_reset「清空条件」全 visible）＋**条件实拍 5 项**（aae002 业务年月/**险金户头名称**〔jsid_aaa030_bz〕/**参保属地**〔aaa020〕/aac003 姓名/aac002 公民身份号码）＋**typeof 五函数全 function**（doQuery/doCreate/resetForm/doSelectAa03Bz/doClearAa03Bz）＋btn_query 只读点击 pageerrors_after 0；aae002 预置读值=""＝初始态（resetForm :31 当月预置在清空后才落，探针未点清空如实记）。新侧 8080：**/wb/yue/tj0c2 GET 200 实弹**（YueViewController :14 @RequestMapping("/wb/yue")+:60 @GetMapping("/tj0c2")·yue.js :67 api.wb 调用＝带 /wb 类级前缀；裸 /yue/tj0c2 404 复现前课）；「月转款对账」分组文本命中、「市医保应缴费」页签分组未展开未直达＝导航结构如实记（tj06 已接判定凭 yue.js :21-23 静锚＋本端点 200 实弹，不倚页签直达）。pageerrors 全程 0 条。

## 七、R 核销与归属裁决（含「单载 vs 回源」对照）

| R | 盘点表锚（一致行复核盘点表.md） | 锚实文亲读 | 判 |
|---|---|---|---|
| R245 | :256「市医保专项(11) :43 一致(通路替换) A7」 | 11册 :43＝A7「tj06 市医保应缴费 (TJ06→读 TJ0C2)｜td/c/bj/tdcbj_cont.jsp｜一期 00-总览:19(#9)＋02-市医保组:54-57｜TJ0C2｜tdcbj_cont.js:16(REQ-1758dc2d)/:33-61(重建→PRC_市医保应缴费情况:40)｜一致(通路替换)」 | **亲验保留** ✓（真身 tdcbj 吻合；本册翻案母锚） |
| R258 | :269「:383 一致 应缴费生成」 | 11册 :383＝行5「应缴费生成｜tdcbj doCreate→PRC_市医保应缴费情况 四参 tdcbj_cont.js:40｜同 proc, Yueqk4Cases（三态候选/单元排除/DELETE-INSERT 忠实）:1-8/:104｜一致」 | **亲验保留** ✓（＝本册 P1） |
| R259 | :270「:384 一致(通路替换) 应缴费读面」 | 11册 :384＝行6「应缴费读面｜主网格 Q 通道 TJ0C2 tdcbj:16｜GET /wb/yue/tj0c2（TJ0C2 表; TJ06 历史表不用）YueViewController:57-68｜一致(通路替换)」 | **亲验保留** ✓（＝本册 P2） |

## 八、复测指引与探针产物

- 探针脚本 work/probe203_live.py（tdcbj＋tdbl 双页＋新侧 yue/query）；产物 probe203_live.json＋截图，work/ 归属本批新名无覆写。
- 11册 A7/行5/6＋一期 02-市医保组 §5 实测＋Yueqk4Cases/YueViewController 在册锚引用不重跑。
