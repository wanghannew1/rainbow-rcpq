/* 异动申请工作台(员工异动/补退费管理族 8 标签, 桥单 20261201-077 B7-4):
   七险种报增/报减申请页(五险一金 tdca 社保增/tdcb 社保减/tdcaf 市医保减/tdcag 公积金减/
   tdcax 省医保增/tdcbe 省医保减/tdcbo 省工伤减)+参保异议查询(tdcan)。
   通道(零新增后端): 生成名单=PKG_保险人员增减.PRC_五险种人员增减(flag 1 增/3 减——
   旧 tdcb_cont.js:306/tdcaf:252/tdcag:252/tdcbe:255/tdcbo:255 第三参 '3' 逐字, 单405;
   bc63 后端 e2e 五险种全绿); 报增员工=PRC_四险种报增员工; 网格=QueryExecutor
   (tc90Store/tc9wStore_grid 显式 store 兜底)。
   需后端清单(随回执单列, 键渲染+tip): 三险种增减确认/过月/过月撤销 9 proc
   (社保/医保/公积金 × 3)——确认可报盘的 COM_TC9W 在册但与确认键配套, 一并 tip 待核发。
   批C 乙二波(2026-12-18·回执 486): ax 生成工资表接线=TdcahGzbProc 在册(49fb702 W2 省医保链
   已移植·TC9W_BP07 重建)——486 签收全格追认。af 撤销过月曾落真键忠实报错腿(TdInsGycxProc),
   487 整改(f9 八裁②)UI 真键撤下归占位族=旧自隐键(tdcaf_cont.js :40 display:none+8091 完整树
   运行态 none 双证)运行态不可达; 后端 TdInsGycxProc 零回撤维持(数据面通道活·伺服 ay tdcad
   候其波次)。
   批C 乙三波(2026-12-18·回执 491): af 保存=interaction REQ-tdcaf_cont-tc9w1Store-Commit
   (LemisBusinessMgrPoJo.update·xml 实锚·名单表单选承载=旧 grid_1 selectType single 同义);
   ax 跨年补缴名单=el-dialog(append-to-body)承载旧 tdcax_dialog_knbj.jsp→REQ-51f80b91 查
   TC08(GET 纯读实弹)·主窗 onComplete queryTc93()=跨页死引用→关闭零动作等义申报; ax 转入=
   TC90.atc90pa 清空链(REQ-tdcax_cont-tc9w2Store-Q/Commit 挂 tc90Store 按 store 元数据)·
   旧异步循环外立即弹时序缺陷照录→新=完成后一次刷新(有意差异申报)——三键写腿探针不实弹
   (禁写恒行·门支+渲染+GET 纯读实弹)。
   甄别归档(075 先例三分类): 回盘三页(ah 省医保/aj 公积金/bp 省工伤)=hz.js 六险种回盘已接;
   月垫付(tdce)=yue.js 已接; 参保地变更(tdcbg)=insure.js W6 已接; 平均工资(tdcao)=
   salary.js tdix 已接(075); 合同报备(tdcaa)=hz.js M5 报备面; 意外险维护(tdcbh)=
   哈希码 update-only, 查询腿待核(tip)。
   桥单 20261204-107 返工(2026-12-04): aaa020 参保区划原取 aae022.slice(0,8) 系重写自创
   (旧 tdca_cont.js resetForm 硬编码 12 位 '220100000000' 默认+表单可选, .60 过程
   AAA100=PRM_AAA020 精确等值)——改表单属地下拉(/wb/districts)+12 位默认, 路 A 恢复可用。
   同波核查: 市医保/省医保/省工伤 人员增减 过程取参 aaa110(TdIns*ZjProc), 旧页面同样传
   表单属地(tdcax 默认省直 229900000000)——KINDS 按 proc 配 param 名(aaa020/aaa110),
   页签切换随旧页面默认翻长春/省直(用户自选优先)。 */
(() => {
  const { reactive, onMounted, watch } = Vue;
  const { api } = WB;
  const { ElMessage, ElMessageBox } = ElementPlus;
  const ZR = "PKG_保险人员增减.";

  /* 单468 批3(2026-12-19·census report 面 12 行缺翻译·f9 四裁准=可翻 10+候裁不改码 2):
     REPORT_CODEFMT 字段→AA10 类目注册表+loadReportCodes 拉取登记 WB.codeFmt
     (special.js SPECIAL_CODEFMT 批1/emplq.js EMPLQ_CODEFMT 批2 同形)。旧锚 JSP cell
     renderType codelist lemis_codelist_* 亲读 2026-12-19: atc9w2(申报状态) tdca:114/
     tdcaf:103/tdcb:110/tdcbe:102/tdcbo:106; atc9w8(审核状态) tdcaf:93/tdcb:176/tdcbe:93/
     tdcbo:97; atc9w1(参保状态·yy 面) tdcan:96。PG+Oracle 备份库 aa10 双侧实拍逐类全同
     (ATC9W1 3=1 新参保/2 续保/3 停保·ATC9W2 2=0 未申报/1 已申报·ATC9W8 4=1 暂存/
     2 提交审核/3 审核通过（生效）/4 结果提交前台·零数据侧缺口)。候裁不改码两行(f9 裁②③
     照准): ax|aac002=旧 tdcax_cont.jsp:98 renderType="aac002" 挂 lemis_codelist_abp001
     =旧侧元数据错配(身份证列挂合同形态 4 码·ID 恒 miss→旧运行态=raw 直显·接线=虚翻·
     ABP001 不进 /codes 白名单·#1 tc90 网格/knbj 弹窗零触碰); b|aae002=AAE002 码表双侧
     零行(codelist 亦空旧渲染=raw=与旧一致·333 tdlz/:507/批2 tddy 先例同判)。消费=七面
     主名单网格 #0(colShow 共享 v-for)+yy 参保异议网格 :formatter="fmtCol" 统一收割
     (批1/批2 同法); 未登记字段原值直显零触碰。 */
  const REPORT_CODEFMT = {
    atc9w1: "ATC9W1", atc9w2: "ATC9W2", atc9w8: "ATC9W8",
  };
  const RCMAPS = {};
  for (const f in REPORT_CODEFMT) RCMAPS[f] = reactive({});
  async function loadReportCodes() { // AA10 正本拉取(逐族成功才覆写·失败保原码直显不白屏)
    const _maps = RCMAPS; for (const f in _maps) WB.codeFmt[f] = _maps[f]; // 先注册后填(批8 同族刀·513 候勘件裁决扩围六站): 首渲读 reactive proxy 建 get 依赖, 键填触发重渲自动翻——尾行注册形=自动载入早于拉取完成即 raw 定格(批7 r6 课)
    const cats = [...new Set(Object.values(REPORT_CODEFMT))];
    for (const cat of cats) {
      try {
        const rows = await api.wb("/codes?category=" + encodeURIComponent(cat));
        if (!rows || !rows.length) continue;
        for (const r of rows)
          for (const f in REPORT_CODEFMT)
            if (REPORT_CODEFMT[f] === cat) RCMAPS[f][String(r.aaa102)] = r.aaa103;
      } catch (e) { /* 拉取失败: 原码直显 */ }
    }
  }

  const KINDS = [
    { key: "a", label: "社保报增", page: "五险一金 tdca_cont", flag: "1", param: "aaa020",
      gen: "PRC_社保人员增减", emp: "PRC_社保报增员工", clr: true, // clr=批C 甲腿 18 tdca 清空条件/重置两键(旧锚 tdca_cont.jsp:103/:184)
      // 单547 T6 tdca 报增七键(回执 605·旧锚 tdca_cont.jsp:138/:139/:143/:144/:146/:147/:148):
      // axcb=导出新参保(#1 模板承载)/xxb=导出续保(#2 specialExport2→exportCsv 等义·af/be
      // 先例回执 486)/zysb=增员申报表(#3 M22 转译 d5506e60)/xzzp=新系统增员报盘(#4 同 #2 形)/
      // ado=已申报+aundo=未申报(#5/#6 两枚状态写 atc9w2 翻转·REQ-f9192e41 多行 interaction)/
      // knbja=跨年补缴名单(#7 弹窗 REQ-e6dbc1dc aaa000='1')。
      // 单551 T10 C15: doina=转入(旧 jsid_in→tdca_cont.jsp:212→tdca_cont.js:51 connect
      // doIn :580-617 活态·REQ-f9192e418a4e4b85978d45b03f3685a7 name=提交到审核 M update
      // registry stores tc90Store+tc9wStore_grid 双归=与 doconfirm 同 REQ 异 store 复用怪形
      // 如实注)。同页零碰: jsid_modify/:141/:142 隐藏三键+btn_gycx(:145 过月撤销·:37 connect
      // 活线但票外=勿自扩)+jsid_commit(jsid_commit→doCommit :26 票外)。
      axcb: true, xxb: true, zysb: true, xzzp: true, ado: true, aundo: true, knbja: true,
      doina: true },
    { key: "b", label: "社保报减", page: "五险一金 tdcb_cont", flag: "3", param: "aaa020",
      gen: "PRC_社保人员增减", emp: null,
      // 单548 T7 tdcb 报减七键(回执 606·旧锚 tdcb_cont.jsp:100/:119/:122/:123/:125/:126/:171
      // 行号重拍全合): clr=清空条件(#1 doReset :372-391 户头清+名单网格清)+重置(#7 resetForm1
      // :111-115·tab2 历史异议信息页签活键双证=静态 jsp:132 无隐藏+js:39 connect+:42-45 隐表
      // (jsid_import/btn_gycx/btn_gy/jsid_commit 四件)不含 btn_reset1+8091 运行态
      // probe548_tab2 点 tab2 vis 翻转 5/5)/mgexp=导出(#2 doExport :153-170 社保报减人员名册
      // 6 列)/bjysb=减员申报表(#3 doPrint :171-183 M22 转译 c1bd90e4)/bexp2=新系统减员报盘
      // (#4 doExport2 :202-220 exportCsv 6 列)/ado+aundo=已申报/未申报(#5/#6 两枚状态写
      // atc9w2 翻转·REQ-49dcd4f738dd4d7a95017fa2ac69856d 勿从 tdca REQ-f9192e41 类推=票面令
      // ·xml 实锚 applicationContext-tdcb_cont.jsp.xml name=提交审核 type=M)。同页不碰:
      // jsid_create(:98)/btn_query(:99)=既有键零碰·jsid_import(:120)/jsid_commit(:121)/
      // btn_gycx(:124)=T8/T10 另批零碰·btn_gy(:191 tab2 过月)=js:44 display:none 自隐键零碰·
      // doExport1(:184-201)connect 已注释(js:19)=死函数不搬·tab2 历史异议信息面(查询 :170/
      // 网格 :174/过月 :191)未建零碰——票文边界勿自扩。
      clr: true, mgexp: true, bjysb: true, bexp2: true, ado: true, aundo: true },
    // 批C 乙一波(2026-12-18 观察席放行 19 键第一波=模板同形 10): af/ax/be 三叶扩——
    // clr=清空条件/重置两键(旧锚 af jsp:88/:160·ax jsp:92/:168·be jsp:88/:156);
    // q/store=名单表分立承载(铁证: PRC_市医保人员增减写 TC9W1·PRC_省医保写 TC9W2,
    // TdInsuranceStaffCases.kt:589/:797+旧 doQuery store——loadGrid 统一查 tc9w 系查错表
    // =现役缺陷随批修·loadGrid/expGrid 按 K.q/K.store 分面);
    // mgexp=「导出」键(旧 specialExport2 6 列名册·af tdcaf_cont.js:149/be tdcbe_cont.js:148);
    // gridexp=「网格导出」键(旧 toolbar export="1"·af jsp:107/ax jsp:188·be 旧无此键)。
    { key: "af", label: "市医保报减", page: "派遣市医保 tdcaf_cont", flag: "3", param: "aaa110",
      gen: "PRC_市医保人员增减", emp: null, clr: true,
      // 批C 乙二波曾落 revoke=撤销过月真键; 487 整改(f9 八裁②)撤下归占位族——旧 btn_gycx
      // (tdcaf_cont.jsp:112 doRevoke :86-113)=自隐键(tdcaf_cont.js :40 display:none+8091
      // 完整树运行态 none 双证·官方册 23 册 :44【缺键】与同册 ⑥#3 自隐判自相矛盾以 ⑥#3
      // 为准)运行态不可达·观察非缺陷照录。后端忠实报错腿 TdInsGycxProc 零回撤维持(数据面
      // 通道活·azaa 判例·伺服 ay tdcad 活键候其波次)。
      // 批C 乙三波: save=保存键(旧 btn_save→tdcaf_cont.jsp:114 doSave :278-289)——interaction
      // 腿 REQ-tdcaf_cont-tc9w1Store-Commit(LemisBusinessMgrPoJo.update·xml 实锚·registry
      // 在册 method=update)。名单表行选(单选·与旧 grid_1 selectType single 同义)=本键承载
      // (487 撤下的形同源·归属改保存键·487 签收态不破=撤销过月无行选维持)。
      // 单492 四键波: jy=导出减员(jsid_jy→jsp:113→doJy :293-316 模板承载·doJy 与 af 叶旧
      // doExport(specialExport2 mgexp 键)同名 doExport 异质分立)/jybg=减员表格(jsid_jybg→
      // jsp:115→doPrint :351-375 报表窗 788f40a5 M22 转译·无 PRC 前置)。
      q: "REQ-tdcaf_cont-tc9w1Store-Q", store: "tc9w1Store_grid", mgexp: true, gridexp: true,
      save: true, jy: true, jybg: true },
    { key: "ag", label: "公积金报减", page: "派遣公积金 tdcag_cont", flag: "3", param: "aaa020",
      gen: "PRC_公积金人员增减", emp: null, clr: true,
      // 单551 T10 C23: q/store=名单表分立承载(旧 doQuery tdcag_cont.js:276-290: 条件
      // createCondition(form_1," atc9u1='3'")(:279)+REQ-tdcag_cont-tc9uStore-Q(:282)挂
      // tc9uStore_grid=LemisBusinessMgrPoJo.query 查 TC9U·applicationContext-tc9uStore_grid
      // .datastore.xml 实锚 59 列·registry Q 型在役 mv=True)——查错表缺陷同款修(af/ax/be
      // 批C 族先例)+cols=TC9U 六列分面(RPT_COLS 系 atc9w 系列名 TC9U 无=网格列域差·
      // atc9u0/aac003/atc9u1/aae002/atc9u2/atc9u8 六列 datastore 实拍)。承载形变申报:
      // 旧=form_1 年月+atc9u1='3'+setPageSize(-1) 全量 vs 新=户头 aaa030+分页(批C 族同形)。
      q: "REQ-tdcag_cont-tc9uStore-Q", store: "tc9uStore_grid",
      cols: ["atc9u0", "aac003", "atc9u1", "aae002", "atc9u2", "atc9u8"] },
    { key: "ax", label: "省医保报增", page: "派遣市医保 tdcax_cont", flag: "1", param: "aaa110",
      gen: "PRC_省医保人员增减", emp: "PRC_省医保报增员工", clr: true,
      // 批C 乙二波: gzb=生成工资表键(旧 jsid_create1→tdcax_cont.jsp:89 doCreate1 :402-428)
      // ——PRC_省医保工资表=TdcahGzbProc 在册(TdcahCases.kt:477·49fb702 W2 已移植, spec :96
      // 四参 PRM_AAA030/AAE002/AAE011/AAA110 与 Kotlin 契约合)。
      // 批C 乙三波: knbj=跨年补缴名单弹窗键(jsid_knbj jsp:131 doKnbj :484-504·弹窗
      // tdcax_dialog_knbj.jsp 87 行+弹窗 js——REQ-51f80b9111db48e1b4a5a59e749be517 查 TC08
      // registry 在册·弹窗内三键 查询/重置/关闭); in=转入键(jsid_in jsp:195 doIn :447-479
      // 复杂流程·REQ-tdcax_cont-tc9w2Store-Q/Commit 挂 tc90Store=LemisBusinessMgrPoJo 按
      // store 元数据表操作(xml 实锚)→TC90.atc90pa(varchar3 医保状态)清空链·两码 registry
      // 在册)。三键双证=活(静态 page_init 无隐藏+8091 完整树运行态 runtime_w3_488 实测:
      // save visible=true·knbj visible=true·in selfDisplay=inline 仅 tab2 容器折叠非自隐)。
      // 单492 四键波: xcbexp=导出新参保(jsid_export→jsp:124→doExport :316-336 22 列模板
      // 承载)/gzbprint=生成工资表打印版(jsid_print→jsp:130→doPrint :505-529·与 jsid_create1
      // (:89·gzb 键)同名双键分立 icon print/user·print 支=PRC 成功不弹不刷→报表窗 02c4dbaa
      // M22 转译=489 裁② 挂账解除件)。
      q: "REQ-tdcax_cont-tc9w2Store-Q", store: "tc9w2Store_grid", gridexp: true, gzb: true,
      knbj: true, doin: true, xcbexp: true, gzbprint: true },
    // 单409w4 批1①: ay=旧 tdcad 员工市医保报增申请叶承载(md 22 ⑤#5【缺键·本账新立】候选 A
    // 「KINDS 加市医保报增页签」)——gen=PRC_市医保人员增减 flag='1'(旧 doCreate tdcad_cont.js
    // :373-418 第三参 "1" verbatim·成功 count 弹窗「报增名册生成成功,共生成N条…」→新=gen 族
    // 通用「生成名单完成」toast 申报形变)+emp=PRC_市医保报增员工(旧 doGy tdcad_cont.js:57-100
    // ·⑦ 注已移植 TdInsCybBzProc)。导出新参保/新增/续保三件=导出族随 B 候用户(本波不做)。
    // PRM_AAA020 位置传参 quirk: 旧 doGy/doCreate 把 aaa100(12 位属地)传入 proc 第 4 位
    // (=签名 PRM_AAA020); 体真用该参的只有 PRC_公积金报增员工(SUBSTR(,3,2)='99' 省/市分派
    // audit_PKG_保险人员增减.sql:5620/:5660), PRC_市医保报增员工体不用(:4232-4386)——
    // 新 emp(k) 统一传 aaa020=st.aaa020 同属 12 位值流, 市医保 handler 弃参=忠实。
    { key: "ay", label: "市医保报增", page: "市医保报增 tdcad_cont", flag: "1", param: "aaa110",
      gen: "PRC_市医保人员增减", emp: "PRC_市医保报增员工" },
    { key: "be", label: "省医保报减", page: "基础版 tdcbe_cont", flag: "3", param: "aaa110",
      gen: "PRC_省医保人员增减", emp: null, clr: true,
      q: "REQ-tdcax_cont-tc9w2Store-Q", store: "tc9w2Store_grid", mgexp: true },
    { key: "bo", label: "省工伤报减", page: "省工伤 tdcbo_cont", flag: "3", param: "aaa110",
      gen: "PRC_省工伤人员增减", emp: null, clr: true,
      // 单551 T10 C24: q/store=名单表分立承载(旧 doQuery tdcbo_cont.js:279-293: 条件
      // createCondition(form_1," atc9w1='3'")(:282)+REQ-3932abcb45d8416eb7cc1d2e38d9e633
      // (:285)挂 tc9w3Store_grid=LemisBusinessMgrPoJo.query 查 TC9W3·applicationContext-
      // tc9w3Store_grid.datastore.xml 实锚 55 列·registry Q 型在役 mv=True·REQ 独立核勿从
      // ag 类推[606 课·tdcag 异前缀实证])——TC9W3 含 RPT_COLS 六列全(atc9w0/aac003/atc9w1/
      // aae002/atc9w2/atc9w8 datastore 实拍)=网格列零改(K.cols 不设走默认)。承载形变申报
      // 同 ag(旧=年月+atc9w1='3'+setPageSize(-1) 全量 vs 新=户头+分页·批C 族同形)。
      q: "REQ-3932abcb45d8416eb7cc1d2e38d9e633", store: "tc9w3Store_grid" },
  ];

  const st = reactive({ tab: "a", aaa030: null, aae002: "", heads: [],
    aaa020: "220100000000", districts: [],
    tc90: [], tc90sel: null, busy: false, tc90page: 1, tc90total: 0, tc90size: 10,
    grids: {}, c90sel: [], log: "",
    // 乙三波: knbj=跨年补缴名单弹窗态(tdcax_dialog_knbj 承载·visible/两条件域/tc08 行集)
    knbj: { visible: false, aac003: "", aac002: "", rows: [], busy: false } });
  KINDS.forEach(k => { st.grids[k.key] = { rows: [], busy: false, page: 1, total: 0, pageSize: 10 }; });
  // 属地默认随页签翻(旧页面各自硬编码: tdca=长春 220100000000 / tdcax=省直 229900000000),
  // 用户手动选过则不覆盖(仍等于上一页签规范默认值才算未自定义)
  let prevDef = "220100000000";
  watch(() => st.tab, k => {
    const K = KINDS.find(x => x.key === k);
    if (!K) return;
    const def = (k === "ax" || k === "be") ? "229900000000" : "220100000000";
    if (st.aaa020 === prevDef) st.aaa020 = def; // 未自定义则随页签切默认
    prevDef = def;
  });

  function iquery(code, params) { return api.iquery(code, params); }

  async function loadTc90(page, size) {
    st.busy = true; st.tc90page = page || 1;
    st.tc90size = size || st.tc90size || 10;
    const tag = api.seqTag(st); // 单452 M16 窄化: 序号令牌·busy 复位归新请求管(独立 st.__seq=本链独享)
    try {
      const r = await iquery("REQ-tdca_cont-tc90Store-Q",
        { store: "tc90Store", page: String(st.tc90page), pageSize: String(st.tc90size) });
      if (api.isStale(st, tag)) return; // 单452 硬序: stale 判置 await 返回体首行·丢弃不触回填
      st.tc90 = r.rows || []; st.tc90total = r.totalCount || 0;
    } catch (e) { if (api.isStale(st, tag)) return; ElMessage.error(e.message); } // 单452: stale 失败不弹错
    st.busy = false;
  }
  async function gen(k) {
    const K = KINDS.find(x => x.key === k);
    if (!st.aaa030) { ElMessage.warning("先选险金户头"); return; }
    if (!/^\d{6}$/.test(st.aae002)) { ElMessage.warning("先填业务年月(6 位)"); return; }
    st.grids[k].busy = true; st.log = "";
    try {
      const r = await api.proc(ZR + K.gen,
        { aaa030: String(st.aaa030), aae002: st.aae002, flag: K.flag,
          aae011: api.store.oper.aae011, [K.param]: st.aaa020 });
      st.log = `${K.label} 生成名单完成: ` + JSON.stringify(r).slice(0, 120);
      ElMessage.success("生成名单完成");
      loadGrid(k, st.grids[k].page);
    } catch (e) { st.log = "生成失败: " + e.message; }
    st.grids[k].busy = false;
  }
  async function loadGrid(k, page, size) {
    st.grids[k].busy = true; st.grids[k].page = page || 1;
    st.grids[k].pageSize = size || st.grids[k].pageSize || 10;
    const tag = api.seqTag(st.grids[k]); // 单452 M16 窄化: 序号令牌·busy 复位归新请求管(per-grid 独立号)
    try {
      // 批C 乙一波: 名单表分立承载(af=tc9w1/ax·be=tc9w2——PRC 写表铁证 TdInsuranceStaffCases
      // :589/:797+旧 doQuery 各 store·官方册 23/24/25 三册主网格 store 同证)——K.q/K.store
      // 分面·单551 C23/C24 ag=tc9u(TC9U)+bo=tc9w3(TC9W3) 归入·无字段叶(a/b/ay)默认旧
      // tc9w REQ 零回归。
      const K = KINDS.find(x => x.key === k);
      const r = await iquery(K.q || "REQ-tdca_cont-tc9wStore-Q",
        { store: K.store || "tc9wStore_grid", aaa030: st.aaa030 || "", page: String(st.grids[k].page),
          pageSize: String(st.grids[k].pageSize) });
      if (api.isStale(st.grids[k], tag)) return; // 单452 硬序: stale 判置 await 返回体首行·丢弃不触回填
      st.grids[k].rows = r.rows || []; st.grids[k].total = r.totalCount || 0;
      if (st.grids[k].rows.length) st.grids[k].allCols = Object.keys(st.grids[k].rows[0]); // 批C 网格导出列源(tdaeExp3 同法)
    } catch (e) { if (!api.isStale(st.grids[k], tag)) st.grids[k].rows = []; } // 单452: stale 失败不触清空
    st.grids[k].busy = false;
  }
  async function emp(k) {
    const K = KINDS.find(x => x.key === k);
    if (!K.emp) return ElMessage.warning("该险种无报增员工过程(报减页)");
    const row = st.tc90sel;
    if (!row) { ElMessage.warning("先在上表选员工行"); return; }
    try {
      const r = await api.proc(ZR + K.emp,
        { id: String(row.atc900), aae002: st.aae002, aaa030: String(st.aaa030),
          aaa020: st.aaa020, aae011: api.store.oper.aae011 });
      ElMessage.success("报增员工完成");
      st.log = `${K.label} 报增员工 atc900=${row.atc900}: ` + JSON.stringify(r).slice(0, 100);
      loadGrid(k, st.grids[k].page);
    } catch (e) { ElMessage.error("报增员工失败: " + e.message); }
  }

  // ── 参保异议查询 (tdcan) ──
  const yy = reactive({ rows: [], busy: false, page: 1, total: 0, pageSize: 10, ts: false }); // ts=单475 批2 可选时刻列开关(会话级)
  async function yyLoad(page, size) {
    yy.busy = true; yy.page = page || 1;
    yy.pageSize = size || yy.pageSize || 10;
    const tag = api.seqTag(yy); // 单452 M16 窄化补接·回执476 §五.1: 序号令牌·busy 复位归新请求管
    try {
      const r = await iquery("REQ-tdcan_cont-tc9wStore-Q",
        { store: "tc9wStore_grid", page: String(yy.page), pageSize: String(yy.pageSize) });
      if (api.isStale(yy, tag)) return; // 单452 硬序: stale 判置 await 返回体首行·丢弃不触回填
      yy.rows = r.rows || []; yy.total = r.totalCount || 0;
    } catch (e) { if (api.isStale(yy, tag)) return; yy.rows = []; } // 单452 补接: stale 失败不触清空(busy 归新请求管·同 tddg 语义)
    yy.busy = false;
  }

  // ── M 波清空/重置键(409w4·ag/bo/yy 五键位·仅 clr 页签渲染) ──
  function clrGrid(k) { st.grids[k].rows = []; st.grids[k].page = 1; st.grids[k].total = 0; }
  // 清空条件(旧 tdcag_cont.js:294-311 doReset·tdcbo_cont.js:297-313 doReset):
  // form_1.reset()(ag form_1 仅年月域 aae002·jsp 亲读)+名单网格 reset+重绑(网格清空)
  // +解禁置灰键族(新侧无置灰族=不搬申报)。bo 额外 doClearAa03Bz(:126 户头清空)→bo 清
  // st.aaa030; ag doReset 无户头清=忠实不清。bare alert() quirk(tdcbo_cont.js:298)不搬
  // (tdcae doGy 同族先例)。年月旧=form_1.reset 清空→新=恢复当前月(与加载默认同值·共享
  // 条件域不清空防殃及他页签=承载形变申报)。
  function clrCond(k) {
    const d = new Date();
    st.aae002 = d.getFullYear() + String(d.getMonth() + 1).padStart(2, "0");
    if (k === "bo" || k === "be" || k === "b") st.aaa030 = null;
    // 单548 b=tdcb_cont.jsp:100 btn_reset→tdcb_cont.js:15→doReset :372-391: query store
    // reset+addRow+form_1 rebind+doClearAa03Bz(:131-135 户头清 clearStateNoEvent+名单网格清
    // getRS reset+grid_1 setDataStore(null))→b 支=户头清+名单网格清(同 bo 形·解禁注释族
    // :379-389 不搬=ag/bo 同族申报)。
    // 批C 乙一波 af/ax/be 三支(旧锚 verbatim·官方册 23/24/25+cont.js 亲读):
    // af=tdcaf_cont.jsp:88 btn_reset→tdcaf_cont.js:335-350 doReset: form_1.reset(年月)+
    //   解禁 jsid_export+tc9w1Store_grid reset+grid_1 重挂(网格清·解禁族不搬=ag/bo 同族申报)。
    // ax=tdcax_cont.jsp:92 btn_reset→tdcax_cont.js:152-174 resetForm: query reset+addRow+
    //   form_1 rebind+解禁三键(不搬)+grid reset+null+年月回当前+jsid_aaa100.setValue
    //   ("229900000000")(省直默认回填)→ax 支=属地恢复省直默认。
    // be=tdcbe_cont.jsp:88 btn_reset→tdcbe_cont.js:296-315 doReset: 首行 alert() 调试残留
    //   (旧活 bug·每点先弹空 alert——观察席裁④剔除=缺陷修复申报形, doXinqCancle 改造清单同族)
    //   +form_1.reset+doClearAa03Bz(:183 户头清)+解禁 jsid_export(不搬)+grid reset+重挂。
    // 批C 18 tdca: 旧 resetForm(tdca_cont.js:18)=tc9wStore_query reset+addRow+form_1 rebind
    // (查询区清空·名单网格不动)——a 叶忠实不清名单网格; ag/bo 旧行为=名单网格清空维持。
    if (k === "ax") st.aaa020 = "229900000000";
    if (k !== "a") clrGrid(k);
  }
  // 批C 网格导出(18 tdca=旧 tdca_cont.jsp:205 toolbar export=&quot;1&quot; 名单网格; 22 tdcad=
  // ay 叶实挂 tdcf 面网格·旧锚 tdcf_cont.jsp:123 toolbar export=&quot;1&quot;——tdcad_cont.jsp:129
  // toolbar 无 export·池 2a 申报注)。新承载=api.exportCsv 同 REQ-tdca_cont-tc9wStore-Q
  // (两叶同 loadGrid 链)·列=本叶捕获 allCols 回退通用 6 列·titles=WB.zh(先例 approval.js:149)。
  const GRID_COLS = ["atc9w0","aac003","atc9w1","aae002","atc9w2","atc9w8"];
  function expGrid(k) {
    const K = KINDS.find(x => x.key === k);
    const g = st.grids[k];
    if (!g.total) return ElMessage.warning("无可导出数据，请重新设置查询条件后再导出");
    const cols = (g.allCols && g.allCols.length) ? g.allCols : GRID_COLS;
    return api.exportCsv(K.q || "REQ-tdca_cont-tc9wStore-Q",
      { store: K.store || "tc9wStore_grid", aaa030: st.aaa030 || "" },
      cols, cols.map(c => WB.zh(c)));
  }
  // 批C 乙一波「导出」键(af/be 两叶·旧 specialExport2 6 列名册 verbatim 承载=exportCsv 等义):
  // af=tdcaf_cont.jsp:109 jsid_export→tdcaf_cont.js:149-164 doExport: 行数门「无可导出数据!」
  //   (:151 半角叹号 verbatim)+specialExport2[hqlTitle 医保个人编号,证件号码,姓名,所属单位,
  //   变更原因,变更时间·hql=select aaa005,aac002,aac003,aab004,abp014,abp015 from tc9w1
  //   where atc9w1='3' and atc9w8='3' and aae002=… and aaa030=… and aaa100=… order by aae036
  //   ·filename=医保报减人员名册·xls]。
  // be=tdcbe_cont.jsp:108 jsid_export→tdcbe_cont.js:148-164 doExport: 行数门同文(:150)+
  //   specialExport2[hqlTitle 医保个人编号,姓名,公民身份号码,变更原因,变更时间,单位名称·
  //   hql=select aaa005,aac003,aac002,abp014,abp015,aab004 from tc9w2 where atc9w1='3' 无 order
  //   ·filename=医保报减人员名册]——两叶 6 列列序不同 verbatim 分立。
  // 新承载=api.exportCsv(K.q,{store,aaa030,aae002,aaa100,atc9w1:'3'},6 列,6 title)。
  // 申报: ①行序差=export-csv 引擎无 order 参数(order by aae036 不承载·如实注)·②旧 con 死
  // 变量(atc9w8='3' 建而未用 :156)非实条件——hql 实条件=atc9w1+aae002+aaa030+aaa100 全随·
  // ③be 复用 REQ-tdcax_cont-tc9w2Store-Q(tc9w2 同 store 注册交互·tdcbe 面旧页零注册交互=registry 在册)。
  const MD_AF = { cols: ["aaa005","aac002","aac003","aab004","abp014","abp015"],
    titles: ["医保个人编号","证件号码","姓名","所属单位","变更原因","变更时间"] };
  const MD_BE = { cols: ["aaa005","aac003","aac002","abp014","abp015","aab004"],
    titles: ["医保个人编号","姓名","公民身份号码","变更原因","变更时间","单位名称"] };
  // 单548 #2 b=tdcb_cont.jsp:119 jsid_export→tdcb_cont.js:18→doExport :153-170: 行数门同文
  // (:155 半角·无户头门)·hql 6 列 aaa001,abp001,aac002,aac003,abp014,abp015 where atc9w1='3'
  // +aae002+aaa030+aaa100(:163 实条件·:162 注释行含 atc9w8='3' 死串=非实条件照录)·filename=
  // 社保报减人员名册。
  const MD_B = { cols: ["aaa001","abp001","aac002","aac003","abp014","abp015"],
    titles: ["个人编号","证件类型","证件号码","姓名","变更原因","变更时间"] };
  function expMd(k) {
    const K = KINDS.find(x => x.key === k);
    const g = st.grids[k];
    if (!g.total) return ElMessage.warning("无可导出数据!");
    const md = k === "af" ? MD_AF : k === "b" ? MD_B : MD_BE;
    const cond = { store: K.store || "tc9wStore_grid", aaa030: st.aaa030 || "", aae002: st.aae002 || "", atc9w1: "3" };
    if (k === "af" || k === "b") cond.aaa100 = st.aaa020 || ""; // 旧 hql 属地条件 af/b 有(be hql 无 aaa100 verbatim)
    return api.exportCsv(K.q || "REQ-tdca_cont-tc9wStore-Q", cond, md.cols, md.titles);
  }
  // 批C 乙二波曾落 af 撤销过月 gycx(k) 真键函数(门「请选择一条数据!」:89 半角→PROC
  // PKG_保险人员增减.PRC_医保过月撤销 {atc9w0}→catch errMsg/「撤销成功！」不可达守卫);
  // 487 整改(f9 八裁②)撤下归占位族——旧 btn_gycx(tdcaf_cont.jsp:112 doRevoke :86-113)
  // =自隐键(tdcaf_cont.js :40 display:none+8091 完整树运行态 none 双证)运行态不可达·观察
  // 非缺陷照录。忠实报错四证考据件 prc_gycx_evidence.md 维持有效·后端 TdInsGycxProc 零回撤
  // (数据面通道活·伺服 ay tdcad 活键候其波次)。
  // 批C 乙二波 ax 生成工资表(旧 jsid_create1→tdcax_cont.jsp:89→tdcax_cont.js:402-428 doCreate1):
  // 门=form_1.validate(户头+年月必录)→「请校验必录项!」(:404 半角叹号 verbatim)→PROC
  // PKG_保险人员增减.PRC_省医保工资表 四参(aaa030+aae002+aae011+aaa100=参保地代码——旧
  // jsid_aaa100 区划树(ax 默认省直 229900000000)→新=参保属地下拉 st.aaa020 同源 12 位等义)
  // →「生成成功」(无叹号 verbatim)→doQuery()。后端=TdcahGzbProc 在册(TdcahCases.kt:477·
  // 49fb702 W2 省医保链已移植·TC9W_BP07 重建·spec :96 四参契约合)·旧体无 COMMIT=新
  // @Transactional 等义申报(diff 补腿正本件 prc_gzt_diff.md)。
  async function gzbGzt(k) {
    const K = KINDS.find(x => x.key === k);
    if (!st.aaa030 || !/^\d{6}$/.test(st.aae002)) { ElMessage.warning("请校验必录项!"); return; }
    try {
      const r = await api.proc(ZR + "PRC_省医保工资表",
        { aaa030: String(st.aaa030), aae002: st.aae002, aae011: api.store.oper.aae011, aaa110: st.aaa020 });
      st.log = `${K.label} 生成工资表 aae002=${st.aae002}: ` + JSON.stringify(r).slice(0, 120);
      ElMessage.success("生成成功");
      loadGrid(k, st.grids[k].page);
    } catch (e) { ElMessage.error(e.message); }
  }
  // ── 单492 四键波(键①② af 两键+键③④ ax 两键·旧源回源亲读=考据件 20261218) ──
  // 键① af 导出减员(旧 jsid_jy→tdcaf_cont.jsp:113→tdcaf_cont.js:16→doJy :293-316):
  // 行数门「无可导出数据!」(:296 半角)→户头门「请先选择险金户头名称!」(:300 半角·
  // jsid_aaa030_bz=险金户头 select 值一参双用: hql aaa030 过滤+bz 分支=="1"→chjy/else
  // rzjy 模板)→specialExport1→IOUtilTxt 填充→新=GET /wb/af-jy-export(参数化+aa10 内联
  // F_GET_AAA103·055 裁定)→blob 市医保减员登记表.xls(:311·成功静默=旧无 toast)。
  async function afJyExp(k) {
    const g = st.grids[k];
    if (!g.total) return ElMessage.warning("无可导出数据!");
    if (!st.aaa030) return ElMessage.warning("请先选择险金户头名称!");
    try {
      const q = new URLSearchParams({ aae002: st.aae002, aaa030: String(st.aaa030),
        aaa100: st.aaa020, aae011: api.store.oper.aae011 || "" });
      const resp = await fetch("/wb/af-jy-export?" + q);
      if (!resp.ok) throw new Error("HTTP " + resp.status);
      api.downloadBlob(await resp.blob(), "市医保减员登记表.xls");
    } catch (e) { ElMessage.error(e.message); }
  }
  // 键② af 减员表格(旧 jsid_jybg→tdcaf_cont.jsp:115→tdcaf_cont.js:17→doPrint :351-375):
  // 门=form_1.validate(户头+年月 6 位)→「请校验必录项!」(半角)→window.open 报表窗直开
  // (reportId=788f40a5·para=aaa030+aae002+aaa100+abp016=1+atc9w1=3 字面量·无 PRC 前置;
  // aaa100 旧 jsid_aaa100 区划→新 st.aaa020 同源 12 位等义·gzb 486 同族)→新=M22 转译同参。
  function afJybg() {
    if (!st.aaa030 || !/^\d{6}$/.test(st.aae002)) { ElMessage.warning("请校验必录项!"); return; }
    const q = new URLSearchParams({ aaa030: String(st.aaa030), aae002: st.aae002,
      aaa100: st.aaa020, abp016: "1", atc9w1: "3" });
    window.open("/wb/report-pilot/static?reportId=788f40a5-a063-4085-9802-5dd1e8eba01f&" + q);
  }
  // 键③ ax 导出新参保(旧 jsid_export→tdcax_cont.jsp:124→tdcax_cont.js:22→doExport
  // :316-336): 两门同键① 形(:317/:321 半角同文 verbatim)→22 列 hql 原值直出(裁定⑧)
  // order by aac002→tdcax_export.xls(行 0-1 标题+规则保留·col21 zynum 无头尾列=裁定⑦)→
  // 新=GET /wb/ax-xcb-export→blob 省医保新参保报盘.xls(:334·成功静默)。
  async function axXcbExp(k) {
    const g = st.grids[k];
    if (!g.total) return ElMessage.warning("无可导出数据!");
    if (!st.aaa030) return ElMessage.warning("请先选择险金户头名称!");
    try {
      const q = new URLSearchParams({ aae002: st.aae002, aaa030: String(st.aaa030),
        aaa100: st.aaa020, aae011: api.store.oper.aae011 || "" });
      const resp = await fetch("/wb/ax-xcb-export?" + q);
      if (!resp.ok) throw new Error("HTTP " + resp.status);
      api.downloadBlob(await resp.blob(), "省医保新参保报盘.xls");
    } catch (e) { ElMessage.error(e.message); }
  }
  // 键④ ax 生成工资表打印版(旧 jsid_print→tdcax_cont.jsp:130→tdcax_cont.js:51→doPrint
  // :505-529·与 jsid_create1(:89·486 gzb 键)同名双键分立 icon print/user): 门同 486 形
  // 「请校验必录项!」→PRC_省医保工资表 四参(aaa030+aae002+aae011+aaa100→AAA110=486 载荷形
  // aaa110=st.aaa020 等义申报沿用)→appCode==-1 alert errMsg(=catch ElMessage.error 等义)→
  // ⭐成功支无 toast 无刷新(裁定⑨ verbatim·与 486 gzb 键=「生成成功」+doQuery 行为异分立
  // 如实)→window.open 报表窗(reportId=02c4dbaa·para aaa020=aaa100&y=aae002.substring(0,4)
  // &m=substring(4,6) :518-521 verbatim)。
  async function gzbPrint() {
    if (!st.aaa030 || !/^\d{6}$/.test(st.aae002)) { ElMessage.warning("请校验必录项!"); return; }
    try {
      await api.proc(ZR + "PRC_省医保工资表",
        { aaa030: String(st.aaa030), aae002: st.aae002, aae011: api.store.oper.aae011,
          aaa110: st.aaa020 });
    } catch (e) { ElMessage.error(e.message); return; } // 旧 appCode==-1 alert errMsg return
    const q = new URLSearchParams({ aae002: st.aae002, aaa030: String(st.aaa030),
      aaa020: st.aaa020, y: st.aae002.substring(0, 4), m: st.aae002.substring(4, 6) });
    window.open("/wb/report-pilot/static?reportId=02c4dbaa-d772-4c0d-9c31-2f829fdf6902&" + q);
  }
  // ── 单547 T6 tdca 报增七键(a 叶·旧源回源亲读 work/ddcp547/tdca_cont.js 全函数) ──
  // 键① 导出新参保(旧 jsid_export→jsp:138→doExport :337-368): 门序=仅行数门「无可导出数据!」
  // (:341 半角·无户头门=与 #2-#4 形差如实分立)→39 列 hql(裸 null col34 恒空 quirk)→
  // specialExport1→IOUtilTxt 模板 tdca_export_xcb.xls(md5 f48690ca… 字节级拷入 expfile/)
  // createRow(i+1)→社保新参保报盘.xls(:416·成功静默=旧无 toast)→新=GET /wb/a-xcb-export
  // (axXcbExport 同构·hql JS 拼→参数化注入面先例)。
  async function aXcbExp(k) {
    const g = st.grids[k];
    if (!g.total) return ElMessage.warning("无可导出数据!");
    try {
      const q = new URLSearchParams({ aae002: st.aae002, aaa030: String(st.aaa030),
        aae011: api.store.oper.aae011 || "" });
      const resp = await fetch("/wb/a-xcb-export?" + q);
      if (!resp.ok) throw new Error("HTTP " + resp.status);
      api.downloadBlob(await resp.blob(), "社保新参保报盘.xls");
    } catch (e) { ElMessage.error(e.message); }
  }
  // 键② 导出续保(旧 jsid_export1→jsp:139→doExport1 :366-392): 门序=仅户头门「请先选择险金
  // 户头名称!」(:371 半角·无行数门)→hqlTitle 9 数据列+尾 token「tdca_export1」·hql 9 列
  // (aac001,abp001,aac002,aac003,abp014,abp013,abp011,abp012,abp00x·where allcon)·filename=
  // 社保续保报盘→specialExport2(common.js:3100-3108=GET FileDownLoadServlet2·hqlTitle 整串
  // 服务端 split(',')·末段=分发 token)「tdca_export1」不匹配 IOUtil.object3Excel 任何模板
  // 分支→兜底 else(:893)=tddb_export.xls 模板+表头含尾 token 字面空列(旧伪影形)→新=
  // api.exportCsv 9 列 verbatim(af/be 同 specialExport2 机制=exportCsv 等义已裁·回执 486 批C
  // 乙一波)·尾 token 列不搬(承载差异申报)·allcon 实条件=atc9w1+aae002+aaa030(可选域不承载
  // 申报)+行序差(引擎无 order)申报同 expMd 形。
  async function aXbExp(k) {
    const K = KINDS.find(x => x.key === k);
    if (!st.aaa030) return ElMessage.warning("请先选择险金户头名称!");
    return api.exportCsv(K.q || "REQ-tdca_cont-tc9wStore-Q",
      { store: K.store || "tc9wStore_grid", aaa030: st.aaa030 || "", aae002: st.aae002 || "",
        atc9w1: "1" },
      ["aac001","abp001","aac002","aac003","abp014","abp013","abp011","abp012","abp00x"],
      ["个人编码","证件类型","证件号码","姓名","变更原因","续保时间","备注","工资","是否是稽核人员"]);
  }
  // 键③ 增员申报表(旧 jsid_export2→jsp:143→doPrint :393-408·connect :22 注释「导出续保
  // 报盘」=陈旧转述照录非依据·铁律10): 门=仅户头门「请先选择险金户头名称!」(:398 半角)→
  // window.open 报表窗(reportId=d5506e60·para &aaa030&aae002 直开无 PRC 前置)→新=M22 转译
  // (ReportPilotTdcaLayout 16 列 13 带·写死值四处 quirk 照录·单页全量=分页 chrome 不复刻)。
  // :23 doExport2(:407-436 12 列)connect 已注释=死函数不搬(死支申报)。
  function aZysb() {
    if (!st.aaa030) return ElMessage.warning("请先选择险金户头名称!");
    const q = new URLSearchParams({ aaa030: String(st.aaa030), aae002: st.aae002 });
    window.open("/wb/report-pilot/static?reportId=d5506e60-c25d-43ab-abbb-99214de8a71b&" + q);
  }
  // 键④ 新系统增员报盘(旧 jsid_export3→jsp:144→doExport3 :437-472): 门序=仅户头门(:443
  // 半角·无行数门)→hqlTitle 7 列+尾 token「tdca_export1」同 #2 兜底伪影形·hql 7 列
  // (aac002,aac003,ABP109,ABP102,ABP103,ABP104,ABP105·where allcon)·filename=新系统增员报盘
  // →新=api.exportCsv 7 列 verbatim(同 #2 申报)。
  async function aXzZp(k) {
    const K = KINDS.find(x => x.key === k);
    if (!st.aaa030) return ElMessage.warning("请先选择险金户头名称!");
    return api.exportCsv(K.q || "REQ-tdca_cont-tc9wStore-Q",
      { store: K.store || "tc9wStore_grid", aaa030: st.aaa030 || "", aae002: st.aae002 || "",
        atc9w1: "1" },
      ["aac002","aac003","abp109","abp102","abp103","abp104","abp105"],
      ["证件号码","姓名","本次劳动合同起始时间","申报缴费工资（月）","民族","岗位","农民工标识"]);
  }
  // 单548 键③ 减员申报表(旧 jsid_export1→tdcb_cont.jsp:122→tdcb_cont.js:20 connect
  // doPrint→doPrint :171-183): 门=仅户头门「请先选择险金户头名称!」(:175 半角)→window.open
  // 报表窗(reportId=c1bd90e4·para &aaa030&aae002 直开无 PRC 前置)→新=M22 转译
  // (ReportPilotTdcbLayout 10 列 11 带·写死值四处 0301000484/张英/张洪山/85611172 quirk
  // 照录·ds3 报增条件复制残留 atc9w8='1' and atc9w1='1' 照录=减员表查报增数据·单页全量
  // =分页 chrome 不复刻)。:19 doExport1(:184-201 8 列)connect 已注释=死函数不搬(死支申报)。
  function bJysb() {
    if (!st.aaa030) return ElMessage.warning("请先选择险金户头名称!");
    const q = new URLSearchParams({ aaa030: String(st.aaa030), aae002: st.aae002 });
    window.open("/wb/report-pilot/static?reportId=c1bd90e4-71c7-4f49-93b8-272819e74fff&" + q);
  }
  // 单548 键④ 新系统减员报盘(旧 jsid_export2→tdcb_cont.jsp:123→tdcb_cont.js:21→doExport2
  // :202-220): 门序=仅行数门「无可导出数据!」(:204 半角·无户头门=与 a 叶 #4 户头门形差如实)
  // →hqlTitle 6 列[个人编号,证件类型,证件号码,姓名,减少原因,减少时间]·hql 6 列(aaa001,abp001,
  // aac002,aac003,ABP201,ABP202·where +allcon=面内全局变量依赖 doQuery :343 先跑的 quirk
  // 照录→新=自带条件无此依赖=有意差异申报)·filename=新系统减员报盘→新=api.exportCsv 6 列
  // verbatim(同 #2 申报形·REQ=本叶名单同源默认零回归)。
  async function bExp2(k) {
    const K = KINDS.find(x => x.key === k);
    const g = st.grids[k];
    if (!g.total) return ElMessage.warning("无可导出数据!");
    return api.exportCsv(K.q || "REQ-tdca_cont-tc9wStore-Q",
      { store: K.store || "tc9wStore_grid", aaa030: st.aaa030 || "", aae002: st.aae002 || "",
        aaa100: st.aaa020 || "", atc9w1: "3" },
      ["aaa001","abp001","aac002","aac003","abp201","abp202"],
      ["个人编号","证件类型","证件号码","姓名","减少原因","减少时间"]);
  }
  // 键⑤/⑥ 已申报/未申报(旧 jsid_do→jsp:146→doconfirm :621-658/jsid_undo→jsp:147→
  // undoconfirm :659-696 全同构): 门=多选空→「请至少选择一条数据!」(:656/:694 半角·旧
  // grid_1 selectType multiple=名单表 selection 多选承载)→confirm「确认申报？」「取消申报？」
  // (全角问号 verbatim)→循环 setItemValue("atc9w2","1"/"0")→REQ-f9192e418a4e4b85978d45b03f3685a7
  // save(=LemisBusinessMgrPoJo.update 按主键 UPDATE TC9W·xml 实锚 applicationContext-
  // tdca_cont.jsp.xml·新=rows 多行 __state=modified 一 POST 同义)→「保存成功」(:648/:686
  // 无叹号 verbatim·与 af saveAf「保存成功！」全角叹号分立如实)。quirk 照录: 旧 i 逃逸闭包
  // if(i==rows.length) 恒真死条件(save 回调无条件 alert)+**doQuery() 被注释=保存后不刷新
  // verbatim 忠实**(网格维持旧显形·atc9w2 码表列仍显旧值)→新同不刷新零顺改。
  async function aDoConfirm(k, v) {
    const g = st.grids[k];
    if (!g.selRows || !g.selRows.length) { ElMessage.warning("请至少选择一条数据!"); return; }
    try { await ElMessageBox.confirm(v === "1" ? "确认申报？" : "取消申报？", "提示", { type: "warning" }); }
    catch (e) { return; } // 取消支(旧 value!=true return 等义)
    try {
      const body = { rows: g.selRows.map(r => ({ ...r, atc9w2: v, __state: "modified" })),
        store: "tc9wStore_grid", aae011: api.store.oper.aae011 };
      // 单548: REQ 按 k 分流——b=REQ-49dcd4f738dd4d7a95017fa2ac69856d(tdcb 提交审核·xml 实锚
      // applicationContext-tdcb_cont.jsp.xml name=提交审核 type=M·勿从 tdca REQ 类推=票面令)
      await api.interaction(k === "b" ? "REQ-49dcd4f738dd4d7a95017fa2ac69856d"
        : "REQ-f9192e418a4e4b85978d45b03f3685a7", body);
      ElMessage.success("保存成功"); // 无叹号 verbatim·不刷新=旧 doQuery 注释忠实照录
    } catch (e) { ElMessage.error(e.message); }
  }
  // 键⑦ 跨年补缴名单(旧 jsid_knbj→jsp:148→doKnbj :697-716): 门=form_1.validate(户头+年月)
  // 「请校验必录项!」(:699 半角·属地条件旧无 st.aaa020 不在门内=与 ax 形差如实)→tc9wStore_
  // query 行0 取参→DialogUtil 弹窗 tdca_dialog_knbj.jsp(550x1200)→弹窗 doQuery(:15-23)=
  // GET REQ-e6dbc1dc4b60410b8c1d3ea09dee6fec 条件 **aaa000='1'**(ax 版='2')+aaa030+aaa020
  // (=aaa100)+aae002+form 两域·order atc900 desc; onComplete→queryTc93()(:714)=跨页死引用
  // (定义在 tddd_dialog_compute.js·ReferenceError 不可见零效果)=新侧关闭零动作等义(ax 先例
  // 同款申报)。新=复用 st.knbj 弹窗单例按 st.knbj.k 分面(REQ/aaa000/tip 锚)。
  function knbjA() {
    if (!st.aaa030 || !/^\d{6}$/.test(st.aae002)) { ElMessage.warning("请校验必录项!"); return; }
    st.knbj = { visible: true, aac003: "", aac002: "", rows: [], busy: false, k: "a" };
    knbjQuery();
  }
  // 批C 乙三波 af 保存(旧 btn_save→tdcaf_cont.jsp:114→tdcaf_cont.js:15→doSave :278-289):
  // 门=名单行未选→「无可操作数据！」(:288 全角叹号 verbatim·旧 grid_1 selectType single
  // 单选=本承载同义)→选中行写 aae036=当前时间(旧 lemis.util.getCurrentDBTime()→新客户端
  // 当前时间等义申报·tc9w1.aae036=timestamp)→POST /interaction/REQ-tdcaf_cont-tc9w1Store-
  // Commit(rows=[整行 __state:modified]·store=tc9w1Store_grid·旧 LemisBusinessMgrPoJo.update
  // 同义=按主键 UPDATE TC9W1·xml 实锚 applicationContext-tdcax_cont.jsp.xml 同族)→
  // 「保存成功！」(:284 全角 verbatim)→doQuery()。探针禁写恒行=写腿不实弹·门支+渲染实弹。
  async function saveAf(k) {
    const g = st.grids[k];
    if (!g.sel) { ElMessage.warning("无可操作数据！"); return; }
    try {
      const now = new Date(), p = n => String(n).padStart(2, "0");
      const ts = `${now.getFullYear()}-${p(now.getMonth() + 1)}-${p(now.getDate())} ${p(now.getHours())}:${p(now.getMinutes())}:${p(now.getSeconds())}`;
      const body = { rows: [{ ...g.sel, aae036: ts, __state: "modified" }],
        store: "tc9w1Store_grid", aae011: api.store.oper.aae011 };
      await api.interaction("REQ-tdcaf_cont-tc9w1Store-Commit", body);
      st.log = `${"市医保报减"} 保存 atc9w0=${g.sel.atc9w0} aae036=${ts}`;
      ElMessage.success("保存成功！");
      loadGrid(k, g.page);
    } catch (e) { ElMessage.error(e.message); }
  }
  // 批C 乙三波 ax 跨年补缴名单(旧 jsid_knbj→tdcax_cont.jsp:131→cont.js:20→doKnbj :484-504):
  // 门=form_1.validate(户头+年月 6 位+属地)→「请校验必录项!」(:486 半角 verbatim)→旧
  // DialogUtil.showDialog(tdcax_dialog_knbj.jsp 1200x550·dialogData={aae002,aaa030,aaa100})
  // →新=EP el-dialog(append-to-body 恒行·title「跨年补缴名单」)内嵌条件两域(aac003 姓名/
  // aac002 身份证)+查询/重置/关闭三键(弹窗 jsp :57/:58/:80 verbatim)+TC08 名单表。弹窗
  // doQuery(弹窗 js :15-23)=GET REQ-51f80b9111db48e1b4a5a59e749be517(LemisBusinessMgrPoJo.
  // query·applicationContext-tdcax_dialog_knbj.jsp.xml:16 实锚·registry 在册)条件 aaa000='2'
  // +aaa030/aaa020=aaa100/aae002 三参+form 两域·order atc900 desc(→QueryExecutor sort/order
  // 白名单承载)。doReset(弹窗 js :25-29)=form reset+RS reset(行集清=网格空)照录。主窗
  // onComplete→queryTc93()(:501)=**跨页死引用**(定义在 tddd_dialog_compute.js·tdcax 页
  // ReferenceError 不可见零效果)=新侧关闭零动作等义申报。
  function knbj(k) {
    if (!st.aaa030 || !/^\d{6}$/.test(st.aae002) || !st.aaa020) { ElMessage.warning("请校验必录项!"); return; }
    st.knbj = { visible: true, aac003: "", aac002: "", rows: [], busy: false, k }; // k=分面(ax/a)
    knbjQuery();
  }
  async function knbjQuery() {
    st.knbj.busy = true;
    try {
      const isA = st.knbj.k === "a"; // 单547: a 叶 tdca_dialog_knbj 版 REQ-e6dbc1dc·aaa000='1'
      const params = { store: "tc08Store", aaa000: isA ? "1" : "2", aaa030: st.aaa030 || "",
        aaa020: st.aaa020, aae002: st.aae002, sort: "atc900", order: "desc" };
      if (st.knbj.aac003) params.aac003 = st.knbj.aac003; // 旧 createCondition form_1 可选域等义
      if (st.knbj.aac002) params.aac002 = st.knbj.aac002;
      const r = await iquery(isA ? "REQ-e6dbc1dc4b60410b8c1d3ea09dee6fec"
        : "REQ-51f80b9111db48e1b4a5a59e749be517", params);
      st.knbj.rows = r.rows || [];
    } catch (e) { ElMessage.error(e.message); } finally { st.knbj.busy = false; }
  }
  function knbjReset() { st.knbj.aac003 = ""; st.knbj.aac002 = ""; st.knbj.rows = []; }
  // 批C 乙三波 ax 转入(旧 jsid_in→tdcax_cont.jsp:195→cont.js:37→doIn :447-479 复杂流程):
  // 门=TC90 行未选→「请至少选择一条数据!」(:478 半角 verbatim·旧 grid_2 selectType single
  // =st.tc90sel 单选同义·旧选择源=v_tc90_xzyb_2 专用视图(PKG_COMMON.SET_PARAM 三参条件
  // doQuery1 门「请先选择险金户头和所属地！」)→新=通用 TC90 表承载·选择源承载差申报
  // atc900 同源)→confirm「确认转入？」(:450 全角问号 verbatim)→按 atc900 查 TC90(GET
  // REQ-tdcax_cont-tc9w2Store-Q store=tc90Store·旧 getDS("tc90Store") 挂同 REQ=LemisBusiness
  // MgrPoJo 按 store 元数据表操作 xml 实锚=查 TC90 非 TC9W2·REQ 名带 tc9w2 系旧复用怪形
  // 如实注)→首行 atc90pa=""(TC90.atc90pa varchar(3) 医保状态清空·ds.js :1292 label 医保
  // 状态)→POST REQ-tdcax_cont-tc9w2Store-Commit(update 写 TC90)。旧时序缺陷照录=「保存
  // 成功」(:470 无叹号)在异步循环外无条件立即弹+doQuery1 闭包终值恒等多次触发→新=完成后
  // 一次 toast+loadTc90 刷新(有意差异申报)。探针禁写恒行=写腿不实弹·confirm 取消支纯读形。
  async function doInTc() {
    if (!st.tc90sel) { ElMessage.warning("请至少选择一条数据!"); return; }
    try {
      await ElMessageBox.confirm("确认转入？", "提示", { type: "warning" });
    } catch (e) { return; } // 取消支(旧 value!=true return 等义)
    try {
      const r = await iquery("REQ-tdcax_cont-tc9w2Store-Q",
        { store: "tc90Store", atc900: String(st.tc90sel.atc900) });
      const row0 = (r.rows || [])[0];
      if (!row0) { ElMessage.warning("无可操作数据！"); return; } // 旧 getRow(0) 越界 ReferenceError→新跳过申报
      await api.interaction("REQ-tdcax_cont-tc9w2Store-Commit",
        { rows: [{ ...row0, atc90pa: "", __state: "modified" }], store: "tc90Store",
          aae011: api.store.oper.aae011 });
      st.log = `转入 atc900=${st.tc90sel.atc900} atc90pa 已清空`;
      ElMessage.success("保存成功");
      loadTc90();
    } catch (e) { ElMessage.error(e.message); }
  }
  // 单551 T10 C15 a 叶转入(旧 jsid_in→tdca_cont.jsp:212→tdca_cont.js:51 connect→doIn
  // :580-617): 门=「请至少选择一条数据!」(:617 半角 verbatim·旧 grid_2 jsp:187
  // selectType:'multiple'=v_tc90_xzsbStore 视图多选→新 TC90 合同网格单选 st.tc90sel=
  // 选择源承载差申报·ax doin 同形先例)→confirm「确认转入？」(:583 全角问号)→按 atc900
  // 查 TC90(REQ-tdca_cont-tc90Store-Q store=tc90Store·LemisBusinessMgrPoJo 按 store 元
  // 数据表操作 xml 实锚·registry stores tc90Store+tc9wStore_grid 双归)→首行 atc90p=""
  // (TC90.atc90p varchar(3) information_schema 实拍·⚠ax 叶清 atc90pa 医保状态·a 叶清
  // atc90p 两键异列分立如实·勿跨面类推[606 课])→POST REQ-f9192e418a4e4b85978d45b03f3685a7
  // (name=提交到审核·applicationContext-tdca_cont.jsp.xml:24 实锚·M update)。旧 quirks
  // 照录: i 逃逸 var i 闭包逃逸·回调时 i 终值恒=rows.length→if(i==rows.length) 恒真
  // (609 勘微② 勘正: 非死支=doQuery1 每回调必触发重复刷新支·定性勘正 2026-12-28·
  // 判闭包逃逸变量死支必判终值方向)+alert 三行注释
  // (:597-599)+「保存成功」(:608-610 无叹号)异步循环外立即弹=时序缺陷→新=完成后一次
  // toast+loadTc90 刷新(有意差异申报·ax doInTc 同形)。
  async function doInTd() {
    if (!st.tc90sel) { ElMessage.warning("请至少选择一条数据!"); return; }
    try {
      await ElMessageBox.confirm("确认转入？", "提示", { type: "warning" });
    } catch (e) { return; } // 取消支(旧 value!=true return 等义)
    try {
      const r = await iquery("REQ-tdca_cont-tc90Store-Q",
        { store: "tc90Store", atc900: String(st.tc90sel.atc900) });
      const row0 = (r.rows || [])[0];
      if (!row0) { ElMessage.warning("无可操作数据！"); return; } // 旧 getRow(0) 越界引擎错→新跳过申报(ax 同形)
      await api.interaction("REQ-f9192e418a4e4b85978d45b03f3685a7",
        { rows: [{ ...row0, atc90p: "", __state: "modified" }], store: "tc90Store",
          aae011: api.store.oper.aae011 });
      st.log = `转入 atc900=${st.tc90sel.atc900} atc90p 已清空`;
      ElMessage.success("保存成功");
      loadTc90();
    } catch (e) { ElMessage.error(e.message); }
  }
  // 重置(旧 tdcag_cont.js:105-109/tdcbo_cont.js:113-117 resetForm1):
  // form_2 报增员工名册查询 store reset+addRow+form_2 rebind(grid_2 不动)——form_2 名册
  // 查询域未随迁(403 账缺域)=新承载=合同(TC90)选择清空(报增员工键的条件态)·网格不动同旧。
  function rstCond() { st.tc90sel = null; }
  // yy 重置(旧 tdcan_cont.js:24-32 doResetSb: form_1.reset+tc9wStore_query reset+addRow
  // +rebind+tab.selectChild(tab1) 回第一页签)——新 yy 无条件域(37 账② 缺域 5 候用户)
  // →等义=回页 1 重查(条件清空不可达+回页签无对应=承载形变申报)。
  function rstYy() { yyLoad(1); }

  async function loadAaa030() {
    try { st.heads = (await api.wb("/aaa030s")) || []; } catch (e) { st.heads = []; }
    try { st.districts = (await api.wb("/districts")) || []; } catch (e) { st.districts = []; }
  }
  function onMountedAll() {
    loadReportCodes(); // 单468 批3: 码表拉取登记(异步·行先渲染原值注册表填后 reactive 自动翻·批2 emplq 同形)
    const q = new URLSearchParams(location.search);
    const sub0 = q.get("sub");
    if (sub0 && (KINDS.some(k => k.key === sub0) || sub0 === "yy")) st.tab = sub0; // ?tab=report&sub=a 深链接(单391: 无效 sub 落默认首签 a=389 同病守卫; 409 子波1 F: yy=静态参保异议页签(旧 tdcan 落点)放行——守卫只认 KINDS 会静默拒掉深链接)
    st.aae002 = new Date().getFullYear() + String(new Date().getMonth() + 1).padStart(2, "0");
    loadAaa030();
  }

  WB.pages.report = {
    template: `
    <div class="page">
      <el-form inline size="small">
        <el-form-item label="险金户头">
          <el-select v-model="st.aaa030" filterable clearable placeholder="选户头(aaa030)" style="width:220px"
                     allow-create default-first-option>
            <el-option v-for="h in st.heads" :key="h.aaa030" :value="String(h.aaa030)"
                       :label="h.aaa030 + ' ' + (h.aaa031 || '')"/>
          </el-select>
        </el-form-item>
        <el-form-item label="业务年月">
          <el-date-picker v-model="st.aae002" type="month" value-format="YYYYMM" style="width:110px"/>
        </el-form-item>
        <el-form-item label="参保属地">
          <el-select v-model="st.aaa020" filterable style="width:220px">
            <el-option v-for="d in st.districts" :key="d.id" :value="d.id" :label="(d.label || '') + ' ' + d.id"/>
          </el-select>
        </el-form-item>
      </el-form>
      <el-tabs v-model="st.tab">
        <el-tab-pane v-for="K in KINDS" :key="K.key" :name="K.key" :label="K.label">
          <div class="kv">{{ K.page }} · 生成名单=PKG_保险人员增减.{{ K.gen }}(flag={{ K.flag }}, bc63 五险种后端 e2e 绿)</div>
          <el-form inline size="small">
            <wb-dsf-tip :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="查询" btn="查询合同"
              note="GET REQ-tdca_cont-tc90Store-Q (tc90Store 共表, 每页 10 行)">
              <el-button :loading="st.busy" @click="loadTc90()">查询合同</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="K.gzb" :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="生成工资表"
              :note="'东软 jsid_create1→tdcax_cont.jsp:89→tdcax_cont.js:402-428 doCreate1: 门「请校验必录项!」(半角叹号·form_1.validate 户头+年月)+PROC PKG_保险人员增减.PRC_省医保工资表(aaa030+aae002+aae011+aaa100=参保地代码·旧 jsid_aaa100 区划树→新=参保属地下拉同源 12 位)+「生成成功」→doQuery; 新承载=TdcahGzbProc(49fb702 W2 移植·TC9W_BP07 重建)·旧体无 COMMIT=新 @Transactional 等义申报(正本件 prc_gzt_diff.md)'">
              <el-button type="primary" @click="gzbGzt(K.key)">生成工资表</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="K.jy" :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="导出减员"
              :note="'东软 jsid_jy→tdcaf_cont.jsp:113→tdcaf_cont.js:16→doJy :293-316: 行数门「无可导出数据!」(:296 半角)+户头门「请先选择险金户头名称!」(:300 半角·jsid_aaa030_bz=险金户头 select 值一参双用: hql aaa030 过滤+bz 分支==&quot;1&quot;→tdcad_chjy_export else tdcad_rzjy_export 两模板·单位编号/名称异)→specialExport1→IOUtilTxt 填充(createRow(i+8) 行 8+N 起写·行 8+N..23 尾部样本 □/√ 残留如实复刻·标题块陈旧字面量随模板); 新承载=GET /wb/af-jy-export(hql JS 拼→参数化注入面+aa10 内联 F_GET_AAA103 055 裁定)+blob 市医保减员登记表.xls(:311)'">
              <el-button @click="afJyExp(K.key)">导出减员</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="K.xcbexp" :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="导出新参保"
              :note="'东软 jsid_export→tdcax_cont.jsp:124→tdcax_cont.js:22→doExport :316-336: 两门同 af 形(「无可导出数据!」:317/「请先选择险金户头名称!」:321 半角同文)→22 列 hql(abp001..abp00k+aab004+zynum 原值直出无翻译=裁定⑧)order by aac002→tdcax_export.xls(createRow(i+2) 行 0-1 标题+填写规则保留·col21 zynum 无头尾列=裁定⑦ quirk)·filename=省医保新参保报盘(:334); 新承载=GET /wb/ax-xcb-export(参数化)+blob 同名.xls'">
              <el-button @click="axXcbExp(K.key)">导出新参保</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="K.gzbprint" :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="生成工资表"
              :note="'东软 jsid_print→tdcax_cont.jsp:130→tdcax_cont.js:51→doPrint :505-529——⚠与本叶上方 jsid_create1(:89·486 gzb 键·icon user)同名双键「生成工资表」分立(本键 icon print): 门「请校验必录项!」(半角)→PRC_省医保工资表 四参(aaa030_bz+aae002+aae011+aaa100→AAA110 槽=486 载荷形 aaa110=st.aaa020 等义申报沿用)→appCode==-1 alert errMsg→成功支无 toast 无刷新(裁定⑨·与 create1=「生成成功」+doQuery 行为异分立如实)→window.open 报表窗(reportId=02c4dbaa·para &amp;aaa020=aaa100&amp;y=aae002.substr(0,4)&amp;m=substr(4,6) :518-521); 新承载=同 proc+M22 转译报表窗(单页全量=分页 chrome 不复刻申报)=489 裁② 挂账解除件'">
              <el-button @click="gzbPrint()">生成工资表</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="K.save" :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="保存"
              :note="'东软 btn_save→tdcaf_cont.jsp:114→tdcaf_cont.js:15→doSave :278-289: 门 getSelectedRowIndexs()&gt;0 else「无可操作数据！」(全角·:288)→setItemValue(&quot;aae036&quot;,getCurrentDBTime())→setInteraction(REQ-tdcaf_cont-tc9w1Store-Commit)→save→「保存成功！」(全角·:284)→doQuery; 旧 grid_1 单选(jsp:91 selectType single)=行选承载·非多选批量; 新=名单表 current-change 单选+客户端时间戳 aae036(旧 getCurrentDBTime 同页取时等义申报)+POST interaction 整行 __state=modified→成功一次刷新'">
              <el-button type="success" @click="saveAf(K.key)">保存</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="K.jybg" :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="减员表格"
              :note="'东软 jsid_jybg→tdcaf_cont.jsp:115→tdcaf_cont.js:17→doPrint :351-375: 门「请校验必录项!」(半角·form_1.validate)→window.open 报表窗直开(reportId=788f40a5·para &amp;aaa030&amp;aae002&amp;aaa100(旧 jsid_aaa100 区划→新 st.aaa020 同源 12 位等义·gzb 486 同族)+abp016=1+atc9w1=3 字面量·无 PRC 前置); 新承载=/wb/report-pilot/static M22 转译(492 定谳: 副标题/「单位：元」/「或养老金」定义在册产物不渲染=引擎同构·单页全量=Linage 分页 chrome 不复刻·seqNum() 小写 verbatim=ExprEval 492 起大小写不敏感)'">
              <el-button @click="afJybg()">减员表格</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="K.knbj" :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="跨年补缴名单"
              :note="'东软 jsid_knbj→tdcax_cont.jsp:131→tdcax_cont.js:20→doKnbj :484-504: 门「请校验必录项!」(半角叹号·form_1.validate)+DialogUtil 弹窗 tdcax_dialog_knbj.jsp(1200x550·dialogData aaa030/aaa100/aae002 三参)+弹窗内查询/重置/关闭三键; 弹窗查询=GET REQ-51f80b9111db48e1b4a5a59e749be517(LemisBusinessMgrPoJo.query·xml:16 实锚)条件 aaa000=&quot;2&quot;+三参+姓名/身份证可选·order atc900 desc; 主窗 onComplete→queryTc93()=跨页死引用(定义在 tddd_dialog_compute.js·ReferenceError 不可见)=新侧关闭零动作等义申报; 新承载=EP el-dialog(append-to-body)同形内嵌'">
              <el-button @click="knbj(K.key)">跨年补缴名单</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="K.doin" :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="合同" btn="转入"
              :note="'东软 jsid_in→tdcax_cont.jsp:195→tdcax_cont.js:37→doIn :447-479 复杂流程: 门「请至少选择一条数据!」(半角叹号·grid_2 单选)+confirm「确认转入？」(全角问号)+按 atc900 查 TC90(REQ-tdcax_cont-tc9w2Store-Q 挂 tc90Store=LemisBusinessMgrPoJo 按 store 元数据表操作·xml 实锚——REQ 名带 tc9w2 系旧复用怪形如实注)→首行 atc90pa(TC90.atc90pa varchar3 医保状态)清空→REQ-…-Commit update; 「保存成功」(无叹号)=旧异步循环外立即弹时序缺陷照录→新=完成后一次刷新(有意差异申报); 旧选择源=v_tc90_xzyb_2 专用视图→新=通用 TC90 表(承载差申报·atc900 同源)'">
              <el-button type="success" @click="doInTc()">转入</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="K.doina" :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="转入"
              :note="'东软 jsid_in→tdca_cont.jsp:212→tdca_cont.js:51→doIn :580-617: 门「请至少选择一条数据!」(半角叹号·旧 grid_2 jsp:187 selectType multiple=v_tc90_xzsbStore 视图多选→新 TC90 合同网格单选=选择源承载差申报·ax 同形)→confirm「确认转入？」(全角问号)→按 atc900 查 TC90(REQ-tdca_cont-tc90Store-Q·tc90Store)→首行 atc90p 清空(TC90.atc90p varchar3·⚠与 ax 清 atc90pa 异列分立勿类推)→REQ-f9192e418a4e4b85978d45b03f3685a7 save(name=提交到审核·xml 实锚·与 doconfirm 同 REQ 异 store 复用怪形如实注); var i 闭包逃逸 if(i==rows.length) 回调时恒真(:600·doQuery1 每回调必触发重复刷新支·609 勘微② 勘正非死支)+「保存成功」(:608 无叹号)循环外立即弹=时序缺陷照录→新=完成后一次刷新'">
              <el-button type="success" @click="doInTd()">转入</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="K.axcb" :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="导出新参保"
              :note="'东软 jsid_export→tdca_cont.jsp:138→tdca_cont.js:20→doExport :337-368: 门序=仅行数门「无可导出数据!」(:341 半角·无户头门=#2-#4 才有如实分立)→39 列 hql(abp001..abp012·裸 null 第35列「是否参加商业意外险」恒空 quirk verbatim)where allcon(atc9w1=1+年月+户头·order atc9w0)→specialExport1→IOUtilTxt.object2ExcelTc9wHtjcbaexp(:1569): 模板 tdca_export_xcb.xls(md5 f48690ca… 字节级拷入)·createRow(i+1) 行0 表头保留·filename=社保新参保报盘(:416); 新承载=GET /wb/a-xcb-export(hql JS 拼→参数化注入面)+blob 同名.xls'">
              <el-button @click="aXcbExp(K.key)">导出新参保</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="K.xxb" :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="导出续保"
              :note="'东软 jsid_export1→tdca_cont.jsp:139→tdca_cont.js:21→doExport1 :366-392: 门序=仅户头门「请先选择险金户头名称!」(:371 半角·无行数门)→specialExport2[hqlTitle 9 数据列+尾 token tdca_export1·hql aac001,abp001,aac002,aac003,abp014,abp013,abp011,abp012,abp00x where allcon·filename=社保续保报盘]; 旧 object3Excel 尾 token 分发不匹配→兜底 tddb_export.xls 模板+token 字面空列=旧伪影形; 新承载=api.exportCsv 9 列 verbatim(af/be 同 specialExport2 机制=exportCsv 等义·回执 486 批C 乙一波)·尾 token 列不搬+行序差申报'">
              <el-button @click="aXbExp(K.key)">导出续保</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="K.zysb" :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="增员申报表"
              :note="'东软 jsid_export2→tdca_cont.jsp:143→tdca_cont.js:22→doPrint :393-408(connect 注释「导出续保报盘」=陈旧转述照录非依据·铁律10): 门=仅户头门「请先选择险金户头名称!」(:398 半角)→window.open 报表窗(reportId=d5506e60·para &amp;aaa030&amp;aae002 直开无 PRC 前置); :23 doExport2(:407-436 12 列)connect 已注释=死函数不搬; 新承载=M22 转译(ReportPilotTdcaLayout 16 列 13 带·写死值四处 0301000484/张英/张洪山/85611172 quirk 照录·单页全量=分页 chrome 不复刻)'">
              <el-button @click="aZysb()">增员申报表</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="K.xzzp" :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="新系统增员报盘"
              :note="'东软 jsid_export3→tdca_cont.jsp:144→tdca_cont.js:24→doExport3 :437-472: 门序=仅户头门「请先选择险金户头名称!」(:443 半角·无行数门)→specialExport2[hqlTitle 7 列+尾 token tdca_export1 同伪影形·hql aac002,aac003,ABP109,ABP102,ABP103,ABP104,ABP105 where allcon·filename=新系统增员报盘]; 新承载=api.exportCsv 7 列 verbatim(同导出续保申报形)'">
              <el-button @click="aXzZp(K.key)">新系统增员报盘</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="K.bjysb" :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="减员申报表"
              :note="'东软 jsid_export1→tdcb_cont.jsp:122→tdcb_cont.js:20 connect doPrint→doPrint :171-183: 门=仅户头门「请先选择险金户头名称!」(:175 半角)→window.open 报表窗(reportId=c1bd90e4·para &amp;aaa030&amp;aae002 直开无 PRC 前置); :19 doExport1(:184-201 8 列)connect 已注释=死函数不搬(死支申报); 新承载=M22 转译(ReportPilotTdcbLayout 10 列 11 带·写死值四处 0301000484/张英/张洪山/85611172 quirk 照录·ds3 报增条件复制残留 atc9w8=1 and atc9w1=1 照录=减员表查报增数据·单页全量=分页 chrome 不复刻)'">
              <el-button @click="bJysb()">减员申报表</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="K.bexp2" :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="新系统减员报盘"
              :note="'东软 jsid_export2→tdcb_cont.jsp:123→tdcb_cont.js:21→doExport2 :202-220: 门序=仅行数门「无可导出数据!」(:204 半角·无户头门=与 a 叶 #4 户头门形差如实)→specialExport2[hqlTitle 6 列(个人编号,证件类型,证件号码,姓名,减少原因,减少时间 半角逗号 verbatim)·hql aaa001,abp001,aac002,aac003,ABP201,ABP202 where +allcon(面内全局变量依赖 doQuery :343 先跑 quirk 照录→新自带条件无此依赖=有意差异申报)·filename=新系统减员报盘]; 新承载=api.exportCsv 6 列 verbatim·REQ=本叶名单同源默认零回归(同导出申报形)'">
              <el-button @click="bExp2(K.key)">新系统减员报盘</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="K.ado" :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="已申报"
              :note="'东软 jsid_do→' + (K.key === 'b' ? 'tdcb_cont.jsp:125→tdcb_cont.js:27 connect→doconfirm :392-422: 门=多选空「请至少选择一条数据!」(:419 半角·旧 grid_1 selectType:multiple jsp:103)=名单表 selection 多选承载→confirm「确认申报？」(全角问号)→循环 setItemValue(atc9w2,1)→REQ-49dcd4f7 save(LemisBusinessMgrPoJo.update 按主键 UPDATE TC9W·xml 实锚 applicationContext-tdcb_cont.jsp.xml name=提交审核)→「保存成功」(:408 无叹号 verbatim)·quirk: i 逃逸 if(i==rows.length) 恒真死条件+save 回调无 doQuery 调用亦无注释行=保存后不刷新(与 tdca 注释行形异同果如实注→新同不刷新零顺改)' : 'tdca_cont.jsp:146→tdca_cont.js:25→doconfirm :621-658: 门=多选空「请至少选择一条数据!」(:656 半角·旧 grid_1 selectType multiple jsp:106)=名单表 selection 多选承载→confirm「确认申报？」(全角问号)→循环 setItemValue(atc9w2,1)→REQ-f9192e41 save(LemisBusinessMgrPoJo.update 按主键 UPDATE TC9W·xml 实锚)→「保存成功」(:648 无叹号 verbatim·与 af「保存成功！」分立)·quirk: i 逃逸 if(i==rows.length) 恒真死条件+doQuery 被注释=保存后不刷新 verbatim 忠实(新同不刷新零顺改)')">
              <el-button type="success" @click="aDoConfirm(K.key, &quot;1&quot;)">已申报</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="K.aundo" :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="未申报"
              :note="'东软 jsid_undo→' + (K.key === 'b' ? 'tdcb_cont.jsp:126→tdcb_cont.js:47 connect→undoconfirm :423-452 与 doconfirm 全同构: confirm「取消申报？」(全角问号)→atc9w2=0→REQ-49dcd4f7 save→「保存成功」(:438 无叹号 verbatim)·不刷新同已申报键(旧回调无 doQuery 亦无注释行·与 tdca 形异同果如实注)' : 'tdca_cont.jsp:147→tdca_cont.js:26→undoconfirm :659-696 与 doconfirm 全同构: confirm「取消申报？」(全角问号)→atc9w2=0→REQ-f9192e41 save→「保存成功」(:686 无叹号)·不刷新同已申报键(旧 doQuery 注释 verbatim 忠实)')">
              <el-button type="warning" @click="aDoConfirm(K.key, &quot;0&quot;)">未申报</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="K.knbja" :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="跨年补缴名单"
              :note="'东软 jsid_knbj→tdca_cont.jsp:148→tdca_cont.js:27→doKnbj :697-716: 门「请校验必录项!」(:699 半角·旧门=户头+年月 无属地·与 ax 形差如实)→DialogUtil 弹窗 tdca_dialog_knbj.jsp(550x1200)→弹窗 doQuery=GET REQ-e6dbc1dc(xml 实锚)条件 aaa000=&quot;1&quot;(ax 版=2)+aaa030+aaa020+aae002+姓名/身份证可选·order atc900 desc; onComplete→queryTc93()=跨页死引用(定义在 tddd_dialog_compute.js·ReferenceError 不可见)=关闭零动作等义(ax 先例同款); 新承载=复用 st.knbj 弹窗按 k 分面(REQ/aaa000)'">
              <el-button @click="knbjA()">跨年补缴名单</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="生成名单"
              :note="'PROC '+ZR+K.gen+'(aaa030+aae002+flag='+K.flag+'+aae011+'+K.param+'=参保属地12位, 107 单返工后真数据可命中)'">
              <el-button type="primary" :loading="st.grids[K.key].busy" @click="gen(K.key)">生成名单</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="K.emp" :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="报增员工"
              :note="'PROC '+ZR+K.emp+'(id=atc900+aae002+aaa030+aaa020=参保属地12位+aae011; 旧页面传名册行 aaa100, 同属12位)'">
              <el-button type="success" :disabled="!st.tc90sel" @click="emp(K.key)">报增员工</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="K.key === 'a' || K.key === 'ay' || K.gridexp" :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="网格导出"
              :note="'东软 toolbar export=&quot;1&quot;→' + (K.key === 'a' ? 'tdca_cont.jsp:205 名单网格'
                : K.key === 'ay' ? 'tdcf_cont.jsp:123 (ay 叶实挂 tdcf 面网格·tdcad_cont.jsp:129 toolbar 无 export·池 2a 申报注)'
                : K.key === 'af' ? 'tdcaf_cont.jsp:107 toolbar(tc9w1Store_grid)'
                : 'tdcax_cont.jsp:188 toolbar(tc9w2Store_grid)')
                + '; 新承载=api.exportCsv 同本叶名单 REQ(K.q 分面)·列=捕获 allCols 回退通用 6 列'">
              <el-button @click="expGrid(K.key)">网格导出</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="K.mgexp" :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="导出"
              :note="'东软 jsid_export→' + (K.key === 'b'
                ? 'tdcb_cont.jsp:119→tdcb_cont.js:18→doExport :153-170: 行数门「无可导出数据!」(:155 半角·无户头门)+specialExport2 6 列[个人编号,证件类型,证件号码,姓名,变更原因,变更时间]atc9w1=&quot;3&quot;+年月/户头/属地条件 无 order(:163 实条件·:162 注释行 atc9w8 死串照录=非实条件)·filename=社保报减人员名册·REQ=本叶名单同源默认零回归'
                : K.key === 'af'
                ? 'tdcaf_cont.jsp:109→tdcaf_cont.js:149-164 doExport: 行数门「无可导出数据!」+specialExport2 6 列[医保个人编号,证件号码,姓名,所属单位,变更原因,变更时间]atc9w1=&quot;3&quot;+年月/户头/属地条件 order by aae036·filename=医保报减人员名册(con 死变量 atc9w8 :156 建而未用=非实条件)'
                : 'tdcbe_cont.jsp:108→tdcbe_cont.js:148-164 doExport: 行数门同文+specialExport2 6 列[医保个人编号,姓名,公民身份号码,变更原因,变更时间,单位名称]atc9w1=&quot;3&quot;+年月/户头条件 无 order·filename=医保报减人员名册——两叶列序 verbatim 分立')
                + '; 新承载=api.exportCsv 6 列 verbatim·申报: 行序差(引擎无 order)+be 复用 REQ-tdcax_cont-tc9w2Store-Q(tc9w2 同 store·tdcbe 面零注册交互)'">
              <el-button @click="expMd(K.key)">导出</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="确认可报盘"
              note="需后端: PKG_人才派遣.PRC_COM_TC9W 在册但配套增减确认 proc 缺(9 件清单随回执)——整键待核发后接线">
              <el-button disabled>确认可报盘</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单"
              btn="过月撤销/批量修改/导入"
              :note="K.key === 'af'
                ? '需后端: 增减确认/过月 proc 本险种缺(清单随回执); 批量修改/导入=旧端映射 Q 无独立后端; 过月撤销=旧自隐键(tdcaf_cont.js :40 display:none+8091 完整树运行态 none 双证·487 整改勘正)运行态不可达·观察非缺陷照录——置灰占位=两头不可达形状改铸申报'
                : '需后端: 增减确认/过月/过月撤销 3 proc 本险种缺(清单随回执); 批量修改/导入=旧端映射 Q 无独立后端'">
              <el-button disabled>过月撤销/批量修改/导入</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="K.clr" :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="查询" btn="清空条件"
              :note="'东软 btn_reset→' + (K.key === 'b' ? 'tdcb_cont.jsp:100 btn_reset→tdcb_cont.js:15→doReset :372-391: query store reset+addRow+form_1 rebind+doClearAa03Bz(:131-135 户头清+名单网格清空 setDataStore(null))·解禁注释族(:379-389 不搬); 新承载=年月恢复当前月+户头清空+名单网格清空回页 1'
                : K.key === 'bo' ? 'tdcbo_cont.jsp:92 doReset: form_1.reset(年月)+名单网格清空+doClearAa03Bz 户头清空+解禁置灰键族(不搬); 新承载=年月恢复当前月+户头清空+名单网格清空回页 1'
                : K.key === 'a' ? 'tdca_cont.jsp:103 btn_reset→tdca_cont.js:18 resetForm: tc9wStore_query reset+addRow+form_1 rebind(查询区清空·名单网格不动=与 ag/bo 差异如实注); 新承载=年月恢复当前月·网格不动'
                : K.key === 'af' ? 'tdcaf_cont.jsp:88 btn_reset→tdcaf_cont.js:335-350 doReset: form_1.reset(年月)+解禁 jsid_export(不搬)+tc9w1Store_grid reset+grid_1 重挂(网格清); 新承载=年月恢复当前月+名单网格清空回页 1'
                : K.key === 'ax' ? 'tdcax_cont.jsp:92 btn_reset→tdcax_cont.js:152-174 resetForm: query reset+addRow+form_1 rebind+解禁三键(不搬)+grid reset+null+年月回当前+jsid_aaa100.setValue(&quot;229900000000&quot;)省直默认回填; 新承载=年月恢复当前月+属地恢复省直+名单网格清空'
                : K.key === 'be' ? 'tdcbe_cont.jsp:88 btn_reset→tdcbe_cont.js:296-315 doReset: 首行 alert() 调试残留(旧活 bug·观察席裁④剔除=缺陷修复申报形)+form_1.reset+doClearAa03Bz(:183 户头清)+解禁 jsid_export(不搬)+grid reset+重挂; 新承载=年月恢复当前月+户头清空+名单网格清空'
                : 'tdcag_cont.jsp:88 doReset: form_1.reset(年月)+名单网格清空+解禁置灰键族(不搬); 新承载=年月恢复当前月+名单网格清空回页 1')">
              <el-button @click="clrCond(K.key)">清空条件</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="K.clr" :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="重置"
              :note="'东软 btn_reset1→' + (K.key === 'b' ? 'tdcb_cont.jsp:171 btn_reset1→tdcb_cont.js:39 connect→resetForm1 :111-115: form_2(历史异议信息查询 store=tc9wStore_q) reset+addRow+rebind(网格不动); tab2 页签活键双证(静态 jsp:132 ContentPane 无隐藏+js:39 connect+:42-45 隐表 jsid_import/btn_gycx/btn_gy/jsid_commit 四件不含+8091 运行态 probe548_tab2 点 tab2 vis 翻转 5/5 btn_reset1 可点零 pageerror)·历史异议信息查询域未随迁(面未建)→新承载=合同(TC90)选择清空·网格不动'
                : K.key === 'a' ? 'tdca_cont.jsp:184 btn_reset1→tdca_cont.js:44 resetForm1: v_tc90_xzsbStore_1 reset+addRow+form_2 rebind(报增员工名册查询域·网格不动); 域未随迁(403 账缺域)→新承载=合同(TC90)选择清空·网格不动'
                : K.key === 'af' ? 'tdcaf_cont.jsp:160 btn_reset1→tdcaf_cont.js:114-118 resetForm1: tc9w1Store_q reset+addRow+form_2 rebind(网格不动); 名册查询域未随迁(403 账缺域)→新承载=合同(TC90)选择清空·网格不动'
                : K.key === 'ax' ? 'tdcax_cont.jsp:168 btn_reset1→tdcax_cont.js:129-133 resetForm1: v_tc90_xzyb_2Store_1 reset+addRow+form_2 rebind(网格不动); 名册查询域未随迁→新承载=合同(TC90)选择清空·网格不动'
                : K.key === 'be' ? 'tdcbe_cont.jsp:156 btn_reset1→tdcbe_cont.js:113-118 resetForm1: tc9w2Store_q reset+addRow+form_2 rebind(网格不动); 名册查询域未随迁→新承载=合同(TC90)选择清空·网格不动'
                : (K.key === 'bo' ? 'tdcbo_cont.jsp:160' : 'tdcag_cont.jsp:156')
                + ' resetForm1: form_2 报增员工名册查询 store reset+rebind(网格不动); 名册查询域未随迁(403 账缺域)→新承载=合同(TC90)选择清空·网格不动')">
              <el-button @click="rstCond()">重置</el-button>
            </wb-dsf-tip>
          </el-form>
          <h4>合同(TC90)</h4>
                              <wb-cols-panel v-if="!legacyOn()" :k="'report|' + K.key + '#1'" :all="['atc900','aac003','aac002','atc90a','atb930','aae100']"></wb-cols-panel>
<el-table v-if="!legSwap('report|' + K.key, 1)" :data="st.tc90" size="small" border max-height="280" highlight-current-row
                    @current-change="r=>st.tc90sel=r">
            <el-table-column v-for="c in colShow('report|' + K.key + '#1', ['atc900','aac003','aac002','atc90a','atb930','aae100'])" :key="c" :prop="c" min-width="90">
              <template #header>
                <div style="line-height:1.15;padding:1px 0">
                  <div>{{ zh(c) }}</div>
                  <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                </div>
              </template>
            </el-table-column>
          </el-table>                    
                    <wb-legacy-table v-if="legSwap('report|' + K.key, 1)" :face="'report|' + K.key" :ti="1" :rows="st.tc90" :height="280"></wb-legacy-table>

          <wb-pager :page="st.tc90page" :page-size="st.tc90size" :total="st.tc90total" @change="(p, s) => loadTc90(p, s)" hint="主键升序同旧系统, 新提交行在尾页"/>
          <h4>名单(TC9W)</h4>
                              <wb-cols-panel v-if="!legacyOn()" :k="'report|' + K.key + '#0'" :all="tsAll('report|' + K.key + '#0', K.cols || RPT_COLS)" :def="K.cols || RPT_COLS"></wb-cols-panel><!-- 单551 C23: K.cols 分面(ag=TC9U 六列·bo=TC9W3 全合走默认) -->
<el-table v-if="!legSwap('report|' + K.key, 0)" :data="st.grids[K.key].rows" size="small" border :height="tH(400)" :highlight-current-row="K.key === 'af'" @current-change="r => { if (K.key === 'af') st.grids[K.key].sel = r }" @selection-change="r => { if (K.key === 'a' || K.key === 'b') st.grids[K.key].selRows = r }"><!-- 单547/548: a/b 叶 selection 多选承载旧 grid_1 selectType:multiple(tdca jsp:106/tdcb jsp:103)·af current-change 单选零触碰 -->
            <el-table-column v-if="K.key === 'a' || K.key === 'b'" type="selection" width="42"/>
            <el-table-column v-for="c in colShow('report|' + K.key + '#0', K.cols || RPT_COLS)" :key="c" :formatter="fmtCol" :prop="c" min-width="90"><!-- 单468 批3: fmtCol 前置形(493 课·:formatter 先于 :prop)=atc9w1/2/8 码表翻译·未登记列原值直显零触碰·单551 C23 K.cols 分面 -->
              <template #header>
                <div style="line-height:1.15;padding:1px 0">
                  <div>{{ zh(c) }}</div>
                  <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                </div>
              </template>
            </el-table-column>
            <el-table-column v-for="c in tsCols('report|' + K.key + '#0', K.cols || RPT_COLS)" :key="c" :formatter="tsFmt" :prop="c" min-width="150" :label="zh(c)"/>
          </el-table>
                    <wb-legacy-table v-if="legSwap('report|' + K.key, 0)" :face="'report|' + K.key" :ti="0" :rows="st.grids[K.key].rows" :height="tH(400)"></wb-legacy-table>

          <wb-pager :page="st.grids[K.key].page" :page-size="st.grids[K.key].pageSize" :total="st.grids[K.key].total" @change="(p, s) => loadGrid(K.key, p, s)"/>
          <pre class="log" v-if="st.log">{{ st.log }}</pre>
        </el-tab-pane>

        <el-tab-pane name="yy" label="参保异议查询">
          <el-form inline size="small">
            <wb-dsf-tip menu="人才派遣管理›员工异动/补退费管理›参保异议查询" page="五险一金 tdcan_cont" area="查询" btn="查询"
              note="GET REQ-tdcan_cont-tc9wStore-Q (tc9wStore_grid) 只读">
              <el-button type="primary" :loading="yy.busy" @click="yyLoad()">查询</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›员工异动/补退费管理›参保异议查询" page="五险一金 tdcan_cont" area="查询" btn="重置"
              note="东软 jsid_reset_sb→tdcan_cont.jsp:83 doResetSb: form_1.reset+tc9wStore_query reset+rebind+tab.selectChild(tab1) 回第一页签; 新 yy 无条件域(37 账② 缺域 5 候用户)→等义=回页 1 重查">
              <el-button @click="rstYy()">重置</el-button>
            </wb-dsf-tip>
            <el-checkbox v-model="yy.ts" style="margin-left:10px">时刻列</el-checkbox><!-- 单475 批2 最小开关(固定栅无面板·会话级) -->
          </el-form>
          <el-table :data="yy.rows" size="small" border :height="tH(340)">
            <el-table-column v-for="c in ['atc9w0','aac003','aae002','atc9w1','atc9w2','atc9w8','aaa050']" :key="c" :formatter="fmtCol" :prop="c" min-width="90"><!-- 单468 批3: yy 参保异议网格同形 fmtCol 前置形(493 课)=atc9w1 码表翻译(aae002 零行不改码 f9 裁③·原值直显) -->
              <template #header>
                <div style="line-height:1.15;padding:1px 0">
                  <div>{{ zh(c) }}</div>
                  <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                </div>
              </template>
            </el-table-column>
            <!-- 单475 批2 可选时刻列: 行源=iquery tc9wStore_grid 全行(tc9w aae036 35145/35145 全非空·ISO T 串)·固定栅最小开关形 -->
            <el-table-column v-if="yy.ts" prop="aae036__ts" min-width="150" show-overflow-tooltip :label="zh('aae036__ts')" :formatter="tsFmt"/>
          </el-table>
          <wb-pager :page="yy.page" :page-size="yy.pageSize" :total="yy.total" @change="(p, s) => yyLoad(p, s)"/>
          <div class="kv">异议处理=PRC_异议处理/医保异议同步(在册)——处理键随 hz.js 成果确认面, 此处只读</div>
        </el-tab-pane>
      </el-tabs>
      <el-dialog v-model="st.knbj.visible" title="跨年补缴名单" width="1200px" append-to-body :close-on-click-modal="false">
        <el-form inline size="small">
          <el-form-item label="姓名"><el-input v-model="st.knbj.aac003" clearable style="width:140px"/></el-form-item>
          <el-form-item label="身份证号"><el-input v-model="st.knbj.aac002" clearable style="width:180px"/></el-form-item>
          <wb-dsf-tip :menu="'人才派遣管理›员工异动/补退费管理›'+(st.knbj.k==='a'?'社保报增':'省医保报增')" :page="st.knbj.k==='a'?'五险一金 tdca_dialog_knbj':'派遣市医保 tdcax_dialog_knbj'" area="弹窗" btn="查询"
            :note="st.knbj.k==='a'
              ? '东软弹窗 btn_query→tdca_dialog_knbj.js doQuery :14-22(js :6 connect·jsp:56 label=查询): dialogData 三参 aaa030/aaa100/aae002(:9-11 与 ax 同构)·con aaa000=&quot;1&quot;+aaa030+aaa020+aae002+姓名/身份证可选(form_1 两域 jsp:39-48)·setOrder atc900 desc(:17)·REQ-e6dbc1dc4b60410b8c1d3ea09dee6fec(:18·LemisBusinessMgrPoJo query·xml 实锚)·进窗即查(:12 page_init 尾)·旧网格 selectType single(jsp:62)=新表格零选择列等义'
              : '东软弹窗 btn_query→tdcax_dialog_knbj.js doQuery: GET REQ-51f80b9111db48e1b4a5a59e749be517(LemisBusinessMgrPoJo query)条件 aaa000=&quot;2&quot;+aaa030/aaa020/aae002(主窗 dialogData 三参)+姓名/身份证可选·setOrder atc900 desc'">
            <el-button type="primary" :loading="st.knbj.busy" @click="knbjQuery()">查询</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip :menu="'人才派遣管理›员工异动/补退费管理›'+(st.knbj.k==='a'?'社保报增':'省医保报增')" :page="st.knbj.k==='a'?'五险一金 tdca_dialog_knbj':'派遣市医保 tdcax_dialog_knbj'" area="弹窗" btn="重置"
            :note="st.knbj.k==='a'
              ? '东软弹窗 btn_reset→tdca_dialog_knbj.js doReset :23-27(js :7 connect·jsp:57 label=重置): form_1.reset+RS tc08Store reset+grid 重绑——新=清两条件域+行集等义'
              : '东软弹窗 btn_reset→doReset: form_1.reset+RS reset(清行集)——新=清两条件域+行集等义'">
            <el-button @click="knbjReset()">重置</el-button>
          </wb-dsf-tip>
          <el-button @click="st.knbj.visible = false">关闭</el-button>
        </el-form>
        <el-table :data="st.knbj.rows" size="small" border max-height="380" v-loading="st.knbj.busy">
          <el-table-column v-for="c in ['aac003','aac002','aae000','ksny','jsny','aaa300','atb931','aaa031','aaa021']" :key="c" :prop="c" min-width="100">
            <template #header>
              <div style="line-height:1.15;padding:1px 0">
                <div>{{ zh(c) }}</div>
                <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
              </div>
            </template>
          </el-table-column>
        </el-table>
      </el-dialog>
    </div>`,
    setup() {
      onMounted(onMountedAll);
      // 单475 可选时刻列(T3 批1·回执 527 裁③): {col}__ts=同 wire 值第二显示槽, 默认隐藏面板勾选即显。
      // 候选面×列经前置腿 pretui_b1_final 定谳(tc9w/9w1/9w2 aae036 承载 35145/26769/4999 全非零;
      // aae136/aae236 三表 wire 无列=剔除)。原列截纯刀(批3 fmtCol 前置形)零触碰。
      const RPT_COLS = ["atc9w0", "aac003", "atc9w1", "aae002", "atc9w2", "atc9w8"];
      const TS_POOL = { "report|a#0": ["aae036__ts"], "report|b#0": ["aae036__ts"], "report|af#0": ["aae036__ts"], "report|ag#0": ["aae036__ts"], "report|ax#0": ["aae036__ts"], "report|be#0": ["aae036__ts"], "report|bo#0": ["aae036__ts"] };
      const tsAll = (k, base) => base.concat(TS_POOL[k] || []); // 面板全集=原池+__ts 候选
      const tsCols = (k, base) => (TS_POOL[k] || []).filter(c => WB.colsOn(k, c, base)); // 勾选过滤(默认隐藏)
      const tsFmt = (row, column) => { const v = row[String(column.property).slice(0, -4)]; return v ? String(v).replace("T", " ").slice(0, 19) : ""; }; // iso_t→yyyy-MM-dd HH:mm:ss 空值安全
      return { fmtCol: WB.fmtCol, st, KINDS, loadTc90, gen, loadGrid, emp, yy, yyLoad, clrCond, rstCond, rstYy, expGrid, expMd, gzbGzt, loadAaa030, saveAf, knbj, knbjQuery, knbjReset, doInTc, doInTd, afJyExp, afJybg, axXcbExp, gzbPrint, aXcbExp, aXbExp, aZysb, aXzZp, bJysb, bExp2, aDoConfirm, knbjA, api, zh: WB.zh, RPT_COLS, tsAll, tsCols, tsFmt };
    },
  };
})();
