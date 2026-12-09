package com.jlrc.rcpq.web

/**
 * 291 批 M22 转译正本·0d265e32(tddx_print2·I030 P15 终止劳动合同协议书打印)报表定义转译数据。
 * 来源 = CCRCPQU33.UNIEAP_REPORT_DEFINE PKID=0d265e32-7293-481c-83eb-a469fe9596cc
 * (定义 XML dump 74,352B = work/ddcp291/0d265e32_report_define.xml·布局模型
 * work/ddcp291/defs291_model.json·CMP 基准 = work/ddcp291/ora_0d265e32.html 9588B
 * atd040=41(吴畏·单元 37182)·8091 重放实拍 probe_ora_291_run1.log)。
 * 调用面锚(tddx_cont.js/tddx_dialog_query.js, 读不受限): tddx_cont.js:28 doPrint1 connect
 * 活态·:165-182 单选门「请选择一条信息！」+para=&atd040(window.open 直开);
 * tddx_dialog_query.js:19 doPrint1 connect 活态·:80-112 para=atd040。
 *
 * 与 bdeb761c/efe54027/10fdedb7 的异构要素(逐条申报, 回执 292 对照表):
 * 1. 格属性=Property 子元素形(design30·同 10fdedb7)。
 * 2. 单数据集 ds1=TD04 WHERE atd040=$atd040(单行·主键直查)。⭐定义 quirk verbatim: ds1 列
 *    alias `TO_CHAR(ATD043) ATD043，` 含全角逗号(旧 SQL 笔误·旧引擎容忍: 运行时 200 且
 *    产物值渲染实证 ora_0d265e32.html「补偿共计34102.37」)→ 新译干净别名 ATD043+normVal
 *    剥尾零同形=声明分歧(旧引擎列名匹配语义不可考·渲染面为权威)。TO_CHAR(ATD04A/ATD047)
 *    裸 number → PG 原值+normVal 同形(285 ds9 先例)。
 * 3. Concat N 参实文(Row4 c2 四参混 literal+get·Row5/6/8 两参)——引擎本批 N 参化。
 * 4. ⭐四扩展带=带 4/5/6/8(各带 c1=select('ds1','ATD040') Extend=1 隐列主格·ds1 单行→
 *    各渲染 1 实例); 从格 LeftMaster 链含从格挂从格(B6=Row6 c2 Concat 从格)与跨带引用
 *    (Row6 c3/c4 LeftMaster=B6)——同行/同实例上下文求值, 引擎 rowCtx 机制零特判覆盖(声明)。
 *    ds1 空(atd040 不存在)=四扩展带整带不渲染(引擎 Extend 0 实例语义·expandEmpty=true)。
 * 5. Indent=6 属性 → 旧产物 &nbsp;×6 前缀实拍(Row4/8/9/10)→ 引擎新 CellDef.indent 面。
 * 6. ⭐Row12 渲染面考据(回旧产物逐格重建·289 边框判例同法): 定义 L6 ColSpan=3 而旧产物
 *    a5-a7 为四单格(L5/L6/L7/L8 各 1 列·无 colspan)→ 转译 L6 cs=1 锚产物(设计面 cs3
 *    未生效=声明差异); L3/L4(L4 RightBorder 属性缺席)落入 c2(cs=3)覆盖不渲染——其显式
 *    VertAlign=1 与产物 va-top 类投影(u_r03)不符=设计面属性未生效旁证。产物四单格的
 *    定义 va 均缺席(引擎缺席=top 恒语义)→ 零特判吻合。
 * 7. 边框: 本定义全部渲染格四边属性显式(缺席面未触·10fdedb7 触); 被覆盖格(Row2 c3-c8
 *    T0/B0+L/R 缺席等)照定义+缺席=ON 编码(不渲染, 记录用)。
 * 8. ATC90I_DATE=TO_CHAR(ATC90I,'yyyy')||'年'||...: Oracle 空串接语义(atc90i NULL→'年月日')
 *    → PG coalesce 每段同形声明(本基准行 atc90i 非空, 面为声明忠实)。
 * 9. 空格→&nbsp;(293 起引擎恒行为·T2 源级定谳 HtmlExporter.escapePreserveSpace, 开关
 *    已退役): 标题「协    议   书」/「甲    方」
 *    /「乙    方」/「年   月  日」族空格串旧产物全 &nbsp; 实拍。
 * 10. 「甲方:」半角冒号 verbatim(定义实文·产物同)。
 *
 * 转译规则(三支同法): FontStyle '1'=bold; HoriAlign 1=center/2=right/0·缺席=left;
 * VertAlign 1=center/缺席=top; FontSize 缺席=9pt。
 */
object ReportPilotXieyiLayout {

    /** 8 列(定义 Width 原值 pt·首列 Visible=false 且定义无 Width=! 恒隐) */
    val COLS: List<ReportPilotLayout.ColDef> = listOf(
        ReportPilotLayout.ColDef(1, null, "!"),
        ReportPilotLayout.ColDef(2, "70", null),
        ReportPilotLayout.ColDef(3, "100", null),
        ReportPilotLayout.ColDef(4, "80", null),
        ReportPilotLayout.ColDef(5, "98", null),
        ReportPilotLayout.ColDef(6, "105", null),
        ReportPilotLayout.ColDef(7, "100", null),
        ReportPilotLayout.ColDef(8, "100", null),
    )

    /** 13 行带 104 格(l/cs/rs/值·表达式/fmt/ha/va/fs/bold/边框 TLRB('1'=on)·indent) */
    val BANDS: Map<Int, List<ReportPilotLayout.CellDef>> = mapOf(
        1 to listOf(
            // 行1: 标题带(cs=7 跨 2-8; 空格串 spaceNbsp→&nbsp; 实拍形)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 7, 1, "协    议   书", null, "1", "1", "22", "1", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "1110"),
        ),
        2 to listOf(
            // 行2: 甲方带(「甲方:」半角冒号 verbatim·HoriAlign=0→left)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 7, 1, "甲方:吉林省彩虹人才开发咨询服务有限公司",
                null, "0", "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "0110"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "0110"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "0110"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "0110"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "0110"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0110"),
        ),
        3 to listOf(
            // 行3: 乙方扩展带(主格 c1 隐列·乙方/姓名 cs2/身份证号码/号码 cs2/尾空格 u_r03)
            ReportPilotLayout.CellDef(1, 1, 1, "=select( 'ds1', 'ATD040')",
                null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "乙方：", null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(3, 2, 1, "=get( 'ds1', 'AAC003')",
                null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(5, 1, 1, "身份证号码：", null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(6, 2, 1, "=get( 'ds1', 'AAC002')",
                null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "1010"),
            // c8 尾格: 定义显式 FontSize=11(defs291_model.json row3 Left=8 props 实文)——
            // 首版漏抄致 9pt 假元组占据 u_r03 首现位, r11c5/r12c5-8/r13c5(真 11pt 左+顶)
            // 全被挤 u_r04·r12c2 挤 u_r05(CMP L2 三行 FAIL 定谳回填)。
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, "11", "0", "0000"),
        ),
        4 to listOf(
            // 行4: 正文扩展带 1(Concat 四参·Indent=6·cs=6 跨 2-7 + 尾格「与乙方终止劳动合」)
            ReportPilotLayout.CellDef(1, 1, 1, "=select( 'ds1', 'ATD040')",
                null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 6, 1,
                "=Concat('乙方以劳务派遣用工形式被派遣到',get( 'ds1', 'ATB931')," +
                "'工作，甲方于',get( 'ds1', 'ATC90I_DATE'))",
                null, null, "1", "11", "0", "0000", 6),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, "与乙方终止劳动合", null, null, "1", "11", "0", "0000"),
        ),
        5 to listOf(
            // 行5: 正文扩展带 2(cs4 计字面+三从格)
            ReportPilotLayout.CellDef(1, 1, 1, "=select( 'ds1', 'ATD040')",
                null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 4, 1, "同，结束劳动关系。根据中华人民共和国《劳动合同法》有关条款计",
                null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, "1", "11", "0", "0010"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, "1", "11", "0", "0110"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, "1", "11", "0", "0110"),
            ReportPilotLayout.CellDef(6, 1, 1, "算，给予一次性经济", null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, "=Concat('补偿共计',get( 'ds1', 'ATD043'))",
                null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, "元，一个月待通知", null, null, "1", "11", "0", "0000"),
        ),
        6 to listOf(
            // 行6: 正文扩展带 3(Concat 链·c4 cs=2·c6 cs=3; c2 自带 Extend=1 从格扩展声明)
            ReportPilotLayout.CellDef(1, 1, 1, "=select( 'ds1', 'ATD040')",
                null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "=Concat('金：',get( 'ds1', 'ATD04A'))",
                null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, "=Concat('元，共计：',get( 'ds1', 'ATD047'))",
                null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(4, 2, 1, "=Concat('（大写：',get( 'ds1', 'ATD04B'))",
                null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(6, 3, 1, "）。乙方应在收取上述经济补偿前，配合甲方办理完离职交",
                null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, "1", "11", "0", "1110"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, "1", "11", "0", "1110"),
        ),
        7 to listOf(
            // 行7: 接手续。(cs=7)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 7, 1, "接手续。", null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, "1", "11", "0", "0000"),
        ),
        8 to listOf(
            // 行8: 正文扩展带 4(Concat 长文+单位名·Indent=6·h=60)
            ReportPilotLayout.CellDef(1, 1, 1, "=select( 'ds1', 'ATD040')",
                null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 7, 1,
                "=Concat('甲、乙双方签定本协议后，全面终止劳动关系，甲方15个工作日内以银行转账" +
                "方式将全部经济补偿金等费用一次性支付给乙方。自本协议签订且乙方收到上述经济补偿金后，" +
                "甲、乙双方均确认双方之间以及双方与',get( 'ds1', 'ATB931'),'不存在任何争议及纠纷。')",
                null, null, "1", "11", "0", "0000", 6),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "0110"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "0110"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "0110"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "0110"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "0110"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0110"),
        ),
        9 to listOf(
            // 行9: 条款带 1(Indent=6)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 7, 1,
                "甲、乙双方确认已经全面阅读并准确理解、认可本协议全部条款，本协议的签署为双方真实意思表示。",
                null, null, "1", "11", "0", "0000", 6),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "0110"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "0110"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "0110"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "0110"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "0110"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0110"),
        ),
        10 to listOf(
            // 行10: 条款带 2(Indent=6)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 7, 1,
                "本协议自甲、乙双方签订之日起生效，且自本协议签定十五日内到所辖区的劳动人事争议仲裁委员会置换调解书。",
                null, null, "1", "11", "0", "0000", 6),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, "1", "11", "0", "0000"),
        ),
        11 to listOf(
            // 行11: 甲/乙方签署带(c5 无 va 空格=u_r03 面·两值格 cs=3)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 3, 1, "甲    方：吉林省彩虹人才开发咨询服务有限公司（章）",
                null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, "11", "0", "0000"),
            ReportPilotLayout.CellDef(6, 3, 1, "乙    方（签字并按手印）：",
                null, null, "1", "11", "0", "0000"),
        ),
        12 to listOf(
            // 行12: 法人签署带(c2 ha=1=u_r04 面; L6 设计面 cs=3·产物面单格=cs1 锚产物·申报 6;
            //        L3/L4 落 c2 覆盖不渲染·其显式 va=1 与产物 va-top 投影不符=设计面未生效旁证)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 3, 1, "法定代表人或主要负责人（签字或者盖章）",
                null, "1", "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, "1", "11", "0", "0010"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, "11", "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, "11", "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, "11", "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, "11", "0", "0000"),
        ),
        13 to listOf(
            // 行13: 签字日期带(空格串 verbatim·c5 无 va=u_r03 面)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "签字日期：", null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(3, 2, 1, "年        月       日", null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, "11", "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, "签字日期：", null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, "年       月", null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, "日", null, null, "1", "11", "0", "0000"),
        ),
    )

    /** 行高(定义 Height pt 全带在册) */
    val ROW_HEIGHTS: Map<Int, String> = mapOf(
        1 to "45", 2 to "25", 3 to "25", 4 to "15", 5 to "15", 6 to "15", 7 to "15",
        8 to "60", 9 to "25", 10 to "25", 11 to "40", 12 to "45", 13 to "25")
}
