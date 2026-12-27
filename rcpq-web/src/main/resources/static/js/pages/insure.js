/* 参保变更(W6 前端): 退休停保×2(tdit/tdiv, 员工管理菜单) · 保险补收基数_个人(tdbr:48) ·
   变更参保地(tdcbg:30, 属地字典暂缓=忠实逗号串语义)。
   对接 PKG_保险人员增减 停保/变更参保地 + PKG_人才派遣公共.PRC_保险补收基数_个人。
   TC90 在同步集合: 停保/变更对存量行=「退役后启用」语义(变更另发新合同 1e7 段)。 */
(() => {
  const { reactive, ref, onMounted } = Vue;
  const ZR = "PKG_保险人员增减.";

  WB.pages.insure = {
    setup() {
      const api = window.WB.api;
      const rp = reactive({ busy: false, msg: "", q: "", contracts: [], cur: null, last: "",
                            districts: [], bgXz: "3", bgAaa020: "229900000000",
                            tc08Q: "", tc08Rows: [], tc08Total: 0, tc08Busy: false, tc08Log: "",
                            tc08Sel: null,
                            md: { open: false, busy: false, row: null, aae000: "", aac003: "", aac002: "", aaa000: "", aaa300: "", snap: "" } });

      async function search() {
        if (!rp.q) { ElementPlus.ElMessage.warning("输入姓名/身份证/合同号"); return; }
        rp.contracts = (await api.wb("/contract-search?q=" + encodeURIComponent(rp.q))) || [];
        if (!rp.contracts.length) ElementPlus.ElMessage.info("无匹配合同");
      }
      function pick(row) { rp.cur = row; rp.last = ""; }
      onMounted(async () => {
        loadInsureCodes();
        try { rp.districts = (await api.wb("/districts")) || []; } catch (e) { /* 保底手输 */ }
      });
      const ok = r => r.appCode === 1;

      // ── 码表接线(单468 批7·直查尺 hit: tc10 aac004 险种值域⊆AAC004 键域→接线; 旧锚 grid
      //    tdiv_cont.jsp:72 lemis_codelist_aac004 亲读; AAC004 已在册白名单; 社保池/医保池
      //    两 v-for 字面量列挂 formatter) ──
      const INSURE_CODEFMT = { aac004: "AAC004" };
      const INSURE_MAPS = {};
      for (const f in INSURE_CODEFMT) INSURE_MAPS[f] = reactive({});
      async function loadInsureCodes() { // AA10 正本拉取(逐族成功才覆写·失败保原码直显·批4 同形)
        const _maps = INSURE_MAPS; for (const f in _maps) WB.codeFmt[f] = _maps[f]; // 先注册后填(r6 课·批7 同族自纠): 首渲读 reactive proxy 建 get 依赖, 键填触发重渲自动翻——尾行注册形=自动载入早于拉取完成即 raw 定格
        const cats = [...new Set(Object.values(INSURE_CODEFMT))];
        for (const cat of cats) {
          try {
            const rows = await api.wb("/codes?category=" + encodeURIComponent(cat));
            if (!rows || !rows.length) continue;
            for (const r of rows)
              for (const f in INSURE_CODEFMT) {
                if (INSURE_CODEFMT[f] !== cat) continue;
                INSURE_MAPS[f][String(r.aaa102)] = r.aaa103;
              }
          } catch (e) { /* 拉取失败: 原码直显 */ }
        }
      }
      const fmtCol = (row, column, cellValue) => WB.fmtCell(column.property, cellValue);

      async function sbStop() {
        if (!rp.cur) return;
        rp.busy = true;
        try {
          await api.proc(ZR + "PRC_社保退休停保",
            { atc900: rp.cur.atc900, aaa204: rp.ym204 });
          rp.last = `社保退休停保完成: ATC90P='1', AAA204/AAA209=${rp.ym204}`;
        } catch (e) { ElementPlus.ElMessage.error(e.message); } finally { rp.busy = false; }
      }
      async function ybStop() {
        if (!rp.cur) return;
        rp.busy = true;
        try {
          await api.proc(ZR + "PRC_医保退休停保",
            { atc900: rp.cur.atc900, aaa604: rp.ym604 });
          rp.last = `医保退休停保完成: 市属 ATC90PA='1'/省 '0', AAA602/604/609=${rp.ym604}, AAC008 追加'80'`;
        } catch (e) { ElementPlus.ElMessage.error(e.message); } finally { rp.busy = false; }
      }
      async function bushou() {
        if (!rp.cur) return;
        rp.busy = true;
        try {
          const r = await api.proc("PKG_人才派遣公共.PRC_保险补收基数_个人",
            { aae002: rp.bsAae002, atc900: rp.cur.atc900, aae011: api.store.oper.aae011 });
          rp.last = `补收基数完成: 生成 TC08 ${r.generated || 0} 条(按年分段; 重跑幂等)`;
        } catch (e) { ElementPlus.ElMessage.error(e.message); } finally { rp.busy = false; }
      }
      async function biangeng() {
        if (!rp.cur) return;
        rp.busy = true;
        try {
          const r = await api.proc(ZR + "PRC_变更参保地",
            { atc900: rp.cur.atc900, xz: rp.bgXz, aaa020: rp.bgAaa020 });
          rp.last = `变更参保地完成: 新合同 ATC900=${r.newAtc900}(旧合同置 ATB90R='5', 跨险种状态列 '0'→'4')`;
        } catch (e) { ElementPlus.ElMessage.error(e.message); } finally { rp.busy = false; }
      }

      // ═══ 单542 #37 补收基数明细查询(旧 tdbr_cont.js doQuery :67-84 同构·REQ-122962a5 同号直用
      //      store=tc08Store(REQ stores 第 2 位·emplq :595 store 显式传先例)) ═══
      // 旧 form_1 条件域=jsid_aac002 QuickSearch 唯一活域(aac003/atb931 readonly 回显·tdbr_cont.jsp
      // :39-56)→新=证号等值条件; 旧 form_1.validate() else「请校验必录项！」(全角! verbatim)=域无
      // required 实锚(jsp :39-56)结构性恒过防御支→同 tdce 族先例不建死门。
      const TC08_COLS = [["aac003", "姓名"], ["aac002", "公民身份号码"], ["aae000", "补缴年份"],
        ["aaa000", "险种"], ["aaa300", "补缴基数"], ["atb931", "结算单元名称"],
        ["aaa031", "险金户头名称"], ["aae019", "经办人"], ["aae036", "经办日期"]]; // 9 cells verbatim(tdbr_cont.jsp :73-83)+label(tc08Store.ds.js 同源)
      const tc08Q = () => {
        const q = { store: "tc08Store", page: "1", pageSize: "200" };
        if (rp.tc08Q) { q.__f0c = "aac002"; q.__f0o = "eq"; q.__f0v = rp.tc08Q; } // 旧 createCondition("form_1") 等值同语义
        return q;
      };
      async function tc08Load() {
        rp.tc08Busy = true;
        try {
          const r = await api.iquery("REQ-122962a54ee5478cbbbd24ec79bbafb8", tc08Q());
          rp.tc08Rows = r.rows || []; rp.tc08Total = r.totalCount || 0;
          rp.tc08Log = `补收基数明细 ${rp.tc08Rows.length} 行`;
        } catch (e) { ElementPlus.ElMessage.error(e.message); } finally { rp.tc08Busy = false; }
      }
      // 导出(旧 tdbr_cont.jsp :85 toolbar export="1" 下拉两件同 tdce 族): 服务端全量/客户端当前页
      const TC08_EMPTY = "无可导出数据，请重新设置查询条件后再导出"; // lemis/rpc.js:767-773 文案逐字(emplq EXPORT_EMPTY 同源)
      function tc08ExpServer() {
        if (!rp.tc08Total) { ElementPlus.ElMessage.warning(TC08_EMPTY); return; }
        api.exportCsv("REQ-122962a54ee5478cbbbd24ec79bbafb8", tc08Q(), TC08_COLS.map(c => c[0]), TC08_COLS.map(c => c[1]));
      }
      function tc08ExpClient() {
        if (!rp.tc08Rows.length) { ElementPlus.ElMessage.warning(TC08_EMPTY); return; }
        api.csvDownload(rp.tc08Rows, TC08_COLS.map(c => c[0]), TC08_COLS.map(c => c[1]), "补收基数明细.csv");
      }

      // ═══ 单544 C21 补收基数修改弹窗(旧 tdbr_dialog_modify.jsp+.js verbatim·tdbr_cont.js
      //      doModify :97-122 开窗链): 行选门「请选择一条数据!」(:99-102 半角!)→REQ-d269453c
      //      query atc080=X(:8-14)→form bind row0→修改 aaa300(唯一活域·余四域 readonly jsp
      //      :41/:47/:53/:61 meta)→doSave isModifiedAndValidate([form_1])(:18)→REQ-03462994
      //      save(:32-36)→「保存成功!」(半角! :34)→doClose(:40-44 setReturn(null)+close)→
      //      onComplete→doQuery() 刷新网格(:118-119)。
      //      死支不搬申报: dialog_modify.js :19-31 十三行注释(aa97Store_1 联动旧形全注释)+
      //      cont doModify :105-109(checkIsHave TC9W 门注释)+:15-28 doSelectAa03Bz 注释。
      //      isModified 同形承载=五域快照 diff(543 smSaveGen 同构); validate 恒过防御支不建
      //      死门(aaa300 无 required meta=tc08Load 先例); 尺寸承载形差异(旧 1200×200→EP 弹窗)。
      const MD_SNAP = m => JSON.stringify([m.aae000, m.aac003, m.aac002, m.aaa000, m.aaa300]);
      async function tbrModify() {
        if (!rp.tc08Sel || !rp.tc08Sel.atc080) { ElementPlus.ElMessage.warning("请选择一条数据!"); return; }
        rp.md.busy = true;
        try {
          const r = await api.iquery("REQ-d269453cc5064652a730a6ca4cd57dde",
            { store: "tc08Store_1", atc080: String(rp.tc08Sel.atc080) });
          const row = (r.rows || [])[0];
          if (!row) { ElementPlus.ElMessage.error("未查询到该记录"); return; }
          rp.md.row = row;
          rp.md.aae000 = row.aae000 != null ? String(row.aae000) : "";
          rp.md.aac003 = row.aac003 != null ? String(row.aac003) : "";
          rp.md.aac002 = row.aac002 != null ? String(row.aac002) : "";
          rp.md.aaa000 = row.aaa000 != null ? String(row.aaa000) : "";
          rp.md.aaa300 = row.aaa300 != null ? String(row.aaa300) : "";
          rp.md.snap = MD_SNAP(rp.md);
          rp.md.open = true;
        } catch (e) { ElementPlus.ElMessage.error(e.message); } finally { rp.md.busy = false; }
      }
      async function tbrSave() {
        if (MD_SNAP(rp.md) === rp.md.snap) return; // 旧 isModifiedAndValidate 假=静默零动作零消息(:18 if 门)
        rp.md.busy = true;
        try {
          const v = rp.md.aaa300;
          const row = Object.assign({}, rp.md.row, {
            aaa300: (v !== "" && !isNaN(Number(v))) ? Number(v) : v, __state: "modified" });
          await api.interaction("REQ-03462994dbd34a3ebaff8787e8c49e4c",
            { store: "tc08Store_1", rows: [row], aae011: api.store.oper.aae011 });
          ElementPlus.ElMessage.success("保存成功!");
          rp.md.open = false;
          tc08Load(); // 旧 onComplete→doQuery()(:118-119)
        } catch (e) { ElementPlus.ElMessage.error(e.message); } finally { rp.md.busy = false; }
      }
      function tbrClose() { rp.md.open = false; } // 旧 doClose setReturn(null)+close(:40-44)

      // ═══ 409w4 批1②: TC10 退休审批台账写入腿(406 账面 5 行为收窄补齐·xa-metadata tc10Store
      // /tc10Store_1 在册·四 REQ Q/M 双型全注册 metadataValidate=true) ═══
      // 待审池查询: tdit doQuery(tdit_cont.js:12-19·REQ-9ca1ad3b tc10Store·form_atc104 preset
      // '1'=doReset :22)/tdiv doQuery(tdiv_cont.js:15-21·REQ-104b5829 tc10Store·硬拼 atc104='2')
      // ——旧 form_1 条件域(aab004/aac003/aac002/atc101/atc102)未随迁(缺域候用户)→新=固定
      // __fx atc104 等值全池查询 50 行(QueryExecutor SELECT *=行含 aaa204/aaa604 全物理列)。
      const tc = reactive({ sbRows: [], medRows: [], busy: false, ym204: "", ym604: "",
        sbSel: null, medSel: null, sbSelRows: [], medSelRows: [], last: "" });
      async function tcLoad(kind) {
        const sb = kind === "sb";
        tc.busy = true;
        try {
          const r = await api.iquery(
            sb ? "REQ-9ca1ad3b314f4cb7b5db4fcc08066a20" : "REQ-104b582980df44339a065937d1f594e8",
            { store: sb ? "tc10Store" : "tc10Store_1",
              __fx: JSON.stringify([{ c: "atc104", o: "eq", v: sb ? "1" : "2" }]),
              page: "1", pageSize: "50" });
          if (sb) tc.sbRows = r.rows || []; else tc.medRows = r.rows || [];
        } catch (e) { ElementPlus.ElMessage.error(e.message); }
        tc.busy = false;
      }
      // 审批保存腿公共体: TC10 实体列型 TC10.kt——atc103/aaa204/aaa604=Long(yyyyMM 数值),
      // aae136=LocalDate(旧 getCurrentDBTime 全时刻→新落日期=时刻截断 323 课申报)。
      const ymNum = s => (/^\d{6}$/.test(s || "") ? Number(s) : null);
      function sbFields(row, ym) {
        const o = api.operAae();
        const now = new Date();
        const ymNow = now.getFullYear() + String(now.getMonth() + 1).padStart(2, "0");
        return Object.assign({}, row, {
          atc103: Number(ymNow), atc104: "2", aaa204: ymNum(ym), atc105: "1",
          aae111: o.aae011, aae117: o.aae017, aae136: api.fmtD(api.nowLocal()),
          aae119: o.aae019, aae120: o.aae020, aae122: o.aae022, __state: "modified" });
      }
      // 审批(tdit doLeader tdit_cont.js:26-66 verbatim): 门1 必录「请校验必录项!」(:27-30·旧
      // form_2.validate 唯一域 aaa204 社保停保年月 jsp:129)→门2 单选「请选择一条审核信息！」
      // (:31/:63-65)→10 字段 setItemValue(:33-42)→REQ-7c237fc2 save(:43-44)→PRC_社保退休停保
      // [atc900,aaa204](:45-47)→errMsg/「保存成功」(:49-61)。
      async function sbLeader() {
        if (!/^\d{6}$/.test(tc.ym204 || "")) { ElementPlus.ElMessage.warning("请校验必录项!"); return; }
        if (!tc.sbSel) { ElementPlus.ElMessage.warning("请选择一条审核信息！"); return; }
        tc.busy = true;
        try {
          await api.interaction("REQ-7c237fc26a6342fc98966f92b38aec60", {
            store: "tc10Store", aae011: api.store.oper.aae011, rows: [sbFields(tc.sbSel, tc.ym204)] });
          await api.proc(ZR + "PRC_社保退休停保", { atc900: tc.sbSel.atc900, aaa204: tc.ym204 });
          ElementPlus.ElMessage.success("保存成功");
          tcLoad("sb");
        } catch (e) { ElementPlus.ElMessage.error(e.message); }
        tc.busy = false;
      }
      // 医保审批(tdiv doLeader tdiv_cont.js:28-64): 门单选「请选择一条审核信息！」(:29/:61-63·
      // 无 form_2.validate 门=忠实不加)→confirm「确认审批通过？」(:30-31)→aaa604 setItemValue(:34)
      // →REQ-f7f486d9 save(:35-36)→PRC_医保退休停保[atc900,aaa604](:37-39)→「保存成功」(:41-53)。
      async function medLeader() {
        if (!tc.medSel) { ElementPlus.ElMessage.warning("请选择一条审核信息！"); return; }
        try { await ElementPlus.ElMessageBox.confirm("确认审批通过？", "医保退休审批"); }
        catch (e) { return; }
        tc.busy = true;
        try {
          await api.interaction("REQ-f7f486d9b45844c899359e2e22182568", {
            store: "tc10Store_1", aae011: api.store.oper.aae011,
            rows: [Object.assign({}, tc.medSel, { aaa604: ymNum(tc.ym604), __state: "modified" })] });
          await api.proc(ZR + "PRC_医保退休停保", { atc900: tc.medSel.atc900, aaa604: tc.ym604 });
          ElementPlus.ElMessage.success("保存成功");
          tcLoad("med");
        } catch (e) { ElementPlus.ElMessage.error(e.message); }
        tc.busy = false;
      }
      // 批量审批两键: 旧 btn_confirm 运行态隐藏(tdit_cont.js:8/tdiv_cont.js:10 setVisible(false))
      // →照 409w1 P 件先例=可见可用实施+候认② 申报。
      // tdit doPass(:67-96): 门「请至少选择一条数据!」(:72/:93-95)+form_2.validate(:68-71)
      // →逐行 10 字段→save(:86-92)·无 PRC(批量=台账写入 only 忠实); 旧 getRow(i) 写 RowSet 前
      // N 行与勾选集脱钩=旧缺陷面不搬(P 件候认① 先例)→新=按勾选集提交(有意差异候认①)。
      async function sbPass() {
        if (!/^\d{6}$/.test(tc.ym204 || "")) { ElementPlus.ElMessage.warning("请校验必录项!"); return; }
        if (!tc.sbSelRows.length) { ElementPlus.ElMessage.warning("请至少选择一条数据!"); return; }
        tc.busy = true;
        try {
          await api.interaction("REQ-7c237fc26a6342fc98966f92b38aec60", {
            store: "tc10Store", aae011: api.store.oper.aae011,
            rows: tc.sbSelRows.map(r => sbFields(r, tc.ym204)) });
          ElementPlus.ElMessage.success("保存成功");
          tcLoad("sb");
        } catch (e) { ElementPlus.ElMessage.error(e.message); }
        tc.busy = false;
      }
      // tdiv doPass(:65-88): 门「请至少选择一条数据!」(:66/:85-87)→confirm「确认审批通过？」
      // (:68-69)→save 无字段改动(旧=行内编辑值提交·EditManager singleClickEdit :9)→「保存成功」
      // ·无 PRC。新=勾选集整行 modified 提交(行值即现值=旧行内编辑未改等价)。
      async function medPass() {
        if (!tc.medSelRows.length) { ElementPlus.ElMessage.warning("请至少选择一条数据!"); return; }
        try { await ElementPlus.ElMessageBox.confirm("确认审批通过？", "医保退休批量审批"); }
        catch (e) { return; }
        tc.busy = true;
        try {
          await api.interaction("REQ-f7f486d9b45844c899359e2e22182568", {
            store: "tc10Store_1", aae011: api.store.oper.aae011,
            rows: tc.medSelRows.map(r => Object.assign({}, r, { __state: "modified" })) });
          ElementPlus.ElMessage.success("保存成功");
          tcLoad("med");
        } catch (e) { ElementPlus.ElMessage.error(e.message); }
        tc.busy = false;
      }

      return { api, rp, tc, search, pick, sbStop, ybStop, bushou, biangeng, fmtCol,
        tcLoad, sbLeader, medLeader, sbPass, medPass, zh: WB.zh,
        TC08_COLS, tc08Load, tc08ExpServer, tc08ExpClient, tbrModify, tbrSave, tbrClose };
    },
    template: `
    <div class="page">
      <el-alert type="info" :closable="false" style="margin-bottom:8px"
        title="TC90 在同步集合: 停保/变更对存量行=「退役后启用」语义(变更另发新合同, 旧合同 ATB90R='5'); 补收基数按年分段写 TC08(重跑幂等)"/>
      <el-form inline @submit.prevent>
        <el-form-item label="员工(姓名/身份证/合同号)">
          <el-input v-model="rp.q" style="width:220px" @keyup.enter="search"/>
        </el-form-item>
        <el-form-item><el-button @click="search">搜索合同</el-button></el-form-item>
      </el-form>
      <el-table :data="rp.contracts" size="small" border :height="tH(340)" highlight-current-row @current-change="pick">
        <el-table-column prop="atc900" label="合同号" width="110"/>
        <el-table-column prop="aac003" label="姓名" width="90"/>
        <el-table-column prop="aac002" label="身份证号" width="170"/>
        <el-table-column label="合同状态" width="90">
          <template #default="{ row }">{{ { '1': '在途', '2': '待审', '3': '生效', '5': '终止' }[row.atb90r] || row.atb90r }}</template>
        </el-table-column>
        <el-table-column prop="atc905" label="工资基数" width="100"/>
        <el-table-column prop="aab004" label="单位" min-width="180"/>
        <el-table-column prop="atb930" label="结算单元" width="100"/>
      </el-table>

      <div v-if="rp.cur" style="margin-top:10px">
        <h4>选中: {{ rp.cur.aac003 }} · 合同 {{ rp.cur.atc900 }}</h4>
        <el-form inline @submit.prevent>
          <el-form-item label="社保停保年月"><el-input v-model="rp.ym204" placeholder="如 202610" style="width:110px"/></el-form-item>
          <el-form-item>
            <wb-dsf-tip menu="员工管理" page="td/i/t 社保退休停保" area="停保" btn="执行"
              note="TC90.ATC90P='1'+AAA204/AAA209=停保年月; 停保年月 yyyymm 格式校验">
              <el-button type="primary" :loading="rp.busy" @click="sbStop">社保退休停保</el-button>
            </wb-dsf-tip>
          </el-form-item>
          <el-form-item label="医保停保年月"><el-input v-model="rp.ym604" placeholder="如 202610" style="width:110px"/></el-form-item>
          <el-form-item>
            <wb-dsf-tip menu="员工管理" page="td/i/v 医保退休停保" area="停保" btn="执行"
              note="市属 ATC90PA='1'/省 '0'+AAA602/604/609=AAC008 追加'80'(退休标识)">
              <el-button type="primary" :loading="rp.busy" @click="ybStop">医保退休停保</el-button>
            </wb-dsf-tip>
          </el-form-item>
        </el-form>
        <el-form inline @submit.prevent>
          <el-form-item label="补收年月"><el-input v-model="rp.bsAae002" placeholder="如 202511" style="width:110px"/></el-form-item>
          <el-form-item>
            <wb-dsf-tip menu="员工管理 · 保险补收基数" page="td/b/r 补收基数 (48)" area="个人补收" btn="生成"
              note="三段(社保/医保仅省/公积金)按年分段写 TC08; 本年段不写=源语义; 重跑幂等(UK_TC08)">
              <el-button type="primary" :loading="rp.busy" @click="bushou">生成补收基数</el-button>
            </wb-dsf-tip>
          </el-form-item>
          <el-form-item label="变更线">
            <el-radio-group v-model="rp.bgXz">
              <el-radio-button value="1">社保</el-radio-button>
              <el-radio-button value="2">医保</el-radio-button>
              <el-radio-button value="3">公积金</el-radio-button>
            </el-radio-group>
          </el-form-item>
          <el-form-item label="新参保地">
            <el-select v-model="rp.bgAaa020" filterable style="width:200px">
              <el-option v-for="d in rp.districts" :key="d.id" :value="d.id" :label="(d.label || '') + ' ' + d.id"/>
            </el-select>
          </el-form-item>
          <el-form-item>
            <wb-dsf-tip menu="员工异动/补退费管理" page="td/c/g 变更参保地 (30)" area="参保地变更" btn="执行"
              note="守卫链(属地未变/未选参保/未参保成功/当月已结算)+旧合同置'5'跨险种'4'+新合同发号; 属地字典暂缓=忠实逗号串语义">
              <el-button type="warning" :loading="rp.busy" @click="biangeng">变更参保地</el-button>
            </wb-dsf-tip>
          </el-form-item>
        </el-form>
        <div v-if="rp.last" class="kv">{{ rp.last }}</div>
      </div>

      <!-- ═══ 单542 #37: 补收基数明细网格(旧 tdbr(48) grid_1 九列承载·tc08Store·
           独立区=旧 tdbr 独立页无行选依赖, 不入 rp.cur v-if) ═══ -->
      <div style="margin-top:12px">
        <h4>补收基数明细 (TC08, tdbr:48 保险补收基数)</h4>
        <el-form inline size="small" @submit.prevent>
          <el-form-item label="公民身份号码"><el-input v-model="rp.tc08Q" style="width:180px" placeholder="空=全量"/></el-form-item>
          <el-form-item>
            <el-button type="primary" plain :loading="rp.tc08Busy" @click="tc08Load">查询明细</el-button>
          </el-form-item>
          <el-form-item>
            <wb-dsf-tip menu="员工管理 · 保险补收基数" page="td/b/r 补收基数 (48)" area="查询结果" btn="修改"
              note="东软 tdbr_cont.js:97-122 doModify: 行选门「请选择一条数据!」→DialogUtil 弹 tdbr_dialog_modify(title=补收基数修改·dialogData atc080)→弹窗 REQ-d269453c query bind 五域(补缴年份/姓名/公民身份号码/险种 readonly+补缴基数活域 jsp:41-67)→doSave isModifiedAndValidate→REQ-03462994 save→「保存成功!」→onComplete doQuery 刷新; 死支: dialog_modify.js:19-31 aa97Store_1 联动十三行注释+cont:105-109 checkIsHave 注释不搬; 快照 diff=isModified 承载同形(单543 smSaveGen 同构)">
              <el-button @click="tbrModify">修改</el-button>
            </wb-dsf-tip>
          </el-form-item>
          <el-form-item>
            <wb-dsf-tip menu="员工管理 · 保险补收基数" page="td/b/r 补收基数 (48)" area="查询结果" btn="导出"
              note="tdbr_cont.jsp:85 toolbar export=1 下拉两件(tdbp_cont.jsp:119 族·toolbar.js:278); 新: 服务端=/interaction/export-csv 全量(UTF-8 BOM 有意差异)·客户端=当前页 Blob; 九列 verbatim(grid_1 renderType 序 :73-83+tc08Store.ds.js label)">
              <el-dropdown split-button size="small" type="success" @click="tc08ExpServer" @command="c => c === 'c' ? tc08ExpClient() : tc08ExpServer()">
                导出
                <template #dropdown>
                  <el-dropdown-menu>
                    <el-dropdown-item command="s">服务端导出(全量)</el-dropdown-item>
                    <el-dropdown-item command="c">客户端导出(当前页)</el-dropdown-item>
                  </el-dropdown-menu>
                </template>
              </el-dropdown>
            </wb-dsf-tip>
          </el-form-item>
        </el-form>
        <div v-if="rp.tc08Log" class="kv">{{ rp.tc08Log }}</div>
        <el-table :data="rp.tc08Rows" size="small" border max-height="260" style="margin-top:4px"
          highlight-current-row @current-change="r => rp.tc08Sel = r">
          <el-table-column v-for="(cl, i) in TC08_COLS" :key="cl[0]" :prop="cl[0]" :label="cl[1]"
            :width="i < 2 ? 150 : (cl[0] === 'atb931' || cl[0] === 'aaa031' ? 170 : 110)"/>
        </el-table>
      </div>

      <!-- ═══ 单544 C21: 补收基数修改弹窗(旧 tdbr_dialog_modify 1200×200 承载形差异;
           五域 label=旧 jsp desc verbatim:41-67·四 readonly+aaa300 活域·保存/关闭两键) ═══ -->
      <el-dialog title="补收基数修改" v-model="rp.md.open" width="720px" append-to-body>
        <el-form inline @submit.prevent>
          <el-form-item label="补缴年份"><el-input v-model="rp.md.aae000" readonly style="width:110px"/></el-form-item>
          <el-form-item label="姓名"><el-input v-model="rp.md.aac003" readonly style="width:110px"/></el-form-item>
          <el-form-item label="公民身份号码"><el-input v-model="rp.md.aac002" readonly style="width:180px"/></el-form-item>
          <el-form-item label="险种"><el-input v-model="rp.md.aaa000" readonly style="width:110px"/></el-form-item>
          <el-form-item label="补缴基数"><el-input v-model="rp.md.aaa300" style="width:110px"/></el-form-item>
        </el-form>
        <template #footer>
          <el-button type="primary" :loading="rp.md.busy" @click="tbrSave">保存</el-button>
          <el-button @click="tbrClose">关闭</el-button>
        </template>
      </el-dialog>

      <!-- ═══ 409w4 批1②: TC10 退休审批台账(旧 tdit 社保/tdiv 医保两独立页→工作台区段承载·
           406 账面 5 行为收窄补齐) ═══ -->
      <div style="margin-top:16px">
        <h4>退休审批台账(TC10) — 社保待审池(atc104='1') / 医保池(atc104='2')</h4>
        <el-form inline @submit.prevent>
          <el-form-item label="社保停保年月(aaa204)">
            <el-input v-model="tc.ym204" placeholder="如 202610" style="width:110px"/>
          </el-form-item>
          <el-form-item>
            <wb-dsf-tip menu="员工管理" page="td/i/t 社保退休审批" area="审批" btn="审批(doLeader)"
              note="东软 tdit_cont.js:26-66 doLeader: 必录门「请校验必录项!」+单选门「请选择一条审核信息！」→TC10 十字段(atc103=当前月/atc104='2'/aaa204/atc105='1'/aae111/117/136/119/120/122)REQ-7c237fc2 保存→PRC_社保退休停保[atc900,aaa204]→「保存成功」">
              <el-button type="primary" :loading="tc.busy" @click="sbLeader">社保退休审批</el-button>
            </wb-dsf-tip>
          </el-form-item>
          <el-form-item>
            <wb-dsf-tip menu="员工管理" page="td/i/t 社保退休审批" area="审批" btn="批量审批(doPass)"
              note="东软 btn_confirm 运行态隐藏(tdit_cont.js:8)=409w1 P 件候认② 先例新为可见可用; 旧 getRow(i) 写 RowSet 前 N 行与勾选集脱钩=旧缺陷面不搬(候认①)→按勾选集提交; 批量=TC10 台账写入 only 无停保过程(忠实)">
              <el-button :loading="tc.busy" @click="sbPass">社保批量审批(勾选)</el-button>
            </wb-dsf-tip>
          </el-form-item>
          <el-form-item>
            <el-button size="small" :loading="tc.busy" @click="tcLoad('sb')">查询社保待审池</el-button>
          </el-form-item>
        </el-form>
        <el-table :data="tc.sbRows" size="small" border :height="tH(200)" highlight-current-row
          @current-change="r => tc.sbSel = r" @selection-change="rows => tc.sbSelRows = rows">
          <el-table-column type="selection" width="36"/>
          <!-- 批7 码表接线: 列注置列外(批1 注释课) -->
          <el-table-column v-for="c in ['atc100','aac003','aac002','aac004','aab004','aaa031','atc101','atc107','atc102','atc103','atc104','aaa204','aae013','aae019','aae020','aae036','aae119','aae120','aae136']"
            :key="c" :prop="c" min-width="90" show-overflow-tooltip :formatter="fmtCol">
            <template #header>
              <div style="line-height:1.15;padding:1px 0">
                <div>{{ zh(c) }}</div>
                <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
              </div>
            </template>
          </el-table-column>
        </el-table>
        <el-form inline @submit.prevent style="margin-top:10px">
          <el-form-item label="医保停保年月(aaa604)">
            <el-input v-model="tc.ym604" placeholder="如 202610" style="width:110px"/>
          </el-form-item>
          <el-form-item>
            <wb-dsf-tip menu="员工管理" page="td/i/v 医保退休审批" area="审批" btn="审批(doLeader)"
              note="东软 tdiv_cont.js:28-64 doLeader: 单选门「请选择一条审核信息！」(无必录门=忠实)→confirm「确认审批通过？」→TC10 aaa604 保存 REQ-f7f486d9→PRC_医保退休停保[atc900,aaa604]→「保存成功」">
              <el-button type="primary" :loading="tc.busy" @click="medLeader">医保退休审批</el-button>
            </wb-dsf-tip>
          </el-form-item>
          <el-form-item>
            <wb-dsf-tip menu="员工管理" page="td/i/v 医保退休审批" area="审批" btn="批量审批(doPass)"
              note="东软 btn_confirm 运行态隐藏(tdiv_cont.js:10)=候认② 可见可用; 旧行内编辑值提交(EditManager singleClickEdit)→新=勾选集整行提交等价; 批量无停保过程(忠实)">
              <el-button :loading="tc.busy" @click="medPass">医保批量审批(勾选)</el-button>
            </wb-dsf-tip>
          </el-form-item>
          <el-form-item>
            <el-button size="small" :loading="tc.busy" @click="tcLoad('med')">查询医保池</el-button>
          </el-form-item>
        </el-form>
        <el-table :data="tc.medRows" size="small" border :height="tH(200)" highlight-current-row
          @current-change="r => tc.medSel = r" @selection-change="rows => tc.medSelRows = rows">
          <el-table-column type="selection" width="36"/>
          <el-table-column v-for="c in ['atc100','aac003','aac002','aac004','aab004','aaa031','aaa604','aae013','atb931']"
            :key="c" :prop="c" min-width="90" show-overflow-tooltip :formatter="fmtCol">
            <template #header>
              <div style="line-height:1.15;padding:1px 0">
                <div>{{ zh(c) }}</div>
                <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
              </div>
            </template>
          </el-table-column>
        </el-table>
        <div class="kv">旧 tdit/tdiv form_1 条件域(单位/姓名/身份证/险种系)未随迁=缺域候用户, 池查询=全量固定 atc104; 池行 atc100 主键升序同旧 grid。</div>
      </div>
    </div>`,
  };
})();
