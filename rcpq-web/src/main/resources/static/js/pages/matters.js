/* 事项与提醒页(单388 菜单重组·旧树 i 组「事项管理」+n 组「提醒事项」合并, 合并申报=
   两组相邻且均为事务型读/写小面): 原 query.js 五混挂页机械切片——i 族 8 页签(ip/iw/tdil/
   tdim/tdiq/tdis/tdic/tdiu)+n 族 2 页签(nb/na)+iw 弹窗域+nb/na 钻取弹窗族; blZh/lxOpts
   两小件自 bl/lx 块随迁(弹窗引用), 处理器 verbatim(work/ddcp_menu/split388.py)。
   深链接 ?tab=matters&sub=na 型。页签序=旧树 i 组在前 n 组在后(388 形变申报)。 */
(() => {
  const { reactive, onMounted, onUnmounted } = Vue;
  const { api } = WB;
  const { ElMessage } = ElementPlus;

  const curYm = () => { const d = new Date();
    return String(d.getFullYear()) + String(d.getMonth() + 1).padStart(2, "0"); };

  const TABS = [
    { key: "ip", label: "生育津贴拨付确认", page: "生育津贴拨付确认 tdip_cont", note: "TC04 津贴行(旧 tdip 主网格 tc04Store_new 同款查询 REQ, 09册裁决④改挂; 原 cf26c434 系候选序错位); update 通道在册(REQ-09cae331)", sort: "aae036",
      q: "REQ-tdip_cont-tc04Store_new-Query",
      save: "REQ-09cae331c8154ee49d34302fde2f5528" },
    { key: "iw", label: "省医保退休补缴", page: "派遣医保 tdiw_cont", note: "TC40 退休补缴行(SERVICE); 写腿三键整面=349 批 I063 P3(iwAdd/iwMod 弹窗 17 字段+iwDel 逻辑删); bae_void='0' 固定过滤=铁律8 TC40 列改造(旧 doDel 物理删改造·javap 链实锚 work/ddcp349); 网格 18 列=旧 jsp fixed2(aab004/aaa031)+header16 verbatim·aac004 码表转译=旧 renderType codelist 等价; 导出键=P4 不在本批(册面挂账)", sort: "aae036",
      q: "REQ-b1e29c1de5714354b5dbc9e157872a36", store: "tc40Store",
      fixed: [{ c: "bae_void", o: "eq", v: "0" }],
      cols: ["aab004", "aaa031", "aac003", "aac002", "aac004", "atc401", "atc402", "atc403", "atc404",
        "atc405", "atc406", "atc407", "atc408", "atc409", "aae013", "aae019", "aae036", "aae020"] },
    { key: "tdil", label: "工伤认定", page: "工伤认定 tdil_cont", note: "TC02 工伤行(旧 tdil 主网格 tc02Store 同款 REQ; 079「无注册码」经 09册回源定谳在册可路由); 写腿三键=411 子波2(tlAdd/tlMod/tlDel 弹窗承载·tlSave=旧 btn_save「保存」REQ-tdil_cont-tc02Store-Save·tlDel=REQ-tdil_cont-tc02Store_Form-Del)", sort: "aae036",
      q: "REQ-tdil_cont-tc02Store_new-Q",
      save: "REQ-tdil_cont-tc02Store-Save", del: "REQ-tdil_cont-tc02Store_Form-Del" },
    { key: "tdim", label: "工伤等级鉴定", page: "工伤等级鉴定 tdim_cont", note: "TC02 工伤行(旧 tdim 主网格 tc02Store_form 同款 REQ); 写腿三键=411 子波3(tmAdd/tmMod/tmDel 弹窗承载·tmSave=旧 btn_save「保存」REQ-tdim_cont-tc02Store-Save·tmDel=REQ-tdim_cont-tc02Store_Form-Del·旧 qsSelectAac002 死函数面如实=新增行人员列空)", sort: "aae036",
      q: "REQ-tdim_cont-tc02Store_new-Query",
      save: "REQ-tdim_cont-tc02Store-Save", del: "REQ-tdim_cont-tc02Store_Form-Del" },
    { key: "tdiq", label: "工伤信息查询", page: "工伤信息查询 tdiq_cont", note: "TC02 工伤行(旧 tdiq 主网格 tc02Store 同款 REQ)", sort: "aae036",
      q: "REQ-tdiq_cont-tc02Store-Q" },
    { key: "tdir", label: "工亡信息查询", page: "工亡信息查询 tdir_cont", note: "TC03 工亡行(单433 子波1 复活叶·旧 tdir 主网格同款 REQ-tdir_cont-tc03Store-Q); store 显式 pin tc03Store_grid(旧 grid_1 binding 旧 jsp:121·结果 store 恰候选序首仍显式 pin=恒行; tc03Store_query 系 form store=甄别件); 排序=无(旧两 ds order=\"\"+无 setOrder·views orderType client=自然序·TC03 数据面 1 行如实); 12 列=旧 grid_1 verbatim(fixed aac002/aac003+header 10·旧 jsp :122-:136 亲读; aac004 码表转译列=批6 接线显名——tc03.aac004 hit=1/1=100%⊆AAC004 键域·用户 2026-12-19 终裁「前台功能等价+正确翻译径落默认」·296 先例显示原值条自本裁更新·fmtCol 共享收割器面级直达); 条件行=旧 form_1 verbatim(快捷 aac002 eq+组合 8 参 aac003/aac004 eq+atc051/atc052/aae036 各 ge/le=旧 sqlopera 6 参恰合·高级查询键折叠行2-3=新侧组合行常在承载形变申报); 无写按键",
      q: "REQ-tdir_cont-tc03Store-Q", store: "tc03Store_grid",
      cols: ["aac002", "aac003", "aab004", "aac004", "aac006", "atc051", "atc052", "atc053", "aae013", "aae019", "aae020", "aae036"],
      advPreset: [{ c: "aac003", o: "eq" }, { c: "aac004", o: "eq" }, { c: "atc051", o: "ge" }, { c: "atc051", o: "le" },
        { c: "atc052", o: "ge" }, { c: "atc052", o: "le" }, { c: "aae036", o: "ge" }, { c: "aae036", o: "le" }] },
    { key: "tdis", label: "生育津贴查询", page: "生育津贴查询 tdis_cont", note: "TC04 津贴行(旧 tdis 主网格 tc04Store 同款 REQ; 与 ip 同实体)", sort: "aae036",
      q: "REQ-tdis_cont-tc04Store-Q" },
    { key: "tdic", label: "退休申报", page: "退休申报 tdic_cont", note: "V_TC90_TB90_TB93 合同宽视图(旧 tdic 主网格 v_tc90_tb90_tb93Store 同款 REQ, 04卷:11/:27; 默认候选序落 TC10 基表与旧主网格不符, 显式 pin); 写腿三键=411 子波1(icAdd/icMod/icDel 弹窗承载·icSave REQ-1f5d7e32=旧 btn_save「审批」)", sort: "aae036",
      q: "REQ-a7e07973764549e49c7ff812819e380d", store: "v_tc90_tb90_tb93Store",
      save: "REQ-1f5d7e326a8b45b6bc97c7b94dfa85d3" },
    { key: "tdiu", label: "退休待遇审批", page: "退休待遇审批 tdiu_cont", note: "TC10 退休行(旧 tdiu 主网格 tc10Store 同款查询 REQ cont.js:14, 04卷:13/:54; 行保存走 :28-43 REQ-83ee8bc9 update 通道, 409 子波1 P 挂接审批两键)", sort: "aae036",
      q: "REQ-319992e09e47431190f4a55f6d04dbc0",
      save: "REQ-83ee8bc92db2468a8a1af86343f5cf8d" },
    { key: "nb", label: "月结算汇总", page: "月结算情况 tdnb_cont", note: "实接 REQ=月结算汇总统计(旧 tdnb=月结算情况); 旧『提醒事项管理』tdna 经 12册考据+回执 159 裁判系旧侧活功能(判死翻案), 333 批已接独立页签 na; 331 批消费面整面已接=统计写键(PRC_结算汇总表·写 TJ0Z3/TJ0Z4)+9 字段钻取弹窗族(旧 9 connect 六函数五弹窗文件七弹窗位·钻取总闸不搬=立档 ⑥② 裁定)", sort: "aae002",
      q: "REQ-353af68215864109a067b80c718d8225" },
    { key: "na", label: "提醒事项管理", page: "提醒事项管理 tdna_cont", note: "333 批整面已接=开始计算写键(PRC_WARM_SUGGESTION·写 TJ016 计数行·TdStatCases.kt :697)+8 计数钻取弹窗族(旧 9 connect 中 8 活: 八函数四弹窗文件八弹窗位·页签激活自动算=旧 page_init :21 doTj 自执行照搬·每次激活重算=旧每次页面加载同语义); 八钻取各自空值门照搬(旧 if(!id_atj016X.getValue()) 静默 return=未算不出弹·'0' 串真值可弹空窗=旧同态); 旧回填不按用户过滤缺陷面维持不搬(R287 判词·新侧恒 aae011=本经办人·过滤通路=naQuery 裸 aae011 等值参→tj016Store 元数据增补 aae011 列[旧导出 17 列残缺·物理表 18 列对齐·333 批申报·无增补则参数静默丢弃=全表前 10 行假回填 probe run2 实锚]); 后端 /wb/tdna-drill 8 窗=达龄 OR 嵌套不可平铺 __fx 通路形变申报(律⑬)·v_ab01_tb90_1 PG 缺(禁 DDL)inline join 同形",
      q: "REQ-02c91bccee684125a20e2b4370dc17a6", store: "tj016Store",
      fixed: [{ c: "aae011", o: "eq", oper: true }] },
  ];

  /* 单468 批6(f9 批6 加速令·2026-12-19): matters 站码表翻译 12 键+tdir 连带 1 键。旧锚 jsp
     亲读(tdip:110/:112/:119+tdiw:74+tdic:58 readonly+tdiq:158+tdis:111/:121+tdiu:92/:95/:98/:99
     cell+CL 逐行=lemis_codelist_* 真锚·atc043 列挂 lemis_codelist_aaa401=错配按锚: 列头同位
     「单位状态」+tc04 域 hit 963/963=100% 命中 AAA401 键域→照靶接线·批4 atc0a1 同律)+
     PG/Oracle 备份库 aa10 双侧逐类实拍全同(2026-12-19 DbQ: AAC004 2·AAE214 3=0 未确认/
     1 已确认/2 确认不通过·AAA401 2·ATC101/104/105 在册)+数据域 hit-rate(work/ddcp510/
     b6_domain_probe.txt): tc04 aac004/aae214 100%+atc043→AAA401 963/963·tc40 aac004 3/3·
     v_tc90_tb90_tb93 aac004 53010/53010·tc02 aac004 4/4·tc10 aac004/atc101/atc104/atc105
     全 100%·tdir tc03 aac004 hit=1/1=100%(新裁⑤「正确翻译径落默认」→296 先例显示原值条
     更新为接线·无账行 census 零影响·连带如实申报)。考据目标=功能等价基线: 确认挂表正确
     +hit-rate 如实。判留族不注册=虚翻防线: ip/tdis|aae002(tc04 域=年月串 202303 非码值+
     AAE002 类目 PG/Oracle 双侧零行=缺件不 PG 直插红线②)·tdiq|aae119(tc02 域=人名串
     车雨航/董健平 hit 0%·tdla 面 AAE119 另有消费不涉)。iw|aac004 缺翻真因=iwCodeLoad
     懒装(网格主路径不装)→onMountedAll 补 eager=真翻落账。 */
  const MATTERS_CODEFMT = {
    aac004: "AAC004",  // ip/iw/tdiq/tdis/tdic/tdiu+tdir 性别(七面同键同源)
    aae214: "AAE214",  // ip/tdis 确认标记
    atc043: "AAA401",  // ip 单位状态(错配按锚: 列 atc043 挂 AAA401·tdip:119 亲读)
    atc101: "ATC101", atc104: "ATC104", atc105: "ATC105", // tdiu 退休审批三态
  };
  const MMAPS = {};
  for (const f in MATTERS_CODEFMT) MMAPS[f] = reactive({});
  async function loadMattersCodes() { // AA10 正本拉取(逐族成功才覆写·失败保原码直显不白屏·批4 同形)
    const _maps = MMAPS; for (const f in _maps) WB.codeFmt[f] = _maps[f]; // 先注册后填(批8 同族刀·513 候勘件裁决扩围六站): 首渲读 reactive proxy 建 get 依赖, 键填触发重渲自动翻——尾行注册形=自动载入早于拉取完成即 raw 定格(批7 r6 课); audit.js 同键后写覆盖=同一 AA10 正本值等义零实害如实注
    const cats = [...new Set(Object.values(MATTERS_CODEFMT))];
    for (const cat of cats) {
      try {
        const rows = await api.wb("/codes?category=" + encodeURIComponent(cat));
        if (!rows || !rows.length) continue;
        for (const r of rows)
          for (const f in MATTERS_CODEFMT)
            if (MATTERS_CODEFMT[f] === cat) MMAPS[f][String(r.aaa102)] = r.aaa103;
      } catch (e) { /* 拉取失败: 原码直显 */ }
    }
  }
  /* 网格显示层码表收割器(批4 query.js 形): className=t.key 携面键→iw/tdil/tdim 分流既有
     转译器(iwFmt 男女·mmFmt 原样透传)·其余面 WB.fmtCell 查表 miss 保原值。原 :1171 三元
     链收编入函数内 dispatch=模板字面量 :formatter="fmtCol" 保持(scan401 三件齐晋升门)。
     单470 批2: +ip 面日期纯化分流 ipFmt(裁定=f9 518 验收条8 显示层截 yyyy-MM-dd 复刻旧
     91 契约)·IP_DATE_COLS=col_ledger ip 面 6 名(need_purify 5+cand aae036 同刀)·白名单
     仅 ip 面生效(tdil/tdim 面同名列 cand 域=批3 界勿提前罩=面级分流)·TD_DATE_COLS/mmFmt
     436 基线零触碰·可逆=删本臂还原本函数 dispatch 形即回批1 普查态。 */
  const IP_DATE_COLS = ["aac006", "aae036", "aae236", "atc041", "atc90c", "atc90d"];
  function ipFmt(row, col, val) {
    return IP_DATE_COLS.includes(col.property)
      ? (val == null || val === "" ? "" : String(val).slice(0, 10))
      : WB.fmtCell(col.property, val); // 非日期臂交回码表收割器(批6 MATTERS_CODEFMT ip 列
    // aae214/atc043 翻译不断——ui468 PM.5/PM.6 两红自纠: 整面接管透传 raw=截断翻译刀侧误)
  }
  const fmtCol = (row, column, cellValue) => {
    const face = column.className;
    if (face === "iw") return iwFmt(row, column, cellValue);
    // 单470 批4: +tdiq 挂 mmFmt(与 tdil/tdim 同 TC02 族同五列池·wire REQ-tdiq iso_t 实证)
    if (face === "tdil" || face === "tdim" || face === "tdiq") return mmFmt(row, column, cellValue);
    if (face === "ip") return ipFmt(row, column, cellValue);
    // 单470 批4: tdis/tdiu 日期臂(批3 界勿提前罩兑现·na/nb/tdic wire 无 aae036 列=不进臂零变)
    if (face === "tdis" && MT_TDIS_DATE_COLS.includes(column.property))
      return (cellValue == null || cellValue === "" ? "" : String(cellValue).slice(0, 10));
    if (face === "tdiu" && MT_TDIU_DATE_COLS.includes(column.property))
      return (cellValue == null || cellValue === "" ? "" : String(cellValue).slice(0, 10));
    return WB.fmtCell(column.property, cellValue);
  };
  // 单475 批2(B 层恒形·普查件 9af87a7/f9 五裁照准): 可选时刻列={col}__ts 虚拟键=同 wire 值
  // 第二显示槽(用户裁定·桥 claimed 20261220-475)。TS_ADD=本页 CUT 面→__ts 键集(pretui_b2
  // _final.json: ip/iw/tdil/tdim/tdiq/tdis/tdiu 各 aae036; tdic wire 无候选列·nb/na 钻取
  // verbatim 无候选列=DROP 不入)·基列在才入池=wire 漂移防御; 默认隐藏勾选即显(savedShow
  // 交集形·标签走 WB.zh 特化 field-zh.js:2061 零动); fmtDT=api.fmtDT 包装(批1 共享件
  // api.js:119)·fmtCol 518 臂零动·expCols 过滤虚键(allCols 直出会带虚键空值)。
  const TS_ADD = { ip: ["aae036__ts"], iw: ["aae036__ts"], tdil: ["aae036__ts"], tdim: ["aae036__ts"], tdiq: ["aae036__ts"], tdis: ["aae036__ts"], tdiu: ["aae036__ts"] };
  const fmtDT = (row, column, cellValue) => api.fmtDT(cellValue);

  const st = reactive({ tab: "ip", grids: {}, units: [], unitsBusy: false, unitsLoaded: null, blSel: [],
    // 单313 I010/I005 bo/bc 弹窗域状态: bod=tdbo 双击详情(jbdb_dialog_detail 整面只读)·jbx=jbxx 直改 AC01·
    // mod1=基本信息变更审核申请·htb=合同信息变更审核申请(106 字段 7 FieldSet 双轨)
    bod: { open: false, busy: false, row: {}, tb93: {}, note: "", fls3: false },
    jbx: { open: false, busy: false, form: {}, saved: "" },
    mod1: { open: false, busy: false, form: {}, atb913: "" },
    htb: { open: false, busy: false, form: {}, atb913: "", leader: false },
    // 单409 子波1: ipd=生育津贴支付确认弹窗(旧 tdip_dialog_update 整面·disp=只读显示面含 qsSelect
    // :22-27 预填确认人三件 219/220/236; form=五可改字段面)·ud=退休待遇审批弹窗(旧 doLeader 表单域
    // 承载改铸)+批量审批域(bbusy); selAll=tdiu 勾选集(批量审批用)
    ipd: { open: false, busy: false, row: {}, disp: {}, form: {}, o43: [] },
    ud: { open: false, busy: false, bbusy: false, row: {}, atc106: "" },
    // 单411 子波1: ic=退休申报弹窗(旧 tdic_cont.jsp form_1「人员信息」+form_2「退休信息」整页承载改铸·
    // dab/I071 先例族; 检索选人区=旧 jsid_aac002 QS configId=v_tc90_tb90_tb93_1 等义)
    ic: { open: false, busy: false, isNew: false, row: {}, view: {}, snap: {}, q: "", qBusy: false,
      qRows: [], qSel: null, o101: [], o104: [], o107: [] },
    // 单411 子波2: tl=工伤认定弹窗(旧 tdil_cont.jsp form_1「人员信息」+form_2「工伤认定项目信息」整页承载
    // 改铸·ic 同族; 检索选人区=旧 form_1 qs_aac002 QS configId=tdil_tc90 等义)
    tl: { open: false, busy: false, isNew: false, row: {}, snap: {}, q: "", qBusy: false,
      qRows: [], qSel: null },
    // 单411 子波3: tm=工伤等级鉴定弹窗(旧 tdim_cont.jsp 四组区整页承载改铸·tl 同族; 无检索选人区=
    // 旧 qs_aac002 死函数面如实——qsSelectAac002 唯 connect 点在注释块 :6-7 内=生产从未可达)
    tm: { open: false, busy: false, isNew: false, row: {}, snap: {} } });
  TABS.forEach(t => { st.grids[t.key] = { rows: [], allCols: [], show: [], busy: false, page: 1, total: 0, pageSize: 10, sel: null, selAll: [],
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
  const iwFp = reactive({ open: false, isNew: false, saved: false, busy: false, row: {}, q: "", qBusy: false, qRows: [], qSel: null, delBusy: false });
  const IW_FIELDS = ["aac002", "aac003", "aac004", "aab004", "atc401", "atc402", "atc403", "atc404",
    "atc405", "atc406", "atc407", "atc408", "atc409", "aae013", "aae019", "aae036", "aae020"]; // 弹窗 17 字段(旧 jsp desc 顺序 verbatim)
  const IW_ZH = { aac002: "公民身份号码", aac003: "姓名", aac004: "性别", aab004: "单位名称",
    atc401: "补缴基数", atc402: "视同缴费月数", atc403: "实际缴费月数（含转入）", atc404: "补缴月数",
    atc405: "个人补缴", atc406: "单位补缴", atc407: "公务员补缴", atc408: "大额补缴", atc409: "合计",
    aae013: "备注", aae019: "经办人", aae036: "经办日期", aae020: "经办机构" }; // 旧 jsp :39-:147 desc verbatim
  const IW_MONEY = ["atc405", "atc406", "atc407", "atc408"]; // xmChange 四 onChange 输入位(:34-40·:141 dojo.connect jsid_atc405-408)
  const IW_EDIT = ["atc401", "atc402", "atc403", "atc404", "atc405", "atc406", "atc407", "atc408", "aae013"];
  // 旧 jsp 控件形制 kanA【4】实锚: atc401-408 plain div(无 meta readonly)=可编辑·atc405-408 加 jsid+onChange
  // =合计联动; readonly:'true'=atc409(合计 :150 meta)/aac003/aac004/aab004/aae019/aae036/aae020;
  // aac002=QuickSearch 字段内嵌弹选(meta configId=tc90_2 :55)=新检索选人区承载=形变申报
  const iwCodes = []; // AAC004 码表懒装(旧 renderType codelist lemis_codelist_aac004 等价)
  function iwCodeLoad() { if (!iwCodes.length) api.codes("AAC004").then(v => iwCodes.push(...lxOpts(v))).catch(() => {}); }
  function iwZhCode(v) { const it = iwCodes.find(x => x.v === String(v == null ? "" : v)); return it ? it.zh : (v == null ? "" : String(v)); }
  function iwFmt(row, col, val) { // 网格显示层码表转译(行数据零改写·旧 renderType codelist 等价)
    // 单470 批4: aae036 显示纯化(wire REQ-b1e29c1d aae036 iso_t×6 实证·518 裁定截 yyyy-MM-dd)
    if (col.property === "aae036") return (val == null || val === "" ? "" : String(val).slice(0, 10));
    return col.property === "aac004" ? iwZhCode(val) : val;
  }
  function iwNum(v) { const n = parseFloat(v); return isNaN(n) ? 0 : n; }
  function iwSum() { // 旧 xmChange :34-40 atc409=(atc405+406+407+408).toFixed(2) 四位联动
    const r = iwFp.row;
    r.atc409 = (iwNum(r.atc405) + iwNum(r.atc406) + iwNum(r.atc407) + iwNum(r.atc408)).toFixed(2);
  }
  function iwTpl() { // flag=A resetForm(:58-66 reset)+addRow 经办三件(:59-63 aae019/020/036=getCurrentDBTime)
    const u = api.store.oper || {};
    return { aae019: u.aae019 || "", aae020: u.aae020 || "", aae036: new Date() };
  }
  function iwAdd() { // 旧 doAdd :38-51 弹「补缴信息新增」dialogData{flag:"A"}
    iwCodeLoad();
    iwFp.isNew = true; iwFp.saved = false; iwFp.row = Object.assign({}, iwTpl());
    iwFp.q = ""; iwFp.qRows = []; iwFp.qSel = null; iwFp.open = true;
  }
  async function iwMod() { // 旧 doMod :52-75 选行门「请选择一条补缴信息！」(:73)→弹「补缴信息修改」
    const g = st.grids.iw;
    if (!g.sel) { ElMessage.warning("请选择一条补缴信息！"); return; } // :73 verbatim(全角叹号)
    iwCodeLoad();
    iwFp.isNew = false; iwFp.saved = false; iwFp.row = Object.assign({}, g.sel); iwFp.open = true;
  }
  async function iwQSearch() { // 旧 QS configId=tc90_2(dialog jsp :66 meta·dialog :23-33 qsSelectAac002):
    // aac002 前缀检索 tc90Store→选行带出(copyFrom tc90→tc40 除 system 列)
    const v = (iwFp.q || "").trim(); if (!v) return;
    iwFp.qBusy = true;
    try {
      const r = await api.iquery("REQ-26f2b364799842588b187e82d4beb77d",
        { store: "tc90Store", aac002__rlike: v, page: "1", pageSize: "20" });
      iwFp.qRows = r.rows || [];
      if (!iwFp.qRows.length) ElMessage.warning("未检索到员工");
    } catch (e) { ElMessage.error(e.message); }
    iwFp.qBusy = false;
  }
  function iwPick() { // 旧 qsSelectAac002 :23-33 copyFrom(tc90 row0→tc40 row0,"all","all",["system"]):
    // 取 tc90 行映射手工对位 tc40 同名列(system 列族=经办三件由 iwTpl 预填不覆盖)
    const r = iwFp.qSel; if (!r) return;
    iwFp.row = Object.assign({}, iwTpl(), {
      atc900: r.atc900, aac001: r.aac001, aac002: r.aac002, aac003: r.aac003, aac004: r.aac004,
      aab001: r.aab001, aab004: r.aab004, aaa030: r.aaa030, aaa031: r.aaa031,
      atb930: r.atb930, atb931: r.atb931, atb900: r.atb900 });
    iwSum(); // 带出后合计随四空额归 0.00=旧 addRow 空额同态
  }
  function iwDirty() { // 旧 doSave :67 isModifiedAndValidate(form_1)=编辑件族有无改动(八录+备注)
    const orig = st.grids.iw.sel;
    if (!orig) return true;
    return ["atc401", "atc402", "atc403", "atc404", "atc405", "atc406", "atc407", "atc408", "aae013"]
      .some(c => String(iwFp.row[c] == null ? "" : iwFp.row[c]) !== String(orig[c] == null ? "" : orig[c]));
  }
  async function iwSave() {
    const row = iwFp.row;
    if (!iwFp.isNew && !iwDirty()) return; // 旧 isModifiedAndValidate 无修改静默不 POST
    iwFp.busy = true;
    try {
      const payload = Object.assign({}, row, { __state: iwFp.isNew ? "new" : "modified" });
      if (iwFp.isNew) delete payload.atc400; // 新增勿传主键(执行器协议·JPA 序列发号=349 抬段 1e7)
      await api.interaction("REQ-0b280d12ad4b4d9f863402ac1ecee592",
        { store: "tc40Store", rows: [payload], aae011: api.store.oper.aae011 }); // registry stores=[tc40Store,tc90Store] 显式传 tc40Store(301 恒行)
      ElMessage.success("保存成功。"); // 旧 dialog :74 showMsg「保存成功。」带句号 verbatim·不关弹窗不刷新=忠实
      iwFp.saved = true;
    } catch (e) { ElMessage.error(e.message); }
    iwFp.busy = false;
  }
  function iwClosed() { // 弹窗关闭→重查=旧 cont onComplete(row){doQuery()}(:48-50/:67-72 两支同体)同构
    if (iwFp.saved) load("iw");
  }
  function iwDel() { // 旧 doDel :76-98: 空选门「请选择一条到账信息！」(:97 旧文案 quirk verbatim)→
    // confirm「请确认是否删除此条数据。」(:79 verbatim)→REQ-3e6e79c3 deleted 行(网关逻辑删拦截)
    // →「保存成功」(:87 无句号 verbatim)→doQuery; 取消支静默=旧 else return(:90-91)
    const g = st.grids.iw;
    if (!g.sel) { ElMessage.warning("请选择一条到账信息！"); return; }
    ElementPlus.ElMessageBox.confirm("请确认是否删除此条数据。", "提示", { type: "warning" }).then(async () => {
      iwFp.delBusy = true;
      try {
        await api.interaction("REQ-3e6e79c35b0f4713bd5a8046b169d25b",
          { store: "tc40Store", rows: [Object.assign({}, g.sel, { __state: "deleted" })],
            aae011: api.store.oper.aae011 });
        ElMessage.success("保存成功"); // :87 verbatim(无句号·与弹窗「保存成功。」两形并存=旧面真实差异)
        load("iw");
      } catch (e) { ElMessage.error(e.message); }
      iwFp.delBusy = false;
    }).catch(() => {}); // 取消支=旧 else return 零写面
  }
  function iwShow(c) { // 弹窗只读件显示(aae036 Date→串显示=旧 getCurrentDBTime 形制族)
    const v = iwFp.row[c];
    if (c === "aae036" && v instanceof Date) {
      const q = n => String(n).padStart(2, "0");
      return v.getFullYear() + "-" + q(v.getMonth() + 1) + "-" + q(v.getDate()) + " " + q(v.getHours()) + ":" + q(v.getMinutes()) + ":" + q(v.getSeconds());
    }
    return v == null ? "" : String(v);
  }
  // ── 325 批 T1/T2 (I009 P4·旧 tdbl_cont.js doConfirm :64-119/穿梭四键 :121-216·
  // doSelectTb93Old :218-229/doSelectTb93New :55-62/resetForm :292-317/resetForm2 :321-351 活块·
  // 勘A 实录 work/ddcp325/325_kanA_tdbl_src.log) ──
  // 调转操作整面: 左网格=通用查询网格加 bl 勾选列(旧 jsid_grid_old SelectionManager 多选同形)+
  // 右网格 bl.newRows(旧 jsid_grid_new tc90Store_new 承载形变=本地行集); 穿梭四键迁移=行对象
  // push/过滤(旧 addRow(getData())+deleteSelectedRows/deleteAllRows 同构)+清两侧勾选(旧
  // clearSelection :176-177/:211-212 同构)。六门文案 verbatim 全半角叹号按实文(showMsg 族=半角)。
  // doConfirm 链 verbatim: atb930_new 门(:116)→cnt 门(:112)→hql V_AB01_TB93 atb931(:70 两空格
  // 拼串·无 registry REQ→下拉行同源 atb931=通路替换申报)→confirm「是否确定调转？」(:75)→
  // atb913 拼串两形(:79 cnt>1『等以上N名员工于』/:83 cnt=1『于』·【从 userStore.atc90x=调转前
  // 单元名称=选中行 atb931 旧 doSelectTb93Old :221-222 回填同构】【到 tb93Store_new.atb931】·
  // sysdate=yyyy-MM-dd(:78)·半角逗号「,请审核」)→atb900=userStore.atb930+";"+atb930_new(:97
  // 分号串·第一段=fields 选值·06册 :16『审核按 SUBSTR(INSTR+1)取第二段』故第一段不影响审核)→
  // REQ-047bd90ca8f54b798ed71d49ba3fab1e(:98 type M tdblService.update→网关 archiveForTransfer;
  // 旧 dc parameters 嵌套 atc900="$"串(律⑬)=新网关 atc900s 数组通路形变申报·06册 8091 实弹同族
  // 重放已验)→alert「您当前申请的《员工调转结算单元审核》已经提交成功，请等待审核！」(:101 全角
  // 叹号)→resetForm2 活块(:321-351=右单元清+右网格清+tb91 重置预置五件 atb911:'26'/atb912:'2'/
  // aae019/aae020/aae036 :336-342 verbatim·左网格不动=旧同形不自动刷新)。
  // TB91 申请信息面板 4 字段全只读(旧 jsp :173/:179/:187/:193 readonly:'true' 同形·码表转译
  // atb911=lemis_codelist_atb911/atb912=lemis_codelist_atb912→api.codes ATB911/ATB912·缺件
  // 原值回落=319 先例族); aae013 备注恒空(旧 tb91Store addRow 预置五件无 aae013=null·tb91
  // payload 不带=同效)。
  function blZh(arr, v) { // 「代码-名称」串转译显示(缺件原值回落)
    const it = (arr || []).find(x => x.v === v);
    return it ? (it.v + "-" + it.zh) : (v || "");
  }
  const NB_STATS = [ // 9 字段(jsp :73-:134 renderType/desc verbatim·九 connect :7-15 位次)
    { c: "atj001", zh: "应结算单位数", dlg: "tb93" },
    { c: "atj001_1", zh: "已结算单位数", dlg: "tb96" },
    { c: "atj001_2", zh: "未结算单位数", dlg: "tj0f1" },
    { c: "atj002", zh: "到账笔数", dlg: "tb97" },
    { c: "atj002_1", zh: "到账总额", dlg: "tb97" },
    { c: "atj003", zh: "清欠单数", dlg: "tb9a" },
    { c: "atj003_1", zh: "清欠总额", dlg: "tb9a" },
    { c: "atj004", zh: "欠费单数", dlg: "tb96c" },
    { c: "atj004_1", zh: "欠费总额", dlg: "tb96c" },
  ];
  const NB_DLG_COLS = { // 五弹窗文件网格列(jsp cell renderType verbatim·旧 265/300/100/95px 宽省略)
    tb93: ["atb931", "aab004"],
    tb96: ["atb931", "aab004", "atb961", "atb962", "atb96z"],
    tj0f1: ["atb931", "aab004"],
    tb97: ["atb931", "atb976", "atb971", "atb973_1", "atb973", "atb974"],
    tb9a: ["atb931", "atb9a1", "atb973", "atb961", "atb962", "atb968", "atb969", "atb96z"],
  };
  const NB_DLGS = { // 七弹窗位(六函数): 五 REQ 同号直用·store 与 registry stores 同名
    tb93: { title: "结算单元列表", req: "REQ-bfc06df22aa84cbca2a4bb93f93ad76c", store: "v_ab01_tb90_tb93Store" },
    tb96: { title: "已结算单位列表", req: "REQ-a6a3755a104f42fcba21d2cdd76d78fc", store: "tb96Store", flag: "0" },
    tj0f1: { title: "未结算单位列表", req: "REQ-cca32cfa153b4396b1506e307a9c1035", store: "tj0z4Store" },
    tb97: { title: "到账列表", req: "REQ-9b8ae8ec27cd4a1b8dc62ea1c786e28a", store: "tb97Store" },
    tb9a: { title: "清欠列表", req: "REQ-fd5c7a1714274137b2e3e1dccb5078de", store: "v_tb9aStore" },
    tb96c: { title: "费用清单列表", req: "REQ-a6a3755a104f42fcba21d2cdd76d78fc", store: "tb96Store", flag: "1" },
  };
  const nb = reactive({ ym: "", stats: {}, busy: false,
    dlg: { open: false, title: "", cols: [], rows: [], busy: false },
    codes96z: [], codes976: [] });
  function nbQuery() { // 旧 doQuery(:45-51): createCondition(form_1) aae002 条件→REQ-353af682
    // →form_2 bind=新消费面 stats 单行回填(通用网格=查询腿不动 R209 母锚·旧页无网格=形状注记)
    nb.busy = true;
    api.iquery("REQ-353af68215864109a067b80c718d8225",
      { store: "tj0z3Store", aae002: String(nb.ym), page: "1", pageSize: "10" }).then(r => {
      nb.stats = (r.rows || [])[0] || {}; nb.busy = false;
    }).catch(e => { ElMessage.error(e.message); nb.busy = false; });
  }
  async function nbTj() { // 旧 doTj(:24-43) verbatim 链
    if (!nb.ym || !/^\d{6}$/.test(String(nb.ym))) { ElMessage.error("请校验必录项!"); return; } // :26 半角叹号
    nb.busy = true;
    try {
      await api.proc("PKG_统计报表.PRC_结算汇总表", { prm_aae002: String(nb.ym) }); // :30-33
      nbQuery(); // :40 成功即 doQuery
    } catch (e) { ElMessage.error(e.message); } // :34-38 appCode=-1 errMsg 透出(alert→toast 形制族)
    nb.busy = false;
  }
  function nbReset() { // 旧 doReset(:18-22): form_1+form_2 复位+aae002 回当月(:21)
    nb.ym = curYm(); nb.stats = {};
  }
  function nbOpenDlg(kind) { // 六函数钻取(旧 :52-156): 钻取总闸不搬(立档 ⑥② 裁定=有意差异)
    const d = NB_DLGS[kind];
    nb.dlg.title = d.title; nb.dlg.cols = NB_DLG_COLS[kind]; nb.dlg.rows = []; nb.dlg.open = true;
    const q = { store: d.store, page: "1", pageSize: "200" };
    if (d.flag !== undefined) q.aae002 = String(nb.ym); // tb96 dialog :6 aae002 条件
    if (d.flag === "1") q.atb96z = "1";                 // tb96 dialog :8-10 flag='1' → and atb96z='1'
    if (kind === "tj0f1") { q.atj001 = "未结算单位"; q.aae002 = String(nb.ym); } // tj0f1 dialog :6 verbatim
    if (kind === "tb9a") q.aae002 = String(nb.ym);      // tb9a dialog :6 verbatim
    if (kind === "tb97") {                              // tb97 dialog :6: dstatus='1' and aae136 当月窗
      q.dstatus = "1";
      const ym = String(nb.ym);
      const first = ym.slice(0, 4) + "-" + ym.slice(4, 6) + "-01";
      const dt = new Date(Number(ym.slice(0, 4)), Number(ym.slice(4, 6)) - 1, 1);
      dt.setMonth(dt.getMonth() + 1); // 旧 last_day(...)+1 = 次月首同域
      const nx = dt.getFullYear() + "-" + String(dt.getMonth() + 1).padStart(2, "0") + "-01";
      q.__fx = JSON.stringify([{ c: "aae136", o: "ge", v: first }, { c: "aae136", o: "lt", v: nx }]);
    }
    if (!nb.codes96z.length) api.codes("ATB96Z").then(v => nb.codes96z = lxOpts(v));
    if (!nb.codes976.length) api.codes("ATB976").then(v => nb.codes976 = lxOpts(v));
    nb.dlg.busy = true;
    api.iquery(d.req, q).then(r => { nb.dlg.rows = r.rows || []; nb.dlg.busy = false; })
      .catch(e => { ElMessage.error(e.message); nb.dlg.busy = false; });
  }
  // ── I001 P3(333 批): tdna 提醒事项管理整面(旧 tdna_cont.js :1-311 亲读) ──
  const NA_STATS = [ // 8 字段(jsp :65/:71/:89/:95/:101/:117/:123/:129 页面标签 verbatim·与 ds 标签异者从页面·旧 connect :6-7/:11-16 位次; atj0163 折子号余额不足3个月无 connect 无页面字段=孤儿列立档⑥①)
    { c: "atj016a", zh: "当月协议到期", dlg: "tb90" },
    { c: "atj016b", zh: "下月协议到期", dlg: "tb901" },
    { c: "atj0161", zh: "当月合同到期", dlg: "tc901" },
    { c: "atj016c", zh: "下月合同到期", dlg: "tc902" },
    { c: "atj0164", zh: "欠费清单", dlg: "tb93" },
    { c: "atj0162", zh: "当月达龄", dlg: "tc903" },
    { c: "atj016d", zh: "三个月内达龄", dlg: "tc904" },
    { c: "atj016f", zh: "半年内达龄", dlg: "tc905" },
  ];
  const NA_TC90_COLS = ["aac002", "aac003", "aac004", "aac006", "atc90x", "atb90r", "atc90a", "atc90b", "atc90c", "atc90d", "atc90p", "aaa101", "aaa203", "atc90pa", "aaa111", "aaa603", "atc90w", "aaa121", "aaa503", "aae00b"]; // TC90 弹窗 fixed 2+header 18 命名列(jsp cell verbatim·尾空 cell 省略)
  const NA_DLG_COLS = { // 四弹窗文件网格列(旧 jsp header cell renderType verbatim)
    tb90: ["aab004", "atb904", "atb906", "atb907"],
    tb901: ["aab004", "atb904", "atb906", "atb907"],
    tc901: NA_TC90_COLS, tc902: NA_TC90_COLS, tc903: NA_TC90_COLS,
    tc904: NA_TC90_COLS, tc905: NA_TC90_COLS,
    tb93: ["atb931", "aae002", "atc937", "atb961", "atb962", "atb96z"],
  };
  const NA_DLGS = { // 八弹窗位(旧 title verbatim cont js :35/:51/:115/:131/:147/:163/:179/:195)
    tb90: { title: "单位派遣协议查看" },
    tb901: { title: "单位派遣协议查看" },
    tc901: { title: "当月合同到期查看" },
    tc902: { title: "下月合同到期查看" },
    tc903: { title: "当月达龄查看" },
    tc904: { title: "三个月内达龄查看" },
    tc905: { title: "半年内达龄查看" },
    tb93: { title: "欠费账期查看" },
  };
  const na = reactive({ stats: {}, busy: false,
    dlg: { open: false, title: "", cols: [], rows: [], busy: false },
    codes: {} }); // 码表懒装: atb904/aac004/atb90r/atc90a/atc90p/atc90pa/atc90w/aab00e/atb934/atb96z
  function naTj() { // 旧 doTj(:288-303): PKG_RCPQ_TJ.PRC_WARM_SUGGESTION [aae011+''](:290-292)
    // →appCode=-1 alert errMsg(:294-298)→成功即 doQuery(:300); 旧无校验门(页无录入件)
    na.busy = true;
    api.proc("PKG_RCPQ_TJ.PRC_WARM_SUGGESTION", { prm_aae011: String(api.store.oper.aae011 || "") }) // 具名通路形变申报(旧 lemis.util.getProcedure 位置参 paraIn)
      .then(() => naQuery()) // :300 成功即 doQuery
      .catch(e => ElMessage.error(e.message)) // :294-298 errMsg 透出(alert→toast 形制族)
      .finally(() => { na.busy = false; }); // busy 复位恒行(317 课)
  }
  function naQuery() { // 旧 doQuery(:305-311): REQ-02c91bcc tj016Store→id_form 单行回填
    // R287 判词: 旧回填不按用户过滤(旧 setInteraction 后直 query=全行集·form 绑首行=回填可能
    // 非本人行=旧缺陷面)维持不搬(I002 总闸先例形)——新侧恒 aae011=本经办人
    api.iquery("REQ-02c91bccee684125a20e2b4370dc17a6",
      { store: "tj016Store", aae011: String(api.store.oper.aae011 || ""), page: "1", pageSize: "10" })
      .then(r => { na.stats = (r.rows || [])[0] || {}; })
      .catch(e => ElMessage.error(e.message));
  }
  function naOpenDlg(dlg) { // 八函数钻取(旧 :29-204): 各自 self-gate if(!id_atj016X.getValue())
    // 静默 return=未算不出弹照搬(na.stats 值 undefined/null/'' 拦·'0' 串真值可弹空窗=旧同态);
    // 承载形变申报: 动态列 el-dialog 单壳(旧四弹窗文件四壳)+TC90 弹窗内查询 form/行双击
    // tdbb 二级详情不搬(旧 dialog 内活件·单333 T1 承载形变制)
    if (!dlg) return;
    const fld = NA_STATS.find(f => f.dlg === dlg);
    const v = na.stats[fld.c];
    if (v === undefined || v === null || v === "") return; // 旧 getValue() 空静默拦同态
    const d = dlg === "tc901" ? "tc901" : dlg;
    na.dlg.title = NA_DLGS[d].title; na.dlg.cols = NA_DLG_COLS[d]; na.dlg.rows = []; na.dlg.open = true;
    const codesNeed = { tb90: ["ATB904"], tb901: ["ATB904"],
      tc901: ["AAC004", "ATB90R", "ATC90A", "ATC90P", "ATC90PA", "ATC90W", "AAB00E"],
      tc902: ["AAC004", "ATB90R", "ATC90A", "ATC90P", "ATC90PA", "ATC90W", "AAB00E"],
      tc903: ["AAC004", "ATB90R", "ATC90A", "ATC90P", "ATC90PA", "ATC90W", "AAB00E"],
      tc904: ["AAC004", "ATB90R", "ATC90A", "ATC90P", "ATC90PA", "ATC90W", "AAB00E"],
      tc905: ["AAC004", "ATB90R", "ATC90A", "ATC90P", "ATC90PA", "ATC90W", "AAB00E"],
      tb93: ["ATB96Z", "ATB934", "ATC937"] }[d] || [];
    codesNeed.forEach(cat => { if (!na.codes[cat]) api.codes(cat).then(vv => na.codes[cat] = lxOpts(vv)).catch(() => {}); });
    na.dlg.busy = true;
    api.wb("/tdna-drill?kind=" + encodeURIComponent(d)
      + "&aae011=" + encodeURIComponent(String(api.store.oper.aae011 || ""))
      + "&isleader=" + encodeURIComponent(String(api.store.oper.isleader || "0")))
      .then(r => { na.dlg.rows = r || []; na.dlg.busy = false; })
      .catch(e => { ElMessage.error(e.message); na.dlg.busy = false; });
  }
  const NA_CODE_OF = { atb904: "ATB904", aac004: "AAC004", aab00e: "AAB00E", atb90r: "ATB90R",
    atc90a: "ATC90A", atc90p: "ATC90P", atc90pa: "ATC90PA", atc90w: "ATC90W",
    atb96z: "ATB96Z", atb962: "ATB934", atc937: "ATC937" }; // 旧弹窗 jsp renderType codelist 绑定 verbatim(atb962 列绑 atb934 码表=tdna_dialog_TB93.jsp :34 原样)
  function naCell(c, row) { // 码表列转义(blZh 同形); 无码表类原值直显(aae002 费用清单月 lemis_codelist_aae002 PG aa10 零行=码表缺如实申报)
    const cat = NA_CODE_OF[c];
    if (cat && na.codes[cat]) return blZh(na.codes[cat], row[c]);
    return row[c] == null ? "" : String(row[c]);
  }
  function lxOpts(arr) { // approval.js :556 opts 先例: "102-103"→{v,zh}(codes() 回 item 串数组)
    return (arr || []).map(it => { const i = it.indexOf("-"); return { v: i < 0 ? it : it.slice(0, i), zh: i < 0 ? it : it.slice(i + 1) }; });
  }
  // 开弹窗=旧 doAdd(:40-76): 选中门「请至少选择一条到账信息!」(:76 半角叹号实锚)→主网格行取
  // aac003/aaa030/aaa031(初值=" "·多选循环末行覆盖=旧代码照搬铁律8)＋atb971 parseFloat 累加→
  // DialogUtil「发票信息新增」(dialogData{flag:"A",atb991_flag,aac003,aaa030,aaa031,atb971})。
  // 新=单选网格=形状差异申报(多选累加→单选单行); 弹窗 resetForm(:57-72) 11 默认 verbatim:
  // atb99z='2'/atb991='2'/aaa030/aaa031(带出)/dstatus='0'/atb995='0'/atb994=atb971(带出)/
  // atb99y=aac003(带出)/aae019/aae020=user/aae036=now
  function boV(row, c) { const v = row[c]; return v === undefined || v === null || v === "" ? "—" : String(v); }
  // ═══ 单437(2026-12-16 用户直令「改成纯日期型，或者把前台界面改成纯日期型就行」·前台显示路径·禁 DDL) ═══
  // TC02 四日期列(aac006/atc021/atc022/atc023·实体 LocalDate·PG timestamp 列)查询腿 wire 形=T 串
  // ("yyyy-MM-ddTHH:mm:ss.000+08:00"·127 桥单毒源链: QueryExecutor 返回原始 JDBC 对象), boV=String(v)
  // 原样→弹窗禁灰 input/主网格显尾巴(debug437 BEFORE 实拍)。显示层纯日期化: boDate=boV 日期版(空→"—"
  // 同 boV·值 slice(0,10)); mmFmt=tdil/tdim 主网格 formatter(非日期列原样透传同 iwFmt 形·行数据零改写)。
  // 范围仅 tdil/tdim 两面(AC01/TC90 等他面同名列不在本单); 存库/导出数据面零改(wire 原样回传,
  // WbJacksonConfig LocalDateTolerant 纯日期/T 形两容忍=127 桥单通道契约); tdil 三件 picker+tdim atc031
  // picker 显示已纯(value-format 宽解析·BEFORE 实拍)零触碰; 可逆=弹窗四处 boDate 还原 boV+grid
  // formatter 条件去掉即回 7394677 形。
  function boDate(row, c) { const v = row[c]; return v === undefined || v === null || v === "" ? "—" : String(v).slice(0, 10); }
  const TD_DATE_COLS = ["aac006", "atc021", "atc022", "atc023"];
  // 单470 批4: 池扩 aae036+atc031(主网格域·437 批=弹窗 picker 域不同显示位)·tdil/tdim/tdiq
  // 三面 wire 五列全 iso_t 实证(REQ-tdil/tdim_cont-tc02Store_new-Q·REQ-tdiq_cont-tc02Store-Q·
  // atc031 curl 现时点实值全 iso_t·r1 计数 mixed 如实注以 curl 为裁)·atc021/022/023 三列
  // mmFmt 436 已截=显示已纯零新增·可逆=回删两名即回 436 基线态。
  TD_DATE_COLS.push("aae036", "atc031");
  function mmFmt(row, col, val) { return TD_DATE_COLS.includes(col.property) ? (val == null || val === "" ? "" : String(val).slice(0, 10)) : val; }
  // 单470 批4: tdis/tdiu 面日期纯化分流(518 裁定截 yyyy-MM-dd)·TDIS=tdis 面 3 名(aae036+
  // atc90c/d wire REQ-tdis_cont-tc04Store-Q iso_t×20 三列实证)·TDIU=tdiu 面 1 名(wire
  // REQ-319992e0 aae036 iso_t×20)·面级分流=className·非命中臂交回原收割器·可逆=删两臂
  // +两池即回批3 态。
  const MT_TDIS_DATE_COLS = ["aae036", "atc90c", "atc90d"];
  const MT_TDIU_DATE_COLS = ["aae036"];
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

  // ═══ 单409 子波1 O/P: 生育津贴支付确认 + 退休待遇审批两键 ═══
  // 经办五件映射=旧侧显式 aae 族(tdiu_cont.js doLeader :32-39 / tdip_dialog_update.js doSave :26-31):
  // aae211←getUserInfo.aae011 / 217←017 / 219←019 / 220←020 / 222←022 + aae236=now——
  // 注意是 aae 族非 bae 族, 不能走 api.operBae()(321 课)
  function aaeStamps() { const a = api.operAae();
    return { aae211: a.aae011, aae217: a.aae017, aae219: a.aae019, aae220: a.aae020, aae222: a.aae022 }; }
  const IPD_EDIT = ["atc90c", "atc90d", "atc043", "atc042_dw", "atc042_gr"];
  const IPD_ZH = { aac002: "公民身份号码", aac003: "姓名", aac004: "性别", aac006: "出生日期",
    atb931: "结算单元名称", atc041: "日期", atc042: "生育补助金", aae002: "费款所属期",
    aae219: "确认人", aae236: "确认日期", aae220: "确认机构" }; // 旧 tdip_dialog_update.jsp desc verbatim
  const IPD_RO = ["aac002", "aac003", "aac004", "aac006", "atb931", "atc041", "atc042", "aae002", "aae219", "aae236", "aae220"]; // 旧只读面字段序(jsp :39-155)
  // 单470 批2: IPD 弹窗只读面日期三件(aac006/atc041/aae236·436 boDate 形=disabled 展示件)
  // 显示截 10 位复刻旧 91 契约(atc90c/atc90d 可编辑件已在 ipCommOpen 既有 slice 净化+
  // date-picker 宽解析零触碰·436 picker 先例同律)。可逆=还原本函数为纯 String 直显。
  const IPD_DATE_COLS = ["aac006", "atc041", "aae236"];
  function ipdShow(c) { const v = st.ipd.disp[c]; if (v == null) return ""; const s = String(v); return IPD_DATE_COLS.includes(c) ? s.slice(0, 10) : s; }
  function ipCommOpen() { // 旧 doComm(tdip_cont.js:44-66): 门「请选择一条生育津贴信息！」(:63 全角)→
    // DialogUtil「生育津贴确认」dialogData{atc040}→弹窗 qsSelect(:15-28) 载行+预填确认人三件
    const r = st.grids.ip.sel;
    if (!r) { ElMessage.error("请选择一条生育津贴信息！"); return; }
    if (!st.ipd.o43.length) api.codes("AAA401").then(a => { st.ipd.o43 = lxOpts(a); }); // 旧 lemis_codelist_aaa401
    const f = {}; IPD_EDIT.forEach(c => { f[c] = r[c] == null ? "" :
      String(r[c]).slice(0, c === "atc90c" || c === "atc90d" ? 10 : 999); });
    st.ipd.row = r;
    st.ipd.disp = { ...r, aae219: api.operAae().aae019, aae220: api.operAae().aae020,
      aae236: api.fmtD(api.nowLocal()) }; // 旧 qsSelect :22-27 预填同形(只读面显示当前经办人/当日)
    st.ipd.form = f; st.ipd.open = true;
  }
  function ipCommSave() { // 旧 tdip_dialog_update.js doSave(:23-46): isModifiedAndValidate 无修改
    // 「数据没有修改！」(:41 全角)→aae214='1'(:25)+经办五件+aae236(:26-31)→REQ-09cae331(:33·
    // TABS.ip.save)→「保存成功」(:37 无标点·弹窗不关=旧同款); 关闭触发父 doQuery(:60-62 等义)
    const f = st.ipd.form, r = st.ipd.row;
    const dirty = IPD_EDIT.some(c => String(f[c] == null ? "" : f[c]) !==
      (r[c] == null ? "" : String(r[c]).slice(0, c === "atc90c" || c === "atc90d" ? 10 : 999)));
    if (!dirty) { ElMessage.warning("数据没有修改！"); return; }
    st.ipd.busy = true;
    api.interaction(TABS.find(x => x.key === "ip").save,
      { rows: [{ ...r, ...f, aae214: "1", ...aaeStamps(), aae236: api.fmtD(api.nowLocal()) }] })
      .then(() => { st.ipd.busy = false; ElMessage.success("保存成功");
        st.ipd.row = { ...r, ...f }; }) // 行面同步=旧 setItemValue 后 form 与行同值, 再点确认=「数据没有修改！」同态
      .catch(e => { st.ipd.busy = false; ElMessage.error("保存失败: " + e.message); });
  }
  function ipCommClosed() { load("ip"); } // 旧 doComm onComplete doQuery(:60-62) 等义
  function tdiuLeader() { // 旧 doLeader(tdiu_cont.js:25-45): 门==1「请选择一条审核信息！」(:44 全角)→
    // atc106←查询区 jsid_atc106 + atc105='2' + 经办六件(:31-39)→REQ-83ee8bc9(:40)→「保存成功」(:42-43)
    const r = st.grids.tdiu.sel;
    if (!r) { ElMessage.error("请选择一条审核信息！"); return; }
    st.ud.row = r; st.ud.atc106 = r.atc106 == null ? "" : String(r.atc106); st.ud.open = true; // atc106 行预填=承载形变申报(旧取查询区输入)
  }
  function tdiuLeaderSave() { // 旧无 doQuery 收尾→新关弹窗+刷新=等义收尾(申报)
    const r = st.ud.row;
    st.ud.busy = true;
    api.interaction(TABS.find(x => x.key === "tdiu").save,
      { rows: [{ ...r, atc106: st.ud.atc106 === "" ? null : st.ud.atc106, atc105: "2",
        ...aaeStamps(), aae236: api.fmtD(api.nowLocal()) }] })
      .then(() => { st.ud.busy = false; ElMessage.success("保存成功"); st.ud.open = false; load("tdiu"); })
      .catch(e => { st.ud.busy = false; ElMessage.error("保存失败: " + e.message); });
  }
  function tdiuPass() { // 旧 doPass(tdiu_cont.js:47-71): 门>0「请至少选择一条数据!」(:71 半角 verbatim)→
    // 循环 atc105='2'+经办六件(:52-64)→REQ-83ee8bc9(:66)→「保存成功」(旧无 doQuery→新补刷新=等义收尾)。
    // 两有意差异候认: ①旧 getRow(i) 写 RowSet 前 N 行与勾选集脱钩=旧缺陷面→新按勾选集提交;
    // ②旧 page_init :8 btn_confirm.setVisible(false) 运行态隐藏→新可见可用
    const rs = st.grids.tdiu.selAll || [];
    if (!rs.length) { ElMessage.error("请至少选择一条数据!"); return; }
    st.ud.bbusy = true;
    const rows = rs.map(r => ({ ...r, atc105: "2", ...aaeStamps(), aae236: api.fmtD(api.nowLocal()) }));
    api.interaction(TABS.find(x => x.key === "tdiu").save, { rows })
      .then(() => { st.ud.bbusy = false; ElMessage.success("保存成功"); load("tdiu"); })
      .catch(e => { st.ud.bbusy = false; ElMessage.error("保存失败: " + e.message); });
  }
  function onGridSelAll(k, rows) { if (st.grids[k]) st.grids[k].selAll = rows; } // 勾选集(tdiu 批量审批用)

  // ═══ 单411 子波1: tdic 退休申报写腿三键(旧 tdic_cont.jsp 整页表单→网格选行+弹窗编辑承载形变·dab/I071 先例族) ═══
  // 旧面结构(jsp 亲读): 双 QS(qs_1 configId=tc10 查已申报人→qsSelect 载行 :10-22; aac002=QuickSearch
  // jsid_aac002 configId=v_tc90_tb90_tb93_1→qsSelectAac002 带出 :23-33) + form_1「人员信息」9 域(bind
  // v_tc90_tb90_tb93Store 全 readonly·aac004 codelist lemis_codelist_aac004) + form_2「退休信息」8 域(bind
  // tc10Store·atc101/102/107/aae013 可录·atc104 codelist lemis_codelist_atc104 readonly·aae036/019/020 readonly;
  // jsp :107-:181 零 required meta=校验面恒过) + 三键 btn_add「新增」→resetForm(:34-47)/btn_save「审批」→doSave
  // (:48-69)/btn_del「删除」→doDel(:70-97)。新承载: 工具栏 新增(icAdd=resetForm+弹窗新增态)/修改(icMod=qsSelect
  // 等义·网格选行→aac001 载 TC10 行)/删除(icDel=doDel 等义·同选行承载), 弹窗内 审批(icSave=doSave 等义·label=旧
  // btn_save verbatim)+检索选人区(icQSearch=jsid_aac002 QS 等义·iwQSearch 先例同构)
  const IC_COPY = ["aac001", "aac002", "aac003", "aac004", "aab001", "aab004", "aaa030", "aaa031", "atb900", "atb930", "atb931", "atc900"]; // 旧 copyFrom(:29 "all","all",["system"]) 等义面=视图∩TC10 元数据交集 12 列(bab305/aae005/aac007 三视图列只进显示面不进 TC10·承载列单申报)
  function icZh4(v, opts) { const it = opts.find(x => x.v === String(v == null ? "" : v)); return it ? it.zh : (v == null ? "" : String(v)); }
  function icCodeLoad() { // 旧 codelist 三件(atc101/atc104/atc107)+aac004 显示转译(iwCodes 共享 AAC004)
    if (!st.ic.o101.length) api.codes("ATC101").then(v => st.ic.o101.push(...lxOpts(v))).catch(() => {});
    if (!st.ic.o104.length) api.codes("ATC104").then(v => st.ic.o104.push(...lxOpts(v))).catch(() => {});
    if (!st.ic.o107.length) api.codes("ATC107").then(v => st.ic.o107.push(...lxOpts(v))).catch(() => {});
    iwCodeLoad();
  }
  function icTpl() { // 旧 resetForm :36-41 addRow 四件(经办人/机构=登录者·经办日期=getCurrentDBTime·atc104='1' 未审批)
    const u = api.store.oper || {};
    return { aae019: u.aae019 || "", aae020: u.aae020 || "", aae036: api.nowLocal(), atc104: "1" };
  }
  function icAdd() { // 旧 btn_add→resetForm(:34-47): tc10Store reset+addRow 四件+form 重 bind+弹窗新增态
    icCodeLoad();
    st.ic.isNew = true; st.ic.row = Object.assign({}, icTpl()); st.ic.view = {}; st.ic.snap = {};
    st.ic.q = ""; st.ic.qRows = []; st.ic.qSel = null; st.ic.open = true;
  }
  async function icQSearch() { // 旧 jsid_aac002 QS(jsp :47 meta configId=v_tc90_tb90_tb93_1·popup 身份证号 aac002
    // 200px/姓名 aac003 100px/单位名称 aab004 200px 三列 verbatim·defaultText「输入公民身份号码或姓名查询已审批的信息」)
    const v = (st.ic.q || "").trim(); if (!v) return;
    st.ic.qBusy = true;
    try {
      const r = await api.iquery("REQ-a7e07973764549e49c7ff812819e380d",
        { store: "v_tc90_tb90_tb93Store", aac002__rlike: v, page: "1", pageSize: "20" });
      st.ic.qRows = r.rows || [];
      if (!st.ic.qRows.length) ElMessage.warning("未检索到员工");
    } catch (e) { ElMessage.error(e.message); }
    st.ic.qBusy = false;
  }
  function icPick() { // 旧 qsSelectAac002(:23-33) 等义: resetForm 后 copyFrom(v_tc90 行→tc10 行,"all","all",["system"])
    const r = st.ic.qSel; if (!r) return;
    st.ic.row = Object.assign({}, icTpl());
    IC_COPY.forEach(c => { st.ic.row[c] = r[c]; }); // 12 列=两 store 元数据交集(旧 all 等义面·system 列族=经办四件 icTpl 预填不覆盖)
    st.ic.view = Object.assign({}, r); // 显示面含 bab305/aae005/aac007 视图-only 列(form_1 bind 视图 store 同构)
  }
  async function icMod() { // 旧 qs_1→qsSelect(:10-22) 等义: resetForm→v_tc90 query atc900=X→tc10Store query
    // aac001=X(同 REQ 双 store :13-20 直译)。旧 qs_1 configId=tc10 只列已申报人=载行恒命中; 新网格=全视图→
    // 未申报人选行防御门(补强差异申报·407 先例族); 选行门=新侧防御(旧 QS 无空选路径·文案=通用门族)
    const r = st.grids.tdic.sel;
    if (!r) { ElMessage.warning("请选择一条数据!"); return; }
    icCodeLoad();
    st.ic.busy = true;
    try {
      const q = await api.iquery("REQ-a7e07973764549e49c7ff812819e380d",
        { store: "tc10Store", aac001: r.aac001, page: "1", pageSize: "1" });
      const row = (q.rows || [])[0];
      if (!row) { st.ic.busy = false; ElMessage.warning("该人暂无退休申报记录，请通过「新增」申报"); return; }
      st.ic.isNew = false; st.ic.row = Object.assign({}, row); st.ic.snap = Object.assign({}, row);
      st.ic.view = Object.assign({}, r);
      st.ic.q = ""; st.ic.qRows = []; st.ic.qSel = null; st.ic.open = true;
    } catch (e) { ElMessage.error(e.message); }
    st.ic.busy = false;
  }
  function icDirty() { // 旧 doSave :49 isModifiedAndValidate([form_2])=tc10 行改动判定(jsp 零 required meta=校验面恒过·
    // 新增态 addRow=NEWMODIFIED 恒真; 修改态=任一绑定域变更)——新=可录四域 dirty 对拍(无修改静默 return=旧同款)
    return ["atc101", "atc102", "atc107", "aae013"].some(c =>
      String(st.ic.row[c] == null ? "" : st.ic.row[c]) !== String(st.ic.snap[c] == null ? "" : st.ic.snap[c]));
  }
  async function icSave() { // 旧 doSave(:48-69) 逐门等义: isModifiedAndValidate→dup 门→atc104 门→save→「保存成功」
    if (st.ic.isNew && !st.ic.qSel) { ElMessage.warning("请先检索并选择员工!"); return; } // 新增态未选人防御门(旧空人行直批=孤儿 TC10 行 quirk 不搬·R287 申报)
    if (!st.ic.isNew && !icDirty()) return; // 旧 :49 外门 false=静默 return(无文案·如实照搬)
    // 旧 :50-54 dup 门=getCountByHql("count TC10 where aac002='..'")>0 拦——无自我排除=修改态保存亦恒被拦
    // (旧源直译如实照搬·审批键实义=首次申报专用·候认①申报回执)
    const dup = await api.iquery("REQ-a7e07973764549e49c7ff812819e380d",
      { store: "tc10Store", aac002: st.ic.row.aac002, page: "1", pageSize: "1" });
    if ((dup.totalCount || 0) > 0) { ElMessage.error("该人已申报过退休，无法再次申报！"); return; } // :52 verbatim(全角叹号)
    if (String(st.ic.row.atc104) === "2") { ElMessage.error("该信息审批通过，无法修改！"); return; } // :55-60(dup 门恒先拦=旧序忠实·死门如实保留)
    st.ic.busy = true;
    try {
      const payload = Object.assign({}, st.ic.row, { __state: st.ic.isNew ? "new" : "modified" });
      if (st.ic.isNew) delete payload.atc100; // 新增勿传主键(执行器协议·JPA SEQ_TC10_ATC100 发号=411 发号器 delta 断言化腿)
      await api.interaction(TABS.find(x => x.key === "tdic").save,
        { store: "tc10Store", rows: [payload], aae011: api.store.oper.aae011 }); // registry 双 store 候选=显式传 tc10Store(301 恒行)
      ElMessage.success("保存成功"); // :63-65 verbatim·弹窗不关不刷新=忠实(旧 save 回调仅 alert)
      if (st.ic.isNew) { st.ic.isNew = false; st.ic.snap = Object.assign({}, st.ic.row); } // 保存后行态 NEWMODIFIED→NORMAL=旧 DataStore 提交态同构(再点审批=无修改静默·删除门可过)
    } catch (e) { ElMessage.error(e.message); }
    st.ic.busy = false;
  }
  async function icDel() { // 旧 doDel(:70-97) 逐门等义: NEWMODIFIED 门「无可操作数据！」(:71-74·旧=form 行未保存
    // (新增/带出)态拦; 新承载=网格选行无 TC10 行同门文案)→atc104='2' 门「该信息审批通过，无法删除！」(:75-80)
    // →confirm「此操作不能回退，是否确认删除该条数据?」title 提示信息(:92-96 半角问号 verbatim)→deleteRow+
    // REQ save(:83-85)→「删除成功！」(:86)+resetForm(:87); 取消支静默(:90); 旧物理删=铁律8 候选改造清单
    // (TC10 无逻辑删列·忠实不顺手改·申报回执)
    const r = st.grids.tdic.sel;
    if (!r) { ElMessage.warning("无可操作数据！"); return; }
    st.ic.busy = true;
    let row = null;
    try {
      const q = await api.iquery("REQ-a7e07973764549e49c7ff812819e380d",
        { store: "tc10Store", aac001: r.aac001, page: "1", pageSize: "1" });
      row = (q.rows || [])[0];
    } catch (e) { ElMessage.error(e.message); }
    st.ic.busy = false;
    if (!row) { ElMessage.warning("无可操作数据！"); return; } // 未申报人无可删=旧 NEWMODIFIED 门同面(承载形变申报)
    if (String(row.atc104) === "2") { ElMessage.error("该信息审批通过，无法删除！"); return; } // :75-80 verbatim
    ElementPlus.ElMessageBox.confirm("此操作不能回退，是否确认删除该条数据?", "提示信息", { type: "warning" }).then(async () => {
      st.ic.busy = true;
      try {
        await api.interaction(TABS.find(x => x.key === "tdic").save,
          { store: "tc10Store", rows: [Object.assign({}, row, { __state: "deleted" })], aae011: api.store.oper.aae011 });
        ElMessage.success("删除成功！"); // :86 verbatim(全角叹号)
        st.ic.open = false; // 行已删=弹窗若开即关(resetForm 形态重置等义·网格刷新收尾申报)
        load("tdic");
      } catch (e) { ElMessage.error(e.message); }
      st.ic.busy = false;
    }).catch(() => {}); // 取消支静默(:90)
  }

  // ═══ 单411 子波2: tdil 工伤认定写腿三键(旧 tdil_cont.jsp 整页表单→网格选行+弹窗编辑承载形变·ic 同族) ═══
  // 旧面结构(jsp 亲读): 顶部 qs_1 QS(configId=tc02 查已保存认定→qsSelect :80-92 resetForm→atc020 条件→
  // REQ-tdil_cont-tc02Store_new-Q query) + form_1「人员信息」6 域(qs_aac002=QS configId=tdil_tc90 可检索带出
  // qsSelectAac002 :48-63+aac003/aac004/aac006/aab004 readonly+aae013 可录; jsp :29-:91) + form_2「工伤认定
  // 项目信息」8 域(atc021/022/023/024+aae013 二现可录·aae019/aae020/aae036 readonly; jsp :93-:161 零 required
  // meta=校验面恒过) + 三键 btn_add_c「新增」→resetForm(:66-77)/btn_save「保存」→doSave(:93-132)/jsid_del
  // 「删除」→doDel(:134-156)。新承载: 工具栏 新增(tlAdd)/修改(tlMod=qsSelect 等义·网格选行→atc020 载 TC02 行)/
  // 删除(tlDel=doDel 等义·同选行承载), 弹窗内 保存(tlSave=doSave 等义·label=旧 btn_save verbatim)+检索选人区
  // (tlQSearch=qs_aac002 QS 等义·tlPick=qsSelectAac002 带出 8 列 verbatim :52-59)
  const TL_COPY = ["atc900", "aac001", "aac002", "aac003", "aac004", "aac006", "aab004", "aab001"]; // 旧 qsSelectAac002 :52-59 setItemValue 八件逐列同序 verbatim
  function tlTpl() { // 旧 resetForm :69-73 addRow 三件(经办人/机构=getUserInfo·经办日期=lemis.util.getCurrentDBTime)
    const u = api.store.oper || {};
    return { aae019: u.aae019 || "", aae020: u.aae020 || "", aae036: api.nowLocal() };
  }
  function tlAdd() { // 旧 btn_add_c→resetForm(:66-77): tc02Store reset+addRow 三件+form_2/form_1 重 bind(:74-75)
    // +qs_aac002.clearStateNoEvent(:76); 新=同模板预填+弹窗新增态(无 atc104 件=TD02 无审批旗标·与 icTpl 差异如实)
    iwCodeLoad(); // AAC004 性别码译(直达 tdil 页签时懒装·icCodeLoad 同形)
    st.tl.isNew = true; st.tl.row = Object.assign({}, tlTpl()); st.tl.snap = {};
    st.tl.q = ""; st.tl.qRows = []; st.tl.qSel = null; st.tl.open = true;
  }
  async function tlQSearch() { // 旧 form_1 qs_aac002 QS(jsp :42-45 meta configId=tdil_tc90·QuickSearchConfig
    // .xml :3010-3018 FROM TC90 WHERE aac002 LIKE or aac003 LIKE or PKG_COMMON.F_ID·popup 身份证号/姓名/
    // 单位名称 三列 verbatim)——新=检索选人区(icQSearch 先例同构·REQ-a7e07973 视图码承载: 视图含 aac006/
    // aab004/aab001 全 TL_COPY 带出列·viewdef 列源铁门在册)
    const v = (st.tl.q || "").trim(); if (!v) return;
    st.tl.qBusy = true;
    try {
      const r = await api.iquery("REQ-a7e07973764549e49c7ff812819e380d",
        { store: "v_tc90_tb90_tb93Store", aac002__rlike: v, page: "1", pageSize: "20" });
      st.tl.qRows = r.rows || [];
      if (!st.tl.qRows.length) ElMessage.warning("未检索到员工");
    } catch (e) { ElMessage.error(e.message); }
    st.tl.qBusy = false;
  }
  function tlPick() { // 旧 qsSelectAac002(:48-63) 等义: resetForm 后 setItemValue 八件(:52-59)→form_1 bind(:61)
    const r = st.tl.qSel; if (!r) return;
    st.tl.row = Object.assign({}, tlTpl());
    TL_COPY.forEach(c => { st.tl.row[c] = r[c]; }); // 8 列逐列同序 verbatim
    st.tl.isNew = true; // 带出后=resetForm 态(NEWMODIFIED 新行·旧同款: 修改态检索选人亦回新增语义=qsSelectAac002 resetForm 直译)
  }
  async function tlMod() { // 旧 qs_1→qsSelect(:80-92) 等义: resetForm→setCondition atc020=row.atc020(:84)→
    // REQ query(:85-86)→form bind(:87-88)。旧 qs_1 configId=tc02 只列已保存认定=载行恒命中; 新网格=同款
    // tc02Store 全行→选行门=新侧防御(旧 QS 无空选路径·文案=通用门族)
    const r = st.grids.tdil.sel;
    if (!r) { ElMessage.warning("请选择一条数据!"); return; }
    iwCodeLoad(); // AAC004 性别码译(修改态显示面·同上)
    st.tl.busy = true;
    try {
      const q = await api.iquery("REQ-tdil_cont-tc02Store_new-Q",
        { store: "tc02Store", atc020: r.atc020, page: "1", pageSize: "1" });
      const row = (q.rows || [])[0];
      if (!row) { st.tl.busy = false; ElMessage.warning("该工伤认定信息不存在，请刷新后重试"); return; } // 竞态防御(选行后被删·ic 同族先例)
      st.tl.isNew = false; st.tl.row = Object.assign({}, row); st.tl.snap = Object.assign({}, row);
      st.tl.q = ""; st.tl.qRows = []; st.tl.qSel = null; st.tl.open = true;
    } catch (e) { ElMessage.error(e.message); }
    st.tl.busy = false;
  }
  function tlDirty() { // 旧 doSave :94 外门 isModifiedAndValidate([form_2])=form_2 域改动判定(jsp 零 required
    // meta=校验面恒过·新增态 addRow=NEWMODIFIED 恒真; 修改态=任一绑定域变更)——新=可录五域 dirty 对拍(无修改
    // 静默 return=旧外门 false 分支 :130 如实照搬; 内门 :119 恒真死支 showMsg「数据没有修改！」:127 不搬 R287)
    return ["atc021", "atc022", "atc023", "atc024", "aae013"].some(c =>
      String(st.tl.row[c] == null ? "" : st.tl.row[c]) !== String(st.tl.snap[c] == null ? "" : st.tl.snap[c]));
  }
  async function tlSave() { // 旧 doSave(:93-132) 等义: 外门→经办六件重写→REQ Save→save→「保存成功」
    if (st.tl.isNew && !st.tl.row.aac002) { ElMessage.warning("请先检索并选择员工!"); return; } // 新增态未选人防御门(旧空人可存=孤儿 TC02 行 quirk 不搬·R287 申报·ic 同族先例)
    if (!st.tl.isNew && !tlDirty()) return; // 旧 :94 外门 false=静默 return(无文案·如实照搬)
    st.tl.busy = true;
    try {
      const u = api.store.oper || {};
      st.tl.row.aae011 = u.aae011; st.tl.row.aae017 = u.aae017; st.tl.row.aae019 = u.aae019;
      st.tl.row.aae020 = u.aae020; st.tl.row.aae022 = u.aae022; st.tl.row.aae036 = api.nowLocal(); // 经办六件 :112-117 逐列 verbatim·每次保存重写
      const payload = Object.assign({}, st.tl.row, { __state: st.tl.isNew ? "new" : "modified" });
      if (st.tl.isNew) delete payload.atc020; // 新增勿传主键(执行器协议·JPA SEQ_TC02_ATC020 发号=411 恒行①批始抬段两库在册)
      await api.interaction("REQ-tdil_cont-tc02Store-Save",
        { store: "tc02Store", rows: [payload], aae011: api.store.oper.aae011 }); // registry 单 store=显式传 tc02Store(301 恒行)
      ElMessage.success("保存成功"); // :121-123 verbatim·弹窗不关不刷新=忠实(旧 save 回调仅 alert)
      if (st.tl.isNew) { st.tl.isNew = false; st.tl.snap = Object.assign({}, st.tl.row); } // 保存后行态 NEWMODIFIED→NORMAL=旧 DataStore 提交态同构(再点保存=无修改静默)
    } catch (e) { ElMessage.error(e.message); }
    st.tl.busy = false;
  }
  function tlDel() { // 旧 doDel(:134-156) 逐门等义: NEWMODIFIED 门「无可操作数据！」(:136-138·旧=form 行新增
    // 态拦; 新承载=网格选行门同文案)→confirm「此操作不能回退，是否确认删除该条数据?」title 提示信息(:151-155
    // 半角问号 verbatim)→deleteRow+REQ-tdil_cont-tc02Store_Form-Del(:142-147)→「删除成功！」(:145)+resetForm
    // (:146); 取消支静默(:149); 无审批旗标门(TC02 无 atc104 型列·与 tdic 差异如实); 旧物理删=铁律8 候选改造
    // 清单(TC02 无逻辑删列·忠实不顺手改·申报回执)
    const r = st.grids.tdil.sel;
    if (!r) { ElMessage.warning("无可操作数据！"); return; }
    ElementPlus.ElMessageBox.confirm("此操作不能回退，是否确认删除该条数据?", "提示信息", { type: "warning" }).then(async () => {
      st.tl.busy = true;
      try {
        await api.interaction("REQ-tdil_cont-tc02Store_Form-Del",
          { store: "tc02Store", rows: [Object.assign({}, r, { __state: "deleted" })], aae011: api.store.oper.aae011 });
        ElMessage.success("删除成功！"); // :145 verbatim(全角叹号)
        st.tl.open = false; // 行已删=弹窗若开即关(resetForm 形态重置等义)
        load("tdil");
      } catch (e) { ElMessage.error(e.message); }
      st.tl.busy = false;
    }).catch(() => {}); // 取消支静默(:149)
  }

  // ═══ 单411 子波3: tdim 工伤等级鉴定写腿三键(旧 tdim_cont.jsp 四组区整页→网格选行+弹窗编辑承载形变·tl 同族) ═══
  // 旧结构: TitlePane「工伤认定」(jsp:24)+form_1「人员信息」5 域全 readonly(jsp:29-:78)+form_3「工伤认定信息」
  // 5 域全 readonly(jsp:81-:135)+form_2「工伤等级鉴定信息」可录四件(atc031/032/033/aae034·jsp:137-:175 零
  // required meta=校验面恒过)+readonly 经办三件(aae119/aae120/aae136·jsp:176-:195)+三键 btn_add_c「新增」→
  // resetForm(:50-62)/btn_save「保存」→doSave(:82-134)/jsid_del「删除」→doDel(:136-158)。
  // 净发现(旧 js 159 行全文亲读): ①qsSelectAac002(:16-48)=死函数——唯 connect 点在注释块 :6-7 内
  // (dojo.connect(qs_aac002,"onSelect",qsSelectAac002) 注释态·铁律10 负向断言=全文亲读定谳), 人员带出通路
  // 旧生产从未可达→不搬(R287·新增行人员列空=旧同款); ②doSave dup 检查块 :85-111=整段注释死(与 tdic 活
  // dup 门/tdil 无 dup=第三态·不搬); ③经办列族=aae119/aae120/aae136(鉴定经办·resetForm :53-57/qsSelect
  // :76-78/doSave :112-117 三点重写)+doSave 另写 aae111/aae117/aae122=getUserInfo 五件(:112-116)。
  function tmTpl() { // 旧 resetForm :50-62: reset+addRow 三件(:53-57 等级鉴定经办人 aae119=getUserInfo().aae019/
    // 经办机构 aae120=getUserInfo().aae020/经办日期 aae136=lemis.util.getCurrentDBTime verbatim)+form_2/3/1 bind(:58-60)
    const u = api.store.oper || {};
    return { aae119: u.aae019 || "", aae120: u.aae020 || "", aae136: api.nowLocal() };
  }
  function tmAdd() { // 旧 btn_add_c→resetForm(:50-62) 等义; 新=同模板预填+弹窗新增态(无检索选人区=旧
    // qs_aac002 死函数面如实·新增行人员列空)
    iwCodeLoad(); // AAC004 性别码译(人员信息区显示面懒装·tl 同形)
    st.tm.isNew = true; st.tm.row = Object.assign({}, tmTpl()); st.tm.snap = {}; st.tm.open = true;
  }
  async function tmMod() { // 旧 qs_1→qsSelect(:65-81) 等义: resetForm(:66)→setCondition atc020=row.atc020(:69)→
    // REQ-tdim_cont-tc02Store_new-Query(:70)→query→form_1/2/3 bind(:72-74)→经办三件重写(:76-78 载行即写=旧同款)。
    // 旧 qs_1 configId=tc02(QuickSearchConfig.xml :3019-3026 FROM TC02 WHERE aac002 LIKE or aac003 LIKE·popup
    // 身份证号/姓名/工伤认定日期三列 verbatim)只列已存行=载行恒命中; 新网格=选行门=新侧防御(同 tlMod)
    const r = st.grids.tdim.sel;
    if (!r) { ElMessage.warning("请选择一条数据!"); return; }
    iwCodeLoad(); // AAC004 性别码译(修改态显示面·同上)
    st.tm.busy = true;
    try {
      const q = await api.iquery("REQ-tdim_cont-tc02Store_new-Query",
        { store: "tc02Store_form", atc020: r.atc020, page: "1", pageSize: "1" });
      const row = (q.rows || [])[0];
      if (!row) { st.tm.busy = false; ElMessage.warning("该工伤等级鉴定信息不存在，请刷新后重试"); return; } // 竞态防御(选行后被删·ic/tl 同族先例)
      st.tm.isNew = false; st.tm.row = Object.assign({}, row);
      const u = api.store.oper || {}; // 载行即写经办三件(:76-78 逐列 verbatim·每次载行重写=旧同款)
      st.tm.row.aae119 = u.aae019 || ""; st.tm.row.aae120 = u.aae020 || ""; st.tm.row.aae136 = api.nowLocal();
      st.tm.snap = Object.assign({}, st.tm.row);
      st.tm.open = true;
    } catch (e) { ElMessage.error(e.message); }
    st.tm.busy = false;
  }
  async function tmSave() { // 旧 doSave(:82-134) 等义: 外门 isModifiedAndValidate([form_2]) :83——旧门恒过
    // (新增态 resetForm addRow 三件 :53-57/修改态 qsSelect 三件重写 :76-78 预写 form_2 域=isModified 恒真·
    // :126-129「数据没有修改！」else 支不可达死支不搬 R287)→新=无脏门直存(忠实·对照表申报); dup 检查块
    // :85-111 注释死不搬; 经办六件重写 aae111/aae117/aae119/aae120/aae122=getUserInfo+aae136=now
    // (:112-117 逐列 verbatim·每次保存重写)→REQ-tdim_cont-tc02Store-Save(:118)→「保存成功」(:120-125)
    st.tm.busy = true;
    try {
      const u = api.store.oper || {};
      st.tm.row.aae111 = u.aae011; st.tm.row.aae117 = u.aae017; st.tm.row.aae119 = u.aae019;
      st.tm.row.aae120 = u.aae020; st.tm.row.aae122 = u.aae022; st.tm.row.aae136 = api.nowLocal(); // 六件 :112-117
      const payload = Object.assign({}, st.tm.row, { __state: st.tm.isNew ? "new" : "modified" });
      if (st.tm.isNew) delete payload.atc020; // 新增勿传主键(执行器协议·SEQ_TC02_ATC020 发号=恒行①抬段两库在册)
      await api.interaction("REQ-tdim_cont-tc02Store-Save",
        { store: "tc02Store_form", rows: [payload], aae011: api.store.oper.aae011 }); // registry 单 store=显式传(301 恒行)
      ElMessage.success("保存成功"); // :120-125 verbatim·弹窗不关不刷新=忠实(旧 save 回调仅 alert)
      if (st.tm.isNew) { st.tm.isNew = false; st.tm.snap = Object.assign({}, st.tm.row); } // 行态 NEWMODIFIED→NORMAL=旧 DataStore 提交态同构
    } catch (e) { ElMessage.error(e.message); }
    st.tm.busy = false;
  }
  function tmDel() { // 旧 doDel(:136-158) 逐门等义: NEWMODIFIED 门「无可操作数据！」(:138-141 全角·旧=form 行
    // 新增态拦; 新承载=网格选行门同文案)→confirm「此操作不能回退，是否确认删除该条数据?」title 提示信息
    // (:153-157 半角问号 verbatim)→deleteRow+REQ-tdim_cont-tc02Store_Form-Del(:144-146)→「删除成功！」(:147
    // 全角)+resetForm(:148); 取消支静默; 无审批旗标门(TC02 无 atc104 型列·与 tdic 差异如实); 旧物理删=铁律8
    // 候选改造清单(TC02 无逻辑删列·忠实不顺手改·tdil 同申报)
    const r = st.grids.tdim.sel;
    if (!r) { ElMessage.warning("无可操作数据！"); return; }
    ElementPlus.ElMessageBox.confirm("此操作不能回退，是否确认删除该条数据?", "提示信息", { type: "warning" }).then(async () => {
      st.tm.busy = true;
      try {
        await api.interaction("REQ-tdim_cont-tc02Store_Form-Del",
          { store: "tc02Store_form", rows: [Object.assign({}, r, { __state: "deleted" })], aae011: api.store.oper.aae011 });
        ElMessage.success("删除成功！"); // :147 verbatim(全角叹号)
        st.tm.open = false; // 行已删=弹窗若开即关(resetForm 形态重置等义)
        load("tdim");
      } catch (e) { ElMessage.error(e.message); }
      st.tm.busy = false;
    }).catch(() => {}); // 取消支静默
  }

  function onMountedAll() {
    loadMattersCodes(); // 单468 批6: 码表拉取登记(异步·行先渲染原值注册表填后 reactive 自动翻·批1-4 同形)
    iwCodeLoad(); // 批6: AAC004 eager 装(原懒装只挂弹窗族=网格主路径 iwFmt miss 显 raw=census iw|aac004 缺翻真因·直接进 iw 页签即网格翻译)
    const q = new URLSearchParams(location.search);
    const sub = q.get("sub");
    if (sub && st.grids[sub]) st.tab = sub; // ?tab=matters&sub=na 深链接
    if (st.tab === "na") naTj(); else load(sub && st.grids[sub] ? sub : "ip"); // 深链接加载链接页签自身(否则空网格)
    nb.ym = curYm();
  }

  WB.pages.matters = {
    template: `
    <div class="page">
      <el-tabs v-model="st.tab" @tab-change="k=>{ if(k==='na') naTj(); else if(!st.grids[k].rows.length) load(k) }">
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
            <wb-dsf-tip v-if="t.key === 'ip'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="支付确认"
              note="旧 jsid_comm→doComm(tdip_cont.js:44-66): 选中门「请选择一条生育津贴信息！」(:63 全角)→DialogUtil 弹 tdip_dialog_update.jsp「生育津贴确认」dialogData{atc040}→弹窗 qsSelect 载行+预填确认人三件(aae219/220=经办人·aae236=now :22-27)→doSave(:23-46) aae214='1'+经办五件(aae211/217/219/220/222)+aae236→REQ-09cae331 update→「保存成功」(弹窗不关=旧同款)→关闭 onComplete doQuery(:60-62 等义); 打印拨付单键(jsid_print jsp:167)=打印族挂账不在本批; atc043 工资是否发放 codelist=lemis_codelist_aaa401 同款 /wb/codes AAA401">
              <el-button size="small" type="primary" @click="ipCommOpen()">支付确认</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'tdiu'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="审批"
              note="旧 btn_leader→doLeader(tdiu_cont.js:25-45): 选中门==1「请选择一条审核信息！」(:44 全角)→atc106←查询区 jsid_atc106+atc105='2'+经办六件(aae211/217/219/220/222+aae236 :31-39)→REQ-83ee8bc9 update(:40)→「保存成功」(:42-43·旧无 doQuery); 新=弹窗承载 atc106 录入(行值预填=承载形变申报)+保存后刷新(等义收尾申报)">
              <el-button size="small" type="primary" @click="tdiuLeader()">审批</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'tdiu'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="批量审批"
              note="旧 btn_confirm→doPass(tdiu_cont.js:47-71): 门>0「请至少选择一条数据!」(:71 半角 verbatim)→循环 atc105='2'+经办六件(:52-64)→REQ-83ee8bc9(:66)→「保存成功」; 两有意差异候认: ①旧 getRow(i) 写 RowSet 前 N 行与勾选集脱钩=旧缺陷面→新按勾选集提交; ②旧 page_init :8 btn_confirm.setVisible(false) 运行态隐藏→新可见可用; 旧无 doQuery→新补刷新=等义收尾">
              <el-button size="small" type="warning" :loading="st.ud.bbusy" @click="tdiuPass()">批量审批</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'tdic'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="新增"
              note="旧 btn_add「新增」→resetForm(tdic_cont.js:34-47): tc10Store reset+addRow 四件(经办人 aae019/机构 aae020=登录者·经办日期 aae036=getCurrentDBTime·atc104='1' 未审批)+form_2/form_1 重 bind+jsid_aac002.clearStateNoEvent; 新=同模板预填+弹窗新增态+检索选人区(旧 jsid_aac002 QS configId=v_tc90_tb90_tb93_1 主路径同构·iwAdd 先例·承载形变申报)">
              <el-button size="small" type="primary" @click="icAdd()">新增</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'tdic'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="修改"
              note="旧面无此键=qs_1 QuickSearch(configId=tc10 查已申报人)选人载行路径承载改铸: qsSelect(tdic_cont.js:10-22) resetForm→v_tc90 query atc900=X→tc10Store query aac001=X(同 REQ-a7e07973 双 store); 新=网格选行→aac001 载 TC10 行弹窗编辑(未申报人防御门「该人暂无退休申报记录」=补强差异申报·旧 qs_1 只列已申报人恒命中); 旧 btn_save「审批」=保存键移弹窗内(label verbatim)">
              <el-button size="small" type="warning" :loading="st.ic.busy" @click="icMod()">修改</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'tdic'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="删除"
              note="旧 btn_del→doDel(tdic_cont.js:70-97): NEWMODIFIED 门「无可操作数据！」(:71-74 全角)→atc104='2' 门「该信息审批通过，无法删除！」(:75-80)→confirm「此操作不能回退，是否确认删除该条数据?」title 提示信息(:92-96 半角问号 verbatim)→deleteRow+REQ-1f5d7e32 save→「删除成功！」(:86)+resetForm(:87); 新承载=网格选行→aac001 载行同门链(旧=form 行态门·形变申报); 旧物理删=铁律8 候选改造清单(TC10 无逻辑删列·忠实不顺手改)">
              <el-button size="small" type="danger" :loading="st.ic.busy" @click="icDel()">删除</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'tdil'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="新增"
              note="旧 btn_add_c「新增」→resetForm(tdil_cont.js:66-77): tc02Store reset+addRow 三件(经办人 aae019/机构 aae020=getUserInfo·经办日期 aae036=lemis.util.getCurrentDBTime·:69-73 verbatim)+form_2/form_1 重 bind(:74-75)+qs_aac002.clearStateNoEvent(:76); 新=同模板预填+弹窗新增态+检索选人区(旧 form_1 qs_aac002 QS configId=tdil_tc90 主路径同构·icAdd 先例·承载形变申报)">
              <el-button size="small" type="primary" @click="tlAdd()">新增</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'tdil'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="修改"
              note="旧面无此键=qs_1 QuickSearch(jsp:26 configId=tc02 查已保存认定)选人载行路径承载改铸: qsSelect(tdil_cont.js:80-92) resetForm→setCondition atc020=row.atc020(:84)→REQ-tdil_cont-tc02Store_new-Q query(:85-86)→form_1/form_2 bind(:87-88); 新=网格选行→atc020 载 TC02 行弹窗编辑(选行门=新侧防御·旧 QS 无空选路径); 旧 btn_save「保存」=保存键移弹窗内(label verbatim)">
              <el-button size="small" type="warning" :loading="st.tl.busy" @click="tlMod()">修改</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'tdil'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="删除"
              note="旧 jsid_del「删除」→doDel(tdil_cont.js:134-156): NEWMODIFIED 门「无可操作数据！」(:136-138 全角)→confirm「此操作不能回退，是否确认删除该条数据?」title 提示信息(:151-155 半角问号 verbatim)→deleteRow+REQ-tdil_cont-tc02Store_Form-Del(:142-147)→「删除成功！」(:145)+resetForm(:146); 新承载=网格选行同门链(旧=form 行态门·形变申报); 无审批旗标门(TC02 无 atc104 型列·与 tdic 差异如实); 旧物理删=铁律8 候选改造清单(TC02 无逻辑删列·忠实不顺手改)">
              <el-button size="small" type="danger" :loading="st.tl.busy" @click="tlDel()">删除</el-button>
            </wb-dsf-tip>
            <!-- 单435(2026-12-16 用户直令「新增按钮暂时设成灰色不可点击，暂时不修复」)新增键禁灰:
                 新增腿旧侧即坏面(430 净发现: tdim_cont.jsp 全文无 atc900/aac001 表单域+唯一写入者=死函数
                 +备份库 TC02.ATC900 nullable=N→旧新增保存 ORA-01400 必败; 新侧 430 交付=忠实镜像同败)
                 用户裁暂时不修复→遮蔽防误触; 修改/删除两键不动(操作既有行=活腿)·弹窗入口经修改键照常;
                 可逆=删除本 disabled 属性即回 430 交付形 -->
            <wb-dsf-tip v-if="t.key === 'tdim'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="新增"
              note="旧 btn_add_c「新增」→resetForm(tdim_cont.js:50-62): tc02Store_form reset+addRow 三件(等级鉴定经办人 aae119/经办机构 aae120=getUserInfo·经办日期 aae136=lemis.util.getCurrentDBTime·:53-57 verbatim)+form_2/3/1 重 bind(:58-60); 新=同模板预填+弹窗新增态·无检索选人区(旧 form_1 qs_aac002 死函数面如实——qsSelectAac002 唯 connect 点在注释块 :6-7 内·生产从未可达=R287 不搬·新增行人员列空); 单435(2026-12-16 用户直令)禁灰: 新增腿旧侧即坏面(430 净发现·atc900 NOT NULL×死函数双死互洽→旧新增保存必败)·暂时不修复遮蔽防误触·修改/删除不动·可逆">
              <el-button size="small" type="primary" disabled @click="tmAdd()">新增</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'tdim'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="修改"
              note="旧面无此键=qs_1 QuickSearch(jsp:26 configId=tc02 查已存工伤认定·QuickSearchConfig.xml :3019-3026 FROM TC02 aac002 LIKE or aac003 LIKE)载行路径承载改铸: qsSelect(tdim_cont.js:65-81) resetForm→setCondition atc020(:69)→REQ-tdim_cont-tc02Store_new-Query(:70)→form_1/2/3 bind(:72-74)→经办三件重写(:76-78); 新=网格选行→atc020 载 TC02 行弹窗编辑(选行门=新侧防御·旧 QS 无空选路径); 旧 btn_save「保存」=保存键移弹窗内(label verbatim jsp:202)">
              <el-button size="small" type="warning" :loading="st.tm.busy" @click="tmMod()">修改</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'tdim'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="删除"
              note="旧 jsid_del「删除」→doDel(tdim_cont.js:136-158): NEWMODIFIED 门「无可操作数据！」(:138-141 全角)→confirm「此操作不能回退，是否确认删除该条数据?」title 提示信息(:153-157 半角问号 verbatim)→deleteRow+REQ-tdim_cont-tc02Store_Form-Del(:144-146)→「删除成功！」(:147)+resetForm(:148); 新承载=网格选行同门链(旧=form 行态门·形变申报); 无审批旗标门(TC02 无 atc104 型列·与 tdic 差异如实); 旧物理删=铁律8 候选改造清单(TC02 无逻辑删列·忠实不顺手改)">
              <el-button size="small" type="danger" :loading="st.tm.busy" @click="tmDel()">删除</el-button>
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
          </el-form>
          <el-table :data="st.grids[t.key].rows" size="small" border :height="tH(220)" style="margin-top:4px"
            highlight-current-row @current-change="r => onGridSel(t.key, r)"
            @row-dblclick="(row) => onDbl(t.key, row)"
            @selection-change="rows => onGridSelAll(t.key, rows)">
            <el-table-column v-if="t.key === 'bl' || t.key === 'tdiu'" type="selection" width="42"/>
            <el-table-column v-for="c in st.grids[t.key].show" :key="c" :prop="c.endsWith('__ts') ? c.slice(0, -4) : c" min-width="110" show-overflow-tooltip :formatter="c.endsWith('__ts') ? fmtDT : fmtCol" :class-name="t.key">
              <!-- 单468 批6: fmtCol=页内本地收割器(MATTERS_CODEFMT 6 键·iw/tdil/tdim 函数内分流
                   既有转译器·tdir|aac004 新裁⑤接线 hit 1/1=100%)·:class-name=t.key 携面键(批4
                   query.js 同形)。原三元 t.key==='iw'?iwFmt:((tdil||tdim)?mmFmt:undefined) 收编
                   入函数内 dispatch=行为零变·模板字面量 :formatter="fmtCol" 保持(scan401 三件齐
                   晋升门)。 -->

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
          <!-- ═══ 单409 子波1 O: 生育津贴支付确认弹窗(旧 tdip_dialog_update.jsp 550×1200·字段序/labels verbatim) ═══ -->
          <el-dialog v-if="t.key === 'ip'" v-model="st.ipd.open" title="生育津贴确认" width="640px" top="6vh"
            destroy-on-close @closed="ipCommClosed">
            <el-form label-width="210px" size="small" @submit.prevent>
              <el-form-item v-for="c in IPD_RO" :key="c" :label="IPD_ZH[c] + '(' + c + ')'">
                <el-input :model-value="ipdShow(c)" disabled/>
              </el-form-item>
              <el-form-item ><template #label><span title="atc90c">合同开始日期</span></template>
                <el-date-picker v-model="st.ipd.form.atc90c" type="date" value-format="YYYY-MM-DD" style="width:200px"/>
              </el-form-item>
              <el-form-item ><template #label><span title="atc90d">合同终止日期</span></template>
                <el-date-picker v-model="st.ipd.form.atc90d" type="date" value-format="YYYY-MM-DD" style="width:200px"/>
              </el-form-item>
              <el-form-item ><template #label><span title="atc043">工资是否发放</span></template>
                <el-select v-model="st.ipd.form.atc043" clearable style="width:200px">
                  <el-option v-for="o in st.ipd.o43" :key="o.v" :value="o.v" :label="o.v + '-' + o.zh"/>
                </el-select>
              </el-form-item>
              <el-form-item ><template #label><span title="atc042_dw">拨付单位生育补助金</span></template><el-input v-model="st.ipd.form.atc042_dw"/></el-form-item>
              <el-form-item ><template #label><span title="atc042_gr">拨付个人生育补助金</span></template><el-input v-model="st.ipd.form.atc042_gr"/></el-form-item>
            </el-form>
            <div style="display:flex;gap:8px">
              <wb-dsf-tip menu="人才派遣管理(查询与事项)" :page="t.page" area="生育津贴确认弹窗" btn="确认"
                note="旧 btn_save→doSave(tdip_dialog_update.js:23-46): isModifiedAndValidate 无修改「数据没有修改！」(:41 全角)→aae214='1'(:25)+经办五件(aae211/217/219/220/222 :26-31)+aae236→REQ-09cae331(:33)→「保存成功」(:37 无标点·弹窗不关=旧同款); 关闭弹窗触发父 doQuery(:60-62 onComplete 等义); 打印拨付单=打印族挂账不在本批">
                <el-button type="primary" size="small" :loading="st.ipd.busy" @click="ipCommSave">确认</el-button>
              </wb-dsf-tip>
              <el-button size="small" disabled title="打印族挂账不在本批(旧 jsid_print jsp:167)">打印拨付单</el-button>
              <el-button size="small" @click="st.ipd.open = false">关闭</el-button>
            </div>
          </el-dialog>
          <!-- ═══ 单409 子波1 P: 退休待遇审批弹窗(旧 doLeader 查询区 jsid_atc106 承载改铸) ═══ -->
          <el-dialog v-if="t.key === 'tdiu'" v-model="st.ud.open" title="退休待遇审批" width="560px" destroy-on-close>
            <div class="kv">审批额度(atc106)按行预填(旧取查询区 jsid_atc106=承载形变申报), 保存写 atc105='2'+经办六件</div>
            <el-form label-width="180px" size="small" @submit.prevent>
              <el-form-item ><template #label><span title="aac003">姓名</span></template><el-input :model-value="boV(st.ud.row, 'aac003')" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aac002">公民身份号码</span></template><el-input :model-value="boV(st.ud.row, 'aac002')" disabled/></el-form-item>
              <el-form-item ><template #label><span title="atc102">申请退休年月</span></template><el-input :model-value="boV(st.ud.row, 'atc102')" disabled/></el-form-item>
              <el-form-item ><template #label><span title="atc105">审批标志</span></template><el-input model-value="1(未审核) → 2(审批)" disabled/></el-form-item>
              <el-form-item ><template #label><span title="atc106">审批额度</span></template><el-input v-model="st.ud.atc106"/></el-form-item>
            </el-form>
            <div style="display:flex;gap:8px">
              <wb-dsf-tip menu="人才派遣管理(查询与事项)" :page="t.page" area="退休待遇审批弹窗" btn="保存"
                note="旧 doLeader(tdiu_cont.js:28-43): atc106+atc105='2'+经办六件(aae211/217/219/220/222+aae236 :31-39)→REQ-83ee8bc9 update(:40)→「保存成功」(:42-43); 旧无 doQuery→新保存后关弹窗刷新(等义收尾申报)">
                <el-button type="primary" size="small" :loading="st.ud.busy" @click="tdiuLeaderSave">保存</el-button>
              </wb-dsf-tip>
              <el-button size="small" @click="st.ud.open = false">关闭</el-button>
            </div>
          </el-dialog>
          <!-- ═══ 单411 子波1: 退休申报弹窗(旧 tdic_cont.jsp form_1「人员信息」+form_2「退休信息」整页承载改铸;
               域 label/desc verbatim jsp :46-:176·布局 6 列 formtable→纵向 el-form 承载形变申报) ═══ -->
          <el-dialog v-if="t.key === 'tdic'" v-model="st.ic.open" title="退休申报" width="720px" top="6vh" destroy-on-close>
            <el-form v-if="st.ic.isNew" inline size="small" @submit.prevent>
              <el-form-item label="检索员工(身份证前缀)">
                <el-input v-model="st.ic.q" placeholder="输入公民身份号码或姓名查询已审批的信息" style="width:220px" @keyup.enter="icQSearch"/>
              </el-form-item>
              <wb-dsf-tip menu="人才派遣管理(查询与事项)" :page="t.page" area="退休申报弹窗" btn="检索"
                note="旧 jsid_aac002 QuickSearch(jsp :46-:47 renderType=aac002 meta configId=v_tc90_tb90_tb93_1·popup 高200宽500 三列 身份证号 aac002/姓名 aac003/单位名称 aab004 verbatim·defaultText 同款)→qsSelectAac002(tdic_cont.js:23-33); 新=检索选人区(iwQSearch 先例同构·aac002 前缀)">
                <el-button type="primary" size="small" :loading="st.ic.qBusy" @click="icQSearch">检索</el-button>
              </wb-dsf-tip>
              <el-button size="small" :disabled="!st.ic.qSel" @click="icPick">带入该员工</el-button>
            </el-form>
            <el-table v-if="st.ic.isNew" :data="st.ic.qRows" size="small" border height="160"
              highlight-current-row @current-change="r => st.ic.qSel = r" style="margin-bottom:8px">
              <el-table-column prop="aac002" label="身份证号" min-width="150"/>
              <el-table-column prop="aac003" label="姓名" min-width="100"/>
              <el-table-column prop="aab004" label="单位名称" min-width="200" show-overflow-tooltip/>
            </el-table>
            <div class="kv" style="font-weight:600;margin:2px 0 6px">人员信息</div>
            <el-form label-width="200px" size="small" @submit.prevent>
              <el-form-item ><template #label><span title="aac002">公民身份号码</span></template><el-input :model-value="st.ic.row.aac002 == null ? '' : String(st.ic.row.aac002)" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aac003">姓名</span></template><el-input :model-value="boV(st.ic.view, 'aac003')" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aac004">性别</span></template>
                <el-input :model-value="iwZhCode(st.ic.view.aac004)" disabled/>
              </el-form-item>
              <el-form-item ><template #label><span title="bab305">户口所在地</span></template><el-input :model-value="boV(st.ic.view, 'bab305')" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aab004">单位名称</span></template><el-input :model-value="boV(st.ic.view, 'aab004')" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aae005">联系电话</span></template><el-input :model-value="boV(st.ic.view, 'aae005')" disabled/></el-form-item>
              <el-form-item ><template #label><span title="atb931">结算单元名称</span></template><el-input :model-value="boV(st.ic.view, 'atb931')" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aac007">参加工作时间</span></template><el-input :model-value="boV(st.ic.view, 'aac007')" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aaa031">险金户头名称</span></template><el-input :model-value="boV(st.ic.view, 'aaa031')" disabled/></el-form-item>
            </el-form>
            <div class="kv" style="font-weight:600;margin:6px 0 6px">退休信息</div>
            <el-form label-width="200px" size="small" @submit.prevent>
              <el-form-item ><template #label><span title="atc101">是否社保本单位退休</span></template>
                <el-select v-model="st.ic.row.atc101" clearable style="width:200px">
                  <el-option v-for="o in st.ic.o101" :key="o.v" :value="o.v" :label="o.v + '-' + o.zh"/>
                </el-select>
              </el-form-item>
              <el-form-item ><template #label><span title="atc102">申请退休年月</span></template><el-input v-model="st.ic.row.atc102" placeholder="yyyyMM" style="width:200px"/></el-form-item>
              <el-form-item ><template #label><span title="atc104">审批退休标识</span></template>
                <el-select v-model="st.ic.row.atc104" disabled style="width:200px">
                  <el-option v-for="o in st.ic.o104" :key="o.v" :value="o.v" :label="o.v + '-' + o.zh"/>
                </el-select>
              </el-form-item>
              <el-form-item ><template #label><span title="atc107">是否医保本单位退休</span></template>
                <el-select v-model="st.ic.row.atc107" clearable style="width:200px">
                  <el-option v-for="o in st.ic.o107" :key="o.v" :value="o.v" :label="o.v + '-' + o.zh"/>
                </el-select>
              </el-form-item>
              <el-form-item ><template #label><span title="aae013">备注</span></template><el-input v-model="st.ic.row.aae013"/></el-form-item>
              <el-form-item ><template #label><span title="aae036">经办日期</span></template><el-input :model-value="api.fmtDT(st.ic.row.aae036)" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aae019">经办人</span></template><el-input :model-value="st.ic.row.aae019 == null ? '' : String(st.ic.row.aae019)" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aae020">经办机构</span></template><el-input :model-value="st.ic.row.aae020 == null ? '' : String(st.ic.row.aae020)" disabled/></el-form-item>
            </el-form>
            <div style="display:flex;gap:8px">
              <wb-dsf-tip menu="人才派遣管理(查询与事项)" :page="t.page" area="退休申报弹窗" btn="审批"
                note="旧 btn_save「审批」→doSave(tdic_cont.js:48-69): isModifiedAndValidate([form_2]) 无修改静默(jsp 零 required meta)→dup 门 getCountByHql(count TC10 by aac002)>0「该人已申报过退休，无法再次申报！」(:50-54 verbatim·无自我排除=修改态亦拦=审批键实义首次申报专用·候认①)→atc104='2' 门「该信息审批通过，无法修改！」(:55-60·dup 门恒先拦=死门如实保留)→REQ-1f5d7e32 save(:61-62)→「保存成功」(:63-65 verbatim·弹窗不关不刷新=忠实); 新增支 TC10.atc100=SEQ 发号(411 发号器 delta 断言化腿)">
                <el-button type="primary" size="small" :loading="st.ic.busy" @click="icSave">审批</el-button>
              </wb-dsf-tip>
              <el-button size="small" @click="st.ic.open = false">关闭</el-button>
            </div>
          </el-dialog>
          <!-- ═══ 单411 子波2: 工伤认定弹窗(旧 tdil_cont.jsp form_1「人员信息」+form_2「工伤认定项目信息」
               整页承载改铸; 域 label/desc verbatim jsp :42-:161·布局 6 列 formtable→纵向 el-form 承载形变申报;
               aae013 二现=form_1 :74-77 与 form_2 :138-141 同列双绑·同 v-model 同构) ═══ -->
          <el-dialog v-if="t.key === 'tdil'" v-model="st.tl.open" title="工伤认定" width="720px" top="6vh" destroy-on-close>
            <el-form v-if="st.tl.isNew" inline size="small" @submit.prevent>
              <el-form-item label="检索员工(身份证前缀)">
                <el-input v-model="st.tl.q" placeholder="输入身份证号或姓名查询" style="width:220px" @keyup.enter="tlQSearch"/>
              </el-form-item>
              <wb-dsf-tip menu="人才派遣管理(查询与事项)" :page="t.page" area="工伤认定弹窗" btn="检索"
                note="旧 form_1 qs_aac002 QuickSearch(jsp :42 renderType=aac002 desc 公民身份号码·meta configId=tdil_tc90·QuickSearchConfig.xml :3010-3018 FROM TC90 WHERE aac002 LIKE or aac003 LIKE or PKG_COMMON.F_ID·popup 三列 verbatim)→qsSelectAac002(tdil_cont.js:48-63); 新=检索选人区(icQSearch 先例同构·REQ-a7e07973 视图码承载·视图含 TL_COPY 全带出列)">
                <el-button type="primary" size="small" :loading="st.tl.qBusy" @click="tlQSearch">检索</el-button>
              </wb-dsf-tip>
              <el-button size="small" :disabled="!st.tl.qSel" @click="tlPick">带入该员工</el-button>
            </el-form>
            <el-table v-if="st.tl.isNew" :data="st.tl.qRows" size="small" border height="160"
              highlight-current-row @current-change="r => st.tl.qSel = r" style="margin-bottom:8px">
              <el-table-column prop="aac002" label="身份证号" min-width="150"/>
              <el-table-column prop="aac003" label="姓名" min-width="100"/>
              <el-table-column prop="aab004" label="单位名称" min-width="200" show-overflow-tooltip/>
            </el-table>
            <div class="kv" style="font-weight:600;margin:2px 0 6px">人员信息</div>
            <el-form label-width="200px" size="small" @submit.prevent>
              <el-form-item ><template #label><span title="aac002">公民身份号码</span></template><el-input :model-value="st.tl.row.aac002 == null ? '' : String(st.tl.row.aac002)" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aac003">姓名</span></template><el-input :model-value="st.tl.row.aac003 == null ? '' : String(st.tl.row.aac003)" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aac004">性别</span></template><el-input :model-value="iwZhCode(st.tl.row.aac004)" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aac006">出生日期</span></template><el-input :model-value="boDate(st.tl.row, 'aac006')" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aab004">单位名称</span></template><el-input :model-value="boV(st.tl.row, 'aab004')" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aae013">认定说明</span></template><el-input v-model="st.tl.row.aae013"/></el-form-item>
            </el-form>
            <div class="kv" style="font-weight:600;margin:6px 0 6px">工伤认定项目信息</div>
            <el-form label-width="200px" size="small" @submit.prevent>
              <el-form-item ><template #label><span title="atc021">工伤初发日期</span></template>
                <el-date-picker v-model="st.tl.row.atc021" type="date" value-format="YYYY-MM-DD" style="width:200px"/>
              </el-form-item>
              <el-form-item ><template #label><span title="atc022">工伤认定日期</span></template>
                <el-date-picker v-model="st.tl.row.atc022" type="date" value-format="YYYY-MM-DD" style="width:200px"/>
              </el-form-item>
              <el-form-item ><template #label><span title="atc023">工伤报销日期</span></template>
                <el-date-picker v-model="st.tl.row.atc023" type="date" value-format="YYYY-MM-DD" style="width:200px"/>
              </el-form-item>
              <el-form-item ><template #label><span title="atc024">工伤报销金额</span></template><el-input v-model="st.tl.row.atc024" style="width:200px"/></el-form-item>
              <el-form-item ><template #label><span title="aae013">认定说明·项目区二现</span></template><el-input v-model="st.tl.row.aae013"/></el-form-item>
              <el-form-item ><template #label><span title="aae036">经办日期</span></template><el-input :model-value="api.fmtDT(st.tl.row.aae036)" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aae019">经办人</span></template><el-input :model-value="st.tl.row.aae019 == null ? '' : String(st.tl.row.aae019)" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aae020">经办机构</span></template><el-input :model-value="st.tl.row.aae020 == null ? '' : String(st.tl.row.aae020)" disabled/></el-form-item>
            </el-form>
            <div style="display:flex;gap:8px">
              <wb-dsf-tip menu="人才派遣管理(查询与事项)" :page="t.page" area="工伤认定弹窗" btn="保存"
                note="旧 btn_save「保存」→doSave(tdil_cont.js:93-132): isModifiedAndValidate([form_2]) 外门 无修改静默(:94/:130·jsp 零 required meta)→经办六件重写 aae011/aae017/aae019/aae020/aae022=getUserInfo+aae036=getCurrentDBTime(:112-117 verbatim·每次保存重写)→REQ-tdil_cont-tc02Store-Save(:118)→「保存成功」(:121-123 verbatim·弹窗不关不刷新=忠实); 内门 :119 恒真死支 showMsg「数据没有修改！」(:127) 不搬 R287; 新增支 TC02.atc020=SEQ 发号(SEQ_TC02_ATC020 批始抬段=411 恒行①·seq_offset.sql 在册)">
                <el-button type="primary" size="small" :loading="st.tl.busy" @click="tlSave">保存</el-button>
              </wb-dsf-tip>
              <el-button size="small" @click="st.tl.open = false">关闭</el-button>
            </div>
          </el-dialog>
          <!-- ═══ 单411 子波3: 工伤等级鉴定弹窗(旧 tdim_cont.jsp 四组区整页承载改铸; 域 label/desc verbatim
               jsp :42-:193·布局 formtable→纵向 el-form 承载形变申报; form_1「人员信息」5 域+form_3「工伤认定
               信息」5 域全 readonly=jsp meta readonly:'true' 逐件 verbatim·仅 form_2「工伤等级鉴定信息」
               可录四件可编辑+readonly 经办三件) ═══ -->
          <el-dialog v-if="t.key === 'tdim'" v-model="st.tm.open" title="工伤等级鉴定" width="720px" top="6vh" destroy-on-close>
            <div class="kv" style="font-weight:600;margin:2px 0 6px">人员信息</div>
            <el-form label-width="200px" size="small" @submit.prevent>
              <el-form-item ><template #label><span title="aac002">公民身份号码</span></template><el-input :model-value="st.tm.row.aac002 == null ? '' : String(st.tm.row.aac002)" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aac003">姓名</span></template><el-input :model-value="st.tm.row.aac003 == null ? '' : String(st.tm.row.aac003)" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aac004">性别</span></template><el-input :model-value="iwZhCode(st.tm.row.aac004)" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aac006">出生日期</span></template><el-input :model-value="boDate(st.tm.row, 'aac006')" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aab004">单位名称</span></template><el-input :model-value="boV(st.tm.row, 'aab004')" disabled/></el-form-item>
            </el-form>
            <div class="kv" style="font-weight:600;margin:6px 0 6px">工伤认定信息</div>
            <el-form label-width="200px" size="small" @submit.prevent>
              <el-form-item ><template #label><span title="atc021">工伤初发日期</span></template><el-input :model-value="boDate(st.tm.row, 'atc021')" disabled/></el-form-item>
              <el-form-item ><template #label><span title="atc022">工伤认定日期</span></template><el-input :model-value="boDate(st.tm.row, 'atc022')" disabled/></el-form-item>
              <el-form-item ><template #label><span title="atc023">工伤报销日期</span></template><el-input :model-value="boDate(st.tm.row, 'atc023')" disabled/></el-form-item>
              <el-form-item ><template #label><span title="atc024">工伤报销金额</span></template><el-input :model-value="st.tm.row.atc024 == null ? '' : String(st.tm.row.atc024)" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aae013">认定说明</span></template><el-input :model-value="st.tm.row.aae013 == null ? '' : String(st.tm.row.aae013)" disabled/></el-form-item>
            </el-form>
            <div class="kv" style="font-weight:600;margin:6px 0 6px">工伤等级鉴定信息</div>
            <el-form label-width="200px" size="small" @submit.prevent>
              <el-form-item ><template #label><span title="atc031">劳动鉴定申报日期</span></template>
                <el-date-picker v-model="st.tm.row.atc031" type="date" value-format="YYYY-MM-DD" style="width:200px"/>
              </el-form-item>
              <el-form-item ><template #label><span title="atc032">伤残等级鉴定级别</span></template><el-input v-model="st.tm.row.atc032" style="width:200px"/></el-form-item>
              <el-form-item ><template #label><span title="atc033">一次性伤残补助金</span></template><el-input v-model="st.tm.row.atc033" style="width:200px"/></el-form-item>
              <el-form-item ><template #label><span title="aae034">鉴定说明</span></template><el-input v-model="st.tm.row.aae034" style="width:360px"/></el-form-item>
              <el-form-item ><template #label><span title="aae119">等级鉴定经办人</span></template><el-input :model-value="st.tm.row.aae119 == null ? '' : String(st.tm.row.aae119)" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aae120">等级鉴定经办机构</span></template><el-input :model-value="st.tm.row.aae120 == null ? '' : String(st.tm.row.aae120)" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aae136">等级鉴定经办日期</span></template><el-input :model-value="api.fmtDT(st.tm.row.aae136)" disabled/></el-form-item>
            </el-form>
            <div style="display:flex;gap:8px">
              <wb-dsf-tip menu="人才派遣管理(查询与事项)" :page="t.page" area="工伤等级鉴定弹窗" btn="保存"
                note="旧 btn_save「保存」→doSave(tdim_cont.js:82-134): 外门 isModifiedAndValidate([form_2]) :83 恒过(新增态 resetForm addRow 三件 :53-57/修改态 qsSelect 三件重写 :76-78 预写 form_2 域=isModified 恒真·:126-129「数据没有修改！」else 支不可达死支不搬 R287)→dup 检查块 :85-111 整段注释死不搬(与 tdic 活 dup 门/tdil 无 dup=第三态如实)→经办六件重写 aae111/aae117/aae119/aae120/aae122=getUserInfo+aae136=getCurrentDBTime(:112-117 verbatim·每次保存重写)→REQ-tdim_cont-tc02Store-Save(:118)→「保存成功」(:120-125 verbatim·弹窗不关不刷新=忠实); 新增支 TC02.atc020=SEQ 发号(SEQ_TC02_ATC020 批始抬段=411 恒行①·seq_offset.sql 在册)">
                <el-button type="primary" size="small" :loading="st.tm.busy" @click="tmSave">保存</el-button>
              </wb-dsf-tip>
              <el-button size="small" @click="st.tm.open = false">关闭</el-button>
            </div>
          </el-dialog>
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
        </el-tab-pane>
      </el-tabs>
    </div>
    `,
    setup() {
      onMounted(onMountedAll);
      onUnmounted(WB.layoutKit.hook(relayout397)); // 单397 模式切换即时重算已载网格列
      return { st, TABS, gridTabs: TABS.filter(t => !t.form), zh: WB.zh, EXPORT_EMPTY, IW_EDIT, IW_FIELDS, IW_MONEY, IW_ZH, NA_CODE_OF, NA_DLGS, NA_DLG_COLS, NA_STATS, NA_TC90_COLS, NB_DLGS, NB_DLG_COLS, NB_STATS, OPS, advAdd, advClear, advCount, advDel, blZh, boDate, boV, buildQ, clearF, condExport, condImportFile, condPick, curYm, defCols, expClient, fmtCol, fmtDT, icAdd, icDel, icMod, icPick, icQSearch, icSave, tlAdd, tlDel, tlMod, tlPick, tlQSearch, tlSave, tmAdd, tmDel, mmFmt, tmMod, tmSave, expCols, expServer, ipCommClosed, ipCommOpen, ipCommSave, ipdShow, IPD_RO, IPD_ZH, iwAdd, iwClosed, iwCodeLoad, iwCodes, iwDel, iwDirty, iwFmt, iwFp, iwMod, iwNum, iwPick, iwQSearch, iwSave, iwShow, iwSum, iwTpl, iwZhCode, load, loadUnits, lxOpts, na, naCell, naOpenDlg, naQuery, naTj, nb, nbOpenDlg, nbQuery, nbReset, nbTj, onDbl, onGridSel, onGridSelAll, onMountedAll, onSave, pickAll, pickDef, saveCols, tdiuLeader, tdiuLeaderSave, tdiuPass, api };
    },
  };
})();
