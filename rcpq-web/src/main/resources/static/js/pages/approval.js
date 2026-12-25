/* 参数管理页(单388 菜单重组): 原 approval.js 三合一页拆分——本页仅留参数族 GRIDS 8 页签
   (tdga/tdgb/tdgc/tdgg/tdgh/tdgi/tdgf/tdgj)+gbd/gcd/ggd/ghd 四弹窗+params 机器; 单位协议族
   tdaa/tdab/tdac → unitagr.js, 单位/个人档案族 azaa/azab/azad → unitfile.js。
   旧菜单树锚: work/up_lemis_menu_2026-11-14.txt g 组=参数管理。拆分=机械行切片
   (work/ddcp_menu/split388.py), 处理器/模板 verbatim; 形变四处/页=页头注释/TABS 归属/
   onMountedAll+onTab 裁剪/setup return 重生成(全量定义名, 345 课类消除)。 */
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
      note: "AA94 比例/大病额/有效期; 新增修改=开夹具表单(旧端映射 Q), 删除键无独立后端 tip; 条件域=411w3(aaa946_1/aaa947_1 至端·__f le)",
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
      note: "AA98 类别(社保/省公积金/市公积金/省医保/市医保/省工伤/市工伤); 9 新增键=旧端映射 Q(同夹具表单), 卷 49 实测; 条件域=411w3(aaa987_1/aaa988_1 至端·aaa981 类别)",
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
      note: "TC90 203 列选关键列只读; 导出列表=已接线(409w3·旧 tdgf_cont.js:25-35 doExport 6 列 CSV); 个人编号导入更新=无后端 tip(导入通道属 import 域); 条件域=411w3(7 件·aac003 like/aac002 rlike/atb903 等值/aab004 like/aae100 码表/atc90e 从至)",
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
  // ═══ 单411 子波3: 12 查询条件域小面(403 批3 缺域 E1 归口非 N 簇·426 候裁②裁定并子波3): tdgb 2/tdgg 3/tdgf 7 ═══
  // 缺域码=台账 64/66/69 ②段 verbatim; 旧查询条件组 sqlopera 语义→新 QueryExecutor 通道映射:
  // eq→直参 <col>·like→<col>__like(包含)·rlike→<col>__rlike(前缀)·ge/le→__f{i}c/o/v 组合条件行
  // (QueryExecutor 直参无范围操作符·query.js 高级条件同通道); 至端 label 旧组内裸「至」→承载合成申报。
  const CONDQ = {
    tdgb: ["aaa946_1", "aaa947_1"], // 旧 tdgb_cont.jsp:64-:70(aaa946_1 至 sqlopera '<=')/:84-:90(aaa947_1 至 '<=')
    tdgg: ["aaa987_1", "aaa988_1", "aaa981"], // 旧 tdgg_cont.jsp:42-:48(aaa987_1 至 '<=')/:58-:64(aaa988_1 至 '<=')/:69-:71(aaa981 类别 codelist)
    tdgf: ["aac003", "aac002", "atb903", "aab004", "aae100", "atc90e", "atc90e_1"], // 旧 tdgf_cont.jsp:40-:86 七件
  };
  const COND_ZH = { "aaa946_1": "有效开始时间至", "aaa947_1": "有效时间止至", "aaa987_1": "生效时间始至",
    "aaa988_1": "生效时间止至", aaa981: "类别", aac003: "姓名", aac002: "公民身份号码", atb903: "协议编号",
    aab004: "结算单元名称", aae100: "有效标记", atc90e: "员工登记日期从", "atc90e_1": "员工登记日期至" }; // 旧 jsp desc verbatim(至端=旧组内裸「至」·承载合成 label 申报)
  function condZh(c) { return COND_ZH[c] || c; }
  // ═══ 单475 可选时刻列(A 层·增强项不进 91 账不进 census): 面×{col}__ts 旁路池——GRIDS cols 池
  // 保持纯列码(g.cols 另有编辑表单 :580 v-for/form 构造与导出兜底消费·直追加 __ts 会污染表单),
  // 仅网格 colOrder 显示池(:570 第 3 参)与新模 cols-panel :all(:574)两点经 tsPool() 组合。
  // 前置腿(f9 补腿·真表承载核验, t1_475_nonzero_census_r6.txt): tdgb aa94 185/185·tdgc aa95 3/4·
  // tdgg aa98 72/72·tdgf tc90 53082/53083 = 有承载落刀; tdga aa92+aa93 非空 0·tdgh/tdgi aa99
  // 非空 0 = 零承载剔除如实注; tdgj aa03 无候选行本不在 T1 清单。勾选即显+默认隐藏(def=:def 传纯池)。
  const TS_POOL = { tdgb: ["aae036__ts"], tdgc: ["aae036__ts"], tdgg: ["aae036__ts"], tdgf: ["aae036__ts"] };
  const tsPool = (k, p) => (p.g && p.g.cols ? p.g.cols : []).concat(TS_POOL[k] || []);
  function condQ(k, cfg) {
    const q = cfg.q || {}; const p = {}; let fi = 0;
    const putF = (c, o, v) => { if (v != null && v !== "") { p["__f" + fi + "c"] = c; p["__f" + fi + "o"] = o; p["__f" + fi + "v"] = v; fi++; } };
    if (k === "tdgb") { putF("aaa946", "le", q["aaa946_1"]); putF("aaa947", "le", q["aaa947_1"]); }
    if (k === "tdgg") { putF("aaa987", "le", q["aaa987_1"]); putF("aaa988", "le", q["aaa988_1"]); if (q.aaa981) p.aaa981 = q.aaa981; }
    if (k === "tdgf") {
      if (q.aac003) p.aac003__like = q.aac003; // 旧 sqlopera 'like'=包含(旧 DataStore.js:178 形·单301 T1.1 同名直参)
      if (q.aac002) p.aac002__rlike = q.aac002; // 旧 sqlopera 'rlike'=前缀(:174 形·单301 直参)
      if (q.atb903) p.atb903 = q.atb903; // 旧无 sqlopera=等值
      if (q.aab004) p.aab004__like = q.aab004;
      if (q.aae100) p.aae100 = q.aae100; // codelist 选择=等值
      putF("atc90e", "ge", q.atc90e); // 旧 sqlopera '>='
      putF("atc90e", "le", q["atc90e_1"]); // 旧 sqlopera '<+'(值+1日含当日·旧 jsp :82 实锚)→atc90e 列型 date 无时刻=le 直等(恒行: 列型 information_schema 先查·2026-12-16 实拍 date)
    }
    return p;
  }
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
    cds: { AAA941: [], AAA943: [], AAA981: [], AAE100: [] }, // 码表(tdgb 参数项目/可否补结·tdgg 类别·tdgf 有效标记=单411w3·tdla 先例同法)
  });
  // 桥单 155/T6: dual 页每网格实例独立 state(旧 tdga_cont.js page_init :30-41 双 store 双
  // query + doSave1/doSave2 :62-92 各自保存——原 dual[0] 硬编码致 AA93 永不载入)
  Object.keys(GRIDS).forEach(k => {
    st.grids[k] = (GRIDS[k].dual || [GRIDS[k].g]).map(() =>
      ({ rows: [], allCols: [], busy: false, sel: null, form: {}, isNew: false, page: 1, total: 0,
        q: CONDQ[k] ? Object.fromEntries(CONDQ[k].map(c => [c, ""])) : null })); // 单411w3 12 查询条件域
  });

  // ── 码表接线(单468 批7·直查尺 hit: aa92 aaa921 起征点/aa94 aaa941·aaa943/aa97_ghd
  //    aaa981 值域⊆键域→接线; 旧锚 grid tdga:31/tdgb:104,109/tdgg:88 lemis_codelist
  //    亲读; AAA921 新类=PG+Oracle 备份库 aa10 双侧 2 行全同 2026-12-19·AAA941/AAA943/
  //    AAA981 已在册; st.cds 弹窗 select 拉取与本拉取同 AA10 正本=双拉等义零实害如实注) ──
  const APPROVAL_CODEFMT = { aaa921: "AAA921", aaa941: "AAA941", aaa943: "AAA943", aaa981: "AAA981" };
  const APPROVAL_MAPS = {};
  for (const f in APPROVAL_CODEFMT) APPROVAL_MAPS[f] = reactive({});
  async function loadApprovalCodes() { // AA10 正本拉取(逐族成功才覆写·失败保原码直显·批4 同形)
    const _maps = APPROVAL_MAPS; for (const f in _maps) WB.codeFmt[f] = _maps[f]; // 先注册后填(r6 课·批7 同族自纠): 首渲读 reactive proxy 建 get 依赖, 键填触发重渲自动翻——尾行注册形=自动载入早于拉取完成即 raw 定格
    const cats = [...new Set(Object.values(APPROVAL_CODEFMT))];
    for (const cat of cats) {
      try {
        const rows = await api.wb("/codes?category=" + encodeURIComponent(cat));
        if (!rows || !rows.length) continue;
        for (const r of rows)
          for (const f in APPROVAL_CODEFMT) {
            if (APPROVAL_CODEFMT[f] !== cat) continue;
            APPROVAL_MAPS[f][String(r.aaa102)] = r.aaa103;
          }
      } catch (e) { /* 拉取失败: 原码直显 */ }
    }
  }
  const fmtCol = (row, column, cellValue) => { // 本地包装(共享 WB.fmtCell 禁改恒形·:570 网格唯一收割口)
    const p = column.property;
    if (p && p.endsWith("__ts")) { // 单475 可选时刻列: 同 wire 值第二显示槽 iso_t→'yyyy-MM-dd HH:mm:ss'(空值安全·原列截纯刀不动)
      const v = row[p.slice(0, -4)];
      return v ? String(v).replace("T", " ").slice(0, 19) : "";
    }
    return WB.fmtCell(p, cellValue);
  };
  function iquery(code, params) { return api.iquery(code, params); }

  // ── 单409w3 K族: 网格导出五面(63 tdga/64 tdgb/65 tdgc/67 tdgh/68 tdgi·旧 unieap toolbar
  // export=1 标准件→lemis /ria_pojo.do?method=export→LemisGridExportMgr CSV; 新=295/323 已承载族同法
  // /interaction/export-csv 全量 CSV) ──
  const EXPORT_EMPTY = "无可导出数据，请重新设置查询条件后再导出"; // lemis/rpc.js:767-773 文案逐字
  const EXPORT_FACES = { tdga: 1, tdgb: 1, tdgc: 1, tdgh: 1, tdgi: 1 };
  function expG(k, idx) {
    const g = GRIDS[k].dual ? GRIDS[k].dual[idx] : GRIDS[k].g, cfg = gAt(k, idx);
    if (!cfg.total) return ElMessage.warning(EXPORT_EMPTY);
    // 全列池=响应行键(cfg.allCols·query.js expServer 同形=旧 toolbar 全列+中文标题忠实; g.cols 为网格显示列子集,
    // 含店元数据外列时被 /interaction/export-csv 白名单拒→回退全列裸名, run1 实锚 A2)
    const cols = (cfg.allCols && cfg.allCols.length ? cfg.allCols.slice() : g.cols);
    return api.exportCsv(g.q, Object.assign({ store: g.store }, g.fixed || {}), cols, cols.map(c => WB.zh(c)));
  }
  function tdgfExp() { // 69 tdgf 导出列表(旧 tdgf_cont.js:25-35 doExport 逐字: hql 6 列 TC90→specialExport2 文件名=个人信息更新名册; 题尾 tdgf_export=模块标记非列·xls→CSV 收敛)
    const cfg = gAt("tdgf");
    if (!cfg.total) return ElMessage.warning(EXPORT_EMPTY);
    return api.exportCsv("REQ-tdgf_cont-tc90Store-Q", { store: "tc90Store" },
      ["atc900", "aac003", "aac002", "aaa001", "aaa004", "aaa003"],
      ["流水号(勿动)", "姓名", "公民身份证号", "社保个人编号", "公积金账号", "医保卡号"]);
  }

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
      const tag = api.seqTag(cfg); // 单452 M16 窄化: 循环逐格独立令牌
      try { const r = await iquery(g.q, Object.assign({ store: g.store, page: String(cfg.page), pageSize: String(cfg.pageSize) }, g.fixed || {}, condQ(k, cfg))); // 单411w3: 查询条件域随查(condQ 直参 eq/like/rlike+__f 范围行·空值不参)
        if (api.isStale(cfg, tag)) continue; // 单452 硬序: stale 判置每格 await 返回体首行·丢弃不触回填(busy 归新请求)
        cfg.rows = r.rows || []; cfg.total = r.totalCount || 0;
        // 单409w3: 导出全列池=店元数据物理列序(响应 cols=白名单权威·后端注释「旧 store 全列口径」),
        // 行键兜底。响应行键可含店元数据外物理列(AA93+aaa935/AA99+aaa998·999 实锚), 白名单拒→标题整落
        const rcols = r.cols;
        cfg.allCols = (rcols && rcols.length ? rcols.slice()
          : (cfg.rows.length ? Object.keys(cfg.rows[0]) : cfg.allCols));
      } catch (e) { if (api.isStale(cfg, tag)) continue; ElMessage.error(e.message); } // 单452: stale 失败不弹错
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
      // 单516: 经办五要素随载荷展开(回执561 A案点名·azaa 族网关只读 aae011=零服务端行为面如实申报)
      const r = await api.interaction(g.save, { rows: [row], ...api.operAae() });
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
  // ═══ 批C 甲腿: 参数族重置/删除键位(64 tdgb 重置/删除·65 tdgc 删除·66 tdgg 重置/删除) ═══
  // 重置(旧 tdgb_cont.js:36-38 doReset=id_form.reset()·tdgg_cont.js:166-170 doReset=
  // jsid_form.reset()+getRS("aa98Store_list").reset()+网格 setDataStore(null) 三步清):
  // 新=条件域清空承载(单411w3 CONDQ 域)+tdgg 额外行清空(网格清空同语义·承载形变如实注)。
  // 删除(旧 tdgb_cont.js:127-149 勾选门 showMsg「请选择一条社保参数信息！」+MessageBox.confirm
  // 「请确认是否删除此条数据。」+deleteSelectedRows+REQ-tdgb_cont-aa94Store-Save→alert「删除成功」·
  // tdgc_cont.js:158-181 同形「请选择一条社保报减异动期信息！」·tdgg_cont.js:140-164 confirm
  // 「是否确定删除该配置信息？」+REQ-tdgg_cont-update→showMsg「删除成功!」+doQuery·「无可操作数据!」):
  // 新=sel 单选承载形变(旧端勾选多行·本面网格无 selection 列=单选同制 tdhq 删除先例形)+行
  // __state:deleted 随 save/update 交互提交(/interaction __state:deleted 按主键·fees.js I023 先例形)
  // →成功重查归位。旧删=unieap deleted 行 save·后端物理 DELETE=铁律8 改造清单挂账(doXinqCancle 先例)。
  const DEL_FACES = { tdgb: 1, tdgc: 1, tdgg: 1 };
  const DEL_NOSEL = { tdgb: "请选择一条社保参数信息！", tdgc: "请选择一条社保报减异动期信息！", tdgg: "无可操作数据!" };
  const RESET_FACES = { tdgb: 1, tdgg: 1, tdgf: 1 };
  function resetG(k) { // 旧 doReset 承载: 条件域清空·tdgg 额外清行·tdgf aae100 默认 '1' 回填
    const cfg = gAt(k);
    cfg.q = CONDQ[k] ? Object.fromEntries(CONDQ[k].map(c => [c, ""])) : null;
    if (k === "tdgg") { cfg.rows = []; cfg.sel = null; cfg.form = {}; }
    if (k === "tdgf" && cfg.q) cfg.q.aae100 = "1"; // 旧 tdgf_cont.js:65-66 form_aae100.setValue("1") 承载
  }
  async function delG(k) {
    const cfg = gAt(k), g = GRIDS[k].dual ? GRIDS[k].dual[0] : GRIDS[k].g;
    if (!cfg.sel) return ElMessage.warning(DEL_NOSEL[k]);
    const msg = k === "tdgg" ? "是否确定删除该配置信息？" : "请确认是否删除此条数据。";
    try { await ElMessageBox.confirm(msg, "提示信息", { type: "warning" }); } catch (e) { return; }
    const row = Object.assign({}, cfg.sel, { __state: "deleted" });
    try {
      await api.interaction(g.save, { rows: [row], aae011: api.store.oper.aae011 });
      ElMessage.success(k === "tdgg" ? "删除成功!" : "删除成功");
      cfg.sel = null; cfg.form = {};
      await loadG(k, null, null, null);
    } catch (e) { ElMessage.error("删除失败: " + e.message); }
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
  function onMountedAll() {
    loadApprovalCodes();
    Object.keys(st.cds).forEach(async c => { try { st.cds[c] = await api.codes(c); } catch (e) { /* 保底空表 */ } });
    const q = new URLSearchParams(location.search);
    const sub = q.get("sub");
    // 251 W2 实弹: 深链接须直载页签数据(el-tabs tab-change 不随 v-model 编程式变更触发,
    // 原只设 tab 不装载=空网格; query.js 12c2fb2 同课)。单389 补漏单: 388 拆页后 az*/tda*
    // 已不属本页——旧地址 sub 直设 st.tab=激活页签 None=主区整块空白(.70 实锚·388 回归)。
    // 修=旧地址 remap 落新页(location.replace 换当前历史项=地址栏同步·刷新不复发; azaa
    // 隐藏门由 unitfile 自落默认 azab), 无效名不再直设=落首签(原「无效名=安全 no-op」
    // 注记在拆页语境下不再成立)。
    if (sub && ["azaa", "azab", "azad", "azba"].includes(sub)) {
      location.replace("/?tab=unitfile&sub=" + sub); return;
    }
    if (sub && ["tdaa", "tdab", "tdac"].includes(sub)) {
      location.replace("/?tab=unitagr&sub=" + sub); return;
    }
    if (sub && GRIDS[sub]) { st.tab = sub; onTab(sub); }
    loadG("tdga");
  }

  const onTab = (name) => { if (GRIDS[name] && !st.grids[name][0].rows.length) loadG(name); }; // 单388: 原 az/tda* 分支随拆页迁 unitagr/unitfile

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
            <!-- 单411 子波3: 12 查询条件域(tdgb 2/tdgg 3/tdgf 7·旧查询条件组承载·查询键随查 condQ) -->
            <el-form v-if="CONDQ[k] && p.idx === 0" inline size="small" style="margin:2px 0" @submit.prevent>
              <el-form-item v-for="cd in CONDQ[k]" :key="cd" :label="condZh(cd)">
                <el-date-picker v-if="cd === 'aaa946_1' || cd === 'aaa947_1' || cd === 'aaa987_1' || cd === 'aaa988_1'"
                  v-model="st.grids[k][p.idx].q[cd]" type="month" value-format="YYYYMM" format="YYYYMM"
                  placeholder="yyyyMM" style="width:130px"/>
                <el-date-picker v-else-if="cd === 'atc90e' || cd === 'atc90e_1'"
                  v-model="st.grids[k][p.idx].q[cd]" type="date" value-format="YYYY-MM-DD" style="width:140px"/>
                <el-select v-else-if="cd === 'aaa981'" v-model="st.grids[k][p.idx].q[cd]" clearable style="width:180px">
                  <el-option v-for="o in opts('AAA981')" :key="o.v" :label="o.v+'-'+o.zh" :value="o.v"/>
                </el-select>
                <el-select v-else-if="cd === 'aae100'" v-model="st.grids[k][p.idx].q[cd]" clearable style="width:110px">
                  <el-option v-for="o in opts('AAE100')" :key="o.v" :label="o.v+'-'+o.zh" :value="o.v"/>
                </el-select>
                <el-input v-else v-model="st.grids[k][p.idx].q[cd]" style="width:150px" @keyup.enter="loadG(k, null, null, p.idx)"/>
              </el-form-item>
            </el-form>
            <el-table :data="st.grids[k][p.idx].rows" size="small" border :height="tH(340)" highlight-current-row
                      @current-change="r=>pickG(k, r, p.gi, p.idx)">
              <!-- 单397: 仿旧列序=colOrder(冻结旧列序∩GRIDS 可用)·表头 qcolZh 旧列名 verbatim
                   批7 码表接线: 列注置列外(批1 注释课) -->
              <el-table-column v-for="c in colOrder('approval|' + k, p.idx, tsPool(k, p), p.g.cols)" :key="c" :prop="c" :label="qcolZh('approval|' + k, c)" min-width="90" :formatter="fmtCol"/>
            </el-table>
            <wb-pager :page="st.grids[k][p.idx].page" :page-size="st.grids[k][p.idx].pageSize" :total="st.grids[k][p.idx].total" @change="(p2, s2) => loadG(k, p2, s2, p.idx)"/>
            <!-- 单397 双模式字段面板(分键 approval|<tab>#<idx>); 单475: 新模 :all 含 __ts 候选+:def 默认隐藏·仿旧模式保持旧契约原样(不供 __ts) -->
            <wb-cols-panel v-if="!legacyOn()" :k="'approval|' + k + '#' + p.idx" :all="tsPool(k, p)" :def="p.g.cols"></wb-cols-panel>
            <wb-cols-panel v-if="legacyOn()" :k="'approval|' + k + '#' + p.idx" :all="p.g.cols" :legacy="true"></wb-cols-panel>
            <el-form inline size="small" v-if="!cfg.readOnly" style="margin-top:6px" @submit.prevent>
              <el-form-item v-for="c in p.g.cols" :key="c" :label="zh(c)">
                <el-input v-model="st.grids[k][p.idx].form[c]" style="width:110px"/>
              </el-form-item>
              <wb-dsf-tip :menu="'人才派遣管理›参数管理›'+cfg.label" :page="cfg.page" :area="cfg.area" btn="查询"
                note="GET REQ-Q→QueryExecutor 等值+模糊(单301: like=包含/rlike=前缀)(10 行/页)">
                <el-button type="primary" :loading="st.grids[k][p.idx].busy" @click="loadG(k, null, null, p.idx)">查询</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip v-if="RESET_FACES[k]" :menu="'人才派遣管理›参数管理›'+cfg.label" :page="cfg.page" :area="cfg.area" btn="重置"
                :note="k==='tdgg' ? '批C 甲腿接线(旧 tdgg_cont.js:166-170 doReset=jsid_form.reset()+getRS(&quot;aa98Store_list&quot;).reset()+网格 setDataStore(null) 三步清): 新=条件域清空+行清空承载' : '批C 甲腿接线(旧 tdgb_cont.js:36-38 doReset=id_form.reset()): 新=条件域清空承载(单411w3 CONDQ 域)'">
                <el-button @click="resetG(k)">重置</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip v-if="!cfg.noAdd" :menu="'人才派遣管理›参数管理›'+cfg.label" :page="cfg.page" :area="cfg.area" btn="新增"
                note="旧端新增键映射 Q(开夹具表单); 249 件1 修后主键留空保存=序列发号 insert(原空串提交 detached persist 必 500)">
                <el-button @click="newG(k, p.idx)">新增</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip :menu="'人才派遣管理›参数管理›'+cfg.label" :page="cfg.page" :area="cfg.area" btn="保存"
                :note="'REQ update 通道 rows 整行 ('+ (p.g.save||'') +')'">
                <el-button type="success" @click="saveG(k, p.idx)">保存</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip v-if="DEL_FACES[k]" :menu="'人才派遣管理›参数管理›'+cfg.label" :page="cfg.page" :area="cfg.area" btn="删除"
                :note="k==='tdgg' ? '批C 甲腿接线(旧 tdgg_cont.js:140-164 doDel=confirm「是否确定删除该配置信息？」+REQ-tdgg_cont-update→「删除成功!」+doQuery): 新=sel 单选承载形变+行 __state:deleted 随 update 交互提交; 旧物理删=铁律8 改造清单挂账' : k==='tdgc' ? '批C 甲腿接线(旧 tdgc_cont.js:158-181 doDel=勾选门「请选择一条社保报减异动期信息！」+confirm「请确认是否删除此条数据。」+REQ-tdgc_cont-aa95Store-Save→「删除成功」): 新=sel 单选承载形变+__state:deleted 随 save 交互; 旧物理删=铁律8 改造清单挂账' : '批C 甲腿接线(旧 tdgb_cont.js:127-149 doDel=勾选门「请选择一条社保参数信息！」+confirm「请确认是否删除此条数据。」+deleteSelectedRows+REQ-tdgb_cont-aa94Store-Save→「删除成功」): 新=sel 单选承载形变+__state:deleted 随 save 交互; 旧物理删=铁律8 改造清单挂账'">
                <el-button type="danger" @click="delG(k)">删除</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip v-else :menu="'人才派遣管理›参数管理›'+cfg.label" :page="cfg.page" :area="cfg.area" btn="删除"
                note="未接线: 审批.md 删除键无独立接口信号; 铁律=逻辑删除(作废标记), 二阶段按改造清单处理">
                <el-button disabled>删除</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip v-if="EXPORT_FACES[k]" :menu="'人才派遣管理›参数管理›'+cfg.label" :page="cfg.page" :area="cfg.area" btn="导出"
                note="东软: 网格 toolbar export=1 标准件(参数管理 tdaa~tdgi_cont.jsp 导出族·toolbar.js:278→lemis /ria_pojo.do?method=export→LemisGridExportMgr CSV)→新: /interaction/export-csv 全量 CSV(GBK→UTF-8 BOM 有意差异·文件名 verbatim export.csv)">
                <el-button type="success" @click="expG(k, p.idx)">导出</el-button>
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
                note="东软: tdgf_cont.js:25-35 doExport(hql select atc900,aac003,aac002,aaa001,aaa004,aaa003 from TC90→specialExport2 文件名=个人信息更新名册·题=流水号(勿动),姓名,公民身份证号,社保个人编号,公积金账号,医保卡号·尾件 tdgf_export=模块标记非列)→新: /interaction/export-csv 6 列同题全量 CSV(GBK→UTF-8 BOM 有意差异·xls→CSV 收敛)">
                <el-button @click="tdgfExp()">导出列表</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip :menu="'人才派遣管理›参数管理›个人信息更新'" page="td/g/f tdgf_cont" area="员工个人编号信息列表" btn="重置"
                note="批C 甲腿接线(旧 tdgf_cont.js:64-66 doReset=form_1.reset()+form_aae100.setValue(&quot;1&quot;) 重置后默认在职状态回填): 新=七条件域清空+aae100 默认 '1' 回填承载">
                <el-button @click="resetG('tdgf')">重置</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip :menu="'人才派遣管理›参数管理›'+cfg.label" :page="cfg.page" :area="cfg.area" btn="个人编号导入更新"
                note="未接线: 旧端 tdgf_dialog_import 无注册码, 导入通道属 /import 域二阶段">
                <el-button disabled>个人编号导入更新</el-button>
              </wb-dsf-tip>
            </el-form>
          </div>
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
    </div>
    `,
    setup() {
      onMounted(onMountedAll);
      return { st, zh: WB.zh, GB_REQ, GG_TEXT, GG_TITLES, GRIDS, EXPORT_FACES, CONDQ, condZh, DEL_FACES, DEL_NOSEL, RESET_FACES, delG, resetG, dlgReqMiss, expG, gAt, gbDlgOpen, gbDlgSave, gbXmChange, gcDlgOpen, gcDlgSave, ggDlgOpen, ggDlgSave, ggDoCheck1, ghDlgOpen, ghDlgSave, gridPane, iquery, loadG, newG, onMountedAll, onTab, opts, pickG, regionOpts, regionPick, saveG, tdgfExp, api, fmtCol, tsPool };
    },
  };
})();
