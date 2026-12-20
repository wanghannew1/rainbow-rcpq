/* 工资发放工作台(309 批 I147-tdla 整页独立波·桥单 bcd7f85·旧锚 td/l/a/tdla_cont.jsp
   ec838618 + tdla_cont.js e0b71ed2 两树同构 2026-12-10 全 616 行亲读)。
   查询腿: REQ-1b677bd855594c22a9ab43cf36d1fa4e(interactions.json 单书 :6476 为准;
   I147 册 :6488 系陈旧锚 309 勘正) store 显式 pin tc8mStore_1(旧 grid_1 binding :109 同名);
   固定过滤 atc8m3>='1'+排序 aae036 desc=旧 createCondition("form_1",
   "atc8m3>='1'  order by aae036 desc") :49 两件; 条件域 8 字段=JSP :39-:94 亲读
   (aae136_b/e '>='/'<+'→__f ge/lt 明日界·aae136 系 timestamp, le 当日会漏当天行=probe309
   R4 实证勘正; qs_atb931
   connect :19-:20 注释死=值域恒空不渲染; form_1.validate() 恒过死支「请校验必录项目!」
   不可达不搬); 默认值=page_init :14-:18(当天/当天/atc8m3='1'/atc8m4='0'/atc8g7=当月);
   resetForm :73-84 恢复默认不自动重查(无 doQuery); 旧网格店 getRS("tc8mStore").reset()
   +addRow({}) 脱钩怪癖不复刻(tddae 判例同款如实申报)。
   六写键: PKG_财务.PRC_工资提交_批量 flag 3/4/5(TdSettleMisc gongziTijiaoPiliang :688-:736);
   单行裸 atc8m0(:293/:319/:345)·批量 " "+join(",")+"," 首空格尾逗号 verbatim(:366/:558/:589);
   proName 前导空格两形(:292/:318/:344 带空格 vs :531/:562/:593 无空格)=新端统一注册名
   trim 同构(净发现#4); 门链文案逐字: 「请选择工资信息」:119(doExpot)/「请选择一条工资信息」
   :322/:349(doCom/doCancel)/「请至少选择一条数据!」:551/:582/:613(批量三键)·
   「含有没有银行账号的人员，无法导出」:129-:132·「发放银行未填写，请先在结算单元中维护
   发放银行」:133-:136(批量键无此双门=旧形); 成功支: doExpot 静默→doQuery(:304-:306 注释死
   alert 不搬+:307)·doCom/doCancel「操作成功！」:330-:332→doQuery:333·批量三键 alert
   onComplete:doQuery(:545-:547/:579-:581/:610-:612)。
   银行报盘导出: /wb/tdla-bank-export(WorkbenchController :960·27 支矩阵=旧 :170-:285 逐支
   对拍; 列头/数据列错位=旧端自身 bug 照抄铁律8; rownum→ROW_NUMBER()(277 先例)·
   F_GET_AAA103→内联 aa10 子查(055 题二裁定)); 旧 JS 拼 HQL 不搬=注入面; 批量=N 行 N 文件
   (旧 specialExport2 在行循环内 :524-:527)+proc 一次(:531)。
   死面不搬(指导方 309 裁定「认，准不搬」·303 批 I041 死面翻案同形): 行内费用清单链接
   (doFormatter :85-:88→openDialog :89-:115→tddae_dialog.jsp)=挂线不存在死链——JSP 146 行
   0 formatter 挂点+tc8mStore_1.ds.js 39 列 0 format 键(挂线法活例
   v_ab01_tb90_tb93Store_L.ds.js :314 反证)+caller 面 0(tddae_dialog 全树 opener 唯死链)。
   码表 5 类 /wb/codes 白名单扩围(ATC8M3/ATC8M4/ATC937/BBB002/AAE119·旧网格 codelist
   绑定 JSP :113-:122; aae219 列绑 lemis_codelist_aae119=旧 verbatim 错配照搬)。 */
(() => {
  const { reactive, ref, onMounted } = Vue;
  const { api } = WB;
  const { ElMessage, ElMessageBox } = ElementPlus;
  const REQ = "REQ-1b677bd855594c22a9ab43cf36d1fa4e";

  const _d = () => { const t = new Date();
    return t.getFullYear() + "-" + String(t.getMonth() + 1).padStart(2, "0") + "-" + String(t.getDate()).padStart(2, "0"); };
  const _ym = () => { const t = new Date();
    return String(t.getFullYear()) + String(t.getMonth() + 1).padStart(2, "0"); };

  const tdla = reactive({
    q: { aae136b: _d(), aae136e: _d(), atc8m3: "1", atc8m4: "0", atb931: "", aaa030: null,
      atc8g7: _ym(), atc931: "", atc937: "" }, // page_init :14-:18 默认值
    rows: [], sel: [], page: 1, total: 0, pageSize: 10, busy: false,
    heads: [], // aaa030 险金户头下拉(旧 QuickSearch qs_aa03·行循环外一次性拉)
  });

  // ── 码表(旧网格 codelist 绑定 5 类): codes() 已含降级 catch→[]; 必须 reactive
  //    (ui309 run2 逮住: 普通对象异步填充不触发重渲染=下拉恒「无数据」·勘A 课 305 dfd 同族) ──
  const codeItems = reactive({ ATC8M3: [], ATC8M4: [], ATC937: [], BBB002: [], AAE119: [] });
  const zhMap = reactive({ ATC8M3: {}, ATC8M4: {}, ATC937: {}, BBB002: {}, AAE119: {} });
  async function tdlaLoadCodes() {
    // 先注册后填(r6 课·批7 同族自纠): 首行注册 reactive 引用→首渲读 proxy 建 get 依赖,
    // 键填触发重渲自动翻——逐族尾注形=自动载入早于拉取完成即 raw 定格; 循环内 zhMap[c]
    // 原地清空不改引用(WB.codeFmt 持引用·换引用形=断链隐患同族)
    for (const c of Object.keys(codeItems)) { const f = TDLA_WBF[c]; if (f) WB.codeFmt[f] = zhMap[c]; }
    for (const c of Object.keys(codeItems)) {
      try {
        codeItems[c] = await api.codes(c);
        for (const k of Object.keys(zhMap[c])) delete zhMap[c][k];
        codeItems[c].forEach(it => { const i = it.indexOf("-");
          if (i > 0) zhMap[c][it.slice(0, i)] = it.slice(i + 1); });
      } catch (e) { /* 保底空表 */ }
    }
  }
  // ── 码表接线收尾(单468 批7·直查尺 hit: tc8m atc8m3/atc8m4/atc937/bbb002 值域⊆键域;
  //    旧锚 grid tdla_cont.jsp:113 atc937/:114 atc8m4/:118 bbb002/:124 atc8m3 亲读,
  //    ATC8M3/ATC8M4/ATC937/BBB002/AAE119 均 309 波已白名单; 309 波 zhOf 插值形=扫描
  //    盲区(309 课), 本批列 v-for 换 colShow 字面池+formatter=脱盲脱插件双收;
  //    aae219 列绑 AAE119=旧 verbatim 错配照搬, 不入 CODEFMT 注册表=判留如实注) ──
  const TDLA_CODEFMT = { atc8m3: "ATC8M3", atc8m4: "ATC8M4", atc937: "ATC937", bbb002: "BBB002" };
  const TDLA_FMT = { atc8m3: "ATC8M3", atc8m4: "ATC8M4", atc937: "ATC937", bbb002: "BBB002", aae219: "AAE119" }; // fmtCol 字段→类目
  const TDLA_WBF = { ATC8M3: "atc8m3", ATC8M4: "atc8m4", ATC937: "atc937", BBB002: "bbb002", AAE119: "aae219" };
  // 单470 批5 P1 日期显示白名单(wire REQ-1b677bd8 tc8mStore_1 实拍 aae036/aae236 iso_t 形+
  // 栅池 :276 colShow 15 名两列在显; ledger in_newjs 文件级误判已勘正=栅池实证)·
  // 可逆=删 TDLA_B5_DATE_COLS 及此 if 臂
  const TDLA_B5_DATE_COLS = ["aae036", "aae236"];
  const fmtCol = (row, column, cellValue) => { // 本页 zhMap 源(309 已建)直查; 未注册字段原值直显
    if (TDLA_B5_DATE_COLS.includes(column.property))
      return cellValue == null || cellValue === "" ? "" : String(cellValue).slice(0, 10); // 单470 批5: 显示层截 yyyy-MM-dd(436 基线·非命中臂=原收割器不变)
    const cat = TDLA_FMT[column.property];
    return cat ? zhOf(cat, cellValue) : (cellValue == null ? "" : String(cellValue));
  };
  function zhOf(cat, v) { // 码表转译(v 串型化; 无映射回落原值=296 先例族)
    const s = v == null ? "" : String(v);
    return zhMap[cat][s] ?? s;
  }
  function opts(cat) { // 下拉选项(条件域 3 类)
    return codeItems[cat].map(it => { const i = it.indexOf("-");
      return { v: it.slice(0, i), zh: it.slice(i + 1) }; });
  }

  async function tdlaLoad(page, size) { // 旧 doQuery :37-60
    tdla.page = page || 1; tdla.pageSize = size || tdla.pageSize || 10;
    const q = { store: "tc8mStore_1", sort: "aae036", order: "desc",
      page: String(tdla.page), pageSize: String(tdla.pageSize) };
    // 固定过滤 atc8m3>='1'(旧 :49 前缀·__fx 绑参用户不可清)
    const fx = [{ c: "atc8m3", o: "ge", v: "1" }];
    // 条件域有值字段(旧 createCondition(form_1) 只拼有值字段): aae136 '>='/'<+'→ge/lt
    // ⚠aae136 系 timestamp(旧 '<+' 次日界语义)——上限译「lt 次日 00:00」(le 当日会因
    // 时间成分漏当天内行·probe309 R4 实证), 与旧 sqlopera '<+' 精确同义
    let fi = 0;
    if (tdla.q.aae136b) { q["__f" + fi + "c"] = "aae136"; q["__f" + fi + "o"] = "ge"; q["__f" + fi + "v"] = tdla.q.aae136b; fi++; }
    if (tdla.q.aae136e) {
      const t = new Date(tdla.q.aae136e + "T00:00:00"); t.setDate(t.getDate() + 1);
      q["__f" + fi + "c"] = "aae136"; q["__f" + fi + "o"] = "lt";
      q["__f" + fi + "v"] = t.getFullYear() + "-" + String(t.getMonth() + 1).padStart(2, "0") + "-" + String(t.getDate()).padStart(2, "0");
      fi++;
    }
    q.__fx = JSON.stringify(fx);
    if (tdla.q.atc8m3) q.atc8m3 = tdla.q.atc8m3;
    if (tdla.q.atc8m4) q.atc8m4 = tdla.q.atc8m4;
    if (tdla.q.atb931) q.atb931__like = tdla.q.atb931; // 旧 sqlopera 'like'(JSP :67)
    if (tdla.q.aaa030 != null && tdla.q.aaa030 !== "") q.aaa030 = String(tdla.q.aaa030);
    if (tdla.q.atc8g7) q.atc8g7 = tdla.q.atc8g7;
    if (tdla.q.atc931) q.atc931 = tdla.q.atc931;
    if (tdla.q.atc937) q.atc937 = tdla.q.atc937;
    tdla.busy = true;
    const tag = api.seqTag(tdla); // 单452 M16 窄化: 序号令牌·busy 复位归新请求管
    try {
      const r = await api.iquery(REQ, q);
      if (api.isStale(tdla, tag)) return; // 单452 硬序: stale 判置 await 返回体首行·丢弃不触回填
      tdla.rows = r.rows || []; tdla.total = r.totalCount || 0;
    } catch (e) { if (api.isStale(tdla, tag)) return; ElMessage.error(e.message); } // 单452: stale 失败不弹错
    tdla.busy = false;
  }

  function tdlaReset() { // 旧 resetForm :73-84: 恢复默认+清选中, 无 doQuery(不自动重查=旧形)
    Object.assign(tdla.q, { aae136b: _d(), aae136e: _d(), atc8m3: "1", atc8m4: "0",
      atb931: "", aaa030: null, atc8g7: _ym(), atc931: "", atc937: "" });
    tdla.sel = [];
  }

  // ── 报盘导出(旧 :170-:285 矩阵→服务端 /wb/tdla-bank-export 同矩阵) ──
  async function exportOne(row, bbb2) {
    const b = await fetch(`/wb/tdla-bank-export?atb930=${row.atb930}&atc931=${row.atc931}` +
      `&atc937=${encodeURIComponent(String(row.atc937))}&bbb2=${encodeURIComponent(bbb2)}` +
      `&aaa030=${encodeURIComponent(String(row.aaa030 ?? ""))}` +
      `&atb931=${encodeURIComponent(row.atb931 || "")}` +
      `&aae011=${encodeURIComponent(api.store.oper.aae011)}`);
    if (!b.ok) throw new Error("HTTP " + b.status);
    const bl = await b.blob();
    const cd = b.headers.get("Content-Disposition") || "";
    const fn = decodeURIComponent((cd.match(/filename\*=UTF-8''([^;]+)/) || [])[1] ||
      `${row.atc931}-银行报盘.xls`);
    const a = document.createElement("a");
    a.href = URL.createObjectURL(bl); a.download = fn;
    a.click(); URL.revokeObjectURL(a.href);
  }

  async function procFlag(keys, flag) { // 旧 PRC_工资提交_批量(净发现#4 trim 同构)
    await api.proc("PKG_财务.PRC_工资提交_批量",
      { prmTkey: keys, prmFlag: flag, aae011: api.store.oper.aae011 });
  }

  async function tdlaExport() { // 旧 doExpot :116-310
    if (!tdla.sel.length) { ElMessage.warning("请选择工资信息"); return; } // :119
    const row = tdla.sel[0];
    if (Number(row.isempty) > 0) { ElMessage.warning("含有没有银行账号的人员，无法导出"); return; } // :129-:132
    const bbb002 = String(row.bbb002 || "").substr(0, 2); // 旧 :127 substr(0,2)·null 走守卫=微项差异申报(旧侧 TypeError 崩)
    if (!bbb002) { ElMessage.warning("发放银行未填写，请先在结算单元中维护发放银行"); return; } // :133-:136
    try {
      await exportOne(row, bbb002);
      await procFlag(String(row.atc8m0), "3"); // :292-:295 裸 atc8m0
      tdlaLoad(tdla.page); // :307 成功支静默→doQuery
    } catch (e) { ElMessage.error(e.message); } // appCode=-1 errMsg 透出(:297-:300)
  }

  async function tdlaProc(flag) { // 旧 doCom :311-:336 / doCancel :337-:362
    if (!tdla.sel.length) { ElMessage.warning("请选择一条工资信息"); return; } // :322/:349
    try {
      await procFlag(String(tdla.sel[0].atc8m0), flag); // 裸 atc8m0
      await ElMessageBox.alert("操作成功！"); // :330-:332
      tdlaLoad(tdla.page); // :333
    } catch (e) { ElMessage.error(e.message); }
  }

  async function tdlaExportPl() { // 旧 doExpotPl :363-:554
    if (!tdla.sel.length) { ElMessage.warning("请至少选择一条数据!"); return; } // :551
    try {
      for (const row of tdla.sel) { // N 行=N 文件(旧 specialExport2 行循环内 :524-:527)
        await exportOne(row, String(row.bbb002 || "").substr(0, 2));
      }
      await procFlag(" " + tdla.sel.map(r => r.atc8m0).join(",") + ",", "3"); // :366 串形 verbatim+:531
      await ElMessageBox.alert("导出成功，请另存导出excel！"); // :545-:547
      tdlaLoad(tdla.page); // onComplete:doQuery
    } catch (e) { ElMessage.error(e.message); }
  }

  async function tdlaProcPl(flag) { // 旧 doComPl :555-:585 / doCancelPl :586-:616
    if (!tdla.sel.length) { ElMessage.warning("请至少选择一条数据!"); return; } // :582/:613
    try {
      await procFlag(" " + tdla.sel.map(r => r.atc8m0).join(",") + ",", flag); // :558/:589
      await ElMessageBox.alert("操作成功！"); // :579-:581/:610-:612
      tdlaLoad(tdla.page);
    } catch (e) { ElMessage.error(e.message); }
  }

  async function loadHeads() { // 旧 jsid_aaa030_bz QuickSearch(qs_aa03 弹层)→通用下拉承载形变
    try { tdla.heads = (await api.wb("/tax/heads")) || []; } catch (e) { tdla.heads = []; }
  }

  function zhLabel(c) { // 模板不可达 window 全局(WB)→setup 暴露; 字典缺项回落列名大写
    const z = WB.zh(c);
    return z === c ? c.toUpperCase() : z;
  }

  // 网格 15 列(JSP :109-:126 verbatim·fixed 6+header 9): 宽度 px verbatim; 码表列 5 类
  const COLS = [
    { c: "atb931", w: 260 }, { c: "atc931", w: 100 }, { c: "atc8g7", w: 100 },
    { c: "atc937", w: 75, zh: "ATC937" }, { c: "atc8m4", w: 90, zh: "ATC8M4" }, { c: "atc8m5", w: 90 },
    { c: "bbb002", w: 200, zh: "BBB002" }, { c: "atc8m1", w: 75 }, { c: "atc8m2", w: 100 },
    { c: "aaa031", w: 260 }, { c: "aae019", w: 100 }, { c: "aae036", w: 75 },
    { c: "atc8m3", w: 75, zh: "ATC8M3" }, { c: "aae219", w: 120, zh: "AAE119" }, // 列绑 AAE119=旧 verbatim 错配照搬
    { c: "aae236", w: 120 },
  ];
  const CW = {}; COLS.forEach(x => { CW[x.c] = x.w; }); // 列宽映射(colShow 码数组形用)

  WB.pages.tdla = {
    template: `
    <div class="page">
      <wb-dsf-tip menu="人才派遣管理›资金管理" page="td/l/a 工资发放(工资发放)"
        area="查询结果网格 TC8M 工资批次" note="309 批 I147 整页移植(旧 tdla_cont.jsp/js 亲读)+T2 费用清单链接死面不搬(挂线不存在·指导方裁定)">
        <h4>工资发放 <span style="color:#909399;font-size:12px">工资批次确认可发放→银行报盘→已发放(TC8M 状态机)</span></h4>
      </wb-dsf-tip>
      <el-form :inline="true" size="small" @submit.prevent>
        <el-form-item label="经办日期从">
          <el-date-picker v-model="tdla.q.aae136b" type="date" value-format="YYYY-MM-DD" style="width:130px"/>
        </el-form-item>
        <el-form-item label="至">
          <el-date-picker v-model="tdla.q.aae136e" type="date" value-format="YYYY-MM-DD" style="width:130px"/>
        </el-form-item>
        <el-form-item label="工资状态">
          <el-select v-model="tdla.q.atc8m3" clearable style="width:110px">
            <el-option v-for="o in opts('ATC8M3')" :key="o.v" :label="o.v+'-'+o.zh" :value="o.v"/>
          </el-select>
        </el-form-item>
        <el-form-item label="工资导出状态">
          <el-select v-model="tdla.q.atc8m4" clearable style="width:110px">
            <el-option v-for="o in opts('ATC8M4')" :key="o.v" :label="o.v+'-'+o.zh" :value="o.v"/>
          </el-select>
        </el-form-item>
        <el-form-item label="结算单元名称">
          <el-input v-model="tdla.q.atb931" clearable style="width:160px"/>
        </el-form-item>
        <el-form-item label="险金户主键">
          <el-select v-model="tdla.q.aaa030" clearable filterable style="width:180px">
            <el-option v-for="h in tdla.heads" :key="h.aaa030" :label="h.aaa031" :value="h.aaa030"/>
          </el-select>
        </el-form-item>
        <el-form-item label="发放年月">
          <el-input v-model="tdla.q.atc8g7" clearable style="width:100px" placeholder="yyyyMM"/>
        </el-form-item>
        <el-form-item label="工资所属年月">
          <el-input v-model="tdla.q.atc931" clearable style="width:100px" placeholder="yyyyMM"/>
        </el-form-item>
        <el-form-item label="发放次数">
          <el-select v-model="tdla.q.atc937" clearable style="width:100px">
            <el-option v-for="o in opts('ATC937')" :key="o.v" :label="o.v+'-'+o.zh" :value="o.v"/>
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="tdlaLoad(1)">查询</el-button>
          <el-button @click="tdlaReset">重置</el-button>
        </el-form-item>
      </el-form>
      <div style="margin:6px 0">
        <wb-dsf-tip menu="人才派遣管理›资金管理" page="td/l/a 工资发放" area="网格工具栏" btn="银行报盘">
          <el-button type="success" size="small" @click="tdlaExport">银行报盘</el-button>
        </wb-dsf-tip>
        <wb-dsf-tip menu="人才派遣管理›资金管理" page="td/l/a 工资发放" area="网格工具栏" btn="银行批量报盘">
          <el-button type="success" size="small" @click="tdlaExportPl">银行批量报盘</el-button>
        </wb-dsf-tip>
      </div>
                      <wb-cols-panel v-if="!legacyOn()" :k="'tdla|' + '#0'" :all="tsAll('tdla|' + '#0', TDLA_COLS)" :def="TDLA_COLS"></wb-cols-panel>
<el-table v-if="!legSwap('tdla|', 0)" :data="tdla.rows" size="small" border :height="tH(380)" v-loading="tdla.busy"
        @selection-change="r => tdla.sel = r">
        <el-table-column type="selection" width="36"/>
        <el-table-column type="index" width="46" label="#"/>
        <el-table-column v-for="c in colShow('tdla|' + '#0', TDLA_COLS)" :key="c" :prop="c" :width="CW[c]"
          :label="zhLabel(c)" :formatter="fmtCol"/>
        <el-table-column v-for="c in tsCols('tdla|' + '#0', TDLA_COLS)" :key="c" :prop="c" min-width="150"
          :label="zhLabel(c)" :formatter="tsFmt"/>
      </el-table>                
                <wb-legacy-table v-if="legSwap('tdla|', 0)" :face="'tdla|'" :ti="0" :rows="tdla.rows" :height="tH(380)" :busy="tdla.busy"></wb-legacy-table>

      <wb-pager :page="tdla.page" :page-size="tdla.pageSize" :total="tdla.total"
        @change="(p, s) => tdlaLoad(p, s)"/>
      <div style="margin:10px 0 4px">
        <wb-dsf-tip menu="人才派遣管理›资金管理" page="td/l/a 工资发放" area="发放操作区" btn="确认发放">
          <el-button type="primary" size="small" @click="tdlaProc('4')">确认发放</el-button>
        </wb-dsf-tip>
        <wb-dsf-tip menu="人才派遣管理›资金管理" page="td/l/a 工资发放" area="发放操作区" btn="取消发放">
          <el-button type="warning" size="small" @click="tdlaProc('5')">取消发放</el-button>
        </wb-dsf-tip>
        <wb-dsf-tip menu="人才派遣管理›资金管理" page="td/l/a 工资发放" area="发放操作区" btn="批量确认发放">
          <el-button type="primary" size="small" @click="tdlaProcPl('4')">批量确认发放</el-button>
        </wb-dsf-tip>
        <wb-dsf-tip menu="人才派遣管理›资金管理" page="td/l/a 工资发放" area="发放操作区" btn="批量取消发放">
          <el-button type="warning" size="small" @click="tdlaProcPl('5')">批量取消发放</el-button>
        </wb-dsf-tip>
      </div>
    </div>
    `,
    setup() {
      onMounted(() => { tdlaLoadCodes(); loadHeads(); tdlaLoad(); }); // 旧 page_init :25 自动 doQuery(setup 内声明·顶层=静默 no-op 全站大坑)
      // 单475 可选时刻列(T3 批1·回执 527 裁③): tc8mStore_1→TC8M(REQ-1b677bd8 stores 首中)三列全承载
      // (aae036 36144/aae136 33775/aae236 23909 非零·pretui_b1_final)。原池 15 名含 aae036/aae236
      // (aae136=新增候选列·原列不在面板=边例如实注)。原列截纯刀零触碰。
      const TDLA_COLS = ["atb931", "atc931", "atc8g7", "atc937", "atc8m4", "atc8m5", "bbb002", "atc8m1", "atc8m2", "aaa031", "aae019", "aae036", "atc8m3", "aae219", "aae236"];
      const TS_POOL = { "tdla|#0": ["aae036__ts", "aae136__ts", "aae236__ts"] };
      const tsAll = (k, base) => base.concat(TS_POOL[k] || []);
      const tsCols = (k, base) => (TS_POOL[k] || []).filter(c => WB.colsOn(k, c, base));
      const tsFmt = (row, column) => { const v = row[String(column.property).slice(0, -4)]; return v ? String(v).replace("T", " ").slice(0, 19) : ""; };
      return { tdla, COLS, CW, zhOf, opts, zhLabel, fmtCol, tdlaLoad, tdlaReset,
        tdlaExport, tdlaProc, tdlaExportPl, tdlaProcPl, TDLA_COLS, tsAll, tsCols, tsFmt };
    },
  };
})();
