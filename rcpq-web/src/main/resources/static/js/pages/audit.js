/* 审核台(审批角色·审核链三页工作台化, 桥单 20261201-071): 员工信息审核(tdbd_cont)/
   协议信息审核(tdad_cont)/审核信息处理(tdae_cont)——docs/legacy/角色界面清单/审批.md 逐键接线。
   审核动作走 B6-1 的 COMFIRM_SH 分派器(/proc/PKG_RCPQ.PRC_COMFIRM_SH): atb910 逗号批量,
   按 TB91.ATB911 17 支分派(11/12/13/14 协议族, 20/21/22/24/25/26 员工族, 31/32/35/41/42/51
   报增报减退费族), 尾链 TB91 盖章(atb912 恒'3'——PRM_ATB912 死参, 故"批量审核不通过"无
   分派器通路, 渲染+tip 未接线)。
   行级单笔审核按 ATB911 路由子页弹窗(数据实证: PG tb91 存量 11/13/14/20/21/23/25/26;
   23=员工终止走 PRC_员工终止审核_批量(单键=旧单件 PRC_员工终止审核 等价), 不在分派器)。
   查询腿 = GET /interaction/{REQ...-Q} → QueryExecutor 等值+前缀 LIKE(page 10 行/页);
   日期区间参数旧端为 aae036 起止对, 等值通道不生效——tip 注明。
   子页弹窗保存逐键对齐审批.md: doNew/doCbSh/doJbbg/doRenewAll/doJsdy(状态机 8 方法路由)+
   tc90Store-Save(update 通道)+PRC_员工终止审核_批量(+12 单笔走分派器=PRC_协议续签审核等价)。
   批量审核不通过/错误数据删除/打印生活补助表: 后端无在册通路, 键渲染+tip 未接线(零新增后端)。 */
(() => {
  const { ref, reactive, onMounted } = Vue;
  const { api } = WB;
  const { ElMessage, ElMessageBox } = ElementPlus;
  const SH = "PKG_RCPQ.PRC_COMFIRM_SH";

  // ATB911/ATB912 码表不在 AA10(空), 本地常量=数据实证值域+审批.md 语义
  const T911 = { "11": "新签协议审核", "12": "续签协议审核", "13": "变更协议审核", "14": "终/中止协议审核",
    "20": "新增员工审核", "21": "员工变更审核", "22": "员工续签审核", "23": "员工终止审核",
    "24": "调转二级单位审核", "25": "基本信息变更审核", "26": "调转结算单元审核",
    "31": "社保报增审核", "32": "社保报减审核", "35": "工伤报增审核", "41": "公积金报增审核",
    "42": "公积金报减审核", "51": "退费审核", "52": "医保报减审核" };
  const T912 = { "1": "未提交", "2": "待审核", "3": "审核通过", "4": "审核不通过" };

  // 子页弹窗路由(逐键对齐审批.md 子页按键→接口; q=[REQ码, store, 行键→查询参数名])
  const DLGS = {
    "20": { t: "新签员工审核 (xinqsh)", page: "td/b/d tdbd_dialog_xinqsh",
      q: [["REQ-tdbd_dialog_xinqsh-tc90Store-Q", "tc90Store", { atc900: "atb91z" }]],
      save: { code: "REQ-tdbd_dialog_xinqsh-save", kind: "doNew", label: "保存(doNew)" } },
    "21": { t: "员工变更审核 (cbsh)", page: "td/b/d tdbd_dialog_cbsh",
      q: [["REQ-0f6deae5192145b1a2f6e8a72a1bf9bf", "tc92Store", { atc920: "atb91z" }]],
      save: { code: "REQ-b51805f78fbe49c2a18f52a569d36fc7", kind: "doCbSh", label: "保存(doCbSh)" } },
    "22": { t: "员工续签审核 (renewall)", page: "td/b/d tdbd_dialog_renewall",
      q: [["REQ-tdbd_dialog_renewall-query", "tb91Store", { atb910: "atb910" }]],
      save: { code: "REQ-tdbd_dialog_renewall-save", kind: "doRenewAll", label: "保存(doRenewAll)" } },
    "23": { t: "员工终止审核 (zhongzhi_sh)", page: "td/b/d tdbd_dialog_zhongzhi_sh",
      q: [["REQ-a2095f1b762c465a88d08355f0a49614", "tc90Store", { atc900: "atb91z" }]],
      save: { kind: "proc", label: "保存(员工终止审核)" } },
    "24": { t: "调转二级单位审核 (ygdzsh)", page: "td/b/d tdbd_dialog_ygdzsh",
      q: [["REQ-tdbd_dialog_ygdzsh-tc90Store-Q", "tc90Store", { atc900: "atb91z" }]],
      save: { code: "REQ-tdbd_dialog_ygdzsh-tc90Store-Save", kind: "update", label: "保存(update)" } },
    "25": { t: "基本信息变更审核 (jbbgsh)", page: "td/b/d tdbd_dialog_jbbgsh",
      q: [["REQ-tdbd_dialog_jbbgsh-query", "tb91Store", { atb910: "atb910" }]],
      save: { code: "REQ-f6dcdbe7e8d14efab9ff23267cf8316d", kind: "doJbbg", label: "保存(doJbbg)" } },
    "26": { t: "调转结算单元审核 (dzjsdy)", page: "td/b/d tdbd_dialog_dzjsdy",
      q: [["REQ-3a8e273a00af485eb8a70895bcd4fb2c", "tb91Store", { atb910: "atb910" }]],
      save: { code: "REQ-0ccf1c0a605441129e959bd90d155be7", kind: "doJsdy", label: "保存(doJsdy)" } },
    "X": { t: "员工续签审核 (xuqsh)", page: "td/b/d tdbd_dialog_xuqsh",
      q: [["REQ-tdbd_dialog_xuqsh-tc90Store-Q", "tc90Store", { atc900: "atb91z" }]],
      save: { code: "REQ-tdbd_dialog_xuqsh-tc90Store-Save", kind: "update", label: "保存(update)" } },
    "B": { t: "员工变更审核 (bgsh)", page: "td/b/d tdbd_dialog_bgsh",
      q: [["REQ-4cc016388145489591ba495440abb522", "tc92Store", { atc920: "atb91z" }]],
      save: { code: "REQ-1d7d5f25ee0e42488fb1d37de84f3b98", kind: "doCbSh", label: "保存(doCbSh)" } },
  };

  const st = reactive({
    tab: "tdbd",
    f: { atb911: "", atb912: "2", aab00e: "", atb931: "", aac002: "", aac003: "", aae00a: "", aaa031: "" },
    rows: [], sel: [], busy: false, page: 1, total: 0, pageSize: 10,
    f2: { atb911: "", atb912: "2", aae019: "", aab004: "" },
    rows2: [], sel2: [], busy2: false, page2: 1, total2: 0, size2: 10,
    f3: { atb911: "", atb912: "3", aae019: "", aab004: "" },
    rows3: [], sel3: [], busy3: false, page3: 1, total3: 0, size3: 10,
    rows3: [], sel3: [], busy3: false,
    dlg: null, dlgRows: {}, dlgForm: { atb913: "", aae013: "" }, dlgBusy: false,
  });

  function qs(o) {
    const u = new URLSearchParams();
    for (const [k, v] of Object.entries(o || {})) if (v !== "" && v != null) u.set(k, v);
    return u.toString();
  }
  /** 查询腿: GET /interaction/{REQ-Q} → QueryExecutor(等值+前缀, 10 行/页) */
  async function iquery(code, params) {
    const q = qs(params);
    return api.get("/interaction/" + encodeURIComponent(code) + (q ? "?" + q : ""));
  }
  const stamp91 = (row, extra) => Object.assign({
    atb910: row.atb910, atb91z: row.atb91z, atb911: row.atb911, atb912: "3",
    bae036: api.nowLocal(), ...api.operBae(),
  }, extra || {});

  // ── tdbd 员工信息审核 ──
  // page 参数接 QueryExecutor 原生分页(排序=主键升序同旧系统, 新行在尾页; 找新提交行用 身份证/姓名/类别 过滤)
  async function load(page, size) {
    st.page = page || 1; if (size || !st.pageSize) st.pageSize = size || 10; st.busy = true; st.sel = [];
    try {
      const r = await iquery("REQ-tdbd_cont-tb91Store-Q",
        Object.assign({ store: "v_tc90_tb91Store_L", page: String(st.page), pageSize: String(st.pageSize) }, st.f));
      st.rows = r.rows || [];
      st.total = r.totalCount || 0;
      if (st.page > 1 && !st.rows.length) { st.page = 1; load(); }
    } catch (e) { ElMessage.error("查询失败: " + e.message); }
    st.busy = false;
  }
  function clearF() { Object.keys(st.f).forEach(k => { st.f[k] = ""; }); st.f.atb912 = "2"; st.page = 1; }

  async function batchPass() {
    const keys = st.sel.map(r => r.atb910);
    if (!keys.length) return ElMessage.warning("先勾选待审行");
    try {
      await ElMessageBox.confirm(`批量审核通过 ${keys.length} 行(分派器按 ATB911 分支处理+TB91 盖章)。确认?`,
        "批量审核通过", { type: "warning" });
    } catch (e) { return; }
    try {
      const r = await api.proc(SH, Object.assign({ atb910: keys.join(","), atb912: "3" }, api.operAae()));
      ElMessage.success(`批量审核完成: appCode=${r.appCode}`);
      load();
    } catch (e) { ElMessage.error("批量审核失败: " + e.message); }
  }

  async function terminateCancle(row) {
    try {
      await ElMessageBox.confirm(`撤销合同终止: 回退 TB91(${row.atb910}) 对应终止审核。确认?`, "撤销合同终止",
        { type: "warning" });
    } catch (e) { return; }
    try {
      await api.interaction("REQ-4b4e484807574d7ca2c0a3ff534f1f77",
        { tb91: { atb910: row.atb910, atb91z: row.atb91z, atb911: row.atb911 },
          atb910: row.atb910, atb911: row.atb911 });
      ElMessage.success("已撤销合同终止");
      load();
    } catch (e) { ElMessage.error("撤销失败: " + e.message); }
  }

  // ── 弹窗(单笔审核/行双击) ──
  async function openDlg(row, key) {
    const d = DLGS[key] || DLGS[row.atb911] || DLGS["23"];
    st.dlg = { key: DLGS[key] ? key : row.atb911, d, row, tab: "tdbd" };
    st.dlgRows = {}; st.dlgForm = { atb913: row.atb913 || "", aae013: "" };
    for (const [code, store, pkmap] of d.q) {
      const p = { store };
      for (const [rk, qk] of Object.entries(pkmap)) p[qk] = row[rk];
      try {
        const r = await iquery(code, p);
        st.dlgRows[store] = (r.rows || [])[0] || null;
      } catch (e) { st.dlgRows[store] = null; }
    }
  }
  async function saveDlg() {
    const { d, row } = st.dlg;
    const s = d.save;
    st.dlgBusy = true;
    try {
      if (s.kind === "proc") { // 员工终止审核: 批量过程单键=旧单件等价; 信封={code,msg} 异形(021 波), 裸 post
        const r = await api.post("/proc/" + encodeURIComponent("PKG_人才派遣.PRC_员工终止审核_批量"),
          { atb910: String(row.atb910), aae011: api.store.oper.aae011 });
        if (r.code !== 1) throw new Error(r.msg || ("code=" + r.code));
      } else if (s.kind === "doNew") {
        await api.interaction(s.code, {
          tc90: st.dlgRows["tc90Store"] || { atc900: row.atb91z },
          tb91: stamp91(row, { atb913: st.dlgForm.atb913, aae013: st.dlgForm.aae013 || null }),
        });
      } else if (s.kind === "doCbSh") {
        await api.interaction(s.code, {
          atc900: row.atb91z, tb91: stamp91(row, { atb913: st.dlgForm.atb913 }),
          tc92: st.dlgRows["tc92Store"] || {},
        });
      } else if (s.kind === "doJbbg") {
        await api.interaction(s.code, {
          tc92: st.dlgRows["tc92Store"] || {}, tb91: stamp91(row, { atb913: st.dlgForm.atb913 }),
        });
      } else if (s.kind === "doRenewAll") {
        await api.interaction(s.code, { new: [], tb91: stamp91(row, { atb913: st.dlgForm.atb913 }) });
      } else if (s.kind === "doJsdy") {
        await api.interaction(s.code, { tb91: stamp91(row), atb930: row.atb900 });
      } else if (s.kind === "update") {
        const main = st.dlgRows[Object.keys(st.dlgRows)[0]] || {};
        await api.interaction(s.code, { rows: [Object.assign({}, main,
          { atb90r: "3", aae100: "1", atb912: "3", bae036: api.nowLocal(), ...api.operBae() })] });
      }
      ElMessage.success("已保存");
      st.dlg = null; load();
    } catch (e) { ElMessage.error("保存失败: " + e.message); }
    st.dlgBusy = false;
  }

  // ── tdad 协议信息审核 ──
  async function load2(page, size) {
    st.page2 = page || 1; if (size || !st.size2) st.size2 = size || 10; st.busy2 = true; st.sel2 = [];
    try {
      const r = await iquery("REQ-tdad_cont-tb91Store-Q",
        Object.assign({ store: "tb91Store_grid", page: String(st.page2), pageSize: String(st.size2) }, st.f2));
      st.rows2 = r.rows || [];
      st.total2 = r.totalCount || 0;
      if (st.page2 > 1 && !st.rows2.length) { st.page2 = 1; load2(); }
    } catch (e) { ElMessage.error("查询失败: " + e.message); }
    st.busy2 = false;
  }
  function clearF2() { Object.keys(st.f2).forEach(k => { st.f2[k] = ""; }); st.f2.atb912 = "2"; st.page2 = 1; }
  async function batchPass2() {
    const keys = st.sel2.map(r => r.atb910);
    if (!keys.length) return ElMessage.warning("先勾选待审行");
    try {
      await api.proc(SH, Object.assign({ atb910: keys.join(","), atb912: "3" }, api.operAae()));
      ElMessage.success("协议批量审核完成");
      load2();
    } catch (e) { ElMessage.error("批量通过失败: " + e.message); }
  }
  const DLG2 = {
    "11": { t: "新签协议审核 (xinqsh)", page: "td/a/d tdad_dialog_xinqsh",
      q: [["REQ-tdad_dialog_xinqsh-tb90Store-Q", "tb90Store", { atb900: "atb91z" }]],
      save: { code: "REQ-tdad_dialog_xinqsh-tb90Store-Save", kind: "update", label: "保存(update)" } },
    "12": { t: "续签协议审核 (xuqsh)", page: "td/a/d tdad_dialog_xuqsh",
      q: [["REQ-tdad_dialog_xuqsh-tb90Store-Q", "tb90Store", { atb900: "atb91z" }]],
      save: { kind: "sh", label: "保存(协议续签审核)" } },
    "13": { t: "变更协议审核 (bgsh)", page: "td/a/d tdad_dialog_bgsh",
      q: [["REQ-tdad_dialog_bgsh-tb90Store-Q", "tb90Store", { atb900: "atb91z" }]],
      save: { code: "REQ-tdad_dialog_bgsh-tb90Store-Save", kind: "update", label: "保存(update)" } },
    "14": { t: "终/中止协议审核 (zzsh)", page: "td/a/d tdad_dialog_zzsh",
      q: [["REQ-tdad_dialog_zzsh-tb90Store-Q", "tb90Store", { atb900: "atb91z" }]],
      save: { code: "REQ-tdad_dialog_zzsh-tb90Store-Save", kind: "update", label: "保存(update)" } },
  };
  async function openDlg2(row) {
    const d = DLG2[row.atb911] || DLG2["11"];
    st.dlg = { key: row.atb911, d, row, tab: "tdad" };
    st.dlgRows = {}; st.dlgForm = { atb913: row.atb913 || "", aae013: "" };
    for (const [code, store, pkmap] of d.q) {
      const p = { store };
      for (const [rk, qk] of Object.entries(pkmap)) p[qk] = row[rk];
      try {
        const r = await iquery(code, p);
        st.dlgRows[store] = (r.rows || [])[0] || null;
      } catch (e) { st.dlgRows[store] = null; }
    }
  }
  async function saveDlg2() {
    const { d, row } = st.dlg;
    const s = d.save;
    st.dlgBusy = true;
    try {
      if (s.kind === "sh") { // 旧端=PRC_协议续签审核; 非独立 /proc, 走分派器 12 支等价(过程体+盖章)
        await api.proc(SH, Object.assign({ atb910: String(row.atb910), atb912: "3" }, api.operAae()));
      } else {
        const main = st.dlgRows[Object.keys(st.dlgRows)[0]] || {};
        await api.interaction(s.code, { rows: [Object.assign({}, main,
          { atb90r: "3", aae100: "1", atb912: "3", bae036: api.nowLocal(), ...api.operBae() })] });
      }
      ElMessage.success("已保存");
      st.dlg = null; load2();
    } catch (e) { ElMessage.error("保存失败: " + e.message); }
    st.dlgBusy = false;
  }

  // ── tdae 审核信息处理 ──
  async function load3(page, size) {
    st.page3 = page || 1; if (size || !st.size3) st.size3 = size || 10; st.busy3 = true; st.sel3 = [];
    try {
      const r = await iquery("REQ-tdae_cont-tb91Store-Q",
        Object.assign({ store: "tb91Store_grid", page: String(st.page3), pageSize: String(st.size3) }, st.f3));
      st.rows3 = r.rows || [];
      st.total3 = r.totalCount || 0;
      if (st.page3 > 1 && !st.rows3.length) { st.page3 = 1; load3(); }
    } catch (e) { ElMessage.error("查询失败: " + e.message); }
    st.busy3 = false;
  }
  function clearF3() { Object.keys(st.f3).forEach(k => { st.f3[k] = ""; }); st.f3.atb912 = "3"; st.page3 = 1; }
  const DLG3 = {
    "11": { t: "新签处理 (qxcl)", page: "td/a/e tdae_dialog_qxcl",
      q: [["REQ-tdae_dialog_qxcl-tb90Store-Q", "tb90Store", { atb900: "atb91z" }]],
      save: { code: "REQ-tdae_dialog_qxcl-tb90Store-Save", kind: "update", label: "再次提交(update)" } },
    "12": { t: "续签处理 (xqcl)", page: "td/a/e tdae_dialog_xqcl",
      q: [["REQ-tdae_dialog_xqcl-tb90Store-Q", "tb90Store", { atb900: "atb91z" }]],
      save: { code: "REQ-tdae_dialog_xqcl-tb90Store-Save", kind: "update", label: "再次提交(update)" } },
    "13": { t: "变更处理 (bgcl)", page: "td/a/e tdae_dialog_bgcl",
      q: [["REQ-tdae_dialog_bgcl-tb90Store-Q", "tb90Store", { atb900: "atb91z" }]],
      save: { code: "REQ-tdae_dialog_bgcl-tb90Store-Save", kind: "update", label: "再次提交(update)" } },
    "14": { t: "终止处理 (zzcl)", page: "td/a/e tdae_dialog_zzcl",
      q: [["REQ-tdae_dialog_zzcl-tb90Store-Q", "tb90Store", { atb900: "atb91z" }]],
      save: { code: "REQ-tdae_dialog_zzcl-tb90Store-Save", kind: "update", label: "再次提交(update)" } },
  };
  async function openDlg3(row) {
    const d = DLG3[row.atb911] || DLG3["11"];
    st.dlg = { key: row.atb911, d, row, tab: "tdae" };
    st.dlgRows = {}; st.dlgForm = { atb913: row.atb913 || "", aae013: "" };
    for (const [code, store, pkmap] of d.q) {
      const p = { store };
      for (const [rk, qk] of Object.entries(pkmap)) p[qk] = row[rk];
      try {
        const r = await iquery(code, p);
        st.dlgRows[store] = (r.rows || [])[0] || null;
      } catch (e) { st.dlgRows[store] = null; }
    }
  }
  async function saveDlg3() {
    const { d, row } = st.dlg;
    st.dlgBusy = true;
    try {
      const main = st.dlgRows[Object.keys(st.dlgRows)[0]] || {};
      await api.interaction(d.save.code, { rows: [Object.assign({}, main,
        { aae100: "1", bae036: api.nowLocal(), ...api.operBae() })] });
      ElMessage.success("已再次提交");
      st.dlg = null; load3();
    } catch (e) { ElMessage.error("提交失败: " + e.message); }
    st.dlgBusy = false;
  }

  function onMountedAll() {
    const q = new URLSearchParams(location.search);
    if (q.get("sub")) st.tab = q.get("sub"); // ?tab=audit&sub=tdbd 深链接
    load();
    api.codes("ATB911"); // 预热(码表缺则空, 用本地 T911)
  }

  WB.pages.audit = {
    template: `
    <div class="page">
      <el-tabs v-model="st.tab">
      <!-- ============ tdbd 员工信息审核 ============ -->
      <el-tab-pane name="tdbd" label="员工信息审核">
        <el-form inline size="small">
          <el-form-item label="审核类型">
            <el-select v-model="st.f.atb911" clearable filterable style="width:160px">
              <el-option v-for="(v,k) in T911" :key="k" :value="k" :label="k+' '+v"/>
            </el-select>
          </el-form-item>
          <el-form-item label="审核标志">
            <el-select v-model="st.f.atb912" clearable style="width:120px">
              <el-option v-for="(v,k) in T912" :key="k" :value="k" :label="k+' '+v"/>
            </el-select>
          </el-form-item>
          <el-form-item label="结算单元"><el-input v-model="st.f.atb931" style="width:130px"/></el-form-item>
          <el-form-item label="组别"><el-input v-model="st.f.aab00e" style="width:70px"/></el-form-item>
          <el-form-item label="身份证"><el-input v-model="st.f.aac002" style="width:160px"/></el-form-item>
          <el-form-item label="姓名"><el-input v-model="st.f.aac003" style="width:100px"/></el-form-item>
          <el-form-item label="职工号"><el-input v-model="st.f.aae00a" style="width:90px"/></el-form-item>
          <el-form-item label="险金户头"><el-input v-model="st.f.aaa031" style="width:120px"/></el-form-item>
        </el-form>
        <el-form inline size="small">
          <wb-dsf-tip menu="人才派遣管理›员工管理›员工信息审核" page="td/b/d tdbd_cont" area="审核信息查询条件" btn="查询"
            note="GET REQ-tdbd_cont-tb91Store-Q→QueryExecutor 等值+前缀(V_TC90_TB91); 提交经办日期起止为区间参数, 等值通道暂不生效">
            <el-button type="primary" :loading="st.busy" @click="load()">查询</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›员工管理›员工信息审核" page="td/b/d tdbd_cont" area="审核信息查询条件" btn="清空条件" note="新系统辅助键">
            <el-button @click="clearF">清空条件</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›员工管理›员工信息审核" page="td/b/d tdbd_cont" area="审核信息查询" btn="批量审核通过"
            note="COMFIRM_SH 分派器: 勾选行 atb910 逗号批量, 按 ATB911 分支处理+TB91 盖章('2'待审 512 新签/48 变更/39 终止在库)">
            <el-button type="success" @click="batchPass">批量审核通过</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›员工管理›员工信息审核" page="td/b/d tdbd_cont" area="审核信息查询" btn="批量审核不通过"
            note="未接线: 分派器 PRM_ATB912 为死参恒盖'3'(回执059 忠实点), 旧端亦无批量不通过独立接口; 驳回族=单笔弹窗内处理">
            <el-button disabled>批量审核不通过</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›员工管理›员工信息审核" page="td/b/d tdbd_cont" area="审核信息查询" btn="错误数据删除"
            note="未接线: 审批.md 未给该键接口信号, 后端无在册通路(零新增后端约束)">
            <el-button disabled>错误数据删除</el-button>
          </wb-dsf-tip>
        </el-form>
        <el-table :data="st.rows" size="small" border :height="tH(330)" @selection-change="r=>st.sel=r"
                  @row-dblclick="r=>openDlg(r)">
          <el-table-column type="selection" width="36"/>
          <el-table-column prop="atb910" label="流水号" width="90"/>
          <el-table-column prop="atc900" label="合同号" width="90"/>
          <el-table-column prop="aac003" label="姓名" width="90"/>
          <el-table-column prop="aac002" label="身份证" width="165"/>
          <el-table-column label="审核类型" width="120">
            <template #default="{row}">{{ T911[row.atb911] || row.atb911 }}</template>
          </el-table-column>
          <el-table-column label="审核标志" width="90">
            <template #default="{row}">{{ T912[row.atb912] || row.atb912 }}</template>
          </el-table-column>
          <el-table-column prop="aab004" label="单位" min-width="140" show-overflow-tooltip/>
          <el-table-column prop="atb931" label="结算单元" min-width="120" show-overflow-tooltip/>
          <el-table-column prop="aae00a" label="职工号" width="80"/>
          <el-table-column prop="aae019" label="提交经办人" width="90"/>
          <el-table-column prop="atb913" label="审核内容" min-width="130" show-overflow-tooltip/>
          <el-table-column label="操作" width="150">
            <template #default="{row}">
              <wb-dsf-tip :menu="'人才派遣管理›员工管理›员工信息审核'" :page="st.dlg ? st.dlg.d.page : 'td/b/d tdbd_cont'"
                area="审核信息查询" btn="单笔审核" note="按 ATB911 路由子页弹窗: 20→xinqsh(doNew)/21→cbsh(doCbSh)/22→renewall/23→zhongzhi_sh(终止审核批量单键)/24→ygdzsh/25→jbbgsh/26→dzjsdy">
                <el-button size="small" type="primary" plain @click.stop="openDlg(row)">单笔审核</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="人才派遣管理›员工管理›员工信息审核" page="td/b/d tdbd_cont" area="审核信息查询" btn="撤销合同终止"
                note="REQ-4b4e4848→doTerminateCancle(atb910+atb911), 状态机 8 方法路由">
                <el-button size="small" type="warning" plain @click.stop="terminateCancle(row)">撤销终止</el-button>
              </wb-dsf-tip>
            </template>
          </el-table-column>
        </el-table>
        <wb-pager :page="st.page" :page-size="st.pageSize" :total="st.total" @change="load"/>
        <div class="kv">行双击=单笔审核; 批量通过走真 COMFIRM_SH 门(非直注); 日期区间参数等值通道暂不生效</div>
      </el-tab-pane>

      <!-- ============ tdad 协议信息审核 ============ -->
      <el-tab-pane name="tdad" label="协议信息审核">
        <el-form inline size="small">
          <el-form-item label="审核类型">
            <el-select v-model="st.f2.atb911" clearable style="width:160px">
              <el-option v-for="(v,k) in T911" :key="k" :value="k" :label="k+' '+v"/>
            </el-select>
          </el-form-item>
          <el-form-item label="审核标志">
            <el-select v-model="st.f2.atb912" clearable style="width:120px">
              <el-option v-for="(v,k) in T912" :key="k" :value="k" :label="k+' '+v"/>
            </el-select>
          </el-form-item>
          <el-form-item label="提交经办人"><el-input v-model="st.f2.aae019" style="width:100px"/></el-form-item>
          <el-form-item label="单位名称"><el-input v-model="st.f2.aab004" style="width:150px"/></el-form-item>
          <wb-dsf-tip menu="人才派遣管理›单位协议管理›协议信息审核" page="td/a/d tdad_cont" area="审核信息查询条件" btn="查询"
            note="GET REQ-tdad_cont-tb91Store-Q→tb91Store_grid(TB91 24 列)">
            <el-button type="primary" :loading="st.busy2" @click="load2()" style="margin-left:8px">查询</el-button>
          </wb-dsf-tip>
          <el-button @click="clearF2">清空条件</el-button>
          <wb-dsf-tip menu="人才派遣管理›单位协议管理›协议信息审核" page="td/a/d tdad_cont" area="审核信息查询" btn="批量通过"
            note="审批.md 原文: 批量通过→proc PKG_RCPQ.PRC_COMFIRM_SH(真门)">
            <el-button type="success" @click="batchPass2">批量通过</el-button>
          </wb-dsf-tip>
        </el-form>
        <el-table :data="st.rows2" size="small" border :height="tH(330)" @selection-change="r=>st.sel2=r"
                  @row-dblclick="openDlg2">
          <el-table-column type="selection" width="36"/>
          <el-table-column prop="atb910" label="流水号" width="90"/>
          <el-table-column prop="atb91z" label="关联外键" width="100"/>
          <el-table-column label="审核类型" width="120">
            <template #default="{row}">{{ T911[row.atb911] || row.atb911 }}</template>
          </el-table-column>
          <el-table-column label="审核标志" width="90">
            <template #default="{row}">{{ T912[row.atb912] || row.atb912 }}</template>
          </el-table-column>
          <el-table-column prop="aab004" label="单位名称" min-width="150" show-overflow-tooltip/>
          <el-table-column prop="atb931" label="结算单元" min-width="120" show-overflow-tooltip/>
          <el-table-column prop="aae019" label="提交经办人" width="90"/>
          <el-table-column prop="bae019" label="审核经办人" width="90"/>
          <el-table-column prop="atb900" label="前置业务主键" width="110"/>
          <el-table-column prop="atb913" label="审核内容" min-width="130" show-overflow-tooltip"/>
          <el-table-column label="操作" width="110">
            <template #default="{row}">
              <wb-dsf-tip menu="人才派遣管理›单位协议管理›协议信息审核" page="td/a/d tdad_cont" area="审核信息查询" btn="单笔审核"
                note="11→xinqsh(update)/12→xuqsh(分派器12支=PRC_协议续签审核等价)/13→bgsh(update)/14→zzsh(update)">
                <el-button size="small" type="primary" plain @click.stop="openDlg2(row)">单笔审核</el-button>
              </wb-dsf-tip>
            </template>
          </el-table-column>
        </el-table>
        <wb-pager :page="st.page2" :page-size="st.size2" :total="st.total2" @change="load2"/>
      </el-tab-pane>

      <!-- ============ tdae 审核信息处理 ============ -->
      <el-tab-pane name="tdae" label="审核信息处理">
        <el-form inline size="small">
          <el-form-item label="审核标志">
            <el-select v-model="st.f3.atb912" clearable style="width:120px">
              <el-option v-for="(v,k) in T912" :key="k" :value="k" :label="k+' '+v"/>
            </el-select>
          </el-form-item>
          <el-form-item label="审核类型">
            <el-select v-model="st.f3.atb911" clearable style="width:160px">
              <el-option v-for="(v,k) in T911" :key="k" :value="k" :label="k+' '+v"/>
            </el-select>
          </el-form-item>
          <el-form-item label="提交经办人"><el-input v-model="st.f3.aae019" style="width:100px"/></el-form-item>
          <el-form-item label="单位名称"><el-input v-model="st.f3.aab004" style="width:150px"/></el-form-item>
          <wb-dsf-tip menu="人才派遣管理›单位协议管理›审核信息处理" page="td/a/e tdae_cont" area="审核信息查询条件" btn="查询"
            note="GET REQ-tdae_cont-tb91Store-Q(已审队列, 默认标志'3')">
            <el-button type="primary" :loading="st.busy3" @click="load3()" style="margin-left:8px">查询</el-button>
          </wb-dsf-tip>
          <el-button @click="clearF3">清空条件</el-button>
        </el-form>
        <el-table :data="st.rows3" size="small" border :height="tH(330)" @row-dblclick="openDlg3">
          <el-table-column prop="atb910" label="流水号" width="90"/>
          <el-table-column prop="atb91z" label="关联外键" width="100"/>
          <el-table-column label="审核类型" width="120">
            <template #default="{row}">{{ T911[row.atb911] || row.atb911 }}</template>
          </el-table-column>
          <el-table-column label="审核标志" width="90">
            <template #default="{row}">{{ T912[row.atb912] || row.atb912 }}</template>
          </el-table-column>
          <el-table-column prop="aab004" label="单位名称" min-width="150" show-overflow-tooltip/>
          <el-table-column prop="aae019" label="提交经办人" width="90"/>
          <el-table-column prop="bae019" label="审核经办人" width="90"/>
          <el-table-column prop="bae036" label="审核日期" width="150">
            <template #default="{row}">{{ api.fmtDT(row.bae036) }}</template>
          </el-table-column>
          <el-table-column label="操作" width="90">
            <template #default="{row}">
              <wb-dsf-tip menu="人才派遣管理›单位协议管理›审核信息处理" page="td/a/e tdae_cont" area="已审核信息列表" btn="处理"
                note="11→qxcl/12→xqcl/13→bgcl/14→zzcl; 再次提交=tb90Store-Save(update 通道); 取消X 键=tdbf 驳回族(doXinqCancle/doRenewCancle/doJsdyCancle)已在 tdbf 波接线, 不重复">
                <el-button size="small" type="primary" plain @click.stop="openDlg3(row)">处理</el-button>
              </wb-dsf-tip>
            </template>
          </el-table-column>
        </el-table>
        <wb-pager :page="st.page3" :page-size="st.size3" :total="st.total3" @change="load3"/>
      </el-tab-pane>
      </el-tabs>

      <!-- ============ 子页弹窗(单笔审核/处理) ============ -->
      <el-dialog :title="st.dlg ? st.dlg.d.t : ''" :model-value="!!st.dlg"
                 @update:model-value="v=>{ if(!v) st.dlg=null }" width="720px" destroy-on-close>
        <template v-if="st.dlg">
          <el-descriptions v-for="(v, store) in st.dlgRows" :key="store" :title="store" :column="3" border size="small" style="margin-bottom:10px">
            <template v-for="f in ['atc900','aac002','aac003','atb90r','aae100','atb900','atb903','atc90a','atc90c','atc90d','aab004','atb931','atc90g','atc909','bbb001','aaa203','atc920','atb910','atb912']" :key="f">
              <el-descriptions-item v-if="v && v[f] !== undefined && v[f] !== null" :label="f">{{ v[f] }}</el-descriptions-item>
            </template>
          </el-descriptions>
          <el-form inline size="small">
            <el-form-item label="审核内容"><el-input v-model="st.dlgForm.atb913" style="width:420px"/></el-form-item>
            <el-form-item label="备注"><el-input v-model="st.dlgForm.aae013" style="width:160px"/></el-form-item>
          </el-form>
          <div style="text-align:right">
            <wb-dsf-tip v-if="st.dlg" :menu="'人才派遣管理(审批角色)'" :page="st.dlg.d.page" area="审核信息" :btn="st.dlg.d.save.label"
              :note="'审批.md 逐键: '+st.dlg.d.save.label+' → '+(st.dlg.d.save.kind==='proc' ? 'proc PRC_员工终止审核_批量(单键)' : (st.dlg.d.save.kind==='sh' ? 'COMFIRM_SH 12支(PRC_协议续签审核等价)' : st.dlg.d.save.code))">
              <el-button type="primary" :loading="st.dlgBusy"
                 @click="st.dlg.tab==='tdad' ? saveDlg2() : (st.dlg.tab==='tdae' ? saveDlg3() : saveDlg())">
                {{ st.dlg.d.save.label }}</el-button>
            </wb-dsf-tip>
            <el-button @click="st.dlg=null">关闭</el-button>
          </div>
        </template>
      </el-dialog>
    </div>`,
    setup() {
      onMounted(onMountedAll);
      return { st, T911, T912, load, clearF, batchPass, terminateCancle, openDlg, saveDlg,
        load2, clearF2, batchPass2, openDlg2, saveDlg2, load3, clearF3, openDlg3, saveDlg3, api };
    },
  };
})();
