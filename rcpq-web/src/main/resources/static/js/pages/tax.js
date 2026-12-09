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

  // ── 回盘/导入五路(与 special.js 同构: 上传→校验→批次预览→提交) ──
  const IMPORTS = [
    { key: "aq", id: "tc30_bp_a", label: "累计附加扣除回盘", sheet: "薪金所得回盘",
      pkg: PKG_TAX, check: "PRC_薪金所得回盘校验", commit: "PRC_薪金所得回盘提交",
      page: "td/c/aq 累计附加扣除(07 §2)", twoParam: false,
      note: "Excel→TC30_BP(旧 importId=tc30_bp_a verbatim[tdcaq_dialog_import.js doImport 实文], "
          + "277 件①修复: 原误绑 tc30_bp 7 列映射无所得期间列恒拒); 校验回填 ATC900/户头/AAE002"
          + "(所得期间起 ABP003 必填 yyyy-mm-dd, 宽容斜分隔/紧凑)" },
    { key: "ap", id: "tc30_bp04", label: "新个税回盘", sheet: "新个税回盘",
      pkg: PKG_TAX, check: "PRC_新个税回盘校验", commit: "PRC_新个税回盘提交",
      page: "td/c/ap 新个税(07 §1)", twoParam: false,
      note: "Excel→TC30_BP04; 仅 MAX(ATC900) 匹配; 提交落 TC30 九列(累计收入额/减除/专项/应纳税所得额系)" },
    { key: "bk", id: "tc32_bp", label: "已申报人员回盘(不可用)", sheet: "税务员工导入",
      pkg: PKG_TAX, check: "PRC_税务员工导入校验", commit: "PRC_税务员工导入提交",
      page: "td/c/bk 已申报人员(07 §6)", twoParam: true,
      gate: ["3"], gmsg: "无可提交数据!",
      note: "⚠通道暂不可用(106 回执验收/107 单标注): 新生成模板 8 列中第 5 列为无映射空列——对真实 48 列税务回盘文件自第 5 列起错位一格, 当前不可用, 待模板面二阶段。Excel→TC32_BP; 提交过程内造新人(AC01 配号 baz001/002)+TC32(RYZT=ABP005); 重名/多行拒绝写行上" },
    { key: "br", id: "tc31_bp", label: "实际纳税回盘", sheet: "实际纳税回盘",
      pkg: PKG_TAX, check: "PRC_实际纳税回盘校验", commit: "PRC_实际纳税回盘提交",
      page: "td/c/br 实际纳税(07 §7)", twoParam: false,
      note: "Excel→TC31_BP; 门=补退税≠0 或减除费用=60000 才落 TC31; 门不过行静默不落库但标'1'" },
    { key: "i", id: "tc93_ssbp01", label: "实际税收导入", sheet: "税收导入",
      pkg: PKG_IMP, check: "PRC_导入校验", commit: "PRC_导入提交",
      page: "td/c/i 税收导入(07 §8)", twoParam: true,
      note: "Excel→TC93_SSBP(四类: 正常薪金/劳务报酬/年终奖/外籍); 校验含重复导入拒绝; 聚合消息逐字返回" },
  ];

  // ── 报盘三页(生成报盘按键→3 参 /proc; 高危约束见横幅) ──
  const BAOPAN = [
    { key: "ar", label: "人员增减报盘", proc: "PRC_税务人员增减", grid: "/tax/bp01",
      page: "td/c/ar 人员增减(07 §3)", exportName: "税务人员增减报盘",
      note: "三游标: 合同增员/工资增员(TC8M 当月)/合同减员(TC32 反查+无在册合同门); 生成 TC30_BP01" },
    { key: "as", label: "薪金报盘", proc: "PRC_税务薪金报盘", grid: "/tax/bp02",
      page: "td/c/as 薪金报盘(07 §4)", exportName: "税务薪金报盘",
      note: "双游标(合同存活五组条件/TC93 当月终止宽限); 六列聚合(AA-BE-BD-K / W4+W21 / BAA001~003 / CAA002); ⚠重新生成会覆盖已提交报盘行(源无守卫)" },
    { key: "at", label: "一次性奖金报盘", proc: "PRC_税务一次性奖金报盘", grid: "/tax/bp03",
      page: "td/c/at 奖金报盘(07 §5)", exportName: "税务一次性奖金报盘",
      note: "新签/终止合同事件月游标; 奖金额=SUM(TC93.ATC93K WHERE ATC931=报盘月); >0 才落 TC30_BP03(带提交态守卫)" },
  ];

  const st = reactive({ tab: "aq", ym: "", year: "", head: null, showAll: false, genBusy: false,
    genLog: "", cmpBusy: false, cmpLog: "", cmpResp: null, dbRows: [], codes: {}, allConfirm: false });
  const runs = reactive({});
  IMPORTS.forEach(t => { runs[t.key] = reactive({ file: null, ace: null, log: "", rows: [], table: "", agg: "", busy: false }); });
  BAOPAN.forEach(t => { runs[t.key] = reactive({ rows: [], busy: false }); });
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

  // 旧弹窗 checkIsHave 门仅 tdcbk:29(已申报人员回盘)有: 点击先服务端实数符合行(ace10a='3'),
  // 0 行 → "无可提交数据!" 且不调过程; ap/br/i 旧弹窗无此门, 不加(逐弹窗对旧)。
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
        </el-tab-pane>

        <el-tab-pane v-for="t in baopan" :key="t.key" :name="t.key" :label="t.label">
          <el-alert type="warning" :closable="false" style="margin-bottom:8px"
            title="高危: 生产户头(aaa030&lt;900000)生成报盘=整单元重算该月报盘数据(薪金报盘先清全部报盘行, 含已提交行)。默认仅列隔离户头, 放开需勾选下方高危开关。"/>
          <el-form inline label-width="100px">
            <el-form-item label="险金户头">
              <el-select v-model="st.head" filterable placeholder="选险金户头(aaa030)" style="width:260px">
                <el-option v-for="h in heads.filter(x => st.showAll || Number(x.aaa030) >= 900000)"
                           :key="h.aaa030" :value="String(h.aaa030)"
                           :label="h.aaa030 + ' ' + h.aaa031"/>
              </el-select>
              <el-checkbox v-model="st.showAll" style="margin-left:8px">显示生产户头(高危)</el-checkbox>
            </el-form-item>
            <el-form-item label="报盘年月">
              <el-input v-model="st.ym" placeholder="6 位, 如 202611" style="width:130px"/>
            </el-form-item>
            <wb-dsf-tip :menu="'税务组'" :page="t.page" area="主页面板" btn="生成报盘"
              :note="'PKG_税务接口.' + t.proc + '(aaa030/aae002/aae011) — ' + t.note">
              <el-button size="small" type="danger" plain :disabled="st.genBusy"
                         @click="genBaopan(t.key)">生成报盘</el-button>
            </wb-dsf-tip>
            <el-button size="small" plain @click="loadBpGrid(t.key)">刷新预览</el-button>
            <el-button size="small" plain @click="csv(runs[t.key].rows, t.exportName)">导出 CSV</el-button>
          </el-form>
          <div class="kv">{{ t.note }}</div>
          <pre class="log" v-if="st.genLog">{{ st.genLog }}</pre>
          <el-table v-if="runs[t.key].rows.length" :data="runs[t.key].rows" size="small" border :height="tH(380)">
            <el-table-column prop="aac003" label="姓名" width="100"/>
            <el-table-column prop="aac002" label="身份证" width="170"/>
            <el-table-column v-for="c in Object.keys(runs[t.key].rows[0] || {}).filter(x =>
              !['id','aac003','aac002'].includes(x))" :key="c" :prop="c"
              min-width="110" show-overflow-tooltip>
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
          <el-form inline label-width="90px">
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
            <el-button size="small" plain @click="loadDb">刷新</el-button>
            <el-button size="small" plain @click="csv(st.dbRows, '税收比对确认')">导出 CSV</el-button>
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
            <el-table-column prop="isbt" label="补贴" width="70"/>
            <el-table-column prop="aae214" label="状态" width="70"/>
            <el-table-column prop="bbb002" label="发放银行" width="90"/>
            <el-table-column label="操作" width="150">
              <template #default="{ row }">
                <el-button size="small" type="success" plain @click="confirmRow(row)">确认</el-button>
                <el-button size="small" plain @click="nobtRow(row)">不予补退</el-button>
              </template>
            </el-table-column>
          </el-table>
        </el-tab-pane>

        <el-tab-pane name="m" label="补退费查询">
          <el-form inline label-width="90px">
            <el-form-item label="年度">
              <el-input v-model="st.year" placeholder="4 位" style="width:120px"/>
            </el-form-item>
            <wb-dsf-tip :menu="'税务组'" :page="'td/c/m 补退费查询(07 §10)'" area="主页面板" btn="查询"
              note="TC93_DB 只读查询(东软: 全部导出/查询/清空); 新系统同源只读面">
              <el-button size="small" type="primary" plain @click="loadDb">查询</el-button>
            </wb-dsf-tip>
            <el-button size="small" plain @click="csv(st.dbRows, '补退费查询')">导出 CSV</el-button>
          </el-form>
          <el-table v-if="st.dbRows.length" :data="st.dbRows" size="small" border :height="tH(380)">
            <el-table-column prop="aac003" label="姓名" width="100"/>
            <el-table-column prop="aac002" label="身份证" width="170"/>
            <el-table-column prop="aae002" label="年度" width="70"/>
            <el-table-column prop="ssje" label="税收额" width="100"/>
            <el-table-column prop="bdce" label="补退差额" width="100"/>
            <el-table-column prop="isbt" label="补贴标志" width="90"/>
            <el-table-column prop="aae214" label="确认状态" width="90"/>
            <el-table-column prop="aaa031" label="户头" min-width="160" show-overflow-tooltip/>
          </el-table>
        </el-tab-pane>

      </el-tabs>
    </div>`,
    setup() {
      onMounted(loadBase);
      return { st, runs, imports: IMPORTS, baopan: BAOPAN, heads,
        onFile, pickFile, upload, check, commit, downloadTemplate,
        genBaopan, loadBpGrid, compare, loadDb, confirmRow, nobtRow, allConfirm, csv, api , zh: WB.zh };
    },
  };
})();
