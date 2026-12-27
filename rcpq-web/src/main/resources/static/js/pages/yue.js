/* 月转款(W4c-2, 仿东软 tdcaz 等六页): 六险种月情况重建(/proc) → 汇总/明细查询
   (/wb/yue) → 月转款确认(/proc TABNAME 白名单)。六线: 社保 TJ0A / 省医保 TJ0B /
   市医保 TJ0C / 省公积金 TJ0D / 市公积金 TJ0E / 工伤 TJ0F。 */
(() => {
  const { reactive, ref, onMounted } = Vue;
  const { api } = WB;

  const LINES = [
    { key: "social", label: "社保", tab: "TJ0A", proc: "PRC_社保月情况",
      page: "td/c/az 社保月转款情况(4)" },
    { key: "smedical", label: "省医保", tab: "TJ0B", proc: "PRC_省医保月情况",
      page: "td/c/bb 省医保月转款情况(14)" },
    { key: "medical", label: "市医保", tab: "TJ0C", proc: "PRC_市医保月情况",
      page: "td/c/ba 市医保月转款情况(8)" },
    { key: "shenggjj", label: "省公积金", tab: "TJ0D", proc: "PRC_省公积金月情况",
      page: "td/c/bd 省公积金月转款情况(19)" },
    { key: "shigjj", label: "市公积金", tab: "TJ0E", proc: "PRC_市公积金月情况",
      page: "td/c/bc 市公积金月转款情况(18)" },
    { key: "sgongshang", label: "省工伤", tab: "TJ0F", proc: "PRC_工伤月情况",
      page: "td/c/bq 省工伤月转款情况(25)" },
    // 第七线(2026-11-21): 市医保应缴费明细(东软 td/c/bj, 独有——生成后查 TJ06 明细, 无月转款确认)
    { key: "tj06", label: "市医保应缴费", tab: "TJ06", proc: "PRC_市医保应缴费情况",
      page: "td/c/bj 市医保应缴费情况(26)", tj06: true },
  ];

  const rp = reactive({ ym: "202611", kind: "social", aab001: null, aaa030: null, bqOnly: false,
    aaa020: "", log: "", busy: false,
    tjf: { aac002: "", aac003: "" },   // 299 批 I107 P3: tj06 行级过滤域(姓名/身份证, 旧 form_1 五条件之二)
    dfRows: [], dfBusy: false, dfLog: "", dft: "" });   // dft=月转款类别(旧 tdce jsid_ttype·#35 打印门2)
  const units = ref([]); const heads = ref([]); const heads2 = ref([]);
  const headsMaster = ref([]);   // 户头主档案兜底(hz/heads 未推送月时合并源)
  const rows = ref([]); const detailRows = ref([]);
  const cur = () => LINES.find(x => x.key === rp.kind) || LINES[0];

  const districts = ref([]);
  async function loadHeads() {
    let pushed = [];
    try { pushed = (await api.wb(`/hz/heads?ym=${rp.ym}&kind=social`)) || []; } catch (e) { console.log("[yue] hz/heads err", e.message); }
    // 主档案兜底: 户头(去重 4 项)与属地(独立 2 项)分列, 不做笛卡尔合并(合并导致户头重复)
    const hs = (await api.wb("/aaa030s").catch(() => [])) || [];
    const ds = (await api.wb("/districts").catch(() => [])) || [];
    if (!headsMaster.value.length)
      headsMaster.value = hs.map(h => ({ aaa030: h.aaa030, aaa031: h.aaa031, aaa100: "", aaa101: "" }));
    districts.value = ds;
    const seen = new Set(headsMaster.value.map(m => m.aaa030 + "-" + m.aaa100));
    heads.value = headsMaster.value.concat(pushed.filter(x => !seen.has(x.aaa030 + "-" + x.aaa100)));
  }

  async function rebuild() {
    const L = cur();
    if (!rp.aaa030 || !rp.aaa020) { ElementPlus.ElMessage.warning("先选户头与参保属地"); return; }
    rp.busy = true; rp.log = "";
    try {
      const r = await api.proc("PKG_派遣保险月情况." + L.proc,
        { aae002: rp.ym, aaa020: rp.aaa020, aaa030: rp.aaa030, aae011: api.store.oper.aae011 });
      if (r.skipped) rp.log = `${L.label}: ${r.skipped}`;
      else rp.log = `${L.label} 重建完成: 单元 ${r.units ?? "-"} / 明细 ${r.rows ?? "-"} 行`;
      await load();
    } catch (e) { rp.log = "重建失败: " + e.message; }
    rp.busy = false;
  }

  async function load() {
    // 市医保应缴费(td/c/bj): 过程重建 TJ0C2(户头+属地+年月键), 读面走专用端点, 无月转款确认
    if (cur().tj06) {
      if (!rp.aaa030 || !rp.aaa020) { ElementPlus.ElMessage.warning("先选户头与参保属地"); return; }
      const tag = api.seqTag(rp); // 单452 M16 窄化: 序号令牌(wb 直查链同卫)
      try {
        const f = rp.tjf;   // I107 P3: 姓名/身份证条件随查询(空=省略, 端点绑参)
        const dv = (await api.wb(`/yue/tj0c2?ym=${rp.ym}&aaa030=${rp.aaa030}&aaa020=${encodeURIComponent(rp.aaa020)}` +
          (f.aac002 ? `&aac002=${encodeURIComponent(f.aac002)}` : "") +
          (f.aac003 ? `&aac003=${encodeURIComponent(f.aac003)}` : ""))) || [];
        if (api.isStale(rp, tag)) return; // 单452 硬序: stale 判置 await 返回体首行·丢弃不触回填
        detailRows.value = dv;
        rows.value = [];
        rp.log = `应缴费明细 ${dv.length} 行(生成走【重建】)`;
      } catch (e) { if (api.isStale(rp, tag)) return; ElementPlus.ElMessage.error(e.message); } // 单452: stale 失败不弹错
      return;
    }
    if (!rp.aaa030 || !rp.aaa020) { ElementPlus.ElMessage.warning("先选户头与参保属地"); return; }
    const tag = api.seqTag(rp); // 单452 M16 窄化: 序号令牌(wb 直查链同卫)
    try {
      const rv = (await api.wb(`/yue/main?ym=${rp.ym}&tab=${cur().tab}&aaa030=${rp.aaa030}&aaa020=${encodeURIComponent(rp.aaa020)}`)) || [];
      if (api.isStale(rp, tag)) return; // 单452 硬序: stale 判置 await 返回体首行·丢弃不触回填
      rows.value = rv;
      rp.log = `汇总 ${rv.length} 行(已确认 ${rv.filter(r => r.aaezzz === "1").length})`;
    } catch (e) { if (api.isStale(rp, tag)) return; ElementPlus.ElMessage.error(e.message); } // 单452: stale 失败不弹错
  }

  async function loadDetail(row) {
    try {
      detailRows.value = (await api.wb(`/yue/detail?ym=${rp.ym}&tab=${cur().tab}&aaa030=${rp.aaa030}&aaa020=${encodeURIComponent(rp.aaa020)}&atb930=${row.atb930}`)) || [];
    } catch (e) { ElementPlus.ElMessage.error(e.message); }
  }

  async function confirm() {
    const L = cur();
    try {
      await ElementPlus.ElMessageBox.confirm(
        `月转款确认将把 ${L.label} 本月台账置「已确认」(AAEZZZ='1', 已确认月重建将静默跳过), 确认?`, "月转款确认");
      const r = await api.proc("PKG_派遣保险月情况.PRC_月转款确认",
        { tabname: L.tab, aae002: rp.ym, aaa020: rp.aaa020, aaa030: rp.aaa030, aae011: api.store.oper.aae011 });
      rp.log = `确认完成: ${r.confirmed ?? 0} 行置已确认`;
      await load();
    } catch (e) { if (e !== "cancel") rp.log = "确认失败: " + e.message; }
  }

  function stTag(s) {
    return s === "1" ? "已确认" : (s === "0" ? "未确认" : (s || "-"));
  }

  // ---- W4d-3 补缴列 drill-down: 表头补缴列随险种而异(忠实口径) ----
  function bqNum(row) {
    return row.atj0a2_b ?? row.atj0b2_b ?? row.atj0f2_b1 ?? null;
  }
  function bqSum(row) {
    if (row.atj0a7_b != null) return row.atj0a7_b;
    if (row.atj0b5_b != null) return row.atj0b5_b;
    if (row.atj0f5_b1 != null || row.atj0f5_b2 != null)
      return (Number(row.atj0f5_b1) || 0) + (Number(row.atj0f5_b2) || 0);
    return null;
  }
  function bqRows() {
    return rp.bqOnly ? detailRows.value.filter(r => r.atj000 === "2") : detailRows.value;
  }

  // ---- W4d-3 月垫付(tdce:53): PRC_月垫付情况 + TJ0Z 读侧 ----
  const TTYPE_LABEL = { "11": "社保", "21": "省医保", "22": "市医保",
                        "31": "省工伤", "32": "市工伤", "41": "省公积金", "42": "市公积金" };
  async function dfCreate() {
    if (!rp.aaa030) { ElementPlus.ElMessage.warning("先选户头"); return; }
    rp.dfBusy = true; rp.dfLog = "";
    try {
      const r = await api.proc("PKG_派遣保险月情况.PRC_月垫付情况",
        { aae002: rp.ym, aaa030: rp.aaa030, aae011: api.store.oper.aae011 });
      rp.dfLog = `垫付台账生成完成: ${r.inserted ?? "-"} 行(硬序 社保→医保→工伤→公积金 清欠级联)`;
      await dfLoad();
    } catch (e) { rp.dfLog = "生成失败: " + e.message; }
    rp.dfBusy = false;
  }
  async function dfLoad() {
    if (!rp.aaa030) { ElementPlus.ElMessage.warning("先选户头"); return; }
    try {
      rp.dfRows = (await api.wb(`/yue/df?ym=${rp.ym}&aaa030=${rp.aaa030}`)) || [];
      rp.dfLog = `垫付台账 ${rp.dfRows.length} 行(垫付 ${rp.dfRows.filter(r => r.dfsign === "1").length})`;
    } catch (e) { ElementPlus.ElMessage.error(e.message); }
  }

  // ---- 单542 #35 垫付汇总表打印(旧 tdce_cont.js doPrint :143-159 同构·M22 38377d9d→renderYdfqk) ----
  function dfPrint() {
    if (!rp.ym || !rp.aaa030) { ElementPlus.ElMessage.warning("请校验必录项!"); return; }
    // 门1 文案 verbatim 半角!(doPrint :146 form_1.validate() 弹文)——旧 tdce_cont.jsp :42-54 域无 required
    // 实锚=validate 结构性恒过(tdcba 同族先例), 承载域空态弹同文案不丢门形
    if (!rp.dft) { ElementPlus.ElMessage.warning("请选择月转款类别!"); return; } // 门2 verbatim 半角!(doPrint :149 jsid_ttype 空)
    // para 序 verbatim &aaa030&aae002&ttype(doPrint :152-154)·旧 Report-ResultAction.do → /wb/report-pilot/static 同参替换(541 social 先例形)
    window.open(`/wb/report-pilot/static?reportId=38377d9d-ba4e-492e-be7b-629a296ae34f&aaa030=${rp.aaa030}&aae002=${rp.ym}&ttype=${rp.dft}`);
  }
  // ---- 单542 #36 网格导出(旧 tdce grid_1 toolbar export="1" 客户端件·列=grid_1 18 cells verbatim
  //      tdce_cont.jsp renderType 序·label=tj0zStore_1.ds.js 同源; 与 #35 报表打印异链分立=恒行⑦防虚增) ----
  function dfExport() {
    const COLS = [["xh", "序号"], ["ttype", "月转款类别"], ["atb931", "结算单元名称"], ["aaa031", "险金户头名称"],
      ["zzz019", "业务员名称"], ["pnum_z", "缴费人数"], ["mnum_sum_z", "缴费合计"], ["pnum_b", "补缴人数"],
      ["mnum_sum_b", "补缴合计"], ["mnum_sum", "转款合计"], ["dfmoney", "垫付金额"], ["dfmsg", "未到账原因"],
      ["dftime", "预计到账时间"], ["aae319", "说明经办人"], ["aae336", "说明经办日期"], ["aaezzz", "确认标识"],
      ["aae119", "确认经办人"], ["aae136", "确认经办日期"]];
    // 旧 client 导出空行集=空文件无门(toolbar 内建·无拦截证据), 同形零门
    api.csvDownload(rp.dfRows, COLS.map(c => c[0]), COLS.map(c => c[1]), "月垫付台账.csv");
  }

  // ---- 299 池② I093 P4: 保险差异说明查询面(旧 tdcba tab1·doQuerySb tdcba_cont.js :135-167) ----
  // store=tc07_listStore + REQ-c8cef43ed596431c83ede5d7aa96d0b7 同号直用; grid_1 六 cells
  // (JSP :77-84 verbatim: atb931/aac002/aac003 + aaa111/aaa031/comm_2 900px)。
  // form_1.validate() 门不可达(JSP :44-59 无 required 实锚, tdcbi/tddaf 同族照抄无门);
  // 条件件与主面共用 rp.ym/rp.aaa030/rp.aaa020(旧 form_1 即 tab1/tab2 共用同一形态)。
  const SB_COLS = ["atb931", "aac002", "aac003", "aaa111", "aaa031", "comm_2"];
  const sb = reactive({ rows: [], busy: false, page: 1, total: 0, pageSize: 10 });
  function sbQuery(page, size) {
    sb.page = page || sb.page || 1; if (size) sb.pageSize = size;
    const conds = [
      { c: "comm_2", o: "nn" },                              // :147 直拼 " comm_2 is not null " → __fx nn 无值谓词(299 A45 架构件)
      { c: "aae003", o: "eq", v: String(rp.ym || "") },      // :148-150 业务年月值错位写 aae003 列(label≠列 照抄+勘正候裁)
      { c: "aaa030", o: "eq", v: rp.aaa030 == null ? "" : String(rp.aaa030) },  // :151-153
      { c: "aaa110", o: "eq", v: String(rp.aaa020 || "") },  // :154-156 区划值错位写 aaa110 列(照抄+勘正候裁)
    ].filter(x => x.o === "nn" || (x.v !== "" && x.v != null));
    const p = { store: "tc07_listStore", page: String(sb.page), pageSize: String(sb.pageSize),
      sort: "atc900", order: "asc" };                        // :157 "order by atc900" 同形(pk 垫底=引擎增强)
    if (conds.length) p.__fx = JSON.stringify(conds);
    sb.busy = true;
    const tag = api.seqTag(sb); // 单452 M16 窄化: 序号令牌·busy 复位归新请求管
    api.iquery("REQ-c8cef43ed596431c83ede5d7aa96d0b7", p).then(resp => {
      if (api.isStale(sb, tag)) return; // 单452 硬序: stale 判置 then 体首行·慢响应丢弃不触回填
      sb.rows = resp.rows || []; sb.total = resp.totalCount || 0; sb.busy = false;
    }).catch(e => { if (api.isStale(sb, tag)) return; ElementPlus.ElMessage.error(e.message); sb.busy = false; }); // 单452: stale 失败不弹错
  }
  function sbReset() { // doResetSb :168-180 语义: 年月→当前月+区划→长春+户头清空(doClearAa03Bz :179), 仅清条件不重查
    const d = new Date();
    rp.ym = d.getFullYear() + String(d.getMonth() + 1).padStart(2, "0");
    rp.aaa020 = "220100000000";   // :177 吉林省长春市
    rp.aaa030 = null;
  }

  const numCols = ref([]);
  function pick(row, keys) {
    const out = [];
    for (const k of keys) {
      const v = row[k];
      if (typeof v === "number" || (typeof v === "string" && v && !isNaN(v))) out.push(v);
    }
    return out;
  }

  WB.pages.yue = {
    template: `
    <div class="page">
      <el-form inline @submit.prevent>
        <el-form-item label="险种">
          <el-select v-model="rp.kind" style="width:110px" @change="rows = []; detailRows = []">
            <el-option v-for="l in LINES" :key="l.key" :value="l.key" :label="l.label"/>
          </el-select>
        </el-form-item>
        <el-form-item label="年月">
          <el-date-picker v-model="rp.ym" type="month" value-format="YYYYMM" style="width:120px"/>
        </el-form-item>
        <el-form-item>
          <wb-dsf-tip menu="员工异动/补退费管理(六险种)" :page="cur().page"
            area="月转款情况" btn="重建(月情况)" note="调对应 PRC_*月情况: 守卫(减员未审核/已确认跳过)→清表→按单元×在保员工经险金引擎重建 TJ 台账">
            <el-button type="primary" :loading="rp.busy" @click="rebuild">重建月台账</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="员工异动/补退费管理(六险种)" :page="cur().page"
            area="月转款情况" btn="查询">
            <el-button @click="load">查询台账</el-button>
          </wb-dsf-tip>
        </el-form-item>
        <el-form-item required label="户头">
          <el-select v-model="rp.aaa030" clearable style="width:200px" @change="rows = []; detailRows = []; loadHeads()">
            <el-option v-for="h in heads" :key="h.aaa030 + '-' + h.aaa100" :value="h.aaa030"
                       :label="h.aaa030 + ' ' + (h.aaa031 || '')"/>
          </el-select>
        </el-form-item>
        <el-form-item required label="参保属地">
          <el-select v-model="rp.aaa020" clearable style="width:200px">
            <el-option v-for="d in districts" :key="d.id" :value="d.id" :label="(d.label || '') + ' ' + d.id"/>
          </el-select>
        </el-form-item>
        <!-- 299 批 I107 P3: tj06 行级过滤域两件(旧 tdcbj_cont.jsp :59-:68 form_1 renderType
             aac003/aac002 亲读; 查询走 查询台账/重建 共用 load(), 条件空省略) -->
        <el-form-item v-if="cur().tj06" label="姓名">
          <el-input v-model="rp.tjf.aac003" style="width:100px" clearable/>
        </el-form-item>
        <el-form-item v-if="cur().tj06" label="身份证号">
          <el-input v-model="rp.tjf.aac002" style="width:150px" clearable/>
        </el-form-item>
        <el-form-item>
          <wb-dsf-tip menu="员工异动/补退费管理(六险种)" :page="cur().page"
            area="月转款确认" btn="月转款确认" note="PRC_月转款确认: TABNAME 白名单(TJ0A~F)→主表 AAEZZZ='1'+经办, 明细 AAE013='1'; 已确认月重建静默跳过">
            <el-button v-if="!cur().tj06" size="small" type="danger" @click="confirm">月转款确认</el-button>
          </wb-dsf-tip>
        </el-form-item>
      </el-form>
      <div v-if="rp.log" class="kv">{{ rp.log }}</div>

      <h4>{{ cur().label }}月台账汇总</h4>
      <el-table :data="rows" size="small" border :height="tH(360)" @row-click="loadDetail" highlight-current-row>
        <el-table-column prop="atb931" label="结算单元" min-width="140" show-overflow-tooltip/>
        <el-table-column prop="aab004" label="单位" min-width="150" show-overflow-tooltip/>
        <el-table-column label="人数" width="70"><template #default="{row}">{{ row.atj0a2 ?? row.atj0b2 ?? row.atj0c2 ?? row.atj0d2 ?? row.atj0e2 ?? row.atj0f2 }}</template></el-table-column>
        <el-table-column label="应收合计" width="110"><template #default="{row}">{{ row.atj0a7 ?? row.atj0b5 ?? row.atj0c5 ?? row.atj0d5 ?? row.atj0e5 ?? row.atj0f5 }}</template></el-table-column>
        <el-table-column label="补缴人数" width="90"><template #default="{row}">{{ bqNum(row) ?? "-" }}</template></el-table-column>
        <el-table-column label="补缴合计" width="110"><template #default="{row}">{{ bqSum(row) ?? "-" }}</template></el-table-column>
        <el-table-column label="状态" width="80"><template #default="{row}">
          <el-tag size="small" :type="row.aaezzz === '1' ? 'success' : 'info'">{{ stTag(row.aaezzz) }}</el-tag>
        </template></el-table-column>
        <!-- 单470 批4: aae036 经办时间显示纯化(裸 prop→template 槽纯串截 yyyy-MM-dd·同 518
             裁定显示契约复刻旧 91 形·wire WB-yue/main aae036 iso_t×20 实证·页面 return 无
             api=纯串截零依赖形·可逆=还原裸 prop 即回批3 态) -->
        <el-table-column prop="aae036" label="经办时间" width="150">
          <template #default="{row}">{{ row.aae036 ? String(row.aae036).slice(0, 10) : "" }}</template>
        </el-table-column>
      </el-table>
      <div class="kv">点行看明细; 应收合计口径因险种而异(社保 ATJ0A7 含补缴滞纳金/工伤 ATJ0F5=工伤单位缴 等, 旧系统忠实)。补缴列仅社保/省医保/工伤有表头 _B 口径(市医保/公积金补缴藏于明细 ATJ000='2' 行)。</div>

      <h4>明细
        <el-checkbox v-model="rp.bqOnly" size="small" style="margin-left:12px">只看补缴(ATJ000='2')</el-checkbox>
      </h4>
      <el-table v-if="detailRows.length" :data="bqRows()" size="small" border max-height="300">
        <el-table-column prop="aac003" label="姓名" width="90"/>
        <el-table-column prop="aac002" label="身份证号码" width="170"/>
        <el-table-column prop="aaa001" label="个人编号" width="100"/>
        <el-table-column prop="atb931" label="结算单元" min-width="130" show-overflow-tooltip/>
        <el-table-column label="缴费/补缴" width="90"><template #default="{row}">
          <el-tag size="small" :type="row.atj000 === '2' ? 'warning' : 'success'">{{ row.atj000 === '2' ? '补缴' : '缴费' }}</el-tag>
        </template></el-table-column>
        <el-table-column prop="atj0aa" label="当月新增" width="80"/>
        <template v-for="k in Object.keys(detailRows[0]).filter(k => !['aae002','atc900','atj000','atb930','atb931','aab001','aaa030','aaa031','aaa020','aaa021','aac003','aac002','aaa001','atj0aa','aae011','aae017','aae036','aae019','aae020','aae022'].includes(k))" :key="k">
          <el-table-column :prop="k" width="105">
              <template #header>
                <div style="line-height:1.15;padding:1px 0">
                  <div>{{ zh(k) }}</div>
                  <div v-if="zh(k) !== k" style="font-size:11px;color:#909399;font-weight:400">{{ k }}</div>
                </div>
              </template>
            </el-table-column>
        </template>
      </el-table>

      <h4>月垫付台账 (TJ0Z, tdce:53 保险月垫付情况)</h4>
      <div style="margin-bottom:8px">
        <wb-dsf-tip menu="员工管理" page="tdce(53) 保险月垫付情况" area="月垫付" btn="生成垫付情况"
          note="PRC_月垫付情况: 编排器硬序 社保11→医保21/22→工伤31/32→公积金41/42(清欠金额依次扣除, 次序不可调); V_TB96 三分支判定 — 无结算记录/欠费('1','2')→全额垫付, 已到账('0')且额度不足→差额(公式只减 BX_ZJ 不减前序额度, 旧系统忠实)">
          <el-button type="warning" :loading="rp.dfBusy" @click="dfCreate">生成垫付台账</el-button>
        </wb-dsf-tip>
        <el-button size="small" @click="dfLoad">查询垫付台账</el-button>
        <el-form-item label="月转款类别" style="margin-bottom:0"><!-- #35 ttype=旧 tdce jsid_ttype codelist·lemis_codelist_ttype 七类·门2 承载 -->
          <el-select v-model="rp.dft" placeholder="月转款类别" style="width:130px" size="small">
            <el-option v-for="(lbl, tv) in TTYPE_LABEL" :key="tv" :value="tv" :label="lbl"/>
          </el-select>
        </el-form-item>
        <wb-dsf-tip menu="员工管理" page="tdce(53) 保险月垫付情况" area="月垫付" btn="打印"
          note="tdce_cont.js doPrint(:143-159): 门1 validate「请校验必录项!」+门2 ttype 空「请选择月转款类别!」(均半角!·:146/:149 verbatim)→Report-ResultAction.do reportId=38377d9d para=&amp;aaa030&amp;aae002&amp;ttype(:152-154 verbatim)→M22 引擎; 新: /wb/report-pilot/static 同参替换(541 social 先例形)">
          <el-button size="small" type="primary" @click="dfPrint">打印汇总表</el-button>
        </wb-dsf-tip>
        <wb-dsf-tip menu="员工管理" page="tdce(53) 保险月垫付情况" area="月垫付" btn="导出"
          note="grid_1 toolbar export=1(tdbp_cont.jsp:119 族·toolbar.js:278)→客户端导出=当前页 Blob; 新: api.csvDownload 18 列 verbatim(grid_1 renderType 序+ds.js label·与打印异链分立)">
          <el-button size="small" @click="dfExport">导出台账</el-button>
        </wb-dsf-tip>
      </div>
      <div v-if="rp.dfLog" class="kv">{{ rp.dfLog }}</div>
                      <wb-cols-panel v-if="!legacyOn()" :k="'yue|' + '#0'" :all="tsAll('yue|' + '#0', YUE_COLS)" :def="YUE_COLS"></wb-cols-panel>
<el-table v-if="(rp.dfRows.length) && !legSwap('yue|', 0)" :data="rp.dfRows" size="small" border max-height="300">
        <el-table-column label="险种" width="90"><template #default="{row}">{{ ttypeLabel(row.ttype) }}</template></el-table-column>
        <el-table-column v-if="colOn('yue|' + '#0', 'atb931')" prop="atb931" label="结算单元" min-width="130" show-overflow-tooltip/>
        <el-table-column v-if="colOn('yue|' + '#0', 'aab004')" prop="aab004" label="单位" min-width="150" show-overflow-tooltip/>
        <el-table-column v-if="colOn('yue|' + '#0', 'pnum_z')" prop="pnum_z" label="缴费人数" width="85"/>
        <el-table-column v-if="colOn('yue|' + '#0', 'mnum_sum_z')" prop="mnum_sum_z" label="缴费合计" width="105"/>
        <el-table-column v-if="colOn('yue|' + '#0', 'pnum_b')" prop="pnum_b" label="补缴人数" width="85"/>
        <el-table-column v-if="colOn('yue|' + '#0', 'mnum_sum_b')" prop="mnum_sum_b" label="补缴合计" width="105"/>
        <el-table-column v-if="colOn('yue|' + '#0', 'mnum_sum')" prop="mnum_sum" label="转款合计" width="105"/>
        <el-table-column label="垫付" width="80"><template #default="{row}">
          <el-tag size="small" :type="row.dfsign === '1' ? 'danger' : 'info'">{{ row.dfsign === '1' ? '垫付' : '未垫' }}</el-tag>
        </template></el-table-column>
        <el-table-column v-if="colOn('yue|' + '#0', 'dfmoney')" prop="dfmoney" label="垫付金额" width="105"/>
        <el-table-column v-if="colOn('yue|' + '#0', 'zzz019')" prop="zzz019" label="业务员" width="90"/>
        <el-table-column v-if="colOn('yue|' + '#0', 'aae036')" prop="aae036" label="经办时间" width="150">
          <template #default="{row}">{{ row.aae036 ? String(row.aae036).slice(0, 10) : "" }}</template>
        </el-table-column>
        <!-- 单475 可选时刻列: 同 aae036 wire 值第二显示槽+aae136 新增候选(默认隐藏勾选即显) -->
        <el-table-column v-for="c in tsCols('yue|' + '#0', YUE_COLS)" :key="c" :prop="c" min-width="150" :label="zh(c)" :formatter="tsFmt"/>
      </el-table>
                <wb-legacy-table v-if="legSwap('yue|', 0)" :face="'yue|'" :ti="0" :rows="rp.dfRows" :height="300"></wb-legacy-table>


      <!-- 299 池② I093 P4: 保险差异说明查询面(旧 tdcba tab1·grid_1 六 cells JSP :77-84 verbatim) -->
      <div v-if="rp.kind === 'medical'" style="margin-top:16px">
        <h4>保险差异说明查询 (旧 tdcba tab1 · TC07_LIST)</h4>
        <div style="margin-bottom:8px">
          <wb-dsf-tip menu="员工异动/补退费管理(六险种)" page="td/c/ba 市医保月转款情况(8)" area="tab1 保险差异说明" btn="查询"
            note="旧 doQuerySb tdcba_cont.js :135-167: fixed「 comm_2 is not null 」直拼→__fx nn 绑参承接(299 A45 架构件); 业务年月值错位写 aae003 列(:149)/区划值错位写 aaa110 列(:155)=旧 label≠列 照抄+列语义勘正候裁; form_1.validate() 门不可达(JSP 无 required 实锚); order by atc900(:157)→sort asc 同形; REQ-c8cef43ed596431c83ede5d7aa96d0b7/tc07_listStore 同号直用">
            <el-button type="primary" size="small" :loading="sb.busy" @click="sbQuery(1)">查询</el-button>
          </wb-dsf-tip>
          <el-button size="small" @click="sbReset">重置</el-button>
          <span class="kv">重置=doResetSb :168-180: 年月→当前月+区划→长春+户头清空, 仅清条件不重查(旧另切回 tab1=新面无内嵌页签无对应); 旧 page_init 预置户头 1/吉林省彩虹(:189-190)=新面无预置(既有 yue 行为维持·申报); 转款汇总键(reportId a96e2fdd :130)=报表引擎池挂账</span>
        </div>
        <el-table :data="sb.rows" size="small" border :height="tH(300)">
          <el-table-column v-for="c in SB_COLS" :key="c" :prop="c"
            :min-width="c === 'comm_2' ? 460 : (c === 'atb931' ? 200 : (c === 'aac002' ? 150 : 110))"
            show-overflow-tooltip>
            <template #header>
              <div style="line-height:1.15;padding:1px 0">
                <div>{{ zh(c) }}</div>
                <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
              </div>
            </template>
          </el-table-column>
        </el-table>
        <wb-pager :page="sb.page" :page-size="sb.pageSize" :total="sb.total" @change="(p, s) => sbQuery(p, s)"/>
      </div>
    </div>`,
    setup() {
      // 顶层 onMounted 无组件实例=永不触发(Vue 生产版静默 no-op), 加载放 setup 内直调
      api.wb("/units").then(u => { units.value = u || []; }).catch(() => {});
      loadHeads();
      // 单475 可选时刻列(T3 批1): yue 主网格 wire=tc90_yy aae036 承载 4645/aae136 3558 非零
      // (aae136 原列不在面板=新增候选边例如实注·pretui_b1_final)。默认隐藏勾选即显·
      // :255 汇总网格 aae036 固定列不动(非本面板域)。
      const YUE_COLS = ["atb931", "aab004", "pnum_z", "mnum_sum_z", "pnum_b", "mnum_sum_b", "mnum_sum", "dfmoney", "zzz019", "aae036"];
      const TS_POOL = { "yue|#0": ["aae036__ts", "aae136__ts"] };
      const tsAll = (k, base) => base.concat(TS_POOL[k] || []);
      const tsCols = (k, base) => (TS_POOL[k] || []).filter(c => WB.colsOn(k, c, base));
      const tsFmt = (row, column) => { const v = row[String(column.property).slice(0, -4)]; return v ? String(v).replace("T", " ").slice(0, 19) : ""; };
      return { rp, LINES, units, heads, districts, rows, detailRows, cur,
        loadHeads, rebuild, load, loadDetail, confirm, stTag,
        bqNum, bqSum, bqRows, dfCreate, dfLoad, dfPrint, dfExport,
        sb, SB_COLS, sbQuery, sbReset,
        ttypeLabel: (t) => TTYPE_LABEL[t] || (t || "-") , TTYPE_LABEL, zh: WB.zh, YUE_COLS, tsAll, tsCols, tsFmt };
    },
  };
})();
