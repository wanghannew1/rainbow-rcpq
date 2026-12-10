> 【327 批整理注记 2026-12-10】本文所引历史脚本（scripts/ 下 e2e_bc*/probe_ddcp*/probe_write*/w*_smoke·norm*/census*/norm281*/uat_* 族）与历史批盘档（work/ddcp257~ddcp321 系·含 _auto）已于 327 整理批挪入 `work/backup_tidy_20261210/`（原相对路径镜像保留·全程零删除·映射表 `work/ddcp327/327_move_plan.tsv`）；六绿脚本、scripts/db|replay、work/ddcp305|ddcp323 及种子迁移数据族留原位未动。按原路径经映射可溯。

# 通用导入通道业务逻辑文档（/import/sys + 合同批量导入）

> 读者: 后续维护本系统的开发。业务操作视角请看 operations-manual.md §10。
> 成文: 2026-11-21 W7 波次(合同批量导入前端 + 引擎三缺陷修复 + e2e 26 断言)。

## 0. 一页总览

```
Excel 文件 ──POST /import/sys/{importId}──► 通用导入引擎(SysImportController)
                │  配置: sys_import(每模板一行/sheet) + sys_import_mapping(列映射)
                ▼
         BP 批次表(TC90_BP/BP2/BP3/BP4/AC01_GX/…) + CE10 批次记录(ace100)
                │  POST /proc/PKG_派遣批量导入.PRC_员工导入校验 … (逐行规则检查)
                ▼
         批次行 ace10a 状态机(见 §3) ──PRC_…提交──► 落账(AC01/TC90/TC90_LIST/TB91/QDLS)
```

- 前端入口: 工作台"合同批量导入"页(`static/js/pages/imports.js`, 东软 tdb/p 四弹窗工作台化);
  单人表单路线(hire/change 页)走 /wb/hire-batch、/wb/terminate-batch, 与本通道并列等价。
- 旧版对应: cp33 ImportUtil.doExcelImport → ria_pojo.do?method=doImport(配置驱动的通用导入引擎)。

## 1. 引擎契约(POST /import/sys/{importId})

请求: multipart `file` + 可选 `parameters`(JSON, 弹窗透传列)。

解析规则(逐条对齐旧实现):
1. 配置: `sys_import WHERE template_id=importId ORDER BY sheet_index`(现均单 sheet);
   `data_from` = 头行数(EasyExcel headRowNumber, 0 基)——**tc90_bp=8(列头在第 8 行),
   bp2/bp3/bp4=4**; `min_avai_cell`=空行判定下限, 连续空行即停(旧 isEmptyRow 语义)。
2. 列映射: `sys_import_mapping WHERE import_id=?`, `data_form`(0 基 Excel 列号)→`data_to`(目标列);
   引擎按 information_schema 目标列类型**分型绑定**(2026-11-21 修复, 见 §6); 列序无关紧要, 按 form 取格。
3. 每行生成 `id`(seq_*, 见 §7 序列表) + `ace100`(seq_ce10_ace100) + `aae036`=now;
   `parameters` 里与目标表列同名的键在映射之后覆盖(旧 BeanUtils 后写覆盖语义)。
4. 超长(中文按 2 计, 旧 getStringLength)**仍入库**, errors 收集 `"行 列 最大长 实际长"`。
5. 映射指向**表里不存在的列→跳过不落库**(仅 tc90_bp 一套 27 列, 渊源见 §5), 响应带 `skipped`。
6. 返回: `{succeed, ce10:[批次号], baz002[, errors][, skipped]}`; 失败 `{succeed:false, msg}`(msg=驱动层根因)。
7. 留痕: 成功/失败均写 wb_audit_log(`action=import:sys`, detail 含文件名/批次/行数/超长/跳过);
   模板下载写 `action=import:template`(铁律 8)。

## 1.1 旧引擎 E2E 交叉验证(东软战役 58 卷, 2026-11-26)

旧侧以真批次端到端 11/11 实弹复核了本通道所对照的旧引擎契约——逐条与本节规则互证一致:
`data_form` 0 基列号✓ / `parameters` 同名键后写覆盖✓ / 超长仍入库+errors✓ / 头行数
data_from✓。三条新增旧侧事实(重写保真参考):

- **hbm 属性名陷阱**: 旧 SYS_IMPORT 表的 `DATA_FROM` 列在 hbm 里映射的属性名是
  `startingRow`(头行数), `MIN_AVAI_CELL`↔minAvaiCell——读列不受影响, 直拷属性名会踩雷。
- **终止导入必填五项**(tc90_impdel 校验过程, 缺一即 ace10a=2+逐项中文回写 ace10b):
  aae003 资料提交年月(yyyymm) / atc90k 终止原因(AA10 码, 09=职工个人原因) /
  atc90l 失业金(0/1) / atc90av 工资结束年月(yyyymm) / atc90n 经济赔偿(0/1);
  报减年月格式/时限校验仅当险种旗标(aaa401/402/404/407='1')或 AAE00P IN(1,5) 时生效。
- **[卷61 互证 2026-11-26]** tdcay 市医保回盘线(tc9w_bp04)端到端 9/9+幂等——旧侧活体:
  TC9W1 申报对照块**已注释**(回盘不需先申报, 硬校验仅 TC90 匹配 AAA402=1+AAE00P∈(1,5,7)
  +AAA110=属地+身份证15/18兼容); 九类告警(基数'11'/灵活就业'12'等)只标 AAA90Y 不拒行;
  **AA97_BG 仅挂'11'基数不符分支**; TC9W_BP04 无 ace100 列(批次键=BAZ002)。若本仓已移植
  此线, 本卷=终验; 未移植则为补移植规格+PG e2e 黄金夹具公式。
- **[卷60 互证 2026-11-26]** 旧侧报增/新签线(tc90_impnew, 60 映射)端到端 12/12+幂等——
  本仓移植版的三处选择全部获得旧侧终验: AAE00P"码-名称"防伪特例✓(L146-158)/
  AA97 生成块注释禁用=导入员工不落 AA97 底册✓/最小通过 25 格公式(旧侧"23 项必填"
  口径作废, 户籍所在地/工资帐号/地址/岗位四块在活体已被注释)。
- **提交即生效**: 旧提交过程直接 `TC90.ATB90R 3→5`(终止生效终态, 非字面"提交审核")+
  `TB91(ATB911='23',ATB912='3',ATB91Z=合同)` 审核轨迹+BAE 系审计列; tdbd 批量审核按钮
  (PRC_员工终止审核_批量)实为确认/补记审核人, 不翻状态。与 change 终止区的实现选择一致。

## 2. 模板生成(GET /import/sys/{importId}/template)

旧系统下发人工维护的静态 .xls(FileDownLoadServlet), 新库 template_url 全空 →
由 sys_import_mapping **反向生成** xlsx: 第 1 行模板名(合并居中), 第 2 行填表说明,
第 data_from 行列头(加粗底纹), 之后 20 空白填写行。
**data_from=1 的模板(专项四套)第 0 行即列头行, 无标题/说明空间 → 说明落第二张 sheet"填表说明"**
(POI createRow 重复调用返回同对象——曾致列头覆写, 2026-11-21 修)。**列头加 ※ = 该列目标表无此列,
填了不落库**(仅 tc90_bp 27 列)。列顺序=映射顺序, 不可增删调换。

## 3. 批次行状态机(ace10a/ace10b)

```
NULL/0/2/3/4 ──校验──► 3=通过 | 2=拒绝(ace10b=原因, 如"该人员已经存在有效的合同")
                        4=变更类提示(变更单位状态机专用)
3(或3,4) ──提交──► 1=完成(提交内部先重跑校验, 只处理通过行)
```
查询面: `/wb/batch/{ace100}` 返回 `{rows, table}` 供前端批次预览; 标签 api.batchLabel/batchType。

## 4. 四模板业务语义(东软 tdb/p 弹窗)

| | 新签 tc90_bp | 更新 tc90_bp2 | 续签 tc90_bp3 | 新增保险 tc90_bp4 |
|---|---|---|---|---|
| 模板列 | 54(人/合同/参保) | 15(联系/岗位/服务费/工会/银行) | 9(联系/部门/新合同期) | 13(五险属地/年月/基数) |
| 头行数 | 8 | 4 | 4 | 4 |
| 匹配生效合同 | (新人生成,查重用) | 身份证+姓名+**结算单元** | 身份证+姓名 | 身份证+姓名 |
| 弹窗透传参数 | 见下"新签参数" | atb930(必须) | atb930/aab001/aab004 | 同左 |
| 校验要点 | 身份证解析/AA10 代码项/有效合同冲突/养老基数上下限(AA98)/AA95 时限/退休超龄 | 只校验填了的列 | 新合同期格式 | 险种属地(AA12)/年月/基数格式 |
| 提交产物 | AC01+TC90+TC90_LIST+TB91(20·2 待审)→审核台 | UPDATE tc90+tc90_list(只更新填的列) | TC90_QDLS 签订历史+atc90f='2'+新合同期 | 变更快照+险种落账 |

**专项五套(2026-11-21 第二批, 前端"专项登记导入"页 static/js/pages/special.js)**:

| | 生育补贴 tc04_bp | 意外险 tc05_bp | 特殊情况 tc06_bp | 个人补退 tc07_bp | 补偿金 td04_bp |
|---|---|---|---|---|---|
| 模板列 | 7(头行 5) | 9(头行 1) | 22(头行 1) | 4(头行 1) | 10(头行 1) |
| 弹窗透传 | 无 | 无 | aae002 异动年月(落行 NOT NULL+校验参数) | aae002 补退年月(落行 NOT NULL) | atb931 结算单元+atb930/aab001(落行 NOT NULL) |
| 匹配键 | 医保个人编号+费款所属期 | 结算单元名称+保单号(TB9B) | 身份证+姓名 | 身份证+姓名 | 身份证+姓名 |
| 校验要点 | 合同存在+查重 | 保单存在+已结算月拒绝 | 六险种异动+码表(ATC061/062 等带码全称)+月确认冻结 | 合同存在 | 码表(ATD04C 收取方式)+F_PARSE_MONEY 大写 |

id 序列: seq_tc04/05/06/07_id+seq_td04_id(hbm 权威, 2026-11-21 抬段, 见 seq_offset.sql)。
过程契约: 校验=ace100(+tc06 加 aae002; tc07/tc05 加 aae011), 提交=ace100+aae011。

**三银行到账(2026-11-21 第三批, money 页"银行回单 Excel 批量"区)**:
tb97_bp 工商(head=1)/tb97_bp01 建行(5列)/tb97_bp02 吉林银行(4列), id 序列 seq_tb97_bp*_id
(同日抬段)。过程契约同构: 校验=ace100, 提交=ace100+aae011; 提交落 TB97(atc900=-1 待核销哨兵)。
列位移忠实: 工行 户名=abp002/金额=abp005, 建行/吉林 户名=abp003/金额=abp002;
**建行/吉林到账日期须 8 位 yyyyMMdd**(校验 day(raw.take(8))), 工行接受文本日期或 Excel 日期
(1900 基序数)——模板说明已按 DATE_HINTS 注入该提示。

**新签弹窗参数(模板 54 列之外, 全部靠 parameters 透传, 东软弹窗字段)**:
- 单位块: aab001/aab004/atb900/atb930; 年月块: aae002+aaa203(社保参保年月,**恒填下月**——
  AA95 时限守卫: 每月 5 号后费用开始年月不得为当月)。
- 人员块: **aae00p(人员类别, 必录, 缺失即时中止"【用工性质】不能为空")**/aac005 民族/
  aac011 学历/aac012 个人身份/aac009 户口性质/aac013 招工性质/aae005 联系电话(必录)/
  atc90ax 证件有效期(必录)/atc902 户籍地址/atb90a·atb90b 服务费月标准。
  前端默认值与 /wb/hire-batch 单人路线一致。

## 5. 忠实怪癖与已知坑(后人必读)

1. **tc90_bp 映射 54 列中 27 列目标表不存在**(atc90t1-t6 照片、试用期块、atc90g/h 参保标志、
   aaa001-004 参保编号等)。渊源: Oracle 的 TC90_BP 物理表就没有这些列, 而 SYS_IMPORT_MAPPING
   与 PKG_IMP 源码引用它们 → 生产即 INVALID(坏功能第八例), 整条导入链在新系统首次可用。
   PG 实体对齐忠实保持了表结构, 引擎按 information_schema 权威跳过、响应/审计透出。
2. **数值单元格按 double 转字符串**(123→"123.0", 旧 POI 行为), 列类型分型绑定后无害。
3. **V10 种子四套模板映射行成对重复**(bp2/bp3/bp4/impnew 30/15、18/9、26/13、120/60)——
   引擎 GROUP BY data_form 去重兜底; 若将来清理种子, 引擎行为不变。
4. **数据类型绑定曾是全字符串** → PG numeric/date 列直接拒绑(Oracle 隐式转换宽容);
   2026-11-21 起 `typed()` 按列类型转 BigDecimal/Date/Timestamp, 解析失败保留原串走行级失败。
5. **tc90_imp 模板(→TC90_IMP 表)无 ID 序列配置**(旧 hbm generator 不可考), 上传报
   "未配置目标表ID序列"——未接, 需要时补 idSeq 映射。终止批量(tc90_bp1)不走本通道,
   用 change 页 /wb/terminate-batch 表单路线。
6. **序列撞号三连(2026-11-21 实证, 已修)**: bp 族六序列停在迁移数据段(首传即 pk 冲突);
   tb91 序列 1e7 段撞每日同步行(Oracle 键域已 27M, 详见 seq_offset.sql 2026-11-21 两段注释);
   tc90_qdls 同病。**凡在同步集合的表, 抬段前必查 Oracle 侧实际键域, 不能按 1e7 一刀切**。
7. 校验代码项要求"码-名称"整段(如 `1-固定期限`, 防伪), 前端码表下拉已保证; 手工 Excel 要注意。
8. **旧引擎悬案终局(战役 55 卷终版, 2026-11-26)**: 真栈捕获=`PersistentSet cannot be cast
   to java.util.List`@ImportUtil.java:231——hbm `<set>` 映射的 sysImportMappings 被**陈旧影子
   .class**(WEB-INF/classes 遮蔽 cp33.jar 修复版)强转 List 必炸; 删影子类让 jar 版加载→
   `{succeed:true, ce10:[60314]}` 实证引擎活。**惊天反转: 引擎在真生产活着且重度使用**
   (CE10 全库 56,270 批, 2016-12~2026-11; 2026-11 当月 935 批)——卷 16"部署级故障"定性作废,
   死的只是重放副本的旧 .class。**对重写三条**: ①导入线=第一优先业务链路(月 900+ 批主通道),
   非死功能; ②按 jar 内源码(已 Set 化正确版)重写, 部署件 WEB-INF/classes 遮蔽类不可信;
   ③CE10 批次历史可作导入线验证的黄金源。新系统引擎的"根因透出+行级失败"与 jar 版语义一致。
9. **真批次端到端实证(战役 58 卷, 11/11 二跑幂等)**: 旧引擎+校验+提交+审核确认全链实弹——
   机制定名与本引擎一致: `parameters` 逐键 BeanUtils 盖章进暂存行(单位/协议/结算单元即由此来)、
   `mappingCell`=**列号(0 起)**、`startingRow`=SYS_IMPORT.**DATA_FROM**(hbm 属性名陷阱, tc90_impdel=4)、
   长度超标行**照存**且 `succeed:false`、必填五项缺一即 ace10a='2'+逐项中文清单回写 ace10b;
   终止线提交即 ATB90R 3→5 生效+TB91('23','3')(与本仓 change 页终止链/e2e 步骤 10~11 同构)。
   本仓引擎契约(§1)与上述逐条吻合; 差异仅在根因透出与行级失败粒度(本仓更细)。

## 5.1 配置缺口旗标(2026-11-26)——✅ 已闭环(补种+接通, 当日)

**tc9w_bp04(市医保异动回盘)在本仓迁移中无 sys_import/mapping 种子**——旧侧已端到端
实证可用(卷61, 9/9): data_from=1, 17 列映射(0=aab000…16=abp00c), 实体 TC9W_BP04
(**无 ace100 列**, 批次键=BAZ002), parameters 五键盖章(aae002/aaa030/aaa031/aaa020/aaa021)。
处置: 补种子(V11+)或显式结案不接——二选一, 不得悬置(校验/提交过程已移植=TdcAyCases)。

**闭环记录(补种+接通路线, 当日全绿)**:
1. 实况勘定: 活库 sys_import/mapping **其实齐全且与卷61 逐列吻合**(data_from=1/17 列/
   min_avai_cell=1)——缺的是**迁移种子**(V9/V10 未收录, 重建库必缺线); 旗标前提部分成立
   (种子缺口真), 部分不成立(活库配置非缺)。
2. **V19__sys_import_tc9w_bp04.sql**: 活库行逐字捕获(sys_import 1 行+17 映射, NOT EXISTS
   幂等; 注意 data_form 为 varchar 需显式转换)。**[初版缺陷修正]** 映射 INSERT 漏
   mapping_id(NOT NULL 无默认主键)——空库重建必炸("null value in column mapping_id"),
   活库行已在时守卫空转**掩盖了缺陷**(e2e 全绿≠种子可用); 已修为 Oracle 备份库逐字重捕
   7 列(mapping_id='tc9w_bp04_01'…'_17'+description), 删净重放演练+冒烟 9/9 复证(2026-11-26)。
3. **引擎接通**(SysImportController): idSeq 增 `tc9w_bp04→seq_tc9w_bp04_id`; 批次列按表
   存在性门控——有 ace100 写 ace100(既有 bp 族不变), 无 ace100 有 baz002 写**上传级批次键**
   (整批共享与响应返回同一个 baz002; 首版曾逐行 nextval 与卷61"上传级"语义不符, 已修)。
4. **序列抬段**(scripts/db/seq_offset.sql 2026-11-26 块, 不回落式): seq_tc9w_bp04_id(965239<
   表内 max 971840)/seq_sys_baz002(9761839<tc9w 族全局 max 9824802)首传即撞; **统一引擎与 hz
   import-bp 定制通道共用同一对序列**(都是 nextval, HzController:529/977), 抬段双修。**同步
   归属勘正**(sync.log 实证 TC9W_BP04 read=523368): 每晚同步=全量自动发现 ~172 表含全部
   bp 族(OracleSyncJob 头注释"TC9W_BP 系列不在同步集合"过时; /sync/tables 的 21 表仅静态
   specs 子集)——202611 域 6605 行'3'态即 Oracle 中月状态同步进来(零消耗 PG 序列, 这正是
   序列停段的根源)。按同步表铁律查 Oracle 键域后: id 序列 1e7 地板(Oracle 域 ~97 万, 月增
   ~7 千); **seq_sys_baz002 抬 5e7**(多表共享发号器, Oracle SYS_BAZ002 距 1e7 仅 ~18 万,
   数月即到——tb91 先例同款)。
5. **TdcAyCases 铁律3 修复**(2026-11-26, 移植引入偏差非旧缺陷): 源 L4503 起为 PL/SQL 数值
   比较(NULL 不旗标/scale 不敏感), Kotlin `==`/`!=` equals 曾把 PG 存量 5000.00 与回盘
   "5000"/"5000.0" 误标基数不符('11')+漏标灵活就业/大额/失业代缴——5 处比较改 compareTo
   (L115/123/135/139/147), e2e §11 等值行(5000 vs 库内 5000.00)就是回归钉。
6. **TdcAyCases 空值惰性忠实修复**(2026-11-26 下午, 卷61"空金额列天然惰性"定律落地):
   大额(14)分支曾 `num(abp007) ?: ZERO` 把**空列当 0**→激活 AA94 查参(参数缺时误拒行
   "大病险参数设置有误")/失业代缴(17)曾六项 `?: ZERO` 求和把**空行当和=0**→误旗标——
   旧侧 TO_NUMBER(NULL)=NULL 两处皆未知不进入(卷61 实证: 空大额列行只出'11'不查参)。
   修为 null 直通短路; 冒烟 `work/backup_tidy_20261210/scripts/e2e_import_tc9w_bp04.py（327批挪入备份）`(卷61 直接镜像, 9 断言)
   实证: 修复前拒行→修复后过(告警仅'11')。**移植定律: Kotlin 补零惯用法 `?:ZERO` 是
   PL/SQL 数值语义的头号忠实性杀手——求和与比较处一律显式 null 传播。**
7. e2e_import_sys **§11 重写为卷61 同构黄金夹具**(首版实样 6604 行会淹校验+触发全库副作用,
   作废): 隔离月 209901 + 克隆 TC90 医保合同(源=活体合同只读, 合成证号, 基数 5000 新参保)
   + 最小 17 列两行(差异 6000→告警仅'11'+AA97_BG+提交落账 6000, **大额列空=NULL 惰性钉**
   (旧期望'11,14'曾钉住第 6 条的补零偏差, 已随修复改判); 等值 5000+**大额显式'0'=真 0
   忠实入支钉**(旗 14+参数 100))+ 快照回滚提交内置的**全库停保扫尾**(aaa604<=月,
   209901 时点扫尾集=2 行, 快照原值后回滚, 真实域零残留)——总断言 59→81, 修复后复跑全绿
   (幂等: 清场删隔离月暂存行, 克隆行/AA97_BG 按当 run 克隆 atc900 圈定互不干扰)。
   **通用教训: 提交类过程含全库扫尾副作用时, e2e 必须先量化扫尾集再快照回滚, 隔离月只
   约束业务域、约束不了扫尾域; 且 e2e 断言若钉在移植偏差上, 修复后须连断言一起改判。**

## 6. e2e

`scripts/e2e_import_sys.py` — 模板下载×4 → 新签全链(下载的模板反向填充→上传→校验→提交→
审核通过) → 更新落账 → 续签(QDLS+atc90f) → 新增保险校验 → 审计留痕 → tc9w_bp04 市医保回盘
线 §11(卷61 同构夹具), 81 断言全绿(2026-11-26)。
断言一律按本 run 批次圈定; 费用年月恒下月; 合成人身份证池避让(同 e2e_business)。

**隔离月登记表(桥单 20261126-003 常驻版, 新增隔离月测试前必查避撞)**:
209901=e2e_import_sys §11 / 209902=e2e_api_coverage 步骤2(hz 通道夹具) /
209903=e2e_import_tc9w_bp04(卷61 镜像冒烟) / 209904=e2e_bc06_jdqr(基数确认族; 兼 bc09 上月域,
tc93 域与之零交集) / 209905=e2e_bc09_settle(费用结算链, 上月域=209904)。
202611 等真实月份域有 Oracle 同步行, 校验类测试禁用真月份(全量重验+副作用), 一律走本表隔离月。

`work/backup_tidy_20261210/scripts/e2e_import_tc9w_bp04.py（327批挪入备份）` — tc9w_bp04 通道独立冒烟(2026-11-26): 旧侧战役卷61 端到端
9/9 的直接镜像(9 断言一一对应: 夹具→xls→导入→暂存盖章→校验告警'11'→提交→TC90 回写
209901/0/6000→AA97_BG→清场), 幂等; V19 种子/空值惰性修复的快速回归门。

`work/backup_tidy_20261210/scripts/e2e_bc06_jdqr.py（327批挪入备份）` — BC-06 基数确认族(社保/医保/公积金/工伤)同链五腿复跑(2026-11-27,
桥单 029): 旧侧 jdqr_family_test.py(卷36)镜像走新通道——TC-001/002(REQ-tdba_cont-save/commit
拆形状)→TC-003(doxinq 等价通道)→AA97 批次(REQ-tdcl_dialog_mod-U)→核对/确认×4(/proc)→
清场(PKG_人才派遣.PRC_删除员工, W-A 删前备份 rcpq_del_backup(V21)), 28 断言全绿;
隔离月 209904, 全列行态导出 work/bc06_pg_rowdump.txt(纪律 v2)。
