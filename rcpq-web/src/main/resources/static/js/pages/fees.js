/* 费用查询与模板页(单388 菜单重组·旧树 d 组「派遣费用管理」查询/维护侧): 原 query.js
   五混挂页机械切片——da 工资细项/dab 账号维护(303 批弹窗)/df 模板维护整面(305 批)/dc 导入
   工资维护/dag 险金计算器; 处理器 verbatim(work/ddcp_menu/split388.py)。
   深链接 ?tab=fees&sub=df 型。 */
(() => {
  const { reactive, onMounted, onUnmounted } = Vue;
  const { api } = WB;
  const { ElMessage } = ElementPlus;

  const curYm = () => { const d = new Date();
    return String(d.getFullYear()) + String(d.getMonth() + 1).padStart(2, "0"); };

  const TABS = [
    { key: "da", label: "工资项目细项设置", page: "派遣工资 tdda_cont", note: "V_AB01_TB90_TB93 单位宽视图(旧 tdda 主网格 v_ab01_tb90_tb93Store_L 同款, 152 pin; 原 tb90 基表路由系候选序错位)→AA90 细项(updateAa90 路由在网关族)", sort: "aae036",
      q: "REQ-tdda_cont-tb90Store-Q", store: "v_ab01_tb90_tb93Store_L" },
    { key: "dab", label: "工资账号维护", page: "派遣工资 tddab_cont", sort: "aae036",
      note: "TC90 工资账号(SERVICE); 固定过滤 aae100='1'(299 池② I032 P4: 旧 qs_1 员工弹窗 configId=tc90 无条件 setBindingVars aae100='1'——旧 QuickSearchConfig.xml tc90 节 @value 注入点实锚, 旧面只见在册员工 48,887 vs 新全量 53,017; 新侧工作台化=弹窗语义落网格面过滤, 形态改铸如实注记)",
      q: "REQ-470083e72d86488fb7a69019c3361af1",
      fixed: [{ c: "aae100", o: "eq", v: "1" }] },
    { key: "df", label: "工资细项模板维护", page: "派遣工资 tddf_cont", note: "AA80 模板(SERVICE; doSaveAa80/81 路由在册); 明细域+模板弹窗+4 写键整腿=305 批 I023 P3(「通路备而 UI 缺」翻案·旧 tddf_cont.js 亲读): 行点击带出明细(aa81Store 显式传=301 候选序恒行·旧 doCheckSelect :187-:194 同构)+明细 6 列行内编辑承载形变(旧 jsp :49 rowEdit singleClickEdit)+保存/新增细项/删除细项/新增模板 4 键门链 verbatim+模板弹窗(修改支=旧 dialogData{} 唯一入口恒空不可达·REQ-tddf_dialog_addAa80-Q 死路径如实记); 主网格排序勘正 aae036→aaa802 desc=旧服务端 aa80Store_L.datastore.xml :123 orderby「aaa802 desc,aae036 desc」首键(305 考据·I023册 ⑤1「旧 ds 无排序键」系客户端层观察勘正·次键 aae036 QueryExecutor 单列形制不达=形制申报〔单311 引擎多键扩形后**双键真形收编**=sort「aaa802,aae036」order「desc,desc」verbatim=旧 :123 形〕)", sort: "aaa802,aae036", order: "desc,desc",
      q: "REQ-tddf_cont-Q" },
    { key: "dc", label: "导入工资信息维护", page: "派遣工资 tddc_cont", note: "V_AB01_TB90_TB93 单位宽视图(旧 tddc 主网格 v_ab01_tb90_tb93Store_L 同款, 152 pin); /import/tddc 等价表单路线在册", sort: "aae036",
      q: "REQ-tddc_cont-tb90Store-Q", store: "v_ab01_tb90_tb93Store_L" },
    { key: "dag", label: "险金计算器查询", page: "险金计算器 tddag_cont", sort: "aae036",
      note: "TC01 险金计算结果行(页名按旧登记「险金计算器」更正, 09册裁决②; 原「到账批次查询」系页名错挂); 查询腿活; 结算单元必录门+所属年月预填=旧面前置门族(299 池② I035 P4: 旧 doQuery :37-39 form_1.validate 拦「请校验必录项!」+page_init :5 ksny 预填当前月用户可清; 计算键=409 子波2 补挂 doCreate :24-47 逐字·PKG_费用结算.PRC_险金计算器 2 参)",
      q: "REQ-1ad4d531c0d245dbb60866f367945c03",
      fields: [{ col: "atb930", label: "结算单元", kind: "unit", required: true }],
      preset: { col: "ksny", val: "@curYm" } },
  ];

  /* 单468 批6(f9 批6 加速令·2026-12-19): fees 站码表翻译 13 键。旧锚 jsp 亲读
     (tdda:138/:139/:141/:142+tddc:123/:124/:125/:127/:128/:132+tddf:30/:51/:55 cell+CL
     逐行=lemis_codelist_* 真锚)+PG/Oracle 备份库 aa10 双侧逐类实拍全同(2026-12-19 DbQ:
     ATB90AE 4=01 劳务派遣/02 人才派遣/03 人事代理/04 岗位外包·AAA802 2=0 否/1 是·
     AAA901 12·ACB208 2=0 未冻结/1 已冻结)+数据域 hit-rate 实拍(work/ddcp510/
     b6_domain_probe.txt): da/dc=v_ab01_tb90_tb93 8 列全 100%(aab00e 3/3·atb904 1322/1322·
     atb90aa 1137/1137·atb90y 1322/1322·atb90ae 1322/1322·atb90r 1322/1322·atb90t 793/793)·
     df=aa80 aaa802 397/397+aa81 aaa901 617/617{1,2,3,4,9,10,11,12}+acb208 616/617{0}。
     考据目标=功能等价基线(用户 2026-12-19 终裁): 确认挂表正确+hit-rate 如实·非复刻旧显示。
     dag 险金计算器 4 行不注册=虚翻防线(hit=0%: tc01.aac002=身份证串/baa200=金额
     608.50/daa002=0.00×70/atb90t=0.00×946——旧 tddag:82/:86/:87/:98 CL meta 名义锚而
     数据域恒 miss=接线即虚翻·506 裁② ABP001 同律·扩充令②「查无此码→维持裸码如实注
     数据非码值·功能正确态」)。dc|aab020 查询下拉已译(单299 白名单)网格列判留 dyn12
     盲区=unitfile|azad|aab020 同形。acb208 列在 aa81 明细行内编辑控件(旧 jsp :49 rowEdit
     singleClickEdit+CL=编辑下拉显示码表名)→dfd 编辑 select options 同步 label 化。 */
  const FEES_CODEFMT = {
    // da 工资项目细项 / dc 导入工资(v_ab01_tb90_tb93 宽视图列·两侧 aa10 在册)
    aab00e: "AAB00E", atb904: "ATB904", atb90y: "ATB90Y", atb90aa: "ATB90AA",
    atb90ae: "ATB90AE", atb90r: "ATB90R", atb90t: "ATB90T",
    // df 工资细项模板(aaa802=aa80 主网格:30·aaa901/acb208=aa81 明细网格 :51/:55)
    aaa802: "AAA802", aaa901: "AAA901", acb208: "ACB208",
  };
  /* dag|atb90t 面级豁免: FEES_CODEFMT.atb90t 系 dc 面(793/793)注册·共享 v-for formatter
     外溢 dag 面(金额 0.00×946 恒 miss)=census 虚升防线——fmtCol 按 (className,property)
     豁免维持 raw(同 query.js QUERY_FMT_EXEMPT 形·scan401 改尺4 通名解析)。dag 其余三键
     aac002/baa200/daa002 未注册自然 raw。 */
  const FEES_FMT_EXEMPT = { dag: ["atb90t"] };
  const FMAPS = {};
  for (const f in FEES_CODEFMT) FMAPS[f] = reactive({});
  const FOPTS = {}; // {类目: [{v,zh}]} dfd 编辑 select options 同源形(批5 UCOPTS 同构)
  for (const f in FEES_CODEFMT) { const c = FEES_CODEFMT[f]; if (!FOPTS[c]) FOPTS[c] = reactive([]); }
  async function loadFeesCodes() { // AA10 正本拉取(逐族成功才覆写·失败保原码直显不白屏·批4 同形)
    const _maps = FMAPS; for (const f in _maps) WB.codeFmt[f] = _maps[f]; // 先注册后填(批8 同族刀·513 候勘件裁决扩围六站): 首渲读 reactive proxy 建 get 依赖, 键填触发重渲自动翻——尾行注册形=自动载入早于拉取完成即 raw 定格(批7 r6 课); audit.js 同键后写覆盖=同一 AA10 正本值等义零实害如实注
    const cats = [...new Set(Object.values(FEES_CODEFMT))];
    for (const cat of cats) {
      try {
        const rows = await api.wb("/codes?category=" + encodeURIComponent(cat));
        if (!rows || !rows.length) continue;
        for (const r of rows)
          for (const f in FEES_CODEFMT) {
            if (FEES_CODEFMT[f] !== cat) continue;
            FMAPS[f][String(r.aaa102)] = r.aaa103;
            FOPTS[cat].push({ v: String(r.aaa102), zh: r.aaa103 }); // 数组视图(排序按 aa10 返序)
          }
      } catch (e) { /* 拉取失败: 原码直显 */ }
    }
  }
  /* 网格显示层码表收割器(批4 query.js 形): className=t.key 携面键(EP 列配置含 className
     入 formatter column 参·element-plus.full.min.js 实文 n.formatter(t,n,a,o))→豁免面原值
     直显·否则 WB.fmtCell 查表 miss 保原值。df 明细网格 aaa901/acb208 显示列经 #default 槽
     {{ dfdZh(...) }} 同源查表(列槽含编辑态 formatter 不适用)。 */
  // 单470 批4: dab 面日期纯化分流(518 裁定显示层截 yyyy-MM-dd 复刻旧 91 形)·面级分流=
  // className==="dab"(批4 wire true-up: da/dc 两面 REQ wire cols 59 名无 aae036=显示零
  // 暴露不落刀如实注·dab REQ-470083e72 aae036 iso_t×20 实证)·非命中臂交回原收割器
  // (EXEMPT 豁免优先级不变·dag 面不进臂零变)·可逆=删臂+池即回批3 态。
  const FEE_DATE_COLS = ["aae036"];
  // 单470 批5 P1: df 面入臂(令 P1 CAND-only·wire 实证=REQ-tddf_cont-Q aae036 iso_t×20
  // ·主栅 allCols=Object.keys(rows[0]) wire 动态在显+dfd 明细栅 aae036 列 :1024 dfFmt
  // Date 分支外 iso 串 :513 原样透传=双暴露)·非命中臂交回原收割器(EXEMPT 豁免优先级
  // 不变·da/dc/dag 零变)·可逆=className 门去 "df"+还原两插值位即回批4 态。
  const FEE_B5_FACES = ["dab", "df"];
  // 单475 批2(B 层恒形·普查件 9af87a7/f9 五裁照准): 可选时刻列={col}__ts 虚拟键=同 wire 值
  // 第二显示槽(用户裁定·桥 claimed 20261220-475)。TS_ADD=本页 CUT 面→__ts 键集(pretui_b2
  // _final.json 为准: da/dab/df 各 aae036·dc 四行 DROP-wire无列不入)·基列在才入池=wire 漂移
  // 防御; 默认隐藏勾选即显(savedShow 交集形·标签走 WB.zh 特化 field-zh.js:2061 零动);
  // fmtDT=api.fmtDT 包装(批1 共享件 api.js:119)·fmtCol 518 裁定臂零动·expCols 过滤虚键。
  const TS_ADD = { da: ["aae036__ts"], dab: ["aae036__ts"], df: ["aae036__ts"] };
  const fmtDT = (row, column, cellValue) => api.fmtDT(cellValue);
  const fmtCol = (row, column, cellValue) => {
    if (FEE_B5_FACES.includes(column.className) && FEE_DATE_COLS.includes(column.property))
      return (cellValue == null || cellValue === "" ? "" : String(cellValue).slice(0, 10));
    const ex = FEES_FMT_EXEMPT[column.className];
    if (ex && ex.indexOf(column.property) >= 0) return cellValue; // dag|atb90t 翻案保 raw
    return WB.fmtCell(column.property, cellValue);
  };
  const dfdZh = (v, f) => WB.fmtCell(f, v); // df 明细显示 span 同源查表
  const acb208Opts = () => (FOPTS.ACB208 && FOPTS.ACB208.length ? FOPTS.ACB208 : [{ v: "0", zh: "0" }, { v: "1", zh: "1" }]); // 拉取失败回落裸码(旧形)

  const st = reactive({ tab: "da", grids: {}, units: [], unitsBusy: false, unitsLoaded: null, blSel: [],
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
  function load(k, page, size) {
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
  // ── I032 P3(303 批): dab 编辑域整腿(旧 tddab_cont.js :20-:46 亲读) ──
  // 旧形=QS 选人→jsid_form_tc90 表单(bbb001 工资帐号唯一可编辑 jsp:129/:132)→btn_save doSave:
  // validate 门「请校验必录项!」(:32)→isModifiedAndValidate 门(:22 无修改静默不 POST)→
  // REQ-08b24c93 update(:23)→「保存成功」(:26)。btn_add→resetForm(:35-:46): addRow 模板预填
  // {aae100:'1', aae011/017/019/020=本用户, aae036=当前时间}→bind row0(:7 connect)。QS 选人
  // qsSelect(:10-:19)=resetForm→query atc900=row.atc900→bind 查回行(已存在 TC90 行)⇒保存写腿
  // 实际语义=改已存在员工工资帐号(册面判语); addRow INSERT 分支 TC90 NOT NULL 族(aac002 等)
  // 未由模板覆盖=边缘路径不复刻(如实申报)。
  // 形制差异申报: QS 选人→网格选行+弹窗编辑(azbb/I071 承载形变先例同族); 新增键=模板预填+
  // 检索选人区(旧 QS 主路径同构); REQ-08b24c93 registry stores=[tc90Store] 单支显式传(301 批
  // 候选序恒行); 码表转译列不复刻(296 先例族)。
  const dabEdit = reactive({ open: false, isNew: false, row: {}, busy: false, q: "", qBusy: false, qRows: [], qSel: null });
  const DAB_FIELDS = ["aac003", "aac002", "aac004", "aac006", "atc901", "aae005", "ccc001",
    "atc90f", "atb90r", "atc90x", "atb904", "aab004", "aab004_1", "bbb001", "aae019", "aae020", "aae036"]; // 旧 jsp :41-:152 17 字段族(aab004/aab004_1 为单位两件)
  function dabTpl() { // resetForm :35-:46 模板预填同构
    const u = api.store.oper || {};
    return { aae100: "1", aae011: u.aae011 || "", aae017: u.aae017 || "", aae019: u.aae019 || "",
      aae020: u.aae020 || "", aae036: new Date() };
  }
  function dabEditOpen() { // 网格选行→弹窗(选行门=新面固有·lxv 文案形制)
    const g = st.grids.dab;
    if (!g.sel) { ElMessage.warning("请选择一条工资账号信息！"); return; }
    dabEdit.isNew = false; dabEdit.row = Object.assign({}, g.sel); dabEdit.open = true;
  }
  function dabAdd() { // 旧 btn_add→resetForm 模板预填(:7 connect)·检索选人区替代旧 QS(承载形变申报)
    dabEdit.isNew = true; dabEdit.row = Object.assign({}, dabTpl()); dabEdit.q = "";
    dabEdit.qRows = []; dabEdit.qSel = null; dabEdit.open = true;
  }
  async function dabQSearch() { // 旧 qsSelect :10-:19 同构: 前缀检索→选行带出(bind 查回行)
    const v = (dabEdit.q || "").trim(); if (!v) return;
    dabEdit.qBusy = true;
    try {
      const r = await api.iquery("REQ-470083e72d86488fb7a69019c3361af1",
        { store: "tc90Store", aac003__like: v, page: "1", pageSize: "20" });
      dabEdit.qRows = r.rows || [];
      if (!dabEdit.qRows.length) ElMessage.warning("未检索到员工");
    } catch (e) { ElMessage.error(e.message); }
    dabEdit.qBusy = false;
  }
  function dabPick() { if (dabEdit.qSel) { dabEdit.row = Object.assign({}, dabEdit.qSel); dabEdit.isNew = false; } }
  async function dabSave() {
    const row = dabEdit.row;
    if (row.bbb001 == null || String(row.bbb001).trim() === "") { ElMessage.error("请校验必录项!"); return; } // 旧 validate 门 :32 文案 verbatim
    const orig = st.grids.dab.sel;
    if (!dabEdit.isNew && orig && String(row.bbb001) === String(orig.bbb001)
      && String(row.atc900) === String(orig.atc900)) return; // 旧 isModifiedAndValidate(:22)=无修改静默不 POST
    dabEdit.busy = true;
    try {
      await api.interaction("REQ-08b24c93930d40c88de55e16ec4f24bc",
        { store: "tc90Store", rows: [Object.assign({}, row, { bbb001: row.bbb001, __state: "modified" })],
          aae011: api.store.oper.aae011 }); // registry stores=[tc90Store] 单支·显式传(301 恒行)
      ElMessage.success("保存成功"); // 旧 :26 verbatim
      dabEdit.open = false; load("dab");
    } catch (e) { ElMessage.error(e.message); }
    dabEdit.busy = false;
  }
  function dabShow(c) { // 弹窗字段显示(bbb001 唯一可编辑=旧 jsp:129/:132; aae036 Date→串显示)
    const v = dabEdit.row[c];
    if (c === "aae036" && v instanceof Date) {
      const p = n => String(n).padStart(2, "0");
      return v.getFullYear() + "-" + p(v.getMonth() + 1) + "-" + p(v.getDate()) + " " + p(v.getHours()) + ":" + p(v.getMinutes()) + ":" + p(v.getSeconds());
    }
    return v == null ? "" : String(v);
  }
  // ── I023 P3(305 批): df 明细域+模板弹窗+4 写键整腿(旧 tddf_cont.js/tddf_dialog_addAa80 亲读) ──
  // 旧形=主网格(AA80 aa80Store_L pageSize1000·服务端 orderby aaa802 desc,aae036 desc
  // =applicationContext-aa80Store_L.datastore.xml:123·I023册 ⑤1「无排序键」勘正实锚)+
  // 明细网格 jsid_grid_aa81(aa81Store·jsp :49 edit rowEdit singleClickEdit·6 列 fixed
  // aaa901/aaa902+header acb208/aae019/020/036)+4 写键(新增模板 jsid_add/新增工资细项
  // jsid_add_aa81/保存 jsid_save/删除工资细项 jsid_del)+QS 弹窗。unieap Status 常量
  // (Row.js:4-8/unieap-all.js 双证): NEWMODIFIED=1/NOTMODIFIED=2/DATAMODIFIED=3——
  // 旧 doCheckSelectAa81 :94「status==2(未改行)且 grid.isModified」=有未存改动时不许
  // 换行编辑; 旧 doSave :133-:135 全行 2→3 重标=全行重合并(服务端 merge 同值零写=净态
  // 等价·新侧仅脏行 delta 如实申报)。
  // 通道五码(registry :2521-:2580): REQ-tddf_cont-Q(查询·stores 候选序首 aa80Store_L,
  // 明细显式传 aa81Store)/REQ-tddf_cont-U(doSaveAa81 SERVICE·rows+aae011 网关 :310-:315
  // 契约·新行 INSERT+AA90 按(atb900,atb930)组克隆=TddCases.kt:161-:200)/REQ-ca7139469
  // (update 通用·__state:deleted 按主键)/REQ-tddf_dialog_addAa80-Q(弹窗修改支回显·旧
  // dialogData{} 唯一入口恒空=不可达死路径如实记)/REQ-tddf_dialog_addAa80-U(doSaveAa80
  // SERVICE·{aa80,aae011} 契约网关 :303-:308·aaa802='1' 新支清其余默认+修改支=旧 HQL
  // bug 忠实报错 TddCases.kt:135-:156)。删除关联门=模板级 count(AA90 by aaa800)(旧
  // :26 checkIsHave)→REQ-tdda_dialog_mod-aa90Store-Q 同实体查询码承接(跨页直用先例族·fy96/lxv 同款)。码表下拉不复刻(296 先例族): aaa901 自由码值输入(现网在用值域
  // 1-12=PG 实拍 2026-12-10)/acb208·aaa802 收敛 {0,1}(运行时实拍 616:1/396:1·'1'=默认
  // 模板=doSaveAa80 切换支实锚)。
  const dfd = reactive({ rows: [], sel: null, edit: null, editOrig: null, busy: false,
    page: 1, total: 0, pageSize: 10 }); // 明细域(旧 jsid_grid_aa81 承载); edit=当前编辑行(singleClickEdit 同构·editOrig=脏判基线)
  const dfDlg = reactive({ open: false, busy: false, row: {} }); // 工资模板维护弹窗(仅新增支可达=旧同款)
  function dfdDirty() { // grid.isModified 同构: 编辑行有未存改动(新行恒脏=NEWMODIFIED)
    if (!dfd.edit) return false;
    if (dfd.edit.__state === "new") return true;
    const strip = r => { const o = Object.assign({}, r); delete o.__state; return JSON.stringify(o); };
    return strip(dfd.edit) !== strip(dfd.editOrig);
  }
  function dfdOnMaster(row) { // 旧 doCheckSelect :187-:194: 主行点击带出(无脏门=未存明细随主行切换丢失=旧同款)
    dfd.edit = null; dfd.editOrig = null; dfd.sel = null;
    dfd.rows = []; dfd.total = 0; dfd.page = 1;
    if (row && row.aaa800 != null) dfdLoad(1);
  }
  async function dfdLoad(page, size) { // 旧 :188-:193 setCondition aaa800+REQ-tddf_cont-Q
    const sel = st.grids.df.sel;
    if (!sel || sel.aaa800 == null) return;
    dfd.page = page || 1; if (size) dfd.pageSize = size;
    dfd.busy = true;
    try {
      const r = await api.iquery("REQ-tddf_cont-Q", { store: "aa81Store",
        aaa800: String(sel.aaa800), sort: "aaa901,aae036", order: "asc,asc",
        page: String(dfd.page), pageSize: String(dfd.pageSize) }); // 排序=旧 aa81Store datastore orderby「aaa901,aae036」双升 verbatim(applicationContext-aa81Store.datastore.xml:131·单311 引擎多键扩形后双键真形收编·306「次键单列形制不达」申报升格销账)
      dfd.rows = r.rows || []; dfd.total = r.totalCount || 0;
    } catch (e) { ElMessage.error(e.message); }
    dfd.busy = false;
  }
  function dfdRowClick(row) { // 行点击=选行+进编辑(singleClickEdit 同构); 旧 doCheckSelectAa81 :93-:102 门
    dfd.sel = row;
    if (dfd.edit && row !== dfd.edit && dfdDirty()) {
      ElMessage.error("请先保存再修改!"); // 旧 :96 verbatim
      return;
    }
    dfd.edit = row; dfd.editOrig = Object.assign({}, row); // edit=行实例(模板编辑态判 ===s.row·305 勘A 自勘: 拷贝致编辑态永不激活)
  }
  function dfdAdd() { // 旧 doAddAa81 :150-:172
    const g = st.grids.df;
    if (!g.sel) { ElMessage.error("请先选择工资模板信息!"); return; } // 旧 :153 verbatim
    if (dfdDirty()) { ElMessage.error("请先保存再新增!"); return; } // 旧 :157 verbatim
    const u = api.store.oper || {};
    const row = { __state: "new", aaa800: g.sel.aaa800, aaa901: "", aaa902: "", acb208: "",
      aae019: u.aae019 || "", aae020: u.aae020 || "", aae036: new Date() }; // 旧 :161-:166 模板 verbatim(aaa901/902/acb208 旧 addRow 不预填=编辑器留空待填)
    dfd.rows.push(row); dfd.edit = row; dfd.editOrig = Object.assign({}, row); // edit=实例(勘A 同上)
    dfd.sel = dfd.rows[dfd.rows.length - 1];
  }
  async function dfdAaa902(v) { // 旧 doAaa902 :53-:90(el-input @change=编辑器提交时·unieap onChange 同拍)
    const fixed = String(v == null ? "" : v).replace(/,/g, "，"); // 旧 :55 半角逗号转全角
    if (fixed !== v) dfd.edit.aaa902 = fixed;
    const val = fixed;
    if (!val) return;
    try {
      const r = await api.iquery("REQ-tddf_cont-Q", { store: "aa81Store",
        aaa800: String(dfd.edit.aaa800), aaa902: val, page: "1", pageSize: "50" });
      const rowsDb = r.rows || [];
      const srvCount = dfd.edit.__state === "new" ? (r.totalCount || 0)
        : rowsDb.filter(x => String(x.aaa810) !== String(dfd.editOrig.aaa810)).length; // 旧 :62-:64 修改支排自身 aaa810
      const inGrid = dfd.rows.filter(x => x.aaa902 === val && x !== dfd.sel).length + 1; // 旧 :76-:89 行内 countValue(含自身>1=他人重名)
      if (srvCount > 0 || inGrid > 1) {
        ElMessage.error("该细项名称已经存在，不允许重复。"); // 旧 :66-:73/:83-:89 verbatim(alert→toast 形制)
        dfd.edit.aaa902 = ""; // 旧 :71/:87 编辑器清值
      }
    } catch (e) { ElMessage.error(e.message); }
  }
  async function dfdSave() { // 旧 doSave :130-:148
    if (!dfdDirty()) return; // 旧 :131 isModifiedAndValidate 无修改静默(303 dab 同款先例)
    const e = dfd.edit;
    const miss = [["aaa901", "工资项目"], ["aaa902", "工资细项名称"], ["acb208", "冻结标记"]]
      .find(([c]) => e[c] == null || String(e[c]).trim() === "");
    if (miss) { ElMessage.error("[" + miss[1] + "]校验未通过"); return; } // 必录校验形制(271 azba 五件同款·label=aa81Store.ds.js metaData verbatim)
    dfd.busy = true;
    try {
      await api.interaction("REQ-tddf_cont-U",
        { rows: [Object.assign({}, e)], aae011: api.store.oper.aae011 }); // SERVICE 契约 {rows,aae011}=网关 :310-:315(非通用信封·304 形制判例适用面=update 通道)
      ElMessage.success("保存成功!"); // 旧 :139 verbatim
      dfd.edit = null; dfd.editOrig = null;
      dfdLoad(1); // 旧 :140-:145 存后按主网格选中 aaa800 重查
    } catch (err) { ElMessage.error(err.message); }
    dfd.busy = false;
  }
  async function dfdDel() { // 旧 doDel :18-:51
    if (!dfd.sel) { ElMessage.error("请先选择一条工资细项信息!"); return; } // 旧 :21 verbatim
    const sel = dfd.sel;
    dfd.busy = true;
    try {
      const r = await api.iquery("REQ-tdda_dialog_mod-aa90Store-Q", { store: "aa90Store",
        aaa800: String(sel.aaa800), page: "1", pageSize: "1" }); // 旧 :26 checkIsHave: AA90 关联门=模板级(aaa800)
      if ((r.totalCount || 0) > 0) {
        ElMessage.error("已经与结算单位关联，不能删除!"); // 旧 :27 verbatim
        dfd.busy = false; return;
      }
      const ok = await ElementPlus.ElMessageBox.confirm("是否确定删除该工资明细项目？", "提示",
        { type: "warning" }).then(() => true).catch(() => false); // 旧 :31 verbatim(MessageBox.confirm→ElMessageBox 先例)
      if (!ok) { dfd.busy = false; return; }
      await api.interaction("REQ-ca7139469c57400aa99fc390fb578490", { store: "aa81Store",
        rows: [{ __state: "deleted", aaa810: sel.aaa810 }], aae011: api.store.oper.aae011 }); // update 通道物理删同款(铁律 8 改造清单候选·忠实不顺手改)
      ElMessage.success("保存成功!"); // 旧 :37 verbatim
      if (dfd.edit === sel || (dfd.edit && String(dfd.edit.aaa810) === String(sel.aaa810))) { dfd.edit = null; dfd.editOrig = null; }
      dfd.sel = null;
      dfdLoad(dfd.page); // 旧 :38-:42 删后重查
    } catch (e) { ElMessage.error(e.message); }
    dfd.busy = false;
  }
  function dfDlgOpen() { // 旧 doAddAa80 :115-:128(修改支不可达=dialogData{} 唯一入口恒空·仅新增支)
    const u = api.store.oper || {};
    dfDlg.row = { aaa801: "", aaa802: "", aae013: "", aae019: u.aae019 || "",
      aae020: u.aae020 || "", aae036: new Date() }; // 旧 dialog initPage :42-:48 addRow 模板 verbatim
    dfDlg.open = true;
  }
  function dfDlgClosed() { // 旧父 onComplete resetForm(:124-:126)=弹窗关闭时主网格重查+明细 reset
    load("df");
    dfd.edit = null; dfd.editOrig = null; dfd.sel = null; dfd.rows = []; dfd.total = 0; dfd.page = 1;
  }
  async function dfDlgSave() { // 旧 dialog doSave :9-:28(新增支·aaa800 恒空)
    const r0 = dfDlg.row;
    if (r0.aaa801 == null || String(r0.aaa801).trim() === "") { ElMessage.error("[模板名称]校验未通过"); return; } // label=aa80Store.ds.js metaData verbatim
    if (r0.aaa802 == null || String(r0.aaa802).trim() === "") { ElMessage.error("[是否默认模板]校验未通过"); return; }
    dfDlg.busy = true;
    try {
      const q = await api.iquery("REQ-tddf_dialog_addAa80-Q", { store: "aa80Store",
        aaa801: String(r0.aaa801), page: "1", pageSize: "1" }); // 旧 :15 HQL 重名门(新增支不排自身)
      if ((q.totalCount || 0) > 0) {
        ElMessage.error("【模板名称】不能重复!"); // 旧 :18 verbatim
        dfDlg.busy = false; return;
      }
      await api.interaction("REQ-tddf_dialog_addAa80-U",
        { aa80: Object.assign({}, r0), aae011: api.store.oper.aae011 }); // SERVICE 契约 {aa80,aae011}=网关 :303-:308; aaa802='1' 新支清其余默认(TddCases :144-:151; 修改支忠实报错=不可达)
      ElMessage.success("保存成功!"); // 旧 :23 verbatim(弹窗不关=旧 save 回调同款·关时父刷新 dfDlgClosed)
    } catch (e) { ElMessage.error(e.message); }
    dfDlg.busy = false;
  }
  function dfFmt(v) { // 经办日期 Date→串显示(dabShow 同款)
    if (v instanceof Date) {
      const p = n => String(n).padStart(2, "0");
      return v.getFullYear() + "-" + p(v.getMonth() + 1) + "-" + p(v.getDate()) + " " + p(v.getHours()) + ":" + p(v.getMinutes()) + ":" + p(v.getSeconds());
    }
    return v == null ? "" : String(v);
  }
  function boV(row, c) { const v = row[c]; return v === undefined || v === null || v === "" ? "—" : String(v); }
  function onDbl(k, row) { if (k === "bo") boDetOpen(row); }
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
    loadFeesCodes(); // 单468 批6: 码表拉取登记(异步·行先渲染原值注册表填后 reactive 自动翻·批1-4 同形)
    const q = new URLSearchParams(location.search);
    const sub = q.get("sub");
    if (sub && st.grids[sub]) st.tab = sub; // ?tab=fees&sub=df 深链接
    load(sub && st.grids[sub] ? sub : "da");
  }

    // ═══ 单409 子波2 L+J(49/58 册 fix A·缺口权威=406/408 签收三账·旧锚回源实文 verbatim) ═══
    // J: 计算(旧 tddag_cont.js doCreate :24-47 逐字): 门「请校验必录项!」(form_1.validate
    // 拦·半角叹号 verbatim)→PKG_费用结算.PRC_险金计算器 2 参(:26-29 [qs_atb931,ksny]·新参名
    // atb930/aae002=TdSettleMisc.xianjinJisuanqi 实文 :510)→-1 支 alert errMsg+旧 doQueryTab1
    // ("commit")=undefined ReferenceError 崩溃 quirk 不复刻→重查(有意差异申报)→ok「数据提交
    // 完毕！」(全角叹号 verbatim)+doQuery。
    async function dagCalc() {
      const g = st.grids.dag;
      if (!g.fv.atb930) { ElMessage.warning("请校验必录项!"); return; }
      try {
        await api.proc("PKG_费用结算.PRC_险金计算器",
          { atb930: String(g.fv.atb930), aae002: g.f.val || curYm() }); // ksny=快捷条件所属年月(旧 jsid_ksny 页面预填当前月同源·用户可清改)
        ElementPlus.ElMessageBox.alert("数据提交完毕！"); // 旧 :44-46 全角 verbatim(字符串形·run2 课对象形被 EP 串化)
        load("dag");
      } catch (e) {
        ElementPlus.ElMessageBox.alert(e.message);
        load("dag");
      }
    }
    // L①: 工资细项调整(旧 tdda_cont.js jsid_mod :150 label verbatim→doConfirm :28-71):
    // 门「请至少选择一条结算单元信息！」(:71 verbatim)→doCheckSelect(:73-82 选行即拦→新按键
    // 时拦=承载形变申报)「该结算单元已经维护了工资细项信息,请单独进行操作!」(半角 verbatim)
    // →模板源 aa80 勾选优先/默认 aaa802='1'(:31-43; 新面无 aa80 网格=默认路径, 模板勾选路径
    // 无承载=形态改铸申报)缺则「不存在默认工资项目模板,请选择一条工资模板!」(:35 半角
    // verbatim)→弹「工资细项设置」1200×550→resetForm(:82-108 aa81 模板行→aa90 形新行预填
    // 经办六件+aae036=当前·atb900/atb930 占'0')→保存 REQ-tdda_dialog_salsryset-aa90Store-
    // Update dc{atb930,atb900}(:152-170 verbatim 同号·tddaService.update=cloneTemplatesTo
    // Agreements)→「保存成功！」+关窗(:172-176 verbatim)。单选承载: 旧多选 atb900/atb930 串
    // →新单行(形状差异申报)。
    const daSet = reactive({ open: false, busy: false, rows: [], aaa800: null, unit: "" });
    async function daSetOpen() {
      const sel = st.grids.da.sel;
      if (!sel) { ElMessage.warning("请至少选择一条结算单元信息！"); return; } // 旧 :71 verbatim
      const has = await api.iquery("REQ-tdda_dialog_mod-aa90Store-Q",
        { store: "aa90Store", atb930: String(sel.atb930), page: "1", pageSize: "1" }); // 旧 checkIsHave count(*) AA90 where atb930=X(:74)同谓词
      if ((has.rows || []).length) {
        ElMessage.warning("该结算单元已经维护了工资细项信息,请单独进行操作!"); return; // 旧 :75 verbatim
      }
      const r = await api.iquery("REQ-tdda_cont-tb90Store-Q",
        { store: "aa80Store_L", aaa802: "1", page: "1", pageSize: "10" }); // 旧 :33 select aaa800 from AA80 where aaa802='1' 同义
      const t = (r.rows || [])[0];
      if (!t || t.aaa800 == null) {
        ElMessage.warning("不存在默认工资项目模板,请选择一条工资模板!"); return; // 旧 :35 verbatim
      }
      daSet.aaa800 = t.aaa800; daSet.unit = sel.atb931 || sel.atb900;
      const rq = await api.iquery("REQ-tdda_dialog_salsryset-aa90Store-Q",
        { store: "aa81Store", aaa800: String(t.aaa800), page: "1", pageSize: "200" }); // 旧 :84-87 aa81Store verbatim 同号
      const u = api.store.oper;
      daSet.rows = (rq.rows || []).map(x => ({
        aaa800: x.aaa800, aaa810: x.aaa810, aaa901: x.aaa901, aaa902: x.aaa902, acb208: x.acb208,
        aae011: u.aae011, aae017: u.aae017, aae019: u.aae019, aae020: u.aae020, aae022: u.aae022,
        aae036: api.nowLocal(), atb900: "0", atb930: "0", __edit: false })); // 旧 :88-102 预填 verbatim 语义
      daSet.open = true;
    }
    async function daSetSave() {
      const names = daSet.rows.map(r => String(r.aaa902 == null ? "" : r.aaa902).replace(/,/g, "，"));
      const dup = names.find((n, i) => n !== "" && names.indexOf(n) !== i);
      if (dup) { ElMessage.warning("该细项名称已经存在，不允许重复。"); return; } // 旧 salaryset doAaa902 :60-68 文案 verbatim(编辑即拦→保存时拦=承载形变申报)
      daSet.rows.forEach(r => { r.aaa902 = String(r.aaa902 == null ? "" : r.aaa902).replace(/,/g, "，"); }); // 旧 :46-48 逗号→全角
      daSet.busy = true;
      try {
        const sel = st.grids.da.sel;
        await api.interaction("REQ-tdda_dialog_salsryset-aa90Store-Update",
          { store: "aa90Store", rows: daSet.rows,
            atb900: String(sel.atb900), atb930: String(sel.atb930) }); // 旧 :153-170 dc setParameter verbatim 同号
        load("da");
        ElementPlus.ElMessageBox.alert("保存成功！", "提示信息"); // 旧 :172-176 verbatim(approval.js :310 房规字符串形)
        daSet.open = false; // 旧 onComplete doClose
      } catch (e) { ElMessage.error("保存失败: " + e.message); }
      daSet.busy = false;
    }
    // L②: 工资细项维护(旧 tdda_cont.js 网格列链接 openDialog :121-135→tdda_dialog_mod):
    // 键化=承载形变申报(旧行链接无门文案); 弹「工资细项维护」1200×550 5 列(aaa901 码表只读/
    // aaa902/acb208 码表可编辑/aae019/020/036 只读=旧 mod jsp :27-33 verbatim); 保存
    // REQ-491c60023d8c4d39bb23633b9c15786a(copyUpdateAa90 复制改删: 有 aaa900 行=插新删旧)
    // →「保存成功!」(半角 verbatim)+重查不关窗(旧 doSave :66-78); 与模板解绑 confirm
    // 「解绑后将无法进行费用结算，确认解绑？」(旧 doDel :18 verbatim)→旧 doAjax tdda_tddaAjax
    // 整绑删→新 M-channel 逐行删(通道形变申报·同删净效果; 物理删=旧忠实行为·铁律8 改造清单
    // 候选)→「解绑成功!」(半角 verbatim)+关窗。
    const daMod = reactive({ open: false, busy: false, rows: [], unit: "" });
    async function daModOpen() {
      const sel = st.grids.da.sel;
      if (!sel) { ElMessage.warning("请选择一条结算单元信息！"); return; } // 旧行链接打开无门→键化承载形变
      daMod.unit = sel.atb931 || sel.atb900;
      const r = await api.iquery("REQ-tdda_dialog_mod-aa90Store-Q",
        { store: "aa90Store", atb900: String(sel.atb900), atb930: String(sel.atb930),
          page: "1", pageSize: "200" }); // 旧 initPage :80-86 verbatim 同号
      daMod.rows = (r.rows || []).map(x => Object.assign({}, x, { __edit: false }));
      daMod.open = true;
    }
    async function daModSave() {
      const names = daMod.rows.map(r => String(r.aaa902 == null ? "" : r.aaa902).replace(/,/g, "，"));
      const dup = names.find((n, i) => n !== "" && names.indexOf(n) !== i);
      if (dup) { ElMessage.warning("该细项名称已经存在，不允许重复。"); return; } // 旧 mod doAaa902 :44-62 verbatim
      daMod.rows.forEach(r => { if (r.__edit) r.aaa902 = String(r.aaa902 == null ? "" : r.aaa902).replace(/,/g, "，"); });
      daMod.busy = true;
      try {
        await api.interaction("REQ-491c60023d8c4d39bb23633b9c15786a",
          { store: "aa90Store", rows: daMod.rows.filter(r => r.__edit) }); // 旧 doSave :66-70 verbatim 同号(仅改动行·无 aaa900 新行旧弹窗亦无新增键)
        ElMessage.success("保存成功!"); // 旧 showMsg :71 verbatim 文案
        const sel = st.grids.da.sel;
        const r = await api.iquery("REQ-tdda_dialog_mod-aa90Store-Q",
          { store: "aa90Store", atb900: String(sel.atb900), atb930: String(sel.atb930),
            page: "1", pageSize: "200" }); // 旧 :72-78 重查不关窗 verbatim
        daMod.rows = (r.rows || []).map(x => Object.assign({}, x, { __edit: false }));
        load("da");
      } catch (e) { ElMessage.error("保存失败: " + e.message); }
      daMod.busy = false;
    }
    function daModDel() {
      if (!daMod.rows.length) { ElMessage.warning("无可操作数据！"); return; } // 旧 doDel :15-16 verbatim
      ElementPlus.ElMessageBox.confirm("解绑后将无法进行费用结算，确认解绑？", "提示信息") // 旧 :18 verbatim
        .then(async () => {
          daMod.busy = true;
          try {
            await api.interaction("REQ-tdda_dialog_mod-aa90Store-U",
              { store: "aa90Store", rows: daMod.rows.map(r => ({ __state: "deleted", aaa900: r.aaa900 })) });
            ElementPlus.ElMessageBox.alert("解绑成功!", "提示信息"); // 旧 :26-29 verbatim 半角
            daMod.open = false; // 旧 onComplete 关窗
            load("da");
          } catch (e) { ElMessage.error("解绑失败: " + e.message); }
          daMod.busy = false;
        }).catch(() => {});
    }

  WB.pages.fees = {
    template: `
    <div class="page">
        <el-tabs v-model="st.tab" @tab-change="k=>{ if(st.grids[k] && !st.grids[k].rows.length) load(k) }"> // 单388: naTj 支随拆页迁 matters+hac 守卫
        <el-tab-pane v-for="t in gridTabs" :key="t.key" :name="t.key" :label="t.label">
          <div class="kv">{{ t.note }}</div>
          <el-form inline size="small" style="margin:4px 0" @submit.prevent>
            <el-form-item v-for="fd in (t.fields || [])" :key="fd.col" :label="fd.label">
              <el-select v-if="fd.kind === 'unit'" v-model="st.grids[t.key].fv[fd.col]" clearable filterable
                         :loading="st.unitsBusy" placeholder="选择结算单元" style="width:240px">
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
            <wb-dsf-tip v-if="t.key === 'dag'" menu="人才派遣管理›派遣费用管理›险金计算器" page="险金计算器 tddag_cont" area="工具栏" btn="计算"
              note="旧 btn_create「计算」(tddag_cont.jsp:72)→doCreate(:24-47 逐字): 门「请校验必录项!」(form_1.validate 半角 verbatim)→PKG_费用结算.PRC_险金计算器 2 参〔atb930,ksny→新参名 aae002〕tc01 重建(aae00p 1,5×参保态门→engine.calc 逐行)→-1 alert errMsg+旧 doQueryTab1 崩溃 quirk 不复刻→ok「数据提交完毕！」(全角 verbatim)+doQuery(58 册 fix A·409 子波2 补键)">
              <el-button size="small" type="primary" @click="dagCalc()">计算</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'da'" menu="人才派遣管理›派遣费用管理›工资项目细项设置" page="派遣工资 tdda_cont" area="工具栏" btn="工资细项调整"
              note="旧 jsid_mod「工资细项调整」(tdda_cont.jsp:150)→doConfirm(:28-71 逐字): 门「请至少选择一条结算单元信息！」+doCheckSelect(:73-82 已维护拦 半角 verbatim)+默认模板 aaa802='1' 缺则「不存在默认工资项目模板,请选择一条工资模板!」→弹 tdda_dialog_salaryset「工资细项设置」(aa81 模板行预填经办六件)→保存 REQ-tdda_dialog_salsryset-aa90Store-Update(tddaService.update=AA90 克隆到协议)→「保存成功！」关窗(49 册 fix A·409 子波2 补键·单选承载/模板勾选路径无承载=形变申报)">
              <el-button size="small" type="primary" @click="daSetOpen()">工资细项调整</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'da'" menu="人才派遣管理›派遣费用管理›工资项目细项设置" page="派遣工资 tdda_cont" area="工具栏" btn="工资细项维护"
              note="旧 tdda_cont.js 网格列链接 openDialog(:121-135)→tdda_dialog_mod「工资细项维护」(键化=承载形变申报·旧行链接无门文案): aa90Store atb900+atb930 载行(initPage :80-86 verbatim)·5 列(aaa901 码表只读/aaa902+acb208 可编辑/aae019/020/036 只读)→保存 REQ-491c60023d8c4d39bb23633b9c15786a(copyUpdateAa90 复制改删)→「保存成功!」重查不关窗(:66-78)→与模板解绑 confirm「解绑后将无法进行费用结算，确认解绑？」(doDel :18 verbatim)→逐行删→「解绑成功!」关窗(409 子波2 补键)">
              <el-button size="small" type="warning" @click="daModOpen()">工资细项维护</el-button>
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
          </el-form>
          <el-table :data="st.grids[t.key].rows" size="small" border :height="tH(220)" style="margin-top:4px"
            highlight-current-row @current-change="r => onGridSel(t.key, r)"
            @row-dblclick="(row) => onDbl(t.key, row)"
            @selection-change="rows => onGridSelAll(t.key, rows)">
            <el-table-column v-if="t.key === 'bl'" type="selection" width="42"/>
            <el-table-column v-for="c in st.grids[t.key].show" :key="c" :prop="c.endsWith('__ts') ? c.slice(0, -4) : c" min-width="110" show-overflow-tooltip :formatter="c.endsWith('__ts') ? fmtDT : fmtCol" :class-name="t.key">
              <!-- 单468 批6: fmtCol=页内本地收割器(FEES_CODEFMT 13 键·FEES_FMT_EXEMPT dag|atb90t
                   豁免)·:class-name=t.key 携面键(批4 query.js 同形)。原三元 t.key==='iw'?iwFmt:
                   undefined 死形删除如实注=iwFmt 全文无定义无 setup return 恒 undefined·'iw' 非
                   fees TABS 键=split388 残留(批4 query.js 同族同律)。 -->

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
              <el-table-column v-for="c in st.grids.bl.show" :key="c" :prop="c" min-width="110" show-overflow-tooltip>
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
                  <!-- 批6: 显示 span 码表转译(AAA901 12 码 hit 617/617·旧 jsp :51 cell+CL)/编辑仍 input(旧 rowEdit+CL=编辑下拉·控件级改造挂账如实注) -->
                  <span v-else>{{ dfdZh(s.row.aaa901, 'aaa901') }}</span>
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
                  <!-- 批6: 显示 span 转译(ACB208 hit 616/617·旧 jsp :55 cell+CL)+编辑 select options
                       label 化(value 绑定零变=保存链零涉·旧 rowEdit+CL=编辑下拉显示码表名=widget 复归;
                       FOPTS 拉取失败回落裸码 0/1=旧形) -->
                  <el-select v-if="dfd.edit && dfd.edit === s.row" v-model="dfd.edit.acb208" size="small" style="width:110px">
                    <el-option v-for="o in acb208Opts()" :key="o.v" :value="o.v" :label="o.v + '-' + o.zh"/>
                  </el-select>
                  <span v-else>{{ dfdZh(s.row.acb208, 'acb208') }}</span>
                </template>
              </el-table-column>
              <el-table-column prop="aae019" :label="zh('aae019') + '(aae019)'" min-width="100" show-overflow-tooltip/>
              <el-table-column prop="aae020" :label="zh('aae020') + '(aae020)'" min-width="110" show-overflow-tooltip/>
              <el-table-column prop="aae036" min-width="150" show-overflow-tooltip>
                <template #header><div>{{ zh('aae036') }}<div v-if="zh('aae036') !== 'aae036'" style="font-size:11px;color:#909399;font-weight:400">aae036</div></div></template>
                <!-- 单470 批5 P1: df 明细 aae036 显示纯化(dfFmt Date 分支外 iso 串 :513 原样透传
                     ·wire aa81 族 iso_t 同机制)·只读插值件零写路径·可逆=还原 dfFmt 调用即回批4 态 -->
                <template #default="s"><span>{{ s.row.aae036 == null || s.row.aae036 === "" ? "" : String(s.row.aae036).slice(0, 10) }}</span></template>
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
              <!-- 单470 批5 P1: 弹窗带出 aae036 只读件同律截纯(:model-value 非 v-model 零写路径)·可逆=还原 dfFmt 即回批4 态 -->
              <el-form-item ><template #label><span title="aae036">经办日期</span></template><el-input :model-value="dfDlg.row.aae036 == null || dfDlg.row.aae036 === '' ? '' : String(dfDlg.row.aae036).slice(0, 10)" disabled/></el-form-item>
            </el-form>
            <div style="margin-top:8px;display:flex;gap:8px">
              <wb-dsf-tip menu="人才派遣管理(派遣费用管理)" :page="t.page" area="工资模板维护弹窗" btn="保存"
                note="旧 dialog doSave(tddf_dialog_addAa80.js:9-28): isModifiedAndValidate 必录校验(label=aa80Store.ds.js metaData·「[模板名称]/[是否默认模板]校验未通过」形制)+模板名称重名门(:15 HQL count 新增支不排自身→REQ-tddf_dialog_addAa80-Q store=aa80Store 单支)「【模板名称】不能重复!」(:18)+REQ-tddf_dialog_addAa80-U→doSaveAa80(SERVICE 契约 {aa80,aae011}=网关 :303-:308·aaa802='1' 新支清其余默认=默认模板互斥 TddCases :144-:151·重放战役 49 册 WZ-01 旧侧实弹在案)→「保存成功!」(:23·弹窗不关=旧 save 回调同款, 关闭时父 onComplete resetForm=旧 :124-:126 同拍 dfDlgClosed)">
                <el-button type="primary" size="small" :loading="dfDlg.busy" @click="dfDlgSave">保存</el-button>
              </wb-dsf-tip>
              <el-button size="small" @click="dfDlg.open = false">关闭</el-button>
            </div>
          </el-dialog>
          <!-- ═══ 单313 I010 bo 双击详情弹窗(旧 tdbo_cont.js:26+tdbb_dialog_detail.jsp 883 行 7 FieldSet 只读整面) ═══ -->
          <el-dialog v-if="t.key === 'bo'" v-model="st.bod.open" title="员工详细信息" width="92%" top="4vh" destroy-on-close>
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

          <!-- 单409 子波2 L①: 工资细项设置弹窗(旧 tdda_dialog_salaryset: aa81 模板行预填→Update 克隆) -->
          <el-dialog v-if="t.key === 'da'" v-model="daSet.open" title="工资细项设置" width="900px" top="5vh" destroy-on-close>
            <div style="margin-bottom:6px;color:#909399;font-size:12px">结算单元: {{ daSet.unit }} · 模板 aaa800={{ daSet.aaa800 }} (aa81 模板行预填·可改细项名称)</div>
            <el-table :data="daSet.rows" size="small" border max-height="360">
              <el-table-column prop="aaa901" label="工资项目代码" width="110"/>
              <el-table-column label="细项名称" min-width="180">
                <template #default="{ row }">
                  <el-input v-model="row.aaa902" style="width:100%" @change="() => { row.__edit = true; }"/>
                </template>
              </el-table-column>
              <el-table-column prop="acb208" label="扣缴方式" width="100"/>
              <el-table-column prop="aae019" label="经办人" width="100"/>
              <el-table-column prop="aae020" label="经办人名称" width="120"/>
              <el-table-column prop="aae036" label="经办日期" width="160"/>
            </el-table>
            <template #footer>
              <el-button type="primary" size="small" :loading="daSet.busy" @click="daSetSave">保存</el-button>
              <el-button size="small" @click="daSet.open = false">关闭</el-button>
            </template>
          </el-dialog>

          <!-- 单409 子波2 L②: 工资细项维护弹窗(旧 tdda_dialog_mod: aa90 行编辑+复制改删+解绑) -->
          <el-dialog v-if="t.key === 'da'" v-model="daMod.open" title="工资细项维护" width="900px" top="5vh" destroy-on-close>
            <div style="margin-bottom:6px;color:#909399;font-size:12px">结算单元: {{ daMod.unit }} (aa90 已维护细项·细项名称可改·保存=复制改删)</div>
            <el-table :data="daMod.rows" size="small" border max-height="360">
              <el-table-column prop="aaa901" label="工资项目代码" width="110"/>
              <el-table-column label="细项名称" min-width="180">
                <template #default="{ row }">
                  <el-input v-model="row.aaa902" style="width:100%" @change="() => { row.__edit = true; }"/>
                </template>
              </el-table-column>
              <el-table-column prop="acb208" label="扣缴方式" width="100"/>
              <el-table-column prop="aae019" label="经办人" width="100"/>
              <el-table-column prop="aae020" label="经办人名称" width="120"/>
              <el-table-column prop="aae036" label="经办日期" width="160"/>
            </el-table>
            <template #footer>
              <el-button type="danger" size="small" :loading="daMod.busy" @click="daModDel">与模板解绑</el-button>
              <el-button type="primary" size="small" :loading="daMod.busy" @click="daModSave">保存</el-button>
              <el-button size="small" @click="daMod.open = false">关闭</el-button>
            </template>
          </el-dialog>
        </el-tab-pane>
      </el-tabs>
    </div>
    `,
    setup() {
      onMounted(onMountedAll);
      onUnmounted(WB.layoutKit.hook(relayout397)); // 单397 模式切换即时重算已载网格列
      return { st, TABS, gridTabs: TABS.filter(t => !t.form), zh: WB.zh, DAB_FIELDS, EXPORT_EMPTY, OPS, advAdd, advClear, advCount, advDel, boV, buildQ, clearF, condExport, condImportFile, condPick, curYm, dabAdd, dabEdit, dabEditOpen, dabPick, dabQSearch, dabSave, dabShow, dabTpl, daMod, daModDel, daModOpen, daModSave, daSet, daSetOpen, daSetSave, dagCalc, defCols, dfDlg, dfDlgClosed, dfDlgOpen, dfDlgSave, dfFmt, dfd, dfdAaa902, dfdAdd, dfdDel, dfdDirty, dfdLoad, dfdOnMaster, dfdRowClick, dfdSave, dfdZh, acb208Opts, fmtCol, fmtDT, expClient, expCols, expServer, load, loadUnits, onDbl, onGridSel, onMountedAll, onSave, pickAll, pickDef, saveCols, api };
    },
  };
})();
