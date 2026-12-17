/* 经济补偿金清单工作台(319 批 I031-tddy 整页独立波·桥单 20261210-319·旧锚
   pages/td/d/y/ tddy_cont.jsp 86L + tddy_cont.js 66L + tddy_dialog.jsp 55L +
   tddy_dialog.js 46L 双副本 IDENTICAL 2026-12-10 全 253L 亲读·勘A 实录
   work/ddcp319/319_kanA_tddy_src.log)。
   查询腿(P1 jsid_query): REQ-2d62dd84c1b54d85a593337c445b3628(tddy_cont.js :60
   setInteraction verbatim·Q 通用通道·interactions.json :2509 在册 page=tddy_cont.jsp
   stores 含 v_td04_tb93Store_1——I031 册 :67「无 REQ-2d62dd84」系 190 批陈旧面本批勘正)
   store 显式 pin v_td04_tb93Store_1(旧 grid binding tddy_cont.jsp :64 同名);
   条件域 1 件 atb931 结算单元名称(JSP :41/:44 sqlopera:'like'→atb931__like 包含同款);
   旧 DS order 空(v_td04_tb93Store_1.ds.js :78)=无排序面→不传 sort(QueryExecutor 回退
   主键序·旧 unieap 任意序承载形变如实申报); validate 门: jsid_tb93 无 required 件=恒过
   死支「请输入查询条件。」(:65)不可达照抄无门(273/I034 P5 必录门不可达照抄先例);
   进页不自动查询(旧 page_init :2-:9 仅 page_render+三 connect+行点选·无 doQuery=
   空网格照旧; tdla 自动查询系旧 tdla page_init 有——两页旧形不同如实分记)。
   网格 5 列(JSP :66-:72 fixed 2+header 3·列头=DS metaData label verbatim
   v_td04_tb93Store_1.ds.js :31/:39/:47/:55/:63): aae002 结算年月(码表
   lemis_codelist_aae002→PG aa10 AAE002 零行缺件=原值直显回落先例族注记申报)/cnt
   发放人数/atd043 经济补偿金/atb90a 管理费/atd047 费用; atb930 行内参数列不显
   (DS primaryKey :26·打印/导出取值件); 单选(JSP :64 selectType:'single'→el-table
   selection 勾选取 sel[0]=tdla 先例形·承载形变申报)。
   三活键(旧 toolbar :76-:77 两键+查询键):
   P2 发放明细 jsid_print_1→tdyExport(单选拦「请选择结算单元。」:41 verbatim→行取
      atb930/aae002 :45-:46→specialExport1(hql="",xls,fields=atb930;aae002,module=
      tddy_export) :54→GET /wb/report-pilot/static-export-td04(295 批已挂·SQL verbatim
      ·文件名 filename 双声明旧 bug 后值=atb931+aae002+经济补偿金 :53 系服务端
      Content-Disposition 已照抄 285 T3 判例)·成功静默(旧 :38-:55 无 toast·special.js
      「发放明细已导出」系 295 批承载形变本页照旧 face 静默)·debugger :44 调试残留
      死支不搬)——P2 行位维持 special.js td04 页签 295 先行行(回执 296)·本页键=整页
      face 键位复刻(行位不动·注记申报)。
   P3 经济补偿金清单 jsid_print_2→tdyPrint(单选拦「请选择结算单元。」:16 verbatim→
      DialogUtil.showDialog(tddy_dialog.jsp·title「费用清单」:25·width=screen.width
      :29·dialogData{atb930,aae002,height}:30-:32)→新窗承载形变: tddy 页内自建同款
      结构弹窗(ElDialog 960px=feelist 窗先例形·salary.js 窗壳系页内联模板不可跨页
      挂载=通路复用窗形重建如实申报·A55 族)·dialogData.height 死传参不搬(cont.js :32
      传·tddy_dialog.js 全文无消费=I031 §②.3 死面结案))。
   P4 弹窗 iframe efe54027(tddy_dialog.js :40-:45 initPage): reportId=
      efe54027-32fb-4df1-9af0-cd2e6c779d4d&atb930&aae002(参数序 atb930 在前 aae002
      在后 :40-:42 verbatim·window.open 旧路注释 :43 不搬)→/wb/report-pilot/static
      efe54027 支(289 批已挂路由+M22 转译正本 ReportPilotEfeLayout.kt·CMP 已过
      289·四数据集契约 atb930/aae002 必需缺=400)——桥单 319 T3「285 备样在档未挂
      路由」系陈旧面(285 回执「已一次性转译备样」已更正失实·EfeLayout 文件头申报
      更正在案·289 从头转译+挂路由)·本批=宿主面接线兑现(289 批端点注释预言「宿主
      补面按 tddy 语义接·I031 判定 5」)·iframe 高 540px 旧硬编码 :44 verbatim。
   P5 费用清单确认 jsid_comfirm(id_tj·tddy_dialog.jsp :44 id 属性陷阱·dialog.js
      :14-:32 doConfirm→PKG_RCPQ_WY.PRC_CONFIRM_TD04)=本批不动(桥单 319 备注:
      含后端过程移植候独立批·与池③ 过程先行批联动排波·勿自行并入)——窗内键位
      disabled+wb-dsf-tip 挂账注记; checkIsHave atc9p4 确认键显隐门(dialog.js :35)
      只服务确认键显隐=P5 随行批落。
   P6 撤销确认 jsid_cancle=三重死不搬(dialog.js :9 connect 注释+:11 display none+
      doCancle 函数体不存在·I031 §②.3 死面结案)。
   菜单挂载: index.html script 区 tdla 后+MENU「固定日·工资险金」组 tdla 后
   {key:"tddy",label:"经济补偿金清单"}; wb-dsf-tip menu=人才派遣管理›派遣费用管理
   page=td/d/y 经济补偿金清单/发放表(旧菜单序 29)。 */
(() => {
  const { reactive, onMounted } = Vue;
  const { api } = WB;
  const { ElMessage } = ElementPlus;
  const REQ = "REQ-2d62dd84c1b54d85a593337c445b3628";
  const EFE = "efe54027-32fb-4df1-9af0-cd2e6c779d4d";

  const tddy = reactive({
    q: { atb931: "" }, // 条件域 1 件(JSP :41 结算单元名称)
    rows: [], sel: [], page: 1, total: 0, pageSize: 10, busy: false,
    dlg: false, dlgRow: null, // P3 费用清单弹窗(行上下文 atb930/aae002)
  });

  async function tddyLoad(page, size) { // 旧 doQuery :57-67(validate 恒过死支照抄无门)
    tddy.page = page || 1; tddy.pageSize = size || tddy.pageSize || 10;
    const q = { store: "v_td04_tb93Store_1", page: String(tddy.page),
      pageSize: String(tddy.pageSize) }; // 无 sort=旧 DS order 空(:78)
    if (tddy.q.atb931) q.atb931__like = tddy.q.atb931; // 旧 sqlopera:'like'(JSP :44)
    tddy.busy = true;
    const tag = api.seqTag(tddy); // 单452 M16 窄化: 序号令牌·busy 复位归新请求管
    try {
      const r = await api.iquery(REQ, q);
      if (api.isStale(tddy, tag)) return; // 单452 硬序: stale 判置 await 返回体首行·丢弃不触回填
      tddy.rows = r.rows || []; tddy.total = r.totalCount || 0;
    } catch (e) { if (api.isStale(tddy, tag)) return; ElMessage.error(e.message); } // 单452: stale 失败不弹错
    tddy.busy = false;
  }

  async function tddyExport() { // 旧 doExp :38-55(P2·行位维持 special.js 295 先行行)
    if (!tddy.sel.length) { ElMessage.warning("请选择结算单元。"); return; } // :41 verbatim
    const row = tddy.sel[0]; // debugger :44 调试残留死支不搬
    try {
      const resp = await fetch("/wb/report-pilot/static-export-td04?atb930=" + row.atb930 +
        "&aae002=" + row.aae002 + "&aae011=" + encodeURIComponent(api.store.oper.aae011 || ""));
      if (!resp.ok) throw new Error("HTTP " + resp.status);
      const m = (resp.headers.get("Content-Disposition") || "").match(/filename\*=UTF-8''([^;]+)/);
      api.downloadBlob(await resp.blob(),
        m ? decodeURIComponent(m[1]) : row.atb931 + row.aae002 + "经济补偿金"); // :53 旧 bug 后值兜底
      // 成功静默=旧 :38-:55 无 toast(special.js toast 系 295 批承载形变·本页照旧 face)
    } catch (e) { ElMessage.error(e.message); }
  }

  function tdyPrint() { // 旧 doPrint :11-36(P3→费用清单弹窗)
    if (!tddy.sel.length) { ElMessage.warning("请选择结算单元。"); return; } // :16 verbatim
    tddy.dlgRow = tddy.sel[0]; // :20-:21 取 atb930/aae002
    tddy.dlg = true; // DialogUtil tddy_dialog「费用清单」→页内同构弹窗(承载形变申报)
  }

  function efeChannel(row) { // 旧 tddy_dialog.js initPage :40-:45(P4·路由已挂 289)
    return "/wb/report-pilot/static?reportId=" + EFE +
      "&atb930=" + row.atb930 + "&aae002=" + row.aae002; // 参数序 verbatim(:40-:42)
  }

  const COLS = [ // 网格 5 列(JSP :66-:72·列头=旧 DS metaData label verbatim)
    { c: "aae002", w: 120, label: "结算年月" },   // 码表 lemis_codelist_aae002 PG 缺件=原值直显
    { c: "cnt", w: 120, label: "发放人数" },
    { c: "atd043", w: 120, label: "经济补偿金" },
    { c: "atb90a", w: 120, label: "管理费" },
    { c: "atd047", w: 120, label: "费用" },
  ];

  WB.pages.tddy = {
    template: `
    <div class="page">
      <wb-dsf-tip menu="人才派遣管理›派遣费用管理" page="td/d/y 经济补偿金清单/发放表"
        area="主面 V_TD04_TB93 聚合(TD04×TB93)" note="319 批 I031 整页移植(旧 tddy_cont.jsp/js+dialog 亲读·REQ-2d62dd84·P5 确认键=P2 行位维持 special.js 先行行)">
        <h4>经济补偿金清单 <span style="color:#909399;font-size:12px">结算单元月度聚合·发放明细导出→费用清单弹窗(efe54027 报表)</span></h4>
      </wb-dsf-tip>
      <el-form :inline="true" size="small" @submit.prevent>
        <el-form-item label="结算单元名称">
          <el-input v-model="tddy.q.atb931" clearable style="width:200px" placeholder="包含匹配"/>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="tddyLoad(1)">查询</el-button>
        </el-form-item>
      </el-form>
      <div style="margin:6px 0">
        <wb-dsf-tip menu="人才派遣管理›派遣费用管理" page="td/d/y 经济补偿金清单/发放表" area="网格工具栏" btn="发放明细"
          note="旧 jsid_print_1(tddy_cont.js :38-:55 doExp): specialExport1 module=tddy_export→新端 /wb/report-pilot/static-export-td04(295 批·SQL verbatim·文件名旧 bug 后值照抄); P2 行位=special.js td04 页签 295 先行行·本页键=整页 face 键位复刻; debugger :44 调试残留死支不搬">
          <el-button type="success" size="small" @click="tddyExport">发放明细</el-button>
        </wb-dsf-tip>
        <wb-dsf-tip menu="人才派遣管理›派遣费用管理" page="td/d/y 经济补偿金清单/发放表" area="网格工具栏" btn="经济补偿金清单"
          note="旧 jsid_print_2(tddy_cont.js :11-:36 doPrint): DialogUtil tddy_dialog「费用清单」width=screen→新窗同构弹窗(960px=feelist 先例窗形承载形变申报)+iframe efe54027(:40-:45 initPage); dialogData.height 死传参不搬(:32 传·dialog.js 无消费)">
          <el-button type="primary" size="small" @click="tdyPrint">经济补偿金清单</el-button>
        </wb-dsf-tip>
      </div>
                      <wb-cols-panel v-if="!legacyOn()" :k="'tddy|' + '#0'" :all="['aae002','cnt','atd043','atb90a','atd047']"></wb-cols-panel>
<el-table v-if="!legSwap('tddy|', 0)" :data="tddy.rows" size="small" border :height="tH(380)" v-loading="tddy.busy"
        @selection-change="r => tddy.sel = r">
        <el-table-column type="selection" width="36"/>
        <el-table-column type="index" width="46" label="#"/>
        <el-table-column v-for="c in colObjs('tddy|' + '#0', COLS)" :key="c.c" :prop="c.c" :width="c.w" :label="c.label"/>
      </el-table>                
                <wb-legacy-table v-if="legSwap('tddy|', 0)" :face="'tddy|'" :ti="0" :rows="tddy.rows" :height="tH(380)" :busy="tddy.busy"></wb-legacy-table>

      <wb-pager :page="tddy.page" :page-size="tddy.pageSize" :total="tddy.total"
        @change="(p, s) => tddyLoad(p, s)"/>
      <el-dialog v-model="tddy.dlg" title="费用清单" width="960px" top="4vh">
        <div style="margin-bottom:8px;color:#909399;font-size:12px">
          单元 {{ tddy.dlgRow && tddy.dlgRow.atb930 }} · 费用结算年月 {{ tddy.dlgRow && tddy.dlgRow.aae002 }}
          (旧 tddy_dialog 弹窗·窗宽 screen.width→960px 承载形变申报·撤销确认键=三重死不搬 :9/:11/doCancle 缺)
        </div>
        <div style="border:1px solid #dcdfe6;padding:8px;background:#fafafa">
          <div style="font-size:12px;color:#909399;margin-bottom:4px">报表通道(M22 静态复刻·289 批 efe54027 支已挂·319 批宿主面接线): <code>{{ tddy.dlgRow ? efeChannel(tddy.dlgRow) : "" }}</code></div>
          <div style="font-size:12px;color:#909399;margin-bottom:4px">reportId=efe54027-32fb-4df1-9af0-cd2e6c779d4d(与 tddx 死键 doExport 同 ID 活用点·I031 判定 5: 按 tddy 语义接) · 旧 Report-ResultAction 通道随旧端退役</div>
          <iframe v-if="tddy.dlgRow" data-wb="efe-frame" :src="efeChannel(tddy.dlgRow)"
            style="width:100%;height:540px;border:1px solid #ebeef5;background:#fff"
            title="费用清单报表(efe54027·M22 静态复刻)"></iframe>
        </div>
        <template #footer>
          <wb-dsf-tip menu="人才派遣管理›派遣费用管理" page="td/d/y 费用清单(弹窗)" area="费用清单窗" btn="费用清单确认"
            note="旧 jsid_comfirm(tddy_dialog.jsp :44 id=id_tj·tddy_dialog.js :14-:32 doConfirm): PKG_RCPQ_WY.PRC_CONFIRM_TD04(atb930,aae002,aae011)→TD04 ATC9P4='1' 翻转+TC8U/TC8UMX 落行; I031 P5 含后端过程移植候独立批(桥单 319 备注·勿自行并入)=本批挂账 disabled">
            <el-button type="primary" disabled>费用清单确认</el-button>
          </wb-dsf-tip>
          <el-button @click="tddy.dlg = false">关 闭</el-button>
        </template>
      </el-dialog>
    </div>
    `,
    setup() { // 进页不自动查询=旧 page_init 无 doQuery(空网格照旧·与 tdla 旧形不同如实分记)
      onMounted(() => {});
      return { tddy, COLS, tddyLoad, tddyExport, tdyPrint, efeChannel };
    },
  };
})();
