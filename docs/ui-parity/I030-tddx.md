# I030-tddx 经济补偿金录入/确认 — B1 第 9 份（全键级）

批次：B1-9｜日期：2026-12-07｜依据回执：189｜前置：188 签收点单
域：人才派遣管理→派遣费用管理→经济补偿金录入/确认（旧菜单序 28）

---

## 一、项定位

- 旧页面族 `pages/td/d/x/`（主面 tddx_cont.jsp 290L + tddx_cont.js 457L；弹窗 tddx_dialog_imp.jsp 84L + js 122L；弹窗 tddx_dialog_query.jsp 141L + js 126L；DS 9 件）。**双副本 IDENTICAL**（`pages/td/d/x/` ↔ `lemis/pages/td/d/x/` diff 实测）。
- 新侧：`rcpq-web/src/main/resources/static/js/pages/salary.js` ⑥经济补偿金页签（:227-265 逻辑 + :470-500 模板）；导入路转接 `special.js`（:36-44 补偿金 td04_bp 路）；服务端 `TdWageCases.kt`（jisuanBuchangjin :182-251）+ `TdbpImportCases.kt`（checkCompensation :2036 / commitCompensation :2093 / 两 Proc 注册 :2922-2939）；interaction 注册 `interactions.json` 五 REQ（:2594/:2611/:2628/:2640/:2652）。
- **R 集实查定谳**：00-总表 I030 行预挂 R061/R062/R074/R157/R192/R251 六行，盘点表亲读后 **真集 3 行**（R062/R074/R251），错挂 3 行勘误申报（R061→I064-tdix、R157→I034-tddaf、R192→TC90_IMP 导入对域）。详见 §七。

## 二、旧系统全链（回源实文）

### ②.0 三证合一 + 双副本

| 证 | 内容 | 出处 |
|---|---|---|
| ①菜单册 | 02-派遣费用管理.md §7（:188-215）[实测 12 键]，死代码条 :321 登记 jsbcj 挂而即死+jsbcj1 隐藏 | rainbowpq docs/菜单按键分析二期/02 |
| ②DS rowSetName | 9 件：TD04×7（td04Store/_1/_L/_Q/_no/_yes + tb93Store 为 TB93）+ TD04_BP×2；**tb93Store/td04Store_yes 引入未用（死 DS）** | pages/td/d/x/*.ds.js |
| ③服务端通道 | cont XML：REQ-d33f26d8…（查询 Q）/REQ-f779089b…（保存 M）＝LemisBusinessMgrPoJo 通用通道；imp XML：REQ-d8be7243…（Q）；query XML：REQ-470a3309…（Q）/REQ-6bf1ec41…（M） | resources/…/td/d/x/applicationContext-*.xml |

新侧五 REQ 全注册于 interactions.json（同号直映）。

### ②.1 主面 tab1 经济补偿金录入（TD04 单行表单）

- 表单 22 字段（jsid_form binding td04Store）：jsid_aac002 公民身份号码 **QuickSearch（configId=tddx_tc90**，弹窗 4 列：姓名/身份证号码/单位名称/结算单元名称）选人→doSelectTc90（js:291-344）调 **PKG_工资发放.PRC_计算补偿金**(atc900,atb930,atd049) 3 入 8 出 `$` 串回填 19 字段；aac003/aac004/atb931/aab004/atb90y/atc90b/atc90i/atd044/aae019/aae020/aae036 只读，atd049/atd041/atd045/atd042/atd04a/atd043/atd04b/atd04c/aae002/aae013 可编辑。
- 按钮 4：jsid_query 已录入补偿金查询（→历史弹窗 :238-250）｜jsid_add 新增（resetForm :417-431 默认行 atc9p4='0'/aae114='0'/atc93d='0'/atd049='1'+经办三件）｜jsid_save 保存（:277-285 REQ-f779089b save）｜jsid_jsbcj 重新计算补偿金 **⛔挂而即死**（doJsbcj :335-377，:341 引用未定义 `row`→点击即 ReferenceError，02册 :321 在册+我方运行时硬证 §八）。
- doSet（:252-275，atd041/atd042 onChange）：**前端封顶算式** `月均=round(atd041/12)`、`atd043=min(月均×atd042, atd046×atd042)`；**:258 残留 `debugger;` 调试语句**（活代码内，生产 DevTools 开启时断点）。

### ②.2 主面 tab2 经济补偿金确认（TD04 列表）

- 条件区 3 件：qs_atb931 结算单元 QuickSearch（configId=**tdba_tb93**，弹窗 3 列：结算单元名称/单位名称/协议类别）＋jsid_aae036_b/e 经办日期从·至。
- 网格 22 列（固定 aac003/aac002＋主头 20：aac004/atd04c/atd049/atd041/atd045/atd042/atd04a/atd043/atd04b/atd046/atd044/atb931/aab004/atc90b/atc90i/atc9p4/aae013/aae019/aae020/aae036），多选，binding td04Store_no。
- 按钮 8＋1 死：jsid_import 批量导入（:432-457 →imp 弹窗，dialogData{atb930,atb931}，onComplete→doQuery1）｜jsid_query1 查询（doQuery1 :201-220，条件 `aae114='0'`，**非 leader 强制追加 `aae011=当前人`** :205-209，order atd040 asc）｜jsid_reset 重置（resetFormTab2 :222-236）｜jsid_print 打印确认单（:145-163，reportId=**10fdedb7-7637-4884-9bfc-ae0dfaedd76b**，para atb930+日期区间）｜jsid_del 删除（:106-143，**atc9p4='1' 已生成费用清单拦截**「被选中的经济补偿金信息有的已生成费用清单，无法批量删除!」→deleteSelectedRows+REQ-f779089b save＝**物理 DELETE TD04**（02册 :133）；confirm 文案「请确认是否删除此发票信息?」**:111 发票文案错挂**（复制搬运痕迹））｜jsid_confirm 确认（doConfirm :57-104，confirm「确认后将不能更改,是否确认?」→逐行置 AAE114='1'+经办五字段→REQ-f779089b save）｜jsid_print1 打印协议书（:165-182，reportId=**0d265e32-7293-481c-83eb-a469fe9596cc**，para atd040 单行）｜jsid_jsbcj1 重新计算补偿金 **⛔双重死**（:34 `domNode.style.display='none'` JS 隐藏＋doJsbcj1 :379-415 同样引用未定义 `row` 且 paraIn 参数序 `[atc900,atd049,atb930]` 与 doSelectTc90 `[atc900,atb930,atd049]` 2/3 位互换）。
- 死件：jsid_export（**:33 connect 注释态**＋doExport :38-56 死函数，reportId=efe54027-32fb-4df1-9af0-cd2e6c779d4d）。

### ②.3 导入弹窗（tddx_dialog_imp）

- 双页签：tab1 导入数据（jsid_grid_1，固定 ace10a/ace10b＋主头 12＝14 列；**码表错挂**：aac003→lemis_codelist_abp001、atd041→lemis_codelist_aae002、atd045→abp001）｜tab2 失败数据（jsid_grid_2，固定 2＋主头 13＝15 列；atd041→abp001）。
- 按钮 4：jsid_import 导入（`new lemis.imp.Import("td04_bp",{atb930,atb931})`→批次 ace100→**PKG_派遣批量导入.PRC_补偿金导入校验**(ace100)）｜jsid_commit 提交（checkIsHave `ace10a='3'` 门→**PKG_派遣批量导入.PRC_补偿金导入提交**(ace100,aae011)）｜jsid_close 关闭｜id_down 模板下载（specialExport1 module=td04_bp「经济补偿金导入模板」）。
- doQuery(ace100,flag) 双态回显：check→grid_1=ace10a'3'/grid_2='2'；commit→grid_1='1'/grid_2=in('0','2')（ace10a 四态与 tddg 同机）。

### ②.4 历史查询弹窗（tddx_dialog_query）

- 条件 7 件：atb931（like）/aab004（like）/aac003 姓名（like）/aac002（like）/aae114 审核标记（**页面自建本地码表 ac11DATA：0=未确认/1=已确认**，非服务端码表）/aae036 从（>=）/aae036_1 至（<+）。
- 结果网格 23 列（固定 aac003/aac002＋主头 21，含历史域 aae119（码表）/aae120/aae136/bbb001）。
- 按钮 6：jsid_query 查询（createCondition(jsid_form)→**REQ-470a3309**）｜jsid_reset｜jsid_del 删除（**aae114='1' 拦截**「已确认的数据不能删除!」→deleteSelectedRows+**REQ-6bf1ec41** save；getRow("td04Store_L",i) 以选中序直索引 store 行——与主面 doJsbcj1 同款索引写法）｜jsid_close｜jsid_print 打印确认单（reportId 10fdedb7 同主面，para atb930）｜jsid_print1 打印协议书（0d265e32 同主面，para atd040）。

### ②.5 旧 proc 实文（铁律1 双轨：实文复读＋e2e 实弹）

**PKG_工资发放.PRC_计算补偿金**（corpus :109226-109330；包生产 INVALID——移植证据=实文＋TdWageCases 逐段＋探针）：

| 段 | 旧行为（实文） |
|---|---|
| 形参 | 3 入（atc900/atb930/atd049）8 出（atb90y/atd044/atd041/atd04a/atd045/atd042/atd043/atd04b）+APCODE/ERRMSG |
| 补偿月数 | `MONTHS_BETWEEN(TRUNC(ATC90I,'mm'),TRUNC(ATC90B,'mm'))+1`→年=floor/12 月=mod 12；月>6→年+1，否则年+0.5；**封顶 24** |
| 工作年限文案 | `N年M个月`（年>0）/`M个月`；ATC90B 空→全 0+空串 |
| 12 月窗 | JSNY=ATC90I 当月；当月无 TC93 行→退一月；KSNY=JSNY-11 |
| 近12月收入 | `V_TC93_TC9AA` 窗内 `SUM(ATC93AA)-W4-W21-W33` |
| 平均月收入 | `ROUND(SUM/COUNT(DISTINCT AAE002),2)`——窗口零记录→**除零走 OTHERS** |
| 待通知金 | ATD049='1'→同窗再 SUM 一遍赋 `N_ATC93AA_LAST`（**变量名 LAST 实为窗口总和**；同句 `MAX(AAE002)` 算出的 N_MAX **死变量**）；ATD043+=待通知金 |
| 大写 | `F_PARSE_MONEY(N_LOWERMONEY=>ATD043, V_TRANSTYPE=>0)` |
| OTHERS | 文案 **「PKG_RCPQ_WY.PRC_GET_INFO调用出错，错误信息：…」——错挂 PRC_GET_INFO 名**（复制残留） |

新侧 TdWageCases.jisuanBuchangjin（:182-251）逐段一致：月数 floorDiv/floorMod+封顶 24（:207）/ATD044 文案（:208）/JSNY 退一月（:213-219）/KSNY-11（:220）/窗 SUM-COALESCE 三减（:228,240）/月均除零**显式「ORA-01476: 除数等于 0」且前缀同样忠实错挂 PRC_GET_INFO**（:186,:232）/待通知金同窗复算（:239-243）/parseMoney（:244）/HALF_UP scale2。R074 怪癖族全数在案。

**PKG_派遣批量导入.PRC_补偿金导入校验/提交**（pkg_paiqian_import.sql :8121-8309/:8310-8453；包生产 INVALID 三包之一——双轨证据=实文＋e2e_import_sys.py td04_bp 路 :282-340 实弹 51 断言）：

- 校验：AAC003 四 REPLACE 清洗（chr13/chr10/chr9/空格）→ATD049/ATD04C 码表→五金额格式→atd04b 大写回填→td04 查重（aae002+atc900）→ace10a 三态。
- 提交：user 查→内嵌调校验→`ace10a='3'` 循环→TC90 `MAX(atc900)` 子查询（按 atb930+aac003+aac002）→`INSERT INTO TD04 VALUES R_TD04`→失败分支 `V_MSG || '记录发票信息失败|' || SQLERRM`（**:8422 发票文案旧源实文在案**）→ace10a 终态+summary。

新侧 TdbpImportCases.checkCompensation（:2036-2090，四 REPLACE 逐字同 ：2038）/commitCompensation（:2093-2140，同构；INSERT TD04 显式 28 列，aae036=now() 占位第 25/28 无错位；**:2129 忠实继承「记录发票信息失败|」**）；Proc 注册 ：2922-2939 全名直映。

## 三、新系统

### ③.1 salary.js ⑥经济补偿金页签（:227-265＋模板 :470-500）

| 新侧元素 | 实现 | 通道 |
|---|---|---|
| 合同号 atc900 手输框 | tddxCalc 前置输入（:472） | — |
| 结算单元下拉 | settleUnits el-select（:474-477） | — |
| 重新计算补偿金 | tddxCalc（:254-265）→`/proc/PKG_工资发放.PRC_计算补偿金` | proc 直映 |
| 查询 | tddxLoad（:231-240）→`REQ-tddg_cont-Q`+store=td04Store_no（**注释自证**：「td04 无专页查询码: 通用 Q 码+显式 store 兜底(零新增后端)」） | interaction 通路 |
| 网格+行选编辑 | TD04COLS 10 列（atc900/aac003/aac002/atd041/atd045/atd046/atd042/atd043/atd044/aae002）+tddxPick（:241-244） | — |
| 保存 | tddxSave（:245-253）→`REQ-f779089b…` 整行 update | interaction 直映 |
| 批量导入（disabled） | note「已在 special.js 补偿金路(td04_bp)接线, 此处不重复」 | special.js :36-44 |
| 确认/删除/打印（disabled） | note「未接线: 确认=审核标记域/删除=逻辑删除铁律/打印=无后端(二阶段)」 | ④缺口 |

wb-dsf-tip 4 处全挂（menu=人才派遣管理›派遣费用管理›经济补偿金录入/确认，page=td/d/x tddx_cont）。

### ③.2 special.js 补偿金导入路（:36-44）

`{key:"td04", id:"td04_bp", label:"补偿金", sheet:"经济补偿金回盘", cols:10, head:1, check:"PRC_补偿金导入校验", commit:"PRC_补偿金导入提交"}`——专项五路之一，e2e_import_sys §7 实弹。

### ③.3 proc 对照（4 过程）

| 过程 | 旧源 | 新侧 | 判定 |
|---|---|---|---|
| PKG_工资发放.PRC_计算补偿金 | corpus:109226-109330 | TdWageCases:182-251 | 逐段一致（有意差异：除零旧=OTHERS 兜底、新=显式 01476 文案，前缀文案忠实） |
| …PRC_补偿金导入校验 | pkg_paiqian_import.sql:8121-8309 | TdbpImportCases:2036-2090 | 同构 |
| …PRC_补偿金导入提交 | pkg_paiqian_import.sql:8310-8453 | TdbpImportCases:2093-2140 | 同构（发票文案忠实继承） |

### ③.9 按键对应关系表（出生即带；键位口径=旧侧 21 活＋2 死＋1 死函数）

| # | 类 | 旧键位 | 新落点 | 判据 |
|---|---|---|---|---|
| P1 | ①直映 | jsid_save 保存（REQ-f779089b） | tddxSave 同 REQ 同通道 | 直映 |
| P2 | ②通路 | jsid_query1 查询（REQ-d33f26d8 专码） | tddxLoad（REQ-tddg_cont-Q+store 兜底） | 通路替换 |
| P3 | ②通路 | qs_atb931 结算单元 QS（tdba_tb93） | settleUnits el-select | 通路替换 |
| P4 | ②通路 | jsid_import 批量导入（主面，→imp 弹窗） | salary.js 按钮 disabled→special.js td04_bp 路转接 | 通路替换 |
| P5 | ②通路 | imp jsid_import 导入 | special.js 上传+校验 | 通路替换 |
| P6 | ②通路 | imp jsid_commit 提交 | special.js 提交（同过程名） | 通路替换 |
| P7 | ②通路 | imp id_down 模板下载 | special.js 模板路（e2e 覆盖） | 通路替换 |
| P8 | ③合并 | jsid_aac002 人员 QS 选人带出（doSelectTc90） | tddxPick 行选＋tddxCalc 手输 atc900 组合 | 合并 |
| P9 | ③合并 | imp jsid_close 关闭 | special 导入弹窗框架自带关闭 | 合并 |
| P10 | ④缺口→**已实施候验**（315 批） | jsid_add 新增（resetForm 默认行） | tddxAdd 七默认＋检索选合同弹窗（REQ-tdhm_cont-Q＋v_tc90_dzh2Store）＋tddxSave __state:'new'（SEQ_TD04_ATD040 发号） | 已实施候验（315 批摘池·回执 316·probe W2＋ui U3 落库验真·清册行随动） |
| P11 | ④缺口→**已实施候验**（315 批） | jsid_reset 重置（tab2） | tddxReset 条件清＋网格空不重查 | 已实施候验（315 批摘池·回执 316·resetFormTab2 :222-237 verbatim·ui U4·清册行随动） |
| P12 | ④缺口 | jsid_print 打印确认单（10fdedb7） | 新侧无报表后端 | 真缺口申报 |
| P13 | ④缺口 | jsid_del 删除（**物理 DELETE TD04＋atc9p4 拦截**） | 新侧无；接线时按铁律8 逻辑删改造＋发票 confirm 文案处置候裁 | 真缺口申报（含改造注记） |
| P14 | ④缺口→**已实施候验**（315 批） | jsid_confirm 确认（AAE114='1'+经办五件） | tddxConfirm 选中门→confirm→七件（aae114='1'＋oper 五件＋aae136）→REQ-f779089b | 已实施候验（315 批摘池·回执 316·probe W1 放行落库＋ui U1 门/U2 取消支·清册行随动） |
| P15 | ④缺口 | jsid_print1 打印协议书（0d265e32） | 新侧无 | 真缺口申报 |
| P16-P21 | ④缺口→**已实施候验**（299 批） | qry 弹窗面 6 键（查询/重置/删除/关闭/打印确认单/打印协议书，历史查询 aac003-aae136 23 列） | special.js 历史查询弹窗（23 列只读＋查询/重置/关闭实接） | 已实施候验（299 批摘池·清册 P16-P21 行随动·挂账：删除键=铁律8 §五池 P13 行·打印两键=P12/P15 reportId 族·不阻塞读面件） |
| P22 | ⑤新有 | —（旧侧仅 QS 选人） | atc900 手输框（tddxCalc 前置） | 新有旧无 |
| P23 | ⑥死 | jsid_jsbcj 重新计算补偿金 | 不继承（挂而即死：:341 未定义 `row`，运行时硬证 §八；02册 :321 在册） | 死面结案 |
| P24 | ⑥死 | jsid_jsbcj1 重新计算补偿金 | 不继承（JS :34 隐藏＋:391 同病＋参数序互换） | 死面结案 |
| P25 | ⑥死 | jsid_export＋doExport（:33 注释 connect＋:38-56 死函数，reportId efe54027） | 不继承 | 死面结案 |
| P26 | ⑥死 | 死 DS tb93Store＋td04Store_yes（JSP 引入未用） | 不继承 | 死面结案 |
| P27 | ⑥死 | doSet :258 `debugger;` 调试残留（活代码内） | 不继承 | 死面结案 |

**双向闭合自查**：旧活 21＝①1＋②6＋③2＋④12 ✓（④含 P10-P21 共 12 键位）；旧死 5 组（P23-P27）新侧均无痕迹 ✓；⑤1（P22）为新增入口 ✓。新侧 disabled 按钮的 note 均自证缺口归属，无静默缺失。

## 四、判定
- 〔**315 批回执 316：④P14/P10/P11 三行已实施摘池（池④波 5·tddx 三键：jsid_confirm 确认写面＝tddxConfirm 选中门→confirm「确认后将不能更改，是否确认？」→七件 aae114='1'＋oper 五件＋aae136→REQ-f779089b〔probe315 W1 放行落库＋ui U1 门/U2 取消支零写面〕；jsid_add 新增＝tddxAdd 七默认＋检索选合同弹窗（REQ-tdhm_cont-Q＋v_tc90_dzh2Store）＋tddxQsPick 回填 20 件＋PRC 计算 8 件＋tddxSave __state:'new'〔probe R3＋W2 落库＋ui U3 全链〕；jsid_reset 重置＝tddxReset 条件清＋网格空不重查〔resetFormTab2 :222-237 verbatim·ui U4〕·probe315 15/15＋ui315 25/25 双层实弹·清册三行随动）〕
- 〔299 批回执 300：④P16-P21 历史查询弹窗面已实施摘池＝1 行 6 键（删除键=铁律8 §五池·打印两键=P12/P15 reportId 族·挂账随行）〕

1. I030=tddx 三证合一成立（①02册 §7 :188-215 与我方实文逐键吻合；②DS 九件 rowSetName；③服务端 XML 五 REQ 通用通道），双副本 IDENTICAL。
2. 新侧 ⑥tddx 页签**已实接**（00-总表「未接(仅注释提及)」状态过时，本批精化）：计算/查询/保存三活落点＋导入转 special.js 通路＋④12 键位真缺口如实申报（确认/删除/打印×2/新增/重置＋历史查询弹窗面 6 键）。
3. 挂而即死双键（jsid_jsbcj 可见/jsid_jsbcj1 隐藏）静态+运行时双证坐实（§八 ReferenceError 硬证），02册 :321 前批考据正确，我方复核一致。
4. proc 面 4 过程（计算补偿金/导入校验/导入提交+历史查询 Q 通道）逐段对照一致；两源包（PKG_工资发放/PKG_派遣批量导入）均生产 INVALID，双轨证据成立（实文复读＋e2e td04_bp 路实弹）。
5. 有意差异 2 处如实登记：①除零——旧 OTHERS 兜底（文案错挂 PRC_GET_INFO），新显式 ORA-01476（前缀文案忠实继承错挂名）；②发票文案族——旧 doDel :111「请确认是否删除此发票信息?」＋旧提交 :8422「记录发票信息失败|」，新侧提交处忠实继承（:2129）、删除处未接线（P13，接线时 confirm 文案处置候裁）。
6. 删除＝物理 DELETE TD04（02册 :133＋deleteSelectedRows+save 实文）→铁律8 逻辑删改造清单登记（P13 注记），不顺手改。

## 五、隔离月实测

候隔离月批（174 §二.7）统一安排：tddx 保存→确认→（新侧逻辑删对照）链路＋导入 td04_bp 批次四态回显。

## 六、人工复测

- 旧侧：tab1 选人带出→改 atd041/atd042 观察 doSet 前端封顶→保存；tab2 选结算单元→查询（非 leader 验 aae011 过滤）→确认→打印确认单/协议书；导入弹窗全链（模板下载→上传→校验→提交→双网格回显）；历史弹窗 7 条件＋已确认删除拦截。
- 新侧：salary ⑥页签 计算/查询/保存；special 补偿金导入路。

## 七、R 核销与勘误申报

〔197 批 R063 补挂〔196 验收裁定①·双证标注式，随带勘误批 f〕：R063 真身属本册——证①盘点表 :74 全行＝「R063 | 工资域(04) | :40 | 一致 | 重算经济补偿金 | 写表金额状态 | 批1」；证②04链 :40 亲读＝tddx「重新计算」键·PRC_计算补偿金。两证互洽落挂；R063 于 tddb 错挂侧（195 批）摘除、本册补挂，登记册计数随动见 00-总表登记册 197 注。〕

**核销 3 行**（盘点表亲读行核）：

| R | 盘点表锚 | 内容 | 本批动作 |
|---|---|---|---|
| R062 | :73（04册 :39） | 经济补偿金网格+保存 | 本单核销（Ⅰ 类活映射 P1/P2/P8 落点） |
| R074 | :85（04册 :147） | 计算补偿金封顶 24/待通知金窗口 SUM/除零文案 | 本单核销（③.3 proc 对照逐段） |
| R251 | :262（11册 :54） | B5 td04 补偿金导入（通路替换） | 本单核销（②通路 P4-P7） |

**勘误申报 3 行**（R 号≠页归属连环第五例，继 I028→I139→I150→I030）：

| R | 错挂 | 盘点表真身 | 真主单 |
|---|---|---|---|
| R061 | I030 预挂 | :72＝04册 按单位计算平均工资（tdix） | **I064-tdix**（191 批已补挂 ✓；【191 批锚勘正：原记「04册 :38」系转述盘点表锚列未回源 04册核锚——:38 现文=tdic 段注记行，真锚=04册 §11 :151-161；I064 R 集定谳=R061/R073/R076，原 R060/R072 系旧版快照号错挂】） |
| R157 | I030 预挂 | :168＝08册 :54 tc07_bp（个人补退） | **I034-tddaf**（其 R 列现 R156/R192/R250/R281；注「参数漂移见发现6」随单核） |
| R192 | I030 预挂（I034 预挂亦错，候裁） | :203＝08册 :366 PKG_IMP_FZ TC90_IMP 对（:366；R191=:365 税收导入对相邻不混） | TC90_IMP 导入对域（R191 同族；真主候查 00-总表 R 总账，不代改） |

**随带件**（188 验收裁定落地）：00b:132 I027 行 R 列「R056、R057、R058、R059、R162」→**「R057、R058」**（标注式修正）。

## 八、运行时一证（8091 只读探针）

- 产物：`work/tddx_live_probe.json`＋`work/tddx_fix_probe.json`＋三截图（tddx_live.png/tddx_imp_dlg.png/tddx_qry_dlg.png）；脚本 `work/probe_tddx_live.py`＋`work/probe_tddx_fix.py`（JSESSIONID 会话 A59978CD）。
- **【190 批产物归属勘正，189 验收裁定】**：上列 imp 4/4＋verdict=true＋ReferenceError 硬证的**实际载体是 probe_tddx_fix.py**（初版 live 脚本 :89 实点段残留 `el.click()` 死写法——div 原生点击不触发 dijit connect 链，致 imp 枚举缺 `id_down` 前缀＋jsbcj 捕获系统性 null；189 回执 §六归属记载不确）。fix 逻辑已并回 live 脚本（dijit 直呼＋selector 补 `[id^="id_"]`）并**修复版复跑全绿 verdict=true**（`work/tddx_live_probe.json` 现为真证，189 验收方复跑覆盖件已被修复版取代）。
- 主面 tab1 4 键全活文案吻合（已录入补偿金查询/新增/保存/重新计算补偿金）＋表单 22 字段标签全数实读吻合＋jsid_aac002 QS 在案；tab2 8 键枚举齐＋**jsid_jsbcj1 visible=false（JS :34 隐藏实拍）**＋qs_atb931 在案。
- **挂而即死硬证**：`dijit.byId('jsid_jsbcj').onClick()` 直呼→同步抛 **`ReferenceError: row is not defined`**（调 proc 前抛出，零网络副作用，纯只读）。技法课：`el.click()` 原生点击 div 不触发 dijit connect 链，须 dijit 实例直呼（bgMask el.click() 课的 dijit 反例）。
- imp 弹窗 4 键全活（导入/提交/关闭/模板下载 id_down）＋双页签（导入数据/失败数据）在案；query 弹窗 6 键全活（查询/重置/删除/关闭/打印确认单/打印协议书）。
- console 噪音 12 条＝码表族 500（lemis_codelist_atd049/atd04c/aac004/atc9p4/getMultiCodeList，dojo.xhrPost 形状）——**188 批口径**：POST+真会话重放系服务级缺失=重放环境常态，不计 verdict。verdict=true（24/24 键位证据）。
