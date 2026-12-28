/* 五险一金报盘: 从员工合同推导社保/医保 报增/报减名册, 列规范=东软名册网格
   (社保 tc9wStore_grid td/h/y; 医保 tc9w1Store_grid td/c/ay), 导出按局方模板
   (resources/baopan, POI 底稿生成): 社保→参保登记/停保 .xlsx; 医保→新参保/减员
   申报 .xls 按医保参保属地拆省(2299)/市打包 .zip。
   旧 TC9W/TC9W1 工作表新库为空(报增导入包生产即 INVALID 未移植), 故由合同变化推导。
   单541 增: 转款汇总表六打印键(tdhy tab4-8/tab11·#27-#32 M22 静态复刻)+
   派遣单位月费用结算查询区(#33 费用清单弹窗 bdeb761c 复刻+#34 grid_8 工具条导出)。 */
(() => {
  const { reactive, ref, onMounted } = Vue;
  const { api } = WB;

  const rp = reactive({ kind: "social", flow: "add", ym: "202611", aab001: null,
    log: "", busy: false });
  const cols = ref([]); const rows = ref([]); const units = ref([]);

  const kindName = () => rp.kind === "social" ? "社保" : "医保";
  const flowName = () => rp.flow === "add" ? "报增名册" : "报减名册";

  async function loadUnits() {
    try { units.value = (await api.wb("/units")) || []; } catch (e) { /* 保底 */ }
  }

  async function load() {
    if (!rp.ym) { ElementPlus.ElMessage.warning("选年月"); return; }
    rp.busy = true; rp.log = "";
    const tag = api.seqTag(rp); // 单452 M16 窄化: 序号令牌(wb 直查链同卫)
    try {
      const q = `kind=${rp.kind}&flow=${rp.flow}&ym=${rp.ym}` +
        (rp.aab001 ? `&aab001=${rp.aab001}` : "");
      const j = await api.wb("/roster?" + q);
      if (api.isStale(rp, tag)) return; // 单452 硬序: stale 判置 await 返回体首行·丢弃不触回填
      cols.value = j.columns || []; rows.value = j.rows || [];
      rp.log = `${kindName()}${flowName()} ${rp.ym}: 共 ${rows.value.length} 人` +
        (rows.value.length ? "" : "(该月无此类型变动)");
    } catch (e) { if (api.isStale(rp, tag)) return; ElementPlus.ElMessage.error(e.message); } // 单452: stale 失败不弹错
    rp.busy = false;
  }

  function exportXls() {
    if (!rows.value.length) { ElementPlus.ElMessage.warning("先报盘查询，再报盘导出"); return; }
    const q = `kind=${rp.kind}&flow=${rp.flow}&ym=${rp.ym}` +
      (rp.aab001 ? `&aab001=${rp.aab001}` : "") + `&aae011=${api.store.oper.aae011}`;
    window.open("/wb/roster-export?" + q);
  }

  // ── 单541 T2 转款汇总表六打印键(tdhy_cont.js connect :44/:82/:120/:164/:195/:235 →
  //    doTab4Print :430/doTab5Print :677/doTab6Print :920/doTab7Print :1282/doTab8Print
  //    :1497/doTab11Print :1753·六 label 均「转款汇总表」:516/:921/:1315/:1802/:2170/:2645)。
  // 险种标签三证互洽(2026-12-27 勘正·define_decode_census.log 勘正块): 页签标题(社保月
  // 转款情况:462/省医保:867/市医保:1261/省公积金:1748/市公积金:2116/工伤:2590)+jsid 前缀
  // (tab_sheb/tab_shengyib/tab_shiyib/tab_shenggjj/tab_shigjj/tab_gongs)+ds3 标题 verbatim
  // — 普查期「养老/生育/失业」简标证伪不搬。码值 atj000=SYS_CODELIST ATJ000('1'=当月转款/
  // '2'=当月补缴·备份库大写键实拍 work/ddcp541/codelist_atj000.log)。门文案字节级=半角
  // 叹号(cat -A :443/:695)。承载形变申报: 旧=六 tab 各自表单域组(年月/区划/户头[/数据
  // 来源] 六份重复)→新=共享域组+六按钮; tab4/tab11 三门(无数据来源门)逐键分态忠实。
  const ZK = [
    { k: "sheb", tab: "社保月转款情况(tab4)", label: "社保转款汇总表",
      note: "旧 connect tdhy_cont.js:44→doTab4Print :430 三门 para 三参(&aaa030&aae002&aaa020 无 atj000·定义内 atj000='1' 硬编码)→旧通道 Report-ResultAction.do→/wb/report-pilot/static 同参替换(M22 静态复刻); 空数据整带不渲染(expandEmpty)",
      id: "6a11ded6-4677-44db-a2a7-3921a426352b", atj: false },
    { k: "shengyib", tab: "省医保月转款情况(tab5)", label: "省医保转款汇总表",
      note: "旧 connect :82→doTab5Print :677 四门(+请先选数据来源! :695) para 四参(&…&atj000); ds5 非零行计数=死数据集不执行(规则⑦); 标题族B add_months 转译=PG 严格形有意差异",
      id: "64fbe1a4-6d5b-4fff-a111-a2a9b43f0259", atj: true },
    { k: "shiyib", tab: "市医保月转款情况(tab6)", label: "市医保转款汇总表",
      note: "旧 connect :120→doTab6Print :920 四门 para 四参; 定义 quirk: ds1/ds2 WHERE atj000='1' AND atj000=? 双条件(数据来源选补缴'2'恒零行=忠实)+ds3 AAE002+1 制表人带活引用; 旧年月域 blur 校验器 doCheckShiyibaae002(请输入正确的年月 :1780 亲读)不搬=el-date-picker 构造性不可达(形制差异申报)",
      id: "a96e2fdd-0dd0-4665-a47f-d1f437e8122e", atj: true },
    { k: "shenggjj", tab: "省公积金月转款情况(tab7)", label: "省公积金转款汇总表",
      note: "旧 connect :164→doTab7Print :1282 四门 para 四参; T8-T11 转账五带硬编码字面量 verbatim(长春省直住房公积金管理分中心等); ds8 SUM 首行=extraSingle 静态带",
      id: "da5702c7-e4a7-4cdc-8975-bb614ab3febb", atj: true },
    { k: "shigjj", tab: "市公积金月转款情况(tab8)", label: "市公积金转款汇总表",
      note: "旧 connect :195→doTab8Print :1497 四门 para 四参; ds5=aa03 AAA033 族+ds6 SUM(ATJ0E5)=数据驱动带(extraSingle)",
      id: "712a72fd-9cde-41ff-9ec9-f6ac60d44e64", atj: true },
    { k: "gongs", tab: "工伤月转款情况(tab11)", label: "省工伤转款汇总表",
      note: "旧 connect :235→doTab11Print :1753 三门 para 三参无 atj000→新端可空 NULL 绑→ds1 atj000=? 恒零行=空骨架渲染忠实; ds5 非零行计数=死数据集不执行; 邻键 doTab11Print1 :1775(基数调整转款→e984ac68)单551 C27 翻案已搬=同行第二键",
      id: "cfc84eb3-5289-4495-a815-13117441ff74", atj: false },
  ];
  const zp = reactive({ ym: new Date().getFullYear() + String(new Date().getMonth() + 1).padStart(2, "0"),
    aaa020: "220100000000", aaa030: null, atj000: null });
  const zpHeads = ref([]); const zpDistricts = ref([]);
  async function loadZpBase() {  // 户头=aa03×ab01 主档案(/aaa030s·旧 QuickSearch aaa030 同域);
    zpHeads.value = (await api.wb("/aaa030s").catch(() => [])) || [];   // 区划=aa12(/districts·旧地区树 aaa020 承载)
    zpDistricts.value = (await api.wb("/districts").catch(() => [])) || [];
  }
  function zkmxPrint(d) {  // 六键共用门链 verbatim(逐键 atj 分态: tab4/tab11 三门·tab5-8 四门)
    if (!zp.ym) { ElementPlus.ElMessage.warning("请先录入业务年月"); return; }
    if (!zp.aaa020) { ElementPlus.ElMessage.warning("请先选择区划名称"); return; }
    if (!zp.aaa030) { ElementPlus.ElMessage.warning("请先选择险金户头名称!"); return; }
    if (d.atj && !zp.atj000) { ElementPlus.ElMessage.warning("请先选数据来源!"); return; }
    // para 序 verbatim(&aaa030&aae002&aaa020[&atj000])·年月预置当前月=旧 reset 族同语义(resetShiyibForm :177)
    window.open(`/wb/report-pilot/static?reportId=${d.id}&aaa030=${zp.aaa030}&aae002=${zp.ym}` +
      `&aaa020=${encodeURIComponent(zp.aaa020)}` + (d.atj ? `&atj000=${zp.atj000}` : ""));
  }

  // ── 单551 C27 基数调整转款(doTab11Print1 :1775-1796·tab11 工伤叶第二键·541 期普查
  //    「不搬」翻案兑现): 三门同串 verbatim(:1780 请先录入业务年月/:1784 请先选择区划名称/
  //    :1788 请先选择险金户头名称! 半角!)→para 序 verbatim(:1791 &aaa030&aae002&aaa020
  //    &atj000="2" 字面量·非 zp.atj000=旧端写死)→Report-ResultAction.do→/wb/report-pilot/
  //    static 同参替换(M22 静态复刻 e984ac68·tj0f 12 列+九 sum 合计带+省工伤×年月标题带)。
  const ZK_JSTK_NOTE = "旧 connect :236→doTab11Print1 tdhy_cont.js:1775-1796: 三门(:1780/:1784/:1788 第三门半角!)→para &aaa030&aae002&aaa020&atj000=\"2\" 字面量(:1791·atj000=2 当月补缴非页域值)→M22 复刻 e984ac68(ds1 tj0f 12 列 order by xh/ds2 九 sum 裸数/ds3 标题「省工伤…月补缴明细」LIMIT 1)";
  function zkmxJstk() {
    if (!zp.ym) { ElementPlus.ElMessage.warning("请先录入业务年月"); return; }
    if (!zp.aaa020) { ElementPlus.ElMessage.warning("请先选择区划名称"); return; }
    if (!zp.aaa030) { ElementPlus.ElMessage.warning("请先选择险金户头名称!"); return; }
    window.open(`/wb/report-pilot/static?reportId=e984ac68-21cc-4dac-b0f0-c86bfe562ee3&aaa030=${zp.aaa030}&aae002=${zp.ym}` +
      `&aaa020=${encodeURIComponent(zp.aaa020)}&atj000=2`);
  }

  // ── 单551 C25/C26 市医保月异议反馈(tab6-5 pane jsp :1678-1743): form_4 三域(:1693
  //    aae002 医保年月/:1699 aac002 身份证号码/:1705 aaa030 险金户名称 QuickSearch)+
  //    doShiyibQuery4 :1096-1114(门=form validate else「请校验必录项!」半角! :1112·
  //    isLeader 分支 con=" abp016='2' and zzz011='"+oper.aae011+"' order by atc900 "
  //    非领导支在先/:1100 领导支=" abp016='2' order by atc900 "/:1102·REQ-tdhy_cont-
  //    tc9w_bp04Store-query :1107·旧 order by atc900→新交互引擎无 order=行序漂移申报)+
  //    resetShiyibForm4 :1115-1119(行集 reset+addRow+rebind+年月回当前月·不重查=清条件
  //    承载)+doIn :1964-1997/undoIn :1998-2031(门 length==1 else「请选择一条信息！」
  //    全角！→confirm「确认处理？」全角问号→getProcedure PRC_异议处理 paraIn=[atc9w0,
  //    '3',flag] 第5参 sync=true(:274-282 typeof undefined→false 缺省·显 true=同步阻塞,
  //    与 550 C10 缺省异步 quirk 异形分立·新 await=忠实)·PRM_AAE011 恒传字面量 '3'
  //    (:1972-1974/:2006-2008 verbatim)→PRC 在役重建 Jishu6YiyiChuliProc loadUser('3')
  //    PG sys_org_user_unit 零行=忠实报错腿「查询经办用户出错」(.60 备份库实拍 AAE011=
  //    '3'=0 行·PKG_保险人员增减 PACKAGE+BODY 双 INVALID 550 四证)·成功支「确认成功！」
  //    +resetForm+doShiyibQuery4=不可达守卫不搬(547 先例); err 支 appCode==-1 alert
  //    errMsg→新 catch errMsg 弹错同位)。grid_4 十列 jsp :1721-1734 verbatim(fixed
  //    aab004 175px/aac003 120px+header 八列·label=v_tc9w1_ab01Store.ds.js metaData
  //    亲拍·abp016/abp017 codelist lemis_codelist_*→AA10 族接线=白名单单551 扩)。 */
  const yy4 = reactive({ ym: new Date().getFullYear() + String(new Date().getMonth() + 1).padStart(2, "0"),
    aac002: "", aaa030: null, rows: [], row: null, busy: false });
  const YY4_COLS = [
    ["aab004", "单位名称", 175], ["aac003", "姓名", 120],
    ["aac002", "身份证号码", 115], ["aae002", "医保年月", 75], ["zynum", "增员编号", 100],
    ["aaa031", "险金户头名称", 120], ["abp016", "变更类型", 75], ["aae013", "备注", 100],
    ["abp00d", "联系电话", 100], ["abp017", "前台反馈结果", 100],
  ];
  const YY4_NOTES = {
    query: "旧 doShiyibQuery4 tdhy_cont.js:1096-1114: form_4 validate() 门(「请校验必录项!」半角! :1112)→isLeader 分支 con abp016='2'[ and zzz011=经办人](非领导支 :1100 在先/领导支 :1102)→REQ-tdhy_cont-tc9w_bp04Store-query :1107; 旧 order by atc900→新交互引擎无 order=行序漂移申报; aac002 可选域等义承载(knbj 先例)",
    reset: "旧 resetShiyibForm4 :1115-1119: 行集 reset+addRow({})+rebind+年月回当前月(aae002_)·不重查=网格不动 verbatim→新清条件域+年月回当前月·网格不动同旧",
    do: "旧 doIn :1964-1997 connect :140 btn_do: 单选门「请选择一条信息！」全角！(:1995)→confirm「确认处理？」(:1969 全角问号)→PRC_异议处理 paraIn=[atc9w0,'3','1'] 第5参 sync=true 同步(:1972-1974/:2006-2008·'3' 字面量)→err 支 appCode==-1 alert errMsg→新在役重建 Jishu6YiyiChuliProc(loadUser('3') 零行恒报错=忠实报错腿·成功支「确认成功！」不可达守卫不搬 547 先例)",
    undo: "旧 undoIn :1998-2031 connect :141 btn_undo: 与 doIn 全同构异 flag='2'(paraIn 第3位·门/confirm/同步参/err 支逐字同)→新 doIn4('2') 同腿",
  };
  const YY4_CODEFMT = { abp016: "ABP016", abp017: "ABP017" }; // jsp :1727/:1734 codelist 同名录→AA10 族
  const YY4_MAPS = {};
  for (const f in YY4_CODEFMT) YY4_MAPS[f] = reactive({});
  async function yy4LoadCodes() {  // 码表接线(yy.js loadYyCodes 同形·先注册后填 批7 课)
    const _maps = YY4_MAPS; for (const f in _maps) WB.codeFmt[f] = _maps[f];
    for (const cat of [...new Set(Object.values(YY4_CODEFMT))]) {
      try {
        const cs = await api.wb("/codes?category=" + cat);
        if (!cs || !cs.length) continue;
        for (const r of cs) for (const f in YY4_CODEFMT)
          if (YY4_CODEFMT[f] === cat) YY4_MAPS[f][String(r.aaa102)] = r.aaa103;
      } catch (e) { /* 拉取失败: 原码直显 */ }
    }
  }
  const fmt4 = (row, column, cellValue) => WB.fmtCell(column.property, cellValue); // yy.js fmtCol 同形
  async function load4() {  // doShiyibQuery4 承载: 门=年月非空(表单 validate 主录域等义)
    if (!yy4.ym) { ElementPlus.ElMessage.warning("请校验必录项!"); return; }
    yy4.busy = true;
    const tag = api.seqTag(yy4); // 单452 M16 窄化: 序号令牌
    try {
      const p = { store: "v_tc9w1_ab01Store", aae002: yy4.ym, abp016: "2" };
      if (!api.isLeader()) p.zzz011 = api.store.oper.aae011; // :1100 非领导支挂经办过滤
      if (yy4.aaa030) p.aaa030 = yy4.aaa030;
      if (yy4.aac002) p.aac002 = yy4.aac002; // 可选域等义(knbj 先例)
      const r = await api.iquery("REQ-tdhy_cont-tc9w_bp04Store-query", p);
      if (api.isStale(yy4, tag)) return; // 单452 硬序: stale 判置 await 返回体首行
      yy4.rows = r.rows || [];
    } catch (e) { if (api.isStale(yy4, tag)) return; ElementPlus.ElMessage.error(e.message); }
    yy4.busy = false;
  }
  function reset4() {  // resetShiyibForm4 :1115-1119 承载: 清条件域+年月回当前月·网格不动不重查
    yy4.aac002 = ""; yy4.aaa030 = null;
    yy4.ym = new Date().getFullYear() + String(new Date().getMonth() + 1).padStart(2, "0");
  }
  async function doIn4(flag) {  // doIn/undoIn 承载(flag '1'/'2'·门→confirm→PROC 同步序)
    if (!yy4.row) { ElementPlus.ElMessage.warning("请选择一条信息！"); return; } // 全角！:1995/:2029
    try { await ElementPlus.ElMessageBox.confirm("确认处理？", "提示", { type: "warning" });
    } catch (e) { return; } // 取消=零写
    try {
      await api.proc("PKG_保险人员增减.PRC_异议处理",
        { id: yy4.row.atc9w0, aae011: "3", flag }); // aae011 字面量 '3' verbatim(:1972-1974)=忠实报错腿
      // 成功支「确认成功！」+resetForm+doShiyibQuery4 不搬=不可达守卫(547 先例·
      // loadUser('3') PG 零行恒 JishuErr「查询经办用户出错」)
    } catch (e) { ElementPlus.ElMessage.error(e.message); } // err 支=alert errMsg 同位
  }

  // ── #33 派遣单位月费用结算查询(tdhy_cont.jsp tab10 :2482-:2594)+doView1 费用清单 ──
  // form_8 四域(:2484 verbatim label)+doQuery7 :1689-1698(createCondition form_8
  // "1=1 order by atc930"+REQ-tdhy_cont-tc93Store-query; :1690 aae002_bx 死变量不搬)+
  // resetForm7 :1699-1703(仅清条件不重查)+btn_view1 :2585→doView1 :1919-1975+
  // grid_8 40 列 JSP 序 verbatim(:2536-2594·label=tc93Store_grid.ds.js metaData
  // grid8_labels.log·cell5/cell28 atc93y1 重复列=旧网格双头 verbatim)。
  const FL_COLS = [
    ["aac003", "姓名", 90], ["aac002", "公民身份号码", 140], ["aae00b", "员工号", 80],
    ["atc93aa", "本次工资总额", 110], ["atc93y1", "扣款-单位工会经费", 130],
    ["bba200", "当月单位险金合计", 140], ["atb90a", "单位代理费", 100], ["atc93bf", "转款合计", 100],
    ["aaa301", "当月社保缴费基数", 130], ["aaa302", "当月医保缴费基数", 130], ["aaa303", "当月公积金缴费基数", 140],
    ["bba001", "当月养老单位缴", 110], ["baa001", "当月养老个人缴", 110],
    ["bba003", "当月失业单位缴", 110], ["baa003", "当月失业个人缴", 110],
    ["bba002", "当月医疗单位缴", 110], ["baa002", "当月医疗个人缴", 110],
    ["bba005", "当月生育单位缴", 110], ["bba004", "当月工伤单位缴", 110],
    ["caa001", "当月单位公积金月缴存额", 150], ["caa002", "个人公积金月缴存额", 140],
    ["atb90t", "当月公务员医疗补助单位缴", 160],
    ["atc93ba", "补缴及退款保险差额（单位）", 170], ["atc93be", "补缴及退款保险差额（个人）", 170],
    ["atc93bc", "大病险（单位承担）", 130], ["atc93bd", "大病险（个人承担）", 130],
    ["atc93y2", "扣款-大病险", 100], ["atc93y1", "扣款-单位工会经费", 130],
    ["atc93y3", "扣款-单位代理费", 120], ["atc93bb", "意外险（单位承担）", 130],
    ["atc93x1", "返还单位费用", 100], ["atc93x3", "个人交纳现金", 100], ["atc93yz", "扣款合计", 100],
    ["atc93ab", "累计应税金额", 110], ["atc93bg", "补缴及退款个人所得税", 150],
    ["atc93ad", "本次个人所得税(工资部分)", 160], ["atc93z1", "实发工资", 90],
    ["atc93z2", "税后扣除工会会费", 130], ["atc93z3", "税后扣除费用", 110],
    ["atc93c", "本次实发金额(合计)", 140]];
  const fq = reactive({ aab004: "", aac002: "", aac003: "", atb931: "", rows: [], busy: false, log: "" });
  const flRow = ref(null);
  async function feeQuery() {  // doQuery7 :1689-1698(模糊域 like %v%·order atc930·cap 200=交互面同形)
    fq.busy = true; fq.log = "";
    const tag = api.seqTag(fq);
    try {
      const q = ["aab004", "aac002", "aac003", "atb931"].map(k => `${k}=${encodeURIComponent(fq[k])}`).join("&");
      const r = await api.wb("/feelist-rows?" + q);
      if (api.isStale(fq, tag)) return;
      fq.rows = r.rows || []; flRow.value = null;
      fq.log = `查询结果 ${fq.rows.length} 行`;
    } catch (e) { if (api.isStale(fq, tag)) return; ElementPlus.ElMessage.error(e.message); }
    fq.busy = false;
  }
  function feeReset() {  // resetForm7 :1699-1703 verbatim: 仅清条件不重查
    fq.aab004 = ""; fq.aac002 = ""; fq.aac003 = ""; fq.atb931 = "";
  }
  function feeExport() {  // grid_8 toolbar export="1"(:2581)空行集门 verbatim(comps-all.js
    if (!fq.rows.length) {  // 网格导出框架链·全角逗号)→导出当前行集(同查询同 cap=同形)
      ElementPlus.ElMessage.warning("无可导出数据，请重新设置查询条件后再导出"); return;
    }
    const q = ["aab004", "aac002", "aac003", "atb931"].map(k => `${k}=${encodeURIComponent(fq[k])}`).join("&") +
      `&aae011=${api.store.oper.aae011}`;
    window.open("/wb/feelist-export?" + q);
  }
  const fd = reactive({ dlg: false, atb930: null, atc931: "", atc932: "", atc937: "", aae002: "", ts: 0 });
  // ── 费用清单写腿三键(单543·旧 tddd_dialog.js :24-121 忠实直译·用户直令 2026-12-27「旧系统有就补」) ──
  // 费用清单说明维护二级弹窗(旧 tddd_dialog_sm.jsp+sm.js 两页签两 form 双 store 双 interaction 键)
  const GEN_LINK = [  // sm.jsp tab_1 aaa043-048 A-F 组联系方式 desc verbatim
    { k: "aaa043", t: "A组联系方式" }, { k: "aaa044", t: "B组联系方式" },
    { k: "aaa045", t: "C组联系方式" }, { k: "aaa046", t: "D组联系方式" },
    { k: "aaa047", t: "E组联系方式" }, { k: "aaa048", t: "F组联系方式" }];
  const sm = reactive({
    dlg: false, tab: "gen",
    // tab_1 通用配置: aa04Store type='1' 全局行(sm.js doQuery :52-59)
    gen: { aaa041: "", aaa042: "", aaa043: "", aaa044: "", aaa045: "", aaa046: "", aaa047: "", aaa048: "" },
    genRow: null, genSnap: "",
    // tab_2 单位个性化: 选择器+展示域(旧 id_form bind v_ab01)+说明2 输入(旧 id_form_2 bind aa04Store_1)
    dwAtb930: null, dw: { atb904: "", aab004: "", aab00a: "", atb905: "", atb906: "", atb907: "", aaa042: "" },
    dwRow: null, dwSnap: "", dwAae001: "", dwPicked: null,
  });
  async function viewFee() {  // doView1 :1919-1975 门序 verbatim
    const r = flRow.value;
    if (!r) { ElementPlus.ElMessage.warning("请选择一条数据。"); return; }  // :1921-1924
    try {
      // checkIsHave atc93p='1' 门 :1932-1935(hql order by atc930 冗余尾=引擎冗余不搬)
      const g = await api.wb(`/feelist-gate?atb930=${r.atb930}&atc931=${r.atc931}` +
        `&atc937=${encodeURIComponent(String(r.atc937))}`);
      if (Number(g.notpass_cnt) > 0) {
        ElementPlus.ElMessage.warning("有未审核通关的工资信息,不能导出费用清单。"); return; }  // :1936 半角逗号 verbatim
      fd.atb930 = r.atb930; fd.atc931 = r.atc931; fd.atc932 = r.atc932;  // :1927-1933 行值原样
      fd.atc937 = String(r.atc937); fd.aae002 = r.aae002;
      fd.dlg = true;
    } catch (e) { ElementPlus.ElMessage.error(e.message); }
  }
  function feeChannel() {  // 旧 tddd_dialog.js :111 通道串(行值原样+aab004_1=(1,2)·旧开
    return `/wb/report-pilot/static?reportId=bdeb761c-8e76-42c0-801f-53fa79b0fcac` +  // tddd_dialog.jsp 同 salary tddd 侧)→同参替换
      `&atb930=${fd.atb930}&atc931=${fd.atc931}&atc937=${fd.atc937}&atc932=${fd.atc932}&aae002=${fd.aae002}` +
      `&aab004_1=(1,2)&ts=${fd.ts}`;  // ts=确认/撤销后 iframe 重载(旧 initPage :102-121 iframe.setSrc 同 URL 重载→EP :src 同值不触发=防缓存戳·承载形差异)
  }
  // ── 键1 费用清单确认(旧 doConfirm :64-100) ──
  async function feeConfirm() {
    try {  // :77-79 文案字节级 verbatim: 全角逗号+半角问号·title=提示信息
      await ElementPlus.ElMessageBox.confirm("确认后将不能再变更结算数据,是否继续?", "提示信息", { type: "warning" });
    } catch { return; }  // :86-87 no=静默返回
    try {
      await api.proc("PKG_费用结算.PRC_生成费用清单", {
        atb930: String(fd.atb930), atc931: String(fd.atc931), atc937: String(fd.atc937),
        aae002: String(fd.atc931),  // :84 quirk Q1: 第4参 doConfirm=atc931(doCancle=aae002 两变量值独立·旧两支 verbatim)
        lb: "1", aae011: String(api.store.oper.aae011) });
      ElementPlus.ElMessage.success("确认成功!");  // :93 半角!
      fd.ts++;  // initPage :102-121 报表重载
    } catch (e) { ElementPlus.ElMessage.error(e.message); }  // A54 族裁先例(salary 同族): appCode=-1 errMsg 透出 toast(旧=MessageBox.alert{message}=弹窗形·同族两形申报)
  }
  // ── 键2 撤销确认(旧 doCancle :35-62·无 confirm 弹窗直接门链) ──
  async function feeCancle() {
    try {
      // 门1 :37 TC93 aae314='1' 过月门(不带 aae002 条件)+门2 :42 TC8V 当月冲减门(带 aae002)——
      // 旧=两次独立取数→新=gate 一次带全参同取(判定序不变·承载形差异申报)
      const g = await api.wb(`/feelist-gate?atb930=${fd.atb930}&atc931=${fd.atc931}` +
        `&atc937=${encodeURIComponent(String(fd.atc937))}&aae002=${fd.aae002}`);
      if (Number(g.aae314_cnt) > 0) {
        ElementPlus.ElMessage.warning("已经过月,不能撤销清单确认!"); return; }  // :38 半角逗号+半角! verbatim(单545 勘误: 旧串逗号=半角 0x2C repr 直证·601 全角误记反置)
      if (Number(g.tc8v_cnt) > 0) {
        ElementPlus.ElMessage.warning("当月费用已经发生冲减,不能撤销!"); return; }  // :43 同(半角逗号+半角!·单545 勘误)
      await api.proc("PKG_费用结算.PRC_生成费用清单", {
        atb930: String(fd.atb930), atc931: String(fd.atc931), atc937: String(fd.atc937),
        aae002: String(fd.aae002),  // :48 quirk Q1: 第4参 doCancle=aae002
        lb: "2", aae011: String(api.store.oper.aae011) });
      ElementPlus.ElMessage.success("撤销成功!");  // :57 半角!
      fd.ts++;
    } catch (e) { ElementPlus.ElMessage.error(e.message); }  // A54 族同上(旧 :29-31 alert 形·同族两形申报)
  }
  // ── 键3 费用清单说明维护(旧 doQdwh :24-34 DialogUtil 弹 tddd_dialog_sm) ──
  async function openSm() {
    sm.dlg = true;
    try {
      // id_aae001 当月=旧 Jsdy :17 getDateByHql sysdate→gate db_ym 同源(now()·开窗拍一次=承载形差异申报:旧每次选中单元重取)
      const g = await api.wb(`/feelist-gate?atb930=${fd.atb930}&atc931=${fd.atc931}` +
        `&atc937=${encodeURIComponent(String(fd.atc937))}&aae002=${fd.aae002}`);
      sm.dwAae001 = g.db_ym || "";
      await smLoadGen();
    } catch (e) { ElementPlus.ElMessage.error(e.message); }
  }
  async function smLoadGen() {  // sm.js doQuery :52-59: type='1' 查全局行 bind row0
    const r = await api.iquery("REQ-322f3f603e634e8db988208b4ce28fde", { store: "aa04Store", type: "1" });
    const row = (r.rows || [])[0] || {};
    sm.gen = { aaa041: row.aaa041 || "", aaa042: row.aaa042 || "", aaa043: row.aaa043 || "",
      aaa044: row.aaa044 || "", aaa045: row.aaa045 || "", aaa046: row.aaa046 || "",
      aaa047: row.aaa047 || "", aaa048: row.aaa048 || "" };
    sm.genRow = row.aaa040 != null ? row : null;
    sm.genSnap = JSON.stringify(sm.gen);  // isModified 快照基线
  }
  function smClrDw() {  // sm.js clrJsdy :19-27: 清空选择→两 form 复位空行
    sm.dwAtb930 = null; sm.dwPicked = null;
    sm.dw = { atb904: "", aab004: "", aab00a: "", atb905: "", atb906: "", atb907: "", aaa042: "" };
    sm.dwRow = null; sm.dwSnap = "";
  }
  async function smPickDw(u) {  // sm.js Jsdy :28-49: 选中→v_ab01 反提展示域+aa04Store_1 atb930+aae001 查
    if (!u) { smClrDw(); return; }  // onClear→clrJsdy :11
    sm.dwPicked = u;
    try {
      // v_ab01_tb90_tb93Store atb930=X 等值(旧 setCondition atb930=X + REQ-322f :31-36 同源)
      const r = await api.iquery("REQ-322f3f603e634e8db988208b4ce28fde",
        { store: "v_ab01_tb90_tb93Store", atb930: String(u.atb930) });
      const row = (r.rows || [])[0] || u;
      sm.dw = { atb904: row.atb904 || "", aab004: row.aab004 || "",
        aab00a: row.aab00a == null ? "" : String(row.aab00a),
        atb905: row.atb905 || "", atb906: row.atb906 || "", atb907: row.atb907 || "",
        aaa042: sm.dw.aaa042 };
      // aa04Store_1 atb930+aae001 双等值(:37-39); 零行=addRow{type:'2',atb930,aae001}(:40-45)
      const r2 = await api.iquery("REQ-322f3f603e634e8db988208b4ce28fde",
        { store: "aa04Store_1", atb930: String(u.atb930), aae001: sm.dwAae001 });
      const w = (r2.rows || [])[0];
      sm.dwRow = w || null;
      sm.dw.aaa042 = w ? (w.aaa042 || "") : "";
      sm.dwSnap = JSON.stringify(sm.dw);
    } catch (e) { ElementPlus.ElMessage.error(e.message); }
  }
  async function smSaveGen() {  // sm.js doSave :51-61: isModified→save type='1' 全局
    if (JSON.stringify(sm.gen) === sm.genSnap) return;  // 无改动零动作零消息(旧同形)
    try {
      const row = { ...(sm.genRow || {}) };
      for (const k of ["aaa041", "aaa042", "aaa043", "aaa044", "aaa045", "aaa046", "aaa047", "aaa048"])
        row[k] = sm.gen[k];
      row.type = "1";
      row.__state = sm.genRow ? "modified" : "new";
      await api.interaction("REQ-fea6979ce1c94df8bb7c167c6967751b", { store: "aa04Store", rows: [row] });
      ElementPlus.ElMessage.success("保存成功。");  // 全角句号 verbatim
      await smLoadGen();
    } catch (e) { ElementPlus.ElMessage.error(e.message); }
  }
  async function smSaveDw() {  // sm.js doSaveDw :41-49: isModified→save type='2' 单位个性化(旧无未选单元门=不加)
    if (JSON.stringify(sm.dw) === sm.dwSnap) return;
    try {
      const row = { ...(sm.dwRow || {}) };
      row.type = "2";
      if (sm.dwPicked) { row.atb930 = sm.dwPicked.atb930; row.aae001 = sm.dwAae001; }
      row.aaa042 = sm.dw.aaa042;
      row.__state = sm.dwRow ? "modified" : "new";
      await api.interaction("REQ-fea6979ce1c94df8bb7c167c6967751b", { store: "aa04Store_1", rows: [row] });
      ElementPlus.ElMessage.success("保存成功。");
      if (sm.dwPicked) await smPickDw(sm.dwPicked);  // 重查回填(行值回读)
    } catch (e) { ElementPlus.ElMessage.error(e.message); }
  }
  const FEE_NOTES = {
    query: "旧 doQuery7 tdhy_cont.js:1689-1698: form_8 createCondition「1=1 order by atc930」+REQ-tdhy_cont-tc93Store-query(POJODS 泛型行集)→新=/wb/feelist-rows 同形(四模糊域 like+order atc930+cap 200); :1690 aae002_bx 死变量不搬",
    reset: "旧 btn_reset7→resetForm7 :1699-1703: getRS reset+addRow+rebind 仅清条件不重查 verbatim",
    view: "旧 btn_view1(:2585)→doView1 :1919-1975: 行选门「请选择一条数据。」:1921+checkIsHave atc93p='1' 门 :1932(hql order by 冗余尾=引擎冗余不搬)→「有未审核通关的工资信息,不能导出费用清单。」:1936 半角逗号 verbatim→DialogUtil 弹 tddd_dialog(600 高全宽)→新=只读弹窗 iframe(bdeb761c M22 静态复刻+行值原样+aab004_1=(1,2))",
    export: "旧 grid_8 toolbar export=\"1\"(:2581) unieap 客户端导出: 空行集门「无可导出数据，请重新设置查询条件后再导出」(comps-all.js 框架链 verbatim 全角逗号)→新=/wb/feelist-export .xlsx 40 列 JSP 序 verbatim(可用重建申报·文件名自拟)",
    dlg: "旧 tddd_dialog 三键 jsid_comfirm「费用清单确认」/jsid_cancle「撤销确认」/id_qd「费用清单说明维护」=写腿已落(单543·用户直令 2026-12-27「旧系统有就补」): 走在役 PROC PKG_费用结算.PRC_生成费用清单(317 批移植·dump 定谳 PRC_生成费用清单 不在 INVALID 错误行=依赖型 INVALID 源码可信)+gate 撤销双门; aab004_1=(1,2)=旧 tddd_dialog.js :111 参数面板残参原样透传(M22 不含参数面板=同 salary 287 批申报)",
    confirm: "旧 doConfirm :64-100: MessageBox.confirm「确认后将不能再变更结算数据,是否继续?」(半角逗号+半角问号·单545 勘误·title=提示信息)→PROC paraIn=[atb930,atc931,atc937,atc931,\"1\",aae011](:84 第4参=atc931 quirk Q1)→appCode==-1 alert errMsg→成功「确认成功!」+initPage 报表重载; :65-76 三注释死门+:85 PKG_RCPQ_FZ.PRC_CONFIRM_TJ02 注释备选=死支不搬",
    cancle: "旧 doCancle :35-62: 双门(:37 TC93 aae314='1'→「已经过月,不能撤销清单确认!」:38/:42 TC8V→「当月费用已经发生冲减,不能撤销!」:43·半角逗号+半角!·单545 勘误)→paraIn=[atb930,atc931,atc937,aae002,\"2\",aae011](:48 第4参=aae002)→「撤销成功!」+initPage; 无 confirm 弹窗直接门链 verbatim; 新=gate 一次带全参同取双门计数(旧两次独立取数·判定序不变)",
    qd: "旧 doQdwh :24-34 DialogUtil 弹 tddd_dialog_sm(「维护费用清单说明」)→新=二级弹窗叠加两页签: tab_1 通用配置(aa04Store type='1' 全局行·sm.js doQuery :52-59)+tab_2 单位个性化(v_ab01 反提展示域+aa04Store_1 atb930+aae001 双等值·零行 addRow{type:'2',atb930,aae001} Jsdy :28-49)",
    smSave: "旧 sm.js doSave :51-61/doSaveDw :41-49: isModified→REQ-fea6979ce1c94df8bb7c167c6967751b save→「保存成功。」(全角句号)→新=快照 diff 同形; doSaveDw 旧无未选单元门=不加; atb904 codelist 码转义→新直显(承载形差异)",
  };

  WB.pages.social = {
    template: `
    <div class="page">
      <el-form inline>
        <el-form-item label="险种">
          <el-select v-model="rp.kind" style="width:110px" @change="rows = []; cols = []">
            <el-option value="social" label="社保"/>
            <el-option value="medical" label="医保"/>
          </el-select>
        </el-form-item>
        <el-form-item label="名册">
          <el-select v-model="rp.flow" style="width:110px" @change="rows = []; cols = []">
            <el-option value="add" label="报增"/>
            <el-option value="cut" label="报减"/>
          </el-select>
        </el-form-item>
        <el-form-item label="年月">
          <el-date-picker v-model="rp.ym" type="month" value-format="YYYYMM"
                          placeholder="202611" style="width:120px"/>
        </el-form-item>
        <el-form-item label="单位(可空)">
          <el-select v-model="rp.aab001" filterable clearable placeholder="全部单位"
                     style="width:260px">
            <el-option v-for="u in units" :key="u.aab001" :value="u.aab001"
                       :label="u.aab001 + ' ' + u.aab004"/>
          </el-select>
        </el-form-item>
        <el-form-item>
          <wb-dsf-tip menu="员工异动/补退费管理(社保)" page="td/h/y 新增员工查询(tdhy)"
            area="查询条件" btn="查询" note="名册网格=tc9wStore_grid; 医保对应 td/c/ay 市医保(tdcay) tc9w1Store_grid">
            <el-button type="primary" :loading="rp.busy" @click="load">报盘查询</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="员工异动/补退费管理(社保)" page="td/h/y 新增员工查询(tdhy)"
            area="名册网格" btn="导出" note="东软导出名册后人工对局方模板贴数; 新系统直接生成局方可报盘文件(参保登记/停保 .xlsx, 医保拆省/市 zip), 属增强">
            <el-button type="success" @click="exportXls">报盘导出</el-button>
          </wb-dsf-tip>
        </el-form-item>
      </el-form>
      <div v-if="rp.log" class="kv">{{ rp.log }}</div>
      <el-table v-if="cols.length" :data="rows" size="small" border :height="tH(320)">
        <el-table-column v-for="c in cols" :key="c.key" :prop="c.key"
                         :label="c.label" min-width="90" show-overflow-tooltip/>
      </el-table>
      <div class="kv">增员=当月合同开始(atc90c)且生效; 减员=当月合同终止(atc90i)。
        导出=局方模板底稿生成: 社保增员→企业职工批量参保登记.xlsx, 社保减员→单位职工停保.xlsx;
        医保按参保属地拆省(2299)/市两文件→打包 zip(001批量新参保 / 批量减员申报.xls)。
        单位过滤时社保增员模板回填单位编号/名称。个人编号由局端分配, 报盘中留空。</div>

      <h4>转款汇总表打印(六险种)</h4>
      <el-form inline @submit.prevent>
        <el-form-item required label="业务年月">
          <el-date-picker v-model="zp.ym" type="month" value-format="YYYYMM"
                          placeholder="业务年月" style="width:120px"/>
        </el-form-item>
        <el-form-item required label="区划名称">
          <el-select v-model="zp.aaa020" clearable filterable placeholder="区划" style="width:200px">
            <el-option v-for="d in zpDistricts" :key="d.id" :value="d.id"
                       :label="(d.label || '') + ' ' + d.id"/>
          </el-select>
        </el-form-item>
        <el-form-item required label="险金户头名称">
          <el-select v-model="zp.aaa030" clearable filterable placeholder="户头" style="width:220px">
            <el-option v-for="h in zpHeads" :key="h.aaa030" :value="h.aaa030"
                       :label="h.aaa030 + ' ' + (h.aaa031 || '')"/>
          </el-select>
        </el-form-item>
        <el-form-item label="数据来源">
          <el-select v-model="zp.atj000" clearable placeholder="数据来源" style="width:120px">
            <el-option value="1" label="当月转款"/>
            <el-option value="2" label="当月补缴"/>
          </el-select>
        </el-form-item>
        <el-form-item>
          <wb-dsf-tip v-for="(d, i) in ZK" :key="d.k" menu="员工异动/补退费管理(社保)"
            page="td/h/y 新增员工查询(tdhy)" :area="d.tab"
            :btn="'转款汇总表(btn_tab' + (i < 4 ? i + 4 : 11) + '_print)'"
            :note="d.note">
            <el-button :type="d.atj ? 'primary' : 'default'" plain @click="zkmxPrint(d)">{{ d.label }}</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="员工异动/补退费管理(社保)" page="td/h/y 新增员工查询(tdhy)"
            area="工伤月转款情况(tab11)" btn="基数调整转款(btn_tab11_print1→doTab11Print1)"
            :note="ZK_JSTK_NOTE">
            <el-button type="primary" plain @click="zkmxJstk">基数调整转款</el-button>
          </wb-dsf-tip>
        </el-form-item>
      </el-form>
      <div class="kv">门序/文案 verbatim(tdhy_cont.js 六 print 函数): 请先录入业务年月→请先选择区划名称→
        请先选择险金户头名称!(半角叹号)→请先选数据来源!(仅省医保/市医保/省公积金/市公积金四键·tab4 社保
        与 tab11 省工伤三门无此门)。码值 atj000=1 当月转款/2 当月补缴(SYS_CODELIST 实拍)。
        市医保定义 quirk: 数据来源选补缴恒零行(ds1 atj000='1' AND atj000=? 双条件·忠实)。
        旧=六页签各自表单域组(六份年月/区划/户头重复录入)→新=共享域组+六按钮(承载形变申报)。</div>

      <h4>市医保月异议反馈(tab6-5)</h4>
      <el-form inline @submit.prevent>
        <el-form-item label="医保年月">
          <el-input v-model="yy4.ym" style="width:100px"/>
        </el-form-item>
        <el-form-item label="身份证号码">
          <el-input v-model="yy4.aac002" clearable style="width:150px"/>
        </el-form-item>
        <el-form-item label="险金户名称">
          <el-select v-model="yy4.aaa030" clearable filterable placeholder="险金户名称" style="width:160px">
            <el-option v-for="h in zpHeads" :key="h.aaa030" :value="h.aaa030"
                       :label="h.aaa030 + ' ' + (h.aaa031 || '')"/>
          </el-select>
        </el-form-item>
        <el-form-item>
          <wb-dsf-tip menu="员工异动/补退费管理(社保)" page="td/h/y 新增员工查询(tdhy)"
            area="市医保月异议反馈(tab6-5)" btn="查询(btn_tab_shiyib_query_4→doShiyibQuery4)"
            :note="YY4_NOTES.query">
            <el-button type="primary" :loading="yy4.busy" @click="load4">查询</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="员工异动/补退费管理(社保)" page="td/h/y 新增员工查询(tdhy)"
            area="市医保月异议反馈(tab6-5)" btn="重置(btn_tab_shiyib_reset_4→resetShiyibForm4)"
            :note="YY4_NOTES.reset">
            <el-button @click="reset4">重置</el-button>
          </wb-dsf-tip>
        </el-form-item>
      </el-form>
      <el-table :data="yy4.rows" size="small" border :height="tH(300)" highlight-current-row
                @current-change="r => (yy4.row = r)">
        <el-table-column v-for="(c, i) in YY4_COLS" :key="i" :prop="c[0]" :label="c[1]"
                         :min-width="c[2]" :formatter="fmt4" show-overflow-tooltip/>
      </el-table>
      <el-form inline @submit.prevent>
        <el-form-item>
          <wb-dsf-tip menu="员工异动/补退费管理(社保)" page="td/h/y 新增员工查询(tdhy)"
            area="市医保月异议反馈 查询结果(grid_4 工具条)" btn="处理(btn_do→doIn)" :note="YY4_NOTES.do">
            <el-button type="primary" @click="doIn4('1')">处理</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="员工异动/补退费管理(社保)" page="td/h/y 新增员工查询(tdhy)"
            area="市医保月异议反馈 查询结果(grid_4 工具条)" btn="取消处理(btn_undo→undoIn)" :note="YY4_NOTES.undo">
            <el-button type="danger" plain @click="doIn4('2')">取消处理</el-button>
          </wb-dsf-tip>
        </el-form-item>
      </el-form>
      <div class="kv">grid_4 十列=jsp :1721-1734 verbatim(fixed aab004 175px/aac003 120px+header 八列·
        label=v_tc9w1_ab01Store.ds.js metaData 亲拍·abp016 变更类型/abp017 前台反馈结果 codelist→AA10 族
        接线=白名单 单551 扩 ABP016/ABP017)。门序: 查询门「请校验必录项!」(半角!)→写腿门「请选择一条
        信息！」(全角！)→confirm「确认处理？」(全角问号)→PRC_异议处理(id, aae011='3' 字面量, flag) 同步
        (旧 getProcedure 第5参 true)。PRC 在役重建(Jishu6YiyiChuliProc·W6 同款)=loadUser('3') PG 零行恒
        报「查询经办用户出错」=忠实报错腿(.60 实拍 AAE011='3'=0 行·成功支不可达守卫不搬 547 先例)。
        旧 order by atc900→新交互引擎无 order=行序漂移申报; 非 leader 挂 zzz011=经办人(:1100 verbatim)。</div>

      <h4>派遣单位月费用结算查询(费用清单)</h4>
      <el-form inline @submit.prevent>
        <el-form-item label="派遣单位名称">
          <el-input v-model="fq.aab004" clearable style="width:160px"/>
        </el-form-item>
        <el-form-item label="公民身份号码">
          <el-input v-model="fq.aac002" clearable style="width:150px"/>
        </el-form-item>
        <el-form-item label="姓名">
          <el-input v-model="fq.aac003" clearable style="width:100px"/>
        </el-form-item>
        <el-form-item label="结算单元名称">
          <el-input v-model="fq.atb931" clearable style="width:140px"/>
        </el-form-item>
        <el-form-item>
          <wb-dsf-tip menu="员工异动/补退费管理(社保)" page="td/h/y 新增员工查询(tdhy)"
            area="派遣单位月费用结算查询(form_8)" btn="查询(btn_query7→doQuery7)" :note="FEE_NOTES.query">
            <el-button type="primary" :loading="fq.busy" @click="feeQuery">查询</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="员工异动/补退费管理(社保)" page="td/h/y 新增员工查询(tdhy)"
            area="派遣单位月费用结算查询(form_8)" btn="重置(btn_reset7→resetForm7)" :note="FEE_NOTES.reset">
            <el-button @click="feeReset">重置</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="员工异动/补退费管理(社保)" page="td/h/y 新增员工查询(tdhy)"
            area="查询结果(grid_8)" btn="费用清单(btn_view1→doView1)" :note="FEE_NOTES.view">
            <el-button type="primary" plain @click="viewFee">费用清单</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="员工异动/补退费管理(社保)" page="td/h/y 新增员工查询(tdhy)"
            area="查询结果(grid_8 工具条)" btn="导出(toolbar export)" :note="FEE_NOTES.export">
            <el-button type="success" @click="feeExport">导出</el-button>
          </wb-dsf-tip>
        </el-form-item>
      </el-form>
      <div v-if="fq.log" class="kv">{{ fq.log }}</div>
      <el-table :data="fq.rows" size="small" border :height="tH(360)"
                highlight-current-row @current-change="r => (flRow = r)">
        <el-table-column v-for="(c, i) in FL_COLS" :key="i" :prop="c[0]" :label="c[1]"
                         :min-width="c[2]" show-overflow-tooltip/>
      </el-table>
      <div class="kv">grid_8 40 列=JSP :2536-2594 renderType 序 verbatim(label=tc93Store_grid.ds.js metaData;
        cell5/cell28 atc93y1 重复列=旧网格双头 verbatim); 行选键 atb930/atc931/atc932/atc937/aae002 在行对象
        (网格不显示=行选取值列 doView1 :1923-1934 同源)。</div>

      <el-dialog v-model="fd.dlg" title="费用清单" width="960px" top="4vh">
        <div style="margin-bottom:8px;color:#909399;font-size:12px">
          单元 {{ fd.atb930 }} · 费用年月 {{ fd.atc931 }} · 次第 {{ fd.atc937 }} · 结算月 {{ fd.aae002 }}
        </div>
        <div style="border:1px solid #dcdfe6;padding:8px;background:#fafafa">
          <div style="font-size:12px;color:#909399;margin-bottom:4px">报表通道(M22 静态复刻·bdeb761c): <code>{{ feeChannel() }}</code></div>
          <div style="font-size:12px;color:#909399">{{ FEE_NOTES.dlg }}</div>
          <iframe data-wb="feelist-frame" :src="feeChannel()" style="width:100%;height:520px;border:1px solid #ebeef5;background:#fff"
                  title="费用清单报表(bdeb761c·M22 静态复刻)"></iframe>
        </div>
        <template #footer>
          <wb-dsf-tip menu="员工异动/补退费管理(社保)" page="td/h/y 新增员工查询(tdhy)"
            area="费用清单弹窗(tddd_dialog)" btn="撤销确认(jsid_cancle→doCancle)" :note="FEE_NOTES.cancle">
            <el-button @click="feeCancle">撤销确认</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="员工异动/补退费管理(社保)" page="td/h/y 新增员工查询(tdhy)"
            area="费用清单弹窗(tddd_dialog)" btn="费用清单确认(jsid_comfirm id_tj→doConfirm)" :note="FEE_NOTES.confirm">
            <el-button type="primary" @click="feeConfirm">费用清单确认</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="员工异动/补退费管理(社保)" page="td/h/y 新增员工查询(tdhy)"
            area="费用清单弹窗(tddd_dialog)" btn="费用清单说明维护(id_qd→doQdwh)" :note="FEE_NOTES.qd">
            <el-button @click="openSm">费用清单说明维护</el-button>
          </wb-dsf-tip>
          <el-button @click="fd.dlg = false">关 闭</el-button>
        </template>
      </el-dialog>

      <el-dialog v-model="sm.dlg" title="维护费用清单说明" width="780px" top="6vh" append-to-body>
        <el-tabs v-model="sm.tab">
          <el-tab-pane label="通用配置" name="gen">
            <el-form label-width="200px">
              <el-form-item label="缴费基数及公积金缴费比例">
                <el-input v-model="sm.gen.aaa041" type="textarea" :rows="3"/>
              </el-form-item>
              <el-form-item label="政策说明">
                <el-input v-model="sm.gen.aaa042" type="textarea" :rows="3"/>
              </el-form-item>
              <el-form-item v-for="g in GEN_LINK" :key="g.k" :label="g.t">
                <el-input v-model="sm.gen[g.k]"/>
              </el-form-item>
            </el-form>
            <div style="text-align:center;margin-top:8px">
              <el-button type="primary" @click="smSaveGen">保 存</el-button>
              <el-button @click="sm.dlg = false">关 闭</el-button>
            </div>
          </el-tab-pane>
          <el-tab-pane label="单位个性化设置" name="dw">
            <el-form label-width="110px">
              <el-form-item label="结算单元名称">
                <el-select v-model="sm.dwAtb930" filterable clearable style="width:100%"
                           @change="u => smPickDw(units.find(x => x.atb930 === u) || null)" @clear="smClrDw">
                  <el-option v-for="u in units" :key="u.atb930" :value="u.atb930" :label="u.atb931"/>
                </el-select>
              </el-form-item>
              <el-form-item label="协议类别"><el-input v-model="sm.dw.atb904" readonly/></el-form-item>
              <el-form-item label="单位名称"><el-input v-model="sm.dw.aab004" readonly/></el-form-item>
              <el-form-item label="单位编号"><el-input v-model="sm.dw.aab00a" readonly/></el-form-item>
              <el-form-item label="协议签订日期"><el-input v-model="sm.dw.atb905" readonly/></el-form-item>
              <el-form-item label="协议开始日期"><el-input v-model="sm.dw.atb906" readonly/></el-form-item>
              <el-form-item label="协议终止日期"><el-input v-model="sm.dw.atb907" readonly/></el-form-item>
            </el-form>
            <el-form label-width="110px" style="margin-top:8px;border-top:1px dashed #dcdfe6;padding-top:8px">
              <el-form-item label="结算年月"><el-input :model-value="sm.dwAae001" readonly/></el-form-item>
              <el-form-item label="说明2">
                <el-input v-model="sm.dw.aaa042" type="textarea" :rows="3"/>
              </el-form-item>
            </el-form>
            <div style="text-align:center;margin-top:8px">
              <el-button type="primary" @click="smSaveDw">保 存 设 置</el-button>
              <el-button @click="sm.dlg = false">关 闭</el-button>
            </div>
          </el-tab-pane>
        </el-tabs>
      </el-dialog>
    </div>`,
    setup() {
      loadUnits();  // 顶层 onMounted 无实例=永不触发, 放 setup 内直调
      loadZpBase();
      yy4LoadCodes(); // 单551 C25/C26: abp016/abp017 族接线(白名单 单551 扩)
      return { rp, cols, rows, units, load, exportXls,
        ZK, zp, zpHeads, zpDistricts, zkmxPrint, zkmxJstk, ZK_JSTK_NOTE,
        yy4, YY4_COLS, YY4_NOTES, load4, reset4, doIn4, fmt4,
        FL_COLS, fq, flRow, feeQuery, feeReset, feeExport, viewFee, feeChannel, fd, FEE_NOTES,
        GEN_LINK, sm, feeConfirm, feeCancle, openSm, smLoadGen, smClrDw, smPickDw, smSaveGen, smSaveDw };
    },
  };
})();
