# I038-tdhm 员工信息查询（B1 第 36 份·219 批）

> 项定位：旧 td/h/m/tdhm_cont.jsp（员工信息查询·09-查询面全图.md :27 表行6＝R199 母锚·01-新签报增链.md :152 表行10＝R010 母锚）｜新工作台「查询与事项」hm 页签（query.js :24-25）。
> 判定：**已接（查询腿 REQ 同号直用·112 修正锚亲读）**——①查询腿 `REQ-tdhm_cont-Q` 同号直用（旧 tdhm_cont.js :371 实挂→新 query.js :25·registry :3375-3384 同码同 type=Q 同 store 清单〔v_tc90_dzh2Store, v_tc90_dzh2Store_1〕·store 显式 pin v_tc90_dzh2Store＝112 修正面）。×真缺口＝**非 leader zzz011 权限过滤未随迁**（池② P4 立档·A18 族·R215 族专项判明＝**活过滤**：doQuery :287-290 con_2 拼接＋:370 单次 setCondition 无覆盖·probe211 新侧实弹 total=53,001 全量 vs 旧非 leader 应见本人经办面〔PG zzz011='jiaq'=5,905〕＝行集差 47,096 行）。×挂账口径如实记（不立档）＝7 类子信息弹窗族＋7 隐藏键＋死 ds 5 族＋导出族未接（09册 :276＝§6 行13）。×有意差异＝HQL 明文 GET 导出注入面→白名单＋参数绑定（09册 :286 表行5 已裁决·安全升级）＋进页自动查询形制（旧手点/新自动）。×形状形变＝逐字段表单 25 条件→通用条件列超集＋固定列→动态列默认前 12（09册 §6 已裁决族）。×环境面＝probe211 旧侧装载滞留初始化遮罩（框架层 getRowSet 抛错不可归因页面行·10s 复测确定性重现·**.60 实境装载复测✓〔角色清单 :7 卷66〕→本地重放通道 artifact**·209 课形制·静态面证据不受影响）。〔299 批回执 300：②P4 已实施摘池·数据面差异件申报候裁〕
> ③.9 计数：①1④1⑤1＝**3 行**（⑥死组申报不占行·立档 1）。

## ① 项定位（三证）

- 旧：td/h/m/ 主页面 2 件＝tdhm_cont.jsp（325 行）＋tdhm_cont.js（485 行）＋同目录 ds 16 件（v_tc90_dzh2Store(_1)〔两 ds :17 rowSetName 同 `…baseDB.V.V_TC90_DZH2`〕＋tc90_list/tc90_qdls/tc90_zz/tc91/tc93/tc97/tc98/tc9f/userStore_tc93/v_ab01_tb90_tb93/v_ac10_tc90(_1)/v_tc90Store_L/Q＝弹窗族与死 ds 族）＋弹窗 js/jsp 对 9 组＋服务端 XML。菜单登记：角色界面清单/员工信息查询.md :5（`/lemis/pages/td/h/m/tdhm_cont.jsp`）＋:7 健康度 ✅ 服务层存活·**装载复测✓(卷66)**＋:9 涉及表 V_TC90_DZH2＋:11 条件 20 字段/按键 5（statebar）。09册 :27 表行6（v_tc90_dzh2Store(_1)→V_TC90_DZH2＋REQ-tdhm_cont-Q〔tdhm_cont.js:86/:371〕＋pin v_tc90_dzh2Store）＝R199 母锚 verbatim 吻合。
- 新：query.js :24-25 hm 页签（`{key:"hm", label:"员工信息查询", page:"员工信息查询 tdhm_cont", note:"V_TC90_DZH2 员工合同宽视图(旧 tdhm 主网格同款 REQ-tdhm_cont-Q; 原 V_AC10_TC90 系旧页 7 类子信息弹窗之一, 误作主面已修 20261204-112——待审合同亦可见=旧系统同款)", sort:"aae036", q:"REQ-tdhm_cont-Q", store:"v_tc90_dzh2Store"}`·**112 修正三要素齐：REQ 改挂＋store 显式 pin＋note 勘正在文**）＋00b-新系统菜单索引.md（已接·R010/R199）＋00-总表 :92（判定列本批键级精化）。
- 双副本：td/h/ 全目录 `diff -rq` **IDENTICAL 0 diff**（219 批实测）。

## ② 旧系统全链（按键级·三层存活性核查）

### 宿主页键族（statebar 5 键＋toolbar 12 键·含 7 隐藏）

| 键 id | label | 通道 | 三层判定 | file:line |
|---|---|---|---|---|
| btn_query | 查询 | dojo.connect→doQuery→v_tc90_dzh2Store_1.setInteraction("REQ-tdhm_cont-Q")→query | ①活 :18 ②可见 ③过（XML type=Q→LemisBusinessMgrPoJo.query） | jsp:229；js:18/:272-379/:371 |
| btn_reset | 重置 | dojo.connect→doReset（纯前端重置） | ①活 :19 ②可见 ③过 | jsp:230；js:19/:266-271 |
| id_zz | 终止记录查看 | dojo.connect→doZz（弹窗·单行门） | ①活 :35 ②可见 ③过 | jsp:226；js:35/:226 |
| jsid_history | 历史合同信息 | dojo.connect→doHistory（弹窗 tdba_dialog_tc90List） | ①活 :23 ②可见 ③过 | jsp:306；js:23/:404 |
| jsid_history1 | 合同签订记录 | dojo.connect→doHistory1（弹窗 tdhm_dialog_tc90_qdls） | ①活 :24 ②可见 ③过 | jsp:307；js:24/:426 |
| btn_exp | 勾选导出 | dojo.connect→doExport | ①活 :34 ②可见 ③过 | jsp:308；js:34 |
| jsid_tb93 | 结算单元信息 | dojo.connect→doViewTb93（弹窗 tdhm_dialog_tb93） | ①活 :25 ②可见 ③过 | jsp:310；js:25/:246 |
| jsid_tc93 | 费用结算信息 | dojo.connect→doViewTc93（弹窗） | ①活 :29 ②可见 ③过 | jsp:314；js:29/:160 |
| jsid_export1 | 用工备案增员报盘 | dojo.connect→doExport1（HQL GET） | ①活 :50 ②可见 ③过 | jsp:316；js:50/:53-68 |
| jsid_export2 | 用工备案减员报盘 | dojo.connect→doExport2（HQL GET） | ①活 :51 ②可见 ③过 | jsp:317；js:51/:69-79 |
| id_yj | 应届生档案人员查询 | dojo.connect→doYj（死链接） | ①活 :37 ②**hidden js:41** ③死引用（td/f 段物理不存在） | jsp:227；js:37/:41/:111-114 |
| id_wt | 委托档案人员查询 | dojo.connect→doWt（死链接） | ①活 :38 ②**hidden js:42** ③死引用 | jsp:228；js:38/:42/:116-119 |
| jsid_tc91 | 折子信息 | dojo.connect→doViewTc91 | ①活 :26 ②**hidden js:43** ③死 ds TC91 | jsp:311；js:26/:43/:120 |
| jsid_tc97 | 档案信息 | dojo.connect→doViewTc97 | ①活 :27 ②**hidden js:44** ③死 ds TC97 | jsp:312；js:27/:44/:186 |
| id_hk | 户口信息 | dojo.connect→doViewTc98 | ①活 :28 ②**hidden js:47** ③死 ds TC98 | jsp:313；js:28/:47/:206 |
| jsid_tc9f | 大学生就业协议信息 | dojo.connect→doViewTc9f | ①活 :30 ②**hidden js:45** ③死 ds TC9F | jsp:315；js:30/:45/:140 |
| jsid_xj | 历史险金查询 | dojo.connect→doViewVAc10Tc90 | ①活 :32 ②**hidden js:46** ③死 ds V_AC10_TC90（112 修正出处·现弹窗交互 15df15bc 在 registry 在册） | jsp:309；js:32/:46/:448 |

隐藏 7 键＝js:41-47 `style.display="none"`（05卷 :55 运行时隐藏清单 verbatim 互洽·probe211 装载滞留态 visible=true 实拍＝:41-47 未执行佐证见⑥）；行点击双击＝js:33 `onRowDblClick`→openDialog（js:386→tdbb_dialog_detail.jsp）。

### page_init 段（js:12-52 逐行）

:13 page_render()（框架层）→:14-16 构造当月新进/减少 ds→:17 id_aac004_1 挂→:18-40 17 组 dojo.connect（上表）→:41-47 七键隐藏→:48-51 QS onSelect/onClear＋导出 connect。**无自动查询**（进页网格空·probe safe 形）；debugger 零；:1-10 头部注释死 2 段（ds4 弃用＋dateFormat/alert 弃用）。

### doQuery :272-379 逐行（**zzz011 活过滤判明段＝R215 族专项**）

- :273-284 fw 范围（id_aac004_1 多选「当月新进/当月减少」）＋年月（id_ny2_1）取值互斥逻辑；:275-277 注释死 3 行。
- :286 `con_1 = getDS("v_tc90_dzh2Store").createCondition("jsid_query")`（表单条件）。
- **:287-290 非 leader 权限过滤＝`var con_2=""; if(!isLeader()){ con_2=" zzz011= '"+getUserInfo()["aae011"]+"'"; }`**——isLeader 框架函数（probe211 typeof=function·common.js 系）；zzz011 取登录身份 aae011。
- :291-319 注释死大段（单位树 id 拼接弃用 29 行）；:320-329 `con = con_1 [and con_2]`——**con_2 拼接进 final con**。
- :331-367 fw 范围拼接：fw='1' 当月新进→`atb90r='3'`（:336-355）＋fw='2' 当月减少→`atb90r='5'`（:342-360）·有年月再 `and ny2='aae002_'`（:338/:340/:344/:346）。
- **:368-370 `allcon=con; getDS("v_tc90_dzh2Store_1").useTableAlias(false); getDS("v_tc90_dzh2Store_1").setCondition(con)`＝单次 setCondition·全函数无第二次 setCondition、无 tdhdd :18 式注释行、无无条件覆盖→过滤活（R215 族判明：与 tdhcc :15 无条件覆盖反例对照成立「非 bug·设计行为」）→旧非 leader 查询面＝本人经办行子集；新侧 QueryExecutor 零隐含过滤（tdhcc R215 判词同款设计态·A18 族）→行集差真缺口**。
- :371 REQ-tdhm_cont-Q 实挂；:372-378 query 回调（fw/年月回显＋jsid_grid 回填）。:373-374 注释死 2 行。
- 运行时佐证：probe211 旧侧装载滞留（环境面）查询实弹缺·以源码判明＋PG 分布对拍立档（⑥环境面注记·非行为断言缺证豁免——过滤活死判据三证：源码 :287-290/:325/:370＋tdhcc 反例对照＋09册 :93 判词互洽）。

### 条件域（jsid_query binding v_tc90_dzh2Store·jsp:26·直读 23 字段＋QS 双件＋范围域）

customlabel 4（jsp:39 结算单元/:51 险金户头名称/范围/年月）＋字段 23 直读（probe211 cond 27 label 实拍 verbatim）：aab004 单位名称（sqlopera like·jsp:45/:48）｜aac003 姓名｜aac002 公民身份号码｜atc90f 合同签订类型｜atc909 用工方式｜atc90a 合同类别｜atb90r 合同状态｜atc90g 是否参保｜aac012 个人身份｜aae036 经办日期｜aae036_1 至｜bae036 终止解除经办日期｜bae036_1 至｜atc90p 社保状态｜aaa100 社保参保属地｜atc90pa 医保状态｜aaa110 医保参保属地｜atc90pb 工伤状态｜aaa130 工伤参保属地｜atc90w 公积金状态｜aaa120 公积金参保属地｜aac009 户口性质｜aae00p 用工性质。QuickSearch 双件：qs_atb930（QS configId tdba_tb93·四列弹窗·jsp:42）＋jsid_aaa030_bz（QS configId qs_aa03·三列弹窗·jsp:54）。范围域 id_aac004_1（当月新进/当月减少 checkbox 族·js:273/:336/:342）＋id_ny2_1 年月。角色清单 :11 登记 20 字段（漏 aaa120/aac009/aae00p＋QS 双件与范围域未列＝**清单漏登第四例候选**·归对账批候裁）。

### 网格 192 列（jsid_grid binding v_tc90_dzh2Store_1·jsp:235）

jsp 无内嵌 `<th>`（unieap 列元数据由服务端 datastores XML 提供·registry :3380 metadataValidate=true）；PG 视图 v_tc90_dzh2 **192 列**＝新侧字段面板「字段(12/192)」吻合（probe211 双侧实拍）；`selection:{selectType:'multiple'}`＋toolbar `individual paging export`（jsp:235 族）。

### 后端链

registry :3375-3384：code=REQ-tdhm_cont-Q·page=tdhm_cont.jsp·type=Q·bean=LemisBusinessMgrPoJo·method=query·metadataValidate=true·stores=[v_tc90_dzh2Store, v_tc90_dzh2Store_1]。通用查询走 PojoMgr.query 无本页专用 servlet（09册 通路总图判词一致）。新侧同号直用＝query.js :25 q 同码＋store pin v_tc90_dzh2Store（候选链显式 pin 第一优先·Gateway :110-118）——pin 版=旧表单条件 store（非主网格 _1 版·同 rowSetName V_TC90_DZH2〔两 ds.js :17 亲读〕＝同视图同行集·112 修正采认面）。

### 112 修正锚亲读段（R010/R199 判词前置条件）

回执 20261204-112（read/:23-28 亲读）：①修正本体＝query.js hm 页签 REQ 由 `15df15bc…`（=tdhm_dialog_vac10tc90 弹窗交互）**改挂 REQ-tdhm_cont-Q＋store 显式 pin v_tc90_dzh2Store**；②实证＝curl `/interaction/REQ-tdhm_cont-Q?store=v_tc90_dzh2Store&aac002=…` → totalCount=1＋PG v_tc90_dzh2 该人 1 行（atb90r='2' 待审）＝**「待审合同在员工信息查询可见=旧系统同款」（V_TC90_DZH2 8 表联合 AB01/AC01/TB90/TB93/… 无审核状态门）**；③现行 query.js :24 note 勘正在文（「误作主面已修 20261204-112」verbatim）＋:25 q/store 修正后形态——**R010/R199 判词「112 修正后/修复后」前置条件亲读满足**。PG 分布旁证：v_tc90_dzh2 atb90r '2'=12 行（待审在视图在库·219 批实查）。

### ⑥死组申报（不占行）

1. js:111-114 doYj＋:116-119 doWt 死引用（→td/f/h/tdfh_cont.jsp·td/f/i/tdfi_cont.jsp·td/f 段物理不存在·09册 :264 已录 verbatim 互洽）。
2. js:41-47 七键隐藏（05卷 :55 清单 verbatim 互洽）＋死 ds 5 族 TC91/TC97/TC98/TC9F/V_AC10_TC90（05卷 :55「五个 ds.js 因此成死配置」·09册 :276 挂账口径）。
3. doQuery 内注释死三段（:275-277/:291-319/:373-374）＋头部 :1-10 注释死 2 段。
4. doExport1/doExport2 HQL 整条浏览器明文 GET（:62/:74 `…from v_tc90_dzh2 where "+allcon`＋specialExport1）＝05卷 :191 注入面（09册 :286 表行5 已裁决·有意差异安全升级·不入新账）。

## ③ 新系统全链（query.js hm 页签＋QueryExecutor）

| 键 | label | 端点/通道 | file:line |
|---|---|---|---|
| 查询 | 查询（wb-dsf-tip 包裹） | GET REQ-tdhm_cont-Q（page/pageSize/快捷条件/sort=aae036/__f{i}） | query.js:263（hm TAB :24-25） |
| 清条件 | 清条件 | 纯前端 reset | query.js:265 |
| 字段(12/192) | 动态列勾选面板（默认前 12·localStorage wb.qcols.hm） | 纯前端 | query.js:268-272（d41eef3 标准件） |
| 高级条件 | __f{i} 组合行＋条件导出/导入 | GET 同码＋__f 串 | query.js:285-311（12c2fb2/531e528 标准件） |
| wb-pager | 翻页件 | page/pageSize | query.js:327-329（2d663c2 标准件） |

通路三要素：①同 store＝显式 pin v_tc90_dzh2Store（query.js :25·112 修正面·Gateway :110-118 pin 第一优先）；②同过滤＝QueryExecutor 等值/__like/__in·__nin/__f{i}＋列白名单＋jdbcType 分型绑定（:39/:136-152）——**零隐含 zzz011 过滤＝真缺口本体**；③同分页 :117-122。排序有意差异 sort=aae036（query.js :24·工作台标准·旧侧无 setOrder）。

**probe211 新侧实弹**：?tab=query&sub=hm 深链接直达→进页自动查询 **total=53,001·rows=10**（＝PG v_tc90_dzh2 全量·**zzz011 过滤未随迁行集差实证**：探针 jiaq 非 leader·旧侧应见本人经办面≈5,905〔PG zzz011='jiaq' 分布〕vs 新全量 53,001＝差 47,096 行）·页签「员工信息查询」在册·pageerrors 0。

## ④ 覆盖判定与计数（③.9）

| # | 类 | 内容 |
|---|---|---|
| 1 | ① | 查询腿 REQ-tdhm_cont-Q 同号直用（js:371↔query.js :25·registry :3375 同码同 store 清单同 type=Q·store pin v_tc90_dzh2Store＝112 修正锚亲读满足〔§② 独立段〕）＋probe211 新侧 53,001 实弹 |
| 2 | ④ | 弹窗族/附属键族/导出族未接面如实记（7 类子信息弹窗＋7 隐藏键＋死 ds 5 族＋QS 双件挂点＋doExport 三族→09册 :276＝§6 行13 挂账口径·**不立档不新增账**） |
| 3 | ⑤ | 有意差异族如实记：HQL 明文 GET 导出→白名单＋参数绑定（09册 :286 表行5 已裁决·安全升级）＋进页自动查询形制（旧手点/新自动·工作台化口径延伸）＋排序 aae036＋形状形变（25 条件→通用条件列超集·固定列→动态列 12/192·09册 §6 已裁决族） |

⑥死组申报不占行（§② 4 件）。**立档 1 行＝非 leader zzz011 权限过滤未随迁（池② P4·A18 族）→已实施候验（299 批摘池·回执 300·清册 P4 行随动＝hm 页签隐含 zzz011 过滤 __fx 挂接·数据面差异件 ext_lemis PG 0 行 vs Oracle 43 行〔isleader 1→20/0→21/null→2〕申报候裁）**。

## ⑤ 测试数据与隔离月

- PG 实测：v_tc90_dzh2 **53,001 行**（09册 :78 记 52,944＝**同步漂 +57 如实记归对账批**）；atb90r 分布 '5'=34,910（终止解除）/‘3'=18,078（在保）/'2'=12（**待审在视图＝112 无状态门在库实证**）/'4'=1；zzz011 值域 18 值（直存登录名：jiaq=5,905/zhangyy=9,507/louy=6,631/wanghb=5,937/yangww=4,743/liuy=4,432 等）。
- 同步表口径：V_TC90_DZH2 视图族＝同步只读（写两次同步间被覆盖）；夹具候选＝按 aac002 点查对拍（112 回执 curl 张三111 totalCount=1 先例）。
- 隔离月：zzz011 过滤施工候裁勿径改（若采认＝hm 页签前端附 zzz011 隐含条件 or QueryExecutor 页签级过滤开关·设计态 A18 总账联动）；清单漏登第四例归对账批。

## ⑥ 人工复测（probe211·219 批）

- **verdict=true（含 tdhm 环境面注记）**（work/probe211_live.json＋tdhm_live.png＋tdhm_retry.png＋new8080_hm_live.png·写键全不点〔本页无写键〕·查询键只读点击）：
  - 旧 8091 tdhm（/lemis/pages/ 真路径·无自动查询 safe）：**装载面环境异常如实记**——页面滞留「页面正在初始化，请稍候...」遮罩（10s 复测确定性重现〔work/probe211_tdhm_retry.py overlay_visible_10s=true〕·pageerror `Cannot read properties of undefined (reading 'getRowSet')` 1 条·**页面源码 getRowSet 零命中（cont.js+cont.jsp 双 grep）＋8 连接函数与框架 isLeader/setGridRowClickSelect typeof 全 function＝框架载入正常·抛点框架层不可归因页面行·框架源不在双副本**→209 课环境面形制·**.60 实境装载复测✓〔角色清单 :7 卷66〕旁证本地通道 artifact 非旧码缺陷**）；因 init 未达 :18 connect→btn_query 物理点击被遮罩拦（TimeoutError→el.click() 直呼〔209 课修面如实记〕无响应＝connect 未挂自洽佐证）；静态面证据齐：条件 27 label verbatim 实拍＋17 函数 typeof 全 function＋键族 23 id 实拍（7 隐藏键 visible=true＝:41-47 未执行自洽）＋网格 0 行/foot 无。
  - 新 8080 ?tab=query&sub=hm：深链接直达→自动查询 total=**53,001** rows=10（全量面＝zzz011 缺口行集差实证·PG 对拍）＋页签「员工信息查询」＋「字段(12/192)」（192＝PG 视图列数吻合）·pageerrors 0。
- 三层存活性核查：宿主页三层全过（①connect 17 组全活·②statebar 5 可见＋toolbar 12 键其中 7 隐藏＝js:41-47 设计面非坏·③REQ 通路 XML/registry 双在）。
- 双副本 td/h/ IDENTICAL 0 diff；错配专条：td/h/m/ grep `tdhaa|tdhdd|tdhcc|tdhb` 零命中 ✓＋两目录 grep `azaa|azab|tdaa` 零命中 ✓。

## ⑦ R 核销

| R | 盘点表锚 | 判 | 回源实锚 |
|---|---|---|---|
| R010 | 盘点表 :21「新签报增(01)｜:152｜一致(112 修正后)｜员工可见性｜展示只读｜批3」 | **亲验保留＋修正锚亲读** | 01册 :152 表行10 verbatim（tdhm 主网格 V_TC90_DZH2 待审可见〔05册 §2〕↔hm 同挂〔query.js·回执 112 修正〕＝一致 112 修正后）＝本册 P1 母锚；**112 修正锚亲读**：回执 20261204-112 :23-28（REQ 15df15bc→REQ-tdhm_cont-Q 改挂＋pin＋curl totalCount=1＋atb90r='2' 待审 1 行）＋现行 query.js :24-25 修正后形态亲读＋PG atb90r='2'=12 行待审在视图（219 实查）＝「员工可见性·展示只读」判词前置条件满足·判「一致(112 修正后)」**维持**；错配专条：01 卷 grep 零混入 ✓ |
| R199 | 盘点表 :210「查询面全图(09)｜:27｜一致（112 修复后）｜员工信息查询(hm)｜结合部｜批1」 | **亲验保留** | 09册 :27 表行6 verbatim（td/h/m/tdhm＋v_tc90_dzh2Store(_1)→V_TC90_DZH2〔两 ds.js :17 亲读〕＋REQ-tdhm_cont-Q〔tdhm_cont.js:86/:371〕＋pin v_tc90_dzh2Store）＝本册 P1 母锚；两元第二元：行内两锚（store/REQ）tdhm 域实文亲核吻合（:286/:371 cat -n）＋**112 修复后前置＝同 R010 段亲读满足**；判「一致（112 修复后）」**维持**（R199 锚真≠行为全覆盖·zzz011 真缺口另立不翻锚）；错配专条：td/h/m/ grep `tdhaa|tdhdd|tdhcc|tdhb` 零命中 ✓（h 族邻页零互吸） |

## ⑧ 候裁

1. 池② P4 zzz011 权限过滤未随迁立档行排期（A18 族联动·候指导方裁；修复形制候选＝hm 页签隐含 zzz011 条件 vs QueryExecutor 页签级开关·勿径改）。
2. ⑤族追认（HQL 导出安全升级＝09册 :286 已裁决＋进页自动查询形制＋排序 aae036·候追认不入新账）。
3. 角色清单 :11 条件 20 字段 vs 实测 25（漏 aaa120/aac009/aae00p＋QS 双件/范围域未列）＝**清单漏登第四例候选**（I118 P3 第三例同族·归对账批候裁）。
4. 09册 :78「52,944」vs PG 53,001＝同步漂 +57（归对账批如实记）。
5. tdhm 旧侧装载滞留＝本地重放通道 artifact（209 课形制·.60 装载复测✓旁证）——候指导方采认环境面豁免或裁 .60 实境复测（卷66 形制）。
6. probe211 GRID_JS 选择器修面申报（o①）：d_dataTr 新增选择器生效（tddag d=4）＋tdhm 遮罩态 rows=0 系装载面非选择器面（如实记·foot/截图为准口径维持）。
