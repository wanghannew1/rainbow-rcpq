/* 工资工作台(五标签, 桥单 20261201-075 缺口余项波):
   ①工资核对+②费用结算确认/取消(原有面): 编制 TC93 当月行(/wb/salary-setup) →
   核对批次(TC93_BP1 + PRC_CHECK_TC93 三金额比对) → 提交(最低工资 80% 门槛, atc93p='0');
   8b 结算确认/取消(PKG_费用结算.PRC_费用结算/撤销结算=旧活跃键, td/d/d; 桥单144 改接,
   旧锚 tddd_dialog_compute doConfirm :419/doDel :232; 孤儿对 proc 保留在册=132 发现 1 蓝本)。
   ③导入工资审核(tddg, 东软 td/d/g): Excel→/import/sys tc95_bp 批次 → 提交=
   PKG_工资发放.PRC_工资导入提交(ace100+atb930+aae002+atc937; tc95 表头行 aac003='姓名'
   ace10a='1' 面) → 工资信息网格 → 审核通过=PKG_工资发放.PRC_TC93_PASS(atc930 逗号串;
   旧端两键=校验/不校验最低工资限制, 新侧单过程同门)。
   ④导出工资名册(tddb, td/d/b): tb90 查询 → 名册弹窗(tc90) → 导出工资名册=
   PKG_工资发放.PRC_修改工资细项模板(atb930+atc931+atc932+atc937, 名字叫模板实为名册导出面)。
   ⑤平均工资(tdix, td/i/x): 按应发工资(lb=1)/按实发工资(lb=2)=PKG_工资发放.
   PRC_按单位计算平均工资(atb930+ksny+jsny+lb+nzj) → tc93_pjgz 结果网格;
   ⑥经济补偿金(tddx, td/d/x): td04 网格 + 重新计算补偿金=PKG_工资发放.PRC_计算补偿金
   (atc900+atb930+atd049) + 保存(REQ update rows); 确认/删除/打印=tip。
   ⑦工资实发(tddae, td/d/ae·281 批 I033-tddae 池④整页补面): 生成工资发放数据=PKG_费用结算.
   PRC_生成可结算单元 + 更新工资发放年月(PRC_更新工资发放年月, TC93 AAE001 连带改写) +
   提交/取消提交财务=PKG_财务.PRC_工资提交_批量 flag'1'/'2'(五支全移植, '3'/'4'/'5'=I147-tdla
   财务侧同池); 网格 12 列 TC8M+多选 atc8m0 串拼; 银行报盘 P5+费用清单 P8=283 批 T4 落定
   (8 分支导出+只读窗·见 I033 ④2), ②面费用清单窗族 P12-P15=283 批 T2/T3 落定,
   死条件三件不渲染(死件不继承)。考据册 docs/ui-parity/I033-tddae.md+I028-tddd.md。
   端到端参照 e2e_business.py 步 5-7 / e2e_bc62_wage.py(后端六件已绿) / e2e_import_sys.py §9。 */
(() => {
  const { reactive, ref, computed, onMounted } = Vue;
  const { api } = WB;
  const { ElMessage, ElMessageBox } = ElementPlus;
  const W = "PKG_工资发放.";

  // ── 码表接线(单468 批7·直查尺 hit: tc93/tc94/tc95 atc937·tc8m atc8m3/bbb002·
  //    tc90 atb904/atb90r/aae100·tb97_atd049 值域⊆键域→接线; 旧锚 form tddg_cont.jsp:155
  //    atc937/:108 atd049·grid tdaa 系 tddb/tddae 网格 lemis_codelist 亲读=底册;
  //    ATD049 新类=PG+Oracle 备份库 aa10 双侧 2 行全同 2026-12-19·ATC937/ATC8M3/BBB002/
  //    ATB904/ATB90R/AAE100 已在册; tddg atc937/tddx atd049 表单域 el-input 系→el-select
  //    转换=旧 FilteringSelect 形忠实修复(分类 mech select→census 真翻);
  //    tddae aae119/tddx aac003/atd041/atd045 判留不注册) ──
  const SALARY_CODEFMT = { atc937: "ATC937", atc8m3: "ATC8M3", bbb002: "BBB002",
    atb904: "ATB904", atb90r: "ATB90R", aae100: "AAE100", atd049: "ATD049" };
  const SALARY_MAPS = {};
  const SALARY_OPTS = {}; // 类目→[{v,zh}] 表单 el-select options 同源形(批5 UCOPTS/批6 FOPTS 同构)
  for (const f in SALARY_CODEFMT) {
    SALARY_MAPS[f] = reactive({});
    const c = SALARY_CODEFMT[f];
    if (!SALARY_OPTS[c]) SALARY_OPTS[c] = reactive([]);
  }
  async function loadSalaryCodes() { // AA10 正本拉取(逐族成功才覆写·失败保原码直显·批4 同形)
    const _maps = SALARY_MAPS; for (const f in _maps) WB.codeFmt[f] = _maps[f]; // 先注册后填(r6 课·批7 同族自纠): 首渲读 reactive proxy 建 get 依赖, 键填触发重渲自动翻——尾行注册形=自动载入早于拉取完成即 raw 定格
    const cats = [...new Set(Object.values(SALARY_CODEFMT))];
    for (const cat of cats) {
      try {
        const rows = await api.wb("/codes?category=" + encodeURIComponent(cat));
        if (!rows || !rows.length) continue;
        for (const r of rows)
          for (const f in SALARY_CODEFMT) {
            if (SALARY_CODEFMT[f] !== cat) continue;
            SALARY_MAPS[f][String(r.aaa102)] = r.aaa103;
            SALARY_OPTS[cat].push({ v: String(r.aaa102), zh: r.aaa103 }); // 数组视图(排序按 aa10 返序)
          }
      } catch (e) { /* 拉取失败: 原码直显 */ }
    }
  }
  // 单470 批3: tddb 面日期纯化分流(518 裁定=显示层截 yyyy-MM-dd 复刻旧 91 显示契约
  // DateDisplayFormatter 默认)·条件白名单形(批2 恒行=整面接管禁用)·面级分流=column
  // .className==="tddb"(主网格随刀补 :class-name="'tddb'" 载体)·TDDB_DATE_COLS=
  // col_ledger salary|tddb 面 19 名(need_purify_t 16+面内 cand 3·BEFORE 复拍 鼎吉单元
  // 筛 atb905/atb907 iso_t×2 双端=wire 实证)·批3 自纠②: 补 atb907(colShow 池在显·
  // 鼎吉行 wire 三件全 iso_t 实拍·账面 pure 误=col_ledger 静态误判)·tddg/tddb 弹窗
  // tc90 列表等共用 fmtCol 他网格类名不命中=WB.fmtCell 原形零变·可逆=还原本函数直通
  // +删载体即回批2 态。
  const TDDB_DATE_COLS = ["aaa801", "aac181", "aac184", "aac185", "aae036", "aae136", "aae236", "aae336", "atb905", "atb906", "atb907", "atb90u", "atc90ab", "atc90ac", "atc90ae", "atc90ak", "atc90al", "atc90j", "atc90q", "bae036"];
  // 单470 批5 P1: tddae 面 aae136 纯化(令 P1 CAND-only·wire 实证=REQ-53084192 三列
  // aae036/aae136/aae236 全 iso_t×10·网格列集双证=TDDAECOLS 12 名仅 aae136 在显——
  // aae036/aae236 不在池=翻案零暴露不进本池)·主网格随刀补 :class-name="'tddae'" 载体
  // ·非命中臂交回原收割器·可逆=删臂+池+还原 class 即回批4 态。
  const TDDAE_DATE_COLS = ["aae136"];
  const fmtCol = (row, column, cellValue) =>
    column.className === "tddb" && TDDB_DATE_COLS.includes(column.property)
      ? (cellValue == null || cellValue === "" ? "" : String(cellValue).slice(0, 10))
      : column.className === "tddae" && TDDAE_DATE_COLS.includes(column.property)
        ? (cellValue == null || cellValue === "" ? "" : String(cellValue).slice(0, 10))
        : WB.fmtCell(column.property, cellValue);
  // 单470 批3: check 面结算工作窗只读日期件纯化(sw.form atb905/atb906=disabled 展示件·
  // 436 boDate/ipdShow 先例同律 :model-value 单向形·v-model 写路径零动=swSave 载荷不涉·
  // atb907 非白名单勿动·CHECK_DATE_COLS=col_ledger salary|check 面 in_newjs 渲染 2 名)
  // ·BEFORE 复拍 sw.form 三件 iso_t 双端·可逆=还原 v-model 即回批2 态。
  const CHECK_DATE_COLS = ["atb905", "atb906"];
  function swShow(k) {
    const v = sw.form[k];
    return CHECK_DATE_COLS.includes(k) && v != null && v !== "" ? String(v).slice(0, 10) : (v == null ? "" : v);
  }

  function iquery(code, params) { return api.iquery(code, params); }

  // ── ① 工资核对 (原有) ──
  const salary = reactive({ atc900: "", ym: "202611", atc93aa: 6800, atb930: null,
    contract: null, tc930: "", log: "", busy: false, atc93p: null, batchDone: false });
  const step = computed(() => (salary.atc93p ? 3 : (salary.batchDone ? 2 : (salary.tc930 ? 1 : 0))));
  const batchRows = ref([]);
  function onPick(row) {
    salary.atc900 = row.atc900; salary.atb930 = row.atb930; salary.contract = row;
  }
  async function run() {
    if (!salary.atc900) { ElMessage.warning("先在下方搜索并选择合同"); return; }
    salary.busy = true; salary.log = ""; batchRows.value = [];
    salary.tc930 = ""; salary.batchDone = false; salary.atc93p = null;
    try {
      const setup = await api.wb("/salary-setup", { atc900: Number(salary.atc900),
        ym: salary.ym, atc93aa: String(salary.atc93aa ?? ""), atb930: Number(salary.atb930),
        aae011: api.store.oper.aae011 }); // 桥单133 T3: 会话经办人随登录(旧名册生成 aae011=PRM_AAE011)
      salary.tc930 = setup.atc930;
      salary.log = "① 编制: TC93 atc930=" + salary.tc930 + "  核对批次 " + setup.ace100 + "\n";
      await api.proc("PKG_IMP.PRC_CHECK_TC93", { ace100: String(setup.ace100),
        atb930: String(salary.atb930), atc931: salary.ym, atc932: salary.ym, atc937: "1" });
      const b = await api.wb("/batch/" + setup.ace100);
      batchRows.value = (b.rows || []).filter(r => r.aac003 === salary.contract.aac003);
      if (batchRows.value.some(r => r.ace10a === "2")) {
        salary.log += "② 核对: 存在拒绝行(三金额不一致?), 见下表, 不提交。\n";
      } else {
        salary.batchDone = true;
        salary.log += "② 核对: 通过(ace10a=3)\n";
        await api.proc("PKG_IMP.PRC_COMMIT_TC93", { ace100: String(setup.ace100),
          atc932: salary.ym, atc931: salary.ym, ...api.operAae() });
        salary.atc93p = "0";
        salary.log += "③ 提交: 完成(最低工资 80% 门槛已判, atc93p='0')\n";
      }
    } catch (e) { salary.log += "错误: " + e.message + "\n"; }
    salary.busy = false;
  }
  // 单409w3(53): 旧 grid_1 12 列 verbatim(tddd_cont.jsp:117-133: fixed atb931+header aab004/atb90aa/atb90ae/aab00e/atb903/atb904/atb90r/atb905/atb906/atb907/atb90t)
  const TDBB_EXP_COLS = ["atb931", "aab004", "atb90aa", "atb90ae", "aab00e", "atb903", "atb904", "atb90r", "atb905", "atb906", "atb907", "atb90t"];
  async function checkExp() { // 旧 tddd 主网格「单位派遣协议信息列表」(jsp:117+:134 toolbar export=1)承载=工资核对区(53 md 形态改铸); 旧条件域工作流化未随迁→全量导出(有意差异申报); EXPORT_EMPTY/TDDB_FX 定义在后=tddb 区, 调用期已初始化
    const probe = await iquery("REQ-tddb_cont-tb90Store-Q", { store: "v_ab01_tb90_tb93Store_L",
      __fx: JSON.stringify(TDDB_FX), page: "1", pageSize: "1" });
    if (!probe.totalCount) return ElMessage.warning(EXPORT_EMPTY);
    return api.exportCsv("REQ-tddb_cont-tb90Store-Q", { store: "v_ab01_tb90_tb93Store_L", __fx: JSON.stringify(TDDB_FX) },
      TDBB_EXP_COLS, TDBB_EXP_COLS.map(c => WB.zh(c)));
  }

  // ── ② 费用结算确认/取消 (原有; 桥单144 改接活跃键: 旧 doConfirm :419/doDel :232) ──
  const stl = reactive({ atb930: null, atc931: "202611", atc932: "202611", atc937: "1",
    log: "", busy: false });
  const settleUnits = ref([]);
  const _now = () => new Date().getFullYear() + String(new Date().getMonth() + 1).padStart(2, "0");
  stl.atc931 = _now(); stl.atc932 = _now();
  async function settleRun(cancel) {
    if (!stl.atb930) { ElMessage.warning("先选结算单元"); return; }
    if (cancel) {
      try { await ElMessageBox.confirm(
        "撤销结算: 已确认(费用清单确认)或存在个人清欠记录时会被拦截；否则物理删除目标月 TC93 " +
        "工资行(旧系统忠实行为, 不可恢复)。确认继续?", "撤销结算"); }
      catch (e) { return; }
    }
    stl.busy = true; stl.log = "";
    try {
      const r = await api.proc(cancel ? "PKG_费用结算.PRC_撤销结算"
                                      : "PKG_费用结算.PRC_费用结算",
        { atb930: String(stl.atb930), atc931: stl.atc931, atc932: stl.atc932,
          atc937: String(stl.atc937), aae011: api.store.oper.aae011 });
      stl.log = cancel
        ? "撤销结算完成: 目标月 TC93 行已物理删(旧系统忠实行为)"
        : "结算确认完成: 目标月 TC93 已落账(atc93g='1'+费率重算+联动侧写)";
      ElMessage.success(stl.log.split("（")[0].split("(")[0]);
    } catch (e) { stl.log = (cancel ? "撤销" : "确认") + "失败: " + e.message; }
    stl.busy = false;
  }
  async function loadSettleBase() {
    try { settleUnits.value = (await api.wb("/settle-units")) || []; } catch (e) { /* 保底 */ }
  }

  // ── ②b 费用清单窗族 (283 批 T2/T3·I028 P12-P15+I033 P8; 旧链=tddd 主面「月费用结算」→
  //    弹窗A(tddd_dialog_compute)btn_view1「费用清单」(:24/:75-134)→tddd_dialog「费用清单」窗:
  //    三键 jsid_comfirm「费用清单确认」(:44)/jsid_cancle「撤销确认」(:40)/id_qd「费用清单说明
  //    维护」(:51)+iframe 报表 reportId=bdeb761c(:113); I033 P8=tddae 行点击蓝链 openDialog
  //    (:98-124)→tddae_dialog 纯只读窗(:17-27 无三键)。R2 报表引擎未裁: 通道备 UI 活
  //    (参数串实组装展示+候选方案呈报候裁)=可达性不缺失禁静默失踪(183 验收 §三池候选口径)。 ──
  const fl = reactive({ dlg: false, side: "tddd", unit: null, atc931: "", atc932: "", atc937: "1",
    aae002: "", aae002s: [], dbYm: "", busy: false });
  const flSm = reactive({ dlg: false, tab: "common", unit: null,
    common: { aaa040: null, aaa041: "", aaa042: "" },
    urow: { aaa040: null, aaa041: "", aaa042: "", atb930: null, aae001: "" } });

  async function feelistOpen(side, row) {
    const atb930 = side === "tddd" ? stl.atb930 : row && row.atb930;
    const atc931 = side === "tddd" ? stl.atc931 : row && row.atc931;
    const atc937 = String(side === "tddd" ? stl.atc937 : (row && row.atc937));
    if (!atb930) { ElMessage.warning("请选择一条数据。"); return; }  // 旧 tddd_dialog_compute.js doView1 :78 verbatim
    try {
      const g = await api.wb(`/feelist-gate?atb930=${atb930}&atc931=${atc931}&atc937=${encodeURIComponent(atc937)}`);
      if (Number(g.notpass_cnt) > 0) {  // 旧 tddd_dialog_compute.js doView1 :91-92 atc93p='1' 门 verbatim(285 勘正: 旧记 :88-91 行号误·tddd_cont.js 无此锚)
        ElMessage.warning("有未审核通关的工资信息,不能导出费用清单。"); return; }
      fl.side = side; fl.unit = atb930; fl.atc931 = atc931; fl.atc932 = atc931; fl.atc937 = atc937;
      fl.aae002s = g.aae002s || []; fl.dbYm = g.db_ym || "";
      fl.aae002 = fl.aae002s[0] || atc931;  // 行上下文反提(旧 tddd_dialog_compute.js doView1 :87 行 aae002→dialogData·285 勘正: 旧记 :95 误)
      fl.dlg = true;
    } catch (e) { ElMessage.error(e.message); }
  }
  function feelistChannel() {  // 287 批接线(286 验收裁定① R2=M22 正选): 旧 iframe 通道参数串(tddd_dialog.js :111/tddae_dialog.js :21)
    // 转实调 M22 静态复刻路由 /wb/report-pilot/static(参数 reportId/atb930/atc931/atc937/atc932/aae002 原样传·
    // reportId 为旧通道映射登记参数·新端该支路由即 bdeb761c 定义转译件);
    // aab004_1 面按现状呈报注记维持(M22 不含参数面板=已申报分歧①⑨·旧 tddd 侧 :111 多 aab004_1=(1,2)/tddae :21 无)
    const base = "/wb/report-pilot/static?reportId=bdeb761c-8e76-42c0-801f-53fa79b0fcac" +
      `&atb930=${fl.unit}&atc931=${fl.atc931}&atc937=${fl.atc937}&atc932=${fl.atc932}&aae002=${fl.aae002}`;
    return fl.side === "tddd" ? base + "&aab004_1=(1,2)" : base;  // tddd 侧多 aab004_1(:111·tddae :21 无)
  }
  async function feelistConfirm() {  // P13 旧 doConfirm :64-100(玻璃文案 :79)
    try { await ElMessageBox.confirm("确认后将不能再变更结算数据,是否继续?", "提示信息"); }
    catch (e) { return; }
    fl.busy = true;
    try {
      await api.proc("PKG_费用结算.PRC_生成费用清单",
        { atb930: String(fl.unit), atc931: fl.atc931, atc937: fl.atc937,
          aae002: fl.atc931, lb: "1", aae011: api.store.oper.aae011 });  // 旧 :84 第4参=atc931 逐字
      ElMessage.success("确认成功!");  // :93 verbatim
    } catch (e) { ElMessage.error(e.message); }  // A54 族(已裁维持新端): appCode=-1 errMsg 透出
    fl.busy = false;
  }
  async function feelistCancel() {  // P14 旧 doCancle :35-62
    fl.busy = true;
    try {
      const g = await api.wb(`/feelist-gate?atb930=${fl.unit}&atc931=${fl.atc931}` +
        `&atc937=${encodeURIComponent(fl.atc937)}&aae002=${fl.aae002}`);
      if (Number(g.aae314_cnt) > 0) {  // 旧 :37-39 门1
        ElMessage.warning("已经过月,不能撤销清单确认!"); return; }  // :38 verbatim
      if (Number(g.tc8v_cnt) > 0) {  // 旧 :42-44 门2
        ElMessage.warning("当月费用已经发生冲减,不能撤销!"); return; }  // :43 verbatim
      await api.proc("PKG_费用结算.PRC_生成费用清单",
        { atb930: String(fl.unit), atc931: fl.atc931, atc937: fl.atc937,
          aae002: fl.aae002, lb: "2", aae011: api.store.oper.aae011 });  // 旧 :48 第4参=aae002
      ElMessage.success("撤销成功!");  // :57 verbatim
    } catch (e) { ElMessage.error(e.message); }
    finally { fl.busy = false; }  // 317 批勘正: 门拦 return 路径原漏复位=按钮永久 loading(ui317 run1 实锚)
  }

  // ── ②c 只读明细双窗 (单299 池② I028 P18/P19·旧 tddd_dialog_compute doView5 :346-359/
  //    doView6 :360-373 →tddd_dialog_view3「保险补缴明细」/view4「扣税明细」纯只读窗) ──
  // view3(tddd_dialog_view3.js :17-23 亲读): v_ac10_tc90Store·REQ-a21339fb 同号直用·
  //   con=form_1+` aae001=atc931 and atb930=atb930` verbatim·order atc900 desc·条件 aac003/aac002。
  // view4(tddd_dialog_view4.js :24-30 亲读): tc93Store_view4_grid·REQ-0f4468ee 同号直用·
  //   con=form_1+` atb930=atb930`·条件 aac003/aac002/aae002>=(:7-8 预置当前年"01" sqlopera'>=')
  //   ·order atc931,atc937,aae002 desc(复合序→QueryExecutor 单列 sort=末键 aae002 desc 形制差异申报)。
  // 行上下文=stl 选中单元/费用月/次第(与 doView5/6 dialogData {atb930,atc931,atc937} 同源)。
  const V3_COLS = ["aac003", "aac002", "atc932", "aae001", "aaa301", "aaa302", "aaa303", "bba200",
    "daa002", "baa200", "daa001", "bba001", "bba003", "baa001", "baa003", "bba002", "baa002",
    "bba004", "bba005", "atb90t", "caa001", "caa002"]; // view3.jsp cell renderType 22 列 verbatim
  const V4_COLS = ["aac003", "aac002", "atc931", "aae002", "atc937", "atc9p3", "atc93r", "atc93d",
    "atc93ab", "atc93ar", "atc93ad", "atc93bg", "atc301", "atc302", "atc303", "atc304", "atc305",
    "atc306", "atc30h"]; // view4.jsp cell renderType 19 列 verbatim
  const vw = reactive({ dlg: false, kind: "v3", rows: [], busy: false, page: 1, total: 0,
    pageSize: 10, q: { aac003: "", aac002: "", aae002: "" } });
  function vwOpen(kind) {
    if (!stl.atb930) { ElMessage.warning("请选择一条数据。"); return; } // doView1 :78 同门族
    vw.kind = kind; vw.dlg = true;
    vw.q = { aac003: "", aac002: "",
      aae002: kind === "v4" ? (new Date().getFullYear() + "01") : "" }; // view4 :7-8 预置 yyyy"01"
    vwLoad(1);
  }
  async function vwLoad(page, size) {
    vw.busy = true; vw.page = page || 1; vw.pageSize = size || vw.pageSize || 10;
    const tag = api.seqTag(vw); // 单452 M16 窄化: 序号令牌·busy 复位归新请求管
    try {
      const v3 = vw.kind === "v3";
      const fixed = v3 ? { aae001: stl.atc931, atb930: String(stl.atb930) }
        : { atb930: String(stl.atb930) };
      const r = await iquery(v3 ? "REQ-a21339fb1aad4e01a4b5ab58c90becd7"
          : "REQ-0f4468eed3fd4d4e9d8de188bd0f81da",
        Object.assign({ store: v3 ? "v_ac10_tc90Store" : "tc93Store_view4_grid",
          sort: v3 ? "atc900" : "aae002", order: "desc",
          page: String(vw.page), pageSize: String(vw.pageSize) }, fixed, vw.q));
      if (api.isStale(vw, tag)) return; // 单452 硬序: stale 判置 await 返回体首行·丢弃不触回填
      vw.rows = r.rows || []; vw.total = r.totalCount || 0;
    } catch (e) { if (api.isStale(vw, tag)) return; ElMessage.error(e.message); } // 单452: stale 失败不弹错
    vw.busy = false;
  }
  function vwReset() { // 旧 doReset :26-30(form reset; 新形=清条件重查=形制差异申报)
    vw.q = { aac003: "", aac002: "",
      aae002: vw.kind === "v4" ? (new Date().getFullYear() + "01") : "" };
    vwLoad(1);
  }
  async function smOpen() {  // P15 旧 doQdwh :24-34「维护费用清单说明」(tddd_dialog_sm 窗)
    flSm.tab = "common"; flSm.unit = null;
    flSm.common = { aaa040: null, aaa041: "", aaa042: "" };
    flSm.urow = { aaa040: null, aaa041: "", aaa042: "", atb930: null, aae001: "" };
    flSm.dlg = true;
    try { const g = await api.wb("/feelist-gate?atb930=0&atc931=0&atc937=0"); flSm.dbYm = g.db_ym; }
    catch (e) { flSm.dbYm = _now(); }
    await smLoadCommon();
  }
  async function smLoadCommon() {  // 旧 sm.js doQuery :84-90: aa04Store type='1' 首行绑 form
    try {
      const r = await iquery("REQ-322f3f603e634e8db988208b4ce28fde",
        { store: "aa04Store", type: "1", page: "1", pageSize: "1" });
      const row = (r.rows || [])[0];
      flSm.common = row ? { aaa040: row.aaa040, aaa041: row.aaa041 || "", aaa042: row.aaa042 || "" }
                        : { aaa040: null, aaa041: "", aaa042: "" };
    } catch (e) { ElMessage.error(e.message); }
  }
  async function smSaveCommon() {  // 旧 doSave :72-83(REQ-fea6979c·成功「保存成功。」)
    try {
      const row = flSm.common.aaa040 != null
        ? { __state: "modified", aaa040: flSm.common.aaa040,
            aaa041: flSm.common.aaa041, aaa042: flSm.common.aaa042, type: "1" }
        : { __state: "new", aaa041: flSm.common.aaa041, aaa042: flSm.common.aaa042, type: "1" };
      await api.interaction("REQ-fea6979ce1c94df8bb7c167c6967751b",
        { rows: [row], aae011: api.store.oper.aae011 });
      ElMessage.success("保存成功。");
      await smLoadCommon();
    } catch (e) { ElMessage.error(e.message); }
  }
  async function smPickUnit(u) {  // 旧 Jsdy :41-62: 选单元→查当月 aa04 type='2' 行·无则补空形
    flSm.unit = u;
    const ym = flSm.dbYm || _now();
    try {
      const r = await iquery("REQ-322f3f603e634e8db988208b4ce28fde",
        { store: "aa04Store_1", atb930: String(u.atb930), aae001: ym, page: "1", pageSize: "1" });
      const row = (r.rows || [])[0];
      flSm.urow = row
        ? { aaa040: row.aaa040, aaa041: row.aaa041 || "", aaa042: row.aaa042 || "",
            atb930: row.atb930, aae001: row.aae001 }
        : { aaa040: null, aaa041: "", aaa042: "", atb930: u.atb930, aae001: ym };  // 旧 addRow :54-58
    } catch (e) { ElMessage.error(e.message); }
  }
  async function smSaveUnit() {  // 旧 doSaveDw :63-71
    try {
      const u = flSm.urow;
      const row = u.aaa040 != null
        ? { __state: "modified", aaa040: u.aaa040, aaa041: u.aaa041, aaa042: u.aaa042,
            type: "2", atb930: u.atb930, aae001: u.aae001 }
        : { __state: "new", aaa041: u.aaa041, aaa042: u.aaa042,
            type: "2", atb930: u.atb930, aae001: u.aae001 };
      await api.interaction("REQ-fea6979ce1c94df8bb7c167c6967751b",
        { rows: [row], aae011: api.store.oper.aae011 });
      ElMessage.success("保存成功。");
      if (flSm.unit) await smPickUnit(flSm.unit);
    } catch (e) { ElMessage.error(e.message); }
  }

  // ── ②a' 结算工作窗 (单301 T3·I028 P6/P7/P8/P10/P11/P16/P17+P20; 旧 tddd_dialog_compute
  //    「工资社保结算」弹窗·tddd 主面 btn_confirm :22/:207-259 开窗)。旧链: dialogData
  //    {atb900,atb930,atc931,atc937,atc932}→form 结算单元信息(v_ab01_tb90_tb93Store
  //    REQ-tddd_dialog_compute-tb90Store-Q 条件 atb930)+TC93 网格 42 列(仅 atc93ad/atc93x
  //    rowEdit 可编辑·singleClickEdit)+合计条 sum(atc93bf/atc93z1)(P20·queryTc93 :535-537
  //    三键【不含】aac002 行过滤)+工具栏 8 键+底部 7 键。新形: 常驻输入件替代 rowEdit
  //    (形制差异申报)·码表转译不复刻(299 先例族)·changeColor :536-543 空参照
  //    (v_tb93_tc93Store 本窗零 query 恒空 store→逐行着色恒无效果)=不实现申报。 ──
  const SW_LABELS = { aac003: "姓名", aac002: "公民身份号码", aae00b: "员工号",
    atc93ad: "本次个人所得税(工资部分)", atc93x: "本次基本工资", atc93aa: "本次工资总额",
    atc93y1: "扣款-单位工会经费", bba200: "当月单位险金合计", atb90a: "管理费",
    atc93bf: "本月应转金额", aaa301: "当月社保缴费基数", aaa302: "当月医保缴费基数",
    aaa303: "当月公积金缴费基数", bba001: "当月养老单位缴", baa001: "当月养老个人缴",
    bba003: "当月失业单位缴", baa003: "当月失业个人缴", bba002: "当月医疗单位缴",
    baa002: "当月医疗个人缴", bba005: "当月生育单位缴", bba004: "当月工伤单位缴",
    caa001: "当月单位公积金月缴存额", caa002: "个人公积金月缴存额", atb90t: "当月公务员医疗补助单位缴",
    atc93ba: "补缴及退款保险差额（单位）", atc93be: "补缴及退款保险差额（个人）",
    atc93bc: "大病险（单位承担）", atc93bd: "大病险（个人承担）", atc93y2: "扣款-大病险",
    atc93y3: "扣款-单位代理费", atc93bb: "意外险", atc93x1: "加班餐费", atc93x3: "交纳现金",
    atc93yz: "扣款合计", atc93ab: "本次应税金额", atc93bg: "补缴及退款个人所得税",
    atc93z1: "实发工资", atc93z2: "税后扣除工会会费", atc93z3: "税后扣除费用", atc93c: "本次实发金额" }; // tc93Store_grid.ds.js label verbatim(JSP 42 cell 序: fixed aac003/aac002/aae00b/atc93ad/atc93x+header 37)
  const SW_COLS = ["aac003", "aac002", "aae00b", "atc93ad", "atc93x", "atc93aa", "atc93y1",
    "bba200", "atb90a", "atc93bf", "aaa301", "aaa302", "aaa303", "bba001", "baa001",
    "bba003", "baa003", "bba002", "baa002", "bba005", "bba004", "caa001", "caa002",
    "atb90t", "atc93ba", "atc93be", "atc93bc", "atc93bd", "atc93y2", "atc93y1", "atc93y3",
    "atc93bb", "atc93x1", "atc93x3", "atc93yz", "atc93ab", "atc93bg", "atc93z1",
    "atc93z2", "atc93z3", "atc93c"]; // JSP :150-185 42 cell 逐字序(atc93y1 双列=旧网格 verbatim)
  // view5「工资详细信息」form_1 字段(JSP 逐序·73 div=64 可编辑+9 只读·label verbatim;
  // atc93aa/atc93z1/atc93m 旧 JSP 重复挂=照抄)
  const V5_FIELDS = [
    { k: "atc93aa", l: "应发工资", ro: 1 }, { k: "atc93x", l: "基本工资" }, { k: "atc935", l: "补发工资" },
    { k: "atc93w1", l: "奖金" }, { k: "atc93w2", l: "加班费" }, { k: "atc93w3", l: "餐补" },
    { k: "atc93w4", l: "独生子女费" }, { k: "atc93w5", l: "有毒有害津贴" }, { k: "atc93w6", l: "双一流" },
    { k: "atc93w7", l: "房租" }, { k: "atc93w8", l: "交通费用" }, { k: "atc93w9", l: "岗位工资" },
    { k: "atc93w10", l: "绩效奖金" }, { k: "atc93w11", l: "一次性奖金" }, { k: "atc93w12", l: "津贴" },
    { k: "atc93w13", l: "合计夜餐费" }, { k: "atc93w14", l: "合计加班费" }, { k: "atc93w15", l: "补发" },
    { k: "atc93w16", l: "补贴2（餐现）" }, { k: "atc93w17", l: "补发（体检费）" }, { k: "atc93w21", l: "采暖费" },
    { k: "atc93w22", l: "高危补助" }, { k: "atc93w23", l: "体检费" }, { k: "atc93w24", l: "补贴" },
    { k: "atc93w25", l: "业绩津贴" }, { k: "atc93w27", l: "采访补助" }, { k: "atc93w32", l: "其他工资" },
    { k: "atc93w33", l: "其他免税" }, { k: "atc934", l: "扣款" }, { k: "atc93w18", l: "病假扣款" },
    { k: "atc93w19", l: "事假扣款" }, { k: "atc93w20", l: "大众班车费（扣）" }, { k: "atc93w26", l: "伙食费" },
    { k: "atc93z1", l: "实发工资", ro: 1 }, { k: "atc93aa", l: "应发工资", ro: 1 },
    { k: "atc93k", l: "年终奖" }, { k: "atc93m", l: "经济补偿金" }, { k: "atc93x3", l: "个人交纳现金" },
    { k: "atc93bg", l: "补退个税" }, { k: "atc93ad", l: "累计个税", ro: 1 },
    { k: "baa001", l: "养老个人缴" }, { k: "baa003", l: "失业个人缴" }, { k: "baa002", l: "医疗个人缴" },
    { k: "caa002", l: "个人公积金" }, { k: "atc93bd", l: "大病险（个人）" }, { k: "atc93be", l: "保险补退（个人）" },
    { k: "atc93ac", l: "个税(年终奖)", ro: 1 }, { k: "atc93c", l: "实发合计", ro: 1 }, { k: "atc93z1", l: "实发工资", ro: 1 },
    { k: "atc93z2", l: "税后扣除工会会费" }, { k: "atc93z3", l: "税后扣除费用" }, { k: "baa300", l: "个人代理费" },
    { k: "atc93bh", l: "意外险（个人承担）" }, { k: "atc93w29", l: "扣伙食补助" }, { k: "atc93w28", l: "偶然所得税" },
    { k: "atc93ag", l: "个人其他调整" }, { k: "atc93bf", l: "转款合计", ro: 1 }, { k: "atc93aa", l: "应发工资", ro: 1 },
    { k: "bba001", l: "养老单位缴" }, { k: "bba003", l: "失业单位缴" }, { k: "bba002", l: "医疗单位缴" },
    { k: "bba004", l: "工伤单位缴" }, { k: "bba005", l: "生育单位缴" }, { k: "atb90t", l: "公务员补助" },
    { k: "caa001", l: "单位公积金" }, { k: "atc93ba", l: "保险补退（单位）" }, { k: "atc93bc", l: "大病险（单位）" },
    { k: "atc93bb", l: "意外险（单位）" }, { k: "atb90a", l: "单位代理费" }, { k: "atc93x1", l: "加班餐费" },
    { k: "atc93x5", l: "福利费" }, { k: "atc93m", l: "经济补偿金" }, { k: "atc93w34", l: "其他返单位" }];
  const V2_COLS = ["aac003", "aac002", "aae003", "atc072", "bba200", "baa200", "atc9eh", "atc07z",
    "bba001", "baa001", "bba003", "baa003", "bba002", "baa002", "bba004", "bba005", "atb90t",
    "daa001", "daa002", "caa001", "caa002"]; // view2.jsp grid 21 cell verbatim
  const sw = reactive({ dlg: false, form: {}, q: { aac002: "" }, rows: [], sel: [], busy: false,
    page: 1, total: 0, pageSize: 10, sum: { bf: null, z1: null }, ts: false, // ts=单475 批2 可选时刻列开关(会话级·固定栅无面板)
    orig: {}, v5: { dlg: false, row: null, orig: {}, busy: false },
    bz: { dlg: false, rows: [], sel: [], orig: {}, busy: false },
    v2: { dlg: false, rows: [], sel: [], busy: false, page: 1, total: 0, pageSize: 10,
      q: { aac003: "", aac002: "" } } });
  // 数值感知比较(铁律3 compareTo 族: "5000"≡"5000.00" 不误报修改)
  const vneq = (a, b) => {
    const sa = String(a ?? "").trim(), sb = String(b ?? "").trim();
    if (sa === sb) return false;
    const x = Number(sa), y = Number(sb);
    return (sa !== "" && sb !== "" && Number.isFinite(x) && Number.isFinite(y)) ? x !== y : true;
  };
  function swOpen() {  // 旧 tddd_cont doConfirm :207-259 选行开窗(新=stl 选中单元直开)
    if (!stl.atb930) { ElMessage.warning("请先选结算单元"); return; }
    sw.dlg = true; sw.q = { aac002: "" };
    swLoadForm(); swLoad(1);
  }
  async function swLoadForm() {  // 旧 resetForm :366-393: v_ab01_tb90_tb93Store atb930 条件→form 绑定
    try {
      const r = await iquery("REQ-tddd_dialog_compute-tb90Store-Q",
        { store: "v_ab01_tb90_tb93Store", atb930: String(stl.atb930), page: "1", pageSize: "1" });
      sw.form = (r.rows || [])[0] || {};
    } catch (e) { ElMessage.error(e.message); }
  }
  async function swLoad(page, size) {  // 旧 queryTc93 :515-543: aac002 可选+atb930/atc931/atc937 固定·aae00b asc·后合计(P20 三键不含 aac002)
    sw.busy = true; sw.page = page || 1; sw.pageSize = size || sw.pageSize || 10;
    try {
      const r = await iquery("REQ-tddd_dialog_compute-tc93Store-Q", Object.assign({
        store: "tc93Store_grid", atb930: String(stl.atb930), atc931: stl.atc931,
        atc937: String(stl.atc937), sort: "aae00b", order: "asc",
        page: String(sw.page), pageSize: String(sw.pageSize) }, sw.q));
      sw.rows = r.rows || []; sw.total = r.totalCount || 0;
      sw.orig = {}; sw.rows.forEach(x => { sw.orig[x.atc930] = { ad: x.atc93ad, x: x.atc93x }; });
      const s = await api.wb(`/settle-sums?atb930=${stl.atb930}&atc931=${stl.atc931}&atc937=${encodeURIComponent(String(stl.atc937))}`);
      sw.sum = { bf: s.bf, z1: s.z1 };
    } catch (e) { ElMessage.error(e.message); }
    sw.busy = false;
  }
  async function swGet() {  // P6 旧 doGet :546-569: PRC_提取上月工资 4参→「提取成功！」
    sw.busy = true;
    try {
      await api.proc("PKG_费用结算.PRC_提取上月工资", { atb930: String(stl.atb930),
        atc931: stl.atc931, atc937: String(stl.atc937), aae011: api.store.oper.aae011 });
      ElMessage.success("提取成功！");
      swLoadForm(); swLoad(1);  // 旧 resetForm→queryTc93 同链
    } catch (e) { ElMessage.error(e.message); }
    sw.busy = false;
  }
  async function swFee(lb) {  // P7/P8 旧 doSubmit :179-204(lb="1"「提交成功！」)/doCancle :206-231(lb="2"「撤销成功！」): PRC_生成费用清单 第4参=atc931 逐字
    sw.busy = true;
    try {
      await api.proc("PKG_费用结算.PRC_生成费用清单", { atb930: String(stl.atb930),
        atc931: stl.atc931, atc937: String(stl.atc937), aae002: stl.atc931, lb,
        aae011: api.store.oper.aae011 });
      ElMessage.success(lb === "1" ? "提交成功！" : "撤销成功！");
      swLoadForm(); swLoad(1);
    } catch (e) { ElMessage.error(e.message); }
    sw.busy = false;
  }
  async function swSave() {  // P10 旧 doSave :256-269: 选行门「无可操作数据！」→REQ-3e6d4df5 save 整行→「保存成功！」
    if (!sw.sel.length) { ElMessage.warning("无可操作数据！"); return; }
    const rows = sw.rows
      .filter(x => vneq(x.atc93ad, (sw.orig[x.atc930] || {}).ad) || vneq(x.atc93x, (sw.orig[x.atc930] || {}).x))
      .map(x => Object.assign({}, x, { __state: "modified" }));
    try {
      await api.interaction("REQ-3e6d4df5dabc4460b76d596e061df51b",
        // 显式 store=tc93Store_grid: 该 REQ 候选序首 store=v_ab01_tb90_tb93Store(视图)，
        // 缺省解析落视图→UPDATE 视图 PG 拒(单301 W2 run2 实弹 500 定谳)；
        // 旧面 getDS().save() 自带网格 ds 身份(tc93Store_grid→TC93), 新面同参显式传
        { store: "tc93Store_grid", rows, aae011: api.store.oper.aae011 });
      ElMessage.success("保存成功！");
      swLoad(sw.page, sw.pageSize);
    } catch (e) { ElMessage.error(e.message); }
  }
  function swView() {  // P11 旧 doView :56-74: 单选门「请选择一条工资结算信息！」→view5 窗
    if (sw.sel.length !== 1) { ElMessage.warning("请选择一条工资结算信息！"); return; }
    sw.v5.row = Object.assign({}, sw.sel[0]);
    sw.v5.orig = Object.assign({}, sw.sel[0]);
    sw.v5.dlg = true;
  }
  async function v5Save() {  // view5.js doSave :21-47: 无修改「数据没有修改！」→REQ-c952dec9 save→PRC_单笔重新结算[atc930]→「提交成功！」
    if (!V5_FIELDS.some(f => !f.ro && vneq(sw.v5.row[f.k], sw.v5.orig[f.k]))) {
      ElMessage.warning("数据没有修改！"); return;
    }
    sw.v5.busy = true;
    try {
      await api.interaction("REQ-c952dec9434b4e099973da742bcd7e60",
        { rows: [Object.assign({}, sw.v5.row, { __state: "modified" })], aae011: api.store.oper.aae011 });
      await api.proc("PKG_费用结算.PRC_单笔重新结算", { atc930: String(sw.v5.row.atc930) });
      ElMessage.success("提交成功！");
      const atc930 = sw.v5.row.atc930;
      const r = await iquery("REQ-f961d17120ef4300974f249bbb89aa8f",
        { store: "tc93Store_view5", atc930: String(atc930), page: "1", pageSize: "1" });
      const row = (r.rows || [])[0];
      if (row) { sw.v5.row = Object.assign({}, row); sw.v5.orig = Object.assign({}, row); }
      swLoad(sw.page, sw.pageSize);
    } catch (e) { ElMessage.error(e.message); }
    sw.v5.busy = false;
  }
  async function bzLoad() {  // P16 bz.js doQuery :25-32: atb930+aae100='1' order id desc
    sw.bz.busy = true;
    try {
      const r = await iquery("REQ-ebb323538d824900ba05feaed83a4ffb",
        { store: "tc93_bzStore", atb930: String(stl.atb930), aae100: "1",
          sort: "id", order: "desc", page: "1", pageSize: "200" });
      sw.bz.rows = r.rows || [];
      sw.bz.orig = {}; sw.bz.rows.forEach(x => { sw.bz.orig[x.id] = String(x.aae013 ?? ""); });
    } catch (e) { ElMessage.error(e.message); }
    sw.bz.busy = false;
  }
  function bzAdd() {  // bz.js doAdd :34-50: 修改态门「请先保存再新增!」→addRow{atc931,atb930,atc937,aae100:'1'}(tc93_bzStore rowSetName=TC93_BZ 独立表·pk=id 发号, 单301 自勘勘正: 原误锚 atc930)
    const dirty = sw.bz.rows.some(x => x.__state === "new" ||
      vneq(x.aae013, sw.bz.orig[x.id] ?? ""));
    if (dirty) { ElMessage.warning("请先保存再新增!"); return; }
    sw.bz.rows.push({ atc931: stl.atc931, atb930: stl.atb930,
      atc937: stl.atc937, aae100: "1", aae013: "", __state: "new" });
  }
  async function bzSave() {  // bz.js doSave :51-63: REQ-87d607c7 save→「保存成功」(无修改=旧 isModifiedAndValidate 假=静默)
    const rows = sw.bz.rows
      .filter(x => x.__state === "new" || vneq(x.aae013, sw.bz.orig[x.id] ?? ""))
      .map(x => Object.assign({}, x, { __state: x.__state === "new" ? "new" : "modified" }));
    if (!rows.length) return;
    sw.bz.busy = true;
    try {
      await api.interaction("REQ-87d607c71a2345e08a5e0e0361c937a9",
        { rows, aae011: api.store.oper.aae011 });
      ElMessage.success("保存成功");
      bzLoad();
    } catch (e) { ElMessage.error(e.message); }
    sw.bz.busy = false;
  }
  async function bzDel() {  // bz.js doDel :64-80: 单选门「请先选择一条信息!」+confirm「是否确定删除该项目？」→deleteSelectedRows+save=物理 DELETE TC93_BZ 行(旧忠实行为·铁律8 改造清单候选申报)
    if (sw.bz.sel.length !== 1) { ElMessage.warning("请先选择一条信息!"); return; }
    const row = sw.bz.sel[0];
    if (!row.id) { ElMessage.warning("请先保存再删除!"); return; }  // 新增未落库行无主键=旧 deleteSelectedRows 仅对已存行生效同保守面
    try { await ElMessageBox.confirm("是否确定删除该项目？", "提示信息", { type: "warning" }); }
    catch (e) { return; }
    sw.bz.busy = true;
    try {
      await api.interaction("REQ-87d607c71a2345e08a5e0e0361c937a9",
        { rows: [Object.assign({}, row, { __state: "deleted" })], aae011: api.store.oper.aae011 });
      ElMessage.success("保存成功!");
      bzLoad();
    } catch (e) { ElMessage.error(e.message); }
    sw.bz.busy = false;
  }
  async function v2Load(page, size) {  // P17 view2.js doQuery :18-25: aae002=atc931+atb930 固定+form_1 aac003/aac002·atc900 desc
    sw.v2.busy = true; sw.v2.page = page || 1; sw.v2.pageSize = size || sw.v2.pageSize || 10;
    const tag = api.seqTag(sw.v2); // 单452 M16 窄化: 序号令牌·busy 复位归新请求管
    try {
      const r = await iquery("REQ-6fc94fb95d754f31b10ba787db247bfd", Object.assign({
        store: "tc07Store", aae002: stl.atc931, atb930: String(stl.atb930),
        sort: "atc900", order: "desc", page: String(sw.v2.page), pageSize: String(sw.v2.pageSize) },
        sw.v2.q));
      if (api.isStale(sw.v2, tag)) return; // 单452 硬序: stale 判置 await 返回体首行·丢弃不触回填
      sw.v2.rows = r.rows || []; sw.v2.total = r.totalCount || 0;
    } catch (e) { if (api.isStale(sw.v2, tag)) return; ElMessage.error(e.message); } // 单452: stale 失败不弹错
    sw.v2.busy = false;
  }
  function v2Reset() {  // view2.js doReset :27-31: form reset+grid 清空不重查(照抄)
    sw.v2.q = { aac003: "", aac002: "" }; sw.v2.rows = []; sw.v2.sel = []; sw.v2.total = 0;
  }
  async function v2Flag(flag) {  // view2.js doPlbt :33-48/doPlht :50-65/doDel :67-82: PRC_批量不予补退 3参 flag'1'/'2'/'3'
    sw.v2.busy = true;
    try {
      await api.proc("PKG_费用结算.PRC_批量不予补退",
        { atb930: String(stl.atb930), atc931: stl.atc931, flag });
      ElMessage.success(flag === "1" ? "提交成功！" : flag === "2" ? "撤销成功！" : "删除成功！");
      v2Load(1);
    } catch (e) { ElMessage.error(e.message); }
    sw.v2.busy = false;
  }
  async function v2Set(z, msg) {  // view2.js doConfirm :84-99(atc07z='9'「保存成功!")/doBack :101-116(atc07z='0'「撤销成功!"): 选行门「请至少选择一条数据!」
    if (!sw.v2.sel.length) { ElMessage.warning("请至少选择一条数据!"); return; }
    sw.v2.busy = true;
    try {
      await api.interaction("REQ-9c9aa5230505455cb20c3fd5cd1c9ce2",
        { rows: sw.v2.sel.map(x => Object.assign({}, x, { atc07z: z, __state: "modified" })),
          aae011: api.store.oper.aae011 });
      ElMessage.success(msg);
      v2Load(sw.v2.page, sw.v2.pageSize);
    } catch (e) { ElMessage.error(e.message); }
    sw.v2.busy = false;
  }

  // ── ⑦b 工资实发 P5 银行报盘+P8 费用清单消费面 (283 批 T4; 旧 tddae_cont.js
  //    doExpot :125-215/openDialog :98-124) ──
  async function tddaeExport() {  // P5 旧 doExpot :125-215: 前置双门+8 分支 FileDownLoadServlet2
    if (!tddae.sel.length) { ElMessage.warning("请选择结算单元"); return; }  // :128 verbatim
    const row = tddae.sel[0];
    if (Number(row.isempty) > 0) { ElMessage.warning("含有没有银行账号的人员，无法导出"); return; }  // :138
    const bbb002 = String(row.bbb002 || "").substr(0, 2);  // 旧 :136 substr(0,2)
    if (!bbb002) { ElMessage.warning("发放银行未填写，请先在结算单元中维护发放银行"); return; }  // :142
    const u = (settleUnits.value || []).find(s => String(s.atb930) === String(row.atb930));
    const atb931 = row.atb931 || (u && u.atb931) || "";
    try {
      const b = await fetch(`/wb/tddae-bank-export?atb930=${row.atb930}&atc931=${row.atc931}` +
        `&atc937=${encodeURIComponent(String(row.atc937))}&bbb2=${encodeURIComponent(bbb002)}` +
        `&atb931=${encodeURIComponent(atb931)}&aae011=${api.store.oper.aae011}`);
      if (!b.ok) throw new Error("HTTP " + b.status);
      const bl = await b.blob();
      const cd = b.headers.get("Content-Disposition") || "";
      const fn = decodeURIComponent((cd.match(/filename\*=UTF-8''([^;]+)/) || [])[1] ||
        `${row.atc931}-银行报盘.xls`);
      const a = document.createElement("a");
      a.href = URL.createObjectURL(bl);
      a.download = fn;
      a.click(); URL.revokeObjectURL(a.href);
      ElMessage.success("银行报盘已下载: " + fn);
    } catch (e) { ElMessage.error("银行报盘导出失败: " + e.message); }
  }
  function tddaeFeelist() {  // P8 旧 openDialog :98-124(行点击蓝链→只读窗·无三键)
    if (!tddae.sel.length) { ElMessage.warning("请选择结算单元"); return; }
    const row = tddae.sel[0];
    feelistOpen("tddae", { atb930: row.atb930, atc931: row.atc931, atc937: row.atc937 });
  }

  // ── ③ 导入工资审核 (tddg) ──
  const tddg = reactive({ file: null, ace: "", atb930: null, aae002: _now(), atc937: "1",
    log: "", busy: false, rows: [], sel: [], passLog: "", page: 1, total: 0, pageSize: 10, bpRows: [] });
  async function tddgTemplate() {
    // FB-003 根修(桥单 087): 引擎模板生成器已支持 data_from=0 面 → 下载键补齐(旧 500 根因=POI row(-1))
    try {
      const b = await fetch("/import/sys/tc95_bp/template");
      if (!b.ok) throw new Error("HTTP " + b.status);
      const bl = await b.blob();
      const a = document.createElement("a");
      a.href = URL.createObjectURL(bl);
      a.download = "工资导入模板(tc95_bp).xlsx";
      a.click(); URL.revokeObjectURL(a.href);
      ElMessage.success("模板已下载(53 列; 表头行 aac003='姓名' 为判别面, 下方填数据行)");
    } catch (e) { ElMessage.error("模板下载失败: " + e.message); }
  }
  async function tddgUpload() {
    if (!tddg.file) { ElMessage.warning("先选择工资导入 Excel(tc95_bp 模板)"); return; }
    if (!tddg.atb930) { ElMessage.warning("先选结算单元(提交必填)"); return; }
    tddg.busy = true; tddg.log = "";
    try {
      const fd = new FormData();
      fd.append("file", tddg.file);
      fd.append("parameters", JSON.stringify({ aae011: api.store.oper.aae011 }));
      const resp = await fetch("/import/sys/tc95_bp", { method: "POST", body: fd });
      const j = await resp.json();
      if (!j.succeed) throw new Error(j.msg || ("HTTP " + resp.status));
      tddg.ace = (j.ce10 || [])[0] || "";
      tddg.log = `导入成功: 批次 ${tddg.ace}` +
        ((j.errors || []).length ? `, 超长列 ${j.errors.length} 处` : "");
      tddgBpLoad(); // 单409w3(52): 导入成功即载批次行面(旧页导入后失败数据 tab 即现)
    } catch (e) { tddg.log = "导入失败: " + e.message; }
    tddg.busy = false;
  }
  async function tddgCommit() {
    if (!tddg.ace) { ElMessage.warning("先导入产生批次"); return; }
    tddg.busy = true;
    try {
      const r = await api.proc(W + "PRC_工资导入提交",
        { ace100: String(tddg.ace), atb930: String(tddg.atb930), aae002: tddg.aae002,
          atc937: String(tddg.atc937), aae011: api.store.oper.aae011 });
      tddg.log = `工资导入提交完成: ${JSON.stringify(r).slice(0, 120)}`;
      ElMessage.success("导入提交完成");
      tddgLoad(tddg.page);
    } catch (e) { tddg.log = "提交失败: " + e.message; }
    tddg.busy = false;
  }
  async function tddgLoad(page, size) {
    if (!tddg.atb930) return;
    tddg.page = page || 1;
    tddg.pageSize = size || tddg.pageSize || 10;
    const tag = api.seqTag(tddg); // 单452 M16 窄化: 序号令牌·busy 复位归新请求管
    try {
      const r = await iquery("REQ-tddd_dialog_compute-tc93Store-Q",
        { store: "tc93Store", atb930: tddg.atb930, atc931: tddg.aae002, atc937: String(tddg.atc937), // 批7: select 值恒字符串=载荷形零变(input-number 变更后曾为数值型)
          page: String(tddg.page), pageSize: String(tddg.pageSize) });
      if (api.isStale(tddg, tag)) return; // 单452 硬序: stale 判置 await 返回体首行·丢弃不触回填
      tddg.rows = r.rows || []; tddg.total = r.totalCount || 0;
    } catch (e) { if (!api.isStale(tddg, tag)) tddg.rows = []; } // 单452: stale 失败不触清空
  }
  async function tddgBpLoad() { // 单409w3(52): 批次行面=旧 tddg_cont 失败数据/成功数据双页签 tc93_bp1(jsp:171/:190)承载归口→tc95_bp 引擎批次(过程异名已申报族)/wb/batch 尾位
    if (!tddg.ace) return;
    try { const j = await api.wb("/batch/" + tddg.ace); tddg.bpRows = j.rows || []; }
    catch (e) { tddg.bpRows = []; }
  }
  function tddgBpExp() { // 单409w3(52): 旧 tddg_cont.jsp:185 失败数据 tab toolbar export=1(lemis 定制 rpc export CSV·成功数据 :190 同族)→新=tc95_bp 批次行客户端 CSV(xls→CSV 收敛)
    if (!(tddg.bpRows || []).length) return ElMessage.warning(EXPORT_EMPTY);
    return api.csvDownload(tddg.bpRows, ["aac003", "aac002", "ace10a", "ace10b"],
      ["姓名", "公民身份证号", "校验状态", "原因"], "工资导入批次行.csv");
  }
  /* 批C 甲腿 51 tddc 三删族(官方册 51 :52 通路替换归 tddg 审核台·旧宿主 tddc_dialog_import
     弹窗 tc93Store_import 网格=tddg.rows 同源 tc93 条件族; atc932≡atc931=tddc_cont.js:85
     form_atc932.setValue(atc931) 月冗余列→新端点同值双传等义):
     flag=1 删除已导入工资=doDel(tddc_dialog_import.js:442 confirm「是否确定删除已导入的
     工资信息？」)→/wb/tddc/del UPDATE tc93 18 列清+atc93p='0'+tc94.atc941 清(tddcAjax.java
     :34-35 verbatim·清列置未导入非物理删);
     flag=2 删除工资总额为0=doDelTc93(:130 confirm「是否确定删除工资总额为0的工资信息？」)
     →DELETE tc94/tc93(atc93aa=0 or null 门 tddcAjax.java:37-38·铁律8 物理删挂账);
     flag=3 删除(工资&险金)=doDelTc93Selected(:58-100 行单选门「请选择一条工资数据!」:126
     +计费区间门 TC90.aae003 空或>=当前月「仍在计费区间内,不能删除!」:91/:94 半角逗号
     verbatim·门移后端同判式=承载形变申报)→DELETE tc94/tc93 按 atc930+atc937='1' 时
     DELETE ac10 当月(tddcAjax.java:40-43·物理删挂账);
     三支成功均「删除成功!」+重查(tc93Store_import 重查 :79-85/:152-158/:461-467→新=
     tddgLoad 同义)。 */
  async function tddgDel(flag) {
    if (!tddg.atb930) { ElMessage.warning("先选结算单元"); return; }
    if (flag === "3") {
      if (tddg.sel.length !== 1) { ElMessage.warning("请选择一条工资数据!"); return; }
    } else {
      const msg = flag === "1" ? "是否确定删除已导入的工资信息？" : "是否确定删除工资总额为0的工资信息？";
      try { await ElMessageBox.confirm(msg, "提示信息", { type: "warning" }); }
      catch (e) { return; }
    }
    try {
      const r = await api.wb("/tddc/del", { flag, atb930: String(tddg.atb930),
        atc931: tddg.aae002, atc937: String(tddg.atc937),
        atc930: flag === "3" ? String(tddg.sel[0].atc930) : "",
        atc900: flag === "3" ? String(tddg.sel[0].atc900 || "") : "",
        aae011: api.store.oper.aae011 });
      if (r.appCode !== 1) { ElMessage.error(r.errMsg || "删除失败"); return; }
      ElMessage.success("删除成功!");
      tddgLoad(tddg.page);
    } catch (e) { ElMessage.error("删除失败: " + e.message); }
  }
  // 单409 子波2 随修(407 先例族·定因=考据不足申报回执): 旧 note 声称「AA99 80% 基线门」
  // 而实现无门=文档与实现不符。补齐旧 doPass(tddg_dialog_tc93List.js :248-266 逐字语义):
  // ①AA99 80% 硬门(基线 round(aaa992*0.8,2) 文件头 :4·:263-266 「工资总额不能小于最低工资
  // 的80%！」verbatim; atc937=='1' 且 atc93l 空零行才进门=旧 :253-262 同条件)②年终奖一年一
  // 度查重(:36-40 同 doPass1)③PRC_TC93_PASS 全 7 参 operAae(旧 3 参面缺经办印记·118.6 万
  // 同步行 aae211 零 'null' 字面量运行时证据定谳=旧键实写经办人)。
  async function tddgPass() {
    const rows = tddg.sel.slice();
    if (!rows.length) { ElMessage.warning("先勾选工资行"); return; }
    const aaa992 = await tddgAA99(tddg.aae002);
    if (aaa992 == null) { ElMessage.error("无有效最低工资标准(AA99 窗口不含该工资年月)"); return; }
    if (String(tddg.atc937) === "1") {
      for (const row of rows) {
        const l = row.atc93l;
        if (l == null || l === "" || parseFloat(l) === 0) {
          if (parseFloat(row.atc93aa) < parseFloat(aaa992)) {
            ElMessage.error("工资总额不能小于最低工资的80%!"); return;
          }
        }
      }
    }
    const year = api.YMD.slice(0, 4);
    for (const row of rows) {
      if ((Number(row.atc93k) || 0) > 0) {
        const r = await iquery("REQ-tddd_dialog_compute-tc93Store-Q",
          { store: "tc93Store", atc900: String(row.atc900), page: "1", pageSize: "500" });
        const old = (r.rows || []).filter(x => String(x.atc930) !== String(row.atc930)
          && String(x.aae001).slice(0, 4) === year)
          .reduce((s, x) => s + (Number(x.atc93k) || 0), 0);
        if (old > 0) { ElMessage.error("年终奖一年度只能发放一次!"); return; }
      }
    }
    try {
      await ElMessageBox.confirm(`审核通过 ${rows.length} 行(TC93_PASS, atc93p 审计七列面)。确认?`, "审核通过");
    } catch (e) { return; }
    tddg.passLog = "";
    try {
      const r = await api.proc(W + "PRC_TC93_PASS",
        Object.assign({ atc930: rows.map(x => x.atc930).join(","), atc932: tddg.aae002 },
          api.operAae()));
      tddg.passLog = "审核通过完成: " + JSON.stringify(r).slice(0, 120);
      ElMessage.success("审核通过完成");
      tddgLoad(tddg.page);
    } catch (e) { tddg.passLog = "审核失败: " + e.message; }
  }
  // 271 修复批#2④: jsid_pass_1 键补齐(旧 tddg_dialog_tc93List.js doPass1 :27-71 逐字语义
  // ——269 波真发现①: 旧侧无 80% 门, 指导方裁定=有意行为非校验缺口, 270 采认)。
  // 与 doPass 三差异: ①js 层年终奖一年一度查重(旧 :36-40 nvl(sum(atc93k),0) 同年同
  // atc900 排除自身行, year=DB 当前年 :6)先于提交 ②PRC_TC93_PASS 全 7 参(atc930 串/
  // atc932/aae011/017/019/020/022=operAae) ③无 AA99 80% 基线门。按钮显隐 atc937=='1'
  // (旧 :19-23 display block/none 同语义)。查重通道=tc93Store atc900 等值行集(零服务改动)。
  async function tddgPass1() {
    const rows = tddg.sel || [];
    if (!rows.length) { ElMessage.warning("请至少选择一条工资名册信息！"); return; }
    const year = api.YMD.slice(0, 4);
    tddg.passLog = "";
    try {
      const keys = [];
      for (const row of rows) {
        if ((Number(row.atc93k) || 0) > 0) {
          const r = await iquery("REQ-tddd_dialog_compute-tc93Store-Q",
            { store: "tc93Store", atc900: String(row.atc900), page: "1", pageSize: "500" });
          const old = (r.rows || []).filter(x => String(x.atc930) !== String(row.atc930)
            && String(x.aae001).slice(0, 4) === year)
            .reduce((s, x) => s + (Number(x.atc93k) || 0), 0);
          if (old > 0) { ElMessage.error("年终奖一年度只能发放一次!"); return; }
        }
        keys.push(row.atc930);
      }
      const r = await api.proc(W + "PRC_TC93_PASS",
        Object.assign({ atc930: keys.join(","), atc932: tddg.aae002 }, api.operAae()));
      tddg.passLog = "审核通过(不校验最低工资限制)完成: " + JSON.stringify(r).slice(0, 120);
      ElMessage.success("审核通过保存成功!");
      tddgLoad(tddg.page);
    } catch (e) { tddg.passLog = "审核失败: " + e.message; }
  }

  // ═══ 单409 子波2 B1 键族(H/I/J·缺口权威=406/408 签收三账·旧锚全回源实文 file:line) ═══
  // AA99 最低工资基线(旧 tddg_dialog_tc93List.js 文件头 :4 getValueByHql 同义:
  //   round(aaa992*0.8,2) where aaa996<=工资月<=aaa997 and aaa991='1';
  //   通道 REQ-ae2d6c175d8e46c4b93cfdeaf1674d7d=aa99Store 同号直用·本地实弹
  //   2010/窗口 201701-202001 实测)。
  async function tddgAA99(atc931) {
    const r = await iquery("REQ-ae2d6c175d8e46c4b93cfdeaf1674d7d",
      { store: "aa99Store", aaa991: "1", page: "1", pageSize: "50" });
    const hit = (r.rows || []).find(x =>
      Number(x.aaa996) <= Number(atc931) && Number(x.aaa997) >= Number(atc931));
    return hit ? Math.round(Number(hit.aaa992) * 0.8 * 100) / 100 : null;
  }
  // I 缺口: jsid_all「全部通过」(旧 tddg_dialog_tc93List.js doAllPass :91-175 逐字语义):
  // 空门「无可操作数据！」(:169-171 半角叹号 verbatim)→行集=tc93Store atc93p='1' 待审面
  // (旧 resetForm nopass 条件 :300 同族)→AA99 基线(:4)+年终奖一年一度查重(:141-148 同
  // doPass1 :36-40 全行扫)+80% 计数(:96-105)>0 时 confirm「工资总额小于最低工资标准80%
  // 的人员将被跳过，确认审核通过？」(:110-135)→跳过谓词=tddgAjax.java :59-86 服务端循环
  // 同构(atc937='1' 且 atc93l 空零 且 atc93aa<基线→跳; 其余 SH 9 参=PRC_TC93_PASS 批量
  // 同语义)→「审核通过保存成功！」(:131/:159 verbatim)。经办印记 operAae(实名证据定谳);
  // 基线缺失=fail-fast(旧=BigDecimal("null")→过程 -30032 异常·有意差异申报)。
  async function tddgAllPass() {
    const r = await iquery("REQ-tddd_dialog_compute-tc93Store-Q",
      { store: "tc93Store", atb930: String(tddg.atb930), atc931: String(tddg.aae002),
        atc937: String(tddg.atc937), atc93p: "1", page: "1", pageSize: "500" });
    const rows = r.rows || [];
    if (!rows.length) { ElMessage.warning("无可操作数据!"); return; }
    const aaa992 = await tddgAA99(tddg.aae002);
    if (aaa992 == null) { ElMessage.error("无有效最低工资标准(AA99 窗口不含该工资年月)"); return; }
    const year = api.YMD.slice(0, 4);
    for (const row of rows) {
      if ((Number(row.atc93k) || 0) > 0) {
        const rr = await iquery("REQ-tddd_dialog_compute-tc93Store-Q",
          { store: "tc93Store", atc900: String(row.atc900), page: "1", pageSize: "500" });
        const old = (rr.rows || []).filter(x => String(x.atc930) !== String(row.atc930)
          && String(x.aae001).slice(0, 4) === year)
          .reduce((s, x) => s + (Number(x.atc93k) || 0), 0);
        if (old > 0) { ElMessage.error("年终奖一年度只能发放一次!"); return; }
      }
    }
    let count = 0;
    if (String(tddg.atc937) === "1") {
      for (const row of rows) {
        const l = row.atc93l;
        if (l == null || l === "" || parseFloat(l) === 0) {
          if (parseFloat(row.atc93aa) < parseFloat(aaa992)) count++;
        }
      }
    }
    const go = async () => {
      const passed = rows.filter(row => { // 旧 tddgAjax :59-86 跳过谓词同构
        if (String(tddg.atc937) !== "1") return true;
        const l = row.atc93l;
        if (l == null || l === "" || parseFloat(l) === 0) {
          return parseFloat(row.atc93aa) >= parseFloat(aaa992);
        }
        return true;
      });
      tddg.passLog = "";
      try {
        await api.proc(W + "PRC_TC93_PASS",
          Object.assign({ atc930: passed.map(x => x.atc930).join(","), atc932: tddg.aae002 },
            api.operAae()));
        tddg.passLog = "全部通过: 提交 " + passed.length + "/" + rows.length
          + " 行(低于基线跳过 " + (rows.length - passed.length) + ")";
        ElMessage.success("审核通过保存成功!");
        tddgLoad(tddg.page);
      } catch (e) { tddg.passLog = "审核失败: " + e.message; }
    };
    if (count > 0) {
      try { await ElMessageBox.confirm("工资总额小于最低工资标准80%的人员将被跳过，确认审核通过？", "提示信息"); }
      catch (e) { return; } // 旧 :110-135 取消支=静默返回
      await go();
    } else await go();
  }
  // tc94 细项 str 形(旧 tddg_dialog_salarydetail.js :169-231 verbatim 同构):
  // "aaa902：atc941" 全角冒号+全角逗号连接, 末行无逗号(null 值旧 JS 拼 "null" 字面=忠实不修)。
  function tddgStr(rows) {
    return rows.map((r, i) => String(r.aaa902) + "：" + String(r.atc941)
      + (i < rows.length - 1 ? "，" : "")).join("");
  }
  // H 缺口①: jsid_mod「细项调整」(旧 td/d/g tddg_dialog_salarydetail 8 组 tc94; 旧
  // tddg_cont.js :8 doModify 连接注释死+页无键=死腿复活 候认①; 写回链 tddg_cont.js
  // :300-360 verbatim: 弹窗标题「细项工资维护」:309·门==1「请选择一条工资名册信息！」)。
  // 保存序=旧 :158 saveWithOther [yf,[kk,bf,ms,nzj,sj,bcj,bj]](REQ-c2b5c56e… 8 支);
  // sum 列映射 yf→atc933/kk→atc934/bf→atc935/ms→atc936/nzj→atc93k/sj→atc93l/bcj→atc93m/
  // bj→atc93y(RAW 不归零)+str1-8→atc938/939/93a/93b/93h/93i/93j/93z(REQ-tddg_cont-U
  // store tc93Store_Q)→doQuery+「保存成功」(:355 verbatim 无叹号)。承载形变申报: 旧单
  // POST 原子 saveWithOther→新逐 store POST; 旧 HQL sum(保存后库真)→新客户端求和(刚存
  // 值同真·并发改面旧新同险)。doClose「页面数据有更改，是否确认关闭页面。」verbatim。
  const XM_TABS = [ // 展示序=旧 jsp 页签序(病假 aaa901='8' 先于 经济补偿金 aaa901='7')
    { k: "tc94Store_yf", t: "应发工资", aaa901: "1", sum: "atc933", str: "atc938" },
    { k: "tc94Store_kk", t: "扣款", aaa901: "2", sum: "atc934", str: "atc939" },
    { k: "tc94Store_bf", t: "补发", aaa901: "3", sum: "atc935", str: "atc93a" },
    { k: "tc94Store_ms", t: "免税", aaa901: "4", sum: "atc936", str: "atc93b" },
    { k: "tc94Store_nzj", t: "年终奖", aaa901: "5", sum: "atc93k", str: "atc93h" },
    { k: "tc94Store_sj", t: "事假", aaa901: "6", sum: "atc93l", str: "atc93i" },
    { k: "tc94Store_bj", t: "病假", aaa901: "8", sum: "atc93y", str: "atc93z" },
    { k: "tc94Store_bcj", t: "经济补偿金", aaa901: "7", sum: "atc93m", str: "atc93j" },
  ];
  const xm = reactive({ open: false, busy: false, dirty: false, aac003: "", atc930: null, cur: "tc94Store_yf", groups: {} });
  async function xmOpen() {
    if ((tddg.sel || []).length !== 1) { ElMessage.warning("请选择一条工资名册信息！"); return; } // 旧 :300/:331 verbatim
    xm.atc930 = tddg.sel[0].atc930; xm.aac003 = tddg.sel[0].aac003 || "";
    xm.dirty = false; xm.cur = "tc94Store_yf"; xm.groups = {};
    for (const g of XM_TABS) {
      const r = await iquery("REQ-8643ea11082b45b996494bda636aced2",
        { store: g.k, atc930: String(xm.atc930), aaa901: g.aaa901, page: "1", pageSize: "200" });
      xm.groups[g.k] = (r.rows || []).map(x => Object.assign({}, x));
    }
    xm.open = true;
  }
  async function xmSave() {
    xm.busy = true;
    try {
      const strOf = {}; // 保存序=旧 saveWithOther :158: yf→[kk,bf,ms,nzj,sj,bcj,bj](XM_SAVE 序)
      for (const g of XM_SAVE.map(k => XM_TABS.find(x => x.k === k))) {
        const rows = (xm.groups[g.k] || []).filter(r => r.__edit);
        if (rows.length) {
          await api.interaction("REQ-c2b5c56e31944c0fbabf81ff247cfd43",
            { store: g.k, rows: rows.map(r => ({ __state: "modified", atc940: r.atc940, atc941: r.atc941 })) });
        }
        strOf[g.str] = tddgStr(xm.groups[g.k] || []);
      }
      const sums = {}; // 旧 returnValue :337+ HQL sum(atc941) 逐组→客户端求和(承载形变申报)
      for (const g of XM_TABS) sums[g.sum] = (xm.groups[g.k] || []).reduce((s, r) => s + (Number(r.atc941) || 0), 0);
      const r93 = await iquery("REQ-tddg_cont-Q", { store: "tc93Store_Q", atc930: String(xm.atc930) }); // 旧 :306-311 requery verbatim 同号
      const row = (r93.rows || [])[0];
      if (!row) throw new Error("TC93 行查失(atc930=" + xm.atc930 + ")");
      const up = { __state: "modified", atc930: row.atc930 };
      XM_TABS.forEach(g => { up[g.sum] = sums[g.sum]; up[g.str] = strOf[g.str]; });
      await api.interaction("REQ-tddg_cont-U", { store: "tc93Store_Q", rows: [up] }); // 旧 :329-340 写回 verbatim 同号
      tddgLoad(tddg.page); // 旧 :341 doQuery
      ElMessageBox.alert("保存成功"); // 旧 :342-344 verbatim 无叹号·不关弹窗(run2 实弹: 对象形参被 EP 串化·房规=字符串形 approval.js :310)
      xm.dirty = false;
    } catch (e) { ElMessage.error("保存失败: " + e.message); }
    xm.busy = false;
  }
  function xmClose() {
    if (!xm.dirty) { xm.open = false; return; }
    ElMessageBox.confirm("页面数据有更改，是否确认关闭页面。", "提示信息") // 旧 doClose verbatim
      .then(() => { xm.open = false; }).catch(() => {});
  }
  // H 缺口②: 「细项工资维护」dc 链(51 册 fix A 通路替换归口落位·候认②; 旧
  // tddc_dialog_import.js doModify :293-390 verbatim): 门>0「请选择一条工资名册信息！」
  // →弹 tddc_dialog_salarydetail「细项工资维护」700×500(12 组: jbgz 基本工资+tc94
  // aaa901 1-11)→保存序=旧 :224 saveWithOther [yf,[kk,bf,ms,nzj,sj,bcj,bj,sh,fhdw,grjn,
  // jbgz]]→写回(:317-382 verbatim): 11 组 sum 归零(!v||v==0?0:v)+atc93p='1'+11 str+
  // atc93x=str12+atc93aa=(str12+yf-kk-sj-bj+bcj+sh+fhdw+grjn+ms+bf+nzj).toFixed(2)
  // (旧 :361-373 公式逐项)→REQ-tddc_dialog_import-tc94Store-Save store tc93Store_tmp
  // (写回前 requery 走 REQ-tddc_dialog_import-tb90Store-Q=旧 :316 怪癖 verbatim·
  // interactions.json tc93Store_tmp 在册)→重查网格+「保存成功」。
  const XMD_TABS = [ // 展示序=旧 tddc_dialog_salarydetail.jsp 页签序(应发第2·病假先于经济补偿金)
    { k: "tc94Store_yf", t: "应发工资", aaa901: "1", sum: "atc933", str: "atc938" },
    { k: "tc94Store_kk", t: "扣款", aaa901: "2", sum: "atc934", str: "atc939" },
    { k: "tc94Store_bf", t: "补发", aaa901: "3", sum: "atc935", str: "atc93a" },
    { k: "tc94Store_ms", t: "免税", aaa901: "4", sum: "atc936", str: "atc93b" },
    { k: "tc94Store_nzj", t: "年终奖", aaa901: "5", sum: "atc93k", str: "atc93h" },
    { k: "tc94Store_sj", t: "事假", aaa901: "6", sum: "atc93l", str: "atc93i" },
    { k: "tc94Store_bj", t: "病假", aaa901: "8", sum: "atc93y", str: "atc93z" },
    { k: "tc94Store_bcj", t: "经济补偿金", aaa901: "7", sum: "atc93m", str: "atc93j" },
    { k: "tc94Store_sh", t: "税后扣除费用", aaa901: "9", sum: "atc93z3", str: "atc93z4" },
    { k: "tc94Store_fhdw", t: "返还单位", aaa901: "10", sum: "atc93x1", str: "atc93x2" },
    { k: "tc94Store_grjn", t: "个人交纳", aaa901: "11", sum: "atc93x3", str: "atc93x4" },
  ];
  // 保存序=旧 saveWithOther 主 store+尾随数组序(tddg :158 / tddc :224 verbatim): yf 先,
  // [kk,bf,ms,nzj,sj,bcj,bj(,sh,fhdw,grjn,jbgz)] 后 — 与展示序脱钩(bj 展示在前·保存在后)。
  const XM_SAVE = ["tc94Store_yf", "tc94Store_kk", "tc94Store_bf", "tc94Store_ms",
    "tc94Store_nzj", "tc94Store_sj", "tc94Store_bcj", "tc94Store_bj"];
  const XMD_SAVE = ["tc94Store_yf", "tc94Store_kk", "tc94Store_bf", "tc94Store_ms",
    "tc94Store_nzj", "tc94Store_sj", "tc94Store_bcj", "tc94Store_bj", "tc94Store_sh",
    "tc94Store_fhdw", "tc94Store_grjn"];
  const xmd = reactive({ open: false, busy: false, dirty: false, aac003: "", atc930: null, cur: "jbgz", groups: {}, atc93x: null });
  async function xmdOpen() {
    if (!(tddg.sel || []).length) { ElMessage.warning("请选择一条工资名册信息！"); return; } // 旧 :294/:389 门>0
    xmd.atc930 = tddg.sel[0].atc930; xmd.aac003 = tddg.sel[0].aac003 || "";
    xmd.dirty = false; xmd.cur = "jbgz"; xmd.groups = {};
    const r0 = await iquery("REQ-tddc_dialog_salarydetail-tc94Store-Q",
      { store: "tc93Store_jbgz", atc930: String(xmd.atc930), page: "1", pageSize: "10" }); // 旧 :212-216 jbgz 组 verbatim 同号
    xmd.atc93x = (r0.rows || [])[0] ? (r0.rows[0].atc93x == null ? null : r0.rows[0].atc93x) : null;
    for (const g of XMD_TABS) {
      const r = await iquery("REQ-tddc_dialog_salarydetail-tc94Store-Q",
        { store: g.k, atc930: String(xmd.atc930), aaa901: g.aaa901, page: "1", pageSize: "200" });
      xmd.groups[g.k] = (r.rows || []).map(x => Object.assign({}, x));
    }
    xmd.open = true;
  }
  async function xmdSave() {
    xmd.busy = true;
    try {
      const strOf = {}; // 保存序=旧 saveWithOther :224: yf→[kk,bf,ms,nzj,sj,bcj,bj,sh,fhdw,grjn,jbgz](XMD_SAVE 序·jbgz=tc93 行走写回)
      for (const g of XMD_SAVE.map(k => XMD_TABS.find(x => x.k === k))) {
        const rows = (xmd.groups[g.k] || []).filter(r => r.__edit);
        if (rows.length) {
          await api.interaction("REQ-tddc_dialog_salarydetail-tc94Store-Save",
            { store: g.k, rows: rows.map(r => ({ __state: "modified", atc940: r.atc940, atc941: r.atc941 })) });
        }
        strOf[g.str] = tddgStr(xmd.groups[g.k] || []);
      }
      const nz = v => (!v || Number(v) === 0) ? 0 : v; // 旧 :319-329 归零 verbatim
      const sums = {};
      for (const g of XMD_TABS) sums[g.sum] = nz((xmd.groups[g.k] || []).reduce((s, r) => s + (Number(r.atc941) || 0), 0));
      const r93 = await iquery("REQ-tddc_dialog_import-tb90Store-Q",
        { store: "tc93Store_tmp", atc930: String(xmd.atc930) }); // 旧 :316 requery 怪癖 verbatim 同号
      const row = (r93.rows || [])[0];
      if (!row) throw new Error("TC93 行查失(atc930=" + xmd.atc930 + ")");
      const up = { __state: "modified", atc930: row.atc930, atc93p: "1" }; // 旧 :331 atc93p='1'
      XMD_TABS.forEach(g => { up[g.sum] = sums[g.sum]; up[g.str] = strOf[g.str]; });
      up.atc93x = String(xmd.atc93x == null ? "" : xmd.atc93x) === "" ? null : xmd.atc93x; // 旧 :357 str12=row0.atc93x
      up.atc93aa = (parseFloat(xmd.atc93x == null ? 0 : xmd.atc93x) // 旧 :358-373 公式逐项 verbatim
        + parseFloat(sums.atc933) - parseFloat(sums.atc934) - parseFloat(sums.atc93l)
        - parseFloat(sums.atc93y) + parseFloat(sums.atc93m) + parseFloat(sums.atc93z3)
        + parseFloat(sums.atc93x1) + parseFloat(sums.atc93x3) + parseFloat(sums.atc936)
        + parseFloat(sums.atc935) + parseFloat(sums.atc93k)).toFixed(2);
      await api.interaction("REQ-tddc_dialog_import-tc94Store-Save",
        { store: "tc93Store_tmp", rows: [up] }); // 旧 :374-380 save verbatim 同号
      tddgLoad(tddg.page); // 旧 :381-383 重查网格
      ElMessageBox.alert("保存成功"); // 旧 :384-386 verbatim
      xmd.dirty = false;
    } catch (e) { ElMessage.error("保存失败: " + e.message); }
    xmd.busy = false;
  }
  function xmdClose() {
    if (!xmd.dirty) { xmd.open = false; return; }
    ElMessageBox.confirm("页面数据有更改，是否确认关闭页面。", "提示信息") // 旧 doClose verbatim
      .then(() => { xmd.open = false; }).catch(() => {});
  }
  // J 缺口②(53 册 fix A·旧 tddd_cont.js doExcelNew :292-328 逐字): 「导出应发花名册」——
  // 门「没有可操作的数据」(:293-295 无叹号 verbatim)→PRC_工资名册导出保存 7 参(:303
  // [atb930,"",atc931,atc932,atc937,"0",aae011]·isall='0'·参名承 tddbExportNew 先例)
  // →6 列行集(:312 hql TC93⋈TC90 aac003/aac002/aae00b/atc931/aae002/atb931·通道
  // REQ-tddb_dialog_export-tc93Store-Q+tc90Store e00 映射=297 先例)→文件名
  // atb931+atc931+"名册"(:316 verbatim)→列头=模板前 6 列(tddd_export_hmc.xls 行0
  // xlrd 实读)。xls→CSV 收敛(295/323 在册); 承载形变: 旧=网格勾选行集定门, 新=stl 区
  // 单元+月条件定面(过程落库面全量同语义)。
  const JEXP_COLS = ["aac003", "aac002", "e00", "atc931", "aae002", "atb931"];
  const JEXP_TITLES = ["姓名", "身份证号", "职工号", "工资年月", "累计计税年月", "所属用人单位"];
  async function jexp() {
    if (!stl.atb930) { ElMessage.warning("没有可操作的数据"); return; }
    if (!/^\d{6}$/.test(String(stl.atc931 || ""))) {
      ElMessage.error("请正确输入工资所属年月信息，例如201101！"); return; // 旧同文件 :43-:130 文案族 verbatim
    }
    try {
      await api.proc(W + "PRC_工资名册导出保存",
        { atb930: String(stl.atb930), flag: "", atc931: stl.atc931, atc932: stl.atc932,
          atc937: String(stl.atc937), isall: "0", aae011: api.store.oper.aae011 });
      const rows = await tddbQall("REQ-tddb_dialog_export-tc93Store-Q",
        { store: "tc93Store_save", atb930: String(stl.atb930), atc931: stl.atc931,
          atc937: String(stl.atc937) });
      const c90 = await tddbQall("REQ-tddb_dialog_export-tc90Store-Q",
        { store: "tc90Store", atb930: String(stl.atb930) });
      const m = {}; c90.forEach(x => { m[String(x.atc900)] = x.aae00b; }); // 旧 :312 b.aae00b
      const data = rows.map(x => Object.assign({}, x, { e00: m[String(x.atc900)] }));
      const unit = (settleUnits.value || []).find(u => String(u.atb930) === String(stl.atb930)) || {}; // ref 解包(:70 ref[]·:513 同形; ui409w2 run6 实锚 settleUnits.find is not a function)
      api.csvDownload(data, JEXP_COLS, JEXP_TITLES,
        (unit.atb931 || "") + stl.atc931 + "名册.csv");
    } catch (e) { ElMessageBox.alert(e.message); } // 旧 :305-309 -1 支 alert errMsg verbatim 形
  }

  // ── ④ 导出工资名册 (tddb) ──
  // 单299 池② I025 P11/P12/P13/P18 四件随批:
  // P12 store 错挂根修(195 缺陷链·I025册 §一): 主面挂视图 v_ab01_tb90_tb93Store_L(59 列,
  //   xa-metadata 在册)替代 tb90Store 裸表——旧 doQuery 同构(tddb_cont.js :71-72
  //   setCondition("atb90r='3' and atb90p='1' and atb90y='1'")+setInteraction 同 REQ, 存
  //   _L; :70 aae017 行=注释死块不复刻亲读)。固定三条件→__fx 绑参(A45 扩围)。
  // P11 条件 9 件(I025册 ④P11: aab00a/aab998/aab020/atb904/atb90y/atb90aa/atb90t/aab00e/
  //   atb931; 新侧原有 aab004__like)——旧 form_1 十字段(tddb_cont.jsp :42-102 label 亲读)
  //   全部 eq 直用; 码表 5 类下拉=AAB020/ATB904/ATB90Y/ATB90AA/ATB90T+AAB00E(PG aa10
  //   六类在册实拍 34/5/2/2/2/6 行·/wb/codes 白名单随批扩)。
  // P13 选行带出(doCheckSelect :38-55 亲读): 行点击→atb90ae 三支推社保月 atc932·
  //   atb90aa 两支推工资月 atc931(旧 lastMonth/currentMonth/nextMonth :16-18=ADD_MONTHS
  //   yyyyMM 串同构)。
  // P18 弹窗快查+显示全部(resetForm :74-75/doShowAll :370/jsid_quick+jsid_all :37-38 亲读):
  //   条件串嵌套 OR 组 QueryExecutor 无法表达→客户端谓词同义实现(形制差异申报·详 tddbDlgPred);
  //   快查旧形=QuickSearch 下拉选行(qsSelect :357-367 选行后单行过滤)→新形=contains 过滤
  //   aac002/aac003/aae00b 三列(QS configId=tc90 同列); 导出 e00 映射仍用全量 c90(旧
  //   hqlExport SQL 内联 TC90 JOIN 不受网格过滤影响=同构)。
  const tddb = reactive({
    q: { aab004__like: "", aab00a: "", aab998: "", aab020: "", atb904: "",
      atb90y: "", atb90aa: "", atb90t: "", atb931: "", aab00e: "" },
    rows: [], busy: false, sel: null,
    dlg: false, c90: [], c90sel: [], qs: "", atc931: _now(), atc932: _now(), atc937: "1", log: "",
    unitRow: null, dlgTitle: "", // 303 P20: 弹窗带出区行快照(旧 jsid_form_tb93 bind row0)+动态标题快照(旧 :73 dialogData 传值=开窗时刻)
    page: 1, total: 0, pageSize: 10 });
  const TDDB_FX = [{ c: "atb90r", o: "eq", v: "3" }, { c: "atb90p", o: "eq", v: "1" },
    { c: "atb90y", o: "eq", v: "1" }]; // doQuery :71 verbatim(绑参转译)
  // P11 码表下拉(旧 renderType 字典绑定; PG aa10 六类在册)
  const tddbCodes = reactive({ aab020: [], atb904: [], atb90y: [], atb90aa: [], atb90t: [], aab00e: [] });
  async function tddbLoadCodes() {
    for (const c of Object.keys(tddbCodes)) {
      try {
        tddbCodes[c] = (await api.wb("/codes?category=" + c))
          .map(r => ({ v: String(r.aaa102), l: r.aaa102 + "-" + r.aaa103 }));
      } catch (e) { tddbCodes[c] = []; }
    }
  }
  async function tddbLoad(page, size) {
    tddb.busy = true; tddb.page = page || 1;
    tddb.pageSize = size || tddb.pageSize || 10;
    try {
      const r = await iquery("REQ-tddb_cont-tb90Store-Q", Object.assign({
        store: "v_ab01_tb90_tb93Store_L", page: String(tddb.page), pageSize: String(tddb.pageSize),
        __fx: JSON.stringify(TDDB_FX), // doQuery :71 固定三条件(绑参)
      }, tddb.q)); // P11: 十条件 eq 直用(空串 iquery 剥除=与旧 createCondition 空域不挂同构)
      tddb.rows = r.rows || []; tddb.total = r.totalCount || 0;
    } catch (e) { ElMessage.error(e.message); }
    tddb.busy = false;
  }
  function tddbReset() { // 单409w4(M族·50 面): 旧 btn_reset(tddb_cont.jsp:114)→doReset(tddb_cont.js:90-94)=form_1.reset(十字段 aab004/aab00a/aab998/aab020/atb904/atb90y/atb90aa/atb90t/aab00e/atb931 jsp:29 form_1 亲读)+v_ab01_tb90_tb93Store_L reset+grid_1 重挂置空→新: q 十键清+rows/total 清+回页 1+选行清(grid 重挂置空忠实); form_2 年月/次数域(atc931/atc932/atc937 jsp:138)不动=旧 doReset 不触 form_2 忠实
    for (const k of Object.keys(tddb.q)) tddb.q[k] = "";
    tddb.rows = []; tddb.total = 0; tddb.page = 1; tddb.sel = null;
  }
  // P13 选行带出(旧 :38-55 逐支同构)
  const _ymShift = (n) => { const d = new Date(); d.setMonth(d.getMonth() + n);
    return d.getFullYear() + String(d.getMonth() + 1).padStart(2, "0"); };
  function tddbCheckSel(r) {
    if (!r) return;
    const ae = String(r.atb90ae || ""), aa = String(r.atb90aa || "");
    if (ae === "01") tddb.atc932 = _ymShift(-1);      // 当月发上月险金
    else if (ae === "02") tddb.atc932 = _now();       // 当月发当月险金
    else if (ae === "03") tddb.atc932 = _ymShift(1);  // 当月发下月险金
    if (aa === "01") tddb.atc931 = _now();            // 当月发当月工资
    else if (aa === "02") tddb.atc931 = _ymShift(-1); // 当月发上个月工资
  }
  // I025 P14(303 批): 工资名册确认门——旧 doConfirm(tddb_cont.js :106-:205 亲读)八活门:
  // 门1 选行「请选择一条结算单元信息！」(:202·原「先选结算单元行」系自创文案勘正 verbatim·307 锚勘正=旧书 :207 系误书·实文 else 支 showMsg 落 :202〔:201-:204〕·回执 308);
  // 门2 atc931「请输入工资所属年月！」(:116-118); 门3 form_atc932.setValue(atc931) 自动同步
  // 后校验「请输入社保所属年月！」(:120-124·旧 atc932 readonly=只由同步而来 jsp:161);
  // 门4 atc937「请选择是工资发放次数！」(:145·307 锚勘正=旧书 :148-150 系误书·实文 showMsg 落 :145〔:144-:146〕·回执 308); 门5-8 计数门走 /wb/tddb-confirm-gate
  // (服务端 first-hit 门序 5→6→7→8·文案 verbatim·count 键域忠实=端点注释); 注释死块(flag
  // 门/max atc937 已核算导出门/首月险金校验)=旧源注释代码不搬如实记。
  async function tddbDlg() {
    if (!tddb.sel) { ElMessage.warning("请选择一条结算单元信息！"); return; } // 旧 :202 verbatim(307 勘正)
    if (tddb.atc931 == null || tddb.atc931 === "") { ElMessage.error("请输入工资所属年月！"); return; } // 旧 :116-118
    tddb.atc932 = tddb.atc931; // 旧 :120 setValue 同步(先同步再校验, 旧 :121-124)
    if (tddb.atc932 == null || tddb.atc932 === "") { ElMessage.error("请输入社保所属年月！"); return; }
    const atc937 = String(tddb.atc937 == null ? "" : tddb.atc937);
    if (atc937 === "") { ElMessage.error("请选择是工资发放次数！"); return; } // 旧 :145(307 勘正)
    const atb930 = Number(tddb.sel.atb930); // 主面行=v_ab01_tb90_tb93 视图行自带 atb930(:707 注)
    if (!atb930) { ElMessage.error("请选择一条结算单元信息！"); return; }
    try {
      const g = await api.wb(`/tddb-confirm-gate?atb930=${atb930}&atc931=${tddb.atc931}&atc932=${tddb.atc932}&atc937=${encodeURIComponent(atc937)}`);
      if (g.gate) { ElMessage.error(g.msg); return; } // 门5-8 first-hit(旧 showMsg 同款拦截)
    } catch (e) { ElMessage.error(e.message); return; }
    tddb.dlgTitle = "导出生成工资名册（工资所属年月" + tddb.atc931 + "）,第" + atc937 + "次"; // 旧弹窗 js :73 setTitle verbatim(开窗时刻快照)
    tddb.dlg = true; tddb.qs = ""; tddb.c90sel = []; // P18: 弹窗每开=resetForm 语义(快查清零)
    try {
      // 真发现12 根修(255 波 probe_write_W4 S16 实弹): 旧 tddb_dialog_export.js(lemis)
      // :44/:63-65 名册弹窗 tc90Store_grid 按 atb930=结算单元过滤, 主面行=v_ab01_tb90_tb93
      // 联合视图行(行自带 atb930)——新仓主网格=tb90Store 裸表无 atb930 列, 旧接(075 波)
      // 误把协议号塞进 atb930 参数=弹窗恒空表。以协议号经联合视图反查单元键对齐旧语义。
      const rv = await iquery("REQ-tddb_cont-tb90Store-Q",
        { store: "v_ab01_tb90_tb93Store_Q", atb900: tddb.sel.atb900 });
      const unit = (rv.rows || [])[0] && (rv.rows[0].atb930 != null ? rv.rows[0].atb930 : tddb.sel.atb900);
      tddb.unit = unit;
      tddb.unitName = (rv.rows || [])[0] ? rv.rows[0].atb931 : ""; // 旧 excelTitle=atb931+atc931+…(:86/:161)
      tddb.unitRow = (rv.rows || [])[0] || null; // P20 带出区(旧 jsid_form_tb93 bind row0 :43-47 同源)
      tddb.c90 = await tddbQall("REQ-tddb_dialog_export-tc90Store-Q",
        { store: "tc90Store", atb930: unit }); // 旧 tc90Store_grid 全单元行(1786 行实拍·10 行/页截断根修)
    } catch (e) { tddb.c90 = []; }
  }
  // I025 P18: 弹窗 tc90 网格条件串客户端谓词(resetForm :74/doShowAll :370 条件串 verbatim 亲读)。
  // SQL AND 优先于 OR → g1=(aae100='1' AND atb90r='3') OR aae003>=atc931 OR (aae003>=atc932
  // AND atc90g='1'); g2=aae002<=atc931 OR (aae002<=atc932 AND atc90g='1'); atb930 已由加载
  // 参数保证。嵌套 OR 组 QueryExecutor 无法表达(__fx 恒 AND)→客户端同义谓词=形制差异申报。
  // NULL 比较=SQL 假(_num null 守卫); 年月数值比较(aae002/aae003=yyyyMM)。
  const _num = (v) => (v == null ? null : Number(v));
  function tddbDlgPred(r) {
    const c931 = _num(tddb.atc931), c932 = _num(tddb.atc932), e2 = _num(r.aae002), e3 = _num(r.aae003);
    const g1 = (String(r.aae100) === "1" && String(r.atb90r) === "3")
      || (e3 != null && c931 != null && e3 >= c931)
      || (e3 != null && c932 != null && e3 >= c932 && String(r.atc90g) === "1");
    const g2 = (e2 != null && c931 != null && e2 <= c931)
      || (e2 != null && c932 != null && e2 <= c932 && String(r.atc90g) === "1");
    return g1 && g2;
  }
  // 显示面=条件过滤+快查(P18 jsid_quick 三列 aac002/aac003/aae00b contains·QS configId=tc90);
  // 导出 e00 映射仍走全量 tddb.c90(tddbCsvE0·旧 hqlExport SQL 内联 TC90 JOIN 同构不受网格过滤影响)
  const tddbC90View = computed(() => {
    let rows = (tddb.c90 || []).filter(tddbDlgPred);
    const qs = (tddb.qs || "").trim();
    if (qs) rows = rows.filter(r => String(r.aac003 || "").includes(qs)
      || String(r.aac002 || "").includes(qs) || String(r.aae00b || "").includes(qs));
    return rows;
  });
  // ── 弹窗三键真接(297 批 T3·P15/P16/P17 解锁: 三 proc 已移植入 src) ──
  // 旧源=tddb_dialog_export.js 连线 :21-23(勘A亲读): btn_excel→doExcel(:157 导出保存 isall'1'全量)
  // /btn_excel_new→doExcelNew(:80 细项模板 FLAG 门→导出保存'0'→生成工资名头)/id_choose→doChoose
  // (:315 勾选串→勾选保存 8 参)。落库面=三 proc verbatim; 下载面=旧 specialExport2(common.js:3100)
  // →FileDownLoadServlet2 恒死(283 四证族·A55 已裁·297 T2 同日四象复拍在档 work/ddcp297/
  // t2_specialExport2_297.log)→新端=tc93Store-Q 拉行+csvDownload(可用重建通道)。
  // 有意差异申报: ①F_GET_AAA103 码表转译不复刻(296 先例)=atc93n 原值列 ②xls→CSV(UTF-8 BOM)
  // ③AA90 细项空门前端门省略(旧 getCountByHql·新端无 aa90 通用 REQ·proc 面本无此门=旧后端同)
  // ④doExcel/doChoose hqlTitle 尾缀",atb930,tddb_exportAll"=旧调试残留不复刻(CSV 列数=数据列数)。
  const TDB8_COLS = ["atc930", "aac003", "aac002", "e00", "atc931", "atb931", "atc93n", "atc93x"];
  const TDB8_TITLES = ["主键", "姓名", "身份证号", "职工号", "工资所属年月", "所属用人单位", "是否包含上月工资", "基本工资"]; // 旧 :168/:331 title verbatim(勘A实文抽验)
  // I025 P20(303 批): 弹窗结算单元信息只读带出区 13 字段(旧 tddb_dialog_export.jsp :44-:124
  // desc verbatim 亲读——wave_plan「15 字段」系排波时笔记误记, 实文 13 定谳如实勘正)
  const TDDB13_COLS = ["atb931", "atb904", "aab004", "aab00a", "atb905", "atb906", "atb907",
    "atb934", "atb935", "atb90ad", "atb90y", "atb90aa", "atb90ab"];
  // 单470 批5 P0-①: 带出区日期三件显示纯化(TDDB13 池 3 名·只读插值件零写路径=挂账① 同律
  // 可落刀)——wire REQ-tddb_cont-tb90Store-Q atb905/906/907 非空 60 行全 iso_t 实拍+cols 三列
  // 在册(2026-12-20·work/ddcp524/p0_1_wire_dingji.log)·显示层截 yyyy-MM-dd 复刻旧 91 契约
  // (批1 四证链·显存分离库存零动)·可逆=白名单置空即回批4 态
  const TDDB13_DATE_COLS = ["atb905", "atb906", "atb907"];
  const _currMonth = () => { const d = new Date(); return d.getFullYear() * 100 + d.getMonth() + 1; }; // 旧 :17 currMonth
  // 全量拉行(交互面默认 10 行/页·旧 hqlExport=服务端全量→客户端按 200/页循环拉全·296 批 cap 口径)
  async function tddbQall(code, params) {
    const out = [];
    for (let page = 1; ; page++) {
      const r = await iquery(code, Object.assign({ page: String(page), pageSize: "200" }, params));
      const rows = r.rows || [];
      out.push(...rows);
      const total = Number(r.totalCount || 0);
      if (!rows.length || out.length >= total) break;
    }
    return out;
  }
  async function tddbCsvRows(byChoose) {
    const unit = String(tddb.unit != null ? tddb.unit : tddb.sel.atb900);
    // hqlExport 谓词 verbatim(勘A实文抽验: P15 :131/P16 :181 aae001/aae002=atc931·P17 :345=currMonth 当月):
    // atb930+atc931+atc937+aae001/aae002——P15/P16(全量)按工资月·P17(勾选)按当月
    const e01e02 = byChoose ? _currMonth() : tddb.atc931;
    let rows = await tddbQall("REQ-tddb_dialog_export-tc93Store-Q",
      { store: "tc93Store_save", atb930: unit, atc931: tddb.atc931,
        atc937: String(tddb.atc937), aae001: e01e02, aae002: e01e02 });
    // P16 :181 order by tc93.atc900·P17 :345 无序(Oracle 物理序)→下载面统一 atc900 序=确定性重建申报
    rows = rows.slice().sort((a, b) => (Number(a.atc900) > Number(b.atc900) ? 1 : -1));
    if (byChoose) { // 旧 :346 atc900 in (勾选串)→客户端同构过滤
      const sel = new Set(tddb.c90sel.map(x => String(x.atc900)));
      rows = rows.filter(x => sel.has(String(x.atc900)));
    }
    return rows;
  }
  function tddbCsvE0(rows, key) { // 列4(勘A): P15=tc90.aae00b(旧 :131 b.aae00b)·P16/P17=tc90.aae00a(旧 :181/:345)
    const m = {};
    (tddb.c90 || []).forEach(x => { m[String(x.atc900)] = x[key]; });
    return rows.map(x => Object.assign({}, x, { e00: m[String(x.atc900)] }));
  }
  // P15 doExcelNew「导出工资名册」(旧 :80-153): FLAG 门→导出保存 isall'0'→名头→下载(列头=proc 动态名头)
  async function tddbExportNew() {
    if (!tddb.c90.length) { ElMessage.warning("没有可操作的数据"); return; }
    const unit = String(tddb.unit != null ? tddb.unit : tddb.sel.atb900);
    try {
      const v = await api.proc(W + "PRC_修改工资细项模板",
        { atb930: unit, atc931: tddb.atc931, atc932: tddb.atc932,
          atc937: String(tddb.atc937), aae011: api.store.oper.aae011 });
      if (String(v.flag) === "1") { // 旧 :104 门判(FLAG 恒'0'=源怪癖·门保持·勘A实文抽验)
        ElMessage.warning("工资模板细项存在变动,请点击【导出全部工资名册】!"); return; // 旧 :105 半角标点 verbatim
      }
      await api.proc(W + "PRC_工资名册导出保存",
        { atb930: unit, flag: "", atc931: tddb.atc931, atc932: tddb.atc932,
          atc937: String(tddb.atc937), isall: "0", aae011: api.store.oper.aae011 }); // 旧 :108-109 7 参 isall'0'
      const h = await api.proc(W + "PRC_生成工资名头",
        { atb900: String(tddb.sel.atb900), atb930: unit }); // 旧 :120-121 2 参
      const rows = await tddbCsvRows(false);
      const titles = String(h.header || "主键,姓名,身份证号,职工号,工资所属年月,所属用人单位,是否包含上月工资,基本工资").split(",");
      api.csvDownload(tddbCsvE0(rows, "aae00b"), TDB8_COLS, titles,
        (tddb.unitName || "") + tddb.atc931 + "工资.csv"); // 旧 :119 excelTitle=atb931+atc931+"工资"
      tddb.log = "导出完成: 落库=导出保存(isall0)+名头·下载=CSV 重建(A55)";
    } catch (e) { tddb.log = "导出失败: " + e.message; }
  }
  // P16 doExcel「导出全部工资名册」(旧 :157-190): 导出保存 isall'1'→下载(全量·order by atc900)
  async function tddbExportAll() {
    if (!tddb.c90.length) { ElMessage.warning("没有可操作的数据"); return; } // 旧 :158 门 verbatim
    const unit = String(tddb.unit != null ? tddb.unit : tddb.sel.atb900);
    try {
      await api.proc(W + "PRC_工资名册导出保存",
        { atb930: unit, flag: "", atc931: tddb.atc931, atc932: tddb.atc932,
          atc937: String(tddb.atc937), isall: "1", aae011: api.store.oper.aae011 }); // 旧 :170-171 7 参 isall'1'
      const rows = await tddbCsvRows(false);
      api.csvDownload(tddbCsvE0(rows, "aae00a"), TDB8_COLS, TDB8_TITLES,
        (tddb.unitName || "") + tddb.atc931 + "工资名册.csv"); // 旧 :169 excelTitle=atb931+atc931+"工资名册"
      tddb.log = "导出全部完成: 落库=导出保存(isall1)·下载=CSV 重建(A55)";
    } catch (e) { tddb.log = "导出失败: " + e.message; }
  }
  // P17 doChoose「勾选导出名册」(旧 :311-354): 勾选保存 8 参(isall'1'·atc900 勾选串=源单绑定
  // 怪癖: proc IN(P_ATC900) 多值串→旧 ORA-01722→OTHERS→-1/新 invalid numeric→-1 报错同构
  // (实弹勘正·probe3-5 vs t3_fekeys·单值才落行)·下载面客户端过滤=行集同构)
  async function tddbExport() {
    if (!tddb.c90sel.length) { ElMessage.warning("无可导出数据!"); return; } // 旧 :314 verbatim
    const unit = String(tddb.unit != null ? tddb.unit : tddb.sel.atb900);
    const atc900s = tddb.c90sel.map(x => String(x.atc900)).join(","); // 旧 :317-321 串形
    try {
      await api.proc(W + "PRC_工资名册勾选保存",
        { atb930: unit, flag: "", atc931: tddb.atc931, atc932: tddb.atc932,
          atc937: String(tddb.atc937), isall: "1", aae011: api.store.oper.aae011, atc900: atc900s });
      const rows = await tddbCsvRows(true);
      api.csvDownload(tddbCsvE0(rows, "aae00a"), TDB8_COLS, TDB8_TITLES,
        (tddb.unitName || "") + tddb.atc931 + "工资名册.csv");
      tddb.log = "勾选导出完成: 落库=勾选保存·下载=CSV 重建(A55)";
    } catch (e) { tddb.log = "导出失败: " + e.message; }
  }

  // ── 主面数据导出两件(295 T3·I025 P19: tddb_cont.jsp:136 主网格 toolbar export=1) ──
  // 通道=unieap ExportManager→lemis 定制 rpc /ria_pojo.do?method=export→LemisGridExportMgr
  // CSV(GBK); 新: 服务端=/interaction/export-csv 全量(UTF-8 BOM 有意差异), 客户端=当前页。
  // 空数据门=lemis/rpc.js:767-773 文案逐字; 导出列=网格 7 列(与旧 tb90Store 网格同列面)。
  const TDDB_COLS = ["atb900", "atb903", "atb904", "atb905", "atb907", "atb90r", "aae100"];
  const EXPORT_EMPTY = "无可导出数据，请重新设置查询条件后再导出";
  function tddbExpServer() {
    if (!tddb.total) { ElMessage.warning(EXPORT_EMPTY); return; }
    // P12 根修随动: 导出通道同挂视图(旧 LemisGridExportMgr 导出网格 store=_L 同源;
    // 295 批 tb90Store 裸表=根修前旧接, 本批对齐)——列域仍 7 列(视图全含·missing 实拍仅
    // atc90g/aae002/aae003 不在视图=tc90 列与本网格无关)。
    const q = Object.assign({}, tddb.q);
    q.store = "v_ab01_tb90_tb93Store_L";
    q.__fx = JSON.stringify(TDDB_FX); // doQuery :71 固定三条件随导出(同网格查询面)
    api.exportCsv("REQ-tddb_cont-tb90Store-Q", q, TDDB_COLS, TDDB_COLS.map(c => WB.zh(c)));
  }
  function tddbExpClient() {
    if (!tddb.rows.length) { ElMessage.warning(EXPORT_EMPTY); return; }
    api.csvDownload(tddb.rows, TDDB_COLS, TDDB_COLS.map(c => WB.zh(c)));
  }

  // ── ⑤ 平均工资 (tdix) ──
  // 单299 池② I064 P4-P8 五件随批(旧 tdix_cont.js doQuery :22-47/resetForm :55-61 亲读):
  // P4 dbegin/dend 条件 2 件(:32-36)+P5 aac002/aac003 条件 2 件(:37-44)——旧直拼缺陷面
  //   (dend/aac002/aac003 值不加引号=ORA 面非参数化·04册 §13.4 反例在册)→新侧 eq 绑参
  //   (I064 P5 参数化红线); TC93_PJGZ dbegin/dend=NUMERIC(aac002/aac003=VARCHAR·xa-metadata
  //   实拍)→typedValue 分型绑定同构。无单元查询放行(旧 con=" " 基态·JSP 条件域无 required)。
  // P6 jsid_reset 重置(:55-61): 清条件+nzj 复位'0'+清单元(旧 atb930="")。
  // P7 aab004 单位名称列: 网格列补挂(TC93_PJGZ aab004 VARCHAR 在册)。
  // P8 非 leader zzz011 过滤(:13-18 QS setBindingVars): settleUnits 全量→tdixUnits 收敛
  //   (/wb/settle-units?zzz011=经办·视图 v_ab01_tb90_tb93 atb90r='3' 基查·A45 波1 端点)。
  // P3 查询键文案对齐: 刷新结果(P12 弱新增)→查询(jsid_query verbatim)承载条件查询。
  const tdix = reactive({ atb930: null, ksnyV: "", jsnyV: "", nzj: "0",
    q: { dbegin: "", dend: "", aac002: "", aac003: "" },
    rows: [], busy: false, log: "", page: 1, total: 0, pageSize: 10,
    sel: null, gz: { visible: false, busy: false, rows: [], q: {}, q0: {} } }); // sel=行选(#38 门2)·gz=工资明细弹窗
  const tdixUnits = ref([]);
  tdix.ksnyV = _now(); tdix.jsnyV = _now();
  async function tdixLoadUnits() { // I064 P8(↑)
    try {
      tdixUnits.value = api.isLeader() ? (await api.wb("/settle-units"))
        : (await api.wb("/settle-units?zzz011=" + encodeURIComponent(api.store.oper.aae011)));
    } catch (e) { tdixUnits.value = []; }
  }
  function tdixReset() { // I064 P6(↑)
    tdix.q = { dbegin: "", dend: "", aac002: "", aac003: "" };
    tdix.nzj = "0"; tdix.atb930 = null; tdix.rows = []; tdix.total = 0;
  }
  // ---- 单542 #38 工资明细弹窗(旧 tdix_cont.js doView :129-154+tdix_dialog.js 全文 35 行同构) ----
  // 九列 label=v_tc93_tc9aaStore.ds.js verbatim(ds 列序·atc9aab 空 label 列不入网格=申报);
  // store=v_tc93_tc9aaStore(REQ-9e803f44 同号直用·xa-metadata 9 列)。
  const TDIX_GZ_COLS = [["aae002", "工资年月"], ["aab004", "单位名称"], ["aac003", "姓名"],
    ["aac002", "身份证号码"], ["atc937", "工资次数"], ["atc93aa", "应发工资"],
    ["atc93c", "实发工资"], ["caa002", "公积金个人缴存"], ["lx", "工资来源"]];
  function tdixGzmx() {
    if (!tdix.atb930 || !tdix.q.dbegin || !tdix.q.dend) { ElMessage.warning("请校验必录项!"); return; }
    // 门1 verbatim 半角!(doView :130 form_1.validate()·r3 实拍 required 三域=jsid_atb931/jsid_begin/jsid_end)
    if (!tdix.sel) { ElMessage.warning("请选择一条人员信息！"); return; }
    // 门2 verbatim 全角!(doView :132 行选门)
    const q = { aac003: tdix.sel.aac003 || "", aac002: tdix.sel.aac002 || "",
      dbegin: tdix.q.dbegin, dend: tdix.q.dend }; // dialogData 四值 verbatim(doView :140-143)
    tdix.gz = { visible: true, busy: false, rows: [], q, q0: { ...q } };
    tdixGzmxQuery(); // 旧 page_init→doQuery 开窗即查(tdix_dialog.js :11); onComplete→queryTc93 死 quirk 不搬(申报)
  }
  async function tdixGzmxQuery() { // 旧 doQuery(:13-33): 条件 aae002 范围+aac003/aac002 等值·con 残缺引号 quirk 参数化申报(I064 P5 红线先例)
    tdix.gz.busy = true;
    try {
      const q = { store: "v_tc93_tc9aaStore", page: "1", pageSize: "200", sort: "atc900", order: "desc" }; // 旧 setOrder("atc900 desc") verbatim
      let i = 0;
      const add = (c, o, v) => { if (v) { q["__f" + i + "c"] = c; q["__f" + i + "o"] = o; q["__f" + i + "v"] = v; i++; } };
      add("aae002", "ge", tdix.gz.q.dbegin); add("aae002", "le", tdix.gz.q.dend);
      add("aac003", "eq", tdix.gz.q.aac003); add("aac002", "eq", tdix.gz.q.aac002);
      const r = await api.iquery("REQ-9e803f44e8564eff9b99ad414e333c6b", q);
      tdix.gz.rows = r.rows || [];
    } catch (e) { ElMessage.error(e.message); } finally { tdix.gz.busy = false; }
  }
  function tdixGzmxReset() { // 旧 doReset(tdix_dialog.js :35-38 form_1.reset+重绑): 条件复位打开时快照并重查
    tdix.gz.q = { ...tdix.gz.q0 };
    tdixGzmxQuery();
  }
  async function tdixRun(lb) {
    if (!tdix.atb930) { ElMessage.warning("先选结算单元"); return; }
    tdix.busy = true; tdix.log = "";
    try {
      const r = await api.proc(W + "PRC_按单位计算平均工资",
        { atb930: String(tdix.atb930), ksny: tdix.ksnyV, jsny: tdix.jsnyV,
          lb: String(lb), nzj: tdix.nzj, aae011: api.store.oper.aae011 });
      tdix.log = `平均工资计算完成(${lb === 1 ? "应发" : "实发"}): ` + JSON.stringify(r).slice(0, 100);
      tdixLoad(tdix.page);
    } catch (e) { tdix.log = "计算失败: " + e.message; }
    tdix.busy = false;
  }
  async function tdixLoad(page, size) {
    tdix.page = page || 1;
    tdix.pageSize = size || tdix.pageSize || 10;
    try {
      const r = await iquery("REQ-ea143cb5a32f48288ab1b6effc573f9c",
        Object.assign({ store: "tc93_pjgzStore_1",
          atb930: tdix.atb930 == null ? "" : String(tdix.atb930),
          page: String(tdix.page), pageSize: String(tdix.pageSize) }, tdix.q));
      tdix.rows = r.rows || []; tdix.total = r.totalCount || 0;
    } catch (e) { tdix.rows = []; }
  }

  // ── ⑥ 经济补偿金 (tddx) ──
  const tddx = reactive({ rows: [], busy: false, sel: null, form: {},
    atc900: "", atb930: null, atd049: "1", log: "", busy2: false, page: 1, total: 0, pageSize: 10,
    adding: false, qs: { open: false, q: "", busy: false, rows: [], sel: null } });
  const TD04COLS = ["atc900", "aac003", "aac002", "atd041", "atd045", "atd046", "atd042", "atd043", "atd044", "aae002"];
  // 315 批 T2: doSelectTc90(:307-:328) 回填 21 件中 TD04COLS 未含的 12 件(新增态表单展示域)
  const TDDX_BACKFILL = ["aab001", "aab004", "atb930", "atb931", "atb90y", "aac001", "aac004",
    "atc90b", "atc90i", "bbb001", "atd04a", "atd04b"];
  async function tddxLoad(page, size) {
    tddx.busy = true; tddx.page = page || 1;
    tddx.pageSize = size || tddx.pageSize || 10;
    try {
      // td04 无专页查询码: 通用 Q 码+显式 store 兜底(零新增后端)
      const r = await iquery("REQ-tddg_cont-Q", { store: "td04Store_no", page: String(tddx.page), pageSize: String(tddx.pageSize) });
      tddx.rows = r.rows || []; tddx.total = r.totalCount || 0;
    } catch (e) { tddx.rows = []; }
    tddx.busy = false;
  }
  function tddxExp() { // 单409w3(54): 旧 tddx_cont.jsp:274 toolbar export=1(lemis 定制 rpc export CSV)→新=面冻结 10 列(397 frozenPairs 在册)全量 CSV; 列集=当前面列(承载族 expServer 同语义)
    if (!tddx.total) return ElMessage.warning(EXPORT_EMPTY);
    return api.exportCsv("REQ-tddg_cont-Q", { store: "td04Store_no" }, TD04COLS, TD04COLS.map(c => WB.zh(c)));
  }
  function tddxPick(row) {
    tddx.sel = row; tddx.form = {};
    TD04COLS.forEach(c => { tddx.form[c] = row[c] != null ? String(row[c]) : ""; });
  }
  async function tddxSave() {
    // 315 批 T2 新增态支: 旧 doSave(:277-285)=isModifiedAndValidate(新增行 addRow 即 dirty 恒发)
    // →REQ-f779089b save→「保存成功!」。新=行 __state:'new' 显式(255 课 GRIDS 新增腿·无标记
    // 默认 modified 拒缺主键)→SEQ_TD04_ATD040 发号 atd040。atc900/aac001 NOT NULL 未覆盖时
    // 旧=服务端 Oracle 报错·新=前端拦(可用重建如实申报)
    if (tddx.adding) {
      if (!tddx.form.atc900 || !tddx.form.aac001) { ElMessage.error("请先检索选择合同带出派遣信息！"); return; }
      try {
        await api.interaction("REQ-f779089b55d84503869fe4a06ba7e77b",
          { rows: [Object.assign({}, tddx.form, { __state: "new" })], aae011: api.store.oper.aae011 });
        ElMessage.success("保存成功!");
        tddx.adding = false; tddxLoad(tddx.page);
      } catch (e) { ElMessage.error(e.message); }
      return;
    }
    if (!tddx.sel) { ElMessage.warning("先选行"); return; }
    try {
      const r = await api.interaction("REQ-f779089b55d84503869fe4a06ba7e77b",
        { rows: [Object.assign({}, tddx.sel, tddx.form)], aae011: api.store.oper.aae011 });
      ElMessage.success("已保存 (update 通道)");
      tddxLoad(tddx.page);
    } catch (e) { ElMessage.error("保存失败: " + e.message); }
  }
  async function tddxCalc() {
    if (!tddx.atc900 || !tddx.atb930) { ElMessage.warning("填合同号+选结算单元"); return; }
    tddx.busy2 = true; tddx.log = "";
    try {
      const r = await api.proc(W + "PRC_计算补偿金",
        { atc900: String(tddx.atc900), atb930: String(tddx.atb930), atd049: tddx.atd049 });
      tddx.log = "补偿金计算完成: " + JSON.stringify(r).slice(0, 160);
      ElMessage.success("计算完成");
      tddxLoad(tddx.page);
    } catch (e) { tddx.log = "计算失败: " + e.message; }
    tddx.busy2 = false;
  }

  // ── 315 批 T1/T2/T3 (I030 P14/P10/P11·旧 tddx_cont.js 勘A 实录 work/ddcp315/315_kanA_tddx_src.log) ──
  function tddxNow() { // 旧 lemis.util.getCurrentDBTime() 同形 yyyy-MM-dd HH:mm:ss
    const d = new Date(); const p = n => String(n).padStart(2, "0");
    return d.getFullYear() + "-" + p(d.getMonth() + 1) + "-" + p(d.getDate()) + " "
      + p(d.getHours()) + ":" + p(d.getMinutes()) + ":" + p(d.getSeconds());
  }
  // T1 确认=旧 doConfirm(:57-105) verbatim: 选中门「请至少选择一条信息！」(:59-61 else 支)→
  // confirm「确认后将不能更改，是否确认？」(:63-66)→七件 setItemValue(:70-:78 实锚: aae114='1'/
  // aae111=user.aae011/aae117=user.aae017/aae136=now/aae119=user.aae019/aae120=user.aae020/
  // aae122=user.aae022)→REQ-f779089b save(:80-:83)→「保存成功！」(:82 带叹号)→doQuery1() 刷新
  function tddxConfirm() {
    if (!tddx.sel) { ElMessage.error("请至少选择一条信息！"); return; }
    ElementPlus.ElMessageBox.confirm("确认后将不能更改，是否确认？", "提示", { type: "warning" }).then(async () => {
      const u = api.store.oper;
      const row = Object.assign({}, tddx.sel, {
        aae114: "1", aae111: u.aae011, aae117: u.aae017, aae136: tddxNow(),
        aae119: u.aae019, aae120: u.aae020, aae122: u.aae022, __state: "modified" });
      try {
        await api.interaction("REQ-f779089b55d84503869fe4a06ba7e77b", { rows: [row], aae011: u.aae011 });
        ElMessage.success("保存成功！"); tddxLoad(tddx.page);
      } catch (e) { ElMessage.error(e.message); }
    }).catch(() => {});
  }
  // T2 新增=旧 doAdd(:287-289)=resetForm(:417-430) verbatim 七默认: atc9p4='0' 未结算/
  // aae114='0' 未审核/atc93d='0' 个人所得税/atd049='1'/aae019/aae020=user/aae036=now+bind+
  // jsid_aac002 enable。旧选合同=QuickSearch tddx_tc90(QuickSearchConfig.xml :2994-:3001
  // FROM V_TC90_DZH 四字段 or like·jsp :48 popup meta 覆盖列=姓名/身份证/单位/结算单元)→
  // doSelectTc90(:291-:334) 调 PRC_计算补偿金 回填 20 件(含 atc900/aac001 过 TD04 NOT NULL
  // 族 atd040/atc900/aac001·注释 :313-:314 aac002/aac003 释义错位=旧注释 bug 照搬铁律8)。
  // 新=弹窗检索选合同(aac003 前缀 like 单字段=dabQSearch 303 批先例·REQ-tdhm_cont-Q+
  // v_tc90_dzh2Store 显式传=通路替换 P2 先例族·DZH2=DZH 超集五表联无 WHERE 过滤·registry
  // 无 DZH store)→选行回填+调 PRC 计算件(tddxCalc 同款 proc)
  function tddxAdd() {
    const u = api.store.oper;
    tddx.sel = null; tddx.adding = true;
    tddx.form = { atc9p4: "0", aae114: "0", atc93d: "0", atd049: "1",
      aae019: u.aae019 || "", aae020: u.aae020 || "", aae036: tddxNow() };
    TD04COLS.concat(TDDX_BACKFILL).forEach(c => { if (!(c in tddx.form)) tddx.form[c] = ""; });
    tddx.qs.open = true;
  }
  function tddxQsSearch() { // 旧 QS tddx_tc90 :2995 四字段 or like→新单字段 aac003 前缀(收敛申报)
    const v = (tddx.qs.q || "").trim(); if (!v) return;
    tddx.qs.busy = true;
    api.iquery("REQ-tdhm_cont-Q", { store: "v_tc90_dzh2Store", aac003__like: v, page: "1", pageSize: "20" })
      .then(r => { tddx.qs.rows = r.rows || []; if (!tddx.qs.rows.length) ElMessage.warning("未检索到合同"); })
      .catch(e => ElMessage.error(e.message)).finally(() => { tddx.qs.busy = false; });
  }
  function tddxQsPick() { // 旧 doSelectTc90(:291-:334) 选行回填 20 件 verbatim+PRC 计算件回填
    const row = tddx.qs.sel; if (!row) return;
    const F = ["atc900", "aab001", "aab004", "atb930", "atb931", "atb90y", "aac001", "aac002",
      "aac003", "aac004", "atc90b", "atc90i", "bbb001", "atd041", "atd04a", "atd045", "atd04b",
      "atd042", "atd043", "atd044"];
    F.forEach(c => { tddx.form[c] = row[c] != null ? String(row[c]) : ""; });
    tddx.atc900 = String(row.atc900 || ""); tddx.atb930 = row.atb930 != null ? String(row.atb930) : null;
    tddx.qs.open = false;
    // PRC 计算件(atb90y/12月收入/待通知金/平均月收入/补偿月数/合计/大写/工作年限)=旧 array[0..7]
    api.proc(W + "PRC_计算补偿金",
      { atc900: String(row.atc900), atb930: String(row.atb930), atd049: tddx.form.atd049 })
      .then(r => {
        tddx.log = "补偿金计算完成: " + JSON.stringify(r).slice(0, 160);
        const para = (r && (r.para || r.PARA || r.ret)) != null ? String(r.para || r.PARA || r.ret) : "";
        if (para) {
          const a = para.split("$");
          const calc = { atb90y: a[0], atd041: a[2], atd04a: a[3], atd045: a[4], atd04b: a[7],
            atd042: a[5], atd043: a[6], atd044: a[1] };
          Object.entries(calc).forEach(([k, v]) => { if (v != null && v !== "") tddx.form[k] = String(v); });
        }
      }).catch(e => { tddx.log = "补偿金计算失败: " + e.message; });
  }
  // T3 重置=旧 resetFormTab2(:222-237) verbatim: 条件 form 清(addRow({}) bind)+qs_atb931
  // enable+td04Store_no reset+grid setDataStore(null)=清网格不重查+aae036_b/e=now(:234-:235
  // 两日期条件回当前日=新侧无 aae036 区间条件域·299 P2 承载如实记不渲染)
  function tddxReset() {
    tddx.atc900 = ""; tddx.atb930 = null; tddx.atd049 = "1";
    tddx.rows = []; tddx.total = 0; tddx.sel = null;
    tddx.form = {}; tddx.adding = false;
  }

  // ── ⑦ 工资实发 (tddae, td/d/ae·281 批 I033-tddae 池④整页补面) ──
  // 旧蓝本 tddae_cont.js 374L+cont.jsp(148L): 主面 7 键全活(283 批 T4: 银行报盘 P5=8 分支
  // /wb/tddae-bank-export·旧端 FileDownLoadServlet2 恒死四证见探针 run13; 费用清单 P8=只读窗
  // R2 通道占位区候裁); 死条件三件(atc8m3 工资状态/aae136 确认可发放经办日期从/至 — 旧 JSP :63/:69/:75
  // div 无 jsid=doQuery 消费面死, 死件不继承不渲染); 网格 12 列(JSP :92-105)+form_2 ATC8G7
  // (JSP :125 默认当前 yyyyMM js:13)+多选 atc8m0 串拼通道(cont.js:317-319/:347-349 首行前导
  // 空格+尾逗号逐字对齐 — atc8m0 numeric, 旧端隐转容忍空白, 新端 ::numeric 同构)逐字对齐。
  // 查询=REQ-53084192008e4a22b86937ea404aa88c(cont.js:44 手工拼串)→新端 iquery 参数化
  // (store=tc8mStore_1 元数据在册零新增后端); 旧缺陷族 atc931 可清空时 and 开头坏串
  // (cont.js:36-38)=通道替换不复现(B10 先例有意差异登记勿修复); doCreate/doUpdate proName
  // 前导空格(cont.js:73/:230)→新端注册名无空格(框架 trim 兜底同构)。
  const tddae = reactive({ q: { atb930: null, atc931: _now(), atc937: "1" }, atc8g7: _now(),
    rows: [], sel: [], page: 1, total: 0, pageSize: 10 });
  const TDDAECOLS = ["atb931", "atc931", "atc8g7", "atc937", "bbb002", "atc8m1", "atc8m2",
    "isempty", "aaa031", "atc8m3", "aae119", "aae136"];
  const ATC8M3ZH = { "0": "待确认", "1": "确认可发放", "2": "已发放" }; // 02册 §14 状态链 :311
  async function tddaeLoad(page, size) {
    tddae.page = page || 1; tddae.pageSize = size || tddae.pageSize || 10;
    try {
      const r = await iquery("REQ-53084192008e4a22b86937ea404aa88c",
        { store: "tc8mStore_1", atc931: tddae.q.atc931, atc937: tddae.q.atc937,
          atb930: tddae.q.atb930, page: String(tddae.page), pageSize: String(tddae.pageSize) });
      tddae.rows = r.rows || []; tddae.total = r.totalCount || 0;
    } catch (e) { tddae.rows = []; ElMessage.error("查询失败: " + e.message); }
  }
  function tddaeReset() { // resetForm(旧 :53-63; store 错位怪癖不复刻=新端单店无脱钩面)
    tddae.q = { atb930: null, atc931: _now(), atc937: "1" };
    tddae.atc8g7 = _now(); tddae.sel = [];
  }
  async function tddaeCreate() { // doCreate(旧 :64-93, proName 前导空格 :73→注册名 trim 同构)
    if (!tddae.q.atb930) { ElMessage.warning("请校验必录项!"); return; }
    try {
      await api.proc("PKG_费用结算.PRC_生成可结算单元",
        { aae002: tddae.q.atc931, atb930: String(tddae.q.atb930), atc937: tddae.q.atc937,
          atc8g7: tddae.atc8g7, aae011: api.store.oper.aae011 });
      ElMessage.success("生成成功！");
      tddaeLoad(tddae.page);
    } catch (e) { ElMessage.error(e.message); }
  }
  async function tddaeUpdate() { // doUpdate(旧 :216-250, form_2 门 :221-224)
    if (!tddae.q.atb930) { ElMessage.warning("请校验必录项!"); return; }
    if (!tddae.atc8g7) { ElMessage.warning("请填写工资发放年月!"); return; }
    try {
      await api.proc("PKG_费用结算.PRC_更新工资发放年月",
        { aae002: tddae.q.atc931, atb930: String(tddae.q.atb930), atc937: tddae.q.atc937,
          atc8g7: tddae.atc8g7, aae011: api.store.oper.aae011 });
      ElMessage.success("更新成功！");
      tddaeLoad(tddae.page);
    } catch (e) { ElMessage.error(e.message); }
  }
  async function tddaeProc(flag) { // doCom/doCancel(旧 :313-343/:344-374) atc8m0 串拼同形
    if (!tddae.sel.length) { ElMessage.warning("请至少选择一条数据!"); return; }
    const prmTkey = " " + tddae.sel.map(r => r.atc8m0).join(",") + ","; // 首行前导空格+尾逗号逐字
    try {
      await api.proc("PKG_财务.PRC_工资提交_批量", { prmTkey, prmFlag: flag,
        aae011: api.store.oper.aae011 });
      ElMessage.success("操作成功！");
      tddaeLoad(tddae.page);
    } catch (e) { ElMessage.error(e.message); }
  }

  function onMountedAll() {
    const q = new URLSearchParams(location.search);
    const sub0 = q.get("sub");
    if (sub0 && ["check", "tddb", "tddg", "tddx", "tddae", "tdix"].includes(sub0)) tab.tab = sub0; // ?tab=salary&sub=tddg 深链接(单391: 无效 sub 落默认 check=389 同病守卫·面集=模板六 el-tab-pane name)
    loadSettleBase();
    tddbLoadCodes(); // I025 P11 码表(失败回落空数组=下拉降级)
    tdixLoadUnits(); // I064 P8 非 leader zzz011 收敛单元源
  }
  const tab = reactive({ tab: "check" });

  WB.pages.salary = {
    template: `
    <div class="page">
      <el-tabs v-model="tab.tab">
      <el-tab-pane name="check" label="工资核对">
        <el-steps :active="step" simple style="margin-bottom:14px">
          <el-step title="① 编制 TC93" :description="salary.tc930 ? 'atc930=' + salary.tc930 : ''"/>
          <el-step title="② 核对" :description="salary.batchDone ? 'ace10a=3' : ''"/>
          <el-step title="③ 提交" :description="salary.atc93p ? 'atc93p=' + salary.atc93p : ''"/>
        </el-steps>
        <el-form inline label-width="110px">
          <el-form-item label="年月">
            <el-date-picker v-model="salary.ym" type="month" value-format="YYYYMM" style="width:120px"/></el-form-item>
          <el-form-item label="本次工资总额">
            <el-input-number v-model="salary.atc93aa" :min="0" :precision="2" :controls="false" style="width:130px"/></el-form-item>
        </el-form>
        <wb-dsf-tip menu="人才派遣管理›派遣费用管理›派遣单位月费用结算" page="td/d/d tddd_cont" area="单位派遣协议信息列表" btn="网格导出"
          note="东软: tddd_cont.jsp:117 grid_1 v_ab01_tb90_tb93Store_L 12 列+:134 toolbar export=1(lemis 定制 rpc /ria_pojo.do?method=export→LemisGridExportMgr CSV; btn_export 导出应发花名册 :136 已另行接线=jexp)→新: /interaction/export-csv 12 列同款全量 CSV(旧主面查询区→工资核对一键流承载=53 md 形态改铸·条件域工作流化未随迁→全量导出有意差异申报·GBK→UTF-8 BOM)">
          <el-button size="small" type="success" @click="checkExp">网格导出</el-button>
        </wb-dsf-tip>
        <wb-contract-pick @pick="onPick"/>
        <template v-if="salary.contract">
          <el-descriptions :column="4" border size="small" style="margin:10px 0">
            <el-descriptions-item label="合同号">{{ salary.contract.atc900 }}</el-descriptions-item>
            <el-descriptions-item label="姓名">{{ salary.contract.aac003 }}</el-descriptions-item>
            <el-descriptions-item label="结算单元">{{ salary.contract.atb930 }}</el-descriptions-item>
            <el-descriptions-item label="单位">{{ salary.contract.aab004 }}</el-descriptions-item>
          </el-descriptions>
          <wb-dsf-tip menu="工资(薪酬)" page="td/d/g 工资核对(工资次第信息)" area="导入核对批次 TC93_BP1"
            btn="核对/提交(PKG_IMP.CHECK_TC93)" note="一键编制 TC93 当月行→核对→提交; 含三金额比对/最低工资 80% 门槛">
            <el-button type="primary" :loading="salary.busy" @click="run">一键: 编制 → 核对 → 提交</el-button>
          </wb-dsf-tip>
        </template>
        <pre class="log" v-if="salary.log">{{ salary.log }}</pre>
        <template v-if="batchRows.length">
          <h4>核对批次明细 (tc93_bp1)</h4>
          <el-table :data="batchRows" size="small" border>
            <el-table-column prop="aac003" label="姓名" width="100"/>
            <el-table-column prop="atc93aa" label="本次工资总额" width="120"/>
            <el-table-column label="核对" width="80">
              <template #default="{ row }">
                <el-tag :type="api.batchType(row.ace10a)" size="small">{{ api.batchLabel(row.ace10a) }}</el-tag>
              </template>
            </el-table-column>
            <el-table-column prop="ace10b" label="原因" min-width="220" show-overflow-tooltip/>
          </el-table>
        </template>
        <div class="kv">核对逻辑: 找同键 TC93 比对工资总额/年终奖/经济补偿金; 提交判 AA99 最低工资 80% 门槛</div>

        <h4>费用结算确认 / 取消（东软 td/d/d 8b · 按结算单元+费用年月+次第整批落账）</h4>
        <el-form inline label-width="110px">
          <el-form-item label="结算单元">
            <el-select v-model="stl.atb930" filterable placeholder="选结算单元" style="width:240px">
              <el-option v-for="s in settleUnits" :key="s.atb930" :value="s.atb930" :label="s.atb930 + ' ' + s.atb931"/>
            </el-select></el-form-item>
          <el-form-item label="费用年月">
            <el-date-picker v-model="stl.atc931" type="month" value-format="YYYYMM" style="width:120px"/></el-form-item>
          <el-form-item label="工资年月">
            <el-date-picker v-model="stl.atc932" type="month" value-format="YYYYMM" style="width:120px"/></el-form-item>
          <el-form-item label="次第">
            <el-input-number v-model="stl.atc937" :min="1" :max="9" :controls="false" style="width:70px"/></el-form-item>
          <el-form-item>
            <wb-dsf-tip menu="工资(薪酬)" page="td/d/d 费用结算确认" area="结算工作流" btn="结算(月费用结算)"
              note="PKG_费用结算.PRC_费用结算 — 旧弹窗 doConfirm 活跃键(tddd_dialog_compute.js:419): TB93/AB01 门+已确认门+空单元造行+费率重算+联动侧写(桥单144 改接)">
              <el-button type="primary" :loading="stl.busy" @click="settleRun(false)">结算确认</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="工资(薪酬)" page="td/d/d 费用结算确认" area="结算工作流" btn="撤销结算"
              note="PKG_费用结算.PRC_撤销结算 — 旧弹窗 doDel(tddd_dialog_compute.js:232): 已确认门+个人清欠门, 过则物理删目标月 TC93 行(桥单144 改接)">
              <el-button type="warning" plain :loading="stl.busy" @click="settleRun(true)">取消结算</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="工资(薪酬)" page="td/d/d 费用结算确认(弹窗)" area="结算工作流" btn="费用清单"
              note="旧弹窗 btn_view1(tddd_dialog_compute.js:24 connect/:75-134 doView1): 双门(atc93p 未通关拒+未选行拒)→tddd_dialog 费用清单窗(iframe 报表 bdeb761c+三键 确认/撤销/说明维护)(283 批 P12)">
              <el-button type="primary" plain @click="feelistOpen('tddd', null)">费用清单</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="工资(薪酬)" page="td/d/d 费用结算确认(弹窗)" area="结算工作流" btn="保险补缴明细"
              note="doView5(tddd_dialog_compute.js:346-359)→tddd_dialog_view3 只读窗: v_ac10_tc90Store REQ-a21339fb 同号直用·aae001=费用月+atb930 过滤·atc900 desc(I028 P18·单299)">
              <el-button plain @click="vwOpen('v3')">保险补缴明细</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="工资(薪酬)" page="td/d/d 费用结算确认(弹窗)" area="结算工作流" btn="扣税明细"
              note="doView6(tddd_dialog_compute.js:360-373)→tddd_dialog_view4 只读窗: tc93Store_view4_grid REQ-0f4468ee 同号直用·atb930 过滤·aae002>=当年01 预置(I028 P19·单299)">
              <el-button plain @click="vwOpen('v4')">扣税明细</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算" page="td/d/d tddd_cont(弹窗)" area="月费用结算" btn="结算工作窗"
              note="旧 tddd 主面 btn_confirm「月费用结算」(tddd_cont.js:22/:207-259)开 tddd_dialog_compute「工资社保结算」窗——单301 T3 窗面补挂(P6/P7/P8/P10/P11/P16/P17+P20·I028); stl 区直调键维持(P3 合并形态并存)">
              <el-button type="primary" plain @click="swOpen">结算工作窗</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算" page="td/d/d tddd_cont" area="月费用结算" btn="导出应发花名册"
              note="旧 btn_export「导出应发花名册」(tddd_cont.jsp:136)→doExcelNew(:292-328 逐字): 门「没有可操作的数据」(无叹号 verbatim)+月文案族「请正确输入工资所属年月信息，例如201101！」→PRC_工资名册导出保存 7 参 isall='0'(:303)→6 列行集(:312 hql TC93⋈TC90)→文件名 atb931+atc931+「名册」(:316)·列头=模板前 6 列(tddd_export_hmc.xls xlrd 实读)(53 册 fix A·409 子波2 补键·xls→CSV 收敛申报)">
              <el-button type="primary" plain @click="jexp">导出应发花名册</el-button>
            </wb-dsf-tip>
          </el-form-item>
        </el-form>
        <pre class="log" v-if="stl.log">{{ stl.log }}</pre>
        <div class="kv">核对提交只置 atc93p='0'(已核对), 结算确认才置 atc93g='1'(已结算落账+折子扣款)</div>

        <!-- ②a' 结算工作窗 (单301 T3·I028 P6/P7/P8/P10/P11/P16/P17+P20·旧 tddd_dialog_compute) -->
        <el-dialog v-model="sw.dlg" title="工资社保结算" width="1400px" top="2vh">
          <el-form inline size="small" label-width="110px" @submit.prevent>
            <el-form-item label="结算单元名称"><el-input v-model="sw.form.atb931" disabled style="width:160px"/></el-form-item>
            <el-form-item label="单位名称"><el-input v-model="sw.form.aab004" disabled style="width:180px"/></el-form-item>
            <el-form-item label="单位编号"><el-input v-model="sw.form.aab00a" disabled style="width:120px"/></el-form-item>
            <el-form-item label="协议类别"><el-input v-model="sw.form.atb904" disabled style="width:90px"/></el-form-item>
            <el-form-item label="协议签订日期"><el-input :model-value="swShow('atb905')" disabled style="width:110px"/></el-form-item>
            <el-form-item label="协议开始日期"><el-input :model-value="swShow('atb906')" disabled style="width:110px"/></el-form-item>
            <el-form-item label="协议终止日期"><el-input v-model="sw.form.atb907" disabled style="width:110px"/></el-form-item>
            <el-form-item label="是否提前开票"><el-input v-model="sw.form.atb934" disabled style="width:90px"/></el-form-item>
            <el-form-item label="开票类别"><el-input v-model="sw.form.atb935" disabled style="width:90px"/></el-form-item>
            <el-form-item label="结算方式"><el-input v-model="sw.form.atb90ad" disabled style="width:90px"/></el-form-item>
            <el-form-item label="是否代发工资"><el-input v-model="sw.form.atb90y" disabled style="width:90px"/></el-form-item>
            <el-form-item label="代发情况"><el-input v-model="sw.form.atb90aa" disabled style="width:90px"/></el-form-item>
            <el-form-item label="工资发放日"><el-input v-model="sw.form.atb90ab" disabled style="width:90px"/></el-form-item>
            <el-form-item label="公民身份号码"><el-input v-model="sw.q.aac002" style="width:150px" @keyup.enter="swLoad(1)"/></el-form-item>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算(弹窗)" page="td/d/d tddd_dialog_compute" area="结算单元信息" btn="查询"
              note="旧 btn_query(tddd_dialog_compute.js:29 connect/:515-543 queryTc93): jsid_aac002 行过滤(空省略)+atb930/atc931/atc937 固定·aae00b asc; 合计条三键【不含】aac002(queryTc93 :535-537)→/wb/settle-sums 绑参端点(旧 getValueByHql 直拼 hql 同语义)">
              <el-button type="primary" :loading="sw.busy" @click="swLoad(1)">查询</el-button>
            </wb-dsf-tip>
            <span style="font-size:11px;color:#909399">单元信息码表转译不复刻(299 先例族)·显示原始值</span>
          </el-form>
          <div style="margin:2px 0 6px;font-weight:600;font-size:13px">工资社保公积金结算信息(本次结算中会包含社保报减和公积金报减失败的人员，本月仍需结算社保和公积金费用)</div>
          <div style="margin-bottom:8px">
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算(弹窗)" page="td/d/d tddd_dialog_compute" area="工资社保结算信息" btn="提取上月工资"
              note="旧 jsid_getsygz(tddd_dialog_compute.js:31 connect/:546-569 doGet): PKG_费用结算.PRC_提取上月工资 4参(atb930/atc931/atc937/aae011)→「提取成功！」(I028 P6·单301)">
              <el-button type="primary" :loading="sw.busy" @click="swGet">提取上月工资</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算(弹窗)" page="td/d/d tddd_dialog_compute" area="工资社保结算信息" btn="工资信息导入"
              note="旧 jsid_import doImport(tddd_dialog_compute.js:309-325)→tddd_dialog_imp 导入弹窗——新端 P9 ③合并已裁决=tddg 页签 /import/sys tc95_bp 通道承接(08册 row17), 弹窗面不另做">
              <el-button disabled>工资信息导入</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算(弹窗)" page="td/d/d tddd_dialog_compute" area="工资社保结算信息" btn="保存"
              note="旧 btn_save(tddd_dialog_compute.js:28 connect/:256-269 doSave): 选行门「无可操作数据！」→REQ-3e6d4df5 save 整行 UPDATE TC93→「保存成功！」; 网格可编辑列 atc93ad/atc93x(旧 rowEdit singleClickEdit→新常驻输入件=形制差异申报); ⭐单301 run2 实弹定谳: 该 REQ 候选序首 store=v_ab01_tb90_tb93Store(视图), 缺省解析=UPDATE 视图 PG 拒→已显式传 store=tc93Store_grid(旧面 getDS().save() 自带网格 ds 身份, 全站普查仅此一处中招)(I028 P10·单301)">
              <el-button type="primary" :loading="sw.busy" @click="swSave">保存</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算(弹窗)" page="td/d/d tddd_dialog_compute" area="工资社保结算信息" btn="备注"
              note="旧 btn_bz doView2(tddd_dialog_compute.js:38 connect/:304-317)→tddd_dialog_bz「月费用结算备注信息」窗: TC93_BZ 备注表 增/改/删(tc93_bzStore rowSetName=TC93_BZ 独立表 pk=id 亲读·单301 自勘勘正原误记 TC93 备注列; REQ-ebb32353 查+REQ-87d607c7 存)(I028 P16·单301)">
              <el-button @click="sw.bz.dlg = true; bzLoad()">备注</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算(弹窗)" page="td/d/d tddd_dialog_compute" area="工资社保结算信息" btn="保险补差明细"
              note="旧 jsid_bxmx doView4(tddd_dialog_compute.js:40 connect/:332-345)→tddd_dialog_view2「保险补差明细」窗: tc07Store REQ-6fc94fb9 查+PRC_批量不予补退 ×3+REQ-9c9aa523 存(I028 P17·单301)">
              <el-button @click="sw.v2.dlg = true; v2Load(1)">保险补差明细</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算(弹窗)" page="td/d/d tddd_dialog_compute" area="工资社保结算信息" btn="保险补缴明细"
              note="旧 jsid_bxbjmx doView5→tddd_dialog_view3 只读窗(I028 P18·单299 已实施)=vwOpen('v3') 同件承接">
              <el-button plain @click="vwOpen('v3')">保险补缴明细</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算(弹窗)" page="td/d/d tddd_dialog_compute" area="工资社保结算信息" btn="扣税明细"
              note="旧 jsid_ksmx doView6→tddd_dialog_view4 只读窗(I028 P19·单299 已实施)=vwOpen('v4') 同件承接; 保险差异说明键旧侧 js:36 display='none' 隐藏(P21 ⑥死面结案)不渲染">
              <el-button plain @click="vwOpen('v4')">扣税明细</el-button>
            </wb-dsf-tip>
            <el-checkbox v-model="sw.ts" style="margin-left:10px">时刻列</el-checkbox><!-- 单475 批2 最小开关(固定栅无面板·会话级) -->
          </div>
          <el-table :data="sw.rows" size="small" border :height="tH(380)" v-loading="sw.busy"
            highlight-current-row @current-change="r => sw.sel = r ? [r] : []">
            <el-table-column v-for="(c, i) in SW_COLS" :key="i" :prop="c" :min-width="c === 'atc93ad' || c === 'atc93x' ? 120 : 100">
              <template #header>
                <div style="line-height:1.15;padding:1px 0">
                  <div>{{ SW_LABELS[c] || zh(c) }}</div>
                  <div v-if="(SW_LABELS[c] || zh(c)) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                </div>
              </template>
              <template #default="{ row }">
                <el-input v-if="c === 'atc93ad' || c === 'atc93x'" v-model="row[c]" size="small" style="width:110px"/>
                <span v-else>{{ row[c] }}</span>
              </template>
            </el-table-column>
            <!-- 单475 批2 可选时刻列: 行源=iquery tc93Store_grid 全行(tc93 aae036 1237274/1237299·aae236 1189970/1237299·ISO T 串)·固定栅最小开关形 -->
            <el-table-column v-if="sw.ts" prop="aae036__ts" min-width="150" show-overflow-tooltip :label="zh('aae036__ts')" :formatter="tsFmt"/>
            <el-table-column v-if="sw.ts" prop="aae236__ts" min-width="150" show-overflow-tooltip :label="zh('aae236__ts')" :formatter="tsFmt"/>
          </el-table>
          <wb-pager :page="sw.page" :page-size="sw.pageSize" :total="sw.total" @change="(p, s) => swLoad(p, s)"/>
          <div style="text-align:center;color:#409eff;font-size:13px">本次转款合计：{{ sw.sum.bf }};本次实发工资总额：{{ sw.sum.z1 }}</div>
          <template #footer>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算(弹窗)" page="td/d/d tddd_dialog_compute" area="底部键区" btn="提交结算清单"
              note="旧 jsid_submit doSubmit(tddd_dialog_compute.js:34 connect/:179-204): PRC_生成费用清单 6参 第4参=atc931·lb='1'→「提交成功！」(I028 P7·单301)">
              <el-button type="primary" :loading="sw.busy" @click="swFee('1')">提交结算清单</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算(弹窗)" page="td/d/d tddd_dialog_compute" area="底部键区" btn="撤销结算清单"
              note="旧 btn_cancle doCancle(tddd_dialog_compute.js:39 connect/:206-231): 同 proc lb='2'→「撤销成功！」(I028 P8·单301)">
              <el-button type="warning" plain :loading="sw.busy" @click="swFee('2')">撤销结算清单</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算(弹窗)" page="td/d/d tddd_dialog_compute" area="底部键区" btn="删除费用结算"
              note="旧 btn_delete doDel(tddd_dialog_compute.js:42 connect/:232-249): PRC_撤销结算 4参→「删除成功！」=I028 P5 已由 stl 区「取消结算」settleRun(true) 承接, 窗内键=同函数复用(桥单144 改接)">
              <el-button type="warning" plain :loading="stl.busy" @click="settleRun(true)">删除费用结算</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算(弹窗)" page="td/d/d tddd_dialog_compute" area="底部键区" btn="结算"
              note="旧 btn_confirm doConfirm(tddd_dialog_compute.js:18 connect/:419): PRC_费用结算 5参→「结算成功！」=I028 P4 已由 stl 区「结算确认」settleRun(false) 承接, 窗内键=同函数复用">
              <el-button type="primary" :loading="stl.busy" @click="settleRun(false)">结算</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算(弹窗)" page="td/d/d tddd_dialog_compute" area="底部键区" btn="结算信息修改"
              note="旧 btn_view doView(tddd_dialog_compute.js:19 connect/:56-74): 单选门「请选择一条工资结算信息！」→tddd_dialog_view5「工资详细信息」窗(I028 P11·单301)">
              <el-button plain @click="swView">结算信息修改</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算(弹窗)" page="td/d/d tddd_dialog_compute" area="底部键区" btn="费用清单"
              note="旧 btn_view1 doView1(tddd_dialog_compute.js:24 connect/:75-134)=I028 P12 已由 stl 区费用清单 feelistOpen 承接(283 批), 窗内键=同函数复用">
              <el-button plain @click="feelistOpen('tddd', null)">费用清单</el-button>
            </wb-dsf-tip>
            <el-button @click="sw.dlg = false">关 闭</el-button>
          </template>
        </el-dialog>

        <!-- ②a'-1 工资详细信息窗 (I028 P11·旧 tddd_dialog_view5: 64 可编辑+9 只读 form) -->
        <el-dialog v-model="sw.v5.dlg" title="工资详细信息" width="1180px" top="3vh">
          <el-form inline size="small" label-width="130px" @submit.prevent>
            <el-form-item v-for="(f, i) in V5_FIELDS" :key="f.k + i" :label="f.l">
              <el-input v-model="sw.v5.row[f.k]" :disabled="!!f.ro" style="width:130px"/>
            </el-form-item>
          </el-form>
          <template #footer>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算(弹窗)" page="td/d/d tddd_dialog_view5" area="工资详细信息" btn="保存"
              note="旧 btn_save(view5.js:7 connect/:21-47 doSave): 无修改「数据没有修改！」→REQ-c952dec9 save→PKG_费用结算.PRC_单笔重新结算[atc930]→「提交成功！」(I028 P11·单301)">
              <el-button type="primary" :loading="sw.v5.busy" @click="v5Save">保存</el-button>
            </wb-dsf-tip>
            <el-button @click="sw.v5.dlg = false">关 闭</el-button>
          </template>
        </el-dialog>

        <!-- ②a'-2 月费用结算备注信息窗 (I028 P16·旧 tddd_dialog_bz: atc931+aae013 2 列) -->
        <el-dialog v-model="sw.bz.dlg" title="月费用结算备注信息" width="1100px" top="6vh">
          <div style="margin-bottom:8px">
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算(弹窗)" page="td/d/d tddd_dialog_bz" area="备注信息" btn="新增"
              note="旧 btn_add(bz.js:8 connect/:34-50 doAdd): 修改态门「请先保存再新增!」→addRow{atc931,atb930,atc937,aae100:'1'}(I028 P16·单301)">
              <el-button type="primary" @click="bzAdd">新增</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算(弹窗)" page="td/d/d tddd_dialog_bz" area="备注信息" btn="保存"
              note="旧 btn_save(bz.js:9 connect/:51-63): REQ-87d607c7 save(增/改)→「保存成功」(I028 P16·单301)">
              <el-button type="primary" :loading="sw.bz.busy" @click="bzSave">保存</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算(弹窗)" page="td/d/d tddd_dialog_bz" area="备注信息" btn="删除"
              note="旧 btn_del(bz.js:10 connect/:64-80 doDel): 单选门「请先选择一条信息!」+confirm「是否确定删除该项目？」→deleteSelectedRows+save=物理 DELETE TC93_BZ 行(旧系统忠实行为·铁律8 改造清单候选申报)(I028 P16·单301)">
              <el-button type="danger" plain :loading="sw.bz.busy" @click="bzDel">删除</el-button>
            </wb-dsf-tip>
          </div>
          <el-table :data="sw.bz.rows" size="small" border :height="tH(300)" v-loading="sw.bz.busy"
            highlight-current-row @current-change="r => sw.bz.sel = r ? [r] : []">
            <el-table-column prop="atc931" label="工资所属年月" width="140"/>
            <el-table-column min-width="700">
              <template #header><div>备注<div style="font-size:11px;color:#909399;font-weight:400">aae013</div></div></template>
              <template #default="{ row }"><el-input v-model="row.aae013" size="small"/></template>
            </el-table-column>
          </el-table>
          <template #footer><el-button @click="sw.bz.dlg = false">关 闭</el-button></template>
        </el-dialog>

        <!-- ②a'-3 保险补差明细窗 (I028 P17·旧 tddd_dialog_view2: tc07Store 21 列+五键) -->
        <el-dialog v-model="sw.v2.dlg" title="保险补差明细" width="1300px" top="3vh">
          <el-form inline size="small" @submit.prevent>
            <el-form-item label="姓名"><el-input v-model="sw.v2.q.aac003" style="width:110px"/></el-form-item>
            <el-form-item label="公民身份号码"><el-input v-model="sw.v2.q.aac002" style="width:150px"/></el-form-item>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算(弹窗)" page="td/d/d tddd_dialog_view2" area="保险补差明细" btn="查询"
              note="旧 btn_query(view2.js:8 connect/:18-25 doQuery): REQ-6fc94fb9·aae002=atc931+atb930 固定+form_1 条件·atc900 desc(I028 P17·单301)">
              <el-button type="primary" :loading="sw.v2.busy" @click="v2Load(1)">查询</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算(弹窗)" page="td/d/d tddd_dialog_view2" area="保险补差明细" btn="重置"
              note="旧 btn_reset(view2.js:9 connect/:27-31 doReset): form reset+网格清空不重查(照抄)">
              <el-button @click="v2Reset">重置</el-button>
            </wb-dsf-tip>
            <el-button @click="sw.v2.dlg = false">关闭</el-button>
          </el-form>
          <el-table :data="sw.v2.rows" size="small" border :height="tH(360)" v-loading="sw.v2.busy"
            @selection-change="r => sw.v2.sel = r">
            <el-table-column type="selection" width="36"/>
            <el-table-column v-for="c in V2_COLS" :key="c" :prop="c" min-width="90">
              <template #header>
                <div style="line-height:1.15;padding:1px 0">
                  <div>{{ zh(c) }}</div>
                  <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                </div>
              </template>
            </el-table-column>
          </el-table>
          <wb-pager :page="sw.v2.page" :page-size="sw.v2.pageSize" :total="sw.v2.total" @change="(p, s) => v2Load(p, s)"/>
          <div style="margin-top:8px">
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算(弹窗)" page="td/d/d tddd_dialog_view2" area="保险补差明细" btn="批量不予补退"
              note="旧 btn_plbt(view2.js:10 connect/:33-48 doPlbt): PRC_批量不予补退[atb930,atc931,'1']→「提交成功！」(I028 P17·单301)">
              <el-button type="primary" :loading="sw.v2.busy" @click="v2Flag('1')">批量不予补退</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算(弹窗)" page="td/d/d tddd_dialog_view2" area="保险补差明细" btn="批量回退"
              note="旧 btn_plht(view2.js:11 connect/:50-65 doPlht): 同 proc flag='2'→「撤销成功！」(I028 P17·单301)">
              <el-button type="warning" plain :loading="sw.v2.busy" @click="v2Flag('2')">批量回退</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算(弹窗)" page="td/d/d tddd_dialog_view2" area="保险补差明细" btn="删除手工补退信息"
              note="旧 btn_del(view2.js:12 connect/:67-82 doDel): 同 proc flag='3'→「删除成功！」(I028 P17·单301)">
              <el-button type="danger" plain :loading="sw.v2.busy" @click="v2Flag('3')">删除手工补退信息</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算(弹窗)" page="td/d/d tddd_dialog_view2" area="保险补差明细" btn="确认"
              note="旧 btn_confirm(view2.js:14 connect/:84-99 doConfirm): 选行门「请至少选择一条数据!」→atc07z='9' REQ-9c9aa523 save→「保存成功!」(I028 P17·单301)">
              <el-button type="success" :loading="sw.v2.busy" @click="v2Set('9', '保存成功!')">确认</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›月费用结算(弹窗)" page="td/d/d tddd_dialog_view2" area="保险补差明细" btn="回退"
              note="旧 btn_back(view2.js:15 connect/:101-116 doBack): atc07z='0' 同 REQ save→「撤销成功!」(I028 P17·单301)">
              <el-button plain :loading="sw.v2.busy" @click="v2Set('0', '撤销成功!')">回退</el-button>
            </wb-dsf-tip>
          </div>
        </el-dialog>

        <!-- ②b 费用清单窗 (283 批 T2/T3·旧 tddd_dialog: iframe 报表 bdeb761c + 三键) -->
        <el-dialog v-model="fl.dlg" :title="fl.side === 'tddd' ? '费用清单' : '费用清单(只读)'" width="960px" top="4vh">
          <div style="margin-bottom:8px;color:#909399;font-size:12px">
            单元 {{ fl.unit }} · 费用年月 {{ fl.atc931 }} · 次第 {{ fl.atc937 }} · 结算月 {{ fl.aae002 }}
            <span v-if="fl.side === 'tddd'">(写面三键)</span><span v-else>(tddae 只读·旧 tddae_dialog 无三键)</span>
          </div>
          <!-- 287 批接线(286 验收裁定① R2=M22 正选): 候裁占位区转 /wb/report-pilot/static 实挂 iframe
               (参数原样传·M15 保留样例不进生产·旧 Report-ResultAction 通道随旧端退役注记留档);
               aab004_1 面呈报注记维持=M22 不含参数面板(已申报分歧①⑨) -->
          <div style="border:1px solid #dcdfe6;padding:8px;background:#fafafa">
            <div style="font-size:12px;color:#909399;margin-bottom:4px">报表通道(R2 已裁 M22 静态复刻·287 批接线): <code>{{ feelistChannel() }}</code></div>
            <div style="font-size:12px;color:#909399;margin-bottom:4px">reportId=bdeb761c-8e76-42c0-801f-53fa79b0fcac(旧通道映射登记参数·新端=该定义转译件) · 旧 Report-ResultAction 通道随旧端退役(M15 样例 /wb/report-pilot/proxy 保留作对照不进生产)</div>
            <div style="font-size:12px;color:#909399" v-if="fl.side === 'tddd'">aab004_1=(1,2) 旧参数面板面呈报注记维持: M22 不含参数面板(已申报分歧①⑨·旧 tddd_dialog.js :111)</div>
            <iframe data-wb="feelist-frame" :src="feelistChannel()" style="width:100%;height:560px;border:1px solid #ebeef5;background:#fff"
                    title="费用清单报表(bdeb761c·M22 静态复刻)"></iframe>
          </div>
          <template #footer>
            <template v-if="fl.side === 'tddd'">
              <wb-dsf-tip menu="工资(薪酬)" page="td/d/d 费用清单(弹窗)" area="费用清单窗" btn="费用清单确认"
                note="旧 jsid_comfirm(tddd_dialog.js:44/:64-100 doConfirm): confirm 文案「确认后将不能再变更结算数据,是否继续?」→PRC_生成费用清单 lb='1'(第4参=atc931): TC93 六件套 aae214='1'+TB96 头+atc937='1' 联动 tc05/td04/ac10/tc07+个人清欠 tb97/tb9a">
                <el-button type="primary" :loading="fl.busy" @click="feelistConfirm">费用清单确认</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="工资(薪酬)" page="td/d/d 费用清单(弹窗)" area="费用清单窗" btn="撤销确认"
                note="旧 jsid_cancle(tddd_dialog.js:40/:35-62 doCancle): 前端双门 aae314 过月拒+TC8V 冲减拒→PRC_生成费用清单 lb='2'(第4参=aae002): tb96 无行拒/tb98 垫付拒/tb9a 清欠拒→DELETE tb96+TC93 回'0'+联动复位">
                <el-button type="warning" plain :loading="fl.busy" @click="feelistCancel">撤销确认</el-button>
              </wb-dsf-tip>
            </template>
            <wb-dsf-tip menu="工资(薪酬)" page="td/d/d 费用清单(弹窗)" area="费用清单窗" btn="费用清单说明维护"
              note="旧 id_qd(tddd_dialog.js:51/:24-34 doQdwh)→tddd_dialog_sm「维护费用清单说明」窗: 双页签 通用配置(AA04 type='1')+单位个性化(type='2' 选单元当月行·无则补空形)">
              <el-button @click="smOpen">费用清单说明维护</el-button>
            </wb-dsf-tip>
            <el-button @click="fl.dlg = false">关 闭</el-button>
          </template>
        </el-dialog>

        <!-- ②c' 只读明细双窗 (单299 池② I028 P18/P19·旧 tddd_dialog_view3/view4 纯只读) -->
        <el-dialog v-model="vw.dlg" :title="vw.kind === 'v3' ? '保险补缴明细' : '扣税明细'" width="1080px" top="4vh">
          <el-form inline size="small" @submit.prevent>
            <el-form-item label="姓名"><el-input v-model="vw.q.aac003" style="width:110px"/></el-form-item>
            <el-form-item label="身份证号码"><el-input v-model="vw.q.aac002" style="width:150px"/></el-form-item>
            <el-form-item v-if="vw.kind === 'v4'" label="工资发放年月(起)">
              <el-date-picker v-model="vw.q.aae002" type="month" value-format="YYYYMM" style="width:110px"/></el-form-item>
            <wb-dsf-tip menu="工资(薪酬)" page="td/d/d 费用结算确认(弹窗)" area="只读明细窗" btn="查询"
              :note="vw.kind === 'v3' ? 'view3 doQuery(tddd_dialog_view3.js:17-23): REQ-a21339fb·aae001/atb930 固定+条件 eq 绑参·atc900 desc' : 'view4 doQuery(tddd_dialog_view4.js:24-30): REQ-0f4468ee·atb930 固定+aae002>= 预置当年01·复合序→单列 aae002 desc 形制差异申报'">
              <el-button type="primary" :loading="vw.busy" @click="vwLoad(1)">查询</el-button>
            </wb-dsf-tip>
            <el-button @click="vwReset">重置</el-button>
            <el-button @click="vw.dlg=false">关闭</el-button>
          </el-form>
          <el-table :data="vw.rows" size="small" border :height="tH(380)" v-loading="vw.busy">
            <el-table-column v-for="c in (vw.kind === 'v3' ? V3_COLS : V4_COLS)" :key="c" :prop="c" min-width="88">
              <template #header>
                <div style="line-height:1.15;padding:1px 0">
                  <div>{{ zh(c) }}</div>
                  <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                </div>
              </template>
            </el-table-column>
          </el-table>
          <wb-pager :page="vw.page" :page-size="vw.pageSize" :total="vw.total" @change="(p, s) => vwLoad(p, s)"/>
        </el-dialog>
        <!-- ②c 维护费用清单说明窗 (283 批 P15·旧 tddd_dialog_sm.jsp+sm.js: 双页签 AA04 写面) -->
        <el-dialog v-model="flSm.dlg" title="维护费用清单说明" width="640px">
          <el-tabs v-model="flSm.tab">
            <el-tab-pane label="通用配置" name="common">
              <el-form label-width="110px" size="small" @submit.prevent>
                <el-form-item label="清单说明一"><el-input v-model="flSm.common.aaa041" style="width:70px"/></el-form-item>
                <el-form-item label="清单说明二"><el-input v-model="flSm.common.aaa042" style="width:70px"/></el-form-item>
                <el-form-item>
                  <el-button type="primary" @click="smSaveCommon">保 存</el-button>
                </el-form-item>
              </el-form>
            </el-tab-pane>
            <el-tab-pane label="单位个性化" name="unit">
              <el-form inline size="small">
                <el-form-item label="结算单元">
                  <el-select v-model="flSm.unit" filterable value-key="atb930" placeholder="选结算单元" style="width:220px" @change="smPickUnit">
                    <el-option v-for="s in settleUnits" :key="s.atb930" :value="s" :label="s.atb930 + ' ' + s.atb931"/>
                  </el-select></el-form-item>
              </el-form>
              <el-form v-if="flSm.unit" label-width="110px" size="small" @submit.prevent>
                <el-form-item label="费用年月"><el-input v-model="flSm.urow.aae001" style="width:90px" disabled/></el-form-item>
                <el-form-item label="清单说明一"><el-input v-model="flSm.urow.aaa041" style="width:70px"/></el-form-item>
                <el-form-item label="清单说明二"><el-input v-model="flSm.urow.aaa042" style="width:70px"/></el-form-item>
                <el-form-item>
                  <el-button type="primary" @click="smSaveUnit">保 存</el-button>
                </el-form-item>
              </el-form>
            </el-tab-pane>
          </el-tabs>
        </el-dialog>
      </el-tab-pane>

      <el-tab-pane name="tddg" label="导入工资审核">
        <el-form inline size="small">
          <el-form-item required label="结算单元">
            <el-select v-model="tddg.atb930" filterable placeholder="选结算单元" style="width:220px">
              <el-option v-for="s in settleUnits" :key="s.atb930" :value="s.atb930" :label="s.atb930 + ' ' + s.atb931"/>
            </el-select></el-form-item>
          <el-form-item label="费用年月">
            <el-date-picker v-model="tddg.aae002" type="month" value-format="YYYYMM" style="width:110px"/></el-form-item>
          <!-- 批7 码表接线: tddg 次第旧 FilteringSelect(tddg_cont.jsp:155 lemis_codelist_atc937
               亲读)→el-select 码表 options 忠实修复(el-input-number 1-9 系承载形变撤) -->
          <el-form-item label="次第"><el-select v-model="tddg.atc937" style="width:110px">
            <el-option v-for="o in SALARY_OPTS.ATC937" :key="o.v" :label="o.v+'-'+o.zh" :value="o.v"/>
          </el-select></el-form-item>
          <el-form-item><input type="file" @change="e=>{tddg.file=e.target.files[0]||null}"/></el-form-item>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›导入工资信息审核" page="td/d/g tddg_cont" area="工资信息导入" btn="导入"
            note="Excel→/import/sys tc95_bp 批次(seq_tc95_id); 表头行 aac003='姓名' 判别面">
            <el-button @click="tddgTemplate">下载模板</el-button>
            <el-button :loading="tddg.busy" @click="tddgUpload">导入 Excel</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›导入工资信息审核" page="td/d/g tddg_cont" area="工资信息导入" btn="提交"
            note="PKG_工资发放.PRC_工资导入提交(ace100+atb930+aae002+atc937); 重复导入 DUP 门面在过程内">
            <el-button type="primary" :loading="tddg.busy" @click="tddgCommit">提交(工资导入提交)</el-button>
          </wb-dsf-tip>
        </el-form>
        <pre class="log" v-if="tddg.log">{{ tddg.log }}</pre>
        <!-- 单409w3(52): 批次行面=旧 tddg_cont 失败数据/成功数据双页签 tc93_bp1Store_no/ok(jsp:171/:190)承载归口→tc95_bp 引擎批次(过程异名已申报族·ace10a 校验态折叠双页签语义) -->
        <template v-if="tddg.bpRows.length">
          <h4>导入批次行 (tc95_bp·批次 {{ tddg.ace }})</h4>
          <el-table :data="tddg.bpRows" size="small" border max-height="300">
            <el-table-column prop="aac003" label="姓名" width="110"/>
            <el-table-column prop="aac002" label="公民身份证号" width="170"/>
            <el-table-column label="校验" width="90">
              <template #default="{ row }">
                <el-tag :type="api.batchType(row.ace10a)" size="small">{{ api.batchLabel(row.ace10a) }}</el-tag>
              </template>
            </el-table-column>
            <el-table-column prop="ace10b" label="原因" min-width="220" show-overflow-tooltip/>
          </el-table>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›导入工资信息审核" page="td/d/g tddg_cont" area="失败数据" btn="网格导出"
            note="东软: tddg_cont.jsp:185 toolbar export=1(失败数据 tab tc93_bp1Store_no·成功数据 :190 同族; lemis 定制 rpc /ria_pojo.do?method=export→LemisGridExportMgr CSV)→新: tc95_bp 批次行客户端 CSV 同四列(过程异名已申报族·xls→CSV 收敛)">
            <el-button size="small" type="success" @click="tddgBpExp">网格导出</el-button>
          </wb-dsf-tip>
        </template>
        <wb-cols-panel v-if="!legacyOn()" :k="'salary|tddg#0'" :all="tsAll('salary|tddg#0', TDDG_COLS)" :def="TDDG_COLS"></wb-cols-panel>
        <el-table v-if="!legSwap('salary|tddg', 0)" :data="tddg.rows" size="small" border :height="tH(400)" @selection-change="r=>tddg.sel=r">
          <el-table-column type="selection" width="36"/>
          <!-- 批7 码表接线: 列注置列外(批1 注释课)·共享 v-for 成员门=非注册列 varr 零变 -->
          <el-table-column v-for="c in ['atc930','aac003','atc931','atc937','atc93aa','atc93k','atc93p','atc93g']" :key="c" :prop="c" min-width="90" :formatter="fmtCol">
              <template #header>
                <div style="line-height:1.15;padding:1px 0">
                  <div>{{ zh(c) }}</div>
                  <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                </div>
              </template>
            </el-table-column>
        <!-- 单475 可选时刻列: tc93 aae036/aae236 第二显示槽候选(默认隐藏勾选即显·原列截纯刀零触碰) -->
        <el-table-column v-for="c in tsCols('salary|tddg#0', TDDG_COLS)" :key="c" :prop="c" min-width="150" :label="zh(c)" :formatter="tsFmt"/>
        </el-table>
        <wb-legacy-table v-if="legSwap('salary|tddg', 0)" :face="'salary|tddg'" :ti="0" :rows="tddg.rows" :height="tH(400)"></wb-legacy-table>
        <wb-pager :page="tddg.page" :page-size="tddg.pageSize" :total="tddg.total" @change="(p, s) => tddgLoad(p, s)"/>
        <el-form inline size="small" style="margin-top:6px">
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›导入工资信息维护" page="td/d/c tddc_dialog_import" area="已导入工资(grid_1 工具栏)" btn="删除已导入工资"
            note="东软 jsid_del→tddc_dialog_import.jsp:167 →doDel(tddc_dialog_import.js:442 confirm「是否确定删除已导入的工资信息？」)→tddc_tddcAjax flag=1(tddcAjax.java:34-35 UPDATE tc93 18 列清+atc93p='0'+tc94.atc941 清·清列置未导入非物理删); 新承载=官方册 51 :52 通路替换归 tddg 审核台→/wb/tddc/del 同 SQL(atc932≡atc931 月冗余列 tddc_cont.js:85 等义)">
            <el-button size="small" type="warning" plain @click="tddgDel('1')">删除已导入工资</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›导入工资信息维护" page="td/d/c tddc_dialog_import" area="已导入工资(grid_1 工具栏)" btn="删除工资总额为0信息"
            note="东软 jsid_del_tc93→tddc_dialog_import.jsp:169 →doDelTc93(:130-160 confirm「是否确定删除工资总额为0的工资信息？」)→flag=2(tddcAjax.java:37-38 DELETE tc94/tc93 atc93aa=0 or null 门·物理删=铁律8 挂账)">
            <el-button size="small" type="danger" plain @click="tddgDel('2')">删除工资总额为0信息</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›导入工资信息维护" page="td/d/c tddc_dialog_import" area="已导入工资(grid_1 工具栏)" btn="删除(工资&amp;险金)"
            note="东软 jsid_del_1→tddc_dialog_import.jsp:166 →doDelTc93Selected(:58-100 行单选门「请选择一条工资数据!」:126+计费区间门 TC90.aae003 空或&gt;=当前月「仍在计费区间内,不能删除!」:91/:94 半角逗号 verbatim·门移后端同判式=承载形变申报)→flag=3(tddcAjax.java:40-43 DELETE tc94/tc93 按 atc930+atc937='1' 时 DELETE ac10 当月·物理删挂账)">
            <el-button size="small" type="danger" plain @click="tddgDel('3')">删除(工资&amp;险金)</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›导入工资信息审核" page="td/d/g tddg_dialog_tc93List" area="工资信息" btn="审核通过"
            note="jsid_pass: doPass(:248-266) — AA99 80% 硬门(基线 round(aaa992*0.8,2) 文件头 :4; :263-266「工资总额不能小于最低工资的80%！」verbatim)+年终奖查重(:36-40)+PRC_TC93_PASS 全 7 参 operAae(409 子波2 随修补齐·原 3 参面=考据不足)">
            <el-button type="success" @click="tddgPass">审核通过</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›导入工资信息审核" page="td/d/g tddg_dialog_tc93List" area="工资信息" btn="审核通过(不校验最低工资限制)"
            note="jsid_pass_1: doPass1(:27-71) — js 层年终奖一年一度查重(:36-40)+PRC_TC93_PASS 全 7 参·无 80% 门(旧有意行为, 271 补键); atc937=='1' 显(旧 :19-23)">
            <el-button v-if="String(tddg.atc937)==='1'" type="success" plain @click="tddgPass1">审核通过(不校验最低工资限制)</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›导入工资信息审核" page="td/d/g tddg_dialog_tc93List" area="工资信息" btn="全部通过"
            note="jsid_all: doAllPass(:91-175 逐字) — 空门「无可操作数据！」(:169-171 verbatim)+AA99 基线(:4)+年终奖查重(:141-148)+80% 计数>0 confirm「工资总额小于最低工资标准80%的人员将被跳过，确认审核通过？」(:110-135)+跳过谓词=tddgAjax.java :59-86 服务端循环同构→「审核通过保存成功！」(409 子波2 补键)">
            <el-button type="success" plain @click="tddgAllPass">全部通过</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›导入工资信息审核" page="td/d/g tddg_cont(弹窗)" area="工资信息" btn="细项调整"
            note="jsid_mod 死腿复活(旧 tddg_cont.js :8 连接注释死+页无键·候认①): 弹 tddg_dialog_salarydetail「细项工资维护」700×500(:303-313) 8 组 tc94(应发/扣款/补发/免税/年终奖/事假/病假/经济补偿金·展示序=旧 jsp 页签序)→saveWithOther(:158) 8 支→写回 atc933-936/93k/93l/93m/93y+str1-8(:329-340 verbatim·REQ-tddg_cont-U)→「保存成功」(:355 verbatim 无叹号)">
            <el-button type="warning" plain @click="xmOpen">细项调整</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›导入工资信息审核" page="td/d/c tddc_dialog_import(弹窗)" area="工资信息" btn="细项工资维护"
            note="旧 tddc_dialog_import.js doModify(:293-390 逐字) dc 链落位(51 册 fix A 通路替换归口·候认②): 弹 tddc_dialog_salarydetail「细项工资维护」12 组(jbgz+tc94 aaa901 1-11)→写回 11 组 sum 归零+atc93p='1'+atc93aa=(str12+yf-kk-sj-bj+bcj+sh+fhdw+grjn+ms+bf+nzj).toFixed(2)(:358-373 公式逐项)→REQ-tddc_dialog_import-tc94Store-Save tc93Store_tmp→「保存成功」">
            <el-button type="warning" plain @click="xmdOpen">细项工资维护</el-button>
          </wb-dsf-tip>
          <el-button @click="tddgLoad()">刷新工资行</el-button>
        </el-form>
        <pre class="log" v-if="tddg.passLog">{{ tddg.passLog }}</pre>

        <!-- 单409 子波2 H①: 细项调整弹窗(旧 tddg_dialog_salarydetail 8 组·写回 tddg_cont :300-360) -->
        <el-dialog v-model="xm.open" title="细项工资维护" width="860px" top="5vh" destroy-on-close>
          <div style="margin-bottom:6px;color:#909399;font-size:12px">工资名册: {{ xm.aac003 }} (atc930={{ xm.atc930 }}) — 8 组细项(旧 jsp 页签序)</div>
          <el-tabs v-model="xm.cur">
            <el-tab-pane v-for="g in XM_TABS" :key="g.k" :name="g.k" :label="g.t">
              <el-table :data="xm.groups[g.k]" size="small" border max-height="320">
                <el-table-column prop="aaa902" label="工资项目" min-width="160"/>
                <el-table-column label="金额" width="200">
                  <template #default="{ row }">
                    <el-input-number :model-value="row.atc941" :controls="false" style="width:180px"
                      @change="v => { row.atc941 = v; row.__edit = true; xm.dirty = true; }"/>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>
          </el-tabs>
          <template #footer>
            <el-button type="primary" :loading="xm.busy" @click="xmSave">保存</el-button>
            <el-button @click="xmClose">关闭</el-button>
          </template>
        </el-dialog>

        <!-- 单409 子波2 H②: 细项工资维护 dc 链弹窗(旧 tddc_dialog_salarydetail 12 组·写回 :317-382 公式) -->
        <el-dialog v-model="xmd.open" title="细项工资维护" width="860px" top="5vh" destroy-on-close>
          <div style="margin-bottom:6px;color:#909399;font-size:12px">工资名册: {{ xmd.aac003 }} (atc930={{ xmd.atc930 }}) — 基本工资+11 组细项</div>
          <el-tabs v-model="xmd.cur">
            <el-tab-pane name="jbgz" label="基本工资">
              <el-form inline style="margin-top:8px" @submit.prevent>
                <el-form-item label="基本工资(atc93x)">
                  <el-input-number v-model="xmd.atc93x" :controls="false" style="width:180px"
                    @change="() => { xmd.dirty = true; }"/>
                </el-form-item>
              </el-form>
            </el-tab-pane>
            <el-tab-pane v-for="g in XMD_TABS" :key="g.k" :name="g.k" :label="g.t">
              <el-table :data="xmd.groups[g.k]" size="small" border max-height="320">
                <el-table-column prop="aaa902" label="工资项目" min-width="160"/>
                <el-table-column label="金额" width="200">
                  <template #default="{ row }">
                    <el-input-number :model-value="row.atc941" :controls="false" style="width:180px"
                      @change="v => { row.atc941 = v; row.__edit = true; xmd.dirty = true; }"/>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>
          </el-tabs>
          <template #footer>
            <el-button type="primary" :loading="xmd.busy" @click="xmdSave">保存</el-button>
            <el-button @click="xmdClose">关闭</el-button>
          </template>
        </el-dialog>
      </el-tab-pane>

      <el-tab-pane name="tddb" label="导出工资名册">
        <el-form inline size="small" @submit.prevent>
          <!-- I025 P11: form_1 十条件(旧 tddb_cont.jsp :42-102 label verbatim; 码表 5+1 类下拉
               =AAB020/ATB904/ATB90Y/ATB90AA/ATB90T/AAB00E) -->
          <el-form-item label="单位名称"><el-input v-model="tddb.q.aab004__like" style="width:140px"/></el-form-item>
          <el-form-item label="单位编号"><el-input v-model="tddb.q.aab00a" style="width:110px"/></el-form-item>
          <el-form-item label="统一社会信用代码"><el-input v-model="tddb.q.aab998" style="width:150px"/></el-form-item>
          <el-form-item label="经济类型">
            <el-select v-model="tddb.q.aab020" clearable filterable style="width:130px">
              <el-option v-for="o in tddbCodes.aab020" :key="o.v" :value="o.v" :label="o.l"/>
            </el-select></el-form-item>
          <el-form-item label="协议类别">
            <el-select v-model="tddb.q.atb904" clearable filterable style="width:130px">
              <el-option v-for="o in tddbCodes.atb904" :key="o.v" :value="o.v" :label="o.l"/>
            </el-select></el-form-item>
          <el-form-item label="是否代发工资">
            <el-select v-model="tddb.q.atb90y" clearable filterable style="width:120px">
              <el-option v-for="o in tddbCodes.atb90y" :key="o.v" :value="o.v" :label="o.l"/>
            </el-select></el-form-item>
          <el-form-item label="代发情况">
            <el-select v-model="tddb.q.atb90aa" clearable filterable style="width:140px">
              <el-option v-for="o in tddbCodes.atb90aa" :key="o.v" :value="o.v" :label="o.l"/>
            </el-select></el-form-item>
          <el-form-item label="协议类型">
            <el-select v-model="tddb.q.atb90t" clearable filterable style="width:120px">
              <el-option v-for="o in tddbCodes.atb90t" :key="o.v" :value="o.v" :label="o.l"/>
            </el-select></el-form-item>
          <el-form-item label="结算单元名称"><el-input v-model="tddb.q.atb931" style="width:140px"/></el-form-item>
          <el-form-item label="组别">
            <el-select v-model="tddb.q.aab00e" clearable filterable style="width:110px">
              <el-option v-for="o in tddbCodes.aab00e" :key="o.v" :value="o.v" :label="o.l"/>
            </el-select></el-form-item>
          <!-- I025 P14(303): 主面三件=旧 tddb_cont.jsp :158-:173(form_atc931 可编/form_atc932
               readonly 只由 doConfirm setValue 同步/form_atc937 codelist 下拉 1-5=门5 判 5 为上限;
               旧 lemis_codelist_atc937 码表下拉→新硬枚举 1-5 如实注记) -->
          <el-form-item required label="工资所属年月"><el-date-picker v-model="tddb.atc931" type="month" value-format="YYYYMM" style="width:110px"/></el-form-item>
          <el-form-item label="社保所属年月"><el-input :model-value="tddb.atc932" disabled style="width:110px"/></el-form-item>
          <el-form-item required label="工资发放次数">
            <el-select v-model="tddb.atc937" style="width:80px">
              <el-option v-for="nn in 5" :key="nn" :value="String(nn)" :label="String(nn)"/>
            </el-select></el-form-item>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›导出应发工资名册" page="td/d/b tddb_cont" area="查询条件" btn="查询"
            note="GET REQ-tddb_cont-tb90Store-Q (tb90)">
            <el-button type="primary" :loading="tddb.busy" @click="tddbLoad()">查询</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›导出应发工资名册" page="td/d/b tddb_cont" area="查询条件" btn="重置"
            note="旧 btn_reset(tddb_cont.jsp:114): doReset(tddb_cont.js:90-94)=form_1.reset 十字段+store reset+grid_1 重挂置空→新: 十条件清+网格清+回页1+选行清(年月/次数 form_2 域不动=旧同款)">
            <el-button @click="tddbReset">重置</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›导出应发工资名册" page="td/d/b tddb_cont" area="主网格" btn="导出"
            note="东软: 主网格[导出]工具栏(tddb_cont.jsp:136 export=1), 下拉两件 客户端/服务端导出→lemis 定制 rpc→LemisGridExportMgr CSV; 新: 服务端=/interaction/export-csv 全量 CSV(UTF-8 BOM 有意差异), 客户端=当前页 Blob; 文件名 verbatim export.csv">
            <el-dropdown split-button size="small" type="success" style="margin-left:8px"
              @click="tddbExpServer" @command="c => c === 'c' ? tddbExpClient() : tddbExpServer()">
              导出
              <template #dropdown>
                <el-dropdown-menu>
                  <el-dropdown-item command="s">服务端导出(全量)</el-dropdown-item>
                  <el-dropdown-item command="c">客户端导出(当前页)</el-dropdown-item>
                </el-dropdown-menu>
              </template>
            </el-dropdown>
          </wb-dsf-tip>
        </el-form>
                          <wb-cols-panel v-if="!legacyOn()" :k="'salary|tddb' + '#0'" :all="['atb900','atb903','atb904','atb905','atb907','atb90r','aae100']"></wb-cols-panel>
<el-table v-if="!legSwap('salary|tddb', 0)" :data="tddb.rows" size="small" border :height="tH(340)" highlight-current-row @current-change="r=>{tddb.sel=r; tddbCheckSel(r);}">
          <!-- I025 P13: 行点击带出(旧 doCheckSelect onAfterSelect :30-31)·视图行自带 atb90aa/atb90ae(P12) -->
          <el-table-column v-for="c in colShow('salary|tddb' + '#0', ['atb900','atb903','atb904','atb905','atb907','atb90r','aae100'])" :key="c" :class-name="'tddb'" :prop="c" min-width="90" :formatter="fmtCol">
              <template #header>
                <div style="line-height:1.15;padding:1px 0">
                  <div>{{ zh(c) }}</div>
                  <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                </div>
              </template>
            </el-table-column>
        </el-table>                  
                  <wb-legacy-table v-if="legSwap('salary|tddb', 0)" :face="'salary|tddb'" :ti="0" :rows="tddb.rows" :height="tH(340)"></wb-legacy-table>

        <wb-pager :page="tddb.page" :page-size="tddb.pageSize" :total="tddb.total" @change="(p, s) => tddbLoad(p, s)"/>
        <el-button style="margin-top:6px" :disabled="!tddb.sel" @click="tddbDlg">工资名册</el-button>
        <pre class="log" v-if="tddb.log">{{ tddb.log }}</pre>
        <!-- I025 P20(303 批·弱件附件级): 弹窗三件=①动态标题(旧 tddb_dialog_export.js :73
             setTitle verbatim·开窗时刻快照) ②结算单元信息只读带出区 13 字段(旧 jsid_form_tb93
             jsp:44-:124 desc verbatim·bind row0 :43-47·码表转译列显示原值=296 先例族) ③foot
             提示行(旧 jsp :164 verbatim·尾分号半角实文)。弹窗内三时间件=既有形变保留(改值影响
             导出键=既有行为); 带出区行=开窗反查行快照(tddb.unitRow)。 -->
        <el-dialog :title="tddb.dlgTitle" v-model="tddb.dlg" width="960px">
          <div v-if="tddb.unitRow" style="display:grid;grid-template-columns:repeat(3,1fr);gap:2px 16px;margin-bottom:8px;font-size:12px">
            <div v-for="c in TDDB13_COLS" :key="c"><span style="color:#909399">{{ zh(c) }}:</span> {{ TDDB13_DATE_COLS.includes(c) ? (tddb.unitRow[c] ? String(tddb.unitRow[c]).slice(0, 10) : "") : (tddb.unitRow[c] == null ? "" : tddb.unitRow[c]) }}</div>
          </div>
          <el-form inline size="small" @submit.prevent>
            <el-form-item label="工资年月">
              <el-date-picker v-model="tddb.atc931" type="month" value-format="YYYYMM" style="width:110px"/></el-form-item>
            <el-form-item label="结算年月">
              <el-date-picker v-model="tddb.atc932" type="month" value-format="YYYYMM" style="width:110px"/></el-form-item>
            <el-form-item label="次第"><el-input-number v-model="tddb.atc937" :min="1" :max="9" :controls="false" style="width:60px"/></el-form-item>
            <!-- I025 P18: jsid_quick 快查(三列 contains·QS configId=tc90)+jsid_all 显示全部
                 (旧=重查条件串; 新=清快查即回条件全量=doShowAll :370 同义); 网格=客户端谓词过滤 -->
            <el-form-item label="快查(姓名/身份证/用人单位)">
              <el-input v-model="tddb.qs" clearable style="width:180px"/></el-form-item>
            <el-form-item>
              <el-button @click="tddb.qs=''">显示全部</el-button>
            </el-form-item>
          </el-form>
          <el-table :data="tddbC90View" size="small" border max-height="240" @selection-change="r=>tddb.c90sel=r">
            <el-table-column type="selection" width="36"/>
            <el-table-column v-for="c in ['atc900','aac003','aac002','atc905','atb90r']" :key="c" :prop="c" :label="zh(c)" min-width="90" :formatter="fmtCol"/>
          </el-table>
          <div class="kv" style="margin-top:4px">提示：如果发上个月的工资，则虽合同已终止，但仍需结算上个月的工资;</div> <!-- 旧 tddb_dialog_export.jsp :164 foot verbatim(尾分号半角实文) -->
          <div style="margin-top:6px">
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›导出应发工资名册" page="td/d/b tddb_dialog_export" area="导出生成工资名册" btn="导出工资名册(btn_excel_new)"
              note="doExcelNew :80-153: PRC_修改工资细项模板 FLAG 门→PRC_工资名册导出保存(isall'0')→PRC_生成工资名头→下载(specialExport2 恒死→CSV 重建)">
              <el-button type="primary" @click="tddbExportNew">导出工资名册</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›导出应发工资名册" page="td/d/b tddb_dialog_export" area="导出生成工资名册" btn="导出全部工资名册(btn_excel)"
              note="doExcel :157-190: PRC_工资名册导出保存(isall'1' 全量)→下载(specialExport2 恒死→CSV 重建)">
              <el-button type="warning" @click="tddbExportAll">导出全部工资名册</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›导出应发工资名册" page="td/d/b tddb_dialog_export" area="导出生成工资名册" btn="勾选导出名册(id_choose)"
              note="doChoose :311-354: PRC_工资名册勾选保存 8 参(isall'1'·atc900 勾选串=源单绑定怪癖)→下载(specialExport2 恒死→CSV 重建)">
              <el-button @click="tddbExport">勾选导出名册</el-button>
            </wb-dsf-tip>
            <el-button @click="tddb.dlg=false">关闭</el-button>
          </div>
        </el-dialog>
      </el-tab-pane>

      <el-tab-pane name="tdix" label="平均工资">
        <el-form inline size="small" @submit.prevent>
          <el-form-item label="结算单元">
            <el-select v-model="tdix.atb930" filterable placeholder="选结算单元" style="width:220px">
              <el-option v-for="s in tdixUnits" :key="s.atb930" :value="s.atb930" :label="s.atb930 + ' ' + s.atb931"/>
            </el-select></el-form-item>
          <el-form-item label="开始年月"><el-date-picker v-model="tdix.ksnyV" type="month" value-format="YYYYMM" style="width:110px"/></el-form-item>
          <el-form-item label="结束年月"><el-date-picker v-model="tdix.jsnyV" type="month" value-format="YYYYMM" style="width:110px"/></el-form-item>
          <el-form-item label="含年终奖"><el-select v-model="tdix.nzj" style="width:80px">
            <el-option value="0" label="0 不含"/><el-option value="1" label="1 含"/></el-select></el-form-item>
          <!-- I064 P4/P5: 查询条件 4 件(dbegin/dend/aac002/aac003·旧 sqlopera='=' eq·绑参) -->
          <el-form-item label="计费开始月"><el-date-picker v-model="tdix.q.dbegin" type="month" value-format="YYYYMM" style="width:110px"/></el-form-item>
          <el-form-item label="计费结束月"><el-date-picker v-model="tdix.q.dend" type="month" value-format="YYYYMM" style="width:110px"/></el-form-item>
          <el-form-item label="身份证号"><el-input v-model="tdix.q.aac002" style="width:150px"/></el-form-item>
          <el-form-item label="姓名"><el-input v-model="tdix.q.aac003" style="width:100px"/></el-form-item>
          <wb-dsf-tip menu="人才派遣管理›事项管理›平均工资（按结算单元）" page="td/i/x tdix_cont" area="查询结果" btn="按应发工资"
            note="PKG_工资发放.PRC_按单位计算平均工资(lb=1) → tc93_pjgz; bc62 后端 e2e 12700/4=3175 已绿">
            <el-button type="primary" :loading="tdix.busy" @click="tdixRun(1)">按应发工资</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›事项管理›平均工资（按结算单元）" page="td/i/x tdix_cont" area="查询结果" btn="按实发工资"
            note="PKG_工资发放.PRC_按单位计算平均工资(lb=2) → tc93_pjgz">
            <el-button type="primary" plain :loading="tdix.busy" @click="tdixRun(2)">按实发工资</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›事项管理›平均工资（按结算单元）" page="td/i/x tdix_cont" area="查询条件" btn="查询"
            note="jsid_query→doQuery(:22-47): REQ-ea143cb5 同号直用·条件 dbegin/dend/aac002/aac003(+atb930) eq 绑参(旧直拼缺陷面参数化=I064 P5 红线)">
            <el-button type="primary" plain @click="tdixLoad()">查询</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›事项管理›平均工资（按结算单元）" page="td/i/x tdix_cont" area="查询条件" btn="重置"
            note="jsid_reset→resetForm(:55-61): 清条件+nzj 复位'0'+清单元">
            <el-button @click="tdixReset">重置</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›事项管理›平均工资（按结算单元）" page="td/i/x tdix_cont" area="查询结果" btn="工资明细"
            note="doView(:129-154): 门1 validate「请校验必录项!」(半角!:130·required 三域 atb931/begin/end r3 实拍)+门2 行选「请选择一条人员信息！」(全角!:132)→DialogUtil tdix_dialog.jsp 1200×550 dialogData 四值→page_init 即查 REQ-9e803f44(setOrder atc900 desc verbatim); 新: EP dialog 同参+打开即查同形">
            <el-button type="primary" plain @click="tdixGzmx">工资明细</el-button>
          </wb-dsf-tip>
        </el-form>
        <pre class="log" v-if="tdix.log">{{ tdix.log }}</pre>
                          <wb-cols-panel v-if="!legacyOn()" :k="'salary|tdix' + '#0'" :all="['aab004','aac003','aac002','dbegin','dend','pjgz','gzze','gzys']"></wb-cols-panel>
<el-table v-if="!legSwap('salary|tdix', 0)" :data="tdix.rows" size="small" border :height="tH(340)"
            highlight-current-row @current-change="r => tdix.sel = r">
          <!-- I064 P7: aab004 单位名称列补挂(TC93_PJGZ 在册) -->
          <el-table-column v-for="c in colShow('salary|tdix' + '#0', ['aab004','aac003','aac002','dbegin','dend','pjgz','gzze','gzys'])" :key="c" :prop="c" min-width="90">
              <template #header>
                <div style="line-height:1.15;padding:1px 0">
                  <div>{{ zh(c) }}</div>
                  <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                </div>
              </template>
            </el-table-column>
        </el-table>                  
                  <wb-legacy-table v-if="legSwap('salary|tdix', 0)" :face="'salary|tdix'" :ti="0" :rows="tdix.rows" :height="tH(340)"></wb-legacy-table>

        <wb-pager :page="tdix.page" :page-size="tdix.pageSize" :total="tdix.total" @change="(p, s) => tdixLoad(p, s)"/>
        <!-- 单542 #38: 工资明细弹窗(旧 tdix_dialog.jsp 1200×550 承载·v_tc93_tc9aaStore 九列) -->
        <el-dialog v-model="tdix.gz.visible" title="工资明细" width="1200px" :close-on-click-modal="false" append-to-body>
          <el-form inline size="small" @submit.prevent>
            <el-form-item label="姓名"><el-input v-model="tdix.gz.q.aac003" style="width:110px"/></el-form-item>
            <el-form-item label="身份证号"><el-input v-model="tdix.gz.q.aac002" style="width:150px"/></el-form-item>
            <el-form-item label="开始年月"><el-date-picker v-model="tdix.gz.q.dbegin" type="month" value-format="YYYYMM" style="width:110px"/></el-form-item>
            <el-form-item label="结束年月"><el-date-picker v-model="tdix.gz.q.dend" type="month" value-format="YYYYMM" style="width:110px"/></el-form-item>
            <el-button type="primary" plain size="small" :loading="tdix.gz.busy" @click="tdixGzmxQuery">查询</el-button>
            <el-button size="small" @click="tdixGzmxReset">重置</el-button>
            <el-button size="small" @click="tdix.gz.visible = false">关闭</el-button>
          </el-form>
          <el-table :data="tdix.gz.rows" size="small" border max-height="380" style="margin-top:6px" v-loading="tdix.gz.busy">
            <el-table-column v-for="cl in TDIX_GZ_COLS" :key="cl[0]" :prop="cl[0]" :label="cl[1]" min-width="100"/>
          </el-table>
        </el-dialog>
      </el-tab-pane>

      <el-tab-pane name="tddx" label="经济补偿金">
        <el-form inline size="small" @submit.prevent>
          <el-form-item label="合同号"><el-input v-model="tddx.atc900" style="width:110px"/></el-form-item>
          <el-form-item label="结算单元">
            <el-select v-model="tddx.atb930" filterable placeholder="选结算单元" style="width:220px">
              <el-option v-for="s in settleUnits" :key="s.atb930" :value="s.atb930" :label="s.atb930 + ' ' + s.atb931"/>
            </el-select></el-form-item>
          <!-- 批7 码表接线: tddx 是否补发旧 FilteringSelect(tddx_cont.jsp:108 lemis_codelist_
               atd049 亲读)→el-select 码表 options 忠实修复(载荷 atd049 字符串 "1" 形零变) -->
          <el-form-item :label="zh('atd049')"><el-select v-model="tddx.atd049" style="width:110px">
            <el-option v-for="o in SALARY_OPTS.ATD049" :key="o.v" :label="o.v+'-'+o.zh" :value="o.v"/>
          </el-select></el-form-item>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›经济补偿金录入/确认" page="td/d/x tddx_cont" area="经济补偿金" btn="重新计算补偿金"
            note="PKG_工资发放.PRC_计算补偿金(atc900+atb930+atd049); TB93 atb90y 门在过程内">
            <el-button type="primary" :loading="tddx.busy2" @click="tddxCalc">重新计算补偿金</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›经济补偿金录入/确认" page="td/d/x tddx_cont" area="经济补偿金" btn="查询"
            note="td04Store_no(通用 Q 码+显式 store 兜底, 零新增后端)">
            <el-button :loading="tddx.busy" @click="tddxLoad()">查询</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›经济补偿金录入/确认" page="td/d/x tddx_cont" area="经济补偿金" btn="网格导出"
            note="东软: tddx_cont.jsp:274 toolbar export=1(lemis 定制 rpc /ria_pojo.do?method=export→LemisGridExportMgr CSV)→新: /interaction/export-csv 面冻结 10 列(397 frozenPairs 在册)全量 CSV(GBK→UTF-8 BOM 有意差异·文件名 verbatim export.csv)">
            <el-button size="small" type="success" @click="tddxExp">网格导出</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›经济补偿金录入/确认" page="td/d/x tddx_cont" area="经济补偿金" btn="批量导入"
            note="已在 special.js 补偿金路(td04_bp)接线, 此处不重复">
            <el-button disabled>批量导入</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›经济补偿金录入/确认" page="td/d/x tddx_cont" area="经济补偿金" btn="新增"
            note="旧 jsid_add(:196)→doAdd(:287-289)=resetForm(:417-430) addRow 七默认(atc9p4='0'/aae114='0'/atc93d='0'/atd049='1'/aae019/aae020/aae036=now)+jsid_aac002 enable; 旧选合同=QuickSearch tddx_tc90(V_TC90_DZH·xml:2994)→doSelectTc90(:291-334) 回填 20 件+PRC 计算件; 新=弹窗检索选合同(aac003 前缀·REQ-tdhm_cont-Q+v_tc90_dzh2Store 显式=通路替换)→回填 20 件 verbatim+PRC; 保存走 __state:'new' 经 SEQ_TD04_ATD040 发号">
            <el-button type="primary" @click="tddxAdd">新增</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›经济补偿金录入/确认" page="td/d/x tddx_cont" area="经济补偿金" btn="重置"
            note="旧 jsid_reset(:244)→resetFormTab2(:222-237): 条件 form 清+qs_atb931 enable+td04Store_no reset+grid setDataStore(null)=清网格不重查+aae036_b/e=now(:234-235 两日期回当前·新侧无该条件域不渲染)">
            <el-button @click="tddxReset">重置</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›经济补偿金录入/确认" page="td/d/x tddx_cont" area="经济补偿金" btn="确认"
            note="旧 jsid_confirm(:278)→doConfirm(:57-105): 选中门「请至少选择一条信息！」→confirm「确认后将不能更改，是否确认？」→七件 setItemValue(aae114='1'/aae111/117/119/120/122=user 五件/aae136=now :70-78 实锚)→REQ-f779089b save→「保存成功！」→doQuery1() 刷新; aae114='1' 后旧面查询腿 aae114='0' 固定过滤=行退出默认视图(旧同款 face)">
            <el-button type="warning" @click="tddxConfirm">确认</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›经济补偿金录入/确认" page="td/d/x tddx_cont" area="经济补偿金" btn="删除/打印"
            note="未接线: 删除=P13(旧物理 DELETE TD04·接线须铁律8 逻辑删改造+atc9p4 拦截·维持挂账)/打印=P12 确认单+P15 协议书(reportId 族·维持挂账)">
            <el-button disabled>删除/打印</el-button>
          </wb-dsf-tip>
        </el-form>
        <pre class="log" v-if="tddx.log">{{ tddx.log }}</pre>
                          <wb-cols-panel v-if="!legacyOn()" :k="'salary|tddx' + '#0'" :all="tsAll('salary|tddx' + '#0', TDDX_COLS)" :def="TDDX_COLS"></wb-cols-panel>
<el-table v-if="!legSwap('salary|tddx', 0)" :data="tddx.rows" size="small" border :height="tH(340)" highlight-current-row @current-change="tddxPick">
          <el-table-column v-for="c in colShow('salary|tddx' + '#0', TD04COLS)" :key="c" :prop="c" min-width="90">
              <template #header>
                <div style="line-height:1.15;padding:1px 0">
                  <div>{{ zh(c) }}</div>
                  <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                </div>
              </template>
            </el-table-column>
        <!-- 单475 可选时刻列: td04 aae036 第二显示槽候选(默认隐藏勾选即显) -->
        <el-table-column v-for="c in tsCols('salary|tddx' + '#0', TDDX_COLS)" :key="c" :prop="c" min-width="150" :label="zh(c)" :formatter="tsFmt"/>
        </el-table>
                  <wb-legacy-table v-if="legSwap('salary|tddx', 0)" :face="'salary|tddx'" :ti="0" :rows="tddx.rows" :height="tH(340)"></wb-legacy-table>

        <wb-pager :page="tddx.page" :page-size="tddx.pageSize" :total="tddx.total" @change="(p, s) => tddxLoad(p, s)"/>
        <el-form inline size="small" style="margin-top:6px" @submit.prevent>
          <el-form-item v-for="c in TD04COLS" :key="c" :label="zh(c)"><el-input v-model="tddx.form[c]" style="width:100px"/></el-form-item>
          <el-form-item v-for="c in (tddx.adding ? TDDX_BACKFILL : [])" :key="'x_'+c" :label="zh(c)">
            <el-input v-model="tddx.form[c]" style="width:100px"/></el-form-item>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›经济补偿金录入/确认" page="td/d/x tddx_cont" area="经济补偿金" btn="保存"
            note="REQ-f779089b→LemisBusinessMgrPoJo.update (update 通道 rows 整行); 315 批新增态支=行 __state:'new'(SEQ_TD04_ATD040 发号)·旧 doSave isModifiedAndValidate 新增行恒发同义">
            <el-button type="success" :disabled="!tddx.sel && !tddx.adding" @click="tddxSave">保存</el-button>
          </wb-dsf-tip>
        </el-form>
        <!-- 315 批 T2: 检索选合同弹窗(旧 QuickSearch tddx_tc90 承载形变·popup 四列 verbatim) -->
        <el-dialog v-model="tddx.qs.open" title="选择派遣合同" width="720px" top="8vh" destroy-on-close append-to-body>
          <el-form inline size="small" @submit.prevent>
            <el-form-item label="检索员工(姓名前缀)">
              <el-input v-model="tddx.qs.q" placeholder="如: 张" style="width:160px" @keyup.enter="tddxQsSearch"/>
            </el-form-item>
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›经济补偿金录入/确认" page="td/d/x tddx_cont" area="新增" btn="检索"
              note="旧 QS tddx_tc90(QuickSearchConfig.xml :2994-3001 FROM V_TC90_DZH 四字段 or like·jsp :48 popup 四列)→doSelectTc90 选行回填; 新=aac003 前缀 like 单字段(dabQSearch 先例)+REQ-tdhm_cont-Q+v_tc90_dzh2Store 显式=通路替换申报(DZH2=DZH 超集无 WHERE 过滤)">
              <el-button type="primary" size="small" :loading="tddx.qs.busy" @click="tddxQsSearch">检索</el-button>
            </wb-dsf-tip>
          </el-form>
          <el-table :data="tddx.qs.rows" size="small" border height="220" highlight-current-row
            @current-change="r => tddx.qs.sel = r">
            <el-table-column prop="aac003" label="姓名" width="90"/>
            <el-table-column prop="aac002" label="身份证号码" width="150"/>
            <el-table-column prop="aab004" label="单位名称" min-width="220" show-overflow-tooltip/>
            <el-table-column prop="atb931" label="结算单元名称" min-width="140" show-overflow-tooltip/>
            <el-table-column prop="atc900" label="合同号" width="90"/>
          </el-table>
          <div style="margin-top:8px;display:flex;gap:8px">
            <wb-dsf-tip menu="人才派遣管理›派遣费用管理›经济补偿金录入/确认" page="td/d/x tddx_cont" area="新增" btn="带入该合同"
              note="旧 doSelectTc90(:291-334) 回填 20 件 verbatim(:307-328·注释 aac002/aac003 释义错位=旧 bug 照搬)+调 PRC_计算补偿金 回填计算件(array[0..7])">
              <el-button type="primary" size="small" :disabled="!tddx.qs.sel" @click="tddxQsPick">带入该合同</el-button>
            </wb-dsf-tip>
            <el-button size="small" @click="tddx.qs.open = false">关闭</el-button>
          </div>
        </el-dialog>
      </el-tab-pane>

      <el-tab-pane name="tddae" label="工资实发">
        <el-alert type="info" :closable="false" style="margin-bottom:10px"
          title="工资实发(td/d/ae·281 批补面+283 批 P5/P8 落定): 生成→核对状态(0 待确认→1 确认可发放→2 已发放)→提交财务→银行报盘/费用清单。旧页死条件三件(工资状态/确认可发放经办日期从/至, div 无 jsid 消费面死)不渲染=死件不继承。"/>
        <el-form inline size="small" @submit.prevent>
          <el-form-item label="结算单元名称">
            <el-select v-model="tddae.q.atb930" filterable clearable placeholder="选结算单元" style="width:220px">
              <el-option v-for="s in settleUnits" :key="s.atb930" :value="s.atb930" :label="s.atb930 + ' ' + s.atb931"/>
            </el-select></el-form-item>
          <el-form-item label="工资所属年月"><el-input v-model="tddae.q.atc931" style="width:90px" placeholder="yyyyMM"/></el-form-item>
          <el-form-item label="发放次数"><el-input v-model="tddae.q.atc937" style="width:60px"/></el-form-item>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›工资实发" page="td/d/ae tddae_cont" area="查询条件" btn="生成工资发放数据"
            note="PKG_费用结算.PRC_生成可结算单元(aae002+atb930+atc937+atc8g7+aae011·旧 cont.js:64-93 proName 前导空格→注册名 trim 同构): 门两道(费用清单未确认/已提交财务)+银行同步+DELETE+银行前缀聚合 TC8M 重建">
            <el-button type="primary" @click="tddaeCreate">生成工资发放数据</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›工资实发" page="td/d/ae tddae_cont" area="查询条件" btn="查询"
            note="REQ-53084192008e4a22b86937ea404aa88c→tc8mStore_1(旧 cont.js:30-52 手工拼串; atc931 可空 and 开头坏串=通道替换不复现·B10 有意差异族)">
            <el-button @click="tddaeLoad()">查询</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›工资实发" page="td/d/ae tddae_cont" area="查询条件" btn="重置"
            note="resetForm(旧 :53-63; 旧 reset tc8mStore+addRow 与网格店 tc8mStore_1 脱钩怪癖=新端单店不复刻)">
            <el-button @click="tddaeReset">重置</el-button>
          </wb-dsf-tip>
        </el-form>
                          <wb-cols-panel v-if="!legacyOn()" :k="'salary|tddae' + '#0'" :all="tsAll('salary|tddae' + '#0', TDDAE_PANEL)" :def="TDDAE_PANEL"></wb-cols-panel>
<el-table v-if="!legSwap('salary|tddae', 0)" :data="tddae.rows" size="small" border :height="tH(340)" @selection-change="r => tddae.sel = r">
          <el-table-column type="selection" width="42"/>
          <el-table-column v-for="c in colShow('salary|tddae' + '#0', TDDAECOLS)" :key="c" :prop="c" min-width="90" :formatter="fmtCol" :class-name="'tddae'">
            <template #header>
              <div style="line-height:1.15;padding:1px 0">
                <div>{{ zh(c) }}</div>
                <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
              </div>
            </template>
            <template v-if="c === 'atc8m3'" #default="{ row }">{{ ATC8M3ZH[row.atc8m3] ?? row.atc8m3 }}</template>
          </el-table-column>
          <!-- 单475 可选时刻列: tc8m aae036/aae136/aae236 第二显示槽候选(aae136 真第二槽·池含原列; 默认隐藏勾选即显) -->
          <el-table-column v-for="c in tsCols('salary|tddae' + '#0', TDDAE_PANEL)" :key="c" :prop="c" min-width="150" :label="zh(c)" :formatter="tsFmt"/>
        </el-table>                  
                  <wb-legacy-table v-if="legSwap('salary|tddae', 0)" :face="'salary|tddae'" :ti="0" :rows="tddae.rows" :height="tH(340)"></wb-legacy-table>

        <wb-pager :page="tddae.page" :page-size="tddae.pageSize" :total="tddae.total" @change="(p, s) => tddaeLoad(p, s)"/>
        <el-form inline size="small" style="margin-top:6px" @submit.prevent>
          <el-form-item label="工资发放年月"><el-input v-model="tddae.atc8g7" style="width:90px" placeholder="yyyyMM"/></el-form-item>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›工资实发" page="td/d/ae tddae_cont" area="查询结果" btn="更新工资发放年月"
            note="PKG_费用结算.PRC_更新工资发放年月(旧 cont.js:216-250): TC93 AAE001 连带改写+TC8M ATC8G7(旧 form_2 门「请填写工资发放年月!」)">
            <el-button type="warning" @click="tddaeUpdate">更新工资发放年月</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›工资实发" page="td/d/ae tddae_cont" area="查询结果" btn="银行报盘"
            note="旧活键 doExpot(cont.js:125-215): 三门(未选行/isempty>0 无银行账号/发放银行空)→specialExport2 8 分支(吉林3列/建设4列/交行·春城·农行·九台·中行6列/兜底工商3列硬编码 substr='04' 忠实)/FileDownLoadServlet2→HSSF xls; 新端 /wb/tddae-bank-export 同 8 分支+audit 留痕(283 批 T4 P5 落定)">
            <el-button type="primary" plain @click="tddaeExport">银行报盘</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›工资实发" page="td/d/ae tddae_dialog" area="查询结果" btn="费用清单"
            note="旧行点击蓝链 openDialog(cont.js:98-124)→tddae_dialog 只读窗(:17-27 无三键·para 无 aab004_1): iframe 报表 bdeb761c 同 tddd 窗族; 新端键形=勾选行取首行开只读窗(283 批 T4 P8 落定·键形差异=装配面申报)">
            <el-button plain @click="tddaeFeelist">费用清单</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›工资实发" page="td/d/ae tddae_cont" area="查询结果" btn="提交财务确认"
            note="PKG_财务.PRC_工资提交_批量 flag'1'(旧 cont.js:313-343): 勾选 atc8m0 串拼(首行前导空格+尾逗号逐字对齐)→逐行 ISEMPTY/ATC8M3>'1' 门→置'1'+经办六件; 查行失败行内块吞错跳行(旧 :1296-1298 行内块)">
            <el-button type="success" @click="tddaeProc('1')">提交财务确认</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›工资实发" page="td/d/ae tddae_cont" area="查询结果" btn="取消提交财务"
            note="同 proc flag'2'(旧 cont.js:344-374): ATC8M3>='2' 存在拒「财务已办理工资发放」→置'0'+经办六件; flag'3'/'4'/'5'=I147-tdla 财务侧同池">
            <el-button type="danger" @click="tddaeProc('2')">取消提交财务</el-button>
          </wb-dsf-tip>
        </el-form>
      </el-tab-pane>
      </el-tabs>
    </div>`,
    setup() {
      onMounted(() => { onMountedAll(); loadSalaryCodes(); });
      // 单475 可选时刻列(T3 批1·回执 527 裁③+补腿): 前置腿 pretui_b1_final 定谳——
      // tddg→tc93(aae036/aae236 承载 1234063/1189615 非零·aae136 全零剔除)·tddx→td04(aae036 373 非零
      // ·aae136/atc90i 全零剔除)·tddae→tc8m(三列 36144/33775/23909 全非零)·tddb→V_AB01_TB90_TB93
      // wire 无候选列=剔除·check 面无面板=批2。aae036/aae236 原列不在 tddg/tddx 面板池=新增候选边例如实注。
      const TDDG_COLS = ["atc930", "aac003", "atc931", "atc937", "atc93aa", "atc93k", "atc93p", "atc93g"];
      const TDDX_COLS = ["atc900", "aac003", "aac002", "atd041", "atd045", "atd046", "atd042", "atd043", "atd044", "aae002"];
      const TDDAE_PANEL = ["atb931", "atc931", "atc8g7", "atc937", "bbb002", "atc8m1", "atc8m2", "isempty", "aaa031", "atc8m3", "aae119", "aae136"];
      const TS_POOL = { "salary|tddg#0": ["aae036__ts", "aae236__ts"], "salary|tddx#0": ["aae036__ts"], "salary|tddae#0": ["aae036__ts", "aae136__ts", "aae236__ts"] };
      const tsAll = (k, base) => base.concat(TS_POOL[k] || []);
      const tsCols = (k, base) => (TS_POOL[k] || []).filter(c => WB.colsOn(k, c, base));
      const tsFmt = (row, column) => { const v = row[String(column.property).slice(0, -4)]; return v ? String(v).replace("T", " ").slice(0, 19) : ""; };
      return { tab, salary, step, batchRows, onPick, run, checkExp, stl, settleUnits, settleRun,
        TDDG_COLS, TDDX_COLS, TDDAE_PANEL, tsAll, tsCols, tsFmt,
        fmtCol, SALARY_OPTS,
        fl, flSm, feelistOpen, feelistChannel, feelistConfirm, feelistCancel,
        vw, vwOpen, vwLoad, vwReset, V3_COLS, V4_COLS, // I028 P18/P19 只读明细双窗(单299 池②)
        sw, SW_COLS, SW_LABELS, V5_FIELDS, V2_COLS, swShow, // I028 结算工作窗族(单301 T3·批3 swShow 只读日期件)
        swOpen, swLoad, swSave, swGet, swFee, swView, v5Save,
        bzLoad, bzAdd, bzSave, bzDel, v2Load, v2Reset, v2Flag, v2Set,
        smOpen, smLoadCommon, smSaveCommon, smPickUnit, smSaveUnit,
        tddg, tddgTemplate, tddgUpload, tddgCommit, tddgLoad, tddgBpLoad, tddgBpExp, tddgPass, tddgPass1, tddgDel,
        tddgAllPass, xm, xmOpen, xmSave, xmClose, XM_TABS, xmd, xmdOpen, xmdSave, xmdClose, XMD_TABS, jexp,
        tddb, tddbLoad, tddbDlg, tddbExport, tddbExportNew, tddbExportAll, tddbExpServer, tddbExpClient,
        tddbCheckSel, tddbC90View, tddbCodes, tddbReset, TDDB13_COLS, TDDB13_DATE_COLS, // I025 P13 选行带出+P18 显示面谓词+P11 码表+P20 带出区 13 字段(303)+409w4 M族重置+批5 P0-① 日期池(漏挂=批7 课 ReferenceError)
        tdix, tdixRun, tdixLoad, tdixReset, tdixUnits, TDIX_GZ_COLS, tdixGzmx, tdixGzmxQuery, tdixGzmxReset, // I064 P6 重置+P8 leader 收敛单元源+单542 #38 工资明细弹窗
        tddx, tddxLoad, tddxPick, tddxSave, tddxCalc, TD04COLS, TDDX_BACKFILL, tddxAdd, tddxConfirm, tddxReset, tddxQsSearch, tddxQsPick, tddxExp,
        tddae, tddaeLoad, tddaeReset, tddaeCreate, tddaeUpdate, tddaeProc,
        tddaeExport, tddaeFeelist, TDDAECOLS, ATC8M3ZH,
        api, zh: WB.zh };
    },
  };
})();
