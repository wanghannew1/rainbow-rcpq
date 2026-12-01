/* 查询与事项工作台(桥单 20261201-079 B7-5 td/h+td/i 差集接线): 九只读/半只读标签配置驱动,
   动态列(首行键前 12 列)。通道=GET REQ-Q→QueryExecutor(回填清单自动解析 store, 零新增后端)。
   甄别归档: tdix=salary 已接(075); td/h/ab 保险统计=☠BROKEN 不接(卷45); tdil/tdim/tdiq/
   tdis=无注册码 tip; tdhq/tdic/tdiu=TC10 族用途待考名单; tddx 已接(072)。
   真缺后端 9 proc(增减确认/过月族)=死候选四刀证据随回执(user_objects/user_source 零命中)。 */
(() => {
  const { reactive, onMounted } = Vue;
  const { api } = WB;
  const { ElMessage } = ElementPlus;

  const TABS = [
    { key: "hb", label: "公积金基数上下限", page: "公积金上下限 tdhb_cont", note: "TC0A 基数上下限调整记录",
      q: "REQ-1c36fc32ec824b039886c2e3063a1ca5" },
    { key: "hc", label: "工资查询", page: "派遣工资 tdhc_cont", note: "TC93 工资行查询(SERVICE)",
      q: "REQ-271a67cf883f44e9977fdb56562f1b25" },
    { key: "hcc", label: "费用垫付查询", page: "财务管理 tdhcc_cont", note: "V_TB98 垫付视图(SERVICE)",
      q: "REQ-273ac97ffe6c4f8c9f734dac951954a9" },
    { key: "hdd", label: "发票信息查询", page: "发票管理 tdhdd_cont", note: "V_TB99 发票视图; money.js 已有导入面, 此为查询面",
      q: "REQ-85546e723be7485b84358807e9b5b820" },
    { key: "hff", label: "提交审核信息查询", page: "审批 tdhff_cont", note: "V_TC90_TB91 提交面; audit.js 审核族配套",
      q: "REQ-6f9ea6c45f0c4375ae983c5dfe3afa6a" },
    { key: "hm", label: "员工信息查询", page: "员工信息查询 tdhm_cont", note: "V_AC10_TC90 员工宽视图(SERVICE)",
      q: "REQ-15df15bc66c5411a832461da2ae5776a" },
    { key: "ip", label: "生育津贴拨付确认", page: "生育津贴拨付确认 tdip_cont", note: "TC04 津贴行; update 通道在册(REQ-09cae331)",
      q: "REQ-cf26c434ea45471c8eac93b3028ca922",
      save: "REQ-09cae331c8154ee49d34302fde2f5528" },
    { key: "iw", label: "省医保退休补缴", page: "派遣医保 tdiw_cont", note: "TC40 退休补缴行(SERVICE)",
      q: "REQ-b1e29c1de5714354b5dbc9e157872a36" },
    { key: "hq", label: "协议单元查询", page: "待考 tdhq_cont", note: "V_AB01_TB90_TB93(用途待考名单)",
      q: "REQ-f819b14cd4534131ac554cc8fe9e9bcb" },
    // ── B7-6 收官波五段 (081) ──
    { key: "lv", label: "发票管理", page: "财务管理 tdlv_cont", note: "TB99 发票管理面(SERVICE; money.js 导入配套)",
      q: "REQ-9c6f77fe53364b35b8048cedb13bd54a" },
    { key: "lx", label: "发票申请(个人)", page: "财务管理 tdlx_cont", note: "TB99 个人发票申请(SERVICE)",
      q: "REQ-daf9edafd2b341239366d2873b945c79" },
    { key: "bl", label: "变更结算单元调转", page: "员工信息查询 tdbl_cont", note: "TB93 调转; 归档路由 tdblService.archiveForTransfer 在网关(动作键待表单域核)",
      q: "REQ-3d16cfb28ee6419a821b1b43f255eb0a" },
    { key: "bo", label: "劳动合同终止查询", page: "员工信息查询 tdbo_cont", note: "V_TC90 终止员工(SERVICE)",
      q: "REQ-e5dfd051a90e4de8ac84804906cc3d59" },
    { key: "da", label: "工资项目细项设置", page: "派遣工资 tdda_cont", note: "TB90 选单位→AA90 细项(updateAa90 路由在网关族)",
      q: "REQ-tdda_cont-tb90Store-Q" },
    { key: "dab", label: "工资账号维护", page: "派遣工资 tddab_cont", note: "TC90 工资账号(SERVICE)",
      q: "REQ-470083e72d86488fb7a69019c3361af1" },
    { key: "df", label: "工资细项模板维护", page: "派遣工资 tddf_cont", note: "AA80 模板(SERVICE; doSaveAa80/81 路由在册)",
      q: "REQ-tddf_cont-Q" },
    { key: "dc", label: "导入工资信息维护", page: "派遣工资 tddc_cont", note: "MIXED; /import/tddc 等价表单路线在册",
      q: "REQ-tddc_cont-tb90Store-Q" },
    { key: "bt", label: "应发工资花名册核对", page: "派遣工资 tdbt_cont", note: "TC93_CHECK 核对视图(ALIVE); PRC_工资花名册前台在册",
      q: "REQ-1a2f06e2d2ee47e1a17556dac89dc466" },
    { key: "bc", label: "员工信息变更申请", page: "员工信息查询 tdbc_cont", note: "ALIVE; saveUpdate/changeJbxx 路由在网关",
      q: "REQ-tdbc_cont-tc90Store-Q" },
    { key: "bb", label: "新增员工信息申请", page: "员工信息查询 tdbb_cont", note: "ALIVE; doNewHt/doTerminate 路由在册",
      q: "REQ-tdbb_cont-tc90Store-Q" },
    { key: "nb", label: "月结算汇总", page: "月结算情况 tdnb_cont", note: "实接 REQ=月结算汇总统计(旧 tdnb=月结算情况); 旧『提醒事项管理』实为 tdna 已判死不接; 查询腿只读",
      q: "REQ-353af68215864109a067b80c718d8225" },
    { key: "dag", label: "到账批次查询", page: "未入册 tddag_cont", note: "TC01 到账行(未入册页, 查询腿活)",
      q: "REQ-1ad4d531c0d245dbb60866f367945c03" },
  ];

  const st = reactive({ tab: "hb", grids: {} });
  TABS.forEach(t => { st.grids[t.key] = { rows: [], cols: [], busy: false }; });

  function load(k) {
    const t = TABS.find(x => x.key === k);
    const g = st.grids[k]; g.busy = true;
    api.iquery(t.q, {}).then(r => {
      g.rows = r.rows || [];
      g.cols = g.rows.length ? Object.keys(g.rows[0]).slice(0, 12) : [];
      g.busy = false;
    }).catch(e => { ElMessage.error(e.message); g.busy = false; });
  }
  function onSave(k, row) {
    const t = TABS.find(x => x.key === k);
    if (!t.save) return;
    api.interaction(t.save, { rows: [row] }).then(r => {
      ElMessage.success("已保存"); load(k);
    }).catch(e => ElMessage.error("保存失败: " + e.message));
  }
  function onMountedAll() {
    const q = new URLSearchParams(location.search);
    if (q.get("sub")) st.tab = q.get("sub"); // ?tab=query&sub=hm 深链接
    load("hb");
  }

  WB.pages.query = {
    template: `
    <div class="page">
      <el-tabs v-model="st.tab" @tab-change="k=>{ if(!st.grids[k].rows.length) load(k) }">
        <el-tab-pane v-for="t in TABS" :key="t.key" :name="t.key" :label="t.label">
          <div class="kv">{{ t.note }}</div>
          <wb-dsf-tip :menu="'人才派遣管理(查询与事项)'" :page="t.page" area="查询" btn="查询"
            note="GET REQ-Q→QueryExecutor(回填清单自动解析 store, 10 行/页)">
            <el-button type="primary" size="small" :loading="st.grids[t.key].busy" @click="load(t.key)">查询</el-button>
          </wb-dsf-tip>
          <el-table :data="st.grids[t.key].rows" size="small" border max-height="360" style="margin-top:8px">
            <el-table-column v-for="c in st.grids[t.key].cols" :key="c" :prop="c" :label="c" min-width="100" show-overflow-tooltip/>
          </el-table>
          <div v-if="t.save" class="kv" style="margin-top:6px">确认键=update 通道(选中行经 api.interaction 提交, 前端逐行)——在表格下方表单用</div>
        </el-tab-pane>
      </el-tabs>
      <div class="kv">未接线名单(079+081): td/h/ab 保险统计☠ + 财务域 8 页☠(tdla 工资发放/tdlc 可发确认/tdld·tdls 到账/tdlt 垫付申请/tdlu 发票申请单位/tdlw 欠费核销/tdlz 垫付审核——卷45 BROKEN)+tdba 新增申请☠+tdna 提醒管理☠(查询腿已在 nb 标签)+td/f 全段无 cont.jsp; tdil/tdim/tdiq/tdis 无注册码; TD10 族待考; 需后端 9 proc(增减确认/过月族)=死候选证据随 079 回执</div>
    </div>`,
    setup() {
      onMounted(onMountedAll);
      return { st, TABS, load, onSave, api };
    },
  };
})();
