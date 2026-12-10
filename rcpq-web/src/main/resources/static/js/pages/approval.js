/* 审批·参数与档案(审批角色余 14 叶页工作台化, 桥单 20261201-073): 参数管理族 8
   (tdga 所得税/tdgb 社保参数/tdgc 报减异动期/tdgg 平均工资/tdgh 最低工资/tdgi 超龄退休/
   tdgf 个人信息更新/tdgj 险金户) + 单位族 3(azaa 维护/azab 变更/azad 查询) +
   协议申请族 3(tdaa 新签/tdab 续签终中止/tdac 变更申请)——docs/legacy/角色界面清单/审批.md 逐键。
   通道(零新增后端): 查询=GET REQ-Q→QueryExecutor(等值+模糊·单301: like=包含/rlike=前缀, 区间参数不生效 tip 注明);
   保存=REQ update 通道(rows 整行, UpdateExecutor 元数据白名单); tdaa 暂存/提交审核=
   tdaaService.doSave/doCommit(网关专用路由); tdab 续签=tdabService.doContinue;
   同步结算单元名称=/proc PKG_SYNCHR_UPDATE.PRC_变更结算单元名称(069 移植);
   azaa 保存=azaaService.update(saveUnitTree)/联系人=doSave(saveContact)/azab=auditUnitUpdate。
   纯查询页(azad/tdgf 查询腿)只读; 删除类键=旧端映射 Q 或逻辑删除铁律无独立后端 → tip。 */
(() => {
  const { ref, reactive, onMounted } = Vue;
  const { api } = WB;
  const { ElMessage, ElMessageBox } = ElementPlus;

  // ── 参数族 8 页配置(网格 store/Q/save/主键/显示列; 编辑列=显示列) ──
  const GRIDS = {
    tdga: { label: "所得税参数", page: "td/g/a tdga_cont", area: "个人所得税参数维护",
      note: "AA92+AA93 双网格; 卷 26 实修闭环(AA92 生成器)", dual: [
        { t: "AA92 参数项目", store: "aa92Store", q: "REQ-tdga_cont-aa92Store-Q", save: "REQ-tdga_cont-aa92Store-Save",
          pk: "aaa921", cols: ["aaa921", "aaa922", "aae019", "aae013"] },
        { t: "AA93 纳税级别", store: "aa93Store", q: "REQ-tdga_cont-aa93Store-Q", save: "REQ-tdga_cont-aa93Store-Save",
          pk: "aaa930", cols: ["aaa930", "aaa931", "aaa932", "aaa933", "aaa934", "aae013"] },
      ] },
    tdgb: { label: "社保参数", page: "td/g/b tdgb_cont", area: "查询列表",
      note: "AA94 比例/大病额/有效期; 新增修改=开夹具表单(旧端映射 Q), 删除键无独立后端 tip",
      g: { t: "AA94 社保参数", store: "aa94Store", q: "REQ-tdgb_cont-aa94Store-Q", save: "REQ-tdgb_cont-aa94Store-Save",
        pk: "aaa940", cols: ["aaa941", "aaa100", "aaa942", "aaa943", "aaa944", "aaa945", "aaa946", "aaa947"] } },
    tdgc: { label: "报减异动期", page: "td/g/c tdgc_cont", area: "(页首)",
      note: "AA95 属地异动截止日(1 社保/2 费用); 双页签分段活过滤=旧 doQuery :67/:73 双 store 分段 aaa952='1'/'2'(299 池② I017 P4: 原 GRIDS 无 fixed 致分段语义丢失·行数碰巧同 3 系全表小表; 与 tdgh/tdgi aaa991 fixed 已随迁相反如实分记→dual 两实例 fixed 绑参承接; 网格+表单双 store 同源旧端 aa95Store_grid/form)",
      dual: [
        { t: "AA95 社保段(aaa952='1')", store: "aa95Store_grid", q: "REQ-tdgc_cont-aa95Store-Q", save: "REQ-tdgc_cont-aa95Store-Save",
          pk: "aaa950", fixed: { aaa952: "1" }, cols: ["aaa100", "aaa101", "aaa951", "aaa952"] },
        { t: "AA95 费用段(aaa952='2')", store: "aa95Store_grid", q: "REQ-tdgc_cont-aa95Store-Q", save: "REQ-tdgc_cont-aa95Store-Save",
          pk: "aaa950", fixed: { aaa952: "2" }, cols: ["aaa100", "aaa101", "aaa951", "aaa952"] },
      ] },
    tdgg: { label: "平均工资基数", page: "td/g/g tdgg_cont", area: "结果列表",
      note: "AA98 类别(社保/省公积金/市公积金/省医保/市医保/省工伤/市工伤); 9 新增键=旧端映射 Q(同夹具表单), 卷 49 实测",
      g: { t: "AA98 基数区间", store: "aa98Store_list", q: "REQ-tdgg_cont-query", save: "REQ-tdgg_cont-update",
        pk: "id", cols: ["aaa981", "aaa982", "aaa983", "aaa984", "aaa985", "aaa986", "aaa987", "aaa988"] } },
    tdgh: { label: "最低工资", page: "td/g/h tdgh_cont", area: "最低工资标准",
      note: "AA99 aaa991='1' 段; 新增参数=旧端映射 Q, 卷 49 实测",
      g: { t: "AA99 最低工资", store: "aa99Store", q: "REQ-ae2d6c175d8e46c4b93cfdeaf1674d7d",
        save: "REQ-a711678dd2f04e0ead33b960a4c9a070", pk: "aaa990", fixed: { aaa991: "1" },
        cols: ["aaa992", "aaa996", "aaa997", "aae013"] } },
    tdgi: { label: "超龄退休提醒", page: "td/g/i tdgi_cont", area: "超龄年龄及退休提醒时间设置",
      note: "AA99 aaa991='2' 段(服务层存活页未实测卷 11)",
      g: { t: "AA99 超龄设置", store: "aa99Store", q: "REQ-3363f6add78f46d4b3c0841e02d82aa6",
        save: "REQ-0b844c5b381e4377baee5ef9aed16d97", pk: "aaa990", fixed: { aaa991: "2" },
        // 271 修复批#2 ⑥: 旧 aa99Store.ds.js nullable=false 三件必录(UI 层前置·266 定谳口径)
        required: ["aaa993", "aaa994", "aaa995"],
        cols: ["aaa992", "aaa993", "aaa994", "aaa995"] } },
    tdgf: { label: "个人信息更新", page: "td/g/f tdgf_cont", area: "员工个人编号信息列表", readOnly: true,
      note: "TC90 203 列选关键列只读; 导出列表/个人编号导入更新=无后端 tip(导入通道属 import 域)",
      g: { t: "TC90 个人编号", store: "tc90Store", q: "REQ-tdgf_cont-tc90Store-Q", pk: "atc900",
        cols: ["atc900", "aac003", "aac002", "atc904", "atc90a", "aae100", "aab004"] } },
    tdgj: { label: "险金户信息", page: "td/g/j tdgj_cont", area: "险金户头信息",
      note: "AA03 四列(户头名/社保账号/公积金账号), 保存=REQ update; 卷 27 实测",
      noAdd: true, // 253 裁定(G1·回执 252 候裁): 旧端无新增键=摘新增按钮对齐旧端行为(AA03 实体
      // 无 @GeneratedValue+PG 无 seq_aa03=无发号通路); AA03 发号通路=改造清单候选(勿动实体/勿建 seq)
      g: { t: "AA03 险金户", store: "aa03Store", q: "REQ-b073b82638ac4c27b2a6906fa12155dd",
        save: "REQ-bbfe0e465bbb4b0c8b5f31b90529b2ce", pk: "aaa030",
        // 271 修复批#2 ⑦: 旧 aa03Store.ds.js nullable=false 公积金账号必录(263 run7 旧 UI
        // 「[公积金账号]校验未通过」mbox 实拍实锚)
        required: ["aaa033"],
        cols: ["aaa031", "aaa032", "aaa033"] } },
  };

  const st = reactive({
    tab: "tdga",
    grids: {}, // key -> {rows, busy, sel, form, isNew}
    az: { q: { aab004: "" }, rows: [], busy: false, sel: null, form: {},
          // 347 批 I065 P3 新增腿: isNew=新增模式(父=选中行)·newRoot=父为 45 零根行(一级单位
          // aaa030='1'+aaa031 默认只读展示)·extra=隐藏列(经办三件套 aae019/020/036)
          isNew: false, newRoot: false, extra: {},
          // 单359 门关休眠 flag(回执 358 候裁 2 终裁＝案 b 门关·用户 2026-12-12 终裁「复刻锚=
          // 旧系统运行态行为·没有特殊情况」+补充裁定「保留不保留按实测对比结果为准」): azaa 旧侧
          // 运行态=整页死面——azaa_cont.js page_init :12 init_tree() 第一句 throw
          // userTrees.getDataStore is not a function→:13 page_render+:15-30 八 dojo.connect
          // (jsid_save/jsid_del/qs_aab004/jsid_concat/jsid_file/jsid_aaa031×2/jsid_bae011×2)
          // 全部未挂=保存/删除/检索/联系人/附件/QuickSearch 全不可达·8091 实拍 body 216 空壳
          // (work/ddcp357/357_legacy_page_probe.log 7/7 ALL PASS·指导方独立复现)——面内活件
          // 默认不渲染; 复活=改 true 一处·数据面通道活维持(REQ-azaa_cont-ab01Store-Query/
          // Update/saveContact+/wb/azaa-next-aab00a registry 在册=probe347 API 层实弹)
          azaaOn: false,
          c: { rows: [], sel: null, form: {}, open: false } },
    azab: { q: { aab004: "" }, rows: [], busy: false, sel: null, form: {} },
    azad: { q: { aab004: "" }, rows: [], busy: false,
            tab: "1", sel: null, ab06: [], ab07: [], det: { open: false, row: {} } },
    tdaa: { rows: [], busy: false, sel: null, form: {}, au: { atb911: "11", atb912: "2", atb913: "" },
            tb93: { open: false, rows: [], sel: null, form: {}, busy: false } },
    tdab: { rows: [], busy: false, sel: null, q: { aab004__like: "" },
            xq: { open: false, row: null, form: {}, newForm: {}, busy: false },
            zz: { open: false, row: null, form: {}, busy: false },
            det: { open: false, row: null } },
    tdac: { rows: [], busy: false, sel: null, form: {}, au: { atb911: "13", atb912: "2", atb913: "" },
            qq: { open: false, rows: [], q: { aab004: "" }, busy: false } },
    // ═══ 单313 弹窗域族四页签弹窗 state(I016 tdgb/I017 tdgc/I018 tdgg/I019 tdgh) ═══
    gbd: { open: false, flag: "", aaa940: null, form: {}, req: {}, regions: [], kw: "", busy: false },
    gcd: { open: false, flag: "", aaa950: null, seg: "1", form: {}, regions: [], kw: "", busy: false },
    ggd: { open: false, id: null, aaa981: "", title: "", form: {}, req: {}, busy: false },
    ghd: { open: false, form: {}, busy: false },
    cds: { AAA941: [], AAA943: [], AAA981: [] }, // 码表(tdgb 参数项目/可否补结·tdgg 类别·tdla 先例同法)
  });
  // 桥单 155/T6: dual 页每网格实例独立 state(旧 tdga_cont.js page_init :30-41 双 store 双
  // query + doSave1/doSave2 :62-92 各自保存——原 dual[0] 硬编码致 AA93 永不载入)
  Object.keys(GRIDS).forEach(k => {
    st.grids[k] = (GRIDS[k].dual || [GRIDS[k].g]).map(() =>
      ({ rows: [], busy: false, sel: null, form: {}, isNew: false, page: 1, total: 0 }));
  });

  function iquery(code, params) { return api.iquery(code, params); }

  // ── 参数族通用: 查询/选中/新增/保存(idx=网格实例序; dual 页 loadG 不带 idx=全成员齐载) ──
  function gAt(k, idx) { const arr = st.grids[k]; return arr[idx != null ? idx : 0]; }
  async function loadG(k, page, size, idx) {
    const list = GRIDS[k].dual || [GRIDS[k].g];
    const targets = idx != null ? [list[idx]] : list;
    const idxs = idx != null ? [idx] : list.map((_, i) => i);
    for (let n = 0; n < targets.length; n++) {
      const g = targets[n]; const cfg = st.grids[k][idxs[n]];
      cfg.busy = true;
      if (page != null) cfg.page = page;
      if (size || !cfg.pageSize) cfg.pageSize = size || 10;
      try { const r = await iquery(g.q, Object.assign({ store: g.store, page: String(cfg.page), pageSize: String(cfg.pageSize) }, g.fixed || {}));
        cfg.rows = r.rows || []; cfg.total = r.totalCount || 0; }
      catch (e) { ElMessage.error(e.message); }
      cfg.busy = false;
    }
  }
  function pickG(k, row, gi, idx) {
    const cfg = gAt(k, idx); const g = GRIDS[k].dual ? GRIDS[k].dual[idx] : GRIDS[k].g;
    if (!row) { cfg.sel = null; cfg.isNew = false; return; } // 251: 重载清高亮路径 emit(null) 不再炸半程清空 form(保留用户所填)
    if (cfg._quiet) return; // 251: 保存后重渲染窗口期 programmatic current-change 不劫持 sel/form(tdgb 354 之祸)
    cfg.sel = row; cfg.isNew = false;
    cfg.form = {}; (g.cols || []).forEach(c => { cfg.form[c] = row[c] != null ? String(row[c]) : ""; });
  }
  function newG(k, idx) {
    const cfg = gAt(k, idx); const g = GRIDS[k].dual ? GRIDS[k].dual[idx] : GRIDS[k].g;
    cfg.sel = null; cfg.isNew = true; cfg.form = {};
    // 249 件1(战役真发现 #1 根修): 主键列置 null 非 ""——空串过 convertValue 实体 id 非 null
    // →detached persist EntityExistsException 500; null→@GeneratedValue 序列发号(UpdateExecutor
    // 协议「新增勿传主键」, PG seq last_value=NULL 实证 insert 通路此前从未走通)
    (g.cols || []).forEach(c => { cfg.form[c] = c === g.pk ? null : ""; });
    if (g.fixed) Object.assign(cfg.form, g.fixed);
  }
  async function saveG(k, idx) {
    const cfg = gAt(k, idx);
    const g = GRIDS[k].dual ? GRIDS[k].dual[idx] : GRIDS[k].g;
    if (!g.save) return ElMessage.warning("该页无保存通道(只读)");
    // 271 修复批#2(#16 必录族⑥⑦): UI 层前置必录校验——文案照抄旧 mbox 原文(266 定谳
    // 口径: 按 ds.js/JSP nullable=false 逐字移植·服务级不加严=API 裸调仍放行)。
    // ⑥ tdgi=「[女超龄年龄]校验未通过」族(263 run O5 wire 证)·⑦ tdgj=「[公积金账号]
    // 校验未通过」(263 run7 旧 UI mbox 实拍)。空值即拦+不发请求=落库不发生。
    const miss = (g.required || []).filter(c => cfg.form[c] == null || String(cfg.form[c]).trim() === "");
    if (miss.length) return ElMessage.error(`[${WB.zh(miss[0])}]校验未通过`);
    const row = Object.assign({}, cfg.sel || {}, cfg.form);
    if (cfg.isNew) { row.__isNew = true; if (row[g.pk] === "") row[g.pk] = null; } // 249 件1 双保险: 空串主键剔为 null
    try {
      const r = await api.interaction(g.save, { rows: [row], aae011: api.store.oper.aae011 });
      ElMessage.success(`已保存 (改 ${r.updated || 0} 增 ${r.inserted || 0})`);
      // 249 件2(战役真发现 #2 根修)+251 第7真发现根修: 保存后保持选中与表单对齐旧端
      // 「保存后可连续改」。定位一律按后端回传发号 pk(generatedPks)或行内 pk 精确匹配——
      // 251 实弹证伪 pk 差集找回(旧机制): 稳定 pk 升序下新行必落末页, 第一页差集永远落空;
      // 不稳定排序时差集可把漂入首页的存量行误认新行(tdgb 354 之祸: sel 被劫持→续改静默
      // 改写生产行)。新行不在当前页时回退 savedForm+回填发号 pk(form 带 pk 即可跨页续改,
      // UpdateExecutor 按 pk em.find 不依赖行在网)。_quiet 窗口期屏蔽重渲染期 programmatic
      // current-change 对 sel/form 的劫持, 400ms 后恢复用户点击语义。
      const savedForm = Object.assign({}, cfg.form);
      const pkv = row[g.pk] != null ? String(row[g.pk]) : null;
      const gen = Array.isArray(r.generatedPks) && r.generatedPks.length ? String(r.generatedPks[0]) : null;
      const wasNew = cfg.isNew;
      const wantPk = pkv != null ? pkv : (wasNew ? gen : null);
      cfg.isNew = false;
      cfg._quiet = true;
      await loadG(k, null, null, idx);
      let nr = wantPk != null ? (cfg.rows || []).find(x => x[g.pk] != null && String(x[g.pk]) === wantPk) : null;
      if (nr) { cfg.sel = nr; cfg.form = {}; (g.cols || []).forEach(c => { cfg.form[c] = nr[c] != null ? String(nr[c]) : ""; }); }
      else { cfg.sel = null; cfg.form = savedForm; if (wantPk != null) cfg.form[g.pk] = wantPk; }
      setTimeout(() => { cfg._quiet = false; }, 400);
    } catch (e) { ElMessage.error("保存失败: " + e.message); }
  }

  // ── 单位族 ──
  // 271 修复批#2 ⑪: aab020(经济类型)补入编辑面——旧 ab01Store.ds.js nullable=false 四列
  // (aab301/aab019/aab020/aae006)之一, 旧面行集含此列(POJODS -30050 拦截域), 新面原缺件。
  const AZCOLS = ["aab004", "aab00a", "aab019", "aab020", "aab013", "aab014", "aae005", "aae006", "aab998", "aab301"];
  // #16 ⑨⑪: azaa/azab 保存前置必录五列(旧 ab01Store.ds.js nullable=false+POJODS validate
  // wire 实文: -30050「[单位编号]数据不可为空」run10/「四列 NULL 即 -30050」run17)。UI 层
  // 前置弹同文案+不发请求; 服务级不加严=API 裸调仍放行(266 定谳口径)。
  const AB_REQUIRED = ["aab00a", "aab301", "aab019", "aab020", "aae006"];
  // 文案权威=旧 az/a/{a,b}/ab01Store.ds.js label 实文(非 field-zh 典值——aab301 旧 label
  // =「所在地区划」非「参保所属地[代码]」, 铁律 10 以 ds 实文为准); 拦截层=POJODS validate
  // -30050(「[label]数据不可为空」, run10/run17 wire 实文)。
  const AB_ZH = { aab00a: "单位编号", aab301: "所在地区划", aab019: "单位性质",
    aab020: "经济类型", aae006: "地址" };
  function abRequiredCheck(form) {
    const miss = AB_REQUIRED.filter(c => form[c] == null || String(form[c]).trim() === "");
    if (miss.length) { ElMessage.error(`[${AB_ZH[miss[0]]}]数据不可为空`); return false; }
    return true;
  }
  // 271 修复批#2 ⑨附加门(旧 azaa_cont.js doSave :391-409 / azab_cont.js :67-86 逐字):
  // aab00a 全数字→唯一性(排除自身)→「【单位编号】不能重复！」; 非数字→「输入不合法，请核查!」
  // (半角叹号照旧)。通道=ab01Store aab00a 等值行集(零服务改动)。
  async function azaaAab00aGates(form, selfAab001) {
    const aab00a = form.aab00a != null ? String(form.aab00a).trim() : "";
    if (aab00a) {
      if (/^[0-9]*$/.test(aab00a)) {
        const r = await iquery("REQ-azaa_cont-ab01Store-query",
          { store: "ab01Store", aab00a, page: "1", pageSize: "50" });
        const dup = (r.rows || []).some(x => String(x.aab001) !== String(selfAab001));
        if (dup) { ElMessage.error("【单位编号】不能重复！"); return false; }
      } else { ElMessage.error("输入不合法，请核查!"); return false; }
    }
    return true;
  }
  async function loadAz(page, size) {
    st.az.busy = true; st.az.page = page || 1;
    st.az.pageSize = size || st.az.pageSize || 10;
    try {
      const r = await iquery("REQ-azaa_cont-ab01Store-query",
        Object.assign({ store: "ab01Store", page: String(st.az.page), pageSize: String(st.az.pageSize) }, st.az.q));
      st.az.rows = r.rows || []; st.az.total = r.totalCount || 0;
    } catch (e) { ElMessage.error(e.message); }
    st.az.busy = false;
  }
  function pickAz(row) {
    // 347 批净发现: 重载窗口 current-change(null) 行 undefined TypeError 潜伏(319 课同族)——
    // null 行=清高亮(保留用户所填 form 同 251 pickG 形)+退出新增模式
    if (!row) { st.az.sel = null; st.az.isNew = false; st.az.newRoot = false; return; }
    st.az.sel = row; st.az.isNew = false; st.az.newRoot = false; st.az.form = {};
    AZCOLS.forEach(c => { st.az.form[c] = row[c] != null ? String(row[c]) : ""; });
  }
  // 347 批 I065 P3 新增腿(旧 azaa_cont.js doNew :220-294 树右键→平铺面选行作父=宿主形变申报
  // kanA D1): 门 :223-225/:227-229 verbatim; aab00a autogen=:253 getValueByHql → GET
  // /wb/azaa-next-aab00a 服务端等价(照旧形 max+1·CC-3 挂账勿径改走序列); 父五项继承 :254-264
  // (可改三列进 form, aaa021/aae007 隐藏列保存时自 sel 带=kanA D3); 经办三件套 :256-258;
  // :267-271 aab004='新增未保存单位信息'/haschild='false'; :274-292 一级单位(父=45 零根行)
  // aaa030='1'+aaa031 默认(旧 jsid_aaa031 required+QS enabled→新面只读展示=承载形变申报 D5)
  async function newAz() {
    if (!st.az.sel) { ElMessage.error("请选择要添加的位置！"); return; } // :223-225
    if (String(st.az.sel.id) === "userTrees") { // :227-229 平铺面结构性不可达保留(kanA D6)
      ElMessage.error("该节点为根结点不允许新增！"); return; }
    try {
      const gen = await api.wb("/azaa-next-aab00a");
      st.az.isNew = true; st.az.form = {};
      AZCOLS.forEach(c => { st.az.form[c] = ""; });
      st.az.form.aab00a = gen.aab00a; // :253
      st.az.form.aab004 = "新增未保存单位信息"; // :267-271
      ["aab301", "aab019", "aab020"].forEach(c => { // :254-264 父三项(表单可改; aaa021/aae007 隐藏)
        st.az.form[c] = st.az.sel[c] != null ? String(st.az.sel[c]) : ""; });
      st.az.extra = { aae019: api.store.oper.aae019, aae020: api.store.oper.aae020, // :256-258
        aae036: api.nowLocal() };
      st.az.newRoot = String(st.az.sel.id) === "0".repeat(45); // :274
      if (st.az.newRoot) st.az.form.aaa031 = "吉林省彩虹人才开发资源服务有限公司"; // :279-280
    } catch (e) { ElMessage.error(e.message); }
  }
  async function saveAz() {
    if (!abRequiredCheck(st.az.form)) return; // 271 #16 ⑨⑪(旧 :381 isModifiedAndValidate 必录)
    // 旧 azaa_cont.js doSave :384-388 附加门①: 有效协议门(checkIsHave "select count(*) from
    // TB90 where atb90r='3' and aab001=X"; aab001 有值才查——新增树节点无 aab001 跳过, 同旧)。
    // 文案半角逗号/叹号照旧 :386。
    const selfAab001 = st.az.sel ? st.az.sel.aab001 : null;
    if (selfAab001) {
      const ra = await iquery("REQ-tdab_cont-tb90Store-Q",
        { store: "v_ab01_tb90Store_1", aab001: String(selfAab001), atb90r: "3",
          page: "1", pageSize: "1" });
      if ((ra.totalCount || 0) > 0) {
        ElMessage.error("单位已经签订了有效的派遣协议,请至【单位基本信息变更】模块进行修改!");
        return;
      }
    }
    if (!(await azaaAab00aGates(st.az.form, selfAab001))) return; // 附加门②(:391-409)
    try {
      // 新增支 :414-430: proc 生成 45 位树 id(失败=「获取ID出错！」verbatim L427)
      let newId = null;
      if (st.az.isNew) {
        try {
          const pr = await api.proc("PKG_基本信息.PRC_单位树维护",
            { prm_parentid: String(st.az.sel.id) });
          newId = pr.id != null ? String(pr.id) : "";
        } catch (e) { ElMessage.error("获取ID出错！"); return; }
        if (!newId) { ElMessage.error("获取ID出错！"); return; }
      }
      const row = st.az.isNew
        ? Object.assign({}, st.az.form, { id: newId, ordernum: newId, // :414-431 id=ordernum+isvalid
            isvalid: "true", haschild: "false", parentid: String(st.az.sel.id), // :267-271
            aaa021: st.az.sel.aaa021, aae007: st.az.sel.aae007, // :254 隐藏两列继承(kanA D3)
            aae019: st.az.extra.aae019, aae020: st.az.extra.aae020, // :256-258 经办三件套
            aae036: st.az.extra.aae036,
            ...(st.az.newRoot ? { aaa030: "1" } : {}) }) // :280 一级单位
        : Object.assign({}, st.az.sel, st.az.form);
      const resp = await api.interaction("REQ-azaa_cont-ab01Store-Update",
        { rows: [row], aae011: api.store.oper.aae011 });
      ElMessage.success("保存成功！"); // :434/:449 verbatim 勘正(原修改支「单位信息已保存 (saveUnitTree)」非旧文)
      if (st.az.isNew) { // :433-445 树 createNode=平铺面 loadAz 重查等价; 表单不清(:441-443
        // 注释死=忠实 kanA D7); sel 转已存行(aab001 回自 saveUnitTree saved.aab001·二击保存=修改支
        // 同旧 rowset 态)
        const sv = resp.saved || {};
        st.az.sel = Object.assign({}, st.az.sel, row,
          sv.aab001 != null ? { aab001: sv.aab001 } : {});
        st.az.isNew = false; st.az.newRoot = false;
      }
      loadAz();
    } catch (e) { ElMessage.error("保存失败: " + e.message); }
  }
  async function loadContacts() {
    if (!st.az.sel) return;
    st.az.c.open = true;
    try {
      const r = await iquery("REQ-azaa_dialog_contact-ab07Store-query",
        { store: "ab07Store", aab001: st.az.sel.aab001 });
      st.az.c.rows = r.rows || [];
    } catch (e) { st.az.c.rows = []; }
  }
  async function saveContact() {
    try {
      await api.interaction("REQ-azaa_dialog_contact-ab07Store-save",
        { rows: [Object.assign({}, st.az.c.sel, st.az.c.form, { aab001: st.az.sel.aab001 })],
          aae011: api.store.oper.aae011 });
      ElMessage.success("联系人已保存 (doSave→saveContact)");
      loadContacts();
    } catch (e) { ElMessage.error("保存失败: " + e.message); }
  }
  async function loadAzab(page, size) {
    st.azab.busy = true; st.azab.page = page || 1;
    st.azab.pageSize = size || st.azab.pageSize || 10;
    try {
      const r = await iquery("REQ-azab_cont-ab01Store-query",
        Object.assign({ store: "ab01Store", page: String(st.azab.page), pageSize: String(st.azab.pageSize) }, st.azab.q));
      st.azab.rows = r.rows || []; st.azab.total = r.totalCount || 0;
    } catch (e) { ElMessage.error(e.message); }
    st.azab.busy = false;
  }
  function pickAzab(row) {
    st.azab.sel = row; st.azab.form = {};
    AZCOLS.forEach(c => { st.azab.form[c] = row[c] != null ? String(row[c]) : ""; });
  }
  async function saveAzab() {
    if (!abRequiredCheck(st.azab.form)) return; // 271 #16 ⑨⑪
    // 旧 azab_cont.js doSave :67-86: 仅 aab00a regex/唯一性门(无协议门——变更页旧源无此查)。
    if (!(await azaaAab00aGates(st.azab.form, st.azab.sel && st.azab.sel.aab001))) return;
    try {
      const r = await api.interaction("REQ-azab_cont-ab01Store-save",
        { rows: [Object.assign({}, st.azab.sel, st.azab.form)], aae011: api.store.oper.aae011 });
      ElMessage.success("变更已保存 (azabService.update→PRC_单位基本信息变更)");
      loadAzab();
    } catch (e) { ElMessage.error("保存失败: " + e.message); }
  }
  async function loadAzad(page, size) {
    st.azad.busy = true; st.azad.page = page || 1;
    st.azad.pageSize = size || st.azad.pageSize || 10;
    try {
      // 299 池② I067 P4: 旧 doQuery 硬拼 parentid<>'$$$$$$$'(azad_cont.js doQuery 实文:
      // createCondition("root_1_1","parentid<>'$$$$$$$')")→__fx 绑参组(根单位行不显示=旧同款)
      const r = await iquery("REQ-azad_cont-ab01Store-Query",
        Object.assign({ store: "ab01Store_QueryList", page: String(st.azad.page), pageSize: String(st.azad.pageSize),
          __fx: JSON.stringify([{ c: "parentid", o: "ne", v: "$$$$$$$" }]) }, st.azad.q));
      st.azad.rows = r.rows || []; st.azad.total = r.totalCount || 0;
    } catch (e) { ElMessage.error(e.message); }
    st.azad.busy = false;
  }
  // ═══ 单345 波A T3 I067 P3 azad 三副腿＋detail 弹窗整域(旧 azad_cont.js 亲读实录
  // work/ddcp345/345_kanA_waveA.log【7】·azad_dialog_detail.jsp/js【8】) ═══
  // tabButtonEvent :72-115 verbatim 门形: indexs.length!=1→MessageBox.alert title「提示信息」
  // message「请先选择一条基本信息！」+selectChild(tab1) 强回; tab2→ab06Store setCondition
  // "aab001 = X"+同码 REQ-azad_cont-ab01Store-Query→grid_2; tab3→ab07Store→grid_3。
  // 旧 jsp tab title verbatim: tab1 结果列表/tab2 变更历史/tab3 联系人列表(:161/:196/:212);
  // grid_2 7 列(aae035/aae0b2 fixed+aae0b3/aae0b4/aae019/aae020/aae036·:196-:211)/
  // grid_3 12 列(aab071/aab078 fixed+aac003/aab072-77/aae019/aae020/aae036·:212-:233)。
  // 信封打印腿=LODOP 基建缺位腿内拆挂(335 P5 先例形·tip 挂账); 附件腿=SYS_FILE 基建缺位
  // (I065 P4 挂账批·344 裁③)维持 disabled。
  const AZAD_AB06_COLS = [["aae035", "变更日期"], ["aae0b2", "变更字段注释"], ["aae0b3", "变更前内容"],
    ["aae0b4", "变更后内容"], ["aae019", "经办人"], ["aae020", "经办机构"], ["aae036", "经办日期"]];
  const AZAD_AB07_COLS = [["aab071", "联系人类别"], ["aab078", "是否默认联系人"], ["aac003", "联系人姓名"],
    ["aab072", "手机号"], ["aab073", "固定电话"], ["aab074", "邮箱"], ["aab075", "传真"], ["aab076", "qq"],
    ["aab077", "微信号"], ["aae019", "经办人"], ["aae020", "经办机构"], ["aae036", "经办日期"]];
  function azadSel(row) { st.azad.sel = row; } // 单选=旧 indexs.length==1 同义(highlight-current-row)
  // 门形=azbaGate 同款(345 ui run2 定谳: tab-change 内同步 reset 模型不生效=watcher 零净变更
  // ·beforeLeave return false 拦截=旧 selectChild(tab1) 强回同末态)
  function azadGate(name) {
    if (name !== "1" && (!st.azad.sel || !st.azad.sel.aab001)) {
      ElMessage.warning("请先选择一条基本信息！"); // 旧 MessageBox.alert verbatim(EP warning 承载形变)
      return false;
    }
    return true;
  }
  function azadTab(name) {
    if (name === "2") azadLoadAb06(); else if (name === "3") azadLoadAb07();
  }
  function azadLoadAb06() {
    st.azad.ab06 = [];
    iquery("REQ-azad_cont-ab01Store-Query", { store: "ab06Store", aab001: st.azad.sel.aab001, pageSize: 200 })
      .then(r => { st.azad.ab06 = r.rows || []; }).catch(e => ElMessage.error(e.message));
  }
  function azadLoadAb07() {
    st.azad.ab07 = [];
    iquery("REQ-azad_cont-ab01Store-Query", { store: "ab07Store", aab001: st.azad.sel.aab001, pageSize: 200 })
      .then(r => { st.azad.ab07 = r.rows || []; }).catch(e => ElMessage.error(e.message));
  }
  // detail 弹窗(旧 azad_dialog_detail.jsp 275 行 form binding ab01Store_detail 自动渲染 66 字段
  // +azad_dialog_detail.js【8】: setCondition aab001=X→REQ-azad_dialog_detail-ab01Store_detail-
  // Query→bind root_1_1+doClose): 旧主页面零打开点(grep azad_dialog_detail az/a/d 全域仅弹窗
  // 自身两文件命中=旧运行态不可达死弹窗实锚)→新侧建面+显式入口「详细」键=有意差异申报(建面
  // 激活形·候追认); 66 字段自动表单→AB01 主档列 descriptions 只读=承载形变申报。
  // 门文案=doFile :66「请先选择单位基本信息!」verbatim 复用(半角叹号·同类单选门文案)。
  const AZAD_DET_COLS = [["aab004", "单位名称"], ["aab00a", "单位编号"], ["aab998", "统一社会信用代码"],
    ["aab003", "组织机构代码"], ["aab301", "所在地区划"], ["aab019", "单位性质"], ["aab020", "经济类型"],
    ["aab048", "经营方式"], ["aab054", "产业类别"], ["aab022", "行业代码"], ["aae007", "邮政编码"],
    ["aae004", "单位联系人"], ["aae005", "联系电话"], ["aae006", "地址"], ["aab007", "工商登记执照号码"],
    ["aab010", "工商执照起始日期"], ["aab013", "法定代表人"], ["aab014", "法定代表人身份证号"],
    ["aab021", "隶属关系"], ["aab052", "主营范围"], ["aab053", "兼营范围"], ["aab023", "主管部门"],
    ["aab049", "注册资金(万元)"], ["isvalid", "是否有效"], ["parentid", "父节点id"]];
  async function azadDetOpen() {
    if (!st.azad.sel || !st.azad.sel.aab001) { ElMessage.warning("请先选择单位基本信息!"); return; }
    st.azad.det.open = true; st.azad.det.row = st.azad.sel;
    try {
      const r = await iquery("REQ-azad_dialog_detail-ab01Store_detail-Query",
        { store: "ab01Store_detail", aab001: st.azad.sel.aab001 });
      if ((r.rows || []).length) st.azad.det.row = r.rows[0];
    } catch (e) { /* 保原行(openDet 同形) */ }
  }

  // ── 协议族 tdaa ──
  const TB90COLS = ["atb903", "atb904", "atb905", "atb906", "atb907", "atb90a", "atb90r", "atb909", "atb90y"];
  async function loadTdaa(page, size) {
    st.tdaa.busy = true; st.tdaa.page = page || 1;
    st.tdaa.pageSize = size || st.tdaa.pageSize || 10;
    try {
      // 299 池② I081 P3: 旧 page_init :35-36 qs_1 硬拼「atb90r = '1' and atb90t='1' and
      // atb90p <> '0'」(暂存协议域=picker 可选集)→工作台网格面 __fx 绑参(形态改铸如实注记:
      // 旧面无主网格, picker 语义落网格=旧面只见暂存行的语义保持)
      const r = await iquery("REQ-tdaa_cont-tb90Store-Q", { store: "tb90Store", bae_void: "0", page: String(st.tdaa.page), pageSize: String(st.tdaa.pageSize),
        __fx: JSON.stringify([{ c: "atb90r", o: "eq", v: "1" }, { c: "atb90t", o: "eq", v: "1" }, { c: "atb90p", o: "ne", v: "0" }]) }); // bae_void=339 ghost 隐藏面(状态域 r=1+t=1 虽天然不含 void 行·双重保险)
      st.tdaa.rows = r.rows || []; st.tdaa.total = r.totalCount || 0;
    } catch (e) { ElMessage.error(e.message); }
    st.tdaa.busy = false;
  }
  // 299 池② I081 P4: qsSelect 四分支状态守卫(旧 tdaa_cont.js :56-96 实文逐字)——
  // '1'/'暂存' 之外的行按四文案拦截不载表单(与 P3 过滤互补: 过滤防漏选, 守卫防误选)
  const TDAA_GUARDS = [
    { m: r => r.atb90r == "2" || r.atb90r == "提交审核",
      t: "该单位派遣协议信息已经提交待审核，不能进行修改。" },
    { m: r => (r.atb90r == "3" || r.atb90r == "审核通过（生效）") && r.atb90p == "0",
      t: "该单位派遣协议续签提交审核中，不能进行修改。" },
    { m: r => r.atb90r == "3" || r.atb90r == "审核通过（生效）",
      t: "该单位派遣协议信息已经审核通过，不能进行修改，如需修改请到协议信息变更模块操作。" },
    { m: r => r.atb90r == "4" || r.atb90r == "审核不通过（打回）",
      t: "该单位派遣协议信息已被打回，请到审核信息处理模块操作。" },
  ];
  function pickTdaa(row) {
    const gd = TDAA_GUARDS.find(g => g.m(row));
    if (gd) { ElMessage.error(gd.t); return; }
    st.tdaa.sel = row; st.tdaa.form = {};
    TB90COLS.forEach(c => { st.tdaa.form[c] = row[c] != null ? String(row[c]) : ""; });
  }
  function newTdaa() { st.tdaa.sel = null; st.tdaa.form = {}; TB90COLS.forEach(c => { st.tdaa.form[c] = ""; }); }
  async function tdaaSave(kind) {
    const tb90 = Object.assign({}, st.tdaa.sel || {}, st.tdaa.form);
    const tb91 = { atb911: st.tdaa.au.atb911, atb912: st.tdaa.au.atb912, atb913: st.tdaa.au.atb913,
                   aae036: api.nowLocal(),  // aae036=旧 TB91 addRow 必带字段(253 W2 同族补)
                   ...api.operBae() };
    try {
      const r = kind === "save"
        ? await api.interaction("REQ-tdaa_cont-Save", { tb90, tb91, aae011: api.store.oper.aae011 })
        : await api.interaction("REQ-tdaa_cont-Commit", { tb90, tb91, aae011: api.store.oper.aae011 });
      ElMessage.success(kind === "save" ? "已暂存 (doSave)" : "已提交到审核 (doCommit)");
      loadTdaa();
    } catch (e) { ElMessage.error("失败: " + e.message); }
  }
  async function loadTb93() {
    st.tdaa.tb93.open = true; st.tdaa.tb93.busy = true;
    try {
      const r = await iquery("REQ-tdaa_dialog_tb93-tb93Store-query", { store: "tb93Store" });
      st.tdaa.tb93.rows = r.rows || [];
    } catch (e) { st.tdaa.tb93.rows = []; }
    st.tdaa.tb93.busy = false;
  }
  function pickTb93(row) {
    st.tdaa.tb93.sel = row; st.tdaa.tb93.form = {};
    ["atb931", "atb900", "bbb002", "atb932", "atb933"].forEach(c => {
      st.tdaa.tb93.form[c] = row[c] != null ? String(row[c]) : ""; });
  }
  async function saveTb93() {
    try {
      await api.interaction("REQ-tdaa_dialog_tb93-tb93Store-save",
        { rows: [Object.assign({}, st.tdaa.tb93.sel, st.tdaa.tb93.form)], aae011: api.store.oper.aae011 });
      ElMessage.success("结算单元已保存");
      loadTb93();
    } catch (e) { ElMessage.error("保存失败: " + e.message); }
  }
  async function syncTb93() {
    const row = st.tdaa.tb93.sel;
    if (!row || !st.tdaa.tb93.form.atb931) return ElMessage.warning("选行并填新名");
    try {
      await api.proc("PKG_SYNCHR_UPDATE.PRC_变更结算单元名称",
        { prm_atb930: String(row.atb930), prm_atb931: st.tdaa.tb93.form.atb931 });
      ElMessage.success("三表同步改名完成 (tb93/tc93/tc90)");
      loadTb93();
    } catch (e) { ElMessage.error("同步失败: " + e.message); }
  }

  // ── 协议族 tdab ──
  async function loadTdab(page, size) {
    st.tdab.busy = true; st.tdab.page = page || 1;
    st.tdab.pageSize = size || st.tdab.pageSize || 10;
    try {
      // 桥单 155/T5（旧 tdab_cont.js doQuery :25 硬过滤 verbatim）：
      // atb90p='1' and atb90r='3' 行集预置（152 号 dstatus 先例, 可清件复跑 925 面）
      const r = await iquery("REQ-tdab_cont-tb90Store-Q", Object.assign({
        store: "v_ab01_tb90Store_1", page: String(st.tdab.page), pageSize: String(st.tdab.pageSize),
        atb90p: "1", atb90r: "3" }, st.tdab.q || {}));
      st.tdab.rows = r.rows || []; st.tdab.total = r.totalCount || 0;
    } catch (e) { ElMessage.error(e.message); }
    st.tdab.busy = false;
  }
  // 253 W2 实弹真发现第10根修: 旧 tdab_dialog_xq.js doQuery :321-339 new 行构造= addRow
  // 空行(9 预置字段)+copyByArray 34 字段白名单(:334-339 verbatim, 不含 atb900/atb903/atb910/
  // atb90p)——主键留空由后端 continueAgreement persist 发号(TdaProtocolCases.kt :151 null 分支)。
  // 前缺陷 Object.assign(base 全行) 继承 atb900→后端 merge 覆盖旧协议行自身(:148 置 '0' 被
  // 回冲)+零新行+TB93 迁移零行=整链 noop 而前端报成功(探针 TDAB_xq_continue 逮住)。
  const XQ_COPY = ["aab001","aab004","atb904","atb908","atb909","atb90a","atb90b","atb90c",
    "atb90d","atb90e","atb90f","atb90g","atb90h","atb90i","atb90j","aab301","aaa021",
    "atb90k","atb90l","atb90m","atb90n","atb90o","atb90s","atb90y","atb90z","aab00a",
    "atb90aa","atb90ab","atb90ac","atb90ad","aab311","aaa121","aab321","aaa221"];
  async function openXq(row) {
    st.tdab.xq.open = true; st.tdab.xq.row = row; st.tdab.xq.form = {};
    try {
      const r = await iquery("REQ-tdab_dialog_xq-tb90Store-Q", { store: "tb90Store_xq", atb900: row.atb900 });
      const old = (r.rows || [])[0] || {};
      // 旧 doQuery :302-307 ab01Store 载入腿(tb91 提交腿 aab00e/aab004 出处 :375-376)
      let ab01 = {};
      try {
        const ra = await iquery("REQ-tdab_dialog_xq-tb90Store-Q", { store: "ab01Store", aab001: row.aab001 });
        ab01 = (ra.rows || [])[0] || {};
      } catch (e2) { /* 单位信息腿失败不阻塞弹窗(独立 store) */ }
      // 旧 :313-332 addRow 预置 verbatim: atb906=上次协议终止日(atb907)+1 天可修改(:316-320)
      const atb907 = old.atb907;
      const atb906 = atb907
        ? new Date(new Date(atb907).getTime() + 86400000).toISOString().slice(0, 10)
        : api.nowLocal();
      const nw = { atb90p: "1", aae100: "0", atb905: api.nowLocal(), atb906,
        atb90t: "2", atb90r: "1", aae019: api.store.oper.aae019, aae020: api.store.oper.aae020,
        aae036: api.nowLocal() };
      for (const k of XQ_COPY) if (old[k] !== undefined && old[k] !== null) nw[k] = old[k];
      st.tdab.xq.base = nw; st.tdab.xq.ab01 = ab01;
    } catch (e) { st.tdab.xq.base = {}; }
  }
  async function tdbContinue() {
    const row = st.tdab.xq.row;
    // 271 修复批#2②''(#16 ⑧'): atb90y/atb90aa 联动件——旧 tb90Store_xq.ds.js atb90y
    // nullable=false label「是否代发工资」(:428-430)/atb90aa label「代发情况」(:460-462)+
    // tdbb dialog doChangeAtb90y :202-214: atb90y=='1'→atb90aa setRequired(true)+启用;
    // else→setValue(null)+setDisabled(true)+setRequired(false)。xq 面校验层=ds.js
    // isModifiedAndValidate 文案「[label]校验未通过」。模板联动禁用同语义(见 dialog)。
    const f = Object.assign({}, st.tdab.xq.base, st.tdab.xq.form);
    if (f.atb90y == null || String(f.atb90y).trim() === "")
      return ElMessage.error("[是否代发工资]校验未通过");
    if (String(f.atb90y) === "1" && (f.atb90aa == null || String(f.atb90aa).trim() === ""))
      return ElMessage.error("[代发情况]校验未通过");
    try {
      const b = st.tdab.xq.ab01 || {};
      const r = await api.interaction("REQ-tdab_dialog_xq-tb90Store-Update",
        { new: Object.assign({}, st.tdab.xq.base, st.tdab.xq.form),
          tmp: row,
          // tb91 行=旧 :352-359 addRow(atb911='12' atb912='2' aae019/020 aae036 atb913 文案
          // :350 aab004+于+atb905+续签派遣协议，请审核)+doConfirm :375-376 aab00e/aab004
          tb91: { atb911: "12", atb912: "2",
                  atb913: (b.aab004 && st.tdab.xq.base.atb905)
                    ? `${b.aab004}于${String(st.tdab.xq.base.atb905).slice(0,10)}续签派遣协议，请审核` : "",
                  aab00e: b.aab00e, aab004: b.aab004, aae036: api.nowLocal(),
                  ...api.operBae() },
          atb90w: st.tdab.xq.form.atb90w });
      ElMessage.success("续签已提交 (doContinue)");
      st.tdab.xq.open = false; loadTdab();
    } catch (e) { ElMessage.error("失败: " + e.message); }
  }
  async function openZz(row) {
    // 271 修复批#2②: zz HQL 门(旧 tdab_cont.js doCancel :72-86 实文)——
    // "select count(*) from TC90 tc90,TB93 tb93 where tc90.atb930=tb93.atb930 and
    //  tc90.atb90r = '3' and tb93.atb900 = X"; count!=0 拦(文案 :77 逐字)。
    // 新端零服务改动等价两步: tb93 by atb900 收 atb930 集 → tc90Store atb930__in+atb90r='3'
    // totalCount(QueryExecutor __in 同语义通道, audit.js atb911__in 先例)。
    try {
      const r93 = await iquery("REQ-tdaa_dialog_tb93-tb93Store-query",
        { store: "tb93Store", atb900: String(row.atb900), page: "1", pageSize: "500" });
      const units = (r93.rows || []).map(x => String(x.atb930)).filter(Boolean);
      if (units.length) {
        const r90 = await iquery("REQ-tdca_cont-tc90Store-Q",
          { store: "tc90Store", atb930__in: units.join(","), atb90r: "3",
            page: "1", pageSize: "1" });
        if ((r90.totalCount || 0) > 0) {
          ElMessage.error("该单位派遣协议下存在有效的派遣员工信息，不能进行终/中止操作，请先将所有有效的派遣员工调转单位后再进行终/中止操作。");
          return;
        }
      }
    } catch (e) { ElMessage.error("有效性检查失败: " + e.message); return; }
    // 旧 :86-93 过门后 MessageBox.confirm 确认框(实文逐字)。
    try { await ElMessageBox.confirm("是否确定终/中止该单位的派遣协议信息。", "提示信息", { type: "warning" }); }
    catch (e) { return; }
    // 桥单 155/T1 载入腿（旧 tdab_dialog_zz.js doQuery :43-49 亲读）：载入即置
    // atb90u=当前时间/atb90r='2'/bae 五要素(bae011/017/022/019/020)/bae036；atb913
    // 文案（旧 :19-25 doChangeAtb913）随 atb90u 联动拼好。
    st.tdab.zz.open = true; st.tdab.zz.row = row;
    st.tdab.zz.form = Object.assign({}, st.tdab.zz.form, {
      atb90u: api.nowLocal(), atb90v: "", atb90r: "2",
      ...api.operBae(),
    });
    const aab004 = row.aab004 || "";
    st.tdab.zz.form.atb913 = (aab004 && st.tdab.zz.form.atb90u)
      ? `${aab004}于${st.tdab.zz.form.atb90u}终/中止派遣协议，请审核` : "";
  }
  async function tdbTerminate() {
    // 桥单 155/T1 提交腿（旧 zz.js doConfirm :68-84 复刻，服务端单事务等价两段双存）：
    // TB91 addRow(atb911='14',atb912='2',aae019/020,aae036)（:52-58）+atb913 文案（:16-22）
    // +atb90p='0'（:72）+atb90r='2'（载入腿 :44）；终态 atb91z=atb900+TB90.atb910=atb910。
    // 直落 atb90r='4' 的旧缺陷已废（154 验收 T1）。
    const row = st.tdab.zz.row;
    // 271 修复批#2②': atb90v(终/中止解除原因)必录——旧 tb90Store_zz.ds.js atb90v
    // nullable=false + zz doConfirm isModifiedAndValidate([form_1,form_2])(Util.js :567
    // label 拼「[...]校验未通过」)→「[终/中止解除原因]校验未通过」。atb90u 同 false 但
    // openZz 载入即自动置当前时间(旧同款), 不复拦。服务级不加严=API 裸调仍放行。
    if (st.tdab.zz.form.atb90v == null || String(st.tdab.zz.form.atb90v).trim() === "") {
      return ElMessage.error(`[${WB.zh("atb90v")}]校验未通过`);
    }
    try {
      const r = await api.interaction("REQ-tdab_dialog_zz-tb90Store-Save",
        { tb90: Object.assign({}, row, st.tdab.zz.form),
          tb91: { atb911: "14", atb912: "2", atb913: st.tdab.zz.form.atb913,
                  aae036: api.nowLocal(), ...api.operBae() },  // aae036=旧 zz.js addRow 必带(253 补)
          aae011: api.store.oper.aae011 });
      ElMessage.success(`终/中止已提交到审核 (流水号 ${r.terminated ? r.terminated.atb910 : "?"})`);
      st.tdab.zz.open = false; loadTdab();
    } catch (e) { ElMessage.error("失败: " + e.message); }
  }
  async function openDet(row) {
    st.tdab.det.open = true; st.tdab.det.row = row;
    try {
      const r = await iquery("REQ-tdab_dialog_detail-tb90Store-Q", { store: "tb90Store_detail", atb900: row.atb900 });
      st.tdab.det.row = (r.rows || [])[0] || row;
    } catch (e) { /* 保原行 */ }
  }

  // ═══ 单313 池④波4 弹窗域族四页签弹窗腿(旧源亲读 work/ddcp313/313_kanA_dialog_family.md) ═══
  // 旧 DialogUtil 弹窗→el-dialog 承载形变; 行内通道(既有 newG/saveG·305 交付态)维持并行=旧端
  // 行内支无门+弹窗支有门双通道同构(旧端门挂点=弹窗通道·tdgc/tdgh 行内支直存同款)。
  // 门链=服务端等价重建 /wb/{page}-dialog-gate(HQL checkIsHave 直拼不搬·循 /wb/tddb-confirm-gate
  // 先例族); 保存=registry M 码 interaction update(303 扁平信封形制)。
  // tdgc 弹窗键旧端 js 动态 display:none(tdgc_cont.js :30-:32)+aa95 aaa952 现库零 NULL 行(psql
  // 实拍 2026-12-10)=弹窗新增支生产零运行证据→A55 可见可用重建面如实申报; 新增支行带 aaa952=
  // 实例段值(修复面: 旧 dialog addRow 缺 aaa952→行落 NULL 即被分段网格 fixed aaa952 过滤丢失·
  // I032「双重覆盖 bug 不搬=修复面」判例同族)。
  // 必录形制=unieap isModifiedAndValidate→「[label]校验未通过」(271 判例形·label=各弹窗
  // ds.js metaData 实文 verbatim·铁律 10)。
  function dlgReqMiss(reqs, form) {
    for (const c of Object.keys(reqs)) {
      const v = form[c];
      if (v == null || String(v).trim() === "") return "[" + reqs[c] + "]校验未通过";
    }
    return null;
  }
  async function regionOpts(dlg, prefix) { // 旧 lemis_tree_region1 数据源(TreeConfig.xml :66-:84
    // V_AA12 isvalid='true' id/label LIKE %kw% ORDER BY pxh pagenum=30→/wb/region-options 同构;
    // tdgc 全国根 000000000000 无 prefix·tdgb 省根 220000000000→prefix=22 同构)
    try {
      const u = new URLSearchParams({ kw: dlg.kw || "" });
      if (prefix) u.set("prefix", prefix);
      dlg.regions = await api.wb("/region-options?" + u.toString());
    } catch (e) { dlg.regions = []; }
  }
  function regionPick(dlg, id) { // tree 选中同构: aaa100=码 aaa101=名(TreeConfig label 同源)
    const hit = (dlg.regions || []).find(r => r.id === id);
    dlg.form.aaa100 = id || "";
    dlg.form.aaa101 = hit ? hit.label : "";
  }
  const GG_TEXT = { "1": "社保缴费区间", "2": "省公积金缴费区间", "3": "省医保缴费区间",
    "4": "市公积金缴费区间", "5": "市医保缴费区间", "6": "省工伤缴费区间", "7": "市工伤缴费区间" }; // aa10 AAA941…AAA981 codelist 实文(psql 2026-12-10)
  const GG_TITLES = { "1": "新增社保缴费基数区间", "2": "新增省公积金缴费基数区间",
    "3": "新增省医保缴费区间", "4": "新增市公积金缴费基数区间", "5": "新增市医保缴费基数区间",
    "6": "新增省工伤缴费基数区间", "7": "新增市工伤缴费基数区间" }; // 旧 tdgg_cont.js doAdd1-7 title verbatim

  function opts(cat) { // 码表下拉选项(tdla.js opts 同法)
    return (st.cds[cat] || []).map(it => { const i = it.indexOf("-");
      return { v: it.slice(0, i), zh: it.slice(i + 1) }; });
  }
  // ── I016 tdgb 社保参数弹窗(旧 tdgb_dialog_addmodify.js 150 行) ──
  const GB_REQ = { aaa941: "参数项目", aaa100: "属地", aaa101: "属地", aaa946: "有效开始时间始", aaa947: "有效时间止" }; // aa94Store_form.ds.js nullable=false verbatim
  async function gbDlgOpen(kind, row) {
    const d = st.gbd; d.flag = kind; d.form = {}; d.req = {}; d.kw = "";
    const u = api.store.oper || {};
    if (kind === "M") {
      if (!row) { ElMessage.error("请选择一条社保参数信息！"); return; } // 旧 doMod 文案
      d.aaa940 = row.aaa940;
      const r = await iquery("REQ-tdgb_dialog_addmodify-aa94Store-Q",
        { store: "aa94Store_form", aaa940: String(row.aaa940) }); // 旧 :24 setCondition aaa940=N
      const g = (r.rows || [])[0];
      if (!g) { ElMessage.error("行不存在"); return; }
      ["aaa941", "aaa100", "aaa101", "aaa942", "aaa943", "aaa944", "aaa945", "aaa946", "aaa947"]
        .forEach(c => d.form[c] = g[c] != null ? String(g[c]) : "");
      gbXmChange(); // 旧 :27 bind 后 xmChange() 回显联动刷新(对侧字段清值=旧同款)
    } else {
      d.aaa940 = null;
      d.form = { aae019: u.aae019 || "", aae020: u.aae020 || "", aae036: api.nowLocal() }; // 旧 resetForm addRow 预填
    }
    regionOpts(d, "22"); // 旧 tree lemis_tree_region1_220000000000 省根
    d.open = true;
  }
  function gbXmChange() { // 旧 xmChange :79-:97: aaa941=='11'(个人大病) 切两组字段
    const d = st.gbd;
    if (d.form.aaa941 === "11") {
      d.req = Object.assign({}, GB_REQ, { aaa944: "大病年缴费额", aaa945: "大病月缴费额" }); // 944/945 required+enabled
      d.form.aaa942 = null; d.form.aaa943 = null; // 942/943 清值+disabled
    } else {
      d.req = Object.assign({}, GB_REQ, { aaa942: "比例（%）", aaa943: "可否补结" }); // else 反转
      d.form.aaa944 = null; d.form.aaa945 = null; // 944/945 清值+disabled
    }
  }
  async function gbDlgSave() {
    const d = st.gbd;
    const miss = dlgReqMiss(d.req, d.form); if (miss) return ElMessage.error(miss);
    d.busy = true;
    try {
      const q = new URLSearchParams({ aaa941: d.form.aaa941 || "", aaa100: d.form.aaa100 || "",
        aaa946: d.form.aaa946 || "", aaa947: d.form.aaa947 || "" });
      if (d.aaa940 != null) q.set("aaa940", String(d.aaa940)); // 修改支排自身(旧 hql 尾句 and aaa940<>N)
      const g = await api.wb("/tdgb-dialog-gate?" + q.toString());
      if (g.hit) { // 旧 :80 文案 verbatim(aaa101 行值+AAA941 码名 getAa10 等价=端点 aaa941Name)
        ElMessage.error("【" + (d.form.aaa101 || "") + "】的【" + (g.aaa941Name || "") + "】缴费比例设置时间有交叉，不能重复！");
        d.busy = false; return;
      }
      await api.interaction("REQ-tdgb_dialog_addmodify-aa94Store-Save",
        { store: "aa94Store_form", aae011: api.store.oper.aae011,
          rows: [Object.assign({}, d.aaa940 != null ? { aaa940: d.aaa940, __state: "modified" } : { __state: "new" }, d.form)] });
      ElMessage.success("保存成功。"); // 旧 :117 verbatim·不关弹窗(旧形)
      loadG("tdgb");
    } catch (e) { ElMessage.error(e.message); }
    d.busy = false;
  }

  // ── I017 tdgc 报减异动期弹窗(旧 tdgc_dialog_addmodify.js 85 行+cont doAdd/doMod) ──
  async function gcDlgOpen(kind, row) {
    const d = st.gcd; d.flag = kind; d.form = {}; d.kw = "";
    const u = api.store.oper || {};
    if (kind === "M") {
      if (!row) { ElMessage.error("请选择一条社保报减异动期信息！"); return; } // 旧 doMod 文案
      d.aaa950 = row.aaa950; d.seg = row.aaa952 != null ? String(row.aaa952) : "1";
      const r = await iquery("REQ-tdgc_dialog_addmodify-aa95Store-Q",
        { store: "aa95Store_form", aaa950: String(row.aaa950) }); // 旧 :19 setCondition aaa950='X'
      const g = (r.rows || [])[0];
      if (!g) { ElMessage.error("行不存在"); return; }
      ["aaa100", "aaa101", "aaa951", "aaa952"].forEach(c => d.form[c] = g[c] != null ? String(g[c]) : "");
    } else {
      d.aaa950 = null; d.seg = row && row.aaa952 != null ? String(row.aaa952) : "1";
      d.form = { aaa952: d.seg, aae019: u.aae019 || "", aae020: u.aae020 || "", aae036: api.nowLocal() };
      // aaa952 带段值=修复面(见上注·旧 addRow 缺=行落 NULL 丢失)
    }
    regionOpts(d, null); // 旧 tree lemis_tree_region1_000000000000 全国根
    d.open = true;
  }
  async function gcDlgSave() {
    const d = st.gcd;
    const miss = dlgReqMiss({ aaa951: "异动截止日" }, d.form); // aa95Store_form.ds.js nullable=false(主键外唯一)
    if (miss) return ElMessage.error(miss);
    d.busy = true;
    try {
      const q = new URLSearchParams({ aaa100: d.form.aaa100 || "" });
      if (d.aaa950 != null) q.set("aaa950", String(d.aaa950)); // 修改支排自身(旧 hql aaa950<>N)
      const g = await api.wb("/tdgc-dialog-gate?" + q.toString());
      if (g.hit) { // 旧 :37 文案 verbatim
        ElMessage.error("已经存在【" + (d.form.aaa101 || "") + "】的异动期设置信息，不能重复登记！");
        d.busy = false; return;
      }
      await api.interaction("REQ-tdgc_dialog_addmodify-aa95Store-Save",
        { store: "aa95Store_form", aae011: api.store.oper.aae011,
          rows: [Object.assign({}, d.aaa950 != null ? { aaa950: d.aaa950, __state: "modified" } : { __state: "new" }, d.form)] });
      d.open = false; // 旧 setReturn("1")+close
      ElMessageBox.alert(d.flag === "M" ? "修改成功" : "新增成功", "提示信息"); // 旧 cont onComplete :104/:140 verbatim(无叹号)
      loadG("tdgc");
    } catch (e) { ElMessage.error(e.message); }
    d.busy = false;
  }

  // ── I018 tdgg 平均工资基数弹窗(旧 tdgg_dialog_addmod.js 190 行+cont doAdd1-7/doModify) ──
  // 死面不搬如实记: 旧 page_init :9-:13 doChange/doCheckAaa983/doCheckAaa984 三 connect 全注释死
  // =「【最低比例】不能大于【最高比例】!」「【最高比例】不能小于【最低比例】!」两门+aaa985/986
  // 自动折算全死(函数体在无挂线·tddf 判例同形); 活门仅交叉门+doCheck1(985_1/986_1 即 aaa985/
  // aaa986 列别名实例·fls_2 公积金族写入同列)。
  async function ggDlgOpen(kind, cat, row) {
    const d = st.ggd; d.form = {}; d.req = {};
    const u = api.store.oper || {};
    const isSb = c => c === "1" || c === "3" || c === "5"; // 社保族(1/3/5)显示 fls_1·公积金族(2/4/6/7)显示 fls_2
    if (kind === "M") {
      if (!row) { ElMessage.error("无可操作数据!"); return; } // 旧 doModify 文案
      d.id = row.id; d.aaa981 = row.aaa981 != null ? String(row.aaa981) : "";
      d.title = "缴费基数区间维护"; // 旧 doModify title
      const r = await iquery("REQ-tdgg_dialog_addmod-query", { store: "aa98Store", id: String(row.id) }); // 旧 :129 setCondition id=N
      const g = (r.rows || [])[0] || {};
      ["aaa981", "aaa982", "aaa983", "aaa984", "aaa985", "aaa986", "aaa987", "aaa988"]
        .forEach(c => d.form[c] = g[c] != null ? String(g[c]) : "");
      // 旧 initPage 修改支 setRequired 面 verbatim(987/988 修改支不设=微差异如实申报):
      d.req = isSb(d.form.aaa981) ? { aaa982: "社会平均工资", aaa983: "最低比例（%）", aaa985: "最低缴费基数" }
                                  : { aaa985: "最低缴费基数", aaa986: "最高缴费基数" };
    } else {
      d.id = null; d.aaa981 = cat; d.title = GG_TITLES[cat] || "";
      d.form = { aaa981: cat, aae019: u.aae019 || "", aae020: u.aae020 || "", aae036: api.nowLocal() }; // 旧 addRow 预填(aaa981=dialogData)
      // 旧 initPage 新增支 setRequired 面 verbatim:
      d.req = isSb(cat) ? { aaa982: "社会平均工资", aaa983: "最低比例（%）", aaa984: "最高比例（%）",
                          aaa985: "最低缴费基数", aaa986: "最高缴费基数", aaa987: "生效时间始", aaa988: "生效时间止" }
                        : { aaa985: "最低缴费基数", aaa986: "最高缴费基数", aaa987: "生效时间始", aaa988: "生效时间止" };
    }
    d.open = true;
  }
  function ggDoCheck1() { // 旧 doCheck1 :123-:136(985_1/986_1=aaa985/986 别名实例·fls_2 公积金族同列)
    const d = st.ggd; const a = d.form.aaa985; const b = d.form.aaa986;
    if (a != null && a !== "" && b != null && b !== "" && Number(a) - Number(b) > 0) {
      ElMessage.error("【最低缴费基数】不能大于【最高缴费基数】!"); // 旧 :131 verbatim
      d.form.aaa985 = null; d.form.aaa986 = null; // 旧 :132-:133 双清
    }
  }
  async function ggDlgSave() {
    const d = st.ggd;
    const miss = dlgReqMiss(d.req, d.form); if (miss) return ElMessage.error(miss);
    d.busy = true;
    try {
      const q = new URLSearchParams({ aaa981: d.form.aaa981 || "", aaa987: d.form.aaa987 || "", aaa988: d.form.aaa988 || "" });
      if (d.id != null) q.set("id", String(d.id)); // 修改支排自身(旧 hql and id<>N)
      const g = await api.wb("/tdgg-dialog-gate?" + q.toString());
      if (g.hit) { // 旧 :61 文案 verbatim(aaa981_text=类别文本 codelist·jsid_aaa981.getText 同源)
        ElMessage.error("【" + (GG_TEXT[d.form.aaa981] || d.form.aaa981 || "") + "】的参数设置时间有交叉！");
        d.busy = false; return;
      }
      await api.interaction("REQ-tdgg_dialog_addmod-update",
        { store: "aa98Store", aae011: api.store.oper.aae011,
          rows: [Object.assign({}, d.id != null ? { id: d.id, __state: "modified" } : { __state: "new" }, d.form)] });
      ElMessage.success("保存成功！"); // 旧 :66 verbatim·不关弹窗(旧形)
      loadG("tdgg");
    } catch (e) { ElMessage.error(e.message); }
    d.busy = false;
  }

  // ── I019 tdgh 最低工资弹窗(旧 tdgh_dialog.js·cont doAdd 无 dialogData=纯新增弹窗) ──
  function ghDlgOpen() {
    const u = api.store.oper || {};
    st.ghd.form = { aaa991: "1", aae019: u.aae019 || "", aae020: u.aae020 || "", aae036: api.nowLocal() }; // 旧 resetForm addRow verbatim(aaa991='1' 预填)
    st.ghd.open = true;
  }
  async function ghDlgSave() {
    const d = st.ghd;
    // aa99Store.ds.js nullable=false 三件(主键外): aaa992/aaa996/aaa997(label=ds 实文)
    const miss = dlgReqMiss({ aaa992: "最低工资", aaa996: "生效时间始", aaa997: "生效时间止" }, d.form);
    if (miss) return ElMessage.error(miss);
    d.busy = true;
    try {
      const g = await api.wb(`/tdgh-dialog-gate?aaa996=${encodeURIComponent(d.form.aaa996 || "")}&aaa997=${encodeURIComponent(d.form.aaa997 || "")}`);
      // 纯新增支无 aaa990(旧新增支无排自身+无 aaa991 维度限定=忠实)
      if (g.hit) { ElMessage.error("最低工资标准设置时间有交叉，不能重复！"); d.busy = false; return; } // 旧 :28 verbatim
      await api.interaction("REQ-0d95e101a46f4d09837f97622a7f406b",
        { store: "aa99Store", aae011: api.store.oper.aae011,
          rows: [Object.assign({ __state: "new" }, d.form)] });
      ElMessage.success("保存成功。"); // 旧 verbatim·不关弹窗(旧形)
      loadG("tdgh");
    } catch (e) { ElMessage.error(e.message); }
    d.busy = false;
  }

  // ── 协议族 tdac ──
  async function loadTdac(page, size) {
    st.tdac.busy = true; st.tdac.page = page || 1;
    st.tdac.pageSize = size || st.tdac.pageSize || 10;
    try {
      // 339 ghost 隐藏面: 协议管理列表补 bae_void=0(338 裁①挂账清偿·旧物理删=行不可见·probe337 D1 实锚面)
      const r = await iquery("REQ-tdac_cont-tb90Store-Q", { store: "tb90Store", bae_void: "0", page: String(st.tdac.page), pageSize: String(st.tdac.pageSize) });
      st.tdac.rows = r.rows || []; st.tdac.total = r.totalCount || 0;
    } catch (e) { ElMessage.error(e.message); }
    st.tdac.busy = false;
  }
  // TB92 变更行 13 原值列（旧 tdac_cont.js qsSelect :101 copyByArray verbatim）
  const TB92COPY = ["atb900", "atb904", "atb905", "atb906", "atb907", "atb90a", "atb90b",
    "atb90c", "aab004", "atb90y", "atb90z", "atb90aa", "atb90ab"];
  // 10 变更列 `_`（旧 qsSelect :104-209 填原值起步, 用户可改）
  const TB92CHG = ["aab004_", "atb90y_", "atb90aa_", "atb90ab_", "atb905_", "atb906_",
    "atb907_", "atb90a_", "atb90b_", "atb90z_"];
  function pickTdac(row) {
    st.tdac.sel = row; st.tdac.form = {};
    // 旧 qsSelect :100-129: 13 原值列拷入+10 变更列置原值起步
    TB92COPY.forEach(c => { st.tdac.form[c] = row[c] != null ? String(row[c]) : ""; });
    TB92CHG.forEach(c => { const src = c.slice(0, -1); st.tdac.form[c] = row[src] != null ? String(row[src]) : ""; });
  }
  async function tdacCommit() {
    // 桥单 155/T3（旧 tdac_cont.js doConfirm :341-365 复刻）：TB92 变更行+TB91('13','2')
    // +TB90 atb90r='2'（:349）三写一事务；终态 TB92.atb910=atb910（:360）/TB91.atb91z=atb920
    // （:361）服务端回填。atb913 缺文案登记（154 发现 7 之 3, 旧端 addRow 无 atb913 同款）。
    const row = st.tdac.sel;
    if (!row) return ElMessage.warning("先选协议行");
    try {
      const tb92 = {}; TB92COPY.forEach(c => { tb92[c] = row[c]; });
      TB92CHG.forEach(c => { tb92[c] = st.tdac.form[c] || null; });
      const r = await api.interaction("REQ-tdac_cont-tb92Store-Save",
        { tb92, tb90: { atb900: row.atb900, atb90r: "2" },
          tb91: { atb911: "13", atb912: "2", ...api.operBae() },
          aae011: api.store.oper.aae011 });
      ElMessage.success(`变更已提交到审核 (变更号 ${r.changeCommitted ? r.changeCommitted.atb920 : "?"})`);
      loadTdac();
    } catch (e) { ElMessage.error("失败: " + e.message); }
  }
  async function tdacQueryDlg() {
    st.tdac.qq.open = true; st.tdac.qq.busy = true;
    try {
      // 299 池② I083 P4: 旧 page_init :16 qs_1 预置过滤 verbatim「atb90r <> '5' and
      // atb90p <> '0' and aae100='1'」→查询弹窗 __fx 绑参(probe213d 936 全量恰证之缺补齐)
      const r = await iquery("REQ-tdac_dialog_query-tb90Store-Q",
        Object.assign({ store: "tb90Store_query", bae_void: "0", // 339 ghost 隐藏面(void 行 r=2 本可穿过三 fx 条件)
          __fx: JSON.stringify([{ c: "atb90r", o: "ne", v: "5" }, { c: "atb90p", o: "ne", v: "0" }, { c: "aae100", o: "eq", v: "1" }]) },
          st.tdac.qq.q));
      st.tdac.qq.rows = r.rows || [];
    } catch (e) { st.tdac.qq.rows = []; }
    st.tdac.qq.busy = false;
  }

  function onMountedAll() {
    Object.keys(st.cds).forEach(async c => { try { st.cds[c] = await api.codes(c); } catch (e) { /* 保底空表 */ } });
    const q = new URLSearchParams(location.search);
    const sub = q.get("sub");
    if (sub) { st.tab = sub; onTab(sub); } // 251 W2 实弹: 深链接须直载页签数据——el-tabs tab-change
    // 不随 v-model 编程式变更触发(probe: sub=tdgj/tdgb 均零请求零行, 手点页签才载), 原只设 tab
    // 不装载=空网格; query.js 12c2fb2 同课, approval.js 漏修补齐。sub 无效名时 onTab 各分支全不中=安全 no-op
    loadG("tdga");
  }
  const onTab = (name) => {
    if (GRIDS[name] && !st.grids[name][0].rows.length) loadG(name);
    else if (name === "azaa" && st.az.azaaOn && !st.az.rows.length) loadAz(); // 单359 门关=进页签零 GET(旧运行态 connect 全未挂零请求·work/ddcp357/357_legacy_page_probe.log)·复活随 azaaOn
    else if (name === "azab" && !st.azab.rows.length) loadAzab();
    else if (name === "azad" && !st.azad.rows.length) loadAzad();
    else if (name === "tdaa" && !st.tdaa.rows.length) loadTdaa();
    else if (name === "tdab" && !st.tdab.rows.length) loadTdab();
    else if (name === "tdac" && !st.tdac.rows.length) loadTdac();
  };

  const gridPane = (k) => {
    const cfg = GRIDS[k];
    const list = cfg.dual || [cfg.g];
    return list.map((g, i) => ({ g, cfg, k, gi: cfg.dual ? g : null, idx: i }));
  };

  WB.pages.approval = {
    template: `
    <div class="page">
      <el-tabs v-model="st.tab" @tab-change="onTab">
        <el-tab-pane v-for="(cfg, k) in GRIDS" :key="k" :name="k" :label="cfg.label">
          <div class="kv">{{ cfg.note }}</div>
          <div v-for="p in gridPane(k)" :key="p.idx" style="margin-bottom:14px">
            <h4>{{ p.g.t }}</h4>
            <el-table :data="st.grids[k][p.idx].rows" size="small" border :height="tH(340)" highlight-current-row
                      @current-change="r=>pickG(k, r, p.gi, p.idx)">
              <el-table-column v-for="c in p.g.cols" :key="c" :prop="c" :label="c" min-width="90"/>
            </el-table>
            <wb-pager :page="st.grids[k][p.idx].page" :page-size="st.grids[k][p.idx].pageSize" :total="st.grids[k][p.idx].total" @change="(p2, s2) => loadG(k, p2, s2, p.idx)"/>
            <el-form inline size="small" v-if="!cfg.readOnly" style="margin-top:6px" @submit.prevent>
              <el-form-item v-for="c in p.g.cols" :key="c" :label="c">
                <el-input v-model="st.grids[k][p.idx].form[c]" style="width:110px"/>
              </el-form-item>
              <wb-dsf-tip :menu="'人才派遣管理›参数管理›'+cfg.label" :page="cfg.page" :area="cfg.area" btn="查询"
                note="GET REQ-Q→QueryExecutor 等值+模糊(单301: like=包含/rlike=前缀)(10 行/页)">
                <el-button type="primary" :loading="st.grids[k][p.idx].busy" @click="loadG(k, null, null, p.idx)">查询</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip v-if="!cfg.noAdd" :menu="'人才派遣管理›参数管理›'+cfg.label" :page="cfg.page" :area="cfg.area" btn="新增"
                note="旧端新增键映射 Q(开夹具表单); 249 件1 修后主键留空保存=序列发号 insert(原空串提交 detached persist 必 500)">
                <el-button @click="newG(k, p.idx)">新增</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip :menu="'人才派遣管理›参数管理›'+cfg.label" :page="cfg.page" :area="cfg.area" btn="保存"
                :note="'REQ update 通道 rows 整行 ('+ (p.g.save||'') +')'">
                <el-button type="success" @click="saveG(k, p.idx)">保存</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip :menu="'人才派遣管理›参数管理›'+cfg.label" :page="cfg.page" :area="cfg.area" btn="删除"
                note="未接线: 审批.md 删除键无独立接口信号; 铁律=逻辑删除(作废标记), 二阶段按改造清单处理">
                <el-button disabled>删除</el-button>
              </wb-dsf-tip>
              <template v-if="k==='tdgb'">
                <wb-dsf-tip :menu="'人才派遣管理›参数管理›社保参数'" page="td/g/b tdgb_cont" area="查询列表" btn="新增"
                  note="旧 btn_add 弹窗腿(I016·DialogUtil dialogData{flag:'A'}→/wb/tdgb-dialog-gate 交叉门+REQ-tdgb_dialog_addmodify-aa94Store-Save)">
                  <el-button type="warning" @click="gbDlgOpen('A')">新增(弹窗)</el-button>
                </wb-dsf-tip>
                <wb-dsf-tip :menu="'人才派遣管理›参数管理›社保参数'" page="td/g/b tdgb_cont" area="查询列表" btn="修改"
                  note="旧 btn_mod 弹窗腿(I016·修改支 REQ-tdgb_dialog_addmodify-aa94Store-Q 回显+xmChange 联动)">
                  <el-button type="warning" :disabled="!gAt('tdgb', p.idx).sel" @click="gbDlgOpen('M', gAt('tdgb', p.idx).sel)">修改(弹窗)</el-button>
                </wb-dsf-tip>
              </template>
              <template v-if="k==='tdgc'">
                <wb-dsf-tip :menu="'人才派遣管理›参数管理›报减异动期'" page="td/g/c tdgc_cont" area="(页首)" btn="新增"
                  note="旧 btn_add 弹窗腿(I017·旧端 js 动态 display:none 隐藏 :30-:32+A95 aaa952 零 NULL 行=生产零运行证据→A55 可见可用重建; 弹窗支有门·行内支无门=旧门挂点)">
                  <el-button type="warning" @click="gcDlgOpen('A', st.grids.tdgc[p.idx].sel)">新增(弹窗)</el-button>
                </wb-dsf-tip>
                <wb-dsf-tip :menu="'人才派遣管理›参数管理›报减异动期'" page="td/g/c tdgc_cont" area="(页首)" btn="修改"
                  note="旧 btn_mod 弹窗腿(I017·修改支 REQ-tdgc_dialog_addmodify-aa95Store-Q 回显+重名门排自身)">
                  <el-button type="warning" :disabled="!st.grids.tdgc[p.idx].sel" @click="gcDlgOpen('M', st.grids.tdgc[p.idx].sel)">修改(弹窗)</el-button>
                </wb-dsf-tip>
              </template>
              <template v-if="k==='tdgg'">
                <wb-dsf-tip v-for="(lb, ci) in [['新增社保缴费基数','1'],['新增省公积金缴费基数','2'],['新增省医保缴费基数','3'],['新增市公积金缴费基数','4'],['新增市医保缴费基数','5'],['新增省工伤缴费基数','6'],['新增市工伤缴费基数','7']]" :key="ci"
                  :menu="'人才派遣管理›参数管理›平均工资基数'" page="td/g/g tdgg_cont" area="结果列表" :btn="lb[0]"
                  note="旧 jsid_add_1..7 弹窗腿(I018·dialogData{aaa981:ci} 同窗七 title+交叉门)">
                  <el-button type="warning" @click="ggDlgOpen('A', lb[1])">{{ lb[0] }}(弹窗)</el-button>
                </wb-dsf-tip>
                <wb-dsf-tip :menu="'人才派遣管理›参数管理›平均工资基数'" page="td/g/g tdgg_cont" area="结果列表" btn="修改"
                  note="旧 jsid_modify 弹窗腿(I018·修改支 REQ-tdgg_dialog_addmod-query 回显+交叉门排自身)">
                  <el-button type="warning" :disabled="!st.grids.tdgg[p.idx].sel" @click="ggDlgOpen('M', null, st.grids.tdgg[p.idx].sel)">修改(弹窗)</el-button>
                </wb-dsf-tip>
              </template>
              <template v-if="k==='tdgh'">
                <wb-dsf-tip :menu="'人才派遣管理›参数管理›最低工资'" page="td/g/h tdgh_cont" area="最低工资标准" btn="新增参数"
                  note="旧 id_add 弹窗腿(I019·无 dialogData 纯新增+交叉门 REQ-0d95e101 保存)">
                  <el-button type="warning" @click="ghDlgOpen()">新增参数(弹窗)</el-button>
                </wb-dsf-tip>
              </template>
            </el-form>
            <el-form inline size="small" v-else style="margin-top:6px">
              <wb-dsf-tip :menu="'人才派遣管理›参数管理›'+cfg.label" :page="cfg.page" :area="cfg.area" btn="查询"
                note="只读接线: GET REQ-Q→QueryExecutor">
                <el-button type="primary" :loading="st.grids[k][p.idx].busy" @click="loadG(k, null, null, p.idx)">查询</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip :menu="'人才派遣管理›参数管理›'+cfg.label" :page="cfg.page" :area="cfg.area" btn="导出列表"
                note="未接线: 无后端导出通道(报盘 POI 域另行评估)">
                <el-button disabled>导出列表</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip :menu="'人才派遣管理›参数管理›'+cfg.label" :page="cfg.page" :area="cfg.area" btn="个人编号导入更新"
                note="未接线: 旧端 tdgf_dialog_import 无注册码, 导入通道属 /import 域二阶段">
                <el-button disabled>个人编号导入更新</el-button>
              </wb-dsf-tip>
            </el-form>
          </div>
        </el-tab-pane>

        <el-tab-pane name="azaa" label="单位维护">
          <!-- 单359 门关(回执 358 候裁 2 终裁＝案 b·复刻锚旧运行态): azaaOn=false 面内活件默认
               不渲染＝旧 8091 运行态精确一致(page_init :12 init_tree throw→八 connect 全未挂·body 216
               空壳·work/ddcp357/357_legacy_page_probe.log 7/7)·〔单359 原申报语句保留: 347 批建面
               =树 createNode→平铺承载形变+新增腿+联系人弹窗——门关后休眠资产零删除〕·复活=azaaOn
               改 true 一处·数据面通道活维持(REQ-azaa_cont-ab01Store-query/Update/saveContact+
               /wb/azaa-next-aab00a registry 在册=probe347 API 层实弹维持) -->
          <template v-if="st.az.azaaOn">
          <el-form inline size="small" @submit.prevent>
            <el-form-item label="单位名称"><el-input v-model="st.az.q.aab004__like" style="width:140px"/></el-form-item>
            <wb-dsf-tip menu="人才派遣管理›单位基本信息管理›单位基本信息维护" page="az/a/a azaa_cont" area="单位信息" btn="查询"
              note="GET REQ-azaa_cont-ab01Store-query (AB01)">
              <el-button type="primary" :loading="st.az.busy" @click="loadAz()">查询</el-button>
            </wb-dsf-tip>
          </el-form>
          <el-table :data="st.az.rows" size="small" border :height="tH(340)" highlight-current-row @current-change="pickAz">
            <el-table-column v-for="c in ['aab001','aab004','aab00a','aab019','aae005','aab998']" :key="c" :prop="c" :label="c" min-width="100"/>
          </el-table>
            <wb-pager :page="st.az.page" :page-size="st.az.pageSize" :total="st.az.total" @change="(p, s) => loadAz(p, s)"/>
          <el-form inline size="small" style="margin-top:6px" @submit.prevent>
            <el-form-item v-for="c in AZCOLS" :key="c" :label="c"><el-input v-model="st.az.form[c]" style="width:110px"/></el-form-item>
            <el-form-item v-if="st.az.newRoot" label="险金户头名称">
              <el-input :model-value="st.az.form.aaa031" readonly style="width:200px"/>
            </el-form-item>
            <wb-dsf-tip menu="人才派遣管理›单位基本信息管理›单位基本信息维护" page="az/a/a azaa_cont" area="单位信息" btn="新增单位信息"
              note="旧树右键菜单新增(doNew)→平铺面选行作父; aab00a=单位编号自动生成(照旧形 max+1); 保存调 PRC_单位树维护生成45位树id">
              <el-button type="primary" @click="newAz">新增单位信息</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›单位基本信息管理›单位基本信息维护" page="az/a/a azaa_cont" area="单位信息" btn="保存"
              note="REQ-azaa_cont-ab01Store-Update→azaaService.update→saveUnitTree(调 PRC_CREATE_CHILD 族)">
              <el-button type="success" :disabled="!st.az.sel" @click="saveAz">保存</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›单位基本信息管理›单位基本信息维护" page="az/a/a azaa_cont" area="单位信息" btn="联系人"
              note="弹窗: ab07Store 查询+doSave(saveContact)">
              <el-button :disabled="!st.az.sel" @click="loadContacts">联系人</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›单位基本信息管理›单位基本信息维护" page="az/a/a azaa_cont" area="单位信息" btn="附件管理"
              note="未接线: 附件上传域无后端通道">
              <el-button disabled>附件管理</el-button>
            </wb-dsf-tip>
          </el-form>
          <el-dialog title="单位联系人" v-model="st.az.c.open" width="640px">
            <el-table :data="st.az.c.rows" size="small" border max-height="200" highlight-current-row
                      @current-change="r=>{st.az.c.sel=r; st.az.c.form={}; ['aab071','aac003','aab072','aab078'].forEach(c=>st.az.c.form[c]=r&&r[c]!=null?String(r[c]):'')}">
              <el-table-column v-for="c in ['id','aab004','aab071','aac003','aab072','aab078']" :key="c" :prop="c" :label="c" min-width="80"/>
            </el-table>
            <el-form inline size="small" @submit.prevent>
              <el-form-item v-for="c in ['aab071','aac003','aab072','aab078']" :key="c" :label="c">
                <el-input v-model="st.az.c.form[c]" style="width:120px"/></el-form-item>
              <el-button type="success" @click="saveContact">保存</el-button>
            </el-form>
          </el-dialog>
          </template>
        </el-tab-pane>

        <el-tab-pane name="azab" label="单位变更">
          <el-form inline size="small" @submit.prevent>
            <el-form-item label="单位名称"><el-input v-model="st.azab.q.aab004__like" style="width:140px"/></el-form-item>
            <wb-dsf-tip menu="人才派遣管理›单位基本信息管理›单位基本信息变更" page="az/a/b azab_cont" area="单位基本信息变更" btn="查询"
              note="GET REQ-azab_cont-ab01Store-query">
              <el-button type="primary" :loading="st.azab.busy" @click="loadAzab()">查询</el-button>
            </wb-dsf-tip>
          </el-form>
          <el-table :data="st.azab.rows" size="small" border :height="tH(340)" highlight-current-row @current-change="pickAzab">
            <el-table-column v-for="c in ['aab001','aab004','aab00a','aab998','aae005']" :key="c" :prop="c" :label="c" min-width="100"/>
          </el-table>
            <wb-pager :page="st.azab.page" :page-size="st.azab.pageSize" :total="st.azab.total" @change="(p, s) => loadAzab(p, s)"/>
          <el-form inline size="small" style="margin-top:6px" @submit.prevent>
            <el-form-item v-for="c in AZCOLS" :key="c" :label="c"><el-input v-model="st.azab.form[c]" style="width:110px"/></el-form-item>
            <wb-dsf-tip menu="人才派遣管理›单位基本信息管理›单位基本信息变更" page="az/a/b azab_cont" area="单位基本信息变更" btn="保存"
              note="REQ-azab_cont-ab01Store-save→azabService.update→PRC_单位基本信息变更(auditUnitUpdate)">
              <el-button type="success" :disabled="!st.azab.sel" @click="saveAzab">保存</el-button>
            </wb-dsf-tip>
          </el-form>
        </el-tab-pane>

        <el-tab-pane name="azad" label="单位查询">
          <el-form inline size="small" @submit.prevent>
            <el-form-item label="单位名称"><el-input v-model="st.azad.q.aab004__like" style="width:140px"/></el-form-item>
            <wb-dsf-tip menu="人才派遣管理›单位基本信息管理›单位信息查询" page="az/a/d azad_cont" area="查询条件" btn="查询"
              note="只读: GET REQ-azad_cont-ab01Store-Query (ab01Store_QueryList)">
              <el-button type="primary" :loading="st.azad.busy" @click="loadAzad()">查询</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›单位基本信息管理›单位信息查询" page="az/a/d azad_cont" area="查询条件" btn="信封打印(jsid_print)"
              note="腿内拆挂(335 P5 先例形): 旧 doPrint :138-173 v_ab01_ab07Store 多选+PrintCenter LODOP azad_print 模板 PREVIEW——打印域 LODOP 基建缺位=子腿拆挂挂账候后续波次">
              <el-button disabled>信封打印</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›单位基本信息管理›单位信息查询" page="az/a/d azad_cont" area="查询条件" btn="附件管理(jsid_upload)"
              note="腿内拆挂: 旧 doFile :48-69 azaa_dialog_filelist 跨页弹窗(tableName AB01)——SYS_FILE 服务端基建缺位=I065 P4 挂账批(344 裁③)候基建波次">
              <el-button disabled>附件管理</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›单位基本信息管理›单位信息查询" page="az/a/d azad_dialog_detail" area="单位基本信息查询详细模态" btn="详细(新侧显式入口)"
              note="旧 azad_dialog_detail(66 字段 ab01Store_detail 自动表单+doClose)旧主页面零打开点=死弹窗实锚; 新侧建面+显式入口=有意差异申报候追认(建面激活形)">
              <el-button size="small" @click="azadDetOpen">详细</el-button>
            </wb-dsf-tip>
          </el-form>
          <el-tabs v-model="st.azad.tab" :before-leave="azadGate" @tab-change="azadTab">
            <el-tab-pane label="结果列表" name="1">
          <el-table :data="st.azad.rows" size="small" border :height="tH(340)" highlight-current-row @current-change="azadSel">
            <el-table-column v-for="c in ['aab001','aab004','aab019','aab013','aae004','aae005','aae006','aab301']" :key="c" :prop="c" :label="c" min-width="100"/>
          </el-table>
            <wb-pager :page="st.azad.page" :page-size="st.azad.pageSize" :total="st.azad.total" @change="(p, s) => loadAzad(p, s)"/>
            </el-tab-pane>
            <el-tab-pane label="变更历史" name="2">
              <el-table :data="st.azad.ab06" size="small" border height="300">
                <el-table-column v-for="c in AZAD_AB06_COLS" :key="c[0]" :prop="c[0]" :label="c[1]" min-width="110" show-overflow-tooltip/>
              </el-table>
            </el-tab-pane>
            <el-tab-pane label="联系人列表" name="3">
              <el-table :data="st.azad.ab07" size="small" border height="300">
                <el-table-column v-for="c in AZAD_AB07_COLS" :key="c[0]" :prop="c[0]" :label="c[1]" min-width="110" show-overflow-tooltip/>
              </el-table>
            </el-tab-pane>
          </el-tabs>
          <el-dialog v-model="st.azad.det.open" title="单位基本信息查询--详细" width="720px" append-to-body>
            <el-descriptions :column="2" border size="small">
              <el-descriptions-item v-for="c in AZAD_DET_COLS" :key="c[0]" :label="c[1]">{{ st.azad.det.row[c[0]] == null ? "" : st.azad.det.row[c[0]] }}</el-descriptions-item>
            </el-descriptions>
            <template #footer>
              <el-button @click="st.azad.det.open = false">关闭</el-button>
            </template>
          </el-dialog>
        </el-tab-pane>

        <el-tab-pane name="tdaa" label="新签协议申请">
          <el-table :data="st.tdaa.rows" size="small" border :height="tH(340)" highlight-current-row @current-change="pickTdaa">
            <el-table-column v-for="c in ['atb900','atb903','atb904','atb905','atb907','atb90a','atb90r','aae100']" :key="c" :prop="c" :label="c" min-width="90"/>
          </el-table>
            <wb-pager :page="st.tdaa.page" :page-size="st.tdaa.pageSize" :total="st.tdaa.total" @change="(p, s) => loadTdaa(p, s)"/>
          <el-form inline size="small" style="margin-top:6px" @submit.prevent>
            <el-form-item v-for="c in TB90COLS" :key="c" :label="c"><el-input v-model="st.tdaa.form[c]" style="width:100px"/></el-form-item>
          </el-form>
          <el-form inline size="small" @submit.prevent>
            <el-form-item label="审核类型"><el-input v-model="st.tdaa.au.atb911" style="width:60px"/></el-form-item>
            <el-form-item label="审核标志"><el-input v-model="st.tdaa.au.atb912" style="width:60px"/></el-form-item>
            <el-form-item label="审核内容"><el-input v-model="st.tdaa.au.atb913" style="width:220px"/></el-form-item>
            <wb-dsf-tip menu="人才派遣管理›单位协议管理›新签单位协议申请" page="td/a/a tdaa_cont" area="当前缴费比例" btn="暂存"
              note="REQ-tdaa_cont-Save→tdaaService.doSave{tb90,tb91}">
              <el-button @click="tdaaSave('save')">暂存</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›单位协议管理›新签单位协议申请" page="td/a/a tdaa_cont" area="当前缴费比例" btn="提交到审核"
              note="REQ-tdaa_cont-Commit→tdaaService.doCommit (旧 TB93 提交门未迁·新侧服务端自动建 TB93 批次·214 验收采认勘正)">
              <el-button type="primary" @click="tdaaSave('commit')">提交到审核</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›单位协议管理›新签单位协议申请" page="td/a/a tdaa_cont" area="当前缴费比例" btn="结算单元"
              note="弹窗 tb93 查询/保存 + 同步结算单元名称=PROC PRC_变更结算单元名称(069 移植真门)">
              <el-button @click="loadTb93">结算单元</el-button>
            </wb-dsf-tip>
            <el-button @click="newTdaa">清屏</el-button>
          </el-form>
          <el-dialog title="结算单元 (tb93)" v-model="st.tdaa.tb93.open" width="700px">
            <el-table :data="st.tdaa.tb93.rows" size="small" border max-height="220" highlight-current-row @current-change="pickTb93">
              <el-table-column v-for="c in ['atb930','atb931','atb900','bbb002','atb932']" :key="c" :prop="c" :label="c" min-width="90"/>
            </el-table>
            <el-form inline size="small" @submit.prevent>
              <el-form-item v-for="c in ['atb931','atb900','bbb002','atb932','atb933']" :key="c" :label="c">
                <el-input v-model="st.tdaa.tb93.form[c]" style="width:120px"/></el-form-item>
              <el-button type="success" @click="saveTb93">保存</el-button>
              <wb-dsf-tip menu="人才派遣管理›单位协议管理›新签单位协议申请" page="td/a/a tdaa_dialog_tb93" area="结算单元信息" btn="同步结算单元名称"
                note="PROC PKG_SYNCHR_UPDATE.PRC_变更结算单元名称 (tb93/tc93/tc90 三表同改, 069 波 golden 实证)">
                <el-button type="warning" @click="syncTb93">同步结算单元名称</el-button>
              </wb-dsf-tip>
            </el-form>
          </el-dialog>
        </el-tab-pane>

        <el-tab-pane name="tdab" label="协议续签/中止">
          <el-form inline size="small" @submit.prevent>
            <el-form-item label="单位名称"><el-input v-model="st.tdab.q.aab004__like" style="width:140px" @keyup.enter="loadTdab()"/></el-form-item>
            <wb-dsf-tip menu="人才派遣管理›单位协议管理›协议续签终/中止申请" page="td/a/b tdab_cont" area="单位派遣协议信息" btn="查询"
              note="GET REQ-tdab_cont-tb90Store-Q (atb90p='1' and atb90r='3' 预置 verbatim, 271 补条件行)">
              <el-button type="primary" :loading="st.tdab.busy" @click="loadTdab()">查询</el-button>
            </wb-dsf-tip>
          </el-form>
          <el-table :data="st.tdab.rows" size="small" border :height="tH(340)" highlight-current-row>
            <el-table-column v-for="c in ['atb900','aab004','atb903','atb904','atb905','atb907','atb90r','aae100']" :key="c" :prop="c" :label="c" min-width="90">
              <template #default="{row}">
                <span @click="openDet(row)" style="cursor:pointer">{{ row[c] }}</span>
              </template>
            </el-table-column>
            <el-table-column label="操作" width="170">
              <template #default="{row}">
                <wb-dsf-tip menu="人才派遣管理›单位协议管理›协议续签终/中止申请" page="td/a/b tdab_cont" area="单位派遣协议信息" btn="续签申请"
                  note="弹窗 xq: tb90Store_xq 查询 + doContinue{new,tmp,tb91}">
                  <el-button size="small" type="primary" plain @click="openXq(row)">续签申请</el-button>
                </wb-dsf-tip>
                <wb-dsf-tip menu="人才派遣管理›单位协议管理›协议续签终/中止申请" page="td/a/b tdab_cont" area="单位派遣协议信息" btn="终/中止申请"
                  note="doCancel HQL 门(TC90⋈TB93 atb90r='3' count!=0 拦, 271)+confirm→弹窗 zz: tb90Store-Save update(atb90r='2', 154 勘正)">
                  <el-button size="small" type="warning" plain @click="openZz(row)">终/中止</el-button>
                </wb-dsf-tip>
              </template>
            </el-table-column>
          </el-table>
            <wb-pager :page="st.tdab.page" :page-size="st.tdab.pageSize" :total="st.tdab.total" @change="(p, s) => loadTdab(p, s)"/>
          <el-dialog title="续签申请 (xq)" v-model="st.tdab.xq.open" width="640px">
            <el-form inline size="small" @submit.prevent>
              <el-form-item v-for="c in ['atb903','atb904','atb905','atb906','atb907','atb90a','atb90w']" :key="c" :label="c">
                <el-input v-model="st.tdab.xq.form[c]" style="width:110px"/></el-form-item>
              <!-- 271 #16 ⑧': atb90y/atb90aa 联动件(旧 tdbb dialog doChangeAtb90y :202-214:
                   atb90y=='1'→atb90aa 启用必录; else→置空+禁用) -->
              <el-form-item label="atb90y 是否代发工资">
                <el-select v-model="st.tdab.xq.form.atb90y" style="width:110px" :teleported="false"
                  @change="v=>{ if(String(v)!=='1') st.tdab.xq.form.atb90aa=''; }">
                  <el-option label="是" value="1"/><el-option label="否" value="0"/>
                </el-select>
              </el-form-item>
              <el-form-item label="atb90aa 代发情况">
                <el-input v-model="st.tdab.xq.form.atb90aa" style="width:110px"
                  :disabled="String(st.tdab.xq.form.atb90y||'')!=='1'"/>
              </el-form-item>
              <wb-dsf-tip menu="人才派遣管理›单位协议管理›协议续签终/中止申请" page="td/a/b tdab_dialog_xq" area="协议信息" btn="提交到审核"
                note="REQ-tdab_dialog_xq-tb90Store-Update→tdabService.doContinue">
                <el-button type="primary" @click="tdbContinue">提交到审核</el-button>
              </wb-dsf-tip>
            </el-form>
          </el-dialog>
          <el-dialog title="终/中止申请 (zz)" v-model="st.tdab.zz.open" width="560px">
            <el-form inline size="small" @submit.prevent>
              <el-form-item label="atb90u 解除日期"><el-input v-model="st.tdab.zz.form.atb90u" style="width:140px"/></el-form-item>
              <el-form-item label="atb90v 解除原因"><el-input v-model="st.tdab.zz.form.atb90v" style="width:220px"/></el-form-item>
              <el-button type="primary" @click="tdbTerminate">提交到审核</el-button>
            </el-form>
          </el-dialog>
          <el-dialog title="协议详情" v-model="st.tdab.det.open" width="680px">
            <el-descriptions :column="3" border size="small">
              <el-descriptions-item v-for="c in ['atb900','aab004','atb903','atb904','atb905','atb906','atb907','atb90a','atb90r','aae100','atb909','atb90y']"
                :key="c" :label="c">{{ st.tdab.det.row ? st.tdab.det.row[c] : '' }}</el-descriptions-item>
            </el-descriptions>
          </el-dialog>
        </el-tab-pane>

        <el-tab-pane name="tdac" label="协议变更申请">
          <el-table :data="st.tdac.rows" size="small" border :height="tH(340)" highlight-current-row @current-change="pickTdac">
            <el-table-column v-for="c in ['atb900','aab004','atb903','atb904','atb905','atb907','atb90r']" :key="c" :prop="c" :label="c" min-width="90"/>
          </el-table>
            <wb-pager :page="st.tdac.page" :page-size="st.tdac.pageSize" :total="st.tdac.total" @change="(p, s) => loadTdac(p, s)"/>
          <el-form inline size="small" style="margin-top:6px" @submit.prevent>
            <el-form-item v-for="c in TB92CHG" :key="c" :label="c"><el-input v-model="st.tdac.form[c]" style="width:120px"/></el-form-item>
            <wb-dsf-tip menu="人才派遣管理›单位协议管理›协议信息变更申请" page="td/a/c tdac_cont" area="变更信息(3)" btn="提交到审核"
              note="REQ-tdac_cont-tb92Store-Save (TB92 变更落库通道); AB01 组别 HQL 门在过程内">
              <el-button type="primary" @click="tdacCommit">提交到审核</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›单位协议管理›协议信息变更申请" page="td/a/c tdac_cont" area="协议基本信息" btn="查询"
              note="GET REQ-tdac_cont-tb90Store-Q; 高级查询弹窗 REQ-tdac_dialog_query">
              <el-button :loading="st.tdac.busy" @click="loadTdac()">查询</el-button>
            </wb-dsf-tip>
            <el-button @click="tdacQueryDlg">高级查询</el-button>
          </el-form>
          <el-dialog title="协议查询" v-model="st.tdac.qq.open" width="680px">
            <el-table :data="st.tdac.qq.rows" size="small" border max-height="260">
              <el-table-column v-for="c in ['atb900','aab004','atb903','atb904','atb90r','aae100']" :key="c" :prop="c" :label="c" min-width="90"/>
            </el-table>
          </el-dialog>
        </el-tab-pane>
      </el-tabs>

      <!-- ═══ 单313 弹窗域族四弹窗(I016 tdgb/I017 tdgc/I018 tdgg/I019 tdgh·旧 DialogUtil→el-dialog 承载形变) ═══ -->
      <el-dialog :title="st.gbd.flag === 'M' ? '社保参数修改' : '新增社保参数'" v-model="st.gbd.open" width="860px" top="6vh" destroy-on-close>
        <el-form inline size="small" @submit.prevent>
          <el-form-item label="参数项目">
            <el-select v-model="st.gbd.form.aaa941" filterable style="width:200px" @change="gbXmChange()">
              <el-option v-for="o in opts('AAA941')" :key="o.v" :label="o.v+'-'+o.zh" :value="o.v"/>
            </el-select>
          </el-form-item>
          <el-form-item label="属地">
            <el-select v-model="st.gbd.form.aaa100" filterable remote :remote-method="kw => { st.gbd.kw = kw; regionOpts(st.gbd, '22'); }"
                       :loading="false" style="width:260px" @change="id => regionPick(st.gbd, id)" @focus="regionOpts(st.gbd, '22')">
              <el-option v-for="r in st.gbd.regions" :key="r.id" :label="r.id+'-'+r.label" :value="r.id"/>
            </el-select>
          </el-form-item>
          <el-form-item label="比例（%）"><el-input v-model="st.gbd.form.aaa942" style="width:120px"/></el-form-item>
          <el-form-item label="可否补结">
            <el-select v-model="st.gbd.form.aaa943" style="width:140px" clearable>
              <el-option v-for="o in opts('AAA943')" :key="o.v" :label="o.v+'-'+o.zh" :value="o.v"/>
            </el-select>
          </el-form-item>
          <el-form-item label="有效开始时间始">
            <!-- format="YYYYMM" 净发现③(ui313 run8 逮住): 缺 format 时 EP month 显示/解析缺省
                 YYYY-MM, 输入 199002 不达=dlgReqMiss 拦门链; 旧 ds DateTextBox pattern=yyyyMM
                 (tdgb_dialog_addmodify.jsp) → format 显式同形·gb/gg/gh 六处同修 -->
            <el-date-picker v-model="st.gbd.form.aaa946" type="month" value-format="YYYYMM" format="YYYYMM" placeholder="yyyyMM" style="width:150px"/>
          </el-form-item>
          <el-form-item label="有效时间止">
            <el-date-picker v-model="st.gbd.form.aaa947" type="month" value-format="YYYYMM" format="YYYYMM" placeholder="yyyyMM" style="width:150px"/>
          </el-form-item>
          <el-form-item label="大病年缴费额"><el-input v-model="st.gbd.form.aaa944" style="width:120px"/></el-form-item>
          <el-form-item label="大病月缴费额"><el-input v-model="st.gbd.form.aaa945" style="width:120px"/></el-form-item>
          <el-form-item label="经办人"><el-input v-model="st.gbd.form.aae019" readonly style="width:120px"/></el-form-item>
          <el-form-item label="经办机构"><el-input v-model="st.gbd.form.aae020" readonly style="width:200px"/></el-form-item>
          <el-form-item label="经办日期"><el-input v-model="st.gbd.form.aae036" readonly style="width:170px"/></el-form-item>
        </el-form>
        <template #footer>
          <el-button @click="st.gbd.open = false">关闭</el-button>
          <el-button type="success" :loading="st.gbd.busy" @click="gbDlgSave">保存</el-button>
        </template>
      </el-dialog>

      <el-dialog :title="st.gcd.flag === 'M' ? '社保报减异动期修改' : '新增社保报减异动期'" v-model="st.gcd.open" width="640px" top="8vh" destroy-on-close>
        <el-form inline size="small" @submit.prevent>
          <el-form-item label="属地">
            <el-select v-model="st.gcd.form.aaa100" filterable remote :remote-method="kw => { st.gcd.kw = kw; regionOpts(st.gcd, null); }"
                       style="width:260px" @change="id => regionPick(st.gcd, id)" @focus="regionOpts(st.gcd, null)">
              <el-option v-for="r in st.gcd.regions" :key="r.id" :label="r.id+'-'+r.label" :value="r.id"/>
            </el-select>
          </el-form-item>
          <el-form-item label="异动截止日"><el-input v-model="st.gcd.form.aaa951" style="width:120px" placeholder="日(1-31)"/></el-form-item>
          <el-form-item label="经办人"><el-input v-model="st.gcd.form.aae019" readonly style="width:120px"/></el-form-item>
          <el-form-item label="经办机构"><el-input v-model="st.gcd.form.aae020" readonly style="width:200px"/></el-form-item>
          <el-form-item label="经办日期"><el-input v-model="st.gcd.form.aae036" readonly style="width:170px"/></el-form-item>
        </el-form>
        <template #footer>
          <el-button @click="st.gcd.open = false">关闭</el-button>
          <el-button type="success" :loading="st.gcd.busy" @click="gcDlgSave">保存</el-button>
        </template>
      </el-dialog>

      <el-dialog :title="st.ggd.title || '缴费基数区间维护'" v-model="st.ggd.open" width="760px" top="6vh" destroy-on-close>
        <el-form inline size="small" @submit.prevent>
          <el-form-item label="类别">
            <el-input :model-value="(opts('AAA981').find(o => o.v === st.ggd.form.aaa981) || {}).zh || st.ggd.form.aaa981 || ''" disabled style="width:200px"/>
          </el-form-item>
          <el-form-item label="生效时间始">
            <el-date-picker v-model="st.ggd.form.aaa987" type="month" value-format="YYYYMM" format="YYYYMM" placeholder="yyyyMM" style="width:150px"/>
          </el-form-item>
          <el-form-item label="生效时间止">
            <el-date-picker v-model="st.ggd.form.aaa988" type="month" value-format="YYYYMM" format="YYYYMM" placeholder="yyyyMM" style="width:150px"/>
          </el-form-item>
        </el-form>
        <div v-if="['1','3','5'].includes(st.ggd.form.aaa981)" style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
          <b>社保缴费基数区间配置</b>
          <el-form inline size="small" style="margin-top:6px" @submit.prevent>
            <el-form-item label="社会平均工资"><el-input v-model="st.ggd.form.aaa982" style="width:140px"/></el-form-item>
            <el-form-item label="最低比例（%）"><el-input v-model="st.ggd.form.aaa983" style="width:120px"/></el-form-item>
            <el-form-item label="最低缴费基数"><el-input v-model="st.ggd.form.aaa985" style="width:140px"/></el-form-item>
            <el-form-item label="最高比例（%）"><el-input v-model="st.ggd.form.aaa984" style="width:120px"/></el-form-item>
            <el-form-item label="最高缴费基数"><el-input v-model="st.ggd.form.aaa986" style="width:140px"/></el-form-item>
          </el-form>
        </div>
        <div v-else style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
          <b>公积金缴费基数区间配置</b>
          <el-form inline size="small" style="margin-top:6px" @submit.prevent>
            <el-form-item label="最低缴费基数"><el-input v-model="st.ggd.form.aaa985" style="width:160px" @change="ggDoCheck1"/></el-form-item>
            <el-form-item label="最高缴费基数"><el-input v-model="st.ggd.form.aaa986" style="width:160px" @change="ggDoCheck1"/></el-form-item>
          </el-form>
        </div>
        <el-form inline size="small" @submit.prevent>
          <el-form-item label="经办人"><el-input v-model="st.ggd.form.aae019" readonly style="width:120px"/></el-form-item>
          <el-form-item label="经办机构"><el-input v-model="st.ggd.form.aae020" readonly style="width:200px"/></el-form-item>
          <el-form-item label="经办日期"><el-input v-model="st.ggd.form.aae036" readonly style="width:170px"/></el-form-item>
        </el-form>
        <template #footer>
          <el-button @click="st.ggd.open = false">关闭</el-button>
          <el-button type="success" :loading="st.ggd.busy" @click="ggDlgSave">保存</el-button>
        </template>
      </el-dialog>

      <el-dialog title="最低工资标准新增" v-model="st.ghd.open" width="640px" top="8vh" destroy-on-close>
        <el-form inline size="small" @submit.prevent>
          <el-form-item label="生效时间始">
            <el-date-picker v-model="st.ghd.form.aaa996" type="month" value-format="YYYYMM" format="YYYYMM" placeholder="yyyyMM" style="width:150px"/>
          </el-form-item>
          <el-form-item label="生效时间止">
            <el-date-picker v-model="st.ghd.form.aaa997" type="month" value-format="YYYYMM" format="YYYYMM" placeholder="yyyyMM" style="width:150px"/>
          </el-form-item>
          <el-form-item label="最低工资"><el-input v-model="st.ghd.form.aaa992" style="width:140px"/></el-form-item>
          <el-form-item label="备注"><el-input v-model="st.ghd.form.aae013" style="width:180px"/></el-form-item>
          <el-form-item label="经办人"><el-input v-model="st.ghd.form.aae019" readonly style="width:120px"/></el-form-item>
          <el-form-item label="经办机构"><el-input v-model="st.ghd.form.aae020" readonly style="width:200px"/></el-form-item>
          <el-form-item label="经办日期"><el-input v-model="st.ghd.form.aae036" readonly style="width:170px"/></el-form-item>
        </el-form>
        <template #footer>
          <el-button @click="st.ghd.open = false">关闭</el-button>
          <el-button type="success" :loading="st.ghd.busy" @click="ghDlgSave">保存</el-button>
        </template>
      </el-dialog>
    </div>`,
    setup() {
      onMounted(onMountedAll);
      return { st, GRIDS, gridPane, loadG, pickG, newG, saveG, AZCOLS, TB90COLS,
        loadAz, pickAz, newAz, saveAz, loadContacts, saveContact, loadAzab, pickAzab, saveAzab, loadAzad,
        azadSel, azadGate, azadTab, azadDetOpen, AZAD_AB06_COLS, AZAD_AB07_COLS, AZAD_DET_COLS,
        loadTdaa, pickTdaa, newTdaa, tdaaSave, loadTb93, pickTb93, saveTb93, syncTb93,
        loadTdab, openXq, tdbContinue, openZz, tdbTerminate, openDet,
        loadTdac, pickTdac, tdacCommit, tdacQueryDlg, TB92CHG, onTab, api,
        gAt, opts, regionOpts, regionPick, ggDoCheck1,
        gbDlgOpen, gbXmChange, gbDlgSave, gcDlgOpen, gcDlgSave, ggDlgOpen, ggDlgSave, ghDlgOpen, ghDlgSave };
    },
  };
})();
