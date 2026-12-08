# I015-tdga 所得税参数（B1 位 60·第 61 份·243 批）

**判定＝已接（①1④1⑤1＝3 行档·立档 1）**·R217 判词域亲读＝「一致（通路）＋发现 1（AA93 网格无载入通路）」两半各自亲读·**发现 1 甄别段＝历史裁决引判＋现行已修实证（代码面＋probe243 运行时双证）**·列族超集型无漂移不立档·title 第九例候裁勿径改。

母锚：盘点表 :228 verbatim `| R217 | 审批面(10) | :31 | 一致（通路）＋发现 1（AA93 网格无载入通路） | 所得税参数(tdga) | 结合部 | 批1 |`；10册 :31 行四锚 `tdga_cont.js :30/:35（Q，page_init）/:62/:85（Save）`——grep -n 实钉 verbatim 恰合**零行漂**。

## ① 双腿证据链（旧源实文出处全附·铁律 10）

tdga_cont.js 93 行全卷亲读（4 文件卷：cont js 93 行/jsp 65 行/aa92Store.ds.js 104 行/aa93Store.ds.js 136 行）：

- **查询腿（双 store 进页自查）**：page_init :12-:39〔:15/:16 btn_save_1/btn_save_2 connect＋:18/:19 PagingManager 置空＋:21/:23 setGridRowClickSelect 双网格＋:26/:27 SelectionManager onAfterSelect doCode1/doCode2 **行选带出**〔10册 :31 锚未列·本册补录照 I023 :190 doCheckSelect 先例〕＋:29 getRS("aa92Store").reset()＋**:30 setInteraction REQ-tdga_cont-aa92Store-Q**＋:31 query＋:32 grid_1.getBinding().setDataStore form 绑定＋:34 getRS("aa93Store").reset()＋**:35 setInteraction REQ-tdga_cont-aa93Store-Q**＋:36 query＋:37 grid_2 form 绑定〕＝**双 store 进页自动双查**（probe243 action_reqs 2 条铁证）。
- **保存腿（双码双保存）**：doSave1 :59-:70〔:61 isModifiedAndValidate([grid_1]) 必录校验＋**:62 setInteraction REQ-tdga_cont-aa92Store-Save**＋:63 save＋:65「保存成功」〕·doSave2 :82-:93〔:84 validate([grid_2])＋**:85 setInteraction REQ-tdga_cont-aa93Store-Save**＋:86 save＋:88「保存成功」〕。
- **registry**：REQ-tdga 4 卡全 cont（aa92Store-Q/Save＋aa93Store-Q/Save·interactions.json grep -c 'REQ-tdga'＝4）——无 dialog 卡·四码全语义前缀码·「registry 卡数=page 同前缀码数」恒行恰合。
- 新侧 approval.js :18-:23 tdga 项 verbatim：label「所得税参数」/area「个人所得税参数维护」/page td/g/a tdga_cont/note「AA92+AA93 双网格; 卷 26 实修闭环(AA92 生成器)」/dual 双格〔AA92 参数项目 aa92Store q/save 双码＋pk aaa921＋cols 4 列｜AA93 纳税级别 aa93Store q/save 双码＋pk aaa930＋cols 6 列〕——**双码各归满配零零备码**·:379 loadG("tdga")·:74-:76 桥单 155/T6 注释在网。

## ② R217 判词域亲读段＋甲-1 发现 1 甄别段（本册主义务）

- **判词两半各自亲读**：半①「一致（通路）」＝四码同号直用（:30/:35/:62/:85 ↔ 新 q/save 双码各归）＋API 双通＋probe243 req_split 双命中＝查询＋保存双腿通路恰合；半②「发现 1（AA93 网格无载入通路）」＝下段甄别。
- **发现 1 甄别段（历史裁决引判＋现行已修双证）**：
  - 历史裁决：10册 :186 §3.1＋:315-:318 verbatim「**loadG 恒查 dual[0]（approval.js:80），AA93 网格（gridPane :342-346 已渲染）rows 恒空；旧端 page_init 双 store 自查（tdga_cont.js:30/:35）。修法＝loadG 支持双网格各自载入（低成本）**」——系该时点（10册考据时）成立·标注「缺陷候选·候裁」。
  - **现行已修实证（代码面）**：approval.js :74-:76 注释 verbatim「桥单 155/T6: dual 页每网格实例独立 state(旧 tdga_cont.js page_init :30-41 双 store 双 query + doSave1/doSave2 :62-92 各自保存——**原 dual[0] 硬编码致 AA93 永不载入**)」＋:77 `(GRIDS[k].dual || [GRIDS[k].g]).map(...)` 每网格独立 state＋:80-:86 loadG `const targets = idx != null ? [list[idx]] : list`＝**不带 idx=全成员齐载**（:82-:83 注释「dual 页 loadG 不带 idx=全成员齐载」）＋:379 loadG("tdga") 不带 idx。
  - **运行时双证（probe243·勿以代码面单证预判义务兑现）**：一证＝req_split `{"aa92": 1, "aa93": 1}`＝**AA93 REQ-tdga_cont-aa93Store-Q 在网命中**；二证＝p243_new_tdga.png 截图 AA93 网格六列在网渲染＋target_reqs 双 REQ verbatim 各 1。
  - **定谳＝发现 1 已修复**（修法低成本方案已实施＝桥单 155/T6 卷 26 实修闭环·approval.js :19 note「卷 26 实修闭环」语源恰合）·判词行本体不动（rns["R217"] 不动·盘点表 :228 不动）·历史裁决系当时点成立如实分记·**非立档件**（修复完成＝非缺口）。

## ③ 键形态甄别段（发现 2 波及面对照）

- 旧键面：btn_save_1/btn_save_2 双保存（jsp :36/:54＋cont :15/:16 connect＋probe243 visible `['btn_save_1:','btn_save_2:','jsid_query:absent','jsid_reset:absent']` 双保存可见实拍·截图两保存键在网）——**无新增/修改/删除键**（旧 jsp 亲读无 btn_add/btn_mod/btn_del）。
- 发现 2 波及面对照（10册 :319-:321「新增保存通道语义错位」波及参数族 8 页）：tdga **无新增腿**（无新增键·旧端编辑=rowEdit 行内编辑既有行）→`__isNew` 不涉·修改保存走 saveG modified 语义＝**发现 2 对 tdga 不直接成立**如实分记（勿按参数族 8 页口径顺延）。

## ④ 真缺口立档 1

- **④P4-2 导出腿**：jsp :34 grid_1 toolbar `paging="1" export="1"`＋:52 grid_2 toolbar `export="1"`（**两 grid 均有**）＋probe243 旧截图下载图标两枚实拍＋新侧 GRIDS 通用「导出列表」disabled tip 键（通用族 :436-:438）无接线·10册 :31 判定节未登记＝**本册新立档**（tdgc/tdgb/tdgh/tdgi 同款·新侧无导出通道如实记）。
- **列族超集型无漂移不立档段**（照 I023 口径勿按交集型立档）：AA92 旧 jsp :31-:32 两列〔aaa921 参数项目（码表 lemis_codelist_aaa921 只读）＋aaa922〕vs 新 cols 4 列〔aaa921/aaa922/aae019/aae013〕＝**超集 2⊂4**（新多 aae019 经办人/aae013 备注·ds 全池 10 列）；AA93 旧 jsp :43-:51 五列〔fixed aaa930 纳税级别/aaa931＋header aaa932/aaa933/aaa934〕vs 新 cols 6 列〔＋aae013〕＝**超集 5⊂6**（ds 全池 14 列）——两格均超集型无漂移如实记。

## ⑤ 五形制

1. 进页自动查询形变（旧 :30/:35 直调＋probe243 action_reqs 2 条铁证 vs 新 lazy-load 点击页签即查）。
2. 承载形变：rowEdit 行内编辑（jsp :28/:42 `edit:{editType:'rowEdit',singleClickEdit:true}`）→表格＋表单编辑（GRIDS 通用族）·写能力保留系升级非收窄照 tdgi/tdgj 口径。
3. 双页签双网格（jsp :26-:59 TabContainer tabItem「所得税起征点」/「纳税级别参数」两 ContentPane）→单面板 dual 双网格（**双格承载同构保留**·approval.js dual 形制）。
4. 列头字段名直用（新 ths 字段名·中文化候选候二阶段）。
5. 行序形变（旧 orderType:'client' 自然序＋无 setOrder vs 新 pk 升序 aaa921/aaa930）。

## ⑥ 死组申报不占行

cont :22/:24 两行注释死（`// setGridPagingSelectOne(grid_1/2)` 注释残留）＋:18/:19 PagingManager 置空函数（照 I022 先例如实记不占行）——93 行全卷零真死码。

## ⑦ probe243 四段＋API 直击

- verdict=true·写键红线全不点·pgerr 全 0。
- **旧 tdga（8091）**：板名「个人所得税参数维护」（TitlePane :25·截图顶板实拍）＋双页签「所得税起征点/纳税级别参数」verbatim＋grid_1 两中文列头「参数项目/参数值」＋**2 行实数据 1→5000/2→800**（起征点实拍）＋「本页共2条记录 共2条记录」＋双保存键＋下载图标两枚＋action_reqs 2 条进页双查铁证＋funcs doSave1/doSave2/page_init=function＋pgerr 0。
- **新 tab-tdga**：tabhit/rendered 双 true＋target_reqs 双 REQ verbatim（`REQ-tdga_cont-aa92Store-Q?store=aa92Store&page=1&pageSize=10`＋`REQ-tdga_cont-aa93Store-Q?store=aa93Store&page=1&pageSize=10`）＋**req_split {aa92:1, aa93:1}＝发现 1 修复运行时实锤**＋ths 前 10＝AA92 四列＋AA93 六列在网（后段 aaa941/aaa100 系 tdgb 姊妹页签残留·照恒行课以截图＋目标 REQ 为准）＋pgerr 0。
- **API 直击双通五字段全录**：aa92＝routedTo LemisBusinessMgrPoJo.query/store aa92Store/table AA92/cols_n 10/**total 2**；aa93＝store aa93Store/table AA93/cols_n 14/**total 17**——**恰合 10册 :31「aa92Store/AA92 2 行＋aa93Store/AA93 17 行」双行数零漂**。
- 探针课三录恒行（panes 选择器零命中以 jsp 亲读为准·ths 残留以截图＋目标 REQ 为准·GRIDS 首签课目标 REQ 命中）。

## ⑧ 错配卷＋双副本

- 错配卷（grep_exit 真值经文件重定向）：mg_243_a_fam.txt（tdga 卷 tdg 他页族 PCRE 零）＋mg_243_a_oob.txt（word-boundary 集外零·td/g/a 4 文件归属单一）。
- 双副本 diff -rq **4=4 全 IDENTICAL**（cont jsp/js＋aa92Store.ds＋aa93Store.ds〔真路径=webapps/rcpq/pages↔webapps/rcpq/lemis/pages〕）。

## ⑨ title 第九例四证段（候裁勿径改·rns["R217"] 不动·worklist 位60 title 不动）

登记名「所得税参数维护」＝审批.md :123 菜单文档名（亲读 verbatim `## 人才派遣管理 › 参数管理 › 所得税参数维护`）vs 四证齐「所得税参数」（①盘点表 :228 行名②10册 :31 行名③新 label approval.js :18④probe243 页签高亮）·**旧板名「个人所得税参数维护」带尾**（jsp :25 TitlePane verbatim＋截图实拍）·新 area＝「个人所得税参数维护」verbatim＝旧板名承载（同位 55 形制）。归形＝**第一形变体**（登记名带「维护」尾·板名亦带尾但多「个人」前缀·与 tdgh 第一形「板名不带尾」异形如实分记＝三案三形谱系第四形候选）·照位 48/49/53/55/56/57/58/59 先例应勘正 worklist 位60 title→「所得税参数」·申报候裁勿径改。

## ⑩ PG 实测

aa92=2（AAA921='1'→5000/'2'→800 与旧截图同值）·aa93=17——恰合 10册 :31 双行数零漂。

## ⑪ 联动预告

本册立档 1（④P4-2＝池④弱 1）＋tdbt 立档 4（见 I014 册）→清册联动见 work/link_243.py（§一 :69 tdgc ④P4-1 立档 +1 裁准波＋本册＋I014 册合并波）。

## ⑫ 候裁汇总

title 第九例（第一形变体·第四形候选）·approval.js :19 note「卷 26 实修闭环(AA92 生成器)」系修复记录在网（如实记非候裁）。
