/* 到账 / 发票: 银行回单导入 TB97(工行/建行/吉林银行 三银行) 与 发票导入 TB99(tb99_bp)。
   两路入口: ① 单笔表单(工行, /wb/arrival-batch) ② Excel 批量(/import/sys tb97_bp/bp01/bp02,
   东软 td/l/y 三银行弹窗工作台化; 建行 5 列含摘要, 吉林 4 列)。
   端到端参照 e2e_business.py 步 8-9 与 e2e_import_sys.py §8。 */
(() => {
  const { reactive, ref, onMounted } = Vue;
  const { api } = WB;

  const arr = reactive({ abp001: api.YMD, abp002: "", abp005: null, log: "", busy: false });
  const inv = reactive({ invTitle: "", abp004: null, log: "", busy: false });
  const arrRows = ref([]); const invRows = ref([]);
  const arrivals = ref([]); const invoices = ref([]);
  const invoicesSel = ref([]); // 发票删除勾选(179/P3)

  // 三银行 Excel 批量(东软 td/l/y 弹窗): 校验/提交过程各银行独立
  const BANKS = [
    { key: "gs", id: "tb97_bp", label: "工商银行", sheet: "到账回盘（工商）",
      check: "PRC_工行到账导入校验", commit: "PRC_工行到账导入提交",
      gate: ["3"], gmsg: "无可提交数据!" },
    { key: "jh", id: "tb97_bp01", label: "建设银行", sheet: "到账回盘（建行）",
      check: "PRC_建行到账导入校验", commit: "PRC_建行到账导入提交",
      gate: ["3"], gmsg: "无可提交数据!",
      note: "建行回单 5 列: 到账日期(填 8 位 20261101)/金额/对方户名/对方账号/摘要" },
    { key: "jlyh", id: "tb97_bp02", label: "吉林银行", sheet: "到账回盘（吉林银行）",
      check: "PRC_吉林银行到账导入校验", commit: "PRC_吉林银行到账导入提交",
      gate: ["3"], gmsg: "无可提交数据!",
      note: "吉林银行回单 4 列: 到账日期(填 8 位 20261101)/金额/对方户名/对方账号" },
  ];
  const bk = reactive({ key: "gs", file: null, ace: null, log: "", rows: [], table: "", busy: false });
  const curBank = () => BANKS.find(b => b.key === bk.key) || BANKS[0];

  function onBankFile(ev) { bk.file = ev.target.files[0] || null; }
  function pickBankFile() { document.getElementById("bank-file")?.click(); }

  async function uploadBank() {
    const b = curBank();
    if (!bk.file) { ElementPlus.ElMessage.warning("先选择银行回单 Excel"); return; }
    bk.busy = true; bk.log = ""; bk.rows = [];
    try {
      const fd = new FormData();
      fd.append("file", bk.file);
      fd.append("parameters", JSON.stringify({ aae011: api.store.oper.aae011 }));
      const resp = await fetch("/import/sys/" + b.id, { method: "POST", body: fd });
      const j = await resp.json();
      if (!j.succeed) { bk.log = "导入失败: " + (j.msg || resp.status); ElementPlus.ElMessage.error(j.msg || "导入失败"); }
      else {
        bk.ace = (j.ce10 || [])[0];
        const bb = await api.wb("/batch/" + bk.ace);
        bk.rows = bb.rows || []; bk.table = bb.table || "";
        bk.log = `导入成功: 批次 ${bk.ace}(${bk.table}) — 共 ${bk.rows.length} 行; 先【校验】再【提交】`;
      }
    } catch (e) { bk.log = "导入异常: " + e.message; }
    bk.busy = false;
  }

  async function checkBank() {
    const b = curBank();
    if (!bk.ace) { ElementPlus.ElMessage.warning("先上传 Excel 生成批次"); return; }
    bk.busy = true;
    try {
      await api.proc("PKG_派遣批量导入." + b.check, { ace100: String(bk.ace) });
      const bb = await api.wb("/batch/" + bk.ace);
      bk.rows = bb.rows || [];
      const bad = bk.rows.filter(r => r.ace10a === "2").length;
      bk.log = "校验完成: 共 " + bk.rows.length + " 行" + (bad ? `, 拒绝 ${bad} 行(见原因列)` : ", 全部通过");
    } catch (e) { bk.log = "校验失败: " + e.message; }
    bk.busy = false;
  }

  // 旧弹窗 checkIsHave 门(tdly_impgh:26/impjh:26/impjlyh:26 doCommit): 点击先服务端实数
  // 符合行(ace10a='3'), 0 行 → "无可提交数据!" 且不调过程; 过程侧空选集静默空转, 门=忠实补齐。
  async function commitBank() {
    const b = curBank();
    if (!bk.ace) { ElementPlus.ElMessage.warning("先上传并校验"); return; }
    const bb0 = await api.wb("/batch/" + bk.ace); // 旧门=getCountByHql 点击时实查, 非页面缓存
    bk.rows = bb0.rows || [];
    if (!bk.rows.some(x => b.gate.includes(String(x.ace10a)))) {
      ElementPlus.ElMessage.warning(b.gmsg);
      return;
    }
    try { await ElementPlus.ElMessageBox.confirm(`提交批次 ${bk.ace} 到 TB97(${b.label})? 提交后在下方"到账认领"选员工确认。`, "到账提交"); }
    catch (e) { return; }
    bk.busy = true;
    try {
      await api.proc("PKG_派遣批量导入." + b.commit,
        { ace100: String(bk.ace), aae011: api.store.oper.aae011 });
      const bb = await api.wb("/batch/" + bk.ace);
      bk.rows = bb.rows || [];
      bk.log = (bk.log || "") + "\n提交完成 → TB97(atc900=-1 待核销哨兵), 请在下方\"到账认领\"选员工确认";
      ElementPlus.ElMessage.success("提交完成");
      loadLists();
    } catch (e) { bk.log = (bk.log || "") + "\n提交失败: " + e.message; }
    bk.busy = false;
  }

  async function downloadBankTemplate() {
    const b = curBank();
    try {
      const resp = await fetch("/import/sys/" + b.id + "/template");
      if (!resp.ok) { ElementPlus.ElMessage.error("模板未配置: " + b.id); return; }
      const blob = await resp.blob();
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = b.sheet + "-导入模板.xlsx";
      a.click();
      URL.revokeObjectURL(a.href);
    } catch (e) { ElementPlus.ElMessage.error("模板下载失败: " + e.message); }
  }

  // ── 批次表导出(295 T3·I139 P23 族: 旧三银行弹窗 tab2 批次表 toolbar export=1,
  // impgh/impjh/impjlyh 三 JSP :61 同行号实锚) → lemis 定制 rpc→LemisGridExportMgr CSV;
  // 批次行全量在内存, 导出一件=全量(两件合并=形状差申报回执 296), 列=行全字段, 文件名
  // verbatim export.csv, 编码 UTF-8 BOM(有意差异申报) ──
  function bankExport() {
    if (!(bk.rows || []).length) {
      ElementPlus.ElMessage.warning("无可导出数据，请重新设置查询条件后再导出"); // lemis/rpc.js:767-773 逐字
      return;
    }
    const cols = Object.keys(bk.rows[0]);
    api.csvDownload(bk.rows, cols, cols.map(c => WB.zh(c)));
  }

  const llSeq = {}; // 单452: loadLists 序号容器(链无既有 state 承载·纯计数器非响应式)
  async function loadLists() {
    const tag = api.seqTag(llSeq); // 单452 M16 窄化: 序号令牌(wb 双拉链同卫)
    try {
      // 桥单136 T4 /arrivals + 桥单138 T1 /invoices: 双双收敛旧端 aae011=会话经办人(缺=不见数)
      const me = encodeURIComponent(api.store.oper.aae011 || "");
      const arr = (await api.wb("/arrivals?aae011=" + me)) || [];
      if (api.isStale(llSeq, tag)) return; // 单452 硬序: 双拉间亦判·丢弃不触回填
      const inv = (await api.wb("/invoices?aae011=" + me)) || [];
      if (api.isStale(llSeq, tag)) return; // 单452 硬序: stale 判置 await 返回体首行
      arrivals.value = arr;
      invoices.value = inv;
    } catch (e) { /* 列表失败不阻断导入 */ }
  }

  // ── tdly 主面查询条件件 (单299 池② I139 P20·旧 tdly_cont.js doQuery :21-36 亲读) ──
  // REQ-376802645ecf424583ec804a52ef92f6+tb97Store_1 同号直用; 固定 aae011=经办(:23 硬拼
  // verbatim→__fx 绑参·桥单136 收敛面同语义); 条件: aae036_b ge(:11 进页预填当前日)·
  // aae036_e lt+(JSP :54 meta sqlopera'<+'→DataStore.js:203-205 vts+86400000 再'<'=
  // 客户端 +1day 同义转译)·aab004 rlike(STR 'v%' 前缀·DataStore.js:166-170 → __rlike
  // 单301 T1.1: like 已回包含 %v% 旧形, 前缀挂点迁独立 rlike 通道);
  // order atb970 asc(:26 verbatim→sort/order)。旧重置=page_init :9-12 双日期回填当前日。
  const aq = reactive({ d1: "", d2: "", aab004: "", rows: [], busy: false,
    page: 1, total: 0, pageSize: 10 });
  const _dstr = (d) => d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0")
    + "-" + String(d.getDate()).padStart(2, "0");
  function arrPreset() { // 旧 page_init :10/:18 双日期预填当前日(重置同形)
    aq.d1 = _dstr(new Date()); aq.d2 = _dstr(new Date());
  }
  arrPreset();
  async function arrLoad(page, size) {
    aq.busy = true; aq.page = page || 1; aq.pageSize = size || aq.pageSize || 10;
    const fx = [{ c: "aae011", o: "eq", v: api.store.oper.aae011 || "" }];
    if (aq.d1) fx.push({ c: "aae036", o: "ge", v: aq.d1 });
    if (aq.d2) { const e = new Date(aq.d2); e.setDate(e.getDate() + 1);
      fx.push({ c: "aae036", o: "lt", v: _dstr(e) }); } // '<+' 同义转译(↑)
    const tag = api.seqTag(aq); // 单452 M16 窄化: 序号令牌·busy 复位归新请求管
    try {
      const r = await api.iquery("REQ-376802645ecf424583ec804a52ef92f6", Object.assign({
        store: "tb97Store_1", sort: "atb970", order: "asc",
        __fx: JSON.stringify(fx), aab004__rlike: aq.aab004,
        page: String(aq.page), pageSize: String(aq.pageSize) }));
      if (api.isStale(aq, tag)) return; // 单452 硬序: stale 判置 await 返回体首行·丢弃不触回填
      aq.rows = r.rows || []; aq.total = r.totalCount || 0;
      arrivals.value = aq.rows; // 认领池/删除键共用行源(与 /wb/arrivals 面同消费)
    } catch (e) { if (api.isStale(aq, tag)) return; ElementPlus.ElMessage.error(e.message); } // 单452: stale 失败不弹错
    aq.busy = false;
  }
  function arrReset() { arrPreset(); aq.aab004 = ""; arrLoad(1); }
  function arrExp() { // 单409w3(59): 旧 tdly_cont.jsp:89 toolbar export=1(tb97Store_1 主列表·批次表导出 bankExport 在而主列表导出无=408 fix A)→新: /interaction/export-csv 同码同店同条件全量 CSV(GBK→UTF-8 BOM 有意差异)
    if (!aq.total) {
      ElementPlus.ElMessage.warning("无可导出数据，请重新设置查询条件后再导出"); // lemis/rpc.js:767-773 逐字
      return;
    }
    const fx = [{ c: "aae011", o: "eq", v: api.store.oper.aae011 || "" }];
    if (aq.d1) fx.push({ c: "aae036", o: "ge", v: aq.d1 });
    if (aq.d2) { const e = new Date(aq.d2); e.setDate(e.getDate() + 1);
      fx.push({ c: "aae036", o: "lt", v: _dstr(e) }); }
    const cols = ["atb970", "atb974", "aab004", "atb931", "atb971", "atb972", "atb973"];
    const titles = ["到账号", "日期", "单位", "结算单元", "单位缴", "个人缴", "合计"]; // 网格列 label verbatim
    api.exportCsv("REQ-376802645ecf424583ec804a52ef92f6", {
      store: "tb97Store_1", sort: "atb970", order: "asc",
      __fx: JSON.stringify(fx), aab004__rlike: aq.aab004 }, cols, titles);
  }

  // ===== 到账认领(桥单136: 旧 td/l/d 到账(个人转账确认) 工作台化) =====
  const cl = reactive({ kw: "", emp: null, log: "", busy: false });
  const claimPool = ref([]); const claimed = ref([]);
  const poolSel = ref([]); const claimedSel = ref([]); const arrivalsSel = ref([]);

  async function loadClaim() {
    claimPool.value = (await api.wb("/claim-list")) || [];
    claimed.value = (await api.wb("/claimed-list")) || [];
  }

  // 旧 qs_aac002 QuickSearch→V_TC90_TB90_TB93 行0 为八列来源(tdld_cont.js:100-108)
  async function searchEmp() {
    const k = cl.kw.trim();
    if (!k) { ElementPlus.ElMessage.warning("输入身份证号或姓名查询"); return; }
    try {
      const rows = (await api.wb("/claim-emp?kw=" + encodeURIComponent(k))) || [];
      if (!rows.length) { cl.emp = null; cl.log = "查无员工契约(V_TC90_TB90_TB93): " + k; return; }
      cl.emp = rows[0]; // 旧 getRow(...,0) 行0 语义
      cl.log = "选中: " + cl.emp.aac003 + " · 契约 " + cl.emp.atc900 + " · " + (cl.emp.atb931 || "");
    } catch (e) { cl.log = "查询失败: " + e.message; }
  }

  // 旧 doCon(tdld_cont.js:100-151): 守卫已核销不可确认→八列回填+ATB976 '1'→'2'
  async function claimConfirm() {
    if (!cl.emp) { ElementPlus.ElMessage.warning("请先查询员工!"); return; }
    if (!poolSel.value.length) { ElementPlus.ElMessage.warning("请至少选择一条数据!"); return; }
    try { await ElementPlus.ElMessageBox.confirm("请确认是否确认选中到账信息?", "到账认领"); }
    catch (e) { return; }
    cl.busy = true;
    try {
      await api.wb("/claim-confirm", { aae011: api.store.oper.aae011, atc900: cl.emp.atc900,
        atb970s: poolSel.value.map(r => r.atb970) });
      cl.log = "认领完成: " + poolSel.value.length + " 行 → " + cl.emp.aac003 + "(契约 " + cl.emp.atc900 + ")";
      ElementPlus.ElMessage.success("保存成功!");
      await Promise.all([loadClaim(), loadLists()]); // 旧成功后 doQuery1() 刷新
    } catch (e) { cl.log = "认领失败: " + e.message; }
    cl.busy = false;
  }

  // 旧 doDel(tdld_cont.js:153-190): 守卫已核销不可取消→atc900 回 -1+八列清空+ATB976 '2'→'1';
  // 弹窗文案「删除」系旧怪癖忠实保留(tdld_cont.js:160)
  async function claimUnconfirm() {
    if (!claimedSel.value.length) { ElementPlus.ElMessage.warning("请至少选择一条数据!"); return; }
    try { await ElementPlus.ElMessageBox.confirm("请确认是否删除此到账信息?", "取消确认"); }
    catch (e) { return; }
    cl.busy = true;
    try {
      await api.wb("/claim-unconfirm", { aae011: api.store.oper.aae011,
        atb970s: claimedSel.value.map(r => r.atb970) });
      cl.log = "取消认领完成: " + claimedSel.value.length + " 行(八列清空, 回待认池)";
      ElementPlus.ElMessage.success("保存成功!");
      await Promise.all([loadClaim(), loadLists()]); // 旧成功后 doQuery() 刷新
    } catch (e) { cl.log = "取消认领失败: " + e.message; }
    cl.busy = false;
  }

  // 发票删除(179/P3 修正波; 旧 tdlb_cont.js doDel :66-101 忠实): 空选拦(:99 逐字)→
  // confirm「请确认是否删除此发票信息?」(:71 verbatim, 半角?)→服务端逐行守卫 dstatus='1'
  // (任一命中整批拒: :79 verbatim 经 WbReject 400 面回)→dstatus='-1' 逻辑删→「保存成功!」(:94)
  async function invoiceDelete() {
    if (!invoicesSel.value.length) { ElementPlus.ElMessage.warning("请至少选择一条数据!"); return; }
    try { await ElementPlus.ElMessageBox.confirm("请确认是否删除此发票信息?", "发票删除"); }
    catch (e) { return; }
    try {
      const r = await api.wb("/invoices/delete", { atb990s: invoicesSel.value.map(x => x.atb990) });
      ElementPlus.ElMessage.success(r.msg || "保存成功!");
      await loadLists(); // 旧成功后 doQuery() 刷新
    } catch (e) { ElementPlus.ElMessage.error(e.message || "删除失败"); }
  }
  function onInvoiceSel(s) { invoicesSel.value = s; }

  // 旧 tdly doDel(tdly_cont.js:94-110): 守卫 atb972>0(无 dstatus 限定)→DSTATUS='-1' 逻辑删
  async function arrivalDelete() {
    if (!arrivalsSel.value.length) { ElementPlus.ElMessage.warning("请至少选择一条数据!"); return; }
    try { await ElementPlus.ElMessageBox.confirm("请确认是否删除此到账信息?", "到账删除"); }
    catch (e) { return; }
    cl.busy = true;
    try {
      await api.wb("/arrival-delete", { aae011: api.store.oper.aae011,
        atb970s: arrivalsSel.value.map(r => r.atb970) });
      cl.log = "删除完成(逻辑删 dstatus=-1): " + arrivalsSel.value.length + " 行";
      ElementPlus.ElMessage.success("保存成功!");
      await Promise.all([loadClaim(), loadLists()]);
    } catch (e) { cl.log = "删除失败: " + e.message; }
    cl.busy = false;
  }

  function onPoolSel(s) { poolSel.value = s; }
  function onClaimedSel(s) { claimedSel.value = s; }
  function onArrivalSel(s) { arrivalsSel.value = s; }

  async function arriveRun() {
    arr.busy = true; arr.log = ""; arrRows.value = [];
    try {
      const { ace100: ace } = await api.wb("/arrival-batch",
        { abp001: arr.abp001, abp002: arr.abp002, abp005: String(arr.abp005 ?? "") });
      await api.proc("PKG_派遣批量导入.PRC_工行到账导入校验", { ace100: String(ace) });
      const b = await api.wb("/batch/" + ace);
      arrRows.value = b.rows || [];
      if (arrRows.value.some(r => r.ace10a === "2")) {
        arr.log = "校验存在拒绝行(见下表), 不提交。\n";
      } else {
        await api.proc("PKG_派遣批量导入.PRC_工行到账导入提交",
          { ace100: String(ace), aae011: api.store.oper.aae011 });
        arr.log = "到账已导入 TB97 (户名 " + arr.abp002 + ")\n";
        loadLists();
      }
    } catch (e) { arr.log = "错误: " + e.message + "\n"; }
    arr.busy = false;
  }

  async function invoiceRun() {
    inv.busy = true; inv.log = ""; invRows.value = [];
    try {
      const { ace100: ace } = await api.wb("/invoice-batch",
        { abp001: inv.invTitle, abp004: String(inv.abp004 ?? "") });
      await api.proc("PKG_派遣批量导入.PRC_发票导入校验", { ace100: String(ace) });
      const b = await api.wb("/batch/" + ace);
      invRows.value = b.rows || [];
      if (invRows.value.some(r => r.ace10a === "2")) {
        inv.log = "校验存在拒绝行(见下表), 不提交。\n";
      } else {
        await api.proc("PKG_派遣批量导入.PRC_发票导入提交",
          { ace100: String(ace), aae011: api.store.oper.aae011 });
        inv.log = "发票已导入 TB99 (抬头 " + inv.invTitle + ")\n";
        loadLists();
      }
    } catch (e) { inv.log = "错误: " + e.message + "\n"; }
    inv.busy = false;
  }

  WB.pages.money = {
    template: `
    <div class="page">
      <h4>银行到账(工行模板: 日期/户名/金额)</h4>
      <el-form inline @submit.prevent>
        <el-form-item label="到账日期">
          <el-date-picker v-model="arr.abp001" type="date" value-format="YYYY-MM-DD"
                          style="width:140px"/></el-form-item>
        <el-form-item label="对方户名"><el-input v-model="arr.abp002" style="width:220px"/></el-form-item>
        <el-form-item label="金额">
          <el-input-number v-model="arr.abp005" :min="0" :precision="2" :controls="false"
                           style="width:130px"/></el-form-item>
        <el-form-item><wb-dsf-tip menu="收款(到账核销)" page="td/l/y 银行到账导入(工行/建行/吉林银行)" area="到账批次 TB97_BP" btn="导入" note="银行回单 Excel→TB97_BP→TB97, 新系统工作台化">
          <el-button type="primary" :loading="arr.busy" @click="arriveRun">导入 TB97</el-button>
        </wb-dsf-tip></el-form-item>
      </el-form>
      <pre class="log" v-if="arr.log">{{ arr.log }}</pre>
      <el-table v-if="arrRows.length" :data="arrRows" size="small" border style="margin-bottom:8px">
        <el-table-column prop="abp001" label="日期" width="110"/>
        <el-table-column prop="abp002" label="户名" min-width="200"/>
        <el-table-column prop="abp005" label="金额" width="100"/>
        <el-table-column label="校验" width="80">
          <template #default="{ row }">
            <el-tag :type="api.batchType(row.ace10a)" size="small">{{ api.batchLabel(row.ace10a) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="ace10b" label="原因" min-width="180" show-overflow-tooltip/>
      </el-table>

      <h4>银行回单 Excel 批量(东软 td/l/y 三银行弹窗)</h4>
      <el-form inline>
        <el-form-item label="银行">
          <el-radio-group v-model="bk.key" @change="bk.file = null; bk.ace = null; bk.rows = []; bk.log = ''">
            <el-radio-button v-for="b in banks" :key="b.key" :value="b.key">{{ b.label }}</el-radio-button>
          </el-radio-group>
        </el-form-item>
        <el-form-item>
          <wb-dsf-tip menu="收款(到账核销)" page="td/l/y 银行到账导入(工行/建行/吉林银行)" area="到账批次" btn="模板下载"
            :note="'东软: 银行弹窗[模板下载]; 新系统由 sys_import_mapping 反向生成(' + curBank().sheet + ')'">
            <el-button size="small" @click="downloadBankTemplate">下载模板</el-button>
          </wb-dsf-tip>
          <input type="file" accept=".xls,.xlsx" style="display:none" id="bank-file" @change="onBankFile"/>
          <el-button size="small" type="primary" plain @click="pickBankFile">选择 Excel</el-button>
          <el-button size="small" plain :disabled="!bk.file || bk.busy" @click="uploadBank">上传导入</el-button>
          <wb-dsf-tip menu="收款(到账核销)" page="td/l/y 银行到账导入" area="到账批次" btn="校验"
            :note="curBank().check + ' — 日期/金额格式逐行检查, 结果写回批次行'">
            <el-button size="small" type="warning" plain :disabled="!bk.ace || bk.busy" @click="checkBank">校验</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="收款(到账核销)" page="td/l/y 银行到账导入" area="到账批次" btn="提交"
            :note="curBank().commit + ' — 批次行落 TB97(atc900=-1 待核销哨兵), 之后在下方到账认领选员工确认'">
            <el-button size="small" type="danger" plain :disabled="!bk.ace || bk.busy" @click="commitBank">提交</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="收款(到账核销)" page="td/l/y 银行到账导入" area="批次表" btn="导出"
            note="东软: 三银行弹窗 tab2 批次表[导出]工具栏(impgh/impjh/impjlyh 三 JSP :61 export=1 同族)→lemis 定制 rpc→LemisGridExportMgr CSV; 新: 批次行全量在内存, 导出一件=全量 CSV(UTF-8 BOM 有意差异·文件名 verbatim export.csv·列=批次行全字段)">
            <el-button size="small" type="success" plain @click="bankExport">导出</el-button>
          </wb-dsf-tip>
          <span style="margin-left:8px" v-if="bk.file">{{ bk.file.name }}</span>
        </el-form-item>
      </el-form>
      <div class="kv" v-if="curBank().note">{{ curBank().note }}</div>
      <pre class="log" v-if="bk.log">{{ bk.log }}</pre>
      <el-table v-if="bk.rows.length" :data="bk.rows" size="small" border style="margin-bottom:8px">
        <el-table-column prop="abp001" label="日期" width="110"/>
        <el-table-column prop="abp002" label="金额" width="100"/>
        <el-table-column prop="abp003" label="对方户名" min-width="180"/>
        <el-table-column label="校验" width="80">
          <template #default="{ row }">
            <el-tag :type="api.batchType(row.ace10a)" size="small">{{ api.batchLabel(row.ace10a) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="ace10b" label="原因" min-width="180" show-overflow-tooltip/>
      </el-table>

      <h4>发票(抬头/服务费金额; 固定借发票+普票+人事代理服务费)</h4>
      <el-form inline @submit.prevent>
        <el-form-item label="发票抬头"><el-input v-model="inv.invTitle" style="width:220px"/></el-form-item>
        <el-form-item label="服务费金额">
          <el-input-number v-model="inv.abp004" :min="0" :precision="2" :controls="false"
                           style="width:130px"/></el-form-item>
        <el-form-item><wb-dsf-tip menu="收款(开票)" page="td/l/b 发票导入" area="发票批次 TB99_BP" btn="导入" note="发票 Excel→TB99_BP→TB99, 8 类费项目金额合计生成 atb993 项目编码串">
          <el-button type="primary" :loading="inv.busy" @click="invoiceRun">导入 TB99</el-button>
        </wb-dsf-tip></el-form-item>
      </el-form>
      <pre class="log" v-if="inv.log">{{ inv.log }}</pre>
      <el-table v-if="invRows.length" :data="invRows" size="small" border style="margin-bottom:8px">
        <el-table-column prop="abp001" label="抬头" min-width="200"/>
        <el-table-column prop="abp004" label="金额" width="100"/>
        <el-table-column label="校验" width="80">
          <template #default="{ row }">
            <el-tag :type="api.batchType(row.ace10a)" size="small">{{ api.batchLabel(row.ace10a) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="ace10b" label="原因" min-width="180" show-overflow-tooltip/>
      </el-table>

      <h4>到账认领 (旧 td/l/d 到账(个人转账确认) 工作台化)</h4>
      <el-form inline @submit.prevent>
        <el-form-item label="员工">
          <el-input v-model="cl.kw" placeholder="身份证号或姓名" style="width:180px" @keyup.enter="searchEmp"/>
        </el-form-item>
        <el-form-item>
          <wb-dsf-tip menu="收款(到账核销)" page="td/l/d 到账（个人转账确认）" area="员工查询表单" btn="查询"
            note="旧 QuickSearch qs_aac002→V_TC90_TB90_TB93 行0(确认/取消八列来源)">
            <el-button @click="searchEmp">查询员工</el-button>
          </wb-dsf-tip>
          <span v-if="cl.emp" style="margin-left:8px">{{ cl.emp.aac003 }} · 契约 {{ cl.emp.atc900 }} · {{ cl.emp.atb931 || '' }}</span>
        </el-form-item>
        <el-form-item>
          <wb-dsf-tip menu="收款(到账核销)" page="td/l/d 到账（个人转账确认）" area="网格1" btn="确认"
            note="旧 doCon: 守卫(已核销不可确认)→八列回填+ATB976 1→2; 已核销报『存在已经核销的，进行确认操作!』">
            <el-button type="primary" :loading="cl.busy" @click="claimConfirm">确认认领</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="收款(到账核销)" page="td/l/d 到账（个人转账确认）" area="网格1" btn="取消确认"
            note="旧 doDel: atc900 回 -1+八列清空+ATB976 2→1; 弹窗文案『删除』系旧怪癖忠实; 已核销报『无法批量取消!』">
            <el-button type="danger" plain :loading="cl.busy" @click="claimUnconfirm">取消确认</el-button>
          </wb-dsf-tip>
        </el-form-item>
      </el-form>
      <div class="kv">待认领池 (atb976='1' 且 atb973>0 且 dstatus='1', 按 aae036 desc)</div>
      <el-table :data="claimPool" size="small" border :height="tH(200)" @selection-change="onPoolSel">
        <el-table-column type="selection" width="42"/>
        <el-table-column prop="atb970" label="到账号" width="90"/>
        <el-table-column label="日期" width="100">
          <template #default="{ row }">{{ api.fmtD(row.atb974) }}</template>
        </el-table-column>
        <el-table-column prop="aab004" label="单位" min-width="160" show-overflow-tooltip/>
        <el-table-column prop="atb971" label="单位缴" width="90"/>
        <el-table-column prop="atb973" label="合计" width="90"/>
        <el-table-column prop="aae011" label="经办人" width="100"/>
        <!-- 单470 批4: aae036 导入批次显示纯化(裸 prop→template 槽 fmtD 截 yyyy-MM-dd·同
             :442/:493 atb974 同族形·518 裁定显示契约复刻旧 91 形·wire REQ-376802645 列在
             册+WB-arrivals aae036 iso_t×20 实证·可逆=还原裸 prop 即回批3 态) -->
        <el-table-column prop="aae036" label="导入批次" width="100">
          <template #default="{row}">{{ api.fmtD(row.aae036) }}</template>
        </el-table-column>
      </el-table>
      <div class="kv">已认领 (atb976='2'; 取消后八列清空回池)</div>
      <el-table :data="claimed" size="small" border :height="tH(200)" @selection-change="onClaimedSel">
        <el-table-column type="selection" width="42"/>
        <el-table-column prop="atb970" label="到账号" width="90"/>
        <el-table-column prop="atc900" label="契约" width="90"/>
        <el-table-column prop="aac003" label="姓名" width="90"/>
        <el-table-column prop="atb931" label="结算单元" min-width="140" show-overflow-tooltip/>
        <el-table-column prop="atb971" label="单位缴" width="90"/>
        <el-table-column prop="atb973" label="合计" width="90"/>
        <el-table-column prop="aae011" label="经办人" width="100"/>
      </el-table>
      <pre class="log" v-if="cl.log">{{ cl.log }}</pre>

      <h4>最近到账 (TB97·本经办人·I139 P20 条件件)</h4>
      <el-form inline size="small" @submit.prevent>
        <!-- 单299 池② I139 P20: tdly doQuery 条件件(aae036_b/aae036_e/aab004 rlike 前缀) -->
        <el-form-item label="经办日期从"><el-date-picker v-model="aq.d1" type="date" value-format="YYYY-MM-DD" style="width:120px"/></el-form-item>
        <el-form-item label="至"><el-date-picker v-model="aq.d2" type="date" value-format="YYYY-MM-DD" style="width:120px"/></el-form-item>
        <el-form-item label="派遣单位名称"><el-input v-model="aq.aab004" style="width:160px"/></el-form-item>
        <el-form-item>
          <wb-dsf-tip menu="收款(到账核销)" page="td/l/y 银行到账导入" area="查询条件" btn="查询"
            note="doQuery(tdly_cont.js:21-36): REQ-376802645 同号直用·aae011=经办固定(__fx 绑参)·aae036 区间('<+'→+1day 同义转译)·aab004 前缀 rlike(STR 'v%'·单301 T1.1 回旧形分形)·atb970 asc">
            <el-button type="primary" :loading="aq.busy" @click="arrLoad(1)">查询</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="收款(到账核销)" page="td/l/y 银行到账导入" area="查询条件" btn="重置"
            note="旧 page_init :9-12 重置形=双日期回填当前日(:10/:18 setValue verbatim)">
            <el-button @click="arrReset">重置</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="收款(到账核销)" page="td/l/y 银行到账导入" area="网格1" btn="网格导出"
            note="东软: tdly_cont.jsp:89 toolbar export=1(tb97Store_1 主列表→unieap ExportManager→lemis 定制 rpc /ria_pojo.do?method=export→LemisGridExportMgr CSV)→新: /interaction/export-csv 同码同店同条件全量 CSV(409w3 补·批 7 列=网格列 label verbatim·atb974 原值出·xls→CSV 收敛)">
            <el-button size="small" type="success" @click="arrExp">网格导出</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="收款(到账核销)" page="td/l/y 银行到账导入" area="网格1" btn="删除"
            note="旧 doDel: 守卫 atb972>0 已核销不可删(无 dstatus 限定)→DSTATUS='-1' 逻辑删; 报『有的已核销欠费，无法批量删除!』">
            <el-button size="small" type="danger" plain :disabled="cl.busy" @click="arrivalDelete">删除选中</el-button>
          </wb-dsf-tip>
        </el-form-item>
      </el-form>
                      <wb-cols-panel v-if="!legacyOn()" :k="'money|' + '#1'" :all="['atb970','aab004','atb931','atb971','atb972','atb973','aae036__ts','aae136__ts']" :def="['atb970','aab004','atb931','atb971','atb972','atb973']"></wb-cols-panel>
<el-table v-if="!legSwap('money|', 1)" :data="arrivals" size="small" border :height="tH(300)" @selection-change="onArrivalSel" v-loading="aq.busy">
        <el-table-column type="selection" width="42"/>
        <el-table-column v-if="colOn('money|' + '#1', 'atb970')" prop="atb970" label="到账号" width="90"/>
        <el-table-column label="日期" width="100">
          <template #default="{ row }">{{ api.fmtD(row.atb974) }}</template>
        </el-table-column>
        <el-table-column v-if="colOn('money|' + '#1', 'aab004')" prop="aab004" label="单位" min-width="180" show-overflow-tooltip/>
        <el-table-column v-if="colOn('money|' + '#1', 'atb931')" prop="atb931" label="结算单元" min-width="160" show-overflow-tooltip/>
        <el-table-column v-if="colOn('money|' + '#1', 'atb971')" prop="atb971" label="单位缴" width="90"/>
        <el-table-column v-if="colOn('money|' + '#1', 'atb972')" prop="atb972" label="个人缴" width="90"/>
        <el-table-column v-if="colOn('money|' + '#1', 'atb973')" prop="atb973" label="合计" width="90"/>
        <!-- 单475 批2 可选时刻列: money|#1 行源=arrLoad iquery tb97Store_1 全行(tb97 aae036 34031/34031·aae136 34026/34031;
             进页 /arrivals 预取行仅 7 列无此键=查询后显值如实注)·面板勾选即显(默认隐藏 :def=原六列·colOn 第三参同集:
             缺省=保守全显 components.js:193 def||all,r7 探针清残留后实拍漏传即默认态直显=R9a 缺陷定谳) -->
        <el-table-column v-if="colOn('money|' + '#1', 'aae036__ts', ['atb970','aab004','atb931','atb971','atb972','atb973'])" prop="aae036__ts" min-width="150" show-overflow-tooltip :label="zh('aae036__ts')" :formatter="tsFmt"/>
        <el-table-column v-if="colOn('money|' + '#1', 'aae136__ts', ['atb970','aab004','atb931','atb971','atb972','atb973'])" prop="aae136__ts" min-width="150" show-overflow-tooltip :label="zh('aae136__ts')" :formatter="tsFmt"/>
      </el-table>
                <wb-legacy-table v-if="legSwap('money|', 1)" :face="'money|'" :ti="1" :rows="arrivals" :height="tH(300)" :busy="aq.busy"></wb-legacy-table>

      <wb-pager :page="aq.page" :page-size="aq.pageSize" :total="aq.total" @change="(p, s) => arrLoad(p, s)"/>
      <h4>最近发票 (TB99 前 50)
        <wb-dsf-tip menu="收款(到账核销)" page="td/l/b 发票管理" area="已开发票列表" btn="删除"
          note="旧 tdlb_cont.js doDel(:66-101): confirm「请确认是否删除此发票信息?」逐字→逐行 count dstatus='1' 已开票拦「被选中的发票信息有的已开具发票，无法批量删除!」(整批不落库)→dstatus='-1' 逻辑删→REQ-38a9f80e 保存「保存成功!」; 新=服务端守卫前置+IN 批量逻辑删(通路形状有意差异备案, 179/P3)">
          <el-button size="small" type="danger" plain style="margin-left:8px" @click="invoiceDelete">删除</el-button>
        </wb-dsf-tip>
      </h4>
                      <wb-cols-panel v-if="!legacyOn()" :k="'money|' + '#0'" :all="['atb990','atb99y','atb994','aab004','atb993']"></wb-cols-panel>
<el-table v-if="!legSwap('money|', 0)" :data="invoices" size="small" border :height="tH(430)" @selection-change="onInvoiceSel">
        <el-table-column type="selection" width="36"/>
        <el-table-column v-if="colOn('money|' + '#0', 'atb990')" prop="atb990" label="发票号" width="90"/>
        <el-table-column v-if="colOn('money|' + '#0', 'atb99y')" prop="atb99y" label="抬头" min-width="200" show-overflow-tooltip/>
        <el-table-column v-if="colOn('money|' + '#0', 'atb994')" prop="atb994" label="金额" width="100"/>
        <el-table-column v-if="colOn('money|' + '#0', 'aab004')" prop="aab004" label="单位" min-width="180" show-overflow-tooltip/>
        <el-table-column v-if="colOn('money|' + '#0', 'atb993')" prop="atb993" label="项目串" min-width="160" show-overflow-tooltip/>
      </el-table>                
                <wb-legacy-table v-if="legSwap('money|', 0)" :face="'money|'" :ti="0" :rows="invoices" :height="tH(430)"></wb-legacy-table>

    </div>`,
    setup() {
      onMounted(() => { loadLists(); loadClaim(); });
      // 单475 批2 可选时刻列: 行源 tb97 全行(ISO T 串)→tsFmt 剥 T 取 19 位(批1 tax br 同形)
      const tsFmt = (row, column) => { const v = row[String(column.property).slice(0, -4)]; return v ? String(v).replace("T", " ").slice(0, 19) : ""; };
      return { arr, inv, arrRows, invRows, arrivals, invoices, arriveRun, invoiceRun, tsFmt, zh: WB.zh,
        aq, arrLoad, arrReset, arrExp, // I139 P20 tdly 主面查询条件件(单299 池②)+409w3 主列表导出
        bk, banks: BANKS, curBank, onBankFile, pickBankFile,
        uploadBank, checkBank, commitBank, downloadBankTemplate, bankExport, api,
        cl, claimPool, claimed, searchEmp, claimConfirm, claimUnconfirm, arrivalDelete,
        invoicesSel, invoiceDelete, onInvoiceSel,
        onPoolSel, onClaimedSel, onArrivalSel };
    },
  };
})();
