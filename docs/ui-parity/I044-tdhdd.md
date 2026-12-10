> 【327 批整理注记 2026-12-10】本文所引历史脚本（scripts/ 下 e2e_bc*/probe_ddcp*/probe_write*/w*_smoke·norm*/census*/norm281*/uat_* 族）与历史批盘档（work/ddcp257~ddcp321 系·含 _auto）已于 327 整理批挪入 `work/backup_tidy_20261210/`（原相对路径镜像保留·全程零删除·映射表 `work/ddcp327/327_move_plan.tsv`）；六绿脚本、scripts/db|replay、work/ddcp305|ddcp323 及种子迁移数据族留原位未动。按原路径经映射可溯。

# I044-tdhdd 发票信息查询 — 全键级册（B1 第 18 份）

> 页身份：人才派遣管理→统计查询→发票信息查询｜旧页 `td/h/dd/tdhdd_cont.jsp`（js 64 行）
> 判定：**已接**（query.js「发票信息查询」hdd 页签：查询腿 REQ-85546e723be7485b84358807e9b5b820 同号直用＋dstatus='1' 预置＝R216＋aae036 倒序同款；152 波落地、151 实弹 5748 同值在案）×**真缺口＝tb96 费用清单钻取腿整面（隐藏键）**；tb97 钻取＝旧侧自身死面（⑥申报不补）
> worklist 顺位第 13 位｜n=4＋双归属 1：R106/R107/R120/R197＋R216（核销见 §七：R107 本批补挂；R197/R216 保留；R106/R120 摘除候裁＝锚实文真身他域）

## 一、三证合一

| 证 | 实文 |
|---|---|
| ①旧菜单树/角色清单 | 菜单按键分析二期《05-统计查询.md》§8 :99-104（功能/数据源 V_TB99/按键实测「费用清单详细(btn_query_fy) 在 page_init 里 JS 隐藏…doViewTb97 无任何按钮绑定＝死代码」/隐藏键流向只读无写键）；角色界面清单《派遣前台.md》:788-806（条件 5 件＋网格 38 列全录＋tb96 关闭键＋tb97＝JS 打开子页登记）；06册 :39 表行14＋09册 :25 表行4 交叉 |
| ②DS rowSetName | v_tb99Store.ds.js→`V_TB99`（09册 :25 证②列亲录）；tb96Store/tb97Store 两弹窗 store |
| ③cont.js 实挂 | tdhdd_cont.js:20 `REQ-85546e723be7485b84358807e9b5b820`（hex 型，registry 在册）；query.js:20 hdd 页签 `q:` 同码直用 |

双副本：`src/main/webapp/pages/td/h/dd/` vs `src/main/webapp/lemis/pages/td/h/dd/` **全 IDENTICAL**（cont 64/64、tb96.jsp 65/65、tb97.jsp 54/54）。

## 二、键级

### 2.1 主面（tdhdd_cont，3 键）

| 键 | 旧行为（旧源实文） | 新行为（新源） | 判定 |
|---|---|---|---|
| 查询 btn_query（:3 connect，JSP :116） | doQuery :12-24：**非 leader 追加 `aae011='当前用户'`**（:13-14）＋`setOrder("aae036 desc")`（:19）＋REQ-85546e72（:20） | query.js:20 hdd 页签：`q: REQ-85546e72`＋`sort: "aae036"`（倒序）＋无角色分支（可见性放宽＝09册发现5 已登记，06册 :39 判语「一致（可见性放宽，发现 5）」） | 一致（①；可见性差异已登记） |
| 重置 btn_reset（:4，JSP :117） | doReset :25-30：form reset＋store reset＋**jsid_dstatus 重置回 '1'**（:29） | query.js 重置清条件＋preset 可重设（f 预置通道 :81） | 一致（①；语义同款） |
| 查看费用清单 btn_query_fy（:5 connect，JSP :154） | **隐藏但连接活**：`btn_query_fy.domNode.style.display="none"`（:10）＋doViewTb96 :31-47：选中行取 atb960→DialogUtil 弹 tb96「费用清单详细」（550 高/0.95 宽/dialogData{atb960}）；未选行「请选择一条发票信息！」（:45） | query.js hdd 页签「查看费用清单」fy96Open/fy96Load（303 批·wb-dsf-tip 漂浮标注＋未选行文案 verbatim＋REQ-9a52802 同号直用 store=tb96Store＋弹窗「费用清单详细」92% 宽 23 列 verbatim）＝**隐藏活键→可见可用重建（A55 同族）**＋**15 幻影恒空列定谳**（atb969/atb968/atb96a+12 _dw/_gr 物理列(26)/实体映射(24)均无→旧行集恒不含〔8091 重放 24 键实拍 work/ddcp303/ora_fy96_replay_303.log〕→旧网格 8 数据列+15 恒空·新 el-table 无键列自然空显=行为一致） | **缺口（④ P3）→已实施候验**（303 批回执 304·码表转译列显示原值=296 先例族） |

页初始化：jsid_dstatus 预置 '1'（:8）→query.js `preset: {col:"dstatus", val:"1"}`（:21，152 波；151 裁决⑦实弹 V_TB99 totalCount **5748 与旧同值**；R216）。条件 **8 件**（码表 5：借/到账 atb991、专普 atb992、抬头名称 atb99y、数据状态 dstatus、开票主体 atb99z＋日期区间 3 组：申请日期/开票日期/作废日期起至——**运行时实拍补全**〔probe199 条件 label 11 项〕；派遣前台 :790 清单仅登码表 5 件＝清单漏登日期件，运行时一证为准）→新侧通用组合条件面超集覆盖（全列可过滤）。网格 38 列（派遣前台 :793-795 全录）→新侧默认前 12 列＋动态列勾选面板（工作台化，列集同源）。

### 2.2 弹窗（tb96 活／tb97 死）

| 弹窗 | 入口 | 内容 | 判定 |
|---|---|---|---|
| tdhdd_dialog_tb96.jsp（65 行） | doViewTb96（隐藏键活链） | 23 列（fixed 5＋header 18，TB96 费用清单明细）＋btn_close 关闭（:57）；只读无写键（05册 :104） | 已实施（并入 P3·303 批回执 304——23 列 FY96_FIXED/FY96_HDR verbatim＋15 幻影恒空列定谳见上「查看费用清单」行＋R5b 双判据实弹 run3-7） |
| tdhdd_dialog_tb97.jsp（54 行） | doViewTb97 :48-64（**无 connect＝死函数**） | 12 列（TB97 到账详细）＋btn_close（:46） | **⑥死组**（05册 :102 判死「无任何按钮绑定＝死代码」；grep 全库 tdhdd 域唯一 connect=:5 即 btn_query_fy→doViewTb96） |

**考据澄清**：本页**无导出键**（cont.js/JSP/05册 §8/派遣前台 四面互证零导出）——09册 :294 表行13「弹窗/钻取/导出」列举段之「导出」属 tdhm/tdhaa/tdiw 他页，勿混挂本册。

## 三、通道/REQ 表

| REQ | 旧挂载 | 新库 |
|---|---|---|
| REQ-85546e723be7485b84358807e9b5b820 | 主面查询 :20 | IN（query.js hdd `q:` 同号直用） |

proc 面：无（纯查询页；TB96/TB97 弹窗亦只读，05册 :104「无写键」）。

## 四、③.9 六类闭合（机械对点：计数行＝表行）

| # | 类 | 件 |
|---|---|---|
| P1 | ① | 查询腿同号直映（REQ+V_TB99 同源+aae036 倒序+非 leader 过滤可见性放宽已登记〔09册 :25/06册 :39〕+条件 5 件被通用组合条件面超集覆盖+38 列→12 默认列+勾选面板） |
| P2 | ① | dstatus='1' 预置（R216；151 实弹 5748 同值+重置回置语义同款） |
| P3→**已实施候验**（303 批回执 304） | ④ | tb96 费用清单钻取整面（btn_query_fy 隐藏但连接活〔connect :5+display:none :10〕＋doViewTb96 dialogData{atb960}＋tb96 弹窗 23 列＋未选行提示——新侧 fy96Open/fy96Load 真接＋弹窗 23 列 verbatim＋15 幻影恒空列定谳＝旧行集 8091 重放 24 键实拍恒不含→行为一致·R5b phys8_all_in+phantom15_absent 双判据 probe303 run3-7·摘池=04-gap §二 I044 P3 行） |

计数行：①2＋②0＋③0＋④1＋⑤0＋⑥0＝**3 行**（3=3 ✓）。

⑥死缺陷组（静态三证申报，不占 P 行）：doViewTb97 死函数组（函数体 :48-64 在＋无 connect＋JSP 无按钮＋tb97.jsp 12 列死壳＋05册 :102 判死＋唯一 connect 坐实）＝旧侧自身死面，不补不修申报在册。

## 五、隔离月候选

1. tb96 钻取面补接实弹（如裁决补面：隐藏键激活＋atb960 关联行对拍）。
2. V_TB99 38 列全列对拍（动态列勾选面板展开 vs 旧 38 列清单逐列点名）。
3. tb97 死面运行时复核（typeof＋无绑定实拍存档，佐证⑥）。

## 六、运行时一证（8091 只读探针 verdict=true）

work/probe199_live.json（写键全未点）：旧侧 8091 `/pages/td/h/dd/tdhdd_cont.jsp`——3 键实拍（查询/重置/**btn_query_fy「查看费用清单」visible=false＝隐藏坐实**〔「隐藏但连接活」运行时一证〕）；条件 label 11 项全读（码表 5＋日期区间 3 组起至＝条件 8 件实证，§2.1 已补）；jsid_dstatus DOM 读值''（unieap 控件值读取环境性；预置 '1'＝:8 旧源实文锚＋09册 :292 在册）；doViewTb96/doViewTb97 **typeof 双 function**（后者无绑定＝⑥静态三证）；btn_query 只读点击后 pageerrors_after=[]（REQ 通道健康零异常）；grid 空渲染（重放 REQ 环境性，同 tdlx 族口径；38 列以派遣前台清单＋09册 :25 在册锚）。新侧 8080 工作台装载 ✓（导航实拍）；hdd 页签直达未触发（分组导航结构，页签需先入分组；查询腿已接判定凭 REQ 同号在册＋151 实弹 5748＋152 预置代码锚，不倚本探针）。pageerrors 全程 0 条。

## 七、R 核销与归属裁决

| R | 盘点表锚 | 锚实文亲读 | 判 |
|---|---|---|---|
| R107 | :118 | 06册 :39＝表行14「发票信息查询｜tdhdd 主网格 V_TB99（tdhdd_cont.js:12-25）｜REQ-85546e72｜query.js hdd 页签｜一致（可见性放宽，发现 5）」 | **补挂 I044 成立**（198 验收⑻①裁定＋双锚实文吻合；标注式：I142 侧原列摘除标注维持〔00-总表 :196〕＋本册立档挂列，归一即时生效，登记册计数 291 不变） |
| R197 | :208 | 09册 :25＝表行4「发票信息查询(hdd)｜v_tb99Store→V_TB99｜REQ-85546e72（tdhdd_cont.js:20）｜一致」 | **亲验保留** ✓ |
| R216 | :227 | 09册 :292＝表行11「dstatus 默认 '1'｜hdd jsid_dstatus.setValue(\"1\")（tdhdd_cont.js:8——151 验收勘正 :9→:8）；lx 非 leader dstatus='1'（tdlx_cont.js:15）」 | **双归属维持**（行文双腿 hdd+lx＝实文依据；I142 侧=P4 预置通路行、I044 侧=本册 P2 行，两侧列全互引） |
| R106 | :117 | 06册 :36＝表行11「**发票管理·查询腿 tdlv**｜doQuery dstatus>'-1'（tdlv_cont.js:15-23）｜REQ-9c6f77fe｜query.js lv 页签｜一致」 | **摘除候裁**（真身=tdlv→建议补挂 I144-tdlv〔现挂 R105/R202〕；与 tdhdd 无涉） |
| R120 | :131 | 06册锚 :130＝proc 段「PRC_发票申请 五守卫/静默续/七项汇总/六分项/死赋值 ATB994→BF（PACKAGE_BODY_PKG_财务.sql）」＋表行13（:38）前端面=tdlu btn_sum/btn_save | **摘除候裁**（真身=tdlu→建议补挂 I143-tdlu〔现挂 R119〕；proc+前端两面均 tdlu 域，与 tdhdd 无涉） |

错吸连环第九例全貌申报：I085 侧 3 行（R028→tdad/R041、R054→续签导入）＋I044 侧 2 行（R106→tdlv/R120→tdlu）＝5 行摘除候裁、4 行保留（R029/R107/R197/R216）——worklist 按册段就近归属之祸与 R155/R172 同款；本批册内标注式（挂原列＋候裁注），登记册/他册 R 列未动。

## 八、复测指引与探针产物

- 探针脚本 work/probe199_live.py（tdae+tdhdd 双页双端）；产物 probe199_live.json＋截图，work/ 归属本批新名无覆写。
- 151 实弹（totalCount 5748）与 152 预置落地已在册，本册引用不重跑。
