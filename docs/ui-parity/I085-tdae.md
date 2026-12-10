# I085-tdae 审核信息处理 — 全键级册（B1 第 17 份）

> 页身份：人才派遣管理→单位协议管理→审核信息处理｜旧页 `td/a/e/tdae_cont.jsp`（js 154 行）
> 判定：**已接**（audit.js「审核信息处理」页签：主面 3 键全接＋弹窗「再次提交」腿直映；桥单 121 T2/T3＋155/T2 两轮修复在案，e2e_bc121 断言在册）×**真缺口＝四弹窗「取消」腿整面＋弹窗表单编辑回显面**〔299 批回执 300：②P7 条件域收敛余件已实施摘池〕〔**335 批回执 336：弹窗表单编辑回显面（P6）已实施摘池＝真缺口余四弹窗「取消」腿整面一件**（P5·单 335 边界铁线 P5 不在本批·新侧取消X 置禁用态＋wb-dsf-tip 挂账候 P5 批）〕
> worklist 顺位第 12 位｜n=4：R028/R029/R041/R054（核销见 §七：R029 亲验保留；R028/R041/R054 摘除候裁＝锚实文真身他域）

## 一、三证合一

| 证 | 实文 |
|---|---|
| ①旧菜单树/角色清单 | 角色界面清单《单位管理+统计.md》:439-483（主面＋四子页面字段全景＋键名：再次提交｜取消新签/取消续签/取消变更/取消终止｜关闭）；菜单按键分析二期《01-单位协议与档案.md》§5 :117-135（实测 3 键＋四弹窗行为表＋写库链；**:5 同名页警示＝td/b/f tdbf 员工合同审核链属员工管理组，勿混**）；《审批.md》审批角色三叶之一（10册 :14/:16 交叉＝02 册已核） |
| ②DS rowSetName | tb91Store_grid.ds.js→`baseDB.T.TB91`；tb91Store_query.ds.js→`baseDB.T.TB91`（TB91 基表直查，非视图） |
| ③cont.js 实挂 | tdae_cont.js:47 `REQ-tdae_cont-tb91Store-Q`（tb91Store_grid）；四弹窗 14 命名 REQ（§三表）全在册 |

双副本：`pages/td/a/e/` 10 文件 vs `lemis/pages/td/a/e/` 10 文件 **全 IDENTICAL**（cont 154/137、qxcl 670/400、xqcl 648/454、bgcl 372/326、zzcl 108/493）。

## 二、键级

### 2.1 主面（tdae_cont，3 键）

| 键 | 旧行为（旧源实文） | 新行为（新源） | 判定 |
|---|---|---|---|
| 查询 btn_query（:5 connect） | doQuery :45-52：条件 `atb911 in ('11','12','13','14') and atb912 <> '1' and atb912 <> '2'`（:46）＋REQ-tdae_cont-tb91Store-Q（:47） | audit.js load3 :610-617：`atb911__in:"11,12,13,14"+atb912__nin:"1,2"` 同域收敛（自注 :618-619＝119 验收 §四.3 裁决理由）〔201 勘误 a·行漂第九例追记：load3 真锚 **:592-599**（:610-617 实为 DLG3 entries 段）；自注真锚 **:147**（:618-619 段内）〕 | 一致（①） |
| 清空条件 btn_reset（:6） | doReset :55-62：form_1.reset＋**aae019 重置回当前用户**（:57）＋atb912 重置 '4'（:58） | clearF3 :628：f3 全清＋atb912='4' 默认〔201 勘误 a·行漂第九例追记：clearF3 真锚 **:606**（:628 实为 st.dlgRows）〕 | 一致（①；aae019 预置腿＝工作台化简写，条件可手输等价） |
| 处理 btn_confirm（:7） | doChangeButton :20-30（**仅 atb912='4' 行启用**）＋doConfirm :65-154：'3' 行拦「该信息已经审批通过，不能进行处理！」（:72-77）→按 atb911 分流四弹窗（11→qxcl/12→xqcl/13→bgcl/14→zzcl，dialogData{atb91z,atb910}）；未选行「请选择一条已审核信息！」（:153） | openDlg3 :668-687：'3' 拒绝文案逐字＋DLG3 四支路由 :608-619＋处理键 `:disabled="row.atb912 !== '4'"`（模板 :861）〔201 勘误 a·行漂第九例追记：openDlg3 真锚 **:621 起**（:668-687 实为弹窗展开段；DLG3 路由真锚=load3 段 :592-599）〕 | 一致（①；e2e_bc121 静态断言） |

页初始化（page_init :2-17）：aae019 预置当前用户＋atb912 预置 '4'＋**doList() 两 HQL 拉码表**（ATB911 in('11'-'14')/:33、ATB912 in('3','4')/:38）＋行选中事件挂 disabled 联动（:16）→新侧 T912D2 下拉仅 '3'/'4'＋f3.atb912 默认 '4'（123 验收 §四.4 裁决落地，自注 :146〔201 勘误 a 追记：自注真锚 **:147**（:146=前导注释行）〕）＋行双击开弹窗。

条件 9 件（JSP :39-95）：审核标志（码表）/审核经办日期起（bae036_1 >=）/止（bae036_2 <+）/审核类型（码表）/提交经办日期起（aae036_1 >=）/止（aae036_2 <+）/提交经办人（readonly 预置）/单位名称（like）/组别（aab00e 码表）→新侧条件 4 件（审核标志/审核类型/提交经办人/单位名称；日期区间与组别缺＝④，与 tdad 页签同款收敛口径）。

网格 12 列（JSP fixed 2＋header 10）：atb911/atb912＋aab004/aab00e/atb913/aae013/aae019/aae020/aae036/bae019/bae020/bae036→新侧 8 列＋操作（流水号/关联外键/审核类型/审核标志/单位名称/提交经办人/审核经办人/审核日期；aab00e/atb913/aae013/aae020 列缺＝展示域收敛，atb913 入弹窗）。

### 2.2 四弹窗（各 3 键：再次提交/取消 X/关闭）

| 弹窗 | atb911 | 再次提交 doConfirm | 取消 X doCancel | 新侧 |
|---|---|---|---|---|
| qxcl 新签（js 670 行） | '11'（cont.js:79-96 开） | :322-344：atb90r→'2'（:323）＋atb912→'2'（:324）＋aae013=「于yyyy-MM-dd再次提交」（:325-326，客户端当日）＋isModifiedAndValidate([form_2])＋confirm「是否确认再次提交新签信息进行审核。」（:329）＋saveWithOther(tb91Store)（:333） | :346-364：confirm「取消新签将删除新签信息，该操作不能回退，是否继续。」（:348）→**tb90Store.deleteAllRows＋tb91Store.deleteAllRows→Save REQ 物理删**（:351-353）→⚠ TB93 结算单元不删＝孤儿 TB93（01册 :124 判语；对照手工删除三表齐删） | 再次提交＝saveDlg3 直映（TCLR.11 :642 逐字＋回炉三件套 :644-662＋两请求面传输差异已登记 02册表行15）；**取消新签＝无键**（④） |
| xqcl 续签（js 648 行） | '12'（cont.js:97-114） | :307-329 同构（confirm「…续签信息…」:314；tb90Store_xq 主 store） | :332-359：confirm「取消续签将删除续签信息，恢复续签前协议信息…」（:334）→**lemis.util.getProcedure("PKG_人才派遣.PRC_取消协议续签",[atb910])**（:337-340）→appCode='1' 关窗；else **MessageBox.alert(message: vx.errMsg)（:349）——vx 未定义变量，报错支必 ReferenceError**（菜单文档 01册 :128 ⚠判语吻合；与 I142 atb991_flag/I122 doCheckBujiao 同族） | 再次提交＝saveDlg3 直映（TCLR.12）；**取消续签＝无键且 proc 未移植**（④；PRC_取消协议续签 新库 grep 0 命中，§四） |
| bgcl 变更（js 372 行） | '13'（cont.js:115-132） | :146-168：atb90r→'2'＋atb912→'2'＋aae013＋form_2.validate()＋confirm「…变更信息…」（:153）＋saveWithOther([tb91Store,tb92Store])（:157） | :180-199：confirm「取消变更将删除变更信息，协议信息不变…」（:182）→atb90r→'3' 恢复生效（:185）＋**tb92Store＋tb91Store deleteAllRows 物理删**（:186-187）→save | 再次提交＝saveDlg3 直映（TCLR.13）；**取消变更＝无键**（④） |
| zzcl 终/中止（js 108 行） | '14'（cont.js:133-150） | :50-72：**把已生效原协议 atb90r 置回 '2' 重新走终/中止审核**（:51）＋atb912→'2'＋aae013＋confirm「是否确认再次提交终止信息进行审核。」（:57） | :74-104：confirm「取消终止将恢复原协议信息有效…」（:76）→atb90u/v＋bae011/017/019/020/022/036 **八字段置 null**（:81-88）＋atb90r→'3'＋aae100→'1'＋atb90p→'1'（:89-91）＋tb91Store deleteAllRows（:92）→save | 再次提交＝saveDlg3 直映（TCLR.14）；**取消终止＝无键**（④） |

弹窗表单编辑面（④第二件）：旧四弹窗＝完整表单回显（resetForm 三层嵌套查询绑 form：zzcl :29-48 tb90Store_zz→ab01Store→tb91Store；qxcl :298-319 ab01Store→tb90Store→tb91Store；xqcl :272-304 tb90Store_xq→tb91Store＋ab01Store＋tb90Store(原协议 atb900_)；bgcl :43-134 tb92Store 变更前后 8 组对比标红 jsid_*.innerHTML font red :49-79＋tb90Store＋v_ab01_tb90Store）＋字段清单见角色界面清单 :454-483（四页 30+字段全景）＋必录校验〔335 批勘正＝原书「zzcl/qxcl form_atb90u/v setRequired :14-15」有误：setRequired 实文仅 zzcl js :14-15 两字段（终/中止解除日期·原因静态必录）·qxcl 无静态必录实文·qxcl/xqcl 必录面＝aaReq 臂闸动态（atb90y='1' 且未填 atb90aa 拦「必录项未录入：代发情况」）·勘A 实录 work/ddcp335/335_kanA_tdae_src.log 62 行〕＋doChangeAtb913 动态拼审核内容（zzcl :20-26「…终止派遣协议，请审核」/qxcl :289-295「…签订派遣协议…」/xqcl :263-269「…续签派遣协议…」）→**新侧弹窗＝通用 el-descriptions 只读回显＋「审核内容」单字段可编辑（tdae 侧不 disabled，模板 :878-880 自注「回炉三件套不消费」）**——整面表单编辑/必录/动态拼串/变更对比标红均缺（④）〔**335 批摘池兑现＝上句「均缺」已成史**：四弹窗改 d3 专属回显面落地（el-dialog title=d.t2〔新签协议审核处理/续签协议审核处理/变更协议审核处理/终止协议审核处理〕＋窗内 bold div=DLG3_T3 旧段题 verbatim〔新签单位派遣协议审核处理/续签单位派遣协议审核信息处理/单位派遣协议信息变更审核信息处理/单位派遣协议终止审核信息处理·audit.js :687〕＋审核内容 el-descriptions 内 readonly el-input＋协议信息 form 逐键形制〔key11/12 全 form＋atb904 @change=d3CheckAtb904 四态＋atb905 @change=d3Echo913＋atb906/907 d3Chick906/907＋代发情况 :required=aaReq 臂闸 :disabled=aaDis＋key13 bgcl 变更三 form＋key14 终止解除两字段静态 required〕＋bgcl 8 组标红 `:style="bgDiff(...) ? 'color:red;--el-input-text-color:red' : ''"` 三路双保险〔EP .el-input__inner 显式色阻断继承之修〕＋doChangeAtb913 拼串显示面四版＋取消X 置 :disabled="true"＋wb-dsf-tip 全键东软对应位置·probe335 20/20＋ui335 12/12·回执 336〕。

弹窗quirks（死缺陷静态组，申报不补）：
- qxcl:15/xqcl:13/bgcl:19-20 `doChangeWxbl` connect 全注释＝六险种比例联动死函数（bgcl 版 doChangeWxbl_ :244-373 函数体在、挂接死）
- xqcl:205-230 **doChangeAtb90y 重复定义两次**（两段函数体逐字相同，后者覆盖前者＝复制残留，行为等价无害）
- qxcl :371-378 doChangeAtb907/:380-387 doChangeAtb90a 无 connect（JSP 亦无 onChange 挂）＝死函数
- qxcl 六险种校验三函数（doChangeShebbl :388-438/doChangeYibbl :439-509/doChangeGjjbl :510-556）**赋值全注释＝只拦不回填**（AA94 比例查到不写入 :402/:415 等）；xqcl 同名三函数（:365-533）**赋值活着**（:379/:392 等回填）＋AA95 异动期校验两版同在——同族函数两弹窗行为分叉＝复制走样在案
- qxcl doCheckAtb904 :217-255：协议类别唯一性四态文案（暂存/提交审核/有效/审核不通过（打回）:232-246）
- qxcl resetForm :299 `getValueByHql("select aab001 from TB90 where atb900="+atb91z)` 前置 HQL

## 三、通道/REQ 表（17 REQ 全在册——registry 亲查）

| REQ | 旧挂载 | 新库 |
|---|---|---|
| REQ-tdae_cont-tb91Store-Q | 主面查询 :47 | IN（audit.js load3 直用） |
| REQ-tdae_dialog_qxcl-tb90Store-Q/-tb91Store-Q/-tb90Store-Save | qxcl :306/:312/:332（:301 ab01Store 挂 tb91Store-Q＝复用码怪癖） | 三码全 IN（DLG3.11） |
| REQ-tdae_dialog_xqcl-tb90Store-Q/-tb91Store-Q/-tb90Store-Save | xqcl :274/:287/:317（:294 ab01Store 挂 tb90Store-Q＝复用码怪癖） | 三码全 IN（DLG3.12） |
| REQ-tdae_dialog_bgcl-tb92Store-Q/-tb91Store-Q/-tb90Store-Q/-tb90Store-Save | bgcl :45/:118/:123/:126/:156 | 四码全 IN（DLG3.13 仅 Q+Save；tb92Store-Q/tb91Store-Q 通路在册零前端调用） |
| REQ-tdae_dialog_zzcl-tb90Store-Q/-tb91Store-Q/-tb90Store-Save | zzcl :31/:36/:42/:60/:93 | 三码全 IN（DLG3.14） |

proc 面：`PKG_人才派遣.PRC_取消协议续签`（xqcl doCancel :337，旧 body:966 VALID）——**新库 0 命中＝未移植**（rcpq-service 全 Kotlin 树 grep「取消协议续签」零命中）。再次提交腿无 proc＝纯 update 通道。

## 四、③.9 六类闭合（机械对点：计数行＝表行）

| # | 类 | 件 |
|---|---|---|
| P1 | ① | 主面查询腿（REQ 同号＋域收敛 11-14/nin 1,2） |
| P2 | ① | 处理门槛（'4' disabled＋'3' 拒绝逐字＋未选行提示） |
| P3 | ① | 再次提交回炉三件套×四弹窗（TCLR 四文案逐字＋atb90r='2'+atb912='2'+aae013 注记；传输面两请求＝有意差异已登记 02册表行15） |
| P4 | ② | 码表通路（AA10 ATB911 11-14/ATB912 3,4→T911D4/T912D2＋loadCodes 桥单 130；旧 doList 两 HQL 页内拉取＝通路同源形态差异） |
| P5 | ④ | 四弹窗取消腿 4 键整面（取消新签/续签/变更/终止；qxcl·bgcl·zzcl 物理删链＋xqcl proc 未移植；audit.js :862 自注「tdbf 驳回族不重复」＝通道级备案非键级等价——tdbf 驳回族属员工合同链 doXinqCancle 族，协议四场景无对应，如实申报候裁） |
| P6 | ④→**已实施候验**（335 批） | 弹窗表单编辑回显面（四页 30+字段表单＋必录校验＋doChangeAtb913 动态拼串＋bgcl 变更前后 8 组对比标红＋qxcl 协议类别唯一性四态校验 doCheckAtb904→新侧通用 descriptions 只读＋审核内容单字段）→**已实施候验**（335 批摘池·回执 336：d3 专属回显面＋四态校验＋拼串＋8 组标红＋必录门全落地·probe335 20/20＋ui335 12/12·详见 §九） |
| P7 | ④→**已实施候验**（299 批） | 主面条件域收敛余件（审核/提交经办日期区间 4 条件＋组别 aab00e——等值通道暂不生效与 tdad 同款口径）＋网格 4 列（aab00e/atb913/aae013/aae020）→**已实施候验**（299 批摘池·清册 P7 行随动＝tddb.q 4 区间条件＋aab00e 码表＋网格 4 列） |

计数行：①3＋②1＋③0＋④3＋⑤0＋⑥0＝**7 行**（弹窗取消腿并入 P5 一行计 4 键；表行口径 7＝7 ✓）。

⑥死缺陷组（静态三证申报，不占 P 行）：qxcl/xqcl/bgcl doChangeWxbl 挂接注释死×3＋xqcl doChangeAtb90y 重复定义＋qxcl doChangeAtb907/doChangeAtb90a 无挂＋qxcl 版比例校验「只拦不回填」vs xqcl 版「拦＋回填」分叉。

## 五、隔离月候选

1. 四弹窗取消腿实弹（需 PRC_取消协议续签 先移植＋物理删→逻辑删改造列清单〔铁律8：qxcl/bgcl/zzcl 取消腿物理删 TB90/TB91/TB92 新侧若补面按作废标记改造〕）。
2. ~~弹窗表单编辑面还原实拍（bgcl 变更对比标红 8 组＋必录校验）~~→**335 批兑现**（probe335 20/20＋ui335 12/12＝P6 API/UI 双层实弹·回执 336）。
3. tdad/tdae 弹窗联通对拍（同 audit.js DLG2/DLG3 通路，atb91z/atb910 两键流转）。

## 六、运行时一证（8091 只读探针 verdict=true）

work/probe199_live.json（probe199_live.py 可复跑；写键全未点）：tdae 主面 3 键全活实拍（btn_query「查询」/btn_reset「清空条件」/btn_confirm「处理」）＋**条件 9 label 全读**（审核标志/审核经办日期开始·截止/审核类型/提交经办日期开始·截止/提交经办人/单位名称/组别——与 §2.1 逐件吻合）；form_atb912 DOM 读值''（unieap Select 控件值读取环境性；预置 '4'＝page_init 旧源实文锚，静态在册）。四弹窗 dialogData 假值直开全 opened=true：各 3 键实拍（btn_confirm 再次提交/btn_cancel 取消X/btn_close 关闭）＋doConfirm/doCancel/doClose **三 typeof 全 function**＋字段回显组实拍（qxcl/zzcl＝atb903/904/905/90aa/90ab/90y＋form_ab01；xqcl 无 905；bgcl 下划线族 906_/90a_/90aa_/90b_/90y_）；假 atb91z 回显空＝环境性。新侧 8080 工作台装载 ✓（导航实拍）。pageerrors 全程 **0 条**（doChangeWxbl 等死函数组未触发＝静态申报）。

## 七、R 核销与归属裁决

| R | 盘点表锚 | 锚实文亲读 | 判 |
|---|---|---|---|
| R029 | 02册 :217 | 行漂（:217=表头分隔行）；真身=02册 §10 表行14「tdae 处理门槛」（仅 '4' 可处理+'3' 弹逐字文案，tdae_cont.js:20-30/:66-72） | **亲验保留 I085** ✓（判定「一致（前端门=双层）」与 openDlg3 现状吻合；锚漂注记候下批标注式追记） |
| R028 | 02册 :216 | 行漂（:216=表头行）；真身=02册 §10 表行13「**tdad '12' 保存**｜proc PRC_协议续签审核｜audit.js 通路替换」（盘点表对应页列自书=「tdad '12' 保存」） | **摘除候裁**（真身=tdad 域→建议补挂 I084-tdad〔其 R 列现仅 R026/R027〕；I085 册内标注式挂原列勿径移） |
| R041 | 03册 :37 | :37 实文=03册 §对照表行14「**续签导入（批量）**｜tdbp import3｜change.js 续签页签+/wb/renew-batch 同构」 | **摘除候裁**（真身=续签导入域→建议 I011-tdbp〔其 R 列 R148-R152 族在册〕；锚实文与 tdae 无涉） |
| R054 | 03册 :185 | :185 实文=03册表行15「**续签导入不写 TB91**，TC90_QDLS 快照+atc90f='2'（body:5840/:5914/:5937）」 | **摘除候裁**（同上真身=续签导入域→建议 I011-tdbp） |

错挂连环第九例申报：I085 n=4 中 3 行（R028/R041/R054）锚实文真身他域——worklist 生成按册段就近归属之祸与 R155/R172 同款；本批册内标注式（挂原列＋候裁注），登记册/他册 R 列未动。

## 八、复测指引与探针产物

- 探针脚本 work/probe199_live.py（复用 197 框架；tdae+tdhdd 双页）；产物 probe199_live.json＋截图，work/ 归属本批新名无覆写。
- e2e_bc121 已在册（121 波）：处理门槛＋回炉三件套 DB 断言——本册不重跑，引用之。

## 九、实施备案（335 批·池④波 13·回执 336）

- **定谳**：P6 弹窗表单编辑回显面整面落地＝audit.js tdae 页签四弹窗 el-dialog（title=d.t2 四态＋bold div=DLG3_T3 旧段题 verbatim·:687）；审核内容＝el-descriptions 内 readonly el-input（旧 jsid_atb913 可编辑位同域）；协议信息 form 按键形制（key11/12 全 form＋aaReq 臂闸；key13 bgcl 变更三 form＋8 组标红；key14 descriptions ro＋终止解除两字段静态 required）；取消X 置禁用态＋tip 挂账 P5（单 335 边界铁线）；wb-dsf-tip 全键东软对应位置标注。
- **旧源锚**（勘A 实录 work/ddcp335/335_kanA_tdae_src.log 62 行）：d3CheckAtb904 四态文案半角逐字（「当前单位下已经存在【代理】的派遣协议，状态为【提交审核】！」hit 即 setValue(null)）/d3Chick906「协议开始日期应小于协议终止日期」＋清 atb906/d3Echo913 门 aab004 非空判/doChangeAtb913 四版拼串（签订/续签/变更/终止派遣协议，请审核）/BG_PAIRS 8 对 atb90y/aa/ab/905/906/907/90a/90b 前后缀 _/saveDlg3 wire 契约＝confirm→api.interaction REQ-tdae_dialog_{qxcl,xqcl,bgcl,zzcl}-tb90Store-Save×2（主 store rows=[{atb900,atb90r:'2'}]＋tb91Store rows=[{atb910,atb912:'2',aae013:'于'+today+'再次提交'}]）→「处理完成！」；确认文案四版逐字（含 zzcl「是否确认再次提交终止信息进行审核。」ui335 U7 实拍）。
- **申报形**（有意差异·业务逻辑对照口径）：①承载形变＝旧四弹窗文件（qxcl 670/xqcl 648/bgcl 372/zzcl 108 行）→新 audit.js 单文件 el-dialog 承载；②回显域形变＝旧全字段可编辑 form（30+）→新 descriptions 只读＋审核内容单字段可编辑〔299 批 P7 条件域收敛同款梯度＝消费形同构〕；③取消X＝禁用态非旧物理删链（P5 未移植如实挂账）；④wire 契约两请求面＝02册表行15 已登记；⑤编辑字段值不回写主 store＝有意差异申报（回炉三件套 atb90r/atb912/aae013 同旧）。
- **净发现**：①atj016b 计数窗 M4 vs tb901 钻取窗 M2 旧侧自身不一致（333 批先例·维持）；②xa-metadata tj016Store aae011 靶向增补首例（333 批申报延续）；③f3/f6 基日 067 波偏差源级定谳（旧 TRUNC(ADD_MONTHS(SYSDATE,3/6)) 同日 vs 新 plusMonths().atDay(1) 首日·TdStatCases :746-747——**T1 勘正本批已落**（同日形）·count-vs-drill mismatch 旧侧所无·勘正回归 probe333 18/18 ALL PASS）；④aa99 阈值序 aaa993=女前/aaa994=男后（12册 :254 同判·取材面恒行）；⑤tj016 id=HHMMSS 秒粒度（旧包体 :1567 DELETE+INSERT 同款固有·同秒并发撞 PK 整 proc 回滚 -1·probe335 run1 W3 实锚·重建候裁挂账）。
- **本批两件产品缺陷修复**（audit.js·静态自勘＋UI 实弹双证＝勘A 课 UI 盲区形）：①saveDlg3 主 store 行恒取 dlgRows["tb90Store"]——key 12/14 回显链装载 tb90Store_xq/zz→atb900 undefined→JSON 丢键→无主键行 UpdateExecutor 拒（255 课）→12/14 UI 再次提交必败→修复＝`const tb90 = d3Row()` 按键映射（:854）·wire 契约不变·U7 实弹落库验真（tb90.atb90r='2'＋tb91 atb912='2'＋aae013=「于2026-12-10再次提交」）；②bgcl 8 组标红 wrapper color:red 视觉死（EP `.el-input__inner` 显式 `color:var(--el-input-text-color,…)` 阻断继承）→修复＝8 处 `:style="bgDiff(...) ? 'color:red;--el-input-text-color:red' : ''"` 三路双保险（:1252-:1288）·U6 computed color 实拍红 5 黑 3 恰合。
- **ui335 九课**（回执申报面）：①`all(生成器)` 短路＝某 INSERT 失败后续不执行＝带缺假象（run1）→显式循环收 pgerrs；②tb92 无 aab001 列／隐藏 NOT NULL 列 atb910——is_nullable='NO' 才是全量判据（run2/run3）；③filter(has=) inner locator 勿从带前缀链 scope 建（run4）；④wb-dsf-tip 不留 DOM 标签（el-tooltip 只渲染 trigger·305 课同锚）→note 断言＝hover 内层实按钮→.el-popper:visible 读文（run5）；⑤EP 新 select input readonly＋值 span 拦 pointer→点击目标=.el-select__wrapper（run6）；⑥.el-select__selected-item 两 span·首者=is-hidden 空串→`:not(.is-hidden)` 再取（run7 聚焦探针实锚 span0=''/span1='03 政府雇员'）；⑦strict 双「关闭」＝dialog X aria-label 关闭此对话框→exact=True（run8）；⑧toast 3s 熄灭护栏 toast_wait 防串扰假 FAIL；⑨date-picker value-format fill+Enter @change 触发正常。
- **同步面口径**：TB90/TB91/TB92 在 /sync/tables 在册（probe335 SX 实拍）＝旧库原始表只读不改造；夹具 9e7 显式键域零序列消耗＋S0 带定界重入自清＋S9 五域终清 SWEEP 全零；audit 行留痕不清场（probe +3 W1/W2/W3·ui +2 如实累计）；实弹只打 8091 旧端读面（勘A 读面）＋rainbowpq 仓零写＋零部署树写＋零 DDL＋凭据零字面量（PGPASSWORD env 不入 git）。
- **自产物注类**（329 规范）：probe335/ui335/seq_lineage335 三脚本＝类 2 落 scripts/ddcp335/；盘档（335_probe_run1-3.log/335_ui_run1-9.log/335_kanA_tdae_src.log/335_probe333_regression.log 等）＝类 1 落 work/ddcp335/（gitignore）；映射面空。
- **复测指引**：`python3 scripts/ddcp335/probe335.py`（stdout·run3 20/20 权威档 work/ddcp335/335_probe_run3.log）；`python3 scripts/ddcp335/ui335.py`（OUT 盘档绝对路径·run9 12/12 权威档 work/ddcp335/335_ui_run9.log；前置＝app 进程含本批 jar·psql 夹具自清幂等）；勘正回归 `python3 scripts/ddcp333/probe333.py`（18/18·档 work/ddcp335/335_probe333_regression.log）。

## 十、实施备案（337 批·池④波 14·回执 338）

- **定谳**：P5 四弹窗取消提交腿 4 键整面落地＝取消X 禁用态转活（335 批 :disabled=true 反转）＋cancelDlg3（ElMessageBox.confirm 四文案 verbatim→key12 走 api.proc PKG_人才派遣.PRC_取消协议续签/qxcl/bgcl/zzcl 走三 Cancel REQ〔interaction 特征路由 spec.bean endsWith tdaeService〕→成功静默关窗+load3＝旧 setReturn(1)+close 无成功文案同形）；铁律8 列改造首批＝物理 DELETE→bae_void varchar(3) NOT NULL DEFAULT '0' 逻辑删（tb90/tb91/tb92·DDL=scripts/ddcp337/337_ddl_bae_void.sql·写面唯一入口 TdaeCancelCases·PG11+ 快速默认既有行零重写·基线 930/103578/277 零变）＋xa-metadata tb91Store_grid 增列＋v_tc90_tb91 三支 WHERE tb91.bae_void='0'（SELECT 列清单零改动·行集 no-op 97964 恒）＋tdae 主查询 load3 固定参数 bae_void:"0"。
- **旧源锚**（勘A 实录 work/ddcp337/337_kanA_p5_src.log＋PRC 包体 dump 337_old_cancel_src.log）：qxcl doCancel :346-364/xqcl doCancel :332-359（:349 vx.errMsg 未定义=支死·不搬如实申报）/bgcl doCancel :180-199（:175 旧注释「取消新签」系旧侧误书·实为取消变更·维持登记）/zzcl doCancel :74-104（:81-91 八字段置 null+三标志逐字·:14-15 setRequired 微漂勘正=audit.js 原注 :16-17 行号误·勿删史）；PRC_取消协议续签 包体 :965-989 逐句（:972 SELECT INTO→:974 删续签新行→:976 TB93 回迁→:978-980 旧协议复活→:982 删审核单→:984-987 NO_DATA_FOUND「未获取到审核信息」）；四 confirm 文案=旧 jsp/doCancel 亲读（qxcl:348/xqcl:334/bgcl:182/zzcl:76）；**xqcl PRC 旧库 0 命中实锚**（337_kanA_p5_src.log [6]）＝移植取材唯包体实文·申报形照 333 先例。
- **申报形**（业务逻辑对照口径）：①物理删→逻辑删＝铁律8 列改造**有意差异**（等价面三断=查询不见＋COUNT 不减＋值域正确·probe EQ1/EQ2/EQ3+ui U5 双层实证）；②恢复腿逐字忠实＝bgcl tb90.atb90r='3'（协议行不 void）＋zzcl 八字段 null+atb90r='3'+aae100='1'+atb90p='1'＋xqcl 四步（旧协议 r='3'/p='1'/a100='1'+TB93 回迁）；③取消成功无文案＝旧 setReturn(1)+close 同形忠实；④vx.errMsg :349 报错支死不搬＝新侧 errMsg 正常透出（如实申报）；⑤TB90 ghost 挂账＝qxcl void 协议行在协议管理族 TB90 查询面/弹窗直连 Q 面（无 bae_void 过滤）仍可见＝列改造清单未完成项候后续波次（probe D1 申报腿·网格行不可达=等价成立）〔**339 批清偿**＝列表/校验 5 面补过滤＋直连回显族按 ECHO 维持可达逐面注记候裁定·probe339 F1-F5 带/不带逐行对＋ui339 U2pre 1→U2 0 末页对拍实拍〕〔**341 批 VIEW/DRILL 族兑现**＝T1 双视图 WHERE 尾 tb90.bae_void='0'(行集恒 1321/52795·夹具在场恒=无膨胀)+T2 计数/钻取四腿(a/b IN 子查询+tb90 IN+tb901 t.bae_void·余腿无 ghost 通路零动)·probe341 26/26·回执 342〕；⑥同步面口径＝UPSERT 列清单=Oracle 列（无 bae_void→同步行标记不被复位·OracleSyncJob.kt :432-435/:512-514 实锚）＋delSql=dedupeKey 域限定；⑦audit target=null（cancel body 无 atc900/aae002·detail 前段含 atb910 可溯=如实申报）。
- **T2 双层实弹**：probe337 15/15 run2（S0 四域 900033700-900033999 带定界重入自清＋夹具 9e8 显式键零序列消耗＋净区三闸 tdae 适配=域键值级硬断言〔闸1 键全落带/闸2 POST body 域键∈夹具字面/闸3 audit 上下文 aae011=900000931〕＋W1-W4 四腿值级＋W2N NDF 负支 verbatim 零写＋EQ1 逐行对带/不带 bae_void＋EQ2 COUNT 不减＋EQ3 值域+control＋VW 视图 no-op＋D1 直连面申报＋AU delta=proc+2/int×3 各+1＋SX＋S9 SWEEP 全零+seq 账平 audit+5）；ui337 11/11 run1（playwright 真点击：U0 深链接 4 行＋U1a dismiss 负支零 POST＋U1b qxcl 弹窗关+行消失+psql void＋U2 xqcl proc 通路四步 psql＋U3 bgcl 恢复腿 r='3'|void='0'＋U4 zzcl 八字段 NULL＋U5 等价面终态 0 行/COUNT 不减＋U12 console 零 pageerror＋S9 audit 留痕窗=3×interaction+1×proc·seq audit+4）。
- **接线冒烟先例**（337_wiring_smoke.log·如实记）：tb93 主键列=atb930 非 atc930（取材课·猜错 HINT 指正）＋tb90 夹具须带 aab001（NOT NULL 无默认·information_schema 全查=337_notnull_probe.log 四表 NOT NULL 集在册）。
- **自产物注类**（329 规范）：probe337/ui337/337_t3_apply/337_v3_checks 四脚本＋337_ddl_bae_void.sql/337_view_rebuild.sql＝类 2 落 scripts/ddcp337/；盘档（337_probe/337_ui/337_kanA_p5_src/337_old_cancel_src/337_wiring_smoke/337_trajectory/337_ledger/337_seq_lineage 等）＝类 1 落 work/ddcp337/（gitignore）；映射面空。
- **恒行**：audit 行留痕不清场（probe +5〔含 run1 3+冒烟 3 前例〕·ui +4 如实累计）；零真域写面（全部写面=夹具 9e8 显式键域·旧侧测试数据行写改删放行域）；**本批 DDL 面＝仅 rainbow_rcpq 新库 schema**（RCPQ_TEST/旧库/部署树零 DDL·边界铁线）；column_comments.sql 追加 bae_void 三列注释段（重建库复原）；凭据零字面量（PGPASSWORD env 不入 git）；rainbowpq 仓零写。
- **复测指引**：`python3 scripts/ddcp337/probe337.py`（stdout·run2 15/15 权威档 work/ddcp337/337_probe.log）；`python3 scripts/ddcp337/ui337.py`（run1 11/11 权威档 work/ddcp337/337_ui.log；前置=app 进程含本批 jar＋psql 夹具自清幂等）。

## 十一、实施备案（339 批·TB90 ghost 直连面收尾·回执 340）

- **定谳**：338 裁①挂账清偿＝TB90 族直连查询面普查＋补过滤。24 store 双形制扫描（`store:"X"` 对象参＋audit.js DLG3 `["REQ…","X",{…}]` 位置链）×xa-metadata 列集核对→逐面分类：**FIX 5 面**（列表/条件校验查询面＝补 `bae_void:"0"`：approval.js loadTdaa 暂存列表/loadTdac 协议管理列表〔probe337 D1 实锚面〕/tdacQueryDlg 高级查询弹窗〔void 行 r='2' 本可穿过三 fx〕＋audit.js load2 tdad 审批列表〔tb91 族·单 339 T1③ anticipate〕/d3CheckAtb904 唯一性校验〔不滤则「提交审核」假冲突＝337 引入回归面·旧 :219-233 HQL 物理删=查不到〕）；**ECHO**（主键直取回显族＝维持可达勿径改·裁定权指导方：approval :402/:512＋audit DLG3 :661/:668/:669/:675＋salary :342/:730＋query :1177）；**NAT**（状态预滤天然不含 void 行：tdab v_ab01_tb90Store_1 r='3' 预滤＝void 行 r∈{2,1} 恒≠3·TdaeCancelCases 唯一写入口不变式·probe NAT 腿钉）；**DONE337**（load3 tdae＋v_tc90_tb91 三支）；**VIEW 挂账**（视图承载列表族 tdda/tddc/tddb/tddbExpCsv/tdic＝视图 SELECT 无 bae_void→调用点参数 validCols 静默丢〔333 净发现②〕·视图加列=动 SELECT 列清单禁＋视图 WHERE=DDL 单 339 禁→双约束无合规机制=挂账候裁·候选 SQL 随回执不执行）；**DRILL 挂账**（计算路径消费面 tj016 计数腿＋/wb/tdna-drill＝ghost 类②·挂账候裁勿径改）；**W**（tb91Store 写面零触碰）＋**DEAD**（零入口 store 注记）。普查清单逐面注记＝work/ddcp339/339_census_faces.log。
- **旧源锚**（勘A 实录 work/ddcp339/339_kanA_ghost_src.log·铁律10）：tdac_cont.js :11-20 page_init/​:87-96 行点击回显链；tdaa_cont.js :60-70 picker 直取；tdad_cont.js :66-72 doQuery 域收敛（旧物理删期域内行恒活行）；tdae_dialog_qxcl.js :218-234 doCheckAtb904 HQL 实文（无 bae_void 概念=物理删期查不到不可能假拦）＋:346-364 doCancel 双 DELETE（337 亲读重录）。
- **施加形**：xa-metadata tb90Store/tb90Store_query 追加 bae_void 列（333 tj016Store aae011 增补先例形·列体逐字=337 tb91Store_grid 既有形·QueryExecutor validCols 白名单=参数过滤前提）；五调用点各一行最小 diff（SELECT 列清单零动）；维持可达面 6 处零触碰闸（count 前后等）。
- **T2 双层实弹**：probe339 13/13 run2（S0 带 900034100-4199 定界重入自清＋夹具 9e8 显式键零序列消耗＋F1-F5 五 FIX 面带/不带逐行对〔过滤承重证明=带 0 行/不带 1 行〕＋F5 双态假冲突实证〔r='5' 已取消＋r='1' 暂存合成态两 ghost 态〕＋NAT 不变式宽腿＋D1E echo 申报腿＋AU 纯读零 delta＋SX＋S9 SWEEP 全零＋seq 全零〔query-only probe 首例·319 纯读面形制〕）；ui339 11/11（playwright 真点击：U2pre 取消前 tdac 末页 ghost=1＋U1 qxcl 取消腿〔confirm 逐字＋psql void＋POST CAP 闸2〕＋U2 取消后同页 ghost=0＋可见总数 932→931 恰收缩一行＋U3 tdad FIX 面 UI 实拍＋U4 tdae 回归钉＋U12 console 零 pageerror＋S9 audit 留痕窗 user=jiaq〔闸3 UI 形〕＋seq audit+1）。三闸申报：闸1 代码级（键全落带）；闸2/闸3 由 ui339 取消腿承担（334 追认形适配·probe 纯读无 POST 面）。
- **取材课**（run1 如实记·勿删史）：①probe339 run1 F5 期望漏计合成态（r='1' 暂存行≠'5' 合法穿过校验域=第二 ghost 态）→期望扩为双态；②ui339 run1 U2 静态页号 93 在夹具自增后=倒数第 2 页（QueryExecutor 默认 PK 升序=9e8 夹具恒末页·页号须 ceil(共N条/页大小) 动态算）；③ui339 run1 U4 期望 0 行漏计活对照 L91；④ui339 run1 S9-audit 期望 probe 侧 FX=900000931 系 probe/UI 两层形制混书（UI 会话=真域经办 jiaq 登录态·319 真域形制）。
- **自产物注类**（329 规范）：339_t1_apply/339_census/probe339/ui339/339_t3_apply/339_v3_checks/seq_lineage339 七脚本＝类 2 落 scripts/ddcp339；work/ddcp339 盘档（census/kanA/probe/ui/谱系/v3/trajectory/final_count 等 log）＝类 1 gitignore。
- **恒行**：本批自产物=probe/ui 测试夹具行（9e8 显式键域零序列消耗·S0 带定界重入自清＋S9 终清＋SWEEP 全零盘档·用毕即清）＋audit 行留痕不清场（probe +0/ui +1 如实累计）＋零真域写面（唯一写面=ui339 夹具带取消腿经前端同款 interaction 通道＋真点击）＋零 DDL（单 339 边界：本批不加列·VIEW 族候选 SQL 不执行）＋写面零改动 TdaeCancelCases 唯一入口恒行＋实弹只打 8091 旧端读面＋rainbowpq 仓零写＋零部署树写＋凭据零字面量（PGPASSWORD env 不入 git）。
- **复测指引**：`python3 scripts/ddcp339/probe339.py`（run2 13/13 权威档 work/ddcp339/339_probe.log）；`python3 scripts/ddcp339/ui339.py`（11/11 权威档 work/ddcp339/339_ui.log·需 playwright＋app 8080）；`python3 scripts/ddcp337/probe337.py`＋`scripts/ddcp335/probe335.py`＋`scripts/ddcp333/probe333.py` 三回归；`bash scripts/ddcp339/seq_lineage339.sh` 六绿 frame；`python3 scripts/ddcp339/339_v3_checks.py`。

## 十二、实施备案（341 批·TB90 ghost 清偿第二波＝裁①②兑现·回执 342）

- **定谳**：340 裁①②兑现＝①T1 VIEW 族：v_ab01_tb90_tb93(候选 A·tdda/tddc/tddb/tddbExpCsv 承载)＋v_tc90_tb90_tb93(候选 B·tdic 承载)两视图 WHERE 尾 append「AND tb90.bae_void = '0'」(337 v_tc90_tb91 三支先例形·SELECT 列清单零动·scripts/ddcp341/341_view_rebuild.sql=live pg_get_viewdef 程序化生成·幂等护栏重放件)；②T2 DRILL 族四腿：TdStatCases atj016a/b 计数腿＋WorkbenchController tb90/tb901 钻取腿各补 bae_void='0'（diff 最小面·warmSuggestion 其余本体与八腿基日零动·335 T1 先例形）。
- **机制考据**：五相关视图(v_ab01_tb90/v_tc90/v_ab01_tb90_tb93/v_tc90_tb90_tb93/v_ab01_tb96)经 information_schema 实拍**均不暴露 bae_void 列**(work/ddcp341/341_recon_pre.log)→调用点 WHERE 引用视图列不可能→T2 施滤形=「atb900 IN (SELECT atb900 FROM tb90 WHERE bae_void='0')」子查询经基表(v_ab01_tb90 暴露 atb900=ab01⋈tb90 内连接 PK 非空=IN 语义精确)；tb901 腿系 inline join 基表→直引 t.bae_void='0'。**零动腿定谳**：c/e4/f/f3/f6 走 v_tc90(定义=tc90⋈ab01·不含 tb90 行=tj016 计数无 ghost 通路)＋h 走 v_ab01_tb96(tb96 族无 bae_void)＋drill tc901-905/tb93 同前——零动非遗漏=逐腿实锚。census :47 NB_DLGS.tb93 月结算钻取窗走 v_ab01_tb90_tb93Store=经 T1 视图滤自动清偿(RV6 腿实拍)。ECHO 形变申报：salary swLoadForm :342/query tdbb :1177/tddb 单元反查 :730 经视图主键直取回显=视图滤后带陈旧键深链回空＝旧物理删同态(census :48/:49/:56 预记「上遊列表已滤(若挂账裁决后)=正常流不可达」·现产 void=0 零现实行为变化)。
- **旧源锚**（转引出处指针·铁律10）：旧物理删期行为断言之实文亲读已完成于 337/339 批 kanA 实录（tdae_dialog_qxcl.js :218-234 doCheckAtb904 HQL＋:346-364 doCancel 双 DELETE＝work/ddcp339/339_kanA_ghost_src.log；337 批 337_kanA_p5_src 同族）——本批无新旧行为断言＝兑现既有裁定(340 候裁①②)·修复基准=旧物理删(void 行不存在=计数不膨胀/查询不见)。
- **T2 双层实弹**：probe341 26/26 run1 首跑全绿（scripts/ddcp341/probe341.py·带 900034300-4399 与 337/700-999·339/4100-4199·ui339/4200-4299 四带互斥·S0 带定界重入自清＋FX=900000931 canonical 夹具人复用(333/335 形)＋夹具 9e8 显式键零序列消耗＋tj016 id=HHMMSS 非序列）：夹具 ghost 全链 G1(tb90 bae_void='1'·atb90r='2'·aae100='1'·atb907=当月15)+G93(tb93)+GC(tc90 atb900=G1·atb90r='5')——承重链=CF1/CF2 unfiltered 反事实(a 窗 2/b 窗 3·v_ab01_tb90 本批零动=G1 穿视图)vs W1 滤后(a=1/b=2→delta=1 ghost=裁②计数膨胀真缺口实锚)＋CFJ1/CFJ2 基表链反事实(=1·pre-filter 世界形态)＋RV1b/RV5b/RV6 三视图消费面夹具域 0 行＋VA/VB 行集恒(1321/52795·夹具在场若视图未滤则 1322/52796→FAIL 可见)＋RV1-RV5 承载五面生产域回归(tdda/tddc/tddb/tddbExpCsv/tdic 查询腿各一绿)＋D1/D2 钻取窗滤网＋D3/D4 零动面回归＋W2 负支＋AU+2＋S9 SWEEP 八域=0|0|0|0|0|0|1321|52795(夹具全清+视图复归基线)＋seq 账平 audit+2 余十一零。四重放全绿：probe337 15/15＋probe335 20/20(期望值不变回归=单 341 验收③·夹具全活行·CD1/CD2 count==drill 双腿仍绿)＋probe333 18/18＋probe339 13/13(超单加跑·FIX 面走基表 store 与本批两面无交集·低成本回归)。
- **运行态三证制首验**（340 勘正追认恒行·本批 T2 有 jar 变更）：app40＝process PID 1160722(ps aux 亲拍)＋jar mtime 2026-12-10 19:46(ls -la 亲拍)＋Started 2026-12-10T19:47:22.386(app40.log grep)·三证合一盘档=work/ddcp341/341_runtime_three_proofs.log。
- **六绿谱系**：seq_lineage341.sh 十二序列五 snap 包四 gate(19:52:50-19:54:15·smoke_fee283 46/0 19:53:21＋e2e_business 24/24 19:53:35＋e2e_import_sys 113/113 19:54:05＋api_coverage 全 PASS 19:54:15＋frame 只进不退 PASS 零负·段级 deltas audit+8/+15/+62/+17=gate 自耗与 335/337/339 frame 同形)＋probe 段 seq 自录互恰(probe341 audit+2/probe337 重放+5/probe335 +3/probe333 +2/probe339 加跑全零·各自 log 在册)。
- **取材课**（run1 如实记·勿删史）：①psql \pset 反馈行污染生成文件→视图 A 首执行语法错失败(『Output format is unaligned.』混入·:86)而视图 B 成功=双视图半失败态→带护栏重生成(已含 bae_void 则不重复 append=幂等保持)清洁执行 run2 全过；②断言 LIKE '%tb90.bae_void = %' 不符 pg_get_viewdef 归一化形((tb90.bae_void)::text = '0'::text)→宽松 grep bae_void＋WHERE 尾实文亲拍双证；③全库 void 分布首拍 tb92 支漏 GROUP BY→三支分开补拍(tb90=930/tb91=103578/tb92=277 全 '0')。
- **自产物注类**（329 规范）：probe341/341_t3_apply/341_v3_checks/341_final_count_check/seq_lineage341 五脚本＋341_view_rebuild.sql(DDL 复原件)＝类 2 落 scripts/ddcp341；work/ddcp341 盘档(recon/view_post/probe/replays/seq_lineage/runtime_three_proofs/ledger/trajectory/v3/final_count/t3_apply log)＝类 1 gitignore。
- **恒行**：本批自产物=probe 测试夹具行(9e8 显式键域零序列消耗·S0 带定界重入自清＋S9 终清＋SWEEP 全零盘档·用毕即清)＋audit 行留痕不清场(probe +2·四重放各按其 log 自录如实在册)＋零真域写面(唯一写面=W1/W2 proc POST 落夹具域 tj016·经前端同款 /proc 通道)＋DDL 面=仅 rainbow_rcpq 两视图定义(无列改造·表结构零动·RCPQ_TEST/旧库零 DDL=边界铁线)＋写面零改动 TdaeCancelCases 唯一入口恒行＋本批无旧端读面需求(旧行为断言转引 337/339 kanA 实录出处指针)＋rainbowpq 仓零写＋零部署树写＋凭据零字面量(PGPASSWORD env 不入 git)。
- **复测指引**：`python3 scripts/ddcp341/probe341.py`(26/26 权威档 work/ddcp341/341_probe.log)；`python3 scripts/ddcp337/probe337.py`＋`scripts/ddcp335/probe335.py`＋`scripts/ddcp333/probe333.py`＋`scripts/ddcp339/probe339.py` 四重放；`bash scripts/ddcp341/seq_lineage341.sh` 六绿 frame；`python3 scripts/ddcp341/341_v3_checks.py`；T1 视图定义复核=`psql -c "SELECT pg_get_viewdef('v_ab01_tb90_tb93'::regclass,false)"` 含 bae_void。
