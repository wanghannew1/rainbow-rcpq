/* 变更与退出: 合同续签(批次 tc90_bp3, 匹配生效合同, 写 TC90_QDLS + atc90f='2')
   与 合同终止(批次 tc90_bp1, 有效合同转审核 TB911=23, 已终审直接落报减年月)。
   端到端参照 e2e_business.py 步 10-11。
   单468 缺翻译修复波首批(L50 change 2 行): atc90a/atc90k 批次网格列 :formatter="fmtCol"
   +ATC90A/ATC90K 拉取登记 WB.codeFmt(L50-217/218)。 */

(() => {
  const { reactive, ref, onMounted } = Vue;
  const { api } = WB;

  const renew = reactive({ aac002: "", aac003: "", atc90c: "", atc90d: "", contract: null,
    log: "", busy: false });
  const term = reactive({ aac002: "", aac003: "", atc90i: "", atc90av: "", contract: null,
    log: "", busy: false });
  const renewRows = ref([]); const termRows = ref([]);

  function pickRenew(row) {
    renew.contract = row; renew.aac002 = row.aac002; renew.aac003 = row.aac003;
    if (row.atc90d) renew.atc90c = row.atc90d; // 默认次日起新约, 由业务员改
  }
  function pickTerm(row) {
    term.contract = row; term.aac002 = row.aac002; term.aac003 = row.aac003;
  }

  async function renewRun() {
    renew.busy = true; renew.log = ""; renewRows.value = [];
    try {
      const { ace100: ace } = await api.wb("/renew-batch",
        // 单487: el-date-picker 清空置 null→Jackson 非可空构造 400 断链→空串兜底过 Jackson,
        // 后端 INSERT 空串 null 化=旧模板空列等价(清空域走 proc「不能为空」拒绝行·旧形文案)
        { aac002: renew.aac002, aac003: renew.aac003, atc90c: renew.atc90c || "", atc90d: renew.atc90d || "" });
      await api.proc("PKG_派遣批量导入.PRC_员工续签校验",
        { ace100: String(ace), aae011: api.store.oper.aae011 });
      const b = await api.wb("/batch/" + ace);
      renewRows.value = b.rows || [];
      if (renewRows.value.some(r => r.ace10a === "2")) {
        renew.log = "校验存在拒绝行(无生效合同?), 见下表, 不提交。\n";
      } else if (!renewRows.value.some(r => r.ace10a === "3")) {
        // 单536: 空选集门=忠实复刻(单489 裁①·旧续签弹窗 tdbp_dialog_import3.js:76 本有
        // checkIsHave 门·新面移植丢失)·文案逐字对齐同页终止腿门形(change.js :59)·
        // 0 批次行(无匹配/INSERT...SELECT 零行)与全拒两态同拦·提交 proc 不再空调。
        renew.log = "没有符合条件的数据!(旧弹窗 checkIsHave 门) 不提交。\n";
      } else {
        await api.proc("PKG_派遣批量导入.PRC_员工续签提交",
          { ace100: String(ace), aae011: api.store.oper.aae011 });
        renew.log = "续签完成: atc90f='2', 签订历史已入 TC90_QDLS\n";
      }
    } catch (e) { renew.log = "错误: " + e.message + "\n"; }
    renew.busy = false;
  }

  async function termRun() {
    term.busy = true; term.log = ""; termRows.value = [];
    try {
      const { ace100: ace } = await api.wb("/terminate-batch",
        // 单487: 同上(清空 date-picker null→400 断链→空串兜底·后端 null 化走 proc 拒绝行)
        { aac002: term.aac002, aac003: term.aac003, atc90i: term.atc90i || "", atc90av: term.atc90av || "" });
      await api.proc("PKG_派遣批量导入.PRC_员工终止导入校验",
        { ace100: String(ace), aae011: api.store.oper.aae011 });
      const b = await api.wb("/batch/" + ace);
      termRows.value = b.rows || [];
      if (termRows.value.some(r => r.ace10a === "2")) {
        term.log = "校验存在拒绝行, 见下表, 不提交。\n";
      } else if (!termRows.value.some(r => r.ace10a === "3")) {
        // 旧弹窗 checkIsHave 门(tdbp_dialog_import1.js:47 doCommit, TC90_BP1): 服务端实数
        // 符合行(ace10a='3')为 0 → "没有符合条件的数据!" 且不调过程; 过程侧空选集静默空转, 门=忠实补齐。
        term.log = "没有符合条件的数据!(旧弹窗 checkIsHave 门) 不提交。\n";
      } else {
        await api.proc("PKG_派遣批量导入.PRC_员工终止导入提交",
          { ace100: String(ace), aae011: api.store.oper.aae011 });
        term.log = "终止已提交: 生效合同转审核(TB91 23), 已终审合同直接落报减年月\n";
      }
    } catch (e) { term.log = "错误: " + e.message + "\n"; }
    term.busy = false;
  }

  WB.pages.change = {
    template: `
    <div class="page">
      <h4>合同续签(批次 TC90_BP3; 找生效合同 atb90r='3' 带出单位要素)</h4>
      <wb-contract-pick @pick="pickRenew"/>
      <el-form inline style="margin-top:8px" @submit.prevent>
        <el-form-item label="身份证"><el-input v-model="renew.aac002" style="width:170px"/></el-form-item>
        <el-form-item label="姓名"><el-input v-model="renew.aac003" style="width:120px"/></el-form-item>
        <el-form-item label="新开始">
          <el-date-picker v-model="renew.atc90c" type="date" value-format="YYYY-MM-DD"
                          placeholder="2028-12-01" style="width:140px"/></el-form-item>
        <el-form-item label="新终止">
          <el-date-picker v-model="renew.atc90d" type="date" value-format="YYYY-MM-DD"
                          placeholder="2030-12-01" style="width:140px"/></el-form-item>
        <el-form-item><wb-dsf-tip menu="员工合同(变更/续签)" page="tdb/p 合同新增导入·续签弹窗" area="续签批次 TC90_BP3" btn="校验/提交" note="匹配生效合同→写签订历史 TC90_QDLS+atc90f='2'">
          <el-button type="primary" :loading="renew.busy" @click="renewRun">校验+提交</el-button>
        </wb-dsf-tip></el-form-item>
      </el-form>
      <pre class="log" v-if="renew.log">{{ renew.log }}</pre>
      <el-table v-if="renewRows.length" :data="renewRows" size="small" border style="margin-bottom:8px">
        <el-table-column prop="aac003" label="姓名" width="100"/>
        <el-table-column :formatter="fmtCol" prop="atc90a" label="新合同类别" width="110"/>
        <el-table-column prop="atc90c" label="新开始" width="100"/>
        <el-table-column prop="atc90d" label="新终止" width="100"/>
        <el-table-column label="校验" width="80">
          <template #default="{ row }">
            <el-tag :type="api.batchType(row.ace10a)" size="small">{{ api.batchLabel(row.ace10a) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="ace10b" label="原因" min-width="200" show-overflow-tooltip/>
      </el-table>

      <h4>合同终止(批次 TC90_BP1; 终止日期/工资结束年月, 终止原因固定 09-职工个人原因)</h4>
      <wb-contract-pick @pick="pickTerm"/>
      <el-form inline style="margin-top:8px" @submit.prevent>
        <el-form-item label="身份证"><el-input v-model="term.aac002" style="width:170px"/></el-form-item>
        <el-form-item label="姓名"><el-input v-model="term.aac003" style="width:120px"/></el-form-item>
        <el-form-item label="终止日期">
          <el-date-picker v-model="term.atc90i" type="date" value-format="YYYY-MM-DD"
                          placeholder="2028-12-31" style="width:140px"/></el-form-item>
        <el-form-item label="工资结束年月">
          <el-date-picker v-model="term.atc90av" type="month" value-format="YYYYMM"
                          placeholder="202812" style="width:120px"/></el-form-item>
        <el-form-item><wb-dsf-tip menu="员工合同(变更/终止)" page="tdb/b 合同解除(终止弹窗)" area="终止批次 TC90_BP1" btn="校验/提交" note="PRC_员工终止导入提交: 报减名册/工资结束年月 atc90av/费用结束年月 aae003; 有效合同走审核 TB911=23">
          <el-button type="danger" :loading="term.busy" @click="termRun">校验+提交</el-button>
        </wb-dsf-tip></el-form-item>
      </el-form>
      <pre class="log" v-if="term.log">{{ term.log }}</pre>
      <el-table v-if="termRows.length" :data="termRows" size="small" border>
        <el-table-column prop="aac003" label="姓名" width="100"/>
        <el-table-column prop="atc90i" label="终止日期" width="110"/>
        <el-table-column prop="aae003" label="费用结束" width="100"/>
        <el-table-column :formatter="fmtCol" prop="atc90k" label="终止原因" width="140"/>
        <el-table-column label="校验" width="80">
          <template #default="{ row }">
            <el-tag :type="api.batchType(row.ace10a)" size="small">{{ api.batchLabel(row.ace10a) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="ace10b" label="原因" min-width="200" show-overflow-tooltip/>
      </el-table>
    </div>`,
    setup() {
      // 单468 L50-217/218: 续签批次 atc90a(新合同类别)/终止批次 atc90k(终止原因)渲染层翻译——
      // ATC90A 3 行/ATC90K 15 行(PG aa10 实拍 2026-12-18·白名单既册零后端); 拉取登记
      // WB.codeFmt, 网格 :formatter="fmtCol" 统一收割(仿旧表 cell() 同享)。
      const T90A = reactive({}), T90K = reactive({});
      onMounted(() => {
        for (const [cat, mp] of [["ATC90A", T90A], ["ATC90K", T90K]]) {
          api.wb("/codes?category=" + encodeURIComponent(cat)).then(rows => {
            if (!rows || !rows.length) return;
            for (const r of rows) mp[String(r.aaa102)] = r.aaa103;
          }).catch(() => { /* 拉取失败: 原码直显 */ });
        }
        WB.codeFmt.atc90a = T90A; WB.codeFmt.atc90k = T90K;
      });
      return { renew, term, renewRows, termRows, pickRenew, pickTerm, renewRun, termRun, api,
        fmtCol: WB.fmtCol };
    },
  };
})();
