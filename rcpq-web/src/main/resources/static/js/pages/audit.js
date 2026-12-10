/* 审核台(审批角色·审核链三页工作台化, 桥单 20261201-071): 员工信息审核(tdbd_cont)/
   协议信息审核(tdad_cont)/审核信息处理(tdae_cont)——docs/legacy/角色界面清单/审批.md 逐键接线。
   桥单 20261204-120 批量面忠实化修复波(六项):
   T1 批量通过 23/27 分桶(旧 tdbd_cont.js:211-283): '23'/'27'→PRC_员工终止审核_批量,
      其余→PRC_COMFIRM_SH(操作员五参含 aae022, 旧 :234-242 实文), 含终止行 confirm 文案忠实。
   T2 批量审核不通过接线(旧 :325-363 单桶含 23/27): PRC_员工批量审核不通过(prm_atb910/
      prm_aae011/prm_msg←aac003_1 审核不通过原因, 落 TB91.AAE013), 成功「审核不通过保存成功！」。
   T3 错误数据删除接线(旧 :375-409): PRC_删除员工(atc900 六表清理); 旧 length=1 赋值病(:376
      恒真, 多选删哪行未定义)→新端仅单选可用+tip 注明。
   T4 报盘导出双键(旧 :53-76): 江南/江南-1 15 列照录+yyyy/MM/dd 时间戳文件名,
      /wb/audit-baopan-export(旧页面挂接被注释+JSP 无按钮, 接线=有意差异已登记)。
   T5 '23'/'27' 单笔当月门(旧 openPage :126-133 活 + doLeader '27' :697-703 活;
      doLeader '23' 拒绝块 :621-623 被注释): yyyyMM 版, 文案逐字「当月减少的合同不能当月进行审核!」。
   T6 三页查询域收敛旧域: tdbd atb911 in(20,21,23,25,26,27)(:493)+order by atc900;
      tdad 11-14(tdad_cont.js:67); tdae 11-14 且 atb912<>'1','2'(tdae_cont.js:45-47)。
   桥单 20261204-121 撤销终止重裁+tdae 二连修复波:
   T1 撤销合同终止按旧源重做(旧 PRC_撤销合同终止 pkg_all/PACKAGE_BODY_PKG_RCPQ.sql:6474-6513:
      查无合同/停保两 -1 门+旧文案+置空 17 字段+ATB90R='3', 不动 AAE100/无子表删除; 保存面
      TB91 留置 atb912='4'+aae036=旧 doCancle tdbd_cont.js:408-448 客户端 save 行为;
      旧物理删 TB91/'27' 删 tc93_tf/aae100='1' 三处发明废除)。
   T2 tdae 处理门槛: '3' 行拒绝「该信息已经审批通过，不能进行处理！」+仅 '4' 启用
      (旧 tdae_cont.js:20-30 doChangeButton/:65-76 doConfirm)。
   T3 tdae 再次提交回炉三件套 atb90r='2'+atb912='2'+aae013='于yyyy-MM-dd再次提交'
      (旧 tdae_dialog_qxcl.js:322-340, saveWithOther 双 store; aae100='1' 发明废除)。
   审核动作走 B6-1 的 COMFIRM_SH 分派器(/proc/PKG_RCPQ.PRC_COMFIRM_SH): atb910 逗号批量,
   按 TB91.ATB911 17 支分派(11/12/13/14 协议族, 20/21/22/24/25/26 员工族, 31/32/35/41/42/51
   报增报减退费族), 尾链 TB91 盖章(atb912 恒'3'——PRM_ATB912 死参)。
   行级单笔审核按 ATB911 路由子页弹窗(数据实证: PG tb91 存量 11/13/14/20/21/23/25/26;
   23=员工终止走 PRC_员工终止审核_批量(单键=旧单件 PRC_员工终止审核 等价), 不在分派器)。
   查询腿 = GET /interaction/{REQ...-Q} → QueryExecutor 等值+模糊 LIKE(单301: like=包含/rlike=前缀; page 10 行/页);
   日期区间参数旧端为 aae036 起止对, 等值通道不生效——tip 注明。
   子页弹窗保存逐键对齐审批.md: doNew/doCbSh/doJbbg/doRenewAll/doJsdy(状态机 8 方法路由)+
   tc90Store-Save(update 通道)+PRC_员工终止审核_批量(+12 单笔走分派器=PRC_协议续签审核等价)。
   打印生活补助表: 后端无在册通路, 仍渲染+tip 未接线(零新增后端)。 */
(() => {
  const { ref, reactive, onMounted } = Vue;
  const { api } = WB;
  const { ElMessage, ElMessageBox } = ElementPlus;
  const SH = "PKG_RCPQ.PRC_COMFIRM_SH";

  // ATB911(25 码)/ATB912(4 码) AA10 有同步正本(PG aa10 实查 2026-12-04)。桥单 20261204-130
  // T1+T2: /wb/codes 白名单已扩两族, 页面码表改由 codes 接口拉取(AA10 为正本, 随夜同步自动跟库,
  // loadCodes 见 onMountedAll); 本地常量降级为拉取失败时的兜底(不白屏), 文案按 AA10 实文修正
  // (回执 128 验收 §一.5 亲读): 35=个人大病退费审核(旧"工伤报增审核"系错文案)/52=社保/公积金
  // 补缴审核(旧"医保报减审核"同)/51=社保/公积金退费审核(旧"退费审核")/24=员工调转二级单位审核
  // (旧缺"员工"头)/25=员工基本信息审核(旧"基本信息变更审核")/26=员工调转结算单元审核(旧缺头,
  // 同批按 aa10 实文对齐)/T912 '2'=提交未审核(旧"待审核"漂移)。
  const T911 = reactive({ "11": "新签协议审核", "12": "续签协议审核", "13": "变更协议审核", "14": "终/中止协议审核",
    "20": "新增员工审核", "21": "员工变更审核", "22": "员工续签审核", "23": "员工终止审核",
    "24": "员工调转二级单位审核", "25": "员工基本信息审核", "26": "员工调转结算单元审核",
    "27": "员工清单后减少审核", // 桥单133 T5: 兜底补键(拉取失败窗口 tdbd 下拉 27 项 label 不再空)
    "31": "社保报增审核", "32": "社保报减审核", "35": "个人大病退费审核", "41": "公积金报增审核",
    "42": "公积金报减审核", "51": "社保/公积金退费审核", "52": "社保/公积金补缴审核" });
  const T912 = reactive({ "1": "未提交", "2": "提交未审核", "3": "审核通过", "4": "审核不通过" });
  // 查询域收敛旧域(桥单 120 T6): tdbd 下拉 6 值(tdbd_cont.js:473 doList in 20,21,23,25,26,27);
  // tdad/tdae 下拉 11-14(tdad_cont.js:59, tdae_cont.js:33); tdae 审核标志仅 '3'/'4'(tdae_cont.js:38)。
  // 三子集随 codes 拉取同步刷新(refillD); 本地 T911 原缺 '27' 键致 D6 该项 label 曾 undefined,
  // 拉取后由 AA10 正本补齐('27'=员工清单后减少审核)。
  const T911D6 = reactive({}), T911D4 = reactive({}), T912D2 = reactive({});
  const refillD = () => {
    for (const k of ["20", "21", "23", "25", "26", "27"]) T911D6[k] = T911[k];
    for (const k of ["11", "12", "13", "14"]) T911D4[k] = T911[k];
    for (const k of ["3", "4"]) T912D2[k] = T912[k];
  };
  refillD();
  // 桥单 130 T2: 正本拉取(AA10), 逐族成功才覆写(空表/接口失败保留本地兜底常量, 不白屏);
  // 直用 api.wb 取 aaa102/aaa103 裸列(api.codes 返回 item 串且缓存, 不适合正本消费)。
  async function loadCodes() {
    for (const [cat, map] of [["ATB911", T911], ["ATB912", T912]]) {
      try {
        const rows = await api.wb("/codes?category=" + encodeURIComponent(cat));
        if (!rows || !rows.length) continue;
        for (const r of rows) map[String(r.aaa102)] = r.aaa103;
        refillD();
      } catch (e) { /* 拉取失败: 保留本地兜底常量 */ }
    }
  }

  // 子页弹窗路由(逐键对齐审批.md 子页按键→接口; q=[REQ码, store, 行键→查询参数名])
  const DLGS = {
    "20": { t: "新签员工审核 (xinqsh)", page: "td/b/d tdbd_dialog_xinqsh",
      q: [["REQ-tdbd_dialog_xinqsh-tc90Store-Q", "tc90Store", { atc900: "atb91z" }]],
      save: { code: "REQ-tdbd_dialog_xinqsh-save", kind: "doNew", label: "保存(doNew)" } },
    // '21' 员工变更审核=旧实挂 bgsh(旧 tdbd_cont.js:554 实开 bgsh.jsp, cbsh.jsp :555 注释死;
    // 174 验收二.5 裁改随旧行为, 179 实施): q=REQ-4cc01638(旧 bgsh.js:45/:219 resetForm 查询腿
    // setInteraction 后随 .query(); tc92Store_cb 条件 atc920=atb91z)/save=REQ-1d7d5f25(旧 bgsh.js:21
    // doSave 保存腿, 后随 saveWithOther(tc92Store_cb); 网关 bean=tdbdService+method=doCbSh→
    // tdbdCases.doCbSh 同通路, atc900+tb91+tc92 三节同形)。勘正备案: 178 验收文与 M26 申报行
    // 「1d7d5f25=查询腿/4cc01638=保存腿互换」与实文相反(实文见上; 179 回执纠错三步)。
    "21": { t: "员工变更审核 (bgsh)", page: "td/b/d tdbd_dialog_bgsh",
      q: [["REQ-4cc016388145489591ba495440abb522", "tc92Store", { atc920: "atb91z" }]],
      save: { code: "REQ-1d7d5f25ee0e42488fb1d37de84f3b98", kind: "doCbSh", label: "保存(doCbSh)" } },
    // '22'(180 批): renew 行按 atb910 加载(旧 renewall.js initPage :69 setCondition),
    // 服务端 doRenewAll 消费客户端行 aae100(旧 tdbdService.java :303 同构)
    "22": { t: "员工续签审核 (renewall)", page: "td/b/d tdbd_dialog_renewall",
      q: [["REQ-tdbd_dialog_renewall-query", "tb91Store", { atb910: "atb910" }],
          ["REQ-tdbd_dialog_renewall-query", "tc90Store_renew", { atb910: "atb910" }]],
      save: { code: "REQ-tdbd_dialog_renewall-save", kind: "doRenewAll", label: "保存(doRenewAll)" } },
    "23": { t: "员工终止审核 (zzsh)", page: "td/b/d tdbd_dialog_zzsh",
      q: [["REQ-a2095f1b762c465a88d08355f0a49614", "tc90Store", { atc900: "atb91z" }]],
      save: { kind: "proc", label: "保存(员工终止审核)" } },
    // '27' 员工清单后减少审核: 旧 doLeader :694-716 实挂 zhongzhi_sh 子页+当月门(同 '23' 门)
    "27": { t: "员工清单后减少审核 (zhongzhi_sh)", page: "td/b/d tdbd_dialog_zhongzhi_sh",
      q: [["REQ-a2095f1b762c465a88d08355f0a49614", "tc90Store", { atc900: "atb91z" }]],
      // doZhongzhi(180 批余项/M24-25 甄别后接线): 旧 zhongzhi_sh.js doSave :15-128 亲读复刻——
      // '3'→四层守卫+confirm+PRC_CHANGE_BASE+para 门→条件开 mxjs; proc()=批量过程单键(021 波备案)
      save: { kind: "doZhongzhi", label: "保存(员工清单后减少审核)" } },
    // '24'(180 批): ab01 查询腿=旧 ygdzsh.js initPage :61-65(aab001=tb91 行 atb900);
    // save 改 doYgdzsh 特征节(旧 :85 saveWithOther(tb91Store) 双 store 同 DC, 通用 update
    // 单 store 丢 tb91 节——xuqsh :430 同款判据)
    "24": { t: "调转二级单位审核 (ygdzsh)", page: "td/b/d tdbd_dialog_ygdzsh",
      q: [["REQ-tdbd_dialog_ygdzsh-tc90Store-Q", "tc90Store", { atc900: "atb91z" }],
          ["REQ-tdbd_dialog_ygdzsh-tb90Store-Q", "ab01Store", { aab001: "atb900" }]],
      save: { code: "REQ-tdbd_dialog_ygdzsh-tc90Store-Save", kind: "doYgdzsh", label: "保存(doYgdzsh)" } },
    // '25'(180 批): tc92 查询腿=旧 jbbgsh.js initPage :51-53(atc920=atb91z)——缺此腿 '3' 支
    // tc92 载荷为空→doJbbg 缺 aac001 必抛
    "25": { t: "基本信息变更审核 (jbbgsh)", page: "td/b/d tdbd_dialog_jbbgsh",
      q: [["REQ-tdbd_dialog_jbbgsh-query", "tb91Store", { atb910: "atb910" }],
          ["REQ-tdbd_dialog_jbbgsh-query", "tc92Store", { atc920: "atb91z" }]],
      save: { code: "REQ-f6dcdbe7e8d14efab9ff23267cf8316d", kind: "doJbbg", label: "保存(doJbbg)" } },
    "26": { t: "调转结算单元审核 (dzjsdy)", page: "td/b/d tdbd_dialog_dzjsdy",
      q: [["REQ-3a8e273a00af485eb8a70895bcd4fb2c", "tb91Store", { atb910: "atb910" }]],
      save: { code: "REQ-0ccf1c0a605441129e959bd90d155be7", kind: "doJsdy", label: "保存(doJsdy)" } },
    // 'X' 单笔续签审核(179/M20 转正, 178 §三.2 裁准同 '21' 波): 旧 '22' atb91z 非空分支
    // (tdbd_cont.js:590-614 实开 xuqsh.jsp, dialogData{atb91z,atb910})。旧 xuqsh.js resetForm
    // :33-71 三查询: renew=tc90(atc900=atb91z, REQ-...-tc90Store-Q)+tb91(atb910, 行自带)+
    // temp=tc90(atc900=tb91行.atb900 原合同); 保存=doSave :93-118 分支值+三 store 同存
    // (saveWithOther)→网关 doXuqsh 特征节路由(tdbdCases.doXuqsh 原子等价面)。
    "X": { t: "员工续签审核 (xuqsh)", page: "td/b/d tdbd_dialog_xuqsh",
      q: [["REQ-tdbd_dialog_xuqsh-tc90Store-Q", "tc90Store", { atc900: "atb91z" }],
          ["REQ-tdbd_dialog_xuqsh-tc90Store-Q", "tc90StoreTemp", { atc900: "atb900" }]],
      save: { code: "REQ-tdbd_dialog_xuqsh-tc90Store-Save", kind: "doXuqsh", label: "保存(xuqsh doSave)" } },
    // M26(178 §三.5 裁准摘除): 原 DLGS['B'] bgsh 模板项恒冗余不可达(键域=ATB911 无 'B'),
    // bgsh 语义已随上行归 '21'——摘除即闭。
  };

  const st = reactive({
    tab: "tdbd",
    // f.atb912 默认空=无 912 过滤(旧 tdbd 初始无 912 条件, doQuery 硬条件仅 atb911 六值+order by,
    // tdbd_cont.jsp 无默认值; 桥单 125 T3 登记面 03 册裁决收敛旧端)
    f: { atb911: "", atb912: "", aab00e: "", atb931: "", aac002: "", aac003: "", aae00a: "", aaa031: "" },
    npReason: "", // 审核不通过原因(旧 form_2 jsid_aac003_1, tdbd_cont.jsp:183 desc="审核不通过原因")
    rows: [], sel: [], busy: false, page: 1, total: 0, pageSize: 10,
    f2: { atb911: "", atb912: "2", aae019: "", aab004: "" },
    rows2: [], sel2: [], busy2: false, page2: 1, total2: 0, size2: 10,
    // f3.atb912 默认 '4'=不通过待处理行(旧 tdae_cont.js:13 页初始化/:58 doReset 双锚 setValue('4');
    // 123 验收 §四.4 裁决改'4'并入桥单 121 范围——默认'3'开屏见已审行=工作流颠倒)
    f3: { atb911: "", atb912: "4", aae019: "", aab004: "", aab00e: "",
      bd1: "", bd2: "", ed1: "", ed2: "" }, // 单299 池② I085 P7: +组别+审核/提交经办日期区间
    rows3: [], sel3: [], busy3: false, page3: 1, total3: 0, size3: 10,
    rows3: [], sel3: [], busy3: false,
    dlg: null, dlgRows: {}, dlgRowsAll: {}, dlgForm: { atb913: "", aae013: "" }, dlgBusy: false,
    mxjs: { open: false, atc900: null, rows: [], busy: false }, // '27'→mxjs 补退明细子窗(M24/M25, 180 批余项)
  });

  function qs(o) {
    const u = new URLSearchParams();
    for (const [k, v] of Object.entries(o || {})) if (v !== "" && v != null) u.set(k, v);
    return u.toString();
  }
  /** 查询腿: GET /interaction/{REQ-Q} → QueryExecutor(等值+模糊·单301: like=包含/rlike=前缀, 10 行/页) */
  async function iquery(code, params) {
    const q = qs(params);
    return api.get("/interaction/" + encodeURIComponent(code) + (q ? "?" + q : ""));
  }
  const stamp91 = (row, extra) => Object.assign({
    atb910: row.atb910, atb91z: row.atb91z, atb911: row.atb911, atb912: "3",
    bae036: api.nowLocal(), ...api.operBae(),
  }, extra || {});

  // ── tdbd 员工信息审核 ──
  // page 参数接 QueryExecutor 原生分页; 排序=atc900 升序(旧 doQuery 硬条件尾 "order by atc900",
  // tdbd_cont.js:493); 查询域收敛旧域 atb911 in(20,21,23,25,26,27)(同 :493, __in 同语义通道)
  async function load(page, size) {
    st.page = page || 1; if (size || !st.pageSize) st.pageSize = size || 10; st.busy = true; st.sel = [];
    try {
      const r = await iquery("REQ-tdbd_cont-tb91Store-Q",
        Object.assign({ store: "v_tc90_tb91Store_L", page: String(st.page), pageSize: String(st.pageSize),
          atb911__in: "20,21,23,25,26,27", sort: "atc900", order: "asc" }, st.f));
      st.rows = r.rows || [];
      st.total = r.totalCount || 0;
      if (st.page > 1 && !st.rows.length) { st.page = 1; load(); }
    } catch (e) { ElMessage.error("查询失败: " + e.message); }
    st.busy = false;
  }
  function clearF() { Object.keys(st.f).forEach(k => { st.f[k] = ""; }); st.page = 1; }

  /** 批量审核通过(桥单 120 T1; 旧 tdbd_cont.js:211-283 doPass 分桶忠实):
   *  '23'/'27' 入终止桶, 其余入普通桶(:216-226); 含终止行 confirm「所选信息包含终止审核，
   *  是否继续？」(:231), 否则「确认全部审核通过？」(:272); 普通桶→PRC_COMFIRM_SH(atb910,'3',
   *  操作员五参 aae011/017/019/020/022, :234-242), 终止桶→PRC_员工终止审核_批量(atb910_1,
   *  aae011, :246-262, 信封 {code,msg} 异形 021 波裸 post); 各桶成功「审核保存成功！」。 */
  async function batchPass() {
    if (!st.sel.length) return ElMessage.warning("请至少选择一条数据!");
    const normal = [], term = [];
    for (const r of st.sel) (r.atb911 === "23" || r.atb911 === "27" ? term : normal).push(r.atb910);
    const nKeys = normal.join(","), tKeys = term.join(",");
    try {
      if (term.length) await ElMessageBox.confirm("所选信息包含终止审核，是否继续？", "提示信息", { type: "warning" });
      else await ElMessageBox.confirm("确认全部审核通过？", "提示信息", { type: "warning" });
    } catch (e) { return; }
    try {
      if (nKeys) { // 普通桶: COMFIRM_SH 分派器(17 支按 ATB911)+尾链盖章
        await api.proc(SH, Object.assign({ atb910: nKeys, atb912: "3" }, api.operAae()));
        ElMessage.success("审核保存成功！");
      }
      if (tKeys) { // 终止桶: 终止审核批量过程(信封={code,msg} 异形), 业务落账=TC90 翻'5'+TC90_LIST 回填
        const r = await api.post("/proc/" + encodeURIComponent("PKG_人才派遣.PRC_员工终止审核_批量"),
          { atb910: tKeys, aae011: api.store.oper.aae011 });
        if (r.code !== 1) throw new Error(r.msg || ("code=" + r.code));
        ElMessage.success("审核保存成功！");
      }
      load();
    } catch (e) { ElMessage.error("审核保存失败: " + e.message); }
  }

  /** 批量审核不通过(桥单 120 T2; 旧 tdbd_cont.js:325-363 doNoPass 单桶忠实——23/27 分流在此键
   *  被注释禁用 :332-335, 忠实=含 23/27 也全走本过程): PRC_员工批量审核不通过(prm_atb910,
   *  prm_aae011, prm_msg←aac003_1 审核不通过原因), 成功「审核不通过保存成功！」;
   *  过程体落 TB91.ATB912='4'+AAE013=原因+经办五件(包体 L41-50)。 */
  async function batchNoPass() {
    if (!st.sel.length) return ElMessage.warning("请至少选择一条数据!");
    try { await ElMessageBox.confirm("确认全部审核不通过？", "提示信息", { type: "warning" }); }
    catch (e) { return; }
    try {
      await api.proc("PKG_人才派遣.PRC_员工批量审核不通过", {
        prm_atb910: st.sel.map(r => r.atb910).join(","),
        prm_aae011: api.store.oper.aae011,
        prm_msg: st.npReason || "",
      });
      ElMessage.success("审核不通过保存成功！");
      load();
    } catch (e) { ElMessage.error("审核不通过失败: " + e.message); }
  }

  /** 错误数据删除(桥单 120 T3; 旧 tdbd_cont.js:375-409 doDel): confirm「确认删除错误数据？」→
   *  PRC_删除员工(atc900, 六表清理 TC90_LIST/TC90/TC93/TC08/AA97/tc90_yy)→「错误数据删除成功！」。
   *  旧病 :376 `getSelectedRowIndexs().length =1` 赋值恒真(多选实际删哪行未定义)——
   *  新端按 120 单「仅单选可用」实现, 旧病与新处置如 tip 注明。 */
  async function delError() {
    if (st.sel.length !== 1) return ElMessage.warning("仅单选可用(旧端 length=1 赋值病已按单选收口)!");
    const row = st.sel[0];
    try { await ElMessageBox.confirm("确认删除错误数据？", "提示信息", { type: "warning" }); }
    catch (e) { return; }
    try {
      await api.proc("PKG_人才派遣.PRC_删除员工", { prm_atc900: String(row.atc900) });
      ElMessage.success("错误数据删除成功！");
      load();
    } catch (e) { ElMessage.error("错误数据删除失败: " + e.message); }
  }

  /** 报盘导出双键(桥单 120 T4; 旧 tdbd_cont.js:53-76 doExpbz/doExpbz2): 15 列照录+
   *  硬条件 atb911='20' and atc90g='1' and aaa030='1'(江南)/'2'(江南-1)+form 查询值并入,
   *  文件名=标题+yyyy/MM/dd+.xls; 旧页面挂接被注释(:23-24)+JSP 无按钮——接线=有意差异已登记。 */
  function expbz(kind) {
    const u = new URLSearchParams({ kind });
    for (const k of ["aac002", "aac003", "atb931", "atb912", "aab00e", "aae00a"]) {
      if (st.f[k]) u.set(k, st.f[k]);
    }
    if (api.store.oper.aae011) u.set("aae011", api.store.oper.aae011);
    window.open("/wb/audit-baopan-export?" + u.toString());
  }

  /** 撤销合同终止(桥单 121 T1 重裁; 旧 tdbd_cont.js:408-448 doCancle 忠实): 仅 23/27 可操作
   *  (:402, 否则「请选择合同终止申请进行操作!」:447); confirm「取消终止将恢复原合同信息有效，
   *  该操作不能回退，是否继续？」(:419)→ 过程面 PRC_撤销合同终止(两 -1 门+旧文案+TC90 置空
   *  17 字段+ATB90R='3', 不动 AAE100/无子表删除; 新侧内联于 REQ-4b4e4848 通道
   *  TdbdStateMachineCases.doTerminateCancle)→ 保存面 TB91 留置 atb912='4'+aae036=当前时间
   *  (:432-433, 非删除)→「撤销合同终止成功!」(ASCII !, :436)+doQuery。 */
  async function terminateCancle(row) {
    if (row.atb911 !== "23" && row.atb911 !== "27") {
      return ElMessage.warning("请选择合同终止申请进行操作!");
    }
    try {
      await ElMessageBox.confirm("取消终止将恢复原合同信息有效，该操作不能回退，是否继续？", "提示信息",
        { type: "warning" });
    } catch (e) { return; }
    try {
      const r = await api.interaction("REQ-4b4e484807574d7ca2c0a3ff534f1f77",
        { tb91: { atb910: row.atb910, atb91z: row.atb91z, atb911: row.atb911 },
          atb910: row.atb910, atb911: row.atb911 });
      const inner = r && r.doTerminateCancle;
      if (inner && inner.error) return ElMessage.error(inner.error); // 旧 appCode=-1 信封同文
      ElMessage.success("撤销合同终止成功!");
      load();
    } catch (e) { ElMessage.error("撤销失败: " + e.message); }
  }

  // ── 弹窗(单笔审核/行双击) ──
  async function openDlg(row, key) {
    // '23'/'27' 单笔当月门(桥单 120 T5): 旧活代码 openPage '23' tdbd_cont.js:126-133 +
    // doLeader '27' :697-703 —— select case when to_char(atc90i,'yyyyMM')>=to_char(sysdate,'yyyyMM')
    // then '0' else '1', 命中'0'拒绝, 文案逐字「当月减少的合同不能当月进行审核!」(ASCII '!')。
    // (doLeader '23' 分支 :621-623 拒绝块被注释——新旧双源态如实登记, 新统一单笔入口按开门面实现。)
    if (row.atb911 === "23" || row.atb911 === "27") {
      try {
        const g = await api.get("/wb/terminate-month-gate/" + (row.atc900 || row.atb91z));
        if (g.gate === "0") { ElMessage.error("当月减少的合同不能当月进行审核!"); return; }
      } catch (e) { ElMessage.error("当月门校验失败: " + e.message); return; }
    }
    // 旧 doLeader '22' 双分支(tdbd_cont.js:571-614, 179/M20): atb91z==null→批量续签 renewall
    // (:572-589, dialogData{atb900,atb910}); 非空(宽松 !=null 含 undefined, 与旧 ==null 镜像;
    // "" 走 xuqsh 同旧行为)→单笔 xuqsh(:590-614)。
    let rk = key || row.atb911;
    if (rk === "22" && !(row.atb91z == null)) rk = "X";
    const d = DLGS[rk] || DLGS["23"];
    st.dlg = { key: rk, d, row, tab: "tdbd" };
    st.dlgRows = {}; st.dlgRowsAll = {}; st.dlgForm = { atb912: "", aae013: "", atb913: row.atb913 || "" };
    for (const [code, store, pkmap] of d.q) {
      const p = { store };
      // pkmap 书写方向={查询参数名: 行字段}(如 {atc920:"atb91z"}=tc92.atc920 ← 行.atb91z, 旧
      // bgsh.js:45 setCondition("atc920="+atb91z) 同构)——179 勘正: 原 p[qk]=row[rk] 反向消费致
      // 非恒等映射弹窗('20/21/23/24/27/X')查询参数全部落非列名键被 QueryExecutor 丢弃→无过滤
      // 全表首行(显示脏行+'21' doCbSh 发脏 tc92), 179 回执申报。
      for (const [rk2, qk2] of Object.entries(pkmap)) p[rk2] = row[qk2];
      try {
        const r = await iquery(code, p);
        st.dlgRows[store] = (r.rows || [])[0] || null;
        st.dlgRowsAll[store] = r.rows || []; // '22' renew 多行消费(180 批); 其余窗仍用 row0
      } catch (e) { st.dlgRows[store] = null; st.dlgRowsAll[store] = []; }
    }
  }
  async function saveDlg() {
    const { d, row } = st.dlg;
    const s = d.save;
    // 决策必录门(179; 旧 bgsh.js doChange :25-35 form_2 必录语义: atb912 未选不可保存,
    // '4'→aae013 必录)。180 批考据定谳: 五窗 20/22/24/25/26 旧侧**无活必录联动**(xinqsh :7/
    // ygdzsh :7/renewall :7 三处 connect 全被注释=dzjsdy 无 connect/jbbgsh 无 doChange 函数;
    // 五窗 JSP form_atb912/aae013 均无静态 required)——不挂门=忠实, 空 atb912 走各窗分支旧语义
    if (st.dlg.key === "21" || st.dlg.key === "X") {
      if (!st.dlgForm.atb912) return ElMessage.warning("请选择审核标志");
      if (st.dlgForm.atb912 === "4" && !st.dlgForm.aae013)
        return ElMessage.warning("审核不通过必须录入审核意见");
    }
    st.dlgBusy = true;
    try {
      if (s.kind === "proc") { // '23'=zzsh: 批量过程单键=旧单件等价(021 波备案); 信封={code,msg} 异形, 裸 post
        const r = await api.post("/proc/" + encodeURIComponent("PKG_人才派遣.PRC_员工终止审核_批量"),
          { atb910: String(row.atb910), aae011: api.store.oper.aae011 });
        if (r.code !== 1) throw new Error(r.msg || ("code=" + r.code));
      } else if (s.kind === "doZhongzhi") {
        // '27'=zhongzhi_sh(180 批余项/M24-25; 旧 tdbd_dialog_zhongzhi_sh.js doSave :15-128 亲读复刻):
        // '3'→四层守卫 :57-64(atc909∈{01,07,02,08} 且 atc90g='1' 且 atc90c 非空 → AA97 未确认
        // 基数 aaa970 :64 getValueByHql, 新端 /wb/aa97-unconfirmed)→confirm :66-67 verbatim→是→
        // PKG_RCPQ_FZ.PRC_CHANGE_BASE :72-80 7 参(dump 源 audit_PKG_RCPQ_FZ.sql L1602: 活体=
        // P_APCODE:=1+全部逻辑注释→PRM_NUM 恒 NULL; 铁律1 备份库实测包体 INVALID+活调
        // ORA-04063/06508=生产运行时报错面, B6-2 no-op=可用重建轨)→para(=首 OUT PRM_NUM,
        // Util.js:284-296 传输层 dc.getParameter("para"))>0→开 mxjs 弹窗(审核不落, 旧 :89-105);
        // else 静默 return(旧 :103-105, 审核不落)。confirm 否→proc()(旧 :110); 守卫不过→proc()
        // (:114-125 五个 else); atb912!='3'→proc()(:123-125)。旧 :22-24 客户端 atb90r 写行为
        // 死写(行不经 update 通道落库)不搬。
        const tc90 = st.dlgRows["tc90Store"] || {};
        const proc = async () => {
          const r = await api.post("/proc/" + encodeURIComponent("PKG_人才派遣.PRC_员工终止审核_批量"),
            { atb910: String(row.atb910), aae011: api.store.oper.aae011 });
          if (r.code !== 1) throw new Error(r.msg || ("code=" + r.code));
        };
        const b912 = st.dlgForm.atb912;
        if (b912 === "3") {
          if (["01", "07", "02", "08"].includes(tc90.atc909) && tc90.atc90g === "1" &&
              !(tc90.atc90c == null || tc90.atc90c === "")) {
            const cur = String(new Date().getFullYear());
            const r97 = await api.wb("/aa97-unconfirmed/" + row.atb91z);
            if (r97.aaa970) {
              try { await ElMessageBox.confirm("【" + cur + "】年缴费基数已经导入,但尚未生效,是否采用新基数生成补退明细?选择”否“,在[工资基数确认]时,该人将不再生成补退明细。", "提示信息"); }
              catch (e) { await proc(); st.dlgBusy = false; return; } // confirm 否→旧 :110
              const cb = await api.proc("PKG_RCPQ_FZ.PRC_CHANGE_BASE", Object.assign(
                { aaa970: String(r97.aaa970), aae003: prevYm(tc90.atc90i) }, api.operAae()));
              if (cb.appCode === -1) { st.dlgBusy = false; return ElMessage.error(cb.errMsg); } // 旧 :83-88
              const para = cb.para != null ? Number(cb.para) : (cb.num != null ? Number(cb.num) : 0);
              st.dlgBusy = false;
              if (para > 0) { await openMxjs(row.atb91z); return; } // 旧 :89-105
              return; // 旧 :103-105 静默(重建轨 no-op PRM_NUM=null 常态落此)
            }
            await proc(); // :114-116 AA97 查无行
          } else await proc(); // :117-125 守卫不过
        } else await proc(); // :123-125 '4'/空
      } else if (s.kind === "doNew") {
        // '20'=xinqsh(180 批; 旧 xinqsh.js doSave :99-148): '3'→跨年守卫 :111-116(aaa203/503/603
        // 年段.substring(0,4)!=当前年 aae001(:1=DB time 'yyyy')且对应 atc90p/pa/w 空时,
        // atc90r!=1(宽松)拦「该员工存在跨年补缴...」)+tc90.atb90r='3'(:121); '4'→'4'(:125);
        // 空→两支皆不落(旧 :102/:124 双 else 不写); tb91 决策字段随真值(空=null 同旧 :71 置空)
        const tc90 = Object.assign({}, st.dlgRows["tc90Store"] || { atc900: row.atb91z });
        const b912 = st.dlgForm.atb912;
        if (b912 === "3") {
          const seg4 = v => (v == null ? "" : String(v)).substring(0, 4);
          const cur = String(new Date().getFullYear());
          const blocked =
            (seg4(tc90.aaa203) !== cur && (tc90.atc90p == null || tc90.atc90p === "")) ||
            (seg4(tc90.aaa503) !== cur && (tc90.atc90w === "" || tc90.atc90w == null)) ||
            (seg4(tc90.aaa603) !== cur && (tc90.atc90pa === "" || tc90.atc90pa == null));
          if (blocked && tc90.atc90r != 1) { // 旧 :112 宽松 != 1 原样("1"!=1→false 放行)
            st.dlgBusy = false;
            return ElMessage.error("该员工存在跨年补缴，需要业务员先办理跨年缴费基数确认!");
          }
          tc90.atb90r = "3";
        } else if (b912 === "4") {
          tc90.atb90r = "4";
        }
        await api.interaction(s.code, {
          tc90,
          tb91: stamp91(row, { atb912: b912 || null, aae013: st.dlgForm.aae013 || null }),
        });
      } else if (s.kind === "doCbSh") {
        // '21'=bgsh(179): 旧 bgsh.js doSave form_2=atb912+aae013 两字段(bgsh.jsp:889/:895 desc
        // 审核标志/备注), 无 atb913——载荷随决策真值, 不回写审核内容; atb912='4' 时服务端
        // doCbSh 仅落 tb91 不改 tc90 族(旧 doCbSh 分支语义)
        await api.interaction(s.code, {
          atc900: row.atb91z, tb91: stamp91(row, { atb912: st.dlgForm.atb912, aae013: st.dlgForm.aae013 || null }),
          tc92: st.dlgRows["tc92Store"] || {},
        });
      } else if (s.kind === "doXuqsh") {
        // 'X'=单笔续签审核(179/M20): 旧 xuqsh.js doSave :93-118 三 store 同存(saveWithOther)
        // →renew/temp 分支值由服务端 doXuqsh 复刻(网关特征节路由), tb91 盖章行客户端备
        await api.interaction(s.code, {
          renew: st.dlgRows["tc90Store"] || {},
          temp: st.dlgRows["tc90StoreTemp"] || {},
          tb91: stamp91(row, { atb912: st.dlgForm.atb912, aae013: st.dlgForm.aae013 || null }),
        });
      } else if (s.kind === "doJbbg") {
        // '25'=jbbgsh(180 批; 旧 jbbgsh.js doSave :14-45): 无必录联动(无 doChange 函数);
        // '3'→confirm「审核通过将同步基本信息、派遣员工信息，是否确定审核该变更申请。」
        // (:19 verbatim 含全角句号)→REQ-f6cdbe7 doJbbg(:22-23); 否则('4'/空)→旧 else 支双
        // deleteAllRows(:34-35)→REQ-tdbd_dialog_jbbgsh-save update 通道物理删(:36-37)——
        // 撤回=物理删系旧服务端既定语义(tdbdService.java doNew else :240-241 TC90_BG 同族),
        // 网关 doJbbgBack 特征节(通用 update 单 store 丢 tb91 节)
        const b912 = st.dlgForm.atb912;
        const tb91Row = stamp91(row, { atb912: b912 || null, aae013: st.dlgForm.aae013 || null });
        if (b912 === "3") {
          try { await ElMessageBox.confirm("审核通过将同步基本信息、派遣员工信息，是否确定审核该变更申请。", "提示信息"); }
          catch (e) { st.dlgBusy = false; return; }
          await api.interaction(s.code, { tc92: st.dlgRows["tc92Store"] || {}, tb91: tb91Row });
        } else {
          await api.interaction("REQ-tdbd_dialog_jbbgsh-save",
            { tc92: st.dlgRows["tc92Store"] || {}, tb91: tb91Row });
        }
      } else if (s.kind === "doRenewAll") {
        // '22'=renewall(180 批; 旧 renewall.js doSave :24-52): renew 行按 atb910 加载(initPage
        // :69); '3'→loop parseInt(aae002,10)≤当前月→aae100='1' else '0'+atb90r='3'(:29-38,
        // 注释"续签合同还没有开始计费,则原合同仍然有效"); '4'→loop atb90r='4'(:40-43); 空→
        // 两支皆不落; 服务端 doRenewAll 消费客户端 aae100(旧 tdbdService.java :303 同构)
        const b912 = st.dlgForm.atb912;
        const src = st.dlgRowsAll["tc90Store_renew"] || [];
        const d0 = new Date();
        const curr = String(d0.getFullYear()) + String(d0.getMonth() + 1).padStart(2, "0");
        const shaped = src.map(r0 => {
          const o = Object.assign({}, r0);
          if (b912 === "3") {
            const n = parseInt(o.aae002, 10); // 旧 :32 parseInt 原样(空/非数→NaN→'0')
            o.aae100 = (!isNaN(n) && n <= Number(curr)) ? "1" : "0";
            o.atb90r = "3";
          } else if (b912 === "4") o.atb90r = "4";
          return o;
        });
        await api.interaction(s.code,
          { new: shaped, tb91: stamp91(row, { atb912: b912 || null, aae013: st.dlgForm.aae013 || null }) });
      } else if (s.kind === "doJsdy") {
        // '26'=dzjsdy(180 批; 旧 dzjsdy.js doSave :15-25): tb91Store 整行 setInteraction
        // REQ-0ccf.save()——决策 atb912/aae013 随 form_2 绑定入行; 服务端 doJsdy 按 atb912
        // 分支('3'→TC90_LIST 调转, 否则→DELETE tc90_list 物理删, tdbdService.java :394);
        // 空值→else 支=旧行为忠实(五窗无活门)
        await api.interaction(s.code, {
          tb91: stamp91(row, { atb912: st.dlgForm.atb912 || null, aae013: st.dlgForm.aae013 || null }),
          atb930: row.atb900,
        });
      } else if (s.kind === "doYgdzsh") {
        // '24'=ygdzsh(180 批; 旧 ygdzsh.js doSave :73-91): '3'→tc90 atb90r='3'+ab01Store 三
        // 字段 aab001_1/id_1/aab004_1(:77-80); '4'→atb90r='4'(:82); 双 store 同 DC 保存
        // (saveWithOther(tb91Store) :85, 非数组形态)→特征节 doYgdzsh
        const tc90 = Object.assign({}, st.dlgRows["tc90Store"] || {});
        const b912 = st.dlgForm.atb912;
        const ab01 = st.dlgRows["ab01Store"] || {};
        if (b912 === "3") {
          tc90.atb90r = "3";
          tc90.aab001_1 = ab01.aab001; tc90.id_1 = ab01.id; tc90.aab004_1 = ab01.aab004;
        } else if (b912 === "4") {
          tc90.atb90r = "4";
        }
        await api.interaction(s.code, {
          tc90, tb91: stamp91(row, { atb912: b912 || null, aae013: st.dlgForm.aae013 || null }),
        });
      }
      ElMessage.success("已保存");
      st.dlg = null; load();
    } catch (e) { ElMessage.error("保存失败: " + e.message); }
    st.dlgBusy = false;
  }

  // ── '27'→mxjs 员工基数调整补退明细子窗(M24/M25; 旧 tdbd_dialog_mxjs.js 亲读复刻) ──
  function prevYm(v) { // 旧 zhongzhi_sh.js :20 to_char(add_months(to_date(atc90i,'yyyyMM'),-1),'yyyyMM')(费用终止年月=终止月前一月); 新行 atc90i 系 ISO 串
    if (v == null || v === "") return "";
    const s = String(v), y = +s.substring(0, 4), m = +s.substring(5, 7);
    if (!y || !m) return "";
    return m === 1 ? (y - 1) + "12" : y + String(m - 1).padStart(2, "0");
  }
  async function openMxjs(atc900) { // 旧 zhongzhi_sh :91-102 showDialog(mxjs)+mxjs.js :6-11 查询腿
    st.mxjs = { open: true, atc900, rows: [], busy: false };
    try {
      const r = await iquery("REQ-91c018ad83de4f87ac785f94a3bef152",
        { store: "ac10Store", aac101: "2", atc9t4: "2", atc900: String(atc900),
          sort: "atc932", order: "asc" }); // 旧 :6-7 条件+setOrder("atc932 asc") verbatim
      st.mxjs.rows = r.rows || [];
    } catch (e) { ElMessage.error("查询失败: " + e.message); }
  }
  async function passJs(v) { // 旧 mxjs.js doPass :40-58/doPassNo :16-34 分叉复刻
    st.mxjs.busy = true;
    try {
      const r = await api.proc("PKG_RCPQ_FZ.PRC_PASS_JS", { atc900: String(st.mxjs.atc900), atc9t4: v });
      if (r.appCode === -1) { st.mxjs.busy = false; return ElMessage.error(r.errMsg || "出错"); } // 旧 :21-25/:45-49
      await ElMessageBox.alert(v === "3" ? "基数调整审核通过,请继续操作。" : "基数调整审核不通过,请继续操作。", "提示信息"); // :27-31/:50-55 onComplete:doClose
      st.mxjs.open = false; // 旧 doClose :35-39 setReturn(1)+close(主窗留, 旧 onComplete 空 :99-101)
    } catch (e) { ElMessage.error(e.message); }
    st.mxjs.busy = false;
  }

  // ── tdad 协议信息审核 ──
  async function load2(page, size) {
    st.page2 = page || 1; if (size || !st.size2) st.size2 = size || 10; st.busy2 = true; st.sel2 = [];
    try {
      const r = await iquery("REQ-tdad_cont-tb91Store-Q",
        Object.assign({ store: "tb91Store_grid", page: String(st.page2), pageSize: String(st.size2),
          atb911__in: "11,12,13,14" }, st.f2)); // 旧域收敛(tdad_cont.js:67, 硬条件无 order by)
      st.rows2 = r.rows || [];
      st.total2 = r.totalCount || 0;
      if (st.page2 > 1 && !st.rows2.length) { st.page2 = 1; load2(); }
    } catch (e) { ElMessage.error("查询失败: " + e.message); }
    st.busy2 = false;
  }
  function clearF2() { Object.keys(st.f2).forEach(k => { st.f2[k] = ""; }); st.f2.atb912 = "2"; st.page2 = 1; }
  async function batchPass2() {
    const keys = st.sel2.map(r => r.atb910);
    if (!keys.length) return ElMessage.warning("先勾选待审行");
    try {
      await api.proc(SH, Object.assign({ atb910: keys.join(","), atb912: "3" }, api.operAae()));
      ElMessage.success("协议批量审核完成");
      load2();
    } catch (e) { ElMessage.error("批量通过失败: " + e.message); }
  }
  // 桥单 155/T2: DLG2 四支按旧 dialog doSave 分派（save.kind="doAudit"→网关
  // tdad_dialog_*-tb90Store-Save 码+audit 节→TdaProtocolCases.auditProtocol 事务内
  // TB90 分支写+TB91 盖章=旧 saveWithOther(tb90Store, tb91Store_xqsh) 原子等价面）。
  // 审核标志下拉仅 '3'/'4'（旧四 dialog doList :40 verbatim——AA10 ATB912 in('3','4')）。
  const DLG2 = {
    "11": { t: "新签协议审核 (xinqsh)", page: "td/a/d tdad_dialog_xinqsh",
      q: [["REQ-tdad_dialog_xinqsh-tb90Store-Q", "tb90Store", { atb900: "atb91z" }]],
      save: { code: "REQ-tdad_dialog_xinqsh-tb90Store-Save", kind: "doAudit", label: "保存(xinqsh doSave)" } },
    "12": { t: "续签协议审核 (xuqsh)", page: "td/a/d tdad_dialog_xuqsh",
      q: [["REQ-tdad_dialog_xuqsh-tb90Store-Q", "tb90Store", { atb900: "atb91z" }]],
      save: { code: "REQ-tdad_dialog_xuqsh-tb90Store-Save", kind: "doAudit", label: "保存(协议续签审核)" } },
    "13": { t: "变更协议审核 (bgsh)", page: "td/a/d tdad_dialog_bgsh",
      q: [["REQ-tdad_dialog_bgsh-tb90Store-Q", "tb90Store", { atb900: "atb91z" }]],
      save: { code: "REQ-tdad_dialog_bgsh-tb90Store-Save", kind: "doAudit", label: "保存(bgsh doSave)" } },
    "14": { t: "终/中止协议审核 (zzsh)", page: "td/a/d tdad_dialog_zzsh",
      q: [["REQ-tdad_dialog_zzsh-tb90Store-Q", "tb90Store", { atb900: "atb91z" }]],
      save: { code: "REQ-tdad_dialog_zzsh-tb90Store-Save", kind: "doAudit", label: "保存(zzsh doSave)" } },
  };
  async function openDlg2(row) {
    const d = DLG2[row.atb911] || DLG2["11"];
    st.dlg = { key: row.atb911, d, row, tab: "tdad" };
    st.dlgRows = {}; st.dlgForm = { atb912: "3", aae013: "" }; // 审核标志默认'3'通过
    for (const [code, store, pkmap] of d.q) {
      const p = { store };
      // pkmap={查询参数名: 行字段}(179 勘正同 openDlg; 旧行为 p[qk]=row[rk] 反向→tb90 查询
      // 无过滤全表首行, 显示脏行——tdad 行不进 payload 纯显示面)
      for (const [rk, qk] of Object.entries(pkmap)) p[rk] = row[qk];
      try {
        const r = await iquery(code, p);
        st.dlgRows[store] = (r.rows || [])[0] || null;
      } catch (e) { st.dlgRows[store] = null; }
    }
  }
  async function saveDlg2() {
    // 桥单 155/T2（旧四 dialog doSave 逐支复刻, 服务端 auditProtocol 事务写）：
    // 审核结果 atb912('3'/'4')+意见 aae013('4' 必录, 旧 doChange :56-65 必录门)→
    // TB90 分支写+TB91 盖章。废除原 :384-386 一刀切 {atb90r:'3',aae100:'1',atb912:'3'}
    // （'14' 值全错/'13' 缺十字段抄回/四支缺不通过路径）。
    const { d, row } = st.dlg;
    const s = d.save;
    if (st.dlgForm.atb912 === "4" && !st.dlgForm.aae013)
      return ElMessage.warning("审核不通过必须录入审核意见");
    st.dlgBusy = true;
    try {
      await api.interaction(s.code, { audit: {
        atb911: row.atb911, atb912: st.dlgForm.atb912, aae013: st.dlgForm.aae013 || null,
        atb910: row.atb910, atb91z: row.atb91z, ...api.operBae() } });
      ElMessage.success("已保存");
      st.dlg = null; load2();
    } catch (e) { ElMessage.error("保存失败: " + e.message); }
    st.dlgBusy = false;
  }

  // ── tdae 审核信息处理 ──
  // I085 P7 日期区间 '<+' 同义转译(旧 JSP meta sqlopera'<+'→DataStore.js:203-205 vts+86400000
  // 再'<'=客户端 +1day; ge/>=' 直用)——QueryExecutor 无 col__ge 形参→组合条件 __f{i} 通道
  // (and 结合·整组括号)承载。bae036/aae036=DATE(jdbcType 91·xa-metadata 实拍)。
  const _dPlus1 = (s) => { const d = new Date(s); d.setDate(d.getDate() + 1);
    return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0")
      + "-" + String(d.getDate()).padStart(2, "0"); };
  async function load3(page, size) {
    st.page3 = page || 1; if (size || !st.size3) st.size3 = size || 10; st.busy3 = true; st.sel3 = [];
    const adv = [];
    if (st.f3.bd1) adv.push(["bae036", "ge", st.f3.bd1]);
    if (st.f3.bd2) adv.push(["bae036", "lt", _dPlus1(st.f3.bd2)]);
    if (st.f3.ed1) adv.push(["aae036", "ge", st.f3.ed1]);
    if (st.f3.ed2) adv.push(["aae036", "lt", _dPlus1(st.f3.ed2)]);
    const advp = {};
    adv.forEach((a, i) => { advp["__f" + i + "c"] = a[0]; advp["__f" + i + "o"] = a[1]; advp["__f" + i + "v"] = a[2]; });
    try {
      const r = await iquery("REQ-tdae_cont-tb91Store-Q",
        Object.assign({ store: "tb91Store_grid", page: String(st.page3), pageSize: String(st.size3),
          atb911__in: "11,12,13,14", atb912__nin: "1,2",
          atb911: st.f3.atb911, atb912: st.f3.atb912, aae019: st.f3.aae019,
          aab004: st.f3.aab004, aab00e: st.f3.aab00e }, advp));
      // 旧域收敛(tdae_cont.js:45-47): atb911 in(11,12,13,14) and atb912<>'1' and atb912<>'2';
      // atb912 排除是业务控制(未提交/待审行不得进处理台, 119 验收 §四.3 裁决理由)
      st.rows3 = r.rows || [];
      st.total3 = r.totalCount || 0;
      if (st.page3 > 1 && !st.rows3.length) { st.page3 = 1; load3(); }
    } catch (e) { ElMessage.error("查询失败: " + e.message); }
    st.busy3 = false;
  }
  function clearF3() { Object.keys(st.f3).forEach(k => { st.f3[k] = ""; }); st.f3.atb912 = "4"; st.page3 = 1; }
  const DLG3 = {
    "11": { t: "新签处理 (qxcl)", page: "td/a/e tdae_dialog_qxcl",
      q: [["REQ-tdae_dialog_qxcl-tb90Store-Q", "tb90Store", { atb900: "atb91z" }]],
      save: { code: "REQ-tdae_dialog_qxcl-tb90Store-Save", kind: "update", label: "再次提交(update)" } },
    "12": { t: "续签处理 (xqcl)", page: "td/a/e tdae_dialog_xqcl",
      q: [["REQ-tdae_dialog_xqcl-tb90Store-Q", "tb90Store", { atb900: "atb91z" }]],
      save: { code: "REQ-tdae_dialog_xqcl-tb90Store-Save", kind: "update", label: "再次提交(update)" } },
    "13": { t: "变更处理 (bgcl)", page: "td/a/e tdae_dialog_bgcl",
      q: [["REQ-tdae_dialog_bgcl-tb90Store-Q", "tb90Store", { atb900: "atb91z" }]],
      save: { code: "REQ-tdae_dialog_bgcl-tb90Store-Save", kind: "update", label: "再次提交(update)" } },
    "14": { t: "终止处理 (zzcl)", page: "td/a/e tdae_dialog_zzcl",
      q: [["REQ-tdae_dialog_zzcl-tb90Store-Q", "tb90Store", { atb900: "atb91z" }]],
      save: { code: "REQ-tdae_dialog_zzcl-tb90Store-Save", kind: "update", label: "再次提交(update)" } },
  };
  async function openDlg3(row) {
    // 处理门槛(桥单 121 T2; 旧 tdae_cont.js:65-76 doConfirm): atb912='3'(已审批通过)行拒绝
    // 「该信息已经审批通过，不能进行处理！」(:74 逐字, 全角！); 仅 '4'(审核不通过)行可再处理
    // ——旧 doChangeButton(:20-30)实挂 onAfterSelect 仅 '4' 启用处理键, 网格面同款 disabled 绑定。
    if (row.atb912 === "3") { ElMessage.error("该信息已经审批通过，不能进行处理！"); return; }
    const d = DLG3[row.atb911] || DLG3["11"];
    st.dlg = { key: row.atb911, d, row, tab: "tdae" };
    st.dlgRows = {}; st.dlgForm = { atb913: row.atb913 || "", aae013: "" };
    for (const [code, store, pkmap] of d.q) {
      const p = { store };
      // pkmap={查询参数名: 行字段}(179 勘正同 openDlg——原反向消费致 tb90 全表首行,
      // saveDlg3 回炉 rows[0].atb900 打在随机 TB90 行上=功能缺陷, 非纯显示面)
      for (const [rk, qk] of Object.entries(pkmap)) p[rk] = row[qk];
      try {
        const r = await iquery(code, p);
        st.dlgRows[store] = (r.rows || [])[0] || null;
      } catch (e) { st.dlgRows[store] = null; }
    }
  }
  // 再次提交 confirm 文案(桥单 121 T3; 四弹窗各异, 旧 tdae_dialog_qxcl.js:329/xqcl:314/
  // bgcl:153/zzcl:57 逐字)
  const TCLR = { "11": "是否确认再次提交新签信息进行审核。", "12": "是否确认再次提交续签信息进行审核。",
    "13": "是否确认再次提交变更信息进行审核。", "14": "是否确认再次提交终止信息进行审核。" };
  /** 再次提交回炉(桥单 121 T3; 旧 tdae_dialog_qxcl.js:322-340 doConfirm 三件套忠实):
   *  tb90.atb90r='2'(:323)+tb91.atb912='2'(:324)+aae013='于yyyy-MM-dd再次提交'(:325-326,
   *  客户端当日日期)→ confirm → tb90Store-Save 主 store+saveWithOther(tb91Store)双 store 保存。
   *  行回炉待审(atb912='2')后退出 tdae 队列(nin'1','2' 域), 入 tdad 待审桶。
   *  旧 aae100='1' 不回炉实现系发明已废除(旧链不动 AAE100); 传输面=新两请求落同终态(旧单请求
   *  双 store, 如实登记); 行数据只送主键+变更列(整行回传时查询线时间列 "+08:00" 形状会在
   *  update 通道反序列化 500, 实测在案)。 */
  async function saveDlg3() {
    const { d, row } = st.dlg;
    st.dlgBusy = true;
    try {
      try {
        await ElMessageBox.confirm(TCLR[row.atb911] || TCLR["11"], "提示信息", { type: "warning" });
      } catch (e) { st.dlgBusy = false; return; }
      const today = new Date(Date.now() - new Date().getTimezoneOffset() * 60000).toISOString().slice(0, 10);
      const tb90 = st.dlgRows["tb90Store"] || {};
      await api.interaction(d.save.code, { rows: [{ atb900: tb90.atb900, atb90r: "2" }] }); // 主 store
      await api.interaction(d.save.code, { store: "tb91Store", rows: [ // saveWithOther 面
        { atb910: row.atb910, atb912: "2", aae013: "于" + today + "再次提交" }] });
      ElMessage.success("处理完成！"); // 旧 onComplete tdae_cont.js:91 同文+doQuery
      st.dlg = null; load3();
    } catch (e) { ElMessage.error("提交失败: " + e.message); }
    st.dlgBusy = false;
  }

  function onMountedAll() {
    const q = new URLSearchParams(location.search);
    if (q.get("sub")) st.tab = q.get("sub"); // ?tab=audit&sub=tdbd 深链接
    load();
    loadCodes(); // 桥单 130: 码表正本拉取(AA10), 失败回落本地兜底常量(原 api.codes 预热行废弃)
  }

  WB.pages.audit = {
    template: `
    <div class="page">
      <el-tabs v-model="st.tab">
      <!-- ============ tdbd 员工信息审核 ============ -->
      <el-tab-pane name="tdbd" label="员工信息审核">
        <el-form inline size="small" @submit.prevent>
          <el-form-item label="审核类型">
            <el-select v-model="st.f.atb911" clearable filterable style="width:160px">
              <el-option v-for="(v,k) in T911D6" :key="k" :value="k" :label="k+' '+v"/>
            </el-select>
          </el-form-item>
          <el-form-item label="审核标志">
            <el-select v-model="st.f.atb912" clearable style="width:120px">
              <el-option v-for="(v,k) in T912" :key="k" :value="k" :label="k+' '+v"/>
            </el-select>
          </el-form-item>
          <el-form-item label="结算单元"><el-input v-model="st.f.atb931" style="width:130px"/></el-form-item>
          <el-form-item label="组别"><el-input v-model="st.f.aab00e" style="width:70px"/></el-form-item>
          <el-form-item label="身份证"><el-input v-model="st.f.aac002" style="width:160px"/></el-form-item>
          <el-form-item label="姓名"><el-input v-model="st.f.aac003" style="width:100px"/></el-form-item>
          <el-form-item label="职工号"><el-input v-model="st.f.aae00a" style="width:90px"/></el-form-item>
          <el-form-item label="险金户头"><el-input v-model="st.f.aaa031" style="width:120px"/></el-form-item>
        </el-form>
        <el-form inline size="small">
          <wb-dsf-tip menu="人才派遣管理›员工管理›员工信息审核" page="td/b/d tdbd_cont" area="审核信息查询条件" btn="查询"
            note="GET REQ-tdbd_cont-tb91Store-Q→QueryExecutor 等值+模糊(单301: like=包含/rlike=前缀)(V_TC90_TB91); 查询域收敛旧域 atb911 in(20,21,23,25,26,27) order by atc900(旧 tdbd_cont.js:493); 提交经办日期起止为区间参数, 等值通道暂不生效">
            <el-button type="primary" :loading="st.busy" @click="load()">查询</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›员工管理›员工信息审核" page="td/b/d tdbd_cont" area="审核信息查询条件" btn="清空条件" note="新系统辅助键">
            <el-button @click="clearF">清空条件</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›员工管理›员工信息审核" page="td/b/d tdbd_cont" area="审核信息查询" btn="批量审核通过"
            note="旧 doPass tdbd_cont.js:211-283 分桶忠实: '23'/'27'→PRC_员工终止审核_批量(终止业务落账 TC90 翻'5'+TC90_LIST 回填), 其余→PRC_COMFIRM_SH 分派器(操作员五参含 aae022); 含终止行 confirm「所选信息包含终止审核，是否继续？」">
            <el-button type="success" @click="batchPass">批量审核通过</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›员工管理›员工信息审核" page="td/b/d tdbd_cont" area="审核信息查询" btn="批量审核不通过"
            note="旧 doNoPass tdbd_cont.js:325-363 单桶(23/27 分流在其内被注释禁用=含终止行也走本过程): PRC_员工批量审核不通过(prm_atb910, prm_aae011, prm_msg←下方'审核不通过原因'输入), 落 TB91.ATB912='4'+AAE013=原因+经办五件; 勘正: 071 波 tip『旧端亦无批量不通过独立接口』系审批.md 缺登记之误, 旧接口在册(tdbd_cont.js:347 proc 名实文), 桥单 120 T2 已接线">
            <el-button type="danger" plain @click="batchNoPass">批量审核不通过</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›员工管理›员工信息审核" page="td/b/d tdbd_cont" area="审核信息查询" btn="错误数据删除"
            note="旧 doDel tdbd_cont.js:375-409: PRC_删除员工(atc900, 六表清理 TC90_LIST/TC90/TC93/TC08/AA97/tc90_yy); 旧病 :376 length=1 赋值恒真(多选实际删哪行未定义)→新端仅单选可用(有意差异登记)">
            <el-button type="danger" plain @click="delError">错误数据删除</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›员工管理›员工信息审核" page="td/b/d tdbd_cont" area="审核信息查询" btn="报盘导出(江南)"
            note="旧 doExpbz tdbd_cont.js:53-64: 企业社会保险报盘批量参保(江南)+yyyy/MM/dd, 15 列(hqlTitle 含『通迅地址』旧拼写), 条件 atb911='20' and atc90g='1' and aaa030='1'+form 查询值; 旧页面挂接被注释(:23-24)+JSP 无按钮=旧 UI 未激活, 新端按桥单 120 T4 接线(有意差异登记)">
            <el-button type="warning" plain @click="expbz('jn')">报盘导出(江南)</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理›员工管理›员工信息审核" page="td/b/d tdbd_cont" area="审核信息查询" btn="报盘导出(江南-1)"
            note="旧 doExpbz2 tdbd_cont.js:65-76: 同上 15 列, 条件 aaa030='2'(江南-1 户头); 旧 UI 未激活态同左, 桥单 120 T4 接线">
            <el-button type="warning" plain @click="expbz('jn1')">报盘导出(江南-1)</el-button>
          </wb-dsf-tip>
        </el-form>
        <el-table :data="st.rows" size="small" border :height="tH(330)" @selection-change="r=>st.sel=r"
                  @row-dblclick="r=>openDlg(r)">
          <el-table-column type="selection" width="36"/>
          <el-table-column prop="atb910" label="流水号" width="90"/>
          <el-table-column prop="atc900" label="合同号" width="90"/>
          <el-table-column prop="aac003" label="姓名" width="90"/>
          <el-table-column prop="aac002" label="身份证" width="165"/>
          <el-table-column label="审核类型" width="120">
            <template #default="{row}">{{ T911[row.atb911] || row.atb911 }}</template>
          </el-table-column>
          <el-table-column label="审核标志" width="90">
            <template #default="{row}">{{ T912[row.atb912] || row.atb912 }}</template>
          </el-table-column>
          <el-table-column prop="aab004" label="单位" min-width="140" show-overflow-tooltip/>
          <el-table-column prop="atb931" label="结算单元" min-width="120" show-overflow-tooltip/>
          <el-table-column prop="aae00a" label="职工号" width="80"/>
          <el-table-column prop="aae019" label="提交经办人" width="90"/>
          <el-table-column prop="atb913" label="审核内容" min-width="130" show-overflow-tooltip/>
          <el-table-column label="操作" width="150">
            <template #default="{row}">
              <wb-dsf-tip :menu="'人才派遣管理›员工管理›员工信息审核'" :page="st.dlg ? st.dlg.d.page : 'td/b/d tdbd_cont'"
                area="审核信息查询" btn="单笔审核" note="按 ATB911 路由子页弹窗: 20→xinqsh(doNew)/21→bgsh(doCbSh, 旧实挂 tdbd_cont.js:554, 179 改接 REQ-4cc01638/1d7d5f25)/22 双分支 atb91z 空→renewall·非空→xuqsh(179/M20)/23→zzsh(终止审核批量单键)/24→ygdzsh/25→jbbgsh/26→dzjsdy">
                <el-button size="small" type="primary" plain @click.stop="openDlg(row)">单笔审核</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="人才派遣管理›员工管理›员工信息审核" page="td/b/d tdbd_cont" area="审核信息查询" btn="撤销合同终止"
                note="旧 doCancle(tdbd_cont.js:408-448): 仅 23/27 可操作; confirm「取消终止将恢复原合同信息有效，该操作不能回退，是否继续？」→ PRC_撤销合同终止(两 -1 门+TC90 置空 17 字段+ATB90R='3', 不动 AAE100/无子表删除)→ TB91 留置 atb912='4'+aae036(桥单 121 重裁, 旧物理删/tc93_tf 删除系发明已废除); 走 REQ-4b4e4848→doTerminateCancle">
                <el-button size="small" type="warning" plain @click.stop="terminateCancle(row)">撤销终止</el-button>
              </wb-dsf-tip>
            </template>
          </el-table-column>
        </el-table>
        <wb-pager :page="st.page" :page-size="st.pageSize" :total="st.total" @change="load"/>
        <el-form inline size="small" style="margin-top:4px" @submit.prevent>
          <el-form-item label="审核不通过原因">
            <el-input v-model="st.npReason" style="width:420px" placeholder="批量审核不通过时随 prm_msg 落 TB91.AAE013(旧 form_2 jsid_aac003_1, tdbd_cont.jsp:183)"/>
          </el-form-item>
        </el-form>
        <div class="kv">行双击=单笔审核('23'/'27' 带当月门); 批量通过 23/27 分桶(终止行走终止审核批量过程); 批量不通过/错误数据删除/报盘导出×2 已接线(桥单 120); 查询域收敛旧域 in(20,21,23,25,26,27) order by atc900; 日期区间参数等值通道暂不生效</div>
      </el-tab-pane>

      <!-- ============ tdad 协议信息审核 ============ -->
      <el-tab-pane name="tdad" label="协议信息审核">
        <el-form inline size="small" @submit.prevent>
          <el-form-item label="审核类型">
            <el-select v-model="st.f2.atb911" clearable style="width:160px">
              <el-option v-for="(v,k) in T911D4" :key="k" :value="k" :label="k+' '+v"/>
            </el-select>
          </el-form-item>
          <el-form-item label="审核标志">
            <el-select v-model="st.f2.atb912" clearable style="width:120px">
              <el-option v-for="(v,k) in T912" :key="k" :value="k" :label="k+' '+v"/>
            </el-select>
          </el-form-item>
          <el-form-item label="提交经办人"><el-input v-model="st.f2.aae019" style="width:100px"/></el-form-item>
          <el-form-item label="单位名称"><el-input v-model="st.f2.aab004" style="width:150px"/></el-form-item>
          <wb-dsf-tip menu="人才派遣管理›单位协议管理›协议信息审核" page="td/a/d tdad_cont" area="审核信息查询条件" btn="查询"
            note="GET REQ-tdad_cont-tb91Store-Q→tb91Store_grid(TB91 24 列); 查询域收敛旧域 atb911 in(11,12,13,14)(旧 tdad_cont.js:67)">
            <el-button type="primary" :loading="st.busy2" @click="load2()" style="margin-left:8px">查询</el-button>
          </wb-dsf-tip>
          <el-button @click="clearF2">清空条件</el-button>
          <wb-dsf-tip menu="人才派遣管理›单位协议管理›协议信息审核" page="td/a/d tdad_cont" area="审核信息查询" btn="批量通过"
            note="审批.md 原文: 批量通过→proc PKG_RCPQ.PRC_COMFIRM_SH(真门)">
            <el-button type="success" @click="batchPass2">批量通过</el-button>
          </wb-dsf-tip>
        </el-form>
        <el-table :data="st.rows2" size="small" border :height="tH(330)" @selection-change="r=>st.sel2=r"
                  @row-dblclick="openDlg2">
          <el-table-column type="selection" width="36"/>
          <el-table-column prop="atb910" label="流水号" width="90"/>
          <el-table-column prop="atb91z" label="关联外键" width="100"/>
          <el-table-column label="审核类型" width="120">
            <template #default="{row}">{{ T911[row.atb911] || row.atb911 }}</template>
          </el-table-column>
          <el-table-column label="审核标志" width="90">
            <template #default="{row}">{{ T912[row.atb912] || row.atb912 }}</template>
          </el-table-column>
          <el-table-column prop="aab004" label="单位名称" min-width="150" show-overflow-tooltip/>
          <el-table-column prop="atb931" label="结算单元" min-width="120" show-overflow-tooltip/>
          <el-table-column prop="aae019" label="提交经办人" width="90"/>
          <el-table-column prop="bae019" label="审核经办人" width="90"/>
          <el-table-column prop="atb900" label="前置业务主键" width="110"/>
          <el-table-column prop="atb913" label="审核内容" min-width="130" show-overflow-tooltip"/>
          <el-table-column label="操作" width="110">
            <template #default="{row}">
              <wb-dsf-tip menu="人才派遣管理›单位协议管理›协议信息审核" page="td/a/d tdad_cont" area="审核信息查询" btn="单笔审核"
                note="弹窗按 atb911 分派(旧四 dialog doSave 复刻): 11→xinqsh('3':3+'1'/'4':4) 12→xuqsh=PRC_协议续签审核(过:新3'3'+'1'+旧'5'+'0'/否:新'4') 13→bgsh(过:TB92十字段抄回+3,无aae100/否:4) 14→zzsh('3':5+'0'/'4':4); 四支均TB91盖章; 不通过意见必录">
                <el-button size="small" type="primary" plain @click.stop="openDlg2(row)">单笔审核</el-button>
              </wb-dsf-tip>
            </template>
          </el-table-column>
        </el-table>
        <wb-pager :page="st.page2" :page-size="st.size2" :total="st.total2" @change="load2"/>
      </el-tab-pane>

      <!-- ============ tdae 审核信息处理 ============ -->
      <el-tab-pane name="tdae" label="审核信息处理">
        <el-form inline size="small" @submit.prevent>
          <el-form-item label="审核标志">
            <el-select v-model="st.f3.atb912" clearable style="width:120px">
              <el-option v-for="(v,k) in T912D2" :key="k" :value="k" :label="k+' '+v"/>
            </el-select>
          </el-form-item>
          <el-form-item label="审核类型">
            <el-select v-model="st.f3.atb911" clearable style="width:160px">
              <el-option v-for="(v,k) in T911D4" :key="k" :value="k" :label="k+' '+v"/>
            </el-select>
          </el-form-item>
          <el-form-item label="提交经办人"><el-input v-model="st.f3.aae019" style="width:100px"/></el-form-item>
          <el-form-item label="单位名称"><el-input v-model="st.f3.aab004" style="width:150px"/></el-form-item>
          <!-- I085 P7 余件: 组别 aab00e+审核/提交经办日期区间 4 件(JSP label verbatim·'<+'→lt+1day) -->
          <el-form-item label="组别"><el-input v-model="st.f3.aab00e" style="width:70px"/></el-form-item>
          <el-form-item label="审核经办日期开始"><el-date-picker v-model="st.f3.bd1" type="date" value-format="YYYY-MM-DD" style="width:130px"/></el-form-item>
          <el-form-item label="审核经办日期截止"><el-date-picker v-model="st.f3.bd2" type="date" value-format="YYYY-MM-DD" style="width:130px"/></el-form-item>
          <el-form-item label="提交经办日期开始"><el-date-picker v-model="st.f3.ed1" type="date" value-format="YYYY-MM-DD" style="width:130px"/></el-form-item>
          <el-form-item label="提交经办日期截止"><el-date-picker v-model="st.f3.ed2" type="date" value-format="YYYY-MM-DD" style="width:130px"/></el-form-item>
          <wb-dsf-tip menu="人才派遣管理›单位协议管理›审核信息处理" page="td/a/e tdae_cont" area="审核信息查询条件" btn="查询"
            note="GET REQ-tdae_cont-tb91Store-Q; 查询域收敛旧域 atb911 in(11,12,13,14) and atb912<>'1','2'(旧 tdae_cont.js:45-47, atb912 排除=业务控制); 审核标志下拉仅'3'/'4'(旧 :38); 默认'4'与旧表单一致(旧 tdae_cont.js:13 页初始化/:58 doReset 双锚 setValue('4'), 123 验收 §四.4 裁决落地——开屏见不通过待处理行)">
            <el-button type="primary" :loading="st.busy3" @click="load3()" style="margin-left:8px">查询</el-button>
          </wb-dsf-tip>
          <el-button @click="clearF3">清空条件</el-button>
        </el-form>
        <el-table :data="st.rows3" size="small" border :height="tH(330)" @row-dblclick="openDlg3">
          <el-table-column prop="atb910" label="流水号" width="90"/>
          <el-table-column prop="atb91z" label="关联外键" width="100"/>
          <el-table-column label="审核类型" width="120">
            <template #default="{row}">{{ T911[row.atb911] || row.atb911 }}</template>
          </el-table-column>
          <el-table-column label="审核标志" width="90">
            <template #default="{row}">{{ T912[row.atb912] || row.atb912 }}</template>
          </el-table-column>
          <el-table-column prop="aab004" label="单位名称" min-width="150" show-overflow-tooltip/>
          <!-- I085 P7 网格 4 列补挂(旧 grid renderType 亲读: aab00e/atb913/aae013/aae020) -->
          <el-table-column prop="aab00e" label="组别" width="70"/>
          <el-table-column prop="atb913" label="审核内容" min-width="130" show-overflow-tooltip/>
          <el-table-column prop="aae013" label="备注" min-width="120" show-overflow-tooltip/>
          <el-table-column prop="aae019" label="提交经办人" width="90"/>
          <el-table-column prop="aae020" label="经办机构" min-width="130" show-overflow-tooltip/>
          <el-table-column prop="bae019" label="审核经办人" width="90"/>
          <el-table-column prop="bae036" label="审核日期" width="150">
            <template #default="{row}">{{ api.fmtDT(row.bae036) }}</template>
          </el-table-column>
          <el-table-column label="操作" width="90">
            <template #default="{row}">
              <wb-dsf-tip menu="人才派遣管理›单位协议管理›审核信息处理" page="td/a/e tdae_cont" area="已审核信息列表" btn="处理"
                note="旧 doChangeButton(tdae_cont.js:20-30)实挂 onAfterSelect 仅 atb912='4' 启用处理键(同款 disabled), doConfirm(:65-76)对 '3' 行拒绝「该信息已经审批通过，不能进行处理！」; 11→qxcl/12→xqcl/13→bgcl/14→zzcl; 再次提交=回炉三件套(桥单 121 T3, atb90r='2'+atb912='2'+aae013 注记, tb90Store-Save 双 store); 取消X 键=tdbf 驳回族(doXinqCancle/doRenewCancle/doJsdyCancle)已在 tdbf 波接线, 不重复">
                <el-button size="small" type="primary" plain :disabled="row.atb912 !== '4'" @click.stop="openDlg3(row)">处理</el-button>
              </wb-dsf-tip>
            </template>
          </el-table-column>
        </el-table>
        <wb-pager :page="st.page3" :page-size="st.size3" :total="st.total3" @change="load3"/>
      </el-tab-pane>
      </el-tabs>

      <!-- ============ 子页弹窗(单笔审核/处理) ============ -->
      <el-dialog :title="st.dlg ? st.dlg.d.t : ''" :model-value="!!st.dlg"
                 @update:model-value="v=>{ if(!v) st.dlg=null }" width="720px" destroy-on-close>
        <template v-if="st.dlg">
          <el-descriptions v-for="(v, store) in st.dlgRows" :key="store" :title="store" :column="3" border size="small" style="margin-bottom:10px">
            <template v-for="f in ['atc900','aac002','aac003','atb90r','aae100','atb900','atb903','atc90a','atc90c','atc90d','aab004','atb931','atc90g','atc909','bbb001','aaa203','atc920','atb910','atb912']" :key="f">
              <el-descriptions-item v-if="v && v[f] !== undefined && v[f] !== null" :label="f">{{ v[f] }}</el-descriptions-item>
            </template>
          </el-descriptions>
          <el-form inline size="small" @submit.prevent>
            <el-form-item v-if="st.dlg.tab==='tdad' || (st.dlg.tab==='tdbd' && (st.dlg.key==='21' || st.dlg.key==='X'))"
                          :label="st.dlg.tab==='tdad' ? '审核结果' : '审核标志'">
              <el-select v-model="st.dlgForm.atb912" style="width:160px">
                <el-option value="3" label="3 审核通过"/><!-- 旧 doList:40 AA10 ATB912 in('3','4'); tdbd 侧 label 审核标志=bgsh.jsp:889 desc -->
                <el-option value="4" label="4 审核不通过"/>
              </el-select>
            </el-form-item>
            <el-form-item :label="st.dlg.tab==='tdad' ? '审核意见' : '备注'"><!-- tdbd 备注=bgsh.jsp:895 desc 逐字 -->
              <el-input v-model="st.dlgForm.aae013" style="width:200px"
                        :placeholder="(st.dlg.tab==='tdad' || ((st.dlg.key==='21' || st.dlg.key==='X') && st.dlg.tab==='tdbd')) && st.dlgForm.atb912==='4' ? '不通过必录' : ''"/>
            </el-form-item>
            <!-- 审核内容 atb913: 旧系只读展示列(bgsh.jsp 无此 form 字段; dzjsdy.jsp:61 meta readonly)——
                 tdbd 侧不再可编辑回写(179 勘正), tdae 维持现状(回炉三件套不消费) -->
            <el-form-item label="审核内容"><el-input v-model="st.dlgForm.atb913" style="width:340px" :disabled="st.dlg.tab!=='tdae'"/></el-form-item>
          </el-form>
          <div style="text-align:right">
            <wb-dsf-tip v-if="st.dlg" :menu="'人才派遣管理(审批角色)'" :page="st.dlg.d.page" area="审核信息" :btn="st.dlg.d.save.label"
              :note="'审批.md 逐键: '+st.dlg.d.save.label+' → '+(st.dlg.d.save.kind==='proc' ? 'proc PRC_员工终止审核_批量(单键)' : (st.dlg.d.save.kind==='doZhongzhi' ? '守卫链→confirm→PRC_CHANGE_BASE→para 门→条件开 mxjs(PRC_PASS_JS) / 直落 PRC_员工终止审核_批量(zhongzhi_sh doSave :15-128 复刻)' : (st.dlg.d.save.kind==='doAudit' ? 'audit 节→TdaProtocolCases.auditProtocol(TB90 分支写+TB91 盖章, 旧 dialog doSave 复刻)' : st.dlg.d.save.code)))">
              <el-button type="primary" :loading="st.dlgBusy"
                 @click="st.dlg.tab==='tdad' ? saveDlg2() : (st.dlg.tab==='tdae' ? saveDlg3() : saveDlg())">
                {{ st.dlg.d.save.label }}</el-button>
            </wb-dsf-tip>
            <el-button @click="st.dlg=null">关闭</el-button>
          </div>
        </template>
      </el-dialog>

      <!-- '27'→mxjs 员工基数调整补退明细子窗(M24/M25; 旧 tdbd_dialog_mxjs.jsp 亲读复刻,
           列序 :30-46 verbatim 17 列; FieldSet title=补退明细 :24) -->
      <el-dialog title="员工基数调整补退明细" :model-value="st.mxjs && st.mxjs.open"
                 @update:model-value="v=>{ if(!v) st.mxjs.open=false }" width="1050px" destroy-on-close>
        <el-table :data="st.mxjs.rows" size="small" border max-height="300" v-loading="st.mxjs.busy">
          <el-table-column type="index" label="#" width="44"/>
          <el-table-column prop="atc932" label="社保所属年月" width="110"/>
          <el-table-column v-for="c in ['aaa301','bba001','baa001','aaa302','bba002','baa002','aaa304','bba003','baa003','aaa305','bba004','aaa306','bba005','bba000','baa000','atc9eh','atc9t4']"
                           :key="c" :prop="c" :label="c" min-width="105"/>
        </el-table>
        <div style="text-align:right;margin-top:10px">
          <wb-dsf-tip menu="人才派遣管理(审批角色)" page="td/b/d tdbd_dialog_mxjs" area="补退明细" btn="全 部 审 核 通 过"
            note="旧 mxjs.js doPass :40-58→PKG_RCPQ_FZ.PRC_PASS_JS(atc900,'3'); 铁律1: 生产包体 INVALID(备份库实测活调 ORA-04063/06508), 新走 B6-2 重建轨(ac10 atc9t4 行翻); 文案 :51-53 verbatim">
            <el-button type="primary" :loading="st.mxjs.busy" @click="passJs('3')">全 部 审 核 通 过</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="人才派遣管理(审批角色)" page="td/b/d tdbd_dialog_mxjs" area="补退明细" btn="审 核 不 通 过"
            note="旧 mxjs.js doPassNo :16-34→PRC_PASS_JS(atc900,'4'); 文案 :27-30 verbatim">
            <el-button type="warning" :loading="st.mxjs.busy" @click="passJs('4')">审 核 不 通 过</el-button>
          </wb-dsf-tip>
          <el-button @click="st.mxjs.open=false">关 闭</el-button>
        </div>
      </el-dialog>
    </div>`,
    setup() {
      onMounted(onMountedAll);
      return { st, T911, T912, T911D6, T911D4, T912D2,
        load, clearF, batchPass, batchNoPass, delError, expbz, terminateCancle, openDlg, saveDlg,
        load2, clearF2, batchPass2, openDlg2, saveDlg2, load3, clearF3, openDlg3, saveDlg3, api, passJs };
    },
  };
})();
