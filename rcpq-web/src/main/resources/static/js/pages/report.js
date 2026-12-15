/* 异动申请工作台(员工异动/补退费管理族 8 标签, 桥单 20261201-077 B7-4):
   七险种报增/报减申请页(五险一金 tdca 社保增/tdcb 社保减/tdcaf 市医保减/tdcag 公积金减/
   tdcax 省医保增/tdcbe 省医保减/tdcbo 省工伤减)+参保异议查询(tdcan)。
   通道(零新增后端): 生成名单=PKG_保险人员增减.PRC_五险种人员增减(flag 1 增/3 减——
   旧 tdcb_cont.js:306/tdcaf:252/tdcag:252/tdcbe:255/tdcbo:255 第三参 '3' 逐字, 单405;
   bc63 后端 e2e 五险种全绿); 报增员工=PRC_四险种报增员工; 网格=QueryExecutor
   (tc90Store/tc9wStore_grid 显式 store 兜底)。
   需后端清单(随回执单列, 键渲染+tip): 三险种增减确认/过月/过月撤销 9 proc
   (社保/医保/公积金 × 3)——确认可报盘的 COM_TC9W 在册但与确认键配套, 一并 tip 待核发。
   甄别归档(075 先例三分类): 回盘三页(ah 省医保/aj 公积金/bp 省工伤)=hz.js 六险种回盘已接;
   月垫付(tdce)=yue.js 已接; 参保地变更(tdcbg)=insure.js W6 已接; 平均工资(tdcao)=
   salary.js tdix 已接(075); 合同报备(tdcaa)=hz.js M5 报备面; 意外险维护(tdcbh)=
   哈希码 update-only, 查询腿待核(tip)。
   桥单 20261204-107 返工(2026-12-04): aaa020 参保区划原取 aae022.slice(0,8) 系重写自创
   (旧 tdca_cont.js resetForm 硬编码 12 位 '220100000000' 默认+表单可选, .60 过程
   AAA100=PRM_AAA020 精确等值)——改表单属地下拉(/wb/districts)+12 位默认, 路 A 恢复可用。
   同波核查: 市医保/省医保/省工伤 人员增减 过程取参 aaa110(TdIns*ZjProc), 旧页面同样传
   表单属地(tdcax 默认省直 229900000000)——KINDS 按 proc 配 param 名(aaa020/aaa110),
   页签切换随旧页面默认翻长春/省直(用户自选优先)。 */
(() => {
  const { reactive, onMounted, watch } = Vue;
  const { api } = WB;
  const { ElMessage } = ElementPlus;
  const ZR = "PKG_保险人员增减.";

  const KINDS = [
    { key: "a", label: "社保报增", page: "五险一金 tdca_cont", flag: "1", param: "aaa020",
      gen: "PRC_社保人员增减", emp: "PRC_社保报增员工" },
    { key: "b", label: "社保报减", page: "五险一金 tdcb_cont", flag: "3", param: "aaa020",
      gen: "PRC_社保人员增减", emp: null },
    { key: "af", label: "市医保报减", page: "派遣市医保 tdcaf_cont", flag: "3", param: "aaa110",
      gen: "PRC_市医保人员增减", emp: null },
    { key: "ag", label: "公积金报减", page: "派遣公积金 tdcag_cont", flag: "3", param: "aaa020",
      gen: "PRC_公积金人员增减", emp: null },
    { key: "ax", label: "省医保报增", page: "派遣市医保 tdcax_cont", flag: "1", param: "aaa110",
      gen: "PRC_省医保人员增减", emp: "PRC_省医保报增员工" },
    { key: "be", label: "省医保报减", page: "基础版 tdcbe_cont", flag: "3", param: "aaa110",
      gen: "PRC_省医保人员增减", emp: null },
    { key: "bo", label: "省工伤报减", page: "省工伤 tdcbo_cont", flag: "3", param: "aaa110",
      gen: "PRC_省工伤人员增减", emp: null },
  ];

  const st = reactive({ tab: "a", aaa030: null, aae002: "", heads: [],
    aaa020: "220100000000", districts: [],
    tc90: [], tc90sel: null, busy: false, tc90page: 1, tc90total: 0, tc90size: 10,
    grids: {}, c90sel: [], log: "" });
  KINDS.forEach(k => { st.grids[k.key] = { rows: [], busy: false, page: 1, total: 0, pageSize: 10 }; });
  // 属地默认随页签翻(旧页面各自硬编码: tdca=长春 220100000000 / tdcax=省直 229900000000),
  // 用户手动选过则不覆盖(仍等于上一页签规范默认值才算未自定义)
  let prevDef = "220100000000";
  watch(() => st.tab, k => {
    const K = KINDS.find(x => x.key === k);
    if (!K) return;
    const def = (k === "ax" || k === "be") ? "229900000000" : "220100000000";
    if (st.aaa020 === prevDef) st.aaa020 = def; // 未自定义则随页签切默认
    prevDef = def;
  });

  function iquery(code, params) { return api.iquery(code, params); }

  async function loadTc90(page, size) {
    st.busy = true; st.tc90page = page || 1;
    st.tc90size = size || st.tc90size || 10;
    try {
      const r = await iquery("REQ-tdca_cont-tc90Store-Q",
        { store: "tc90Store", page: String(st.tc90page), pageSize: String(st.tc90size) });
      st.tc90 = r.rows || []; st.tc90total = r.totalCount || 0;
    } catch (e) { ElMessage.error(e.message); }
    st.busy = false;
  }
  async function gen(k) {
    const K = KINDS.find(x => x.key === k);
    if (!st.aaa030) { ElMessage.warning("先选险金户头"); return; }
    if (!/^\d{6}$/.test(st.aae002)) { ElMessage.warning("先填业务年月(6 位)"); return; }
    st.grids[k].busy = true; st.log = "";
    try {
      const r = await api.proc(ZR + K.gen,
        { aaa030: String(st.aaa030), aae002: st.aae002, flag: K.flag,
          aae011: api.store.oper.aae011, [K.param]: st.aaa020 });
      st.log = `${K.label} 生成名单完成: ` + JSON.stringify(r).slice(0, 120);
      ElMessage.success("生成名单完成");
      loadGrid(k, st.grids[k].page);
    } catch (e) { st.log = "生成失败: " + e.message; }
    st.grids[k].busy = false;
  }
  async function loadGrid(k, page, size) {
    st.grids[k].busy = true; st.grids[k].page = page || 1;
    st.grids[k].pageSize = size || st.grids[k].pageSize || 10;
    try {
      const r = await iquery("REQ-tdca_cont-tc9wStore-Q",
        { store: "tc9wStore_grid", aaa030: st.aaa030 || "", page: String(st.grids[k].page),
          pageSize: String(st.grids[k].pageSize) });
      st.grids[k].rows = r.rows || []; st.grids[k].total = r.totalCount || 0;
    } catch (e) { st.grids[k].rows = []; }
    st.grids[k].busy = false;
  }
  async function emp(k) {
    const K = KINDS.find(x => x.key === k);
    if (!K.emp) return ElMessage.warning("该险种无报增员工过程(报减页)");
    const row = st.tc90sel;
    if (!row) { ElMessage.warning("先在上表选员工行"); return; }
    try {
      const r = await api.proc(ZR + K.emp,
        { id: String(row.atc900), aae002: st.aae002, aaa030: String(st.aaa030),
          aaa020: st.aaa020, aae011: api.store.oper.aae011 });
      ElMessage.success("报增员工完成");
      st.log = `${K.label} 报增员工 atc900=${row.atc900}: ` + JSON.stringify(r).slice(0, 100);
      loadGrid(k, st.grids[k].page);
    } catch (e) { ElMessage.error("报增员工失败: " + e.message); }
  }

  // ── 参保异议查询 (tdcan) ──
  const yy = reactive({ rows: [], busy: false, page: 1, total: 0, pageSize: 10 });
  async function yyLoad(page, size) {
    yy.busy = true; yy.page = page || 1;
    yy.pageSize = size || yy.pageSize || 10;
    try {
      const r = await iquery("REQ-tdcan_cont-tc9wStore-Q",
        { store: "tc9wStore_grid", page: String(yy.page), pageSize: String(yy.pageSize) });
      yy.rows = r.rows || []; yy.total = r.totalCount || 0;
    } catch (e) { yy.rows = []; }
    yy.busy = false;
  }

  async function loadAaa030() {
    try { st.heads = (await api.wb("/aaa030s")) || []; } catch (e) { st.heads = []; }
    try { st.districts = (await api.wb("/districts")) || []; } catch (e) { st.districts = []; }
  }
  function onMountedAll() {
    const q = new URLSearchParams(location.search);
    const sub0 = q.get("sub");
    if (sub0 && (KINDS.some(k => k.key === sub0) || sub0 === "yy")) st.tab = sub0; // ?tab=report&sub=a 深链接(单391: 无效 sub 落默认首签 a=389 同病守卫; 409 子波1 F: yy=静态参保异议页签(旧 tdcan 落点)放行——守卫只认 KINDS 会静默拒掉深链接)
    st.aae002 = new Date().getFullYear() + String(new Date().getMonth() + 1).padStart(2, "0");
    loadAaa030();
  }

  WB.pages.report = {
    template: `
    <div class="page">
      <el-form inline size="small">
        <el-form-item label="险金户头">
          <el-select v-model="st.aaa030" filterable clearable placeholder="选户头(aaa030)" style="width:220px"
                     allow-create default-first-option>
            <el-option v-for="h in st.heads" :key="h.aaa030" :value="String(h.aaa030)"
                       :label="h.aaa030 + ' ' + (h.aaa031 || '')"/>
          </el-select>
        </el-form-item>
        <el-form-item label="业务年月">
          <el-date-picker v-model="st.aae002" type="month" value-format="YYYYMM" style="width:110px"/>
        </el-form-item>
        <el-form-item label="参保属地">
          <el-select v-model="st.aaa020" filterable style="width:220px">
            <el-option v-for="d in st.districts" :key="d.id" :value="d.id" :label="(d.label || '') + ' ' + d.id"/>
          </el-select>
        </el-form-item>
      </el-form>
      <el-tabs v-model="st.tab">
        <el-tab-pane v-for="K in KINDS" :key="K.key" :name="K.key" :label="K.label">
          <div class="kv">{{ K.page }} · 生成名单=PKG_保险人员增减.{{ K.gen }}(flag={{ K.flag }}, bc63 五险种后端 e2e 绿)</div>
          <el-form inline size="small">
            <wb-dsf-tip :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="查询" btn="查询合同"
              note="GET REQ-tdca_cont-tc90Store-Q (tc90Store 共表, 每页 10 行)">
              <el-button :loading="st.busy" @click="loadTc90()">查询合同</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="生成名单"
              :note="'PROC '+ZR+K.gen+'(aaa030+aae002+flag='+K.flag+'+aae011+'+K.param+'=参保属地12位, 107 单返工后真数据可命中)'">
              <el-button type="primary" :loading="st.grids[K.key].busy" @click="gen(K.key)">生成名单</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="K.emp" :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="报增员工"
              :note="'PROC '+ZR+K.emp+'(id=atc900+aae002+aaa030+aaa020=参保属地12位+aae011; 旧页面传名册行 aaa100, 同属12位)'">
              <el-button type="success" :disabled="!st.tc90sel" @click="emp(K.key)">报增员工</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="确认可报盘"
              note="需后端: PKG_人才派遣.PRC_COM_TC9W 在册但配套增减确认 proc 缺(9 件清单随回执)——整键待核发后接线">
              <el-button disabled>确认可报盘</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip :menu="'人才派遣管理›员工异动/补退费管理›'+K.label" :page="K.page" area="名单" btn="过月撤销/批量修改/导入"
              note="需后端: 增减确认/过月/过月撤销 3 proc 本险种缺(清单随回执); 批量修改/导入=旧端映射 Q 无独立后端">
              <el-button disabled>过月撤销/批量修改/导入</el-button>
            </wb-dsf-tip>
          </el-form>
          <h4>合同(TC90)</h4>
                              <wb-cols-panel v-if="!legacyOn()" :k="'report|' + K.key + '#1'" :all="['atc900','aac003','aac002','atc90a','atb930','aae100']"></wb-cols-panel>
<el-table v-if="!legSwap('report|' + K.key, 1)" :data="st.tc90" size="small" border max-height="280" highlight-current-row
                    @current-change="r=>st.tc90sel=r">
            <el-table-column v-for="c in colShow('report|' + K.key + '#1', ['atc900','aac003','aac002','atc90a','atb930','aae100'])" :key="c" :prop="c" min-width="90">
              <template #header>
                <div style="line-height:1.15;padding:1px 0">
                  <div>{{ zh(c) }}</div>
                  <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                </div>
              </template>
            </el-table-column>
          </el-table>                    
                    <wb-legacy-table v-if="legSwap('report|' + K.key, 1)" :face="'report|' + K.key" :ti="1" :rows="st.tc90" :height="280"></wb-legacy-table>

          <wb-pager :page="st.tc90page" :page-size="st.tc90size" :total="st.tc90total" @change="(p, s) => loadTc90(p, s)" hint="主键升序同旧系统, 新提交行在尾页"/>
          <h4>名单(TC9W)</h4>
                              <wb-cols-panel v-if="!legacyOn()" :k="'report|' + K.key + '#0'" :all="['atc9w0','aac003','atc9w1','aae002','atc9w2','atc9w8']"></wb-cols-panel>
<el-table v-if="!legSwap('report|' + K.key, 0)" :data="st.grids[K.key].rows" size="small" border :height="tH(400)">
            <el-table-column v-for="c in colShow('report|' + K.key + '#0', ['atc9w0','aac003','atc9w1','aae002','atc9w2','atc9w8'])" :key="c" :prop="c" min-width="90">
              <template #header>
                <div style="line-height:1.15;padding:1px 0">
                  <div>{{ zh(c) }}</div>
                  <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                </div>
              </template>
            </el-table-column>
          </el-table>                    
                    <wb-legacy-table v-if="legSwap('report|' + K.key, 0)" :face="'report|' + K.key" :ti="0" :rows="st.grids[K.key].rows" :height="tH(400)"></wb-legacy-table>

          <wb-pager :page="st.grids[K.key].page" :page-size="st.grids[K.key].pageSize" :total="st.grids[K.key].total" @change="(p, s) => loadGrid(K.key, p, s)"/>
          <pre class="log" v-if="st.log">{{ st.log }}</pre>
        </el-tab-pane>

        <el-tab-pane name="yy" label="参保异议查询">
          <el-form inline size="small">
            <wb-dsf-tip menu="人才派遣管理›员工异动/补退费管理›参保异议查询" page="五险一金 tdcan_cont" area="查询" btn="查询"
              note="GET REQ-tdcan_cont-tc9wStore-Q (tc9wStore_grid) 只读">
              <el-button type="primary" :loading="yy.busy" @click="yyLoad()">查询</el-button>
            </wb-dsf-tip>
          </el-form>
          <el-table :data="yy.rows" size="small" border :height="tH(340)">
            <el-table-column v-for="c in ['atc9w0','aac003','aae002','atc9w1','atc9w2','atc9w8','aaa050']" :key="c" :prop="c" min-width="90">
              <template #header>
                <div style="line-height:1.15;padding:1px 0">
                  <div>{{ zh(c) }}</div>
                  <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                </div>
              </template>
            </el-table-column>
          </el-table>
          <wb-pager :page="yy.page" :page-size="yy.pageSize" :total="yy.total" @change="(p, s) => yyLoad(p, s)"/>
          <div class="kv">异议处理=PRC_异议处理/医保异议同步(在册)——处理键随 hz.js 成果确认面, 此处只读</div>
        </el-tab-pane>
      </el-tabs>
    </div>`,
    setup() {
      onMounted(onMountedAll);
      return { st, KINDS, loadTc90, gen, loadGrid, emp, yy, yyLoad, loadAaa030, api, zh: WB.zh };
    },
  };
})();
