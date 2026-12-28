/* 社保报增回盘(M2, 仿东软 tdck): 名册由合同推导推送 TC9W → 报增查询 → 成果确认
   (报增成功=写 TC9W_BP aaa90w='1'/报增失败异议='2') → 延续至下月/审核通过(复用
   PKG_保险人员增减 忠实行为) → 成功校验/回盘提交(/proc 已移植过程直调)。
   旧"报增名册导入"为生产 INVALID 死包不移植; 局方回盘文件导入留 M5(TC9W_HZ)。 */
(() => {
  const { reactive, ref, onMounted, computed } = Vue;
  const { api } = WB;
  const { ElMessageBox } = ElementPlus;

  const rp = reactive({ ym: "202611", kind: "social", aab001: null, aaa030: null,
    aaa020: "", bucket: "hx", log: "", busy: false });
  const isMed = () => rp.kind === "medical";
  const isHf = () => rp.kind === "housingfund";
  const isSm = () => rp.kind === "smedical";
  const isGs = () => rp.kind === "sgongshang";
  const isMg = () => rp.kind === "mgongshang";
  // 单451/H06(debug 库·高·确定): 桶参数守卫从 isHf() 放宽为三桶页签(hf/sm/gs)——省工伤/省医保
  // 桶选择器与后端三桶分查(HzController sgongshang/smedical `when(bucket)` )早已就位, 唯 loadBp
  // 恒不发送 bucket=补差/工资表/减免桶查询整体失效。修法=档 §7.1(推荐方案·后端零改动)。
  const hasBucket = () => isHf() || isSm() || isGs();
  const procName = (base) => isMg()
    ? "PKG_保险人员增减.PRC_市工伤异动回盘" + base
    : isGs()
    ? "PKG_保险人员增减.PRC_省工伤异动回盘" + base
    : isSm()
    ? "PKG_保险人员增减.PRC_省医保异动回盘" + base
    : isHf()
    ? "PKG_保险人员增减.PRC_公积金异动回盘" + base
    : isMed()
    ? "PKG_保险人员增减.PRC_市医保异动回盘" + base
    : "PKG_保险人员增减.PRC_社保异动回盘" + base;
  const kindQS = () => "&kind=" + rp.kind;
  const rows = ref([]); const heads = ref([]); const units = ref([]);
  const bpRows = ref([]); const bpLog = ref("");
  const bjRows = ref([]); const bjLog = ref("");
  const dlg = reactive({ show: false, atc9w0: null, name: "", abp001: "", abp004: "", aaa001: "" });
  // 单540 T1 六票读腿弹窗态: knbj=#11 跨年补缴名单(旧 tdcae_dialog_knbj.jsp form_1 两域
  // 姓名 aac003/公民身份号码 aac002+grid_1 tc08 行集)·qf=#12 查看启封名单(旧 grid_4
  // tc9u_bp02 行集 11 列·label=tc9u_bp02Store.ds.js metaData verbatim)
  const knbjDlg = reactive({ show: false, aac003: "", aac002: "", rows: [] });
  const qfDlg = reactive({ show: false, rows: [] });

  // ── 码表接线(单468 批7·直查尺 hit: tc9w_bp ace10a 值域⊆ACE10A 键域→接线显名;
  //    旧锚 grid tdcae_cont.jsp:299/:321 lemis_codelist_ace10a 亲读; PG+Oracle 备份库
  //    aa10 双侧 5 行全同 2026-12-19; sm bj 桶 :594/hf 桶 :614 两 prop 列挂 formatter,
  //    社医工结果网格校验列三分支 tag 承载形不触=该面无 tdcae 锚·对照表如实申报) ──
  const HZ_CODEFMT = { ace10a: "ACE10A" };
  const HZ_MAPS = {};
  for (const f in HZ_CODEFMT) HZ_MAPS[f] = reactive({});
  async function loadHzCodes() { // AA10 正本拉取(逐族成功才覆写·失败保原码直显·批4 同形)
    const _maps = HZ_MAPS; for (const f in _maps) WB.codeFmt[f] = _maps[f]; // 先注册后填(r6 课·批7 同族自纠): 首渲读 reactive proxy 建 get 依赖, 键填触发重渲自动翻——尾行注册形=自动载入早于拉取完成即 raw 定格
    const cats = [...new Set(Object.values(HZ_CODEFMT))];
    for (const cat of cats) {
      try {
        const rows = await api.wb("/codes?category=" + encodeURIComponent(cat));
        if (!rows || !rows.length) continue;
        for (const r of rows)
          for (const f in HZ_CODEFMT) {
            if (HZ_CODEFMT[f] !== cat) continue;
            HZ_MAPS[f][String(r.aaa102)] = r.aaa103;
          }
      } catch (e) { /* 拉取失败: 原码直显 */ }
    }
  }
  const fmtCol = (row, column, cellValue) => WB.fmtCell(column.property, cellValue);

  async function loadUnits() {
    try { units.value = (await api.wb("/units")) || []; } catch (e) { /* 保底 */ }
  }

  async function push() {
    // 单497 刀①: 工伤两态推送断链修平——修前载荷 {ym,kind,aab001,aae011} 无 aaa110, 服务端
    // HzController gsFilter 守卫(:70-72 `r.aaa110 ?: return {appCode:-1, errMsg:"工伤推送须带
    // aaa110 属地过滤"}`, WHERE t.aaa130='$loc' :78 忠实镜像 PRC_市工伤人员增减 候选段 dump
    // PACKAGE_BODY_PKG_保险人员增减.sql L8155-8175 AAA130=PRM_AAA110)→功能死。取值源=参保属地
    // rp.aaa020(本页 :427-432 el-select :value=h.aaa100 区划码·label aaa101; 旧端邻族同构锚=
    // tdcbo_cont.jsp:70 jsid_aaa100 renderType aaa100 区划树 label aaa101 →tdcbo_cont.js:247
    // getValue→paraIn[4]=PRM_AAA110, spec :233-239); 同页既有同形先例=gzb() :331 省医保工资表
    // 载荷 `aaa110: rp.aaa020`。旧端市工伤推送 UI 零调用方(PRC_市工伤人员增减 webapp 全谱
    // 无人调·backup 库无 '4' 行=名单从未走完·wxyj-frontend-parity.md :305/:262)→本键=新端
    // 扩展形(等效替代延伸·服务端候选段忠实)如实申报。门=工伤态属地必选(服务端契约 aaa110
    // 必传的最小映射; 旧端无缺属地显式门文案——tdcbo doCreate 仅 form_1.validate() 必录门
    // tdcbo_cont.js:227-230, jsid_aaa100 meta 无 required; 同页五处先例文案=双件门「先选户头
    // 与参保属地」:125/:197/:208/:328/:366, 本门单件随件收窄「先选参保属地」; pushLocked
    // 前端防呆先例 :359 同族), 他险种服务端不读 aaa110(med/sm=行级 aaa110 IS NOT NULL :65/:67)零涉。
    if ((isGs() || isMg()) && !rp.aaa020) {
      ElementPlus.ElMessage.warning("先选参保属地"); return;
    }
    rp.busy = true; rp.log = "";
    try {
      const r = await api.wb("/hz/push", { ym: rp.ym, kind: rp.kind,
        aab001: rp.aab001 || null, aae011: api.store.oper.aae011,
        aaa110: rp.aaa020 || null });
      // 单497 刀②: 修前 `r.msg || 已推送 ${r.pushed} 人` 成功载荷字段读法套在错误载荷上——
      // api.js post() 仅对 b.error 键 throw(errMsg 键透传)→错误应答 {appCode:-1, errMsg} 原样
      // 返回→r.msg=undefined→「已推送 undefined 人」直露(β 实拍)。修后按 appCode 分态: 成功=
      // r.msg(服务端 :125-126 恒有)回显·兜底保旧形; 错误=errMsg 原文(旧端同源锚=tdcbo_cont.js
      // :256-262 `if (value["appCode"]=="-1") { MessageBox.alert({message: value["errMsg"]}) }`
      // 错误态回显服务端 errMsg·新承载=rp.log 灰字域)·兜底防 undefined 族再露。
      rp.log = r.appCode === 1
        ? (r.msg || `已推送 ${r.pushed} 人`)
        : (r.errMsg || `推送失败(appCode=${r.appCode})`);
      if (r.skipped && r.skipped.length) rp.log += " 跳过: " + r.skipped.slice(0, 5).join(", ");
      await loadHeads();
    } catch (e) { ElementPlus.ElMessage.error(e.message); }
    rp.busy = false;
  }

  async function loadHeads() {
    try { heads.value = (await api.wb("/hz/heads?ym=" + rp.ym + kindQS())) || []; }
    catch (e) { heads.value = []; }
  }

  async function loadRoster() {
    if (!rp.ym) { ElementPlus.ElMessage.warning("选年月"); return; }
    rp.busy = true; rp.log = "";
    try {
      const q = `ym=${rp.ym}${kindQS()}` + (rp.aaa030 ? `&aaa030=${rp.aaa030}` : "") +
        (rp.aaa020 ? `&aaa020=${encodeURIComponent(rp.aaa020)}` : "");
      rows.value = (await api.wb("/hz/roster?" + q)) || [];
      rp.log = `报增名册 ${rp.ym}: 共 ${rows.value.length} 人`;
    } catch (e) { ElementPlus.ElMessage.error(e.message); }
    rp.busy = false;
  }

  function openOk(row) {
    dlg.atc9w0 = row.atc9w0; dlg.name = row.aac003; dlg.abp001 = api.YMD; dlg.aaa001 = ""; dlg.abp004 = "";
    dlg.show = true;
  }
  async function saveOk() {
    try {
      const r = await api.wb("/hz/confirm", { atc9w0: dlg.atc9w0, ok: true, kind: rp.kind,
        abp001: dlg.abp001, abp004: dlg.abp004, aaa001: dlg.aaa001, aae011: api.store.oper.aae011 });
      dlg.show = false; rp.log = r.msg; loadRoster();
    } catch (e) { ElementPlus.ElMessage.error(e.message); }
  }
  async function confirmNo(row) {
    try {
      const v = await ElMessageBox.prompt(`报增失败原因(【${row.aac003}】)`, "报增失败(异议)",
        { inputValue: "报增失败" });
      const r = await api.wb("/hz/confirm", { atc9w0: row.atc9w0, ok: false, kind: rp.kind,
        aae013: v.value, aae011: api.store.oper.aae011 });
      rp.log = r.msg; loadRoster();
    } catch (e) { if (e !== "cancel" && e?.message) ElementPlus.ElMessage.error(e.message); }
  }

  const selRows = ref([]);
  const ckGrid = ref(null); // 单496(c): 名册网格 ref(重置键 EP 内部勾选态清选用)
  function sel() { return selRows.value; }
  const fileInput = ref(null);
  function pickFile() { fileInput.value.click(); }
  /* M5: 局方申报结果(回盘)文件导入 — 社保=社保异动回盘 9 列/市医保=个人缴费信息 17 列,
     按证件或报盘行序对齐名册写 TC9W_BP/BP04 待校验, 之后走成功校验→回盘提交 */
  async function uploadBp(ev) {
    const f = ev.target.files[0]; if (!f) return;
    // 源对话框必选户头/参保属地(AAE002/AAA030/AAA020 取自对话框参数)
    if (!rp.aaa030 || !rp.aaa020) { ElementPlus.ElMessage.warning("先选户头与参保属地"); ev.target.value = ""; return; }
    // 源对话框重导语义: 该月已存在数据时确认"删除后重新导入"(§6.3)
    if ((bpRows.value || []).length) {
      try {
        await ElMessageBox.confirm(
          `该月(${rp.ym})已存在 ${bpRows.value.length} 行回盘暂存数据，删除后重新导入？`, "重新导入确认");
      } catch (e) { ev.target.value = ""; return; }
    }
    try {
      const fd = new FormData();
      fd.append("file", f);
      const r = await fetch(`/wb/hz/import-bp?ym=${rp.ym}&kind=${rp.kind}&aae011=${api.store.oper.aae011}` +
        `&aaa030=${rp.aaa030}&aaa020=${encodeURIComponent(rp.aaa020)}`,
        { method: "POST", body: fd });
      const j = await r.json();
      if (j.appCode !== 1) { ElementPlus.ElMessage.error(j.errMsg || "导入失败"); }
      else {
        // 自动回填匹配到的户头/参保属地 — 台账查询依赖二者, 未选时静默跳过会让导入"看起来没反应"
        if (j.aaa030) { rp.aaa030 = j.aaa030; }
        if (j.aaa020) { rp.aaa020 = j.aaa020; }
        const fails = j.rejects || [];
        rp.log = j.msg + (fails.length ? " 失败明细: " + fails.join("；") : "");
        loadBp(); loadRoster();
        if (!fails.length) {
          ElementPlus.ElMessage.success(`导入完成：成功 ${j.imported || 0} 行(待成功校验)`);
        } else {
          // 部分失败: 弹明细框逐行列出(旧系统为批次表格红色行+汇总弹窗, 此处等价可读化)
          // 行数口径: 符合数=后端 matched 显式回传(回执117 裁决 B: 医保域拒收行不入台账
          // imported 即全符合; social 不符行已标 2 留台账)——旧式 imported-unmatched 推导
          // 仅作无 matched 字段的兜底
          const matched = j.matched != null ? j.matched : (j.imported || 0) - (j.unmatched || 0);
          ElementPlus.ElMessageBox.alert(
            `<div style="font-size:13px;line-height:1.9"><b>导入 ${j.imported || 0} 行</b>（写入回盘台账）：` +
            `<b style="color:#67c23a">符合 ${matched} 行</b>（可点"成功校验→回盘提交"）；` +
            `<span style="color:#f56c6c">不符合 ${fails.length} 行</span>（匹配不到社保在保合同，改数据后重新导入或跳过）：<br/>` +
            fails.map(x => `· ${x.replace(/</g, "&lt;")}`).join("<br/>") + "</div>",
            "导入结果", { dangerouslyUseHTMLString: true, type: "warning" });
        }
      }
    } catch (e) { ElementPlus.ElMessage.error(e.message); }
    ev.target.value = "";
  }
  async function nextMonth() {
    const s = sel(); if (!s.length) { ElementPlus.ElMessage.warning("请勾选名册行"); return; }
    try {
      const r = await api.wb("/hz/next", { atc900: s.map(x => x.atc900) });
      rp.log = r.msg || "已延续"; loadRoster();
    } catch (e) { ElementPlus.ElMessage.error(e.message); }
  }
  async function pass() {
    const s = sel(); if (!s.length) { ElementPlus.ElMessage.warning("请勾选名册行"); return; }
    try {
      const r = await api.wb("/hz/pass", { atc900: s.map(x => x.atc900),
        atc9w0: s.map(x => x.atc9w0) });
      rp.log = r.msg || "已审核通过"; loadRoster();
    } catch (e) { ElementPlus.ElMessage.error(e.message); }
  }

  /* 409w4 批1①: 公积金报增员工键(旧 tdcae_cont.js:449-491 doGy verbatim 承载·md 20【缺键】
     补齐)。⭐旧 page_init :57 connect 后 :58 btn_gy.domNode.style.display="none" 运行态隐藏
     →照 409w1 P 件批量审批先例=可见可用实施+候认② 申报。
     门1 勾选零行「请选择一条数据!」(:451-454)→门2 必录「请校验必录项!」(:455-458·旧
     form_1.validate→新=户头/属地已选等效必录)→PRC_公积金报增员工 [atc900,aae002,aaa030,
     aaa100→PRM_AAA020 位,aae011](:469-476)→成功 doQuery1()。
     承载形变申报: ①旧 grid_2 selectType='single'(tdcae_cont.jsp:169)单行→新=勾选集
     join(',')——过程体 PRM_ID 原生 REGEXP_SUBSTR 逗号拆分(audit_PKG_保险人员增减.sql
     :5603-5605)同契约承载; ②旧 aae002=当前DB时间 yyyyMM(:466 覆写 :462 表单值)→新=工作台
     所选年月 rp.ym(名册行所属月); ③成功=bare alert() 空弹窗 quirk 不搬(R287 先例)→新=
     success toast; ④doQuery1 名单重查→新=loadRoster() 名册重查。 */
  async function gyHf() {
    const s = sel();
    if (!s.length) { ElementPlus.ElMessage.warning("请选择一条数据!"); return; }
    if (!rp.aaa030 || !rp.aaa020) { ElementPlus.ElMessage.warning("请校验必录项!"); return; }
    try {
      await api.proc("PKG_保险人员增减.PRC_公积金报增员工", {
        id: s.map(x => String(x.atc900)).join(","), aae002: rp.ym,
        aaa030: String(rp.aaa030), aaa020: rp.aaa020, aae011: api.store.oper.aae011 });
      ElementPlus.ElMessage.success("报增员工完成");
      loadRoster();
    } catch (e) { ElementPlus.ElMessage.error("报增员工失败: " + e.message); }
  }

  async function loadBp(bucketArg) {
    if (!rp.aaa030 || !rp.aaa020) { ElementPlus.ElMessage.warning("先选户头与参保属地"); return; }
    // 单451/H06 §7.1.5: 固化触发时刻桶(M20 固化配置同型·防异步期切桶串页/日志失真);
    // typeof 门=裸绑定 @click="loadBp" 场景 Vue 会把 PointerEvent 作首参传入(ui451 r1 网络捕获
    // 实拍 bucket=[object PointerEvent]), 只认 string 实参, 事件对象一律落回 rp.bucket。
    const bk = typeof bucketArg === "string" && bucketArg ? bucketArg : rp.bucket;
    try {
      const bq = hasBucket() ? `&bucket=${bk}` : "";
      bpRows.value = (await api.wb(`/hz/bp?ym=${rp.ym}${kindQS()}${bq}&aaa030=${rp.aaa030}&aaa020=${encodeURIComponent(rp.aaa020)}`)) || [];
      const s = bpRows.value.filter(r => r.aaa90w === "1").length;
      const y = bpRows.value.filter(r => r.aaa90w === "2").length;
      bpLog.value = `回盘批次(${rp.ym} 户头${rp.aaa030}${hasBucket() ? " 桶" + bk : ""}): 共 ${bpRows.value.length} 行` +
        (isHf() ? "" : `(成功 ${s}/异议 ${y})`);
    } catch (e) { ElementPlus.ElMessage.error(e.message); }
  }
  async function check() {
    try {
      const r = await api.proc(procName("校验"),
        { aae002: rp.ym, aaa030: rp.aaa030, aaa020: rp.aaa020 });
      bpLog.value = `成功校验: 通过 ${r.pass ?? "-"} / 拒绝 ${r.reject ?? "-"}`;
    } catch (e) { bpLog.value = "校验失败: " + e.message; }
  }
  // 旧弹窗 checkIsHave 提交门(市医保 tdcay_dialog_import.js:33/40/59 · 省医保 tdcah:32/51 ·
  // 省工伤 tdcbp:32/51 doCommit): 点提交先实查批次行——市医保先拦 '2' 拒绝行("存在导入失败
  // 数据，请修改后重新导入!"), 三险种 0 个 '3' 符合行→"无可提交数据!"且不调过程。
  // 社保 tdck:32 与公积金 tdcae:387 旧门已注释=死门, 忠实不加; 市工伤无旧导入弹窗。
  // 门计数范围旧=按年全户头(tdcay 带 aaa030/tdcah/tdcbp 仅 aae002), 新=当前户头+属地,
  // 与新提交过程作用域一致(有意差异, 收紧)。
  async function commit() {
    if (isMed() || isSm() || isGs()) {
      await loadBp(); // 旧弹窗门=点击时实查(tdcah:32/51·tdcbp:32/51 doCommit 异动桶); 单451/H06 起
      // 桶随当前所选(点击时刻固化 bk)——门口径变化=有意差异, 详见 451 回执对照表(档 §7.4 唯一裁定点)。
      const rows = bpRows.value || [];
      if (isMed() && rows.some(x => String(x.ace10a) === "2")) {
        ElementPlus.ElMessage.warning("存在导入失败数据，请修改后重新导入!");
        return;
      }
      if (!rows.some(x => String(x.ace10a) === "3")) {
        ElementPlus.ElMessage.warning("无可提交数据!");
        return;
      }
    }
    try {
      await ElMessageBox.confirm("回盘提交将按回盘桶成果更新合同状态(参保成功/异议/停保), 确认?", "回盘提交");
      const r = await api.proc(procName("提交"),
        { aae002: rp.ym, aaa030: rp.aaa030, aaa020: rp.aaa020, aae011: api.store.oper.aae011 });
      bpLog.value = (isHf()
        ? `公积金回盘提交完成: 参保成功 ${r.cbApplied ?? 0} / 停保 ${r.tzApplied ?? 0} / 名单终态置位 ${r.terminalApplied ?? 0}(W0#1)`
        : `回盘提交完成: 停保 ${r.stopApplied ?? 0} / 参保成功 ${r.successApplied ?? 0} / 异议 ${r.objectionApplied ?? 0}`);
      loadRoster();
    } catch (e) { if (e !== "cancel") bpLog.value = "提交失败: " + e.message; }
  }
  /* W1 公积金封存/异议回盘(TC9U_BP02/BP03): 校验/提交四键, 东软 tdcae 弹窗 */
  async function procPair(label, name, body, fmt) {
    try {
      const r = await api.proc("PKG_保险人员增减.PRC_公积金" + name, body);
      bpLog.value = label + ": " + fmt(r);
    } catch (e) { bpLog.value = label + "失败: " + e.message; }
  }
  const gjBody = () => ({ aae002: rp.ym, aaa030: rp.aaa030, aaa020: rp.aaa020 });
  const fcCheck = () => procPair("封存校验", "封存回盘校验", gjBody(), r => `清洗 ${r.cleaned ?? "-"} 行(忠实: 逐行校验结果回写旧系统已注释)`);
  const fcCommit = () => procPair("封存提交", "封存回盘提交", gjBody(), r => `开户落账 ${r.applied ?? 0} / 跳过 ${r.skipped ?? 0}`);
  const yyCheck = () => procPair("异议校验", "异议回盘校验", gjBody(), r => `通过 ${r.pass ?? "-"} / 拒绝 ${r.reject ?? "-"}`);
  const yyCommit = () => procPair("异议提交", "异议回盘提交",
    { ...gjBody(), aae011: api.store.oper.aae011 }, r => `启封 ${r.hfApplied ?? 0} / 异议 ${r.yyApplied ?? 0}`);
  /* 单550 T9(C10/C11) 名册区两写键: 旧 tdcae tab1 grid_1 toolbar(jsp :129 jsid_commit「确认可报盘」/
     :130 btn_gycx「过月撤销」·connect js :34→doCommit / :49→doRevoke·两树 md5 同串亲拍):
     C10 doCommit(tdcae_cont.js:652-714 函数体内锚同拍): 空选门「无可操作数据！」(:713 全角！repr 直证)
     →逐行状态门 atc9u8!='1'暂存→「只有【暂存】状态下的数据可以进行提交,请核查!」(:659 半角逗号+半角!
     repr 直证·写目标 TC9U.atc9u8 varchar(3) information_schema 实拍)→置 atc9u8='3'(:662)→
     PROC PRC_公积金增减确认(aae002,aaa100,'1')(:666-670)与 REQ-tdcae_cont-tc9uStore-Commit save(:680-681)
     并发(getProcedure sync 缺省 false=异步·lemis/util/Util.js:282 实文·save 同步先发·PROC err 弹窗后到
     不拦截 save=旧端 quirk·「提交审核成功！」:683 全角！与 PROC 结果无关)→doQuery(:685)。
     新承载: PROC=忠实报错腿(TdcgjGjjQrProc·铁律 1 四证 dump+DbProcCall work/ddcp550)不 await catch 弹错
     =并发形; save 腿=api.interaction rows {atc9u0(主键·roster P1 别名 atc9w0), atc9u8:"3", __state:"modified"}
     (UpdateExecutor modified 语义=载荷须含主键域+updateValue 只覆盖提供域·543 smSaveGen 同构)→
     ElMessage.success→loadRoster()。
     C11 doRevoke(:497-524 同拍): 空选门「请选择一条数据!」(:500 半角! repr 直证)→单行 atc9u0
     (:503-504·旧 grid_1 selection single jsp:92·getRow([i]) 数组下标隐式 toString=getRow(i))→
     PROC PRC_公积金过月撤销([atc9u0])(:505-506)→err errMsg(:509-513); 成功支「撤销成功！」(:517-519)
     +doQuery(:520)=不可达守卫(忠实报错腿 TdcgjGjjGycxProc·PRC_医保过月撤销 TdInsGycxProc 先例同形)。
     新承载: selRows[0](旧 single→新多选集首行=承载形变申报)·参名自拟=残骸无形参声明可考如实申报。 */
  async function confirmBp() { // C10 确认可报盘: 写腿主体=REQ Commit save(TC9U.atc9u8 '1'→'3')·PROC 腿=报错并发
    if (!isHf()) return;
    if (!selRows.value.length) { ElementPlus.ElMessage.warning("无可操作数据！"); return; }
    const bad = selRows.value.find(r => (r.atc9w8 ?? "") !== "1"); // atc9u8 别名 atc9w8(HzController roster P1)
    if (bad) { ElementPlus.ElMessage.warning("只有【暂存】状态下的数据可以进行提交,请核查!"); return; }
    api.proc("PKG_保险人员增减.PRC_公积金增减确认",
      { aae002: rp.ym, aaa100: rp.aaa020, flg: "1" })
      .catch(e => ElementPlus.ElMessage.error(e.message)); // 旧异步并发形: PROC err 不拦截 save 腿(Util.js:282)
    try {
      await api.interaction("REQ-tdcae_cont-tc9uStore-Commit", { store: "tc9uStore_grid",
        rows: selRows.value.map(r => ({ atc9u0: r.atc9w0, atc9u8: "3", __state: "modified" })) });
      ElementPlus.ElMessage.success("提交审核成功！");
      loadRoster();
    } catch (e) { ElementPlus.ElMessage.error(e.message); }
  }
  async function gycxMonth() { // C11 过月撤销: 单腿 PROC=忠实报错腿·成功支不可达不搬
    if (!isHf()) return;
    if (!selRows.value.length) { ElementPlus.ElMessage.warning("请选择一条数据!"); return; }
    try {
      await api.proc("PKG_保险人员增减.PRC_公积金过月撤销", { atc9u0: selRows.value[0].atc9w0 });
      // 旧「撤销成功！」(:517-519)=不可达守卫忠实不加(handler 恒 appCode=-1)
    } catch (e) { ElementPlus.ElMessage.error(e.message); }
  }
  /* 单540 T1 tdck 2b 六票读腿(东软 tdcae 员工公积金报增申请·页签折叠伪影组活键=539 课·
     全读腿零写·connect jsid_export3/export4/print1/knbj/query_tab4/export6 :21-:45 全证活态):
     逐键 verbatim 亲读(rainbowpq 实文铁律10): #8 doExport3(:803-826) #9 doExport4(:828-850)
     #10 doPrint1(:67-79) #11 doKnbj(:1027-1043) #12 doQueryTab4(:1044-1060) #13 doExport6(:852-875)。 */
  // 旧门 Oracle substr(aaa100,3,2) 为 1-based(第3-4字符); JS String.substr 是 0-based
  // (substr(3,2)=第4-5字符 '90'≠'99' 恒 false——540 探针实锤), 用 slice(2,4) 同位对齐
  const isSheng = () => (rp.aaa020 || "").slice(2, 4) === "99"; // 判省级同形(:809/:834)
  // #10 情况说明(:67-79): 无门; para=表单实值拼装(:72-74 aaa030/aaa100/aae002+y/m/d);
  // y/m/d 旧=服务器DB时间(lemis.util.getCurrentDBTime :68)→新=浏览器本地时点(承时基差异申报);
  // window.open 直开→report-pilot 静态复刻 68bcefbd(正文人数/合计=TC9U_BP01 聚合·署名 aa03.aaa031)。
  function bjsm() {
    const d = new Date();
    const q = "reportId=68bcefbd-cd26-4e71-ae65-095904877ed1" +
      `&aaa030=${rp.aaa030 ?? ""}&aaa100=${encodeURIComponent(rp.aaa020)}&aae002=${rp.ym}` +
      `&y=${d.getFullYear()}&m=${d.getMonth() + 1}&d=${d.getDate()}`;
    window.open("/wb/report-pilot/static?" + q);
  }
  // 下载承载=tddyExport 范式(fetch+!ok throw+Content-Disposition filename* 解析+downloadBlob);
  // 文件名=旧 filename 参数硬编码(无时间戳现状如实=UTC 候裁在案勿统一)。
  async function dlExport(url, fallback) {
    const resp = await fetch(url);
    if (!resp.ok) throw new Error("HTTP " + resp.status);
    const m = (resp.headers.get("Content-Disposition") || "").match(/filename\*=UTF-8''([^;]+)/);
    api.downloadBlob(await resp.blob(), m ? decodeURIComponent(m[1]) : fallback);
  }
  // #8 导出省补缴信息(:803-826): 双门 verbatim 半角!(:805「请先选择险金户头名称!」/
  // :809「请选择参保属地为省级!」); 16 列 hql 省级硬滤 substr(aaa100,3,2)='99'(:820);
  // 注释行数门「无可导出数据!」(:812-816)=死支不搬(零行=仅标题行导出忠实)。
  async function expSheng() {
    if (!rp.aaa030) { ElementPlus.ElMessage.warning("请先选择险金户头名称!"); return; }
    if (!isSheng()) { ElementPlus.ElMessage.warning("请选择参保属地为省级!"); return; }
    try {
      await dlExport(`/wb/hz/bp-sheng-export?ym=${rp.ym}&aaa030=${rp.aaa030}&aae011=${api.store.oper.aae011}`,
        "省公积补缴记录.xls");
    } catch (e) { ElementPlus.ElMessage.error(e.message); }
  }
  // #9 导出市补缴信息(:828-850): 双门(:830 户头门/:834 反向门「请选择参保属地为市级!」);
  // 5 列 hql con 含 aaa100=属地(:843)。
  async function expShi() {
    if (!rp.aaa030) { ElementPlus.ElMessage.warning("请先选择险金户头名称!"); return; }
    if (isSheng()) { ElementPlus.ElMessage.warning("请选择参保属地为市级!"); return; }
    try {
      await dlExport(`/wb/hz/bp-shi-export?ym=${rp.ym}&aaa030=${rp.aaa030}&aaa100=${encodeURIComponent(rp.aaa020)}&aae011=${api.store.oper.aae011}`,
        "市公积补缴记录.xls");
    } catch (e) { ElementPlus.ElMessage.error(e.message); }
  }
  // #13 导出基数申报(:852-875): 单户头门(:853 半角!); excelTitle 死变量不搬(:859 赋值零引用/
  // filename :873 硬编码); 空属地旧 con 拼 aaa020=(空) 即 SQL 异常不可达/新=绑空串 0 行(承载差异申报);
  // 省级(module tdcl_gjjsheng_export 14 列 tc0a 覆写三元 526/公司名/01)/市级(tdcl_gjjshi_export 4 列)双分支。
  async function expJs() {
    if (!rp.aaa030) { ElementPlus.ElMessage.warning("请先选择险金户头名称!"); return; }
    try {
      await dlExport(`/wb/hz/bp01-export?ym=${rp.ym}&aaa030=${rp.aaa030}&aaa020=${encodeURIComponent(rp.aaa020)}&aae011=${api.store.oper.aae011}`,
        "公积金基数申报表.xls");
    } catch (e) { ElementPlus.ElMessage.error(e.message); }
  }
  // #11 跨年补缴名单(:1027-1043): 无门; DialogUtil 1200×550→el-dialog 承载; dialogData 三参
  // {aae002,aaa030,aaa100}; 弹窗 page_init doQuery=开窗即查(tc08 aaa000='3'+三参等值+
  // atc900 desc·REQ-72d644ba); onComplete→queryTc93() 全谱未定义=死 quirk 不搬(probe D4 实录)。
  async function openKnbj() {
    knbjDlg.aac003 = ""; knbjDlg.aac002 = ""; knbjDlg.rows = [];
    knbjDlg.show = true;
    await knbjQuery();
  }
  async function knbjQuery() { // 旧 doQuery: 三参等值+createCondition(form_1)(姓名/号码非空才进条件)
    try {
      const q = `ym=${rp.ym}&aaa030=${rp.aaa030}&aaa020=${encodeURIComponent(rp.aaa020)}` +
        (knbjDlg.aac003 ? `&aac003=${encodeURIComponent(knbjDlg.aac003)}` : "") +
        (knbjDlg.aac002 ? `&aac002=${encodeURIComponent(knbjDlg.aac002)}` : "");
      knbjDlg.rows = (await api.wb("/hz/knbj?" + q)) || [];
    } catch (e) { ElementPlus.ElMessage.error(e.message); }
  }
  function knbjReset() { // 旧 doReset verbatim: form_1.reset()+tc08Store.reset()=清表单+清行零重查
    knbjDlg.aac003 = ""; knbjDlg.aac002 = ""; knbjDlg.rows = [];
  }
  // C14 跨年补缴名单弹窗网格导出(单550 T9): 旧 tdcae_dialog_knbj.jsp:76 <toolbar individual="true"
  // export="1">=网格框架 CSV 导出(484 裁④静态锚·605 勘微: LemisGridExportMgr export.csv 定谳)
  // →新 api.exportCsv 同 REQ-72d644ba35b44b8e9c2247778e8d5549 同参 9 列(600/541 已签成例形·
  // fees.js expServer 同款)。列集=弹窗 9 列 verbatim(jsp grid_1 :64-74 renderType 九件·
  // aac003/aac002/aae000/ksny/jsny/aaa300 fixed+atb931/aaa031/aaa021 header·HzController /hz/knbj
  // SELECT 九域同源)。空数据门前端拦(rpc.js:770 文案逐字「无可导出数据，请重新设置查询条件后再导出」
  // 全角逗号 repr 直证·fees EXPORT_EMPTY 同形)。
  function knbjExport() {
    if (!knbjDlg.rows.length) { ElementPlus.ElMessage.warning("无可导出数据，请重新设置查询条件后再导出"); return; }
    const cols = ["aac003", "aac002", "aae000", "ksny", "jsny", "aaa300", "atb931", "aaa031", "aaa021"];
    // titles=tdcae_dialog_knbj.jsp grid_1 :64-74 label verbatim(与弹窗网格列头同源); 禁 WB.zh——
    // 全局词典 aaa300=上年度平均工资 与本弹窗 aaa300=补缴基数 碰撞(r1 UI 探针实拍 2026-12-28)。
    // 参数=物理列名 aae002(交互引擎 QueryExecutor 按列名匹配, 非物理列名静默弃——ym 是 /hz/knbj
    // 控制器映射名非 tc08 列, r2 UI 探针实拍 25 真域行泄入 2026-12-28; 旧端导出 con=createCondition
    // +dialogData 同物理名 aae002)
    api.exportCsv("REQ-72d644ba35b44b8e9c2247778e8d5549",
      { aae002: rp.ym, aaa030: rp.aaa030, aaa020: rp.aaa020,
        aac003: knbjDlg.aac003, aac002: knbjDlg.aac002 },
      cols, ["姓名", "公民身份号码", "补缴年份", "补缴开始年月", "补缴结束年月",
        "补缴基数", "结算单元名称", "险金户头名称", "区划名称"]);
  }
  // #12 查看启封名单(:1044-1060): 三件齐门(aaa030&&aaa100&&aae002 :1049)否则全角！文案
  // 「请先选择险金户头和所属地！」; selectChild(tab1) 页签跳转=承载形变不搬; 条件 ace10a='1'
  // (启封行)+三参查 TC9U_BP02(grid_4 重绑→新独立弹窗·fc 桶专查)。
  async function openQf() {
    if (!rp.aaa030 || !rp.aaa020 || !rp.ym) { ElementPlus.ElMessage.warning("请先选择险金户头和所属地！"); return; }
    try {
      qfDlg.rows = (await api.wb(`/hz/bp?ym=${rp.ym}&kind=housingfund&bucket=fc&ace10a=1` +
        `&aaa030=${rp.aaa030}&aaa020=${encodeURIComponent(rp.aaa020)}`)) || [];
      qfDlg.show = true;
    } catch (e) { ElementPlus.ElMessage.error(e.message); }
  }
  /* W2 省医保: 基数补差回盘(按 ace100 批次, tdcbm) + 省医保工资表(TC9W_BP07 重建, 调险金引擎) */
  async function bjCheck() {
    try {
      const v = await ElMessageBox.prompt("基数补差回盘批次号(ace100)", "补差校验", { inputValue: "" });
      const r = await api.proc("PKG_保险人员增减.PRC_省医保基数补差回盘校验", { ace100: v.value });
      bpLog.value = `补差校验(批次 ${v.value}): 通过 ${r.pass ?? "-"} / 拒绝 ${r.reject ?? "-"}`;
    } catch (e) { if (e !== "cancel") bpLog.value = "补差校验失败: " + e.message; }
  }
  async function bjCommit() {
    try {
      const v = await ElMessageBox.prompt("基数补差回盘批次号(ace100)", "补差提交", { inputValue: "" });
      await ElMessageBox.confirm("补差提交将重建 TJ0B2 台账(先物理删旧账, 旧系统同款), 确认?", "补差提交");
      const r = await api.proc("PKG_保险人员增减.PRC_省医保基数补差回盘提交",
        { ace100: v.value, aae002: rp.ym, aaa030: rp.aaa030, aaa020: rp.aaa020, aae011: api.store.oper.aae011 });
      bpLog.value = `补差提交(批次 ${v.value}): 落账 ${r.applied ?? 0} 行`;
    } catch (e) { if (e !== "cancel") bpLog.value = "补差提交失败: " + e.message; }
  }
  /* W2/W6 补差确认(tdcbm:101/134 · tdcbs:101/134): TJ0B2/TJ0B3.AAEZZZ 置 1/0+经办件套 */
  async function buchaQueRen(xz, flag) {
    try {
      await ElMessageBox.confirm(
        `确认${flag === "1" ? "" : "取消"}基数补差台账(${xz === "2" ? "TJ0B2 医保" : "TJ0B3 工伤"}, AAEZZZ=${flag === "1" ? 1 : 0})?`, "补差确认");
      await api.proc("PKG_保险人员增减.PRC_保险补差确认",
        { xz, flag, aae002: rp.ym, aaa030: rp.aaa030, aaa020: rp.aaa020, aae011: api.store.oper.aae011 });
      bpLog.value = `补差确认(${xz === "2" ? "医保" : "工伤"}): AAEZZZ=${flag === "1" ? 1 : 0}`;
    } catch (e) { if (e !== "cancel") bpLog.value = "补差确认失败: " + e.message; }
  }
  /* W3a 省工伤: 减免(TC09_BP→TC09) / 补差(TC9W_BP08→TJ0B3) */
  const gsBatch = () => ElMessageBox.prompt("批次号(ace100)", "批次", { inputValue: "" });
  const gsBody = (ace) => ({ ace100: ace, aae002: rp.ym, aaa030: rp.aaa030, aaa020: rp.aaa020, aae011: api.store.oper.aae011 });
  async function gsJmCheck() {
    try { const v = await gsBatch();
      const r = await api.proc("PKG_保险人员增减.PRC_省工伤减免校验", { ace100: v.value });
      bpLog.value = `减免校验(批次 ${v.value}): 通过 ${r.pass ?? "-"} / 拒绝 ${r.reject ?? "-"}`;
    } catch (e) { if (e !== "cancel") bpLog.value = "减免校验失败: " + e.message; }
  }
  async function gsJmCommit() {
    try { const v = await gsBatch();
      await ElMessageBox.confirm("减免提交将重建 TC09 台账(先物理删旧账, 旧系统同款), 确认?", "减免提交");
      const r = await api.proc("PKG_保险人员增减.PRC_省工伤减免提交", gsBody(v.value));
      bpLog.value = `减免提交(批次 ${v.value}): 落账 ${r.applied ?? 0} 行`;
    } catch (e) { if (e !== "cancel") bpLog.value = "减免提交失败: " + e.message; }
  }
  async function gsBcCheck() {
    try { const v = await gsBatch();
      const r = await api.proc("PKG_保险人员增减.PRC_省工伤基数补差回盘校验", { ace100: v.value });
      bpLog.value = `补差校验(批次 ${v.value}): 通过 ${r.pass ?? "-"}(缺月仍置过=忠实)`;
    } catch (e) { if (e !== "cancel") bpLog.value = "补差校验失败: " + e.message; }
  }
  async function gsBcCommit() {
    try { const v = await gsBatch();
      const r = await api.proc("PKG_保险人员增减.PRC_省工伤基数补差回盘提交", gsBody(v.value));
      bpLog.value = `补差提交(批次 ${v.value}): 落账 ${r.applied ?? 0} 行(TJ0B3 逐月摊分)`;
    } catch (e) { if (e !== "cancel") bpLog.value = "补差提交失败: " + e.message; }
  }
  async function gzb() {
    if (!rp.aaa030 || !rp.aaa020) { ElementPlus.ElMessage.warning("先选户头与参保属地"); return; }
    try {
      const r = await api.proc("PKG_保险人员增减.PRC_省医保工资表",
        { aaa030: rp.aaa030, aae002: rp.ym, aaa110: rp.aaa020, aae011: api.store.oper.aae011 });
      bpLog.value = `省医保工资表: 生成 ${r.rows ?? 0} 行(TC9W_BP07, 险金引擎计算)`;
      rp.bucket = "gz"; loadBp("gz"); // 单451/H06 §7.1.5: 显式固化 gz(生成后自动跳工资表桶·修前仍拉回 hx=生成结果界面上看不到)
    } catch (e) { bpLog.value = "工资表生成失败: " + e.message; }
  }

  /* 批C 甲腿 tdck 清空条件/重置两键(官方册 20-tdck ⑤ :42/:52 锚=tdcae_cont.jsp:89/:166
     公积金 tab——池 2a 承接时 verbatim 亲读勘定, 非 tdck_cont 侧):
     清空条件=tdcae_cont.js:555-577 resetForm: tc9uStore_query reset+addRow+form_1 rebind
     +解禁置灰键族(jsid_export/import/commit setDisabled(false)·新侧无置灰族=ag/bo 同族不搬)
     +tc9uStore_grid reset+grid_1 清空+id_aae002.setValue(aae002_ :11=当前DB时间 yyyyMM→
     恢复当前月)+doClearAa03Bz(:585 户头清空+grid_1 再清)。
     新承载=年月恢复当前月+单位/户头/属地清空+名册网格清空(条件区等效全清=承载形变申报)。
     重置=tdcae_cont.js:525-529 resetForm1: v_tc90_xzgjjStore_1 reset+addRow+form_2 rebind
     (grid_2 查询结果网格不动)——hz 面无 form_2 报增员工名册查询域与 grid_2 合同网格
     (403 账缺域同族)=新承载=名册勾选清空(report rstCond 同族「条件态清空」·网格不动)。
     网格导出(官方册 :70 锚=tdcae_dialog_knbj.jsp:76 toolbar export=&quot;1&quot;)承载位=跨年
     补缴名单弹窗 grid_1(tc08Store)——弹窗本体缺键在册(官方册 :59 属流程域)→移账 2c 与
     弹窗同批落刀(裁④归口勘定: 池 2a tdck 3→2·2c+1·面级 114 恒·回执申报候裁)。 */
  function ckClear() {
    const d = new Date();
    rp.ym = d.getFullYear() + String(d.getMonth() + 1).padStart(2, "0");
    rp.aab001 = null; rp.aaa030 = null; rp.aaa020 = "";
    rows.value = [];
  }
  // 单496(c) 异形刀: 旧锚重置=RowSet 复位/置 null 一律连带选择态死(tdck_cont.js doReset
  // :213-217 setDataStore(null)·tdcae_cont.js resetForm1 :525-529 store reset+addRow 连带动),
  // 旧端无「内部态残留+视觉勾残留」失同步形态; ckReset 只清 selRows 致 EP 内部勾选残留
  // (登记语义=名册勾选清空未达+下次 selection-change 陈旧行隐形回流群写域)→补 clearSelection。
  function ckReset() { ckGrid.value?.clearSelection(); selRows.value = []; }

  const stTag = (s) => ({ "1": "待校验", "4": "已校验" }[s] || (s || "-"));
  // ⭐首例前端防呆(权威记忆明示一阶段允许): 该月+户头+区划存在 ATC9W8='4' 已回盘行
  // → 生成名册按键置灰+提示; 后端 PRC_社保人员增减 :903-912 锁检查保留兜底
  const pushLocked = computed(() => (rows.value || []).some(r => r.atc9w8 === '4'));

  /* 补缴明细(M3): 调已移植过程重建 TC9W_BP05 再查询 — 参保成功且缴费截止年月<当月
     且工资截止年月=当月 的合同, 按年分组算单位/个人应补(险金引擎) */
  async function loadBj() {
    if (!rp.aaa030 || !rp.aaa020) { ElementPlus.ElMessage.warning("先选户头与参保属地"); return; }
    try {
      const r = await api.proc("PKG_保险人员增减.PRC_社保补缴明细",
        { aae002: rp.ym, aaa030: rp.aaa030, aaa020: rp.aaa020 });
      bjRows.value = (await api.wb(`/hz/bj?ym=${rp.ym}&aaa030=${rp.aaa030}&aaa020=${encodeURIComponent(rp.aaa020)}`)) || [];
      bjLog.value = `补缴明细重建: 合同 ${r.contracts ?? "-"} 个, 明细 ${r.rows ?? bjRows.value.length} 行`;
    } catch (e) { bjLog.value = "补缴明细失败: " + e.message; }
  }

  WB.pages.hz = {
    template: `
    <div class="page">
      <el-form inline>
        <el-form-item label="险种">
          <el-select v-model="rp.kind" style="width:110px" @change="rows = []; heads = []; bpRows = []; rp.bucket = 'hx'">
            <el-option value="social" label="社保"/>
            <el-option value="medical" label="市医保"/>
            <el-option value="smedical" label="省医保"/>
            <el-option value="sgongshang" label="省工伤"/>
            <el-option value="mgongshang" label="市工伤"/>
            <el-option value="housingfund" label="公积金"/>
          </el-select>
        </el-form-item>
        <el-form-item required label="年月">
          <el-date-picker v-model="rp.ym" type="month" value-format="YYYYMM"
                          placeholder="202611" style="width:120px"/>
        </el-form-item>
        <el-form-item label="单位(可空)">
          <el-select v-model="rp.aab001" filterable clearable placeholder="全部单位" style="width:240px">
            <el-option v-for="u in units" :key="u.aab001" :value="u.aab001"
                       :label="u.aab001 + ' ' + u.aab004"/>
          </el-select>
        </el-form-item>
        <el-form-item>
          <wb-dsf-tip menu="员工异动/补退费管理(社保)" page="报增名册导入(CHECK_TC9W_IMP)/tdb/p 合同新增导入"
            area="名册导入" btn="导入" note="旧报增名册导入为生产即 INVALID 死包未移植; 新系统由合同推导推送 TC9W(等效替代)">
            <el-button type="primary" :loading="rp.busy" :disabled="pushLocked" @click="push">生成名册并推送</el-button>
            <div v-if="pushLocked" class="bad">已回盘，数据锁定，可查看历史数据</div>
          </wb-dsf-tip>
          <wb-dsf-tip menu="—" page="—" area="—" btn="—" note="新系统辅助按键, 东软无对应">
            <el-button @click="loadHeads">刷新户头</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="员工异动/补退费管理(社保)" page="td/c/k 社保异动回盘/补退费(社保异动结果)"
            area="报增查询条件" btn="查询(doQueryBz)">
            <el-button @click="loadRoster">报增查询</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="员工异动/补退费管理(公积金)" page="td/c/ae 员工公积金报增申请(15)"
            area="报增查询条件" btn="清空条件"
            note="东软 btn_reset→tdcae_cont.jsp:89 →tdcae_cont.js:555 resetForm: tc9uStore_query reset+addRow+form_1 rebind+解禁置灰键族(不搬)+grid_1 清空+年月恢复当前月(aae002_ :11)+doClearAa03Bz(:585) 户头清空; 新承载=年月恢复当前月+单位/户头/属地清空+名册网格清空(条件区等效全清=承载形变申报)">
            <el-button @click="ckClear">清空条件</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="员工异动/补退费管理(公积金)" page="td/c/ae 员工公积金报增申请(15)"
            area="报增员工名册查询(form_2 区)" btn="重置"
            note="东软 btn_reset1→tdcae_cont.jsp:166 →tdcae_cont.js:525 resetForm1: v_tc90_xzgjjStore_1 reset+addRow+form_2 rebind(grid_2 网格不动); hz 面无 form_2 名册查询域与 grid_2 合同网格(403 账缺域同族)→新承载=名册勾选清空·网格不动">
            <el-button @click="ckReset">重置</el-button>
          </wb-dsf-tip>
        </el-form-item>
        <el-form-item required label="户头">
          <el-select v-model="rp.aaa030" clearable placeholder="户头" style="width:200px" @change="bpRows = []">
            <el-option v-for="h in heads" :key="h.aaa030 + '-' + h.aaa100" :value="h.aaa030"
                       :label="h.aaa030 + ' ' + (h.aaa031 || '')"/>
          </el-select>
        </el-form-item>
        <el-form-item required label="参保属地">
          <el-select v-model="rp.aaa020" clearable placeholder="属地" style="width:200px">
            <el-option v-for="h in heads.filter(x => !rp.aaa030 || x.aaa030 === rp.aaa030)"
                       :key="h.aaa100" :value="h.aaa100" :label="(h.aaa101 || '') + ' ' + h.aaa100"/>
          </el-select>
        </el-form-item>
        <el-form-item v-if="!isHf() && !isGs() && !isMg()">
          <wb-dsf-tip menu="员工异动/补退费管理(社保)" page="td/c/k 社保异动回盘/补退费"
            area="申报结果导入弹窗" btn="导入" note="局方回盘 .xls: 社保=社保异动回盘 9 列/市医保=个人缴费信息 17 列/省医保=回盘 7 列(样本见 baopan/huipan); 按证件或报盘行序对齐名册, 写 TC9W_BP/BP04/BP01 待校验; 公积金/工伤待局方实样(W0#4)未开放">
            <el-button size="small" type="warning" @click="pickFile">导入回盘文件</el-button>
          </wb-dsf-tip>
          <input ref="fileInput" type="file" accept=".xls,.xlsx" style="display:none" @change="uploadBp"/>
        </el-form-item>
        <el-form-item v-if="isHf()" label="回盘桶">
          <el-select v-model="rp.bucket" style="width:130px" @change="bpRows = []">
            <el-option value="hx" label="异动(TC9W_BP02)"/>
            <el-option value="fc" label="封存(TC9U_BP02)"/>
            <el-option value="yy" label="异议(TC9U_BP03)"/>
          </el-select>
        </el-form-item>
        <el-form-item v-if="isGs()" label="回盘桶">
          <el-select v-model="rp.bucket" style="width:140px" @change="bpRows = []">
            <el-option value="hx" label="异动(TC9W_BP09)"/>
            <el-option value="bj" label="补差(TC9W_BP08)"/>
            <el-option value="jm" label="减免(TC09_BP)"/>
          </el-select>
        </el-form-item>
        <el-form-item v-if="isSm()" label="回盘桶">
          <el-select v-model="rp.bucket" style="width:140px" @change="bpRows = []">
            <el-option value="hx" label="异动(TC9W_BP01)"/>
            <el-option value="bj" label="补差(TC9W_BP06)"/>
            <el-option value="gz" label="工资表(TC9W_BP07)"/>
          </el-select>
        </el-form-item>
      </el-form>
      <div v-if="rp.log" class="kv">{{ rp.log }}</div>

      <h4>{{ { social: "TC9W 派遣员工社保异动信息表", medical: "TC9W1 派遣员工市医保异动信息表",
        smedical: "TC9W2 派遣员工省医保异动信息表", sgongshang: "TC9W3 派遣员工省工伤异动信息表",
        mgongshang: "TC9W4 派遣员工市工伤异动信息表", housingfund: "TC9U 派遣员工公积金异动信息表" }[rp.kind] }}（报增）</h4>
      <div style="margin-bottom:6px" v-if="!isHf()">
        <wb-dsf-tip menu="员工异动/补退费管理(社保)" page="td/c/k 社保异动回盘/补退费"
          area="报增结果列表" btn="审核(doPass)" note="tc90.atc90p='0'; TC9W 更新沿用旧系统报错行为">
          <el-button size="small" type="success" @click="pass">审核通过(勾选)</el-button>
        </wb-dsf-tip>
        <wb-dsf-tip menu="员工异动/补退费管理(社保)" page="td/c/k 社保异动回盘/补退费"
          area="报增结果列表" btn="延续至下月(doNextBz)" note="tc90.aaa201 社保参保年月+1; TC9W 更新沿用旧系统报错行为">
          <el-button size="small" type="warning" @click="nextMonth">延续至下月(勾选)</el-button>
        </wb-dsf-tip>
        <span class="kv">报增失败=局方反馈未通过, 登记异议后随回盘提交; 延续至下月=社保参保年月+1(与旧系统同: TC90 延续生效, TC9W 更新按旧报错)。</span>
      </div>
      <div style="margin-bottom:6px" v-if="isHf()">
        <wb-dsf-tip menu="员工异动/补退费管理(公积金)" page="td/c/ae 员工公积金报增申请(15)"
          area="报增员工名册(grid_2 工具栏)" btn="公积金报增员工(doGy)"
          note="东软 btn_gy→tdcae_cont.jsp:187(doGy :449-491): 勾选行 PRC_公积金报增员工[atc900,当前月,aaa030,aaa100,aae011]→重查名册; ⭐旧 page_init :58 运行态隐藏该键=409w1 P 件候认② 先例, 新=可见可用; 勾选集 join(',')=过程 PRM_ID 原生逗号拆分同契约(旧单选网格承载形变); 成功空 alert() quirk 不搬">
          <el-button size="small" type="success" @click="gyHf">公积金报增员工(勾选)</el-button>
        </wb-dsf-tip>
        <span class="kv">勾选名册行后点键=按行 atc900 调 PRC_公积金报增员工(省/市分派由过程按属地 SUBSTR(,3,2) 判)。</span>
      </div>
      <div v-if="isHf()" style="margin-bottom:6px">
        <wb-dsf-tip menu="员工异动/补退费管理(公积金)" page="td/c/ae 员工公积金报增申请(15)"
          area="报增人员(tab1 grid_1 toolbar)" btn="确认可报盘(jsid_commit jsp:129·connect js:34)"
          note="单550 C10: doCommit(tdcae_cont.js:652-714) 空选门「无可操作数据！」:713→atc9u8 暂存门(非'1'→「只有【暂存】状态下的数据可以进行提交,请核查!」:659)→置 atc9u8='3'→PROC PRC_公积金增减确认(aae002,aaa100,'1')(:666-670 库中不存在=忠实报错腿 work/ddcp550 四证)与 REQ-tdcae_cont-tc9uStore-Commit save(:680-681)并发(getProcedure 异步 Util.js:282·save 不被 PROC err 拦截=旧端 quirk)→「提交审核成功！」:683→doQuery; 新=PROC 报错腿并发+save 腿 TC9U.atc9u8 '1'→'3'(modified 行集)→loadRoster">
          <el-button size="small" type="primary" @click="confirmBp">确认可报盘</el-button>
        </wb-dsf-tip>
        <wb-dsf-tip menu="员工异动/补退费管理(公积金)" page="td/c/ae 员工公积金报增申请(15)"
          area="报增人员(tab1 grid_1 toolbar)" btn="过月撤销(btn_gycx jsp:130·connect js:49)"
          note="单550 C11: doRevoke(tdcae_cont.js:497-524) 空选门「请选择一条数据!」:500→单行 atc9u0(:503-504 旧 grid_1 selection single jsp:92)→PROC PRC_公积金过月撤销([atc9u0])(:505-506 库中不存在=忠实报错腿·errMsg PLS-00302 实文直出·PRC_医保过月撤销 TdInsGycxProc 先例同形); 成功支「撤销成功！」:517-519+doQuery=不可达守卫不搬; 新=selRows[0](旧单选→新多选集首行承载形变申报)">
          <el-button size="small" type="warning" @click="gycxMonth">过月撤销</el-button>
        </wb-dsf-tip>
        <span class="kv">确认可报盘=勾选行 TC9U.atc9u8 暂存'1'→'3'(REQ-tdcae_cont-tc9uStore-Commit)+增减确认过程腿(库中不存在·报错弹窗); 过月撤销=过程腿(库中不存在·报错弹窗)。</span>
      </div>
      <el-table ref="ckGrid" :data="rows" size="small" border :height="tH(330)"
                @selection-change="s => selRows = s">
        <el-table-column type="selection" width="36"/>
        <el-table-column prop="aac003" label="姓名" width="90"/>
        <el-table-column prop="aac002" label="身份证号码" width="170"/>
        <el-table-column prop="aab004" label="单位" min-width="160" show-overflow-tooltip/>
        <el-table-column label="户头" width="70"><template #default="{row}">{{ row.aaa030 }}</template></el-table-column>
        <el-table-column label="参保属地" width="140"><template #default="{row}">{{ row.aaa101 || row.aaa100 }}</template></el-table-column>
        <el-table-column prop="aac001" label="个人编号" width="90"/>
        <el-table-column label="状态" width="80"><template #default="{row}">
          <el-tag size="small" :type="row.atc9w8 === '4' ? 'success' : 'info'">{{ stTag(row.atc9w8) }}</el-tag>
        </template></el-table-column>
        <el-table-column label="成果" width="90">
          <template #default="{row}">
            <el-tag v-if="row.confirmed_ok" size="small" type="success">报增成功</el-tag>
            <el-tag v-else-if="row.confirmed_no" size="small" type="danger">异议</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="合同落地" width="260">
          <template #default="{row}">
            <span v-if="row.bax203" style="font-size:12px">
              申报参保年月 {{ row.bax201 }} / 实际参保年月 {{ row.bax203 }} / 编号 {{ row.bax001 || '—' }}
              <el-tag size="small" :type="row.bax90p === '0' ? 'success' : row.bax90p === '2' ? 'danger' : row.bax90p === '1' ? 'warning' : 'info'"
                style="margin-left:4px">{{ row.bax90p === '0' ? '参保' : row.bax90p === '2' ? '异议' : row.bax90p === '1' ? '停保' : '—' }}</el-tag>
            </span>
            <span v-else style="color:#909399;font-size:12px">未落地(未回盘提交)</span>
          </template>
        </el-table-column>
        <el-table-column label="成果确认" width="150">
          <template #default="{row}">
            <wb-dsf-tip :menu="isHf() ? '员工异动/补退费管理(公积金)' : '员工异动/补退费管理(社保)'"
              :page="isHf() ? 'td/c/ae 员工公积金报增申请(15)' : 'td/c/k 社保异动回盘/补退费'"
              area="成果确认" :btn="isHf() ? '登记回盘结果(公积金回盘文件未到位 W0#4 前的手动通道)' : '报增成功(申报结果导入的单行等价)'"
              :note="isHf() ? '写 TC9W_BP02 正常行(基数/比例缺省=名册值), 异动回盘校验→提交后更新 TC90.ATC90W/AAA004 + W0#1 终态置位; 公积金异议走异议回盘桶' : '写 TC9W_BP 参保成功(实际参保时间+个人编号), 回盘提交后更新合同'">
              <el-button size="small" type="success" link @click="openOk(row)">{{ isHf() ? "登记回盘结果" : "报增成功" }}</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="!isHf()" menu="员工异动/补退费管理(社保)" page="td/c/k 社保异动回盘/补退费"
              area="成果确认" btn="报增失败导入" note="登记异议(aaa90w='2'+原因), 回盘提交后转参保异议">
              <el-button size="small" type="danger" link @click="confirmNo(row)">报增失败</el-button>
            </wb-dsf-tip>
          </template>
        </el-table-column>
      </el-table>

      <h4>回盘台账({{ { social: "TC9W_BP 社保异动回盘表", medical: "TC9W_BP04 市医保回盘表",
        smedical: "TC9W_BP01 省医保异动回盘表", sgongshang: "TC9W_BP09 省工伤异动回盘表",
        mgongshang: "TC9W_BP10 市工伤异动回盘表",
        housingfund: "TC9W_BP02 公积金异动回盘表 / TC9U_BP02 公积金封存回盘 / TC9U_BP03 公积金异议回盘表" }[rp.kind] }}) — 校验 → 提交</h4>
      <div style="margin-bottom:6px">
        <wb-dsf-tip :menu="isHf() ? '员工异动/补退费管理(公积金)' : '员工异动/补退费管理(社保)'"
          :page="isHf() ? 'td/c/ae 员工公积金报增申请(15)' : 'td/c/k 社保异动回盘/补退费'"
          area="成果确认(回盘批次)" btn="批次查询" note="新系统按年月/户头/属地(公积金封存桶按 aaa100)查回盘桶">
          <el-button size="small" @click="loadBp()">查询批次</el-button>
        </wb-dsf-tip>
        <wb-dsf-tip :menu="isHf() ? '员工异动/补退费管理(公积金)' : '员工异动/补退费管理(社保)'"
          :page="isHf() ? 'td/c/ae 员工公积金报增申请(15)' : 'td/c/k 社保异动回盘/补退费'"
          area="成果确认" :btn="isHf() ? '异动回盘校验' : '报增成功校验'"
          :note="isHf() ? '已移植过程 PRC_公积金异动回盘校验(清洗+匹配+编号/比例校验; W0#1: 旧校验尾置终态被注释→移至提交后)' : '已移植过程 PRC_社保异动回盘校验(清洗+逐行校验, 待审置已校验)'">
          <el-button size="small" type="primary" @click="check">{{ isHf() ? "异动校验" : "成功校验" }}</el-button>
        </wb-dsf-tip>
        <wb-dsf-tip :menu="isHf() ? '员工异动/补退费管理(公积金)' : '员工异动/补退费管理(社保)'"
          :page="isHf() ? 'td/c/ae 员工公积金报增申请(15)' : 'td/c/k 社保异动回盘/补退费'"
          area="回盘" :btn="isHf() ? '异动回盘提交' : '回盘提交'"
          :note="isHf() ? '已移植过程 PRC_公积金异动回盘提交(参保成功回写 TC90.ATC90W/AAA004/比例/基数+停保+TC90_YY; W0#1 裁决: 恢复 TC9U.ATC9U8 整批置4)' : '已移植过程 PRC_社保异动回盘提交(停保/参保成功/异议三路更新 TC90+盖章)'">
          <el-button size="small" type="danger" @click="commit">回盘提交</el-button>
        </wb-dsf-tip>
        <template v-if="isHf()">
          <wb-dsf-tip menu="员工异动/补退费管理(公积金)" page="td/c/ae 员工公积金报增申请(15)"
            area="封存回盘弹窗(tdcae:243/268)" btn="封存回盘校验/提交"
            note="封存校验净效果=文本清洗(旧系统逐行结果回写被注释, 忠实); 封存提交回写 TC90.AAA004(ATC90W='2'时同时清) + 桶行置'新开户'">
            <el-button size="small" type="primary" plain @click="fcCheck">封存校验</el-button>
            <el-button size="small" type="danger" plain @click="fcCommit">封存提交</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="员工异动/补退费管理(公积金)" page="td/c/ae 员工公积金报增申请(15)"
            area="异议回盘弹窗(tdcae:322-391)" btn="异议回盘校验/提交"
            note="异议校验: ABP003 含'100066835'+'状态封存'→启封, 否则异议; 提交: 启封置 TC9U.ATC9U1='2'/ATC9UY='2', 异议走参保异议赋值(SAFESIGN='4')+TC90.ATC90W='2'">
            <el-button size="small" type="primary" plain @click="yyCheck">异议校验</el-button>
            <el-button size="small" type="danger" plain @click="yyCommit">异议提交</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="员工异动/补退费管理(公积金)" page="td/c/ae 员工公积金报增申请(15)"
            area="补缴信息页签(tab3)" btn="导出省补缴信息(doExport3)/导出市补缴信息(doExport4)"
            note="539 页签折叠伪影组活键(connect :28/:29 活态·verbatim 亲读): #8 双门(:805/:809 半角!)+16 列 hql 省级硬滤 substr(aaa100,3,2)='99'(:820), #9 反向门(:834)+5 列 hql(:843); 注释行数门死支不搬(零行=仅标题行导出忠实); 文件名 省公积补缴记录.xls/市公积补缴记录.xls(旧无时间戳现状·UTC 候裁在案)">
            <el-button size="small" type="success" plain @click="expSheng">导出省补缴信息</el-button>
            <el-button size="small" type="success" plain @click="expShi">导出市补缴信息</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="员工异动/补退费管理(公积金)" page="td/c/ae 员工公积金报增申请(15)"
            area="补缴信息页签(tab3)" btn="情况说明(doPrint1)/跨年补缴名单(doKnbj)"
            note="#10 无门(:67-79) window.open→M22 报表 68bcefbd 静态复刻(正文人数/合计=TC9U_BP01 聚合·署名 aa03.aaa031·y/m/d 旧=服务器DB时间→新=浏览器本地时点承时基差异申报); #11 无门(:1027) DialogUtil 1200×550→弹窗开窗即查(tc08 aaa000='3' 跨年补缴行·atc900 desc·REQ-72d644ba); onComplete queryTc93 全谱未定义死 quirk 不搬">
            <el-button size="small" type="warning" plain @click="bjsm">情况说明</el-button>
            <el-button size="small" type="primary" plain @click="openKnbj">跨年补缴名单</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="员工异动/补退费管理(公积金)" page="td/c/ae 员工公积金报增申请(15)"
            area="启封名单页签(tab4)" btn="查看启封名单(doQueryTab4)"
            note="三件齐门(:1049 户头/属地/年月)否则全角！「请先选择险金户头和所属地！」; ace10a='1'(启封行)+三参查 TC9U_BP02(grid_4 重绑); selectChild(tab1) 页签跳转载承载形变不搬">
            <el-button size="small" plain @click="openQf">查看启封名单</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="员工异动/补退费管理(公积金)" page="td/c/ae 员工公积金报增申请(15)"
            area="基数申报页签(tab6)" btn="导出基数申报(doExport6)"
            note="单户头门(:853 半角!); 省级(2299 prefix)/市级双分支(module=tdcl_gjjsheng_export 14 列 tc0a+覆写三元 526/公司名尾2/01 :2416·tdcl_gjjshi_export 4 列·模板字节在库); excelTitle 死变量不搬(:859); 空属地旧=SQL 异常不可达/新=0 行(承载差异申报); 文件名 公积金基数申报表.xls">
            <el-button size="small" type="warning" plain @click="expJs">导出基数申报</el-button>
          </wb-dsf-tip>
        </template>
        <template v-if="isSm()">
          <wb-dsf-tip menu="员工异动/补退费管理(市医保)" page="td/c/bm 医保基数调整补差回盘(10, 省工伤 tdcbs 复用)"
            area="基数补差回盘弹窗" btn="校验/提交"
            note="已移植过程 PRC_省医保基数补差回盘校验/提交(按 AAA005 医保个人编号匹配+当月 TC93 校验; 提交重建 TJ0B2 台账, 先物理删旧账忠实)">
            <el-button size="small" type="primary" plain @click="bjCheck">补差校验</el-button>
            <el-button size="small" type="danger" plain @click="bjCommit">补差提交</el-button>
            <el-button size="small" type="success" plain @click="buchaQueRen('2', '1')">补差确认</el-button>
            <el-button size="small" plain @click="buchaQueRen('2', '0')">取消确认</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="员工异动/补退费管理(省医保)" page="td/c/bn 员工省医保报增申请(11):412/523"
            area="省医保缴费工资表" btn="生成"
            note="已移植过程 PRC_省医保工资表(重建 TC9W_BP07, 险金引擎计算五险扣款; 当月已回盘则拒绝)">
            <el-button size="small" type="warning" plain @click="gzb">工资表生成</el-button>
          </wb-dsf-tip>
        </template>
        <template v-if="isGs()">
          <wb-dsf-tip menu="员工异动/补退费管理(省工伤)" page="td/c/bt 省工伤减免回盘(27)"
            area="减免回盘弹窗" btn="校验/提交"
            note="已移植过程 PRC_省工伤减免校验/提交(按 AAA009 编号匹配+TC09 重建; 额度/合计零值拒)">
            <el-button size="small" type="primary" plain @click="gsJmCheck">减免校验</el-button>
            <el-button size="small" type="danger" plain @click="gsJmCommit">减免提交</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="员工异动/补退费管理(省工伤)" page="td/c/bs 省工伤基数调整补差回盘(26)"
            area="基数补差回盘弹窗" btn="校验/提交"
            note="已移植过程 PRC_省工伤基数补差回盘校验/提交(跨年所属期逐月摊分 TJ0B3; 缺月校验仍置'3'忠实; 旧 DELETE TJ0B3 被注释=累积模式)">
            <el-button size="small" type="primary" plain @click="gsBcCheck">补差校验</el-button>
            <el-button size="small" type="danger" plain @click="gsBcCommit">补差提交</el-button>
            <el-button size="small" type="success" plain @click="buchaQueRen('3', '1')">补差确认</el-button>
            <el-button size="small" plain @click="buchaQueRen('3', '0')">取消确认</el-button>
          </wb-dsf-tip>
        </template>
        <span class="kv">{{ isHf()
          ? "对应东软 tdcae 封存/异议回盘弹窗; 公积金回盘文件实样未到位(W0#4), 桶行由「登记回盘结果」手动写入。"
          : isSm()
          ? "对应东软 tdcah 省医保异动报盘回盘(13)/tdcbm 补差(10)/tdcbn 工资表(11); 回盘文件=baopan/huipan 省医保 7 列实样已支持导入。"
          : "对应东软 tdck 成果确认: 校验/提交为已移植过程 PRC_社保异动回盘校验/提交。" }}</span>
      </div>
      <div v-if="bpLog" class="kv">{{ bpLog }}</div>
      <el-table v-if="bpRows.length && isSm() && rp.bucket === 'bj'" :data="bpRows" size="small" border max-height="260">
        <el-table-column prop="id" label="行ID" width="90"/>
        <el-table-column prop="ace100" label="批次" width="90"/>
        <el-table-column prop="aaa005" label="医保个人编号" width="150"/>
        <el-table-column prop="aac003" label="姓名" width="90"/>
        <el-table-column prop="aae003" label="社保年月" width="90"/>
        <el-table-column prop="abp002" label="基数" width="90"/>
        <el-table-column prop="abp004" label="医疗单位缴" width="100"/>
        <el-table-column prop="abp003" label="医疗个人缴" width="100"/>
        <el-table-column prop="abp006" label="工伤单位缴" width="100"/>
        <el-table-column prop="abp007" label="生育单位缴" width="100"/>
        <el-table-column prop="abp008" label="合计" width="90"/>
        <!-- 批7 码表接线: 列注置列外(批1 注释课) -->
        <el-table-column prop="ace10a" label="状态" width="80" :formatter="fmtCol"/>
        <el-table-column prop="ace10b" label="说明" min-width="120"/>
      </el-table>
      <el-table v-if="bpRows.length && isSm() && rp.bucket === 'gz'" :data="bpRows" size="small" border max-height="260">
        <el-table-column prop="id" label="行ID" width="90"/>
        <el-table-column prop="aac003" label="姓名" width="90"/>
        <el-table-column prop="abp001" label="基本工资" width="100"/>
        <el-table-column prop="abp002" label="应发工资" width="100"/>
        <el-table-column prop="abp005" label="医疗(个人)" width="100"/>
        <el-table-column prop="abp007" label="扣款合计" width="100"/>
        <el-table-column prop="abp008" label="实发工资" width="100"/>
      </el-table>
      <el-table v-if="bpRows.length && isHf()" :data="bpRows" size="small" border max-height="260">
        <el-table-column prop="id" label="行ID" width="90"/>
        <el-table-column prop="abp002" label="缴存状态/内容" width="120"/>
        <el-table-column prop="aac003" label="姓名" width="90"/>
        <el-table-column prop="aac002" label="证件/标识" width="170"/>
        <el-table-column prop="aaa001" label="个人编号" width="100"/>
        <el-table-column prop="abp003" label="基数/内容" width="110"/>
        <el-table-column prop="abp004" label="启封判定" width="90"/>
        <el-table-column prop="ace10a" label="校验/提交态" width="100" :formatter="fmtCol"/>
        <el-table-column prop="ace10b" label="说明" min-width="120"/>
      </el-table>
      <el-table v-if="bpRows.length && !isHf()" :data="bpRows" size="small" border max-height="260">
        <el-table-column label="结果" width="80"><template #default="{row}">
          <el-tag size="small" :type="row.aaa90w === '1' ? 'success' : row.aaa90w === '2' ? 'danger' : 'info'">{{ row.aaa90w === '1' ? '参保成功' : row.aaa90w === '2' ? '异议' : '—' }}</el-tag>
        </template></el-table-column>
        <el-table-column prop="aac003" label="姓名" width="90"/>
        <el-table-column prop="aac002" label="身份证号码" width="170"/>
        <el-table-column prop="aaa001" :label="rp.kind === 'medical' ? '申报基数' : '个人编号'" width="100"/>
        <el-table-column prop="abp001" :label="rp.kind === 'medical' ? '校验码串' : '实际参保时间'" width="110"/>
        <el-table-column label="校验" width="80"><template #default="{row}">
          <el-tag size="small" :type="row.ace10a === '3' ? 'success' : row.ace10a === '2' ? 'danger' : 'info'">{{ row.ace10a === '3' ? '符合' : row.ace10a === '2' ? '不符合' : '待校验' }}</el-tag>
        </template></el-table-column>
        <el-table-column prop="ace10b" label="校验说明" min-width="140" show-overflow-tooltip/>
        <el-table-column prop="aae013" label="原因" min-width="120" show-overflow-tooltip/>
        <el-table-column prop="aab004" label="单位" min-width="130" show-overflow-tooltip/>
      </el-table>

      <div class="kv">流程=生成名册并推送(合同推导, 替代生产即 INVALID 的报增名册导入) →
        报增查询 → 成果确认(报增成功=登记实际参保时间+局端个人编号; 报增失败=登记异议) →
        成功校验 → 回盘提交(按 TC9W_BP 更新 TC90: 成功置 aaa203/atc90p='0', 异议转参保异议, 停保置 atc90p='1')。</div>

      <h4 v-if="!isHf()">补缴明细(TC9W_BP05 社保补缴申报) — 参保成功且 缴费截止年月&lt;当月≤工资截止年月 的合同按年算补</h4>
      <div style="margin-bottom:6px" v-if="!isHf()">
        <wb-dsf-tip menu="员工异动/补退费管理(社保)" page="td/c/k 社保异动回盘/补退费"
          area="补缴明细" btn="补缴明细查询" note="已移植过程 PRC_社保补缴明细(重建 TC9W_BP05, 险金引擎逐年分组计算)">
          <el-button size="small" type="primary" @click="loadBj">重建并查询补缴明细</el-button>
        </wb-dsf-tip>
        <span class="kv">对应东软 tdck 补缴明细(PRC_社保补缴明细, 险金引擎逐年分组计算)。</span>
      </div>
      <div v-if="bjLog && !isHf()" class="kv">{{ bjLog }}</div>
      <el-table v-if="bjRows.length && !isHf()" :data="bjRows" size="small" border max-height="260">
        <el-table-column prop="aac003" label="姓名" width="90"/>
        <el-table-column prop="aac002" label="身份证号码" width="170"/>
        <el-table-column prop="abp001" label="户口" width="70"/>
        <el-table-column prop="abp001_1" label="起止年月" width="110"/>
        <el-table-column prop="abp003" label="月数" width="60"/>
        <el-table-column prop="abp004" label="缴费基数" width="90"/>
        <el-table-column prop="abp005" label="单位应补(养老)" width="110"/>
        <el-table-column prop="abp006" label="单位应补(失业)" width="110"/>
        <el-table-column prop="abp007" label="个人应补(养老)" width="110"/>
        <el-table-column prop="abp008" label="个人应补(失业)" width="110"/>
        <el-table-column prop="abp00d" label="合计应补" width="100"/>
      </el-table>

      <el-dialog v-model="dlg.show" title="报增成功(成果确认)" width="380px">
        <el-form label-width="110px" @submit.prevent>
          <el-form-item label="姓名"><span>{{ dlg.name }}</span></el-form-item>
          <el-form-item v-if="!isHf()" label="实际参保时间">
            <el-date-picker v-model="dlg.abp001" type="date" value-format="YYYY-MM-DD" style="width:180px"/>
          </el-form-item>
          <el-form-item label="个人编号">
            <el-input v-model="dlg.aaa001" placeholder="局端分配的个人编号" style="width:180px"/>
          </el-form-item>
          <el-form-item v-if="rp.kind === 'medical'" label="申报基数">
            <el-input v-model="dlg.abp004" placeholder="空=合同基数" style="width:180px"/>
          </el-form-item>
          <el-form-item v-if="isHf()" label="公积金基数">
            <el-input v-model="dlg.abp004" placeholder="空=名册基数" style="width:180px"/>
          </el-form-item>
        </el-form>
        <template #footer>
          <el-button @click="dlg.show = false">取消</el-button>
          <el-button type="primary" @click="saveOk">登记</el-button>
        </template>
      </el-dialog>

      <!-- 单540 #11 跨年补缴名单弹窗(旧 tdcae_dialog_knbj.jsp 承载·grid_1 9 列 label=
           tc08Store.ds.js metaData verbatim·查询条件区 form_1 姓名/公民身份号码两域+
           doReset 清表单清行零重查) -->
      <el-dialog v-model="knbjDlg.show" title="跨年补缴名单" width="1240px">
        <el-form inline @submit.prevent>
          <el-form-item label="姓名"><el-input v-model="knbjDlg.aac003" style="width:140px"/></el-form-item>
          <el-form-item label="公民身份号码"><el-input v-model="knbjDlg.aac002" style="width:190px"/></el-form-item>
          <el-form-item>
            <el-button type="primary" @click="knbjQuery">查询</el-button>
            <el-button @click="knbjReset">重置</el-button>
            <wb-dsf-tip menu="员工异动/补退费管理(公积金)" page="td/c/ae 员工公积金报增申请(15)"
              area="跨年补缴名单弹窗" btn="网格导出(dialog_knbj.jsp:76 toolbar export=&quot;1&quot;)"
              note="单550 C14: 旧=网格框架 CSV 导出钮(toolbar individual export=1·LemisGridExportMgr export.csv·605 勘微定谳); 新=api.exportCsv 同 REQ-72d644ba35b44b8e9c2247778e8d5549 同参 9 列(弹窗 9 列 verbatim·600/541 已签成例形); 空数据门「无可导出数据，请重新设置查询条件后再导出」(rpc.js:770 文案逐字)">
              <el-button type="warning" plain @click="knbjExport">导出</el-button>
            </wb-dsf-tip>
          </el-form-item>
        </el-form>
        <el-table :data="knbjDlg.rows" size="small" border max-height="420">
          <el-table-column prop="aac003" label="姓名" width="90"/>
          <el-table-column prop="aac002" label="公民身份号码" width="130"/>
          <el-table-column prop="aae000" label="补缴年份" width="90"/>
          <el-table-column prop="ksny" label="补缴开始年月" width="100"/>
          <el-table-column prop="jsny" label="补缴结束年月" width="100"/>
          <el-table-column prop="aaa300" label="补缴基数" width="80"/>
          <el-table-column prop="atb931" label="结算单元名称" width="170" show-overflow-tooltip/>
          <el-table-column prop="aaa031" label="险金户头名称" width="170" show-overflow-tooltip/>
          <el-table-column prop="aaa021" label="区划名称" width="170" show-overflow-tooltip/>
        </el-table>
        <template #footer>
          <el-button @click="knbjDlg.show = false">关闭</el-button>
        </template>
      </el-dialog>

      <!-- 单540 #12 查看启封名单弹窗(旧 grid_4 tc9u_bp02 11 列·label=tc9u_bp02Store.ds.js
           metaData verbatim·列序=tdcae_cont.jsp grid_4 verbatim) -->
      <el-dialog v-model="qfDlg.show" title="查看启封名单" width="1120px">
        <el-table :data="qfDlg.rows" size="small" border max-height="420">
          <el-table-column prop="ace10b" label="本地账户状态" width="100"/>
          <el-table-column prop="aaa001" label="保险个人编号" width="100"/>
          <el-table-column prop="aac003" label="姓名" width="80"/>
          <el-table-column prop="aac002" label="身份证号码" width="120"/>
          <el-table-column prop="abp002" label="账户状态" width="80"/>
          <el-table-column prop="abp003" label="个人缴存基数" width="100"/>
          <el-table-column prop="abp004" label="单位缴存比例" width="100"/>
          <el-table-column prop="abp005" label="个人缴存比例" width="100"/>
          <el-table-column prop="aae019" label="经办人" width="80"/>
          <el-table-column prop="aae020" label="经办机构" width="120"/>
          <el-table-column label="经办日期" width="95"><template #default="{row}">{{ row.aae036 }}</template></el-table-column>
        </el-table>
        <template #footer>
          <el-button @click="qfDlg.show = false">关闭</el-button>
        </template>
      </el-dialog>
    </div>`,
    setup() {
      loadUnits(); loadHeads(); loadHzCodes();  // 顶层 onMounted 无实例=永不触发, 放 setup 内直调
      return { rp, rows, heads, units, bpRows, bpLog, dlg, selRows, ckGrid, bjRows, bjLog, fmtCol,
        isMed, isHf, fileInput, pickFile, uploadBp, push, pushLocked,
        loadHeads, loadRoster, openOk, saveOk, confirmNo, nextMonth, pass, loadBp, check,
        commit, loadBj, stTag, fcCheck, fcCommit, yyCheck, yyCommit, bjCheck, bjCommit, buchaQueRen, gzb, isSm, isGs, isMg, gsJmCheck, gsJmCommit, gsBcCheck, gsBcCommit, gyHf, ckClear, ckReset,
        knbjDlg, qfDlg, bjsm, expSheng, expShi, expJs, openKnbj, knbjQuery, knbjReset, knbjExport, openQf,
        confirmBp, gycxMonth };
    },
  };
})();
