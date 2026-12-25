/* 单位与个人档案页(单388 菜单重组·旧树 a 组②「单位基本信息管理」azaa/azab/azad +
   a 组③「个人基本信息管理」azba[自 query.js 机械切入]): 三源切片 approval.js(az 族)+
   query.js(azba 块+azba 面+lxOpts), 处理器/模板 verbatim 零改写(work/ddcp_menu/split388.py)。
   388 用户直令(2026-12-14): azaa 页签整体隐藏(v-if 上移到 el-tab-pane)——有意差异·用户直令,
   取代 I065-azaa.md §⑫「页壳可见」锚(§⑬ 追记); 复活=st.az.azaaOn 改 true 一处。
   深链接 ?tab=unitfile&sub=azab|azad|azba(azaa 走门关)。 */
(() => {
  const { ref, reactive, onMounted } = Vue;
  const { api } = WB;
  function iquery(code, params) { return api.iquery(code, params); } // 单389 形变⑧: api.js IIFE 私有 iquery, 切片未随迁别名——注入(report/salary 同款)
  const { ElMessage, ElMessageBox } = ElementPlus;

  const st = reactive({
    tab: "azab",
    grids: {}, // key -> {rows, busy, sel, form, isNew}
    az: { q: { aab004: "" }, rows: [], busy: false, sel: null, form: {}, ts: false, // ts=单475 批2 可选时刻列开关(会话级·固定栅无面板)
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
          // 单413(2026-12-16): 用户 2026-12-15「ok」直令复活——本行 false→true 一处·页签+
          // 仿旧菜单叶双层同启(391 WB.azaaState 镜像联动)·388 直令(2026-12-14 隐藏)被取代
          // (证据链=388 commit 61a94d8+391 回执对照表「复活则本叶同步可点」+105 归档「复活即可点」)
          azaaOn: true,
          // c.src(单455 批A1): 联系人弹窗来源分流域 azaa|azab——旧 azab doContact(azab_cont.js
          // :43-70)复用 azaa_dialog_contact 同弹窗=新侧同构共用 st.az.c 状态
          c: { rows: [], sel: null, form: {}, open: false, src: "" } },
    azab: { q: { aab004: "" }, rows: [], busy: false, sel: null, form: {}, ts: false }, // ts=单475 批2 同上
    // 单455 批A1: azad 查询条件 16 键全量(旧 azad_cont.jsp :42-:145 域序; aab004__like 在页
    // 保持·like 三键走 __like 后缀·码表 7 键 eq·地区 eq·日期区间 _b/_e 走 __f{i} 区间组
    // ·aaa030/bae011 QS 承载 plain eq)
    azad: { q: { aab004__like: "", aab00a__like: "", aab998__like: "", aab301: "", aab003__like: "",
                 aab020: "", aab048: "", aab054: "", aab022: "", aab021: "", aab00e: "",
                 aae036_b: "", aae036_e: "", aaa030: "", aab019: "", bae011: "" },
            rows: [], busy: false,
            tab: "1", sel: null, ab06: [], ab07: [], det: { open: false, row: {} } },
    // 单433 子波1 复活叶 azbc(个人基本信息查询·旧 az/b/c): 13 条件(基础 9+高级区间 4
    // aac006/aae036 各 ge/le=旧 sqlopera '>='+ '<+' 含当日→le 直等承载=411 atc90e 先例族)
    // ·advOpen=旧 doAdvanced hideTableRows([3,4,5]) 收展 flag(旧 init doAdvanced 自调用=
    // 默认收起同态)·tab1 结果列表/tab2 变更记录(旧 jsp :171/:237 title verbatim)
    azbc: { q: { aac002: "", aac003: "", aac004: "", aac009: "", aab301: "", aac011: "", aae00b: "",
                 aac013: "", aae00p: "", aac006_b: "", aac006_e: "", aae036_b: "", aae036_e: "" },
            advOpen: false, rows: [], busy: false, page: 1, pageSize: 10, total: 0,
            sel: null, tab: "1", ac06: [], det: { open: false, row: {} } },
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
  // 单388 形变⑤: approval st 的 GRIDS dual-state prologue(155/T6·tdg 8 面专属)
  // 不随迁——本页面族自持状态(零 st.grids 引用), 留之=IIFE 求值期 GRIDS
  // ReferenceError(ui388 run1 B-unitagr 实锚)。approval.js 原文不动。

  WB.azaaState = st.az; // 单391 形变⑩: azaaOn 联动镜像(仿旧菜单 azaa 叶可点性·index.html computed 追踪·零行为改动)


  // ── 单位族 ──
  // 271 修复批#2 ⑪: aab020(经济类型)补入编辑面——旧 ab01Store.ds.js nullable=false 四列
  // (aab301/aab019/aab020/aae006)之一, 旧面行集含此列(POJODS -30050 拦截域), 新面原缺件。
  // 单455 批A1: AZCOLS 十域孤例被 AZAA_FORM(27)/AZAB_FORM(26) spec 驱动取代(定义随删·
  // 域集并入两 FORM·历史见 271/413 回执·单507 勘数: AZAB 实拍 26 域/AZAA 派生 26+aae007=27 域)。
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
  // ═══ 单455 批A1: azaa/azab 表单域族重排+azad 条件族+azba 五组域(缺域补齐 93 域) ═══
  // 域序权威=旧 azaa_cont.jsp :59-:312(26 域)/azab_cont.jsp :49-:216(25 域)/azad_cont.jsp
  // :42-:145(16 条件)/azba_cont.jsp :34-:472(五 FieldSet 54 域)——提取件 work/ddcp455/
  // jsp_fields_*.md 逐行号锚。spec 行形=[列, 形, label, 参]: 形=text/date/code/region/qs/num/ro;
  // code 参=码表类别(/wb/codes 白名单批内扩 6 类); region 参=label 伴随列(树选中名落此列·
  // 旧 jsp label 列实文; null=不挂接); qs=QuickSearch→plain input 承载申报(azbc 先例族);
  // ro=旧 meta readonly。aae005=新侧保留域(271 批随 AZCOLS 入页·旧表单无此列)append aae006 后。
  const AZAB_FORM = [
    ["aab004", "text", "单位名称"], ["aab00a", "text", "单位编号"], ["aab998", "text", "统一社会信用代码"],
    ["aab00b", "date", "统一社会信用代码起始时间"], ["aab00c", "date", "统一社会信用代码终止时间"],
    ["aab301", "region", "所在地区划", "aaa021"], ["aab003", "text", "组织机构代码"],
    ["aab020", "code", "经济类型", "AAB020"], ["aab048", "code", "经营方式", "AAB048"],
    ["aab054", "code", "产业类别", "AAB054"], ["aab022", "code", "行业代码", "AAB022"],
    ["aab021", "code", "隶属关系", "AAB021"], ["aab019", "code", "单位性质", "AAB019"],
    ["aab052", "text", "主营范围"], ["aab053", "text", "兼营范围"], ["aab049", "num", "注册资金(万元)"],
    ["aab013", "text", "法定代表人"], ["aab014", "text", "法定代表人身份证号"],
    ["aae005", "text", "联系电话"], // 保留域(位置申报)
    ["aae006", "text", "地址"],
    ["aaa031", "qs", "险金户头名称"], ["aae013", "text", "备注"], ["bae011", "qs", "关联经办人"],
    ["aae019", "ro", "经办人"], ["aae020", "ro", "经办机构"], ["aae036", "ro", "经办日期"],
  ];
  const azabRows = AZAB_FORM.map(f => f.slice()); // 逐行浅拷贝防 label 改写串面(slice 共享内层数组)
  const at006 = azabRows.findIndex(f => f[0] === "aae006") + 1;
  const AZAA_FORM = azabRows.slice(0, at006).concat([["aae007", "text", "邮政编码"]], azabRows.slice(at006));
  // azaa 版差异: aab014 label=法人身份证号(旧 azaa :237-240 verbatim·非 azab 版文案)
  AZAA_FORM.find(f => f[0] === "aab014")[2] = "法人身份证号";
  // 单位码表缓存(azaa/azab 共用·tab 进入时惰性载)
  const unitCd = reactive({});
  function unitLoadCodes() {
    AZAB_FORM.forEach(f => { if (f[1] === "code" && !unitCd[f[3]])
      api.codes(f[3]).then(v => { unitCd[f[3]] = lxOpts(v); }).catch(() => {}); });
  }
  // 地区选项(tree→el-select 承载·/wb/region-options V_AA12 kw/prefix LIMIT 30 同构=
  // approval.js regionOpts :253-261 gbd/gcd 先例; slot=unit(azaa/azab aab301 无 prefix)/
  // azad(aab301)/ba299(azba aab299 无 prefix·label→bab305)/ba301(azba aab301 prefix=22
  // 省根·label→aac010=批A2 裁④复刻耦合: 旧 azba_cont.jsp :222 树 meta label:'aac010'+
  // ComboBoxTree _updateRow(unieap/ria3.3/unieap/form/ComboBoxTree.js :481 row.setItemValue(
  // dataProvider.label,str))=树选写绑定行 aac010=区划名称文本(TreeConfig region 树 store
  // label 列文本, V_AA12.label 同源); input readonly 化=自由输入新独有写面收敛))
  const regionSt = reactive({ unit: [], azad: [], ba299: [], ba301: [] });
  function loadRegion(slot, kw, prefix) {
    const u = new URLSearchParams({ kw: kw || "" });
    if (prefix) u.set("prefix", prefix);
    api.wb("/region-options?" + u.toString())
      .then(r => { regionSt[slot] = r || []; }).catch(() => { regionSt[slot] = []; });
  }
  function loadRegionOnce(slot, kw, prefix) {
    if (!regionSt[slot] || !regionSt[slot].length) loadRegion(slot, kw, prefix);
  }
  function regionPick(form, codeCol, labelCol, slot, id) {
    const hit = (regionSt[slot] || []).find(r => r.id === id);
    form[codeCol] = id || "";
    if (labelCol) form[labelCol] = hit ? hit.label : "";
  }
  const AZAD_RANGE_KEYS = ["aae036_b", "aae036_e"]; // 区间键不入直传(走 __f{i} 组)
  async function loadAz(page, size) {
    st.az.busy = true; st.az.page = page || 1;
    st.az.pageSize = size || st.az.pageSize || 10;
    const tag = api.seqTag(st.az); // 单452 M16 窄化: 序号令牌·busy 复位归新请求管
    try {
      const r = await iquery("REQ-azaa_cont-ab01Store-query",
        Object.assign({ store: "ab01Store", page: String(st.az.page), pageSize: String(st.az.pageSize) }, st.az.q));
      if (api.isStale(st.az, tag)) return; // 单452 硬序: stale 判置 await 返回体首行·丢弃不触回填
      st.az.rows = r.rows || []; st.az.total = r.totalCount || 0;
    } catch (e) { if (api.isStale(st.az, tag)) return; ElMessage.error(e.message); } // 单452: stale 失败不弹错
    st.az.busy = false;
  }
  function pickAz(row) {
    // 347 批净发现: 重载窗口 current-change(null) 行 undefined TypeError 潜伏(319 课同族)——
    // null 行=清高亮(保留用户所填 form 同 251 pickG 形)+退出新增模式
    if (!row) { st.az.sel = null; st.az.isNew = false; st.az.newRoot = false; return; }
    st.az.sel = row; st.az.isNew = false; st.az.newRoot = false; st.az.form = {};
    // 单455 批A1: AZCOLS→AZAA_FORM 26 域(旧 azaa_cont.jsp :59-:312 域序·ro 三件 String 直取
    // 不改写——aae036 ISO 串回显承载申报: 格式化改写会造 auditUnitUpdate 伪审计差)。
    // date 形列回显 slice(0,10)=value-format YYYY-MM-DD 对齐(T 时刻尾不进 picker)
    AZAA_FORM.forEach(f => { let v = row[f[0]] != null ? String(row[f[0]]) : ""; if (f[1] === "date") v = v.slice(0, 10); st.az.form[f[0]] = v; });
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
      AZAA_FORM.map(f => f[0]).forEach(c => { st.az.form[c] = ""; }); // 单455 批A1: 同 pickAz 26 域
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
  // 单455 批A1: src 分流(azaa|azab)——旧 azab doContact(azab_cont.js:43-70)复用 azaa 弹窗
  // 同构共用; 同码 REQ-azaa_dialog_contact-ab07Store-query/save(旧同弹窗=同交互码忠实)
  function contactSel() { return st.az.c.src === "azab" ? st.azab.sel : st.az.sel; }
  async function loadContacts(src) {
    st.az.c.src = src || "azaa";
    const sel = contactSel();
    if (!sel) return;
    st.az.c.open = true;
    try {
      const r = await iquery("REQ-azaa_dialog_contact-ab07Store-query",
        { store: "ab07Store", aab001: sel.aab001 });
      st.az.c.rows = r.rows || [];
    } catch (e) { st.az.c.rows = []; }
  }
  async function saveContact() {
    const sel = contactSel();
    try {
      await api.interaction("REQ-azaa_dialog_contact-ab07Store-save",
        { rows: [Object.assign({}, st.az.c.sel, st.az.c.form, { aab001: sel.aab001 })],
          aae011: api.store.oper.aae011 });
      ElMessage.success("联系人已保存 (doSave→saveContact)");
      loadContacts(st.az.c.src);
    } catch (e) { ElMessage.error("保存失败: " + e.message); }
  }
  // azab 清屏(旧 resetForm azab_cont.js:93-101 rowset reset+addRow 重绑→承载=清表单;
  // 网格不动·aaa031 disable/required 逻辑不复刻=qs 承载申报)
  function azabClear() { st.azab.form = {}; }
  async function loadAzab(page, size) {
    st.azab.busy = true; st.azab.page = page || 1;
    st.azab.pageSize = size || st.azab.pageSize || 10;
    const tag = api.seqTag(st.azab); // 单452 M16 窄化: 序号令牌·busy 复位归新请求管
    try {
      const r = await iquery("REQ-azab_cont-ab01Store-query",
        Object.assign({ store: "ab01Store", page: String(st.azab.page), pageSize: String(st.azab.pageSize) }, st.azab.q));
      if (api.isStale(st.azab, tag)) return; // 单452 硬序: stale 判置 await 返回体首行·丢弃不触回填
      st.azab.rows = r.rows || []; st.azab.total = r.totalCount || 0;
    } catch (e) { if (api.isStale(st.azab, tag)) return; ElMessage.error(e.message); } // 单452: stale 失败不弹错
    st.azab.busy = false;
  }
  function pickAzab(row) {
    // 单507: null 守卫——saveAzab(修前 :312)成功→loadAzab() 重载网格触 el-table current-change(null)
    // 伪事件(单407 课恒行·funds.js 三处同形), 修前 :299 sel=row(null)+form={} 一行双清+:302
    // row[f[0]] TypeError(console 通道)→连保存第二发被拦(实路=保存键 :disabled="!st.azab.sel"
    // 禁用门在必录门上游直接拦·修前 :305 abRequiredCheck 必录门不可达=550 §二 形态C 实路勘微·
    // red2 A6 btn_disabled 实证)。azab 编辑页 sel 携 aab001 主键(修前 :310 Object.assign({},
    // sel, form))→最小形 return 全保 sel/form=两连发通路(单文验收「sel 保持可选」; pickAz :176
    // 清形系 347/251 课清高亮语义·彼页两连发非验收面故不随改=最小刀)。
    if (!row) return;
    st.azab.sel = row; st.azab.form = {};
    // 单455 批A1: AZCOLS→AZAB_FORM 26 行(旧 azab_cont.jsp :49-:216 25 域+aae005 保留·ro 三件
    // String 直取不改写防伪审计差·date slice(0,10) 同 pickAz·单507 勘数 27→26)
    AZAB_FORM.forEach(f => { let v = row[f[0]] != null ? String(row[f[0]]) : ""; if (f[1] === "date") v = v.slice(0, 10); st.azab.form[f[0]] = v; });
  }
  async function saveAzab() {
    if (!abRequiredCheck(st.azab.form)) return; // 271 #16 ⑨⑪
    // 旧 azab_cont.js doSave :67-86: 仅 aab00a regex/唯一性门(无协议门——变更页旧源无此查)。
    if (!(await azaaAab00aGates(st.azab.form, st.azab.sel && st.azab.sel.aab001))) return;
    try {
      // 单516: 经办五要素随载荷展开(ab06 审计行 017/019/020 三键占位归真透传·无 022 考据)
      const r = await api.interaction("REQ-azab_cont-ab01Store-save",
        { rows: [Object.assign({}, st.azab.sel, st.azab.form)], ...api.operAae() });
      ElMessage.success("变更已保存 (azabService.update→PRC_单位基本信息变更)");
      loadAzab();
    } catch (e) { ElMessage.error("保存失败: " + e.message); }
  }
  async function loadAzad(page, size) {
    st.azad.busy = true; st.azad.page = page || 1;
    st.azad.pageSize = size || st.azad.pageSize || 10;
    const tag = api.seqTag(st.azad); // 单452 M16 窄化: 序号令牌·busy 复位归新请求管
    try {
      // 299 池② I067 P4: 旧 doQuery 硬拼 parentid<>'$$$$$$$'(azad_cont.js doQuery 实文:
      // createCondition("root_1_1","parentid<>'$$$$$$$')")→__fx 绑参组(根单位行不显示=旧同款)
      const params = { store: "ab01Store_QueryList", page: String(st.azad.page), pageSize: String(st.azad.pageSize),
        __fx: JSON.stringify([{ c: "parentid", o: "ne", v: "$$$$$$$" }]) };
      // 单455 批A1: 条件 16 键直传(like 三键带 __like 后缀·码表 7/地区/QS plain eq)·区间两键
      // 走 __f{i} 组(旧 sqlopera >=/<+ 含当日→le 直等·411 atc90e 先例族·azbc 同法)
      Object.entries(st.azad.q).forEach(([k, v]) => {
        if (!AZAD_RANGE_KEYS.includes(k) && String(v ?? "").trim() !== "") params[k] = v;
      });
      const adv = [];
      if (String(st.azad.q.aae036_b || "").trim() !== "") adv.push({ c: "aae036", o: "ge", v: st.azad.q.aae036_b });
      if (String(st.azad.q.aae036_e || "").trim() !== "") adv.push({ c: "aae036", o: "le", v: st.azad.q.aae036_e });
      adv.forEach((r, i) => { params["__f" + i + "c"] = r.c; params["__f" + i + "o"] = r.o; params["__f" + i + "v"] = r.v; });
      if (adv.length) params.__join = "and";
      const r = await iquery("REQ-azad_cont-ab01Store-Query", params);
      if (api.isStale(st.azad, tag)) return; // 单452 硬序: stale 判置 await 返回体首行·丢弃不触回填
      st.azad.rows = r.rows || []; st.azad.total = r.totalCount || 0;
    } catch (e) { if (api.isStale(st.azad, tag)) return; ElMessage.error(e.message); } // 单452: stale 失败不弹错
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
  // 单455 批A1: azad 查询条件码表 7 类(旧 azad_cont.jsp :76-:139 codelist 绑定)·tab 进入惰性载
  const azadCd = reactive({});
  function azadLoadCodes() {
    ["aab020", "aab048", "aab054", "aab022", "aab021", "aab00e", "aab019"].forEach(c => {
      if (!azadCd[c]) api.codes(c.toUpperCase()).then(v => { azadCd[c] = lxOpts(v); }).catch(() => {});
    });
  }
  // ═══ 单468 批5: unitfile 站码表翻译注册表(f9 六裁①批准·2026-12-19·申报件 work/ddcp468/
  //     申报件_单468批5_unitfile站范围.md) ═══
  // 9 字段=五簇裸码直显位(azaa 网格+联系人弹窗/azad/i0+azad/i2 网格/azad det 弹窗/联系人
  // 表单)。旧锚亲读: azaa_cont:118+azad_cont:139 div+CL(aab019)·azad_cont:215-216 cell+CL
  // (aab071/078)·azad_cont:79/85/91/99/105/139 form div+CL+azad_dialog_detail:199 readonly
  // div+CL(七 D 字段)·azaa_dialog_contact:68/:120 div+CL(联系人下拉)。数据域 hit-rate 申报
  // 前实拍: aab019/aab020=100%·aab023 全空列(接线但零可观测·批1 atb904 先例)·aac009 族见
  // azba 表单注释。azad 主网格旧 22 列无 aab019=新增列一致向收益(批2 bb|aab00e 先例形)。
  const UNITFILE_CODEFMT = { aab019: "AAB019", aab020: "AAB020", aab048: "AAB048", aab054: "AAB054",
    aab021: "AAB021", aab022: "AAB022", aab023: "AAB023", aab071: "AAB071", aab078: "AAB078" };
  // 批4 query 站形: UCMAPS=码→名 map(fmtCol 经 WB.codeFmt 消费·detVal 直查)·UCOPTS=数组
  // (联系人表单 select options)·双视图同源原地 mutate(reactive 引用恒·覆写非替换)
  const UCMAPS = {}; for (const f in UNITFILE_CODEFMT) UCMAPS[f] = reactive({});
  const UCOPTS = {}; for (const f in UNITFILE_CODEFMT) UCOPTS[f] = reactive([]);
  async function loadUnitfileCodes() {
    const _maps = UCMAPS; for (const f in _maps) WB.codeFmt[f] = _maps[f]; // 先注册后填(批8 同族刀·513 候勘件裁决扩围六站·首役践行): 首渲读 reactive proxy 建 get 依赖, 键填触发重渲自动翻——尾行注册形=自动载入早于拉取完成即 raw 定格(批7 r6 课); UCOPTS 编辑 options 视图+detVal 直查 UCMAPS 路径不涉注册时点零变
    const cats = [...new Set(Object.values(UNITFILE_CODEFMT))];
    for (const cat of cats) {
      try {
        const rows = await api.wb("/codes?category=" + encodeURIComponent(cat));
        if (!rows || !rows.length) continue;
        for (const r of rows) {
          for (const f in UNITFILE_CODEFMT) if (UNITFILE_CODEFMT[f] === cat) {
            UCMAPS[f][String(r.aaa102)] = r.aaa103;
            UCOPTS[f].push({ v: String(r.aaa102), zh: r.aaa103 });
          }
        }
      } catch (e) { /* 拉取失败: 原码直显 */ }
    }
  }
  // det 弹窗码表名显示(descriptions 裸插值→detVal·census 改尺2 formatter:pairdesc 载体=
  // scan401 :294 区插值调用形+成员门)。注册字段码→名·未注册/null/空原值直显
  // (azad_dialog_detail.jsp:199 readonly codelist div 复归=一致)。
  function detVal(val, f) {
    if (val == null || val === "") return val == null ? "" : val;
    if (!UNITFILE_CODEFMT[f]) return val;
    const m = UCMAPS[f] || {};
    return m[String(val)] != null ? m[String(val)] : val;
  }
  // 单468 批5: 页内本地 fmtCol(WB.fmtCell 包装·批3 report/批4 query 站形·unitfile 无豁免
  // 族=零 QUERY_FMT_EXEMPT 对应物)——注册字段码→名·未注册原值直显(WB.fmtCell miss 分支)。
  // :formatter 前置 prop 恒行(493 课)·:formatter 字面量=scan401 :261/:278 块成员门扫描形。
  const fmtCol = (row, column, cellValue) => WB.fmtCell(column.property, cellValue);
  // 重置(旧 doReset azad_cont.js:116-126 verbatim): 清条件+selectChild(tab1) 强回·网格不清
  // (:119-121 注释行实锚=网格重置为死支)·v_ab01_ab07Store reset/清屏bae011 两支=弹窗域死支不搬
  function resetAzad() {
    Object.keys(st.azad.q).forEach(k => { st.azad.q[k] = ""; });
    st.azad.tab = "1";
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
  // ═══ 单433 子波1 复活叶 azbc 个人基本信息查询整域(旧 az/b/c azbc_cont.jsp+azbc_cont.js
  //     +azbc_dialog.jsp 亲读实录; 桥 a747e77·开工令桥 01c7553 §四) ═══
  // 主网格 52 列=旧 root_2_1 cells verbatim(jsp :174-:228; label=ac01Store_QueryList.ds.js
  // renderType label 实文 regex 提取·铁律 10); 码表 renderType 列显示原值=296 先例族申报。
  // 旧列序首列 aac002=doFormatter 链接列(:217-:219 →showDetail 弹窗)。
  const AZBC_COLS = [["aac002", "公民身份号码"], ["aac003", "姓名"], ["aac009", "户口性质"],
    ["aac006", "出生日期"], ["aac004", "性别"], ["age", "年龄"], ["bab305", "原户籍所在地"],
    ["cab305", "现户籍所在地"], ["aac005", "民族"], ["aac024", "政治面貌"], ["aac033", "健康状况"],
    ["aac011", "文化程度"], ["aae005", "联系电话"], ["aae006", "现居住地详细地址"], ["aae007", "家庭详细地址"],
    ["aac180", "毕业学校"], ["aac181", "毕业时间"], ["aac182", "所学专业名称"], ["aac007", "参加工作时间"],
    ["aac015", "国家职业资格等级"], ["aac184", "取得职业资格日期"], ["aca112", "职业（工种）资格"],
    ["bac014", "专业技术职务"], ["aac185", "取得专技资格日期"], ["aac017", "婚姻状况"], ["aac025", "籍贯"],
    ["aae008", "邮编"], ["atc90r", "是否困难户"], ["aae009", "档案所在地"], ["aae00a", "职工号"],
    ["aae00b", "员工号"], ["aae00c", "手机号"], ["aae00d", "邮箱"], ["aae00e", "传真"], ["aae00f", "qq号码"],
    ["aae00g", "微信号"], ["aae00h", "项目负责人"], ["aae00i", "项目负责人手机号"], ["aae00j", "紧急联系人"],
    ["aae00k", "紧急联系人手机号"], ["acc029", "是否有残疾证"], ["acc030", "残疾证号码"], ["aae00m", "档案号"],
    ["acc0m1", "就业创业证号"], ["aae00n", "原就业援助证号"], ["aac013", "招工性质"], ["bbb001", "银行账户"],
    ["aae00p", "用工性质"], ["aae013", "备注"], ["aae019", "经办人"], ["aae020", "经办机构"], ["aae036", "经办日期"]];
  // tab2 变更记录 7 列=旧 jsid_ac06 fixed aae035/aae0b2+header 5(jsp :239-:249 verbatim;
  // 与 azad ab06Store 同列族)
  const AZBC_AC06_COLS = [["aae035", "变更日期"], ["aae0b2", "变更字段注释"], ["aae0b3", "变更前内容"],
    ["aae0b4", "变更后内容"], ["aae019", "经办人"], ["aae020", "经办机构"], ["aae036", "经办日期"]];
  // 详细弹窗 5 FieldSet 52 域=旧 azbc_dialog.jsp verbatim(:26 基本信息/:236 学历信息/:278
  // 职业资格信息/:328 用工信息/:412 经办信息·全 readonly+jsid_clsoe 关闭键 :457);
  // label=旧 desc verbatim(弹窗侧字段键 aab299/aca111/aac014 与网格侧 bab305/aca112/bac014
  // 系旧两 ds 各自声明差异·如实分记)
  const AZBC_DET = {
    基本信息: [["aac002", "公民身份号码"], ["aac003", "姓名"], ["age", "年龄"], ["aac004", "性别"],
      ["aac005", "民族"], ["aac006", "出生日期"], ["aac009", "户口性质"], ["aac024", "政治面貌"],
      ["aac033", "健康状况"], ["aac017", "婚姻状况"], ["aae005", "联系电话"], ["aac007", "参加工作时间"],
      ["aae00c", "手机号"], ["aae00d", "邮箱"], ["aae00e", "传真"], ["aae00f", "qq号码"], ["aae00g", "微信号"],
      ["aae008", "邮编"], ["atc90r", "是否困难户"], ["acc029", "是否有残疾证"], ["acc030", "残疾证号码"],
      ["acc0m1", "就业创业证号"], ["aae00n", "原就业援助证号"], ["aab299", "原户籍所在地"], ["aac025", "籍贯"],
      ["cab299", "现户籍所在地"], ["aab301", "居住所在地区划"], ["aae006", "现居住地详细地址"], ["aae007", "家庭详细地址"]],
    学历信息: [["aac011", "文化程度"], ["aac181", "毕业时间"], ["aac182", "所学专业名称"], ["aac180", "毕业学校"]],
    职业资格信息: [["aac015", "国家职业资格等级（工人技术等级）"], ["aac184", "取得职业资格日期"],
      ["aca111", "职业（工种）资格"], ["aac185", "取得专技资格日期"], ["aac014", "专业技术职务"]],
    用工信息: [["aae00a", "职工号"], ["aae00b", "员工号"], ["aae00h", "项目负责人"],
      ["aae00i", "项目负责人手机号"], ["aae00j", "紧急联系人"], ["aae00k", "紧急联系人手机号"],
      ["aac013", "招工性质"], ["aae00p", "用工性质"], ["aae00m", "档案号"], ["aae009", "档案所在地"]],
    经办信息: [["aae013", "备注"], ["aae019", "经办人"], ["aae020", "经办机构"], ["aae036", "经办日期"]],
  };
  // doQuery(azbc_cont.js :193-:226)承载: 13 条件直传(基础 9 like/eq·高级 4 走 __f{i}c/o/v
  // 区间组+__join and=QueryExecutor 参数契约·azad __fx 直传先例同族); 空条件门 :215
  // showMsg「至少选择一个查询条件！」verbatim; QuickSearch aab001/aab001_1 单位/部门腿
  // (cont.js :74-:88 双 QuickSearch 联动)不复刻=申报(与 azaa/azab 面族同口径·单位条件
  // 走 aab301 区划替代承载形变)。
  async function loadAzbc(page, size) {
    const q = st.azbc.q;
    const BASE = ["aac002", "aac003", "aac004", "aac009", "aab301", "aac011", "aae00b", "aac013", "aae00p"];
    const hasBase = BASE.some(c => q[c] != null && String(q[c]).trim() !== "");
    const hasAdv = ["aac006_b", "aac006_e", "aae036_b", "aae036_e"].some(c => q[c] != null && String(q[c]).trim() !== "");
    if (!hasBase && !hasAdv) { ElMessage.warning("至少选择一个查询条件！"); return; } // 旧 :215 verbatim(showMsg→EP warning 承载形变)
    st.azbc.busy = true; st.azbc.page = page || 1;
    st.azbc.pageSize = size || st.azbc.pageSize || 10;
    try {
      const params = { store: "ac01Store_QueryList", page: String(st.azbc.page), pageSize: String(st.azbc.pageSize) };
      if (String(q.aac002 || "").trim() !== "") params.aac002__like = q.aac002;   // 旧 sqlopera:'like'(jsp :44)
      if (String(q.aac003 || "").trim() !== "") params.aac003__like = q.aac003;   // 旧 sqlopera:'like'(jsp :50)
      BASE.slice(2).forEach(c => { if (String(q[c] || "").trim() !== "") params[c] = q[c]; }); // 6 eq(codelist/tree/plain·jsp :56-:110)
      const adv = [];
      if (String(q.aac006_b || "").trim() !== "") adv.push({ c: "aac006", o: "ge", v: q.aac006_b }); // 旧 '>='(jsp :78)
      if (String(q.aac006_e || "").trim() !== "") adv.push({ c: "aac006", o: "le", v: q.aac006_e }); // 旧 '<+' 含当日→le 直等承载(411 atc90e 先例族·jsp :84)
      if (String(q.aae036_b || "").trim() !== "") adv.push({ c: "aae036", o: "ge", v: q.aae036_b }); // 旧 '>='(jsp :118)
      if (String(q.aae036_e || "").trim() !== "") adv.push({ c: "aae036", o: "le", v: q.aae036_e }); // 旧 '<+'(jsp :124)
      adv.forEach((r, i) => { params["__f" + i + "c"] = r.c; params["__f" + i + "o"] = r.o; params["__f" + i + "v"] = r.v; });
      if (adv.length) params.__join = "and";
      const r = await iquery("REQ-azbc_cont-ac01Store-Query", params);
      st.azbc.rows = r.rows || []; st.azbc.total = r.totalCount || 0;
    } catch (e) { ElMessage.error(e.message); }
    st.azbc.busy = false;
  }
  function resetAzbc() { // 旧 doReset(:143-:157)承载: 清条件+清网格
    ["aac002", "aac003", "aac004", "aac009", "aab301", "aac011", "aae00b", "aac013", "aae00p",
     "aac006_b", "aac006_e", "aae036_b", "aae036_e"].forEach(c => { st.azbc.q[c] = ""; });
    st.azbc.rows = []; st.azbc.total = 0; st.azbc.page = 1; st.azbc.sel = null;
  }
  function azbcAdv() { // 旧 doAdvanced(:136-:141)hideTableRows([3,4,5]) 收展·init 自调用=默认收起同态
    st.azbc.advOpen = !st.azbc.advOpen;
  }
  function azbcSel(row) { st.azbc.sel = row; } // 单选=旧 indexs.length==1 同义(highlight-current-row)
  // tabButtonEvent(azbc_cont.js :83-:105)承载: tab2 空选门「请先选择一条基本信息！」
  // (MessageBox.alert title「提示信息」:89 verbatim·EP warning 承载形变)+selectChild(tab1)
  // 强回=before-leave return false 同末态(azadGate 先例形·345 课 tab-change 内 reset 不生效)
  function azbcGate(name) {
    if (name !== "1" && (!st.azbc.sel || !st.azbc.sel.aac001)) {
      ElMessage.warning("请先选择一条基本信息！");
      return false;
    }
    return true;
  }
  function azbcTab(name) {
    if (name === "2") loadAzbcAc06(); // 旧 :96-:101 ac06Store setCondition aac001=X→同码 REQ
  }
  function loadAzbcAc06() {
    st.azbc.ac06 = [];
    iquery("REQ-azbc_cont-ac01Store-Query", { store: "ac06Store", aac001: st.azbc.sel.aac001, pageSize: 200 })
      .then(r => { st.azbc.ac06 = r.rows || []; }).catch(e => ElMessage.error(e.message));
  }
  // 详细弹窗(旧 showDetail :250→azbc_dialog.jsp+azbc_dialog.js: setCondition aac001=X→
  // REQ-66de08ab ac01Store_detail+jsid_clsoe 关闭): 网格首列 aac002 链接入口=doFormatter
  // (:217-:219 onclick=showDetail(num))同形——显式传行(旧 num=行号同义·单元格内直点先于
  // current-change, sel 时序不可赖·run1 实锚); tab2 门路径无参回落 sel=同文案门; 失败保原行
  async function azbcDetOpen(row) {
    const r0 = row || st.azbc.sel;
    if (!r0 || !r0.aac001) { ElMessage.warning("请先选择一条基本信息！"); return; }
    st.azbc.det.open = true; st.azbc.det.row = r0;
    try {
      const r = await iquery("REQ-66de08ab", { store: "ac01Store_detail", aac001: r0.aac001 });
      if ((r.rows || []).length) st.azbc.det.row = r.rows[0];
    } catch (e) { /* 保原行(azadDetOpen 同形) */ }
  }
  // ── azba 家族表单(桥单 104 补面: azba/azbb/azbd 同族一次表单化) ──
  // 单345 波A 扩面: tab1/2/3(旧 azba_cont.jsp tab1「个人基本信息」/tab2「教育背景」/tab3
  // 「工作简历」三页签)＋删除腿+导入弹窗壳+jybj/gzjl 弹窗(承载形变·旧弹窗 500×800)
  const azba = reactive({ field: "aac003", q: "", rows: [], row: null, busy: false, saving: false,
    tab: "1", d0: [], b0: [], sel0: [], selB: [], codes: {}, imp: false,
    // 单455 批A1: 表单码表独立缓存(不入 codes/AZBA_CODE_CATS 防 tab2/3 网格 formatter 伴生
    // 变化=降级伴生不修护栏; 7 类=旧 azba_cont.jsp 五 FieldSet codelist 新增域)
    fcodes: {},
    // 单357 门关休眠 flag(346 裁③翻案=复刻锚旧运行态): tab2/tab3 默认不渲染; 复活=改 true 一处
    tabsOn: false,
    dlg: { open: false, kind: null, row: {}, busy: false } });
  function azbaSearch() {
    if (!azba.q) { ElMessage.warning("先输入姓名/身份证前缀"); return; }
    azba.busy = true;
    // 单301 T1.1: 迁 __rlike——旧 QS ac01 config(QuickSearchConfig.xml :21)=aac003/aac002
    // LIKE '?%' 前缀; 299 批挂 __like 在 like=前缀期恰等值, like 回包含后须独立通道
    const params = {}; params[azba.field + "__rlike"] = azba.q;
    params.bae_void = "0"; // 单345 EQ1 承重: 删除腿逻辑删后查询不见=旧物理删等价面(339 FIX 形制·bae_void 过滤列=xa-metadata ac01Store 增列 validCols 白名单前提)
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
  // 单455 批A1 必录门 +3(aac005 民族/aac011 文化程度/aae006 现居住地详细地址=旧 ac01Store.ds.js
  // nullable=false 实文·提取件 jsp_fields_azba.md :25/:53/:48——271 ⑧' 同形 UI 前置弹错不发
  // 请求·服务级不加严; aac009 store nullable=false 而现行五枚门不含=271 widget 级口径·候裁
  // 申报勿自行扩)
  const AZBA_REQUIRED = ["aae00c", "cab299", "aac013", "aae00p", "aae00r",
    "aac005", "aac011", "aae006"];
  // 文案权威=旧 az/b/a/ac01Store.ds.js label 实文(cab299=「现户籍所在地」:176, 非.field-zh
  // 典值「现户籍所在地编码」——az/b/c 版才是带编码 label, azba 页 include az/b/a 版, 铁律 10)。
  const AZBA_ZH = { aae00c: "手机号", cab299: "现户籍所在地", aac013: "招工性质",
    aae00p: "用工性质", aae00r: "是否海外人员",
    aac005: "民族", aac011: "文化程度", aae006: "现居住地详细地址" };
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
  // ═══ 单345 波A I068 P3-1 删除腿＋P3-2 导入/tab 族整域(旧 azba_cont.js 亲读实录
  // work/ddcp345/345_kanA_waveA.log【1】doDelAc01 :56-97·【3】tabControl/tab2add/tab3add/
  // tab2del/tab3del :330-430·【6】doImport imp 弹窗「个人基本信息导入」550×800·【10/11】
  // jybj/gzjl 弹窗 500×800·【12改】jsp 按键/tab 标题实锚) ═══
  // 旧 page_init :33-34 removeChild(tab2/tab3)=旧运行态 tab 族不可达死支实锚; 新侧按单面
  // T2 建面激活=有意差异申报(候追认)。门/confirm/提示文案全部 verbatim 零杜撰。
  // 〔单357 翻案·2026-12-12〕346 裁③「建面激活」翻案改裁门关形(用户终裁「做实测对比就是
  // 为了重写不跑偏, 否则重写可能与原系统不一致, 没有特殊情况」=复刻锚=旧运行态行为):
  // tab2/tab3 默认不渲染(azba.tabsOn=false 休眠 flag·代码全保留=旧侧 tab2addButtonEvent
  // 等在而不可达镜像·复活=改一处 flag)。旧源实锚勘正=removeChild 在 page_init :30-31
  // (上注 :33-34 系 346 取材行号微漂·主题同段·346 验收追记在案·铁律10 grep -n 亲读复验
  // work/ddcp357/357_azba_legacy_probe.log·三副本 md5=748dbc69 同一); display:none 注释
  // :28-29=先藏后摘演进痕迹。azbaGate/before-leave 单页签形=永不触发=预期(自核申报)。
  // grid2/grid3 列族=旧 azba_cont.jsp :490-:521/:522-:570 renderType 18/15 列 verbatim;
  // label=弹窗 jsp desc 同源(亲读实录【jybj/gzjl descs】段·铁律10)。
  const AZBA_D0_COLS = [["aac045", "毕业院校"], ["aac0d2", "学校性质"], ["aac0d3", "培养方式"],
    ["aac046", "毕(肄)业时间"], ["aac0d5", "毕业证书(认证)编号"], ["aac0d6", "学制"], ["atc011", "学历"],
    ["aac037", "学位"], ["acc01g", "所学专业"], ["aac0d4", "专业描述"], ["atc01g", "第二专业"],
    ["aac038", "所学外语"], ["aac039", "外语水平"], ["aac041", "第二外语"], ["aac042", "二外水平"],
    ["aac0d7", "其他外语"], ["aac043", "计算机水平"], ["aac0d1", "学习经历"]];
  const AZBA_B0_COLS = [["aac045", "工作单位"], ["aae030", "工作年月起"], ["aae031", "工作年月止"],
    ["aac0b4", "主要工作内容"], ["aac217", "劳动合同期限"], ["aac014", "专业技术职务"], ["aac0b1", "职称"],
    ["aac015", "职业资格等级"], ["aac0b2", "执业资格情况"], ["aac0b3", "岗位"], ["aac0b5", "成绩及奖惩"],
    ["aac0b6", "见习标志"], ["aac0b7", "在职培训情况"], ["aac0b8", "离职原因"], ["aac0ba", "离职日期"]];
  // codelist 绑定列(旧 jsp renderType meta codelist 11+4 类·/wb/codes 白名单随批扩 15 类)
  // 单468 批5: +aac014(旧 azba_dialog_grxz.jsp:407 cell+CL=lemis_codelist_aac014 真锚·tab3
  // 休眠网格 azbaFmt 三元形一键生效=白名单 AAC014 同批扩·f9 六裁①批准·改尺1 降级回翻)
  const AZBA_CODE_CATS = { aac0d2: "AAC0D2", aac0d3: "AAC0D3", aac0d6: "AAC0D6", atc011: "ATC011",
    aac037: "AAC037", aac038: "AAC038", aac039: "AAC039", aac041: "AAC041", aac042: "AAC042",
    aac0d7: "AAC0D7", aac043: "AAC043", aac0b1: "AAC0B1", aac015: "AAC015", aac0b6: "AAC0B6", aac0b8: "AAC0B8",
    aac014: "AAC014" };
  // 弹窗字段族(旧 jsp renderType+desc verbatim 亲读实录【jybj/gzjl descs】段·含经办四件尾)
  const AZBA_DLG_JYBJ = [["aac045", "毕业院校"], ["aac0d2", "学校性质"], ["aac0d3", "培养方式"],
    ["aac046", "毕(肄)业时间"], ["aac0d5", "毕业证书(认证)编号"], ["aac0d6", "学制"], ["atc011", "学历"],
    ["aac037", "学位"], ["acc01g", "所学专业"], ["aac0d4", "专业描述"], ["atc01g", "第二专业"],
    ["aac038", "所学外语"], ["aac039", "外语水平"], ["aac041", "第二外语"], ["aac042", "二外水平"],
    ["aac0d7", "其他外语"], ["aac043", "计算机水平"], ["aac0d1", "学习经历"], ["aae013", "备注"],
    ["aae019", "经办人"], ["aae036", "经办日期"], ["aae020", "经办机构"]];
  const AZBA_DLG_GZJL = [["aac045", "工作单位"], ["aae030", "工作年月起"], ["aae031", "工作年月止"],
    ["aac0b4", "主要工作内容"], ["aac217", "劳动合同期限"], ["aac014", "专业技术职务"], ["aac0b1", "职称"],
    ["aac015", "职业资格等级"], ["aac0b2", "执业资格情况"], ["aac0b3", "岗位"], ["aac0b5", "成绩及奖惩"],
    ["aac0b6", "见习标志"], ["aac0b7", "在职培训情况"], ["aac0b8", "离职原因"], ["aac0ba", "离职日期"],
    ["aae013", "备注"], ["aae019", "经办人"], ["aae036", "经办日期"], ["aae020", "经办机构"]];
  const AZBA_DLG_DATES = ["aac046", "aae030", "aae031", "aac0ba"]; // DateBox 族(315 课 value-format 防串型)
  // 单455 批A1: tab1 表单码表 7 类(旧 azba_cont.jsp codelist 新增域·fcodes 独立缓存防
  // tab2/3 网格 formatter 伴生变化=降级伴生不修护栏)·tab 进入惰性载
  // 单468 批5(f9 六裁⑥翻案追认·2026-12-19): +aac009/aac013/aae00p/aae00r 四键=表单
  // el-input→el-select(fcodes 同源形·旧 azba_cont:90/:392/:398/:404 div+CL 下拉 widget
  // 复归)。翻案法理: 批A1「降级伴生不修护栏」原义=fcodes 独立缓存防 tab2/3 网格 formatter
  // 伴生扩散·非字段故意 raw; 「aac009 候裁不入本批」=彼批边界非永禁·保存校验/必录门零涉
  // (widget 级口径)·clearable 保空值路径·9 兄弟字段既行同形转换先例。
  const AZBA_FORM_CATS = { aac004: "AAC004", // aac004 性别 ro codelist 中文回显使能(AAC004 白名单现册零改动·批A1 azaa 申报)
    aac005: "AAC005", aac011: "AAC011", aac024: "AAC024", aac033: "AAC033", aac017: "AAC017",
    atc90r: "ATC90R", acc029: "ACC029", aac015: "AAC015",
    aac009: "AAC009", aac013: "AAC013", aae00p: "AAE00P", aae00r: "AAE00R" };
  function azbaLoadFormCodes() {
    Object.keys(AZBA_FORM_CATS).forEach(k => {
      if (!azba.fcodes[k]) api.codes(AZBA_FORM_CATS[k]).then(v => { azba.fcodes[k] = lxOpts(v); }).catch(() => {});
    });
  }
  function azbaLoadCodes() {
    Object.keys(AZBA_CODE_CATS).forEach(k => {
      if (!azba.codes[k]) api.codes(AZBA_CODE_CATS[k]).then(v => { azba.codes[k] = lxOpts(v); }).catch(() => {});
    });
  }
  function azbaFmt(cat) { // codelist 列码→文案(旧 grid cell renderType codelist 同效)
    return (row, _col, val) => { const o = (azba.codes[cat] || []).find(x => x.v === String(val)); return o ? o.zh : val; };
  }
  function azbaNow() { // 旧 getCurrentDBTime 等价(模板行 aae036 经办日期)
    const d = new Date(), p = n => String(n).padStart(2, "0");
    return d.getFullYear() + "-" + p(d.getMonth() + 1) + "-" + p(d.getDate()) + " " + p(d.getHours()) + ":" + p(d.getMinutes()) + ":" + p(d.getSeconds());
  }
  // 旧 doDelAc01 :87-95 删后 reset+addRow 模板 verbatim 4 字段(aae019/aae020/aae036/aae00r='0')
  function azbaTemplate() { return { aae019: "", aae020: "", aae036: azbaNow(), aae00r: "0" }; }
  // 旧 tabControl(:330-348): tab≠1 且 aac001 空=静默 selectChild(tab1) 强回(零提示 verbatim)
  // EP el-tabs 门形(345 ui run2 定谳: tab-change 内同步 reset 模型在本 EP 版本不生效——
  // "2"→"1" 双赋值同 flush=watcher 零净变更不触发→内部 currentName 失同步·最小 repro 实证
  // work/ddcp345/repro/)→门用 EP 原生 beforeLeave(return false=切换根本不发生=旧 selectChild
  // 强回同末态); @tab-change 只做数据装载。
  function azbaGate(name) {
    if (name !== "1" && !(azba.row && azba.row.aac001)) return false; // 旧 tabControl verbatim 零提示
    return true;
  }
  function azbaTab(name) {
    if (name === "2") azbaLoad0();
    else if (name === "3") azbaLoadB();
  }
  function azbaLoad0() {
    azba.d0 = [];
    api.iquery("REQ-azba_cont-ac01Store-Query", { store: "ac0dStore", aac001: azba.row.aac001, pageSize: 200 })
      .then(r => { azba.d0 = r.rows || []; }).catch(e => ElMessage.error(e.message));
  }
  function azbaLoadB() {
    azba.b0 = [];
    api.iquery("REQ-azba_cont-ac01Store-Query", { store: "ac0bStore", aac001: azba.row.aac001, pageSize: 200 })
      .then(r => { azba.b0 = r.rows || []; }).catch(e => ElMessage.error(e.message));
  }
  // T1 删除腿(旧 doDelAc01 :56-97 verbatim 门链): falsy aac001「无可操作数据！」(:58-60)
  // →TC90 checkIsHave 门「该人员已经签订了派遣协议，不能删除基本信息！」(:61-67·select count
  // from TC90 where aac001=X 存在即拦·新=iquery tc90Store 同参查询)→confirm「该操作不能回退，
  // 确定删除该人员信息？」(:70)→REQ-e6b5df95 ac01Store deleted 行(网关拦截→AzCases.
  // deleteAc01Logical bae_void='1'=铁律8 逻辑删·337 先例形)→「删除成功！」(:86)+reset+addRow
  // 模板预填(:87-95)+姓名/身份证 input 重启用(旧 jsid setDisabled(false)·新=aac001 置空自解)
  async function azbaDel() {
    const aac001 = azba.row && azba.row.aac001;
    if (!aac001) { ElMessage.error("无可操作数据！"); return; }
    azba.busy = true;
    try {
      const t = await api.iquery("REQ-tdbc_dialog_mod1-query", { store: "tc90Store", aac001, pageSize: 1 });
      if ((t.rows || []).length) { ElMessage.error("该人员已经签订了派遣协议，不能删除基本信息！"); return; }
      try { await ElementPlus.ElMessageBox.confirm("该操作不能回退，确定删除该人员信息？", "提示", { type: "warning" }); }
      catch (_) { return; } // dismiss=旧 confirm 取消支=零请求零改动
      await api.interaction("REQ-e6b5df9509a14ad79fb8d57e9e8092e3",
        { store: "ac01Store", rows: [Object.assign({}, azba.row, { __state: "deleted" })] });
      ElMessage.success("删除成功！");
      azba.row = Object.assign({}, azbaTemplate());
      azba.d0 = []; azba.b0 = [];
    } catch (e) { ElMessage.error("删除失败: " + (e && e.message || e)); }
    finally { azba.busy = false; }
  }
  // T2 导入腿弹窗壳(旧 doImport :145-155 imp 弹窗「个人基本信息导入」550×800): 导入引擎通路
  // 候查申报勿径跳(单345·I037 先例形)——ac01_bp 模板 45 映射行在册(sys_import_mapping 实拍)
  // 但 /import/sys 引擎在册 52 通道未含 azba/ac01_bp(119 台账+e2e_import_sys 113 断言零涉)
  // =模板在册引擎通路未验证→按键置禁用态+tip 挂账(335 P5 拆挂先例形)
  function azbaImport() { azba.imp = true; }
  // tab2add/tab3add(:352-383): 弹窗「教育背景」/「工作经历」500×800+dialogData{aac001x}·
  // initNullValue addRow 模板(aae019/aae020/aae036【10/11】亲读实录)
  function azbaDlgOpen(kind) {
    azbaLoadCodes();
    azba.dlg = { open: true, kind, row: Object.assign({ aac001: azba.row.aac001 }, azbaTemplate()), busy: false };
  }
  // 弹窗保存(旧 save1ButtonEvent【10/11】: aac001=dialog aac001x→REQ-azba_dialog_jybj_save/
  // REQ-azba_dialog_gzjl_save→「保存成功！」; 父 onComplete 重查=新侧保存后即重查同效)
  async function azbaDlgSave() {
    const d = azba.dlg;
    if (!d.open || !azba.row || !azba.row.aac001) return;
    const code = d.kind === "jybj" ? "REQ-azba_dialog_jybj_save" : "REQ-azba_dialog_gzjl_save";
    const store = d.kind === "jybj" ? "ac0dStore" : "ac0bStore";
    d.busy = true;
    try {
      await api.interaction(code, { store, rows: [Object.assign({}, d.row, { __isNew: true })] }); // 旧 initNullValue addRow=新增语义(255 课 __state:new 翻译·PK 服务端发号)
      ElMessage.success("保存成功！");
      if (d.kind === "jybj") azbaLoad0(); else azbaLoadB();
    } catch (e) { ElMessage.error("保存失败: " + (e && e.message || e)); }
    finally { d.busy = false; }
  }
  // 弹窗新增(旧 add1ButtonEvent【10/11】: isModified→clearUseConfirm「数据有修改，是否继续？」
  // →initNullValue 模板重置; 未改=直清)
  function azbaDlgAdd() {
    const d = azba.dlg;
    if (!azba.row || !azba.row.aac001) return;
    const reset = () => { d.row = Object.assign({ aac001: azba.row.aac001 }, azbaTemplate()); };
    const dirty = Object.keys(d.row).some(k =>
      !["aac001", "aae019", "aae020", "aae036", "aae00r"].includes(k) && d.row[k] != null && d.row[k] !== "");
    if (dirty) ElementPlus.ElMessageBox.confirm("数据有修改，是否继续？", "提示", { type: "warning" }).then(reset).catch(() => {});
    else reset();
  }
  // tab2del/tab3del(:385-430): 空选门「请选择要删除的数据！」→deleteSelectedRows+同码 Save
  // (REQ-azba_cont-ac01Store-Save body store=ac0d/ac0b·亲读实录【3】:392/:417)→重查+
  // 「删除成功！」; ac0d/ac0b 物理删=旧基类通用删忠实(网关 changeJbxx 分支 store 分派→
  // 通用执行器 em.remove 等价·ac0d/ac0b 列改造候选记清单后续波次)
  async function azbaTabDel(kind) {
    const sel = kind === "jybj" ? azba.sel0 : azba.selB;
    if (!sel.length) { ElMessage.warning("请选择要删除的数据！"); return; }
    const store = kind === "jybj" ? "ac0dStore" : "ac0bStore";
    try {
      await api.interaction("REQ-azba_cont-ac01Store-Save",
        { store, rows: sel.map(r => Object.assign({}, r, { __state: "deleted" })) });
      ElMessage.success("删除成功！");
      if (kind === "jybj") azbaLoad0(); else azbaLoadB();
    } catch (e) { ElMessage.error("删除失败: " + (e && e.message || e)); }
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

  const onTab = (name) => { // 单388: 原 approval onTab 的 az 分支随拆页落本页(azaa 门关维持); azba 走按钮搜索载入=旧同态
    // 单455 批A1: 四面码表惰性预载(单位 6 类/azad 7 类/azba 表单 7 类·/wb/codes 白名单批内扩 6 类)
    if (name === "azaa") { unitLoadCodes(); if (st.az.azaaOn && !st.az.rows.length) loadAz(); }
    else if (name === "azab") { unitLoadCodes(); if (!st.azab.rows.length) loadAzab(); }
    else if (name === "azad") { azadLoadCodes(); if (!st.azad.rows.length) loadAzad(); }
    else if (name === "azba") azbaLoadFormCodes();
  };

  function onMountedAll() { // 388 形变: 默认页签 azab; azaa 深链接走门关(azaaOn=false 拦=旧同态)
    loadUnitfileCodes(); // 单468 batch5: 异步行先渲染原值·注册表填后 reactive 自动翻(批1-4 同法)
    const q = new URLSearchParams(location.search);
    const sub = q.get("sub");
    // 单389 补漏单: 深链接仅有效名直载(azaa 仅 azaaOn=true 时有效; 门关态落默认 azab
    // 「结果列表」不空白——?tab=unitfile&sub=azaa 直达即此形, 389 探针 E2 实测)
    if (sub && (["azab", "azad", "azba", "azbc"].includes(sub) || (sub === "azaa" && st.az.azaaOn)))
      { st.tab = sub; onTab(sub); } // 单433: azbc 入深链白名单(落 pane 不自动查询=门拦空查询旧同态)
    else onTab("azab"); // 单503: 默认落点点火码表载——修前(:823·f9 单文立单时基 :815)裸 loadAzab()=
      // unitLoadCodes 不触发→azab 六 code 下拉(AZAB_FORM :116 起 code 型 :120-122=AAB020/048/054/022/021/019)
      // unitCd 空=零项(切签再切回即愈=@tab-change onTab :836 载码坐实·单文三证)。
      // onTab('azab')=unitLoadCodes(自带 !unitCd 幂等守卫 :137-140 重复调零双载)+loadAzab
      // (rows 守卫 :810·首挂载 rows 空=载行为与修前裸调等价); 深链命中支已有 onTab=else 分离
      // 勿双载防重(修前深链 sub=azab 时 onTab 载+尾 :823 裸 loadAzab 再查=双 REQ·seqTag stale
      // 丢弃 UI 无感——本刀顺带消除=有意差异申报); 深链非 azab 落点 azab rows 后载=切回页签
      // @tab-change onTab 守卫载闭合。
  }

  WB.pages.unitfile = {
    template: `
      <div class="page">
        <el-tabs v-model="st.tab" @tab-change="onTab">
        <el-tab-pane v-if="st.az.azaaOn" name="azaa" label="单位维护">
          <!-- 单388(2026-12-14 用户直令): 页签元素不存在=整体隐藏, 取代 I065 §⑫
               「页壳可见」锚(有意差异·用户直令·回执 360 B1/T4 被取代);
               azaaOn=false 门维持=双保险, 复活=改 true 一处。 -->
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
            <!-- 单468 批5: aab019 注册 fmtCol(旧 azaa=树+表单面无网格列·一致向收益=批2 bb|aab00e 先例形) -->
            <el-table-column v-for="c in ['aab001','aab004','aab00a','aab019','aae005','aab998']" :key="c" :formatter="fmtCol" :prop="c" :label="zh(c)" min-width="100"/>
            <!-- 单475 批2 可选时刻列: 行源=iquery ab01Store 全行(ab01 aae036 977/992·ISO T 串)·固定栅最小开关形 -->
            <el-table-column v-if="st.az.ts" prop="aae036__ts" min-width="150" show-overflow-tooltip :label="zh('aae036__ts')" :formatter="tsFmt"/>
          </el-table>
            <wb-pager :page="st.az.page" :page-size="st.az.pageSize" :total="st.az.total" @change="(p, s) => loadAz(p, s)"/>
            <el-checkbox v-model="st.az.ts" style="margin-left:10px">时刻列</el-checkbox><!-- 单475 批2 最小开关(会话级) -->
          <el-form inline size="small" style="margin-top:6px" @submit.prevent>
            <!-- 单455 批A1: AZCOLS 十域→AZAA_FORM 27 行域序(旧 azaa_cont.jsp :59-:312 verbatim;
                 newRoot aaa031 条件只读块删除=aaa031 升全表单 qs 域承载——kanA D5 条件展示被域补齐
                 取代=申报; code=单位码表下拉/region=region-options 承载(label→aaa021 伴随列)/
                 qs=plain 承载申报/ro=readonly 回显) -->
            <template v-for="f in AZAA_FORM" :key="f[0]">
              <el-form-item :label="f[2]">
                <el-select v-if="f[1] === 'code'" v-model="st.az.form[f[0]]" clearable filterable style="width:120px">
                  <el-option v-for="o in (unitCd[f[3]] || [])" :key="o.v" :value="o.v" :label="o.v + '-' + o.zh"/>
                </el-select>
                <el-select v-else-if="f[1] === 'region'" v-model="st.az.form[f[0]]" clearable filterable remote
                  :remote-method="kw => loadRegion('unit', kw)" @focus="loadRegionOnce('unit', '')"
                  @change="id => regionPick(st.az.form, f[0], f[3], 'unit', id)" style="width:140px" placeholder="码/名检索">
                  <el-option v-for="r in regionSt.unit" :key="r.id" :label="r.id + '-' + r.label" :value="r.id"/>
                </el-select>
                <el-date-picker v-else-if="f[1] === 'date'" v-model="st.az.form[f[0]]" type="date" value-format="YYYY-MM-DD" style="width:130px"/>
                <el-input v-else v-model="st.az.form[f[0]]" :readonly="f[1] === 'ro'" style="width:120px"/>
              </el-form-item>
            </template>
            <wb-dsf-tip menu="人才派遣管理›单位基本信息管理›单位基本信息维护" page="az/a/a azaa_cont" area="单位信息" btn="新增单位信息"
              note="旧树右键菜单新增(doNew)→平铺面选行作父; aab00a=单位编号自动生成(照旧形 max+1); 保存调 PRC_单位树维护生成45位树id">
              <el-button type="primary" @click="newAz">新增单位信息</el-button>
            </wb-dsf-tip>
            <!-- 单435(2026-12-16 用户直令「暂时不用，把保存按键改成灰色不可点击」)保存键禁灰:
                 H12 修复前停用(AzCases rebuildUnitChildIndex 根语义与旧 PRC_CREATE_CHILD 相反→
                 AB01_CHILD 桶陈旧面·debug bugs/H12.md+432 排期表 §四-6·azaaOn 复活后保存腿转活)
                 查询/树浏览/展开加载/联系人全保留不动; 可逆=恢复 :disabled="!st.az.sel" 即回 413 交付形 -->
            <wb-dsf-tip menu="人才派遣管理›单位基本信息管理›单位基本信息维护" page="az/a/a azaa_cont" area="单位信息" btn="保存"
              note="REQ-azaa_cont-ab01Store-Update→azaaService.update→saveUnitTree(调 PRC_CREATE_CHILD 族); 单435(2026-12-16 用户直令「暂时不用」)禁灰: H12 修复前停用(桶陈旧面·432 排期表 §四-6)·查询/浏览/联系人全保留·可逆">
              <el-button type="success" disabled @click="saveAz">保存</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›单位基本信息管理›单位基本信息维护" page="az/a/a azaa_cont" area="单位信息" btn="联系人"
              note="弹窗: ab07Store 查询+doSave(saveContact)">
              <el-button :disabled="!st.az.sel" @click="loadContacts('azaa')">联系人</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›单位基本信息管理›单位基本信息维护" page="az/a/a azaa_cont" area="单位信息" btn="附件管理"
              note="未接线: 附件上传域无后端通道">
              <el-button disabled>附件管理</el-button>
            </wb-dsf-tip>
          </el-form>
          <el-dialog title="单位联系人" v-model="st.az.c.open" width="640px" append-to-body>
            <!-- 单455 批A1: append-to-body=azab 面联系人维护复用本弹窗(st.az.c.src 分流)跨 pane
                 可见(azad det dialog 同款先例·EP dialog 原位渲染随父 pane 显隐之坑) -->
            <el-table :data="st.az.c.rows" size="small" border max-height="200" highlight-current-row
                      @current-change="r=>{st.az.c.sel=r; st.az.c.form={}; ['aab071','aac003','aab072','aab078'].forEach(c=>st.az.c.form[c]=r&&r[c]!=null?String(r[c]):'')}">
              <!-- 单468 批5: aab071/aab078 注册 fmtCol(azaa_dialog_contact.jsp:68/:120 div+CL 复归=一致) -->
              <el-table-column v-for="c in ['id','aab004','aab071','aac003','aab072','aab078']" :key="c" :formatter="fmtCol" :prop="c" :label="zh(c)" min-width="80"/>
            </el-table>
            <!-- 单468 批5: aab071/aab078 el-input→el-select(旧 contact:68/:120 下拉 widget 复归·UCMAPS
                 同源形); 三段 v-for 拆分=select/input 循环分离(census dyn 块 per 循环判 mech·同槽
                 v-if 双标签形会被 classify「any 缺翻译取严」压回缺翻译故拆·UI 域序保持)·a-b 三段
                 静态等义循环键跨段无重=零 key 冲突 -->
            <el-form inline size="small" @submit.prevent>
              <el-form-item v-for="c in ['aab071']" :key="c" :label="zh(c)">
                <el-select v-model="st.az.c.form[c]" clearable filterable style="width:120px">
                  <el-option v-for="o in (UCOPTS[c] || [])" :key="o.v" :value="o.v" :label="o.v + '-' + o.zh"/>
                </el-select></el-form-item>
              <el-form-item v-for="c in ['aac003','aab072']" :key="c" :label="zh(c)">
                <el-input v-model="st.az.c.form[c]" style="width:120px"/></el-form-item>
              <el-form-item v-for="c in ['aab078']" :key="c" :label="zh(c)">
                <el-select v-model="st.az.c.form[c]" clearable filterable style="width:120px">
                  <el-option v-for="o in (UCOPTS[c] || [])" :key="o.v" :value="o.v" :label="o.v + '-' + o.zh"/>
                </el-select></el-form-item>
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
            <el-table-column v-for="c in ['aab001','aab004','aab00a','aab998','aae005']" :key="c" :prop="c" :label="zh(c)" min-width="100"/>
            <!-- 单475 批2 可选时刻列: 同 store ab01Store 全行·固定栅最小开关形 -->
            <el-table-column v-if="st.azab.ts" prop="aae036__ts" min-width="150" show-overflow-tooltip :label="zh('aae036__ts')" :formatter="tsFmt"/>
          </el-table>
            <wb-pager :page="st.azab.page" :page-size="st.azab.pageSize" :total="st.azab.total" @change="(p, s) => loadAzab(p, s)"/>
            <el-checkbox v-model="st.azab.ts" style="margin-left:10px">时刻列</el-checkbox><!-- 单475 批2 最小开关(会话级) -->
          <el-form inline size="small" style="margin-top:6px" @submit.prevent>
            <!-- 单455 批A1: AZCOLS 十域→AZAB_FORM 26 行域序(单507 勘数 27→26·旧 azab_cont.jsp :49-:216 verbatim;
                 aab014 label=法定代表人身份证号 azab 版·qs=plain 承载申报/ro=readonly 回显) -->
            <template v-for="f in AZAB_FORM" :key="f[0]">
              <el-form-item :label="f[2]">
                <el-select v-if="f[1] === 'code'" v-model="st.azab.form[f[0]]" clearable filterable style="width:120px">
                  <el-option v-for="o in (unitCd[f[3]] || [])" :key="o.v" :value="o.v" :label="o.v + '-' + o.zh"/>
                </el-select>
                <el-select v-else-if="f[1] === 'region'" v-model="st.azab.form[f[0]]" clearable filterable remote
                  :remote-method="kw => loadRegion('unit', kw)" @focus="loadRegionOnce('unit', '')"
                  @change="id => regionPick(st.azab.form, f[0], f[3], 'unit', id)" style="width:140px" placeholder="码/名检索">
                  <el-option v-for="r in regionSt.unit" :key="r.id" :label="r.id + '-' + r.label" :value="r.id"/>
                </el-select>
                <el-date-picker v-else-if="f[1] === 'date'" v-model="st.azab.form[f[0]]" type="date" value-format="YYYY-MM-DD" style="width:130px"/>
                <el-input v-else v-model="st.azab.form[f[0]]" :readonly="f[1] === 'ro'" style="width:120px"/>
              </el-form-item>
            </template>
            <wb-dsf-tip menu="人才派遣管理›单位基本信息管理›单位基本信息变更" page="az/a/b azab_cont" area="单位基本信息变更" btn="保存"
              note="REQ-azab_cont-ab01Store-save→azabService.update→PRC_单位基本信息变更(auditUnitUpdate)">
              <el-button type="success" :disabled="!st.azab.sel" @click="saveAzab">保存</el-button>
            </wb-dsf-tip>
            <!-- 单455 批A1 交叉缺键: 联系人维护(doContact azab_cont.js:43-70 门「请先获取单位基本信息!」
                 半角叹号+复用 azaa_dialog_contact 同弹窗→新侧 st.az.c.src 分流同构弹窗) -->
            <wb-dsf-tip menu="人才派遣管理›单位基本信息管理›单位基本信息变更" page="az/a/b azab_cont" area="单位基本信息变更" btn="联系人维护(jsid_concat)"
              note="旧 doContact: 未先获取单位信息则 alert 门; 弹窗复用 azaa_dialog_contact(ab07Store)→新侧同弹窗分流域">
              <el-button :disabled="!st.azab.sel" @click="loadContacts('azab')">联系人维护</el-button>
            </wb-dsf-tip>
            <!-- 单455 批A1 交叉缺键: 清屏(jsid_reset·resetForm azab_cont.js:93-101 rowset reset+addRow
                 重绑→承载=清 form; 网格行不动·aaa031 disable 逻辑不复刻=qs 承载申报) -->
            <wb-dsf-tip menu="人才派遣管理›单位基本信息管理›单位基本信息变更" page="az/a/b azab_cont" area="单位基本信息变更" btn="清屏(jsid_reset)"
              note="旧 resetForm: rowset reset+addRow 重绑空行→承载=清表单域(网格不动)">
              <el-button @click="azabClear">清屏</el-button>
            </wb-dsf-tip>
          </el-form>
        </el-tab-pane>
        <el-tab-pane name="azad" label="单位查询">
          <el-form inline size="small" @submit.prevent>
            <!-- 单455 批A1: 查询条件 16 域(旧 azad_cont.jsp :42-:145 域序 verbatim·票面缺域 15 补齐
                 +aab004 在页保留): like×4(aab004/aab00a/aab998/aab003 sqlopera:like→__like 后缀)·
                 code×7(azadCd)·region(aab301 tree region1→region-options 承载·eq 直传)·
                 date 区间 aae036 >=起/<+止(含当日→__f{i}c/o/v ge/le+__join=and 与 __fx 并存)·
                 qs×2(aaa030/bae011 plain 承载申报·eq 直传) -->
            <el-form-item label="单位名称"><el-input v-model="st.azad.q.aab004__like" style="width:140px"/></el-form-item>
            <el-form-item label="单位编号"><el-input v-model="st.azad.q.aab00a__like" style="width:110px"/></el-form-item>
            <el-form-item label="统一社会信用代码"><el-input v-model="st.azad.q.aab998__like" style="width:150px"/></el-form-item>
            <el-form-item label="所在地区划">
              <el-select v-model="st.azad.q.aab301" clearable filterable remote
                :remote-method="kw => loadRegion('azad', kw)" @focus="loadRegionOnce('azad', '')"
                @change="id => regionPick(st.azad.q, 'aab301', null, 'azad', id)" style="width:140px" placeholder="码/名检索">
                <el-option v-for="r in regionSt.azad" :key="r.id" :label="r.id + '-' + r.label" :value="r.id"/>
              </el-select>
            </el-form-item>
            <el-form-item label="组织机构代码"><el-input v-model="st.azad.q.aab003__like" style="width:120px"/></el-form-item>
            <el-form-item v-for="c in [['aab020','经济类型'],['aab048','经营方式'],['aab054','产业类别'],['aab022','行业代码'],['aab021','隶属关系'],['aab00e','组别'],['aab019','单位性质']]" :key="c[0]" :label="c[1]">
              <el-select v-model="st.azad.q[c[0]]" clearable filterable style="width:110px">
                <el-option v-for="o in (azadCd[c[0]] || [])" :key="o.v" :value="o.v" :label="o.v + '-' + o.zh"/>
              </el-select>
            </el-form-item>
            <el-form-item label="经办日期"><el-date-picker v-model="st.azad.q.aae036_b" type="date" value-format="YYYY-MM-DD" placeholder="起" style="width:130px"/></el-form-item>
            <el-form-item label="至"><el-date-picker v-model="st.azad.q.aae036_e" type="date" value-format="YYYY-MM-DD" placeholder="止(含当日)" style="width:130px"/></el-form-item>
            <el-form-item label="险金户主键"><el-input v-model="st.azad.q.aaa030" style="width:110px"/></el-form-item>
            <el-form-item label="关联经办人"><el-input v-model="st.azad.q.bae011" style="width:110px"/></el-form-item>
            <wb-dsf-tip menu="人才派遣管理›单位基本信息管理›单位信息查询" page="az/a/d azad_cont" area="查询条件" btn="查询"
              note="只读: GET REQ-azad_cont-ab01Store-Query (ab01Store_QueryList)">
              <el-button type="primary" :loading="st.azad.busy" @click="loadAzad()">查询</el-button>
            </wb-dsf-tip>
            <!-- 单455 批A1 交叉缺键: 重置(旧 azad_cont.jsp :156 root_1_2_1_2 重置 accessKey r·
                 doReset azad_cont.js:116-126 清条件+selectChild(tab1) 强回·网格不清=注释行死支实锚) -->
            <wb-dsf-tip menu="人才派遣管理›单位基本信息管理›单位信息查询" page="az/a/d azad_cont" area="查询条件" btn="重置(root_1_2_1_2)"
              note="旧 doReset: 清查询条件+强回结果列表页签(网格数据不清=旧源 :119-121 注释行死支)">
              <el-button @click="resetAzad">重置</el-button>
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
                              <wb-cols-panel v-if="!legacyOn()" :k="'unitfile|azad/i0' + '#0'" :all="['aab001','aab004','aab019','aab013','aae004','aae005','aae006','aab301']"></wb-cols-panel>
<el-table v-if="!legSwap('unitfile|azad/i0', 0)" :data="st.azad.rows" size="small" border :height="tH(340)" highlight-current-row @current-change="azadSel">
            <!-- 单468 批5: aab019 注册 fmtCol(census 改尺3 colShow 网格载体=scan401 has_fmt 门块) -->
            <el-table-column v-for="c in colShow('unitfile|azad/i0' + '#0', ['aab001','aab004','aab019','aab013','aae004','aae005','aae006','aab301'])" :key="c" :formatter="fmtCol" :prop="c" :label="zh(c)" min-width="100"/>
          </el-table>                    
                    <wb-legacy-table v-if="legSwap('unitfile|azad/i0', 0)" :face="'unitfile|azad/i0'" :ti="0" :rows="st.azad.rows" :height="tH(340)"></wb-legacy-table>

            <wb-pager :page="st.azad.page" :page-size="st.azad.pageSize" :total="st.azad.total" @change="(p, s) => loadAzad(p, s)"/>
            </el-tab-pane>
            <el-tab-pane label="变更历史" name="2">
              <wb-cols-panel v-if="!legacyOn()" :k="'unitfile|azad/i1#0'" :all="tsAll('unitfile|azad/i1#0', AZAD_AB06_COLS.map(c => c[0]))" :def="AZAD_AB06_COLS.map(c => c[0])"></wb-cols-panel>
              <el-table v-if="!legSwap('unitfile|azad/i1', 0)" :data="st.azad.ab06" size="small" border height="300">
                <el-table-column v-for="c in AZAD_AB06_COLS" :key="c[0]" :prop="c[0]" :label="c[1]" min-width="110" show-overflow-tooltip/>
                <!-- 单475 可选时刻列: ab06.aae036 承载 2892/2892 非零(pretui_b1_final)·第二显示槽默认隐藏勾选即显 -->
                <el-table-column v-for="c in tsCols('unitfile|azad/i1#0', AZAD_AB06_COLS.map(c => c[0]))" :key="c" :prop="c" :label="zh(c)" min-width="150" show-overflow-tooltip :formatter="tsFmt"/>
              </el-table>
              <wb-legacy-table v-if="legSwap('unitfile|azad/i1', 0)" :face="'unitfile|azad/i1'" :ti="0" :rows="st.azad.ab06" :height="300"></wb-legacy-table>
            </el-tab-pane>
            <el-tab-pane label="联系人列表" name="3">
              <wb-cols-panel v-if="!legacyOn()" :k="'unitfile|azad/i2#0'" :all="AZAD_AB07_COLS.map(c => c[0])"></wb-cols-panel>
              <el-table v-if="!legSwap('unitfile|azad/i2', 0)" :data="st.azad.ab07" size="small" border height="300">
                <!-- 单468 批5: aab071/aab078 注册 fmtCol(azad_cont.jsp:215-216 cell+CL 复归=一致) -->
                <el-table-column v-for="c in AZAD_AB07_COLS" :key="c[0]" :formatter="fmtCol" :prop="c[0]" :label="c[1]" min-width="110" show-overflow-tooltip/>
              </el-table>
              <wb-legacy-table v-if="legSwap('unitfile|azad/i2', 0)" :face="'unitfile|azad/i2'" :ti="0" :rows="st.azad.ab07" :height="300"></wb-legacy-table>
            </el-tab-pane>
          </el-tabs>
          <el-dialog v-model="st.azad.det.open" title="单位基本信息查询--详细" width="720px" append-to-body>
            <el-descriptions :column="2" border size="small">
              <!-- 单468 批5: 七 D 字段(aab019/020/048/054/022/021/023)经 detVal 显示码表名(旧 azad_cont
                   form 六 div+CL+azad_dialog_detail:199 readonly div+CL 复归=一致·其余 18 域未注册原值直显零变) -->
              <el-descriptions-item v-for="c in AZAD_DET_COLS" :key="c[0]" :label="c[1]">{{ detVal(st.azad.det.row[c[0]], c[0]) }}</el-descriptions-item>
            </el-descriptions>
            <template #footer>
              <el-button @click="st.azad.det.open = false">关闭</el-button>
            </template>
          </el-dialog>
        </el-tab-pane>
        <el-tab-pane name="azbc" label="个人信息查询">
          <!-- 单433 子波1 复活叶 azbc(旧 az/b/c azbc_cont): 13 条件(基础 9+高级 4 区间行
               doAdvanced 默认收起=旧 init 自调用同态)+tab1 结果列表/tab2 变更记录(旧 jsp
               :171/:237 verbatim)+首列 aac002 链接详细弹窗(doFormatter :217→showDetail :250);
               QuickSearch 单位/部门双腿(:74-:88)不复刻=申报; 信封打印 LODOP 缺位 disabled
               (azad 先例形·旧 doPrint :280 门 :293); 死候选 azbc_dialog_detail.jsp+
               azbc_dialog_ysda.jsp(一生档案 yisheng display:none 不可达)=死 UI 不搬申报 -->
          <div class="kv">个人基本信息查询(只读): 旧 azbc 查询条件直传(身份证/姓名 like·余 eq·高级=出生日期/经办日期区间); 结果列表首列身份证可点开详细(5 组 52 域只读); 变更记录页签=AC06 变更留痕(需先选中一行)。旧 QuickSearch 单位/部门联动腿与信封打印(LODOP)未迁=如实挂账。</div>
          <el-form inline size="small" @submit.prevent>
            <el-form-item label="公民身份号码"><el-input v-model="st.azbc.q.aac002" style="width:150px" @keyup.enter="loadAzbc()"/></el-form-item>
            <el-form-item label="姓名"><el-input v-model="st.azbc.q.aac003" style="width:110px" @keyup.enter="loadAzbc()"/></el-form-item>
            <el-form-item label="性别"><el-input v-model="st.azbc.q.aac004" style="width:70px"/></el-form-item>
            <el-form-item label="户口性质"><el-input v-model="st.azbc.q.aac009" style="width:70px"/></el-form-item>
            <el-form-item label="文化程度"><el-input v-model="st.azbc.q.aac011" style="width:70px"/></el-form-item>
            <el-form-item label="员工号"><el-input v-model="st.azbc.q.aae00b" style="width:90px" @keyup.enter="loadAzbc()"/></el-form-item>
            <el-form-item label="招工性质"><el-input v-model="st.azbc.q.aac013" style="width:70px"/></el-form-item>
            <el-form-item label="用工性质"><el-input v-model="st.azbc.q.aae00p" style="width:70px"/></el-form-item>
            <el-form-item label="居住所在地区划"><el-input v-model="st.azbc.q.aab301" style="width:110px"/></el-form-item>
            <wb-dsf-tip menu="人才派遣管理›员工管理›个人基本信息查询" page="az/b/c azbc_cont" area="查询条件" btn="查询"
              note="GET REQ-azbc_cont-ac01Store-Query (ac01Store_QueryList 52 列); 空条件门=旧 :215「至少选择一个查询条件！」verbatim">
              <el-button type="primary" :loading="st.azbc.busy" @click="loadAzbc()">查询</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›员工管理›个人基本信息查询" page="az/b/c azbc_cont" area="查询条件" btn="高级查询"
              note="旧 doAdvanced(:136-:141) hideTableRows([3,4,5]) 收展出生日期/经办日期区间行·init 自调用=默认收起">
              <el-button @click="azbcAdv">{{ st.azbc.advOpen ? "收起高级" : "高级查询" }}</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›员工管理›个人基本信息查询" page="az/b/c azbc_cont" area="查询条件" btn="重置"
              note="旧 doReset(:143-:157) 清条件+清网格">
              <el-button @click="resetAzbc">重置</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›员工管理›个人基本信息查询" page="az/b/c azbc_cont" area="查询条件" btn="信封打印(jsid_print)"
              note="腿内拆挂(azad 先例形): 旧 doPrint(:280-:305) 多选+PrintCenter LODOP 打印·空选门 :293「请至少选择一条个人信息进行打印!」——打印域 LODOP 基建缺位=挂账候后续波次">
              <el-button disabled>信封打印</el-button>
            </wb-dsf-tip>
          </el-form>
          <el-form v-if="st.azbc.advOpen" inline size="small" @submit.prevent>
            <el-form-item label="出生日期"><el-input v-model="st.azbc.q.aac006_b" placeholder="起" style="width:110px"/></el-form-item>
            <el-form-item label="至"><el-input v-model="st.azbc.q.aac006_e" placeholder="止(含当日)" style="width:110px"/></el-form-item>
            <el-form-item label="经办日期"><el-input v-model="st.azbc.q.aae036_b" placeholder="起" style="width:110px"/></el-form-item>
            <el-form-item label="至"><el-input v-model="st.azbc.q.aae036_e" placeholder="止(含当日)" style="width:110px"/></el-form-item>
          </el-form>
          <el-tabs v-model="st.azbc.tab" :before-leave="azbcGate" @tab-change="azbcTab">
            <el-tab-pane label="结果列表" name="1">
              <el-table :data="st.azbc.rows" size="small" border :height="tH(340)" highlight-current-row @current-change="azbcSel">
                <el-table-column v-for="c in AZBC_COLS" :key="c[0]" :prop="c[0]" min-width="95" show-overflow-tooltip>
                  <template #header>{{ c[1] }}</template>
                  <template #default="{ row }">
                    <span v-if="c[0] === 'aac002'" style="color:#409eff;cursor:pointer" @click="azbcDetOpen(row)">{{ row.aac002 }}</span>
                    <span v-else>{{ row[c[0]] == null ? "" : row[c[0]] }}</span>
                  </template>
                </el-table-column>
              </el-table>
              <wb-pager :page="st.azbc.page" :page-size="st.azbc.pageSize" :total="st.azbc.total" @change="(p, s) => loadAzbc(p, s)"/>
            </el-tab-pane>
            <el-tab-pane label="变更记录" name="2">
              <el-table :data="st.azbc.ac06" size="small" border height="300">
                <el-table-column v-for="c in AZBC_AC06_COLS" :key="c[0]" :prop="c[0]" :label="c[1]" min-width="110" show-overflow-tooltip/>
              </el-table>
            </el-tab-pane>
          </el-tabs>
          <el-dialog v-model="st.azbc.det.open" title="个人基本信息查询--详细" width="1000px" top="3vh" append-to-body>
            <el-descriptions v-for="(fs, name) in AZBC_DET" :key="name" :title="name" :column="3" border
              size="small" style="margin-bottom:10px">
              <el-descriptions-item v-for="f in fs" :key="f[0]" :label="f[1]">
                {{ st.azbc.det.row[f[0]] == null || st.azbc.det.row[f[0]] === "" ? "—" : st.azbc.det.row[f[0]] }}
              </el-descriptions-item>
            </el-descriptions>
            <template #footer>
              <el-button @click="st.azbc.det.open = false">关闭</el-button>
            </template>
          </el-dialog>
        </el-tab-pane>
        <el-tab-pane key="azba" name="azba" label="员工档案变更(azba)">
          <div class="kv">azba/azbb/azbd 同族一次表单化(桥单 104): 个人基本信息变更 changeJbxx→AC01/TC90/TC90_LIST 留痕; 查询后编辑保存。单345 扩面: 三页签(tab1 个人基本信息/tab2 教育背景/tab3 工作简历·旧 jsp title verbatim)+删除腿(铁律8 逻辑删·bae_void)+导入弹窗壳(候查挂账)+jybj/gzjl 弹窗(承载形变)。旧 page_init :33-34 removeChild tab2/tab3=旧运行态 tab 族不可达死支实锚, 新侧建面激活=有意差异申报候追认。【单357 翻案】346 裁③「建面激活」翻案改裁门关形(用户 2026-12-12 终裁「复刻锚=运行态·没有特殊情况」): tab2/tab3 默认不渲染(azba.tabsOn=false 休眠·与旧运行态精确一致=页签栏仅存「个人基本信息」), 代码全保留=旧侧 tab2addButtonEvent 等在而不可达镜像, 复活=改一处 flag; 旧源实锚勘正=removeChild 实在 page_init :30-31(:33-34 系 346 行号微漂·已在 346 验收追记备案)</div>
          <el-form inline style="margin-top:8px" @submit.prevent>
            <el-form-item label="检索">
              <el-select v-model="azba.field" style="width:110px">
                <el-option value="aac003" label="姓名"/>
                <el-option value="aac002" label="身份证"/>
              </el-select>
              <el-input v-model="azba.q" placeholder="前缀, 如: 张UAT" style="width:180px" @keyup.enter="azbaSearch"/>
              <el-button type="primary" size="small" :loading="azba.busy" @click="azbaSearch">查询</el-button>
            </el-form-item>
          </el-form>
          <el-tabs v-model="azba.tab" :before-leave="azbaGate" @tab-change="azbaTab">
            <el-tab-pane label="个人基本信息" name="1">
          <el-form v-if="azba.row" label-width="150px" @submit.prevent>
            <!-- 单455 批A1: 9 域孤例→54 域五组(旧 azba_cont.jsp :34-:472 五 FieldSet 域序 verbatim·
                 label 旧文案 verbatim)。现有域绑定原样并入: aac003/aac002 disabled(键域锁定照旧)·
                 cab299/aac013/aae00p/aae00r plain(降级伴生不修=护栏)·aac009 plain(候裁: store
                 nullable=false 而 271 五枚门不含=widget 级口径·不入本批勿扩修)·aac010 独立域插
                 aab301 后(批A2 裁④复刻耦合: region pick 写 aac010=区划名称文本+input readonly 化
                 ——旧 azba_cont.jsp :222 树 meta label:'aac010'+ComboBoxTree _updateRow :481 链,
                 考据件 aab301_aac010_onselect_考据.md)。tree×2 职业(aca111 zjworktype/aac014 zwtype 字典件缺位)=plain 承载申报。
                 ro×8: age/aac004/aac006/aac010(裁④)/aae00b/aae019/aae020/aae036。必录门+3(aac005/aac011/aae006
                 store nullable=false·271 ⑧' 同形=[label]校验未通过 前置不发请求)。region×2:
                 aab299 region_000 无 prefix label bab305 同写/aab301 region_22 prefix=22 label
                 aac010 同写(裁④复刻耦合·azaa/azab aaa021 不动)。QS 基本信息查询=root_1_2 检索区既有 aac002/aac003 承载照旧 -->
            <el-divider content-position="left">基本信息</el-divider>
            <el-row>
              <el-col :span="8"><el-form-item label="公民身份号码"><el-input v-model="azba.row.aac002" :disabled="azba.row.aac001 != null"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="姓名"><el-input v-model="azba.row.aac003" :disabled="azba.row.aac001 != null"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="年龄"><el-input v-model="azba.row.age" readonly/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="性别"><el-select v-model="azba.row.aac004" disabled style="width:100%"><el-option v-for="o in (azba.fcodes.aac004 || [])" :key="o.v" :value="o.v" :label="o.v + '-' + o.zh"/></el-select></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="民族"><el-select v-model="azba.row.aac005" clearable filterable style="width:100%"><el-option v-for="o in (azba.fcodes.aac005 || [])" :key="o.v" :value="o.v" :label="o.v + '-' + o.zh"/></el-select></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="出生日期"><el-date-picker v-model="azba.row.aac006" type="date" value-format="YYYY-MM-DD" readonly style="width:100%"/></el-form-item></el-col>
              <!-- 单468 批5: 四字段 el-input→el-select(fcodes 同源形·旧 azba_cont:90/:392/:398/:404
                   div+CL 下拉 widget 复归=f9 六裁①⑥·保存校验/必录门零涉 widget 级口径·placeholder
                   调试残留随 select 化 drop=兄弟字段同形) -->
              <el-col :span="8"><el-form-item label="户口性质"><el-select v-model="azba.row.aac009" clearable filterable style="width:100%"><el-option v-for="o in (azba.fcodes.aac009 || [])" :key="o.v" :value="o.v" :label="o.v + '-' + o.zh"/></el-select></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="政治面貌"><el-select v-model="azba.row.aac024" clearable filterable style="width:100%"><el-option v-for="o in (azba.fcodes.aac024 || [])" :key="o.v" :value="o.v" :label="o.v + '-' + o.zh"/></el-select></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="健康状况"><el-select v-model="azba.row.aac033" clearable filterable style="width:100%"><el-option v-for="o in (azba.fcodes.aac033 || [])" :key="o.v" :value="o.v" :label="o.v + '-' + o.zh"/></el-select></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="婚姻状况"><el-select v-model="azba.row.aac017" clearable filterable style="width:100%"><el-option v-for="o in (azba.fcodes.aac017 || [])" :key="o.v" :value="o.v" :label="o.v + '-' + o.zh"/></el-select></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="联系电话"><el-input v-model="azba.row.aae005" placeholder="aae005"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="参加工作时间"><el-date-picker v-model="azba.row.aac007" type="date" value-format="YYYY-MM-DD" style="width:100%"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="手机号"><el-input v-model="azba.row.aae00c" placeholder="aae00c·必录"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="邮箱"><el-input v-model="azba.row.aae00d" placeholder="aae00d"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="传真"><el-input v-model="azba.row.aae00e" placeholder="aae00e"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="qq号码"><el-input v-model="azba.row.aae00f" placeholder="aae00f"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="微信号"><el-input v-model="azba.row.aae00g" placeholder="aae00g"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="邮编"><el-input v-model="azba.row.aae008" placeholder="aae008"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="是否困难户"><el-select v-model="azba.row.atc90r" clearable filterable style="width:100%"><el-option v-for="o in (azba.fcodes.atc90r || [])" :key="o.v" :value="o.v" :label="o.v + '-' + o.zh"/></el-select></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="是否有残疾证"><el-select v-model="azba.row.acc029" clearable filterable style="width:100%"><el-option v-for="o in (azba.fcodes.acc029 || [])" :key="o.v" :value="o.v" :label="o.v + '-' + o.zh"/></el-select></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="残疾证号码"><el-input v-model="azba.row.acc030" placeholder="acc030"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="就业创业证号"><el-input v-model="azba.row.acc0m1" placeholder="acc0m1"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="原就业援助证号"><el-input v-model="azba.row.aae00n" placeholder="aae00n"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="原户籍所在地">
                <el-select v-model="azba.row.aab299" clearable filterable remote :remote-method="kw => loadRegion('ba299', kw)" @focus="loadRegionOnce('ba299', '')" @change="id => regionPick(azba.row, 'aab299', 'bab305', 'ba299', id)" style="width:100%" placeholder="码/名检索">
                  <el-option v-for="r in regionSt.ba299" :key="r.id" :label="r.id + '-' + r.label" :value="r.id"/>
                </el-select></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="籍贯"><el-input v-model="azba.row.aac025" placeholder="aac025"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="现户籍所在地"><el-input v-model="azba.row.cab299" placeholder="cab299·必录"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="居住所在地区划">
                <el-select v-model="azba.row.aab301" clearable filterable remote :remote-method="kw => loadRegion('ba301', kw, '22')" @focus="loadRegionOnce('ba301', '', '22')" @change="id => regionPick(azba.row, 'aab301', 'aac010', 'ba301', id)" style="width:100%" placeholder="码/名检索">
                  <el-option v-for="r in regionSt.ba301" :key="r.id" :label="r.id + '-' + r.label" :value="r.id"/>
                </el-select></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="居住地址"><el-input v-model="azba.row.aac010" readonly placeholder="aac010(aab301 选区划自动带出=批A2 裁④复刻耦合)"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="现居住地详细地址"><el-input v-model="azba.row.aae006" placeholder="aae006·必录"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="家庭详细地址"><el-input v-model="azba.row.aae007" placeholder="aae007"/></el-form-item></el-col>
            </el-row>
            <el-divider content-position="left">学历信息</el-divider>
            <el-row>
              <el-col :span="8"><el-form-item label="文化程度"><el-select v-model="azba.row.aac011" clearable filterable style="width:100%"><el-option v-for="o in (azba.fcodes.aac011 || [])" :key="o.v" :value="o.v" :label="o.v + '-' + o.zh"/></el-select></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="毕业时间"><el-date-picker v-model="azba.row.aac181" type="date" value-format="YYYY-MM-DD" style="width:100%"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="所学专业"><el-input v-model="azba.row.aac182" placeholder="aac182"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="毕业学校"><el-input v-model="azba.row.aac180" placeholder="aac180"/></el-form-item></el-col>
            </el-row>
            <el-divider content-position="left">职业资格信息</el-divider>
            <el-row>
              <el-col :span="8"><el-form-item label="国家职业资格等级"><el-select v-model="azba.row.aac015" clearable filterable style="width:100%"><el-option v-for="o in (azba.fcodes.aac015 || [])" :key="o.v" :value="o.v" :label="o.v + '-' + o.zh"/></el-select></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="取得职业资格日期"><el-date-picker v-model="azba.row.aac184" type="date" value-format="YYYY-MM-DD" style="width:100%"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="职业（工种）资格"><el-input v-model="azba.row.aca111" placeholder="aca111(旧 tree zjworktype 字典件缺位=plain 承载申报)"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="取得专技资格日期"><el-date-picker v-model="azba.row.aac185" type="date" value-format="YYYY-MM-DD" style="width:100%"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="专业技术职务"><el-input v-model="azba.row.aac014" placeholder="aac014(旧 tree zwtype 字典件缺位=plain 承载申报)"/></el-form-item></el-col>
            </el-row>
            <el-divider content-position="left">用工信息</el-divider>
            <el-row>
              <el-col :span="8"><el-form-item label="职工号"><el-input v-model="azba.row.aae00a" placeholder="aae00a"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="员工号"><el-input v-model="azba.row.aae00b" readonly placeholder="aae00b"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="项目负责人"><el-input v-model="azba.row.aae00h" placeholder="aae00h"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="项目负责人手机号"><el-input v-model="azba.row.aae00i" placeholder="aae00i"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="紧急联系人"><el-input v-model="azba.row.aae00j" placeholder="aae00j"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="紧急联系人手机号"><el-input v-model="azba.row.aae00k" placeholder="aae00k"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="招工性质"><el-select v-model="azba.row.aac013" clearable filterable style="width:100%"><el-option v-for="o in (azba.fcodes.aac013 || [])" :key="o.v" :value="o.v" :label="o.v + '-' + o.zh"/></el-select></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="用工性质"><el-select v-model="azba.row.aae00p" clearable filterable style="width:100%"><el-option v-for="o in (azba.fcodes.aae00p || [])" :key="o.v" :value="o.v" :label="o.v + '-' + o.zh"/></el-select></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="是否海外人员"><el-select v-model="azba.row.aae00r" clearable filterable style="width:100%"><el-option v-for="o in (azba.fcodes.aae00r || [])" :key="o.v" :value="o.v" :label="o.v + '-' + o.zh"/></el-select></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="档案号"><el-input v-model="azba.row.aae00m" placeholder="aae00m"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="档案所在地"><el-input v-model="azba.row.aae009" placeholder="aae009"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="银行账户"><el-input v-model="azba.row.bbb001" placeholder="bbb001"/></el-form-item></el-col>
            </el-row>
            <el-divider content-position="left">经办信息</el-divider>
            <el-row>
              <el-col :span="8"><el-form-item label="备注"><el-input v-model="azba.row.aae013" placeholder="aae013"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="经办人"><el-input v-model="azba.row.aae019" readonly placeholder="aae019"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="经办机构"><el-input v-model="azba.row.aae020" readonly placeholder="aae020"/></el-form-item></el-col>
              <el-col :span="8"><el-form-item label="经办日期"><el-date-picker v-model="azba.row.aae036" type="date" value-format="YYYY-MM-DD" readonly style="width:100%"/></el-form-item></el-col>
            </el-row>
            <el-form-item>
              <wb-dsf-tip menu="人才派遣管理›员工管理›个人基本信息变更" page="az/b/a azba_cont" area="基本信息变更" btn="保存"
                note="REQ-azba_cont-ac01Store-Save→AzbaService.changeJbxx(整行 update 通道)">
                <el-button type="primary" :loading="azba.saving" @click="azbaSave">保存变更</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="人才派遣管理›员工管理›个人基本信息变更" page="az/b/a azba_cont" area="基本信息变更" btn="删除(jsid_del)"
                note="旧 doDelAc01(:56-97): TC90 checkIsHave 门「该人员已经签订了派遣协议，不能删除基本信息！」+confirm「该操作不能回退，确定删除该人员信息？」verbatim+REQ-e6b5df95 删除链→铁律8 逻辑删(bae_void='1'·337 先例形)+删后模板行预填">
                <el-button type="danger" :loading="azba.busy" @click="azbaDel">删除</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="人才派遣管理›员工管理›个人基本信息变更" page="az/b/a azba_cont" area="基本信息变更" btn="导入(jsid_imp)"
                note="旧 doImport(:145-155): imp 弹窗「个人基本信息导入」550×800。新侧弹窗壳+导入/校验/提交置禁用态=导入引擎通路候查挂账(ac01_bp 模板在册但 /import/sys 引擎通道未验证·I037 先例形勿径跳)">
                <el-button @click="azbaImport">导入</el-button>
              </wb-dsf-tip>
            </el-form-item>
          </el-form>
          <div v-else class="kv">先检索并载入员工行</div>
            </el-tab-pane>
            <el-tab-pane v-if="azba.tabsOn" label="教育背景" name="2">
              <div style="margin-top:4px">
                <wb-dsf-tip menu="人才派遣管理›员工管理›个人基本信息变更" page="az/b/a azba_cont" area="tab2 教育背景" btn="新增(tab2add)"
                  note="旧 tab2addButtonEvent(:352-370): 弹窗 azba_dialog_jybj「教育背景」500×800+initNullValue 模板(aae019/aae020/aae036)→REQ-azba_dialog_jybj_save">
                  <el-button type="primary" size="small" @click="azbaDlgOpen('jybj')">新增</el-button>
                </wb-dsf-tip>
                <wb-dsf-tip menu="人才派遣管理›员工管理›个人基本信息变更" page="az/b/a azba_cont" area="tab2 教育背景" btn="删除(tab2del)"
                  note="旧 tab2delButtonEvent(:385-404): 空选门「请选择要删除的数据！」+deleteSelectedRows+同码 REQ-azba_cont-ac01Store-Save(body store=ac0dStore)+重查+「删除成功！」verbatim; ac0d 物理删=旧基类通用删忠实(列改造候选记清单后续波次)">
                  <el-button type="danger" size="small" @click="azbaTabDel('jybj')">删除</el-button>
                </wb-dsf-tip>
              </div>
              <el-table :data="azba.d0" size="small" border height="300" style="margin-top:4px"
                @selection-change="rows => azba.sel0 = rows">
                <el-table-column type="selection" width="42"/>
                <el-table-column v-for="c in AZBA_D0_COLS" :key="c[0]" :prop="c[0]" :label="c[1]" min-width="110" show-overflow-tooltip
                  :formatter="AZBA_CODE_CATS[c[0]] ? azbaFmt(AZBA_CODE_CATS[c[0]]) : undefined"/>
              </el-table>
            </el-tab-pane>
            <el-tab-pane v-if="azba.tabsOn" label="工作简历" name="3">
              <div style="margin-top:4px">
                <wb-dsf-tip menu="人才派遣管理›员工管理›个人基本信息变更" page="az/b/a azba_cont" area="tab3 工作简历" btn="新增(tab3add)"
                  note="旧 tab3addButtonEvent(:372-383): 弹窗 azba_dialog_gzjl「工作经历」500×800+initNullValue 模板→REQ-azba_dialog_gzjl_save">
                  <el-button type="primary" size="small" @click="azbaDlgOpen('gzjl')">新增</el-button>
                </wb-dsf-tip>
                <wb-dsf-tip menu="人才派遣管理›员工管理›个人基本信息变更" page="az/b/a azba_cont" area="tab3 工作简历" btn="删除(tab3del)"
                  note="旧 tab3delButtonEvent(:406-430): 空选门「请选择要删除的数据！」+deleteSelectedRows+同码 Save(body store=ac0bStore)+重查+「删除成功！」verbatim; ac0b 物理删=旧基类通用删忠实">
                  <el-button type="danger" size="small" @click="azbaTabDel('gzjl')">删除</el-button>
                </wb-dsf-tip>
              </div>
              <el-table :data="azba.b0" size="small" border height="300" style="margin-top:4px"
                @selection-change="rows => azba.selB = rows">
                <el-table-column type="selection" width="42"/>
                <el-table-column v-for="c in AZBA_B0_COLS" :key="c[0]" :prop="c[0]" :label="c[1]" min-width="110" show-overflow-tooltip
                  :formatter="AZBA_CODE_CATS[c[0]] ? azbaFmt(AZBA_CODE_CATS[c[0]]) : undefined"/>
              </el-table>
            </el-tab-pane>
          </el-tabs>
          <!-- jybj/gzjl 弹窗(旧 azba_dialog_jybj/gzjl 500×800 承载形变: 六行三列表单→EP 两列表单·
               codelist 绑定 11+4 类同源; 按钮 保存/新增/关闭 verbatim·add1 clearUseConfirm 同款) -->
          <el-dialog v-model="azba.dlg.open" :title="azba.dlg.kind === 'jybj' ? '教育背景' : '工作经历'" width="760px" append-to-body>
            <el-form label-width="130px" @submit.prevent>
              <el-form-item v-for="f in (azba.dlg.kind === 'jybj' ? AZBA_DLG_JYBJ : AZBA_DLG_GZJL)" :key="f[0]" :label="f[1]">
                <el-select v-if="AZBA_CODE_CATS[f[0]]" v-model="azba.dlg.row[f[0]]" clearable filterable style="width:100%">
                  <el-option v-for="o in (azba.codes[f[0]] || [])" :key="o.v" :value="o.v" :label="o.v + '-' + o.zh"/>
                </el-select>
                <el-date-picker v-else-if="AZBA_DLG_DATES.includes(f[0])" v-model="azba.dlg.row[f[0]]" type="date" value-format="YYYY-MM-DD" style="width:100%"/>
                <el-input v-else v-model="azba.dlg.row[f[0]]"/>
              </el-form-item>
            </el-form>
            <template #footer>
              <el-button type="primary" :loading="azba.dlg.busy" @click="azbaDlgSave">保存</el-button>
              <el-button @click="azbaDlgAdd">新增</el-button>
              <el-button @click="azba.dlg.open = false">关闭</el-button>
            </template>
          </el-dialog>
          <!-- imp 导入弹窗壳(旧 azba_dialog_imp「个人基本信息导入」550×800): 导入/校验/提交
               三键置禁用态=导入引擎通路候查挂账(单345 勿径跳·I037 先例形) -->
          <el-dialog v-model="azba.imp" title="个人基本信息导入" width="640px" append-to-body>
            <div class="kv">导入引擎通路候查挂账: ac01_bp 模板 45 映射行在册(sys_import_mapping), 但 /import/sys 引擎在册 52 通道未含 azba/ac01_bp=模板在册引擎通路未验证, 挂账候后续波次接线(单345 I037 先例形勿径跳)</div>
            <template #footer>
              <wb-dsf-tip menu="人才派遣管理›员工管理›个人基本信息变更" page="az/b/a azba_cont" area="个人基本信息导入弹窗" btn="导入(jsid_imp)"
                note="旧 imp 弹窗三键: 导入(选文件)/校验/提交(入库); 新侧候查挂账置禁用态">
                <el-button type="primary" disabled>导入</el-button>
              </wb-dsf-tip>
              <el-button disabled>校验</el-button>
              <el-button disabled>提交</el-button>
              <el-button @click="azba.imp = false">关闭</el-button>
            </template>
          </el-dialog>
        </el-tab-pane>
      </el-tabs>
    </div>
    `,
    setup() {
      onMounted(onMountedAll);
      // 单475 可选时刻列(T3 批1): azad/i1 wire=ab06→AB06 aae036 承载 2892/2892 非零(azaa/azab 主网格
      // literal 无面板=批2·bae036 族全零承载剔除·pretui_b1_final)。默认隐藏勾选即显。
      const TS_POOL = { "unitfile|azad/i1#0": ["aae036__ts"] };
      const tsAll = (k, base) => base.concat(TS_POOL[k] || []);
      const tsCols = (k, base) => (TS_POOL[k] || []).filter(c => WB.colsOn(k, c, base));
      const tsFmt = (row, column) => { const v = row[String(column.property).slice(0, -4)]; return v ? String(v).replace("T", " ").slice(0, 19) : ""; };
      return { st, zh: WB.zh, AB_REQUIRED, AB_ZH, AZAD_AB06_COLS, AZAD_AB07_COLS, AZAD_DET_COLS, AZBC_AC06_COLS, AZBC_COLS, AZBC_DET, AZAA_FORM, AZAB_FORM, AZBA_B0_COLS, AZBA_CODE_CATS, AZBA_D0_COLS, tsAll, tsCols, tsFmt,AZBA_DLG_DATES, AZBA_DLG_GZJL, AZBA_DLG_JYBJ, AZBA_REQUIRED, AZBA_ZH, abRequiredCheck, azaaAab00aGates, azadCd, azadDetOpen, azadGate, azadLoadAb06, azadLoadAb07, azadLoadCodes, azadSel, azadTab, azba, azbaLoadFormCodes, azbcAdv, azbcDetOpen, azbcGate, azbcSel, azbcTab, azabClear, azbaDel, azbaDlgAdd, azbaDlgOpen, azbaDlgSave, azbaFmt, azbaGate, azbaImport, azbaLoad0, azbaLoadB, azbaLoadCodes, azbaNow, azbaSave, azbaSearch, azbaTab, azbaTabDel, azbaTemplate, detVal, fmtCol, loadAz, loadAzab, loadAzad, loadAzbc, loadAzbcAc06, loadContacts, loadRegion, loadRegionOnce, lxOpts, newAz, onMountedAll, onTab, pickAz, pickAzab, regionPick, regionSt, resetAzad, resetAzbc, saveAz, saveAzab, saveContact, unitCd, unitLoadCodes, UCOPTS, api };
    },
  };
})();
