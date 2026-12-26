/* 税务工作台(东软税务组 10 页工作台化, 桥单 056): 回盘四页(tdcap 新个税/tdcaq 累计附加扣除/
   tdcbk 已申报人员/tdcbr 实际纳税) + 税收导入(tdci) + 报盘三页(tdcar 人员增减/tdcas 薪金/tdcat
   奖金) + 比对确认(tdcj) + 补退查询(tdcm)。
   回盘面: /import/sys 引擎落批次 → /proc 校验(行级 ACE10B 上浮) → /proc 提交; 聚合消息逐字展示。
   报盘面: ⚠高危约束(053 实证: 生产户头 aaa030<900000=全单元重算该月报盘, BP02 无守卫 DELETE
   会先清已提交行)——默认仅列隔离户头(aaa030≥900000), 放开需显式勾选高危开关。
   比对面: /proc 数据比对(year+aae011) → 确认/全部确认/不予补退走 tdcjService 交互(DC 框架审计)。 */
(() => {
  const { reactive, ref, onMounted } = Vue;
  const { api } = WB;
  const PKG_TAX = "PKG_税务接口.";
  const PKG_IMP = "PKG_税务税收导入.";

  // ── 码表接线(单468 批7·直查尺 hit: tc93_db isbt/aae214/bbb002 值域⊆键域→接线;
  //    旧锚 grid tdcj_cont.jsp:98 isbt/:99 aae214/tdcm_cont.jsp:94 bbb002 lemis_codelist
  //    亲读; ISBT 新类=PG+Oracle 备份库 aa10 双侧 2 行全同 2026-12-19·AAE214/BBB002 已在册;
  //    j 面 aac003/aac002/aae002 与 m 面 aaa031 判留不注册=同名锚数据非码表形态) ──
  const TAX_CODEFMT = { isbt: "ISBT", aae214: "AAE214", bbb002: "BBB002" };
  const TAX_MAPS = {};
  for (const f in TAX_CODEFMT) TAX_MAPS[f] = reactive({});
  async function loadTaxCodes() { // AA10 正本拉取(逐族成功才覆写·失败保原码直显·批4 同形)
    const _maps = TAX_MAPS; for (const f in _maps) WB.codeFmt[f] = _maps[f]; // 先注册后填(r6 课·批7 同族自纠): 首渲读 reactive proxy 建 get 依赖, 键填触发重渲自动翻——尾行注册形=自动载入早于拉取完成即 raw 定格
    const cats = [...new Set(Object.values(TAX_CODEFMT))];
    for (const cat of cats) {
      try {
        const rows = await api.wb("/codes?category=" + encodeURIComponent(cat));
        if (!rows || !rows.length) continue;
        for (const r of rows)
          for (const f in TAX_CODEFMT) {
            if (TAX_CODEFMT[f] !== cat) continue;
            TAX_MAPS[f][String(r.aaa102)] = r.aaa103;
          }
      } catch (e) { /* 拉取失败: 原码直显 */ }
    }
  }
  const fmtCol = (row, column, cellValue) => WB.fmtCell(column.property, cellValue);
  // 单470 批4: bk 面 aae036 显示纯化(P2 域翻案落刀: ledger 静态 in_newjs=False 误——bk 面
  // cols :74 九名在显 aae036+curl 直查 REQ-7ab7e47a 21 cols 在册(行样本空·引擎 timestamp
  // 列 iso 序列化恒形)·518 裁定截 yyyy-MM-dd)·白名单命中截·非命中返原值=裸绑零变等价
  // (五面 cols 无 aae036 零命中)·可逆=网格还原裸绑+删函数即回批3 态。
  const TAX_DATE_COLS = ["aae036"];
  const dateFmt = (row, column, cellValue) =>
    TAX_DATE_COLS.includes(column.property)
      ? (cellValue == null || cellValue === "" ? "" : String(cellValue).slice(0, 10))
      : cellValue;

  // ── 回盘/导入五路(与 special.js 同构: 上传→校验→批次预览→提交) ──
  const IMPORTS = [
    { key: "aq", id: "tc30_bp_a", label: "累计附加扣除回盘", sheet: "薪金所得回盘",
      pkg: PKG_TAX, check: "PRC_薪金所得回盘校验", commit: "PRC_薪金所得回盘提交",
      page: "td/c/aq 累计附加扣除(07 §2)", twoParam: false,
      // I124 P3=模板模块错挂强候选·候裁勿径改(单299 边界): 旧 Import("tc30_bp_a") 29 列模板(xls 实有
      // +mapping 29 行含 abp003+九金额) vs 新 sys_import_mapping 现挂 7 列系——277 件①已把 id 修绑
      // tc30_bp_a, 引擎路缺列候选=模板面二阶段候裁, 本批注记转挂申报不动映射数据。
      main: { req: "REQ-tdcaq_cont-query", store: "tc30Store_grid", ymCol: "aae001",
        cols: ["aac002", "aac003", "aae001", "aaa031", "atc301", "atc302", "atc303", "atc304", "atc305",
               "atc306", "atc307", "atc308", "atc309", "atc30a", "atc30b", "atc30c", "atc30d"], // JSP :75-93 17 cells verbatim
        ymLabel: "结算年月",
        note: "旧 tdcaq_cont.js doQuery :14-26: 必录门(结算年月+险金户头 setRequired true :7-8)拦「请校验必录项目!」; aae001 预置当前月(:6); REQ-tdcaq_cont-query 同号直用(registry :9452)" },
      note: "Excel→TC30_BP(旧 importId=tc30_bp_a verbatim[tdcaq_dialog_import.js doImport 实文], "
          + "277 件①修复: 原误绑 tc30_bp 7 列映射无所得期间列恒拒); 校验回填 ATC900/户头/AAE002"
          + "(所得期间起 ABP003 必填 yyyy-mm-dd, 宽容斜分隔/紧凑)" },
    { key: "ap", id: "tc30_bp04", label: "新个税回盘", sheet: "新个税回盘",
      pkg: PKG_TAX, check: "PRC_新个税回盘校验", commit: "PRC_新个税回盘提交",
      page: "td/c/ap 新个税(07 §1)", twoParam: false,
      gate: ["3"], gmsg: "无可提交数据!", // 299 池② I123 P3: 旧 tdcap_dialog_import.js doCommit :25 checkIsHave verbatim(「无可提交数据!」:41 else 支)
      main: { req: "REQ-tdcap_cont-query", store: "tc30Store_grid", ymCol: "aae001",
        cols: ["aac002", "aac003", "aae001", "aaa031", "atc301", "atc302", "atc303", "atc304", "atc305",
               "atc306", "atc307", "atc308", "atc309", "atc30a", "atc30b", "atc30c", "atc30d"], // JSP grid 17 cells verbatim
        ymLabel: "结算年月",
        note: "旧 tdcap_cont.js doQuery :14-26: form_1.validate() 必录门(结算年月+险金户头 setRequired true :7-8)拦「请校验必录项目!」; aae001 预置当前月(:6); REQ-tdcap_cont-query 同号直用(registry :9416)" },
      note: "Excel→TC30_BP04; 仅 MAX(ATC900) 匹配; 提交落 TC30 九列(累计收入额/减除/专项/应纳税所得额系)" },
    { key: "bk", id: "tc32_bp", label: "已申报人员回盘(不可用)", sheet: "税务员工导入",
      pkg: PKG_TAX, check: "PRC_税务员工导入校验", commit: "PRC_税务员工导入提交",
      page: "td/c/bk 已申报人员(07 §6)", twoParam: true,
      gate: ["3"], gmsg: "无可提交数据!",
      note: "⚠通道暂不可用(106 回执验收/107 单标注): 新生成模板 8 列中第 5 列为无映射空列——对真实 48 列税务回盘文件自第 5 列起错位一格, 当前不可用, 待模板面二阶段。Excel→TC32_BP; 提交过程内造新人(AC01 配号 baz001/002)+TC32(RYZT=ABP005); 重名/多行拒绝写行上" },
    { key: "br", id: "tc31_bp", label: "实际纳税回盘", sheet: "实际纳税回盘",
      pkg: PKG_TAX, check: "PRC_实际纳税回盘校验", commit: "PRC_实际纳税回盘提交",
      page: "td/c/br 实际纳税(07 §7)", twoParam: false,
      gate: ["3"], gmsg: "无可提交数据!", // 299 池② I129 P3: 旧 tdcbr_dialog.js doCommit :27 checkIsHave verbatim(TC31_BP ace10a='3'·:45 else 支「无可提交数据!」)
      main: { req: "REQ-7ab7e47aba714d8a8f5465c34f64bfeb", store: "tc31Store_1", ymCol: "aae002",
        cols: ["aac002", "aac003", "atc311", "atc312", "atc31z_1", "atc31z_2", "atc93bg", "aae001", "aae036"], // JSP :75-85 9 cells verbatim(probe212 截图同形)
        ymLabel: "税款所属期",
        note: "旧 tdcbr_cont.js doQuery :13-25: 必录门(税款所属期+险金户头 setRequired true :6-7)拦「请校验必录项目!」; aae002 预置当前月(:5); REQ-7ab7e47a 同号直用(registry :8980); 主网格 9 列=身份证/姓名/累计减除费用/累计应纳税所得额/应补退-税务/应补退-工资/补缴及退税款个税/结算年月/经办日期" },
      note: "Excel→TC31_BP; 门=补退税≠0 或减除费用=60000 才落 TC31; 门不过行静默不落库但标'1'" },
    { key: "i", id: "tc93_ssbp01", label: "实际税收导入", sheet: "税收导入",
      pkg: PKG_IMP, check: "PRC_导入校验", commit: "PRC_导入提交",
      page: "td/c/i 税收导入(07 §8)", twoParam: true,
      note: "Excel→TC93_SSBP(四类: 正常薪金/劳务报酬/年终奖/外籍); 校验含重复导入拒绝; 聚合消息逐字返回" },
  ];

  // ── 报盘三页(生成报盘按键→3 参 /proc; 高危约束见横幅) ──
  const BAOPAN = [
    { key: "ar", label: "人员增减报盘", proc: "PRC_税务人员增减", grid: "/tax/bp01",
      page: "td/c/ar 人员增减(07 §3)", exportName: "税务人员增减报盘", jsp: "tdcar_cont.jsp:72",
      note: "三游标: 合同增员/工资增员(TC8M 当月)/合同减员(TC32 反查+无在册合同门); 生成 TC30_BP01" },
    { key: "as", label: "薪金报盘", proc: "PRC_税务薪金报盘", grid: "/tax/bp02",
      page: "td/c/as 薪金报盘(07 §4)", exportName: "税务薪金报盘", jsp: "tdcas_cont.jsp:72",
      note: "双游标(合同存活五组条件/TC93 当月终止宽限); 六列聚合(AA-BE-BD-K / W4+W21 / BAA001~003 / CAA002); ⚠重新生成会覆盖已提交报盘行(源无守卫)" },
    { key: "at", label: "一次性奖金报盘", proc: "PRC_税务一次性奖金报盘", grid: "/tax/bp03",
      page: "td/c/at 奖金报盘(07 §5)", exportName: "税务一次性奖金报盘", jsp: "tdcat_cont.jsp:72",
      note: "新签/终止合同事件月游标; 奖金额=SUM(TC93.ATC93K WHERE ATC931=报盘月); >0 才落 TC30_BP03(带提交态守卫)" },
  ];

  const st = reactive({ tab: "aq", ym: "", year: "", head: null, showAll: false, genBusy: false,
    genLog: "", cmpBusy: false, cmpLog: "", cmpResp: null, dbRows: [], codes: {}, allConfirm: false,
    tsj: false, tsm: false }); // tsj/tsm=单475 批2 可选时刻列开关(会话级·固定栅无面板)
  const runs = reactive({});
  IMPORTS.forEach(t => { runs[t.key] = reactive({ file: null, ace: null, log: "", rows: [], table: "", agg: "", busy: false }); });
  BAOPAN.forEach(t => { runs[t.key] = reactive({ rows: [], busy: false, ts: false }); }); // ts=单475 批2 同上(ar/as 动态栅)
  const curImp = () => IMPORTS.find(x => x.key === st.tab);
  const curBp = () => BAOPAN.find(x => x.key === st.tab);
  const heads = ref([]);

  // 一键流(用户口径: 选 Excel→上传导入→校验 合一个): 选完文件即自动上传, 上传成功自动校验
  function onFile(k, ev) {
    runs[k].file = ev.target.files[0] || null;
    ev.target.value = ""; // 允许重选同一文件再次触发 change
    if (runs[k].file) upload(k);
  }
  function pickFile(k) { document.getElementById("tfile_" + k)?.click(); }
  function summary(rows) {
    const bad = rows.filter(r => r.ace10a === "2").length;
    return `共 ${rows.length} 行` + (bad ? `, 拒绝 ${bad} 行` : ", 全部通过");
  }

  async function loadBatch(k) {
    const r = runs[k];
    if (!r.ace) return;
    try {
      const b = await api.wb("/batch/" + r.ace);
      r.rows = b.rows || []; r.table = b.table || "";
    } catch (e) { r.log += "\n批次查询失败: " + e.message; }
  }

  async function upload(k) {
    const t = curImp(); const r = runs[k];
    if (!r.file) { ElementPlus.ElMessage.warning("先选择模板 Excel"); return; }
    r.busy = true; r.log = ""; r.rows = []; r.agg = "";
    try {
      const fd = new FormData();
      fd.append("file", r.file);
      fd.append("parameters", JSON.stringify({ aae011: api.store.oper.aae011 }));
      const resp = await fetch("/import/sys/" + t.id, { method: "POST", body: fd });
      const j = await resp.json();
      if (!j.succeed) {
        r.log = "导入失败: " + (j.msg || resp.status);
        ElementPlus.ElMessage.error(j.msg || "导入失败");
      } else {
        r.ace = (j.ce10 || [])[0];
        await loadBatch(k);
        await check(k, true); // 一键流: 上传成功自动校验(保留导入日志, 结果追加在后)
      }
    } catch (e) { r.log = "导入异常: " + e.message; }
    r.busy = false;
  }

  async function check(k, keep) {
    const t = curImp(); const r = runs[k];
    if (!r.ace) { ElementPlus.ElMessage.warning("先上传 Excel 生成批次"); return; }
    r.busy = true; r.agg = "";
    try {
      const body = { ace100: String(r.ace), aae011: api.store.oper.aae011 };
      const res = await api.proc(t.pkg + t.check, body);
      await loadBatch(k);
      // 聚合消息逐字展示(数据包口径: 校验/提交完成…【N】条…); 无聚合的报盘对显示行级汇总
      r.agg = res.msg || "";
      r.log = (keep && r.log ? r.log + "\n" : "") + (res.msg ? res.msg + "\n" : "") + "校验完成: " + summary(r.rows) +
        (r.rows.some(x => x.ace10a === "2") ? " — 有拒绝行(见表原因列, 行级 ACE10B)" : " — 可提交");
    } catch (e) { r.log = "校验失败: " + e.message; }
    r.busy = false;
  }

  // 旧弹窗 checkIsHave 门三处(common.js:1183 getCountByHql 实数): tdcbk:29/tdcbr:27(TC31_BP
  // ace10a='3')/tdcap:25(TC30_BP04 ace10a='3')——299 批勘正: 原注释「仅 tdcbk 有·ap/br 无此门」
  // 与实文矛盾=表述漂移(I129 P3/I123 P3 池② 行原文), br/ap gate 已随批补齐。i(税收导入)
  // 弹窗无此门维持不加(逐弹窗对旧)。
  // 门行为=点击时实查批次行(非页面缓存), 0 行 → 「无可提交数据!」且不调过程。
  async function commit(k) {
    const t = curImp(); const r = runs[k];
    if (!r.ace) { ElementPlus.ElMessage.warning("先上传并校验"); return; }
    if (t.gate) {
      await loadBatch(k); // 旧门=getCountByHql 点击时实查, 非页面缓存
      if (!(r.rows || []).some(x => t.gate.includes(String(x.ace10a)))) {
        ElementPlus.ElMessage.warning(t.gmsg);
        return;
      }
    }
    try {
      await ElementPlus.ElMessageBox.confirm(
        `提交批次 ${r.ace}(${summary(r.rows)})?\n提交后直接落账(${t.label})。`, "税务提交");
    } catch (e) { return; }
    r.busy = true;
    try {
      const res = await api.proc(t.pkg + t.commit, { ace100: String(r.ace), aae011: api.store.oper.aae011 });
      await loadBatch(k);
      r.agg = res.msg || r.agg;
      r.log = (res.msg ? res.msg + "\n" : "") + (r.log || "") + "\n提交完成: " + summary(r.rows);
      ElementPlus.ElMessage.success("提交完成");
    } catch (e) { r.log = (r.log || "") + "\n提交失败: " + e.message; }
    r.busy = false;
  }

  // ── 回盘主表查询面(299 池② I129 P4/I124 P4/I123 P4: tdcbr/tdcaq/tdcap 三页主面整面) ──
  // 旧三页同构: aae001(或 aae002) 结算/税款所属期 预置当前月+QS 户头(configId qs_aa03·选中存
  // aaa030 代码 doSelectAa03Bz :28-33 verbatim)+aac002 身份证; 必录门=年月+户头两件拦
  // 「请校验必录项目!」; grid 无排序无 fixed; 新=__fx 绑参等值+wb-pager 分页(旧 ds 默认 10 行/页同)。
  // QS→下拉=形态改铸(I032/I014 同族申报): 旧=点图标弹窗筛选点行, 新=下拉筛选点行, 任务可达等价。
  const mq = reactive({}); IMPORTS.forEach(t => { if (t.main)
    mq[t.key] = reactive({ ym: "", head: null, aac002: "", rows: [], busy: false, page: 1, total: 0, pageSize: 10 }); });
  async function mainQuery(k, page, size) {
    const t = IMPORTS.find(x => x.key === k).main; const r = mq[k];
    if (!/^\d{6}$/.test(r.ym || "") || !r.head) { ElementPlus.ElMessage.error("请校验必录项目!"); return; }
    r.page = page || r.page || 1; if (size) r.pageSize = size;
    const fx = [{ c: t.ymCol, o: "eq", v: String(r.ym) }, { c: "aaa030", o: "eq", v: String(r.head) }];
    if (r.aac002) fx.push({ c: "aac002", o: "eq", v: String(r.aac002) });
    r.busy = true;
    try {
      const resp = await api.iquery(t.req, { store: t.store, __fx: JSON.stringify(fx),
        page: String(r.page), pageSize: String(r.pageSize) });
      r.rows = resp.rows || []; r.total = resp.totalCount || 0;
    } catch (e) { ElementPlus.ElMessage.error(e.message); }
    r.busy = false;
  }
  function mqPreset() { IMPORTS.forEach(t => { if (t.main && mq[t.key]) mq[t.key].ym = st.ym; }); }

  // ── M 波清空键(409w4): 旧七面 btn_reset/btn_reset1 resetForm 族 ──
  // tdcbk_cont.js:21-25: resetForm(){tc32Store_query.reset()+addRow({})+form_1 rebind}(页面 init :8 即跑)
  // tdci_cont.js:10-14: 同构 tc93_ssStore(纯清条件, 网格 tc93_ssStore_grid 不动)
  // ⭐两面查询域整域未随迁=40 账②【缺域】候用户(bk 旧 5 查询域 aae002/aaa030/aac002/aac003/ryzt;
  // i 旧 form_1 aac003/aac002/year/month——新仓仅 aq/ap/br 三回盘面有主表查询面 mq, i/bk 无)。
  // 本波只补键位, 键落点=导入批次预览态清空(ace/rows/agg/log·file 保留), 形态改铸申报。
  // (run2 实弹逮出初版 mq.i 分支必炸: mq 只为 t.main 面建, i 无 main→mq.i=undefined。)
  function clearImp(k) {
    const r = runs[k]; r.ace = null; r.rows = []; r.agg = ""; r.log = "";
  }
  // tdcar_cont.js:30-36/tdcas:32-38/tdcat:30-36: resetForm(){query store reset+addRow+rebind
  // +id_aae002.setValue(aae002_)+doClearAa03Bz()}——aae002_=dateFormat(getCurrentDBTime,'yyyyMM')
  // (tdcar_cont.js:1)=当前月; doClearAa03Bz=清户头(aaa030_bz)。新面共享条件=st.ym/st.head,
  // 等义=恢复当前月+户头清空(预览网格 runs[k].rows 留=旧 reset 不清网格同形)。
  function clearBp() {
    const d = new Date();
    st.ym = d.getFullYear() + String(d.getMonth() + 1).padStart(2, "0");
    st.head = null;
  }
  // tdcj_cont.js:12-16/tdcm_cont.js:13-17: resetForm(){tc93_dbStore.reset()+addRow+form rebind}
  // (网格不动)——新侧条件域收敛为年度一件, 等义=st.year 清空。
  function clearYear() { st.year = ""; }

  async function downloadTemplate(k) {
    const t = IMPORTS.find(x => x.key === k);
    try {
      const resp = await fetch("/import/sys/" + t.id + "/template");
      if (!resp.ok) { ElementPlus.ElMessage.error("模板未配置: " + t.id); return; }
      const blob = await resp.blob();
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = t.sheet + "-导入模板.xlsx";
      a.click();
      URL.revokeObjectURL(a.href);
    } catch (e) { ElementPlus.ElMessage.error("模板下载失败: " + e.message); }
  }

  // ── 报盘三页 ──
  async function genBaopan(k) {
    const t = BAOPAN.find(x => x.key === k); const r = runs[k];
    if (!st.head || !/^\d{6}$/.test(st.ym)) { ElementPlus.ElMessage.warning("先选险金户头并填报盘年月(6 位)"); return; }
    const h = heads.value.find(x => String(x.aaa030) === String(st.head));
    if (h && Number(h.aaa030) < 900000) {
      try { await ElementPlus.ElMessageBox.confirm(
        `户头 ${h.aaa030} ${h.aaa031} 为生产户头: 生成报盘将整单元重算 ${st.ym} 月报盘数据\n(薪金报盘会先清除该月全部报盘行, 含已提交行)。确认继续?`, "高危操作", { type: "warning" }); }
      catch (e) { return; }
    }
    r.busy = st.genBusy = true; st.genLog = "";
    try {
      const res = await api.proc(PKG_TAX + t.proc,
        { aaa030: String(st.head), aae002: st.ym, aae011: api.store.oper.aae011 });
      st.genLog = `生成完成: ` + JSON.stringify(Object.fromEntries(
        Object.entries(res).filter(([kk]) => kk !== "appCode" && kk !== "errMsg")));
      await loadBpGrid(k);
      ElementPlus.ElMessage.success("报盘生成完成");
    } catch (e) { st.genLog = "生成失败: " + e.message; }
    r.busy = st.genBusy = false;
  }

  async function loadBpGrid(k) {
    const t = BAOPAN.find(x => x.key === k);
    if (!st.head || !/^\d{6}$/.test(st.ym)) { runs[k].rows = []; return; }
    try {
      runs[k].rows = (await api.wb(t.grid + "?aaa030=" + st.head + "&aae002=" + st.ym)) || [];
    } catch (e) { runs[k].rows = []; }
  }

  // ── 比对确认(tdcj) / 补退查询(tdcm) ──
  async function resolveTdcjCodes() {
    if (st.codes.saveConfirm) return;
    try {
      const reg = await (await fetch("/interaction/registry")).json() || [];
      const pick = m => (items => items[0] && items[0].code)(items = (Array.isArray(reg) ? reg : reg.interactions || [])
        .filter(x => String(x.page || "").includes("tdcj") && x.method === m));
      var items;
      st.codes = { saveNobt: pick("saveNobt"), saveConfirm: pick("saveConfirm"), AllConfirm: pick("AllConfirm") };
    } catch (e) { /* 交互注册表不可达时按钮禁用 */ }
  }

  async function compare() {
    if (!/^\d{4}$/.test(st.year)) { ElementPlus.ElMessage.warning("先填比对年度(4 位, 如 2099)"); return; }
    st.cmpBusy = true; st.cmpLog = ""; st.cmpResp = null;
    try {
      st.cmpResp = await api.proc(PKG_IMP + "PRC_数据比对",
        { year: st.year, aae011: api.store.oper.aae011 });
      st.cmpLog = (st.cmpResp.errMsg ? "提示: " + st.cmpResp.errMsg + "\n" : "") +
        `比对完成: 处理 ${st.cmpResp.compared}/${st.cmpResp.persons} 人(appCode=${st.cmpResp.appCode})`;
      await loadDb();
    } catch (e) { st.cmpLog = "比对失败: " + e.message; }
    st.cmpBusy = false;
  }

  async function loadDb() {
    if (!/^\d{4}$/.test(st.year)) { st.dbRows = []; return; }
    try { st.dbRows = (await api.wb("/tax/db?year=" + st.year)) || []; } catch (e) { st.dbRows = []; }
  }

  async function confirmRow(row) {
    if (!st.codes.saveConfirm) { ElementPlus.ElMessage.error("tdcj 交互代码未解析"); return; }
    try {
      await api.interaction(st.codes.saveConfirm, { ids: [row.id], aae011: api.store.oper.aae011 });
      await loadDb();
      ElementPlus.ElMessage.success("已确认");
    } catch (e) { ElementPlus.ElMessage.error("确认失败: " + e.message); }
  }

  async function nobtRow(row) {
    if (!st.codes.saveNobt) { ElementPlus.ElMessage.error("tdcj 交互代码未解析"); return; }
    try {
      await api.interaction(st.codes.saveNobt, { ids: [row.id], aae011: api.store.oper.aae011 });
      await loadDb();
      ElementPlus.ElMessage.success("已置不予补退");
    } catch (e) { ElementPlus.ElMessage.error("操作失败: " + e.message); }
  }

  async function allConfirm() {
    if (!st.codes.AllConfirm) { ElementPlus.ElMessage.error("tdcj 交互代码未解析"); return; }
    try { await ElementPlus.ElMessageBox.confirm(
      `按年度 ${st.year} 全部确认? 将批量置 aae214='1'(经办章=${api.store.oper.aae019})。`, "全部确认"); }
    catch (e) { return; }
    try {
      await api.interaction(st.codes.AllConfirm, { year: st.year, aae011: api.store.oper.aae011 });
      await loadDb();
      ElementPlus.ElMessage.success("全部确认完成");
    } catch (e) { ElementPlus.ElMessage.error("失败: " + e.message); }
  }

  function csv(rows, name) {
    if (!rows.length) { ElementPlus.ElMessage.warning("无数据可导出"); return; }
    const cols = Object.keys(rows[0]);
    const esc = v => '"' + String(v ?? "").replace(/"/g, '""') + '"';
    const body = "﻿" + cols.join(",") + "\n" + rows.map(r => cols.map(c => esc(r[c])).join(",")).join("\n");
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([body], { type: "text/csv;charset=utf-8" }));
    a.download = name + "-" + (st.ym || st.year) + ".csv";
    a.click();
    URL.revokeObjectURL(a.href);
  }

  async function loadBase() {
    const q = new URLSearchParams(location.search);
    if (q.get("sub")) st.tab = q.get("sub");                       // ?tab=tax&sub=br 深链接
    st.ym = new Date().getFullYear() + String(new Date().getMonth() + 1).padStart(2, "0");
    mqPreset();
    try { heads.value = (await api.wb("/tax/heads")) || []; } catch (e) { heads.value = []; }
    await resolveTdcjCodes();
  }

  WB.pages.tax = {
    template: `
    <div class="page">
      <h4>税务工作台 · 个税十页 <span style="font-weight:400;font-size:12px;color:#909399">
        (东软税务组 td/c·ap/aq/ar/as/at/bk/br/i/j/m; 回盘=导入→校验→提交, 报盘=生成三件, 比对=确认闭环)</span></h4>
      <el-tabs v-model="st.tab">

        <el-tab-pane v-for="t in imports" :key="t.key" :name="t.key" :label="t.label">
          <div style="margin:6px 0">
            <wb-dsf-tip :menu="'税务组'" :page="t.page" area="导入弹窗" btn="模板下载"
              note="东软: 回盘弹窗[模板下载]; 新系统由 sys_import_mapping 反向生成 xlsx">
              <el-button size="small" @click="downloadTemplate(t.key)">下载模板</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip :menu="'税务组'" :page="t.page" area="导入弹窗" btn="导入"
              :note="'东软: [导入]键→通用导入引擎; 新系统 POST /import/sys/' + t.id + ' 落批次; 选文件即自动上传+自动校验(一键)'">
              <input type="file" accept=".xls,.xlsx" style="display:none"
                     :id="'tfile_' + t.key" @change="ev => onFile(t.key, ev)"/>
              <el-button size="small" type="primary" plain @click="pickFile(t.key)">选择 Excel 上传并校验</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip :menu="'税务组'" :page="t.page" area="弹窗" btn="校验"
              :note="t.pkg + t.check + ' — 行级原因写 ACE10B, 聚合消息逐字展示; 失败消息不上浮(appCode=1 口径)'">
              <el-button size="small" type="warning" plain :disabled="!runs[t.key].ace || runs[t.key].busy"
                         @click="check(t.key)">校验</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip :menu="'税务组'" :page="t.page" area="弹窗" btn="提交"
              :note="t.pkg + t.commit + ' — ' + t.note">
              <el-button size="small" type="danger" plain :disabled="!runs[t.key].ace || runs[t.key].busy"
                         @click="commit(t.key)">提交</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'bk' || t.key === 'i'" :menu="'税务组'" :page="t.page" area="主页面板" btn="清空"
              :note="'东软 btn_reset→' + (t.key === 'bk' ? 'tdcbk_cont.jsp:79' : 'tdci_cont.jsp:70')
                + ' resetForm: 查询条件清空(网格不动); 旧查询域整域未随迁(40 账②缺域候用户'
                + (t.key === 'bk' ? ': aae002/aaa030/aac002/aac003/ryzt 五件' : ': aac003/aac002/year/month 四件')
                + '), 新承载=导入批次预览态清空(ace/rows/agg/log·file 保留)形变申报'">
              <el-button size="small" plain @click="clearImp(t.key)">清空</el-button>
            </wb-dsf-tip>
            <span style="margin-left:8px" v-if="runs[t.key].file">{{ runs[t.key].file.name }}</span>
          </div>
          <div class="kv">{{ t.note }}</div>
          <pre class="log" v-if="runs[t.key].log">{{ runs[t.key].log }}</pre>
          <template v-if="runs[t.key].rows.length">
            <h4>批次明细 ({{ runs[t.key].table }} · ace100={{ runs[t.key].ace }})</h4>
            <el-table :data="runs[t.key].rows" size="small" border :height="tH(360)">
              <el-table-column prop="aac003" label="姓名" width="90"/>
              <el-table-column prop="aac002" label="身份证" width="170"/>
              <el-table-column label="校验" width="80">
                <template #default="{ row }">
                  <el-tag :type="api.batchType(row.ace10a)" size="small">{{ api.batchLabel(row.ace10a) }}</el-tag>
                </template>
              </el-table-column>
              <el-table-column prop="ace10b" label="原因(ACE10B)" min-width="200" show-overflow-tooltip/>
            </el-table>
          </template>
          <template v-if="t.main">
            <h4 style="margin-top:14px">主表查询 ({{ t.label.replace('回盘','') }}主面 · {{ t.main.cols.length }} 列)</h4>
            <el-form inline size="small" @submit.prevent>
              <el-form-item :label="t.main.ymLabel">
                <el-input v-model="mq[t.key].ym" placeholder="6 位, 如 202611" style="width:120px"/>
              </el-form-item>
              <el-form-item label="险金户头名称">
                <el-select v-model="mq[t.key].head" filterable clearable placeholder="选险金户头" style="width:220px">
                  <el-option v-for="h in heads" :key="h.aaa030" :value="String(h.aaa030)"
                             :label="h.aaa030 + ' ' + h.aaa031"/>
                </el-select>
              </el-form-item>
              <el-form-item label="身份证号码">
                <el-input v-model="mq[t.key].aac002" clearable style="width:170px" @keyup.enter="mainQuery(t.key, 1)"/>
              </el-form-item>
              <wb-dsf-tip :menu="'税务组'" :page="t.page" area="主页面板" btn="查询" :note="t.main.note">
                <el-button type="primary" size="small" :loading="mq[t.key].busy" @click="mainQuery(t.key, 1)">查询</el-button>
              </wb-dsf-tip>
            </el-form>
                                  <wb-cols-panel v-if="!legacyOn()" :k="'tax|' + t.key + '#0'" :all="tsAll('tax|' + t.key + '#0', t.main.cols)" :def="t.main.cols"></wb-cols-panel>
<el-table v-if="!legSwap('tax|' + t.key, 0)" :data="mq[t.key].rows" size="small" border :height="tH(300)" style="margin-top:4px">
              <el-table-column v-for="c in colShow('tax|' + t.key + '#0', t.main.cols)" :key="c" :prop="c" min-width="110" show-overflow-tooltip :formatter="dateFmt">
                <template #header>
                  <div style="line-height:1.15;padding:1px 0">
                    <div>{{ zh(c) }}</div>
                    <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                  </div>
                </template>
              </el-table-column>
              <el-table-column v-for="c in tsCols('tax|' + t.key + '#0', t.main.cols)" :key="c" :prop="c" min-width="150" show-overflow-tooltip :label="zh(c)" :formatter="tsFmt"/>
            </el-table>                      
                      <wb-legacy-table v-if="legSwap('tax|' + t.key, 0)" :face="'tax|' + t.key" :ti="0" :rows="mq[t.key].rows" :height="tH(300)"></wb-legacy-table>

            <wb-pager :page="mq[t.key].page" :page-size="mq[t.key].pageSize" :total="mq[t.key].total"
              hint="旧主网格 ds 默认 10 行/页同形; 无排序=旧 doQuery 未设 order 同形" @change="(p, s) => mainQuery(t.key, p, s)"/>
          </template>
        </el-tab-pane>

        <el-tab-pane v-for="t in baopan" :key="t.key" :name="t.key" :label="t.label">
          <el-alert type="warning" :closable="false" style="margin-bottom:8px"
            title="高危: 生产户头(aaa030&lt;900000)生成报盘=整单元重算该月报盘数据(薪金报盘先清全部报盘行, 含已提交行)。默认仅列隔离户头, 放开需勾选下方高危开关。"/>
          <el-form inline label-width="100px" @submit.prevent>
            <el-form-item required label="险金户头">
              <el-select v-model="st.head" filterable placeholder="选险金户头(aaa030)" style="width:260px">
                <el-option v-for="h in heads.filter(x => st.showAll || Number(x.aaa030) >= 900000)"
                           :key="h.aaa030" :value="String(h.aaa030)"
                           :label="h.aaa030 + ' ' + h.aaa031"/>
              </el-select>
              <el-checkbox v-model="st.showAll" style="margin-left:8px">显示生产户头(高危)</el-checkbox>
            </el-form-item>
            <el-form-item required label="报盘年月">
              <el-input v-model="st.ym" placeholder="6 位, 如 202611" style="width:130px"/>
            </el-form-item>
            <wb-dsf-tip :menu="'税务组'" :page="t.page" area="主页面板" btn="生成报盘"
              :note="'PKG_税务接口.' + t.proc + '(aaa030/aae002/aae011) — ' + t.note">
              <el-button size="small" type="danger" plain :disabled="st.genBusy"
                         @click="genBaopan(t.key)">生成报盘</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip :menu="'税务组'" :page="t.page" area="主页面板" btn="清空条件"
              :note="'东软 btn_reset→' + t.jsp + ' resetForm: 条件清空+年月恢复当前月+户头清空(doClearAa03Bz·网格不动); 新承载=报盘年月恢复当前月+险金户头清空(共享条件 st.ym/st.head)'">
              <el-button size="small" plain @click="clearBp">清空条件</el-button>
            </wb-dsf-tip>
            <el-button size="small" plain @click="loadBpGrid(t.key)">刷新预览</el-button>
            <el-button size="small" plain @click="csv(runs[t.key].rows, t.exportName)">导出 CSV</el-button>
            <el-checkbox v-model="runs[t.key].ts" style="margin-left:10px">时刻列</el-checkbox><!-- 单475 批2 最小开关(动态栅·会话级) -->
          </el-form>
          <div class="kv">{{ t.note }}</div>
          <pre class="log" v-if="st.genLog">{{ st.genLog }}</pre>
          <!-- 单475 批2: 行源=/tax/bp01|bp02 只读扩列后行带 aae036(ISO T 串·无 formatter 动态栅裸显会挂 T 串)
               →基键过滤 aae036+开关合 aae036__ts 尾列(tsFmt 剥 T); 原显示集零动(aae036 扩列前本不在行) -->
          <el-table v-if="runs[t.key].rows.length" :data="runs[t.key].rows" size="small" border :height="tH(380)">
            <el-table-column prop="aac003" label="姓名" width="100"/>
            <el-table-column prop="aac002" label="身份证" width="170"/>
            <el-table-column v-for="c in Object.keys(runs[t.key].rows[0] || {}).filter(x =>
              !['id','aac003','aac002','aae036'].includes(x)).concat(runs[t.key].ts && 'aae036' in runs[t.key].rows[0] ? ['aae036__ts'] : [])" :key="c" :prop="c"
              min-width="110" show-overflow-tooltip :formatter="c === 'aae036__ts' ? tsFmt : undefined">
              <template #header>
                <div style="line-height:1.15;padding:1px 0">
                  <div>{{ zh(c) }}</div>
                  <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                </div>
              </template>
            </el-table-column>
          </el-table>
        </el-tab-pane>

        <el-tab-pane name="j" label="比对确认">
          <el-form inline label-width="90px" @submit.prevent>
            <el-form-item label="比对年度">
              <el-input v-model="st.year" placeholder="4 位, 如 2025" style="width:120px"/>
            </el-form-item>
            <wb-dsf-tip :menu="'税务组'" :page="'td/c/j 税收比对确认(07 §9)'" area="主页面板" btn="比对"
              note="PKG_税务税收导入.PRC_数据比对(year+aae011) — TC93_SS 按人分组重算 TC93_DB(BDCE=差, 零差置 ISBT='0'); 发放银行未填者跳过并报错续跑">
              <el-button size="small" type="warning" plain :disabled="st.cmpBusy" @click="compare">比对</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip :menu="'税务组'" :page="'td/c/j 税收比对确认(07 §9)'" area="主页面板" btn="全部确认"
              note="tc93_dbStore AllConfirm — 按年度批量 aae214='1'+经办章(DC 框架审计五件套)">
              <el-button size="small" type="danger" plain @click="allConfirm">全部确认</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip :menu="'税务组'" :page="'td/c/j 税收比对确认(07 §9)'" area="主页面板" btn="清空"
              note="东软 btn_reset→tdcj_cont.jsp:83 resetForm(tc93_dbStore reset+addRow+rebind·网格不动); 新承载=年度条件清空(新侧条件域收敛为一件)">
              <el-button size="small" plain @click="clearYear">清空</el-button>
            </wb-dsf-tip>
            <el-button size="small" plain @click="loadDb">刷新</el-button>
            <el-button size="small" plain @click="csv(st.dbRows, '税收比对确认')">导出 CSV</el-button>
            <el-checkbox v-model="st.tsj" style="margin-left:10px">时刻列</el-checkbox><!-- 单475 批2 最小开关(固定栅无面板·会话级) -->
          </el-form>
          <div class="kv">确认=逐行 aae214='1'+经办章并同步 TC93_SS; 不予补退=ISBT 置'0'; 审计列走 DC 框架身份源。</div>
          <pre class="log" v-if="st.cmpLog">{{ st.cmpLog }}</pre>
          <el-table v-if="st.dbRows.length" :data="st.dbRows" size="small" border :height="tH(360)">
            <el-table-column prop="aac003" label="姓名" width="100"/>
            <el-table-column prop="aac002" label="身份证" width="170"/>
            <el-table-column prop="aae002" label="年度" width="70"/>
            <el-table-column prop="ssje" label="税收额" width="100"/>
            <el-table-column prop="atc93d" label="应税额" width="100"/>
            <el-table-column prop="bdce" label="差额" width="90"/>
            <!-- 批7 码表接线: 列注置列外(批1 注释课) -->
            <el-table-column prop="isbt" label="补贴" width="70" :formatter="fmtCol"/>
            <el-table-column prop="aae214" label="状态" width="70" :formatter="fmtCol"/>
            <el-table-column prop="bbb002" label="发放银行" width="90" :formatter="fmtCol"/>
            <!-- 单475 批2 可选时刻列: 行源=/tax/db 只读扩列后行带 aae036(tc93_db 8696/8696 全非空·ISO T 串)·固定栅最小开关形;
                 aae236 不落(tc93_db 全空 0/8696·b1 账 wire=tc9w_bp01 系上游批次表非 UI 真通路=勘正候裁) -->
            <el-table-column v-if="st.tsj" prop="aae036__ts" min-width="150" show-overflow-tooltip :label="zh('aae036__ts')" :formatter="tsFmt"/>
            <el-table-column label="操作" width="150">
              <template #default="{ row }">
                <el-button size="small" type="success" plain @click="confirmRow(row)">确认</el-button>
                <el-button size="small" plain @click="nobtRow(row)">不予补退</el-button>
              </template>
            </el-table-column>
          </el-table>
        </el-tab-pane>

        <el-tab-pane name="m" label="补退费查询">
          <el-form inline label-width="90px" @submit.prevent>
            <el-form-item label="年度">
              <el-input v-model="st.year" placeholder="4 位" style="width:120px"/>
            </el-form-item>
            <wb-dsf-tip :menu="'税务组'" :page="'td/c/m 补退费查询(07 §10)'" area="主页面板" btn="查询"
              note="TC93_DB 只读查询(东软: 全部导出/查询/清空); 新系统同源只读面">
              <el-button size="small" type="primary" plain @click="loadDb">查询</el-button>
            </wb-dsf-tip>
            <el-button size="small" plain @click="csv(st.dbRows, '补退费查询')">导出 CSV</el-button>
            <el-checkbox v-model="st.tsm" style="margin-left:10px">时刻列</el-checkbox><!-- 单475 批2 最小开关(原面板系装饰[栅列字面无 colOn 门]不动旧账·会话级) -->
            <wb-dsf-tip :menu="'税务组'" :page="'td/c/m 补退费查询(07 §10)'" area="主页面板" btn="清空"
              note="东软 btn_reset→tdcm_cont.jsp:78 resetForm(tc93_dbStore reset+addRow+rebind·网格不动); 新承载=年度条件清空(新侧条件域收敛为一件)">
              <el-button size="small" plain @click="clearYear">清空</el-button>
            </wb-dsf-tip>
          </el-form>
          <wb-cols-panel v-if="!legacyOn()" :k="'tax|m#0'" :all="['aac003','aac002','aae002','ssje','bdce','isbt','aae214','aaa031']"></wb-cols-panel>
          <el-table v-if="!legSwap('tax|m', 0) && st.dbRows.length" :data="st.dbRows" size="small" border :height="tH(380)">
            <el-table-column prop="aac003" label="姓名" width="100"/>
            <el-table-column prop="aac002" label="身份证" width="170"/>
            <el-table-column prop="aae002" label="年度" width="70"/>
            <el-table-column prop="ssje" label="税收额" width="100"/>
            <el-table-column prop="bdce" label="补退差额" width="100"/>
            <el-table-column prop="isbt" label="补贴标志" width="90" :formatter="fmtCol"/>
            <el-table-column prop="aae214" label="确认状态" width="90" :formatter="fmtCol"/>
            <el-table-column prop="aaa031" label="户头" min-width="160" show-overflow-tooltip/>
            <!-- 单475 批2 可选时刻列: 行源同 j(=/tax/db tc93_db 全行)·aae236 不落(全空·勘正候裁) -->
            <el-table-column v-if="st.tsm" prop="aae036__ts" min-width="150" show-overflow-tooltip :label="zh('aae036__ts')" :formatter="tsFmt"/>
          </el-table>
          <wb-legacy-table v-if="legSwap('tax|m', 0)" :face="'tax|m'" :ti="0" :rows="st.dbRows" :height="tH(380)"></wb-legacy-table>
        </el-tab-pane>

      </el-tabs>
    </div>`,
    setup() {
      onMounted(() => { loadBase(); loadTaxCodes(); });
      // 单475 可选时刻列(T3 批1): br 面 wire=tc31Store_1→TC31 aae036 承载 5705/11788 非零(br main.cols
      // :83 已含 aae036=真第二显示槽; aq/ap tc30 无列剔除·at bp03 零承载剔除·pretui_b1_final)。
      const TS_POOL = { "tax|br#0": ["aae036__ts"] };
      const tsAll = (k, base) => base.concat(TS_POOL[k] || []);
      const tsCols = (k, base) => (TS_POOL[k] || []).filter(c => WB.colsOn(k, c, base));
      const tsFmt = (row, column) => { const v = row[String(column.property).slice(0, -4)]; return v ? String(v).replace("T", " ").slice(0, 19) : ""; };
      return { st, runs, imports: IMPORTS, baopan: BAOPAN, heads, mq, fmtCol, dateFmt,
        onFile, pickFile, upload, check, commit, downloadTemplate, mainQuery,
        clearImp, clearBp, clearYear,
        genBaopan, loadBpGrid, compare, loadDb, confirmRow, nobtRow, allConfirm, csv, api , zh: WB.zh, tsAll, tsCols, tsFmt };
    },
  };
})();
