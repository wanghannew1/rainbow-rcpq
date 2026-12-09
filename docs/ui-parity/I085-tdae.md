# I085-tdae 审核信息处理 — 全键级册（B1 第 17 份）

> 页身份：人才派遣管理→单位协议管理→审核信息处理｜旧页 `td/a/e/tdae_cont.jsp`（js 154 行）
> 判定：**已接**（audit.js「审核信息处理」页签：主面 3 键全接＋弹窗「再次提交」腿直映；桥单 121 T2/T3＋155/T2 两轮修复在案，e2e_bc121 断言在册）×**真缺口＝四弹窗「取消」腿整面＋弹窗表单编辑回显面**〔299 批回执 300：②P7 条件域收敛余件已实施摘池〕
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

弹窗表单编辑面（④第二件）：旧四弹窗＝完整表单回显（resetForm 三层嵌套查询绑 form：zzcl :29-48 tb90Store_zz→ab01Store→tb91Store；qxcl :298-319 ab01Store→tb90Store→tb91Store；xqcl :272-304 tb90Store_xq→tb91Store＋ab01Store＋tb90Store(原协议 atb900_)；bgcl :43-134 tb92Store 变更前后 8 组对比标红 jsid_*.innerHTML font red :49-79＋tb90Store＋v_ab01_tb90Store）＋字段清单见角色界面清单 :454-483（四页 30+字段全景）＋必录校验（zzcl/qxcl form_atb90u/v setRequired :14-15）＋doChangeAtb913 动态拼审核内容（zzcl :20-26「…终止派遣协议，请审核」/qxcl :289-295「…签订派遣协议…」/xqcl :263-269「…续签派遣协议…」）→**新侧弹窗＝通用 el-descriptions 只读回显＋「审核内容」单字段可编辑（tdae 侧不 disabled，模板 :878-880 自注「回炉三件套不消费」）**——整面表单编辑/必录/动态拼串/变更对比标红均缺（④）。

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
| P6 | ④ | 弹窗表单编辑回显面（四页 30+字段表单＋必录校验＋doChangeAtb913 动态拼串＋bgcl 变更前后 8 组对比标红＋qxcl 协议类别唯一性四态校验 doCheckAtb904→新侧通用 descriptions 只读＋审核内容单字段） |
| P7 | ④→**已实施候验**（299 批） | 主面条件域收敛余件（审核/提交经办日期区间 4 条件＋组别 aab00e——等值通道暂不生效与 tdad 同款口径）＋网格 4 列（aab00e/atb913/aae013/aae020）→**已实施候验**（299 批摘池·清册 P7 行随动＝tddb.q 4 区间条件＋aab00e 码表＋网格 4 列） |

计数行：①3＋②1＋③0＋④3＋⑤0＋⑥0＝**7 行**（弹窗取消腿并入 P5 一行计 4 键；表行口径 7＝7 ✓）。

⑥死缺陷组（静态三证申报，不占 P 行）：qxcl/xqcl/bgcl doChangeWxbl 挂接注释死×3＋xqcl doChangeAtb90y 重复定义＋qxcl doChangeAtb907/doChangeAtb90a 无挂＋qxcl 版比例校验「只拦不回填」vs xqcl 版「拦＋回填」分叉。

## 五、隔离月候选

1. 四弹窗取消腿实弹（需 PRC_取消协议续签 先移植＋物理删→逻辑删改造列清单〔铁律8：qxcl/bgcl/zzcl 取消腿物理删 TB90/TB91/TB92 新侧若补面按作废标记改造〕）。
2. 弹窗表单编辑面还原实拍（bgcl 变更对比标红 8 组＋必录校验）。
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
