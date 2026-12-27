/* 员工查询与调转页(单388 菜单重组·旧树 b 组「员工管理」查询/调转/终止侧): 原 query.js
   五混挂页机械切片——bl 调转整面(325 批)+bo 终止查询双击详情+b bc 弹窗域三件(jbxx/mod1/
   htbg·单313)+bt/bb 网格页签; 处理器 verbatim(work/ddcp_menu/split388.py)。
   深链接 ?tab=emplq&sub=bl 型。bt/bc/bb/bl/bo 旧页码与 8091 面一致(tdb 网格页族)。 */
(() => {
  const { reactive, computed, onMounted, onUnmounted } = Vue;
  const { api } = WB;
  const { ElMessage } = ElementPlus;

  const curYm = () => { const d = new Date();
    return String(d.getFullYear()) + String(d.getMonth() + 1).padStart(2, "0"); };

  /* 单468 续批 batch2(L50 emplq 37 行·bb/bc/bl/bo/bt 五面 layout-frozen 网格族+bo aab00e
     dyn12): EMPLQ_CODEFMT 字段→AA10 类目注册表+loadEmplqCodes 拉取登记 WB.codeFmt
     (special.js SPECIAL_CODEFMT 同形)。旧锚五 JSP cell renderType codelist lemis_codelist_*
     绑定亲读 2026-12-19: tdbb :107-126/tdbc :89-109/tdbl :88/:142/tdbo :56/:133/:135
     (atc97a label「档案审核状态」)/tdbt :94-96。PG aa10 19 类全在册实拍(AAA401-407 各 2/
     AAB00E 6/AAC004 2/ATB904 5/ATB90R 5/ATC909 3/ATC90A 3/ATC90F 3/ATC90G 2/ATC90H 4/
     ATC90K 15/ATC937 5/ATC97A 3 行·零数据侧缺口)。/codes 白名单 18 类已在册直用+
     ATC97A 随批扩面(WorkbenchController 468 batch2 注)。消费=bt/bc/bb/bl/bo 主网格+
     bl 穿梭网格 :formatter="fmtCol" 统一收割(special 批1 同法); 未登记字段原值直显零触碰。 */
  const EMPLQ_CODEFMT = {
    aaa401: "AAA401", aaa402: "AAA402", aaa403: "AAA403", aaa404: "AAA404",
    aaa405: "AAA405", aaa406: "AAA406", aaa407: "AAA407", aac004: "AAC004",
    atb904: "ATB904", atb90r: "ATB90R", atc909: "ATC909", atc90a: "ATC90A",
    atc90f: "ATC90F", atc90g: "ATC90G", atc90h: "ATC90H", atc90k: "ATC90K",
    atc97a: "ATC97A", atc937: "ATC937", aab00e: "AAB00E",
  };
  const ECMAPS = {};
  for (const f in EMPLQ_CODEFMT) ECMAPS[f] = reactive({});
  async function loadEmplqCodes() { // AA10 正本拉取(逐族成功才覆写·失败保原码直显不白屏)
    const _maps = ECMAPS; for (const f in _maps) WB.codeFmt[f] = _maps[f]; // 先注册后填(批8 同族刀·513 候勘件裁决扩围六站): 首渲读 reactive proxy 建 get 依赖, 键填触发重渲自动翻——尾行注册形=自动载入早于拉取完成即 raw 定格(批7 r6 课)
    const cats = [...new Set(Object.values(EMPLQ_CODEFMT))];
    for (const cat of cats) {
      try {
        const rows = await api.wb("/codes?category=" + encodeURIComponent(cat));
        if (!rows || !rows.length) continue;
        for (const r of rows)
          for (const f in EMPLQ_CODEFMT)
            if (EMPLQ_CODEFMT[f] === cat) ECMAPS[f][String(r.aaa102)] = r.aaa103;
      } catch (e) { /* 拉取失败: 原码直显 */ }
    }
  }

  // 单470 批2: bc 面日期纯化分流(裁定=f9 518 验收条8 显示层截 yyyy-MM-dd 复刻旧 91 契约
  // DateDisplayFormatter 默认)·BC_DATE_COLS=col_ledger bc 面 26 名(need_purify 24+
  // cand aae036/atc921 同刀)·面级分流=column.className==="bc"(主网格列 :class-name=t.key
  // 随刀加·bl 穿梭网格无 class-name=undefined 走 WB.fmtCol 原形零变·bt/bb/bo 面带类名但
  // dispatch 不命中=原形零变=批3 界勿提前罩)·默认列集显示面触发=atc90b/c/d/aae036 四列
  // (余 22 名=colShow 可选列勾选即罩)·可逆=setup return 还原 fmtCol 为 WB.fmtCol+删主网格列 class-name 即回批1 普查态。
  const BC_DATE_COLS = ["aac006", "aac006_", "aac181", "aac184", "aac185", "aaa801",
    "aae036", "atc921", "atc90ab", "atc90ab_", "atc90ac", "atc90ac_", "atc90ae",
    "atc90ae_", "atc90ak", "atc90ak_", "atc90al", "atc90al_", "atc90b", "atc90b_",
    "atc90c", "atc90c_", "atc90d", "atc90d_", "atc90j", "atc90q"];
  const fmtCol = (row, column, cellValue) =>
    column.className === "bc" && BC_DATE_COLS.includes(column.property)
      ? (cellValue == null || cellValue === "" ? "" : String(cellValue).slice(0, 10))
      : column.className === "bb" && BB_DATE_COLS.includes(column.property)
        ? (cellValue == null || cellValue === "" ? "" : String(cellValue).slice(0, 10))
        : column.className === "bl" && BL_DATE_COLS.includes(column.property)
          ? (cellValue == null || cellValue === "" ? "" : String(cellValue).slice(0, 10))
          : column.className === "bo" && BO_DATE_COLS.includes(column.property)
            ? (cellValue == null || cellValue === "" ? "" : String(cellValue).slice(0, 10))
            : column.className === "bt" && BT_DATE_COLS.includes(column.property)
              ? (cellValue == null || cellValue === "" ? "" : String(cellValue).slice(0, 10))
              : WB.fmtCol(row, column, cellValue);
  // 单470 批4: bo/bt 面日期纯化分流(同 bc/bb/bl 形·518 裁定显示层截 yyyy-MM-dd)·BO=emplq|bo
  // 面 1 名·BT=emplq|bt 面 1 名·面级分流=className(:906 主网格 :class-name=t.key 现成)·
  // wire 实证=bo REQ-e5dfd051 aae036 iso_t×20/bt REQ-1a2f06e2 aae036 列在册(64 cols·行样
  // 本空·引擎 timestamp 列 iso 序列化恒形)·可逆=删两臂即回批3 态。
  // 单470 批3: bb/bl 面日期纯化分流(同 bc 形·518 裁定显示层截 yyyy-MM-dd)·BB=col_ledger
  // emplq|bb 面 22 名·BL=emplq|bl 面 17 名·面级分流=className("bb"主网格 :class-name=t.key
  // 现成·"bl"主网格现成+穿梭目标网格随刀补 :class-name="'bl'" 载体=三处注意①选形申报)
  // ·BEFORE 复拍 bb aae036 iso_t×10/bl aae036 iso_t×2 双端=wire 实证·bt/bo 面同名列
  // 走类名不命中=原形零变·可逆=删两臂+穿梭载体即回批2 态。
  const BB_DATE_COLS = ["aaa801", "aac181", "aac184", "aac185", "aae036", "aae136", "aae236", "aae336", "atb905", "atb906", "atb907", "atc90ab", "atc90ac", "atc90ae", "atc90ak", "atc90al", "atc90j", "atc90q", "atc9x2", "atc9x3", "atc9y2", "atc9y3"];
  const BL_DATE_COLS = ["aaa801", "aac181", "aac184", "aac185", "aae036", "atb905", "atb906", "atb907", "atb90u", "atc90ab", "atc90ac", "atc90ae", "atc90ak", "atc90al", "atc90j", "atc90q", "bae036"];
  const BO_DATE_COLS = ["aae036"];
  const BT_DATE_COLS = ["aae036"];
  // 单475 批2(B 层恒形·普查件 9af87a7/f9 五裁照准): 可选时刻列={col}__ts 虚拟键=同 wire 值
  // 第二显示槽(用户裁定「有些经办时间的时分秒有用」·桥 claimed 20261220-475)。TS_ADD=本页
  // CUT 面→__ts 键集(pretui_b2_final.json 34 行 B 层 CUT 为准·bt 双列含 atc90i 低承载
  // 23/2365 批复②披露)·基列在才入池=wire 漂移防御; 默认隐藏勾选即显(savedShow 交集形·
  // 面板/表头标签走 WB.zh __ts 特化 field-zh.js:2061 零动); fmtDT=api.fmtDT 包装(批1 共享件
  // api.js:119)·fmtCol/默认集/pickDef 零动·expCols 过滤虚键(allCols 直出会带虚键空值)。
  const TS_ADD = { bt: ["aae036__ts", "atc90i__ts"], bc: ["aae036__ts"], bb: ["aae036__ts"], bl: ["aae036__ts"], bo: ["aae036__ts"] };
  const fmtDT = (row, column, cellValue) => api.fmtDT(cellValue);

  const TABS = [
    { key: "bt", label: "应发工资花名册核对", page: "派遣工资 tdbt_cont", sort: "aae036",
      note: "TC93_CHECK 核对视图(ALIVE); PRC_工资花名册前台在册; 结算单元下拉+所属年月预填=旧面同款(299 池② I014 P4: 旧 qs_atb930 单元弹窗非 leader 按 zzz011 收敛→下拉走 /wb/settle-units?zzz011 视图基查, leader 全量=旧 1=1 同款; 旧 resetForm :33 jsid_atc931 预填当前月用户可清; PRC 过程腿=池④ I014 P3 维持)",
      q: "REQ-1a2f06e2d2ee47e1a17556dac89dc466",
      fields: [{ col: "atb930", label: "结算单元", kind: "unit", unitFilter: "leader" }],
      preset: { col: "atc931", val: "@curYm" } },
    { key: "bc", label: "员工信息变更申请", page: "员工信息查询 tdbc_cont", sort: "aae036",
      note: "V_TC90_TC90LIST 待审合同镜像(旧 tdbc 主网格 v_tc90_tc90listStore 同款, 152 pin); saveUpdate/changeJbxx 路由在网关; 非 leader 固定过滤 zzz011=本经办人(299 池② I005 P4: 旧 doQuery :163-168 con zzz011 活过滤→__fx 绑参, leader 时不挂)",
      q: "REQ-tdbc_cont-tc90Store-Q", store: "v_tc90_tc90listStore",
      // 单409w4(B1): 显式列预设=旧网格 27 列序 verbatim(tdbc_cont.jsp:83 grid_1 cells·397 冻结对
      // emplq|bc 同源 old_seq)——姓名 aac003=旧首数据列(:85)+doFormatter 蓝链入口(tdbc_cont.js
      // :183-185)→弹窗 12-tdbc:61。原无 cols=新模式默认 allCols.slice(0,12) 行键序意外形(395 实拍
      // 12 列如实记录·姓名不在)→蓝链默认态不可达; 列集形变申报: 新默认 12 列→旧 27 列序。
      cols: ["aac003", "aac002", "aac004", "atb90r", "aab004", "aab004_1", "atb904", "atc909", "atc90a", "atc90f", "atc90b", "atc90c", "atc90d", "atc90e", "atc90g", "atc90h", "aaa401", "aaa402", "aaa403", "aaa404", "aaa405", "aaa407", "aaa406", "aae013", "aae019", "aae020", "aae036"],
      fixed: [{ c: "zzz011", o: "eq", oper: true, leaderOnly: true }] },
    { key: "bb", label: "合同终止或解除申请", page: "员工信息查询 tdbb_cont", note: "V_TC90 全量合同宽视图(旧 tdbb 主网格 v_tc90Store 同款, 152 pin); 页名恢复旧登记(09册裁决①, 原「新增员工信息申请」系同族页名错挂); 网关无 tdbbService 定制路由", sort: "aae036",
      q: "REQ-tdbb_cont-tc90Store-Q", store: "v_tc90Store" },
    { key: "bl", label: "变更结算单元调转", page: "员工信息查询 tdbl_cont", note: "TC90 合同行选人调转(旧 tdbl 主网格 tc90Store_old 同款; 原 TB93 路由系候选序错位已修); 归档路由 tdblService.archiveForTransfer 在网关; 调转操作整面=325 批 I009 P4(穿梭四键+提交到审核: 穿梭四门+confirm「是否确定调转？」+atb913 拼串两形+atb900='旧;新'分号串+REQ-047bd90c→archiveForTransfer+alert verbatim=tdbl_cont.js :64-119; 调转前单元必选门「请先选择原结算单元!」=旧 doQueryTc90ForOld :236; 空选自动查=旧 doSelectTb93Old :218-229 同构; TB91 申请信息面板 4 字段全只读=旧 jsp :173/:179/:187/:193 readonly 同形; hql V_AB01_TB93 atb931 无 registry REQ→下拉行同源 atb931=通路替换申报)", sort: "aae036",
      q: "REQ-3d16cfb28ee6419a821b1b43f255eb0a", store: "tc90Store_old",
      fields: [{ col: "atb930", label: "调转前结算单元", kind: "unit", unitFilter: "leader" }] },
    { key: "bo", label: "劳动合同终止查询", page: "员工信息查询 tdbo_cont", note: "V_TC90_ZZ 终止合同宽视图(旧 tdbo 主网格同款; 原 V_TC90 路由=全量合同含待审, 候选序错位已修)", sort: "aae036",
      q: "REQ-e5dfd051a90e4de8ac84804906cc3d59", store: "v_tc90_zzStore" },
  ];

  const st = reactive({ tab: "bt", grids: {}, units: [], unitsBusy: false, unitsLoaded: null, blSel: [],
    // 单313 I010/I005 bo/bc 弹窗域状态: bod=tdbo 双击详情(jbdb_dialog_detail 整面只读)·jbx=jbxx 直改 AC01·
    // mod1=基本信息变更审核申请·htb=合同信息变更审核申请(106 字段 7 FieldSet 双轨)
    bod: { open: false, busy: false, row: {}, tb93: {}, note: "", fls3: false },
    jbx: { open: false, busy: false, form: {}, saved: "" },
    mod1: { open: false, busy: false, form: {}, atb913: "" },
    htb: { open: false, busy: false, form: {}, atb913: "", leader: false } });
  TABS.forEach(t => { st.grids[t.key] = { rows: [], allCols: [], show: [], busy: false, page: 1, total: 0, pageSize: 10, sel: null,
    f: t.preset ? { col: t.preset.col, val: t.preset.val === "@curYm" ? curYm() : t.preset.val, mode: "eq" } : { col: "", val: "", mode: "eq" }, // 预置快捷条件(152: hdd/lx dstatus='1'; 299: bt atc931/dag ksny @curYm=旧 resetForm/page_init 预填当前月, 用户可清; 303: tdhaa aae002 费用清单月预填当前月=旧 page_init :7 同款)
    fv: {}, // fields 专用输入面(299): {col: 值} — unit 下拉/month/text
    adv: { join: "and", rows: (t.advPreset || []).map(r => ({ c: r.c, o: r.o, v: "" })) }, filterable: [] }; });  // f=快捷条件; adv=高级组合条件(join=and/or; 303: tdhaa2 advPreset 预置六条件行=旧 form_2 六字段操作符预选, 值空用户填值即查); allCols=物理全池(显示/字段勾选), filterable=store 元数据白名单(过滤下拉, 防元数据缺列静默空转); sel=当前选中行(303: dab 编辑/fy96 钻取选行依赖=旧 setGridRowClickSelect 同构)
  // 操作符标签(单301 T1.1: like 回旧形=包含 %v%, 新增 rlike=前缀 v%——旧 DataStore.js
  // :174/:178 两形; rlike 进下拉+条件导入白名单)
  const OPS = { eq: "等于", ne: "不等于", like: "包含", rlike: "前缀", gt: "大于", ge: "大于等于", lt: "小于", le: "小于等于" };
  // page 参数接 QueryExecutor 原生分页(10 行/页, 主键升序); wb-pager 标准件翻页
  // 条件装配抽件(295 T3): 查询与导出共用同条件(导出=同 store 同条件→同结果行语义)
  // 299: fields 专用输入面值→等值参数; fixed→__fx 固定过滤组(服务端绑参, 不可清)
  function buildQ(k) {
    const t = TABS.find(x => x.key === k);
    const g = st.grids[k];
    const q = {};
    if (g.f.col && g.f.val) q[g.f.mode === "like" ? g.f.col + "__like" : g.f.col] = g.f.val;
    // 时间倒序默认(用户口径'查询按时间倒序最新在前'); 无时间列页签(hq/dag)保持主键升序
    // 单311 多键真形收编: t.sort 逗号分键逐键过列元数据(全键在册才下发·单键行为不变); t.order 逐位方向缺省 "desc"
    if (t.sort) {
      const ks = t.sort.split(",").map(s => s.trim()).filter(Boolean);
      if (!g.allCols.length || ks.every(c => g.allCols.includes(c))) { q.sort = t.sort; q.order = t.order || "desc"; }
    }
    // 高级组合条件 __f{i}c/o/v + __join(后端括号成组, 与快捷条件 AND 外层结合)
    const adv = g.adv.rows.filter(r => r.c && r.v !== "");
    adv.forEach((r, i) => { q["__f" + i + "c"] = r.c; q["__f" + i + "o"] = r.o; q["__f" + i + "v"] = r.v; });
    if (adv.length) q.__join = g.adv.join;
    // fields 专用输入面(299): 有值即等值参数(QueryExecutor 绑参)
    (t.fields || []).forEach(fd => { const v = g.fv[fd.col]; if (v !== undefined && v !== null && v !== "") q[fd.col] = String(v); });
    // fixed 固定过滤(299 池②): 旧页硬拼/活过滤→__fx; leaderOnly=isLeader() 不挂(旧 isLeader 分支), oper=当前经办人 aae011
    if (t.fixed) {
      const fx = [];
      t.fixed.forEach(fd => {
        if (fd.leaderOnly && api.isLeader()) return;
        fx.push({ c: fd.c, o: fd.o || "eq", v: fd.oper ? String(api.store.oper.aae011 || "") : fd.v });
      });
      const fxOk = fx.filter(r => r.v !== "");
      if (fxOk.length) q.__fx = JSON.stringify(fxOk);
    }
    // 旧页主网格 store 直通: interactions.json 候选序=JSP ds.js include 序, 多 store 页会
    // 命中未用 store(bo/bl/lx/tdhaa 四页甄别实证 2026-12-04), 页签显式 pin 旧网格实体
    if (t.store) q.store = t.store;
    return q;
  }
  // 结算单元下拉数据(299 fields kind=unit): unitFilter=leader→非 leader 走视图基查 zzz011 收敛
  // (/wb/settle-units?zzz011=经办, 旧 QuickSearch configId=tb93 @value 同源), leader 全量
  async function loadUnits(k) {
    const t = TABS.find(x => x.key === k);
    const needLeader = (t.fields || []).some(f => f.unitFilter === "leader") && !api.isLeader();
    const sig = needLeader ? ("z:" + api.store.oper.aae011) : "all";
    if (st.unitsLoaded === sig) return;
    st.unitsBusy = true;
    try {
      st.units = await api.wb("/settle-units" + (needLeader ? "?zzz011=" + encodeURIComponent(api.store.oper.aae011) : ""));
      st.unitsLoaded = sig;
    } catch (e) { /* 保底空表 */ }
    st.unitsBusy = false;
  }
  function load(k, page, size, auto) { // auto=进页首载(:647 tab-change/深链·388 课通用行为)
    const t = TABS.find(x => x.key === k);
    const g = st.grids[k]; g.page = page || 1;
    // fields unit 下拉数据先行(325 run1 课: bl 门拦查询不拦下拉装载——units 空则下拉无选项)
    if (t.fields && t.fields.some(f => f.kind === "unit")) loadUnits(k);
    // bl 必选门(325 批 I009 P4): 旧 doQueryTc90ForOld :235-237 verbatim「请先选择原结算单元!」
    // (半角叹号; atb930 空→showMsg 拦查询) — fields unit 下拉选值后 buildQ 等值参数 atb930=旧
    // con "  atb930="+atb930(:239 两空格拼串同效)
    if (k === "bl" && !g.fv.atb930) { ElMessage.error("请先选择原结算单元!"); return; }
    // 必录门(299 I035 P4): 旧 form_1.validate() 拦「请校验必录项!」(旧 tddag_cont.js:37-39 文案逐字)
    if (t.fields) {
      const miss = t.fields.filter(f => f.required && (g.fv[f.col] === undefined || g.fv[f.col] === null || g.fv[f.col] === ""));
      if (miss.length) { ElMessage.error("请校验必录项!"); return; }
    }
    // 单459: bt 查询前置 PRC(旧 tdbt_cont.js doQuery :46-72 两段串行形·census §四要素1 四件 458 全格采认):
    // 先 POST /proc/PKG_工资发放.PRC_工资花名册前台 三参裸键名(huamingceQiantai params 直取 :435-437
    // ·旧 paraIn [atb930,atc931,aae011] 位置参→新具名等义·'' 同 Oracle null 形传 null 防 ::numeric
    // 22P02 非忠实)·aae011=登录态(旧 getUserInfo()["aae011"] 等价 store.oper)·atb930=单元下拉(fv)
    // ·atc931=年月框(快捷条件 f 预填 @curYm 用户可清=旧 jsid_atc931 同); appCode==1 才发起 REQ 刷
    // 网格(api.proc resolve=appCode!==1 抛 e.result 带 errMsg)·-1 弹 errMsg 阻断·网格旧数据维持
    // (要素3·旧 :55-59 MessageBox.alert+return 等价)。翻页(load 带 page)不走 PRC=旧网格翻页不重跑过程。
    const run = () => {
    if (size || !g.pageSize) g.pageSize = size || 10; g.busy = true;
    const q = Object.assign(buildQ(k), { page: String(g.page), pageSize: String(g.pageSize) });
    const tag = api.seqTag(g); // 单452 M16 窄化: 序号令牌·busy 复位归新请求管
    api.iquery(t.q, q).then(r => {
      if (api.isStale(g, tag)) return; // 单452 硬序: stale 判置 then 体首行·慢响应丢弃不触回填
      g.rows = r.rows || [];
      g.total = r.totalCount || 0;
      // 字段可配置(用户口径'员工信息查询缺太多字段'): 行数据本就全字段(SELECT *), 只裁显示面
      if (g.rows.length) g.allCols = Object.keys(g.rows[0]);
      g.filterable = (r.cols && r.cols.length ? r.cols : g.allCols); // 元数据白名单(响应 cols)
      g.allCols = g.allCols.concat((TS_ADD[t.key] || []).filter(s => g.allCols.includes(s.slice(0, -4)))); // 单475 批2: 可选时刻列虚键入池(基列在才加·后置防污 filterable·默认不在 saved/def=隐藏)
      // 单397 双模式(案B 分模式记忆): 分键 wb.qcols.<k>/wb.qcols.legacy.<k> 互不覆盖;
      // 仿旧预设=WB.LAYOUT 冻结旧列序(供数硬门过对面)∩可用列, 未冻结面回落 defCols(TABS cols→前12)如实申报
      const lg397 = WB.layoutState.mode === "legacy";
      g.show = WB.layoutKit.savedShow(k, g.allCols, lg397, lg397 ? legacyCols(k, g) : defCols(t, g));
      if (!g.show.length && g.allCols.length) g.show = defCols(t, g);
      g.busy = false;
    }).catch(e => { if (api.isStale(g, tag)) return; ElMessage.error(e.message); g.busy = false; }); // 单452: stale 失败不弹错
    };
    // 挂载首载(auto)不走 PRC=旧 page_init 只预填不跑 doQuery(r5 课: 挂载 PRC(null)→-1 进页弹错非忠实)
    if (k === "bt" && !page && !auto) {
      // 单468 批6 扩充令③(f9 转发用户终裁批准落刀·候用户①销·503 有意差异④销项): bt 前端
      // 必录门=恢复旧侧 validate 先拦形——旧 tdbt_cont.js doQuery :45 form_1.validate() 失败
      // 支 :69-71 showMsg「请校验必录项！」全角叹号 verbatim(三份镜像亲读同文)·必录集=
      // tc93_checkStore.ds.js nullable=false 表单可见二件 atb930(结算单元)/atc931(所属年月
      // ·resetForm :9 预填当前月用户可清·清空即触发旧门同形)。旧序=validate 先拦→PRC→REQ,
      // 门置 PRC 前=序忠实; 纯前端拦截 PRC 不发=写路径/数据契约零涉(批6 红线①)。页内 :142
      // 通用必录门(tddag 锚·半角·只吃 fields.required)不覆盖 atc931 故 bt 专属门分立, 文案
      // 标点随 tdbt 旧实文全角=两门并存如实注。探针 PE 门腿随批。
      const ym = (g.f.col === "atc931" ? g.f.val : g.fv.atc931);
      if (!g.fv.atb930 || !(ym || "").trim()) { ElMessage.error("请校验必录项！"); return; }
      g.busy = true;
      api.proc("PKG_工资发放.PRC_工资花名册前台", {
        aae011: api.store.oper.aae011,
        atb930: g.fv.atb930 ?? null,
        atc931: (g.f.col === "atc931" ? g.f.val : g.fv.atc931) || null
      }).then(() => { run(); }).catch(e => { ElMessage.error(e.message); g.busy = false; }); // -1 errMsg 阻断(要素3)
      return;
    }
    run();
  }
  function clearF(k) {
    const g = st.grids[k]; g.f = { col: "", val: "", mode: "eq" };
    if (k === "bl") { // 旧 resetForm :292-317 verbatim: 全面板复位+tc90Store_old reset(:298-300
      blResetFace(); g.fv = {}; st.blSel = []; g.rows = []; g.total = 0; // 左网格静默清·不重查)
      blCodeLoad(); return;
    }
    load(k);
  }
  // 默认列族(303 I041 P4 列族漂移收敛): TABS 项 cols=旧网格列序 verbatim, 缺省=前 12 列(既有页签行为不变)
  function defCols(t, g) {
    if (t.cols) { const c = t.cols.filter(x => g.allCols.includes(x)); if (c.length) return c; }
    return g.allCols.slice(0, 12);
  }
  // ── 数据导出两件(295 T3·W8-#6 族: 旧主网格 toolbar export=1→unieap ExportManager
  // →lemis 定制 rpc /ria_pojo.do?method=export→LemisGridExportMgr CSV) ──
  // 空数据门前端拦(lemis/rpc.js:767-773 文案逐字); 服务端=后端分页拉全, 客户端=当前页已载行
  const EXPORT_EMPTY = "无可导出数据，请重新设置查询条件后再导出";
  function expCols(k) { return st.grids[k].allCols.filter(c => !c.endsWith("__ts")); } // 单475 批2: __ts 虚键不导出(基列全值本就在导出列·零信息损失)
  function expServer(k) {
    const t = TABS.find(x => x.key === k), g = st.grids[k];
    if (!g.total) { ElementPlus.ElMessage.warning(EXPORT_EMPTY); return; }
    const cols = expCols(k);
    api.exportCsv(t.q, buildQ(k), cols, cols.map(c => WB.zh(c)));
  }
  function expClient(k) {
    const g = st.grids[k];
    if (!g.rows.length) { ElementPlus.ElMessage.warning(EXPORT_EMPTY); return; }
    const cols = expCols(k);
    api.csvDownload(g.rows, cols, cols.map(c => WB.zh(c)));
  }
  // ═══ 单542 C16-C18: bo 页签三打印键(旧 tdbo_cont.js doPrint :143-178/doPrint1 :284-307/
  //     doPrintSY :310-318 同构·通道 /wb/report-pilot/static 同参替换 541 social 先例形) ═══
  function boPrint(r) { // C16 打印解除证明书(M22 89d166e1)
    if (!r) { ElementPlus.ElMessage.warning("请选择一条员工信息!"); return; } // 门1 verbatim 半角!(doPrint :177)
    if (!(String(r.atc909) === "01" || String(r.atc909) === "02")) {
      // 门2 verbatim 半角逗号半角!(doPrint :170——旧 count 本地计数=atc909∈{01,02} 才置 1·无服务端查询)
      ElementPlus.ElMessage.warning("合同终止尚未审核通过,不能进行打印!"); return;
    }
    // para verbatim "&zzid= "+zzid(doPrint :159 空格 quirk 复刻——URL 空格编码 %20·dispatch String trim 归真已兼容);
    // 死支不搬: keys 拼接/tj 死变量(:160)/606d8301 注释支(:163-168)
    window.open(`/wb/report-pilot/static?reportId=89d166e1-dca9-4b70-b56d-72079aa1d1d5&zzid= ${r.zzid}`, "a");
  }
  function boPrint1() { // C17 打印生活补助表(M22 2ce3db7c·恒首行 rows[0] 形=541 邻键先例)
    const row0 = st.grids.bo.rows[0];
    if (!row0) return; // 旧 getRow(store,0) 空集=undefined→getItemValue throw JS 异常无窗口(无门)·新静默 return 结果同形(申报)
    if (["10", "11", "12", "30", "40"].includes(String(row0.aac009))) {
      ElementPlus.ElMessage.warning("非农村户籍无法打印!"); return; // 一级门 verbatim 半角!(doPrint1 :286)
    }
    if (String(row0.atc90l) !== "1") {
      ElementPlus.ElMessage.warning("不享受失业金无法打印!"); return; // 二级门 verbatim 半角!(doPrint1 :290)
    }
    // para verbatim &atc900(doPrint1 :294)·7c962c01 注释支死支不搬(:298-300)
    window.open(`/wb/report-pilot/static?reportId=2ce3db7c-77ba-4208-abec-08a3c4d37bc3&atc900=${row0.atc900}`, "a");
  }
  function boPrintSY() { // C18 打印失业登记证明书(M22 9e445be4·零门恒首行 doPrintSY :310-318)
    const row0 = st.grids.bo.rows[0];
    if (!row0) return; // 旧空集 JS 异常无窗口同上(申报)
    window.open(`/wb/report-pilot/static?reportId=9e445be4-bc87-499c-9462-e4d09541f874&atc900=${row0.atc900}`, "a");
  }
  // 字段配置: 勾选即存 localStorage(wb.qcols.<页签>; 单397 仿旧模式=wb.qcols.legacy.<页签> 分模式记忆), 下次进入保持
  function saveCols(k) { localStorage.setItem(WB.layoutKit.qkey(k, WB.layoutState.mode === "legacy"), JSON.stringify(st.grids[k].show)); }
  function pickAll(k) { const g = st.grids[k]; g.show = [...g.allCols]; saveCols(k); }
  function pickDef(k) { // 恢复默认=复位本模式预设(仿旧=冻结旧列序·未冻结面回落 defCols)
    const lg = WB.layoutState.mode === "legacy";
    const g = st.grids[k];
    g.show = lg ? legacyCols(k, g) : defCols(TABS.find(x => x.key === k), g); saveCols(k); }
  // 单397 仿旧模式列预设: WB.LAYOUT 冻结旧列序∩可用列; 未冻结面回落 TABS cols(303 族)→前 12
  function legacyCols(k, g) {
    const p = WB.layoutKit.preset(k, g.allCols);
    if (p) return p;
    const t = TABS.find(x => x.key === k);
    const c = (t.cols || []).filter(x => g.allCols.includes(x));
    return c.length ? c : g.allCols.slice(0, 12);
  }
  // 模式切换即时重算已载网格列(不重发查询·绕必录门/必选门); setup 内 hook(onUnmounted 注销)
  function relayout397() {
    for (const t of TABS) {
      const g = st.grids[t.key];
      if (g && g.allCols && g.allCols.length) {
        const lg = WB.layoutState.mode === "legacy";
        g.show = WB.layoutKit.savedShow(t.key, g.allCols, lg, lg ? legacyCols(t.key, g) : defCols(t, g));
      }
    }
  }
  // 高级组合条件: 行间 且/或, 与快捷条件同时生效(且关系外层)
  function advAdd(k) { st.grids[k].adv.rows.push({ c: "", o: "eq", v: "" }); }
  function advDel(k, i) { st.grids[k].adv.rows.splice(i, 1); }
  function advClear(k) { st.grids[k].adv.rows = []; }
  function advCount(k) { return st.grids[k].adv.rows.filter(r => r.c && r.v !== "").length; }
  // 条件导出/导入(用户口径'条件支持导出保存, 将来可导入'): JSON 文件落地, 导入校验后套用并查询
  function condExport(k) {
    const g = st.grids[k], t = TABS.find(x => x.key === k);
    const data = { app: "rainbow-rcpq", kind: "query-conditions", version: 1,
      tab: k, label: t.label, exportedAt: new Date().toISOString(),
      quick: { col: g.f.col || "", mode: g.f.mode || "eq", val: g.f.val || "" },
      join: g.adv.join, rows: g.adv.rows.filter(r => r.c && r.v !== "") };
    const blob = new Blob([JSON.stringify(data, null, 2)], { type: "application/json" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "查询条件_" + t.label + "_" + new Date().toISOString().slice(0, 10) + ".json";
    a.click(); URL.revokeObjectURL(a.href);
    ElMessage.success("条件已导出 JSON 文件(含高级组合与快捷条件)");
  }
  function condPick(k) { document.getElementById("advFile" + k).click(); } // 动态 ref 不可用, getElementById(imports.js 同款)
  function condImportFile(k, ev) {
    const file = ev.target.files && ev.target.files[0];
    if (!file) return;
    ev.target.value = ""; // 清掉允许重选同一文件
    const rd = new FileReader();
    rd.onload = () => {
      try {
        const d = JSON.parse(rd.result);
        if (!d || d.kind !== "query-conditions" || !Array.isArray(d.rows)) throw new Error("不是本系统导出的条件文件");
        const g = st.grids[k];
        if (d.tab && d.tab !== k)
          ElMessage.warning("条件文件来自页签「" + (d.label || d.tab) + "」, 字段与当前页签不符的行将被忽略");
        const keys = Object.keys(OPS);
        const rows = d.rows.slice(0, 10)
          .filter(r => r && typeof r.c === "string" && typeof r.v === "string")
          .map(r => ({ c: r.c, o: keys.includes(r.o) ? r.o : "eq", v: r.v }));
        g.adv.rows = rows;
        g.adv.join = d.join === "or" ? "or" : "and";
        if (d.quick && typeof d.quick.col === "string") {
          g.f.col = d.quick.col; g.f.mode = d.quick.mode === "like" ? "like" : "eq"; g.f.val = String(d.quick.val || "");
        }
        load(k);
        ElMessage.success("已导入 " + rows.length + " 行组合条件并按其查询");
      } catch (e) { ElMessage.error("导入失败: " + e.message); }
    };
    rd.readAsText(file);
  }
  const bl = reactive({ newRow: null, newRows: [], newSel: [], atb913: "", codes11: [], codes12: [] });
  function blCodeLoad() { // 码表转译(旧 renderType codelist dataProvider 同源·ATB911/ATB912 白名单在册)
    if (!bl.codes11.length) api.codes("ATB911").then(v => bl.codes11 = lxOpts(v));
    if (!bl.codes12.length) api.codes("ATB912").then(v => bl.codes12 = lxOpts(v));
  }
  function blZh(arr, v) { // 「代码-名称」串转译显示(缺件原值回落)
    const it = (arr || []).find(x => x.v === v);
    return it ? (it.v + "-" + it.zh) : (v || "");
  }
  function lxOpts(arr) { // 单399 补(388 拆页 lxopts 块漏路由本页·blCodeLoad 引用未定义=ATB911/912 转译静默失效, ui397 run12 pageerror 实弹曝光); approval.js :556 opts 先例: "102-103"→{v,zh}(codes() 回 item 串数组) — finq.js:284 同文
    return (arr || []).map(it => { const i = it.indexOf("-"); return { v: i < 0 ? it : it.slice(0, i), zh: i < 0 ? it : it.slice(i + 1) }; });
  }
  function lxNow() { // 单490 补(388 拆页帮手丢失族第二例: :418/:428 两调用点本页零定义·全 static/ 定义唯 finq.js:325=finq 页私有→bl 提交 confirm then 首句 ReferenceError 被 :435 外层 catch 吞=静默无请求零写零提示·run2 步42 实弹; 旧 :78 getCurrentDBTime dateFormat 'yyyy-MM-dd' 对应=重写缺陷非忠实) — finq.js:325 定义形同文
    const d = new Date(); const p = n => String(n).padStart(2, "0");
    return d.getFullYear() + "-" + p(d.getMonth() + 1) + "-" + p(d.getDate()) + " "
      + p(d.getHours()) + ":" + p(d.getMinutes()) + ":" + p(d.getSeconds());
  }
  function blOldName() { // 调转前单元名称(旧 userStore.atc90x=doSelectTb93Old :222 选中行 atb931 同构:
    const u = st.units.find(x => String(x.atb930) === String(st.grids.bl.fv.atb930));
    return u ? u.atb931 : ""; // fields unit 行同源; 未选=""=登录上下文装载体 oper 无单元归属件差异申报)
  }
  function onUnitChange(k) { // bl 选中即查=旧 doSelectTb93Old :227 doQueryTc90ForOld() 自动查询同构
    blCodeLoad();
    if (k === "bl") load(k);
  }
  function onGridSelAll(k, rows) { // bl 左网格多选(旧 SelectionManager getSelectedRowIndexs 同构)
    if (k === "bl") st.blSel = rows;
  }
  function blToNew() { // 旧 doToNew :160-187 verbatim 门序: 同单元门(:164)先→new 门(:184)→选中门(:180)
    const atb930_new = bl.newRow ? bl.newRow.atb930 : "";
    const atb930_old = st.grids.bl.fv.atb930; // 旧 userStore.atb930=选中调转前单元(:221 同构)
    if (atb930_new && atb930_old && String(atb930_old) === String(atb930_new)) {
      ElMessage.error("无法在同一结算单元内调转!"); return;
    }
    if (atb930_new) {
      if (st.blSel.length > 0) {
        bl.newRows = bl.newRows.concat(st.blSel);
        const sel = st.blSel;
        st.grids.bl.rows = st.grids.bl.rows.filter(r => !sel.includes(r)); // 旧 deleteSelectedRows
        st.blSel = [];
      } else { ElMessage.error("请选择一条员工信息!"); return; } // 旧 :180 半角叹号
    } else { ElMessage.error("请选择调转后的结算单元!"); return; } // 旧 :184 半角叹号
  }
  function blToNewAll() { // 旧 doToNewAll :189-216 verbatim: 同单元门(:190)→new 门(:213)→cnt 门(:209)
    const atb930_new = bl.newRow ? bl.newRow.atb930 : "";
    const atb930_old = st.grids.bl.fv.atb930;
    if (atb930_new && atb930_old && String(atb930_old) === String(atb930_new)) {
      ElMessage.error("无法在同一结算单元内调转!"); return;
    }
    if (atb930_new) {
      if (st.grids.bl.rows.length > 0) {
        bl.newRows = bl.newRows.concat(st.grids.bl.rows);
        st.grids.bl.rows = []; // 旧 deleteAllRows
      } else { ElMessage.error("无可调转员工!"); return; } // 旧 :209 半角叹号
    } else { ElMessage.error("请选择调转后的结算单元!"); return; } // 旧 :213 半角叹号
  }
  function blToOld() { // 旧 doToOld :121-138 verbatim: 右网格空选门(:135)
    if (bl.newSel.length > 0) {
      st.grids.bl.rows = st.grids.bl.rows.concat(bl.newSel);
      const sel = bl.newSel;
      bl.newRows = bl.newRows.filter(r => !sel.includes(r)); // 旧 deleteSelectedRows
      bl.newSel = [];
    } else { ElMessage.error("请选择一条员工信息!"); return; } // 旧 :135 半角叹号
  }
  function blToOldAll() { // 旧 doToOldAll :140-157 verbatim: 右网格空门(:154)
    if (bl.newRows.length > 0) {
      st.grids.bl.rows = st.grids.bl.rows.concat(bl.newRows);
      bl.newRows = []; // 旧 deleteAllRows
      bl.newSel = [];
    } else { ElMessage.error("无可调转员工!"); return; } // 旧 :154 半角叹号
  }
  function blConfirm() { // 旧 doConfirm :64-119 verbatim 全链
    blCodeLoad();
    const atb930_new = bl.newRow ? bl.newRow.atb930 : "";
    if (!atb930_new) { ElMessage.error("请选择目标结算单元!"); return; } // 旧 :116 半角叹号
    const cnt = bl.newRows.length;
    if (cnt <= 0) { ElMessage.error("无可提交数据!"); return; } // 旧 :112 半角叹号
    // 旧 :69-71 hql select atb931 from V_AB01_TB93 where atb930 =  +atb930_new(两空格拼串)
    // →vl[1]=目标单元名称; 新=下拉行同源 atb931(通路替换申报·settle-units 行即 TB93/V 同源)
    const atb931 = bl.newRow.atb931;
    ElementPlus.ElMessageBox.confirm("是否确定调转？", "提示", { type: "warning" }).then(() => {
      const aac003 = bl.newRows[0].aac003;
      const sysdate = lxNow().slice(0, 10); // 旧 :78 getCurrentDBTime dateFormat 'yyyy-MM-dd'
      // 旧 :79/:83 拼串两形 verbatim(半角逗号「,请审核」)
      const atc90x = blOldName(); // 旧 userStore.atc90x(:81/:84·doSelectTb93Old :222 回填同构)
      bl.atb913 = cnt > 1
        ? aac003 + "等以上" + cnt + "名员工于" + sysdate + "申请从【" + atc90x + "】调转到【" + atb931 + "】,请审核"
        : aac003 + "于" + sysdate + "申请从【" + atc90x + "】调转到【" + atb931 + "】,请审核";
      const u = api.store.oper;
      const tb91 = { atb911: "26", atb912: "2", atb913: bl.atb913,
        atb931: atb931, // 旧 :85 setItemValue("atb931", vl[1])
        atb900: (st.grids.bl.fv.atb930 || "") + ";" + atb930_new, // 旧 :97 分号串
        aae019: u.aae019 || "", aae020: u.aae020 || "", aae036: lxNow(), // resetForm 预置五件族
        aae017: u.aae017 || "", aae022: u.aae022 || "" }; // 单518: 经办族补 017/022(旧框架注入七件族余两件·同 map 通道 applyRow 反射落列=019/020 同构·零服务端刀·缺键=null 不造数)
      api.interaction("REQ-047bd90ca8f54b798ed71d49ba3fab1e",
        { atc900s: bl.newRows.map(r => r.atc900), atb930: String(atb930_new), tb91: tb91,
          aae011: u.aae011 }).then(() => {
        ElementPlus.ElMessageBox.alert("您当前申请的《员工调转结算单元审核》已经提交成功，请等待审核！"); // 旧 :101 全角叹号
        blResetFace(); // 旧 resetForm2 活块: 右单元/右网格/tb91 重置(左网格不动)
      }).catch(e => ElMessage.error(e.message));
    }).catch(e => { // 单490 分型: cancel/close=取消支静默(旧 :107-109 else return 零写面忠实); 真异常冒出形对齐 :434 内层 catch——防再吞(单490 课: lxNow ReferenceError 曾被此口全静默=零请求零提示零 pageerror 四无线索)
      if (e !== "cancel" && e !== "close") ElMessage.error(e && e.message ? e.message : String(e));
    });
  }
  function blResetFace() { // 旧 resetForm2 :321-351 活块 verbatim: 右单元清(newRow=null)+
    bl.newRow = null;       // tb93Store_new reset+addRow(:326-328)
    bl.newRows = []; bl.newSel = []; // tc90Store_new reset(:329-330)
    bl.atb913 = "";         // tb91Store reset+addRow 预置五件(:336-342)后 atb913 回空=面板回默认
  }
  // ── 353 批 T1/T2 (I048 P3·旧 tdhac_cont.js :1-76+tdhac_cont.jsp 75 行亲读 work/ddcp353/
  // 353_kanA_tdhac_src.log·12册 05-统计查询.md §13「经营情况统计表（按单位）」三证互洽:
  // 菜单登记+ds.js rowSetName T.TJ0Z1+cont connect 5 条触发面实挂[此页无主网格无查询 REQ,
  // setInteraction 不适用=connect 即实挂]) ──
  // 硬编码页签(azba :2371 先例形·12册「无网格, 结果在 iframe 里加载报表」=TABS 通用网格形制不适用)。
  // 统计写键=接线验证形(过程已在册 TdStatCases.kt :1426-1432 TdStatJyqkProc·procName 逐字+四参
  // prm_aae002/prm_aaa030/prm_account/prm_aae011=旧 paraIn [aae002,aaa030,aae011,aae011] 恰合·
  // 341 批验过计数腿=接线非移植)。⚠红线裁量继承(卷 41·12册 §13 ⚠语义「统计是写操作(清空重灌
  // 统计中间表), 并发两经办人统计同月会互相覆盖」=jyqkTjb :786-788 DELETE+INSERT 重灌无键域隔离):
  // probe/ui 统计键只做空表单门真点拦截(零库写)·条件齐备态点击=红线不点如实记。
  // ⑥死组不搬(cont :15 aaa030_bz 取值注释死+:23-24 tc9uStore_grid/grid_1 注释死=跨域死引用·kanA 在档)。
  // ═══ 单313 I010/I005 bo/bc 弹窗域(旧 tdbo_cont.js:26-:44+tdbb_dialog_detail.js 全形+tdbc 三键三窗) ═══
  // I010 bo 行双击: 旧 connect(jsid_grid onRowDblClick→openDialog :26) dialogData{atc900,atb930,aac001}
  // 三参实传(考据盘档 313_kanA_dialog_family.md T1)→弹 tdbb_dialog_detail「员工详细信息」550×1200
  const BOD_TB93 = [["atb931","结算单元名称"],["atb904","协议类别"],["aab004","单位名称"],["aab00a","单位编号"],
    ["atb905","协议签订日期"],["atb906","协议开始日期"],["atb907","协议终止日期"],["atb934","是否提前开票"],
    ["atb935","开票类别"],["atb90ad","结算方式"],["atb90y","是否代发工资"],["atb90aa","代发情况"],["atb90ab","工资发放日"]];
  const BOD_G1 = [["aac002","公民身份号码"],["aac003","姓名"],["aac004","性别"],["aac006","出生日期"],["atc901","年龄"],
    ["aac005","民族"],["aac024","政治面貌"],["aac033","健康状况"],["aae005","联系电话"],["aac017","婚姻状况"],
    ["aab299","户口所在地"],["aac025","籍贯"],["aae008","邮编"],["aae00d","邮箱"],["aac007","参加工作时间"],
    ["atc90r","是否困难户"],["aae009","档案号码"],["aac011","文化程度"],["aac180","毕业学校"],["aac181","毕业时间"],
    ["aac183","所学专业"],["aac015","国家职业资格等级"],["aac184","取得职业资格日期"],["aca112","职业(工种)资格"],
    ["aac185","取得专技资格日期"],["bac014","专业技术职务"],["atc90t1","1寸照片","ph"],["atc90t2","身份证复印件","ph"],
    ["atc90t3","户口本复印件","ph"],["atc902","联系地址"],["aac009","户口性质"],["aae00a","职工号"],
    ["aac013","招工性质"],["aae00p","用工性质"]];
  const BOD_G2 = [["aab004_1","部门"],["atc909","用工方式"],["atc90a","合同类别"],["atc90f","合同签订类型"],
    ["atc90b","合同首签日期"],["atc90c","合同开始日期"],["atc90d","合同终止日期"],["atc907","工时制度"],
    ["atc908","岗位"],["atc905","转正劳动报酬"],["atb90ab","工资发放日"],["atc90af","是否老员工"],
    ["atc90aa","有无试用期"],["atc90ab","试用期开始时间"],["atc90ac","试用期截止时间"],["atc90ad","试用期劳动报酬"],
    ["atc90ae","转正日期"],["atc90aw","是否黑名单"],["atc90al","签订退休三方协议日期"],["atc904","参保时间"],
    ["atc90ai","是否补缴社保"],["atc90at","是否补缴公积金"],["atc9wc","新增原因"],["aae00b","员工号"]];
  const BOD_G3 = [["atc90aj","退休三方协议类别"],["atc90ak","退休时间"],["atc90al","签订退休三方协议日期"],
    ["atc90am","是否收管理费"],["atc90an","代办退休服务费"]];
  const BOD_G4 = [["atc90g","是否参保"],["atc90h","在职人员参保类型"],["aaa001","社保个人编号"],["aaa002","养老编号"],
    ["aaa003","医保卡编号"],["atc9v1","个人客户号"],["aaa101","参保属地"],["aaa401","是否参加养老保险"],
    ["aaa402","是否参加医疗保险"],["aaa403","是否参加失业保险"],["aaa404","是否参加工伤保险"],
    ["aaa405","是否参加生育保险"],["aaa406","是否参加商业意外险"],["aaa301","养老缴费基数"],["aaa302","医保缴费基数"],
    ["aaa304","失业缴费基数"],["aaa305","工伤缴费基数"],["aaa306","生育缴费基数"],["aaa407","是否缴纳公积金"],
    ["aaa303","公积金缴费基数"],["aaa121","公积金参保属地"],["atb90s","默认公积金比例（%）"]];
  const BOD_G5 = [["bbb001","工资帐号"],["aae013","合同备注"],["aae019","经办人"],["aae020","经办机构"],["aae036","经办日期"]];
  // I005 bc htbg 双轨族(与后端 /wb/tdbc-htbg-save dual 白名单 84 项同源·旧 initPage X/X_ setItemValue 族)
  const HTB_DUALS = ["atc909", "atc90a", "atc90b", "atc90c", "atc90d", "atc90g", "atc90h",
    "aaa001", "aaa002", "aaa003", "aaa004", "aaa005", "aaa100", "aaa101", "aaa110",
    "aaa111", "aaa120", "aaa121", "aaa130", "aaa131", "aaa201", "aaa202", "aaa203",
    "aaa208", "aaa301", "aaa302", "aaa303", "aaa304", "aaa305", "aaa306", "aaa401",
    "aaa402", "aaa403", "aaa404", "aaa405", "aaa406", "aaa407", "aaa501", "aaa502",
    "aaa503", "aaa508", "aaa601", "aaa602", "aaa603", "aaa608", "aaa901", "aaa902",
    "aaa903", "aaa908", "aac002", "aac003", "aac004", "aac005", "aac006", "aac012",
    "atc904", "atc905", "atc90u", "atc90p", "atc90pa", "atc90pb", "atc90w", "atc90ah",
    "atc90aj", "atc90ak", "atc90al", "atc90am", "atc90an", "atb90a", "atb90b", "atb90s",
    "atb90c", "atb90ad", "bbb001", "bbb002", "aae005", "aae006", "aae00p", "aae00b",
    "aab004_1", "aaa803", "atc90av", "atc90r"];
  // 旧 initPage 非 leader 12 组 disabled verbatim(:745-:760)
  const HTB_LEADER_OFF = ["atc90p_", "aaa203_", "aaa208_", "atc90pa_", "aaa603_", "aaa608_",
    "atc90pb_", "aaa903_", "aaa908_", "atc90w_", "aaa503_", "aaa508_"];
  // htbg 7 FieldSet 行布局(313_htbg_rows.txt 行级抽取 verbatim·[列,标签,只读]; 空标签=旧无标签隐藏载体列)
  const HTB_GROUPS = [
    { t: "员工基本信息", rows: [
      [["aac002","公民身份号码",1],["aac003","姓名",1],["atc921","变更日期",1]],
      [["atc909","用工方式",1],["aac012","个人身份(变更前)",1],["aac012_","个人身份(变更后)",0]],
      [["atc90b","合同签订日期(变更前)",1],["atc90c","合同开始日期(变更前)",1],["atc90d","合同终止日期(变更前)",1]],
      [["atc90b_","合同签订日期(变更后)",0],["atc90c_","合同开始日期(变更后)",0],["atc90d_","合同终止日期(变更后)",0]],
      [["atc905","",1],["atb90a","单位服务费月标准（元/人）",1],["atb90b","个人承担服务费月标准（元/人）",1]],
      [["atc905_","",0],["atb90a_","单位服务费月标准（元/人）(变更后)",0],["atb90b_","个人承担服务费月标准（元/人）(变更后)",0]],
      [["bbb001","工资帐号(变更前)",1],["bbb002","发放银行(变更前)",1],["aae005","联系电话(变更前)",1]],
      [["bbb001_","工资帐号(变更后)",0],["bbb002_","发放银行(变更后)",0],["aae005_","联系电话(变更后)",0]],
      [["aae006","家庭住址(变更前)",1],["atb90c","是否个人社保单位承担(变更前)",1],["aae00p","",1]],
      [["aae006_","家庭住址(变更后)",0],["atb90c_","是否个人社保单位承担(变更后)",0],["aae00p_","",0]],
      [["aaa803","大额医疗承担方式(变更前)",1],["aab004_1","部门(变更前)",1],["aae00b","员工号(变更前)",1]],
      [["aaa803_","大额医疗承担方式(变更后)",0],["aab004_1_","部门(变更后)",0],["aae00b_","员工号(变更后)",0]],
      [["atc90av","工资结束年月(变更前)",1]],
      [["atc90av_","工资结束年月(变更后)",0]]] },
    { t: "社保变更信息(1)", rows: [
      [["aaa401","是否参加社保(变更前)",1],["aaa100","社保参保属地(代码)(变更前)",1]],
      [["aaa401_","是否参加社保(变更后)",0],["aaa100_","社保参保属地(代码)(变更后)",0]],
      [["aaa201","社保报增年月(变更前)",1],["aaa202","社保停保年月（前台）(变更前)",1],["aaa301","社保缴费基数(变更前)",1]],
      [["aaa201_","社保报增年月(变更后)",0],["aaa202_","社保停保年月（前台）(变更后)",0],["aaa301_","社保缴费基数(变更后)",0]]] },
    { t: "医保变更信息(2)", rows: [
      [["aaa402","是否参加医保(变更前)",1],["aaa110","医保参保属地(代码)(变更前)",1]],
      [["aaa402_","是否参加医保(变更后)",0],["aaa110_","医保参保属地(代码)(变更后)",0]],
      [["aaa601","医保报增年月(变更前)",1],["aaa602","医保停保年月（前台）(变更前)",1],["aaa302","医保缴费基数(变更前)",1]],
      [["aaa601_","医保报增年月(变更后)",0],["aaa602_","医保停保年月（前台）(变更后)",0],["aaa302_","医保缴费基数(变更后)",0]]] },
    { t: "工伤变更信息(3)", rows: [
      [["aaa404","是否参加工伤(变更前)",1],["aaa130","工伤参保属地(代码)(变更前)",1]],
      [["aaa404_","是否参加工伤(变更后)",0],["aaa130_","工伤参保属地(代码)(变更后)",0]],
      [["aaa901","工伤报增年月(变更前)",1],["aaa902","工伤停保年月（前台）(变更前)",1],["aaa305","工伤缴费基数(变更前)",1]],
      [["aaa901_","工伤报增年月(变更后)",0],["aaa902_","工伤停保年月（前台）(变更后)",0],["aaa305_","工伤缴费基数(变更后)",0]]] },
    { t: "公积金变更信息(4)", rows: [
      [["aaa407","是否缴纳公积金(变更前)",1],["aaa120","公积金参保属地(代码)(变更前)",1]],
      [["aaa407_","是否缴纳公积金(变更后)",0],["aaa120_","公积金参保属地(代码)(变更后)",0]],
      [["aaa501","公积金报增年月(变更前)",1],["aaa502","公积金停保年月（前台）(变更前)",1],["aaa303","公积金缴费基数(变更前)",1]],
      [["aaa501_","公积金报增年月(变更后)",0],["aaa502_","公积金停保年月（前台）(变更后)",0],["aaa303_","公积金缴费基数(变更后)",0]],
      [["atb90s","默认公积金比例(%)(变更前)",1]],
      [["atb90s_","默认公积金比例(%)(变更后)",0]]] },
    { t: "保险参保信息（修改请慎重）(5)", rows: [
      [["atc90p","社保参保状态(变更前)",1],["aaa203","社保实际参保年月(变更前)",1],["aaa208","社保参保业务办理年月(变更前)",1]],
      [["atc90p_","社保参保状态(变更后)",0],["aaa203_","社保实际参保年月(变更后)",0],["aaa208_","社保参保业务办理年月(变更后)",0]],
      [["atc90pa","医保参保状态(变更前)",1],["aaa603","医保实际参保年月(变更前)",1],["aaa608","医保参保业务办理年月(变更前)",1]],
      [["atc90pa_","医保参保状态(变更后)",0],["aaa603_","医保实际参保年月(变更后)",0],["aaa608_","医保参保业务办理年月(变更后)",0]],
      [["atc90pb","工伤参保状态(变更前)",1],["aaa903","工伤实际参保年月(变更前)",1],["aaa908","工伤参保业务办理年月(变更前)",1]],
      [["atc90pb_","工伤参保状态(变更后)",0],["aaa903_","工伤实际参保年月(变更后)",0],["aaa908_","工伤参保业务办理年月(变更后)",0]],
      [["atc90w","公积金参保状态(变更前)",1],["aaa503","公积金实际参保年月(变更前)",1],["aaa508","公积金参保业务办理年月(变更前)",1]],
      [["atc90w_","公积金参保状态(变更后)",0],["aaa503_","公积金实际参保年月(变更后)",0],["aaa508_","公积金参保业务办理年月(变更后)",0]]] },
    { t: "经办信息", rows: [
      [["aae019","经办人",1],["aae020","经办机构",1],["aae036","经办日期",1]],
      [["atb911","审核类型",1],["atb912","审核标志",1],["atb913","审核内容","edit"]]] }
  ];
  // jbxx 48 字段 4 FieldSet(313_jsp_field_extract.log verbatim·RO=旧 meta readonly)
  const JBX_G1 = [["aac002","公民身份号码",1],["aac003","姓名",1],["age","年龄",1],["aac004","性别",1],
    ["aac005","民族",0],["aac006","出生日期",1],["aac009","户口性质",0],["aac024","政治面貌",0],
    ["aac033","健康状况",0],["aac017","婚姻状况",0],["aae005","联系电话",0],["aac007","参加工作时间",0],
    ["aae00c","手机号",0],["aae00d","邮箱",0],["aae00e","传真",0],["aae00f","qq号码",0],["aae00g","微信号",0],
    ["aae008","邮编",0],["atc90r","是否困难户",0],["acc029","是否有残疾证",0],["acc030","残疾证号码",0],
    ["acc0m1","就业创业证号",0],["aae00n","原就业援助证号",0],["aab299","原户籍所在地编码",0],
    ["aac025","籍贯",0],["cab299","现户籍所在地编码",0],["aab301","居住所在地区划",0],
    ["aae006","现居住地详细地址",0],["aae007","家庭详细地址",0]];
  const JBX_G2 = [["aac011","文化程度",0],["aac181","毕业时间",0],["aac182","所学专业",0],["aac180","毕业学校",0]];
  const JBX_G3 = [["aac015","国家职业资格等级",0],["aac184","取得职业资格日期",0],["aca111","职业(工种)资格",0],
    ["aac185","取得专技资格日期",0],["aac014","专业技术职务",0]];
  const JBX_G4 = [["aae00a","职工号",1],["aae00b","员工号",1],["bbb001","银行账户",0],["aae00h","项目负责人",0],
    ["aae00i","项目负责人手机号",0],["aac013","招工性质",0],["aae00p","用工性质",0],["aae00r","是否海外人员",0],
    ["aae00m","档案号",0],["aae009","档案所在地",0]];

  // 单466(M09): 普通函数→computed 形(debug 档 §7.1 推荐案)——模板 :1316 `:model-value="jbxAge"`
  // 传引用自动 unwrap 出字符串值(原写法传函数引用→el-input String(fn) 源码串上屏)；computed
  // 依赖 st.jbx.form.aac006(reactive)=换员工重开弹窗年龄重算，空/非法日期既有 "—" 分支保持。
  const jbxAge = computed(() => { // 旧 age=解析回填显示列(AC01 无 age 实体列·aac006 推算只读显示)
    const b = st.jbx.form.aac006;
    if (!b) return "—";
    const d = new Date(String(b).slice(0, 10).replace(/-/g, "/"));
    return isNaN(d.getTime()) ? "—" : String(Math.floor((Date.now() - d.getTime()) / 31557600000));
  });
  function boV(row, c) { const v = row[c]; return v === undefined || v === null || v === "" ? "—" : String(v); }
  // 单409w4 批1③: bc 蓝链详情弹窗补挂(md 12-tdbc:61【行为缺失·本账新立】唯一真缺口·候补
  // 「仿 bo onDbl 加 bc 分支复用 bod 弹窗」照准)。旧 tdbc 蓝链=网格 aac003 列
  // format.dataFormat='doFormatter'(tc90_listStore.ds.js:122 实锚)→蓝字 onclick openDialog
  // (tdbc_cont.js:183-200·atc900+atb930→tdbb_dialog_detail.jsp「员工详细信息」580×1200)
  // ——与 bo(tdbo 双击)同一弹窗文件=复用 boDetOpen(同两 REQ 查询·v_tc90_tc90list 行含
  // atc900/atb930/aac001 已核)。旧=单击蓝链开窗; 新=蓝链单击+行双击双通道(bo 同款)。
  function onDbl(k, row) { if (k === "bo" || k === "bc") boDetOpen(row); }
  async function boDetOpen(row) {
    if (!row) return;
    const d = st.bod; d.row = {}; d.tb93 = {}; d.note = ""; d.fls3 = false; d.open = true; d.busy = true;
    try {
      // 旧 initPage(:22-:46): tc90Store_detail atc900=→REQ-tdbb_dialog_detail-tc90Store-query(store 显式传)
      const r1 = await api.iquery("REQ-tdbb_dialog_detail-tc90Store-query", { store: "tc90Store_detail", atc900: String(row.atc900) });
      d.row = (r1.rows || [])[0] || {};
      d.fls3 = String(d.row.atc90ah) === "1"; // 旧 atc90ah=="1"→fls_3(退休三方协议)显
      // 旧 aae013=getValueByHql AC01 by aac001→id_aae013; 新=REQ-1fe596ab store ac01Store 同实体承接
      const r0 = await api.iquery("REQ-1fe596abb2e244bd82f5f0c09cec6b31", { store: "ac01Store", aac001: String(row.aac001) });
      d.note = ((r0.rows || [])[0] || {}).aae013 || "";
      const r2 = await api.iquery("REQ-tdbb_dialog_detail-tc90Store-query", { store: "v_ab01_tb90_tb93Store", atb930: String(row.atb930) });
      d.tb93 = (r2.rows || [])[0] || {};
    } catch (e) { ElMessage.error(e.message); }
    d.busy = false;
  }
  // ── I005 bc①jbxx「基本信息变更(不审核)」(旧 openAc01 :73-:96+tdbc_dialog_jbxx.js 29 行) ──
  async function jbxOpen(row) {
    if (!row) { ElMessage.error("请选在一条数据进行修改!"); return; } // 旧选中门>0 同文案 verbatim
    const d = st.jbx; d.open = true; d.busy = true; d.form = {}; d.saved = "";
    try {
      const r = await api.iquery("REQ-1fe596abb2e244bd82f5f0c09cec6b31", { store: "ac01Store", aac001: String(row.aac001) });
      d.form = Object.assign({}, (r.rows || [])[0] || {});
      d.saved = JSON.stringify(d.form); // isModified 判基线
    } catch (e) { ElMessage.error(e.message); }
    d.busy = false;
  }
  function jbxDirty() { return JSON.stringify(st.jbx.form) !== st.jbx.saved; }
  async function jbxSave() {
    const d = st.jbx;
    if (!jbxDirty()) return; // 旧 isModifiedAndValidate: 无修改静默不发(304 恒行)·JSP 零 required=校验直过
    d.busy = true;
    try {
      await api.interaction("REQ-04f337436d384a9481042ed511ca1805",
        { store: "ac01Store", aae011: api.store.oper.aae011,
          rows: [Object.assign({}, d.form, { __state: "modified" })] });
      ElMessage.success("保存成功。"); // 旧 jbxx.js doSave :15 verbatim
      d.saved = JSON.stringify(d.form);
    } catch (e) { ElMessage.error(e.message); }
    d.busy = false;
  }
  // ── I005 bc②mod1「变更基本信息」(旧 doModify1 :131-:158+tdbc_dialog_mod1.js 177 行) ──
  async function mod1Open(row) {
    if (!row) { ElMessage.error("请选在一条数据进行修改!"); return; } // 旧选中门>0 同文案 verbatim
    try {
      const g = await api.wb("/tdbc-mod1-gate?atc900=" + encodeURIComponent(row.atc900));
      if (g.hit) { ElMessage.error("该派遣员工存在未审核的基本信息变更申请,请先处理再进行变更!"); return; } // 旧 :138 verbatim(半角标点)
    } catch (e) { ElMessage.error(e.message); return; }
    const d = st.mod1; d.open = true; d.busy = true; d.form = {}; d.atb913 = "";
    try {
      const r = await api.iquery("REQ-tdbc_dialog_mod1-query", { store: "tc90Store", atc900: String(row.atc900) });
      const o = (r.rows || [])[0] || {};
      const oper = api.store.oper;
      // 旧 initPage tc92Store addRow 16 字段 verbatim(双轨快照+atb911='25' atb912='1'+经办三件)
      d.form = { atc900: o.atc900, aac001: o.aac001, atc921: api.nowLocal(),
        aac002: o.aac002 || "", aac002_: o.aac002 || "", aac003: o.aac003 || "", aac003_: o.aac003 || "",
        aac004: o.aac004 || "", aac004_: o.aac004 || "", aac006: o.aac006 || "", aac006_: o.aac006 || "",
        atb911: "25", atb912: "1", aae019: oper.aae019 || "", aae020: oper.aae020 || "" };
    } catch (e) { ElMessage.error(e.message); }
    d.busy = false;
  }
  function mod1NameChange() { // 旧 doSetAtb913(:50-:70) verbatim(姓名 onChange)
    const d = st.mod1, f = d.form;
    if (f.aac003_ !== null && f.aac003_ !== undefined && f.aac003_ !== f.aac003) {
      const sysdate = api.fmtD(api.nowLocal()); // 旧 dateFormat(getCurrentDBTime,'yyyy-MM-dd')
      d.atb913 = (f.aac002_ !== null && f.aac002_ !== undefined && f.aac002_ !== f.aac002)
        ? f.aac003 + "于" + sysdate + "申请变更身份证号码、姓名,请审核!"
        : f.aac003 + "于" + sysdate + "申请变更姓名,请审核!";
    } else {
      ElMessage.error("姓名未发生变化!"); // 旧 :68 verbatim
      f.aac003_ = "";
      d.atb913 = "";
    }
  }
  async function mod1IdBlur() { // 旧 doCheckAac002(:73-:126): 同值 return→PRC_PARSE_AAC002 等价端点
    const d = st.mod1, f = d.form;
    if (!f.aac002_ || f.aac002_ === f.aac002) return;
    try {
      const r = await api.wb("/parse-aac002?aac002=" + encodeURIComponent(f.aac002_) +
        "&aae011=" + encodeURIComponent(api.store.oper.aae011 || ""));
      if (r.appCode !== 1) {
        ElementPlus.ElMessageBox.alert("身份证号码不符合规则"); // 旧 :80 verbatim(无标点)
        f.aac002_ = ""; f.aac004_ = ""; f.aac006_ = ""; d.atb913 = "";
        return;
      }
      if (r.dupName) {
        ElMessage.error("该身份证号码在系统中的姓名为【" + r.dupName + "】!"); // 旧 :97 verbatim(半角叹号)
        f.aac002_ = ""; f.aac004_ = ""; f.aac006_ = ""; d.atb913 = "";
        return;
      }
      f.aac002_ = r.aac002; f.aac004_ = r.aac004 || ""; f.aac006_ = r.aac006 || "";
      const sysdate = api.fmtD(api.nowLocal());
      // 旧 :109-:115 verbatim(此支 atb913 无叹号! 与 doSetAtb913 有叹号差=verbatim 保留)
      d.atb913 = (f.aac003_ && f.aac003 !== f.aac003_)
        ? f.aac003 + "于" + sysdate + "申请变更身份证号码、姓名,请审核"
        : f.aac003 + "于" + sysdate + "申请变更身份证号码,请审核";
    } catch (e) { ElMessage.error(e.message); }
  }
  async function mod1Save() { // 旧 doSave(:18-:47)
    const d = st.mod1, f = d.form;
    if (f.aac002_ !== f.aac002 || f.aac003_ !== f.aac003) { // isModified: 有修改才走必录+门
      if (!f.aac002_) { ElMessage.error("[公民身份号码]校验未通过"); return; } // initPage setRequired(aac002_1)
      if (!f.aac003_) { ElMessage.error("[姓名]校验未通过"); return; }       // initPage setRequired(aac003_)
      if (f.aac003_ === f.aac003 && f.aac002_ === f.aac002) { ElMessage.error("无变更项目!"); return; } // 旧 :25 verbatim
      d.busy = true;
      try {
        // 旧 saveWithOther×2 pk 互链→服务端单事务等价(链形变如实申报·/wb/tdbc-mod1-save)
        await api.wb("/tdbc-mod1-save", { tc92: Object.assign({}, f, { atb913: d.atb913 || null }),
          aae011: api.store.oper.aae011 });
        d.open = false;
        ElementPlus.ElMessageBox.alert("您当前申请的《员工基本信息变更》已经提交成功，请等待审核！"); // 旧 cont :150-:153 verbatim
      } catch (e) { ElMessage.error(e.message); }
      d.busy = false;
    } // 无修改=旧 isModifiedAndValidate 静默不发(304 恒行)
  }
  // ── I005 bc③htbg「变更合同信息(审核)」(旧 doModifySh :27-:70+tdbc_dialog_htbg.js 790 行) ──
  async function htbOpen(row) {
    if (!row) { ElMessage.error("请选在一条数据进行修改!"); return; } // 旧选中门==1 精确(单选网格同拦·承载形变)
    try {
      const g = await api.wb("/tdbc-htbg-gate?atc900=" + encodeURIComponent(row.atc900));
      if (g.hit1) { ElMessage.error("该派遣员工存在未审核的合同信息变更申请,请先处理再进行变更!"); return; } // 旧 :35 verbatim
      if (g.hit2) { ElMessage.error("该派遣员工存在未处理的审核不通过信息,请先处理再进行变更!"); return; } // 旧 :41 verbatim
    } catch (e) { ElMessage.error(e.message); return; }
    const d = st.htb; d.open = true; d.busy = true; d.form = {}; d.leader = api.isLeader();
    try {
      const r = await api.iquery("REQ-fad2557f56dc406fa8e9424a92b7b8a8", { store: "tc90Store_tmp", atc900: String(row.atc900) });
      const o = (r.rows || [])[0] || {};
      const oper = api.store.oper;
      const f = { atc900: o.atc900, aac001: o.aac001, atc921: api.nowLocal(),
        aac002: o.aac002 || "", aac003: o.aac003 || "", aac004: o.aac004 || "",
        atc904: o.atc904 || "", atb911: "21", atb912: "1",
        aae019: oper.aae019 || "", aae020: oper.aae020 || "" };
      HTB_DUALS.forEach(c => { const v = o[c] === undefined || o[c] === null ? "" : o[c]; f[c] = v; f[c + "_"] = v; }); // 双轨快照
      d.form = f;
      // 旧 tb91 atb913 verbatim(:751 姓名+"于"+atc921+"信息变更，请审核"·时间形制 nowLocal→fmtDT 微差异申报)
      d.atb913 = (o.aac003 || "") + "于" + api.fmtDT(api.nowLocal()) + "信息变更，请审核";
    } catch (e) { ElMessage.error(e.message); }
    d.busy = false;
  }
  async function htbSave() { // 旧 doSave(:31-:56): isValidate(JSP 零 required=直过)→confirm verbatim
    const d = st.htb;
    let ok = true;
    try { await ElementPlus.ElMessageBox.confirm("是否确认提交变更信息，提交后将不能进行修改。", "提示", { type: "warning" }); }
    catch (e) { ok = false; }
    if (!ok) return;
    d.busy = true;
    try {
      // 旧 saveWithOther×2(tc92Store_cb atb910=atc900/tb91 atb912='2' atb91z=0→pk 互链)→服务端单事务等价
      await api.wb("/tdbc-htbg-save", { tc92: Object.assign({}, d.form, { atb913: d.atb913 }),
        aae011: api.store.oper.aae011 });
      d.open = false;
      ElementPlus.ElMessageBox.alert("您当前申请的《员工合同信息变更》已经提交成功，请等待审核！"); // 旧 :58 verbatim
      load("bc"); // 旧 onComplete doQuery verbatim
    } catch (e) { ElMessage.error(e.message); }
    d.busy = false;
  }
  function onGridSel(k, r) { // 主网格选行(原内联箭头改函数: df 页签挂明细带出钩·其余页签行为不变)
    st.grids[k].sel = r;
    if (k === "df") dfdOnMaster(r);
  }
  function onSave(k, row) {
    const t = TABS.find(x => x.key === k);
    if (!t.save) return;
    api.interaction(t.save, { rows: [row] }).then(r => {
      ElMessage.success("已保存"); load(k);
    }).catch(e => ElMessage.error("保存失败: " + e.message));
  }

  function onMountedAll() {
    loadEmplqCodes(); // 单468 batch2: 码表注册登记(异步·表格先渲染原值注册表填后自动翻)
    const q = new URLSearchParams(location.search);
    const sub = q.get("sub");
    if (sub && st.grids[sub]) st.tab = sub; // ?tab=emplq&sub=bl 深链接
    load(sub && st.grids[sub] ? sub : "bt", undefined, undefined, true); // auto=首载旗(388 深链挂载·bt skip PRC 同 :653)
  }

  WB.pages.emplq = {
    template: `
    <div class="page">
        <el-tabs v-model="st.tab" @tab-change="k=>{ if(st.grids[k] && !st.grids[k].rows.length) load(k, undefined, undefined, true) }"> // 单388: naTj 支随拆页迁 matters+hac 守卫; 单459: auto=首载旗 bt skip PRC
        <el-tab-pane v-for="t in gridTabs" :key="t.key" :name="t.key" :label="t.label">
          <div class="kv">{{ t.note }}</div>
          <el-form inline size="small" style="margin:4px 0" @submit.prevent>
            <el-form-item v-for="fd in (t.fields || [])" :key="fd.col" :label="fd.label">
              <el-select v-if="fd.kind === 'unit'" v-model="st.grids[t.key].fv[fd.col]" clearable filterable
                         :loading="st.unitsBusy" placeholder="选择结算单元" style="width:240px"
                         @change="onUnitChange(t.key)">
                <el-option v-for="u in st.units" :key="u.atb930" :value="String(u.atb930)"
                           :label="u.atb931 + '(' + u.atb930 + ')'"/>
              </el-select>
            </el-form-item>
            <el-form-item label="条件列">
              <el-select v-model="st.grids[t.key].f.col" clearable placeholder="选字段" style="width:150px">
                <el-option v-for="c in st.grids[t.key].filterable" :key="c" :value="c"
                           :label="zh(c) + '(' + c + ')'"/>
              </el-select>
            </el-form-item>
            <el-form-item label="值">
              <el-input v-model="st.grids[t.key].f.val" placeholder="等值或前缀" style="width:160px"
                        @keyup.enter="load(t.key)"/>
            </el-form-item>
            <el-form-item label="匹配">
              <el-select v-model="st.grids[t.key].f.mode" style="width:90px">
                <el-option value="eq" label="精确"/>
                <el-option value="like" label="前缀"/>
              </el-select>
            </el-form-item>
            <wb-dsf-tip :menu="'人才派遣管理(查询与事项)'" :page="t.page" area="查询" btn="查询"
              note="GET REQ-Q→QueryExecutor(回填清单自动解析 store; 条件列等值/字符串列前缀 LIKE xx%)">
              <el-button type="primary" size="small" :loading="st.grids[t.key].busy" @click="load(t.key)">查询</el-button>
            </wb-dsf-tip>
            <el-button size="small" @click="clearF(t.key)">清条件</el-button>
            <wb-dsf-tip v-if="t.key === 'lv'" menu="人才派遣管理(资金管理)" :page="t.page" area="工具栏" btn="开具发票"
              note="旧 btn_add→doAdd(tdlv_cont.js:65-105): 选中门「请选择一条发票信息！」(:105 全角叹号)→confirm「请确认是否开具此发票?」(:70 verbatim)→行写 dstatus='1'+经办六件(aae111←aae011/117←aae017/136←getCurrentDBTime/119←aae019/120←aae020/122←aae022 :74-80)→REQ-e192f58b update(:90)→「保存成功」(:92 无标点 verbatim)→doQuery 刷新; '-2' 再开具=旧侧缺陷面(不限原状态·二期03卷:157·册⑥③不搬注记)→新端前置守卫拦「已作废发票不能开具」(补强差异申报候裁); 单选单行=形状差异(旧多选循环·315 lxFp 先例族)">
              <el-button size="small" type="primary" @click="lvAdd()">开具发票</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'lv'" menu="人才派遣管理(资金管理)" :page="t.page" area="工具栏" btn="作废发票"
              note="旧 btn_mod→doMod(tdlv_cont.js:106-138): confirm「请确认是否作废此发票?」(:111 verbatim)→dstatus='-2'(:115)+同经办六件→REQ-e192f58b update(:123)→「保存成功」→doQuery; 作废操作人列族 AAE111/117/136(角色清单 :180-181「作废操作人代码」); 不限原状态=旧同款忠实">
              <el-button size="small" type="warning" @click="lvMod()">作废发票</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'lv'" menu="人才派遣管理(资金管理)" :page="t.page" area="工具栏" btn="取消开具"
              note="旧 btn_con→doCon(tdlv_cont.js:140-172): confirm「请确认是否取消开具此发票?」(:145 verbatim)→dstatus='0'(:149)+同经办六件→REQ-e192f58b update(:157)→「保存成功」→doQuery; 不限原状态=旧同款忠实">
              <el-button size="small" type="danger" @click="lvCon()">取消开具</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'iw'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="新增"
              note="旧 btn_add→doAdd(tdiw_cont.js:38-51): DialogUtil 弹 tdiw_dialog_addmodify.jsp「补缴信息新增」350×85% 宽 dialogData{flag:'A'}→弹窗 resetForm 模板预填(经办三件 aae019/020/036=getCurrentDBTime)+QS 快查选人带出(tc90→tc40 copyFrom)→录八额 xmChange 联动合计→doSave REQ-0b280d12→「保存成功。」→关弹窗 onComplete doQuery; 新=el-dialog 弹窗+检索选人区(旧 QS 主路径同构·dabAdd 先例); TC40 新增键=JPA 序列发号(seq_tc40_atc400 抬 1e7 段·349 净发现挂回执)">
              <el-button size="small" type="primary" @click="iwAdd()">新增</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'iw'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="修改"
              note="旧 btn_mod→doMod(tdiw_cont.js:52-75): 选行门「请选择一条补缴信息！」(:73 verbatim)→弹「补缴信息修改」dialogData{flag:'M',atc400}→弹窗 setCondition atc400=N→REQ-26f2b364 载行 bind; atb976_flag 死分支两支同体 doQuery(:67-72)=关弹窗统一重查同末态; 弹窗 doSave 同新增链→「保存成功。」(dialog:74 带句号 verbatim·不关弹窗)">
              <el-button size="small" type="warning" @click="iwMod()">修改</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'iw'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="删除"
              note="旧 btn_del→doDel(tdiw_cont.js:76-98): 空选门「请选择一条到账信息！」(:97 旧文案 quirk verbatim 如实不统一·候追认)→confirm「请确认是否删除此条数据。」(:79 verbatim)→deleteRow+REQ-3e6e79c3 save→「保存成功」(:87 无句号 verbatim)→doQuery; 取消支静默(:90-91); 旧物理删链=LemisBusinessMgr.update→HibernateTemplate.delete(javap 反汇编亲读·work/ddcp349 kanA【7】)→铁律8 TC40 列改造=网关 deleted 行拦截逻辑删 TdiwCases.deleteTc40Logical(等价面三断: iw 主网格 bae_void='0' 固定过滤查询不见+物理 COUNT 不减+值域'1')">
              <el-button size="small" type="danger" :loading="iwFp.delBusy" @click="iwDel()">删除</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'lx'" menu="人才派遣管理(资金管理)" :page="t.page" area="工具栏" btn="历史开票记录"
              note="旧 btn_ls→tdlx_dialog_view1 弹窗(299 池② I142 P6 补面): doQuery :16-35 非 leader atb99z='2' and aae011=经办人/leader 仅 atb99z='2'; setPageSize(-1)=全量→新分页=形制差异; setOrder aae036 desc; REQ-231acdbd 同号直用; 弹窗 4 键 查询/重置/取消发票申请/关闭; atb99y 旧 like %v% 包含→新前缀=有意差异">
              <el-button size="small" type="warning" @click="lxvOpen()">历史开票记录</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'lx'" menu="人才派遣管理(资金管理)" :page="t.page" area="工具栏" btn="开发票申请"
              note="旧 btn_add(:cont :40-76)→doAdd: 选中门「请至少选择一条到账信息!」(半角叹号 :76 实锚)→行取 aac003/aaa030/aaa031+atb971 parseFloat 累加→「发票信息新增」弹窗(tdlx_dialog.jsp 17 字段 8 明细)→doSave(:74-121) 八明细 null→'0'+合计门「各项目金额合计与发票总额不一致，请核实!」(:118 半角)→REQ-8097c0f7d6904ed0814565c80e37b7dd INSERT TB99→「保存成功。」不关弹窗; 新=单选网格单行(旧多选累加=形状差异申报); atb994_8 弹窗可录·历史列表不显=旧同形状(P8 裁处不搬)">
              <el-button size="small" type="primary" @click="lxFpOpen()">开发票申请</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'hdd'" menu="人才派遣管理(资金管理)" :page="t.page" area="工具栏" btn="查看费用清单"
              note="旧 btn_query_fy 隐藏但连接活(tdhdd_cont.js:5 connect＋jsp:10 display:none 双证=A55 同族口径→新侧可见可用重建): doViewTb96(:31-47) 选行门「请选择一条发票信息！」→atb960→弹「费用清单详细」(550/0.95 宽)→弹窗 setCondition atb960=X→REQ-9a52802(store=tb96Store 单支显式传)→23 列(fixed 5+header 18 verbatim); 旧 doViewTb97 到账详细=活函数但无键无 connect=死函数不搬(如实记)">
              <el-button size="small" type="warning" @click="fy96Open()">查看费用清单</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'dab'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="修改"
              note="旧 tddab 页=QS 选人→表单编辑→btn_save「保存」(jsp:159)整页形: doSave(:20-34) validate「请校验必录项！」+isModifiedAndValidate 无修改静默+REQ-08b24c93 update→「保存成功」; bbb001 工资帐号唯一可编辑(jsp:129/:132); 新=网格选行+弹窗编辑(承载形变申报·azbb/I071 先例同族); 行点击选中=旧 setGridRowClickSelect 同构">
              <el-button size="small" type="primary" @click="dabEditOpen()">修改工资账号</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'dab'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="新增"
              note="旧 btn_add「新增」(jsp:160)→resetForm(:35-46) 模板预填(aae100='1'+aae011/017/019/020=本经办人+aae036=当前时间)+QS 选人带出(bind 查回行); 新=同模板预填+弹窗检索选人区(旧 QS 主路径同构·承载形变申报); addRow INSERT 分支 TC90 NOT NULL 族模板未覆盖=边缘路径不复刻(如实申报)">
              <el-button size="small" type="primary" @click="dabAdd()">新增(模板预填)</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'bc'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="基本信息变更(不审核)"
              note="旧 id_change→openAc01(tdbc_cont.js:73-:96) label verbatim: 选中门>0「请选在一条数据进行修改!」→弹 tdbc_dialog_jbxx「员工基本信息变更(身份证号码、姓名除外)」580×clientWidth(dialogData{aac001}); 弹窗 initPage ac01Store aac001=N→REQ-1fe596ab→bind root_1_3; doSave isModifiedAndValidate(无修改静默不发·JSP 零 required 直过)→REQ-04f33743 ac01Store 直改(不审核路径无门)→「保存成功。」; onComplete 空(doQuery 注释死=新同不刷新)">
              <el-button size="small" type="warning" @click="jbxOpen(st.grids.bc.sel)">基本信息变更(不审核)</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'bc'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="变更基本信息"
              note="旧 jsid_modify_1→doModify1(tdbc_cont.js:131-:158) label verbatim: 选中门>0「请选在一条数据进行修改!」+前置门 TB91 atb911='25' atb912='2' atb900=atc900(HQL checkIsHave→/wb/tdbc-mod1-gate 服务端等价=注入面不搬)「该派遣员工存在未审核的基本信息变更申请,请先处理再进行变更!」(半角标点 verbatim)→弹 tdbc_dialog_mod1「员工基本信息变更」550×1200(dialogData{atc900}); 弹窗 doSave(:18-:47) isModifiedAndValidate(必录 aac002_/aac003_=initPage setRequired)+无变更项目门(新旧同值)「无变更项目!」+TC92 atb910=0/TB91 atb912='2' saveWithOther×2 pk 互链(→/wb/tdbc-mod1-save 服务端单事务等价·链形变申报)+onComplete alert「您当前申请的《员工基本信息变更》已经提交成功，请等待审核！」(旧无 doQuery=新同)">
              <el-button size="small" type="primary" @click="mod1Open(st.grids.bc.sel)">变更基本信息</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'bc'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="变更合同信息(审核)"
              note="旧 jsid_mod_sh→doModifySh(tdbc_cont.js:27-:70) label verbatim: 选中门==1 精确(单选网格同拦=承载形变)+前置双门 TB91 atb911='21' atb912='2'「该派遣员工存在未审核的合同信息变更申请,请先处理再进行变更!」/atb912='4'「该派遣员工存在未处理的审核不通过信息,请先处理再进行变更!」(HQL→/wb/tdbc-htbg-gate 服务端等价)→弹 tdbc_dialog_htbg「员工合同信息变更(审核)」590×clientWidth(dialogData{atc900,atc904}); 九个 onChange connect 全注释死=六门基数区间校验+联动折算全死面不搬(考据盘档 313_kanA T2); 非 leader 12 组字段 disabled verbatim(:745-:760); doSave confirm「是否确认提交变更信息，提交后将不能进行修改。」+saveWithOther×2(→/wb/tdbc-htbg-save 单事务等价)+onComplete alert「您当前申请的《员工合同信息变更》已经提交成功，请等待审核！」+doQuery">
              <el-button size="small" type="danger" @click="htbOpen(st.grids.bc.sel)">变更合同信息(审核)</el-button>
            </wb-dsf-tip>
            <el-popover placement="bottom-end" width="360" trigger="click">
              <template #reference>
                <el-button size="small">字段({{ st.grids[t.key].show.length }}/{{ st.grids[t.key].allCols.length || "?" }})</el-button>
              </template>
              <div style="margin-bottom:6px;display:flex;align-items:center;gap:8px">
                <el-button size="small" type="primary" @click="pickAll(t.key)">全选</el-button>
                <el-button size="small" @click="pickDef(t.key)">默认前12列</el-button>
                <span style="color:#909399;font-size:12px">勾选即存, 下次进入保持</span>
              </div>
              <el-checkbox-group v-model="st.grids[t.key].show" @change="saveCols(t.key)"
                style="max-height:300px;overflow:auto;display:flex;flex-direction:column;gap:2px">
                <el-checkbox v-for="c in st.grids[t.key].allCols" :key="c" :value="c" :label="zh(c)">
                  {{ zh(c) }} <span style="color:#909399;font-size:11px">{{ c }}</span>
                </el-checkbox>
              </el-checkbox-group>
            </el-popover>
            <el-popover placement="bottom-end" width="660" trigger="click">
              <template #reference>
                <el-badge :value="advCount(t.key)" :hidden="!advCount(t.key)" type="primary">
                  <el-button size="small">高级条件</el-button>
                </el-badge>
              </template>
              <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;flex-wrap:wrap">
                <span style="font-size:12px;color:#606266">条件间关系</span>
                <el-radio-group v-model="st.grids[t.key].adv.join" size="small">
                  <el-radio-button label="and">同时满足(且)</el-radio-button>
                  <el-radio-button label="or">任一满足(或)</el-radio-button>
                </el-radio-group>
                <el-button size="small" @click="advAdd(t.key)">加一行</el-button>
                <el-button size="small" @click="advClear(t.key)">清空</el-button>
                <el-button size="small" type="primary" @click="load(t.key)">按组合查询</el-button>
                <el-button size="small" @click="condExport(t.key)">导出条件</el-button>
                <el-button size="small" @click="condPick(t.key)">导入条件</el-button>
                <input type="file" accept=".json,application/json" :id="'advFile' + t.key"
                  style="display:none" @change="condImportFile(t.key, $event)"/>
              </div>
              <div v-for="(r, i) in st.grids[t.key].adv.rows" :key="i" style="display:flex;gap:6px;margin-bottom:6px">
                <el-select v-model="r.c" placeholder="选字段" style="width:210px" size="small" filterable :teleported="false">
                  <el-option v-for="c in st.grids[t.key].filterable" :key="c" :value="c" :label="zh(c) + '(' + c + ')'"/>
                </el-select>
                <el-select v-model="r.o" style="width:110px" size="small" :teleported="false">
                  <el-option v-for="(lbl, ov) in OPS" :key="ov" :value="ov" :label="lbl"/>
                </el-select>
                <el-input v-model="r.v" placeholder="值" size="small" style="width:160px" @keyup.enter="load(t.key)"/>
                <el-button size="small" text type="danger" @click="advDel(t.key, i)">删</el-button>
              </div>
              <div v-if="!st.grids[t.key].adv.rows.length" style="color:#909399;font-size:12px">
                暂无条件行 — 加一行后按组合查询; 组合与上方快捷条件同时生效(且关系外层)。比较类(大于/小于)对日期数字列生效。
              </div>
            </el-popover>
            <wb-dsf-tip :menu="'人才派遣管理(查询与事项)'" :page="t.page" area="查询" btn="导出"
              note="东软: 主网格[导出]工具栏, 下拉两件 客户端导出/服务端导出(tdbp_cont.jsp:119 export=1 族·toolbar.js:278)→lemis 定制 rpc /ria_pojo.do?method=export→LemisGridExportMgr CSV; 新: 服务端=/interaction/export-csv 全量 CSV(编码 GBK→UTF-8 BOM 有意差异·文件名 verbatim export.csv), 客户端=当前页 Blob">
              <el-dropdown split-button size="small" type="success" style="margin-left:8px"
                @click="expServer(t.key)" @command="c => c === 'c' ? expClient(t.key) : expServer(t.key)">
                导出
                <template #dropdown>
                  <el-dropdown-menu>
                    <el-dropdown-item command="s">服务端导出(全量)</el-dropdown-item>
                    <el-dropdown-item command="c">客户端导出(当前页)</el-dropdown-item>
                  </el-dropdown-menu>
                </template>
              </el-dropdown>
            </wb-dsf-tip>
            <template v-if="t.key === 'bo'">
              <wb-dsf-tip menu="人才派遣管理(查询与事项)" :page="t.page" area="查询结果" btn="打印解除证明书"
                note="tdbo_cont.js doPrint(:143-178): 门1 行选「请选择一条员工信息!」(半角!:177)+门2 atc909∉{01,02}「合同终止尚未审核通过,不能进行打印!」(半角逗号:170·旧 count 本地计数无服务端查询)→89d166e1 para=&quot;zzid= &quot;+zzid(:159 空格 quirk verbatim 复刻·服务端 trim 归真); 新: /wb/report-pilot/static 同参">
                <el-button size="small" type="primary" @click="boPrint(st.grids.bo.sel)">打印解除证明书</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="人才派遣管理(查询与事项)" :page="t.page" area="查询结果" btn="打印生活补助表"
                note="tdbo_cont.js doPrint1(:284-307): 零行选门恒首行 rows[0]·aac009∈{10,11,12,30,40}「非农村户籍无法打印!」(:286)+atc90l!='1'「不享受失业金无法打印!」(:290)两级门→2ce3db7c para=&amp;atc900(:294); 新: 同参替换">
                <el-button size="small" type="primary" plain @click="boPrint1">打印生活补助表</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="人才派遣管理(查询与事项)" :page="t.page" area="查询结果" btn="打印失业登记证明书"
                note="tdbo_cont.js doPrintSY(:310-318): 零门恒首行 rows[0]→9e445be4 para=&amp;atc900(:312); 新: 同参替换">
                <el-button size="small" type="primary" plain @click="boPrintSY">打印失业登记证明书</el-button>
              </wb-dsf-tip>
            </template>
          </el-form>
          <el-table :data="st.grids[t.key].rows" size="small" border :height="tH(220)" style="margin-top:4px"
            highlight-current-row @current-change="r => onGridSel(t.key, r)"
            @row-dblclick="(row) => onDbl(t.key, row)"
            @selection-change="rows => onGridSelAll(t.key, rows)">
            <el-table-column v-if="t.key === 'bl'" type="selection" width="42"/>
            <!-- 单468 batch2: fmtCol=WB.fmtCol 统一收割(WB.codeFmt 注册表翻译·未登记原值直显)。
                 原条 :formatter 三元 iwFmt 死形删除如实注: iwFmt 未在 setup 返回恒 undefined·
                 'iw' 非 gridTabs 成员(TABS=bt/bc/bb/bl/bo)=五面恒 undefined(split388 残留)·
                 删后五面恒 fmtCol=live 语义等价+未登记字段零触碰。formatter 前置 prop=scan401
                 扫描器 group(0) 形(493 恒行)。批1 注释课: 注勿入 el-table-column 内(有 slot 即
                 走自定义渲染=全列空白险)·置列外 el-table 内(列遍历按组件名过滤)。 -->
            <el-table-column v-for="c in st.grids[t.key].show" :key="c" :class-name="t.key" :formatter="c.endsWith('__ts') ? fmtDT : fmtCol" :prop="c.endsWith('__ts') ? c.slice(0, -4) : c" min-width="110" show-overflow-tooltip">
              <!-- 单409w4 批1③: bc 姓名蓝链(旧 tdbc aac003 dataFormat=doFormatter 蓝字 onclick
                   openDialog·tdbc_cont.js:183-185 verbatim 形)→单击开员工详细信息弹窗 -->
              <template v-if="t.key === 'bc' && c === 'aac003'" #default="s">
                <span style="color:blue;cursor:pointer" @click="boDetOpen(s.row)">{{ s.row.aac003 }}</span>
              </template>
              <template #header>
                <div style="line-height:1.15;padding:1px 0">
                  <div>{{ qcolZh(t.key, c) }}<span v-if="c === t.sort" style="color:#409eff;font-weight:700"> ↓</span></div>
                  <!-- 单397: 仿旧表头=旧列名 verbatim(qcolZh), 码副行仅新模式 -->
                  <div v-if="!legacyOn() && zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                </div>
              </template>
            </el-table-column>
          </el-table>
          <wb-pager :page="st.grids[t.key].page" :page-size="st.grids[t.key].pageSize" :total="st.grids[t.key].total"
            :hint="t.sort ? '按' + zh(t.sort) + '倒序, 最新在前 — 用条件定位最快' : '主键升序同旧系统, 新提交行在尾页 — 用条件定位最快'"
            @change="(p, s) => load(t.key, p, s)"/>
          <!-- bl 调转操作整面(325 批 I009 P4·旧 tdbl_cont.js :64-216 亲读) -->
          <div v-if="t.key === 'bl'" style="margin-top:8px">
            <div class="kv">调转后结算单元与操作 — 左上网格勾选员工经「调转>>」迁入下方待调转清单, 提交到审核后生成 TB91 '26' 申请＋TC90_LIST 克隆行(送审态), 审核台通过后方生效</div>
            <el-form inline size="small" style="margin:4px 0">
              <el-form-item label="调转后结算单元">
                <el-select v-model="bl.newRow" value-key="atb930" clearable filterable
                           :loading="st.unitsBusy" placeholder="选择结算单元" style="width:260px">
                  <el-option v-for="u in st.units" :key="u.atb930" :value="u"
                             :label="u.atb931 + '(' + u.atb930 + ')'"/>
                </el-select>
              </el-form-item>
              <wb-dsf-tip menu="人才派遣管理(员工管理)" :page="t.page" area="调转操作" btn="调转>>"
                note="旧 jsid_toNew→doToNew(tdbl_cont.js:160-187): 同单元门「无法在同一结算单元内调转!」(:164 先)→「请选择调转后的结算单元!」(:184)→空选「请选择一条员工信息!」(:180)→左网格选中行迁右(tc90Store_new addRow+删源行)+双网格清选">
                <el-button size="small" type="primary" @click="blToNew()">调转&gt;&gt;</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="人才派遣管理(员工管理)" :page="t.page" area="调转操作" btn="全部调转"
                note="旧 jsid_toNew_all→doToNewAll(tdbl_cont.js:189-216): 同单元门(:190)→「请选择调转后的结算单元!」(:213)→左网格空「无可调转员工!」(:209)→全量迁移">
                <el-button size="small" type="primary" @click="blToNewAll()">全部调转</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="人才派遣管理(员工管理)" :page="t.page" area="调转操作" btn="<<回退"
                note="旧 jsid_toOld→doToOld(tdbl_cont.js:121-138): 右网格空选「请选择一条员工信息!」(:135)→选中行回迁左网格+清选">
                <el-button size="small" @click="blToOld()">&lt;&lt;回退</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="人才派遣管理(员工管理)" :page="t.page" area="调转操作" btn="全部回退"
                note="旧 jsid_toOld_all→doToOldAll(tdbl_cont.js:140-157): 右网格空「无可调转员工!」(:154)→全量回迁">
                <el-button size="small" @click="blToOldAll()">全部回退</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="人才派遣管理(员工管理)" :page="t.page" area="申请信息" btn="提交到审核"
                note="旧 btn_confirm→doConfirm(tdbl_cont.js:64-119): 「请选择目标结算单元!」(:116)→「无可提交数据!」(:112)→V_AB01_TB93 hql 取 atb931(:70·两空格拼串; 新=下拉行同源 atb931 通路替换申报)→confirm「是否确定调转？」(:75)→atb913 拼串两形(:79/:83·cnt>1『等以上N名』/cnt=1·sysdate=yyyy-MM-dd·半角逗号「,请审核」verbatim)→atb900=旧;新 分号串(:97)→REQ-047bd90ca8f54b798ed71d49ba3fab1e save(:98; 旧 dc parameters 嵌套=新网关 atc900s 数组通路形变申报)→alert「您当前申请的《员工调转结算单元审核》已经提交成功，请等待审核！」(:101 全角叹号)→resetForm2(:321-351 活块=右单元/右网格/tb91 重置, 左网格不动)">
                <el-button size="small" type="danger" @click="blConfirm()">提交到审核</el-button>
              </wb-dsf-tip>
            </el-form>
            <el-table :data="bl.newRows" size="small" border height="220" style="margin-top:2px"
              @selection-change="rows => bl.newSel = rows">
              <el-table-column type="selection" width="42"/>
              <!-- 单468 batch2: bl 穿梭目标网格同收割(调转面 atc909/atc90a 旧锚 tdbl :142/:88
                   codelist 同源)·formatter 前置 prop=扫描器形·注释置列外(批2 注释课同款)。 -->
              <el-table-column v-for="c in st.grids.bl.show" :key="c" :class-name="'bl'" :formatter="fmtCol" :prop="c" min-width="110" show-overflow-tooltip>
                <template #header>
                  <div style="line-height:1.15;padding:1px 0">
                    <div>{{ zh(c) }}<span v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</span></div>
                  </div>
                </template>
              </el-table-column>
            </el-table>
            <div class="kv" style="margin-top:6px">申请信息(审核类型/审核内容/审核标志/备注 — 全只读=旧 jsp :173/:179/:187/:193 readonly 同形)</div>
            <el-form inline size="small" style="margin:2px 0" @submit.prevent>
              <el-form-item label="审核类型"><el-input :model-value="blZh(bl.codes11, '26')" readonly style="width:160px"/></el-form-item>
              <el-form-item label="审核内容"><el-input :model-value="bl.atb913" readonly style="width:420px"/></el-form-item>
              <el-form-item label="审核标志"><el-input :model-value="blZh(bl.codes12, '2')" readonly style="width:160px"/></el-form-item>
              <el-form-item label="备注"><el-input :model-value="''" readonly style="width:200px"/></el-form-item>
            </el-form>
          </div>
          <!-- nb 消费面整面(331 批 I002 P3·旧 tdnb_cont.js :18-156 亲读): 统计写键+9 字段钻取 -->
          <div v-if="t.key === 'nb'" style="margin-top:8px">
            <div class="kv">月结算统计消费面 — 「统计」按业务年月重建当月 TJ0Z3 汇总行/TJ0Z4 未结算明细(旧页非纯只读=统计写键·二期 00-总览 :13); 下方 9 统计值点击钻取(旧 9 connect 六函数五弹窗文件七弹窗位·旧钻取总闸 if(!id_view1) 静默拦系立档 ⑥② 缺陷面不搬=有意差异); 汇总行一月一行, 「统计」后回填; 通用网格=查询腿不动(R209 母锚)</div>
            <!-- @submit.prevent(331 批): 单文本输入 el-form 回车=浏览器隐式 GET 提交致整页跳转丢深链接
                 (旧 Unieap form 无此行为·run2 实锚 debug331_nb3)——新页自引入缺陷自修, 非旧行为变更 -->
            <el-form inline size="small" style="margin:4px 0" @submit.prevent>
              <el-form-item label="业务年月">
                <el-date-picker v-model="nb.ym" type="month" value-format="YYYYMM" :clearable="true"
                  placeholder="业务年月" style="width:130px"/>
              </el-form-item>
              <wb-dsf-tip menu="人才派遣管理(提醒事项)" :page="t.page" area="查询条件" btn="统计"
                note="旧 btn_query→doTj(tdnb_cont.js:24-43): validate 门「请校验必录项!」(:26 半角叹号·aae002 空=同态)→PKG_统计报表.PRC_结算汇总表 [aae002](:30-33·写 TJ0Z3 10 列+TJ0Z4 5 列按月重建=非纯只读)→appCode=-1 报 errMsg(:34-38)→成功即 doQuery(:40)=REQ-353af682 aae002 条件回填 9 字段; 后端 jshzb 已移植(TdStatCases.kt :1214-1277)·新 api.proc prm_aae002 具名通路形变申报">
                <el-button size="small" type="primary" :loading="nb.busy" @click="nbTj()">统计</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="人才派遣管理(提醒事项)" :page="t.page" area="查询条件" btn="重置"
                note="旧 btn_reset→doReset(tdnb_cont.js:18-22): form_1+form_2 复位+aae002 回当月(:1 预置同态)">
                <el-button size="small" @click="nbReset()">重置</el-button>
              </wb-dsf-tip>
            </el-form>
            <div class="kv" style="margin-top:2px">结果列表(9 只读统计值=旧 form_2 jsp :76-:134 readonly meta·点击行钻取弹窗)</div>
            <el-form inline size="small" style="margin:2px 0" @submit.prevent>
              <el-form-item v-for="f in NB_STATS" :key="f.c" :label="f.zh">
                <wb-dsf-tip :menu="'人才派遣管理(提醒事项)'" :page="t.page" area="结果列表"
                  :btn="'钻取·' + f.zh"
                  :note="f.dlg === 'tb96' ? '旧 id_view2→view2(tdnb_cont.js:68-86): 弹 tdnb_dialog_tb96.jsp「已结算单位列表」(tb96Store aae002 条件·REQ-a6a3755a·tb96 dialog:12); 旧守卫 if(!id_view1)(:69)=总闸怪状不搬'
                  : f.dlg === 'tb96c' ? '旧 id_view8/view9→view8(tdnb_cont.js:138-156): 弹同文件 tdnb_dialog_tb96.jsp「费用清单列表」(aae002 and atb96z=1·tb96 dialog:8-10 flag 双态·REQ-a6a3755a); 旧守卫(:139)不搬'
                  : f.dlg === 'tb97' ? '旧 id_view4/view5→view4(tdnb_cont.js:104-120): 弹 tdnb_dialog_tb97.jsp「到账列表」(dstatus=1 and aae136 当月窗 to_date+last_day+1·tb97 dialog:6·REQ-9b8ae8ec); 旧守卫(:105)不搬'
                  : f.dlg === 'tb9a' ? '旧 id_view6/view7→view6(tdnb_cont.js:121-137): 弹 tdnb_dialog_tb9a.jsp「清欠列表」(V_TB9A aae002 条件·tb9a dialog:6·REQ-fd5c7a17); 旧守卫(:122)不搬'
                  : f.dlg === 'tj0f1' ? '旧 id_view3→view3(tdnb_cont.js:87-103): 弹 tdnb_dialog_tj0f1.jsp「未结算单位列表」(TJ0Z4 atj001=未结算单位 and aae002·tj0f1 dialog:6·REQ-cca32cfa); 旧守卫(:88)不搬'
                  : '旧 id_view1→view1(tdnb_cont.js:52-67): 弹 tdnb_dialog_tb93.jsp「结算单元列表」(V_AB01_TB90_TB93 全量无条件·tb93 dialog:5·REQ-bfc06df2); 旧守卫 if(!id_view1)(:53)不搬'">
                  <el-input :model-value="nb.stats[f.c] == null ? '' : String(nb.stats[f.c])" readonly
                    style="width:120px;cursor:pointer" @click="nbOpenDlg(f.dlg)"/>
                </wb-dsf-tip>
              </el-form-item>
            </el-form>
          </div>
          <!-- na 提醒事项管理整面(333 批 I001 P3·旧 tdna_cont.js :1-311 亲读): 开始计算写键+8 计数钻取 -->
          <div v-if="t.key === 'na'" style="margin-top:8px">
            <div class="kv">提醒事项管理 — 进页即自动「开始计算」(旧 page_init :21 doTj 自执行照搬·每次页签激活重算=旧每次页面加载同语义): PRC_WARM_SUGGESTION 按本经办人重建 TJ016 计数行(旧页非纯只读=写键)→回填 8 计数; 8 计数点击钻取(旧 8 活 connect 八函数四弹窗文件; atj0163 折子号余额不足3个月无 connect 无字段=孤儿列立档⑥①; 退休族/开票族 10 死 connect 不搬=立档)</div>
            <el-form inline size="small" style="margin:4px 0" @submit.prevent>
              <wb-dsf-tip menu="人才派遣管理(提醒事项)" :page="t.page" area="工具栏" btn="开始计算"
                note="旧 id_tj→doTj(tdna_cont.js:288-303): PKG_RCPQ_TJ.PRC_WARM_SUGGESTION [aae011+''](:290-292 位置参→新 prm_aae011 具名通路形变申报)→appCode=-1 alert errMsg(:294-298)→成功即 doQuery(:300)=REQ-02c91bcc 单行回填; 后端 warmSuggestion 已移植(TdStatCases.kt :697); 旧页无校验门(无录入件); 进页自动执行=:21 照搬">
                <el-button size="small" type="primary" :loading="na.busy" @click="naTj()">开 始 计 算</el-button>
              </wb-dsf-tip>
              <span style="margin-left:8px;color:#909399;font-size:12px">（计算需要时间，请您耐心等待）</span>
            </el-form>
            <div class="kv" style="margin-top:2px">8 只读计数值(旧 jsp :65-:132 readonly meta·页面标签 verbatim·点击钻取弹窗·未算时点击静默不出弹=旧 getValue 空门照搬)</div>
            <el-form inline size="small" style="margin:2px 0" @submit.prevent>
              <el-form-item v-for="f in NA_STATS" :key="f.c" :label="f.zh">
                <wb-dsf-tip :menu="'人才派遣管理(提醒事项)'" :page="t.page" area="结果列表"
                  :btn="'钻取·' + f.zh"
                  :note="f.dlg === 'tb90' ? '旧 id_atj016a→viewAtj016a(tdna_cont.js:29-44): 弹 tdna_dialog_TB90.jsp「单位派遣协议查看」(V_AB01_TB90 aae100=1 and atb907<当月末·flag:「9」 不消费=立档; TB90.js initPage 亲读); 空值门(:30-32)照搬'
                  : f.dlg === 'tb901' ? '旧 id_atj016b→viewAtj016b(tdna_cont.js:45-60): 弹 tdna_dialog_TB901.jsp「单位派遣协议查看」(atb907<下月末 last_day(add_months(sysdate,1))+1=+2月首·与旧 proc 计数窗 +4月首旧侧自身不一致=两处各忠实其源; 空值门(:46-48)照搬'
                  : f.dlg === 'tc901' ? '旧 id_atj0161→viewAtj0161(tdna_cont.js:109-124): 弹 tdna_dialog_TC90.jsp flag=「1」「当月合同到期查看」(V_TC90 atb90r=3 and atc90d<当月末; TB90.js flag1 con 亲读); 空值门(:110-112)照搬'
                  : f.dlg === 'tc902' ? '旧 id_atj016c→viewAtj016c(tdna_cont.js:125-140): 弹 tdna_dialog_TC90.jsp flag=「2」「下月合同到期查看」(atc90d<last_day(add_months(sysdate,3))+1=+4月首·与旧计数 atj016c 同式一致·「下月」标签窗宽错位=旧侧形态照搬; :126-128 空值门)'
                  : f.dlg === 'tc903' ? '旧 id_atj0162→viewAtj0162(tdna_cont.js:141-156): 弹 flag=「3」「当月达龄查看」(atb90r=3 and aae00p in(1,5) and 非干部户 and (男/365>=AAA994 or 女/365>=AAA993)·AA99 服务端读; :142-144 空值门)'
                  : f.dlg === 'tc904' ? '旧 id_atj016d→viewAtj016d(tdna_cont.js:157-172): 弹 flag=「4」「三个月内达龄查看」(+3月同日基·旧 leader 支尾括号不平衡 bug 立档⑥⑤不搬=修复面; :158-160 空值门)'
                  : f.dlg === 'tc905' ? '旧 id_atj016f→viewAtj016f(tdna_cont.js:173-188): 弹 flag=「5」「半年内达龄查看」(+6月同日基·同 flag4 修复面; :174-176 空值门)'
                  : '旧 id_atj0164→viewAtj0164(tdna_cont.js:189-204): 弹 tdna_dialog_TB93.jsp「欠费账期查看」(V_AB01_TB96 atb96z=「1」·TB93.js flag1 活支; else 死支 flag=「9」 TJ017 子查=死路径不搬立档⑥①; :190-192 空值门)'">
                  <el-input :model-value="na.stats[f.c] == null ? '' : String(na.stats[f.c])" readonly
                    style="width:120px;cursor:pointer" @click="naOpenDlg(f.dlg)"/>
                </wb-dsf-tip>
              </el-form-item>
            </el-form>
          </div>
          <!-- df 明细域(305 批 I023 P3: 旧 jsid_grid_aa81 承载形变=el-table 行内编辑·TitlePane「工资细项信息」) -->
          <div v-if="t.key === 'df'" style="margin-top:8px">
            <div class="kv">工资细项信息 — 选中模板: {{ st.grids.df.sel ? (st.grids.df.sel.aaa801 + '(aaa800=' + st.grids.df.sel.aaa800 + ')') : '(点击上方模板行带出明细)' }}</div>
            <el-form inline size="small" style="margin:4px 0">
              <wb-dsf-tip menu="人才派遣管理(派遣费用管理)" :page="t.page" area="工具栏" btn="新增模板"
                note="旧 jsid_add→doAddAa80(tddf_cont.js:115-128): DialogUtil 弹 tddf_dialog_addAa80.jsp「工资模板维护」800×500(dialogData{} 唯一入口=修改支旧不可达·REQ-tddf_dialog_addAa80-Q 回显码死路径如实记); 弹窗新增支 addRow 模板{aae019/020=本经办人, aae036=当前时间}(dialog initPage :42-:48)">
                <el-button size="small" type="primary" @click="dfDlgOpen">新增模板</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="人才派遣管理(派遣费用管理)" :page="t.page" area="工具栏" btn="新增工资细项"
                note="旧 jsid_add_aa81→doAddAa81(tddf_cont.js:150-172): 门「请先选择工资模板信息!」(:153)+「请先保存再新增!」(:157)+addRow{aaa800=选中模板, aae019/020=本经办人, aae036=当前DB时间}(:161-:166)+setEdit 行内编辑; 新=尾行追加编辑态(承载形变)">
                <el-button size="small" type="primary" @click="dfdAdd">新增工资细项</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="人才派遣管理(派遣费用管理)" :page="t.page" area="工具栏" btn="保存"
                note="旧 jsid_save→doSave(tddf_cont.js:130-148): isModifiedAndValidate 无修改静默+必录校验「[工资项目/工资细项名称/冻结标记]校验未通过」形制(271 azba 先例·label=aa81Store.ds.js metaData)→REQ-tddf_cont-U→doSaveAa81(SERVICE 契约 {rows,aae011}=网关 :310-315·新行 INSERT+AA90 按(atb900,atb930)组克隆=TddCases.kt:161-200)→「保存成功!」+按选中 aaa800 重查; 旧存前全行 2→3 重标=全行重合并(服务端同值零写=净态等价·新=仅脏行 delta 如实申报)">
                <el-button size="small" type="success" :loading="dfd.busy" @click="dfdSave">保存</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="人才派遣管理(派遣费用管理)" :page="t.page" area="工具栏" btn="删除工资细项"
                note="旧 jsid_del→doDel(tddf_cont.js:18-51): 门「请先选择一条工资细项信息!」(:21)+AA90 关联门(模板级 count AA90 by aaa800, :26 checkIsHave→REQ-tdda_dialog_mod-aa90Store-Q 同实体查询码承接)「已经与结算单位关联，不能删除!」(:27)+confirm「是否确定删除该工资明细项目？」(:31)+REQ-ca7139469 update 通道(__state:deleted 按主键·物理删同款=铁律 8 改造清单候选忠实不顺手改)→「保存成功!」+删后重查">
                <el-button size="small" type="danger" @click="dfdDel">删除工资细项</el-button>
              </wb-dsf-tip>
            </el-form>
            <el-table :data="dfd.rows" v-loading="dfd.busy" size="small" border height="220"
              highlight-current-row @row-click="dfdRowClick" @current-change="r => dfd.sel = r"
              style="margin-top:2px">
              <el-table-column prop="aaa901" min-width="100">
                <template #header><div>{{ zh('aaa901') }}<div v-if="zh('aaa901') !== 'aaa901'" style="font-size:11px;color:#909399;font-weight:400">aaa901</div></div></template>
                <template #default="s">
                  <el-input v-if="dfd.edit && dfd.edit === s.row" v-model="dfd.edit.aaa901" size="small" placeholder="码值(1-12)"/>
                  <span v-else>{{ s.row.aaa901 }}</span>
                </template>
              </el-table-column>
              <el-table-column prop="aaa902" min-width="160">
                <template #header><div>{{ zh('aaa902') }}<div v-if="zh('aaa902') !== 'aaa902'" style="font-size:11px;color:#909399;font-weight:400">aaa902</div></div></template>
                <template #default="s">
                  <el-input v-if="dfd.edit && dfd.edit === s.row" v-model="dfd.edit.aaa902" size="small"
                    placeholder="细项名称" @change="v => dfdAaa902(v)"/>
                  <span v-else>{{ s.row.aaa902 }}</span>
                </template>
              </el-table-column>
              <el-table-column prop="acb208" min-width="100">
                <template #header><div>{{ zh('acb208') }}<div v-if="zh('acb208') !== 'acb208'" style="font-size:11px;color:#909399;font-weight:400">acb208</div></div></template>
                <template #default="s">
                  <el-select v-if="dfd.edit && dfd.edit === s.row" v-model="dfd.edit.acb208" size="small" style="width:80px">
                    <el-option value="0" label="0"/><el-option value="1" label="1"/>
                  </el-select>
                  <span v-else>{{ s.row.acb208 }}</span>
                </template>
              </el-table-column>
              <el-table-column prop="aae019" :label="zh('aae019') + '(aae019)'" min-width="100" show-overflow-tooltip/>
              <el-table-column prop="aae020" :label="zh('aae020') + '(aae020)'" min-width="110" show-overflow-tooltip/>
              <el-table-column prop="aae036" min-width="150" show-overflow-tooltip>
                <template #header><div>{{ zh('aae036') }}<div v-if="zh('aae036') !== 'aae036'" style="font-size:11px;color:#909399;font-weight:400">aae036</div></div></template>
                <template #default="s"><span>{{ dfFmt(s.row.aae036) }}</span></template>
              </el-table-column>
            </el-table>
            <wb-pager :page="dfd.page" :page-size="dfd.pageSize" :total="dfd.total"
              hint="明细按 aaa901,aae036 双键升序=旧 aa81Store datastore orderby「aaa901,aae036」verbatim(单311 双键真形收编)"
              @change="(p, s) => dfdLoad(p, s)"/>
          </div>
          <div v-if="t.save" class="kv" style="margin-top:6px">确认键=update 通道(选中行经 api.interaction 提交, 前端逐行)——在表格下方表单用</div>
          <!-- lx 历史开票记录弹窗(299 池② I142 P6: 旧 tdlx_dialog_view1 整面·view1.jsp 结构) -->
          <el-dialog v-if="t.key === 'lx'" v-model="lxv.open" title="历史开票记录" width="92%" top="4vh" destroy-on-close>
            <el-form inline size="small" @submit.prevent>
              <el-form-item label="经办日期从">
                <el-date-picker v-model="lxv.d1" type="date" value-format="YYYY-MM-DD" style="width:140px"/>
              </el-form-item>
              <el-form-item label="至">
                <el-date-picker v-model="lxv.d2" type="date" value-format="YYYY-MM-DD" style="width:140px"/>
              </el-form-item>
              <el-form-item label="数据状态">
                <el-select v-model="lxv.dstatus" clearable style="width:160px">
                  <el-option value="0" label="0(取消开具后)"/>
                  <el-option value="1" label="1(已开具)"/>
                  <el-option value="-1" label="-1(已取消申请)"/>
                  <el-option value="-2" label="-2(已作废)"/>
                </el-select>
              </el-form-item>
              <el-form-item label="发票抬头名称">
                <el-input v-model="lxv.atb99y" clearable style="width:200px" @keyup.enter="lxvLoad(1)"/>
              </el-form-item>
              <wb-dsf-tip menu="人才派遣管理(资金管理)" page="财务管理 tdlx_cont" area="历史开票记录弹窗" btn="查询"
                note="旧 doQuery tdlx_dialog_view1.js:16-35: atb99z='2' 固定+非 leader aae011=经办人(leader 不挂); 经办日期 '>='/'<+'(<+=含截止日); setPageSize(-1) 全量→新分页=形制差异; aae036 desc; 抬头旧 like 包含→新前缀=有意差异">
                <el-button type="primary" size="small" :loading="lxv.busy" @click="lxvLoad(1)">查询</el-button>
              </wb-dsf-tip>
              <el-button size="small" @click="lxvReset()">重置</el-button>
            </el-form>
            <el-table :data="lxv.rows" size="small" border height="380" highlight-current-row
              @current-change="r => lxv.sel = r" style="margin-top:4px">
              <el-table-column v-for="c in LXV_COLS" :key="c" :prop="c" min-width="110" show-overflow-tooltip>
                <template #header>
                  <div style="line-height:1.15;padding:1px 0">
                    <div>{{ zh(c) }}</div>
                    <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                  </div>
                </template>
              </el-table-column>
            </el-table>
            <wb-pager :page="lxv.page" :page-size="lxv.pageSize" :total="lxv.total"
              hint="旧弹窗全量一次拉回(setPageSize -1), 新分页=形制差异申报" @change="(p, s) => lxvLoad(p, s)"/>
            <div style="margin-top:8px;display:flex;gap:8px">
              <wb-dsf-tip menu="人才派遣管理(资金管理)" page="财务管理 tdlx_cont" area="历史开票记录弹窗" btn="取消发票申请"
                note="旧 doQx :53-79: 无选行拦「请选择一条发票信息！」; dstatus='1' 拦「无法删除，原因为该发票信息已开具」; confirm「请确认是否删除此条数据。」; dstatus→'-1' 逻辑删(REQ-f53ce4ed)→「保存成功」; 新=客户端同文案守卫+复用 /wb/invoices/delete(服务端 IN 逻辑删+守卫兜底=通路形状差异申报)">
                <el-button type="danger" size="small" @click="lxvDel()">取消发票申请</el-button>
              </wb-dsf-tip>
              <el-button size="small" @click="lxv.open = false">关闭</el-button>
            </div>
          </el-dialog>
          <!-- 315 批 T4: 开发票申请弹窗(旧 tdlx_dialog.jsp 550×0.85 整面·17 字段 8 明细) -->
          <el-dialog v-if="t.key === 'lx'" v-model="lxFp.open" title="发票信息新增" width="640px" top="6vh"
            destroy-on-close @closed="load('lx')">
            <el-form label-width="170px" size="small" style="max-width:560px" @submit.prevent>
              <el-form-item ><template #label><span title="atb99y">发票抬头名称</span></template><el-input v-model="lxFp.form.atb99y"/></el-form-item>
              <el-form-item ><template #label><span title="atb991">借发票/到账发票</span></template>
                <wb-dsf-tip menu="人才派遣管理(资金管理)" :page="t.page" area="发票信息新增弹窗" btn="借发票/到账发票"
                  note="旧 jsp :49 codelist lemis_codelist_atb991 readonly='true'(默认'2' 到账发票=resetForm :59 verbatim·不可改)">
                  <el-select v-model="lxFp.form.atb991" disabled style="width:220px">
                    <el-option v-for="o in lxOpts(lxFp.codes1)" :key="o.v" :value="o.v" :label="o.v+'-'+o.zh"/>
                  </el-select>
                </wb-dsf-tip>
              </el-form-item>
              <el-form-item ><template #label><span title="atb992">专票/普票</span></template>
                <el-select v-model="lxFp.form.atb992" style="width:220px">
                  <el-option v-for="o in lxOpts(lxFp.codes2)" :key="o.v" :value="o.v" :label="o.v+'-'+o.zh"/>
                </el-select>
              </el-form-item>
              <el-form-item ><template #label><span title="atb994">发票金额合计</span></template>
                <el-input v-model="lxFp.form.atb994" readonly/>
              </el-form-item>
              <el-form-item ><template #label><span title="atb993">发票项目·多选</span></template>
                <el-select v-model="lxFp.form.atb993m" multiple style="width:340px">
                  <el-option v-for="o in lxOpts(lxFp.codes3)" :key="o.v" :value="o.v" :label="o.v+'-'+o.zh"/>
                </el-select>
              </el-form-item>
              <el-form-item v-for="c in FP_DETAIL" :key="c" :label="FP_DETAIL_ZH[c] + '(' + c + ')'">
                <el-input v-model="lxFp.form[c]" style="width:220px"/>
              </el-form-item>
              <el-form-item ><template #label><span title="aae013">发票说明</span></template><el-input v-model="lxFp.form.aae013" type="textarea" :rows="2"/></el-form-item>
              <el-form-item ><template #label><span title="aae019">经办人</span></template><el-input v-model="lxFp.form.aae019" readonly/></el-form-item>
              <el-form-item ><template #label><span title="aae020">经办机构</span></template><el-input v-model="lxFp.form.aae020" readonly/></el-form-item>
              <el-form-item ><template #label><span title="aae036">经办日期</span></template><el-input v-model="lxFp.form.aae036" readonly/></el-form-item>
            </el-form>
            <div style="display:flex;gap:8px">
              <wb-dsf-tip menu="人才派遣管理(资金管理)" :page="t.page" area="发票信息新增弹窗" btn="保存"
                note="旧 tdlx_dialog.js doSave(:74-121): 八明细 null→'0'+parseFloat 八件和 vs 发票总额→「各项目金额合计与发票总额不一致，请核实!」(:118 半角叹号实锚·浮点累加=旧 != 松等同形)→REQ-8097c0f7d6904ed0814565c80e37b7dd save(tb99Store __state:'new'→SEQ_TB99_ATB990 发号 atb990)→「保存成功。」(:115 句号)·弹窗不关=旧同款(关弹窗触发 doQuery 刷新)">
                <el-button type="primary" size="small" :loading="lxFp.busy" @click="lxFpSave">保存</el-button>
              </wb-dsf-tip>
              <el-button size="small" @click="lxFp.open = false">关闭</el-button>
            </div>
          </el-dialog>
          <!-- dab 工资账号编辑弹窗(303 批 I032 P3: 旧 tddab QS 选人→表单整页形→弹窗承载形变) -->
          <el-dialog v-if="t.key === 'dab'" v-model="dabEdit.open" :title="dabEdit.isNew ? '工资账号新增' : '工资账号修改'" width="720px" top="5vh" destroy-on-close>
            <el-form v-if="dabEdit.isNew" inline size="small" @submit.prevent>
              <el-form-item label="检索员工(姓名前缀)">
                <el-input v-model="dabEdit.q" placeholder="如: 张" style="width:160px" @keyup.enter="dabQSearch"/>
              </el-form-item>
              <wb-dsf-tip menu="人才派遣管理(查询与事项)" :page="t.page" area="工资账号新增弹窗" btn="检索"
                note="旧 qsSelect tddab_cont.js:10-19 同构: resetForm→query aac003 前缀→bind 查回行; 旧 QS configId=tc90 aae100='1' 预置=页签固定过滤同源">
                <el-button type="primary" size="small" :loading="dabEdit.qBusy" @click="dabQSearch">检索</el-button>
              </wb-dsf-tip>
              <el-button size="small" :disabled="!dabEdit.qSel" @click="dabPick">带入该员工</el-button>
            </el-form>
            <el-table v-if="dabEdit.isNew" :data="dabEdit.qRows" size="small" border height="180"
              highlight-current-row @current-change="r => dabEdit.qSel = r" style="margin-bottom:8px">
              <el-table-column prop="aac003" label="姓名" min-width="90"/>
              <el-table-column prop="aac002" label="身份证" min-width="150"/>
              <el-table-column prop="atb931" label="结算单元" min-width="140" show-overflow-tooltip/>
              <el-table-column prop="bbb001" label="工资帐号" min-width="110"/>
            </el-table>
            <el-form label-width="170px" size="small" @submit.prevent>
              <el-form-item v-for="c in DAB_FIELDS" :key="c"><template #label><span :title="c">{{ zh(c) }}</span></template>
                <el-input :model-value="dabShow(c)" :disabled="c !== 'bbb001'"
                  @update:model-value="v => dabEdit.row[c] = v"/>
              </el-form-item>
            </el-form>
            <div style="margin-top:8px;display:flex;gap:8px">
              <wb-dsf-tip menu="人才派遣管理(查询与事项)" :page="t.page" area="工资账号编辑弹窗" btn="保存"
                note="旧 doSave tddab_cont.js:20-34: validate「请校验必录项！」(bbb001 空)→isModifiedAndValidate 无修改静默不发→REQ-08b24c93 update(store=tc90Store 单支显式传)→「保存成功」→刷新">
                <el-button type="primary" size="small" :loading="dabEdit.busy" @click="dabSave">保存</el-button>
              </wb-dsf-tip>
              <el-button size="small" @click="dabEdit.open = false">关闭</el-button>
            </div>
          </el-dialog>
          <!-- iw 补缴新增/修改弹窗(349 批 I063 P3: 旧 tdiw_dialog_addmodify.jsp 整面·17 字段 desc verbatim·
               850×85% 宽承载=el-dialog width 85%; TitlePane「到账信息」旧 quirk 不搬如实记) -->
          <el-dialog v-if="t.key === 'iw'" v-model="iwFp.open" :title="iwFp.isNew ? '补缴信息新增' : '补缴信息修改'"
            width="85%" top="5vh" destroy-on-close @closed="iwClosed">
            <el-form v-if="iwFp.isNew" inline size="small" @submit.prevent>
              <el-form-item label="检索员工(身份证前缀)">
                <el-input v-model="iwFp.q" placeholder="如: 2201" style="width:200px" @keyup.enter="iwQSearch"/>
              </el-form-item>
              <wb-dsf-tip menu="人才派遣管理(查询与事项)" :page="t.page" area="补缴信息新增弹窗" btn="检索"
                note="旧 QS configId=tc90_2(dialog jsp:66 meta)+qsSelectAac002(dialog js:23-33): aac002 检索→tc90Store setCondition atc900=N→REQ-26f2b364→copyFrom tc90 row0→tc40 row0(all/all 除 system 列); 弹窗检索列=身份证号/姓名/单位名称三列 verbatim">
                <el-button type="primary" size="small" :loading="iwFp.qBusy" @click="iwQSearch">检索</el-button>
              </wb-dsf-tip>
              <el-button size="small" :disabled="!iwFp.qSel" @click="iwPick">带入该员工</el-button>
            </el-form>
            <el-table v-if="iwFp.isNew" :data="iwFp.qRows" size="small" border height="160"
              highlight-current-row @current-change="r => iwFp.qSel = r" style="margin-bottom:8px">
              <el-table-column prop="aac002" label="身份证号" min-width="150"/>
              <el-table-column prop="aac003" label="姓名" min-width="100"/>
              <el-table-column prop="aab004" label="单位名称" min-width="200" show-overflow-tooltip/>
            </el-table>
            <el-form label-width="210px" size="small" @submit.prevent>
              <el-form-item v-for="c in IW_FIELDS" :key="c" :label="IW_ZH[c] + '(' + c + ')'">
                <el-input v-if="IW_EDIT.includes(c)" :model-value="iwShow(c)"
                  @update:model-value="v => { iwFp.row[c] = v; if (IW_MONEY.includes(c)) iwSum(); }"/>
                <el-input v-else :model-value="iwShow(c)" readonly/>
              </el-form-item>
            </el-form>
            <div style="margin-top:8px;display:flex;gap:8px">
              <wb-dsf-tip menu="人才派遣管理(查询与事项)" :page="t.page" area="补缴编辑弹窗" btn="保存"
                note="旧 doSave(tdiw_dialog_addmodify.js:67-74): isModifiedAndValidate(form_1 无修改静默不 POST)→REQ-0b280d12 save→「保存成功。」(:74 带句号 verbatim·showMsg 后不关弹窗不刷新=忠实; 刷新挂弹窗关闭=旧 cont onComplete doQuery 同构); 新增支 atc400 勿传=JPA 序列发号(执行器协议)">
                <el-button type="primary" size="small" :loading="iwFp.busy" @click="iwSave">保存</el-button>
              </wb-dsf-tip>
              <el-button size="small" @click="iwFp.open = false">关闭</el-button>
            </div>
          </el-dialog>
          <!-- hdd 费用清单详细弹窗(303 批 I044 P3: 旧 tdhdd_dialog_tb96 整面) -->
          <el-dialog v-if="t.key === 'hdd'" v-model="fy96.open" title="费用清单详细" width="92%" top="4vh" destroy-on-close>
            <el-table :data="fy96.rows" v-loading="fy96.busy" size="small" border height="440" style="margin-top:4px">
              <el-table-column v-for="c in FY96_FIXED.concat(FY96_HDR)" :key="c" :prop="c" min-width="110" show-overflow-tooltip>
                <template #header>
                  <div style="line-height:1.15;padding:1px 0">
                    <div>{{ zh(c) }}</div>
                    <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                  </div>
                </template>
              </el-table-column>
            </el-table>
            <div style="margin-top:8px;display:flex;gap:8px">
              <el-button size="small" @click="fy96.open = false">关闭</el-button>
            </div>
          </el-dialog>
          <!-- nb 钻取弹窗(331 批 I002 P3: 旧 tdnb 七弹窗位统一壳=dialog js 六文件五行集同构; 列集 NB_DLG_COLS 逐文件 jsp header verbatim) -->
          <el-dialog v-if="t.key === 'nb'" v-model="nb.dlg.open" :title="nb.dlg.title" width="92%" top="4vh" destroy-on-close>
            <el-table :data="nb.dlg.rows" v-loading="nb.dlg.busy" size="small" border height="440" style="margin-top:4px">
              <el-table-column v-for="c in nb.dlg.cols" :key="c" :prop="c" min-width="110" show-overflow-tooltip>
                <template #header>
                  <div style="line-height:1.15;padding:1px 0">
                    <div>{{ zh(c) }}</div>
                    <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                  </div>
                </template>
                <template #default="{ row }">
                  <span v-if="c === 'atb96z'">{{ blZh(nb.codes96z, row.atb96z) }}</span>
                  <span v-else-if="c === 'atb976'">{{ blZh(nb.codes976, row.atb976) }}</span>
                  <span v-else>{{ row[c] == null ? '' : row[c] }}</span>
                </template>
              </el-table-column>
            </el-table>
            <div style="margin-top:8px;display:flex;gap:8px">
              <el-button size="small" @click="nb.dlg.open = false">关闭</el-button>
            </div>
          </el-dialog>
          <!-- na 钻取弹窗(333 批 I001 P3: 旧 tdna 八弹窗位统一壳=dialog js 四文件行集同构; 列集 NA_DLG_COLS 逐文件 jsp header verbatim·列头 zh+物理名双行=NB_DLGS 同形) -->
          <el-dialog v-if="t.key === 'na'" v-model="na.dlg.open" :title="na.dlg.title" width="92%" top="4vh" destroy-on-close>
            <el-table :data="na.dlg.rows" v-loading="na.dlg.busy" size="small" border height="440" style="margin-top:4px">
              <el-table-column v-for="c in na.dlg.cols" :key="c" :prop="c" min-width="110" show-overflow-tooltip>
                <template #header>
                  <div style="line-height:1.15;padding:1px 0">
                    <div>{{ zh(c) }}</div>
                    <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                  </div>
                </template>
                <template #default="{ row }">
                  <span>{{ naCell(c, row) }}</span>
                </template>
              </el-table-column>
            </el-table>
            <div style="margin-top:8px;display:flex;gap:8px">
              <el-button size="small" @click="na.dlg.open = false">关闭</el-button>
            </div>
          </el-dialog>
          <!-- df 工资模板维护弹窗(305 批 I023 P3: 旧 tddf_dialog_addAa80.jsp 800×500 整面·仅新增支可达) -->
          <el-dialog v-if="t.key === 'df'" v-model="dfDlg.open" title="工资模板维护" width="800px" top="6vh" destroy-on-close @closed="dfDlgClosed">
            <el-form label-width="150px" size="small" style="max-width:640px" @submit.prevent>
              <el-form-item ><template #label><span title="aaa801">模板名称</span></template>
                <el-input v-model="dfDlg.row.aaa801" maxlength="50" placeholder="模板名称"/>
              </el-form-item>
              <el-form-item ><template #label><span title="aaa802">是否默认模板</span></template>
                <el-select v-model="dfDlg.row.aaa802" style="width:120px" placeholder="0/1">
                  <el-option value="1" label="1"/><el-option value="0" label="0"/>
                </el-select>
              </el-form-item>
              <el-form-item ><template #label><span title="aae013">备注</span></template>
                <el-input v-model="dfDlg.row.aae013" type="textarea" :rows="2" maxlength="100"/>
              </el-form-item>
              <el-form-item ><template #label><span title="aae019">经办人</span></template><el-input :model-value="dfFmt(dfDlg.row.aae019)" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aae020">经办机构</span></template><el-input :model-value="dfFmt(dfDlg.row.aae020)" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aae036">经办日期</span></template><el-input :model-value="dfFmt(dfDlg.row.aae036)" disabled/></el-form-item>
            </el-form>
            <div style="margin-top:8px;display:flex;gap:8px">
              <wb-dsf-tip menu="人才派遣管理(派遣费用管理)" :page="t.page" area="工资模板维护弹窗" btn="保存"
                note="旧 dialog doSave(tddf_dialog_addAa80.js:9-28): isModifiedAndValidate 必录校验(label=aa80Store.ds.js metaData·「[模板名称]/[是否默认模板]校验未通过」形制)+模板名称重名门(:15 HQL count 新增支不排自身→REQ-tddf_dialog_addAa80-Q store=aa80Store 单支)「【模板名称】不能重复!」(:18)+REQ-tddf_dialog_addAa80-U→doSaveAa80(SERVICE 契约 {aa80,aae011}=网关 :303-:308·aaa802='1' 新支清其余默认=默认模板互斥 TddCases :144-:151·重放战役 49 册 WZ-01 旧侧实弹在案)→「保存成功!」(:23·弹窗不关=旧 save 回调同款, 关闭时父 onComplete resetForm=旧 :124-:126 同拍 dfDlgClosed)">
                <el-button type="primary" size="small" :loading="dfDlg.busy" @click="dfDlgSave">保存</el-button>
              </wb-dsf-tip>
              <el-button size="small" @click="dfDlg.open = false">关闭</el-button>
            </div>
          </el-dialog>
          <!-- ═══ 单313 I010 bo 双击详情弹窗(旧 tdbo_cont.js:26+tdbb_dialog_detail.jsp 883 行 7 FieldSet 只读整面)·单409w4 批1③ bc 蓝链复用同弹窗(旧 tdbc openDialog :187-200 同文件 580×1200) ═══ -->
          <el-dialog v-if="t.key === 'bo' || t.key === 'bc'" v-model="st.bod.open" title="员工详细信息" width="92%" top="4vh" destroy-on-close>
            <div v-loading="st.bod.busy" style="max-height:70vh;overflow:auto">
              <div style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>结算单元信息</b>
                <el-form inline size="small" style="margin-top:6px" @submit.prevent>
                  <el-form-item v-for="fd in BOD_TB93" :key="fd[0]" :label="fd[1]">
                    <el-input :model-value="boV(st.bod.tb93, fd[0])" disabled style="width:170px"/>
                  </el-form-item>
                </el-form>
              </div>
              <div style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>员工基本信息</b>
                <el-form inline size="small" style="margin-top:6px" @submit.prevent>
                  <el-form-item v-for="fd in BOD_G1" :key="fd[0]" :label="fd[1]">
                    <el-input v-if="!fd[2]" :model-value="boV(st.bod.row, fd[0])" disabled style="width:170px"/>
                    <span v-else style="color:#909399;font-size:12px">旧照片通道不在新平台=占位申报</span>
                  </el-form-item>
                </el-form>
              </div>
              <div style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>合同/协议信息</b>
                <el-form inline size="small" style="margin-top:6px" @submit.prevent>
                  <el-form-item v-for="fd in BOD_G2" :key="fd[0]" :label="fd[1]">
                    <el-input :model-value="boV(st.bod.row, fd[0])" disabled style="width:170px"/>
                  </el-form-item>
                </el-form>
              </div>
              <div v-if="st.bod.fls3" style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>退休三方协议信息</b>
                <el-form inline size="small" style="margin-top:6px" @submit.prevent>
                  <el-form-item v-for="fd in BOD_G3" :key="fd[0]" :label="fd[1]">
                    <el-input :model-value="boV(st.bod.row, fd[0])" disabled style="width:170px"/>
                  </el-form-item>
                </el-form>
              </div>
              <div style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>社保公积金信息</b>
                <el-form inline size="small" style="margin-top:6px" @submit.prevent>
                  <el-form-item v-for="fd in BOD_G4" :key="fd[0]" :label="fd[1]">
                    <el-input :model-value="boV(st.bod.row, fd[0])" disabled style="width:170px"/>
                  </el-form-item>
                </el-form>
              </div>
              <div style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>工资账号及经办信息</b>
                <el-form inline size="small" style="margin-top:6px" @submit.prevent>
                  <el-form-item v-for="fd in BOD_G5" :key="fd[0]" :label="fd[1]">
                    <el-input :model-value="boV(st.bod.row, fd[0])" disabled style="width:170px"/>
                  </el-form-item>
                </el-form>
              </div>
              <div style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>基本信息备注</b>
                <el-form size="small" style="margin-top:6px">
                  <el-form-item label="备注" style="width:100%">
                    <el-input :model-value="boV({ aae013: st.bod.note }, 'aae013')" disabled type="textarea" :rows="2"/>
                  </el-form-item>
                </el-form>
              </div>
              <div class="kv">附件域(1寸照片/身份证复印件/户口本复印件)=旧 doAjax tdba_tdbaAjax photoTemp 通道不存在于新平台=占位申报; 档案/职称/户籍大段旧注释死=不搬如实记</div>
            </div>
            <template #footer>
              <el-button size="small" @click="st.bod.open = false">关闭</el-button>
            </template>
          </el-dialog>
          <!-- ═══ 单313 I005 bc① jbxx 基本信息变更(不审核)(旧 tdbc_dialog_jbxx.jsp 420 行 48 字段直改 AC01) ═══ -->
          <el-dialog v-if="t.key === 'bc'" v-model="st.jbx.open" title="员工基本信息变更(身份证号码、姓名除外)" width="92%" top="4vh" destroy-on-close>
            <div v-loading="st.jbx.busy" style="max-height:66vh;overflow:auto">
              <div style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>基本信息</b>
                <el-form inline size="small" style="margin-top:6px" @submit.prevent>
                  <el-form-item v-for="fd in JBX_G1" :key="fd[0]" :label="fd[1]">
                    <el-input v-if="fd[0] !== 'age'" v-model="st.jbx.form[fd[0]]" :disabled="!!fd[2]" style="width:180px"/>
                    <el-input v-else :model-value="jbxAge" disabled style="width:80px"/>
                  </el-form-item>
                </el-form>
              </div>
              <div style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>学历信息</b>
                <el-form inline size="small" style="margin-top:6px" @submit.prevent>
                  <el-form-item v-for="fd in JBX_G2" :key="fd[0]" :label="fd[1]">
                    <el-input v-model="st.jbx.form[fd[0]]" style="width:180px"/>
                  </el-form-item>
                </el-form>
              </div>
              <div style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>职业资格信息</b>
                <el-form inline size="small" style="margin-top:6px" @submit.prevent>
                  <el-form-item v-for="fd in JBX_G3" :key="fd[0]" :label="fd[1]">
                    <el-input v-model="st.jbx.form[fd[0]]" style="width:180px"/>
                  </el-form-item>
                </el-form>
              </div>
              <div style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>用工信息</b>
                <el-form inline size="small" style="margin-top:6px" @submit.prevent>
                  <el-form-item v-for="fd in JBX_G4" :key="fd[0]" :label="fd[1]">
                    <el-input v-model="st.jbx.form[fd[0]]" :disabled="!!fd[2]" style="width:180px"/>
                  </el-form-item>
                </el-form>
              </div>
            </div>
            <template #footer>
              <wb-dsf-tip menu="人才派遣管理(查询与事项)" :page="t.page" area="基本信息变更(不审核)弹窗" btn="保存"
                note="旧 tdbc_dialog_jbxx.js doSave :10-:17: isModifiedAndValidate(无修改静默不发=304 恒行·JSP 零 required 直过)→REQ-04f33743 ac01Store 直改(不审核路径无门)→showMsg「保存成功。」verbatim; 公民身份号码/姓名两只读=标题「除外」verbatim; age=AC01 aac006 推算显示(旧 age 解析回填同语义)">
                <el-button type="primary" size="small" :loading="st.jbx.busy" @click="jbxSave">保存</el-button>
              </wb-dsf-tip>
              <el-button size="small" @click="st.jbx.open = false">关闭</el-button>
            </template>
          </el-dialog>
          <!-- ═══ 单313 I005 bc② mod1 变更基本信息(旧 tdbc_dialog_mod1.jsp 172 行 9 desc 双 form) ═══ -->
          <el-dialog v-if="t.key === 'bc'" v-model="st.mod1.open" title="员工基本信息变更" width="900px" top="6vh" destroy-on-close>
            <div v-loading="st.mod1.busy">
              <div style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>变更前(TC90 现值)</b>
                <el-form inline size="small" style="margin-top:6px" @submit.prevent>
                  <el-form-item label="公民身份号码(变更前)"><el-input :model-value="st.mod1.form.aac002" disabled style="width:220px"/></el-form-item>
                  <el-form-item label="性别(变更前)"><el-input :model-value="st.mod1.form.aac004" disabled style="width:100px"/></el-form-item>
                  <el-form-item label="姓名(变更前)"><el-input :model-value="st.mod1.form.aac003" disabled style="width:140px"/></el-form-item>
                </el-form>
              </div>
              <div style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>变更后(审核申请)</b>
                <el-form inline size="small" style="margin-top:6px" @submit.prevent>
                  <el-form-item label="公民身份号码(变更后)">
                    <el-input v-model="st.mod1.form.aac002_" style="width:220px" @blur="mod1IdBlur"/>
                  </el-form-item>
                  <el-form-item label="性别(变更后)"><el-input :model-value="st.mod1.form.aac004_" disabled style="width:100px"/></el-form-item>
                  <el-form-item label="姓名(变更后)">
                    <el-input v-model="st.mod1.form.aac003_" style="width:140px" @change="mod1NameChange"/>
                  </el-form-item>
                </el-form>
                <el-form inline size="small" @submit.prevent>
                  <el-form-item label="审核类型"><el-input model-value="25-员工基本信息审核" disabled style="width:170px"/></el-form-item>
                  <el-form-item label="审核标志"><el-input model-value="1-未审核" disabled style="width:120px"/></el-form-item>
                  <el-form-item label="审核内容"><el-input v-model="st.mod1.atb913" type="textarea" :rows="2" style="width:420px"/></el-form-item>
                </el-form>
              </div>
            </div>
            <template #footer>
              <wb-dsf-tip menu="人才派遣管理(查询与事项)" :page="t.page" area="变更基本信息弹窗" btn="保存"
                note="旧 tdbc_dialog_mod1.js doSave :18-:47: isModifiedAndValidate(必录 aac002_/aac003_=initPage setRequired verbatim)+无变更项目门(新旧同值)「无变更项目!」+TC92 atb910=0/TB91 atb912='2' saveWithOther×2 pk 互链(→/wb/tdbc-mod1-save 服务端单事务等价·aab00e/atb931 服务端自取=承载形变)→setReturn(1)+close→父 onComplete alert「您当前申请的《员工基本信息变更》已经提交成功，请等待审核！」(无 doQuery=新同); 身份证 blur=旧 doCheckAac002(:73-:126) PRC_PARSE_AAC002 等价(/wb/parse-aac002)「身份证号码不符合规则」/重名「该身份证号码在系统中的姓名为【X】!」+回填 atb913 无叹号形 verbatim; 姓名 change=旧 doSetAtb913(:50-:70)「姓名未发生变化!」+atb913 有叹号形 verbatim">
                <el-button type="primary" size="small" :loading="st.mod1.busy" @click="mod1Save">保存</el-button>
              </wb-dsf-tip>
              <el-button size="small" @click="st.mod1.open = false">关闭</el-button>
            </template>
          </el-dialog>
          <!-- ═══ 单313 I005 bc③ htbg 变更合同信息(审核)(旧 tdbc_dialog_htbg.jsp 910 行 106 desc 7 FieldSet 双轨) ═══ -->
          <el-dialog v-if="t.key === 'bc'" v-model="st.htb.open" title="员工合同信息变更(审核)" width="92%" top="4vh" destroy-on-close>
            <div v-loading="st.htb.busy" style="max-height:66vh;overflow:auto">
              <div v-for="g in HTB_GROUPS" :key="g.t" style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>{{ g.t }}</b>
                <el-form v-for="(rw, ri) in g.rows" :key="ri" inline size="small" style="margin-top:6px" @submit.prevent>
                  <el-form-item v-for="fd in rw" :key="fd[0]" :label="fd[1] || zh(fd[0])">
                    <el-input v-if="fd[2] === 'edit'" v-model="st.htb.atb913" type="textarea" :rows="2" style="width:420px"/>
                    <el-input v-else v-model="st.htb.form[fd[0]]" :disabled="!!fd[2] || (!st.htb.leader && HTB_LEADER_OFF.includes(fd[0]))" style="width:180px"/>
                  </el-form-item>
                </el-form>
              </div>
            </div>
            <template #footer>
              <wb-dsf-tip menu="人才派遣管理(查询与事项)" :page="t.page" area="变更合同信息(审核)弹窗" btn="保存"
                note="旧 tdbc_dialog_htbg.js doSave(:31-:56): isValidate(JSP 零 required=直过)→MessageBox.confirm「是否确认提交变更信息，提交后将不能进行修改。」verbatim→tc92Store_cb atb910=atc900/tb91 atb912='2' atb91z=0 saveWithOther×2 pk 互链(→/wb/tdbc-htbg-save 服务端单事务等价·aab00e/atb931 服务端自取=承载形变)→setReturn(1)+close→父 onComplete alert「您当前申请的《员工合同信息变更》已经提交成功，请等待审核！」+doQuery; 九个 onChange connect 全注释死=六门基数区间校验+折算联动全死面不搬; 非 leader 12 组 disabled verbatim(:745-:760)">
                <el-button type="primary" size="small" :loading="st.htb.busy" @click="htbSave">保存</el-button>
              </wb-dsf-tip>
              <el-button size="small" @click="st.htb.open = false">关闭</el-button>
            </template>
          </el-dialog>
        </el-tab-pane>
      </el-tabs>
    </div>
    `,
    setup() {
      onMounted(onMountedAll);
      onUnmounted(WB.layoutKit.hook(relayout397)); // 单397 模式切换即时重算已载网格列
      return { st, TABS, gridTabs: TABS.filter(t => !t.form), zh: WB.zh, fmtCol, fmtDT, BOD_G1, BOD_G2, BOD_G3, BOD_G4, BOD_G5, BOD_TB93, EXPORT_EMPTY, HTB_DUALS, HTB_GROUPS, HTB_LEADER_OFF, JBX_G1, JBX_G2, JBX_G3, JBX_G4, OPS, advAdd, advClear, advCount, advDel, bl, blCodeLoad, blConfirm, blOldName, blResetFace, blToNew, blToNewAll, blToOld, blToOldAll, blZh, boDetOpen, boV, buildQ, clearF, condExport, condImportFile, condPick, curYm, defCols, expClient, expCols, expServer, htbOpen, htbSave, jbxAge, jbxDirty, jbxOpen, jbxSave, load, loadUnits, lxOpts, mod1IdBlur, mod1NameChange, mod1Open, mod1Save, onDbl, onGridSel, onGridSelAll, onMountedAll, onSave, onUnitChange, pickAll, pickDef, saveCols, boPrint, boPrint1, boPrintSY, api }; // 单542 C16-C18 bo 三打印键
    },
  };
})();
