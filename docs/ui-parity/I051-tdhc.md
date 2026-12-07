# I051-tdhc 工资查询（B1 第 47 份·229 批·工资统计域查询面·R195）

> **勘误批 t1（230 验收新发现 F·231 单随落·标注式原文不动加注）**：④P4 列族细节三错更正——①分母：~~12/42~~→**12/180**（PG information_schema tc93=**180 列**＋复算按钮「字段(12/180)」verbatim 双证·42 无出处）；②真渲染默认 12 列＝**baz001/baz002/atc930/atb900/atc900/aab001/aab004/atb930/atb931/atc931/atc932/atc937**（复算截图网格 10 行实数据＋ths[12..23] 两行式表头 verbatim）·原 probe216 ths[0..11]（atc0a0/aae002 族）系**字段面板隐藏元数据表首 12 伪默认**（原版截图「暂无数据」＝响应未及渲染即 capture·probe 课）；③交集 ~~2~~→**3**（atb931/atc931/atc937）·旧列缺席 ~~5~~→**4**（aac003 姓名/aae002 累计计税年月/atc93z1/atc93c）·新增 9（baz001/baz002/atc930/atb900/atc900/aab001/aab004/atb930/atc932）。**④P4 立档 1 行·池④弱·不翻案**（7 旧列仅 3 在默认＝漂移实体更成立）。probe 课附注：网格未渲染时 `.el-table th` capture 语义=面板元数据表非网格默认——后续 probe 取网格默认列须待响应渲染完成（等待首行/total）再 capture（probe217 已落实）。
> 项定位：旧 td/h/c/ **4 文件**（tdhc_cont.jsp 114 行＋tdhc_cont.js 25 行＋双 ds：tc93Store_form/tc93Store_grid **两 ds :17 同 rowSetName T.TC93**〔两 ds :17 各自 verbatim＝I035/I063 先例同款同表同行集〕·**页面极简**：2 键 6 条件网格 fixed2+header5=7 列 toolbar 空=无导出·无写键无弹窗）｜新工作台 **query 页 TABS 配置驱动 hc 页签**（query.js :16-:17 `{ key:"hc", label:"工资查询", page:"派遣工资 tdhc_cont", note:"TC93 工资行查询(SERVICE)", sort:"aae036", q:"REQ-271a67cf883f44e9977fdb56562f1b25" }`·**q 键系真实配置消费非码注**〔I063 同款 152 波形制〕·通用网格动态列 12/42）。菜单：人才派遣管理→统计查询→工资查询（09册 :23 行 2·00b）。worklist 位 45：`{"in":"I051","code":"tdhc","n":1,"title":"工资查询","risk":"结合部","vols":["09","12"],"rns":["R195"]}`。
> 判定：**已接（查询腿同号直用·R195 判词域维持×列族漂移立档）**——R195 判词本体亲读（盘点表 :206 verbatim＋09册 :23 母锚行 2）＝判词域＝查询腿。查询腿亲读：旧 doQuery :7-16（:8 **form 条件并挂** getDS("tc93Store_grid").setCondition(getDS("tc93Store_form").createCondition("form_1"))＋:9 useTableAlias(false)＋:10 pageSize 10＋:11 **setOrder("atc930 asc")**＋:12 setInteraction **REQ-271a67cf883f44e9977fdb56562f1b25**＋:13 query→grid_1 绑定）↔ 新 TABS hc.q **同号直用**（registry/interactions.json page=tdhc_cont.jsp·type Q·method query·**stores [tc93Store_form,tc93Store_grid] 两支全族在册**＝新旧同族·无 store pin 候选链＝09册 :23 新侧实弹路由登记「tc93Store_form/TC93（同表，store 名不同）」·QueryExecutor 按 stores 解析零新增后端）＋probe216 运行时铁证 `/interaction/REQ-271a67cf883f44e9977fdb56562f1b25?page=1&pageSize=10&sort=aae036&order=desc` verbatim＋PG 实测 tc93 **1,223,501 行**＝新 API total 恰合全量 safe。×真缺口＝立档 1（④P4×1）：**④P4 列族漂移**（旧 grid_1 7 列〔fixed2: aac003 姓名/atb931 结算单元名称＋header5: atc931 工资年月/aae002 累计计税年月/atc937/atc93z1/atc93c〕vs 新动态列默认勾选 12 列〔字段(12/42)·probe216 ths 12 实拍：atc0a0 主键/aae002/atc900/atb930/atb931/aab001/aab004/aaa030/aaa031/aaa020/aaa021/aaa001〕＝交集仅 aae002/atb931 两列·**旧 5 列 aac003/atc931/atc937/atc93z1/atc93c 新默认族无**（TC93 42 列元数据 wb.qcols 可勾选＝动态列面板通用能力如实记·I038-tdhm 12/192 同款④P4 口径）〔**230 验收勘误批 t1 更正：分母应 12/180（PG tc93=180 列＋复算按钮 verbatim 双证）·真渲染默认 12 列=baz001/baz002/atc930/atb900/atc900/aab001/aab004/atb930/atb931/atc931/atc932/atc937·原 ths[0..11] 系字段面板隐藏元数据伪默认（响应未及渲染即 capture）·交集应 3（atb931/atc931/atc937）·旧列缺席应 4（aac003/aae002/atc93z1/atc93c）·④P4 不翻案**——详见册头勘误批 t1 段〕。×⑤1＝排序形变（旧 doQuery :11 setOrder("atc930 asc") 流水号升序 vs 新 TABS sort=aae036&order=desc 通用排序·probe216 铁证）＋条件族 6→通用形制（旧 6 条件：atb931 like/atc931 >=/atc931_1 <=/aac003 like/aae002 >=/aae002_1 <= vs 新通用组合条件行「条件列/值/匹配」·TABS 全族一致非专属缺口）＋进页无自动查询 safe **两侧同款**（旧 page_init :1-6 只 connect+resetForm 不调 doQuery·probe216 旧 reqs 零 interaction＋新点击页签才查）＋toolbar 空=无导出两侧同款＋**tdhc 同名异注记**（td/h/c/tdhc 工资查询页≠报表 tdhc_工资表.rdx〔PKG_RCPQ_TJ.FUN_工资表 TABLE() 直出·12册 :55/:309 同名异实证〕·FUN_工资表孤儿报表系 12册 发现 5 已裁决「前端零键·有意差异」不属本册缺口如实记勿吸）。×⑥死组＝cont :23-:24 aae036 预填注释死两行（申报不占行·:9 useTableAlias(false) 活）。
> ③.9 计数：④1⑤1＝**2 行**（立档 1·⑥死组申报不占行）。

## ① 项定位（三证）

- 旧：td/h/c/ 4 文件（2 ds＋cont jsp/js·**hc 两字母短码 word-boundary 从严考据**：grep -rlnw "tdhc" 全域仅 td/h/c/ 4 文件＝集外零·边界干净〔`hc` 子串极易误吸 tdhcc——word-boundary -w 从严·work/mg_hc_oob.txt 0 行真值〕）。菜单登记：09册 :23（行 2）＋05-统计查询.md:167〔09册 证①登记页名〕。
- 新：query.js TABS hc 项（:16-:17）＋00-总表。
- 双副本：**rainbowpq/work/rcpq_backup_20261126_pre_fresh**（229 单 §二.4 驳回裁准形制·18,385 文件·diff -rq td/h/ 留痕见 ⑩）。

## ② 旧系统全链（probe216 实拍·写键全不点）

**connect 2 条全录**（tdhc_cont.js page_init :1-6）：btn_query onClick doQuery :3＋btn_reset onClick resetForm :4＝**2 条全活**（:5 resetForm() 进页调用＝仅清表单非查询）。**键族 2 键**（jsp 实拍）：btn_query 查询 :89＋btn_reset 重置 :90。**probe216 实拍**（work/probe216_live.json＋p216_old_tdhc.png）：btns 2 verbatim「查询/重置」＋labels 7＋flds 30＋gridRows 9（骨架口径·215 课②）＋funcs doQuery=function/page_init=function（doReset=undefined 系探针名单模板族名·页面实际函数名=resetForm 源码 :17·如实记）＋**reqs 零 interaction＝进页无自动查询 safe**＋pgerr 0。腿锚：doQuery :7-16 全录（:8 form_1 条件并挂 grid＝表单条件传网格机制＋:11 setOrder atc930 asc＋:12 REQ＋:13-15 query 回调 grid 绑定）；resetForm :17-25（form reset＋addRow({})＋bind＋grid reset＋:23-:24 aae036 预填注释死）。**条件族 6 字段**（jsp :36-:84）：atb931 结算单元名称 like＋atc931 工资开始年月 >=＋atc931_1 工资结束年月 <=＋aac003 姓名 like＋aae002 累计计税开始年月 >=＋aae002_1 累计计税结束年月 <=＝全可选无必录门。**列族 7 列**（jsp :94-:106）：fixed 2（aac003/atb931）＋header 5（atc931/aae002/atc937/atc93z1/atc93c）＋toolbar 空 :106＝无导出·selection single。

## ③ 新侧全链（query.js TABS hc 页签键级·probe216 实拍）

TABS hc 项 :16-:17 verbatim（key hc/label 工资查询/page 派遣工资 tdhc_cont/note TC93 工资行查询(SERVICE)/sort aae036/q REQ-271a67cf883f44e9977fdb56562f1b25·无 preset 无 save＝写腿零且旧亦无写键）＋通用网格动态列（字段(12/42)·wb.qcols localStorage 族）＋wb-pager＋通用组合条件行。**probe216 实拍**（p216_new_hc.png）：tabhit true＋reqs 铁证 `/interaction/REQ-271a67cf883f44e9977fdb56562f1b25?page=1&pageSize=10&sort=aae036&order=desc` **verbatim**（TABS sort 驱动通用排序）＋ths 12 列实拍＋btns「查询/清条件/字段(12/42)/高级条件」＋gridRows 0（新侧 el-table 无 grid class＝选择器形状差·215 课②·行集以 reqs+API total 为准）＋pgerr 0。registry/interactions.json：REQ-271a67cf（page=tdhc_cont.jsp·Q·query·**stores [tc93Store_form,tc93Store_grid] 两支全族**＝新旧同族·同 rowSetName T.TC93 safe）一码在册＝新侧消费（q 键）·无他码（页面极简无写腿无弹窗＝registry 零备码）。

## ④⑤ R195 判词复核段（判词域=查询腿·单列必备）

- **判词本体两处亲读**：盘点表 :206 verbatim `| R195 | 查询面全图(09) | :23 | 一致 | 工资查询(hc) | 结合部 | 批1 |`；09册 :23 母锚 verbatim（行 2）＝`| 2 | 工资查询(hc) | td/h/c/tdhc | 工资查询（05-统计查询.md:167） | tc93Store_grid→TC93（tc93Store_grid.ds.js:17；form.ds.js:17 同实体） | REQ-271a67cf…（tdhc_cont.js:12） | tc93Store_form/TC93（同表，store 名不同） | 一致 |`。
- **判词「一致」落点三锚亲读复核维持**：①REQ 码＝doQuery **:12** setInteraction REQ-271a67cf883f44e9977fdb56562f1b25 与 09册 :23「REQ-271a67cf…（tdhc_cont.js:12）」verbatim 恰合＋新 TABS hc.q 同号直用＋probe216 运行时 URL 铁证；②store＝tc93Store_grid→TC93（tc93Store_grid.ds.js :17 rowSetName T.TC93 verbatim 亲读＋tc93Store_form.ds.js :17 同 rowSetName「form.ds.js:17 同实体」恰合＝双 ds 同表同行集·09册 已预登记新侧路由 tc93Store_form＝候选链 safe）；③判词域分记＝09册 :23 只登记查询通路（一行表行无写腿语）＝列族漂移/排序形变系**判词域外如实立档**（同 R007/R200/R227 判词域外分记口径·非判词矛盾）。

## ⑥ R 行核销

- **本册核销＝R195**（盘点表 :206 verbatim 见 ④段）——判词「一致」亲读复核**维持**（三锚全恰合）＋**worklist 位 45 rns ["R195"] 维持零勘正**。
- 00-总表判定列键级精化＋00b 判定列随精化（229 批）。

## ⑦ 真缺口立档（③.9）

| ③.9 | 池 | 内容 | 锚 |
|---|---|---|---|
| ④P4 | 界面件池（弱） | **列族漂移**（旧 grid_1 7 列 fixed2+header5〔aac003/atb931＋atc931/aae002/atc937/atc93z1/atc93c〕vs 新动态列默认 12/42〔atc0a0/aae002/atc900/atb930/atb931/aab001/aab004/aaa030/aaa031/aaa020/aaa021/aaa001〕＝交集仅 aae002/atb931·旧 5 列新默认族无·TC93 42 列元数据 wb.qcols 可勾选＝I038-tdhm 12/192 同款④P4 口径）〔**t1 更正：分母 12/180·真默认 12 列=baz001/baz002/atc930/atb900/atc900/aab001/aab004/atb930/atb931/atc931/atc932/atc937·交集 3（atb931/atc931/atc937）·旧列缺席 4（aac003/aae002/atc93z1/atc93c）·新增 9·立档不翻案**〕 | tdhc_cont.jsp :94-:106 verbatim＋probe216 ths 12 实拍〔t1：probe217 渲染完成复算 ths 为准〕 |
| ⑤1 | —（不立档） | 排序形变（setOrder atc930 asc vs sort=aae036&order=desc）＋条件 6→通用形制＋进页无自动查询 safe 两侧同款＋toolbar 空=无导出两侧同款＋tdhc 同名异注记（tdhc 页≠tdhc_工资表.rdx·12册 :55/:309·FUN_工资表孤儿报表 12册 发现 5 已裁决勿吸） | — |

## ⑧ ⑥死组申报（不占行）

cont :23-:24 aae036 预填注释死两行（getCurrentDBTime 预填废弃＝旧缺陷面不搬）；页面极简 25 行 js 无他注释死无死分支；:9 useTableAlias(false) 系活调用如实记。

## ⑨ probe216 运行时一证（只读·写键全不点）

verdict=true·证据 work/probe216_live.json＋p216_old_tdhc.png＋p216_new_hc.png：旧 tdhc（8091 td/h/c/tdhc_cont.jsp·JSESSIONID cookie 注入 213 课）：btns 2 verbatim「查询/重置」＋labels 7＋flds 30＋gridRows 9（骨架·215 课②）＋reqs 零 interaction（**进页无自动查询 safe**）＋pgerr 0（写键无·2 键全读面）。新 8080 ?tab=query＋点击页签法 #tab-hc（213d 课）：tabhit true＋reqs 铁证 REQ-271a67cf…?page=1&pageSize=10&sort=aae036&order=desc verbatim＋ths 12 列＋pgerr 0。**PG 实测**：tc93=**1,223,501 行**（新 API total 恰合＝全量无过滤 safe）·tj0z1=6,979（卷41 :26「6979 行全为经营统计表所写」恰合·属 I048 域如实记）。探针课：`python3 -I` 隔离模式排除 ~/.local site-packages 致 ModuleNotFoundError——probe 系自建脚本非下载件·普通 `python3` 跑（playwright 装 ~/.local）＝如实记（215 形制沿用）。**〔230 验收课附注（t1 收编）**：网格未渲染时 `.el-table th` capture 语义=字段面板隐藏元数据表非网格默认列（本册 ④P4 原 ths[0..11] 即此伪默认·原版截图「暂无数据」坐标＝响应未及渲染即 capture）——后续 probe 取网格默认列须待响应渲染完成（等待首行/total·probe217 wait_rendered 轮询 interaction 请求形制）再 capture。**〕**

## ⑩ 错配专条＋三层存活性＋双副本

错配六组全过（grep_exit 真值经文件重定向）：①tdhc 卷 grep `tdhb\|tdhcc\|tdhdd\|tdha` 零命中（work/mg_hc_h.txt 0 行·h 系近名五册家族互锁）；②tdhc 卷 grep `tdhm\|tddag` 零命中（work/mg_hc_stat.txt·统计域勿吸）；③tdhc word-boundary 全域：grep -rlnw "tdhc" 仅 td/h/c/ 4 文件集外零（work/mg_hc_oob.txt·**`hc` 子串极易误吸 tdhcc 一字差·-w 从严**）；④tdhac 卷 grep `tdhc(?!a)|tdhb|tdhcc|tdhdd` PCRE 负向零命中（work/mg_hac_h.txt·hac 与 hc 一字差反向互锁）；⑤tdhac 全域集外零（work/mg_hac_oob.txt）；⑥tdhc 同名异专条＝tdhc 页面（TC93 直查）≠tdhc_工资表.rdx（FUN_工资表报表·reportId=7dcfb3a2…零页面引用·12册 :55 发现 5 已裁决孤儿报表·:360 rdx 清单在册）＝词域同名异如实记勿吸。三层：键层＝probe216 旧 2 键实拍＋新 TABS 页签实拍（查询/清条件/字段(12/42)/高级条件·写键无）；connect 层＝2 条全活＋:23-:24 注释死申报；REQ registry 层＝REQ-271a67cf stores 两支全族在册实查（interactions.json）＋新侧同号直用实文亲读（query.js :17 q 键）＋probe216 运行时 URL verbatim。双副本：rainbowpq/work/rcpq_backup_20261126_pre_fresh/pages/td/h/ `diff -rq` c 与 ac 卷 IDENTICAL 0 diff（真备份路径·229 单 §四.3 裁准形制）。
