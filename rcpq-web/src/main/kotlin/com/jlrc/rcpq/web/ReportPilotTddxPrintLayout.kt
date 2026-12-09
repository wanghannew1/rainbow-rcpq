package com.jlrc.rcpq.web

/**
 * 291 批 M22 转译正本·10fdedb7(tddx_print·I030 P12 经济补偿金支付表打印确认单)报表定义转译数据。
 * 来源 = CCRCPQU33.UNIEAP_REPORT_DEFINE PKID=10fdedb7-7637-4884-9bfc-ae0dfaedd76b
 * (定义 XML dump 49,125B = work/ddcp291/10fdedb7_report_define.xml·布局模型
 * work/ddcp291/defs291_model.json·CMP 基准 = work/ddcp291/ora_10fdedb7.html 9996B
 * 单元 37182 区间 2020-12-03..2021-09-06·8091 重放实拍 probe_ora_291_run1.log)。
 * 调用面锚(tddx_cont.js, 读不受限): :27 doPrint connect 活态·:145-163 para=&atb930&aae036_b
 * &aae036_e(dateFormat 'yyyy-MM-dd'·td04Store_1 行 0)·window.open 直开(宿主形=新窗口);
 * :33 jsid_export 注释态=I030 P25 死键不复活。
 *
 * 与 bdeb761c/efe54027 的异构要素(逐条申报, 回执 292 对照表):
 * 1. 格属性=Property 子元素形(design30 命名空间·efe=<Text> 直挂形·bdeb=<Cell> 直挂形)——
 *    转译取值同法, 引擎零增量。
 * 2. 数据集两枚·名带表后缀(格表达式 verbatim 权威): ds1_tb93=select atb931 from TB93 where
 *    atb930=$atb930(带 2 单位名); ds1_TD04=TD04 按 aae036 区间(带 4 扩展带数据源)。
 *    定义 SQL 列 TO_CHAR(ATD041/ATD045/ATD046/ATD043) 裸 number → PG 原值列+引擎 normVal
 *    剥尾零同形(285 ds9 先例); TO_CHAR(ATC90B,'yyyy-mm-dd') 日期显式格式两端同形;
 *    SM='合同终止日期为'||TO_CHAR(ATC90I,'yyyy-mm-dd'): Oracle 串接 NULL=跳过('合同终止
 *    日期为')·PG NULL 传染 → coalesce(to_char(...),'') 同形声明。
 * 3. Concat('结算单元名称：',select(...)) 两参形(引擎 Concat 本批 N 参化·两参路径行为零变)。
 * 4. 扩展带=带 4(主格 c1=select('ds1_TD04','ATD040') Extend=1 在隐列 1, 从格 LeftMaster=A4)
 *    随 ds1_TD04 逐行展开; 空数据=整带不渲染(引擎 Extend 0 实例语义·efe 同族 expandEmpty=true)。
 * 5. 边框语义(290 验收裁定① 引擎恒行初编码): 显式 '0'=无框·68719476736(2^36)=有框·
 *    缺席=默认有框。本定义缺席面实证: Row2 c7/c8(B 缺席→有·产物 u_r04 底框)/Row3 c10 与
 *    Row4 c10(L 缺席→有·产物 u_r07 左框)/Row5 全带(T 缺席→有·产物 u_r08 顶框)/Row3 c2-c6
 *    (L/R/B 缺席→有)——九类 u_r01..u_r09 首现序与旧产物逐格吻合(CMP L2/L3 验证)。
 * 6. 列 2 定义无 Width 属性·旧产物 colgroup 实拍 60pt(ora_10fdedb7.html 首列承载行)照录;
 *    引擎缺省 45pt 近似面(bdeb 同族声明)不适用本支。
 * 7. ds1_TD04 旧 SQL 无 ORDER BY=物理任意序(旧产物序 郝建龙/吴宏波/吴畏·预检 P4 实拍);
 *    新译 ORDER BY atd040=确定性 UI 序, 声明分歧(efe ds2 同族)·CMP 行多重集全等。
 * 8. 空格→&nbsp;(spaceNbsp=true): 本批考据定谳旧引擎转义面(10f/xy 两产物 + bdeb 扣款格
 *    nbsp 实拍三证)·bdeb/efe 维持 false 保 285/289 基准字节(单 291 T3 零漂移门)。
 *
 * 转译规则(三支同法): FormatPattern 缺席=fmt null; FontStyle '1'=bold; HoriAlign
 * 1=center/2=right/0·缺席=left; VertAlign 1=center/缺席=top; FontSize 缺席=引擎默认 9pt。
 */
object ReportPilotTddxPrintLayout {

    /** 10 列(定义 Width 原值 pt·首列 Visible=false=! 恒隐·列 2=60pt 旧产物实拍照录·申报 6) */
    val COLS: List<ReportPilotLayout.ColDef> = listOf(
        ReportPilotLayout.ColDef(1, "10", "!"),
        ReportPilotLayout.ColDef(2, "60", null),
        ReportPilotLayout.ColDef(3, "70", null),
        ReportPilotLayout.ColDef(4, "100", null),
        ReportPilotLayout.ColDef(5, "80", null),
        ReportPilotLayout.ColDef(6, "80", null),
        ReportPilotLayout.ColDef(7, "100", null),
        ReportPilotLayout.ColDef(8, "100", null),
        ReportPilotLayout.ColDef(9, "130", null),
        ReportPilotLayout.ColDef(10, "10", null),
    )

    /** 6 行带 60 格(l/cs/rs/值·表达式/fmt/ha/va/fs/bold/边框 TLRB('1'=on·缺席=ON 推定)) */
    val BANDS: Map<Int, List<ReportPilotLayout.CellDef>> = mapOf(
        1 to listOf(
            // 行1: 标题带(c2 cs=8 跨列 2-9; c3-c9 被覆盖不渲染; 可见渲染=c2+c10)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "1101"),
            ReportPilotLayout.CellDef(2, 8, 1, "经济补偿金支付表", null, "1", "1", "11", "1", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "1100"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0000"),
        ),
        2 to listOf(
            // 行2: 单位名 Concat 扩展格(cs=5 跨 2-6) + 空格×2 + 单位：元 + 尾空格
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "1101"),
            ReportPilotLayout.CellDef(2, 5, 1,
                "=Concat('结算单元名称：',select( 'ds1_tb93', 'ATB931'))",
                null, null, "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "0001"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0001"),
            ReportPilotLayout.CellDef(9, 1, 1, "单位：元", null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0000"),
        ),
        3 to listOf(
            // 行3: 八列表头(fs=10·全四边框 u_r06·c10 左框 u_r07)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(2, 1, 1, "姓名", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(3, 1, 1, "合同首签时间", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, "本单位工作年限", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, "近12个月收入", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, "平均月收入", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(7, 1, 1, "上年度社平工资三倍", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(8, 1, 1, "实际支付补偿金金额", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(9, 1, 1, "备注", null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100"),
        ),
        4 to listOf(
            // 行4: 扩展带(主格 c1=select ds1_TD04·从格 get 8 列·全四边框 u_r06·c10 左框)
            ReportPilotLayout.CellDef(1, 1, 1, "=select( 'ds1_TD04', 'ATD040')",
                null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(2, 1, 1, "=get( 'ds1_TD04', 'AAC003')",
                null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(3, 1, 1, "=get( 'ds1_TD04', 'ATC90B')",
                null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, "=get( 'ds1_TD04', 'ATD044')",
                null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, "=get( 'ds1_TD04', 'ATD041')",
                null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, "=get( 'ds1_TD04', 'ATD045')",
                null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(7, 1, 1, "=get( 'ds1_TD04', 'ATD046')",
                null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(8, 1, 1, "=get( 'ds1_TD04', 'ATD043')",
                null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(9, 1, 1, "=get( 'ds1_TD04', 'SM')",
                null, "1", "1", "10", "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0100"),
        ),
        5 to listOf(
            // 行5: 空隔带(顶框缺省 u_r08·尾格 u_r02)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "1101"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0000"),
        ),
        6 to listOf(
            // 行6: 签注带(制表人：/复核人：/审批人：·全显式无框 u_r09)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "1101"),
            ReportPilotLayout.CellDef(2, 1, 1, "制表人：", null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, "复核人：", null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, "审批人：", null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0000"),
        ),
    )

    /** 行高(定义 Height pt; 行 2/5 定义无 Height=引擎缺省 15pt·旧产物实拍 15pt 同值) */
    val ROW_HEIGHTS: Map<Int, String> = mapOf(1 to "40", 3 to "20", 4 to "20", 6 to "20")
}
