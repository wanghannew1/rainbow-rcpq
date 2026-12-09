# I083-tdac 协议信息变更申请（B1 第 42 份·223 批·协议族）

> 项定位：旧 td/a/c/tdac_cont.jsp＋tdac_dialog_query.jsp（cont 525 行＋7 ds 含 tb92Store·11 文件）｜新工作台 approval 页签「协议变更申请」（approval.js st.tdac :71-73·loadTdac :327-335·pickTdac :333-352·tdacCommit :349-370）。菜单：人才派遣管理→单位协议管理→协议信息变更申请（00-总表 :137·00b :63·R230）。
> 判定：**已接（查询腿 REQ-tdac_cont-tb90Store-Q 同号直用＋提交腿 155/T3 三写复刻 verbatim·R230 判词两半亲读复核维持）**——R230 母锚＝10册 :44 verbatim「一致（查询腿同实体）＋发现 7（提交键不可达）」。判词两半复核：①「查询腿同实体」半亲读维持——旧 v_ab01_tb90Store/tb90Store_tmp 两 ds 均 TB90（两 ds.js :17）＋新 loadTdac store=tb90Store 同 TB90（**probe213d 请求铁证 verbatim** `/interaction/REQ-tdac_cont-tb90Store-Q?store=tb90Store&page=1&pageSize=10`＋实弹 rows=10 pager 936）；②「发现 7（提交键不可达）」半当年属实已闭——发现 7 判词本体亲读（10册 :263-267：tdacCommit rows=TB90 形状挂 tb92Store 通道 pk=atb920 取不到→必抛「修改行缺少主键」UpdateExecutor.kt:80-81＝键实弹不可用）→**桥单 155/T3 修复随迁**（done/20261205-155-agreement-approval-chain-repair.md :40 实证）：新 tdacCommit :349-370 改挂定制服务＝TB92 变更行＋TB91('13','2') 审核行＋TB90 atb90r='2' 三写一事务（REQ-tdac_cont-tb92Store-Save :358＋服务端 TdaProtocolCases.changeCommit :296-355·旧 doConfirm :341-365 复刻 verbatim）·**发现 7 附属「approval.js:579 note『AB01 组别 HQL 门在过程内』与路由事实不符」半在 155/T3 后已过时＝note 属实化**（155 后通道=changeCommit 定制 proc·AB01 组别门=服务端直查 AB01 等值替代 :350 附近·I081 发现 4 同款形制·213 批精化口径如实记）。×真缺口＝QS 预置过滤未随迁（②弱）＋atb913 文案缺登记（④弱）＝立档 2。×形状差异＝旧「协议选择→变更三组表单」流（审批.md 无结果列表登记·10册 :44 注记维持）→新 TB90 全量网格＋行选＝工作台化。×⑥死组＝connect 注释死 8 处申报不占行。×行锚漂＋5 归对账批（10册 期 :342/:345/:352/:356→实文 :347/:350/:357/:361·probe213 cat -n 实钉）。〔299 批回执 300：②P4 QS 预置过滤已实施摘池（非 leader 零过滤修复面如实申报候裁）〕
> ③.9 计数：①1②1④1⑤1＝**4 行**（⑥死组申报不占行·立档 2）。

## ① 项定位（三证）

- 旧：td/a/c/ 11 文件（cont.jsp/js 525 行＋dialog_query＋v_ab01_tb90Store/tb90Store_tmp/tb90Store_grid/tb90Store_query/tb92Store 等 7 ds）。菜单登记：10册 :44 R230 母锚 verbatim。
- 新：approval.js st.tdac（:71-73 `tdac: { rows: [], busy: false, sel: null, form: {}, au: { atb911: "13", atb912: "2", atb913: "" } }`）＋00b :63（已接·R230）＋00-总表 :137（已接·approval.js:4 码注×51）。
- 双副本：td/a/c/ `diff -rq` **IDENTICAL 0 diff**（10 文件）。

## ② 旧系统全链（probe213 实拍·写键全不点）

QS 面 8 键实拍：qs_1＋jsid_form 五条件 verbatim（单位名称/协议类别/协议编号/协议类型/协议状态）＋jsid_tb93「结算单元」＋btn_confirm「提交到审核」＋btn_reset「清空页面」·**无结果列表**＝10册 :44「旧页无结果列表登记」probe 印证。腿锚（sed/cat -n 实钉·10册 期锚漂+5）：:16 QS 预置过滤 `atb90r <> '5' and atb90p <> '0' and aae100='1'`；:44-61 resetForm（tb90tmp 空 addRow＋tb92 reset＋addRow＋tb91 '13'/'2'）；qsSelect :66-143 四支状态守卫（'1'暂存/'2'提交审核/'3'审核通过（生效）/'4'审核不通过（打回）·:76-77 `'3' || '审核通过（生效）'` verbatim）＋:95-111 变更前值 _ 后缀列拷贝（tb90Store_tmp→tb92Store）；提交段：:330 atb920 已提交守卫「该变更信息已经提交，不能再次提交。」＋:347 tmp atb90r='2'＋:350-355 **AB01 组别 HQL 门** getValueByHql `select aab00e,aab004 from AB01 where aab001=`＋:357-365 REQ-tdac_cont-tb92Store-Save 两段连环 saveWithOther [tb91Store, tb90Store_tmp]；dialog_query :60 硬条件 `aae017 = '"+aae017+"' and atb90p = '1'`。funcs 5 全 function（qsSelect/doConfirm/resetForm/page_init/doAddTb93）。

## ③ 新侧全链（approval.js tdac 键级）

loadTdac :327-335（REQ-tdac_cont-tb90Store-Q store=tb90Store·probe213d 请求铁证＋pager 936=PG tb90 全量恰合）；pickTdac :333-352（**TB92COPY 13 列/TB92CHG 10 列**＝旧 qsSelect :95-111 _ 后缀拷贝复刻·probe213d labels 实拍 aab004_/atb90y_/atb90aa_/atb90ab_/atb905_/atb906_/atb907_/atb90a_/atb90b_ 后缀族可视＋btns「提交到审核/查询/高级查询」）；tdacCommit :349-370（**155/T3 三写一事务**：TB92 变更行＋TB91 `atb911:"13", atb912:"2"` ＋TB90 atb90r='2'＝旧两段双存单事务等价·TB92CHG.forEach(c=>tb92[c]=form[c]||null) :357）；高级查询 tdacQueryDlg :372-381（qq 通路·旧 tb90Store_grid 同实体）。atb913 文案：st.tdac.au atb913:"" :71 空（真缺口④）。

## ④⑤ 发现 7 复核段（R230 判词本体亲读·单列必备）

**发现 7 原文**（10册 :263-267 verbatim 要旨）：tdacCommit rows=TB90 形状行挂 tb92Store 通道（pk=atb920）→UpdateExecutor modified 分支取不到 atb920→**必抛「修改行缺少主键」**（UpdateExecutor.kt:80-81·代码路径+元数据主键实查代证如实申报）＋旧提交腿三 store（TB92+TB91 审核行+TB90tmp atb90r='2'）与 AB01 组别 HQL 门均无对应＋:579 note「AB01 组别 HQL 门在过程内」与路由事实不符。**复核定谳**：①「键不可达」半当年属实→**155/T3 修复随迁**（母单实证 done/20261205-155 :40·tdacCommit 现挂 REQ-tdac_cont-tb92Store-Save 定制服务三写一事务=TdaProtocolCases.changeCommit :296-355·旧 doConfirm :341-365 三 store＋组别门全对齐）——判词闭；②「note 与路由事实不符」半：155/T3 后通道=定制 proc（**AB01 组别门=服务端直查 AB01 等值替代**·I081 发现 4 同款「透传腿未随迁由服务端直查等值替代」口径 213 批精化在案）→note 现属如实——判词闭（以 155 后实文为准）。两个半均闭·无残留立档。行漂+5（:342→:347/:345→:350/:352→:357/:356→:361）归对账批申报。

## ⑥ R 行核销

- **本册核销＝R230**（盘点表 :241 verbatim `| R230 | 审批面(10) | :44 | 一致（查询腿同实体）＋发现 7（提交键不可达） | 协议变更申请(tdac) | 结合部 | 批1 |`）——锚 :44＝10册 表行 14 协议变更申请。判词两半亲读复核维持（④段）＋发现 7 以 155/T3 修复随迁闭案。
- 00b :63/00-总表 :137 判定列本批键级精化（码注×51→查询腿请求铁证＋155/T3 三写一事务口径）。

## ⑦ 真缺口立档（③.9）

| ③.9 | 池 | 内容 | 锚 |
|---|---|---|---|
| ②P4→**已实施候验**（299 批） | 查询面池（弱） | **QS 预置过滤未随迁**（旧 :16 `atb90r<>'5' and atb90p<>'0' and aae100='1'`→新无 preset＝probe 实弹 pager 936 全量恰证·差=旧过滤面剔除行·hcc dstatus 预置〔I043 P3〕/tdaa 面同族先例） | cont.js :16 verbatim＋probe213d |
| ④P4 | 界面件池（弱） | **atb913 审核文案缺登记**（旧提交腿 doChangeAtb913 :16-22 文案模板「…于…变更派遣协议，请审核」族 vs 新 st.tdac.au atb913:"" 空·I065 三件套缺写/I082 zz 腿同锚族·154 发现 7 之 3 同族先例）〔**勘误批 q①标注式勘正（225 验收裁准·原文口径留痕）：本行引文跨页错引勘正＝doChangeAtb913 :16-22 系 tdab_dialog_zz.js 函数（文案 :20「终/中止派遣协议，请审核」族＝I082 zz 腿专属·亲读 :16 函数头/:20 文案）；tdac atb913 文案真身＝tdac_cont.js :136（doConfirm 链选行回调嵌套段 verbatim `…aab004+"于"+…+"变更派遣协议,请审核。"`）；cont.js :16 实系 QS 预置过滤行（②P4 锚·一锚两用系本行错挂成因·②P4 行引 :16 维持正确）。缺口实体不动（approval.js :71 空＋:352 缺登记两锚维持·真缺口本行维持）**〕 | approval.js :71＋cont.js :136（勘正后真锚·原 :16-22 系跨页错引） |
| ⑤1 | —（不立档） | 「协议选择→三组表单」流→全量网格工作台化＋行锚漂+5 归对账批＋行级按钮族→操作列形变如实记 | — |

## ⑧ ⑥死组申报（不占行）

tdac_cont.js connect 块注释死 8 处（page_init 连挂区 ·probe 静态面 funcs 全 function 但连接注册注释死·行为面=相应入口死键·如实记不搬）；debugger 残迹域如实记。

**勘误批 q③ 注记（225 单 §三.3·只注记勿改码）**：approval.js :292-294 注释「旧 :19-25 doChangeAtb913」系行号漂——tdab_dialog_zz.js 实文 doChangeAtb913 函数头＝**:16**（文案 :20·亲读 cat -n 实钉）；同注释「doQuery :43-49」锚复核＝**:43-49 恰合**（bae 五要素 setValue 族 verbatim·:41-42 atb90u/atb90r 在其前）＝注释两锚一对一漂·漂者仅 :19-25→:16-22 一处·**勿径改新仓代码**（225 单明示）·真锚以本册勘误批 q① :136 为准。

## ⑨ probe213 运行时一证（只读·写键全不点）

verdict=true：旧 tdac QS 面（8 键 verbatim＋五条件＋无结果列表＝10册 注记 probe 印证＋funcs 5 全 function·btn_confirm「提交到审核」写键不点）；新 8080 approval 页签点击法（probe213d）：rows=10＋pager 936＋9 后缀 label＋btns 3＋**请求监听 REQ-tdac_cont-tb90Store-Q?store=tb90Store verbatim 在网**＋pgerr 0（tdacCommit 写键不点）。证据＝work/probe213_live.json＋probe213d_live.json＋work/tdac_live.png＋new8080_ap_tdac_tab.png。

## ⑩ 错配专条＋三层存活性

tdac 卷 grep `tdab\|续签\|中止` 逐条判明：tdab 字面**零命中**；「终/中止」命中 6 条全系 v_ab01_tb90Store.ds.js :383-:423 TB90 atb90w 系列固有列 label（终/中止解除日期/原因/经办人代码/经办机构代码/经办日期/经办人）＝**本域合法列名非误引**。三卷 grep `azaa\|azab\|azba\|azbb` 零命中。三层：键层＝QS 面 8 键全活实拍；connect 层＝注释死 8 处已申报其余活；REQ registry 层＝REQ-tdac 三码（:9980 dialog_query-Q/:9992 cont-tb90Store-Q/:10006 cont-tb92Store-Save）registry 全在册＋两码 probe213d 请求实弹。
