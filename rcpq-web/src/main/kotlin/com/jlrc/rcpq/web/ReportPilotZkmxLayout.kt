package com.jlrc.rcpq.web

/**
 * 单541 social 八票读腿批·六转款汇总表 M22 转译正本(六件同族拼装·Zkmx=转款明细)。
 * 六件来源 = CCRCPQU33.UNIEAP_REPORT_DEFINE DEFINE BLOB XML dump
 * (work/ddcp541/report_define_<tail>.xml + 布局格属性表 layout_attrs_<tail>.log +
 * 40 datasets SQL 全抽 define_decode_census.log + PG 列型 pg541_coltype/coltype2.log)
 * ·CMP 基准 = 8091 旧引擎浏览器实拍产物 m22_4_yanglao.html 等(work/ddcp541/)。
 * 调用面锚(旧页 tdhy_cont.js·读不受限): 六 print 函数(:430/:921 区段系)三门/四门
 * verbatim+window.open /Report-ResultAction.do?reportId=<id>&aae002&aaa020&aaa030(&atj000)。
 * 转译规则同七支先例: 被标题/表头 span 覆盖格不编码(引擎覆盖格不渲染同形·Bjsm 先例 1);
 * Border 68719476736(位掩码枚举)=on→'1'/0=off→'0'; FontStyle '1'=bold; HoriAlign
 * 1=center/2=right/缺席=left; VertAlign 1=center/缺席=top; FormatPattern verbatim
 * (fmtNum 非数字串原样=ContentFormater 同形); 列宽缺省=引擎缺省 45pt(renderGrid 承载
 * ·293 先例); 行高缺席带=renderGrid 缺省 15pt。六件扩展带形=数据行带(ds1)+合计行带
 * (ds2 聚合单行)双扩展(renderGrid expandBands 双键·expandEmpty=true=0 行整带不渲染)。
 */

/** M22 转译正本·6a11ded6(#27 社保转款明细(tj0a·tab4 btn_tab4_print)) 报表定义转译数据(单541·dump work/ddcp541/report_define_6a11ded6.xml +
 *  布局格属性表 layout_attrs_6a11ded6.log·CMP 基准=8091 旧引擎产物 m22 系列 html)。 */
object ReportPilotZkmxShebLayout {

    val COLS: List<ReportPilotLayout.ColDef> = listOf(
        ReportPilotLayout.ColDef(1, "5", null),
        ReportPilotLayout.ColDef(2, null, null),
        ReportPilotLayout.ColDef(3, "120", null),
        ReportPilotLayout.ColDef(4, "45", null),
        ReportPilotLayout.ColDef(5, null, null),
        ReportPilotLayout.ColDef(6, null, null),
        ReportPilotLayout.ColDef(7, null, null),
        ReportPilotLayout.ColDef(8, "45", null),
        ReportPilotLayout.ColDef(9, null, null),
        ReportPilotLayout.ColDef(10, null, null),
        ReportPilotLayout.ColDef(11, null, null),
        ReportPilotLayout.ColDef(12, null, null),
        ReportPilotLayout.ColDef(13, null, null),
        ReportPilotLayout.ColDef(14, null, null),
        ReportPilotLayout.ColDef(15, null, null),
        ReportPilotLayout.ColDef(16, null, null)
    )

    val BANDS: Map<Int, List<ReportPilotLayout.CellDef>> = mapOf(
        1 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 13, 2, "=select( 'ds3', 'AAE002')", null, "1", "1", "20", "1", "0000"),
            ReportPilotLayout.CellDef(15, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(16, 1, 1, null, null, null, null, null, "0", "0000")),
        2 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(15, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(16, 1, 1, null, null, null, null, null, "0", "0000")),
        3 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "单位：", null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(3, 3, 1, "=select( 'ds4', 'AAA031')", null, "0", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(15, 1, 1, null, null, null, null, null, "0", "0001"),
            ReportPilotLayout.CellDef(16, 1, 1, "单位：元", null, "1", "1", null, "0", "0001")),
        4 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 1, 2, "序号", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(3, 1, 2, "所属单位", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(4, 4, 1, "已参保", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(8, 6, 1, "补收", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(14, 3, 1, "转款", null, "1", "1", null, "1", "1111")),
        5 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(4, 1, 1, "人数", null, "1", "1", null, "1", "1100"),
            ReportPilotLayout.CellDef(5, 1, 1, "养老小计", null, "1", "1", null, "1", "1000"),
            ReportPilotLayout.CellDef(6, 1, 1, "失业小计", null, "1", "1", null, "1", "1000"),
            ReportPilotLayout.CellDef(7, 1, 1, "合计", null, "1", "1", null, "1", "1000"),
            ReportPilotLayout.CellDef(8, 1, 1, "人数", null, "1", "1", null, "1", "1000"),
            ReportPilotLayout.CellDef(9, 1, 1, "养老小计", null, "1", "1", null, "1", "1000"),
            ReportPilotLayout.CellDef(10, 1, 1, "失业小计", null, "1", "1", null, "1", "1000"),
            ReportPilotLayout.CellDef(11, 1, 1, "养老滞纳金", null, "1", "1", null, "1", "1000"),
            ReportPilotLayout.CellDef(12, 1, 1, "失业滞纳金", null, "1", "1", null, "1", "1000"),
            ReportPilotLayout.CellDef(13, 1, 1, "合计", null, "1", "1", null, "1", "1000"),
            ReportPilotLayout.CellDef(14, 1, 1, "养老小计", null, "1", "1", null, "1", "1000"),
            ReportPilotLayout.CellDef(15, 1, 1, "失业小计", null, "1", "1", null, "1", "1000"),
            ReportPilotLayout.CellDef(16, 1, 1, "合计", null, "1", "1", null, "1", "1000")),
        6 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, "=select( 'ds1', 'ATB930')", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "=get( 'ds1', 'XH')", null, "1", "1", null, "0", "1001"),
            ReportPilotLayout.CellDef(3, 1, 1, "=get( 'ds1', 'ATB931')", null, "1", "1", null, "0", "1001"),
            ReportPilotLayout.CellDef(4, 1, 1, "=get( 'ds1', 'ATJ0A2')", "0", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, "=get( 'ds1', 'ATJ0A3')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, "=get( 'ds1', 'ATJ0A4')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, "=get( 'ds1', 'ATJ0A7')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, "=get( 'ds1', 'ATJ0A2_B')", "0", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, "=get( 'ds1', 'ATJ0A3_B')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, "=get( 'ds1', 'ATJ0A4_B')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 1, 1, "=get( 'ds1', 'ATJ0A5')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(12, 1, 1, "=get( 'ds1', 'ATJ0A6')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, "=get( 'ds1', 'ATJ0A7_B')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, "=get( 'ds1', 'ATJ0A3_Z')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(15, 1, 1, "=get( 'ds1', 'ATJ0A4_Z')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(16, 1, 1, "=get( 'ds1', 'ATJ0A7_Z')", "0.00", "1", "1", null, "0", "0000")),
        7 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 2, 1, "合计", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, "=select( 'ds2', 'ATJ0A2')", "0", "1", "1", null, "0", "0101"),
            ReportPilotLayout.CellDef(5, 1, 1, "=select( 'ds2', 'ATJ0A3')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(6, 1, 1, "=select( 'ds2', 'ATJ0A4')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(7, 1, 1, "=select( 'ds2', 'ATJ0A7')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(8, 1, 1, "=select( 'ds2', 'ATJ0A2_B')", "0", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(9, 1, 1, "=select( 'ds2', 'ATJ0A3_B')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(10, 1, 1, "=select( 'ds2', 'ATJ0A4_B')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(11, 1, 1, "=select( 'ds2', 'ATJ0A5')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(12, 1, 1, "=select( 'ds2', 'ATJ0A6')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(13, 1, 1, "=select( 'ds2', 'ATJ0A7_B')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(14, 1, 1, "=select( 'ds2', 'ATJ0A3_Z')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(15, 1, 1, "=select( 'ds2', 'ATJ0A4_Z')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(16, 1, 1, "=select( 'ds2', 'ATJ0A7_Z')", "0.00", "1", "1", null, "0", "0001")),
        8 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 13, 1, "领导审批：                                部长、分管领导审批：                                财务审核：                                业务审核：", null, "0", "1", "8", "0", "1000"),
            ReportPilotLayout.CellDef(15, 2, 1, "='制表人：'+select( 'ds3', 'AAE019')", null, null, "1", "8", "0", "1000")),
        9 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "备 注", null, "0", "1", "8", "0", "0000"),
            ReportPilotLayout.CellDef(3, 3, 1, null, null, null, "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(15, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(16, 1, 1, null, null, null, null, null, "0", "0000")))

    val ROW_HEIGHTS: Map<Int, String> = mapOf(
        3 to "18", 4 to "20", 5 to "23", 6 to "20", 7 to "20", 8 to "100", 9 to "20")
}

/** M22 转译正本·64fbe1a4(#28 省医保转款明细(tj0b·tab5 btn_tab5_print)) 报表定义转译数据(单541·dump work/ddcp541/report_define_64fbe1a4.xml +
 *  布局格属性表 layout_attrs_64fbe1a4.log·CMP 基准=8091 旧引擎产物 m22 系列 html)。 */
object ReportPilotZkmxShengyibLayout {

    val COLS: List<ReportPilotLayout.ColDef> = listOf(
        ReportPilotLayout.ColDef(1, "5", null),
        ReportPilotLayout.ColDef(2, "45", null),
        ReportPilotLayout.ColDef(3, "200", null),
        ReportPilotLayout.ColDef(4, "30", null),
        ReportPilotLayout.ColDef(5, "50", null),
        ReportPilotLayout.ColDef(6, "50", null),
        ReportPilotLayout.ColDef(7, "50", null),
        ReportPilotLayout.ColDef(8, "40", null),
        ReportPilotLayout.ColDef(9, "50", null),
        ReportPilotLayout.ColDef(10, "30", null),
        ReportPilotLayout.ColDef(11, "50", null),
        ReportPilotLayout.ColDef(12, "50", null),
        ReportPilotLayout.ColDef(13, null, null),
        ReportPilotLayout.ColDef(14, "40", null),
        ReportPilotLayout.ColDef(15, "40", null),
        ReportPilotLayout.ColDef(16, "50", null),
        ReportPilotLayout.ColDef(17, "80", null)
    )

    val BANDS: Map<Int, List<ReportPilotLayout.CellDef>> = mapOf(
        1 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 16, 2, "=select( 'ds3', 'AAE002')", null, "1", "1", "12", "1", "0000")),
        2 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000")),
        3 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "单位：", null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(3, 3, 1, "=select( 'ds4', 'AAA031')", null, "0", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0001"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "0001"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, null, null, null, "0", "0001"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "0001"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "0001"),
            ReportPilotLayout.CellDef(15, 1, 1, null, null, null, null, null, "0", "0001"),
            ReportPilotLayout.CellDef(16, 2, 1, "单位：元", null, "2", "1", null, "0", "0001")),
        4 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 1, 2, "序号", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(3, 1, 2, "所属单位", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(4, 6, 1, "已参保", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(10, 7, 1, "当月补缴", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(17, 1, 2, "缴费总计", null, "1", "1", null, "1", "1110")),
        5 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(4, 1, 1, "人数", null, "1", "1", null, "1", "1100"),
            ReportPilotLayout.CellDef(5, 1, 1, "个人部分2%", null, "1", "1", null, "1", "1000"),
            ReportPilotLayout.CellDef(6, 1, 1, "单位部分7%", null, "1", "1", null, "1", "1000"),
            ReportPilotLayout.CellDef(7, 1, 1, "公务员补助3.5%", null, "1", "1", null, "1", "1000"),
            ReportPilotLayout.CellDef(8, 1, 1, "大病险", null, "1", "1", null, "1", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, "缴费合计", null, "1", "1", null, "1", "1010"),
            ReportPilotLayout.CellDef(10, 1, 1, "人数", null, "1", "1", null, "1", "1110"),
            ReportPilotLayout.CellDef(11, 1, 1, "个人部分2%", null, "1", "1", null, "1", "1110"),
            ReportPilotLayout.CellDef(12, 1, 1, "单位部分7%", null, "1", "1", null, "1", "1110"),
            ReportPilotLayout.CellDef(13, 1, 1, "公务员补助3.5%", null, "1", "1", null, "1", "1110"),
            ReportPilotLayout.CellDef(14, 1, 1, "大病险", null, "1", "1", null, "1", "1110"),
            ReportPilotLayout.CellDef(15, 1, 1, "滞纳金", null, "1", "1", null, "1", "1110"),
            ReportPilotLayout.CellDef(16, 1, 1, "缴费合计", null, "1", "1", null, "1", "1110")),
        6 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, "=select( 'ds1', 'ATB930')", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "=get( 'ds1', 'XH')", null, "1", "1", null, "0", "1001"),
            ReportPilotLayout.CellDef(3, 1, 1, "=get( 'ds1', 'ATB931')", null, "1", "1", null, "0", "1001"),
            ReportPilotLayout.CellDef(4, 1, 1, "=get( 'ds1', 'ATJ0B2')", "0", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, "=get( 'ds1', 'BAA002')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, "=get( 'ds1', 'BBA002')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, "=get( 'ds1', 'ATB90T')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, "=get( 'ds1', 'DAA001')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, "=get( 'ds1', 'ATJ0B5')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, "=get( 'ds1', 'ATJ0B2_B')", "0", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 1, 1, "=get( 'ds1', 'BAA002_B')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(12, 1, 1, "=get( 'ds1', 'BBA002_B')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, "=get( 'ds1', 'ATB90T_B')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, "=get( 'ds1', 'DAA001_B')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(15, 1, 1, "=get( 'ds1', 'ATJ0B6_B')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(16, 1, 1, "=get( 'ds1', 'ATJ0B5_B')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(17, 1, 1, "=get( 'ds1', 'ATJ0B5_Z')", "0.00", "1", "1", null, "0", "1000")),
        7 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 2, 1, "合计", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, "=select( 'ds2', 'ATJ0B2')", "0", "1", "1", null, "0", "0101"),
            ReportPilotLayout.CellDef(5, 1, 1, "=select( 'ds2', 'BAA002')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(6, 1, 1, "=select( 'ds2', 'BBA002')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(7, 1, 1, "=select( 'ds2', 'ATB90T')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(8, 1, 1, "=select( 'ds2', 'DAA001')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(9, 1, 1, "=select( 'ds2', 'ATJ0B5')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(10, 1, 1, "=select( 'ds2', 'ATJ0B2_B')", "0", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(11, 1, 1, "=select( 'ds2', 'BAA002_B')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(12, 1, 1, "=select( 'ds2', 'BBA002_B')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(13, 1, 1, "=select( 'ds2', 'ATB90T_B')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(14, 1, 1, "=select( 'ds2', 'DAA001_B')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(15, 1, 1, "=select( 'ds2', 'ATJ0B6_B')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(16, 1, 1, "=select( 'ds2', 'ATJ0B5_B')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(17, 1, 1, "=select( 'ds2', 'ATJ0B5_Z')", "0.00", "1", "1", null, "0", "0001")),
        8 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 8, 1, "领导审批：                  部长、分管领导审批：                 财务审核：                    业务审核：", null, null, "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(15, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(16, 1, 1, null, null, "2", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(17, 1, 1, "='制表人：'+select( 'ds3', 'AAE019')", null, "1", "1", null, "0", "1000")),
        9 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(13, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(14, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(15, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(16, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(17, 1, 1, null, null, null, null, null, "0", "0000")))

    val ROW_HEIGHTS: Map<Int, String> = mapOf(
        3 to "18", 4 to "20", 5 to "40", 6 to "20", 7 to "20", 8 to "100")
}

/** M22 转译正本·a96e2fdd(#29 市医保转款明细(tj0c·tab6 btn_tab6_print)) 报表定义转译数据(单541·dump work/ddcp541/report_define_a96e2fdd.xml +
 *  布局格属性表 layout_attrs_a96e2fdd.log·CMP 基准=8091 旧引擎产物 m22 系列 html)。 */
object ReportPilotZkmxShiyibLayout {

    val COLS: List<ReportPilotLayout.ColDef> = listOf(
        ReportPilotLayout.ColDef(1, "40", null),
        ReportPilotLayout.ColDef(2, null, null),
        ReportPilotLayout.ColDef(3, "240", null),
        ReportPilotLayout.ColDef(4, "60", null),
        ReportPilotLayout.ColDef(5, "60", null),
        ReportPilotLayout.ColDef(6, "60", null),
        ReportPilotLayout.ColDef(7, "60", null),
        ReportPilotLayout.ColDef(8, "60", null),
        ReportPilotLayout.ColDef(9, "60", null)
    )

    val BANDS: Map<Int, List<ReportPilotLayout.CellDef>> = mapOf(
        1 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 8, 2, "=select( 'ds3', 'AAE002_1')", null, "1", "1", "12", "1", "0000")),
        2 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000")),
        3 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "单位：", null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(3, 3, 1, "=select( 'ds4', 'AAA031')", null, "0", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(9, 1, 1, "单位：元", null, "1", "1", null, "0", "0001")),
        4 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 1, 2, "序号", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(3, 1, 2, "所属单位", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(4, 6, 1, "已参保", null, "1", "1", null, "1", "1111")),
        5 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(4, 1, 1, "参保人数", null, "1", "1", null, "1", "1100"),
            ReportPilotLayout.CellDef(5, 1, 1, "单位7.7%", null, "1", "1", null, "1", "1000"),
            ReportPilotLayout.CellDef(6, 1, 1, "个人2%", null, "1", "1", null, "1", "1000"),
            ReportPilotLayout.CellDef(7, 1, 1, "工伤0.1%", null, "1", "1", null, "1", "1000"),
            ReportPilotLayout.CellDef(8, 1, 1, "大病险", null, "1", "1", null, "1", "1000"),
            ReportPilotLayout.CellDef(9, 1, 1, "缴费合计", null, "1", "1", null, "1", "1000")),
        6 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, "=select( 'ds1', 'ATB930')", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "=get( 'ds1', 'XH')", null, "1", "1", null, "0", "1001"),
            ReportPilotLayout.CellDef(3, 1, 1, "=get( 'ds1', 'ATB931')", null, "1", "1", null, "0", "1001"),
            ReportPilotLayout.CellDef(4, 1, 1, "=get( 'ds1', 'ATJ0C2')", "0", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, "=get( 'ds1', 'BBA002')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, "=get( 'ds1', 'BAA002')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, "=get( 'ds1', 'BBA004')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, "=get( 'ds1', 'DAA001')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, "=get( 'ds1', 'ATJ0C5')", "0.00", "1", "1", null, "0", "0000")),
        7 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 2, 1, "合计", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, "=select( 'ds2', 'ATJ0C2')", "0", "1", "1", null, "0", "0101"),
            ReportPilotLayout.CellDef(5, 1, 1, "=select( 'ds2', 'BBA002')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(6, 1, 1, "=select( 'ds2', 'BAA002')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(7, 1, 1, "=select( 'ds2', 'BBA004')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(8, 1, 1, "=select( 'ds2', 'DAA001')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(9, 1, 1, "=select( 'ds2', 'ATJ0C5')", "0.00", "1", "1", null, "0", "0001")),
        8 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 5, 1, "总经理：              部长、分管副总审批：               财务审核：              业务复核：", null, "0", "0", null, "0", "1000"),
            ReportPilotLayout.CellDef(7, 3, 1, "='制表人：'+select( 'ds3', 'AAE019')+'  备注：105185'+select( 'ds3', 'AAE002')", null, "0", "0", null, "0", "1000")))

    val ROW_HEIGHTS: Map<Int, String> = mapOf(
        3 to "18", 4 to "20", 5 to "23", 6 to "20", 7 to "20", 8 to "100")
}

/** M22 转译正本·da5702c7(#30 省公积金转款明细(tj0d·tab7 btn_tab7_print)) 报表定义转译数据(单541·dump work/ddcp541/report_define_da5702c7.xml +
 *  布局格属性表 layout_attrs_da5702c7.log·CMP 基准=8091 旧引擎产物 m22 系列 html)。 */
object ReportPilotZkmxSgjjLayout {

    val COLS: List<ReportPilotLayout.ColDef> = listOf(
        ReportPilotLayout.ColDef(1, "5", null),
        ReportPilotLayout.ColDef(2, "45", null),
        ReportPilotLayout.ColDef(3, "200", null),
        ReportPilotLayout.ColDef(4, "40", null),
        ReportPilotLayout.ColDef(5, "60", null),
        ReportPilotLayout.ColDef(6, "60", null),
        ReportPilotLayout.ColDef(7, "30", null),
        ReportPilotLayout.ColDef(8, "30", null)
    )

    val BANDS: Map<Int, List<ReportPilotLayout.CellDef>> = mapOf(
        1 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 6, 2, "=select( 'ds3', 'AAE002')", null, "1", "1", "12", "1", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0000")),
        2 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0000")),
        3 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "单位：", null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(3, 3, 1, "=select( 'ds4', 'AAA031')", null, "0", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(7, 2, 1, "单位：元", null, "2", "1", null, "0", "0001")),
        4 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 1, 1, "序号", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(3, 1, 1, "所属单位", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, "人数", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, "单位缴存", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, "个人缴存", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(7, 2, 1, "月缴存", null, "1", "1", null, "1", "1111")),
        5 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, "=select( 'ds1', 'ATB930')", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "=get( 'ds1', 'XH')", null, "1", "1", null, "0", "1001"),
            ReportPilotLayout.CellDef(3, 1, 1, "=get( 'ds1', 'ATB931')", null, "0", "1", null, "0", "1001"),
            ReportPilotLayout.CellDef(4, 1, 1, "=get( 'ds1', 'ATJ0D2')", "0", "1", "1", null, "0", "1010"),
            ReportPilotLayout.CellDef(5, 1, 1, "=get( 'ds1', 'CAA001')", "0.00", "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, "=get( 'ds1', 'CAA002')", "0.00", "1", "1", null, "0", "1110"),
            ReportPilotLayout.CellDef(7, 2, 1, "=get( 'ds1', 'ATJ0D5')", "0.00", "1", "1", null, "0", "1111")),
        6 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 2, 1, "合计", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, "=select( 'ds2', 'ATJ0D2')", "0", "1", "1", null, "0", "0111"),
            ReportPilotLayout.CellDef(5, 1, 1, "=select( 'ds2', 'CAA001')", "0.00", "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, "=select( 'ds2', 'CAA002')", "0.00", "1", "1", null, "0", "0111"),
            ReportPilotLayout.CellDef(7, 2, 1, "=select( 'ds2', 'ATJ0D5')", "0.00", "1", "1", null, "0", "1111")),
        7 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 5, 1, "领导审批：              部长、分管领导审批：             财务审核：          业务审核：          ", null, "0", "1", "8", "0", "1000"),
            ReportPilotLayout.CellDef(7, 2, 1, "='制表人：'+select( 'ds3', 'AAE019')", null, "0", "1", "8", "0", "1000")),
        8 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "转账名称：", null, "0", "1", "8", "0", "0000"),
            ReportPilotLayout.CellDef(3, 2, 1, "长春省直住房公积金管理分中心", null, "0", "1", "8", "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", null, "0", "0000")),
        9 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "账号：", null, "0", "1", "8", "0", "0000"),
            ReportPilotLayout.CellDef(3, 2, 1, "2200 1480 4000 5252 6269", null, "0", "1", "8", "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", null, "0", "0000")),
        10 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "开户银行：", null, "0", "1", "8", "0", "0000"),
            ReportPilotLayout.CellDef(3, 2, 1, "建行大经路支行", null, "0", "1", "8", "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", null, "0", "0000")),
        11 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "单位编码：", null, "0", "1", "8", "0", "0000"),
            ReportPilotLayout.CellDef(3, 2, 1, "526", null, null, "1", "8", "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", null, "0", "0000")),
        12 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "转账金额：", null, null, "1", "8", "0", "0000"),
            ReportPilotLayout.CellDef(3, 2, 1, "=select( 'ds8', 'SUM(ATJ0D5)')+'元'", "0.00", null, "1", "8", "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0000")))

    val ROW_HEIGHTS: Map<Int, String> = mapOf(
        3 to "18", 4 to "20", 5 to "20", 6 to "20", 7 to "100")
}

/** M22 转译正本·712a72fd(#31 市公积金转款明细(tj0e·tab8 btn_tab8_print)) 报表定义转译数据(单541·dump work/ddcp541/report_define_712a72fd.xml +
 *  布局格属性表 layout_attrs_712a72fd.log·CMP 基准=8091 旧引擎产物 m22 系列 html)。 */
object ReportPilotZkmxXgjjLayout {

    val COLS: List<ReportPilotLayout.ColDef> = listOf(
        ReportPilotLayout.ColDef(1, "5", null),
        ReportPilotLayout.ColDef(2, "45", null),
        ReportPilotLayout.ColDef(3, "200", null),
        ReportPilotLayout.ColDef(4, "40", null),
        ReportPilotLayout.ColDef(5, null, null),
        ReportPilotLayout.ColDef(6, "60", null),
        ReportPilotLayout.ColDef(7, "30", null),
        ReportPilotLayout.ColDef(8, "30", null)
    )

    val BANDS: Map<Int, List<ReportPilotLayout.CellDef>> = mapOf(
        1 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 6, 2, "=select( 'ds3', 'AAE002')", null, "1", "1", "12", "1", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0000")),
        2 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0000")),
        3 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "单位：", null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(3, 2, 1, "=select( 'ds4', 'AAA031')", null, "0", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "0001"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(7, 2, 1, "单位：元", null, "1", "1", null, "0", "0001")),
        4 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 1, 1, "序号", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(3, 1, 1, "所属单位", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, "人数", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, "单位缴存", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, "个人缴存", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(7, 2, 1, "月缴存", null, "1", "1", null, "1", "1111")),
        5 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, "=select( 'ds1', 'ATB930')", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "=get( 'ds1', 'XH')", null, "1", "1", null, "0", "1001"),
            ReportPilotLayout.CellDef(3, 1, 1, "=get( 'ds1', 'ATB931')", null, "0", "1", null, "0", "1001"),
            ReportPilotLayout.CellDef(4, 1, 1, "=get( 'ds1', 'ATJ0E2')", "0", "1", "1", null, "0", "1010"),
            ReportPilotLayout.CellDef(5, 1, 1, "=get( 'ds1', 'CAA001')", "0.00", "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, "=get( 'ds1', 'CAA002')", "0.00", "1", "1", null, "0", "1110"),
            ReportPilotLayout.CellDef(7, 2, 1, "=get( 'ds1', 'ATJ0E5')", "0.00", "1", "1", null, "0", "1111")),
        6 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 2, 1, "合计", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, "=select( 'ds2', 'ATJ0E2')", "0", "1", "1", null, "0", "0111"),
            ReportPilotLayout.CellDef(5, 1, 1, "=select( 'ds2', 'CAA001')", "0.00", "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, "=select( 'ds2', 'CAA002')", "0.00", "1", "1", null, "0", "0111"),
            ReportPilotLayout.CellDef(7, 2, 1, "=select( 'ds2', 'ATJ0E5')", "0.00", "1", "1", null, "0", "1111")),
        7 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 5, 1, "领导审批：              部长、分管领导审批：             财务审核：          业务审核：          ", null, "0", "1", "8", "0", "1000"),
            ReportPilotLayout.CellDef(7, 2, 1, "='制表人：'+select( 'ds3', 'AAE019')", null, "0", "1", "8", "0", "1000")),
        8 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "转账名称", null, "0", "1", "8", "0", "0000"),
            ReportPilotLayout.CellDef(3, 2, 1, "=select( 'ds5', 'AAA033_1')", null, "0", "1", "8", "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", null, "0", "0000")),
        9 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "账号", null, null, "1", "8", "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, "=select( 'ds5', 'AAA033')", null, null, "1", "8", "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0000")),
        10 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "开户银行", null, "0", "1", "8", "0", "0000"),
            ReportPilotLayout.CellDef(3, 2, 1, "=select( 'ds5', 'AAA033_2')", null, "0", "1", "8", "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", null, "0", "0000")),
        11 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "金额", null, "0", "1", "8", "0", "0000"),
            ReportPilotLayout.CellDef(3, 2, 1, "=select( 'ds6', 'SUM(ATJ0E5)')", "0.00", "0", "1", "8", "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", null, "0", "0000")),
        12 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "备注", null, "0", "1", "8", "0", "0000"),
            ReportPilotLayout.CellDef(3, 2, 1, "=select( 'ds5', 'AAE013')", "0.00", "0", "1", "8", "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", null, "0", "0000")))

    val ROW_HEIGHTS: Map<Int, String> = mapOf(
        3 to "18", 4 to "20", 5 to "20", 6 to "20", 7 to "100")
}

/** M22 转译正本·cfc84eb3(#32 省工伤转款明细(tj0f·tab11 btn_tab11_print)) 报表定义转译数据(单541·dump work/ddcp541/report_define_cfc84eb3.xml +
 *  布局格属性表 layout_attrs_cfc84eb3.log·CMP 基准=8091 旧引擎产物 m22 系列 html)。 */
object ReportPilotZkmxGsLayout {

    val COLS: List<ReportPilotLayout.ColDef> = listOf(
        ReportPilotLayout.ColDef(1, "5", null),
        ReportPilotLayout.ColDef(2, "45", null),
        ReportPilotLayout.ColDef(3, "300", null),
        ReportPilotLayout.ColDef(4, "40", null),
        ReportPilotLayout.ColDef(5, "70", null),
        ReportPilotLayout.ColDef(6, "40", null),
        ReportPilotLayout.ColDef(7, "50", null),
        ReportPilotLayout.ColDef(8, "50", null),
        ReportPilotLayout.ColDef(9, "70", null),
        ReportPilotLayout.ColDef(10, "40", null),
        ReportPilotLayout.ColDef(11, "70", null),
        ReportPilotLayout.ColDef(12, "90", null)
    )

    val BANDS: Map<Int, List<ReportPilotLayout.CellDef>> = mapOf(
        1 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 11, 2, "=select( 'ds3', 'AAE002')", null, "1", "1", "12", "1", "0000")),
        2 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000")),
        3 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "单位：", null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(3, 2, 1, "=select( 'ds4', 'AAA031')", null, "0", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "0001"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "0001"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0001"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "0001"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0001"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "0001"),
            ReportPilotLayout.CellDef(12, 1, 1, "单位：元", null, "1", "1", null, "0", "0001")),
        4 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 1, 2, "序号", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(3, 1, 2, "所属单位", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(4, 2, 1, "已参保", null, "1", "1", null, "1", "1110"),
            ReportPilotLayout.CellDef(6, 4, 1, "当月补收", null, "1", "1", null, "1", "1110"),
            ReportPilotLayout.CellDef(10, 2, 1, "基数差额补缴", null, "1", "1", null, "1", "1110"),
            ReportPilotLayout.CellDef(12, 1, 2, "缴费合计", null, "1", "1", null, "1", "1110")),
        5 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(4, 1, 1, "人数", null, "1", "1", null, "1", "1110"),
            ReportPilotLayout.CellDef(5, 1, 1, "合计（0.2%）", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, "人数", null, "1", "1", null, "1", "1110"),
            ReportPilotLayout.CellDef(7, 1, 1, "金额", null, "1", "1", null, "1", "1110"),
            ReportPilotLayout.CellDef(8, 1, 1, "滞纳金", null, "1", "1", null, "1", "1110"),
            ReportPilotLayout.CellDef(9, 1, 1, "合计（0.2%）", null, "1", "1", null, "1", "1110"),
            ReportPilotLayout.CellDef(10, 1, 1, "人数", null, "1", "1", null, "1", "1110"),
            ReportPilotLayout.CellDef(11, 1, 1, "合计（0.2%）", null, "1", "1", null, "1", "1110")),
        6 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, "=select( 'ds1', 'ATB930')", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "=get( 'ds1', 'XH')", null, "1", "1", null, "0", "1001"),
            ReportPilotLayout.CellDef(3, 1, 1, "=get( 'ds1', 'ATB931')", null, "1", "1", null, "0", "1001"),
            ReportPilotLayout.CellDef(4, 1, 1, "=get( 'ds1', 'ATJ0F2')", "0", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, "=get( 'ds1', 'ATJ0F5')", "0.00", "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(6, 1, 1, "=get( 'ds1', 'ATJ0F2_B1')", "0", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, "=get( 'ds1', 'BBA004_B1')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, "=get( 'ds1', 'ATJ0F6_B1')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, "=get( 'ds1', 'ATJ0F5_B1')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, "=get( 'ds1', 'ATJ0F2_B2')", "0", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 1, 1, "=get( 'ds1', 'ATJ0F5_B2')", "0.00", "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(12, 1, 1, "=get( 'ds1', 'ATJ0F5_Z')", "0.00", "1", "1", null, "0", "1000")),
        7 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 2, 1, "合计", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, "=select( 'ds2', 'ATJ0F2')", "0", "1", "1", null, "0", "0101"),
            ReportPilotLayout.CellDef(5, 1, 1, "=select( 'ds2', 'ATJ0F5')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(6, 1, 1, "=select( 'ds2', 'ATJ0F2_B1')", "0", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(7, 1, 1, "=select( 'ds2', 'BBA004_B1')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(8, 1, 1, "=select( 'ds2', 'ATJ0F6_B1')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(9, 1, 1, "=select( 'ds2', 'ATJ0F5_B1')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(10, 1, 1, "=select( 'ds2', 'ATJ0F2_B2')", "0", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(11, 1, 1, "=select( 'ds2', 'ATJ0F5_B2')", "0.00", "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(12, 1, 1, "=select( 'ds2', 'ATJ0F5_Z')", "0.00", "1", "1", null, "0", "0001")),
        8 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 4, 1, "领导审批：            部长、分管领导审批：          财务审核：          业务审核： ", null, null, "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(12, 1, 1, "='制表人：'+select( 'ds3', 'AAE019')", null, "1", "1", null, "0", "1000")),
        9 to listOf(
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(12, 1, 1, null, null, "1", "1", null, "0", "0000")))

    val ROW_HEIGHTS: Map<Int, String> = mapOf(
        3 to "18", 4 to "20", 5 to "23", 6 to "20", 7 to "20", 8 to "100")
}
