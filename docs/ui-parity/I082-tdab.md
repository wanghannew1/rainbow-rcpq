# I082-tdab 协议续签终/中止申请（B1 第 43 份·223 批·协议族）

> 项定位：旧 td/a/b/tdab_cont.jsp＋tdab_dialog_{xq,zz,detail}.jsp＋12 ds（cont 128 行·19 文件）｜新工作台 approval 页签「协议续签/中止」（approval.js st.tdab :67-70·loadTdab :259-271·openXq :272-290·openZz :287-301·tdbTerminate :303-319·openDet :320-325）。菜单：人才派遣管理→单位协议管理→协议续签终/中止申请（00-总表 :136·00b :62·R229）。
> 判定：**已接（查询腿 REQ-tdab_cont-tb90Store-Q 同号直用＋155/T5 行集过滤 verbatim 运行时铁证＋续签腿 xq 双码同号＋终/中止腿 155/T1 verbatim 复刻·R229 判词两半亲读复核维持）**——R229 母锚＝10册 :43 verbatim「一致（查询/续签服务/detail 腿）＋发现 5/6（行集过滤＋终/中止腿）」。判词三腿复核：①查询腿亲读维持——旧 doQuery :25 硬条件 `atb90p = '1' and atb90r='3'`+:26 REQ 码→新 loadTdab :266-268 同码同 store **probe213d 请求监听铁证 verbatim** `/interaction/REQ-tdab_cont-tb90Store-Q?store=v_ab01_tb90Store_1&page=1&pageSize=10&atb90p=1&atb90r=3`（155/T5 过滤参数 atb90p=1&atb90r=3 运行时在网）＋实弹 rows=10 pager 905=PG 过滤面 count 恰合（PG tb90 atb90p='1' and atb90r='3'=905 实测）；②续签服务腿亲读维持（10册 §2.4 服务端对齐旧 Java）＋发现 5 同族两步已随 155/T5 修复（continueAgreement :130-148：nextAtb903 :121-125 PG 方言转写旧 :378 HQL `to_char(sysdate,'yyyyMM')||lpad(nvl(max(substr(atb903,7))+1,1),4,'0')`＋oldTb90.atb90p="0" :148=旧 :381）；③detail 腿亲读维持（新 openDet :320-325 REQ-tdab_dialog_detail-tb90Store-Q tb90Store_detail＝旧 detail.js :31-32 同码·**旧 cont :111-129 注释死族 vs 新活键=修复面如实记**）。×真缺口＝doCancel 有效员工 HQL 门未随迁（②弱）＝立档 1。×发现 6（终/中止腿三处未随迁·行为面最重）已随 155/T1 修复闭案（openZz 载入腿 atb90u/atb90r='2'/bae 五要素/atb913 文案 :292-301＝旧 zz.js :41-48 verbatim＋tdbTerminate :303-319 TB91('14','2')＋atb90p='0' 单事务等价旧两段双存〔旧 :73-83 两段连环 saveWithOther 同码 Save·回调 :75 atb910 回写+:76 tb91.atb91z=tb90.atb900→服务端 terminateApply :199-204 终态一次达成 verbatim〕＋「直落 atb90r='4'」旧缺陷已废＝154 验收 T1）。×⑥死组＝cont :111-129＋:35 注释死申报不占行。〔299 批回执 300：②P4 **勘正摘池**＝判例③ 271 批已实现三证齐·立档前提失效（不入已实施计数·(a) 总数 164→162 联动）〕
> ③.9 计数：①1②1④1⑤1＝**4 行**（⑥死组申报不占行·立档 1＋修复面申报）。

## ① 项定位（三证）

- 旧：td/a/b/ 19 文件（cont.jsp/js 128 行＋dialog_xq/zz/detail＋tb90Store/v_ab01_tb90Store_1/tb90Store_xq/tb90Store_tmp/tb90Store_detail/tb91Store/ab01Store 等 12 ds）。菜单登记：10册 :43 R229 母锚 verbatim。
- 新：approval.js st.tdab（:67-70）＋00b :62（已接·R229）＋00-总表 :136（已接·approval.js:4 码注×66）。
- 双副本：td/a/b/ `diff -rq` **IDENTICAL 0 diff**（19 文件）。

## ② 旧系统全链（probe213＋probe213b 实拍·写键全不点）

**4 键全活** verbatim（btn_query「查询」/btn_reset「清空条件」/btn_confirm「**续签申请**」/btn_cancel「**终/中止申请**」＝label 与 connect 函数名 doConfirm/doCancel 错位如实记·probe keys 实拍）。查询实弹（probe213b dijit onClick 直呼修正后）：d_dataTr 14＋foot「共10条」（.60 快照·分页 10/页）＝**点击前 foot 共0条→点击后行集真装载**（首跑 el.click() 未触发 connect 行集未变之谜即此）。腿锚（cont 128 行全文＋三弹窗亲读）：:25 硬条件 `atb90p = '1' and atb90r='3'`（**行集过滤=155/T5 verbatim 母锚**）；:72 **doCancel 有效员工 HQL 门** `select count(*) from TC90 tc90,TB93 tb93 where tc90.atb930=tb93.atb930 and tc90.atb90r = '3' and tb93.atb900=`＋「不能进行终/中止操作」文案（开 zz 弹窗前的守卫）；xq 弹窗：:305/:311 ab01Store＋tb90Store_tmp 同挂 xq-Q 码+:316 「协议开始日期默认为上一次协议终止日期的第二天」+:322-332 addRow atb90p='1'/aae100="0"/atb90t='2'（续签）+/atb90r='1'（暂存）+:350-359 tb91 '12'/'2'+:378 atb903 HQL+:381 tmp atb90p='0'+:382-383 Update＋saveWithOther([tb91,tmp])；zz 弹窗：:41-48 载入即置 atb90u/atb90r='2'/bae011/017/022/019/020 五要素/bae036+:52-53 tb91 '14'/'2'（文案 doChangeAtb913 :16-22「…于…终/中止派遣协议，请审核」）+:68 atb91z=0+:72 atb90p='0'+:73-83 两段连环 saveWithOther 同码 Save；detail 弹窗 :31-32 REQ-tdab_dialog_detail-tb90Store-Q。

## ③ 新侧全链（approval.js tdab 键级）

loadTdab :259-271（REQ-tdab_cont-tb90Store-Q store=v_ab01_tb90Store_1＋`atb90p:"1", atb90r:"3"` :264-268 桥单 155/T5 注释 verbatim·**probe213d 请求铁证＋pager 905**）；openXq :272-290（REQ-tdab_dialog_xq-tb90Store-Q tb90Store_xq :276→REQ-tdab_dialog_xq-tb90Store-Update :283 `{new: base+form, …, atb90w: form.atb90w}` :284-286＝旧 :382-383 Update+saveWithOther 等值·服务端 continueAgreement :130-148 atb903 生成+oldTb90.atb90p="0"）；openZz :287-301（**155/T1 载入腿**：atb90u/atb90r='2'/bae011/017/019/020/022 五要素/atb913 文案拼接 :296-302 `${aab004}于${atb90u}终/中止派遣协议，请审核`）；tdbTerminate :303-319（**155/T1 提交腿**：REQ-tdab_dialog_zz-tb90Store-Save `{tb90: row+form, tb91: {atb911:"14", atb912:"2", atb913, …api.operBae()}}` :311-314＝旧 '14'/'2' verbatim·服务端 terminateApply :191-204 atb90r='2'/atb90p='0' 兜底强制 verbatim）；行级操作列「续签申请」「终/中止」按钮（probe213d btns 实拍·每行两键）；openDet :320-325（修复面如实记）。

## ④⑤ 发现 5/6 复核段（R229 判词本体亲读·单列必备）

**发现 5 原文**（10册 :246-249 verbatim 要旨）：行集——旧 doQuery 硬过滤 :25→旧行集 899 行，新（期）无过滤→925 行（差 26 行）属页面级硬过滤建议预置候裁＋续签腿同族两步（atb903 HQL 生成 xq.js:378＋原协议 atb90p='0' :381）未随迁。**复核定谳**：当年属实→**155/T5 修复随迁**（loadTdab atb90p/atb90r 预置＋continueAgreement 两步·probe213d 请求参数 atb90p=1&atb90r=3 运行时铁证＋pager 905=过滤面恰合·10册 期 899/925 两数 vs 今日 905/936＝同源行集两库快照漂如实记非矛盾）——判词闭。**发现 6 原文**（10册 :251-255 verbatim 要旨）：终/中止腿三处未随迁（载入五要素＋TB91 '14' 行＋atb90p='0'）→（期）rows 整行直落 atb90r='4' 无 TB91＝跳过审核环节·行为面最重＋「'4' 值语义旧侧未见」候考。**复核定谳**：当年属实→**155/T1 修复随迁**（openZz 载入腿＋tdbTerminate TB91 '14'/'2'＋atb90p='0'＋直落 '4' 已废·服务端 terminateApply atb90r='2' :44 兜底）＋「'4' 语义」半以 **154 验收定谳值域勘正**（10册 §5 ATB90R 行 verbatim 在册：'4'=审核不通过（非终态）·旧四 dialog doSave atb912='4' 支 verbatim 佐证）——判词闭·无残留立档。

## ⑥ R 行核销

- **本册核销＝R229**（盘点表 :240 verbatim `| R229 | 审批面(10) | :43 | 一致（查询/续签服务/detail 腿）＋发现 5/6（行集过滤＋终/中止腿） | 协议续签/中止(tdab) | 结合部 | 批1 |`）——锚 :43＝10册 表行 13 协议续签/中止。判词三腿＋两发现亲读复核维持（④段）＋发现 5/6 以 155/T1/T5 修复随迁闭案。
- 00b :62/00-总表 :136 判定列本批键级精化（码注×66→查询腿请求铁证＋155/T1/T5 复刻口径）。

## ⑦ 真缺口立档（③.9）

| ③.9 | 池 | 内容 | 锚 |
|---|---|---|---|
| ②P4→**勘正摘池**（299 批判例③·不入已实施计数） | 查询面池（弱） | **doCancel 有效员工 HQL 门未随迁**（旧 cont :72 `select count(*) from TC90 tc90,TB93 tb93 where tc90.atb930=tb93.atb930 and tc90.atb90r='3' and tb93.atb900=` count=0 时「不能进行终/中止操作」拒开 zz 弹窗 vs 新 openZz :287 无门＋服务端 terminateApply :201-204 无 count 门亲读实文＝旧守卫面缺·行为差异=无有效员工协议亦可开终/中止申请） | cont.js :72 verbatim＋TdaProtocolCases.kt :201-204 亲读→**299 批勘正摘池三证**＝①新实文 approval.js :445-463 openZz count 门在册〔271 修复批#2②·:461 文案 verbatim〕②旧 :72/:74/:76 亲读③勘正根因＝223 立档锚陈旧；另「count=0 拒开」系误记勘正随记（门=有有效员工方可开）〔清册 ②P4 行随动〕→**299 批勘正摘池**：立档前提失效三证＝①新实文 approval.js :445-463 openZz count 门在册〔271 修复批#2②·:461 文案 verbatim〕②旧 :72/:74/:76 亲读③勘正根因＝223 立档锚陈旧；另「count=0 拒开」系误记勘正随记（门=有有效员工方可开）〔清册 ②P4 行随动〕 |
| ⑤1 | —（不立档） | 进页自动查询形制（旧无自动查询 safe·新点击页签即 loadTdab）＋label/函数名错位如实记＋detail 修复面＋行级操作列形变如实记 | — |

## ⑧ ⑥死组申报（不占行）

tdab_cont.js :111-129 **detail 入口注释死族**（doFormatter/openDialog 注释块＝旧 detail 弹窗前端死件·新 openDet 活=修复面对照）＋:35 注释死 setValue('3')；debugger 残迹域如实记。

## ⑨ probe213 运行时一证（只读·写键全不点）

verdict=true：旧 tdab 主面（4 键 verbatim 实拍＋**查询实弹 dijit onClick 直呼→d_dataTr 14＋foot「共10条」**＝.60 快照装载面·btn_confirm/btn_cancel 弹窗写面全不点＋必录门无（旧 doQuery 无 validate 门·与 tdca 有门形制差如实记）＋funcs 5 全 function）；新 8080 approval 页签点击法（probe213d）：rows=10＋pager 905＋9 列头 verbatim（atb900/aab004/atb903/atb904/atb905/atb907/atb90r/aae100/操作）＋行级「续签申请/终/中止」btns 实拍＋**请求监听 REQ-tdab_cont-tb90Store-Q?store=v_ab01_tb90Store_1&page=1&pageSize=10&atb90p=1&atb90r=3 verbatim 在网**＋pgerr 0。PG 实测：tb90 atb90p='1' and atb90r='3'=905 行（过滤面恰合 pager）·tc9w=34,615 行（对照域）。证据＝work/probe213_live.json＋probe213b_live.json＋probe213d_live.json＋work/tdab_live.png＋tdab_query2.png＋new8080_ap_tdab_tab.png。

## ⑩ 错配专条＋三层存活性

tdab 卷 grep `tdac\b`（词边界）**零命中**；三卷 grep `azaa\|azab\|azba\|azbb` 零命中。三层：键层＝4 键全活实拍（无隐藏键）；connect 层＝:111-129/:35 注释死已申报其余活；REQ registry 层＝REQ-tdab 七码（:9464 detail-Q/:9475 cont-Q/:9491 xq-Q/:9505 xq-Save/:9519 xq-Update/:9533 zz-Q/:9547 zz-Save）registry 全在册＋cont-Q probe213d 请求实弹。**tdac↔tdab 近名互锁**（223 单 §三专项）：tdab 卷零 tdac＋tdac 卷零 tdab 字面（终/中止列名命中系本域合法）＋tdca 卷零两者＝三卷互锁全过。
