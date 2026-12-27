/* 新签导入: 单人录入合同要素 → 批次(tc90_bp) → 员工导入校验 → (无拒绝行才)提交
   生成 AC01/TC90/TC90_LIST/TB91(20/2 待审), 之后转审核台。
   等价旧系统 tdbp 新签弹窗的校验/提交按钮; 端到端参照 e2e_business.py 步 1-2。 */
(() => {
  const { reactive, ref, computed, watch, onMounted } = Vue;
  const { api } = WB;

  const hire = reactive({
    aac002: "", aac003: "", aae00p: "1-派遣",
    aab001: null, atb900: null, atb930: null,
    atc90a: "1-固定期限", atc90c: api.YMD, atc90d: "", atc905: 6800,
    // 单478 考据: aae002 预填空(旧链=Excel 模板手填无预填·预填上月必拦「不能小于为当月」·空=自选贴旧)
    aae002: "", aaa301: null, aaa100: "",
    // 单481 补令②任务⑦: aaa203 勘空(478 裁③同款: "202611" 硬编码=stale 上月伪引导·旧链手填无预填)
    aaa203: "",
    aae005: "", atc90ax: "", atc90b: "", atb90a: null, atb90b: 0,
    // 单455 批A2 +31 域(旧 tdba_cont.jsp 九组可录族·label=代理件 jsp_fields_tdba.md verbatim)
    aac005: "", aac011: "", aac012: "", aac009: "", aac013: "",
    atc902: "", aae013: "", aae00b: "", aae00a: "",
    atc907: "", atc908: "", atc909: "", aab004_1: "",
    atb90c: "", atc90ah: "", atc90aj: "", atc90ak: "", atc90al: "", atc90am: "", atc90an: "",
    atc90zb: "", atc90za: "",
    aaa401: "1-是", aaa402: "", aaa407: "", aaa110: "", aaa120: "",
    // 单478: 参保年月两域+跨年标识(旧链=tc90_impnew 模板列 seq38/41+ds.js :508/:516 契约在册·
    // 校验 proc 派遣+参保必拦·批A2 118 域补齐漏网·界面无从补救=功能锁死)
    aaa603: "", aaa503: "", atc90r: "",
    aaa302: null, aaa303: null, atb90s: "", bbb001: "",
    // 单538 挂账12域新链入口(tc90_impnew 模板列 31/35/36/44/46/47/9/51/52/53/54+tc90_imp 6 在册·
    // 旧 tc90Store_grid.ds.js label verbatim·域无值不拦=校验段 if(rec[x]!=null) 有值才校验):
    // 三险开关 aaa403/404/405+三险基数 aaa304/305/306(旧链校验 proc 拷贝覆盖忠实申报)+参保状态
    // atc90p/pa/w+职业病 aaa605+户口所在地 aab299+发放银行 bbb002(hireBatch INSERT 列/HireRow 本已
    // 在=仅前端缺)
    aaa403: "", aaa404: "", aaa405: "",
    aaa304: null, aaa305: null, aaa306: null,
    atc90p: "", atc90pa: "", atc90w: "",
    aaa605: "", aab299: "", bbb002: "",
    log: "", busy: false,
  });
  const ygCodes = ref([]); const htCodes = ref([]);
  // 批A2 码表 12 类(codes 白名单批A2 段·hireLoadCodes 批量载·azbaLoadFormCodes 同形)
  const hireCodes = reactive({});
  const units = ref([]); const agreementsAll = ref([]); const settleUnits = ref([]);
  const regions = ref([]);
  const agreements = computed(() => hire.aab001
    ? agreementsAll.value.filter(a => a.aab001 === hire.aab001)
    : agreementsAll.value);
  const settleOptions = computed(() => hire.aab001
    ? settleUnits.value.filter(s => s.aab001 === hire.aab001)
    : settleUnits.value);

  // 三向联动: 单位变化 → 两下拉过滤+失配清空+唯一自动选中(批A2: 自动选中支同走
  // onSettleChange=带出回显同权——旧 doSelectTb93 选中即回填, 不分手选/自动)
  watch(() => hire.aab001, () => {
    const ss = settleOptions.value;
    if (!hire.atb930 || !ss.some(s => s.atb930 === hire.atb930)) {
      hire.atb930 = ss.length === 1 ? ss[0].atb930 : null;
      onSettleChange(hire.atb930);
    }
    const ags = agreements.value;
    if (!hire.atb900 || !ags.some(a => a.atb900 === hire.atb900)) {
      hire.atb900 = ags.length === 1 ? ags[0].atb900 : null;
    }
  });
  // 选协议 → 单位反填(watch 保留合法协议, 过滤结算单元)
  function onAgreementChange(v) {
    const a = agreementsAll.value.find(x => x.atb900 === v);
    if (a && hire.aab001 !== a.aab001) hire.aab001 = a.aab001;
  }
  // 选结算单元 → 协议+单位反填+带出域回显(批A2: 旧 doSelectTb93 tdba_cont.js :1803-1936
  // v_ab01_tb90_tb93Store 带出 13 域→新 /settle-units 15 列·12 readonly 回显(结算单元信息组)·
  // aae008 邮编数据源缺口不回显=申报)
  const settleInfo = reactive({});
  function onSettleChange(v) {
    const s = settleUnits.value.find(x => x.atb930 === v);
    if (s) {
      if (s.atb900 && hire.atb900 !== s.atb900) hire.atb900 = s.atb900;
      if (hire.aab001 !== s.aab001) hire.aab001 = s.aab001;
      ["atb931", "atb904", "atb905", "atb906", "atb907", "atb934", "atb935",
        "atb90ad", "atb90y", "atb90aa", "atb90ae", "aab00a"].forEach(k => {
        settleInfo[k] = s[k] == null ? "" : String(s[k]);
      });
    } else {
      Object.keys(settleInfo).forEach(k => { settleInfo[k] = ""; });
    }
  }
  // 单481: 结算单元带出 7 码值域显示层译码(readonly 域 :value 单向绑定·settleInfo 原始值
  // 零改动——run() atb90y 逻辑腿依赖原始值)——multi 形劈译: 旧 ComboBox separator 默认","
  // (unieap ComboBox.js:43/:462·tdba_cont.jsp :106 atb935 displayStyle:"multi" 未覆写
  // separator·PG 值形实拍 '1,2' 行)逐码译再","连接·空不译·未命中裸码兜底
  function fmtSettle(k, v) {
    const s = String(v ?? "");
    if (!s) return "";
    const m = WB.codeFmt[k];
    if (!m) return s;
    return s.split(",").map(c => (m[c] !== undefined ? m[c] : c)).join(",");
  }
  // 单481 补令③: 养老/医保缴费基数默认=合同工资·锁死(用户直令形态裁·两域落库语义同为
  // 「合同工资 ATC905 夹 AA98 上下限」·旧 :1355-1357 扩散同构——旧页可编辑但手填值被 proc
  // 弃用, 新页 disabled 锁定+watch 跟随=自动核定视觉语·越界时批次明细显示服务端夹算终值
  // =以回写为准如实注)——AAA303 公积金基数=手填真起效(落库语义手填夹上下限)维持可编辑·
  // 两族语义差显名勿混
  watch(() => hire.atc905, v => {
    const n = (v == null || v === "") ? null : Number(v);
    hire.aaa301 = n; hire.aaa302 = n;
  }, { immediate: true });
  // 单481 补令①: 参保年月默认=参保开关联动(用户直令增强项·非复刻——旧链=模板手填无默认
  // 478 考据)——aaa402=是(「1-是」前缀·atb90y 同恒形)→aaa603 若空预填当月; 否(「0-否」
  // 前缀·aa10 实拍 AAA402/407=0-否/1-是 2026-12-21)→清空; aaa407 同构 aaa503。
  // 「若空则预填」=手选值不被踩·表单初始开关空=两月域维持空(faithful·校验 NULL 不触·
  // 旧链全手填)·clearable 清空开关=第三态不动月域
  const curYm = () => { const d = new Date();
    return String(d.getFullYear()) + String(d.getMonth() + 1).padStart(2, "0"); };
  watch(() => hire.aaa402, v => {
    const s = String(v || "");
    if (s.indexOf("1") === 0) { if (!hire.aaa603) hire.aaa603 = curYm(); }
    else if (s.indexOf("0") === 0) hire.aaa603 = "";
  });
  watch(() => hire.aaa407, v => {
    const s = String(v || "");
    if (s.indexOf("1") === 0) { if (!hire.aaa503) hire.aaa503 = curYm(); }
    else if (s.indexOf("0") === 0) hire.aaa503 = "";
  });
  // 单482 补令①: ②d 退休三方折叠——显示恒形=「1-」前缀(旧 doChangeAtc90ah atc90ah=="1"
  // 同义·值形「1-是」全串前缀兼容旧纯码「1」)·否/清空→五域清空(旧 else 分支五 setValue(null)
  // 复刻·payload ||null 归 null 已有)·初始空=retireShow false 隐藏(faithful)
  const retireShow = computed(() => String(hire.atc90ah || "").indexOf("1") === 0);
  // 单482 补令②: 外层整组收起形(默认收起·v-show 非 v-if=往返保值·payload 六键 null 零涉)
  const retireOpen = ref(false);
  watch(() => hire.atc90ah, v => {
    if (String(v || "").indexOf("1") !== 0) {
      hire.atc90aj = ""; hire.atc90ak = ""; hire.atc90al = "";
      hire.atc90am = ""; hire.atc90an = null;
    }
  });
  const baseErr = ref(""); const batchRows = ref([]); const batchTable = ref("");

  async function loadBase() {
    baseErr.value = "";
    try {
      units.value = (await api.wb("/units")) || [];
      settleUnits.value = (await api.wb("/settle-units")) || [];
      if (!units.value.length) baseErr.value = "单位清单为空(接口通但无数据)";
    } catch (e) { baseErr.value = "基础数据加载失败: " + e.message; }
  }

  async function hireOnMount() {
    await loadBase();
    ygCodes.value = await api.codes("AAE00P");
    htCodes.value = await api.codes("ATC90A");
    // 单468 L50-216: 批次明细网格 atc90a 渲染层翻译——本页提交写全串 '1-固定期限'(:11 默认)、
    // Excel 批次行纯码, 双形态前缀兼容: WB.fmtCell 纯码查表/全串按 '-' 前缀取码译名
    const t90a = {};
    for (const it of htCodes.value) { const i = it.indexOf("-"); if (i > 0) t90a[it.slice(0, i)] = it.slice(i + 1); }
    WB.codeFmt.atc90a = t90a;
    // 批A2: 12 类批量载(白名单批A2 段·AAA401/402/407 开关是/否+域类码表)
    const CATS = ["AAC005", "AAC011", "AAC012", "AAC009", "AAC013", "ATC907", "ATC909",
      "ATB90C", "ATC90AH", "ATC90AJ", "ATC90AM", "ATC90ZB", "ATC90ZA",
      "AAA401", "AAA402", "AAA407", "AAE00A", "ATB90S", "ATC90R",
      // 单481: 结算单元带出 7 码值域(白名单: 单481 段新扩 ATB934/ATB935/ATB90AD 3 类+
      // 单299 池② ATB904/ATB90Y/ATB90AA+单468 批6 ATB90AE 4 类已在册)
      "ATB904", "ATB934", "ATB935", "ATB90AD", "ATB90Y", "ATB90AA", "ATB90AE",
      // 单538: 挂账12域码表 8 类(三险开关 AAA403/404/405+参保状态 ATC90P/PA/W+职业病 AAA605+
      // 发放银行 BBB002·aa10 实拍 2/2/2/5/5/5/2/714 行在案·aab299=ID-名称文本无码表)
      "AAA403", "AAA404", "AAA405", "ATC90P", "ATC90PA", "ATC90W", "AAA605", "BBB002"];
    await Promise.all(CATS.map(async c => { try { hireCodes[c] = await api.codes(c); } catch (e) { hireCodes[c] = []; } }));
    // 单481: 结算单元带出 7 码值域显示层翻译注册(旧 tdba_cont.jsp :58/:100/:106/:112/:120/
    // :126/:132 meta codelist 绑定=旧渲染器译码·批A2 复刻漏翻译层=裸码直显)——WB.codeFmt
    // 注册形(:92-94 atc90a 同形·change.js:142/audit.js:112 先例)·键=小写字段码
    for (const c of ["ATB904", "ATB934", "ATB935", "ATB90AD", "ATB90Y", "ATB90AA", "ATB90AE"]) {
      const m = {};
      for (const it of (hireCodes[c] || [])) { const i = it.indexOf("-"); if (i > 0) m[it.slice(0, i)] = it.slice(i + 1); }
      WB.codeFmt[c.toLowerCase()] = m;
    }
    agreementsAll.value = (await api.wb("/agreements").catch(() => [])) || [];
    regions.value = (await api.wb("/regions").catch(() => [])) || [];
    if (regions.value.length && !hire.aaa100) hire.aaa100 = regions.value[0].code;
    if (baseErr.value) setTimeout(() => { if (baseErr.value || !units.value.length) loadBase(); }, 2000);
  }

  async function run() {
    if (!hire.aac002 || !hire.aac003) { ElementPlus.ElMessage.warning("身份证/姓名必填"); return; }
    if (!hire.atb900 || !hire.atb930 || !hire.aab001) {
      ElementPlus.ElMessage.warning("单位 / 派遣协议 / 结算单元都要选"); return;
    }
    if (!hire.aae005 || !hire.atc90ax || !hire.atb90a) {
      ElementPlus.ElMessage.warning("联系电话 / 身份证有效期 / 单位服务费月标准必填(校验硬性要求)"); return;
    }
    hire.busy = true; hire.log = ""; batchRows.value = []; batchTable.value = "";
    // 旧 doSave 确认门(tdba_cont.js :880-887 atb90y='1' 且 bbb001 空→MessageBox.confirm
    // message:'代发工资尚未录入银行账号,是否继续保存?' verbatim 半角逗号问号; recuir=:861-862
    // if(value){save}else{return}=取消即中止不落 save)——批A2 曾申报软门提示不阻断, 指导方
    // 479 五.5 改令复刻 confirm 形(文案 verbatim·确认续存/取消中止)
    if (String(settleInfo.atb90y || "").indexOf("1") === 0 && !hire.bbb001) {
      try {
        await ElementPlus.ElMessageBox.confirm("代发工资尚未录入银行账号,是否继续保存?", "提示信息",
          { type: "warning" });
      } catch (e) { hire.busy = false; return; } // 取消=中止(旧 recuir(false) return·不落 save)
    }
    try {
      const unit = units.value.find(u => u.aab001 === hire.aab001);
      const { ace100: ace } = await api.wb("/hire-batch", {
        aac002: hire.aac002, aac003: hire.aac003, aae00p: hire.aae00p,
        atb930: hire.atb930, atb900: hire.atb900, aab001: hire.aab001,
        atc90a: hire.atc90a, atc90c: hire.atc90c, atc90d: hire.atc90d || null,
        atc905: String(hire.atc905 ?? ""), aae002: hire.aae002 || "", aaa401: hire.aaa401 || "1-是", aaa100: hire.aaa100,
        aaa203: hire.aaa203 || null,   // 单481 补令②任务⑦: 勘空贯通(空串→null=aac005 族同形·probe 实拍 ""→null)
        aaa301: hire.aaa301 == null ? null : String(hire.aaa301),
        aae005: hire.aae005, atc90ax: hire.atc90ax,
        atc90b: hire.atc90b || hire.atc90c,
        atb90a: String(hire.atb90a ?? ""), atb90b: String(hire.atb90b ?? "0"),
        aab004: unit ? unit.aab004 : "单位名",
        // 批A2 +30 域(null=后端旧默认兜底/服务端校验兜底)
        aac005: hire.aac005 || null, aac011: hire.aac011 || null,
        aac012: hire.aac012 || null, aac009: hire.aac009 || null, aac013: hire.aac013 || null,
        atc902: hire.atc902 || null, aae013: hire.aae013 || null,
        aae00b: hire.aae00b || null, aae00a: hire.aae00a || null,
        atc907: hire.atc907 || null, atc908: hire.atc908 || null, atc909: hire.atc909 || null,
        aab004_1: hire.aab004_1 || null,
        atb90c: hire.atb90c || null, atc90ah: hire.atc90ah || null,
        atc90aj: hire.atc90aj || null, atc90ak: hire.atc90ak || null,
        atc90al: hire.atc90al || null, atc90am: hire.atc90am || null, atc90an: hire.atc90an || null,
        atc90zb: hire.atc90zb || null, atc90za: hire.atc90za || null,
        aaa402: hire.aaa402 || null, aaa407: hire.aaa407 || null,
        // 单478: 参保年月两域+跨年标识 payload 贯通(空串→null=与 aac005 族同形)
        aaa603: hire.aaa603 || null, aaa503: hire.aaa503 || null, atc90r: hire.atc90r || null,
        aaa110: hire.aaa110 || null, aaa120: hire.aaa120 || null,
        aaa302: hire.aaa302 == null ? null : String(hire.aaa302),
        aaa303: hire.aaa303 == null ? null : String(hire.aaa303),
        atb90s: hire.atb90s || null, bbb001: hire.bbb001 || null,
        // 单538 挂账12域 payload 贯通(空串→null=aac005 族同形·域无值不拦=校验段 if(rec[x]!=null)):
        // 基数三域 tc90_bp 列型 varchar(实拍·非 : :numeric)·aab299 值形贴旧「ID-名称」(校验段旧源
        // :303 INSTR 取 '-' 前查 region·移植版校验无此段=缺口申报·提交段 ac01 硬编码默认弃用=旧源
        // :1376 同形忠实)
        aaa403: hire.aaa403 || null, aaa404: hire.aaa404 || null, aaa405: hire.aaa405 || null,
        aaa304: hire.aaa304 == null ? null : String(hire.aaa304),
        aaa305: hire.aaa305 == null ? null : String(hire.aaa305),
        aaa306: hire.aaa306 == null ? null : String(hire.aaa306),
        atc90p: hire.atc90p || null, atc90pa: hire.atc90pa || null, atc90w: hire.atc90w || null,
        aaa605: hire.aaa605 || null, aab299: hire.aab299 || null, bbb002: hire.bbb002 || null,
        aae011: api.store.oper.aae011 });
      hire.log = "批次 " + ace + "\n";
      let rejected = false;
      try {
        await api.proc("PKG_派遣批量导入.PRC_员工导入校验",
          { ace100: String(ace), aae011: api.store.oper.aae011 });
        hire.log += "校验: 通过\n";
      } catch (e) { hire.log += "校验: " + e.message + "\n"; }
      const b = await api.wb("/batch/" + ace);
      batchRows.value = b.rows || []; batchTable.value = b.table || "";
      rejected = batchRows.value.some(r => r.ace10a === "2");
      if (rejected) {
        hire.log += "存在拒绝行(见下表原因), 不提交。修正后重新导入。\n";
      } else if (!batchRows.value.some(r => r.ace10a === "3")) {
        // 旧弹窗 checkIsHave 门(tdba_dialog_import.js:57 doCommit, TC90_BP): 服务端实数
        // 符合行(ace10a='3')为 0 → "无可提交数据!" 且不调过程; 过程侧空选集静默空转, 门=忠实补齐。
        hire.log += "无可提交数据!(旧弹窗 checkIsHave 门) 不提交。\n";
      } else {
        await api.proc("PKG_派遣批量导入.PRC_员工导入提交",
          { ace100: String(ace), aae011: api.store.oper.aae011 });
        hire.log += "提交完成 → AC01/TC90 已生成, 转审核台(新签审核台页签)\n";
      }
    } catch (e) { hire.log += "错误: " + e.message + "\n"; }
    hire.busy = false;
  }

  // 批A2 缺键 2 随批(裁③认·旧提交区按键 label verbatim tdba_cont.jsp :1124/:1126):
  // 黑名单=jsid_cancle→doCancle(tdba_cont.js :582-601) 弹 tdba_dialog_aa91List.jsp
  //   标题「黑名单查询」800×500·12 列(label=aa91Store.ds.js verbatim)·门 aac002
  // 历史合同信息=jsid_history→doHistory(tdba_cont.js :603-622) 弹 tdba_dialog_tc90List.jsp
  //   标题「合同历史查询」800×500·31 列(label=tc90_listStore.ds.js verbatim)·门 aac001
  //   (新面人工键=aac002→/contracts-history 服务端经 ac01 解析; 未登记→同门文案·差异申报)
  // 两门文案 verbatim「请先选择个人基本信息!」半角叹号(doCancle :598/doHistory :620 showMsg 实文)
  const PERSON_GATE = "请先选择个人基本信息!";
  const blRows = ref([]); const blVisible = ref(false);
  const hisRows = ref([]); const hisVisible = ref(false);
  async function showBlacklist() {
    if (!hire.aac002) { ElementPlus.ElMessage.warning(PERSON_GATE); return; }
    try { blRows.value = (await api.wb("/blacklist?aac002=" + encodeURIComponent(hire.aac002))) || []; }
    catch (e) { blRows.value = []; ElementPlus.ElMessage.error("查询失败: " + e.message); }
    blVisible.value = true;
  }
  async function showHistory() {
    if (!hire.aac002) { ElementPlus.ElMessage.warning(PERSON_GATE); return; }
    try {
      const r = await api.wb("/contracts-history?aac002=" + encodeURIComponent(hire.aac002));
      if (!r || r.aac001 == null) { ElementPlus.ElMessage.warning(PERSON_GATE); return; }
      hisRows.value = r.rows || [];
    } catch (e) { hisRows.value = []; ElementPlus.ElMessage.error("查询失败: " + e.message); }
    hisVisible.value = true;
  }

  WB.pages.hire = {
    template: `
    <div class="page">
      <h4>① 单位 / 协议 / 结算单元</h4>
      <div v-if="baseErr" class="bad">{{ baseErr }}
        <el-button size="small" type="warning" plain @click="loadBase">重试</el-button></div>
      <el-form inline label-width="120px">
        <el-form-item required label="单位">
          <el-select v-model="hire.aab001" filterable placeholder="选单位" style="width:300px">
            <el-option v-for="u in units" :key="u.aab001" :value="u.aab001"
                       :label="u.aab001 + ' ' + u.aab004"/>
          </el-select>
        </el-form-item>
        <el-form-item required><template #label><span title="ATB900">派遣协议</span></template>
          <el-select v-model="hire.atb900" filterable placeholder="选协议" style="width:320px"
                     @change="onAgreementChange">
            <el-option v-for="a in agreements" :key="a.atb900" :value="a.atb900"
                       :label="a.atb900 + ' · ' + (a.aab004 || '')"/>
          </el-select>
        </el-form-item>
        <el-form-item required><template #label><span title="ATB930">结算单元</span></template>
          <el-select v-model="hire.atb930" filterable placeholder="选结算单元" style="width:300px"
                     @change="onSettleChange">
            <el-option v-for="s in settleOptions" :key="s.atb930" :value="s.atb930"
                       :label="s.atb930 + ' ' + s.atb931"/>
          </el-select>
        </el-form-item>
      </el-form>
      <h4>② 合同要素</h4>
      <el-form label-width="130px" size="default" @submit.prevent>
        <el-row :gutter="8">
          <el-col :span="8"><el-form-item required><template #label><span title="AAC002">身份证</span></template><el-input v-model="hire.aac002" maxlength="18" placeholder="18 位"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item required><template #label><span title="AAC003">姓名</span></template><el-input v-model="hire.aac003" maxlength="60"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item label="用工性质">
            <el-select v-model="hire.aae00p" style="width:100%">
              <el-option v-for="c in ygCodes" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
          <el-col :span="8"><el-form-item label="合同类别">
            <el-select v-model="hire.atc90a" style="width:100%">
              <el-option v-for="c in htCodes" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
          <el-col :span="8"><el-form-item label="合同开始">
            <el-date-picker v-model="hire.atc90c" type="date" value-format="YYYY-MM-DD"
                            placeholder="2026-11-01" style="width:100%"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item required label="合同终止">
            <el-date-picker v-model="hire.atc90d" type="date" value-format="YYYY-MM-DD"
                            placeholder="2028-11-01" style="width:100%"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item label="合同工资">
            <el-input-number v-model="hire.atc905" :min="0" :precision="2" :controls="false"
                             placeholder="6800" style="width:100%"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item required label="联系电话"><el-input v-model="hire.aae005" maxlength="15" placeholder="13000000000"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item required label="身份证有效期">
            <el-date-picker v-model="hire.atc90ax" type="date" value-format="YYYY-MM-DD"
                            placeholder="2035-12-31" style="width:100%"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item label="协议首签日期">
            <el-date-picker v-model="hire.atc90b" type="date" value-format="YYYY-MM-DD"
                            placeholder="默认=合同开始" style="width:100%"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item required label="单位服务费/月">
            <el-input-number v-model="hire.atb90a" :min="0" :precision="2" :controls="false"
                             placeholder="150" style="width:100%"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item label="个人服务费/月">
            <el-input-number v-model="hire.atb90b" :min="0" :precision="2" :controls="false"
                             placeholder="0" style="width:100%"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item label="费用开始年月">
            <el-date-picker v-model="hire.aae002" type="month" value-format="YYYYMM"
                            placeholder="202611" style="width:100%"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="ATC907">工时制度</span></template>
            <el-select v-model="hire.atc907" clearable style="width:100%">
              <el-option v-for="c in (hireCodes.ATC907||[])" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="ATC908">岗位</span></template><el-input v-model="hire.atc908" maxlength="100"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="AAB004_1">部门</span></template><el-input v-model="hire.aab004_1" maxlength="100" placeholder="旧面 qs 挂接已注释=裸输入(tdba_cont.jsp :440/443)"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="ATC909">用工方式</span></template>
            <el-select v-model="hire.atc909" clearable style="width:100%">
              <el-option v-for="c in (hireCodes.ATC909||[])" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="ATB90C">是否个人社保单位承担</span></template>
            <el-select v-model="hire.atb90c" clearable style="width:100%">
              <el-option v-for="c in (hireCodes.ATB90C||[])" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
        </el-row>
        <h4>②b 员工基本信息(批A2 补域·旧 tdba 员工基本组可录族)</h4>
        <el-row :gutter="8">
          <el-col :span="8"><el-form-item><template #label><span title="AAC005">民族</span></template>
            <el-select v-model="hire.aac005" clearable filterable style="width:100%">
              <el-option v-for="c in (hireCodes.AAC005||[])" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="AAC009">户口性质</span></template>
            <el-select v-model="hire.aac009" clearable filterable style="width:100%">
              <el-option v-for="c in (hireCodes.AAC009||[])" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="AAC011">文化程度</span></template>
            <el-select v-model="hire.aac011" clearable filterable style="width:100%">
              <el-option v-for="c in (hireCodes.AAC011||[])" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="AAC012">个人身份</span></template>
            <el-select v-model="hire.aac012" clearable filterable style="width:100%">
              <el-option v-for="c in (hireCodes.AAC012||[])" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="AAC013">招工性质</span></template>
            <el-select v-model="hire.aac013" clearable filterable style="width:100%">
              <el-option v-for="c in (hireCodes.AAC013||[])" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="AAE00B">员工号</span></template><el-input v-model="hire.aae00b" maxlength="20" placeholder="旧面必录(store nullable=false)"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="AAE00A">职工号</span></template><el-input v-model="hire.aae00a" maxlength="20"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="ATC902">联系地址</span></template><el-input v-model="hire.atc902" maxlength="200"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="AAE013">备注</span></template><el-input v-model="hire.aae013" maxlength="300"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="AAB299">户口所在地编码</span></template>
            <!-- 单538: 旧 tc90_imp 模板列 6 在册·label=tc90Store_grid.ds.js verbatim·值形贴旧
                 「ID-名称」(旧校验 :303 INSTR 取'-'前查 region·移植版校验无此段=缺口申报·
                 提交段 ac01 硬编码 '220000000000' 弃用 bp 值=旧源 :1376 同形忠实) -->
            <el-input v-model="hire.aab299" maxlength="60" placeholder="220000000000-吉林省(选填)"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="AAA605">是否存在职业病危害</span></template>
            <!-- 单538: 旧 tc90_impnew 模板列 9 在册·label=ds.js verbatim·域无值不拦 -->
            <el-select v-model="hire.aaa605" clearable style="width:100%">
              <el-option v-for="c in (hireCodes.AAA605||[])" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
        </el-row>
        <h4>②c 险金参保(单482 按险种四簇重排·簇内序=开关→属地→参保年月→缴费基数·养老三域自②归组·旧 tdba 险金组可录族·40+ onChange 计算族=服务端改铸维持不搬)</h4>
        <!-- 养老簇: 单482 自② 归组 AAA100/AAA203/AAA301(481 锁形/联动注释原样随迁) -->
        <el-row :gutter="8">
          <el-col :span="8"><el-form-item><template #label><span title="AAA401">是否参加养老保险</span></template>
            <el-select v-model="hire.aaa401" style="width:100%">
              <el-option v-for="c in (hireCodes.AAA401||[])" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="AAA100">社保参保属地</span></template>
            <!-- 单482: label 勘正=旧 tdba 险金组「社保参保属地」verbatim(11 树 aaa101 同名)·v-model/regions 选项源零动 -->
            <el-select v-model="hire.aaa100" filterable style="width:100%">
              <el-option v-for="r in regions" :key="r.code" :value="r.code"
                         :label="r.code + '-' + r.name"/>
            </el-select></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="AAA203">社保参保年月</span></template>
            <!-- 单481 补令②任务⑦: label 勘正=旧 tc90_bpStore.ds.js :503 verbatim「社保参保年月」
                 ·placeholder 勘消歧(硬编码"202611"=stale 上月伪引导·校验腿=仅格式校验无必拦 Tdbp :417) -->
            <el-date-picker v-model="hire.aaa203" type="month" value-format="YYYYMM"
                            placeholder="选填 YYYYMM" style="width:100%"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="AAA301">养老基数</span></template>
            <!-- 单481 补令③: 锁定跟随合同工资(watch atc905·落库=合同工资夹上下限·disabled=自动核定视觉语) -->
            <el-input-number v-model="hire.aaa301" :min="0" :precision="2" :controls="false"
                             disabled placeholder="按合同工资自动核定" style="width:100%"/></el-form-item></el-col>
        </el-row>
        <!-- 医保簇 -->
        <el-row :gutter="8">
          <el-col :span="8"><el-form-item><template #label><span title="AAA402">是否参加医疗保险</span></template>
            <el-select v-model="hire.aaa402" clearable style="width:100%">
              <el-option v-for="c in (hireCodes.AAA402||[])" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
          <el-col :span="8"><el-form-item required><template #label><span title="AAA110">医保参保属地</span></template>
            <el-select v-model="hire.aaa110" clearable filterable style="width:100%">
              <el-option v-for="r in regions" :key="r.code" :value="r.code" :label="r.code + '-' + r.name"/>
            </el-select></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="AAA603">医保参保年月</span></template>
            <!-- 单481 补令①: 开关联动预填(watch aaa402=是预填当月若空·否清空·手选不踩)·placeholder 勘消歧 -->
            <el-date-picker v-model="hire.aaa603" type="month" value-format="YYYYMM"
                            placeholder="开关选是自动预填可改" style="width:100%"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="AAA302">医保缴费基数</span></template>
            <!-- 单481 补令③: 锁定跟随合同工资(watch atc905·AAA303 公积金=手填真起效维持可编辑勿混) -->
            <el-input-number v-model="hire.aaa302" :min="0" :precision="2" :controls="false"
                             disabled placeholder="按合同工资自动核定" style="width:100%"/></el-form-item></el-col>
        </el-row>
        <!-- 公积金簇 -->
        <el-row :gutter="8">
          <el-col :span="8"><el-form-item><template #label><span title="AAA407">是否缴纳公积金</span></template>
            <el-select v-model="hire.aaa407" clearable style="width:100%">
              <el-option v-for="c in (hireCodes.AAA407||[])" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
          <el-col :span="8"><el-form-item required><template #label><span title="AAA120">公积金参保属地</span></template>
            <el-select v-model="hire.aaa120" clearable filterable style="width:100%">
              <el-option v-for="r in regions" :key="r.code" :value="r.code" :label="r.code + '-' + r.name"/>
            </el-select></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="AAA503">公积金参保年月</span></template>
            <!-- 单481 补令①: 开关联动预填(watch aaa407 同构)·placeholder 勘消歧 -->
            <el-date-picker v-model="hire.aaa503" type="month" value-format="YYYYMM"
                            placeholder="开关选是自动预填可改" style="width:100%"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item required><template #label><span title="AAA303">公积金缴费基数</span></template>
            <el-input-number v-model="hire.aaa303" :min="0" :precision="2" :controls="false" style="width:100%"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item required><template #label><span title="ATB90S">默认公积金比例(%)</span></template>
            <el-select v-model="hire.atb90s" clearable style="width:100%">
              <el-option v-for="c in (hireCodes.ATB90S||[])" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
        </el-row>
        <!-- 单538 三险扩面行组(tc90_impnew 模板列序语义: 开关族 31/35/36→基数族 44/46/47→状态族
             52/53/54·label=tc90Store_grid.ds.js verbatim·域无值不拦)·基数三域录入值贴旧模板可录形,
             校验链拷贝覆盖=忠实申报(旧源校验 proc :1213-1215 AAA304=REC.AAA301/AAA305=REC.AAA302/
             AAA306=REC.AAA302·移植版 :558-559 同形复刻·提交段 :752 同形) -->
        <el-row :gutter="8">
          <el-col :span="8"><el-form-item><template #label><span title="AAA403">是否参加失业保险</span></template>
            <el-select v-model="hire.aaa403" clearable style="width:100%">
              <el-option v-for="c in (hireCodes.AAA403||[])" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="AAA404">是否参加工伤保险</span></template>
            <el-select v-model="hire.aaa404" clearable style="width:100%">
              <el-option v-for="c in (hireCodes.AAA404||[])" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="AAA405">是否参加生育保险</span></template>
            <el-select v-model="hire.aaa405" clearable style="width:100%">
              <el-option v-for="c in (hireCodes.AAA405||[])" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
        </el-row>
        <el-row :gutter="8">
          <el-col :span="8"><el-form-item><template #label><span title="AAA304">失业缴费基数</span></template>
            <el-input-number v-model="hire.aaa304" :min="0" :precision="2" :controls="false"
                             placeholder="校验按养老基数自动拷贝" style="width:100%"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="AAA305">工伤缴费基数</span></template>
            <el-input-number v-model="hire.aaa305" :min="0" :precision="2" :controls="false"
                             placeholder="校验按医保基数自动拷贝" style="width:100%"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="AAA306">生育缴费基数</span></template>
            <el-input-number v-model="hire.aaa306" :min="0" :precision="2" :controls="false"
                             placeholder="校验按医保基数自动拷贝" style="width:100%"/></el-form-item></el-col>
        </el-row>
        <el-row :gutter="8">
          <el-col :span="8"><el-form-item><template #label><span title="ATC90P">社保状态</span></template>
            <el-select v-model="hire.atc90p" clearable style="width:100%">
              <el-option v-for="c in (hireCodes.ATC90P||[])" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="ATC90PA">医保状态</span></template>
            <el-select v-model="hire.atc90pa" clearable style="width:100%">
              <el-option v-for="c in (hireCodes.ATC90PA||[])" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="ATC90W">公积金状态</span></template>
            <el-select v-model="hire.atc90w" clearable style="width:100%">
              <el-option v-for="c in (hireCodes.ATC90W||[])" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
        </el-row>
        <!-- 组尾通用(单482 勘微申报: atc90za 单文称「隐载无框」与现文有框偏差·批A2 三层现态维持零动·回执显名候裁) -->
        <el-row :gutter="8">
          <el-col :span="8"><el-form-item><template #label><span title="ATC90R">跨年缴费基数标识</span></template>
            <el-select v-model="hire.atc90r" clearable style="width:100%">
              <el-option v-for="c in (hireCodes.ATC90R||[])" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="ATC90ZB">是否参加工会</span></template>
            <el-select v-model="hire.atc90zb" clearable style="width:100%">
              <el-option v-for="c in (hireCodes.ATC90ZB||[])" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="ATC90ZA">工会会费扣除</span></template>
            <el-select v-model="hire.atc90za" clearable style="width:100%">
              <el-option v-for="c in (hireCodes.ATC90ZA||[])" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
        </el-row>
        <!-- 单482 补令②: ②d 整组默认收起(最小空间形)——原 h4「②d 退休三方协议(批A2 补域·
             atc90ak 旧面按 AA99 退休年龄 JS 自动算=新面人工录入·差异申报)」撤下转本注释
             ·原位一行矮控件·外层 v-show 非 v-if=收起展开往返保值·自动算候裁维持开零涉 -->
        <el-row :gutter="8">
          <el-col :span="8">
            <el-button size="small" plain @click="retireOpen = !retireOpen">{{ retireOpen ? "▾ 退休三方协议" : "▸ 退休三方协议" }}</el-button>
          </el-col>
        </el-row>
        <el-row :gutter="8" v-show="retireOpen">
          <el-col :span="8"><el-form-item><template #label><span title="ATC90AH">是否签订退休三方协议</span></template>
            <el-select v-model="hire.atc90ah" clearable style="width:100%">
              <el-option v-for="c in (hireCodes.ATC90AH||[])" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
        </el-row>
        <!-- 单482 补令①: 五框内层折叠=复刻旧 doChangeAtc90ah(tdba_cont.js :2337-2378 亲读:
             =1 显示 fls_3/否则 display:none+五域 setValue(null))·「1-」前缀恒形=481 联动同形
             ·AA99 自动算+必录动态不搬(候裁)·初始空=隐藏(faithful) -->
        <el-row :gutter="8" v-show="retireOpen && retireShow">
          <el-col :span="8"><el-form-item><template #label><span title="ATC90AJ">退休三方协议类别</span></template>
            <el-select v-model="hire.atc90aj" clearable style="width:100%">
              <el-option v-for="c in (hireCodes.ATC90AJ||[])" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="ATC90AK">退休时间</span></template>
            <el-date-picker v-model="hire.atc90ak" type="date" value-format="YYYY-MM-DD" style="width:100%"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="ATC90AL">签订退休三方协议日期</span></template>
            <el-date-picker v-model="hire.atc90al" type="date" value-format="YYYY-MM-DD" style="width:100%"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="ATC90AM">是否收管理费</span></template>
            <el-select v-model="hire.atc90am" clearable style="width:100%">
              <el-option v-for="c in (hireCodes.ATC90AM||[])" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="ATC90AN">代办退休服务费</span></template>
            <el-input-number v-model="hire.atc90an" :min="0" :precision="2" :controls="false" style="width:100%"/></el-form-item></el-col>
        </el-row>
        <h4>②e 工资帐号(批A2 补域·单538: bbb002 发放银行补建域——批A2「不在 118 清单不建域」注作废,
          tc90_impnew 模板列 51+旧 import2.jsp :84 codelist bbb002 在册·HireRow/INSERT 列本已·提交段
          codeItem 校验兜 '02000' 链上已在)</h4>
        <el-row :gutter="8">
          <el-col :span="8"><el-form-item><template #label><span title="BBB001">工资帐号</span></template><el-input v-model="hire.bbb001" maxlength="100"/></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="BBB002">发放银行</span></template>
            <el-select v-model="hire.bbb002" clearable filterable style="width:100%">
              <el-option v-for="c in (hireCodes.BBB002||[])" :key="c" :value="c" :label="c"/>
            </el-select></el-form-item></el-col>
        </el-row>
        <h4>②f 结算单元带出回显(readonly·旧 doSelectTb93 tdba_cont.js :1803-1936 带出 13 域·aae008 邮编数据源缺口不回显=申报)</h4>
        <el-row :gutter="8">
          <el-col :span="8"><el-form-item><template #label><span title="ATB931">结算单元名称</span></template><el-input v-model="settleInfo.atb931" readonly/></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="AAB00A">单位编号</span></template><el-input v-model="settleInfo.aab00a" readonly/></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="ATB904">协议类别</span></template>
            <!-- 单481: 7 码值域显示层译码(:value 单向·旧 tdba_cont.jsp :58/:100/:106/:112/:120/:126/:132 meta codelist 译码贴旧·settleInfo 原始值零改动) -->
            <el-input :value="fmtSettle('atb904', settleInfo.atb904)" readonly/></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="ATB905">协议签订日期</span></template><el-input v-model="settleInfo.atb905" readonly/></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="ATB906">协议开始日期</span></template><el-input v-model="settleInfo.atb906" readonly/></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="ATB907">协议终止日期</span></template><el-input v-model="settleInfo.atb907" readonly/></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="ATB934">是否提前开票</span></template><el-input :value="fmtSettle('atb934', settleInfo.atb934)" readonly/></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="ATB935">开票类别</span></template><el-input :value="fmtSettle('atb935', settleInfo.atb935)" readonly/></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="ATB90AD">结算方式</span></template><el-input :value="fmtSettle('atb90ad', settleInfo.atb90ad)" readonly/></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="ATB90Y">是否代发工资</span></template><el-input :value="fmtSettle('atb90y', settleInfo.atb90y)" readonly/></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="ATB90AA">代发情况</span></template><el-input :value="fmtSettle('atb90aa', settleInfo.atb90aa)" readonly/></el-form-item></el-col>
          <el-col :span="8"><el-form-item><template #label><span title="ATB90AE">险金发放情况</span></template><el-input :value="fmtSettle('atb90ae', settleInfo.atb90ae)" readonly/></el-form-item></el-col>
        </el-row>
        <wb-dsf-tip menu="员工合同(新员工签约)" page="tdb/a 派遣员工登记(单人)" area="提交审核" btn="黑名单"
          note="jsid_cancle(tdba_cont.jsp :1124)→doCancle→黑名单查询弹窗 aa91List(aac002 门)">
          <el-button @click="showBlacklist">黑名单</el-button>
        </wb-dsf-tip>
        <wb-dsf-tip menu="员工合同(新员工签约)" page="tdb/a 派遣员工登记(单人)" area="提交审核" btn="历史合同信息"
          note="jsid_history(tdba_cont.jsp :1126)→doHistory→合同历史查询弹窗 tc90List(aac001 门)">
          <el-button @click="showHistory">历史合同信息</el-button>
        </wb-dsf-tip>
        <wb-dsf-tip menu="员工合同(新员工签约)" page="tdb/p 合同新增导入(批量)/tdb/a 派遣员工登记(单人)"
          area="导入弹窗" btn="校验/提交" note="PRC_员工导入校验/PRC_员工导入提交; 新系统合并为一键(新签批次 TC90_BP→TB91 待审)">
          <el-button type="primary" :loading="hire.busy" @click="run">③ 生成批次 → 校验 → 提交</el-button>
        </wb-dsf-tip>
        <span class="kv">  等价旧系统: tdbp 新签弹窗的校验/提交按钮</span>
      </el-form>
      <pre class="log" v-if="hire.log">{{ hire.log }}</pre>
      <template v-if="batchRows.length">
        <h4>批次明细 ({{ batchTable }})</h4>
        <el-table :data="batchRows" size="small" border :height="tH(360)">
          <el-table-column prop="aac003" label="姓名" width="90"/>
          <el-table-column prop="aac002" label="身份证" width="170"/>
          <el-table-column :formatter="fmtCol" prop="atc90a" label="合同类别" width="110"/>
          <el-table-column prop="atc90c" label="开始" width="100"/>
          <el-table-column prop="atc90d" label="终止" width="100"/>
          <el-table-column prop="atc905" label="合同工资" width="90"/>
          <el-table-column prop="aac005" label="民族" width="110"/>
          <el-table-column prop="aac011" label="文化程度" width="130"/>
          <el-table-column prop="atc907" label="工时制度" width="110"/>
          <el-table-column prop="aaa401" label="养老保险" width="100"/>
          <el-table-column prop="aaa402" label="医疗保险" width="100"/>
          <el-table-column prop="aaa407" label="公积金" width="100"/>
          <el-table-column prop="aaa302" label="医保基数" width="90"/>
          <el-table-column prop="aaa303" label="公积金基数" width="100"/>
          <el-table-column prop="aaa304" label="失业基数" width="90"/>
          <el-table-column prop="aaa305" label="工伤基数" width="90"/>
          <el-table-column prop="aaa306" label="生育基数" width="90"/>
          <el-table-column prop="bbb001" label="工资帐号" width="120"/>
          <el-table-column label="校验" width="80">
            <template #default="{ row }">
              <el-tag :type="api.batchType(row.ace10a)" size="small">{{ api.batchLabel(row.ace10a) }}</el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="ace10b" label="原因" min-width="200" show-overflow-tooltip/>
        </el-table>
      </template>
      <!-- 批A2 缺键 2: 黑名单查询(12 列 label=aa91Store.ds.js verbatim) -->
      <el-dialog v-model="blVisible" title="黑名单查询" width="1080px" append-to-body>
        <el-table :data="blRows" size="small" border max-height="420">
          <el-table-column prop="aaa911" label="记录日期" width="100"/>
          <el-table-column prop="aae100" label="有效标志" width="90"/>
          <el-table-column prop="aaa912" label="进入黑名单原因" min-width="160" show-overflow-tooltip/>
          <el-table-column prop="aaa914" label="转出日期" width="100"/>
          <el-table-column prop="aaa913" label="转出黑名单原因" min-width="160" show-overflow-tooltip/>
          <el-table-column prop="bae019" label="转出经办人" width="110"/>
          <el-table-column prop="bae020" label="转出经办机构" min-width="140" show-overflow-tooltip/>
          <el-table-column prop="bae036" label="转出经办日期" width="110"/>
          <el-table-column prop="aae013" label="备注" min-width="120" show-overflow-tooltip/>
          <el-table-column prop="aae019" label="经办人" width="100"/>
          <el-table-column prop="aae020" label="经办机构" min-width="130" show-overflow-tooltip/>
          <el-table-column prop="aae036" label="经办日期" width="100"/>
        </el-table>
      </el-dialog>
      <!-- 批A2 缺键 2: 合同历史查询(31 列 label=tc90_listStore.ds.js verbatim) -->
      <el-dialog v-model="hisVisible" title="合同历史查询" width="1280px" append-to-body>
        <el-table :data="hisRows" size="small" border max-height="420">
          <el-table-column prop="aab004" label="单位名称" min-width="150" show-overflow-tooltip/>
          <el-table-column prop="aab004_1" label="部门" width="110" show-overflow-tooltip/>
          <el-table-column prop="atc90x" label="结算单元名称" width="130" show-overflow-tooltip/>
          <el-table-column prop="aae013" label="备注" min-width="110" show-overflow-tooltip/>
          <el-table-column prop="aae00a" label="职工号" width="90"/>
          <el-table-column prop="aac013" label="招工性质" width="110"/>
          <el-table-column prop="aae00p" label="用工性质" width="100"/>
          <el-table-column :formatter="fmtCol" prop="atc90a" label="合同类别" width="100"/>
          <el-table-column prop="atc909" label="用工方式" width="100"/>
          <el-table-column prop="atc90c" label="合同开始日期" width="105"/>
          <el-table-column prop="atc90d" label="合同终止日期" width="105"/>
          <el-table-column prop="atc904" label="参保时间" width="90"/>
          <el-table-column prop="atc905" label="转正劳动报酬" width="105"/>
          <el-table-column prop="atc907" label="工时制度" width="100"/>
          <el-table-column prop="atc908" label="岗位" width="100" show-overflow-tooltip/>
          <el-table-column prop="atc90e" label="员工登记日期" width="105"/>
          <el-table-column prop="atb904" label="协议类别" width="90"/>
          <el-table-column prop="atc90f" label="合同签订类型" width="110"/>
          <el-table-column prop="atc90g" label="是否参保" width="90"/>
          <el-table-column prop="atc90h" label="在职人员参保类型" width="130"/>
          <el-table-column prop="aaa001" label="社保个人编号" width="110"/>
          <el-table-column prop="aaa002" label="养老编号" width="100"/>
          <el-table-column prop="aaa003" label="医保卡编号" width="100"/>
          <el-table-column prop="aaa004" label="公积金帐号" width="100"/>
          <el-table-column prop="aaa101" label="参保属地" width="110"/>
          <el-table-column prop="aaa301" label="养老缴费基数" width="105"/>
          <el-table-column prop="aaa302" label="医保缴费基数" width="105"/>
          <el-table-column prop="aaa303" label="公积金缴费基数" width="115"/>
          <el-table-column prop="aaa304" label="失业缴费基数" width="105"/>
          <el-table-column prop="aaa305" label="工伤缴费基数" width="105"/>
          <el-table-column prop="aaa306" label="生育缴费基数" width="105"/>
        </el-table>
      </el-dialog>
    </div>`,
    setup() {
      onMounted(hireOnMount);
      return { hire, units, agreements, settleOptions, baseErr, loadBase,
        ygCodes, htCodes, regions, onAgreementChange, onSettleChange, settleInfo, hireCodes, fmtSettle, retireShow, retireOpen,
        blRows, blVisible, hisRows, hisVisible, showBlacklist, showHistory,
        batchRows, batchTable, run, api, fmtCol: WB.fmtCol };
    },
  };
})();
