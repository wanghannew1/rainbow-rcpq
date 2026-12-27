/* 单位协议管理页(单388 菜单重组·旧树 a 组①「单位协议管理」tdaa/tdab/tdac): 自原
   approval.js 机械行切片(work/ddcp_menu/split388.py), 处理器/模板 verbatim 零改写;
   形变四处/页见 approval.js 头注。深链接 ?tab=unitagr&sub=tdaa|tdab|tdac
   (旧文档 ?tab=approval&sub=tda* 型地址=历史 drift, 回执 388 报备)。 */
(() => {
  const { ref, reactive, onMounted } = Vue;
  const { api } = WB;
  function iquery(code, params) { return api.iquery(code, params); } // 单389 形变⑧: api.js IIFE 私有 iquery, 切片未随迁别名——注入(report/salary 同款)
  const { ElMessage, ElMessageBox } = ElementPlus;

  const st = reactive({
    tab: "tdaa",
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
    tdaa: { rows: [], busy: false, sel: null, form: {}, ts: false, au: { atb911: "11", atb912: "2", atb913: "" }, // ts=单475 批2 可选时刻列开关(会话级·固定栅无面板)
            // 单407 件1: 单位绑定(旧 qs_aab004 quicksearch→doSelectAb01 载 ab01Store·lv=1 一级单位)
            ab: { q: "", rows: [], busy: false, sel: null, open: false },
            atb904Opts: [], // atb904 表单下拉候选(AA10 ATB904·01-05·旧 FilteringSelect 同义)
            tb93: { open: false, rows: [], sel: null, form: {}, busy: false },
            // 单544 C22 附件管理弹窗(旧 tdaa_cont.js doFile→azaa_dialog_filelist 只读列示腿):
            // rows=sys_fileStore 列示·sel=行选预览源·上传/下载/删除三键不搬呈报注(见 openFl tip)
            fl: { open: false, rows: [], sel: null, busy: false } },
    tdab: { rows: [], busy: false, sel: null,
            // 批A3: 查询条件 10 域补齐(旧 tdab_cont.jsp form_1 :45-:108·aab004 like 已在我,
            // 余 9 域批A3 补)——like 4 域挂 __like·码值 3 域等值·日期区间 d1/d2→__fx(loadTdab 剥离)
            q: { aab004__like: "", aab998__like: "", aab00a__like: "", aab020: "",
                 aab013__like: "", aab014__like: "", atb904: "", aab00e: "", d1: "", d2: "" },
            xq: { open: false, row: null, form: {}, newForm: {}, busy: false },
            zz: { open: false, row: null, form: {}, busy: false },
            det: { open: false, row: null } },
    tdac: { rows: [], busy: false, sel: null, form: {}, ts: false, au: { atb911: "13", atb912: "2", atb913: "" }, // ts=单475 批2 同上
            qq: { open: false, rows: [], q: { aab004: "" }, busy: false } },
    // ═══ 单313 弹窗域族四页签弹窗 state(I016 tdgb/I017 tdgc/I018 tdgg/I019 tdgh) ═══
    gbd: { open: false, flag: "", aaa940: null, form: {}, req: {}, regions: [], kw: "", busy: false },
    gcd: { open: false, flag: "", aaa950: null, seg: "1", form: {}, regions: [], kw: "", busy: false },
    ggd: { open: false, id: null, aaa981: "", title: "", form: {}, req: {}, busy: false },
    ghd: { open: false, form: {}, busy: false },
    cds: { AAA941: [], AAA943: [], AAA981: [] }, // 码表(tdgb 参数项目/可否补结·tdgg 类别·tdla 先例同法)
  });
  // 单388 形变⑤: approval st 的 GRIDS dual-state prologue(155/T6·tdg 8 面专属)
  // 不随迁——本页面族自持状态(零 st.grids 引用), 留之=IIFE 求值期 GRIDS
  // ReferenceError(ui388 run1 B-unitagr 实锚)。approval.js 原文不动。

  // ── 协议族 tdaa ──
  const TB90COLS = ["atb903", "atb904", "atb905", "atb906", "atb907", "atb90a", "atb90r", "atb909", "atb90y"];
  // 单407 件2: 重复签约门四分支文案(旧 tdaa_cont.js doCheckAtb904 :537-548 逐字·【】内旧
  // getText()=码表名, 新侧走 /wb/codes?category=ATB904 码表通道同译)
  const ATB904_DUP = [
    { r: "1", t: a => `当前单位下已经存在【${a}】的派遣协议,状态为【暂存】!` },
    { r: "2", t: a => `当前单位下已经存在【${a}】的派遣协议,状态为【提交审核】!` },
    { r: "3", t: a => `当前单位下已经存在【${a}】的有效的派遣协议!` },
    { r: "4", t: a => `当前单位下已经存在【${a}】的派遣协议,状态为【审核不通过（打回）】!` },
  ];
  // atb904 码表名(旧 jsid_atb904.getText() 同义·aa10 ATB904 五值·单401 台账「可译」)
  // api.codes 返回 "代码-名称" 串数组(WorkbenchController /codes 库内存储格式, api.js 映射 r.item)
  let atb904Names = null;
  async function atb904Name(code) {
    if (!code) return "";
    if (!atb904Names) atb904Names = await api.codes("ATB904"); // 码表通道失败=空表(api.js catch)
    const c = String(code);
    const hit = (atb904Names || []).find(x => x.indexOf(c + "-") === 0);
    return hit ? hit.slice(c.length + 1) : c; // 码表未命中回落码值(401 裸显归口)
  }
  // atb904 表单下拉候选(旧 jsid_atb904=FilteringSelect aa10 ATB904 同义·码域 01-05; ui407 run2 课:
  // 裸输入收域外值 "1"→文案回落码值【1】+门比对错域; 网格列码值裸显仍归单401 普查)
  async function loadAtb904Opts() {
    if (st.tdaa.atb904Opts.length) return;
    const xs = await api.codes("ATB904");
    st.tdaa.atb904Opts = (xs || []).map(s => { const i = s.indexOf("-"); return { v: s.slice(0, i), t: s.slice(i + 1) }; });
  }
  // 批A3: tdab 查询条件三码表下拉候选(AAB020 经济类型/ATB904 协议类别/AAB00E 组别)——旧
  // tdab_cont.jsp :66/:86/:106 codelist lemis_codelist_* 同名; 白名单既册(WorkbenchController
  // /codes AAB020/ATB904/AAB00E·单299 池②段)=零后端; 取数通道=api.codes 同 loadAtb904Opts 形
  const tdabCodeOpts = reactive({ AAB020: [], ATB904: [], AAB00E: [] });
  async function loadTdabCodeOpts() {
    for (const c of ["AAB020", "ATB904", "AAB00E"]) {
      if (tdabCodeOpts[c].length) continue;
      try {
        const xs = await api.codes(c); // 码表通道失败=空表(api.js catch·下拉裸显码值不白屏)
        tdabCodeOpts[c] = (xs || []).map(s => { const i = s.indexOf("-"); return { v: s.slice(0, i), t: s.slice(i + 1) }; });
      } catch (e) { tdabCodeOpts[c] = []; }
    }
  }
  loadTdabCodeOpts(); // 进页预载(tdab 页签查询条件即用)

  // ── 码表接线(单468 批7·直查尺 hit: tb90 atb904/atb90r/atb90y/aae100·tb91 atb911/
  //    atb912·tb92 atb90y/atb90aa 值域⊆键域→接线(数据域实拍 930/930·104070/104070 等
  //    全中 2026-12-19); 旧锚 form tdaa_cont.jsp:125/364/167/425/439·grid tdab_dialog_xq:
  //    121/201/169·tdac_cont.jsp:135/141 lemis_codelist_* 亲读=底册; ATB90W 新类=PG+
  //    Oracle 备份库 aa10 双侧 2 行全同·余 8 类已在册; tb90.atb90w 数据域全空=旧 select
  //    形锚亲读复刻如实注; tb93 bbb002 错配判留不注册; 表单域 el-input 系→el-select
  //    共享 v-for 拆段=批5 取严规则(any 缺翻译槽压回缺翻译故拆)) ──
  const UNITAGR_CODEFMT = { atb904: "ATB904", atb90r: "ATB90R", atb90y: "ATB90Y",
    atb911: "ATB911", atb912: "ATB912", atb90aa: "ATB90AA", atb90w: "ATB90W",
    aae100: "AAE100", "atb90aa_": "ATB90AA", "atb90y_": "ATB90Y" };
  const UNITAGR_MAPS = {};
  const UOPTS = {}; // 类目→[{v,zh}] 表单 el-select options 同源形(批5 UCOPTS/批6 FOPTS 同构)
  // 拆段变量形(批5 取严规则·与 TB90COLS/TB92CHG 原生 const 同构): 表单 v-for 用
  // const 数组变量而非字面量——共享 v-for 拆段不引入字面量数组载体(arr 补充块只认
  // 字面量形, 变量形零 B 面载体行=census 总恒保持·批7 改尺申报随回执)
  const TB90_SEL = ["atb904", "atb90r", "atb90y"];
  const TB90_INP = ["atb903", "atb905", "atb906", "atb907", "atb90a", "atb909"];
  const TB92_SEL = ["atb90y_", "atb90aa_"];
  const TB92_INP = ["aab004_", "atb90ab_", "atb905_", "atb906_", "atb907_", "atb90a_", "atb90b_", "atb90z_"];
  for (const f in UNITAGR_CODEFMT) {
    UNITAGR_MAPS[f] = reactive({});
    const c = UNITAGR_CODEFMT[f];
    if (!UOPTS[c]) UOPTS[c] = reactive([]);
  }
  async function loadUnitagrCodes() { // AA10 正本拉取(逐族成功才覆写·失败保原码直显·批4 同形)
    const cats = [...new Set(Object.values(UNITAGR_CODEFMT))];
    // 先注册后填(r6 实拍课·批7 刀缺陷自纠): 尾行注册形=首渲时 fmtCell 读 WB.codeFmt[f]
    // 得 undefined 早退(WB.codeFmt 普通对象读不追踪·REQ 行集渲染快于 9 类串行拉取)
    // →后填键不触发重渲=raw 定格; 先注册 reactive 空对象→首渲读 proxy 建立 get 轨道
    // 依赖→键填触发重渲=自动翻成立。批5 unitfile 同形尾注=同隐患赌时序(已签收+实拍
    // 绿不动·同族同刀申报候裁制如实注随回执)。
    for (const f in UNITAGR_MAPS) WB.codeFmt[f] = UNITAGR_MAPS[f];
    for (const cat of cats) {
      try {
        const rows = await api.wb("/codes?category=" + encodeURIComponent(cat));
        if (!rows || !rows.length) continue;
        for (const r of rows)
          for (const f in UNITAGR_CODEFMT) {
            if (UNITAGR_CODEFMT[f] !== cat) continue;
            UNITAGR_MAPS[f][String(r.aaa102)] = r.aaa103;
            UOPTS[cat].push({ v: String(r.aaa102), zh: r.aaa103 }); // 数组视图(排序按 aa10 返序)
          }
      } catch (e) { /* 拉取失败: 原码直显 */ }
    }
    // 尾行全局登记已前移至本函数首行(先注册后填·r6 课)——此处不再重复赋值
  }
  // 单470 批2 日期显示纯化(裁定=f9 518 验收条8: 显示层截 yyyy-MM-dd=复刻旧 91 显示契约
  // DateDisplayFormatter 默认·显存分离库存零动): 页级列名白名单分流(本页仅 tdaa/tdab/tdac
  // 三面全在批2 界内=页级分流零越界)·白名单=col_ledger_470.json 三面 22 行去重 10 名·
  // 非白名单列 WB.fmtCell 原形零变·可逆=还原本函数为 WB.fmtCell 直通即回批1 普查态。
  // 注: atb90u/bae036 等列不在当前网格 v-for 列集=挂刀待显(用户勾选可显)如实注。
  const UNITAGR_DATE_COLS = ["atb905", "atb906", "atb907", "atb90u", "aae036", "bae036",
    "atb905_", "atb906_", "atb907_", "atb921"];
  const fmtCol = (row, column, cellValue) =>
    UNITAGR_DATE_COLS.includes(column.property)
      ? (cellValue == null || cellValue === "" ? "" : String(cellValue).slice(0, 10))
      : WB.fmtCell(column.property, cellValue);
  const onCellDet = (row, column) => { // 批7: tdab 列 #default span 点击承载→cell-click(EP 列
    if (column && column.property) openDet(row);        // #default 优先于 formatter=装饰性假翻防线
  };
  const detVal = (c) => { // 协议详情弹窗插值翻译(el-descriptions 无 formatter 概念·census 插值盲区如实申报)
    const row = st.tdab.det.row;
    if (!row) return "";
    const v = row[c] == null ? "" : String(row[c]);
    // 单470 批2: 日期列同白名单截 10 位(批8 课=插值槽优先于 formatter·det 列 atb905/906/907
    // 在 UNITAGR_DATE_COLS=显示面必须同刀·非日期臂 WB.fmtCell 原形零变)
    if (UNITAGR_DATE_COLS.includes(c)) return v.slice(0, 10);
    return WB.fmtCell(c, v);
  };
  // 件1 查单位: 旧 qs_aab004 QuickSearch configId=azaa_ab01→「FROM V_AB01 WHERE ... and lv=1」
  // (QuickSearchConfig.xml:2962 实文+tdaa_cont.js :20-21 value_1="lv=1")——v_ab01 定义=递归
  // 树(pg_views 实文·lv=根起深度)→lv=1 ⇔ parentid=根 id, ab01Store 同义集复达(库面零改动)
  const AB01_ROOT = "000000000000000000000000000000000000000000000";
  async function searchAb() {
    st.tdaa.ab.busy = true; st.tdaa.ab.open = true;
    try {
      const r = await iquery("REQ-azaa_cont-ab01Store-query", Object.assign({
        store: "ab01Store", page: "1", pageSize: "50", parentid: AB01_ROOT,
      }, st.tdaa.ab.q ? { aab004__like: st.tdaa.ab.q } : {}));
      st.tdaa.ab.rows = r.rows || [];
    } catch (e) { ElMessage.error(e.message); }
    st.tdaa.ab.busy = false;
  }
  function pickAb(row) {
    if (!row) return; // el-table 数据重灌发 current-change(null) 伪事件(有残留 currentRow 时)——非用户点选, 忽略(ui407 U2 弹窗自关课: 响应 200 行已到手被 null 事件秒关)
    st.tdaa.ab.sel = row; st.tdaa.ab.open = false; // 旧 doSelectAb01 :558-565 载 ab01 行→绑定单位
  }
  // 件2 重复签约门: 旧 doCheckAtb904 :518-556 HQL 五条件逐字
  // 「atb90r!='5' and atb904=? and aab001=? [and atb900<>?(修改腿排自身)」非空按 atb90r 四文案拒
  async function checkAtb904Dup(aab001, atb904, selfAtb900) {
    if (!atb904 || !aab001) return null;
    const fx = [{ c: "atb90r", o: "ne", v: "5" }, { c: "atb904", o: "eq", v: String(atb904) },
                { c: "aab001", o: "eq", v: String(aab001) }];
    if (selfAtb900) fx.push({ c: "atb900", o: "ne", v: String(selfAtb900) }); // 旧 :526 atb900<>自身
    try {
      const r = await iquery("REQ-tdaa_cont-tb90Store-Q", { store: "tb90Store", page: "1", pageSize: "1",
        __fx: JSON.stringify(fx) });
      if ((r.totalCount || 0) > 0) {
        const hit = (r.rows || [])[0];
        const gd = ATB904_DUP.find(g => g.r === String(hit.atb90r)); // 旧 getValueByHql 取首行 atb90r 四分支
        return gd ? gd.t(await atb904Name(atb904)) : null; // 旧: 非 1-4 值无文案不放拦(同形)
      }
    } catch (e) { ElMessage.error(e.message); }
    return null;
  }
  // 旧门时机=jsid_atb904 onChange(tdaa_cont.js :28 connect)——无单位选类别即拦(:549-552)
  async function onAtb904Change() {
    const v = st.tdaa.form.atb904;
    if (!v) return; // 旧 :519 if(atb904)
    const aab001 = st.tdaa.ab.sel && st.tdaa.ab.sel.aab001;
    if (!aab001) { // 旧 :549-552 逐字
      ElMessage.error("请先选择单位基本信息!");
      st.tdaa.form.atb904 = "";
      return;
    }
    const dup = await checkAtb904Dup(aab001, v, st.tdaa.sel && st.tdaa.sel.atb900);
    if (dup) { ElMessage.error(dup); st.tdaa.form.atb904 = ""; } // 旧 :538 setValue(null) 同款清空
  }
  async function loadTdaa(page, size) {
    st.tdaa.busy = true; st.tdaa.page = page || 1;
    st.tdaa.pageSize = size || st.tdaa.pageSize || 10;
    const tag = api.seqTag(st.tdaa); // 单452 M16 窄化: 序号令牌·busy 复位归新请求管
    try {
      // 299 池② I081 P3: 旧 page_init :35-36 qs_1 硬拼「atb90r = '1' and atb90t='1' and
      // atb90p <> '0'」(暂存协议域=picker 可选集)→工作台网格面 __fx 绑参(形态改铸如实注记:
      // 旧面无主网格, picker 语义落网格=旧面只见暂存行的语义保持)
      const r = await iquery("REQ-tdaa_cont-tb90Store-Q", { store: "tb90Store", bae_void: "0", page: String(st.tdaa.page), pageSize: String(st.tdaa.pageSize),
        __fx: JSON.stringify([{ c: "atb90r", o: "eq", v: "1" }, { c: "atb90t", o: "eq", v: "1" }, { c: "atb90p", o: "ne", v: "0" }]) }); // bae_void=339 ghost 隐藏面(状态域 r=1+t=1 虽天然不含 void 行·双重保险)
      if (api.isStale(st.tdaa, tag)) return; // 单452 硬序: stale 判置 await 返回体首行·丢弃不触回填
      st.tdaa.rows = r.rows || []; st.tdaa.total = r.totalCount || 0;
    } catch (e) { if (api.isStale(st.tdaa, tag)) return; ElMessage.error(e.message); } // 单452: stale 失败不弹错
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
    if (!row) return; // current-change(null) 伪事件守卫(重灌数据·同 pickAb 课)
    const gd = TDAA_GUARDS.find(g => g.m(row));
    if (gd) { ElMessage.error(gd.t); return; }
    st.tdaa.sel = row; st.tdaa.form = {};
    TB90COLS.forEach(c => { st.tdaa.form[c] = row[c] != null ? String(row[c]) : ""; });
    // 单407 件1: 行选即绑单位(旧编辑腿 ab01Store 单位=qs 重选; 行自带 aab001/aab004/aab00a
    // 同源 tb90 列, 重复签约门/文案取此)——显示与门一致性
    if (row.aab001) st.tdaa.ab.sel = { aab001: row.aab001, aab004: row.aab004, aab00a: row.aab00a };
  }
  function newTdaa() {
    st.tdaa.sel = null; st.tdaa.form = {}; st.tdaa.ab.sel = null;
    st.tdaa.au.atb910 = null; // 清屏同清日志号(防新腿误挂上一协议 tb91 行)
    TB90COLS.forEach(c => { st.tdaa.form[c] = ""; });
    // 清屏随旧 resetForm(:573 getRS("ab01Store").reset 清单位)+resetFormTb90(:585-591)
    // 预置四件(atb90p='1'/aae100="0"/atb905/906=DB 当前时间/atb90t='1'/atb90r='1';
    // aae019/020/036 经办三件由 api.operBae() 在保存载荷侧同盖)——预置缺则新签行
    // (r/t 空)进不了 r=1/t=1 网格
    const now = api.nowLocal().slice(0, 10); // atb905/906=LocalDate 列, 日期形(ISO 时刻形 Jackson 拒)
    st.tdaa.form.atb90p = "1"; st.tdaa.form.aae100 = "0";
    st.tdaa.form.atb905 = now; st.tdaa.form.atb906 = now;
    st.tdaa.form.atb90t = "1"; st.tdaa.form.atb90r = "1";
  }
  async function tdaaSave(kind) {
    const tb90 = Object.assign({}, st.tdaa.sel || {}, st.tdaa.form);
    const isNew = !(st.tdaa.sel && st.tdaa.sel.atb900);
    // 件2 存前兜底拦(旧门在类别 onChange :28; 新面手输中途可换单位→存前同 HQL 复判一次, 判定集逐字同)
    if (tb90.atb904) {
      const dup = await checkAtb904Dup(st.tdaa.ab.sel && st.tdaa.ab.sel.aab001, tb90.atb904,
        st.tdaa.sel && st.tdaa.sel.atb900);
      if (dup) { ElMessage.error(dup); st.tdaa.form.atb904 = ""; return; }
    }
    if (isNew) {
      // 件1 新签腿单位绑定(旧 doSave :225-227 tb90←ab01Store 三件); 旧必录校验
      // isModifiedAndValidate([jsid_form_ab01,...])(:221)拦无单位, 新侧同文案前置门(旧 :549)
      if (!st.tdaa.ab.sel || !st.tdaa.ab.sel.aab001) {
        return ElMessage.error("请先选择单位基本信息!");
      }
      tb90.aab001 = st.tdaa.ab.sel.aab001;   // 旧 :225
      tb90.aab004 = st.tdaa.ab.sel.aab004;   // 旧 :226
      tb90.aab00a = st.tdaa.ab.sel.aab00a;   // 旧 :227
      // 件3 审核内容自动文案(旧 :231 逐字·新增分支无条件覆盖=aab004+于+atb905+签订派遣
      // 协议，协议类别为【atb904 码表名】，请审核)
      st.tdaa.au.atb913 =
        `${tb90.aab004 || ""}于${st.tdaa.form.atb905 || ""}签订派遣协议，协议类别为【${await atb904Name(tb90.atb904)}】，请审核`;
    }
    const tb91 = { atb911: st.tdaa.au.atb911, atb912: st.tdaa.au.atb912, atb913: st.tdaa.au.atb913,
                   aae036: api.nowLocal(),  // aae036=旧 TB91 addRow 必带字段(253 W2 同族补)
                   // atb910 复用原日志行(旧端 save→commit=同一 tb91Store 行 atb912 1→2 翻转,
                   // tdaa_cont :140-141 setItemValue 即存原行; 缺则服务端 persist 第二行=双日志形变)
                   atb910: (st.tdaa.sel && st.tdaa.sel.atb910) || st.tdaa.au.atb910 || null,
                   ...api.operBae() };
    if (kind === "commit") {
      // 件4 提交确认(旧 doConfirm :133-135「是否确定《提交到审核》？」verbatim·tdab openZz
      // ElMessageBox.confirm 同款形制); 前置须先暂存门(旧 :120-123 if(!atb900) 同文案)
      if (!tb90.atb900) return ElMessage.error("请先保存协议信息，再进行提交操作。");
      try { await ElMessageBox.confirm("是否确定《提交到审核》？", "提示信息", { type: "warning" }); }
      catch (e) { return; }
    }
    try {
      // 单516: 经办五要素 aae011/17/19/20/22 随载荷展开(api.operAae()·salary.js 四点先例形)
      // ——Commit 腿 tb93 创建支四键占位(TdaProtocolCases TEST map 修前造数)归真透传;
      // aae011 与单494 透传同源同值零冲突。
      const r = kind === "save"
        ? await api.interaction("REQ-tdaa_cont-Save", { tb90, tb91, ...api.operAae() })
        : await api.interaction("REQ-tdaa_cont-Commit", { tb90, tb91, ...api.operAae() });
      if (kind === "save" && r.saved && r.saved.atb900) {
        // 单491 刀①: 存后回执回填 sel(旧帮手语义——旧端 doSave 后 tb90Store 行即带
        // atb900/atb910, 存前判重自身排除(:274)与「请先保存」门(:300)都读 store 行;
        // 新侧缺回填→:270 isNew 恒真→:274 自身排除读 null=自击假阳性「当前单位下
        // 已经存在…状态为【暂存】！」+误清 form.atb904+:300 门短路直提不可达。
        // 回执无整行(服务端 TdaProtocolCases:65 仅返两号)→基=现 sel||form+单位三件
        // (isNew 跳新签腿后 :283-285 不再供三件=回填需自携); atb900/atb910 不在
        // TB90COLS(:59)=form 永不含两键, sel 基底不被 :269 覆盖
        st.tdaa.sel = Object.assign({}, st.tdaa.sel || {}, st.tdaa.form,
          st.tdaa.ab.sel && { aab001: st.tdaa.ab.sel.aab001, aab004: st.tdaa.ab.sel.aab004,
            aab00a: st.tdaa.ab.sel.aab00a },
          { atb900: r.saved.atb900, atb910: r.saved.atb910 });
        st.tdaa.au.atb910 = r.saved.atb910; // 存后收日志号供 commit 复用
      }
      ElMessage.success(kind === "save" ? "已暂存 (doSave)" : "已提交到审核 (doCommit)");
      loadTdaa();
    } catch (e) { ElMessage.error("失败: " + e.message); }
  }
  /* 批C 甲腿 02·03 tdaa 删除键(官方锚 tdaa_cont.jsp:404 btn_del→tdaa_cont.js:172-212
     doDel verbatim): 门=atb900 空「无可操作数据！」(:211-213)+confirm「该操作不能回退，
     确定删除该派遣协议信息？」(:177)→旧三 store 链=tb90Store.deleteRow(0)+tb91Store.
     deleteRow(0)(:183-184 atb910 日志行)+tb93 条件查(getDS tb93Store setCondition
     atb900+REQ-tdaa_cont-tb91Store-Q :189-192)→有行 deleteAllRows 捎带 saveWithOther
     ([tb91,tb93])/无行 saveWithOther([tb91])→主导交互 REQ-tdaa_cont-tb90Store-Save
     →「删除成功!」+resetFormTb90。
     新承载=interaction 三连发(行 __state:deleted·按主键物理删=updateExecutor 同旧
     Hibernate delete·铁律 8 挂账): ①tb93 条件查回行集先删 ②tb91 按 sel.atb910 删
     ③tb90 主行殿后——新网关无跨 store 事务原语(旧 saveWithOther 单 HTTP 单事务),
     主行殿后=中断可重入(承载形变申报)。成功归位=newTdaa()+loadTdaa()(resetFormTb90
     等效·:189 锚在码; 刷新=deleteRow 行即离 store 等效·单491 刀②)。 */
  async function tdaaDel() {
    const row = st.tdaa.sel;
    if (!row || !row.atb900) { ElMessage.warning("无可操作数据！"); return; }
    try { await ElMessageBox.confirm("该操作不能回退，确定删除该派遣协议信息？", "删除", { type: "warning" }); }
    catch (e) { return; }
    const aae011 = api.store.oper.aae011;
    const sv = "REQ-tdaa_cont-tb90Store-Save";
    try {
      const q = await iquery("REQ-tdaa_cont-tb91Store-Q", { store: "tb93Store", atb900: String(row.atb900) });
      const r93 = (q.rows || []).map(x => Object.assign({}, x, { __state: "deleted" }));
      if (r93.length) await api.interaction(sv, { store: "tb93Store", rows: r93, aae011 });
      if (row.atb910) await api.interaction(sv, { store: "tb91Store",
        rows: [{ atb910: row.atb910, __state: "deleted" }], aae011 });
      await api.interaction(sv, { store: "tb90Store",
        rows: [Object.assign({}, row, { __state: "deleted" })], aae011 });
      ElMessage.success("删除成功!");
      newTdaa();
      loadTdaa(); // 单491 刀②: 删除后网格即刷(旧 tb90Store.deleteRow(0) 行即离 store=
                  // 网格即消; 新侧缺刷新=僵尸行留至重进页)
    } catch (e) { ElMessage.error("失败: " + e.message); }
  }

  /* 单544 C22 附件管理(官方锚 tdaa_cont.jsp:399 jsid_upload label=「附件管理」→tdaa_cont.js
     :331-353 doFile verbatim): 门=tb90Store 行 atb900 空「无可操作数据!」(半角! :346·与
     doDel :212 全角！字节分态 cat -A→机器直证亲核)→DialogUtil 弹 azaa_dialog_filelist.jsp
     (title=""/600×900·dialogData={wx,keyValue:atb900,tableName:"TB90"})。
     弹窗只读列示腿(单文⑩零写腿前提): REQ-azaa_dialog_filelist-query(:91-97·旧 setCondition
     "tableid='TB90' and keyvalue='X' order by id"→新=tableid/keyvalue 等值键+sort:id
     order:asc 承载形差异申报·网关 QueryExecutor sort/order 白名单参数)→grid 五列 verbatim
     (jsp fixed fileup 150px/filestyle 75px codelist+header aae019/aae020/aae036 各 120px+
     rowNumber 列·single 选择)。
     不搬三键呈报(候裁): ①上传=doUpload→azaa_dialog_bdfj.jsp→azaaFileService.do?method=
     uploadbdfj(servlet multipart·新侧无此端点=涉新后端写端点超刀面) ②下载=doDownload→
     azaaFileAjax 文件体 printTemp 临时文件+RIA_DOWNLOAD_URL(文件体服务未迁=读腿承载缺)
     ③删除=doDel 物理删 save(REQ-azaa_dialog_filelist-save 在役但写腿=单文零写腿前提候裁;
     文案链「是否确认删除已选择信息？」→「删除成功」在档候裁后即接)。
     图片预览腿承载缺申报: doShow filestyle='1'→azaaFileAjax 取图(:100-119)——文件体服务
     未迁→新侧恒占位框(旧 decomentPhoto.jpg 默认占位同义)·上一条/下一条边界门文案 verbatim
     (「已是第一条记录，无上一条记录！」「已是最后一条记录，无下一条记录！」全角！:76/:87)。 */
  function openFl() {
    const row = st.tdaa.sel;
    if (!row || !row.atb900) { ElMessage.warning("无可操作数据!"); return; } // 半角! :346 verbatim
    st.tdaa.fl.open = true;
    loadFl();
  }
  async function loadFl() {
    st.tdaa.fl.busy = true;
    try {
      const r = await iquery("REQ-azaa_dialog_filelist-query", { store: "sys_fileStore",
        tableid: "TB90", keyvalue: String(st.tdaa.sel.atb900), sort: "id", order: "asc" });
      st.tdaa.fl.rows = r.rows || [];
      st.tdaa.fl.sel = null; // 旧 onBeforeRefresh→refreshDetail 复位(:15/:65-68 同义)
    } catch (e) { ElMessage.error(e.message); } finally { st.tdaa.fl.busy = false; }
  }
  function pickFl(row) { st.tdaa.fl.sel = row; } // 旧 onAfterSelect→doShow(:16·预览支占位申报在模板注)
  function flUp() {
    const i = st.tdaa.fl.rows.indexOf(st.tdaa.fl.sel);
    if (i - 1 >= 0) pickFl(st.tdaa.fl.rows[i - 1]);
    else ElMessage.warning("已是第一条记录，无上一条记录！");
  }
  function flDown() {
    const i = st.tdaa.fl.rows.indexOf(st.tdaa.fl.sel);
    if (i >= 0 && i + 1 < st.tdaa.fl.rows.length) pickFl(st.tdaa.fl.rows[i + 1]);
    else ElMessage.warning("已是最后一条记录，无下一条记录！");
  }

  async function loadTb93() {
    st.tdaa.tb93.open = true; st.tdaa.tb93.busy = true;
    try {
      // 单492: 修前零 page/pageSize→QueryExecutor 默认 10/页(DEFAULT_PAGE_SIZE=10)·弹窗
      // 1300+ 行只可达首 10 行·37312(rank129)不可达; 旧端=Unieap datastore 全量语义
      // (tdaa_dialog_tb93.js :430-431 query 零分页参数全载)。pageSize 5000=全量语义忠实形
      // (String 形=openZz :512/approval :210 先例); 交互面 MAX_PAGE_SIZE=200 cap 在案
      // (QueryExecutor :206)→当前实载 200 行·cap 放大候裁另议。
      const r = await iquery("REQ-tdaa_dialog_tb93-tb93Store-query",
        { store: "tb93Store", page: "1", pageSize: "5000" });
      st.tdaa.tb93.rows = r.rows || [];
    } catch (e) { st.tdaa.tb93.rows = []; }
    st.tdaa.tb93.busy = false;
  }
  function pickTb93(row) {
    if (!row) return; // current-change(null) 伪事件守卫(同 pickAb 课)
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
    const tag = api.seqTag(st.tdab); // 单452 M16 窄化: 序号令牌·busy 复位归新请求管
    // 批A3: 经办日期区间(旧 tdab_cont.jsp :92 sqlopera'>='/:98 '<+')——'<+'→客户端 +1day 再
    // 'lt'(DataStore.js :203-205 同义转译·money.js :156-158 同形)→__fx 组合通道(QueryExecutor
    // 无 col__ge 命名形参); d1/d2=UI 态键非列名, 进网前剥离(洁净线·未知键静默忽略虽无害)
    const fx = [];
    if (st.tdab.q.d1) fx.push({ c: "aae036", o: "ge", v: st.tdab.q.d1 });
    if (st.tdab.q.d2) { const e = new Date(st.tdab.q.d2); e.setDate(e.getDate() + 1);
      fx.push({ c: "aae036", o: "lt", v: e.getFullYear() + "-" + String(e.getMonth() + 1).padStart(2, "0")
        + "-" + String(e.getDate()).padStart(2, "0") }); }
    const q = Object.assign({}, st.tdab.q || {}); delete q.d1; delete q.d2;
    try {
      // 桥单 155/T5（旧 tdab_cont.js doQuery :25 硬过滤 verbatim）：
      // atb90p='1' and atb90r='3' 行集预置（152 号 dstatus 先例, 可清件复跑 925 面）
      const r = await iquery("REQ-tdab_cont-tb90Store-Q", Object.assign({
        store: "v_ab01_tb90Store_1", page: String(st.tdab.page), pageSize: String(st.tdab.pageSize),
        atb90p: "1", atb90r: "3" }, q, fx.length ? { __fx: JSON.stringify(fx) } : {}));
      if (api.isStale(st.tdab, tag)) return; // 单452 硬序: stale 判置 await 返回体首行·丢弃不触回填
      st.tdab.rows = r.rows || []; st.tdab.total = r.totalCount || 0;
    } catch (e) { if (api.isStale(st.tdab, tag)) return; ElMessage.error(e.message); } // 单452: stale 失败不弹错
    st.tdab.busy = false;
  }
  // 单455 批B: 清空条件键补(旧 tdab_cont.jsp :119 btn_reset label="清空条件"·cont.js :33-35
  // doReset=form_1.reset() verbatim·:34 reset/:35 atb90r 回写已注释·勘微 482①)——新侧等义=
  // q 全 10 域清空(批A3 9 域+aab004 like 在我), 不触发查询(旧 doReset 亦仅复位表单不重查)
  function resetTdaq() {
    const q = st.tdab.q;
    q.aab004__like = ""; q.aab998__like = ""; q.aab00a__like = ""; q.aab020 = "";
    q.aab013__like = ""; q.aab014__like = ""; q.atb904 = ""; q.aab00e = "";
    q.d1 = ""; q.d2 = "";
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
      // 单501: +1 天算术改本地日期域(修前 :448-450 new Date(atb907).getTime()+86400000
      // →toISOString()=UTC 往返——atb907 wire=CST 午夜 instant, 本地解析再加一天转 UTC
      // 回读 slice(0,10) 恒吞一天: .70 CST 环境 2028-12-31→落 2028-12-31(应 2029-01-01)
      // =单445 H9 TZ 族二现·payload 级实证)。修后 slice(0,10) 取日期段构本地 Date
      // setDate(+1) 零 UTC 往返, epoch 形同治; 旧锚=tdab_dialog_xq.js :316-317 逐字
      // (+1 天可修改); TZ 正确形先例=api.js nowLocal :115/audit.js :1044 时区补偿形。
      const atb906 = atb907
        ? (() => { const s = String(atb907); let t;
            if (/^\d{10,}$/.test(s)) t = new Date(Number(s));
            else { const [y, m, d] = s.slice(0, 10).split("-").map(Number); t = new Date(y, m - 1, d); }
            t.setDate(t.getDate() + 1);
            return t.getFullYear() + "-" + String(t.getMonth() + 1).padStart(2, "0") + "-" + String(t.getDate()).padStart(2, "0"); })()
        : api.nowLocal();
      const nw = { atb90p: "1", aae100: "0", atb905: api.nowLocal(), atb906,
        atb90t: "2", atb90r: "1", aae019: api.store.oper.aae019, aae020: api.store.oper.aae020,
        aae036: api.nowLocal() };
      for (const k of XQ_COPY) if (old[k] !== undefined && old[k] !== null) nw[k] = old[k];
      // 单500: 预置进显示——修前 nw 只落 base(tdbContinue :473 Object.assign(base,form)
      // 合并仅进提交载荷), 弹窗 8 域 v-model 全绑 form(dialog 模板 :780-820)=开窗全空
      // (g17b 实拍·tdbContinue 校验门在 base 有 atb90y 时恒过=无感); 旧形 doQuery :340
      // form_1.getBinding().bind(getRow("tb90Store_xq",0))=预置直入可见表单。刀=form
      // 同步拷贝预置(openZz :514-517 既有案同形)·payload 合并 base+form=同键同值零扰动。
      st.tdab.xq.base = nw; st.tdab.xq.form = Object.assign({}, nw); st.tdab.xq.ab01 = ab01;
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
  // ── 协议族 tdac ──
  async function loadTdac(page, size) {
    st.tdac.busy = true; st.tdac.page = page || 1;
    st.tdac.pageSize = size || st.tdac.pageSize || 10;
    const tag = api.seqTag(st.tdac); // 单452 M16 窄化: 序号令牌·busy 复位归新请求管
    try {
      // 339 ghost 隐藏面: 协议管理列表补 bae_void=0(338 裁①挂账清偿·旧物理删=行不可见·probe337 D1 实锚面)
      // 单407 件5: 候选预置过滤补齐(旧 tdac_cont.js :16-17 qs_1.setBindingVars
      // 「atb90r <> '5' and atb90p <> '0' and aae100='1'」逐字——主网格同候选集,
      // 缺则 作废(r=5)/暂停(p=0)/无效(aae100≠1) 协议混入可选变更)
      const r = await iquery("REQ-tdac_cont-tb90Store-Q", { store: "tb90Store", bae_void: "0", page: String(st.tdac.page), pageSize: String(st.tdac.pageSize),
        __fx: JSON.stringify([{ c: "atb90r", o: "ne", v: "5" }, { c: "atb90p", o: "ne", v: "0" }, { c: "aae100", o: "eq", v: "1" }]) });
      if (api.isStale(st.tdac, tag)) return; // 单452 硬序: stale 判置 await 返回体首行·丢弃不触回填
      st.tdac.rows = r.rows || []; st.tdac.total = r.totalCount || 0;
    } catch (e) { if (api.isStale(st.tdac, tag)) return; ElMessage.error(e.message); } // 单452: stale 失败不弹错
    st.tdac.busy = false;
  }
  // TB92 变更行 13 原值列（旧 tdac_cont.js qsSelect :101 copyByArray verbatim）
  const TB92COPY = ["atb900", "atb904", "atb905", "atb906", "atb907", "atb90a", "atb90b",
    "atb90c", "aab004", "atb90y", "atb90z", "atb90aa", "atb90ab"];
  // 10 变更列 `_`（旧 qsSelect :104-209 填原值起步, 用户可改）
  const TB92CHG = ["aab004_", "atb90y_", "atb90aa_", "atb90ab_", "atb905_", "atb906_",
    "atb907_", "atb90a_", "atb90b_", "atb90z_"];
  // 单407 件6: 变更候选三段状态门(旧 tdac_cont.js qsSelect :68-83 逐字——'1'暂存/'2'提交
  // 审核/'3'生效且 atb90p='0' 三文案拒; 名值支('暂存'等)旧侧判 PG 码列不可达, 不译)
  const TDAC_GUARDS = [
    { m: r => r.atb90r === "1", t: "该单位派遣协议信息协议类型为暂存，不能进行变更。" },
    { m: r => r.atb90r === "2", t: "该单位派遣协议信息已经提交待审核，不能进行变更。" },
    { m: r => r.atb90r === "3" && r.atb90p === "0", t: "该单位派遣协议续签提交审核中，不能进行变更。" },
  ];
  function pickTdac(row) {
    if (!row) return; // current-change(null) 伪事件守卫(同 pickAb 课)
    const gd = TDAC_GUARDS.find(g => g.m(row));
    if (gd) { ElMessage.error(gd.t); return; } // 旧 qsSelect 选行即拦不载变更表单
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

  const onTab = (name) => { // 单388: 原 approval onTab 的 tda* 分支随拆页落本页
    if (name === "tdaa" && !st.tdaa.rows.length) loadTdaa();
    else if (name === "tdab" && !st.tdab.rows.length) loadTdab();
    else if (name === "tdac" && !st.tdac.rows.length) loadTdac();
  };

  function onMountedAll() { // 388 形变: 原 approval 开屏 loadG("tdga") 同构, 默认页签改 tdaa
    const q = new URLSearchParams(location.search);
    const sub = q.get("sub");
    // 单389 补漏单: 深链接仅有效名直载——无效名直设 st.tab=激活页签 None=主区空白回归
    if (sub && ["tdaa", "tdab", "tdac"].includes(sub)) { st.tab = sub; onTab(sub); } // ?tab=unitagr&sub=tdaa
    newTdaa(); // 单491 刀③: 进页预置(旧 page_init tdaa_cont.js:51 resetForm()→resetFormTb90
               // :586-591 载入即预置 atb90p/aae100/atb905/906/atb90t/atb90r='1'+六险经办
               // verbatim 亲读)——修前 onMountedAll 未调=newTdaa 同文预置只在清屏可达, 进页
               // 直填暂存=载荷缺预置 atb90r=NULL 行不进暂存网格(ui491 g1 实弹残行)
    loadTdaa();
    loadAtb904Opts(); // atb904 表单下拉候选拉取(旧 jsid_atb904 FilteringSelect 同义)
    loadUnitagrCodes(); // 批7 码表接线(网格 fmtCol+表单 select options 同源)
  }

  WB.pages.unitagr = {
    template: `
      <div class="page">
        <el-tabs v-model="st.tab" @tab-change="onTab">
        <el-tab-pane name="tdaa" label="新签协议申请">
          <el-table :data="st.tdaa.rows" size="small" border :height="tH(340)" highlight-current-row @current-change="pickTdaa">
            <!-- 单402: 补显示内容(用户直令 2026-12-15) 8→14 列——旧面无网格(形态改铸),
                 列语义锚=旧 qs_1 弹窗(单位名称/协议编号/协议类别)+协议信息 FieldSet
                 (atb906/90b)+底部经办三件(aae013/019/036); aab004 列本体在 PG tb90
                 (tb90Store.ds.js :388 同载), 端点 SELECT * 实测全返回, 纯前端补显 -->
            <!-- 批7 码表接线: 列注置列外(批1 注释课)·共享 v-for 成员门=非注册列 varr 零变 -->
            <el-table-column v-for="c in ['atb900','aab004','atb903','atb904','atb905','atb906','atb907','atb90a','atb90b','atb90r','aae100','aae013','aae019','aae036']" :key="c" :prop="c" :label="zh(c)" min-width="90" :formatter="fmtCol"/>
            <!-- 单475 批2 可选时刻列: 行源=iquery tb90Store 全行(tb90 aae036 930/930 全非空·ISO T 串; 基列 aae036 fmtCol 截 yyyy-MM-dd=批1 518 裁定维持)·固定栅最小开关形 -->
            <el-table-column v-if="st.tdaa.ts" prop="aae036__ts" min-width="150" show-overflow-tooltip :label="zh('aae036__ts')" :formatter="tsFmt"/>
          </el-table>
            <wb-pager :page="st.tdaa.page" :page-size="st.tdaa.pageSize" :total="st.tdaa.total" @change="(p, s) => loadTdaa(p, s)"/>
            <el-checkbox v-model="st.tdaa.ts" style="margin-left:10px">时刻列</el-checkbox><!-- 单475 批2 最小开关(会话级) -->
          <!-- 单407 件1: 单位绑定恢复(旧 qs_aab004 QuickSearch 单位检索→doSelectAb01) -->
          <el-form inline size="small" @submit.prevent>
            <el-form-item label="单位">
              <el-input v-model="st.tdaa.ab.q" placeholder="单位名称" style="width:150px" @keyup.enter="searchAb"/>
              <wb-dsf-tip menu="人才派遣管理›单位协议管理›新签单位协议申请" page="td/a/a tdaa_cont" area="单位基本信息" btn="单位检索"
                note="旧 qs_aab004 QuickSearch(configId=azaa_ab01·FROM V_AB01 and lv=1 一级单位)→doSelectAb01 载 ab01Store 绑定 aab001/aab004/aab00a">
                <el-button :loading="st.tdaa.ab.busy" @click="searchAb">查单位</el-button>
              </wb-dsf-tip>
              <span v-if="st.tdaa.ab.sel" style="margin-left:8px">{{ st.tdaa.ab.sel.aab004 }}<template v-if="st.tdaa.ab.sel.aab00a">({{ st.tdaa.ab.sel.aab00a }})</template></span>
            </el-form-item>
          </el-form>
          <el-form inline size="small" style="margin-top:6px" @submit.prevent>
            <!-- atb904 onChange 挂重复签约门(旧 :28 dojo.connect jsid_atb904 onChange→doCheckAtb904);
                 atb904=下拉(旧 jsid_atb904 FilteringSelect 同义·码域 01-05), 余列裸输入 -->
            <!-- 批7 码表接线: 表单域旧 FilteringSelect(tdaa_cont.jsp:125 atb904/:364 atb90r/
                 :167 atb90y lemis_codelist 亲读)→el-select 忠实修复; 共享 v-for 拆段=批5
                 取严规则(同槽 v-if 双标签形会被 dyn-input 槽压回缺翻译故拆) -->
            <el-form-item v-for="c in TB90_SEL" :key="c" :label="zh(c)">
              <el-select v-if="c === 'atb904'" v-model="st.tdaa.form[c]" style="width:110px" @change="onAtb904Change()">
                <el-option v-for="o in st.tdaa.atb904Opts" :key="o.v" :label="o.t" :value="o.v"/>
              </el-select>
              <el-select v-else-if="c === 'atb90r'" v-model="st.tdaa.form[c]" style="width:110px">
                <el-option v-for="o in UOPTS.ATB90R" :key="o.v" :label="o.v+'-'+o.zh" :value="o.v"/>
              </el-select>
              <el-select v-else v-model="st.tdaa.form[c]" style="width:110px">
                <el-option v-for="o in UOPTS.ATB90Y" :key="o.v" :label="o.v+'-'+o.zh" :value="o.v"/>
              </el-select>
            </el-form-item>
            <el-form-item v-for="c in TB90_INP" :key="c" :label="zh(c)">
              <el-input v-model="st.tdaa.form[c]" style="width:100px"/>
            </el-form-item>
          </el-form>
          <el-form inline size="small" @submit.prevent>
            <!-- 批7 码表接线: 审核类型/标志旧 FilteringSelect(tdaa_cont.jsp:425 atb911/:439
                 atb912 lemis_codelist 亲读·tb91 数据域 104070/104070 全中)→el-select -->
            <el-form-item label="审核类型"><el-select v-model="st.tdaa.au.atb911" style="width:110px">
              <el-option v-for="o in UOPTS.ATB911" :key="o.v" :label="o.v+'-'+o.zh" :value="o.v"/>
            </el-select></el-form-item>
            <el-form-item label="审核标志"><el-select v-model="st.tdaa.au.atb912" style="width:110px">
              <el-option v-for="o in UOPTS.ATB912" :key="o.v" :label="o.v+'-'+o.zh" :value="o.v"/>
            </el-select></el-form-item>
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
            <wb-dsf-tip menu="人才派遣管理›单位协议管理›新签单位协议申请" page="td/a/a tdaa_cont" area="当前缴费比例" btn="附件管理"
              note="东软 tdaa_cont.jsp:399 jsid_upload→tdaa_cont.js:331-353 doFile: 门=行 atb900 空「无可操作数据!」(半角!:346·与 doDel:212 全角！字节分态)→弹 azaa_dialog_filelist(600×900·keyValue=atb900/tableName=TB90); 新=只读列示腿先行(REQ-azaa_dialog_filelist-query+sort:id asc 承载形差异)·grid 五列 verbatim(fixed fileup/filestyle+aae019/020/036); 不搬三键呈报候裁: 上传=azaaFileService.do uploadbdfj 新端点缺/下载=azaaFileAjax 文件体 printTemp 未迁/删除=REQ-azaa_dialog_filelist-save 在役但写腿候裁(单文⑩零写腿前提); 预览支=doShow azaaFileAjax 取图文件体缺→恒占位框(旧 decomentPhoto 默认占位同义)">
              <el-button @click="openFl">附件管理</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›单位协议管理›新签单位协议申请" page="td/a/a tdaa_cont" area="当前缴费比例" btn="删除"
              note="东软 btn_del→tdaa_cont.jsp:404 →tdaa_cont.js:172-212 doDel: confirm「该操作不能回退，确定删除该派遣协议信息？」→tb90/tb91 deleteRow+tb93 条件查 saveWithOther 三 store 链→「删除成功!」+resetFormTb90; 新承载=REQ-tdaa_cont-tb90Store-Save 行 __state:deleted 三连发(tb93→tb91→tb90 主行殿后=可重入·承载形变申报)+newTdaa 归位+loadTdaa 网格即刷(单491 刀②)">
              <el-button type="danger" @click="tdaaDel">删除</el-button>
            </wb-dsf-tip>
            <el-button @click="newTdaa">清屏</el-button>
          </el-form>
          <el-dialog title="结算单元 (tb93)" v-model="st.tdaa.tb93.open" width="700px">
            <el-table :data="st.tdaa.tb93.rows" size="small" border max-height="220" highlight-current-row @current-change="pickTb93">
              <el-table-column v-for="c in ['atb930','atb931','atb900','bbb002','atb932']" :key="c" :prop="c" :label="zh(c)" min-width="90"/>
            </el-table>
            <el-form inline size="small" @submit.prevent>
              <el-form-item v-for="c in ['atb931','atb900','bbb002','atb932','atb933']" :key="c" :label="zh(c)">
                <el-input v-model="st.tdaa.tb93.form[c]" style="width:120px"/></el-form-item>
              <el-button type="success" @click="saveTb93">保存</el-button>
              <wb-dsf-tip menu="人才派遣管理›单位协议管理›新签单位协议申请" page="td/a/a tdaa_dialog_tb93" area="结算单元信息" btn="同步结算单元名称"
                note="PROC PKG_SYNCHR_UPDATE.PRC_变更结算单元名称 (tb93/tc93/tc90 三表同改, 069 波 golden 实证)">
                <el-button type="warning" @click="syncTb93">同步结算单元名称</el-button>
              </wb-dsf-tip>
            </el-form>
          </el-dialog>
          <!-- 单544 C22: 附件管理弹窗(旧 azaa_dialog_filelist.jsp 左 60% 材料列表+右 40% 图片预览
               →EP 上下两段承载形差异; TitlePane title verbatim :25/:48; grid 五列 verbatim :27-35;
               四键=删除/下载/上传三键不搬呈报候裁(入口键 tip 申报)·关闭+上一条/下一条落) -->
          <el-dialog title="附件管理" v-model="st.tdaa.fl.open" width="860px" append-to-body>
            <h4>上传附件材料列表</h4>
            <el-table :data="st.tdaa.fl.rows" size="small" border max-height="300" v-loading="st.tdaa.fl.busy"
              highlight-current-row @current-change="pickFl">
              <el-table-column type="index" width="44" label="#"/>
              <el-table-column prop="fileup" label="上传文件名" width="150"/>
              <el-table-column prop="filestyle" label="文件类型" width="75"/>
              <el-table-column prop="aae019" label="经办人" width="120"/>
              <el-table-column prop="aae020" label="经办机构" width="120"/>
              <el-table-column prop="aae036" label="经办日期" width="120"/>
            </el-table>
            <div style="margin-top:8px">
              <el-button size="small" @click="flUp">上一条</el-button>
              <el-button size="small" @click="flDown">下一条</el-button>
              <el-button size="small" @click="st.tdaa.fl.open = false">关 闭</el-button>
            </div>
            <h4>上传附件图片预览</h4>
            <div style="width:318px;height:450px;border:1px solid #dcdfe6;display:flex;align-items:center;justify-content:center;color:#909399;font-size:12px;text-align:center">
              <div v-if="st.tdaa.fl.sel">
                {{ st.tdaa.fl.sel.fileup }}<br/>预览通道候裁(旧 azaaFileAjax 文件体服务未迁·占位框=旧 decomentPhoto 默认同义)
              </div>
              <div v-else>无选中附件</div>
            </div>
          </el-dialog>
          <!-- 单407 件1: 单位选择弹窗(V_AB01 一级单位候选=ab01Store parentid=48零根同义集;
               列=旧 QuickSearch 可检索三字段 aab004/aab00a/aab00e + 键 aab001) -->
          <el-dialog title="单位选择" v-model="st.tdaa.ab.open" width="640px">
            <el-table :data="st.tdaa.ab.rows" size="small" border max-height="300" highlight-current-row @current-change="pickAb">
              <el-table-column v-for="c in ['aab004','aab00a','aab00e','aab001']" :key="c" :prop="c" :label="zh(c)" min-width="130"/>
            </el-table>
          </el-dialog>
        </el-tab-pane>
        <el-tab-pane name="tdab" label="协议续签/中止">
          <el-form inline size="small" @submit.prevent>
            <el-form-item label="单位名称"><el-input v-model="st.tdab.q.aab004__like" style="width:140px" @keyup.enter="loadTdab()"/></el-form-item>
            <!-- 批A3 查询条件 9 域补齐(label verbatim 旧 tdab_cont.jsp :52-:106·like 4 域+
                 codelist 3 域+经办日期区间 2 域; '<+'→lt+1day 同义转译) -->
            <el-form-item label="统一社会信用代码"><el-input v-model="st.tdab.q.aab998__like" style="width:170px" @keyup.enter="loadTdab()"/></el-form-item>
            <el-form-item label="单位编号"><el-input v-model="st.tdab.q.aab00a__like" style="width:110px" @keyup.enter="loadTdab()"/></el-form-item>
            <el-form-item label="经济类型"><el-select v-model="st.tdab.q.aab020" clearable filterable style="width:120px">
              <el-option v-for="o in tdabCodeOpts.AAB020" :key="o.v" :value="o.v" :label="o.v+' '+o.t"/>
            </el-select></el-form-item>
            <el-form-item label="法定代表人"><el-input v-model="st.tdab.q.aab013__like" style="width:100px" @keyup.enter="loadTdab()"/></el-form-item>
            <el-form-item label="法定代表人身份证号"><el-input v-model="st.tdab.q.aab014__like" style="width:160px" @keyup.enter="loadTdab()"/></el-form-item>
            <el-form-item label="协议类别"><el-select v-model="st.tdab.q.atb904" clearable filterable style="width:120px">
              <el-option v-for="o in tdabCodeOpts.ATB904" :key="o.v" :value="o.v" :label="o.v+' '+o.t"/>
            </el-select></el-form-item>
            <el-form-item label="经办日期"><el-date-picker v-model="st.tdab.q.d1" type="date" value-format="YYYY-MM-DD" style="width:130px"/></el-form-item>
            <el-form-item label="至"><el-date-picker v-model="st.tdab.q.d2" type="date" value-format="YYYY-MM-DD" style="width:130px"/></el-form-item>
            <el-form-item label="组别"><el-select v-model="st.tdab.q.aab00e" clearable filterable style="width:90px">
              <el-option v-for="o in tdabCodeOpts.AAB00E" :key="o.v" :value="o.v" :label="o.v+' '+o.t"/>
            </el-select></el-form-item>
            <wb-dsf-tip menu="人才派遣管理›单位协议管理›协议续签终/中止申请" page="td/a/b tdab_cont" area="单位派遣协议信息" btn="查询"
              note="GET REQ-tdab_cont-tb90Store-Q (atb90p='1' and atb90r='3' 预置 verbatim, 271 补条件行); 批A3 查询条件 9 域补齐(旧 form_1 :45-:108·like 4 域 __like 包含/codelist 3 域 等值/经办日期区间 __fx ge·lt '<+'→+1day 同义转译)">
              <el-button type="primary" :loading="st.tdab.busy" @click="loadTdab()">查询</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›单位协议管理›协议续签终/中止申请" page="td/a/b tdab_cont" area="查询条件" btn="清空条件"
              note="旧 jsp :119 btn_reset label=清空条件(查询键右邻位)·cont.js :33-35 doReset=form_1.reset() 仅复位不重查——新侧 resetTdaq q 10 域清空同义(单455 批B 补·勘微 482①行号勘正)">
              <el-button @click="resetTdaq">清空条件</el-button>
            </wb-dsf-tip>
          </el-form>
                              <wb-cols-panel v-if="!legacyOn()" :k="'unitagr|tdab' + '#0'" :all="tsAll('unitagr|tdab' + '#0', TDAB_COLS)" :def="TDAB_COLS"></wb-cols-panel>
<el-table v-if="!legSwap('unitagr|tdab', 0)" :data="st.tdab.rows" size="small" border :height="tH(340)" highlight-current-row @cell-click="onCellDet">
            <!-- 批7 码表接线: 列注置列外(批1 注释课)·#default span 点击承载改 @cell-click=
                 EP 列 #default 优先于 formatter(装饰性假翻防线)·热区 span 文字→整格=承载形变申报 -->
            <el-table-column v-for="c in colShow('unitagr|tdab' + '#0', TDAB_COLS)" :key="c" :prop="c" :label="zh(c)" min-width="90" :formatter="fmtCol"/>
            <!-- 单475 可选时刻列: v_ab01_tb90.aae036 承载 930/930 非零(pretui_b1_final)·默认隐藏勾选即显 -->
            <el-table-column v-for="c in tsCols('unitagr|tdab' + '#0', TDAB_COLS)" :key="c" :prop="c" :label="zh(c)" min-width="150" :formatter="tsFmt"/>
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
                    <wb-legacy-table v-if="legSwap('unitagr|tdab', 0)" :face="'unitagr|tdab'" :ti="0" :rows="st.tdab.rows" :height="tH(340)"></wb-legacy-table>

            <wb-pager :page="st.tdab.page" :page-size="st.tdab.pageSize" :total="st.tdab.total" @change="(p, s) => loadTdab(p, s)"/>
          <el-dialog title="续签申请 (xq)" v-model="st.tdab.xq.open" width="640px">
            <el-form inline size="small" @submit.prevent>
              <!-- 批7 码表接线: xq 表单 atb904/atb90w 旧 FilteringSelect(tdab_dialog_xq.jsp:121/
                   :201 lemis_codelist 亲读)→el-select; 共享 v-for 拆段=批5 取严规则;
                   atb90w 数据域 tb90 全空=旧 select 形复刻如实注 -->
              <el-form-item v-for="c in ['atb904','atb90w']" :key="c" :label="zh(c)">
                <el-select v-if="c === 'atb904'" v-model="st.tdab.xq.form[c]" style="width:110px">
                  <el-option v-for="o in tdabCodeOpts.ATB904" :key="o.v" :value="o.v" :label="o.v+' '+o.t"/>
                </el-select>
                <el-select v-else v-model="st.tdab.xq.form[c]" style="width:110px">
                  <el-option v-for="o in UOPTS.ATB90W" :key="o.v" :value="o.v" :label="o.v+'-'+o.zh"/>
                </el-select>
              </el-form-item>
              <el-form-item v-for="c in ['atb903','atb905','atb906','atb907','atb90a']" :key="c" :label="zh(c)">
                <el-input v-model="st.tdab.xq.form[c]" style="width:110px"/></el-form-item>
              <!-- 271 #16 ⑧': atb90y/atb90aa 联动件(旧 tdbb dialog doChangeAtb90y :202-214:
                   atb90y=='1'→atb90aa 启用必录; else→置空+禁用) -->
              <el-form-item label="是否代发工资">
                <el-select v-model="st.tdab.xq.form.atb90y" style="width:110px" :teleported="false"
                  @change="v=>{ if(String(v)!=='1') st.tdab.xq.form.atb90aa=''; }">
                  <el-option label="是" value="1"/><el-option label="否" value="0"/>
                </el-select>
              </el-form-item>
              <el-form-item label="代发情况">
                <!-- 批7 码表接线: atb90aa 旧 FilteringSelect(tdab_dialog_xq.jsp:169 lemis_codelist
                     亲读·tb92 数据域 159/160 命中)→el-select·271 联动 disabled 绑定保持 -->
                <el-select v-model="st.tdab.xq.form.atb90aa" style="width:110px"
                  :disabled="String(st.tdab.xq.form.atb90y||'')!=='1'">
                  <el-option v-for="o in UOPTS.ATB90AA" :key="o.v" :label="o.v+'-'+o.zh" :value="o.v"/>
                </el-select>
              </el-form-item>
              <wb-dsf-tip menu="人才派遣管理›单位协议管理›协议续签终/中止申请" page="td/a/b tdab_dialog_xq" area="协议信息" btn="提交到审核"
                note="REQ-tdab_dialog_xq-tb90Store-Update→tdabService.doContinue">
                <el-button type="primary" @click="tdbContinue">提交到审核</el-button>
              </wb-dsf-tip>
            </el-form>
          </el-dialog>
          <el-dialog title="终/中止申请 (zz)" v-model="st.tdab.zz.open" width="560px">
            <el-form inline size="small" @submit.prevent>
              <el-form-item label="解除日期"><el-input v-model="st.tdab.zz.form.atb90u" style="width:140px"/></el-form-item>
              <el-form-item label="解除原因"><el-input v-model="st.tdab.zz.form.atb90v" style="width:220px"/></el-form-item>
              <el-button type="primary" @click="tdbTerminate">提交到审核</el-button>
            </el-form>
          </el-dialog>
          <el-dialog title="协议详情" v-model="st.tdab.det.open" width="680px">
            <el-descriptions :column="3" border size="small">
              <!-- 批7 码表接线: det 值经 detVal 同源查表(atb904/atb90r/atb90y/aae100 等注册
                   字段显名·miss 保原值; 插值形=census 盲区如实申报) -->
              <el-descriptions-item v-for="c in ['atb900','aab004','atb903','atb904','atb905','atb906','atb907','atb90a','atb90r','aae100','atb909','atb90y']"
                :key="c" :label="zh(c)">{{ detVal(c) }}</el-descriptions-item>
            </el-descriptions>
          </el-dialog>
        </el-tab-pane>
        <el-tab-pane name="tdac" label="协议变更申请">
          <el-table :data="st.tdac.rows" size="small" border :height="tH(340)" highlight-current-row @current-change="pickTdac">
            <!-- 批7 码表接线: 列注置列外(批1 注释课) -->
            <el-table-column v-for="c in ['atb900','aab004','atb903','atb904','atb905','atb907','atb90r']" :key="c" :prop="c" :label="zh(c)" min-width="90" :formatter="fmtCol"/>
            <!-- 单475 批2 可选时刻列: 同 store tb90Store 全行(基列栅无 aae036=尾列为唯一显示位)·固定栅最小开关形 -->
            <el-table-column v-if="st.tdac.ts" prop="aae036__ts" min-width="150" show-overflow-tooltip :label="zh('aae036__ts')" :formatter="tsFmt"/>
          </el-table>
            <wb-pager :page="st.tdac.page" :page-size="st.tdac.pageSize" :total="st.tdac.total" @change="(p, s) => loadTdac(p, s)"/>
            <el-checkbox v-model="st.tdac.ts" style="margin-left:10px">时刻列</el-checkbox><!-- 单475 批2 最小开关(会话级) -->
          <el-form inline size="small" style="margin-top:6px" @submit.prevent>
            <!-- 批7 码表接线: TB92CHG 拆段=批5 取严律(同 v-for select/input 双臂互斥形会被 input 槽压回缺翻译); select 段锚=旧 tdac_cont.jsp:135/:141 FilteringSelect; 字段序承载形变如实申报 -->
            <el-form-item v-for="c in TB92_SEL" :key="c" :label="zh(c)">
              <el-select v-model="st.tdac.form[c]" style="width:120px"><el-option v-for="o in (c==='atb90y_' ? UOPTS.ATB90Y : UOPTS.ATB90AA)" :key="o.v" :label="o.v+'-'+o.zh" :value="o.v"/></el-select>
            </el-form-item>
            <el-form-item v-for="c in TB92_INP" :key="c" :label="zh(c)"><el-input v-model="st.tdac.form[c]" style="width:120px"/></el-form-item>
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
              <!-- 批7 码表接线: 列注置列外(批1 注释课) -->
              <el-table-column v-for="c in ['atb900','aab004','atb903','atb904','atb90r','aae100']" :key="c" :prop="c" :label="zh(c)" min-width="90" :formatter="fmtCol"/>
            </el-table>
          </el-dialog>
        </el-tab-pane>
      </el-tabs>
    </div>
    `,
    setup() {
      onMounted(onMountedAll);
      // 单475 可选时刻列(T3 批1): tdab wire=v_ab01_tb90Store_1→V_AB01_TB90 aae036 承载 930/930 非零
      // (bae036 面行零承载剔除·pretui_b1_final)。默认隐藏面板勾选即显·原列截纯刀零触碰。
      const TDAB_COLS = ["atb900", "aab004", "atb903", "atb904", "atb905", "atb907", "atb90r", "aae100"];
      const TS_POOL = { "unitagr|tdab#0": ["aae036__ts"] };
      const tsAll = (k, base) => base.concat(TS_POOL[k] || []);
      const tsCols = (k, base) => (TS_POOL[k] || []).filter(c => WB.colsOn(k, c, base));
      const tsFmt = (row, column) => { const v = row[String(column.property).slice(0, -4)]; return v ? String(v).replace("T", " ").slice(0, 19) : ""; };
      return { st, zh: WB.zh, TB90COLS, TB92CHG, TB92COPY, TDAA_GUARDS, XQ_COPY, TB90_SEL, TB90_INP, TB92_SEL, TB92_INP, tdabCodeOpts, UOPTS, fmtCol, detVal, loadTb93, loadTdaa, loadTdab, loadTdac, newTdaa, onAtb904Change, onCellDet, onMountedAll, onTab, openDet, openXq, openZz, pickAb, pickTb93, pickTdaa, pickTdac, resetTdaq, saveTb93, searchAb, syncTb93, tdaaSave, tdaaDel, tdacCommit, tdacQueryDlg, tdbContinue, tdbTerminate, api, TDAB_COLS, tsAll, tsCols, tsFmt, openFl, loadFl, pickFl, flUp, flDown };
    },
  };
})();
