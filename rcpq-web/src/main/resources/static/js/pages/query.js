/* 查询与事项工作台(桥单 20261201-079 B7-5 td/h+td/i 差集接线): 九只读/半只读标签配置驱动,
   动态列可配置(字段勾选面板, localStorage 持久, 默认前 12 列)。通道=GET REQ-Q→QueryExecutor(回填清单自动解析 store, 零新增后端)。
   甄别归档: tdix=salary 已接(075); td/h/ab 保险统计=☠BROKEN 不接(卷45); tddx 已接(072);
   tdil/tdim/tdiq/tdis/tdic/tdiu/tdhz 七页签=09册回源定谳「在册可路由」→152 波补接线(八码网关
   探针全通; tdic 默认候选序落 TC10 基表与旧主网格不符, 显式 pin V_TC90_TB90_TB93);
   tdhq 用途待考名单维持不接。
   真缺后端 9 proc(增减确认/过月族)=死候选四刀证据随回执(user_objects/user_source 零命中)。
   单299 池②·A45 扩围: TABS 两新机制——fixed=[{c,o,v}|{c,o,oper,leaderOnly}](旧页 doQuery
   硬拼/活过滤→服务端 __fx 绑参组, 用户不可清; leaderOnly=isLeader() 时不挂, oper=值取当前
   经办人 aae011)+fields=[{col,label,kind,required,unitFilter}](旧页 QuickSearch/必录门件的
   专用输入面: kind=unit→结算单元下拉(settle-units, unitFilter=leader 时非 leader 按视图
   zzz011 收敛), month→年月, text; required=查询前置门, 空则拦并按旧文案报错)。 */
(() => {
  const { reactive, onMounted } = Vue;
  const { api } = WB;
  const { ElMessage } = ElementPlus;

  const curYm = () => { const d = new Date();
    return String(d.getFullYear()) + String(d.getMonth() + 1).padStart(2, "0"); };

  const TABS = [
    { key: "hb", label: "公积金基数上下限", page: "公积金上下限 tdhb_cont", note: "TC0A 基数上下限调整记录", sort: "aae036",
      q: "REQ-1c36fc32ec824b039886c2e3063a1ca5" },
    { key: "hc", label: "工资查询", page: "派遣工资 tdhc_cont", note: "TC93 工资行查询(SERVICE)", sort: "aae036",
      q: "REQ-271a67cf883f44e9977fdb56562f1b25" },
    { key: "hcc", label: "费用垫付查询", page: "财务管理 tdhcc_cont", sort: "aae002",
      note: "V_TB98 垫付视图(SERVICE); dstatus='1' 表单预填与旧同款(299 池② I043 P3: 旧 js:7 页初始化 setValue('1') 用户可清); 旧 doQuery 的 leader 分支 zzz011 条件被其后无条件二次 setCondition 覆盖=死过滤(旧 tdhcc_cont.js:9-13 实文·299 考据), 故无 zzz011 过滤=忠实; 排序 aae036 desc=旧 setOrder 同款",
      q: "REQ-273ac97ffe6c4f8c9f734dac951954a9", preset: { col: "dstatus", val: "1" } },
    { key: "hdd", label: "发票信息查询", page: "发票管理 tdhdd_cont", note: "V_TB99 发票视图; money.js 已有导入面, 此为查询面; dstatus='1' 预置与旧网格同款默认(152, 用户可清)", sort: "aae036",
      q: "REQ-85546e723be7485b84358807e9b5b820", preset: { col: "dstatus", val: "1" } },
    { key: "hff", label: "提交审核信息查询", page: "审批 tdhff_cont", sort: "aae036",
      note: "V_TC90_TB91 提交面; audit.js 审核族配套; 固定过滤=旧 :61 硬拼逐字(atb911 in('20','21','23','25','26','27') and aae011=本经办人·leader 分支已注释 :52-60=无条件, 299 池② I046 P4 落地, __fx 绑参; 既有『零过滤=有意差异』裁决由本实现翻案候裁; 排序维持新默认 aae036 desc, 旧 order by atc900=排序形变 ⑤1 已单独判)",
      q: "REQ-6f9ea6c45f0c4375ae983c5dfe3afa6a",
      fixed: [{ c: "atb911", o: "in", v: "20,21,23,25,26,27" }, { c: "aae011", o: "eq", oper: true }] },
    { key: "hm", label: "员工信息查询", page: "员工信息查询 tdhm_cont", sort: "aae036",
      note: "V_TC90_DZH2 员工合同宽视图(旧 tdhm 主网格同款 REQ-tdhm_cont-Q; 原 V_AC10_TC90 系旧页 7 类子信息弹窗之一, 误作主面已修 20261204-112——待审合同亦可见=旧系统同款); 非 leader 固定过滤 zzz011=本经办人(299 池② I038 P4: 旧 :287-290 con_2 活过滤→__fx 绑参, leader 时不挂=旧 isLeader() 分支同款; jiaq 面行数≈5903)",
      q: "REQ-tdhm_cont-Q", store: "v_tc90_dzh2Store",
      fixed: [{ c: "zzz011", o: "eq", oper: true, leaderOnly: true }] },
    { key: "ip", label: "生育津贴拨付确认", page: "生育津贴拨付确认 tdip_cont", note: "TC04 津贴行(旧 tdip 主网格 tc04Store_new 同款查询 REQ, 09册裁决④改挂; 原 cf26c434 系候选序错位); update 通道在册(REQ-09cae331)", sort: "aae036",
      q: "REQ-tdip_cont-tc04Store_new-Query",
      save: "REQ-09cae331c8154ee49d34302fde2f5528" },
    { key: "iw", label: "省医保退休补缴", page: "派遣医保 tdiw_cont", note: "TC40 退休补缴行(SERVICE)", sort: "aae036",
      q: "REQ-b1e29c1de5714354b5dbc9e157872a36" },
    { key: "hq", label: "协议单元查询", page: "待考 tdhq_cont", sort: "aae036",
      note: "V_AB01_TB90_TB93(用途待考名单); 旧 doQuery 非 leader aaz011=aae011 条件(旧 tdhq_cont.js:33-37)=死条件: V_AB01_TB90_TB93 无 AAZ011 列(Oracle user_tab_columns 299 实拍 work/ddcp299/ora_cols299.log·PG 同), 非 leader 查询在旧侧必 ORA-00904=死路径, 不随迁(299 池② I037 P4 考据勘正, 加过滤=静默丢弃或复刻报错均伪行为)",
      q: "REQ-f819b14cd4534131ac554cc8fe9e9bcb" },
    // ── B7-6 收官波五段 (081) ──
    { key: "lv", label: "发票管理", page: "财务管理 tdlv_cont", note: "TB99 发票管理面(SERVICE; money.js 导入配套)", sort: "aae036",
      q: "REQ-9c6f77fe53364b35b8048cedb13bd54a" },
    { key: "lx", label: "发票申请(个人)", page: "财务管理 tdlx_cont", note: "V_TB97_GR 个人发票申请(旧 tdlx 主网格同款 store; 原 TB99 路由系候选序错位已修); dstatus='1' 预置与旧网格同款默认(152, 用户可清)", sort: "aae036",
      q: "REQ-daf9edafd2b341239366d2873b945c79", store: "v_tb97_grStore_1", preset: { col: "dstatus", val: "1" } },
    { key: "bl", label: "变更结算单元调转", page: "员工信息查询 tdbl_cont", note: "TC90 合同行选人调转(旧 tdbl 主网格 tc90Store_old 同款; 原 TB93 路由系候选序错位已修); 归档路由 tdblService.archiveForTransfer 在网关", sort: "aae036",
      q: "REQ-3d16cfb28ee6419a821b1b43f255eb0a", store: "tc90Store_old" },
    { key: "bo", label: "劳动合同终止查询", page: "员工信息查询 tdbo_cont", note: "V_TC90_ZZ 终止合同宽视图(旧 tdbo 主网格同款; 原 V_TC90 路由=全量合同含待审, 候选序错位已修)", sort: "aae036",
      q: "REQ-e5dfd051a90e4de8ac84804906cc3d59", store: "v_tc90_zzStore" },
    { key: "da", label: "工资项目细项设置", page: "派遣工资 tdda_cont", note: "V_AB01_TB90_TB93 单位宽视图(旧 tdda 主网格 v_ab01_tb90_tb93Store_L 同款, 152 pin; 原 tb90 基表路由系候选序错位)→AA90 细项(updateAa90 路由在网关族)", sort: "aae036",
      q: "REQ-tdda_cont-tb90Store-Q", store: "v_ab01_tb90_tb93Store_L" },
    { key: "dab", label: "工资账号维护", page: "派遣工资 tddab_cont", sort: "aae036",
      note: "TC90 工资账号(SERVICE); 固定过滤 aae100='1'(299 池② I032 P4: 旧 qs_1 员工弹窗 configId=tc90 无条件 setBindingVars aae100='1'——旧 QuickSearchConfig.xml tc90 节 @value 注入点实锚, 旧面只见在册员工 48,887 vs 新全量 53,017; 新侧工作台化=弹窗语义落网格面过滤, 形态改铸如实注记)",
      q: "REQ-470083e72d86488fb7a69019c3361af1",
      fixed: [{ c: "aae100", o: "eq", v: "1" }] },
    { key: "df", label: "工资细项模板维护", page: "派遣工资 tddf_cont", note: "AA80 模板(SERVICE; doSaveAa80/81 路由在册)", sort: "aae036",
      q: "REQ-tddf_cont-Q" },
    { key: "dc", label: "导入工资信息维护", page: "派遣工资 tddc_cont", note: "V_AB01_TB90_TB93 单位宽视图(旧 tddc 主网格 v_ab01_tb90_tb93Store_L 同款, 152 pin); /import/tddc 等价表单路线在册", sort: "aae036",
      q: "REQ-tddc_cont-tb90Store-Q", store: "v_ab01_tb90_tb93Store_L" },
    { key: "bt", label: "应发工资花名册核对", page: "派遣工资 tdbt_cont", sort: "aae036",
      note: "TC93_CHECK 核对视图(ALIVE); PRC_工资花名册前台在册; 结算单元下拉+所属年月预填=旧面同款(299 池② I014 P4: 旧 qs_atb930 单元弹窗非 leader 按 zzz011 收敛→下拉走 /wb/settle-units?zzz011 视图基查, leader 全量=旧 1=1 同款; 旧 resetForm :33 jsid_atc931 预填当前月用户可清; PRC 过程腿=池④ I014 P3 维持)",
      q: "REQ-1a2f06e2d2ee47e1a17556dac89dc466",
      fields: [{ col: "atb930", label: "结算单元", kind: "unit", unitFilter: "leader" }],
      preset: { col: "atc931", val: "@curYm" } },
    { key: "bc", label: "员工信息变更申请", page: "员工信息查询 tdbc_cont", sort: "aae036",
      note: "V_TC90_TC90LIST 待审合同镜像(旧 tdbc 主网格 v_tc90_tc90listStore 同款, 152 pin); saveUpdate/changeJbxx 路由在网关; 非 leader 固定过滤 zzz011=本经办人(299 池② I005 P4: 旧 doQuery :163-168 con zzz011 活过滤→__fx 绑参, leader 时不挂)",
      q: "REQ-tdbc_cont-tc90Store-Q", store: "v_tc90_tc90listStore",
      fixed: [{ c: "zzz011", o: "eq", oper: true, leaderOnly: true }] },
    { key: "bb", label: "合同终止或解除申请", page: "员工信息查询 tdbb_cont", note: "V_TC90 全量合同宽视图(旧 tdbb 主网格 v_tc90Store 同款, 152 pin); 页名恢复旧登记(09册裁决①, 原「新增员工信息申请」系同族页名错挂); 网关无 tdbbService 定制路由", sort: "aae036",
      q: "REQ-tdbb_cont-tc90Store-Q", store: "v_tc90Store" },
    { key: "nb", label: "月结算汇总", page: "月结算情况 tdnb_cont", note: "实接 REQ=月结算汇总统计(旧 tdnb=月结算情况); 旧『提醒事项管理』tdna 经 12册考据+回执 159 裁判系旧侧活功能(判死翻案), 新前端暂未接、列二阶段统计面候选; 本页签查询腿只读", sort: "aae002",
      q: "REQ-353af68215864109a067b80c718d8225" },
    { key: "dag", label: "险金计算器查询", page: "险金计算器 tddag_cont", sort: "aae036",
      note: "TC01 险金计算结果行(页名按旧登记「险金计算器」更正, 09册裁决②; 原「到账批次查询」系页名错挂); 查询腿活; 结算单元必录门+所属年月预填=旧面前置门族(299 池② I035 P4: 旧 doQuery :37-39 form_1.validate 拦「请校验必录项!」+page_init :5 ksny 预填当前月用户可清; 计算键 PRC_险金计算器=池③/④域未并入)",
      q: "REQ-1ad4d531c0d245dbb60866f367945c03",
      fields: [{ col: "atb930", label: "结算单元", kind: "unit", required: true }],
      preset: { col: "ksny", val: "@curYm" } },
    { key: "tdhaa", label: "工资发放查询(tdhaa)", page: "月费用 tddaa/tdhaa", sort: "aae036",
      note: "V_TB96 月费用宽视图(旧 tdhaa 主网格同款; 原 TB96 基表路由系候选序错位已修); 桥单 104 补面(096 待补清); 非 leader 固定过滤 zzz011=本经办人(299 池② I041 P4: 旧 :17-19 活过滤→__fx 绑参, leader 时不挂; 排序 aae036 desc=旧 setOrder 同款)",
      q: "REQ-b27b59136ce24590bd6181da1d5d4df1", store: "v_tb96Store",
      fixed: [{ c: "zzz011", o: "eq", oper: true, leaderOnly: true }] },
    // ── 09册裁决⑤补接线 (152): td/i+td/h 七页签, 八码网关探针全通(登记页名=角色界面清单 04/05卷) ──
    { key: "tdil", label: "工伤认定", page: "工伤认定 tdil_cont", note: "TC02 工伤行(旧 tdil 主网格 tc02Store 同款 REQ; 079「无注册码」经 09册回源定谳在册可路由)", sort: "aae036",
      q: "REQ-tdil_cont-tc02Store_new-Q" },
    { key: "tdim", label: "工伤等级鉴定", page: "工伤等级鉴定 tdim_cont", note: "TC02 工伤行(旧 tdim 主网格 tc02Store_form 同款 REQ)", sort: "aae036",
      q: "REQ-tdim_cont-tc02Store_new-Query" },
    { key: "tdiq", label: "工伤信息查询", page: "工伤信息查询 tdiq_cont", note: "TC02 工伤行(旧 tdiq 主网格 tc02Store 同款 REQ)", sort: "aae036",
      q: "REQ-tdiq_cont-tc02Store-Q" },
    { key: "tdis", label: "生育津贴查询", page: "生育津贴查询 tdis_cont", note: "TC04 津贴行(旧 tdis 主网格 tc04Store 同款 REQ; 与 ip 同实体)", sort: "aae036",
      q: "REQ-tdis_cont-tc04Store-Q" },
    { key: "tdhz", label: "退休查询", page: "退休查询 tdhz_cont", note: "TC10 退休行(旧 tdhz 主网格 tc10Store 同款 REQ, 05卷:120)", sort: "aae036",
      q: "REQ-1066d519918b4255b3e539b18d24f914" },
    { key: "tdic", label: "退休申报", page: "退休申报 tdic_cont", note: "V_TC90_TB90_TB93 合同宽视图(旧 tdic 主网格 v_tc90_tb90_tb93Store 同款 REQ, 04卷:11/:27; 默认候选序落 TC10 基表与旧主网格不符, 显式 pin)", sort: "aae036",
      q: "REQ-a7e07973764549e49c7ff812819e380d", store: "v_tc90_tb90_tb93Store" },
    { key: "tdiu", label: "退休待遇审批", page: "退休待遇审批 tdiu_cont", note: "TC10 退休行(旧 tdiu 主网格 tc10Store 同款查询 REQ cont.js:14, 04卷:13/:54; 行内保存走 :36/:59 REQ-83ee8bc9 update 通道另挂)", sort: "aae036",
      q: "REQ-319992e09e47431190f4a55f6d04dbc0" },
  ];

  const st = reactive({ tab: "hb", grids: {}, units: [], unitsBusy: false, unitsLoaded: null });
  TABS.forEach(t => { st.grids[t.key] = { rows: [], allCols: [], show: [], busy: false, page: 1, total: 0, pageSize: 10,
    f: t.preset ? { col: t.preset.col, val: t.preset.val === "@curYm" ? curYm() : t.preset.val, mode: "eq" } : { col: "", val: "", mode: "eq" }, // 预置快捷条件(152: hdd/lx dstatus='1'; 299: bt atc931/dag ksny @curYm=旧 resetForm/page_init 预填当前月, 用户可清)
    fv: {}, // fields 专用输入面(299): {col: 值} — unit 下拉/month/text
    adv: { join: "and", rows: [] }, filterable: [] }; });  // f=快捷条件; adv=高级组合条件(join=and/or); allCols=物理全池(显示/字段勾选), filterable=store 元数据白名单(过滤下拉, 防元数据缺列静默空转)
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
    if (t.sort && (!g.allCols.length || g.allCols.includes(t.sort))) { q.sort = t.sort; q.order = "desc"; }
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
    // 必录门(299 I035 P4): 旧 form_1.validate() 拦「请校验必录项!」(旧 tddag_cont.js:37-39 文案逐字)
    if (t.fields) {
      const miss = t.fields.filter(f => f.required && (g.fv[f.col] === undefined || g.fv[f.col] === null || g.fv[f.col] === ""));
      if (miss.length) { ElMessage.error("请校验必录项!"); return; }
      if (t.fields.some(f => f.kind === "unit")) loadUnits(k);
    }
    if (size || !g.pageSize) g.pageSize = size || 10; g.busy = true;
    const q = Object.assign(buildQ(k), { page: String(g.page), pageSize: String(g.pageSize) });
    api.iquery(t.q, q).then(r => {
      g.rows = r.rows || [];
      g.total = r.totalCount || 0;
      // 字段可配置(用户口径'员工信息查询缺太多字段'): 行数据本就全字段(SELECT *), 只裁显示面
      if (g.rows.length) g.allCols = Object.keys(g.rows[0]);
      g.filterable = (r.cols && r.cols.length ? r.cols : g.allCols); // 元数据白名单(响应 cols)
      let saved = [];
      try { saved = JSON.parse(localStorage.getItem("wb.qcols." + k) || "null") || []; } catch (e) { saved = []; }
      g.show = Array.isArray(saved) && saved.length ? saved.filter(c => g.allCols.includes(c)) : g.allCols.slice(0, 12);
      if (!g.show.length && g.allCols.length) g.show = g.allCols.slice(0, 12);
      g.busy = false;
    }).catch(e => { ElMessage.error(e.message); g.busy = false; });
  }
  function clearF(k) { const g = st.grids[k]; g.f = { col: "", val: "", mode: "eq" }; load(k); }
  // ── 数据导出两件(295 T3·W8-#6 族: 旧主网格 toolbar export=1→unieap ExportManager
  // →lemis 定制 rpc /ria_pojo.do?method=export→LemisGridExportMgr CSV) ──
  // 空数据门前端拦(lemis/rpc.js:767-773 文案逐字); 服务端=后端分页拉全, 客户端=当前页已载行
  const EXPORT_EMPTY = "无可导出数据，请重新设置查询条件后再导出";
  function expCols(k) { return st.grids[k].allCols.slice(); }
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
  // 字段配置: 勾选即存 localStorage(wb.qcols.<页签>), 下次进入保持
  function saveCols(k) { localStorage.setItem("wb.qcols." + k, JSON.stringify(st.grids[k].show)); }
  function pickAll(k) { const g = st.grids[k]; g.show = [...g.allCols]; saveCols(k); }
  function pickDef(k) { const g = st.grids[k]; g.show = g.allCols.slice(0, 12); saveCols(k); }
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

  // ── lx 历史开票记录弹窗(299 池② I142 P6: 旧 tdlx_dialog_view1 整面) ──
  // doQuery tdlx_dialog_view1.js:16-35 verbatim: 非 leader(!isLeader) 条件串 atb99z='2' and
  // aae011='<user>'(:19), leader 仅 atb99z='2'(:21); setPageSize(-1)=全量(:25)→新 wb-pager
  // 分页=形制差异申报;
  // setOrder "aae036 desc"(:26); REQ-231acdbd 同号直用(:27, interactions.json:341 type=Q 在册)。
  // 条件 4(view1.jsp): aae036 '>='/'<+'(:43/:49 meta verbatim, <+=含截止日全天=unieap DataStore
  // :203-205 vts+86400000 再 <)→__fx ge/lt(+1day); dstatus(:55 codelist=lemis_codelist_dstatus
  // 服务端注册下发, 新侧字典未移植=标签按写路径实文行为注记: 0=取消开具后[tdlv doCon]/1=已开具
  // [doAdd+「已开具」拦文案]/-1=已取消申请[tdlx doQx]/-2=已作废[tdlv doMod], 候裁);
  // atb99y sqlopera:'like'(:63)=unieap like %v% 包含(common.js:1440-1446)→新 __fx like 仅前缀
  // (QueryExecutor:173 LIKE ? v%)=有意差异申报。grid_1 15 cells(view1.jsp:80-96) verbatim;
  // 码表转译列(atb993/994/991/992 codelist)显示原值不复刻=296 先例族。
  const LXV_COLS = ["atb99y", "atb993", "atb994", "atb991", "atb992", "aae013", "atb994_1", "atb994_2",
    "atb994_3", "atb994_4", "atb994_5", "atb994_6", "atb994_7", "aae019", "aae036"];
  const lxv = reactive({ open: false, busy: false, d1: "", d2: "", dstatus: "0", atb99y: "",
    rows: [], page: 1, total: 0, pageSize: 10, sel: null });
  function lxvToday() { const d = new Date(); return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); }
  function lxvPlus1(s) { const d = new Date(s + "T00:00:00"); d.setDate(d.getDate() + 1); return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); }
  // 开窗=旧 page_init(:4-16): dstatus 预置'0'(:8)+resetForm 双日期预填当前日(:42-43)+自动 doQuery()
  function lxvOpen() { lxv.d1 = lxvToday(); lxv.d2 = lxvToday(); lxv.dstatus = "0"; lxv.sel = null; lxv.open = true; lxvLoad(1); }
  function lxvLoad(page, size) {
    lxv.page = page || lxv.page || 1; if (size) lxv.pageSize = size;
    const q = { store: "v_tb99Store_1", sort: "aae036", order: "desc",
      page: String(lxv.page), pageSize: String(lxv.pageSize || 10) };
    const conds = [];
    conds.push({ c: "atb99z", o: "eq", v: "2" }); // :19/:21 固定件 verbatim(绑参承接)
    if (!api.isLeader()) conds.push({ c: "aae011", o: "eq", v: String(api.store.oper.aae011 || "") });
    if (lxv.dstatus !== "" && lxv.dstatus != null) conds.push({ c: "dstatus", o: "eq", v: String(lxv.dstatus) });
    if (lxv.d1) conds.push({ c: "aae036", o: "ge", v: lxv.d1 });
    if (lxv.d2) conds.push({ c: "aae036", o: "lt", v: lxvPlus1(lxv.d2) });
    if (lxv.atb99y) conds.push({ c: "atb99y", o: "like", v: String(lxv.atb99y) });
    const ok = conds.filter(r => r.v !== "");
    if (ok.length) q.__fx = JSON.stringify(ok);
    lxv.busy = true;
    api.iquery("REQ-231acdbdf4c34d78b2554aacc2a6e226", q).then(r => {
      lxv.rows = r.rows || []; lxv.total = r.totalCount || 0; lxv.busy = false;
    }).catch(e => { ElMessage.error(e.message); lxv.busy = false; });
  }
  // 重置=旧 resetForm(:36-44): 仅双日期重填当前日(:42-43), dstatus/抬头保留旧值(旧未重置两件,
  // 与 tdhcc resetForm 显式回 '1'(:26) 形成对照)=如实按实文形制
  function lxvReset() { lxv.d1 = lxvToday(); lxv.d2 = lxvToday(); lxvLoad(1); }
  // 取消发票申请=旧 doQx(:53-79) verbatim: 无选行拦「请选择一条发票信息！」(:78); dstatus=='1'
  // 拦「无法删除，原因为该发票信息已开具」(:56-57); confirm「请确认是否删除此条数据。」(:61);
  // dstatus→'-1' 逻辑删(:67-68)→「保存成功」(:71, 无叹号)→doQuery() 刷新(:74)。
  // 新: 复用 /wb/invoices/delete(服务端逐行守卫 dstatus='1' 整批拒 WbReject=tdlb 批量文案
  // WorkbenchController:409, 本面客户端前置守卫先拦, 服务端文案为兜底=形状差异申报); 单行 atb990s
  function lxvDel() {
    if (!lxv.sel) { ElMessage.error("请选择一条发票信息！"); return; }
    if (String(lxv.sel.dstatus) === "1") { ElMessage.error("无法删除，原因为该发票信息已开具"); return; }
    ElementPlus.ElMessageBox.confirm("请确认是否删除此条数据。", "提示", { type: "warning" }).then(() => {
      api.wb("/invoices/delete", { atb990s: [lxv.sel.atb990] }).then(() => {
        ElMessage.success("保存成功"); lxvLoad(1);
      }).catch(e => ElMessage.error(e.message));
    }).catch(() => {});
  }
  function onSave(k, row) {
    const t = TABS.find(x => x.key === k);
    if (!t.save) return;
    api.interaction(t.save, { rows: [row] }).then(r => {
      ElMessage.success("已保存"); load(k);
    }).catch(e => ElMessage.error("保存失败: " + e.message));
  }
  // ── azba 家族表单(桥单 104 补面: azba/azbb/azbd 同族一次表单化) ──
  const azba = reactive({ field: "aac003", q: "", rows: [], row: null, busy: false, saving: false });
  function azbaSearch() {
    if (!azba.q) { ElMessage.warning("先输入姓名/身份证前缀"); return; }
    azba.busy = true;
    // 单301 T1.1: 迁 __rlike——旧 QS ac01 config(QuickSearchConfig.xml :21)=aac003/aac002
    // LIKE '?%' 前缀; 299 批挂 __like 在 like=前缀期恰等值, like 回包含后须独立通道
    const params = {}; params[azba.field + "__rlike"] = azba.q;
    api.iquery("REQ-azba_cont-ac01Store-Query", params).then(r => {
      azba.rows = r.rows || [];
      azba.row = azba.rows.length ? Object.assign({}, azba.rows[0]) : null;
      ElMessage.info(`命中 ${azba.rows.length} 行(每页 10), 已载入第一行可编辑`);
      azba.busy = false;
    }).catch(e => { ElMessage.error(e.message); azba.busy = false; });
  }
  // 271 修复批#2 ⑧'(azba 五件): 旧 azba_cont.jsp widget 级必录(aae00c :127/cab299 :213/
  // aac013 :389/aae00p :395/aae00r :401)——运行时 detailValidate 拒空「[手机号]校验未通过」
  // mbox 实证(267 族谱 required_field_census 在册)。UI 层前置同文案+不发请求; 服务级不加严。
  const AZBA_REQUIRED = ["aae00c", "cab299", "aac013", "aae00p", "aae00r"];
  // 文案权威=旧 az/b/a/ac01Store.ds.js label 实文(cab299=「现户籍所在地」:176, 非.field-zh
  // 典值「现户籍所在地编码」——az/b/c 版才是带编码 label, azba 页 include az/b/a 版, 铁律 10)。
  const AZBA_ZH = { aae00c: "手机号", cab299: "现户籍所在地", aac013: "招工性质",
    aae00p: "用工性质", aae00r: "是否海外人员" };
  function azbaSave() {
    if (!azba.row) { ElMessage.warning("先查询并载入员工"); return; }
    const miss = AZBA_REQUIRED.filter(c => azba.row[c] == null || String(azba.row[c]).trim() === "");
    if (miss.length) { ElMessage.error(`[${AZBA_ZH[miss[0]]}]校验未通过`); return; }
    azba.saving = true;
    api.interaction("REQ-azba_cont-ac01Store-Save", { rows: [azba.row] }).then(() => {
      ElMessage.success("变更已保存(changeJbxx→AC01/TC90/TC90_LIST 留痕)");
      azba.saving = false;
    }).catch(e => { ElMessage.error("保存失败: " + e.message); azba.saving = false; });
  }
  function onMountedAll() {
    const q = new URLSearchParams(location.search);
    const sub = q.get("sub");
    if (sub && st.grids[sub]) st.tab = sub; // ?tab=query&sub=hm 深链接
    load(sub && st.grids[sub] ? sub : "hb"); // 深链接加载链接页签自身(否则空网格: 无 tab-change 事件)
  }

  WB.pages.query = {
    template: `
    <div class="page">
      <el-tabs v-model="st.tab" @tab-change="k=>{ if(!st.grids[k].rows.length) load(k) }">
        <el-tab-pane v-for="t in gridTabs" :key="t.key" :name="t.key" :label="t.label">
          <div class="kv">{{ t.note }}</div>
          <el-form inline size="small" style="margin:4px 0">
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
            <wb-dsf-tip v-if="t.key === 'lx'" menu="人才派遣管理(资金管理)" :page="t.page" area="工具栏" btn="历史开票记录"
              note="旧 btn_ls→tdlx_dialog_view1 弹窗(299 池② I142 P6 补面): doQuery :16-35 非 leader atb99z='2' and aae011=经办人/leader 仅 atb99z='2'; setPageSize(-1)=全量→新分页=形制差异; setOrder aae036 desc; REQ-231acdbd 同号直用; 弹窗 4 键 查询/重置/取消发票申请/关闭; atb99y 旧 like %v% 包含→新前缀=有意差异">
              <el-button size="small" type="warning" @click="lxvOpen()">历史开票记录</el-button>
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
                <el-checkbox v-for="c in st.grids[t.key].allCols" :key="c" :value="c" :label="c">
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
          <el-table :data="st.grids[t.key].rows" size="small" border :height="tH(220)" style="margin-top:4px">
            <el-table-column v-for="c in st.grids[t.key].show" :key="c" :prop="c" min-width="110" show-overflow-tooltip>
              <template #header>
                <div style="line-height:1.15;padding:1px 0">
                  <div>{{ zh(c) }}<span v-if="c === t.sort" style="color:#409eff;font-weight:700"> ↓</span></div>
                  <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                </div>
              </template>
            </el-table-column>
          </el-table>
          <wb-pager :page="st.grids[t.key].page" :page-size="st.grids[t.key].pageSize" :total="st.grids[t.key].total"
            :hint="t.sort ? '按' + zh(t.sort) + '倒序, 最新在前 — 用条件定位最快' : '主键升序同旧系统, 新提交行在尾页 — 用条件定位最快'"
            @change="(p, s) => load(t.key, p, s)"/>
          <div v-if="t.save" class="kv" style="margin-top:6px">确认键=update 通道(选中行经 api.interaction 提交, 前端逐行)——在表格下方表单用</div>
          <!-- lx 历史开票记录弹窗(299 池② I142 P6: 旧 tdlx_dialog_view1 整面·view1.jsp 结构) -->
          <el-dialog v-if="t.key === 'lx'" v-model="lxv.open" title="历史开票记录" width="92%" top="4vh" destroy-on-close>
            <el-form inline size="small">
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
        </el-tab-pane>
        <el-tab-pane key="azba" name="azba" label="员工档案变更(azba)">
          <div class="kv">azba/azbb/azbd 同族一次表单化(桥单 104): 个人基本信息变更 changeJbxx→AC01/TC90/TC90_LIST 留痕; 查询后编辑三个常用字段保存</div>
          <el-form inline style="margin-top:8px">
            <el-form-item label="检索">
              <el-select v-model="azba.field" style="width:110px">
                <el-option value="aac003" label="姓名"/>
                <el-option value="aac002" label="身份证"/>
              </el-select>
              <el-input v-model="azba.q" placeholder="前缀, 如: 张UAT" style="width:180px" @keyup.enter="azbaSearch"/>
              <el-button type="primary" size="small" :loading="azba.busy" @click="azbaSearch">查询</el-button>
            </el-form-item>
          </el-form>
          <el-form v-if="azba.row" label-width="110px" style="max-width:640px">
            <el-form-item label="姓名"><el-input v-model="azba.row.aac003" disabled/></el-form-item>
            <el-form-item label="身份证"><el-input v-model="azba.row.aac002" disabled/></el-form-item>
            <el-form-item label="联系电话"><el-input v-model="azba.row.aae005" placeholder="aae005"/></el-form-item>
            <el-form-item label="手机号(aae00c)"><el-input v-model="azba.row.aae00c" placeholder="aae00c 手机号·必录"/></el-form-item>
            <el-form-item label="现户籍所在地(cab299)"><el-input v-model="azba.row.cab299" placeholder="cab299 现户籍所在地·必录"/></el-form-item>
            <el-form-item label="招工性质(aac013)"><el-input v-model="azba.row.aac013" placeholder="aac013 招工性质·必录"/></el-form-item>
            <el-form-item label="用工性质(aae00p)"><el-input v-model="azba.row.aae00p" placeholder="aae00p 用工性质·必录"/></el-form-item>
            <el-form-item label="是否海外人员(aae00r)"><el-input v-model="azba.row.aae00r" placeholder="aae00r 是否海外人员·必录"/></el-form-item>
            <el-form-item label="居住地址"><el-input v-model="azba.row.aac010" placeholder="aac010"/></el-form-item>
            <el-form-item label="户口性质"><el-input v-model="azba.row.aac009" placeholder="aac009"/></el-form-item>
            <el-form-item>
              <wb-dsf-tip menu="人才派遣管理›员工管理›个人基本信息变更" page="az/b/a azba_cont" area="基本信息变更" btn="保存"
                note="REQ-azba_cont-ac01Store-Save→AzbaService.changeJbxx(整行 update 通道)">
                <el-button type="primary" :loading="azba.saving" @click="azbaSave">保存变更</el-button>
              </wb-dsf-tip>
            </el-form-item>
          </el-form>
          <div v-else class="kv">先检索并载入员工行</div>
        </el-tab-pane>
      </el-tabs>
      <div class="kv">未接线名单(079+081, 152 更新): td/h/ab 保险统计☠ + 财务域 8 页☠(tdla 工资发放/tdlc 可发确认/tdld·tdls 到账/tdlt 垫付申请/tdlu 发票申请单位/tdlw 欠费核销/tdlz 垫付审核——卷45 BROKEN)+tdba 新增申请☠+tdna 提醒管理⚠待接非死件(查询腿路由在册 REQ-02c91bcc 可即挂, 实弹 22 行; 判死翻案见回执 159)+td/f 全段无 cont.jsp; tdhq 用途待考维持; 需后端 9 proc(增减确认/过月族)=死候选证据随 079 回执; tdil/tdim/tdiq/tdis/tdic/tdiu/tdhz 七页签原「无码/待考」甄别经 09册回源定谳在册可路由, 152 波已接线(上方七页签)</div>
    </div>`,
    setup() {
      onMounted(onMountedAll);
      return { st, TABS, gridTabs: TABS.filter(t => !t.form), azba, azbaSearch, azbaSave, load, clearF, saveCols, pickAll, pickDef, advAdd, advDel, advClear, advCount, condExport, condPick, condImportFile, expServer, expClient, lxv, lxvOpen, lxvLoad, lxvReset, lxvDel, LXV_COLS, OPS, onSave, api, zh: WB.zh };
    },
  };
})();
