/* 专项登记导入(东软"专项(按需)"五弹窗工作台化): 模板下载 → Excel 上传(/import/sys 落批次)
   → 校验(/proc) → 批次预览 → 提交。五路: 生育补贴 tc04_bp(7列) / 意外险 tc05_bp(9列) /
   特殊情况 tc06_bp(22列) / 个人补退 tc07_bp(4列) / 经济补偿金 td04_bp(10列)。
   与 imports 页(合同批量导入)同构但无单位/协议参数——专项匹配键在 Excel 列内
   (生育按医保编号/意外险按结算单元+保单号/补退与补偿金按身份证+姓名)。
   过程契约: 校验=ace100(+特殊情况另需 aae002 异动年月; 补退/意外险另需 aae011),
   提交=ace100+aae011。 */
(() => {
  const { reactive, ref, onMounted } = Vue;
  const { api } = WB;
  const PKG = "PKG_派遣批量导入.";

  const TABS = [
    { key: "tc04", id: "tc04_bp", label: "生育补贴", sheet: "生育津贴回盘",
      cols: 7, head: 5, check: "PRC_生育补贴校验", commit: "PRC_生育补贴提交",
      gate: ["3"], gmsg: "无可提交数据!",
      page: "td/c/bf 生育补贴(22)", exp: true, // 旧弹窗 tab2 批次表 export=1(tdcbf_dialog_import.jsp:66)
      note: "按医保个人编号匹配合同+费款所属期查重; 列头在第 5 行" },
    { key: "tc05", id: "tc05_bp", label: "意外险", sheet: "意外险",
      cols: 9, head: 1, check: "PRC_意外险导入校验", commit: "PRC_意外险导入提交",
      gate: ["3"], gmsg: "无可提交数据!",
      page: "td/c/bi 意外险(23)", exp: true, // tdcbi_dialog_import.jsp:75 同款导出工具栏
      note: "按结算单元名称+保单号(TB9B)匹配, 已结算月份拒绝; 列头在第 1 行" },
    { key: "tc06", id: "tc06_bp", label: "特殊情况", sheet: "特殊情况说明报盘",
      cols: 22, head: 1, check: "PRC_特殊情况导入校验", commit: "PRC_特殊情况导入提交",
      gate: ["3"], gmsg: "没有符合条件的数据!",
      page: "td/c/aw 特殊情况(21)", exp: true, // tdcaw_dialog_import.jsp:132 同款
      note: "六险种异动情况登记(异动原因/截止年月/调整后基数); 当月社保/医保/公积金已回盘确认则冻结",
      needYm: true, uploadYm: true },
    { key: "tc07", id: "tc07_bp", label: "个人补退", sheet: "个人补退",
      cols: 4, head: 1, check: "PRC_保险补贴导入校验", commit: "PRC_保险补贴导入提交",
      gate: ["3"], gmsg: "无可提交数据!",
      page: "td/d/af 个人补退(28)", exp: true, // tddaf_dialog_import.jsp:69 同款
      note: "单位/个人险金合计两列; 同人已有手补行则整行覆盖(补充数据源 datasource='10'); 校验按 结算单元+姓名+身份证 匹配合同, 结算单元必选",
      uploadYm: true, needMatch: true },
    { key: "td04", id: "td04_bp", label: "补偿金", sheet: "经济补偿金回盘",
      cols: 10, head: 1, check: "PRC_补偿金导入校验", commit: "PRC_补偿金导入提交",
      gate: ["3"], gmsg: "无可提交数据!",
      page: "td/d/x 经济补偿金(27)", // tddx_dialog_imp.jsp export=0 命中——旧侧无批次导出, 不挂
      note: "近12个月收入×补偿月数, 合计自动生成中文大写; 含待通知金; 结算单元必选(落行必填)",
      needSettle: true },
  ];

  const st = reactive({ tab: "tc04", baseErr: "", ym: "", atb930: null, expYm: "" });   // ym=异动/补退年月; atb930=补偿金结算单元; expYm=发放明细导出年月(I031 P2)
  const settleUnits = ref([]);
  const runs = reactive({});
  TABS.forEach(t => { runs[t.key] = reactive({ file: null, ace: null, log: "", rows: [], table: "", busy: false }); });
  const cur = () => TABS.find(x => x.key === st.tab) || TABS[0];

  // 一键流(用户口径: 选 Excel→上传导入→校验 合一个): 选完文件即自动上传, 上传成功自动校验
  function onFile(t, ev) {
    runs[t.key].file = ev.target.files[0] || null;
    ev.target.value = ""; // 允许重选同一文件再次触发 change
    if (runs[t.key].file) upload(t);
  }
  function pickFile(t) {
    if ((t.uploadYm || t.needYm) && !/^\d{6}$/.test(st.ym)) {
      ElementPlus.ElMessage.warning("先填年月(6 位, 如 202611)"); return;
    }
    if ((t.needSettle || t.needMatch) && !st.atb930) {
      ElementPlus.ElMessage.warning("先选结算单元(补偿金落行必填 / 个人补退按其匹配合同)"); return;
    }
    document.getElementById("sfile_" + t.key)?.click();
  }

  function summary(rows) {
    const bad = rows.filter(r => r.ace10a === "2").length;
    return `共 ${rows.length} 行` + (bad ? `, 拒绝 ${bad} 行` : ", 全部通过");
  }

  async function loadBatch(t) {
    const r = runs[t.key];
    if (!r.ace) return;
    try {
      const b = await api.wb("/batch/" + r.ace);
      r.rows = b.rows || []; r.table = b.table || "";
    } catch (e) { r.log += "批次查询失败: " + e.message + "\n"; }
  }

  async function upload(t) {
    const r = runs[t.key];
    if (!r.file) { ElementPlus.ElMessage.warning("先选择模板 Excel"); return; }
    if ((t.uploadYm || t.needYm) && !/^\d{6}$/.test(st.ym)) {
      ElementPlus.ElMessage.warning("先填年月(6 位, 如 202611)"); return;
    }
    if (t.needSettle && !st.atb930) { ElementPlus.ElMessage.warning("补偿金: 先选结算单元(落行必填)"); return; }
    if (t.needMatch && !st.atb930) { ElementPlus.ElMessage.warning("个人补退: 先选结算单元(校验按 结算单元+姓名+身份证 匹配合同)"); return; }
    r.busy = true; r.log = ""; r.rows = [];
    try {
      // 弹窗透传参数(模板列之外): 年月块 tc06/tc07(落行 NOT NULL), 结算单元 td04(atb931 NOT NULL);
      // tc07 needMatch(FB-002 根修, 桥单 087): 校验按批次行 atb930 匹配合同, 结算单元须透传落行
      const params = { aae011: api.store.oper.aae011 };
      if (t.uploadYm || t.needYm) params.aae002 = st.ym;
      if (t.needMatch) params.atb930 = st.atb930;
      if (t.needSettle) {
        const s = settleUnits.value.find(x => x.atb930 === st.atb930);
        Object.assign(params, { atb930: st.atb930, atb931: s ? s.atb931 : "结算单元",
          aab001: s ? s.aab001 : null, atb900: s ? s.atb900 : null });
      }
      const fd = new FormData();
      fd.append("file", r.file);
      fd.append("parameters", JSON.stringify(params));
      const resp = await fetch("/import/sys/" + t.id, { method: "POST", body: fd });
      const j = await resp.json();
      if (!j.succeed) {
        r.log = "导入失败: " + (j.msg || resp.status);
        ElementPlus.ElMessage.error(j.msg || "导入失败");
      } else {
        r.ace = (j.ce10 || [])[0];
        r.log = `导入成功: 批次 ${r.ace}` +
          ((j.errors || []).length ? `, 超长列 ${j.errors.length} 处(前 3: ${j.errors.slice(0, 3).join(" / ")})` : "") +
          "\n" + summary(r.rows.length ? r.rows : []);
        await loadBatch(t);
        await check(t, true); // 一键流: 上传成功自动校验(保留导入日志, 结果追加在后)
      }
    } catch (e) { r.log = "导入异常: " + e.message; }
    r.busy = false;
  }

  async function check(t, keep) {
    const r = runs[t.key];
    if (!r.ace) { ElementPlus.ElMessage.warning("先上传 Excel 生成批次"); return; }
    if (t.needYm && !/^\d{6}$/.test(st.ym)) { ElementPlus.ElMessage.warning("先填异动年月(6 位, 如 202611)"); return; }
    r.busy = true;
    try {
      const body = { ace100: String(r.ace), aae011: api.store.oper.aae011 };
      if (t.needYm) body.aae002 = st.ym;
      await api.proc(PKG + t.check, body);
      await loadBatch(t);
      r.log = (keep && r.log ? r.log + "\n" : "") + "校验完成: " + summary(r.rows) +
        (r.rows.some(x => x.ace10a === "2") ? " — 有拒绝行(见表原因列)" : " — 可提交");
    } catch (e) { r.log = "校验失败: " + e.message; }
    r.busy = false;
  }

  // 旧弹窗 checkIsHave 门(tdcbf:25/tdcbi:26/tdcaw:33/tddaf:32/tddx_imp:26 doCommit):
  // 点击先服务端实数符合行(ace10a='3'), 0 行 → 各弹窗提示语(gmsg, 8 支"无可提交数据!",
  // tc06"没有符合条件的数据!")且不调过程; 过程侧空选集本就静默空转, 门在前端=忠实补齐。
  async function commit(t) {
    const r = runs[t.key];
    if (!r.ace) { ElementPlus.ElMessage.warning("先上传并校验"); return; }
    await loadBatch(t); // 旧门=getCountByHql 点击时实查, 非页面缓存
    if (!(r.rows || []).some(x => t.gate.includes(String(x.ace10a)))) {
      ElementPlus.ElMessage.warning(t.gmsg);
      return;
    }
    try {
      await ElementPlus.ElMessageBox.confirm(
        `提交批次 ${r.ace}(${summary(r.rows)})?\n提交后直接落账(${t.label}), 可在对应查询面核对。`, "专项提交");
    } catch (e) { return; }
    r.busy = true;
    try {
      await api.proc(PKG + t.commit, { ace100: String(r.ace), aae011: api.store.oper.aae011 });
      await loadBatch(t);
      r.log = (r.log || "") + "\n提交完成: " + summary(r.rows);
      ElementPlus.ElMessage.success("提交完成");
    } catch (e) { r.log = (r.log || "") + "\n提交失败: " + e.message; }
    r.busy = false;
  }

  async function downloadTemplate(t) {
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

  async function loadBase() {
    st.ym = new Date().getFullYear() + String(new Date().getMonth() + 1).padStart(2, "0");
    st.expYm = st.ym;
    try { settleUnits.value = (await api.wb("/settle-units")) || []; } catch (e) { /* 保底手选 */ }
    loadHeadsQ();
  }

  // ── 批次表导出(295 T3·I115 P14 族: 旧弹窗 tab2 批次表 toolbar export=1, 四弹窗同族
  // tdcbf:66/tdcbi:75/tdcaw:132/tddaf:69 实锚; tddx_dialog_imp export=0 旧侧无故 td04 不挂) ──
  // 通道同族=lemis 定制 rpc→LemisGridExportMgr CSV; 批次行全量在内存, 导出一件=全量
  // (旧服务端导出=批次 store 全量, 数据面同; 两件合并=形状差申报回执 296)。列=行全字段。
  function batchExport(t) {
    const r = runs[t.key];
    if (!(r.rows || []).length) {
      ElementPlus.ElMessage.warning("无可导出数据，请重新设置查询条件后再导出"); // lemis/rpc.js:767-773 逐字
      return;
    }
    const cols = Object.keys(r.rows[0]);
    api.csvDownload(r.rows, cols, cols.map(c => WB.zh(c)));
  }

  // ── 发放明细导出(295 T3·I031 P2: tddy jsid_print_1 doExp :38-55→specialExport1/module=
  // tddy_export→IOUtilTxt.object2ExcelTd04; 新=285 批 /wb/report-pilot/static-export-td04
  // 样例端点(旧 SQL verbatim·xls 8 列·文件名旧 bug 后值 atb931+aae002+经济补偿金 照抄)。
  // tddy 整页=池④候波未建, 本键面挂补偿金页签=活面先行(行位维持申报)。单选拦文案逐字。 ──
  async function exportTd04() {
    if (!st.atb930) { ElementPlus.ElMessage.warning("请选择结算单元。"); return; }
    if (!/^\d{6}$/.test(st.expYm)) { ElementPlus.ElMessage.warning("先填导出年月(6 位, 如 202611)"); return; }
    const resp = await fetch("/wb/report-pilot/static-export-td04?atb930=" + st.atb930 +
      "&aae002=" + st.expYm + "&aae011=" + encodeURIComponent(api.store.oper.aae011 || ""));
    if (!resp.ok) { ElementPlus.ElMessage.error("导出失败: " + resp.status); return; }
    const m = (resp.headers.get("Content-Disposition") || "").match(/filename\*=UTF-8''([^;]+)/);
    const name = m ? decodeURIComponent(m[1]) : null;
    api.downloadBlob(await resp.blob(), name || "export.xls");
    ElementPlus.ElMessage.success("发放明细已导出");
  }

  // ── 299 池② 查询面四件(A45 扩围宿主面·同参双侧行集对拍见 T3 探针) ──
  // I122 P7: tdcaw tab2 导入查询面(doQuery :90-94 verbatim)——fixed aae100='1' and atc06z='0'
  // (createCondition 第二参直拼串→__fx nn? 非也: 等值件绑参承接); form_2 五条件(aac002 eq/
  // aac003 like〔sqlopera:'like'=%v% 包含=旧同款·单301 T1.1 like 回旧形前系有意差异已勘正〕
  // /atc061 eq/aae002 eq/atc06z eq
  // 〔与 fixed atc06z='0' AND 相乘=恒收敛死件如实照抄〕); grid 23 cells(JSP :61-85 verbatim);
  // resetForm2 :69-73=仅清条件不重查(照抄)。
  // I120 P6: tdcbi 主面 TC05(doQuery :43-52)——六条件(aae002/aac003/aac002/aab004 标准四件
  // 无 sqlopera=eq + qs_atb930 结算单元〔tdba_tb93·新=settleUnits 下拉〕+jsid_aaa030_bz 险金户头
  // 〔qs_aa03·存 aaa030 代码〕); grid 13 named cells(JSP :88-102·另 1 空名 cell 不渲染申报);
  // 必录门不可达(tc05Store_query required=0 实锚)照抄无门; btn_reset 清空 :38-42=仅清条件不重查。
  // I034 P5: tddaf 主面 TC07(doQuery :26-38)——fixed " and  DATASOURCE='10'"(直拼串→__fx 绑参);
  // 条件 aae002/aac003/aac002/qs_atb930; grid 8 named cells(JSP :79-88); 无重置键(旧面同);
  // validate 无 required 项=门不可达照抄。
  // I030 P16-P21: tddx 历史查询弹窗(doQuery :107-113)——七条件(atb931/aab004/aac003/aac002
  // sqlopera:'like'=包含=旧同款·单301 T1.1 like 回旧形前系有意差异已勘正〔JSP :42/:48/:56/:62
  // 实锚〕 + aae114 ac11DATA 码表〔JS :1-19 verbatim 0=未确认/
  // 1=已确认·源级锚可译〕+ aae036 '>='/'<+'); grid 23 cells(JSP :100-124 verbatim);
  // doReset :102-106=清条件+清网格不重查; 删除(doDel :15-44·物理 DELETE=铁律8 §五池)/打印两键
  // (doPrint :46-70/doPrint1 :72-100·reportId 10fdedb7/0d265e32=报表引擎池 P12/P15 宿主键面
  // 候宿主批, 291 批通道面已接备查)三键 disabled 注记挂账不硬做(单299 边界)。
  const QCOLS = {
    tc06: ["aac002", "aac003", "atc061", "aae002", "atc062", "atc063", "atc064", "atc065", "atc066",
      "atc067", "atc06a", "atc06b", "atc06c", "atc06d", "atc06e", "atc06f", "aaa301", "aaa302",
      "aaa303", "aaa304", "aaa305", "aaa306", "aae013"],
    tc05: ["aac003", "aac002", "atc051", "atc052", "atc053", "atc05z", "aaa031", "atb931", "aab004",
      "aae019", "aae020", "aae036"],
    tc07: ["aae002", "aac003", "aac002", "bba200", "baa200", "aae019", "aae020", "aae036"],
  };
  const TDX_COLS = ["aac003", "aac002", "aac004", "aae114", "atd043", "atd04c", "atd042", "atd045",
    "atd041", "atd046", "atd044", "atb931", "aab004", "atc90b", "atc90i", "bbb001", "aae119",
    "aae120", "aae136", "aae013", "aae019", "aae020", "aae036"];
  const q = reactive({
    tc06: { aac002: "", aac003: "", atc061: "", aae002: "", rows: [], busy: false, page: 1, total: 0, pageSize: 10 },
    tc05: { aae002: "", aac003: "", aac002: "", aab004: "", atb930: null, aaa030: null,
      rows: [], busy: false, page: 1, total: 0, pageSize: 10 },
    tc07: { aae002: "", aac003: "", aac002: "", atb930: null,
      rows: [], busy: false, page: 1, total: 0, pageSize: 10 },
  });
  const headsQ = ref([]); // tc05 户头下拉(/wb/aaa030s, 旧 qs_aa03 QS 同源档案)
  const tdx = reactive({ open: false, busy: false, atb931: "", aab004: "", aac003: "", aac002: "",
    aae114: "", d1: "", d2: "", rows: [], page: 1, total: 0, pageSize: 10 });
  function tdxToday() { const d = new Date(); return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); }
  function tdxPlus1(s) { const d = new Date(s + "T00:00:00"); d.setDate(d.getDate() + 1);
    return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); }

  function _fxLoad(req, store, conds, r, page, size) {
    r.page = page || r.page || 1; if (size) r.pageSize = size;
    const ok = conds.filter(x => x.v !== "" && x.v != null);
    const p = { store, page: String(r.page), pageSize: String(r.pageSize || 10) };
    if (ok.length) p.__fx = JSON.stringify(ok);
    r.busy = true;
    api.iquery(req, p).then(resp => {
      r.rows = resp.rows || []; r.total = resp.totalCount || 0; r.busy = false;
    }).catch(e => { ElementPlus.ElMessage.error(e.message); r.busy = false; });
  }
  function q06Load(page, size) {
    _fxLoad("REQ-tdcaw_cont-tc06Store-query", "tc06Store_grid", [
      { c: "aae100", o: "eq", v: "1" }, { c: "atc06z", o: "eq", v: "0" },
      { c: "aac002", o: "eq", v: String(q.tc06.aac002 || "") },
      { c: "aac003", o: "like", v: String(q.tc06.aac003 || "") },
      { c: "atc061", o: "eq", v: String(q.tc06.atc061 || "") },
      { c: "aae002", o: "eq", v: String(q.tc06.aae002 || "") },
    ], q.tc06, page, size);
  }
  function q06Reset() { q.tc06.aac002 = ""; q.tc06.aac003 = ""; q.tc06.atc061 = ""; q.tc06.aae002 = ""; } // resetForm2 :69-73 仅清不重查
  function q05Load(page, size) {
    _fxLoad("REQ-2b927311ceb045b2a18135e862d6873d", "tc05Store_grid", [
      { c: "aae002", o: "eq", v: String(q.tc05.aae002 || "") },
      { c: "aac003", o: "eq", v: String(q.tc05.aac003 || "") },
      { c: "aac002", o: "eq", v: String(q.tc05.aac002 || "") },
      { c: "aab004", o: "eq", v: String(q.tc05.aab004 || "") },
      { c: "atb930", o: "eq", v: q.tc05.atb930 == null ? "" : String(q.tc05.atb930) },
      { c: "aaa030", o: "eq", v: q.tc05.aaa030 == null ? "" : String(q.tc05.aaa030) },
    ], q.tc05, page, size);
  }
  function q05Reset() { Object.assign(q.tc05, { aae002: "", aac003: "", aac002: "", aab004: "", atb930: null, aaa030: null }); } // resetForm :38-42 仅清不重查
  function q07Load(page, size) {
    _fxLoad("REQ-485a36bea8db48228fd17df200068f48", "tc07Store_grid", [
      { c: "datasource", o: "eq", v: "10" }, // doQuery :27 固定串 " and  DATASOURCE='10'" 绑参承接
      { c: "aae002", o: "eq", v: String(q.tc07.aae002 || "") },
      { c: "aac003", o: "eq", v: String(q.tc07.aac003 || "") },
      { c: "aac002", o: "eq", v: String(q.tc07.aac002 || "") },
      { c: "atb930", o: "eq", v: q.tc07.atb930 == null ? "" : String(q.tc07.atb930) },
    ], q.tc07, page, size);
  }
  // tddx 历史查询弹窗(旧 page_init 无自动查询→开窗不查, 点查询才查=照抄)
  function tdxOpen() { tdx.open = true; }
  function tdxLoad(page, size) {
    _fxLoad("REQ-470a33091c684a4b80e2f943a8297c44", "td04Store_L", [
      { c: "atb931", o: "like", v: String(tdx.atb931 || "") },
      { c: "aab004", o: "like", v: String(tdx.aab004 || "") },
      { c: "aac003", o: "like", v: String(tdx.aac003 || "") },
      { c: "aac002", o: "like", v: String(tdx.aac002 || "") },
      { c: "aae114", o: "eq", v: String(tdx.aae114 || "") },
      { c: "aae036", o: "ge", v: tdx.d1 || "" },
      { c: "aae036", o: "lt", v: tdx.d2 ? tdxPlus1(tdx.d2) : "" }, // '<+'=含截止日全天(unieap DataStore :203-205 vts+1day 再 <)
    ], tdx, page, size);
  }
  function tdxReset() { // doReset :102-106 verbatim: 清条件+清网格, 不重查
    Object.assign(tdx, { atb931: "", aab004: "", aac003: "", aac002: "", aae114: "", d1: "", d2: "",
      rows: [], total: 0, page: 1 });
  }
  async function loadHeadsQ() {
    if (headsQ.value.length) return;
    try { headsQ.value = (await api.wb("/aaa030s")) || []; } catch (e) { /* 保底空 */ }
  }

  WB.pages.special = {
    template: `
    <div class="page">
      <h4>专项(按需)登记 · 五路批量导入 <span style="font-weight:400;font-size:12px;color:#909399">
        (东软 td/c·td/d 专项弹窗; 匹配键都在 Excel 列内, 无需先选单位; 校验→全过→提交)</span></h4>
      <el-tabs v-model="st.tab">
        <el-tab-pane v-for="t in tabs" :key="t.key" :name="t.key"
                     :label="t.label + '(' + t.cols + '列)'">
          <div style="margin:6px 0">
            <wb-dsf-tip :menu="'专项(按需)'" :page="t.page" area="导入弹窗" btn="模板下载"
              :note="'东软: 专项弹窗[模板下载]键; 新系统由 sys_import_mapping 反向生成 xlsx, 列头在第 ' + t.head + ' 行'">
              <el-button size="small" @click="downloadTemplate(t)">下载模板</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip :menu="'专项(按需)'" :page="t.page" area="导入弹窗" btn="上传导入"
              note="东软: 弹窗[导入]键 → 通用导入引擎; 新系统 POST /import/sys/{模板号}, 批次行入 TC04/05/06/07_BP·TD04_BP; 选文件即自动上传+自动校验(一键)">
              <input type="file" accept=".xls,.xlsx" style="display:none"
                     :id="'sfile_' + t.key" @change="ev => onFile(t, ev)"/>
              <el-button size="small" type="primary" plain @click="pickFile(t)">选择 Excel 上传并校验</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip :menu="'专项(按需)'" :page="t.page" area="导入弹窗" btn="校验"
              :note="t.check + (t.needYm ? '(需异动年月 aae002)' : '') + ' — 逐行匹配/查重, 结果写回批次行 ace10a'">
              <el-button size="small" type="warning" plain :disabled="!runs[t.key].ace || runs[t.key].busy"
                         @click="check(t)">校验</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip :menu="'专项(按需)'" :page="t.page" area="导入弹窗" btn="提交"
              :note="t.commit + ' — ' + t.note">
              <el-button size="small" type="danger" plain :disabled="!runs[t.key].ace || runs[t.key].busy"
                         @click="commit(t)">提交</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.exp" :menu="'专项(按需)'" :page="t.page" area="批次表" btn="导出"
              note="东软: 弹窗 tab2 批次表[导出]工具栏(本弹窗 JSP export=1; 下拉两件→lemis 定制 rpc→LemisGridExportMgr CSV)→GBK CSV; 新: 批次行全量在内存, 导出一件=全量 CSV(UTF-8 BOM 有意差异·文件名 verbatim export.csv·列=批次行全字段)">
              <el-button size="small" type="success" plain @click="batchExport(t)">导出</el-button>
            </wb-dsf-tip>
            <span style="margin-left:8px" v-if="runs[t.key].file">{{ runs[t.key].file.name }}</span>
          </div>
          <el-form inline v-if="t.needYm || t.uploadYm || t.needSettle" label-width="110px" @submit.prevent>
            <el-form-item v-if="t.needYm || t.uploadYm" :label="t.key === 'tc06' ? '异动年月' : '补退年月'">
              <el-input v-model="st.ym" placeholder="6 位, 如 202611" style="width:130px"/>
              <span class="kv" v-if="t.needYm">  该月社保/医保/公积金已回盘确认时, 校验按冻结规则拒绝</span>
            </el-form-item>
            <el-form-item v-if="t.needSettle || t.needMatch" :label="t.needMatch ? '结算单元(匹配合同)' : '结算单元'">
              <el-select v-model="st.atb930" filterable placeholder="选结算单元" style="width:240px">
                <el-option v-for="s in settleUnits" :key="s.atb930" :value="s.atb930"
                           :label="s.atb930 + ' ' + s.atb931"/>
              </el-select>
            </el-form-item>
            <el-form-item v-if="t.needSettle" label="发放明细导出">
              <el-input v-model="st.expYm" placeholder="导出年月 6 位" style="width:120px"/>
              <wb-dsf-tip menu="人才派遣管理›派遣费用管理›经济补偿金清单/发放表" page="td/d/y tddy_cont" area="主面按钮" btn="发放明细"
                note="东软: tddy jsid_print_1 doExport→specialExport1(module=tddy_export)→IOUtilTxt.object2ExcelTd04(atb930+aae002, 单选拦「请选择结算单元。」·文件名旧 bug 后值 atb931+aae002+经济补偿金); 新=285 批 /wb/report-pilot/static-export-td04 样例端点(旧 SQL verbatim·xls), tddy 整页=池④候波未建, 本键面先行挂补偿金页签(行位维持)">
                <el-button size="small" type="success" plain @click="exportTd04">导出发放明细</el-button>
              </wb-dsf-tip>
            </el-form-item>
            <el-form-item v-if="t.key === 'td04'" label="历史数据">
              <wb-dsf-tip menu="人才派遣管理›派遣费用管理›经济补偿金(27)" page="td/d/x tddx_cont" area="主面工具栏" btn="历史查询"
                note="东软: tddx_cont.js 工具栏「历史查询」→window.open(tddx_dialog_query.jsp)弹窗七条件查询 TD04; 新=页内 el-dialog 同条件(299 池② I030 P16-P21)">
                <el-button size="small" plain @click="tdxOpen">历史查询</el-button>
              </wb-dsf-tip>
            </el-form-item>
          </el-form>
          <div class="kv">{{ t.note }}</div>
          <pre class="log" v-if="runs[t.key].log">{{ runs[t.key].log }}</pre>
          <!-- tc06 导入查询面(299 池② I122 P7: 旧 tdcaw tab2·doQuery :90-94) -->
          <template v-if="t.key === 'tc06'">
            <h4 style="margin-top:12px">特殊情况查询 (旧 tdcaw tab2 导入查询面 · 23 列)</h4>
            <el-form inline size="small" @submit.prevent>
              <el-form-item label="公民身份号码">
                <el-input v-model="q.tc06.aac002" clearable style="width:160px" @keyup.enter="q06Load(1)"/>
              </el-form-item>
              <el-form-item label="姓名">
                <el-input v-model="q.tc06.aac003" clearable style="width:120px" @keyup.enter="q06Load(1)"/>
              </el-form-item>
              <el-form-item label="异动原因">
                <el-input v-model="q.tc06.atc061" clearable style="width:120px" placeholder="代码"/>
              </el-form-item>
              <el-form-item label="是否锁定">
                <el-input disabled value="0(固定)" style="width:110px"/>
              </el-form-item>
              <el-form-item label="异动年月">
                <el-input v-model="q.tc06.aae002" clearable placeholder="6 位" style="width:110px" @keyup.enter="q06Load(1)"/>
              </el-form-item>
              <wb-dsf-tip menu="专项(按需)" :page="t.page" area="tab2 导入查询面" btn="查询"
                note="旧 doQuery tdcaw_cont.js :90-94: fixed aae100='1' and atc06z='0' 直拼串→__fx 绑参承接; 姓名 like 包含=旧同款(单301 T1.1 like 回旧形; 前系有意差异已勘正); REQ-tdcaw_cont-tc06Store-query 同号直用; 是否锁定下拉与 fixed '0' AND 相乘=恒收敛死件如实照抄(旧件不删)">
                <el-button type="primary" size="small" :loading="q.tc06.busy" @click="q06Load(1)">查询</el-button>
              </wb-dsf-tip>
              <el-button size="small" @click="q06Reset()">重置</el-button>
            </el-form>
            <el-table :data="q.tc06.rows" size="small" border :height="tH(260)" style="margin-top:4px">
              <el-table-column v-for="c in QCOLS.tc06" :key="c" :prop="c" min-width="105" show-overflow-tooltip>
                <template #header>
                  <div style="line-height:1.15;padding:1px 0">
                    <div>{{ zh(c) }}</div>
                    <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                  </div>
                </template>
              </el-table-column>
            </el-table>
            <wb-pager :page="q.tc06.page" :page-size="q.tc06.pageSize" :total="q.tc06.total"
              hint="码表转译列(异动情况六险种系)显示原值=296 先例族" @change="(p, s) => q06Load(p, s)"/>
          </template>
          <!-- tc05 主面查询(299 池② I120 P6: 旧 tdcbi 主面·doQuery :43-52) -->
          <template v-if="t.key === 'tc05'">
            <h4 style="margin-top:12px">意外险主面查询 (旧 tdcbi 主面 · TC05)</h4>
            <el-form inline size="small" @submit.prevent>
              <el-form-item label="费用收取年月">
                <el-input v-model="q.tc05.aae002" clearable placeholder="6 位" style="width:110px" @keyup.enter="q05Load(1)"/>
              </el-form-item>
              <el-form-item label="姓名">
                <el-input v-model="q.tc05.aac003" clearable style="width:110px" @keyup.enter="q05Load(1)"/>
              </el-form-item>
              <el-form-item label="公民身份号码">
                <el-input v-model="q.tc05.aac002" clearable style="width:160px" @keyup.enter="q05Load(1)"/>
              </el-form-item>
              <el-form-item label="结算单元">
                <el-select v-model="q.tc05.atb930" filterable clearable placeholder="选结算单元" style="width:220px">
                  <el-option v-for="s in settleUnits" :key="s.atb930" :value="String(s.atb930)"
                             :label="s.atb930 + ' ' + s.atb931"/>
                </el-select>
              </el-form-item>
              <el-form-item label="单位名称">
                <el-input v-model="q.tc05.aab004" clearable style="width:160px" @keyup.enter="q05Load(1)"/>
              </el-form-item>
              <el-form-item label="险金户头名称">
                <el-select v-model="q.tc05.aaa030" filterable clearable placeholder="选险金户头" style="width:200px">
                  <el-option v-for="h in headsQ" :key="h.aaa030" :value="String(h.aaa030)"
                             :label="h.aaa030 + ' ' + (h.aaa031 || '')"/>
                </el-select>
              </el-form-item>
              <wb-dsf-tip menu="专项(按需)" :page="t.page" area="主页面板" btn="查询"
                note="旧 doQuery tdcbi_cont.js :43-52: 六条件(四标准件无 sqlopera=eq + qs_atb930 结算单元〔tdba_tb93〕+ 险金户头〔qs_aa03·存 aaa030 代码〕); 必录门不可达(required=0 实锚); REQ-2b927311 同号直用; QS→下拉=形态改铸(I032/I014 同族·任务可达等价申报)">
                <el-button type="primary" size="small" :loading="q.tc05.busy" @click="q05Load(1)">查询</el-button>
              </wb-dsf-tip>
              <el-button size="small" @click="q05Reset()">清空</el-button>
            </el-form>
            <el-table :data="q.tc05.rows" size="small" border :height="tH(260)" style="margin-top:4px">
              <el-table-column v-for="c in QCOLS.tc05" :key="c" :prop="c" min-width="105" show-overflow-tooltip>
                <template #header>
                  <div style="line-height:1.15;padding:1px 0">
                    <div>{{ zh(c) }}</div>
                    <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                  </div>
                </template>
              </el-table-column>
            </el-table>
            <wb-pager :page="q.tc05.page" :page-size="q.tc05.pageSize" :total="q.tc05.total"
              hint="旧 JSP 显式 cells 13+1 空名(空名 cell 不渲染·申报); 册面 29 列=store 元数据列数口径" @change="(p, s) => q05Load(p, s)"/>
          </template>
          <!-- tc07 主面查询(299 池② I034 P5: 旧 tddaf 主面·doQuery :26-38) -->
          <template v-if="t.key === 'tc07'">
            <h4 style="margin-top:12px">个人补退主面查询 (旧 tddaf 主面 · TC07 手补数据源)</h4>
            <el-form inline size="small" @submit.prevent>
              <el-form-item label="结算年月">
                <el-input v-model="q.tc07.aae002" clearable placeholder="6 位" style="width:110px" @keyup.enter="q07Load(1)"/>
              </el-form-item>
              <el-form-item label="姓名">
                <el-input v-model="q.tc07.aac003" clearable style="width:110px" @keyup.enter="q07Load(1)"/>
              </el-form-item>
              <el-form-item label="公民身份号码">
                <el-input v-model="q.tc07.aac002" clearable style="width:160px" @keyup.enter="q07Load(1)"/>
              </el-form-item>
              <el-form-item label="结算单元名称">
                <el-select v-model="q.tc07.atb930" filterable clearable placeholder="选结算单元" style="width:220px">
                  <el-option v-for="s in settleUnits" :key="s.atb930" :value="String(s.atb930)"
                             :label="s.atb930 + ' ' + s.atb931"/>
                </el-select>
              </el-form-item>
              <wb-dsf-tip menu="专项(按需)" :page="t.page" area="主页面板" btn="查询"
                note="旧 doQuery tddaf_cont.js :26-38: fixed「 and  DATASOURCE='10'」直拼串(手补数据源)→__fx 绑参承接; REQ-485a36be 同号直用; 无重置键=旧面同; validate 无 required=门不可达照抄">
                <el-button type="primary" size="small" :loading="q.tc07.busy" @click="q07Load(1)">查询</el-button>
              </wb-dsf-tip>
            </el-form>
            <el-table :data="q.tc07.rows" size="small" border :height="tH(260)" style="margin-top:4px">
              <el-table-column v-for="c in QCOLS.tc07" :key="c" :prop="c" min-width="105" show-overflow-tooltip>
                <template #header>
                  <div style="line-height:1.15;padding:1px 0">
                    <div>{{ zh(c) }}</div>
                    <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                  </div>
                </template>
              </el-table-column>
            </el-table>
            <wb-pager :page="q.tc07.page" :page-size="q.tc07.pageSize" :total="q.tc07.total"
              hint="旧 JSP 显式 cells 8+1 空名(空名 cell 不渲染·申报)" @change="(p, s) => q07Load(p, s)"/>
          </template>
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
              <el-table-column prop="ace10b" label="原因" min-width="200" show-overflow-tooltip/>
            </el-table>
          </template>
        </el-tab-pane>
      </el-tabs>
      <!-- td04 历史查询弹窗(299 池② I030 P16-P21: 旧 tddx_dialog_query.jsp 七条件·doQuery tddx_dialog_query.js) -->
      <el-dialog v-model="tdx.open" title="历史查询 (旧 tddx 弹窗 · TD04 发放明细)" width="92%" top="4vh">
        <el-form inline size="small" @submit.prevent>
          <el-form-item label="结算单元">
            <el-input v-model="tdx.atb931" clearable style="width:130px" placeholder="名称模糊"/>
          </el-form-item>
          <el-form-item label="单位名称">
            <el-input v-model="tdx.aab004" clearable style="width:140px"/>
          </el-form-item>
          <el-form-item label="姓名">
            <el-input v-model="tdx.aac003" clearable style="width:110px"/>
          </el-form-item>
          <el-form-item label="公民身份号码">
            <el-input v-model="tdx.aac002" clearable style="width:160px"/>
          </el-form-item>
          <el-form-item label="确认状态">
            <el-select v-model="tdx.aae114" clearable placeholder="全部" style="width:120px">
              <el-option label="未确认" value="0"/>
              <el-option label="已确认" value="1"/>
            </el-select>
          </el-form-item>
          <el-form-item label="经办日期 从">
            <el-date-picker v-model="tdx.d1" type="date" value-format="YYYY-MM-DD" style="width:130px"/>
          </el-form-item>
          <el-form-item label="至">
            <el-date-picker v-model="tdx.d2" type="date" value-format="YYYY-MM-DD" style="width:130px"/>
          </el-form-item>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理›经济补偿金(27)" page="td/d/x tddx_cont" area="历史查询弹窗" btn="查询"
            note="旧 doQuery tddx_dialog_query.js: 四文本件 sqlopera:'like'=包含(JSP :42/:48/:56/:62 实锚·单301 T1.1 like 回旧形后=旧同款)+aae114 eq+aae036 ge/lt(旧 <+ 客户端+1 天→新 lt(d2+1day) 同形); REQ-470a33091c684a4b80e2f943a8297c44/td04Store_L 同号直用; 码表 aae114 0=未确认/1=已确认(tddx_dialog_query.js:1-19 ds4 源级锚)">
            <el-button type="primary" size="small" :loading="tdx.busy" @click="tdxLoad(1)">查询</el-button>
          </wb-dsf-tip>
          <el-button size="small" @click="tdxReset()">重置</el-button>
          <el-button size="small" @click="tdx.open = false">关闭</el-button>
          <el-button size="small" type="danger" disabled>删除</el-button>
          <el-button size="small" disabled>打印确认单</el-button>
          <el-button size="small" disabled>打印协议书</el-button>
          <span class="kv">删除(旧=TD04 物理 DELETE 铁律8 §五池)/打印两键(reportId 10fdedb7·0d265e32 宿主键面)=299 挂账不硬做, 候宿主批</span>
        </el-form>
        <el-table :data="tdx.rows" size="small" border :height="tH(400)">
          <el-table-column v-for="c in TDX_COLS" :key="c" :prop="c" min-width="105" show-overflow-tooltip>
            <template #header>
              <div style="line-height:1.15;padding:1px 0">
                <div>{{ zh(c) }}</div>
                <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
              </div>
            </template>
          </el-table-column>
        </el-table>
        <wb-pager :page="tdx.page" :page-size="tdx.pageSize" :total="tdx.total"
          hint="码表转译列(aac004/atd04c/aae119 等 codelist)显示原值=296 先例族; 旧 setPageSize(-1) 全量→分页=形制差异申报" @change="(p, s) => tdxLoad(p, s)"/>
      </el-dialog>
    </div>`,
    setup() {
      onMounted(loadBase);
      return { st, runs, tabs: TABS, cur, settleUnits,
        onFile, pickFile, upload, check, commit, downloadTemplate, batchExport, exportTd04, api,
        q, QCOLS, TDX_COLS, tdx, headsQ, tdxOpen, tdxLoad, tdxReset,
        q06Load, q06Reset, q05Load, q05Reset, q07Load, zh: WB.zh };
    },
  };
})();
