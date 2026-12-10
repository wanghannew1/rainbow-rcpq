/* 查询与事项工作台(桥单 20261201-079 B7-5 td/h+td/i 差集接线): 九只读/半只读标签配置驱动,
   动态列可配置(字段勾选面板, localStorage 持久, 默认前 12 列)。通道=GET REQ-Q→QueryExecutor(回填清单自动解析 store, 零新增后端)。
   甄别归档: tdix=salary 已接(075); td/h/ab 保险统计=☠BROKEN 不接(卷45); tddx 已接(072);
   tdil/tdim/tdiq/tdis/tdic/tdiu/tdhz 七页签=09册回源定谳「在册可路由」→152 波补接线(八码网关
   探针全通; tdic 默认候选序落 TC10 基表与旧主网格不符, 显式 pin V_TC90_TB90_TB93);
   tdhq 用途待考名单维持不接。
   真缺后端 9 proc(增减确认/过月族)=死候选四刀证据随回执(user_objects/user_source 零命中)。
   单299 池②·A45 扩围: TABS 两新机制——fixed=[{c,o,v}|{c,o,oper,leaderOnly}](旧页 doQuery
   硬拼/活过滤→服务端 __fx 绑参组, 用户不可清; leaderOnly=isLeader() 时不挂, oper=值取当前
   经办人 aae011)+fields=[{col,label,kind,required,unitFilter}](旧页 QuickSearch/必录门件的
   专用输入面: kind=unit→结算单元下拉(settle-units, unitFilter=leader 时非 leader 按视图
   zzz011 收敛), month→年月, text; required=查询前置门, 空则拦并按旧文案报错)。 */
(() => {
  const { reactive, onMounted } = Vue;
  const { api } = WB;
  const { ElMessage } = ElementPlus;

  const curYm = () => { const d = new Date();
    return String(d.getFullYear()) + String(d.getMonth() + 1).padStart(2, "0"); };

  const TABS = [
    { key: "hb", label: "公积金基数上下限", page: "公积金上下限 tdhb_cont", note: "TC0A 基数上下限调整记录", sort: "aae036",
      q: "REQ-1c36fc32ec824b039886c2e3063a1ca5" },
    { key: "hc", label: "工资查询", page: "派遣工资 tdhc_cont", sort: "aae036",
      note: "TC93 工资行查询(SERVICE); 默认列族 7 列=旧 grid_1 verbatim(305 批 I051 P4 列族漂移收敛: fixed aac003/atb931+header atc931/aae002/atc937/atc93z1/atc93c·旧 tdhc_cont.jsp :94-:106 亲读); store 显式 pin tc93Store_grid=旧网格 binding 同名(:94)——候选序首 tc93Store_form 系 form store(候选序错位族甄别件·双 store 同实体 TC93 无 orderby=行同源·pin 后 filterable 白名单 135→179 列=TC93 全列超集如实申报); hc 排序维持新默认 aae036 desc(旧双 store XML 无 orderby=自然序·排序形变非 I051 授权面不动)",
      q: "REQ-271a67cf883f44e9977fdb56562f1b25", store: "tc93Store_grid",
      cols: ["aac003", "atb931", "atc931", "aae002", "atc937", "atc93z1", "atc93c"] },
    { key: "hcc", label: "费用垫付查询", page: "财务管理 tdhcc_cont", sort: "aae002",
      note: "V_TB98 垫付视图(SERVICE); dstatus='1' 表单预填与旧同款(299 池② I043 P3: 旧 js:7 页初始化 setValue('1') 用户可清); 旧 doQuery 的 leader 分支 zzz011 条件被其后无条件二次 setCondition 覆盖=死过滤(旧 tdhcc_cont.js:9-13 实文·299 考据), 故无 zzz011 过滤=忠实; 排序 aae036 desc=旧 setOrder 同款",
      q: "REQ-273ac97ffe6c4f8c9f734dac951954a9", preset: { col: "dstatus", val: "1" } },
    { key: "hdd", label: "发票信息查询", page: "发票管理 tdhdd_cont", note: "V_TB99 发票视图; money.js 已有导入面, 此为查询面; dstatus='1' 预置与旧网格同款默认(152, 用户可清)", sort: "aae036",
      q: "REQ-85546e723be7485b84358807e9b5b820", preset: { col: "dstatus", val: "1" } },
    { key: "hff", label: "提交审核信息查询", page: "审批 tdhff_cont", sort: "aae036",
      note: "V_TC90_TB91 提交面; audit.js 审核族配套; 固定过滤=旧 :61 硬拼逐字(atb911 in('20','21','23','25','26','27') and aae011=本经办人·leader 分支已注释 :52-60=无条件, 299 池② I046 P4 落地, __fx 绑参; 既有『零过滤=有意差异』裁决由本实现翻案候裁; 排序维持新默认 aae036 desc, 旧 order by atc900=排序形变 ⑤1 已单独判); 默认列族 32 列=旧 grid_1 verbatim(305 批 I046 P4 列族漂移收敛: fixed atb911/atb912+header 30 列·旧 tdhff_cont.jsp :121-:157 亲读·码表转译列 atb911/atb912/aac012/atc90l 显示原值=296 先例族; 旧 toolbar export=1 导出腿非 cols 族=导出域挂账维持)",
      q: "REQ-6f9ea6c45f0c4375ae983c5dfe3afa6a",
      cols: ["atb911", "atb912", "aac002", "aac003", "aac012", "aac009", "atb931", "aaa031", "zynum", "jynum",
        "atc905", "atc90c", "atc90d", "aaa201", "aaa101", "aaa301", "aaa501", "aaa121", "atb90s", "aaa303",
        "aaa601", "aaa111", "aaa302", "atc90l", "atb913", "aae013", "aae019", "aae020", "aae036",
        "bae019", "bae020", "bae036"],
      fixed: [{ c: "atb911", o: "in", v: "20,21,23,25,26,27" }, { c: "aae011", o: "eq", oper: true }] },
    { key: "hm", label: "员工信息查询", page: "员工信息查询 tdhm_cont", sort: "aae036",
      note: "V_TC90_DZH2 员工合同宽视图(旧 tdhm 主网格同款 REQ-tdhm_cont-Q; 原 V_AC10_TC90 系旧页 7 类子信息弹窗之一, 误作主面已修 20261204-112——待审合同亦可见=旧系统同款); 非 leader 固定过滤 zzz011=本经办人(299 池② I038 P4: 旧 :287-290 con_2 活过滤→__fx 绑参, leader 时不挂=旧 isLeader() 分支同款; jiaq 面行数≈5903)",
      q: "REQ-tdhm_cont-Q", store: "v_tc90_dzh2Store",
      fixed: [{ c: "zzz011", o: "eq", oper: true, leaderOnly: true }] },
    { key: "ip", label: "生育津贴拨付确认", page: "生育津贴拨付确认 tdip_cont", note: "TC04 津贴行(旧 tdip 主网格 tc04Store_new 同款查询 REQ, 09册裁决④改挂; 原 cf26c434 系候选序错位); update 通道在册(REQ-09cae331)", sort: "aae036",
      q: "REQ-tdip_cont-tc04Store_new-Query",
      save: "REQ-09cae331c8154ee49d34302fde2f5528" },
    { key: "iw", label: "省医保退休补缴", page: "派遣医保 tdiw_cont", note: "TC40 退休补缴行(SERVICE); 写腿三键整面=349 批 I063 P3(iwAdd/iwMod 弹窗 17 字段+iwDel 逻辑删); bae_void='0' 固定过滤=铁律8 TC40 列改造(旧 doDel 物理删改造·javap 链实锚 work/ddcp349); 网格 18 列=旧 jsp fixed2(aab004/aaa031)+header16 verbatim·aac004 码表转译=旧 renderType codelist 等价; 导出键=P4 不在本批(册面挂账)", sort: "aae036",
      q: "REQ-b1e29c1de5714354b5dbc9e157872a36", store: "tc40Store",
      fixed: [{ c: "bae_void", o: "eq", v: "0" }],
      cols: ["aab004", "aaa031", "aac003", "aac002", "aac004", "atc401", "atc402", "atc403", "atc404",
        "atc405", "atc406", "atc407", "atc408", "atc409", "aae013", "aae019", "aae036", "aae020"] },
    { key: "hq", label: "协议单元查询", page: "待考 tdhq_cont", sort: "aae036",
      note: "V_AB01_TB90_TB93(用途待考名单); 旧 doQuery 非 leader aaz011=aae011 条件(旧 tdhq_cont.js:33-37)=死条件: V_AB01_TB90_TB93 无 AAZ011 列(Oracle user_tab_columns 299 实拍 work/ddcp299/ora_cols299.log·PG 同), 非 leader 查询在旧侧必 ORA-00904=死路径, 不随迁(299 池② I037 P4 考据勘正, 加过滤=静默丢弃或复刻报错均伪行为)",
      q: "REQ-f819b14cd4534131ac554cc8fe9e9bcb" },
    // ── B7-6 收官波五段 (081) ──
    { key: "lv", label: "发票管理", page: "财务管理 tdlv_cont", note: "TB99 发票管理面(SERVICE; money.js 导入配套); 三写键整面=323 批 I144 P3(lvAdd/lvMod/lvCon); dstatus>'-1' 硬过滤=旧 doQuery :16 createCondition 第二参逐字(__fx gt 绑参·'-2' 作废行可见保留/'-1' 删除行隔离=323 批 probe 净发现①修复: 081 落地面无此过滤实测 '-1' 行 215 可见→修复后 '-1' 恒隔离同旧)", sort: "aae036",
      q: "REQ-9c6f77fe53364b35b8048cedb13bd54a", fixed: [{ c: "dstatus", o: "gt", v: "-1" }] },
    { key: "lx", label: "发票申请(个人)", page: "财务管理 tdlx_cont", note: "V_TB97_GR 个人发票申请(旧 tdlx 主网格同款 store; 原 TB99 路由系候选序错位已修); dstatus='1' 预置与旧网格同款默认(152, 用户可清)", sort: "aae036",
      q: "REQ-daf9edafd2b341239366d2873b945c79", store: "v_tb97_grStore_1", preset: { col: "dstatus", val: "1" } },
    { key: "bl", label: "变更结算单元调转", page: "员工信息查询 tdbl_cont", note: "TC90 合同行选人调转(旧 tdbl 主网格 tc90Store_old 同款; 原 TB93 路由系候选序错位已修); 归档路由 tdblService.archiveForTransfer 在网关; 调转操作整面=325 批 I009 P4(穿梭四键+提交到审核: 穿梭四门+confirm「是否确定调转？」+atb913 拼串两形+atb900='旧;新'分号串+REQ-047bd90c→archiveForTransfer+alert verbatim=tdbl_cont.js :64-119; 调转前单元必选门「请先选择原结算单元!」=旧 doQueryTc90ForOld :236; 空选自动查=旧 doSelectTb93Old :218-229 同构; TB91 申请信息面板 4 字段全只读=旧 jsp :173/:179/:187/:193 readonly 同形; hql V_AB01_TB93 atb931 无 registry REQ→下拉行同源 atb931=通路替换申报)", sort: "aae036",
      q: "REQ-3d16cfb28ee6419a821b1b43f255eb0a", store: "tc90Store_old",
      fields: [{ col: "atb930", label: "调转前结算单元", kind: "unit", unitFilter: "leader" }] },
    { key: "bo", label: "劳动合同终止查询", page: "员工信息查询 tdbo_cont", note: "V_TC90_ZZ 终止合同宽视图(旧 tdbo 主网格同款; 原 V_TC90 路由=全量合同含待审, 候选序错位已修)", sort: "aae036",
      q: "REQ-e5dfd051a90e4de8ac84804906cc3d59", store: "v_tc90_zzStore" },
    { key: "da", label: "工资项目细项设置", page: "派遣工资 tdda_cont", note: "V_AB01_TB90_TB93 单位宽视图(旧 tdda 主网格 v_ab01_tb90_tb93Store_L 同款, 152 pin; 原 tb90 基表路由系候选序错位)→AA90 细项(updateAa90 路由在网关族)", sort: "aae036",
      q: "REQ-tdda_cont-tb90Store-Q", store: "v_ab01_tb90_tb93Store_L" },
    { key: "dab", label: "工资账号维护", page: "派遣工资 tddab_cont", sort: "aae036",
      note: "TC90 工资账号(SERVICE); 固定过滤 aae100='1'(299 池② I032 P4: 旧 qs_1 员工弹窗 configId=tc90 无条件 setBindingVars aae100='1'——旧 QuickSearchConfig.xml tc90 节 @value 注入点实锚, 旧面只见在册员工 48,887 vs 新全量 53,017; 新侧工作台化=弹窗语义落网格面过滤, 形态改铸如实注记)",
      q: "REQ-470083e72d86488fb7a69019c3361af1",
      fixed: [{ c: "aae100", o: "eq", v: "1" }] },
    { key: "df", label: "工资细项模板维护", page: "派遣工资 tddf_cont", note: "AA80 模板(SERVICE; doSaveAa80/81 路由在册); 明细域+模板弹窗+4 写键整腿=305 批 I023 P3(「通路备而 UI 缺」翻案·旧 tddf_cont.js 亲读): 行点击带出明细(aa81Store 显式传=301 候选序恒行·旧 doCheckSelect :187-:194 同构)+明细 6 列行内编辑承载形变(旧 jsp :49 rowEdit singleClickEdit)+保存/新增细项/删除细项/新增模板 4 键门链 verbatim+模板弹窗(修改支=旧 dialogData{} 唯一入口恒空不可达·REQ-tddf_dialog_addAa80-Q 死路径如实记); 主网格排序勘正 aae036→aaa802 desc=旧服务端 aa80Store_L.datastore.xml :123 orderby「aaa802 desc,aae036 desc」首键(305 考据·I023册 ⑤1「旧 ds 无排序键」系客户端层观察勘正·次键 aae036 QueryExecutor 单列形制不达=形制申报〔单311 引擎多键扩形后**双键真形收编**=sort「aaa802,aae036」order「desc,desc」verbatim=旧 :123 形〕)", sort: "aaa802,aae036", order: "desc,desc",
      q: "REQ-tddf_cont-Q" },
    { key: "dc", label: "导入工资信息维护", page: "派遣工资 tddc_cont", note: "V_AB01_TB90_TB93 单位宽视图(旧 tddc 主网格 v_ab01_tb90_tb93Store_L 同款, 152 pin); /import/tddc 等价表单路线在册", sort: "aae036",
      q: "REQ-tddc_cont-tb90Store-Q", store: "v_ab01_tb90_tb93Store_L" },
    { key: "bt", label: "应发工资花名册核对", page: "派遣工资 tdbt_cont", sort: "aae036",
      note: "TC93_CHECK 核对视图(ALIVE); PRC_工资花名册前台在册; 结算单元下拉+所属年月预填=旧面同款(299 池② I014 P4: 旧 qs_atb930 单元弹窗非 leader 按 zzz011 收敛→下拉走 /wb/settle-units?zzz011 视图基查, leader 全量=旧 1=1 同款; 旧 resetForm :33 jsid_atc931 预填当前月用户可清; PRC 过程腿=池④ I014 P3 维持)",
      q: "REQ-1a2f06e2d2ee47e1a17556dac89dc466",
      fields: [{ col: "atb930", label: "结算单元", kind: "unit", unitFilter: "leader" }],
      preset: { col: "atc931", val: "@curYm" } },
    { key: "bc", label: "员工信息变更申请", page: "员工信息查询 tdbc_cont", sort: "aae036",
      note: "V_TC90_TC90LIST 待审合同镜像(旧 tdbc 主网格 v_tc90_tc90listStore 同款, 152 pin); saveUpdate/changeJbxx 路由在网关; 非 leader 固定过滤 zzz011=本经办人(299 池② I005 P4: 旧 doQuery :163-168 con zzz011 活过滤→__fx 绑参, leader 时不挂)",
      q: "REQ-tdbc_cont-tc90Store-Q", store: "v_tc90_tc90listStore",
      fixed: [{ c: "zzz011", o: "eq", oper: true, leaderOnly: true }] },
    { key: "bb", label: "合同终止或解除申请", page: "员工信息查询 tdbb_cont", note: "V_TC90 全量合同宽视图(旧 tdbb 主网格 v_tc90Store 同款, 152 pin); 页名恢复旧登记(09册裁决①, 原「新增员工信息申请」系同族页名错挂); 网关无 tdbbService 定制路由", sort: "aae036",
      q: "REQ-tdbb_cont-tc90Store-Q", store: "v_tc90Store" },
    { key: "nb", label: "月结算汇总", page: "月结算情况 tdnb_cont", note: "实接 REQ=月结算汇总统计(旧 tdnb=月结算情况); 旧『提醒事项管理』tdna 经 12册考据+回执 159 裁判系旧侧活功能(判死翻案), 333 批已接独立页签 na; 331 批消费面整面已接=统计写键(PRC_结算汇总表·写 TJ0Z3/TJ0Z4)+9 字段钻取弹窗族(旧 9 connect 六函数五弹窗文件七弹窗位·钻取总闸不搬=立档 ⑥② 裁定)", sort: "aae002",
      q: "REQ-353af68215864109a067b80c718d8225" },
    { key: "na", label: "提醒事项管理", page: "提醒事项管理 tdna_cont", note: "333 批整面已接=开始计算写键(PRC_WARM_SUGGESTION·写 TJ016 计数行·TdStatCases.kt :697)+8 计数钻取弹窗族(旧 9 connect 中 8 活: 八函数四弹窗文件八弹窗位·页签激活自动算=旧 page_init :21 doTj 自执行照搬·每次激活重算=旧每次页面加载同语义); 八钻取各自空值门照搬(旧 if(!id_atj016X.getValue()) 静默 return=未算不出弹·'0' 串真值可弹空窗=旧同态); 旧回填不按用户过滤缺陷面维持不搬(R287 判词·新侧恒 aae011=本经办人·过滤通路=naQuery 裸 aae011 等值参→tj016Store 元数据增补 aae011 列[旧导出 17 列残缺·物理表 18 列对齐·333 批申报·无增补则参数静默丢弃=全表前 10 行假回填 probe run2 实锚]); 后端 /wb/tdna-drill 8 窗=达龄 OR 嵌套不可平铺 __fx 通路形变申报(律⑬)·v_ab01_tb90_1 PG 缺(禁 DDL)inline join 同形",
      q: "REQ-02c91bccee684125a20e2b4370dc17a6", store: "tj016Store",
      fixed: [{ c: "aae011", o: "eq", oper: true }] },
    { key: "dag", label: "险金计算器查询", page: "险金计算器 tddag_cont", sort: "aae036",
      note: "TC01 险金计算结果行(页名按旧登记「险金计算器」更正, 09册裁决②; 原「到账批次查询」系页名错挂); 查询腿活; 结算单元必录门+所属年月预填=旧面前置门族(299 池② I035 P4: 旧 doQuery :37-39 form_1.validate 拦「请校验必录项!」+page_init :5 ksny 预填当前月用户可清; 计算键 PRC_险金计算器=池③/④域未并入)",
      q: "REQ-1ad4d531c0d245dbb60866f367945c03",
      fields: [{ col: "atb930", label: "结算单元", kind: "unit", required: true }],
      preset: { col: "ksny", val: "@curYm" } },
    { key: "tdhaa", label: "工资发放查询(tdhaa)", page: "月费用 tddaa/tdhaa", sort: "aae036",
      note: "V_TB96 月费用宽视图=旧 tdhaa tab1「单位月费用」(原 TB96 基表路由系候选序错位已修); 非 leader 固定过滤 zzz011=本经办人(299 池② I041 P4: 旧 :17-19 活过滤→__fx 绑参, leader 时不挂; 排序 aae036 desc=旧 setOrder 同款); 费用清单月预填当前月(303 批 I041 ⑤1: 旧 page_init :7 id_aae002.setValue(当前yyyyMM) 用户可清=preset 同款); 默认列族 8 列=旧 grid_1 verbatim(303 批 I041 P4 列族漂移收敛: fixed atb931/aae002/atc937/atb96z+header atb961/atb962/aae019/aae036·旧 tdhaa_cont.jsp :83-:92); 旧 tab2「个人月费用」腿=独立页签 tdhaa2; 旧行点击弹窗腿=死面不搬(doFormatter jsp 零挂点·303 翻案三证 work/ddcp303/i041_dialog_deadface_evidence_303.log)",
      q: "REQ-b27b59136ce24590bd6181da1d5d4df1", store: "v_tb96Store",
      cols: ["atb931", "aae002", "atc937", "atb96z", "atb961", "atb962", "aae019", "aae036"],
      preset: { col: "aae002", val: "@curYm" },
      fixed: [{ c: "zzz011", o: "eq", oper: true, leaderOnly: true }] },
    // 旧 tdhaa tab2「个人月费用」(303 批 I041 P3 Tab2 腿): 旧 tab2 查询 doQuery1(:69-81) 有双重
    // 覆盖 bug=①:73 createCondition("form_1") 误引 Tab1 表单(Tab2 六条件字段从未被提取=摆设)
    // ②回调 :79 绑 grid_1(Tab2 查询结果覆盖显示在 Tab1 网格·05卷:83 引判恰合)——两病新侧均
    // 不搬: 条件取自身条件行+结果绑自身网格=修复面如实记。行点击弹窗腿(openDialog→tdhaa_dialog
    // iframe bdeb761c)=死面不搬: doFormatter 生成蓝字 onclick 为 openDialog 唯一入口而 doFormatter
    // 在 jsp 零挂点(源 grep=0+8091 部署真身 17046B doFormatter=0/renderType=43, 三证盘档
    // work/ddcp303/i041_dialog_deadface_evidence_303.log)。advPreset 六条件行=旧 form_2 六字段
    // 操作符预选(aac002/aac003 sqlopera:'rlike' 前缀 :116/:122, atc93w codelist「个人是否欠费」
    // :128, atb931 sqlopera:'like' 包含 :136, atc931 :139, atc937 codelist :141-145; 旧 jsp :113-:145
    // 亲读; 操作符预选值空用户填值即查=299 批 QS→条件行预置形态改铸先例同族; 码表下拉不复刻
    // =296 先例族, atc93w/atc937 填码值 eq); grid 15 列 verbatim(旧 grid_2 jsp :104-:178)。
    { key: "tdhaa2", label: "个人月费用(tdhaa tab2)", page: "月费用 tddaa/tdhaa", sort: "aae036",
      note: "V_TC93_AB01 个人月费用视图(旧 tdhaa tab2 主网格同款); 5 store 混族显式 pin v_tc93_ab01Store_1(旧 doQuery1 :71-:75 实挂 REQ 支·候选序恒行); 非 leader 固定过滤 zzz011=本经办人(旧 :70-:72 同 Tab1); 排序 aae036 desc=旧 setOrder 同款; 六条件行预置=旧 form_2 六字段操作符形态(见上注释)",
      q: "REQ-07a23d85480c44f1965911d0506cd881", store: "v_tc93_ab01Store_1",
      cols: ["aac003", "aac002", "atb931", "atc931", "atc937", "atc93aa", "atc93e", "baa001",
        "baa002", "baa003", "caa002", "atc93bd", "atc93be", "atc93d", "atc93c"],
      advPreset: [{ c: "aac002", o: "rlike" }, { c: "aac003", o: "rlike" }, { c: "atc93w", o: "eq" },
        { c: "atb931", o: "like" }, { c: "atc931", o: "eq" }, { c: "atc937", o: "eq" }],
      fixed: [{ c: "zzz011", o: "eq", oper: true, leaderOnly: true }] },
    // ── 09册裁决⑤补接线 (152): td/i+td/h 七页签, 八码网关探针全通(登记页名=角色界面清单 04/05卷) ──
    { key: "tdil", label: "工伤认定", page: "工伤认定 tdil_cont", note: "TC02 工伤行(旧 tdil 主网格 tc02Store 同款 REQ; 079「无注册码」经 09册回源定谳在册可路由)", sort: "aae036",
      q: "REQ-tdil_cont-tc02Store_new-Q" },
    { key: "tdim", label: "工伤等级鉴定", page: "工伤等级鉴定 tdim_cont", note: "TC02 工伤行(旧 tdim 主网格 tc02Store_form 同款 REQ)", sort: "aae036",
      q: "REQ-tdim_cont-tc02Store_new-Query" },
    { key: "tdiq", label: "工伤信息查询", page: "工伤信息查询 tdiq_cont", note: "TC02 工伤行(旧 tdiq 主网格 tc02Store 同款 REQ)", sort: "aae036",
      q: "REQ-tdiq_cont-tc02Store-Q" },
    { key: "tdis", label: "生育津贴查询", page: "生育津贴查询 tdis_cont", note: "TC04 津贴行(旧 tdis 主网格 tc04Store 同款 REQ; 与 ip 同实体)", sort: "aae036",
      q: "REQ-tdis_cont-tc04Store-Q" },
    { key: "tdhz", label: "退休查询", page: "退休查询 tdhz_cont", note: "TC10 退休行(旧 tdhz 主网格 tc10Store 同款 REQ, 05卷:120)", sort: "aae036",
      q: "REQ-1066d519918b4255b3e539b18d24f914" },
    { key: "tdic", label: "退休申报", page: "退休申报 tdic_cont", note: "V_TC90_TB90_TB93 合同宽视图(旧 tdic 主网格 v_tc90_tb90_tb93Store 同款 REQ, 04卷:11/:27; 默认候选序落 TC10 基表与旧主网格不符, 显式 pin)", sort: "aae036",
      q: "REQ-a7e07973764549e49c7ff812819e380d", store: "v_tc90_tb90_tb93Store" },
    { key: "tdiu", label: "退休待遇审批", page: "退休待遇审批 tdiu_cont", note: "TC10 退休行(旧 tdiu 主网格 tc10Store 同款查询 REQ cont.js:14, 04卷:13/:54; 行内保存走 :36/:59 REQ-83ee8bc9 update 通道另挂)", sort: "aae036",
      q: "REQ-319992e09e47431190f4a55f6d04dbc0" },
  ];

  const st = reactive({ tab: "hb", grids: {}, units: [], unitsBusy: false, unitsLoaded: null, blSel: [],
    // 单313 I010/I005 bo/bc 弹窗域状态: bod=tdbo 双击详情(jbdb_dialog_detail 整面只读)·jbx=jbxx 直改 AC01·
    // mod1=基本信息变更审核申请·htb=合同信息变更审核申请(106 字段 7 FieldSet 双轨)
    bod: { open: false, busy: false, row: {}, tb93: {}, note: "", fls3: false },
    jbx: { open: false, busy: false, form: {}, saved: "" },
    mod1: { open: false, busy: false, form: {}, atb913: "" },
    htb: { open: false, busy: false, form: {}, atb913: "", leader: false } });
  TABS.forEach(t => { st.grids[t.key] = { rows: [], allCols: [], show: [], busy: false, page: 1, total: 0, pageSize: 10, sel: null,
    f: t.preset ? { col: t.preset.col, val: t.preset.val === "@curYm" ? curYm() : t.preset.val, mode: "eq" } : { col: "", val: "", mode: "eq" }, // 预置快捷条件(152: hdd/lx dstatus='1'; 299: bt atc931/dag ksny @curYm=旧 resetForm/page_init 预填当前月, 用户可清; 303: tdhaa aae002 费用清单月预填当前月=旧 page_init :7 同款)
    fv: {}, // fields 专用输入面(299): {col: 值} — unit 下拉/month/text
    adv: { join: "and", rows: (t.advPreset || []).map(r => ({ c: r.c, o: r.o, v: "" })) }, filterable: [] }; });  // f=快捷条件; adv=高级组合条件(join=and/or; 303: tdhaa2 advPreset 预置六条件行=旧 form_2 六字段操作符预选, 值空用户填值即查); allCols=物理全池(显示/字段勾选), filterable=store 元数据白名单(过滤下拉, 防元数据缺列静默空转); sel=当前选中行(303: dab 编辑/fy96 钻取选行依赖=旧 setGridRowClickSelect 同构)
  // 操作符标签(单301 T1.1: like 回旧形=包含 %v%, 新增 rlike=前缀 v%——旧 DataStore.js
  // :174/:178 两形; rlike 进下拉+条件导入白名单)
  const OPS = { eq: "等于", ne: "不等于", like: "包含", rlike: "前缀", gt: "大于", ge: "大于等于", lt: "小于", le: "小于等于" };

  // page 参数接 QueryExecutor 原生分页(10 行/页, 主键升序); wb-pager 标准件翻页
  // 条件装配抽件(295 T3): 查询与导出共用同条件(导出=同 store 同条件→同结果行语义)
  // 299: fields 专用输入面值→等值参数; fixed→__fx 固定过滤组(服务端绑参, 不可清)
  function buildQ(k) {
    const t = TABS.find(x => x.key === k);
    const g = st.grids[k];
    const q = {};
    if (g.f.col && g.f.val) q[g.f.mode === "like" ? g.f.col + "__like" : g.f.col] = g.f.val;
    // 时间倒序默认(用户口径'查询按时间倒序最新在前'); 无时间列页签(hq/dag)保持主键升序
    // 单311 多键真形收编: t.sort 逗号分键逐键过列元数据(全键在册才下发·单键行为不变); t.order 逐位方向缺省 "desc"
    if (t.sort) {
      const ks = t.sort.split(",").map(s => s.trim()).filter(Boolean);
      if (!g.allCols.length || ks.every(c => g.allCols.includes(c))) { q.sort = t.sort; q.order = t.order || "desc"; }
    }
    // 高级组合条件 __f{i}c/o/v + __join(后端括号成组, 与快捷条件 AND 外层结合)
    const adv = g.adv.rows.filter(r => r.c && r.v !== "");
    adv.forEach((r, i) => { q["__f" + i + "c"] = r.c; q["__f" + i + "o"] = r.o; q["__f" + i + "v"] = r.v; });
    if (adv.length) q.__join = g.adv.join;
    // fields 专用输入面(299): 有值即等值参数(QueryExecutor 绑参)
    (t.fields || []).forEach(fd => { const v = g.fv[fd.col]; if (v !== undefined && v !== null && v !== "") q[fd.col] = String(v); });
    // fixed 固定过滤(299 池②): 旧页硬拼/活过滤→__fx; leaderOnly=isLeader() 不挂(旧 isLeader 分支), oper=当前经办人 aae011
    if (t.fixed) {
      const fx = [];
      t.fixed.forEach(fd => {
        if (fd.leaderOnly && api.isLeader()) return;
        fx.push({ c: fd.c, o: fd.o || "eq", v: fd.oper ? String(api.store.oper.aae011 || "") : fd.v });
      });
      const fxOk = fx.filter(r => r.v !== "");
      if (fxOk.length) q.__fx = JSON.stringify(fxOk);
    }
    // 旧页主网格 store 直通: interactions.json 候选序=JSP ds.js include 序, 多 store 页会
    // 命中未用 store(bo/bl/lx/tdhaa 四页甄别实证 2026-12-04), 页签显式 pin 旧网格实体
    if (t.store) q.store = t.store;
    return q;
  }
  // 结算单元下拉数据(299 fields kind=unit): unitFilter=leader→非 leader 走视图基查 zzz011 收敛
  // (/wb/settle-units?zzz011=经办, 旧 QuickSearch configId=tb93 @value 同源), leader 全量
  async function loadUnits(k) {
    const t = TABS.find(x => x.key === k);
    const needLeader = (t.fields || []).some(f => f.unitFilter === "leader") && !api.isLeader();
    const sig = needLeader ? ("z:" + api.store.oper.aae011) : "all";
    if (st.unitsLoaded === sig) return;
    st.unitsBusy = true;
    try {
      st.units = await api.wb("/settle-units" + (needLeader ? "?zzz011=" + encodeURIComponent(api.store.oper.aae011) : ""));
      st.unitsLoaded = sig;
    } catch (e) { /* 保底空表 */ }
    st.unitsBusy = false;
  }
  function load(k, page, size) {
    const t = TABS.find(x => x.key === k);
    const g = st.grids[k]; g.page = page || 1;
    // fields unit 下拉数据先行(325 run1 课: bl 门拦查询不拦下拉装载——units 空则下拉无选项)
    if (t.fields && t.fields.some(f => f.kind === "unit")) loadUnits(k);
    // bl 必选门(325 批 I009 P4): 旧 doQueryTc90ForOld :235-237 verbatim「请先选择原结算单元!」
    // (半角叹号; atb930 空→showMsg 拦查询) — fields unit 下拉选值后 buildQ 等值参数 atb930=旧
    // con "  atb930="+atb930(:239 两空格拼串同效)
    if (k === "bl" && !g.fv.atb930) { ElMessage.error("请先选择原结算单元!"); return; }
    // 必录门(299 I035 P4): 旧 form_1.validate() 拦「请校验必录项!」(旧 tddag_cont.js:37-39 文案逐字)
    if (t.fields) {
      const miss = t.fields.filter(f => f.required && (g.fv[f.col] === undefined || g.fv[f.col] === null || g.fv[f.col] === ""));
      if (miss.length) { ElMessage.error("请校验必录项!"); return; }
    }
    if (size || !g.pageSize) g.pageSize = size || 10; g.busy = true;
    const q = Object.assign(buildQ(k), { page: String(g.page), pageSize: String(g.pageSize) });
    api.iquery(t.q, q).then(r => {
      g.rows = r.rows || [];
      g.total = r.totalCount || 0;
      // 字段可配置(用户口径'员工信息查询缺太多字段'): 行数据本就全字段(SELECT *), 只裁显示面
      if (g.rows.length) g.allCols = Object.keys(g.rows[0]);
      g.filterable = (r.cols && r.cols.length ? r.cols : g.allCols); // 元数据白名单(响应 cols)
      let saved = [];
      try { saved = JSON.parse(localStorage.getItem("wb.qcols." + k) || "null") || []; } catch (e) { saved = []; }
      g.show = Array.isArray(saved) && saved.length ? saved.filter(c => g.allCols.includes(c)) : defCols(t, g); // 303: 有 cols 页签默认=旧网格列序 verbatim
      if (!g.show.length && g.allCols.length) g.show = defCols(t, g);
      g.busy = false;
    }).catch(e => { ElMessage.error(e.message); g.busy = false; });
  }
  function clearF(k) {
    const g = st.grids[k]; g.f = { col: "", val: "", mode: "eq" };
    if (k === "bl") { // 旧 resetForm :292-317 verbatim: 全面板复位+tc90Store_old reset(:298-300
      blResetFace(); g.fv = {}; st.blSel = []; g.rows = []; g.total = 0; // 左网格静默清·不重查)
      blCodeLoad(); return;
    }
    load(k);
  }
  // 默认列族(303 I041 P4 列族漂移收敛): TABS 项 cols=旧网格列序 verbatim, 缺省=前 12 列(既有页签行为不变)
  function defCols(t, g) {
    if (t.cols) { const c = t.cols.filter(x => g.allCols.includes(x)); if (c.length) return c; }
    return g.allCols.slice(0, 12);
  }
  // ── 数据导出两件(295 T3·W8-#6 族: 旧主网格 toolbar export=1→unieap ExportManager
  // →lemis 定制 rpc /ria_pojo.do?method=export→LemisGridExportMgr CSV) ──
  // 空数据门前端拦(lemis/rpc.js:767-773 文案逐字); 服务端=后端分页拉全, 客户端=当前页已载行
  const EXPORT_EMPTY = "无可导出数据，请重新设置查询条件后再导出";
  function expCols(k) { return st.grids[k].allCols.slice(); }
  function expServer(k) {
    const t = TABS.find(x => x.key === k), g = st.grids[k];
    if (!g.total) { ElementPlus.ElMessage.warning(EXPORT_EMPTY); return; }
    const cols = expCols(k);
    api.exportCsv(t.q, buildQ(k), cols, cols.map(c => WB.zh(c)));
  }
  function expClient(k) {
    const g = st.grids[k];
    if (!g.rows.length) { ElementPlus.ElMessage.warning(EXPORT_EMPTY); return; }
    const cols = expCols(k);
    api.csvDownload(g.rows, cols, cols.map(c => WB.zh(c)));
  }
  // 字段配置: 勾选即存 localStorage(wb.qcols.<页签>), 下次进入保持
  function saveCols(k) { localStorage.setItem("wb.qcols." + k, JSON.stringify(st.grids[k].show)); }
  function pickAll(k) { const g = st.grids[k]; g.show = [...g.allCols]; saveCols(k); }
  function pickDef(k) { const g = st.grids[k]; g.show = defCols(TABS.find(x => x.key === k), g); saveCols(k); }
  // 高级组合条件: 行间 且/或, 与快捷条件同时生效(且关系外层)
  function advAdd(k) { st.grids[k].adv.rows.push({ c: "", o: "eq", v: "" }); }
  function advDel(k, i) { st.grids[k].adv.rows.splice(i, 1); }
  function advClear(k) { st.grids[k].adv.rows = []; }
  function advCount(k) { return st.grids[k].adv.rows.filter(r => r.c && r.v !== "").length; }
  // 条件导出/导入(用户口径'条件支持导出保存, 将来可导入'): JSON 文件落地, 导入校验后套用并查询
  function condExport(k) {
    const g = st.grids[k], t = TABS.find(x => x.key === k);
    const data = { app: "rainbow-rcpq", kind: "query-conditions", version: 1,
      tab: k, label: t.label, exportedAt: new Date().toISOString(),
      quick: { col: g.f.col || "", mode: g.f.mode || "eq", val: g.f.val || "" },
      join: g.adv.join, rows: g.adv.rows.filter(r => r.c && r.v !== "") };
    const blob = new Blob([JSON.stringify(data, null, 2)], { type: "application/json" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "查询条件_" + t.label + "_" + new Date().toISOString().slice(0, 10) + ".json";
    a.click(); URL.revokeObjectURL(a.href);
    ElMessage.success("条件已导出 JSON 文件(含高级组合与快捷条件)");
  }
  function condPick(k) { document.getElementById("advFile" + k).click(); } // 动态 ref 不可用, getElementById(imports.js 同款)
  function condImportFile(k, ev) {
    const file = ev.target.files && ev.target.files[0];
    if (!file) return;
    ev.target.value = ""; // 清掉允许重选同一文件
    const rd = new FileReader();
    rd.onload = () => {
      try {
        const d = JSON.parse(rd.result);
        if (!d || d.kind !== "query-conditions" || !Array.isArray(d.rows)) throw new Error("不是本系统导出的条件文件");
        const g = st.grids[k];
        if (d.tab && d.tab !== k)
          ElMessage.warning("条件文件来自页签「" + (d.label || d.tab) + "」, 字段与当前页签不符的行将被忽略");
        const keys = Object.keys(OPS);
        const rows = d.rows.slice(0, 10)
          .filter(r => r && typeof r.c === "string" && typeof r.v === "string")
          .map(r => ({ c: r.c, o: keys.includes(r.o) ? r.o : "eq", v: r.v }));
        g.adv.rows = rows;
        g.adv.join = d.join === "or" ? "or" : "and";
        if (d.quick && typeof d.quick.col === "string") {
          g.f.col = d.quick.col; g.f.mode = d.quick.mode === "like" ? "like" : "eq"; g.f.val = String(d.quick.val || "");
        }
        load(k);
        ElMessage.success("已导入 " + rows.length + " 行组合条件并按其查询");
      } catch (e) { ElMessage.error("导入失败: " + e.message); }
    };
    rd.readAsText(file);
  }

  // ── lx 历史开票记录弹窗(299 池② I142 P6: 旧 tdlx_dialog_view1 整面) ──
  // doQuery tdlx_dialog_view1.js:16-35 verbatim: 非 leader(!isLeader) 条件串 atb99z='2' and
  // aae011='<user>'(:19), leader 仅 atb99z='2'(:21); setPageSize(-1)=全量(:25)→新 wb-pager
  // 分页=形制差异申报;
  // setOrder "aae036 desc"(:26); REQ-231acdbd 同号直用(:27, interactions.json:341 type=Q 在册)。
  // 条件 4(view1.jsp): aae036 '>='/'<+'(:43/:49 meta verbatim, <+=含截止日全天=unieap DataStore
  // :203-205 vts+86400000 再 <)→__fx ge/lt(+1day); dstatus(:55 codelist=lemis_codelist_dstatus
  // 服务端注册下发, 新侧字典未移植=标签按写路径实文行为注记: 0=取消开具后[tdlv doCon]/1=已开具
  // [doAdd+「已开具」拦文案]/-1=已取消申请[tdlx doQx]/-2=已作废[tdlv doMod], 候裁);
  // atb99y sqlopera:'like'(:63)=unieap like %v% 包含(common.js:1440-1446)→新 __fx like 仅前缀
  // (QueryExecutor:173 LIKE ? v%)=有意差异申报。grid_1 15 cells(view1.jsp:80-96) verbatim;
  // 码表转译列(atb993/994/991/992 codelist)显示原值不复刻=296 先例族。
  const LXV_COLS = ["atb99y", "atb993", "atb994", "atb991", "atb992", "aae013", "atb994_1", "atb994_2",
    "atb994_3", "atb994_4", "atb994_5", "atb994_6", "atb994_7", "aae019", "aae036"];
  const lxv = reactive({ open: false, busy: false, d1: "", d2: "", dstatus: "0", atb99y: "",
    rows: [], page: 1, total: 0, pageSize: 10, sel: null });
  function lxvToday() { const d = new Date(); return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); }
  function lxvPlus1(s) { const d = new Date(s + "T00:00:00"); d.setDate(d.getDate() + 1); return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); }
  // 开窗=旧 page_init(:4-16): dstatus 预置'0'(:8)+resetForm 双日期预填当前日(:42-43)+自动 doQuery()
  function lxvOpen() { lxv.d1 = lxvToday(); lxv.d2 = lxvToday(); lxv.dstatus = "0"; lxv.sel = null; lxv.open = true; lxvLoad(1); }
  function lxvLoad(page, size) {
    lxv.page = page || lxv.page || 1; if (size) lxv.pageSize = size;
    const q = { store: "v_tb99Store_1", sort: "aae036", order: "desc",
      page: String(lxv.page), pageSize: String(lxv.pageSize || 10) };
    const conds = [];
    conds.push({ c: "atb99z", o: "eq", v: "2" }); // :19/:21 固定件 verbatim(绑参承接)
    if (!api.isLeader()) conds.push({ c: "aae011", o: "eq", v: String(api.store.oper.aae011 || "") });
    if (lxv.dstatus !== "" && lxv.dstatus != null) conds.push({ c: "dstatus", o: "eq", v: String(lxv.dstatus) });
    if (lxv.d1) conds.push({ c: "aae036", o: "ge", v: lxv.d1 });
    if (lxv.d2) conds.push({ c: "aae036", o: "lt", v: lxvPlus1(lxv.d2) });
    if (lxv.atb99y) conds.push({ c: "atb99y", o: "like", v: String(lxv.atb99y) });
    const ok = conds.filter(r => r.v !== "");
    if (ok.length) q.__fx = JSON.stringify(ok);
    lxv.busy = true;
    api.iquery("REQ-231acdbdf4c34d78b2554aacc2a6e226", q).then(r => {
      lxv.rows = r.rows || []; lxv.total = r.totalCount || 0; lxv.busy = false;
    }).catch(e => { ElMessage.error(e.message); lxv.busy = false; });
  }
  // 重置=旧 resetForm(:36-44): 仅双日期重填当前日(:42-43), dstatus/抬头保留旧值(旧未重置两件,
  // 与 tdhcc resetForm 显式回 '1'(:26) 形成对照)=如实按实文形制
  function lxvReset() { lxv.d1 = lxvToday(); lxv.d2 = lxvToday(); lxvLoad(1); }
  // 取消发票申请=旧 doQx(:53-79) verbatim: 无选行拦「请选择一条发票信息！」(:78); dstatus=='1'
  // 拦「无法删除，原因为该发票信息已开具」(:56-57); confirm「请确认是否删除此条数据。」(:61);
  // dstatus→'-1' 逻辑删(:67-68)→「保存成功」(:71, 无叹号)→doQuery() 刷新(:74)。
  // 新: 复用 /wb/invoices/delete(服务端逐行守卫 dstatus='1' 整批拒 WbReject=tdlb 批量文案
  // WorkbenchController:409, 本面客户端前置守卫先拦, 服务端文案为兜底=形状差异申报); 单行 atb990s
  function lxvDel() {
    if (!lxv.sel) { ElMessage.error("请选择一条发票信息！"); return; }
    if (String(lxv.sel.dstatus) === "1") { ElMessage.error("无法删除，原因为该发票信息已开具"); return; }
    ElementPlus.ElMessageBox.confirm("请确认是否删除此条数据。", "提示", { type: "warning" }).then(() => {
      api.wb("/invoices/delete", { atb990s: [lxv.sel.atb990] }).then(() => {
        ElMessage.success("保存成功"); lxvLoad(1);
      }).catch(e => ElMessage.error(e.message));
    }).catch(() => {});
  }
  // ── 315 批 T4 (I142 P5·旧 tdlx_cont.js doAdd :40-76+tdlx_dialog.js resetForm :57-72/
  // doSave :74-121·勘A 实录 work/ddcp315/315_kanA_tdlx_src.log) ──
  const lxFp = reactive({ open: false, busy: false,
    form: {}, codes1: [], codes2: [], codes3: [] });
  const FP_DETAIL = ["atb994_1", "atb994_2", "atb994_8", "atb994_3", "atb994_4", "atb994_5",
    "atb994_6", "atb994_7"]; // 旧 doSave :76-:98 八件 null→'0' 次序 verbatim
  const FP_DETAIL_ZH = { atb994_1: "人事代理服务费", atb994_2: "劳务派遣员工工资", atb994_8: "劳务派遣员工工资(保险费)",
    atb994_3: "劳务派遣服务费", atb994_4: "人事代理管理费", atb994_5: "劳务派遣管理费",
    atb994_6: "考试费", atb994_7: "外包服务费" }; // jsp :74-:123 desc verbatim
  function lxNow() {
    const d = new Date(); const p = n => String(n).padStart(2, "0");
    return d.getFullYear() + "-" + p(d.getMonth() + 1) + "-" + p(d.getDate()) + " "
      + p(d.getHours()) + ":" + p(d.getMinutes()) + ":" + p(d.getSeconds());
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
  function lxFpOpen() {
    const sel = st.grids.lx.sel;
    if (!sel) { ElMessage.error("请至少选择一条到账信息!"); return; }
    const u = api.store.oper;
    lxFp.form = { atb99z: "2", atb991: "2", aaa030: sel.aaa030 != null ? String(sel.aaa030) : " ",
      aaa031: sel.aaa031 != null ? String(sel.aaa031) : " ", dstatus: "0", atb995: "0",
      atb994: sel.atb971 != null ? String(sel.atb971) : "0",
      atb99y: sel.aac003 != null ? String(sel.aac003) : " ",
      aae019: u.aae019 || "", aae020: u.aae020 || "", aae036: lxNow(), aae013: "", atb993m: [] };
    FP_DETAIL.forEach(c => { lxFp.form[c] = ""; });
    lxFp.open = true;
    api.codes("ATB991").then(v => lxFp.codes1 = v);
    api.codes("ATB992").then(v => lxFp.codes2 = v);
    api.codes("ATB993").then(v => lxFp.codes3 = v);
  }
  // 保存=旧 doSave(:74-121) verbatim: 八明细 null/""→'0'(:76-:98)→parseFloat 八件和(:100-:101)
  // vs jsid_atb994 发票总额→「各项目金额合计与发票总额不一致，请核实!」(:118 半角叹号实锚·
  // 浮点累加比较=旧 != 松等同形)→REQ-8097c0f7d6904ed0814565c80e37b7dd save(:113-:116)→
  // 「保存成功。」(:115 句号)→弹窗不关(旧 onComplete=cont doAdd doQuery 刷新=新关弹窗时刷新)
  async function lxFpSave() {
    const det = {};
    for (const c of FP_DETAIL) { const v = (lxFp.form[c] == null || lxFp.form[c] === "") ? "0" : lxFp.form[c]; det[c] = v; }
    const sum = FP_DETAIL.reduce((acc, c) => acc + parseFloat(det[c]), 0);
    const total = lxFp.form.atb994;
    if (sum != total) { ElMessage.error("各项目金额合计与发票总额不一致，请核实!"); return; }
    lxFp.busy = true;
    try {
      await api.interaction("REQ-8097c0f7d6904ed0814565c80e37b7dd",
        { store: "tb99Store", rows: [Object.assign({}, lxFp.form, det,
          { atb993: Array.isArray(lxFp.form.atb993m) ? lxFp.form.atb993m.join(",") : (lxFp.form.atb993 || ""),
            __state: "new" })],
          aae011: api.store.oper.aae011 });
      ElMessage.success("保存成功。"); // 旧弹窗不关=新同款(关弹窗触发刷新)
    } catch (e) { ElMessage.error(e.message); }
    lxFp.busy = false;
  }
  // ── 323 批 T1 (I144 P3·旧 tdlv_cont.js doAdd :65-105/doMod :106-138/doCon :140-172·
  // 勘A 实录 work/ddcp323/323_kanA_tdlv_src.log) ──
  // 三键同构形 verbatim: 选中门「请选择一条发票信息！」(:105/:138/:170 全角叹号)→confirm 三文案
  // (:70/:111/:145)→行写 dstatus+经办六件(aae111←aae011/117←aae017/136←getCurrentDBTime/
  // 119←aae019/120←aae020/122←aae022 :74-80 同构)→REQ-e192f58b255949fbbe3b318b86102af2
  // update(:90/:123/:157·type Q method update·stores [tb99Store,tb99Store_1] 候选序首 tb99Store
  // 显式传=301 恒行)→「保存成功」(:92-94 MessageBox.alert 无标点 verbatim)→doQuery() 刷新;
  // 取消支 else return 零写面(:96-98 同构)。按钮不绑 loading=旧同形(旧三函数无 busy 形制)。
  // 选择形制=单选 sel 单行(旧 grid SelectionManager 多选循环=形状差异申报·315 lxFp 先例族);
  // '-2' 再开具=旧侧缺陷面(不限原状态·二期03卷 :157 亲读·册⑥③不搬注记)→新端开具键前置守卫拦
  // 「已作废发票不能开具」(新造文案=补强差异申报候裁); 作废/取消开具维持旧不限原状态(忠实)。
  // 服务端 REQ-e192f58b=通用 LemisBusinessMgrPoJo.update 整行 UPDATE 无状态机门(客户端门=唯一门)。
  function lvWrite(status, tip) {
    const sel = st.grids.lv.sel;
    if (!sel) { ElMessage.error("请选择一条发票信息！"); return; } // 旧 :105/:138/:170 verbatim
    ElementPlus.ElMessageBox.confirm(tip, "提示", { type: "warning" }).then(() => {
      const u = api.store.oper;
      const row = Object.assign({}, sel, { dstatus: status,
        aae111: u.aae011 || "", aae117: u.aae017 || "", aae136: lxNow(),
        aae119: u.aae019 || "", aae120: u.aae020 || "", aae122: u.aae022 || "" });
      api.interaction("REQ-e192f58b255949fbbe3b318b86102af2",
        { store: "tb99Store", rows: [row], aae011: u.aae011 }).then(() => {
        ElMessage.success("保存成功"); // 旧 :92-94 无标点 verbatim
        load("lv");
      }).catch(e => ElMessage.error(e.message));
    }).catch(() => {}); // 取消支=旧 else return 零写面
  }
  function lvAdd() {
    const sel = st.grids.lv.sel;
    if (!sel) { ElMessage.error("请选择一条发票信息！"); return; }
    if (String(sel.dstatus) === "-2") { ElMessage.error("已作废发票不能开具"); return; } // 缺陷面不搬守卫(申报候裁)
    lvWrite("1", "请确认是否开具此发票?"); // 旧 :70 verbatim
  }
  function lvMod() { lvWrite("-2", "请确认是否作废此发票?"); } // 旧 :111 verbatim·不限原状态忠实
  function lvCon() { lvWrite("0", "请确认是否取消开具此发票?"); } // 旧 :145 verbatim·不限原状态忠实
  // ── 349 批 T1 (I063 P3·旧 tdiw_cont.js :1-:126 + tdiw_dialog_addmodify.js :1-:77 亲读·
  // kanA 实录 work/ddcp349/349_kanA_tdiw_src.log) ──
  // 写腿三键整面: 新增/修改=弹窗(旧 DialogUtil「补缴信息新增」/「补缴信息修改」350×85% 宽
  // dialogData{flag:A}/{flag:M,atc400}·onComplete→doQuery=弹窗关闭后重查); 删除=confirm
  // 「请确认是否删除此条数据。」(:79 verbatim)→REQ-3e6e79c3 deleted 行→网关 tc40 拦截
  // 逻辑删(TdiwCases.deleteTc40Logical·铁律8 TC40 列改造=回执 350)→「保存成功」(:87);
  // 空选门 doMod=「请选择一条补缴信息！」(:73)/doDel=「请选择一条到账信息！」(:97 旧文案
  // quirk 如实 verbatim 不统一·候追认); 导出键=P4 不在本批。atb976_flag 死分支两支同体
  // doQuery(:67-72)=新侧弹窗关闭统一重查同末态。弹窗 17 字段(旧 jsp desc 亲读 verbatim):
  // aac002 检索带出(旧 QS configId=tc90_2 三列身份证号/姓名/单位名称)+aac003/aac004/aab004
  // 三只读+atc401..408 八录+atc409 合计只读(xmChange 四 onChange :34-40 sum toFixed(2))+
  // aae013+经办三件只读。flag=M 载入(:52-56 setCondition atc400=N→REQ-26f2b364→bind row0);
  // 选人带出(:23-33 resetForm→tc90Store atc900=N→copyFrom tc90→tc40 all/all 除 system)。
  // doSave(:67-74): isModifiedAndValidate→REQ-0b280d12→「保存成功。」(带句号 verbatim·
  // showMsg 后不关弹窗不刷新=忠实; 刷新挂弹窗 @closed=旧 onComplete→doQuery 同构);
  // 新增保存链=JPA 序列发号(seq_tc40_atc400 抬 1e7 段·349 净发现挂回执)。
  // 形制差异申报: DialogUtil→el-dialog(305 先例族); 码表 aac004=AAC004 转译=旧 renderType
  // codelist 等价(el-table :formatter 显示层·行数据零改写); 弹窗检索选人区=旧 QS 主路径
  // 同构(dabAdd 349 先例); grid sel 行即弹窗 M 态载入源(同 store 同码查询行=REQ-26f2b364
  // 重查等价·新侧省一次往返=通路差异如实记)。
  const iwFp = reactive({ open: false, isNew: false, saved: false, busy: false, row: {}, q: "", qBusy: false, qRows: [], qSel: null, delBusy: false });
  const IW_FIELDS = ["aac002", "aac003", "aac004", "aab004", "atc401", "atc402", "atc403", "atc404",
    "atc405", "atc406", "atc407", "atc408", "atc409", "aae013", "aae019", "aae036", "aae020"]; // 弹窗 17 字段(旧 jsp desc 顺序 verbatim)
  const IW_ZH = { aac002: "公民身份号码", aac003: "姓名", aac004: "性别", aab004: "单位名称",
    atc401: "补缴基数", atc402: "视同缴费月数", atc403: "实际缴费月数（含转入）", atc404: "补缴月数",
    atc405: "个人补缴", atc406: "单位补缴", atc407: "公务员补缴", atc408: "大额补缴", atc409: "合计",
    aae013: "备注", aae019: "经办人", aae036: "经办日期", aae020: "经办机构" }; // 旧 jsp :39-:147 desc verbatim
  const IW_MONEY = ["atc405", "atc406", "atc407", "atc408"]; // xmChange 四 onChange 输入位(:34-40·:141 dojo.connect jsid_atc405-408)
  const IW_EDIT = ["atc401", "atc402", "atc403", "atc404", "atc405", "atc406", "atc407", "atc408", "aae013"];
  // 旧 jsp 控件形制 kanA【4】实锚: atc401-408 plain div(无 meta readonly)=可编辑·atc405-408 加 jsid+onChange
  // =合计联动; readonly:'true'=atc409(合计 :150 meta)/aac003/aac004/aab004/aae019/aae036/aae020;
  // aac002=QuickSearch 字段内嵌弹选(meta configId=tc90_2 :55)=新检索选人区承载=形变申报
  const iwCodes = []; // AAC004 码表懒装(旧 renderType codelist lemis_codelist_aac004 等价)
  function iwCodeLoad() { if (!iwCodes.length) api.codes("AAC004").then(v => iwCodes.push(...lxOpts(v))).catch(() => {}); }
  function iwZhCode(v) { const it = iwCodes.find(x => x.v === String(v == null ? "" : v)); return it ? it.zh : (v == null ? "" : String(v)); }
  function iwFmt(row, col, val) { // 网格显示层码表转译(行数据零改写·旧 renderType codelist 等价)
    return col.property === "aac004" ? iwZhCode(val) : val;
  }
  function iwNum(v) { const n = parseFloat(v); return isNaN(n) ? 0 : n; }
  function iwSum() { // 旧 xmChange :34-40 atc409=(atc405+406+407+408).toFixed(2) 四位联动
    const r = iwFp.row;
    r.atc409 = (iwNum(r.atc405) + iwNum(r.atc406) + iwNum(r.atc407) + iwNum(r.atc408)).toFixed(2);
  }
  function iwTpl() { // flag=A resetForm(:58-66 reset)+addRow 经办三件(:59-63 aae019/020/036=getCurrentDBTime)
    const u = api.store.oper || {};
    return { aae019: u.aae019 || "", aae020: u.aae020 || "", aae036: new Date() };
  }
  function iwAdd() { // 旧 doAdd :38-51 弹「补缴信息新增」dialogData{flag:"A"}
    iwCodeLoad();
    iwFp.isNew = true; iwFp.saved = false; iwFp.row = Object.assign({}, iwTpl());
    iwFp.q = ""; iwFp.qRows = []; iwFp.qSel = null; iwFp.open = true;
  }
  async function iwMod() { // 旧 doMod :52-75 选行门「请选择一条补缴信息！」(:73)→弹「补缴信息修改」
    const g = st.grids.iw;
    if (!g.sel) { ElMessage.warning("请选择一条补缴信息！"); return; } // :73 verbatim(全角叹号)
    iwCodeLoad();
    iwFp.isNew = false; iwFp.saved = false; iwFp.row = Object.assign({}, g.sel); iwFp.open = true;
  }
  async function iwQSearch() { // 旧 QS configId=tc90_2(dialog jsp :66 meta·dialog :23-33 qsSelectAac002):
    // aac002 前缀检索 tc90Store→选行带出(copyFrom tc90→tc40 除 system 列)
    const v = (iwFp.q || "").trim(); if (!v) return;
    iwFp.qBusy = true;
    try {
      const r = await api.iquery("REQ-26f2b364799842588b187e82d4beb77d",
        { store: "tc90Store", aac002__rlike: v, page: "1", pageSize: "20" });
      iwFp.qRows = r.rows || [];
      if (!iwFp.qRows.length) ElMessage.warning("未检索到员工");
    } catch (e) { ElMessage.error(e.message); }
    iwFp.qBusy = false;
  }
  function iwPick() { // 旧 qsSelectAac002 :23-33 copyFrom(tc90 row0→tc40 row0,"all","all",["system"]):
    // 取 tc90 行映射手工对位 tc40 同名列(system 列族=经办三件由 iwTpl 预填不覆盖)
    const r = iwFp.qSel; if (!r) return;
    iwFp.row = Object.assign({}, iwTpl(), {
      atc900: r.atc900, aac001: r.aac001, aac002: r.aac002, aac003: r.aac003, aac004: r.aac004,
      aab001: r.aab001, aab004: r.aab004, aaa030: r.aaa030, aaa031: r.aaa031,
      atb930: r.atb930, atb931: r.atb931, atb900: r.atb900 });
    iwSum(); // 带出后合计随四空额归 0.00=旧 addRow 空额同态
  }
  function iwDirty() { // 旧 doSave :67 isModifiedAndValidate(form_1)=编辑件族有无改动(八录+备注)
    const orig = st.grids.iw.sel;
    if (!orig) return true;
    return ["atc401", "atc402", "atc403", "atc404", "atc405", "atc406", "atc407", "atc408", "aae013"]
      .some(c => String(iwFp.row[c] == null ? "" : iwFp.row[c]) !== String(orig[c] == null ? "" : orig[c]));
  }
  async function iwSave() {
    const row = iwFp.row;
    if (!iwFp.isNew && !iwDirty()) return; // 旧 isModifiedAndValidate 无修改静默不 POST
    iwFp.busy = true;
    try {
      const payload = Object.assign({}, row, { __state: iwFp.isNew ? "new" : "modified" });
      if (iwFp.isNew) delete payload.atc400; // 新增勿传主键(执行器协议·JPA 序列发号=349 抬段 1e7)
      await api.interaction("REQ-0b280d12ad4b4d9f863402ac1ecee592",
        { store: "tc40Store", rows: [payload], aae011: api.store.oper.aae011 }); // registry stores=[tc40Store,tc90Store] 显式传 tc40Store(301 恒行)
      ElMessage.success("保存成功。"); // 旧 dialog :74 showMsg「保存成功。」带句号 verbatim·不关弹窗不刷新=忠实
      iwFp.saved = true;
    } catch (e) { ElMessage.error(e.message); }
    iwFp.busy = false;
  }
  function iwClosed() { // 弹窗关闭→重查=旧 cont onComplete(row){doQuery()}(:48-50/:67-72 两支同体)同构
    if (iwFp.saved) load("iw");
  }
  function iwDel() { // 旧 doDel :76-98: 空选门「请选择一条到账信息！」(:97 旧文案 quirk verbatim)→
    // confirm「请确认是否删除此条数据。」(:79 verbatim)→REQ-3e6e79c3 deleted 行(网关逻辑删拦截)
    // →「保存成功」(:87 无句号 verbatim)→doQuery; 取消支静默=旧 else return(:90-91)
    const g = st.grids.iw;
    if (!g.sel) { ElMessage.warning("请选择一条到账信息！"); return; }
    ElementPlus.ElMessageBox.confirm("请确认是否删除此条数据。", "提示", { type: "warning" }).then(async () => {
      iwFp.delBusy = true;
      try {
        await api.interaction("REQ-3e6e79c35b0f4713bd5a8046b169d25b",
          { store: "tc40Store", rows: [Object.assign({}, g.sel, { __state: "deleted" })],
            aae011: api.store.oper.aae011 });
        ElMessage.success("保存成功"); // :87 verbatim(无句号·与弹窗「保存成功。」两形并存=旧面真实差异)
        load("iw");
      } catch (e) { ElMessage.error(e.message); }
      iwFp.delBusy = false;
    }).catch(() => {}); // 取消支=旧 else return 零写面
  }
  function iwShow(c) { // 弹窗只读件显示(aae036 Date→串显示=旧 getCurrentDBTime 形制族)
    const v = iwFp.row[c];
    if (c === "aae036" && v instanceof Date) {
      const q = n => String(n).padStart(2, "0");
      return v.getFullYear() + "-" + q(v.getMonth() + 1) + "-" + q(v.getDate()) + " " + q(v.getHours()) + ":" + q(v.getMinutes()) + ":" + q(v.getSeconds());
    }
    return v == null ? "" : String(v);
  }
  // ── 325 批 T1/T2 (I009 P4·旧 tdbl_cont.js doConfirm :64-119/穿梭四键 :121-216·
  // doSelectTb93Old :218-229/doSelectTb93New :55-62/resetForm :292-317/resetForm2 :321-351 活块·
  // 勘A 实录 work/ddcp325/325_kanA_tdbl_src.log) ──
  // 调转操作整面: 左网格=通用查询网格加 bl 勾选列(旧 jsid_grid_old SelectionManager 多选同形)+
  // 右网格 bl.newRows(旧 jsid_grid_new tc90Store_new 承载形变=本地行集); 穿梭四键迁移=行对象
  // push/过滤(旧 addRow(getData())+deleteSelectedRows/deleteAllRows 同构)+清两侧勾选(旧
  // clearSelection :176-177/:211-212 同构)。六门文案 verbatim 全半角叹号按实文(showMsg 族=半角)。
  // doConfirm 链 verbatim: atb930_new 门(:116)→cnt 门(:112)→hql V_AB01_TB93 atb931(:70 两空格
  // 拼串·无 registry REQ→下拉行同源 atb931=通路替换申报)→confirm「是否确定调转？」(:75)→
  // atb913 拼串两形(:79 cnt>1『等以上N名员工于』/:83 cnt=1『于』·【从 userStore.atc90x=调转前
  // 单元名称=选中行 atb931 旧 doSelectTb93Old :221-222 回填同构】【到 tb93Store_new.atb931】·
  // sysdate=yyyy-MM-dd(:78)·半角逗号「,请审核」)→atb900=userStore.atb930+";"+atb930_new(:97
  // 分号串·第一段=fields 选值·06册 :16『审核按 SUBSTR(INSTR+1)取第二段』故第一段不影响审核)→
  // REQ-047bd90ca8f54b798ed71d49ba3fab1e(:98 type M tdblService.update→网关 archiveForTransfer;
  // 旧 dc parameters 嵌套 atc900="$"串(律⑬)=新网关 atc900s 数组通路形变申报·06册 8091 实弹同族
  // 重放已验)→alert「您当前申请的《员工调转结算单元审核》已经提交成功，请等待审核！」(:101 全角
  // 叹号)→resetForm2 活块(:321-351=右单元清+右网格清+tb91 重置预置五件 atb911:'26'/atb912:'2'/
  // aae019/aae020/aae036 :336-342 verbatim·左网格不动=旧同形不自动刷新)。
  // TB91 申请信息面板 4 字段全只读(旧 jsp :173/:179/:187/:193 readonly:'true' 同形·码表转译
  // atb911=lemis_codelist_atb911/atb912=lemis_codelist_atb912→api.codes ATB911/ATB912·缺件
  // 原值回落=319 先例族); aae013 备注恒空(旧 tb91Store addRow 预置五件无 aae013=null·tb91
  // payload 不带=同效)。
  const bl = reactive({ newRow: null, newRows: [], newSel: [], atb913: "", codes11: [], codes12: [] });
  function blCodeLoad() { // 码表转译(旧 renderType codelist dataProvider 同源·ATB911/ATB912 白名单在册)
    if (!bl.codes11.length) api.codes("ATB911").then(v => bl.codes11 = lxOpts(v));
    if (!bl.codes12.length) api.codes("ATB912").then(v => bl.codes12 = lxOpts(v));
  }
  function blZh(arr, v) { // 「代码-名称」串转译显示(缺件原值回落)
    const it = (arr || []).find(x => x.v === v);
    return it ? (it.v + "-" + it.zh) : (v || "");
  }
  function blOldName() { // 调转前单元名称(旧 userStore.atc90x=doSelectTb93Old :222 选中行 atb931 同构:
    const u = st.units.find(x => String(x.atb930) === String(st.grids.bl.fv.atb930));
    return u ? u.atb931 : ""; // fields unit 行同源; 未选=""=登录上下文装载体 oper 无单元归属件差异申报)
  }
  function onUnitChange(k) { // bl 选中即查=旧 doSelectTb93Old :227 doQueryTc90ForOld() 自动查询同构
    blCodeLoad();
    if (k === "bl") load(k);
  }
  function onGridSelAll(k, rows) { // bl 左网格多选(旧 SelectionManager getSelectedRowIndexs 同构)
    if (k === "bl") st.blSel = rows;
  }
  function blToNew() { // 旧 doToNew :160-187 verbatim 门序: 同单元门(:164)先→new 门(:184)→选中门(:180)
    const atb930_new = bl.newRow ? bl.newRow.atb930 : "";
    const atb930_old = st.grids.bl.fv.atb930; // 旧 userStore.atb930=选中调转前单元(:221 同构)
    if (atb930_new && atb930_old && String(atb930_old) === String(atb930_new)) {
      ElMessage.error("无法在同一结算单元内调转!"); return;
    }
    if (atb930_new) {
      if (st.blSel.length > 0) {
        bl.newRows = bl.newRows.concat(st.blSel);
        const sel = st.blSel;
        st.grids.bl.rows = st.grids.bl.rows.filter(r => !sel.includes(r)); // 旧 deleteSelectedRows
        st.blSel = [];
      } else { ElMessage.error("请选择一条员工信息!"); return; } // 旧 :180 半角叹号
    } else { ElMessage.error("请选择调转后的结算单元!"); return; } // 旧 :184 半角叹号
  }
  function blToNewAll() { // 旧 doToNewAll :189-216 verbatim: 同单元门(:190)→new 门(:213)→cnt 门(:209)
    const atb930_new = bl.newRow ? bl.newRow.atb930 : "";
    const atb930_old = st.grids.bl.fv.atb930;
    if (atb930_new && atb930_old && String(atb930_old) === String(atb930_new)) {
      ElMessage.error("无法在同一结算单元内调转!"); return;
    }
    if (atb930_new) {
      if (st.grids.bl.rows.length > 0) {
        bl.newRows = bl.newRows.concat(st.grids.bl.rows);
        st.grids.bl.rows = []; // 旧 deleteAllRows
      } else { ElMessage.error("无可调转员工!"); return; } // 旧 :209 半角叹号
    } else { ElMessage.error("请选择调转后的结算单元!"); return; } // 旧 :213 半角叹号
  }
  function blToOld() { // 旧 doToOld :121-138 verbatim: 右网格空选门(:135)
    if (bl.newSel.length > 0) {
      st.grids.bl.rows = st.grids.bl.rows.concat(bl.newSel);
      const sel = bl.newSel;
      bl.newRows = bl.newRows.filter(r => !sel.includes(r)); // 旧 deleteSelectedRows
      bl.newSel = [];
    } else { ElMessage.error("请选择一条员工信息!"); return; } // 旧 :135 半角叹号
  }
  function blToOldAll() { // 旧 doToOldAll :140-157 verbatim: 右网格空门(:154)
    if (bl.newRows.length > 0) {
      st.grids.bl.rows = st.grids.bl.rows.concat(bl.newRows);
      bl.newRows = []; // 旧 deleteAllRows
      bl.newSel = [];
    } else { ElMessage.error("无可调转员工!"); return; } // 旧 :154 半角叹号
  }
  function blConfirm() { // 旧 doConfirm :64-119 verbatim 全链
    blCodeLoad();
    const atb930_new = bl.newRow ? bl.newRow.atb930 : "";
    if (!atb930_new) { ElMessage.error("请选择目标结算单元!"); return; } // 旧 :116 半角叹号
    const cnt = bl.newRows.length;
    if (cnt <= 0) { ElMessage.error("无可提交数据!"); return; } // 旧 :112 半角叹号
    // 旧 :69-71 hql select atb931 from V_AB01_TB93 where atb930 =  +atb930_new(两空格拼串)
    // →vl[1]=目标单元名称; 新=下拉行同源 atb931(通路替换申报·settle-units 行即 TB93/V 同源)
    const atb931 = bl.newRow.atb931;
    ElementPlus.ElMessageBox.confirm("是否确定调转？", "提示", { type: "warning" }).then(() => {
      const aac003 = bl.newRows[0].aac003;
      const sysdate = lxNow().slice(0, 10); // 旧 :78 getCurrentDBTime dateFormat 'yyyy-MM-dd'
      // 旧 :79/:83 拼串两形 verbatim(半角逗号「,请审核」)
      const atc90x = blOldName(); // 旧 userStore.atc90x(:81/:84·doSelectTb93Old :222 回填同构)
      bl.atb913 = cnt > 1
        ? aac003 + "等以上" + cnt + "名员工于" + sysdate + "申请从【" + atc90x + "】调转到【" + atb931 + "】,请审核"
        : aac003 + "于" + sysdate + "申请从【" + atc90x + "】调转到【" + atb931 + "】,请审核";
      const u = api.store.oper;
      const tb91 = { atb911: "26", atb912: "2", atb913: bl.atb913,
        atb931: atb931, // 旧 :85 setItemValue("atb931", vl[1])
        atb900: (st.grids.bl.fv.atb930 || "") + ";" + atb930_new, // 旧 :97 分号串
        aae019: u.aae019 || "", aae020: u.aae020 || "", aae036: lxNow() }; // resetForm 预置五件族
      api.interaction("REQ-047bd90ca8f54b798ed71d49ba3fab1e",
        { atc900s: bl.newRows.map(r => r.atc900), atb930: String(atb930_new), tb91: tb91,
          aae011: u.aae011 }).then(() => {
        ElementPlus.ElMessageBox.alert("您当前申请的《员工调转结算单元审核》已经提交成功，请等待审核！"); // 旧 :101 全角叹号
        blResetFace(); // 旧 resetForm2 活块: 右单元/右网格/tb91 重置(左网格不动)
      }).catch(e => ElMessage.error(e.message));
    }).catch(() => {}); // 取消支=旧 :107-109 else return 零写面
  }
  function blResetFace() { // 旧 resetForm2 :321-351 活块 verbatim: 右单元清(newRow=null)+
    bl.newRow = null;       // tb93Store_new reset+addRow(:326-328)
    bl.newRows = []; bl.newSel = []; // tc90Store_new reset(:329-330)
    bl.atb913 = "";         // tb91Store reset+addRow 预置五件(:336-342)后 atb913 回空=面板回默认
  }
  // ── 353 批 T1/T2 (I048 P3·旧 tdhac_cont.js :1-76+tdhac_cont.jsp 75 行亲读 work/ddcp353/
  // 353_kanA_tdhac_src.log·12册 05-统计查询.md §13「经营情况统计表（按单位）」三证互洽:
  // 菜单登记+ds.js rowSetName T.TJ0Z1+cont connect 5 条触发面实挂[此页无主网格无查询 REQ,
  // setInteraction 不适用=connect 即实挂]) ──
  // 硬编码页签(azba :2371 先例形·12册「无网格, 结果在 iframe 里加载报表」=TABS 通用网格形制不适用)。
  // 统计写键=接线验证形(过程已在册 TdStatCases.kt :1426-1432 TdStatJyqkProc·procName 逐字+四参
  // prm_aae002/prm_aaa030/prm_account/prm_aae011=旧 paraIn [aae002,aaa030,aae011,aae011] 恰合·
  // 341 批验过计数腿=接线非移植)。⚠红线裁量继承(卷 41·12册 §13 ⚠语义「统计是写操作(清空重灌
  // 统计中间表), 并发两经办人统计同月会互相覆盖」=jyqkTjb :786-788 DELETE+INSERT 重灌无键域隔离):
  // probe/ui 统计键只做空表单门真点拦截(零库写)·条件齐备态点击=红线不点如实记。
  // ⑥死组不搬(cont :15 aaa030_bz 取值注释死+:23-24 tc9uStore_grid/grid_1 注释死=跨域死引用·kanA 在档)。
  const hac = reactive({ ym: "", aaa030: "", aaa031: "", busy: false, src: "",
    qs: { open: false, kw: "", rows: [], busy: false } });
  hac.ym = curYm(); // 旧 page_init :11 aae002 预填当前月 yyyyMM(unieap.dateFormat 同态)
  function hacValidate() { // 旧 form_1.validate(): tj0z1Store ds 元数据 aae002/aaa030 双 nullable=false=双必录
    return !!(hac.ym && /^\d{6}$/.test(String(hac.ym)) &&
      hac.aaa030 != null && String(hac.aaa030).trim() !== "");
  }
  async function hacTj() { // 旧 doTj :34-57 verbatim 链·红线面=门过不执行(见上铁条)
    if (!hacValidate()) { ElMessage.error("请校验必录项目!"); return; } // :55-57 半角叹号
    hac.busy = true;
    try {
      await api.proc("PKG_统计报表.PRC_劳务派遣单位经营情况统计表", { // :38 proName 逐字
        prm_aae002: String(hac.ym), prm_aaa030: String(hac.aaa030),
        prm_account: api.store.oper.aae011, prm_aae011: api.store.oper.aae011 }) // :39 getUserInfo→oper.aae011(345 audit.js 先例形)
      ElMessage.success("统计成功!"); // :48 半角叹号
      hacInitPage();                   // :49 成功后 initPage 刷新
    } catch (e) { ElMessage.error(e.message); } // :41-46 errMsg alert→toast 形制族(331 nb 先例申报)
    hac.busy = false;
  }
  function hacInitPage() { // 旧 initPage :59-76 verbatim=纯读消费链(iframe 540px)
    if (!hacValidate()) { ElMessage.error("请校验必录项目!"); return; } // :74-76 半角叹号
    // :65 para 形 verbatim(&aae002=&aaa030=&aae011=); :66 reportId 注释「//tddd_dialog2表报」verbatim;
    // 通道替换=旧 WEB_APP_NAME+/Report-ResultAction.do → /wb/report-pilot/static(287 批接线先例形·
    // tddy.js :101 同构)·4a530736 不在 static 分发四支=400 诚实呈现(O04b 旧端同参=引擎错误页同形·
    // 通道替换面声明·ReportPilotController.kt :223)·报表模板迁移=池① R 系报表模板批候
    // (343 建议批次候联动·只注记不并批)
    hac.src = "/wb/report-pilot/static?reportId=4a530736-cf27-4b14-abe2-dbb6290372a2" +
      "&aae002=" + hac.ym + "&aaa030=" + hac.aaa030 + "&aae011=" + api.store.oper.aae011;
  }
  function hacReset() { // 旧 resetForm :26-32: tj0z1Store reset+addRow({})+clearStateNoEvent+
    // form_1 bind row0+aae002 预填当前月(:31 同态)
    hac.ym = curYm(); hac.aaa030 = ""; hac.aaa031 = ""; hac.src = "";
  }
  async function hacQsSearch() { // 旧 QuickSearch configId=qs_aa03(QuickSearchConfig.xml :2986-2993
    // 「FROM AA03 WHERE (aaa031 LIKE '%?%')」包含形+defaultRowNumber 30): 新通路=REQ-b073b826
    // aa03Store(353 批 live 实拍 totalCount=4·aaa031__like=包含形 单301 课 like=包含/rlike=前缀)
    const v = (hac.qs.kw || "").trim(); if (!v) return;
    hac.qs.busy = true;
    try {
      const r = await api.iquery("REQ-b073b82638ac4c27b2a6906fa12155dd",
        { store: "aa03Store", aaa031__like: v, page: "1", pageSize: "30" });
      hac.qs.rows = r.rows || [];
      if (!hac.qs.rows.length) ElMessage.warning("未检索到险金户头"); // 新面承载文案(iwQSearch 349 先例形)
    } catch (e) { ElMessage.error(e.message); }
    hac.qs.busy = false;
  }
  function hacQsPick(row) { // 旧 doSelectAa03Bz :13-19: setSelectData(getValue)+setText(row.aaa031)
    // =value=aaa030+显示=aaa031 同态; 弹窗点行即选即关(旧 popup 点行即选承载形变)
    hac.aaa030 = row.aaa030 != null ? String(row.aaa030) : "";
    hac.aaa031 = row.aaa031 || "";
    hac.qs.open = false;
  }
  function hacQsClear() { // 旧 doClearAa03Bz :20-25 clearStateNoEvent+tj0z1Store.reset()=值清同态
    hac.aaa030 = ""; hac.aaa031 = "";
  }
  // ── 331 批 T1 (I002 P3·旧 tdnb_cont.js page_init :2-17/doReset :18-22/doTj :24-43/
  // doQuery :45-51/view1 :52-67/view2 :68-86/view3 :87-103/view4 :104-120/view6 :121-137/
  // view8 :138-156·勘A 实录 scripts/ddcp331/ 勘A log·旧 cont js 157 行+5 弹窗 js/jsp 对亲读) ──
  // 统计写键 doTj verbatim: validate 门「请校验必录项!」(:26 半角叹号·aae002 空=校验失败同态)
  // →PRC_结算汇总表 [aae002+''](:30-33·新 api.proc prm_aae002 网关具名通路形变申报·appCode
  // -1 errMsg 透出=:34-38 同态)→成功即 doQuery(:40)=REQ-353af682 aae002 条件重查回填 form_2
  // (旧 9 字段=单行 form 绑定·tj0z3 一月一行)。重置 doReset(:18-22)=双 form 复位+aae002 回当月。
  // 钻取族=九 connect(:7-15 view4/5 双挂 view4·view6/7 双挂 view6·view8/9 双挂 view8)=六函数
  // 五弹窗文件七弹窗位: view1→tb93「结算单元列表」(V_AB01_TB90_TB93 全量无条件·tb93 dialog:5
  // REQ-bfc06df2)/view2→tb96 flag='0'「已结算单位列表」(aae002 条件·REQ-a6a3755a)/view3→tj0f1
  // 「未结算单位列表」(TJ0Z4 atj001='未结算单位' and aae002·tj0z4Store REQ-cca32cfa)/view4/5→
  // tb97「到账列表」(dstatus='1' and aae136 当月窗·REQ-9b8ae8ec·旧 to_date+last_day+1=新 __fx
  // ge 月首 lt 次月首同域)/view6/7→tb9a「清欠列表」(V_TB9A aae002·REQ-fd5c7a17)/view8/9→tb96
  // flag='1'「费用清单列表」(aae002 and atb96z='1'·tb96 dialog:8-10 flag 双态同文件两题)。
  // 门形制=旧各 view :53/:69/:88/:105/:122/:139 全挂 if(!id_view1.getValue()) return 静默拦
  // (钻取总闸怪状=立档 ⑥② 旧侧自身缺陷面·移植不搬裁定)→新侧九字段全可点无门=有意差异申报;
  // tb96z/atb976 两列旧 codelist 转译(blZh 缺件原值回落)·atb968/969 两列旧视图无列恒空=旧同形。
  // 码表白名单扩面=WorkbenchController /codes +ATB96Z/ATB976(PG aa10 实拍 3/3 行·弹窗 jsp
  // codelist 绑定三处实锚·jshzb 过程本体零改动)。
  const NB_STATS = [ // 9 字段(jsp :73-:134 renderType/desc verbatim·九 connect :7-15 位次)
    { c: "atj001", zh: "应结算单位数", dlg: "tb93" },
    { c: "atj001_1", zh: "已结算单位数", dlg: "tb96" },
    { c: "atj001_2", zh: "未结算单位数", dlg: "tj0f1" },
    { c: "atj002", zh: "到账笔数", dlg: "tb97" },
    { c: "atj002_1", zh: "到账总额", dlg: "tb97" },
    { c: "atj003", zh: "清欠单数", dlg: "tb9a" },
    { c: "atj003_1", zh: "清欠总额", dlg: "tb9a" },
    { c: "atj004", zh: "欠费单数", dlg: "tb96c" },
    { c: "atj004_1", zh: "欠费总额", dlg: "tb96c" },
  ];
  const NB_DLG_COLS = { // 五弹窗文件网格列(jsp cell renderType verbatim·旧 265/300/100/95px 宽省略)
    tb93: ["atb931", "aab004"],
    tb96: ["atb931", "aab004", "atb961", "atb962", "atb96z"],
    tj0f1: ["atb931", "aab004"],
    tb97: ["atb931", "atb976", "atb971", "atb973_1", "atb973", "atb974"],
    tb9a: ["atb931", "atb9a1", "atb973", "atb961", "atb962", "atb968", "atb969", "atb96z"],
  };
  const NB_DLGS = { // 七弹窗位(六函数): 五 REQ 同号直用·store 与 registry stores 同名
    tb93: { title: "结算单元列表", req: "REQ-bfc06df22aa84cbca2a4bb93f93ad76c", store: "v_ab01_tb90_tb93Store" },
    tb96: { title: "已结算单位列表", req: "REQ-a6a3755a104f42fcba21d2cdd76d78fc", store: "tb96Store", flag: "0" },
    tj0f1: { title: "未结算单位列表", req: "REQ-cca32cfa153b4396b1506e307a9c1035", store: "tj0z4Store" },
    tb97: { title: "到账列表", req: "REQ-9b8ae8ec27cd4a1b8dc62ea1c786e28a", store: "tb97Store" },
    tb9a: { title: "清欠列表", req: "REQ-fd5c7a1714274137b2e3e1dccb5078de", store: "v_tb9aStore" },
    tb96c: { title: "费用清单列表", req: "REQ-a6a3755a104f42fcba21d2cdd76d78fc", store: "tb96Store", flag: "1" },
  };
  const nb = reactive({ ym: "", stats: {}, busy: false,
    dlg: { open: false, title: "", cols: [], rows: [], busy: false },
    codes96z: [], codes976: [] });
  function nbQuery() { // 旧 doQuery(:45-51): createCondition(form_1) aae002 条件→REQ-353af682
    // →form_2 bind=新消费面 stats 单行回填(通用网格=查询腿不动 R209 母锚·旧页无网格=形状注记)
    nb.busy = true;
    api.iquery("REQ-353af68215864109a067b80c718d8225",
      { store: "tj0z3Store", aae002: String(nb.ym), page: "1", pageSize: "10" }).then(r => {
      nb.stats = (r.rows || [])[0] || {}; nb.busy = false;
    }).catch(e => { ElMessage.error(e.message); nb.busy = false; });
  }
  async function nbTj() { // 旧 doTj(:24-43) verbatim 链
    if (!nb.ym || !/^\d{6}$/.test(String(nb.ym))) { ElMessage.error("请校验必录项!"); return; } // :26 半角叹号
    nb.busy = true;
    try {
      await api.proc("PKG_统计报表.PRC_结算汇总表", { prm_aae002: String(nb.ym) }); // :30-33
      nbQuery(); // :40 成功即 doQuery
    } catch (e) { ElMessage.error(e.message); } // :34-38 appCode=-1 errMsg 透出(alert→toast 形制族)
    nb.busy = false;
  }
  function nbReset() { // 旧 doReset(:18-22): form_1+form_2 复位+aae002 回当月(:21)
    nb.ym = curYm(); nb.stats = {};
  }
  function nbOpenDlg(kind) { // 六函数钻取(旧 :52-156): 钻取总闸不搬(立档 ⑥② 裁定=有意差异)
    const d = NB_DLGS[kind];
    nb.dlg.title = d.title; nb.dlg.cols = NB_DLG_COLS[kind]; nb.dlg.rows = []; nb.dlg.open = true;
    const q = { store: d.store, page: "1", pageSize: "200" };
    if (d.flag !== undefined) q.aae002 = String(nb.ym); // tb96 dialog :6 aae002 条件
    if (d.flag === "1") q.atb96z = "1";                 // tb96 dialog :8-10 flag='1' → and atb96z='1'
    if (kind === "tj0f1") { q.atj001 = "未结算单位"; q.aae002 = String(nb.ym); } // tj0f1 dialog :6 verbatim
    if (kind === "tb9a") q.aae002 = String(nb.ym);      // tb9a dialog :6 verbatim
    if (kind === "tb97") {                              // tb97 dialog :6: dstatus='1' and aae136 当月窗
      q.dstatus = "1";
      const ym = String(nb.ym);
      const first = ym.slice(0, 4) + "-" + ym.slice(4, 6) + "-01";
      const dt = new Date(Number(ym.slice(0, 4)), Number(ym.slice(4, 6)) - 1, 1);
      dt.setMonth(dt.getMonth() + 1); // 旧 last_day(...)+1 = 次月首同域
      const nx = dt.getFullYear() + "-" + String(dt.getMonth() + 1).padStart(2, "0") + "-01";
      q.__fx = JSON.stringify([{ c: "aae136", o: "ge", v: first }, { c: "aae136", o: "lt", v: nx }]);
    }
    if (!nb.codes96z.length) api.codes("ATB96Z").then(v => nb.codes96z = lxOpts(v));
    if (!nb.codes976.length) api.codes("ATB976").then(v => nb.codes976 = lxOpts(v));
    nb.dlg.busy = true;
    api.iquery(d.req, q).then(r => { nb.dlg.rows = r.rows || []; nb.dlg.busy = false; })
      .catch(e => { ElMessage.error(e.message); nb.dlg.busy = false; });
  }
  // ── I001 P3(333 批): tdna 提醒事项管理整面(旧 tdna_cont.js :1-311 亲读) ──
  const NA_STATS = [ // 8 字段(jsp :65/:71/:89/:95/:101/:117/:123/:129 页面标签 verbatim·与 ds 标签异者从页面·旧 connect :6-7/:11-16 位次; atj0163 折子号余额不足3个月无 connect 无页面字段=孤儿列立档⑥①)
    { c: "atj016a", zh: "当月协议到期", dlg: "tb90" },
    { c: "atj016b", zh: "下月协议到期", dlg: "tb901" },
    { c: "atj0161", zh: "当月合同到期", dlg: "tc901" },
    { c: "atj016c", zh: "下月合同到期", dlg: "tc902" },
    { c: "atj0164", zh: "欠费清单", dlg: "tb93" },
    { c: "atj0162", zh: "当月达龄", dlg: "tc903" },
    { c: "atj016d", zh: "三个月内达龄", dlg: "tc904" },
    { c: "atj016f", zh: "半年内达龄", dlg: "tc905" },
  ];
  const NA_TC90_COLS = ["aac002", "aac003", "aac004", "aac006", "atc90x", "atb90r", "atc90a", "atc90b", "atc90c", "atc90d", "atc90p", "aaa101", "aaa203", "atc90pa", "aaa111", "aaa603", "atc90w", "aaa121", "aaa503", "aae00b"]; // TC90 弹窗 fixed 2+header 18 命名列(jsp cell verbatim·尾空 cell 省略)
  const NA_DLG_COLS = { // 四弹窗文件网格列(旧 jsp header cell renderType verbatim)
    tb90: ["aab004", "atb904", "atb906", "atb907"],
    tb901: ["aab004", "atb904", "atb906", "atb907"],
    tc901: NA_TC90_COLS, tc902: NA_TC90_COLS, tc903: NA_TC90_COLS,
    tc904: NA_TC90_COLS, tc905: NA_TC90_COLS,
    tb93: ["atb931", "aae002", "atc937", "atb961", "atb962", "atb96z"],
  };
  const NA_DLGS = { // 八弹窗位(旧 title verbatim cont js :35/:51/:115/:131/:147/:163/:179/:195)
    tb90: { title: "单位派遣协议查看" },
    tb901: { title: "单位派遣协议查看" },
    tc901: { title: "当月合同到期查看" },
    tc902: { title: "下月合同到期查看" },
    tc903: { title: "当月达龄查看" },
    tc904: { title: "三个月内达龄查看" },
    tc905: { title: "半年内达龄查看" },
    tb93: { title: "欠费账期查看" },
  };
  const na = reactive({ stats: {}, busy: false,
    dlg: { open: false, title: "", cols: [], rows: [], busy: false },
    codes: {} }); // 码表懒装: atb904/aac004/atb90r/atc90a/atc90p/atc90pa/atc90w/aab00e/atb934/atb96z
  function naTj() { // 旧 doTj(:288-303): PKG_RCPQ_TJ.PRC_WARM_SUGGESTION [aae011+''](:290-292)
    // →appCode=-1 alert errMsg(:294-298)→成功即 doQuery(:300); 旧无校验门(页无录入件)
    na.busy = true;
    api.proc("PKG_RCPQ_TJ.PRC_WARM_SUGGESTION", { prm_aae011: String(api.store.oper.aae011 || "") }) // 具名通路形变申报(旧 lemis.util.getProcedure 位置参 paraIn)
      .then(() => naQuery()) // :300 成功即 doQuery
      .catch(e => ElMessage.error(e.message)) // :294-298 errMsg 透出(alert→toast 形制族)
      .finally(() => { na.busy = false; }); // busy 复位恒行(317 课)
  }
  function naQuery() { // 旧 doQuery(:305-311): REQ-02c91bcc tj016Store→id_form 单行回填
    // R287 判词: 旧回填不按用户过滤(旧 setInteraction 后直 query=全行集·form 绑首行=回填可能
    // 非本人行=旧缺陷面)维持不搬(I002 总闸先例形)——新侧恒 aae011=本经办人
    api.iquery("REQ-02c91bccee684125a20e2b4370dc17a6",
      { store: "tj016Store", aae011: String(api.store.oper.aae011 || ""), page: "1", pageSize: "10" })
      .then(r => { na.stats = (r.rows || [])[0] || {}; })
      .catch(e => ElMessage.error(e.message));
  }
  function naOpenDlg(dlg) { // 八函数钻取(旧 :29-204): 各自 self-gate if(!id_atj016X.getValue())
    // 静默 return=未算不出弹照搬(na.stats 值 undefined/null/'' 拦·'0' 串真值可弹空窗=旧同态);
    // 承载形变申报: 动态列 el-dialog 单壳(旧四弹窗文件四壳)+TC90 弹窗内查询 form/行双击
    // tdbb 二级详情不搬(旧 dialog 内活件·单333 T1 承载形变制)
    if (!dlg) return;
    const fld = NA_STATS.find(f => f.dlg === dlg);
    const v = na.stats[fld.c];
    if (v === undefined || v === null || v === "") return; // 旧 getValue() 空静默拦同态
    const d = dlg === "tc901" ? "tc901" : dlg;
    na.dlg.title = NA_DLGS[d].title; na.dlg.cols = NA_DLG_COLS[d]; na.dlg.rows = []; na.dlg.open = true;
    const codesNeed = { tb90: ["ATB904"], tb901: ["ATB904"],
      tc901: ["AAC004", "ATB90R", "ATC90A", "ATC90P", "ATC90PA", "ATC90W", "AAB00E"],
      tc902: ["AAC004", "ATB90R", "ATC90A", "ATC90P", "ATC90PA", "ATC90W", "AAB00E"],
      tc903: ["AAC004", "ATB90R", "ATC90A", "ATC90P", "ATC90PA", "ATC90W", "AAB00E"],
      tc904: ["AAC004", "ATB90R", "ATC90A", "ATC90P", "ATC90PA", "ATC90W", "AAB00E"],
      tc905: ["AAC004", "ATB90R", "ATC90A", "ATC90P", "ATC90PA", "ATC90W", "AAB00E"],
      tb93: ["ATB96Z", "ATB934", "ATC937"] }[d] || [];
    codesNeed.forEach(cat => { if (!na.codes[cat]) api.codes(cat).then(vv => na.codes[cat] = lxOpts(vv)).catch(() => {}); });
    na.dlg.busy = true;
    api.wb("/tdna-drill?kind=" + encodeURIComponent(d)
      + "&aae011=" + encodeURIComponent(String(api.store.oper.aae011 || ""))
      + "&isleader=" + encodeURIComponent(String(api.store.oper.isleader || "0")))
      .then(r => { na.dlg.rows = r || []; na.dlg.busy = false; })
      .catch(e => { ElMessage.error(e.message); na.dlg.busy = false; });
  }
  const NA_CODE_OF = { atb904: "ATB904", aac004: "AAC004", aab00e: "AAB00E", atb90r: "ATB90R",
    atc90a: "ATC90A", atc90p: "ATC90P", atc90pa: "ATC90PA", atc90w: "ATC90W",
    atb96z: "ATB96Z", atb962: "ATB934", atc937: "ATC937" }; // 旧弹窗 jsp renderType codelist 绑定 verbatim(atb962 列绑 atb934 码表=tdna_dialog_TB93.jsp :34 原样)
  function naCell(c, row) { // 码表列转义(blZh 同形); 无码表类原值直显(aae002 费用清单月 lemis_codelist_aae002 PG aa10 零行=码表缺如实申报)
    const cat = NA_CODE_OF[c];
    if (cat && na.codes[cat]) return blZh(na.codes[cat], row[c]);
    return row[c] == null ? "" : String(row[c]);
  }
  // ── I032 P3(303 批): dab 编辑域整腿(旧 tddab_cont.js :20-:46 亲读) ──
  // 旧形=QS 选人→jsid_form_tc90 表单(bbb001 工资帐号唯一可编辑 jsp:129/:132)→btn_save doSave:
  // validate 门「请校验必录项!」(:32)→isModifiedAndValidate 门(:22 无修改静默不 POST)→
  // REQ-08b24c93 update(:23)→「保存成功」(:26)。btn_add→resetForm(:35-:46): addRow 模板预填
  // {aae100:'1', aae011/017/019/020=本用户, aae036=当前时间}→bind row0(:7 connect)。QS 选人
  // qsSelect(:10-:19)=resetForm→query atc900=row.atc900→bind 查回行(已存在 TC90 行)⇒保存写腿
  // 实际语义=改已存在员工工资帐号(册面判语); addRow INSERT 分支 TC90 NOT NULL 族(aac002 等)
  // 未由模板覆盖=边缘路径不复刻(如实申报)。
  // 形制差异申报: QS 选人→网格选行+弹窗编辑(azbb/I071 承载形变先例同族); 新增键=模板预填+
  // 检索选人区(旧 QS 主路径同构); REQ-08b24c93 registry stores=[tc90Store] 单支显式传(301 批
  // 候选序恒行); 码表转译列不复刻(296 先例族)。
  const dabEdit = reactive({ open: false, isNew: false, row: {}, busy: false, q: "", qBusy: false, qRows: [], qSel: null });
  const DAB_FIELDS = ["aac003", "aac002", "aac004", "aac006", "atc901", "aae005", "ccc001",
    "atc90f", "atb90r", "atc90x", "atb904", "aab004", "aab004_1", "bbb001", "aae019", "aae020", "aae036"]; // 旧 jsp :41-:152 17 字段族(aab004/aab004_1 为单位两件)
  function dabTpl() { // resetForm :35-:46 模板预填同构
    const u = api.store.oper || {};
    return { aae100: "1", aae011: u.aae011 || "", aae017: u.aae017 || "", aae019: u.aae019 || "",
      aae020: u.aae020 || "", aae036: new Date() };
  }
  function dabEditOpen() { // 网格选行→弹窗(选行门=新面固有·lxv 文案形制)
    const g = st.grids.dab;
    if (!g.sel) { ElMessage.warning("请选择一条工资账号信息！"); return; }
    dabEdit.isNew = false; dabEdit.row = Object.assign({}, g.sel); dabEdit.open = true;
  }
  function dabAdd() { // 旧 btn_add→resetForm 模板预填(:7 connect)·检索选人区替代旧 QS(承载形变申报)
    dabEdit.isNew = true; dabEdit.row = Object.assign({}, dabTpl()); dabEdit.q = "";
    dabEdit.qRows = []; dabEdit.qSel = null; dabEdit.open = true;
  }
  async function dabQSearch() { // 旧 qsSelect :10-:19 同构: 前缀检索→选行带出(bind 查回行)
    const v = (dabEdit.q || "").trim(); if (!v) return;
    dabEdit.qBusy = true;
    try {
      const r = await api.iquery("REQ-470083e72d86488fb7a69019c3361af1",
        { store: "tc90Store", aac003__like: v, page: "1", pageSize: "20" });
      dabEdit.qRows = r.rows || [];
      if (!dabEdit.qRows.length) ElMessage.warning("未检索到员工");
    } catch (e) { ElMessage.error(e.message); }
    dabEdit.qBusy = false;
  }
  function dabPick() { if (dabEdit.qSel) { dabEdit.row = Object.assign({}, dabEdit.qSel); dabEdit.isNew = false; } }
  async function dabSave() {
    const row = dabEdit.row;
    if (row.bbb001 == null || String(row.bbb001).trim() === "") { ElMessage.error("请校验必录项!"); return; } // 旧 validate 门 :32 文案 verbatim
    const orig = st.grids.dab.sel;
    if (!dabEdit.isNew && orig && String(row.bbb001) === String(orig.bbb001)
      && String(row.atc900) === String(orig.atc900)) return; // 旧 isModifiedAndValidate(:22)=无修改静默不 POST
    dabEdit.busy = true;
    try {
      await api.interaction("REQ-08b24c93930d40c88de55e16ec4f24bc",
        { store: "tc90Store", rows: [Object.assign({}, row, { bbb001: row.bbb001, __state: "modified" })],
          aae011: api.store.oper.aae011 }); // registry stores=[tc90Store] 单支·显式传(301 恒行)
      ElMessage.success("保存成功"); // 旧 :26 verbatim
      dabEdit.open = false; load("dab");
    } catch (e) { ElMessage.error(e.message); }
    dabEdit.busy = false;
  }
  function dabShow(c) { // 弹窗字段显示(bbb001 唯一可编辑=旧 jsp:129/:132; aae036 Date→串显示)
    const v = dabEdit.row[c];
    if (c === "aae036" && v instanceof Date) {
      const p = n => String(n).padStart(2, "0");
      return v.getFullYear() + "-" + p(v.getMonth() + 1) + "-" + p(v.getDate()) + " " + p(v.getHours()) + ":" + p(v.getMinutes()) + ":" + p(v.getSeconds());
    }
    return v == null ? "" : String(v);
  }
  // ── I044 P3(303 批): hdd tb96 费用清单钻取整面(旧 tdhdd_cont.js 亲读) ──
  // 旧形=btn_query_fy「查看费用清单」隐藏但连接活(page_init :5 connect＋:10 display:none 双证)
  // →doViewTb96(:31-:47): 选行门「请选择一条发票信息！」(:45)→取 atb960→DialogUtil 弹
  // tdhdd_dialog_tb96.jsp「费用清单详细」550/0.95 宽 dialogData{atb960}→弹窗 page_init(tb96
  // dialog .js :4-:12): setCondition "atb960 = X"→REQ-9a5280276b8d4e9dabc1ee51e1d1777b(registry
  // stores=[tb96Store] 单支)→23 列网格(fixed 5: atb931/aae002/atc937/atb961/atb96z＋header 18)
  // ＋btn_close。doViewTb97 到账详细=活函数但 JSP 无 tb97 键无 connect=死函数不搬(如实记)。
  // 隐藏活键→新侧可见可用重建=A55 同族口径; 码表转译列(aae002/atc937/atb96z codelist)显示
  // 原值不复刻=296 先例族。
  const fy96 = reactive({ open: false, busy: false, rows: [], atb960: null });
  const FY96_FIXED = ["atb931", "aae002", "atc937", "atb961", "atb96z"];
  const FY96_HDR = ["atb962", "atb969", "atb968", "atb96a", "atb968_dw", "atb968_gr",
    "atb963_dw", "atb963_gr", "atb964_dw", "atb964_gr", "atb965_dw", "atb965_gr",
    "atb966_dw", "atb966_gr", "atb967_dw", "atb967_gr", "aae019", "aae036"]; // 弹窗 jsp fixed 5+header 18 verbatim(23 列); 其中 15 列(atb969/atb968/atb96a+12 个 _dw/_gr)在 TB96 物理列(26)与实体映射(24 键, atb96y/atb96x 不映射)均不存在→旧侧行集(8091 重放 REQ-9a52802 24 键实拍 work/ddcp303/ora_fy96_replay_303.log)恒不含→旧网格恒空列; 新侧 el-table 对行集无键列自然渲染空=行为一致
  function fy96Open() {
    const g = st.grids.hdd;
    if (!g.sel) { ElMessage.error("请选择一条发票信息！"); return; } // 旧 :45 文案 verbatim
    fy96.atb960 = g.sel.atb960; fy96.rows = []; fy96.open = true; fy96Load();
  }
  async function fy96Load() {
    if (fy96.atb960 == null) return;
    fy96.busy = true;
    try {
      const r = await api.iquery("REQ-9a5280276b8d4e9dabc1ee51e1d1777b",
        { store: "tb96Store", atb960: String(fy96.atb960), page: "1", pageSize: "200" });
      fy96.rows = r.rows || [];
    } catch (e) { ElMessage.error(e.message); }
    fy96.busy = false;
  }
  // ── I023 P3(305 批): df 明细域+模板弹窗+4 写键整腿(旧 tddf_cont.js/tddf_dialog_addAa80 亲读) ──
  // 旧形=主网格(AA80 aa80Store_L pageSize1000·服务端 orderby aaa802 desc,aae036 desc
  // =applicationContext-aa80Store_L.datastore.xml:123·I023册 ⑤1「无排序键」勘正实锚)+
  // 明细网格 jsid_grid_aa81(aa81Store·jsp :49 edit rowEdit singleClickEdit·6 列 fixed
  // aaa901/aaa902+header acb208/aae019/020/036)+4 写键(新增模板 jsid_add/新增工资细项
  // jsid_add_aa81/保存 jsid_save/删除工资细项 jsid_del)+QS 弹窗。unieap Status 常量
  // (Row.js:4-8/unieap-all.js 双证): NEWMODIFIED=1/NOTMODIFIED=2/DATAMODIFIED=3——
  // 旧 doCheckSelectAa81 :94「status==2(未改行)且 grid.isModified」=有未存改动时不许
  // 换行编辑; 旧 doSave :133-:135 全行 2→3 重标=全行重合并(服务端 merge 同值零写=净态
  // 等价·新侧仅脏行 delta 如实申报)。
  // 通道五码(registry :2521-:2580): REQ-tddf_cont-Q(查询·stores 候选序首 aa80Store_L,
  // 明细显式传 aa81Store)/REQ-tddf_cont-U(doSaveAa81 SERVICE·rows+aae011 网关 :310-:315
  // 契约·新行 INSERT+AA90 按(atb900,atb930)组克隆=TddCases.kt:161-:200)/REQ-ca7139469
  // (update 通用·__state:deleted 按主键)/REQ-tddf_dialog_addAa80-Q(弹窗修改支回显·旧
  // dialogData{} 唯一入口恒空=不可达死路径如实记)/REQ-tddf_dialog_addAa80-U(doSaveAa80
  // SERVICE·{aa80,aae011} 契约网关 :303-:308·aaa802='1' 新支清其余默认+修改支=旧 HQL
  // bug 忠实报错 TddCases.kt:135-:156)。删除关联门=模板级 count(AA90 by aaa800)(旧
  // :26 checkIsHave)→REQ-tdda_dialog_mod-aa90Store-Q 同实体查询码承接(跨页直用先例族·fy96/lxv 同款)。码表下拉不复刻(296 先例族): aaa901 自由码值输入(现网在用值域
  // 1-12=PG 实拍 2026-12-10)/acb208·aaa802 收敛 {0,1}(运行时实拍 616:1/396:1·'1'=默认
  // 模板=doSaveAa80 切换支实锚)。
  const dfd = reactive({ rows: [], sel: null, edit: null, editOrig: null, busy: false,
    page: 1, total: 0, pageSize: 10 }); // 明细域(旧 jsid_grid_aa81 承载); edit=当前编辑行(singleClickEdit 同构·editOrig=脏判基线)
  const dfDlg = reactive({ open: false, busy: false, row: {} }); // 工资模板维护弹窗(仅新增支可达=旧同款)
  function dfdDirty() { // grid.isModified 同构: 编辑行有未存改动(新行恒脏=NEWMODIFIED)
    if (!dfd.edit) return false;
    if (dfd.edit.__state === "new") return true;
    const strip = r => { const o = Object.assign({}, r); delete o.__state; return JSON.stringify(o); };
    return strip(dfd.edit) !== strip(dfd.editOrig);
  }
  function dfdOnMaster(row) { // 旧 doCheckSelect :187-:194: 主行点击带出(无脏门=未存明细随主行切换丢失=旧同款)
    dfd.edit = null; dfd.editOrig = null; dfd.sel = null;
    dfd.rows = []; dfd.total = 0; dfd.page = 1;
    if (row && row.aaa800 != null) dfdLoad(1);
  }
  async function dfdLoad(page, size) { // 旧 :188-:193 setCondition aaa800+REQ-tddf_cont-Q
    const sel = st.grids.df.sel;
    if (!sel || sel.aaa800 == null) return;
    dfd.page = page || 1; if (size) dfd.pageSize = size;
    dfd.busy = true;
    try {
      const r = await api.iquery("REQ-tddf_cont-Q", { store: "aa81Store",
        aaa800: String(sel.aaa800), sort: "aaa901,aae036", order: "asc,asc",
        page: String(dfd.page), pageSize: String(dfd.pageSize) }); // 排序=旧 aa81Store datastore orderby「aaa901,aae036」双升 verbatim(applicationContext-aa81Store.datastore.xml:131·单311 引擎多键扩形后双键真形收编·306「次键单列形制不达」申报升格销账)
      dfd.rows = r.rows || []; dfd.total = r.totalCount || 0;
    } catch (e) { ElMessage.error(e.message); }
    dfd.busy = false;
  }
  function dfdRowClick(row) { // 行点击=选行+进编辑(singleClickEdit 同构); 旧 doCheckSelectAa81 :93-:102 门
    dfd.sel = row;
    if (dfd.edit && row !== dfd.edit && dfdDirty()) {
      ElMessage.error("请先保存再修改!"); // 旧 :96 verbatim
      return;
    }
    dfd.edit = row; dfd.editOrig = Object.assign({}, row); // edit=行实例(模板编辑态判 ===s.row·305 勘A 自勘: 拷贝致编辑态永不激活)
  }
  function dfdAdd() { // 旧 doAddAa81 :150-:172
    const g = st.grids.df;
    if (!g.sel) { ElMessage.error("请先选择工资模板信息!"); return; } // 旧 :153 verbatim
    if (dfdDirty()) { ElMessage.error("请先保存再新增!"); return; } // 旧 :157 verbatim
    const u = api.store.oper || {};
    const row = { __state: "new", aaa800: g.sel.aaa800, aaa901: "", aaa902: "", acb208: "",
      aae019: u.aae019 || "", aae020: u.aae020 || "", aae036: new Date() }; // 旧 :161-:166 模板 verbatim(aaa901/902/acb208 旧 addRow 不预填=编辑器留空待填)
    dfd.rows.push(row); dfd.edit = row; dfd.editOrig = Object.assign({}, row); // edit=实例(勘A 同上)
    dfd.sel = dfd.rows[dfd.rows.length - 1];
  }
  async function dfdAaa902(v) { // 旧 doAaa902 :53-:90(el-input @change=编辑器提交时·unieap onChange 同拍)
    const fixed = String(v == null ? "" : v).replace(/,/g, "，"); // 旧 :55 半角逗号转全角
    if (fixed !== v) dfd.edit.aaa902 = fixed;
    const val = fixed;
    if (!val) return;
    try {
      const r = await api.iquery("REQ-tddf_cont-Q", { store: "aa81Store",
        aaa800: String(dfd.edit.aaa800), aaa902: val, page: "1", pageSize: "50" });
      const rowsDb = r.rows || [];
      const srvCount = dfd.edit.__state === "new" ? (r.totalCount || 0)
        : rowsDb.filter(x => String(x.aaa810) !== String(dfd.editOrig.aaa810)).length; // 旧 :62-:64 修改支排自身 aaa810
      const inGrid = dfd.rows.filter(x => x.aaa902 === val && x !== dfd.sel).length + 1; // 旧 :76-:89 行内 countValue(含自身>1=他人重名)
      if (srvCount > 0 || inGrid > 1) {
        ElMessage.error("该细项名称已经存在，不允许重复。"); // 旧 :66-:73/:83-:89 verbatim(alert→toast 形制)
        dfd.edit.aaa902 = ""; // 旧 :71/:87 编辑器清值
      }
    } catch (e) { ElMessage.error(e.message); }
  }
  async function dfdSave() { // 旧 doSave :130-:148
    if (!dfdDirty()) return; // 旧 :131 isModifiedAndValidate 无修改静默(303 dab 同款先例)
    const e = dfd.edit;
    const miss = [["aaa901", "工资项目"], ["aaa902", "工资细项名称"], ["acb208", "冻结标记"]]
      .find(([c]) => e[c] == null || String(e[c]).trim() === "");
    if (miss) { ElMessage.error("[" + miss[1] + "]校验未通过"); return; } // 必录校验形制(271 azba 五件同款·label=aa81Store.ds.js metaData verbatim)
    dfd.busy = true;
    try {
      await api.interaction("REQ-tddf_cont-U",
        { rows: [Object.assign({}, e)], aae011: api.store.oper.aae011 }); // SERVICE 契约 {rows,aae011}=网关 :310-:315(非通用信封·304 形制判例适用面=update 通道)
      ElMessage.success("保存成功!"); // 旧 :139 verbatim
      dfd.edit = null; dfd.editOrig = null;
      dfdLoad(1); // 旧 :140-:145 存后按主网格选中 aaa800 重查
    } catch (err) { ElMessage.error(err.message); }
    dfd.busy = false;
  }
  async function dfdDel() { // 旧 doDel :18-:51
    if (!dfd.sel) { ElMessage.error("请先选择一条工资细项信息!"); return; } // 旧 :21 verbatim
    const sel = dfd.sel;
    dfd.busy = true;
    try {
      const r = await api.iquery("REQ-tdda_dialog_mod-aa90Store-Q", { store: "aa90Store",
        aaa800: String(sel.aaa800), page: "1", pageSize: "1" }); // 旧 :26 checkIsHave: AA90 关联门=模板级(aaa800)
      if ((r.totalCount || 0) > 0) {
        ElMessage.error("已经与结算单位关联，不能删除!"); // 旧 :27 verbatim
        dfd.busy = false; return;
      }
      const ok = await ElementPlus.ElMessageBox.confirm("是否确定删除该工资明细项目？", "提示",
        { type: "warning" }).then(() => true).catch(() => false); // 旧 :31 verbatim(MessageBox.confirm→ElMessageBox 先例)
      if (!ok) { dfd.busy = false; return; }
      await api.interaction("REQ-ca7139469c57400aa99fc390fb578490", { store: "aa81Store",
        rows: [{ __state: "deleted", aaa810: sel.aaa810 }], aae011: api.store.oper.aae011 }); // update 通道物理删同款(铁律 8 改造清单候选·忠实不顺手改)
      ElMessage.success("保存成功!"); // 旧 :37 verbatim
      if (dfd.edit === sel || (dfd.edit && String(dfd.edit.aaa810) === String(sel.aaa810))) { dfd.edit = null; dfd.editOrig = null; }
      dfd.sel = null;
      dfdLoad(dfd.page); // 旧 :38-:42 删后重查
    } catch (e) { ElMessage.error(e.message); }
    dfd.busy = false;
  }
  function dfDlgOpen() { // 旧 doAddAa80 :115-:128(修改支不可达=dialogData{} 唯一入口恒空·仅新增支)
    const u = api.store.oper || {};
    dfDlg.row = { aaa801: "", aaa802: "", aae013: "", aae019: u.aae019 || "",
      aae020: u.aae020 || "", aae036: new Date() }; // 旧 dialog initPage :42-:48 addRow 模板 verbatim
    dfDlg.open = true;
  }
  function dfDlgClosed() { // 旧父 onComplete resetForm(:124-:126)=弹窗关闭时主网格重查+明细 reset
    load("df");
    dfd.edit = null; dfd.editOrig = null; dfd.sel = null; dfd.rows = []; dfd.total = 0; dfd.page = 1;
  }
  async function dfDlgSave() { // 旧 dialog doSave :9-:28(新增支·aaa800 恒空)
    const r0 = dfDlg.row;
    if (r0.aaa801 == null || String(r0.aaa801).trim() === "") { ElMessage.error("[模板名称]校验未通过"); return; } // label=aa80Store.ds.js metaData verbatim
    if (r0.aaa802 == null || String(r0.aaa802).trim() === "") { ElMessage.error("[是否默认模板]校验未通过"); return; }
    dfDlg.busy = true;
    try {
      const q = await api.iquery("REQ-tddf_dialog_addAa80-Q", { store: "aa80Store",
        aaa801: String(r0.aaa801), page: "1", pageSize: "1" }); // 旧 :15 HQL 重名门(新增支不排自身)
      if ((q.totalCount || 0) > 0) {
        ElMessage.error("【模板名称】不能重复!"); // 旧 :18 verbatim
        dfDlg.busy = false; return;
      }
      await api.interaction("REQ-tddf_dialog_addAa80-U",
        { aa80: Object.assign({}, r0), aae011: api.store.oper.aae011 }); // SERVICE 契约 {aa80,aae011}=网关 :303-:308; aaa802='1' 新支清其余默认(TddCases :144-:151; 修改支忠实报错=不可达)
      ElMessage.success("保存成功!"); // 旧 :23 verbatim(弹窗不关=旧 save 回调同款·关时父刷新 dfDlgClosed)
    } catch (e) { ElMessage.error(e.message); }
    dfDlg.busy = false;
  }
  function dfFmt(v) { // 经办日期 Date→串显示(dabShow 同款)
    if (v instanceof Date) {
      const p = n => String(n).padStart(2, "0");
      return v.getFullYear() + "-" + p(v.getMonth() + 1) + "-" + p(v.getDate()) + " " + p(v.getHours()) + ":" + p(v.getMinutes()) + ":" + p(v.getSeconds());
    }
    return v == null ? "" : String(v);
  }
  function onGridSel(k, r) { // 主网格选行(原内联箭头改函数: df 页签挂明细带出钩·其余页签行为不变)
    st.grids[k].sel = r;
    if (k === "df") dfdOnMaster(r);
  }
  function onSave(k, row) {
    const t = TABS.find(x => x.key === k);
    if (!t.save) return;
    api.interaction(t.save, { rows: [row] }).then(r => {
      ElMessage.success("已保存"); load(k);
    }).catch(e => ElMessage.error("保存失败: " + e.message));
  }
  // ── azba 家族表单(桥单 104 补面: azba/azbb/azbd 同族一次表单化) ──
  // 单345 波A 扩面: tab1/2/3(旧 azba_cont.jsp tab1「个人基本信息」/tab2「教育背景」/tab3
  // 「工作简历」三页签)＋删除腿+导入弹窗壳+jybj/gzjl 弹窗(承载形变·旧弹窗 500×800)
  const azba = reactive({ field: "aac003", q: "", rows: [], row: null, busy: false, saving: false,
    tab: "1", d0: [], b0: [], sel0: [], selB: [], codes: {}, imp: false,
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
  const AZBA_REQUIRED = ["aae00c", "cab299", "aac013", "aae00p", "aae00r"];
  // 文案权威=旧 az/b/a/ac01Store.ds.js label 实文(cab299=「现户籍所在地」:176, 非.field-zh
  // 典值「现户籍所在地编码」——az/b/c 版才是带编码 label, azba 页 include az/b/a 版, 铁律 10)。
  const AZBA_ZH = { aae00c: "手机号", cab299: "现户籍所在地", aac013: "招工性质",
    aae00p: "用工性质", aae00r: "是否海外人员" };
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
  const AZBA_CODE_CATS = { aac0d2: "AAC0D2", aac0d3: "AAC0D3", aac0d6: "AAC0D6", atc011: "ATC011",
    aac037: "AAC037", aac038: "AAC038", aac039: "AAC039", aac041: "AAC041", aac042: "AAC042",
    aac0d7: "AAC0D7", aac043: "AAC043", aac0b1: "AAC0B1", aac015: "AAC015", aac0b6: "AAC0B6", aac0b8: "AAC0B8" };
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
  // ═══ 单313 I010/I005 bo/bc 弹窗域(旧 tdbo_cont.js:26-:44+tdbb_dialog_detail.js 全形+tdbc 三键三窗) ═══
  // I010 bo 行双击: 旧 connect(jsid_grid onRowDblClick→openDialog :26) dialogData{atc900,atb930,aac001}
  // 三参实传(考据盘档 313_kanA_dialog_family.md T1)→弹 tdbb_dialog_detail「员工详细信息」550×1200
  const BOD_TB93 = [["atb931","结算单元名称"],["atb904","协议类别"],["aab004","单位名称"],["aab00a","单位编号"],
    ["atb905","协议签订日期"],["atb906","协议开始日期"],["atb907","协议终止日期"],["atb934","是否提前开票"],
    ["atb935","开票类别"],["atb90ad","结算方式"],["atb90y","是否代发工资"],["atb90aa","代发情况"],["atb90ab","工资发放日"]];
  const BOD_G1 = [["aac002","公民身份号码"],["aac003","姓名"],["aac004","性别"],["aac006","出生日期"],["atc901","年龄"],
    ["aac005","民族"],["aac024","政治面貌"],["aac033","健康状况"],["aae005","联系电话"],["aac017","婚姻状况"],
    ["aab299","户口所在地"],["aac025","籍贯"],["aae008","邮编"],["aae00d","邮箱"],["aac007","参加工作时间"],
    ["atc90r","是否困难户"],["aae009","档案号码"],["aac011","文化程度"],["aac180","毕业学校"],["aac181","毕业时间"],
    ["aac183","所学专业"],["aac015","国家职业资格等级"],["aac184","取得职业资格日期"],["aca112","职业(工种)资格"],
    ["aac185","取得专技资格日期"],["bac014","专业技术职务"],["atc90t1","1寸照片","ph"],["atc90t2","身份证复印件","ph"],
    ["atc90t3","户口本复印件","ph"],["atc902","联系地址"],["aac009","户口性质"],["aae00a","职工号"],
    ["aac013","招工性质"],["aae00p","用工性质"]];
  const BOD_G2 = [["aab004_1","部门"],["atc909","用工方式"],["atc90a","合同类别"],["atc90f","合同签订类型"],
    ["atc90b","合同首签日期"],["atc90c","合同开始日期"],["atc90d","合同终止日期"],["atc907","工时制度"],
    ["atc908","岗位"],["atc905","转正劳动报酬"],["atb90ab","工资发放日"],["atc90af","是否老员工"],
    ["atc90aa","有无试用期"],["atc90ab","试用期开始时间"],["atc90ac","试用期截止时间"],["atc90ad","试用期劳动报酬"],
    ["atc90ae","转正日期"],["atc90aw","是否黑名单"],["atc90al","签订退休三方协议日期"],["atc904","参保时间"],
    ["atc90ai","是否补缴社保"],["atc90at","是否补缴公积金"],["atc9wc","新增原因"],["aae00b","员工号"]];
  const BOD_G3 = [["atc90aj","退休三方协议类别"],["atc90ak","退休时间"],["atc90al","签订退休三方协议日期"],
    ["atc90am","是否收管理费"],["atc90an","代办退休服务费"]];
  const BOD_G4 = [["atc90g","是否参保"],["atc90h","在职人员参保类型"],["aaa001","社保个人编号"],["aaa002","养老编号"],
    ["aaa003","医保卡编号"],["atc9v1","个人客户号"],["aaa101","参保属地"],["aaa401","是否参加养老保险"],
    ["aaa402","是否参加医疗保险"],["aaa403","是否参加失业保险"],["aaa404","是否参加工伤保险"],
    ["aaa405","是否参加生育保险"],["aaa406","是否参加商业意外险"],["aaa301","养老缴费基数"],["aaa302","医保缴费基数"],
    ["aaa304","失业缴费基数"],["aaa305","工伤缴费基数"],["aaa306","生育缴费基数"],["aaa407","是否缴纳公积金"],
    ["aaa303","公积金缴费基数"],["aaa121","公积金参保属地"],["atb90s","默认公积金比例（%）"]];
  const BOD_G5 = [["bbb001","工资帐号"],["aae013","合同备注"],["aae019","经办人"],["aae020","经办机构"],["aae036","经办日期"]];
  // I005 bc htbg 双轨族(与后端 /wb/tdbc-htbg-save dual 白名单 84 项同源·旧 initPage X/X_ setItemValue 族)
  const HTB_DUALS = ["atc909", "atc90a", "atc90b", "atc90c", "atc90d", "atc90g", "atc90h",
    "aaa001", "aaa002", "aaa003", "aaa004", "aaa005", "aaa100", "aaa101", "aaa110",
    "aaa111", "aaa120", "aaa121", "aaa130", "aaa131", "aaa201", "aaa202", "aaa203",
    "aaa208", "aaa301", "aaa302", "aaa303", "aaa304", "aaa305", "aaa306", "aaa401",
    "aaa402", "aaa403", "aaa404", "aaa405", "aaa406", "aaa407", "aaa501", "aaa502",
    "aaa503", "aaa508", "aaa601", "aaa602", "aaa603", "aaa608", "aaa901", "aaa902",
    "aaa903", "aaa908", "aac002", "aac003", "aac004", "aac005", "aac006", "aac012",
    "atc904", "atc905", "atc90u", "atc90p", "atc90pa", "atc90pb", "atc90w", "atc90ah",
    "atc90aj", "atc90ak", "atc90al", "atc90am", "atc90an", "atb90a", "atb90b", "atb90s",
    "atb90c", "atb90ad", "bbb001", "bbb002", "aae005", "aae006", "aae00p", "aae00b",
    "aab004_1", "aaa803", "atc90av", "atc90r"];
  // 旧 initPage 非 leader 12 组 disabled verbatim(:745-:760)
  const HTB_LEADER_OFF = ["atc90p_", "aaa203_", "aaa208_", "atc90pa_", "aaa603_", "aaa608_",
    "atc90pb_", "aaa903_", "aaa908_", "atc90w_", "aaa503_", "aaa508_"];
  // htbg 7 FieldSet 行布局(313_htbg_rows.txt 行级抽取 verbatim·[列,标签,只读]; 空标签=旧无标签隐藏载体列)
  const HTB_GROUPS = [
    { t: "员工基本信息", rows: [
      [["aac002","公民身份号码",1],["aac003","姓名",1],["atc921","变更日期",1]],
      [["atc909","用工方式",1],["aac012","个人身份(变更前)",1],["aac012_","个人身份(变更后)",0]],
      [["atc90b","合同签订日期(变更前)",1],["atc90c","合同开始日期(变更前)",1],["atc90d","合同终止日期(变更前)",1]],
      [["atc90b_","合同签订日期(变更后)",0],["atc90c_","合同开始日期(变更后)",0],["atc90d_","合同终止日期(变更后)",0]],
      [["atc905","",1],["atb90a","单位服务费月标准（元/人）",1],["atb90b","个人承担服务费月标准（元/人）",1]],
      [["atc905_","",0],["atb90a_","单位服务费月标准（元/人）(变更后)",0],["atb90b_","个人承担服务费月标准（元/人）(变更后)",0]],
      [["bbb001","工资帐号(变更前)",1],["bbb002","发放银行(变更前)",1],["aae005","联系电话(变更前)",1]],
      [["bbb001_","工资帐号(变更后)",0],["bbb002_","发放银行(变更后)",0],["aae005_","联系电话(变更后)",0]],
      [["aae006","家庭住址(变更前)",1],["atb90c","是否个人社保单位承担(变更前)",1],["aae00p","",1]],
      [["aae006_","家庭住址(变更后)",0],["atb90c_","是否个人社保单位承担(变更后)",0],["aae00p_","",0]],
      [["aaa803","大额医疗承担方式(变更前)",1],["aab004_1","部门(变更前)",1],["aae00b","员工号(变更前)",1]],
      [["aaa803_","大额医疗承担方式(变更后)",0],["aab004_1_","部门(变更后)",0],["aae00b_","员工号(变更后)",0]],
      [["atc90av","工资结束年月(变更前)",1]],
      [["atc90av_","工资结束年月(变更后)",0]]] },
    { t: "社保变更信息(1)", rows: [
      [["aaa401","是否参加社保(变更前)",1],["aaa100","社保参保属地(代码)(变更前)",1]],
      [["aaa401_","是否参加社保(变更后)",0],["aaa100_","社保参保属地(代码)(变更后)",0]],
      [["aaa201","社保报增年月(变更前)",1],["aaa202","社保停保年月（前台）(变更前)",1],["aaa301","社保缴费基数(变更前)",1]],
      [["aaa201_","社保报增年月(变更后)",0],["aaa202_","社保停保年月（前台）(变更后)",0],["aaa301_","社保缴费基数(变更后)",0]]] },
    { t: "医保变更信息(2)", rows: [
      [["aaa402","是否参加医保(变更前)",1],["aaa110","医保参保属地(代码)(变更前)",1]],
      [["aaa402_","是否参加医保(变更后)",0],["aaa110_","医保参保属地(代码)(变更后)",0]],
      [["aaa601","医保报增年月(变更前)",1],["aaa602","医保停保年月（前台）(变更前)",1],["aaa302","医保缴费基数(变更前)",1]],
      [["aaa601_","医保报增年月(变更后)",0],["aaa602_","医保停保年月（前台）(变更后)",0],["aaa302_","医保缴费基数(变更后)",0]]] },
    { t: "工伤变更信息(3)", rows: [
      [["aaa404","是否参加工伤(变更前)",1],["aaa130","工伤参保属地(代码)(变更前)",1]],
      [["aaa404_","是否参加工伤(变更后)",0],["aaa130_","工伤参保属地(代码)(变更后)",0]],
      [["aaa901","工伤报增年月(变更前)",1],["aaa902","工伤停保年月（前台）(变更前)",1],["aaa305","工伤缴费基数(变更前)",1]],
      [["aaa901_","工伤报增年月(变更后)",0],["aaa902_","工伤停保年月（前台）(变更后)",0],["aaa305_","工伤缴费基数(变更后)",0]]] },
    { t: "公积金变更信息(4)", rows: [
      [["aaa407","是否缴纳公积金(变更前)",1],["aaa120","公积金参保属地(代码)(变更前)",1]],
      [["aaa407_","是否缴纳公积金(变更后)",0],["aaa120_","公积金参保属地(代码)(变更后)",0]],
      [["aaa501","公积金报增年月(变更前)",1],["aaa502","公积金停保年月（前台）(变更前)",1],["aaa303","公积金缴费基数(变更前)",1]],
      [["aaa501_","公积金报增年月(变更后)",0],["aaa502_","公积金停保年月（前台）(变更后)",0],["aaa303_","公积金缴费基数(变更后)",0]],
      [["atb90s","默认公积金比例(%)(变更前)",1]],
      [["atb90s_","默认公积金比例(%)(变更后)",0]]] },
    { t: "保险参保信息（修改请慎重）(5)", rows: [
      [["atc90p","社保参保状态(变更前)",1],["aaa203","社保实际参保年月(变更前)",1],["aaa208","社保参保业务办理年月(变更前)",1]],
      [["atc90p_","社保参保状态(变更后)",0],["aaa203_","社保实际参保年月(变更后)",0],["aaa208_","社保参保业务办理年月(变更后)",0]],
      [["atc90pa","医保参保状态(变更前)",1],["aaa603","医保实际参保年月(变更前)",1],["aaa608","医保参保业务办理年月(变更前)",1]],
      [["atc90pa_","医保参保状态(变更后)",0],["aaa603_","医保实际参保年月(变更后)",0],["aaa608_","医保参保业务办理年月(变更后)",0]],
      [["atc90pb","工伤参保状态(变更前)",1],["aaa903","工伤实际参保年月(变更前)",1],["aaa908","工伤参保业务办理年月(变更前)",1]],
      [["atc90pb_","工伤参保状态(变更后)",0],["aaa903_","工伤实际参保年月(变更后)",0],["aaa908_","工伤参保业务办理年月(变更后)",0]],
      [["atc90w","公积金参保状态(变更前)",1],["aaa503","公积金实际参保年月(变更前)",1],["aaa508","公积金参保业务办理年月(变更前)",1]],
      [["atc90w_","公积金参保状态(变更后)",0],["aaa503_","公积金实际参保年月(变更后)",0],["aaa508_","公积金参保业务办理年月(变更后)",0]]] },
    { t: "经办信息", rows: [
      [["aae019","经办人",1],["aae020","经办机构",1],["aae036","经办日期",1]],
      [["atb911","审核类型",1],["atb912","审核标志",1],["atb913","审核内容","edit"]]] }
  ];
  // jbxx 48 字段 4 FieldSet(313_jsp_field_extract.log verbatim·RO=旧 meta readonly)
  const JBX_G1 = [["aac002","公民身份号码",1],["aac003","姓名",1],["age","年龄",1],["aac004","性别",1],
    ["aac005","民族",0],["aac006","出生日期",1],["aac009","户口性质",0],["aac024","政治面貌",0],
    ["aac033","健康状况",0],["aac017","婚姻状况",0],["aae005","联系电话",0],["aac007","参加工作时间",0],
    ["aae00c","手机号",0],["aae00d","邮箱",0],["aae00e","传真",0],["aae00f","qq号码",0],["aae00g","微信号",0],
    ["aae008","邮编",0],["atc90r","是否困难户",0],["acc029","是否有残疾证",0],["acc030","残疾证号码",0],
    ["acc0m1","就业创业证号",0],["aae00n","原就业援助证号",0],["aab299","原户籍所在地编码",0],
    ["aac025","籍贯",0],["cab299","现户籍所在地编码",0],["aab301","居住所在地区划",0],
    ["aae006","现居住地详细地址",0],["aae007","家庭详细地址",0]];
  const JBX_G2 = [["aac011","文化程度",0],["aac181","毕业时间",0],["aac182","所学专业",0],["aac180","毕业学校",0]];
  const JBX_G3 = [["aac015","国家职业资格等级",0],["aac184","取得职业资格日期",0],["aca111","职业(工种)资格",0],
    ["aac185","取得专技资格日期",0],["aac014","专业技术职务",0]];
  const JBX_G4 = [["aae00a","职工号",1],["aae00b","员工号",1],["bbb001","银行账户",0],["aae00h","项目负责人",0],
    ["aae00i","项目负责人手机号",0],["aac013","招工性质",0],["aae00p","用工性质",0],["aae00r","是否海外人员",0],
    ["aae00m","档案号",0],["aae009","档案所在地",0]];

  function jbxAge() { // 旧 age=解析回填显示列(AC01 无 age 实体列·aac006 推算只读显示)
    const b = st.jbx.form.aac006;
    if (!b) return "—";
    const d = new Date(String(b).slice(0, 10).replace(/-/g, "/"));
    return isNaN(d.getTime()) ? "—" : String(Math.floor((Date.now() - d.getTime()) / 31557600000));
  }
  function boV(row, c) { const v = row[c]; return v === undefined || v === null || v === "" ? "—" : String(v); }
  function onDbl(k, row) { if (k === "bo") boDetOpen(row); }
  async function boDetOpen(row) {
    if (!row) return;
    const d = st.bod; d.row = {}; d.tb93 = {}; d.note = ""; d.fls3 = false; d.open = true; d.busy = true;
    try {
      // 旧 initPage(:22-:46): tc90Store_detail atc900=→REQ-tdbb_dialog_detail-tc90Store-query(store 显式传)
      const r1 = await api.iquery("REQ-tdbb_dialog_detail-tc90Store-query", { store: "tc90Store_detail", atc900: String(row.atc900) });
      d.row = (r1.rows || [])[0] || {};
      d.fls3 = String(d.row.atc90ah) === "1"; // 旧 atc90ah=="1"→fls_3(退休三方协议)显
      // 旧 aae013=getValueByHql AC01 by aac001→id_aae013; 新=REQ-1fe596ab store ac01Store 同实体承接
      const r0 = await api.iquery("REQ-1fe596abb2e244bd82f5f0c09cec6b31", { store: "ac01Store", aac001: String(row.aac001) });
      d.note = ((r0.rows || [])[0] || {}).aae013 || "";
      const r2 = await api.iquery("REQ-tdbb_dialog_detail-tc90Store-query", { store: "v_ab01_tb90_tb93Store", atb930: String(row.atb930) });
      d.tb93 = (r2.rows || [])[0] || {};
    } catch (e) { ElMessage.error(e.message); }
    d.busy = false;
  }
  // ── I005 bc①jbxx「基本信息变更(不审核)」(旧 openAc01 :73-:96+tdbc_dialog_jbxx.js 29 行) ──
  async function jbxOpen(row) {
    if (!row) { ElMessage.error("请选在一条数据进行修改!"); return; } // 旧选中门>0 同文案 verbatim
    const d = st.jbx; d.open = true; d.busy = true; d.form = {}; d.saved = "";
    try {
      const r = await api.iquery("REQ-1fe596abb2e244bd82f5f0c09cec6b31", { store: "ac01Store", aac001: String(row.aac001) });
      d.form = Object.assign({}, (r.rows || [])[0] || {});
      d.saved = JSON.stringify(d.form); // isModified 判基线
    } catch (e) { ElMessage.error(e.message); }
    d.busy = false;
  }
  function jbxDirty() { return JSON.stringify(st.jbx.form) !== st.jbx.saved; }
  async function jbxSave() {
    const d = st.jbx;
    if (!jbxDirty()) return; // 旧 isModifiedAndValidate: 无修改静默不发(304 恒行)·JSP 零 required=校验直过
    d.busy = true;
    try {
      await api.interaction("REQ-04f337436d384a9481042ed511ca1805",
        { store: "ac01Store", aae011: api.store.oper.aae011,
          rows: [Object.assign({}, d.form, { __state: "modified" })] });
      ElMessage.success("保存成功。"); // 旧 jbxx.js doSave :15 verbatim
      d.saved = JSON.stringify(d.form);
    } catch (e) { ElMessage.error(e.message); }
    d.busy = false;
  }
  // ── I005 bc②mod1「变更基本信息」(旧 doModify1 :131-:158+tdbc_dialog_mod1.js 177 行) ──
  async function mod1Open(row) {
    if (!row) { ElMessage.error("请选在一条数据进行修改!"); return; } // 旧选中门>0 同文案 verbatim
    try {
      const g = await api.wb("/tdbc-mod1-gate?atc900=" + encodeURIComponent(row.atc900));
      if (g.hit) { ElMessage.error("该派遣员工存在未审核的基本信息变更申请,请先处理再进行变更!"); return; } // 旧 :138 verbatim(半角标点)
    } catch (e) { ElMessage.error(e.message); return; }
    const d = st.mod1; d.open = true; d.busy = true; d.form = {}; d.atb913 = "";
    try {
      const r = await api.iquery("REQ-tdbc_dialog_mod1-query", { store: "tc90Store", atc900: String(row.atc900) });
      const o = (r.rows || [])[0] || {};
      const oper = api.store.oper;
      // 旧 initPage tc92Store addRow 16 字段 verbatim(双轨快照+atb911='25' atb912='1'+经办三件)
      d.form = { atc900: o.atc900, aac001: o.aac001, atc921: api.nowLocal(),
        aac002: o.aac002 || "", aac002_: o.aac002 || "", aac003: o.aac003 || "", aac003_: o.aac003 || "",
        aac004: o.aac004 || "", aac004_: o.aac004 || "", aac006: o.aac006 || "", aac006_: o.aac006 || "",
        atb911: "25", atb912: "1", aae019: oper.aae019 || "", aae020: oper.aae020 || "" };
    } catch (e) { ElMessage.error(e.message); }
    d.busy = false;
  }
  function mod1NameChange() { // 旧 doSetAtb913(:50-:70) verbatim(姓名 onChange)
    const d = st.mod1, f = d.form;
    if (f.aac003_ !== null && f.aac003_ !== undefined && f.aac003_ !== f.aac003) {
      const sysdate = api.fmtD(api.nowLocal()); // 旧 dateFormat(getCurrentDBTime,'yyyy-MM-dd')
      d.atb913 = (f.aac002_ !== null && f.aac002_ !== undefined && f.aac002_ !== f.aac002)
        ? f.aac003 + "于" + sysdate + "申请变更身份证号码、姓名,请审核!"
        : f.aac003 + "于" + sysdate + "申请变更姓名,请审核!";
    } else {
      ElMessage.error("姓名未发生变化!"); // 旧 :68 verbatim
      f.aac003_ = "";
      d.atb913 = "";
    }
  }
  async function mod1IdBlur() { // 旧 doCheckAac002(:73-:126): 同值 return→PRC_PARSE_AAC002 等价端点
    const d = st.mod1, f = d.form;
    if (!f.aac002_ || f.aac002_ === f.aac002) return;
    try {
      const r = await api.wb("/parse-aac002?aac002=" + encodeURIComponent(f.aac002_) +
        "&aae011=" + encodeURIComponent(api.store.oper.aae011 || ""));
      if (r.appCode !== 1) {
        ElementPlus.ElMessageBox.alert("身份证号码不符合规则"); // 旧 :80 verbatim(无标点)
        f.aac002_ = ""; f.aac004_ = ""; f.aac006_ = ""; d.atb913 = "";
        return;
      }
      if (r.dupName) {
        ElMessage.error("该身份证号码在系统中的姓名为【" + r.dupName + "】!"); // 旧 :97 verbatim(半角叹号)
        f.aac002_ = ""; f.aac004_ = ""; f.aac006_ = ""; d.atb913 = "";
        return;
      }
      f.aac002_ = r.aac002; f.aac004_ = r.aac004 || ""; f.aac006_ = r.aac006 || "";
      const sysdate = api.fmtD(api.nowLocal());
      // 旧 :109-:115 verbatim(此支 atb913 无叹号! 与 doSetAtb913 有叹号差=verbatim 保留)
      d.atb913 = (f.aac003_ && f.aac003 !== f.aac003_)
        ? f.aac003 + "于" + sysdate + "申请变更身份证号码、姓名,请审核"
        : f.aac003 + "于" + sysdate + "申请变更身份证号码,请审核";
    } catch (e) { ElMessage.error(e.message); }
  }
  async function mod1Save() { // 旧 doSave(:18-:47)
    const d = st.mod1, f = d.form;
    if (f.aac002_ !== f.aac002 || f.aac003_ !== f.aac003) { // isModified: 有修改才走必录+门
      if (!f.aac002_) { ElMessage.error("[公民身份号码]校验未通过"); return; } // initPage setRequired(aac002_1)
      if (!f.aac003_) { ElMessage.error("[姓名]校验未通过"); return; }       // initPage setRequired(aac003_)
      if (f.aac003_ === f.aac003 && f.aac002_ === f.aac002) { ElMessage.error("无变更项目!"); return; } // 旧 :25 verbatim
      d.busy = true;
      try {
        // 旧 saveWithOther×2 pk 互链→服务端单事务等价(链形变如实申报·/wb/tdbc-mod1-save)
        await api.wb("/tdbc-mod1-save", { tc92: Object.assign({}, f, { atb913: d.atb913 || null }),
          aae011: api.store.oper.aae011 });
        d.open = false;
        ElementPlus.ElMessageBox.alert("您当前申请的《员工基本信息变更》已经提交成功，请等待审核！"); // 旧 cont :150-:153 verbatim
      } catch (e) { ElMessage.error(e.message); }
      d.busy = false;
    } // 无修改=旧 isModifiedAndValidate 静默不发(304 恒行)
  }
  // ── I005 bc③htbg「变更合同信息(审核)」(旧 doModifySh :27-:70+tdbc_dialog_htbg.js 790 行) ──
  async function htbOpen(row) {
    if (!row) { ElMessage.error("请选在一条数据进行修改!"); return; } // 旧选中门==1 精确(单选网格同拦·承载形变)
    try {
      const g = await api.wb("/tdbc-htbg-gate?atc900=" + encodeURIComponent(row.atc900));
      if (g.hit1) { ElMessage.error("该派遣员工存在未审核的合同信息变更申请,请先处理再进行变更!"); return; } // 旧 :35 verbatim
      if (g.hit2) { ElMessage.error("该派遣员工存在未处理的审核不通过信息,请先处理再进行变更!"); return; } // 旧 :41 verbatim
    } catch (e) { ElMessage.error(e.message); return; }
    const d = st.htb; d.open = true; d.busy = true; d.form = {}; d.leader = api.isLeader();
    try {
      const r = await api.iquery("REQ-fad2557f56dc406fa8e9424a92b7b8a8", { store: "tc90Store_tmp", atc900: String(row.atc900) });
      const o = (r.rows || [])[0] || {};
      const oper = api.store.oper;
      const f = { atc900: o.atc900, aac001: o.aac001, atc921: api.nowLocal(),
        aac002: o.aac002 || "", aac003: o.aac003 || "", aac004: o.aac004 || "",
        atc904: o.atc904 || "", atb911: "21", atb912: "1",
        aae019: oper.aae019 || "", aae020: oper.aae020 || "" };
      HTB_DUALS.forEach(c => { const v = o[c] === undefined || o[c] === null ? "" : o[c]; f[c] = v; f[c + "_"] = v; }); // 双轨快照
      d.form = f;
      // 旧 tb91 atb913 verbatim(:751 姓名+"于"+atc921+"信息变更，请审核"·时间形制 nowLocal→fmtDT 微差异申报)
      d.atb913 = (o.aac003 || "") + "于" + api.fmtDT(api.nowLocal()) + "信息变更，请审核";
    } catch (e) { ElMessage.error(e.message); }
    d.busy = false;
  }
  async function htbSave() { // 旧 doSave(:31-:56): isValidate(JSP 零 required=直过)→confirm verbatim
    const d = st.htb;
    let ok = true;
    try { await ElementPlus.ElMessageBox.confirm("是否确认提交变更信息，提交后将不能进行修改。", "提示", { type: "warning" }); }
    catch (e) { ok = false; }
    if (!ok) return;
    d.busy = true;
    try {
      // 旧 saveWithOther×2(tc92Store_cb atb910=atc900/tb91 atb912='2' atb91z=0→pk 互链)→服务端单事务等价
      await api.wb("/tdbc-htbg-save", { tc92: Object.assign({}, d.form, { atb913: d.atb913 }),
        aae011: api.store.oper.aae011 });
      d.open = false;
      ElementPlus.ElMessageBox.alert("您当前申请的《员工合同信息变更》已经提交成功，请等待审核！"); // 旧 :58 verbatim
      load("bc"); // 旧 onComplete doQuery verbatim
    } catch (e) { ElMessage.error(e.message); }
    d.busy = false;
  }

  function onMountedAll() {
    const q = new URLSearchParams(location.search);
    const sub = q.get("sub");
    if (sub && st.grids[sub]) st.tab = sub; // ?tab=query&sub=hm 深链接
    if (st.tab === "na") naTj(); // 深链接 na: 旧 page_init :21 doTj 自执行照搬(不走通用 load)
    else load(sub && st.grids[sub] ? sub : "hb"); // 深链接加载链接页签自身(否则空网格: 无 tab-change 事件)
    nb.ym = curYm(); // 旧 tdnb page_init :6 id_aae002 预置当月(:1 aae002_=当月 yyyyMM)同态
  }

  WB.pages.query = {
    template: `
    <div class="page">
      <el-tabs v-model="st.tab" @tab-change="k=>{ if(k==='na') naTj(); else if(!st.grids[k].rows.length) load(k) }">
        <el-tab-pane v-for="t in gridTabs" :key="t.key" :name="t.key" :label="t.label">
          <div class="kv">{{ t.note }}</div>
          <el-form inline size="small" style="margin:4px 0" @submit.prevent>
            <el-form-item v-for="fd in (t.fields || [])" :key="fd.col" :label="fd.label">
              <el-select v-if="fd.kind === 'unit'" v-model="st.grids[t.key].fv[fd.col]" clearable filterable
                         :loading="st.unitsBusy" placeholder="选择结算单元" style="width:240px"
                         @change="onUnitChange(t.key)">
                <el-option v-for="u in st.units" :key="u.atb930" :value="String(u.atb930)"
                           :label="u.atb931 + '(' + u.atb930 + ')'"/>
              </el-select>
            </el-form-item>
            <el-form-item label="条件列">
              <el-select v-model="st.grids[t.key].f.col" clearable placeholder="选字段" style="width:150px">
                <el-option v-for="c in st.grids[t.key].filterable" :key="c" :value="c"
                           :label="zh(c) + '(' + c + ')'"/>
              </el-select>
            </el-form-item>
            <el-form-item label="值">
              <el-input v-model="st.grids[t.key].f.val" placeholder="等值或前缀" style="width:160px"
                        @keyup.enter="load(t.key)"/>
            </el-form-item>
            <el-form-item label="匹配">
              <el-select v-model="st.grids[t.key].f.mode" style="width:90px">
                <el-option value="eq" label="精确"/>
                <el-option value="like" label="前缀"/>
              </el-select>
            </el-form-item>
            <wb-dsf-tip :menu="'人才派遣管理(查询与事项)'" :page="t.page" area="查询" btn="查询"
              note="GET REQ-Q→QueryExecutor(回填清单自动解析 store; 条件列等值/字符串列前缀 LIKE xx%)">
              <el-button type="primary" size="small" :loading="st.grids[t.key].busy" @click="load(t.key)">查询</el-button>
            </wb-dsf-tip>
            <el-button size="small" @click="clearF(t.key)">清条件</el-button>
            <wb-dsf-tip v-if="t.key === 'lv'" menu="人才派遣管理(资金管理)" :page="t.page" area="工具栏" btn="开具发票"
              note="旧 btn_add→doAdd(tdlv_cont.js:65-105): 选中门「请选择一条发票信息！」(:105 全角叹号)→confirm「请确认是否开具此发票?」(:70 verbatim)→行写 dstatus='1'+经办六件(aae111←aae011/117←aae017/136←getCurrentDBTime/119←aae019/120←aae020/122←aae022 :74-80)→REQ-e192f58b update(:90)→「保存成功」(:92 无标点 verbatim)→doQuery 刷新; '-2' 再开具=旧侧缺陷面(不限原状态·二期03卷:157·册⑥③不搬注记)→新端前置守卫拦「已作废发票不能开具」(补强差异申报候裁); 单选单行=形状差异(旧多选循环·315 lxFp 先例族)">
              <el-button size="small" type="primary" @click="lvAdd()">开具发票</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'lv'" menu="人才派遣管理(资金管理)" :page="t.page" area="工具栏" btn="作废发票"
              note="旧 btn_mod→doMod(tdlv_cont.js:106-138): confirm「请确认是否作废此发票?」(:111 verbatim)→dstatus='-2'(:115)+同经办六件→REQ-e192f58b update(:123)→「保存成功」→doQuery; 作废操作人列族 AAE111/117/136(角色清单 :180-181「作废操作人代码」); 不限原状态=旧同款忠实">
              <el-button size="small" type="warning" @click="lvMod()">作废发票</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'lv'" menu="人才派遣管理(资金管理)" :page="t.page" area="工具栏" btn="取消开具"
              note="旧 btn_con→doCon(tdlv_cont.js:140-172): confirm「请确认是否取消开具此发票?」(:145 verbatim)→dstatus='0'(:149)+同经办六件→REQ-e192f58b update(:157)→「保存成功」→doQuery; 不限原状态=旧同款忠实">
              <el-button size="small" type="danger" @click="lvCon()">取消开具</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'iw'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="新增"
              note="旧 btn_add→doAdd(tdiw_cont.js:38-51): DialogUtil 弹 tdiw_dialog_addmodify.jsp「补缴信息新增」350×85% 宽 dialogData{flag:'A'}→弹窗 resetForm 模板预填(经办三件 aae019/020/036=getCurrentDBTime)+QS 快查选人带出(tc90→tc40 copyFrom)→录八额 xmChange 联动合计→doSave REQ-0b280d12→「保存成功。」→关弹窗 onComplete doQuery; 新=el-dialog 弹窗+检索选人区(旧 QS 主路径同构·dabAdd 先例); TC40 新增键=JPA 序列发号(seq_tc40_atc400 抬 1e7 段·349 净发现挂回执)">
              <el-button size="small" type="primary" @click="iwAdd()">新增</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'iw'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="修改"
              note="旧 btn_mod→doMod(tdiw_cont.js:52-75): 选行门「请选择一条补缴信息！」(:73 verbatim)→弹「补缴信息修改」dialogData{flag:'M',atc400}→弹窗 setCondition atc400=N→REQ-26f2b364 载行 bind; atb976_flag 死分支两支同体 doQuery(:67-72)=关弹窗统一重查同末态; 弹窗 doSave 同新增链→「保存成功。」(dialog:74 带句号 verbatim·不关弹窗)">
              <el-button size="small" type="warning" @click="iwMod()">修改</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'iw'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="删除"
              note="旧 btn_del→doDel(tdiw_cont.js:76-98): 空选门「请选择一条到账信息！」(:97 旧文案 quirk verbatim 如实不统一·候追认)→confirm「请确认是否删除此条数据。」(:79 verbatim)→deleteRow+REQ-3e6e79c3 save→「保存成功」(:87 无句号 verbatim)→doQuery; 取消支静默(:90-91); 旧物理删链=LemisBusinessMgr.update→HibernateTemplate.delete(javap 反汇编亲读·work/ddcp349 kanA【7】)→铁律8 TC40 列改造=网关 deleted 行拦截逻辑删 TdiwCases.deleteTc40Logical(等价面三断: iw 主网格 bae_void='0' 固定过滤查询不见+物理 COUNT 不减+值域'1')">
              <el-button size="small" type="danger" :loading="iwFp.delBusy" @click="iwDel()">删除</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'lx'" menu="人才派遣管理(资金管理)" :page="t.page" area="工具栏" btn="历史开票记录"
              note="旧 btn_ls→tdlx_dialog_view1 弹窗(299 池② I142 P6 补面): doQuery :16-35 非 leader atb99z='2' and aae011=经办人/leader 仅 atb99z='2'; setPageSize(-1)=全量→新分页=形制差异; setOrder aae036 desc; REQ-231acdbd 同号直用; 弹窗 4 键 查询/重置/取消发票申请/关闭; atb99y 旧 like %v% 包含→新前缀=有意差异">
              <el-button size="small" type="warning" @click="lxvOpen()">历史开票记录</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'lx'" menu="人才派遣管理(资金管理)" :page="t.page" area="工具栏" btn="开发票申请"
              note="旧 btn_add(:cont :40-76)→doAdd: 选中门「请至少选择一条到账信息!」(半角叹号 :76 实锚)→行取 aac003/aaa030/aaa031+atb971 parseFloat 累加→「发票信息新增」弹窗(tdlx_dialog.jsp 17 字段 8 明细)→doSave(:74-121) 八明细 null→'0'+合计门「各项目金额合计与发票总额不一致，请核实!」(:118 半角)→REQ-8097c0f7d6904ed0814565c80e37b7dd INSERT TB99→「保存成功。」不关弹窗; 新=单选网格单行(旧多选累加=形状差异申报); atb994_8 弹窗可录·历史列表不显=旧同形状(P8 裁处不搬)">
              <el-button size="small" type="primary" @click="lxFpOpen()">开发票申请</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'hdd'" menu="人才派遣管理(资金管理)" :page="t.page" area="工具栏" btn="查看费用清单"
              note="旧 btn_query_fy 隐藏但连接活(tdhdd_cont.js:5 connect＋jsp:10 display:none 双证=A55 同族口径→新侧可见可用重建): doViewTb96(:31-47) 选行门「请选择一条发票信息！」→atb960→弹「费用清单详细」(550/0.95 宽)→弹窗 setCondition atb960=X→REQ-9a52802(store=tb96Store 单支显式传)→23 列(fixed 5+header 18 verbatim); 旧 doViewTb97 到账详细=活函数但无键无 connect=死函数不搬(如实记)">
              <el-button size="small" type="warning" @click="fy96Open()">查看费用清单</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'dab'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="修改"
              note="旧 tddab 页=QS 选人→表单编辑→btn_save「保存」(jsp:159)整页形: doSave(:20-34) validate「请校验必录项！」+isModifiedAndValidate 无修改静默+REQ-08b24c93 update→「保存成功」; bbb001 工资帐号唯一可编辑(jsp:129/:132); 新=网格选行+弹窗编辑(承载形变申报·azbb/I071 先例同族); 行点击选中=旧 setGridRowClickSelect 同构">
              <el-button size="small" type="primary" @click="dabEditOpen()">修改工资账号</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'dab'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="新增"
              note="旧 btn_add「新增」(jsp:160)→resetForm(:35-46) 模板预填(aae100='1'+aae011/017/019/020=本经办人+aae036=当前时间)+QS 选人带出(bind 查回行); 新=同模板预填+弹窗检索选人区(旧 QS 主路径同构·承载形变申报); addRow INSERT 分支 TC90 NOT NULL 族模板未覆盖=边缘路径不复刻(如实申报)">
              <el-button size="small" type="primary" @click="dabAdd()">新增(模板预填)</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'bc'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="基本信息变更(不审核)"
              note="旧 id_change→openAc01(tdbc_cont.js:73-:96) label verbatim: 选中门>0「请选在一条数据进行修改!」→弹 tdbc_dialog_jbxx「员工基本信息变更(身份证号码、姓名除外)」580×clientWidth(dialogData{aac001}); 弹窗 initPage ac01Store aac001=N→REQ-1fe596ab→bind root_1_3; doSave isModifiedAndValidate(无修改静默不发·JSP 零 required 直过)→REQ-04f33743 ac01Store 直改(不审核路径无门)→「保存成功。」; onComplete 空(doQuery 注释死=新同不刷新)">
              <el-button size="small" type="warning" @click="jbxOpen(st.grids.bc.sel)">基本信息变更(不审核)</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'bc'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="变更基本信息"
              note="旧 jsid_modify_1→doModify1(tdbc_cont.js:131-:158) label verbatim: 选中门>0「请选在一条数据进行修改!」+前置门 TB91 atb911='25' atb912='2' atb900=atc900(HQL checkIsHave→/wb/tdbc-mod1-gate 服务端等价=注入面不搬)「该派遣员工存在未审核的基本信息变更申请,请先处理再进行变更!」(半角标点 verbatim)→弹 tdbc_dialog_mod1「员工基本信息变更」550×1200(dialogData{atc900}); 弹窗 doSave(:18-:47) isModifiedAndValidate(必录 aac002_/aac003_=initPage setRequired)+无变更项目门(新旧同值)「无变更项目!」+TC92 atb910=0/TB91 atb912='2' saveWithOther×2 pk 互链(→/wb/tdbc-mod1-save 服务端单事务等价·链形变申报)+onComplete alert「您当前申请的《员工基本信息变更》已经提交成功，请等待审核！」(旧无 doQuery=新同)">
              <el-button size="small" type="primary" @click="mod1Open(st.grids.bc.sel)">变更基本信息</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'bc'" menu="人才派遣管理(查询与事项)" :page="t.page" area="工具栏" btn="变更合同信息(审核)"
              note="旧 jsid_mod_sh→doModifySh(tdbc_cont.js:27-:70) label verbatim: 选中门==1 精确(单选网格同拦=承载形变)+前置双门 TB91 atb911='21' atb912='2'「该派遣员工存在未审核的合同信息变更申请,请先处理再进行变更!」/atb912='4'「该派遣员工存在未处理的审核不通过信息,请先处理再进行变更!」(HQL→/wb/tdbc-htbg-gate 服务端等价)→弹 tdbc_dialog_htbg「员工合同信息变更(审核)」590×clientWidth(dialogData{atc900,atc904}); 九个 onChange connect 全注释死=六门基数区间校验+联动折算全死面不搬(考据盘档 313_kanA T2); 非 leader 12 组字段 disabled verbatim(:745-:760); doSave confirm「是否确认提交变更信息，提交后将不能进行修改。」+saveWithOther×2(→/wb/tdbc-htbg-save 单事务等价)+onComplete alert「您当前申请的《员工合同信息变更》已经提交成功，请等待审核！」+doQuery">
              <el-button size="small" type="danger" @click="htbOpen(st.grids.bc.sel)">变更合同信息(审核)</el-button>
            </wb-dsf-tip>
            <el-popover placement="bottom-end" width="360" trigger="click">
              <template #reference>
                <el-button size="small">字段({{ st.grids[t.key].show.length }}/{{ st.grids[t.key].allCols.length || "?" }})</el-button>
              </template>
              <div style="margin-bottom:6px;display:flex;align-items:center;gap:8px">
                <el-button size="small" type="primary" @click="pickAll(t.key)">全选</el-button>
                <el-button size="small" @click="pickDef(t.key)">默认前12列</el-button>
                <span style="color:#909399;font-size:12px">勾选即存, 下次进入保持</span>
              </div>
              <el-checkbox-group v-model="st.grids[t.key].show" @change="saveCols(t.key)"
                style="max-height:300px;overflow:auto;display:flex;flex-direction:column;gap:2px">
                <el-checkbox v-for="c in st.grids[t.key].allCols" :key="c" :value="c" :label="c">
                  {{ zh(c) }} <span style="color:#909399;font-size:11px">{{ c }}</span>
                </el-checkbox>
              </el-checkbox-group>
            </el-popover>
            <el-popover placement="bottom-end" width="660" trigger="click">
              <template #reference>
                <el-badge :value="advCount(t.key)" :hidden="!advCount(t.key)" type="primary">
                  <el-button size="small">高级条件</el-button>
                </el-badge>
              </template>
              <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;flex-wrap:wrap">
                <span style="font-size:12px;color:#606266">条件间关系</span>
                <el-radio-group v-model="st.grids[t.key].adv.join" size="small">
                  <el-radio-button label="and">同时满足(且)</el-radio-button>
                  <el-radio-button label="or">任一满足(或)</el-radio-button>
                </el-radio-group>
                <el-button size="small" @click="advAdd(t.key)">加一行</el-button>
                <el-button size="small" @click="advClear(t.key)">清空</el-button>
                <el-button size="small" type="primary" @click="load(t.key)">按组合查询</el-button>
                <el-button size="small" @click="condExport(t.key)">导出条件</el-button>
                <el-button size="small" @click="condPick(t.key)">导入条件</el-button>
                <input type="file" accept=".json,application/json" :id="'advFile' + t.key"
                  style="display:none" @change="condImportFile(t.key, $event)"/>
              </div>
              <div v-for="(r, i) in st.grids[t.key].adv.rows" :key="i" style="display:flex;gap:6px;margin-bottom:6px">
                <el-select v-model="r.c" placeholder="选字段" style="width:210px" size="small" filterable :teleported="false">
                  <el-option v-for="c in st.grids[t.key].filterable" :key="c" :value="c" :label="zh(c) + '(' + c + ')'"/>
                </el-select>
                <el-select v-model="r.o" style="width:110px" size="small" :teleported="false">
                  <el-option v-for="(lbl, ov) in OPS" :key="ov" :value="ov" :label="lbl"/>
                </el-select>
                <el-input v-model="r.v" placeholder="值" size="small" style="width:160px" @keyup.enter="load(t.key)"/>
                <el-button size="small" text type="danger" @click="advDel(t.key, i)">删</el-button>
              </div>
              <div v-if="!st.grids[t.key].adv.rows.length" style="color:#909399;font-size:12px">
                暂无条件行 — 加一行后按组合查询; 组合与上方快捷条件同时生效(且关系外层)。比较类(大于/小于)对日期数字列生效。
              </div>
            </el-popover>
            <wb-dsf-tip :menu="'人才派遣管理(查询与事项)'" :page="t.page" area="查询" btn="导出"
              note="东软: 主网格[导出]工具栏, 下拉两件 客户端导出/服务端导出(tdbp_cont.jsp:119 export=1 族·toolbar.js:278)→lemis 定制 rpc /ria_pojo.do?method=export→LemisGridExportMgr CSV; 新: 服务端=/interaction/export-csv 全量 CSV(编码 GBK→UTF-8 BOM 有意差异·文件名 verbatim export.csv), 客户端=当前页 Blob">
              <el-dropdown split-button size="small" type="success" style="margin-left:8px"
                @click="expServer(t.key)" @command="c => c === 'c' ? expClient(t.key) : expServer(t.key)">
                导出
                <template #dropdown>
                  <el-dropdown-menu>
                    <el-dropdown-item command="s">服务端导出(全量)</el-dropdown-item>
                    <el-dropdown-item command="c">客户端导出(当前页)</el-dropdown-item>
                  </el-dropdown-menu>
                </template>
              </el-dropdown>
            </wb-dsf-tip>
          </el-form>
          <el-table :data="st.grids[t.key].rows" size="small" border :height="tH(220)" style="margin-top:4px"
            highlight-current-row @current-change="r => onGridSel(t.key, r)"
            @row-dblclick="(row) => onDbl(t.key, row)"
            @selection-change="rows => onGridSelAll(t.key, rows)">
            <el-table-column v-if="t.key === 'bl'" type="selection" width="42"/>
            <el-table-column v-for="c in st.grids[t.key].show" :key="c" :prop="c" min-width="110" show-overflow-tooltip :formatter="t.key === 'iw' ? iwFmt : undefined">
              <template #header>
                <div style="line-height:1.15;padding:1px 0">
                  <div>{{ zh(c) }}<span v-if="c === t.sort" style="color:#409eff;font-weight:700"> ↓</span></div>
                  <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                </div>
              </template>
            </el-table-column>
          </el-table>
          <wb-pager :page="st.grids[t.key].page" :page-size="st.grids[t.key].pageSize" :total="st.grids[t.key].total"
            :hint="t.sort ? '按' + zh(t.sort) + '倒序, 最新在前 — 用条件定位最快' : '主键升序同旧系统, 新提交行在尾页 — 用条件定位最快'"
            @change="(p, s) => load(t.key, p, s)"/>
          <!-- bl 调转操作整面(325 批 I009 P4·旧 tdbl_cont.js :64-216 亲读) -->
          <div v-if="t.key === 'bl'" style="margin-top:8px">
            <div class="kv">调转后结算单元与操作 — 左上网格勾选员工经「调转>>」迁入下方待调转清单, 提交到审核后生成 TB91 '26' 申请＋TC90_LIST 克隆行(送审态), 审核台通过后方生效</div>
            <el-form inline size="small" style="margin:4px 0">
              <el-form-item label="调转后结算单元">
                <el-select v-model="bl.newRow" value-key="atb930" clearable filterable
                           :loading="st.unitsBusy" placeholder="选择结算单元" style="width:260px">
                  <el-option v-for="u in st.units" :key="u.atb930" :value="u"
                             :label="u.atb931 + '(' + u.atb930 + ')'"/>
                </el-select>
              </el-form-item>
              <wb-dsf-tip menu="人才派遣管理(员工管理)" :page="t.page" area="调转操作" btn="调转>>"
                note="旧 jsid_toNew→doToNew(tdbl_cont.js:160-187): 同单元门「无法在同一结算单元内调转!」(:164 先)→「请选择调转后的结算单元!」(:184)→空选「请选择一条员工信息!」(:180)→左网格选中行迁右(tc90Store_new addRow+删源行)+双网格清选">
                <el-button size="small" type="primary" @click="blToNew()">调转&gt;&gt;</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="人才派遣管理(员工管理)" :page="t.page" area="调转操作" btn="全部调转"
                note="旧 jsid_toNew_all→doToNewAll(tdbl_cont.js:189-216): 同单元门(:190)→「请选择调转后的结算单元!」(:213)→左网格空「无可调转员工!」(:209)→全量迁移">
                <el-button size="small" type="primary" @click="blToNewAll()">全部调转</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="人才派遣管理(员工管理)" :page="t.page" area="调转操作" btn="<<回退"
                note="旧 jsid_toOld→doToOld(tdbl_cont.js:121-138): 右网格空选「请选择一条员工信息!」(:135)→选中行回迁左网格+清选">
                <el-button size="small" @click="blToOld()">&lt;&lt;回退</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="人才派遣管理(员工管理)" :page="t.page" area="调转操作" btn="全部回退"
                note="旧 jsid_toOld_all→doToOldAll(tdbl_cont.js:140-157): 右网格空「无可调转员工!」(:154)→全量回迁">
                <el-button size="small" @click="blToOldAll()">全部回退</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="人才派遣管理(员工管理)" :page="t.page" area="申请信息" btn="提交到审核"
                note="旧 btn_confirm→doConfirm(tdbl_cont.js:64-119): 「请选择目标结算单元!」(:116)→「无可提交数据!」(:112)→V_AB01_TB93 hql 取 atb931(:70·两空格拼串; 新=下拉行同源 atb931 通路替换申报)→confirm「是否确定调转？」(:75)→atb913 拼串两形(:79/:83·cnt>1『等以上N名』/cnt=1·sysdate=yyyy-MM-dd·半角逗号「,请审核」verbatim)→atb900=旧;新 分号串(:97)→REQ-047bd90ca8f54b798ed71d49ba3fab1e save(:98; 旧 dc parameters 嵌套=新网关 atc900s 数组通路形变申报)→alert「您当前申请的《员工调转结算单元审核》已经提交成功，请等待审核！」(:101 全角叹号)→resetForm2(:321-351 活块=右单元/右网格/tb91 重置, 左网格不动)">
                <el-button size="small" type="danger" @click="blConfirm()">提交到审核</el-button>
              </wb-dsf-tip>
            </el-form>
            <el-table :data="bl.newRows" size="small" border height="220" style="margin-top:2px"
              @selection-change="rows => bl.newSel = rows">
              <el-table-column type="selection" width="42"/>
              <el-table-column v-for="c in st.grids.bl.show" :key="c" :prop="c" min-width="110" show-overflow-tooltip>
                <template #header>
                  <div style="line-height:1.15;padding:1px 0">
                    <div>{{ zh(c) }}<span v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</span></div>
                  </div>
                </template>
              </el-table-column>
            </el-table>
            <div class="kv" style="margin-top:6px">申请信息(审核类型/审核内容/审核标志/备注 — 全只读=旧 jsp :173/:179/:187/:193 readonly 同形)</div>
            <el-form inline size="small" style="margin:2px 0" @submit.prevent>
              <el-form-item label="审核类型"><el-input :model-value="blZh(bl.codes11, '26')" readonly style="width:160px"/></el-form-item>
              <el-form-item label="审核内容"><el-input :model-value="bl.atb913" readonly style="width:420px"/></el-form-item>
              <el-form-item label="审核标志"><el-input :model-value="blZh(bl.codes12, '2')" readonly style="width:160px"/></el-form-item>
              <el-form-item label="备注"><el-input :model-value="''" readonly style="width:200px"/></el-form-item>
            </el-form>
          </div>
          <!-- nb 消费面整面(331 批 I002 P3·旧 tdnb_cont.js :18-156 亲读): 统计写键+9 字段钻取 -->
          <div v-if="t.key === 'nb'" style="margin-top:8px">
            <div class="kv">月结算统计消费面 — 「统计」按业务年月重建当月 TJ0Z3 汇总行/TJ0Z4 未结算明细(旧页非纯只读=统计写键·二期 00-总览 :13); 下方 9 统计值点击钻取(旧 9 connect 六函数五弹窗文件七弹窗位·旧钻取总闸 if(!id_view1) 静默拦系立档 ⑥② 缺陷面不搬=有意差异); 汇总行一月一行, 「统计」后回填; 通用网格=查询腿不动(R209 母锚)</div>
            <!-- @submit.prevent(331 批): 单文本输入 el-form 回车=浏览器隐式 GET 提交致整页跳转丢深链接
                 (旧 Unieap form 无此行为·run2 实锚 debug331_nb3)——新页自引入缺陷自修, 非旧行为变更 -->
            <el-form inline size="small" style="margin:4px 0" @submit.prevent>
              <el-form-item label="业务年月">
                <el-date-picker v-model="nb.ym" type="month" value-format="YYYYMM" :clearable="true"
                  placeholder="业务年月" style="width:130px"/>
              </el-form-item>
              <wb-dsf-tip menu="人才派遣管理(提醒事项)" :page="t.page" area="查询条件" btn="统计"
                note="旧 btn_query→doTj(tdnb_cont.js:24-43): validate 门「请校验必录项!」(:26 半角叹号·aae002 空=同态)→PKG_统计报表.PRC_结算汇总表 [aae002](:30-33·写 TJ0Z3 10 列+TJ0Z4 5 列按月重建=非纯只读)→appCode=-1 报 errMsg(:34-38)→成功即 doQuery(:40)=REQ-353af682 aae002 条件回填 9 字段; 后端 jshzb 已移植(TdStatCases.kt :1214-1277)·新 api.proc prm_aae002 具名通路形变申报">
                <el-button size="small" type="primary" :loading="nb.busy" @click="nbTj()">统计</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="人才派遣管理(提醒事项)" :page="t.page" area="查询条件" btn="重置"
                note="旧 btn_reset→doReset(tdnb_cont.js:18-22): form_1+form_2 复位+aae002 回当月(:1 预置同态)">
                <el-button size="small" @click="nbReset()">重置</el-button>
              </wb-dsf-tip>
            </el-form>
            <div class="kv" style="margin-top:2px">结果列表(9 只读统计值=旧 form_2 jsp :76-:134 readonly meta·点击行钻取弹窗)</div>
            <el-form inline size="small" style="margin:2px 0" @submit.prevent>
              <el-form-item v-for="f in NB_STATS" :key="f.c" :label="f.zh">
                <wb-dsf-tip :menu="'人才派遣管理(提醒事项)'" :page="t.page" area="结果列表"
                  :btn="'钻取·' + f.zh"
                  :note="f.dlg === 'tb96' ? '旧 id_view2→view2(tdnb_cont.js:68-86): 弹 tdnb_dialog_tb96.jsp「已结算单位列表」(tb96Store aae002 条件·REQ-a6a3755a·tb96 dialog:12); 旧守卫 if(!id_view1)(:69)=总闸怪状不搬'
                  : f.dlg === 'tb96c' ? '旧 id_view8/view9→view8(tdnb_cont.js:138-156): 弹同文件 tdnb_dialog_tb96.jsp「费用清单列表」(aae002 and atb96z=1·tb96 dialog:8-10 flag 双态·REQ-a6a3755a); 旧守卫(:139)不搬'
                  : f.dlg === 'tb97' ? '旧 id_view4/view5→view4(tdnb_cont.js:104-120): 弹 tdnb_dialog_tb97.jsp「到账列表」(dstatus=1 and aae136 当月窗 to_date+last_day+1·tb97 dialog:6·REQ-9b8ae8ec); 旧守卫(:105)不搬'
                  : f.dlg === 'tb9a' ? '旧 id_view6/view7→view6(tdnb_cont.js:121-137): 弹 tdnb_dialog_tb9a.jsp「清欠列表」(V_TB9A aae002 条件·tb9a dialog:6·REQ-fd5c7a17); 旧守卫(:122)不搬'
                  : f.dlg === 'tj0f1' ? '旧 id_view3→view3(tdnb_cont.js:87-103): 弹 tdnb_dialog_tj0f1.jsp「未结算单位列表」(TJ0Z4 atj001=未结算单位 and aae002·tj0f1 dialog:6·REQ-cca32cfa); 旧守卫(:88)不搬'
                  : '旧 id_view1→view1(tdnb_cont.js:52-67): 弹 tdnb_dialog_tb93.jsp「结算单元列表」(V_AB01_TB90_TB93 全量无条件·tb93 dialog:5·REQ-bfc06df2); 旧守卫 if(!id_view1)(:53)不搬'">
                  <el-input :model-value="nb.stats[f.c] == null ? '' : String(nb.stats[f.c])" readonly
                    style="width:120px;cursor:pointer" @click="nbOpenDlg(f.dlg)"/>
                </wb-dsf-tip>
              </el-form-item>
            </el-form>
          </div>
          <!-- na 提醒事项管理整面(333 批 I001 P3·旧 tdna_cont.js :1-311 亲读): 开始计算写键+8 计数钻取 -->
          <div v-if="t.key === 'na'" style="margin-top:8px">
            <div class="kv">提醒事项管理 — 进页即自动「开始计算」(旧 page_init :21 doTj 自执行照搬·每次页签激活重算=旧每次页面加载同语义): PRC_WARM_SUGGESTION 按本经办人重建 TJ016 计数行(旧页非纯只读=写键)→回填 8 计数; 8 计数点击钻取(旧 8 活 connect 八函数四弹窗文件; atj0163 折子号余额不足3个月无 connect 无字段=孤儿列立档⑥①; 退休族/开票族 10 死 connect 不搬=立档)</div>
            <el-form inline size="small" style="margin:4px 0" @submit.prevent>
              <wb-dsf-tip menu="人才派遣管理(提醒事项)" :page="t.page" area="工具栏" btn="开始计算"
                note="旧 id_tj→doTj(tdna_cont.js:288-303): PKG_RCPQ_TJ.PRC_WARM_SUGGESTION [aae011+''](:290-292 位置参→新 prm_aae011 具名通路形变申报)→appCode=-1 alert errMsg(:294-298)→成功即 doQuery(:300)=REQ-02c91bcc 单行回填; 后端 warmSuggestion 已移植(TdStatCases.kt :697); 旧页无校验门(无录入件); 进页自动执行=:21 照搬">
                <el-button size="small" type="primary" :loading="na.busy" @click="naTj()">开 始 计 算</el-button>
              </wb-dsf-tip>
              <span style="margin-left:8px;color:#909399;font-size:12px">（计算需要时间，请您耐心等待）</span>
            </el-form>
            <div class="kv" style="margin-top:2px">8 只读计数值(旧 jsp :65-:132 readonly meta·页面标签 verbatim·点击钻取弹窗·未算时点击静默不出弹=旧 getValue 空门照搬)</div>
            <el-form inline size="small" style="margin:2px 0" @submit.prevent>
              <el-form-item v-for="f in NA_STATS" :key="f.c" :label="f.zh">
                <wb-dsf-tip :menu="'人才派遣管理(提醒事项)'" :page="t.page" area="结果列表"
                  :btn="'钻取·' + f.zh"
                  :note="f.dlg === 'tb90' ? '旧 id_atj016a→viewAtj016a(tdna_cont.js:29-44): 弹 tdna_dialog_TB90.jsp「单位派遣协议查看」(V_AB01_TB90 aae100=1 and atb907<当月末·flag:「9」 不消费=立档; TB90.js initPage 亲读); 空值门(:30-32)照搬'
                  : f.dlg === 'tb901' ? '旧 id_atj016b→viewAtj016b(tdna_cont.js:45-60): 弹 tdna_dialog_TB901.jsp「单位派遣协议查看」(atb907<下月末 last_day(add_months(sysdate,1))+1=+2月首·与旧 proc 计数窗 +4月首旧侧自身不一致=两处各忠实其源; 空值门(:46-48)照搬'
                  : f.dlg === 'tc901' ? '旧 id_atj0161→viewAtj0161(tdna_cont.js:109-124): 弹 tdna_dialog_TC90.jsp flag=「1」「当月合同到期查看」(V_TC90 atb90r=3 and atc90d<当月末; TB90.js flag1 con 亲读); 空值门(:110-112)照搬'
                  : f.dlg === 'tc902' ? '旧 id_atj016c→viewAtj016c(tdna_cont.js:125-140): 弹 tdna_dialog_TC90.jsp flag=「2」「下月合同到期查看」(atc90d<last_day(add_months(sysdate,3))+1=+4月首·与旧计数 atj016c 同式一致·「下月」标签窗宽错位=旧侧形态照搬; :126-128 空值门)'
                  : f.dlg === 'tc903' ? '旧 id_atj0162→viewAtj0162(tdna_cont.js:141-156): 弹 flag=「3」「当月达龄查看」(atb90r=3 and aae00p in(1,5) and 非干部户 and (男/365>=AAA994 or 女/365>=AAA993)·AA99 服务端读; :142-144 空值门)'
                  : f.dlg === 'tc904' ? '旧 id_atj016d→viewAtj016d(tdna_cont.js:157-172): 弹 flag=「4」「三个月内达龄查看」(+3月同日基·旧 leader 支尾括号不平衡 bug 立档⑥⑤不搬=修复面; :158-160 空值门)'
                  : f.dlg === 'tc905' ? '旧 id_atj016f→viewAtj016f(tdna_cont.js:173-188): 弹 flag=「5」「半年内达龄查看」(+6月同日基·同 flag4 修复面; :174-176 空值门)'
                  : '旧 id_atj0164→viewAtj0164(tdna_cont.js:189-204): 弹 tdna_dialog_TB93.jsp「欠费账期查看」(V_AB01_TB96 atb96z=「1」·TB93.js flag1 活支; else 死支 flag=「9」 TJ017 子查=死路径不搬立档⑥①; :190-192 空值门)'">
                  <el-input :model-value="na.stats[f.c] == null ? '' : String(na.stats[f.c])" readonly
                    style="width:120px;cursor:pointer" @click="naOpenDlg(f.dlg)"/>
                </wb-dsf-tip>
              </el-form-item>
            </el-form>
          </div>
          <!-- df 明细域(305 批 I023 P3: 旧 jsid_grid_aa81 承载形变=el-table 行内编辑·TitlePane「工资细项信息」) -->
          <div v-if="t.key === 'df'" style="margin-top:8px">
            <div class="kv">工资细项信息 — 选中模板: {{ st.grids.df.sel ? (st.grids.df.sel.aaa801 + '(aaa800=' + st.grids.df.sel.aaa800 + ')') : '(点击上方模板行带出明细)' }}</div>
            <el-form inline size="small" style="margin:4px 0">
              <wb-dsf-tip menu="人才派遣管理(派遣费用管理)" :page="t.page" area="工具栏" btn="新增模板"
                note="旧 jsid_add→doAddAa80(tddf_cont.js:115-128): DialogUtil 弹 tddf_dialog_addAa80.jsp「工资模板维护」800×500(dialogData{} 唯一入口=修改支旧不可达·REQ-tddf_dialog_addAa80-Q 回显码死路径如实记); 弹窗新增支 addRow 模板{aae019/020=本经办人, aae036=当前时间}(dialog initPage :42-:48)">
                <el-button size="small" type="primary" @click="dfDlgOpen">新增模板</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="人才派遣管理(派遣费用管理)" :page="t.page" area="工具栏" btn="新增工资细项"
                note="旧 jsid_add_aa81→doAddAa81(tddf_cont.js:150-172): 门「请先选择工资模板信息!」(:153)+「请先保存再新增!」(:157)+addRow{aaa800=选中模板, aae019/020=本经办人, aae036=当前DB时间}(:161-:166)+setEdit 行内编辑; 新=尾行追加编辑态(承载形变)">
                <el-button size="small" type="primary" @click="dfdAdd">新增工资细项</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="人才派遣管理(派遣费用管理)" :page="t.page" area="工具栏" btn="保存"
                note="旧 jsid_save→doSave(tddf_cont.js:130-148): isModifiedAndValidate 无修改静默+必录校验「[工资项目/工资细项名称/冻结标记]校验未通过」形制(271 azba 先例·label=aa81Store.ds.js metaData)→REQ-tddf_cont-U→doSaveAa81(SERVICE 契约 {rows,aae011}=网关 :310-315·新行 INSERT+AA90 按(atb900,atb930)组克隆=TddCases.kt:161-200)→「保存成功!」+按选中 aaa800 重查; 旧存前全行 2→3 重标=全行重合并(服务端同值零写=净态等价·新=仅脏行 delta 如实申报)">
                <el-button size="small" type="success" :loading="dfd.busy" @click="dfdSave">保存</el-button>
              </wb-dsf-tip>
              <wb-dsf-tip menu="人才派遣管理(派遣费用管理)" :page="t.page" area="工具栏" btn="删除工资细项"
                note="旧 jsid_del→doDel(tddf_cont.js:18-51): 门「请先选择一条工资细项信息!」(:21)+AA90 关联门(模板级 count AA90 by aaa800, :26 checkIsHave→REQ-tdda_dialog_mod-aa90Store-Q 同实体查询码承接)「已经与结算单位关联，不能删除!」(:27)+confirm「是否确定删除该工资明细项目？」(:31)+REQ-ca7139469 update 通道(__state:deleted 按主键·物理删同款=铁律 8 改造清单候选忠实不顺手改)→「保存成功!」+删后重查">
                <el-button size="small" type="danger" @click="dfdDel">删除工资细项</el-button>
              </wb-dsf-tip>
            </el-form>
            <el-table :data="dfd.rows" v-loading="dfd.busy" size="small" border height="220"
              highlight-current-row @row-click="dfdRowClick" @current-change="r => dfd.sel = r"
              style="margin-top:2px">
              <el-table-column prop="aaa901" min-width="100">
                <template #header><div>{{ zh('aaa901') }}<div v-if="zh('aaa901') !== 'aaa901'" style="font-size:11px;color:#909399;font-weight:400">aaa901</div></div></template>
                <template #default="s">
                  <el-input v-if="dfd.edit && dfd.edit === s.row" v-model="dfd.edit.aaa901" size="small" placeholder="码值(1-12)"/>
                  <span v-else>{{ s.row.aaa901 }}</span>
                </template>
              </el-table-column>
              <el-table-column prop="aaa902" min-width="160">
                <template #header><div>{{ zh('aaa902') }}<div v-if="zh('aaa902') !== 'aaa902'" style="font-size:11px;color:#909399;font-weight:400">aaa902</div></div></template>
                <template #default="s">
                  <el-input v-if="dfd.edit && dfd.edit === s.row" v-model="dfd.edit.aaa902" size="small"
                    placeholder="细项名称" @change="v => dfdAaa902(v)"/>
                  <span v-else>{{ s.row.aaa902 }}</span>
                </template>
              </el-table-column>
              <el-table-column prop="acb208" min-width="100">
                <template #header><div>{{ zh('acb208') }}<div v-if="zh('acb208') !== 'acb208'" style="font-size:11px;color:#909399;font-weight:400">acb208</div></div></template>
                <template #default="s">
                  <el-select v-if="dfd.edit && dfd.edit === s.row" v-model="dfd.edit.acb208" size="small" style="width:80px">
                    <el-option value="0" label="0"/><el-option value="1" label="1"/>
                  </el-select>
                  <span v-else>{{ s.row.acb208 }}</span>
                </template>
              </el-table-column>
              <el-table-column prop="aae019" :label="zh('aae019') + '(aae019)'" min-width="100" show-overflow-tooltip/>
              <el-table-column prop="aae020" :label="zh('aae020') + '(aae020)'" min-width="110" show-overflow-tooltip/>
              <el-table-column prop="aae036" min-width="150" show-overflow-tooltip>
                <template #header><div>{{ zh('aae036') }}<div v-if="zh('aae036') !== 'aae036'" style="font-size:11px;color:#909399;font-weight:400">aae036</div></div></template>
                <template #default="s"><span>{{ dfFmt(s.row.aae036) }}</span></template>
              </el-table-column>
            </el-table>
            <wb-pager :page="dfd.page" :page-size="dfd.pageSize" :total="dfd.total"
              hint="明细按 aaa901,aae036 双键升序=旧 aa81Store datastore orderby「aaa901,aae036」verbatim(单311 双键真形收编)"
              @change="(p, s) => dfdLoad(p, s)"/>
          </div>
          <div v-if="t.save" class="kv" style="margin-top:6px">确认键=update 通道(选中行经 api.interaction 提交, 前端逐行)——在表格下方表单用</div>
          <!-- lx 历史开票记录弹窗(299 池② I142 P6: 旧 tdlx_dialog_view1 整面·view1.jsp 结构) -->
          <el-dialog v-if="t.key === 'lx'" v-model="lxv.open" title="历史开票记录" width="92%" top="4vh" destroy-on-close>
            <el-form inline size="small" @submit.prevent>
              <el-form-item label="经办日期从">
                <el-date-picker v-model="lxv.d1" type="date" value-format="YYYY-MM-DD" style="width:140px"/>
              </el-form-item>
              <el-form-item label="至">
                <el-date-picker v-model="lxv.d2" type="date" value-format="YYYY-MM-DD" style="width:140px"/>
              </el-form-item>
              <el-form-item label="数据状态">
                <el-select v-model="lxv.dstatus" clearable style="width:160px">
                  <el-option value="0" label="0(取消开具后)"/>
                  <el-option value="1" label="1(已开具)"/>
                  <el-option value="-1" label="-1(已取消申请)"/>
                  <el-option value="-2" label="-2(已作废)"/>
                </el-select>
              </el-form-item>
              <el-form-item label="发票抬头名称">
                <el-input v-model="lxv.atb99y" clearable style="width:200px" @keyup.enter="lxvLoad(1)"/>
              </el-form-item>
              <wb-dsf-tip menu="人才派遣管理(资金管理)" page="财务管理 tdlx_cont" area="历史开票记录弹窗" btn="查询"
                note="旧 doQuery tdlx_dialog_view1.js:16-35: atb99z='2' 固定+非 leader aae011=经办人(leader 不挂); 经办日期 '>='/'<+'(<+=含截止日); setPageSize(-1) 全量→新分页=形制差异; aae036 desc; 抬头旧 like 包含→新前缀=有意差异">
                <el-button type="primary" size="small" :loading="lxv.busy" @click="lxvLoad(1)">查询</el-button>
              </wb-dsf-tip>
              <el-button size="small" @click="lxvReset()">重置</el-button>
            </el-form>
            <el-table :data="lxv.rows" size="small" border height="380" highlight-current-row
              @current-change="r => lxv.sel = r" style="margin-top:4px">
              <el-table-column v-for="c in LXV_COLS" :key="c" :prop="c" min-width="110" show-overflow-tooltip>
                <template #header>
                  <div style="line-height:1.15;padding:1px 0">
                    <div>{{ zh(c) }}</div>
                    <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                  </div>
                </template>
              </el-table-column>
            </el-table>
            <wb-pager :page="lxv.page" :page-size="lxv.pageSize" :total="lxv.total"
              hint="旧弹窗全量一次拉回(setPageSize -1), 新分页=形制差异申报" @change="(p, s) => lxvLoad(p, s)"/>
            <div style="margin-top:8px;display:flex;gap:8px">
              <wb-dsf-tip menu="人才派遣管理(资金管理)" page="财务管理 tdlx_cont" area="历史开票记录弹窗" btn="取消发票申请"
                note="旧 doQx :53-79: 无选行拦「请选择一条发票信息！」; dstatus='1' 拦「无法删除，原因为该发票信息已开具」; confirm「请确认是否删除此条数据。」; dstatus→'-1' 逻辑删(REQ-f53ce4ed)→「保存成功」; 新=客户端同文案守卫+复用 /wb/invoices/delete(服务端 IN 逻辑删+守卫兜底=通路形状差异申报)">
                <el-button type="danger" size="small" @click="lxvDel()">取消发票申请</el-button>
              </wb-dsf-tip>
              <el-button size="small" @click="lxv.open = false">关闭</el-button>
            </div>
          </el-dialog>
          <!-- 315 批 T4: 开发票申请弹窗(旧 tdlx_dialog.jsp 550×0.85 整面·17 字段 8 明细) -->
          <el-dialog v-if="t.key === 'lx'" v-model="lxFp.open" title="发票信息新增" width="640px" top="6vh"
            destroy-on-close @closed="load('lx')">
            <el-form label-width="170px" size="small" style="max-width:560px" @submit.prevent>
              <el-form-item label="发票抬头名称(atb99y)"><el-input v-model="lxFp.form.atb99y"/></el-form-item>
              <el-form-item label="借发票/到账发票(atb991)">
                <wb-dsf-tip menu="人才派遣管理(资金管理)" :page="t.page" area="发票信息新增弹窗" btn="借发票/到账发票"
                  note="旧 jsp :49 codelist lemis_codelist_atb991 readonly='true'(默认'2' 到账发票=resetForm :59 verbatim·不可改)">
                  <el-select v-model="lxFp.form.atb991" disabled style="width:220px">
                    <el-option v-for="o in lxOpts(lxFp.codes1)" :key="o.v" :value="o.v" :label="o.v+'-'+o.zh"/>
                  </el-select>
                </wb-dsf-tip>
              </el-form-item>
              <el-form-item label="专票/普票(atb992)">
                <el-select v-model="lxFp.form.atb992" style="width:220px">
                  <el-option v-for="o in lxOpts(lxFp.codes2)" :key="o.v" :value="o.v" :label="o.v+'-'+o.zh"/>
                </el-select>
              </el-form-item>
              <el-form-item label="发票金额合计(atb994)">
                <el-input v-model="lxFp.form.atb994" readonly/>
              </el-form-item>
              <el-form-item label="发票项目(atb993·多选)">
                <el-select v-model="lxFp.form.atb993m" multiple style="width:340px">
                  <el-option v-for="o in lxOpts(lxFp.codes3)" :key="o.v" :value="o.v" :label="o.v+'-'+o.zh"/>
                </el-select>
              </el-form-item>
              <el-form-item v-for="c in FP_DETAIL" :key="c" :label="FP_DETAIL_ZH[c] + '(' + c + ')'">
                <el-input v-model="lxFp.form[c]" style="width:220px"/>
              </el-form-item>
              <el-form-item label="发票说明(aae013)"><el-input v-model="lxFp.form.aae013" type="textarea" :rows="2"/></el-form-item>
              <el-form-item label="经办人(aae019)"><el-input v-model="lxFp.form.aae019" readonly/></el-form-item>
              <el-form-item label="经办机构(aae020)"><el-input v-model="lxFp.form.aae020" readonly/></el-form-item>
              <el-form-item label="经办日期(aae036)"><el-input v-model="lxFp.form.aae036" readonly/></el-form-item>
            </el-form>
            <div style="display:flex;gap:8px">
              <wb-dsf-tip menu="人才派遣管理(资金管理)" :page="t.page" area="发票信息新增弹窗" btn="保存"
                note="旧 tdlx_dialog.js doSave(:74-121): 八明细 null→'0'+parseFloat 八件和 vs 发票总额→「各项目金额合计与发票总额不一致，请核实!」(:118 半角叹号实锚·浮点累加=旧 != 松等同形)→REQ-8097c0f7d6904ed0814565c80e37b7dd save(tb99Store __state:'new'→SEQ_TB99_ATB990 发号 atb990)→「保存成功。」(:115 句号)·弹窗不关=旧同款(关弹窗触发 doQuery 刷新)">
                <el-button type="primary" size="small" :loading="lxFp.busy" @click="lxFpSave">保存</el-button>
              </wb-dsf-tip>
              <el-button size="small" @click="lxFp.open = false">关闭</el-button>
            </div>
          </el-dialog>
          <!-- dab 工资账号编辑弹窗(303 批 I032 P3: 旧 tddab QS 选人→表单整页形→弹窗承载形变) -->
          <el-dialog v-if="t.key === 'dab'" v-model="dabEdit.open" :title="dabEdit.isNew ? '工资账号新增' : '工资账号修改'" width="720px" top="5vh" destroy-on-close>
            <el-form v-if="dabEdit.isNew" inline size="small" @submit.prevent>
              <el-form-item label="检索员工(姓名前缀)">
                <el-input v-model="dabEdit.q" placeholder="如: 张" style="width:160px" @keyup.enter="dabQSearch"/>
              </el-form-item>
              <wb-dsf-tip menu="人才派遣管理(查询与事项)" :page="t.page" area="工资账号新增弹窗" btn="检索"
                note="旧 qsSelect tddab_cont.js:10-19 同构: resetForm→query aac003 前缀→bind 查回行; 旧 QS configId=tc90 aae100='1' 预置=页签固定过滤同源">
                <el-button type="primary" size="small" :loading="dabEdit.qBusy" @click="dabQSearch">检索</el-button>
              </wb-dsf-tip>
              <el-button size="small" :disabled="!dabEdit.qSel" @click="dabPick">带入该员工</el-button>
            </el-form>
            <el-table v-if="dabEdit.isNew" :data="dabEdit.qRows" size="small" border height="180"
              highlight-current-row @current-change="r => dabEdit.qSel = r" style="margin-bottom:8px">
              <el-table-column prop="aac003" label="姓名" min-width="90"/>
              <el-table-column prop="aac002" label="身份证" min-width="150"/>
              <el-table-column prop="atb931" label="结算单元" min-width="140" show-overflow-tooltip/>
              <el-table-column prop="bbb001" label="工资帐号" min-width="110"/>
            </el-table>
            <el-form label-width="170px" size="small" @submit.prevent>
              <el-form-item v-for="c in DAB_FIELDS" :key="c" :label="zh(c) + '(' + c + ')'">
                <el-input :model-value="dabShow(c)" :disabled="c !== 'bbb001'"
                  @update:model-value="v => dabEdit.row[c] = v"/>
              </el-form-item>
            </el-form>
            <div style="margin-top:8px;display:flex;gap:8px">
              <wb-dsf-tip menu="人才派遣管理(查询与事项)" :page="t.page" area="工资账号编辑弹窗" btn="保存"
                note="旧 doSave tddab_cont.js:20-34: validate「请校验必录项！」(bbb001 空)→isModifiedAndValidate 无修改静默不发→REQ-08b24c93 update(store=tc90Store 单支显式传)→「保存成功」→刷新">
                <el-button type="primary" size="small" :loading="dabEdit.busy" @click="dabSave">保存</el-button>
              </wb-dsf-tip>
              <el-button size="small" @click="dabEdit.open = false">关闭</el-button>
            </div>
          </el-dialog>
          <!-- iw 补缴新增/修改弹窗(349 批 I063 P3: 旧 tdiw_dialog_addmodify.jsp 整面·17 字段 desc verbatim·
               850×85% 宽承载=el-dialog width 85%; TitlePane「到账信息」旧 quirk 不搬如实记) -->
          <el-dialog v-if="t.key === 'iw'" v-model="iwFp.open" :title="iwFp.isNew ? '补缴信息新增' : '补缴信息修改'"
            width="85%" top="5vh" destroy-on-close @closed="iwClosed">
            <el-form v-if="iwFp.isNew" inline size="small" @submit.prevent>
              <el-form-item label="检索员工(身份证前缀)">
                <el-input v-model="iwFp.q" placeholder="如: 2201" style="width:200px" @keyup.enter="iwQSearch"/>
              </el-form-item>
              <wb-dsf-tip menu="人才派遣管理(查询与事项)" :page="t.page" area="补缴信息新增弹窗" btn="检索"
                note="旧 QS configId=tc90_2(dialog jsp:66 meta)+qsSelectAac002(dialog js:23-33): aac002 检索→tc90Store setCondition atc900=N→REQ-26f2b364→copyFrom tc90 row0→tc40 row0(all/all 除 system 列); 弹窗检索列=身份证号/姓名/单位名称三列 verbatim">
                <el-button type="primary" size="small" :loading="iwFp.qBusy" @click="iwQSearch">检索</el-button>
              </wb-dsf-tip>
              <el-button size="small" :disabled="!iwFp.qSel" @click="iwPick">带入该员工</el-button>
            </el-form>
            <el-table v-if="iwFp.isNew" :data="iwFp.qRows" size="small" border height="160"
              highlight-current-row @current-change="r => iwFp.qSel = r" style="margin-bottom:8px">
              <el-table-column prop="aac002" label="身份证号" min-width="150"/>
              <el-table-column prop="aac003" label="姓名" min-width="100"/>
              <el-table-column prop="aab004" label="单位名称" min-width="200" show-overflow-tooltip/>
            </el-table>
            <el-form label-width="210px" size="small" @submit.prevent>
              <el-form-item v-for="c in IW_FIELDS" :key="c" :label="IW_ZH[c] + '(' + c + ')'">
                <el-input v-if="IW_EDIT.includes(c)" :model-value="iwShow(c)"
                  @update:model-value="v => { iwFp.row[c] = v; if (IW_MONEY.includes(c)) iwSum(); }"/>
                <el-input v-else :model-value="iwShow(c)" readonly/>
              </el-form-item>
            </el-form>
            <div style="margin-top:8px;display:flex;gap:8px">
              <wb-dsf-tip menu="人才派遣管理(查询与事项)" :page="t.page" area="补缴编辑弹窗" btn="保存"
                note="旧 doSave(tdiw_dialog_addmodify.js:67-74): isModifiedAndValidate(form_1 无修改静默不 POST)→REQ-0b280d12 save→「保存成功。」(:74 带句号 verbatim·showMsg 后不关弹窗不刷新=忠实; 刷新挂弹窗关闭=旧 cont onComplete doQuery 同构); 新增支 atc400 勿传=JPA 序列发号(执行器协议)">
                <el-button type="primary" size="small" :loading="iwFp.busy" @click="iwSave">保存</el-button>
              </wb-dsf-tip>
              <el-button size="small" @click="iwFp.open = false">关闭</el-button>
            </div>
          </el-dialog>
          <!-- hdd 费用清单详细弹窗(303 批 I044 P3: 旧 tdhdd_dialog_tb96 整面) -->
          <el-dialog v-if="t.key === 'hdd'" v-model="fy96.open" title="费用清单详细" width="92%" top="4vh" destroy-on-close>
            <el-table :data="fy96.rows" v-loading="fy96.busy" size="small" border height="440" style="margin-top:4px">
              <el-table-column v-for="c in FY96_FIXED.concat(FY96_HDR)" :key="c" :prop="c" min-width="110" show-overflow-tooltip>
                <template #header>
                  <div style="line-height:1.15;padding:1px 0">
                    <div>{{ zh(c) }}</div>
                    <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                  </div>
                </template>
              </el-table-column>
            </el-table>
            <div style="margin-top:8px;display:flex;gap:8px">
              <el-button size="small" @click="fy96.open = false">关闭</el-button>
            </div>
          </el-dialog>
          <!-- nb 钻取弹窗(331 批 I002 P3: 旧 tdnb 七弹窗位统一壳=dialog js 六文件五行集同构; 列集 NB_DLG_COLS 逐文件 jsp header verbatim) -->
          <el-dialog v-if="t.key === 'nb'" v-model="nb.dlg.open" :title="nb.dlg.title" width="92%" top="4vh" destroy-on-close>
            <el-table :data="nb.dlg.rows" v-loading="nb.dlg.busy" size="small" border height="440" style="margin-top:4px">
              <el-table-column v-for="c in nb.dlg.cols" :key="c" :prop="c" min-width="110" show-overflow-tooltip>
                <template #header>
                  <div style="line-height:1.15;padding:1px 0">
                    <div>{{ zh(c) }}</div>
                    <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                  </div>
                </template>
                <template #default="{ row }">
                  <span v-if="c === 'atb96z'">{{ blZh(nb.codes96z, row.atb96z) }}</span>
                  <span v-else-if="c === 'atb976'">{{ blZh(nb.codes976, row.atb976) }}</span>
                  <span v-else>{{ row[c] == null ? '' : row[c] }}</span>
                </template>
              </el-table-column>
            </el-table>
            <div style="margin-top:8px;display:flex;gap:8px">
              <el-button size="small" @click="nb.dlg.open = false">关闭</el-button>
            </div>
          </el-dialog>
          <!-- na 钻取弹窗(333 批 I001 P3: 旧 tdna 八弹窗位统一壳=dialog js 四文件行集同构; 列集 NA_DLG_COLS 逐文件 jsp header verbatim·列头 zh+物理名双行=NB_DLGS 同形) -->
          <el-dialog v-if="t.key === 'na'" v-model="na.dlg.open" :title="na.dlg.title" width="92%" top="4vh" destroy-on-close>
            <el-table :data="na.dlg.rows" v-loading="na.dlg.busy" size="small" border height="440" style="margin-top:4px">
              <el-table-column v-for="c in na.dlg.cols" :key="c" :prop="c" min-width="110" show-overflow-tooltip>
                <template #header>
                  <div style="line-height:1.15;padding:1px 0">
                    <div>{{ zh(c) }}</div>
                    <div v-if="zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                  </div>
                </template>
                <template #default="{ row }">
                  <span>{{ naCell(c, row) }}</span>
                </template>
              </el-table-column>
            </el-table>
            <div style="margin-top:8px;display:flex;gap:8px">
              <el-button size="small" @click="na.dlg.open = false">关闭</el-button>
            </div>
          </el-dialog>
          <!-- df 工资模板维护弹窗(305 批 I023 P3: 旧 tddf_dialog_addAa80.jsp 800×500 整面·仅新增支可达) -->
          <el-dialog v-if="t.key === 'df'" v-model="dfDlg.open" title="工资模板维护" width="800px" top="6vh" destroy-on-close @closed="dfDlgClosed">
            <el-form label-width="150px" size="small" style="max-width:640px" @submit.prevent>
              <el-form-item label="模板名称(aaa801)">
                <el-input v-model="dfDlg.row.aaa801" maxlength="50" placeholder="模板名称"/>
              </el-form-item>
              <el-form-item label="是否默认模板(aaa802)">
                <el-select v-model="dfDlg.row.aaa802" style="width:120px" placeholder="0/1">
                  <el-option value="1" label="1"/><el-option value="0" label="0"/>
                </el-select>
              </el-form-item>
              <el-form-item label="备注(aae013)">
                <el-input v-model="dfDlg.row.aae013" type="textarea" :rows="2" maxlength="100"/>
              </el-form-item>
              <el-form-item label="经办人(aae019)"><el-input :model-value="dfFmt(dfDlg.row.aae019)" disabled/></el-form-item>
              <el-form-item label="经办机构(aae020)"><el-input :model-value="dfFmt(dfDlg.row.aae020)" disabled/></el-form-item>
              <el-form-item label="经办日期(aae036)"><el-input :model-value="dfFmt(dfDlg.row.aae036)" disabled/></el-form-item>
            </el-form>
            <div style="margin-top:8px;display:flex;gap:8px">
              <wb-dsf-tip menu="人才派遣管理(派遣费用管理)" :page="t.page" area="工资模板维护弹窗" btn="保存"
                note="旧 dialog doSave(tddf_dialog_addAa80.js:9-28): isModifiedAndValidate 必录校验(label=aa80Store.ds.js metaData·「[模板名称]/[是否默认模板]校验未通过」形制)+模板名称重名门(:15 HQL count 新增支不排自身→REQ-tddf_dialog_addAa80-Q store=aa80Store 单支)「【模板名称】不能重复!」(:18)+REQ-tddf_dialog_addAa80-U→doSaveAa80(SERVICE 契约 {aa80,aae011}=网关 :303-:308·aaa802='1' 新支清其余默认=默认模板互斥 TddCases :144-:151·重放战役 49 册 WZ-01 旧侧实弹在案)→「保存成功!」(:23·弹窗不关=旧 save 回调同款, 关闭时父 onComplete resetForm=旧 :124-:126 同拍 dfDlgClosed)">
                <el-button type="primary" size="small" :loading="dfDlg.busy" @click="dfDlgSave">保存</el-button>
              </wb-dsf-tip>
              <el-button size="small" @click="dfDlg.open = false">关闭</el-button>
            </div>
          </el-dialog>
          <!-- ═══ 单313 I010 bo 双击详情弹窗(旧 tdbo_cont.js:26+tdbb_dialog_detail.jsp 883 行 7 FieldSet 只读整面) ═══ -->
          <el-dialog v-if="t.key === 'bo'" v-model="st.bod.open" title="员工详细信息" width="92%" top="4vh" destroy-on-close>
            <div v-loading="st.bod.busy" style="max-height:70vh;overflow:auto">
              <div style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>结算单元信息</b>
                <el-form inline size="small" style="margin-top:6px" @submit.prevent>
                  <el-form-item v-for="fd in BOD_TB93" :key="fd[0]" :label="fd[1]">
                    <el-input :model-value="boV(st.bod.tb93, fd[0])" disabled style="width:170px"/>
                  </el-form-item>
                </el-form>
              </div>
              <div style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>员工基本信息</b>
                <el-form inline size="small" style="margin-top:6px" @submit.prevent>
                  <el-form-item v-for="fd in BOD_G1" :key="fd[0]" :label="fd[1]">
                    <el-input v-if="!fd[2]" :model-value="boV(st.bod.row, fd[0])" disabled style="width:170px"/>
                    <span v-else style="color:#909399;font-size:12px">旧照片通道不在新平台=占位申报</span>
                  </el-form-item>
                </el-form>
              </div>
              <div style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>合同/协议信息</b>
                <el-form inline size="small" style="margin-top:6px" @submit.prevent>
                  <el-form-item v-for="fd in BOD_G2" :key="fd[0]" :label="fd[1]">
                    <el-input :model-value="boV(st.bod.row, fd[0])" disabled style="width:170px"/>
                  </el-form-item>
                </el-form>
              </div>
              <div v-if="st.bod.fls3" style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>退休三方协议信息</b>
                <el-form inline size="small" style="margin-top:6px" @submit.prevent>
                  <el-form-item v-for="fd in BOD_G3" :key="fd[0]" :label="fd[1]">
                    <el-input :model-value="boV(st.bod.row, fd[0])" disabled style="width:170px"/>
                  </el-form-item>
                </el-form>
              </div>
              <div style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>社保公积金信息</b>
                <el-form inline size="small" style="margin-top:6px" @submit.prevent>
                  <el-form-item v-for="fd in BOD_G4" :key="fd[0]" :label="fd[1]">
                    <el-input :model-value="boV(st.bod.row, fd[0])" disabled style="width:170px"/>
                  </el-form-item>
                </el-form>
              </div>
              <div style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>工资账号及经办信息</b>
                <el-form inline size="small" style="margin-top:6px" @submit.prevent>
                  <el-form-item v-for="fd in BOD_G5" :key="fd[0]" :label="fd[1]">
                    <el-input :model-value="boV(st.bod.row, fd[0])" disabled style="width:170px"/>
                  </el-form-item>
                </el-form>
              </div>
              <div style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>基本信息备注</b>
                <el-form size="small" style="margin-top:6px">
                  <el-form-item label="备注" style="width:100%">
                    <el-input :model-value="boV({ aae013: st.bod.note }, 'aae013')" disabled type="textarea" :rows="2"/>
                  </el-form-item>
                </el-form>
              </div>
              <div class="kv">附件域(1寸照片/身份证复印件/户口本复印件)=旧 doAjax tdba_tdbaAjax photoTemp 通道不存在于新平台=占位申报; 档案/职称/户籍大段旧注释死=不搬如实记</div>
            </div>
            <template #footer>
              <el-button size="small" @click="st.bod.open = false">关闭</el-button>
            </template>
          </el-dialog>
          <!-- ═══ 单313 I005 bc① jbxx 基本信息变更(不审核)(旧 tdbc_dialog_jbxx.jsp 420 行 48 字段直改 AC01) ═══ -->
          <el-dialog v-if="t.key === 'bc'" v-model="st.jbx.open" title="员工基本信息变更(身份证号码、姓名除外)" width="92%" top="4vh" destroy-on-close>
            <div v-loading="st.jbx.busy" style="max-height:66vh;overflow:auto">
              <div style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>基本信息</b>
                <el-form inline size="small" style="margin-top:6px" @submit.prevent>
                  <el-form-item v-for="fd in JBX_G1" :key="fd[0]" :label="fd[1]">
                    <el-input v-if="fd[0] !== 'age'" v-model="st.jbx.form[fd[0]]" :disabled="!!fd[2]" style="width:180px"/>
                    <el-input v-else :model-value="jbxAge" disabled style="width:80px"/>
                  </el-form-item>
                </el-form>
              </div>
              <div style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>学历信息</b>
                <el-form inline size="small" style="margin-top:6px" @submit.prevent>
                  <el-form-item v-for="fd in JBX_G2" :key="fd[0]" :label="fd[1]">
                    <el-input v-model="st.jbx.form[fd[0]]" style="width:180px"/>
                  </el-form-item>
                </el-form>
              </div>
              <div style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>职业资格信息</b>
                <el-form inline size="small" style="margin-top:6px" @submit.prevent>
                  <el-form-item v-for="fd in JBX_G3" :key="fd[0]" :label="fd[1]">
                    <el-input v-model="st.jbx.form[fd[0]]" style="width:180px"/>
                  </el-form-item>
                </el-form>
              </div>
              <div style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>用工信息</b>
                <el-form inline size="small" style="margin-top:6px" @submit.prevent>
                  <el-form-item v-for="fd in JBX_G4" :key="fd[0]" :label="fd[1]">
                    <el-input v-model="st.jbx.form[fd[0]]" :disabled="!!fd[2]" style="width:180px"/>
                  </el-form-item>
                </el-form>
              </div>
            </div>
            <template #footer>
              <wb-dsf-tip menu="人才派遣管理(查询与事项)" :page="t.page" area="基本信息变更(不审核)弹窗" btn="保存"
                note="旧 tdbc_dialog_jbxx.js doSave :10-:17: isModifiedAndValidate(无修改静默不发=304 恒行·JSP 零 required 直过)→REQ-04f33743 ac01Store 直改(不审核路径无门)→showMsg「保存成功。」verbatim; 公民身份号码/姓名两只读=标题「除外」verbatim; age=AC01 aac006 推算显示(旧 age 解析回填同语义)">
                <el-button type="primary" size="small" :loading="st.jbx.busy" @click="jbxSave">保存</el-button>
              </wb-dsf-tip>
              <el-button size="small" @click="st.jbx.open = false">关闭</el-button>
            </template>
          </el-dialog>
          <!-- ═══ 单313 I005 bc② mod1 变更基本信息(旧 tdbc_dialog_mod1.jsp 172 行 9 desc 双 form) ═══ -->
          <el-dialog v-if="t.key === 'bc'" v-model="st.mod1.open" title="员工基本信息变更" width="900px" top="6vh" destroy-on-close>
            <div v-loading="st.mod1.busy">
              <div style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>变更前(TC90 现值)</b>
                <el-form inline size="small" style="margin-top:6px" @submit.prevent>
                  <el-form-item label="公民身份号码(变更前)"><el-input :model-value="st.mod1.form.aac002" disabled style="width:220px"/></el-form-item>
                  <el-form-item label="性别(变更前)"><el-input :model-value="st.mod1.form.aac004" disabled style="width:100px"/></el-form-item>
                  <el-form-item label="姓名(变更前)"><el-input :model-value="st.mod1.form.aac003" disabled style="width:140px"/></el-form-item>
                </el-form>
              </div>
              <div style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>变更后(审核申请)</b>
                <el-form inline size="small" style="margin-top:6px" @submit.prevent>
                  <el-form-item label="公民身份号码(变更后)">
                    <el-input v-model="st.mod1.form.aac002_" style="width:220px" @blur="mod1IdBlur"/>
                  </el-form-item>
                  <el-form-item label="性别(变更后)"><el-input :model-value="st.mod1.form.aac004_" disabled style="width:100px"/></el-form-item>
                  <el-form-item label="姓名(变更后)">
                    <el-input v-model="st.mod1.form.aac003_" style="width:140px" @change="mod1NameChange"/>
                  </el-form-item>
                </el-form>
                <el-form inline size="small" @submit.prevent>
                  <el-form-item label="审核类型"><el-input model-value="25-员工基本信息审核" disabled style="width:170px"/></el-form-item>
                  <el-form-item label="审核标志"><el-input model-value="1-未审核" disabled style="width:120px"/></el-form-item>
                  <el-form-item label="审核内容"><el-input v-model="st.mod1.atb913" type="textarea" :rows="2" style="width:420px"/></el-form-item>
                </el-form>
              </div>
            </div>
            <template #footer>
              <wb-dsf-tip menu="人才派遣管理(查询与事项)" :page="t.page" area="变更基本信息弹窗" btn="保存"
                note="旧 tdbc_dialog_mod1.js doSave :18-:47: isModifiedAndValidate(必录 aac002_/aac003_=initPage setRequired verbatim)+无变更项目门(新旧同值)「无变更项目!」+TC92 atb910=0/TB91 atb912='2' saveWithOther×2 pk 互链(→/wb/tdbc-mod1-save 服务端单事务等价·aab00e/atb931 服务端自取=承载形变)→setReturn(1)+close→父 onComplete alert「您当前申请的《员工基本信息变更》已经提交成功，请等待审核！」(无 doQuery=新同); 身份证 blur=旧 doCheckAac002(:73-:126) PRC_PARSE_AAC002 等价(/wb/parse-aac002)「身份证号码不符合规则」/重名「该身份证号码在系统中的姓名为【X】!」+回填 atb913 无叹号形 verbatim; 姓名 change=旧 doSetAtb913(:50-:70)「姓名未发生变化!」+atb913 有叹号形 verbatim">
                <el-button type="primary" size="small" :loading="st.mod1.busy" @click="mod1Save">保存</el-button>
              </wb-dsf-tip>
              <el-button size="small" @click="st.mod1.open = false">关闭</el-button>
            </template>
          </el-dialog>
          <!-- ═══ 单313 I005 bc③ htbg 变更合同信息(审核)(旧 tdbc_dialog_htbg.jsp 910 行 106 desc 7 FieldSet 双轨) ═══ -->
          <el-dialog v-if="t.key === 'bc'" v-model="st.htb.open" title="员工合同信息变更(审核)" width="92%" top="4vh" destroy-on-close>
            <div v-loading="st.htb.busy" style="max-height:66vh;overflow:auto">
              <div v-for="g in HTB_GROUPS" :key="g.t" style="border:1px solid #dcdfe6;border-radius:4px;padding:8px;margin-bottom:8px">
                <b>{{ g.t }}</b>
                <el-form v-for="(rw, ri) in g.rows" :key="ri" inline size="small" style="margin-top:6px" @submit.prevent>
                  <el-form-item v-for="fd in rw" :key="fd[0]" :label="fd[1] || zh(fd[0])">
                    <el-input v-if="fd[2] === 'edit'" v-model="st.htb.atb913" type="textarea" :rows="2" style="width:420px"/>
                    <el-input v-else v-model="st.htb.form[fd[0]]" :disabled="!!fd[2] || (!st.htb.leader && HTB_LEADER_OFF.includes(fd[0]))" style="width:180px"/>
                  </el-form-item>
                </el-form>
              </div>
            </div>
            <template #footer>
              <wb-dsf-tip menu="人才派遣管理(查询与事项)" :page="t.page" area="变更合同信息(审核)弹窗" btn="保存"
                note="旧 tdbc_dialog_htbg.js doSave(:31-:56): isValidate(JSP 零 required=直过)→MessageBox.confirm「是否确认提交变更信息，提交后将不能进行修改。」verbatim→tc92Store_cb atb910=atc900/tb91 atb912='2' atb91z=0 saveWithOther×2 pk 互链(→/wb/tdbc-htbg-save 服务端单事务等价·aab00e/atb931 服务端自取=承载形变)→setReturn(1)+close→父 onComplete alert「您当前申请的《员工合同信息变更》已经提交成功，请等待审核！」+doQuery; 九个 onChange connect 全注释死=六门基数区间校验+折算联动全死面不搬; 非 leader 12 组 disabled verbatim(:745-:760)">
                <el-button type="primary" size="small" :loading="st.htb.busy" @click="htbSave">保存</el-button>
              </wb-dsf-tip>
              <el-button size="small" @click="st.htb.open = false">关闭</el-button>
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
          <el-form v-if="azba.row" label-width="110px" style="max-width:640px" @submit.prevent>
            <el-form-item label="姓名"><el-input v-model="azba.row.aac003" :disabled="azba.row.aac001 != null"/></el-form-item>
            <el-form-item label="身份证"><el-input v-model="azba.row.aac002" :disabled="azba.row.aac001 != null"/></el-form-item>
            <el-form-item label="联系电话"><el-input v-model="azba.row.aae005" placeholder="aae005"/></el-form-item>
            <el-form-item label="手机号(aae00c)"><el-input v-model="azba.row.aae00c" placeholder="aae00c 手机号·必录"/></el-form-item>
            <el-form-item label="现户籍所在地(cab299)"><el-input v-model="azba.row.cab299" placeholder="cab299 现户籍所在地·必录"/></el-form-item>
            <el-form-item label="招工性质(aac013)"><el-input v-model="azba.row.aac013" placeholder="aac013 招工性质·必录"/></el-form-item>
            <el-form-item label="用工性质(aae00p)"><el-input v-model="azba.row.aae00p" placeholder="aae00p 用工性质·必录"/></el-form-item>
            <el-form-item label="是否海外人员(aae00r)"><el-input v-model="azba.row.aae00r" placeholder="aae00r 是否海外人员·必录"/></el-form-item>
            <el-form-item label="居住地址"><el-input v-model="azba.row.aac010" placeholder="aac010"/></el-form-item>
            <el-form-item label="户口性质"><el-input v-model="azba.row.aac009" placeholder="aac009"/></el-form-item>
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
        <!-- hac 经营情况统计表(按单位)整面(353 批 I048 P3·旧 tdhac_cont.js :1-76+jsp 75 行亲读·
             azba 硬编码页签先例形=旧页无主网格无查询 REQ·12册 §13「无网格, 结果在 iframe 里加载报表」·
             菜单序差异如实注记=新面自定义面集中区与 azba 同区)。统计写键=接线验证形(过程在册
             TdStatCases.kt :1426-1432 四参逐字)·⚠红线裁量继承(卷41): 统计键零实弹(重灌 DELETE+INSERT
             无键域隔离·12册 ⚠并发覆盖语义)·条件双必录(aae002/aaa030 ds nullable=false validate 门) -->
        <el-tab-pane key="hac" name="hac" label="经营情况统计表(按单位)">
          <div class="kv">统计报表消费面 — 「统计」=写重灌面(清空重灌 TJ0Z1 统计中间表·先毁后建·12册 ⚠并发两经办人同月互覆盖=红线键·probe/ui 不实弹); 「查询」=iframe 报表消费(旧 Report-ResultAction.do 通道替换=/wb/report-pilot/static·reportId=4a530736 不在新端分发四支=400 诚实呈现·模板迁移=池① R 系批候只注记不并批); 条件双必录=旧 ds 元数据 aae002/aaa030 双 nullable=false; ⑥死组不搬(cont :15/:23-24 注释死 kanA 在档)</div>
          <el-form inline size="small" style="margin:4px 0" @submit.prevent>
            <el-form-item label="业务年月">
              <el-date-picker v-model="hac.ym" type="month" value-format="YYYYMM" :clearable="true"
                placeholder="业务年月" style="width:130px"/>
            </el-form-item>
            <el-form-item label="险金户主键">
              <el-input :model-value="hac.aaa031" readonly clearable style="width:220px;cursor:pointer"
                placeholder="点击选择险金户头" @click="hac.qs.open = true" @clear="hacQsClear"/>
            </el-form-item>
            <wb-dsf-tip menu="统计查询(td/h)" page="经营情况统计表(按单位) tdhac_cont" area="工具栏" btn="统计(jsid_tj)"
              note="旧 jsid_tj→doTj(tdhac_cont.js:34-57): form_1.validate 门「请校验必录项目!」(:55-57 半角叹号)→PKG_统计报表.PRC_劳务派遣单位经营情况统计表 [aae002,aaa030,aae011,aae011](:38-40 四参·新 api.proc 具名通路 prm_aae002/prm_aaa030/prm_account/prm_aae011)→appCode=-1 alert errMsg(:41-46)→成功 showMsg「统计成功!」(:48 半角)+initPage 刷新(:49)。后端已移植(TdStatCases.kt :1426-1432 TdStatJyqkProc·:778 jyqkTjb·341 批验过计数腿)=接线验证形非移植。⚠统计=写操作(DELETE FROM TJ0Z1 :786-788 按年月+经办清空→游标逐户头重算 INSERT=先毁后建重灌·12册 ⚠并发两经办人统计同月互相覆盖)=红线裁量继承(卷41)·probe/ui 只做空表单门拦截零库写·条件齐备态点击=红线不点">
              <el-button size="small" type="primary" :loading="hac.busy" @click="hacTj">统计</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="统计查询(td/h)" page="经营情况统计表(按单位) tdhac_cont" area="工具栏" btn="查询(jsid_query)"
              note="旧 jsid_query→initPage(tdhac_cont.js:59-76): form_1.validate 门(:74-76 同文案)→para=&aae002=&aaa030=&aae011=(:65)→url=Report-ResultAction.do?reportId=4a530736-cf27-4b14-abe2-dbb6290372a2//tddd_dialog2表报(:66-68 注释 verbatim)→iframe 高 540px+setSrc(:69-70)。纯读消费链·通道替换=/wb/report-pilot/static(287 批接线先例形·tddy.js :101 同构)·4a530736 不在新端 static 分发四支=400 诚实呈现(O04b 旧端同参=引擎错误页同形·通道替换面声明·ReportPilotController.kt :223)·报表模板迁移=池① R 系报表模板批候(343 建议批次候联动·只注记不并批)">
              <el-button size="small" @click="hacInitPage">查询</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip menu="统计查询(td/h)" page="经营情况统计表(按单位) tdhac_cont" area="工具栏" btn="清空(btn_reset)"
              note="旧 btn_reset→resetForm(tdhac_cont.js:26-32): tj0z1Store reset+addRow({})+clearStateNoEvent+form_1 bind row0+aae002 预填当前月 yyyyMM(:31 同态); 旧 doClearAa03Bz(:20-25 onClear 支=值清同态)由险金户输入 clear 承载(hacQsClear)">
              <el-button size="small" @click="hacReset">清空</el-button>
            </wb-dsf-tip>
          </el-form>
          <div class="kv" style="margin-top:2px">统计结果(旧 TitlePane title=统计结果 size=600px·lemis.layout.Iframe jsid=iframe·540px=旧 :69 domNode.style.height verbatim·旧 iframe 初态空)</div>
          <div v-if="hac.src" style="border:1px solid #dcdfe6;background:#fff">
            <div style="font-size:12px;color:#909399;padding:4px 8px">报表通道(旧 Report-ResultAction.do 通道替换·287 批接线先例形): <code>{{ hac.src }}</code></div>
            <iframe data-wb="hac-frame" :src="hac.src" style="width:100%;height:540px;border:0;display:block"
              title="经营情况统计表(按单位)报表消费(4a530736)"></iframe>
          </div>
          <div v-else class="kv" style="color:#909399">（旧 iframe 初态空·查询/统计成功后加载报表）</div>
          <!-- 险金户 QS 弹窗(qs_aa03 承载形变: 旧 QuickSearch popup 550×200 三列 verbatim[险金户头名称
               200/社保账号 150/公积金账号 150·QuickSearchConfig.xml :2989]→EP el-dialog; type-to-filter
               →显式检索键=iwQSearch 349 先例形·aaa031 LIKE '%?%' 包含形→aaa031__like 单301 课·
               defaultRowNumber 30→pageSize 30·点行即选=旧 popup 同态·「未检索到险金户头」=新面承载文案) -->
          <el-dialog v-model="hac.qs.open" title="险金户头选择" width="640px" append-to-body>
            <el-form inline size="small" @submit.prevent>
              <el-form-item label="险金户头名称">
                <el-input v-model="hac.qs.kw" style="width:200px" placeholder="名称包含检索" @keyup.enter="hacQsSearch"/>
              </el-form-item>
              <el-button size="small" type="primary" :loading="hac.qs.busy" @click="hacQsSearch">检索</el-button>
            </el-form>
            <el-table :data="hac.qs.rows" size="small" highlight-current-row @row-click="hacQsPick" max-height="320">
              <el-table-column prop="aaa031" label="险金户头名称" min-width="200"/>
              <el-table-column prop="aaa032" label="社保账号" min-width="150"/>
              <el-table-column prop="aaa033" label="公积金账号" min-width="150"/>
            </el-table>
          </el-dialog>
        </el-tab-pane>
      </el-tabs>
      <div class="kv">未接线名单(079+081, 152 更新·309 tdla 摘☠已接整页): td/h/ab 保险统计☠ + 财务域 8 页☠(tdla 工资发放〔309 已接整页·tdla.js·摘☠〕/tdlc 可发确认/tdld·tdls 到账/tdlt 垫付申请/tdlu 发票申请单位/tdlw 欠费核销/tdlz 垫付审核——卷45 BROKEN)+tdba 新增申请☠+tdna 提醒管理已接(333 批整面=na 页签·判死翻案见回执 159)+td/f 全段无 cont.jsp; tdhq 用途待考维持; 需后端 9 proc(增减确认/过月族)=死候选证据随 079 回执; tdil/tdim/tdiq/tdis/tdic/tdiu/tdhz 七页签原「无码/待考」甄别经 09册回源定谳在册可路由, 152 波已接线(上方七页签)</div>
    </div>`,
    setup() {
      onMounted(onMountedAll);
      return { st, TABS, gridTabs: TABS.filter(t => !t.form), azba, azbaSearch, azbaSave, azbaDel, azbaGate, azbaTab, azbaTabDel, azbaDlgOpen, azbaDlgSave, azbaDlgAdd, azbaImport, azbaFmt, azbaLoadCodes, AZBA_D0_COLS, AZBA_B0_COLS, AZBA_DLG_JYBJ, AZBA_DLG_GZJL, AZBA_DLG_DATES, AZBA_CODE_CATS, load, clearF, saveCols, pickAll, pickDef, advAdd, advDel, advClear, advCount, condExport, condPick, condImportFile, expServer, expClient, lxv, lxvOpen, lxvLoad, lxvReset, lxvDel, LXV_COLS, lxFp, lxFpOpen, lxFpSave, lxOpts, FP_DETAIL, FP_DETAIL_ZH, OPS, onSave, api, zh: WB.zh, lvAdd, lvMod, lvCon,
      iwFp, IW_FIELDS, IW_ZH, IW_MONEY, IW_EDIT, iwAdd, iwMod, iwDel, iwSave, iwQSearch, iwPick, iwSum, iwShow, iwClosed, iwFmt, iwZhCode,
      hac, hacValidate, hacTj, hacInitPage, hacReset, hacQsSearch, hacQsPick, hacQsClear, // 353 批 I048 P3(323 课恒行=模板可调函数必须进 return)
      bl, blZh, blOldName, blToNew, blToNewAll, blToOld, blToOldAll, blConfirm, blResetFace, onUnitChange, onGridSelAll,
        dabEdit, DAB_FIELDS, dabEditOpen, dabAdd, dabQSearch, dabPick, dabSave, dabShow,
        fy96, FY96_FIXED, FY96_HDR, fy96Open, fy96Load,
        nb, NB_STATS, nbTj, nbReset, nbOpenDlg,
        na, NA_STATS, naTj, naOpenDlg, naCell,
        dfd, dfDlg, dfdLoad, dfdRowClick, dfdAdd, dfdSave, dfdDel, dfdAaa902, dfdDirty,
        dfDlgOpen, dfDlgSave, dfDlgClosed, dfFmt, onGridSel,
        onDbl, boDetOpen, boV, BOD_TB93, BOD_G1, BOD_G2, BOD_G3, BOD_G4, BOD_G5,
        jbxOpen, jbxSave, jbxDirty, jbxAge, JBX_G1, JBX_G2, JBX_G3, JBX_G4,
        mod1Open, mod1IdBlur, mod1NameChange, mod1Save,
        htbOpen, htbSave, HTB_GROUPS, HTB_LEADER_OFF };
    },
  };
})();
