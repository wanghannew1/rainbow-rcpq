# I005-tdbc 员工信息变更申请（B1 位 63·第 64 份·245 批·B1 末册）

**判定＝部分接（②1④3⑤1＝5 行档·立档 4）**·R031 判词域亲读两半各自分记（半①R031 本域＝分派器/展示只读已验收引判不动／半②tdbc 波及域＝03册 :24-26 三行状态域亲读甄别＋现行态亲核勿沿旧判词顺延）·registry 对账段＝语义 6 卡＋哈希实码 10 卡＝16 卡 vs 旧码全卷清点 15（多 1＝cont-tc92Store-Save 孤儿卡候选候裁）·死窗 4 甄别段（bg_bsh/bg_bsh_1/mod2/cb·键 absent 运行时实锤）·title 三点同串无出入非候裁·查询面族载体 GRIDS 恒行不适用照 I014 口径。〔299 批回执 300：②P4 zzz011 经办人活过滤已实施摘池〕〔313 批回执 314：④P3-1 弹窗域整域（三活键三弹窗）已实施摘池〕〔**314 验收裁② 考据勘正（回执 315 随动·313 申报「旧下拉首项'001'」前提不成立·回执原文勿删史）：旧 tdbc 无经办人下拉＝cont.jsp 全读 grep DEFAULT_OPER=0·旧 doQuery :165-:170 非 leader 逐字 zzz011=会话用户 aae011＝会话作用域（非下拉首项语义）·新 bc fixed zzz011=oper.aae011 系 299 批 ②P4 落地件非 313 变更＝同语义·bc_default_jiaq 腿重定向追认·产品零改动**〕

母锚：盘点表 :42 verbatim `| R031 | 审核台17支(02) | :220 | 一致(已验收) | 分派器 17 支+尾链 | 展示只读 | 批3 |`；03册 :14 证链行 verbatim「tdbc 变更申请：[旧·文档] 03-终止与变更申请.md:45-95；[旧·代码] tdbc_cont.js＋htbg.js/mod1.js＋TdbcService.java:45-117；[新·代码] InteractionGatewayController.kt:427-437（TdbcService.saveUpdate/changeJbxx 路由在册）；前端工作台无 htbg 全表单页（query.js:50「bc」页签注记，见 §12 状态）」〔现行行漂：saveUpdate/changeJbxx 路由现行＝InteractionGatewayController.kt **:461-:473**（行漂＋34·grep 实钉·如实记勿沿旧行号）〕＋:24-26 三行状态表 verbatim 在案；09册 :40 行 verbatim（V_TC90_TC90LIST＋REQ-tdbc_cont-tc90Store-Q＋152 pin·发现 1 已裁决落地）。

## ① 双腿证据链（旧源实文出处全附·铁律 10）

td/b/c 29 文件卷亲读（B1 最大卷：cont js 207 行＋cont jsp 130 行＋7 弹窗 htbg 790L/mod1 177L/jbxx 29L/bg_bsh 240L/bg_bsh_1 243L/cb 718L/mod2 899L 各 js＋jsp＋13 ds）：

- **查询腿**：doQuery :165-:175〔**:167-:169 非 leader 拼串 con=" zzz011= '"+getUserInfo()["aae011"]+"'"**＝经办人活过滤（**con 串拼进 createCondition 形制**·vs tdbt setBindingVars/I032 同语义异形制如实分记）＋**:170 getDS("v_tc90_tc90listStore").setCondition(getDS("tc90Store_Q").createCondition("jsid_form",con))**＝夹具 tc90Store_Q＋**:171 setInteraction("REQ-tdbc_cont-tc90Store-Q")**＋:172-:174 query→grid_1〕·doReset :177-:180（form.reset＋id_atb90r.setValue("3") 预置）·进页 page_init :11-:28 **无 doQuery 直调＝safe**（probe245 action_reqs 空铁证）。
- **写键三活键（connect :14-:24 五 connect 内三写）**：id_change→openAc01 :74-:96〔jbxx 弹窗「员工基本信息变更(身份证号码、姓名除外)」dialogData aac001〕·jsid_modify_1→doModify1 :133-:163〔'25'+'2' 防重 HQL 门 :138-:141「该派遣员工存在未审核的基本信息变更申请,请先处理再进行变更!」→mod1 弹窗「员工基本信息变更」〕·jsid_mod_sh→doModifySh :30-:70〔行选门==1＋双 HQL 门 :37-:40（'21'+'2' 在途）/ :42-:45（'21'+'4' 未处理「该派遣员工存在未处理的审核不通过信息…」）→htbg 弹窗「员工合同信息变更(审核)」dialogData atc900/atc904·onComplete「您当前申请的《员工合同信息变更》已经提交成功，请等待审核！」＋doQuery〕。**jsid_modify_2 connect :17 注释死＋jsp 无此键**（probe245 btn_visible `jsid_modify_2:absent` DOM 实锤）→doModify2 :97-:131 双死（:17 注释＋键不存在·:109 mod2 url 注释死→:110 bg_bsh 活 url 挂死函数）。
- **registry**：grep -o 'REQ-tdbc'＝**语义前缀 6 卡**（cont-tc90Store-Q／cont-tc92Store-Save〔孤儿·见③〕／dialog_mod1-query／dialog_mod1-save／dialog_mod2-query／dialog_mod2-save·全 bean=LemisBusinessMgrPoJo）＋**哈希实码 10 卡**（4e310a59 htbg-save＋fad2557f htbg-query＋04f33743 jbxx-save＋1fe596ab jbxx-query＋c00760bb bg_bsh-save＋517f8fff bg_bsh-query＋35347be5 bg_bsh_1-save＋98f995be bg_bsh_1-query＋865ed6d9 cb-save＋b7b56a84 cb-query·各 grep -o 计 1·page 字段=htbg/bg_bsh/cb/jbxx/bg_bsh_1 各 jsp verbatim）＝**16 卡** vs **旧码全卷清点 15**（cont :171 Q＋7 弹窗×各 save/query 两码=14·setInteraction 逐卷 grep 清点）→**registry 多 1 卡**＝③段孤儿卡甄别。
- 新载体＝query.js :52-53 bc 项 verbatim：label「员工信息变更申请」/page「员工信息查询 tdbc_cont」/note「V_TC90_TC90LIST 待审合同镜像(旧 tdbc 主网格 v_tc90_tc90listStore 同款, 152 pin); saveUpdate/changeJbxx 路由在网关」/sort aae036/q `REQ-tdbc_cont-tc90Store-Q`/store v_tc90_tc90listStore——查询面族载体·152 pin 在册（09册 :40）。

## ② R031 判词域亲读段（两半各自分记）

- **半①R031 本域**：分派器 17 支＋尾链·展示只读·一致(已验收)（02册 :220）——系审核台域判词·tdbc 系波及卷·判词行本体不动（rns["R031"] 不动·盘点表 :42 不动）·本册不重审本域。
- **半②tdbc 波及域＝03册 :24-26 三行状态域亲读甄别＋现行态亲核**：
  - 行 1 htbg '21'「网关路由在册，前端无表单页→未验证（前端缺口）」·行 2 mod1 '25'「同上」·行 3 jbxx「网关 changeJbxx＋query.js 个人信息编辑→一致」——三行各自亲读。
  - **现行态亲核（勿沿旧判词顺延·义务兑现）**：①probe245 新 tab-bc＝只读查看面（无任何写键·无 htbg/mod1 全表单页·notetext saveupd=true 系 note 文字在网非功能在网）②新前端 saveUpdate/changeJbxx 调用面 grep＝**零 caller**（唯 azba 个人信息编辑 query.js :184-:191 `REQ-azba_cont-ac01Store-Save`→AzbaService.changeJbxx 网关 :547-:549·**jbxx 等价面＝azba 通道另载体**·非 tdbc 04f33743 卡直呼）③网关路由现行 :461-:473 三卡载体甄别见③——**03册 三行判词现行仍成立**（htbg/mod1 前端缺口未补·jbxx 经 azba 等价面维持「一致」实体）·如实分记不立档不翻案。

## ③ registry 对账段（多卡少卡甄别·候裁勿径改）

- **多 1 卡＝REQ-tdbc_cont-tc92Store-Save**（type M method update·stores=[tc90Store_Q, tc90_listStore, v_tc90_tc90listStore] 三支恰系 cont.jsp :18-:20 三 ds verbatim）·旧 tdbc 全卷（cont＋7 弹窗 js/jsp）grep 'tc92Store-Save'＝0（grep_exit=1 真值经文件重定向）＝**旧代码零引用·平台按页 ds 自动登记形制·孤儿卡候选申报候裁**（勿径改裁·照 aa95Store 候选链先例分记）。
- **路由载体甄别（saveUpdate/changeJbxx 三卡）**：interactions.json bean=`tdbc_TdbcService` 恰 3 卡——c00760bb（bg_bsh save）method saveUpdate＋35347be5（bg_bsh_1 save）method saveUpdate＋04f33743（jbxx save）method changeJbxx→网关 :461-:473 saveUpdate(tc92,tc90)/changeJbxx(aac001) 路由恰以三卡为 spec 载体·**其中 bg_bsh/bg_bsh_1 系死窗（⑥段）＝两卡通路备而窗死**·jbxx 系活窗但新前端零直呼（等价面 azba）＝「路由在网关」note 语源恰合·通路与 UI 两面如实分记。
- mod1/mod2 四卡语义前缀码（REQ-tdbc_dialog_mod1-*/mod2-*）＋htbg/bg_bsh/bg_bsh_1/cb/jbxx 十卡哈希码——同卷两形制并存如实记（恒行 2 口径：卡数按页实码取·语义前缀按前缀取·勿混）。

## ④ 真缺口立档 4

- **②P4 zzz011 经办人活过滤未随迁**：doQuery :167-:169 非 leader 拼串（①段）vs 新 bc 页签无过滤→**299 批已实施候验**（清册 ②P4 行随动＝bc 页签 zzz011 过滤挂 __fx·probe245 target_reqs URL 无 zzz011 参数在网）＝I032/I014 同款立档·**形制异如实分记**（tdbc=createCondition con 串拼接·tdbt=setBindingVars·I032 原形——三形一语义）。
- **④P3-1 弹窗域整域未迁（强）→**已实施候验**（313 批摘池·回执 314·清册 ④P3-1 行随动）**：三活键三弹窗〔jbxx（29L·ac01Store 直更 REQ-04f33743 save→「保存成功。」＋initPage REQ-1fe596ab query by aac001·isModifiedAndValidate(:11)·身份证/姓名 readonly 除外直更 03册 :26 在案）／mod1（177L·isModifiedAndValidate :13＋「无变更项目!」门 :17-:20＋**双保存互链 :24-:39**（tc92Store×tb91Store saveWithOther 同码两轮·第二次失败→无主 TC92 或无关联 TB91 03册 :68 遗产缺陷在案）＋**doCheckAac002 :67-:126 `PKG_基本信息.PRC_PARSE_AAC002`**（15→18 位/性别/出生解析＋失败「身份证号码不符合规则」清四字段＋AC01 查重「该身份证号码在系统中的姓名为【…】!」））／htbg（790L·**isValidate :33 非 isModifiedAndValidate＝「未改动也可提交」遗产缺陷 03册 :74 在案**＋**AA98 基数上下限联动 :9-:19 六组 connect 全注释死「双重死」**（联动函数本体 :61-:463 在·:2 atc904 依赖读取注释死·03册 :75 在案）＋双保存互链 :38-:56（REQ-4e310a59）＋initPage :465-:475 V_TC90_ZB hql＋tc90Store_tmp REQ-fad2557f＋tc92Store_cb reset＋addRow 镜像初值）〕＝registry 16 卡在册新前端零消费＝**通路备而 UI 缺**（I016/I017 同款·jbxx 等价面 azba 另载体②段如实记不抵扣弹窗域本体）·行内编辑写能力保留但三弹窗域缺＝行为收窄。
- **④P4 列族漂移（弱）**：旧 fixed 2（aac003/aac002）＋header 25 列（:89-:113 aac004/atb90r/aab004/aab004_1/atb904/atc909/atc90a/atc90f/atc90b/atc90c/atc90d/atc90e/atc90g/atc90h/aaa401-407/aae013/aae019/aae020/aae036）＝27 cells vs 新默认 12 列/195 池（probe245 字段(12/195)＋ths 实拍）＝**交集 1（aab004）**（I014 口径：旧 22 vs 新 12/63 交集 1 同款·查询面族口径立档）。
- **④P4-2 导出腿（弱）**：toolbar :115 `export="1" print="0"`＋probe245 旧截图分页条两枚图标实拍＋新侧无导出通道＝I015/I017/I020 同款立档弱·**与 tdbo 无 export 恰成对照**（姊妹卷逐页亲查如实记·245 单载 §四.2 预查兑现）。

## ⑤ 五形制

1. 进页形制：safe 两侧同款（旧无自动查＋probe245 action_reqs 空 vs 新 lazy-load·I041 口径）。
2. 承载形变：grid_1（jsp :83 binding v_tc90_tc90listStore selection single）→查询面族动态列表（默认 12/195）。
3. 条件族形制形变：form 五字段〔aab004/atb903/aac002/aac003 like＋atb90r codelist〕→等值单条件＋高级条件（语义收窄）。
4. 列头字段名直用（双行列头·中文化候选候二阶段）。
5. 行序形变：旧 orderType:'client' 自然序＋无 setOrder→新 sort=aae036 desc。

## ⑥ 死组申报不占行（死窗 4 甄别段·键 absent 运行时实锤）

- **死窗 4**（03册 :74「死窗 4」语源逐窗亲读甄别）：①bg_bsh（240L·经 doModify2 :110 活 url·**但 doModify2=connect :17 注释死＋jsid_modify_2 键不存在（probe245 btn_visible absent DOM 实锤）＝双死**）②**bg_bsh_1＝完全孤儿**（243L·tdbc 全卷除自身文件外零引用 grep exit=1·比 bg_bsh 更死一级）③mod2（899L·doModify2 :109 url **注释死**）④cb（718L·cont :48 **注释死** htbg url 备选）——四窗 registry 各两卡在册（③段）＝死窗卡在册形制如实记。
- **mod2 死窗内活逻辑孤儿甄别**：page_init :8-:36 十五 connect **全活**（含五险一金基数联动 doAaa301-:306 六支＋doCheckAa94 :463-:484 AA94 属地参数十项门「该属地社保公积金参数不全或有误，请先到【社保参数维护】维护该属地的社保公积金参数信息。」＋doChickAtc90c/:30d 合同起止日期双门＋doChangeHt 用工方式）＝**与 htbg 注释死「双重死」恰成对照**（同族联动一死一活·窗死而逻辑活·孤儿窗如实记勿当 htbg 同款）。
- 死函数对：doFormatter :183-:186＋openDialog :187-:200〔**零挂接**（jsp 无 formatter 属性 grep exit 真值）＋getRow("tc90_listStore") 系未查 store＝死加载伴死函数〕。
- 孤儿 ds ×2：tc90_listStore_mod（TC90_LIST）＋tc90Store_tc92Set（TC92·名实异甄别）全卷零消费·tc90_listStore 仅死函数消费＝实质死加载·11 ds 活消费（filter 全空无静态过滤）。

## ⑦ probe245 四段＋API 直击

- verdict=true·写键红线全不点·pgerr：tdbo/新页全 0·**old_tdbc pgerr=1（'Invalid or unexpected token'·funcs 十函数全装载不受阻·labels 五字段 verbatim 正常渲染·疑静态资源解析噪声·如实记）**。
- **旧 tdbc（8091）**：两板「查询条件/派遣员工列表」（jsp :26/:82 verbatim·截图实拍）＋条件区五字段 verbatim〔单位名称/协议编号/公民身份号码/姓名/合同状态〕＋五键 verbatim〔查询/重置/基本信息变更(不审核)/变更基本信息/变更合同信息(审核)〕＋btn_visible `jsid_modify_2:absent` 实锤＋**「本页共0条记录 共0条记录」safe 铁证**（action_reqs 空）＋分页条两枚图标（export 实拍）＋funcs openDialog/doModifySh/openAc01/doModify1/doModify2 全 function＋tdbo 六函数 undefined 互锁＋列头姓名/公民身份号码/性别/合同状态/单位名称/部门/协议类别/用工方式…在网。
- **新 tab-bc**：tabhit/rendered 双 true＋target_reqs verbatim `/interaction/REQ-tdbc_cont-tc90Store-Q?page=1&pageSize=10&sort=aae036&order=desc&store=v_tc90_tc90listStore`＋页签「员工信息变更申请」高亮＋note verbatim 在网（V_TC90_TC90LIST/saveUpdate/changeJbxx/label 三 boolean 全 true）＋字段(12/195)＋10 行实数据＋无写键（只读面实拍）＋pgerr 0。
- **API 直击**：routedTo LemisBusinessMgrPoJo.query/store v_tc90_tc90listStore/**table V_TC90_TC90LIST**/cols_n 195/**total 53,014**——恰合 PG v_tc90_tc90list=53,014 零漂·09册 :40「实弹 V_TC90_TC90LIST 52,944 行」快照→＋70 同步漂只数不判漂（231 批恒行）·152 pin 发现 1 已裁决落地兑现。
- 探针课恒行（panes 选择器零命中以 jsp :26/:82 亲读＋截图为准·查询面首签课＝目标 REQ 命中 tdbc Q 在网）。

## ⑧ 错配卷＋双副本（宣称文件投递时点实存·244 验收 12 新课兑现）

- 错配四卷实存 work/（与 I010 册共卷申报）：mg_245_c_fam.txt〔tdbc 卷内姊妹串仅 1 条＝cont.js :191 tdbb_dialog_detail 活引用·tdbo/tdbm 串零〕＋mg_245_c_oob.txt〔word-boundary tdbc 集外零·29 文件归属单一〕＋mg_245_o_fam.txt＋mg_245_o_oob.txt（I010 册 §⑧）。
- 双副本两对并存非互斥（228 形制＋8091 部署面）：td/b/c 29=29=29 两对 diff -rq 全 IDENTICAL（三树一致）。

## ⑨ title 甄别（三点同串无出入·非候裁）

登记名＝00-总表 :47 页名＝新 label（query.js :52）＝派遣前台.md :164「员工信息变更申请」**三点同串无出入**·旧 jsp 无页面级板名·第二板 TitlePane「派遣员工列表」（:82·截图实拍）系网格面板名非页面板名（tdbo「结果列表」同位同性质）＝非候裁如实记（勿按谱系候裁口径顺延）。

## ⑩ PG 实测

v_tc90_tc90list=53,014（恰合 API 零漂·快照＋70 只数不判漂）·tc92=10,496（03册 :24 快照 10,428→＋68 同漂如实记）·tb91=103,707（防重门 '21'/'25' 在途行域）。

## ⑪ 业务逻辑对照表

| 行为 | 旧行为＋旧源出处 | 新行为＋新源出处 | 判定 |
|---|---|---|---|
| 进页 | safe 五 connect 无自动查（tdbc_cont.js :11-:28＋probe245 action_reqs 空） | lazy-load 点击页签即查 | 形变如实记 |
| 查询 | 非 leader zzz011=aae011 拼串＋夹具 tc90Store_Q＋REQ-tdbc_cont-tc90Store-Q（:165-:175） | tab 直挂同号 REQ·store pin V_TC90_TC90LIST→299 批已实施＝bc 页签 zzz011 过滤挂 __fx | 查询腿一致·**②P4 活过滤未随迁立档**（形制异如实分记） |
| 变更合同信息(审核) | doModifySh 双 HQL 门→htbg 弹窗（TC92 快照＋TB91('21','2')·isValidate 缺陷＋联动注释死＋双保存互链） | 无 htbg 表单页（bc 只读） | **④P3-1 立档＝03册 行1「未验证（前端缺口）」现行亲核仍成立** |
| 变更基本信息 | doModify1 '25' 防重门→mod1 弹窗（PRC_PARSE_AAC002＋无变更项目门） | 无 mod1 表单页 | **④P3-1 同上＝行2 现行仍成立** |
| 基本信息变更(不审核) | openAc01→jbxx 弹窗（ac01Store 直更·REQ-04f33743→网关 changeJbxx） | azba 个人信息编辑（REQ-azba_cont-ac01Store-Save→AzbaService.changeJbxx·query.js :184-:191） | **行3「一致」维持·载体差异如实记**（azba 通道另载体非 tdbc 卡直呼） |
| 导出 | toolbar export="1"（jsp :115＋图标实拍） | 无导出通道 | **④P4-2 立档（弱）** |
| 列族 | fixed 2＋header 25＝27 cells | 默认 12/195 交集 1（aab004） | **④P4 立档**（I014 口径） |
| 死窗 4 | bg_bsh/bg_bsh_1/mod2/cb（③⑥段甄别·mod2 联动全活孤儿） | 无对应 | 死窗·不立档（旧端已死）·卡在册形制如实记 |

## ⑫ 联动预告＋候裁汇总

本册立档 4（②1＋④3＝池② 1·池④强 1 弱 2）→清册联动 work/link_245.py（与 I010 册合并波）。候裁汇总：①REQ-tdbc_cont-tc92Store-Save 孤儿卡归属（③段·候裁勿径改）②网关路由行漂 :427-437→:461-:473（03册 引用行候勘·勿径改如实记）·title 非候裁·R031 本域不动。
