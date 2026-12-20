/* 可复用 UI 组件(对象定义, 由 index.html 启动脚本注册为全局组件)。 */
(() => {
  const { ref, onMounted } = Vue;
  const { api } = WB;

  /** 合同选择器: 身份证/姓名/合同号搜索 → 表格选择, @pick 回传整行 */
  WB.ui.contractPick = {
    name: "WbContractPick",
    emits: ["pick"],
    template: `
    <div>
      <el-form inline>
        <el-form-item label="搜合同">
          <el-input v-model="q" placeholder="身份证 / 姓名 / 合同号" style="width:220px"
                    @keyup.enter="search"/>
          <el-button type="primary" plain :loading="busy" @click="search">搜索</el-button>
        </el-form-item>
      </el-form>
      <el-table v-if="rows.length" :data="rows" size="small" border max-height="260">
        <el-table-column prop="atc900" label="合同号" width="90"/>
        <el-table-column prop="aac003" label="姓名" width="90"/>
        <el-table-column prop="aac002" label="身份证" width="170"/>
        <el-table-column label="状态" width="70">
          <template #default="{ row }">
            <el-tag :type="api.contractStateType(row.atb90r)" size="small">{{ api.contractState(row.atb90r) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="atc90a" label="类别" width="110"/>
        <el-table-column prop="atc90c" label="开始" width="100"/>
        <el-table-column prop="atc90d" label="终止" width="100"/>
        <el-table-column prop="aab004" label="单位" min-width="160" show-overflow-tooltip/>
        <el-table-column label="" width="70">
          <template #default="{ row }">
            <el-button size="small" type="primary" link @click="$emit('pick', row)">选择</el-button>
          </template>
        </el-table-column>
      </el-table>
      <div v-if="searched && !rows.length" class="kv">无匹配合同</div>
    </div>`,
    setup() {
      const q = ref(""); const rows = ref([]); const busy = ref(false); const searched = ref(false);
      async function search() {
        if (!q.value.trim()) { ElementPlus.ElMessage.warning("输入身份证/姓名/合同号"); return; }
        busy.value = true;
        try { rows.value = (await api.wb("/contract-search?q=" + encodeURIComponent(q.value.trim()))) || []; }
        catch (e) { ElementPlus.ElMessage.error(e.message); }
        busy.value = false; searched.value = true;
      }
      return { q, rows, busy, searched, search, api };
    },
  };

  /** 东软对应位置漂浮提示(全站标准, 2026-11-11 定调): 每个操作按键声明旧系统
     菜单/模块、页面(码+名称)、板块、按键名, 悬停才显示, 不占界面。
     用法: <wb-dsf-tip menu=".." page=".." area=".." btn=".." note=".."><el-button../></wb-dsf-tip>
     note 写新旧差异(如"新系统新增能力"/"沿用旧系统报错行为"), 东软无对应的写明。 */
  WB.ui.dsfTip = {
    name: "WbDsfTip",
    props: { menu: String, page: String, area: String, btn: String, note: String },
    template: `
    <el-tooltip placement="bottom-start" effect="light" :hide-after="0">
      <template #content>
        <div style="max-width:380px;font-size:12px;line-height:1.8">
          <div style="font-weight:600">东软系统对应位置</div>
          <div v-if="menu">菜单/模块：{{ menu }}</div>
          <div v-if="page">页面：{{ page }}</div>
          <div v-if="area">板块：{{ area }}</div>
          <div v-if="btn">按键：{{ btn }}</div>
          <div v-if="note" style="color:#909399;margin-top:2px">{{ note }}</div>
        </div>
      </template>
      <span style="display:inline-block"><slot/></span>
    </el-tooltip>`,
  };

  /** 查询分页器(标准件): :page/:total/:page-size, @change(新页码)。
      配套 QueryExecutor 10 行/页(主键升序) — 所有 GET /interaction 列表面共用,
      页内过滤条件不变只翻页; 找新提交行优先用页内过滤条件。 */
  /* 标准翻页器(2026-12-04 用户口径"页码要能直接跳"): el-pagination 内核 —
     页码按钮组 + 每页行数(10/20/50/100, 后端 QueryExecutor 1..200) + 跳至第 N 页 +
     共 N 条; zh-cn locale 已配(弹窗按钮同治)。事件 change(page, pageSize):
     页码/跳页带当前 pageSize, 改行数回第 1 页; 父端 load(page, size) 两参直收。 */
  WB.ui.pager = {
    name: "WbPager",
    props: {
      page: { type: Number, default: 1 },
      total: { type: Number, default: 0 },
      pageSize: { type: Number, default: 10 },
      hint: { type: String, default: "主键升序同旧系统, 新提交行在尾页 — 用过滤条件定位最快" },
    },
    emits: ["change"],
    data() { return { sizes: [10, 20, 50, 100], innerSize: this.pageSize }; },
    watch: { pageSize(v) { this.innerSize = v; } }, // 父级绑定是锚(8c78d88 课: 忘绑则页码组停在 10/页)
    template: `
    <div v-if="total > 0" style="margin:6px 0;display:flex;align-items:center;gap:12px">
      <el-pagination small background layout="total, sizes, prev, pager, next, jumper"
        :total="total" :page-size="innerSize" :current-page="page" :page-sizes="sizes"
        @current-change="p => $emit('change', p, innerSize)"
        @size-change="s => { innerSize = s; $emit('change', 1, s); }"/>
      <span class="wb-pager-hint" style="color:#909399;font-size:12px">{{ hint }}</span>
    </div>`,
  };

  /* ═══ 单397 主区布局双模式(案B 分模式记忆·用户 2026-12-15 三裁) ═══
     rcpq_layout_mode=new|legacy(非法值回落 new, header 第二 radio 切换)。
     新模式列预设=现行新列集·仿旧模式列预设=WB.LAYOUT 冻结旧列集列序(legacy-layout.js,
     gen397.py 自 layout_map.json+供数硬门台账生成; 未冻结面仿旧=维持新版呈现, 如实申报)。
     自定义列分模式分键互不覆盖: wb.qcols.<k> / wb.qcols.legacy.<k>; 无自定义=该模式预设;
     恢复默认=复位本模式键。查询族注册 hook(mode 切换即时重算列·不重发查询·绕必录门)。 */
  WB.layoutState = Vue.reactive({
    mode: localStorage.getItem("rcpq_layout_mode") === "legacy" ? "legacy" : "new", // 非法值回落 new
  });
  WB.colsTick = Vue.reactive({ v: 0 }); // localStorage 无响应性→列变更自 bump, 模板 colOn 读此计数入依赖
  WB.layoutKit = {
    _hooks: [],
    hook(fn) { this._hooks.push(fn); return () => { const i = this._hooks.indexOf(fn); if (i >= 0) this._hooks.splice(i, 1); }; },
    fire() { this._hooks.slice().forEach(fn => { try { fn(); } catch (e) { console.warn("layout hook", e); } }); },
    faceKey(k) { // tab 键→face("page|tab") 唯一后缀匹配(跨页重名 tab 防误挂=111/112 候选序课的键域版)
      const L = window.WB.LAYOUT;
      if (!L || !k) return null;
      const ks = Object.keys(L.faces).filter(x => x === k || x.endsWith("|" + k));
      return ks.length === 1 ? ks[0] : null;
    },
    hasPreset(k) { return !!this.faceKey(k); },
    preset(k, allCols) { // 冻结旧列序∩当前可用列; 无预设/过滤后空= null(回落调用方决定)
      const fk = this.faceKey(k);
      if (!fk) return null;
      for (const tt of WB.LAYOUT.faces[fk]) {
        const c = tt.cols.map(x => x.c).filter(c => (allCols || []).includes(c));
        if (c.length) return c;
      }
      return null;
    },
    qkey(k, legacy) { return (legacy ? "wb.qcols.legacy." : "wb.qcols.") + k; },
    savedCodes(k, legacy) { try { return JSON.parse(localStorage.getItem(this.qkey(k, legacy)) || "null") || []; } catch (e) { return []; } },
    savedShow(k, allCols, legacy, def) { // 自定义⊂可用列保持预设序; 无自定义=该模式预设 def
      const saved = this.savedCodes(k, legacy);
      return Array.isArray(saved) && saved.length ? allCols.filter(c => saved.includes(c)) : def;
    },
    showZh(k, c) { // 仿旧模式表头=旧列名 verbatim(old_seq); 新模式=zh 双语形不动
      if (WB.layoutState.mode === "legacy") {
        const fk = this.faceKey(k);
        if (fk) for (const tt of WB.LAYOUT.faces[fk]) { const h = tt.cols.find(x => x.c === c); if (h && h.z) return h.z; }
      }
      return WB.zh(c);
    },
    legSwap(fk, ti) { // 该面该网格仿旧可换=legacy 且 WB.LAYOUT 有此 face 精确 ti 冻结对(未冻结面仿旧=维持新版)
      if (WB.layoutState.mode !== "legacy") return false;
      const L = window.WB.LAYOUT;
      const fs = L && L.faces[fk];
      return !!fs && fs.some(t => t.ti === ti);
    },
  };
  // 模板列过滤助手(静态面转换器 colShow/colObjs/colOrder 背书; 均入 render 依赖=模式/勾选即时重渲):
  WB.colsShow = (k, defCodes) => { // 新模式自定义列过滤(码数组形·保持预设序)
    WB.colsTick.v;
    return WB.layoutKit.savedShow(k, defCodes, false, defCodes);
  };
  WB.colsObjs = (k, arr) => { // 对象列形([{c,label,w}...])过滤, 保序保对象
    WB.colsTick.v;
    const codes = arr.map(x => x.c);
    const show = WB.layoutKit.savedShow(k, codes, false, codes);
    return arr.filter(x => show.includes(x.c));
  };
  WB.colsOrder = (face, ti, defCols, def) => { // approval 特形: 仿旧=冻结旧列序∩GRIDS 可用列(无冻结维持新列)·两模式均可自定义; def=默认集(单475 可选时刻列默认隐藏·缺省=defCols 原行为不变)
    const lg = WB.layoutState.mode === "legacy";
    let base = defCols;
    if (lg) {
      const L = window.WB.LAYOUT;
      const fs = L && L.faces[face];
      const t = fs && (fs.find(x => x.ti === ti) || fs[0]);
      if (t) base = t.cols.map(x => x.c).filter(c => defCols.includes(c));
    }
    return WB.layoutKit.savedShow(face + "#" + ti, base, lg, def || base);
  };
  WB.setLayout = (m) => {
    if (m !== "new" && m !== "legacy") m = "new";
    WB.layoutState.mode = m;
    localStorage.setItem("rcpq_layout_mode", m);
    WB.layoutKit.fire(); // 查询族即时重算列; 静态面 v-if=legacyOn() 自动换表
  };
  // 静态面列面板/colOn 状态族(k="face|tab#ti" 形; 查询族 k=tab 键, 两族键域天然不相交)
  WB.colsAll = {}; // k → 可选列码数组(wb-cols-panel 挂载时登记; colOn 全局可查)
  WB.colsOn = (k, c, def) => {
    WB.colsTick.v; // 依赖触达(render 追踪)
    let all = WB.colsAll[k];
    if (!all) { // 挂载序竞争兜底(单397 实测课): 模式切换重挂窗口面板未登记, 直查静态注册表
      const i = k.lastIndexOf("#");
      const t = i > 0 && WB.FACE_COLS ? ((WB.FACE_COLS[k.slice(0, i)] || []).find(x => x.ti === +k.slice(i + 1))) : null;
      if (t) all = t.cols;
    }
    if (!all) return true; // 未登记且无注册表=不裁(保守全显)
    return WB.layoutKit.savedShow(k, all, false, def || all).includes(c); // def=默认集(单475·缺省=all 原行为不变)
  };

  /* 字段面板(静态面铺开标准件·两模式同件分键): :k 面键·:all 可选列(码串或 {c,z})·legacy 分键。
     勾选即存(查询族同 UX)·恢复默认=复位本模式键。 */
  WB.ui.colsPanel = {
    name: "WbColsPanel",
    props: { k: String, all: Array, legacy: { type: Boolean, default: false }, def: { type: Array, default: null } }, // def=默认勾选集(单475 可选时刻列默认隐藏·缺省 null=全集原行为不变)
    computed: {
      items() { return (this.all || []).map(x => typeof x === "string" ? { c: x, z: WB.zh(x) } : x); },
      codes() { WB.colsTick.v; return this.items.map(x => x.c); },
      sel() { return WB.layoutKit.savedShow(this.k, this.codes, this.legacy, this.def || this.codes); },
    },
    methods: {
      tg(c, v) { // 勾选即存; 全不勾=按空选拒绝(至少留一列, 面板语义与查询族一致)
        let cur = WB.layoutKit.savedShow(this.k, this.codes, this.legacy, this.def || this.codes).slice();
        if (v && !cur.includes(c)) cur.push(c);
        if (!v) { cur = cur.filter(x => x !== c); if (!cur.length) return; }
        WB.colsSave(this.k, cur, this.legacy);
      },
      resetDef() { WB.colsReset(this.k, this.legacy); }, // 单476: methods.def 改名避批1 props.def 撞名(@click="def" 曾解析到 prop 静默失效·候裁)
    },
    mounted() { // 登记+tick 自 bump: 模式切换重挂窗口 colOn 重渲立即有据可查(否则全显卡死到下次数据刷新)
      const a = this.codes.slice();
      WB.colsAll[this.k] = a;
      this._a = a;
      WB.colsTick.v++;
    },
    unmounted() { if (WB.colsAll[this.k] === this._a) delete WB.colsAll[this.k]; }, // 仅本人登记才删(v-if 换装挂载序竞争防误删后来者)
    template: `
    <el-popover placement="bottom-end" width="300" trigger="click">
      <template #reference>
        <el-button size="small">字段({{ sel.length }}/{{ items.length || "?" }})</el-button>
      </template>
      <div style="margin-bottom:6px;display:flex;align-items:center;gap:8px">
        <el-button size="small" @click="resetDef">恢复默认</el-button>
        <span style="color:#909399;font-size:12px">勾选即存, 按模式分别记忆</span>
      </div>
      <div style="max-height:300px;overflow:auto;display:flex;flex-direction:column;gap:2px">
        <el-checkbox v-for="(x, i) in items" :key="i" :model-value="sel.includes(x.c)"
          @change="v => tg(x.c, v)">{{ x.z }} <span style="color:#909399;font-size:11px">{{ x.c }}</span></el-checkbox>
      </div>
    </el-popover>`,
  };
  WB.colsSave = (k, arr, legacy) => { localStorage.setItem(WB.layoutKit.qkey(k, legacy), JSON.stringify(arr)); WB.colsTick.v++; };
  WB.colsReset = (k, legacy) => { localStorage.removeItem(WB.layoutKit.qkey(k, legacy)); WB.colsTick.v++; };

  /* 单468 渲染层码表翻译注册表: WB.codeFmt[字段码] = {码值: 名称}。各页 loadCodes 形
     (api.wb("/codes?category=CAT")·AA10 正本·非空才覆写不白屏)拉取后登记; 消费三口:
     ① el-table-column :formatter="fmtCol"(网格列统一收割) ② wb-legacy-table cell()
     兜底(仿旧模式) ③ 页内 formatter(qcFmt 等)经 WB.fmtCell。库内两形态兼容: 纯码 '1'
     查表译名; 全串 '1-固定期限' 按 '-' 前缀取码译名(hire 批次行 Excel 纯码/表单全串并存,
     L50-216 双形态注记); 未登记/未命中=原值直显(申报)不白屏。 */
  WB.codeFmt = {};
  WB.fmtCell = (field, v) => {
    if (v === null || v === undefined || v === "") return v;
    const m = WB.codeFmt[field];
    if (!m) return v;
    const s = String(v);
    if (m[s] != null) return m[s];
    const k = s.split("-")[0];
    return (k !== s && m[k] != null) ? m[k] : v;
  };
  WB.fmtCol = (row, column, cellValue) => WB.fmtCell(column.property, cellValue); // :formatter 直挂形

  /* 仿旧网格(静态面用): face="page|tab"·ti=同面第几网格; 列=冻结旧列集列序(z=旧列名 verbatim),
     值翻译走 WB.LAYOUT.fmt(收割缺=原值直显); 自定义分键 wb.qcols.legacy.<face#ti>。
     单468: cell() 兜底扩 WB.codeFmt 页注册表(L50-036 统一收割——fmt 缺族走页注册表,
     双轨: LAYOUT.fmt 静态收割账仍先行, 注册表未命中=原值直显申报不变)。 */
  WB.ui.legacyTable = {
    name: "WbLegacyTable",
    props: { face: String, ti: { type: Number, default: 0 }, rows: Array, busy: Boolean, height: [String, Number] },
    computed: {
      preset() {
        const L = window.WB.LAYOUT;
        const fs = L && L.faces[this.face];
        if (!fs || !fs.length) return null;
        return fs.find(t => t.ti === this.ti) || fs[0];
      },
      items() { return this.preset ? this.preset.cols : []; },
      show() { // 码域过滤(items={c,z} 对象数组 — 必先映码再 savedShow, 直喂对象=includes 恒空=整表消失(2026-12-15 实锚)
        WB.colsTick.v;
        const codes = this.items.map(x => x.c);
        const got = WB.layoutKit.savedShow(this.face + "#" + this.ti, codes, true, codes);
        return this.items.filter(x => got.includes(x.c));
      },
    },
    methods: {
      cell(c, v) { // 码值翻译(WB.LAYOUT.fmt 收割账); 收割缺=原值直显(申报)
        const hit = WB.fmtCell(c, v); // 单468: 页注册表(WB.codeFmt)兜底先行, 未命中走 fmt
        if (hit !== v) return hit;
        const f = window.WB.LAYOUT && WB.LAYOUT.fmt[c];
        const h2 = (v === null || v === undefined) ? undefined : f && f[String(v)];
        return h2 !== undefined ? h2 : v;
      },
    },
    template: `
    <div>
      <div v-if="items.length" style="margin:2px 0 4px">
        <wb-cols-panel :k="face + '#' + ti" :all="items" :legacy="true"></wb-cols-panel>
      </div>
      <el-table v-if="show.length" :data="rows || []" size="small" border :height="height"
        v-loading="busy" style="margin-top:2px">
        <el-table-column v-for="(c, i) in show" :key="face + '#' + ti + ':' + i" :prop="c.c"
          :label="c.z" min-width="100" show-overflow-tooltip>
          <template #default="{ row }">{{ cell(c.c, row[c.c]) }}</template>
        </el-table-column>
      </el-table>
      <div v-else class="kv">列配置为空(恢复默认可复位)</div>
    </div>`,
  };
})();
