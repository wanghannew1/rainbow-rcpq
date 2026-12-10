# QS 族 QuickSearch 死链影响面静态普查〔单363 declare-only 备料批〕

> 回执 20261215-364·基线 HEAD=f4743c5·ledger .post=9e6c7362·零处置零径改零池动。
> 缘起＝回执 20261215-362（单361）定谳旧 QuickSearch 通用检索组件运行态死链
> （code=-30010 NPE@QuickSearchService.query·tc90_2/qs_aa03 双 configId 双腿实证），
> 全族影响面未测——本批=全族普查备料，产出即挂账波候用户拍板输入。

## 一、区域全量计数段（两口径并拍恒行）

| 面 | 口径 | 值 |
|---|---|---|
| JSP 引用（运行树 lemis/pages，8091 实拍 iframe src 锚） | 出现次数 | 186 |
| JSP 引用（运行树） | 含引用行数 | 186（同行多引用行数=0·两口径恰等） |
| JSP 引用（冗余副本树 pages/·JSP 镜像全等） | 出现次数/唯一 | 186/27（与运行树唯一集全等） |
| JS 引用（unieap comps-all.js 压缩库内部） | 处数 | 2（region·域外非业务面） |
| 唯一 configId | 运行树/全量含 JS | 27/28 |
| QuickSearchConfig.xml `<search id>` | 节数/唯一 | 353/350（重复 id=ac01/bbca_eb10/tc10·后者覆盖前者） |
| 三面交叉 | 引用∧配置 | 27/27 全配置（「引用无配置」域=空·唯 region 域外） |

逐 configId 显式 `readonly:'false'` 键计数（运行树 186 件全宿主·qs_hosts_full.txt）：
**仅 8/186 件显式带键**（ac01×1/azaa_ab01×1/tb90×1/tdcj_tc90×1/tddg_tb93×1/tdba_tb93×3）；
其余 178 件 meta 无显式键。⭐**静态 meta readonly 键无判据力**（见 §三 双反例）——
形制判定唯一可靠判据=运行态 input.readOnly 实拍。

## 二、服务端死链机制（源级·方法级锚）

`QuickSearchService.query`（src/main/java/com/neusoft/lemis/cp33/service/QuickSearchService.java，仓源全文亲读）：

- :47-49 configid null 门→`QuickSearch错误，未配置configId`；:58-60 qs==null 门→
  `未配置此QuickSearch configId: xxx`（两门 -30010·27 configId 全有配置=均不触发）；
- **:53-54 `qss.getParameters().get("value").toString()` / `get("vars").toString()`＝NPE 候选点**
  （两 key 不在 parameters→get 返回 null→toString 炸）；
- 外层 `LemisBusinessDispatcher.dispatch` :101 catch wrap=
  `"QuickSearch["+configid+"]错误: "+e.getMessage()`——NPE.getMessage()=null→
  **「错误: null」verbatim 与 configId 无关＝全族同死机制**。

〔364 验收勘B 勘正注·追加不抹·单365·回执 20261215-366〕上条归位有偏，勘正（grep -n
仓源实文亲证·rainbowpq src/main/java/com/neusoft/lemis/cp33/service/QuickSearchService.java）：
- catch wrap 归位＝`QuickSearchService.query` **本类 :125-129**（:125 `catch (Exception ex)`·
  :129 `throw new LemisBusinessException("QuickSearch[" + configid + "]错误: " + ex.getMessage(), ex, -30010L)`
  ＝wrap 串**全仓唯一构造点**〔grep -rn 全 java 零第二命中〕——上条「外层 LemisBusinessDispatcher.dispatch
  :101 catch wrap」系运行态栈帧中间帧（jar 内类·反编译仓无源实体 grep 零命中·勘B 亲证），catch 不在 dispatcher；
  wrap 串变量名 verbatim＝`ex.getMessage()`（上条 `e.getMessage()` 非实文）。
- ⭐本节上行号量纲勘正（365 随批·grep -n 仓源亲证）：上面三条 bullet 行号（:47-49 / :53-54 / :58-60）
  系 jar 原编译行号量纲（363 批取材体系·与 362 备案「漂 6」同源）——**仓源（反编译源）真行号**＝
  configid null 门 :53-55（throw :54）·NPE 候选点 get("value")/get("vars") **:59-60**·
  qs==null 门 :63-65（throw :64）·query 方法起 :50（与下行 362 备案一致）。
  单365 勘注参数作「反编译源 :61-62」与 grep -n 亲读 :59-60 差 2＝以实文为准·如实申报候裁。

⭐栈行号量纲注记（362 备案沿用）：运行态栈 `QuickSearchService.java:44` 系 jar 原编译行号，
反编译/仓源 query 方法起于 :50 附近（漂 6 行=E4 课族）——**源级锚注方法级勿注行级**。

## 三、触发链与形制两分（form/QuickSearch.js 实文·unieap/ria3.3/lemis/form/）

- 触发＝`_onKeyDown` :303-330：:307 `if (!this._queryMode) return;` 门＋:311 `keyCode==13`
  →`_queryData` :197-231 三参数总发（value/configid/vars→RIA_POJO_URL·interaction
  REQ-WG-quickSearch-Q）。
- `_queryMode: true` 默认（:21）。
- **锁态置位点全数**：:86-88（gridMode setValue 带值分支）/`:105-107 setSelectData`/
  `:114-116 setSelectRow`——**全系「选值后带出锁」**（_queryMode=false+setReadOnly(true)）；
  解锁唯 `:180-181 clearState`/`:192-193 clearStateNoEvent`（及 :95-96 gridMode 清值分支）；
  popup 候选行点击回调 `:64 popup.onSelect→widget.setSelectRow(...)`＝锁态入口。
- :295 readOnly 态拦退格。

**触达形制两分（运行态实拍判据·与静态 meta 键无关）**：

| 形制 | 运行态 | Enter 行为 | 死链表现 |
|---|---|---|---|
| 可编辑形（未选值） | readOnly=false·_queryMode=true | 发 REQ-WG-quickSearch-Q | 服务端 -30010 NPE verbatim |
| 已选锁形（带出后） | readOnly=true·_queryMode=false | :307 门挡·零请求 | 双锁死=触发不可达 |

**静态判据双反例（勿再以 meta readonly 键下形制结论）**：
①tdbs `jsid_atb931_old`（tdbl_tb93）meta **无** readonly 键·运行态 readOnly=true；
②tdhac `jsid_aaa030_bz`（qs_aa03）meta **无** readonly 键·运行态可编辑（361 实测
press_sequentially 成功+Enter 触发 NPE）。已选锁形本身系页面脚本预置带出（tdbs_cont.js
setItemValue 链），非 widget 生命周期属性。

## 四、六腿运行态实证（probe363 run2 12/12 ALL PASS·361 双腿并入）

| 腿 | 页面(jsid) | configId | XML sql 形制 | 运行态形 | 死证 |
|---|---|---|---|---|---|
| 361-iw | tdiw(jsid_aac002) | tc90_2 | 基表 TC90 双 LIKE | 可编辑 | -30010 NPE verbatim |
| 361-hac | tdhac(jsid_aaa030_bz) | qs_aa03 | 基表 AA03 单 LIKE | 可编辑 | -30010 NPE verbatim |
| 363-T1 | azad(jsid_bae011) | sys_org_user_unit | SYS_ORG_USER_UNIT 系统表形 | 可编辑 | -30010 NPE verbatim |
| 363-T2 | tdbs(jsid_atb931_old) | tdbl_tb93 | TB93+@value 变量形 | **已选锁形** | focus+Enter→零 quickSearch 请求（:307 门） |
| 363-T3 | tdbs(jsid_aab004) | tb90 | V_AB01_TB90 视图形 | 可编辑 | -30010 NPE verbatim |
| 363-T4 | tdbs(jsid_aab004_1) | tdba_ab01 | AB01_CHILD+@value 形 | **已选锁形** | 同 T2 双锁 |

NPE 栈 verbatim（六腿同形·GeneratedMethodAccessor1625 同帧）：
`QuickSearch[<configId>]错误: null` / `Cause: java.lang.NullPointerException` /
`QuickSearchService.query(QuickSearchService.java:44)`。

**全族用户路径死链闭环**：可编辑形→Enter→NPE→popup 永不弹→候选行点击不可达→
setSelectRow 锁态入口不可达；已选锁形→:307 门零请求。两形殊途同归＝**27 configId
186 件全族用户路径死**（组件级·与服务端 NPE 同源）。

## 五、逐 configId 聚合表（死活初判列报）

27 configId 全族＝服务端死链（组件级·§二机制与 configId 无关·六腿实证覆盖 6/27）。
触达形制列＝已证腿形；未抽件形制待运行态抽查（静态键无判据力·§三）。
新仓通路列＝静态线索初判非终判：新仓无 QuickSearch 通用组件（组件级缺失）；
对应业务面的捞人/捞户头功能多已由显式 el-dialog 检索承载（通道替换判例形：
347 iwPick/353 aa03Store/355 双快查）——「新仓JS命中」列系词边界命中线索仅供定位。

| configId | 引用(运行树) | 页面族 | XML | sql 摘要 | popup 列 | 已证腿 | 新仓JS命中线索 |
|---|---|---|---|---|---|---|---|
| aa01 | 1 | xaac | 在 | AA01 t.aaa002 LIKE | 参数名称/说明/代码 | 待运行态 | — |
| ab01 | 1 | azab | 在 | AB01 aab003/aab004 LIKE | 组织机构代码/单位名称 | 待运行态 | approval,audit |
| ab01_1 | 3 | azbc,tdbb,tdbe | 在 | AB01 aab003/aab004 LIKE | 组织机构代码/单位名称 | 待运行态 | approval,audit,hire,hz,imports,insure,jishu,money,query,repo |
| ac01 | 4 | azba,azbb,tdba | 在(重复id①) | AC01 aac003/aac002 LIKE | 公民身份号码/姓名/性别 | 待运行态 | query |
| azaa_ab01 | 2 | azaa,tdaa | 在 | V_AB01 aab004/aab00a LIKE | 年度/季度 | 待运行态 | approval,audit |
| qs_aa03 | 100 | azaa,azab,azad,tdbd,tdca…族 | 在 | AA03 aaa031 LIKE | 险金户头名称/社保账号/公积金账号 | **361-hac 可编辑 NPE** | query,special,tax,tdla |
| region | (JS 2·域外) | — | **无** | — | — | 域外非业务面 | approval |
| sys_org_user_unit | 3 | azaa,azab,azad | 在 | SYS_ORG_USER_UNIT | 用户全名/用户代码 | **363-T1 可编辑 NPE** | — |
| tb90 | 3 | tdaa,tdac,tdbs | 在 | V_AB01_TB90 aab004/atb903 LIKE | 单位名称/代理协议编号/协议类型/协议状态 | **363-T3 可编辑 NPE** | approval,audit,query,salary |
| tb93 | 9 | tdbl,tdbp,tdbt,tdix | 在 | V_AB01_TB90_TB93 aab004/atb931 LIKE(drn=100) | 身份证号/姓名 | 待运行态 | approval,hire,query |
| tc02 | 2 | tdil,tdim | 在 | TC02 aac002/aac003 LIKE | 公民身份号码/姓名/工伤认定日期 | 待运行态 | — |
| tc03 | 1 | tdio | 在 | TC03 aac002/aac003 LIKE | 公民身份号码/姓名/工亡鉴定日期 | 待运行态 | — |
| tc06 | 1 | tdcaw | 在 | TC06 aac002/aac003 LIKE | 身份证号/姓名/异动年月 | 待运行态 | special |
| tc10 | 1 | tdic | 在(重复id③) | TC10 aac002/aac003 LIKE | 身份证号/姓名/单位名称/结算单元名称 | 待运行态 | — |
| tc90 | 4 | tdba,tddab,tddb,tddc | 在 | TC90 aac002/aac003/atc901… LIKE | 身份证号/姓名/是否派遣/派遣单位/合同签订类型/合同状态 | 待运行态 | approval,audit,hz,query,report,salary |
| tc90_2 | 2 | tdcbg,tdiw | 在 | TC90 aac002/aac003 LIKE | 身份证号/姓名/是否派遣/派遣单位/合同签订类型/合同状态 | **361-iw 可编辑 NPE** | approval,audit,change,hire,hz,imports,insure,jishu,money,que |
| tdaa_ab01 | 2 | tdab,tdha | 在 | AB01 ab01.aab004 LIKE | 单位名称/工商登记执照号码 | 待运行态 | approval,audit |
| tdba_ab01 | 15 | azbc,tdba,tdbb,tdbd,tdbe,tdbf,tdbs | 在 | AB01_CHILD aab004 LIKE **+@value** | 年度/季度 | **363-T4 已选锁形** | approval,audit |
| tdba_tb93 | 12 | tdba,tdbp,tdcbi,tdcbm,tdcbs,tdcbt,tddaf,tddd… | 在 | V_AB01_TB90_TB93 aab004/atb931 LIKE(drn=100) | 身份证号/姓名 | 待运行态 | approval,hire,query,special |
| tdbl_tb93 | 2 | tdbs | 在 | TB93 atb931 LIKE **+@value**(drn=80) | 年度/季度 | **363-T2 已选锁形** | approval,hire,query |
| tdbp_tb93 | 6 | tdcc,tdcl,tddae,tddag | 在 | V_AB01_TB90_TB93 atb931 LIKE+aae100='…'(drn=100) | 结算单元名称/结算单元流水号 | 待运行态 | approval,hire,query |
| tdcj_tc90 | 1 | tdbq | 在 | V_TC90 aab004/atb931 LIKE | 年度/季度 | 待运行态 | approval,audit,hz,query,report,salary |
| tddf_aa80 | 1 | tddf | 在 | AA80 aaa801 LIKE | 年度/季度 | 待运行态 | query |
| tddg_tb93 | 1 | tddg | 在 | V_AB01_TB90_TB93 aab004/atb931 LIKE(drn=100) | 身份证号/姓名 | 待运行态 | approval,hire,query |
| tddx_tc90 | 1 | tddx | 在 | V_TC90_DZH aac003/aac002 LIKE | 险金户头名称/社保账号/公积金账号 | 待运行态 | approval,audit,hz,query,report,salary |
| tdil_tc90 | 3 | tdcao,tdil,tdio | 在 | TC90 aac002/aac003/atc901… LIKE | 身份证号/姓名/单位名称 | 待运行态 | approval,audit,hz,query,report,salary |
| v_tc90_tb90_tb93 | 4 | tdbr,tdcaw,tdld,tdls | 在 | V_TC90_TB90_TB93 aac002/aac003 LIKE | 身份证号/姓名/单位名称/结算单元名称 | 待运行态 | special |
| v_tc90_tb90_tb93_1 | 1 | tdic | 在 | V_TC90_TB90_TB93 atc90p='0'… | 身份证号/姓名/单位名称/结算单元名称 | 待运行态 | — |

注：popup 列「年度/季度」系 XML 原文如实转录不解读（361 报表标题月同课）；
tdcj_tc90/tddf_aa80 两节原文即此。

## 六、新侧通路三态初判（静态线索·非终判）

- **组件级＝缺失**：新仓 static/js 无 QuickSearch 通用组件对应（全仓 grep 零命中）。
- **业务面级＝多已通道替换**：qs_aa03（新 query/special/tax/tdla 页 el-dialog 显式检索·
  353 aa03Store 判例）/tc90_2（347 iwPick 12 列白名单判例）/tb90·tb93 族（salary/query
  等页显式检索）/ab01 族（approval audit 等）——具体逐页承载形=挂账波逐件核对非本批范围。
- **替换语义与旧差异**：新承载系可用重建（el-dialog+显式检索键+QueryExecutor），
  非旧 popup 交互复刻＝承载形变申报制（349/353/355 先例形）。

## 七、挂账波候裁输入（declare-only·零处置）

1. 全族死链定谳追认（组件级·六腿闭环）；
2. 挂账处置建议列报（**不径改**）：维持旧运行态死面=严格复刻锚口径下的忠实；
   或按 347 判例形逐页可用重建申报——系用户拍板件；
3. 21 configId 未抽样形制待运行态抽查（如挂账波批准后抽 2-3 代表形补证）；
4. XML 重复 id 三件（ac01/bbca_eb10/tc10）后者覆盖前者＝旧加载语义·如需逐节核对列挂账波。

## 八、取证脚本与盘档

- 脚本：scripts/ddcp363/{qs_census363.py,probe363.py}（只读旧仓+8091 只读实拍）；
- 盘档（work/ddcp363/·gitignore）：qs_census_table.md（脚本生成初稿）/qs_hosts_full.txt
  （186 件全宿主四元组）/363_probe_run2.log（权威 12/12）/363_probe_run1.log（废跑 9/12 留档·
  T2/T4 click 30s 超时=readonly 件 hit-target 课→改双锁腿形）。
