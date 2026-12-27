/* 统计查询页(单388 菜单重组·旧树 h 组「统计查询」): 原 query.js 五混挂页拆分——本页留
   td/h 统计族 10 页签(hb/hc/hcc/hdd/hff/hm/hq/tdhaa/tdhaa2/tdhz)+hac 面+fy96 钻取;
   事项族 i 组+nb/na → matters.js, b 族 → emplq.js, d 族 → fees.js, l 族 → finq.js,
   azba → unitfile.js。机械行切片(work/ddcp_menu/split388.py) verbatim; 形变四处/页
   (TABS 归属/onMountedAll 裁剪/el-tabs @tab-change 裁 naTj 支/setup return 重生成)。 */
(() => {
  const { reactive, onMounted, onUnmounted } = Vue;
  const { api } = WB;
  const { ElMessage, ElMessageBox } = ElementPlus;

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
    { key: "hq", label: "协议单元查询", page: "待考 tdhq_cont", sort: "aae036",
      note: "V_AB01_TB90_TB93(用途待考名单); 旧 doQuery 非 leader aaz011=aae011 条件(旧 tdhq_cont.js:33-37)=死条件: V_AB01_TB90_TB93 无 AAZ011 列(Oracle user_tab_columns 299 实拍 work/ddcp299/ora_cols299.log·PG 同), 非 leader 查询在旧侧必 ORA-00904=死路径, 不随迁(299 池② I037 P4 考据勘正, 加过滤=静默丢弃或复刻报错均伪行为)",
      q: "REQ-f819b14cd4534131ac554cc8fe9e9bcb" },
    // ── B7-6 收官波五段 (081) ──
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
    { key: "tdhz", label: "退休查询", page: "退休查询 tdhz_cont", note: "TC10 退休行(旧 tdhz 主网格 tc10Store 同款 REQ, 05卷:120)", sort: "aae036",
      q: "REQ-1066d519918b4255b3e539b18d24f914" },
    // ── 单433 子波1 A 级 5 叶复活(tdha/tdhbb/tdhee 族·仿旧菜单叶 state disabled→tab·gen391 REVIVE_OVR) ──
    { key: "tdha", label: "单位派遣协议查询", page: "单位派遣协议查询 tdha_cont",
      note: "V_DW_TB90 单位派遣协议宽视图(单433 子波1 复活叶·旧 tdha 主网格同款 REQ); store 显式 pin v_dw_tb90Store_1(旧 root_grid binding 同名 tdha_cont.jsp:142·候选序首 v_dw_tb90Store 系表单 binding jsp:26=甄别件); 非 leader 固定过滤 aaz011=本经办人(旧 :15-17 verbatim isLeader 分支→__fx 绑参·列名 aaz011 非 zzz011·PG v_dw_tb90 列在册 information_schema 实拍); 排序=无(旧两 ds order=\"\"+无 setOrder=自然序·QueryExecutor 主键升序同态申报); 28 列=旧 root_grid verbatim(fixed aab004/aab003+header 26·旧 jsp :144-:170 亲读·码表转译列显示原值=296 先例族); 条件=组合 14 行=旧 form_1 verbatim(sqlopera 恰 5: aab004/aae004/aab013 like+atb905 ge/le·余 eq; 码值下拉填码值=296 先例族); 详细弹窗=旧 btn_detail 活键(A55 族可见可用重建): 未选门「请选择一条单位派遣协议信息！」(:39-41 verbatim)→REQ-tdha_dialog_detail-tb90Store-Q by atb900→四 FieldSet 41 域全只读(基本信息16/协议信息12/社保信息8/终止解除信息5·旧 tdha_dialog_detail.jsp :25-:360 亲读); 联系人子面=旧侧不存在(分级表「tb90_contacts 子面」注记考据翻案: tb90Store_detail_tb90_contactsSet.ds.js 系孤儿 ds·全域 grep 零 include 零绑定零 REQ 零触发=旧运行态无此面)→新侧不复刻=旧同态(tb90_contacts 表现存 0 行另注); 无写按键",
      q: "REQ-tdha_cont-tb90Store-Q", store: "v_dw_tb90Store_1",
      cols: ["aab004", "aab003", "aab00e", "aaa021", "aab998", "aab020", "aab022", "atb905", "atb906", "atb907",
        "atb90t", "atb90r", "aab021", "aae004", "aae005", "aab013", "aab014", "aae007", "aae015", "aae006",
        "atb908", "atb90ac", "atb909", "atb90y", "atb90ab", "atb90c", "atb903", "atb904"],
      advPreset: [{ c: "aab004", o: "like" }, { c: "aae004", o: "like" }, { c: "aab013", o: "like" },
        { c: "atb905", o: "ge" }, { c: "atb905", o: "le" }, { c: "aab998", o: "eq" }, { c: "aab003", o: "eq" },
        { c: "aab020", o: "eq" }, { c: "aab00e", o: "eq" }, { c: "aab021", o: "eq" }, { c: "atb903", o: "eq" },
        { c: "atb904", o: "eq" }, { c: "atb90t", o: "eq" }, { c: "atb90r", o: "eq" }],
      fixed: [{ c: "aaz011", o: "eq", oper: true, leaderOnly: true }] },
    { key: "tdhbb", label: "到账信息查询", page: "到账信息查询 tdhbb_cont", sort: "atb970", order: "asc",
      note: "TB97 到账行(单433 子波1 复活叶·旧 tdhbb 主网格同款 REQ); store 显式 pin tb97Store(旧 grid_1 binding tdhbb_cont.jsp:108·结果 store 恰候选序首仍显式 pin=恒行; tb97Store_1 系查询表单 binding jsp:26=甄别件); 排序 atb970 asc=旧 setOrder(到账流水号升序 tdhbb_cont.js:15)同款(旧 views orderType client 客户端排序→服务端 sort 同语义); dstatus='1' 预填=旧 init(cont.js:7-10 jsid_dstatus='1')同款用户可清; 15 列=旧 grid_1 verbatim(fixed atb976/aab004/aac002/aac003+header 11·旧 jsp :110-:126 亲读·码表转译列 atb976/dstatus/aae114 显示原值=296 先例族); 条件=快捷 dstatus+组合 8 行=旧 form_1 verbatim(aae036 ge/le+atb974 ge/le+atb976 eq+aab004 rlike+aac002 eq+aac003 rlike·旧 sqlopera 6 亲读; 旧 init aae036_b/e 预填当前DB时间不复刻=日期区间预填形变申报·既有页签族同形); 旧 toolbar export=1 导出腿=导出键族既有覆盖; 无写按键",
      q: "REQ-c7c3de421cde41aaa05745c1172f3064", store: "tb97Store",
      cols: ["atb976", "aab004", "aac002", "aac003", "atb971", "atb974", "aae013", "atb973_1", "atb973",
        "atb972", "dstatus", "aae114", "aae136", "aae019", "aae036"],
      preset: { col: "dstatus", val: "1" },
      advPreset: [{ c: "aae036", o: "ge" }, { c: "aae036", o: "le" }, { c: "atb974", o: "ge" },
        { c: "atb974", o: "le" }, { c: "atb976", o: "eq" }, { c: "aab004", o: "rlike" },
        { c: "aac002", o: "eq" }, { c: "aac003", o: "rlike" }] },
    { key: "tdhee", label: "单位欠费核销记录", page: "清欠信息查询 tdhee_cont", sort: "aae036",
      note: "V_TB9A 清欠视图=旧 tdhee tab1(单433 子波1 复活叶·旧页 TabContainer 上下三 tab 拆三页签承载=tdhaa/tdhaa2 先例形·tab 标题 verbatim「单位欠费核销记录」tdhee_cont.jsp:30); store 显式 pin v_tb9aStore_1(旧 grid_1 binding jsp:92·结果 store=候选序第 2·无后缀三 store 系查询表单 binding=甄别件); 排序 aae036 desc=旧 setOrder 同款(tdhee_cont.js:34); 非 leader 固定过滤 zzz011=本经办人(旧 :28-32 verbatim·PG 三视图 zzz011 列在册 information_schema 实拍); dstatus='1' 预填=旧 init(cont.js:10)同款; 11 列=旧 grid_1 verbatim(fixed atb931/aae002/atc937/atb961/atb9a1+header dzzt/atb971/atb974/dzzy/aae019/aae036·旧 jsp :94-:106 亲读·码表转译列显示原值=296 先例族); 条件=快捷 dstatus+组合 5 行=旧 form_1 tab1 verbatim(aae036 ge/le+atb931 like+aae002 eq+atc937 eq); 旧 grid_1 内嵌 查看费用清单/查看到账信息 两键 init display:none 且无显示代码(cont.js:11-12)=永久隐藏死 UI 不搬(与 hdd A55 重建面区分: 彼有 connect 活·此无); 无写按键",
      q: "REQ-f5aa55e90fcb441ebb32f2940104c45c", store: "v_tb9aStore_1",
      cols: ["atb931", "aae002", "atc937", "atb961", "atb9a1", "dzzt", "atb971", "atb974", "dzzy", "aae019", "aae036"],
      preset: { col: "dstatus", val: "1" },
      advPreset: [{ c: "aae036", o: "ge" }, { c: "aae036", o: "le" }, { c: "atb931", o: "like" },
        { c: "aae002", o: "eq" }, { c: "atc937", o: "eq" }],
      fixed: [{ c: "zzz011", o: "eq", oper: true, leaderOnly: true }] },
    { key: "tdhee2", label: "个人欠费核销记录", page: "清欠信息查询 tdhee_cont", sort: "aae036",
      note: "V_TB9A_GR 个人清欠视图=旧 tdhee tab2(旧 tab 标题 verbatim jsp:117); store 显式 pin v_tb9a_grStore_1(旧 grid_2 binding jsp:179); 排序 aae036 desc=旧 doQuery1 :53 同款; 非 leader 固定过滤 zzz011=本经办人(旧 :47-51 同款); dstatus='1' 预填=旧 init jsid_dstatus1(cont.js:18)同款; 12 列=旧 grid_2 verbatim(fixed aac003/aac002/atb931/atc931+header atc937/atc93e/atb9a1/atb971/atb974/dzzy/aae019/aae036·旧 jsp :181-:194 亲读·fixed 列上两 codelist 系旧复制残留不随迁=如实); 条件=快捷 dstatus+组合 5 行=旧 form_2 verbatim(aac002 rlike+aac003 rlike+atb931 like+atc931 eq+atc937 eq); 旧 doQuery1 两病(条件源写死 form_1 cont.js:48 跨 tab 取条件+结果回填 grid_1 :56 grid_2 永不填充=真 bug)新侧均不搬: 条件取自身条件行+结果绑自身网格=修复面如实记(tdhaa tab2 同先例)",
      q: "REQ-cbf2592970af47bfab71bc400813ad7b", store: "v_tb9a_grStore_1",
      cols: ["aac003", "aac002", "atb931", "atc931", "atc937", "atc93e", "atb9a1", "atb971", "atb974",
        "dzzy", "aae019", "aae036"],
      preset: { col: "dstatus", val: "1" },
      advPreset: [{ c: "aac002", o: "rlike" }, { c: "aac003", o: "rlike" }, { c: "atb931", o: "like" },
        { c: "atc931", o: "eq" }, { c: "atc937", o: "eq" }],
      fixed: [{ c: "zzz011", o: "eq", oper: true, leaderOnly: true }] },
    { key: "tdhee3", label: "单位一次性费用核销记录", page: "清欠信息查询 tdhee_cont", sort: "aae036",
      note: "V_TB9A_YCX 一次性核销视图=旧 tdhee tab3(旧 tab 标题 verbatim jsp:200); store 显式 pin v_tb9a_ycxStore_1(旧 grid_3 binding jsp:250·doQuery2 唯一正确回填 cont.js:75); 排序 aae036 desc=旧 doQuery2 :72 同款; 非 leader 固定过滤 zzz011=本经办人(旧 :66-70 同款); dstatus 无预填=旧 init 复制残留如实照搬(cont.js:24 写 jsid_dstatus 应为 dstatus2·tab3 默认值从未设置=旧侧自身缺陷面); 8 列=旧 grid_3 verbatim(fixed dzzt/atb9a1+header atb971/atb974/dzzy/aae013/aae019/aae036·旧 jsp :252-:261 亲读); 条件=组合 4 行=旧 form_3 verbatim(aae036 ge/le+dstatus eq+dzzt like)",
      q: "REQ-0d2efdc5f4154c659367d60eba3ad22a", store: "v_tb9a_ycxStore_1",
      cols: ["dzzt", "atb9a1", "atb971", "atb974", "dzzy", "aae013", "aae019", "aae036"],
      advPreset: [{ c: "aae036", o: "ge" }, { c: "aae036", o: "le" }, { c: "dstatus", o: "eq" },
        { c: "dzzt", o: "like" }],
      fixed: [{ c: "zzz011", o: "eq", oper: true, leaderOnly: true }] },
  ];

  /* 单468 batch4(申报件 work/ddcp468/申报件_单468批4_query站范围.md·f9 五裁全准
     2026-12-19+数据域全量复核勘误): 渲染层码表翻译 43 行(9 子面·主网格 gridTabs
     v-for 共用列一刀收割, 批1/批2/批3 special/emplq/report 同法)。**落刀前数据域
     复核三翻案**(申报 46→43·ledger 同名锚但列数据恒 miss=旧渲染 raw 接线=虚翻,
     506 裁② ABP001 同律): hm|aaa901=年月串(202507…)对工资项目 12 码/hm|aaa009=
     8 位编号串(00161661…)对参数状态 2 码/hb|aae119=人名(魏海霞…)对单位状态
     4 码——三列不注册=原值直显。候裁不改码 12 行=上三+错配恒 miss 7(hb|aae002
     年月对 atb992/hb|atb931+tdhaa|atb931+tdhaa2|atb931 单位名 varchar/tdhaa2|
     aac002 零行锚/tdhaa2|atc931 年月对 atb96z·AAE002 双侧零行判族 333/批2 tddy/
     批3 b 面)+tdhaa2|atc93w=条件行 296 族既判(有意不注册防死注册虚升)。
     atc0a1=错配按锚接线(f9 批4 裁①: 旧 tdhb_cont.jsp:113 codelist=
     lemis_codelist_dstatus·tc0a.atc0a1={1:832,0:10} 命中 DSTATUS 键域→旧运行态
     显示 正常/等待=按锚复刻与旧一致·ATC0A1 本义=修复向不入本波)。 */
  const QUERY_CODEFMT = {
    // hb 公积金基数上下限(aae119 列数据=人名恒 miss 不注册)
    aae114: "AAE114", atc0a1: "DSTATUS",
    // hcc 费用垫付 / hdd 发票信息(atb993 多值逗号串 miss=raw 同态·单值行命中与旧逐值同态)
    atb96z: "ATB96Z", atb982: "ATB982", atc937: "ATC937", dstatus: "DSTATUS",
    atb991: "ATB991", atb992: "ATB992", atb993: "ATB993", atb99z: "ATB99Z",
    // hff 提交审核
    aac009: "AAC009", aac012: "AAC012", atb911: "ATB911", atb912: "ATB912", atc90l: "ATC90L",
    // hm 人员档案(bbb002=银行网点码表 78% 命中·aac005 94%/aac011 92% 部分命中=
    // miss 行旧 raw 新同态; aaa009/aaa901 数据域恒 miss 不注册 f9 批4 裁③同律)
    aac004: "AAC004", aac005: "AAC005", aac008: "AAC008", aac011: "AAC011",
    aae00p: "AAE00P", atb90r: "ATB90R", atc90f: "ATC90F", atc90p: "ATC90P",
    atc90pa: "ATC90PA", atc90pb: "ATC90PB", atc90w: "ATC90W", bbb002: "BBB002",
    // hq 协议 / tdhz 退休
    atb90ac: "ATB90AC", atb90y: "ATB90Y", atb93t: "ATB93T",
    atc101: "ATC101", atc104: "ATC104", atc105: "ATC105",
    // tdhaa2 发放标记(批6 扩充令②: tc93.atc93w 值域 0/1 两值⊆ATC93W 键域 hit=100%·ATC93W
    // 双侧 2 行=0 否/1 是 PG+Oracle 全同·旧锚 lemis_codelist_atc93w 同名按锚接线·
    // f9 追认令准·直查证据 work/ddcp510/b6_query14_probe_out.txt·注: 本块注释禁用
    // 花括号字符=scan401 cfm 正则以右花括号为捕获界·注释带花括号截断注册键
    // =atc93w run1 缺翻残行课)
    atc93w: "ATC93W",
  };
  const QCMAPS = {};
  for (const f in QUERY_CODEFMT) QCMAPS[f] = reactive({});
  async function loadQueryCodes() { // AA10 正本拉取(逐族成功才覆写·失败保原码直显不白屏)
    const _maps = QCMAPS; for (const f in _maps) WB.codeFmt[f] = _maps[f]; // 先注册后填(批8 同族刀·513 候勘件裁决扩围六站): 首渲读 reactive proxy 建 get 依赖, 键填触发重渲自动翻——尾行注册形=自动载入早于拉取完成即 raw 定格(批7 r6 课); WB.fmtCol 消费; audit.js 同键 atb911/atb912 后写覆盖=同一 AA10 正本值等义零实害·如实注
    const cats = [...new Set(Object.values(QUERY_CODEFMT))];
    for (const cat of cats) {
      try {
        const rows = await api.wb("/codes?category=" + encodeURIComponent(cat));
        if (!rows || !rows.length) continue;
        for (const r of rows)
          for (const f in QUERY_CODEFMT)
            if (QUERY_CODEFMT[f] === cat) QCMAPS[f][String(r.aaa102)] = r.aaa103;
      } catch (e) { /* 拉取失败: 原码直显 */ }
    }
  }

  /* 单468 batch6 扩充令①(f9 转发用户终裁·2026-12-19): hc|atc937 修复向转正=撤 508
     batch4 补正的 QUERY_FMT_EXEMPT hc:['atc937'] 豁免·atc937 接线翻译恢复。法理翻案=
     恒行册修订: 508「忠实→已翻=豁免默认」翻案为「正确翻译径落默认(申报如实注+实拍核
     +虚翻防线不变)」——用户终裁「前台页面不必完全一致·功能一致即可」=前台渲染层验收
     基线改功能等价; 旧 tdhc_cont.jsp:102 裸 cell 无 meta 的 raw 契约不再约束新前台
     (对照: tdhaa_cont.jsp:85 有 meta 同列=旧侧两面形本就分裂·hc 对齐 tdhaa 族翻译=
     功能等价向)。落刀前实拍核: tc93.atc937 nonnull=1237299 dist=5 值域{1..5}⊆ATC937
     键域 hit=1237299/1237299=100%(f9 亲算同)·真翻非虚翻。PQ.14b 探针腿随批反向为
     翻译断言。 */
  // 单470 批2: tdhaa 面日期纯化分流(裁定=f9 518 验收条8 显示层截 yyyy-MM-dd 复刻旧 91
  // 契约 DateDisplayFormatter 默认)·面级分流=column.className==="tdhaa"(网格 :class-name
  // =t.key 现成)——白名单仅 tdhaa 生效·hm/hb/hcc 等面同名列 cand/need_purify_t 域=批3 界
  // 勿提前罩·QUERY_DATE_COLS=col_ledger tdhaa 面 4 名(cand aae036/aae136/aae236+
  // need_purify aae336·默认列集仅 aae036 显示·余 colShow 可选列勾选即罩)·可逆=还原本
  // 函数为 WB.fmtCell 直通即回批1 普查态。
  const QUERY_DATE_COLS = ["aae036", "aae136", "aae236", "aae336"];
  // 单470 批3: hm 面日期纯化分流(同 tdhaa 形·518 裁定显示层截 yyyy-MM-dd 复刻旧 91 契约)
  // ·面级分流=column.className==="hm"(网格 :class-name=t.key 现成)·HM_DATE_COLS=
  // col_ledger query|hm 面 46 名(need_purify_t 41+面内 cand 5·BEFORE 复拍 aae036
  // iso_t×10 双端=wire 实证)·可逆=删本臂即回批2 态。
  const HM_DATE_COLS = ["aaa801", "aac006", "aac007", "aac181", "aac184", "aac185", "aae036", "aae136", "aae236", "aae336", "atb905", "atb906", "atb907", "atc90ab", "atc90ac", "atc90ae", "atc90ak", "atc90al", "atc90au", "atc90ax", "atc90b", "atc90c", "atc90d", "atc90e", "atc90i", "atc90j", "atc90q", "atc915", "atc972", "atc975", "atc982", "atc983", "atc9f2", "atc9f5", "atc9f6", "atc9f7", "atc9f9", "atc9fa", "atc9fc", "atc9fd", "atc9ff", "atc9fg", "atc9fj", "atc9fn", "atc9fp", "bae036"];
  // 单470 批4: hac/hc/hdd/tdhaa2/tdhz 五面日期纯化分流(518 裁定截 yyyy-MM-dd)·面集+列
  // 池形(五面刀行列各 1 名 aae036)·wire 实证=hac REQ-1c36fc32/hc REQ-271a67cf/hdd
  // REQ-85546e72/tdhaa2 REQ-07a23d85/tdhz REQ-1066d519 aae036 iso_t 全数·hq 面 wire
  // 65 cols 无 aae036=显示零暴露不进面集(翻案如实注)·可逆=删本臂+两池即回批3 态。
  const QY5_FACES = ["hac", "hc", "hdd", "tdhaa2", "tdhz"];
  const QY5_DATE_COLS = ["aae036"];
  // 单470 批5 P1: hb/hcc/hff 三面日期纯化(令 P1 CAND-only·逐面×逐列精确矩阵防越域刀
  // ——QY5 五面网格若显 aae136 不入本臂)·wire 实证=hb REQ-1c36fc32 aae036 iso_t×20+aae136
  // ×18/hcc REQ-273ac97f aae136×12+tb96_aae036×20+tb98_aae036×20/hff REQ-6f9ea6c4 aae036
  // ×20+bae036×12·show=savedShow(allCols) wire 动态在显=网格列集双证·report|yy 翻案不进
  // (yy 网格固定 7 列无 aae036)·非命中臂交回原收割器·可逆=删本臂+池即回批4 态。
  const QYB_DATE_COLS = { hb: ["aae036", "aae136"], hcc: ["aae136", "tb96_aae036", "tb98_aae036"], hff: ["aae036", "bae036"] };
  const fmtCol = (row, column, cellValue) =>
    column.className === "tdhaa" && QUERY_DATE_COLS.includes(column.property)
      ? (cellValue == null || cellValue === "" ? "" : String(cellValue).slice(0, 10))
      : column.className === "hm" && HM_DATE_COLS.includes(column.property)
        ? (cellValue == null || cellValue === "" ? "" : String(cellValue).slice(0, 10))
        : QY5_FACES.includes(column.className) && QY5_DATE_COLS.includes(column.property)
          ? (cellValue == null || cellValue === "" ? "" : String(cellValue).slice(0, 10))
          : (QYB_DATE_COLS[column.className] || []).includes(column.property)
            ? (cellValue == null || cellValue === "" ? "" : String(cellValue).slice(0, 10))
            : WB.fmtCell(column.property, cellValue);
  // 单475 批2(B 层恒形·普查件 9af87a7/f9 五裁照准): 可选时刻列={col}__ts 虚拟键=同 wire 值
  // 第二显示槽(用户裁定·桥 claimed 20261220-475)。TS_ADD=本页 CUT 面→__ts 键集(pretui_b2
  // _final.json: hb 双列/hc aae036+aae236/hcc 三列复合键/hdd·hm·tdhaa·tdhz 单列/hff 双列
  // /tdhaa2 双列; hc.aae136 全空·hm atc90au/e/i+bae036 date 型·hdd.aae236_1 wire 无列
  // =DROP 不入)·基列在才入池=wire 漂移防御; 默认隐藏勾选即显(savedShow 交集形·标签走
  // WB.zh 特化 field-zh.js:2061 零动); fmtDT=api.fmtDT 包装(批1 共享件 api.js:119)·
  // fmtCol 518/P1 臂零动·expCols 过滤虚键(allCols 直出会带虚键空值)·hac 无网格不适用。
  const TS_ADD = { hb: ["aae036__ts", "aae136__ts"], hc: ["aae036__ts", "aae236__ts"], hcc: ["aae136__ts", "tb96_aae036__ts", "tb98_aae036__ts"], hdd: ["aae036__ts"], hff: ["aae036__ts", "bae036__ts"], hm: ["aae036__ts"], tdhaa: ["aae036__ts"], tdhaa2: ["aae036__ts", "aae236__ts"], tdhz: ["aae036__ts"] };
  const fmtDT = (row, column, cellValue) => api.fmtDT(cellValue);

  const st = reactive({ tab: "hb", grids: {}, units: [], unitsBusy: false, unitsLoaded: null, blSel: [],
    // 单313 I010/I005 bo/bc 弹窗域状态: bod=tdbo 双击详情(jbdb_dialog_detail 整面只读)·jbx=jbxx 直改 AC01·
    // mod1=基本信息变更审核申请·htb=合同信息变更审核申请(106 字段 7 FieldSet 双轨)
    bod: { open: false, busy: false, row: {}, tb93: {}, note: "", fls3: false },
    jbx: { open: false, busy: false, form: {}, saved: "" },
    mod1: { open: false, busy: false, form: {}, atb913: "" },
    htb: { open: false, busy: false, form: {}, atb913: "", leader: false } });
  TABS.forEach(t => { st.grids[t.key] = { rows: [], allCols: [], show: [], busy: false, page: 1, total: 0, pageSize: 10, sel: null, selRows: [],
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
    const tag = api.seqTag(g); // 单452 M16 窄化: 序号令牌·busy 复位归新请求管
    api.iquery(t.q, q).then(r => {
      if (api.isStale(g, tag)) return; // 单452 硬序: stale 判置 then 体首行·慢响应丢弃不触回填
      g.rows = r.rows || [];
      g.total = r.totalCount || 0;
      // 字段可配置(用户口径'员工信息查询缺太多字段'): 行数据本就全字段(SELECT *), 只裁显示面
      if (g.rows.length) g.allCols = Object.keys(g.rows[0]);
      g.filterable = (r.cols && r.cols.length ? r.cols : g.allCols); // 元数据白名单(响应 cols)
      g.allCols = g.allCols.concat((TS_ADD[t.key] || []).filter(s => g.allCols.includes(s.slice(0, -4)))); // 单475 批2: 可选时刻列虚键入池(基列在才加·后置防污 filterable·默认不在 saved/def=隐藏)
      // 单397 双模式(案B 分模式记忆): 分键 wb.qcols.<k>/wb.qcols.legacy.<k> 互不覆盖;
      // 仿旧预设=WB.LAYOUT 冻结旧列序(供数硬门过对面)∩可用列, 未冻结面回落 defCols(TABS cols→前12)如实申报
      const lg397 = WB.layoutState.mode === "legacy";
      g.show = WB.layoutKit.savedShow(k, g.allCols, lg397, lg397 ? legacyCols(k, g) : defCols(t, g));
      if (!g.show.length && g.allCols.length) g.show = defCols(t, g);
      g.busy = false;
    }).catch(e => { if (api.isStale(g, tag)) return; ElMessage.error(e.message); g.busy = false; }); // 单452: stale 失败不弹错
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
  function expCols(k) { return st.grids[k].allCols.filter(c => !c.endsWith("__ts")); } // 单475 批2: __ts 虚键不导出(基列全值本就在导出列·零信息损失)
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
  // 字段配置: 勾选即存 localStorage(wb.qcols.<页签>; 单397 仿旧模式=wb.qcols.legacy.<页签> 分模式记忆), 下次进入保持
  function saveCols(k) { localStorage.setItem(WB.layoutKit.qkey(k, WB.layoutState.mode === "legacy"), JSON.stringify(st.grids[k].show)); }
  function pickAll(k) { const g = st.grids[k]; g.show = [...g.allCols]; saveCols(k); }
  function pickDef(k) { // 恢复默认=复位本模式预设(仿旧=冻结旧列序·未冻结面回落 defCols)
    const lg = WB.layoutState.mode === "legacy";
    const g = st.grids[k];
    g.show = lg ? legacyCols(k, g) : defCols(TABS.find(x => x.key === k), g); saveCols(k); }
  // 单397 仿旧模式列预设: WB.LAYOUT 冻结旧列序∩可用列; 未冻结面回落 TABS cols(303 族)→前 12
  function legacyCols(k, g) {
    const p = WB.layoutKit.preset(k, g.allCols);
    if (p) return p;
    const t = TABS.find(x => x.key === k);
    const c = (t.cols || []).filter(x => g.allCols.includes(x));
    return c.length ? c : g.allCols.slice(0, 12);
  }
  // 模式切换即时重算已载网格列(不重发查询·绕必录门/必选门); setup 内 hook(onUnmounted 注销)
  function relayout397() {
    for (const t of TABS) {
      const g = st.grids[t.key];
      if (g && g.allCols && g.allCols.length) {
        const lg = WB.layoutState.mode === "legacy";
        g.show = WB.layoutKit.savedShow(t.key, g.allCols, lg, lg ? legacyCols(t.key, g) : defCols(t, g));
      }
    }
  }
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
  // ── tdha 详细弹窗(单433 子波1·旧 btn_detail 活键 A55 族可见可用重建): doDetail(tdha_cont.js
  // :39-41 门 verbatim「请选择一条单位派遣协议信息！」)→REQ-tdha_dialog_detail-tb90Store-Q(store
  // v_dw_tb90Store_1 单支)by atb900→form_1 binding 自动渲染四 FieldSet(旧 tdha_dialog_detail.jsp
  // :25-:360 亲读: 基本信息16/协议信息12/社保信息8/终止解除信息5=41 域全 readonly·btn_close 关闭);
  // 码表列(aac/atb codelist 族)+tree 列(aab301 参保属地)显示原值=296 先例族; aab004 旧侧系
  // QuickSearch 只读件(meta readonly)→新侧 el-descriptions 只读=同承载)。
  const tdd = reactive({ open: false, busy: false, row: {} });
  const TDD_COLS = {
    基本信息: [["aab004", "单位名称"], ["aab003", "组织机构代码"], ["atb90w", "单位类型"], ["atb904", "协议类别"],
      ["aab007", "工商登记执照号码"], ["aab020", "经济类型"], ["aab022", "行业代码"], ["aab021", "隶属关系"],
      ["aae004", "单位联系人"], ["aae005", "联系电话"], ["aab013", "法定代表人"], ["aab014", "法定代表人身份证号"],
      ["aae007", "邮政编码"], ["aae015", "电子信箱"], ["aab998", "统一社会信用代码"], ["aae006", "地址"]],
    协议信息: [["atb903", "协议编号"], ["atb90y", "是否代发工资"], ["atb905", "协议签订日期"],
      ["atb908", "协议是否自动延续"], ["atb906", "协议开始日期"], ["atb907", "协议终止日期"],
      ["atb909", "协议存放位置"], ["atb90c", "是否个人社保单位承担"], ["atb90t", "协议类型"],
      ["atb90a", "单位服务费月标准（元/人）"], ["atb90b", "单位代收管理服务费月标准（元/人）"], ["aae013", "备注"]],
    社保信息: [["atb90d", "是否缴纳养老保险"], ["atb90e", "是否缴纳医疗保险"], ["atb90f", "是否缴纳失业保险"],
      ["atb90g", "是否缴纳工伤保险"], ["atb90h", "是否缴纳生育保险"], ["atb90i", "是否缴纳公积金"],
      ["atb90j", "是否参加商业意外险"], ["aab301", "参保属地"]],
    终止解除信息: [["atb90u", "终/中止解除日期"], ["atb90v", "终/中止解除原因"], ["bae019", "注销经办人"],
      ["bae020", "注销经办机构"], ["bae036", "注销日期"]],
  };
  async function tddOpen() {
    const g = st.grids.tdha;
    if (!g.sel || g.sel.atb900 == null) { ElMessage.error("请选择一条单位派遣协议信息！"); return; } // 旧 :39-41 verbatim
    tdd.open = true; tdd.row = g.sel; tdd.busy = true;
    try {
      const r = await api.iquery("REQ-tdha_dialog_detail-tb90Store-Q",
        { store: "v_dw_tb90Store_1", atb900: String(g.sel.atb900) });
      if ((r.rows || []).length) tdd.row = r.rows[0];
    } catch (e) { /* 保原行(azadDetOpen 同形) */ }
    tdd.busy = false;
  }
  function boV(row, c) { const v = row[c]; return v === undefined || v === null || v === "" ? "—" : String(v); }
  function onDbl(k, row) { if (k === "bo") boDetOpen(row); }
  function onGridSel(k, r) { // 主网格选行(原内联箭头改函数: df 页签挂明细带出钩·其余页签行为不变)
    st.grids[k].sel = r;
    if (k === "df") dfdOnMaster(r);
  }
  function onGridSelAll(k, rows) { // 单409w3: 勾选集暂存(模板 @selection-change 早已引用此名但函数未定义=409w2④ onUnitChange 同族死腿, bl/hm 有勾选列才触发)
    st.grids[k].selRows = rows || [];
  }
  function expChecked(k) { // hm 勾选导出(旧 tdhm_cont.js:468-487 doExport 逐字: 门「无可导出数据!」:472→勾选行导出; 49列tc90_exp.xls模板+码表转译不复刻=296 族收敛为当前面列 CSV)
    const rows = st.grids[k].selRows || [];
    if (!rows.length) { ElMessage.warning("无可导出数据!"); return; }
    const g = st.grids[k];
    api.csvDownload(rows, g.show.slice(), g.show.map(c => WB.layoutKit.showZh(k, c)), "员工基本信息导出.csv");
  }
  // ── hm 五查看键(单546 T5·旧 tdhm 五活键 C28/C31/C32/C34/C38 可见可用重建) ──
  // 旧键位: id_zz 终止记录查看(tdhm_cont.jsp:226 网格上区)+statebar ButtonGroup
  // layout="1,"(:305-317 单列纵排·历史合同信息:306/合同签订记录:307/结算单元信息:310/
  // 费用结算信息:314)。C33 jsid_xj 历史险金查询(:309)/C35 jsid_tc91 折子信息(:311)不搬:
  // tdhm_cont.js :41-47 七键 display="none" 静态隐藏×运行态 page_init :13 page_render()
  // 内 dojo parse instantiation 期 postCreate 异常(Cannot read properties of undefined
  // (reading 'getRowSet')·页归属 pageerror 全栈 probe546_tdhm_vis run1)=:14-:51 全体未
  // 执行(十六 connects+七隐藏行全未跑·id_aac004_1(:114) 已实例化/id_ny2_1(:218) 未建=
  // 解析中断于 :114-:218 间)→8091 运行态七键「可见死键」(inline display 全空+vis 7/7
  // 实拍)——第三类「静态隐藏意图×运行态页面级异常豁免」·非页签折叠活键亦非 C8/C9 自隐
  // 死支·处置按静态意图优先(自隐先例族)不搬·候裁申报在回执。其余五隐藏键(id_yj 应届生/
  // id_wt 委托/jsid_tc97 档案信息/jsid_tc9f 大学生就业协议/id_hk 户口信息)=边缘 11 键挂起
  // 段不动(勿自扩)。门文案「请选在一条数据进行查看!」十处 verbatim(tdhm_cont.js
  // :135/:155/:181/:201/:221/:241/:261/:422/:444/:463 repr 直证·半角!)·showMsg→ElMessage
  // 承载=query.js 既有形(hqDel 同款)。弹窗列=旧各 dialog jsp cell 序 verbatim·label=
  // 各 store ds.js metaData columns label 权威源(JSP 显式 label 覆盖处单注)·码表列显示
  // 原值=296 先例族。
  const HM_GATE = "请选在一条数据进行查看!";
  function hmSelWarn() { ElMessage.warning(HM_GATE); }
  const HM_ZZ_COLS = [ // tdhm_dialog_tc90zz.jsp fixed 2(:27-28)+header 7(:31-37)·TitlePane 合同终止记录
    { c: "aac002", l: "身份证" }, { c: "aac003", l: "姓名" },
    { c: "aab004_1", l: "单位名称" }, // JSP :31 显式 label=单位名称(覆盖 ds「单位名称(部门)」)
    { c: "atc90i", l: "终止时间", dt: 1 }, { c: "bae019", l: "终止解除经办人" },
    { c: "bae036", l: "终止解除经办日期", dt: 1 }, { c: "aae019", l: "审核经办人" },
    { c: "aae036", l: "审核经办时间", dt: 1 }, { c: "aae013", l: "备注" },
  ];
  const HM_HIS_COLS = [ // tdba_dialog_tc90List.jsp fixed 2(:27-28)+header 29(:31-59)·旧 title=合同历史查询
    { c: "aab004", l: "单位名称" }, { c: "aab004_1", l: "部门" },
    { c: "atc90x", l: "结算单元名称" }, { c: "aae013", l: "备注" }, { c: "aae00a", l: "职工号" },
    { c: "aac013", l: "招工性质" }, { c: "aae00p", l: "用工性质" }, { c: "atc90a", l: "合同类别" },
    { c: "atc909", l: "用工方式" }, { c: "atc90c", l: "合同开始日期", dt: 1 },
    { c: "atc90d", l: "合同终止日期", dt: 1 }, { c: "atc904", l: "参保时间" },
    { c: "atc905", l: "转正劳动报酬" }, { c: "atc907", l: "工时制度" }, { c: "atc908", l: "岗位" },
    { c: "atc90e", l: "员工登记日期", dt: 1 }, { c: "atb904", l: "协议类别" },
    { c: "atc90f", l: "合同签订类型" }, { c: "atc90g", l: "是否参保" },
    { c: "atc90h", l: "在职人员参保类型" }, { c: "aaa001", l: "社保个人编号" },
    { c: "aaa002", l: "养老编号" }, { c: "aaa003", l: "医保卡编号" }, { c: "aaa004", l: "公积金帐号" },
    { c: "aaa101", l: "参保属地" }, { c: "aaa301", l: "养老缴费基数" }, { c: "aaa302", l: "医保缴费基数" },
    { c: "aaa303", l: "公积金缴费基数" }, { c: "aaa304", l: "失业缴费基数" },
    { c: "aaa305", l: "工伤缴费基数" }, { c: "aaa306", l: "生育缴费基数" },
  ];
  const HM_QD_COLS = [ // tdhm_dialog_tc90_qdls.jsp fixed 2(:121-122)+header 6(:125-130·末列:130 无
    // renderType 空 cell=空列头 75px 照搬)·旧 title=合同签订记录查询·toolbar paging=1 export=1
    // atc90f/atc90a 旧 cell :28/:29 codelist=lemis_codelist_atc90f/atc90a(296 族显示原值)
    { c: "atc90f", l: "合同签订类型" }, { c: "atc90a", l: "合同类别" },
    { c: "atc90c", l: "合同开始日期", dt: 1 }, { c: "atc90d", l: "合同终止日期", dt: 1 },
    { c: "aae019", l: "经办人" }, { c: "aae020", l: "经办机构" },
    { c: "aae036", l: "经办日期", dt: 1 },
  ];
  const HM_TB_COLS = [ // tdhm_dialog_tb93.jsp form_1 23 域全 readonly(:38-:293 行序·label=JSP desc
    // 与 ds.js metaData label 逐对核同)·旧 title=结算单元信息详细·偶数行 &nbsp; 空行=布局间隔不搬
    { c: "aab004", l: "单位名称", span: 3 }, { c: "aab00a", l: "单位编号" },
    { c: "atb903", l: "协议编号" }, { c: "atb904", l: "协议类别" }, { c: "atb905", l: "协议签订日期", dt: 1 },
    { c: "atb906", l: "协议开始日期", dt: 1 }, { c: "atb907", l: "协议终止日期", dt: 1 }, { c: "aaa021", l: "参保所属地" },
    { c: "atb90d", l: "是否缴纳养老保险" }, { c: "atb90e", l: "是否缴纳医疗保险" }, { c: "atb90f", l: "是否缴纳失业保险" },
    { c: "atb90g", l: "是否缴纳工伤保险" }, { c: "atb90h", l: "是否缴纳生育保险" }, { c: "atb90i", l: "是否缴纳公积金" },
    { c: "atb90t", l: "协议类型" }, { c: "atb931", l: "结算单元名称", span: 3 },
    { c: "atb934", l: "是否提前开票" }, { c: "atb935", l: "开票类别" }, { c: "atb937", l: "电话" },
    { c: "atb90y", l: "是否代发工资" }, { c: "atb90aa", l: "代发情况" }, { c: "atb90ab", l: "工资发放日" },
    { c: "atb90c", l: "是否个人社保单位承担" }, { c: "atb90a", l: "单位服务费月标准（元/人）" },
    { c: "atb90b", l: "单位代收管理服务费月标准（元/人）" }, { c: "atb90ad", l: "结算方式" },
    { c: "atb90r", l: "协议状态" }, { c: "bbb002", l: "发放银行" },
  ];
  const HM_C93_COLS = [ // tdhm_dialog_tc93.jsp fixed 2(:66-67)+header 34(:70-:103·末列:103 无
    // renderType 空 cell=空列头 75px 照搬)·旧 title=费用结算信息详细·toolbar export=1(网格
    // 导出腿=挂账域勿自扩)·aab004/atb931 双列 ds label 同名「结算单元名称」=旧网格双列同名照搬
    // atc937 旧 cell :72 codelist=lemis_codelist_atc937(296 族显示原值)
    { c: "aac003", l: "姓名" }, { c: "aac002", l: "公民身份号码" },
    { c: "atc931", l: "工资所属年月" }, { c: "atc932", l: "社保所属年月" }, { c: "atc937", l: "工资发放次数" },
    { c: "aab004", l: "结算单元名称" }, { c: "atb931", l: "结算单元名称" }, { c: "aae013", l: "备注" },
    { c: "atc93x", l: "本次基本工资" }, { c: "atc93aa", l: "本次工资总额" }, { c: "atc93ab", l: "本次应税金额" },
    { c: "atc93d", l: "本次个人所得税" }, { c: "atc93c", l: "本次实发金额" }, { c: "atc93g", l: "是否结算" },
    { c: "atc933", l: "本次应发工资" }, { c: "atc938", l: "应发金额细项" }, { c: "atc934", l: "本次扣款" },
    { c: "atc939", l: "扣款金额细项" }, { c: "atc935", l: "本次补发" }, { c: "atc93a", l: "补发金额细项" },
    { c: "atc936", l: "本次免税" }, { c: "atc93b", l: "免税金额细项" }, { c: "atc93k", l: "本次年终奖" },
    { c: "atc93h", l: "年终奖金额细项" }, { c: "atc93l", l: "本次事假" }, { c: "atc93i", l: "事假金额细项" },
    { c: "atc93m", l: "本次经济补偿金" }, { c: "atc93j", l: "经济补偿金细项" }, { c: "atc93y", l: "本次病假" },
    { c: "atc93z", l: "病假金额细项" }, { c: "bba200", l: "当月单位险金合计" }, { c: "baa200", l: "当月个人险金合计" },
    { c: "bba300", l: "当月单位险金补结合计" }, { c: "baa300", l: "当月个人险金补结合计" },
    { c: "atb90a", l: "管理费" },
  ];
  // C28 终止记录查看: 旧 doZz(tdhm_cont.js:226-244) 单选门→aac002 等值→REQ-1d860953(旧 :57
  // setCondition "aac002 = 'X'")→弹「终止历史查询」(550/1200)·grid pageSize 10 分页
  const hmZz = reactive({ open: false, busy: false, rows: [], page: 1, pageSize: 10, total: 0, aac002: "" });
  async function hmZzLoad(p) {
    const g = hmZz; g.page = p || 1; g.busy = true;
    try {
      const r = await api.iquery("REQ-1d860953acdc4e3aa82d7b38b78d0cda",
        { store: "tc90_zzStore", aac002: g.aac002, page: String(g.page), pageSize: String(g.pageSize) });
      g.rows = r.rows || []; g.total = r.totalCount || 0;
    } catch (e) { ElMessage.error(e.message); } g.busy = false;
  }
  function hmZzOpen() {
    const g = st.grids.hm;
    if (!g.sel) { hmSelWarn(); return; } // 旧 doZz :241 单选门
    hmZz.aac002 = String(g.sel.aac002); hmZz.open = true; hmZzLoad(1);
  }
  // C31 历史合同信息: 旧 doHistory(:404-425) 单选门→aac001(旧 :87 裸值无引号 condition
  // "aac001="+aac001=数字直拼同效)→REQ-tdba_dialog_tc90List-tc90Store-query(旧 :89)·
  // setOrder "ikey asc"(旧 :88)=sort=ikey&order=asc 承载·弹「合同历史查询」(500/body*0.9)
  const hmHis = reactive({ open: false, busy: false, rows: [], page: 1, pageSize: 10, total: 0, aac001: "" });
  async function hmHisLoad(p) {
    const g = hmHis; g.page = p || 1; g.busy = true;
    try {
      const r = await api.iquery("REQ-tdba_dialog_tc90List-tc90Store-query",
        { store: "tc90_listStore", aac001: g.aac001, sort: "ikey", order: "asc",
          page: String(g.page), pageSize: String(g.pageSize) });
      g.rows = r.rows || []; g.total = r.totalCount || 0;
    } catch (e) { ElMessage.error(e.message); } g.busy = false;
  }
  function hmHisOpen() {
    const g = st.grids.hm;
    if (!g.sel) { hmSelWarn(); return; } // 旧 doHistory :422 单选门
    hmHis.aac001 = String(g.sel.aac001); hmHis.open = true; hmHisLoad(1);
  }
  // C32 合同签订记录: 旧 doHistory1(:426-447) 单选门→atc900(旧 :158 裸值)→REQ-8267e0d2
  // (旧 :160)·setOrder "atc900"(旧 :159 无方向=升序)=sort=atc900&order=asc 承载·弹「合同
  // 签订记录查询」(500/body*0.9)
  const hmQd = reactive({ open: false, busy: false, rows: [], page: 1, pageSize: 10, total: 0, atc900: "" });
  async function hmQdLoad(p) {
    const g = hmQd; g.page = p || 1; g.busy = true;
    try {
      const r = await api.iquery("REQ-8267e0d2b3954286b1881d6e2fb64b1a",
        { store: "tc90_qdlsStore", atc900: g.atc900, sort: "atc900", order: "asc",
          page: String(g.page), pageSize: String(g.pageSize) });
      g.rows = r.rows || []; g.total = r.totalCount || 0;
    } catch (e) { ElMessage.error(e.message); } g.busy = false;
  }
  function hmQdOpen() {
    const g = st.grids.hm;
    if (!g.sel) { hmSelWarn(); return; } // 旧 doHistory1 :444 单选门
    hmQd.atc900 = String(g.sel.atc900); hmQd.open = true; hmQdLoad(1);
  }
  // C34 结算单元信息: 旧 doViewTb93(:246-264) 单选门→atb930(旧 :323 裸值)→REQ-tdhm_dialog_tb93_Q
  // (旧 :324)→form.bind(getRow(store,0))(旧 :326 取首行绑表单)=pageSize 1 取 row0 同态·
  // 弹「结算单元信息详细」(550/1200)·预填选中行先行=azadDetOpen/tdd 同形承载
  const hmTb = reactive({ open: false, busy: false, row: {} });
  async function hmTbOpen() {
    const g = st.grids.hm;
    if (!g.sel) { hmSelWarn(); return; } // 旧 doViewTb93 :261 单选门
    hmTb.open = true; hmTb.row = g.sel; hmTb.busy = true;
    try {
      const r = await api.iquery("REQ-tdhm_dialog_tb93_Q",
        { store: "v_ab01_tb90_tb93Store", atb930: String(g.sel.atb930), pageSize: "1" });
      if ((r.rows || []).length) hmTb.row = r.rows[0];
    } catch (e) { /* 保原行(azadDetOpen 同形) */ }
    hmTb.busy = false;
  }
  // C38 费用结算信息: 旧 doViewTc93(:160-184) 门=getSelectedRowIndexs>0 多选(:161)→keys=
  // aac001 逗号拼接(:163-168)→弹「费用结算信息详细」(650/1200)进窗即查(旧 page_init :126
  // doQuery)·条件 " aac001 in (keys)"(旧 :140)=aac001__in 承载(上限 50=MAX_IN_VALUES 引擎
  // 护栏·旧无上限=承载差异申报)+atc931>=from/<=to(旧 :142/:146 getText 非空才拼)=__fx ge/le
  // 承载·tc93Store pageSize 50(旧 ds.js pageSize=50 同值)·月条件 aae002/aae003(旧 jsp :39/:45
  // label 工资所属年月从/止)=month picker YYYYMM 承载
  const hmC93 = reactive({ open: false, busy: false, rows: [], page: 1, pageSize: 50, total: 0, m1: "", m2: "", keys: "" });
  async function hmC93Load(p) {
    const g = hmC93; g.page = p || 1; g.busy = true;
    try {
      const q = { store: "tc93Store", aac001__in: g.keys, page: String(g.page), pageSize: String(g.pageSize) };
      const fx = [];
      if (g.m1) fx.push({ c: "atc931", o: "ge", v: g.m1 }); // 旧 :142 非空才拼同款
      if (g.m2) fx.push({ c: "atc931", o: "le", v: g.m2 }); // 旧 :146 同款
      if (fx.length) q.__fx = JSON.stringify(fx);
      const r = await api.iquery("REQ-tdhm_dialog_tc93_Q", q);
      g.rows = r.rows || []; g.total = r.totalCount || 0;
    } catch (e) { ElMessage.error(e.message); } g.busy = false;
  }
  function hmC93Reset() { hmC93.m1 = ""; hmC93.m2 = ""; hmC93Load(1); } // 旧 doReset(:130-135) 同末态
  function hmC93Open() {
    const g = st.grids.hm;
    const rs = g.selRows || [];
    if (!rs.length) { hmSelWarn(); return; } // 旧 doViewTc93 :161 门>0
    hmC93.keys = rs.map(r => String(r.aac001)).join(",");
    hmC93.m1 = ""; hmC93.m2 = ""; hmC93.open = true; hmC93Load(1); // 进窗即查=旧 :126 同款
  }
  async function hqDel() { // 71 tdhq 删除(批C 甲腿·旧 tdhq_cont.js:46-75 doDel 承载·铁律10 旧锚=实文亲读)
    const g = st.grids.hq;
    if (!g.sel) { ElMessage.warning("请先选择一条信息!"); return; } // 旧 :57 verbatim(单选门)
    try { await ElMessageBox.confirm("是否确定删除该项目？", "提示信息", { type: "warning" }); } catch (e) { return; } // 旧 :52 verbatim
    try {
      // 旧 :54-70 getProcedure PKG_人才派遣.PRC_删除结算单元[atb930](旧包体 :1920-1933: TC90 count 门
      // 「不允许删除，原因是该结算单元下存在人员信息」+DELETE TB93 物理删=铁律8 改造清单挂账
      // ·备份库运行时实测 code=1 活=铁律1 双证·INVALID body 内存版本)
      await api.proc("PKG_人才派遣.PRC_删除结算单元", { atb930: String(g.sel.atb930) });
      await ElMessageBox.alert("删除成功！", "提示信息"); // 旧 :65 alert verbatim·onComplete doQuery 同末态
      load("hq");
    } catch (e) { await ElMessageBox.alert(e.message, "提示信息"); } // 旧 err 支=alert errMsg 同形
  }
  function onSave(k, row) {
    const t = TABS.find(x => x.key === k);
    if (!t.save) return;
    api.interaction(t.save, { rows: [row] }).then(r => {
      ElMessage.success("已保存"); load(k);
    }).catch(e => ElMessage.error("保存失败: " + e.message));
  }

  function onMountedAll() { // 388 形变: naTj/nb.ym 支随拆页迁 matters
    loadQueryCodes(); // 单468 batch4: 异步行先渲染原值·注册表填后 reactive 自动翻(批1-3 同法)
    const q = new URLSearchParams(location.search);
    const sub = q.get("sub");
    if (sub && st.grids[sub]) st.tab = sub; // ?tab=query&sub=hm 深链接
    load(sub && st.grids[sub] ? sub : "hb"); // 深链接加载链接页签自身(否则空网格)
  }

  WB.pages.query = {
    template: `
    <div class="page">
        <el-tabs v-model="st.tab" @tab-change="k=>{ if(st.grids[k] && !st.grids[k].rows.length) load(k) }"> // 单388: naTj 支随拆页迁 matters+hac 守卫
        <el-tab-pane v-for="t in gridTabs" :key="t.key" :name="t.key" :label="t.label">
          <div class="kv">{{ t.note }}</div>
          <el-form inline size="small" style="margin:4px 0" @submit.prevent>
            <el-form-item v-for="fd in (t.fields || [])" :key="fd.col" :label="fd.label">
              <el-select v-if="fd.kind === 'unit'" v-model="st.grids[t.key].fv[fd.col]" clearable filterable
                         :loading="st.unitsBusy" placeholder="选择结算单元" style="width:240px">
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
            <wb-dsf-tip v-if="t.key === 'hq'" menu="统计查询(td/h)" :page="t.page" area="工具栏" btn="删除"
              note="批C 甲腿接线(旧 tdhq_cont.js:46-75 doDel=单选门「请先选择一条信息!」→confirm「是否确定删除该项目？」→PKG_人才派遣.PRC_删除结算单元[atb930]→err errMsg/「删除成功！」alert→doQuery): 新=/proc 网关过程移植同语义; 旧 doQuery 非 leader aaz011 死条件=299 勘正不随迁(上方 note)">
              <el-button size="small" type="danger" @click="hqDel()">删除</el-button>
            </wb-dsf-tip>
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
            <wb-dsf-tip v-if="t.key === 'tdha'" menu="统计查询(td/h)" :page="t.page" area="工具栏" btn="详细"
              note="旧 btn_detail→doDetail(tdha_cont.js:39-41): 未选门「请选择一条单位派遣协议信息！」verbatim→REQ-tdha_dialog_detail-tb90Store-Q by atb900→tdha_dialog_detail.jsp 四 FieldSet 41 域全只读(基本信息16/协议信息12/社保信息8/终止解除信息5·jsp :25-:360 亲读)+btn_close; A55 族可见可用重建(旧活键照搬)">
              <el-button size="small" type="warning" @click="tddOpen()">详细</el-button>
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
                <el-checkbox v-for="c in st.grids[t.key].allCols" :key="c" :value="c" :label="zh(c)">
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
            <wb-dsf-tip v-if="t.key === 'hm'" :menu="'人才派遣管理(查询与事项)'" :page="t.page" area="查询" btn="勾选导出"
              note="东软: 员工信息查询面[勾选导出]键(tdhm_cont.jsp:308 btn_exp label=勾选导出·tdhm_cont.js:468-487 doExport: 门「无可导出数据!」:472→勾选行 atc900 IN→module tc90_exp specialExport1 xls 文件名=员工基本信息导出)→新: 勾选行客户端 CSV 同名(49列tc90_exp模板+码表转译不复刻=296 有意差异族·xls→CSV 收敛)">
              <el-button size="small" type="success" style="margin-left:8px" @click="expChecked(t.key)">勾选导出</el-button>
            </wb-dsf-tip>
            <!-- 单546 T5: hm 五查看键(旧 tdhm 五活键 verbatim·C33/C35 不搬申报见 JS 段头注)·
                 键序=旧 statebar layout="1," 纵排序(tdhm_cont.jsp:305-317)·C28 id_zz 原
                 网格上区(:226)并入同排=承载形差异申报 -->
            <wb-dsf-tip v-if="t.key === 'hm'" :menu="'人才派遣管理(查询与事项)'" :page="t.page" area="查询" btn="终止记录查看"
              note="东软: 员工信息查询面[终止记录查看]键(tdhm_cont.jsp:226 id_zz label=终止记录查看·tdhm_cont.js:226-244 doZz: 单选门「请选在一条数据进行查看!」:241→dialogData{aac002}→tdhm_dialog_tc90zz.jsp 弹窗「终止历史查询」550/1200·REQ-1d860953 aac002 等值)→新: 同门同 REQ 同列集">
              <el-button size="small" style="margin-left:8px" @click="hmZzOpen">终止记录查看</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'hm'" :menu="'人才派遣管理(查询与事项)'" :page="t.page" area="查询" btn="历史合同信息"
              note="东软: 员工信息查询面[历史合同信息]键(tdhm_cont.jsp:306 jsid_history label=历史合同信息·tdhm_cont.js:404-425 doHistory: 单选门 :422→dialogData{aac001}→tdba_dialog_tc90List.jsp 弹窗「合同历史查询」500/width*0.9·REQ-tdba_dialog_tc90List-tc90Store-query setOrder ikey asc :88)→新: 同门同 REQ 同列集">
              <el-button size="small" style="margin-left:8px" @click="hmHisOpen">历史合同信息</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'hm'" :menu="'人才派遣管理(查询与事项)'" :page="t.page" area="查询" btn="合同签订记录"
              note="东软: 员工信息查询面[合同签订记录]键(tdhm_cont.jsp:307 jsid_history1 label=合同签订记录·tdhm_cont.js:426-447 doHistory1: 单选门 :444→dialogData{atc900}→tdhm_dialog_tc90_qdls.jsp 弹窗「合同签订记录查询」·REQ-8267e0d2 setOrder atc900 :159)→新: 同门同 REQ 同列集">
              <el-button size="small" style="margin-left:8px" @click="hmQdOpen">合同签订记录</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'hm'" :menu="'人才派遣管理(查询与事项)'" :page="t.page" area="查询" btn="结算单元信息"
              note="东软: 员工信息查询面[结算单元信息]键(tdhm_cont.jsp:310 jsid_tb93 label=结算单元信息·tdhm_cont.js:246-264 doViewTb93: 单选门 :261→dialogData{atb930}→tdhm_dialog_tb93.jsp 弹窗「结算单元信息详细」550/1200 form.bind(行0) :326·REQ-tdhm_dialog_tb93_Q)→新: 同门同 REQ 取行0 绑只读域·预填选中行先行(azadDetOpen 同形)">
              <el-button size="small" style="margin-left:8px" @click="hmTbOpen">结算单元信息</el-button>
            </wb-dsf-tip>
            <wb-dsf-tip v-if="t.key === 'hm'" :menu="'人才派遣管理(查询与事项)'" :page="t.page" area="查询" btn="费用结算信息"
              note="东软: 员工信息查询面[费用结算信息]键(tdhm_cont.jsp:314 jsid_tc93 label=费用结算信息·tdhm_cont.js:160-184 doViewTc93: 多选门>0 :161「请选在一条数据进行查看!」→keys=勾选行 aac001 逗号拼接 :163-168→tdhm_dialog_tc93.jsp 弹窗「费用结算信息详细」650/1200 进窗即查 page_init doQuery :126·条件 aac001 in(keys)+atc931 月窗 :140-146·REQ-tdhm_dialog_tc93_Q)→新: 勾选集同门·aac001__in(上限50=MAX_IN_VALUES 承载差异申报)+月窗 __fx ge/le 同形">
              <el-button size="small" style="margin-left:8px" @click="hmC93Open">费用结算信息</el-button>
            </wb-dsf-tip>
          </el-form>
          <el-table :data="st.grids[t.key].rows" size="small" border :height="tH(220)" style="margin-top:4px"
            highlight-current-row @current-change="r => onGridSel(t.key, r)"
            @row-dblclick="(row) => onDbl(t.key, row)"
            @selection-change="rows => onGridSelAll(t.key, rows)">
            <el-table-column v-if="t.key === 'bl' || t.key === 'hm'" type="selection" width="42"/>
            <!-- 单468 batch4: fmtCol=页内本地收割器(上方 QUERY_FMT_EXEMPT 豁免判注释)·
                 未登记/豁免原值直显。原三元「:formatter 绑 iwFmt」为死形删除(iwFmt 全文
                 无定义无 setup return=恒 undefined·iw 非 TABS 键=split388 残留·批2 emplq
                 同族先例)。formatter 前置 prop=scan401 扫描器 group(0) 形(493 恒行)。
                 :class-name=t.key=豁免载体+td class 面锚(probe 可按面作用域)。批1 注释课:
                 注勿入 el-table-column 内(有 slot 即走自定义渲染=全列空白险)·置列外
                 el-table 内(列遍历按组件名过滤)。 -->
            <el-table-column v-for="c in st.grids[t.key].show" :key="c" :formatter="c.endsWith('__ts') ? fmtDT : fmtCol" :class-name="t.key" :prop="c.endsWith('__ts') ? c.slice(0, -4) : c" min-width="110" show-overflow-tooltip>
              <template #header>
                <div style="line-height:1.15;padding:1px 0">
                  <div>{{ qcolZh(t.key, c) }}<span v-if="c === t.sort" style="color:#409eff;font-weight:700"> ↓</span></div>
                  <!-- 单397: 仿旧表头=旧列名 verbatim(qcolZh), 码副行仅新模式 -->
                  <div v-if="!legacyOn() && zh(c) !== c" style="font-size:11px;color:#909399;font-weight:400">{{ c }}</div>
                </div>
              </template>
            </el-table-column>
          </el-table>
          <wb-pager :page="st.grids[t.key].page" :page-size="st.grids[t.key].pageSize" :total="st.grids[t.key].total"
            :hint="t.sort ? '按' + zh(t.sort) + '倒序, 最新在前 — 用条件定位最快' : '主键升序同旧系统, 新提交行在尾页 — 用条件定位最快'"
            @change="(p, s) => load(t.key, p, s)"/>
          <!-- 单546 T5: hm 五弹窗(旧 tdhm 五 dialog jsp verbatim 形·列集见 JS 段 COLS 注)·
               C28/C31/C32 网格+wb-pager 分页(C34 表单域+C38 网格进窗即查)·关闭键=EP 承载形 -->
          <el-dialog v-if="t.key === 'hm'" v-model="hmZz.open" title="终止历史查询" width="1200px" append-to-body>
            <el-table :data="hmZz.rows" size="small" border max-height="380" v-loading="hmZz.busy">
              <el-table-column type="index" label="#" width="50"/>
              <el-table-column v-for="c in HM_ZZ_COLS" :key="c.c" :prop="c.c" :label="c.l"
                :formatter="c.dt ? fmtDT : undefined" min-width="110" show-overflow-tooltip/>
            </el-table>
            <wb-pager :page="hmZz.page" :page-size="hmZz.pageSize" :total="hmZz.total"
              @change="(p, s) => { hmZz.pageSize = s; hmZzLoad(p); }"/>
            <template #footer>
              <el-button size="small" @click="hmZz.open = false">关闭</el-button>
            </template>
          </el-dialog>
          <el-dialog v-if="t.key === 'hm'" v-model="hmHis.open" title="合同历史查询" width="1200px" append-to-body>
            <el-table :data="hmHis.rows" size="small" border max-height="380" v-loading="hmHis.busy">
              <el-table-column type="index" label="#" width="50"/>
              <el-table-column v-for="c in HM_HIS_COLS" :key="c.c" :prop="c.c" :label="c.l"
                :formatter="c.dt ? fmtDT : undefined" min-width="110" show-overflow-tooltip/>
            </el-table>
            <wb-pager :page="hmHis.page" :page-size="hmHis.pageSize" :total="hmHis.total"
              @change="(p, s) => { hmHis.pageSize = s; hmHisLoad(p); }"/>
            <template #footer>
              <el-button size="small" @click="hmHis.open = false">关闭</el-button>
            </template>
          </el-dialog>
          <el-dialog v-if="t.key === 'hm'" v-model="hmQd.open" title="合同签订记录查询" width="900px" append-to-body>
            <el-table :data="hmQd.rows" size="small" border max-height="380" v-loading="hmQd.busy">
              <el-table-column type="index" label="#" width="50"/>
              <el-table-column v-for="c in HM_QD_COLS" :key="c.c" :prop="c.c" :label="c.l"
                :formatter="c.dt ? fmtDT : undefined" min-width="110" show-overflow-tooltip/>
            </el-table>
            <wb-pager :page="hmQd.page" :page-size="hmQd.pageSize" :total="hmQd.total"
              @change="(p, s) => { hmQd.pageSize = s; hmQdLoad(p); }"/>
            <template #footer>
              <el-button size="small" @click="hmQd.open = false">关闭</el-button>
            </template>
          </el-dialog>
          <el-dialog v-if="t.key === 'hm'" v-model="hmTb.open" title="结算单元信息详细" width="900px" append-to-body>
            <el-descriptions v-loading="hmTb.busy" :column="3" border size="small">
              <el-descriptions-item v-for="c in HM_TB_COLS" :key="c.c" :label="c.l"
                :span="c.span || 1">{{ boV(hmTb.row, c.c) }}</el-descriptions-item>
            </el-descriptions>
            <template #footer>
              <el-button size="small" @click="hmTb.open = false">关闭</el-button>
            </template>
          </el-dialog>
          <el-dialog v-if="t.key === 'hm'" v-model="hmC93.open" title="费用结算信息详细" width="1400px" append-to-body>
            <!-- 旧 jsp :39/:45 月条件 label 工资所属年月 从/止(doQuery 非空才拼 :142/:146)·
                 进窗即查+查询/重置键=旧工具栏 同末态 -->
            <el-form inline size="small" @submit.prevent>
              <el-form-item label="工资所属年月从">
                <el-date-picker v-model="hmC93.m1" type="month" value-format="YYYYMM" placeholder="年月" style="width:120px"/>
              </el-form-item>
              <el-form-item label="止">
                <el-date-picker v-model="hmC93.m2" type="month" value-format="YYYYMM" placeholder="年月" style="width:120px"/>
              </el-form-item>
              <el-button size="small" type="primary" @click="hmC93Load(1)">查询</el-button>
              <el-button size="small" @click="hmC93Reset">重置</el-button>
            </el-form>
            <el-table :data="hmC93.rows" size="small" border max-height="380" v-loading="hmC93.busy">
              <el-table-column type="index" label="#" width="50"/>
              <el-table-column v-for="c in HM_C93_COLS" :key="c.c" :prop="c.c" :label="c.l"
                :formatter="c.dt ? fmtDT : undefined" min-width="110" show-overflow-tooltip/>
            </el-table>
            <wb-pager :page="hmC93.page" :page-size="hmC93.pageSize" :total="hmC93.total"
              @change="(p, s) => { hmC93.pageSize = s; hmC93Load(p); }"/>
            <template #footer>
              <el-button size="small" @click="hmC93.open = false">关闭</el-button>
            </template>
          </el-dialog>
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
              <el-form-item ><template #label><span title="atb99y">发票抬头名称</span></template><el-input v-model="lxFp.form.atb99y"/></el-form-item>
              <el-form-item ><template #label><span title="atb991">借发票/到账发票</span></template>
                <wb-dsf-tip menu="人才派遣管理(资金管理)" :page="t.page" area="发票信息新增弹窗" btn="借发票/到账发票"
                  note="旧 jsp :49 codelist lemis_codelist_atb991 readonly='true'(默认'2' 到账发票=resetForm :59 verbatim·不可改)">
                  <el-select v-model="lxFp.form.atb991" disabled style="width:220px">
                    <el-option v-for="o in lxOpts(lxFp.codes1)" :key="o.v" :value="o.v" :label="o.v+'-'+o.zh"/>
                  </el-select>
                </wb-dsf-tip>
              </el-form-item>
              <el-form-item ><template #label><span title="atb992">专票/普票</span></template>
                <el-select v-model="lxFp.form.atb992" style="width:220px">
                  <el-option v-for="o in lxOpts(lxFp.codes2)" :key="o.v" :value="o.v" :label="o.v+'-'+o.zh"/>
                </el-select>
              </el-form-item>
              <el-form-item ><template #label><span title="atb994">发票金额合计</span></template>
                <el-input v-model="lxFp.form.atb994" readonly/>
              </el-form-item>
              <el-form-item ><template #label><span title="atb993">发票项目·多选</span></template>
                <el-select v-model="lxFp.form.atb993m" multiple style="width:340px">
                  <el-option v-for="o in lxOpts(lxFp.codes3)" :key="o.v" :value="o.v" :label="o.v+'-'+o.zh"/>
                </el-select>
              </el-form-item>
              <el-form-item v-for="c in FP_DETAIL" :key="c" :label="FP_DETAIL_ZH[c] + '(' + c + ')'">
                <el-input v-model="lxFp.form[c]" style="width:220px"/>
              </el-form-item>
              <el-form-item ><template #label><span title="aae013">发票说明</span></template><el-input v-model="lxFp.form.aae013" type="textarea" :rows="2"/></el-form-item>
              <el-form-item ><template #label><span title="aae019">经办人</span></template><el-input v-model="lxFp.form.aae019" readonly/></el-form-item>
              <el-form-item ><template #label><span title="aae020">经办机构</span></template><el-input v-model="lxFp.form.aae020" readonly/></el-form-item>
              <el-form-item ><template #label><span title="aae036">经办日期</span></template><el-input v-model="lxFp.form.aae036" readonly/></el-form-item>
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
              <el-form-item v-for="c in DAB_FIELDS" :key="c"><template #label><span :title="c">{{ zh(c) }}</span></template>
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
          <!-- tdha 单位派遣协议详细弹窗(单433 子波1: 旧 tdha_dialog_detail 四 FieldSet 41 域只读
               承载形变=el-descriptions 三列分组·码表/tree 列显示原值=296 先例族) -->
          <el-dialog v-if="t.key === 'tdha'" v-model="tdd.open" title="单位派遣协议详细" width="1100px" top="4vh" destroy-on-close>
            <div v-loading="tdd.busy">
              <el-descriptions v-for="(fs, name) in TDD_COLS" :key="name" :title="name" :column="3" border
                size="small" style="margin-bottom:10px">
                <el-descriptions-item v-for="f in fs" :key="f[0]" :label="f[1]">
                  {{ tdd.row[f[0]] == null || tdd.row[f[0]] === "" ? "—" : tdd.row[f[0]] }}
                </el-descriptions-item>
              </el-descriptions>
            </div>
            <template #footer>
              <el-button size="small" @click="tdd.open = false">关闭</el-button>
            </template>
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
              <el-form-item ><template #label><span title="aaa801">模板名称</span></template>
                <el-input v-model="dfDlg.row.aaa801" maxlength="50" placeholder="模板名称"/>
              </el-form-item>
              <el-form-item ><template #label><span title="aaa802">是否默认模板</span></template>
                <el-select v-model="dfDlg.row.aaa802" style="width:120px" placeholder="0/1">
                  <el-option value="1" label="1"/><el-option value="0" label="0"/>
                </el-select>
              </el-form-item>
              <el-form-item ><template #label><span title="aae013">备注</span></template>
                <el-input v-model="dfDlg.row.aae013" type="textarea" :rows="2" maxlength="100"/>
              </el-form-item>
              <el-form-item ><template #label><span title="aae019">经办人</span></template><el-input :model-value="dfFmt(dfDlg.row.aae019)" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aae020">经办机构</span></template><el-input :model-value="dfFmt(dfDlg.row.aae020)" disabled/></el-form-item>
              <el-form-item ><template #label><span title="aae036">经办日期</span></template><el-input :model-value="dfFmt(dfDlg.row.aae036)" disabled/></el-form-item>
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
      <div class="kv">未接线名单(079+081, 152 更新·309 tdla 摘☠已接整页): td/h/ab 保险统计☠ + 财务域 8 页☠(tdla 工资发放〔309 已接整页·tdla.js·摘☠〕/tdlc 可发确认/tdld·tdls 到账/tdlt 垫付申请/tdlu 发票申请单位/tdlw 欠费核销/tdlz 垫付审核——卷45 BROKEN)+tdba 新增申请☠+tdna 提醒管理已接(333 批整面=na 页签·判死翻案见回执 159)+td/f 全段无 cont.jsp; tdhq 用途待考维持; 需后端 9 proc(增减确认/过月族)=死候选证据随 079 回执; tdil/tdim/tdiq/tdis/tdic/tdiu/tdhz 七页签原「无码/待考」甄别经 09册回源定谳在册可路由, 152 波已接线(上方七页签)</div>
      </el-tabs>
    </div>
    `,
    setup() {
      onMounted(onMountedAll);
      onUnmounted(WB.layoutKit.hook(relayout397)); // 单397 模式切换即时重算已载网格列
      return { st, TABS, gridTabs: TABS.filter(t => !t.form), zh: WB.zh, fmtCol, fmtDT, EXPORT_EMPTY, FY96_FIXED, FY96_HDR, OPS, advAdd, advClear, advCount, advDel, boV, buildQ, clearF, condExport, condImportFile, condPick, curYm, defCols, expChecked, expClient, expCols, expServer, fy96, fy96Load, fy96Open, hac, hacInitPage, hacQsClear, hacQsPick, hacQsSearch, hacReset, hacTj, hacValidate, hqDel, hmC93, hmC93Load, hmC93Open, hmC93Reset, hmHis, hmHisLoad, hmHisOpen, hmQd, hmQdLoad, hmQdOpen, hmTb, hmTbOpen, hmZz, hmZzLoad, hmZzOpen, HM_C93_COLS, HM_HIS_COLS, HM_QD_COLS, HM_TB_COLS, HM_ZZ_COLS, load, loadUnits, onDbl, onGridSel, onGridSelAll, onMountedAll, onSave, pickAll, pickDef, saveCols, tdd, TDD_COLS, tddOpen, api };
    },
  };
})();
