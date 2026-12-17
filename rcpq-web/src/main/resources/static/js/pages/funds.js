/* 资金六叶页(单433 子波2 四叶+子波3 两叶: 旧树 人才派遣管理›资金管理 置灰叶复活·一页六签):
   tdls 到账（个人） I140 · tdld 到账（个人转账确认） I150 · tdlw 单位欠费核销 I141 ·
   tdlc 工资可发确认 I149 · tdlt 垫付申请 I145(双模式 tab) · tdlz 垫付审核 I146。
   宿主=新专页一页多签(sub=叶 code 同名, gen391 REVIVE_OVR 同批; finq 一页多叶 lx/lv 先例
   +tdla 资金组专页先例)。旧源=rainbowpq pages/td/l/{s,d,w,c,t,z}/ 全量亲读(两副本 diff
   一致), 行号锚逐键在注释。PRC 入参键=TdFinanceCases.kt/TdSettleMisc.kt 实文。
   深链 ?tab=funds&sub=tdls|tdld|tdlw|tdlc|tdlt|tdlz。
   忠实 quirk 清单(对照表同源): ①tdld doQuery1 定义两次(:50/:82) hoisting 后者胜=恒查
   atb976='1' 单位池(doCon 刷新实走单位查询) ②tdld 欠费核销 error 分支调未定义
   doTab1Query=ReferenceError 净可见=alert 后不刷新 ③tdlw doTab2Query createCondition
   ("tab1_form_1") 误引 tab1 表单(:275/:277) ④tdlw tab1 联动查询 aab004='<欠费行.atb931>'
   名称匹配(:66) ⑤tdls/qqjl/view1/view4 日期预填当前日 ⑥tdls_dialog 费用清单钮=忠实死面
   (REQ-2f6e68e5 未移植+ds 文件两副本皆缺+8091 td/l/ 族 404·tdlt doView1 :34-57 同实开
   该弹窗=quirk⑥ 同族三现) ⑦tdlc doTab3Com 变量名 aae002 实取行 atc931(:306) ⑧atb971
   列挂 lemis_codelist_atc937 码表(tdls/tdld 网格)。
   子波3 增四 quirk: ⑨tdlt doDel/doDel2 PRC error 支调未定义 doCheckSelect(indexs)/
   doCheckSelect3(indexs)=ReferenceError→净可见=alert 后不刷新(tdlt_cont.js:196/:317;
   成功支 :203/:324 直传 grid_1/grid_3 选中序=语义刷新) ⑩tdlt doMod2 onComplete 误调
   doCheckSelect(跨 tab·应 doCheckSelect3·:293)=tab2 修改保存后网格不刷新 ⑪tdlt tab2
   弹窗 flag=M alert(atb980) 调试残留净可见(tdlt_dialog_tab2_addmodify.js:9·忠实复刻)
   ⑫tdlz doCancel confirm 文案与 doConfirm 同串「请确认审核通过选中垫付信息?」=复制残留
   (tdlz_cont.js:75 vs :34·半角问号 verbatim)。
   I065 护栏(单433 子波3): 垫付清欠族 PRC 串联腿=PKG_财务.PRC_单位垫付申请(atb960+aae011)/
   PRC_垫付信息删除(atb980)/PRC_单位垫付审核(atb980 串+flag+aae011)——候 I065 单列, 门与
   参数腿照验实装(Handler=TdFinanceCases.kt :619/:712/:651 实文), 探针实弹到 confirm 层即停
   (断文案→取消→零 PRC POST·串联实弹留申报候单)。
   通道形变申报族: 旧 setPageSize(-1) 全量→新 200/页服务端分页; 旧 '<+'(DataStore
   vts+86400000 再'<')→新 lt(+1day) 同义转译(money.js 先例式); AAE002 码表 PG aa10 零行=
   码表缺→tdlz 网格 aae002 列原值直显(333 先例申报); 弹窗关闭路径 onComplete 刷新收窄为
   保存成功后刷新(同末态申报)。 */
(() => {
  const { ref, reactive, onMounted } = Vue;
  const { ElMessage, ElMessageBox } = ElementPlus;
  const { api } = WB;

  // ── 日期助手(money.js 同式): '<+'=至日含当日→DataStore.js:203-205 vts+1day 再'<' ──
  const _dstr = (d) => d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0")
    + "-" + String(d.getDate()).padStart(2, "0");
  const _dplus = (s) => { const e = new Date(s); e.setDate(e.getDate() + 1); return _dstr(e); };
  const _now = () => { // lemis.util.getCurrentDBTime() 等价(yyyy-MM-dd HH:mm:ss)
    const d = new Date(), p = (n) => String(n).padStart(2, "0");
    return _dstr(d) + " " + p(d.getHours()) + ":" + p(d.getMinutes()) + ":" + p(d.getSeconds());
  };
  const _ym = () => { // unieap.dateFormat(now,'yyyyMM') 等价(费用清单月/发放年月预填)
    const d = new Date();
    return String(d.getFullYear()) + String(d.getMonth() + 1).padStart(2, "0");
  };

  // ── 码表(ATC937=工资发放次数·tdls/tdld 网格 atb971 列挂此码表 quirk⑧+表单 select;
  //    ATC8M3=工资状态·tdlc tab2/3 表单 select) ──
  const c937 = reactive({ opts: [] });
  api.codes("ATC937").then(a => c937.opts = (a || []).map(it => {
    const i = it.indexOf("-"); return { v: i < 0 ? it : it.slice(0, i), zh: i < 0 ? it : it.slice(i + 1) };
  })).catch(() => {});
  const c83 = reactive({ opts: [] });
  api.codes("ATC8M3").then(a => c83.opts = (a || []).map(it => {
    const i = it.indexOf("-"); return { v: i < 0 ? it : it.slice(0, i), zh: i < 0 ? it : it.slice(i + 1) };
  })).catch(() => {});
  // ── 子波3 码表四族(ATB96Z 已在册直用·ATB982/AAE114 白名单本批扩面·AAE119 已在册;
  //    ATB982=垫付项目 10/20/90·AAE114=审核标识 0/1/2·PG aa10 实拍各 3 行 2026-12-16) ──
  const c96z = reactive({ opts: [] });
  api.codes("ATB96Z").then(a => c96z.opts = (a || []).map(it => {
    const i = it.indexOf("-"); return { v: i < 0 ? it : it.slice(0, i), zh: i < 0 ? it : it.slice(i + 1) };
  })).catch(() => {});
  const c982 = reactive({ opts: [] });
  api.codes("ATB982").then(a => c982.opts = (a || []).map(it => {
    const i = it.indexOf("-"); return { v: i < 0 ? it : it.slice(0, i), zh: i < 0 ? it : it.slice(i + 1) };
  })).catch(() => {});
  const c114 = reactive({ opts: [] });
  api.codes("AAE114").then(a => c114.opts = (a || []).map(it => {
    const i = it.indexOf("-"); return { v: i < 0 ? it : it.slice(0, i), zh: i < 0 ? it : it.slice(i + 1) };
  })).catch(() => {});
  const a119 = reactive({ opts: [] });
  api.codes("AAE119").then(a => a119.opts = (a || []).map(it => {
    const i = it.indexOf("-"); return { v: i < 0 ? it : it.slice(0, i), zh: i < 0 ? it : it.slice(i + 1) };
  })).catch(() => {});
  function c937fmt(row) { // 码表挂金额列 quirk⑧: 码中→显 label·码外→原值(旧 codelist 渲染语义)
    const v = row.atb971;
    if (v == null || v === "") return "";
    const hit = c937.opts.find(o => o.v === String(v));
    return hit ? hit.zh : String(v);
  }
  const CFMT = { atc937: c937, atb96z: c96z, atb982: c982, aae114: c114, aae119: a119 };
  function cfmt(row, col) { // 子波3 网格码表列渲染(quirk⑧ 同式·列名派发): 码中→label·码外→原值
    const v = row[col];
    if (v == null || v === "") return "";
    const obj = CFMT[col];
    const hit = obj && obj.opts.find(o => o.v === String(v));
    return hit ? hit.zh : String(v);
  }

  // ── 弹窗助手(旧 MessageBox.confirm/alert 同模态) ──
  const confirmBox = (msg) => ElMessageBox.confirm(msg, "提示信息",
    { confirmButtonText: "确定", cancelButtonText: "取消", type: "warning" });
  const alertBox = (msg) => ElMessageBox.alert(msg, "提示信息", { confirmButtonText: "确定" });

  // ── 捞人弹窗(special.js b06QpSearch 同 REQ 同店: QS v_tc90_tb90_tb93
  //    aac002/aac003 LIKE or·sort atc900 asc·leader 门在 REQ 数据源侧同旧 setBindingVars) ──
  const qp = reactive({ open: false, kw: "", rows: [], busy: false, target: "" });
  function qpOpen(t) { qp.target = t; qp.open = true; qp.kw = ""; qp.rows = []; }
  function qpSearch() { // special.js b06QpSearch 同式(QuickSearchConfig :3071 实文)
    const kw = (qp.kw || "").trim();
    qp.busy = true;
    api.iquery("REQ-122962a54ee5478cbbbd24ec79bbafb8", {
      store: "v_tc90_tb90_tb93Store",
      __f0c: "aac002", __f0o: "like", __f0v: kw, __f1c: "aac003", __f1o: "like", __f1v: kw,
      __join: "or", sort: "atc900", order: "asc", pageSize: "30",
    }).then(r => {
      qp.rows = r.rows || []; qp.busy = false;
      if (!qp.rows.length) ElMessage.warning("未检索到人员信息");
    }).catch(e => { ElMessage.error(e.message); qp.busy = false; });
  }
  function qpPick(row) { // 十字段带回(special.js b06QpPick=旧 qsSelectAac002 同集)→
    // 旧两叶 doSelectForm1(s :16-28)/doSelectForm(d :23-35) 拿 atc900 后都再查
    // v_tc90_tb90_tb93Store(本叶 REQ·s=b7354c94/d=015f91b9)取规范人行再 bind——照搬重查形;
    // s 支 bind 后 doQuery1 自动查(:26)/d 支 bind 后不查(:32 doQuery1 注释掉)
    qp.open = false;
    const leaf = qp.target === "s" ? st.s : st.d;
    const req = qp.target === "s" ? "REQ-b7354c94da6043f5ab81aa7cabaeeb3f" : "REQ-015f91b9bd9a43aebab9994964a7fc8b";
    leaf.rows = []; leaf.sel = []; // resetForm1 形: grid 清空(人后续 bind)
    api.iquery(req, { store: "v_tc90_tb90_tb93Store",
      __fx: JSON.stringify([{ c: "atc900", o: "eq", v: String(row.atc900) }]), pageSize: "1", page: "1" })
      .then(r => {
        const pr = (r.rows || [])[0];
        if (!pr) { ElMessage.warning("未检索到该人员档案行(atc900=" + row.atc900 + ")"); return; }
        const tgt = qp.target === "s" ? st.s.person : st.d.person;
        Object.keys(tgt).forEach(k => delete tgt[k]);      // bind=整行替换(旧 form_1.bind(row0))
        Object.assign(tgt, pr);
        if (qp.target === "s") sQuery(); // tdls 自动查(tdld 不查·:32)
      }).catch(e => ElMessage.error(e.message));
  }
  const needPerson = (p) => !p || p.atc900 == null || p.atc900 === "";

  const st = reactive({
    sub: "tdls",
    // ═══ tdls 到账（个人）(td/l/s) ═══
    s: { person: {}, rows: [], sel: [], busy: false, page: 1, pageSize: 200, total: 0,
         dlg: { open: false, atb971: null, atb974: "", aae013: "", busy: false } },
    // ═══ tdld 到账（个人转账确认）(td/l/d) ═══
    d: { person: {}, q2: { d1: "", d2: "", aab004: "" }, rows: [], sel: [], busy: false,
         page: 1, pageSize: 10, total: 0,
         hx: { open: false, g1: [], g1sel: null, g2: [], g2sel: [], busy: false },
         qq: { open: false, d1: "", d2: "", rows: [], sel: null, busy: false, page: 1, total: 0 } },
    // ═══ tdlw 单位欠费核销(td/l/w·双模式 tab) ═══
    w: { tab: "1",
         t1: { q1: { aae002: "", atb931: "", atb96z: "", d1: "", d2: "", aab004: "" },
               q2: { d1: "", d2: "", aab004: "" },
               g1: [], g1sel: [], g2: [], g2sel: [], b1: false, b2: false,
               p1: 1, p2: 1, t1: 0, t2: 0 },
         t2: { q2: { d1: "", d2: "", aab004: "" },
               g1: [], g1sel: [], g2: [], g2sel: null, b1: false, b2: false,
               p1: 1, p2: 1, t1: 0, t2: 0 },
         ycx: { open: false, atb970: null, atb9a1: null, aae013: "", busy: false },
         h1: { open: false, d1: "", d2: "", aab004: "", rows: [], sel: null, busy: false, page: 1, total: 0 },
         h4: { open: false, d1: "", d2: "", dzzt: "", rows: [], sel: null, busy: false, page: 1, total: 0 } },
    // ═══ tdlc 工资可发确认(td/l/c·三 tab) ═══
    c: { tab: "1",
         t1: { q1: { d1: "", d2: "", atb96z: "", atb931: "", aae002: "", atc937: "", aae019: "", atb96y: "0" },
               f2: { atc8g7: "" },
               rows: [], sel: [], busy: false, page: 1, pageSize: 10, total: 0,
               rep: { open: false, src: "", row: null } },
         t2: { q1: { atc8g7: "", aae019: "", atc8m3: "", d1: "", d2: "", atb931: "", atc931: "", atc937: "" },
               rows: [], sel: [], busy: false, page: 1, pageSize: 10, total: 0,
               det: { open: false, rows: [], busy: false } },
         t3: { q1: { atc8g7: "", aae019: "", atc8m3: "", d1: "", d2: "", atb931: "", atc931: "", atc937: "" },
               rows: [], sel: [], busy: false, page: 1, pageSize: 10, total: 0,
               det: { open: false, rows: [], busy: false } },
         qq: { open: false, rows: [], busy: false, row: null, page: 1, total: 0 },
         df: { open: false, rows: [], busy: false, row: null, page: 1, total: 0 } },
    // ═══ tdlt 垫付申请(td/l/t·双模式 tab·单433 子波3) ═══
    t: { tab: "1",
         // tab1 费用核算后垫付: form_1 三条件(:34-67)+grid_1 单选(行点联动 grid_2)+grid_2 单选
         q1: { aae002: "", atb931: "", atc937: "" },
         g1: [], g1sel: null, g2: [], g2sel: null, b1: false, b2: false, p1: 1, p2: 1, t1: 0, t2: 0,
         // tab2 费用核算前垫付: form_2 单条件(:123-146)+grid_3 单选(联动 grid_4)+grid_4 单选
         q2: { atb931: "" },
         g3: [], g3sel: null, g4: [], g4sel: null, b3: false, b4: false, p3: 1, p4: 1, t3: 0, t4: 0,
         // tab1 弹窗(tdlt_dialog_addmodify·五域: atb981/aae013 可编+aae019/020/aae036 只读)
         dlg: { open: false, flag: "A", atb960: null, atb980: null, atb981: null, aae013: "",
                aae019: "", aae020: "", aae036: "", busy: false },
         // tab2 弹窗(tdlt_dialog_tab2_addmodify·六域: +aae002 费用年月可编)
         dlg2: { open: false, flag: "A", atb930: null, atb980: null, atb981: null, aae002: "",
                 aae013: "", aae019: "", aae020: "", aae036: "", busy: false } },
    // ═══ tdlz 垫付审核(td/l/z·单选批量·单433 子波3) ═══
    z: { q1: { d1: "", d2: "", aae114: "", atb931: "", atb982: "" },
         rows: [], sel: [], busy: false, page: 1, pageSize: 200, total: 0 },
  });

  // ═════════ tdls 到账（个人）═════════
  function sReset1() { st.s.person = {}; st.s.rows = []; st.s.sel = []; st.s.total = 0; st.s.page = 1; } // resetForm1 :29-35
  function sQuery() { // doQuery1 :36-48(唯一定义): dstatus in('1') and atc900=X order aae036 desc
    if (needPerson(st.s.person)) { ElMessage.warning("请先查询个人信息！"); return; } // :46
    const fx = [{ c: "dstatus", o: "in", v: "1" }, { c: "atc900", o: "eq", v: String(st.s.person.atc900) }];
    st.s.busy = true;
    api.iquery("REQ-b7354c94da6043f5ab81aa7cabaeeb3f", { store: "tb97Store", __fx: JSON.stringify(fx),
      sort: "aae036", order: "desc", page: String(st.s.page), pageSize: String(st.s.pageSize) })
      .then(r => { st.s.rows = r.rows || []; st.s.total = r.totalCount || 0; st.s.busy = false; })
      .catch(e => { ElMessage.error(e.message); st.s.busy = false; });
  }
  function sPage(p, s) { st.s.page = p; st.s.pageSize = s; sQuery(); }
  function sAdd() { // doAdd :50-79: person 门→「到账信息新增」弹窗
    if (needPerson(st.s.person)) { ElMessage.warning("请先查询个人信息！"); return; } // :77
    st.s.dlg = { open: true, atb971: null, atb974: _now(), aae013: "", busy: false }; // resetForm :49 atb974=now
  }
  function sAddSave() { // 弹窗 doSave(tdls_dialog_addmodify.js :57-64)+xmChange(:27-29)
    const d = st.s.dlg;
    if (d.atb971 == null || d.atb971 === "" || !d.atb974) { // ds nullable=false: atb971/atb974(atb970 服务端发号/atb976 预设)
      ElMessage.warning("请校验必录项!"); return;
    }
    const p = st.s.person;
    const row = { __state: "new", // resetForm :32-53 17 默认 verbatim
      atb930: p.atb930, atb931: p.atb931, aab001: p.aab001, aab004: p.aab004,
      aaa030: p.aaa030, aaa031: p.aaa031, atb976: "2", aac001: p.aac001, atc900: p.atc900,
      aac003: p.aac003, aac002: p.aac002, aae114: "1", dstatus: "1", atb975: "0",
      atb972: 0, atb973_1: 0, atb974: d.atb974,
      aae019: api.store.oper.aae019 || "", aae020: api.store.oper.aae020 || "", aae036: _now(),
      atb971: d.atb971, atb973: parseFloat(d.atb971), // xmChange :28 atb973=parseFloat(atb971)
      aae013: (d.aae013 === "" ? null : d.aae013) };
    d.busy = true;
    api.interaction("REQ-5018ceaa68d749ec80d86b6543afc7b8", { store: "tb97Store", rows: [row] })
      .then(() => { ElMessage.success("保存成功。"); d.open = false; sQuery(); }) // :61 verbatim(句号)
      .catch(e => { ElMessage.error(e.message); d.busy = false; });
  }
  function sDel() { // doDel :81-113
    if (!st.s.sel.length) { ElMessage.warning("请至少选择一条数据!"); return; } // :110
    confirmBox("请确认是否删除此到账信息?").then(() => { // :85 verbatim
      // TB9A 守卫(:90-94 逐行 getCountByHql→任一命中整批中止且不保存)=单 IN 查询同末态(申报)
      const ids = st.s.sel.map(r => String(r.atb970)).join(",");
      api.iquery("REQ-25d984f52f2843e8846f6a7c600c3844", { store: "v_tb9a_grStore_1",
        __fx: JSON.stringify([{ c: "dstatus", o: "eq", v: "1" }, { c: "atb970", o: "in", v: ids }]) })
        .then(g => {
          if ((g.totalCount || 0) > 0) { ElMessage.warning("被选中的到账信息中存在已经核销的，无法批量删除!"); return; } // :92
          const rows = st.s.sel.map(r => ({ __state: "modified", atb970: r.atb970, dstatus: "-1" })); // :95
          api.interaction("REQ-fd68482b9ec04ab89badd1a7d5ec237e", { store: "tb97Store", rows })
            .then(() => { ElMessage.success("保存成功!"); sQuery(); }) // :99-100
            .catch(e => ElMessage.error(e.message));
        }).catch(e => ElMessage.error(e.message));
    }).catch(() => {});
  }

  // ═════════ tdld 到账（个人转账确认）═════════
  function dReset() { st.d.person = {}; st.d.rows = []; st.d.sel = []; st.d.total = 0; st.d.page = 1; } // resetForm :36-42
  function dReset2() { st.d.q2 = { d1: "", d2: "", aab004: "" }; st.d.rows = []; st.d.sel = []; st.d.total = 0; st.d.page = 1; } // resetForm1 :43-49(无日期预填·旧同)
  function dQuery() { // doQuery :64-81(btn_query 查询已确认到账): createCondition("form_1",
    // "atb976='2' and atb973>0 and dstatus='1'  order by aae036 desc")——form_1 显示字段
    // (aac002 qs 值/aac003/atb931)全数等值入条件(:70 实文·含只读显示字段 quirk)
    if (needPerson(st.d.person)) { ElMessage.warning("请先查询员工！"); return; } // :66
    const p = st.d.person;
    const fx = [{ c: "atb976", o: "eq", v: "2" }, { c: "atb973", o: "gt", v: "0" }, { c: "dstatus", o: "eq", v: "1" },
      { c: "aac002", o: "eq", v: p.aac002 || "" }, { c: "aac003", o: "eq", v: p.aac003 || "" },
      { c: "atb931", o: "eq", v: p.atb931 || "" }]; // 空值行 parseFx 跳过=旧 createCondition 跳空字段同形
    st.d.busy = true;
    api.iquery("REQ-015f91b9bd9a43aebab9994964a7fc8b", { store: "tb97Store_1", __fx: JSON.stringify(fx),
      sort: "aae036", order: "desc", page: String(st.d.page), pageSize: String(st.d.pageSize) })
      .then(r => { st.d.rows = r.rows || []; st.d.total = r.totalCount || 0; st.d.busy = false; })
      .catch(e => { ElMessage.error(e.message); st.d.busy = false; });
  }
  function dQuery1() { // doQuery1 第二定义 :82-99(btn_query1 查询·doCon 刷新同落此体)——
    // hoisting 后者胜=恒查 atb976='1' 单位池(quirk①: :52 首定义体永不可达)
    if (needPerson(st.d.person)) { ElMessage.warning("请先查询员工！"); return; } // :83-85 门同先(:83 verbatim)
    const fx = [{ c: "atb976", o: "eq", v: "1" }, { c: "atb973", o: "gt", v: "0" }, { c: "dstatus", o: "eq", v: "1" }];
    if (st.d.q2.d1) fx.push({ c: "aae036", o: "ge", v: st.d.q2.d1 });
    if (st.d.q2.d2) fx.push({ c: "aae036", o: "lt", v: _dplus(st.d.q2.d2) }); // '<+' 同义转译(money.js 先例式)
    st.d.busy = true;
    api.iquery("REQ-015f91b9bd9a43aebab9994964a7fc8b", { store: "tb97Store_1",
      __fx: JSON.stringify(fx), aab004__like: st.d.q2.aab004 || undefined, // form_2 aab004 like(:101)
      sort: "aae036", order: "desc", page: String(st.d.page), pageSize: String(st.d.pageSize) })
      .then(r => { st.d.rows = r.rows || []; st.d.total = r.totalCount || 0; st.d.busy = false; })
      .catch(e => { ElMessage.error(e.message); st.d.busy = false; });
  }
  function dPage(p, s) { st.d.page = p; st.d.pageSize = s; dQuery1(); } // 网格数据源=后挂查询(btn_query1/doCon 后恒单位池)
  function dCon() { // doCon :100-152
    if (needPerson(st.d.person)) { ElMessage.warning("请先查询员工！"); return; } // :101-104
    if (!st.d.sel.length) { ElMessage.warning("请至少选择一条数据!"); return; } // :149
    confirmBox("请确认是否确认选中到账信息?").then(() => { // :116
      // TB97 守卫(:121-125): dstatus='1' and atb972>0 →整批中止(单 IN 查询同末态·申报)
      const ids = st.d.sel.map(r => String(r.atb970)).join(",");
      api.iquery("REQ-015f91b9bd9a43aebab9994964a7fc8b", { store: "tb97Store_1",
        __fx: JSON.stringify([{ c: "dstatus", o: "eq", v: "1" }, { c: "atb972", o: "gt", v: "0" },
          { c: "atb970", o: "in", v: ids }]) })
        .then(g => {
          if ((g.totalCount || 0) > 0) { ElMessage.warning("被选中的到账信息中存在已经核销的，进行确认操作!"); return; } // :123
          const p = st.d.person;
          const rows = st.d.sel.map(r => ({ __state: "modified", atb970: r.atb970,
            atc900: p.atc900, atb930: p.atb930, atb931: p.atb931, aac001: p.aac001,
            aac003: p.aac003, aac002: p.aac002, aaa030: p.aaa030, aaa031: p.aaa031,
            atb976: "2" })); // :126-134 八字段+确认标
          api.interaction("REQ-dd2687414ee843e295c5958c21289861", { store: "tb97Store_1", rows })
            .then(() => { ElMessage.success("保存成功!"); dQuery1(); }) // :138-139 刷新=doQuery1=单位池(quirk① 忠实)
            .catch(e => ElMessage.error(e.message));
        }).catch(e => ElMessage.error(e.message));
    }).catch(() => {});
  }
  function dDel() { // doDel :153-193(实文起手=选择检查·无人门——与 doCon 不同)
    if (!st.d.sel.length) { ElMessage.warning("请至少选择一条数据!"); return; } // :190
    confirmBox("请确认是否删除此到账信息?").then(() => { // :157
      const ids = st.d.sel.map(r => String(r.atb970)).join(",");
      api.iquery("REQ-015f91b9bd9a43aebab9994964a7fc8b", { store: "tb97Store_1",
        __fx: JSON.stringify([{ c: "dstatus", o: "eq", v: "1" }, { c: "atb972", o: "gt", v: "0" },
          { c: "atb970", o: "in", v: ids }]) })
        .then(g => {
          if ((g.totalCount || 0) > 0) { ElMessage.warning("被选中的到账信息中存在已经核销的，无法批量取消!"); return; } // :164
          const rows = st.d.sel.map(r => ({ __state: "modified", atb970: r.atb970,
            atc900: "-1", atb930: null, atb931: null, aac001: null, aac003: null,
            aac002: null, aaa030: null, aaa031: null, atb976: "1" })); // :167-175 清七字段=''
            // Oracle ''=NULL → 新 null 同末态(申报); atc900 置 -1 同旧
          api.interaction("REQ-dd2687414ee843e295c5958c21289861", { store: "tb97Store_1", rows })
            .then(() => { ElMessage.success("保存成功!"); dQuery(); }) // :179-180 刷新=doQuery 已确认(旧同)
            .catch(e => ElMessage.error(e.message));
        }).catch(e => ElMessage.error(e.message));
    }).catch(() => {});
  }
  // ── 历史核销记录弹窗(doView1 :194-212→tdld_dialog_qqjl) ──
  function dView1() {
    if (needPerson(st.d.person)) { ElMessage.warning("请先查询员工！"); return; } // :195-198
    st.d.qq = { open: true, d1: _dstr(new Date()), d2: _dstr(new Date()), rows: [], sel: null, busy: false, page: 1, total: 0 };
    qqQuery(); // resetForm :38-39 日期预填今天+doQuery :14-15 进窗即查
  }
  function qqQuery() { // qqjl doQuery :17-31: createCondition(form_1)+dstatus='1' atc900=X
    const fx = [{ c: "dstatus", o: "eq", v: "1" }, { c: "atc900", o: "eq", v: String(st.d.person.atc900) }];
    if (st.d.qq.d1) fx.push({ c: "aae036", o: "ge", v: st.d.qq.d1 });
    if (st.d.qq.d2) fx.push({ c: "aae036", o: "lt", v: _dplus(st.d.qq.d2) }); // form aae036 ge/<+(:19 实文条件族)
    st.d.qq.busy = true;
    const tag = api.seqTag(st.d.qq); // 单452 M16 窄化: 序号令牌·busy 复位归新请求管
    api.iquery("REQ-25d984f52f2843e8846f6a7c600c3844", { store: "v_tb9a_grStore_1",
      __fx: JSON.stringify(fx), sort: "aae036", order: "desc",
      page: String(st.d.qq.page), pageSize: "200" }) // setPageSize(-1)→200/页(形变申报)
      .then(r => {
        if (api.isStale(st.d.qq, tag)) return; // 单452 硬序: stale 判置 then 体首行·慢响应丢弃不触回填
        st.d.qq.rows = r.rows || []; st.d.qq.total = r.totalCount || 0; st.d.qq.busy = false;
      })
      .catch(e => { if (api.isStale(st.d.qq, tag)) return; ElMessage.error(e.message); st.d.qq.busy = false; }); // 单452: stale 失败不弹错
  }
  function qqCancel() { // qqjl doQxhx :41-76
    if (!st.d.qq.sel) { ElMessage.warning("请选择一条核销信息"); return; } // :43-45
    confirmBox("请确认是否取消此核销数据。").then(() => { // :48
      const aae011 = api.store.oper.aae011 || "";
      api.proc("PKG_财务.PRC_取消个人核销", { atb9a0: String(st.d.qq.sel.atb9a0), aae011 })
        .then(r => alertBox(r.errMsg || "操作成功！").then(qqQuery)) // else 支 :63-68 alert+doQuery
        .catch(e => alertBox(e.message).then(qqQuery)); // error 支 :57-62 同 alert+doQuery(两支同刷新)
    }).catch(() => {});
  }
  // ── 欠费核销弹窗(doView2 :213-231→tdld_dialog) ──
  function dView2() {
    if (needPerson(st.d.person)) { ElMessage.warning("请先查询员工！"); return; } // :214-217
    st.d.hx = { open: true, g1: [], g1sel: null, g2: [], g2sel: [], busy: false };
    hxQuery(); // page_init :12-13 进窗即查
  }
  function hxQuery() { // dialog doQuery :15-26(双 grid)
    const X = String(st.d.person.atc900);
    api.iquery("REQ-84f537baff2a495b87171c9af8166516", { store: "v_tc93_ab01Store",
      __fx: JSON.stringify([{ c: "qfje", o: "ne", v: "0" }, { c: "atc93w", o: "eq", v: "1" },
        { c: "atc900", o: "eq", v: X }]), pageSize: "10", page: "1" }) // :16 qfje<>0 and atc93w='1'
      .then(r => { st.d.hx.g1 = r.rows || []; }).catch(e => ElMessage.error(e.message));
    api.iquery("REQ-84f537baff2a495b87171c9af8166516", { store: "tb97Store_2",
      __fx: JSON.stringify([{ c: "atb976", o: "eq", v: "2" }, { c: "atb973", o: "gt", v: "0" },
        { c: "dstatus", o: "eq", v: "1" }, { c: "atc900", o: "eq", v: X }]), pageSize: "10", page: "1" }) // :21
      .then(r => { st.d.hx.g2 = r.rows || []; }).catch(e => ElMessage.error(e.message));
  }
  function hxDo() { // dialog doQxhx :33-80
    if (!st.d.hx.g1sel) { ElMessage.warning("请选择一条欠费信息"); return; } // :35-37
    if (!st.d.hx.g2sel.length) { ElMessage.warning("请选择一条到账信息"); return; } // :40-42
    confirmBox("请确认是否核销此欠费数据。").then(() => { // :48
      const aae011 = api.store.oper.aae011 || "";
      const atb970 = " " + st.d.hx.g2sel.map(r => r.atb970 + ",").join(""); // :45/:54 串接形 verbatim(首空格+尾逗号)
      api.proc("PKG_财务.PRC_个人欠费核销", { atc930: String(st.d.hx.g1sel.atc930), atb970, aae011 })
        .then(r => alertBox(r.errMsg || "操作成功！").then(hxQuery)) // else 支 :67-72 alert+doQuery
        // error 支(:60-66)调未定义 doTab1Query/doTab1Query1=ReferenceError→净可见=alert 后不刷新(quirk② 忠实·申报)
        .catch(e => alertBox(e.message));
    }).catch(() => {});
  }

  // ═════════ tdlw 单位欠费核销 ═════════
  const zzFx = () => api.isLeader() ? [] :
    [{ c: "zzz011", o: "eq", v: api.store.oper.aae011 || "" }]; // 非 leader zzz011 活过滤(:75/:77 门形)
  // ── tab1(1欠费 N到账) ──
  function wT1Query() { // doTab1Query :72-91: v_tb96Store atb96z>='1' [zzz011] order aae036 desc
    const fx = [{ c: "atb96z", o: "ge", v: "1" }, ...zzFx(),
      { c: "aae002", o: "eq", v: st.w.t1.q1.aae002 || "" }, { c: "atb96z", o: "eq", v: st.w.t1.q1.atb96z || "" }];
    if (st.w.t1.q1.d1) fx.push({ c: "aae036", o: "ge", v: st.w.t1.q1.d1 });
    if (st.w.t1.q1.d2) fx.push({ c: "aae036", o: "lt", v: _dplus(st.w.t1.q1.d2) });
    st.w.t1.b1 = true;
    api.iquery("REQ-1e3e719662ea473dad6d8096475c9d5f", { store: "v_tb96Store",
      __fx: JSON.stringify(fx), atb931__like: st.w.t1.q1.atb931 || undefined,
      aab004__like: st.w.t1.q1.aab004 || undefined, // tab1_form_1: atb931/aab004 like(:sqlopera)
      sort: "aae036", order: "desc", page: String(st.w.t1.p1), pageSize: "10" })
      .then(r => { st.w.t1.g1 = r.rows || []; st.w.t1.t1 = r.totalCount || 0; st.w.t1.b1 = false; })
      .catch(e => { ElMessage.error(e.message); st.w.t1.b1 = false; });
    wT1Query1(); // :90 查询联带到账 grid
  }
  function wT1Page(p, s) { st.w.t1.p1 = p; wT1Query(); }
  function wT1Query1() { // doTab1Query1 :92-105: tb97Store_grid atb976 in('1','9')
    const fx = [{ c: "atb976", o: "in", v: "1,9" }, { c: "atb973", o: "gt", v: "0" }, { c: "dstatus", o: "eq", v: "1" }];
    if (st.w.t1.q2.d1) fx.push({ c: "aae036", o: "ge", v: st.w.t1.q2.d1 });
    if (st.w.t1.q2.d2) fx.push({ c: "aae036", o: "lt", v: _dplus(st.w.t1.q2.d2) });
    st.w.t1.b2 = true;
    api.iquery("REQ-1e3e719662ea473dad6d8096475c9d5f", { store: "tb97Store_grid",
      __fx: JSON.stringify(fx), aab004__like: st.w.t1.q2.aab004 || undefined,
      sort: "aae036", order: "desc", page: String(st.w.t1.p2), pageSize: "10" })
      .then(r => { st.w.t1.g2 = r.rows || []; st.w.t1.t2 = r.totalCount || 0; st.w.t1.b2 = false; })
      .catch(e => { ElMessage.error(e.message); st.w.t1.b2 = false; });
  }
  function wT1Page2(p, s) { st.w.t1.p2 = p; wT1Query1(); }
  function wT1Sel(row) { // doCheckTab1Select1 :64-71(g1 onAfterSelect 联动 g2)
    if (!row) return; // current-change(null) 伪事件守卫(407 课恒行)
    const fx = [{ c: "atb976", o: "eq", v: "1" }, { c: "atb973", o: "gt", v: "0" },
      { c: "dstatus", o: "eq", v: "1" }, { c: "aab004", o: "eq", v: String(row.atb931 == null ? "" : row.atb931) }];
    // 名称匹配 quirk④: aab004='<欠费行.atb931>'(:66 实文)
    api.iquery("REQ-1e3e719662ea473dad6d8096475c9d5f", { store: "tb97Store_grid",
      __fx: JSON.stringify(fx), sort: "aae036", order: "desc", page: "1", pageSize: "10" })
      .then(r => { st.w.t1.g2 = r.rows || []; st.w.t1.t2 = r.totalCount || 0; })
      .catch(e => ElMessage.error(e.message));
  }
  function wT1Hx() { // doTab1Hx :124-172(1欠费 N到账)
    if (!st.w.t1.g1sel.length) { ElMessage.warning("请选择一条欠费信息"); return; } // :126-129
    if (!st.w.t1.g2sel.length) { ElMessage.warning("请选择一条到账信息"); return; } // :130-134
    confirmBox("请确认是否核销此欠费数据。").then(() => { // :139
      const aae011 = api.store.oper.aae011 || "";
      const atb960 = " " + String(st.w.t1.g1sel[0].atb960); // :143 getRow(indexs) 多选实取一(申报)
      const atb970 = " " + st.w.t1.g2sel.map(r => r.atb970 + ",").join(""); // :136/:145 串接形 verbatim
      api.proc("PKG_财务.PRC_单位欠费核销", { atb960, atb970, aae011 })
        // 两支(:151-164)同 alert+双查询刷新
        .then(r => alertBox(r.errMsg || "操作成功！").then(() => { wT1Query(); }))
        .catch(e => alertBox(e.message).then(() => { wT1Query(); }));
    }).catch(() => {});
  }
  function wT1Ycx() { // doAdd :173-202(一次性费用核销·view3 弹窗)
    if (st.w.t1.g2sel.length !== 1) { ElMessage.warning("请选择一条到账信息"); return; } // :175 0/多 同文案
    st.w.ycx = { open: true, atb970: String(st.w.t1.g2sel[0].atb970), atb9a1: null, aae013: "", busy: false };
  }
  function wYcxSave() { // tdlw_dialog_view3 doSave :19-52
    const d = st.w.ycx;
    if (d.atb9a1 == null || d.atb9a1 === "") { ElMessage.warning("请校验必录项！"); return; } // :49
    confirmBox("确认清欠？").then(() => { // :22
      api.proc("PKG_财务.PRC_单位一次性核销",
        { atb970: d.atb970, atb9a1: d.atb9a1, aae013: (d.aae013 === "" ? null : d.aae013),
          aae011: api.store.oper.aae011 || "" }) // paraIn :25-29
        .then(r => alertBox(r.errMsg || "操作成功！")
          .then(() => { d.open = false; wT1Query1(); })) // success alert→doClose(:38-44)+onComplete→doTab1Query1(:197)
        .catch(e => alertBox(e.message)); // error :32-37 alert+return(弹窗留驻)
    }).catch(() => {});
  }
  // ── 历史核销/历史一次性 弹窗(view1/view4·两 tab 四钮同落 :203-246/:370-391) ──
  function wH1Open() {
    st.w.h1 = { open: true, d1: _dstr(new Date()), d2: _dstr(new Date()), aab004: "", rows: [], sel: null, busy: false, page: 1, total: 0 };
    wH1Query(); // resetForm :41-42 预填今天+doQuery 进窗即查
  }
  function wH1Query() { // view1 doQuery :16-34
    const fx = [{ c: "dstatus", o: "eq", v: "1" }, ...zzFx()]; // :19 非 leader zzz011
    if (st.w.h1.d1) fx.push({ c: "aae036", o: "ge", v: st.w.h1.d1 });
    if (st.w.h1.d2) fx.push({ c: "aae036", o: "lt", v: _dplus(st.w.h1.d2) });
    st.w.h1.busy = true;
    api.iquery("REQ-ca64e5276eb54a2aa434d95899e766ca", { store: "v_tb9aStore_1",
      __fx: JSON.stringify(fx), aab004__like: st.w.h1.aab004 || undefined,
      sort: "aae036", order: "desc", page: String(st.w.h1.page), pageSize: "200" }) // -1→200/页(形变)
      .then(r => { st.w.h1.rows = r.rows || []; st.w.h1.total = r.totalCount || 0; st.w.h1.busy = false; })
      .catch(e => { ElMessage.error(e.message); st.w.h1.busy = false; });
  }
  function wH1Cancel() { // view1 doQxhx :44-78
    if (!st.w.h1.sel) { ElMessage.warning("请选择一条核销信息"); return; }
    confirmBox("请确认是否取消此核销数据。").then(() => {
      api.proc("PKG_财务.PRC_取消单位核销", { atb9a0: String(st.w.h1.sel.atb9a0), aae011: api.store.oper.aae011 || "" })
        .then(r => alertBox(r.errMsg || "操作成功！").then(wH1Query))
        .catch(e => alertBox(e.message).then(wH1Query)); // 两支同 alert+doQuery(:60-71)
    }).catch(() => {});
  }
  function wH4Open() {
    st.w.h4 = { open: true, d1: _dstr(new Date()), d2: _dstr(new Date()), dzzt: "", rows: [], sel: null, busy: false, page: 1, total: 0 };
    wH4Query();
  }
  function wH4Query() { // view4 doQuery :16-34(v_tb9a_ycxStore)
    const fx = [{ c: "dstatus", o: "eq", v: "1" }, ...zzFx()];
    if (st.w.h4.d1) fx.push({ c: "aae036", o: "ge", v: st.w.h4.d1 });
    if (st.w.h4.d2) fx.push({ c: "aae036", o: "lt", v: _dplus(st.w.h4.d2) });
    st.w.h4.busy = true;
    api.iquery("REQ-964bff3483834870b8fa9b37f0a57b3e", { store: "v_tb9a_ycxStore_1",
      __fx: JSON.stringify(fx), dzzt__like: st.w.h4.dzzt || undefined, // form dzzt 到账主体 like(view4.jsp sqlopera)
      sort: "aae036", order: "desc", page: String(st.w.h4.page), pageSize: "200" })
      .then(r => { st.w.h4.rows = r.rows || []; st.w.h4.total = r.totalCount || 0; st.w.h4.busy = false; })
      .catch(e => { ElMessage.error(e.message); st.w.h4.busy = false; });
  }
  function wH4Cancel() { // view4 doQxhx :44-78(PRC_取消单位一次性核销)
    if (!st.w.h4.sel) { ElMessage.warning("请选择一条核销信息"); return; }
    confirmBox("请确认是否取消此核销数据。").then(() => {
      api.proc("PKG_财务.PRC_取消单位一次性核销", { atb9a0: String(st.w.h4.sel.atb9a0), aae011: api.store.oper.aae011 || "" })
        .then(r => alertBox(r.errMsg || "操作成功！").then(wH4Query))
        .catch(e => alertBox(e.message).then(wH4Query));
    }).catch(() => {});
  }
  // ── 费用清单钮=忠实死面(doTab1View1 :40-63/doTab2View1 :248-271 实开 td/l/s/tdls_dialog.jsp:
  //    其 v_tb9a_grStore ds 文件新旧两仓皆缺+REQ-2f6e68e5 未移植+8091 实测 td/l/ 族全 404
  //    =旧生产不可达置灰叶→死面提示化申报⑥) ──
  function wFeeDead() {
    ElMessageBox.alert(
      "费用清单弹窗旧端依赖 td/l/s/tdls_dialog.jsp(个人核销记录弹窗·传参被忽略): 其数据源 v_tb9a_grStore ds 文件新旧两仓皆缺, 查询 REQ-2f6e68e5 未移植, 8091 实测 td/l/ 族全 404(旧生产不可达置灰叶)——忠实死面不搬, 本钮保留面位申报(单433 子波2)。", "费用清单",
      { confirmButtonText: "确定" });
  }
  // ── tab2(N欠费 1到账) ──
  function wT2Query() { // doTab2Query :272-291: 固定串同 tab1 但 createCondition("tab1_form_1")
    // 误引 tab1 表单(quirk③: :275/:277 实文)→条件取 tab1_form_1 字段值
    const fx = [{ c: "atb96z", o: "ge", v: "1" }, ...zzFx(),
      { c: "aae002", o: "eq", v: st.w.t1.q1.aae002 || "" }, { c: "atb96z", o: "eq", v: st.w.t1.q1.atb96z || "" }];
    if (st.w.t1.q1.d1) fx.push({ c: "aae036", o: "ge", v: st.w.t1.q1.d1 });
    if (st.w.t1.q1.d2) fx.push({ c: "aae036", o: "lt", v: _dplus(st.w.t1.q1.d2) });
    st.w.t2.b1 = true;
    api.iquery("REQ-1e3e719662ea473dad6d8096475c9d5f", { store: "v_tb96Store_tab2_2",
      __fx: JSON.stringify(fx), atb931__like: st.w.t1.q1.atb931 || undefined,
      aab004__like: st.w.t1.q1.aab004 || undefined,
      sort: "aae036", order: "desc", page: String(st.w.t2.p1), pageSize: "10" })
      .then(r => { st.w.t2.g1 = r.rows || []; st.w.t2.t1 = r.totalCount || 0; st.w.t2.b1 = false; })
      .catch(e => { ElMessage.error(e.message); st.w.t2.b1 = false; });
    wT2Query1(); // :290
  }
  function wT2Page(p, s) { st.w.t2.p1 = p; wT2Query(); }
  function wT2Query1() { // doTab2Query1 :292-305(createCondition("tab2_form_2")=tab2 自己的到账表单)
    const fx = [{ c: "atb976", o: "in", v: "1,9" }, { c: "atb973", o: "gt", v: "0" }, { c: "dstatus", o: "eq", v: "1" }];
    if (st.w.t2.q2.d1) fx.push({ c: "aae036", o: "ge", v: st.w.t2.q2.d1 });
    if (st.w.t2.q2.d2) fx.push({ c: "aae036", o: "lt", v: _dplus(st.w.t2.q2.d2) });
    st.w.t2.b2 = true;
    api.iquery("REQ-1e3e719662ea473dad6d8096475c9d5f", { store: "tb97Store_tab2_2",
      __fx: JSON.stringify(fx), aab004__like: st.w.t2.q2.aab004 || undefined,
      sort: "aae036", order: "desc", page: String(st.w.t2.p2), pageSize: "10" })
      .then(r => { st.w.t2.g2 = r.rows || []; st.w.t2.t2 = r.totalCount || 0; st.w.t2.b2 = false; })
      .catch(e => { ElMessage.error(e.message); st.w.t2.b2 = false; });
  }
  function wT2Page2(p, s) { st.w.t2.p2 = p; wT2Query1(); }
  function wT2Hx() { // doTab2Hx :321-369(N欠费 1到账·方向与 tab1 相反)
    if (!st.w.t2.g1sel.length) { ElMessage.warning("请选择一条欠费信息"); return; } // :323-326
    if (!st.w.t2.g2sel) { ElMessage.warning("请选择一条到账信息"); return; } // :327-331
    confirmBox("请确认是否核销选中欠费数据。").then(() => { // :336 verbatim
      const aae011 = api.store.oper.aae011 || "";
      const atb970 = " " + String(st.w.t2.g2sel.atb970); // :340 单到账
      const atb960 = " " + st.w.t2.g1sel.map(r => r.atb960 + ",").join(""); // :334/:342 串接形 verbatim
      api.proc("PKG_财务.PRC_单位欠费核销", { atb960, atb970, aae011 })
        .then(r => alertBox(r.errMsg || "操作成功！").then(() => { wT2Query(); }))
        .catch(e => alertBox(e.message).then(() => { wT2Query(); })); // 两支同刷新(:348-361)
    }).catch(() => {});
  }

  // ═════════ tdlc 工资可发确认 ═════════
  // ── tab1 单位清欠记录 ──
  function cT1Query() { // doTab1Query :39-50: v_tb96Store_1 atb96z in('0','2') order atb96x desc
    const fx = [{ c: "atb96z", o: "in", v: "0,2" }];
    if (st.c.t1.q1.d1) fx.push({ c: "atb96x", o: "ge", v: st.c.t1.q1.d1 });
    if (st.c.t1.q1.d2) fx.push({ c: "atb96x", o: "lt", v: _dplus(st.c.t1.q1.d2) }); // atb96x ge/<+(:41 条件族)
    fx.push({ c: "atb96z", o: "eq", v: st.c.t1.q1.atb96z || "" },
      { c: "aae002", o: "eq", v: st.c.t1.q1.aae002 || "" },
      { c: "atc937", o: "eq", v: st.c.t1.q1.atc937 || "" },
      { c: "aae019", o: "eq", v: st.c.t1.q1.aae019 || "" },
      { c: "atb96y", o: "eq", v: st.c.t1.q1.atb96y || "" });
    st.c.t1.busy = true;
    api.iquery("REQ-4f0534a2334842229125a65b2823a215", { store: "v_tb96Store_1",
      __fx: JSON.stringify(fx), atb931__like: st.c.t1.q1.atb931 || undefined,
      sort: "atb96x", order: "desc", page: String(st.c.t1.page), pageSize: String(st.c.t1.pageSize) })
      .then(r => { st.c.t1.rows = r.rows || []; st.c.t1.total = r.totalCount || 0; st.c.t1.busy = false; })
      .catch(e => { ElMessage.error(e.message); st.c.t1.busy = false; });
  }
  function cT1Page(p, s) { st.c.t1.page = p; st.c.t1.pageSize = s; cT1Query(); }
  function cT1Create() { // doTab1Create :52-87(生成工资记录)
    if (!st.c.t1.f2.atc8g7) { ElMessage.warning("请填写工资发放年月!"); return; } // :54 verbatim(tab1_form_2 ATC8G7 必填门)
    if (!st.c.t1.sel.length) { ElMessage.warning("请至少选择一条费用信息!"); return; } // :84
    const atb960 = " " + st.c.t1.sel.map(r => r.atb960 + ",").join(""); // :60-63 串接形 verbatim
    api.proc("PKG_财务.PRC_生成工资", { atb960, atc8g7: st.c.t1.f2.atc8g7, aae011: api.store.oper.aae011 || "" })
      .then(r => alertBox(r.errMsg || "操作成功！").then(cT1Query)) // :76-81 alert errMsg→onComplete doTab1Query
      .catch(e => alertBox(e.message)); // :71-75 error alert+return(不刷新)
  }
  function cT1Fee() { // doTab1View1 :88-119(费用清单=bdeb761c 报表 iframe·tdlc_dialog_view1.js :22-30)
    if (!st.c.t1.sel.length) { ElMessage.warning("请选择一条数据。"); return; } // :90-93
    const row = st.c.t1.sel[0];
    // para 全集 view1.js :22 verbatim(5 参; dialogData 余参 atb90y/aab00e/aae002_l/money :110-114
    // 入 JS 变量不入 URL=死变量不搬); M22 通道=salary.js feelistChannel 同式(287 批先例)
    const q = "atb930=" + encodeURIComponent(String(row.atb930 == null ? "" : row.atb930)) +
      "&atc931=" + encodeURIComponent(String(row.aae002 == null ? "" : row.aae002)) +
      "&atc937=" + encodeURIComponent(String(row.atc937 == null ? "" : row.atc937)) +
      "&atc932=" + encodeURIComponent(String(row.aae002 == null ? "" : row.aae002)) +
      "&aae002=" + encodeURIComponent(String(row.aae002 == null ? "" : row.aae002));
    st.c.t1.rep = { open: true, row,
      src: "/wb/report-pilot/static?reportId=bdeb761c-8e76-42c0-801f-53fa79b0fcac&" + q };
  }
  // ── 清欠记录/垫付记录弹窗(doTab1View2 :120-139/doTab1View3 :140-159) ──
  function cT1Qq() {
    if (!st.c.t1.sel.length) { ElMessage.warning("请选择一条数据。"); return; }
    st.c.qq = { open: true, rows: [], busy: false, row: st.c.t1.sel[0], page: 1, total: 0 };
    cQqLoad();
  }
  function cQqLoad() { // view2 doQuery: v_tb9aStore dstatus='1' and ukey=atb960
    api.iquery("REQ-824e12580731451dbccbd29bf5f3406f", { store: "v_tb9aStore",
      __fx: JSON.stringify([{ c: "dstatus", o: "eq", v: "1" },
        { c: "ukey", o: "eq", v: String(st.c.qq.row.atb960) }]),
      page: String(st.c.qq.page), pageSize: "200" }) // setPageSize(-1)→200/页(形变)
      .then(r => { st.c.qq.rows = r.rows || []; st.c.qq.total = r.totalCount || 0; st.c.qq.busy = false; })
      .catch(e => { ElMessage.error(e.message); st.c.qq.busy = false; });
  }
  function cT1Df() {
    if (!st.c.t1.sel.length) { ElMessage.warning("请选择一条数据。"); return; }
    st.c.df = { open: true, rows: [], busy: false, row: st.c.t1.sel[0], page: 1, total: 0 };
    cDfLoad();
  }
  function cDfLoad() { // view3 doQuery: v_tb98Store dstatus='1' and atb982='10' and tkey=atb960
    api.iquery("REQ-dd4fd7484f3440b88dd1a78ac77b898a", { store: "v_tb98Store",
      __fx: JSON.stringify([{ c: "dstatus", o: "eq", v: "1" }, { c: "atb982", o: "eq", v: "10" },
        { c: "tkey", o: "eq", v: String(st.c.df.row.atb960) }]),
      page: String(st.c.df.page), pageSize: "200" })
      .then(r => { st.c.df.rows = r.rows || []; st.c.df.total = r.totalCount || 0; st.c.df.busy = false; })
      .catch(e => { ElMessage.error(e.message); st.c.df.busy = false; });
  }
  // ── tab2 工资生成记录 ──
  function cT2Query() { // doTab2Query :173-185: tc8mStore_tab2_1 isempty=0 setOrder atc8m0 desc
    const fx = [{ c: "isempty", o: "eq", v: "0" },
      { c: "atc8g7", o: "eq", v: st.c.t2.q1.atc8g7 || "" },
      { c: "aae019", o: "eq", v: st.c.t2.q1.aae019 || "" },
      { c: "atc8m3", o: "eq", v: st.c.t2.q1.atc8m3 || "" },
      { c: "atc931", o: "eq", v: st.c.t2.q1.atc931 || "" },
      { c: "atc937", o: "eq", v: st.c.t2.q1.atc937 || "" }];
    if (st.c.t2.q1.d1) fx.push({ c: "aae036", o: "ge", v: st.c.t2.q1.d1 });
    if (st.c.t2.q1.d2) fx.push({ c: "aae036", o: "lt", v: _dplus(st.c.t2.q1.d2) });
    st.c.t2.busy = true;
    api.iquery("REQ-4f0534a2334842229125a65b2823a215", { store: "tc8mStore_tab2_1",
      __fx: JSON.stringify(fx), atb931__like: st.c.t2.q1.atb931 || undefined,
      sort: "atc8m0", order: "desc", page: String(st.c.t2.page), pageSize: String(st.c.t2.pageSize) })
      .then(r => { st.c.t2.rows = r.rows || []; st.c.t2.total = r.totalCount || 0; st.c.t2.busy = false; })
      .catch(e => { ElMessage.error(e.message); st.c.t2.busy = false; });
  }
  function cT2Page(p, s) { st.c.t2.page = p; st.c.t2.pageSize = s; cT2Query(); }
  function cT2Com(flag) { // doTab2Com :186-216(flag='1' 提交财务)/doTab2Cancel :217-247(flag='2')
    if (!st.c.t2.sel.length) { ElMessage.warning("请至少选择一条数据!"); return; } // :213/:244
    const prmTkey = " " + st.c.t2.sel.map(r => r.atc8m0 + ",").join(""); // :190-192 串接形 verbatim
    api.proc("PKG_财务.PRC_工资提交_批量", { prmTkey, prmFlag: flag, aae011: api.store.oper.aae011 || "" })
      .then(() => alertBox("操作成功！").then(cT2Query)) // :206-210 硬编码文案(非 errMsg) verbatim
      .catch(e => alertBox(e.message)); // :200-204 error alert+return(不刷新)
  }
  function cT2Det() { // doTab2View1 :248-273(工资明细·isempty==0→bbb002 is not null)
    if (!st.c.t2.sel.length) { ElMessage.warning("请选择一条数据。"); return; }
    const row = st.c.t2.sel[0];
    st.c.t2.det = { open: true, rows: [], busy: true };
    api.iquery("REQ-7abc93f3a2354a0d87a68727425839d5", { store: "v_tc93_ab01Store",
      __fx: JSON.stringify([{ c: "bbb002", o: "nn" }, // :12 bbb002 is not null(nn=299 A45 架构件)
        { c: "atc937", o: "eq", v: String(row.atc937) }, { c: "atc931", o: "eq", v: String(row.atc931) },
        { c: "atb930", o: "eq", v: String(row.atb930) }]),
      page: "1", pageSize: "200" }) // 默认页量→200/页(形变)
      .then(r => { st.c.t2.det.rows = r.rows || []; st.c.t2.det.busy = false; })
      .catch(e => { ElMessage.error(e.message); st.c.t2.det.busy = false; });
  }
  // ── tab3 工资有误记录 ──
  function cT3Query() { // doTab3Query :287-299: isempty>0
    const fx = [{ c: "isempty", o: "gt", v: "0" },
      { c: "atc8g7", o: "eq", v: st.c.t3.q1.atc8g7 || "" },
      { c: "aae019", o: "eq", v: st.c.t3.q1.aae019 || "" },
      { c: "atc8m3", o: "eq", v: st.c.t3.q1.atc8m3 || "" },
      { c: "atc931", o: "eq", v: st.c.t3.q1.atc931 || "" },
      { c: "atc937", o: "eq", v: st.c.t3.q1.atc937 || "" }];
    if (st.c.t3.q1.d1) fx.push({ c: "aae036", o: "ge", v: st.c.t3.q1.d1 });
    if (st.c.t3.q1.d2) fx.push({ c: "aae036", o: "lt", v: _dplus(st.c.t3.q1.d2) });
    st.c.t3.busy = true;
    api.iquery("REQ-4f0534a2334842229125a65b2823a215", { store: "tc8mStore_tab3_1",
      __fx: JSON.stringify(fx), atb931__like: st.c.t3.q1.atb931 || undefined,
      sort: "atc8m0", order: "desc", page: String(st.c.t3.page), pageSize: String(st.c.t3.pageSize) })
      .then(r => { st.c.t3.rows = r.rows || []; st.c.t3.total = r.totalCount || 0; st.c.t3.busy = false; })
      .catch(e => { ElMessage.error(e.message); st.c.t3.busy = false; });
  }
  function cT3Page(p, s) { st.c.t3.page = p; st.c.t3.pageSize = s; cT3Query(); }
  function cT3Com() { // doTab3Com :300-331(重新生成工资)
    if (!st.c.t3.sel.length) { ElMessage.warning("请选择一条数据。"); return; } // :302-305
    const row = st.c.t3.sel[0];
    // quirk⑦(:306 verbatim): var aae002 = 行.atc931——变量名 aae002 实取 atc931 值
    api.proc("PKG_财务.PRC_单笔生成工资",
      { aae002: String(row.atc931), atb930: String(row.atb930), atc937: String(row.atc937),
        atc8g7: String(row.atc8g7), aae011: api.store.oper.aae011 || "" }) // paraIn :311-316
      .then(() => alertBox("操作成功！").then(cT3Query)) // :325-328 硬编码文案
      .catch(e => alertBox(e.message));
  }
  function cT3Det() { // doTab3View1 :332-357(工资明细·isempty>0→bbb002 is null)
    if (!st.c.t3.sel.length) { ElMessage.warning("请选择一条数据。"); return; }
    const row = st.c.t3.sel[0];
    st.c.t3.det = { open: true, rows: [], busy: true };
    api.iquery("REQ-7abc93f3a2354a0d87a68727425839d5", { store: "v_tc93_ab01Store",
      __fx: JSON.stringify([{ c: "bbb002", o: "nl" }, // :14 bbb002 is null——nl=IS NULL(引擎 parseFx
        // 433 子波2 增补操作·nn 镜像·299 A45 同族构件, 回执申报)
        { c: "atc937", o: "eq", v: String(row.atc937) }, { c: "atc931", o: "eq", v: String(row.atc931) },
        { c: "atb930", o: "eq", v: String(row.atb930) }]),
      page: "1", pageSize: "200" })
      .then(r => { st.c.t3.det.rows = r.rows || []; st.c.t3.det.busy = false; })
      .catch(e => { ElMessage.error(e.message); st.c.t3.det.busy = false; });
  }

  // ═════════ tdlt 垫付申请(td/l/t·单433 子波3) ═════════
  // I065 护栏: PRC_单位垫付申请(TdFinanceCases.kt :619 danweiDianfuShenqing·params atb960+aae011)/
  // PRC_垫付信息删除(:712 dianfuXinxiShanchu·atb980)/PRC_单位垫付审核(:651 danweiDianfuShenhe·
  // atb980 串+flag+aae011)=垫付清欠族串联腿候 I065 单列——门与参数腿照验实装, 探针实弹到
  // confirm 层即停(断文案→取消→零 PRC POST·串联实弹留申报候单)。
  function tReset() { // resetForm :77-86: form_1 清+双网格清+aae002 预填 yyyyMM(:85)
    st.t.q1 = { aae002: _ym(), atb931: "", atc937: "" };
    st.t.g1 = []; st.t.g1sel = null; st.t.g2 = []; st.t.g2sel = null;
  }
  function tQuery() { // doQuery :58-76: atb96z>='1'[+非 leader zzz011] order aae036 desc(form_1 三条件同挂)
    const fx = [{ c: "atb96z", o: "ge", v: "1" }, ...zzFx(),
      { c: "aae002", o: "eq", v: st.t.q1.aae002 || "" }, { c: "atc937", o: "eq", v: st.t.q1.atc937 || "" }];
    st.t.b1 = true;
    api.iquery("REQ-6485792ea04e47b0af2949b6b7c1b773", { store: "v_tb96Store_1",
      __fx: JSON.stringify(fx), atb931__like: st.t.q1.atb931 || undefined,
      sort: "aae036", order: "desc", page: String(st.t.p1), pageSize: "200" }) // setPageSize(-1)→200/页(形变)
      .then(r => { st.t.g1 = r.rows || []; st.t.t1 = r.totalCount || 0; st.t.b1 = false; })
      .catch(e => { ElMessage.error(e.message); st.t.b1 = false; });
  }
  function tPage(p, s) { st.t.p1 = p; tQuery(); }
  function tCheckSel(row) { // doCheckSelect :87-94(grid_1 onAfterSelect 联动 grid_2):
    // dstatus in('1','0') and atb982 in('10','20') and tkey=<atb960> order tb98_aae036 desc
    if (!row) return; // current-change(null) 伪事件守卫(407 课恒行)
    st.t.g1sel = row; st.t.g2sel = null; st.t.p2 = 1;
    const fx = [{ c: "dstatus", o: "in", v: "1,0" }, { c: "atb982", o: "in", v: "10,20" },
      { c: "tkey", o: "eq", v: String(row.atb960) }];
    st.t.b2 = true;
    api.iquery("REQ-6485792ea04e47b0af2949b6b7c1b773", { store: "v_tb98Store",
      __fx: JSON.stringify(fx), sort: "tb98_aae036", order: "desc", page: "1", pageSize: "200" })
      .then(r => { st.t.g2 = r.rows || []; st.t.t2 = r.totalCount || 0; st.t.b2 = false; })
      .catch(e => { ElMessage.error(e.message); st.t.b2 = false; });
  }
  function tView1() { // doView1 :34-57: grid_1 门「请选择一条数据。」→费用清单死面(quirk⑥ 同族三现:
    // 实开 td/l/s/tdls_dialog.jsp 传参被忽略·其 ds 缺+REQ 未移植+8091 404=旧生产不可达)
    if (!st.t.g1sel) { ElMessage.warning("请选择一条数据。"); return; } // :36-39
    ElMessageBox.alert(
      "费用清单弹窗旧端依赖 td/l/s/tdls_dialog.jsp(tdlt_cont.js doView1 :34-57 实开·传参被忽略): 其数据源 v_tb9a_grStore ds 文件新旧两仓皆缺, 查询 REQ-2f6e68e5 未移植, 8091 实测 td/l/ 族全 404(旧生产不可达置灰叶)——忠实死面不搬, 本钮保留面位申报(单433 子波3)。", "费用清单",
      { confirmButtonText: "确定" });
  }
  function tAdd() { // doAdd :96-131(全额/差额垫付申请): grid_1 门→confirm→PRC_单位垫付申请
    if (!st.t.g1sel) { ElMessage.warning("请选择一条欠费信息"); return; } // :98-101(无叹号 verbatim)
    confirmBox("请确认是否为选中的欠费数据申请垫付。").then(() => { // :103 verbatim
      const aae011 = api.store.oper.aae011 || "";
      api.proc("PKG_财务.PRC_单位垫付申请", { atb960: String(st.t.g1sel.atb960), aae011 })
        // :108-124 两支(:112 appCode=-1/:118 else)均 alert errMsg+doCheckSelect(indexs) 刷新
        .then(r => alertBox(r.errMsg || "操作成功！").then(() => tCheckSel(st.t.g1sel)))
        .catch(e => alertBox(e.message).then(() => tCheckSel(st.t.g1sel)));
    }).catch(() => {});
  }
  function tAdd1() { // doAdd1 :132-152(部分垫付申请→tab1 弹窗 flag=A)
    if (!st.t.g1sel) { ElMessage.warning("请先选择一条欠费信息!"); return; } // :134-137(半角叹号 verbatim)
    st.t.dlg = { open: true, flag: "A", atb960: st.t.g1sel.atb960, atb980: null, atb981: null, aae013: "",
      aae019: api.store.oper.aae019 || "", aae020: api.store.oper.aae020 || "", aae036: _now(), busy: false };
    // resetForm :23-34 预填形: {tkey:atb960, aae114:'0', dstatus:'1', atb982:'20', aae019/020, aae036:now}
  }
  function tMod() { // doMod :153-178: grid_2 门→aae114='1' 门→弹窗 flag=M 回查 bind
    if (!st.t.g2sel) { ElMessage.warning("请选择一条垫付信息！"); return; } // :176
    if (String(st.t.g2sel.aae114) === "1") { ElMessage.warning("无法修改，原因为该垫付信息已审核"); return; } // :159-162
    st.t.dlg = { open: true, flag: "M", atb960: null, atb980: st.t.g2sel.atb980, atb981: null, aae013: "",
      aae019: "", aae020: "", aae036: "", busy: true };
    api.iquery("REQ-9da61768217042879216a8696b56f0d1", { store: "tb98Store", // flag=M 回查 :11-17
      __fx: JSON.stringify([{ c: "atb980", o: "eq", v: String(st.t.g2sel.atb980) }]), page: "1", pageSize: "1" })
      .then(r => {
        const row = (r.rows || [])[0];
        if (row) { st.t.dlg.atb981 = row.atb981; st.t.dlg.aae013 = row.aae013 == null ? "" : String(row.aae013);
          st.t.dlg.aae019 = row.aae019 || ""; st.t.dlg.aae020 = row.aae020 || ""; st.t.dlg.aae036 = row.aae036 || ""; }
        st.t.dlg.busy = false;
      }).catch(e => { ElMessage.error(e.message); st.t.dlg.busy = false; });
  }
  function tDel() { // doDel :179-215: grid_2 门→confirm→PRC_垫付信息删除
    if (!st.t.g2sel) { ElMessage.warning("请选择一条垫付信息！"); return; } // :213
    confirmBox("请确认是否删除此条数据。").then(() => { // :183 verbatim
      api.proc("PKG_财务.PRC_垫付信息删除", { atb980: String(st.t.g2sel.atb980) }) // :188-189 paraIn
        .then(r => alertBox(r.errMsg || "操作成功！") // 成功支 :203 doCheckSelect(grid_1 选中序)=语义刷新
          .then(() => { if (st.t.g1sel) tCheckSel(st.t.g1sel); }))
        .catch(e => alertBox(e.message)); // error 支 :196 doCheckSelect(indexs) indexs 未定义=
        // ReferenceError→净可见=alert 后不刷新(quirk⑨ 忠实·申报)
    }).catch(() => {});
  }
  function tQuery2() { // doQuery1 :217-235: form_2(单条件 atb931 like)[+非 leader zzz011]·无显式排序(旧同)
    st.t.b3 = true;
    api.iquery("REQ-6485792ea04e47b0af2949b6b7c1b773", { store: "v_ab01_tb90_tb93Store_1",
      __fx: JSON.stringify([...zzFx()]), atb931__like: st.t.q2.atb931 || undefined,
      page: String(st.t.p3), pageSize: "200" }) // setPageSize(-1)→200/页(形变)
      .then(r => { st.t.g3 = r.rows || []; st.t.t3 = r.totalCount || 0; st.t.b3 = false; })
      .catch(e => { ElMessage.error(e.message); st.t.b3 = false; });
  }
  function tPage2(p, s) { st.t.p3 = p; tQuery2(); }
  function tReset2() { // resetForm1 :236-244: form_2 清+双网格清(无预填·旧同)
    st.t.q2 = { atb931: "" };
    st.t.g3 = []; st.t.g3sel = null; st.t.g4 = []; st.t.g4sel = null;
  }
  function tCheckSel3(row) { // doCheckSelect3 :245-252(grid_3 联动 grid_4):
    // dstatus in('1','0') and atb982 in('90') and tkey=<atb930> order tb98_aae036 desc
    if (!row) return; // current-change(null) 伪事件守卫(407 课恒行)
    st.t.g3sel = row; st.t.g4sel = null; st.t.p4 = 1;
    const fx = [{ c: "dstatus", o: "in", v: "1,0" }, { c: "atb982", o: "in", v: "90" },
      { c: "tkey", o: "eq", v: String(row.atb930) }];
    st.t.b4 = true;
    api.iquery("REQ-6485792ea04e47b0af2949b6b7c1b773", { store: "v_tb98Store_1",
      __fx: JSON.stringify(fx), sort: "tb98_aae036", order: "desc", page: "1", pageSize: "200" })
      .then(r => { st.t.g4 = r.rows || []; st.t.t4 = r.totalCount || 0; st.t.b4 = false; })
      .catch(e => { ElMessage.error(e.message); st.t.b4 = false; });
  }
  function tAdd2() { // doAdd2 :253-273(tab2 垫付申请→tab2 弹窗 flag=A)
    if (!st.t.g3sel) { ElMessage.warning("请先选择一条结算单元信息!"); return; } // :255-258(半角叹号 verbatim)
    st.t.dlg2 = { open: true, flag: "A", atb930: st.t.g3sel.atb930, atb980: null, atb981: null,
      aae002: _ym(), aae013: "", aae019: api.store.oper.aae019 || "", aae020: api.store.oper.aae020 || "",
      aae036: _now(), busy: false };
    // resetForm :14-25 预填形: {tkey:atb930, aae114:'0', dstatus:'1', atb982:'90', aae002:yyyyMM, …}
  }
  function tMod2() { // doMod2 :274-299: grid_4 门→aae114 门→弹窗 flag=M; quirk③(:9 alert(atb980)
    // 调试残留净可见·忠实复刻)+quirk②(onComplete :293 误调 doCheckSelect 跨 tab=保存后网格不刷新)
    if (!st.t.g4sel) { ElMessage.warning("请选择一条垫付信息！"); return; } // :297
    if (String(st.t.g4sel.aae114) === "1") { ElMessage.warning("无法修改，原因为该垫付信息已审核"); return; } // :280-283
    st.t.dlg2 = { open: true, flag: "M", atb930: null, atb980: st.t.g4sel.atb980, atb981: null, aae002: "",
      aae013: "", aae019: "", aae020: "", aae036: "", busy: true };
    alertBox(String(st.t.g4sel.atb980)).finally(() => { // quirk③ verbatim 复刻(旧 alert 阻塞后续回查)
      api.iquery("REQ-2bb401092273432cab3d9d5298592b0f", { store: "tb98Store_1", // flag=M 回查 :10-16
        __fx: JSON.stringify([{ c: "atb980", o: "eq", v: String(st.t.g4sel.atb980) }]), page: "1", pageSize: "1" })
        .then(r => {
          const row = (r.rows || [])[0];
          if (row) { st.t.dlg2.atb981 = row.atb981; st.t.dlg2.aae002 = row.aae002 == null ? "" : String(row.aae002);
            st.t.dlg2.aae013 = row.aae013 == null ? "" : String(row.aae013);
            st.t.dlg2.aae019 = row.aae019 || ""; st.t.dlg2.aae020 = row.aae020 || ""; st.t.dlg2.aae036 = row.aae036 || ""; }
          st.t.dlg2.busy = false;
        }).catch(e => { ElMessage.error(e.message); st.t.dlg2.busy = false; });
    });
  }
  function tDel2() { // doDel2 :300-336: grid_4 门→confirm→PRC_垫付信息删除(quirk⑨ 同构)
    if (!st.t.g4sel) { ElMessage.warning("请选择一条垫付信息！"); return; } // :334
    confirmBox("请确认是否删除此条数据。").then(() => { // :304 verbatim
      api.proc("PKG_财务.PRC_垫付信息删除", { atb980: String(st.t.g4sel.atb980) }) // :309-310 paraIn
        .then(r => alertBox(r.errMsg || "操作成功！") // 成功支 :324 doCheckSelect3(grid_3 选中序)=语义刷新
          .then(() => { if (st.t.g3sel) tCheckSel3(st.t.g3sel); }))
        .catch(e => alertBox(e.message)); // error 支 :317 doCheckSelect3(indexs) 未定义=ReferenceError
        // →净可见=alert 后不刷新(quirk⑨ 忠实·申报)
    }).catch(() => {});
  }
  function tDlgSave() { // tab1 弹窗 doSave(tdlt_dialog_addmodify.js :37-42): REQ-01a9500c→「保存成功。」
    const d = st.t.dlg;
    if (d.atb981 == null || d.atb981 === "") { ElMessage.warning("请校验必录项！"); return; } // atb981 必录面
    const row = d.flag === "A"
      ? { __state: "new", tkey: d.atb960, aae114: "0", dstatus: "1", atb982: "20", // resetForm :24-33 预填 verbatim
          aae019: api.store.oper.aae019 || "", aae020: api.store.oper.aae020 || "", aae036: _now(),
          atb981: d.atb981, aae013: (d.aae013 === "" ? null : d.aae013) } // atb980 服务端发号(SEQ_TB98_ATB980)
      : { __state: "modified", atb980: d.atb980, atb981: d.atb981,
          aae013: (d.aae013 === "" ? null : d.aae013) };
    d.busy = true;
    api.interaction("REQ-01a9500c034441149d03fd8e1a3bc6a1", { store: "tb98Store", rows: [row] })
      .then(() => { ElMessage.success("保存成功。"); d.open = false; // :40-41 verbatim(句号)
        tCheckSel(st.t.g1sel); }) // 弹窗 onComplete doCheckSelect(idxs)·关闭路径收窄同末态(申报)
      .catch(e => { ElMessage.error(e.message); d.busy = false; });
  }
  function tDlg2Save() { // tab2 弹窗 doSave(tdlt_dialog_tab2_addmodify.js :35-40): REQ-de7dcd1f
    const d = st.t.dlg2;
    if (d.atb981 == null || d.atb981 === "" || !d.aae002) { ElMessage.warning("请校验必录项！"); return; }
    const row = d.flag === "A"
      ? { __state: "new", tkey: d.atb930, aae114: "0", dstatus: "1", atb982: "90", // resetForm :15-24 预填 verbatim
          aae002: d.aae002, aae019: api.store.oper.aae019 || "", aae020: api.store.oper.aae020 || "",
          aae036: _now(), atb981: d.atb981, aae013: (d.aae013 === "" ? null : d.aae013) }
      : { __state: "modified", atb980: d.atb980, atb981: d.atb981, aae002: d.aae002,
          aae013: (d.aae013 === "" ? null : d.aae013) };
    d.busy = true;
    api.interaction("REQ-de7dcd1f79f24904a104b859d6b98003", { store: "tb98Store_1", rows: [row] })
      .then(() => {
        ElMessage.success("保存成功。"); d.open = false; // :38-39 verbatim(句号)
        if (d.flag === "A") tCheckSel3(st.t.g3sel); // doAdd2 onComplete :268-270 doCheckSelect3=刷新
        // flag=M: doMod2 onComplete :293 误调 doCheckSelect 跨 tab=tab2 网格不刷新(quirk② 忠实·不刷新)
      })
      .catch(e => { ElMessage.error(e.message); d.busy = false; });
  }

  // ═════════ tdlz 垫付审核(td/l/z·单433 子波3) ═════════
  function zReset() { // resetForm :22-30: form 清+网格清+jsid_aae036_b/e 双预填当前日(:28-29 verbatim)
    st.z.q1 = { d1: _now(), d2: _now(), aae114: "", atb931: "", atb982: "" };
    st.z.rows = []; st.z.sel = []; st.z.page = 1; st.z.total = 0;
  }
  function zQuery() { // doQuery :11-19: form_1 五条件+硬条件 dstatus>'-1' order tb98_aae036 desc
    const fx = [{ c: "dstatus", o: "gt", v: "-1" }];
    if (st.z.q1.d1) fx.push({ c: "tb98_aae036", o: "ge", v: st.z.q1.d1 });
    if (st.z.q1.d2) fx.push({ c: "tb98_aae036", o: "lt", v: _dplus(st.z.q1.d2) }); // '<+' 同义转译(money.js 先例式)
    fx.push({ c: "aae114", o: "eq", v: st.z.q1.aae114 || "" }, { c: "atb982", o: "eq", v: st.z.q1.atb982 || "" });
    st.z.busy = true;
    api.iquery("REQ-fb5f96620bdf48e6a4d9385003bf5d0d", { store: "v_tb98Store_1",
      __fx: JSON.stringify(fx), atb931__like: st.z.q1.atb931 || undefined,
      sort: "tb98_aae036", order: "desc", page: String(st.z.page), pageSize: String(st.z.pageSize) })
      .then(r => { st.z.rows = r.rows || []; st.z.total = r.totalCount || 0; st.z.busy = false; })
      .catch(e => { ElMessage.error(e.message); st.z.busy = false; });
  }
  function zPage(p, s) { st.z.page = p; st.z.pageSize = s; zQuery(); }
  function zAudit(flag) { // doConfirm :22-56(flag'1')/doCancel :57-91(flag'2') 同体:
    if (!st.z.sel.length) { ElMessage.warning("请选择一条垫付信息！"); return; } // :23-25/:59-61
    confirmBox("请确认审核通过选中垫付信息?").then(() => { // :34/:75 同串 verbatim(quirk④ 复制残留·半角问号)
      const atb980 = " " + st.z.sel.map(r => r.atb980 + ",").join(""); // :38-40/:79-81 串接形 verbatim(首空格+尾逗号)
      api.proc("PKG_财务.PRC_单位垫付审核", { atb980, flag, aae011: api.store.oper.aae011 || "" })
        // paraIn :41-45/:82-86; error 支 alert errMsg 不刷新(:46-51/:87-92);
        // 成功支硬编码「操作成功！」+onComplete:doQuery 刷新(:52-56/:93-97)
        .then(() => alertBox("操作成功！").then(() => { st.z.page = 1; zQuery(); }))
        .catch(e => alertBox(e.message));
    }).catch(() => {});
  }

  // ── 深链+进页预填(resetTab* 同形: 费用清单月/发放年月=当前月·经办人=当前用户) ──
  function onMountedAll() {
    const q = new URLSearchParams(location.search);
    const sub = q.get("sub");
    if (sub && ["tdls", "tdld", "tdlw", "tdlc", "tdlt", "tdlz"].includes(sub)) st.sub = sub;
    st.w.t1.q1.aae002 = _ym(); // resetTab1Form :113 jsid_aae002=dateFormat(now,'yyyyMM')
    st.t.q1.aae002 = _ym(); // tdlt resetForm :85 jsid_aae002 预填同款(单433 子波3)
    const me = api.store.oper;
    st.c.t1.f2.atc8g7 = _ym(); st.c.t2.q1.atc8g7 = _ym(); st.c.t3.q1.atc8g7 = _ym(); // :35/:168/:282
    st.c.t1.q1.aae019 = me.aae019 || ""; st.c.t2.q1.aae019 = me.aae019 || ""; st.c.t3.q1.aae019 = me.aae019 || ""; // :32/:169/:283
    st.c.t1.q1.d1 = _now(); st.c.t1.q1.d2 = _now(); // resetTab1Form :33-34 atb96x_b/e=getCurrentDBTime()
    st.z.q1.d1 = _now(); st.z.q1.d2 = _now(); // tdlz resetForm :28-29 jsid_aae036_b/e 双预填(子波3)
  }

  const D10 = ["aab004", "aac003", "aac002", "atb971", "atb972", "atb973", "atb974", "aae013", "aae019", "aae036"]; // tdld grid_1 列序(:116-127)
  const S9 = ["aac003", "aac002", "atb971", "atb972", "atb973", "atb974", "aae013", "aae019", "aae036"]; // tdls grid_1 列序(tdls_cont.jsp :78-88)
  const W96T1 = ["aae002", "atb931", "atc937", "atb961", "gzze", "bxze_gz", "glf_gz", "bx_zj", "atb96z", "atb962", "aae019", "aae036"]; // tdlw tab1_grid_1 列序
  const W96T2 = ["aae002", "atb931", "atc937", "atb961", "atb96z", "atb962", "aae019", "aae036"]; // tdlw tab2_grid_1 列序
  const W97 = ["aab004", "atb973", "atb971", "atb974", "aae013", "aae019", "aae036"]; // tdlw grid_2 列序(tab1/tab2 同)
  const WH1 = ["atb931", "atc937", "aae002", "atb961", "atb9a1", "dzzt", "atb971", "atb974", "atb973", "dzzy", "aae019", "aae036"]; // view1 网格列序
  const WH4 = ["dzzt", "atb9a1", "atb971", "atb974", "atb973", "dzzy", "aae013", "aae019", "aae036"]; // view4 网格列序
  const C96T1 = ["atb931", "aae002", "atc937", "atb961", "atb96z", "gzze", "bxze_gz", "glf_gz", "atb96y", "aae019", "aae036"]; // tdlc tab1_grid_1 列序
  const C8M = ["atb931", "atc931", "atc8g7", "atc937", "bbb002", "atc8m1", "atc8m2", "isempty", "aaa031", "atc8m3", "aae119", "aae136"]; // tdlc tab2/3 网格列序
  const CV2 = ["atb931", "atc937", "aae002", "atb961", "atb9a1", "dzzt", "atb971", "atb974", "dzzy", "aae019", "aae036"]; // tdlc view2 清欠记录列序
  const CV3 = ["aae002", "atb931", "atc937", "atb982", "atb981", "tb98_aae013", "aae114", "tb98_aae019", "tb98_aae036", "aae119", "aae136"]; // tdlc view3 垫付记录列序
  const CV4 = ["aac003", "aac002", "bbb002", "bbb001", "atb931", "atc931", "atc937", "atc93c", "aae019", "aae036"]; // tdlc view4 工资明细列序
  const HX93 = ["aac003", "aac002", "atb931", "atc93e", "qqje", "qfje", "atc931", "atc937", "aae013", "aae019", "aae036"]; // tdld 欠费核销 g1 列序
  const HX97 = ["aac003", "aac002", "atb931", "atb971", "atb972", "atb973", "atb974", "aae013", "aae019", "aae036"]; // tdld 欠费核销 g2 列序
  const QQ97 = ["aac003", "aac002", "atc931", "atc93e", "atb9a1", "atb971", "atb974", "atb973", "dzzy", "aae019", "aae036"]; // tdld qqjl 网格列序
  const T96G = ["aae002", "atb931", "atc937", "atb961", "atb962", "atb96z", "aae019", "aae036"]; // tdlt grid_1 列序(2 fixed+6 header·tdlt_cont.jsp :75-86)
  const T98G = ["aae002", "atc937", "atb931", "atb982", "atb981", "tb98_aae013", "atb961", "aae114", "tb98_aae019", "tb98_aae036"]; // tdlt tab1 grid_2 列序(5 fixed+5 header·:96-109)
  const TAB93 = ["atb931", "aaa031"]; // tdlt tab2 grid_3 两 fixed 列(:154-157·header 空)
  const T98G4 = ["aae002", "atc937", "atb931", "atb982", "atb981", "tb98_aae013", "aae114", "tb98_aae019", "tb98_aae036"]; // tdlt tab2 grid_4 列序(5 fixed+4 header·:164-176)
  const Z98 = ["aae002", "atb931", "atc937", "atb982", "atb981", "tb98_aae013", "aae114", "tb98_aae019", "tb98_aae036", "aae119", "aae136"]; // tdlz grid_1 列序(5 fixed+6 header·tdlz_cont.jsp)

  WB.pages.funds = {
    template: `
      <div class="page">
        <el-tabs v-model="st.sub">
        <!-- ═══ tdls 到账（个人） ═══ -->
        <el-tab-pane name="tdls" label="到账（个人）">
          <el-form inline size="small" @submit.prevent>
            <el-form-item label="公民身份号码">
              <el-input :model-value="st.s.person.aac002 || ''" readonly style="width:150px" placeholder="捞人后带出">
                <template #append><el-button @click="qpOpen('s')">捞人</el-button></template>
              </el-input>
            </el-form-item>
            <el-form-item label="姓名"><el-input :model-value="st.s.person.aac003 || ''" readonly style="width:100px"/></el-form-item>
            <el-form-item label="结算单元名称"><el-input :model-value="st.s.person.atb931 || ''" readonly style="width:160px"/></el-form-item>
            <wb-dsf-tip menu="人才派遣管理›资金管理›到账（个人）" page="td/l/s tdls_cont" area="查询" btn="新增到账信息"
              note="旧 doAdd(tdls_cont.js:50-79): person 门→DialogUtil 到账信息新增弹窗">
              <el-button type="primary" @click="sAdd()">新增到账信息</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›资金管理›到账（个人）" page="td/l/s tdls_cont" area="查询" btn="删除到账"
              note="旧 doDel(:81-113): TB9A 守卫→dstatus='-1'">
              <el-button type="danger" @click="sDel()">删除到账</el-button>
            </wb-dsf-tip>
          </el-form>
          <el-table :data="st.s.rows" size="small" border :height="tH(360)" :loading="st.s.busy"
            @selection-change="rows => st.s.sel = rows">
            <el-table-column type="selection" width="36"/>
            <el-table-column v-for="c in S9" :key="c" :prop="c" :label="zh(c)" min-width="100">
              <template v-if="c==='atb971'" #default="{ row }">{{ c937fmt(row) }}</template>
            </el-table-column>
          </el-table>
          <wb-pager :page="st.s.page" :page-size="st.s.pageSize" :total="st.s.total" @change="sPage"/>
          <el-dialog v-model="st.s.dlg.open" title="到账信息新增" width="560px">
            <el-form label-width="110px" size="small">
              <el-form-item label="到账金额(atb971)" required>
                <el-input-number v-model="st.s.dlg.atb971" :precision="2" :controls="false" style="width:200px"
                  @change="() => {}" placeholder="保存时 atb973=parseFloat(atb971) 联动(:28)"/>
              </el-form-item>
              <el-form-item label="到账时间(atb974)" required>
                <el-date-picker v-model="st.s.dlg.atb974" type="datetime" value-format="YYYY-MM-DD HH:mm:ss" style="width:200px"/>
              </el-form-item>
              <el-form-item label="备注(aae013)">
                <el-input v-model="st.s.dlg.aae013" style="width:320px"/>
              </el-form-item>
              <el-form-item label="经办人"><el-input :model-value="api.store.oper.aae019 || ''" readonly style="width:160px"/></el-form-item>
            </el-form>
            <template #footer>
              <wb-dsf-tip menu="人才派遣管理›资金管理›到账（个人）" page="td/l/s tdls_dialog_addmodify" area="到账信息新增弹窗" btn="保存"
                note="旧 doSave(addmodify.js:57-64): REQ-5018ceaa tb97Store 保存(resetForm :32-53 十七默认 verbatim)">
                <el-button type="primary" :loading="st.s.dlg.busy" @click="sAddSave()">保存</el-button>
              </wb-dsf-tip>
              <el-button @click="st.s.dlg.open = false">关闭</el-button>
            </template>
          </el-dialog>
        </el-tab-pane>

        <!-- ═══ tdld 到账（个人转账确认） ═══ -->
        <el-tab-pane name="tdld" label="到账（个人转账确认）">
          <el-form inline size="small" @submit.prevent>
            <el-form-item label="公民身份号码">
              <el-input :model-value="st.d.person.aac002 || ''" readonly style="width:150px" placeholder="捞人后带出">
                <template #append><el-button @click="qpOpen('d')">捞人</el-button></template>
              </el-input>
            </el-form-item>
            <el-form-item label="姓名"><el-input :model-value="st.d.person.aac003 || ''" readonly style="width:100px"/></el-form-item>
            <el-form-item label="结算单元名称"><el-input :model-value="st.d.person.atb931 || ''" readonly style="width:160px"/></el-form-item>
            <wb-dsf-tip menu="人才派遣管理›资金管理›到账（个人转账确认）" page="td/l/d tdld_cont" area="已确认查询" btn="查询已确认到账"
              note="旧 doQuery(tdld_cont.js:64-81): createCondition(form_1)+atb976='2' atb973>0 dstatus='1'">
              <el-button type="primary" @click="st.d.page = 1; dQuery()">查询已确认到账</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›资金管理›到账（个人转账确认）" page="td/l/d tdld_cont" area="单位池查询" btn="查询"
              note="旧 doQuery1 第二定义(:82-99): atb976='1' 单位池(hoisting 后者胜·quirk①)">
              <el-button @click="st.d.page = 1; dQuery1()">查询</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›资金管理›到账（个人转账确认）" page="td/l/d tdld_cont" area="条件区" btn="重置"
              note="旧 btn_reset onClear=resetForm1(:5/:43-49)">
              <el-button @click="dReset2()">重置</el-button>
            </wb-dsf-tip>
          </el-form>
          <el-form inline size="small" @submit.prevent>
            <el-form-item label="经办日期从"><el-date-picker v-model="st.d.q2.d1" type="date" value-format="YYYY-MM-DD" style="width:130px"/></el-form-item>
            <el-form-item label="至"><el-date-picker v-model="st.d.q2.d2" type="date" value-format="YYYY-MM-DD" style="width:130px"/></el-form-item>
            <el-form-item label="到账主体名称"><el-input v-model="st.d.q2.aab004" style="width:150px"/></el-form-item>
          </el-form>
          <el-table :data="st.d.rows" size="small" border :height="tH(380)" :loading="st.d.busy"
            @selection-change="rows => st.d.sel = rows">
            <el-table-column type="selection" width="36"/>
            <el-table-column v-for="c in D10" :key="c" :prop="c" :label="zh(c)" min-width="100">
              <template v-if="c==='atb971'" #default="{ row }">{{ c937fmt(row) }}</template>
            </el-table-column>
          </el-table>
          <wb-pager :page="st.d.page" :page-size="st.d.pageSize" :total="st.d.total" @change="dPage"/>
          <div style="margin-top:8px">
            <wb-dsf-tip menu="人才派遣管理›资金管理›到账（个人转账确认）" page="td/l/d tdld_cont" area="操作" btn="到账确认"
              note="旧 doCon(:100-152): TB97 已核销守卫→八字段+atb976='2'→刷新走单位池(quirk①)">
              <el-button type="primary" @click="dCon()">到账确认</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›资金管理›到账（个人转账确认）" page="td/l/d tdld_cont" area="操作" btn="取消确认到账"
              note="旧 doDel(:153-193): 守卫→atc900='-1'+清七字段+atb976='1'">
              <el-button type="danger" @click="dDel()">取消确认到账</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›资金管理›到账（个人转账确认）" page="td/l/d tdld_cont" area="操作" btn="欠费核销"
              note="旧 doView2(:213-231)→tdld_dialog 双 grid→PRC_个人欠费核销">
              <el-button @click="dView2()">欠费核销</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›资金管理›到账（个人转账确认）" page="td/l/d tdld_cont" area="操作" btn="历史核销记录"
              note="旧 doView1(:194-212)→qqjl 弹窗→PRC_取消个人核销">
              <el-button @click="dView1()">历史核销记录</el-button>
            </wb-dsf-tip>
          </div>

          <!-- 欠费核销弹窗(tdld_dialog: g1=v_tc93_ab01 欠费单选·g2=tb97Store_2 到账多选) -->
          <el-dialog v-model="st.d.hx.open" title="欠费核销" width="960px" top="4vh">
            <div style="font-size:12px;color:#909399;margin-bottom:6px">欠费信息(qfje&lt;&gt;0 and atc93w='1' and atc900=X·单选) / 到账信息(atb976='2' and atb973&gt;0·多选)</div>
            <el-table :data="st.d.hx.g1" size="small" border :height="tH(300)" highlight-current-row
              @current-change="row => st.d.hx.g1sel = row">
              <el-table-column v-for="c in HX93" :key="c" :prop="c" :label="zh(c)" min-width="90"/>
            </el-table>
            <el-table :data="st.d.hx.g2" size="small" border :height="tH(300)" style="margin-top:8px"
              @selection-change="rows => st.d.hx.g2sel = rows">
              <el-table-column type="selection" width="36"/>
              <el-table-column v-for="c in HX97" :key="c" :prop="c" :label="zh(c)" min-width="90"/>
            </el-table>
            <template #footer>
              <wb-dsf-tip menu="人才派遣管理›资金管理›到账（个人转账确认）" page="td/l/d tdld_dialog" area="欠费核销弹窗" btn="核销"
                note="旧 doQxhx(dialog.js:33-80): PRC_个人欠费核销(atc930, atb970串, aae011); error 分支旧调未定义函数=不刷新(quirk②)">
                <el-button type="primary" @click="hxDo()">核销</el-button>
              </wb-dsf-tip>
              <el-button @click="st.d.hx.open = false">关闭</el-button>
            </template>
          </el-dialog>

          <!-- 历史核销记录弹窗(qqjl: v_tb9a_grStore_1+日期预填今天 quirk⑤) -->
          <el-dialog v-model="st.d.qq.open" title="历史核销信息" width="960px" top="4vh">
            <el-form inline size="small" @submit.prevent>
              <el-form-item label="经办日期从"><el-date-picker v-model="st.d.qq.d1" type="date" value-format="YYYY-MM-DD" style="width:130px"/></el-form-item>
              <el-form-item label="至"><el-date-picker v-model="st.d.qq.d2" type="date" value-format="YYYY-MM-DD" style="width:130px"/></el-form-item>
              <el-button size="small" @click="st.d.qq.page = 1; qqQuery()">查询</el-button>
              <el-button size="small" @click="st.d.qq.d1 = _dstr(new Date()); st.d.qq.d2 = _dstr(new Date()); st.d.qq.page = 1; qqQuery()">重置</el-button>
            </el-form>
            <el-table :data="st.d.qq.rows" size="small" border :height="tH(340)" highlight-current-row
              @current-change="row => st.d.qq.sel = row">
              <el-table-column v-for="c in QQ97" :key="c" :prop="c" :label="zh(c)" min-width="90"/>
            </el-table>
            <wb-pager :page="st.d.qq.page" :page-size="200" :total="st.d.qq.total"
              @change="(p) => { st.d.qq.page = p; qqQuery(); }"/>
            <template #footer>
              <wb-dsf-tip menu="人才派遣管理›资金管理›到账（个人转账确认）" page="td/l/d tdld_dialog_qqjl" area="历史核销弹窗" btn="取消核销"
                note="旧 doQxhx(qqjl.js:41-76): PRC_取消个人核销(atb9a0, aae011)">
                <el-button type="primary" @click="qqCancel()">取消核销</el-button>
              </wb-dsf-tip>
              <el-button @click="st.d.qq.open = false">关闭</el-button>
            </template>
          </el-dialog>
        </el-tab-pane>

        <!-- ═══ tdlw 单位欠费核销(双模式 tab) ═══ -->
        <el-tab-pane name="tdlw" label="单位欠费核销">
          <el-tabs v-model="st.w.tab">
            <el-tab-pane name="1" label="1欠费N到账">
              <el-form inline size="small" @submit.prevent>
                <el-form-item label="费用清单月"><el-input v-model="st.w.t1.q1.aae002" style="width:90px"/></el-form-item>
                <el-form-item label="结算单元名称"><el-input v-model="st.w.t1.q1.atb931" style="width:140px"/></el-form-item>
                <el-form-item label="欠费标识"><el-input v-model="st.w.t1.q1.atb96z" style="width:80px"/></el-form-item>
                <el-form-item label="经办日期从"><el-date-picker v-model="st.w.t1.q1.d1" type="date" value-format="YYYY-MM-DD" style="width:130px"/></el-form-item>
                <el-form-item label="至"><el-date-picker v-model="st.w.t1.q1.d2" type="date" value-format="YYYY-MM-DD" style="width:130px"/></el-form-item>
                <el-form-item label="派遣单位名称"><el-input v-model="st.w.t1.q1.aab004" style="width:150px"/></el-form-item>
                <wb-dsf-tip menu="人才派遣管理›资金管理›单位欠费核销" page="td/l/w tdlw_cont" area="tab1 欠费查询" btn="查询"
                  note="旧 doTab1Query(:72-91): v_tb96Store atb96z>='1'[+非leader zzz011]+联到账查询(:90)">
                  <el-button type="primary" @click="st.w.t1.p1 = 1; wT1Query()">查询</el-button>
                </wb-dsf-tip>
                <el-button size="small" @click="st.w.t1.q1 = { aae002: _ym(), atb931: '', atb96z: '', d1: '', d2: '', aab004: '' }; st.w.t1.p1 = 1">重置</el-button>
              </el-form>
              <el-table :data="st.w.t1.g1" size="small" border :height="tH(430)" :loading="st.w.t1.b1"
                @selection-change="rows => st.w.t1.g1sel = rows" @current-change="wT1Sel">
                <el-table-column type="selection" width="36"/>
                <el-table-column v-for="c in W96T1" :key="c" :prop="c" :label="zh(c)" min-width="95"/>
              </el-table>
              <wb-pager :page="st.w.t1.p1" :page-size="10" :total="st.w.t1.t1" @change="wT1Page"/>
              <el-form inline size="small" @submit.prevent style="margin-top:8px">
                <el-form-item label="经办日期从"><el-date-picker v-model="st.w.t1.q2.d1" type="date" value-format="YYYY-MM-DD" style="width:130px"/></el-form-item>
                <el-form-item label="至"><el-date-picker v-model="st.w.t1.q2.d2" type="date" value-format="YYYY-MM-DD" style="width:130px"/></el-form-item>
                <el-form-item label="派遣单位名称"><el-input v-model="st.w.t1.q2.aab004" style="width:150px"/></el-form-item>
                <wb-dsf-tip menu="人才派遣管理›资金管理›单位欠费核销" page="td/l/w tdlw_cont" area="tab1 到账查询" btn="查询"
                  note="旧 doTab1Query1(:92-105): tb97Store_grid atb976 in('1','9') atb973>0">
                  <el-button type="primary" @click="st.w.t1.p2 = 1; wT1Query1()">查询</el-button>
                </wb-dsf-tip>
                <el-button size="small" @click="st.w.t1.q2 = { d1: '', d2: '', aab004: '' }; st.w.t1.p2 = 1">重置</el-button>
              </el-form>
              <el-table :data="st.w.t1.g2" size="small" border :height="tH(430)" :loading="st.w.t1.b2"
                @selection-change="rows => st.w.t1.g2sel = rows">
                <el-table-column type="selection" width="36"/>
                <el-table-column v-for="c in W97" :key="c" :prop="c" :label="zh(c)" min-width="95"/>
              </el-table>
              <wb-pager :page="st.w.t1.p2" :page-size="10" :total="st.w.t1.t2" @change="wT1Page2"/>
              <div style="margin-top:8px">
                <wb-dsf-tip menu="人才派遣管理›资金管理›单位欠费核销" page="td/l/w tdlw_cont" area="tab1 操作" btn="欠费核销"
                  note="旧 doTab1Hx(:124-172): PRC_单位欠费核销(atb960, atb970串, aae011)">
                  <el-button type="primary" @click="wT1Hx()">欠费核销</el-button>
                </wb-dsf-tip>
                <wb-dsf-tip menu="人才派遣管理›资金管理›单位欠费核销" page="td/l/w tdlw_cont" area="tab1 操作" btn="一次性费用核销"
                  note="旧 doAdd(:173-202)→view3 弹窗→PRC_单位一次性核销(确认清欠？)">
                  <el-button type="warning" @click="wT1Ycx()">一次性费用核销</el-button>
                </wb-dsf-tip>
                <wb-dsf-tip menu="人才派遣管理›资金管理›单位欠费核销" page="td/l/w tdlw_cont" area="tab1 操作" btn="费用清单"
                  note="旧 doTab1View1(:40-63) 实开 td/l/s/tdls_dialog.jsp=忠实死面(quirk⑥)">
                  <el-button @click="wFeeDead()">费用清单</el-button>
                </wb-dsf-tip>
                <wb-dsf-tip menu="人才派遣管理›资金管理›单位欠费核销" page="td/l/w tdlw_cont" area="tab1 操作" btn="历史核销记录"
                  note="旧 doTab1View2(:203-224)→view1 弹窗→PRC_取消单位核销">
                  <el-button @click="wH1Open()">历史核销记录</el-button>
                </wb-dsf-tip>
                <wb-dsf-tip menu="人才派遣管理›资金管理›单位欠费核销" page="td/l/w tdlw_cont" area="tab1 操作" btn="历史一次性费用核销记录"
                  note="旧 doTab1View3(:225-246)→view4 弹窗→PRC_取消单位一次性核销">
                  <el-button @click="wH4Open()">历史一次性费用核销记录</el-button>
                </wb-dsf-tip>
              </div>
            </el-tab-pane>
            <el-tab-pane name="2" label="N欠费1到账">
              <el-form inline size="small" @submit.prevent>
                <el-form-item label="费用清单月"><el-input :model-value="st.w.t1.q1.aae002" readonly style="width:90px"/></el-form-item>
                <el-form-item label="结算单元名称"><el-input :model-value="st.w.t1.q1.atb931" readonly style="width:140px"/></el-form-item>
                <el-form-item label="欠费标识"><el-input :model-value="st.w.t1.q1.atb96z" readonly style="width:80px"/></el-form-item>
                <el-form-item label="派遣单位名称"><el-input :model-value="st.w.t1.q1.aab004" readonly style="width:150px"/></el-form-item>
                <wb-dsf-tip menu="人才派遣管理›资金管理›单位欠费核销" page="td/l/w tdlw_cont" area="tab2 欠费查询" btn="查询"
                  note="旧 doTab2Query(:272-291): createCondition('tab1_form_1') 误引 tab1 表单(quirk③·本面条件区只读展示=取值来源)">
                  <el-button type="primary" @click="st.w.t2.p1 = 1; wT2Query()">查询</el-button>
                </wb-dsf-tip>
              </el-form>
              <el-table :data="st.w.t2.g1" size="small" border :height="tH(430)" :loading="st.w.t2.b1"
                @selection-change="rows => st.w.t2.g1sel = rows">
                <el-table-column type="selection" width="36"/>
                <el-table-column v-for="c in W96T2" :key="c" :prop="c" :label="zh(c)" min-width="95"/>
              </el-table>
              <wb-pager :page="st.w.t2.p1" :page-size="10" :total="st.w.t2.t1" @change="wT2Page"/>
              <el-form inline size="small" @submit.prevent style="margin-top:8px">
                <el-form-item label="经办日期从"><el-date-picker v-model="st.w.t2.q2.d1" type="date" value-format="YYYY-MM-DD" style="width:130px"/></el-form-item>
                <el-form-item label="至"><el-date-picker v-model="st.w.t2.q2.d2" type="date" value-format="YYYY-MM-DD" style="width:130px"/></el-form-item>
                <el-form-item label="派遣单位名称"><el-input v-model="st.w.t2.q2.aab004" style="width:150px"/></el-form-item>
                <wb-dsf-tip menu="人才派遣管理›资金管理›单位欠费核销" page="td/l/w tdlw_cont" area="tab2 到账查询" btn="查询"
                  note="旧 doTab2Query1(:292-305): createCondition('tab2_form_2')=tab2 自己表单">
                  <el-button type="primary" @click="st.w.t2.p2 = 1; wT2Query1()">查询</el-button>
                </wb-dsf-tip>
                <el-button size="small" @click="st.w.t2.q2 = { d1: '', d2: '', aab004: '' }; st.w.t2.p2 = 1">重置</el-button>
              </el-form>
              <el-table :data="st.w.t2.g2" size="small" border :height="tH(430)" :loading="st.w.t2.b2"
                highlight-current-row @current-change="row => { if (row) st.w.t2.g2sel = row; }">
                <el-table-column v-for="c in W97" :key="c" :prop="c" :label="zh(c)" min-width="95"/>
              </el-table>
              <wb-pager :page="st.w.t2.p2" :page-size="10" :total="st.w.t2.t2" @change="wT2Page2"/>
              <div style="margin-top:8px">
                <wb-dsf-tip menu="人才派遣管理›资金管理›单位欠费核销" page="td/l/w tdlw_cont" area="tab2 操作" btn="欠费核销"
                  note="旧 doTab2Hx(:321-369): N欠费串×1到账→PRC_单位欠费核销(确认文案『核销选中欠费数据』:336)">
                  <el-button type="primary" @click="wT2Hx()">欠费核销</el-button>
                </wb-dsf-tip>
                <wb-dsf-tip menu="人才派遣管理›资金管理›单位欠费核销" page="td/l/w tdlw_cont" area="tab2 操作" btn="费用清单"
                  note="旧 doTab2View1(:248-271) 同 tab1=忠实死面(quirk⑥)">
                  <el-button @click="wFeeDead()">费用清单</el-button>
                </wb-dsf-tip>
                <wb-dsf-tip menu="人才派遣管理›资金管理›单位欠费核销" page="td/l/w tdlw_cont" area="tab2 操作" btn="历史核销记录"
                  note="旧 doTab2View2(:370-391)→view1 弹窗(与 tab1 同窗)">
                  <el-button @click="wH1Open()">历史核销记录</el-button>
                </wb-dsf-tip>
              </div>
            </el-tab-pane>
          </el-tabs>

          <!-- 一次性费用核销弹窗(view3: tb9aStore_1 表单+确认清欠？) -->
          <el-dialog v-model="st.w.ycx.open" title="欠费核销" width="520px">
            <el-form label-width="110px" size="small">
              <el-form-item label="清欠金额(atb9a1)" required>
                <el-input-number v-model="st.w.ycx.atb9a1" :precision="2" :controls="false" style="width:200px"/>
              </el-form-item>
              <el-form-item label="备注(aae013)"><el-input v-model="st.w.ycx.aae013" style="width:280px"/></el-form-item>
              <el-form-item label="经办人"><el-input :model-value="api.store.oper.aae019 || ''" readonly style="width:160px"/></el-form-item>
              <el-form-item label="经办机构"><el-input :model-value="api.store.oper.aae020 || ''" readonly style="width:160px"/></el-form-item>
            </el-form>
            <template #footer>
              <wb-dsf-tip menu="人才派遣管理›资金管理›单位欠费核销" page="td/l/w tdlw_dialog_view3" area="一次性核销弹窗" btn="保存"
                note="旧 doSave(view3.js:19-52): 确认清欠？→PRC_单位一次性核销(atb970, atb9a1, aae013, aae011)">
                <el-button type="primary" :loading="st.w.ycx.busy" @click="wYcxSave()">保存</el-button>
              </wb-dsf-tip>
              <el-button @click="st.w.ycx.open = false">关闭</el-button>
            </template>
          </el-dialog>

          <!-- 历史核销信息弹窗(view1: v_tb9aStore_1 dzzt 无·aab004 like) -->
          <el-dialog v-model="st.w.h1.open" title="历史核销信息" width="960px" top="4vh">
            <el-form inline size="small" @submit.prevent>
              <el-form-item label="经办日期从"><el-date-picker v-model="st.w.h1.d1" type="date" value-format="YYYY-MM-DD" style="width:130px"/></el-form-item>
              <el-form-item label="至"><el-date-picker v-model="st.w.h1.d2" type="date" value-format="YYYY-MM-DD" style="width:130px"/></el-form-item>
              <el-form-item label="派遣单位名称"><el-input v-model="st.w.h1.aab004" style="width:150px"/></el-form-item>
              <el-button size="small" @click="st.w.h1.page = 1; wH1Query()">查询</el-button>
              <el-button size="small" @click="st.w.h1.d1 = _dstr(new Date()); st.w.h1.d2 = _dstr(new Date()); st.w.h1.aab004 = ''; st.w.h1.page = 1; wH1Query()">重置</el-button>
            </el-form>
            <el-table :data="st.w.h1.rows" size="small" border :height="tH(340)" highlight-current-row
              @current-change="row => st.w.h1.sel = row">
              <el-table-column v-for="c in WH1" :key="c" :prop="c" :label="zh(c)" min-width="90"/>
            </el-table>
            <wb-pager :page="st.w.h1.page" :page-size="200" :total="st.w.h1.total"
              @change="(p) => { st.w.h1.page = p; wH1Query(); }"/>
            <template #footer>
              <wb-dsf-tip menu="人才派遣管理›资金管理›单位欠费核销" page="td/l/w tdlw_dialog_view1" area="历史核销弹窗" btn="取消核销"
                note="旧 doQxhx(view1.js:44-78): PRC_取消单位核销(atb9a0, aae011)">
                <el-button type="primary" @click="wH1Cancel()">取消核销</el-button>
              </wb-dsf-tip>
              <el-button @click="st.w.h1.open = false">关闭</el-button>
            </template>
          </el-dialog>

          <!-- 历史一次性费用核销信息弹窗(view4: v_tb9a_ycxStore_1+dzzt 到账主体 like) -->
          <el-dialog v-model="st.w.h4.open" title="历史一次性费用核销信息" width="960px" top="4vh">
            <el-form inline size="small" @submit.prevent>
              <el-form-item label="经办日期从"><el-date-picker v-model="st.w.h4.d1" type="date" value-format="YYYY-MM-DD" style="width:130px"/></el-form-item>
              <el-form-item label="至"><el-date-picker v-model="st.w.h4.d2" type="date" value-format="YYYY-MM-DD" style="width:130px"/></el-form-item>
              <el-form-item label="到账主体"><el-input v-model="st.w.h4.dzzt" style="width:150px"/></el-form-item>
              <el-button size="small" @click="st.w.h4.page = 1; wH4Query()">查询</el-button>
              <el-button size="small" @click="st.w.h4.d1 = _dstr(new Date()); st.w.h4.d2 = _dstr(new Date()); st.w.h4.dzzt = ''; st.w.h4.page = 1; wH4Query()">重置</el-button>
            </el-form>
            <el-table :data="st.w.h4.rows" size="small" border :height="tH(340)" highlight-current-row
              @current-change="row => st.w.h4.sel = row">
              <el-table-column v-for="c in WH4" :key="c" :prop="c" :label="zh(c)" min-width="90"/>
            </el-table>
            <wb-pager :page="st.w.h4.page" :page-size="200" :total="st.w.h4.total"
              @change="(p) => { st.w.h4.page = p; wH4Query(); }"/>
            <template #footer>
              <wb-dsf-tip menu="人才派遣管理›资金管理›单位欠费核销" page="td/l/w tdlw_dialog_view4" area="历史一次性弹窗" btn="取消核销"
                note="旧 doQxhx(view4.js:44-78): PRC_取消单位一次性核销(atb9a0, aae011)">
                <el-button type="primary" @click="wH4Cancel()">取消核销</el-button>
              </wb-dsf-tip>
              <el-button @click="st.w.h4.open = false">关闭</el-button>
            </template>
          </el-dialog>
        </el-tab-pane>

        <!-- ═══ tdlc 工资可发确认(三 tab) ═══ -->
        <el-tab-pane name="tdlc" label="工资可发确认">
          <el-tabs v-model="st.c.tab">
            <el-tab-pane name="1" label="单位清欠记录">
              <el-form inline size="small" @submit.prevent>
                <el-form-item label="清欠/垫付时间从"><el-date-picker v-model="st.c.t1.q1.d1" type="date" value-format="YYYY-MM-DD" style="width:130px"/></el-form-item>
                <el-form-item label="至"><el-date-picker v-model="st.c.t1.q1.d2" type="date" value-format="YYYY-MM-DD" style="width:130px"/></el-form-item>
                <el-form-item label="欠费标识"><el-input v-model="st.c.t1.q1.atb96z" style="width:80px"/></el-form-item>
                <el-form-item label="结算单元名称"><el-input v-model="st.c.t1.q1.atb931" style="width:140px"/></el-form-item>
                <el-form-item label="费用清单月"><el-input v-model="st.c.t1.q1.aae002" style="width:90px"/></el-form-item>
                <el-form-item label="工资发放次数">
                  <el-select v-model="st.c.t1.q1.atc937" clearable style="width:110px">
                    <el-option v-for="o in c937.opts" :key="o.v" :value="o.v" :label="o.zh"/>
                  </el-select>
                </el-form-item>
                <el-form-item label="经办人"><el-input v-model="st.c.t1.q1.aae019" style="width:100px"/></el-form-item>
                <el-form-item label="工资生成标识"><el-input v-model="st.c.t1.q1.atb96y" style="width:80px"/></el-form-item>
                <wb-dsf-tip menu="人才派遣管理›资金管理›工资可发确认" page="td/l/c tdlc_cont" area="tab1 清欠查询" btn="查询"
                  note="旧 doTab1Query(:39-50): v_tb96Store_1 atb96z in('0','2') order atb96x desc">
                  <el-button type="primary" @click="st.c.t1.page = 1; cT1Query()">查询</el-button>
                </wb-dsf-tip>
                <el-button size="small" @click="st.c.t1.q1 = { d1: _dstr(new Date()), d2: _dstr(new Date()), atb96z: '', atb931: '', aae002: '', atc937: '', aae019: api.store.oper.aae019 || '', atb96y: '0' }; st.c.t1.page = 1">重置</el-button>
              </el-form>
              <el-table :data="st.c.t1.rows" size="small" border :height="tH(400)" :loading="st.c.t1.busy"
                @selection-change="rows => st.c.t1.sel = rows">
                <el-table-column type="selection" width="36"/>
                <el-table-column v-for="c in C96T1" :key="c" :prop="c" :label="zh(c)" min-width="95"/>
              </el-table>
              <wb-pager :page="st.c.t1.page" :page-size="st.c.t1.pageSize" :total="st.c.t1.total" @change="cT1Page"/>
              <el-form inline size="small" @submit.prevent style="margin-top:8px">
                <el-form-item label="工资发放年月(ATC8G7)" required>
                  <el-input v-model="st.c.t1.f2.atc8g7" style="width:90px" placeholder="yyyyMM"/>
                </el-form-item>
                <wb-dsf-tip menu="人才派遣管理›资金管理›工资可发确认" page="td/l/c tdlc_cont" area="tab1 操作" btn="生成工资记录"
                  note="旧 doTab1Create(:52-87): ATC8G7 必填门→PRC_生成工资(atb960串, atc8g7, aae011)">
                  <el-button type="primary" @click="cT1Create()">生成工资记录</el-button>
                </wb-dsf-tip>
                <wb-dsf-tip menu="人才派遣管理›资金管理›工资可发确认" page="td/l/c tdlc_cont" area="tab1 操作" btn="查看费用清单"
                  note="旧 doTab1View1(:88-119)→bdeb761c 报表 iframe(M22 通道·5 参 verbatim)">
                  <el-button @click="cT1Fee()">查看费用清单</el-button>
                </wb-dsf-tip>
                <wb-dsf-tip menu="人才派遣管理›资金管理›工资可发确认" page="td/l/c tdlc_cont" area="tab1 操作" btn="查看清欠信息"
                  note="旧 doTab1View2(:120-139)→view2 弹窗(dstatus='1' and ukey=atb960)">
                  <el-button @click="cT1Qq()">查看清欠信息</el-button>
                </wb-dsf-tip>
                <wb-dsf-tip menu="人才派遣管理›资金管理›工资可发确认" page="td/l/c tdlc_cont" area="tab1 操作" btn="查看垫付信息"
                  note="旧 doTab1View3(:140-159)→view3 弹窗(dstatus='1' and atb982='10' and tkey=atb960)">
                  <el-button @click="cT1Df()">查看垫付信息</el-button>
                </wb-dsf-tip>
              </el-form>

              <!-- 费用清单报表弹窗(bdeb761c·M22 静态复刻通道) -->
              <el-dialog v-model="st.c.t1.rep.open" title="费用清单" width="960px" top="4vh">
                <div style="font-size:12px;color:#909399;margin-bottom:4px">
                  结算单元 {{ st.c.t1.rep.row && st.c.t1.rep.row.atb931 }} · 费用年月 {{ st.c.t1.rep.row && st.c.t1.rep.row.aae002 }} · 次第 {{ st.c.t1.rep.row && st.c.t1.rep.row.atc937 }}
                  <span>(M22 通道 287 批先例·参数 tdlc_dialog_view1.js:22 verbatim)</span>
                </div>
                <iframe :src="st.c.t1.rep.src" style="width:100%;height:560px;border:1px solid #ebeef5;background:#fff"
                  title="费用清单报表(bdeb761c·M22 静态复刻)"></iframe>
              </el-dialog>

              <!-- 清欠记录弹窗(view2) -->
              <el-dialog v-model="st.c.qq.open" title="清欠记录" width="960px" top="4vh">
                <el-table :data="st.c.qq.rows" size="small" border :height="tH(360)" :loading="st.c.qq.busy">
                  <el-table-column v-for="c in CV2" :key="c" :prop="c" :label="zh(c)" min-width="90"/>
                </el-table>
                <wb-pager :page="st.c.qq.page" :page-size="200" :total="st.c.qq.total"
                  @change="(p) => { st.c.qq.page = p; cQqLoad(); }"/>
                <template #footer><el-button @click="st.c.qq.open = false">关闭</el-button></template>
              </el-dialog>

              <!-- 垫付记录弹窗(view3) -->
              <el-dialog v-model="st.c.df.open" title="垫付记录" width="960px" top="4vh">
                <el-table :data="st.c.df.rows" size="small" border :height="tH(360)" :loading="st.c.df.busy">
                  <el-table-column v-for="c in CV3" :key="c" :prop="c" :label="zh(c)" min-width="90"/>
                </el-table>
                <wb-pager :page="st.c.df.page" :page-size="200" :total="st.c.df.total"
                  @change="(p) => { st.c.df.page = p; cDfLoad(); }"/>
                <template #footer><el-button @click="st.c.df.open = false">关闭</el-button></template>
              </el-dialog>
            </el-tab-pane>

            <el-tab-pane name="2" label="工资生成记录">
              <el-form inline size="small" @submit.prevent>
                <el-form-item label="发放年月"><el-input v-model="st.c.t2.q1.atc8g7" style="width:90px"/></el-form-item>
                <el-form-item label="经办人"><el-input v-model="st.c.t2.q1.aae019" style="width:100px"/></el-form-item>
                <el-form-item label="工资状态">
                  <el-select v-model="st.c.t2.q1.atc8m3" clearable style="width:120px">
                    <el-option v-for="o in c83.opts" :key="o.v" :value="o.v" :label="o.zh"/>
                  </el-select>
                </el-form-item>
                <el-form-item label="经办日期从"><el-date-picker v-model="st.c.t2.q1.d1" type="date" value-format="YYYY-MM-DD" style="width:130px"/></el-form-item>
                <el-form-item label="至"><el-date-picker v-model="st.c.t2.q1.d2" type="date" value-format="YYYY-MM-DD" style="width:130px"/></el-form-item>
                <el-form-item label="结算单元名称"><el-input v-model="st.c.t2.q1.atb931" style="width:140px"/></el-form-item>
                <el-form-item label="工资所属年月"><el-input v-model="st.c.t2.q1.atc931" style="width:90px"/></el-form-item>
                <el-form-item label="发放次数">
                  <el-select v-model="st.c.t2.q1.atc937" clearable style="width:110px">
                    <el-option v-for="o in c937.opts" :key="o.v" :value="o.v" :label="o.zh"/>
                  </el-select>
                </el-form-item>
                <wb-dsf-tip menu="人才派遣管理›资金管理›工资可发确认" page="td/l/c tdlc_cont" area="tab2 工资查询" btn="查询"
                  note="旧 doTab2Query(:173-185): tc8mStore_tab2_1 isempty=0 order atc8m0 desc">
                  <el-button type="primary" @click="st.c.t2.page = 1; cT2Query()">查询</el-button>
                </wb-dsf-tip>
                <el-button size="small" @click="st.c.t2.q1 = { atc8g7: _ym(), aae019: api.store.oper.aae019 || '', atc8m3: '', d1: '', d2: '', atb931: '', atc931: '', atc937: '' }; st.c.t2.page = 1">重置</el-button>
              </el-form>
              <el-table :data="st.c.t2.rows" size="small" border :height="tH(400)" :loading="st.c.t2.busy"
                @selection-change="rows => st.c.t2.sel = rows">
                <el-table-column type="selection" width="36"/>
                <el-table-column v-for="c in C8M" :key="c" :prop="c" :label="zh(c)" min-width="95"/>
              </el-table>
              <wb-pager :page="st.c.t2.page" :page-size="st.c.t2.pageSize" :total="st.c.t2.total" @change="cT2Page"/>
              <div style="margin-top:8px">
                <wb-dsf-tip menu="人才派遣管理›资金管理›工资可发确认" page="td/l/c tdlc_cont" area="tab2 操作" btn="提交财务"
                  note="旧 doTab2Com(:186-216): PRC_工资提交_批量(prmTkey串, '1', aae011)·成功文案硬编码『操作成功！』(:207)">
                  <el-button type="primary" @click="cT2Com('1')">提交财务</el-button>
                </wb-dsf-tip>
                <wb-dsf-tip menu="人才派遣管理›资金管理›工资可发确认" page="td/l/c tdlc_cont" area="tab2 操作" btn="取消提交财务"
                  note="旧 doTab2Cancel(:217-247): 同 PRC flag='2'(:226)">
                  <el-button type="danger" @click="cT2Com('2')">取消提交财务</el-button>
                </wb-dsf-tip>
                <wb-dsf-tip menu="人才派遣管理›资金管理›工资可发确认" page="td/l/c tdlc_cont" area="tab2 操作" btn="查看工资明细"
                  note="旧 doTab2View1(:248-273)→view4 弹窗(isempty==0→bbb002 is not null)">
                  <el-button @click="cT2Det()">查看工资明细</el-button>
                </wb-dsf-tip>
              </div>
              <!-- 工资明细弹窗(view4·tab2/tab3 共弹窗形, 新面各自弹窗=同数据面) -->
              <el-dialog v-model="st.c.t2.det.open" title="工资明细" width="960px" top="4vh">
                <el-table :data="st.c.t2.det.rows" size="small" border :height="tH(360)" :loading="st.c.t2.det.busy">
                  <el-table-column v-for="c in CV4" :key="c" :prop="c" :label="zh(c)" min-width="90"/>
                </el-table>
                <template #footer><el-button @click="st.c.t2.det.open = false">关闭</el-button></template>
              </el-dialog>
            </el-tab-pane>

            <el-tab-pane name="3" label="工资有误记录">
              <el-form inline size="small" @submit.prevent>
                <el-form-item label="发放年月"><el-input v-model="st.c.t3.q1.atc8g7" style="width:90px"/></el-form-item>
                <el-form-item label="经办人"><el-input v-model="st.c.t3.q1.aae019" style="width:100px"/></el-form-item>
                <el-form-item label="工资状态">
                  <el-select v-model="st.c.t3.q1.atc8m3" clearable style="width:120px">
                    <el-option v-for="o in c83.opts" :key="o.v" :value="o.v" :label="o.zh"/>
                  </el-select>
                </el-form-item>
                <el-form-item label="经办日期从"><el-date-picker v-model="st.c.t3.q1.d1" type="date" value-format="YYYY-MM-DD" style="width:130px"/></el-form-item>
                <el-form-item label="经办日期至"><el-date-picker v-model="st.c.t3.q1.d2" type="date" value-format="YYYY-MM-DD" style="width:130px"/></el-form-item>
                <el-form-item label="结算单元名称"><el-input v-model="st.c.t3.q1.atb931" style="width:140px"/></el-form-item>
                <el-form-item label="工资所属年月"><el-input v-model="st.c.t3.q1.atc931" style="width:90px"/></el-form-item>
                <el-form-item label="发放次数">
                  <el-select v-model="st.c.t3.q1.atc937" clearable style="width:110px">
                    <el-option v-for="o in c937.opts" :key="o.v" :value="o.v" :label="o.zh"/>
                  </el-select>
                </el-form-item>
                <wb-dsf-tip menu="人才派遣管理›资金管理›工资可发确认" page="td/l/c tdlc_cont" area="tab3 工资查询" btn="查询"
                  note="旧 doTab3Query(:287-299): isempty>0 order atc8m0 desc">
                  <el-button type="primary" @click="st.c.t3.page = 1; cT3Query()">查询</el-button>
                </wb-dsf-tip>
                <el-button size="small" @click="st.c.t3.q1 = { atc8g7: _ym(), aae019: api.store.oper.aae019 || '', atc8m3: '', d1: '', d2: '', atb931: '', atc931: '', atc937: '' }; st.c.t3.page = 1">重置</el-button>
              </el-form>
              <el-table :data="st.c.t3.rows" size="small" border :height="tH(400)" :loading="st.c.t3.busy"
                @selection-change="rows => st.c.t3.sel = rows">
                <el-table-column type="selection" width="36"/>
                <el-table-column v-for="c in C8M" :key="c" :prop="c" :label="zh(c)" min-width="95"/>
              </el-table>
              <wb-pager :page="st.c.t3.page" :page-size="st.c.t3.pageSize" :total="st.c.t3.total" @change="cT3Page"/>
              <div style="margin-top:8px">
                <wb-dsf-tip menu="人才派遣管理›资金管理›工资可发确认" page="td/l/c tdlc_cont" area="tab3 操作" btn="重新生成工资"
                  note="旧 doTab3Com(:300-331): PRC_单笔生成工资(行atc931→aae002参 quirk⑦, atb930, atc937, atc8g7, aae011)">
                  <el-button type="primary" @click="cT3Com()">重新生成工资</el-button>
                </wb-dsf-tip>
                <wb-dsf-tip menu="人才派遣管理›资金管理›工资可发确认" page="td/l/c tdlc_cont" area="tab3 操作" btn="查看工资明细"
                  note="旧 doTab3View1(:332-357)→view4 弹窗(isempty>0→bbb002 is null·nl 操作=引擎 433 增补申报)">
                  <el-button @click="cT3Det()">查看工资明细</el-button>
                </wb-dsf-tip>
              </div>
              <el-dialog v-model="st.c.t3.det.open" title="工资明细" width="960px" top="4vh">
                <el-table :data="st.c.t3.det.rows" size="small" border :height="tH(360)" :loading="st.c.t3.det.busy">
                  <el-table-column v-for="c in CV4" :key="c" :prop="c" :label="zh(c)" min-width="90"/>
                </el-table>
                <template #footer><el-button @click="st.c.t3.det.open = false">关闭</el-button></template>
              </el-dialog>
            </el-tab-pane>
          </el-tabs>
        </el-tab-pane>

        <!-- ═══ tdlt 垫付申请(td/l/t·双模式 tab·单433 子波3) ═══ -->
        <el-tab-pane name="tdlt" label="垫付申请">
          <el-tabs v-model="st.t.tab">
            <el-tab-pane name="1" label="费用核算后垫付">
              <el-form inline size="small" @submit.prevent>
                <el-form-item label="费用清单月"><el-input v-model="st.t.q1.aae002" style="width:90px"/></el-form-item>
                <el-form-item label="结算单元名称"><el-input v-model="st.t.q1.atb931" style="width:140px"/></el-form-item>
                <el-form-item label="工资发放次数">
                  <el-select v-model="st.t.q1.atc937" clearable style="width:110px">
                    <el-option v-for="o in c937.opts" :key="o.v" :value="o.v" :label="o.zh"/>
                  </el-select>
                </el-form-item>
                <wb-dsf-tip menu="人才派遣管理›资金管理›垫付申请" page="td/l/t tdlt_cont" area="tab1 查询条件" btn="查询"
                  note="旧 doQuery(tdlt_cont.js:58-76): v_tb96Store_1 atb96z>='1'[+非 leader zzz011] order aae036 desc">
                  <el-button type="primary" @click="st.t.p1 = 1; tQuery()">查询</el-button>
                </wb-dsf-tip>
                <el-button size="small" @click="tReset()">重置</el-button>
              </el-form>
              <el-table :data="st.t.g1" size="small" border :height="tH(200)" :loading="st.t.b1"
                highlight-current-row @current-change="tCheckSel">
                <el-table-column v-for="c in T96G" :key="c" :prop="c" :label="zh(c)" min-width="95">
                  <template v-if="c === 'atc937' || c === 'atb96z'" #default="{ row }">{{ cfmt(row, c) }}</template>
                </el-table-column>
              </el-table>
              <wb-pager :page="st.t.p1" :page-size="200" :total="st.t.t1" @change="tPage"/>
              <div style="margin-top:8px">
                <wb-dsf-tip menu="人才派遣管理›资金管理›垫付申请" page="td/l/t tdlt_cont" area="tab1 grid_1 工具条" btn="费用清单"
                  note="旧 doView1(tdlt_cont.js:34-57): 实开 td/l/s/tdls_dialog.jsp(quirk⑥ 同族三现·忠实死面)">
                  <el-button @click="tView1()">费用清单</el-button>
                </wb-dsf-tip>
              </div>
              <div style="margin-top:8px">
                <div style="font-weight:600;margin-bottom:6px">垫付信息（点上方欠费行带出）</div>
                <el-table :data="st.t.g2" size="small" border :height="tH(180)" :loading="st.t.b2"
                  highlight-current-row @current-change="row => st.t.g2sel = row">
                  <el-table-column v-for="c in T98G" :key="c" :prop="c" :label="zh(c)" min-width="95">
                    <template v-if="c === 'atc937' || c === 'atb982' || c === 'aae114'" #default="{ row }">{{ cfmt(row, c) }}</template>
                  </el-table-column>
                </el-table>
                <wb-pager :page="st.t.p2" :page-size="200" :total="st.t.t2" @change="(p, s) => { st.t.p2 = p; if (st.t.g1sel) tCheckSel(st.t.g1sel); }"/>
                <div style="margin-top:8px">
                  <wb-dsf-tip menu="人才派遣管理›资金管理›垫付申请" page="td/l/t tdlt_cont" area="tab1 grid_2 工具条" btn="全额/差额垫付申请"
                    note="旧 doAdd(tdlt_cont.js:96-131): grid_1 门→confirm『请确认是否为选中的欠费数据申请垫付。』→PRC_单位垫付申请(atb960, aae011)·I065 护栏候单">
                    <el-button type="primary" @click="tAdd()">全额/差额垫付申请</el-button>
                  </wb-dsf-tip>
                  <wb-dsf-tip menu="人才派遣管理›资金管理›垫付申请" page="td/l/t tdlt_cont" area="tab1 grid_2 工具条" btn="部分垫付申请"
                    note="旧 doAdd1(tdlt_cont.js:132-152): grid_1 门→弹窗 flag=A(atb982 预设'20')保存 REQ-01a9500c">
                    <el-button type="primary" @click="tAdd1()">部分垫付申请</el-button>
                  </wb-dsf-tip>
                  <wb-dsf-tip menu="人才派遣管理›资金管理›垫付申请" page="td/l/t tdlt_cont" area="tab1 grid_2 工具条" btn="修改"
                    note="旧 doMod(tdlt_cont.js:153-178): aae114='1' 门『无法修改，原因为该垫付信息已审核』→弹窗 flag=M 回查 REQ-9da61768">
                    <el-button @click="tMod()">修改</el-button>
                  </wb-dsf-tip>
                  <wb-dsf-tip menu="人才派遣管理›资金管理›垫付申请" page="td/l/t tdlt_cont" area="tab1 grid_2 工具条" btn="删除"
                    note="旧 doDel(tdlt_cont.js:179-215): confirm『请确认是否删除此条数据。』→PRC_垫付信息删除(atb980)·error 支 quirk⑨ 不刷新·I065 护栏候单">
                    <el-button type="danger" @click="tDel()">删除</el-button>
                  </wb-dsf-tip>
                </div>
              </div>
            </el-tab-pane>

            <el-tab-pane name="2" label="费用核算前垫付">
              <el-form inline size="small" @submit.prevent>
                <el-form-item label="结算单元名称"><el-input v-model="st.t.q2.atb931" style="width:200px"/></el-form-item>
                <wb-dsf-tip menu="人才派遣管理›资金管理›垫付申请" page="td/l/t tdlt_cont" area="tab2 查询条件" btn="查询"
                  note="旧 doQuery1(tdlt_cont.js:217-235): v_ab01_tb90_tb93Store_1[+非 leader zzz011]·无显式排序(旧同)">
                  <el-button type="primary" @click="st.t.p3 = 1; tQuery2()">查询</el-button>
                </wb-dsf-tip>
                <el-button size="small" @click="tReset2()">重置</el-button>
              </el-form>
              <el-table :data="st.t.g3" size="small" border :height="tH(200)" :loading="st.t.b3"
                highlight-current-row @current-change="tCheckSel3">
                <el-table-column v-for="c in TAB93" :key="c" :prop="c" :label="zh(c)" :min-width="c === 'atb931' ? 260 : 180"/>
              </el-table>
              <wb-pager :page="st.t.p3" :page-size="200" :total="st.t.t3" @change="tPage2"/>
              <div style="margin-top:8px">
                <div style="font-weight:600;margin-bottom:6px">垫付信息（点上方结算单元行带出）</div>
                <el-table :data="st.t.g4" size="small" border :height="tH(180)" :loading="st.t.b4"
                  highlight-current-row @current-change="row => st.t.g4sel = row">
                  <el-table-column v-for="c in T98G4" :key="c" :prop="c" :label="zh(c)" min-width="95">
                    <template v-if="c === 'atc937' || c === 'atb982' || c === 'aae114'" #default="{ row }">{{ cfmt(row, c) }}</template>
                  </el-table-column>
                </el-table>
                <wb-pager :page="st.t.p4" :page-size="200" :total="st.t.t4" @change="(p, s) => { st.t.p4 = p; if (st.t.g3sel) tCheckSel3(st.t.g3sel); }"/>
                <div style="margin-top:8px">
                  <wb-dsf-tip menu="人才派遣管理›资金管理›垫付申请" page="td/l/t tdlt_cont" area="tab2 grid_4 工具条" btn="垫付申请"
                    note="旧 doAdd2(tdlt_cont.js:253-273): grid_3 门→弹窗 flag=A(tkey=atb930·atb982 预设'90'·aae002 预填月)保存 REQ-de7dcd1f">
                    <el-button type="primary" @click="tAdd2()">垫付申请</el-button>
                  </wb-dsf-tip>
                  <wb-dsf-tip menu="人才派遣管理›资金管理›垫付申请" page="td/l/t tdlt_cont" area="tab2 grid_4 工具条" btn="修改"
                    note="旧 doMod2(tdlt_cont.js:274-299): aae114 门→弹窗 flag=M·quirk③ alert(atb980) 调试残留净可见复刻+quirk② onComplete 跨 tab 误调=保存后网格不刷新">
                    <el-button @click="tMod2()">修改</el-button>
                  </wb-dsf-tip>
                  <wb-dsf-tip menu="人才派遣管理›资金管理›垫付申请" page="td/l/t tdlt_cont" area="tab2 grid_4 工具条" btn="删除"
                    note="旧 doDel2(tdlt_cont.js:300-336): confirm→PRC_垫付信息删除(atb980)·error 支 quirk⑨ 不刷新·I065 护栏候单">
                    <el-button type="danger" @click="tDel2()">删除</el-button>
                  </wb-dsf-tip>
                </div>
              </div>
            </el-tab-pane>
          </el-tabs>
        </el-tab-pane>

        <!-- ═══ tdlz 垫付审核(td/l/z·单433 子波3) ═══ -->
        <el-tab-pane name="tdlz" label="垫付审核">
          <el-form inline size="small" @submit.prevent>
            <el-form-item label="经办日期从">
              <el-date-picker v-model="st.z.q1.d1" type="datetime" value-format="YYYY-MM-DD HH:mm:ss" style="width:165px"/>
            </el-form-item>
            <el-form-item label="至">
              <el-date-picker v-model="st.z.q1.d2" type="datetime" value-format="YYYY-MM-DD HH:mm:ss" style="width:165px"/>
            </el-form-item>
            <el-form-item label="审核标识">
              <el-select v-model="st.z.q1.aae114" clearable style="width:120px">
                <el-option v-for="o in c114.opts" :key="o.v" :value="o.v" :label="o.zh"/>
              </el-select>
            </el-form-item>
            <el-form-item label="结算单元名称"><el-input v-model="st.z.q1.atb931" style="width:140px"/></el-form-item>
            <el-form-item label="垫付项目">
              <el-select v-model="st.z.q1.atb982" clearable style="width:120px">
                <el-option v-for="o in c982.opts" :key="o.v" :value="o.v" :label="o.zh"/>
              </el-select>
            </el-form-item>
            <wb-dsf-tip menu="人才派遣管理›资金管理›垫付审核" page="td/l/z tdlz_cont" area="查询条件" btn="查询"
              note="旧 doQuery(tdlz_cont.js:11-19): v_tb98Store_1 dstatus>'-1' order tb98_aae036 desc(form_1 五条件同挂·日期至='<'含当日同义转译)">
              <el-button type="primary" @click="st.z.page = 1; zQuery()">查询</el-button>
            </wb-dsf-tip>
            <el-button size="small" @click="zReset()">重置</el-button>
          </el-form>
          <el-table :data="st.z.rows" size="small" border :height="tH(400)" :loading="st.z.busy"
            @selection-change="rows => st.z.sel = rows">
            <el-table-column type="selection" width="36"/>
            <el-table-column v-for="c in Z98" :key="c" :prop="c" :label="zh(c)" min-width="95">
              <template v-if="c === 'atc937' || c === 'atb982' || c === 'aae114' || c === 'aae119'" #default="{ row }">{{ cfmt(row, c) }}</template>
            </el-table-column>
          </el-table>
          <wb-pager :page="st.z.page" :page-size="st.z.pageSize" :total="st.z.total" @change="zPage"/>
          <div style="margin-top:8px">
            <wb-dsf-tip menu="人才派遣管理›资金管理›垫付审核" page="td/l/z tdlz_cont" area="操作" btn="审核通过"
              note="旧 doConfirm(tdlz_cont.js:22-56): confirm→PRC_单位垫付审核(' '+atb980 串, '1', aae011)·成功 alert『操作成功！』+doQuery·I065 护栏候单">
              <el-button type="primary" @click="zAudit('1')">审核通过</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="人才派遣管理›资金管理›垫付审核" page="td/l/z tdlz_cont" area="操作" btn="取消审核"
              note="旧 doCancel(tdlz_cont.js:57-91): 同 PRC flag='2'·confirm 文案与 doConfirm 同串=quirk④ 复制残留·I065 护栏候单">
              <el-button type="danger" @click="zAudit('2')">取消审核</el-button>
            </wb-dsf-tip>
          </div>
        </el-tab-pane>
        </el-tabs>

        <!-- 捞人弹窗(共用·QS v_tc90_tb90_tb93 special.js b06QpSearch 同式) -->
        <el-dialog v-model="qp.open" title="人员检索" width="720px">
          <el-form inline size="small" @submit.prevent>
            <el-form-item label="身份证号/姓名">
              <el-input v-model="qp.kw" style="width:260px" @keyup.enter="qpSearch()"/>
            </el-form-item>
            <el-button type="primary" size="small" :loading="qp.busy" @click="qpSearch()">检索</el-button>
          </el-form>
          <el-table :data="qp.rows" size="small" border :height="tH(300)" @row-click="qpPick">
            <el-table-column prop="aac002" label="公民身份号码" min-width="140"/>
            <el-table-column prop="aac003" label="姓名" min-width="90"/>
            <el-table-column prop="aab004" label="单位名称" min-width="140"/>
            <el-table-column prop="atb931" label="结算单元名称" min-width="120"/>
          </el-table>
        </el-dialog>

        <!-- tdlt tab1 弹窗(tdlt_dialog_addmodify·五域: atb981/aae013 可编+aae019/020/aae036 只读) -->
        <el-dialog v-model="st.t.dlg.open" :title="st.t.dlg.flag === 'A' ? '垫付信息新增' : '垫付信息修改'" width="720px" top="8vh">
          <el-form inline size="small" @submit.prevent>
            <el-form-item label="垫付金额"><el-input v-model="st.t.dlg.atb981" style="width:140px"/></el-form-item>
            <el-form-item label="垫付说明"><el-input v-model="st.t.dlg.aae013" style="width:300px"/></el-form-item>
            <el-form-item label="经办人"><el-input :model-value="st.t.dlg.aae019" readonly style="width:100px"/></el-form-item>
            <el-form-item label="经办机构"><el-input :model-value="st.t.dlg.aae020" readonly style="width:220px"/></el-form-item>
            <el-form-item label="经办日期"><el-input :model-value="st.t.dlg.aae036" readonly style="width:150px"/></el-form-item>
          </el-form>
          <template #footer>
            <el-button type="primary" :loading="st.t.dlg.busy" @click="tDlgSave()">保存</el-button>
            <el-button @click="st.t.dlg.open = false">关闭</el-button>
          </template>
        </el-dialog>

        <!-- tdlt tab2 弹窗(tdlt_dialog_tab2_addmodify·六域: +aae002 费用年月可编·flag=M 打开先 alert(atb980)=quirk③) -->
        <el-dialog v-model="st.t.dlg2.open" :title="st.t.dlg2.flag === 'A' ? '垫付信息新增' : '垫付信息修改'" width="720px" top="8vh">
          <el-form inline size="small" @submit.prevent>
            <el-form-item label="垫付金额"><el-input v-model="st.t.dlg2.atb981" style="width:140px"/></el-form-item>
            <el-form-item label="费用年月"><el-input v-model="st.t.dlg2.aae002" style="width:100px"/></el-form-item>
            <el-form-item label="垫付说明"><el-input v-model="st.t.dlg2.aae013" style="width:300px"/></el-form-item>
            <el-form-item label="经办人"><el-input :model-value="st.t.dlg2.aae019" readonly style="width:100px"/></el-form-item>
            <el-form-item label="经办机构"><el-input :model-value="st.t.dlg2.aae020" readonly style="width:220px"/></el-form-item>
            <el-form-item label="经办日期"><el-input :model-value="st.t.dlg2.aae036" readonly style="width:150px"/></el-form-item>
          </el-form>
          <template #footer>
            <el-button type="primary" :loading="st.t.dlg2.busy" @click="tDlg2Save()">保存</el-button>
            <el-button @click="st.t.dlg2.open = false">关闭</el-button>
          </template>
        </el-dialog>
      </div>
    `,
    setup() {
      onMounted(onMountedAll); // 深链 ?tab=funds&sub=X+进页预填(前端惯例课: onMounted 必须 setup 内·模块顶挂不注册)
      return { st, qp, c937, c83, c96z, c982, c114, a119, api, S9, D10, W96T1, W96T2, W97, WH1, WH4, C96T1, C8M, CV2, CV3, CV4, HX93, HX97, QQ97, T96G, T98G, TAB93, T98G4, Z98,
        c937fmt, cfmt, qpOpen, qpSearch, qpPick, needPerson,
        sReset1, sQuery, sPage, sAdd, sAddSave, sDel,
        dReset, dReset2, dQuery, dQuery1, dPage, dCon, dDel, dView1, qqQuery, qqCancel, dView2, hxQuery, hxDo,
        wT1Query, wT1Page, wT1Query1, wT1Page2, wT1Sel, wT1Hx, wT1Ycx, wYcxSave,
        wH1Open, wH1Query, wH1Cancel, wH4Open, wH4Query, wH4Cancel, wFeeDead,
        wT2Query, wT2Page, wT2Query1, wT2Page2, wT2Hx,
        cT1Query, cT1Page, cT1Create, cT1Fee, cT1Qq, cQqLoad, cT1Df, cDfLoad,
        cT2Query, cT2Page, cT2Com, cT2Det, cT3Query, cT3Page, cT3Com, cT3Det,
        tReset, tQuery, tPage, tCheckSel, tView1, tAdd, tAdd1, tMod, tDel,
        tQuery2, tPage2, tReset2, tCheckSel3, tAdd2, tMod2, tDel2, tDlgSave, tDlg2Save,
        zReset, zQuery, zPage, zAudit,
        onMountedAll, zh: WB.zh };
    },
  };
})();
