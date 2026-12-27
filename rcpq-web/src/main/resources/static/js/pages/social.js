/* 五险一金报盘: 从员工合同推导社保/医保 报增/报减名册, 列规范=东软名册网格
   (社保 tc9wStore_grid td/h/y; 医保 tc9w1Store_grid td/c/ay), 导出按局方模板
   (resources/baopan, POI 底稿生成): 社保→参保登记/停保 .xlsx; 医保→新参保/减员
   申报 .xls 按医保参保属地拆省(2299)/市打包 .zip。
   旧 TC9W/TC9W1 工作表新库为空(报增导入包生产即 INVALID 未移植), 故由合同变化推导。
   单541 增: 转款汇总表六打印键(tdhy tab4-8/tab11·#27-#32 M22 静态复刻)+
   派遣单位月费用结算查询区(#33 费用清单弹窗 bdeb761c 复刻+#34 grid_8 工具条导出)。 */
(() => {
  const { reactive, ref, onMounted } = Vue;
  const { api } = WB;

  const rp = reactive({ kind: "social", flow: "add", ym: "202611", aab001: null,
    log: "", busy: false });
  const cols = ref([]); const rows = ref([]); const units = ref([]);

  const kindName = () => rp.kind === "social" ? "社保" : "医保";
  const flowName = () => rp.flow === "add" ? "报增名册" : "报减名册";

  async function loadUnits() {
    try { units.value = (await api.wb("/units")) || []; } catch (e) { /* 保底 */ }
  }

  async function load() {
    if (!rp.ym) { ElementPlus.ElMessage.warning("选年月"); return; }
    rp.busy = true; rp.log = "";
    const tag = api.seqTag(rp); // 单452 M16 窄化: 序号令牌(wb 直查链同卫)
    try {
      const q = `kind=${rp.kind}&flow=${rp.flow}&ym=${rp.ym}` +
        (rp.aab001 ? `&aab001=${rp.aab001}` : "");
      const j = await api.wb("/roster?" + q);
      if (api.isStale(rp, tag)) return; // 单452 硬序: stale 判置 await 返回体首行·丢弃不触回填
      cols.value = j.columns || []; rows.value = j.rows || [];
      rp.log = `${kindName()}${flowName()} ${rp.ym}: 共 ${rows.value.length} 人` +
        (rows.value.length ? "" : "(该月无此类型变动)");
    } catch (e) { if (api.isStale(rp, tag)) return; ElementPlus.ElMessage.error(e.message); } // 单452: stale 失败不弹错
    rp.busy = false;
  }

  function exportXls() {
    if (!rows.value.length) { ElementPlus.ElMessage.warning("先报盘查询，再报盘导出"); return; }
    const q = `kind=${rp.kind}&flow=${rp.flow}&ym=${rp.ym}` +
      (rp.aab001 ? `&aab001=${rp.aab001}` : "") + `&aae011=${api.store.oper.aae011}`;
    window.open("/wb/roster-export?" + q);
  }

  // ── 单541 T2 转款汇总表六打印键(tdhy_cont.js connect :44/:82/:120/:164/:195/:235 →
  //    doTab4Print :430/doTab5Print :677/doTab6Print :920/doTab7Print :1282/doTab8Print
  //    :1497/doTab11Print :1753·六 label 均「转款汇总表」:516/:921/:1315/:1802/:2170/:2645)。
  // 险种标签三证互洽(2026-12-27 勘正·define_decode_census.log 勘正块): 页签标题(社保月
  // 转款情况:462/省医保:867/市医保:1261/省公积金:1748/市公积金:2116/工伤:2590)+jsid 前缀
  // (tab_sheb/tab_shengyib/tab_shiyib/tab_shenggjj/tab_shigjj/tab_gongs)+ds3 标题 verbatim
  // — 普查期「养老/生育/失业」简标证伪不搬。码值 atj000=SYS_CODELIST ATJ000('1'=当月转款/
  // '2'=当月补缴·备份库大写键实拍 work/ddcp541/codelist_atj000.log)。门文案字节级=半角
  // 叹号(cat -A :443/:695)。承载形变申报: 旧=六 tab 各自表单域组(年月/区划/户头[/数据
  // 来源] 六份重复)→新=共享域组+六按钮; tab4/tab11 三门(无数据来源门)逐键分态忠实。
  const ZK = [
    { k: "sheb", tab: "社保月转款情况(tab4)", label: "社保转款汇总表",
      note: "旧 connect tdhy_cont.js:44→doTab4Print :430 三门 para 三参(&aaa030&aae002&aaa020 无 atj000·定义内 atj000='1' 硬编码)→旧通道 Report-ResultAction.do→/wb/report-pilot/static 同参替换(M22 静态复刻); 空数据整带不渲染(expandEmpty)",
      id: "6a11ded6-4677-44db-a2a7-3921a426352b", atj: false },
    { k: "shengyib", tab: "省医保月转款情况(tab5)", label: "省医保转款汇总表",
      note: "旧 connect :82→doTab5Print :677 四门(+请先选数据来源! :695) para 四参(&…&atj000); ds5 非零行计数=死数据集不执行(规则⑦); 标题族B add_months 转译=PG 严格形有意差异",
      id: "64fbe1a4-6d5b-4fff-a111-a2a9b43f0259", atj: true },
    { k: "shiyib", tab: "市医保月转款情况(tab6)", label: "市医保转款汇总表",
      note: "旧 connect :120→doTab6Print :920 四门 para 四参; 定义 quirk: ds1/ds2 WHERE atj000='1' AND atj000=? 双条件(数据来源选补缴'2'恒零行=忠实)+ds3 AAE002+1 制表人带活引用; 旧年月域 blur 校验器 doCheckShiyibaae002(请输入正确的年月 :1780 亲读)不搬=el-date-picker 构造性不可达(形制差异申报)",
      id: "a96e2fdd-0dd0-4665-a47f-d1f437e8122e", atj: true },
    { k: "shenggjj", tab: "省公积金月转款情况(tab7)", label: "省公积金转款汇总表",
      note: "旧 connect :164→doTab7Print :1282 四门 para 四参; T8-T11 转账五带硬编码字面量 verbatim(长春省直住房公积金管理分中心等); ds8 SUM 首行=extraSingle 静态带",
      id: "da5702c7-e4a7-4cdc-8975-bb614ab3febb", atj: true },
    { k: "shigjj", tab: "市公积金月转款情况(tab8)", label: "市公积金转款汇总表",
      note: "旧 connect :195→doTab8Print :1497 四门 para 四参; ds5=aa03 AAA033 族+ds6 SUM(ATJ0E5)=数据驱动带(extraSingle)",
      id: "712a72fd-9cde-41ff-9ec9-f6ac60d44e64", atj: true },
    { k: "gongs", tab: "工伤月转款情况(tab11)", label: "省工伤转款汇总表",
      note: "旧 connect :235→doTab11Print :1753 三门 para 三参无 atj000→新端可空 NULL 绑→ds1 atj000=? 恒零行=空骨架渲染忠实(带 atj000=\"2\" 的是邻键 doTab11Print1 :1775→e984ac68 基数调整不搬); ds5 非零行计数=死数据集不执行",
      id: "cfc84eb3-5289-4495-a815-13117441ff74", atj: false },
  ];
  const zp = reactive({ ym: new Date().getFullYear() + String(new Date().getMonth() + 1).padStart(2, "0"),
    aaa020: "220100000000", aaa030: null, atj000: null });
  const zpHeads = ref([]); const zpDistricts = ref([]);
  async function loadZpBase() {  // 户头=aa03×ab01 主档案(/aaa030s·旧 QuickSearch aaa030 同域);
    zpHeads.value = (await api.wb("/aaa030s").catch(() => [])) || [];   // 区划=aa12(/districts·旧地区树 aaa020 承载)
    zpDistricts.value = (await api.wb("/districts").catch(() => [])) || [];
  }
  function zkmxPrint(d) {  // 六键共用门链 verbatim(逐键 atj 分态: tab4/tab11 三门·tab5-8 四门)
    if (!zp.ym) { ElementPlus.ElMessage.warning("请先录入业务年月"); return; }
    if (!zp.aaa020) { ElementPlus.ElMessage.warning("请先选择区划名称"); return; }
    if (!zp.aaa030) { ElementPlus.ElMessage.warning("请先选择险金户头名称!"); return; }
    if (d.atj && !zp.atj000) { ElementPlus.ElMessage.warning("请先选数据来源!"); return; }
    // para 序 verbatim(&aaa030&aae002&aaa020[&atj000])·年月预置当前月=旧 reset 族同语义(resetShiyibForm :177)
    window.open(`/wb/report-pilot/static?reportId=${d.id}&aaa030=${zp.aaa030}&aae002=${zp.ym}` +
      `&aaa020=${encodeURIComponent(zp.aaa020)}` + (d.atj ? `&atj000=${zp.atj000}` : ""));
  }

  // ── #33 派遣单位月费用结算查询(tdhy_cont.jsp tab10 :2482-:2594)+doView1 费用清单 ──
  // form_8 四域(:2484 verbatim label)+doQuery7 :1689-1698(createCondition form_8
  // "1=1 order by atc930"+REQ-tdhy_cont-tc93Store-query; :1690 aae002_bx 死变量不搬)+
  // resetForm7 :1699-1703(仅清条件不重查)+btn_view1 :2585→doView1 :1919-1975+
  // grid_8 40 列 JSP 序 verbatim(:2536-2594·label=tc93Store_grid.ds.js metaData
  // grid8_labels.log·cell5/cell28 atc93y1 重复列=旧网格双头 verbatim)。
  const FL_COLS = [
    ["aac003", "姓名", 90], ["aac002", "公民身份号码", 140], ["aae00b", "员工号", 80],
    ["atc93aa", "本次工资总额", 110], ["atc93y1", "扣款-单位工会经费", 130],
    ["bba200", "当月单位险金合计", 140], ["atb90a", "单位代理费", 100], ["atc93bf", "转款合计", 100],
    ["aaa301", "当月社保缴费基数", 130], ["aaa302", "当月医保缴费基数", 130], ["aaa303", "当月公积金缴费基数", 140],
    ["bba001", "当月养老单位缴", 110], ["baa001", "当月养老个人缴", 110],
    ["bba003", "当月失业单位缴", 110], ["baa003", "当月失业个人缴", 110],
    ["bba002", "当月医疗单位缴", 110], ["baa002", "当月医疗个人缴", 110],
    ["bba005", "当月生育单位缴", 110], ["bba004", "当月工伤单位缴", 110],
    ["caa001", "当月单位公积金月缴存额", 150], ["caa002", "个人公积金月缴存额", 140],
    ["atb90t", "当月公务员医疗补助单位缴", 160],
    ["atc93ba", "补缴及退款保险差额（单位）", 170], ["atc93be", "补缴及退款保险差额（个人）", 170],
    ["atc93bc", "大病险（单位承担）", 130], ["atc93bd", "大病险（个人承担）", 130],
    ["atc93y2", "扣款-大病险", 100], ["atc93y1", "扣款-单位工会经费", 130],
    ["atc93y3", "扣款-单位代理费", 120], ["atc93bb", "意外险（单位承担）", 130],
    ["atc93x1", "返还单位费用", 100], ["atc93x3", "个人交纳现金", 100], ["atc93yz", "扣款合计", 100],
    ["atc93ab", "累计应税金额", 110], ["atc93bg", "补缴及退款个人所得税", 150],
    ["atc93ad", "本次个人所得税(工资部分)", 160], ["atc93z1", "实发工资", 90],
    ["atc93z2", "税后扣除工会会费", 130], ["atc93z3", "税后扣除费用", 110],
    ["atc93c", "本次实发金额(合计)", 140]];
  const fq = reactive({ aab004: "", aac002: "", aac003: "", atb931: "", rows: [], busy: false, log: "" });
  const flRow = ref(null);
  async function feeQuery() {  // doQuery7 :1689-1698(模糊域 like %v%·order atc930·cap 200=交互面同形)
    fq.busy = true; fq.log = "";
    const tag = api.seqTag(fq);
    try {
      const q = ["aab004", "aac002", "aac003", "atb931"].map(k => `${k}=${encodeURIComponent(fq[k])}`).join("&");
      const r = await api.wb("/feelist-rows?" + q);
      if (api.isStale(fq, tag)) return;
      fq.rows = r.rows || []; flRow.value = null;
      fq.log = `查询结果 ${fq.rows.length} 行`;
    } catch (e) { if (api.isStale(fq, tag)) return; ElementPlus.ElMessage.error(e.message); }
    fq.busy = false;
  }
  function feeReset() {  // resetForm7 :1699-1703 verbatim: 仅清条件不重查
    fq.aab004 = ""; fq.aac002 = ""; fq.aac003 = ""; fq.atb931 = "";
  }
  function feeExport() {  // grid_8 toolbar export="1"(:2581)空行集门 verbatim(comps-all.js
    if (!fq.rows.length) {  // 网格导出框架链·全角逗号)→导出当前行集(同查询同 cap=同形)
      ElementPlus.ElMessage.warning("无可导出数据，请重新设置查询条件后再导出"); return;
    }
    const q = ["aab004", "aac002", "aac003", "atb931"].map(k => `${k}=${encodeURIComponent(fq[k])}`).join("&") +
      `&aae011=${api.store.oper.aae011}`;
    window.open("/wb/feelist-export?" + q);
  }
  const fd = reactive({ dlg: false, atb930: null, atc931: "", atc932: "", atc937: "", aae002: "" });
  async function viewFee() {  // doView1 :1919-1975 门序 verbatim
    const r = flRow.value;
    if (!r) { ElementPlus.ElMessage.warning("请选择一条数据。"); return; }  // :1921-1924
    try {
      // checkIsHave atc93p='1' 门 :1932-1935(hql order by atc930 冗余尾=引擎冗余不搬)
      const g = await api.wb(`/feelist-gate?atb930=${r.atb930}&atc931=${r.atc931}` +
        `&atc937=${encodeURIComponent(String(r.atc937))}`);
      if (Number(g.notpass_cnt) > 0) {
        ElementPlus.ElMessage.warning("有未审核通关的工资信息,不能导出费用清单。"); return; }  // :1936 半角逗号 verbatim
      fd.atb930 = r.atb930; fd.atc931 = r.atc931; fd.atc932 = r.atc932;  // :1927-1933 行值原样
      fd.atc937 = String(r.atc937); fd.aae002 = r.aae002;
      fd.dlg = true;
    } catch (e) { ElementPlus.ElMessage.error(e.message); }
  }
  function feeChannel() {  // 旧 tddd_dialog.js :111 通道串(行值原样+aab004_1=(1,2)·旧开
    return `/wb/report-pilot/static?reportId=bdeb761c-8e76-42c0-801f-53fa79b0fcac` +  // tddd_dialog.jsp 同 salary tddd 侧)→同参替换
      `&atb930=${fd.atb930}&atc931=${fd.atc931}&atc937=${fd.atc937}&atc932=${fd.atc932}&aae002=${fd.aae002}` +
      `&aab004_1=(1,2)`;
  }
  const FEE_NOTES = {
    query: "旧 doQuery7 tdhy_cont.js:1689-1698: form_8 createCondition「1=1 order by atc930」+REQ-tdhy_cont-tc93Store-query(POJODS 泛型行集)→新=/wb/feelist-rows 同形(四模糊域 like+order atc930+cap 200); :1690 aae002_bx 死变量不搬",
    reset: "旧 btn_reset7→resetForm7 :1699-1703: getRS reset+addRow+rebind 仅清条件不重查 verbatim",
    view: "旧 btn_view1(:2585)→doView1 :1919-1975: 行选门「请选择一条数据。」:1921+checkIsHave atc93p='1' 门 :1932(hql order by 冗余尾=引擎冗余不搬)→「有未审核通关的工资信息,不能导出费用清单。」:1936 半角逗号 verbatim→DialogUtil 弹 tddd_dialog(600 高全宽)→新=只读弹窗 iframe(bdeb761c M22 静态复刻+行值原样+aab004_1=(1,2))",
    export: "旧 grid_8 toolbar export=\"1\"(:2581) unieap 客户端导出: 空行集门「无可导出数据，请重新设置查询条件后再导出」(comps-all.js 框架链 verbatim 全角逗号)→新=/wb/feelist-export .xlsx 40 列 JSP 序 verbatim(可用重建申报·文件名自拟)",
    dlg: "旧 tddd_dialog 三键 jsid_comfirm「费用清单确认」/jsid_cancle「撤销确认」/id_qd「费用清单说明维护」=写腿(doConfirm/doCancle/doQdwh)不搬呈报候裁; aab004_1=(1,2)=旧 tddd_dialog.js :111 参数面板残参原样透传(M22 不含参数面板=同 salary 287 批申报)",
  };

  WB.pages.social = {
    template: `
    <div class="page">
      <el-form inline>
        <el-form-item label="险种">
          <el-select v-model="rp.kind" style="width:110px" @change="rows = []; cols = []">
            <el-option value="social" label="社保"/>
            <el-option value="medical" label="医保"/>
          </el-select>
        </el-form-item>
        <el-form-item label="名册">
          <el-select v-model="rp.flow" style="width:110px" @change="rows = []; cols = []">
            <el-option value="add" label="报增"/>
            <el-option value="cut" label="报减"/>
          </el-select>
        </el-form-item>
        <el-form-item label="年月">
          <el-date-picker v-model="rp.ym" type="month" value-format="YYYYMM"
                          placeholder="202611" style="width:120px"/>
        </el-form-item>
        <el-form-item label="单位(可空)">
          <el-select v-model="rp.aab001" filterable clearable placeholder="全部单位"
                     style="width:260px">
            <el-option v-for="u in units" :key="u.aab001" :value="u.aab001"
                       :label="u.aab001 + ' ' + u.aab004"/>
          </el-select>
        </el-form-item>
        <el-form-item>
          <wb-dsf-tip menu="员工异动/补退费管理(社保)" page="td/h/y 新增员工查询(tdhy)"
            area="查询条件" btn="查询" note="名册网格=tc9wStore_grid; 医保对应 td/c/ay 市医保(tdcay) tc9w1Store_grid">
            <el-button type="primary" :loading="rp.busy" @click="load">报盘查询</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="员工异动/补退费管理(社保)" page="td/h/y 新增员工查询(tdhy)"
            area="名册网格" btn="导出" note="东软导出名册后人工对局方模板贴数; 新系统直接生成局方可报盘文件(参保登记/停保 .xlsx, 医保拆省/市 zip), 属增强">
            <el-button type="success" @click="exportXls">报盘导出</el-button>
          </wb-dsf-tip>
        </el-form-item>
      </el-form>
      <div v-if="rp.log" class="kv">{{ rp.log }}</div>
      <el-table v-if="cols.length" :data="rows" size="small" border :height="tH(320)">
        <el-table-column v-for="c in cols" :key="c.key" :prop="c.key"
                         :label="c.label" min-width="90" show-overflow-tooltip/>
      </el-table>
      <div class="kv">增员=当月合同开始(atc90c)且生效; 减员=当月合同终止(atc90i)。
        导出=局方模板底稿生成: 社保增员→企业职工批量参保登记.xlsx, 社保减员→单位职工停保.xlsx;
        医保按参保属地拆省(2299)/市两文件→打包 zip(001批量新参保 / 批量减员申报.xls)。
        单位过滤时社保增员模板回填单位编号/名称。个人编号由局端分配, 报盘中留空。</div>

      <h4>转款汇总表打印(六险种)</h4>
      <el-form inline @submit.prevent>
        <el-form-item required label="业务年月">
          <el-date-picker v-model="zp.ym" type="month" value-format="YYYYMM"
                          placeholder="业务年月" style="width:120px"/>
        </el-form-item>
        <el-form-item required label="区划名称">
          <el-select v-model="zp.aaa020" clearable filterable placeholder="区划" style="width:200px">
            <el-option v-for="d in zpDistricts" :key="d.id" :value="d.id"
                       :label="(d.label || '') + ' ' + d.id"/>
          </el-select>
        </el-form-item>
        <el-form-item required label="险金户头名称">
          <el-select v-model="zp.aaa030" clearable filterable placeholder="户头" style="width:220px">
            <el-option v-for="h in zpHeads" :key="h.aaa030" :value="h.aaa030"
                       :label="h.aaa030 + ' ' + (h.aaa031 || '')"/>
          </el-select>
        </el-form-item>
        <el-form-item label="数据来源">
          <el-select v-model="zp.atj000" clearable placeholder="数据来源" style="width:120px">
            <el-option value="1" label="当月转款"/>
            <el-option value="2" label="当月补缴"/>
          </el-select>
        </el-form-item>
        <el-form-item>
          <wb-dsf-tip v-for="(d, i) in ZK" :key="d.k" menu="员工异动/补退费管理(社保)"
            page="td/h/y 新增员工查询(tdhy)" :area="d.tab"
            :btn="'转款汇总表(btn_tab' + (i < 4 ? i + 4 : 11) + '_print)'"
            :note="d.note">
            <el-button :type="d.atj ? 'primary' : 'default'" plain @click="zkmxPrint(d)">{{ d.label }}</el-button>
          </wb-dsf-tip>
        </el-form-item>
      </el-form>
      <div class="kv">门序/文案 verbatim(tdhy_cont.js 六 print 函数): 请先录入业务年月→请先选择区划名称→
        请先选择险金户头名称!(半角叹号)→请先选数据来源!(仅省医保/市医保/省公积金/市公积金四键·tab4 社保
        与 tab11 省工伤三门无此门)。码值 atj000=1 当月转款/2 当月补缴(SYS_CODELIST 实拍)。
        市医保定义 quirk: 数据来源选补缴恒零行(ds1 atj000='1' AND atj000=? 双条件·忠实)。
        旧=六页签各自表单域组(六份年月/区划/户头重复录入)→新=共享域组+六按钮(承载形变申报)。</div>

      <h4>派遣单位月费用结算查询(费用清单)</h4>
      <el-form inline @submit.prevent>
        <el-form-item label="派遣单位名称">
          <el-input v-model="fq.aab004" clearable style="width:160px"/>
        </el-form-item>
        <el-form-item label="公民身份号码">
          <el-input v-model="fq.aac002" clearable style="width:150px"/>
        </el-form-item>
        <el-form-item label="姓名">
          <el-input v-model="fq.aac003" clearable style="width:100px"/>
        </el-form-item>
        <el-form-item label="结算单元名称">
          <el-input v-model="fq.atb931" clearable style="width:140px"/>
        </el-form-item>
        <el-form-item>
          <wb-dsf-tip menu="员工异动/补退费管理(社保)" page="td/h/y 新增员工查询(tdhy)"
            area="派遣单位月费用结算查询(form_8)" btn="查询(btn_query7→doQuery7)" :note="FEE_NOTES.query">
            <el-button type="primary" :loading="fq.busy" @click="feeQuery">查询</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="员工异动/补退费管理(社保)" page="td/h/y 新增员工查询(tdhy)"
            area="派遣单位月费用结算查询(form_8)" btn="重置(btn_reset7→resetForm7)" :note="FEE_NOTES.reset">
            <el-button @click="feeReset">重置</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="员工异动/补退费管理(社保)" page="td/h/y 新增员工查询(tdhy)"
            area="查询结果(grid_8)" btn="费用清单(btn_view1→doView1)" :note="FEE_NOTES.view">
            <el-button type="primary" plain @click="viewFee">费用清单</el-button>
          </wb-dsf-tip>
          <wb-dsf-tip menu="员工异动/补退费管理(社保)" page="td/h/y 新增员工查询(tdhy)"
            area="查询结果(grid_8 工具条)" btn="导出(toolbar export)" :note="FEE_NOTES.export">
            <el-button type="success" @click="feeExport">导出</el-button>
          </wb-dsf-tip>
        </el-form-item>
      </el-form>
      <div v-if="fq.log" class="kv">{{ fq.log }}</div>
      <el-table :data="fq.rows" size="small" border :height="tH(360)"
                highlight-current-row @current-change="r => (flRow = r)">
        <el-table-column v-for="(c, i) in FL_COLS" :key="i" :prop="c[0]" :label="c[1]"
                         :min-width="c[2]" show-overflow-tooltip/>
      </el-table>
      <div class="kv">grid_8 40 列=JSP :2536-2594 renderType 序 verbatim(label=tc93Store_grid.ds.js metaData;
        cell5/cell28 atc93y1 重复列=旧网格双头 verbatim); 行选键 atb930/atc931/atc932/atc937/aae002 在行对象
        (网格不显示=行选取值列 doView1 :1923-1934 同源)。</div>

      <el-dialog v-model="fd.dlg" title="费用清单" width="960px" top="4vh">
        <div style="margin-bottom:8px;color:#909399;font-size:12px">
          单元 {{ fd.atb930 }} · 费用年月 {{ fd.atc931 }} · 次第 {{ fd.atc937 }} · 结算月 {{ fd.aae002 }}
        </div>
        <div style="border:1px solid #dcdfe6;padding:8px;background:#fafafa">
          <div style="font-size:12px;color:#909399;margin-bottom:4px">报表通道(M22 静态复刻·bdeb761c): <code>{{ feeChannel() }}</code></div>
          <div style="font-size:12px;color:#909399">{{ FEE_NOTES.dlg }}</div>
          <iframe data-wb="feelist-frame" :src="feeChannel()" style="width:100%;height:520px;border:1px solid #ebeef5;background:#fff"
                  title="费用清单报表(bdeb761c·M22 静态复刻)"></iframe>
        </div>
        <template #footer>
          <el-button @click="fd.dlg = false">关 闭</el-button>
        </template>
      </el-dialog>
    </div>`,
    setup() {
      loadUnits();  // 顶层 onMounted 无实例=永不触发, 放 setup 内直调
      loadZpBase();
      return { rp, cols, rows, units, load, exportXls,
        ZK, zp, zpHeads, zpDistricts, zkmxPrint,
        FL_COLS, fq, flRow, feeQuery, feeReset, feeExport, viewFee, feeChannel, fd, FEE_NOTES };
    },
  };
})();
