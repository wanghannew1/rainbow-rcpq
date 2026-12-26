/* 合同批量导入(东软 tdb/p 四弹窗工作台化): 模板下载 → Excel 上传(/import/sys 通用引擎落批次)
   → 校验(/proc) → 批次预览 → 提交 → 转对应后手(新签→审核台; 续签/更新/新增保险→直接落账)。
   四路模板: 新签 tc90_impnew(60 列, 忠实化后=桥单 106, 原 tc90_bp 54 列) / 更新 tc90_bp2(15 列) /
   续签 tc90_bp3(9 列) / 新增保险 tc90_bp4(13 列)。
   东软原版: tdbp_cont.jsp 同页五弹窗(新签/终止/更新/续签/新增保险); 终止批量走 change 页
   (/wb/terminate-batch 表单路线), 本页补齐其余四路的 Excel 面。
   单位/协议/结算单元与费用开始年月(aae002/aaa203)不在模板列内 —— 东软即弹窗公共参数,
   经 parameters 透传写入批次行; 费用年月恒填下月(AA95 时限守卫: 每月 5 号后当月不可新办)。 */
(() => {
  const { reactive, ref, computed, watch, onMounted } = Vue;
  const { api } = WB;
  const PKG = "PKG_派遣批量导入.";

  const TABS = [
    { key: "bp", id: "tc90_impnew", label: "新签导入", sheet: "合同批量导入模板",
      cols: 60, head: 4, check: "PRC_员工导入校验", commit: "PRC_员工导入提交",
      gate: ["3", "4"],
      page: "td/b/p 派遣员工管理·新签导入弹窗",
      note: "Excel 60 列(人员/合同/五险一金参保全列, 东软同款 tc90_impnew 版式, 旧弹窗静态模板一致); 模板前 4 行为表头(列头第 4 行, 数据自第 5 行); 民族/联系电话/证件有效期/费用开始年月等在模板列内填(AA95: 费用开始年月须≥下月); 弹窗仅透传 单位/协议/结算单元 4 参(东软弹窗同款); 提交后生成 AC01/TC90/TC90_LIST/TB91(20·2 待审), 转新签审核台" },
    { key: "bp2", id: "tc90_bp2", label: "更新导入", sheet: "人才派遣员工合同更新表",
      cols: 15, head: 4, check: "PRC_员工更新校验", commit: "PRC_员工更新提交",
      gate: ["3"],
      page: "td/b/p 派遣员工管理·更新导入弹窗",
      note: "按【身份证+姓名+结算单元】匹配生效合同, 只更新填了的列(联系电话/员工号/部门/岗位/职业病/服务费/工会/银行账号等); 提交直接落账 TC90+TC90_LIST" },
    { key: "bp3", id: "tc90_bp3", label: "续签导入", sheet: "人才派遣员工合同续签表",
      cols: 9, head: 4, check: "PRC_员工续签校验", commit: "PRC_员工续签提交",
      gate: ["3"],
      page: "td/b/p 派遣员工管理·续签导入弹窗",
      note: "按【身份证+姓名】匹配生效合同(atb90r='3'); 提交写签订历史 TC90_QDLS 并置 atc90f='2'(已续签)" },
    { key: "bp4", id: "tc90_bp4", label: "新增保险导入", sheet: "人才派遣员工新增保险表",
      cols: 13, head: 4, check: "PRC_新增保险校验", commit: "PRC_新增保险提交",
      gate: ["3"],
      page: "td/b/p 派遣员工管理·新增保险导入弹窗",
      note: "给在保合同新增险种: 填各险种参保属地/参保年月/缴费基数; 匹配【身份证+姓名】有效合同" },
  ];

  const st = reactive({
    tab: "bp", aab001: null, atb900: null, atb930: null,
    baseErr: "", busy: false,
  });
  // 60 列 impnew 版式自带 民族/人员类别/联系电话/证件有效期/服务费 等列(东软弹窗同款,
  // parameters 只透传 单位/协议/结算单元 4 参) — 勿再补默认参数透传, 会覆盖 Excel 填值(探针实证)
  // 每路独立的批次运行态: {file, ace, baz002, overlong, log, rows, table}
  const runs = reactive({});
  TABS.forEach(t => { runs[t.key] = reactive({ file: null, ace: null, baz002: null,
    overlong: [], log: "", rows: [], table: "", busy: false }); });

  const units = ref([]); const agreementsAll = ref([]); const settleUnits = ref([]);
  const agreements = computed(() => st.aab001
    ? agreementsAll.value.filter(a => a.aab001 === st.aab001) : agreementsAll.value);
  const settleOptions = computed(() => st.aab001
    ? settleUnits.value.filter(s => s.aab001 === st.aab001) : settleUnits.value);
  const cur = () => TABS.find(x => x.key === st.tab) || TABS[0];

  // 三向联动(同 hire 页): 单位变化 → 协议/结算单元过滤 + 失配清空 + 唯一自动选中
  watch(() => st.aab001, () => {
    const ss = settleOptions.value;
    if (!st.atb930 || !ss.some(s => s.atb930 === st.atb930)) {
      st.atb930 = ss.length === 1 ? ss[0].atb930 : null;
    }
    const ags = agreements.value;
    if (!st.atb900 || !ags.some(a => a.atb900 === st.atb900)) {
      st.atb900 = ags.length === 1 ? ags[0].atb900 : null;
    }
  });
  function onAgreementChange(v) {
    const a = agreementsAll.value.find(x => x.atb900 === v);
    if (a && st.aab001 !== a.aab001) st.aab001 = a.aab001;
  }
  function onSettleChange(v) {
    const s = settleUnits.value.find(x => x.atb930 === v);
    if (s) {
      if (s.atb900 && st.atb900 !== s.atb900) st.atb900 = s.atb900;
      if (st.aab001 !== s.aab001) st.aab001 = s.aab001;
    }
  }

  // 费用开始年月: AA95 时限守卫要求下月起(与 e2e 同法, 动态算不硬编码)
  function nextMonth() {
    const d = new Date();
    const y = d.getFullYear() + (d.getMonth() === 11 ? 1 : 0);
    const m = (d.getMonth() + 1) % 12 + 1;
    return `${y}${String(m).padStart(2, "0")}`;
  }

  async function loadBase() {
    st.baseErr = "";
    try {
      units.value = (await api.wb("/units")) || [];
      settleUnits.value = (await api.wb("/settle-units")) || [];
      agreementsAll.value = (await api.wb("/agreements").catch(() => [])) || [];
      if (!units.value.length) st.baseErr = "单位清单为空(接口通但无数据)";
    } catch (e) { st.baseErr = "基础数据加载失败: " + e.message; }
  }

  // 一键流(用户口径: 选 Excel→上传导入→校验 合一个): 选完文件即自动上传, 上传成功自动校验
  function onFile(t, ev) {
    runs[t.key].file = ev.target.files[0] || null;
    ev.target.value = ""; // 允许重选同一文件再次触发 change
    if (runs[t.key].file) upload(t);
  }

  function pickFile(t) {
    if (!st.aab001 || !st.atb900 || !st.atb930) {
      ElementPlus.ElMessage.warning("单位 / 派遣协议 / 结算单元都要先选(东软弹窗公共参数, 透传批次行)"); return;
    }
    document.getElementById("file_" + t.key)?.click();
  }

  function summary(t) {
    const rows = runs[t.key].rows || [];
    const bad = rows.filter(r => r.ace10a === "2").length;
    return `共 ${rows.length} 行` + (bad ? `, 拒绝 ${bad} 行` : ", 全部可提交");
  }

  async function loadBatch(t) {
    const r = runs[t.key];
    if (!r.ace) return;
    try {
      const b = await api.wb("/batch/" + r.ace);
      r.rows = b.rows || []; r.table = b.table || "";
    } catch (e) { r.log += "批次查询失败: " + e.message + "\n"; }
  }

  // 东软弹窗[导入]键 → 通用导入引擎: POST /import/sys/{模板} (file + parameters 透传列)
  async function upload(t) {
    const r = runs[t.key];
    if (!r.file) { ElementPlus.ElMessage.warning("先选择模板 Excel"); return; }
    if (!st.aab001 || !st.atb900 || !st.atb930) {
      ElementPlus.ElMessage.warning("单位 / 派遣协议 / 结算单元都要选(东软弹窗公共参数, 透传批次行)"); return;
    }
    const unit = units.value.find(u => u.aab001 === st.aab001);
    // 新签(tc90_impnew 60 列)忠实东软弹窗: 只透传 4 参, 费用开始年月等以 Excel 列值为准(透传会覆盖填表值);
    // 其余三路维持原参数面(aae002/aaa203 恒下月, AA95 守卫)
    const params = {
      aab001: st.aab001, aab004: unit ? unit.aab004 : "单位名",
      atb900: st.atb900, atb930: st.atb930,
      aae011: api.store.oper.aae011,
    };
    if (t.key !== "bp") {
      params.aae002 = nextMonth();
      params.aaa203 = nextMonth();
    }
    r.busy = true; r.log = ""; r.rows = []; r.overlong = [];
    try {
      const fd = new FormData();
      fd.append("file", r.file);
      fd.append("parameters", JSON.stringify(params));
      const resp = await fetch("/import/sys/" + t.id, { method: "POST", body: fd });
      const j = await resp.json();
      if (!j.succeed) {
        r.log = "导入失败: " + (j.msg || resp.status);
        ElementPlus.ElMessage.error(j.msg || "导入失败");
      } else {
        r.ace = (j.ce10 || [])[0]; r.baz002 = j.baz002;
        r.overlong = j.errors || [];
        r.log = `导入成功: 批次 ${r.ace}, 流水号 ${r.baz002}`;
        if (r.overlong.length) r.log += `, 超长列 ${r.overlong.length} 处(仍已入库, 前 5: ${r.overlong.slice(0, 5).join(" / ")})`;
        await loadBatch(t);
        await check(t, true); // 一键流: 上传成功自动校验(保留导入日志, 结果追加在后)
      }
    } catch (e) { r.log = "导入异常: " + e.message; }
    r.busy = false;
  }

  // 东软弹窗[校验]键 → /proc 校验过程(逐行规则检查, 结果写回批次行 ace10a/ace10b)
  // keep=true(一键流自动调): 追加在导入日志后; 手动点校验则覆盖
  async function check(t, keep) {
    const r = runs[t.key];
    if (!r.ace) { ElementPlus.ElMessage.warning("先上传 Excel 生成批次"); return; }
    r.busy = true;
    try {
      await api.proc(PKG + t.check, { ace100: String(r.ace), aae011: api.store.oper.aae011 });
      await loadBatch(t);
      r.log = (keep && r.log ? r.log + "\n" : "") + "校验完成: " + summary(t) + (runs[t.key].rows.some(x => x.ace10a === "2")
        ? " — 有拒绝行(见表原因列), 修正后重新导入" : " — 全部通过, 可提交");
    } catch (e) { r.log = "校验失败: " + e.message; }
    r.busy = false;
  }

  // 东软弹窗[提交]键 → /proc 提交过程(有拒绝行时提交会跳过拒绝行/全跳, 先校验再提交)
  // 旧弹窗 checkIsHave 门(tdbp_dialog_import*.js doCommit): 点击先服务端实数符合行,
  // 0 行 → "没有符合条件的数据!" 且不调过程(新签门 ace10a ('3','4'), 更新/续签/新增保险门 '3';
  // 校验键旧版无门, 不加)。过程侧空选集本就静默空转, 门在前端=忠实补齐。
  async function commit(t) {
    const r = runs[t.key];
    if (!r.ace) { ElementPlus.ElMessage.warning("先上传并校验"); return; }
    await loadBatch(t); // 旧门=getCountByHql 点击时实查, 非页面缓存
    if (!(r.rows || []).some(x => t.gate.includes(String(x.ace10a)))) {
      ElementPlus.ElMessage.warning("没有符合条件的数据!");
      return;
    }
    try {
      await ElementPlus.ElMessageBox.confirm(
        `提交批次 ${r.ace}(${summary(t)})?\n提交后: ${t.key === "bp" ? "生成 AC01/TC90 待审行, 转新签审核台" : "直接落账合同表"}`,
        "导入提交");
    } catch (e) { return; }
    r.busy = true;
    try {
      await api.proc(PKG + t.commit, { ace100: String(r.ace), aae011: api.store.oper.aae011 });
      await loadBatch(t);
      r.log = (r.log || "") + "\n提交完成: " + summary(t) +
        (t.key === "bp" ? " — 转【新签审核台】页签复核" : " — 合同已落账, 可在合同查询面核对");
      ElementPlus.ElMessage.success("提交完成");
    } catch (e) { r.log = (r.log || "") + "\n提交失败: " + e.message; }
    r.busy = false;
  }

  // 东软弹窗[模板下载]键: 新系统由 sys_import_mapping 反向生成(旧系统为静态 .xls)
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

  WB.pages.imports = {
    template: `
    <div class="page">
      <h4>① 单位 / 协议 / 结算单元 <span style="font-weight:400;font-size:12px;color:#909399">(东软弹窗公共参数, 透传批次行; 更新/续签/新增保险的费用开始年月自动填下月, 新签以模板列为准)</span></h4>
      <div v-if="st.baseErr" class="bad">{{ st.baseErr }}
        <el-button size="small" type="warning" plain @click="loadBase">重试</el-button></div>
      <el-form inline label-width="110px">
        <el-form-item required label="单位">
          <el-select v-model="st.aab001" filterable placeholder="选单位" style="width:280px">
            <el-option v-for="u in units" :key="u.aab001" :value="u.aab001"
                       :label="u.aab001 + ' ' + u.aab004"/>
          </el-select>
        </el-form-item>
        <el-form-item required label="派遣协议">
          <el-select v-model="st.atb900" filterable placeholder="选协议" style="width:200px" @change="onAgreementChange">
            <el-option v-for="a in agreements" :key="a.atb900" :value="a.atb900"
                       :label="a.atb900 + ' · ' + (a.aab004 || '')"/>
          </el-select>
        </el-form-item>
        <el-form-item required label="结算单元">
          <el-select v-model="st.atb930" filterable placeholder="选结算单元" style="width:220px" @change="onSettleChange">
            <el-option v-for="s in settleOptions" :key="s.atb930" :value="s.atb930"
                       :label="s.atb930 + ' ' + s.atb931"/>
          </el-select>
        </el-form-item>
      </el-form>

      <el-tabs v-model="st.tab">
        <el-tab-pane v-for="t in tabs" :key="t.key" :name="t.key"
                     :label="t.label + '(' + t.cols + '列)'">
          <div style="margin:6px 0">
            <wb-dsf-tip :menu="'派遣员工管理'" :page="t.page" area="导入弹窗" btn="模板下载"
              :note="'东软: 弹窗[模板下载]键下发静态 .xls; 新系统由 sys_import_mapping 配置反向生成 xlsx, 列头=映射中文名, 第 ' + t.head + ' 行为列头'">
              <el-button size="small" @click="downloadTemplate(t)">下载模板</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip :menu="'派遣员工管理'" :page="t.page" area="导入弹窗" btn="上传导入"
              note="东软: 弹窗[导入]键 → 通用导入引擎(ria_pojo doImport); 新系统 POST /import/sys/{模板号}, 批次号 CE10.ACE100, 批次行入 BP 表; 选文件即自动上传+自动校验(一键)">
              <input type="file" accept=".xls,.xlsx" style="display:none"
                     :id="'file_' + t.key" @change="ev => onFile(t, ev)"/>
              <el-button size="small" type="primary" plain @click="pickFile(t)">选择 Excel 上传并校验</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip :menu="'派遣员工管理'" :page="t.page" area="导入弹窗" btn="校验"
              :note="t.check + ' — 逐行身份证解析/代码项比对/有效合同冲突等, 结果写回批次行 ace10a(3 过/2 拒+ace10b 原因)'">
              <el-button size="small" type="warning" plain :disabled="!runs[t.key].ace || runs[t.key].busy"
                         @click="check(t)">校验</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip :menu="'派遣员工管理'" :page="t.page" area="导入弹窗" btn="提交"
              :note="t.commit + ' — ' + t.note">
              <el-button size="small" type="danger" plain :disabled="!runs[t.key].ace || runs[t.key].busy"
                         @click="commit(t)">提交</el-button>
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
              <el-table-column v-if="t.key === 'bp'" :formatter="fmtCol" prop="atc90a" label="合同类别" width="110"/>
              <el-table-column v-if="t.key === 'bp'" prop="atc90c" label="开始" width="100"/>
              <el-table-column v-if="t.key === 'bp' || t.key === 'bp3'" prop="atc90d" label="终止" width="100"/>
              <el-table-column v-if="t.key === 'bp'" prop="atc905" label="合同工资" width="90"/>
              <el-table-column v-if="t.key === 'bp2'" prop="aae005" label="联系电话" width="120"/>
              <el-table-column v-if="t.key === 'bp3'" :formatter="fmtCol" prop="atc90a" label="新合同类别" width="110"/>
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
    </div>`,
    setup() {
      // 单468 L50-214/215: 批次明细网格 atc90a(合同类别·bp 新签/bp3 续签两列)渲染层翻译——
      // ATC90A 拉取(AA10 正本·PG 实拍 3 行 2026-12-18)登记 WB.codeFmt; Excel 批次行纯码
      // ('1'/'2'/'3')查表译名, 全串 '1-固定期限' 前缀兼容(WB.fmtCell 双形态)。
      const T90A = reactive({});
      onMounted(() => {
        loadBase();
        api.wb("/codes?category=ATC90A").then(rows => {
          if (!rows || !rows.length) return;
          for (const r of rows) T90A[String(r.aaa102)] = r.aaa103;
          WB.codeFmt.atc90a = T90A;
        }).catch(() => { /* 拉取失败: 原码直显 */ });
      });
      return { st, runs, tabs: TABS, units, agreements, settleOptions,
        onAgreementChange, onSettleChange, loadBase,
        onFile, pickFile, upload, check, commit, downloadTemplate, api,
        fmtCol: WB.fmtCol };
    },
  };
})();
