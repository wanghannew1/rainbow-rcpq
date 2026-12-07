# I027-tddg 导入工资信息审核 —— B1 第 8 份全键级对照（8/63）

> 2026-12-07 · rcpq-main。铁律：考据三证合一＋引旧行为必附旧源实文出处＋运行时一证。
> R 真集＝**R057、R058（2 行）**（185 勘正定谳；回执 187 §七预查「4 行」系笔误，188 勘正）。
> R058 落**写表金额状态**域（盘点表 :69 域列）。

## ① 项定位

| 项 | 旧 | 新 |
|---|---|---|
| 菜单 | 人才派遣管理→派遣费用管理→**导入工资信息审核**（菜单按键分析二期/00-总览.md:38 ＃28；02 册菜单清单 :5 序 5） | salary.js ①工资核对段＋③导入工资审核段（`static/js/pages/salary.js`） |
| 页面族 | `pages/td/d/g/`：tddg_cont.jsp(212L)+js(355L)；tddg_dialog_tc93List.jsp(103L)+js(309L)；tddg_dialog_salarydetail.jsp(125L)+js(283L)；DS 14 件 | salary.js check 段 :25-59＋tddg 段 :92-163 |
| 00-总表 | I027 行（弹窗：工资审核 4 键；salary.js:6 码注×82；R057、R058） | ④新系统 04 册链路总览行 2/3/7 |

## ② 旧系统全链

### ②.0 三证合一＋双副本

1. **菜单文档**：菜单按键分析二期/02-派遣费用管理.md §5（:116-131，[实测 3 键]）——主面
   工资信息/导入/提交三键＋弹窗四键表＋PRC_SALARYCOMPUTE_SH 行为＋风险清单三条。
2. **ds.js rowSetName**（14 件实读）：tc93Store_Q／tc93Store_nopass／tc93Store_pass＝
   `TC93`；tc93_bp1Store_no／ok＝`TC93_BP1`；v_ab01_tb90_tb93Store＝`V_AB01_TB90_TB93`；
   tc94Store 八件（bcj/bf/bj/kk/ms/nzj/sj/yf）＝`TC94`（salarydetail 死入口族绑定）。
3. **connect 实挂＋服务端 XML**：
   - 主面 page_init（tddg_cont.js:6-24）5 活 connect：qs_atb931 onSelect→doSelectTb93(:13)／
     onClear→resetForm(:14)；btn_show→doShowTc93(:15)；jsid_imp→doImp(:17)；
     jsid_commit→doCommit(:18)。**:8 jsid_mod doModify 注释态（死键）**。
   - 弹窗 page_init（tddg_dialog_tc93List.js:8-25）4 connect：jsid_pass→doPass(:11)／
     jsid_all→doAllPass(:12)／jsid_close→doClose(:13)／jsid_pass_1→doPass1(:24，
     仅 atc937=='1' display:block :19-23)。**:15 doCheckDeSelect 注释态（死挂）**。
   - salarydetail 弹窗 page_init（:20-66）3 connect：btn_save→doSave(:23)／btn_close→
     doClose(:24)／tabContainer selectChild→tabchanged(:25)——**全族死入口**（唯一入口＝
     主面 doModify 注释态）。
   - 服务端 XML 三件实读（applicationContext-tddg_cont/tddg_dialog_tc93List/
     tddg_dialog_salarydetail.jsp.xml）：tddg_cont＝REQ-tddg_cont-Q（查询 Q）＋
     REQ-tddg_cont-U（保存 M）**双死挂**（活路径零 REQ：查询走 QuickSearch、写库走 proc）；
     tc93List＝REQ-a0dedc425be94196bf1bddfb3d931e22（Q，resetForm 双 store 实挂＝活）＋
     REQ-277e26b7959e497d88cfd2b44f3d8340（M，**死挂**——doPass :283-287 注释残块引用）；
     salarydetail＝REQ-8643ea11082b45b996494bda636aced2（Q）＋REQ-c2b5c56e31944c0fbabf81ff247cfd43
     （M）——**interaction name="tddc_dialog_salarydetail" 复制痕迹登记**（同 tdcbf 的
     tdcap_cont 痕迹款），活 interaction 挂死入口族。
4. **双副本**：`diff -rq pages/td/d/g lemis/pages/td/d/g`＝**IDENTICAL**（exit=0，本批复验）。

### ②.1 主面（tddg_cont.jsp + tddg_cont.js）

- **TitlePane「结算单元信息」**：jsid_form_tb93（binding v_ab01_tb90_tb93Store）＝
  qs_atb931 QuickSearch（configId `tddg_tb93`，弹出 4 列：结算单元名称 atb931/单位名称
  aab004/组别 aab00e/协议类别 atb904，jsp:44）＋12 只读展示件（协议类别 atb904/单位名称
  aab004/单位编号 aab00a/协议三日期 atb905/906/907/是否提前开票 atb934/开票类别 atb935
  multi/险金发放情况 atb90ae/是否代发工资 atb90y/代发情况 atb90aa/工资发放日 atb90ab）。
- **FieldSet「工资次第信息」**：jsid_form（binding tc93Store_Q）＝jsid_atc931 工资所属年月＋
  jsid_atc937 工资发放次数（码表 lemis_codelist_atc937）＋jsid_atc932 社保所属年月＋
  btn_show「工资信息」（jsp:164）。
- **TabContainer 双页签**：tab2「失败数据」jsid_grid_no（tc93_bp1Store_no；fixed 2＝ace10a
  处理标志/ace10b 处理说明＋header 5＝aac003 姓名/aac002 公民身份号码/atc93aa 本次工资总额/
  atc93k 本次年终奖/atc93m 本次经济补偿金；toolbar export=1＋jsid_imp「导入」/jsid_commit
  「提交」双键 jsp:185-190）；tab1「成功数据」jsid_grid（tc93_bp1Store_ok；fixed 2＝
  aac003/aac002＋header 3＝atc93aa/atc93k/atc93m；空 toolbar）。
- **主面活函数**：
  - doSelectTb93（:245-274）：选结算单元→查 v_ab01_tb90_tb93Store→**atb90ae 险金发放规则**
    （01 发上月/02 发当月/03 发下月→jsid_atc932 默认推算 :254-261）＋**atb90aa 代发规则**
    （01 当月发当月/02 当月发上月→jsid_atc931 默认推算 :263-268）。
  - resetForm（:276-298）：jsid_atc937 默认 '1'（:297）。
  - doImp（:26-94）：`new lemis.imp.Import("tc93_bp1")`（:33）上传写 ACE10 暂存→批次→
    **PKG_IMP.PRC_CHECK_TC93** 5 参（ace100/atb930/atc931/atc932/atc937，:42-47）→回调按
    ace10a 双网格分格（:54-81，'3'→成功/'2'等→失败）。
  - doCommit（:96-155）：checkIsHave 实查 TC93_BP1 ace10a='3'（:103，0 行→文案不调过程）→
    **PKG_IMP.PRC_COMMIT_TC93** 8 参（ace100/atc932/atc931/经办五件，:107-115）。
  - doShowTc93（:159-187）：DialogUtil 开 tddg_dialog_tc93List.jsp，dialogData 四参
    （atb930/atc931/atc932/atc937，:173）。
- **主面死函数 4**（零实挂/未引入 ds）：doModify（:302-355，connect :8 注释态；开
  salarydetail 弹窗 16 字段回填+REQ-tddg_cont-U :340）；doPass（:208-222，atc93p 置'0'+
  REQ-tddg_cont-U :214——同名弹窗版为活）；doAllPass（:189-206，doAjax("tddg_tddgAjax") dc
  仅 3 参**无 aaa992**＝02 册风险 3 指认的死入口版）；doQuery（:224-243，条件串引用
  **tc93Store_L——JSP 未引入、全仓无此 ds 文件**）。

### ②.2 弹窗：工资审核（tddg_dialog_tc93List.jsp + js）

- 双页签（jsp:25 TabContainer 450px）：tab1「未审核工资」jsid_grid_1（tc93Store_nopass，
  selection multiple；fixed 2＝aac003/aac002＋header 18 列 atc93aa/x/33/38/34/39/35/a/36/b/
  k/h/l/i/m/j/y/z；toolbar 4 键 jsp:52-59；**foot「审核总金额：getGridSum(atc93aa&TC93&
  tc93Store_nopass)」jsp:60-62**）；tab2「已审核工资」jsid_grid_2（tc93Store_pass；fixed 2＋
  header 19 列含末尾无名空列 jsp:90；空 toolbar；foot 同款 pass 版）。
- 4 键：jsid_all「全部通过」／jsid_pass「审核通过」／jsid_close「关闭」／jsid_pass_1
  「审核通过(不校验最低工资限制)」（仅 atc937='1' 显示）。
- 顶部 ：5 `aaa992 = getValueByHql("select round(aaa992*0.8,2) from AA99 where
  aaa996<="+atc931+" and aaa997>="+atc931+" and aaa991='1'")`——最低工资 80% 阈值（同步
  HQL）。
- doPass1（:27-71）：选中行循环年终奖校验（atc93k>0 且同年其他 TC93 行 sum(atc93k)>0→
  「年终奖一年度只能发放一次!」）→atc930 逗号串→**PKG_工资发放.PRC_TC93_PASS** 7 参
  （atc930 串/atc932/经办五件，:44-52）——**无 80% 前置校验**。
- doPass（:177-291）：选中行>0 门→**atc937=='1' 时先对 tc93Store_nopass 全部行（非仅选中
  行）做 80% 计数**（事假空/0 且工资总额<阈值→count++，:180-193）→count>0→showMsg
  「工资总额不能小于最低工资的80%!」阻断（:194-197）→年终奖校验→atc930 串→同
  PRC_TC93_PASS 7 参。**:283-287＝REQ-277e26b7 save 注释残块**（旧通路遗迹）。
  【188 批考据注】02 册 §5 称 jsid_pass 与 jsid_pass_1「标签差异在代码层不存在（最低工资
  拦截本来就只在前端 doAllPass 与 PRC_COMMIT_TC93）」——**漏计本函数 :180-197 的 80% 前置
  showMsg 阻断**（且计数面为全行非选中行）；两键差异＝JS 前置校验有/无，proc 层同参同过程
  （该半句正确）。rainbowpq 只读，勘误申报候裁。
- doAllPass（:91-175）：tc93Store_nopass 行数>0 门→atc937=='1' 时 80% 计数>0→confirm
  「工资总额小于最低工资标准80%的人员将被跳过,确认审核通过？」→**doAjax("tddg_tddgAjax",
  dc 五参 atb930/atc931/atc932/atc937/aaa992**，:119-124)；count=0 或 atc937!='1'（仅年终奖
  校验）→直调。空→「无可操作数据!」。
- doClose（:293-295）；resetForm（:297-309）：nopass 条件 `atc93p='1' and atc937/atc931/
  atc932/atb930`＋pass 条件 `atc93p='0' and …` 同 REQ-a0dedc42 双 query→双网格绑定。

### ②.3 tddgAjax.java（88 行，CFR 反编译痕迹）＝「全部通过」服务端

- doAjax（:38-86）：取 dc 五参→HQL `from TC93 where atc93p='1' and atc937=? and atc931=?
  and atb930=?`（:49——**无 atc932 条件**，比弹窗查询少一件）→逐行：
  atc937='1' 且（事假 atc93l 空/0）且 `atc93aa >= aaa992`→调**顶层过程
  PRC_SALARYCOMPUTE_SH** 9 参；atc937='1' 且事假非空→无条件调；atc937!='1'→无条件调。
  即**低于 80% 阈值的行静默跳过**（不调过程＝不审核），与前端 confirm「将被跳过」闭合。
- **旧真 bug 在册**（02 册风险 1＋实文亲读）：:41 `new SysUserInfo()` 空对象（非会话用户）
  →:62/:68/:74 三处 `String.valueOf(user.getAae011())` 等＝**文本 'null' 落 TC93.AAE211/
  217/219/220/222**。异常→LemisException -30032。

### ②.4 salarydetail 弹窗（死入口族）

- tddg_dialog_salarydetail.jsp(125L)+js(283L)：8 页签 8 grid（tab_grid_1..8）绑 tc94Store
  八件（aaa901='1'..'8'＝应发 yf/扣款 kk/补发 bf/密补 ms/年终奖 nzj/事假 sj/补偿金 bcj/
  病假 bj），同 REQ-8643ea11 条件 `atc930=? and aaa901=?`；doSave＝REQ-c2b5c56e
  saveWithOther 七 ds（:155-162）；returnValue 拼 str1..8＋getCountByHql sum 回传 16 字段
  （:164-259）；doClose isModified confirm「页面数据有更改，是否确认关闭页面。」——
  **唯一入口＝主面 doModify（注释态）→全族死件**。

### ②.5 旧 proc 面实文（铁律 1：PKG_IMP／PKG_工资发放均生产 INVALID 包——移植双轨证据在案）

- **PKG_IMP.PRC_CHECK_TC93**（work/pkg_imp.sql :5579-5699，7 形参）：TC93_BP1
  (ACE10A IS NULL+ACE100=批次) 循环→①TC93 六键匹配（ATB930+ATC937+ATC931+ATC932+AAC002+
  AAC003）NO_DATA_FOUND→'2'「无对应工资信息|」→②R.ATC93P='0'→'2'「工资信息不需要审核」
  →③三金额对照：工资总额（系统 NULL 或 ≠导入→「【本次工资总额】不一致,系统金额为【N】|」；
  TO_NUMBER 失败→「格式不正确|」后继续判系统≠0 **可追加双消息**）、年终奖（NVL 对照＋
  跨行年度重复 SUM→「该年度年终奖已经发放过一次，无法继续发放」）、经济补偿金（同款）→
  通过 '3'＋回写 ATC930／失败 '2'＋V_MSG。OTHERS→-1「工资核对信息导入出错，错误信息：…请
  将错误信息发给维护工程师」。
- **PKG_IMP.PRC_COMMIT_TC93**（:5701-5789，10 形参）：AA99 阈值 ROUND(AAA992*0.8,2)
  （NDF→0）→'3' 行循环：atc937='1' 且阈值>0 且事假=0 且导入额<阈值→RAISE→行 '0'
  「工资核对正确,但是工资总额小于最低工资的80%」；否则 **PRC_SALARYCOMPUTE_SH**（命名参
  9+2）→APCODE≠1 行 '0'+errmsg **继续循环**；＝1→`UPDATE TC93 SET ATC93P='0' WHERE
  ATC930`＋行 '1'。OTHERS→-1「工资核对信息提交出错…」。
- **PRC_SALARYCOMPUTE_SH**（顶层过程，work/proc_salarycompute_sh.sql）：**块注释
  :33 `/*`→:173 `*/`＝AC10 生成主体＋补当月 UPDATE AC10＋PKG_RCPQ_HM.PRC_UPDATE_TC93_AC10
  调用整块注释禁用**（02 册所述 INSERT AC10 ATC9T4='3'/AAC109='10' 行为对应注释态死码；
  分段摘录注释符切窗外易误判，grep 注释对方醒——TdWageCases「空壳第七例同族」考据注记
  正确）；活代码＝TC93/TC90 SELECT 必存（NDF 抛外层）＋尾段 `UPDATE TC93 SET
  ATC93P='0',AAE211/217/219/220/222=经办,AAE236=SYSDATE WHERE AAE001=? AND ATB930=?`
  （:177-183，**按月+结算单元整批翻转**＝单人审核刷全批经办字段，02 册风险 2）。
  OTHERS→-1「结算工资信息出错…」。
- **PKG_工资发放.PRC_TC93_PASS**（reader_corpus.txt=PACKAGE_BODY 抽取 :109188-109225，
  9 形参）：REGEXP_SUBSTR 拆 atc930 逗号串→逐 token `SELECT ATC900,ATC937 FROM TC93 WHERE
  ATC930=?`（NDF 直抛）→PRC_SALARYCOMPUTE_SH 命名参 9+2——**服务端裸无 80% 门**
  （门在 JS doPass 层／PRC_COMMIT_TC93 层，此为「不校验」两键并存的根因）。

## ③ 新系统全链

### ③.1 salary.js 双通路

- **①工资核对段（:25-59，旧 tddg 主面通路的结构性吸收）**：/wb/salary-setup 编制 TC93
  当月行（会话经办 aae011 随登录，桥单 133 T3）→`api.proc("PKG_IMP.PRC_CHECK_TC93",
  {ace100,atb930,atc931,atc932,atc937:"1"})`（:43-44）→/batch/:ace100 查批次行（:45-46）
  →拒绝行提示/通过→`api.proc("PKG_IMP.PRC_COMMIT_TC93",{ace100,atc932,atc931,…operAae})`
  （:52-53，operAae＝会话经办五件）。**无 Excel 腿＝手工造批次**（04 册发现 4 通道差异，
  R057 判「一致（通道差异，发现 4）」在案）。
- **③导入工资审核段（:92-163，标签名即「导入工资审核 (tddg)」）**：模板下载
  tddgTemplate（:95-107，/import/sys/tc95_bp/template，53 列）→上传 tddgUpload
  （:108-124，/import/sys/tc95_bp→批次）→提交 tddgCommit（:125-137，PRC_工资导入提交
  ace100/atb930/aae002/atc937/aae011＝旧 tddd_dialog_imp 通路）→网格 tddgLoad（:138-148，
  **复用 REQ-tddd_dialog_compute-tc93Store-Q** 条件 atb930/atc931/atc937，分页）→
  **审核通过单键 tddgPass（:149-163）**：勾选行 atc930 串→confirm「审核通过 N 行
  (TC93_PASS, atc93p 审计七列面)」→`PKG_工资发放.PRC_TC93_PASS` **3 参**
  （atc930 串/atc932/aae011——aae017/019/020/022 未传，后端会话侧补齐面待验收）。

### ③.2 proc 面逐段对照表（旧源=work/pkg_imp.sql＋work/proc_salarycompute_sh.sql＋reader_corpus:109188；新=TdbpImportCases.kt/TdWageCases.kt）

| # | 行为 | 旧[旧·代码] | 新[新·代码] | 判定 |
|---|---|---|---|---|
| 1 | 批次行选取 | TC93_BP1 ACE10A IS NULL AND ACE100=批次（pkg_imp:5590-5592） | 同（Tdbp:2472） | 一致 |
| 2 | TC93 匹配键 | ATB930+ATC937+ATC931+ATC932+AAC002+AAC003 六件（:5596-5603） | 同六件（:2477-2479） | 一致 |
| 3 | 无对应工资信息 | NO_DATA_FOUND→'2'「无对应工资信息\|」（:5604-5607） | tc93==null→同文案（:2481-2482） | 一致 |
| 4 | 免审行 | R.ATC93P='0'→'2'「工资信息不需要审核」（:5609-5612） | 同（:2483-2487） | 一致 |
| 5 | 工资总额对照 | 系统 NULL/≠→「【本次工资总额】不一致,系统金额为【N】\|」；TO_NUMBER 失败→「格式不正确\|」**后继续判系统≠0 可追加双消息**（:5614-5631） | parse 败→仅「格式不正确\|」短路；数值面同（:2489-2497，注释自证原判据） | 一致（ace10b 拼接面：格式错行旧可能双消息/新单消息——拦截判定同 '2'，如实登记） |
| 6 | 年终奖对照 | NVL(系统,0)≠导入→「【本次年终奖】不一致,系统年终奖为【N】\|」（:5633-5648） | 同+COALESCE（:2501-2506） | 一致 |
| 7 | 年终奖年度一次 | SUM(本年他行)>0 且本条>0→「该年度年终奖已经发放过一次，无法继续发放」（:5650-5657） | 同 SUM+substring(aae001,1,4)（:2507-2514） | 一致 |
| 8 | 经济补偿金对照 | NVL≠导入→「【本次经济补偿金】不一致…\|」（:5659-5671） | 同（:2515-2521） | 一致 |
| 9 | 通过回写 | '3'＋ATC930=R.ATC930（:5672-5676） | 同（:2522-2524） | 一致 |
| 10 | CHECK 全局 OTHERS | -1「工资核对信息导入出错…维护工程师」（:5692-5697） | 行内 RuleException 处理，返回恒 1（无全局兜底文案路径） | 等价（防御面：正常路径不可达，如实登记） |
| 11 | AA99 阈值 | ROUND(AAA992*0.8,2) WHERE aaa996<=/aaa997>=/aaa991='1'；NDF→0（:5712-5721） | 同 catch→0（:2556-2564） | 一致 |
| 12 | 提交批选取 | ACE10A='3' AND ACE100=（:5723-5725） | 同（:2565-2567） | 一致 |
| 13 | 80% 门 | atc937='1' 且阈值>0 且事假=0 且导入额<阈值→RAISE（:5733-5750） | 同门（compareTo 铁律 3 注记在码 ：2579）→RuleException→'0' 同文案（:2586-2588） | 一致 |
| 14 | SALARYCOMPUTE 活体面 | TC93/TC90 必存＋整批 `UPDATE TC93 SET ATC93P='0'+五件 WHERE AAE001+ATB930`（sh:33-173 注释块外 ：177-183） | 同（Tdbp:2531-2545 内联/TdWage:141-156，「空壳第七例」考据注记在码）；AC10 段两版均未实现＝忠实（旧即注释态） | 一致 |
| 15 | SALARYCOMPUTE 失败路径 | 自身 OTHERS→AP=-1→COMMIT 行 '0'+errmsg **继续循环**＋整体返回 -1（:5764-5767） | AbortException→**首败整批 return -1**「工资核对信息提交出错，错误信息：结算工资信息出错…」（:2592-2595，两层文案拼接忠实） | 有意差异（防御路径：TC93/TC90 缺行才触发，正常数据不可达；旧续行/新终止） |
| 16 | 成功回写 | UPDATE TC93 SET ATC93P='0' WHERE ATC930＋行 '1'（:5768-5770） | 同两笔（:2584-2585） | 一致 |
| 17 | TC93_PASS 本体 | 拆串→逐 token SELECT＋SALARYCOMPUTE_SH（corpus:109188-109225，9 形参，服务端无 80% 门） | tc93Pass 同构 3 参面（经办四件后端会话/默认面），salaryComputeSh 同 :141-156；NDF→-1 注记（TdWage:153-179） | 一致（参数面收窄＝前端仅传 3 参，见 ⑤） |

铁律 1 备案：PKG_IMP／PKG_工资发放生产 INVALID 在册；运行时证据双轨＝e2e_business.py
步 6/7 实弹（:151/:158，CHECK→ace10a='3'／COMMIT→atc93p='0'+行 '1'）＋本批旧源实文复读
（pkg_imp.sql :5579-5789＋sh 全文＋corpus :109188）；UI 级候隔离月（⑤）。

### ③.9 按键对应关系表（六类封闭枚举＋双向闭合）

**旧键面**：主面 3 键＋QuickSearch 1＋双网格双页签＋foot 0（主面无 foot）｜弹窗 4 键＋
双页签双网格＋foot 2＋条件显隐逻辑 1｜死入口族（salarydetail 2 键+8 grid＋主面死函数 4＋
doCheckDeSelect 1＋死挂 REQ 3）。

| 类 | # | 旧件 | 新件 | 判据 |
|---|---|---|---|---|
| ①直映 | P1 | jsid_commit「提交」→PRC_COMMIT_TC93 8 参 | salary.js:52-53 同 proc 同参面（operAae 五件+ace100/atc932/atc931） | 同过程同参＝直映 |
| ②通路替换 | P2 | jsid_imp「导入」（Import("tc93_bp1") Excel 两段式第一段） | ①check 段手工造批次（无 Excel 腿，发现 4 在册）＋③标签 tc95_bp 上传 | 核对能力保留、Excel 腿通道差异已备案 |
| ② | P3 | btn_show「工资信息」（开弹窗双页签审核） | ③标签网格内嵌（无弹窗） | 弹窗→页签 |
| ② | P4 | 弹窗双页签（未审核 atc93p='1'/已审核 atc93p='0' 分视图） | ③网格单视图（REQ-tddd_dialog_compute-tc93Store-Q 条件 **无 atc93p**＝待审/已审混排） | 视图合并，行为差注记＝分审视图消失（候 (b) 备案） |
| ② | P5 | qs_atb931 QuickSearch＋12 只读展示件＋doSelectTb93 发放规则推算 | ③标签结算单元下拉（settle-units 端点）＋atc931/atc937 手输 | 选择件通路替换；发放规则自动推算未随（见 ④) |
| ② | P6 | jsid_all「全部通过」（tddgAjax 整批，低 80% 静默跳过＋经办 'null' bug） | 勾选全选＋tddgPass 单键（PRC_TC93_PASS 无门） | 整批一键→多选通路等价；跳过语义不随＋'null' bug 不继承＝有意差异（随 04:36 口径） |
| ③合并 | P7 | jsid_pass「审核通过」（80% 前置 showMsg 阻断）＋jsid_pass_1「不校验最低工资限制」（无前置） | tddgPass 单键（无 80% JS 校验，confirm 面仅行数） | 双键并单键（04:36 验收口径）；语义并入 pass_1 侧 |
| ③ | P8 | jsid_close「关闭」（弹窗 close） | 结构性吸收（页签内嵌无弹窗即无关闭键） | 非缺陷 |
| ④旧有新无 | P9 | tc93_bp1 Excel 导入腿（Import 控件上传+模板） | 无（手工造批次） | **已备案**（04 册发现 4 通道差异，R057 判定内）；(b) |
| ④ | P10 | 弹窗 foot「审核总金额：getGridSum(atc93aa…)」×2 | 无汇总行 | **小件缺口申报**：(a) 修正波候选（网格 footer 汇总） |
| ④ | P11 | atb90ae/atb90aa 发放规则自动推算 atc932/atc931 默认（doSelectTb93） | 手输年月 | 小件缺口申报：(b) 备案（工作台手输形态） |
| ⑤新有旧无 | P12 | — | tddgTemplate 模板下载键（tc95_bp 53 列） | 工作台化增强备案 |
| ⑤ | P13 | — | tddgPass confirm 二次确认 | 同上 |
| ⑤ | P14 | — | 网格分页（page/pageSize）＋会话经办（oper.aae011 vs 旧 getUserInfo/空对象） | 同上 |
| ⑥旧死新无 | P15 | salarydetail 弹窗全族（2 键+8 grid+saveWithOther+16 字段回传） | 无 | (c) 结案（入口 doModify 注释态） |
| ⑥ | P16 | 主面死函数 4（doModify/doPass/doAllPass/doQuery——后者引用未引入 tc93Store_L） | 无 | (c) 结案 |
| ⑥ | P17 | doCheckDeSelect（弹窗 connect :15 注释态 80% deselect 拦截） | 无 | (c) 结案 |
| ⑥ | P18 | 死挂 REQ 3（REQ-tddg_cont-Q/U＋REQ-277e26b7——doPass 注释残块 :283-287） | 无 | (c) 结案 |

**双向闭合自查**：旧键面逐件（主面 3＋qs 1＋弹窗 4＋foot 2＋死族）恰一次认领，无重复
（P9/P10/P11 三项 ④ 与 ② 项不重叠：P9 导入腿/P2 核对能力分立）；新侧 salary.js tddg 域件
逐件（tddgTemplate/tddgUpload/tddgCommit/tddgLoad/tddgPass＋check 段 setup/check/commit）
恰一次认领；①check 段归 I027（本批）、②结算段归 I028（边界注明）、tc95_bp 一段式 proc
归 I028 ④ 行 6（04 册）——③标签兼跨两域，边界在 04 册行 6 已判「一致（怪癖忠实）」，
本批认领其 UI 键面。无 I141/I148 等他域越界。

## ④ 判定（六句）

1. 三证齐（菜单文档 02 册 §5＋DS 14 件 rowSetName＋connect/服务端 XML 实读），双副本
   IDENTICAL。
2. R057（导入+校验）＝新 check 步骤②同 proc 一致（通道差异发现 4 在册）；R058（提交
   80% 门+审核七列）＝新 check 步骤③同 proc 一致（对照表 #11-#16）。
3. 弹窗审核域＝双键并单键（04:36 在案）；「全部通过」＝多选通路等价＋两处旧 bug/跳过
   语义不继承（有意差异随口径）。
4. ④ 真缺口 3 件：P9 已备案（发现 4）＋P10 汇总行（新申报 (a)）＋P11 规则推算（新申报
   (b)）；⑤ 增强 3 件备案。
5. ⑥ 死件 4 组全 (c) 结案（salarydetail 族/主面死函数 4/doCheckDeSelect/死挂 REQ 3）。
6. tddgAjax 经办 'null' 文本落库旧 bug（02 册风险 1）不继承＝新侧会话经办（有意差异）。

## ⑤ 隔离月实测建议

- 主面导入→提交全链 UI 级（需 tc93_bp1 Excel 腿或手工造批次＋真待审 TC93 行）。
- 弹窗审核三键＋80% 拦截文案（「工资总额不能小于最低工资的80%!」/confirm「将被跳过」/
  年终奖「一年度只能发放一次!」）——真数据＋真过去月。
- 整批翻转副作用观测：单人审核后同 AAE001+ATB930 批次他人 AAE21x 一并刷新（旧风险 2，
  新侧同构保留）。

## ⑥ 人工复测单

1. 新侧 salary 页①check 全链：选择合同→编制→核对→提交（80% 门文案+atc93p='0'）。
2. 新侧③标签：模板下载→上传→导入提交→网格→勾选→审核通过（confirm 行数+PRC_TC93_PASS）。
3. 旧侧弹窗四键行为照旧（不改）。

## ⑦ R 核销（盘点表＋册文亲读行核，未引 rn）

| R | 盘点表锚 | 04 册锚 | 亲读结果 |
|---|---|---|---|
| R057 | 一致行复核盘点表.md:68（工资域(04) :31「一致（通道差异，发现 4）」导入+校验｜结合部） | 04-工资域链.md:31 行 2 | 一致成立：旧 doImp Import("tc93_bp1")→PRC_CHECK_TC93（pkg_imp:5579 实文）↔新 salary.js:43-44 同 proc；通道差异＝Excel 腿（发现 4 在册） |
| R058 | 盘点表:69（:32「一致」提交 80% 门＋审核七列｜**写表金额状态**） | 04:32 行 3 | 一致成立：旧 doCommit→PRC_COMMIT_TC93（:5701 实文）↔新 salary.js:52-53；80% 门/整批翻转/批次四态全对照（#11-#16） |

**勘误四申报**（候裁随动，不动他行）：
1. **回执 187 §七「next＝tddg（4 行）」系笔误**→实查 I027 R 真集＝R057、R058（2 行）；
   187 §三同句「派遣单位月费用」应属 I028 表述串扰，tddg 菜单名＝导入工资信息审核。
2. **02-派遣费用管理.md §5 三处**：a) 「jsid_pass 与 jsid_pass_1 标签差异在代码层不存在」
   漏计 doPass :180-197 前置 80% showMsg 阻断（且计数面＝tc93Store_nopass 全行非选中行）；
   b) 弹窗小节行号系统性漂移（doPass js:30-70/doPass1 js:215-290/doAllPass js:110-160 vs
   现行实文 :177-291/:27-71/:91-175，内容判定不受影响）；c) PRC_SALARYCOMPUTE_SH 所述
   INSERT AC10 段（ATC9T4='3'/AAC109='10'）系 dump :33-:173 块注释死码，未标注释态
   （002 册写作时点 vs 182 时变快照课，候指导方定夺）。
3. **00b-新系统菜单索引.md:132 I027 行 R 列**仍列「R056、R057、R058、R059、R162」——
   185 勘正后权威＝00-总表 I027 行 2 行（R057、R058），00b 行未同步。
4. （随带备案落地见 §八）187 §四 R263/R266 行号引漂自勘。

## ⑧ 运行时一证（8091 只读活探针）

- probe_tddg_live.py：主面 3/3 键标签实读（工资信息/导入/提交）＋qs_atb931 活＋双页签
  「失败数据/成功数据」＋条件件 14 标签实读（结算单元名称/协议类别/单位名称/单位编号/
  协议签订/开始/终止日期/是否提前开票/开票类别/险金发放情况/是否代发工资/代发情况/
  工资发放日/工资所属年月/工资发放次数/社保所属年月）；弹窗 DialogUtil 直开（同形状
  doShowTc93 :159-187，dialogData 四参，只读）→独立 iframe 定位→4/4 键标签实读
  （审核通过/审核通过(不校验最低工资限制)/全部通过/关闭）＋双页签「未审核工资/已审核
  工资」。产物 work/tddg_live_probe.json＋tddg_live.png＋tddg_dlg_live.png。
- console 12 条全环境噪音归因：2×unload-policy（headless 告警）＋10×码表 500——**POST
  重放钉死**（dojo.xhrPost 形状，GET 探 200 系伪象）：lemis_codelist_atc937/ace10a/
  atb904/aac003 均 500（连基础码表 aac003 也 500＝本地重放 Tomcat 码表服务整族缺数据，
  环境常态非页面缺陷；187 批口径复验一致）。
- 探针技法：弹窗独立 iframe（pg.frames 按 URL 定位，tdly/tdcbf 同款）。
