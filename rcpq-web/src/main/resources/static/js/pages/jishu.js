/* 基数申报工作台(W5 收尾波): 核对/确认×4 · 基数导入校验/提交 · 公积金上下限调整 · 未申报清单。
   对接 PKG_缴费基数 14 过程 + /wb/jishu 查询面。
   东软页码: tdcl(29) 导入 · tdcq(30) 社保核对 · tdcab(31) 医保 · tdcac(32) 公积金核对
   · tdch(33) 工伤核对 · tdcc(20) 上下限调整 · tdcd(21) 上下限审核 · 未申报弹层在核对页。 */
(() => {
  const { reactive, ref, computed, onMounted } = Vue;

  const LINES = [
    { key: "sb", label: "社保", hd: "社保缴费基数核对", qr: "社保缴费基数确认", page: "td/c/q 核对工作台 (30)", wsb: "社保未申报" },
    { key: "yb", label: "医保", hd: "医保缴费基数核对", qr: "医保缴费基数确认", page: "td/c/ab 核对工作台 (31)", wsb: "医保未申报" },
    { key: "gjj", label: "公积金", hd: "公积金缴费基数核对", qr: "公积金缴费基数确认", page: "td/c/ac 核对工作台 (32)", wsb: "公积金未申报" },
    { key: "gs", label: "工伤", hd: "工伤缴费基数核对", qr: "工伤缴费基数确认", page: "td/c/h 核对工作台 (33)", wsb: "工伤未申报" },
  ];
  const ST_LABEL = { "0": "未核对/被退回", "3": "已核对待确认", "1": "已确认" };

  WB.pages.jishu = {
    setup() {
      const api = window.WB.api;
      const tab = ref("hd");
      const rp = reactive({ aae001: "2026", aaa030: null, aaa020: null, busy: false,
                            aae002: "202607", msg: "", heads: [], districts: [], line: "sb" });
      const rows = ref([]);

      // ---- 核对/确认 ----
      async function hd() {
        if (!rp.aaa030 || !rp.aaa020) { ElementPlus.ElMessage.warning("先选户头与参保属地"); return; }
        const cur = LINES.find(l => l.key === rp.line);
        rp.busy = true;
        try {
          const r = await api.proc("PKG_缴费基数.PRC_" + cur.hd,
            { aae001: rp.aae001, aaa030: rp.aaa030, aaa020: rp.aaa020 });
          rp.msg = `核对完成: ${r.rows || 0} 行中标记 ${r.marked || 0} 行` + (r.skipped ? ` (${r.skipped})` : "");
          await load();
        } catch (e) { ElementPlus.ElMessage.error(e.message); } finally { rp.busy = false; }
      }
      async function qr() {
        const cur = LINES.find(l => l.key === rp.line);
        rp.busy = true;
        try {
          const r = await api.proc("PKG_缴费基数.PRC_" + cur.qr,
            { aae001: rp.aae001, aaa030: rp.aaa030, aaa020: rp.aaa020,
              aae002: rp.aae002, aae011: api.store.oper.aae011 });
          rp.msg = `确认完成: ${r.confirmed || 0} 行(基数落 TC90 + AA97 置'1')`;
          await load();
        } catch (e) { ElementPlus.ElMessage.error(e.message); } finally { rp.busy = false; }
      }
      async function load() {
        if (!rp.aaa030) return;
        const tag = api.seqTag(rp); // 单452 M16 窄化: 序号令牌(wb 直查链同卫)
        const v = await api.wb(`/jishu/aa97?aae001=${rp.aae001}&aaa030=${rp.aaa030}` +
          `&aaa020=${encodeURIComponent(rp.aaa020)}&line=${rp.line}`);
        if (api.isStale(rp, tag)) return; // 单452 硬序: stale 判置 await 返回体首行·丢弃不触回填
        rows.value = v || [];
      }
      // 单409w3(27): 旧 jsid_export「导出基数申报名单」(tdcq_cont.jsp:110·四核对工作台活键同族
      // tdcab:110/tdcac:113/tdch:109 connect): doExport 必录门「请校验必录项!」(tdcq_cont.js:222 半角)
      // →PRC_<险种>缴费基数核对 3 参重算→名册导出。旧 hql 列域含 aaa001(sb)/aaa005(yb)/aaa004+abp 族
      // (gjj 省 14 列)=/wb/jishu/aa97 行集未含→未随迁列如实申报(296 族·xls→CSV 收敛);
      // 行域=工作台行集 client 筛 aae214_x in('1','3')(旧 WHERE 核心可复现部)。
      const HD_FILENAME = { sb: "社保基数申报表", yb: "医保基数申报表", gjj: "公积金基数申报表", gs: "工伤基数申报表" };
      async function hdExp() {
        if (!rp.aaa030 || !rp.aaa020) { ElementPlus.ElMessage.warning("请校验必录项!"); return; }
        const cur = LINES.find(l => l.key === rp.line);
        rp.busy = true;
        try {
          await api.proc("PKG_缴费基数.PRC_" + cur.hd,
            { aae001: rp.aae001, aaa030: rp.aaa030, aaa020: rp.aaa020 });
          await load();
          const stCol = { sb: "aae214_1", yb: "aae214_2", gjj: "aae214_3", gs: "aae214_4" }[rp.line];
          const baseCol = { sb: "aaa301_1", yb: "aaa302_1", gjj: "aaa303_1", gs: "aaa305_1" }[rp.line];
          const list = rows.value.filter(r => ["1", "3"].includes(String(r[stCol] ?? "")));
          if (!list.length) {
            ElementPlus.ElMessage.warning("无可导出数据，请重新设置查询条件后再导出"); // lemis/rpc.js:767-773 逐字
            return;
          }
          const out = list.map((r, i) => ({ xh: i + 1, aac003: r.aac003, aac002: r.aac002, js: r[baseCol] }));
          api.csvDownload(out, ["xh", "aac003", "aac002", "js"],
            ["序号", "姓名", "公民身份证号", "申报基数"], HD_FILENAME[rp.line] + ".csv");
        } catch (e) { ElementPlus.ElMessage.error(e.message); } finally { rp.busy = false; }
      }
      function hdGridExp() { // 单409w3(27·toolbar 支): 旧 tdcq_cont.jsp:102 网格 toolbar export=1(四核对工作台同族 tdcab:102/tdcac:106/tdch:102·unieap ExportManager→lemis 定制 rpc export CSV)→新: 工作台网格 7 列客户端 CSV(承载形变: 旧四页=新 hd 单工作台 line 参数化; xls→CSV 收敛 295/323 族·文件名 export.csv 默认)
        if (!rows.value.length) {
          ElementPlus.ElMessage.warning("无可导出数据，请重新设置查询条件后再导出"); // lemis/rpc.js:767-773 逐字
          return;
        }
        const stCol = { sb: "aae214_1", yb: "aae214_2", gjj: "aae214_3", gs: "aae214_4" }[rp.line];
        const baseCol = { sb: "aaa301_1", yb: "aaa302_1", gjj: "aaa303_1", gs: "aaa305_1" }[rp.line];
        const out = rows.value.map(r => ({
          aac003: r.aac003, aac002: r.aac002, hd: stLabel(r[stCol] ?? r.aae214_1),
          js: r[baseCol] ?? r.aaa300, aaa300: r.aaa300, atb930: r.atb930, aab004: r.aab004 }));
        api.csvDownload(out, ["aac003", "aac002", "hd", "js", "aaa300", "atb930", "aab004"],
          ["姓名", "身份证号", "核对状态", "申报基数", "上年月均工资", "结算单元", "单位"]); // 网格列 label 同款
      }
      function hdReset() { // 单409w4(M族·27 面 4 行): 旧 jsid_reset(tdcq_cont.jsp:85·四核对工作台同族 tdcab:85/tdcac:85/tdch:85)→doReset(tdcq_cont.js:106-110 同族 tdcab:105-109/tdcac:104-108/tdch:104-108)=doClearAa03(:34-39 户头清+aa97Store_1 reset+网格置空)+jsid_form.reset()+jsid_aae001.setValue(aae002_=当前年 :1 dateFormat(getCurrentDBTime,'yyyy'))→新: 共享条件域恢复(年=当前年/户头/属地清·aae002_1 社保生效月份旧无 page_init 预置=初值空→rp.aae002="")+rows=[](网格置空忠实); 险种 line=新工作台参数(旧四页各自固化无此域)不动·atc90p 人员状态域新面未随迁=缺域候用户
        rp.aae001 = String(new Date().getFullYear());
        rp.aaa030 = null; rp.aaa020 = null; rp.aae002 = "";
        rows.value = [];
      }

      // ---- 核对名单弹窗(单549 T8·#23/#26) ----
      // 旧 tdcq hd 四名单键形貌(539 census R9·probe549_legacy 三证定谳): jsid_view(超上下限
      // #24 display:none 自隐)/jsid_view1(未申报 #25·同链已由 wsb 页签承载=PROC PRC_社保未申报
      // Jishu5WsbCases.kt:190 同名同参+/jishu/dw+/jishu/gr 三链全通·列域面差承载形变申报不搬)
      // 两键本单不搬申报; jsid_vhd(#23)/jsid_view2(#26) 活键三证照搬如下。
      const vw = reactive({ v5: false, v5rows: [], v3: false, v3rows: [] });
      async function vw5Open() { // 单549(#23): 旧 jsid_vhd(tdcq_cont.jsp:83 label=查看基数确认名单（无误后点击基数确认）全角括号·probe549_legacy C3 vis=True)→doView4(tdcq_cont.js:199-220·607 勘微①函数体内锚重拍勘正): jsid_form.validate() 门「请校验必录项！」(:217 全角！)→DialogUtil.showDialog tdcq_dialog_view5.jsp title=基数确认名单(:206) dialogData{aae001,aaa030,aaa020}→弹窗 page_init 即 doQuery(tdcq_dialog_view5.js:14-23 con= aae214_1 in ('1','3') and aaa100/aaa030/aae001 order by aaa001 pageSize=100 REQ-baff55c78bf84c7097a4329af8217dc6)→onComplete doQuery→新: 门同文案→api.iquery 复合承载(__in+等值+sort·QueryExecutor __in 通道桥单120·旧 con 逐项对位)→el-dialog(title verbatim·列 2 列 label=aa97Store_view5.ds.js metaData 权威直证: aaa301=社保调整前缴费基数/aaa301_1=社保单位申报缴费基数; 弹窗内 TitlePane title=社保与医保基数不符(jsp:24)作分组标题)
        if (!rp.aaa030 || !rp.aaa020) { ElementPlus.ElMessage.warning("请校验必录项！"); return; }
        rp.busy = true;
        try {
          const r = await api.iquery("REQ-baff55c78bf84c7097a4329af8217dc6", {
            store: "aa97Store_view5", aae214_1__in: "1,3", aaa100: rp.aaa020,
            aaa030: rp.aaa030, aae001: rp.aae001, sort: "aaa001", order: "asc",
            page: "1", pageSize: "100" });
          vw.v5rows = (r && r.rows) || []; vw.v5 = true;
        } catch (e) { ElementPlus.ElMessage.error(e.message); } finally { rp.busy = false; }
      }
      async function vw3Open() { // 单549(#26): 旧 jsid_view2(tdcq_cont.jsp:108 label=查看未生效·probe549_legacy C3 vis=True)→doView2(tdcq_cont.js:155-176·607 勘微①函数体内锚重拍勘正): validate 门「请校验必录项！」(:173)→DialogUtil.showDialog tdcq_dialog_view3.jsp title=未生效基数名单(:162)→弹窗 doQuery(tdcq_dialog_view3.js:14-23 con= aae214_1 in ('0') and aaa301_1>0 and aaa100/aaa030/aae001 order by aaa001 pageSize=100 REQ-02d53b42e9e34e939c8b1ffda9227b1d)→新: api.iquery(__in+__fx gt 固定过滤组承载 aaa301_1>0·等值三件同上)→el-dialog 列 5 列 label=aa97Store_view3.ds.js 权威: aac002=公民身份号码/aaa001=社保个人编号/atc90p=社保状态(codelist ATC90P·jsp:33 lemis_codelist_atc90p 实锚)/aaa301=保险征缴社保缴费基数/aaa301_1=单位申报社保缴费基数
        if (!rp.aaa030 || !rp.aaa020) { ElementPlus.ElMessage.warning("请校验必录项！"); return; }
        rp.busy = true;
        try {
          const r = await api.iquery("REQ-02d53b42e9e34e939c8b1ffda9227b1d", {
            store: "aa97Store_view3", aae214_1__in: "0",
            __fx: JSON.stringify([{ c: "aaa301_1", o: "gt", v: "0" }]),
            aaa100: rp.aaa020, aaa030: rp.aaa030, aae001: rp.aae001,
            sort: "aaa001", order: "asc", page: "1", pageSize: "100" });
          vw.v3rows = (r && r.rows) || []; vw.v3 = true;
        } catch (e) { ElementPlus.ElMessage.error(e.message); } finally { rp.busy = false; }
      }

      // ---- 导入校验/提交 ----
      const imp = reactive({ ace100: null, rows: [], ts: false }); // ts=单475 批2 可选时刻列开关(会话级·固定栅无面板)
      async function loadBp() {
        if (!imp.ace100) { ElementPlus.ElMessage.warning("先选/输入批次号"); return; }
        imp.rows = (await api.wb("/jishu/bp?ace100=" + imp.ace100)) || [];
      }
      async function impCheck() {
        rp.busy = true;
        try {
          const r = await api.proc("PKG_缴费基数.PRC_基数导入校验", { ace100: imp.ace100, aae001: rp.aae001 });
          rp.msg = r.errMsg; await loadBp();
        } catch (e) { ElementPlus.ElMessage.error(e.message); } finally { rp.busy = false; }
      }
      async function impCommit() {
        rp.busy = true;
        try {
          const r = await api.proc("PKG_缴费基数.PRC_基数导入提交",
            { ace100: imp.ace100, aae011: api.store.oper.aae011 });
          rp.msg = r.errMsg; await loadBp();
        } catch (e) { ElementPlus.ElMessage.error(e.message); } finally { rp.busy = false; }
      }
      async function loadBatches() {
        try { imp.batches = (await api.wb("/jishu/batches")) || []; } catch (e) { imp.batches = []; }
      }
      function impExp() { // 单409w3(28): 旧 tdcl_cont.jsp:142 toolbar export=1(主网格 AA97 基数面→unieap ExportManager→lemis rpc export CSV)→新: 批次行网格(AA97_BP)客户端 CSV·网格承载形变申报(named 导出键族 id_export display:none :49/connect 注释 :29=旧死键·勘微入回执)
        if (!(imp.rows || []).length) {
          ElementPlus.ElMessage.warning("无可导出数据，请重新设置查询条件后再导出"); // lemis/rpc.js:767-773 逐字
          return;
        }
        const cols = ["id", "aac003", "aac002", "aae001", "aaa301_1", "aaa302_1", "aaa302_2",
          "aaa303_1", "aaa303_2", "aaa305_1", "aaa305_2", "ace10a", "ace10b"];
        const titles = ["行号", "姓名", "身份证号", "调整年度", "社保申报", "省医保", "市医保",
          "省公积金", "市公积金", "省工伤", "市工伤", "状态", "原因"]; // 网格列 label 同款
        api.csvDownload(imp.rows, cols, titles, "基数批次行.csv");
      }
      function impReset() { // 单409w4(M族·28 面): 旧 jsid_reset(tdcl_cont.jsp:102)→doReset(tdcl_cont.js:320-324)=jsid_form.reset()+jsid_aae001.setValue(aae001_=当前年 :12 dateFormat(getCurrentDBTime,'yyyy'))→新: 批次域清(新导入通道承载形变·旧 form_1 无 ace100)+共享年域恢复当前年(旧 jsid_aae001 同义·rp 共享域承载形变); imp.rows 留=旧网格不动忠实; 旧 form_1 其余查询域 aaa030/aaa100/aaa110/aaa120/aac002/aac003/atb930 新 imp 面未随迁=40 账②缺域候用户
        imp.ace100 = null;
        rp.aae001 = String(new Date().getFullYear());
      }

      // ---- 上下限 ----
      const sx = reactive({ atb930: null, ace100: null, rows: [], audits: [], aae114: "", rejectReason: "", sel: [], ts: false }); // ts=单475 批2 同上
      async function sxTemplate() {
        rp.busy = true;
        try {
          const r = await api.proc("PKG_缴费基数.PRC_公积金基数上下限模板", { atb930: sx.atb930 });
          rp.msg = `模板生成: ${r.generated || 0} 行(TC0A_BP01, 导出弹窗属旧系统 Excel 面)`; await loadSxBp();
        } catch (e) { ElementPlus.ElMessage.error(e.message); } finally { rp.busy = false; }
      }
      async function loadSxBp() {
        if (sx.ace100) sx.rows = (await api.wb("/jishu/tc0a_bp?ace100=" + sx.ace100)) || [];
      }
      async function sxCheck() {
        rp.busy = true;
        try {
          const r = await api.proc("PKG_缴费基数.PRC_公积金基数上下限调整校验", { ace100: sx.ace100 });
          rp.msg = r.errMsg; await loadSxBp();
        } catch (e) { ElementPlus.ElMessage.error(e.message); } finally { rp.busy = false; }
      }
      async function sxCommit() {
        rp.busy = true;
        try {
          const r = await api.proc("PKG_缴费基数.PRC_公积金基数上下限调整提交",
            { ace100: sx.ace100, aae011: api.store.oper.aae011 });
          rp.msg = r.errMsg; await loadSxBp(); await loadAudit();
        } catch (e) { ElementPlus.ElMessage.error(e.message); } finally { rp.busy = false; }
      }
      async function loadAudit() {
        const q = new URLSearchParams();
        if (sx.aae002) q.set("aae002", sx.aae002);
        if (sx.aae114) q.set("aae114", sx.aae114);
        sx.audits = (await api.wb("/jishu/tc0a?" + q.toString())) || [];
      }
      async function audit(flag) {
        if (!sx.sel.length) { ElementPlus.ElMessage.warning("先勾选待审行"); return; }
        const ids = sx.sel.map(r => r.atc0a0).join(",");
        rp.busy = true;
        try {
          const r = await api.proc("PKG_缴费基数.PRC_公积金基数上下限调整审核",
            { atc0a0: ids, flag, aae011: api.store.oper.aae011, aae013: sx.rejectReason });
          rp.msg = r.errMsg; await loadAudit();
        } catch (e) { ElementPlus.ElMessage.error(e.message); } finally { rp.busy = false; }
      }
      function sxBpExp() { // 单409w3(29): 旧 tdcc_cont.jsp:108 toolbar export=1(上下限调整批次网格→lemis rpc export CSV)→新: 批次行(TC0A_BP)客户端 CSV
        if (!(sx.rows || []).length) {
          ElementPlus.ElMessage.warning("无可导出数据，请重新设置查询条件后再导出"); // lemis/rpc.js:767-773 逐字
          return;
        }
        const cols = ["id", "aac003", "aaa303_1", "aaa303_2", "atc0a1", "atc0a2", "atc0a3",
          "abp00d", "abp00e", "ace10a", "ace10b"];
        const titles = ["行号", "姓名", "原基数", "调整后", "补缴", "起", "止", "单位月缴", "个人月缴", "状态", "原因"]; // 网格列 label 同款
        api.csvDownload(sx.rows, cols, titles, "公积金上下限批次行.csv");
      }
      function sxAuditExp() { // 单409w3(29): 旧 tdcd_cont.jsp:143 toolbar export=1(审核网格→lemis rpc export CSV)→新: 审核台(TC0A)客户端 CSV
        if (!(sx.audits || []).length) {
          ElementPlus.ElMessage.warning("无可导出数据，请重新设置查询条件后再导出"); // lemis/rpc.js:767-773 逐字
          return;
        }
        const cols = ["atc0a0", "aae002", "aac003", "aaa303", "aaa303_1", "atc0a1",
          "abp00d", "abp00e", "aae114", "aae113"];
        const titles = ["主键", "调整年月", "姓名", "原基数", "调整后", "补缴", "单位月缴", "个人月缴", "审核", "驳回原因"]; // 网格列 label 同款
        api.csvDownload(sx.audits, cols, titles, "公积金上下限审核.csv");
      }
      function sxClear() { // 单409w4(M族·29 面①): 旧 btn_reset「清空」(tdcc_cont.jsp:78)→resetForm(tdcc_cont.js:14-20)=tc0aStore reset+addRow({})+form_1 重绑+aae036_b/e=当前DB时间(:12-13 同款 page_init)→新: 查询域恢复空(旧 form_1 域 aac002/aac003/atb930/atb931/aae036_b/e→新承载 atb930+批次域; 其余未随迁=缺域候用户); sx.rows 留=旧网格不动忠实
        sx.atb930 = null; sx.ace100 = null;
      }
      function sxReset() { // 单409w4(M族·29 面②): 旧 btn_reset「重置」(tdcd_cont.jsp:111)→resetForm(tdcd_cont.js:36-44)=tc0aStore reset+addRow({})+form_1 重绑+tc0aStore_1 reset+grid_1 置空+aae036_b/e=当前DB时间+doClearAa03(:27-33)→新: 审核台查询域清(旧 form_1 域 aaa030/aaa020/aac002/aac003/aae002/aae013/aae114/atb931/atc0a1/aae036_b/e→新承载 aae002/aae114/aae013 驳回原因=rejectReason)+audits=[](grid_1 置空忠实)+sel=[](勾选随网格清); 旧 aaa030 户头(doClearAa03)等域新面未随迁=缺域候用户; 批次域 sx.ace100=tdcc form_1 域不动忠实
        sx.aae002 = ""; sx.aae114 = ""; sx.rejectReason = "";
        sx.audits = []; sx.sel = [];
      }
      async function sxDel() { // 单549 T8(#39): 旧 btn_del(tdcc_cont.jsp:110 grid_1 toolbar label=删除·probe549_legacy C4 vis=True+grid_1 selectType:multiple :81)→doDel(tdcc_cont.js:62-95): 多选门(:91-92「请至少选择一条数据!」半角! repr 直证)→confirm「请确认是否删除选中信息?」(:66 半角? repr 直证)→循环审核门 getCountByHql("select count(*) from TC0A  WHERE aae114='1' and atc0a0 = "+atc0a0)(:71)→「被选中的信息有的已审核通过，无法批量删除!」(:74 全角，+半角! repr 直证)→deleteSelectedRows+REQ-e5f86c34651a49168cf82ea00971509a save(:78-80)→「保存成功!」(:81)→doQuery 刷新→新: 同门序→api.interaction POST rows __state:"deleted" 按主键(fees.js:485 同款物理删忠实·TC0A 无逻辑删标记列 42 列双端实测=607 勘微②勘正·铁律8 改造清单候选不顺手改)→审核门承载=选中行 aae114 行集快照值检查(/jishu/tc0a 27 列含 aae114·旧=删除时逐行查库·并发窗口防御弱化=548 aDoConfirm client 行数据同形承载·如实申报)→loadAudit() 刷新
        if (!sx.sel.length) { ElementPlus.ElMessage.warning("请至少选择一条数据!"); return; }
        try {
          await ElementPlus.ElMessageBox.confirm("请确认是否删除选中信息?", "提示", { type: "warning" });
        } catch (e) { return; }
        if (sx.sel.some(r => String(r.aae114) === "1")) {
          ElementPlus.ElMessage.warning("被选中的信息有的已审核通过，无法批量删除!");
          return;
        }
        rp.busy = true;
        try {
          await api.interaction("REQ-e5f86c34651a49168cf82ea00971509a", {
            store: "tc0aStore_1", aae011: api.store.oper.aae011,
            rows: sx.sel.map(r => ({ __state: "deleted", atc0a0: r.atc0a0 })) });
          ElementPlus.ElMessage.success("保存成功!");
          await loadAudit();
        } catch (e) { ElementPlus.ElMessage.error(e.message); } finally { rp.busy = false; }
      }

      // ---- 未申报 ----
      const wsb = reactive({ line: "gjj", rows: [], detail: [], cur: null });
      async function wsbGen() {
        const cur = LINES.find(l => l.key === wsb.line);
        rp.busy = true;
        try {
          await api.proc("PKG_缴费基数.PRC_" + cur.wsb,
            { aae001: rp.aae001, aaa030: rp.aaa030, aaa020: rp.aaa020 });
          await wsbLoad();
        } catch (e) { ElementPlus.ElMessage.error(e.message); } finally { rp.busy = false; }
      }
      async function wsbLoad() {
        wsb.rows = (await api.wb(`/jishu/dw?aae001=${rp.aae001}&aaa030=${rp.aaa030}` +
          `&aaa020=${encodeURIComponent(rp.aaa020)}&line=${wsb.line}`)) || [];
      }
      async function wsbDetail(row) {
        wsb.cur = row;
        wsb.detail = (await api.wb("/jishu/gr?fid=" + row.fid)) || [];
      }

      // ── 码表接线(单468 批7·直查尺 hit: tc0a atc0a1 补缴值域⊆ATC0A1 键域→接线·旧锚 grid
      //    tdcc_cont.jsp:93 lemis_codelist_atc0a1 亲读, tdcd:129@dstatus 错配锚不采;
      //    aa97_gr bxzt⊆ATC90P 键域→接线·旧锚 4 view2@lemis_codelist_atc90p;
      //    ATC0A1 新类=PG+Oracle 备份库 aa10 双侧 2 行全同 2026-12-19·ATC90P 已在册) ──
      const JISHU_CODEFMT = { atc0a1: "ATC0A1", bxzt: "ATC90P", atc90p: "ATC90P" }; // atc90p=单549 view3 弹窗列(旧锚 tdcq_dialog_view3.jsp:33 lemis_codelist_atc90p·同族 ATC90P 已在册)
      const JISHU_MAPS = {};
      for (const f in JISHU_CODEFMT) JISHU_MAPS[f] = reactive({});
      async function loadJishuCodes() { // AA10 正本拉取(逐族成功才覆写·失败保原码直显·批4 同形)
        const _maps = JISHU_MAPS; for (const f in _maps) WB.codeFmt[f] = _maps[f]; // 先注册后填(r6 课·批7 同族自纠): 首渲读 reactive proxy 建 get 依赖, 键填触发重渲自动翻——尾行注册形=自动载入早于拉取完成即 raw 定格
        const cats = [...new Set(Object.values(JISHU_CODEFMT))];
        for (const cat of cats) {
          try {
            const rows = await api.wb("/codes?category=" + encodeURIComponent(cat));
            if (!rows || !rows.length) continue;
            for (const r of rows)
              for (const f in JISHU_CODEFMT) {
                if (JISHU_CODEFMT[f] !== cat) continue;
                JISHU_MAPS[f][String(r.aaa102)] = r.aaa103;
              }
          } catch (e) { /* 拉取失败: 原码直显 */ }
        }
      }
      const fmtCol = (row, column, cellValue) => WB.fmtCell(column.property, cellValue);

      onMounted(async () => {
        loadJishuCodes();
        loadBatches();
        try {
          rp.heads = (await api.wb("/aaa030s")) || [];
          rp.districts = (await api.wb("/districts")) || [];
        } catch (e) { /* 保底手输 */ }
      });

      const stLabel = s => ST_LABEL[s] || (s || "未校验");
      // 单475 批2 可选时刻列: 行源批次表全行 ISO T 串→tsFmt 剥 T 取 19 位(批1 同形)
      const tsFmt = (row, column) => { const v = row[String(column.property).slice(0, -4)]; return v ? String(v).replace("T", " ").slice(0, 19) : ""; };
      return { api, tab, rp, rows, LINES, hd, qr, load, hdExp, hdGridExp, hdReset, vw, vw5Open, vw3Open, stLabel, fmtCol, tsFmt, zh: WB.zh,
               imp, loadBp, impCheck, impCommit, loadBatches, impExp, impReset,
               sx, sxTemplate, loadSxBp, sxCheck, sxCommit, loadAudit, audit, sxBpExp, sxAuditExp, sxClear, sxReset, sxDel,
               wsb, wsbGen, wsbLoad, wsbDetail };
    },
    template: `
    <div class="page">
      <el-form inline @submit.prevent>
        <el-form-item label="调整年度"><el-input v-model="rp.aae001" style="width:90px"/></el-form-item>
        <el-form-item required label="户头">
          <el-select v-model="rp.aaa030" filterable clearable style="width:240px" placeholder="AAA030 户头">
            <el-option v-for="h in rp.heads" :key="h.aaa030" :value="h.aaa030"
                       :label="h.aaa030 + ' ' + (h.aaa031 || '')"/>
          </el-select>
        </el-form-item>
        <el-form-item required label="参保属地">
          <el-select v-model="rp.aaa020" filterable clearable style="width:180px" placeholder="区划">
            <el-option v-for="d in rp.districts" :key="d.id" :value="d.id" :label="(d.label || '') + ' ' + d.id"/>
          </el-select>
        </el-form-item>
      </el-form>
      <el-tabs v-model="tab">
        <el-tab-pane label="核对 / 确认×4" name="hd">
          <el-form inline @submit.prevent>
            <el-form-item label="险种">
              <el-radio-group v-model="rp.line">
                <el-radio-button v-for="l in LINES" :key="l.key" :value="l.key">{{ l.label }}</el-radio-button>
              </el-radio-group>
            </el-form-item>
            <el-form-item label="确认生效年月"><el-input v-model="rp.aae002" style="width:100px"/></el-form-item>
            <el-form-item>
              <wb-dsf-tip :menu="'员工异动/补退费管理'" :page="LINES.find(l => l.key === rp.line).page"
                area="缴费基数核对" btn="核对" note="资格判定(SYSDATE 年度窗口)+申报基数核对, AAE214 置 3/0">
                <el-button type="primary" :loading="rp.busy" @click="hd">核对</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip :menu="'员工异动/补退费管理'" :page="LINES.find(l => l.key === rp.line).page"
                area="缴费基数核对" btn="确认" note="基数落 TC90 + AA97 置'1'+经办件套; 仅对 AAE214='3' 行生效">
                <el-button type="success" :loading="rp.busy" @click="qr">确认</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip :menu="'员工异动/补退费管理'" :page="LINES.find(l => l.key === rp.line).page"
                area="缴费基数核对" btn="导出基数申报名单"
                note="旧 jsid_export(tdcq_cont.jsp:110·四核对工作台活键同族 tdcab:110/tdcac:113/tdch): doExport(tdcq_cont.js:221-253) 必录门「请校验必录项!」:222 半角→PRC_<险种>缴费基数核对 3 参重算→名册 xls; 旧 hql 列域含 aaa001/aaa004/aaa005/abp 族=/wb/jishu/aa97 行集未含→未随迁列申报(296 族·xls→CSV 收敛); 新: 同 proc 重算+工作台行集筛 aae214 in('1','3') 4 列 CSV(文件名=旧 verbatim 社保/医保/公积金/工伤基数申报表)">
                <el-button type="success" plain @click="hdExp">导出基数申报名单</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip :menu="'员工异动/补退费管理'" :page="LINES.find(l => l.key === rp.line).page"
                area="缴费基数核对" btn="网格导出"
                note="东软: tdcq_cont.jsp:102 网格 toolbar export=1(四核对工作台同族 tdcab:102/tdcac:106/tdch:102·unieap ExportManager→lemis 定制 rpc /ria_pojo.do?method=export→LemisGridExportMgr CSV)→新: 工作台网格 7 列客户端 CSV(承载形变: 旧四页=新 hd 单工作台 line 参数化·xls→CSV 收敛 295/323 族·文件名 export.csv)">
                <el-button type="success" plain @click="hdGridExp">网格导出</el-button>
              </wb-dsf-tip>
              <el-button @click="load">查询</el-button>
              <wb-dsf-tip :menu="'员工异动/补退费管理'" :page="LINES.find(l => l.key === rp.line).page"
                area="缴费基数核对" btn="重置"
                note="旧 jsid_reset(tdcq_cont.jsp:85·四核对工作台同族 tdcab:85/tdcac:85/tdch:85): doReset(tdcq_cont.js:106-110)=doClearAa03 户头清+网格置空+form reset+年恢复当前年(aae002_=dateFormat(getCurrentDBTime,'yyyy') :1)→新: 年=当前年/户头/属地/生效月份清+网格清(承载形变: 旧四页各自表单=新共享条件域·险种 line 为新工作台参数不动)">
                <el-button @click="hdReset">重置</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip :menu="'员工异动/补退费管理'" :page="LINES.find(l => l.key === rp.line).page"
                area="缴费基数核对" btn="查看基数确认名单（无误后点击基数确认）"
                note="旧 jsid_vhd(tdcq_cont.jsp:83·四核对工作台同族 tdcab:83/tdcac:83/tdch:83·单549 #23): doView4(tdcq_cont.js:199-220·607 勘微①勘正) validate 门→DialogUtil.showDialog view5.jsp title=基数确认名单:206→弹窗即查 con= aae214_1 in ('1','3') and aaa100/aaa030/aae001 order by aaa001 pageSize=100(REQ-baff55c7)→新: 同门同弹(api.iquery __in+等值复合承载·桥单120 __in 通道)·2 列 label=ds.js 权威">
                <el-button type="success" plain @click="vw5Open">基数确认名单</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip :menu="'员工异动/补退费管理'" :page="LINES.find(l => l.key === rp.line).page"
                area="缴费基数核对" btn="查看未生效"
                note="旧 jsid_view2(tdcq_cont.jsp:108·四核对工作台同族 tdcab:108/tdcac:108/tdch:108·单549 #26): doView2(tdcq_cont.js:155-176·607 勘微①勘正) validate 门→DialogUtil.showDialog view3.jsp title=未生效基数名单:162→弹窗即查 con= aae214_1 in ('0') and aaa301_1>0 and aaa100/aaa030/aae001 order by aaa001(REQ-02d53b42)→新: 同门同弹(api.iquery __in+__fx gt 承载)·5 列 label=ds.js 权威·同族三键 jsid_view(超上下限 display:none 自隐)/jsid_view1(未申报=wsb 页签已承载)不搬申报">
                <el-button type="success" plain @click="vw3Open">未生效名单</el-button>
              </wb-dsf-tip>
            </el-form-item>
          </el-form>
          <div v-if="rp.msg" class="kv">{{ rp.msg }}</div>
          <wb-cols-panel v-if="!legacyOn()" :k="'jishu|hd#0'" :all="['aac003','aac002','aaa300','atb930','aab004']"></wb-cols-panel>
          <el-table v-if="!legSwap('jishu|hd', 0)" :data="rows" size="small" border :height="tH(340)">
            <el-table-column prop="aac003" label="姓名" width="90"/>
            <el-table-column prop="aac002" label="身份证号" width="170"/>
            <el-table-column label="核对状态" width="120">
              <template #default="{ row }">{{ stLabel(row.aae214_1 || row.aae214_2 || row.aae214_3 || row.aae214_4) }}</template>
            </el-table-column>
            <el-table-column label="申报基数" width="110">
              <template #default="{ row }">{{ row.aaa301_1 ?? row.aaa302_1 ?? row.aaa303_1 ?? row.aaa305_1 ?? '—' }}</template>
            </el-table-column>
            <el-table-column prop="aaa300" label="上年月均工资" width="120"/>
            <el-table-column prop="atb930" label="结算单元" width="100"/>
            <el-table-column prop="aab004" label="单位" min-width="180"/>
          </el-table>
          <wb-legacy-table v-if="legSwap('jishu|hd', 0)" :face="'jishu|hd'" :ti="0" :rows="rows" :height="tH(340)"></wb-legacy-table>
        </el-tab-pane>

        <el-tab-pane label="基数导入" name="imp">
          <el-form inline @submit.prevent>
            <el-form-item label="批次">
              <el-select v-model="imp.ace100" filterable clearable style="width:200px" @change="loadBp">
                <el-option v-for="b in (imp.batches || [])" :key="b.ace100" :value="b.ace100"
                  :label="b.ace100 + ' (' + (b.n || 0) + '行 过' + (b.ok3 || 0) + ' 败' + (b.ng2 || 0) + ' 提' + (b.ok1 || 0) + ')'"/>
              </el-select>
              <el-input v-model="imp.ace100" placeholder="或手输批次号" style="width:140px;margin-left:8px"/>
            </el-form-item>
            <el-form-item>
              <wb-dsf-tip menu="员工异动/补退费管理" page="td/c/l 基数导入工作台 (29)" area="导入批次" btn="校验"
                note="Excel 导入面(lemis.imp)属旧系统; 本页消费其产物 AA97_BP(ACE100 批次)">
                <el-button type="primary" :loading="rp.busy" @click="impCheck">校验</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="员工异动/补退费管理" page="td/c/l 基数导入工作台 (29)" area="导入批次" btn="提交"
                note="AA97 落库(属地择一)+AA97_BP 置'1'; UK 命中走 UPDATE(已确认线 AAE214=1 不覆写)">
                <el-button type="success" :loading="rp.busy" @click="impCommit">提交</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="员工异动/补退费管理" page="td/c/l 基数导入工作台 (29)" area="导入批次" btn="网格导出"
                note="东软: tdcl_cont.jsp:142 toolbar export=1(主网格 AA97 基数面→unieap ExportManager→lemis 定制 rpc export CSV)→新: 批次行网格(AA97_BP)客户端 CSV(网格承载形变申报·named 导出键 id_export=旧死键: display:none tdcl_cont.js:49+connect 注释 :29·勘微入回执)">
                <el-button @click="impExp">网格导出</el-button>
              </wb-dsf-tip>
              <el-button @click="loadBp">查询批次行</el-button>
              <wb-dsf-tip menu="员工异动/补退费管理" page="td/c/l 基数导入工作台 (29)" area="导入批次" btn="重置"
                note="旧 jsid_reset(tdcl_cont.jsp:102): doReset(tdcl_cont.js:320-324)=form reset+年恢复当前年(aae001_=dateFormat(getCurrentDBTime,'yyyy') :12)→新: 批次域清+共享年域恢复当前年(旧 form_1 其余查询域 aaa030/aaa100/aaa110/aaa120/aac002/aac003/atb930 新面未随迁=缺域候用户·网格不动忠实)">
                <el-button @click="impReset">重置</el-button>
              </wb-dsf-tip>
            </el-form-item>
            <el-checkbox v-model="imp.ts" style="margin-left:10px">时刻列</el-checkbox><!-- 单475 批2 最小开关(固定栅无面板·会话级) -->
          </el-form>
          <div v-if="rp.msg" class="kv">{{ rp.msg }}</div>
          <el-table :data="imp.rows" size="small" border :height="tH(340)">
            <el-table-column prop="id" label="行号" width="70"/>
            <el-table-column prop="aac003" label="姓名" width="90"/>
            <el-table-column prop="aac002" label="身份证号" width="170"/>
            <el-table-column prop="aae001" label="调整年度" width="90"/>
            <el-table-column prop="aaa301_1" label="社保申报" width="90"/>
            <el-table-column prop="aaa302_1" label="省医保" width="80"/>
            <el-table-column prop="aaa302_2" label="市医保" width="80"/>
            <el-table-column prop="aaa303_1" label="省公积金" width="85"/>
            <el-table-column prop="aaa303_2" label="市公积金" width="85"/>
            <el-table-column prop="aaa305_1" label="省工伤" width="80"/>
            <el-table-column prop="aaa305_2" label="市工伤" width="80"/>
            <el-table-column label="状态" width="90">
              <template #default="{ row }">{{ { '3': '校验过', '2': '校验失败', '1': '已提交', '0': '提交失败' }[row.ace10a] || '未校验' }}</template>
            </el-table-column>
            <el-table-column prop="ace10b" label="原因" min-width="220"/>
            <!-- 单475 批2 可选时刻列: 行源=/jishu/bp 只读扩列后行带 aae036(aa97_bp 146378/146378 全非空·ISO T 串)·固定栅最小开关形;
                 aae236_1-4 不落(aa97_bp 无 aae236_% 列=information_schema 实拍·b1 账 wire=aa97 主表非 UI 真通路=勘正候裁) -->
            <el-table-column v-if="imp.ts" prop="aae036__ts" min-width="150" show-overflow-tooltip :label="zh('aae036__ts')" :formatter="tsFmt"/>
          </el-table>
        </el-tab-pane>

        <el-tab-pane label="公积金上下限" name="sx">
          <el-form inline @submit.prevent>
            <el-form-item label="结算单元 ATB930"><el-input v-model.number="sx.atb930" style="width:120px"/></el-form-item>
            <el-form-item>
              <wb-dsf-tip menu="员工异动/补退费管理" page="td/c/c 上下限调整 (20)" area="模板" btn="生成模板"
                note="AA98 省市现窗×TC90 候选出窗员工→TC0A_BP01(导出弹窗属旧系统 Excel 面)">
                <el-button @click="sxTemplate">生成模板</el-button>
              </wb-dsf-tip>
            </el-form-item>
            <el-form-item label="批次"><el-input v-model.number="sx.ace100" style="width:130px"/></el-form-item>
            <el-form-item>
              <wb-dsf-tip menu="员工异动/补退费管理" page="td/c/c 上下限调整 (20)" area="导入批次" btn="校验/提交"
                note="校验: 比例{12,7}整数段+补缴三查+只查省限出窗; 提交: TC0A 落库+UK 命中 UPDATE(已审不覆写)">
                <el-button type="primary" :loading="rp.busy" @click="sxCheck">校验</el-button>
                <el-button type="success" :loading="rp.busy" @click="sxCommit">提交</el-button>
                <el-button @click="loadSxBp">查询批次行</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="员工异动/补退费管理" page="td/c/c 上下限调整 (20)" area="导入批次" btn="网格导出"
                note="东软: tdcc_cont.jsp:108 toolbar export=1(调整批次网格→unieap ExportManager→lemis 定制 rpc export CSV)→新: 批次行(TC0A_BP)客户端 CSV(409w3 补·29 面 fix 族)">
                <el-button @click="sxBpExp">网格导出</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="员工异动/补退费管理" page="td/c/c 上下限调整 (20)" area="查询条件" btn="清空"
                note="旧 btn_reset「清空」(tdcc_cont.jsp:78): resetForm(tdcc_cont.js:14-20)=tc0aStore reset+addRow({})+form_1 重绑+起止时间恢复当前(:12-13)→新: 结算单元/批次域清(旧 form_1 其余域 aac002/aac003/atb931/aae036_b/e 新面未随迁=缺域候用户·网格不动忠实)">
                <el-button @click="sxClear">清空</el-button>
              </wb-dsf-tip>
            </el-form-item>
            <el-checkbox v-model="sx.ts" style="margin-left:10px">时刻列</el-checkbox><!-- 单475 批2 最小开关(固定栅无面板·会话级) -->
          </el-form>
          <div v-if="rp.msg" class="kv">{{ rp.msg }}</div>
          <el-table :data="sx.rows" size="small" border :height="tH(340)">
            <el-table-column prop="id" label="行号" width="70"/>
            <el-table-column prop="aac003" label="姓名" width="90"/>
            <el-table-column prop="aaa303_1" label="原基数" width="90"/>
            <el-table-column prop="aaa303_2" label="调整后" width="90"/>
            <!-- 批7 码表接线: 列注置列外(批1 注释课) -->
            <el-table-column prop="atc0a1" label="补缴" width="70" :formatter="fmtCol"/>
            <el-table-column prop="atc0a2" label="起" width="85"/>
            <el-table-column prop="atc0a3" label="止" width="85"/>
            <el-table-column prop="abp00d" label="单位月缴" width="90"/>
            <el-table-column prop="abp00e" label="个人月缴" width="90"/>
            <el-table-column label="状态" width="90">
              <template #default="{ row }">{{ { '3': '校验过', '2': '失败', '1': '已提交' }[row.ace10a] || '未校验' }}</template>
            </el-table-column>
            <el-table-column prop="ace10b" label="原因" min-width="200"/>
            <!-- 单475 批2 可选时刻列: 行源=/jishu/tc0a_bp 只读扩列后行带 aae036(tc0a_bp 29/29 全非空·ISO T 串)·固定栅最小开关形 -->
            <el-table-column v-if="sx.ts" prop="aae036__ts" min-width="150" show-overflow-tooltip :label="zh('aae036__ts')" :formatter="tsFmt"/>
          </el-table>

          <h4>审核台(TC0A)</h4>
          <el-form inline @submit.prevent>
            <el-form-item label="调整年月"><el-input v-model.number="sx.aae002" style="width:110px" placeholder="如 202611"/></el-form-item>
            <el-form-item label="审核标识">
              <el-select v-model="sx.aae114" clearable style="width:110px">
                <el-option value="0" label="0 未审"/><el-option value="1" label="1 通过"/><el-option value="2" label="2 驳回"/>
              </el-select>
            </el-form-item>
            <el-form-item>
              <el-button @click="loadAudit">查询</el-button>
            </el-form-item>
            <el-form-item>
              <wb-dsf-tip menu="员工异动/补退费管理" page="td/c/d 上下限审核 (21)" area="审核列表" btn="通过/驳回/取消"
                note="通过: TC90.AAA303←AAA303_1+AA97 同步+AA97_BG 台账; 驳/取消已审态回滚; 转款已确认(TJ0D1/TJ0E1)拦截">
                <el-button type="success" @click="audit('1')">通过</el-button>
                <el-button type="danger" @click="audit('2')">驳回</el-button>
                <el-button @click="audit('3')">取消审核</el-button>
                <el-input v-model="sx.rejectReason" placeholder="驳回原因" style="width:140px;margin-left:8px"/>
              </wb-dsf-tip>
              <wb-dsf-tip menu="员工异动/补退费管理" page="td/c/d 上下限审核 (21)" area="审核列表" btn="网格导出"
                note="东软: tdcd_cont.jsp:143 toolbar export=1(审核网格→unieap ExportManager→lemis 定制 rpc export CSV)→新: 审核台(TC0A)客户端 CSV(409w3 补·29 面 fix 族)">
                <el-button @click="sxAuditExp">网格导出</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="员工异动/补退费管理" page="td/c/d 上下限审核 (21)" area="审核列表" btn="重置"
                note="旧 btn_reset「重置」(tdcd_cont.jsp:111): resetForm(tdcd_cont.js:36-44)=form_1 重绑+审核网格置空+起止时间恢复当前+户头清(doClearAa03 :27-33)→新: 调整年月/审核标识/驳回原因清+审核网格清(旧 form_1 其余域 aaa030/aaa020/aac002/aac003/atb931/atc0a1/aae036_b/e 新面未随迁=缺域候用户)">
                <el-button @click="sxReset">重置</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="员工异动/补退费管理" page="td/c/c 上下限调整 (20)" area="审核列表" btn="删除"
                note="旧 btn_del(tdcc_cont.jsp:110 grid_1 toolbar·grid_1 selectType:multiple :81·单549 #39): doDel(tdcc_cont.js:62-95) 多选门「请至少选择一条数据!」:92→confirm「请确认是否删除选中信息?」:66→循环审核门 getCountByHql aae114='1' :71→「被选中的信息有的已审核通过，无法批量删除!」:74→deleteSelectedRows+REQ-e5f86c34 save:78-80→「保存成功!」:81→doQuery→新: 同门序 api.interaction __state:deleted 按主键物理删忠实(fees.js:485 同款·TC0A 无逻辑删标记列=铁律8 改造清单候选)·审核门=行集快照 aae114 检查(承载形变申报)·刷新">
                <el-button type="danger" @click="sxDel">删除</el-button>
              </wb-dsf-tip>
            </el-form-item>
          </el-form>
          <wb-cols-panel v-if="!legacyOn()" :k="'jishu|sx#1'" :all="['atc0a0','aae002','aac003','aaa303','aaa303_1','atc0a1','abp00d','abp00e','aae113']"></wb-cols-panel>
          <el-table v-if="!legSwap('jishu|sx', 1)" :data="sx.audits" size="small" border :height="tH(360)"
                    @selection-change="s => sx.sel = s" ref="auditTable">
            <el-table-column type="selection" width="40"/>
            <el-table-column prop="atc0a0" label="主键" width="110"/>
            <el-table-column prop="aae002" label="调整年月" width="95"/>
            <el-table-column prop="aac003" label="姓名" width="90"/>
            <el-table-column prop="aaa303" label="原基数" width="90"/>
            <el-table-column prop="aaa303_1" label="调整后" width="90"/>
            <el-table-column prop="atc0a1" label="补缴" width="70" :formatter="fmtCol"/>
            <el-table-column prop="abp00d" label="单位月缴" width="90"/>
            <el-table-column prop="abp00e" label="个人月缴" width="90"/>
            <el-table-column label="审核" width="90">
              <template #default="{ row }">{{ { '0': '未审', '1': '通过', '2': '驳回' }[row.aae114] || '-' }}</template>
            </el-table-column>
            <el-table-column prop="aae113" label="驳回原因" min-width="140"/>
          </el-table>
          <wb-legacy-table v-if="legSwap('jishu|sx', 1)" :face="'jishu|sx'" :ti="1" :rows="sx.audits" :height="tH(360)"></wb-legacy-table>
        </el-tab-pane>

        <el-tab-pane label="未申报名单" name="wsb">
          <el-form inline>
            <el-form-item label="险种">
              <el-radio-group v-model="wsb.line">
                <el-radio-button v-for="l in LINES" :key="l.key" :value="l.key">{{ l.label }}</el-radio-button>
              </el-radio-group>
            </el-form-item>
            <el-form-item>
              <wb-dsf-tip menu="员工异动/补退费管理" :page="LINES.find(l => l.key === wsb.line).page"
                area="未申报名单(弹层)" btn="生成清单"
                note="按单元生成 AA97_DW 清单+AA97_GR 名册(资格判定+已申报排除); 名册弹窗属旧系统 Excel 面">
                <el-button type="primary" :loading="rp.busy" @click="wsbGen">生成清单</el-button>
                <el-button @click="wsbLoad">查询清单</el-button>
              </wb-dsf-tip>
            </el-form-item>
          </el-form>
          <el-table :data="wsb.rows" size="small" border :height="tH(340)" highlight-current-row
                    @current-change="wsbDetail">
            <el-table-column prop="atb930" label="结算单元" width="100"/>
            <el-table-column prop="atb931" label="单元名称" min-width="180"/>
            <el-table-column prop="aab004" label="单位" min-width="180"/>
            <el-table-column prop="psum" label="未申报人数" width="110"/>
            <el-table-column prop="xz" label="险种" width="70"/>
          </el-table>
          <div v-if="wsb.cur" class="kv">单元 {{ wsb.cur.atb931 }} 名册:</div>
          <el-table v-if="wsb.cur" :data="wsb.detail" size="small" border max-height="260">
            <el-table-column prop="aac003" label="姓名" width="100"/>
            <el-table-column prop="aac002" label="身份证号" width="180"/>
            <el-table-column prop="aac001" label="个人编号" width="110"/>
            <el-table-column prop="bxzt" label="保险状态" width="100" :formatter="fmtCol"/>
            <el-table-column prop="aaa000" label="保险编号" width="150"/>
          </el-table>
        </el-tab-pane>
      </el-tabs>
      <!-- 单549 T8 核对名单弹窗×2: title=旧 DialogUtil.showDialog verbatim(tdcq_cont.js:206/:162·607 勘微①勘正)·append-to-body -->
      <el-dialog v-model="vw.v5" title="基数确认名单" width="860px" append-to-body>
        <div class="kv">社保与医保基数不符</div>
        <el-table :data="vw.v5rows" size="small" border max-height="380">
          <el-table-column prop="aaa301" label="社保调整前缴费基数" min-width="150"/>
          <el-table-column prop="aaa301_1" label="社保单位申报缴费基数" min-width="150"/>
        </el-table>
      </el-dialog>
      <el-dialog v-model="vw.v3" title="未生效基数名单" width="980px" append-to-body>
        <el-table :data="vw.v3rows" size="small" border max-height="380">
          <el-table-column prop="aac002" label="公民身份号码" width="170"/>
          <el-table-column prop="aaa001" label="社保个人编号" width="110"/>
          <el-table-column prop="atc90p" label="社保状态" width="90" :formatter="fmtCol"/>
          <el-table-column prop="aaa301" label="保险征缴社保缴费基数" min-width="150"/>
          <el-table-column prop="aaa301_1" label="单位申报社保缴费基数" min-width="150"/>
        </el-table>
      </el-dialog>
    </div>`,
  };
})();
