# I066-azab 单位基本信息变更（B1 第 32 份·213 批）

> 项定位：旧 az/a/b/azab_cont.jsp（单位档案域·10册审批面表行10）｜新工作台「审批·参数协议」?tab=approval&sub=azab（approval.js azab 区块）。
> 判定：**已接（查询＋保存两腿·过程等价面）**——①查询腿 `REQ-azab_cont-ab01Store-query` 同号直用（registry :10801·approval.js :170）；②保存腿 `REQ-azab_cont-ab01Store-save` 同号直用→`AzCases.auditUnitUpdate`（:94-113）＝旧 azabService.update→PKG_基本信息.PRC_单位基本信息变更 **规格重写等价面**（auditAb06 :321-338 与旧 proc body 逐环节对齐·R236 判据表 11 环节 8 一致 1 有意差异 2 缺口候选）。×真缺口＝**AB06 审计 aae036 经办日期缺写＋CB20 广播腿未迁**（过程等价面缺口·池④弱×1 行立档·**214 裁准⑤＝P3 改挂池③后端过程池·勘误批 m① 落清册**）＋**aab00a 双校验＋附属键族未迁**（池④弱×1 行立档·防呆面 **214 裁准⑦＝第一阶段允许项候选采认**）。×形状差异（旧单行 QuickSearch 绑定→新网格+分页工作台化·10册 :40「形状差异注记」口径维持）。×旧逐字段 COMMIT vs 新单事务＝事务形状形变注记（PG 毒化铁律4 正当）。
> ③.9 计数：①3④2⑤1＝**6 行**（⑥死组申报不占行·立档 2）。

## ① 项定位（三证）

- 旧：az/a/b/azab_cont.jsp（227 行）＋azab_cont.js（128 行·8 函数）＋ab01Store.ds.js（488 行·rowSetName …baseDB.A.AB01 :17·azab_cont.jsp:18 装载）；审批.md :309-:326；10册 :40 表行10＋§2.3 :149-:160＋表行8 :303。菜单=审批面「单位变更」。
- 新：approval.js azab 区块（state :63·函数 :166-187·模板 :488-507）＋AzCases.kt（500 行·com/jlrc/rcpq/service/az/·auditUnitUpdate :94-113＋auditAb06 :321-338）。菜单=工作台「审批·参数协议」→「单位变更」页签（深链接 ?tab=approval&sub=azab）。
- 双副本：az/a/b/ 3 文件 IDENTICAL 0 diff。**同 rowSetName 两副本 ds 标签口径差如实记**：az/a/b/ab01Store.ds.js 与 td/a/a/ab01Store.ds.js 30 diff 行（aab301「所在地区划[代码]」vs「所在地区划」等·纯列元数据·互为镜像标签）。

## ② 旧系统全链（按键级·三层存活性核查）

### 宿主页 3 键＋QuickSearch 3（全活·无网格无页签无注释死 connect）

| 键 id | label | 通道 | 三层判定 | file:line |
|---|---|---|---|---|
| jsid_save | 保存 | 前置 aab00a 全数字校验(:71)＋唯一性 HQL 门(:74-78「【单位编号】不能重复！」:76)→REQ-azab_cont-ab01Store-save(M)→azabService.update | ①活 :7 ②可见 ③过 | jsp:29；js:7/:66-90 |
| jsid_reset | 清屏 | 纯前端 resetForm:93（aaa031 disabled :98-100） | ①活 :6 ②可见 ③过 | jsp:28；js:6/:93-101 |
| jsid_concat | 联系人维护 | 弹窗 az/a/a/azaa_dialog_contact.jsp（传 aab001/aab004） | ①活 :9→doContact:43 ②可见 ③过 | jsp:27；js:9/:43-64 |
| qs_aab004（toolbar） | 输入单位名称（configId=ab01） | onSelect→doSelectAb01:103（REQ-azab_cont-ab01Store-query :106→parentid 根节点判 aaa031 必录开闭 :108-123〔aab00e 支注释死 2 处 :115-116/:121-122〕→bind :124＋bae011 回填 :125） | ①活 :5 ②可见 ③过 | jsp:33-34；js:5/:103-128 |
| jsid_aaa031（表单内） | 险金户头名称（configId=qs_aa03） | onSelect→doSelectAa03:28（回填 aaa030/aaa031 :30-31）＋onClear→doClearAa03:37 | ①活 :10-11 ②初始 disabled 由 doSelectAb01 按父节点判 ③过 | jsp:179/:182；js:10-11 |
| jsid_bae011（表单内） | 关联经办人（configId=sys_org_user_unit） | onSelect→doSelectAae011:16（回填 bae019 :22）＋onClear→doClearAae011:25 | ①活 :12-13 ②可见 ③过 | jsp:193/:196；js:12-13 |

page_init :2-15（connect 6 组＋resetForm :14 纯客户端）＝**无自动查询无写库＝probe safe（无自动查询形）**。条件域＝qs_aab004 单一快选（无条件表单）。表单 25 label（probe208 实拍·含 _customlabel 关联经办人＝审批.md 漏登第四例印证）。

### 后端（azabService.java 102 行）

- **update :48-100**：aab001 空判 throw -30032 :54-60→modifyColName 逐字段循环 :69-91——每字段调 **`PKG_基本信息.PRC_单位基本信息变更`**（:76·paraIn 九参＝[aab001, FIELD 大写, 'AB01', 变更前, 变更后, aae011, aae017, aae019, aae020] :79·appCode<1 抛 errMsg :82-86）→循环毕 `hntl.saveOrUpdate(ab01)` :92-93。**旧缺陷面两处如实记**：①`:51 new SysUserInfo()` 空对象→AB06 经办入参 :79 后四参全空（01卷 :160 坐实）②**:66-78 columnName/columnValue 串接累积变量构建后从未使用＝死赋值对**（⑥死组）。
- proc 侧（PACKAGE_BODY_PKG_基本信息.sql）：audit 四列 aae0b1-b4 形参 :1078-1080＋INSERT :1126-1129；**aae0b2=列中文注释** USER_COL_COMMENTS 查询 :1093-1096＋:1127；三序号 SEQ_SYS_BAZ001/BAZ002/AB06_ID :1121-1123；aae035=SYSDATE :1125；**aae036=SYSDATE :1134**；逐字段 `IF P_APPCODE=1 THEN COMMIT ELSE ROLLBACK` :1143-1146；**变更广播 PRC_AB01_UPDATE :1137→cursor :965 硬编码 TABLE_NAME='CB20'**（排除 AB01/AB06 :1017-1022→按类型拼 SET :1037-1052→WHERE AAB001 :1058-1063＝把变更列按类型动态 UPDATE 到 CB20 同名列·广播面窄于表面语义）。

## ③ 新系统全链（approval.js azab 区块＋AzCases）

| 键 | label | 端点/通道 | file:line |
|---|---|---|---|
| 查询 loadAzab | 查询 | GET REQ-azab_cont-ab01Store-query `{store,page,pageSize,aab004__like}` | approval.js:166-175（REQ :170·tip :491-494） |
| 表格行选 pickAzab | — | 回填 AZCOLS 9 列表单（sel=查询全行） | approval.js:176-179（挂 :496-498） |
| 保存 saveAzab | 保存 | POST REQ-azab_cont-ab01Store-save `rows:[Object.assign(sel,form)]`+aae011（**整行全列送 diff**） | approval.js:180-187（REQ :182·tip :502-505 note「→azabService.update→PRC_单位基本信息变更(auditUnitUpdate)」） |

网格 5 列（:497 aab001/aab004/aab00a/aab998/aae005）＋表单 AZCOLS 9（:125·两页与 azaa 共用）＋条件 1（aab004__like :490·空值被 api.js:45 过滤）。ab01Store 元数据 58 列全中文 label（xa-metadata.json）。

**auditUnitUpdate :94-113 逐行**：meta=ab01Store :96-97→aab001 空 throw「缺少 aab001」:98（旧 -30032 文案差语义一致）→orig=em.find 缺 throw「单位不存在」:99→**整行 diff 循环 :101-109**（跳过 __*/aab001 :102＋old==new→continue :105＝仅变更列进审计＝旧 while 循环同判）→label=xa-metadata 列中文名 :106（**等价：旧=Oracle USER_COL_COMMENTS 字典→新=JSON 元数据**）→auditAb06 :107→applyRow 整行落库 :110→merge :111。

**auditAb06 :321-338**：三序号 :324-326（seq_sys_baz001/baz002/ab06_id）＝旧 :1121-1123 一致；aae0b1-b4 :328-331＝旧 :1126-1129 一致；经办四要素 TEST_USER :332-335＝旧 :79 空对象→**有意差异（试点占位·01卷先例同族）**；aae035=now :336＝旧 :1125 一致；**aae036 未写（恒 NULL）＝缺口候选 A（旧 :1134）**。

**R236「一致（过程等价面）」判据表（11 环节·agent 亲读旧 proc body＋新 Kotlin 双侧实文）**：触发面仅变更列=一致／过程名（Kotlin 内联 auditAb06·:25 申报）=有意差异／审计四列=一致／列中文注释源=等价／三序号=一致／经办四要素=一致（试点占位）／aae035=一致／**aae036=缺口候选 A**／AB01 落库=一致／**变更广播 CB20=缺口候选 B**／事务形状=形变注记（旧逐字段 COMMIT :1143-1146 vs 新 @Transactional 单事务＝PG 毒化铁律4 正当）＋aab001 空守卫文案差/调用失败透出=等价。

**附属键族未迁（收窄·④弱）**：联系人维护 jsid_concat（azaa 页有对应键 :466-469＝跨页收窄注记）＋关联经办人 jsid_bae011＋险金户头 jsid_aaa031 两 QuickSearch＋清屏（新页无）。**aab00a 双校验未迁**：全数字判 :71＋唯一性 HQL :74-78 两文案「【单位编号】不能重复！」/「输入不合法，请核查!」（新侧无·网关侧唯一性约束差异如实记）。

## ④ 覆盖判定与计数（③.9）

| # | 类 | 内容 |
|---|---|---|
| 1 | ① | 查询腿 REQ-azab_cont-ab01Store-query 同号直用（单行 QuickSearch→网格+分页＝形状差异注记·10册 :40 口径维持） |
| 2 | ① | 保存腿 REQ-azab_cont-ab01Store-save 同号直用→auditUnitUpdate :94-113（整行 diff＝旧逐字段循环同判＋PRC 规格重写等价申报 :25） |
| 3 | ① | AB01 落库＋AB06 留痕主链（auditAb06 :321-338 四列/三序号/aae035 全同） |
| 4 | ④ | **过程等价面缺口**：aae036 经办日期缺写（旧 proc :1134→新恒 NULL）＋PRC_AB01_UPDATE→CB20 广播腿未迁（旧 :965/:1017-1063）→池④弱 P3（R236 判「一致」维持＋缺口注记·候裁池别归属→**214 裁准⑤＝改挂池③后端过程池·勘误批 m① 已落清册**） |
| 5 | ④ | **aab00a 双校验＋附属键族未迁**（纯数字+唯一性两门 :71-80＋联系人/经办/险金户三 QuickSearch＋清屏）→池④弱 P4（防呆面 **214 裁准⑦＝第一阶段允许项候选采认**） |
| 6 | ⑤ | 事务形状形变（旧逐字段 COMMIT vs 新单事务＝PG 毒化铁律4 正当·如实注记）＋ab01Store 两副本 ds 标签口径差注记 |

⑥死组申报（不占行）：aab00e 必录支注释死 2 处（:115-116/:121-122）＋azabService 死赋值对（:66-78 构建未用）＋旧 :51 空 SysUserInfo 经办全空（不搬注记·新 TEST_USER 替代）＋registry 死挂 1（REQ-azaa_cont-ab01Store-save :10862·azaa 页用 -Update :10873）〔**215 批勘正＝非纯死挂**：该码系旧侧删除腿专用通道——azaa_cont.js:86 doDel 实挂小写 save 分码（旧 XML 两 bean 分码并存 save=LemisBusinessMgrPoJo.update :29-33≠Update=azaa_azaaService.update :43-47）＋写入重放战役 vol31:5-8 运行时旁证＝**删除腿未迁面**（新侧通路完备 UpdateExecutor.kt:88-95 __state:'deleted' 分支·仅前端未渲染删除键＝有意差异不搬·详见 I065-azaa.md §⑧3）〕。

**立档 2 行**（池④弱×2·pending (a)）。

## ⑤ 测试数据与隔离月

- PG 实测：ab01 989 行（旧 986）＋ab06 2892 行（AB06 留痕链在库·aae036 列存量 NULL 率可实测）＋ab07 1 行（联系人表 PG 侧近空＝azaa/azab 联系人腿未启用佐证）。夹具候选=改 ab01 一非关键字段（如 aae005 地址）走保存→验 AB06 新行（aae0b1-b4 有值+aae036=NULL 缺口复现）＋aab00a 重复校验缺位复现（新侧可存重复 aab00a）。
- 同步表口径：AB01/AB06/AB07 在同步族（写两次同步间窗口＋probe 标记隔离）。

## ⑥ 人工复测（probe208·213 批）

- verdict=true（work/probe208_live.json＋azab_live.png＋new8080_azab_live.png·写键全未点·pageerrors 全程 0）：旧 8091 azab 主面装载＝**无自动查询无写库（safe 形）**·键 label 实拍（保存/清屏/联系人维护 visible=true）＋表单 25 label 全读＋typeof 四函数（doSave/doSelectAb01 function·doQuery/doDel undefined＝本页无此函数如实记）；新 8080 ?tab=approval&sub=azab 深链接直达＋查询实弹 **grid 22 行**＝REQ-azab_cont-ab01Store-query 通路实弹。
- 双副本 3 文件 IDENTICAL 0 diff。

## ⑦ R 核销

| R | 盘点表锚 | 判 | 回源实锚 |
|---|---|---|---|
| R226 | 盘点表 :237「审批面(10)｜:40｜一致（形状差异注记）｜单位变更(azab)｜结合部｜批1」 | **亲验保留** | 10册 :40 表行10 verbatim 吻合（az/a/b/azab＋ab01Store→AB01（az/a/b/ab01Store.ds.js:17）＋azab_cont.js:106（doSelectAb01）/:84（doSave save）＋ab01Store/AB01 986 行）＝本册 P1/P2 母锚；**两元第二元**：行内两锚 azab_cont.js azab 域实文亲核吻合（doSelectAb01:106/doSave:84 交互行锚）＋「变更」就近预警核验：az/a/b/ 目录 3 文件 grep 零 TB90/TB91/TB92/TC90 混入＝未吸 I084/I085 ✓ |
| R236 | 盘点表 :247「审批面(10)｜:303｜一致（过程等价面，02册外域首核）｜azab 保存｜写表金额状态｜批1」 | **亲验保留＋缺口注记** | 10册 :303 表行8 verbatim 吻合（azabService.update→PRC_单位基本信息变更（审批.md:319）↔auditUnitUpdate→auditAb06 逐字段 AB06（AzCases.kt:94-113·规格重写等价申报 AzCases.kt:25））＝本册 P2 母锚；**02册外域首核增量**：本批亲读旧 proc body＋新 Kotlin 双侧 11 环节判据表（④节）＝判「一致」维持＋**aae036 缺写＋CB20 广播腿两缺口候选如实申报**（立档·候裁） |

## ⑧ 候裁

1. 池④弱 P3/P4 两行池别归属与补面排期（候指导方裁·P3 系后端过程等价面缺口非界面件·候裁或另立池别）→**214 裁准⑤＝P3 改挂池③后端过程池（勘误批 m① 落清册·池④34/池③4）；P4 留池④弱**。
2. aae036 补写＝微改动（auditAb06 +1 行 aae036=now）·候裁后随施工批（与 I118 P3/I084 P5 同族）→**214 裁准＝微改动候施工批采认**。
3. CB20 广播腿＝旧广播面窄于表面语义（cursor 硬编码 CB20）·候业务确认 CB20 表在新侧定位后裁（可能=旧侧专用同步面·新侧同步链替代）→**214 裁准⑥＝候业务确认维持挂账**。
4. aab00a 双校验＝纯前端防呆第一阶段允许项候选（置灰+悬浮提示·候裁）→**214 裁准⑦＝第一阶段允许项候选采认**。
5. R236 判定「一致（过程等价面，02册外域首核）」＋两缺口注记＝候指导方复核后维持或精化→**214 验收＝判据表双侧亲验成立·判维持（R236 亲验保留）**。
6. 事务形状形变注记＝候裁收编有意差异总账（85 条外增量候选）→**214 裁准⑧＝收编总账 A52（215 勘误批 m⑤ 已落·85→86）**。
