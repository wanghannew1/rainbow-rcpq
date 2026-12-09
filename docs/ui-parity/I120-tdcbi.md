# I120-tdcbi 意外险导入 — 全键级册（B1 第 20 份）

> 页身份：人才派遣管理→员工异动/补退费管理→意外险导入｜旧页 `td/c/bi/tdcbi_cont.jsp`（cont 80 行＋dialog_import 120 行）
> 判定：**已接**（导入链五件全＝special.js tc05 页签「意外险」〔id tc05_bp，page 注 td/c/bi 意外险(23)〕＋两 proc 直映 TdbpImportCases.kt :2991/:3001＋checkIsHave 门 gmsg 同文＋批次双网格＋模板下载＋e2e_import_sys.py tc05_bp 实弹）×**真缺口＝TC05 主页查询整页**（行级 4 条件＋qs_atb930 快查＋29 列＋清空＋REQ-2b927311 行级查询——special.js 外零命中→池②）〔299 批回执 300：②P6 TC05 主页查询整页已实施摘池·「29 列」勘正候选随行〕
> worklist 顺位第 16 位｜单载 n=3：R154/R171/R248（核销见 §七：**R154/R171 摘除候裁＝错吸第十例**〔真身=tc04_bp tdcbf〕、R248 保留）＋**R155/R172 补挂随带**（198 验收裁定①兑现）

## 一、三证合一

| 证 | 实文 |
|---|---|
| ①旧菜单树/角色清单 | 一期《00-总览.md》:60（#50 意外险导入｜td/c/bi/tdcbi_cont.jsp）；角色界面清单《意外险.md》:55-77（tdcbi 全登记 29 列＋弹窗 4 键＋两 REQ＋健康度复活口径；**清单漏登 qs_atb930 快查件**＝本批第二例，见 §2.1）；11册链 B2 :51（「tc05 一致(通路替换)」）；08链 :52/:217（R155/R172 锚实文＝tc05_bp 双证） |
| ②DS rowSetName | tc05Store_query.ds.js/tc05Store_grid.ds.js→`baseDB.T.TC05`；tc05_bpStore.ds.js/tc05_bpStore_1.ds.js→`baseDB.T.TC05_BP`；**tdcbi 目录 tc07×4 ds＝目录残留死文件**（⑥申报：cont/jsp grep tc07 零命中；tc07 真主=td/d/af tddaf 族·08链 B4 段） |
| ③cont.js 实挂 | tdcbi_cont.js:48 `REQ-2b927311ceb045b2a18135e862d6873d`（主面查询）；tdcbi_dialog_import.js:87/:93/:101/:107 `REQ-e798722b24324e2f851051836b6de6cc`（弹窗双网格 ×4）——全 IN registry |

双副本：`pages/td/c/bi/` 4 文件 vs `lemis/pages/td/c/bi/` 4 文件 **全 IDENTICAL**（cont 80/80、dialog_import 120/120、jsp、dialog jsp）。

## 二、键级

### 2.1 主面（tdcbi_cont，4 connect）

| 键 | 旧行为（旧源实文） | 新行为（新源） | 判定 |
|---|---|---|---|
| 查询 jsid_query（:3 connect） | doQuery :43-57：tc05Store_grid＋REQ-2b927311（:48）＋行级条件域＋29 列网格（意外险.md :55-77 全录） | **无对应面**（special.js 外 TC05 行级查询零命中） | **缺口（④ P6·池②）** |
| 清空 btn_reset（:4） | 清空条件＋store reset | 同上（随 P6 整面缺） | 缺口（并入 P6） |
| 意外险导入 jsid_import（:5） | doImport :59-77：DialogUtil 开「意外险导入」弹窗（550 高/1200 宽·**isClose:false**）＋onComplete doQuery 回刷（:75-76） | special.js tc05 常驻页签＝导入工作台直开（**弹窗页签化改铸**·工作台化形态差异；页签 id tc05_bp/page 注「td/c/bi 意外险(23)」；special.js :19-22） | 一致（①形态改铸如实注记；导入链功能件全在） |
| qs_atb930 快查（:6-7 connect·JSP :62） | QuickSearch popup 四列「结算单元名称/单位名称/财务编码/协议类别」configId=tdba_tb93（TB93 关联快查） | 无对应面（随 P6） | 缺口（并入 P6）；**清单漏登第二例**：意外险.md :55-77 快查未登——运行时/实文补全为准（同 I044 批 tdhdd 日期件 pattern） |

条件域 **6 label**（JSP :39-74 静锚＋probe201 实拍吻合）：标准输入 4 件——aae002「费用收取年月」（:39）/aac003「姓名」（:45）/aac002「公民身份号码」（:51）/aab004「单位名称」（:65）＋**QuickSearch 2 件**——qs_atb930「结算单元名称」（:59-62·tdba_tb93·popup 四列 atb931/aab004/atb90af/atb904）＋jsid_aaa030_bz「险金户头名称」（:71-74·configId=qs_aa03·popup 三列 aaa031/aaa032/aaa033·控件自带无需 connect）。意外险.md 清单漏登两 QuickSearch 件如实补记。

### 2.2 弹窗（tdcbi_dialog_import，4 键全活）

| 键 | 旧行为（旧源实文） | 新行为（新源） | 判定 |
|---|---|---|---|
| 导入 jsid_import（:4） | doImport :50-81：ace100_ 空拦「请先选择导入文件并导入数据！」（:56 对称门）＋**Import("tc05_bp")**（:52）＋**PKG_派遣批量导入.PRC_意外险导入校验 [ace100_,aae011]**（:62-63）＋「数据校验完毕！」（:74） | special.js tc05 check＝「PRC_意外险导入校验」直映（special.js :19-22；TdbpImportCases.kt :2991 注册）＋Import 通路=新 /import/tddc 引擎同域 | 一致（①P1） |
| 提交 jsid_commit（:5） | doCommit :18-49：ace100_ 空拦「请先选择导入文件并导入数据！」（:22）＋**checkIsHave("select count(*) from TC05_BP where ace10a='3' and ace100="+ace100_)**（:26）＋「无可提交数据！」（:45）＋**PKG_派遣批量导入.PRC_意外险导入提交 [ace100_,aae011]**（:27-28）＋「数据提交完毕！」（:39） | special.js tc05 commit＝「PRC_意外险导入提交」直映（TdbpImportCases.kt :3001 注册）；**checkIsHave 门＝special.js checkSpecialCase 同款门 gmsg 同文**（ace10a='3' 已校验批次拦截） | 一致（①P2＋②P3 门通路） |
| 关闭 jsid_close（:6） | doClose :11-15：弹窗 hide | 页签化后无独立关闭（工作台化吸收） | 一致（②通路·形态差异注记） |
| 模板下载 id_down（:7） | doExp :113-120：specialExport1 module=tc05_bp filename=「意外险模板」 | special.js tc05 模板下载（sys_import_mapping 元数据反向生成模板＝台账在册口径） | 一致（②P4） |

批次双网格四态（弹窗 doQuery :83-112，不占键行）：check 页签 `ace10a in('3','2')`（:87/:93）＋commit 页签 `'1'`/`in('0','2')`（:101/:107）——**REQ-e798722b ×4**＝②P5（special.js 批次列表读侧通路替换；e2e tc05_bp 批次链实弹锚 :286/:314/:318/:330）。

## 三、通道/REQ 表

| REQ | 旧挂载 | 新库 |
|---|---|---|
| REQ-2b927311ceb045b2a18135e862d6873d | 主面查询 :48 | IN registry；special.js 外无实挂（＝P6 缺口面凭据） |
| REQ-e798722b24324e2f851051836b6de6cc | 弹窗双网格 ×4（:87/:93/:101/:107） | IN registry；批次读侧通路替换（special.js 批次列表＋e2e 批次链） |

proc 面：`PRC_意外险导入校验`（TdbpImportCases.kt :2991）＋`PRC_意外险导入提交`（:3001）**两 proc 已移植在册**（08链 B2「一致(通路替换)」＝R248 判语；契约 [ace100,aae011] 同款；e2e_import_sys.py tc05_bp 实弹）。

## 四、③.9 六类闭合（机械对点：计数行＝表行）

| # | 类 | 件 |
|---|---|---|
| P1 | ① | 校验腿直映（Import("tc05_bp")＋PRC_意外险导入校验 [ace100_,aae011]＋「数据校验完毕！」→special.js check＋TdbpImportCases :2991；e2e 实弹） |
| P2 | ① | 提交腿直映（PRC_意外险导入提交 [ace100_,aae011]＋「数据提交完毕！」→special.js commit＋TdbpImportCases :3001；e2e 实弹） |
| P3 | ② | checkIsHave 门通路（TC05_BP ace10a='3' 批次拦截＋「无可提交数据！」→special.js checkSpecialCase 同款门 gmsg 同文） |
| P4 | ② | 模板下载通路（specialExport1 tc05_bp「意外险模板」→special.js 模板下载·sys_import_mapping 反向生成口径） |
| P5 | ② | 批次双网格四态读侧（REQ-e798722b ×4·check '3'/'2'＋commit '1'/in('0','2')→special.js 批次列表通路替换＋e2e 批次链 :286/:314/:318/:330） |
| P6 | ④→**已实施候验**（299 批） | TC05 主页查询整页（jsid_query REQ-2b927311 行级查询＋条件域 6 label〔标准 4＋QuickSearch 2〕＋qs_atb930 四列快查〔tdba_tb93〕＋29 列〔勘正候选＝JSP 显式 13+1 空名 vs store 元数据 29 两数并存·候对账批〕＋清空——special.js 外零命中→池②） →**已实施候验**（299 批摘池·清册 P6 行随动＝cbi 主页查询整页全件） |

计数行：①2＋②3＋③0＋④1＋⑤0＋⑥0＝**6 行**（6=6 ✓）。

⑥死缺陷组（静态三证申报，不占 P 行）：**tdcbi 目录 tc07×4 ds＝目录残留死文件**（tc07Store 族 ds 在目录但 cont/jsp grep tc07 零命中＋tc07 真主=td/d/af tddaf 族〔08链 B4〕）＝拷贝目录残留，不补不修申报在册。

## 五、隔离月候选

1. P6 主页查询面补接实弹（如裁决补面：REQ-2b927311 重放行集＋qs_atb930 快查四列对拍＋29 列点名）。
2. 校验/提交两 proc 行级对拍（e2e 已在册；TC05_BP ace10a 四态迁移链 '0'→'2'→'3'→'1' 同批次双跑 diff）。
3. tc07 死 ds 运行时复核（页面加载零引用＋typeof 实拍存档，佐证⑥）。

## 六、运行时一证（8091 只读探针 verdict=true）

probe201_live.json（写键全未点）：旧侧 8091 `/pages/td/c/bi/tdcbi_cont.jsp`——主面 3 键实拍（jsid_query「查询」/btn_reset「清空」/jsid_import「意外险导入」全 visible）＋qs_atb930 控件 visible（label 空读＝QuickSearch 控件环境性·popup 四列凭 JSP :62 静锚）；条件 label 6 项全读（aae002 费用收取年月/aac003 姓名/aac002 公民身份号码/结算单元名称/aab004 单位名称/险金户头名称＝§2.1 条件 6 件实证）；doQuery/doImport typeof function（doReset＝undefined——清空键实挂函数名非 doReset，主面清空逻辑随 doQuery 域重置口径，静锚 cont.js :4 为准）；grid 选择器空（tc05Store 重放环境性，29 列以意外险.md :55-77 在册锚）。弹窗 DialogUtil 直开（dialogData{ace100_:'999999'} 读面）→**4 键实拍**（jsid_import「导入」/jsid_commit「提交」/jsid_close「关闭」/id_down「模板下载」）＋**typeof 五函数全 function**（doClose/doCommit/doImport/doQuery/doExp）＋双网格 jsid_grid_1/jsid_grid_2 存在（列头可见：导入结果/失败原因/结算单元名称/保险合同号码/姓名/公民身份号码/意外险开始日期/意外险结束…；cols 计数选择器空＝环境性）。新侧 8080 工作台装载 ✓（首页 body 含「月转款对账」分组文本；「意外险」页签在专项登记导入分组未展开未直达＝分组导航结构，special 已接判定凭 special.js :19-22 静锚＋e2e tc05_bp 实弹，不倚本探针）。pageerrors 全程 0 条。

## 七、R 核销与归属裁决

| R | 盘点表锚（〔203 勘正·自勘＝202 验收 F1 同族〕原标「00-总表 R 列」系册列误标——真盘点表＝docs/flow-spec/一致行复核盘点表.md，本列行号已改其现锚；R 归属实质不动） | 锚实文亲读 | 判 |
|---|---|---|---|
| R155 | 盘点表 :166（册列 08 :52）＋I122 行 :176 摘除候裁标注〔203 勘正：原标「:174／单载 :166＝漂 9」系锚列误标——:166 即盘点表 R155 真锚非漂移〕 | 08链 :52 实文＝表行「｜9｜tc05_bp｜TC05_BP｜9｜1｜special.js 意外险｜tdcbi_dialog_import.js:52｜PRC_意外险导入校验/提交 (:4911/:5084)｜一致」〔203 勘正 F1：原引文「意外险导入弹窗 tc05_bp 传参（…:50）」形态失真，内文行号实为 :52〕＝**tc05_bp** | **补挂 I120 成立**（198 验收裁定①兑现；197 批 I122 侧摘除候裁标注维持〔:176〕，归一落本册挂列；勿混号：R155≠R154 各自独立成行） |
| R172 | 盘点表 :183（册列 08 :217）＋:176 同上〔203 勘正：原标 :174 系锚列误标〕 | 08链 :217 实文＝参数段「｜tc05_bp｜{} (tdcbi:52)｜无参｜一致」〔203 勘正 F1：原引「tc05_bp（…:50）」失真，实文「{} (tdcbi:52)」〕＝**tc05_bp** | **补挂 I120 成立**（同上；勿混号：R172≠R171） |
| R154 | 盘点表 :165（册列 08 :51）〔203 勘正：原标 :174 系锚列误标〕 | 08链 :51＝表行8「生育补贴导入弹窗 tc04_bp 传参（tdcbf_dialog_import.js:50）＋参数行『无参 (tdcbf:50)』」＝**tc04_bp** | **摘除候裁**（**错吸第十例**：201 单预设 I120 n=3 回源证伪——真身=tdcbf 生育补贴导入域→建议补挂 **I115-tdcbf**〔00-总表 :169 现挂 R153/R170/R247/R263/R266·R153/R170 恰为同族顺位〕；与 tdcbi 无涉） |
| R171 | :174 | 08链 :216＝参数段同域（tdcbf:50＝tc04_bp） | **摘除候裁**（同 R154；与 R155/R172 勿混号——四号各自独立成行） |
| R248 | 盘点表 :259（册列 11 :51）〔203 勘正：原标 :174 系锚列误标〕 | 11册 :51 B2 实文＝「｜B2｜tc05 意外险｜td/c/bi/tdcbi_dialog_import.js（父 tdcbi_cont.jsp）｜00-总览.md:60（#50）+意外险.md:47-62｜tc05Store/tc05_bpStore 族+tdcbi:27 提交/:63 校验+REQ-e798722b…｜一致(通路替换)」〔203 勘正 F1：原引文形态失真（非 B2 实文），R 归属不动〕 | **亲验保留** ✓（真身 tdcbi 吻合＝本册 P1/P2/P4 母锚） |

**错吸连环第十例全貌申报**：R154/R171 摘除候裁 2 行（真身=tc04_bp tdcbf→I115-tdcbf）＋R155/R172 补挂落定 2 行＋R248 保留 1 行——祸因=worklist 按册段就近归属（R155/R172 误挂 I122 之同款〔197 批已摘〕）叠加 201 单预设「I120 n=3」未回源核锚；本批册内标注式（挂原列＋候裁注），登记册 291 口径不变，I115 侧补挂候指导方裁。

## 八、复测指引与探针产物

- 探针脚本 work/probe201_live.py（tdce+tdcbi 双页＋新侧 yue/special）；产物 probe201_live.json＋截图，work/ 归属本批新名无覆写。
- e2e_import_sys.py tc05_bp 实弹（:286/:314/:318/:330）与 08链 B2 在册锚引用不重跑。
