# I084-tdad 协议信息审核 — 全键级册（B1 第 29 份）

> 页身份：人才派遣管理→审批角色→审核台第二页签「协议信息审核」（**无独立页签挂接**·新侧 `audit.js:770` el-tab-pane name="tdad"·深链接 `?tab=audit&sub=tdad`）｜旧页 `td/a/d/tdad_cont.jsp`（cont js 166 行＋四弹窗 js/jsp 对·ds 12）｜`?tab=audit` 首页签=tdbd（I006 域·勿混）
> 判定：**已接（主体四腿）**——①批量通过 proc `PKG_RCPQ.PRC_COMFIRM_SH` 同名直调（`batchPass2` flag'3' 死参·057 B6-1 TdbfAuditCoreCases 已移植 bc57 41 断言）；②查询腿 `REQ-tdad_cont-tb91Store-Q` **同号直用**（audit.js **:519**·registry IN **:9777**）；③单笔四弹窗 DLG2 复刻→`TdaProtocolCases.auditProtocol` 四支（02册 表行12 桥单 155/T2 已收编·**本批回源 12 支与旧 proc 本体逐句一致铁证**：work/pkg_rencaipaiqian.sql:904-965）；④不通过必录门（auditProtocol :255-256·旧 doChange :56-65 语义）。×真缺口＝**弹窗回显/红显比对面收窄**（旧弹窗全字段表单＋bgsh 九对红显 vs 新 DLG 壳 19 字段 descriptions 白名单→池④弱件·I118 P3 同形态）。×有意差异＝旧 xuqsh `vx.errMsg` ReferenceError 报错被吞→新侧 errMsg 正常透出（**旧病收口**·⑤候裁）；批量 '12' 尾链盖章差＝02册 表行13 已登记维持。
> worklist 顺位第 26 位｜n=2：R026/R027（核销见 §七：**两行亲验保留·零错吸·锚漂两处如实申报归对账批**——「协议」关键词就近错配预警通过·两元核验第二元全过）

## 一、三证合一

| 证 | 实文 |
|---|---|
| ①旧菜单树/角色清单 | 二期《01-单位协议与档案.md》:90-113（tdad 节「实测 DOM+代码级」：4 键表〔查询/清空条件/批量通过/单笔审核〕＋批量四支行号＋单笔四弹窗表〔xinqsh 新签/xuqsh 续签/bgsh 变更/zzsh 终止〕＋**旧侧缺陷面四项**：批量 '14' WHERE 错列恒 0 行〔:4977-4981〕·xuqsh js:143→:149 vx.errMsg·bgsh js:198 ATB90AA 覆 NULL·旧协议恢复语句被注释〔proc body〕）＋《角色界面清单/单位管理+统计.md》:384-438（tdad 节：健康度「✅ 存活(卷11 判读)」·条件 7 字段·TB91 24 列网格·批量通过→proc·四弹窗保存两型〔xinqsh/bgsh/zzsh 挂 REQ-tdad_dialog_*-tb90Store-Save update＋saveWithOther 双 store·xuqsh 挂 proc PRC_协议续签审核〕） |
| ②DS rowSetName | a/d 目录 ds 12 件全录（2026-12-08 亲扫·**勘正 211 单任务口径「14」**）：tb91Store_grid.ds.js:17／tb91Store_query.ds.js:17／tb91Store_xqsh.ds.js:17→`baseDB.T.TB91`（cont 主网格/查询/四弹窗审核保存目标三 store 同表）＋tb90Store.ds.js:17／tb90Store_tmp.ds.js:17→`T.TB90`＋tb92Store.ds.js:17／tb92Store_detail.ds.js:17→`T.TB92`（bgsh 变更前像）＋tb93Store.ds.js:17→`T.TB93`＋ab01Store.ds.js:17→`A.AB01`＋v_ab01_tb90Store.ds.js:17→`V.V_AB01_TB90`（bgsh 单位信息）＋tb90Store_detail_tb90_contactsSet.ds.js:17→`T.TB90_CONTACTS`＋tc90$_1Store.ds.js:17→`T.TC90$_1`；其中 tb90Store_tmp/tb92Store_detail/tb90Store_detail_tb90_contactsSet/tc90$_1Store 四件 js 逻辑零 getDS 引用（JSP 绑定或历史残留·⑥死候选） |
| ③cont.js 实挂 | tdad_cont.js **:68** `REQ-tdad_cont-tb91Store-Q`（doQuery :66-72·registry IN interactions.json **:9777-9788**·type Q·stores [tb91Store_grid]·硬条件 `atb911 in ('11','12','13','14')` 无 order by）＋**:28** proc `PKG_RCPQ.PRC_COMFIRM_SH`（doPass :19-56·paraIn 7 参 :29-36〔atb910 串+flag"3"+经办五件套 aae011/017/019/020/022〕·**atb912 恒 '3' 死参**＝尾链盖章无条件·成功「审核保存成功！」:46·守卫「请至少选择一条数据！」:53）＋doLeader :84-166 四弹窗分派（url **:92** xinqsh／**:110** xuqsh／**:128** bgsh／**:146** zzsh·dialogData {atb91z,atb910}）；新侧 audit.js **:519** 同号直用（load2 :516-527·atb911__in:"11,12,13,14"·sub=tdad 页签）＋**:529-537** batchPass2（同名直调 SH·flag'3'·成功「协议批量审核完成」:534＝文案形变如实记）＋**:542-555** DLG2 四弹窗路由＋**:571-589** saveDlg2（必录门 :578-579·api.interaction audit 键 :582-584→InteractionGatewayController :504-514 audit 节→TdaProtocolCases.auditProtocol） |

双副本：`pages/td/a/d/` **23 文件**（cont js/jsp＋弹窗 js 4＋弹窗 jsp 5〔xqsh.jsp 无 js＝⑥死候选〕＋ds 12＝2+4+5+12）vs `lemis/pages/td/a/d/` **全 IDENTICAL**（diff -rq 0 diff·0 missing·2026-12-08 实测）。

## 二、键级（主面 2 写键＋查询/清空条件＋单笔四弹窗）

| 键 | 旧行为（旧源实文） | 新行为（新源） | 判定 |
|---|---|---|---|
| 批量通过 jsid_pl（JSP **:119**「批量通过」） | doPass :19-56：多选 atb910 串→proc `PKG_RCPQ.PRC_COMFIRM_SH`（:28）paraIn 7 参 flag"3"（:29-36·**atb912 恒'3'**＝通过盖章无条件·不通过路径在 proc 内不可达）→「审核保存成功！」(:46)+doQuery(:47)；守卫「请至少选择一条数据！」(:53) | batchPass2（audit.js :529-537）同名直调 SH 同 7 参形→「协议批量审核完成」(:534)＝**文案形变如实记**；SH 分派器 17 支 TdbfAuditCoreCases 在库（057 B6-1·bc57 41 断言·**'14' 支源 bug 忠实保留**：TdbfAuditCoreCases.kt **:22** 头注+**:107 注释/:108-109 语句**〔211批勘误l：粒度精化〕 `WHERE ATB910=R_TB91.ATB91Z` 错列恒 0 行静默无效＝旧 :4977-4981 缺陷随迁·隔离月对拍必列） | **一致（① P1）** |
| 单笔审核 btn_leader（JSP **:120**「单笔审核」） | doLeader :84-166 四弹窗分派（atb911 11/12/13/14→xinqsh/xuqsh/bgsh/zzsh·url :92/:110/:128/:146·dialogData {atb91z,atb910}·回执「审核完成！」）；四弹窗 doSave 逐字：**xinqsh** :76-92 无 proc（'3'→tb90.atb90r='3'+aae100='1'/'4'→'4' :79-84→REQ-tdad_dialog_xinqsh-tb90Store-Save :85+saveWithOther(tb91Store_xqsh) :86）；**xuqsh** :123-155 proc `PKG_人才派遣.PRC_协议续签审核` 9 参（:129-138·**回源 :933-960**：'3'→新协议 '3'/'1'+旧协议(R_TB91.ATB900) '5'/'0' 两 UPDATE·不通过→新 '4'＋**旧协议恢复语句注释死 :945-949**（含 TB93 迁回块）＝从未上线·TB91 盖章 :951-960；**proc 头注释 :902「更新协议下所有人员到新续签的协议下」与正文不符＝无人员迁移腿＝旧侧自身注释漂移·勿引**）；**bgsh** :190-237 无 proc（TB92→TB90 十列回写 :196-209·**:194** 注释「修改变更字段列表时不要忘记修改 pkg_rcpq.PRC_COMFIRM_SH」＝与批量 proc 联动铁证·**:198 atb90aa 自拷贝缺陷**（右侧漏下划线取原值列·atb90aa 永不更新）·红显比对九对字段 **bgsh.js** :104-134〔211批勘误l：文件名注记·212验收⑹1〕）；**zzsh** :68-84 无 proc（'3'→atb90r='5'+aae100='0'/'4'→'4' :71-76） | DLG2 四支（audit.js :542-555 路由·saveDlg2 :571-589→auditProtocol）：**11 支** :260-263＝xinqsh 逐句同（'3'→'3'+'1'/'4'→'4'）；**12 支** :264-274＝xuqsh proc 本体 SQL 直写复刻（'3'→新 '3'/'1'+旧协议 b91["atb900"] '5'/'0'·不通过→'4' 不恢复＝旧 :945-949 注释死语义忠实·「未查询到审核信息」:267＝proc :929 verbatim）；**13 支** :275-286＝bgsh 十列回写（**:282 `b92["atb90aa"]` 原值列注释「旧 bgsh.js:198 忠实: 原值列非 atb90aa_」＝**缺陷忠实随迁**·与批量 SH '13' 支取 atb90aa_ 不同源＝**两态并存** 头注 :240-242 如实登记）；**14 支** :287-290＝zzsh 逐句同（'5'+'0'）；四支 TB91 盖章 :293-296＝proc :951-960 同列族；必录门 :255-256「审核不通过必须录入审核意见」＝旧 doChange :56-65 语义；02册 表行12（**:229**）桥单 155/T2 收编（原一刀切 {atb90r:'3',aae100:'1'} '14' 值全错/'13' 缺十列 抄回废除） | **一致（① P3·02册 表行12/13 母锚＋本批回源铁证）** |
| 查询 btn_query／清空条件 btn_reset（JSP :92「查询」/**:93「清空条件」**·非「重置」verbatim） | doQuery :66-72：tb91Store createCondition(form_1)＋硬条件 atb911 in 11-14→**REQ-tdad_cont-tb91Store-Q**(:68)；**装载自动查询**（page_init :14-15 doList()+doQuery()＝进页即查待审列表·只读 safe 形制）；page_init :13 form_atb912.setValue('2')（默认待审）＋:5-8 四活 connect | load2（audit.js :516-527）**同号直用**（:519·atb911__in:"11,12,13,14"＋atb912:"2" 预置 :144 f2）＝**已接**；重置键 label 待 probe207 实拍 | **一致（① P2）** |

条件域 7 字段（JSP :39-79 亲读）：atb911「审核类型」codelist(:39)＋atb912「审核标志」codelist readonly(:45·:48)＋**aab00e「组别」**(:51)＋aae019「提交经办人」like(:59)＋**aae036_1「提交经办日期开始」>=(:65)＋aae036_2「提交经办日期截止」【verbatim 怪值】sqlopera '<+'(:71·:74)**＋aab004「单位名称」like colspan3(:79)。网格 24 列（角色清单 :384-438·toolbar paging="1" print="0" **export="1"** :115＝旧侧网格自带导出·新侧 wb-pager 口径注记）。

**弹窗回显面对拍（真缺口主体）**：旧四弹窗＝全字段表单（xinqsh 105L jsp 协议全字段＋bgsh.js 268L **红显比对九对字段** :104-134〔211批勘误l：文件名注记〕「变更前/变更后不等时 label 包 `<font color='red'>`」·atb90z 比对注释死 :135-137·变更信息(4)(5)(6) 注释死 :139-170）vs 新 DLG 壳（audit.js :873-907）：el-descriptions **19 字段白名单**（:875-877·atc900/aac002/aac003/atb90r/aae100/atb900/atb903/atc90a/atc90c/atc90d/aab004/atb931/atc90g/atc909/bbb001/aaa203/atc920/atb910/atb912·有值才显示）＋审核结果下拉 3/4（:882-887·AA10 ATB912 in('3','4') 同族）＋审核意见（:889-892·不通过必录 placeholder）＋审核内容 atb913（:897-898 旧系只读展示列注记）＝**红显比对面整缺＋协议全字段回显收窄为 19 白名单**→池④弱件（I118 P3 24label/7列 同形态）。

⑥死缺陷组（申报不占行）：①`tdad_dialog_xqsh.jsp` **无对应 js**（目录亲扫·四弹窗 js 只有 bgsh/xinqsh/xuqsh/zzsh 四对·xqsh.jsp 疑 xinqsh 旧版残骸＝不可达死件候选）；②xinqsh doChange connect 注释死（:8·函数体 :28-37 在）；③bgsh :135-137 atb90z 比对＋:139-170 变更信息(4)(5)(6) 两注释死块；④旧侧条件怪值 aae036_2 sqlopera '<+'（:74·同 tdck form_bj :176 之 2 例）；⑤四弹窗 tb91 条件风格差（xuqsh :97 atb910 数值无引号 vs xinqsh :58 带引号＝同列不同风格如实记）；⑥grid toolbar export="1"（:115·旧网格导出·新侧 wb-pager 标准面注记）。

## 三、通道/REQ 表

| REQ/proc | 旧挂载 | 新库 |
|---|---|---|
| REQ-tdad_cont-tb91Store-Q | doQuery :68（type Q·tb91Store·硬条件 atb911 in 11-14） | **IN registry :9777·audit.js :519 同号直用**（load2·sub=tdad·PG tb91 审核域 871 行·待审 atb912='2' 14 行〔2026-12-08 psql 实测〕） |
| PKG_RCPQ.PRC_COMFIRM_SH（proc） | doPass :28（批量·flag"3" 死参 7 参） | **同名直调**（batchPass2 :529-537·SH 常量 audit.js :39）＝proc 已移植（057 B6-1·17 支分派器·**'14' 源 bug 忠实** :22/:107/:108-109〔211批勘误l：粒度精化〕·'23'/'27' 不在分派器走 PRC_员工终止审核_批量） |
| REQ-tdad_dialog_{xinqsh,xuqsh,bgsh,zzsh}-tb90Store-Save | 四弹窗 doSave :85/:—/:230/:77（update·双 store saveWithOther） | **registry dialog 16 REQ :9561-9777 在册→网关 audit 节**（InteractionGatewayController :504-514→TdaProtocolCases.auditProtocol :247-296 四支 SQL 直写＝**通路替换（02册 表行12 已裁「一致(分支写链)」）**） |
| PKG_人才派遣.PRC_协议续签审核（proc） | xuqsh doSave :129-138（9 参·纯过程调用） | **auditProtocol '12' 支 SQL 直写复刻**（:264-274·02册 表行13 已裁「通路替换(过程体等价)」·本批回源 pkg_rencaipaiqian.sql:904-965 **逐句一致铁证**〔02册引 audit_PKG_人才派遣.sql:916-966 为前批 dump·两次 dump 行漂 12=工具头注处理差·过程体同文〕）；批量面 SH '12' 支多尾链盖章＝02册 表行13「有意差异维持」 |
| PRC_协议续签审核 不通过恢复腿 | proc :945-949 注释死（含 TB93 迁回块）＝从未上线 | 不搬如实注记（auditProtocol 不通过支仅 '4' :271-273＝语义忠实） |

**同步表口径注记**：TB90/TB91/TB92/TB93＝旧库原始同步表（PG 侧只读不改造·全量同步族）——auditProtocol 行级 UPDATE 落同步表面；**已移植在库过程**（后端收官波次交付·并发窗口语义随隔离月对拍裁示·此处仅口径注记）。

## 四、③.9 六类闭合（机械对点：计数行＝表行）

| # | 类 | 件 |
|---|---|---|
| P1 | ① | 批量通过 proc COMFIRM_SH 同名直调（batchPass2 :529-537·flag'3'·'14' 源 bug 忠实随迁 :22/:107/:108-109〔211批勘误l〕·02册 表行11 同构注记）＝已接面 |
| P2 | ① | 查询腿 REQ-tdad_cont-tb91Store-Q 同号直用（:519·registry :9777·atb911__in 同硬条件）＝已接面（R026/R027 母锚域） |
| P3 | ① | 单笔四弹窗 DLG2 四支复刻→auditProtocol（11/12/13/14 逐句对拍＋回源 proc 本体一致·必录门·TB91 盖章）＝已接面（02册 表行12/13 收编） |
| P4 | ② | 条件域收窄 7→4（组别 aab00e＋提交经办日期区间 aae036_1/2 缺·含旧怪值 '<+' 不搬注记）——audit 标准面＋高级组合条件机制已覆盖（12c2fb2 架构）＝**已接面不立档·旧 7 字段专属件＝A45 批扩围候选注记**（I144 P2 同案） |
| P5 | ④ | 弹窗回显/红显比对面收窄（旧全字段表单＋bgsh.js 九对红显 :104-134〔211批勘误l〕 vs 新 DLG 壳 19 字段 descriptions 白名单 :875-877）→**池④弱件**（I118 P3 同形态·立档 1 行） |
| P6 | ⑤ | 旧 xuqsh :149 `vx.errMsg` 未定义变量 ReferenceError＝不通过失败分支报错被吞→新侧 auditProtocol errMsg 网关 {error,code:-1} 正常透出＝**旧病收口·候裁申报**（02册 表行9 delError「旧病收口已登记」同形态）；02册 表行13 批量 '12' 尾链盖章差已登记维持（不重复计） |

计数行：①3＋②1＋③0＋④1＋⑤1＋⑥0＝**6 行**（6=6 ✓·立档 1 行＝仅 P5 池④弱件·①已接面/P4 注记/⑤候裁不立档·⑥死组申报不占行）。

## 五、隔离月候选

1. 单笔四支行级对拍（同 atb910 四类型各通过/不通过双态：TB90.atb90r/aae100 终态＋TB92→TB90 十列抄回逐列 diff＋**atb90aa 两态并存**〔单笔抄原值 vs 批量抄变更列〕＋TB91 盖章七列对拍·auditProtocol envelope vs proc OUT 参数）。
2. 批量 '14' 源 bug 忠实面隔离验证（错列恒 0 行静默无效·两侧均无效果·差异仅耗时——对拍记录「双侧同静默」即忠实证）。
3. 查询腿行集对拍（硬条件 atb911 in 11-14＋atb912='2' 默认＋7 字段组合 vs load2 4 字段＋__f 组合等价性）。
4. 同步策略裁示候选（auditProtocol 写 TB90/TB91 同步表面·并发窗口语义——与全宗行级写面同案）。

## 六、运行时一证（在册实弹＋probe207 只读探针）

**在册实弹**：bc57 41 断言（057 B6-1 COMFIRM_SH 17 支分派器 e2e）；02册 表行12 桥单 155/T2 DLG2 四支复刻收编（旧源锚四弹窗 doSave 亲读在册）；本批回源 PKG_人才派遣.PRC_协议续签审核 本体（work/pkg_rencaipaiqian.sql:904-965·2026-12-08 dump 亲读·12 支逐句一致）；PG tb91 审核域 871 行（待审'2'=14）。

probe207_live.json（**verdict=true**·写键全未点）：旧侧 8091 `/pages/td/a/d/tdad_cont.jsp` 浏览器装载（**page_init :14-15 装载自动查询＝只读 safe 形制**〔206 批备案形制·自动查询为读非写〕）——主面 4 键 label 实拍全中 verbatim（btn_query「查询」/btn_reset「清空条件」/jsid_pl「批量通过」/btn_leader「单笔审核」）＋条件域 7 字段 label 全读（atb911 审核类型/atb912 审核标志/**aab00e 组别**/aae019 提交经办人/**aae036_1 提交经办日期开始/aae036_2 提交经办日期截止**/aab004 单位名称＝P4 收窄面旧侧实拍佐证）＋typeof 四函数全 function（doQuery/doReset/doPass/doLeader·**首跑 tdad_funcs 误用 tdck 页句柄＝探针 bug·补跑修正后四 function 定谳·json 已注 probe_note**）＋**自动查询行集实弹 grid_1 9 行**（tb91 待审域·REQ-tdad_cont-tb91Store-Q 旧侧通路佐证·待审 14 行分页首屏 9）＋pageerrors 0 条；新侧 8080 `?tab=audit&sub=tdad` 深链接（「协议信息审核」tab present 实拍＋load2 只读实弹 **10 行**＝REQ :9777 新侧通路实弹·DLG2 不开·batchPass2 不点）。产物 work/probe207_live.json＋work/tdad_live.png＋work/new8080_audittdad_live.png。

## 七、R 核销与归属裁决（「单载 vs 回源」对照）

| R | 单载预设（211 指导单） | 回源实锚（盘点表原文行亲读＋册实文亲读） | 判 |
|---|---|---|---|
| R026 | 挂 I084-tdad | 盘点表 :37 `｜R026｜审核台17支(02)｜:214｜一致｜tdbd 批量通过(tdad 同构)｜展示只读｜批3｜`→02册 锚 :214 亲读＝「## 10. 业务逻辑对照表」**标题行＝锚漂**；真身＝02册 **:228 表行11**＝「tdbd 批量通过(tdad 同构)｜全选→COMFIRM_SH[tdad_cont.js:19-54]｜batchPass2 同[audit.js:194-202]｜一致」＝**真身 tdad 批量通过吻合**（行内锚 :194-202 系 batchPass1 tdbd 本体+「tdad 同构」注记指 :529-537 batchPass2·两版并存·行内锚无错） | **亲验保留** ✓（锚漂申报：盘点表 :214→实 02册 :228＝对账批重钉·199 批 R028「锚漂表头行」同族累计第 3 例） |
| R027 | 挂 I084-tdad | 盘点表 :38 `｜R027｜审核台17支(02)｜:215｜一致(分支写链, 消费腿注记)｜tdad 单笔路由｜结合部｜批1｜`→02册 锚 :215 亲读＝**空行＝锚漂**；真身＝02册 **:229 表行12**＝「tdad 单笔路由｜11/12/13/14[tdad_cont.js:84-165]｜已修复(桥单 155/T2): DLG2 四支按旧 dialog doSave 分派复刻…→TdaProtocolCases.auditProtocol；旧源锚=xinqsh.js:76-92/xuqsh.js:123-155/bgsh.js:190-237/zzsh.js:68-84 亲读｜一致(分支写链)」＝**真身 tdad 单笔四支吻合＝本册 P3 母锚** | **亲验保留** ✓（锚漂申报：盘点表 :215→实 02册 :229＝同上对账批） |

**单载 vs 回源结论**：两行全保留·**零错吸**——「tdad 与 tdae 近邻·『协议』关键词就近错配」预警通过：两元核验第二元（旧挂载页路径）亲验＝R026 行内锚 tdad_cont.js:19-54＋R027 行内锚 tdad_cont.js:84-165 全 tdad 域实文·02册表行11「tdad 同构」系明示注记非错挂·tdae 域（表行14 处理门槛）未涉。防复发：锚漂族（标题行/空行锚）已在 199 批 R028 成文·本批 +2 累计归对账批重钉（盘点表本体不动）。

## 八、复测指引与探针产物

- 探针脚本 work/probe207_live.py（8091 tdad＋tdck 双页＋新侧 8080 ?tab=hz＋?tab=audit&sub=tdad）；产物 probe207_live.json＋截图，work/ 归属本批新名无覆写。
- P5 弹窗回显/红显面补面候排期（池④弱件·候指导方裁）；P6 errMsg 收口候裁；批量 '14' 源 bug 忠实面＝隔离月对拍必列（非缺口）；锚漂两处归对账批（盘点表 :37/:38→02册 :228/:229）。
